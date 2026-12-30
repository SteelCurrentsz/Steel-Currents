from utils import *; from specs import *
from superstructure_bridge import searchlamp, arc
def funnel():
    """one oval trunk: narrow foot, full lower body, waist, swelling upper casing, scooped shoulder and a raked open cap"""
    Y = FUNNEL_Y; o = lambda w, l, z: [(x, y, z) for x, y in oval(0, Y, w, l, 28, 2.6)]; pl = lambda w, l: [(x, y) for x, y, _ in o(w, l, 0)]
    rings([o(3.65, 5.75, D2-.1), o(3.65, 5.75, 11.6)], "slate"); rings([o(3.65, 5.75, 11.55), o(3.95, 6.1, 11.7), o(3.95, 6.1, 14.6), o(3.85, 6.0, 16.6), o(3.45, 5.6, 18.1), o(3.35, 5.5, 18.7)], "grey")
    rings([o(3.35, 5.5, 18.7), o(3.42, 5.6, 19.5), o(3.56, 5.82, 20.4), o(3.62, 5.92, 21.4), o(3.6, 5.9, 22.25)], "grey")
    rings([o(3.6, 5.9, 22.25), o(3.8, 6.1, 22.42), o(3.8, 6.1, 22.62), o(3.62, 5.94, 22.8), o(3.62, 5.94, 22.98), o(3.46, 5.78, 23.2), o(3.06, 5.36, 23.32)], "grey")
    for w, l, z in ((3.97, 6.12, 14.5), (3.87, 6.02, 16.5), (3.44, 5.62, 19.4), (3.62, 5.92, 21.2)): band(pl(w-.02, l-.02), z, .07, .05)
    # raked cap, sooted grey outside, black inside
    T = lambda w, l, d=0: [(x, y, 25.78+(y-Y)*.264+d) for x, y, _ in o(w, l, 0)]
    rings([o(3.06, 5.36, 23.32), T(3.0, 5.3, -.5), T(3.0, 5.3, -.16)], "steel"); rings([T(3.0, 5.3, -.16), T(3.1, 5.4, -.1), T(3.1, 5.4, .02), T(2.94, 5.24, .05), T(2.84, 5.12, -.1)], "black"); rings([T(2.84, 5.12, -.1), [(x, y, 20.4) for x, y, _ in o(2.7, 4.9, 0)]], "dark", None, "dark")
    gz = lambda y: 25.78+(y-Y)*.264
    for x in (-1.0, 1.0): beam((x, Y+4.6, gz(Y+4.6)-.55), (x, Y-4.6, gz(Y-4.6)-.55), .08, .18, "black")
    # rain-cover frame over the mouth: two ridge rails, hipped ends, bowed hoops
    k = lambda y: 2.9*(1-abs(y/5.24)**2.6)**(1/2.6); R = [(1.15, y, gz(Y+y)+.78) for y in (3.6, 1.8, 0, -1.8, -3.6)]
    for s in (-1, 1): tube([(s*.75, Y+5.0, gz(Y+5.0))]+[(s*x, Y+y, z) for x, y, z in R]+[(s*.75, Y-5.0, gz(Y-5.0))], .06, "rust", 4, False)
    for x, y, z in R: tube([(-k(y), Y+y, gz(Y+y)), (-x, Y+y, z), (x, Y+y, z), (k(y), Y+y, gz(Y+y))], .055, "rust", 4, False)
    for i in range(4):
        for s in (-1, 1): a, b = R[i], R[i+1]; tube([(s*k(a[1]), Y+a[1], gz(Y+a[1])), (s*b[0], Y+b[1], b[2])], .035, "rust", 3, False)
    # cooling scoops standing in a crown on the shoulder, small knees under the collar
    def ringed(w, l, n):
        for x, y in oval(0, Y, w, l, n, 2.6):
            nx, ny = x/w**2, (y-Y)/l**2; q = hypot(nx, ny); yield x, y, nx/q, ny/q
    per = lambda w, l, n: [pts for pts in ringed(w, l, n)]
    def even(w, l, n):
        p = per(w, l, 240); c = [0]
        for i in range(240): c.append(c[-1]+hypot(p[(i+1) % 240][0]-p[i][0], p[(i+1) % 240][1]-p[i][1]))
        return [p[min(range(240), key=lambda j: abs(c[j]-c[-1]*(i+.5)/n))] for i in range(n)]
    for x, y, nx, ny in even(3.42, 5.74, 34):
        f = lambda u, d, z: (x+ny*u+nx*d, y-nx*u+ny*d, z); hexa([f(-.13, -.14, 23.15), f(.13, -.14, 23.15), f(.13, .08, 23.15), f(-.13, .08, 23.15), f(-.13, -.1, 23.86), f(.13, -.1, 23.86), f(.13, .06, 23.78), f(-.13, .06, 23.78)], "grey", (0,))
    for x, y, nx, ny in even(3.6, 5.9, 26): f = lambda u, d, z: (x+ny*u+nx*d, y-nx*u+ny*d, z); B.add([f(s*.025, d, z) for s in (1, -1) for d, z in ((0, 21.95), (0, 22.3), (.2, 22.4))], [(0, 2, 1), (3, 4, 5), (0, 3, 5, 2)], "grey")
    # hand-rails standing off the casing
    for z, w, l in ((21.0, 3.88, 6.16),): p = [(x, y, z) for x, y in pl(w, l)]; tube(p+[p[0]], .025, "grey", 3, False); [beam(p[i], ((p[i][0])*.94, Y+(p[i][1]-Y)*.95, z), .03, .03, "grey") for i in range(0, 28, 4)]
    # rounded siren landing on the fore side, catwalk to the tower
    q = sym([(.9, 6.75), (1.7, 6.2), (2.2, 5.2), (2.3, 4.4)]); slab(q, AB-.2, .12, "steel"); prism(offset(q, -.25), AB-1.0, AB-.3, "grey", None, "grey", offset(q, -.02)); rail([(2.25, 4.6), (2.15, 5.2), (1.65, 6.1), (.9, 6.65)], AB-.2); rail([(-2.25, 4.6), (-2.15, 5.2), (-1.65, 6.1), (-.9, 6.65)], AB-.2)
    slab([(-.7, 6.6), (.7, 6.6), (.7, 10.6), (-.7, 10.6)], AB-.1, .1, "steel"); rail([(.65, 6.7), (.65, 10.4)], AB-.1); rail([(-.65, 6.7), (-.65, 10.4)], AB-.1); [beam((s*.65, 6.6, AB-.25), (s*.65, 10.5, AB-.25), .08, .2, "grey") for s in (-1, 1)]
    t = lambda x, y, z: ((x, y, z), (0, 1, 0), (1, 0, 0)); X = lambda w, l, y: w*(1-abs(y/l)**2.6)**(1/2.6)
    def one(sg):
        # slanting bank of slats low on each flank, with its heavy frame
        fr = t(X(3.95, 6.1, -1.2)+.02, Y-1.3, 11.95); h = 2.3; u0 = lambda v: 1.25-.75*max(0, (v-.9)/1.4); w_ = lambda v, d: [W(fr, -1.35, v, d), W(fr, u0(v), v, d)]
        out = [(-1.35, 0), (1.25, 0), (1.25, .9), (.5, h), (-1.35, h)]; rings([[W(fr, u*k_+(-.05)*(1-k_), (v-h/2)*k_+h/2, d) for u, v in out] for k_, d in ((1.1, -.1), (1.1, .1), (1, .1), (1, .012))], "grey"); B.add([W(fr, u, v, .014) for u, v in out], [(0, 1, 2, 3, 4)], "dark")
        for i in range(10): v = .12+i*.225; a, b = u0(v), u0(v); B.add([W(fr, -1.35, v+.1, .02), W(fr, a, v+.1, .02), W(fr, a, v-.05, .11), W(fr, -1.35, v-.05, .11)], [(3, 2, 1, 0)], "grey")
        ladder(t(X(3.95, 6.1, 2.6)+.02, Y+2.6, 11.0), 5.4, .42, False); ladder(t(X(3.62, 5.9, -1.9)+.02, Y-1.9, FUNNEL_PLAT), 4.0, .42, False, True)
        port(t(3.93, Y-3.2, 16.1), .17); wbox(t(X(3.9, 6.05, -3.2), Y-3.2, 15.2), -.5, 0, -.1, .5, .5, .06, "dark"); wbox(t(X(3.9, 6.05, -3.2), Y-3.2, 15.15), -.6, .58, -.1, .6, .68, .3, "grey", .03)
        # steam pipes up the after quarter, a cranked one on the flank
        for y, r in ((-4.7, .13), (-5.15, .1)):
            x = X(3.95, 6.1, y)+.2; tube([(x, Y+y, D2+.1), (x, Y+y, 16.4), (x-.45, Y+y, 18.2), (x-.42, Y+y, 19.6), (x-.2, Y+y, 21.6), (x-.12, Y+y, 23.0), (x-.3, Y+y, 24.6)], r, "grey", 6)
        tube([(4.1, Y+.6, 14.5), (4.1, Y+.6, 15.6), (4.08, Y-.2, 16.2), (3.85, Y-.2, 17.2)], .09, "grey", 6); wbox(t(3.97, Y+.6, 14.1), -.16, 0, 0, .16, .45, .2, "grey", .03)
        spindle((1.5, Y+6.1, 23.0-.6), (.3, 1, .1), [(0, .08), (.35, .1), (.7, .26), (.7, .2), (.4, .04)], "brass", 8)
        for x_, y_ in ((5.2, Y-1.6), (4.6, Y-2.6), (4.4, Y-6.3)): vent(x_, y_, FUNNEL_PLAT, .24, .95)
        searchlamp(4.9, Y-4.9, FUNNEL_PLAT, -pi/2, .8); searchlamp(1.7, Y-6.9, 21.0, pi, .5)
    both(one)
    # canvas-screened searchlight platform sweeping round the after half, outer end rounded
    d = [(3.0, Y+.3), (5.3, Y-.1), (5.75, Y-.6), (6.0, Y-2.0), (6.05, Y-4.6), (5.75, Y-5.9), (5.0, Y-6.9), (3.8, Y-7.5), (2.2, Y-7.8)]; slab(sym(d), FUNNEL_PLAT, .16, "steel")
    def two(sg):
        bulwark(d[::-1], FUNNEL_PLAT-.1, 1.0, .06, "canvas", 1.6)
        for y in (-1.2, -2.9, -4.6): beam((5.7, Y+y, FUNNEL_PLAT-.14), (X(3.9, 6.05, y), Y+y, FUNNEL_PLAT-1.7), .06, .12, "grey")
        beam((3.9, Y-7.0, FUNNEL_PLAT-.14), (2.5, Y-5.3, FUNNEL_PLAT-1.7), .06, .12, "grey"); beam((1.6, Y-7.4, FUNNEL_PLAT-.14), (1.2, Y-5.9, FUNNEL_PLAT-1.7), .06, .12, "grey")
        # raked handrail wire under the platform (the crane's gallows) 
        beam((4.4, Y+.4, 16.9), (5.2, Y-5.6, 16.7), .08, .1, "grey")
    both(two)
    q = sym([(1.6, Y-5.4), (2.7, Y-5.4), (2.7, Y-7.2), (2.0, Y-7.8)]); slab(q, 21.0, .1, "steel"); rail([(2.6, Y-5.7), (2.6, Y-7.15), (1.95, Y-7.7), (-1.95, Y-7.7), (-2.6, Y-7.15), (-2.6, Y-5.7)], 21.0); [tube([(s*2.1, Y-7.2, 20.9), (s*2.1, Y-7.2, FUNNEL_PLAT)], .08, "grey", 6) for s in (-1, 1)]
    # uptake casing faired forward to the tower's foot
    hexa([(-3.9, 4.0, D2), (3.9, 4.0, D2), (4.6, 11.4, D2), (-4.6, 11.4, D2), (-2.7, 4.6, 17.2), (2.7, 4.6, 17.2), (3.9, 11.4, 14.7), (-3.9, 11.4, 14.7)], "grey", (0,))
    for s in (-1, 1): beam((s*2.72, 4.6, 17.24), (s*3.92, 11.4, 14.74), .1, .1, "grey"); ladder((((s*4.3), 8.4, D2), (0, s, 0), (s, 0, .16)), 3.6, .4, False)
    B.points["funnel"] = (0, Y, 25.78)
