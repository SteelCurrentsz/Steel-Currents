"""Steel Currents: Naval Battles. The Landing Craft Mechanized: an LCM(8), seventy-four feet of welded
steel with a ramp for a bow, a well that takes two Shermans nose to tail and a pilothouse on her after
deck.

*Off the Army's manual of her* (TM 55-1905-221-14-1): her figures, 74 ft by 21 ft, her well 42 ft by
15 ft, and its view of her from over her bow, for how she is laid out -- the oval covers along her
well, the cleats of its floor in two lanes, the rails along her side decks, her pilothouse with its
windows and canopy, the ventilators, the hatches fore and aft of it, her exhausts. *Worked out*: her
sections and the run of her bottom, the inside of her tunnels, the framing of her ramp. Metres: z from
her middle with the ramp up, y from her waterline. Her ramp is drawn lying level in the frame of its
hinge (see build/prepare-landing-craft.mjs)."""
import sys
from common import *
from fine import bend
from pt import surf, window, fix

# ---- her lines ---------------------------------------------------------------------------------------------------
ZA, ZH, ZT = -11.0, 8.35, 10.95; HY = -.02; YT = 2.62                                       # her transom, the hinge of her ramp, the head of her bow; how high each stands
LEAN = math.atan2(YT-HY, ZT-ZH-.05)
E_ = table([(-11, 2.98), (-10.4, 3.12), (-9, 3.2), (4.5, 3.2), (6.5, 3.12), (8.5, 2.94), (10, 2.76), (11, 2.62)])                            # her half-breadth at her deck's edge
S_ = table([(-11, 1.62), (-4, 1.62), (1, 1.68), (5, 1.88), (8, 2.2), (11, 2.62)])                                                            # its height
C_ = table([(-11, 2.8), (-9, 2.96), (4, 2.98), (6, 2.9), (7.5, 2.76), (8.35, 2.62)])                                                         # her chine, and its height
CY = table([(-11, -.35), (-9, -.72), (-7, -.98), (-5, -1.08), (2.5, -1.08), (4.5, -.94), (6.5, -.56), (8.35, -.05)])
K = table([(-11, -.42), (-9, -.84), (-7, -1.16), (-5, -1.28), (2, -1.28), (4, -1.17), (6, -.76), (7.4, -.34), (8.35, -.07)])
XW = 2.28; ZW = -4.5; FL = .02; MD = 1.62                                                                                    # her well: its half-breadth, its after end, its floor; her after deck
ZP0, ZP1, XP, YP = -9.1, -7.3, .98, 3.92                                                                                 # her pilothouse


def fore(y): return ZH+.05+(y-HY)/math.tan(LEAN)
def half(z, y): return lerp(C_(min(z, ZH)), E_(z), max(0, min(1, (y-CY(min(z, ZH)))/(S_(z)-CY(min(z, ZH))))))


VIEWS = {'bow': ((12, 9, 21), (0, .6, 2), 40), 'quarter': ((-12, 9, -19), (0, .8, -3), 40), 'side': ((32, 4, 0), (0, .9, 0), 40), 'top': ((0, 30, 0), (0, 0, .01), 44), 'house': ((4.2, 5.2, -3.4), (0, 2.6, -8), 42), 'housea': ((-4.6, 4.8, -13), (0, 2.4, -8.4), 42),
         'well': ((0, 4.6, -6.4), (0, .4, 3), 54), 'horn': ((6.4, 4.4, 13), (2.4, 1.8, 8.8), 36), 'under': ((8, -5, -17), (0, -.6, -7.4), 40), 'walk': ((4.6, 3.6, 4.6), (2.4, 1.6, -.4), 50)}
SEATS, KINDS, SHEET = [], {}, {}


def build(posed='--look' in sys.argv):
    out = []; hull(out); well(out); sidedecks(out); afterdeck(out); house(out); under(out); ramp(out, posed); return out, {}


