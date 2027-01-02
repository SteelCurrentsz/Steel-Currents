"""15 cm/55 triple turret of the Yodo of 1943 as designed, never built: the Mogami's 15.5 cm triple (turret155.py) a size down, its guns shorter. The outside only."""
import turret155 as T
from scaled import *
K = .968; SPEC = respec(T.SPEC, K, name='15 cm/55 triple (Yodo design, never built)', caliber_mm=150, bore_length_m=8.25, elev=(-7, 75), muzzle=6.35)
def build():
    L = 6.35/K; P = [(.19, .5), (.195, .54), (.195, 3.10), (.188, 3.16), (.166, 3.20), (.118, L-.30), (.118, L-.18), (.128, L-.10), (.128, L-.03), (.122, L)]
    return scaled(lent(T, T.build, L=L, PROF=P, SPEC=dict(T.SPEC, muzzle=L)), K, SPEC)
