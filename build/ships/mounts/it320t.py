"""320 mm/44 twin turret, OTO 1934, the superfiring pair of the rebuilt Italian battleships: it320.py's house a gun narrower, off the same photographs. The outside only."""
import it320 as T
from itturret import *
GX = (-1.143, 1.143); SPEC = T.spec(2, '320 mm/44 twin turret, OTO 1934 (Duilio and Cavour classes)', GX, view=2.9); A = T.shell(.84, GX)
def build(): O = T.opts(.84, .9); O.update(box=(-5.62, 1.72+T.DZ, 4.35, .92, .62, .24), ring=(4.45, .28), domes=((0, -1.55, .34, .46),)); return italian(SPEC, A, GX, T.prof(), .160, T.HOOPS, O)
