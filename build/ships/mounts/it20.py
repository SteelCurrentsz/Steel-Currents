"""20 mm/65 twin, Breda 1935, on every Italian ship of the war: rebuilt off the maker's own 1939 exhibition photograph and two photographs aboard ship (two C-shaped cheeks curving up the front and back over the trunnions, both guns between them with fat plain jackets and flared muzzles, the black feed box across the bodies, the light control box, sight arm and seat all out on the left); lengths and lift are published figures, recoil an estimate. The outside only."""
from smallguns import *
K = .84; XK = .82; T1 = V((0, 0, 1.04)); T0 = T1*K; L = 1.22; GUN = ((-.105, .02), (.105, -.005)); P0 = .10     # K: the mounting against its rounds in the photograph; XK: across
SPEC = dict(name='20 mm/65 twin, Breda 1935', category='Light AA', caliber_mm=20, bore_length_m=1.3, barrel_count=2, spacing=.17, trunnion=tuple(T0), muzzle=L, recoil=.10, elev=(-10, 85), traverse=(-180, 180),
            view=.66, centre=(0, .35, .85), ortho=2.7, side=(0, .15, .0), hero=(4.6, 5.2, 2.6), hero2=(-5.4, 5.4, 3.0), rear=(-4.6, -5.6, 3.6), show=45, check_elev=True, clear_r=.07, gap=.003, mz=.42)
