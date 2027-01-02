"""Steel Currents: Naval Battles. The Shinano over her hull, traced off the owner's five pictures of her (2 Jan 2027): every outline here was read through the cameras solved for them. Her
island first, stage by stage, with the funnel that leans away from it and her tripod, then her flight deck with the notches in its edge over her guns, her galleries and the posts under them, the
brackets her 12.7 cm stand on, her rocket shelves, her bow and her stern. What no picture shows (most of her starboard side under the deck) is worked out from her port side. Metres: x port, y
over the water, z from her middle; an outline marked outboard is given for starboard with x positive. `shinano.py` puts her together."""
from ijncv_up import *
from kriegsmarine import cradle
from shinano_form import L, sheer, TOPZ, Z1, Z2, ZB, GT, FC, QD, E_, _wtop
from stepform import lin
from repulse_up import picket, boat
from soryu_up import uq, ring_, line_
from shokaku_up import lean, hatch, hatch_z, sight
from taiho_up import afloat, glasses, drum

FD = 14.14; ZF, ZA = 125.8, -125.5; ZH = -115.4
FDY = lin([(ZF, 13.2), (125.2, 13.42), (124.5, 13.6), (123, 13.85), (120.5, 14.02), (116, FD), (-107, FD), (-112, 14.08), (-116, 13.95), (-120, 13.72), (-123.5, 13.5), (ZA, 13.32)])
EPQ = [(ZF, 9.7), (124.4, 11.2), (121, 11.35), (116.9, 11.6), (112.8, 12.5), (108.3, 13.0), (103.6, 13.65), (96, 14.8), (86, 15.5), (80.2, 16.1), (71.6, 16.95), (64.3, 17.6), (58, 18.7), (49.2, 19.65), (46, 20.1), (44, 20.1), (43, 17.55), (38.7, 17.55), (37.7, 20.1), (27.6, 20.1), (26.6, 17.55), (22.4, 17.55), (21.4, 20.1), (11, 20.05), (-2, 19.9), (-17, 19.8), (-30, 19.7), (-44, 19.8), (-60, 20.05), (-72, 19.7), (-84, 18.6), (-88, 18.1), (-99.4, 17.4), (-109, 16.6), (-118, 15.65), (ZA, 14.6)]
ESQ = [(ZF, 10.4), (124.5, 11.0), (120, 11.1), (116, 11.3), (108.3, 12.7), (103.6, 13.4), (96, 14.6), (86, 15.5), (78, 16.3), (70.9, 17.4), (69.2, 17.5), (68.2, 14.25), (64.4, 14.25), (63.3, 17.7), (57.7, 19.1), (50, 20.0), (36, 20.2), (24.5, 20.1), (22.4, 18.92), (-22.6, 18.92), (-24.2, 20.0), (-31, 20.1), (-44, 20.2), (-60, 19.9), (-74, 19.6), (-85, 18.9), (-97, 18.2), (-109.5, 16.6), (-119, 15.7), (ZA, 15.0)]
EP, ES = lin(EPQ), lin(ESQ); U = lambda z: FDY(z)-.5
def E(s, z): return (EP if s > 0 else ES)(z)
KN = sorted({z for z, _ in EPQ+ESQ}|{-107, -112, -116, -120, -123.5, 123, 125.2}); LIFTS = [(0, 7.5, 59.4, 73.4), (0, 6.6, -109.8, -95.8)]
IZ0, IZ1 = -24.2, 24.5                                                                          # along her, what is the island's
GF, GR = 10.85, 11.85                                                                           # her galleries' floor and rim

# ---- the wall over her galleries: its foot on her hull's head, its top under her deck's edge; over the quarterdeck the same wall on a floor of its own -------------------------
_in = lin([(ZB-E_, 16.3), (-100, 16.05), (-106, 15.1), (-111, 14.9), (-115, 14.0), (-123.3, 13.4)])
def XF(z): return _wtop(z) if z >= ZB else _in(z)
def XW(s, z, y):
    if y <= GT and z >= ZB: return L.half(z, y)
    a = XF(z); return lerp(a, max(a, E(1 if s > 0 else 1, z)-.25 if z > 46 or z < -70 else 19.7), max(0, min(1, (y-GT)/2.85)))
def XN(s, z, y):
    "the same, drawn in where her deck's edge is notched"
    return min(XW(s, z, y), lerp(XF(z), E(s, z)-.18, max(0, min(1, (y-GT)/2.85)))) if not (s < 0 and IZ0 < z < IZ1) else min(XW(s, z, y), 18.8)
def ccw(o): return o if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(o, o[1:]+o[:1])) > 0 else o[::-1]
def turnaway(s): return s*pi/2
def cup(p, s, x, z, y, r=.95, h=1.0, foot=None):
    "a sight in a round tub of its own"
    p.lathe([(r*.62, -.35), (r, 0), (r, h), (r-.05, h), (r-.05, .03), (0, .03)], s*x, y, z, 'y', 30, 'grey'); p.tube([(s*x+r*math.cos(t), y+h, z+r*math.sin(t)) for t in [2*pi*i/30 for i in range(30)]], .035, 5, 'grey', closed=True); eye_(p, s*x, y+.02, z, s*pi/2)
def eye_(p, x, y, z, yaw, h=1.1):
    "a light guns' sight on its post"
    p.lathe([(.26, 0), (.26, .06), (.1, .14), (.085, h-.12), (.14, h-.06), (0, h-.04)], x, y, z, 'y', 14, 'grey')
    with p.at(T(x, y+h, z) @ RY(yaw)): p.box(.34, .26, .42, 0, .06, 0, .04, 'grey'); p.ring(.16, .018, 0, .32, .2, 'z', 16, 5, 'dark'); p.rod((-.16, .32, .2), (.16, .32, .2), .008, 3, 'dark'); [p.beam((e*.17, .05, -.1), (e*.36, -.05, -.34), .04, .05, 'dark') for e in S_]; p.lathe([(.05, 0), (.05, .5), (.07, .52), (0, .54)], -.24, .04, -.1, 'z', 10, 'dark')


# ---- her island: outlines outboard positive --------------------------------------------------------------------------------------------------------------------
NF = 18.62; LR, NT, MR, TD, TB = 16.35, 20.45, 21.6, 22.95, 23.95                                          # the low houses' roof, the fore block's wall head, the main house's roof, her top deck, its bulwark
PW, SW = 18.95, 24.9
AE_ = [(SW, -11.6), (24.75, -13.0), (24.1, -14.1), (22.9, -14.4), (21.3, -14.25), (20.0, -13.7), (19.2, -12.9), (PW, -12.1)]                                      # the round after corner
TW = [(18.95, 8.0), (19.05, 9.6), (19.25, 10.7), (19.65, 12.15), (24.1, 12.2), (24.6, 11.2), (SW, 9.6), (SW, 8.0)]                                             # the bridge tower
FB = [(PW, 8.0), (19.05, 9.6), (19.25, 10.7), (19.68, 12.17), (20.8, 14.3), (23.45, 14.3), (23.7, 12.17), (23.7, 8.0)]                                                                                  # the fore block
def island(out):
    B = P('Island'); B.crease = 30; out.append(B); X = -PW
    # the low house forward with her main director at its head, its roof a railed deck
    lo = [(PW, 8.0), (PW, 19.3), (19.3, 20.2), (21.7, 20.2), (23.4, 19.3), (SW, 17.2), (SW, 8.0)]; B.prism(ring_(lo), FD-.03, LR, 'grey', bottom=False); B.prism(ring_(lo), LR, LR+.01, 'deck', bottom=False); [B.tube(at_(line_(lo), y), .045, 6, 'grey') for y in (LR-.03, FD+.05)]
    for z in (18.5, 10.6, 6.6): B.port(X, 15.6, z, 'x+', .16)
    hatch(B, X+.01, 14.5, 15.95, 12.0, 12.7); B.tube([(X+.02, FD, 9.5), (X+.02, LR, 9.5)], .02, 5, 'grey')
    for d in (-.22, .22): B.tube([(X+.12, FD+.05, 16.85+d), (X+.12, LR+.9, 16.85+d), (X-.25, LR+.95, 16.85+d)], .025, 5, 'rail')
    [B.rod((X+.12, y, 16.63), (X+.12, y, 17.07), .016, 4, 'rail') for y in run(FD+.3, LR, .31)]; buoy_(B, X+.06, 15.5, 14.6)
    lines_on(B, [(-19.03, z) for z in run(17.0, 8.3, 1.45)], LR+.01, h=1.0, wires=3, every=1.45); lines_on(B, [(-24.8, z) for z in run(16.9, 13.9, 1.5)], LR+.01, h=1.0, wires=3, every=1.45)
    sight(B, -20.5, FD, 20.5, .0, 1.55, 2.95, 1.16, 2.65)
    q = [(20.85, 21.9), (21.8, 22.3), (22.7, 22.0), (23.3, 21.2), (23.4, 20.2)]; B.prism(ring_([(20.0, 20.0)]+q), FD, FD+.02, 'deck'); lines_on(B, line_(q), FD+.02, h=1.0, wires=2, every=1.0)                                             # the small round stage before its drum
    # the tub with the sights in, standing on that roof
    tb = [(20.45, 15.05), (20.85, 16.3), (22.7, 16.2), (22.9, 14.2), (20.45, 14.2)]; B.prism(ring_(tb), LR, 17.55, 'grey', bottom=False); B.prism(ring_(tb), 17.55, 17.56, 'deck', bottom=False); w = tb[-1:]+tb[:4]; lean(B, line_(w), 17.5, line_(w), 18.6, .05); B.tube(at_(line_(w), 18.6), .04, 6, 'grey'); eye_(B, -21.3, 17.56, 15.5, .2); eye_(B, -22.2, 17.56, 15.4, -.3)
    for d in (-.2, .2): B.tube([(-20.3, LR, 14.75+d), (-20.3, 18.7, 14.75+d)], .025, 5, 'rail')
    [B.rod((-20.3, y, 14.55), (-20.3, y, 14.95), .016, 4, 'rail') for y in run(LR+.3, 18.5, .31)]
    # the fore block: an oblique face to port, a flat front, its roof pitched up to the tower behind it
    B.prism(ring_(FB), LR, NT, 'grey', bottom=False); V = [(-20.8, NT, 14.3), (-23.45, NT, 14.3), (-23.7, NT, 12.16), (-19.68, NT, 12.16), (-19.68, 21.05, 12.16), (-23.7, 21.05, 12.16)]; f = [(0, 1, 5, 4), (0, 4, 3), (1, 2, 5)]; B.add(V, f+[g[::-1] for g in f], 'grey'); B.tube(at_(line_(FB[3:7]), NT), .035, 6, 'grey')
    for a in (21.4, 22.2, 23.0): B.cube(.55, .13, .04, -a, 20.1, 14.31, 'black'); B.cube(.64, .03, .07, -a, 20.19, 14.32, 'grey')
    for t in (.3, .72): a, b = lerp(20.8, 19.76, t), lerp(14.3, 12.17, t); B.push(T(-a, 20.1, b) @ RY(math.atan2(14.3-12.17, 20.8-19.76))); B.cube(.72, .13, .05, 0, 0, .0, 'black'); B.cube(.8, .03, .08, 0, .09, 0, 'grey'); B.pop()
    for a, z in ((20.42, 13.5), (20.03, 12.7)): B.push(T(-a, 17.9, z) @ RY(math.atan2(14.3-12.17, 20.8-19.76))); B.port(0, 0, 0, 'z+', .15); B.pop()
    for z, y in ((8.3, 17.9), (7.4, 17.9), (8.35, 20.04), (5.4, 20.04)): B.port(X, y, z, 'x+', .15)
    # the tower's wall under her wheelhouse, and the main house from it right aft to its round corner
    B.prism(ring_(TW), LR, 20.75, 'grey', bottom=False); body = [(PW, 8.0), (SW, 8.0)]+AE_; lowb = body[:2]+AE_[:4]+[(20.9, -14.3), (PW, -14.15)]; nic = body[:2]+AE_[:4]+[(20.75, -14.1), (20.75, -12.5), (PW, -12.5)]; B.prism(ring_(lowb), FD-.03, NF, 'grey', bottom=False); B.prism(ring_(nic), NF-.02, 20.5, 'grey', bottom=False, top=False); B.prism(ring_(body), 20.5, MR, 'grey', bottom=True); B.prism(ring_(body), MR, MR+.01, 'deck', bottom=False); B.tube(at_(line_(body[:1]+body[1:][::-1][:-1]), MR-.03), .045, 6, 'grey'); [B.tube(at_(line_([(PW, 8.0), (PW, -12.1)]), y), .018, 5, 'grey') for y in (LR, 18.6)]
    for z in (10.65,): B.push(T(-19.24, 17.9, z) @ RY(pi/2-.18)); B.port(0, 0, 0, 'z+', .15); B.port(0, 2.14, .0, 'z+', .15); B.pop()
    # her starboard wall, which no picture shows: the scuttles of its port side, a door, a ladder
    X2 = -SW
    for z, y in ((9.0, 17.9), (6.6, 17.9), (-.5, 17.9), (-3.5, 17.9), (-9.0, 17.9), (6.0, 20.04), (1.5, 20.04), (-5.0, 20.04), (-9.5, 20.04), (4.5, 15.6), (-2.5, 15.6), (-7.5, 15.6)): B.push(T(X2, y, z) @ RY(-pi/2)); B.port(0, 0, 0, 'z+', .15); B.pop()
    for z in (2.0, -9.6): B.push(T(X2, FD+.06, z) @ RY(-pi/2)); B.door(0, 0, 0, 'z+', .7, 1.6); B.pop()
    for d in (-.22, .22): B.tube([(X2-.13, FD+.05, -5.0+d), (X2-.13, MR+.7, -5.0+d), (X2+.25, MR+.75, -5.0+d)], .025, 5, 'rail')
    [B.rod((X2-.13, y, -5.22), (X2-.13, y, -4.78), .016, 4, 'rail') for y in run(FD+.3, MR+.6, .31)]
    # the barred openings her fans breathe by
    for a, b, n in ((-2.3, -6.2, 4), (-7.5, -10.3, 3)):
        B.cube(.03, 1.95, abs(b-a), X+.0, 17.48, (a+b)/2, 'black'); B.tube([(X+.03, y, z) for y, z in ((16.5, a), (16.5, b), (18.45, b), (18.45, a))], .05, 6, 'grey', closed=True); [B.beam((X+.03, 16.5, lerp(a, b, i/n)), (X+.03, 18.45, lerp(a, b, i/n)), .06, .08, 'grey') for i in range(1, n)]
        m = round(abs(b-a)/.2); k = 10; W_ = abs(b-a)
        for i in range(-k, m): p0, p1 = max(0, i*.2), min(W_, i*.2+1.95); [B.rod((X+.035, 16.5+(u if e > 0 else 1.95-u), a-(i*.2+u)) if False else (X+.035, 16.5+((p0-i*.2) if e > 0 else 1.95-(p0-i*.2)), a-p0), (X+.035, 16.5+((p1-i*.2) if e > 0 else 1.95-(p1-i*.2)), a-p1), .012, 3, 'grey') for e in S_ for u in (0,) if p1-p0 > .05]
    # the long blister at the wall's foot, its ends sloped, its two hooded vents
    V = [(-PW+.0, 15.6, 6.5), (-PW+.0, 15.6, -12.2), (-18.4, FD, -11.9), (-18.4, FD, 6.2), (-PW, FD, 7.4), (-PW, FD, -13.1)]; V = [(a if i not in (2, 3) else -18.42, y, z) for i, (a, y, z) in enumerate(V)]; f = [(0, 3, 2, 1), (0, 4, 3), (1, 2, 5)]; B.add(V, f+[g[::-1] for g in f], 'grey'); B.tube([V[0], V[1]], .035, 6, 'grey')
    for z in (-3.5, -6.9): B.box(.34, .62, 1.0, -18.66, 14.72, z, .04, 'grey'); B.cube(.03, .42, .78, -18.48, 14.68, z, 'black'); B.box(.5, .05, 1.1, -18.6, 15.06, z, .02, 'grey')
    # the balcony in her round corner and the stair down aft of it
    lines_on(B, [(-19.03, -12.6), (-19.03, -14.05)], NF, h=1.0, wires=3, every=1.4); B.push(T(0, 0, -12.52) @ RY(pi)); B.door(19.9, NF+.05, 0, 'z+', .7, 1.6); B.pop(); B.stairs((-19.75, LR+.01, -16.5), (-19.75, NF, -14.35), .7); B.tube([(-18.93, NF, -14.17), (-20.9, NF, -14.3)], .04, 6, 'grey')
