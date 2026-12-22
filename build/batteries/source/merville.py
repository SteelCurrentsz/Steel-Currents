"""Merville: 10 cm leFH 14/19(t) (Skoda vz. 14/19). The front of the carriage is measured off a photograph of a preserved M.14 (camera solved from the
wheel's published 4 ft 3 in, the 100 mm bore and the carriage's own symmetry; mirrored points agree to a few mm); the 14/19's own long barrel, cradle,
trunnions, flap and trail off one of a vz. 14/19 at Banska Bystrica, laid on the same carriage points (1 px). Origin on the ground under the axle."""
from kit import *
from katyusha import smooth
WR = .648; WX = .851; TY, TZ = 1.010, .177; BY = TY+.193
def wheel(C, s):
    ax = 'x' if s > 0 else '-x'; y = WR
    C.lathe([(WR-.011, -.087), (WR, -.084), (WR, -.003), (WR-.011, 0), (WR-.013, -.012), (WR-.013, -.075), (WR-.011, -.087)], s*WX, y, 0, ax, 72, 'tyre')
    C.lathe([(.570, -.075), (.578, -.083), (WR-.012, -.083), (WR-.012, -.004), (.578, -.004), (.570, -.012), (.570, -.075)], s*WX, y, 0, ax, 72, 'wood')
    for i in range(12):
        a = 2*pi*i/12+pi/2; M = Matrix.Translation((s*(WX-.044), y, 0))@RX(-a+pi/2)
        def rg(r, w, t, dx=0): return [(dx+(t/2)*math.cos(q)*(abs(math.cos(q))**-.35 if abs(math.cos(q)) > .01 else 1), r, (w/2)*math.sin(q)*(abs(math.sin(q))**-.35 if abs(math.sin(q)) > .01 else 1)) for q in [2*pi*k/12+pi/12 for k in range(12)]]
        with C.at(M): C.loft([rg(r, w, t, dx*s) for r, w, t, dx in ((.10, .054, .052, .012), (.15, .068, .056, .010), (.20, .062, .054, .008), (.30, .056, .050, .005), (.44, .050, .047, .002), (.555, .050, .047, 0), (.572, .058, .054, 0))], 'wood')
        # iron shoe round each spoke's end, bolts through the felloe's joints between
        with C.at(M): C.box(.094, .020, .075, 0, .580, 0, .004, 'paint'); C.box(.004, .066, .046, s*.0435, .609, 0, .001, 'paint')
        if i % 2: b = a+pi/12; [C.bolt(s*(WX-.004), y+.609*math.sin(b+d), .609*math.cos(b+d), .010, ax=ax) for d in (-.05, .05)]
    C.lathe([(0, -.10), (.135, -.10), (.150, -.085), (.150, .000), (.145, .010), (.105, .016), (.085, .030), (.066, .036), (.060, .085), (.050, .092), (.044, .095), (.044, .108), (.036, .110), (.034, .118), (.024, .118), (.022, .07), (0, .07)], s*WX, y, 0, ax, 40, 'paint')
    for i in range(12): a = 2*pi*i/12+.1; C.bolt(s*(WX+.008), y+.125*math.sin(a), .125*math.cos(a), .012, ax=ax)
    C.cyl(.007, .10, s*(WX+.096), y, 0, 'y', 8, .002, 'worn'); C.cyl(.19, .012, s*(WX-.112), y, 0, 'x', 40, .003, 'paint'); C.cyl(.115, .05, s*(WX-.14), y, 0, 'x', 32, .008, 'paint')
