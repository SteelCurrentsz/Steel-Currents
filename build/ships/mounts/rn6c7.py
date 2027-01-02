"""6-inch/45 Mark VII in the casemates of the Tiger and the Iron Duke: the same rolled shield with a broader port and shuttered slots, the gun with its stepped hoops as one stands at Woolwich. The outside only."""
from rncas import *
L = 5.50; SPEC = spec('6-inch/45 Mark VII, casemate (Tiger and Iron Duke)', 152, L, 6.86, (-7, 15))
def build(): return casemate(SPEC, dict(port=(.36, .74, 1.88), round=.14, slot=(.54, .20, 1.34, 1.66), shutters=1, hood=1, strips=(.84, 1.50), rail=1.18, cradle=.32, guard=(-47, 37), breech=-1.42, prof=[(.262, .84), (.262, 1.62), (.248, 1.64), (.248, 2.36), (.226, 2.38), (.214, 3.10), (.196, 3.12), (.166, 4.5), (.150, L-.34), (.150, L-.26), (.166, L-.20), (.166, L-.04), (.156, L)]))
