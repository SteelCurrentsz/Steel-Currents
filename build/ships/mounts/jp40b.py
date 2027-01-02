"""40 mm/60 Type 5 twin: the Navy's copy of the Bofors, which got no further than singles; the twin that the Yodo, Mogami and Satsuma carry in the game is two of the guns, off the lettered side view of the one it was copied from (bof1.py), in the cheeks, seats and sights of the 25 mm mountings. The outside only."""
from jpha import *
import bof1 as F40
from jp25 import sight
L = F40.L; GX = (-.24, .24); T0 = V((0, -.05, 1.42))
SPEC = dict(name='40 mm/60 Type 5 twin (design)', category='Light AA', caliber_mm=40, bore_length_m=2.25, barrel_count=2, spacing=.24, trunnion=tuple(T0), muzzle=L, recoil=.20, elev=(-10, 85), traverse=(-180, 180),
            view=1.25, centre=(0, .5, 1.2), ortho=8.4, side=(0, .8, 1.1), hero=(-3.9, 5.0, 2.5), hero2=(3.9, 5.0, 2.5), rear=(-3.4, -4.8, 2.9), show=24, check_elev=True, clear_r=0, gap=.005, mz=1.3)
def build():
    S = SPEC; hi, _t, base, h, c, g = start(S); sg = U.sg; h.dome = base.dome = 4; kk = 6 if hi else 3; ZT = T0.z; W = .50; cb = .012 if hi else 0
    base.lathe([(.3, 0), (1.02, 0), (1.02, .03), (.93, .045), (.91, .12), (.3, .12)], (0, 0, 0), Z, sg(72)); hi and bolts(base, (0, 0, .031), Z, .975, 28, .015, .013); h.lathe([(0, .13), (.90, .13), (.92, .15), (.92, .22), (.86, .26), (0, .26)], (0, 0, 0), Z, sg(68))
    for q in (-1, 1):
        bracket(h, q*W, [(-.52, .26), (-.24, .78), (-.20, ZT-.05), (-.15, ZT+.09), (.05, ZT+.09), (.11, ZT-.05), (.14, .78), (.44, .26)], .055, .12, q); h.lathe([(0, 0), (.12, 0), (.12, .03), (.075, .05), (0, .05)], V((q*(W+.027), T0.y, ZT)), X*q, sg(24)); hi and bolts(h, V((q*(W+.057), T0.y, ZT)), X*q, .10, 8, .010, .009)
        x = W+.34; h.lathe([(0, 0), (.14, 0), (.14, .06), (.09, .10), (0, .10)], V((q*(W+.03), .05, .86)), X*q, sg(24)); h.bar([V((q*(W+.08), .05, .86)), V((q*x, .36, .88))], Z, .10, .08); h.lathe([(0, -.10), (.09, -.10), (.10, -.06), (.10, .06), (.05, .10), (0, .10)], V((q*x, .38, .90)), Z, sg(20)); wheel(h, V((q*x, .38, 1.05)), Z, .17, 4, w=.014); h.lathe([(0, 0), (.022, 0), (.022, .14), (0, .14)], V((q*x, .38, .92)), Z, sg(10))
        P = [V((q*.60, .70, .30)), V((q*1.28, .58, .30)), V((q*1.28, -1.05, .30)), V((q*.60, -1.05, .30))]; h.plate(P, Z, .022, 'tread'); h.tube(P, .014, kk, closed=True); [h.bar([V((q*.60, y, .24)), V((q*1.24, y, .28))], Z, .08, .04) for y in (-.70, .0, .45)]; pad(h, V((q*(x+.05), -.38, .78)), post=.46, a=.17, rest=.28)
        a = V((q*x, .42, ZT+.50)); h.tube([V((q*(W+.03), -.02, ZT+.04)), V((q*x, .10, ZT+.10)), V((q*x, .36, ZT+.22)), a-Z*.17], .016, kk, 'dark'); sight(h, a, hi, .17); h.lathe([(0, 0), (.10, 0), (.135, .03), (.135, .07), (.10, .11), (0, .14)], V((q*x, .10, ZT+.10)), Z, sg(26)); h.lathe([(0, 0), (.055, 0), (.055, .012), (0, .012)], V((q*x, -.03, ZT+.16)), -Y, sg(16), 'white')
    h.box((2*W-.06, .07, .36), F_(V((0, .36, .26)), Z, Y), c=cb); bars = []
    g.lathe([(0, -W+.07), (.06, -W+.07), (.06, W-.07), (0, W-.07)], T0, X, sg(16)); g.box((.84, .36, .05), F_(T0+V((0, -.02, -.24)), Z, Y), c=cb)
    for n_, x in zip('LR', GX): b = F40.gun40(g, T0, 'Barrel_Recoil_'+n_, sg, hi, True, x, 0); bars.append(b)
    return dict(apart=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.3, L-.01))
