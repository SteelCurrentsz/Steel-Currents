"""Steel Currents: Naval Battles. The Shokaku over her hull, traced off the owner's five pictures of her (2 Jan 2027): every outline here was read through the cameras solved for them. Her
island first, stage by stage, then her flight deck and its nets, her hangar's sides, her tubs and their feet, the walks along her, her directors, her wireless masts let down level, her two
turned-down funnels. What no picture shows (her starboard side under the deck, her funnels) is worked out from her port side and from what is published of her. Metres: x port, y over the
water, z from her middle. `shokaku.py` puts her together."""
from ijncv_up import *
from kriegsmarine import cradle
from shokaku_form import L, sheer, PD, FC, GD, QD, TOPZ
from stepform import lin
from repulse_up import picket, boat
from soryu_up import uq, tubsight, ring_, line_

FD = 14.72; ZF, ZA = 117.35, -123.8; KZ = -117.5
def FDY(z): return FD if z >= KZ else FD+(z-KZ)*(.72/6.3)
EPQ = [(ZF, 10.1), (113, 11.0), (107, 12.0), (98, 12.6), (86, 13.25), (68, 13.75), (61, 13.9), (48, 14.5), (41, 14.95), (35, 15.25), (20, 15.6), (6, 15.9), (-9, 16.1), (-25, 16.1), (-40, 15.9), (-54, 15.55), (-66, 15.2), (-79, 14.7), (-88, 14.35), (-107, 14.2), (-114.5, 13.8), (-117.6, 13.6), (ZA, 10.6)]
ESQ = [(ZF, 10.1), (113, 11.0), (107, 12.0), (98, 12.7), (86, 13.3), (68, 14.45), (56, 14.6), (50, 14.7), (47, 15.4), (38, 16.0), (26, 16.1), (14, 16.0), (3.4, 15.8), (-10, 15.7), (-30, 15.4), (-45, 14.9), (-66, 13.9), (-80, 13.5), (-95, 13.1), (-117.4, 13.2), (ZA, 7.2)]
EP, ES = lin(EPQ), lin(ESQ)
def E(s, z): return (EP if s > 0 else ES)(z)
KN = sorted({z for z, _ in EPQ+ESQ}); U = lambda z: FDY(z)-.5
LIFTS = [(.3, 8.5, 33.3, 46.9), (.3, 6.5, -28.1, -14.2), (.8, 6.2, -91.0, -77.4)]                      # her lifts' middles and half-breadths, from and to
HF, HB = 104.6, -98.7                                                                              # where her hangars end
RA = {1: (-49.0, -77.2), -1: (-35.8, -62.6)}; RF = (81.2, 51.1)                                       # where her side stands back behind her guns, aft and forward
NOSE = [(HF, 0), (104.45, 2.2), (103.6, 4.3), (102, 5.9), (100, 6.85), (98, 7.35), (96.6, 7.9), (95.6, 8.5), (95.58, 10.02), (93.8, 10.26), (88.5, 10.88), (85.7, 11.12), (RF[0], 11.5), (RF[0]-.02, 10.0), (RF[1], 10.0)]
TAIL = [(-81.4, 12.5), (-81.42, 11.05), (-93.5, 11.0), (-95.4, 10.75), (-97, 10.0), (-98, 8.9), (-98.5, 7.4), (HB, 5.6), (HB-.01, 0)]
WQ = {}
for s in S_:
    a, b = RA[s]; fl = lambda z: TOPZ(z)+.3
    WQ[s] = NOSE+[(z, fl(z)) for z in [RF[1]-.02]+run(48, a+1.5, 4)+[a]]+[(a-.02, 10.6), (b, 10.6)]+[(z, min(fl(z), 13.9) if s < 0 else 12.6+(z+77.2)*-.02) for z in ([b-.02]+run(b-2, -79, 4)+[-81.38] if s < 0 else [b-.02, -81.38])]+TAIL
W_ = {s: lin([(z, x) for z, x in WQ[s] if x > 1e-9]) for s in S_}
def WX(s, z): return W_[s](z)
def flush(s, z): return RA[s][0] <= z <= RF[1]-.02 or (s < 0 and -81.38 <= z < RA[s][1])
def wall_rows(s, z, x):
    "her side at a station: its foot, over the walk, under the deck"
    y0 = sheer(z)-.08
    if flush(s, z): return [(L.edge(z)-.0, y0), (x, 11.75), (min(x+.05, E(s, z)-.2), U(z)+.04)]
    return [(x, y0), (x, 11.75), (x, U(z)+.04)]
def XW(s, z, y):
    R = wall_rows(s, z, WX(s, z))
    for (a, c), (b, d) in zip(R, R[1:]):
        if y <= d: return lerp(a, b, max(0, (y-c)/(d-c)))
    return R[-1][0]


# ---- her island: outlines given outboard (to starboard) positive ------------------------------------------------------------------------------------------------
S1, S2, LF = 16.5, 19.62, 21.95                                                        # the after platform's floor, her compass bridge's, the air look-out's
DR = (13.15, 35.6)
LO = [(11.5, 33.8), (11.5, 42.5), (11.78, 43.4), (12.5, 44.1), (13.4, 44.5), (14.5, 44.6), (15.8, 44.2), (16.6, 43.2), (16.9, 41.8), (16.9, 32.6), (16.3, 31.2), (15.1, 30.35), (13.7, 30.2), (12.6, 30.8), (11.85, 32.0)]
def lean(p, Q0, y0, Q1, y1, th=.05, mat='grey', closed=False):
    "a plate that leans: its foot on Q0 at y0, its head on Q1 at y1, both faces and its edges"
    n = len(Q0); m = n if closed else n-1; A = []
    for Q, y in ((Q0, y0), (Q1, y1)):
        for i in range(n):
            a, b = Q[(i-1) % n] if closed or i else Q[i], Q[(i+1) % n] if closed or i < n-1 else Q[i]; l = math.hypot(b[0]-a[0], b[1]-a[1]) or 1; nx, nz = (b[1]-a[1])/l, -(b[0]-a[0])/l; yy = y[i] if isinstance(y, (list, tuple)) else y; A += [(Q[i][0]+nx*th/2, yy, Q[i][1]+nz*th/2), (Q[i][0]-nx*th/2, yy, Q[i][1]-nz*th/2)]
    f = []; k = 2*n
    for i in range(m): j = (i+1) % n; f += [(2*i, k+2*i, k+2*j, 2*j), (2*i+1, 2*j+1, k+2*j+1, k+2*i+1), (k+2*i, k+2*i+1, k+2*j+1, k+2*j), (2*i, 2*j, 2*j+1, 2*i+1)]
    if not closed: f += [(0, 1, k+1, k), (2*n-2, k+2*n-2, k+2*n-1, 2*n-1)]
    p.add(A, f, mat)
def hatch(p, x, y0, y1, z0, z1, s=1):
    "a watertight door in her side: a raised plate with round corners, its frame, its clips, a handle"
    r = .17; c = [(z0+r, y0+r, pi, 1.5*pi), (z1-r, y0+r, 1.5*pi, 2*pi), (z1-r, y1-r, 0, pi/2), (z0+r, y1-r, pi/2, pi)]; q = [(a+r*math.cos(lerp(t, u, i/4)), b+r*math.sin(lerp(t, u, i/4))) for a, b, t, u in c for i in range(5)]
    p.side(q if s > 0 else q, .07, x+s*.02, mat='grey'); p.tube([(x+s*.05, b, a) for a, b in q], .03, 5, 'rail', closed=True); [p.box(.06, .05, .14, x+s*.07, lerp(y0, y1, t), z, .01, 'rail') for t in (.2, .5, .8) for z in (z0+.06, z1-.06)]; p.rod((x+s*.1, (y0+y1)/2, z0+.16), (x+s*.1, (y0+y1)/2+.16, z0+.16), .02, 5, 'rail')
def island(out):
    B = P('Island'); B.crease = 30; out.append(B); X = -11.5
    B.prism(ring_(LO), FD-.03, S1, 'grey', bottom=False); B.tube(at_(ring_(LO), FD+.04), .05, 6, 'grey', closed=True); B.tube(at_(ring_(LO), S1-.03), .05, 6, 'grey', closed=True); B.prism(ring_(LO), S1, S1+.01, 'deck', bottom=False)
    u2 = [(11.5, 33.4), (11.5, 42.5), (11.78, 43.4), (12.5, 44.1), (13.4, 44.5), (14.5, 44.6), (15.8, 44.2), (16.6, 43.2), (16.9, 41.8), (16.9, 34.0), (16.2, 33.0), (12.0, 32.9)]; B.prism(ring_(u2), S1-.02, S2, 'grey')
    # the skirt round the foot of her fore part: it leans out to the deck, round at its corners; a rail along it, grips at its ends
    f = [(11.55, 37.1), (11.25, 37.4), (11.15, 37.9), (11.15, 42.6), (11.5, 43.7), (12.35, 44.6), (13.4, 45.05), (14.6, 45.1), (15.9, 44.7)]; t = [(11.55, 37.9), (11.5, 38.2), (11.48, 38.6), (11.48, 42.5), (11.76, 43.42), (12.48, 44.13), (13.4, 44.53), (14.5, 44.63), (15.8, 44.23)]; yt = 15.72
    a = [(-x, FD, z) for x, z in f]; b = [(-x, yt-.12, lerp(z, c, .9)) for (x, z), (_, c) in zip([(lerp(u[0], v[0], .78), u[1]) for u, v in zip(f, t)], t)]; c = [(-x-.0, yt, z) for x, z in t]; n = len(f); V = a+b+c; B.add(V, [(k*n+i, (k+1)*n+i, (k+1)*n+i+1, k*n+i+1)[::-1] for k in (0, 1) for i in range(n-1)], 'grey'); B.tube(c, .035, 5, 'grey'); B.add([V[0], V[n], V[2*n], (-11.56, FD, 37.9)], [(0, 1, 2), (0, 2, 3), (2, 1, 0), (3, 2, 0)], 'grey')
    B.tube([(-11.22, 15.42, 41.2), (-11.22, 15.42, 38.5)], .06, 8, 'rail'); [B.rod((-11.45, 15.42, z), (-11.22, 15.42, z), .03, 5, 'rail') for z in (41.0, 39.85, 38.7)]; [B.tube([(-11.3, y, z+.28), (-11.12, y, z+.28), (-11.12, y, z-.28), (-11.3, y, z-.28)], .028, 5, 'rail') for y in (15.3, 15.03) for z in (41.9, 37.95+.3)]
    # pipes and seams run over her side, as they go in the pictures
    for q in ([(42.1, 16.7), (42.1, 18.25), (41.75, 18.66), (37.9, 18.66), (37.6, 18.4), (37.55, 15.3)], [(37.9, 18.66), (37.68, 18.35), (37.6, 15.35)], [(37.5, 18.66), (34.4, 18.66), (34.3, 19.5)], [(42.12, 16.72), (42.75, 16.05), (43.3, 15.8)], [(33.9, 19.5), (33.9, 16.6)], [(37.45, 16.72), (35.8, 16.72)]): B.tube([(X+.03+(-.16 if z > 42.6 else 0)-(.2 if z > 43 else 0), y, z) for z, y in q], .035, 6, 'grey')
    B.side([(37.98, 16.94), (41.02, 16.94), (41.02, 17.86), (37.98, 17.86)], .06, X+.02, mat='dark'); r = .16; B.tube([(X+.06, y, z) for z, y in ((38.1, 16.9), (40.9, 16.9), (41.06, 17.06), (41.06, 17.74), (40.9, 17.9), (38.1, 17.9), (37.94, 17.74), (37.94, 17.06))], .05, 6, 'rail', closed=True)          # the deck crew's slate
    for x, y, z in ((-11.52, 16.58, 41.75), (X, 16.58, 39.55), (X, 16.58, 37.15), (X, 19.0, 37.42), (X, 19.0, 35.0)): B.port(x, y, z, 'x+', .18)
    B.push(T(-11.62, 19.0, 43.0) @ RY(1.25)); B.port(0, 0, 0, 'z+', .18); B.pop(); B.push(T(-12.1, 16.05, 43.78) @ RY(.8)); B.port(0, 0, 0, 'z+', .18); B.pop()
    for z0, z1, y0, y1 in ((35.55, 36.5, 14.86, 16.28), (34.28, 34.98, 14.86, 16.4), (33.56, 34.22, 14.86, 16.4)): hatch(B, X, y0, y1, z0, z1)
    with B.at(T(-11.86, 0, 32.0) @ RY(-.3)): hatch(B, 0, 14.88, 16.4, -.45, .35)
    with B.at(T(-12.2, 15.75, 30.75)): B.lathe([(.36, 0), (.33, .05), (.25, .35), (.2, .62), (.1, .72), (0, .74)], ax='y', seg=22, mat='brass'); B.tube([(0, .72, 0), (0, .95, 0), (-.35, .98, .25)], .03, 6, 'rail')                                                                     # her bell
    B.ring(.33, .08, -11.72, 15.85, 43.75, 'x', 20, 8, 'canvas')
    with B.at(T(X+.3, 18.85, 36.75)): B.lathe([(.16, -.34), (.28, -.24), (.28, .14), (.24, .24), (0, .26)], ax='x', seg=18, mat='dark'); B.box(.3, .16, .16, -.2, .2, 0, .02, 'grey')                                                       # a lamp in its hood
    with B.at(T(-11.25, 18.35, 44.0-.55)): B.lathe([(0, -.2), (.2, -.16), (.24, .1), (.2, .2), (0, .22)], ax='x', seg=18, mat='grey')
    [B.box(.14, .2, .3, X+.06, 18.95, z, .03, 'rail') for z in (40.6, 36.1)]
    # the wing round her fore side: the walls of its bulwark lean out a little
    w0 = [(11.47, 42.3), (11.9, 45.2), (12.4, 45.75), (13.5, 46.1), (14.4, 45.95), (15.2, 45.4), (15.95, 44.2), (17.2, 41.5), (17.2, 40.5), (16.88, 40.0)]; w1 = [(11.42, 42.3), (12.05, 45.55), (12.5, 46.05), (13.6, 46.42), (14.55, 46.25), (15.45, 45.6), (16.25, 44.4), (17.55, 41.5), (17.55, 40.2), (16.88, 39.7)]
    B.prism(ring_(w0), 16.86, 17.0, 'grey', top=False); B.prism(ring_(w0), 17.0, 17.01, 'deck', bottom=False); lean(B, line_(w0), 16.86, line_(w1), 18.05); B.tube(at_(line_(w1), 18.05), .05, 6, 'grey'); B.tube(at_(line_(w0), 16.88), .045, 6, 'grey')
    [B.front([(-x-.05, 16.86), (-x+.05, 16.86), (-x+.05, 16.2), (-x-.05, 16.2)][::-1], .1, 44.5, mat='grey') for x in ()]; [B.beam((-a, 15.9, b), (-c, 16.84, d), .1, .14, 'grey') for a, b, c, d in ((12.6, 44.1, 12.75, 45.5), (14.5, 44.55, 14.5, 45.7), (16.2, 43.7, 16.3, 43.9), (16.85, 41.5, 17.1, 41.5))]
    winged(B, -12.55, 17.01, 45.2, .25); winged(B, -15.0, 17.01, 44.95, -.4)
    with B.at(T(-13.2, 17.01, 45.35)): B.lathe([(.2, 0), (.2, .06), (.07, .12), (.07, .95), (0, .95)], ax='y', seg=12, mat='grey'); B.lathe([(.3, -.25), (.36, -.1), (.36, .3), (0, .31)], 0, 1.25, 0, 'z', 20, 'dark'); B.lathe([(.32, .315), (0, .32)], 0, 1.25, 0, 'z', 20, 'glass')
    # the after platform in its canvas
    a0 = [(11.42, 34.75), (11.42, 31.9), (11.6, 31.35), (11.8, 30.75), (12.3, 30.1), (13.2, 29.6), (14.3, 29.6), (15.4, 30.05), (16.6, 31.1), (17.0, 32.4), (17.0, 34.4)]; B.prism(ring_(a0+[(16.8, 34.45), (11.55, 35.8)]) if False else ring_(a0), S1-.1, S1-.01, 'grey', top=False); B.prism(ring_(a0), S1+.011, S1+.02, 'deck', bottom=False); B.tube(at_(line_(a0), S1-.05), .055, 6, 'grey')
    q = line_(a0); G = []
    for u, v in zip(q, q[1:]): m = max(1, round(math.dist(u, v)/.34)); G += [(lerp(u[0], v[0], i/m), lerp(u[1], v[1], i/m)) for i in range(m)]
    G.append(q[-1]); G = [g for g in G if not (-14.55 < g[0] < -13.85 and g[1] < 30)] if False else G
    lean(B, [(x+(.03 if i % 2 else -.01), z) for i, (x, z) in enumerate(G)], S1, [(x+(.05 if i % 2 else 0), z-(.02 if i % 2 else 0)) for i, (x, z) in enumerate(G)], [17.78+(.02 if i % 2 else 0) for i in range(len(G))], .05, 'canvas'); B.tube(at_(q, 17.82), .03, 5, 'rail')
    winged(B, -13.0, S1+.02, 30.5, pi-.2); B.stairs((-13.9, FD+.01, 28.35), (-14.25, S1+.02, 29.75), .62); B.stairs((-12.55, S1+.02, 30.95), (-12.3, S2+.1, 32.75), .6)
    # the small look-out's tub ahead of it, on two feet, its ladder and the locker beside it
    cx, cz = -12.95, 47.0; B.lathe([(0, 0), (1.05, 0), (1.25, .1), (1.33, .3), (1.36, 1.28), (1.31, 1.28), (1.27, .45), (0, .44)], cx, 16.05, cz, 'y', 40, 'grey'); B.ring(1.34, .05, cx, 17.33, cz, 'y', 40, 6, 'grey'); [B.lathe([(.36, 0), (.36, .05), (.3, .1), (.22, 1.3), (0, 1.35)], x, FD, cz+.06, 'y', 20, 'grey') for x in (-12.1, -13.75)]
    winged(B, cx, 16.5, cz, .2, 1.05); B.stairs((-12.9, FD+.01, 49.05), (-12.95, 16.5, 48.15), .55); B.box(.95, .78, .62, -12.1, FD+.42, 45.75, .05, 'rail')
    # her forward director's drum on the block that stands out of her deck's edge
    o = [(16.3, 43.5), (16.3, 47.7), (19.9, 48.1), (21.1, 47.4), (21.1, 44.4), (19.9, 43.4)]; B.prism(ring_(o), 12.95, 14.62, 'grey'); B.tube(at_(ring_(o), 14.6), .05, 6, 'grey', closed=True); B.tube(at_(ring_(o), 12.98), .05, 6, 'grey', closed=True)
    for z in (44.6, 46.6): B.beam((-20.4, 12.9, z), (-(L.half(z, 7.6)-.05), 7.6, z), .3, .36, 'grey'); B.beam((-20.6, 12.86, z), (-15.0, 12.86, z), .2, .2, 'grey')
    sight(B, -19.75, 14.62, 45.45, pi/2+.12, 1.34, .5, 1.85)


