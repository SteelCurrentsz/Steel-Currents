# Taiho (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. IJN Taiho as the owner's five pictures have her (2 Jan 2027): her bow shut in up to her flight deck, one long island to starboard with its glazed bridge
under a curved visor, two flat radars and a tall tripod, a single funnel leaning away over the water, three twin 10 cm in tubs a side, triple 25 mm in galleries bent round each gun on leaning
posts, four lattice masts, a low quarterdeck under her deck's after end.

*Traced* off those pictures: her upperworks (taiho_up.py) and her side (taiho_form.py). *Kept* from her earlier model (taiho42.py): her body under the water, her screws and rudders. *Worked
out*: her starboard side under the deck, which no picture shows. Her guns are her navy's. Plain plate: nothing is hung on her that the pictures do not show. Metres: x port, y over the water,
z from her middle."""
from common import *
import taiho42 as old
import taiho_up as up
from taiho_form import L, ZS, sheer, QD
import ijncv_up

KINDS = dict(old.KINDS); SEATS = []
def seat(k, n, x, y, z, yaw): SEATS.append((k, n, x, y, z, yaw))
for s, c in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(up.HA[s]): seat('t100', f'High_{c}{i+1}', s*x, up.HY+.035, z, s*pi/2)
for i, z in enumerate(up.LX[1]): seat('aa25t', f'Triple25_P{i+1}', 18.75 if z > -70 else 17.95, up.GU+.03, z, pi/2)
for i, z in enumerate(up.LX[-1]): seat('aa25t', f'Triple25_S{i+1}', -15.9, up.GU+.03, z, -pi/2)
seat('aa25t', 'Triple25_I1', -16.1, up.FD+.05, 45.35, 0)
for i, (x, z) in enumerate(up.QG): seat('aa25t', f'Triple25_Q{i+1}', x, up.GQ+.03, z, pi)
SHEET = dict(old.SHEET)
VIEWS = {'bow': ((110, 42, 190), (0, 6, 60), 34), 'quarter': ((110, 46, -195), (0, 6, -60), 32), 'quartst': ((-110, 46, -195), (0, 6, -60), 32), 'port': ((340, 14, 0), (0, 6, 0), 44), 'stbd': ((-340, 14, 0), (0, 6, 0), 44), 'top': ((0, 380, 0), (0, 0, .01), 42), 'isl': ((14, 33, 62), (-16, 20, 24), 34), 'islb': ((10, 30, -14), (-16, 19, 14), 36), 'isls': ((-56, 28, 58), (-16, 17, 20), 38), 'islf': ((-8, 24, 62), (-16, 19, 30), 28), 'br': ((2, 25, 46), (-15.6, 20.5, 28), 26),
         'mid': ((58, 20, 44), (14, 9, 16), 44), 'mid2': ((58, 20, -14), (14, 9, -36), 44), 'aft': ((58, 22, -98), (12, 8, -74), 46), 'st': ((46, 18, -158), (0, 8, -118), 42), 'fore': ((44, 22, 164), (0, 9, 118), 40), 'fo2': ((54, 20, 92), (12, 9, 62), 46), 'stm': ((-60, 14, 40), (-14, 9, 16), 50), 'sta': ((-60, 20, -28), (-14, 10, -56), 46), 'under': ((40, 2, -60), (13, 9, -50), 46), 'bowu': ((34, 3, 150), (0, 7, 112), 44), 'stu': ((18, 9.5, -150), (0, 8.5, -116), 44)}


def build():
    out = []; H = P('Hull'); H.crease = 24; out.append(H); L.shell(H, ZS, low=17, up=6, across=10)
    # her plating runs up to her flight deck: no deck of its own under it there, nor over her hangar at her shelf's height
    k = [i for i, (f, m) in enumerate(zip(H.F, H.M)) if not (m == 'deck' and max(H.V[j][1] for j in f) > QD+.6)]; H.F = [H.F[i] for i in k]; H.M = [H.M[i] for i in k]
    old.L = L; old.underwater(out)                                     # her bilge keels off the body she has now
    for f in up.PARTS: f(out)
    for p in out:
        if p.name in ('Side_Boat', 'Boats'): ijncv_up.both(p)
    return out, stand(out, SEATS, KINDS)
