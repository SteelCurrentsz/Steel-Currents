"""Steel Currents: Naval Battles. The Taiho over her hull, traced off the owner's five pictures of her (2 Jan 2027): every outline here was read through the cameras solved for them. Her
island first, stage by stage, with the funnel that leans away from it, then her flight deck and its nets, the wall over her shelf, her gun galleries and their feet, her directors, her
wireless masts, her shut-in bow, her quarterdeck. What no picture shows (her starboard side under the deck) is worked out from her port side. The crane that stands on her after deck in the
pictures is drawn at the deck's edge beside it, as aeroplanes must run over the spot. Metres: x port, y over the water, z from her middle. `taiho.py` puts her together."""
from ijncv_up import *
from kriegsmarine import cradle
from taiho_form import L, sheer, TOPZ, TOP, SH, QD, Z1, Z2, ZB, E_
from stepform import lin
from repulse_up import picket, boat
from soryu_up import uq, ring_, line_
from shokaku_up import lean, hatch, hatch_z, sight, walk

FD = 12.95; ZF, ZA = 131.05, -128.2; FDY = lin([(-112, FD), (-120, 12.0), (ZA, 11.1)]); GU = 11.0                      # her flight deck; her gun galleries' floor
EPQ = [(ZF, 5.2), (130.8, 6.4), (129.3, 7.45), (126.5, 8.7), (122.9, 10.0), (115.7, 10.75), (105, 11.8), (92.5, 12.9), (79.4, 13.95), (67, 14.25), (56, 14.85), (43, 15.95), (25, 16.25), (-18, 16.35), (-75, 16.25), (-104, 16.05), (-113, 15.75), (-117.5, 15.4), (-120.9, 14.9), (ZA, 9.3)]
ESQ = [(ZF, 5.2), (130.8, 6.2), (129.3, 7.2), (126.5, 8.3), (122.8, 9.7), (111, 10.9), (99, 12.5), (80.4, 14.0), (67, 14.0), (60, 14.5), (53, 15.6), (48, 16.5), (42, 17.6), (-4, 17.6), (-8, 15.9), (-12.7, 14.5), (-26, 14.6), (-48, 14.6), (-65, 14.3), (-77, 14.0), (-86.5, 13.95), (-99, 13.5), (-106, 13.2), (-113, 13.0), (-117.5, 12.8), (-120.9, 12.3), (ZA, 7.6)]
EP, ES = lin(EPQ), lin(ESQ); U = lambda z: FDY(z)-.5
def E(s, z): return (EP if s > 0 else ES)(z)
KN = sorted({z for z, _ in EPQ+ESQ}|{-112, -120}); LIFTS = [(0, 7, 68.2, 82.6), (0, 7, -96.8, -82.4)]
IZ0, IZ1 = -7.2, 48.0                                                                          # along her, what is the island's

# ---- the wall over her shelf: its foot, the head of the recess it makes forward, the side above ----------------------------------------------------------------
XL = lin([(Z1, L.half(Z1+.03, SH)-.02), (76, 11.1), (74.3, 11.1), (72.8, 10.7), (71, 10.4), (65.5, 10.98), (60, 11.5), (55, 12.5), (48, 13.8), (44.7, 14.15), (40, 14.15), (30, 14.0), (19, 13.8), (Z2, 13.75)])
YR = lin([(Z1, SH), (74.3, 7.96), (72.8, 8.37), (67.6, 9.76), (62.4, 9.89), (Z2, 9.9)])
XR = lin([(Z1, L.half(Z1+.03, SH)-.02), (74.3, 11.35), (72.8, 11.75), (67.6, 13.3), (64, 14.0), (56, 14.3), (48, 14.45), (43, 14.5), (30, 14.55), (Z2, 14.5)])
XM = lin([(Z1, L.half(Z1+.03, 11.1)-.02), (70, 13.45), (64, 14.3), (56, 14.6), (48, 14.9), (30, 15.05), (21, 15.1), (3.5, 15.1), (Z2, 14.9)])
XT = lin([(Z1, L.half(Z1+.03, 12.4)-.02), (70, 13.75), (64, 14.32), (56, 14.65), (48, 14.95), (30, 15.1), (0, 15.1), (Z2, 14.92)])
def XW(s, z, y):
    "her side at a height over her shelf, her hull's own elsewhere"
    if not Z2 <= z <= Z1 or y < SH: return L.half(z, y)
    R = [(XL(z), SH), (XL(z), YR(z)), (XR(z), YR(z)+.01), (XM(z), 11.1), (XT(z), U(z))]
    if y <= YR(z) and z > 48: return XL(z)
    R = R if z > 48 else [R[0], (XR(z), 9.9), R[3], R[4]]
    for (a, c), (b, d) in zip(R, R[1:]):
        if y <= d: return lerp(a, b, max(0, (y-c)/max(1e-6, d-c)))
    return XT(z)


# ---- her island: outlines given outboard (to starboard) positive ------------------------------------------------------------------------------------------------
FB, NK, CH, TD, BH = 15.4, 19.35, 20.4, 21.95, 23.0                                     # the fore block's roof, where the bridge steps out, the roof of her main house, her top deck, its bulwark
FBQ = [(13.55, 29.0), (13.55, 40.2), (13.66, 40.95), (13.94, 41.4), (14.66, 41.9), (15.74, 42.02), (16.9, 41.9), (17.7, 41.4), (18.12, 40.7), (18.25, 40.0), (18.25, 29.0)]
NKQ = [(13.6, 26.6), (13.68, 27.8), (14.0, 28.95), (14.55, 29.85), (15.3, 30.45), (16.2, 30.7), (17.2, 30.6), (18.0, 30.1), (18.55, 29.3), (18.85, 28.2), (18.9, 26.6)]
AFT = [(18.9, 3.2), (18.5, 2.35), (17.7, 1.95), (15.9, 1.95), (15.03, 2.25), (14.2, 3.2), (13.75, 4.1), (13.6, 4.9)]
BRQ = [(13.6, 26.15), (13.6, 29.0), (14.6, 31.0), (18.0, 30.7), (18.9, 29.0), (18.9, 26.15)]
def arcq(x, z, r, a, b, n): return [(x+r*math.sin(t), z+r*math.cos(t)) for t in [lerp(a, b, i/n) for i in range(n+1)]]
def island(out):
    B = P('Island'); B.crease = 30; out.append(B); X = -13.55
    # the fore block: a low house with a round nose, its roof a deck
    B.prism(ring_(FBQ), FD-.03, FB, 'grey', bottom=False); B.prism(ring_(FBQ), FB, FB+.01, 'deck', bottom=False); B.tube(at_(line_(FBQ), FB-.03), .05, 6, 'grey'); B.tube(at_(line_(FBQ), FD+.04), .045, 6, 'grey')
    for z in (35.6, 33.6, 31.6, 29.35): B.port(X, 14.6, z, 'x+', .17)
    hatch(B, X+.01, 13.5, 14.9, 38.1, 38.85)
    [B.tube([(X, y, 39.35), (X+.14, y, 39.35), (X+.14, y, 39.8), (X, y, 39.8)], .02, 5, 'rail') for y in run(13.3, 15.1, .36)]; None
    for a, z0, z1 in ((14.25, 42.1, 42.75), (15.5, 42.1, 42.75)): B.prism(ring_([(a, z0-.15), (a+1.05, z0-.15), (a+1.05, z1), (a, z1)]), FD, 14.1, 'rail'); B.tube(at_(ring_([(a, z0), (a+1.05, z0), (a+1.05, z1), (a, z1)]), 14.08), .03, 5, 'grey', closed=True); B.beam((-(a+.52), 13.1, z1+.01), (-(a+.52), 14.0, z1+.01), .03, .03, 'grey')
    # its rails, the director's drum, the loop aerial, the railed stand with its great glasses
    lines_on(B, [(-13.66, z) for z in run(36.9, 30.9, 1.5)], FB+.01, h=1.0, wires=3, every=1.4); lines_on(B, [(-18.13, z) for z in run(38.4, 31.2, 1.5)], FB+.01, h=1.0, wires=3, every=1.4)
    sight(B, -15.75, FB, 40.1, .0, 1.45, .32, 1.28, 3.1); loop_aerial(B, -15.9, FB, 37.1, 17.72, .66, .35)
    cx, cz = -14.75, 35.0; B.lathe([(.3, 0), (.3, .42), (1.05, .46), (1.13, .5), (1.13, .58), (0, .59)], cx, FB, cz, 'y', 36, 'grey'); r = arcq(cx, cz, 1.06, -2.5, 2.5, 18); lines_on(B, r, FB+.59, h=.95, wires=2, every=1.7); glasses(B, cx, FB+.59, cz, .25, 1.55, 1.25)
    # the steep ladder up to the look-out's platform, the platform itself: a round-ended tub stood off the tower on two posts
    LP = 17.0; q = [(14.0, 29.6), (14.0, 30.4), (14.15, 31.1), (14.6, 31.75), (15.2, 32.1), (15.75, 32.35), (16.1, 32.85), (16.75, 33.05), (17.5, 32.95), (17.9, 32.5), (18.0, 31.6), (18.0, 30.0)]; fl = q+[(17.2, 30.5), (16.2, 30.6), (15.3, 30.4)]; B.prism(ring_(fl), LP-.1, LP, 'grey', top=False); B.prism(ring_(fl), LP, LP+.01, 'deck', bottom=False); sl = [LP+1.2+(.16 if 15.9 < a < 17.95 else 0) for a, _ in q]; lean(B, line_(q), LP-.1, line_(q), sl, .05); B.tube([(-a, y, z) for (a, z), y in zip(q, sl)], .045, 6, 'grey'); B.tube(at_(line_(q), LP-.07), .05, 6, 'grey')
    [B.tube([(-a, FB, z), (-a, LP-.08, z)], .11, 10, 'grey') for a, z in ((16.67, 32.3), (14.75, 31.5))]; B.stairs((-15.45, FB+.02, 34.05), (-15.35, LP, 32.65), .6); glasses(B, -16.85, LP, 32.35, .15, 1.3, 1.2); winged(B, -15.0, LP, 31.15, .6, 1.15)
    # the main house under her bridge and right aft, its nose round over the fore block
    body = NKQ+[(18.9, 3.2)]+AFT[1:]; B.prism(ring_(body), FB, NK, 'grey', bottom=False); foot = [(13.6, 29.2)]+[(18.9, 29.2)]+AFT; B.prism(ring_(foot), FD-.03, FB, 'grey', bottom=False, top=False)
    hi = [(13.6, 26.3), (18.9, 26.3)]+AFT; B.prism(ring_(hi), NK, CH, 'grey', bottom=False); B.prism(ring_(hi), CH, CH+.01, 'deck', bottom=False); B.tube(at_(line_(AFT[::-1]+[(18.9, 26.3)][:0]), CH-.03), .045, 6, 'grey'); B.tube(at_(line_(NKQ[1:-1]), FB+.05), .04, 6, 'grey')
    for z in (26.7, 25.2, 23.7, 22.25): B.port(-13.6, 18.67, z, 'x+', .16)
    for z in (27.2, 26.1-1.4, 23.2, 20.0): B.port(-13.6, 16.56, z, 'x+', .16)
    hatch(B, -13.6, 13.1, 14.5, 27.75, 28.35); B.push(T(-14.55, 0, 2.72) @ RY(-.95+pi)); hatch_z_(B, 0, 13.1, 14.6, .62); B.pop()
    # the long blister at its foot, both ends sloped off
    g = [(13.62, 25.7), (13.4, 24.4), (13.38, 23.6), (13.38, 5.0), (13.44, 4.2), (13.62, 3.0)]; g = [(a, z) if z > 5 else (a+max(0, (4.9-z)*.1), z) for a, z in g]; h = [FD+.02, 13.9, 14.05, 14.05, 13.9, FD+.02]; V = [(-a, FD-.02, z) for a, z in g]+[(-a, y-.14, z) for (a, z), y in zip(g, h)]+[(-13.64, y, z) for (a, z), y in zip(g, h)]; n = 6; B.add(V, [f for k in (0, 1) for i in range(n-1) for f in ((k*n+i, k*n+i+1, (k+1)*n+i+1, (k+1)*n+i),)], 'grey')
    # over the house: the charthouse set back behind her wheelhouse, the passage through, the long house under the overhang
    c = [(13.63, 26.2), (15.4, 22.25), (18.86, 22.25), (18.86, 26.2)]; B.prism(ring_(c), CH-.02, TD-.15, 'grey'); c = [(15.42, 20.65), (15.42, 4.0), (18.86, 4.0), (18.86, 20.65)]; B.prism(ring_(c), CH-.02, TD-.02, 'grey')
    d = math.atan2(15.4-13.63, 26.2-22.25)
    with B.at(T(-14.55, 0, 24.15) @ RY(-d*-1)): hatch(B, .0, CH+.06, CH+1.3-.0, .35, 1.0); B.port(0, 21.2, -.75, 'x+', .16)
    hatch(B, -15.4, CH+.08, CH+1.28, 16.1, 16.75); hatch(B, -15.4, CH+.08, CH+1.28, 4.3, 4.9); B.port(-15.42, 21.95-.1, 6.6, 'x+', .15); B.port(-15.42, 21.35, 11.2, 'x+', .15)
    winged(B, -14.3, CH+.01, 21.4, pi/2, .95); winged(B, -14.2, CH+.01, 18.7, pi/2, .95); B.prism(ring_([(13.9, 23.0), (13.58, 23.0), (13.46, 22.75), (13.42, 22.35), (13.46, 21.95), (13.58, 21.7), (13.9, 21.7)]), 19.2, TD-.1, 'grey')                    # the trunk up her wall by the passage
