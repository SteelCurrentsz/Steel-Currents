"""BM-13-16 "Katyusha" on the ZiS-6 lorry. Truck measured off two photographs of a preserved ZiS-6 (cameras solved; scale from the published
3,360 + 1,080 mm wheelbase). Origin on the ground under the launcher's pivot; the lorry faces +z."""
from kit import *
ZF, Z1, Z2 = 2.25, -1.11, -2.19; WR = .447
def wheel(p, x, z, s, front, inner=False):
    """s: +1 the outer face looks to port."""
    ax = 'x' if s > 0 else '-x'; y = WR-.004
    p.lathe([(.265, -.075), (.30, -.092), (.36, -.098), (.41, -.090), (.436, -.074), (.440, -.045), (.440, .045), (.436, .074), (.41, .090), (.36, .098), (.30, .092), (.265, .075)], x, y, z, ax, 30 if inner else 48, 'rubber')
    for i in range(36):
        a = 2*pi*i/36
        for k in (-1, 1): b = a+(pi/36 if k > 0 else 0); p.cube(.070, .012, .050, x+k*.050, y+.441*math.sin(b), z+.441*math.cos(b), 'rubber', RX(-b+pi/2)@RY(k*.35))
    if not inner: p.ring(.37, .004, x+s*.096, y, z, 'x', 48, 4, 'rubber')
    d = [(.27, .070), (.292, .084), (.290, .096), (.278, .096), (.262, .082), (.255, .040), (.225, .034), (.20, .046), (.13, .060), (.095, .060)] if front else [(.27, .070), (.292, .084), (.290, .096), (.278, .096), (.262, .082), (.252, -.02), (.235, -.050), (.17, -.060), (.10, -.056)]
    off = d[-1][1]; back = [(r, a-.012) for r, a in d[5:]][::-1]
    p.lathe(d+back+[(.243, -.080), (.27, -.080), (.27, .070)], x, y, z, ax, 24 if inner else 40, 'wheel')
    p.lathe([(0, off-.02), (.10, off-.02), (.10, off+.004), (.088, off+.018), (.066, off+.022), (.058, off+.055), (.050, off+.066), (.030, off+.068), (.026, off+.080), (0, off+.080)], x, y, z, ax, 24, 'wheel')
    if inner: return
    for i in range(6): a = 2*pi*i/6+.2; p.bolt(x+s*(off+.002), y+.118*math.sin(a), z+.118*math.cos(a), .017, .018, ax=ax)
    if front:
        for a in (.75, .75+pi):
            c = .185; p.lathe([(.034, .0), (.034, .003), (0, .003)], x+s*.0475, y+c*math.sin(a), z+c*math.cos(a), ax, 18, 'black', r=None)
            p.tube([(x+s*.0505, y+c*math.sin(a)+.034*math.sin(t), z+c*math.cos(a)+.034*math.cos(t)) for t in [2*pi*i/18 for i in range(18)]], .0035, 5, 'wheel', closed=True)
def sweep(p, path, sec, mat):
    """sec: closed (x, off) section carried along a (z, y) path, off along its normal."""
    R = []
    for i, (z, y) in enumerate(path):
        a = path[max(i-1, 0)]; b = path[min(i+1, len(path)-1)]; t = (b[0]-a[0], b[1]-a[1]); l = math.hypot(*t); n = (-t[1]/l, t[0]/l); R.append([(x, y+o*n[1], z+o*n[0]) for x, o in sec])
    p.loft(R, mat)
def smooth(P, n=4):
    out = []
    for i in range(len(P)-1):
        p0, p1, p2, p3 = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, len(P)-1)]
        for k in range(n): t = k/n; out.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a, b, c, d in zip(p0, p1, p2, p3)))
    return out+[P[-1]]