# ---- hull -----------------------------------------------------------------------------------------------------------------
def hull(out):
    H = P('Hull'); H.crease = 28; out.append(H); zs = [lerp(ZA, -6, i/14) for i in range(15)]+[lerp(-6, 2, i/6) for i in range(1, 7)]+[lerp(2, ZH, i/16) for i in range(1, 17)]; B, S = [], []
    U = (0, .1, .2, .28, .36, .44, .52, .62, .8, .94, 1)
    for i, z in enumerate(zs):
        c, cy, k = C_(z), CY(z), K(z); tun = max(0, min(1, (-5.8-z)/2.4)); f = i/(len(zs)-1)
        B.append([(c*u, lerp(k, cy, u**1.6)+tun*.42*max(0, 1-((u*c-1.2)/.62)**2)**.6*min(1, .55+.45*(z+11.0)/3), z) for u in U])                                 # her bottom, all but flat, two tunnels pressed up into it aft
        zd = z if z < 4 else lerp(4, ZT, (z-4)/(ZH-4)); S.append([(lerp(c, E_(zd), v)+.03*math.sin(pi*v), lerp(cy, S_(zd), v), lerp(z, zd, v)) for v in (0, .15, .35, .52, .7, .86, 1)])
    for sg in (1, -1):
        m = lambda G: [[(sg*x, y, z) for x, y, z in r] for r in G]; surf(H, m(B), 'hull', (0, -1, 0)); surf(H, m(S), 'hull', (sg, 0, 0))
        def strake(j, h0, h1, w, mat, frm=0, to=None):
            r = [q[j] for q in S][frm:to]; R = []
            for i, q in enumerate(r): a, b = r[max(0, i-1)], r[min(len(r)-1, i+1)]; n = Vector((b[2]-a[2], 0, a[0]-b[0])).normalized(); R.append([(sg*(q[0]-.03), q[1]+h0-.03, q[2]), (sg*(q[0]+n.x*w), q[1]+h0, q[2]+n.z*w), (sg*(q[0]+n.x*w), q[1]+h1, q[2]+n.z*w), (sg*(q[0]-.03), q[1]+h1+.03, q[2])])
            surf(H, R, mat, (sg, .2, 0)); [H.add(R[k], [(0, 1, 2, 3)], mat) for k in (0, -1)]
        strake(6, -.2, -.03, .075, 'grey'); strake(3, -.05, .05, .055, 'grey'); strake(0, -.03, .03, .03, 'hull')                        # her two rubbing strakes and the bar of her chine
        for z in [-10+1.52*i for i in range(12)]:                                                                                        # the stiffeners between them, standing out of her plating
            zd = z if z < 4 else None
            if zd is not None: y0, y1 = lerp(CY(z), S_(z), .52)+.06, S_(z)-.24; H.beam((sg*(half(z, y0)+.045), y0, z), (sg*(half(z, y1)+.045), y1, z), .05, .06, 'grey')
        # her exhausts, one before the other in her side, their flanges and the streak plate under
        for z in (-7.2, -6.2): x = half(z, .72)+.03; H.lathe([(.1, -.06), (.1, .05), (.13, .05), (.13, .02), (.19, .02), (.19, 0)][::-1], sg*x, .72, z, 'x' if sg > 0 else '-x', 20, 'dark'); H.lathe([(0, -.05), (.1, -.05)][::-1], sg*x, .72, z, 'x' if sg > 0 else '-x', 18, 'black'); [H.bolt(sg*(x+.02), .72+.16*math.cos(t), z+.16*math.sin(t), r=.012, ax='x' if sg > 0 else '-x') for t in [pi/4*k for k in range(8)]]
        for z, y in ((-9.6, .4), (-8.4, .45), (-3.1, .5), (.8, .5)): x = half(z, y)+.02; H.lathe([(.035, -.02), (.035, .02), (.055, .02), (.055, 0)][::-1], sg*x, y, z, 'x' if sg > 0 else '-x', 12, 'dark'); H.lathe([(0, -.0), (.035, 0)][::-1], sg*x, y, z, 'x' if sg > 0 else '-x', 10, 'black')
        for z in (-1.4, 2.4): x = half(z, 1.15); H.box(.03, .16, .34, sg*(x+.045), 1.15, z, .008, 'dark')                                                       # freeing slots through her side
        H.tube(bend([(sg*(half(3.4, 1.2)+.03), 1.3, 3.4), (sg*(half(3.4, 1.2)+.16), 1.3, 3.4), (sg*(half(3.4, 1.2)+.16), 1.08, 3.4), (sg*(half(3.4, 1.2)+.03), 1.08, 3.4)], .04, 3), .02, 8, 'dark')
        # her draught marks
        for k in range(5): y = .2+.2*k; H.box(.006, .1, .05, sg*(half(-10.2, y)+.03), y, -10.2, .001, 'white')
        # the face of her bow frame, plated from her side to her well
        q = S[-1]; surf(H, [[(sg*x, y, z) for x, y, z in q], [(sg*(XW-.0), max(y, FL), fore(max(y, FL))-.05) for x, y, z in q]], 'grey', (0, .3, 1))
    T0 = B[0]; W = S[0]; n = 11; G = []                                                                                          # her transom, flat, eased at its corners
    for v in range(7):
        x1, y1, _ = W[v]; r = []
        for i in range(n):
            f = i/(n-1); x = x1*f; yb = next((ya+(yb_-ya)*(x-xa)/(xb-xa) for (xa, ya, _), (xb, yb_, _) in zip(T0, T0[1:]) if xa <= x+1e-6 <= xb+1e-4), CY(ZA)); t = (y1-W[0][1])/(W[-1][1]-W[0][1]); r.append((x, lerp(yb, S_(ZA), t) if v else yb, ZA-.0))
        G.append(r)
    for sg in (1, -1): surf(H, [[(sg*x, y, z) for x, y, z in r] for r in G], 'hull', (0, 0, -1))
    H.beam((-2.98, 1.555, ZA-.03), (2.98, 1.555, ZA-.03), .1, .22, 'grey'); H.beam((-2.9, .72, ZA-.02), (2.9, .72, ZA-.02), .06, .12, 'grey')
    for x in (-2.2, -1.1, 0, 1.1, 2.2): H.beam((x, .8, ZA-.02), (x, 1.42, ZA-.02), .06, .05, 'grey')
    for sg in (1, -1): [H.box(.3, .045, .1, sg*2.45, .15+.3*k, ZA-.06, .01, 'grey') for k in range(4)]                                    # the steps up her quarter
    # her side decks and her after deck
    for sg in (1, -1):
        z_ = [lerp(ZW, 4, i/6) for i in range(7)]+[lerp(4, ZT-.02, i/8) for i in range(1, 9)]; surf(H, [[(sg*XW, S_(z), min(z, fore(S_(z))-.05)), (sg*lerp(XW, E_(z), .5), S_(z)+.012, z), (sg*E_(z), S_(z), z)] for z in z_], 'deck', (0, 1, 0))
    surf(H, [[(q*E_(z), MD+.03*(1-q*q), z) for q in (-1, -.72, -.4, 0, .4, .72, 1)] for z in (ZA, -10.7, -10.4, -9.6, -8.5, -7, -5.5, ZW)], 'deck', (0, 1, 0))


