"""40 mm Bofors quadruple mounting Mark 2 of the United States Navy; see bofors.py for its parts and where they were drawn from."""
from bofors import *
import mountkit as U
D2 = .762                                                       # half the 60 inches between the two pairs
SPEC = dict(name='40 mm Bofors quadruple, Mark 2 mount', category='Medium AA', caliber_mm=40, bore_length_m=2.25, barrel_count=4, spacing=G, trunnion=(0, -.05, 1.90), muzzle=M, recoil=REC, elev=(-15, 90), traverse=(-180, 180),
            view=.80, centre=(0, .10, 1.10), ortho=5.7, side=(0, .42, .50), hero=(-6.6, 10.2, 5.2), hero2=(7.6, 8.4, 5.0), rear=(-6.0, -8.6, 5.2), show=28, check_elev=True, clear_r=.13, gap=.004, mz=.75, train_check=True)
S = SPEC; T0 = V(S['trunnion'])
def build():
    base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); T = T0; hi = not U.LOD; bars = []
    stand(base, h, 1.04)
    for q, t in ((-1, 'L'), (1, 'R')):
        carriage(h, T, q*D2); bars += pair(g, T, q*D2, t); sight(g, T, q*D2, q, q*.98); station(h, q, q*(D2+.99), .62); chutes(h, T, q*D2)
        # the platform outboard of a pair, its rail, the brackets under it
        xo = D2+1.24; platform(h, [[(q*(D2+.42), .40), (q*xo, .40), (q*(xo-.02), -.70), (q*(xo-.46), -1.72), (q*(D2+.42), -1.72)]], [[(q*xo, .40), (q*(xo-.02), -.70), (q*(xo-.46), -1.72), (q*(D2+.34), -1.72)]])
        for y, w_ in ((.20, .06), (-.40, .06), (-.95, .20)): h.plate([V((q*x, y, z)) for x, z in ((D2+.38, .47), (D2+.62, .47), (xo-w_, .70), (xo-w_, .79), (D2+.38, .79))], Y, .014)
        rack(h, V((q*(xo-.03), -.18, 1.42)), (-q, 0, 0)); rack(h, V((q*(xo-.03), -.53, 1.42)), (-q, 0, 0))
        n = V((-q*1.02, .44, 0)).normalized(); rack(h, V((q*(xo-.225), -1.14, 1.42)), n)
        for e in (-1, 1): cub(h, (q*D2+e*.33-.012, .39, .436), (q*D2+e*.408-.012*(e < 0), -.60, .60), c=.005); h.bar([V((q*D2+e*.42, -.60, .56)), V((q*D2+e*.42, -1.70, .74))], (e, 0, 0), .10, .014)
        h.bar([V((q*D2-.42, -1.70, .70)), V((q*D2+.42, -1.70, .70))], -Y, .10, .012)
        for e in (-1, 1): pipe(h, [V((e*.16, -1.42, 1.22)), V((q*(D2-.47)*.7+e*.02, -1.25, 1.36)), V((q*(D2-.47)+e*.012, -.92, 1.48)), V((q*(D2-.46)+e*.012, -.50, 1.56)), V((q*(D2-.45), -.24, 1.76)), V((q*(D2-.43), -.13, 1.88))], .016) if e == q else None
        m = V((q*.17, -1.18, .56)); h.lathe([(0, 0), (.085, 0), (.085, .03), (.105, .034), (.105, .26), (.09, .275), (0, .28)] if hi else [(0, 0), (.1, 0), (.1, .28), (0, .28)], m, -Y, U.sg(16)); hi and [h.lathe([(.104, z), (.112, z+.004), (.112, z+.014), (.104, z+.018)], m, -Y, 16) for z in (.07, .12, .17, .22)]; h.box((.10, .16, .12), Matrix.Translation(m+V((0, -.14, .06))), c=.01)
    # the bed the two carriages stand on: a deep frame wider than its ring, holed along its face, the round shaft from pair to pair, the platform between them
    cub(h, (-D2-.44, .47, .433), (D2+.44, -.72, .468), c=.006); w = D2+.44
    for y, n in ((.47, Y), (-.72, -Y)): h.bar([V((-w, y, .40)), V((w, y, .40))], n, .13, .014); h.bar([V((-w, y, .468)), V((w, y, .468))], n, .02, .05); h.bar([V((-w, y, .335)), V((w, y, .335))], n, .02, .05)
    cub(h, (-.20, .44, .47), (.20, .59, .72), c=.02); hi and [bolt(h, (x, .59, z), Y, .020, .02) for x in (-.13, 0, .13) for z in (.53, .66)]
    h.lathe([(0, -.42), (.042, -.42), (.042, .42), (0, .42)], (0, .30, 1.02), X, U.sg(14)); h.lathe([(0, 0), (.13, 0), (.145, .012), (.145, .15), (.13, .162), (0, .162)], (-.36, .30, 1.02), X, U.sg(22)); hi and bolts(h, (-.198, .30, 1.02), X, .10, 8, .010, .009); h.lathe([(0, 0), (.11, 0), (.11, .06), (.085, .065), (.085, .10), (0, .10)], (.37, .30, 1.02), -X, U.sg(18))
    h.lathe([(0, -1.60), (.020, -1.60), (.020, 1.60), (0, 1.60)], (0, .66, .93), X, 8 if hi else 4, 'rail')
    platform(h, [[(-.34, -.12), (.34, -.12), (.34, -1.72), (-.34, -1.72)]], [[(-.40, -1.72), (.40, -1.72)]]); [h.bar([V((x, -.12, .74)), V((x, -1.70, .74))], (0, 0, -1), .05, .10) for x in (-.24, .24)]; h.plate([V((x, -.12, z)) for x, z in ((-.30, .47), (.30, .47), (.30, .79), (-.30, .79))], Y, .014)
    tank(h, (0, -1.50, .80), .50, .30, .46)
    cub(h, (-.28, .02, .468), (.28, -.10, 1.24), c=.015); cub(h, (-.22, .10, .80), (.06, .02, 1.16), c=.012); hi and [h.lathe([(0, 0), (.028, 0), (.028, .02), (.014, .024), (.014, .05), (0, .05)], (x, .10, 1.08), Y, 12, 'dark') for x in (-.16, -.08, 0)]
    m = [T+V((q*D2+e*G/2, M, 0)) for q in (-1, 1) for e in (-1, 1)]
    return dict(apart=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=m, soot=(1.95, 2.22))
