"""14 cm/50 3rd Year Type on the light cruisers' upper decks (Tenryu, Kitakami, Yubari) and the Hosho's: the gun and mounting off the Mutsu's at Kure (jpgun14.py), in the deep box of a shield the cruisers' photographs show. The outside only."""
from jpgun14 import *
L = 5.95; SPEC = spec('14 cm/50 3rd Year Type, shielded (Tenryu, Kitakami, Yubari, Hosho)', L, (-7, 30), category='Main battery', traverse=(-150, 150), view=1.9)
def build(): return gun14(SPEC, dict(R=1.2, z0=.98, prof=PROF, shield=box(1.34, 1.12, -.78, .98, 2.36, 2.52, (.72, .17, 1.72, 2.02))))
