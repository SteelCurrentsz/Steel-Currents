"""Steel Currents: Naval Battles. S-100, the Schnellboot, as the boats of her type were from the
winter of 1943-44: the armoured Kalotte over her bridge, a 3.7 cm Flak M42 aft, a 2 cm twin amidships,
a 2 cm single in the well of her forecastle, two 53.3 cm tubes built into it and a spare torpedo
lying on its cradles either side.

*Measured* off a side view and a deck plan of the S-100 type (warhistory.org, an artist's scaled
plates), set to her builders' figures: 34.94 m over all, 5.38 m across, 1.67 m to her screws. *Off
photographs*: the flare of her bow and the scoop her torpedoes leave through, her three screws and
three rudders, the Kalotte's plates and slits. *Worked out*: her sections (116 cubic metres at her
waterline, her weight), what stands inside her bridge, the fittings of her engine casings. Metres:
z from her middle, y from her waterline. The big binocular lamp on her bridge is the game's own."""
from common import *
from kriegsmarine import *
import kriegsmarine as km

# ---- her lines --------------------------------------------------------------------------------------------
W = table([(-17.05, 1.5), (-14.5, 1.84), (-10.7, 2.12), (-5.6, 2.42), (0, 2.62), (4, 2.69), (8, 2.62), (11, 2.36), (13, 1.93), (15, 1.2), (16.3, .58), (17.0, .22), (17.3, .09)])       # her half-breadth at the rail
R = table([(-17.47, .84), (-8, .86), (0, .89), (4, .96), (8, 1.1), (12, 1.3), (15, 1.45), (17.3, 1.58)])                                                                          # how high the rail runs
K = table([(-17.47, -.4), (-15.5, -.52), (-13.5, -.66), (-10, -.94), (-6, -1.18), (-2, -1.33), (3, -1.38), (8.4, -1.31), (12.3, -1.13), (14.9, -.88), (15.6, -.76)])            # her bottom on her centreline
N_ = table([(-17.47, 6.0), (-12, 4.2), (-6, 3.0), (0, 2.55), (5, 2.2), (9, 1.8), (12, 1.45), (15, 1.15), (17.47, 1.05)]); M_ = table([(-17.47, 2.6), (-6, 2.2), (4, 1.9), (9, 1.6), (13, 1.22), (17.47, 1.0)])
STEM = table([(-.8, 15.5), (-.68, 15.95), (-.45, 16.4), (0, 16.76), (.9, 17.0), (1.6, 17.19), (2.84, 17.47)])
DK = table([(-17.47, 1.58), (-8, 1.6), (3, 1.66), (17.47, 1.9)])                                                                                                                  # her after deck at its edge
EDGE = table([(3, 2.68), (6, 2.68), (9, 2.58), (11.75, 2.38), (13, 2.13), (14, 1.92), (15.2, 1.6), (16.3, .97), (17.0, .43), (17.4, .1)])                                                  # the forecastle's edge as it runs
TOP = table([(6.9, 2.62), (12, 2.68), (17.47, 2.82)])
Z0 = 15.4                                                                                                                                                                       # abaft this her columns stand upright


def below(z, u):
    """A point of her from keel (u 0) to rail (u 1)."""
    return .06+(W(z)-.06)*(1-(1-u)**N_(z))**(1/M_(z)), K(min(z, 15.6))+(R(z)-K(min(z, 15.6)))*u


def half(z, y):
    if y > R(z): e = (EDGE(z) if z > 4 else W(z)+.03); t = (TOP(z) if z > ZB else 2.95 if z > 4 else DK(z)); return lerp(W(z), e, min(1, (y-R(z))/(t-R(z))))
    u = max(0, (y-K(min(z, 15.6)))/(R(z)-K(min(z, 15.6)))); return below(z, u)[0]


SMOOTH = lambda t: (lambda t: t*t*(3-2*t))(max(0, min(1, t)))
def rise(z): return lerp(DK(z), 2.95, SMOOTH((z-2.75)/1.35)**.8)                       # the sweep up from her after deck to her bridge's side
D1, D2, PIT = 1.72, 2.95, 2.28                                                      # her after deck on her centreline, the top round her bridge, the bridge's floor
KC = 5.0; ZB = 7.25


def dk(x, z): e = W(z)+.03; return DK(z)+.09*(1-min(1, (x/e))**2)*SMOOTH((z+17.05)/2)
def fd(x, z):
    """Her forecastle deck: flat along the middle, falling to the edge outside its two seams."""
    e = max(.02, EDGE(z)); s = min(1.56, e*.985); t = TOP(z); a = abs(x)
    return t+.2-.03*(a/s)**2 if a <= s else lerp(t+.17, t, (a-s)/max(1e-3, e-s))


# ---- her mountings ----------------------------------------------------------------------------------------------
KINDS = km.KINDS
SEATS = [('m37s', 'Gun_1', 0, D1+.0, -10.0, pi), ('aa20', 'Bow', 0, 1.72, 12.94, 0), ('aa20z', 'Twin', 0, D1+.06, -2.4, pi)]
SHEET = {'main': ['m37s'], 'names': ['Aft gun'], 'aa': [('aa20', '2 cm C/38', 20, .26, 2200, 'aa1', None, ['The 2 cm in the well of her forecastle.']), ('aa20z', '2 cm C/38 Zwilling', 20, .26, 2200, 'aa2', None, ['The twin 2 cm on its round of grating between her two engine casings.'])]}
VIEWS = {'bow': ((13, 7, 30), (0, 1, 4), 40), 'quarter': ((-14, 7, -30), (0, 1, -4), 40), 'port': ((50, 3, 0), (0, 1, 0), 42), 'top': ((0, 52, 0), (0, 0, .01), 41), 'bridge': ((7.5, 6.4, 13), (0, 2.8, 5), 40), 'bridge2': ((-6.5, 6.6, -2.5), (0, 2.8, 4.6), 42),
         'tube': ((7.5, 4.2, 17.6), (1.6, 2.0, 12.6), 34), 'mid': ((8, 6.5, -1), (0, 2, -3), 52), 'aft': ((-7, 6, -19), (0, 1.8, -11), 46), 'under': ((8, -4, -24), (0, -.7, -14.6), 34), 'plan': ((-250, 2, 0), (0, 1.5, 0), 8.2)}
LAMPS = [(0, 3.35, 3.62, 0)]


def build():
    out = []; hull(out); underwater(out); sides(out); tubes(out); forecastle(out); bridge(out); casings(out); torpedoes(out); afterdeck(out); rails_(out)
    return out, stand(out, SEATS, KINDS, crease_by={'m37s': 30, 'aa20z': 30})