def truck(T):
    # ==== wheels and running gear
    T.mat = 'chassis'
    for s in (-1, 1):
        wheel(T, s*.775, ZF, s, 1)
        for z in (Z1, Z2): wheel(T, s*.955, z, s, 0); wheel(T, s*.735, z, -s, 0, True)
        T.cyl(.13, .07, s*.60, WR, Z1, 'x', 28, .01); T.cyl(.13, .07, s*.60, WR, Z2, 'x', 28, .01); T.cyl(.12, .06, s*.64, WR, ZF, 'x', 28, .01)
        # frame side rail, dropped to its front horn
        T.side([(-3.02, .66), (-3.02, .84), (1.6, .84), (2.55, .80), (2.92, .735), (2.965, .70), (2.95, .665), (2.55, .69), (1.6, .68), (-2.6, .66)], .008, s*.43, c=.002)
        for y in (.836, .665): T.box(.06, .008, 4.6, s*.40, y, -.70, .002)
        # springs: semi-elliptic in front; rocking pair over the bogie
        for i in range(8):
            L = .52-.055*i; T.tube([(s*.43, .60-.10*(1-(k/3)**2)-.012*i+.02, ZF+L*k/3) for k in range(-3, 4)], 0, sq=(.055-.0016*i, .0105))
        for i in range(10):
            L = .52-.045*i; T.tube([(s*.52, .50+.10*(1-(k/3)**2)+.013*i, (Z1+Z2)/2+L*k/3) for k in range(-3, 4)], 0, sq=(.065-.0016*i, .0115))
        T.cyl(.07, .16, s*.52, .60, (Z1+Z2)/2, 'x', 24, .008); T.box(.10, .16, .20, s*.50, .73, (Z1+Z2)/2, .01); T.tube([(s*.30, .36, Z1-.02), (s*.30, .36, Z2+.02)], .022, 10)
        T.cyl(.028, .10, s*.43, .69, 2.93, 'x', 14, .004, 'worn'); T.tube([(s*.43, .64, ZF+.52), (s*.43, .705, 2.92)], 0, sq=(.05, .03))
    for z in (2.88, 1.7, .9, .1, -.75, -1.65, -2.95): T.box(.80, .11, .06, 0, .745, z, .008)
    T.tube([(-.62, WR, ZF), (-.42, .40, ZF), (.42, .40, ZF), (.62, WR, ZF)], 0, sq=(.055, .085)); T.tube([(-.58, .43, ZF-.17), (.58, .43, ZF-.17)], .018, 10); T.tube([(.50, .47, ZF-.12), (.47, .56, ZF-.45), (.47, .66, ZF-.80)], .018, 8)
    for z in (Z1, Z2):
        T.lathe([(.055, -.62), (.058, -.30), (.075, -.20), (.16, -.10), (.185, 0), (.16, .10), (.075, .20), (.058, .30), (.055, .62)], 0, WR, z, 'x', 28); T.lathe([(0, .0), (.06, 0), (.10, .10), (.14, .17), (.14, .25), (0, .25)], 0, WR+.02, z+.27, '-z', 24); T.bolts(10, .165, .10, WR, z, 'x', .010)
    T.tube([(0, .60, .75), (0, .53, -.10), (0, .47, Z1+.27)], .038, 14); T.tube([(0, .47, Z1-.10), (0, .47, Z2+.27)], .034, 12); T.box(.34, .34, .62, 0, .62, 1.0, .05); T.box(.30, .30, .30, 0, .62, .20, .04)
    T.tube([(-.22, .62, 1.6), (-.30, .52, 1.2), (-.30, .50, .4)], .024, 10, 'rust'); T.cyl(.075, .62, -.30, .50, .08, 'z', 24, .02, 'rust'); T.tube([(-.30, .50, -.22), (-.33, .56, -.6), (-.62, .54, -.66)], .022, 10, 'rust')
    T.box(.40, .50, .75, 0, .92, 1.75, .06, 'dark')
    for s in (-1, 1): T.tube([(s*.40, .70, 2.93), (s*.10, .70, 2.93)], .02, 10)
    # ==== running boards, splash panels
    T.mat = 'paint'
    for s in (-1, 1):
        T.box(.31, .022, 1.36, s*.855, .515, .50, .006, 'deck'); T.box(.012, .035, 1.36, s*1.008, .505, .50, .004)
        for i in range(9): T.box(.24, .004, .012, s*.855, .527, -.05+.14*i, .001, 'deck')
        for z in (-.05, .55, 1.0): T.tube([(s*.43, .70, z), (s*.72, .50, z), (s*.98, .495, z)], 0, 'chassis', sq=(.012, .045))
        P = [(s*.598, .85), (s*.690, .60), (s*.704, .525), (s*.722, .525), (s*.712, .61), (s*.612, .85)]; T.front(P if s > 0 else P[::-1], 1.22, .61, c=.001)
        for y in (.77, .67): T.tube([(s*(.632 if y > .7 else .679), y, .02), (s*(.632 if y > .7 else .679), y, 1.2)], .006, 6)
        # wing: crowned, its edge turned down, running into the board
        path = smooth([(1.12, .520), (1.28, .545), (1.44, .66), (1.60, .87), (1.78, 1.06), (2.00, 1.19), (2.25, 1.235), (2.50, 1.185), (2.70, 1.06), (2.84, .90), (2.905, .74)], 3)
        cr = [(.60, .0), (.66, .012), (.75, .020), (.84, .018), (.92, .002), (.97, -.026), (.998, -.065), (1.006, -.105)]; sec = [(s*x, o) for x, o in cr]+[(s*(x-(.010 if x > .97 else 0)), o-(.009 if x < 1.0 else .002)) for x, o in cr[::-1]]
        sweep(T, path, sec if s < 0 else sec[::-1], None); 
        T.side([(1.30, .70), (1.45, .70), (1.62, .89), (1.79, 1.06), (2.0, 1.185), (2.25, 1.232), (2.50, 1.182), (2.62, 1.11), (2.55, .82), (1.35, .68)], .006, s*.60, c=.001)
        T.tube([(s*.45, .76, 2.62), (s*.62, .96, 2.72), (s*.80, 1.03, 2.72)], .014, 8)
    # ==== cab
    T.box(1.20, .03, 1.05, 0, .85, .52, .006, 'dark'); H = .60
    def ring(z0, z1, h, r): return rrect(-h, z0, h, z1, r, 5)
    def cab(q): q.loft([[(x, y, -z) for x, z in ring(-1.03, 0, H-(.012 if y > 2 else 0), .045)] for y in (.84, 1.45, 2.045)])
    def cut(q):
        q.loft([[(x, y, -z) for x, z in ring(-1.005, -.025, H-.025, .03)] for y in (.87, 2.02)])
        q.box(2.0, .43, .60, 0, 1.765, .63, .04)                                        # door windows
        q.box(.32, .405, .2, -.375, 1.748, 1.03, .02); q.box(.68, .405, .2, .195, 1.748, 1.03, .02)     # windscreen: narrow pane to starboard
        q.box(.62, .20, .2, 0, 1.80, 0, .03)
    T.diff(cab, cut); T.box(1.16, .43, .004, 0, 1.75, 1.016, .001, 'glass'); T.box(.66, .24, .004, 0, 1.80, .012, .001, 'glass')
    for s in (-1, 1):
        T.box(.004, .46, .63, s*(H-.014), 1.765, .63, .001, 'glass')
        fr = rrect(.255, .875, 1.005, 2.02, .02, 3)[::1]
        T.side([(z, y) for z, y in fr], .010, s*(H+.001), [[(z, y) for z, y in rrect(.325, 1.55, .935, 1.985, .03, 3)]], c=.003)
        T.tube([(s*(H+.007), y, z) for z, y in rrect(.335, 1.56, .925, 1.975, .03, 3)], .007, 6, closed=True)
        for y in (1.475, 1.355): T.tube([(s*(H+.003), y, .01), (s*(H+.007), y, .26), (s*(H+.007), y, 1.0)], .006, 6)
        for y in (1.90, 1.40, 1.02): T.cyl(.012, .10, s*(H+.010), y, 1.018, 'y', 10, .003); T.box(.012, .06, .05, s*(H+.004), y, 1.0, .003)
        T.cyl(.012, .035, s*(H+.02), 1.415, .33, 'x', 10, mat='worn'); T.tube([(s*(H+.038), 1.415, .33), (s*(H+.040), 1.42, .27), (s*(H+.038), 1.41, .22)], .008, 8, 'worn')
    T.tube([(-H-.002, 1.475, .0), (H+.002, 1.475, .0)], .006, 6); T.tube([(-.58, 1.53, 1.034), (.58, 1.53, 1.034)], .008, 6)
    # roof: canvas over slats, its drip rail, the peak before the windscreen
    def rf(z, d=0, dy=0): return [(x*(1+d), 2.045+dy+(.075*(1-(x/.62)**2)+.022)*min(1, .55+z*1.2 if z < .375 else 1)*(1 if z < .9 else 1-.25*(z-.9)/.2), z) for x in [-.625+1.25*i/12 for i in range(13)]]
    T.loft([[*(rf(z)), (.615, 2.040, z), (-.615, 2.040, z)][::-1] for z in (-.015, .0, .12, .3, .6, .9, 1.06)], 'canvas')
    for s in (-1, 1): T.tube([(s*.622, 2.052, -.01), (s*.622, 2.052, 1.07)], .008, 6)
    T.loft([[(-.62, 2.085-.0, 1.055), (.62, 2.085, 1.055), (.62, 2.060, 1.055), (-.62, 2.060, 1.055)], [(-.62, 1.955, 1.225), (.62, 1.955, 1.225), (.62, 1.946, 1.225), (-.62, 1.946, 1.225)]])
    for s in (-1, 1): T.tri_plate([(s*.62, 2.085, 1.055), (s*.62, 1.950, 1.225), (s*.62, 1.93, 1.04)]) if hasattr(T, 'tri_plate') else T.side([(1.045, 1.93), (1.225, 1.946), (1.055, 2.085)], .006, s*.617, c=.001)
    # seat, dash, wheel, levers
    T.box(1.08, .16, .46, 0, 1.10, .32, .05, 'leather'); T.box(1.08, .48, .12, 0, 1.38, .10, .05, 'leather'); T.box(1.10, .16, .06, 0, 1.46, .95, .02); T.handwheel(.215, .29, 1.42, .68, 'z', spokes=4, t=.014, mat='dark') if False else None
    with T.at(Matrix.Translation((.29, 1.42, .66))@RX(-.95)): T.ring(.215, .014, 0, 0, 0, 'z', 40, 8, 'dark'); [T.tube([(0, 0, -.02), (.21*math.cos(a), .21*math.sin(a), 0)], .008, 6, 'dark') for a in (0, pi/2, pi, 1.5*pi)]; T.cyl(.03, .04, 0, 0, -.015, 'z', 14, mat='dark'); T.cyl(.016, .70, 0, 0, .33, 'z', 10, mat='dark')
    T.tube([(0, .87, .75), (-.02, 1.22, .62)], .010, 8, 'dark'); T.cyl(.02, .03, -.02, 1.235, .615, 'y', 12, .008, 'dark')
    # ==== scuttle and bonnet
    def hr(z, w, yb, ym, yt, k): 
        a = [(w, yb), (w, ym)]+[(w*(abs(math.cos(t)))**k, ym+(yt-ym)*math.sin(t)**.85) for t in [pi*i/16*.5 for i in range(1, 16)]]+[(0, yt)]
        return [(x, y, z) for x, y in a]+[(-x, y, z) for x, y in a[::-1][1:]]
    C = [(1.02, .59, .845, 1.36, 1.525, .55), (1.06, .575, .845, 1.36, 1.522, .60), (1.12, .52, .845, 1.355, 1.515, .70), (1.18, .478, .845, 1.35, 1.507, .78), (1.25, .457, .845, 1.345, 1.50, .80)]
    T.loft([hr(*c) for c in C]); T.loft([hr(1.25, .452, .85, 1.345, 1.497, .8), hr(1.75, .372, .85, 1.345, 1.492, .8), hr(2.285, .287, .85, 1.345, 1.485, .8)])
    def hx(z): return .457-(z-1.25)*.160
    for s in (-1, 1):
        T.tube([(s*(hx(1.255)+.003), 1.345, 1.255), (s*(hx(2.28)+.003), 1.345, 2.28)], .008, 8); T.tube([(s*(hx(1.255)+.002), 1.325, 1.255), (s*(hx(2.28)+.002), 1.325, 2.28)], .004, 6); T.tube([(s*.462, .86, 1.25), (s*.462, 1.34, 1.25)], .005, 6)
        for i in range(17):
            z = 1.385+.0355*i; x = hx(z); T.loft([[(s*(x-.004), y, z-.011), (s*(x+.013*k), y, z-.004), (s*(x-.004), y, z+.010)][::int(s)] for y, k in ((.915, .1), (.935, 1), (1.225, 1), (1.250, .1))])
        T.tube([(s*(hx(1.32)+.01), .93, 1.32), (s*(hx(1.32)+.03), .90, 1.33), (s*(hx(1.32)+.045), .865, 1.33)], .009, 8, 'worn'); T.box(.045, .03, .04, s*(hx(1.32)+.03), .86, 1.33, .006)
        T.tube([(s*.42, .84, 1.2), (s*.32, .84, 2.28)], 0, sq=(.02, .03))
    T.tube([(0, 1.500, 1.25), (0, 1.488, 2.28)], .006, 6)
    # radiator: black shell, arched top, honeycomb behind it, cap and badge
    def shell(h, yt, yb): return [(h, yb)]+[(h, yt-.17)]+[(h*math.cos(a)**.75, yt-.17+.17*math.sin(a)**.8) for a in [pi*i/20 for i in range(1, 10)]]+[(0, yt)]+[(-h*math.cos(a)**.75, yt-.17+.17*math.sin(a)**.8) for a in [pi*i/20 for i in range(9, 0, -1)]]+[(-h, yt-.17), (-h, yb)]
    def core(): return [(.245, .87), (.245, 1.33), (.21, 1.385), (.10, 1.395), (.075, 1.375), (-.075, 1.375), (-.10, 1.395), (-.21, 1.385), (-.245, 1.33), (-.245, .87)]
    T.front(shell(.310, 1.505, .78), .15, 2.345, [core()], mat='shell', c=.012); T.box(.49, .53, .02, 0, 1.13, 2.36, .002, 'core')
    for i in range(24): T.box(.003, .50, .006, -.235+.0204*i, 1.12, 2.372, .001, 'shell')
    for i in range(11): T.box(.488, .003, .005, 0, .89+.043*i, 2.374, .001, 'shell')
    T.tube([(x, y, 2.421) for x, y in core()], .006, 6, 'shell', closed=True); T.lathe([(0, 0), (.035, 0), (.035, .012), (.042, .016), (.042, .034), (.020, .042), (0, .042)], 0, 1.500, 2.345, 'y', 20, 'worn')
    T.lathe([(0, 0), (.020, 0), (.018, .005), (0, .006)], 0, 1.437, 2.419, 'z', 6, 'red')
    # lamps on their cross bar
    T.tube([(-.60, 1.00, 2.50), (-.40, 1.02, 2.53), (.40, 1.02, 2.53), (.60, 1.00, 2.50)], .013, 10, 'shell')
    for s in (-1, 1):
        T.lathe([(0, -.155), (.05, -.150), (.092, -.115), (.116, -.06), (.122, 0), (.128, .006), (.128, .024), (.120, .030), (.114, .024), (.114, .002), (0, .002)], s*.40, 1.15, 2.60, 'z', 36, 'shell'); T.lathe([(0, .004), (.1135, .004), (.1135, .024), (.09, .034), (.05, .041), (0, .043)], s*.40, 1.15, 2.60, 'z', 36, 'lens'); T.cyl(.016, .12, s*.40, 1.04, 2.53, 'y', 12, .003, 'shell')
