"""Longues-sur-Mer: 15 cm TbtsK C/36 on its pivot mounting with splinter shield. Measured by solving the cameras of four photographs of the guns
in their casemates together (1-2 px), scaled by the 14.91 cm bore. Origin on the pivot, floor of the pit at 0."""
from kit import *
TY, TZ = 1.93, -.17; K = .396
def fz(y): return 1.03-K*(y-1.5)
def F(x, y, d=0.): return (x, y+d*.368, fz(y)+d*.930)          # a point on the shield's face, d proud of it
FM = lambda x, y, d=0.: Matrix.Translation(F(x, y, d)) @ RX(-math.atan(K))
def build():
    B = Part('lon_base'); C = Part('lon_mount'); G = Part('lon_cradle', (0, TY, TZ), 'lon_mount'); R = Part('lon_gun', (0, 0, 0), 'lon_cradle')
    # ==== pedestal bolted to the floor of the pit
    B.mat = 'dark'
    B.lathe([(0, 0), (.66, 0), (.67, .012), (.67, .045), (.655, .06), (.56, .075), (.50, .11), (.47, .20), (.455, .34), (.47, .44), (.54, .50), (.56, .52), (.56, .575), (0, .575)], 0, 0, 0, 'y', 72)
    B.bolts(18, .60, 0, .065, 0, 'y', .034); B.bolts(18, .60, 0, .062, 0, 'y', .046, .008)
    for i in range(12): a = 2*pi*i/12+.13; B.cube(.12, .30, .028, .53*math.cos(a), .20, .53*math.sin(a), None, RY(-a))
    B.gear(.575, .05, 96, 0, .535, 0, 'y', depth=.022, ri=.50, mat='steel')
    # ==== turning carriage: platform ring, two cheeks, their webs
    C.mat = 'paint'
    C.lathe([(0, .58), (.60, .58), (.615, .59), (.615, .625), (.60, .64), (.50, .65), (0, .65)], 0, 0, 0, 'y', 72); C.bolts(24, .56, 0, .645, 0, 'y', .017)
    ck = [(.42, .64), (.40, 1.10), (.27, 1.62), (.215, 1.86)]+[(TZ+.30*math.cos(a), TY+.02+.24*math.sin(a)) for a in [.0+pi*i/10 for i in range(1, 10)]]+[(-.55, 1.80), (-.57, 1.30), (-.60, 1.10), (-.62, .64)]
    for s in (-1, 1):
        C.side(ck, .055, s*.405, c=.012); C.tube([(s*.44, y, z) for z, y in ck[:4]], 0, sq=(.10, .03)); C.tube([(s*.44, y, z) for z, y in ck[-4:]], 0, sq=(.10, .03))
        C.box(.12, .05, 1.06, s*.45, 1.14, -.10, .01); C.box(.16, .04, 1.10, s*.45, .66, -.10, .008); ax = 'x' if s > 0 else '-x'
        for z in (-.50, -.2, .1, .33): C.bolt(s*.435, 1.21, z, .017, ax=ax); C.bolt(s*.435, 1.06, z, .017, ax=ax); C.bolt(s*.47, .682, z, .017)
        for z in (-.36, .12): C.box(.10, .42, .025, s*.465, .90, z, .004)
        C.box(.05, .16, .13, s*.45, 1.48, .02, .012); C.cyl(.035, .03, s*.485, 1.48, .02, 'x', 16)
        # trunnion bearing, its cap square and screws
        C.cyl(.235, .10, s*.46, TY, TZ, 'x', 40, .014); C.lathe([(.205, 0), (.205, .02), (.17, .03), (.165, .018), (.12, .018), (.11, .03), (0, .03)], s*.51, TY, TZ, ax, 36, 'worn')
        for a in (.5, 2.64, 3.64, 5.78): C.bolt(s*.51, TY+.215*math.sin(a), TZ+.215*math.cos(a), .016, ax=ax)
    C.box(.80, .74, .05, 0, 1.02, -.585, .01); C.box(.80, .50, .05, 0, .90, .385, .01); C.box(.76, .04, .95, 0, .70, -.10, .006)
    for x in (-.25, 0, .25): C.box(.03, .60, .06, x, 1.0, -.63, .006)
    # ==== shield: raked face, flat sides with chamfered shoulders, roof rising to the raised hatch block; open at the back
    C.mat = 'shield'; XW, ZR, th = 1.460, -1.14, .010
    def ringy(d): return [(XW-d, .587-(.05 if d else 0)), (XW-d, 2.527-d*.4), (1.159-d*.4, 2.821-d), (-(1.159-d*.4), 2.821-d), (-(XW-d), 2.527-d*.4), (-(XW-d), .587-(.05 if d else 0))]
    def body(q):
        f = [(x, y, fz(y)) for x, y in ringy(0)]; b = [(x, y+(.111 if y > 1 else 0), ZR) for x, y in ringy(0)]; q.loft([f, b])
    def cut(q):
        d = .012; f = [(x, y, fz(y)-d*1.075) for x, y in ringy(d)]; b = [(x, y+(.111 if y > 1 else 0)+(-.003), ZR+d) for x, y in ringy(d)]; q.loft([f, b])
        q.box(1.34, 3.2, .3, 0, 1.4, ZR, .001)                                                         # between the after plates
        def pierce(P): q.loft([[(x, y, fz(y)+e) for x, y in P] for e in (.12, -.12)])
        pierce([(.287*math.cos(a), 2.411+.287*math.sin(a)) for a in [pi*i/20 for i in range(21)]]+[(-.287*math.cos(a), 1.87-.285*math.sin(a)) for a in [pi*i/20 for i in range(21)]])
        for s in (-1, 1): 
            P = [(.450, 2.468), (.863, 2.468), (.863, 2.03), (.888, 2.005), (1.203, 2.005), (1.228, 2.03), (1.215, 2.603), (1.125, 2.722), (.46, 2.722), (.450, 2.712)]
            pierce([(s*x, y) for x, y in (P if s > 0 else P[::-1])])
        for s in (-1, 1): q.loft([[(s*(1.06+.03*math.cos(a)), 1.93+.10*math.sin(a), z) for a in [2*pi*i/16 for i in range(16)]] for z in (ZR-.1, ZR+.1)])
    C.diff(body, cut)
    # rolled lip round the gun port; corner seams, foot row of screws, those round the port and down the edges
    V = [(.287*math.cos(a), 2.411+.287*math.sin(a)) for a in [pi*i/20 for i in range(21)]]+[(-.287*math.cos(a), 1.87-.285*math.sin(a)) for a in [pi*i/20 for i in range(21)]]
    C.tube([F(x, y, .004) for x, y in V], .011, 8, closed=True)
    def scr(x, y, r=.013, m=None): C.lathe([(r, 0), (r*.85, .006), (0, .007)], 0, 0, 0, 'z', 10, m, r=None) if False else C.add_screw(x, y, r)
    def add(x, y, r=.013): p = F(x, y, 0); C.lathe([(r, -.001), (r, .004), (r*.7, .008), (0, .008)], p[0], p[1], p[2], 'z', 9, None, r=RX(-math.atan(K)))
    for i in range(18): add(-1.38+2.76*i/17, .645)
    for s in (-1, 1):
        for y in (2.60, 2.36, 2.02, 1.78): add(s*.355, y, .016)
        for y in (.80, 1.0, 1.35, 1.6, 1.85, 2.1, 2.35): add(s*1.405, y)
        for x, y in ((.62, 1.62), (.62, 1.46), (.62, 1.30), (.40, 1.42), (.42, 1.12)): add(s*x, y, .012)
        # flap over the upper sight opening, on two hinges, with its cranked edge
        M = FM(0, 0) ; 
        fl = [(.462, 2.555), (1.245, 2.560), (1.257, 2.600), (1.205, 2.735), (1.165, 2.775), (.462, 2.775)]; P = [(s*x, (y-2.6)/math.cos(math.atan(K))) for x, y in fl]; P = P if s > 0 else P[::-1]
        C.plate(P, .036, (), FM(0, 2.6, .022), .004); C.plate([(x*.955+s*.038, y*.80+.005) for x, y in P], .006, (), FM(0, 2.6, .042), .002)
        C.box(.80, .050, .014, 0, 0, 0, .003, None, None) if False else C.cube(.80, .055, .012, *F(s*.84, 2.795, .006), None, RX(-math.atan(K)))
        for x in (.50, 1.16): C.cube(.10, .05, .035, *F(s*x, 2.792, .024), None, RX(-math.atan(K))); C.cyl(.014, .13, *F(s*x, 2.782, .042), 'x', 12, .002); add(s*(x+.08), 2.80, .010)
        # frames of the lower openings with the hinge strip under them
        w = [(.863, 2.45), (.863, 2.03), (.888, 2.005), (1.203, 2.005), (1.228, 2.03), (1.222, 2.45)]; C.tube([F(s*x, y, .005) for x, y in w], 0, sq=(.020, .014))
        for x in (.905, 1.185): C.cube(.14, .035, .012, *F(s*x, 1.950, .007), None, RX(-math.atan(K))); C.cyl(.011, .12, *F(s*x, 1.972, .018), 'x', 12, .002, 'worn')
        C.cyl(.014, .05, *F(s*1.045, 1.965, .022), 'x', 12, .003, 'worn')
        # small covers beside them, and the plates low down over the gearing, on countersunk screws
        C.plate(rrect(-.110, -.088, .110, .088, .008), .014, (), FM(s*.602, 2.362, .008), .003); C.plate(rrect(-.336, -.270, .336, .270, .025), .008, (), FM(s*.991, 1.030, .004), .0025)
        for x in (.70, .89, 1.09, 1.28): add(s*x, 1.245, .009); add(s*x, .815, .009)
        for y in (.92, 1.03, 1.14): add(s*.69, y, .009); add(s*1.293, y, .009)
    # starboard: lid shut over its opening, bowed cover of the sighting slot. port: lid let down on its hinges, clip and handle outward
    L = [(-.231, .235), (-.231, -.21), (-.205, -.235), (.205, -.235), (.231, -.21), (.231, .235)]; L = L[::-1]
    C.plate(L, .012, (), FM(-1.047, 2.217, .024), .003); C.tube([F(-1.047+x*.90, 2.217+y*.88, .031) for x, y in L], 0, closed=True, sq=(.012, .008))
    for x in (-1.20, -1.1, -1.0, -.90): add(x, 2.428, .010); C.cyl(.010, .02, *F(x, 2.428, .032), 'z', 10)
    C.loft([[(*F(x, y, .006+.050*math.sin(pi*i/12)**.7),) for x, y in ((-.440, 1.824+.435*i/12), (-.630, 1.824+.435*i/12))]+[(*F(x, y, -.004),) for x, y in ((-.630, 1.824+.435*i/12), (-.440, 1.824+.435*i/12))] for i in range(13)])
    C.plate(rrect(-.205, -.250, .205, .250, .03), .012, (), FM(1.040, 1.706, .040), .003); C.tube([F(1.040+x, 1.706+y, .049) for x, y in rrect(-.185, -.230, .185, .230, .03)], 0, closed=True, sq=(.012, .010))
    C.cube(.16, .045, .012, *F(1.045, 1.76, .050), 'worn', RX(-math.atan(K))); C.tube([F(1.045, 1.745, .056), F(1.045, 1.66, .060), F(1.050, 1.55, .060), F(1.050, 1.50, .055)], .008, 8, 'worn'); C.cyl(.018, .06, *F(1.05, 1.52, .058), 'y', 12, .004, 'worn')
    for x in (.905, 1.185): C.cube(.05, .06, .012, *F(x, 1.945, .036), None, RX(-math.atan(K)))
    # raised block on the roof, its two slots, the seam in front of it, screws
    def roof(z): return 2.821+.111*(fz(2.821)-z)/(fz(2.821)-ZR)
    q0 = [(-.95, roof(.02)-.01, .02), (.95, roof(.02)-.01, .02), (.95, roof(ZR)-.01, ZR+.002), (-.95, roof(ZR)-.01, ZR+.002)]; q1 = [(-.845, 3.110, -.74), (.845, 3.110, -.74), (.845, 3.115, ZR+.002), (-.845, 3.115, ZR+.002)]
    C.loft([q0, q1])
    for x in (-.362, .362): C.box(.20, .012, .055, x, 3.113, -.80, .002); C.box(.165, .016, .028, x, 3.114, -.80, .001, 'black')
    for i in range(12): z = .40-1.45*i/11; [C.rivet(s*1.13, roof(z)-.004, z, .011) for s in (-1, 1)]; 
    for s in (-1, 1):
        ax = 'x' if s > 0 else '-x'
        for i in range(9): z = 1.10-2.15*i/8; C.rivet(s*XW, .645, z, .011, ax)
        for i in range(10): y = .75+1.75*i/9; C.rivet(s*XW, y, ZR+.05, .011, ax); C.rivet(s*XW, y, fz(y)-.05, .011, ax)
        for i in range(12): z = .40-1.45*i/11; C.rivet(s*XW, 2.49+.111*(fz(2.5)-z)/2, z, .011, ax)
        C.box(.012, 1.80, .06, s*(XW+.003), 1.50, .02, .003); C.rivets((s*(XW+.009), .7, .02), (s*(XW+.009), 2.3, .02), 11, .010, ax)
        # stiffeners inside, brackets that hold the shield to the carriage
        for z in (.35, -.55): C.box(.045, 1.88, .05, s*(XW-.035), 1.54, z, .006)
        for y, z in ((.72, .55), (.72, -.62), (1.62, .42)): C.tube([(s*.44, y, z*.55), (s*(XW-.03), y, z)], 0, sq=(.05, .06))
        C.box(.045, .045, 1.9, s*(XW-.035), .66, .05, .006); C.box(.80, .045, .045, s*1.05, .66, ZR+.04, .006); C.box(.045, 2.0, .05, s*.695, 1.62, ZR+.04, .006)
        # chequered footboards either side for the layers and the crew
        C.flat([(s*x, z) for x, z in (((.50, 1.05), (1.40, 1.05), (1.40, -1.02), (.50, -1.02)) if s > 0 else ((.50, 1.05), (.50, -1.02), (1.40, -1.02), (1.40, 1.05)))], .010, .690, mat='deck')
        for z in (.9, .3, -.3, -.9): C.box(.86, .05, .04, s*.95, .66, z, .005, 'dark')
        # gearbox before each layer, its crank, the seat aft of him on two struts
        C.box(.24, .34, .28, s*.98, .90, .78, .03); C.box(.16, .18, .20, s*.98, 1.15, .78, .025); C.cyl(.085, .05, s*.98, .90, .625, 'z', 24, .01); C.bolts(6, .068, s*.98, .90, .60, '-z', .011)
        C.cyl(.022, .40, s*1.0, 1.15, .52, 'z', 14, mat='worn'); C.handwheel(.17, s*1.0, 1.15, .36, 'z', spokes=4, t=.014, mat='worn'); C.tube([(s*.88, .92, .78), (s*.66, .92, .60), (s*.47, .92, .30)], .028, 12, 'worn')
        C.lathe([(0, 0), (.13, 0), (.165, .015), (.17, .035), (.15, .045), (.06, .030), (0, .028)], s*1.0, 1.18, -.36, 'y', 28, 'leather'); C.cyl(.025, .48, s*1.0, .94, -.36, 'y', 14); C.box(.12, .02, .12, s*1.0, .705, -.36, .004)
    # ==== cradle: ring the gun slides in, recoil cylinder over it with its broad cap, buffers either side below
    G.mat = 'paint'
    G.lathe([(.215, .62), (.27, .62), (.283, .607), (.283, .54), (.27, .525), (.27, -.40), (.215, -.40)], 0, 0, 0, 'z', 48); G.bolts(12, .25, 0, 0, .62, 'z', .012)
    G.box(.42, .40, .52, 0, .30, .28, .03); G.cyl(.175, 1.55, 0, .50, -.12, 'z', 36, .012); H = [(.21*math.cos(a), .50+.21*math.sin(a)) for a in [pi*i/12 for i in range(13)]]+[(-.21, .47), (-.165, .40), (.165, .40), (.21, .47)]; G.front(H, .07, .64, c=.008)
    G.lathe([(.158, 0), (.158, .014), (.145, .022), (.128, .022), (.120, .012), (0, .012)], 0, .50, .675, 'z', 36, 'worn'); G.bolts(6, .10, 0, .50, .687, 'z', .010); G.cyl(.022, .02, 0, .50, .695, 'z', 10)
    for s in (-1, 1): G.cyl(.075, 1.35, s*.245, .22, -.20, 'z', 24, .01); G.cyl(.045, .10, s*.245, .22, .52, 'z', 16, mat='worn'); G.cyl(.185, .32, s*.31, 0, 0, 'x', 36, .012); G.box(.12, .36, .62, s*.275, .02, .02, .03)
    for z in (.20, -.35): G.box(.60, .06, .07, 0, .30, z, .012)
    # sight and elevation gear hung on the port trunnion side: beam, cupped drum, elevation arc, telescope with its elbow; receiver to starboard
    for s in (1, -1):
        X = s*.62; ax = 'x' if s > 0 else '-x'
        G.side([(.82, .32), (.86, .42), (.80, .50), (.20, .53), (-.42, .47), (-.42, .33), (.10, .37), (.62, .36), (.74, .27)], .07, X, c=.01); G.box(.05, .12, .62, X, .22, .22, .012); G.box(.26, .10, .12, s*.50, .36, .02, .015); G.box(.26, .10, .12, s*.50, .36, -.30, .015)
        for z in (.02, .16, .30, .45): G.bolt(X+s*.027, .22, z, .013, ax=ax)
        for z in (.05, .30, .60): G.bolt(X+s*.037, .47, z, .013, ax=ax)
        G.lathe([(0, -.03), (.185, -.03), (.195, -.02), (.195, .135), (.187, .145), (.172, .145), (.165, .135), (.165, .015), (0, .015)], X+s*.05, .28, -.52, ax, 44); G.lathe([(.085, 0), (.085, .03), (.075, .04), (.055, .035), (.055, .02), (.035, .02), (.03, .05), (0, .05)], X+s*.065, .28, -.52, ax, 28, 'worn')
        A = [pi+.12+1.30*i/14 for i in range(15)]; r0, r1 = .56, .66; G.side([(r1*math.cos(a), r1*math.sin(a)+.10) for a in A]+[(r0*math.cos(a), r0*math.sin(a)+.10) for a in A[::-1]], .035, s*.545, c=.006)
        # telescope
        G.cyl(.042, .44, s*.82, .27, .80, 'y', 20, .006); G.cyl(.052, .05, s*.82, .07, .80, 'y', 20, .006); G.tube([(s*.82, .06, .80), (s*.82, -.03, .79), (s*.82, -.075, .72), (s*.82, -.085, .60), (s*.82, -.06, .52)], .036, 14); G.cyl(.05, .05, s*.82, -.055, .50, 'z', 18, .008, 'rubber')
        G.box(.09, .10, .13, s*.82, .50, .82, .015); G.cyl(.036, .012, s*.82, .505, .89, 'z', 18, .002, 'glass'); G.tube([(s*.82, .42, .78), (s*.72, .42, .74), (X, .42, .70)], .024, 10); G.cyl(.035, .10, s*.70, .42, .73, 'x', 16, .006, 'worn')
        G.tube([(X, .16, -.62), (X, .02, -.78)], 0, sq=(.05, .035)); G.cyl(.035, .10, X, .01, -.80, 'x', 14, .005, 'worn'); G.cyl(.033, .30, X+s*.02, -.17, -.88, 'y', 16, .006); G.cyl(.016, .12, X+s*.02, .02, -.88, 'y', 10, mat='worn')
    # ==== the heavy housing round the breech, that balances the gun: sloped below, rounded shoulders, two buffer pots, crew's trough
    G.mat = 'cast'
    def sec(z, w, t, b, c=.12): return [(w-c, t, z), (w, t-c*1.3, z), (w, b+c, z), (w-c*.8, b, z), (-(w-c*.8), b, z), (-w, b+c, z), (-w, t-c*1.3, z), (-(w-c), t, z)]
    house = lambda q: q.loft([sec(-.60, .33, .50, -.42), sec(-.72, .44, .66, -.50), sec(-1.35, .46, .72, -.50), sec(-2.08, .44, .62, -.18), sec(-2.17, .40, .56, -.10)])
    G.diff(house, lambda q: [q.lathe([(0, 0), (.105, 0), (.112, .012), (.112, .55), (.095, .60), (0, .60)], s*.27, .57, -1.62, '-z', 40) for s in (-1, 1)], op='UNION')
    for s in (-1, 1): G.lathe([(0, -.06), (.090, -.06), (.090, .004), (.085, .010), (.06, .010), (.055, -.03), (0, -.03)], s*.27, .57, -2.222, '-z', 24, 'worn'); G.bolts(5, .073, s*.27, .57, -2.232, '-z', .009)
    G.diff(lambda q: q.loft([[(x*k, y*k+.03, z) for x, y in rrect(-.24, -.17, .24, .17, .05, 5)] for z, k in ((-2.05, 1.18), (-2.17, 1.04), (-2.24, 1.0), (-2.33, 1.0), (-2.34, .985))]), lambda q: q.cyl(.100, .40, 0, .03, -2.375, 'z', 40, .001))
    G.lathe([(.0985, -.02), (.135, -.02), (.135, .008), (.131, .012), (.118, .012), (.112, .003), (.0985, .003), (.0985, -.02)], .0, .03, -2.34, '-z', 40, 'steel'); G.cyl(.099, .01, 0, .03, -2.178, 'z', 36, .001, 'black')
    for x, y in ((-.19, .13), (.19, .13), (-.19, -.07), (.19, -.07)): G.bolt(x, y, -2.342, .013, ax='-z')
    # operating lever in its slot to starboard, plate and screws to port, sockets
    G.lathe([(.10, 0), (.10, .012), (.085, .012), (.080, 0)], -.455, -.12, -1.55, '-x', 32, 'steel'); G.cyl(.078, .012, -.452, -.12, -1.55, 'x', 28, .002, 'black'); G.box(.05, .17, .035, -.475, -.12, -1.55, .008, 'steel')
    G.box(.03, .20, .34, .462, .18, -1.62, .008); [G.bolt(.478, .18+dy, -1.62+dz, .011, ax='x') for dy in (-.08, .08) for dz in (-.14, .14)]; G.box(.03, .26, .40, -.462, .26, -1.62, .008, 'dark')
    for s in (-1, 1): G.tube([(s*.36, -.44, -1.10), (s*.36, -.56, -1.16), (s*.36, -.56, -1.40), (s*.36, -.40, -1.46)], .018, 9, 'worn')
    G.cyl(.04, .50, 0, .74, -1.0, 'x', 16, .006, 'worn'); G.box(.10, .06, .5, 0, .71, -1.30, .015)
    # ==== gun
    m = 6.545; R.mat = 'gun'
    R.lathe([(.0765, m-.004), (.080, m), (.099, m), (.105, m-.006), (.105, m-.055), (.108, m-.060), (.115, m-.062), (.115, m-.105), (.120, m-.110), (.131, m-.115), (.133, m-.122), (.133, m-.66), (.131, m-.67), (.121, m-.685), (.121, m-.72), (.190, 3.24), (.196, 3.225), (.205, 3.215), (.205, 3.165), (.200, 3.155), (.200, .60)], 0, 0, 0, 'z', 64)
    R.lathe([(.200, .60), (.200, -.55)], 0, 0, 0, 'z', 48, 'slide'); R.lathe([(.200, -.55), (.26, -.56), (.28, -.58), (.28, -.95), (0, -.95)], 0, 0, 0, 'z', 40)
    R.lathe([(.0765, m-.003), (.0765, m-2.6), (0, m-2.6)], 0, 0, 0, 'z', 60, 'bore')
    for i in range(44): a = 2*pi*i/44; R.cube(.0055, .0045, 1.7, .0758*math.cos(a), .0758*math.sin(a), m-.86, 'bore', RZ(a+pi/2))
    return [B, C, G, R], INFO