# ---- her well ----------------------------------------------------------------------------------------------------------------
def well(out):
    W = P('Well'); W.crease = 30; out.append(W); ze = lambda y: fore(y)-.05
    surf(W, [[(x, FL, z) for x in (-XW, 0, XW)] for z in (ZW, 0, 4, ZH+.06)], 'deck', (0, 1, 0)); n = 0; z = ZW+.35
    while z < ZH-.15:                                                                                                     # its cleats, two lanes with a bare one between
        for sg in (1, -1): W.beam((sg*.42, FL+.012, z), (sg*(XW-.1), FL+.012, z), .045, .03, 'grey')
        z += .2; n += 1
    for z in (-3.6, -1.2, 1.2, 3.6, 6.2):                                                                                 # the lashing points let into it
        for x in (-.21, .21, ): W.lathe([(.075, 0), (.075, .008), (.055, .01), (.05, -.0), (0, -.0)], x, FL+.004, z, 'y', 16, 'dark'); W.tube([(x-.05, FL+.01, z), (x+.05, FL+.01, z)], .01, 6, 'grey')
    ys = [FL, .55, 1.1, None]
    for sg in (1, -1):
        rows = []
        for i in range(17): f = i/16; r = []; [r.append((sg*XW, (y if y is not None else S_(lerp(ZW, ZT, f))), lerp(ZW, ze(y if y is not None else S_(ZT)), f))) for y in ys]; rows.append(r)
        surf(W, rows, 'grey', (-sg, 0, 0)); e = [r[-1] for r in rows]; [W.beam((a[0]-sg*.015, a[1]+.01, a[2]), (b[0]-sg*.015, b[1]+.01, b[2]), .05, .05, 'grey') for a, b in zip(e, e[1:])]                                 # the coaming bar along its head
        W.beam((sg*(XW-.05), FL+.13, ZW+.1), (sg*(XW-.05), FL+.13, ZH-.1), .09, .1, 'grey'); W.beam((sg*(XW-.03), 1.32, ZW+.1), (sg*(XW-.03), 1.34, ze(1.3)-.15), .05, .06, 'grey')
        for z in (-3.5, -1.75, -.85, .95, 2.65, 4.6): cover(W, sg, .78, z)
        for z in (-2.65, 1.8, 5.55): [W.tube(bend([(sg*XW, .42+.3*k, z-.15), (sg*(XW-.085), .42+.3*k, z-.15), (sg*(XW-.085), .42+.3*k, z+.15), (sg*XW, .42+.3*k, z+.15)], .03, 2), .013, 7, 'grey') for k in range(5)]                 # rungs up to her side deck
        W.box(.03, .72, .46, sg*(XW-.012), .82, 6.5, .05, 'grey'); W.box(.03, .6, .34, sg*(XW-.028), .82, 6.5, .04, 'grey'); W.box(.09, .3, .24, sg*(XW-.05), 1.0, 7.45, .015, 'dark'); W.lathe([(.035, 0), (.035, .05), (.05, .06), (.05, .08), (0, .09)], sg*(XW-.09), 1.0, 7.45, '-x' if sg > 0 else 'x', 12, 'red')       # the winch's plate and its stop
        for z in (-4.1, -.1, 3.6): W.box(.05, .1, .1, sg*(XW-.03), 1.18, z, .01, 'dark'); W.lathe([(.045, -.012), (.06, -.012), (.06, .012), (.045, .012), (.045, -.012)], sg*(XW-.07), 1.12, z, 'z', 14, 'dark')
        # the hook that holds her ramp, swung on the bow frame
        W.push(T(sg*(XW-.06), 1.45, 8.9)); W.side([(-.05, .3), (.05, .3), (.07, -.1), (.16, -.16), (.14, -.24), (-.02, -.2), (-.06, -.05)], .035, 0, mat='dark'); W.cyl(.04, .1, 0, .24, 0, 'x', 12, .008, 'grey'); W.pop()
    # its after bulkhead: covers, rungs, the rail over it
    surf(W, [[(x, FL, ZW), (x, MD+.02, ZW)] for x in (-XW, 0, XW)], 'grey', (0, 0, 1)); W.beam((-XW, MD+.03, ZW+.01), (XW, MD+.03, ZW+.01), .05, .06, 'grey'); W.beam((-XW, FL+.13, ZW+.05), (XW, FL+.13, ZW+.05), .1, .1, 'grey')
    for x in (-1.5, -.5, .5, 1.5): W.beam((x, FL+.1, ZW+.025), (x, MD, ZW+.025), .06, .05, 'grey')
    for x in (-1.0, 1.0): W.push(T(x, .8, ZW) @ RY(-pi/2)); cover(W, 0, 0, 0); W.pop()
    [W.tube(bend([(-2.0-.16, .42+.3*k, ZW), (-2.0-.16, .42+.3*k, ZW+.085), (-2.0+.16, .42+.3*k, ZW+.085), (-2.0+.16, .42+.3*k, ZW)], .03, 2), .013, 7, 'grey') for k in range(5)]
    W.box(.34, .5, .16, 2.0, .62, ZW+.09, .02, 'red'); W.box(.24, .3, .01, 2.0, .64, ZW+.175, .01, 'white')


def cover(p, sg, y, z):
    """The oval cover of a manhole: its ring, its plate, a dog across it either side, its grips."""
    p.push(T(sg*XW, y, z) if sg else T(0, 0, 0)); s = -sg if sg else 1; n = 28; o = lambda a, b, x: [(s*x, b*math.sin(2*pi*i/n), a*math.cos(2*pi*i/n)) for i in range(n)]
    R = [o(.29, .23, .0), o(.29, .23, .025), o(.245, .185, .025), o(.24, .18, .05), o(.2, .14, .056)]; V = [q for r in R for q in r]; p.add(V, [(a*n+i, a*n+(i+1) % n, (a+1)*n+(i+1) % n, (a+1)*n+i) for a in range(4) for i in range(n)]+[tuple(range(4*n, 5*n))], 'grey')
    [p.bolt(s*.025, .207*math.sin(t), .267*math.cos(t), r=.012, ax='x' if s > 0 else '-x') for t in [2*pi*i/16 for i in range(16)]]
    for e in (-1, 1): p.beam((s*.05, -.2, e*.33), (s*.05, .2, e*.33), .035, .04, 'dark'); [p.box(.06, .05, .05, s*.03, h, e*.33, .008, 'dark') for h in (-.19, .19)]
    p.tube(bend([(s*.05, -.05, -.07), (s*.09, -.05, -.07), (s*.09, -.05, .07), (s*.05, -.05, .07)], .02, 2), .009, 6, 'dark'); p.pop()