HY, HZ = 1.30, -2.30; TR = math.radians(3.8); X4 = (.165, .44, .77, 1.04); RX4 = [-x for x in X4[::-1]]+list(X4); SX = .605
def loc(y, z): dy, dz = y-HY, z-HZ; return dy*math.cos(TR)-dz*math.sin(TR), dz*math.cos(TR)+dy*math.sin(TR)      # as she lies in travel -> along her rails
RB = loc(2.507, 1.33)[0]; RT = RB+.162; Z0, ZE = loc(2.24, -3.50)[1], loc(2.507, 1.31)[1]
def fender(T):
    T.mat = 'paint'
    path = smooth([(-2.72, .40), (-2.69, .60), (-2.60, .80), (-2.47, .93), (-2.32, .972), (-1.7, .985), (-1.10, .972), (-.92, .925), (-.78, .82), (-.66, .64), (-.56, .47)], 3)
    for s in (-1, 1):
        cr = [(.62, 0), (.80, .004), (1.05, .002), (1.075, -.008), (1.082, -.05)]; sec = [(s*x, o) for x, o in cr]+[(s*(x-(.008 if x > 1.06 else 0)), o-(.007 if x < 1.08 else .001)) for x, o in cr[::-1]]
        sweep(T, path, sec if s < 0 else sec[::-1], None); T.tube([(s*1.080, y-.045, z) for z, y in path[1:-1]], .006, 6)
        for z in (-2.35, -1.65, -.95): T.tube([(s*.43, .80, z), (s*.62, .93, z), (s*1.04, .955, z)], 0, 'chassis', sq=(.012, .04))
        # box step between the wing and the cab, stowage behind it
        T.box(.40, .30, .42, s*.83, .70, -.30, .010); T.box(.39, .012, .40, s*.83, .853, -.30, .003); [T.box(.012, .06, .03, s*1.035, .80, -.30+d, .003, 'worn') for d in (-.12, .12)]
