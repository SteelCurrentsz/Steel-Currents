# Soryu (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. IJN Soryu as the owner's five pictures have her (2 Jan 2027): a long flat deck run out over her stern with a wing folded out either side, a small
island to starboard with her director's drum abaft the bridge, two funnels turned over her deck's edge and down, six 12.7 cm twins in tubs, fourteen 25 mm twins, air trunks
down her port side, her wireless masts let down level.

*Traced* off those pictures: her upperworks (soryu_up.py) and her sides, steps and ends (soryu_form.py). *Kept* from her earlier model (soryu42.py, which the Shokaku and the
Taiho still borrow from): her body under the water. *Worked out*: what lies under her deck's starboard edge, which no picture shows; her lifts are let out to what her aeroplanes
need. Her guns are her navy's. Plain plate: nothing is hung on her that the pictures do not show. Metres: x port, y over the water, z from her middle."""
from common import *
import soryu42 as old
import soryu_up as up
from soryu_form import L, ZS, sheer
from soryu_up import E, FD, PD
import ijncv_up

KINDS = dict(old.KINDS); SEATS = []
def seat(k, n, x, y, z, yaw): SEATS.append((k, n, x, y, z, yaw))
for s, c in ((1, 'P'), (-1, 'S')):
    for i, (x, z, y) in enumerate(up.HA): seat('h127m', f'High_{c}{i+1}', s*x, y+.035, z, s*pi/2)
    for i, (x, z) in enumerate(up.G25[s]): seat('aa25d', f'AA_{c}{i+1}', s*x, up.GAL+.03, z, s*pi/2)
for i, (x, z) in enumerate(up.BOW): seat('aa25d', f'AA_B{i+1}', x, up.BY+.01, z, 0)
SHEET = {**old.SHEET, 'main': ['h127m']}; SHEET.pop('pieces', None); SHEET.pop('reach', None)
VIEWS = {'bow': ((110, 42, 160), (0, 6, 44), 34), 'quarter': ((110, 46, -170), (0, 6, -44), 32), 'quartst': ((-110, 46, -170), (0, 6, -44), 32), 'port': ((320, 14, 0), (0, 6, 0), 44), 'stbd': ((-320, 14, 0), (0, 6, 0), 44), 'top': ((0, 340, 0), (0, 0, .01), 40), 'isl': ((12, 30, 60), (-11, 18, 38), 30), 'islb': ((6, 28, 12), (-11, 18, 36), 32), 'isls': ((-36, 26, 52), (-11, 18, 37), 32), 'islf': ((-11, 24, 66), (-11, 19, 38), 26),
         'mid': ((54, 20, 44), (10, 8, 20), 44), 'mid2': ((54, 20, 8), (10, 8, -16), 44), 'aft': ((52, 22, -96), (8, 8, -66), 46), 'st': ((40, 16, -140), (0, 8, -102), 42), 'fore': ((34, 20, 138), (0, 9, 104), 40), 'fo2': ((46, 20, 92), (8, 9, 74), 46), 'stm': ((-56, 26, 30), (-12, 11, 10), 44), 'sta': ((-56, 24, -40), (-12, 10, -60), 46), 'under': ((34, 3, -60), (10, 9, -50), 46)}


def build():
    out = []; H = P('Hull'); H.crease = 24; out.append(H); L.shell(H, ZS, low=17, up=6, across=10); old.underwater(out)
    for f in up.PARTS: f(out)
    for p in out:
        if p.name in ('Side_Boats', 'Boats'): ijncv_up.both(p)
    return out, stand(out, SEATS, KINDS)
