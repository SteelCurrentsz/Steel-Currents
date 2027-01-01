"""The Brooklyn's pattern of the 6-inch/47 triple turret: turret6cl.py says what it is drawn from."""
from turret6cl import *
import turret6cl as A
SPEC = dict(A.SPEC, name='6-inch/47 triple (Brooklyn class)')
def build(): return shape(SPEC, True)