INFO = dict(elev={'lon_cradle': 4}, muzzle=6.545, stage=dict(kind='concrete', ground=0x9b968b))
VIEWS = [((-4.6, 2.7, 7.6), (0, 1.55, 1.6), 38), ((.9, 2.0, 7.2), (0, 1.75, .8), 30), ((8.0, 2.0, 1.4), (0, 1.65, 1.4), 45), ((2.9, 2.7, -5.4), (0, 1.55, -.6), 38), ((-1.9, 2.3, -4.3), (0, 1.7, -1), 38), ((2.2, 2.4, 4.0), (.4, 1.95, .7), 34)]
def paints(f):
    M = f.material
    return dict(wood=M('wood', 0x5a4028, .55, 0, .3, .5, 0), paint=M('paint', 0x64686a, .55, 0, .4, .6, .28), shield=M('shield', 0x6c7071, .6, 0, .45, .65, .35, streak=.5), cast=M('cast', 0x5e6264, .6, 0, .35, .6, .25), gun=M('gun', 0x585c5e, .5, 0, .3, .5, .14, streak=.15), dark=M('dark', 0x3b3d3e, .6, .1, .3, .7, .35),
        deck=M('deck', 0x4a4c4b, .6, .3, .6, .8, .35), worn=M('worn', 0x85888a, .4, .6, .5, .5, .15), steel=M('steel', 0x7a7d7f, .35, .85, .3, .5, .12), slide=M('slide', 0x8a8c8d, .25, .9, 0, .4, .04, streak=.05), black=M('black', 0x0d0d0d, .85, 0, 0, .1, 0), bore=M('bore', 0x24221f, .35, .7, 0, .4, .1, streak=0),
        leather=M('leather', 0x4b3222, .6, 0, .2, .5, 0), rubber=M('rubber', 0x191919, .8, 0, 0, .4, 0), glass=M('glass', 0x18242c, .08, 0, 0, 0, 0, streak=0))
