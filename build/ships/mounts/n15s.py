"""150 mm/50 single, Bofors number 10, of De Ruyter's second position forward: seen in the two photographs of her firing and the one from ahead, its shield of the same plates as the twin's (n15t.py), a gun narrower, shorter and open behind. The outside only."""
from n15t import *
import n15t as N
T0 = V((0, .76, 1.62)); GX = (0,); SPEC = dict(N.SPEC, name='150 mm/50 single, Bofors number 10 (De Ruyter)', barrel_count=1, spacing=0, trunnion=tuple(T0), view=1.95, hero=(-5.5, 7.0, 2.8), hero2=(5.2, 6.8, 3.0), rear=(-4.2, -6.0, 3.4))
A = shell([(-1.62, .98, .90), (-1.50, 1.10, 1.00), (-.98, 1.30, 1.18), (.55, 1.34, 1.16)], (2.26, .30, 1.32), (1.30, 2.40, 1.12), GX, .37, 1.07, .68, (-.98, 2.55), 2.46)
def build(): return turret(SPEC, A, GX, 1.42, 6.75, back=True, eyes=.76, k=.74)
