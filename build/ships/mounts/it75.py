"""75 mm/50 dual-purpose gun of the Cesare Borgia, a ship never built: no photograph of a naval mounting of this gun was found, so it is the 65 mm Ansaldo of the same year (it65.py, off a photograph) taken up in size, its barrel shorter and stouter, its shield roofed over and half closed behind as a cruiser's would be. The outside only."""
import it65 as T
from scaled import *
K = 1.08; N = dict(L=2.93, BR=1.07, HOUSE=True); S0 = dict(T.SPEC, muzzle=2.93, elev=(-10, 75)); SPEC = respec(S0, K, name='75 mm/50 single (Cesare Borgia, never built)', caliber_mm=75, bore_length_m=3.75, barrel_count=1, recoil=.42)
def build(): return scaled(lent(T, T.build, **N), K, SPEC)
