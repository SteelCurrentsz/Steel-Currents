"""20.3 cm/50 triple turret of the second Satsuma design, never built: the Mogami's 15.5 cm triple (turret155.py) with its guns and house taken up to the 20.3 cm gun. The outside only."""
import turret155 as T
from scaled import *
K = 1.27; SPEC = respec(T.SPEC, K, name='20.3 cm/50 No. 2, triple (design, never built)', caliber_mm=203, bore_length_m=10.15, elev=(-5, 55), recoil=.72)
def build(): return scaled(T.build(), K, SPEC)