# ---- hull -----------------------------------------------------------------------------------------------------------
def hull(out):
    H = P('Hull'); H.crease = 38; out.append(H); n = 26; U = [1-(1-i/n)**1.0 for i in range(n+1)]; U = [u**1.25 for u in U]
    zs = [-17.05]+[lerp(-16.6, 11.5, i/60) for i in range(61)]+[11.8, 12.2, 12.6, 13.0, 13.4, 13.8, 14.2, 14.6, 15.0, Z0]; fwd = [.06, .13, .21, .3, .4, .5, .6, .7, .79, .87, .94, 1.0]
    def col(q):
        """One upright column of her side, from keel to rail."""
        r = []
        for u in U:
            if q[0] == 'z': x, y = below(q[1], u); z = q[1]-(.42*(1-min(1, x/1.5)) if q[1] < -17 else 0); r.append((x, y, z)); continue
            y = lerp(K(Z0), R(17.2), 0); y = lerp(lerp(K(Z0), -.79, q[1]), lerp(R(Z0), 1.57, q[1]), u); e = STEM(y); z = lerp(Z0, e, q[1]); s = (e-z)/(e-Z0); w = below(Z0, u)[0]; r.append((.035+(w-.035)*(1-(1-s)**1.25), y, z))
        return r
    C = [col(('z', z)) for z in zs]+[col(('s', s)) for s in fwd]; m = n+1; paint = 'hull'
    for sg in (1, -1): V = [(sg*x, y, z) for c in C for x, y, z in c]; F = [(i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1) for i in range(len(C)-1) for j in range(n)]; H.add(V, F if sg > 0 else [f[::-1] for f in F], paint)
    a = [c[0] for c in C]; k = len(a); H.add([(x, y, z) for x, y, z in a]+[(-x, y, z) for x, y, z in a], [(i, k+i, k+i+1, i+1) for i in range(k-1)], paint)                                               # her keel
    c = C[-1]; H.add([(x, y, z) for x, y, z in c]+[(-x, y, z) for x, y, z in c], [(j, j+1, m+j+1, m+j)[::-1] for j in range(n)], paint)                                                     # the bar of her stem
    # above the rail: her after body to the deck's edge, the sweep, the forecastle with the scoops cut in it
    Z = [-17.05]+[lerp(-16.6, 2.7, i/42) for i in range(43)]+[2.9, 3.05, 3.2, 3.35, 3.5, 3.65, 3.8, 3.95, 4.1]; T = []
    for z in Z: h = rise(z) if z > 2.72 else DK(z); T.append([(lerp(W(z), W(z)+.03 if z < 2.8 else lerp(W(z)+.03, EDGE(z), SMOOTH((z-2.8)/1.3)), t), lerp(R(z), h, t), z) for t in (0, .34, .67, 1)])
    def strip(T, inner=False):
        m = len(T[0])
        for sg in (1, -1): F = [(i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1) for i in range(len(T)-1) for j in range(m-1)]; H.add([(sg*x, y, z) for c in T for x, y, z in c], F if sg > 0 else [f[::-1] for f in F], 'grey')
    strip(T)
    # the bulwark's inner face where it sweeps up, and its rounded head
    I = [[(c[3][0]-.05, c[3][1], c[3][2]), (c[3][0]-.05, dk(c[3][0]-.05, c[3][2])-.02, c[3][2])] for c in T if c[0][2] > 2.7]; strip(I); [H.tube([(sg*(c[3][0]-.025), c[3][1], c[3][2]) for c in T if c[0][2] > 2.7], .035, 6, 'grey') for sg in (1, -1)]
    # her transom
    t = C[0]+[(x, y, -17.05-.42*(1-min(1, x/1.5))) for x, y, z in T[0][1:]]; q = len(t); H.add([(x, y, z) for x, y, z in t]+[(0, y, -17.47) for x, y, z in t]+[(-x, y, z) for x, y, z in t], [(j, j+1, q+j+1, q+j) for j in range(q-1)]+[(q+j, q+j+1, 2*q+j+1, 2*q+j) for j in range(q-1)], 'grey')
    # her after deck
    g = [-17.05]+Z[1:]; ac = 10; V = []; e = lambda z: (W(z)+.03 if z < 2.75 else T[Z.index(z)][3][0]-.05)
    for z in g: V += [(lerp(-1, 1, i/ac)*e(z), dk(lerp(-1, 1, i/ac)*e(z), z), z-(.42*(1-min(1, abs(lerp(-1, 1, i/ac)*e(z))/1.5)) if z < -17 else 0)) for i in range(ac+1)]
    H.add(V, [(i*(ac+1)+j, (i+1)*(ac+1)+j, (i+1)*(ac+1)+j+1, i*(ac+1)+j+1) for i in range(len(g)-1) for j in range(ac)], 'deck')
    # the step of her bridge deck, closed by a bulkhead; the deck round her bridge's well
    B = [4.1, 4.5, 4.9, 5.3, 5.7, 6.1, 6.5, 6.9, ZB]; T = [[(lerp(W(z), EDGE(z), t), lerp(R(z), D2 if z < 6.6 else lerp(D2, D2, 0), t), z) for t in (0, .34, .67, 1)] for z in B]; strip(T); x = EDGE(4.1); H.add([(-x, 1.6, 4.1), (x, 1.6, 4.1), (x, D2, 4.1), (-x, D2, 4.1)], [(0, 1, 2, 3)[::-1]], 'grey')
    for z0, z1 in zip(B, B[1:]):
        e0, e1 = EDGE(z0), EDGE(z1); w = 1.22 if z1 < 6.2 else 0
        for sg in (1, -1): Q = [(sg*w, D2, z0), (sg*e0, D2, z0), (sg*e1, D2, z1), (sg*w, D2, z1)]; H.add(Q, [(0, 1, 2, 3)[::-1] if sg > 0 else (0, 1, 2, 3)], 'deck')
    # the break down to her forecastle deck
    z = ZB; xs = [-1, -.8, -.6, -.3, 0, .3, .6, .8, 1]; e = EDGE(z); H.add([(q*e, D2, z) for q in xs]+[(q*e, fd(q*e, z), z) for q in xs], [(i, i+1, len(xs)+i+1, len(xs)+i)[::-1] for i in range(len(xs)-1)], 'grey')
    # her forecastle: side, shoulder and deck; between the tubes' caps and the bow her side is scooped away over a ledge
    ZF = [lerp(ZB, 11.75, i/14) for i in range(15)]; F1 = []
    for z in ZF: F1.append([(lerp(W(z), EDGE(z), t), lerp(R(z), TOP(z), t), z) for t in (0, .25, .5, .75, 1)])
    strip(F1); ledge = table([(11.75, 1.72), (12.3, 1.56), (13.0, 1.49), (13.7, 1.52), (14.3, 1.7), (14.9, 2.08), (15.35, 2.56), (15.5, TOP(15.5))]); XR = lambda z: lerp(min(1.5, EDGE(z)-.03), EDGE(z), max(0, min(1, (z-15.2)/.3))); ZS = [11.75, 11.95, 12.2, 12.5, 12.8, 13.1, 13.4, 13.7, 14.0, 14.3, 14.55, 14.8, 15.0, 15.2, 15.35, 15.5]; F2 = []
    for z in ZS: y = ledge(z); o = lerp(W(z), EDGE(z), (y-R(z))/(TOP(z)-R(z))); xr = XR(z); t = TOP(z); d = t-y; k = max(0, o-xr); F2.append([(W(z), R(z), z), (lerp(W(z), o, .5), lerp(R(z), y, .5), z), (o, y, z), (xr+k*.55, y+min(.1, d*.12), z), (xr+k*.16, y+min(.34, d*.34), z), (xr+k*.02, y+min(.62, d*.62), z), (xr, t+(.17 if z < 15.2 else .17*(15.5-z)/.3), z)])
    strip(F2)
    for sg in (1, -1):                                                                              # the face the tube comes out of
        z = 11.75; p = [(W(z), R(z)), (EDGE(z), TOP(z)), (1.56, TOP(z)+.17), (1.5, TOP(z)+.17)]+[(a, b) for a, b, _ in F2[0][::-1][1:5]]+[(F2[0][2][0], F2[0][2][1])]; o = F2[0][2]; p = [(o[0], o[1]), (EDGE(z), TOP(z)), (1.56, TOP(z)+.17)]+[(a, b) for a, b, _ in F2[0][::-1][:4]]; Q = [(sg*a, b, z) for a, b in p]; H.add(Q, [tuple(range(len(Q))) if sg > 0 else tuple(range(len(Q)))[::-1]], 'grey'); H.tube([(sg*a, b, zz+.0) for a, b, zz in [r[2] for r in F2]], .03, 6, 'grey')
    # the bow forward of them, raked with her stem
    fw = [0]+fwd; S = []; y0 = lambda t: lerp(R(15.5), TOP(15.5), t)
    for s in fw:
        r = []
        for t in (0, .25, .5, .75, 1): yb = lerp(lerp(R(15.5), 1.57, s), lerp(TOP(15.5), 2.82, s), t); e = STEM(yb); z = lerp(15.5, e, s); q = 1-s; w = lerp(W(15.5), EDGE(15.5), t); r.append((.035+(w-.035)*(1-(1-q)**1.2), yb, z))
        S.append(r)
    strip(S); c = S[-1]; H.add([(x, y, z) for x, y, z in c]+[(-x, y, z) for x, y, z in c], [(j, j+1, 5+j+1, 5+j)[::-1] for j in range(4)], 'grey')
    hull.bow = [c[-1] for c in C if c[-1][2] > 15.41]
    # her forecastle deck
    V = []; xs = [-1, -.93, -.8, 0, .8, .93, 1]; Zd = ZF+ZS[1:]
    def row(z): e = EDGE(z) if z <= 11.75 else XR(z); s = min(1.56, EDGE(z)*.985); X = [-e, -lerp(s, e, .5), -s, 0, s, lerp(s, e, .5), e] if e > s+.01 else [-e, -e*.98, -e*.95, 0, e*.95, e*.98, e]; return [(x, fd(x, z) if z <= 11.75 else TOP(z)+.2-lerp(.2, .03, max(0, min(1, (15.5-z)/.3)))*(x/e)**2, z) for x in ([q*e for q in (-1, -.85, -.5, 0, .5, .85, 1)] if z > 14.9 else X)]
    rows = [row(z) for z in Zd]; L_ = rows[-1]
    for i, r in enumerate(S[1:]): x, y, z = r[-1]; f = .2*(1-fw[i+1])**.7; rows.append([(q*x, y+f*(1-q*q), z) for q in (-1, -.85, -.5, 0, .5, .85, 1)])
    for i, r in enumerate(rows[len(ZF)-1:len(Zd)]): pass
    H.add([v for r in rows for v in r], [(i*7+j, (i+1)*7+j, (i+1)*7+j+1, i*7+j+1) for i in range(len(rows)-1) for j in range(6)], 'deck')
    hull.edge = [r[-1] for r in rows]


