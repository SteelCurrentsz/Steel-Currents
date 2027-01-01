"""12-inch/50 triple turret of the Alaska and Guam, traced: one house fitted to two photographs, USS Hawaii from her bridge in January 1947 and USS Guam from ahead at Pearl Harbor in February 1945, both cameras worked out (every mark lands within
two pixels), lengths and heights off the Bureau of Ordnance's catalogue sheet; the roof's welded straps, its tall periscopes and the rangefinder's wings off the Hawaii, canvas, rungs, hoods and raft off the Guam. The outside only."""
from usturret import *
from flatturret import floatr
F0 = .12; H1 = F0+2.72; GX = (-2.47, 0, 2.47); T0 = V((0, 2.44, F0+1.17)); L = 11.43
H = House3([(3.77, 4.57), (4.99, 0), (3.45, -7.72)], [(4.03, 2.61), (4.64, -.04), (3.02, -7.72)], .29, F0, H1, F0+.50, -6.0, lip=.20, drop=.22, yb=-.14)
SPEC = dict(name='12-inch/50 Mark 8, triple (Alaska class)', category='Main battery', caliber_mm=305, bore_length_m=15.24, barrel_count=3, spacing=2.47, trunnion=tuple(T0), muzzle=L, recoil=.91, elev=(-2, 45), traverse=(-150, 150),
            view=3.2, centre=(-.3, 4.2, 2.0), ortho=28, side=(0, 2.0, 1.3), hero=(-6.1, 6.2, 2.9), hero2=(5.7, 6.0, 3.2), rear=(-4.9, -7.0, 3.3), show=10, clear_r=0, gap=.02, mz=3.0)
PROF = [(.37, .70), (.38, .75), (.38, 2.40), (.476, 2.62), (.482, 2.66), (.482, 3.55), (.476, 3.60), (.455, 3.63), (.440, 4.30), (.412, 5.00), (.406, 5.04), (.388, 5.07), (.335, 7.20), (.285, 9.30), (.250, 10.9), (.246, L-.20), (.244, L)]
def roof(h, H, hi):
    """The Hawaii's roof: two broad welded straps across it with their studs in pairs, the seam aft, two tall periscopes and a stout one ahead, hatches; the raft on each side."""
    for y in (-.42, -3.52):
        x = H.half(y, H1)-.05; h.bar([V((-x, y, H1+.001)), V((x, y, H1+.001))], Z, .42, .014); hi and [h.rivet(V((u+e, y+f, H1+.014)), Z, .026) for u in [-x+.30+(2*x-.6)*i/4 for i in range(5)] for e in (-.08, .08) for f in (-.10, .10)]
    x = H.half(-5.7, H1); seam(h, V((-x+.05, -5.7, H1)), V((x-.05, -5.7, H1)), Z); seam(h, V((0, -5.7, H1)), V((0, -7.9, H1)), Z)
    for q in (-1, 1):
        h.bar([V((q*(H.half(y, H1)-.18), y, H1+.001)) for y in (-.45, -3.5)], Z, .30, .012); k = 20 if hi else 8; h.lathe([(.125, 0), (.125, .03), (.105, .04), (.105, .80), (.125, .82), (.125, .92), (0, .94)], V((q*1.13, -4.82, H1)), Z, k); h.box((.13, .09, .02), F_(V((q*1.13, -4.82+.118, H1+.86)), Y, Z), 'glass')
        hatch(h, (q*2.2, -2.0, H1), .82, .82); cowl(h, (q*2.3, -6.9, H1), .20, .28); floatr(h, H.F(q, -2.35, F0+1.52), 2.15, 1.15, .18)
    h.lathe([(.20, 0), (.20, .04), (.17, .06), (.17, .34), (.15, .36), (0, .36)], V((.98, .64, H.rz(.64))), Z, 24 if hi else 8); h.box((.20, .11, .02), F_(V((.98, .64+.160, H.rz(.64)+.24)), Y, Z), 'glass')
def build():
    return build3(SPEC, H, T0, GX, PROF, (.66, .96, 2.28), (.90, 1.02, 2.20), .86, ((3.58, .479, .035, .007), (5.03, .406, .03, .006)), (2.52, .490), L, (-3.58, -1.235, 1.235, 3.58), ((2.05, 1.95, .72), (.72, 1.42, .95)), (-7.05, -4.78, .12, 1.42, 2.55), ring_=4.45, roof=roof, neck_=(1.35, .44), cr=1.5, bore=.1524, bare=True, ropes=False)
