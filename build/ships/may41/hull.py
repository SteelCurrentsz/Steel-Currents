from utils import *; from specs import *
key = lambda p: (round(abs(p[0]), 3), round(p[1], 3), round(p[2], 3))
def shell():
    ys = [125.25, 124.4, 123.2, 121.6, 119.6, 117.2, 114.6, 111.5, 108, 104, 99.5, 95, 90, 85, 80, 75, 70, 64, 58, 52, 45, 37, 28, 17, 6, -5, -17, -28, -38, -46, -51.5, -57, -63, -69, -74.5, -79.5, -84, -88.5, -93, -97.5, -101.5, -105.5, -109, -112, -114.6, -116.8, -118.6, -120.1, -121.4, -122.5, -123.4, -124.1, -124.65, -125.02, -125.2]
    hs = [0, .05, .35, 1.0, 2, 3.5, 5, 7.2, 9.0, 9.3, 10.35, 12.28, 12.34, 13.8, 99]
    G = []
    for y in ys:
        k, t = KEEL(y), SHEER(y); row = []
        for h in hs:
            hh = min(h, t) if h < 90 else t
            if y < -68: hh = k+(hh-0)*(9.3-k)/9.3 if hh <= 9.3 and k < 9.0 else hh
            j = hs.index(h)
            if k >= 9.0: hh = k+(max(10.35, k)-k)*j/10 if j <= 10 else max(hh, k)
            yy = y
            if y > 100: yy = 100+(y-100)/25.25*(STEM(hh)-100)
            w = 0 if (h == 0) else half(yy, hh)
            if h == .05 and y > -100: w = max(w, .02)
            if hh <= 12.31 and h in (3.5, 5, 7.2, 9.0, 9.3, 10.35, 12.28) and k < 9: w += .055*max(0, min(1, (68-y)/4, (y+66)/4))         # main belt stands proud of the side
            row.append((w, yy, hh-DRAFT))
        G.append(row); s = 0
        for a, b in list(zip(row, row[1:]))[::-1]:                   # girth down from the deck edge, for the texture layout
            B.girth[key(b)] = s if b == row[-1] else B.girth.get(key(b), s); s += math.dist(a, b); B.girth[key(a)] = s
    n = len(hs)
    with node("Hull", "hull"):
        def one(sg):
            vs = [v for r in G for v in r]
            pick = {"red": [], "boot": [], "hull": []}
            for i in range(len(ys)-1):
                for j in range(n-1):
                    q = (i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j); q = [v for k, v in enumerate(q) if all(math.dist(vs[v], vs[w]) > 1e-4 for w in q[:k])]
                    if len(q) < 3: continue
                    z = sum(vs[v][2] for v in q)/len(q); pick["red" if z < 0 else "boot" if z < 1.05 else "hull"].append(tuple(q))
            s0 = len(B.F)
            for m, fs in pick.items(): B.add(vs, fs, m)
            B.shell.append((s0, len(B.F)))
        both(one)
        r = G[-1]; B.add(r+[(-x, y, z) for x, y, z in r[::-1]], [(i, i+1, 2*n-2-i, 2*n-1-i) for i in range(n-1)], "hull")
        # weather deck: cambered, margin plate round a planked middle
        def deck(sg):
            C = [1, None, .72, .4, 0]; rows = []
            for i, y in enumerate(ys):
                e = G[i][-1][0]; yy = G[i][-1][1]; q = [e, max(0, e-min(.55, e*.35))]+[c*max(0, e-.55) for c in (.72, .4, 0)]
                rows.append([(x, yy, deck_z(yy, x)) for x in q])
            for i in range(len(ys)-1):
                a, b = rows[i], rows[i+1]
                for j in range(4):
                    m = "steel" if j == 0 or ys[i] > 107.5 else "teak"; s0 = len(B.F); B.add([a[j], a[j+1], b[j+1], b[j]], [(0, 1, 2, 3)], m); B.shell.append((s0, len(B.F)))
            # gunwale bar
            line = [(G[i][-1][0], G[i][-1][1], G[i][-1][2]) for i in range(len(ys))]
            for i in range(len(ys)-1):
                a, b = line[i], line[i+1]; f = lambda p, o, h: (max(0, p[0]+o), p[1], p[2]+h)
                B.add([f(a, .05, -.2), f(a, .05, .1), f(a, -.12, .1), f(a, -.12, -.02), f(b, .05, -.2), f(b, .05, .1), f(b, -.12, .1), f(b, -.12, -.02)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)], "hull")
        both(deck)
    return G
