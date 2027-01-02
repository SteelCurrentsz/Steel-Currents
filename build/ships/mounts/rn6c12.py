"""6-inch/45 Mark XII in the casemates of the Warspite and the Revenge: the shield as the Warspite's stands in her photograph after Jutland. The outside only."""
from rncas import *
L = 5.55; SPEC = spec('6-inch/45 Mark XII, casemate (Queen Elizabeth and Revenge classes)', 152, L, 6.86, (-7, 20))
def build(): return casemate(SPEC, dict(port=(.33, .70, 1.96), slot=(.50, .17, 1.20, 1.66), strips=(.68, 1.35, 1.98), rail=1.15, cradle=.30, guard=(-47, 33), breech=-1.45, prof=[(.240, .84), (.240, 1.9), (.228, 1.93), (.205, 2.7), (.172, 4.2), (.150, L-.40), (.148, L-.30), (.160, L-.22), (.160, L-.03), (.152, L)]))
