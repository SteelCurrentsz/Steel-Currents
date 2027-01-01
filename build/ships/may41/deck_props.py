from utils import *; from specs import *
from hull import reel
def hullform(L, Bm, H, mat_out, sheer=.35, n=11, transom=.55, keel="grey"):
    """small-craft hull: keel at z 0, bow at +Y"""
    R = []
    for i in range(n):
        t = i/(n-1); y = L/2-L*t; w = Bm/2*(min(1, (t/.42))**.62 if t < .42 else 1-(1-transom)*((t-.42)/.58)**2.2); sh = H+sheer*(1-t/.6)**2*(t < .6)+sheer*.3*max(0, (t-.7)/.3); k = .5*max(0, 1-t*7)**2*H; w = max(w, .015)
        R.append([(0, y, k), (w*.5, y-(.0), k+(sh-k)*.14), (w*.86, y, k+(sh-k)*.42), (w*.97, y, k+(sh-k)*.75), (w, y+.18*max(0, 1-t*6), sh)])
    def one(sg):
        m = len(R[0]); vs = [v for r in R for v in r]; B.add(vs, [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(n-1) for j in range(1)], keel); B.add(vs, [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(n-1) for j in range(1, m-1)], mat_out)
        g = [r[-1] for r in R]; tube([(max(0, x), y, z) for x, y, z in g], .05, "wood", 4)
    both(one); r = R[-1]; B.add(r+[(-x, y, z) for x, y, z in r[::-1]], [tuple(range(2*len(r)))], mat_out); return R
def boats():
    with node("proto:Launch", "prop"):                                    # 11.5 m motor launch, decked forward, cabin aft
        R = hullform(11.4, 3.0, 1.45, "grey", .45, 12, .72, "slate"); g = [r[-1] for r in R]
        for i in range(len(g)-1): a, b = g[i], g[i+1]; B.add([(a[0], a[1], a[2]-.06), (-a[0], a[1], a[2]-.06), (-b[0], b[1], b[2]-.06), (b[0], b[1], b[2]-.06)], [(0, 1, 2, 3)], "wood")
        p = sym([(.7, 3.2), (1.0, 2.2), (1.05, -.4)]); prism(p, 1.4, 2.1, "white", None, None, offset(p, -.08)); slab(offset(p, .02), 2.16, .07, "grey"); q = ccw(p)
        for y in (1.6, .6): 
            for s in (-1, 1): wbox(((s*1.0, y, 1.8), (0, s, 0), (s, 0, 0)), -.3, -.12, -.06, .3, .12, .03, "lens")
        p = sym([(.95, -1.6), (1.0, -2.0), (1.0, -4.2)]); prism(p, 1.35, 2.25, "white", None, None, offset(p, -.1)); slab(offset(p, .04), 2.32, .08, "canvas")
        for s in (-1, 1): wbox(((s*.95, -3.1, 1.85), (0, s, 0), (s, 0, 0)), -.7, -.14, -.06, .7, .14, .02, "lens")
        spindle((0, -1.0, 1.95), (0, 1, .2), [(0, .22), (.04, .22)], "brass", 8, "brass", "brass"); box(-.3, -1.4, 1.4, .3, -1.05, 1.85, "wood", .03); tube([(0, 4.7, 1.6), (0, 4.9, 2.4)], .025, "grey", 4); lathe(0, 3.9, 1.75, [(.12, 0), (.08, .2), (.14, .24)], "gunmetal", 6, None, "gunmetal")
        spindle((0, -5.55, .45), (0, -1, 0), [(0, .06), (.25, .3), (.3, .3), (.34, .04)], "brass", 8, None, "brass"); beam((0, -5.95, .1), (0, -5.95, 1.0), .05, .35, "slate", (0, 1, 0))
    with node("proto:Cutter", "prop"):                                    # open pulling boat: lapped side, thwarts, bottom boards, oars
        R = hullform(8.6, 2.3, .95, "white", .38, 11, .6, "wood"); fz = lambda r: max(.34, r[2][2]+.04); g = [r[-1] for r in R]
        for i in range(1, len(R)-1):                                     # inside skin and floor
            a, b = R[i], R[i+1]
            for s in (1, -1):
                q = [(s*a[4][0]*.95, a[4][1], a[4][2]-.03), (s*b[4][0]*.95, b[4][1], b[4][2]-.03), (s*b[2][0]*.8, b[2][1], fz(b)), (s*a[2][0]*.8, a[2][1], fz(a))]; B.add(q, [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)][::1], "wood"); 
            B.add([(a[2][0]*.8, a[2][1], fz(a)), (-a[2][0]*.8, a[2][1], fz(a)), (-b[2][0]*.8, b[2][1], fz(b)), (b[2][0]*.8, b[2][1], fz(b))], [(0, 1, 2, 3)], "wood")
        for i in (0, 1):                                                 # bow sheets, and the transom's inside
            a, b = R[i][4], R[i+1][4]; B.add([(a[0], a[1], a[2]-.04), (-a[0], a[1], a[2]-.04), (-b[0], b[1], b[2]-.04), (b[0], b[1], b[2]-.04)], [(0, 1, 2, 3)], "wood")
        r = R[-1]; B.add([(x, y+.05, z) for x, y, z in r]+[(-x, y+.05, z) for x, y, z in r[::-1]], [tuple(range(2*len(r)))[::-1]], "wood")
        for y in (2.5, 1.2, -.1, -1.4, -2.7): w = 1.05 if y < 2 else .85; box(-w, y-.13, .72, w, y+.13, .77, "wood")
        for s in (-1, 1):
            for k in (0, .13): tube([(s*(.45+k), 2.9, .84), (s*(.45+k), -2.6, .84)], .03, "wood", 4)
    with node("proto:Carley", "prop"):
        q = [(math.copysign(abs(cos(a))**.6, cos(a)), math.copysign(abs(sin(a))**.6, sin(a))) for a in [2*pi*(i+.5)/14 for i in range(14)]]
        rings([[(x*(.75+r), y*(1.35+r), z) for x, y in q] for r, z in ((-.02, .02), (.17, .02), (.25, .16), (.17, .32), (-.02, .32), (-.1, .16), (-.02, .02))], "canvas"); rings([[(x*.7, y*1.3, .1) for x, y in q], [(x*.69, y*1.29, .12) for x, y in q]], "wood", "wood", "wood")
