"""14-inch/50 triple turret of the Tennessee and California, traced: both forward turrets of USS Tennessee in dry dock at Boston, March 1921, fitted as one house, each at its own train (most corners land within a pixel of the plate), lengths
and heights off the Bureau of Ordnance's catalogue sheet; the heavy dark canvases, the jointed plates and the squared rangefinder heads off the same photograph. The outside only."""
from usold import *
F0 = .12; H1 = F0+2.89; GX = (-1.82, 0, 1.82); T0 = V((0, 2.82, F0+.99)); L = 12.99
H = House3([(3.45, 4.72), (5.05, -1.55), (3.30, -8.36)], [(2.90, 2.60), (4.0, -1.66), (2.26, -8.36)], .0, F0, H1, F0, -7.0, lip=.20, drop=.59, yb=-7.9)
SPEC = dict(name='14-inch/50 Mark 4, triple (Tennessee class)', category='Main battery', caliber_mm=356, bore_length_m=17.78, barrel_count=3, spacing=1.82, trunnion=tuple(T0), muzzle=L, recoil=1.12, elev=(-2, 30), traverse=(-150, 150),
            view=3.3, centre=(-.3, 4.7, 1.8), ortho=30, side=(0, 2.4, 1.3), hero=(-6.2, 6.6, 2.6), hero2=(5.8, 6.4, 3.0), rear=(-5.0, -7.4, 3.0), show=10, clear_r=0, gap=.02, mz=3.0)
PROF = [(.42, .50), (.43, .55), (.44, 1.30), (.505, 1.55), (.510, 1.60), (.512, 4.30), (.505, 4.35), (.488, 4.38), (.470, 5.00), (.450, 5.40), (.444, 5.44), (.425, 5.47), (.380, 7.40), (.335, 9.60), (.300, 11.6), (.290, L-.62), (.306, L-.52), (.318, L-.40), (.318, L-.06), (.308, L)]
def strap(h, H, hi):
    """The jointed strap down the corner between the slanting plate and the side, bolted each edge."""
    for q in (-1, 1):
        A = V((q*H.foot[1][0], H.foot[1][1], F0+.05)); B = V((q*H.head[1][0], H.head[1][1], H.rz(H.head[1][1])-.05)); n = (H.sn(q, 1.)+H.sn(q, -4.)).normalized(); t = (B-A).normalized(); u = t.cross(n); h.bar([A+n*.004, B+n*.004], n, .30, .026); hi and [h.rivets([A+t*.1+u*e+n*.028, B-t*.1+u*e+n*.028], n, .22, .020) for e in (-.11, .11)]
def build():
    return turret(SPEC, H, GX, PROF, (.64, .745, 1.68), L, .178, hoops=((4.34, .508, .035, .007), (5.42, .447, .03, .006)), canvas='hang', bag=(.82, .90, 1.72), collar_=(3.55, .522), seams=(.7, -1.1, -2.9, -4.7, -6.5), arms=(-6.18, F0+2.40, 5.75, .26, (.66, .60, .62)),
                  lugs=((2.6, 1.0), (3.0, -2.1), (1.9, -7.2)), vents=((1.15, -7.1, .20),), hatches=((2.1, -3.8),), scopes=((.9, 1.35), (-2.7, -.6), (2.7, -.6)), rungs=-4.8, extra=strap)
