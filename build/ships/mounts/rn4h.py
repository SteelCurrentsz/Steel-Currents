"""4-inch/45 Mark V anti-aircraft gun on its HA Mark III mounting, of the Repulse: rnha.py's bigger size, with the layers' steps, the loading tray and the dial's round plate that its photographs show. The outside only."""
from rnha import *
L = 3.42
SPEC = dict(name='4-inch/45 Mark V, HA Mark III (Repulse)', category='Dual-purpose', caliber_mm=102, bore_length_m=4.57, barrel_count=1, spacing=0, trunnion=(0, -.02, 1.86), muzzle=L, recoil=.38, elev=(-5, 80), traverse=(-180, 180),
            view=1.3, centre=(0, .5, 1.35), ortho=8.8, side=(0, .6, 1.3), hero=(-4.7, 5.2, 2.0), hero2=(4.7, 5.1, 2.2), rear=(-3.7, -5.0, 2.3), show=30, clear_r=0, gap=.006, mz=1.4)
def build(): return ha(SPEC, 1.24, dict(zp=1.02, cradle=.20, prof=[(.13, .3), (.158, .32), (.156, .90), (.146, .93), (.140, 1.5), (.110, 2.5), (.088, L-.14), (.086, L-.10), (.098, L-.07), (.098, L-.01), (.092, L)], bore=.051, breech=(.19, .20, -1.20, -.84), stand=1, disc=1, rails=1))