def cradle(x, y, z, w, l, rz=0):
    for s in (-1, 1):
        with at(x, y, z, rz), at(0, s*l*.27, 0):
            hexa([(-w*.45, -.1, 0), (w*.45, -.1, 0), (w*.45, .1, 0), (-w*.45, .1, 0), (-w*.42, -.1, .22), (w*.42, -.1, .22), (w*.42, .1, .22), (-w*.42, .1, .22)], "wood")
            for t in (-1, 1): hexa([(t*w*.28-.09, -.08, .2), (t*w*.28+.09, -.08, .2), (t*w*.28+.09, .08, .2), (t*w*.28-.09, .08, .2), (t*w*.42-.09, -.08, .72), (t*w*.42+.09, -.08, .72), (t*w*.42+.09, .08, .72), (t*w*.42-.09, .08, .72)], "wood")
def stow():
    with node("Superstructure_Mid", "mid"):
        def one(sg):
            s = "P" if sg < 0 else "S"
            # launch on beams carried out from the deckhouse abreast the funnel
            for y in (5.4, 12.0): beam((8.9, y, D2+.02), (12.35, y, D2+.02), .22, .26, "grey"); beam((8.75, y, D2-1.6), (11.9, y, D2-.08), .12, .16, "grey")
            cradle(10.75, 8.7, D2+.13, 2.6, 12.2); inst(f"Boat_Launch_{s}1", "Launch", 10.75, 8.7, D2+.33)
            cradle(7.35, 6.2, D2, 2.1, 7.0); inst(f"Boat_Cutter_{s}1", "Cutter", 7.35, 6.2, D2+.2); cradle(7.35, 6.0, D2+1.15, 1.9, 6.0); inst(f"Boat_Cutter_{s}2", "Cutter", 7.35, 6.0, D2+1.35)
            # four launches abaft the catapult, bows to it
            cradle(7.1, -22.2, D2, 2.6, 10.5); inst(f"Boat_Launch_{s}2", "Launch", 7.0, -22.0, D2+.2); 
            if sg > 0: cradle(2.0, -15.6, D2, 2.1, 6.5); inst("Boat_Cutter_C1", "Cutter", 2.0, -15.8, D2+.2)
            else: cradle(2.0, -15.6, D2, 2.1, 6.5); inst("Boat_Cutter_C2", "Cutter", 2.0, -15.8, D2+.2)
            inst(f"Carley_{s}1", "Carley", 8.0, -.2, D2, 0); inst(f"Carley_{s}2", "Carley", 8.0, -.2, D2+.33, 0); inst(f"Carley_{s}3", "Carley", 7.4, -47.0+.5, D2, -.6) ; inst(f"Carley_{s}4", "Carley", 5.9, 12.9+.6, W3, 0); inst(f"Carley_{s}5", "Carley", 5.9, 12.9+.6, W3+.33, 0)
        both(one)