def sight(p, x, y, z, yaw, r, h0, h1, arm=2.35):
    "her high-angle director: a drum, a second a hair narrower turning on it, its slots and hoods, the finder's arms in pale collars"
    with p.at(T(x, y, z) @ RY(yaw)):
        n = 44; p.lathe([(r, 0), (r, h0-.1), (r+.07, h0-.06), (r+.07, h0+.02), (r-.03, h0+.05), (r-.05, h0+h1-.06), (r-.1, h0+h1), (0, h0+h1+.07)], ax='y', seg=n, mat='grey'); R = r-.05
        for e, X in ((1, 'x'), (-1, '-x')): p.lathe([(.3, R-.12), (.3, R+.1), (.2, R+.16), (.2, R+.3)], 0, h0+h1*.6, .1, X, 18, 'canvas'); p.lathe([(.16, R+.1), (.15, arm-.35), (.2, arm-.3), (.21, arm), (0, arm+.02)], 0, h0+h1*.6, .1, X, 18, 'rail')
        p.push(RY(.0) @ T(0, 0, R-.03)); p.cube(.46, h1*.68, .07, 0, h0+h1*.52, .03, 'black'); [p.cube(.05, h1*.74, .12, a, h0+h1*.52, .04, 'grey') for a in (-.27, .27)]; p.pop(); p.cube(.46, .03, R*.75, 0, h0+h1+.05, R*.55, 'dark'); [p.beam((a, h0+h1+.04, .15), (a, h0+h1+.02, R-.05), .06, .1, 'grey') for a in (-.27, .27)]
        p.push(RY(.85) @ T(0, 0, R-.02)); p.cube(.22, h1*.42, .04, 0, h0+h1*.5, .02, 'black'); p.pop(); p.push(RY(-.85) @ T(0, 0, R-.02)); p.cube(.22, h1*.42, .04, 0, h0+h1*.5, .02, 'black'); p.pop()
        p.lathe([(.44, 0), (.43, .12), (.33, .26), (.18, .34), (0, .36)], .1, h0+h1+.02, -R*.52, 'y', 18, 'grey'); p.box(.5, .16, .36, .1, h0+h1+.16, -R*.05, .05, 'grey'); [p.beam((R*math.cos(t)*1.005, h0+.06, R*math.sin(t)*1.005), (R*math.cos(t)*1.005, h0+h1-.06, R*math.sin(t)*1.005), .03, .04, 'grey') for t in [2*pi*(i+.5)/10 for i in range(10)] if abs(math.cos(t)) < .93 and math.sin(t) < .5]


WH = [(10.68, 39.0), (10.68, 42.0), (13.15, 43.85), (14.7, 43.85), (17.0, 42.1), (17.0, 39.0)]
def bridge(out):
    B = P('Bridge'); B.crease = 28; out.append(B); sill, head = 20.78, 21.56
    # the gangway round it: its floor, and the bulwark which leans out over the stage below
    g0 = [(10.72, 32.9), (10.72, 41.85), (12.1, 43.2), (13.35, 44.3), (15.3, 44.3), (17.2, 42.9), (17.45, 41.5), (17.45, 35.6), (15.4, 35.2), (14.4, 33.2), (12.4, 32.25), (11.65, 32.15)]; g1 = [(10.58, 32.6), (10.58, 42.0), (12.2, 43.62), (13.58, 44.72), (15.5, 44.72), (17.6, 43.1), (17.9, 41.5), (17.9, 35.4), (15.6, 35.0), (14.55, 33.0), (12.4, 31.98), (11.6, 31.85)]
    B.prism(ring_(g0), S2-.14, S2+.08, 'grey', top=False); B.prism(ring_(g0), S2+.08, S2+.09, 'deck', bottom=False); lean(B, line_(g0), S2-.14, line_(g1), 20.64, .05, 'grey', True); B.tube(at_(line_(g1), 20.64), .05, 6, 'grey', closed=True); B.tube(at_(line_(g0), S2-.11), .05, 6, 'grey', closed=True)
    # the wheelhouse: a wall to the sill, a pane between each pair of bars, the head over them
    W = line_(WH); B.wall(W, S2+.08, sill, .06); B.wall(W, head, LF+.0, .06); B.tube(at_(W, sill), .035, 5, 'grey'); B.tube(at_(W, head), .035, 5, 'grey'); cnt = [5, 6, 3, 6, 5]
    for (p, q), n in zip(zip(W, W[1:]), cnt):
        at = lambda t: (lerp(p[0], q[0], t), lerp(p[1], q[1], t)); V = [(p[0], sill, p[1]), (q[0], sill, q[1]), (q[0], head, q[1]), (p[0], head, p[1])]; B.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], 'glass'); [B.beam((*(lambda e: (e[0], sill-.02, e[1]))(at(i/n)),), (*(lambda e: (e[0], head+.02, e[1]))(at(i/n)),), .07, .08, 'grey') for i in range(n+1)]
    f = ring_(WH); B.prism(f, S2+.09, S2+.1, 'deck', bottom=False); B.prism(f, LF-.13, LF-.05, 'grey')
    B.wall([W[0], (-11.5, 39.0)], S2+.08, LF, .06); B.wall([(-17.0, 39.0), (-15.5, 39.0)], S2+.08, LF, .06); B.wall([(-11.5, 39.0), (-15.5, 39.0)], S2+.08, LF, .06); hatch_z(B, -11.1, S2+.2, S2+1.95, 38.97, .62)
    # the charthouse abaft it, rounded to the drum
    h = [(11.45, 38.97), (11.45, 35.4), (11.75, 34.6), (12.4, 34.0), (13.4, 33.85), (14.5, 34.1), (15.4, 34.9), (15.9, 35.9), (16.6, 36.6), (16.9, 38.97)]; B.prism(ring_(h), S2+.08, LF-.02, 'grey'); hatch(B, -11.45, S2+.22, S2+1.92, 37.15, 37.8); hatch(B, -11.45, S2+.22, S2+1.92, 35.6, 36.2)
    [B.box(.34, .3, .2, *q, .03, 'rail') for q in ((-11.3, 20.2, 36.7), (-12.2, 20.1, 33.75))]; winged(B, -12.9, S2+.09, 32.75, pi, 1.15); winged(B, -16.9, S2+.09, 36.6, -2.0, 1.15)
    with B.at(T(-11.75, 0, 31.5)): B.beam((0, 19.9, .5), (0, 19.9, -.45), .5, .07, 'rail'); B.lathe([(.3, 0), (.28, .06), (.06, .1), (.06, .3), (.12, .34), (.17, .6), (.05, .68), (0, .7)], 0, 19.93, -.45, 'y', 16, 'rail'); B.beam((0, 19.86, -.3), (0, 19.45, .5), .05, .07, 'rail')
    with B.at(T(-10.5, 20.1, 40.35)): [B.lathe([(.13, 0), (.15, .1), (.1, .2), (0, .22)], 0, a, b, 'x', 12, 'rail') for a, b in ((.28, 0), (.05, .16), (.05, -.16), (-.18, 0), (-.3, .2))]                                                                        # the cluster of signal lamps on her bulwark
    B.stairs((-16.2, S2+.1, 36.0), (-16.3, LF+.04, 38.0), .55) if False else None
def hatch_z(p, x, y0, y1, z, w):
    with p.at(T(x, 0, z) @ RY(pi/2)): hatch(p, 0, y0, y1, -w/2, w/2)