# ---- under water -----------------------------------------------------------------------------------------------------
def underwater(out):
    U = P('Keel'); U.crease = 40; out.append(U)
    # the deadwood under her after body
    R_ = []; bot = table([(-13.62, -.98), (-13.3, -1.1), (-12.27, -1.38), (-2, -1.42), (3, -1.4)])
    for i in range(24): z = lerp(-13.62, 2.0, i/23); t = min(1, (z+13.62)/1.6)*.085+.02; b, h = bot(z), K(z)+.06; R_.append([(t, b, z), (t*1.4, h, z), (-t*1.4, h, z), (-t, b, z)])
    U.loft(R_, 'hull')
    def shaft(x, y0, z0, y1, z1, strut):
        A, B = Vector((x, y0, z0)), Vector((x, y1, z1)); u = (B-A).normalized(); U.tube([A, B], .05, 12, 'hull'); U.tube([A-u*.3, A+u*.1, A+u*.75, A+u*.9], .1, 14, 'hull'); c = A+(B-A)*strut; U.tube([c-u*.22, c+u*.22], .095, 14, 'hull')
        for a in ((-.42, .42) if x else (0,)): e = Vector((x+a*(1.0 if a*x > 0 else .9), 0, c.z+.05)); e.y = K(c.z)+.14 if abs(e.x) < 1.0 else K(c.z)+.2; foil(U, c, e, .2, .035)
    shaft(0, -.86, -12.6, -1.0, -15.52, .96)
    for sg in (1, -1): shaft(sg*1.28, -.7, -11.8, -.98, -16.28, .955)
    # her three rudders, their stocks and heads
    def rud(x, top, bot_, z0, z1, th):
        r = lambda y, k: [(x+w*k*th, y, lerp(z1, z0, t)) for t, w in ((0, 0), (.06, .55), (.25, 1), (.55, .75), (1, .08))]+[(x-w*k*th, y, lerp(z1, z0, t)) for t, w in ((1, .08), (.55, .75), (.25, 1), (.06, .55))]; U.loft([r(bot_, .6), r(bot_+.05, 1), r(top, 1)], 'hull'); U.lathe([(.05, -.02), (.05, .3)], x, top, lerp(z1, z0, .3), 'y', 12, 'hull')
    rud(0, -.47, -1.66, -17.42, -16.62, .055); [rud(sg*1.28, half_y(1.28, -17.0)-.05, -1.12, -17.3, -16.78, .035) for sg in (1, -1)]
    [U.lathe([(.1, 0), (.1, .03), (0, .04)], sg*x, half_y(sg*x, z), z, '-y', 12, 'hull') for sg in (1, -1) for x, z in ((.9, -6.4), (.9, 2.6))]


def half_y(x, z): return next((y for y in [K(z)+.02*i for i in range(200)] if half(z, y) >= abs(x)), 0)


# ---- along her side --------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); F.crease = 40; out.append(F); zz = [-17.05]+[lerp(-16.6, 15.4, i/70) for i in range(71)]
    for sg in (1, -1):
        q = [(sg*(W(z)+.02), R(z), z) for z in zz]+[(sg*(x+.02), y, z) for x, y, z in hull.bow]; F.tube(q, 1, mat='grey', sq=(.09, .11))                                                              # her heavy rail, stern to stem
        q = [(sg*(lerp(W(z), W(z)+.03 if z < 3 else EDGE(z), (DK(z)-R(z))/((DK(z) if z < 3 else 2.95 if z < ZB else TOP(z))-R(z)))+.012), DK(z)-.02, z) for z in zz if z < 8.6]; F.tube(q, 1, mat='grey', sq=(.05, .07))     # the lighter one at her after deck's edge, run on past her bridge
        F.tube([(sg*(EDGE(z)+.012), D2-.03, z) for z in [lerp(4.1, ZB-.04, i/8) for i in range(9)]], 1, mat='grey', sq=(.045, .05)); F.tube([(sg*(EDGE(z)+.01), TOP(z), z) for z in [lerp(ZB+.03, 11.72, i/12) for i in range(13)]], .025, 6, 'grey')
        for z, y, r in ((-4.2, .38, .05), (-2.55, .3, .07), (-8.9, .3, .05)): x = half(z, y); F.lathe([(r, -.03), (r, .02), (r*.7, .025), (r*.7, -.02), (0, -.02)], sg*x, y, z, 'x' if sg > 0 else '-x', 14, 'dark')
        for z in (-6.7, 1.9): F.tube([(sg*(W(z)+.05), R(z)+.05, z), (sg*(W(z)+.05), DK(z)-.03, z)], .022, 6, 'grey')
        for z in [lerp(-15.8, 10.8, i/19) for i in range(20)]: x = W(z)+.066; F.lathe([(.022, 0), (.018, .012), (0, .014)], sg*x, R(z), z, 'x' if sg > 0 else '-x', 6, 'grey')
        # her side lamp in its box where the bridge deck ends
        x = EDGE(6.85); F.box(.22, .24, .62, sg*(x-.02), 2.78, 6.85, .02, 'grey'); F.box(.1, .16, .34, sg*(x+.1), 2.8, 6.88, .02, 'dark'); F.lathe([(.055, -.08), (.055, .08), (0, .09)], sg*(x+.11), 2.8, 6.98, 'z', 10, 'glass')
        # the exhausts of her wing engines at her waterline
        for z in (-6.1, -1.9): y = .34; x = half(z, y); F.box(.05, .16, .34, sg*(x+.005), y, z, .015, 'dark'); F.box(.07, .04, .42, sg*(x+.03), y+.12, z, .012, 'grey')
    F.tube([(0, y, STEM(y)+.012) for y in [lerp(-.5, 2.8, i/16) for i in range(17)]], .045, 8, 'grey')
    # on her transom: the ladder, two mooring rings, the smoke canister's bracket, a towing eye
    for q in (-1, 1): F.tube([(q*.95, 1.5, -17.24), (q*.95, 1.4, -17.36), (q*.95, .9, -17.36), (q*.95, .8, -17.24)], .02, 6, 'rail'); F.lathe([(.09, 0), (.09, .02), (.05, .03), (0, .03)], q*.5, 1.15, -17.33, '-z', 14, 'grey')
    F.beam((-1.45, .84, -17.09), (0, .84, -17.5), .09, .11, 'grey'); F.beam((1.45, .84, -17.09), (0, .84, -17.5), .09, .11, 'grey')


