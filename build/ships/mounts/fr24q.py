"""240 mm/55 quadruple turret of the Conde, a design never built: the Dunkerque's 330 mm four-gun turret (fr33.py) taken down in size, as the same yards would have drawn it. The outside only."""
import fr33 as T
from scaled import *
K = .79; SPEC = respec(T.SPEC, K, name='240 mm/55 quadruple turret (Conde, never built)', caliber_mm=240, bore_length_m=13.2, elev=(-5, 35))
def build(): return scaled(T.build(), K, SPEC)