def domes():
    def one(sg):
        nm = "P" if sg < 0 else "S"; x, y, z, r, _ = DOMES[0]
        lathe(x, y, D1, [(2.0, 0), (2.0, 1.45)], "slate", 22); lathe(x, y, D1, [(2.0, 1.4), (1.87, 1.52), (1.87, z-D1-1.75), (1.93, z-D1-1.7), (1.93, z-D1-1.5), (1.87, z-D1-1.45), (1.92, z-D1-1.0), (2.3, z-D1-.55), (2.38, z-D1-.3), (2.38, z-D1)], "grey", 20, None, "steel")
        ladder(((x+1.87, y, D1+1.5), (0, 1, 0), (1, 0, 0)), z-D1-3.0, .4, False); door(((x+1.41, y-1.41, D1), (.707, .707, 0), (.707, -.707, 0)), .65, 1.5); port(((x+1.32, y+1.32, D1+3.6), (-.707, .707, 0), (.707, .707, 0)), .17)
        inst("HA_Director_Fwd_"+nm, "HA_Dome", x, y, z, 0)
        # after pair: a drum cantilevered off the funnel on curved knees, faired back into the casing
        x, y, z, r, _ = DOMES[1]; b = z-1.4
        lathe(x, y, b, [(1.3, -.55), (2.0, -.35), (2.38, .05), (2.4, .5), (2.4, 1.4)], "grey", 20, "grey", "steel"); hexa([(2.9, y-1.9, b-.1), (4.9, y-2.1, b-.1), (4.9, y+2.1, b-.1), (2.9, y+1.9, b-.1), (2.9, y-1.9, b+1.35), (4.9, y-2.1, b+1.35), (4.9, y+2.1, b+1.35), (2.9, y+1.9, b+1.35)], "grey")
        for dy in (-1.15, 0, 1.15): tube([(x+1.0, y+dy, b-.3), (x-.4, y+dy, b-1.1), (3.6, y+dy*.9, b-3.0)], [.12, .16, .1], "grey", 5)
        inst("HA_Director_Mid_"+nm, "HA_DomeMid", x, y, z, 0)
    both(one)