def carriage(C):
    C.mat = 'paint'
    for s in (-1, 1): wheel(C, s)
    C.tube([(-.73, WR, 0), (.73, WR, 0)], .040, 18); C.tube([(-.55, WR, 0), (.55, WR, 0)], .052, 18)
    # ==== shield: centre plate raked 0.4, arched opening for the gun; hinged flaps; curved guards over the wheels
    K = .40; zs = lambda y: .010+(1.355-y)*K; RK = RX(-math.atan(K)); cs = math.hypot(1, K)
    def SP(poly, th, d, holes=(), mat=None, c=.002):           # poly in (x, y up the shield) -> plate on it
        f = lambda P: [(x, (y-1.0)*cs) for x, y in P]; C.plate(f(poly), th, [f(h) for h in holes], Matrix.Translation((0, 1.0+d*K/cs, zs(1.0)+d/cs))@RK, c, mat)
    AW = .175
    arch = [(AW, .81), (AW, 1.20)]+[(AW*math.cos(a), 1.20+AW*math.sin(a)) for a in [pi*i/20 for i in range(1, 20)]]+[(-AW, 1.20), (-AW, .81)]
    slot = [(.30, 1.194), (.358, 1.194), (.358, 1.268), (.30, 1.268)]
    L = [(-.70, .82), (-AW, .82)]+[p for p in arch[::-1] if p[1] >= 1.19]; 
    plate = [(-.70, .82), (-AW, .82), (-AW, 1.20)]+[(-AW*math.cos(a), 1.20+AW*math.sin(a)) for a in [pi*i/20 for i in range(1, 20)]]+[(AW, 1.20), (AW, .82), (.70, .82), (.70, 1.355), (.235, 1.355)]+[(.235*math.cos(a)*1.0, 1.355+.052*math.sin(a)) for a in [pi*i/12 for i in range(1, 12)]]+[(-.235, 1.355), (-.70, 1.355)]
    SP(plate, .005, 0, [slot])
    band = [(-.235, .84), (-AW-.002, .84), (-AW-.002, 1.20)]+[(-(AW+.002)*math.cos(a), 1.20+(AW+.002)*math.sin(a)) for a in [pi*i/20 for i in range(1, 20)]]+[(AW+.002, 1.20), (AW+.002, .84), (.235, .84), (.235, 1.35)]+[(.235*math.cos(a), 1.35+.05*math.sin(a)) for a in [pi*i/12 for i in range(1, 12)]]+[(-.235, 1.35)]
    SP(band, .004, .005)
    def riv(x, y, r=.008, d=.003): C.lathe([(r, -.003), (r*.9, r*.35), (r*.55, r*.65), (0, r*.75)], x, y+d*K/cs, zs(y)+d/cs, 'z', 8, None, r=RK)
    for s in (-1, 1):
        for y in (.90, 1.0, 1.10, 1.20, 1.29): riv(s*.208, y, d=.007)
        for x, y in ((.30, 1.32), (.34, 1.32), (.60, 1.32), (.64, 1.32), (.60, 1.22), (.64, 1.22), (.42, 1.29), (.45, 1.25), (.62, .90), (.62, 1.05), (.45, .86), (.32, .86)): riv(s*x, y)
        # guard over the wheel: sheet rolled about the axle, its side wall down to the centre plate
        ed = smooth([(.005, 1.358), (.20, 1.352), (.382, 1.300), (.529, 1.185), (.640, 1.024), (.739, .862), (.752, .845)], 3); sec = [(s*.695, 0), (s*.86, 0), (s*.86, .005), (s*.695, .005)]; sec = sec if s < 0 else sec[::-1]
        R = []
        for i, (z, y) in enumerate(ed): a, b = ed[max(i-1, 0)], ed[min(i+1, len(ed)-1)]; tx, ty = b[0]-a[0], b[1]-a[1]; l = math.hypot(tx, ty); R.append([(x, y+o*tx/l, z-o*ty/l) for x, o in sec])
        C.loft(R); C.tube([(s*.862, y, z) for z, y in ed], .0045, 6)
        C.side([(z, y) for z, y in ed]+[(zs(.845), .845), (zs(1.352)-.0, 1.352)], .004, s*.697, c=.001)
        for i in range(3, len(ed)-2, 1): z, y = ed[i]; C.lathe([(.007, 0), (.006, .004), (0, .005)], s*.712, y+.002, z+.004, 'z', 7, None, r=RX(-math.atan2(y-WR, z)))
        C.box(.20, .03, .10, s*.775, .842, .715, .004)
        # grab handles on the guards' inner edge
        C.tube([(s*.715, 1.170, .55), (s*.70, 1.175, .60), (s*.66, 1.180, .655), (s*.64, 1.09, .70), (s*.655, 1.03, .70), (s*.705, .985, .665)], .009, 8); C.box(.05, .022, .02, s*.712, 1.168, .555, .003); C.box(.05, .022, .02, s*.712, .985, .66, .003)
    # flap above, folded up on its hinges: one plate, with the layer's window
    M = Matrix.Translation((0, 1.362, .000))@RX(-math.atan(.50)); h = .385
    C.plate([(-.812, 0), (-.245, 0), (.245, 0), (.725, 0), (.600, h-.05), (.545, h), (-.795, h), (-.800, h-.01)], .005, [rrect(.200, .045, .405, .235, .015, 3)], M, .002)
    with C.at(M):
        for x in (-.74, -.27, .27, .62):
            C.cyl(.009, .085, x, -.004, .009, 'x', 12, .002)
            for dx in (-.025, .025): C.box(.022, .050, .005, x+dx, .022, .006, .001); [C.lathe([(.007, 0), (.005, .004), (0, .005)], x+dx, y, .009, 'z', 7) for y in (.036, .016)]
        for x, y in ((-.62, .30), (-.20, .30), (.47, .27)):
            for d in ((0, 0), (.032, 0), (0, -.032), (.032, -.032)): C.lathe([(.008, 0), (.006, .005), (0, .006)], x+d[0], y+d[1], .003, 'z', 8)
            C.box(.05, .30, .012, x+.016, .19, -.010, .003)
        C.plate(rrect(.190, -.012, .415, .185, .012, 3), .004, (), Matrix.Translation((0, .245, -.006))@RX(-2.35), .001); C.cyl(.007, .20, .302, .243, -.006, 'x', 10, .001)
    # ==== axle bracket: tube across before the wheels, brackets with round lightening holes, end plates
    C.tube([(-.67, .625, .69), (.67, .625, .69)], .034, 18); C.tube([(-.82, .665, .712), (-.70, .655, .71), (-.60, .630, .69)], .034, 16); C.tube([(.82, .665, .712), (.70, .655, .71), (.60, .630, .69)], .034, 16)
    for s in (-1, 1):
        C.box(.012, .20, .13, 0, 0, 0, .001) if False else C.box(.115, .215, .012, s*.775, .665, .668, .004); C.cyl(.044, .05, s*.80, .667, .712, 'x', 20, .006); C.cyl(.016, .02, s*.835, .667, .712, 'x', 6, .003)
        for y in (.745, .585): C.bolt(s*.755, y, .676, .015, ax='z'); C.bolt(s*.80, y+.0, .676, .010, ax='z')
        br = [(s*x, y) for x, y in ((.195, .60), (.70, .60), (.70, .825), (.195, .825))]; hol = [circ(.085, 24, s*.585, .715), circ(.095, 28, s*.335, .705), circ(.022, 14, s*.46, .765), circ(.016, 12, s*.46, .665)]
        C.front(br if s > 0 else br[::-1], .010, .700, hol, c=.002)
        for x, r in ((.585, .085), (.335, .095)): C.ring(r, .008, s*x, .715 if x > .5 else .705, .705, 'z', 28, 6)
        C.tube([(s*.215, .818, .755), (s*.675, .818, .755)], .013, 10)
        for x in (.235, .655):
            C.box(.030, .055, .070, s*x, .812, .735, .006); C.cyl(.020, .055, s*x, .816, .757, 'x', 16, .003); C.cyl(.011, .070, s*x, .816, .757, 'x', 6, .002)
            C.tube([(s*x, .812, .762), (s*x, .600, 1.082)], 0, sq=(.012, .040))
        C.tube([(s*.232, .612, 1.100), (s*.648, .612, 1.100)], .012, 10, 'worn'); C.tube([(s*.232, .578, 1.075), (s*.648, .578, 1.075)], .012, 10, 'worn')
        for x in (.26, .44, .62): C.box(.055, .008, .050, s*x, .594, 1.088, .001, None, RX(-.9))
        for x in (.27, .35, .43): C.lathe([(.009, 0), (.007, .006), (0, .008)], s*x, .650, .714, 'z', 8, None, r=RX(-.7))
    # apron under the axle, on hinges, with its stiffeners
    ap = [(-.52, .150), (.52, .150), (.60, .155), (.665, .205), (.672, .255), (.572, .500), (-.572, .500), (-.672, .255), (-.665, .205), (-.60, .155)]
    ka = .15; C.plate([(x, y-.3) for x, y in ap], .005, (), Matrix.Translation((0, .3, .425))@RX(-math.atan(ka)), .002)
    with C.at(Matrix.Translation((0, .3, .425))@RX(-math.atan(ka))):
        for x in (-.60, -.36, -.13, .13, .36, .60): 
            for y in (-.09, .10): 
                if abs(x) < .6 or y < 0: C.lathe([(.009, 0), (.007, .005), (0, .006)], x*.94, y, .003, 'z', 8)
        for x in (-.42, 0, .42): C.box(.035, .30, .012, x, .02, -.009, .003); C.cyl(.012, .10, x, .204, .0, 'x', 10, .002); C.box(.04, .09, .008, x, .235, -.004, .001)
    C.tube([(-.60, .158, .414), (.60, .158, .414)], .010, 10); C.tube([(-.565, .497, .470), (.565, .497, .470)], .010, 10)
    # ==== traversing wheel before the starboard bracket, its crank and gear
    C.cyl(.014, .22, -.60, .79, .80, 'z', 12, mat='worn'); C.ring(.115, .010, -.60, .79, .90, 'z', 36, 8)
    for i in range(5): a = 2*pi*i/5+pi/2; C.loft([[( -.60+r*math.cos(a)-w*math.sin(a)*k, .79+r*math.sin(a)+w*math.cos(a)*k, .90+d) for k, d in ((-1, -.004), (1, -.004), (1, .004), (-1, .004))] for r, w in ((.02, .017), (.06, .011), (.112, .013))])
    C.lathe([(0, -.012), (.026, -.012), (.030, 0), (.026, .012), (.010, .014), (0, .014)], -.60, .79, .90, 'z', 20); C.cyl(.022, .02, -.497, .752, .905, 'z', 14, .004); C.cyl(.010, .085, -.497, .752, .950, 'z', 12, .003, 'worn'); C.lathe([(0, 0), (.014, 0), (.014, .012), (0, .014)], -.497, .752, .990, 'z', 12, 'worn')
    C.lathe([(0, -.05), (.05, -.05), (.06, -.03), (.06, .03), (.05, .05), (0, .05)], -.60, .79, .755, 'z', 24)
    # travelling props: forked feet on the crossbar, rods up to the cradle
    for s in (-1, 1):
        x = s*.232
        for d in (-.034, .034): C.tube([(x+d, .815, .757), (x+d*.95, .86, .735), (x+d*.28, .955, .712)], 0, sq=(.012, .024))
        C.box(.030, .034, .026, x, .962, .711, .004); C.cyl(.016, .020, x, .985, .713, 'y', 12, .003); C.tube([(x, .97, .712), (x, 1.082, .722)], .0085, 10, 'worn'); C.cyl(.012, .022, x, 1.085, .7225, 'y', 10, .004, 'worn')
        for y, z in ((.812, .757),): C.cyl(.022, .10, x, y, z, 'x', 16, .003)
    # ==== box trail
    TT = [(-3.28, .165), (-1.70, .325), (-.80, .53), (-.42, .80), (-.10, 1.085)]; TB = [(-3.28, .028), (-1.70, .165), (-.5, .335), (.12, .43)]
    for s in (-1, 1):
        o = [(.36, .72), (.37, .60)]+TB[::-1]+TT+[(TZ+.085*math.cos(a), TY+.085*math.sin(a)) for a in [pi*.62-pi*.62*i/8 for i in range(9)]]+[(TZ+.11, .90)]
        C.side(o, .008, s*.200, c=.002)
        for P, up in ((TT, -1), (TB, 1)):
            C.tube([(s*.207, y+up*.007, z) for z, y in P], 0, sq=(.022, .012)); (z0, y0), (z1, y1) = P[:2]; C.rivets((s*.210, y0+up*.030, z0+.05), (s*.210, y1+up*.030, z1), 18, .007, 'x' if s > 0 else '-x')
        C.cyl(.080, .058, s*.200, TY, TZ, 'x', 32, .006); C.cyl(.055, .06, s*.215, TY, TZ, 'x', 28, .005, 'worn'); C.cyl(.095, .03, s*.215, WR, 0, 'x', 28, .005); C.box(.042, .10, .16, s*.200, TY+.065, TZ, .012)
        # clips for the stores along the trail, handspike staples, lifting handles
        for z in (-2.05, -2.45, -2.80):
            y = .165+(z+1.70)*.0867; [C.box(.022, .010, .055, s*.214, y+d, z, .002) for d in (.045, .105)]; C.box(.008, .075, .030, s*.222, y+.075, z+.01, .002)
        C.tube([(s*.205, .175, -3.00), (s*.265, .175, -3.00), (s*.265, .155, -3.20), (s*.205, .155, -3.20)], .011, 8)
    pl = lambda P, d: C.loft([[(-.196, y, z), (.196, y, z), (.196, y+d, z), (-.196, y+d, z)] for z, y in P][::-1])
    pl([TB[0], TB[1], TB[2], (.05, .418)], .006); pl([(z, y-.006) for z, y in TT[:2]]+[(-1.05, .467)], .006)
    if 1: C.box(.392, .137, .008, 0, .0965, -3.28, .001)
    # trail end: narrowed shoe, lunette and the hinged spade, down in the ground's face
    C.loft([[(-.16, .030, -3.27), (.16, .030, -3.27), (.16, .160, -3.27), (-.16, .160, -3.27)], [(-.075, .045, -3.50), (.075, .045, -3.50), (.075, .150, -3.50), (-.075, .150, -3.50)]][::-1])
    C.box(.10, .035, .20, 0, .172, -3.42, .006); C.ring(.050, .016, 0, .185, -3.57, 'y', 24, 10, 'worn'); C.cyl(.022, .50, 0, .130, -3.52, 'x', 18, .004, 'worn')
    for s in (-1, 1):
        C.box(.045, .075, .06, s*.115, .130, -3.52, .010); C.tube([(s*.06, .10, -3.36), (s*.115, .125, -3.50)], .015, 8)
    sp = Matrix.Translation((0, .130, -3.52))@RX(.16)
    with C.at(sp):
        C.plate([(-.24, .02), (-.24, -.20), (-.20, -.27), (.20, -.27), (.24, -.20), (.24, .02)], .010, (), Matrix.Translation((0, 0, -.022)), .003)
        for x in (-.19, -.065, .065, .19): C.box(.022, .26, .020, x, -.115, -.036, .004)
        for x in (-.21, .21): C.box(.05, .05, .05, x, 0, 0, .008)
        for x in (-.13, .13): [C.lathe([(.009, 0), (.007, .006), (0, .008)], x, y, -.028, '-z', 8) for y in (-.05, -.12, -.19)]
    # handspike, folded forward along the trail's top
    C.tube([(0, .19, -3.22), (0, .245, -3.10), (0, .33, -2.05)], .016, 10, 'wood'); C.box(.05, .04, .05, 0, .315, -2.15, .006); C.box(.05, .05, .06, 0, .215, -3.12, .008)
    # elevating wheel and its shaft to port, on the cheek
    C.cyl(.045, .07, .235, .80, -.12, 'x', 20, .006); C.cyl(.013, .22, .33, .80, -.12, 'x', 12, mat='worn'); C.handwheel(.120, .43, .80, -.12, 'x', 'worn', spokes=4, knob=True, t=.010)
    return C
