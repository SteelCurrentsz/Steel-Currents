"""18-inch/45 triple turret of the N3 battleships of 1921, never built: the Nelson's 16-inch turret (rn16.py), which was drawn from the same studies, taken up by an eighth, as its calibre was. The outside only."""
import rn16 as N
from scaled import *
K = 1.125; SPEC = respec(N.SPEC, K, name='18-inch/45 Mark II, triple (N3 design, never built)', caliber_mm=457, elev=(-5, 40))
def build(): return scaled(N.build(), K, SPEC)