def hatch_z_(p, z, y0, y1, w):
    with p.at(T(0, 0, z) @ RY(-pi/2)): hatch(p, 0, y0, y1, -w/2, w/2)
def glasses(p, x, y, z, yaw, h, k=1.0):
    "the look-out's great glasses on a fork and post: a long pale tube with a collar at each end"
    p.lathe([(.26, 0), (.26, .06), (.12, .16), (.1, h-.4), (.16, h-.34), (0, h-.33)], x, y, z, 'y', 16, 'grey')
    with p.at(T(x, y+h, z) @ RY(yaw) @ RX(-.12)):
        [p.beam((e*.1, -.36, 0), (e*.24, .02, 0), .06, .1, 'grey') for e in S_]
        for e in (-.11, .11): p.lathe([(0, -.72*k), (.07, -.72*k), (.085, -.5*k), (.1, -.48*k), (.1, .1), (.12, .14), (.12, .55*k), (.15, .58*k), (.15, .78*k), (.1, .78*k), (0, .74*k)], e, 0, 0, 'z', 16, 'rail')
        p.box(.3, .16, .3, 0, .13, -.05, .03, 'grey')


def bridge(out):
    B = P('Bridge'); B.crease = 28; out.append(B); sill, head, top = 20.65, 21.47, TD-.15; W = line_(BRQ)
    # the step all round under it, the wall to the sill, a pane between each pair of bars, the band over them
    B.prism(ring_(BRQ), NK-.1, NK+.06, 'grey', top=False); B.prism(ring_(BRQ), NK+.06, NK+.07, 'deck', bottom=False); lean(B, W, NK-.1, W, sill, .06); lean(B, W, head, W, top, .06); B.tube(at_(W, NK-.08), .04, 6, 'grey'); [B.tube(at_(W, y), .03, 5, 'grey') for y in (sill, head)]
    for (p, q), n in zip(zip(W, W[1:]), (6, 4, 7, 3, 5)):
        at = lambda t: (lerp(p[0], q[0], t), lerp(p[1], q[1], t)); V = [(p[0], sill, p[1]), (q[0], sill, q[1]), (q[0], head, q[1]), (p[0], head, p[1])]; B.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], 'glass')
        for i in range(n+1 if p == W[-2] else n): e = at(i/n); B.beam((e[0], sill-.02, e[1]), (e[0], head+.02, e[1]), .06, .08, 'grey')
    B.prism(ring_(BRQ), top-.02, TD-.06, 'grey'); hatch_z(B, -16.6, NK+.12, NK+1.0, 26.32, .7) if False else None
    for x, z in ((-16.2, 30.72),): B.box(.3, .1, .2, x, NK+.35, z+.1, .02, 'rail')
    [B.rod((-13.57, 19.2, z), (-13.57, 19.2, z+.0001), .01, 3, 'rail') for z in ()]


