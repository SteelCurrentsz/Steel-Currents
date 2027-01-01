"""14-inch/45 twin turret, Mark II, the King George V class's B turret: rn14.py's guns and plates in a narrower house, traced through the same two cameras (trace/kg2.py): the Duke of York's from the crane, the Prince of Wales's from her bridge. The outside only."""
import rn14 as T
GX = (-1.22, 1.22); SPEC = T.spec(2, '14-inch/45 Mark II, twin (King George V class)', view=3.2, ortho=33)
A = T.House([(-7.20, 1.08, .90, 2.58), (-6.30, 3.85, 2.72, 2.62), (.20, 4.80, 3.85, 2.84)], (4.42, 3.56, 2.74, 2.60), GX, .645, .44, 1.30)
def build():
    return T.kgv(SPEC, A, GX, dict(ring=4.15, drum=(1.06, -78, 80), rf=(-3.57, -5.45, 5.10, 2.76, .90), step=(-3.30, 3.60), lines=(.55,), rungs=(-2.3,), hatches=((-1.9, -6.0, .24),), peep=(0, 2.16), prof=T.prof(), bore=.1778, hoops=T.HOOPS))
