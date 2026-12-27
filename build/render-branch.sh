#!/usr/bin/env bash
# bash build/render-branch.sh [remote] [branch] : puts what the server needs, and nothing else, on a branch of
# its own (render-live) for Render to deploy. Render downloads the whole tip of the branch it deploys in one go, and
# gave up on this one, 1.9 GB packed (25 Dec 2026), then on the server's share of it, 760 MB (28 Dec 2026). All but
# 3 MB of that is the ships' data (client/js/render/*.data.js), so it is left off: it goes on <branch>-data, and
# server/data-files.txt says where each file is, for server/fetch-data.js to bring in one by one as the image is
# built. Run by .github/workflows/render-branch.yml. DRY=1 makes the commits and prints them, and pushes nothing.
#
# Both branches are only ever written here: one commit, no history, pushed over the last. Their files are the very
# ones GitHub already has, so nothing of any size is sent and no file need be checked out.
set -euo pipefail
remote=${1:-origin} branch=${2:-render-live}
# Render builds this service with the Dockerfile, not render.yaml: without it the deploy fails.
KEEP=(client server shared vendor package.json package-lock.json Dockerfile .dockerignore render.yaml Procfile)

for k in "${KEEP[@]}"; do git cat-file -e "HEAD:$k" || { echo "no $k at HEAD" >&2; exit 1; }; done
from=$(git rev-parse HEAD)
export GIT_AUTHOR_NAME='Render branch' GIT_AUTHOR_EMAIL='actions@users.noreply.github.com'
export GIT_COMMITTER_NAME=$GIT_AUTHOR_NAME GIT_COMMITTER_EMAIL=$GIT_AUTHOR_EMAIL
entry() { printf '%s %s %s\t%s\n' "$1" "$2" "$3" "$4"; }
# A folder of HEAD with one thing in it put in another's place (or added).
with() { { git ls-tree "HEAD:$1" | awk -F'\t' -v n="$5" '$2 != n'; entry "$2" "$3" "$4" "$5"; } | git mktree --missing; }

# The data by itself. Its commit is dated the same always, so the same files are the same commit, and a push that
# changes none of them leaves the list, and the layer the host keeps of them, as they were.
R=client/js/render
data=$(git ls-tree "HEAD:$R" | awk -F'\t' '$2 ~ /\.data\.js$/')
t=$(git mktree --missing <<<"$data")
for d in render js client; do t=$(entry 040000 tree "$t" "$d" | git mktree --missing); done
datacommit=$(echo "The ships' data, for $branch" | GIT_AUTHOR_DATE='2026-12-28T00:00:00Z' GIT_COMMITTER_DATE='2026-12-28T00:00:00Z' git commit-tree "$t")
list=$({ echo "https://raw.githubusercontent.com/${GITHUB_REPOSITORY:-SteelCurrentsz/Steel-Currents}/$datacommit/"
  awk -F'\t' -v r="$R" '{ split($1, a, " "); print a[3] " " r "/" $2 }' <<<"$data"; } | git hash-object -w --stdin)

# And everything else, with the list.
render=$(git ls-tree "HEAD:$R" | awk -F'\t' '$2 !~ /\.data\.js$/' | git mktree --missing)
js=$(with client/js 040000 tree "$render" render)
client=$(with client 040000 tree "$js" js)
server=$(with server 100644 blob "$list" data-files.txt)
tree=$({ git ls-tree HEAD -- "${KEEP[@]}" | awk -F'\t' '$2 != "client" && $2 != "server"'
  entry 040000 tree "$client" client; entry 040000 tree "$server" server; } | git mktree --missing)
commit=$(git log -1 --format="%s%n%nWhat the server needs of $from" | git commit-tree "$tree")
if [ -n "${DRY:-}" ]; then echo "$commit $datacommit"; exit; fi

# Nothing the server uses changed: leave the branch, so Render does not deploy the same game again.
if git fetch -q --depth=1 --filter=blob:none "$remote" "refs/heads/$branch" 2>/dev/null \
  && [ "$(git rev-parse 'FETCH_HEAD^{tree}')" = "$tree" ]; then echo "$branch is up to date"; exit; fi
# The data first: the build that the other sets off asks for it.
git push --force "$remote" "$datacommit:refs/heads/$branch-data"
git push --force "$remote" "$commit:refs/heads/$branch"