# ---- the two tubes in her forecastle --------------------------------------------------------------------------------------------------
TX, TY = 2.02, 2.12
def tubes(out):
    A = P('Torpedo_Tubes'); A.crease = 32; out.append(A)
    for sg in (1, -1):
        x = sg*TX
        A.lathe([(.3, 11.5), (.36, 11.5), (.36, 11.8), (.42, 11.82), (.42, 11.98), (.36, 12.0), (.36, 12.04), (.3, 12.04), (.3, 11.5)], x, TY, 0, 'z', 40, 'grey'); A.bolts(18, .39, 0, 0, 0, r=.012) if False else [A.lathe([(.016, 0), (.013, .012), (0, .014)], x+.39*math.cos(t), TY+.39*math.sin(t), 11.98, 'z', 6, 'grey') for t in [2*pi*i/18 for i in range(18)]]
        # the domed cap, shut, swung on an arm from a post at the deck's edge
        A.lathe([(.4, 12.04), (.41, 12.08), (.4, 12.12), (.34, 12.2), (.22, 12.27), (.1, 12.3), (0, 12.305)], x, TY, 0, 'z', 40, 'grey'); px, pz = sg*(TX-.5), 12.13
        A.lathe([(.075, 1.98), (.075, 2.74), (.11, 2.76), (.11, 2.86), (.06, 2.9), (0, 2.91)], px, 0, pz, 'y', 18, 'grey')
        for v in (2.26, 1.98): A.tube([(px, v, pz), (px+sg*.16, v, pz+.14), (x-sg*.1, v, 12.33), (x+sg*.16, v, 12.28)], .034, 8, 'grey')
        A.box(.34, .4, .05, x+sg*.0, TY, 12.3, .015, 'grey'); A.tube([(px, 2.8, pz), (px-sg*.05, 2.84, pz-.5), (px-sg*.1, 2.84, pz-.95)], .02, 6, 'dark'); A.handwheel(.13, px-sg*.1, 2.98, pz-1.0, ax='y', mat='dark', knob=False); A.rod((px-sg*.1, 2.78, pz-1.0), (px-sg*.1, 2.98, pz-1.0), .02, 7, 'dark')
        # the swelling of the tube along her side abaft its mouth
        S = []
        for i in range(12): t = i/11; z = lerp(8.9, 11.86, t); r = .2+.15*SMOOTH(t*1.6); S.append([(x+sg*(r+.05)*math.sin(a), TY+r*math.cos(a), z) for a in [pi*k/12 for k in range(13)]])
        A.loft(S if sg > 0 else [s[::-1] for s in S], 'grey', closed=False) if False else A.add([v for s in S for v in s], [((i*13+j, i*13+j+1, (i+1)*13+j+1, (i+1)*13+j) if sg > 0 else (i*13+j, (i+1)*13+j, (i+1)*13+j+1, i*13+j+1)) for i in range(11) for j in range(12)], 'grey')
        for z in (12.75,): A.box(.03, .3, .1, sg*1.52, 2.3, z, .012, 'grey')


# ---- her forecastle ----------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); F.crease = 34; out.append(F); on = lambda x, z: fd(x, z) if z <= 11.75 else TOP(z)+.2-.03*(x/1.5)**2
    # the gun's well: a sunk tub with a rolled coaming, ready lockers round its wall
    z = 12.94; t = on(0, z); F.lathe([(.66, t-.04), (.66, 1.7), (0, 1.7)], 0, 0, z, 'y', 44, 'grey'); F.lathe([(1.06, t-.05), (1.06, t+.05), (1.0, t+.12), (.72, t+.12), (.66, t+.06), (.66, t-.05)], 0, 0, z, 'y', 48, 'grey'); F.lathe([(.655, t-.02), (.2, t-.02)], 0, 0, z, 'y', 44, 'black') if False else None
    F.tube([(1.02*math.sin(a), t+.2, z+1.02*math.cos(a)) for a in [2*pi*i/44 for i in range(44)]], .022, 6, 'rail', closed=True); [F.rod((1.02*math.sin(a), t+.08, z+1.02*math.cos(a)), (1.02*math.sin(a), t+.2, z+1.02*math.cos(a)), .014, 5, 'rail') for a in [2*pi*(i+.5)/12 for i in range(12)]]
    for a in (.9, 1.5, 2.1, 4.2, 4.8, 5.4): F.push(T(.86*math.sin(a), t+.12, z+.86*math.cos(a)) @ RY(a)); F.box(.24, .1, .22, 0, .045, 0, .02, 'dark'); F.beam((-.1, .1, 0), (.1, .1, 0), .03, .012, 'grey'); F.pop()
    for a in [2*pi*(i+.5)/24 for i in range(24)]: F.lathe([(.014, 0), (.011, .01), (0, .012)], 1.035*math.sin(a), t+.07, z+1.035*math.cos(a), 'y', 6, 'grey')
    # the low dome over her crew's hatch, its bands and clamps
    z = 10.94; t = on(0, z); F.lathe([(.88, -.04), (.88, .06), (.82, .11), (.6, .17), (.3, .21), (0, .22)], 0, t, z, 'y', 48, 'grey'); F.tube([(.885*math.sin(a), t+.03, z+.885*math.cos(a)) for a in [2*pi*i/40 for i in range(40)]], .022, 6, 'grey', closed=True); F.lathe([(.07, .2), (.07, .42), (.09, .44), (.09, .5), (0, .52)], 0, t, z, 'y', 16, 'grey')
    for a in [pi/6+i*pi/3 for i in range(6)]: F.push(T(.88*math.sin(a), t, z+.88*math.cos(a)) @ RY(a)); F.box(.12, .12, .1, 0, .06, 0, .02, 'grey'); F.rod((-.05, .1, .05), (.05, .1, .05), .02, 6, 'dark'); F.pop()
    F.tube([(-.8, t+.13, z), (-.4, t+.24, z), (0, t+.26, z), (.4, t+.24, z), (.8, t+.13, z)], .014, 5, 'dark'); F.tube([(0, t+.13, z-.8), (0, t+.24, z-.4), (0, t+.26, z)], .014, 5, 'dark')
    # a skylight and its grating; the anchor stowed flat on its chocks, its cable to the pipe
    t = on(0, 9.4); F.box(.84, .22, .88, 0, t+.09, 9.42, .04, 'grey'); [F.box(.34, .03, .7, q*.2, t+.21, 9.42, .012, 'grey') for q in (-1, 1)]; [F.lathe([(.09, 0), (.09, .02), (.06, .03), (0, .03)], q*.2, t+.225, 9.42+e, 'y', 14, 'glass') for q in (-1, 1) for e in (-.18, .18)]; duckboard(F, 0, on(0, 8.8), 8.76, .55, .4)
    t = on(0, 8.0)+.09; F.beam((0, t, 7.45), (0, t, 8.55), .07, .07, 'dark'); F.tube([(-.42, t+.02, 7.78), (-.34, t, 7.55), (-.16, t, 7.42), (0, t, 7.38), (.16, t, 7.42), (.34, t, 7.55), (.42, t+.02, 7.78)], .045, 8, 'dark'); [F.push(T(q*.42, t+.02, 7.76) @ RY(q*-.3)) or F.plate([(-.09, -.12), (.09, -.12), (.0, .16)], .03, m=RX(-pi/2), c=0, mat='dark') or F.pop() for q in ()]; F.beam((-.34, t+.03, 8.45), (.34, t+.03, 8.45), .045, .045, 'dark'); [F.box(.12, .1, .12, 0, t-.05, e, .02, 'wood') for e in (7.6, 8.35)]; F.cable([(0, on(0, 8.6)+.05, 8.58+.0*i) if i == 0 else (.12*math.sin(i*.8), on(0, 8.6)+.04, 8.58+.07*i) for i in range(3)], .02) if False else None
    for sg in (1, -1):
        bitt_(F, sg*1.07, on(1.07, 8.2), 8.2, 0); bitt_(F, sg*.62, on(.62, 15.3), 15.15, sg*.5)
        # the jackstay along the seam of her deck, a boathook and a sounding pole lashed to it
        q = [(sg*1.5, on(1.5, z)+.12, z) for z in [lerp(7.45, 11.6, i/8) for i in range(9)]]+[(sg*min(1.38, EDGE(z)-.2), on(1.3, z)+.12, z) for z in [lerp(12.4, 14.9, i/4) for i in range(5)]]; F.tube(q, .012, 5, 'rail'); [F.rod((a, on(abs(a), c)-.02 if c <= 15 else b-.14, c), (a, b, c), .014, 5, 'rail') for a, b, c in q]
        z0, z1 = 9.7, 14.3; F.tube([(sg*1.3, on(1.3, z)+.07, z) for z in (z0, 11.4, 12.8, z1)], .026, 8, 'wood'); [F.box(.12, .07, .08, sg*1.3, on(1.3, z)+.03, z, .015, 'grey') for z in (z0+.3, 11.7, z1-.4)]; F.tube([(sg*1.3, on(1.3, z1)+.07, z1), (sg*1.3, on(1.3, z1)+.07, z1+.16), (sg*1.23, on(1.3, z1)+.07, z1+.2), (sg*1.2, on(1.3, z1)+.07, z1+.12)], .016, 6, 'dark')
        cleat_(F, sg*(EDGE(9)-.2), on(EDGE(9)-.2, 9.0), 9.0); mushroom(F, sg*.95, on(.95, 9.2), 9.7, .13, .34); fairlead_(F, sg*.42, on(.42, 16.2), 16.35, sg*.55); F.lathe([(.12, 0), (.12, .03), (.09, .05), (0, .05)], sg*.5, on(.5, 14.4), 14.45, 'y', 16, 'grey')
    # stem head: the fairlead, a short staff
    t = 2.86; F.box(.2, .1, .4, 0, t+.02, 17.05, .03, 'grey'); F.lathe([(.07, -.1), (.07, .1), (.045, .1), (.045, -.1), (.07, -.1)], 0, t+.14, 17.12, 'z', 14, 'grey'); F.tube([(0, t, 16.6), (0, t+1.15, 16.52)], .018, 7, 'grey'); F.lathe([(.03, 0), (.03, .03), (0, .05)], 0, t+1.15, 16.52, 'y', 8, 'grey')
    F.box(.3, .24, .44, 0, on(0, 14.7)+.1, 14.85, .03, 'grey'); F.lathe([(.12, 0), (.12, .14), (.09, .17), (0, .17)], 0, on(0, 14.7)+.22, 14.85, 'y', 16, 'dark')