def lattice(a, b, w, h, n, mat="grey", r=.035):
    """light four-boom girder from a to b (a yard or an outrigger)"""
    d = norm(tuple(b[k]-a[k] for k in range(3))); s = norm(cross(d, (0, 0, 1))); u = (0, 0, 1)
    P = lambda t, i, j: tuple(a[k]+(b[k]-a[k])*t+s[k]*w*i/2*(1-.45*t)+u[k]*h*j/2*(1-.45*t) for k in range(3)); c = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    for i, j in c: tube([P(0, i, j), P(1, i, j)], r, mat, 4)
    for k in range(n):
        for q in range(4):
            i, j = c[q]; g, h_ = c[(q+1) % 4]; t0, t1 = k/n, (k+1)/n; tube([P(t0, i, j) if k % 2 else P(t0, g, h_), P(t1, g, h_) if k % 2 else P(t1, i, j)], r*.6, mat, 3, False)
def mast_ladder(x, y, z0, z1, off=.32):
    ladder(((x, y-off+.17, z0), (1, 0, 0), (0, -1, 0)), z1-z0, .36, False)
def foremast():
    y = FOREMAST_Y; z0 = D2
    slab(circ(0, y, 1.0, 10), z0+.1, .1, "steel"); tube([(0, y, z0), (0, y-.05, 24), (0, y-.15, 31), (0, y-.2, 37.6)], [.36, .32, .25, .15], "grey", 10); tube([(0, y-.2, 37.4), (0, y-.2, 40.6)], [.07, .03], "grey", 5)
    for z in (AB-.1, MB-.1, TB-.1, 33.2, 36.4): lathe(0, y-.1, z, [(.3, 0), (.42, .03), (.42, .2), (.3, .23)], "grey", 10)
    for z in (AB+.1, MB, TB): 
        for s in (-1, 1): beam((s*.2, y, z), (s*1.5, y+1.6, z), .09, .12, "grey")
    mast_ladder(0, y-.1, TB+.2, 36.2, .3)
    def one(sg):
        lattice((.2, y-.15, 33.2), (7.4, y-.3, 33.4), .5, .55, 7); beam((.2, y-.15, 35.4), (5.2, y-.2, 33.6), .05, .05, "grey"); beam((.2, y-.15, 31.4), (3.6, y-.2, 33.05), .05, .05, "grey")
        for x in (3.0, 5.0, 7.0): spindle((x, y-.25, 32.9), (0, 0, -1), [(0, .04), (.05, .09), (.16, .09), (.22, .03)], "gunmetal", 6)
        for x, yb in ((3.0, 11.7), (5.0, 12.9), (7.0, 13.8)): wire([(x, y-.25, 32.85), (min(x, 5.2)*.96, yb, TB+1.4)], .014)
        for x in (3.0, 5.0, 6.8): wire([(x+.1, y-.25, 32.85), (5.4 if x > 3 else 4.8, 14.0+x*.3, AB+1.2)], .014)
        wire([(.2, y-.1, 33.8), (4.6, 11.6, TB+1.15)], .025)
    both(one)
    for dz, c in ((35.4, "lens"), (36.1, "lens")): spindle((0, y+.05, dz), (0, 1, 0), [(0, .1), (.1, .14), (.3, .14)], "gunmetal", 6, None, c)
    B.points["fore_light"] = (0, y+.35, 36.1)
    # anemometer
    tube([(0, y-.2, 37.6), (.7, y-.2, 38.2)], .03, "grey", 4); [spindle((.7+.22*cos(a), y-.2+.22*sin(a), 38.3), (0, 0, 1), [(0, .02), (.05, .07), (.1, .07)], "gunmetal", 5, None, "gunmetal") for a in (0, 2.1, 4.2)]