def lookout(out):
    B = P('Air_Lookout'); B.crease = 28; out.append(B)
    l0 = [(10.66, 36.1), (10.66, 42.02), (13.12, 43.9), (14.73, 43.9), (17.03, 42.15), (17.03, 36.6)]; l1 = [(10.52, 36.1), (10.52, 42.1), (13.3, 44.3), (14.6, 44.3), (17.2, 42.3), (17.2, 36.6)]
    fl = [(10.64, 36.1), (10.64, 42.05), (13.12, 43.92), (14.73, 43.92), (17.05, 42.15), (17.05, 36.0), (16.3, 34.7), (15.0, 33.7), (13.4, 33.3), (11.9, 33.45), (10.95, 34.1), (10.62, 35.0)]; B.prism(ring_(fl), LF-.06, LF+.03, 'grey', top=False); B.prism(ring_(fl), LF+.03, LF+.04, 'deck', bottom=False); B.tube(at_(ring_(fl), LF-.02), .05, 6, 'grey', closed=True)
    # her face: a flat band, brackets in a row, the trough they carry, the bulwark leaning out of it
    k = lambda Q, e: [(13.92+(x-13.92)*(1+e/3.3), z+(e if z > 42.5 else e*.45 if z > 41 else 0)) for x, z in Q]; F0 = line_(l0)
    lean(B, F0, LF-.02, F0, [22.3]*6, .06); fr = F0[1:5]; A = line_(k(l0, .2))[1:5]; C = line_(k(l0, .24))[1:5]; lean(B, fr, 22.28, A, 22.62); lean(B, A, 22.62, C, 22.95); lean(B, C, 22.95, line_(k(l0, .36))[1:5], 23.42); [B.tube(at_(q, y), .045, 6, 'grey') for q, y in ((A, 22.62), (C, 22.95), (line_(k(l0, .36))[1:5], 23.42))]
    for (p, q), (a, b) in zip(zip(fr, fr[1:]), zip(A, A[1:])): m = max(2, round(math.dist(p, q)/.34)); [B.beam((lerp(p[0], q[0], i/m), 22.1, lerp(p[1], q[1], i/m)), (lerp(a[0], b[0], i/m), 22.58, lerp(a[1], b[1], i/m)), .06, .11, 'grey') for i in range(m+1)]
    for q in (F0[:2], F0[4:]): lean(B, q, 22.28, q, 23.08); B.tube(at_(q, 23.08), .045, 6, 'grey')
    for i, (u, v, w) in enumerate(((F0[1], A[0], C[0]), (F0[4], A[3], C[3]))): V = [(u[0], 22.28, u[1]), (v[0], 22.62, v[1]), (w[0], 22.95, w[1]), (w[0], 23.4, w[1]), (u[0], 23.08, u[1])]; B.add(V, [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], 'grey')
    s = line_([(17.03, 36.6), (17.0, 36.0), (16.25, 34.75), (15.0, 33.8), (13.6, 33.42)]); lean(B, s, LF+.02, [(x-.1, z-.06) for x, z in s], 23.02); B.tube(at_([(x-.1, z-.06) for x, z in s], 23.02), .045, 6, 'grey')
    lines_on(B, line_([(13.5, 33.35), (11.95, 33.5), (11.0, 34.15), (10.68, 35.0), (10.68, 36.05)]), LF+.04, h=1.05, wires=3, every=.75)
    # her director's drum
    sight(B, -DR[0], LF, DR[1], -.06, 1.3, 2.12, 1.38, 2.32)
    # the lamp on the railed part, and what stands about on the floor: big glasses, a chart box, the tilted sight
    with B.at(T(-11.55, LF+.04, 34.35)): B.lathe([(.3, 0), (.3, .08), (.18, .16), (.16, .5), (0, .52)], ax='y', seg=16, mat='rail'); [B.beam((0, .45, e*.1), (0, 1.0, e*.44), .07, .09, 'grey') for e in S_]; B.push(T(0, 1.02, 0) @ RY(.25)); B.lathe([(.26, -.34), (.38, -.2), (.4, .26), (.34, .32)], ax='x', seg=24, mat='dark'); B.lathe([(0, -.36), (.26, -.34)], ax='x', seg=24, mat='dark'); B.lathe([(.36, .3), (0, .36)], ax='x', seg=24, mat='glass'); B.pop()
    for x, z, a, h in ((-11.7, 42.2, .5, 1.3), (-12.9, 43.2, .25, 1.3), (-14.9, 43.1, -.25, 1.3), (-16.3, 41.9, -.6, 1.3), (-11.25, 40.3, 1.5, 1.2), (-11.25, 38.0, 1.6, 1.2), (-16.5, 39.9, -1.5, 1.3), (-16.5, 37.6, -1.6, 1.3), (-14.9, 34.6, 2.6, 1.25), (-13.0, 41.0, .2, .95), (-14.0, 37.8, 1.2, .95)): winged(B, x, LF+.04, z, a, h)
    B.box(1.0, .72, .8, -12.45, LF+.4, 39.35, .12, 'grey'); B.box(.06, .5, .7, -12.95, LF+.45, 39.35, .02, 'rail')
    with B.at(T(-13.7, LF+.04, 38.95)): B.lathe([(.2, 0), (.2, .06), (.1, .14), (.1, .8), (0, .82)], ax='y', seg=14, mat='grey'); B.push(T(0, .98, 0) @ RX(-.5) @ RY(.5)); B.box(.34, .42, .8, 0, 0, 0, .06, 'rail'); B.lathe([(.11, .4), (.1, .95), (0, .96)], 0, .05, 0, 'z', 12, 'rail'); B.pop()
    loop_aerial(B, -14.3, LF+.04, 39.6, 25.6, .5, .5); B.beam((-13.9, 23.3, 44.4), (-13.8, 23.45, 46.2), .05, .05, 'rail'); B.rod((-13.0, 23.3, 44.2), (-13.75, 23.43, 45.5), .03, 5, 'rail')


def signal_mast(out):
    M_ = P('Signal_Mast'); out.append(M_); V3 = Vector; top = V3((-13.35, 25.9, 28.0)); ft = [V3((-13.3, FD, 28.45)), V3((-12.0, FD, 26.35)), V3((-15.15, FD, 27.1))]; mid = [V3((-13.38, 20.32, 28.3)), V3((-12.75, 20.32, 27.0)), V3((-14.45, 20.32, 27.35))]
    def leg(i, y): return ft[i].lerp(mid[i], (y-FD)/(20.32-FD)) if y < 20.32 else mid[i].lerp(top, (y-20.32)/(25.9-20.32))
    for i, r in ((0, .13), (1, .11), (2, .11)): M_.tube([tuple(ft[i]), tuple(mid[i]), tuple(top)], r, 10, 'grey'); M_.lathe([(.3, 0), (.3, .06), (.18, .14), (0, .14)], *ft[i], 'y', 14, 'grey')
    for y in (15.9, 20.32, 23.5): [M_.rod(tuple(leg(i, y)), tuple(leg((i+1) % 3, y)), .05, 6, 'grey') for i in range(3)]; [M_.ring(.17, .04, *leg(i, y), 'y', 12, 6, 'rail') for i in range(3)]
    for a, b in ((16.0, 20.2), (14.85, 15.85)): [M_.rod(tuple(leg(i, a)), tuple(leg((i+1) % 3, b)), .035, 5, 'grey') for i in range(3)]
    q = [(-13.3, 28.65), (-12.35, 26.75), (-14.85, 27.0)]; M_.prism(ring_([(-x, z) for x, z in q]), 20.34, 20.44, 'grey'); M_.tube(at_(q, 20.4), .05, 6, 'grey', closed=True)
    with M_.at(T(-13.4, 20.44, 27.45)): M_.lathe([(.25, 0), (.25, .06), (.14, .12), (.12, .35), (0, .36)], ax='y', seg=14, mat='grey'); [M_.beam((0, .3, e*.1), (0, .72, e*.4), .06, .08, 'grey') for e in S_]; M_.push(T(0, .74, 0) @ RY(.4)); M_.lathe([(.24, -.34), (.36, -.2), (.37, .24), (.33, .3)], ax='x', seg=22, mat='dark'); M_.lathe([(0, -.36), (.24, -.34)], ax='x', seg=22, mat='dark'); M_.lathe([(.34, .28), (0, .34)], ax='x', seg=22, mat='glass'); M_.pop()
    M_.tube([tuple(top+V3((0, -.4, 0))), (-13.33, 29.5, 27.9), (-13.31, 32.6, 27.82)], .085, 9, 'grey'); M_.tube([(-13.45, 28.5, 27.35), (-13.4, 30.9, 27.3), (-13.4, 33.3, 27.28)], .06, 8, 'grey'); [M_.beam((-13.33, y, 27.9), (-13.43, y, 27.28), .07, .09, 'rail') for y in (28.6, 30.0, 31.4)]; M_.lathe([(.05, 0), (.16, .05), (.16, .3), (.06, .38), (.04, .8), (0, .82)], -13.4, 33.3, 27.28, 'y', 12, 'rail')
    f = [(-13.92, 25.85, 29.6), (-12.45, 25.85, 28.95), (-12.28, 25.85, 27.03), (-14.61, 25.85, 27.03)]; M_.tube(f, .05, 6, 'grey', closed=True); [M_.rod(u, tuple(leg(0, 24.3)), .03, 5, 'grey') for u in f]; [M_.rod(u, tuple(top), .035, 5, 'grey') for u in f]; [M_.rod(u, (-13.33, 29.9, 27.9), .016, 4, 'rail') for u in f]
    y = 30.0; M_.tube([(-15.5, y, 27.9), (-11.15, y, 27.9)], .05, 7, 'grey'); [M_.rod((x, y, 27.9), (-13.32, 31.2, 27.85), .014, 4, 'rail') for x in (-15.4, -11.25)]; M_.tube([(-13.35, 28.75, 27.9), (-13.33, 29.55, 26.9), (-13.32, 30.78, 25.84)], .05, 7, 'grey'); M_.rod((-13.33, 29.9, 27.9), (-13.33, 29.55, 26.9), .04, 6, 'grey')                         # her yard and her gaff
    for e in (-.2, .2): M_.tube([(-13.3+e, FD+.05, 28.95), (-13.38+e, 20.3, 28.75), (-13.35+e, 29.6, 28.2)], .022, 5, 'rail')
    for i in range(44): t = (i+.5)/44; yy = lerp(FD+.2, 29.5, t); z = lerp(28.95, 28.75, (yy-FD)/5.6) if yy < 20.3 else lerp(28.75, 28.2, (yy-20.3)/9.3); M_.rod((-13.52, yy, z), (-13.16, yy, z), .016, 4, 'rail')
    M_.prism([(-14.35, 24.2), (-12.8, 24.2), (-12.8, 25.75), (-14.35, 25.75)], FD, FD+1.28, 'canvas'); M_.prism([(-15.95, 25.1), (-14.75, 25.1), (-14.75, 26.5), (-15.95, 26.5)], FD, FD+1.05, 'rail'); M_.tube(at_([(-14.35, 24.2), (-12.8, 24.2), (-12.8, 25.75), (-14.35, 25.75)], FD+1.28), .04, 5, 'rail', closed=True)                                          # the flag lockers in their screens
    for i in range(7): s = (i+.5)/7; M_.rod((lerp(-15.3, -11.4, s), y, 27.88), (lerp(-14.2, -12.95, s), FD+1.28, 24.9), .012, 3, 'rail')
    for dx in (0, .22): M_.rod((-13.32, 30.7, 25.84), (-13.35+dx, FD+1.28, 24.6), .012, 3, 'rail')
    W = P('Aerials'); out.append(W)
    for x in (-.35, 0, .3): W.rod((-13.35+x, 30.0, 27.95), (-12.35+x*2.2, FD+.05, 69.0+x*2), .016, 3, 'rail')
    loop_aerial(W, -11.9, FD, 56.45, 18.45, .5, .3); [W.rod((-13.32, 30.0, 27.9), q, .016, 3, 'rail') for q in ((-15.5, 23.4, 34.0), (-16.9, 23.1, 37.0))]; W.rod((-13.33, 30.8, 25.9), (-15.2, FD-.1, -16.4), .016, 3, 'rail'); W.rod((-13.33, 28.8, 27.9), (-15.5, FD-.1, -6.2), .016, 3, 'rail')


# ---- her flight deck --------------------------------------------------------------------------------------------------------------------------------------
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); Q = P('Deck_Girders'); out.append(Q)
    def sheet(p, off, mat, inset, grow, upw):
        fs = uq({ZA, ZF, KZ, *KN, *run(ZA, ZF, 5.0)}|{v for _, _, a, b in LIFTS for v in (a-grow, b+grow)})
        for a, b in zip(fs, fs[1:]):
            c = (a+b)/2; h = next(((x-w-grow, x+w+grow) for x, w, u, v in LIFTS if u-grow < c < v+grow), None)
            for lo, hi in ((-1, 1),) if h is None else ((-1, 'a'), ('b', 1)):
                X = lambda k, z: k*(E(k, z)-inset) if k in (-1, 1) else h[0] if k == 'a' else h[1]
                V = [(X(lo, a), FDY(a)+off, a), (X(hi, a), FDY(a)+off, a), (X(hi, b), FDY(b)+off, b), (X(lo, b), FDY(b)+off, b)]; p.add(V, [(0, 1, 2, 3)] if not upw else [(0, 3, 2, 1)], mat)
    sheet(D_, 0, 'deck', 0, 0, True); sheet(Q, -.5, 'dark', .2, .7, False); F = P('Deck_Edges'); F.crease = 30; out.append(F)
    for s in S_:
        zs = uq({ZA, ZF, KZ, *KN}|set(run(ZA, ZF, 3.0))); R = [[(s*(E(s, z)+d), FDY(z)+y, z) for d, y in ((-.02, -.004), (.1, -.05), (.16, -.16), (.16, -.62), (.1, -.74), (-.05, -.76))] for z in zs]; n = 6; F.add([v for r in R for v in r], [f[::s] for i in range(len(R)-1) for j in range(n-1) for f in ((i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1),)], 'grey'); [F.add([v for v in R[i]], [tuple(range(n)), tuple(range(n))[::-1]], 'grey') for i in (0, -1)]; F.tube([r[2] for r in R], .03, 4, 'grey')
        for z in run(ZA+.8, ZF-1, 1.75): F.cube(.05, .2, .09, s*(E(s, z)+.175), FDY(z)-.4, z, 'rail'); F.cube(.12, .1, .14, s*(E(s, z)+.06), FDY(z)-.06, z, 'rail')
        for z in (20.6, 13.7, -14.2): F.box(.3, .2, .9, s*(E(s, z)+.3), FDY(z)-.2, z, .03, 'dark')
    for z, d in ((ZF, 1), (ZA, -1)):                                            # her ends: aft a round lip in short lengths, forward a deep square one
        a, b = -E(-1, z), E(1, z); Y = FDY(z); R_ = .5 if d < 0 else .14; h = .95 if d < 0 else .72; R = [(Y-.0-h*(1-math.cos(t))/2, z+d*R_*math.sin(t)) for t in [pi*.92*i/9 for i in range(10)]]; V = [(x, y, q) for y, q in R for x in (a, b)]; n = len(R); FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)]
        F.add(V, FF+[k[::-1] for k in FF], 'grey'); F.cube(b-a, h, .08, (a+b)/2, Y-h/2-.03, z-d*.03, 'grey'); F.tube([(a, R[-1][0], R[-1][1]), (b, R[-1][0], R[-1][1])], .07, 6, 'grey'); [F.add([(x, y, q) for y, q in R]+[(x, Y-h, z-d*.05), (x, Y, z-d*.05)], [tuple(range(n+2)), tuple(range(n+2))[::-1]], 'grey') for x in (a, b)]
        for x in run(a+.5, b-.5, .75): F.tube([(x, y+.012, q+d*.012) for y, q in R[1:-1]], .025, 4, 'rail' if d < 0 else 'grey')
    for f0, f1, m in ((HF+.8, ZF-.8, 1.9), (ZA+.8, HB-.8, 1.9)):
        for z in run(f0, f1, m): a, b = -E(-1, z)+.25, E(1, z)-.25; Q.slab(a, b, U(z)-.34, U(z)+.02, z-.05, z+.05, 'grey'); Q.slab(a, b, U(z)-.4, U(z)-.34, z-.11, z+.11, 'grey')
        for x in (-7.4, -4.4, -1.5, 1.5, 4.4, 7.4): Q.beam((x, U(f0)-.25, f0), (x, U(f0)-.25, KZ if f1 < 0 and f0 < KZ else f1), .1, .4, 'grey') if f0 > 0 else (Q.beam((x, U(KZ)-.25, KZ), (x, U(KZ)-.25, f1), .1, .4, 'grey'), Q.beam((x, U(f0)-.25, f0), (x, U(KZ)-.25, KZ), .1, .4, 'grey') if abs(x) < 6.6 else None)
    for z, n in ((113.3, 12), (106.0, 14), (-104.5, 16), (-109.0, 16), (-115.9, 16), (-121.5, 10)): w = min(E(1, z), E(-1, z))-.35; truss(Q, -w, w, U(z)-.05, U(z)-.85, z, n)
    for s in S_:
        for z in run(HB+.9, 94.0, 2.4):                                                     # knees from her wall to her deck's edge
            w, e, u = XW(s, z, 13.5), E(s, z)-.1, U(z)
            if e-w > .5 and not any(a+.4 > z > b-.4 for a, b in (RF, RA[s])): Q.front([(s*(w-.05), u+.02), (s*e, u+.02), (s*e, u-.2), (s*(w-.05), u-.3-min(1.1, (e-w)*.45))][::s], .07, z, mat='grey')
        # behind her guns, where her side stands back: beams out to the edge, a shelf plate over them
        for a, b in (RF, RA[s]):
            for z in run(b+.5, a-.5, 2.6): w = WX(s, z); Q.front([(s*(w-.05), U(z)+.02), (s*(E(s, z)-.1), U(z)+.02), (s*(E(s, z)-.1), U(z)-.25), (s*(w+1.0), U(z)-.5), (s*(w-.05), U(z)-1.1)][::s], .08, z, mat='grey')