# the cheek's outline about the trunnion (fore-and-aft, up)
OUT = [(.20, -.84), (.225, -.55), (.225, -.25), (.215, -.06), (.195, .05), (.15, .12), (.06, .165), (-.12, .187), (-.27, .187), (-.35, .168), (-.385, .125)]
INN = [(-.385, .068), (-.30, .035), (-.14, -.005), (-.078, -.055), (-.01, -.085), (.055, -.11), (.105, -.20), (.11, -.45), (.06, -.84)]
def build():
    hi = not U.LOD; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); sg = U.sg; n = 44 if hi else 18; kk = 7 if hi else 4; M = lambda x, y, z: T1+V((x, y, z))
    base.lathe([(0, 0), (.44, 0), (.44, .020), (.40, .030), (.385, .034), (.385, .052), (0, .052)], (0, 0, 0), Z, n); hi and bolts(base, (0, 0, .020), Z, .42, 16, .010, .010)
    h.lathe([(0, .058), (.375, .058), (.375, .080), (.36, .088), (0, .088)], (0, 0, 0), Z, n); hi and bolts(h, (0, 0, .086), Z, .345, 20, .008, .007)
    for q in (-1, 1):
        x = q*.270
        h.plate([M(x, a, b) for a, b in OUT+INN], X*q, .034); w = .078
        h.bar([M(x, a, b) for a, b in OUT], lambda i: (0, max(.15, .9-.1*i), .12*i), w, .012)
        h.bar([M(x, a, b) for a, b in INN[3:]], lambda i: (0, -1, -.2), w*.8, .010)
        h.lathe([(0, -.030), (.066, -.030), (.066, .020), (.052, .030), (0, .030)], M(x, 0, .02)-V((0, 0, .02)), X*q, sg(22)); hi and bolts(h, M(x+q*.021, 0, 0), X*q, .057, 8, .006, .006)
        # the rounded foot under each cheek
        k = 7 if hi else 3; F = [V((x+.085*math.sin(a), .285+.085*math.cos(a), .088)) for a in [lerp(-pi/2, pi/2, i/k) for i in range(k+1)]]+[V((x+.085, -.16, .088)), V((x-.085, -.16, .088))]
        h.prism(F, [p+V((0, 0, .125)) for p in F]) if hasattr(h, 'prism') else h.plate([p+V((0, 0, .0625)) for p in F], Z, .125)
        hi and [bolts(h, V((x, y, .211)), Z, .05, 4, .008, .008) for y in (.26,)]
        hi and q > 0 and [(h.lathe([(0, 0), (.020, 0), (.020, .010), (0, .012)], M(x+.017, a, b), X, 14), h.lathe([(0, 0), (.009, 0), (.009, .022), (0, .022)], M(x+.017, a, b), X, 8, 'dark')) for a, b in ((.10, .08), (.14, -.02), (-.06, .11))]
    # the control box and what hangs from it, all on the left
    c = lambda x, y, z: V((-x, y, z)); case(h, (-.620, -.10, .46), (-.300, .24, .815), c=.022, bolted=(0, 1, 0)); case(h, (-.56, -.06, .815), (-.34, .14, .835), c=.010); h.box((.10, .10, .09), F_(c(.30, .16, .50), X, Z))
    o = c(.52, .24, .575); h.lathe([(0, 0), (.092, 0), (.092, .010), (.084, .016), (.030, .018), (.026, .034), (0, .034)], o, Y, sg(26)); hi and bolts(h, o+Y*.012, Y, .084, 10, .005, .005); h.box((.100, .020, .018), F_(o+Y*.036, Y, V((.7, 0, .7))), 'dark')
    for a, b in ((.385, .755), (.545, .765)): h.lathe([(0, 0), (.034, 0), (.034, .018), (.024, .026), (.012, .028), (.012, .055), (0, .055)], c(a, .24, b), Y, sg(18), 'dark'); hi and h.box((.046, .012, .012), F_(c(a, .292, b), Y, Z), 'dark')
    hi and h.box((.05, .012, .028), F_(c(.41, .246, .60), Y, Z), 'rail')
    h.box((.13, .07, .06), F_(c(.66, .13, .74), X, Z), c=.008); h.lathe([(0, 0), (.016, 0), (.016, .075), (0, .075)], c(.705, .16, .76), Y, sg(12)); wheel(h, c(.705, .235, .76), Y, .072, 4); h.tube([c(.705, .10, .44), c(.705, .10, .93), c(.690, .10, 1.00), c(.690, .11, 1.14)], .013, kk); h.box((.05, .02, .035), F_(c(.690, .11, 1.155), Y, Z), c=.004); hi and line(h, [c(.58, .24, .50), c(.64, .27, .40), c(.60, .22, .26)], .007)
    h.bar([c(.36, .16, .47), c(.40, .25, .30), c(.44, .33, .13)], lambda i: (0, .9, .4), .055, .020); h.box((.13, .17, .016), F_(c(.47, .37, .125), V((0, -.25, 1)), X), 'tread')
    h.bar([c(.30, -.08, .125), c(.84, -.08, .125)], lambda i: Z, .10, .050); h.lathe([(0, 0), (.040, 0), (.040, .02), (.026, .03), (.026, .22), (.045, .235), (0, .235)], c(.82, -.08, .145), Z, sg(14)); k = 20 if hi else 8; s = c(.82, -.08, .395); h.plate([s+V((.185*math.cos(a), .165*math.sin(a), 0)) for a in [2*pi*i/k for i in range(k)]], Z, .030, 'dark')
    h.bar([c(.82, -.10, .375), c(.82, -.27, .37), c(.82, -.305, .46), c(.82, -.31, .60)], lambda i: [(0, 0, 1), (0, .6, .8), (0, 1, .1), (0, 1, 0)][i], .05, .012); m = 8 if hi else 4; A = [lerp(-.62, .62, i/m) for i in range(m+1)]; h.bar([c(.82+.20*math.sin(a), -.105-.20*math.cos(a), .60) for a in A], lambda i: (-math.sin(A[i]), math.cos(A[i]), 0), .16, .016, 'dark')
    case(h, (-.66, .12, .088), (-.49, .24, .215), c=.010, bolted=(0, 1, 0)); h.box((.20, .16, .03), F_(c(.52, .18, .105), Z, Y)); hi and line(h, [c(.575, .24, .17), c(.60, .29, .24), c(.57, .25, .36), c(.55, .2, .47)], .008)
    for p in (base, h):
        p.v = [V(a)*K for a in p.v]
        if getattr(p, 'riv', None): p.riv = [(a*K, b_, r_*K) for a, b_, r_ in p.riv]
    M = lambda x, y, z: T0+V((x*XK, y, z))
    # --- what lifts: the cradle between the cheeks, the feed box, each gun's body, the big ring and the sight arm out to the gunner
    g.lathe([(0, -.186), (.045, -.186), (.045, .186), (0, .186)], T0, X, sg(18)); case(g, M(-.215, -.085, -.070), M(.215, .085, .070), c=.020); case(g, M(-.200, -.05, .070), M(.200, .065, .088), c=.010); bars = []
    case(g, V((-.185, -.40, -.078))+T0, V((.185, -.125, .072))+T0, c=.008, mat='dark'); N_ = lambda x, y, z: T0+V((x, y, z)); xa, xb = .268, .440     # the clips' tray stands outside the right cheek, joined behind the horn's end
    for z0, z1 in ((-.078, -.066), (.060, .072)): case(g, N_(xa, -.40, z0), N_(xb, -.145, z1), c=.003, mat='dark')
    [case(g, N_(xa, a, -.066), N_(xb, a+.012, .060), c=.003, mat='dark') for a in (-.40, -.157)]; case(g, N_(xa, -.40, -.066), N_(xa+.012, -.145, .060), c=.003, mat='dark'); case(g, N_(.180, -.40, -.06), N_(xa+.004, -.348, .055), c=.004, mat='dark')
    hi and [g.lathe([(0, 0), (.0075, 0), (.0075, .006), (0, .006)], N_(.285+.032*i, -.145, .015), Y, 9, 'rail') for i in range(5)]; hi and [g.lathe([(0, -.10), (.012, -.10), (.012, .03), (.008, .05), (0, .055)], N_(.325+.028*j, -.28, -.02), Y, 9, 'brass') for j in range(4)]
    g.lathe([(0, .05), (.013, .05), (.013, .54), (.021, .545), (.021, .60), (0, .605)], M(0, 0, .035), Y, sg(12), 'rail'); hi and [g.tube([M(q*.016, .09, .052), M(q*.016, .53, .052)], .004, 5, 'dark') for q in (-1, 1)]
    for i, (x, z) in enumerate(GUN):
        o = M(x, 0, z); g.lathe([(0, .07), (.057, .07), (.057, .10), (.050, .11), (.046, .36), (.046, .375), (.052, .38), (.052, .42), (.047, .425), (.047, .45), (.040, .47), (0, .47)], o, Y, sg(24), 'gun'); hi and [g.lathe([(.046, y), (.0505, y+.003), (.0505, y+.010), (.046, y+.013)], o, Y, 20, 'gun') for y in (.345, .435)]
        case(g, M(x-.046, -.60, z-.060), M(x+.046, -.43, z+.050), c=.010, mat='dark'); case(g, M(x-.032, -.44, z+.066), M(x+.032, -.16, z+.082), c=.006, mat='dark'); [g.lathe([(0, -.765), (.014, -.76), (.019, -.745), (.019, -.60), (0, -.60)], M(x+q*.022, 0, z+b), Y, sg(12), 'dark') for q, b in ((-1, .012), (1, .012))]; g.lathe([(0, -.72), (.022, -.715), (.022, -.60), (0, -.60)], M(x, 0, z-.034), Y, sg(12), 'dark'); case(g, M(x-.042, -.745, z-.022), M(x+.042, -.720, z+.040), c=.004, mat='dark')
        b = Part('Barrel_Recoil_'+'LR'[i], o); bars.append(b); b.lathe([(0, .44), (.036, .44), (.036, .56), (.033, .60), (.030, L-.22), (.030, L-.205), (.035, L-.20), (.035, L-.165), (.030, L-.16), (.031, L-.14), (.041, L-.006), (.041, L), (.034, L), (.018, L-.10), (.0105, L-.11)], o, Y, sg(22), 'gun'); b.lathe([(.0105, L-.11), (.010, L-.20), (0, L-.20)], o, Y, sg(12), 'bore'); hi and b.box((.016, .022, .020), F_(o+V((0, L-.182, -.042)), Y, Z), 'dark')
    m = 30 if hi else 14; A = [2*pi*i/m for i in range(m)]; g.lathe([(.108, 0), (.142, 0), (.142, .020), (.108, .020), (.108, 0)], M(-.338, 0, 0)-X*.020, X, m, 'dark'); teeth(g, M(-.349, 0, 0), X, .142, .015, 40, .009) if hi else None
    [g.bar([M(-.349, .03*math.cos(a), .03*math.sin(a)), M(-.349, .112*math.cos(a), .112*math.sin(a))], X, .030, .010, 'dark') for a in (.5, .5+2*pi/3, .5+4*pi/3)]; g.lathe([(0, .268), (.040, .268), (.040, .300), (.024, .310), (.022, .70), (0, .70)], T0, -X, sg(16), 'dark')
    g.box((.06, .11, .05), F_(M(-.80, .02, .025), Z, Y), 'dark', c=.006 if hi else 0); scope(g, M(-.80, .03, .078), l=.20, r=.018); g.tube([M(-.86, 0, 0), M(-.90, .02, .03), M(-.90, .10, .05)], .010, kk, 'dark'); o = M(-.90, .11, .105); q_ = 22 if hi else 10; [g.tube([o+V((r*math.cos(t), 0, r*math.sin(t))) for t in [2*pi*i/q_ for i in range(q_)]], .0035, 5 if hi else 3, 'dark', closed=True) for r in (.055, .027)]; [g.tube([o-d*.055, o+d*.055], .0025, 4 if hi else 3, 'dark') for d in (X, Z)]
    return dict(apart=1, parts=[base, h, g]+bars, spec=SPEC, trunnion=T0, muzzles=[M(x, L, z) for x, z in GUN], soot=(L-.22, L-.005))
