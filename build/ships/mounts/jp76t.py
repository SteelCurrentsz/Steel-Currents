"""7.6 cm/60 twin, Type 98, of the Agano class: the one close photograph shows its shield on the Noshiro's deck abaft her second turret, a deep round-browed one open behind; the gun is the 10 cm/65's smaller sister and the mounting was drawn on the same lines, so the guns, slots and gear follow those (jp89.py, jp100.py). The outside only."""
import jp89 as A
from scaled import *
K = .74; GX = (-.36, .36); L = 3.55/K
def prof(L): return [(.145, .60), (.145, 1.10), (.132, 1.14), (.118, 2.0), (.112, 2.04), (.078, L-.24), (.076, L-.16), (.088, L-.10), (.088, L-.03), (.082, L)]
def sec(k=9): return [(1.50, A.ZB), (1.56, .95), (1.50, 1.45)]+[(.40+1.02*math.cos(a), 1.78+1.02*math.sin(a)) for a in [lerp(.05, pi/2, i/k) for i in range(k+1)]]+[(-.55, 2.78)]
S0 = dict(A.SPEC, muzzle=L, spacing=.36); SPEC = respec(S0, K, name='7.6 cm/60 Type 98 twin (Agano class)', caliber_mm=76, bore_length_m=4.777, recoil=.30, elev=(-10, 90))
def build(): return scaled(lent(A, A.build, L=L, GX=GX, SPEC=S0, sec=sec, PROF=prof, BORE=.038/K), K, SPEC)
