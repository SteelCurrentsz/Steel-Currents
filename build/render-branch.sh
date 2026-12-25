#!/usr/bin/env bash
# bash build/render-branch.sh [remote] [branch] : puts what the server needs, and nothing else, on a branch of
# its own (render-live) for Render to deploy. Render downloads the whole tip of the branch it deploys, and gave up
# on this one, 1.9 GB packed (25 Dec 2026); the server's share of it is about 530 MB. Run by
# .github/workflows/render-branch.yml. DRY=1 makes the commit and prints it, and pushes nothing.
#
# The branch is only ever written here: one commit, no history, pushed over the last. Its folders are the very
# ones GitHub already has, so nothing of any size is sent and no file need be checked out.
set -euo pipefail
remote=${1:-origin} branch=${2:-render-live}
# Render builds this service with the Dockerfile, not render.yaml: without it the deploy fails.
KEEP=(client server shared vendor package.json package-lock.json Dockerfile .dockerignore render.yaml Procfile)

for k in "${KEEP[@]}"; do git cat-file -e "HEAD:$k" || { echo "no $k at HEAD" >&2; exit 1; }; done
from=$(git rev-parse HEAD)
tree=$(git ls-tree HEAD -- "${KEEP[@]}" | git mktree --missing)
export GIT_AUTHOR_NAME='Render branch' GIT_AUTHOR_EMAIL='actions@users.noreply.github.com'
export GIT_COMMITTER_NAME=$GIT_AUTHOR_NAME GIT_COMMITTER_EMAIL=$GIT_AUTHOR_EMAIL
commit=$(git log -1 --format="%s%n%nWhat the server needs of $from" | git commit-tree "$tree")
if [ -n "${DRY:-}" ]; then echo "$commit"; exit; fi

# Nothing the server uses changed: leave the branch, so Render does not deploy the same game again.
if git fetch -q --depth=1 --filter=blob:none "$remote" "refs/heads/$branch" 2>/dev/null \
  && [ "$(git rev-parse 'FETCH_HEAD^{tree}')" = "$tree" ]; then echo "$branch is up to date"; exit; fi
git push --force "$remote" "$commit:refs/heads/$branch"
