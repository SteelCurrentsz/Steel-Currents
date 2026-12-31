from utils import *; from specs import *
from hull import reel
def arc(cx, cy, r, a0, a1, n=8): return [(cx+r*cos(math.radians(a0+(a1-a0)*i/n)), cy+r*sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
S1, S2, S3 = SEC; H1, H2, H3, H4 = HA
DECK1 = [(5.4, 52.6), (7.8, 47.6), (8.0, 34.2)]+arc(S1[0], S1[1], 4.2, 124, 236)+arc(H1[0], H1[1], 3.7, 128, -48, 10)+arc(S2[0], S2[1], 4.9, 112, 246, 10)+arc(H2[0], H2[1], H2R, 108, -66, 10)+\
    [(12.6, -3.9), (12.6, -7.9), (WAIST, -8.3)]+arc(S3[0], S3[1], 4.9, S3A, 262, 12)+[(13.7, -31.0), (13.75, -34.5), (13.2, -37.5), (11.9, -52), (10.4, -56.5), (7.0, -61.8), (4.2, -63.0)]
WALL2A = [(8.0, -13.4), (8.2, -29.2), (8.7, -31.0), (8.7, -45.6), (3.2, -49.7), (1.8, -50.4)]
DECK2A = [(8.6, -12.9), (8.7, -29), (9.2, -30.8), (9.2, -45.9), (3.5, -50.2), (2.0, -51.0)]
MASTH = [(2.6, -20.2), (4.1, -21.6), (4.1, -30.2), (3.3, -30.9)]
AFTH = [(3.6, -34.4), (4.4, -35.4), (4.4, -43.6), (3.4, -45.2)]
CTA = [(1.5, -35.2), (2.5, -36.1), (2.75, -38.4), (2.55, -42.2), (1.5, -43.0)]
def rl(h, z, i0=0, i1=None, inset=.16, sides=True):
    """rails along a half outline, both sides of her"""
    p = sym(h); q = offset(p, -inset); n = len(p); m = {tuple(round(c, 4) for c in a): b for a, b in zip(p, q)}
    L = [m[tuple(round(c, 4) for c in v)] for v in h[i0:i1]]
    rail(L, z)
    with mirror(): rail(L, z)
def barbettes():
    for nm, y, z, f in MAIN:
        zb = deck_z(y)-.1
        lathe(0, y, zb, [(5.45, 0), (5.45, .22), (5.05, .3), (5.05, z-zb-.42), (5.3, z-zb-.36), (5.3, z-zb-.08), (4.9, z-zb)], "grey", 28, None, "steel")
        for a in range(0, 360, 30 if z > 9 else 45):
            a = math.radians(a+15); fr = ((5.05*cos(a), y+5.05*sin(a), zb+.3), (-sin(a), cos(a), 0), (cos(a), sin(a), 0)); wbox(fr, -.05, 0, -.02, .05, z-zb-.8, .07, "grey")
        a = math.radians(70); ladder(((5.05*cos(a), y+(5.05*sin(a) if f else -5.05*sin(a)), zb+.3), (-sin(a), cos(a), 0) if f else (sin(a), cos(a), 0), (cos(a), sin(a), 0) if f else (cos(a), -sin(a), 0)), z-zb-.8, .4, False)
    def sec(sg):
        for x, y, f in SEC:
            zb = deck_z(y, x)-.08; lathe(x, y, zb, [(2.75, 0), (2.75, .16), (2.45, .24), (2.45, SEC_Z-zb-.2), (2.6, SEC_Z-zb-.14), (2.6, SEC_Z-zb)], "grey", 22, None, "steel")
    both(sec)
def level1():
    P = sym(DECK1); w = offset(P, -.42)
    zf = lambda x, y: deck_z(y, x)-.12
    rings([[(x, y, zf(x, y)) for x, y in w], [(x, y, D1-.12) for x, y in w]], "grey"); q = offset(w, .1); rings([[(x, y, zf(x, y)) for x, y in q], [(x, y, zf(x, y)+.24) for x, y in q], [(x, y, zf(x, y)+.3) for x, y in w]], "grey")
    slab(P, D1, .16, "teak", "grey", "grey", .05)
    n = len(w)
    for i in range(n):                                               # both sides: scuttles in pairs, doors, lockers, knees
        a, b = w[i], w[(i+1) % n]; l = hypot(b[0]-a[0], b[1]-a[1]); my = (a[1]+b[1])/2
        if l < 3 or abs(a[0]+b[0]) < 6: continue
        k = int(l/2.9)
        for j in range(k):
            u = l*(j+.5)/k; fr = edge(w, i, u, 0); y = fr[0][1]; z0 = deck_z(y, abs(fr[0][0]))
            if j % 4 == 2: door(((fr[0][0], fr[0][1], z0), fr[1], fr[2]), .75, 1.6)
            elif j % 5 == 4: louver(((fr[0][0], fr[0][1], z0+1.35), fr[1], fr[2]), 1.3, .8, 5)
            else: port(((fr[0][0], fr[0][1], z0+1.55), fr[1], fr[2]), .2)
        for j in range(int(l/6)): locker(tuple([(lambda e: (e[0], e[1], deck_z(e[1], abs(e[0]))))(edge(w, i, l*(j+.92)/max(1, int(l/6)), 0)[0])]+list(edge(w, i, 0, 0)[1:])), 1.0, .6, .5)
        # life ring rack
        fr = edge(w, i, l*.5, D1-1.0); R = lambda r, d: [W(fr, r*cos(2*pi*q/10), r*sin(2*pi*q/10), d) for q in range(10)]
        if l > 7: rings([R(.4, .04), R(.4, .14), R(.24, .14), R(.24, .04)], "white")
    for (x, y, r) in ((*H1[:2], 3.7), (*H2[:2], H2R)):                                    # flak sponsons: heavier edge and knees
        r -= .42; p = circ(x, y, r+.04, 18)
        def one(sg):
            for a in range(-60, 100, 26):
                a = math.radians(a); fr = ((x+r*cos(a), y+r*sin(a), D1-.16), (-sin(a), cos(a), 0), (cos(a), sin(a), 0))
                B.add([W(fr, s*.03, v, d) for s in (1, -1) for v, d in ((0, 0), (0, .4), (-.1, .4), (-1.0, 0))], [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (2, 6, 7, 3)], "grey")
        both(one)
    rl(DECK1, D1, 0, len(DECK1)); 
    def st(sg):
        stair((8.55, 45.4, deck_z(45, 8.6)), (8.05, 41.8, D1)); stair((13.95, -41.9, deck_z(-42, 14)), (12.95, -38.6, D1)); SISTER or stair((14.75, -12.4, deck_z(-12, 14.6)), (14.35, -15.9, D1)); stair((11.0, 26.0, deck_z(26, 11)), (9.9, 23.2, D1))
        for y in (49.4, -58.4): pass
        for x, y in ((9.6, 3.6), (11.6, -12.2), (11.4, -28.4), (10.0, -44.2), (6.9, 39.9)): vent(x, y, D1, .34, .95)
        for x, y, r in ((10.1, 13.6, 0), *([] if SISTER else [(12.9, -14, 0)]), (11.9, -30.2, .2), (9.9, -38, 0), (10.1, -47.6, .1)): deck_locker(x, y, D1, 1.1, .7, .85, r)
        # screen round the light flak before the bridge and abaft the after house
        bulwark(arc(F37[0][0], F37[0][1], 1.9, -50, 150, 9), D1, 1.05); bulwark(arc(F37[3][0], F37[3][1], 2.1, -190, 40, 10), D1, 1.15)
        reel(9.4, 34.9-.6, deck_z(34, 9.4))
    both(st)
def carley(fr, w=1.7, h=1.05):
    q = lambda a, b, d: [W(fr, u, v, d) for u, v in ((-a+.3, -b), (a-.3, -b), (a, -b+.3), (a, b-.3), (a-.3, b), (-a+.3, b), (-a, b-.3), (-a, -b+.3))]
    a, b = w/2, h/2; rings([q(a, b, .08), q(a+.03, b+.03, .24), q(a-.1, b-.1, .38), q(a-.24, b-.24, .3), q(a-.24, b-.24, .1)], "canvas", None, "rope")
def searchlamp(x, y, z, rz=0, r=.42):
    with at(x, y, z, rz):
        lathe(0, 0, 0, [(r*.75, 0), (.12, .16), (.09, .72)], "grey", 6, None, "grey"); c = .85+r
        for s in (-1, 1): beam((s*(r+.06), 0, .7), (s*(r+.06), 0, c), .05, .12, "gunmetal", (0, 1, 0))
        beam((-r-.06, 0, .72), (r+.06, 0, .72), .12, .06, "gunmetal")
        spindle((0, -r*.75, c), (0, 1, .04), [(0, r*.6), (.1, r*.92), (r*1.45, r), (r*1.62, r*1.06), (r*1.5, r*.9)], "grey", 12 if r > .5 else 9, "grey", "lens")
def lifering(fr, r=.38):
    R = lambda q, d: [W(fr, q*cos(2*pi*k/10), q*sin(2*pi*k/10), d) for k in range(10)]; rings([R(r, .04), R(r*.95, .14), R(r*.62, .14), R(r*.58, .04)], "white")
def flagbags(x, y):
    with at(x, y, D4):
        box(-.25, -1.3, .05, .25, 1.3, .85, "grey", .04)
        for i in range(6): hexa([(.2, -1.2+i*.41, .1), (.26, -1.2+i*.41, .1), (.26, -.87+i*.41, .1), (.2, -.87+i*.41, .1), (.05, -1.2+i*.41, .84), (.27, -1.2+i*.41, .74), (.27, -.87+i*.41, .74), (.05, -.87+i*.41, .84)], ("canvas", "dark")[i % 2])
def after():
    P = sym(WALL2A); prism(P, D1, D2-.12, "grey"); band(P, D1, .16, .09); band(P, D2-.42, .07, .05); slab(sym(DECK2A), D2, .14, "teak"); gussets(P, D2-.14, .48, .6, 2.2)
    for h in (MASTH, AFTH):
        p = sym(h); prism(p, D2, D3-.1, "grey"); band(p, D2, .15, .09); band(p, D3-.4, .06, .04); q = [(x+.4, y) for x, y in h]; q[0] = (q[0][0], q[0][1]+.35); q[-1] = (q[-1][0], q[-1][1]-.35); slab(sym(q), D3, .13, "teak"); gussets(p, D3-.13, .36, .5, 1.6); rl(q, D3, 0, len(q))
    def one(sg):
        t = lambda x, y, z: ((x, y, z), (0, 1, 0), (1, 0, 0))
        for y in (-33, -35, -40.6, -42.6, -44.6): port(t(8.7, y, D1+1.55))
        louver(t(8.05, -15.6, D1+1.2), 1.8, 1.5, 9); louver(t(8.08, -18.6, D1+1.2), 1.8, 1.5, 9); door(t(8.1, -21.4, D1)); door(t(8.15, -26.8, D1)); port(t(8.1, -23.4, D1+1.55)); port(t(8.13, -25.0, D1+1.55)); door(t(8.7, -37.2, D1)); louver(t(8.7, -38.9, D1+1.4), 1.2, .8, 5)
        ladder(t(8.7, -41.6-.05, D1), 2.5); trunk(t(8.7, -36.2, D1+.1), 2.2); trunk(t(8.08, -20.2, D1+.1), 2.2); locker(t(8.08, -24.2, D1), 1.2, .7); carley(t(8.72, -34.0+.0, D1+1.2)) if 0 else None
        # searchlight aperture shutter, open
        fr = t(8.7, -43.6, D1+.4) 
        stair((9.45, -32.4, D1), (9.5, -28.9, D2), .7)
        for y in (-23.5, -28.6): port(t(4.1, y, D2+1.6))
        door(t(4.1, -25.2, D2)); louver(t(4.1, -26.9, D2+1.2), 1.1, 1.1, 6)
        for y in (-36.4, -42.7): port(t(4.4, y, D2+1.6))
        louver(t(4.4, -38.0, D2+1.25), 1.2, 1.2, 7); louver(t(4.4, -41.2, D2+1.25), 1.2, 1.2, 7); door(t(4.4, -39.6, D2)); stair((5.2, -43.8, D2), (5.2, -40.4, D3), .62); stair((4.95, -21.2, D2), (4.95, -24.6, D3), .62)
        # splinter bays for the light flak on the after house
        x, y = F37[2][:2]; bulwark([(6.4, y-2.6), (9.15, y-1.9), (9.15, y+1.9), (6.4, y+2.6)], D2, 1.15, .07, "grey", 1.2)
        rl_ = [(9.05, -30.9), (9.05, y+2.0)]; rail(rl_, D2); rail([(9.05, y-2.0), (9.05, -45.9), (3.4, -50.0), (2.0, -50.85), (0, -50.85)], D2); rail([(8.55, -21.8), (8.55, -29), (9.05, -30.9)], D2)
        SISTER or bulwark(arc(F20[2][0], F20[2][1], 1.0, -80, 80, 6), D2, .9, .05, "grey", 1.0)
        for x_, y_ in ((7.6, -32.2), (7.7, -40.8), (6.2, -46.2)): vent(x_, y_, D2, .32, .9)
        for x_, y_, r in ((5.6, -32.0, 0), (2.4, -32.6, 0), (6.6, -44.2, .5)): deck_locker(x_, y_, D2, 1.2, .8, .9, r)
        # open high-angle directors on their drums
        for X, Y, Z in AFT_HA_DIRECTORS:
            lathe(X, Y, D2, [(1.45, 0), (1.45, .14), (1.3, .2), (1.3, Z-D2-.5), ((2.1 if SISTER else 1.75), Z-D2-.12), ((2.1 if SISTER else 1.75), Z-D2)], "grey", 16, None, "steel"); bulwark(circ(X, Y, 2.05, 18), Z, .95, .06, "grey", 0, True) if SISTER else rail(circ(X, Y, 1.68, 12), Z, 1.0, True); ladder(((X+1.3, Y, D2), (0, 1, 0), (1, 0, 0)), Z-D2-.3, .4)
            SISTER or inst("HA_Director_Aft_"+("P" if sg < 0 else "S"), "HA_Director", X, Y, Z, 0)
        # after conning tower screens
        bulwark([(3.2, -44.4), (4.1, -43.0), (4.1, -39.2)], D3, 1.0, .06, "grey", 1.2); bin_lamp(3.6, -42.6, D3, -2.4); deck_locker(3.4, -36.6, D3, .6, 1.0, .8)
        reel(7.2, -29.6, D2)
    both(one)
    h2 = sym(DECK2A); rail([(-8.4, -13.06), (8.4, -13.06)], D2)
    p = shrink(CTA, 0, .55); o = lambda d: shrink(CTA, -d, .55+d*.4)
    rings([[(x, y, D3) for x, y in p], [(x, y, D3+1.9) for x, y in o(-.1)], [(x, y, D3+2.35) for x, y in o(-.3)], [(x, y, 16.1) for x, y in o(-.8)], [(x, y, 16.2) for x, y in o(-.95)]], "grey", None, "grey"); band(p, D3, .18, .11)
    for x, y, tx, ty in ((0, -43.0, 1, 0), (2.6, -41.0, 0, 1), (-2.6, -41.0, 0, -1), (2.68, -38.6, 0, 1), (-2.68, -38.6, 0, -1)):
        nx, ny = ty, -tx; fr = ((x-nx*.12, y-ny*.12, D3+1.5), (tx, ty, 0), (nx, ny, 0)); wbox(fr, -.42, -.14, 0, .42, .14, .16, "grey", .03); wbox(fr, -.34, -.05, .1, .34, .05, .165, "dark"); wbox(fr, -.5, .14, 0, .5, .24, .3, "grey", .04)
    lathe(0, -38.3, 16.0, [(1.9, 0), (1.9, .2), (1.6, .28), (1.6, .3)], "grey", 18, None, "steel"); door(((0, -35.2, D3), (-1, 0, 0), (0, 1, 0)), .8, 1.7)
    ladder(((-2.72, -40.0, D3), (0, -1, 0), (-1, 0, 0)), 2.4)
    for (x, y, z, f), zb in zip(F20C, (D3, D2)):                          # centreline flak drums
        h = z-zb; lathe(x, y, zb, [(1.65, 0), (1.65, .15), (1.5, .22), (1.5, h-.9), ((2.45 if SISTER else 2.2), h-.12), ((2.45 if SISTER else 2.2), h)], "grey", 18, None, "steel"); SISTER or (bulwark(circ(x, y, 1.35, 14), z, .95, .06, "grey", 0, True), rail(circ(x, y, 2.12, 14), z, 1.0, True))
        ladder(((x-1.5, y, zb), (0, -1, 0), (-1, 0, 0)), h-.2, .4); door(((x+1.5, y, zb), (0, 1, 0), (1, 0, 0)), .65, 1.6)
        for a in range(8): a = a*pi/4+.2; fr = ((x+1.5*cos(a), y+1.5*sin(a), z-.12), (-sin(a), cos(a), 0), (cos(a), sin(a), 0)); B.add([W(fr, s*.025, v, d) for s in (1, -1) for v, d in ((0, 0), (0, .66), (-.1, .66), (-1.2, 0))], [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (2, 6, 7, 3)], "grey")
    fr = ((0, -20.2, D2), (-1, 0, 0), (0, 1, 0)); louver((W(fr, 0, 1.3, 0), fr[1], fr[2]), 2.6, 1.5, 9)
def build():
    with node("Superstructure_Mid", "mid"): barbettes(); level1(); after()
    with node("Superstructure_Bridge", "bridge"): import bridge_tower; bridge_tower.build()
