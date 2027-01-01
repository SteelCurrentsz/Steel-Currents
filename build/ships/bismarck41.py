"""Steel Currents: Naval Battles. KMS Bismarck as she sailed in May 1941, remodelled 30 December 2026
at the owner's asking.

Her hull, her underwater body, her sides, forecastle and quarterdeck, the rings under her turrets and every
gun of hers are bismarck.py's and kriegsmarine.py's (her sister the Tirpitz is still built on bismarck.py: leave
it be). Everything that stands on her deck is new and is in may41/: her superstructure deck, armoured front, conning tower, bridge
tower, foretop, funnel, after house, masts, boats and cranes. may41/ is drawn in Blender's own axes, +Y her
bow, +X starboard, +Z up; `game` below turns it into the game's.

The heights and outlines of her upperworks were worked out from three pictures the owner handed over (off her
side, from over her, and close on her bridge), by finding where each picture's camera stood. No model was opened or converted.

  python build/ships/run.py bismarck41 assets/models/KMS-Bismarck-blender.glb
  python build/ships/sheet.py bismarck:bismarck41"""
import os, sys
import bismarck as bk
from bismarck import *

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'may41')
CZ = -10.0                                                       # her catapult
S15 = [(10.4, 29.6, 0), (14.0, 9.4, 0), (13.9, -23.6, pi)]
S10 = [(11.4, 19.2, pi/2), (13.3, .6, pi/2), (11.7, -17.0, pi/2), (10.4, -33.2, pi/2)]
S37 = [(6.3, 44.9, 8.3, .5), (5.5, 23.4, 16.1, .9), (6.7, -36.6, 10.8, pi/2), (6.9, -49.2, 8.3, 2.2)]
S2 = [(10.6, 47.5, None, .7), (5.0, 30.0, 16.1, pi/2), (5.0, -43.6, 10.8, 2.0), (14.0, -50.5, None, 2.2), (5.35, 97.6, None, .3), (3.7, -92.5, None, 2.8)]
S2Q = (5.2, 16.75, 22.15, 1.2)
bk.S15, bk.S10, bk.S37, bk.S2 = S15, S10, S37, S2
SEATS = SEATS[:4]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S15): SEATS.append(('s15c28r' if i == 1 else 's15c28', f'Six_{s}{i+1}', sg*x, S15Y, z, a))
    for i, (x, z, a) in enumerate(S10): SEATS.append(('dp105', f'Ten_{s}{i+1}', sg*x, D1+.45, z, sg*a))
    for i, (x, z, v, a) in enumerate(S37): SEATS.append(('aa37d', f'Flak37_{s}{i+1}', sg*x, v+.06, z, sg*a))
    for i, (x, z, v, a) in enumerate(S2): SEATS.append(('aa20', f'Flak20_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.03, z, sg*a))
    SEATS.append(('aa20q', f'Vierling_{s}', sg*S2Q[0], S2Q[2]+.06, S2Q[1], sg*S2Q[3]))
bk.SEATS = SEATS

PAINT = {'grey': 'grey', 'slate': 'grey', 'steel': 'deck', 'teak': 'wood', 'wood': 'wood', 'canvas': 'canvas', 'rope': 'canvas', 'gunmetal': 'dark', 'dark': 'black', 'black': 'black', 'brass': 'brass',
         'white': 'white', 'lens': 'glass', 'glass': 'glass', 'rust': 'black', 'hull': 'hull', 'boot': 'hull', 'red': 'hull'}
game = lambda v: (-v[0], v[2], v[1])
LAMPS41 = []                                                     # where her searchlights stand: the game hangs its own there (shared/lampSeats.js)


def upperworks(sister=None):
    """may41's own modules run, and what they drew as this kit's pieces. sister(C): what her sister changes in
    their specs before they are drawn; her mainmast, its rigging and her cranes are then left to tirpitz43.py."""
    keep = {n: sys.modules.pop(n, None) for n in ('utils', 'specs', 'hull')}; sys.path.insert(0, HERE)
    try:
        for n in ('superstructure_bridge', 'bridge_tower', 'masts_funnels', 'armament', 'deck_props'): sys.modules.pop(n, None)
        import utils as U, specs as C
        if sister: sister(C)
        import superstructure_bridge as sb
        C.F37[:] = [(x, z, v, a) for x, z, v, a in S37]; C.F20[:] = [(x, z, v, a) for x, z, v, a in S2]; B = U.B
        def lamp(x, y, z, rz=0, r=.42): LAMPS41.append((game(B.tp((x, y, z))), r))
        sb.searchlamp = lamp
        import bridge_tower, masts_funnels as mf, armament as ar, deck_props as dp
        for m in (bridge_tower, mf): m.searchlamp = lamp
        sb.barbettes = lambda: None
        import hull as mh; mh.reel_proto()
        if sister: mf.mainmast = mf.rigging = lambda: None
        sb.build(); mf.build(); ar.ha_directors(); ar.directors(); dp.boats(); dp.stow(); sister or dp.cranes()
        for i, (x, y, z, f) in enumerate(C.F20C): U.inst(f'HA_Director_Centre_{i+1}', 'HA_Dome' if sister else 'HA_Director', x, y, z, f)
    finally:
        sys.path.remove(HERE)
        for n, m in keep.items():
            sys.modules.pop(n, None)
            if m: sys.modules[n] = m
    names = {d['id']: n for n, d in B.nodes.items()}; of = {}
    for f, m, n in zip(B.F, B.M, B.N): of.setdefault(names[n], []).append((f, m))
    MATS = U.MATS; out = {}
    def put(part, faces, at=None):
        p = out.get(part)
        if not p: p = out[part] = P(part); p.solid = True; p.crease = 32; p.seen = {}
        idx = {}
        for f, m in faces:
            c = [B.V[i] for i in f]; mat = PAINT[MATS[m] if isinstance(m, int) else m]
            if MATS[m] == 'steel' and part == 'Upperworks' and min(v[2] for v in c) > 23.2 and max(abs(v[0]) for v in c) < 3.7 and max(abs(v[1]+.4) for v in c) < 6.4: mat = 'black'  # her funnel's cap
            for i in f:
                if i not in idx: v = B.V[i]; idx[i] = len(p.V); p.V.append(game(at(v) if at else v))
            if mat not in p.mats: p.mats.append(mat)
            p.F.append(tuple(idx[i] for i in f)); p.M.append(p.mats.index(mat))
    for nm, faces in of.items():
        if nm.startswith('proto:'): continue
        put({'Superstructure_Mid': 'Upperworks', 'Superstructure_Bridge': 'Bridge', 'Crane_Port': 'Crane_P', 'Crane_Starboard': 'Crane_S'}.get(nm, nm), faces)
    for nm, proto, p0, rz, parent in B.inst:
        c, s = math.cos(rz), math.sin(rz); f = of.get('proto:'+proto)
        if f: put(nm if nm.startswith(('Director', 'HA_')) else 'Boats' if proto in ('Launch', 'Cutter', 'Carley') else 'Radars', f, lambda v: (p0[0]+v[0]*c-v[1]*s, p0[1]+v[0]*s+v[1]*c, p0[2]+v[2]))
    rail, wires, mesh = P('Rails'), P('Rigging'), P('Radar_Mattresses')
    for c in B.cards:
        pts, h = c[0], c[1]
        if len(c) > 2:                                           # a radar's mattress: its rods, crossing
            a, b = map(Vector, map(game, pts)); up = Vector((0, h, 0))
            for i in range(20): q = a+(b-a)*(i/19); mesh.rod(tuple(q), tuple(q+up), .022, 4, 'dark')
            for i in range(11): q = up*(i/10); mesh.rod(tuple(a+q), tuple(b+q), .018, 4, 'dark')
        else: stanchions(rail, [game(p) for p in pts], h=h, every=1.6)
    for pts, r in B.wires: wires.tube([game(p) for p in pts], max(r*.6, .009), 4, 'rail')
    return list(out.values())+[rail, wires, mesh]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, camber=CAM, across=12, paint=lambda z: 'wood' if z < 107 else 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); barbettes(out); wells(out); waist(out); quarterdeck(out)
    A = P('Gun_Seats'); out.append(A)
    for sg in (1, -1):
        for x, z, _ in S10: A.lathe([(1.62, -.02), (1.62, .28), (1.5, .36), (1.5, .45), (0, .45)], sg*x, D1, z, 'y', 40, 'grey'); A.bolts(24, 1.56, sg*x, D1+.36, z, r=.025)
        for x, z, v, _ in S37: A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey')
    K = P('Catapult_Track'); out.append(K); cat_track(K, D1+.38, CZ, 17.4)
    for x in [lerp(-16.4, 16.4, i/12) for i in range(13)]:
        if abs(x) < 13.6: K.box(.3, .4, 2.6, x, D1+.2, CZ, .02, 'grey')
        else: s = 1 if x > 0 else -1; [K.rod((x, D1+.36, CZ+e), (s*13.2, D1-1.6, CZ+e), .08, 7, 'grey') for e in (-.95, .95)]
    out += upperworks()
    return out, stand(out, SEATS, KINDS, crease_by={'t38c34': 28, 't38c34a': 28, 's15c28': 28, 's15c28r': 28, 'dp105': 30})