def hatch_z_(p, z, y0, y1, w):
    with p.at(T(0, 0, z) @ RY(-pi/2)): hatch(p, 0, y0, y1, -w/2, w/2)
def buoy_(p, x, y, z): p.ring(.33, .08, x, y, z, 'x', 20, 7, 'rail')


def bridge(out):
    "her wheelhouse: eight panes ahead and seven to port, the row of small slots over them, the lip"
    B = P('Bridge'); B.crease = 28; out.append(B); sill, head, top = 21.85, 22.47, TD-.05; W = line_(TW[1:-1]); W = line_(TW)
    B.prism(ring_(TW), 20.7, 20.8, 'deck', bottom=True); lean(B, W, 20.7, W, sill, .06); lean(B, W, head, W, top, .06); [B.tube(at_(W, y), .028, 5, 'grey') for y in (sill, head)]
    edge = [((19.65, 12.15), (24.1, 12.2), 8), ((19.25, 10.7), (19.65, 12.15), 3), ((19.05, 9.6), (19.25, 10.7), 2), ((18.95, 8.0), (19.05, 9.6), 2.9), ((24.1, 12.2), (24.6, 11.2), 2), ((24.6, 11.2), (SW, 9.6), 3), ((SW, 9.6), (SW, 8.0), 2.9)]
    for a, b, n in edge:
        at = lambda t: (-lerp(a[0], b[0], t), lerp(a[1], b[1], t)); p, q = at(0), at(1); V = [(p[0], sill, p[1]), (q[0], sill, q[1]), (q[0], head, q[1]), (p[0], head, p[1])]
        if n == 2.9:                                                                   # the after part of each side is plate
            m = at(.62); V = [(p[0], sill, p[1]), (m[0], sill, m[1]), (m[0], head, m[1]), (p[0], head, p[1])]; r = [q, m] if a[1] > b[1] else [p, m]; o = (m, q) if a[1] < b[1] else (p, m); g = (m, q) if a[1] < b[1] else (p, m); pl = (p, m) if a[1] < b[1] else (m, q); lean(B, list(pl), sill, list(pl), head, .06); V = [(g[0][0], sill, g[0][1]), (g[1][0], sill, g[1][1]), (g[1][0], head, g[1][1]), (g[0][0], head, g[0][1])]; B.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], 'glass'); [B.beam((e[0], sill-.02, e[1]), (e[0], head+.02, e[1]), .07, .08, 'grey') for e in (m,)]; continue
        B.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], 'glass'); [B.beam((*[at(i/n)[0]], sill-.02, at(i/n)[1]), (at(i/n)[0], head+.02, at(i/n)[1]), .06, .08, 'grey') for i in range(n+1) if i < n or (a, b) in ((edge[0][0], edge[0][1]), (edge[5][0], edge[5][1]))]
    for a, b, n in edge[:4]:
        m = max(2, round(math.dist(a, b)/.55))
        for i in range(m): t = (i+.5)/m; x, z = -lerp(a[0], b[0], t), lerp(a[1], b[1], t); B.push(T(x, 22.82, z) @ RY(math.atan2(x+21.9, z-9.5) if a[1] < 12 else 0)); B.cube(.09, .06, .07, 0, 0, .05, 'dark'); B.pop()
    B.box(.34, .34, .3, -21.0, 21.3, 12.34, .05, 'rail'); B.lathe([(.13, 0), (.14, .05), (0, .05)], -21.0, 21.3, 12.49, 'z', 14, 'glass')
    B.box(.34, .5, .8, -19.05, 20.95, 10.35, .04, 'grey'); B.cube(.02, .38, .62, -18.87, 20.95, 10.35, 'red')                            # the port side light in its box
    B.prism(ring_([(18.95, 8.0), (SW, 8.0), (SW, 8.06), (18.95, 8.06)]), 20.7, TD-.05, 'grey'); hatch_z(B, -21.6, 20.9, 22.2, 7.98, .7) if False else None


def topside(out):
    "the storey set back over the main house, the top deck over it all with its bulwark, what stands on it"
    B = P('Top_Deck'); B.crease = 28; out.append(B)
    top = [(18.95, 8.0), (19.25, 7.6), (19.45, 7.0), (19.45, -11.9), (19.9, -12.9), (20.8, -13.35), (25.4, -13.35), (25.4, 7.2), (SW, 8.0)]; deck = top+[(SW, 9.6), (24.6, 11.2), (24.1, 12.2), (19.65, 12.15), (19.25, 10.7), (19.05, 9.6)]
    B.prism(ring_(deck), TD-.12, TD-.005, 'grey', top=False); B.prism(ring_(deck), TD-.006, TD, 'deck', bottom=False)
    # the lip over her wheelhouse: out to a tenth or so and up, then the bulwark all round
    F = TW[:]; cx, cz = 21.9, 8.5
    def grow(q, d): return [(a+d*(a-cx)/max(.1, math.hypot(a-cx, b-cz)), b+d*(b-cz)/max(.1, math.hypot(a-cx, b-cz)) if b > 8.05 else b) for a, b in q]
    R = [(grow(F, .0), 22.86), (grow(F, .14), 23.05), (grow(F, .2), 23.3), (grow(F, .1), 23.36), (grow(F, .16), TB)]; n = len(F); V = [(-a, y, z) for r, y in R for a, z in r]; fs = [(k*n+i, k*n+i+1, (k+1)*n+i+1, (k+1)*n+i) for k in range(len(R)-1) for i in range(n-1)]; B.add(V, fs+[f[::-1] for f in fs], 'grey'); B.tube(at_(line_(R[2][0]), 23.3), .04, 6, 'grey'); B.tube(at_(line_(R[-1][0]), TB), .05, 6, 'grey')
    w = [(18.83, 8.0)]+top[1:8]+[(25.05, 8.0)]; lean(B, line_(w), TD-.14, line_(w), TB, .06); B.tube(at_(line_(w), TB), .05, 6, 'grey'); B.tube(at_(line_(w), TD-.12), .045, 6, 'grey')
    # under it: the recess abaft her wheelhouse, the way through by the mast's foot, the long house
    B.prism(ring_([(19.95, 8.02), (19.95, 5.85), (SW-.2, 5.85), (SW-.2, 8.02)]), MR-.02, TD-.1, 'grey'); B.prism(ring_([(21.3, 5.87), (21.3, 1.5), (SW-.2, 1.5), (SW-.2, 5.87)]), MR-.02, TD-.1, 'grey'); h = [(19.98, -1.3), (19.98, -11.7), (20.5, -12.6), (21.3, -13.0), (23.6, -13.0), (SW-.2, -12.2), (SW-.2, -1.3)]; B.prism(ring_(h), MR-.02, TD-.1, 'grey')
    buoy_(B, -19.88, 22.2, -1.62); B.tube([(-19.9, MR, -2.4), (-19.9, TD-.1, -2.4)], .05, 7, 'grey'); hatch(B, -21.29, MR+.06, TD-.12, 3.3, 3.95) if False else None; B.tube([(-20.05, MR, -.9), (-20.05, TD-.1, -.9)], .04, 6, 'rail'); B.tube([(-20.05, MR, -.5), (-20.05, TD-.1, -.5)], .04, 6, 'rail'); [B.rod((-20.05, y, -.9), (-20.05, y, -.5), .018, 4, 'rail') for y in run(MR+.25, TD-.2, .28)]
    for z in (7.0, 4.4, -4.6, -9.0): B.port(-19.96 if z != 4.4 else -21.3, 22.25, z, 'x+', .13)
    with B.at(T(-22.0, 0, -13.02) @ RY(pi)): B.door(0, MR+.04, 0, 'z+', .68, 1.2)
    with B.at(T(-22.9, 22.55, -13.25)): B.rod((0, .25, .3), (0, .25, -.05), .03, 6, 'grey'); B.lathe([(.24, -.2), (.22, -.14), (.15, .1), (.08, .2), (0, .22)], 0, 0, 0, 'y', 20, 'brass')
    for z in (2.9, -9.4): B.lathe([(.1, 0), (.06, .1), (.05, .5), (0, .5)], -19.35, MR, z, 'y', 10, 'grey'); B.lathe([(0, -.2), (.2, -.16), (.24, .16), (.2, .2), (0, .2)], -19.3, MR+.72, z, 'x', 18, 'dark')
    lines_on(B, [(-19.05, z) for z in run(7.6, -11.8, 1.5)], MR+.01, h=.9, wires=2, every=1.5) if False else None
    # what stands on her top: the plotting stand before the radar, great glasses, sights on posts, the lockers
    q = [(20.2, 10.3), (20.8, 11.0), (22.6, 11.0), (23.2, 10.3)]; lines_on(B, line_(q), TD, h=.95, wires=3, every=.9)
    for x, z, a, h, k in ((-20.3, 11.35, .4, 1.15, 0), (-23.6, 11.4, -.3, 1.15, 0), (-19.75, 9.5, 1.2, 1.1, 0), (-24.2, 9.3, -1.2, 1.1, 0), (-21.3, 10.0, .0, 1.35, 1), (-20.1, 7.6, 1.5, 1.35, 1), (-24.5, 6.6, -1.5, 1.3, 0), (-20.1, .9, 1.57, 1.1, 0), (-24.6, -.3, -1.57, 1.1, 0), (-24.6, 2.5, -1.57, 1.1, 0), (-20.2, -10.1, 1.9, 1.1, 0), (-21.75, -12.3, 2.9, 1.15, 0), (-20.6, -12.1, 2.3, 1.1, 0)):
        glasses(B, x, TD, z, a, h, 1.0) if k else winged(B, x, TD, z, a, h)
    [B.box(*s, *c, .04, 'rail') for s, c in (((.9, .55, .5), (-22.3, TD+.28, 10.1)), ((.45, .6, 1.3), (-24.9, TD+.3, 4.6)), ((1.1, .5, .5), (-20.9, TD+.25, 2.0)), ((.45, .6, 1.0), (-20.0, TD+.3, -3.2)))]
    drum(B, -22.0, TD, 4.95, .92, 25.95); mattress(B, -21.9, 25.95, 5.3, 5.2, 2.25, 0)
    loop_aerial(B, -22.4, TD, -12.75, 25.3, .42, .0, legs=False); B.tube([(-22.4, TD, -12.75), (-22.4, 24.6, -12.75)], .06, 8, 'rail'); B.rod((-24.9, TB, -13.0), (-24.9, 26.6, -13.2), .03, 5, 'rail')


