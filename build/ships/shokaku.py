# Shokaku (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. IJN Shokaku as the owner's five pictures have her (2 Jan 2027): a long flat deck drooped and rounded over her stern, a tall narrow island to starboard in four
stages with her director's drum abaft the look-out, a tripod signal mast, eight 12.7 cm twins on sponsons, half-round tubs of triple 25 mm down her side on leaning posts, her wireless masts
let down level, a boat deck over her quarterdeck.

*Traced* off those pictures: her upperworks (shokaku_up.py) and her sides, steps and ends (shokaku_form.py). *Kept* from her earlier model (shokaku42.py): her body under the water, her screws
and rudders. *Worked out*: what lies under her deck's starboard edge and her funnels, which no picture shows. Her guns are her navy's. Plain plate: nothing is hung on her that the pictures do
not show. Metres: x port, y over the water, z from her middle."""
from common import *
import shokaku42 as old
import shokaku_up as up
from shokaku_form import L, ZS, sheer
from shokaku_up import E, FD, PD
import ijncv_up

KINDS = dict(old.KINDS); SEATS = []
def seat(k, n, x, y, z, yaw): SEATS.append((k, n, x, y, z, yaw))
for s, c in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(up.HA[s]): seat('h127s1' if s < 0 and i > 1 else 'h127m', f'High_{c}{i+1}', s*x, up.hy(i)+.03, z, s*pi/2)
for i, (x, z) in enumerate(up.BOW): seat('aa25t', f'Triple25_B{i+1}', x, up.BY+.03, z, 0)
for i, (x, z) in enumerate(up.ONFD): seat('aa25t', f'Triple25_I{i+1}', x, FD+.05, z, -1.2 if i else -.6)
for i, z in enumerate(up.LT): seat('aa25t', f'Triple25_P{i+1}', 17.1, 12.03, z, pi/2)
for i, z in enumerate(up.ST_): seat('aa25t', f'Triple25_S{i+1}', -(E(-1, z)+1.1), 12.03, z, -pi/2)
for i, (x, z) in enumerate(up.QG): seat('aa25t', f'Triple25_Q{i+1}', x, up.UD+.03, z, pi)
SHEET = dict(old.SHEET)
VIEWS = {'bow': ((110, 42, 175), (0, 6, 50), 34), 'quarter': ((110, 46, -185), (0, 6, -50), 32), 'quartst': ((-110, 46, -185), (0, 6, -50), 32), 'port': ((340, 14, 0), (0, 6, 0), 44), 'stbd': ((-340, 14, 0), (0, 6, 0), 44), 'top': ((0, 380, 0), (0, 0, .01), 40), 'isl': ((12, 32, 62), (-13, 18, 38), 30), 'islb': ((8, 30, 10), (-13, 18, 34), 32), 'isls': ((-42, 28, 55), (-14, 18, 38), 32), 'islf': ((-13, 25, 72), (-13, 19, 38), 26),
         'mid': ((58, 20, 44), (12, 9, 20), 44), 'mid2': ((58, 20, 8), (12, 9, -16), 44), 'aft': ((56, 24, -98), (10, 8, -66), 46), 'st': ((44, 18, -152), (0, 8, -112), 42), 'fore': ((38, 22, 152), (0, 10, 114), 40), 'fo2': ((50, 22, 100), (10, 9, 78), 46), 'stm': ((-60, 26, 34), (-14, 11, 8), 44), 'sta': ((-60, 24, -28), (-14, 10, -52), 46), 'under': ((38, 3, -60), (12, 9, -50), 46)}


def build():
    out = []; H = P('Hull'); H.crease = 24; out.append(H); L.shell(H, ZS, low=17, up=6, across=10); old.underwater(out)
    for f in up.PARTS: f(out)
    for p in out:
        if p.name in ('Side_Boats', 'Boats'): ijncv_up.both(p)
    return out, stand(out, SEATS, KINDS)