def rail(p, q, y, h=.95, wires=3, r=.02):
    """Stanchions in their sockets with wires through them; the last at each end stayed."""
    pt = [Vector((x, y(z) if callable(y) else y, z)) for x, z in q]; up = Vector((0, h, 0))
    for a in pt: p.tube([tuple(a), tuple(a+up)], r, 9, 'grey'); p.lathe([(r*2.6, 0), (r*2.6, .012), (r*1.6, .02), (r*1.6, .1), (r, .11)], *a, 'y', 10, 'grey'); p.lathe([(r, 0), (r*1.35, .01), (r*1.2, .03), (0, .035)], *(a+up), 'y', 9, 'grey')
    for k in range(wires):
        t = (k+1)/wires*.98
        for a, b in zip(pt, pt[1:]): m = (a+b)/2+up*t-Vector((0, .012, 0)); p.tube([tuple(a+up*t), tuple(m), tuple(b+up*t)], .006, 5, 'rail')


def bitts(p, x, y, z, a=0.0, s=1.0):
    p.push(T(x, y, z) @ RY(a)); p.box(.2*s, .025, .62*s, 0, .012, 0, .01, 'dark'); [p.lathe([(.075*s, 0), (.07*s, .02), (.07*s, .24*s), (.095*s, .26*s), (.095*s, .285*s), (.05*s, .3*s), (0, .3*s)], 0, .02, e*.19*s, 'y', 16, 'dark') for e in (-1, 1)]; p.pop()


# ---- her side decks ------------------------------------------------------------------------------------------------------------
def sidedecks(out):
    D = P('Side_Decks'); D.crease = 32; out.append(D)
    for sg in (1, -1):
        rail(D, [(sg*(E_(z)-.12), z) for z in [-4.2+1.55*i for i in range(9)]+[9.4]], S_); a = (sg*(E_(9.4)-.12), S_(9.4)+.9, 9.4); D.rod(a, (sg*(E_(10.2)-.12), S_(10.2), 10.2), .012, 6, 'grey')
        for z in (-3.6, 6.9): bitts(D, sg*2.78, S_(z), z, 0, .85)
        D.tube(bend([(sg*2.5, S_(9.6), 9.45), (sg*2.5, S_(9.6)+.17, 9.5), (sg*2.5, S_(9.6)+.17, 9.75), (sg*2.5, S_(9.6), 9.8)], .05, 3), .025, 9, 'dark')
        # the head sheave of her ramp's wire at her bow, its guard, the lead along her deck to the winch
        z = 10.1; y = S_(z)+.16; D.push(T(sg*2.44, y, z)); D.lathe([(0, -.05), (.15, -.05), (.165, -.04), (.12, -.014), (.12, .014), (.165, .04), (.15, .05), (0, .05)], ax='x', seg=26, mat='grey'); [D.side([(-.16, -.18), (.16, -.18), (.09, .16), (-.09, .16)], .016, s*.075, mat='dark') for s in (-1, 1)]; D.cyl(.035, .22, 0, 0, 0, 'x', 12, .006, 'dark'); D.pop()
        D.rod((sg*2.44, y+.13, z-.05), (sg*2.44, S_(7.6)+.1, 7.6), .014, 7, 'dark'); D.box(.26, .14, .4, sg*2.44, S_(7.4)+.07, 7.35, .02, 'grey'); D.lathe([(.05, 0), (.05, .02), (.03, .03)], sg*2.44, S_(7.4)+.14, 7.5, 'y', 12, 'dark')
        for z in (-2.2, .8, 3.9): D.lathe([(.05, 0), (.055, .015), (.05, .03), (0, .035)], sg*2.6, S_(z)+.005, z, 'y', 12, 'dark')                          # sounding plugs
        for z in (-1.4, 2.2, 5.4): x = sg*2.72; y = S_(z); D.push(T(x, y, z)); D.lathe([(.2, 0), (.2, .02), (.17, .03), (0, .03)], ax='y', seg=22, mat='grey'); [D.bolt(.18*math.cos(t), .02, .18*math.sin(t), r=.01) for t in [pi/5*k for k in range(10)]]; D.pop()
        # fenders of old tyre and rope hung over her side
        for z in (-9.2, -5.4, .0): x = E_(z)+.16; y = .95; D.lathe([(.18, -.075), (.29, -.085), (.33, -.05), (.33, .05), (.29, .085), (.18, .075), (.17, 0), (.18, -.075)], sg*x, y, z, 'x', 24, 'black'); [D.tube([(sg*x, y+.28, z+e*.05), (sg*(x-.06), S_(z)+.02, z+e*.1), (sg*(E_(z)-.12), S_(z)+.03, z+e*.12)], .011, 6, 'canvas') for e in (-1, 1)]
    for k, q in enumerate(((.08, .12, .16, .2, .24), (.1, .14, .18, .22))): [D.lathe([(r, 0), (r+.035, 0), (r+.035, .035), (r, .035), (r, 0)], -2.74, S_(-2.6)+.012+.034*k, -2.75, 'y', 24, 'canvas') for r in q]