def mattress(p, x, y0, z, w, h, yaw, n=10, m=4):
    "her air-warning radar: an open frame of light bars, its dipoles before it, the stalk and stays that hold it from behind"
    with p.at(T(x, 0, z) @ RY(yaw)):
        X = lambda i: lerp(-w/2, w/2, i/n); Y = lambda j: lerp(y0+.12, y0+h, j/m)
        for d, r in ((0, .034), (-.42, .028)): [p.beam((X(i), Y(0), d), (X(i), Y(m), d), r*2, r*2, 'rail') for i in range(0, n+1, 1 if d == 0 else 2)]; [p.beam((X(0), Y(j), d), (X(n), Y(j), d), r*2, r*2, 'rail') for j in range(m+1)]
        [p.rod((X(i), Y(j), 0), (X(i), Y(j), -.42), .022, 4, 'rail') for i in range(0, n+1, 2) for j in range(m+1)]; [p.rod((X(i), Y(j), -.42), (X(i+2), Y(j+1), -.42), .018, 4, 'rail') for i in range(0, n, 2) for j in range(m)]
        for i in range(n):
            for j in range(m): a, b = (X(i)+X(i+1))/2, (Y(j)+Y(j+1))/2; p.rod((a-.17, b, .16), (a+.17, b, .16), .014, 4, 'rail'); p.rod((a, b, 0), (a, b, .16), .012, 3, 'rail')
        p.lathe([(.34, 0), (.3, .5), (.16, .95), (.14, h*.7), (0, h*.72)], 0, y0, -.72, 'y', 18, 'grey'); [p.beam((0, y, -.72), (e*w*.24, y, -.42), .07, .07, 'grey') for y in (y0+.75, y0+h*.62) for e in S_]


def after_house(out):
    B = P('After_House'); B.crease = 30; out.append(B); R = LR; q = [(19.3, -12.9), (19.3, -20.9), (19.55, -21.9), (22.7, -23.4), (24.3, -22.6), (SW, -20.0), (SW, -12.0)]; q[0] = (19.3, -13.5); B.prism(ring_(q), FD-.03, R, 'grey', bottom=False); g = [(19.2, -13.0), (19.2, -21.1), (19.4, -22.05), (22.7, -23.6), (24.4, -22.75), (25.05, -20.1), (25.05, -14.0)]; B.prism(ring_(g+[(24.0, -13.6)]), 16.1, R+.005, 'grey', bottom=True, top=False); B.prism(ring_(g+[(24.0, -13.6)]), R+.005, R+.015, 'deck', bottom=False)
    w = g[1:]; lean(B, line_(w), 16.1, line_(w), 17.4, .05); B.tube(at_(line_(w), 17.4), .045, 6, 'grey'); [B.tube(at_(line_(w), y), .035, 6, 'grey') for y in (16.1,)]; lines_on(B, [(-19.27, z) for z in run(-16.9, -20.8, 1.3)], R+.015, h=1.0, wires=3, every=1.3)
    hatch(B, -19.3, 14.3, 15.75, -21.1, -20.5); [B.port(-19.3, 15.6, z, 'x+', .15) for z in (-14.8, -16.5, -17.7, -20.0)]
    B.prism(ring_([(18.55, -17.2), (19.35, -17.2), (19.35, -18.25), (18.55, -18.25)]), 15.5, 15.6, 'grey'); lines_on(B, [(-18.6, -17.25), (-18.6, -18.2)], 15.6, h=1.0, wires=2, every=.95); B.stairs((-18.95, FD+.01, -20.2), (-18.95, 15.6, -18.25), .62); B.cube(.03, .7, .8, -19.29, 15.98, -17.7, 'dark') if False else None
    for a, z in ((20.6, -22.43), (21.7, -22.95)): B.push(T(-a, 15.5, z) @ RY(pi-.444)); B.port(0, 0, 0, 'z+', .15); B.pop()
    drum(B, -22.0, R, -17.6, .85, 18.15); mattress(B, -21.95, 18.2, -17.5, 5.1, 2.3, pi); B.lathe([(.7, 0), (.7, .03), (0, .03)], -22.7, R+.015, -20.9, 'y', 28, 'grey')
    [B.box(.42, .9, .7, -24.5, R+.46, z, .03, 'rail') for z in (-18.9,)]; B.box(.7, .9, .42, -20.2, R+.46, -21.5, .03, 'rail')


TUBS = {'fore': [(19.6, 25.9), (20.81, 26.34), (22.91, 28.36), (22.96, 30.34), (20.82, 32.34), (19.9, 32.1)], 'aft': [(25.5, -21.9), (25.5, -25.0), (23.61, -28.13), (20.75, -30.5), (20.0, -30.2)]}
def deck_tubs(out):
    "the single guns' tub before her director and the triple's abaft her island, level with her deck and outside its edge"
    B = P('Deck_Tubs'); B.crease = 30; out.append(B)
    q = TUBS['fore']; f = ring_([(19.9, 32.0), (19.9, 25.8)]+q[1:-1]); B.prism(f, FD-.12, FD-.005, 'grey', top=False); B.prism(f, FD-.006, FD, 'deck', bottom=False); lean(B, line_(q), FD-.12, line_([(a*1.006, b) for a, b in q]), 15.6, .05); B.tube(at_(line_([(a*1.006, b) for a, b in q]), 15.6), .045, 6, 'grey'); [B.beam((-(a-.05), FD, b), (-(a-.05), 15.55, b), .05, .08, 'grey') for a, b in q[1:-1]]; B.box(.6, .95, .5, -21.1, FD+.48, 31.55, .03, 'rail'); B.box(.45, .95, 1.1, -22.5, FD+.48, 29.3, .03, 'rail')
    q = TUBS['aft']; f = ring_([(20.0, -30.2), (20.0, -23.9), (22.7, -23.5), (24.4, -22.6), (25.3, -21.9)]+q[1:-1]); B.prism(f, FD-.12, FD-.005, 'grey', top=False); B.prism(f, FD-.006, FD, 'deck', bottom=False); lean(B, line_(q), FD-.12, line_([(a*1.004, b) for a, b in q]), 15.3, .05); B.tube(at_(line_([(a*1.004, b) for a, b in q]), 15.3), .045, 6, 'grey'); [B.beam((-(a-.05), FD, b), (-(a-.05), 15.25, b), .05, .08, 'grey') for a, b in q[1:-1]]
    for z in (-25.3, -26.6): B.box(.5, .85, 1.2, -20.35, FD+.43, z, .03, 'rail')
    B.lathe([(1.2, 0), (1.2, .03), (0, .03)], -22.5, FD, -26.8, 'y', 34, 'grey')
    # the sights in their round tub between that one and the director
    B.lathe([(1.3, -.2), (1.55, 0), (1.55, .78), (1.5, .78), (1.5, .03), (0, .03)], -21.2, FD-.08, 24.1, 'y', 40, 'grey'); eye_(B, -20.9, FD, 24.4, -.6); eye_(B, -21.9, FD, 23.9, -1.4)


def funnel(out):
    "her one funnel, out of the house's starboard side and over the water, its fore end flat with the corners taken off and its after end round"
    A = P('Funnel'); A.crease = 30; out.append(A); cx = lambda y: -(26.3+.477*(y-30)); zf = -6.5+5.07; za = -6.5-5.07; hb = 1.76
    o = [(1.0, zf), (1.5, zf-.18), (hb, zf-.8), (hb, za+2.6)]+[(hb*math.cos(t)**.85 if t < pi/2-1e-6 else 0, za+2.6-2.6*math.sin(t)**.95) for t in [pi/2*i/9 for i in range(1, 10)]]; o = o+[(-a, b) for a, b in o[-2::-1]]; N = len(o); zc = -6.5
    def ring(y, g=0.0, k=1.0): return [(cx(y)+a*k+math.copysign(g, a)*(abs(a) > .3), y, zc+(b-zc)*k+math.copysign(g, b-zc)*(abs(b-zc) > 3.2)) for a, b in o]
    R = [ring(y) for y in (20.6, 22, 23.5, 25.2, 26.7, 28.2, 30.1)]; A.loft(R, 'grey', caps=False); A.add(R[0], [tuple(range(N)), tuple(range(N))[::-1]], 'grey'); A.loft([ring(30.1), ring(30.55), ring(30.57, .1), ring(30.65, .1), ring(30.67), ring(30.72), ring(30.74, .2), ring(30.82, .2), ring(30.95, 0), ring(30.96, 0, .96), ring(31.55, 0, .955), ring(31.56, .05, .96), ring(31.62, .05, .96), ring(31.62, 0, .91), ring(30.0, 0, .91)], 'black', caps=False); e = ring(30.0, 0, .91); A.add(e, [tuple(range(N)), tuple(range(N))[::-1]], 'black')
    for y in (25.2, 26.7, 28.2, 29.6): g = ring(y, .04); A.tube(g, .018, 5, 'grey', closed=True); [A.rod(a, b, .02, 4, 'grey') for a, b in zip(g[::5], ring(y)[::5])]
    # the two ribs across its mouth and the domed frame
    c = Vector((cx(31.6), 31.6, zc)); [A.beam((c.x-hb*.9, 31.2, z), (c.x+hb*.9, 31.2, z), .07, .6, 'dark') for z in (-4.8, -8.2)]; dome = lambda u, v: (c.x+u*hb*.92, 31.6+.36*(1-u*u)*(1-v*v*.75), zc+v*4.6)
    for u in (-.5, 0, .5): A.tube([dome(u, v) for v in run(-1, 1, .125)], .045, 5, 'dark')
    for v in (-.72, -.24, .24, .72): A.tube([dome(u, v) for u in run(-1, 1, .2)], .04, 5, 'dark')
    # the walk along its port face from the round platform at its fore end, on its brackets
    y = 27.75; xo = -23.3; xi = lambda z: cx(y)+hb-.02; f = [(-xo, -1.3), (-xo, -9.8), (-xi(0), -9.8), (-xi(0), -1.6), (-cx(y)+1.0, -1.42), (-cx(y)+1.3, -.5), (-cx(y)+.6, .25), (-cx(y)-.9, .35), (-xo+.3, -.2)]; A.prism(ring_(f), y-.05, y, 'grey'); A.tube(at_(ring_(f), y-.03), .045, 6, 'grey', closed=True); lines_on(A, line_([f[4], f[5], f[6], f[7], f[8], f[0], (-xo, -3), (-xo, -4.7), (-xo, -6.4), (-xo, -8.1), f[1], f[2]]), y, h=.9, wires=3, every=1.4)
    for z in run(-1.7, -9.5, 1.55): A.beam((xo, y-.06, z), (xi(z), y-.9, z), .05, .07, 'grey'); A.beam((xo, y-.07, z), (xi(z), y-.07, z), .05, .08, 'grey')
    # her steam pipe and horn up its port face, the strut aft, the rungs up its after end
    x = lambda y: cx(y)+hb+.1; A.tube([(x(v), v, -3.2) for v in (TD, 25, 27.6, 30.2)]+[(x(30.5), 30.6, -3.2)], .045, 8, 'grey'); A.lathe([(.07, -.2), (.08, .2), (.2, .55), (0, .5)], x(30.4)+.1, 30.35, -3.1, 'x', 14, 'brass'); [A.ring(.07, .02, x(v), v, -3.2, 'y', 12, 5, 'rail') for v in (24.2, 25.7, 27.2, 29)]
    A.tube([(-25.3, 27.3, -12.0), (-25.2, TD+.02, -12.35)], .12, 10, 'grey'); A.tube([(-25.3, 27.3, -12.0), (cx(27.6), 27.6, -11.3)], .1, 9, 'grey'); [A.tube([(cx(v)+d, v, za-.1) for v in (23.2, 26, 29.8)], .025, 5, 'rail') for d in (-.2, .2)]; [A.rod((cx(v)-.2, v, za-.1), (cx(v)+.2, v, za-.1), .016, 4, 'rail') for v in run(23.4, 29.7, .33)]


