"""3-inch/62 single gunhouse of the Leviathan, a ship that was never built: the game's own little round-backed house, drawn over in the manner of the British houses of 1945 (the folded face, the lidded sights, the rungs), with a slot over its roof for the gun's high lift. The outside only."""
from cutturret import *
GX = (0,); L = 4.0; H0, H = .30, 2.12; Y0 = .10
SPEC = dict(name='3-inch/62 single gunhouse (Leviathan, never built)', category='Dual purpose', caliber_mm=76, bore_length_m=4.72, barrel_count=1, spacing=0, trunnion=(0, Y0, 1.42), muzzle=L, recoil=.34, elev=(-10, 85), traverse=(-180, 180),
            view=1.3, centre=(0, .7, 1.2), ortho=10, side=(0, .7, .9), hero=(-4.0, 4.6, 2.2), hero2=(3.9, 4.5, 2.4), rear=(-3.1, -4.4, 2.8), show=18, clear_r=0, gap=.008, mz=1.2)
foot = [(0, 1.42), (.90, 1.40)]+arc(.94, .98, .36, .36, .25, pi/2, 5)+[(1.30, .0)]+arc(0, -.1, 1.28, 1.22, pi/2+.10, pi, 9)
roof = [(0, 1.20), (.78, 1.18)]+arc(.80, .84, .34, .30, .25, pi/2, 5)+[(1.16, .0)]+arc(0, -.1, 1.14, 1.10, pi/2+.10, pi, 9)
W = Cut(foot, roof, H0, H, (1.30, .96), .55, [(0, .27)], 1.00, -.47)
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); sg = U.sg; R = .52; kk = 6 if hi else 3
    base.lathe([(.9, 0), (1.34, 0), (1.34, .04), (1.27, .055), (1.26, .17), (.9, .17)], (0, 0, 0), Z, sg(64)); hi and bolts(base, (0, 0, .042), Z, 1.305, 32, .013, .012)
    h.lathe([(1.0, .15), (1.20, .15), (1.22, H0+.03), (1.0, H0+.03)], (0, 0, 0), Z, sg(56)); W.solid(h); W.lips(h, .075, .028); h.tube(W.ring(0), .012, kk); [h.rivets(W.ring(v), lambda p: V((p.x, p.y+.2, .3)).normalized(), .13, .011) for v in (.04, .96)]
    E = [p for p in W.cut if p.z < H-.01]; c_ = sum(W.cut, V())/len(W.cut); E = sorted(E, key=lambda p: math.atan2(p.x, -(p.z-c_.z))); h.tube(E, .010, kk); h.rivets([p.lerp(c_, .06) for p in E], W.nf, .13, .011)
    for q in (-1, 1):
        # the lidded sight in the face, the box of another on the roof
        F = F_(W.face(q*.62, 1.56), W.nf, W.uf); h.box((.36, .30, .04), F, c=.012 if hi else 0); h.box((.26, .18, .012), F @ Matrix.Translation(V((0, -.01, .038))), 'glass'); h.box((.40, .025, .14), F @ Matrix.Translation(V((0, .17, 0))), c=.005 if hi else 0); hi and [hexb(h, F @ V((a*.155, b*.125, .04)), W.nf, .009, .008, False) for a in (-1, 1) for b in (-1, 1)]
        h.box((.30, .38, .22), Matrix.Translation(V((q*.68, .34, H))), c=.03 if hi else 0); h.box((.20, .10, .012), F_(V((q*.68, .534, H+.12)), Y, Z), 'glass'); h.box((.34, .44, .02), Matrix.Translation(V((q*.68, .36, H+.22))), c=.005 if hi else 0)
        rail_rungs(h, W, q, -.72); D, n = W.wall(q, .20, .46); M = F_(D, n, Z-n*n.z); h.box((.46, .98, .03), M, c=.02 if hi else 0); hi and [hexb(h, M @ V((a*.20, b, .03)), n, .010, .009, False) for a in (-1, 1) for b in (-.44, -.15, .15, .44)]; grab(h, M @ Matrix.Translation(V((0, .2, .03))), .16, .05, .009)
        cowl(h, V((q*.72, -.42, H)), .09, .15); eye(h, V((q*.86, -.02, H)), Z, Y, .05); eye(h, V((q*.62, -.84, H)), Z, Y, .05); h.tube([V((q*.98, -.05, H-.01)), V((q*.98, -.05, H+.10)), V((q*.90, -.52, H+.10)), V((q*.90, -.52, H-.01))], .012, kk, 'rail'); strapwall(h, W, q, -.28)
    h.bar([V((-1.02, -.53, H)), V((1.02, -.53, H))], Z, .11, .012); hi and h.rivets([V((-.96, -.53, H+.012)), V((.96, -.53, H+.012))], Z, .13, .011); hatch(h, V((0, -.84, H)), .52, .44); backdoor(h, -1.305, 0, 1.18, V((0, -1, .07)).normalized())
    shutter(g, T0, 0, R, .24, -22, 128, 'paint'); g.lathe([(0, R-.10), (.19, R-.10), (.19, R+.03), (.175, R+.05), (0, R+.05)], T0, Y, sg(32)); hi and bolts(g, T0+Y*(R+.045), Y, .170, 10, .010, .008); g.lathe([(.10, R+.03), (.150, R+.03), (.146, R+.50), (.130, R+.54), (.10, R+.55)], T0, Y, sg(32)); g.lathe([(0, R+.03), (.045, R+.03), (.045, R+.44), (0, R+.46)], T0+V((0, 0, .20)) if False else T0+V((.0, 0, -.19)), Y, sg(16)) if False else None
    pr = [(.08, .4), (.112, .9), (.110, 1.55), (.096, 1.58), (.086, 1.64), (.062, L-.36), (.058, L-.30), (.082, L-.26), (.082, L-.06), (.074, L)]; b = gun('Barrel_Recoil_C', T0, pr, .038, hoops=((1.60, .096, .03, .006),))
    return dict(apart=1, fold=1, parts=[base, h, c, g, b], spec=S, trunnion=T0, muzzles=[T0+Y*L], soot=(L*.92, L-.05))
