"""31 cm/50 triple turret of the B-65 class cruisers, never built: on the lines of the Yamato's (turret46.py), which the same office drew in the same years, taken down to its calibre. The outside only."""
import turret46 as T
from scaled import *
K = .70; SPEC = respec(T.SPEC, K, name='31 cm/50 Type 0, triple (B-65 class, never built)', caliber_mm=310, bore_length_m=15.5, elev=(-5, 45), muzzle=12.1, hero=(-6.2, 6.4, 2.9))
def build(): L = 12.1/K; return scaled(lent(T, T.build, L=L, SPEC=dict(T.SPEC, muzzle=L)), K, SPEC)
