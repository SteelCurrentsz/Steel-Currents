"""14 cm/50 3rd Year Type in the casemates of the Nagato, Ise and the battleships designed after them: the Mutsu's, which stands in the museum at Kure, its cut drum of a shield round it (jpgun14.py). The outside only."""
from jpgun14 import *
L = 5.95; SPEC = spec('14 cm/50 3rd Year Type, casemate (Nagato and Ise classes)', L, (-7, 35))
def build(): return gun14(SPEC, dict(R=1.10, z0=1.16, prof=PROF, shield=drum(1.10, 1.16, 2.30, 1.95, .34, (.78, .15, 1.58, 1.90))))