def under(T):
    """What is bolted to the truck: sub-frame, turning ring, spare wheel, jacks, rear board."""
    T.mat = 'paint'
    for s in (-1, 1):
        T.box(.09, .07, 2.75, s*.40, .875, -1.62, .006); [T.box(.115, .14, .05, s*.40, .84, z, .006) for z in (-2.7, -1.9, -1.0, -.42)]
        T.cyl(.030, .62, s*.43, .74, -3.06, 'y', 18, mat='worn'); T.cyl(.055, .24, s*.43, .76, -3.06, 'y', 20, .008); T.box(.14, .10, .10, s*.43, .76, -3.03, .010); T.lathe([(0, .0), (.10, .0), (.10, .015), (.05, .035), (.03, .06), (0, .06)], s*.43, .39, -3.06, 'y', 24); T.cyl(.05, .035, s*.43, 1.055, -3.06, 'y', 20, .005); T.tube([(s*.43-.14, 1.055, -3.06), (s*.43+.14, 1.055, -3.06)], .010, 8, 'worn')
        for k in range(14): T.ring(.0305, .0035, s*.43, .47+.012*k, -3.06, 'y', 14, 4, 'worn')
    for z in (-2.95, -2.2, -.35): T.box(.90, .07, .08, 0, .875, z, .006)
    T.box(1.30, .012, 1.9, 0, .918, -1.55, .003); T.lathe([(.36, 0), (.50, 0), (.50, .030), (.47, .034), (.47, .040), (.36, .040), (.36, 0)], 0, .922, -1.45, 'y', 56, 'worn'); T.bolts(24, .485, 0, .952, -1.45, 'y', .010)
    wheel(T, -.90, .02, -1, 0) if False else None
    with T.at(Matrix.Translation((-.905, 1.235-WR+.004, -.16))): wheel(T, 0, 0, -1, 0)
    T.mat = 'paint'; T.box(.10, .50, .07, -.755, 1.06, -.16, .008); T.tube([(-.42, .84, -.16), (-.75, .84, -.16)], .03, 12); T.cyl(.035, .16, -.80, 1.235, -.16, 'x', 16, .004); T.cyl(.05, .03, -.985, 1.235, -.16, 'x', 6, .005, 'worn'); T.box(.72, .05, .05, -.60, 1.235, -.16, .006) if False else None
    T.box(1.24, .16, .025, 0, .74, -3.04, .005); [T.lathe([(0, 0), (.04, 0), (.04, .02), (.03, .03), (0, .032)], s*.54, .74, -3.055, '-z', 20, 'red') for s in (-1, 1)]; T.tube([(-.10, .70, -3.05), (-.10, .70, -3.13), (.10, .70, -3.13), (.10, .70, -3.05)], .016, 8, 'chassis')