def side(y, z): return half(y, z+DRAFT)
def sfr(y, z, o=0):
    """a frame on the starboard shell plating, true to its flare"""
    e = .3; w = side(y, z); t = norm((side(y+e, z)-w, e, 0)); v = norm((side(y, z+e)-w, 0, e)); nn = norm(cross(t, v))
    return ((w+o, y, z), t, nn)
def appendages():
    with node("Hull", "hull"):
        def one(sg):
            # bilge keel
            ys = [34-i*5.5 for i in range(13)]; r = []
            for i, y in enumerate(ys):
                h = .95; w = half(y, h); d = 1.0*min(1, i/1.0, (12-i)/1.0); a = (w-.1, y, h-DRAFT); r.append([a, (w+d*.72, y, h-DRAFT-d*.62), (w-.02, y, h+.2-DRAFT)])
            for a, b in zip(r, r[1:]): B.add(a+b, [(0, 1, 4, 3), (1, 2, 5, 4)], "red")
            # wing shaft, bossing and A-bracket
            s0, s1 = (6.1, -78, -4.9), (5.65, -103.2, -6.35)
            tube([s0, s1], [.42, .36], "red", 10); spindle((s0[0]*.96, -74, -4.65), (0, -1, -.05), [(0, .1), (4, .62), (6.5, .5), (6.6, .4)], "red", 10)
            for q in ((2.6, -101.5, -3.2), (6.2, -101.4, -2.9)): beam((5.68, -101.9, -6.28), q, .2, 1.0, "red", (0, 1, 0))
            spindle((5.66, -100.9, -6.22), (0, -1, -.05), [(0, .4), (.3, .56), (1.8, .56), (2.1, .42)], "red", 10, "red", "red")
            # sea chests, scuppers and the two rows of scuttles
            for y in [118-3.4*i for i in range(14)]+[-68-3.5*i for i in range(14)]:
                if side(y, 4.3) > .6 and STERNP(13.5) < y-2: port(sfr(y, 4.3), .19, 8, False)
            for y in range(-106, 108, 14):
                fr = sfr(y+.7, SHEER(y)-DRAFT-.55); wbox(fr, -.28, -.09, 0, .28, .09, .06, "hull"); B.streaks.append((W(fr, 0, -.1, 0), .22, 5.5, 1.0))
            # side ladder rungs, mooring rail strake
        both(one)
        # centre skeg shaft
        spindle((0, -90, -6.4), (0, -1, -.012), [(0, .2), (6, .75), (13.3, .62), (13.4, .45)], "red", 10, None, "red"); 
        for s in (-1, 1): beam((0, -102.2, -6.5), (s*2.1, -101.6, -2.6), .2, 1.0, "red", (0, 1, 0))
    for nm, x, y, z in (("Propeller_Port", -5.64, -103.6, -6.38), ("Propeller_Center", 0, -104.0, -6.58), ("Propeller_Starboard", 5.64, -103.6, -6.38)):
        inst(nm, "Propeller", x, y, z)
        if x: continue
        with node("proto:Propeller", "prop"):
            spindle((0, .2, 0), (0, -1, 0), [(0, .42), (.7, .4), (1.15, .2), (1.3, .02)], "brass", 12, "brass")
            for k in range(3):
                a0 = 2*pi*k/3; S = []
                for i in range(7):
                    r = .35+2.0*i/6; c = [.42, .62, .8, .9, .84, .58, .1][i]; p = math.atan2(4.1, 2*pi*r)*.9; row = []
                    for t in (-1, -.35, .35, 1):
                        a = a0+t*c*cos(p)/r+.1*i; row.append((r*cos(a), -.35+t*c*sin(p)*-1, r*sin(a)))
                    S.append(row)
                vs = [v for r in S for v in r]; m = len(vs); vs2 = vs+[(x_, y_-.05, z_) for x_, y_, z_ in vs]
                f = [(i*4+j, i*4+j+1, i*4+j+5, i*4+j+4) for i in range(6) for j in range(3)]
                B.add(vs2, f+[tuple(m+q for q in g[::-1]) for g in f], "brass")
    for nm, x in (("Rudder_Port", -2.75), ("Rudder_Starboard", 2.75)):
        inst(nm, "Rudder", x, -108.6, -3.0)
        if x > 0: continue
        with node("proto:Rudder", "prop"), at(0, 0, 3.0):
            sec = lambda y0, y1, t, z: [(px*t, y0+(y1-y0)*q, z) for q, px in ((0, 0), (.12, .7), (.35, 1), (.7, .6), (1, .05), (.7, -.6), (.35, -1), (.12, -.7))]
            rings([sec(-3.6, 2.3, .3, -8.3), sec(-3.9, 2.5, .36, -8.0), sec(-3.7, 2.2, .42, -4.0), sec(-3.1, 1.7, .44, -2.45)][::-1][::-1], "red", "red", "red")
            tube([(0, 0, -2.5), (0, 0, -1.2)], .36, "red", 8)
