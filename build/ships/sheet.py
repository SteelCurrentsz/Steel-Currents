"""Steel Currents: Naval Battles. Writes a ship's mountings onto her datasheet
(shared/ships.js) off the seats she is modelled with, so the two never differ.

  python3 build/ships/sheet.py neworleans                 seats, every arc open: what survey-arcs.mjs starts from
  python3 build/ships/sheet.py bismarck:bismarck41          a ship drawn by a script of another name
  python3 build/ships/sheet.py neworleans a.json b.json   the same, with the arcs it measured (its --json, one line each)

The ship's module says what is what in SHEET: main and sec are lists of kinds;
aa a list of (kind, name, calibre, reload, range, piece, elevation or None, comment), its kind a pair where one gun stands on two sorts of mounting."""
import sys, os, re, json, math, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run  # noqa: F401  (Blender's modules first)
from kitship import P

name, _, mod = sys.argv[1].partition(':'); ship = importlib.import_module(mod or name); arcs = {}
for f in sys.argv[2:]:
    for m in json.loads(open(f).read().strip().split('\n')[-1]): arcs[m['kind'] if m['kind'] != 'secondary' else 'sec', round(m['x'], 2), round(m['z'], 2)] = m
TY = {k: fn(P('b'), P('g'))[0] for k, (fn, _) in ship.KINDS.items()}; pi = math.pi
num = lambda v: f'{round(v, 3):g}' if round(v, 3) else '0'
ang = lambda v: 'Math.PI' if abs(abs(v)-pi) < .012 else num(v)
rows = lambda a: '['+', '.join('['+', '.join(f'{v:g}' for v in q)+']' for q in a)+']'


def mount(kind, tag, s, pad, head=''):
    _, nm, x, y, z, rest = s; g = ship.KINDS[kind][1]; ex = ''
    m = next((v for (t, a, b), v in arcs.items() if t == tag and math.hypot(a-x, b-z) < .03), None)
    if arcs and not m: print('no arc measured for', nm)
    a, arc = (m['angle'], m['arc']) if m else (rest, 3.1)
    if tag == 'turret' and arc > ship.SHEET.get('train', 2.62): a, arc = rest, ship.SHEET.get('train', 2.62)     # her stops: 150 degrees a side
    if m and tag == 'sec' and 'sectrain' in ship.SHEET:                                   # the stops of a casemate gun: from, to, off her bow on its own side
        q = 1 if x > 0 else -1; lo, hi = max(q*a-arc, ship.SHEET['sectrain'][0]), min(q*a+arc, ship.SHEET['sectrain'][1]); a, arc = q*(lo+hi)/2, (hi-lo)/2
    if abs(a) < .05: a, arc = 0, round(arc-abs(a), 3)                                    # squared up, and nothing past what was measured
    if m and tag == 'aa': m = {**m, 'lift': [], 'mask': [q for q in m['mask'] if len(q) < 3 or q[2] > .1]}
    if tag == 'turret' and kind in ship.SHEET.get('pieces', {}): ex += f", piece: '{ship.SHEET['pieces'][kind]}', reach: {ship.SHEET['reach'][kind]:g}"  # a mounting that is not her others' sort
    elif tag == 'turret' and ship.SHEET.get('piece'): ex += f", piece: '{ship.SHEET['piece']}'"         # a carrier's main battery that is not her dual-purpose guns
    if tag == 'sec' and kind in ship.SHEET.get('secpieces', {}): ex += f", piece: '{ship.SHEET['secpieces'][kind]}'"          # a second sort of mounting for the same gun
    if tag == 'sec' and kind in ship.SHEET.get('secreach', {}): ex += f", reach: {ship.SHEET['secreach'][kind]:g}"            # and where its muzzles are, if not where the others' are
    if nm in ship.SHEET.get('on', {}): ex += f", turret: '{ship.SHEET['on'][nm]}'"        # one that rides on a turret's roof
    if m:
        for k in ('lift', 'mask'): ex += f",\n{pad}  {k}: {rows(m[k])}" if m.get(k) else ''
    return f"{pad}{{ {head}x: {num(x)}, z: {num(z)}, angle: {ang(a)}, arc: {num(arc)}, rest: {ang(rest)}, guns: {g}, my: {round(y+TY[kind], 2):g}{ex} }},\n"


of = lambda kinds: [(s[0], s) for s in ship.SEATS if s[0] in kinds]
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../shared/ships.js'); src = open(p).read()
i = src.index(f'\n  {name}: {{\n'); j = src.index('\n  },\n', i); e = src[i:j]


def swap(e, start, text):
    """The list that opens at `start` in the entry, put anew."""
    a = e.index(start)+len(start); d, k = 1, a
    while d: d += {'[': 1, ']': -1}.get(e[k], 0); k += 1
    return e[:a]+'\n'+text+e[e.rindex('\n', 0, k)+1:k-1].replace(e[e.rindex('\n', 0, k)+1:k-1].strip(), '')+e[k-1:]


S = ship.SHEET
if S.get('main'): e = swap(e, '    turrets: [', ''.join(mount(k, 'turret', s, '      ', f"id: {n}, name: '{(S.get('names') or [f'No.{q+1}' for q in range(99)])[n]}', ") for n, (k, s) in enumerate(of(S['main']))))
if S.get('sec'): a = e.index('    secondary: {'); e = e[:a]+swap(e[a:], '      mounts: [', ''.join(mount(k, 'sec', s, '        ') for k, s in of(S['sec'])))
if S.get('aa'):
    t = ''
    for kind, nm, cal, rl, rg, piece, elev, why, *role in S['aa']:
        t += ''.join(f'        // {w}\n' for w in why)+f"        {{ name: '{nm}', caliber: {cal}, role: '{role[0] if role else 'aa'}', reload: {rl}, range: {rg}, piece: '{piece}',{' ciws: true,' if 'CIWS' in nm else ''}\n"+(f"          elev: {{ min: {elev[0]}, max: {elev[1]} }},\n" if elev else '')+(f"          {S['more'][kind]},\n" if kind in S.get('more', {}) else '')+'          mounts: [\n'+''.join(mount(k, 'aa', s, '            ') for k, s in of([kind] if isinstance(kind, str) else kind))+'          ] },\n'
    a = e.index('    aa: {'); e = e[:a]+swap(e[a:], '      guns: [', t)
open(p, 'w').write(src[:i]+e+src[j:]); print(name, 'seats written', 'with arcs' if arcs else '')
