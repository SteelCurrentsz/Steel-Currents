"""20 mm Oerlikon on the US Navy's Mark 4 pedestal, shield Mark 4, off the measured outline of the mount in Ordnance Pamphlet 1112 (7.43 mm a pixel)
and the Navy's own photographs of it. Drawn with its column wound up 17 cm. A picture of the outside for the game: gun, drum and pedestal are plain solids."""
from mountkit import *
import mountkit as U
from gunhouse127 import grab
SPEC = dict(name='20 mm Oerlikon, Mark 4 mount', category='Light AA', caliber_mm=20, bore_length_m=1.4, barrel_count=1, trunnion=(0, -.30, 1.40), muzzle=1.69, recoil=0, elev=(-5, 87), traverse=(-180, 180),
            view=.44, centre=(0, .22, 1.16), ortho=3.6, side=(0, -.12, .02), train_check=True, hero=(-7.4, 9.6, 3.6), hero2=(7.6, 8.4, 5.0), rear=(-7.0, -8.4, 4.4), show=22, check_elev=True, clear_r=.17, gap=.008, mz=.42)
S = SPEC; T0 = V(S['trunnion'])
def bolt(p, at, n, r=.012, h=.012):
    """A hexagon bolt head."""
    n = V(n).normalized(); p.lathe([(r, -.002), (r, h*.8), (r*.8, h), (0, h)], at, n, 6 if not U.LOD else 4)
def rrect(w, h, r, k=2):
    """Loop of an upright rectangle with eased corners, in its own plane."""
    P = []
    for cx, cy, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, pi/2), (-w/2+r, -h/2+r, pi), (w/2-r, -h/2+r, 1.5*pi)): P += [(cx+r*math.cos(a0+pi/2*i/k), cy+r*math.sin(a0+pi/2*i/k)) for i in range(k+1)]
    return P
def beam(p, y0, y1, w, z0, z1, mat='gun', c=.008, x=0):
    """A chamfered bar lying along the gun, in the trunnion's frame."""
    p.box((w, abs(y1-y0), z1-z0), Matrix.Translation(T0+V((x, (y0+y1)/2, z0))), mat, c=c if not U.LOD else 0)