# ---- her after deck ------------------------------------------------------------------------------------------------------------------
def afterdeck(out):
    A = P('After_Deck'); A.crease = 32; out.append(A); y = MD+.02
    q = [(E_(-4.6)-.12, -4.7), (E_(-6)-.12, -6.1), (3.08, -7.5), (3.08, -8.9), (3.02, -10.2), (2.76, -10.82), (1.5, -10.86), (0, -10.86)]; rail(A, q+[(-a, b) for a, b in q[::-1][1:]], MD); rail(A, [(x, ZW-.12) for x in (-2.1, -1.4, -.7, 0, .7, 1.4, 2.1)], MD, .95)
    # ventilators, one a side and a pair by the bulkhead, hooded, on their pipes
    for x, z, r in ((2.42, -5.3, .19), (-2.42, -5.3, .19), (1.75, -9.5, .15), (-1.75, -9.5, .15)):
        A.lathe([(r*1.5, 0), (r*1.5, .02), (r, .03), (r, .62), (r*1.25, .66), (r*1.75, .72), (r*1.8, .82), (r*1.5, .95), (r*.8, 1.02), (0, 1.04)], x, MD, z, 'y', 26, 'grey'); A.bolts(10, r*1.28, x, MD+.02, z, r=.012); A.cyl(.012, .16, x+r*1.0, MD+.4, z, 'x', 8, .003, 'dark'); A.lathe([(.05, -.008), (.065, -.008), (.065, .008), (.05, .008), (.05, -.008)], x+r*1.0+.09, MD+.4, z, 'x', 14, 'red')
    # the engine room's hatch before her pilothouse, the lazarette's abaft it, the bolted plates over her engines
    def hatch(x, z, w, l, h, hinge):
        A.box(w, h, l, x, y+h/2, z, .015, 'grey'); A.box(w+.07, .05, l+.07, x, y+h+.02, z, .02, 'grey'); [A.box(w*.82, .02, .04, x, y+h+.05, z+k*l*.3, .006, 'grey') for k in (-1, 0, 1)]; [(A.box(.09, .05, .12, x+s*w*.3, y+h+.03, z+hinge*(l/2+.03), .01, 'dark'), A.cyl(.02, .14, x+s*w*.3, y+h+.06, z+hinge*(l/2+.06), 'x', 9, .004, 'dark')) for s in (-1, 1)]
        for s in (-1, 1): [(A.cyl(.02, .09, x+s*(w/2+.055), y+h-.0, z+k*l*.28, 'y', 9, .004, 'dark'), A.beam((x+s*(w/2+.06), y+h+.055, z+k*l*.28), (x+s*(w/2-.06), y+h+.055, z+k*l*.28), .03, .02, 'dark')) for k in (-1, 1)]
        A.tube(bend([(x-.08, y+h+.05, z-hinge*l*.4), (x-.08, y+h+.12, z-hinge*l*.4), (x+.08, y+h+.12, z-hinge*l*.4), (x+.08, y+h+.05, z-hinge*l*.4)], .02, 2), .01, 6, 'dark')
    hatch(0, -5.85, .9, .95, .3, -1); hatch(.0, -10.05, .8, .8, .3, 1)
    for sg in (1, -1):
        x = sg*1.55; z = -6.7; A.box(1.15, .025, 1.7, x, y+.006, z, .02, 'grey'); [A.bolt(x+s*.53, y+.018, z-.78+.17*k, r=.014) for s in (-1, 1) for k in range(10)]; [A.bolt(x-.42+.17*k, y+.018, z+s*.8, r=.014) for s in (-1, 1) for k in range(6)]; [A.lathe([(.03, -.008), (.045, -.008), (.045, .008), (.03, .008), (.03, -.008)], x+s*.35, y+.05, z+e*.55, 'z', 12, 'dark') for s in (-1, 1) for e in (-1, 1)]
        bitts(A, sg*2.55, MD, -10.3, sg*.35); bitts(A, sg*2.72, MD, -7.9); z = -10.93; A.box(.4, .04, .12, sg*2.0, MD+.03, z+.06, .01, 'dark'); [A.tube(bend([(sg*2.0+s*.16, MD+.04, z+.06), (sg*2.0+s*.17, MD+.19, z+.06), (sg*2.0+s*.05, MD+.18, z+.06)], .05, 3), .025, 9, 'dark') for s in (-1, 1)]
        [A.lathe([(.055, 0), (.055, .02), (.035, .03), (0, .03)], sg*2.3, y, z, 'y', 12, 'brass') for z in (-8.7, -9.0)]
        # life rings in their racks, a raft's box, a fire station
        x = sg*(XP+.03); A.lathe([(.22, -.05), (.3, -.055), (.35, 0), (.3, .055), (.22, .05), (.19, 0), (.22, -.05)], sg*1.25, MD+.52, -4.72+.02, 'z', 26, 'white') if sg > 0 else A.box(.5, .4, .3, sg*1.25, MD+.24, -4.9, .02, 'red')
        [A.lathe([(.352, -.03), (.36, -.03), (.36, .03), (.352, .03)], 1.25, MD+.52, -4.70, 'z', 26, 'red', a0=k*pi/2+.5, a1=k*pi/2+.9) for k in range(4)] if sg > 0 else None
    # her ensign staff, her stern light, the anchor she hauls herself off the beach by
    A.tube([(0, MD, -10.8), (0, MD+1.7, -11.05)], .022, 9, 'wood'); A.lathe([(0, 0), (.035, .015), (.035, .04), (0, .055)], 0, MD+1.7, -11.05, 'y', 10, 'brass'); A.box(.1, .16, .1, 0, MD+.08, -10.81, .012, 'dark'); A.lathe([(.05, 0), (.055, .02), (.045, .03), (.045, .13), (.055, .14), (.02, .17), (0, .17)], .5, MD+.02, -10.7, 'y', 14, 'glass')
    A.push(T(1.0, MD+.12, -10.25) @ RY(.1)); A.tube([(0, 0, -.55), (0, 0, .5)], .035, 9, 'dark'); A.tube([(-.42, 0, .3), (.42, 0, .3)], .022, 8, 'dark'); [A.plate([(s*.05, .55), (s*.36, -.1), (s*.14, -.14), (s*.04, .3)][::s], .03, m=T(0, .0, .0), c=0, mat='dark') for s in (1, -1)]; A.lathe([(.05, -.014), (.072, -.014), (.072, .014), (.05, .014), (.05, -.014)], 0, 0, -.6, 'x', 14, 'dark'); [A.box(.3, .1, .09, 0, -.08, z, .012, 'wood') for z in (-.35, .3)]; A.pop()
    A.push(T(-1.15, MD, -10.2)); A.lathe([(.34, -.3), (.34, -.27), (.12, -.26), (.12, .26), (.34, .27), (.34, .3)], 0, .42, 0, 'x', 28, 'grey'); A.lathe([(.12, -.25), (.25, -.24), (.25, .24), (.12, .25)], 0, .42, 0, 'x', 26, 'dark'); [A.side([(-.24, 0), (.24, 0), (.06, .5), (-.06, .5)], .03, s*.35, mat='grey') for s in (-1, 1)]; A.cyl(.03, .84, 0, .42, 0, 'x', 12, .006, 'dark'); A.tube(bend([(.42, .42, 0), (.42, .2, 0), (.54, .2, 0)], .03, 2), .015, 7, 'dark'); A.pop()


