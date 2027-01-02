"""KMS Tirpitz (Remodeled)
Steel Currents: Naval Battles. KMS Tirpitz as she lay in Norway in 1943 and 1944.

Her hull is her sister's, a little fuller amidships by her pictures (bismarck_lines.py); what stands on it is tirpitz_up.py's, traced off five pictures the
owner supplied. Her plating is bare: no seam, pipe or stiffener the pictures do not show.

  python build/ships/run.py tirpitz43 assets/models/KMS-Tirpitz-blender.glb
  python build/ships/sheet.py tirpitz:tirpitz43"""
import os; os.environ['SISTER'] = 'tirpitz'
import bismarck as bk
from bismarck import *
import bismarck_up as BU, tirpitz_up as U
from kriegsmarine import tubes533
from tirpitz_up import TT, S15, S10, S37, S2, S4, S4C, TUBES

FACE_JUDGE = True
CZ = BU.CZ
BU.S10, BU.S37, BU.S2, BU.S15 = S10, S37, S2, S15
bk.S15, bk.S10, bk.S37, bk.S2, bk.D1, bk.TT = S15, S10, S37, S2, U.D1, TT
pale = BU.pale
def lit(f):
    def made(b, g): t = f(b, g); U.repaint((b,), black='deck', dark='deck'); return t
    return made
KINDS = dict(KINDS, t38c34=(U.house38t(), 2), t38c34a=(U.house38t(False), 2), t38c34q=(U.house38t(True, True), 2), s15c28=(U.house15t(), 2), s15c28r=(U.house15t(True), 2), dp105=(lit(pale(flak105b)), 2), aa37d=(pale(flak37), 2), aa20=(pale(flak20), 1), aa20q=(pale(flak20q), 4), tt4g=(pale(lambda b, g: tubes533(b, g, 4, False)), 4))
SEATS = [(k, f'Turret_{i+1}', 0, y, z, 0 if z > 0 else pi) for i, (k, (z, y)) in enumerate(zip(('t38c34a', 't38c34q', 't38c34', 't38c34'), TT))]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S15): SEATS.append(('s15c28r' if i == 1 else 's15c28', f'Six_{s}{i+1}', sg*x, 6.95, z, a))
    for i, (x, z, a) in enumerate(S10): SEATS.append(('dp105', f'Ten_{s}{i+1}', sg*x, U.D1+.45, z, a))
    for i, (x, z, v, a) in enumerate(S37): SEATS.append(('aa37d', f'Flak37_{s}{i+1}', sg*x, v+.06, z, sg*a))
    for i, (x, z, v, a) in enumerate(S2): SEATS.append(('aa20', f'Flak20_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.03, z, sg*a))
    for i, (x, z, v, a) in enumerate(S4): SEATS.append(('aa20q', f'Vierling_{s}{i+1}', sg*x, v+.06, z, sg*a))
    SEATS.append(('tt4g', f'Tubes_{s}', sg*TUBES[0], on(*TUBES)+.12, TUBES[1], 0))
SEATS += [('aa20q', 'Vierling_F', 0, S4C[1]+.08, S4C[0], 0), ('aa20q', 'Vierling_B', 0, TT[1][1]+3.62, TT[1][0]-1.5, 0)]
bk.SEATS = SEATS


BU.FIN, BU.STEM, BU.BED = 1.3, (8.0, .1), (111.8, 3.3, .6)
BU.CABLES = {1: [(2.9, 106.5), (2.9, 98), (3.3, 93), (3.5, 89.3)], -1: [(2.9, 106.5), (2.6, 98), (2.2, 93), (2.0, 89.3)]}
BU.CAP, BU.SPOUT, BU.BITTS, BU.CHOCKS, BU.LEGS, BU.PAIR, BU.WINCH, BU.PLATED = (2.75, 88.8), 93.5, [(7.5, 92.7), (11.2, 72.1)], [], (120.9, 118.1, 115.9), 109.6, (90.6, .8, 2.0, 'dark'), False
BU.BREAK = [(10.3, 77.7), (2.3, 84.5), (0, 84.6)]
def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, camber=CAM, across=12, paint=lambda z: 'wood'); H.crease = 40; out.append(H)
    for f in (BU.underwater, BU.sides, BU.forecastle, U.barbettes, BU.wells, U.waist, BU.quarterdeck, U.deck_one, U.bridge_low, U.conning_tower, U.bridge_tower, U.foretop, U.foremast, U.funnel, U.boats, U.cranes, BU.catapult, U.after_house, U.mainmast, U.lamps_aft, U.domes, U.rigging): f(out)
    x = L.half(-121.0, 5.6); BU.anchor(out[2], T(x+.22, 5.75, -121.0) @ RY(-pi/2+math.atan2(L.half(-122, 5.6)-L.half(-120, 5.6), 2)) @ RX(0), .62)
    return out, stand(out, SEATS, KINDS, crease_by={'t38c34': 28, 't38c34a': 28, 't38c34q': 28, 's15c28': 15, 's15c28r': 15, 'dp105': 30})


SHEET = {'main': ['t38c34a', 't38c34q', 't38c34'], 'sec': ['s15c28', 's15c28r'], 'names': ['Anton', 'Bruno', 'Caesar', 'Dora'], 'on': {'Vierling_B': 'Bruno'}, 'aa': [
    ('dp105', '10.5 cm SK C/33', 105, 4.2, 6400, 'dp', (-.14, 1.396), ['Eight 10.5 cm twins, four a side on her superstructure deck, the pair beside her funnel out over her side.'], 'dp'),
    ('aa37d', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Eight 3.7 cm twins: before her bridge, abaft her conning tower, and two a side by her after house.']),
    ('aa20', '2 cm C/30', 20, .12, 1900, 'aa1', (-.192, 1.571), ['Ten 2 cm singles on her forecastle, her bridge and her after house.']),
    ('aa20q', '2 cm C/38 Vierling', 20, .1, 1900, 'aa20q', (-.17, 1.571), ['Her eight fourfold 2 cm: two on her tower, two beside her funnel, two on her after house,', 'one before her bridge and one on the roof of Bruno.'])]}