def bitt_(F, x, y, z, a):
    with F.at(T(x, y, z) @ RY(a)):
        F.box(.2, .05, .52, 0, .02, 0, .015, 'grey')
        for e in (-.15, .15): F.lathe([(.055, .03), (.05, .22), (.07, .24), (.07, .27), (0, .28)], 0, 0, e, 'y', 14, 'grey'); F.rod((-.09, .15, e), (.09, .15, e), .014, 6, 'grey')
def cleat_(F, x, y, z, a=0):
    with F.at(T(x, y, z) @ RY(a)): F.box(.07, .06, .14, 0, .03, 0, .015, 'grey'); F.tube([(0, .09, -.17), (0, .075, -.06), (0, .075, .06), (0, .09, .17)], .022, 7, 'grey')
def fairlead_(F, x, y, z, a=0):
    with F.at(T(x, y, z) @ RY(a)): F.box(.09, .05, .32, 0, .02, 0, .012, 'grey'); [F.tube([(0, .04, e*.13), (0, .13, e*.14), (0, .16, e*.07)], .024, 7, 'grey') for e in (-1, 1)]


# ---- her bridge -----------------------------------------------------------------------------------------------------------------------------
KO = [(1.62, 4.12), (2.0, 4.28), (2.12, 4.9), (1.95, 5.75), (1.5, 6.5), (.86, 6.98), (.3, 7.12)]
def bridge(out):
    B = P('Bridge'); B.crease = 24; out.append(B); o = KO+[(-x, z) for x, z in KO[::-1]]; n = len(o)
    ring = lambda k, y, zk=None: [(x*k, y, KC+(z-KC)*(zk or k)) for x, z in o]; IN = [(1.2*math.sin(a), KC+.02+1.12*math.cos(a)) for a in [lerp(2.37, .16, i/6) for i in range(7)]]; IN = IN+[(-x, z) for x, z in IN[::-1]]
    # the Kalotte: plates in three courses, leaning in to a rolled lip round the open top
    C = [ring(1.0, D2-.01), ring(.985, 3.22), ring(.9, 3.58), ring(.76, 3.88), [(x*1.06, 4.0, KC+(z-KC)*1.06) for x, z in IN], [(x, 3.99, z) for x, z in IN], [(x, PIT, z) for x, z in IN]]
    B.add([v for c in C for v in c], [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j)[::-1] for i in range(len(C)-1) for j in range(n-1)], 'grey')
    for j, s in ((0, 1), (n-1, -1)): Q = [c[j] for c in C[:5]]+[C[5][j], (C[6][j][0], D2-.01, C[6][j][2])]; B.add(Q, [tuple(range(len(Q)))[::s]], 'grey')
    B.tube(C[4], .035, 7, 'grey'); [B.tube(C[k], .012, 4, 'grey') for k in (1, 2, 3)]; B.tube([(x*1.01, y+.03, KC+(z-KC)*1.01) for x, y, z in C[0]], .04, 5, 'dark')
    for j in range(1, n-1): [B.beam(Vector(C[k][j])*1.0, Vector(C[k+1][j])*1.0, .05, .012, 'grey') for k in range(3)]
    for j in range(n-1):                                                                                             # rivets either side of the seams
        for k in range(3):
            a, b, c, d = [Vector(v) for v in (C[k][j], C[k][j+1], C[k+1][j+1], C[k+1][j])]; nn = (b-a).cross(d-a).normalized(); nn = nn if nn.y > 0 else -nn
            for t in (.1, .9):
                for u in ((.2, .5, .8) if k else (.25, .75)): p = (a+(b-a)*t)*(1-u)+(d+(c-d)*t)*u; B.lathe([(.016, 0), (.012, .012), (0, .014)], *p, tuple(nn) if False else 'y', 6, 'grey')
    # her slits: three ahead and two on each bow, each a visor with a hood, the glass dark behind
    for j, ts in ((n//2-1, (.5,)), (5, (.5,)), (n-7, (.5,)), (4, (.5,)), (n-6, (.5,)), (3, (.5,)), (n-5, (.5,)), (2, (.45,)), (n-4, (.55,))):
        for t in ts:
            a, b, c, d = [Vector(v) for v in (C[1][j], C[1][j+1], C[2][j+1], C[2][j])]; p = ((a+(b-a)*t)+(d+(c-d)*t))/2; x = (b-a).normalized(); y = ((d+c)/2-(a+b)/2).normalized(); nz = x.cross(y).normalized()
            if nz.dot(Vector((p.x, .2, p.z-KC))) < 0: x = -x; nz = x.cross(y).normalized()
            B.push(Matrix(((x.x, y.x, nz.x, p.x), (x.y, y.y, nz.y, p.y), (x.z, y.z, nz.z, p.z), (0, 0, 0, 1)))); w = min(.42, (b-a).length*.62); B.box(w+.08, .2, .05, 0, 0, .01, .015, 'grey'); B.cube(w-.04, .085, .02, 0, -.01, .04, 'black'); B.box(w+.12, .025, .13, 0, .11, .06, .008, 'grey'); [B.lathe([(.013, 0), (0, .012)], e*(w*.5+.015), v, .035, 'z', 5, 'grey') for e in (-1, 1) for v in (-.06, .06)]; B.pop()
    # grab rails round the lip, small screens of glass over its fore part, a compass forward on it
    q = [(x*1.12, 4.0, KC+(z-KC)*1.12) for x, z in IN]; s = [(x, z) for x, y, z in q[3:n-3]]; windscreen(B, s, 3.96, .1, .26)
    for i in (1, 2, n-4 if n > 14 else 11, n-3 if n > 14 else 12): a = Vector(C[3][i])*.5+Vector(C[2][i])*.5; b = Vector(C[3][i+1])*.5+Vector(C[2][i+1])*.5; up = Vector((0, .07, 0)); u = a.lerp(b, .15), a.lerp(b, .85); B.tube([u[0], u[0]+up, u[1]+up, u[1]], .013, 5, 'rail')
    # inside: the floor's grating, the wheel and telegraphs, plotting table, voice pipes, a seat; the companion abaft it
    f = [(x*.99, z) for x, z in IN]; B.prism(f, PIT-.05, PIT, 'dark'); duckboard(B, 0, PIT, 5.05, 1.5, 1.3); B.box(1.1, .62, .3, 0, PIT+.9, 5.86, .03, 'grey'); [B.lathe([(.085, 0), (.085, .02), (.07, .03), (0, .03)], x, PIT+1.0, 5.7, '-z', 14, 'glass') for x in (-.36, -.12, .12, .36)]; B.handwheel(.24, 0, PIT+.95, 5.52, ax='z', mat='wood'); B.rod((0, PIT+.95, 5.52), (0, PIT+.95, 5.72), .025, 6, 'dark')
    for x in (-.62, .62): telegraph_(B, x, PIT, 5.45, x > 0)
    voicepipes(B, -.85, PIT, 5.0, pi/2, 2); voicepipes(B, .85, PIT, 5.0, -pi/2, 2); B.box(.5, .05, .6, .72, PIT+.95, 4.6, .015, 'wood'); B.rod((.72, PIT, 4.6), (.72, PIT+.93, 4.6), .03, 7, 'grey'); B.box(.34, .06, .3, -.55, PIT+.7, 4.55, .02, 'canvas'); B.rod((-.55, PIT, 4.55), (-.55, PIT+.68, 4.55), .035, 8, 'grey')
    pelorus(B, 0, PIT+.42, 5.2) if False else None; B.lathe([(.13, 0), (.13, .03), (.06, .06), (.055, .95), (.11, 1.0), (.13, 1.1), (.1, 1.2), (0, 1.23)], 0, PIT, 4.78, 'y', 20, 'grey'); target_post(B, 0, 2.95, 6.55, 0) if False else None
    # torpedo sight on the lip ahead
    B.lathe([(.07, 0), (.05, .03), (.04, .2), (0, .21)], 0, 3.98, 6.3, 'y', 14, 'grey'); B.beam((-.22, 4.22, 6.3), (.22, 4.22, 6.3), .05, .05, 'dark'); B.beam((0, 4.23, 6.12), (0, 4.23, 6.5), .04, .04, 'dark'); B.rod((0, 4.23, 6.48), (0, 4.36, 6.48), .008, 4, 'dark')
    # gratings on her bridge deck either side, their steps down; the rail round them
    for sg in (1, -1):
        grating_(B, [(sg*2.55, 4.15), (sg*2.55, 6.3), (sg*2.12, 6.35), (sg*2.2, 5.0), (sg*2.1, 4.15)], D2); grating_(B, [(sg*2.4, 6.4), (sg*1.75, 6.55), (sg*1.62, 7.18), (sg*2.4, 7.18)], D2)
        B.stairs((sg*1.95, dk(1.95, 3.1), 3.05), (sg*1.95, D2, 4.05), .5); [B.box(.5, .03, .3, sg*2.0, fd(2.0, 7.4)+.02, 7.5, .01, 'dark')]
        B.lathe([(.29+.055*math.cos(2*pi*i/10), .055*math.sin(2*pi*i/10)) for i in range(11)], sg*1.42, 3.36, 4.06, 'z', 26, 'canvas'); [B.lathe([(.29+.06*math.cos(2*pi*i/8), .06*math.sin(2*pi*i/8)) for i in range(9)], sg*1.42, 3.36, 4.06, 'z', 3, 'red', a0=a-.16, a1=a+.16) for a in (0, pi/2, pi, 3*pi/2)]
        for z in (4.5, 5.6): B.tube([(sg*2.6, D2, z), (sg*2.6, D2+.42, z)], .014, 5, 'rail')
        B.tube([(sg*2.6, D2+.42, 4.2), (sg*2.6, D2+.42, 6.2)], .012, 5, 'rail')
    # the hood of the companion abaft the bridge, the lamp's shelf on it, the frame of her mast
    B.box(1.9, 1.62, .86, 0, dk(0, 3.7)+.75, 3.62, .05, 'grey'); B.box(1.98, .06, .94, 0, 3.27, 3.62, .02, 'grey'); B.push(T(.42, dk(0, 3.2), 3.19) @ RY(pi)); B.door(0, .02, 0, 'z+', .6, 1.4); B.pop(); B.port(-.48, 2.7, 3.19, 'z-', .11); mushroom(B, -.62, 3.3, 3.5, .13, .3); mushroom(B, .62, 3.3, 3.5, .13, .3)
    B.lathe([(.3, 0), (.3, .04), (0, .05)], 0, 3.3, 3.62, 'y', 22, 'grey')
    for q in (-1, 1): B.tube([(q*.95, D1, 3.12), (q*.95, 4.5, 3.12)], .032, 8, 'grey'); B.lathe([(.07, 0), (.07, .03), (0, .03)], q*.95, D1, 3.12, 'y', 12, 'grey'); B.rod((q*.95, 3.9, 3.12), (q*.72, 3.28, 3.45), .018, 6, 'grey'); [B.box(.05, .1, .05, q*(.55), v, 3.12, .01, 'dark') for v in (4.38,)]
    B.tube([(-.95, 4.5, 3.12), (.95, 4.5, 3.12)], .026, 7, 'grey'); B.tube([(-.95, 3.7, 3.12), (.95, 3.7, 3.12)], .02, 6, 'grey'); flagbag(B, 0, D1+.9, 2.72, 1.0) if False else None
    B.plate(rrect(-.28, 0, .28, 1.3, .1, 4), .05, m=T(-.36, 3.05, 3.05), c=.01, mat='grey')                                                                     # the wind dodger that folds up on it
    B.tube([(.74, 3.27, 3.95), (.74, 5.15, 3.95)], .024, 8, 'grey'); B.tube([(.74, 5.1, 3.95), (.74, 6.25, 3.95)], .011, 6, 'rail'); B.lathe([(.05, 0), (.05, .1), (.03, .12), (0, .14)], .74, 5.12, 3.95, 'y', 10, 'glass'); B.tube([(.4, 4.62, 3.95), (1.08, 4.62, 3.95)], .014, 6, 'grey'); B.box(.3, .2, .2, .74, 3.36, 3.95, .02, 'grey')
    B.tube([(-.75, D1, 2.88), (-.75, 3.3, 2.4)], .02, 7, 'wood')                                                                                                       # her ensign's staff, bare


def telegraph_(B, x, y, z, s):
    B.lathe([(.12, 0), (.12, .03), (.05, .06), (.045, .82), (0, .82)], x, y, z, 'y', 16, 'grey'); B.lathe([(.15, -.07), (.15, .07), (.12, .085), (0, .085)], x, y+.93, z, 'x', 20, 'brass'); B.lathe([(.12, .072), (0, .072)], x, y+.93, z, '-x', 20, 'dark') if False else None; B.rod((x+.09, y+.93, z), (x+.09, y+1.14, z-.05), .012, 5, 'brass')


def grating_(B, q, y):
    q = list(q); a = sum((q[i][0]*q[(i+1) % len(q)][1]-q[(i+1) % len(q)][0]*q[i][1]) for i in range(len(q))); q = q if a > 0 else q[::-1]; B.prism(q, y, y+.03, 'dark', bottom=False); x0, x1 = min(p[0] for p in q), max(p[0] for p in q); z0, z1 = min(p[1] for p in q), max(p[1] for p in q)
    def inside(x):
        c = []
        for (a, b), (c_, d) in zip(q, q[1:]+q[:1]):
            if (a-x)*(c_-x) < 0: c.append(b+(d-b)*(x-a)/(c_-a))
        return (min(c), max(c)) if len(c) > 1 else None
    n = max(2, int((x1-x0)/.075))
    for i in range(n):
        r = inside(lerp(x0, x1, (i+.5)/n))
        if r and r[1]-r[0] > .1: x = lerp(x0, x1, (i+.5)/n); B.beam((x, y+.045, r[0]+.02), (x, y+.045, r[1]-.02), .035, .03, 'wood')


# ---- the two casings over her engines ------------------------------------------------------------------------------------------------------------
def vent_box(A, x, y, z, w, h):
    """A big square ventilator: a sloping skirt, a flat rolled brim, the grid down in its mouth."""
    s = w/2; A.box(w*.86, h, w*.86, x, y+h/2, z, .03, 'grey'); r = lambda k, v: [(x+a*s*k, v, z+b*s*k) for a, b in ((1, -1), (1, 1), (-1, 1), (-1, -1))]; C = [r(.9, y+h-.02), r(1.0, y+h+.06), r(1.0, y+h+.2), r(.94, y+h+.24), r(.58, y+h+.2), r(.55, y+h+.02)]
    for a, b in zip(C, C[1:]): A.add(a+b, [(i, (i+1) % 4, 4+(i+1) % 4, 4+i)[::-1] for i in range(4)], 'grey')
    A.add(C[-1], [(0, 1, 2, 3)[::-1]], 'black'); [A.beam((x-s*.56, y+h+.13, z+e*s), (x+s*.56, y+h+.13, z+e*s), .05, .05, 'grey') for e in (-.19, .19)]; [A.beam((x+e*s, y+h+.13, z-s*.56), (x+e*s, y+h+.13, z+s*.56), .05, .05, 'grey') for e in (-.19, .19)]
    A.tube([(a, b+.0, c) for a, b, c in C[2]], .02, 5, 'grey', closed=True); [A.lathe([(.03, 0), (.03, .05), (0, .06)], x+a*s*.8, y+h+.22, z+b*s*.8, 'y', 8, 'dark') for a in (-1, 1) for b in (-1, 1)]
    for a, W_ in ((1, 'x+'), (-1, 'x-')): grille(A, x+a*w*.43, y+h*.52, z, a*pi/2, w*.5, h*.4, lid=False)


def casings(out):
    A = P('Engine_Casings'); A.crease = 30; out.append(A); y = D1-.03; X = lambda s: 'x+' if s > 0 else 'x-'
    # forward: from the bridge to the twin's round of deck
    A.box(2.44, .82, 3.14, 0, y+.4, .76, .05, 'grey'); A.tube([(a, y+.03, z) for a, z in ((1.23, -.82), (1.23, 2.34), (-1.23, 2.34), (-1.23, -.82))], .035, 5, 'dark', closed=True); vent_box(A, 0, y+.8, -.12, 1.4, .26)
    A.box(.66, .06, .9, 0, y+.83, 1.6, .02, 'black'); A.lathe([(.26, 0), (.26, .3), (.36, .34), (.36, .42), (.3, .56), (.16, .64), (0, .66)], 0, y+.8, 1.2, 'y', 28, 'grey'); [A.box(.62, .05, 1.3, q*.78, y+.835, 1.45, .02, 'grey') for q in (-1, 1)]; [[A.lathe([(.05, 0), (.05, .02), (0, .03)], q*.78, y+.86, z, 'y', 10, 'dark') for z in (1.0, 1.9)] for q in (-1, 1)]
    # aft: longer and lower, its ventilator set over to port
    A.box(2.5, .56, 4.02, 0, y+.27, -5.78, .05, 'grey'); A.tube([(a, y+.03, z) for a, z in ((1.26, -7.8), (1.26, -3.76), (-1.26, -3.76), (-1.26, -7.8))], .035, 5, 'dark', closed=True); vent_box(A, .3, y+.54, -6.3, 1.36, .48)
    A.box(.52, .34, .42, .62, y+.7, -4.9, .03, 'grey'); A.box(.5, .3, .48, -.8, y+.68, -4.3, .03, 'grey'); A.box(1.9, .05, .6, 0, y+.565, -4.1, .02, 'grey'); A.box(.6, .3, .6, -.86, y+.68, -6.5, .03, 'grey'); A.lathe([(.13, 0), (.13, .28), (.17, .3), (.17, .36), (0, .4)], -.9, y+.54, -7.4, 'y', 18, 'grey'); A.box(.34, .5, .12, .9, y+.78, -7.62, .03, 'grey')
    for sg in (1, -1):
        for z, w in ((-7.1, 0), (-6.1, 1), (-4.7, 0)): (grille(A, sg*1.25, y+.3, z, sg*pi/2, .5, .26, lid=False) if w else A.port(sg*1.25, y+.32, z, X(sg), .09))
        for z, w in ((-.3, 1), (.7, 0), (1.5, 1), (2.05, 0)): (grille(A, sg*1.22, y+.45, z, sg*pi/2, .56, .34, lid=False) if w else A.port(sg*1.22, y+.5, z, X(sg), .1))
        for z0, z1, h in ((-.6, 2.2, y+.68), (-7.6, -4.0, y+.46)): x = 1.24 if h > 2.2 else 1.26; q = [(sg*x, h, z0), (sg*(x+.06), h, z0+.05), (sg*(x+.06), h, z1-.05), (sg*x, h, z1)]; A.tube(q, .013, 5, 'rail'); [A.rod((sg*x, h, z), (sg*(x+.06), h, z), .01, 4, 'rail') for z in [lerp(z0, z1, i/4) for i in range(1, 4)]]
        jbox(A, sg*1.22, y+.42, 2.0, sg*pi/2, .16, .22, .3, 1) if False else None
    A.push(T(-.5, y+.02, -7.8) @ RY(pi)); A.box(.56, .44, .04, 0, .26, 0, .015, 'grey'); [A.box(.05, .08, .05, .29, v, .01, .01, 'dark') for v in (.14, .38)]; A.pop()
    # the round of grating the twin turns on
    A.lathe([(1.5, -.02), (1.5, .03), (1.46, .05), (0, .05)], 0, D1-.0, -2.4, 'y', 56, 'dark'); [A.beam((x, D1+.055, -2.4-math.sqrt(1.42**2-x*x)), (x, D1+.055, -2.4+math.sqrt(1.42**2-x*x)), .05, .014, 'wood') for x in [lerp(-1.35, 1.35, i/22) for i in range(23)]]
    # the boards of ready ammunition by it
    for sg in (1, -1): A.box(.34, .4, .5, sg*1.02, y+.2+.0, -3.5+.0, .03, 'grey') if False else None


# ---- the spare torpedoes on her deck ----------------------------------------------------------------------------------------------------------------
def torpedoes(out):
    A = P('Spare_Torpedoes'); A.crease = 40; out.append(A)
    for sg in (1, -1):
        x = sg*1.98; y = dk(1.98, -1)+.44; z0 = -4.7; r = .2667
        A.lathe([(0, 7.02), (.05, 7.01), (.12, 6.97), (.19, 6.86), (.24, 6.68), (r, 6.35), (r, 1.45), (.24, 1.0), (.17, .58), (.1, .3), (.07, .16), (0, .16)], x, y, z0, 'z', 30, 'smooth'); [A.ring(r+.001, .006, x, y, z0+v, 'z', 30, 4, 'dark') for v in (5.75, 4.2, 2.7, 1.5)]; A.lathe([(.05, 0), (.05, .09), (0, .1)], x, y, z0+7.0, 'z', 10, 'brass')
        for a in range(4): A.push(T(x, y, z0) @ RZ(a*pi/2+pi/4)); A.side([(.22, .1), (.78, .15), (.78, .3), (.22, .3)], .012, 0, mat='smooth'); A.pop()
        for k, zz in ((0, .12), (1, -.02)):
            for i in range(4): A.push(T(x, y, z0+zz) @ RZ(i*pi/2+k*pi/4)); A.push(T(0, .15, 0) @ RY((.55 if k else -.55))); A.box(.07, .2, .012, 0, 0, 0, .004, 'brass'); A.pop(); A.pop()
        for z, w in ((-3.9, 1), (-2.2, 0), (-.1, 1), (1.6, 0)):                                               # cradles, straps
            h = dk(1.98, z); A.side([(z-.07, h-.02), (z+.07, h-.02), (z+.06, y-.1), (z-.06, y-.1)], .62, x, mat='grey'); [A.side([(z-.05, y-.12), (z+.05, y-.12), (z+.045, y+.04), (z-.045, y+.04)], .05, x+q*.29, mat='grey') for q in (-1, 1)]
            if w: A.tube([(x+(r+.012)*math.cos(t), y+(r+.012)*math.sin(t), z) for t in [lerp(-.2, pi+.2, i/14) for i in range(15)]], 1, mat='dark', sq=(.012, .07))
        for q in (-1, 1): A.beam((x+q*.3, dk(2, -4)+.05, -4.55), (x+q*.3, dk(2, 2)+.05, 2.15), .05, .06, 'grey')


# ---- her after deck -----------------------------------------------------------------------------------------------------------------------------------------
def afterdeck(out):
    A = P('After_Deck'); A.crease = 32; out.append(A); y = D1-.03
    # the raised trunk abaft the gun, its curved hood over the companion
    z0, z1 = -13.55, -11.35; h = lambda t: .3
    A.prism([(1.1, z1), (1.1, z0+.25), (.85, z0), (-.85, z0), (-1.1, z0+.25), (-1.1, z1)][::-1], y-.03, y+.27, 'grey', bottom=False); A.tube([(a, y+.27, z) for a, z in ((1.1, z1), (1.1, z0+.25), (.85, z0), (-.85, z0), (-1.1, z0+.25), (-1.1, z1))], .025, 5, 'grey', closed=True)
    H = [[(x, y+.24+.62*math.sin(t)*(1-.0*x), -13.42+.86*(1-math.cos(t))) for t in [pi/2*i/8 for i in range(9)]] for x in (-.36, .36)]; A.add(H[0]+H[1], [(i, i+1, 9+i+1, 9+i) for i in range(8)]+[(i, i+1, 9+i+1, 9+i)[::-1] for i in range(8)], 'grey'); [A.add(q+[(q[0][0], y+.24, -12.56)], [tuple(range(10))[::s]], 'grey') for q, s in ((H[0], 1), (H[1], -1))]; A.box(.6, .5, .04, 0, y+.5, -12.57, .01, 'black'); [A.beam((x, y+.26, -12.56), (x, y+.84, -12.56), .04, .04, 'grey') for x in (-.34, .34)]; A.beam((-.36, y+.85, -12.56), (.36, y+.85, -12.56), .04, .04, 'grey')
    for x, z in ((.62, -12.0), (-.62, -11.9)): A.lathe([(.16, 0), (.16, .04), (.12, .07), (0, .07)], x, y+.27, z, 'y', 18, 'grey')
    A.lathe([(.05, 0), (.05, .38), (0, .38)], .0, y+.85, -13.0, 'y', 10, 'grey')
    # the gun's ring, her deck hatch before it, the stove's pipe, ventilators
    A.lathe([(.78, -.03), (.78, .02), (0, .02)], 0, D1-.02, -10.0, 'y', 36, 'grey'); A.bolts(18, .72, 0, D1, -10.0, r=.018); A.box(1.62, .06, 1.12, 0, y+.05, -8.62, .015, 'grey'); [A.box(.76, .04, 1.0, q*.39, y+.095, -8.62, .012, 'grey') for q in (-1, 1)]; [A.box(.08, .05, .12, q*.72, y+.1, -8.62+e, .012, 'dark') for q in (-1, 1) for e in (-.32, .32)]; [A.tube([(q*.1, y+.11, -8.75), (q*.1, y+.16, -8.72), (q*.1, y+.16, -8.52), (q*.1, y+.11, -8.49)], .012, 5, 'rail') for q in (-1, 1)]
    A.lathe([(.09, 0), (.09, .52), (.12, .54), (.12, .62), (.09, .64), (0, .64)], -1.25, dk(1.25, -11.6), -11.55, 'y', 16, 'grey'); A.tube([(-1.25, y+.18, -11.55), (-1.25, y+.18, -11.2), (-1.2, y+.12, -11.05), (-1.2, y-.05, -11.02)], .06, 10, 'grey')
    for x, z, r, hh in ((1.42, -13.75, .24, .34), (.55, -14.1, .24, .3), (-1.35, -14.0, .2, .32), (1.5, -8.2, .1, .3), (-1.5, -8.2, .1, .3), (1.7, -7.7, .1, .28), (-1.7, -7.7, .1, .28)): mushroom(A, x, dk(x, z), z, r, hh)
    A.tube([(1.45, y-.04, -8.05), (1.45, 3.55, -8.05)], .026, 8, 'grey') if False else None
    # the davit her torpedoes are swung in with
    A.lathe([(.09, 0), (.09, .05), (.05, .08)], -1.6, dk(1.6, -9.2), -9.2, 'y', 14, 'grey'); A.tube([(-1.6, D1, -9.2), (-1.6, 3.55, -9.2), (-1.6, 3.62, -9.12)], .04, 9, 'grey'); A.tube([(-1.6, 3.6, -9.15), (-1.6, 2.75, -8.0)], .028, 8, 'grey'); A.rod((-1.6, 2.4, -9.2), (-1.6, 2.8, -8.1), .016, 5, 'grey')
    # her stern: the smoke canisters she lays her screen from, to port; the depth charges on their racks
    for x in (.62, 1.04): A.lathe([(.17, -.38), (.19, -.36), (.19, .36), (.17, .38), (0, .38)], x, dk(1, -16.6)+.24, -16.55, 'z', 22, 'smooth'); A.lathe([(.17, -.38), (0, -.38)], x, dk(1, -16.6)+.24, -16.55, 'z', 22, 'smooth') if False else None; A.lathe([(.06, .38), (.06, .46), (0, .47)], x, dk(1, -16.6)+.24, -17.4+.47, '-z', 12, 'dark') if False else None; A.box(.42, .06, .1, x, dk(1, -16.6)+.05, -16.8, .015, 'grey'); A.box(.42, .06, .1, x, dk(1, -16.6)+.05, -16.3, .015, 'grey'); [A.ring(.192, .012, x, dk(1, -16.6)+.24, -16.55+e, 'z', 22, 5, 'dark') for e in (-.2, .2)]; A.tube([(x, dk(1, -16.6)+.24, -16.93), (x, dk(1, -16.6)+.24, -17.08), (x, dk(1, -16.6)+.34, -17.16)], .035, 8, 'dark')
    for q, x in ((1, -.62), (1, -1.12)):
        for k in range(3): A.lathe([(.2, -.2), (.21, -.18), (.21, .18), (.2, .2), (0, .2)], x, dk(1, -16)+.3, -16.6+.5*k, 'x', 20, 'dark'); A.lathe([(.2, .2), (0, .2)], x, dk(1, -16)+.3, -16.6+.5*k, '-x', 20, 'dark'); [A.ring(.213, .01, x+e, dk(1, -16)+.3, -16.6+.5*k, 'x', 20, 4, 'grey') for e in (-.12, .12)]
    for x in (-.36, -.87, -1.38): A.beam((x, dk(1, -16)+.09, -17.12), (x, dk(1, -16)+.09, -15.2), .05, .08, 'grey'); A.tube([(x, dk(1, -16)+.1, -17.05), (x, dk(1, -16)+.42, -17.0), (x, dk(1, -16)+.42, -15.3), (x, dk(1, -16)+.1, -15.2)], .018, 6, 'rail')
    A.box(.9, .05, .8, .5, dk(.5, -15.2)+.03, -15.2, .015, 'grey'); A.lathe([(.12, 0), (.12, .03), (.09, .05), (0, .05)], .5, dk(.5, -15.2)+.05, -15.2, 'y', 16, 'dark')
    for sg in (1, -1):
        bitt_(A, sg*1.62, dk(1.62, -14.9), -14.9, 0); cleat_(A, sg*1.5, dk(1.5, -16.2), -16.0); bitt_(A, sg*2.2, dk(2.2, -6.8), -6.8, 0); cleat_(A, sg*2.42, dk(2.42, 2.4), 2.35); fairlead_(A, sg*1.36, dk(1.36, -16.85), -16.78, 0)
        A.box(.5, .4, .34, sg*1.72, dk(1.7, -10.9)+.19, -10.9, .03, 'grey'); A.box(.54, .04, .38, sg*1.72, dk(1.7, -10.9)+.4, -10.9, .012, 'grey')                                                    # ready ammunition for the 3.7 cm
        [A.box(.3, .02, .5, sg*1.9, dk(1.9, z)+.005, z, .006, 'dark') for z in (-9.6, -12.4)]


# ---- her guard rails, her aerial ---------------------------------------------------------------------------------------------------------------------------------
def rails_(out):
    F = P('Lifelines'); F.crease = 40; out.append(F)
    for sg in (1, -1):
        q = [(sg*(W(z)-.05), z) for z in [lerp(-16.8, 2.6, i/20) for i in range(21)]]; lines_on(F, q, lambda x, z: dk(abs(x), z)-.01, h=.9, wires=2, every=1.62)
    a = [(-W(-17)+.1, -17.0), (-.7, -17.25)]; lines_on(F, a, lambda x, z: dk(abs(x), -17)-.01, h=.9, wires=2, every=.8); lines_on(F, [(.0, -17.36), (-.0, -17.36)], D1, h=.9, every=9) if False else None
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.12, n=8):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], .006, 4, 'rail')
        for t in (.05, .95): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.08), (.018, -.05), (.012, 0), (.018, .05), (0, .08)], ax='y', seg=7, mat='dark'); w.pop()
    span((.74, 5.12, 3.95), (0, 3.95, 16.52)); span((.74, 5.12, 3.95), (0, 3.55, -.9), .06); F.tube([(0, 2.7, -.95), (0, 3.6, -.95)], .02, 7, 'grey')