def nets(out):
    N = P('Safety_Nets'); out.append(N)
    def net(A, B_):
        "a net between the deck's edge (A) and its boom (B_), points in order along her; the arms that carry it bend down and out"
        n = len(A)
        for i in range(n): a, b = Vector(A[i]), Vector(B_[i]); N.tube([tuple(a), tuple(a.lerp(b, .3)+Vector((0, -.34, 0))), tuple(a.lerp(b, .72)+Vector((0, -.2, 0))), tuple(b)], .05, 6, 'rail')
        N.tube([tuple(b) for b in B_], .045, 6, 'rail')
        for i in range(n-1):
            a, b, c, d = Vector(A[i]), Vector(B_[i]), Vector(A[i+1]), Vector(B_[i+1]); m = max(2, round((c-a).length/.42)); [N.rod(tuple(a.lerp(c, j/m)+Vector((0, -.16, 0))), tuple(b.lerp(d, j/m)), .012, 3, 'rail') for j in range(1, m)]; [N.rod(tuple(a.lerp(b, t)+Vector((0, -.22, 0))), tuple(c.lerp(d, t)+Vector((0, -.22, 0))), .012, 3, 'rail') for t in (.25, .5, .75)]
    ya = FDY(ZA)-.62; xs = run(-6.6, 9.8, 2.7); net([(x, ya, ZA-.25) for x in xs], [(x*1.02, ya-.3, ZA-2.15) for x in xs])
    for s in S_:
        p, q = (E(s, KZ-.9), KZ-.9), (E(s, ZA+.5), ZA+.5); l = math.dist(p, q); nx, nz = (q[1]-p[1])/l, (p[0]-q[0])/l; nx, nz = (abs(nx), -abs(nz)); m = 3; pts = [(lerp(p[0], q[0], i/m), lerp(p[1], q[1], i/m)) for i in range(m+1)]; net([(s*x, FDY(z)-.5, z) for x, z in pts], [(s*(x+1.35*nx), FDY(z)-.95, z+1.35*nz) for x, z in pts])
        for a, b in ((-100.6, -112.6), (113.2, 97.0)): zs = run(a, b, 3.2); net([(s*(E(s, z)+.08), FDY(z)-.5, z) for z in zs], [(s*(E(s, z)+1.1), FDY(z)-.95, z) for z in zs])
    W = P('Deck_Wings'); out.append(W)                                                      # the two pierced plates folded out of her deck's edge right aft
    for s, x1 in ((1, 19.3), (-1, 20.9)):
        x0 = E(s, -115.9)+.1; z0, z1 = -114.3, -117.5; n, m = 16, 8; y = 14.02; k = .3; X = [lerp(x0, x1, i/n) for i in range(n+1)]; Z = [lerp(z0, z1, j/m) for j in range(m+1)]; V = [(s*x, y, z) for x in X for z in Z]; fs = [(i*(m+1)+j, i*(m+1)+j+1, (i+1)*(m+1)+j+1, (i+1)*(m+1)+j) for i in range(n) for j in range(m)]; W.add(V, fs+[f[::-1] for f in fs], 'grey')
        [W.cube(.17, .012, .17, s*(X[i]+X[i+1])/2, y+.008, (Z[j]+Z[j+1])/2, 'dark') for i in range(n) for j in range(m)]; [W.cube(.17, .012, .17, s*(X[i]+X[i+1])/2, y-.008, (Z[j]+Z[j+1])/2, 'dark') for i in range(n) for j in range(m)]; W.tube([(s*x0, y, z0), (s*x1, y, z0), (s*x1, y, z1), (s*x0, y, z1)], .08, 7, 'rail', closed=True); [W.beam((s*x0, y-.1, lerp(z0, z1, t)), (s*x1, y-.06, lerp(z0, z1, t)), .07, .12, 'grey') for t in (.25, .5, .75)]


# ---- her hangars' sides -------------------------------------------------------------------------------------------------------------------------------------
def sidepanel(p, s, z0, z1, y0, y1, n=3, slats=True, mat='black'):
    "an opening in her side closed by a shutter: dark, framed, its slats fore and aft"
    c = [(s*(XW(s, z, y)+.03), y, z) for y, z in ((y0, z0), (y0, z1), (y1, z1), (y1, z0))]; p.add(c, [(0, 1, 2, 3), (3, 2, 1, 0)], mat); g = [(s*(abs(x)+.03), y, z) for x, y, z in c]; p.tube(g, .07, 6, 'rail', closed=True)
    if slats: m = max(3, round((y1-y0)/.2)); [p.beam(tuple(Vector(c[0]).lerp(Vector(c[3]), j/m)+Vector((s*.03, 0, 0))), tuple(Vector(c[1]).lerp(Vector(c[2]), j/m)+Vector((s*.03, 0, 0))), .05, .05, 'dark') for j in range(1, m)]
    [p.beam(tuple(Vector(c[0]).lerp(Vector(c[1]), i/n)+Vector((s*.05, 0, 0))), tuple(Vector(c[3]).lerp(Vector(c[2]), i/n)+Vector((s*.05, 0, 0))), .06, .06, 'dark') for i in range(1, n)]
def hangar(out):
    H = P('Hangar_Side'); H.crease = 26; out.append(H)
    for s in S_:
        q = WQ[s]; Z = []
        for (z0, x0), (z1, x1) in zip(q, q[1:]): m = max(1, round(abs(z0-z1)/3)); Z += [(lerp(z0, z1, i/m), lerp(x0, x1, i/m)) for i in range(m)]
        Z.append(q[-1]); B = [[(s*a, y, z) for a, y in wall_rows(s, z, x)] if x > .01 else [(0, sheer(z)-.08, z), (0, 11.75, z), (0, U(z)+.04, z)] for z, x in Z]; m = 3; H.add([v for c in B for v in c], [((i+1)*m+j, i*m+j, i*m+j+1, (i+1)*m+j+1)[::-s] for i in range(len(B)-1) for j in range(m-1)], 'grey')
        for y, a, b in ((10.9, 95, RF[0]+.1), (12.5, 95, RF[0]+.1), (12.9, RF[1]-.2, RA[s][0]+.1), (11.9, RF[0]-.1, RF[1]+.1), (11.9, RA[s][0]-.1, RA[s][1]+.1)): H.tube([(s*(XW(s, z, y)+.006), y, z) for z in run(a, b, 4)], .025, 4, 'grey')
        # fore: the shuttered air ports in round-cornered frames, scuttles under them
        for a, b in ((94.0, 92.0), (90.1, 88.2)): sidepanel(H, s, a, b, 12.35, 13.75, 2)
        for z, y in ((93.8, 11.3), (91.1, 11.3), (88.45, 11.3), (85.7, 11.3)): H.push(T(s*(WX(s, z)+.005), y, z) @ RY(s*pi/2)); H.port(0, 0, 0, 'z+', .18); H.pop()
        H.prism(sd([(WX(s, 84)-.05, 84.6), (13.1, 84.4), (13.1, 82.0), (WX(s, 82)-.05, 81.8)], s), 13.3, 13.42, 'grey'); [H.front([(s*(WX(s, z)-.03), 13.3), (s*12.9, 13.3), (s*(WX(s, z)-.03), 12.6)][::s], .07, z, mat='grey') for z in (84, 82.4)]
        # midships: the shuttered ports of her lower hangar, in her flared side
        for a, b in ((10.3, 7.6), (6.9, 4.1), (-9.6, -11.8), (-14.9, -17.05)):
            if s > 0: sidepanel(H, s, a, b, 9.92 if a > 0 else 10.32, 11.42, 2 if a > 0 else 1)
        for z, y in ((42.3, 11.23), (41.1, 11.23), (39.75, 11.24), (48.7, 12.4), (-1.0, 11.45), (-7.7, 11.45), (-6.0, 11.45), (-20.5, 11.4), (-22, 11.4), (-25.5, 11.4), (-28.2, 11.4), (-31.1, 11.4)) if s > 0 else ((42.3, 11.23), (41.1, 11.23), (24, 11.4), (-14, 11.4), (-17, 11.4), (-22, 11.4), (-25.5, 11.4), (-28.2, 11.4)): H.push(T(s*(XW(s, z, y)+.005), y, z) @ RY(s*(pi/2)) @ RX(-.16)); H.port(0, 0, 0, 'z+', .17); H.pop()
        for z, y in ((62.5, 11.9), (59.8, 11.9), (57.5, 11.9), (RA[s][0]-6.2, 11.6), (RA[s][1]+5, 11.6)): H.push(T(s*(WX(s, z)+.005), y, z) @ RY(s*pi/2)); H.port(0, 0, 0, 'z+', .17); H.pop()
        for z in (67.8, RA[s][0]-9.5): H.push(T(s*(WX(s, z)+.01), sheer(z)+.12, z) @ RY(s*pi/2)); H.door(0, 0, 0, 'z+', .85, 1.8); H.pop()
        # the long box under her deck's edge
        H.prism(sd([(XW(s, 29, 13)-.1, 33.0), (E(s, 29)+.45, 33.0), (E(s, 29)+.5, 24.9), (XW(s, 29, 13)-.1, 24.9)], s), 13.2, 13.72, 'rail') if s > 0 else None
        # aft: three great shuttered doors on to her after gallery
        for a, b in ((-84.1, -87.6), (-89.2, -92.7), (-94.6, -96.9)): sidepanel(H, s, a, b, PD+.14, 12.25, 2, True, 'dark')
        H.push(T(s*(WX(s, -80.6)+.06), 11.0, -80.6) @ RY(s*pi/2)); H.ring(.36, .09, 0, 0, 0, 'z', 20, 8, 'canvas'); H.pop(); H.box(1.0, .8, 1.6, s*11.8, PD+.45, -82.6, .06, 'rail'); H.box(.8, .8, 1.3, s*10.5, sheer(70)+.45, 69.8, .06, 'rail') if False else H.box(.8, .8, 1.3, s*10.5, GD+.42, 64.8, .06, 'rail')
    for x in (-6.5, -3.2, 3.2, 6.5): H.push(T(x, 0, lin(sorted((a, b) for b, a in TAIL[4:]))(abs(x))-.02) @ RY(pi)); H.port(0, 11.6, 0, 'z+', .18); H.pop()
    with H.at(T(0, 0, HB-.03) @ RY(pi)): [H.door(x, PD+.1, 0, 'z+', .85, 1.85) for x in (-4.4, 4.4)]
    for s in S_:                                                                    # on her hangar's round fore end: a hose on its reel, a float, a door, the balcony over them
        H.push(T(s*7.38, 10.55, 97.9) @ RY(s*1.3)); H.ring(.38, .09, 0, 0, .02, 'z', 20, 8, 'canvas'); H.pop(); H.push(T(s*6.05, 10.5, 101.7) @ RY(s*.9)); H.ring(.3, .1, 0, 0, .1, 'z', 18, 7, 'dark'); H.pop(); H.push(T(s*3.3, FC+.1, 104.02) @ RY(s*.42)); H.door(0, 0, .03, 'z+', .85, 1.8); H.pop()
        o = [(3.0, 105.9), (4.9, 104.5), (6.7, 102.8), (8.0, 99.6), (8.75, 96.4), (8.75, 95.7)]; i_ = [(8.0, 95.7), (7.8, 96.6), (7.25, 98), (6.75, 100), (5.8, 102), (4.2, 103.6), (2.8, 104.3)]; f = sd(o+i_, s); f = f if sum(u[0]*v[1]-v[0]*u[1] for u, v in zip(f, f[1:]+f[:1])) > 0 else f[::-1]; H.prism(f, 11.68, 11.816, 'grey', top=False); H.prism(f, 11.815, 11.82, 'deck', bottom=False); H.tube([(s*a, 11.75, b) for a, b in o], .07, 6, 'grey'); lines_on(H, [(s*(a-.04), b) for a, b in o], 11.82, h=1.0, wires=3, every=1.3); [H.beam((s*a, 11.7, b), (s*c, 10.9, d), .07, .1, 'grey') for (a, b), (c, d) in (((6.6, 102.7), (5.8, 101.9)), ((7.9, 99.6), (6.9, 99.5)), ((8.6, 96.5), (7.8, 96.5)))]