def mainmast():
    y = MAINMAST_Y; M = MASTHEAD
    slab(circ(0, y, 1.1, 10), D3+.1, .1, "steel"); tube([(0, y, D3), (0, y-.1, 26), (0, y-.25, 37)], [.55, .48, .34], "grey", 12); tube([(0, y+.12, 34.6), (0, y, 42), (0, y-.05, M)], [.24, .2, .1], "grey", 8); tube([(0, y-.05, M-.2), (0, y-.05, M+3)], [.05, .02], "grey", 5)
    for z in (20, 27, 34.4, 36.6): lathe(0, y-.08-(z-13)*.007, z, [(.46, 0), (.6, .04), (.6, .2), (.46, .24)], "grey", 12)
    # observation box on the pole
    p = rnd(sym([(.75, y+1.2), (1.2, y+.6), (1.2, y-.9), (.7, y-1.3)]), .15, 1); prism(p, 28.0, 30.2, "grey", None, "grey", offset(p, .08)); slab(offset(p, .16), 30.3, .1, "grey"); band(p, 29.0, .06, .04); [wbox(edge(p, i, .3, 29.3), 0, 0, 0, .45, .35, .03, "lens") for i in range(len(p)) if hypot(p[i][0]-p[i-len(p)+1][0], p[i][1]-p[i-len(p)+1][1]) > .9]
    for a in range(6): a = a*pi/3; beam((.9*cos(a), y-.1+.9*sin(a), 28.0), (.42*cos(a), y-.1+.42*sin(a), 27.1), .05, .08, "grey")
    rail(offset(p, .08), 30.3, .9, True); mast_ladder(.0, y-.1, D3+.3, 27.6, .55); mast_ladder(.0, y-.22, 30.4, 34.2, .42)
    def one(sg):
        # legs of the derrick post spread to the after house, and the signal yard swept aft
        tube([(3.3, y-5.4, D3), (.32, y-.4, 24.2)], [.2, .14], "grey", 8); lathe(3.3, y-5.4, D3, [(.4, 0), (.4, .1), (.22, .14)], "grey", 8)
        lattice((.25, y-.5, 36.6), (6.4, y-3.6, 37.4), .55, .7, 8); beam((.2, y-.2, 39.8), (4.9, y-2.9, 37.5), .05, .05, "grey")
        for k in (.35, .55, .75, .95): x, yy, z = .25+6.15*k, y-.5-3.1*k, 36.5+.8*k; wire([(x, yy, z), (1.6+2.4*k, -29.8, D3+1.1)], .014)
        wire([(.2, y-.2, 36.2), (4.0, -30.0, D3+.4)], .028); wire([(.2, y, 36.2), (8.4, -16.4, D2+.3)], .028); wire([(.1, y, M-1.6), (.9, y-1.2, 30.4)], .02)
        spindle((.42, y+.1, 31.6), (.3, 1, 0), [(0, .1), (.12, .16), (.34, .16)], "gunmetal", 7, None, "lens")
    both(one)
    # direction-finding loop, gaff, lamps
    for z in (47.4, 48.4): spindle((0, y+.05, z), (0, 1, 0), [(0, .08), (.1, .13), (.28, .13)], "gunmetal", 6, None, "lens")
    tube([(0, y-.3, 38.2), (0, y-6.0, 42.2)], [.09, .05], "grey", 5); wire([(0, y-.05, 46), (0, y-5.8, 42.1)], .018); wire([(0, y-6.0, 42.2), (0, -34.5, D3+1)], .014)
    R = [(.0+.62*cos(2*pi*i/12), y-.7, 32.4+.62*sin(2*pi*i/12)) for i in range(13)]; tube(R, .035, "grey", 4, False); R = [(0, y-.7+.62*cos(2*pi*i/12), 32.4+.62*sin(2*pi*i/12)) for i in range(13)]; tube(R, .035, "grey", 4, False); beam((0, y-.7, 31.75), (0, y-.2, 31.6), .07, .07, "grey"); tube([(0, y-.7, 31.6), (0, y-.7, 31.85)], .06, "grey", 5)
    B.points["main_light"] = (0, y+.35, 48.4)
