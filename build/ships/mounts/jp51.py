"""51 cm/45 twin turret, Type 98, of the battleships that were to follow the Yamato (A-150), never built: two guns in the Yamato's own turret (turret46.py), which was to have gone over the same barbette, its parts taken up by the calibre, its house drawn in for two guns. The outside only."""
import turret46 as T
from scaled import *
K = .51/.46; GX = (-2.05, 2.05)
LG = 17.3/K
N = dict(GX=GX, L=LG, LAD=(-3.45, 0, 3.45), GUS=(-3.9, -3.05, -1.04, 1.04, 3.05, 3.9), FW=8.2, W=T.Facets([(4.28, 6.95), (6.05, 3.10), (5.98, -6.60), (4.42, -11.10)], (1.32, 1.10, .96, .50), ((3.62, 2.98), (-5.20, 3.96)), 3.50), SPEC=dict(T.SPEC, barrel_count=2, spacing=GX[1], muzzle=LG))
SPEC = respec(N['SPEC'], K, name='51 cm/45 Type 98, twin (A-150 design, never built)', caliber_mm=510, elev=(-5, 45))
def build(): return scaled(lent(T, T.build, **N), K, SPEC)