# ---- the walks along her side, her stages, her boat ---------------------------------------------------------------------------------------------------------------------
def walk(p, s, q, y, inner, ends=(1, 1), th=.14, rail=True, knees=True):
    "a railed walk outside her: q its outer edge from ahead aft (x outboard, z), y its floor or a height along her, inner(z) where it meets her"
    Y = y if callable(y) else (lambda z: y); xq = lin([(b, a) for a, b in q]); zs = uq({z for _, z in q}|set(run(q[-1][1], q[0][1], 1.6)))[::-1]; O = [(xq(z), Y(z), z) for z in zs]; I = [(min(inner(z), xq(z)-.02), Y(z), z) for z in zs]; n = len(zs)
    for a, b, c, d in zip(O, O[1:], I, I[1:]):
        V = [(s*x, yy, z) for x, yy, z in (a, b, d, c)]; V += [(x, yy-th, z) for x, yy, z in V]; f = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (2, 6, 7, 3)]; f = [k[::-1] for k in f] if s > 0 else f; p.add(V, f[:1], 'deck'); p.add(V, f[1:], 'grey')
    for k in (0, -1): V = [(s*O[k][0], O[k][1], O[k][2]), (s*I[k][0], I[k][1], I[k][2]), (s*I[k][0], I[k][1]-th, I[k][2]), (s*O[k][0], O[k][1]-th, O[k][2])]; p.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    p.tube([(s*x, yy-th/2, z) for x, yy, z in O], .05, 5, 'rail')
    if rail:
        r = ([(s*(I[0][0]+.12), zs[0])] if ends[0] else [])+[(s*(x-.05), z) for x, _, z in O]+([(s*(I[-1][0]+.12), zs[-1])] if ends[1] else []); lines_on(p, r, lambda x, z: Y(z), h=1.0, wires=3, every=1.5)
    if knees:
        for z in run(zs[0]-.5, zs[-1]+.5, 2.4): x0, x1 = min(inner(z), xq(z)-.05), xq(z)-.06; p.add([(s*x0, Y(z)-th, z), (s*x1, Y(z)-th, z), (s*x1, Y(z)-th-.12, z), (s*(x0+.02), Y(z)-th-.2-.5*(x1-x0), z)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
LT = [1.35, -5.45, -13.2, -20.45, -35.95, -42.75]; ST_ = [24.3, 17.3, -70.2, -76.6, -88.6, -95.2]
def walks(out):
    G = P('Walks'); G.crease = 30; out.append(G); hw = lambda s: (lambda z: XW(s, z, 11.7)-.05); hh = lambda y: (lambda z: L.half(z, y)-.05)
    for s in S_:
        walk(G, s, [(10.5, 95.5), (11.4, 91.5), (12.5, 86.4), (12.75, 84.6), (12.7, 81.0), (13.0, 79.0)], lin([(95.5, 9.72), (85.3, 9.72), (81.5, 10.5), (79, 10.5)]), lambda z: min(WX(s, z), L.edge(z))-.1, (1, 0))
        walk(G, s, [(13.9, 71.6), (14.6, 58.6)], 10.5, lambda z: L.edge(z)-.15, (0, 0)); walk(G, s, [(15.4, 53.0), (15.3, 47.9), (15.45, 45.3), (15.6, 37.6)], lin([(53, 10.5), (47.9, 10.5), (45.3, 9.7), (37.6, 9.7)]), lambda z: L.edge(z)-.1, (0, 0))
        walk(G, s, [(13.25, 74.8), (13.75, 68), (14.5, 58), (14.75, 51.0)], 7.0, hh(6.95)); G.stairs((s*13.3, 7.0, 74.2), (s*12.5, 10.45, 79.3), .6) if False else G.stairs((s*14.2, 7.02, 51.9), (s*14.9, 10.5, 49.2), .6)
        walk(G, s, [(9.9, 86.8), (10.3, 84.6), (10.4, 81.2)], 4.75, hh(4.7), (1, 0)); G.stairs((s*10.55, .5, 78.9), (s*10.0, 4.75, 81.5), .7)
        if s > 0:
            walk(G, s, [(17.1, 42.3), (17.3, 37.0)], 12.15, hw(s), (1, 0)); walk(G, s, [(17.35, 31.4), (17.4, 23.3)], 12.25, hw(s), (0, 0)); walk(G, s, [(17.4, 23.3), (17.45, 22.2), (17.6, 13.4)], lin([(23.3, 12.25), (22.2, 12.85), (13.4, 12.85)]), hw(s), (0, 0)); walk(G, s, [(17.6, 10.8), (17.65, 4.3)], 12.2, hw(s), (0, 0))
            for a, b in ((-1.5, -2.6), (-8.3, -10.3), (-16.1, -17.6), (-23.3, -24.9), (-27.2, -28.9), (-31.2, -33.1), (-38.8, -40.0), (-45.6, -47.0)): walk(G, s, [(17.55, a), (17.55, b)], 12.05, hw(s), (0, 0))
            walk(G, s, [(16.6, 31.0), (16.95, 29), (16.95, 14.3)], 9.6, lambda z: L.edge(z)-.1); walk(G, s, [(16.5, 13.0), (16.55, 2.4)], 8.2, hh(8.15), (0, 1)); G.stairs((16.15, 8.2, 12.6), (16.4, 9.62, 14.4), .6); walk(G, s, [(16.6, .7), (16.6, -22.6)], 9.5, lambda z: L.edge(z)-.1)
            for a, b in ((46.5, 40.2), (10.5, 3.9), (-2.2, -4.4), (-9.6, -11.8), (-22.1, -24.4), (-28.4, -30.6)): walk(G, s, [(17.45, a), (17.45, b)], 13.5, lambda z: XW(s, z, 13.4)-.05)
        else:
            walk(G, s, [(17.3, 42.5), (17.4, 27.2)], 12.05, hw(s), (1, 0)); walk(G, s, [(17.3, -7.5), (17.0, -35.5)], 12.05, hw(s), (1, 0)); walk(G, s, [(16.6, -6.6), (16.3, -33.0)], 9.5, lambda z: L.edge(z)-.1); walk(G, s, [(16.5, 37.4), (16.7, 18.2)], 9.6, lambda z: L.edge(z)-.1, (0, 1))
            for a, b in ((-10.2, -14.0), (-21, -25)): walk(G, s, [(16.9, a), (16.8, b)], 13.5, lambda z: XW(s, z, 13.4)-.05)
        # aft: between her guns, the gallery before her hangar's doors, the one under it, the stage high over them
        a, b = RA[s]; walk(G, s, [(16.0, a-1.2), (16.1, a-4.6)], 10.0, lambda z: L.edge(z)-.15, (1, 0)) if s > 0 else None; zc = (HA[s][2][1]+HA[s][3][1])/2; walk(G, s, [(16.3, zc+4.0), (16.3, zc-4.0)], 10.0, lambda z: L.edge(z)-.15, (0, 0))
        q = [(14.45, -82.7), (14.55, -86), (14.75, -90.7), (14.5, -96.0), (14.3, -97.4), (13.6, -98.5), (12.4, -98.9)]; walk(G, s, q, 9.4, lambda z: min(WX(s, z), L.edge(max(z, -97.9)))-.1, (1, 1)); walk(G, s, [(13.75, -82.1), (14.4, -87.9), (14.4, -93.2)], 6.75, hh(6.7)); G.stairs((s*13.9, 6.76, -82.9), (s*14.0, 9.42, -81.0), .7) if s > 0 else None
        walk(G, s, [(14.3, -74.0), (14.2, -81.8)], 6.05, hh(6.0), (1, 1)) if s > 0 else None; walk(G, s, [(15.5, -96.8), (15.5, -103.4)], 13.35, lambda z: E(s, z)-.1, (1, 1), knees=False); G.stairs((s*10.6, QD+.02, -101.6), (s*11.6, 9.42, -99.0), .7)
        [G.beam((s*(E(s, z)-.1), 13.6, z), (s*15.4, 13.28, z), .07, .1, 'rail') for z in (-97.4, -100.1, -102.8)]
        o = [(13.6, -61.9 if s > 0 else -47.2), (16.3, -62.3 if s > 0 else -47.6), (17.2, -63.4 if s > 0 else -48.0), (17.2, -66.4 if s > 0 else -50.0), (16.3, -67.9 if s > 0 else -50.6), (13.6, -68.2 if s > 0 else -50.9)]; G.prism(sd(o[::-1], s) if s < 0 else sd(o, s)[::-1], 12.0, 12.12, 'grey'); plate_(G, sd(o, s), 12.0, 13.25, th=.06); G.tube(at_(sd(o, s), 13.25), .05, 6, 'grey')                                              # the tray of plate between them
        for z in (o[1][1]-.9, o[-2][1]+.9): G.beam((s*(WX(s, z)-.05), 12.0, z), (s*16.6, 12.0, z), .12, .2, 'grey'); G.beam((s*(WX(s, z)-.05), 10.9, z), (s*15.0, 11.95, z), .1, .14, 'grey')
    B = P('Side_Boats'); out.append(B); boat(B, 18.35, 9.75, 18.7, 8.9, 2.2, 1.15, 0); [davit_r(B, 1, 17.0, 9.62, z, 3.95, 1.55, .1) for z in (22.1, 15.2)]; [B.rod((18.45, 13.4, z), (18.35, 10.55, 18.7+(z-18.7)*.98), .02, 4, 'rail') for z in (22.1, 15.2)]; [B.beam((16.6, 9.5, z), (18.9, 9.62, z), .12, .16, 'grey') for z in (20.9, 16.5)]; [B.box(1.5, .16, .22, 18.35, 9.78, z, .02, 'grey') for z in (20.9, 16.5)]


# ---- the tubs of her 25 mm, her directors --------------------------------------------------------------------------------------------------------------------------------
def tubs25(out):
    C = P('Light_Tubs'); C.crease = 32; out.append(C)
    for s in S_:
        for z in (LT if s > 0 else ST_):
            x0 = 17.0 if s > 0 else E(s, z)+1.0; a, b = 2.65, 2.15; yf, yr = 12.0, 13.28; xi = XW(s, z, 12)-.15 if not (s < 0 and z < -81.4) else 11.0; q = [(xi, z+a*.98), (x0-.6, z+a)]+[(x0+b*math.sin(t), z+a*math.cos(t)) for t in [pi*i/16 for i in range(1, 16)]]+[(x0-.6, z-a), (xi, z-a*.98)]; o = sd(q, s); r = o if sum(u[0]*v[1]-v[0]*u[1] for u, v in zip(o, o[1:]+o[:1])) > 0 else o[::-1]
            C.prism(r, yf-.16, yf-.02, 'grey', top=False); C.prism(r, yf-.021, yf, 'deck', bottom=False); w = sd(q[1:-1], s); plate_(C, w, yf-.16, yr, th=.05); C.tube(at_(w, yr), .055, 6, 'grey'); C.tube(at_(w, yf-.12), .05, 6, 'grey'); [C.beam((s*(x+.03), yf-.1, v), (s*(x+.03), yr-.02, v), .05, .07, 'grey') for x, v in q[2:-2:2]]
            C.lathe([(1.15, 0), (1.15, .03), (0, .03)], s*(x0+.1), yf, z, 'y', 32, 'grey'); ft = 5.95; k = .7 if z > -30 else .2; strut(C, (s*(x0+.35), yf-.1, z), (s*(L.half(z+k, ft)-.1), ft, z+k), .4); C.lathe([(.95, 0), (.5, -.55), (.4, -.6)], s*(x0+.3), yf-.15, z, 'y', 24, 'grey'); C.ring(.5, .07, s*L.half(z+k, ft), ft+.05, z+k, 'x', 20, 6, 'grey')
    def dtub(s, z, x, r, yf, yr, foot, yaw=0.0):
        "a round tub with a director in it, on a leaning post"
        C.lathe([(r*.72, 0), (r*.95, .1), (r, .2), (r, yr-yf), (r-.06, yr-yf), (r-.06, .22), (0, .21)], s*x, yf, z, 'y', 36, 'grey'); C.ring(r-.03, .045, s*x, yr, z, 'y', 36, 6, 'grey'); sight(C, s*x, yf+.2, z, yaw+s*pi/2, r*.72, .35, 1.35, r*.9) if False else None
        with C.at(T(s*x, yf+.2, z) @ RY(s*pi/2)): C.lathe([(r*.74, 0), (r*.74, .95), (r*.7, 1.0)], ax='y', seg=30, mat='grey'); n = 24; R = [[(r*.74*math.cos(t), y+max(0, -math.sin(t))*k, r*.74*math.sin(t)) for t in [2*pi*i/n for i in range(n)]] for y, k in ((.95, 0), (1.05, .95))]; C.loft(R, 'grey'); C.box(.3, .1, .8, .15, 1.72, -.1, .03, 'dark', rx=-.55) if False else None; C.cube(.36, .5, .06, .1, .98, r*.7, 'dark'); C.cube(.3, .05, r*1.0, .12, 1.56, -.05, 'dark') if False else None
        C.beam((s*(x-r*.6), yf+.06, z), (s*(XW(s, z, yf)-.1), yf+.06, z), .5, .2, 'grey'); strut(C, (s*x, yf+.02, z), foot, .3)
    dtub(1, 12.1, 17.55, 1.25, 12.05, 13.2, (L.half(12.15, 9.4)+.1, 9.5, 12.15)); [dtub(1, z, 17.35, 1.15, 12.0, 13.25, (L.half(z-.3, 8.3)-.05, 8.3, z-.3)) for z in (-26.05, -30.05)]; [dtub(-1, z, E(-1, z)+1.55, 1.15, 12.0, 13.25, (-(L.half(z-.3, 8.0)-.05), 8.0, z-.3)) for z in (-82.6,)]
    D = P('Side_Directors'); D.crease = 30; out.append(D)
    # to port, her main one: a chamber with windows on her side, the drum out of its roof
    q = [(14.0, 37.9), (15.2, 37.55), (16.9, 36.7), (17.9, 35.3), (18.3, 33.6), (18.0, 32.5), (17.1, 31.6), (15.9, 31.0), (14.0, 30.8)]; D.prism(ring_([(-x, z) for x, z in q]), 9.1, 11.15, 'grey'); [D.tube(at_(q, y), .06, 6, 'grey') for y in (9.16, 11.12)]; k = [(lerp(16.0, x, .72), lerp(34.3, z, .72)) for x, z in q]; D.loft([[(x, y, z) for x, z in (g if g[0][1] < g[-1][1] else g[::-1])] for y, g in ((11.15, q), (11.3, k))], 'grey')
    for (a, b), n in (((q[2], q[3]), 2), ((q[4], q[5]), 2), ((q[5], q[6]), 2), ((q[3], q[4]), 0)):
        for i in range(n): u, v = (i+.14)/n, (i+.86)/n; V = [(lerp(a[0], b[0], t)*1.0, y, lerp(a[1], b[1], t)) for t, y in ((u, 9.6), (v, 9.6), (v, 10.45), (u, 10.45))]; V = [tuple(Vector(w)+Vector((w[0]-16, 0, w[2]-34.2)).normalized()*.03) for w in V]; D.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], 'glass'); D.tube(V, .035, 5, 'rail', closed=True)
    D.lathe([(1.45, 0), (1.45, 1.55), (1.5, 1.6), (1.5, 1.75), (1.4, 1.8)], 17.3, 10.2, 33.75, 'y', 44, 'grey'); sight(D, 17.3, 11.95, 33.75, pi/2+.1, 1.42, .1, 2.0, 2.45); R = [[(lerp(14.0, x, t)-.0, y, lerp(33.9, z, t)) for x, z in q] for y, t in ((7.1, .12), (9.12, .96))]; D.loft([r if r[0][2] < r[-1][2] else r[::-1] for r in R], 'grey')
    # the two half-round boxes her wireless masts are worked from, abreast her after guns
    for s, z, x1 in ((1, -48.0, 17.7), (1, -79.5, 15.9), (-1, -33.9, 17.5), (-1, -64.0, 16.3)):
        xi = min(WX(s, z+1.5), WX(s, z-1.5), L.edge(z))-.2; q = [(xi, z+1.55), (x1-1.2, z+1.55), (x1-.35, z+1.1), (x1, z+.3), (x1, z-.6), (x1-.45, z-1.35), (x1-1.3, z-1.7), (xi, z-1.7)]; o = ring_([(-s*x, v) for x, v in q]); D.prism(o, 8.9, 12.2, 'grey'); D.prism(o, 12.2, 12.21, 'deck', bottom=False); R = [[(s*lerp(xi, x, t), y, lerp(z, v, .4+.6*t)) for x, v in q] for y, t in ((7.4, .2), (8.92, 1))]; D.loft(R if s < 0 else [r[::-1] for r in R], 'grey'); D.tube(at_(o, 12.18), .05, 6, 'grey', closed=True); lines_on(D, [(s*(x-.06), v) for x, v in q[1:-1]], 12.21, h=1.0, wires=3, every=1.1)
    # her forward mounts' and deck tubs: screens of plate on the flight deck's starboard edge
    for x, z in ONFD: D.lathe([(1.8, 0), (1.8, 1.02), (1.75, 1.02), (1.75, .05), (0, .05)], x, FD, z, 'y', 48, 'grey'); D.ring(1.775, .05, x, FD+1.02, z, 'y', 48, 6, 'grey'); [D.beam((x+1.82*math.cos(t), FD, z+1.82*math.sin(t)), (x+1.82*math.cos(t), FD+1.0, z+1.82*math.sin(t)), .05, .06, 'grey') for t in [2*pi*i/12 for i in range(12)]]