def aftpole():
    pass
def rigging():
    """aerials from mast to mast, stays and dressing lines"""
    fy, my = FOREMAST_Y-.2, MAINMAST_Y
    for x in (-1.5, -.5, .5, 1.5): wire(sag((x*.6, fy, 37.2), (x*.8, my+.1, 47.6-abs(x)*.5), 1.3, 6), .014)
    def one(sg):
        for x, z in ((7.1, 33.5), (6.0, 33.35)):
            wire(sag((x, fy-.3, z), (x*.78, my-2.6, 37.3), 1.0, 6), .014)
        wire([(.02, 25.6, TB+1.75), (.02, 25.6, TB-1.3)], .014); wire([(.02, 25.6, TB-1.3), (3.7, 21.0, AB+.9)], .014)
        wire(sag((.15, my-.3, 36.4), (.5, -38.3, 25.4), .5, 5), .016)
        wire([(6.4*.9, my-3.4, 37.2), (.5, -38.3, 25.2)], .014)
        wire([(1.2, FUNNEL_Y-5.0, 23.3), (.2, my+.2, 33.4)], .022); wire([(.2, my-.2, 33), (3.4, -44.6, D3+.6)], .02)
        wire(sag((.5, fy, 34.8), (1.6, FUNNEL_Y+4.6, 26.9), .3, 4), .016)
        wire(sag((.6, -38.5, 25), (1.0, -47, 15.6), .2, 3), .014)
    both(one)
def build():
    with node("Superstructure_Mid", "mid"): funnel(); domes(); mainmast()
    with node("Superstructure_Bridge", "bridge"): foremast()
    rigging()
