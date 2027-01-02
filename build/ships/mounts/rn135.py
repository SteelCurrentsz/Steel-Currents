"""13.5-inch/45 twin turret, Mark II, of the Iron Duke and of the Tiger, traced off photographs: the Emperor of India's fore turrets from the bow quarter, the Benbow's and the Marlborough's from close ahead, a Conqueror turret in the makers' pit from the side; the plan is the Iron Duke's own.
The outside only."""
from rnold import *
GX = (-1.143, 1.143); L = 11.05
SPEC = dict(name='13.5-inch/45 Mark V, twin turret (Iron Duke class, Tiger)', category='Main battery', caliber_mm=343, bore_length_m=15.4, barrel_count=2, spacing=1.143, trunnion=(0, 2.55, .94), muzzle=L, recoil=1.10, elev=(-3, 20), traverse=(-150, 150),
            view=3.1, centre=(-.3, 3.8, 1.6), ortho=30, side=(0, 2.2, 1.3), hero=(-6.2, 6.4, 3.0), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.0, 3.6), show=12, clear_r=0, gap=.02, mz=2.8)
K = 5; A, B, C, D, G = (1.95, 3.42), (3.28, 1.75), (3.50, -.1), (2.78, -5.55), (.55, -6.32); a, b, c, d, g = (2.28, 4.24), (3.92, 2.05), (4.16, -.05), (3.12, -5.78), (.70, -6.62)
ro = [A]+bez(A, (2.78, 2.70), B, K)+[B]+bez(B, (3.45, .9), C, 3)+[C, D, G]; fo = [a]+bez(a, (3.32, 3.28), b, K)+[b]+bez(b, (4.13, 1.0), c, 3)+[c, d, g]; ro, fo = between(ro, fo, len(ro)-3, 3)
W = Crowned(ro, fo, (1.86, 2.14), -5.55, [(3.42, .20), (1.75, .30), (-.1, .38), (ro[-4][1], .48), (-5.55, .30), (-6.32, .12)])
RIB = ro[-4][1]
def build():
    return old(SPEC, W, GX, dict(ring=4.25, pw=.64, rf=(-4.55, 2.25, .80, 3.14), hood=(.50, .40, 1.0), hoods=((0, 3.02), (2.18, 2.35), (-2.18, 2.35)), ribs=(-.1, RIB), lids=((1.6, -1.5), (-1.6, -1.5)), domes=((0, -2.2, .22),), vents=((2.55, -2.3, .14),), back=0,
        butts=(-.45, -3.1), rungs=(-4.9,), grabs=((-.9, -2.7, .72),), ears=(), eyes=((2.7, .4), (2.2, -5.1)), rail=(-.2, -5.6), sack=(2.22, .55, .30, 1.2), cuff=(1.45, .56, 2.95, .525), seed=11,
        prof=[(.455, .4), (.474, .46), (.474, 3.80), (.483, 3.84), (.483, 4.00), (.448, 4.06), (.412, 6.50), (.405, 6.56), (.345, L-1.9), (.318, L-.62), (.316, L-.50), (.332, L-.30), (.334, L-.05), (.326, L)], bore=.1715, rings=(.215, .25, .29)))
