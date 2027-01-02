"""254 mm/53 triple turret of the Napoli, a design never built: the rebuilt Doria's 320 mm triple (it320.py) taken down in size, its guns longer. The outside only."""
import it320 as T
from itturret import *
from scaled import *
K = .80; L = 13.9; S0 = dict(T.SPEC, muzzle=L); SPEC = respec(S0, K, name='254 mm/53 triple turret (Napoli, never built)', caliber_mm=254, bore_length_m=13.46, elev=(-5, 35) if 0 else (-5, 30))
def prof(): return [(.415, .50), (.427, .62), (.427, 3.16), (.400, 3.20), (.374, 5.60), (.335, 7.60), (.255, 12.2), (.240, L-.46), (.250, L-.40), (.290, L-.30), (.292, L-.05), (.282, L)]
def build(): return scaled(italian(S0, T.A, T.GX, prof(), .1588, T.HOOPS, T.opts(1.0, 1.15)), K, SPEC)