def cranes():
    x, y = CRANE; z = deck_z(y, x)-.05
    def one(sg):
        s = "Port" if sg < 0 else "Starboard"
        with node("Superstructure_Mid", "mid"): lathe(x, y, z, [(1.35, 0), (1.35, .14), (1.12, .2), (1.12, 1.5), (1.3, 1.58), (1.3, 1.75)], "grey", 18, None, "steel"); [beam((x+1.32*cos(a), y+1.32*sin(a), z+.1), (x+1.1*cos(a), y+1.1*sin(a), z+.9), .06, .1, "grey") for a in [k*pi/4 for k in range(8)]]
        p = B.tp((x, y, z+1.75))
        with node(f"Crane_{s}", "mid", p):
            Z = z+1.75; tip = (6.2, 9.4, 18.6); d = norm((tip[0]-x, tip[1]-y, 0)); n = (d[1], -d[0], 0); Q = lambda a, b, c: (x+d[0]*a+n[0]*b, y+d[1]*a+n[1]*b, Z+c)
            c = [(-1.5, -.95), (.7, -.95), (.95, -.6), (.95, .6), (.7, .95), (-1.5, .95)]
            rings([[Q(a, b, 0) for a, b in c][::-1], [Q(a, b, .16) for a, b in c][::-1]], "grey", "grey", "steel")
            # open-framed cab, winch drums and gear
            for a, b in ((-1.4, -.85), (-1.4, .85), (.6, -.85), (.6, .85)): beam(Q(a, b, .1), Q(a*.8, b*.8, 2.35), .1, .1, "grey", (0, 1, 0))
            for a in (-1.4, .6): beam(Q(a*.8, -.72, 2.35), Q(a*.8, .72, 2.35), .1, .12, "grey")
            for b in (-.7, .7): beam(Q(-1.12, b, 2.35), Q(.48, b, 2.35), .1, .12, "grey"); beam(Q(-1.4, b*1.2, .15), Q(.48, b, 2.3), .07, .07, "grey")
            for a in (-.9, -.1): spindle(Q(a, -.6, .75), n, [(0, .42), (.06, .42), (.06, .28), (1.12, .28), (1.12, .42), (1.18, .42)], "gunmetal", 10, "gunmetal", "gunmetal")
            r = [Q(a, b, h) for h in (.16, 1.0) for a, b in ((-1.45, -.4), (-1.25, -.4), (-1.25, .4), (-1.45, .4))]; B.add(r, [f[::-1] for f in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))], "grey")
            # twin-boom jib
            f = lambda b: Q(.95, b, .55); L = lambda b, t: tuple(f(b)[k]+(tip[k]+n[k]*b*.5-f(b)[k])*t for k in range(3))
            for b in (-.95, .95): tube([f(b), L(b, .5), L(b, 1)], [.2, .27, .15], "grey", 12); spindle(tuple(f(b)[k]-n[k]*.3 for k in range(3)), n, [(0, .3), (.6, .3)], "gunmetal", 12, "gunmetal", "gunmetal")
            for t in (.03, .2, .38, .56, .74, .9): tube([L(-.95, t), L(.95, t)], .1, "grey", 6, False)
            for a, b_ in ((.2, .38), (.56, .74)): tube([L(-.95, a), L(.95, b_)], .05, "grey", 4, False)
            for b in (-.5, 0, .5): c0 = tuple(tip[k]+n[k]*b*.8 for k in range(3)); spindle(tuple(c0[k]-n[k]*.05 for k in range(3)), n, [(0, .3), (.1, .3)], "gunmetal", 10, "gunmetal", "gunmetal")
            for b in (-.35, .35): e = Q(-.8, b, 2.4); c0 = tuple(tip[k]+n[k]*b for k in range(3)); tube([Q(-.5, b, 1.0), e, c0], .025, "rope", 3, False)
            hk = (tip[0]+d[0]*.3, tip[1]+d[1]*.3, tip[2]-2.2); [tube([(hk[0]+n[0]*b, hk[1]+n[1]*b, hk[2]+.2), (tip[0]+d[0]*.3+n[0]*b, tip[1]+d[1]*.3+n[1]*b, tip[2]-.1)], .022, "rope", 3, False) for b in (-.12, .12)]
            spindle((hk[0], hk[1], hk[2]+.3), (0, 0, -1), [(0, .1), (.1, .24), (.4, .24), (.5, .08)], "gunmetal", 8, "gunmetal"); tube([(hk[0], hk[1], hk[2]-.2), (hk[0], hk[1], hk[2]-.45), (hk[0]+.16, hk[1], hk[2]-.62), (hk[0]+.26, hk[1], hk[2]-.42)], .05, "gunmetal", 5)
    both(one)