ONFD = [(-13.05, 54.0), (-14.4, 19.9)]


# ---- the tubs of her 12.7 cm ------------------------------------------------------------------------------------------------------------------------------------
HY = 10.5; HA = {1: [(13.35, 75.2), (15.1, 54.9), (16.0, -57.7), (15.9, -73.1)], -1: [(13.35, 75.2), (15.1, 57.6), (15.8, -42.4), (15.5, -55.6)]}
def hy(i): return HY if i < 2 else 10.0
def cage(C, s, x, y, z, e):
    "the bent pipes that keep a gun from firing into her own deck: a post on the tub's rim at the end e, an arch over the house, its struts to the deck's edge"
    k = y+.95; h = 2.35; a = x+1.05 if x+1.05 > 16 else x+1.35; q = [(x+1.45, k, z+e*2.3), (x+1.75, y+3.1 if y < 10.2 else y+2.75, z+e*3.15), (a-.1, 14.35, z+e*2.3), (a, 14.5, z-e*1.15)]; q[0] = (x+1.5, k-.1, z+e*1.55); q[1] = (x+1.5, 13.35, z+e*1.55+e*1.2)
    D = lambda v, dz: (E(s, v+dz)+.05, FD-.35, v+dz); C.tube([(s*u, v, w) for u, v, w in q], .085, 8, 'grey'); C.tube([(s*q[3][0], q[3][1], q[3][2]), (s*D(q[3][2], -e*.9)[0], FD-.35, q[3][2]-e*.9)], .075, 8, 'grey'); C.tube([(s*q[2][0], q[2][1], q[2][2]), (s*D(q[2][2], e*.3)[0], FD-.35, q[2][2]+e*.3)], .075, 8, 'grey')
