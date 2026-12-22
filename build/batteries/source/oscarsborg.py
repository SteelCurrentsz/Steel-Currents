"""Oscarsborg: 28 cm Krupp coast gun of 1892 (Moses, Aron, Josva) on its front-pivot carriage. Every size here was triangulated from
two photographs (nortfort.ru, "Aron" from starboard aft and a sister from port aft) scaled by the gun's 11.2 m. S: the survey's own z, pivot at 2.0."""
from kit import *
S = T(0, 0, -2.0); R, RO, CY, K = 2.06, 2.23, 1.99, .635
TZ = .35; TY = 2.3+.07*(TZ+2.69); GR = 6.9
PH = math.asin(R/RO)
def tend(x): return 1.37+2.63*math.sqrt(max(0, 1-(x/R)**2))
def roof(a, t, d=0): return ((RO+d)*math.sin(a), CY+(RO+d)*math.cos(a)-K*t, t)
def slope(z): return 1.95-.083*(z+.09)              # top of the slide's girders, rising aft
def oval(cx, cy, w, h, n=8, tilt=0):
    r = w/2; o = arc(r, 0, pi, n, 0, h/2-r)+arc(r, pi, 2*pi, n, 0, -h/2+r); c, s = math.cos(tilt), math.sin(tilt)
    return [(cx+x*c-y*s, cy+x*s+y*c) for x, y in o]
def build():
    B = Part('osc_base'); C = Part('osc_carriage'); U = Part('osc_top', (0, 0, 0), 'osc_carriage'); G = Part('osc_gun', (0, TY, TZ-2.0), 'osc_carriage')
    # ==== what is let into the emplacement: rack ring, wheel path, pedestal ====
    B.mat = 'paint'
    B.lathe([(GR-.10, 0), (GR-.10, .05), (GR-.08, .07), (GR, .07), (GR, .125), (GR+.015, .14), (GR+.085, .14), (GR+.10, .125), (GR+.10, .07), (GR+.20, .06), (GR+.20, 0)], 0, 0, 0, 'y', 128)
    n = 360
    for i in range(n):
        a = 2*pi*i/n; B.cube(.045, .055, .045, (GR-.02)*math.cos(a), .098, (GR-.02)*math.sin(a), 'steel', RY(-a))
    B.lathe([(6.12, 0), (6.12, .012), (6.18, .02), (6.18, .035), (6.36, .035), (6.36, .02), (6.42, .012), (6.42, 0)], 0, 0, 0, 'y', 128, 'steel')
    B.lathe([(0, .72), (.60, .72), (.63, .69), (.66, .50), (.74, .30), (.90, .12), (1.02, .10), (1.10, .085), (1.10, 0), (0, 0)], 0, 0, .24, 'y', 56)
    for i in range(12):
        a = 2*pi*i/12; B.side([(.62, .62), (1.02, .10), (.62, .10)], .05, 0, c=.006) if False else B.tube([(.60*math.cos(a), .60, .24+.60*math.sin(a)), (.98*math.cos(a), .10, .24+.98*math.sin(a))], 0, sq=(.05, .10))
    B.bolts(24, 1.055, 0, .085, .24, 'y', .032)
    # ==== carriage ====
    with C.at(S), U.at(S): carriage(C, U)      # U: the top carriage, which runs back up the slide with the gun
    # ==== gun ====
    gun(G)
    return [B, C, U, G], INFO
