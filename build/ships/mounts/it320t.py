"""320 mm/44 twin turret, OTO 1934, the superfiring one of each pair on the rebuilt Cavour and Doria classes: it320.py's house a gun narrower, traced off the same photographs and best off the Andrea Doria's after pair from above in dock: the round front, the flanks that run in straight to the rear corners, the ladder there, the flange it stands on. The outside only."""
import it320 as T
from itturret import *
GX = (-1.10, 1.10); SPEC = T.spec(2, '320 mm/44 twin turret, OTO 1934 (Duilio and Cavour classes)', GX, view=2.9, spacing=2.20)
A = T.shell((3.66, 4.0, .05, -6.6, 2.5, .18, 4.6), (3.36, 3.10, .05, -6.75, 2.6, .20, 4.6), (-1.30, 2.27), (1.95, .48), (3.86, .14, 2.05), (2.86, 1.85, 1.90), GX)
def build(): O = T.opts(.84, .9); O.update(ring=(3.98, .26), ladder=-1.75, domes=((0, -2.6, .30, .36),)); return italian(SPEC, A, GX, T.prof(), .160, T.HOOPS, O)