def tubs(out):
    C = P('High_Angle_Tubs'); C.crease = 34; out.append(C)
    for s in S_:
        for i, (x, z) in enumerate(HA[s]):
            y = hy(i); w = lambda q: L.edge(q)-.2; q = [(w(z+3.0), z+3.25), (x-.3, z+3.25), (x+.95, z+2.55), (x+1.6, z+1.2), (x+1.65, z-.9), (x+1.15, z-2.2), (x-.1, z-3.2), (w(z-3), z-3.3)]
            o = [(max(u, w(v)), v) for u, v in q]; f = sd(o, s); ins = [(w(v)-.3, v) for v in run(q[-1][1], q[0][1], 2)]; fl = sd(o+ins, s); C.prism(fl, y-.2, y-.02, 'grey', top=False); C.prism(fl, y-.021, y, 'deck', bottom=False); plate_(C, f, y-.3, y+.95, th=.06); C.tube(at_(f, y+.95), .06, 6, 'grey'); C.tube(at_(f, y-.26), .06, 6, 'grey'); [C.beam((s*(u+.03), y-.26, v), (s*(u+.03), y+.93, v), .05, .08, 'grey') for u, v in [(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for a, b in zip(o, o[1:]) for t in (0, .5)][1:]]
            [C.beam((s*(L.edge(v)-.3), y-.35, v), (s*(x+1.3), y-.3, v), .1, .24, 'grey') for v in (z-2, z, z+2)]
            if i < 2:                                                                # forward a swept foot of plate that grows out of her flare
                R = []
                for t in run(0, 1, .1): yy = lerp(6.95, y-.22, t); a = lerp(.7, 2.6, t**.75); b = lerp(.05, 1, t**.8); xi = L.half(z-.2, yy); R.append([(s*(xi-.25+(x+1.1-xi+.25)*b*max(0, math.sin(c))**.7), yy, z-.2+a*math.cos(c)) for c in [pi*j/20 for j in range(21)]])
                C.loft(R if s > 0 else [r[::-1] for r in R], 'grey')
            else:                                                                    # aft a round post on a cup that grows out of her side
                yt, yb = 7.2, 5.0; R = []; hx = x-.35-L.half(z, yt)+1.45
                for t in run(0, 1, .1): yy = lerp(yb, yt, t); a, b = lerp(.35, 1.85, t**.8), lerp(.1, hx, t**.72); xi = L.half(z, yy); R.append([(s*(xi-.25+max(0, b+.25)*math.sin(c)), yy, z+a*math.cos(c)) for c in [pi*j/20 for j in range(21)]])
                C.loft(R if s > 0 else [r[::-1] for r in R], 'grey'); C.tube(R[-1], .06, 6, 'grey'); C.lathe([(1.42, 0), (1.3, .25), (1.05, .8), (.98, y-yt-.7), (1.05, y-yt-.5), (1.75, y-yt-.24), (0, y-yt-.2)], s*(x-.35), yt, z, 'y', 36, 'grey')
            C.lathe([(2.1, 0), (2.1, .03), (0, .03)], s*x, y, z, 'y', 44, 'grey')
            if not (s < 0 and i > 1): cage(C, s, x, y, z, 1 if i > 1 else -1)


# ---- her two funnels, turned out of her starboard side and down -------------------------------------------------------------------------------------------------------------
def funnels(out):
    A = P('Funnels'); A.crease = 34; out.append(A)
    for zc, hl in ((9.3, 4.7), (-1.1, 4.4)):
        path = [(13.0, 8.7), (14.9, 9.6), (16.6, 10.9), (18.0, 11.7), (19.4, 11.85), (20.9, 11.2), (22.0, 9.9), (22.7, 8.2), (23.1, 6.6)]; P2 = smooth(path, 4); hw = 1.5; R = []; m = len(P2); N_ = []
        for i, (x, y) in enumerate(P2):
            a, b = P2[max(0, i-1)], P2[min(m-1, i+1)]; tx, ty = b[0]-a[0], b[1]-a[1]; l = math.hypot(tx, ty); nx, ny = -ty/l, tx/l; N_.append((nx, ny)); k = lerp(.95, 1, min(1, i/12)); c = .85
            sec = [(hw, hl-c), (hw*.82, hl-.3), (hw*.35, hl), (-hw*.55, hl), (-hw, hl-.5), (-hw, -hl+.5), (-hw*.55, -hl), (hw*.35, -hl), (hw*.82, -hl+.3), (hw, -hl+c)]; R.append([(-(x+nx*u*k), y+ny*u*k, zc+v*k) for u, v in sec])
        A.loft(R, 'grey', caps=False); e, d = P2[-1], (P2[-1][0]-P2[-2][0], P2[-1][1]-P2[-2][1]); l = math.hypot(*d); d = (d[0]/l, d[1]/l); g = lambda t, k: [(q[0]-d[0]*t+(-e[0]-q[0])*(1-k), q[1]+d[1]*t+(e[1]-q[1])*(1-k), zc+(q[2]-zc)*k) for q in R[-1]]
        M = [g(-.02, 1.04), g(.3, 1.05), g(.45, 1.0), g(.45, .9), g(-.6, .88), g(-1.7, .86)]; A.loft(M, 'black', caps=False); A.add(M[-1], [tuple(range(10)), tuple(range(10))[::-1]], 'black'); A.tube(M[2], .07, 6, 'black', closed=True)
        nx, ny = N_[-1]
        for z in run(zc-hl+.9, zc+hl-.9, 1.05): A.beam((-(e[0]+d[0]*.1+nx*1.25), e[1]+d[1]*.1+ny*1.25, z), (-(e[0]+d[0]*.1-nx*1.25), e[1]+d[1]*.1-ny*1.25, z), .05, .2, 'dark')
        for i in (6, 11, 16, 21, 26): A.tube(R[i], .05, 5, 'grey', closed=True)
        for z in (zc-hl*.62, zc, zc+hl*.62): A.tube([(-(x+nx*(hw+.01)), y+ny*(hw+.01), z) for (x, y), (nx, ny) in zip(P2, N_)], .04, 5, 'grey')
        for z in (zc-hl*.72, zc, zc+hl*.72): hx = L.half(z, 6.2); A.front([(-(hx-.1), 6.0), (-(hx-.1), 9.3), (-16.6, 9.5), (-20.6, 9.6), (-20.4, 9.1)][::-1], .12, z, mat='grey')
        A.prism([(-15.95, zc-hl-.35), (-14.2, zc-hl-.35), (-14.2, zc+hl+.35), (-15.95, zc+hl+.35)], 8.0, 11.3, 'grey')
        for x in (17.2,): A.tube([(-x, 13.15, zc-hl+.4), (-x, 13.15, zc+hl-.4)], .05, 6, 'rail') if False else None


# ---- her wireless masts let down level, the wires between them, the lamps on booms along her deck's edge ------------------------------------------------------------------------
def masts(out):
    M_ = P('Wireless_Masts'); out.append(M_); W = P('Edge_Lamps'); out.append(W)
    for s, zz in ((1, ((-47.6, 18.0, 12.6), (-79.6, 15.6, 12.6))), (-1, ((-33.4, 17.6, 12.9), (-63.7, 16.2, 12.9)))):
        Q = []
        for z, x0, y0 in zz:
            x1 = 28.2; y1 = 17.3; f = lambda t, a=0, b=0: (s*lerp(x0, x1, t), lerp(y0, y1, t)+b, z+a); n = 11; L0 = lambda t, i: f(t, (-1, 1, 1, -1)[i]*lerp(.52, .24, t/.62), (-1, -1, 1, 1)[i]*lerp(.52, .24, t/.62)); T_ = .62
            for i in range(4): M_.tube([L0(0, i), L0(T_, i)], .065, 6, 'grey')
            for k in range(n):
                a, b = T_*k/n, T_*(k+1)/n
                for i in range(4): j = (i+1) % 4; M_.rod(L0(b, i), L0(b, j), .032, 4, 'grey'); M_.rod(L0(a, i if k % 2 else j), L0(b, j if k % 2 else i), .032, 4, 'grey')
            M_.tube([f(T_-.05), f(.8), f(1)], .09, 8, 'grey'); M_.box(1.3, 1.1, 1.5, s*(x0-.1), y0-.05, z, .08, 'grey'); r = 1.15; c = f(.36); q = [(c[0]-s*.4*r, c[1]+r, z), (c[0], c[1], z+r), (c[0]+s*.4*r, c[1]-r, z), (c[0], c[1], z-r)]; M_.tube(q, .05, 6, 'grey', closed=True); [M_.rod(v, c, .04, 5, 'grey') for v in q]; [M_.rod(v, f(.93), .016, 4, 'rail') for v in q]; [M_.rod(v, f(.08), .016, 4, 'rail') for v in q]
            a, b = f(.9, -1.3), f(.9, 1.3); M_.tube([a, b], .05, 6, 'grey'); Q.append((a, b, f(1))); [W.rod(v, (s*(E(s, z+e)+.1), FD-.3, z+e), .016, 3, 'rail') for v, e in ((a, -11), (b, 11))]
        for u, v in zip(Q[0], Q[1]): W.rod(u, v, .018, 3, 'rail')
    for z in (4.2, -8.3, -16.5, -24.7, -32.4, -39.4, -52.9, -61.9, -69.0): h = (20.4, 15.7, z); W.tube([(E(1, z)+.1, FD-.4, z+1.0), h], .05, 6, 'rail'); W.tube([h, (17.5, 12.1, z-.2) if not -76.5 < z < -51 else (16.3, 10.05, z)], .04, 5, 'rail'); W.lathe([(.05, 0), (.16, .05), (.16, .22), (0, .26)], *h, 'y', 12, 'rail')


# ---- her forecastle, the gun platform at her deck's fore end, the pillars ------------------------------------------------------------------------------------------------------
BY = 11.9; BOW = [(4.0, 118.0), (-4.0, 118.0)]
def forecastle(out):
    F = P('Forecastle'); F.crease = 34; out.append(F); u = lambda x, z: L.deck(x, z)
    F.tube([(0, y, L.stem(y)+.02) for y in (-5.5, -3, -1, 1, 3, 4.6, 6.2, 7.8, 9.0)], .1, 8, 'hull'); zc = L.stem(8.9)+.34; F.push(T(0, 9.15, zc) @ RX(.55)); F.lathe([(.62, -.25), (.62, .05), (.5, .09), (.2, .12), (0, .13)], ax='z', seg=32, mat='brass'); [F.beam((.24*math.cos(a), .24*math.sin(a), .1), (.56*math.cos(a), .56*math.sin(a), .07), .085, .03, 'brass') for a in [2*pi*i/16 for i in range(16)]]; F.pop()
    F.tube([(0, 10.9, 128.1), (0, 15.76, 128.6)], .055, 8, 'rail'); [F.rod((0, 12.3, 128.25), (e*1.3, 10.35, 126.9), .025, 5, 'rail') for e in S_]; F.beam((0, 10.95, 128.0), (0, 11.0, 129.3), .2, .16, 'rail'); F.lathe([(.2, 0), (.2, .3), (0, .34)], 0, 11.0, 129.2, 'y', 12, 'rail')
    o = [(6.3, 104.0), (5.4, 106.0), (5.4, 110.0), (5.5, 113.4), (5.85, 114.8), (6.05, 116.4), (5.95, 118.0), (5.6, 119.1), (4.9, 119.75), (3.9, 119.95), (2.7, 119.6), (1.8, 118.9), (1.35, 118.1), (1.2, 117.2)]; f = o+[(-x, z) for x, z in o[::-1]]; f = f if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(f, f[1:]+f[:1])) > 0 else f[::-1]; F.prism(f, BY-.2, BY-.004, 'grey', top=False); F.prism(f, BY-.005, BY, 'deck', bottom=False)
    for s in S_:
        q = [(s*x, z) for x, z in o[1:]]; plate_(F, q, BY-.2, BY+1.0, th=.05); F.tube(at_(q, BY+1.0), .055, 6, 'grey'); F.tube(at_(q, BY-.16), .055, 6, 'grey'); [F.beam((s*(abs(x)+.03), BY-.16, z), (s*(abs(x)+.03), BY+.97, z), .05, .07, 'grey') for x, z in [(s*5.42, v) for v in run(107, 112.5, 1.8)]+[(s*6.07, 116.4), (s*5.6, 119.1)]]
        F.lathe([(1.2, 0), (1.2, .03), (0, .03)], s*4.0, BY, 118.0, 'y', 32, 'grey'); winged(F, s*3.7, BY, 112.0, s*1.3, 1.1); [F.box(.55, .8, .4, s*(3.9-i*.7), BY+.42, 111.0, .03, 'rail') for i in (0, 1)]
    [F.beam((-5.3, BY-.35, z), (5.3, BY-.35, z), .12, .3, 'grey') for z in (106.5, 108.8, 111, 113.2, 115.4, 117.2)]; [F.beam((x, BY-.35, 104.6), (x, BY-.35, 117.6), .1, .26, 'grey') for x in (-4.0, 0, 4.0)]
    yd = 11.5; zd = 119.5; F.lathe([(0, -.3), (.35, -.3), (1.05, 0), (1.12, .08), (1.12, .68), (1.18, .72), (1.18, .84), (1.1, .88)], 0, yd, zd, 'y', 44, 'grey'); n = 40; R = [[(1.08*math.cos(t), yd+.86+y+k*(1-math.sin(t))*.5, zd+1.08*math.sin(t)) for t in [2*pi*i/n for i in range(n)]] for y, k in ((0, 0), (.3, 1.15))]; F.loft(R, 'grey')
    for e in (-.5, -.17, .17, .5): F.beam((e, yd+1.2, zd+.98), (e, yd+2.28, zd-.95), .1, .2, 'grey')
    F.cube(.24, .3, .05, -.33, yd+1.0, zd+1.04, 'black') if False else None; F.prism([(-1.15, 117.2), (1.15, 117.2), (1.15, 118.7), (-1.15, 118.7)], yd-.3, yd-.06, 'grey')
    for x, z, yt, r in ((0, 119.5, yd-.28, .24), (4.2, 117.7, BY-.2, .34), (-4.2, 117.7, BY-.2, .34)): F.lathe([(r+.25, 0), (r+.25, .06), (r, .14), (r, yt-u(x, z)+.03), (0, yt-u(x, z)+.03)], x, u(x, z)-.01, z, 'y', 24, 'grey')
    for s in S_:
        for (x0, z0), (x1, z1), a in (((6.15, 113.4), (6.45, 113.4), .62), ((8.35, 105.3), (9.6, 105.25), .7)): h = u(x0, z0); pillar_(F, (s*x0, h-.02, z0), (s*x1, U(0)-.05, z1), a*.72, a, a*.95, a*1.25, 24, .3); F.box(a*2.4, .1, a*2.9, s*x0, h+.03, z0, .03, 'grey'); [F.beam((s*(x0+a*.72+.02), h, z0+e*a*.5), (s*(x1+a*.95+.02), U(0)-.1, z1+e*a*.6), .05, .08, 'grey') for e in (-1, 0, 1)]
        F.beam((s*5.3, BY-.35, 113.4), (s*6.1, BY-.3, 113.4), .14, .3, 'grey'); F.beam((s*5.3, BY-.35, 106), (s*8.4, BY-.3, 105.95), .14, .3, 'grey'); F.stairs((s*5.3, u(5, 101.9)+.02, 103.6+3.4), (s*5.35, 11.82, 104.6), .75) if False else None
        rl = [126.9, 126.0, 124.6]; lines_on(F, [(s*(L.edge(z)-.12), z) for z in run(125.9, 122.3, 1.8)], lambda x, z: sheer(z), h=1.05, wires=3, every=1.6); lines_on(F, [(s*(L.edge(z)-.12), z) for z in run(121.1, 96.2, 2.0)], lambda x, z: sheer(z), h=1.05, wires=3, every=1.9); F.tube([(s*(L.edge(z)+.015), sheer(z)-.01, z) for z in [128.6, 128, 127.3, 126.4]+run(125.4, 82, 1.8)], .06, 6, 'grey')
        q = [(s*(L.edge(z)+.02), z) for z in (128.5, 127.9, 127.2, 126.3, 125.4)]; lean(F, q, [sheer(z)-.1 for _, z in q], [(x*1.03, z) for x, z in q], [sheer(z)+h for (_, z), h in zip(q, (.15, .42, .48, .4, .05))], .08); F.tube([(x*1.03, sheer(z)+h, z) for (x, z), h in zip(q, (.15, .42, .48, .4, .05))], .09, 7, 'rail')
        [F.lathe([(.15, 0), (.13, .06), (.13, h), (.19, h+.03), (.19, h+.14), (0, h+.16)], s*(L.edge(z)-.75), u(2, z), z, 'y', 14, 'grey') for z, h in ((126.75, .7), (126.4, .8), (125.95, 1.15), (125.55, 1.25))]; F.tube([(s*.9, u(1, 127.2), 127.2), (s*.95, u(1, 127.2)+.55, 127.25), (s*1.25, u(1, 127.2)+.7, 127.5)], .2, 9, 'rail'); bitts_(F, s*6.4, u(6.4, 109.6), 109.6, s*.14); winch(F, s*2.1, u(2.1, 106.9), 106.9); [F.lathe([(.14, 0), (.1, .1), (.07, .8), (.32, .86), (.34, .95), (0, 1.0)], s*x, u(x, z), z, 'y', 16, 'rail') for x, z in ((6.5, 108.2), (7.2, 104.5+2.9))]; F.box(.9, .6, 1.6, s*5.7, u(5.7, 110.9)+.28, 110.9, .06, 'rail'); F.lathe([(.55, 0), (.5, .12), (.36, .3), (.2, .34), (0, .35)], s*4.9, u(4.9, 112), 112.0, 'y', 20, 'rail')
        pz = [(s*3.0, 119.3), (s*2.5, 114.0), (s*2.3, 108.4)]
        for a, b in zip(pz, pz[1:]):
            n = round(math.dist(a, b)/.42)
            for i in range(n): t = (i+.5)/n; x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); F.ring(.15, .05, x, u(x, z)+.08, z, 'y' if i % 2 else 'x', 10, 5, 'dark')
        with F.at(T(s*8.15, u(8.1, 99.9), 99.9)): F.lathe([(0, -.55), (.62, -.55), (.62, -.5), (.36, -.5), (.44, -.45), (.44, .45), (.36, .5), (.62, .5), (.62, .55), (0, .55)], 0, .82, 0, 'z', 22, 'canvas'); [F.beam((e*.45, 0, d), (0, .82, d), .08, .08, 'dark') for e in S_ for d in (-.62, .62)]                                     # a hawser on its reel
        for z in (98.6, 97.9): q = [(s*(L.edge(z+d)+.02), z+d) for d in (.4, 0, -.4)]; F.tube([(x, sheer(z)+.14, z_) for x, z_ in q], .14, 8, 'rail')
        v, za = 7.0, 119.3; a = math.atan2(-(L.half(za+.5, v)-L.half(za-.5, v)), 1.0); b = math.atan2(L.half(za, v+.4)-L.half(za, v-.4), .8)
        with F.at(T(s*(L.half(za, v)+.05), v, za) @ RY(s*(pi/2-a) if s > 0 else -(pi/2-a)) @ RX(b)): F.cube(.8, .7, .04, 0, .5, -.03, 'black'); F.beam((0, .6, .16), (0, -1.3, .16), .26, .24, 'dark'); [F.tube([(0, -1.35, .18), (e*.62, -1.05, .2), (e*1.05, -.2, .16)], .15, 8, 'dark') for e in S_]; F.beam((-.7, .5, .12), (.7, .5, .12), .16, .16, 'dark')
    # the cable that guards her from magnetic mines, clamped to her side from stem to stern
    K = [(127.0, 9.6), (121.4, 9.35), (118.0, 8.75), (116.3, 8.25), (107.8, 8.25), (105.0, 7.6), (95.5, 7.57), (85, 7.62), (82.6, 7.3), (78.2, 5.9), (76.4, 5.62), (49, 5.6), (20, 5.6), (-30, 5.6), (-34, 5.35), (-83.5, 5.45), (-88, 5.0), (-98, 4.25), (-112, 4.2), (-121, 4.3), (-123.0, 4.7), (-125.4, 5.8), (-126.9, 6.0)]
    for s in S_:
        q = []
        for (a, h), (b, k) in zip(K, K[1:]): m = max(1, round((a-b)/1.8)); q += [(lerp(a, b, i/m), lerp(h, k, i/m)) for i in range(m)]
        q.append(K[-1]); F.tube([(s*(L.half(z, v)+.07), v, z) for z, v in q], .13, 7, 'dark'); l = 0
        for (a, h), (b, k) in zip(q, q[1:]):
            l += math.dist((a, h), (b, k))
            if l > 2.6: l = 0; F.box(.18, .5, .28, s*(L.half(b, k)+.1), k, b, .04, 'rail')
        for z, v in SCUT: scut_(F, L, s, z, v)
