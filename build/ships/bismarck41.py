"""Steel Currents: Naval Battles. KMS Bismarck as she sailed in May 1941 (Remodeled 2 January 2027).

Her hull, her underwater body, her sides, forecastle and quarterdeck, the rings under her turrets and her guns are bismarck.py's and
kriegsmarine.py's; everything that stands on her deck is bismarck_up.py's, traced off five pictures the owner supplied. Her plating is
bare: no seam, pipe or stiffener the pictures do not show.

  python build/ships/run.py bismarck41 assets/models/KMS-Bismarck-blender.glb
  python build/ships/sheet.py bismarck:bismarck41"""
import bismarck as bk
from bismarck import *
import bismarck_up as U
from bismarck_up import TT, S15, S10, S37, S2, S2Q

FACE_JUDGE = True
CZ = U.CZ
bk.S15, bk.S10, bk.S37, bk.S2, bk.D1, bk.TT = S15, S10, S37, S2, U.D1, TT
KINDS = dict(KINDS, t38c34=(U.pale(U.house38()), 2), t38c34a=(U.pale(U.house38(False)), 2), s15c28=(U.house15(), 2), s15c28r=(U.house15(True), 2), dp105=(U.pale(flak105b), 2), aa37d=(U.pale(flak37), 2), aa20=(U.pale(flak20), 1), aa20q=(U.pale(flak20q), 4))
SEATS = [(k, f'Turret_{i+1}', 0, y, z, 0 if z > 0 else pi) for i, (k, (z, y)) in enumerate(zip(('t38c34a', 't38c34', 't38c34', 't38c34'), TT))]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S15): SEATS.append(('s15c28r' if i == 1 else 's15c28', f'Six_{s}{i+1}', sg*x, 6.95, z, a))
    for i, (x, z, a) in enumerate(S10): SEATS.append(('dp105', f'Ten_{s}{i+1}', sg*x, U.D1+.45, z, a))
    for i, (x, z, v, a) in enumerate(S37): SEATS.append(('aa37d', f'Flak37_{s}{i+1}', sg*x, v+.06, z, sg*a))
    for i, (x, z, v, a) in enumerate(S2): SEATS.append(('aa20', f'Flak20_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.03, z, sg*a))
    SEATS.append(('aa20q', f'Vierling_{s}', sg*S2Q[0], S2Q[2]+.06, S2Q[1], sg*S2Q[3]))
bk.SEATS = SEATS


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, camber=CAM, across=12, paint=lambda z: 'wood'); H.crease = 40; out.append(H)
    for f in (U.underwater, U.sides, U.forecastle, U.barbettes, U.wells, U.waist, U.quarterdeck, U.deck_one, U.bridge_low, U.conning_tower, U.bridge_tower, U.foretop, U.foremast, U.funnel, U.boats, U.cranes, U.catapult, U.after_house, U.mainmast, U.lamps_aft, U.domes, U.rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t38c34': 28, 't38c34a': 28, 's15c28': 28, 's15c28r': 28, 'dp105': 30})