def anchor():
    """stockless anchor hove tight up to its deck-edge fairlead"""
    beam((0, 0, 0), (0, 0, -2.3), .3, .34, "gunmetal", (0, 1, 0), True)
    hexa([(-.95, -.2, -2.75), (.95, -.2, -2.75), (.95, .3, -2.75), (-.95, .3, -2.75), (-.75, -.18, -2.2), (.75, -.18, -2.2), (.75, .26, -2.2), (-.75, .26, -2.2)], "gunmetal")
    for s in (-1, 1): hexa([(s*.55 if s > 0 else -.95, -.06, -2.6), (.95 if s > 0 else -.55, -.06, -2.6), (.95 if s > 0 else -.55, .2, -2.6), (s*.55 if s > 0 else -.95, .2, -2.6), (s*.78-.05, .06, -1.05), (s*.78+.05, .06, -1.05), (s*.78+.05, .18, -1.05), (s*.78-.05, .18, -1.05)], "gunmetal")
    spindle((0, -.25, -.05), (0, 1, 0), [(0, .24), (.5, .24)], "gunmetal", 8, "gunmetal", "gunmetal")
def forecastle():
    Z = deck_z
    with node("Hull", "hull"):
        def one(sg):
            y = 111.6; e = half(y, SHEER(y))                                  # deck-edge anchor fairlead and its anchor
            fr = sfr(y, SHEER(y)-DRAFT-1.4)
            with at(e+.32, y, Z(y)+.2, -.13): anchor()
            B.streaks.append((fr[0], .9, 6.5, 1.3))
            with at(e, y, Z(y), -.13):
                hexa([(-1.1, -1.0, 0), (.5, -1.0, -.1), (.5, 1.0, -.1), (-1.1, 1.0, 0), (-.8, -.8, .55), (.42, -.8, .5), (.42, .8, .5), (-.8, .8, .55)], "gunmetal")
                spindle((.1, -.6, .62), (0, 1, 0), [(0, .3), (.3, .2), (.9, .2), (1.2, .3)], "gunmetal", 8, "gunmetal", "gunmetal")
            # cable: alternate links as crossed flats along the run from fairlead to capstan
            cap = (1.95, 90.2); a, b = (e-.9, y-.4), (cap[0]+.75, cap[1]+.4); L = hypot(a[0]-b[0], a[1]-b[1]); n = 30; t = ((b[0]-a[0])/L, (b[1]-a[1])/L)
            for i in range(n):
                s = i/(n-1); x, yy = a[0]+(b[0]-a[0])*s, a[1]+(b[1]-a[1])*s; z = Z(yy, x)+.13+.42*(max(0, 1-s*9)**2)+.5*max(0, (s-.93)/.07)**2
                d = L/n*.62; p = (x-t[0]*d, yy-t[1]*d, z); q = (x+t[0]*d, yy+t[1]*d, z); beam(p, q, *(((.3, .09), (.09, .24))[i % 2]), "gunmetal")
            B.points.setdefault("chain", []).append((a, b))
            with at(cap[0], cap[1], Z(cap[1], cap[0])):                       # capstan
                lathe(0, 0, 0, [(1.05, 0), (1.05, .12), (.72, .2), (.5, .4), (.46, .75), (.62, 1.05), (.66, 1.2), (.5, 1.28)], "gunmetal", 14, None, "steel")
                for k in range(6): a_ = k*pi/3; beam((.45*cos(a_), .45*sin(a_), .35), (.62*cos(a_), .62*sin(a_), 1.08), .07, .1, "gunmetal")
            x = 1.5; lathe(x+1.5, 96.5, Z(96.5, x), [(.38, 0), (.38, .3), (.28, .34), (.22, .1)], "gunmetal", 10, None, "dark")   # cable pipe
            # breakwaters: before Anton, and abreast Bruno
            for P, h in (([(0, 85.3), (5.0, 83.4), (10.1, 79.4)], 1.25), ([(6.5, 50.6), (10.4, 47.4), (14.6, 42.6)], .95)):
                Q = []
                for (x0, y0), (x1, y1) in zip(P, P[1:]):
                    for k in range(4): Q.append((x0+(x1-x0)*k/4, y0+(y1-y0)*k/4))
                Q.append(P[-1]); vs = []
                for x, y_ in Q: z = Z(y_, x)-.03; vs += [(x, y_, z), (x+.05, y_+.42, z+h), (x+.05, y_+.34, z+h+.02), (x, y_-.08, z)]
                B.add(vs, [(4*i+1+j, 4*i+5+j, 4*i+4+j, 4*i+j) for i in range(len(Q)-1) for j in range(3)][::1], "grey")
                for (x, y_) in Q[::1]:
                    z = Z(y_, x)-.02; B.add([(x+s*.03, y_-.06, z) for s in (1, -1)]+[(x+s*.03, y_-.95, z) for s in (1, -1)]+[(x+s*.03, y_+.3, z+h*.93) for s in (1, -1)], [(0, 4, 2), (3, 5, 1), (2, 4, 5, 3)], "grey")
            # bitts, fairleads, vents, hatches
            for y_ in (116.5, 102, 88, 66, 38.5, -4.6, -38, -63, -84, -101, -113.5):
                e = half(y_, SHEER(y_)); 
                if y_ < 110: inst(f"Bitts_{'S' if sg > 0 else 'P'}{abs(int(y_))}{'f' if y_ > 0 else 'a'}", "Bitts", e-1.35, y_, Z(y_, e-1.35), 0)
                with at(e-.28, y_+2.2, Z(y_+2.2, e), 0):
                    box(-.22, -.85, 0, .24, .85, .16, "gunmetal", .04)
                    for s in (-1, 1): hexa([(-.2, s*.55-.25, .1), (.2, s*.55-.25, .1), (.2, s*.55+.25, .1), (-.2, s*.55+.25, .1), (-.14, s*.3-.12, .5), (.14, s*.3-.12, .5), (.14, s*.3+.12, .5), (-.14, s*.3+.12, .5)], "gunmetal")
            for x, y_ in ((3.6, 100.4), (5.6, 93), (8.0, 74), (9.8, 60), (15.2, 20), (15.6, -14.5), (13.4, -44), (12.2, -58), (9.6, -73), (7.2, -88), (4.9, -103)): vent(x, y_, Z(y_, x), .36, .85)
            for x, y_ in ((4.5, 81.2), (12.2, 36.2), (15.4, -33.5), (9.0, -66.5), (6.2, -92.5)): hatch(x, y_)
            # deck reels and lockers along the superstructure foot
            for y_ in (24.2, -37.5, -41.8, -46.2): reel(13.3 if y_ < 0 else 10.5, y_, Z(y_, 12))
            for y_ in (40.5, -39.8, -44, -50.5): deck_locker(10.6 if y_ > 0 else 13.0-(abs(y_)-39)*.12, y_, Z(y_, 11), .7, 1.2, .75)
        both(one)
        hatch(0, 99.8); hatch(0, 93.6); hatch(0, -88.5); hatch(0, -98.6)
        for y_ in (-93.0, -95.6): deck_locker(1.6, y_, Z(y_, 1.6), 1.1, 1.6, .8); deck_locker(-1.6, y_, Z(y_, 1.6), 1.1, 1.6, .8)
        with at(0, -104.5, Z(-104.5)): lathe(0, 0, 0, [(.8, 0), (.8, .1), (.5, .2), (.36, .5), (.48, .9), (.5, 1.0), (.35, 1.08)], "gunmetal", 12, None, "steel")
        with at(0, -111.5, Z(-111.5)): anchor_stern()
        # jackstaff, ensign staff
        tube([(0, 124.2, Z(124.2)), (0, 125.1, Z(124.2)+4.6)], [.07, .035], "grey", 6)
        for s in (-1, 1): tube([(s*.4, 123.2, Z(123.2)), (0, 124.7, Z(124.2)+2.4)], .035, "grey", 4)
        tube([(0, -123.4, Z(-123.4)), (0, -125.6, Z(-123.4)+6.4)], [.09, .04], "grey", 6)
        for s in (-1, 1): tube([(s*.9, -122.6, Z(-122.6)), (0, -124.3, Z(-123.4)+2.8)], .04, "grey", 4)
    # lifelines round the deck edge
    def lines(sg):
        ys = [122.6, 119, 115, 113.6]; f = lambda Y: [(half(y, SHEER(y))-.14, y, SHEER(y)-DRAFT+.08) for y in Y]
        rail(f(ys)); rail(f([109.5, 104, 98, 92, 85, 78, 70, 62, 54, 46, 38, 29, 20, 13])); rail(f([5.5, -2, -7.6])); rail(f([-12.4, -20, -29, -38, -46, -54, -62, -70, -77, -84, -91, -98, -104, -109, -113, -116.6, -119.4, -121.6, -123.2, -124.2]))
    both(lines)