def number(p, text, x, y, z, h=.15, w=.085, gap=.145):
    """Her number, a figure at a time out of seven strokes."""
    on = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgcde', '7': 'abc', '8': 'abcdefg', '9': 'abfgcd'}; t = .022
    for i, d in enumerate(text):
        c = x-((len(text)-1)/2-i)*gap; q = {'a': (0, h/2, w, t), 'g': (0, 0, w, t), 'd': (0, -h/2, w, t), 'b': (w/2, h/4, t, h/2+t), 'c': (w/2, -h/4, t, h/2+t), 'f': (-w/2, h/4, t, h/2+t), 'e': (-w/2, -h/4, t, h/2+t)}
        for k in on[d]: a, b, u, v = q[k]; p.add([(c+a-u/2, y+b-v/2, z), (c+a+u/2, y+b-v/2, z), (c+a+u/2, y+b+v/2, z), (c+a-u/2, y+b+v/2, z)], [(0, 1, 2, 3)], 'white')


# ---- her pilothouse ----------------------------------------------------------------------------------------------------------------------
def house(out):
    H = P('Pilothouse'); H.crease = 28; out.append(H); c = .12; w0 = 2.85; fz = lambda y: ZP1-max(0, y-w0)*.12                                     # her front leans aft over the sill of its windows
    ring = lambda y, o=0: [(XP+o, ZP0-o+c), (XP+o, fz(y)+o-c), (XP+o-c, fz(y)+o), (-XP-o+c, fz(y)+o), (-XP-o, fz(y)+o-c), (-XP-o, ZP0-o+c), (-XP-o+c, ZP0-o), (XP+o-c, ZP0-o)]
    def skin(y0, y1, o=0, mat='grey'): a, b = ring(y0, o), ring(y1, o); n = len(a); H.add([(x, y0, z) for x, z in a]+[(x, y1, z) for x, z in b], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], mat)
    skin(MD-.02, w0); skin(w0, YP); skin(MD, MD+.1, .035); skin(w0-.05, w0+.004, .025); a, b = ring(w0, .025), ring(w0, -.004); n_ = len(a); H.add([(x, w0+.004, z) for x, z in a]+[(x, w0+.022, z) for x, z in b], [(i, (i+1) % n_, n_+(i+1) % n_, n_+i) for i in range(n_)], 'grey')
    # her canopy, lipped all round, with its beads and the eyes it is lifted off by
    H.prism(fix(ring(YP, .13)), YP-.02, YP+.045, 'grey'); H.prism(fix(ring(YP, .06)), YP+.045, YP+.075, 'grey'); r = ring(YP, .13); [H.tube([(a[0], YP+.01, a[1]), (b[0], YP+.01, b[1])], .03, 8, 'grey') for a, b in zip(r, r[1:]+r[:1])]; [H.beam((x, YP+.085, ZP0+.05), (x, YP+.085, ZP1-.15), .05, .025, 'grey') for x in (-.45, .45)]; [H.lathe([(.035, -.01), (.05, -.01), (.05, .01), (.035, .01), (.035, -.01)], s*.8, YP+.12, z, 'x', 12, 'dark') for s in (-1, 1) for z in (ZP0+.15, ZP1-.25)]
    # her windows: two square ones before her helmsman with a wiper to each, one to slide in each side, two small ones aft
    n = Vector((0, .12, 1)).normalized(); v = Vector((0, 1, -.12)).normalized()
    for x in (-.44, .44): window(H, (x, 3.38, fz(3.38)+.004), (1, 0, 0), v, n, .66, .56, .09); p0 = Vector((x, 3.72, fz(3.72)+.05)); H.box(.09, .07, .06, x, 3.72, fz(3.72)+.03, .012, 'dark'); H.rod(tuple(p0), (x+.16, 3.27, fz(3.27)+.045), .008, 6, 'dark'); H.beam((x+.06, 3.23, fz(3.23)+.034), (x+.25, 3.36, fz(3.36)+.034), .014, .012, 'black')
    H.box(1.96, .035, .16, 0, 3.77, fz(3.77)+.08, .01, 'grey')                                                                                  # the visor over them
    for sg in (1, -1):
        window(H, (sg*(XP+.003), 3.38, -7.86), (0, 0, -sg), (0, 1, 0), (sg, 0, 0), .72, .54, .07); [H.beam((sg*(XP+.02), 3.38+e*.33, -8.26), (sg*(XP+.02), 3.38+e*.33, -7.46), .03, .03, 'grey') for e in (-1, 1)]; H.beam((sg*(XP+.022), 3.12, -7.86), (sg*(XP+.022), 3.64, -7.86), .02, .025, 'grey')
        window(H, (sg*.5, 3.42, ZP0-.003), (-1, 0, 0), (0, 1, 0), (0, 0, -1), .42, .36, .06)
        H.box(.05, .26, .36, sg*(XP+.03), 3.02, -8.72, .01, 'black'); H.lathe([(0, 0), (.055, 0), (.06, .02), (.06, .14), (.05, .16), (0, .17)], sg*(XP+.11), 2.95, -8.66, 'y', 14, 'red' if sg > 0 else 'glass')
        H.tube(bend([(sg*XP, 2.62, -7.55), (sg*(XP+.09), 2.62, -7.55), (sg*(XP+.09), 2.62, -8.3), (sg*XP, 2.62, -8.3)], .04, 3), .018, 8, 'grey'); H.box(.03, .3, .42, sg*(XP+.012), 2.12, -7.85, .015, 'grey'); [H.box(.04, .02, .38, sg*(XP+.03), 2.01+.055*k, -7.85, .004, 'dark') for k in range(5)]          # louvres
    x = XP; z = ZP0; H.box(.7, 1.72, .05, .0, MD+.97, z-.012, .05, 'grey'); H.box(.6, 1.62, .03, .0, MD+.97, z-.045, .06, 'grey'); [H.cyl(.022, .14, -.35, MD+h, z-.05, 'y', 9, .004, 'dark') for h in (.4, .97, 1.55)]; H.tube([(.24, MD+.95, z-.05), (.24, MD+.95, z-.1), (.12, MD+.95, z-.1)], .013, 7, 'dark'); [H.box(.09, .05, .04, s*.33, MD+h, z-.05, .008, 'dark') for s in (1,) for h in (.35, 1.6)]; window(H, (0, MD+1.45, z-.062), (-1, 0, 0), (0, 1, 0), (0, 0, -1), .3, .3, .14); H.box(.72, .07, .16, 0, MD+.05, z-.08, .012, 'grey')
    # on its front: her number's board, the horn, her engine controls' box; on its roof the searchlight, the compass, the aerials, her lights on a mast
    H.box(.74, .24, .02, 0, 2.55, ZP1+.012, .01, 'black'); number(H, '8547', 0, 2.55, ZP1+.024); H.box(.36, .3, .12, .55, 2.12, ZP1+.06, .015, 'grey'); [H.cyl(.02, .5, x, 1.9, ZP1+.05, 'y', 8, .003, 'grey') for x in (.42, .5, .6)]
    y = YP+.075; H.lathe([(.08, 0), (.08, .02), (.035, .035), (.035, .22), (.055, .23), (.055, .26), (0, .26)], .0, y, ZP1-.35, 'y', 14, 'dark'); [H.beam((s*.165, y+.25, ZP1-.35), (s*.165, y+.44, ZP1-.35), .04, .015, 'dark') for s in (-1, 1)]; H.beam((-.17, y+.26, ZP1-.35), (.17, y+.26, ZP1-.35), .04, .02, 'dark'); H.lathe([(0, -.17), (.08, -.16), (.13, -.1), (.145, .0), (.145, .13), (.155, .13), (.155, .15), (.135, .15)], 0, y+.42, ZP1-.35, 'z', 22, 'grey'); H.lathe([(0, .135), (.137, .135)][::-1], 0, y+.42, ZP1-.35, 'z', 20, 'glass'); H.lathe([(.06, -.012), (.075, -.012), (.075, .012), (.06, .012), (.06, -.012)], 0, y+.0, ZP1-.35, 'y', 12, 'dark')
    H.lathe([(.05, -.2), (.05, -.05), (.025, 0), (.03, .1), (.045, .2), (.09, .28), (.095, .28), (.03, .05), (0, .04)], -.62, y+.13, ZP1-.3, 'z', 16, 'brass'); H.box(.07, .12, .09, -.62, y+.05, ZP1-.36, .01, 'dark')
    H.lathe([(.09, 0), (.09, .03), (.06, .04), (.06, .14), (.09, .16), (.09, .2)], .6, y, ZP1-.45, 'y', 16, 'dark'); H.lathe([(.09, .2), (.085, .25), (.05, .29), (0, .3)], .6, y, ZP1-.45, 'y', 16, 'glass')
    for x, h in ((-.78, 3.2), (.78, 2.4)): H.lathe([(.07, 0), (.07, .03), (.04, .05), (.04, .22), (.02, .25)], x, y-.03, ZP0+.25, 'y', 12, 'dark'); H.tube([(x, y+.2, ZP0+.25), (x*1.02, y+h*.6, ZP0+.2), (x*1.05, y+h, ZP0+.08)], .009, 6, 'dark')
    H.tube([(0, y, ZP0+.3), (0, y+2.0, ZP0+.3)], .03, 10, 'grey'); H.lathe([(.09, 0), (.09, .02), (.04, .05)], 0, y, ZP0+.3, 'y', 14, 'grey'); [H.rod((0, y+1.35, ZP0+.3), (s*.6, y, ZP0+.75), .012, 7, 'grey') for s in (-1, 1)]; H.tube([(-.5, y+1.5, ZP0+.3), (.5, y+1.5, ZP0+.3)], .016, 8, 'grey')
    for x, h, m in ((0, 2.0, 'white'), (-.48, 1.52, 'red'), (.48, 1.52, 'glass')): H.lathe([(.05, 0), (.055, .02), (.045, .03), (.045, .13), (.055, .14), (.02, .17), (0, .17)], x, y+h, ZP0+.3, 'y', 14, m)
    [H.rod((s*.42, y+1.48, ZP0+.3), (s*.9, y+.02, ZP0+.02), .004, 4, 'canvas') for s in (-1, 1)]; H.box(.3, .34, .02, .62, 2.35, ZP0-.012, .02, 'grey'); H.lathe([(.05, 0), (.05, .4), (.03, .44), (0, .45)], -.72, MD+.1, ZP0-.08, 'y', 14, 'red')