def carriage(p, U):
    p.mat = U.mat = 'paint'
    # ---- the shield's roof: a round arch drawn out down a slope until it meets the round front
    N, M_ = 40, 14
    def shell(q):
        A = [-math.asin(R*math.cos(pi*i/48)/RO) for i in range(49)]; rings = []
        for k in range(M_+1):
            f = k/M_; o = [roof(a, -.10+f*(tend(roof(a, 0)[0])+.13)) for a in A]; i_ = [roof(a, -.10+f*(tend(roof(a, 0)[0])+.13), -.045) for a in A[::-1]]; rings.append(o+i_)
        q.loft(rings, strip=True)
    slot = [(-.47, 1.60)]+[(-.47+.94*i/10, 1.60-.25*math.sin(pi*i/10)) for i in range(1, 10)]+[(.47, 1.60), (.47, 3.25)]+[(.47*math.cos(pi*i/12), 3.25+.47*math.sin(pi*i/12)) for i in range(1, 12)]+[(-.47, 3.25)]
    p.diff(shell, lambda q: q.flat(slot, 3, 2.8, c=.0001))
    # rim of the port, turned in
    p.tube([(x, roof(math.asin(x/RO), z)[1]-.03, z) for x, z in slot], 0, closed=True, sq=(.10, .025))
    # front wall, round in plan, and the flat sides with their slots
    Th = [pi*i/48 for i in range(49)]; W = []
    for t in Th:
        x, z = R*math.cos(t), 1.37+2.63*math.sin(t); y1 = roof(math.asin(max(-1, min(1, x/RO))), z)[1]-.012; k = .965
        W.append([(x, .85, z), (x, y1, z), (x*k, y1, 1.37+(z-1.37)*k), (x*k, .85, 1.37+(z-1.37)*k)])
    p.loft(W)
    for s in (-1, 1): p.side([(0, .85), (1.37, .85), (1.37, 1.965), (0, 2.835)], .035, s*(R-.018), [oval(.66, 1.53, .48, .82)])
    # rear frame: plate with the great opening and its lightening holes, rounded flange standing aft round the edge
    out = [(R, .85)]+[(RO*math.sin(a), CY+RO*math.cos(a)) for a in [PH-2*PH*i/36 for i in range(37)]]+[(-R, .85)]
    out = [(x*.985, y-.01 if y > 1 else y) for x, y in out]
    inn = [(1.0, .97), (1.0, 1.15), (1.05, 1.60), (1.22, 1.95), (1.32, 2.25)]+[(1.33*math.cos(a), 2.42+1.24*math.sin(a)) for a in [pi*i/24 for i in range(25)]]+[(-1.32, 2.25), (-1.22, 1.95), (-1.05, 1.60), (-1.0, 1.15), (-1.0, .97)]
    holes = [inn]
    for s in (-1, 1):
        holes.append(oval(s*1.60, 2.76, .30, .62, tilt=s*.30))
        holes.append([(s*x, y) for x, y in [(1.36, 1.22), (1.40, 1.13), (1.50, 1.10), (1.72, 1.10), (1.81, 1.14), (1.84, 1.24), (1.76, 1.72), (1.72, 1.82), (1.64, 1.86), (1.56, 1.82), (1.50, 1.70), (1.38, 1.30)]])
    p.front(out, .03, 0, holes, c=.005)
    for s in (-1, 1):
        p.tube([(s*(R-.055), 2.86, -.03), (s*(R-.055), 1.02, -.03), (s*(R-.10), .90, -.03), (s*(R-.22), .865, -.03), (s*1.05, .865, -.03)], 0, sq=(.10, .13) if False else (.13, .025))
        p.rivets((s*(R-.10), 1.05, -.018), (s*(R-.10), 2.80, -.018), 19, .017, '-z')
    A = [(-PH+2*PH*i/54) for i in range(55)]
    p.tube([((RO-.055)*math.sin(a), CY+(RO-.055)*math.cos(a), -.05) for a in A], 0, sq=(.10, .025))
    p.tube([((RO-.15)*math.sin(a), CY+(RO-.15)*math.cos(a), -.022) for a in A], 0, sq=(.02, .15))
    for a in A: p.rivet((RO-.17)*math.sin(a), CY+(RO-.17)*math.cos(a), -.032, .019, '-z')
    q = [(1.33*1.055*math.cos(a), 2.42+1.24*1.055*math.sin(a)) for a in [-.35+(pi+.7)*i/40 for i in range(41)]]
    p.tube([(x, y, -.022) for x, y in q], 0, sq=(.02, .12))
    for x, y in q: p.rivet(x, y, -.032, .016, '-z')
    p.box(.10, .50, .02, 0, 3.93, -.025, .004)
    for dx in (-.028, .028): p.rivets((dx, 3.73, -.035), (dx, 4.10, -.035), 5, .015, '-z')
    # web frames behind the plate
    for t in (.75, 1.5):
        a0 = [(-PH*.97+2*PH*.97*i/30) for i in range(31)]
        for sgn in ((1,) if t < 1 else (1, -1)):
            P = [roof(a, min(t, tend(roof(a, 0)[0])-.06), -.10) for a in (a0 if t < 1 else [sgn*(.26+(PH*.95-.26)*i/14) for i in range(15)])]; p.tube(P, 0, sq=(.05, .11))
    # rivets outside: the two rows round the rear edge, the crown joint, the slanting joints, the wavy joint over the front wall
    def rr(a, t, r=.020):
        x, y, z = roof(a, t); n = Vector((math.sin(a), math.cos(a), K*math.cos(a))).normalized(); f = Vector((0, 0, 1)).rotation_difference(n).to_matrix().to_4x4()
        p.lathe([(r, 0), (r*.8, r*.42), (0, r*.62)], x, y, z, 'z', 6, r=f)
    for i in range(29):
        a = -PH+.05+(2*PH-.10)*i/28; rr(a, .02); rr(a+.02, .17)
    for d in (-.016, .016):
        for i in range(8): rr(d, .06+i*.055)
    for s in (-1, 1):                                                                       # joint from the hinges out and down to the corner
        L = [(.27+(.92*PH-.27)*i/24) for i in range(25)]
        for a in L:
            t = 1.62-.30*((a-.27)/(PH-.27))**1.5
            if t < tend(roof(a, 0)[0])-.12: rr(s*a, t); rr(s*a, t+.09)
        p.tube([roof(s*a, min(1.665-.30*((a-.27)/(PH-.27))**1.5, tend(roof(a, 0)[0])), .002) for a in L], 0, sq=(.012, .008), mat='dark')
    for i in range(61):
        a = -PH*.985+2*PH*.985*i/60; t = tend(roof(a, 0)[0])
        if abs(roof(a, 0)[0]) > .30: rr(a, t-.09)
        th = pi*(i+.5)/61; x, z = R*math.cos(th), 1.37+2.63*math.sin(th); nx, nz = math.cos(th)/R, math.sin(th)/2.63; ang = math.atan2(nx, nz); y = roof(math.asin(x/RO), z)[1]
        for yy in (y-.11,)+((.92,) if i % 2 else ()): p.lathe([(.020, 0), (.016, .009), (0, .013)], x, yy, z, 'z', 6, r=RY(ang))
        if i in (3, 14, 46, 57) :
            for k in range(1, int((y-.95)/.15)): p.lathe([(.020, 0), (.016, .009), (0, .013)], x, .92+k*.15, z, 'z', 6, r=RY(ang))
    # hinge clamps either side of the lifting plate over the gun, and its joints
    for s in (-1, 1):
        a = math.asin(.50/RO); dirn = Vector((0, -K, 1)).normalized(); tl = math.atan(K)
        p.tube([roof(s*a, .45, .006), roof(s*a, 1.60, .006)], 0, sq=(.02, .012), mat='dark')
        for i in range(4):
            t = .60+i*.27; x, y, z = roof(s*a, t, .02)
            p.cyl(.030, .13, x, y+.03, z, 'z', 10, r=RX(tl)); p.box(.09, .05, .10, x, y+.01, z, .01, r=RZ(-s*a) @ RX(tl))
            b = math.asin(.72/RO); p.tube([(x, y+.03, z), tuple(Vector(roof(s*b, t+.02, .03))), tuple(Vector(roof(s*b, t-.05, .03)))], .014, 6)
    p.tube([roof(a, .45, .004) for a in [-.225+.45*i/8 for i in range(9)]], 0, sq=(.012, .008), mat='dark')
    p.box(.10, .012, .13, *roof(-math.asin(1.42/RO), 1.25, .004), .002, 'dark', RZ(math.asin(1.42/RO)) @ RX(math.atan(K)))       # sight port
    # ---- chassis under the shield, down on to the pedestal
    p.lathe([(0, .74), (.70, .74), (.74, .78), (.74, .90), (0, .90)], 0, 0, 2.24, 'y', 48)
    p.box(1.96, .06, 2.9, 0, .87, 1.42, .01)
    p.flat([(1.95, .05), (1.95, 1.40), (0, 1.6), (-1.95, 1.40), (-1.95, .05)], .03, .862)
    for s in (-1, 1):
        p.side([(-1.3, .56), (2.5, .56), (3.1, .90), (-1.3, .90)], .04, s*.86); p.rivets((s*.882, .60, -1.2), (s*.882, .60, 2.4), 28, .018, 'x' if s > 0 else '-x'); p.rivets((s*.882, .85, -1.2), (s*.882, .85, 2.8), 30, .018, 'x' if s > 0 else '-x')
        p.box(.14, .03, 3.9, s*.90, .56, .62, .006)
        for z in (.35, 1.0): p.tube([(s*.90, .62, z), (s*1.9, .84, z)], 0, sq=(.05, .10))
    p.box(1.7, .03, 4.3, 0, .575, .7, .006); p.front([(-.86, .56), (.86, .56), (.86, .9), (-.86, .9)], .04, -1.28)
    # ---- the two great side girders carrying the slide
    for s in (-1, 1):
        g = [(-4.12, .98), (-3.0, .80), (.9, .80), (.9, slope(.9)-.02), (-2.75, slope(-2.75)), (-4.12, 1.66)]
        p.side(g, .035, s*.93, [oval(-1.18, 1.72, .13, .13, 10)]); X = s*.95; ax = 'x' if s > 0 else '-x'
        p.tube([(s*.88, slope(.9), .9), (s*.88, slope(-2.75)+.02, -2.75)], 0, sq=(.24, .035)); p.tube([(s*.985, slope(.9)-.09, .9), (s*.985, slope(-2.75)-.07, -2.75)], 0, sq=(.10, .02))
        p.rivets((s*.975, slope(.6)-.14, .6), (s*.975, slope(-2.7)-.13, -2.7), 30, .019, ax) if False else None
        for i in range(30): z = .6-i*.113; p.rivet(X, slope(z)-.13, z, .020, ax); p.rivet(X, .86, z, .020, ax)
        for z in (-.55, .15): p.box(.05, .95, .10, s*.965, 1.34, z, .006); p.rivets((s*.99, .92, z), (s*.99, 1.78, z), 9, .018, ax)
    # well under the gun: the hoist's casing hung between the girders, and its foot
    p.side([(-1.36, .80), (-1.30, .22), (-1.55, .15), (-3.25, .15), (-3.42, .30), (-3.55, .80)], 1.24, 0, c=.02)
    for s in (-1, 1):
        for z in (-1.45, -2.0, -2.7, -3.25): p.rivets((s*.622, .26, z), (s*.622, .74, z), 6, .018, 'x' if s > 0 else '-x')
    p.box(.95, .15, .85, 0, .085, -2.35, .012, 'dark'); p.box(.62, .13, .60, -.38, .09, -2.0, .01)
    for z in (-2.18, -1.82): p.box(.012, .07, .03, -.695, .09, z, .002, 'black'); p.box(.012, .02, .09, -.695, .12, z, .002, 'black')
    # ---- starboard: big working plate with its star, slots and training crank
    x = -1.02
    p.side([(-2.95, 1.18), (-2.80, 1.70), (-.89, 1.73), (-.86, .10), (-2.74, .16)], .035, x, [oval(-2.43, 1.32, .05, .16, 6, pi/2), oval(-1.30, 1.32, .05, .16, 6, pi/2)])
    p.lathe([(.27, 0), (.27, .018), (.24, .024), (0, .024)], x-.017, 1.08, -1.85, 'x', 36, r=RY(pi))
    star = [((.225 if i % 4 == 0 else .13 if i % 2 else .055)*math.cos(i*pi/16), (.225 if i % 4 == 0 else .13 if i % 2 else .055)*math.sin(i*pi/16)) for i in range(32)]
    star = [q for i in range(8) for q in ((.225*math.cos(i*pi/4), .225*math.sin(i*pi/4)), (.135*math.cos(i*pi/4+.24), .135*math.sin(i*pi/4+.24)), (.062*math.cos(i*pi/4+pi/8), .062*math.sin(i*pi/4+pi/8)), (.135*math.cos(i*pi/4+pi/4-.24), .135*math.sin(i*pi/4+pi/4-.24)))]
    p.plate(star, .008, (), T(x-.045, 1.08, -1.85) @ RY(-pi/2), .001, 'black'); p.cyl(.040, .02, x-.05, 1.08, -1.85, 'x', 20)
    for z, y in ((-2.60, 1.45), (-2.62, .45), (-2.0, .45), (-1.1, 1.48), (-1.05, .45), (-1.6, 1.52), (-2.2, 1.52), (-2.30, .42), (-2.12, .30)): p.bolt(x-.018, y, z, .026, .02, '-x')
    p.cyl(.085, .05, x-.035, 1.11, -2.84, 'x', 24); p.cyl(.045, .09, x-.05, 1.11, -2.84, 'x', 16); p.cyl(.075, .04, x-.035, 1.11, -1.06, 'x', 20); p.cyl(.04, .07, x-.05, 1.11, -1.06, 'x', 16)
    p.cyl(.085, .20, x-.10, .78, -1.72, 'x', 24, .015); p.cyl(.05, .34, x-.17, .78, -1.72, 'x', 16)
    p.tube([(x-.32, .60, -1.98), (x-.32, .78, -1.72), (x-.32, .955, -1.32), (x-.34, .97, -.80)], .024, 10); p.tube([(x-.32, .66, -1.75), (x-.32, .68, -1.1), (x-.36, .70, -.62)], .018, 8); p.cyl(.026, .30, x-.44, .97, -.80, 'x', 12, mat='steel'); p.cyl(.022, .26, x-.44, .70, -.62, 'x', 12, mat='steel')
    # davit for the shell
    with p.at(T(-1.13, 0, -3.02)):
        p.tube([(0, .92, 0), (0, 3.30, 0)], 0, sq=(.10, .13)); p.cyl(.075, .55, 0, 1.55, 0, 'y', 20); p.cyl(.10, .06, 0, 1.92, 0, 'y', 20); p.cyl(.095, .05, 0, 1.28, 0, 'y', 20)
        p.side([(-.12, 3.28), (-.13, 3.40), (-.06, 3.48), (.10, 3.52), (1.86, 4.13), (1.95, 4.10), (1.93, 4.02), (.16, 3.36), (.09, 3.28), (.09, 2.60), (-.07, 2.60)], .075, 0, c=.008)
        for z in (.06, .95, 1.75): p.bolt(.04, 3.42+(z-.06)*.345, z, .022, .02, 'x'); p.bolt(-.04, 3.42+(z-.06)*.345, z, .022, .02, '-x')
        p.cyl(.07, .05, 0, 4.05, 1.90, 'x', 20, mat='steel'); p.tube([(0, 4.0, 1.96), (0, 3.90, 1.965), (.0, 3.85, 1.99)]+[(0, 3.80+.055*math.sin(a), 1.955+.055*math.cos(a)) for a in [.6-.5*i for i in range(9)]], .013, 7, 'steel')
        p.tube([(.05, .98, -.10), (.0, 1.0, -.30), (.02, 1.18, -.42)], .02, 8)
    # ---- elevating and slide gear either side of the breech (as photographed close to)
    C = p
    for s in (-1, 1):
        p = U
        ax = 'x' if s > 0 else '-x'; f = RY(0) if s > 0 else RY(pi)
        c = [(-1.92, slope(-1.92)+.03), (-1.92, 2.52), (-1.80, 2.60), (-.95, 2.55), (-.20, 2.46), (-.02, 2.50)]+[(TZ+.36*math.cos(a), TY+.36*math.sin(a)) for a in [pi*(1-i/12) for i in range(13)]]+[(.80, 2.38), (.80, slope(.8)+.03)]
        p.side(c, .06, s*.80, c=.01)
        for i in range(17): z = -1.85+i*.145; p.rivet(s*.83, slope(z)+.10, z, .020, ax); p.rivet(s*.83, (2.53 if z < -1 else 2.50-(z+.95)*.11), z, .020, ax)
        p.cyl(.24, .03, s*.84, TY, TZ, 'x', 32); p.bolts(12, .205, s*.855, TY, TZ, ax[-1], .016); p.cyl(.13, .05, s*.855, TY, TZ, 'x', 24)
        # round-backed gear case with its bolt, flange behind
        k = T(s*.83, 2.27, -.92) @ f @ RZ(0)
        def cas(r, dz): return [(r*math.cos(a)+(0 if math.cos(a) > 0 else -.0)-(.0), r*math.sin(a)) for a in [2*pi*i/36 for i in range(36)]]
        o = [(.235*math.sin(a)+(.20 if math.sin(a) > 0 else 0)*1, .235*math.cos(a)-(.05 if math.sin(a) > 0 else 0)) for a in [2*pi*i/36 for i in range(36)]]
        L = []
        for sc, h in ((1.13, 0), (1.13, .02), (1.0, .022), (1.0, .11), (.96, .145), (.88, .17), (.70, .18)): L.append([(s*(.83+h), 2.27+y*sc, -.92+z*sc) for z, y in o])
        p.loft(L); p.bolt(s*1.01, 2.27, -.92, .038, .03, ax); p.cyl(.052, .012, s*1.012, 2.27, -.92, 'x', 20)
        for i in range(14): a = 2*pi*i/14; p.bolt(s*.848, 2.27+.25*math.cos(a)-(.05 if math.sin(a) > 0 else 0), -.92+.25*math.sin(a)+(.2 if math.sin(a) > 0 else 0), .015, .012, ax)
        # ship's wheel
        with p.at(T(s*1.13, 2.17, -.66)):
            p.ring(.19, .014, 0, 0, 0, 'x', 32, 8); p.cyl(.045, .12, 0, 0, 0, 'x', 16); p.cyl(.024, .36, -s*.14, 0, 0, 'x', 12, mat='steel')
            for i in range(8): a = i*pi/4+.2; p.lathe([(.010, .03), (.012, .17), (.011, .21), (.019, .25), (.020, .30), (.012, .335), (0, .34)], 0, 0, 0, 'z', 8, r=RX(a))
        # clamp: screw boss, link, lever with its pin
        p.cyl(.135, .05, s*.85, 2.24, -1.52, 'x', 28); p.bolts(8, .11, s*.875, 2.24, -1.52, 'x' if s > 0 else '-x', .013); p.cyl(.055, .16, s*.93, 2.24, -1.52, 'x', 18); p.bolt(s*1.0, 2.24, -1.52, .036, .035, ax)
        p.cyl(.095, .06, s*.86, 2.48, -1.70, 'x', 24); p.bolts(6, .078, s*.89, 2.48, -1.70, 'x' if s > 0 else '-x', .013); p.cyl(.050, .12, s*.92, 2.48, -1.70, 'x', 16)
        p.tube([(s*.935, 2.48, -1.70), (s*.935, 2.36, -1.60), (s*.935, 2.24, -1.52)], 0, sq=(.075, .03)); p.tube([(s*.96, 2.24, -1.52), (s*.985, 2.20, -1.40), (s*.99, 2.22, -1.30)], .016, 8); p.cyl(.024, .16, s*1.01, 2.38, -1.50, 'y', 10)
        p = C
        # breech-side guard rail of the slide, and the girders' tail to the buffer
        p.tube([(s*.72, slope(-2.6)+.06, -2.2), (s*.72, slope(-4)+.02, -4.0)], 0, sq=(.12, .09)); p.tube([(s*.45, slope(-2.6)+.02, -1.9), (s*.45, slope(-4)-.02, -4.0)], .055, 14, 'steel')
    p.front([(-.86, 1.70), (.86, 1.70), (.86, 2.28), (-.86, 2.28)], .05, -4.05)
    p.rivets((-.8, 2.2, -4.02), (.8, 2.2, -4.02), 14, .02, 'z')
    for x in (-.45, .45): p.cyl(.10, .10, x, 2.20, -3.97, 'z', 20, .02); p.cyl(.115, 1.35, x, 2.06, -3.2, 'z', 20, .03) if False else None
    # ---- rear box: riveted, two lightening holes, maker's tables on its side
    for s in (-1, 1):
        ax = 'x' if s > 0 else '-x'
        p.side([(-4.97, .98), (-3.35, .98), (-3.35, 1.66), (-4.97, 1.66)], .04, s*.93)
        p.tube([(s*.975, 1.03, -4.97), (s*.975, 1.03, -3.35)], 0, sq=(.10, .02)); p.rivets((s*.952, 1.05, -4.88), (s*.952, 1.05, -3.45), 13, .024, ax); p.rivets((s*.952, 1.60, -4.88), (s*.952, 1.60, -3.45), 13, .020, ax)
        p.box(.02, .66, .10, s*.955, 1.32, -4.91, .004)
        p.box(.18, .03, 1.66, s*.98, 1.675, -4.16, .005); p.box(.20, .03, 1.66, s*.99, .975, -4.16, .005)
        for i in range(12): p.bolt(s*1.03, .99, -4.85+i*.125, .022, .02, 'y')
    p.box(.012, .11, .19, -.957, 1.50, -4.52, .003, 'brass')
    for i in range(4):                                                                       # range tables, painted on
        p.box(.006, .005, .15, -.9525, 1.565, -4.16+i*.20, .001, 'white')
        for j in range(8): p.box(.006, .010, .13-.02*(j % 3), -.9525, 1.545-j*.026, -4.16+i*.20, .001, 'white')
    p.front([(-.95, .98), (.95, .98), (.95, 1.66), (-.95, 1.66)], .04, -4.97, [circ(.125, 24, x, 1.23) for x in (-.43, .43)])
    for y in (1.05, 1.60): p.rivets((-.88, y, -4.992), (.88, y, -4.992), 18, .020, '-z')
    for x in (-.90, .90): p.rivets((x, 1.12, -4.992), (x, 1.53, -4.992), 6, .020, '-z')
    p.box(1.86, .03, 1.6, 0, 1.66, -4.17, .005); p.box(1.86, .03, 1.6, 0, .985, -4.17, .005)
    # ---- wheels on the path, in their forked brackets
    for s in (-1, 1):
        xw = s*.62; zw = -4.14; ang = math.atan2(xw, -(zw-2.0))*1.0
        with p.at(T(xw, .485, zw) @ RY(-ang)):
            p.lathe([(0, -.075), (.085, -.075), (.10, -.06), (.10, -.035), (.36, -.030), (.375, -.075), (.445, -.075), (.45, -.07), (.45, .07), (.445, .075), (.375, .075), (.36, .030), (.10, .035), (.10, .06), (.085, .075), (0, .075)], 0, 0, 0, 'x', 48)
            p.cyl(.05, .34, 0, 0, 0, 'x', 20, mat='steel')
            for q in (-1, 1):
                p.side([(-.34, .49), (.34, .49), (.30, .42), (.10, .10), (.085, -.03), (.05, -.08), (-.05, -.08), (-.085, -.03), (-.10, .10), (-.30, .42)], .035, q*.125, [[(-.17, .40), (.17, .40), (0, .17)]]); p.cyl(.075, .05, q*.155, 0, 0, 'x', 20); p.cyl(.045, .03, q*.19, 0, 0, 'x', 16)
                p.box(.14, .035, .72, q*.17, .475, 0, .008)
                for z in (-.28, -.10, .10, .28): p.bolt(q*.19, .455, z, .024, .02, '-y')
    # ---- training gear: V housing down to the rack, bevel shaft, and the great wheel with its curled spokes
    for z in (-5.05, -4.72): p.front([(-.46, .98), (.30, .98), (.16, .60), (.06, .10), (-.14, .10), (-.30, .60)], .04, z, [[(-.28, .88), (.13, .88), (.02, .50), (-.12, .50)]])
    p.box(.24, .05, .40, -.05, .125, -4.885, .008); p.cyl(.05, .95, -.05, .55, -4.88, 'y', 16, mat='steel'); p.gear(.17, .10, 20, -.05, .20, -4.80, 'y')
    p.cyl(.045, .80, -.12, .84, -5.20, 'z', 16, mat='steel'); p.cyl(.11, .12, -.12, .84, -5.02, 'z', 24); p.cyl(.16, .09, -.05, .84, -4.88, 'z', 24)
    with p.at(T(-.13, .84, -5.56)):
        p.ring(.48, .021, 0, 0, 0, 'z', 48, 8); p.cyl(.085, .12, 0, 0, 0, 'z', 24, .015); p.cyl(.05, .17, 0, 0, 0, 'z', 16)
        for i in range(8):
            a = i*pi/4; p.tube([(r*math.cos(a+w), r*math.sin(a+w), 0) for r, w in ((.06, 0), (.20, .20), (.33, .16), (.48, 0), (.60, -.05), (.66, -.10))], .014, 7)
    # rod run along the starboard side to the working plate
    p.cyl(.03, .9, -1.05, .72, -3.45, 'z', 12, mat='steel'); p.cyl(.02, 1.3, -.95, .88, -3.5, 'x', 10) if False else None
    for y, z in ((1.42, -3.30), (.80, -3.30)): p.cyl(.115, .03, -1.08, y, z, 'y', 24); p.cyl(.05, .10, -1.08, y, z, 'y', 16)
    p.cyl(.022, .72, -1.08, 1.11, -3.30, 'y', 10, mat='steel')
    # ---- loading platform aft: planks on brackets, chequered apron to starboard, stepped guard plate, rails
    p.box(1.90, .05, .05, 0, 1.965, -4.10, .006)
    for i in range(9): z = -4.20-i*.205; w0, w1 = -.96 if z > -5.45 else -.70, .98; p.box(w1-w0, .038, .195, (w0+w1)/2, 2.0, z, .006, 'wood')
    for x in (-.80, 0, .80): p.box(.06, .10, 1.85, x, 1.93, -5.05, .006); p.tube([(x, 1.90, -5.85), (x, 1.50, -4.99)], 0, sq=(.05, .05))
    p.box(1.72, .10, .02, .12, 1.98, -5.96, .004)
    p.plate([(-.60, 0), (.60, 0), (.60, .42), (-.60, .42)], .02, (), T(-1.10, 1.72, -4.99) @ RY(-pi/2) @ RX(-.42), .003)
    with p.at(T(-1.10, 1.72, -4.99) @ RY(-pi/2) @ RX(-.42)):
        for i in range(34):
            for j in range(9):
                if (i+j) % 2 == 0: p.cube(.030, .010, .004, -.565+i*.0342, .035+j*.044, .0115, None, RZ(.6 if j % 2 else -.6))
    p.box(.06, .34, .02, -.93, 1.85, -4.40, .004); p.plate([(-.03, -.03), (.18, -.03), (-.03, .36)], .02, (), T(-1.08, 1.75, -4.385), .003); p.plate([(-.03, -.03), (.18, -.03), (-.03, .36)], .02, (), T(-1.08, 1.75, -5.59), .003)
    p.box(.30, .03, 1.1, -1.15, 1.70, -4.99, .005); p.rivets((-1.28, 1.72, -5.5), (-1.28, 1.72, -4.5), 9, .018, 'y')
    p.box(.36, .05, .95, -1.12, 1.78, -3.60, .008); p.box(.30, .03, .95, -1.12, 1.81, -3.60, .004, 'steel'); p.tube([(-1.12, 1.76, -3.6), (-.96, 1.42, -3.75)], .018, 8)
    st = [(1.02, 2.02), (1.02, 3.61), (.54, 3.61), (.54, 2.92), (.34, 2.92), (.34, 2.72), (-.78, 2.67), (-.78, 2.02)]
    p.front(st, .022, -4.36, c=.004); p.side([(0, 2.02), (.16, 2.02), (.16, 2.66), (0, 2.66)], .02, -.78) if False else None
    with p.at(T(0, 0, -4.36)):
        for x, y0, y1 in ((1.0, 2.05, 3.59), (-.76, 2.05, 2.64), (.56, 2.95, 3.59)): p.box(.05, y1-y0, .05, x, (y0+y1)/2, .03, .005); p.rivets((x, y0+.05, -.012), (x, y1-.05, -.012), int((y1-y0)/.10), .014, '-z')
        p.box(1.8, .06, .06, .12, 2.05, .035, .006); p.rivets((-.7, 2.06, -.012), (.95, 2.06, -.012), 16, .014, '-z'); p.rivets((-.70, 2.63, -.012), (.28, 2.68, -.012), 10, .012, '-z')
    def rail(P, posts, y0, r=.020, mids=()):
        p.tube(P, r, 8)
        for x, z in posts: p.cyl(r, P[0][1]-y0, x, (P[0][1]+y0)/2, z, 'y', 8, .003); p.lathe([(r*1.9, 0), (r*1.9, .015), (r*1.1, .03)], x, y0, z, 'y', 10); p.lathe([(0, -.035), (.022, -.028), (.031, 0), (.022, .028), (0, .035)], x, P[0][1], z, 'y', 10)
        for h in mids: p.tube([(a, h, b) for a, _, b in P], r*.8, 8)
    rail([(-.96, 2.72, -3.55), (-.96, 2.72, -5.42), (-.90, 2.72, -5.52), (-.62, 2.72, -5.90), (.92, 2.72, -5.92), (.98, 2.72, -5.86), (.98, 2.72, -4.5)], [(-.96, -3.55), (-.96, -4.42), (-.94, -5.45), (-.62, -5.90), (.92, -5.92), (.98, -4.5)], 2.0, mids=(2.38,))
    p.cyl(.020, 1.35, -.44, 2.68, -5.905, 'y', 8); p.box(.12, .05, .06, -.44, 3.37, -5.905, .01)                  # rammer rests
    p.tube([(-.05, 2.0, -5.6), (.10, 2.55, -5.85), (.32, 3.02, -6.03)], .013, 7); p.tube([(.32-.09*math.cos(a)*1, 3.10-.09*math.sin(a), -6.03) for a in [pi*(-.05+1.1*i/10) for i in range(11)]], .012, 7); p.tube([(-.44, 2.72, -5.9), (.10, 2.80, -5.95), (.32, 3.0, -6.03)], .010, 6)
    # starboard: little stand by the elevating wheel with its steps, rails on the girder
    p.box(.60, .035, 1.0, -1.40, 1.385, -.70, .006, 'wood'); p.box(.62, .07, .03, -1.40, 1.36, -1.20, .004); p.box(.62, .07, .03, -1.40, 1.36, -.19, .004); p.box(.03, .07, 1.0, -1.70, 1.36, -.70, .004)
    p.tube([(-1.68, 1.34, -.9), (-.98, .82, -.9)], .02, 8); p.tube([(-1.68, 1.34, -.3), (-.98, .82, -.3)], .02, 8)
    rail([(-1.69, 2.35, -1.18), (-1.69, 2.35, -.22)], [(-1.69, -1.18), (-1.69, -.22)], 1.40, .018)
    for x in (-1.68, -1.30): p.tube([(x, 1.35, -.18), (x, .06, .42)], 0, sq=(.022, .09))
    for i in range(4): t = (i+1)/5; p.box(.38, .025, .17, -1.49, 1.35-1.29*t, -.18+.60*t, .004)
    rail([(-1.0, 2.77, -2.55), (-1.0, 2.77, -1.05)], [(-1.0, -2.55), (-1.0, -1.90), (-1.0, -1.05)], 1.86, .018, (2.35,))
    # port: long catwalk, the lower stand under the shield, the ladder down
    p.box(.42, .035, 4.1, 1.18, 1.60, -3.12, .006, 'wood'); p.box(.03, .08, 4.1, 1.39, 1.585, -3.12, .004)
    for z in (-1.2, -2.0, -2.9, -3.8, -4.9): p.tube([(1.37, 1.57, z), (.96, 1.20, z)], 0, sq=(.045, .045))
    rail([(1.38, 1.62, -1.07), (1.38, 2.50, -1.07), (1.38, 2.60, -1.16), (1.38, 2.60, -5.15)], [(1.38, -z) for z in (1.66, 2.4, 2.8, 4.12, 5.15)], 1.62) if False else None
    p.tube([(1.38, 1.24, -1.07), (1.38, 2.50, -1.07), (1.38, 2.60, -1.17), (1.38, 2.60, -5.15), (1.05, 2.60, -5.15)], .020, 8); p.tube([(1.38, 2.10, -1.07), (1.38, 2.10, -2.15)], .016, 8); p.tube([(1.38, 2.10, -3.3), (1.38, 2.10, -5.15)], .016, 8)
    for z in (-1.66, -2.4, -2.8, -4.12, -5.15): p.cyl(.020, 1.0, 1.38, 2.10, z, 'y', 8, .003)
    p.box(.62, .035, 2.4, 1.42, 1.235, -.0-.15, .006, 'wood') if False else p.box(.60, .035, 1.05, 1.36, 1.235, -.62, .006, 'wood')
    p.box(.03, .08, 1.05, 1.66, 1.22, -.62, .004); p.tube([(1.62, 1.20, -.6), (.96, .85, -.6)], 0, sq=(.045, .045))
    p.tube([(1.66, 1.26, -1.10), (1.66, 2.20, -1.10), (1.66, 2.26, -1.04), (1.66, 2.26, -.14)], .018, 8); p.cyl(.018, 1.0, 1.66, 1.76, -.62, 'y', 8); p.tube([(1.66, 1.70, -1.10), (1.66, 1.70, -.14)], .014, 8)
    for x in (1.42, 1.80): p.tube([(x, 1.60, -2.05), (x, .06, -3.52)], 0, sq=(.022, .10))
    for i in range(6): t = (i+.8)/6.3; p.box(.38, .025, .19, 1.61, 1.60-1.54*t, -2.05-1.47*t, .004)
    p.tube([(1.82, 1.62, -2.02), (1.82, 2.45, -2.45), (1.82, .95, -3.75), (1.82, .30, -3.75)], .017, 8); p.cyl(.02, 1.55, 1.38, .80, -3.94, 'y', 8)
    # port side roller cases low on the girder, and the lever by the shield
    p.cyl(.19, .16, .98, .62, -1.39, 'x', 32, .02); p.cyl(.07, .05, 1.08, .62, -1.39, 'x', 16); p.cyl(.17, .10, 1.0, 1.05, -.45, 'x', 28, .015); p.tube([(1.06, 1.05, -.45), (1.12, .80, -.62), (1.14, .62, -.80)], .018, 8)