def mast(out):
    "her tripod: the upright leg forward, two raking up to it from abaft, the yard and its halyards, the ladder of aerials on its fore side"
    M_ = P('Tripod_Mast'); out.append(M_); V = Vector; top = V((-21.85, 34.7, 1.85)); leg = [(V((-21.85, MR, 1.85)), top, .2), (V((-20.4, 21.1+.5, -.05)), V((-21.75, 34.3, 1.45)), .17), (V((-23.3, TD, -.05)), V((-21.95, 34.3, 1.45)), .17)]
    for a, b, r in leg:
        t = (30.65-a.y)/(b.y-a.y); c = a.lerp(b, t); M_.tube([tuple(a), tuple(c)], r, 14, 'grey'); M_.tube([tuple(c), tuple(b)], r*.99, 14, 'black'); M_.lathe([(r*1.7, 0), (r*1.7, .05), (r*1.1, .16), (0, .16)], *a, 'y', 16, 'grey')
    at = lambda k, y: leg[k][0].lerp(leg[k][1], (y-leg[k][0].y)/(leg[k][1].y-leg[k][0].y))
    for y, m in ((26.5, 'grey'), (28.3, 'grey'), (31.8, 'black')): [M_.rod(tuple(at(i, y)), tuple(at(j, y)), .05, 7, m) for i, j in ((0, 1), (1, 2), (2, 0))]
    for k in (1, 2): M_.rod(tuple(at(0, 26.5)), tuple(at(k, 28.3)), .035, 5, 'grey'); M_.rod(tuple(at(0, TD+.2)), tuple(at(k, 26.5)), .035, 5, 'grey')
    for k in (1, 2):                                                                   # the web with the hole in it between the legs
        a, b, c, d = at(0, 30.1), at(k, 30.0), at(k, 29.2), at(0, 28.95); o = (a+b+c+d)/4; n = 20; q = [o+(a-o)*0 for _ in ()]; edge = [a, b, c, d]; outer = [edge[i].lerp(edge[(i+1) % 4], j/5) for i in range(4) for j in range(5)]; u, w_ = ((b-d).normalized(), (a-c).normalized()); inner = [o+(p-o).normalized()*.17 for p in outer]; W = [tuple(p) for p in outer+inner]; f = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]; M_.add(W, f+[g[::-1] for g in f], 'grey'); M_.tube([tuple(p) for p in inner], .02, 5, 'grey', closed=True)
    M_.lathe([(.3, 0), (.3, .5), (.2, .6), (0, .62)], -21.85, 34.3, 1.75, 'y', 16, 'black'); M_.tube([(-21.85, 34.7, 1.85), (-21.9, 37.7, 1.9)], .11, 10, 'black'); M_.tube([(-21.9, 37.6, 1.9), (-21.9, 38.7, 1.9)], .04, 6, 'dark'); M_.ring(.4, .045, -21.9, 39.15, 1.9, 'x', 24, 6, 'dark')
    c, a, b = (-22.0, 36.5, 1.95), (-17.86, 37.0, 2.7), (-26.0, 37.0, 3.0); [M_.tube([c, e], .065, 8, 'black') for e in (a, b)]; [M_.rod((-21.9, 34.9, 1.9), tuple(V(c).lerp(V(e), .45)), .04, 6, 'black') for e in (a, b)]
    for e in (.93, .55): 
        for q in (a, b): p = V(c).lerp(V(q), e); M_.rod(tuple(p), (p.x, p.y+.5, p.z), .025, 5, 'dark'); M_.lathe([(.05, .5), (.13, .56), (.05, .68), (0, .7)], *p, 'y', 10, 'dark') if e > .9 else M_.rod((p.x-.2, p.y+.5, p.z), (p.x+.2, p.y+.5, p.z), .02, 4, 'dark')
    M_.tube([(-21.85, 33.4, 1.5), (-21.5, 34.7, .2), (-21.4, 35.2, -.4)], .05, 7, 'black')
    g = (-22.0, 3.1); M_.beam((-22.0, 28.3, 1.95), (-22.0, 28.3, 3.15), .16, .2, 'grey'); M_.beam((-22.0, 28.15, 3.0), (-21.9, 27.3, 1.95), .1, .12, 'grey'); [M_.tube([(g[0]+d, 28.4, g[1]), (g[0]+d, 33.2, g[1])], .045, 6, 'rail') for d in (-.27, .27)]; [M_.rod((g[0]-.27, v, g[1]), (g[0]+.27, v, g[1]), .024, 4, 'rail') for v in run(28.6, 33.1, .3)]; [(M_.rod((g[0]-.62, v, g[1]+.2), (g[0]+.62, v, g[1]+.2), .024, 4, 'rail'), M_.rod((g[0], v, g[1]), (g[0], v, g[1]+.2), .02, 4, 'rail')) for v in run(28.9, 32.9, .8)]; [M_.rod((g[0], v, 1.9), (g[0], v, g[1]), .035, 5, 'rail') for v in (30.4, 32.9)]; M_.lathe([(.12, 0), (.16, .08), (.16, .36), (0, .42)], g[0], 33.2, g[1], 'y', 14, 'rail')
    W = P('Halyards'); out.append(W)
    for q, xs in ((a, (-19.6, -19.95, -20.3, -20.65, -21.0)), (b, (-24.6, -24.3, -24.0, -23.7, -23.4))):
        for i, x in enumerate(xs): p = V(c).lerp(V(q), 1-.11*i-.03); W.rod(tuple(p), (x, TD+.2, 3.3-.0*i), .012, 3, 'rail')
    W.rod(tuple(a), (-20.9, 27.1, 48.9), .015, 3, 'rail') if False else None; W.rod((-21.9, 37.3, 1.9), (-21.7, 27.0, -59.5), .016, 3, 'rail')


# ---- where her side swells out to carry the island --------------------------------------------------------------------------------------------------------------------
SPX = lin([(36.5, 18.9), (31.5, 20.4), (28, 22.2), (24, 23.4), (18, 25.0), (8, 25.45), (-22, 25.45), (-25, 25.2), (-28, 23.4), (-31, 20.6), (-34.0, 19.0)])
def swell(z, y):
    b = L.half(z, max(5.6, min(y, GT-.05))); t = max(0, min(1, (y-5.6)/8.0)); return max(b-.05, b-.05+(SPX(z)-b+.05)*(1-(1-t)**2.0)**.72) if t > 0 else b-.05
def sponson(out):
    A = P('Island_Sponson'); A.crease = 40; out.append(A); Z = uq(set(run(-34.0, 36.5, 1.5))|{31.5, 28, 24, 18, -25, -28, -31}); Y = [5.55, 5.8, 6.2, 6.8, 7.5, 8.4, 9.4, 10.4, 11.4, 12.4, 13.2, 13.62]; n = len(Y); A.add([(-swell(z, y), y, z) for z in Z for y in Y], [(i*n+j, i*n+j+1, i*n+n+j+1, i*n+n+j)[::-1] for i in range(len(Z)-1) for j in range(n-1)], 'grey'); A.tube([(-swell(z, 13.6)-.02, 13.6, z) for z in Z], .06, 6, 'grey')
    o = [(18.0, 23.0)]+[(SPX(z), z) for z in run(23.0, -24.6, 1.7)]+[(18.0, -24.6)]; A.prism(ring_(o), 13.58, FD-.02, 'grey'); A.prism(ring_(o), FD-.021, FD-.005, 'deck', bottom=False); q = [(17.6, 36.4)]+[(SPX(z), z) for z in run(36.4, 23.0, 1.5)]+[(17.6, 23.0)]; A.prism(ring_(q), 13.55, 13.6, 'grey'); q = [(17.6, -22.9)]+[(SPX(z), z) for z in run(-22.9, -33.9, 1.5)]+[(17.6, -33.9)]; A.prism(ring_(q), 13.55, 13.6, 'grey')
    for z in run(-19, 21, 4.0): A.push(T(-swell(z, 11.6), 11.6, z) @ RY(-pi/2) @ RX(.25)); A.port(0, 0, .02, 'z+', .16); A.pop()
    lines_on(A, [(-(SPX(z)-.15), z) for z in run(12.5, -11.0, 1.6)], FD-.005, h=1.0, wires=3, every=1.6)


# ---- her flight deck ------------------------------------------------------------------------------------------------------------------------------------------
FLAPS = [(1, 44.1, 38.35, 42.9, 38.8, 17.6, 18.62), (1, 27.84, 22.07, 26.5, 22.5, 17.6, 18.62), (-1, 69.3, 63.3, 68.1, 64.5, 14.3, 15.5)]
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
        for z0, z1 in ((ZA, ZF),) if s > 0 else ((ZA, -24.0), (23.5, ZF)):
            zs = [z for z in uq({z0, z1, *KN}|set(run(ZA, ZF, 3.0))) if z0 <= z <= z1]; prof = ((-.02, -.004), (.06, -.03), (.1, -.1), (.1, -.44), (.04, -.52), (-.12, -.54)); R = [[(s*(E(s, z)+d), FDY(z)+y, z) for d, y in prof] for z in zs]; n = 6; F.add([v for r in R for v in r], [f[::s] for i in range(len(R)-1) for j in range(n-1) for f in ((i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1),)], 'grey'); [F.add(R[i], [tuple(range(n)), tuple(range(n))[::-1]], 'grey') for i in (0, -1)]
    for z, d in ((ZF, 1), (ZA, -1)):
        a, b = -E(-1, z), E(1, z); Y = FDY(z); R_, h = .25, .54; R = [(Y-h*(1-math.cos(t))/2, z+d*R_*math.sin(t)) for t in [pi*i/8 for i in range(9)]]; V = [(x, y, q) for y, q in R for x in (a, b)]; n = len(R); FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)]; F.add(V, FF+[k[::-1] for k in FF], 'grey'); [F.add([(x, y, q) for y, q in R], [tuple(range(n)), tuple(range(n))[::-1]], 'grey') for x in (a, b)]
    # the flaps over the notches, hinged up at their inner edge, ribbed on top
    for s, a0, a1, b0, b1, xi, xo in FLAPS:
        yi, yo = FD+.46, FD+.16; dx = .0 if s > 0 else -.0; A_, B_, C, D = Vector((s*xi, yi, a0)), Vector((s*xi, yi, a1)), Vector((s*xo, yo, b1)), Vector((s*xo, yo, b0)); E0 = P('Edge_Flaps') if not any(p.name == 'Edge_Flaps' for p in out) else next(p for p in out if p.name == 'Edge_Flaps'); E0 in out or out.append(E0); V = [tuple(v) for v in (A_, B_, C, D)]+[tuple(v-Vector((0, .07, 0))) for v in (A_, B_, C, D)]; f = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]; E0.add(V, f if s > 0 else [g[::-1] for g in f], 'grey'); E0.tube([tuple(v) for v in (A_, B_, C, D)], .05, 6, 'grey', closed=True); [E0.beam(tuple(A_.lerp(B_, t)+Vector((0, .05, 0))), tuple(D.lerp(C, t)+Vector((0, .05, 0))), .06, .1, 'grey') for t in (.2, .4, .6, .8)]; [E0.beam((s*(xo-.05), yo-.05, z), (s*(xo-.05), FD-.4, z), .1, .1, 'grey') for z in run(b0-.4, b1+.4, 1.1)]
    # girders under what overhangs at both ends, knees from her wall to her deck's edge
    for z in run(ZH-.4, -124.6, 1.85): a, b = -E(-1, z)+.25, E(1, z)-.25; Q.slab(a, b, U(z)-.42, U(z)+.02, z-.05, z+.05, 'grey'); Q.slab(a, b, U(z)-.48, U(z)-.42, z-.11, z+.11, 'grey')
    for z in run(Z1+2.0, 124.6, 2.1): a, b = -E(-1, z)+.25, E(1, z)-.25; Q.slab(a, b, U(z)-.38, U(z)+.02, z-.05, z+.05, 'grey'); Q.slab(a, b, U(z)-.44, U(z)-.38, z-.11, z+.11, 'grey')
    for x in (-8.5, -4.2, 0, 4.2, 8.5): Q.beam((x, U(100)-.24, Z1), (x, U(123)-.2, 123.5), .1, .4, 'grey'); Q.beam((x, U(-112)-.24, ZH), (x, U(-124.5)-.2, -124.6), .1, .4, 'grey')
    for s in S_:
        for z in run(-122.5, 79.5, 2.1):
            if s < 0 and -36 < z < 38: continue
            w, e, u = XN(s, z, 13.2), E(s, z)-.1, U(z)
            if e-w > .12: Q.front([(s*(w-.05), u+.02), (s*e, u+.02), (s*e, u-.1), (s*(XN(s, z, 12.7)-.05), u-.95)][::s], .07, z, mat='grey')


def nets(out):
    N = P('Safety_Nets'); out.append(N); xs = run(-14.4, 13.0, 3.05)
    a = [Vector((x, FDY(ZA)-.2, ZA-.2)) for x in xs]; b = [Vector((x*1.03, 13.0, -127.15)) for x in xs]
    for p, q in zip(a, b): N.tube([tuple(p), tuple(p.lerp(q, .5)+Vector((0, -.18, 0))), tuple(q)], .05, 6, 'rail')
    N.tube([tuple(q) for q in b], .045, 6, 'rail')
    for i in range(len(xs)-1): [N.rod(tuple(a[i].lerp(a[i+1], j/8)+Vector((0, -.06, 0))), tuple(b[i].lerp(b[i+1], j/8)), .014, 3, 'rail') for j in range(1, 8)]; [N.rod(tuple(a[i].lerp(b[i], t)+Vector((0, -.1, 0))), tuple(a[i+1].lerp(b[i+1], t)+Vector((0, -.1, 0))), .014, 3, 'rail') for t in (.3, .6, .85)]