# ---- under her -------------------------------------------------------------------------------------------------------------------------------------
def under(out):
    U = P('Under'); U.crease = 40; out.append(U)
    for sg in (1, -1):
        x = 1.2; a, b = Vector((sg*x, -1.02, -5.5)), Vector((sg*x, -1.06, -9.55)); u = (b-a).normalized(); U.tube([tuple(a), tuple(b)], .06, 14, 'bronze'); U.tube([tuple(a-u*.2), tuple(a+u*.7), tuple(a+u*.8)], .12, 16, 'hull')
        for z in (-9.0,):
            q = a+(b-a)*((z-a.z)/(b.z-a.z)); U.tube([tuple(q-u*.22), tuple(q-u*.17), tuple(q+u*.17), tuple(q+u*.22)], .11, 16, 'hull')
            for d in (-.42, .42): e = Vector((q.x+d, -.42, z+.05)); foil(U, q, e, .28, .05)
        r = lambda y, k: [(sg*x+w*k*.09, y, lerp(-10.1, -10.86, t)) for t, w in ((0, 0), (.08, .6), (.25, 1), (.6, .7), (1, .1))]+[(sg*x-w*k*.09, y, lerp(-10.1, -10.86, t)) for t, w in ((1, .1), (.6, .7), (.25, 1), (.08, .6))]; U.loft([r(-1.5, .8), r(-1.0, 1), r(-.42, 1), r(-.38, .8)], 'hull'); U.cyl(.045, .4, sg*x, -.3, -10.3, 'y', 12, .006, 'hull')
        U.loft([[(sg*(2.2-w), y, z), (sg*(2.2+w), y, z), (sg*(2.2+w), y+.16, z), (sg*(2.2-w), y+.16, z)] for z, y, w in ((-7.0, -1.2, .03), (-5.6, -1.34, .05), (2.2, -1.34, .05), (3.8, -1.2, .03))], 'hull')                                                                                   # the runners she takes the ground on
        [U.box(.18, .05, .3, sg*2.0, K(z)+.0, z, .01, 'dark') for z in (-6.6, -4.0)]
    U.loft([[(w, y0, z), (w*1.4, y1, z), (-w*1.4, y1, z), (-w, y0, z)] for z, y0, y1, w in ((-10.4, -1.35, -.5, .03), (-9.6, -1.58, -.7, .05), (-6, -1.6, -1.1, .06), (-3, -1.42, -1.26, .06), (0, -1.32, -1.27, .04))], 'hull')                                                                    # her skeg between them