def build():
    base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); sg = U.sg; hi = not U.LOD
    # --- the pedestal: flange with its bolts, the coned casing, the head with its clamp, its gearbox and the handwheel to port
    base.lathe([(.366, 0), (.366, .045), (.358, .055), (.315, .060), (.292, .072), (.278, .10), (.268, .15), (.215, .47), (.172, .725), (.176, .735), (.176, .775), (.168, .785), (.150, .79), (.150, .905), (.142, .92), (.118, .925), (.118, .945), (.108, .952), (.0835, .952), (.0835, .90)] if hi else
               [(.366, 0), (.366, .055), (.29, .075), (.172, .725), (.176, .78), (.150, .79), (.150, .92), (.0835, .952)], (0, 0, 0), (0, 0, 1), sg(36))
    for a in [2*pi*(k+.5)/8 for k in range(8)]: base.lathe([(.024, .055), (.024, .066), (.015, .066), (.015, .082), (0, .084)] if hi else [(.02, .055), (.015, .08), (0, .08)], (.335*math.cos(a), .335*math.sin(a), 0), (0, 0, 1), 6 if hi else 4)
    base.box((.19, .17, .075), Matrix.Translation(V((-.10, 0, .795)))@Matrix.Rotation(0, 4, 'Z'), c=.012)
    wc = V((-.236, 0, .835)); X = V((-1, 0, 0)); base.lathe([(.03, .10), (.075, .10), (.075, .165), (.062, .178), (.040, .182), (.040, .200), (.024, .203), (.024, .230)], (0, 0, .835), X, sg(16)); [bolt(base, (-.176, .058*math.cos(t), .835+.058*math.sin(t)), X, .007, .007) for t in [2*pi*(k+.5)/6 for k in range(6)] if hi]
    base.tube([wc+V((0, .177*math.cos(t), .177*math.sin(t))) for t in [2*pi*k/sg(28) for k in range(sg(28))]], .0125, 7 if hi else 4, 'gun', closed=True); base.lathe([(.02, -.018), (.034, -.018), (.036, -.01), (.036, .014), (.026, .02), (.014, .022), (0, .024)], wc, X, sg(14))
    for a in (pi/2, pi/2+2*pi/3, pi/2-2*pi/3):
        d = V((0, math.cos(a), math.sin(a))); base.bar([wc+d*.028, wc+d*.10, wc+d*.169], X, .026, .012) if hi else base.bar([wc+d*.028, wc+d*.169], X, .024, .010)
    kn = wc+V((0, -.100, -.146)); base.lathe([(0, 0), (.009, 0), (.009, .022), (.016, .026), (.018, .042), (.014, .058), (0, .062)] if hi else [(.014, 0), (.014, .05), (0, .05)], kn, X, sg(10), 'dark')
    base.box((.07, .075, .10), Matrix.Translation(V((-.01, .178, .795))), c=.01); base.lathe([(0, -.05), (.022, -.05), (.022, .05), (.012, .054), (0, .054)], (-.01, .200, .85), (1, 0, 0), sg(10)); base.tube(spline([(-.05, .20, .85), (-.075, .23, .845), (-.10, .27, .825)], 2), .010, sg(8)); base.lathe([(.012, 0), (.017, .02), (.018, .075), (.012, .10), (0, .104)], (-.10, .27, .825), (-.35, .86, -.42), sg(10), 'dark')
    # the cocking wire rope, wound once about the casing from its hook to its snap, and the two lugs that hold it; a name plate
    rad = lambda z: lerp(.268, .172, (z-.15)/.575)+.006
    rope = [((rad(z))*math.cos(a), (rad(z))*math.sin(a), z) for a, z in [(lerp(2.0, 2.0+2*pi*1.08, k/22), lerp(.23, .40, k/22)) for k in range(23)]]; base.tube(rope if hi else rope[::4], .0045 if hi else .006, 4 if hi else 3, 'dark')
    for a, z in ((2.0, .22), (2.0+2*pi*.08, .41)): n = V((math.cos(a), math.sin(a), .17)).normalized(); F = frame(V((math.cos(a), math.sin(a), 0))*(rad(z)-.010)+V((0, 0, z)), n); base.box((.035, .10, .022), F, c=.005); [bolt(base, F @ V((0, e*.034, .022)), n, .008, .008) for e in (-1, 1) if hi]
    n = V((-1, .35, .17)).normalized(); base.box((.085, .055, .010), frame(V((n.x, n.y, 0)).normalized()*(rad(.58)-.008)+V((0, 0, .58)), n), 'brass', c=.002)
    # --- the carriage: the column, its head, the two cheeks that hold the trunnions
    h.lathe([(.082, .87), (.082, 1.135), (.105, 1.14), (.118, 1.15), (.118, 1.185), (.106, 1.20), (.106, 1.225), (0, 1.225)], (0, 0, 0), (0, 0, 1), sg(24)); hd = 1.35-1.18
    h.box((.232, .34, .045), Matrix.Translation(V((0, .02, 1.178))), c=.012)
    CH = [(.195, 1.180), (.195, 1.272), (-.03, 1.292), (-.225, 1.398), (-.262, 1.420), (-.300, 1.428), (-.345, 1.414), (-.375, 1.375), (-.378, 1.335), (-.350, 1.295), (-.302, 1.262), (-.13, 1.180)]
    for q in (-1, 1):
        x = q*.128; h.plate([(x, y, z) for y, z in CH], (q, 0, 0), .020); C = [V((x, y, z)) for y, z in CH]
        if hi: h.tube(C, .0055, 4, closed=True)
        for y, z in ((.165, 1.205), (.165, 1.248), (.03, 1.205), (.03, 1.262)): bolt(h, (x, y, z), (q, 0, 0), .0125, .013)
        h.bar([(x, -.045, 1.20), (x, -.215, 1.338)], (q, 0, 0), .022, .010)
        # the trunnion: to port the drum of the balancing spring, to starboard a plain cap
        if q < 0:
            h.lathe([(.062, .004), (.062, .022), (.078, .026), (.082, .034), (.082, .072), (.076, .080), (.050, .083), (.048, .092), (.022, .095), (.020, .104), (0, .106)] if hi else [(.08, .004), (.08, .075), (.045, .09), (0, .1)], (x, -.30, 1.35), (q, 0, 0), sg(22)); [bolt(h, (x-.080, -.30+.063*math.cos(t), 1.35+.063*math.sin(t)), (-1, 0, 0), .007, .007) for t in [2*pi*k/8 for k in range(8)] if hi]
        else: h.lathe([(.060, .004), (.060, .02), (.046, .028), (.046, .045), (.030, .052), (0, .054)], (x, -.30, 1.35), (q, 0, 0), sg(16)); [bolt(h, (x+.020, -.30+.050*math.cos(t), 1.35+.050*math.sin(t)), (1, 0, 0), .006, .006) for t in [2*pi*k/6 for k in range(6)] if hi]
    h.bar([(-.118, .150, 1.214), (.118, .150, 1.214)], (0, 1, 0), .034, .012)
    # --- the shield: two half-inch plates leaning back, the bar across their feet, the forked straps that carry them, every bolt through
    B0, B1 = V((0, .505, .965+hd)), V((0, .223, 1.664+hd)); up = (B1-B0); L = up.length; up = up/L; nf = V((0, up.z, -up.y)); at = lambda x, s, o=0: B0+V((x, 0, 0))+up*s+nf*o
    for q in (-1, 1):
        o = [(.166, 0), (.664, 0), (.699, .035), (.699, L-.035), (.664, L), (.166, L)]; o = o if q > 0 else o[::-1]; pl = [at(q*x, s) for x, s in o]; h.plate(pl, nf, .0127)
        if hi: h.tube([p-nf*.006 for p in pl], .0066, 4, closed=True)
        k = at(q*.215, .335, -.0127); foot = V((q*.139, .19, 1.226)); knee = V((q*.139, .245, 1.232)); back = -nf
        h.bar([foot+V((0, -.10, 0)), foot, knee], (q, 0, 0), .080, .011); h.bar([knee, k+V((0, -.012, 0))], (q, -.35, 0), .078, .011)
        for s1 in (.60, .055): h.bar([k, at(q*.60, s1, -.0127)], back, .060, .010)
        h.lathe([(.036, 0), (.036, .012), (.03, .014), (0, .014)], k, back, sg(12))
        for t in (.30, .92):
            for s1 in (.60, .055): c = k.lerp(at(q*.60, s1, -.0127), t); bolt(h, c+back*.010, back, .0125, .012); hi and bolt(h, c+nf*.0127, nf, .013, .009)
    bar = [(-.31, -.03), (.31, -.03), (.31, .055), (.175, .055), (.155, .025), (-.155, .025), (-.175, .055), (-.31, .055)]; h.plate([at(x, s, .0105) for x, s in bar], nf, .010)
    for x in (-.28, -.20, .20, .28): bolt(h, at(x, .022, .0105), nf, .0125, .010)
    h.v = [V(v)+V((0, 0, T0.z-1.35)) for v in h.v]                      # all of it drawn at the low stop, then wound up
    # --- the gun, breech to muzzle, on the bore's line through the trunnions; all of it a solid
    O = T0; Y = V((0, 1, 0)); m = S['muzzle']
    g.lathe([(0, .55), (.034, .55), (.034, 1.02), (.0275, 1.06), (.0245, 1.09), (.0215, 1.30), (.0185, m-.075), (.0225, m-.060), (.0235, m-.012), (.0215, m), (.0105, m), (.0100, m-.05)], O, Y, sg(14), 'gun'); g.lathe([(.0100, m-.05), (0, m-.05)], O, Y, sg(14), 'bore')
    # the case over the barrel spring, slotted round; the spring's coils bare behind it
    g.lathe([(.0255, 1.072), (.034, 1.075), (.039, 1.065), (.0405, 1.055), (.0405, .845), (.044, .84), (.044, .80), (.040, .795), (.034, .79)], O, Y, sg(16), 'gun')
    if hi:
        for j in range(4):
            for k in range(6): a = 2*pi*(k+.5*(j % 2))/6; n = V((math.cos(a), 0, math.sin(a))); F = frame(O+V((0, .885+.044*j, 0))+n*.0398, n, (0, 1, 0)); g.box((.011, .028, .0022), F, 'bore')
        pr = []
        for k in range(13): y = .785-.0165*k; pr += [(.032, y), (.0365, y-.004), (.0365, y-.009), (.032, y-.0130)]
        g.lathe(pr, O, Y, 12, 'gun')
    else: g.lathe([(.036, .79), (.036, .57)], O, Y, 7, 'gun')
    for q in (-1, 1): beam(g, .10, .84, .013, -.024, .020, 'gun', .003, q*.046); hi and [g.lathe([(.009, 0), (.009, .006), (0, .007)], O+V((q*.0525, y, -.002)), (q, 0, 0), 6, 'gun') for y in (.80, .66, .52, .30, .18)]
    beam(g, .515, .595, .100, -.052, .052, 'gun', .012); beam(g, .56, .80, .030, .040, .054, 'gun', .003); beam(g, .56, .80, .030, -.056, -.040, 'gun', .003)
    # breech casing: a long box, its rails, the buffer and the double-loading stop on top, the ribs cast on its flanks
    beam(g, -.215, .52, .086, -.050, .046, 'gun', .010); beam(g, .30, .50, .062, .040, .064, 'gun', .006); beam(g, .385, .455, .078, .044, .086, 'gun', .010); beam(g, .245, .31, .05, .040, .070, 'gun', .006); beam(g, -.20, .24, .058, .040, .054, 'gun', .003)
    if hi:
        for q in (-1, 1): [beam(g, y, y+.016, .012, -.046, .040, 'gun', .002, q*.044) for y in (-.19, -.08, .03, .47)]; g.box((.05, .16, .006), frame(O+V((q*.043, .37, .012)), (q, 0, 0), (0, 1, 0)), 'gun')
        for k in range(5): beam(g, .312+.013*k, .318+.013*k, .064, .060, .069, 'gun', .001)
    # --- the drum: sixty rounds, a tin with a flat foot standing over the breech and leaning to starboard
    lean = math.radians(-11); dc = O+V((.028, 0, .205)); R = .142; nseg = 18 if hi else 10; outl = [(R*math.sin(a), R*math.cos(a)) for a in [lerp(-2.42, 2.42, k/nseg) for k in range(nseg+1)]]+[(.050, -.142), (-.050, -.142)]
    ro = lambda x, z, y, s=1.0: dc+V((x*s*math.cos(lean)-z*s*math.sin(lean), y, x*s*math.sin(lean)+z*s*math.cos(lean))); n_ = len(outl)
    def shell_(rows, mat='gun'):
        vs = [ro(x, z, y, s) for y, s in rows for x, z in outl]; fs = [(r*n_+k, r*n_+(k+1) % n_, r*n_+n_+(k+1) % n_, r*n_+n_+k) for r in range(len(rows)-1) for k in range(n_)]; g.add(vs, fs+[tuple(range(n_))[::-1], tuple((len(rows)-1)*n_+k for k in range(n_))], mat)
    ya, yb = -.010, .222
    shell_([(ya+.008, .90), (ya, .92), (ya, .985), (ya+.006, 1.02), (ya+.020, 1.02), (ya+.026, 1.0), (.070, 1.0), (.074, 1.014), (.086, 1.014), (.090, 1.0), (yb-.026, 1.0), (yb-.020, 1.02), (yb-.006, 1.02), (yb, .985), (yb, .92), (yb-.008, .90)] if hi else [(ya, 1), (yb, 1)])
    fc = lambda x, z: ro(x, z, ya+.008)
    g.lathe([(.036, 0), (.036, .012), (.026, .018), (.012, .019), (.012, .026), (0, .027)], fc(0, 0), (0, -1, 0), sg(12), 'gun')
    if hi:
        for k in range(7): a = 2*pi*k/7+.3; g.lathe([(.022, .0008), (.022, .004), (.016, .0045), (.016, .002), (0, .002)], fc(.078*math.sin(a), .078*math.cos(a)), (0, -1, 0), 10, 'dark')
        for y in (.03, .18): P = [ro(x, z, y, 1.0) for x, z in outl[5:14]]; c0 = ro(0, 0, y); g.bar(P, lambda i: P[i]-c0, .018, .005, 'gun')
        g.tube([ro(.075, .118, .045), ro(.092, .150, .045), ro(.092, .150, .165), ro(.075, .118, .165)], .006, 6, 'dark')
    beam(g, -.005, .218, .072, .046, .072, 'gun', .006)
    g.tube(spline([O+V((-.038, -.045, .045)), O+V((-.046, -.055, .095)), O+V((-.050, -.028, .150))], 2), .008, 6 if hi else 4, 'gun'); g.lathe([(.008, 0), (.013, .008), (.012, .038), (0, .042)], O+V((-.050, -.030, .146)), (-.05, .4, .9), 8, 'dark')
    # --- the trigger housing, the round end of the recoil buffer, the grips with their guard
    beam(g, -.445, -.205, .112, -.030, .082, 'gun', .014); beam(g, -.300, -.205, .10, -.058, -.026, 'gun', .008); beam(g, -.41, -.245, .078, .078, .092, 'gun', .006); g.lathe([(.046, .44), (.046, .455), (.049, .458), (.049, .498), (.043, .508), (.026, .510), (0, .510)], O+V((0, .012, .050)), (0, -1, 0), sg(16), 'gun')
    if hi: [g.lathe([(.0485, .466+.012*k), (.0515, .468+.012*k), (.0515, .472+.012*k), (.0485, .474+.012*k)], O+V((0, .012, .050)), (0, -1, 0), 14, 'gun') for k in range(3)]
    for q in (-1, 1): g.lathe([(.010, 0), (.010, .018), (.0165, .022), (.0175, .055), (.0165, .088), (.010, .096), (0, .097)], O+V((q*.054, -.395, .040)), (q, -.12, -.30), sg(10), 'dark'); hi and [bolt(g, O+V((q*.056, y, z)), (q, 0, 0), .006, .005) for y in (-.235, -.33) for z in (0, .058)]
    g.tube(spline([O+V((.058, -.365, .015)), O+V((.095, -.352, -.012)), O+V((.12, -.372, -.03))], 2), .005, 5 if hi else 3, 'gun')
    # --- the cradle it lies in: two side bars from the trunnions, the cross pieces under it, the bag for the empty cases drawn up close
    for q in (-1, 1):
        g.lathe([(.050, .054), (.050, .070), (.034, .074), (.034, .107)], O, (q, 0, 0), sg(14)); g.plate([O+V((q*.074, y, z)) for y, z in ((.085, -.030), (.085, -.076), (-.10, -.090), (-.300, -.086), (-.300, -.045), (-.09, -.040), (-.045, .036), (.040, .036))], (q, 0, 0), .016)
        if hi: [bolt(g, O+V((q*.074, y, z)), (q, 0, 0), .009, .008) for y, z in ((.055, -.053), (-.13, -.065), (-.27, -.066))]
        g.plate([O+V((q*.074, y, z)) for y, z in ((-.285, -.050), (-.285, .030), (-.42, .045), (-.45, .045), (-.45, .005), (-.33, -.030))], (q, 0, 0), .014)
    beam(g, .035, .080, .132, -.078, -.052, 'paint', .005); beam(g, -.295, -.255, .132, -.086, -.060, 'paint', .005)
    bag = [(.060, .125, -.055, .020), (.064, .135, -.075, .028), (.060, .120, -.100, .034), (.046, .095, -.124, .036), (.028, .066, -.138, .028)]; k_ = 12 if hi else 6; vs = [O+V((a*math.cos(t)*(1+.05*math.cos(5*t)), -.115+b*math.sin(t)*(1+.05*math.sin(4*t+r)), z)) for r, (a, b, z, c) in enumerate(bag) for t in [2*pi*i/k_ for i in range(k_)]]
    g.add(vs, [(r*k_+i, r*k_+(i+1) % k_, r*k_+k_+(i+1) % k_, r*k_+k_+i) for r in range(len(bag)-1) for i in range(k_)]+[tuple((len(bag)-1)*k_+i for i in range(k_)), tuple(range(k_))[::-1]], 'canvas')
    # --- the shoulder rests on their cross bar, a strap slung between them
    cb = O+V((-.020, -.435, .030)); g.tube([cb+V((-.215, 0, 0)), cb+V((.150, 0, 0))], .0135, sg(10)); [g.lathe([(.0135, -.018), (.022, -.016), (.022, .016), (.0135, .018)], cb+V((x, 0, 0)), (1, 0, 0), sg(12)) for x in (-.115, .055)]
    for x in (-.195, .130):
        b = cb+V((x, 0, 0)); g.lathe([(0, -.02), (.024, -.02), (.026, -.012), (.026, .012), (.024, .02), (0, .02)], b, (1, 0, 0), sg(12)); g.tube([b, b+V((0, -.045, .070)), b+V((0, -.120, .112)), b+V((0, -.182, .138))], .0125, sg(10)); c = O+V((cb.x-O.x+x, -.745, .168)); ts = [lerp(-1.95, 1.85, k/(sg(14))) for k in range(sg(14)+1)]
        A = [c+V((0, .124*math.cos(t), .124*math.sin(t))) for t in ts]; g.bar(A, lambda i, A=A, c=c: A[i]-c, .046, .008, 'gun'); I = [c+V((0, .112*math.cos(t), .112*math.sin(t))) for t in ts]; g.bar([I[0]]+I[1:-1]+[I[-1]], lambda i, I=I, c=c: I[i]-c, .066, .016, 'dark'); g.lathe([(.010, 0), (.022, 0), (.022, .02), (.014, .026)], b+V((0, -.170, .138)), (0, 1, -.35), sg(10))
        hi and [bolt(g, c+V((e*.014, .132*math.cos(t), .132*math.sin(t))), (0, math.cos(t), math.sin(t)), .006, .005) for e in (-1, 1) for t in (-1.2, -.35, .5, 1.3)]
    st = spline([cb+V((-.195, -.03, -.010)), cb+V((-.17, -.045, -.030)), cb+V((-.03, -.052, -.042)), cb+V((.11, -.045, -.030)), cb+V((.130, -.03, -.010))], 3 if hi else 1); g.bar(st, (0, -.35, -1), .036, .004, 'canvas')
    # --- the open sight: its bracket over the breech, the bar, the spider ring before and the eyepiece behind
    br = [(-.105, .046), (-.150, .046), (-.255, .315), (-.285, .315), (-.285, .345), (-.045, .345), (-.045, .320), (-.180, .315)]
    for x in (-.030, .030):
        g.plate([O+V((x+math.copysign(.004, x), y, z)) for y, z in ((-.095, .046), (-.150, .046), (-.262, .318), (-.200, .318))], (math.copysign(1, x), 0, 0), .009, holes=[[O+V((x+math.copysign(.004, x), y, z)) for y, z in ((-.142, .105), (-.196, .245), (-.182, .245), (-.128, .105))]] if hi else ())
    beam(g, -.265, -.195, .084, .312, .332, 'paint', .004); g.tube([O+V((0, -.555, .338)), O+V((0, -.06, .338))], .0095, sg(8)); g.lathe([(.0095, 0), (.017, 0), (.017, .034), (.0095, .038)], O+V((0, -.21, .338)), (0, -1, 0), sg(10))
    rc = O+V((0, -.075, .435)); g.tube([O+V((0, -.075, .335)), rc-V((0, 0, .078))], .007, sg(8)); ng = 20 if hi else 10
    for r, w in ((.078, .0042), (.052, .0028), (.026, .0028)) if hi else ((.078, .005), (.040, .004)): g.tube([rc+V((r*math.cos(t), 0, r*math.sin(t))) for t in [2*pi*k/ng for k in range(ng)]], w, 4 if hi else 3, 'gun', closed=True)
    for k in range(4 if hi else 2): a = pi*k/(4 if hi else 2); d = V((math.cos(a), 0, math.sin(a))); g.tube([rc-d*.078, rc+d*.078], .0024, 3, 'gun')
    e = O+V((0, -.548, .338)); g.tube([e, e+V((0, 0, .075))], .0095, sg(8)); g.lathe([(.0095, -.006), (.017, -.006), (.017, .014), (.011, .016)], e+V((0, 0, .028)), (0, 0, 1), sg(10)); g.lathe([(.006, .024), (.020, .022), (.024, .010), (.024, -.018), (.015, -.024), (.006, -.024)], e+V((0, 0, .098)), Y, sg(14), 'dark'); g.tube([e+V((-.026, 0, .05)), e+V((.026, 0, .05))], .006, 6, 'gun')
    return dict(parts=[base, h, g], spec=S, trunnion=T0, muzzles=[T0+V((0, m, 0))], tips=[('Muzzle_Tip_01', T0+V((0, m, 0)), 'Elev_Group')], soot=(1.55, 1.69))