def anchor_stern():
    box(-.8, -.6, 0, .8, .6, .3, "gunmetal", .06); spindle((-.7, 0, .55), (1, 0, 0), [(0, .32), (.12, .32), (.12, .18), (1.28, .18), (1.28, .32), (1.4, .32)], "gunmetal", 10, "gunmetal", "gunmetal")
def hatch(x, y, w=1.3, l=1.9):
    z = deck_z(y, x)-.03
    B.count["Hatch"] = B.count.get("Hatch", 0)+1; inst(f"Hatch_{B.count['Hatch']}", "Hatch", x, y, z)
def hatch_proto(w=1.3, l=1.9):
    with node("proto:Hatch", "prop"):
        p = rnd([(-w/2, -l/2), (w/2, -l/2), (w/2, l/2), (-w/2, l/2)], .16, 1); prism(p, 0, .36, "steel"); band(p, .28, .08, .07, "steel"); q = offset(p, .02)
        rings([[(a, b, .36) for a, b in q], [(a, b, .42) for a, b in q], [(a, b, .47) for a, b in offset(p, -.12)]], "steel", None, "steel")
        for s in (-1, 1):
            for t in (-.5, .5): box(s*w/2-.07, t-.06, .3, s*w/2+.07, t+.06, .5, "gunmetal")
def reel(x, y, z):
    B.count["Reel"] = B.count.get("Reel", 0)+1; inst(f"Hose_Reel_{B.count['Reel']}", "Reel", x, y, z)
def reel_proto():
    with node("proto:Reel", "prop"):
        for s in (-1, 1): spindle((0, s*.42-.03, .62), (0, 1, 0), [(0, .52), (.06, .52)], "grey", 10, "grey", "grey"); beam((-.35, s*.52, 0), (0, s*.52, .62), .06, .06, "grey"); beam((.35, s*.52, 0), (0, s*.52, .62), .06, .06, "grey")
        spindle((0, -.4, .62), (0, 1, 0), [(0, .36), (.8, .36)], "rope", 10)
def bitts_proto():
    with node("proto:Bitts", "prop"):
        box(-.36, -.95, 0, .36, .95, .1, "gunmetal", .03)
        for s in (-1, 1): lathe(0, s*.52, .08, [(.26, 0), (.23, .1), (.22, .55), (.3, .62), (.3, .7), (.22, .74)], "gunmetal", 10, None, "gunmetal")
def build(): shell(); appendages(); forecastle(); bitts_proto(); reel_proto(); hatch_proto()