def build():
    C = carriage(Part('mer_carriage')); G = Part('mer_cradle', (0, TY, TZ), 'mer_carriage'); R = Part('mer_gun', (0, 0, 0), 'mer_cradle'); b = BY-TY; G.mat = 'paint'
    # ==== cradle: deep round-bellied trough with the brake and springs, slides on top, clamped cap in front
    def tr(z, k=1., yt=.055, n=14): w = .115*k; return [(w, yt, z)]+[(w*math.cos(t), -.020-w*math.sin(t), z) for t in [pi*i/n for i in range(n+1)]]+[(-w, yt, z)]
    G.loft([tr(z) for z in (-.66, 0, .6, 1.10)])
    for s in (-1, 1):
        G.box(.046, .036, 1.80, s*.112, .073, .215, .006); G.box(.030, .010, 1.80, s*.142, .060, .215, .002); [G.lathe([(.008, 0), (.006, .005), (0, .006)], s*.1155, .010, z, 'x' if s > 0 else '-x', 8) for z in (-.55, .32, .60)]
        G.cyl(.052, .075, s*.150, 0, 0, 'x', 28, .006, 'worn'); G.box(.05, .16, .20, s*.110, .0, 0, .02)
        # front clamp of the slides: strap, lever and pin
        G.box(.018, .040, .19, s*.140, .045, 1.02, .003); G.box(.060, .075, .075, s*.105, .085, 1.090, .008); G.cyl(.012, .11, s*.118, .075, 1.105, 'x', 12, .002, 'worn'); [G.bolt(s*.150, .045, z, .010, ax='x' if s > 0 else '-x') for z in (.95, 1.05)]
        G.tube([(s*.150, .075, 1.105), (s*.158, .085, 1.17), (s*.150, .080, 1.215)], .009, 8, 'worn'); G.box(.012, .035, .022, s*.121, -.010, .60, .002, 'black')
    for z in (-.60, -.10): G.loft([[(x*1.05, y-(.006 if y < 0 else 0), z+dz) for x, y, _ in tr(0)] for dz in (-.018, .018)])
    G.loft([tr(1.085, 1.05), tr(1.115, 1.05), tr(1.120, 1.0), tr(1.132, .97, .050)]); G.lathe([(.108, 1.125), (.108, 1.135), (.080, 1.176), (.074, 1.182), (.074, 1.200), (.066, 1.206), (.034, 1.206), (.034, 1.226), (.022, 1.232), (.020, 1.250), (0, 1.252)], 0, -.030, 0, 'z', 40)
    G.bolts(6, .055, 0, -.030, 1.206, 'z', .010); G.box(.20, .022, .035, 0, -.030, 1.196, .005)
    G.box(.12, .030, .16, 0, -.142, 1.115, .008); [G.box(.026, .055, .10, s*.045, -.150, 1.165, .006) for s in (-1, 1)]; G.cyl(.012, .15, 0, -.152, 1.190, 'x', 12, .002, 'worn')
    # panorama sight on the cradle's port arm
    G.box(.10, .03, .05, .190, .03, -.16, .006); G.box(.04, .22, .05, .235, .12, -.16, .006); G.cyl(.024, .10, .235, .275, -.16, 'y', 18, .004, 'gun'); G.cyl(.030, .045, .235, .345, -.16, 'y', 18, .006, 'gun'); G.cyl(.014, .09, .235, .225, -.225, 'z', 14, .003, 'gun'); G.cyl(.019, .022, .235, .225, -.275, 'z', 14, .003, 'black'); G.box(.022, .026, .010, .235, .347, -.129, .002, 'glass')
    # ==== gun: plain muzzle, two shrunk collars, sliding-block breech
    m = 1.518; R.mat = 'gun'
    R.lathe([(.0515, m-.003), (.054, m), (.061, m), (.065, m-.004), (.0655, m-.03), (.0675, 1.092), (.082, 1.088), (.084, 1.084), (.084, .940), (.082, .936), (.0765, .934), (.0775, .774), (.085, .771), (.087, .767), (.087, .570), (.085, .566), (.079, .564), (.088, -.30), (.100, -.32), (.100, -.46)], 0, b, 0, 'z', 56)
    R.lathe([(.0515, m-.003), (.0515, m-1.2), (0, m-1.2)], 0, b, 0, 'z', 48, 'bore')
    for i in range(36): a = 2*pi*i/36; R.cube(.0045, .003, .9, .0508*math.cos(a), b+.0508*math.sin(a), m-.46, 'bore', RZ(a+pi/2))
    R.diff(lambda q: q.loft([[(x, y+b, z) for x, y in rrect(-.118, -.125, .118, .118, .022, 4)] for z in (-.882, -.45)]), lambda q: (q.box(.30, .150, .125, -.05, b, -.690, .004), q.cyl(.066, .30, 0, b, -.86, 'z', 40, .001)))
    R.box(.262, .144, .118, -.022, b, -.690, .006, 'steel'); R.cyl(.016, .05, -.135, b+.095, -.690, 'y', 14, .003, 'worn'); R.tube([(-.135, b+.118, -.690), (-.165, b+.125, -.62), (-.185, b+.128, -.50)], .011, 10, 'worn'); R.lathe([(0, -.02), (.017, -.016), (.021, 0), (.017, .016), (0, .02)], -.187, b+.128, -.485, 'z', 14, 'worn')
    for s in (-1, 1): R.box(.030, .034, .30, s*.118, b-.118, -.60, .005); R.box(.026, .030, .18, s*.105, b-.110, .66, .004)
    R.box(.15, .07, .20, 0, b-.150, -.78, .012); R.cyl(.026, .05, 0, b-.165, -.895, 'z', 6, .005, 'worn')
    return [C, G, R], INFO