def turn(U):
    """Turning frame: girders, the brackets the rack hinges on, laying gear to port."""
    U.mat = 'paint'; p = lambda y, z: (y-.96, z+1.45)
    def B(w, h, d, x, y, z, *a): U.box(w, h, d, x, y-.96, z+1.45, *a)
    for s in (-1, 1):
        for y in (.972, 1.058): B(.075, .008, 2.10, s*.47, y, -1.30, .001)
        B(.008, .090, 2.10, s*.445, 1.015, -1.30, .001)
        # hinge bracket: two cheeks and a foot
        for x in (SX-.045, SX+.045):
            U.side([(z+1.45, y-.96) for z, y in [(-2.44, 1.06), (-2.40, 1.18), (HZ-.075, HY)]+[(HZ+.075*math.cos(a), HY+.075*math.sin(a)) for a in [pi-pi*i/12 for i in range(1, 12)]]+[(HZ+.075, HY), (-2.02, 1.10), (-1.98, 1.06)]], .010, s*x, c=.002)
        B(.26, .012, .50, s*(SX-.05), 1.062, -2.21, .002); [U.bolt(s*(SX+dx), 1.068-.96, z+1.45, .013, ax='y') for dx in (-.10, .0) for z in (-2.42, -2.0)]; U.cyl(.045, .20, s*SX, HY-.96, HZ+1.45, 'x', 24, .004, 'worn'); U.cyl(.062, .035, s*(SX+.085), HY-.96, HZ+1.45, 'x', 24, .006); U.cyl(.062, .035, s*(SX-.085), HY-.96, HZ+1.45, 'x', 24, .006)
        B(.10, .06, .14, s*.47, 1.09, -.95, .008); B(.09, .02, .10, s*.47, 1.13, -.95, .004, 'rubber')
    for z in (-2.33, -1.75, -1.10, -.27): B(.94, .085, .07, 0, 1.015, z, .005)
    B(.88, .010, 1.0, 0, 1.055, -1.45, .002)
    # elevating gear: gear box on the frame, screw tube swings on it
    B(.30, .16, .26, 0, 1.12, -.36, .02); [U.cyl(.05, .05, s*.135, 1.16-.96, -.36+1.45, 'x', 20, .005) for s in (-1, 1)]; U.tube([(.10, 1.12-.96, -.36+1.45), (.74, 1.12-.96, -.36+1.45)], .016, 10, 'worn') if False else None
    # laying gear to port: shafts out to two handwheels, their boxes and post
    U.tube([(.10, .15, -.36+1.45), (.70, .15, -.36+1.45)], .016, 10, 'worn'); B(.12, .16, .14, .72, 1.12, -.36, .015); U.tube([(.72, .16, .98), (.72, .16, -.25)], .016, 10, 'worn')
    B(.10, .42, .12, .72, 1.20, -1.78, .012); B(.26, .06, .14, .60, 1.05, -1.78, .008); U.cyl(.05, .10, .79, 1.32-.96, -1.78+1.45, 'x', 20, .006); U.handwheel(.135, .86, 1.32-.96, -1.78+1.45, 'x', 'worn', spokes=4, knob=True, t=.010)
    U.cyl(.045, .10, .72, 1.18-.96, -1.68+1.45, 'z', 20, .006); U.handwheel(.115, .72, 1.18-.96, -1.58+1.45, 'z', 'worn', spokes=4, knob=True, t=.009)
