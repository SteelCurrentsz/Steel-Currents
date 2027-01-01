"""14-inch/45 twin turret, Mark II, the King George V class's B turret: rn14.py's guns and plates in a narrower house, off the same photographs and this game's own earlier one. The outside only."""
import rn14 as T
GX = (-1.22, 1.22); SPEC = T.spec(2, '14-inch/45 Mark II, twin (King George V class)', view=3.2, ortho=33)
A = T.House([(-7.10, 1.20, 1.00, 2.58), (-6.50, 2.70, 2.40, 2.60), (-5.70, 3.75, 3.30, 2.64), (.20, 4.50, 3.72, 2.82)], (4.25, 3.50, 2.72, 2.60), GX, .64, .50, .98)
def build():
    return T.kgv(SPEC, A, GX, dict(ring=4.15, drum=(1.06, -78, 80), butts=(-2.75,), ears=((2.9, 1.60, .25),), rf=(-4.15, 2.06, 5.10, .78, .50), straps=(1.15, -1.45, -3.55, -5.55), long=(0,), rungs=(-.9,), grabs=((-1.5, -2.4, 1.35),), lugs=(.9, -5.2), hatches=((2.2, -2.5),), vents=((3.0, -.5, .22), (1.1, -4.6, .20)),
        domes=((0, 2.6, .24),), eyes=((3.1, 1.9), (3.0, -5.1)), booth=-6.2, door=1.75, peep=(0,), rows=(-.5, .5, 2.05, -2.05), prof=T.prof(), bore=.1778, hoops=T.HOOPS, band=(1.35, 2.45, .508)))
