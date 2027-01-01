"""21-inch quadruple torpedo tubes, Mark 12, of the destroyers between the wars and the early war: four of tubes21.py's barrels on the same stand. The outside only."""
import tubes21 as T
from tubes21t import few
LN = [(i-1.5)*T.D for i in range(4)]
SPEC = dict(T.SPEC, name='21-inch quadruple torpedo tubes, Mark 12', barrel_count=4, view=.96)
def build(): return few(LN, SPEC)
