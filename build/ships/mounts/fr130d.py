"""130 mm/45 twin turret, Modele 1932: the two lighter ones the Dunkerque carried amidships, taken as one half of her big quadruple turret (one slot, one pair of guns, the same laid-back face with its cut corners), for want of a photograph that shows one near to. The outside only."""
from fr130 import *
SPEC = spec('130 mm/45 twin turret, Modele 1932 (Dunkerque class)', 2, 1.75, view=1.95, centre=(0, 1.0, 1.7), ortho=15)
def build(): return turret(SPEC, (0,), 1.72, .74, -2.55, 2.20, False)
