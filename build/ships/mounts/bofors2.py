"""40 mm Bofors twin mounting Mark 1 of the United States Navy; see bofors.py for its parts and where they were drawn from."""
from bofors import *
import mountkit as U
SPEC = dict(name='40 mm Bofors twin, Mark 1 mount', category='Medium AA', caliber_mm=40, bore_length_m=2.25, barrel_count=2, spacing=G, trunnion=(0, -.05, 1.90), muzzle=M, recoil=REC, elev=(-15, 90), traverse=(-180, 180),
            view=.70, centre=(0, .10, 1.18), ortho=5.7, side=(0, .42, .50), hero=(-7.4, 9.4, 4.4), hero2=(7.6, 8.4, 5.0), rear=(-6.0, -8.6, 5.2), show=28, check_elev=True, clear_r=.13, gap=.004, mz=.75, train_check=True)
S = SPEC; T0 = V(S['trunnion'])
def build():
    base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); T = T0; hi = not U.LOD
    stand(base, h, .92); carriage(h, T, 0); bars = pair(g, T, 0, ''); sight(g, T, 0, -1, -.93); sight(g, T, 0, 1, .93)
    station(h, -1, -.94, .62); station(h, 1, .94, .62); chutes(h, T, 0)
    side = lambda q: [(q*.42, .40), (q*1.20, .40), (q*1.20, -1.26), (q*.80, -1.72), (q*.42, -1.72)]
    rear = [(-.42, -1.40), (.42, -1.40), (.42, -1.72), (-.42, -1.72)]
    platform(h, [side(-1), side(1)], [[(q*x, y) for x, y in ((1.20, .40), (1.20, -1.26), (.80, -1.72), (.34, -1.72))] for q in (-1, 1)])
    h.bar([V((-.42, -1.70, .70)), V((.42, -1.70, .70))], -Y, .10, .012)
    for q in (-1, 1):                                          # the brackets that carry the platform out from the turning ring
        for y in (.20, -.40, -.95): h.plate([V((q*x, y, z)) for x, z in ((.38, .47), (.62, .47), (1.17, .70), (1.17, .79), (.38, .79))], Y, .014)
        cub(h, (q*.33, .39, .436), (q*.408, -.60, .60), c=.005); h.bar([V((q*.42, -.60, .56)), V((q*.42, -1.70, .74))], (q, 0, 0), .10, .014)
        m = V((q*.62, -1.22, .60)); h.lathe([(0, 0), (.085, 0), (.085, .03), (.105, .034), (.105, .26), (.09, .275), (0, .28)] if hi else [(0, 0), (.1, 0), (.1, .28), (0, .28)], m, -Y, U.sg(16)); hi and [h.lathe([(.104, z), (.112, z+.004), (.112, z+.014), (.104, z+.018)], m, -Y, 16) for z in (.07, .12, .17, .22)]; h.box((.10, .16, .12), Matrix.Translation(m+V((0, -.14, .06))), c=.01)
        rack(h, V((q*1.185, -.45, 1.42)), (-q, 0, 0)); rack(h, V((q*1.185, -.82, 1.42)), (-q, 0, 0))
        pipe(h, [V((q*.56, -1.50, 1.18)), V((q*.50, -1.30, 1.30)), V((q*.47, -.92, 1.48)), V((q*.46, -.50, 1.56)), V((q*.45, -.24, 1.76)), V((q*.43, -.13, 1.88))], .017); cub(h, (q*.39, -.10, .62), (q*.47, .30, .98), c=.01)
    tank(h, (-.62, -1.52, .80)); cub(h, (.50, -1.66, .80), (.76, -1.40, 1.16), c=.02); h.lathe([(0, 0), (.06, 0), (.06, .02), (.045, .025), (.045, .06), (0, .065)], (.63, -1.53, 1.16), Z, U.sg(12))
    m = [T+V((q*G/2, M, 0)) for q in (-1, 1)]
    return dict(apart=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=m, soot=(1.95, 2.22))
