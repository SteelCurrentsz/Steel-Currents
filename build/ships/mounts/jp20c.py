"""20 cm/50 3rd Year Type No. 1 in the Akagi's and Kaga's casemates: no photograph of the mounting itself has been found, so the shield is the casemates' of the day taken up to the gun (rncas.py), the gun off the Kako's, whose single mounts carried the same one. The outside only."""
import rncas as C
from scaled import *
K = 1.28; L = 7.9/K; S0 = C.spec('', 200, L, 10.0/K, (-5, 25)); SPEC = respec(S0, K, name='20 cm/50 3rd Year Type No. 1, casemate (Akagi, Kaga)', caliber_mm=200, bore_length_m=10.0, trunnion=(0, .30*K, 1.22*K), recoil=.66, view=2.3)
def build(): return scaled(C.casemate(S0, dict(ped=.47, H=2.42, port=(.36, .72, 2.24), round=.22, slot=(.55, .20, 1.30, 1.64), hood=1, strips=(.80, 1.46, 2.0), rail=1.18, cradle=.31, guard=(-47, 33), breech=-1.48, prof=[(.262, .84), (.262, 1.9), (.248, 1.93), (.230, 2.9), (.212, 2.94), (.140, L-.38), (.136, L-.28), (.152, L-.18), (.154, L-.05), (.146, L)])), K, SPEC)
