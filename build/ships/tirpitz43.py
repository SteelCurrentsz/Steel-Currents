"""Steel Currents: Naval Battles. KMS Tirpitz as she lay in the Altafjord in the winter of 1943-44,
remodelled 30 December 2026 at the owner's asking to match her sister (bismarck41.py).

Her hull, decks and guns are bismarck.py's, as before; her superstructure, bridge tower, conning tower, funnel,
boats and directors are her sister's new ones, out of may41/; and what differed on her is tirpitz.py's: the two
banks of tubes in her waist, the fourfold 2 cm, both her after flak directors shut in their balls, the longer
cranes that lie fore and aft over her boats, the 10.5 cm pair beside her funnel out over her side, her mainmast
without a crow's nest and with the long gaff, and the radar's cabin over her foretop.

  python build/ships/run.py tirpitz43 assets/models/KMS-Tirpitz-blender.glb
  python build/ships/sheet.py tirpitz:tirpitz43"""
import tirpitz as tp                                             # first: it sets bismarck.py up as her
import bismarck as bk, bismarck41 as b41
from bismarck41 import *
from kriegsmarine import crane

SHEET, VIEWS, FOUR, ROOF = tp.SHEET, tp.VIEWS, tp.FOUR, tp.ROOF
MZ = -22.4                                                       # her mainmast
TUBES = tp.TUBES = (16.45, -16.4)
S10 = [(11.4, 19.2, pi/2), (14.6, .6, pi/2), (11.7, -17.0, pi/2), (10.4, -33.2, pi/2)]
S2 = [(10.6, 47.5, None, .7), (5.0, 30.0, 16.1, pi/2), (4.7, -27.6, 14.6, pi/2), (14.0, -50.5, None, 2.2), (5.35, 97.6, None, .3), (3.7, -92.5, None, 2.8), (9.6, 63.4, None, 1.0), (10.4, -60.4, None, 2.0), (8.2, -86.6, None, 2.4)]
b41.S10 = bk.S10 = tp.S10 = S10; b41.S2 = bk.S2 = tp.S2 = S2; bk.TUB = 1.2
SEATS = b41.SEATS[:4]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S15): SEATS.append(('s15c28r' if i == 1 else 's15c28', f'Six_{s}{i+1}', sg*x, S15Y, z, a))
    for i, (x, z, a) in enumerate(S10): SEATS.append(('dp105', f'Ten_{s}{i+1}', sg*x, D1+.45, z, sg*a))
    for i, (x, z, v, a) in enumerate(S37): SEATS.append(('aa37d', f'Flak37_{s}{i+1}', sg*x, v+.06, z, sg*a))
    for i, (x, z, v, a) in enumerate(S2): SEATS.append(('aa20q' if i in FOUR else 'aa20', f'{"Vierling" if i in FOUR else "Flak20"}_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.03, z, sg*a))
    SEATS.append(('aa20q', f'Vierling_{s}', sg*S2Q[0], S2Q[2]+.06, S2Q[1], sg*S2Q[3]))
    SEATS.append(('tt4g', f'Tubes_{s}', sg*TUBES[0], on(*TUBES)+.12, TUBES[1], 0))
for nm, ((z, y), _, q) in ROOF.items(): SEATS.append(('aa20q', nm, 0, y+tp.RY0, z+q*tp.RZ0, 0 if q > 0 else pi))


def hers(C):
    """What is not her sister's in may41/'s specs (Blender's axes there: +Y her bow)."""
    C.SISTER = True; C.WAIST, C.S3A, C.H2R = 13.5, 95, 3.05
    C.HA[1] = (S10[1][0], S10[1][1], 0); C.F20C[1] = (0, -47.0, 14.4, pi)


def moved(p, dy, dz): p.V[:] = [(v[0], v[1]+dy, v[2]+dz) for v in p.V]; return p


def cranes(out):
    for sg, nm in ((1, 'Crane_P'), (-1, 'Crane_S')):
        C = P(nm); out.append(C); C.push(T(sg*10.75, 0, -.3) @ RY(sg*.03)); crane(C, 0, D1+.6, 0, 19.6, 6.4, sg); C.lathe([(1.12, D1-.02), (1.12, D1+.1), (1.0, D1+.16), (1.0, D1+.6)], 0, 0, 0, 'y', 36, 'grey'); C.pop()
        # the rest its head lies on, off the column of her flak director
        C.beam((sg*10.6, 15.2, 18.3), (sg*11.6, 15.2, 18.3), .16, .2, 'grey'); [C.beam((sg*x, 15.2, 18.3), (sg*x, 15.75, 18.3), .1, .14, 'grey') for x in (10.7, 11.45)]
        [C.rod((sg*9.0, v, 17.8), (sg*x, 15.15, 18.3), .07, 7, 'grey') for v, x in ((14.4, 10.7), (13.2, 11.4))]


def mainmast(out):
    """tirpitz.py's, stood where her sister's stands now, and what is stayed and spread from it."""
    out.append(P('Mainmast')); hr, tp.HR = tp.HR, 13.4; tp.mainmast(out); tp.HR = hr
    N = moved(next(p for p in out if p.name == 'Mainmast'), 0, MZ+17.7); R = P('Mast_Rigging'); out.append(R)
    w = lambda pts, r=.012: R.tube(pts, r, 4, 'rail')
    sag = lambda a, b, d=.6, n=6: [(lerp(a[0], b[0], i/n), lerp(a[1], b[1], i/n)-d*4*(i/n)*(1-i/n), lerp(a[2], b[2], i/n)) for i in range(n+1)]
    fz = 9.9; top = (0, 40.0, MZ-.1)
    for x in (-1.5, -.5, .5, 1.5): w(sag((x*.6, 37.2, fz), (x*.9, 38.2, MZ+.05), 1.0))
    for q in (-1, 1):
        w(sag((q*7.1, 33.5, fz-.3), (q*3.0, 38.15, MZ+.05), .8)); w([(q*7.0, 29.6, MZ+.36), (q*3.6, 14.5, -29.8)]); w([(q*4.6, 29.6, MZ+.36), (q*2.6, 14.5, -30.2)])
        w([(q*.2, 33.0, MZ), (q*8.4, 11.1, -16.4)], .02); w([(q*.2, 33.0, MZ), (q*3.9, 13.8, -30.4)], .02); w([(q*1.0, 40.4, MZ-7.6), (q*.5, 25.4, -38.3)])
        w(sag((q*.5, 34.8, fz), (q*1.6, 26.9, FY+4.6), .3)); w([(q*.02, 29.95, 25.6), (q*.02, 26.9, 25.6)]); w(sag((q*.6, 25, -38.5), (q*1.0, 19.0, -47), .2)); w([(q*1.2, 23.3, FY-5.0), (q*.2, 32.4, MZ+.2)], .018)
FY = -.4


def build():
    bk.SEATS = SEATS; pre = P('Superstructure_Deck'); uw = b41.upperworks
    b41.upperworks = lambda: uw(hers)
    try:
        w0, s0 = b41.waist, b41.SEATS; b41.SEATS = []; b41.waist = lambda out: (out.append(pre), tp.waist(out), out.remove(pre))
        out, _ = b41.build()
    finally: b41.upperworks, b41.waist, b41.SEATS = uw, w0, s0
    cranes(out); mainmast(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t38c34': 28, 't38c34a': 28, 's15c28': 28, 's15c28r': 28, 'dp105': 30})