def rack(K, R):
    K.mat = 'paint'; q = lambda x, y, z: (x, *loc(y, z)); L = ZE-Z0; zc = (ZE+Z0)/2; yc = (RB+RT)/2
    # eight guides: web with its lightening slots, broad flange above and below with raised edges and a runner down the middle
    n = 33; pit = .1045; z1 = ZE-.045-.026; sl = []
    for i in range(43):
        z = z1-pit*i
        if z < Z0+.52: break
        if min(abs(z-t) for t in TB) < .085: continue
        sl.append([(z+.027*math.cos(a), yc+(.024 if math.sin(a) > 0 else -.024)+.027*math.sin(a)) for a in [2*pi*k/10+pi/10 for k in range(10)]])
    for x in RX4:
        K.side([(Z0, RB+.006), (ZE, RB+.006), (ZE, RT-.006), (Z0, RT-.006)], .007, x, sl, c=.0004)
        for y, d in ((RT-.004, 1), (RB+.004, -1)):
            f = [(x-.052, y+d*.012), (x-.050, y+d*.012), (x-.046, y+d*.001), (x-.012, y+d*.004), (x-.008, y+d*.012), (x+.008, y+d*.012), (x+.012, y+d*.004), (x+.046, y+d*.001), (x+.050, y+d*.012), (x+.052, y+d*.012), (x+.050, y-d*.006), (x-.050, y-d*.006)]
            K.loft([[(a, b, z) for a, b in f][::d] for z in (Z0, ZE)][::1])
        for k in range(5): 
            for s in (-1, 1): K.cube(.014, .140, .010, x+s*.0105, yc, Z0+.06+.085*k)
        for y, d in ((RT, 1), (RB, -1)): K.box(.034, .030, .06, x, y+d*.010, Z0+.12, .003, 'worn'); K.box(.026, .022, .04, x+.040, y+d*.012, Z0+.02, .003, 'black')       # stop and firing contact
        K.tube([(x+.0125, yc-.03, Z0+.42), (x+.0125, RB+.022, Z0+.55), (x+.0125, RB+.022, ZE-1.4)], .005, 5, 'rubber')
    for t in TB:
        K.tube([(-1.095, yc, t), (1.095, yc, t)], .032, 18)
        for x in RX4: K.cyl(.046, .034, x, yc, t, 'x', 20, .004)
        for s in (-1, 1): K.lathe([(0, 0), (.040, 0), (.040, .016), (.030, .020), (.012, .020), (0, .024)], s*1.092, yc, t, 'x' if s > 0 else '-x', 20)
    # ==== truss
    r = .029
    for s in (-1, 1):
        x = s*SX; T = lambda a, b, rr=r, k=12: K.tube([q(x, *a), q(x, *b)], rr, k)
        und = lambda z: 2.507-(1.33-z)*math.tan(TR)
        for z in (-2.80, -1.30, -.12): K.box(.085, .10, .16, x, RB-.052, loc(und(z), z)[1], .008); K.box(.36, .010, .13, x, RB-.012, loc(und(z), z)[1], .002)
        T((HY, HZ), (und(-2.80)-.09, -2.80)); T((HY+.02, HZ+.04), (und(-1.36)-.09, -1.36)); T((1.33, -1.10), (und(-1.24)-.09, -1.24)); T((1.33, -1.04), (und(-.14)-.09, -.14)); T((HY, HZ), (1.31, -1.06))
        T((1.955, -2.655), (1.957, -.395), .023); T((und(-.12)-.13, -.12), (und(.74)-.03, .74), .025); K.cyl(.032, .10, x, RB-.022, loc(und(.74), .74)[1], 'x', 18, .005); K.box(.10, .02, .12, x, RB-.006, loc(und(.74), .74)[1], .003)
        # gussets at the corners
        g = lambda P: K.side([loc(y, z)[::-1] for z, y in P], .008, x, c=.001)
        g([(-2.36, 1.28), (-1.98, 1.28), (-2.00, 1.40), (-2.13, 1.52), (-2.45, 1.50)]); g([(-1.22, 1.29), (-.90, 1.29), (-.88, 1.44), (-1.02, 1.50), (-1.17, 1.50)])
        K.tube([q(x, 1.90, -2.63), q(-x, 1.345, -1.06)], .020, 10); K.tube([q(x, 1.957, -.41), q(-x, 1.34, -1.06)], .018, 10)
        K.tube([q(s*.17, und(-.05)-.02, -.05), q(s*.19, 1.96, -.38)], .020, 10)
    for a, rr in (((HY, HZ), .036), ((1.31, -1.06), .030), ((1.955, -2.655), .023), ((1.957, -.395), .028)): K.tube([q(-SX, *a), q(SX, *a)], rr, 14)
    for z in (-2.80, -1.30, -.12): K.tube([(-SX, RB-.075, loc(2.3, z)[1]), (SX, RB-.075, loc(2.3, z)[1])], .024, 12) if z > -1 else None
    K.cyl(.05, .12, 0, *loc(1.957, -.395), 'x', 20, .006, 'worn')
    # sight on its bracket to port, over the handwheels
    a, b = loc(1.50, -1.95); K.tube([(SX, a-.05, b), (.80, a-.05, b), (.80, a+.10, b)], .016, 10); K.box(.06, .10, .10, .80, a+.13, b, .01); K.cyl(.03, .16, .80, a+.25, b, 'y', 18, .005, 'dark'); K.cyl(.034, .06, .80, a+.35, b, 'y', 18, .006, 'dark'); K.cyl(.018, .10, .80, a+.17, b-.08, 'z', 14, .003, 'dark'); K.cyl(.024, .025, .80, a+.17, b-.14, 'z', 14, .003, 'rubber'); K.box(.03, .035, .012, .80, a+.355, b+.034, .003, 'glass')