# ---- her ramp ----------------------------------------------------------------------------------------------------------------------------------------
RL = 3.62


def ramp(out, posed):
    R = P('Ramp'); R.crease = 30; out.append(R)
    if posed: R.push(T(0, HY, ZH) @ RX(-LEAN))
    w0, w1 = 2.2, 2.44; wd = lambda z: lerp(w0, w1, min(1, z/2.2))                                                                                          # level, its lip ahead, the side they drive over uppermost
    o = [(wd(z), z) for z in (.06, 1.1, 2.2, RL-.3)]+[(w1-.25, RL)]; R.prism(fix(o+[(-x, z) for x, z in o[::-1]]), -.02, .02, 'grey'); R.prism(fix([(x-.06, z) for x, z in o]+[(-x+.06, z) for x, z in o[::-1]]), -.2, -.185, 'grey')
    for s in (1, -1):
        for a, b in zip(o, o[1:]): R.beam((s*(a[0]-.03), -.09, a[1]), (s*(b[0]-.03), -.09, b[1]), .06, .22, 'grey')
        [R.beam((s*x, -.21, .2), (s*x, -.21, RL-.12), .09, .06, 'grey') for x in (.45, 1.3)]; [R.beam((s*.38, .035, .25+.16*k), (s*(wd(.25+.16*k)-.12), .035, .25+.16*k), .045, .035, 'grey') for k in range(20)]
        # the pad its wire takes, the eye, the pawl it is locked by
        z = RL-.55; R.box(.2, .07, .3, s*(w1-.17), .05, z, .015, 'dark'); R.lathe([(.05, -.02), (.085, -.02), (.085, .02), (.05, .02), (.05, -.02)], s*(w1-.17), .13, z, 'x', 18, 'dark'); R.box(.1, .12, .16, s*(w1+.0), .0, 1.75, .015, 'dark'); R.lathe([(0, 0), (.04, 0), (.04, .1), (0, .11)], s*(w1+.03), .0, 1.75, 'x' if s > 0 else '-x', 12, 'grey')
        R.box(.34, .05, .1, s*1.6, -.2, RL-.15, .01, 'dark')
    for z in (.5, 1.25, 2.0, 2.75, RL-.14): R.beam((-wd(z)+.05, -.215, z), (wd(z)-.05, -.215, z), .08, .06, 'grey')
    R.beam((-w1+.28, -.09, RL-.03), (w1-.28, -.09, RL-.03), .06, .22, 'grey'); R.beam((-w0+.05, -.09, .1), (w0-.05, -.09, .1), .06, .22, 'grey')
    for i in range(12): x = -2.0+.3636*i; R.cyl(.07, .17, x, 0, 0, 'x', 14, .008, 'grey'); R.box(.17, .05, .16, x, -.03, .07, .006, 'grey')
    R.cyl(.03, 4.36, 0, 0, 0, 'x', 12, .004, 'dark')
    if posed: R.pop()
    S = P('Sill'); S.crease = 30; out.append(S); S.beam((-XW, HY-.09, ZH-.05), (XW, HY-.09, ZH-.05), .18, .2, 'grey'); [S.box(.15, .12, .12, -1.82+.3636*i, HY-.02, ZH-.05, .012, 'grey') for i in range(11)]
