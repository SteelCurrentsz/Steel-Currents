# Shinano (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. IJN Shinano as the owner's five pictures have her (2 Jan 2027): the third hull of the Yamato's class under an armoured flight deck, her forecastle open beneath its
fore end, one island out over her starboard side with eight panes ahead and a slanted funnel, two open-framed radars and a tripod, 12.7 cm twins on brackets with notches cut for them in her
deck's edge, triple 25 mm in tubs on round posts, rocket throwers on shelves at both ends, four lattice masts.

*Traced* off those pictures: her upperworks (shinano_up.py) and her side (shinano_form.py). *Kept* from her earlier model (shinano42.py): her body under the water, her screws and rudders.
*Worked out*: her starboard side under the deck, which no picture shows. Her guns are her navy's. Plain plate: nothing is hung on her that the pictures do not show. Metres: x port, y over the
water, z from her middle."""
from common import *
import shinano42 as old
import shinano_up as up
from shinano_form import L, ZS, GT, QD, FC, Z1
import ijncv_up

KINDS = dict(old.KINDS); SEATS = []
def seat(k, n, x, y, z, yaw): SEATS.append((k, n, x, y, z, yaw))
for s, c in ((1, 'P'), (-1, 'S')):
    for i, (x, z, d) in enumerate(up.HA[s]): seat('h127m', f'High_{c}{i+1}', s*x, up.HY+(d if d < -.5 else 0)+.035, z, s*pi/2)
for i, (x, y, z, a) in enumerate(up.BG): seat('aa25t', f'Triple25_F{i+1}', x, y+.03, z, a)
for s, c in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(up.TR[s]): seat('aa25t', f'Triple25_{c}{i+1}', s*x, up.GF+.03, z, s*pi/2)
seat('aa25t', 'Triple25_P15', up.LOW[0], up.LOW[2]+.03, up.LOW[1], pi/2)
seat('aa25t', 'Triple25_I1', -22.5, up.FD+.03, -26.8, -pi/2); seat('aa25t', 'Triple25_I2', -22.7, up.LR+.045, -20.9, -pi/2)
for i, (x, y, z) in enumerate(up.SGN): seat('aa25t', f'Triple25_A{i+1}', x, y+.03, z, pi)
for s, c in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(up.SG[s]): seat('aa25s', f'Single25_{c}{i+1}', s*x, up.GF+.02, z, s*pi/2)
    for i, (x, z) in enumerate(up.SL): seat('aa25s', f'Single25_{c}A{i+1}', s*x, 10.57, z, s*pi/2)
for i, z in enumerate((30.0, 27.3)): seat('aa25s', f'Single25_I{i+1}', -21.55, up.FD+.02, z, -pi/2)
for s, c in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(up.RK[s]): seat('rk12', f'Rocket_{c}{i+1}', s*x, 11.38+(.3 if z < 0 else 0), z, s*pi/2)
SHEET = {'main': ['h127m'], 'piece': 'main', 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her thirty-two Type 96 25 mm triples: four over her stem and three over her stern, the rest in tubs', 'along the edge of her flight deck, and two at the after end of her island.']),
    ('aa25s', '25 mm Type 96 single', 25, .16, 3000, 'aa25s', (-.175, 1.396), ['Her singles, on stands of their own along her walks.']),
    ('rk12', '12 cm AA rocket', 120, 3.2, 3000, 'rk', (0, 1.4), ['And her twelve 12 cm rocket mountings, three to a shelf forward and aft on either side,', 'twenty-eight tubes to each: a barrage of incendiary rockets thrown up ahead of an attack.', 'Loud, and by every account it hit almost nothing.'])]}
VIEWS = {'nose': ((17, 13, 152), (0, 9, 128), 36), 'islr': ((-14, 30, -48), (-21, 19, -8), 34), 'bow': ((110, 42, 190), (0, 6, 60), 34), 'quarter': ((110, 46, -195), (0, 6, -60), 32), 'quartst': ((-110, 46, -195), (0, 6, -60), 32), 'port': ((340, 14, 0), (0, 6, 0), 44), 'stbd': ((-340, 14, 0), (0, 6, 0), 44), 'top': ((0, 380, 0), (0, 0, .01), 42), 'isl': ((8, 34, 46), (-21, 21, 2), 34), 'islb': ((8, 32, -46), (-21, 20, -6), 34), 'isls': ((-62, 30, 36), (-22, 18, 0), 38), 'islf': ((-14, 25, 46), (-22, 20, 10), 28), 'br': ((-4, 26, 30), (-21, 21.5, 9), 26),
         'mid': ((62, 21, 20), (16, 9, -6), 44), 'mid2': ((62, 21, 62), (16, 9, 34), 44), 'mid3': ((62, 21, -26), (16, 9, -54), 44), 'aft': ((58, 22, -106), (14, 8, -84), 46), 'st': ((46, 18, -158), (0, 8, -112), 42), 'fore': ((46, 24, 160), (0, 9, 112), 40), 'fo2': ((54, 20, 92), (14, 9, 66), 46), 'stm': ((-66, 14, 40), (-18, 9, 30), 50), 'sta': ((-62, 20, -28), (-16, 10, -54), 46), 'under': ((44, 2, -60), (15, 9, -50), 46), 'bowu': ((38, 3, 146), (0, 7, 108), 44), 'stu': ((22, 8.5, -152), (0, 8.5, -114), 44)}


def build():
    out = []; H = P('Hull'); H.crease = 24; out.append(H); L.shell(H, ZS, low=17, up=6, across=10)
    # her plating runs up to her galleries' floor: no deck of its own over her hangar at that height
    k = [i for i, (f, m) in enumerate(zip(H.F, H.M)) if not (m == 'deck' and min(H.V[j][1] for j in f) > GT-.2)]; H.F = [H.F[i] for i in k]; H.M = [H.M[i] for i in k]
    old.L = L; old.underwater(out)
    for f in up.PARTS: f(out)
    for p in out:
        if p.name in ('Edge_Flaps',): ijncv_up.both(p)
    return out, stand(out, SEATS, KINDS, crease_by={'h127m': 34, 'h127sf': 34})
