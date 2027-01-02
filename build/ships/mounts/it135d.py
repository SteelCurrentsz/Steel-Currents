"""135 mm/45 twin turret, OTO 1938, of the fast cruisers of the Attilio Regolo's class: off the maker's own section and plan (the eight-sided house, widest abreast the trunnions, its roof climbing to a crest and falling aft, the face that leans back over an upright foot, the cabinet of bottles on the back), dressed as the Doria's triples are in the photograph of those (it135t.py). The outside only."""
from it135t import *
GX = (-.70, .70); SPEC = spec('135 mm/45 twin turret, OTO 1938 (Capitani Romani class)', 2, 1.40, trunnion=(0, .21, 2.30), view=2.2, centre=(0, .7, 1.8))
A = walls([(-4.33, .78), (-4.03, 1.74), (-1.79, 2.44), (-.85, 2.72), (-.20, 2.75), (.37, 2.61)], (2.33, .86, 1.88), (1.655, 3.04), GX, .36, 1.02, 1.30, crest=(-1.79, 3.24), rear=2.94)
def build(): return turret(SPEC, A, GX, 2.62, raft=False)
