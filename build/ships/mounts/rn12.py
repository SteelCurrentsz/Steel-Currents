"""12-inch/45 twin turret of the Agincourt, her makers' own mounting, traced off photographs: her after turrets from her superstructure, the guns being lifted out beside a bare house, her whole port side twice. Tall upright sides rolled round ahead, a roof that climbs to the back.
The outside only."""
from rnold import *
GX = (-1.06, 1.06); L = 9.95
SPEC = dict(name='12-inch/45 Mark XIII, twin turret (Agincourt)', category='Main battery', caliber_mm=305, bore_length_m=13.7, barrel_count=2, spacing=1.06, trunnion=(0, 1.75, 1.10), muzzle=L, recoil=1.0, elev=(-5, 13.5), traverse=(-150, 150),
            view=2.9, centre=(-.3, 3.2, 1.7), ortho=27, side=(0, 1.9, 1.4), hero=(-6.2, 6.4, 3.0), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.0, 3.6), show=12, clear_r=0, gap=.02, mz=2.7)
K = 7; A, B, C, D, G = (2.10, 3.32), (3.62, .85), (3.74, -.35), (3.16, -5.40), (.9, -5.90); a, b, c, d, g = (2.24, 3.66), (3.82, .95), (3.95, -.30), (3.34, -5.52), (1.0, -6.05)
ro = [A]+bez(A, (3.18, 2.45), B, K)+[B, C, D]+bez(D, (2.35, -5.80), G, 4)+[G]; fo = [a]+bez(a, (3.36, 2.66), b, K)+[b, c, d]+bez(d, (2.50, -5.95), g, 4)+[g]; i = ro.index(C); ro, fo = between(ro, fo, i, 3); RIB = ro[i+2][1]
W = Crowned(ro, fo, (1.98, 2.78), -5.40, [(3.32, .10), (.85, .16), (-5.40, .16), (-5.9, .08)])
def build():
    return old(SPEC, W, GX, dict(ring=4.15, pw=.60, p0=.10, rf=(-4.35, 2.55, .62, 3.42), hood=(.46, .42, 1.05), hoods=((0, 2.70), (2.25, 2.05), (-2.25, 2.05)), ribs=(-.35, RIB), lids=((1.7, -1.6), (-1.7, -1.6)), domes=((0, -1.7, .20),), vents=((2.7, -2.3, .13),), back=0,
        butts=(-.45, -3.0), rungs=(-4.5,), grabs=((-.9, -2.6, .68),), ears=(), eyes=((2.9, .2), (2.5, -5.0)), rail=(-.2, -5.5), sack=(2.45, .50, .30, 1.2), cuff=(1.70, .51, 3.05, .475), seed=21,
        prof=[(.405, .4), (.428, .46), (.428, 3.75), (.437, 3.79), (.437, 3.95), (.398, 4.01), (.372, 6.10), (.332, 6.18), (.300, 8.20), (.270, L-.60), (.268, L-.45), (.300, L-.22), (.302, L-.05), (.294, L)], bore=.1525, rings=(.20, .235, .265)))