INFO = dict(elev={'mer_cradle': 6}, muzzle=1.518, stage=dict(kind='concrete', ground=0xa39d90))
VIEWS = [((-2.9, 1.5, 3.9), (0, .82, .0), 38), ((-5.0, 1.4, -.9), (0, .70, -1.0), 36), ((2.4, 1.5, 3.4), (0, .85, .2), 36), ((2.5, 1.9, -3.6), (0, .70, -.8), 34), ((-1.7, 1.5, 2.8), (-.2, .95, .7), 34), ((-1.6, 1.75, -2.6), (0, .85, -.5), 34)]
def paints(f):
    M = f.material
    return dict(paint=M('paint', 0x5b6058, .6, 0, .4, .6, .25), wood=M('wood', 0x5c5f55, .8, 0, .5, .7, 0), tyre=M('tyre', 0x3a3936, .5, .7, .5, .8, .4), gun=M('gun', 0x3d4143, .45, .2, .3, .5, .1), worn=M('worn', 0x80827e, .4, .7, .5, .5, .2), steel=M('steel', 0x7d7f7e, .35, .85, .3, .5, .1), black=M('black', 0x0c0c0c, .9, 0, 0, .1, 0), bore=M('bore', 0x24221f, .35, .7, 0, .4, .1, streak=0),
        leather=M('leather', 0x4b3222, .6, 0, .2, .5, 0), brass=M('brass', 0x8a6d35, .4, .8, .3, .4, .1), glass=M('glass', 0x18242c, .08, 0, 0, 0, 0, streak=0))