def air_deck(out):
    "the air look-out's deck over it all: the curved visor, the bulwarks, what stands on it"
    B = P('Air_Lookout'); B.crease = 28; out.append(B)
    o = [(13.6, 28.7), (13.6, 18.9), (13.72, 18.35), (14.1, 17.8), (14.9, 17.1), (15.3, 16.6), (15.4, 16.0), (15.4, 4.0), (18.95, 4.0), (18.95, 29.0), (18.0, 30.95), (14.55, 31.15)]; B.prism(ring_(o), TD-.16, TD-.01, 'grey', top=False); B.prism(ring_(o), TD-.01, TD, 'deck', bottom=False); B.tube(at_(ring_(o), TD-.13), .045, 6, 'grey', closed=True)
    # the visor: it starts flush over the windows, runs out to a lip and sweeps up and back to her bulwark's head
    F = [[(13.58, 28.35), (14.55, 31.1), (18.02, 30.85), (18.95, 28.95)], [(13.42, 28.75), (14.28, 31.42), (18.02, 31.2), (19.1, 29.1)], [(13.06, 29.3), (13.98, 31.68), (18.04, 31.5), (19.35, 29.25)], [(13.2, 29.05), (14.08, 31.5), (18.03, 31.33), (19.2, 29.15)], [(13.4, 28.8), (14.22, 31.28), (18.0, 31.15), (19.05, 29.05)], [(13.52, 28.65), (14.36, 31.13), (17.98, 31.05), (18.96, 29.0)]]; Y = [21.78, 21.9, 22.1, 22.36, 22.7, 23.05]
    R = []
    for r in F: q = []; [q.extend([(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for t in [i/8 for i in range(8)]]) for a, b in zip(r, r[1:])]; R.append(q+[r[-1]])
    n = len(R[0]); V = [(-a, y, z) for r, y in zip(R, Y) for a, z in r]; fs = [(k*n+i, k*n+i+1, (k+1)*n+i+1, (k+1)*n+i) for k in range(len(R)-1) for i in range(n-1)]; B.add(V, fs+[f[::-1] for f in fs], 'grey'); B.tube([(-a, Y[2], z) for a, z in R[2]], .035, 6, 'grey'); B.tube([(-a, Y[-1], z) for a, z in R[-1]], .05, 6, 'grey')
    for e in (0, -1): c = [(-r[e][0], y, r[e][1]) for r, y in zip(R, Y)]; m = (-13.6 if e == 0 else -18.95); c += [(m, Y[-1], 28.3), (m, Y[0], 28.3)]; B.add(c, [tuple(range(len(c))), tuple(range(len(c)))[::-1]], 'grey')
    # the bulwarks: to port flush with the wall under it, in by an S to the after block; to starboard her whole length
    pq = [(13.6, 28.7), (13.6, 18.9), (13.72, 18.35), (14.1, 17.8), (14.9, 17.1), (15.3, 16.6), (15.4, 16.0), (15.4, 4.0)]; py = [BH, BH, BH, 22.98, 22.92, 22.88, 22.85, 22.3]; lean(B, line_(pq), TD-.16, line_(pq), py, .06); B.tube([(-a, y, z) for (a, z), y in zip(pq, py)], .045, 6, 'grey')
    sq = [(18.95, 29.0), (18.95, 18.3)]; lean(B, line_(sq), TD-.16, line_(sq), BH, .06); B.tube(at_(line_(sq), BH), .045, 6, 'grey')
    sq = [(18.95, 7.2), (18.95, 4.5), (18.5, 4.0), (16.2, 4.0)]; lean(B, line_(sq), TD-.16, line_(sq), [23.25, 23.2, 23.1, 22.35], .06); B.tube([(-a, y, z) for (a, z), y in zip(sq, [23.25, 23.2, 23.1, 22.35])], .045, 6, 'grey')
    c = [(15.45, 16.0), (15.45, 7.8), (18.9, 7.8), (18.9, 16.0)]; B.prism(ring_(c), TD-.02, 22.24, 'grey', bottom=False); B.add([(-15.45, 22.24, 7.82), (-15.45, TD, 7.82), (-18.9, TD, 7.82), (-18.9, 22.24, 7.82)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    with B.at(T(-13.5, 21.7+.45, 28.75)): B.box(.45, .26, .8, .0, .1, 0, .04, 'rail'); B.cube(.02, .16, .5, .23, .1, 0, 'grey')                                              # the lamp's box on the visor's port end
    with B.at(T(-13.42, 21.95, 21.8)): B.box(.3, .5, 1.0, 0, 0, 0, .03, 'rail'); [B.lathe([(.14, 0), (.16, .12), (0, .14)], .15, .05, e, 'x', 14, 'dark') for e in (-.25, .2)]                                                          # her signal lamps on their bracket
    # the plotting stand in its low screen, sights on posts, boxes
    q = [(14.0, 29.35), (15.0, 29.75), (15.9, 29.3)]; lean(B, line_(q), TD, line_(q), TD+.75, .05); B.tube(at_(line_(q), TD+.75), .035, 5, 'grey')
    for x, z, a, h in ((-15.0, 30.35, .1, 1.2), (-17.6, 30.1, -.3, 1.2), (-14.3, 28.2, .9, 1.0), (-15.2, 27.0, .8, .95), (-18.3, 27.8, -1.3, 1.2), (-14.1, 23.0, 1.5, 1.05), (-14.0, 20.4, 1.5, 1.05), (-18.3, 23.2, -1.5, 1.1), (-17.0, 28.9, .0, .9)): winged(B, x, TD, z, a, h)
    B.box(.9, .6, .6, -16.1, TD+.3, 28.3, .05, 'rail'); B.box(.5, .7, 1.1, -18.5, TD+.35, 21.0, .04, 'rail'); B.rod((-17.9, 22.9, 31.0), (-17.95, 26.2, 31.2), .03, 5, 'rail'); B.rod((-18.5, 22.9, 29.8), (-18.5, 24.8, 29.9), .025, 5, 'rail')
    # the radar forward on its drum
    drum(B, -16.0, TD, 23.95, 1.05, 23.93); radar(B, -16.1, 24.02, 24.98, 5.4, 3.1, 0)
    # the after end of the top: a lamp, a loop aerial, a whip
    y = 22.24; B.prism(ring_([(14.5, 7.7), (14.5, 3.95), (15.5, 3.9), (15.5, 7.7)]), 22.1, 22.2, 'grey') if False else None; az = 5.4
    # (the lamp that stands here, at z 5.4, is the game's own: shared/lampSeats.js)
    B.rod((-16.2, 22.3, 4.05), (-16.2, 24.6, 4.0), .035, 6, 'rail'); B.ring(.42, .05, -16.2, 25.02, 4.0, 'x', 24, 6, 'rail'); B.beam((-15.6, 22.33, 3.9), (-16.9, 22.33, 3.9), .3, .05, 'rail'); B.rod((-18.6, 23.0, 6.9), (-18.6, 26.2, 6.9), .03, 5, 'rail'); winged(B, -18.3, TD, 5.0, -2.2, 1.15); winged(B, -17.2, TD, 4.8, 3.0, 1.05)
    # what hangs on her after house: the stage that is its roof, its screen, the ladders down
    a = [(18.9, 4.0), (18.9, 3.2), (18.5, 2.35), (17.7, 1.95), (16.6, 1.95)]; lean(B, line_(a), CH, line_(a), 21.05, .05); B.tube(at_(line_(a), 21.05), .045, 6, 'grey'); lean(B, line_([(15.03, 2.25), (14.55, 2.8)]), CH, line_([(15.03, 2.25), (14.55, 2.8)]), 21.06, .05); winged(B, -14.9, CH+.01, 3.1, 2.6, 1.0); winged(B, -17.9, CH+.01, 2.9, -2.6, 1.1); B.stairs((-15.3, 16.42, .95), (-15.3, CH+.01, 2.2), .62)


def drum(p, x, y, z, r, top):
    p.lathe([(r+.08, 0), (r+.08, .08), (r, .14), (r, top-y-.1), (r+.05, top-y-.06), (r+.05, top-y), (0, top-y+.02)], x, y, z, 'y', 40, 'grey'); p.lathe([(r*.5, 0), (r*.5, .1), (0, .1)], x, top, z, 'y', 24, 'grey')
def radar(p, x, y0, z, w, h, yaw, t=.72):
    "her air-warning radar: a flat box with a frame of bars over its face, seven fields by six, stiffeners behind"
    with p.at(T(x, 0, z) @ RY(yaw)):
        p.box(w, h, t, 0, y0+h/2, -t/2, .03, 'grey'); [p.beam((lerp(-w/2, w/2, i/7), y0+.03, .03), (lerp(-w/2, w/2, i/7), y0+h-.03, .03), .035, .06, 'rail') for i in range(8)]; [p.beam((-w/2, lerp(y0+.03, y0+h-.03, j/6), .03), (w/2, lerp(y0+.03, y0+h-.03, j/6), .03), .035, .06, 'rail') for j in range(7)]
        for i in range(7):
            for j in range(6): a, b = lerp(-w/2, w/2, (i+.5)/7), lerp(y0, y0+h, (j+.5)/6); p.rod((a-.2, b, .1), (a+.2, b, .1), .014, 4, 'rail'); p.rod((a, b, 0), (a, b, .1), .012, 3, 'rail')
        [p.beam((e*w*.28, y0+.1, -t-.04), (e*w*.28, y0+h-.1, -t-.04), .1, .1, 'grey') for e in S_]; p.beam((0, y0-.05, -t-.08), (0, y0+h*.45, -t-.08), .22, .18, 'grey'); p.beam((-w*.45, y0+h*.5, -t-.04), (w*.45, y0+h*.5, -t-.04), .1, .1, 'grey')


def after_block(out):
    B = P('After_Block'); B.crease = 30; out.append(B); R = 16.4; q = [(13.8, 4.6), (13.8, -3.15), (13.95, -3.75), (14.35, -4.2), (14.95, -4.38), (17.9, -4.38), (18.5, -4.1), (18.8, -3.5), (18.87, -2.9), (18.87, 4.6)]; B.prism(ring_(q), FD-.03, R, 'grey', bottom=False); B.prism(ring_(q), R, R+.01, 'deck', bottom=False); B.tube(at_(line_(q), FD+.04), .045, 6, 'grey')
    w = [(13.8, -2.3), (13.8, -3.15), (13.95, -3.75), (14.35, -4.2), (14.95, -4.38)]; yy = [R+.05, 17.15, 17.2, 17.2, 17.2]; lean(B, line_(w), R, line_(w), yy, .05); B.tube([(-a, y, z) for (a, z), y in zip(w, yy)], .04, 6, 'grey'); w = [(15.95, -4.38), (17.9, -4.38), (18.5, -4.1), (18.8, -3.5), (18.87, -2.9), (18.87, 2.0)]; lean(B, line_(w), R, line_(w), 17.2, .05); B.tube(at_(line_(w), 17.2), .04, 6, 'grey')
    B.tube(at_(line_(q[1:-1]), R-.02), .045, 6, 'grey'); hatch(B, -13.8, 13.15, 14.4, .9, 1.5); hatch(B, -13.8, 13.5, 14.9, -1.9, -1.2); B.port(-13.8, 14.4, -2.7, 'x+', .14); B.port(-13.8, 15.3, 3.4, 'x+', .15); B.stairs((-15.45, FD+.01, -5.5), (-15.45, R+.01, -4.4), .62)
    drum(B, -16.9, R, -1.25, 1.2, 17.45); radar(B, -16.35, 17.5, -1.3, 4.95, 2.85, pi/2); winged(B, -14.6, R+.01, -3.5, 2.6, .95); winged(B, -18.2, R+.01, -3.5, -2.6, 1.0); hatch(B, -13.8, 13.2, 14.6, 1.0-20, 1.6-20) if False else None


def fore_tub(out):
    "the 25 mm before the island in its round screen, open to the deck"
    B = P('Fore_Tub'); B.crease = 30; out.append(B); x, z = 16.1, 45.35; q = [(15.75, 42.6), (16.6, 43.5), (17.25, 43.7), (17.85, 44.5), (18.1, 45.4), (17.95, 46.3), (17.45, 47.1), (16.7, 47.55), (15.9, 47.6), (15.2, 47.2), (14.9, 46.6)]
    lean(B, line_(q), FD-.02, line_(q), 14.05, .05); B.tube(at_(line_(q), 14.05), .05, 6, 'grey'); [B.beam((-(a*1.003), FD, b), (-(a*1.003), 14.0, b), .05, .07, 'grey') for a, b in q[2:-1]]; fl = [(15.0, 42.9)]+q[1:]; B.prism(ring_(fl), FD-.02, FD+.02, 'deck'); B.lathe([(1.15, 0), (1.15, .03), (0, .03)], -x, FD+.02, z, 'y', 34, 'grey')
    o = [(15.0, 42.3), (18.25, 42.3), (18.4, 44.5), (18.35, 46.0), (17.8, 47.3), (16.8, 47.85), (15.6, 47.8), (14.9, 47.2)]; B.prism(ring_(o), FD-.5, FD-.02, 'grey')


def funnel(out):
    "the one funnel, out of the house's starboard wall and over to starboard at twenty-two degrees"
    A = P('Funnel'); A.crease = 34; out.append(A); N = 56; k = .75
    def ring(y, g=1.0, dy=0): a = 22.2+(y-29.9)*.41; c = 12.9+(y-29.9)*.05; hz = 5.6-(29.9-y)*.045; return [(-(a+(2.1*g)*math.copysign(abs(math.cos(t))**k, math.cos(t))), y+dy, c+(hz+(g-1)*2.1)*math.copysign(abs(math.sin(t))**k, math.sin(t))) for t in [2*pi*i/N for i in range(N)]]
    R = [ring(y) for y in (16.2, 18, 20, 21.5, 22.8, 24.2, 25.55, 26.75)]; A.loft(R, 'grey', caps=False); A.loft([ring(y) for y in (26.75, 26.9, 28.3, 29.45)], 'black', caps=False); A.add(R[0], [tuple(range(N)), tuple(range(N))[::-1]], 'grey')
    A.loft([ring(29.4, 1.0), ring(29.42, 1.12), ring(29.55, 1.12), ring(29.6, 1.0), ring(29.9, 1.0), ring(29.92, .95), ring(28.6, .94)], 'black', caps=False); e = ring(28.6, .94); A.add(e, [tuple(range(N)), tuple(range(N))[::-1]], 'black')
    for y in (22.8, 24.2, 25.55, 26.9, 28.3):
        g = ring(y, 1.05); A.tube(g, .025, 5, 'rail' if y < 26.8 else 'dark', closed=True); [A.rod(a, b, .018, 4, 'rail' if y < 26.8 else 'dark') for a, b in zip(g[::4], ring(y, 1.0)[::4])]
    for t in (-.66, -.33, 0, .33, .66):                                       # the domed cage over its mouth, the plates inside it
        a = ring(29.9, .97); i = round((math.asin(max(-1, min(1, math.copysign(abs(t)**(1/k), t))))/(2*pi))*N) % N; j = (N//2-i) % N; p, q = Vector(a[i]), Vector(a[j]); A.tube([tuple(p.lerp(q, u)+Vector((0, .72*(1-(2*u-1)**2)*(1-t*t*.5), 0))) for u in run(0, 1, .125)], .045, 5, 'dark')
    a = ring(29.9, .97); lo, hi = Vector(a[3*N//4]), Vector(a[N//4]); A.tube([tuple(lo.lerp(hi, u)+Vector((0, .74*(1-(2*u-1)**2), 0))) for u in run(0, 1, .0625)], .05, 5, 'dark')
    for w in (.5,):
        for sg in S_: A.tube([tuple(lo.lerp(hi, u)+Vector((sg*1.0, .55*(1-(2*u-1)**2), 0))) for u in run(.06, .94, .0625)], .04, 5, 'dark')
    for z in run(8.6, 17.2, 1.45): A.beam((-20.35, 29.55, z), (-24.05, 29.55, z), .05, .7, 'dark')
    A.box(1.3, .9, 1.5, -22.1, 29.95, 12.6, .05, 'dark')
    # the ladder on its port face, the steam pipes up its fore and after sides
    x = lambda y: -(22.2+(y-29.9)*.41-2.1)+.12
    for d in (-.2, .2): A.tube([(x(22.5), 22.5, 13.4+d), (x(29.2), 29.2, 13.4+d)], .03, 5, 'rail')
    [A.rod((x(y), y, 13.2), (x(y), y, 13.6), .018, 4, 'rail') for y in run(22.7, 29.1, .34)]
    for z0, c, r in ((1, 0, .16), (1, .42, .1), (-1, .0, .13)): f = lambda y: (-(22.2+(y-29.9)*.41+c), y, 12.9+(y-29.9)*.05+z0*(5.6-(29.9-y)*.045+r+.02)); A.tube([f(y) for y in (22.4, 25, 28.0, 28.8)], r, 9, 'grey'); [A.ring(r+.03, .03, *f(y), 'y', 14, 5, 'rail') for y in (23.5, 25, 26.5, 28)]


def signal_mast(out):
    M_ = P('Signal_Mast'); out.append(M_); V3 = Vector; J = V3((-16.25, 34.4, 20.6)); ft = [V3((-16.3, TD, 20.6)), V3((-15.1, TD, 18.7)), V3((-17.5, TD, 18.7))]
    M_.tube([tuple(ft[0]), tuple(J), (-16.25, 37.3, 20.55)], .13, 10, 'grey'); M_.tube([(-16.25, 37.2, 20.55), (-16.25, 40.3, 20.5)], .035, 6, 'rail'); M_.lathe([(.17, 0), (.17, .22), (0, .26)], -16.25, 37.2, 20.55, 'y', 12, 'rail'); [M_.tube([tuple(f), tuple(J)], .1, 9, 'grey') for f in ft[1:]]; [M_.lathe([(.28, 0), (.28, .06), (.17, .14), (0, .14)], *f, 'y', 14, 'grey') for f in ft]
    c = lambda i, y: tuple(ft[i].lerp(J, (y-TD)/(J.y-TD)))
    for y in (25.3, 27.2, 29.4, 31.6): [M_.rod(c(i, y), c((i+1) % 3, y), .05, 6, 'grey') for i in range(3)]; [M_.ring(.16, .035, *c(i, y), 'y', 12, 5, 'rail') for i in range(3)]
    # the small stage round its foot
    q = [(15.55, 21.35), (15.55, 18.4), (17.3, 18.4), (17.3, 21.35)]; M_.prism(ring_(q), 22.9, 22.98, 'grey'); M_.tube(at_(ring_(q), 22.94), .045, 6, 'grey', closed=True); [M_.tube([(-a, TD, z), (-a, 22.9, z)], .05, 7, 'grey') for a, z in q]; lines_on(M_, line_(q+q[:1]), 22.98, h=.9, wires=2, every=1.0)
    for a in (-.35, .3): M_.box(.35, .5, .35, -16.3+a, TD+.25, 19.6, .03, 'rail')
    # her yard, its arms swept a little forward; the gaff; the ladder of aerials on its strut
    y = 35.2; a, b = (-11.2, y, 21.35), (-21.5, y-.03, 21.38); m = (-16.25, y, 20.72); M_.tube([a, m], .055, 7, 'grey'); M_.tube([m, b], .055, 7, 'grey'); [M_.rod(e, (-16.25, 37.1, 20.55), .014, 4, 'rail') for e in (a, b)]; M_.tube([(-16.25, 35.1, 20.45), (-15.45, 36.4, 19.5)], .05, 7, 'grey'); M_.rod((-15.45, 36.4, 19.5), (-16.25, 37.1, 20.5), .014, 4, 'rail')
    g = (-16.3, 21.77); [M_.tube([(g[0]+d, 29.8, g[1]), (g[0]+d, 34.05, g[1])], .035, 5, 'rail') for d in (-.22, .22)]; [M_.rod((g[0]-.22, v, g[1]), (g[0]+.22, v, g[1]), .022, 4, 'rail') for v in run(29.9, 33.95, .28)]
    for v in (30.0, 31.3, 32.6, 33.9): M_.rod((g[0], v, 20.6), (g[0], v, g[1]), .035, 5, 'rail'); M_.rod((g[0]-.75, v, g[1]), (g[0]+.75, v, g[1]), .025, 4, 'rail'); [M_.rod((g[0]+e*.75, v-.2, g[1]), (g[0]+e*.75, v+.2, g[1]), .02, 4, 'rail') for e in S_]
    W = P('Aerials'); out.append(W)
    for k in (-15.6, -14.4, -13.1, -12.0): W.rod((k, y, lerp(20.75, 21.3, (-k-16.25)/-5.05)), (-16.25+(k+16.25)*.35, 22.98 if k < -14 else 23.0, 21.0), .012, 3, 'rail')
    for k in (-17.2, -18.6, -20.2): W.rod((k, y, 20.9), (-16.3+(k+16.25)*.3, 23.0, 20.9), .012, 3, 'rail')
    for p, q in ((a, (-15.0, 14.1, 47.1)), (b, (-17.7, 14.1, 46.8)), ((-16.25, 37.0, 20.5), (-16.4, 14.1, 47.6)), ((-16.25, 31.6, 20.6), (-16.2, FB, 41.95)), (b, (-16.25, 24.7, -59.0)), (a, (-15.9, 26.3, -29.6))): W.rod(p, q, .018, 3, 'rail')
    for p, q in (((-15.45, 36.4, 19.5), (-15.9, 22.3, 15.6)), ((-13.9, 23.0, 28.9), (-15.5, 35.2, 20.9))): W.rod(p, q, .012, 3, 'rail')


# ---- where her side swells out to carry the island ---------------------------------------------------------------------------------------------------------------------
SPX = lin([(50.5, 15.3), (47.9, 16.9), (46.5, 18.2), (44, 18.4), (30, 18.95), (-3, 18.95), (-5.0, 18.7), (-8, 16.0), (-10, 14.9)])
def swell(z, y):
    b = L.half(z, max(4.6, min(y, 7.5))); t = max(0, min(1, (y-4.6)/7.9)); f = max(0, min(1, (z+10)/7)); g = max(0, min(1, (53-z)/8)); k = (1-(1-min(f, g))**2)**.5; x = max(b, XL(z) if Z2 <= z else b); return b-.05+max(0, (SPX(z)-b+.05))*(1-(1-t)**2.1)**.62*lerp(k, 1, t**3)
def sponson(out):
    A = P('Island_Sponson'); A.crease = 40; out.append(A); Z = uq(set(run(-10, 53, 1.5))|{-5, 48, 46.5}); Y = [4.6, 4.75, 5.0, 5.4, 5.9, 6.6, 7.4, 8.3, 9.3, 10.3, 11.3, 12.0, 12.47]; n = len(Y); A.add([(-swell(z, y), y, z) for z in Z for y in Y], [(i*n+j, i*n+j+1, i*n+n+j+1, i*n+n+j)[::-1] for i in range(len(Z)-1) for j in range(n-1)], 'grey')
    A.tube([(-swell(z, 12.4)-.02, 12.44, z) for z in Z], .06, 6, 'grey')
    o = [(13.0, 48.0)]+[(SPX(z), z) for z in run(47.9, -6.5, 1.6)]+[(13.0, -6.5)]; A.prism(ring_(o), 12.45, 12.92, 'grey')
    for z in run(-3.5, 45.5, 3.5): A.push(T(-swell(z, 10.6)-.0, 10.6, z) @ RY(-pi/2)); A.port(0, 0, .0, 'z+', .16); A.pop()
    for z in run(0, 42, 4.2): x = swell(z, 7.9); A.push(T(-x-.0, 7.9, z) @ RY(-pi/2) @ RX(.35)); A.port(0, 0, .0, 'z+', .16); A.pop()


# ---- her flight deck --------------------------------------------------------------------------------------------------------------------------------------
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); Q = P('Deck_Girders'); out.append(Q)
    def sheet(p, off, mat, inset, grow, upw):
        fs = uq({ZA, ZF, *KN, *run(ZA, ZF, 5.0)}|{v for _, _, a, b in LIFTS for v in (a-grow, b+grow)})
        for a, b in zip(fs, fs[1:]):
            c = (a+b)/2; h = next(((x-w-grow, x+w+grow) for x, w, u, v in LIFTS if u-grow < c < v+grow), None)
            for lo, hi in ((-1, 1),) if h is None else ((-1, 'a'), ('b', 1)):
                X = lambda k, z: k*(E(k, z)-inset) if k in (-1, 1) else h[0] if k == 'a' else h[1]
                V = [(X(lo, a), FDY(a)+off, a), (X(hi, a), FDY(a)+off, a), (X(hi, b), FDY(b)+off, b), (X(lo, b), FDY(b)+off, b)]; p.add(V, [(0, 1, 2, 3)] if not upw else [(0, 3, 2, 1)], mat)
    sheet(D_, 0, 'deck', 0, 0, True); sheet(Q, -.5, 'dark', .2, .6, False); F = P('Deck_Edges'); F.crease = 30; out.append(F)
    for s in S_:
        for z0, z1 in ((ZA, ZF),) if s > 0 else ((ZA, -5.0), (47.9, ZF)):
            zs = [z for z in uq({z0, z1, *KN}|set(run(ZA, ZF, 3.0))) if z0 <= z <= z1]; prof = ((-.02, -.004), (.06, -.03), (.1, -.1), (.1, -.44), (.04, -.52), (-.12, -.54)); R = [[(s*(E(s, z)+d), FDY(z)+y, z) for d, y in prof] for z in zs]; n = 6; F.add([v for r in R for v in r], [f[::s] for i in range(len(R)-1) for j in range(n-1) for f in ((i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1),)], 'grey'); [F.add(R[i], [tuple(range(n)), tuple(range(n))[::-1]], 'grey') for i in (0, -1)]
            for z in run(z0+.9, z1-1.5, 2.4): F.cube(.04, .16, .09, s*(E(s, z)+.115), FDY(z)-.3, z, 'rail')
        for z in (110, 88, 60, 34, 12, -22, -38, -64, -100): F.box(.28, .18, .9, s*(E(s, z)+.2), FDY(z)-.16, z, .03, 'dark') if not (s < 0 and IZ0-2 < z < IZ1+2) else None
    for z, d in ((ZF, 1), (ZA, -1)):
        a, b = -E(-1, z), E(1, z); Y = FDY(z); R_, h = .22, .52; R = [(Y-h*(1-math.cos(t))/2, z+d*R_*math.sin(t)) for t in [pi*i/8 for i in range(9)]]; V = [(x, y, q) for y, q in R for x in (a, b)]; n = len(R); FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)]; F.add(V, FF+[k[::-1] for k in FF], 'grey'); [F.add([(x, y, q) for y, q in R], [tuple(range(n)), tuple(range(n))[::-1]], 'grey') for x in (a, b)]
    # girders under what overhangs: her after end over the quarterdeck, the fore end ahead of her stem
    for z in run(ZB-1.2, ZA+.9, 1.9): a, b = -E(-1, z)+.25, E(1, z)-.25; Q.slab(a, b, U(z)-.42, U(z)+.02, z-.05, z+.05, 'grey'); Q.slab(a, b, U(z)-.48, U(z)-.42, z-.11, z+.11, 'grey')
    for x in (-7.0, -4.2, -1.4, 1.4, 4.2, 7.0): zs = [ZB-.3, -112, -120, ZA+.3]; [Q.beam((x, U(p)-.28, p), (x, U(q)-.28, q), .1, .46, 'grey') for p, q in zip(zs, zs[1:])]
    for z, n in ((-106.5, 16), (-111.5, 16)): w = min(E(1, z), E(-1, z))-.35; truss(Q, -w, w, U(z)-.05, U(z)-1.1, z, n)
    for s in S_:                                                                # knees from her wall out to her deck's edge
        for z in run(ZB+1.2, 126, 2.4):
            if s < 0 and -11 < z < 51: continue
            w, e, u = (XW(s, z, 12.3) if z < 127 else L.half(z, 12.3)), E(s, z)-.1, U(z)
            if e-w > .35: Q.front([(s*(w-.05), u+.02), (s*e, u+.02), (s*e, u-.14), (s*(w-.05), u-.2-min(.8, (e-w)*.5))][::s], .07, z, mat='grey')


def nets(out):
    N = P('Safety_Nets'); out.append(N)
    def net(A, B_):
        n = len(A)
        for i in range(n): a, b = Vector(A[i]), Vector(B_[i]); N.tube([tuple(a), tuple(a.lerp(b, .4)+Vector((0, -.14, 0))), tuple(b)], .045, 6, 'rail')
        N.tube([tuple(b) for b in B_], .04, 6, 'rail')
        for i in range(n-1):
            a, b, c, d = Vector(A[i]), Vector(B_[i]), Vector(A[i+1]), Vector(B_[i+1]); m = max(2, round((c-a).length/.36)); [N.rod(tuple(a.lerp(c, j/m)+Vector((0, -.05, 0))), tuple(b.lerp(d, j/m)), .012, 3, 'rail') for j in range(1, m)]; [N.rod(tuple(a.lerp(b, t)+Vector((0, -.07, 0))), tuple(c.lerp(d, t)+Vector((0, -.07, 0))), .012, 3, 'rail') for t in (.2, .4, .6, .8)]
    y = FD-.25; net([(x, y, ZF+.2) for x in run(-5.1, 5.1, 3.4)], [(x*1.18, y-.25, ZF+1.35) for x in run(-5.1, 5.1, 3.4)])
    y = FDY(ZA)-.3; xs = run(-7.4, 9.1, 4.1); net([(x, y, ZA-.2) for x in xs], [(x*1.1, y-.1, ZA-1.7) for x in xs])
    for s in S_:
        for a, b, w in ((129.6, 124.0, .95), (117.0, 101.6, 1.0), (100.8, 86.2, 1.0), (-104.0, -117.3, 1.1)) if s > 0 else ((129.6, 121.5, .95), (117.0, 101.6, 1.0), (100.8, 86.2, 1.0), (-104.0, -117.3, 1.1)): zs = run(a, b, 4.6); net([(s*(E(s, z)+.1), FDY(z)-.22, z) for z in zs], [(s*(E(s, z)+w), FDY(z)-.5, z-(.35 if z < 0 else -.3)*0) for z in zs])
        p, q = (E(s, -121.3), -121.3), (E(s, ZA+.3), ZA+.3); l = math.dist(p, q); nx, nz = abs(q[1]-p[1])/l, -abs(p[0]-q[0])/l; pts = [(lerp(p[0], q[0], i/3), lerp(p[1], q[1], i/3)) for i in range(4)]; net([(s*(x+.1*nx), FDY(z)-.22, z+.1*nz) for x, z in pts], [(s*(x+1.5*nx), FDY(z)-.45, z+1.5*nz) for x, z in pts])
    W = P('Deck_Wings'); out.append(W)                                                      # the pierced plates folded out of her deck's edge right aft, narrower at the tip
    for s in S_:
        n, m = 20, 10; x0 = lambda z: E(s, z)+.14; x1 = E(s, -119)+5.75; z0, z1, t0, t1 = -117.6, -120.75, -119.35, -120.75; y = lambda t: lerp(12.1, 11.9, t); pt = lambda i, j, d=0: (s*lerp(x0(lerp(z0, z1, j/m)), x1, i/n), y(i/n)+d, lerp(lerp(z0, z1, j/m), lerp(t0, t1, j/m), i/n)); V = [pt(i, j) for i in range(n+1) for j in range(m+1)]; fs = [(i*(m+1)+j, i*(m+1)+j+1, (i+1)*(m+1)+j+1, (i+1)*(m+1)+j) for i in range(n) for j in range(m)]; W.add(V, fs+[f[::-1] for f in fs], 'grey')
        for d in (.008, -.008): [W.cube(.13, .012, .13*lerp(1, .6, i/n), *pt(i+.5, j+.5, d), 'dark') for i in range(n) for j in range(m)]
        W.tube([pt(0, 0), pt(n, 0), pt(n, m), pt(0, m)], .07, 7, 'rail', closed=True); [W.beam(pt(0, k, -.09), pt(n, k, -.06), .07, .12, 'grey') for k in (2.5, 5, 7.5)]; W.rod((s*(L.half(-117.0, 6.5)-.05), 7.4, -117.2), pt(n*.55, 1, -.08), .05, 6, 'rail')


# ---- the wall over her shelf, the shelf's walk ------------------------------------------------------------------------------------------------------------------------------
def panel_(p, s, z0, z1, y0, y1, n=2, mat='black', slats=0):
    "an opening in her side: dark, framed in a round bar, its shutters' edges"
    X = lambda z, y: s*(XW(s, z, y)+.03); c = [(X(z, y), y, z) for y, z in ((y0, z0), (y0, z1), (y1, z1), (y1, z0))]; p.add(c, [(0, 1, 2, 3), (3, 2, 1, 0)], mat); p.tube([(a+s*.02, b, d) for a, b, d in c], .06, 6, 'rail', closed=True); A, B, C, D = map(Vector, c); o = Vector((s*.03, 0, 0))
    [p.beam(tuple(A.lerp(B, i/n)+o), tuple(D.lerp(C, i/n)+o), .07, .08, 'grey') for i in range(1, n)]; [p.beam(tuple(A.lerp(D, j/slats)+o), tuple(B.lerp(C, j/slats)+o), .04, .05, 'dark') for j in range(1, slats)]
PGZ = (57.8, 40.1); FZ = (59.4, 41.7); SGZ = (62.0,)
def sides(out):
    H = P('Upper_Side'); H.crease = 26; out.append(H)
    for s in S_:
        Z = uq(set(run(Z2, Z1, 2.0))|{74.3, 72.8, 71, 67.6, 65.5, 64, 62.4, 48, 44.7, 21, 3.5})[::-1]
        def rows(z): a = YR(z); k = z > 48; return [(XL(z), SH-.06), (XL(z), a if k else 9.0), (XR(z) if k else lerp(XL(z), XR(z), .55), a+.005 if k else 9.02), (XR(z), a+.05 if k else 9.9), (XM(z), 11.1), (XT(z), U(z)+.03)]
        def rows2(z):
            if z > 48: return [(XL(z), SH-.06), (XL(z), YR(z)), (XR(z), YR(z)+.005), (lerp(XR(z), XM(z), .5), lerp(YR(z), 11.1, .5)), (XM(z), 11.1), (XT(z), U(z)+.03)]
            f = lambda y: lerp(XL(z), XR(z), (y-SH)/(9.9-SH)); return [(f(SH)-.0, SH-.06), (f(8.6), 8.6), (f(9.3), 9.3), (XR(z), 9.9), (XM(z), 11.1), (XT(z), U(z)+.03)]
        C = [[(s*x, y, z) for x, y in rows2(z)] for z in Z]; m = 6; H.add([v for c in C for v in c], [((i+1)*m+j, i*m+j, i*m+j+1, (i+1)*m+j+1)[::-s] for i in range(len(C)-1) for j in range(m-1)], 'grey')
        for z, sg in ((Z2, -1), (Z1, 1)):                                            # shut between the wall's end and her hull's own side
            r = [(x, y) for x, y in rows2(z)]; h = [(L.half(z+(-.03 if sg < 0 else .03), y), y) for y in [r[0][1]+.06]+run(8.4, 12.44, .6)]; q = [(s*(x-.03), y) for x, y in r]+[(s*(x-.3), y) for x, y in h[::-1]]; zz = z-sg*.0; fr = []
            A, B = [(s*(x+.0), y, z) for x, y in r], [(s*x, y, z) for x, y in h]; b0 = lin([(y, x) for x, y in h]); r0 = lin([(y, x) for x, y in r if 1]); yy = run(SH, 12.44, .5); V = [(s*r0(y), y, z) for y in yy]+[(s*b0(y), y, z) for y in yy]; n = len(yy); ff = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; H.add(V, ff+[f[::-1] for f in ff], 'grey')
        if s > 0: H.tube([(s*(XR(z)+.0), YR(z)+.03, z) for z in run(73.5, 48.5, 2)], .05, 6, 'grey')
        # the walk on her shelf
        G = H; we = lambda z: L.half(z, SH)
        runs = [(78.0, Z2)] if s > 0 else [(78.0, 50.5), (-9.6, Z2)]
        for a, b in runs:
            zs = uq({a, b}|set(run(a, b, 1.5))|{v for v in (75.3, 69.5, 65.5, 59.2, 49.7, 17.5) if b < v < a})[::-1]; F_ = [[(s*(XL(z)-.15), SH+.005, z), (s*(we(z)+.02), SH+.005, z)] for z in zs]; V = [v for r in F_ for v in r]; ff = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(zs)-1)]; H.add(V, [f[::-1] if s > 0 else f for f in ff], 'deck'); H.tube([(s*(we(z)+.01), SH-.04, z) for z in zs], .07, 6, 'grey')
            lines_on(H, [(s*(we(z)-.1), z) for z in zs if z < 77.6], SH+.005, h=1.0, wires=3, every=1.6)
        for z in (52, 46.3, 30, 14.5, -1.5): 
            if s > 0: G.push(T(s*(XL(z)+.05), SH+.06, z) @ RY(s*pi/2)); G.door(0, 0, .0, 'z+', .78, 1.7); G.pop()
        for z, v in ((37.0, 9.3), (25.6, 9.3), (17.1, 9.3), (10.2, 9.3), (5.6, 9.3), (22, 11.6), (8, 11.6), (-2.2, 11.6), (67, 11.2), (63.4, 11.2)):
            if s > 0: G.push(T(s*(XW(s, z, v)+.0), v, z) @ RY(s*pi/2)); G.port(0, 0, 0, 'z+', .16); G.pop()
        if s > 0: buoy_(G, XW(1, 14.6, 8.9)+.1, 8.95, 48.6); buoy_(G, XW(1, 9, 8.9)+.1, 8.95, 12.6)
        # scuttles and seams on the plating aft of it
        for z, v in ((-20.5, 10.1), (-31.5, 9.9), (-66.5, 9.9), (-72.0, 9.8), (-97.5, 9.9), (-100.5, 9.9)): scut_(H, L, s, z, v)
def buoy_(p, x, y, z): p.ring(.33, .08, x, y, z, 'x', 20, 7, 'rail')


# ---- her gun galleries: a rim bent round each gun, on its leaning posts ----------------------------------------------------------------------------------------------
def lobe(z, x=18.16, r=2.82, big=1.0):
    "the rim round one gun, from ahead: as her first tub's was read off the pictures"
    return [(x+a*r/2.82, z+b*big) for a, b in ((0, 2.55), (1.5, 2.15), (2.5, 1.15), (2.82, 0), (2.48, -1.05), (1.65, -2.05), (.75, -2.5), (0, -2.6))]
LX = {1: [20.15, 11.35, 3.6, -28.6, -35.75, -42.65, -80.65, -88.6], -1: [-14.9, -24.0, -34.9, -80.2, -87.5, -94.8]}
GP = [[(15.0, 28.7), (17.3, 28.7), (18.3, 28.1), (18.75, 27.0), (18.45, 26.0), (18.16, 25.5), *lobe(20.15), *lobe(11.35), *lobe(3.6), (18.13, -9.3), (18.6, -10.3), (20.3, -10.75), (21.25, -11.7), (21.4, -12.6), (21.0, -13.5), (19.9, -14.2), (17.6, -14.85)],
      [(17.5, -20.7), (18.5, -21.3), (19.4, -22.1), (19.5, -22.9), (19.2, -23.7), (18.3, -24.4), (18.1, -25.2), *lobe(-28.6, 18.1, 2.65), *lobe(-35.75, 18.05, 2.75), *lobe(-42.65, 18.05, 3.1), (17.6, -45.5)],
      [(15.6, -73.0), (18.2, -73.3), (18.8, -74.2), (18.75, -75.2), (17.8, -75.8), (17.3, -76.2), *lobe(-80.65, 17.3, 2.85), *lobe(-88.6, 17.25, 2.75, .95), (14.9, -91.5)]]
SIGHTS = {1: [(17.75, 27.0), (18.3, -22.85), (17.9, -74.6)], -1: [(15.9, -19.5), (15.85, -73.6)]}
def bay(z, x0=15.2): return lobe(z, x0, 2.75)
GS = [[(14.9, -10.9), (15.2, -11.4), *bay(-14.9), (16.3, -18.2), (16.95, -19.0), (16.95, -20.1), (16.2, -21.0), *bay(-24.0), (14.9, -27.0)], [(14.9, -31.9), *bay(-34.9), (14.9, -37.7)], [(14.9, -72.2), (16.4, -72.5), (16.95, -73.2), (16.95, -74.2), (16.2, -75.0), *bay(-80.2, 15.0), *bay(-87.5, 14.9), *bay(-94.8, 14.9), (14.3, -97.7)]]
def sight_(p, s, x, z):
    "a small director under its pale hood"
    p.lathe([(.5, 0), (.5, .08), (.3, .16), (.28, .7), (0, .72)], s*x, GU, z, 'y', 20, 'grey')
    with p.at(T(s*x, GU+1.35, z) @ RY(s*pi/2)): p.box(1.7, 1.05, 1.3, 0, 0, 0, .36, 'rail'); p.cube(.9, .32, .03, 0, .05, .66, 'black'); p.box(.6, .2, .5, 0, .54, -.1, .06, 'rail')
def galleries(out):
    G = P('Gun_Galleries'); G.crease = 32; out.append(G); T_ = P('Tub_Posts'); T_.crease = 34; out.append(T_)
    for s, K in ((1, GP), (-1, GS)):
        wi = lambda z: XW(s, z, 11.1)
        for q in K: lobed(G, q, GU, GU+.95, GU-.12, wi, s); G.tube(at_(sd(q, s), GU+.95), .05, 6, 'grey'); G.tube(at_(sd(q, s), GU-.1), .05, 6, 'grey')
        for i, z in enumerate(LX[s]):
            x = 18.75 if s > 0 and z > -70 else 17.95 if s > 0 else 15.9; G.lathe([(1.2, 0), (1.2, .03), (0, .03)], s*x, GU, z, 'y', 34, 'grey'); hd = (s*(x+1.0), GU-.15, z+.3)
            f = (16.6, 7.55) if s > 0 and z > Z2 else (L.half(z, 6.3 if z > -70 else 6.75)+.1, 6.3 if z > -70 else 6.75); ft = (s*f[0], f[1], z); strut(T_, hd, ft, .21, 'grey'); T_.lathe([(.5, -.05), (.5, .08), (.34, .2), (0, .2)], *ft, 'x' if s > 0 else '-x', 18, 'grey') if z < Z2 else T_.lathe([(.46, -.5), (.46, .1), (.3, .2), (0, .2)], s*f[0], 7.85, z, 'y', 18, 'grey')
            T_.lathe([(0, -.32), (.3, -.32), (.72, 0), (0, 0)], s*(x+.95), GU-.12, z+.3, 'y', 20, 'grey'); [G.beam((s*(wi(z+d)-.05), GU-.24, z+d), (s*(x+1.5), GU-.2, z+d*.6), .09, .22, 'grey') for d in (-1.8, 0, 1.8)]
            [G.box(.42, 1.25, .62, s*(wi(z+d)+.24), GU+.63, z+d, .03, 'rail') for d in (-.38, .32)]; [G.beam((s*(wi(z+d)+.46), GU+.1, z+d), (s*(wi(z+d)+.46), GU+1.2, z+d), .02, .03, 'grey') for d in (-.38, .32)]
        for x, z in SIGHTS[s]: sight_(G, s, x, z); w = L.half(z, 6.6) if z < Z2 else XL(z); strut(T_, (s*(x+.2), GU-.15, z), (s*(w+.02 if z < Z2 else w+2.2), 6.6 if z < Z2 else 7.95, z), .14, 'grey')
        for z in (15.5, 7.6, 7.0, -1.2, -4.6, -32.2, -39.3, -84.7) if s > 0 else (-29.6+9, -84.0, -91.2): x = 17.75 if s > 0 and z > -70 else 16.9 if s > 0 else 15.0; G.box(.36, .7, 1.25, s*(x-.05), GU+.36, z, .03, 'rail')
        for z in (-31.9, -84.9) if s > 0 else (-29.3, -90.9): G.rungs(s*(wi(z)+.02), GU, 12.5, z, 'x+' if s > 0 else 'x-', .5, .33, .1)
    # the main director to port in its round screen on the deep foot; the bridge of wood over it is her deck's edge
    sight(G, 19.35, GU, -12.45, pi/2, 1.62, 1.4, 1.2, 2.75); p = [[(lerp(15.0, 19.3, k)+r*math.cos(t), y, -12.4+r*math.sin(t)) for t in [2*pi*i/26 for i in range(26)]] for y, k, r in ((7.0, 0, .34), (7.5, .12, .36), (10.2, .93, .44), (10.88, 1.0, 1.1))]; T_.loft(p, 'grey')
    # the boat slung between two round davits under it, in her side
    for z in (-3.7, -10.9): T_.tube([(XW(1, z, 9)+.02, 10.6, z), (16.7, 10.72, z), (17.35, 10.45, z), (17.5, 10.0, z), (17.5, 7.3, z)], .1, 9, 'rail'); T_.rod((16.1, 10.7, z), (16.1, 9.0, z+(.5 if z < -8 else -.5)), .025, 5, 'rail')
    b = P('Side_Boat'); out.append(b); afloat(out, 'Slung_Boat', boat, 15.75, SH+.35, -7.25, 6.9, 1.75, .95, 0); [b.beam((15.2, SH, z), (16.3, SH+.36, z), .1, .3, 'dark') for z in (-5.4, -9.1)]; [b.cube(1.1, .36, .1, 15.75, SH+.18, z, 'dark') for z in (-5.4, -9.1)]
    # the closed boxes hung under her deck's edge, the raised bays forward
    for s in S_:
        def box_(q, y0, y1, fl=None, mat='grey'): o = sd(q, s); G.prism(o if sum(u[0]*v[1]-v[0]*u[1] for u, v in zip(o, o[1:]+o[:1])) > 0 else o[::-1], y0, y1, mat); [G.tube(at_(sd(q[1:-1], s), y), .045, 6, 'grey') for y in (y0+.03, y1-.03)]
        d = 0 if s > 0 else -1
        if s > 0: box_([(15.0, .3), (17.45, .3), (17.45, -9.3), (15.0, -9.3)], 11.98, 12.5); box_([(14.3, 36.0), (15.55, 36.0), (15.55, 32.6), (14.3, 32.6)], 9.6, 12.47)
        q = [(14.1, -93.6), (16.1, -93.6), (16.8, -94.4), (16.8, -102.5), (15.75, -103.3), (14.1, -103.3)] if s > 0 else [(14.0, -98.2), (15.3, -98.3), (15.3, -102.6), (14.6, -103.3), (14.0, -103.3)]; box_(q, 11.35, 12.47); [G.beam((s*(q[2][0]+.02), 11.4, z), (s*(q[2][0]+.02), 12.45, z), .04, .07, 'grey') for z in run(-95.5 if s > 0 else -99.2, -101.8, 1.6)]
        # open galleries: under her fore end, along her shoulder, before the guns
        for q, y0, y1 in (([(9.6, 123.5), (10.25, 123.3), (10.75, 122.6), (11.2, 119.2), (11.15, 118.5), (10.4, 118.2)], 11.75, 12.62), ([(13.3, 79.6), (14.9, 79.4), (15.1, 78.6), (15.3, 64.0), (15.0, 63.2), (14.0, 63.0)], 11.5, 12.45), ([(14.6, 52.7), (16.6, 52.6), (17.05, 51.9), (17.05, 45.0), (16.6, 44.4), (14.6, 44.3)], 11.62, 12.55)):
            if s < 0 and q[0][1] < 60: continue
            if s < 0 and 60 < q[0][1] < 90: q = [(a, b) for a, b in q[:3]]+[(15.2, 68.5), (14.9, 67.7), (14.0, 67.5)]
            lobed(G, q, y0+.1, y1, y0, lambda z: XW(s, z, 11.7), s); G.tube(at_(sd(q, s), y1), .045, 6, 'grey'); [G.beam((s*(a+.02), y0, b), (s*(a+.02), y1, b), .05, .07, 'grey') for a, b in q[1:-1]]
        if s > 0: [G.box(.5, .7, 1.3, 15.0, 12.0, z, .04, 'rail') for z in (75.0, 73.4, 69.5)]; G.box(1.2, .9, 1.2, 15.35, 11.98, 75.0, .1, 'grey')
        lamps_tower(G, s*14.4, 11.55, 78.9, 2.0, 'dark', s, (s*13.6, 11.6, 78.9)) if s > 0 else lamps_tower(G, s*14.4, 11.9, 79.9, 1.9, 'dark', s, (s*13.4, 12.2, 79.9))
    lamps_row(G, 1, (15.0, 11.75, 63.4), (19.0, 11.85, 65.0), 4, 'dark', .34); lamps_row(G, 1, (17.6, 11.0, -53.55), (21.0, 11.0, -53.6), 4, 'dark', .34); lamps_row(G, -1, (-14.6, 11.6, 56.0), (-18.6, 11.7, 57.0), 4, 'dark', .34)
    # the bulged box in her side behind her after tubs
    for s in S_:
        za = -42.55 if s > 0 else -25.0; R = []
        for y, a, b, x in ((11.35, 5.2, -5.2, 15.75), (10.2, 5.1, -5.1, 15.85), (9.1, 4.4, -4.2, 15.55), (8.35, 2.9, -2.6, 14.7), (8.0, 1.9, -1.6, 13.35)): w = lambda z: L.half(z, y)-.05; R.append([(s*w(za+a), y, za+a), (s*max(w(za+a), x-.5), y, za+a-.25), (s*x, y, za+a-.8), (s*x, y, za+b+.8), (s*max(w(za+b), x-.5), y, za+b+.25), (s*w(za+b), y, za+b)])
        G.loft(R if s > 0 else [r[::-1] for r in R], 'grey', caps=False); G.loft(R[::-1] if s > 0 else [r[::-1] for r in R[::-1]], 'grey', caps=False)
    # the masts' platforms and the railed links between the galleries
    def plat(s, q, y=10.9):
        f = sd(q+[(XW(s, z, 10.8)-.1, z) for z in (q[-1][1], q[0][1])], s); f = f if sum(u[0]*v[1]-v[0]*u[1] for u, v in zip(f, f[1:]+f[:1])) > 0 else f[::-1]; G.prism(f, y-.14, y-.005, 'grey', top=False); G.prism(f, y-.006, y, 'deck', bottom=False); G.tube(at_(sd(q, s), y-.07), .06, 6, 'grey'); lines_on(G, sd(q, s), y, h=1.0, wires=3, every=1.3)
        for z in run(q[0][1]-.4, q[-1][1]+.4, 2.0): w = XW(s, z, 10.5); G.front([(s*(w-.05), y-.14), (s*(w+1.9), y-.14), (s*(w-.05), y-1.3)][::s], .08, z, mat='grey')
    plat(1, [(15.2, -15.0), (17.4, -15.1), (18.3, -16.2), (18.6, -17.6), (18.3, -18.9), (17.6, -19.9), (17.5, -20.6)]); plat(1, [(17.5, -45.6), (16.8, -49.2), (17.9, -50.5), (17.9, -51.8), (17.4, -53.6), (16.4, -55.1)])
    plat(-1, [(15.2, -27.5), (17.0, -27.9), (17.6, -29.4), (17.2, -30.9), (15.3, -31.6)]); plat(-1, [(15.2, -56.4), (17.0, -57.2), (17.7, -59.2), (17.1, -61.0), (15.4, -61.6)])


# ---- the tubs of her 10 cm ------------------------------------------------------------------------------------------------------------------------------------------------
HY = 10.15; HR, HF = 11.52, 10.1; HA = {1: [(17.05, 57.8), (17.05, 40.1), (16.95, -60.3)], -1: [(16.3, 60.9), (15.95, -44.6), (15.75, -66.6)]}
def tubs(out):
    C = P('High_Angle_Tubs'); C.crease = 34; out.append(C)
    for s in S_:
        for i, (x, z) in enumerate(HA[s]):
            w = lambda v: XW(s, v, 10.6); d = ((-.9, 3.75), (2.2, 3.55), (3.35, 2.75), (3.62, 1.1), (3.55, -1.0), (3.2, -2.3), (2.1, -3.6), (.4, -4.3)); q = [(x+a, z+b) for a, b in d]; q = [(w(z+3.95)-.15, z+3.95)]+q+[(w(z-4.7)-.15, z-4.7)]; f = sd(q, s); ins = [(w(v)-.25, v) for v in run(z-4.7, z+3.95, 1.5)]; fl = sd(q+ins, s); fl = fl if sum(u[0]*v[1]-v[0]*u[1] for u, v in zip(fl, fl[1:]+fl[:1])) > 0 else fl[::-1]
            C.prism(fl, HY-.021, HY, 'deck', bottom=False); lean(C, f, HF-.1, f, HR, .05); [C.tube(at_(f, y), .055, 6, 'grey') for y in (HR, HF-.1)]; C.prism(fl, HF-.1, HF-.03, 'grey', top=False); [C.beam((s*(a+.03), HF-.08, b), (s*(a+.03), HR-.02, b), .05, .07, 'grey') for a, b in q[1:-1]]
            C.lathe([(2.1, 0), (2.1, .035), (0, .035)], s*x, HY, z, 'y', 44, 'grey'); [C.box(.5, 1.2, .9, s*(w(z+e)+.3), HY+.6, z+e, .03, 'rail') for e in (-3.1, 2.9)]
            if z > Z2:                                                                  # forward: a drum on her shelf, her side swelled out under it to a point
                fz = z+1.5; y1 = SH-.02; R = [[(s*(18.35-.9*0+(-1.15+r*math.cos(t))*1.0), y, fz+r*math.sin(t)) for t in [2*pi*k/32 for k in range(32)]] for y, r in ((y1, 1.25), (y1+.9, 1.22), (y1+1.7, 1.5), (HF-.08, 2.35))]; C.loft(R, 'grey'); n, m = 9, 20; cx = 18.4; R = []
                for a in range(n+1):
                    t = a/n; y = lerp(y1, 5.45, t); hz = 2.35*(1-t**1.5)+.12; rr = []
                    for b in range(m+1): g = pi*b/m; v = fz+hz*math.cos(g); hx = L.half(v, y)-.06; rr.append((s*(hx+max(0, (lerp(cx, L.half(fz, 5.5)+.1, t**.85)-hx))*math.sin(g)**.75), y, v))
                    R.append(rr)
                C.loft(R if s < 0 else [r[::-1] for r in R], 'grey', caps=False); top = [(a, c) for a, _, c in R[0]]; C.prism(top if sum(u[0]*v[1]-v[0]*u[1] for u, v in zip(top, top[1:]+top[:1])) > 0 else top[::-1], y1-.02, y1+.01, 'deck', bottom=False); C.tube(R[0], .05, 6, 'grey')
            else:                                                                       # aft: a foot swept up and out of her side, its shelf half way
                n, m = 12, 22; R = []; w0 = lambda v, y: L.half(v, y)-.06
                for a in range(n+1):
                    t = a/n; y = lerp(HF-.08, 4.75, t); k = (1-t)**1.25; hz = lerp(3.5, 2.5, min(1, t/.32)) if t < .32 else 2.25*(1-((t-.32)/.68)**1.3)+.14; cz = lerp(z-.2, z+.5, t); rr = []
                    for b in range(m+1): g = pi*b/m; v = cz+hz*math.copysign(abs(math.cos(g))**.8, math.cos(g)); rr.append((s*(w0(v, y)+max(0, lerp(w0(cz, y)+.02, x+2.6, k)-w0(v, y))*math.sin(g)**.7), y, v))
                    R.append(rr)
                C.loft(R if s < 0 else [r[::-1] for r in R], 'grey', caps=False); C.tube([(a_+s*.02, b_, c_) for a_, b_, c_ in R[5]], .05, 6, 'grey'); C.tube([(a_+s*.02, b_, c_) for a_, b_, c_ in R[8]], .035, 5, 'grey')


# ---- her wireless masts, the crane at her deck's edge ------------------------------------------------------------------------------------------------------------------------
MASTS = {1: [(17.35, -17.7), (16.95, -52.05)], -1: [(16.5, -29.6), (16.5, -59.3)]}
def masts(out):
    M_ = P('Wireless_Masts'); out.append(M_); W = P('Mast_Aerials'); out.append(W)
    for s in S_:
        Q = []
        for x, z in MASTS[s]:
            yt, yy = wmast(M_, s*x, 10.95, z, 15.95, s); Q.append((s*x, yy, z))
        for e in (-1.4, 0, 1.4): W.rod((Q[0][0]+e, Q[0][1], Q[0][2]), (Q[1][0]+e, Q[1][1], Q[1][2]), .016, 3, 'rail')
        for (x, y, z), d in ((Q[0], 13 if s > 0 else 12), (Q[1], -12)): [W.rod((x+e, y, z), (s*(E(s, z+d)+.1)+e*.3, FD-.1, z+d), .016, 3, 'rail') for e in (-1.4, 1.4)]
    x, z = 16.75, -84.75; M_.lathe([(.42, 0), (.42, .1), (.28, .3), (.24, 10.4), (.3, 10.5), (.3, 10.75), (0, 10.8)], x, GU, z, 'y', 18, 'grey'); a, b = Vector((x, 15.0, z-.3)), Vector((x-.1, 23.3, -98.3)); n = 18
    for dx, dy in ((-.28, -.2), (.28, -.2), (0, .32)): M_.tube([tuple(a+Vector((dx, dy, 0))), tuple(b+Vector((dx*.4, dy*.4, 0)))], .055, 6, 'grey')
    c = lambda t, k: a.lerp(b, t)+Vector(((-.28, .28, 0)[k], (-.2, -.2, .32)[k], 0))*lerp(1, .4, t); [[M_.rod(tuple(c(i/n, k)), tuple(c((i+1)/n, (k+1) % 3)), .03, 4, 'grey') for k in range(3)] for i in range(n)]; [M_.rod(tuple(c(i/n, k)), tuple(c(i/n, (k+1) % 3)), .025, 4, 'grey') for i in range(n+1) for k in range(3)]
    M_.rod((x, 21.5, z), tuple(b), .02, 4, 'rail'); M_.rod((x, 21.5, z), tuple(a.lerp(b, .55)), .02, 4, 'rail'); M_.ring(.2, .05, *b, 'x', 14, 6, 'rail'); M_.rod(tuple(b), (b.x, 20.6, b.z), .02, 4, 'rail'); M_.box(.2, .35, .2, b.x, 20.5, b.z, .04, 'dark')


# ---- her shut-in bow, the strakes along her side -------------------------------------------------------------------------------------------------------------------------------
def on_side(s, z, y, d=.02):
    a = math.atan2(-(L.half(z+.5, y)-L.half(z-.5, y)), 1.0); b = math.atan2(L.half(z, y+.35)-L.half(z, y-.35), .7); return T(s*(L.half(z, y)+d), y, z) @ RY(s*(pi/2-a) if s > 0 else -(pi/2-a)) @ RX(b)
def bow(out):
    F = P('Bow'); F.crease = 34; out.append(F)
    for s in S_:
        def port2(z0, z1, y0, y1):                                         # a pair of round-cornered openings side by side, the bollards to be seen in them
            m = (z0+z1)/2; w = abs(z0-z1)/2-.12
            for c in ((z0+m)/2, (z1+m)/2):
                hh, n, k = y1-y0, 9, 8; G_ = []
                for j in range(k+1):
                    v = -1+2*j/k; cut = .2*max(0, (abs(v)-.7)/.3)**2; G_ += [(s*(L.half(z, (y0+y1)/2+v*hh/2)+.025), (y0+y1)/2+v*hh/2, z) for z in [c-(w/2-cut)*(-1+2*i/n) for i in range(n+1)]]
                f_ = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)]; F.add(G_, f_+[q[::-1] for q in f_], 'black'); rim = [G_[i] for i in range(n+1)]+[G_[j*(n+1)+n] for j in range(1, k)]+[G_[k*(n+1)+i] for i in range(n, -1, -1)]+[G_[j*(n+1)] for j in range(k-1, 0, -1)]; F.tube([(x+s*.02, y, z) for x, y, z in rim], .05, 6, 'rail', closed=True); A_ = lambda z, y: (s*(L.half(z, y)+.04), y, z); F.beam(A_(c, y0+.06), A_(c, y1-.06), .05, .07, 'grey')
        port2(125.5, 122.9, 9.0, 10.25); port2(109.3, 105.9, 8.65, 10.25)
        # the half-round look-out hung on her shoulder under the deck, its band of windows
        zc, xw = 82.7, lambda y: L.half(82.7, y); r = [(zc+2.25*math.cos(t), 2.0*math.sin(t)**.7 if 0 < t < pi-1e-6 else 0) for t in [pi*i/16 for i in range(17)]]; base = 12.75
        ringy = lambda y, k: [(s*(max(L.half(z, y)-.04, 0)*(1 if e < .01 else 0)+(0 if e < .01 else max(L.half(z, y)-.04, lerp(L.half(z, y), base+e, k)))), y, z) for z, e in r]
        R = [ringy(y, k) for y, k in ((10.0, .15), (10.25, .8), (10.45, 1), (11.5, 1))]; F.loft(R if s < 0 else [q[::-1] for q in R], 'grey', caps=False); A, B_ = ringy(11.5, 1), ringy(12.15, 1); n = 17; F.add(A+B_, [f for i in range(n-1) for f in ((i, i+1, n+i+1, n+i), (n+i, n+i+1, i+1, i))], 'glass'); F.add([(x*.995, y, z) for x, y, z in A+B_], [f for i in range(n-1) for f in ((i, i+1, n+i+1, n+i), (n+i, n+i+1, i+1, i))], 'black'); [F.beam(a, b, .07, .09, 'grey') for a, b in zip(A[1:-1:2], B_[1:-1:2])]; R = [B_, ringy(12.47, 1)]; F.loft(R if s < 0 else [q[::-1] for q in R], 'grey', caps=False); [F.tube(q, .045, 6, 'grey') for q in (ringy(10.45, 1), A, B_)]
        for z, v in ((103.3, 10.96), (98, 9.34), (94.2, 9.39), (88.2, 9.46), (79.6, 9.48), (100.8, 10.9), (116.5, 9.6), (113.2, 9.5)): scut_(F, L, s, z, v)
        # the two strakes: one from her stem to her fore lift, the next from there to a little abaft her island, the third to her stern
        K = [(128.0, 9.0), (126.4, 8.45), (123.9, 8.5), (117.4, 7.95), (106, 7.5), (98, 7.3), (84.4, 7.3), (81.2, 7.44), (78, 6.25), (74.5, 6.1), (68.7, 6.0), (59, 5.7), (51, 5.5), (43, 5.55), (30, 5.4), (-6, 5.4), (-13.5, 5.4), (-16.5, 4.82), (-36, 4.82), (-60, 4.84), (-76, 4.88), (-87.5, 4.66), (-97.6, 4.2), (-107, 4.0), (-115.5, 4.0), (-123, 4.18), (-126.8, 4.16), (-129.4, 4.15)]; q = []
        for (a, h), (b, k) in zip(K, K[1:]): m = max(1, round((a-b)/1.6)); q += [(lerp(a, b, i/m), lerp(h, k, i/m)) for i in range(m)]
        q.append(K[-1]); F.tube([(s*(L.half(z, v)+.01), v, z) for z, v in q], .11, 7, 'grey')
        with F.at(on_side(s, 122.2, 6.35, .05)): F.lathe([(.5, 0), (.48, .06), (.36, .08), (0, .02)], 0, .25, -.02, 'z', 24, 'grey'); F.cube(.5, .5, .03, 0, .25, .03, 'black'); F.beam((0, .5, .18), (0, -.95, .18), .28, .26, 'dark'); [F.tube([(0, -1.05, .2), (e*.75, -.75, .24), (e*1.2, .2, .2)], .17, 8, 'dark') for e in S_]; F.beam((-1.15, -.98, .2), (1.15, -.98, .2), .26, .24, 'dark')
        for z, a, b in ((23.1, .9, 2.6),): [F.tube([(s*(L.half(z, y)-.02), y, z-.2), (s*(L.half(z, y)+.14), y, z-.2), (s*(L.half(z, y)+.14), y, z+.2), (s*(L.half(z, y)-.02), y, z+.2)], .018, 4, 'rail') for y in run(a, b, .4)]
    for y in (9.4,): pass