def gun(p):
    """Local: trunnions at 0, muzzle +z."""
    b, m = -2.69-TZ, 8.51-TZ; p.mat = 'gun'
    # hoops: jacket, two shrunk rings, the long chase with its three bands
    p.lathe([(.139, m-.004), (.150, m), (.205, m), (.215, m-.01), (.222, m-.06), (.226, m-.40), (.292, 5.2), (.318, 3.72), (.331, 3.70), (.331, 3.60), (.345, 3.58), (.362, 2.52), (.376, 2.50), (.376, 2.40), (.392, 2.38), (.402, 1.80), (.418, 1.78), (.418, 1.70), (.430, 1.68), (.445, .90), (.50, .86), (.52, .84), (.535, .2), (.565, .14), (.58, -.9), (.59, -1.95), (.585, -2.12), (.56, -2.25), (.51, -2.33), (.465, -2.36)], 0, 0, 0, 'z', 56)
    p.lathe([(.1405, m-.003), (.1405, 3.2), (0, 3.2)], 0, 0, 0, 'z', 44, 'bore')
    for i in range(16): p.cube(.007, .006, 2.2, .1395*math.cos(i*pi/8), .1395*math.sin(i*pi/8), m-1.12, 'bore', RZ(i*pi/8+pi/2))
    # breech end with the slot for the sliding block, the block a third drawn
    def body(q): q.lathe([(0, -2.30), (.468, -2.30), (.468, b+.07), (.455, b+.03), (.42, b+.005), (.20, b), (0, b)], 0, 0, 0, 'z', 56)
    zc = -2.66
    def cut(q):
        q.box(1.30, .44, .40, 0, 0, zc, .03); q.lathe([(0, b-.1), (.215, b-.1), (.205, b+.02), (.175, b+.10), (.165, -2.2), (0, -2.2)], 0, 0, 0, 'z', 36)
    p.diff(body, cut)
    p.lathe([(.160, -2.33), (.160, -1.6), (0, -1.6)], 0, 0, 0, 'z', 36, 'bore', r=None)
    p.box(.62, .425, .385, .30, 0, zc, .02, 'steel'); p.cyl(.150, .03, -.015, 0, zc, 'x', 32, mat='steel') if False else None
    o = [(-.17, .21), (.03, .21), (.10, .17), (.17, .09), (.19, 0), (.17, -.09), (.10, -.17), (.03, -.21), (-.17, -.21)]
    p.side([(zc-z, y) for z, y in o], .05, .635, c=.006, mat='steel')
    for z, y in ((-.11, .14), (-.11, -.14), (.04, .15), (.04, -.15), (-.02, 0)): p.bolt(.66, y, zc-z, .036, .022, 'x', 'steel')
    p.cyl(.045, .04, .68, 0, zc-.115, 'x', 20, mat='steel'); p.bolt(.70, 0, zc-.115, .030, .05, 'x', 'steel', 4); p.tube([(.67, -.13, zc-.15), (.69, -.17, zc-.19), (.72, -.19, zc-.21)], .012, 7, 'steel')
    for i in range(6): p.ring(.017, .005, .665, -.235-i*.026, zc+.11, 'x' if i % 2 else 'z', 10, 5, 'steel')
    p.lathe([(.50, b+.36), (.50, b+.30), (.475, b+.29)], 0, 0, 0, 'z', 56) if False else None
    # trunnion hoop between the cheeks
    p.cyl(.16, 1.56, 0, 0, 0, 'x', 32, .015, 'steel'); p.lathe([(.55, -.26), (.60, -.22), (.62, -.12), (.62, .12), (.60, .22), (.55, .26)], 0, 0, 0, 'z', 56)
    for s in (-1, 1): p.lathe([(0, .50), (.30, .50), (.27, .56), (.24, .62), (.22, .70), (0, .70)], 0, 0, 0, 'x', 28, r=RY(0 if s > 0 else pi))
    # toothed arcs, and the wooden-faced guard to port
    e = .07; rz = math.hypot(1.25, .9)
    for s in (-1, 1):
        A = [pi-.40+.72*i/16-1.0*0 for i in range(17)]; Rr = 1.36
        P = [(Rr*math.cos(a), Rr*math.sin(a)) for a in [pi-.62+.80*i/18 for i in range(19)]]; I = [((Rr-.11)*math.cos(a), (Rr-.11)*math.sin(a)) for a in [pi+.18-.80*i/18 for i in range(19)]]
        p.side(P+I, .055, s*.66, c=.004, mat='paint')
        for i in range(36): a = pi-.61+.78*i/35; p.cube(.055, .024, .030, s*.66, (Rr+.012)*math.sin(a), (Rr+.012)*math.cos(a), 'steel', RX(-a+pi/2))
        p.side([(-1.10, -.18), (-.55, -.16), (-.55, .16), (-1.10, .50), (-1.24, .46), (-1.27, -.1)], .03, s*.625, mat='paint')
    P = [(-1.62+.22*(i/10)**2, .12+.80*i/10) for i in range(11)]; p.side(P+[(z+.07, y) for z, y in P[::-1]], .20, .52, mat='wood', c=.006); p.side([(z+.07, y) for z, y in P]+[(z+.10, y) for z, y in P[::-1]], .22, .52, c=.004, mat='paint')
    # sight bar on top
    p.box(.05, .05, .5, -.30, .55, -.75, .008, 'paint'); p.cyl(.022, .26, -.30, .70, -.95, 'y', 10, mat='brass'); p.box(.10, .02, .03, -.30, .83, -.95, .004, 'brass')