def rocket(R):
    """M-13: 132 mm, 1.41 m, four fins; origin on its axis at the tail."""
    R.mat = 'rocket'; k = .066
    R.lathe([(0, .10), (.030, .10), (.036, 0), (.046, 0), (.040, .10), (.050, .16), (.0635, .20), (.0635, .28), (k, .285), (k, .80), (.0645, .803), (.0645, .812), (k, .815), (k, 1.05), (.0645, 1.10), (.060, 1.17), (.0525, 1.235), (.042, 1.295), (.032, 1.335)], 0, 0, 0, 'z', 20)
    R.lathe([(.032, 1.335), (.031, 1.355), (.026, 1.375), (.020, 1.392), (.014, 1.400), (.013, 1.410), (0, 1.412)], 0, 0, 0, 'z', 12, 'brass')
    for i in range(4):
        with R.at(RZ(pi/4+pi/2*i)): R.side([(.015, .040), (.150, .052), (.150, .125), (.060, .19), (.015, .19)], .0045, 0, c=.0008); R.box(.012, .012, .19, 0, .058, .11, .002)
    for z in (.33, .98): 
        for s in (-1, 1): R.cyl(.012, .016, 0, s*(k+.007), z, 'y', 8, None, 'worn')
def screw(S, R):
    S.lathe([(0, -.05), (.048, -.05), (.052, -.02), (.052, .74), (.056, .745), (.056, .80), (.044, .80), (.044, .0), (0, .0)], 0, 0, 0, 'z', 24, 'paint'); S.cyl(.045, .22, 0, 0, 0, 'x', 20, .005, 'paint')
    R.lathe([(0, .06), (.030, .06), (.030, -.80), (0, -.80)], 0, 0, 0, 'z', 16, 'worn'); R.cyl(.044, .09, 0, 0, 0, 'x', 20, .005, 'paint'); [R.ring(.0305, .0032, 0, 0, -.76+.022*k, 'z', 12, 3, 'worn') for k in range(18)]
    