# ---- her quarterdeck under the deck's after end --------------------------------------------------------------------------------------------------------------------------------
GQ = 9.05; QG = [(2.55, -126.9), (-2.55, -126.9)]
def quarterdeck(out):
    F = P('Quarterdeck'); F.crease = 34; out.append(F); u = lambda x, z: L.deck(x, z); w = L.half(ZB+.05, 7)
    q = [(x, y) for x, y in [(L.half(ZB+.05, y)-.03, y) for y in (6.45, 7.6, 9, 10.2, 11.4, 12.46)]]; f = [(x, y) for x, y in q]+[(-x, y) for x, y in q[::-1]]; F.front(f, .1, ZB-.04, mat='grey')
    with F.at(T(0, 0, ZB-.1) @ RY(pi)): [F.door(x, u(6, ZB-.5)+.1, 0, 'z+', .9, 1.9) for x in (-8.6, -3.4, 3.4, 8.6)]; [F.port(x, 8.3, 0, 'z+', .18) for x in (-10.2, -6.8, -1.5, 1.5, 6.8, 10.2)]; F.cube(3.4, 2.6, .04, 0, 10.9, .0, 'dark'); [F.beam((lerp(-1.7, 1.7, i/6), 9.6, .04), (lerp(-1.7, 1.7, i/6), 12.2, .04), .06, .08, 'grey') for i in range(7)]; F.tube([(-1.72, 9.58, .05), (1.72, 9.58, .05), (1.72, 12.2, .05), (-1.72, 12.2, .05)], .05, 6, 'rail', closed=True)
    for s in S_:
        h = [(s*11.5, 9.0), (s*14.0, 9.1), (s*14.5, 10.5), (s*14.7, 12.46), (s*11.5, 12.46)]; F.front(h[::s], .1, ZB-1.0, mat='grey') if False else None
        # the shelf a deck up where her side runs out to her after house: a stage and its rail
        o = [(10.9, -103.55), (11.3, -105.4), (7.0, -105.5), (7.0, -103.55)]; oo = sd(o, s); oo = oo if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(oo, oo[1:]+oo[:1])) > 0 else oo[::-1]; F.prism(oo, 9.3, 9.42, 'grey', top=False); F.prism(oo, 9.42, 9.43, 'deck', bottom=False); lines_on(F, [(s*11.1, -103.8), (s*11.2, -105.3), (s*7.1, -105.4)], 9.43, h=1.0, wires=3, every=1.2); F.stairs((s*8.2, u(8, -108.2)+.02, -108.4), (s*8.2, 9.42, -105.5), .75)
        # the great raking legs under her deck
        for (x0, y0, z0), (x1, y1, z1), a, b in (((7.9, 0, -113.95), (8.9, U(-113)-.03, -112.9), .55, .8), ((5.9, 0, -121.0), (7.7, U(-122)-.03, -122.0), .5, .75)):
            y0 = u(x0, z0)-.02; pillar_(F, (s*x0, y0, z0), (s*x1, y1, z1), a*.7, a, a, b*1.5, 24, .3); F.box(a*2.2, .1, a*2.8, s*x0, y0+.05, z0, .03, 'grey'); [F.beam((s*(x0+a*.72), y0, z0+e*a*.5), (s*(x1+a*1.0), y1-.05, z1+e*a*.8), .05, .08, 'grey') for e in (-1, 0, 1)]
        F.lathe([(.5, 0), (.5, .06), (.26, .16), (.24, GQ-.12-u(4.6, -124.2))], s*4.6, u(4.6, -124.2), -124.2, 'y', 20, 'grey'); F.lathe([(.4, 0), (.4, .06), (.22, .14), (.2, GQ-.12-u(2.4, -127.9))], s*2.4, u(2.4, -127.9), -127.9, 'y', 20, 'grey')
        lines_on(F, [(s*(L.edge(z)-.12), z) for z in run(ZB-1.0, -128.6, 1.7)], lambda x, z: sheer(z), h=1.0, wires=3, every=1.7); F.tube([(s*(L.edge(z)+.015), sheer(z)-.01, z) for z in run(ZB-.1, -128, 1.4)+[-129, -130, -130.7]], .06, 6, 'grey')
        bitts_(F, s*8.3, u(8.3, -117.8), -117.8, -s*.16); bitts_(F, s*5.3, u(5.3, -125.6), -125.6, -s*.5); F.box(.8, .6, 2.0, s*9.1, u(9, -110.6)+.28, -106.6, .06, 'rail') if False else None
        with F.at(T(s*6.6, u(6.6, -118.6), -118.7)): F.lathe([(0, -.55), (.62, -.55), (.62, -.5), (.38, -.5), (.44, -.45), (.44, .45), (.38, .5), (.62, .5), (.62, .55), (0, .55)], 0, .82, 0, 'z', 22, 'canvas'); [F.beam((e*.45, 0, v), (0, .82, v), .08, .08, 'dark') for e in S_ for v in (-.62, .62)]
    # the after guns' platform: a slope down from under her deck, then level to her stern in a bulwark
    o = [(6.0, -120.6), (5.85, -123.5), (5.4, -126.5), (4.5, -129.0), (3.4, -130.5), (2.6, -130.95), (0, -131.05)]; d = o+[(-x, z) for x, z in o[-2::-1]]; g = d if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(d, d[1:]+d[:1])) > 0 else d[::-1]; F.prism(g, GQ-.16, GQ-.005, 'grey', top=False); F.prism(g, GQ-.006, GQ, 'deck', bottom=False); F.tube(at_(g, GQ-.08), .07, 6, 'grey', closed=True)
    q = d[1:-1]; lean(F, q, GQ-.16, [(x*1.015, z) for x, z in q], GQ+.95, .05); F.tube(at_([(x*1.015, z) for x, z in q], GQ+.95), .05, 6, 'grey'); [F.lathe([(1.2, 0), (1.2, .03), (0, .03)], x, GQ, z, 'y', 32, 'grey') for x, z in QG]
    [F.beam((-a, GQ-.3, z), (a, GQ-.3, z), .1, .28, 'grey') for z, a in ((-121.4, 5.8), (-124.2, 5.6), (-127.0, 5.0), (-129.4, 4.0))]
    V = [(s*x, y, z) for x, y, z in ((7.0, 10.3, -115.5), (6.0, GQ, -120.7)) for s in (-1, 1)]; V += [(x, y-.14, z) for x, y, z in V]; F.add(V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 2, 6, 4), (1, 5, 7, 3), (0, 4, 5, 1), (2, 3, 7, 6)], 'grey'); [lines_on(F, [(s*6.9, -115.6), (s*6.0, -120.5)], lambda x, z: lerp(10.3, GQ, (-115.5-z)/5.2), h=.95, wires=3, every=1.2) for s in S_]; [F.lathe([(.3, 0), (.3, .06), (.18, .14), (.17, 10.2-u(5.8, -115.9))], s*5.8, u(5.8, -115.9), -115.9, 'y', 18, 'grey') for s in S_]
    h = [(4.9, -117.2), (4.9, -123.2), (-4.9, -123.2), (-4.9, -117.2)]; F.prism(ring_([(-x, z) for x, z in h]), GQ-.0, U(-121)+.45, 'grey', bottom=True) if False else None
    V = [(x, y, z) for x in (-4.9, 4.9) for y, z in ((GQ-.02+1.0, -117.2), (GQ-.02, -120.8), (GQ-.02, -123.2), (U(-123.2)+.04, -123.2), (U(-120)+.04, -120), (U(-117.2)+.04, -117.2))]; F.add(V, [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6), (2, 8, 9, 3), (0, 5, 11, 6), (0, 6, 7, 1), (1, 7, 8, 2)], 'grey')
    with F.at(T(0, 0, -123.22) @ RY(pi)): [F.door(x, GQ+.06, 0, 'z+', .72, 1.55) for x in (-2.6, 2.6)]; [F.port(x, GQ+1.3, 0, 'z+', .16) for x in (-4.1, -1.0, 1.0, 4.1)]
    for s in S_: [F.port(s*4.9, 10.5, z, 'x+' if s > 0 else 'x-', .16) for z in (-119.0, -121.4)]
    winch(F, 0, u(0, -119.5), -119.5, pi); F.lathe([(.85, 0), (.85, .12), (.5, .25), (.45, .7), (.75, .95), (.75, 1.1), (0, 1.15)], 0, u(0, -125.3), -125.3, 'y', 28, 'rail'); F.tube([(0, GQ, -130.8), (0, 12.9, -131.3)], .05, 8, 'rail')
    B = P('Boats'); out.append(B)
    for x in (2.6, -2.6): cradle(B, x, u(x, -112.4), -112.2, 9.0, 7.1-u(x, -112.4)+.1); afloat(out, 'Launch', picket, x, 7.1, -112.4, 12.4, 2.8, 1.3, pi)
    for s in S_: cradle(B, s*9.0, u(8.5, -108.2), -108.2, 7.4, .4); afloat(out, 'Boat', boat, s*9.0, u(8.5, -108)+.3, -108.2, 7.8, 2.1, 1.1, pi)


def afloat(out, name, f, x, *a):
    "a boat as a piece of her own, turned to face out by herself"
    from kit import turn_out
    b = P(name+('_P' if x > 0 else '_S')); out.append(b); f(b, x, *a); turn_out(b); b.sided = True


PARTS = [flight_deck, nets, sides, galleries, tubs, sponson, masts, bow, quarterdeck, island, bridge, air_deck, after_block, fore_tub, funnel, signal_mast]