def catapult():
    """athwartships catapult: twin latticed rails on a bed between track plates"""
    y, z = CATAPULT_Y, D1
    with node("Catapult", "mid", (0, y, z)):
        for s in (-1, 1):
            Y = y+s*.62; tube([(-18.3, Y, z+.95), (18.3, Y, z+.95)], .07, "grey", 6); beam((-18.3, Y, z+.88), (18.3, Y, z+.88), .16, .06, "grey"); beam((-18.3, Y, z+.12), (18.3, Y, z+.12), .14, .12, "grey"); n = 20
            for i in range(n):
                a, b = -18.2+36.4*i/n, -18.2+36.4*(i+1)/n; beam((a, Y, z+(.15 if i % 2 else .85)), (b, Y, z+(.85 if i % 2 else .15)), .06, .06, "grey", (0, 1, 0))
        for i in range(19): x = -18+2*i; beam((x, y-.62, z+.14), (x, y+.62, z+.14), .1, .12, "grey"); 
        for i in range(18): x = -17+2*i; beam((x, y-.62, z+.14), (x+1, y+.62, z+.14), .04, .05, "grey")
        for s in (-1, 1): box(s*18.3-.15, y-.8, z+.05, s*18.3+.15, y+.8, z+1.0, "grey", .04)
        hexa([(-.9, y-.75, z+.98), (.9, y-.75, z+.98), (.9, y+.75, z+.98), (-.9, y+.75, z+.98), (-.6, y-.6, z+1.35), (.6, y-.6, z+1.35), (.6, y+.6, z+1.35), (-.6, y+.6, z+1.35)], "gunmetal"); spindle((1.6, y-.3, z+.45), (0, 1, 0), [(0, .3), (.6, .3)], "gunmetal", 10, "gunmetal", "gunmetal")
    with node("Superstructure_Mid", "mid"):
        for s in (-1, 1):
            Y = y+s*1.62
            for i in range(14): x = -13.0+i*2; box(x-.94, Y-.48, z-.02, x+.94, Y+.48, z+.09, "steel", .03)
        def ends(sg):                                                    # beams under the overhanging ends
            for q in (-.7, .7): beam((18.1, y+q, z), (13.7, y+q, z-1.9), .14, .2, "grey"); beam((13.9, y+q, z-.05), (18.3, y+q, z-.02), .16, .2, "grey")
        both(ends)
