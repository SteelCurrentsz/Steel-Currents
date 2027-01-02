# Akagi (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. IJN Akagi as the owner's five pictures have her (2 Jan 2027): one long flight deck down to a rounded after end, her island to port with the glazed bridge
round its head and the director behind it, six 12 cm high-angle twins in round tubs, 25 mm in galleries whose edges swell out round each gun, six 20 cm in low houses on a shelf along
her quarters, screens of canvas at her deck's edge, four lattice masts.

*Traced* off those pictures: her upperworks (akagi_up.py) and her sides, steps and blister (akagi_form.py). *Kept* from her earlier model (akagi42.py, which other ships still borrow
from): her body under the water. *Worked out*: her two funnels, which no picture shows. Her guns are her navy's (ijn.py). Plain plate: nothing is hung on her that the pictures do not
show. Metres: x port, y over the water, z from her middle."""
from common import *
import akagi42 as old
import akagi_up as up
from akagi_form import L, ZS, LD, sheer
from akagi_up import E, FDY, FD, PD
import ijn as jn, ijncv_up

KINDS = {**jn.KINDS, 'c20h': (ijncv_up.low20, 1)}; SEATS = []
def seat(k, n, x, y, z, yaw): SEATS.append((k, n, x, y, z, yaw))
for s, c in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(up.C20): seat('c20h', f'Casemate_{c}{i+1}', s*x, LD+.08, z, s*(.53 if not i else pi-.53))
    for i, (x, z) in enumerate(up.H12): seat('h120t', f'High_{c}{i+1}', s*x, up.HY+.035, z, s*pi/2)
    for i, (x, z) in enumerate(up.G25 if s > 0 else up.SB25): seat('aa25t', f'AA_{c}{i+1}', s*x, up.FY+.03, z, s*pi/2)
    for i, (x, z) in enumerate(up.G25A): seat('aa25t', f'AA_{c}{i+4}', s*x, up.AY+.03, z, s*pi/2)
SHEET = {'main': ['c20h'], 'piece': 'main', 'sec': ['h120t'], 'names': ['CP1', 'CP2', 'CP3', 'CS1', 'CS2', 'CS3'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .24, 3000, 'aa', (-.17, 1.4), ['Her fourteen triple Type 96 25 mm: three a side in the galleries abreast her fore lift', 'and four a side in those along her after hangar.'])]}
VIEWS = {'tub': ((30, 34, -78), (14.5, 15, -80), 40), 'lift': ((6, 40, -50), (-4, 14, -84), 40), 'well': ((40, 11, -62), (9, 6, -82), 40), 'strn': ((30, 20, -175), (0, 10, -108), 40), 'bow': ((120, 42, 170), (0, 8, 40), 34), 'quarter': ((110, 48, -180), (0, 8, -50), 32), 'quartst': ((-110, 48, -180), (0, 8, -50), 32), 'port': ((330, 18, 0), (0, 10, 0), 44), 'stbd': ((-330, 18, 0), (0, 10, 0), 44), 'top': ((0, 380, 0), (0, 0, .01), 40), 'isl': ((36, 30, 30), (14, 23, 6), 32), 'islb': ((30, 32, -18), (14, 24, 4), 34), 'isls': ((-14, 30, 22), (14, 24, 6), 36), 'islf': ((15, 27, 40), (14, 24, 8), 30),
         'mid': ((60, 30, 24), (8, 12, -12), 42), 'aftg': ((56, 30, -44), (8, 12, -72), 42), 'st': ((52, 22, -122), (4, 10, -100), 44), 'under': ((24, 8, -150), (0, 11, -100), 44), 'fore': ((36, 14, 140), (0, 11, 104), 46), 'fo2': ((50, 24, 84), (8, 12, 62), 46), 'stm': ((-60, 30, 50), (-10, 12, 24), 44), 'sta': ((-60, 26, -40), (-10, 12, -30), 46)}


def build():
    out = []; H = P('Hull'); H.crease = 24; out.append(H); L.shell(H, ZS, low=17, up=6, across=10); old.K_ = type('K', (), {'screws': lambda s, *a: Deck_.screws(*a)})()
    under(out)
    for f in up.PARTS: f(out)
    for p in out:
        if p.name in ('Side_Boats', 'Boat_Deck'): ijncv_up.both(p)
    return out, stand(out, SEATS, KINDS, crease_by={'h120t': 34})


from decks import Deck
import akagi_lines as al
Deck_ = Deck(al.L, None)
def under(out): old.L = al.L; old.K_ = Deck_; old.underwater(out)