SCUT = [(114.5, 8.54), (112.0, 8.56), (109.6, 8.58), (108.9, 6.22), (106.6, 6.24), (105.2, 8.63), (104.3, 3.9), (103.6, 6.29), (102.6, 8.65), (101.6, 6.3), (101.4, 3.94), (101.4, 1.75), (100.5, 8.66), (99.3, 6.31), (98.8, 1.77), (98.7, 3.95), (97.5, 8.68), (96.0, 6.34), (95.9, 1.8), (95.8, 3.98), (95.0, 8.69), (94.1, 6.35), (93.1, 1.82), (92.9, 8.7), (92.9, 4.02), (92.0, 6.36), (90.6, 8.69), (90.1, 6.38), (90.1, 1.86), (90.0, 4.03), (88.8, 8.7), (87.0, 1.88), (86.8, 4.06), (86.5, 8.71), (84.1, 1.9), (83.9, 4.08), (82.5, 8.49), (81.7, 1.92), (81.6, 4.1), (81.3, 6.43), (79.7, 4.09), (78.7, 1.93), (77.0, 6.44), (77.0, 4.11), (76.5, 1.95), (74.5, 4.12), (73.7, 1.97), (71.4, 4.14), (71.0, 1.81), (69.0, 4.16), (68.1, 1.83), (67.0, 4.15), (64.4, 1.85), (64.3, 4.17), (61.6, 4.19), (61.3, 1.87), (57.2, 3.89), (56.9, 1.9), (55.0, 3.9), (50.8, 3.92), (48.6, 6.09), (47.0, 3.94), (45.7, 8.56), (44.9, 6.1), (43.0, 3.95), (42.0, 8.57), (41.1, 6.13), (39.5, 8.58), (38.7, 6.13), (38.6, 3.98), (37.7, 8.57), (35.9, 6.14), (35.0, 8.58), (34.5, 4.0), (30.8, 6.15), (30.8, 4.01), (28.8, 6.17), (25.2, 6.16), (23.6, 6.18), (20.1, 6.17), (18.1, 6.19), (15.3, 6.19), (12.4, 6.18), (9.6, 6.2), (6.6, 6.19), (3.8, 6.19), (-0.8, 6.19), (-3.5, 8.34), (-3.8, 6.18), (-8.9, 8.33), (-8.9, 6.18), (-11.2, 8.33), (-11.4, 6.16), (-15.5, 4.17), (-15.7, 8.31), (-15.9, 6.16), (-18.5, 8.31), (-18.6, 6.14), (-19.4, 4.15), (-21.6, 4.15), (-22.1, 8.3), (-23.8, 4.14), (-24.8, 6.12), (-26.1, 4.13), (-27.0, 8.28), (-28.4, 4.12), (-28.6, 6.12), (-30.7, 4.12), (-30.9, 8.28), (-32.0, 6.1), (-34.1, 8.26), (-34.1, 4.1), (-34.5, 5.81), (-35.7, 2.06), (-36.2, 4.1), (-37.8, 8.03), (-37.8, 2.06), (-38.6, 5.79), (-38.8, 4.1), (-39.5, 8.01), (-40.9, 5.79), (-41.5, 8.01), (-43.6, 2.04), (-45.1, 4.08), (-45.5, 8.01), (-45.5, 5.77), (-47.7, 5.76), (-47.8, 7.99), (-48.4, 4.08), (-48.5, 2.02), (-50.1, 7.99), (-50.3, 2.01), (-51.2, 4.06), (-51.3, 5.76), (-52.4, 7.99), (-52.6, 1.99), (-53.3, 4.05), (-53.4, 5.74), (-54.7, 7.97), (-54.8, 1.99), (-57.1, 1.99), (-60.1, 1.97), (-61.4, 5.72), (-62.0, 4.01), (-62.3, 1.97), (-62.5, 7.95), (-64.5, 5.72), (-65.0, 7.95), (-65.7, 4.01), (-65.9, 1.95), (-67.3, 5.7), (-67.9, 1.93), (-68.3, 7.93), (-68.9, 3.99), (-69.5, 5.7), (-70.1, 1.93), (-72.1, 1.9), (-74.2, 1.9), (-74.9, 7.91), (-77.2, 7.9), (-77.5, 3.91), (-80.1, 3.89), (-83.7, 7.99), (-83.8, 3.64), (-84.2, 5.54), (-86.1, 5.52), (-87.0, 3.64), (-88.3, 7.97), (-89.2, 5.52), (-90.0, 3.62), (-92.4, 7.97), (-93.2, 4.85), (-93.9, 2.82), (-95.0, 7.95), (-95.5, 4.85), (-96.3, 2.8), (-96.9, 7.95), (-98.3, 4.83), (-99.1, 2.8), (-101.2, 4.83), (-101.5, 2.78), (-104.2, 4.81), (-104.4, 2.76), (-106.9, 4.79), (-109.5, 4.77), (-110.3, 2.7), (-112.2, 4.73), (-113.4, 2.64), (-114.8, 4.7), (-115.1, 2.62), (-117.7, 4.63), (-118.1, 2.54), (-121.4, 4.53), (-124.0, 4.4)]


# ---- her quarterdeck, the house and the boats over it, the pillars under her deck's after end ---------------------------------------------------------------------------------------
UD = 9.25; QG = [(3.3, -122.45), (-3.3, -122.45)]
def quarterdeck(out):
    F = P('Quarterdeck'); F.crease = 34; out.append(F); u = lambda x, z: L.deck(x, z); w = L.edge(ZB_)-.05
    F.front([(-w, QD-.1), (w, QD-.1), (w, PD), (-w, PD)], .1, ZB_-.32, mat='grey')
    with F.at(T(0, 0, ZB_-.38) @ RY(pi)): [F.door(x, QD+.12, 0, 'z+', .85, 1.8) for x in (-9.4, 9.4)]; [F.port(x, QD+1.6, 0, 'z+', .18) for x in (-10.9, -7.9, 7.9, 10.9)]
    # the house on it, her upper deck carried on over it
    h = [(5.6, ZB_-.3), (5.6, -112.9), (4.9, -114.3), (-4.9, -114.3), (-5.6, -112.9), (-5.6, ZB_-.3)]; h = h if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(h, h[1:]+h[:1])) > 0 else h[::-1]; F.prism(h, QD-.1, UD-.12, 'grey', bottom=False)
    d = [(6.4, ZB_+.1), (6.4, -113.0), (6.2, -118.2), (7.3, -119.0), (7.6, -120.2), (7.4, -121.7), (6.8, -123.2), (5.5, -124.1), (3.0, -124.4)]; d = d+[(-x, z) for x, z in d[::-1]]; g = d if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(d, d[1:]+d[:1])) > 0 else d[::-1]; F.prism(g, UD-.2, UD-.006, 'grey', top=False); F.prism(g, UD-.007, UD, 'deck', bottom=False); F.tube(at_(g, UD-.1), .08, 6, 'grey', closed=True)
    for s in S_:
        [F.port(s*5.6, 8.1, z, 'x+' if s > 0 else 'x-', .18) for z in (-109.9, -111.1, -112.5)]; F.push(T(s*5.62, QD+.1, -106.3) @ RY(s*pi/2)); F.door(0, 0, 0, 'z+', .95, 1.95); F.pop(); lines_on(F, [(s*6.3, z) for z in run(ZB_-.6, -118.6, 2)], UD, h=1.0, wires=3, every=1.7)
        q = [(s*6.2, -118.3), (s*7.3, -119.05), (s*7.6, -120.2), (s*7.4, -121.7), (s*6.8, -123.2), (s*5.5, -124.1), (s*3.0, -124.4), (0, -124.4)]; plate_(F, q if s > 0 else q, UD-.2, UD+.95, th=.05); F.tube(at_(q, UD+.95), .055, 6, 'grey'); F.lathe([(1.2, 0), (1.2, .03), (0, .03)], s*3.3, UD, -122.45, 'y', 32, 'grey')
        # her heavy pillars, the after pair splayed at the head
        pillar_(F, (s*7.1, u(7.1, -109.6)-.02, -109.6), (s*7.5, U(0)-.05, -109.15), .5, .72, .62, 1.0, 24, .3); pillar_(F, (s*7.8, u(7.8, -116.7)-.02, -116.7), (s*8.2, 12.6, -117.25), .62, .9, .7, .8, 24, .3); pillar_(F, (s*8.2, 12.58, -117.25), (s*8.9, U(-117.3)-.05, -117.3), .7, .8, 1.3, 2.9, 24, .5); pillar_(F, (s*4.6, u(4.6, -121.9)-.02, -121.9), (s*4.6, UD-.15, -121.5), .42, .5, .46, .62, 24, .3)
        for x, z, a in ((7.1, -109.6, .75), (7.8, -116.7, 1.0), (4.6, -121.9, .6)): F.box(a*2, .1, a*2.5, s*x, u(x, z)+.03, z, .03, 'grey')
        lines_on(F, [(s*(L.edge(z)-.12), z) for z in run(ZB_-.9, -125.4, 1.7)], lambda x, z: sheer(z), h=1.0, wires=3, every=1.7); F.tube([(s*(L.edge(z)+.015), sheer(z)-.01, z) for z in run(ZB_-.7, -125.0, 1.4)+[-126, -126.8, -127.4]], .06, 6, 'grey'); F.tube([(s*(L.edge(z)+.01), sheer(z)-.01, z) for z in run(80.5, ZB_, 2.0)], .045, 5, 'grey')
        q = [(s*(L.edge(z)+.0), z) for z in (-124.2, -125.3, -126.2, -127.0, -127.5)]; lean(F, q, [sheer(z)-.1 for _, z in q], [(x*1.03, z) for x, z in q], [sheer(z)+e for (_, z), e in zip(q, (.05, .42, .5, .46, .2))], .08); F.tube([(x*1.03, sheer(z)+e, z) for (x, z), e in zip(q, (.05, .42, .5, .46, .2))], .09, 7, 'rail')
        bitts_(F, s*6.7, u(6.7, -120.3), -120.3, -s*.45); bitts_(F, s*9.6, u(9.6, -113.0), -113.0, -s*.15); F.box(.8, .6, 2.0, s*9.5, u(9, -116.3)+.28, -116.3, .06, 'rail'); winch(F, s*1.9, u(1.9, -119.0), -119.0, pi) if False else None
        for x, z in ((2.2, -124.9), (6.0, -119.6)):
            with F.at(T(s*x, u(x, z), z)): F.lathe([(0, -.55), (.62, -.55), (.62, -.5), (.38, -.5), (.44, -.45), (.44, .45), (.38, .5), (.62, .5), (.62, .55), (0, .55)], 0, .82, 0, 'z', 22, 'canvas'); [F.beam((e*.45, 0, v), (0, .82, v), .08, .08, 'dark') for e in S_ for v in (-.62, .62)]
        F.stairs((s*11.35, .5, -109.3), (s*11.45, 6.1, -103.7), .75); F.prism(ring_([(-s*(L.edge(-101)-.2), -100.4), (-s*12.5, -100.4), (-s*12.5, -103.7), (-s*(L.edge(-103)-.2), -103.7)]), QD-.12, QD-.01, 'grey')
        v, za = 2.0, -119.6; a = math.atan2(-(L.half(za+.5, v)-L.half(za-.5, v)), 1.0); b = math.atan2(L.half(za, v+.4)-L.half(za, v-.4), .8)
        with F.at(T(s*(L.half(za, v)+.12), v, za) @ RY(s*(pi/2-a) if s > 0 else -(pi/2-a)) @ RX(b)): F.beam((0, 2.5, .1), (0, -.3, .1), .24, .22, 'dark'); [F.tube([(0, 2.5, .12), (e*.6, 2.75, .14), (e*1.0, 3.2, .12)], .14, 8, 'dark') for e in S_]; F.beam((-1.0, -.2, .12), (1.0, -.2, .12), .2, .2, 'dark'); [F.box(.3, .5, .4, e*1.1, -.2, .14, .05, 'rail') for e in S_]
    lines_on(F, [(x, ZB_+.2) for x in (-12, -6.5)], PD, h=1.0, wires=3, every=1.5); lines_on(F, [(x, ZB_+.2) for x in (6.5, 12)], PD, h=1.0, wires=3, every=1.5)
    F.tube([(0, 6.8, -126.7), (0, 11.4, -127.2)], .055, 8, 'rail'); [F.rod((0, 9.0, -126.95), (e*1.3, 6.8, -125.4), .025, 5, 'rail') for e in S_]; F.lathe([(.34, -.2), (.34, .3), (.26, .34), (0, .35)], 0, 7.2, -127.3, '-z', 18, 'rail')
    # the after house on her upper deck, her after director's rounded screen abaft it
    o = [(5.2, -114.0), (5.2, -118.4), (4.6, -119.0), (-4.6, -119.0), (-5.2, -118.4), (-5.2, -114.0)]; F.prism(o if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(o, o[1:]+o[:1])) > 0 else o[::-1], UD-.02, 11.5, 'grey'); [F.port(s*5.2, 10.8, z, 'x+' if s > 0 else 'x-', .17) for s in S_ for z in (-116.8, -115.2)]; F.side([(-118.9, UD), (-118.9, 11.5), (-119.6, 11.3), (-120.3, 10.8), (-120.7, 10.3), (-120.7, UD)][::-1], 8.6, 0, mat='grey')
    B = P('Boats'); out.append(B)
    for x, z, l, w, y in ((3.05, -108.4, 11.2, 2.7, UD+.35), (-3.05, -108.4, 11.2, 2.7, UD+.35)): cradle(B, x, UD, z+.2, l-3.0, .3); picket(B, x, y, z, l, w, 1.25, pi)
    for s in S_:
        boat(B, s*3.9, UD+.3, -100.6, 4.2, 1.7, .9, pi) if False else None; boat(B, s*9.2, 6.6, -107.4, 7.9, 2.3, 1.15, pi); [davit_r(B, s, s*(L.edge(z)-1.9), sheer(z), z, 3.7, 0.55, .11) for z in (-103.2, -111.3)]; [B.rod((s*9.3, 9.7, z), (s*9.2, 7.5, -107.4+(z+107.4)*.95), .02, 4, 'rail') for z in (-103.2, -111.3)]; cradle(B, s*9.2, QD, -107.2, 5.6, .5); boat(B, s*8.1, 7.1, -101.1, 4.6, 1.8, .95, pi) if False else None
ZB_ = -98.0
PARTS = [flight_deck, nets, hangar, walks, tubs25, tubs, funnels, masts, forecastle, quarterdeck, island, bridge, lookout, signal_mast]