# ---- her side over the galleries ------------------------------------------------------------------------------------------------------------------------------------
def sides(out):
    H = P('Upper_Side'); H.crease = 26; out.append(H)
    for s in S_:
        Z = [z for z in uq(set(run(-123.3, Z1, 2.0))|{z for z in KN if -123.3 < z < Z1}|{ZB, ZB-E_, Z2})][::-1]; Y = [GT-.06, 11.4, 12.2, 13.0, 13.66]; m = len(Y)
        C = [[(s*(XN(s, z, y) if y > GT else XF(z)), min(y, U(z)+.02), z) for y in Y] for z in Z]; H.add([v for c in C for v in c], [((i+1)*m+j, i*m+j, i*m+j+1, (i+1)*m+j+1)[::-s] for i in range(len(C)-1) for j in range(m-1)], 'grey')
        # the walls' ends: forward over her forecastle, aft under her deck's end
        zz = Z1; c = [(XN(s, zz, y) if y > GT else XF(zz), y) for y in Y]; o = [(0, FC-.05)]+[(L.half(zz+E_, y), y) for y in (FC-.05,)]+[(L.half(zz, y), y) for y in run(FC, GT, .6)]+[(x, y) for x, y in c[1:]]+[(0, c[-1][1])]; V = [(s*x, y, zz-.02) for x, y in o]; H.add(V, [tuple(range(len(V)))[::s], tuple(range(len(V)))[::-s]], 'grey')
        zz = -123.3; c = [(XN(s, zz, y) if y > GT else XF(zz), min(y, U(zz)+.02)) for y in Y]; V = [(0, 10.72, zz)]+[(s*x, y, zz) for x, y in c]+[(0, U(zz)+.02, zz)]; H.add(V, [tuple(range(len(V)))[::s], tuple(range(len(V)))[::-s]], 'grey')
        zs = [z for z in Z if z <= ZB]; V = [v for z in zs for v in ((0, 10.73, z), (s*(XF(z)+.01), 10.74, z))]; f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(zs)-1)]; H.add(V, f+[g[::-1] for g in f], 'grey')
        # her after house on the quarterdeck, its wall a walk's breadth in from her side
        w = lambda z: L.edge(z)-1.55; zs = [ZB+.3]+run(ZB-.3, ZH, 1.7); V = [(s*w(min(z, ZB-.1)), y, z) for z in zs for y in (QD-.05, 10.75)]; f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(zs)-1)]; H.add(V, f+[g[::-1] for g in f], 'grey'); e = [(0, QD-.05, ZH), (s*w(ZH), QD-.05, ZH), (s*w(ZH), 10.75, ZH), (0, 10.75, ZH)]; H.add(e, [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); H.tube([(s*(w(z)+.02), 8.4, z) for z in zs[1:]], .03, 5, 'grey')
        q = [(w(ZB-.1)-.05, QD), (L.half(ZB, QD), QD)]+[(L.half(ZB, y), y) for y in run(7.0, GT, .6)]+[(w(ZB-.1)-.05, GT)]; V = [(s*x, y, ZB-.005) for x, y in q]; H.add(V, [tuple(range(len(V)))[::s], tuple(range(len(V)))[::-s]], 'grey')
        with H.at(T(0, 0, ZH-.02) @ RY(pi)): [H.door(x, QD+.1, 0, 'z+', .9, 1.9) for x in ((-2.6, -6.4) if s > 0 else (2.6, 6.4))]; [H.port(x, 9.3, 0, 'z+', .17) for x in ((-1, -4.6, -8.2) if s > 0 else (1, 4.6, 8.2))]
        for z in (-100.5, -106.8): H.push(T(s*(w(z)+.02), QD+.06, z) @ RY(s*pi/2)); H.door(0, 0, 0, 'z+', .8, 1.8); H.pop()
        for z in (-98.9, -103.2, -109.6): H.push(T(s*(w(z)+.01), 9.2, z) @ RY(s*pi/2)); H.port(0, 0, 0, 'z+', .16); H.pop()
        # the seams, the ladders up to her deck, hose reels, lockers along the wall, the scuttles
        for z in run(-121, 79, 7.1):
            if s < 0 and -36 < z < 38: continue
            H.tube([(s*(XN(s, z, y)+.012), y, z) for y in (10.9, 11.6, 12.4, 13.2, 13.6)], .018, 4, 'grey')
        for z in (5.8, -16.8, -42.5, 36.9, 61.0, -66.6, -79.2) if s > 0 else (52.9, -38.6, -66.6, -79.2): x = s*(E(s, z)+.16); [H.tube([(x, GF, z+d), (x, FD+.0, z+d)], .028, 5, 'rail') for d in (-.22, .22)]; [H.rod((x, y, z-.22), (x, y, z+.22), .018, 4, 'rail') for y in run(GF+.3, FD-.25, .32)]
        for z in (13.6, 12.4, 9.6, 6.9, 3.0, -19.7, -24.2, -27.5, -30.0, 35.2, 32.6, 30.4, -52.4, -54.6) if s > 0 else (51.5, 53.8, -41.6, -43.3, -54.3, -56.2): x = XN(s, z, 11.5); H.box(.55, 1.1, .95, s*(x+.22), GF+.55, z, .04, 'rail'); [H.beam((s*(x+.505), GF+.1, z+d), (s*(x+.505), GF+1.0, z+d), .02, .03, 'grey') for d in (-.3, 0, .3)]
        for z in (15.0, 11.5, -2.1, -25.9, 28.5, -50.0, -73.0) if s > 0 else (50.3, -42.5, -73.0): x = XN(s, z, 12.3); H.lathe([(.36, 0), (.36, .05), (.27, .07), (.27, .4), (.36, .42), (.36, .47), (0, .47)], s*(x+.02), 11.95, z, 'x' if s > 0 else '-x', 22, 'canvas'); H.lathe([(.1, 0), (.1, .22), (.07, .26), (0, .26)], s*(x+.05), 12.75, z-.7, 'x' if s > 0 else '-x', 14, 'brass')
        if s > 0: buoy_(H, XN(1, 9.4, 12.6)+.1, 12.6, 8.7); buoy_(H, XN(1, -58, 12.6)+.1, 12.6, -48.9)
        for z, v in [(z, 4.25) for z in (112.2, 110.9, 108, 106.2, 104.6, 103.7, 100.9, 98.4, 93.6, 90.4, 86.7, 84.6)]+[(z, 6.05) for z in (105.7, 99.8, 94.5, 88.5, 79.1)]+[(z, 6.5) for z in (50.9, 45.3, 43.2)]+[(z, 4.95) for z in (-87, -90.1, -93.2, -96.1, -112, -113.4)]+[(z, 2.1) for z in (-90.1, -94, -97.3, -99.3, -100.3, -102.7, -109, -111.5, -114, -117, -119.8)]+[(z, 7.3) for z in (17, 11.2, 3.9, -3, -20.6, -27.8)]: scut_(H, L, s, z, v) if not (s < 0 and -36 < z < 38 and v > 5.5) else None
        # the long rows of louvres let into her side amidships
        for a, b, y0, y1 in ((.6, -3.4, 8.24, 10.1), (-16.9, -21.0, 8.24, 10.1), (-25.2, -30.2, 8.24, 10.1), (-79.5, -94.5, 7.9, 10.2)) if s > 0 else ((-37.0, -41.0, 8.24, 10.1), (-52.5, -56.5, 8.24, 10.1), (-79.5, -94.5, 7.9, 10.2)):
            n = max(1, round((a-b)/3)); [H.tube([(s*(L.half(z, y)+.02), y, z) for z in run(a, b, 1.3)], .035, 5, 'grey') for y in run(y0, y1, .28)]; [H.tube([(s*(L.half(z, y)+.025), y, z) for y in run(y0, y1, .6)], .045, 5, 'grey') for z in run(a, b, (a-b)/n)]


# ---- her gun galleries -------------------------------------------------------------------------------------------------------------------------------------------------
def tub(z, x, a=1.75, b=3.0, w=1.9): return [(x-w, z+b), (x-.15, z+a*.62), (x, z-a*.48), (x-w, z-b*.92)]
G3 = [(18.9, -66.2), (21.0, -67.9), (23.3, -70.2), (23.6, -72.25), (21.2, -73.5), (20.5, -74.4), (20.6, -75.3), (21.6, -75.8), (22.4, -76.9), (21.6, -78.0), (20.5, -78.5), (20.5, -79.4), (22.6, -80.8), (22.6, -82.8), (20.4, -83.9), (19.9, -85.8), (21.9, -87.1), (21.7, -89.0), (19.9, -90.0), (19.9, -91.0), (20.9, -91.3), (21.6, -92.3), (21.4, -95.1), (19.6, -96.5), (17.5, -96.9)]
GP = [[(15.0, 80.0), (17.4, 79.8), (19.9, 78.5), (20.1, 76.8), (18.7, 75.4), (18.4, 74.2), (18.6, 73.0), (20.2, 71.9), (20.3, 69.7), (19.0, 68.3), (18.8, 66.6), (19.1, 65.2), (20.7, 63.8), (20.95, 62.2), (19.9, 60.8), (19.6, 59.3), (20.3, 57.8), (22.2, 56.3), (22.4, 54.3), (20.9, 53.2), (18.2, 52.8)],
      [(19.0, 21.2), (20.9, 20.9), (22.4, 20.1), (23.85, 18.6), (23.9, 16.5), (21.9, 15.0), (21.3, 14.2), (21.2, 10.0), (22.2, 9.2), (23.2, 8.3), (23.95, 6.1), (22.0, 4.9), (21.3, 4.3), (21.35, 3.5), (22.1, 2.9), (23.3, 2.0), (23.95, 0), (22.2, -1.3), (19.0, -2.5)],
      [(18.8, -12.2), (21.3, -12.5), (22.2, -12.7), (23.9, -13.7), (23.9, -15.6), (21.9, -16.8), (23.9, -17.85), (23.9, -19.8), (21.9, -21.0), (23.95, -22.1), (23.95, -24.1), (21.6, -25.4), (21.3, -26.3), (21.3, -30.6), (20.4, -31.5), (18.4, -31.7)], G3]
GS = [[(18.0, 60.4), (20.3, 59.3), (21.9, 58.2), (22.0, 56.2), (21.2, 54.9), (21.3, 50.3), (22.9, 49.6), (25.4, 47.9), (25.4, 45.6), (23.1, 44.2), (22.5, 43.6), (23.1, 43.1), (25.4, 41.7), (25.4, 39.4), (23.1, 38.0), (22.5, 37.4), (23.1, 36.9), (25.4, 35.5), (25.4, 33.3), (23.0, 32.7), (18.8, 32.7)], G3]
TR = {1: [(18.2, 77.5), (18.5, 70.6), (19.1, 62.9), (20.55, 55.1), (22.0, 17.5), (22.1, 7.1), (22.1, .9), (22.1, -14.7), (22.1, -18.9), (22.1, -23.1), (21.6, -71.3), (20.75, -81.8), (20.1, -88.0), (19.7, -94.0)], -1: [(20.2, 57.2), (23.5, 46.7), (23.5, 40.5), (23.5, 34.5), (21.6, -71.3), (20.75, -81.8), (20.1, -88.0), (19.7, -94.0)]}
LOW = (24.3, -11.6, 8.85)
SG = {1: [(20.25, 13.1), (20.25, 10.95), (20.25, 4.35), (20.3, -26.6), (20.3, -28.5), (20.3, -30.3), (20.2, -50.8), (20.2, -53.2), (20.2, -55.6)], -1: [(20.4, 53.8), (20.4, 51.5), (20.4, -40.3), (20.4, -42.5), (20.4, -44.5), (20.3, -54.3)]}
SL = [(18.35, -99.8), (18.3, -102.4), (18.1, -105.0)]                                             # those in the lower gallery aft, both sides
CUPS = {1: [(21.0, 23.4-7.9+.0, None)], -1: []}
def post(p, s, a, b, r=.37):
    "a round post from under a tub down to its foot on her side, a splayed shoe there, two pierced arms up to the floor"
    A, B_ = Vector(a), Vector(b); p.tube([a, b], r, 18, 'grey'); n = Vector((s, 0, 0)); p.lathe([(r*1.55, -.3), (r*1.55, .02), (r*1.05, .2), (0, .2)], *b, 'x' if s > 0 else '-x', 20, 'grey'); p.lathe([(0, -.42), (r*1.1, -.42), (r*2.0, 0), (0, 0)], a[0], a[1]+.02, a[2], 'y', 22, 'grey')
def galleries(out):
    G = P('Gun_Galleries'); G.crease = 32; out.append(G); T_ = P('Tub_Posts'); T_.crease = 34; out.append(T_)
    for s, K in ((1, GP), (-1, GS)):
        wi = lambda z: XF(z)+.1
        for q in K:
            lobed(G, q, GF, GR, GF-.14, wi, s); [G.tube(at_(sd(q, s), y), .05, 6, 'grey') for y in (GR, GF-.12)]; [G.beam((s*(a+.02), GF-.1, b), (s*(a+.02), GR-.03, b), .05, .07, 'grey') for a, b in q[1:-1]]
            for z in run(q[0][1]-1.0, q[-1][1]+1.0, 2.2): x = min(a for a, _ in q[1:-1])-.25; G.front([(s*(L.half(z, GF-.14)-.05), GF-.13), (s*x, GF-.13), (s*x, GF-.24), (s*(L.half(z, 9.8)-.05), GF-.95)][::s], .07, z, mat='grey')
        for x, z in TR[s]:
            G.lathe([(1.2, 0), (1.2, .03), (0, .03)], s*x, GF, z, 'y', 34, 'grey')
            if z > Z2+3: y1 = 6.3; f = (s*(L.half(z, y1)+.1), y1, z); post(T_, s, (s*(x-.1), GF-.16, z), f); m = Vector(f).lerp(Vector((s*(x-.1), GF-.16, z)), .3); T_.beam(tuple(m), (s*(L.half(z-2.0, GF-.5)+.05), GF-.5, z-2.0), .1, .3, 'grey')
            else: f = (s*(L.half(z+1.6, 8.7)+.08), 8.7, z+1.4); post(T_, s, (s*(x-.9), GF-.16, z-1.2), f, .3)
            [G.box(.5, .95, .7, s*(XN(s, z+d, 11.3)+.35), GF+.48, z+d, .03, 'rail') for d in (-1.25, 1.25)] if z < -60 else None
        for x, z in SG[s]: G.lathe([(.5, 0), (.5, .02), (0, .02)], s*x, GF, z, 'y', 24, 'grey')
        # the sights in their cups
        for x, z in ((21.55, -76.9),)+(((20.9, -92.4),) if s > 0 else ()): eye_(G, s*x, GF+.01, z, s*pi/2)
        # the lower gallery under the ribbed wall aft, the short one with two sights, the shelf of her rockets
        lo = [(17.0, -97.2), (19.5, -97.5), (19.5, -106.4), (18.9, -107.0), (16.2, -107.1)]; lobed(G, lo, 10.55, 11.6, 10.42, lambda z: XF(z)-.1, s); [G.tube(at_(sd(lo, s), y), .05, 6, 'grey') for y in (11.6, 10.44)]; [G.lathe([(.5, 0), (.5, .02), (0, .02)], s*x, 10.55, z, 'y', 24, 'grey') for x, z in SL]
        for z in run(-97.9, -110.9, 1.62): a, e = XN(s, z, 11.7), E(s, z)-.1; G.front([(s*(a-.05), U(z)), (s*(e+.15), U(z)), (s*(e+.15), U(z)-.2), (s*(XN(s, z, 11.75)+.25), 11.75), (s*(a-.05), 11.75)][::s], .12, z, mat='white')
        sh = [(15.6, -107.3), (17.9, -107.5), (17.5, -111.0), (15.0, -111.1)]; lobed(G, sh, 11.2, 12.2, 10.72, lambda z: XF(z)-.1, s); [G.tube(at_(sd(sh, s), y), .05, 6, 'grey') for y in (12.2, 10.74)]; [eye_(G, s*16.8, 11.21, z, s*pi/2) for z in (-108.6, -110.0)]
        o = [(18.6, -111.15), (17.7, -118.0), (16.2, -122.3), (14.6, -124.5)]; fl = ccw(sd(o+[(XF(z)-.1, z) for z in run(-124.45, -111.15, 1.9)], s)); G.prism(fl, 11.05, 11.64, 'grey', top=False); G.prism(fl, 11.64, 11.65, 'deck', bottom=False); G.tube(at_(sd(o, s), 11.63), .06, 6, 'grey'); G.tube(at_(sd(o, s), 11.09), .05, 6, 'grey'); xo = lin(o_ if (o_ := [(b, a) for a, b in o]) else [])
        for z in (-111.2, -115.3, -119.4, -124.4): x0, x1 = XN(s, z, 11.5)-(2.2 if z < -124 else .05), xo(z)-.05; V = [(s*x0, 11.6, z), (s*x1, 11.6, z), (s*(E(s, z)-.12), U(z), z), (s*x0, U(z), z)]; G.add(V+[(a, b, c-.05) for a, b, c in V], [(0, 1, 2, 3), (3, 2, 1, 0), (4, 5, 6, 7), (7, 6, 5, 4), (1, 5, 6, 2)], 'grey')
        lines_on(G, [(s*(xo(z)-.1), z) for z in (-122.6, -119.6)], 11.65, h=.95, wires=2, every=1.4); [G.beam((s*(XF(z)-.1), 10.85, z), (s*(xo(z)-.15), 10.95, z), .1, .22, 'grey') for z in run(-112.2, -122.4, 2.0)]
    # the low tub amidships, its stair and the lamp's platform over it
    x, z, y = LOW; q = [(19.0, -9.1), (23.1, -9.3), (25.9, -10.6), (25.9, -12.7), (23.1, -13.9), (19.0, -14.0)]; lobed(G, q, y, 9.85, 8.7, lambda v: L.half(v, 8.8), 1); [G.tube(at_(q, v), .05, 6, 'grey') for v in (9.85, 8.72)]; [G.beam((a+.02, 8.72, b), (a+.02, 9.82, b), .05, .07, 'grey') for a, b in q[1:-1]]; G.lathe([(1.2, 0), (1.2, .03), (0, .03)], x, y, z, 'y', 34, 'grey'); [G.box(.6, .9, .6, 22.7, y+.45, v, .03, 'rail') for v in (-10.0, -13.2)]; post(T_, 1, (x-.3, 8.72, z), (L.half(z, 4.8)+.1, 4.8, z), .34)
    lp = [(18.9, -5.9), (21.9, -6.0), (22.8, -6.7), (23.15, -7.75), (22.8, -8.8), (21.9, -9.5), (18.9, -9.6)]; lobed(G, lp, 12.2, 12.95, 12.05, lambda v: XN(1, v, 12.0), 1); [G.tube(at_(lp, v), .045, 6, 'grey') for v in (12.95, 12.07)]; post(T_, 1, (21.7, 12.07, -7.75), (L.half(-7.5, 7.2)+.1, 7.2, -7.5), .3); G.stairs((21.0, 8.87, -9.9), (21.0, 12.2, -7.0), .62) if False else G.stairs((20.8, y, -11.9), (20.8, 12.2, -9.6), .62)
    # her port high-angle director in its round tub, the slanting post under it, the railed link aft of it
    sight(G, 22.3, 11.0, -33.8, pi/2, 1.5, .9, 1.15, 2.6); G.lathe([(1.3, -.45), (1.95, -.05), (1.95, 1.0), (1.9, 1.0), (1.9, .03), (0, .03)], 22.3, 11.0, -33.8, 'y', 44, 'grey'); post(T_, 1, (22.0, 10.6, -33.8), (L.half(-34, 6.3)+.1, 6.3, -34.0), .34); G.prism(ccw([(18.4, -32.0), (21.0, -32.0), (21.0, -35.6), (18.4, -35.6)]), 10.9, 11.02, 'deck')
    k = [(18.4, -35.6), (21.0, -35.6), (21.0, -40.1), (18.4, -40.1)]; G.prism(ccw(k), 10.7, 10.84, 'grey', top=False); G.prism(ccw(k), 10.84, 10.85, 'deck', bottom=False); lines_on(G, [(20.95, v) for v in run(-36.0, -40.0, 1.35)], 10.85, h=1.0, wires=3, every=1.35); G.stairs((19.6, 9.62, -42.0), (19.6, 10.85, -40.1), .7)
    sight(G, -22.5, 11.0, 29.0-90.0, -pi/2, .01, .01, .01, .02) if False else None
    # the masts' stages: forward by the first tub's head, and the broad one between her fore guns and the last
    def plat(s, q, y=GF, ra=True):
        f = ccw(sd(q+[(XF(v)-.05, v) for v in (q[-1][1], q[0][1])], s)); G.prism(f, y-.14, y-.005, 'grey', top=False); G.prism(f, y-.006, y, 'deck', bottom=False); G.tube(at_(sd(q, s), y-.07), .06, 6, 'grey'); ra and lines_on(G, sd(q, s), y, h=1.0, wires=3, every=1.3)
        for v in run(q[0][1]-.5, q[-1][1]+.5, 2.0): w = L.half(v, GF-.3); x = min(a for a, _ in q)-.1; G.front([(s*(w-.05), y-.14), (s*x, y-.14), (s*(w-.05), y-1.3)][::s], .08, v, mat='grey') if x-w > .3 else None
    plat(1, [(18.6, 52.7), (21.6, 52.6), (22.4, 51.9), (22.5, 46.6), (20.2, 44.6), (18.4, 44.5)]); G.box(1.1, .12, .8, 19.5, GF+.05, 47.2, .03, 'grey'); eye_(G, 20.0, GF+.01, 52.0, 1.57); lines_on(G, [(18.9+.02*i, 80.1-.0*i) for i in range(1)], GF) if False else None
    plat(-1, [(18.4, -57.6), (22.6, -57.7), (23.3, -58.6), (23.3, -60.6), (22.6, -61.5), (18.4, -61.6)]); plat(-1, [(19.0, -38.9-.4), (21.4, -39.4), (21.4, -45.6), (19.0, -45.7)]); plat(-1, [(19.0, -53.2), (21.4, -53.3), (21.4, -57.5), (19.0, -57.5)]); plat(1, [(18.9, -49.2), (21.2, -49.3), (21.2, -56.6), (18.9, -56.7)]); plat(1, [(19.0, 35.9), (21.1, 35.8), (21.1, 27.1), (19.0, 27.0)])
    # the lamps her aeroplanes are brought down by
    for s, (x0, x1), z, h in ((1, (18.5, 22.0), -49.0, 'dark'), (1, (18.4, 22.0), -64.9, 'dark'), (1, (17.2, 20.9), -78.95, 'red'), (-1, (20.3, 26.2), -51.9, 'dark'), (-1, (20.3, 26.2), -63.6, 'dark')): lamps_row(G, s, (s*x0, 12.35+.6*(s < 0), z), (s*x1, 12.45+.6*(s < 0), z), 4, h, .32); G.rod((s*x1*.97, 12.4+.6*(s < 0), z), (s*(x0+.3), 11.0, z), .05, 6, 'rail')
    lamps_tower(G, -20.9, 12.9, -74.6, 1.55, 'dark', -1, (-20.0, 11.2, -74.6))


# ---- the brackets of her 12.7 cm ----------------------------------------------------------------------------------------------------------------------------------------
HY, HR, HU = 10.25, 11.15, 10.1; HX = 21.1
HA = {1: [(21.3, 39.5, 0), (21.3, 23.5, 0), (21.5, -45.3, -.65), (21.5, -60.3, -.65)], -1: [(18.9, 78.0, 0), (19.9, 66.3, 0), (22.1, -35.6, -.65), (22.1, -49.3, -.65)]}
HS = ((-2.9, 3.35), (-.9, 3.2), (.45, 3.1), (2.7, 1.5), (2.7, -1.75), (.5, -3.3), (-.8, -3.35), (-2.9, -3.45))
def brackets(out):
    C = P('High_Angle_Brackets'); C.crease = 34; out.append(C)
    for s in S_:
        for x, z, d in HA[s]:
            g = d if d < -.5 else 0; hy, hr, hu = HY+g, HR+g, HU+g; w = lambda v: L.half(min(v, Z1), 9.4); q = [(x+a, z+b) for a, b in HS]; q[0] = (min(q[0][0], w(z+3.3)+.3), q[0][1]); q[-1] = (min(q[-1][0], w(z-3.3)+.3), q[-1][1]); ins = [(w(v)-.2, v) for v in run(z-3.45, z+3.35, 1.7)]; fl = ccw(sd(q+ins, s)); f = sd(q, s)
            C.prism(fl, hu, hy-.02, 'grey', top=False); C.prism(fl, hy-.021, hy, 'deck', bottom=False); lean(C, f, hu, f, hr, .05); [C.tube(at_(f, y), .055, 6, 'grey') for y in (hr, hu)]; [C.beam((s*(a+.03*(1 if a > x else 0)), hu, b), (s*(a+.03*(1 if a > x else 0)), hr-.02, b), .05, .08, 'grey') for a, b in q[1:-1]]; C.lathe([(2.05, 0), (2.05, .035), (0, .035)], s*x, hy, z, 'y', 44, 'grey')
            # the column under it, standing on a three-cornered shelf plated into her side
            y1, y0 = 8.25+g, 5.45+g*.3; cx = x-.35; C.lathe([(1.42, 0), (1.42, .06), (1.28, .1), (1.28, hu-y1-.3), (1.9, hu-y1), (0, hu-y1)], s*cx, y1, z+.3, 'y', 36, 'grey'); n = 16; hz = 4.9; ax = cx+1.6
            top = []; 
            for i in range(n+1): v = lerp(z+hz, z-hz, i/n); t = 1-abs(v-z-.3)/hz; b = L.half(min(v, Z1-.1) if v > Z1 else v, y1); top.append((max(b, lerp(b, ax, max(0, t)**.72)), v))
            A = [(s*a, y1, v) for a, v in top]; I = [(s*(L.half(min(v, Z1-.1) if v > Z1 else v, y1)-.08), y1, v) for _, v in top]; fs = [(i, i+1, n+2+i, n+1+i) for i in range(n)]; C.add(A+I, fs+[u[::-1] for u in fs], 'grey'); foot = (L.half(min(z+.5, Z1-.1), y0)-.02, y0, z+.5)
            R = []
            for k in range(7):
                t = k/6; R.append([(s*max(L.half(min(lerp(v, foot[2], t), Z1-.05), lerp(y1, y0, t))-.05, lerp(a, foot[0], t)), lerp(y1, y0, t), lerp(v, foot[2], t)) for a, v in top])
            m = n+1; V = [v for r in R for v in r]; fs = [(k*m+i, k*m+i+1, (k+1)*m+i+1, (k+1)*m+i) for k in range(6) for i in range(n)]; C.add(V, fs+[u[::-1] for u in fs], 'grey'); C.tube(A, .05, 6, 'grey')
            [C.box(.55, 1.1, .8, s*(w(min(z+e, Z1-.5))+.45), hy+.55, z+e, .03, 'rail') for e in ((-3.0, 2.95) if x < 21.6 and x > 20 else ())]
    # the boats slung in her side between each pair, on a pair of stub beams
    for s, z, x, y in ((1, 31.4, 20.05, 8.75), (1, -52.9, 20.15, 8.2), (-1, -42.45, 20.3, 8.5)):
        afloat(out, 'Slung_Boat'+('_A' if z < 0 else ''), boat, s*x, y, z, 7.6, 1.9, 1.05, 0); [(C.beam((s*(L.half(z+e, y-.1)-.1), y-.1, z+e), (s*(x+1.15), y-.1, z+e), .26, .22, 'grey'), C.box(.5, .24, .4, s*(x+1.0), y+.05, z+e, .03, 'grey')) for e in (-2.5, 2.5)]; C.beam((s*x, y-.02, z-2.6), (s*x, y-.02, z+2.6), .16, .14, 'grey')


# ---- her wireless masts ------------------------------------------------------------------------------------------------------------------------------------------------
MASTS = {1: [(17.4, 80.7), (20.9, 49.0)], -1: [(21.8, -59.6), (19.5, -91.5)]}
def lmast(p, x, y0, z):
    "her lattice masts: four legs drawn in, a stayed diamond two thirds up, a boxed head with the yard on it, a pole"
    yl, yy, yt, yc = 25.3, 26.92, 28.7, 20.9; p.loft([[(x+sx*.62*k, v, z+sz*.62*k) for sx, sz in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for v, k in ((y0-.4, 1.05), (y0+.12, 1.05), (y0+.2, .9))], 'grey')
    w = lambda y: lerp(.56, .17, (y-y0)/(yl-y0)); c = lambda y, i: (x+((-1, 1, 1, -1)[i])*w(y), y, z+((-1, -1, 1, 1)[i])*w(y)); [p.tube([c(y0+.1, i), c(yl, i)], .065, 6, 'grey') for i in range(4)]; Y = [y0+.15]
    while Y[-1] < yl-.5: Y.append(min(yl, Y[-1]+w(Y[-1])*2.1+.12))
    for k, (a, b) in enumerate(zip(Y, Y[1:])):
        for i in range(4): j = (i+1) % 4; p.rod(c(b, i), c(b, j), .032, 4, 'grey'); p.rod(c(a, i), c(b, j), .03, 4, 'grey'); p.rod(c(a, j), c(b, i), .03, 4, 'grey')
    p.loft([[(x+sx*h, v, z+sz*h) for sx, sz in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for v, h in ((yl-.3, .23), (yl, .22), (yy+.1, .13), (yy+.12, .2), (yy+.3, .2))], 'grey'); p.tube([(x, yy+.2, z), (x, yt, z)], .045, 7, 'grey'); p.beam((x-1.55, yy, z), (x+1.55, yy, z), .13, .13, 'grey')
    r = 1.3; q = [(x-r, z), (x, z+r), (x+r, z), (x, z-r)]; p.tube([(a, yc, b) for a, b in q], .05, 6, 'grey', closed=True)
    for a, b in q: f = lambda y: (x+(a-x)/r*w(y), y, z+(b-z)/r*w(y)); p.rod((a, yc, b), f(yc), .045, 5, 'grey'); p.rod((a, yc, b), f(yl-.35), .035, 5, 'grey'); p.rod((a, yc, b), f(yc-1.6), .035, 5, 'grey')
    return yt, yy
GAFF = {1: 1, -1: -1}
def masts(out):
    M_ = P('Wireless_Masts'); out.append(M_); W = P('Mast_Aerials'); out.append(W)
    for s in S_:
        Q = []
        for x, z in MASTS[s]: yt, yy = lmast(M_, s*x, GF, z); Q.append(Vector((s*x, yy, z)))
        M_.loft([[(Q[0].x+a*w, 25.55+b*h, z) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for z, w, h in ((Q[0].z+.1, .09, .16), (Q[0].z+2.0, .03, .03))], 'grey'); M_.loft([[(Q[1].x+a*w, 25.55+b*h, z) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for z, w, h in ((Q[1].z-.1, .09, .16), (Q[1].z-2.0, .03, .03))], 'grey')
        A, B_ = (Q[1], Q[0]) if s > 0 else (Q[0], Q[1]); sag = Vector((0, -.25, 0))
        for e in (-1.4, 0, 1.4): d = Vector((e, 0, 0)); m = A.lerp(B_, .27)+d+sag; W.tube([tuple(A+d), tuple(m), tuple(A.lerp(B_, .6)+d+sag), tuple(B_+d)], .016, 3, 'rail'); W.rod(tuple(m), (s*(XN(s, m.z-2.6, 12.9)+.05), 12.9, m.z-2.6+e*.3), .016, 3, 'rail')
    G = M_; q = [(15.3, 82.3), (18.5, 82.2), (18.7, 79.8)]; f = ccw([*q, (15.0, 79.8), (13.0, 80.4)]); G.prism(f, GF-.14, GF, 'grey'); lines_on(G, q, GF, h=1.0, wires=3, every=1.3); G.beam((17.6, GF-.14, 81.6), (L.half(80.3, 8.9), 8.9, 80.4), .16, .2, 'grey')


# ---- her bow: what stands over her open forecastle ------------------------------------------------------------------------------------------------------------------------
def on_(s, z, y, d=.02):
    a = math.atan2(-(L.half(z+.5, y)-L.half(z-.5, y)), 1.0); b = math.atan2(L.half(z, y+.35)-L.half(z, y-.35), .7); return T(s*(L.half(z, y)+d), y, z) @ RY(s*(pi/2-a)) @ RX(b)
BG = [(6.6, 11.3, 126.3, .3), (2.9, 11.3, 126.6, .1), (-2.9, 11.3, 126.6, -.1), (-6.9, 11.3, 126.6, -.3)]
TB_ = [(8.55, 124.3), (8.7, 125.4), (8.9, 128.2), (7.6, 129.5), (3.1, 129.7), (1.4, 129.3), (0, 128.2), (-1.4, 129.3), (-3.1, 129.9), (-7.9, 129.5), (-9.3, 128.2), (-9.4, 125.9), (-8.7, 124.3)]
def bow(out):
    F = P('Bow'); F.crease = 34; out.append(F); u = lambda z: sheer(z)
    # the joined tubs of her foremost triples, their floor run in under her deck's fore end
    f = ccw(TB_+[(-9.0, 120.5), (9.0, 120.5)]); y = 11.3; F.prism(f, y-.16, y-.01, 'grey', top=False); F.prism(f, y-.011, y, 'deck', bottom=False); lean(F, TB_, y-.16, [(a*1.01, b) for a, b in TB_], 12.25, .05); F.tube(at_([(a*1.01, b) for a, b in TB_], 12.25), .05, 6, 'grey'); F.tube(at_(TB_, y-.13), .05, 6, 'grey'); [F.beam((a*1.002, y-.12, b), (a*1.012, 12.22, b), .05, .08, 'grey') for a, b in TB_]; [F.lathe([(1.2, 0), (1.2, .03), (0, .03)], x, y, z, 'y', 34, 'grey') for x, _, z, _ in BG]
    for z in run(121.2, 128.6, 1.85): w = 8.3 if z < 128 else 7.6; F.beam((-w, y-.28, z), (w, y-.28, z), .09, .24, 'grey')
    V = [(-9.0, y, 120.5), (9.0, y, 120.5), (9.0, U(120.5)+.02, 120.5), (-9.0, U(120.5)+.02, 120.5)]; F.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); [F.box(.95, 1.25, .6, x, y+.63, 121.2, .04, 'rail') for x in (-7.6, -6.2, -3.9, -.7, .7, 3.9, 6.2, 7.6)]; F.push(T(-2.2, 0, 120.52)); hatch_z(F, 0, y+.08, 13.3, .02, .75); F.pop(); eye_(F, 0, y+.01, 126.9, 0)
    for s in S_:
        # the shelf of her rockets, closed in behind, two sights ahead of them
        o = [(9.0, 123.0), (10.9, 123.8), (12.9, 123.9), (14.5, 122.9), (16.2, 116.0), (15.5, 110.0), (13.4, 108.8), (11.4, 108.7)]; fl = ccw(sd(o+[(11.3, 109.0), (11.3, 120.3), (9.0, 120.5)], s)); F.prism(fl, 11.2, 11.34, 'grey', top=False); F.prism(fl, 11.34, 11.35, 'deck', bottom=False); F.tube(at_(sd(o, s), 11.28), .07, 6, 'grey'); [eye_(F, s*a, 11.36, b, s*1.2) for a, b in ((13.1, 122.7), (13.5, 120.7))]
        w = [(11.35, 108.9), (11.3, 117), (10.9, 122.85), (8.95, 122.95), (8.95, 120.5)]; C = sd(w, s); V = [(a, v, b) for a, b in C for v in (11.2, U(b)+.02)]; f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(4)]; F.add(V, f+[g[::-1] for g in f], 'grey'); e = [(s*11.35, 11.2, 108.9), (s*11.35, U(108.9), 108.9), (0, U(108.9), 108.9), (0, 11.2, 108.9)]; F.add(e, [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); fl = [(0, 108.9), (s*11.35, 108.9), (s*11.3, 117), (s*10.9, 122.85), (s*8.95, 122.95), (s*8.95, 120.5), (0, 120.5)]; F.prism(ccw(fl), 11.18, 11.24, 'grey'); [F.beam((s*9.5, 11.1, z), (s*(13.9 if z > 121 else 15.4), 11.15, z), .1, .22, 'grey') for z in run(109.6, 122.6, 2.15)]
        for z in (112.6, 116.0): F.push(T(s*11.38, 11.4, z) @ RY(s*pi/2)); F.door(0, 0, 0, 'z+', .7, 1.6); F.pop()
        # the closed walk under her deck's edge abaft the shelf
        g = [(7.6, 108.85), (9.7, 108.8), (9.9, 103.6), (9.9, 97.6), (9.3, 96.4), (7.6, 96.3)]; lobed(F, g, 11.75, 12.7, 11.62, lambda z: 7.5, s); [F.tube(at_(sd(g, s), v), .045, 6, 'grey') for v in (12.7, 11.64)]; [F.beam((s*(a-.1), 12.65, b), (s*(a-.25), U(b)+.02, b), .07, .07, 'grey') for a, b in ((9.7, 107.2), (9.85, 99.5), (9.6, 97.2))]; [F.beam((s*7.7, 11.6, z), (s*7.7, U(z)+.02, z), .09, .09, 'grey') for z in (107.5, 104.5, 100, 97)]
        # the look-out house hung outboard of it on the broad raking pillar, panes all round its outer face
        h = [(9.2, 104.0), (10.4, 104.0), (10.75, 103.5), (11.6, 102.65), (11.5, 100.6), (11.0, 99.95), (9.2, 99.9)]; hh = ccw(sd(h, s)); y0, y1, y2, y3 = 9.8, 10.85, 11.65, 12.2; F.prism(hh, y0, y1, 'grey'); F.prism(hh, y2, y3, 'grey'); C = sd(h, s); V = [(a, v, b) for a, b in C for v in (y1, y2)]; f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(6)]; F.add(V, f+[q[::-1] for q in f], 'glass'); F.add([(a*.99, v, b) for a, v, b in V], f+[q[::-1] for q in f], 'black')
        for (a, b), (c, d) in zip(C, C[1:]): m = max(1, round(math.dist((a, b), (c, d))/1.05)); [F.beam((lerp(a, c, i/m), y1-.03, lerp(b, d, i/m)), (lerp(a, c, i/m), y2+.03, lerp(b, d, i/m)), .1, .1, 'grey') for i in range(m+1)]
        F.loft([[(s*(cx+a*.28), y, cz+b*hz) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))][::s] for y, cx, cz, hz in ((u(102.2)-.05, 6.1, 102.2, 1.6), (U(104.4)+.02, 12.3, 104.4, .75))], 'grey')
        # the pillars under her deck
        for (x0, z0), (x1, z1), a, b, yt in (((6.0, 118.5), (8.6, 119.9), .85, 1.1, 11.2), ((6.3, 114.4), (8.9, 113.3), .7, 1.0, 11.2), ((7.9, 95.2), (10.6, 92.4), .7, 1.3, None), ((8.9, 87.6), (12.0, 86.0), .6, 1.1, None)): yt = yt or U(z1)+.02; pillar_(F, (s*x0, u(z0)-.03, z0), (s*x1, yt, z1), a*.5, a, a*.75, b*1.1, 24, .3); F.box(a*1.5, .08, a*2.5, s*x0, u(z0)+.03, z0, .03, 'grey')
        for z0, z1, x in ((122.6, 124.4, 4.2), (126.6, 127.0, 3.3)): F.tube([(s*x, u(z0)-.03, z0), (s*(x+1.6), 11.16, z1)], .13, 10, 'grey')
        for z, x in ((105.5, 6.5), (98, 7.0), (91, 7.6), (84.3, 9.0)): F.lathe([(.34, 0), (.34, .06), (.2, .16), (.19, U(z)-u(z)-.05), (.34, U(z)-u(z)+.02), (0, U(z)-u(z)+.02)], s*(x-3.2), u(z)-.02, z, 'y', 18, 'grey')
        # a sight's round tub at her hangar's shoulder
        cup(F, s, 15.3, 87.5, 10.35, 1.15, 1.05); F.beam((s*15.3, 10.2, 87.5), (s*(L.half(85.5, 7.3)-.1), 7.6, 85.5), .3, .5, 'grey'); F.beam((s*14.9, 11.3, 86.5), (s*13.4, 13.6, 84.6), .09, .09, 'grey')
        # her rail, mooring gear, the anchor, the long strake
        lines_on(F, [(s*(L.edge(z)-.12), z) for z in run(126.3, 82.0, 1.75)], lambda x, z: sheer(z), h=1.0, wires=3, every=1.75); F.tube([(s*(L.edge(z)+.015), sheer(z)-.01, z) for z in run(131.2, Z1+.1, 1.6)], .06, 6, 'grey'); [bitts_(F, s*a, u(z), z, .0) for a, z in ((3.4, 124.6), (5.3, 113.5), (5.9, 104.0), (7.0, 93.0))]
        winch(F, s*2.6, u(106.5), 106.5, 0); [(F.lathe([(0, -.6), (.66, -.6), (.66, -.54), (.4, -.54), (.46, -.48), (.46, .48), (.4, .54), (.66, .54), (.66, .6), (0, .6)], s*4.6, u(z)+.8, z, 'x', 22, 'canvas'), [F.beam((s*4.6+e*.66, u(z)-.02, z+k*.4), (s*4.6+e*.66, u(z)+.8, z), .07, .08, 'dark') for e in S_ for k in S_]) for z in (100.2, 97.6, 95.0)]
        K = [(131.2, 9.0), (124, 8.75), (118, 8.5), (112, 8.35), (104.8, 8.0), (94.1, 7.42), (92.2, 6.6), (88, 5.95), (76, 5.55), (18, 5.68), (-38, 5.6), (-53, 3.35), (-63.5, 2.75), (-98, 3.9), (-100.7, 3.9), (-102.4, 5.45), (-118, 5.75), (-127.2, 5.85)]; q = []
        for (a, h), (b, k) in zip(K, K[1:]): m = max(1, round((a-b)/1.6)); q += [(lerp(a, b, i/m), lerp(h, k, i/m)) for i in range(m)]
        q.append(K[-1]); F.tube([(s*(L.half(z, v)+.01), v, z) for z, v in q], .09, 7, 'grey')
        F.tube([(s*(L.half(z, 1.45)+.0), 1.45, z) for z in run(121, -118, 2)], .025, 5, 'grey')
        with F.at(on_(s, 126.9, 7.6, .04) @ T(0, 0, 0) @ Matrix.Rotation(s*.9, 4, 'Z')): F.lathe([(.62, 0), (.6, .1), (.42, .12), (0, .03)], 0, .45, -.06, 'z', 26, 'grey'); F.beam((0, .5, .14), (0, -.75, .14), .2, .18, 'rail'); [F.tube([(0, -.82, .15), (e*.58, -.58, .18), (e*.92, .1, .15)], .12, 8, 'rail') for e in S_]; F.beam((-.85, -.76, .14), (.85, -.76, .14), .18, .17, 'rail')
        for z in (15.5, 11.5, -2.8, -11, -20.1, -28.4, -36.6, -50.8, 30.2, 44.4, 61.9): y0, y1 = .15, 4.2; V = [(s*(L.half(z, v)+d), v, z+k*.33) for v in run(y0, y1, .5) for d, k in ((-.05, -1), (.22, -1), (.22, 1), (-.05, 1))]; n = len(run(y0, y1, .5)); f = [(4*i+j, 4*i+j+1, 4*i+j+5, 4*i+j+4) for i in range(n-1) for j in range(3)]; F.add(V, f+[g[::-1] for g in f]+[(4*n-4, 4*n-3, 4*n-2, 4*n-1), (4*n-1, 4*n-2, 4*n-3, 4*n-4), (0, 1, 2, 3), (3, 2, 1, 0)], 'grey')                # her pumps' discharges
    # the low bulwark round her very stem, its two fairleads, and the crest on its head
    Z = [132.05, 131.5, 130.6, 129.6, 128.6, 127.6, 126.6]; hh = lin([(132.1, 1.0), (129, .95), (127.6, .6), (126.4, .02)])
    for s in S_:
        a = [(s*(L.edge(z)-.01), sheer(z)-.05, z) for z in Z]; b = [(s*(L.edge(z)+.12*hh(z)), sheer(z)+hh(z), z+.12*hh(z)) for z in Z]; c = [(x-s*.07, y, z) for x, y, z in b]; d = [(x-s*.07, y, z) for x, y, z in a]; n = len(Z); V = a+b+c+d; f = [(k*n+i, k*n+i+1, (k+1)*n+i+1, (k+1)*n+i) for k in range(3) for i in range(n-1)]; F.add(V, f+[g[::-1] for g in f], 'grey'); F.tube(b, .05, 6, 'grey')
        for z in (130.1, 128.1): x = L.edge(z); F.push(T(s*(x+.05), sheer(z)+.42, z) @ RY(s*(pi/2-math.atan2(L.edge(z-.5)-L.edge(z+.5), 1)))); F.cube(.62, .34, .22, 0, 0, 0, 'black'); F.tube([(.36*math.cos(t), .22*math.sin(t), .12) for t in [2*pi*i/18 for i in range(18)]], .07, 6, 'grey', closed=True); F.pop()
    w = L.edge(132.05); b = w+.12; V = [(w, sheer(132.05)-.05, 132.05), (b, sheer(132.05)+1.0, 132.17), (-b, sheer(132.05)+1.0, 132.17), (-w, sheer(132.05)-.05, 132.05)]; V += [(x, y, z-.07) for x, y, z in V]; F.add(V, [(0, 1, 2, 3), (3, 2, 1, 0), (4, 5, 6, 7), (7, 6, 5, 4)], 'grey'); F.tube([V[1], V[2]], .05, 6, 'grey')
    with F.at(T(0, 9.95, 132.3) @ RX(.12)): F.lathe([(.1, -1.0), (.5, -.3), (.68, -.08), (.68, .08), (.54, .12), (.22, .16), (0, .17)], 0, 0, 0, 'z', 36, 'brass'); [F.beam((.26*math.cos(t), .26*math.sin(t), .15), (.6*math.cos(t), .6*math.sin(t), .1), .1, .03, 'brass') for t in [2*pi*i/16 for i in range(16)]]
    F.lathe([(.85, 0), (.85, .12), (.5, .25), (.45, .75), (.78, 1.0), (.78, 1.15), (0, 1.2)], 2.2, u(117.5), 117.5, 'y', 28, 'rail'); F.lathe([(.85, 0), (.85, .12), (.5, .25), (.45, .75), (.78, 1.0), (.78, 1.15), (0, 1.2)], -2.2, u(117.5), 117.5, 'y', 28, 'rail'); F.lathe([(.05, 0), (.04, 2.2), (0, 2.2)], 0, 9.9, 130.9, 'y', 8, 'rail')


# ---- her stern under the deck's after end ------------------------------------------------------------------------------------------------------------------------------
SGN = [(4.6, 11.2, -125.9), (.45, 11.2, -125.9), (-3.65, 11.2, -125.9)]
def stern(out):
    F = P('Quarterdeck'); F.crease = 34; out.append(F); u = lambda z: sheer(z); y = 11.2
    d = [(6.9, -123.3), (6.6, -126.3), (5.7, -127.8), (3.6, -127.8), (2.5, -126.95), (1.5, -127.8), (-.65, -127.8), (-1.7, -126.95), (-2.5, -127.8), (-4.7, -127.8), (-5.9, -126.2), (-6.4, -123.3)]; g = ccw(d); F.prism(g, y-.16, y-.01, 'grey', top=False); F.prism(g, y-.011, y, 'deck', bottom=False); q = d; lean(F, q, y-.16, [(a*1.01, b) for a, b in q], 12.35, .05); F.tube(at_([(a*1.01, b) for a, b in q], 12.35), .05, 6, 'grey'); F.tube(at_(q, y-.13), .05, 6, 'grey'); [F.lathe([(1.15, 0), (1.15, .03), (0, .03)], x, y, z, 'y', 32, 'grey') for x, _, z in SGN]
    # the round stage of their sight, hung off the middle tub on a sloped foot
    cx, cz = 2.05, -128.95; F.lathe([(.8, -.22), (1.08, 0), (1.08, .98), (1.03, .98), (1.03, .03), (0, .03)], cx, 11.05, cz, 'y', 40, 'grey'); eye_(F, cx, 11.09, cz, pi); F.beam((1.35, 11.1, -128.3), (1.5, 11.15, -127.6), .5, .08, 'grey')
    F.loft([[(cx+a*w, v+b*h*.35, z+b*h*.75) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for v, z, w, h in ((6.45, -125.1, .34, .6), (8.6, -127.1, .3, .5), (10.85, -129.0, .42, .55))], 'grey')
    # the house under the guns' stage with its row of windows, the beam under it, the open frame it stands on
    h = [(8.1, -115.9), (8.1, -123.25), (-8.1, -123.25), (-8.1, -115.9)]; F.prism(ccw(h), 9.55, 11.05, 'grey')
    for s in S_:
        for z in (-118.15, -119.0, -120.6, -121.45): F.cube(.03, .5, .74, s*8.11, 10.3, z, 'black'); F.tube([(s*8.13, a, z+b) for a, b in ((10.05, -.37), (10.05, .37), (10.55, .37), (10.55, -.37))], .025, 5, 'grey', closed=True); F.beam((s*8.13, 10.05, z), (s*8.13, 10.55, z), .03, .05, 'grey')
        F.beam((s*8.1, 9.5, -115.9), (s*8.1, 9.5, -123.3), .3, .26, 'grey')
        pillar_(F, (s*8.3, u(-115.8)-.03, -115.8), (s*12.3, 11.1, -116.2), .4, 1.1, .45, 1.0, 24, .3)                                      # the broad leg that leans aft
        for z0, z1, x0, x1 in ((-117.55, -117.55, 7.9, 7.9), (-119.8, -119.8, 7.0, 7.9), (-122.2, -122.2, 5.7, 7.8)): pillar_(F, (s*x0, u(z0)-.03, z0), (s*x1, 9.58, z1), .18, .24, .2, .3, 20, .5)
        F.tube([(s*3.4, u(-125.4)-.03, -125.3), (s*4.2, 11.06, -126.0)], .18, 12, 'grey')
        # the round foot that carries the shelf's after end on her quarter
        lines_on(F, [(s*(L.edge(z)-.12), z) for z in run(ZB-.8, -126.8, 1.7)], lambda x, z: sheer(z), h=1.0, wires=3, every=1.7); F.tube([(s*(L.edge(z)+.015), sheer(z)-.01, z) for z in run(ZB-.1, -126.2, 1.5)+[-127, -127.6]], .06, 6, 'grey')
        bitts_(F, s*8.6, u(-115), -115.4, -s*.2); bitts_(F, s*11.3, u(-101), -101.5, -s*.08); bitts_(F, s*5.0, u(-122.4), -122.0, -s*.5); F.lathe([(.3, 0), (.3, .08), (.16, .16), (.14, .5), (.24, .6), (0, .62)], s*3.0, u(-126.0), -126.0, 'y', 16, 'rail')
    winch(F, 0, u(-118.5), -118.5, pi); F.lathe([(.8, 0), (.8, .12), (.5, .25), (.45, .7), (.72, .92), (.72, 1.05), (0, 1.1)], 0, u(-124), -124.2, 'y', 28, 'rail'); F.rod((0, u(-127.5), -127.5), (0, 9.5, -128.2), .04, 8, 'rail')


RK = {s: [(13.5, 117.2), (13.4, 113.9), (13.2, 110.7), (16.0, -113.3), (15.5, -117.4), (14.9, -121.9)] for s in S_}
PARTS = [flight_deck, nets, sides, galleries, brackets, sponson, masts, bow, stern, island, bridge, topside, after_house, deck_tubs, funnel, mast]