TB = [loc(2.31, -2.84)[1], loc(2.42, -1.33)[1], loc(2.53, .50)[1]]
SB = (1.16, -.36); ST = loc(1.957, -.395)       # elevating screw: foot on the turning frame (truck's metres), head on the rack (rack's own)
def build():
    T = Part('kat_truck'); truck(T); fender(T); under(T); U = Part('kat_turn', (0, .96, -1.45), 'kat_truck'); turn(U)
    K = Part('kat_rack', (0, HY-.96, HZ+1.45), 'kat_turn'); rack(K, None); R = Part('kat_rocket', (RX4[0], RT+.022+.066, Z0-.26), 'kat_rack'); rocket(R)
    S = Part('kat_screw', (0, SB[0]-.96, SB[1]+1.45), 'kat_turn'); H = Part('kat_rod', (0, *ST), 'kat_rack'); screw(S, H)
    return [T, U, K, R, S, H], INFO
SEATS = [(x, y, Z0-.26) for y in (RT+.022+.066, RB-.022-.066) for x in RX4]      # one rocket above and one below each guide, in the rack's frame
def pose(obs, deg):
    """Rack laid at deg; the screw's two halves kept in line between their pins."""
    e = math.radians(deg); y, z = ST; ty, tz = HY+y*math.cos(e)+z*math.sin(e), HZ+z*math.cos(e)-y*math.sin(e); a = math.atan2(ty-SB[0], tz-SB[1])
    obs['kat_rack'].rotation_euler = (-e, 0, 0); obs['kat_screw'].rotation_euler = (-a, 0, 0); obs['kat_rod'].rotation_euler = (-(a-e), 0, 0); return math.hypot(ty-SB[0], tz-SB[1])
INFO = dict(elev={}, muzzle=ZE, copies={'kat_rocket': SEATS}, stage=dict(kind='mud', ground=0x8d8674))
VIEWS = [((-5.4, 2.3, 8.2), (0, 1.25, -.2), 40, 3.8), ((-9.0, 1.9, -.2), (0, 1.3, -.5), 40, 3.8), ((5.2, 2.3, 7.4), (0, 1.7, -.6), 34, 32), ((-4.0, 2.4, -7.6), (0, 1.5, -1.2), 38, 32), ((4.6, 2.2, -4.4), (0, 1.4, -1.5), 36, 3.8), ((-2.6, 2.7, -5.6), (-.3, 1.9, -2.6), 45, 3.8), ((-2.5, 1.8, 5.0), (-.1, 1.15, 1.7), 34, 3.8), ((-2.7, 3.2, -4.9), (-.7, 2.25, -2.9), 45, 3.8)]
def paints(f):
    M = f.material
    return dict(paint=M('paint', 0x47502f, .6, 0, .35, .6, .2), chassis=M('chassis', 0x26271f, .7, .1, .3, .9, .3), wheel=M('wheel', 0x434b2d, .65, 0, .4, .9, .25), rubber=M('rubber', 0x1b1b1a, .9, 0, .1, .9, 0), deck=M('deck', 0x3c4229, .7, .1, .7, .9, .3), dark=M('dark', 0x1d1e1b, .7, .1, .2, .5, .1), shell=M('shell', 0x3d4529, .5, .05, .4, .5, .15),
        core=M('core', 0x111110, .8, .3, 0, .3, 0), canvas=M('canvas', 0x2f3222, .9, 0, .1, .5, 0), leather=M('leather', 0x2a211a, .7, 0, .3, .5, 0), worn=M('worn', 0x6d6e68, .4, .7, .4, .6, .2), glass=M('glass', 0x141a1c, .06, 0, 0, .1, 0, streak=0), lens=M('lens', 0xb9bdb6, .08, .3, 0, .1, 0, streak=0), rust=M('rust', 0x4a3626, .9, .1, .1, .6, .7), black=M('black', 0x0b0b0b, .9, 0, 0, .1, 0), red=M('red', 0x7a1f1a, .5, 0, .2, .3, 0),
        brass=M('brass', 0x8a6d35, .4, .8, .3, .4, .1), wood=M('wood', 0x3a2a1c, .5, 0, .3, .5, 0), steel=M('steel', 0x777975, .38, .85, .3, .5, .15), rocket=M('rocket', 0x4c5434, .5, 0, .3, .4, .05))