def seaplane():
    """scout floatplane on the catapult: low wing, radial nose, twin floats"""
    with node("Floatplane", "prop", (0, CATAPULT_Y, D1+1.35)), at(0, CATAPULT_Y, D1+1.35, pi/2):
        C = [(4.3, .5, 0), (4.1, .66, 0), (3.4, .7, 0), (3.1, .64, .02), (1.5, .62, .08), (-1.0, .5, .12), (-3.4, .28, .24), (-5.3, .08, .34)]; Z = 1.95
        rings([[(r*cos(2*pi*i/12), y, Z+dz+r*1.08*sin(2*pi*i/12)) for i in range(12)] for y, r, dz in C], "slate", "dark", "slate"); [None]
        spindle((0, 4.25, Z), (0, 1, 0), [(0, .34), (.3, .3), (.55, .05)], "gunmetal", 10, None, "gunmetal")
        for k in range(3): a = 2*pi*k/3+.5; q = (cos(a), sin(a)); B.add([(q[0]*.15-q[1]*.05, 4.55, Z+q[1]*.15+q[0]*.05), (q[0]*.15+q[1]*.05, 4.62, Z+q[1]*.15-q[0]*.05), (q[0]*1.6+q[1]*.1, 4.63, Z+q[1]*1.6-q[0]*.1), (q[0]*1.6-q[1]*.1, 4.54, Z+q[1]*1.6+q[0]*.1)], [(0, 1, 2, 3), (3, 2, 1, 0)], "dark")
        def one(sg):
            f = lambda x, yl, yt, z, t: [(x, yl, z), (x, yl-(yl-yt)*.25, z+t), (x, yl-(yl-yt)*.6, z+t*.8), (x, yt, z+.01), (x, yl-(yl-yt)*.6, z-t*.4), (x, yl-(yl-yt)*.25, z-t*.6)]
            rings([f(.4, 2.5, -.2, Z-.42, .2), f(3.2, 2.45, .0, Z-.2, .16), f(5.6, 2.2, .45, Z-.02, .09), f(6.15, 1.7, .85, Z+.02, .03)], "slate", "slate"); rings([f(.05, -3.9, -5.2, Z+.4, .06), f(1.6, -4.2, -5.15, Z+.42, .05), f(1.95, -4.5, -5.0, Z+.42, .02)], "slate", "slate")
            F = [(4.3, .03, .5), (3.9, .24, .32), (2.4, .38, .12), (-.2, .38, .1), (-2.0, .26, .3), (-3.1, .04, .55)]
            rings([[(1.55+w*a, y, z0+(.78-z0)*b) for a, b in ((0, 0), (1, .45), (.85, 1), (-.85, 1), (-1, .45))] for y, w, z0 in F], "slate", "slate", "slate")
            for y0, y1 in ((2.6, 2.0), (.0, .3)): beam((1.55, y0, .72), (1.2, y1, Z-.36), .07, .16, "slate"); beam((1.55, y0, .72), (.45, y1, Z-.5), .06, .12, "slate")
        both(one); [beam((-1.5, y, .6), (1.5, y, .6), .05, .08, "slate") for y in (2.4, .1)]
        rings([[(x*.05, y, z) for x, y, z in ((1, -3.9, Z+.45), (1, -5.35, Z+.35), (1, -5.4, Z+1.6), (1, -4.75, Z+1.75))], [(x*-.05, y, z) for x, y, z in ((1, -3.9, Z+.45), (1, -5.35, Z+.35), (1, -5.4, Z+1.6), (1, -4.75, Z+1.75))]], "slate", "slate", "slate")
        P = lambda w, y0, y1, z, t: [(w, y0, z), (w*t, y0-.35, z+.62), (w*t, y1+.4, z+.6), (w, y1, z)]
        a = P(-.42, 1.7, -1.3, Z+.56, .6); b = P(.42, 1.7, -1.3, Z+.56, .6); B.add(a+b, [(0, 1, 2, 3)[::-1], (4, 5, 6, 7), (0, 4, 5, 1)[::-1], (1, 5, 6, 2)[::-1], (2, 6, 7, 3)[::-1]], "lens")
        for y in (.95, .1, -.6): beam((-.4, y, Z+.6), (-.25, y, Z+1.19), .04, .05, "slate"); beam((.4, y, Z+.6), (.25, y, Z+1.19), .04, .05, "slate"); beam((-.26, y, Z+1.19), (.26, y, Z+1.19), .05, .04, "slate")
        for s in (-1, 1): beam((s*1.55, 3.0, -.02), (s*1.55, -1.4, -.02), .3, .1, "gunmetal")
        beam((-1.6, 1.6, -.02), (1.6, 1.6, -.02), .2, .12, "gunmetal"); beam((-1.6, .2, -.02), (1.6, .2, -.02), .2, .12, "gunmetal")
def build(): boats(); stow(); cranes(); catapult(); seaplane()
