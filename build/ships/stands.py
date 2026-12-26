"""Steel Currents: Naval Battles. Her bridge row in client/js/render/bridgeSpots.js after a refit:
the rooms and wings stay as `build/bridges/` measured them off her bare decks, and the ground
under each instrument that fitting her out stood there is taken out of where a man can walk.

  python build/ships/stands.py fletcher <prepare's log>      (the log's `true size` line places her)

Run it once on a freshly measured row: it takes away and never gives back."""
import json, os, re, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run, importlib
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'


def b36(n):
    s = ''
    while n: s = DIG[n % 36]+s; n //= 36
    return s


def main():
    kind, log = sys.argv[1:3]; f = tempfile.mktemp(); os.environ['STOOD'] = f; run.built(importlib.import_module(kind)); Q = json.load(open(f))
    m = re.search(r'true size: x([\d.]+) \((-?[\d.]+) to (-?[\d.]+)\)', open(log).read()); s, mid = float(m[1]), (float(m[2])+float(m[3]))/2
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'client', 'js', 'render', 'bridgeSpots.js'); T = open(p).read(); row = re.search(rf'^  {kind}: (\{{.*\}}),$', T, re.M); d = json.loads(row[1])
    if 'w' not in d: print(kind, 'has no wings'); return
    x0, z0, nx, nz, w = d['w']; C = []; c = .15
    for t in w.split(','):
        if t: C += [t[0]]*(int(t[1:], 36) if len(t) > 1 else 1)
    n = 0
    for x, y, z, r in Q:
        if not -.3 < y-d['f'] < .4: continue
        X, Z = x*s, (z-mid)*s; r = min(r*.85, .42)
        for j in range(nz):
            for i in range(nx):
                if j*nx+i < len(C) and C[j*nx+i] != 'a' and (x0+(i+.5)*c-X)**2+(z0+(j+.5)*c-Z)**2 < r*r: C[j*nx+i] = 'a'; n += 1
    out = []; i = 0
    while i < len(C):
        j = i
        while j < len(C) and C[j] == C[i]: j += 1
        out.append(C[i]+(b36(j-i) if j-i > 1 else '')); i = j
    d['w'][4] = ','.join(out)+(',' if w.endswith(',') else ''); T = T[:row.start(1)]+json.dumps(d, separators=(',', ':'))+T[row.end(1):]; open(p, 'w').write(T); print(kind, len(Q), 'instruments,', n, 'squares taken from her wings')


main()