INFO = dict(elev={'osc_gun': 4}, muzzle=8.51-TZ, stage=dict(kind='concrete', ground=0xa39a8c))
VIEWS = [((-7.6, 1.75, -10.6), (-.6, 1.8, -2.6), 30), ((9.4, 2.6, -11.0), (0, 1.8, -1.6), 32), ((8.5, 3.3, 10.5), (0, 1.8, 1.6), 32), ((17, 2.4, -.5), (0, 1.9, -.5), 34), ((-3.6, 2.9, -5.2), (-.6, 2.15, -2.7), 30), ((-1.6, 3.4, 9.6), (0, 2.1, 1), 36), ((3.4, 3.7, -6.0), (.2, 2.0, -3.6), 28)]
def paints(f):
    M = f.material
    return dict(paint=M('paint', 0x667482, .48, 0, .45, .5, .25), gun=M('gun', 0x6c7a88, .42, 0, .4, .45, .2), steel=M('steel', 0x6d7072, .34, .85, .2, .5, .25), dark=M('dark', 0x2a3034, .6, 0, .2, .4, .1), black=M('black', 0x121416, .6, 0, 0, .3, 0),
        bore=M('bore', 0x1c1b1a, .4, .5, 0, .4, .1, streak=0), wood=M('wood', 0x6e5c49, .85, 0, 0, .8, 0), brass=M('brass', 0x9a7b3c, .35, .9, 0, .5, 0), white=M('white', 0xc9ccc8, .6, 0, 0, .4, 0, streak=0))
