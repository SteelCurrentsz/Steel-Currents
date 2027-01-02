"""135 mm/45 single, OTO 1938, of the carrier Aquila: no photograph of the mounting was found, so the gun and the flat riveted face are the Doria's (it135t.py, off a photograph), on a house a single gun wide. The outside only."""
from it135t import *
GX = (0,); SPEC = spec('135 mm/45 single, OTO 1938 (Aquila)', 1, 0, view=1.75, centre=(0, .7, 1.5), ortho=14)
A = walls([(-2.95, .62), (-2.70, 1.16), (-1.45, 1.52), (-.30, 1.62), (.45, 1.50)], (2.05, .50, 1.14), (1.72, 2.68), GX, .385, .68, 1.38, crest=(-1.45, 2.86), rear=2.60)
def build(): return turret(SPEC, A, GX, 1.80, raft=False, bottles=False)
