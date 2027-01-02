# FS Surcouf (Remodeled)
"""Steel Currents: Naval Battles. FS Surcouf, the cruiser submarine: a hundred and ten metres of boat, two 203 mm in a shut turret before her
tower, a hangar abaft it, her bridge a high open trough of plate over the two of them.

Laid out over two pictures of a model of her that the owner supplied: the cameras behind them were worked out from points of known place (her
stem and stern a hundred and ten metres apart, her casing level, its two edges alike), and every height and breadth here was then read where
both pictures agree on it; they gave her draught as her published 7.25 m by themselves. Every face is drawn new. Her derrick and her Besson
are the game's own (surcouf.js). Metres: +Z her bow, +Y up, +X port, her surfaced waterline at 0."""
from common import *
from parts import rudder
from kitship import table
import usn

P.port_seg = 16; P.door_seg = 4
CA = 2.6                                                                                  # her casing's deck
TUR = 10.5; JT = 5.36; DR = 2.35; DY = 4.1                                                # where her turret turns, where it meets the drum abaft it, the drum's radius and its middle line
GD = 4.95; BD = 6.95; WT = 8.42                                                           # the deck on her hangar's roof, her bridge, the head of its plating
MG = (-8.96, -4.98)


def lin(t):
    def f(z):
        if z >= t[0][0]: return t[0][1]
        for (a, u), (b, v) in zip(t, t[1:]):
            if z >= b: return lerp(u, v, (a-z)/max(1e-9, a-b))
        return t[-1][1]
    return f


def sm(t): g = table(sorted(t)); return lambda z: g(max(min(z, max(a for a, _ in t)), min(a for a, _ in t)))


# ---- her lines ------------------------------------------------------------------------------------------------------------------------------------
CB = lin([(55, .035), (54, .3), (53, .55), (51.5, .82), (50, 1.02), (47, 1.34), (44.5, 1.56), (42, 1.74), (38, 1.96), (34, 2.12), (28, 2.3), (20, 2.42), (12, 2.5), (-21.5, 2.5), (-27.1, 1.0), (-46.7, .84)])
WEND = -46.7                                                                              # her casing stops in an upright end
WIDE = sm([(55, .05), (54, .42), (52, .95), (48, 1.75), (42, 2.65), (36, 3.35), (28, 4.0), (18, 4.42), (8, 4.5), (-8, 4.5), (-20, 4.22), (-30, 3.66), (-38, 3.0), (-44, 2.55), (-48, 2.2), (-52, 1.6), (-54, 1.0), (-54.8, .45), (-55, .12)])
CREST = sm([(55, -.3), (46, -.75), (34, -.95), (-20, -.95), (-36, -.55), (-46, -.4), (-52, -.5), (-55, -.6)])
CHINE = sm([(55, -.9), (48, -1.75), (40, -2.35), (28, -2.75), (-16, -2.8), (-30, -2.3), (-38, -1.8), (-46, -1.25), (-52, -.85), (-55, -.63)])
LOW = sm([(55, -1.2), (54.7, -1.75), (54, -2.2), (50, -2.85), (40, -4.17), (30, -5.2), (15, -5.75), (-10, -5.7), (-20, -5.25), (-30, -4.6), (-39, -3.65), (-47, -2.1), (-52, -1.04), (-54.4, -.7), (-55, -.63)])
LEDGE = sm([(55, .45), (41, .55), (36, .62), (30, .68), (-18, .7), (-26, .95), (-46, .98), (-47.5, .96), (-50.6, .72), (-53, .05), (-54.5, -.45), (-55, -.58)])
LOUT = sm([(55, .02), (41, .06), (36, .2), (32, .42), (-22, .44), (-30, .42), (-44, .36), (-50, .2), (-55, .02)])  # how far her ledge stands out from her casing's foot


def section(z):
    """Half of her at a station, from the middle of her deck to the middle of her bottom."""
    B, yc, ch, lo = WIDE(z), CREST(z), CHINE(z), LOW(z); le = LEDGE(z); aft = z < WEND; c = CB(z) if not aft else .84*max(0, (z+55)/8.3)**.6; o = LOUT(z); rim = .05 if c > .2 else .012
    if not aft: q = [(0, CA), (max(.01, c-.16), CA), (max(.015, c-rim), CA), (max(.02, c-rim*.3), CA-rim*.3), (c, CA-rim), (c+.01, CA-.5), (c+.03, le+.62), (c+.05, le+.26), (c+o, le)]
    else: q = [(0, le+.02)]+[(c*t, le+.02-.02*t) for t in (.3, .5, .7, .85, .93, .97)]+[(c+.01, le), (c+o, le-.02)]
    x0, y0 = q[-1]; B = max(B, x0+.01)
    for i in range(1, 10): a = pi/2*i/9; q.append((x0+(B-x0)*math.sin(a)**.92, yc+(y0-yc)*math.cos(a)))
    cb = B*(.87 if z > -30 else lerp(.87, .8, min(1, (-30-z)/16)))
    for i in range(1, 6): t = i/5; q.append((lerp(B, cb, t**1.8), lerp(yc, ch, t)))
    lowx = min(.3, B*.3)
    for i in range(1, 13): a = pi/2*i/12; q.append((lowx+(cb-lowx)*math.cos(a)**.95, ch+(lo-ch)*math.sin(a)**1.12))
    return q+[(0, lo)]


def tidy(p, V, G, mat):
    used = {}; out = []; W = []
    for f in G:
        q = []
        for i in f:
            if not q or (Vector(V[i])-Vector(V[q[-1]])).length > 2e-4: q.append(i)
        if len(q) > 1 and (Vector(V[q[0]])-Vector(V[q[-1]])).length < 2e-4: q.pop()
        if len(q) < 3: continue
        for i in q:
            if i not in used: used[i] = len(W); W.append(tuple(V[i]))
        out.append(tuple(used[i] for i in q))
    if out: p.add(W, out, mat)


def shell(H):
    Z = [55, 54.9, 54.7, 54.4, 54, 53.5, 53, 52.3, 51.5, 50.5]+[50-i*1.0 for i in range(0, 71)]+[-21.5, -22.2, -23.1, -24, -25, -26, -27.1, -28]+[-29-i for i in range(17)]+[-46.3, WEND+.001, WEND-.001, -47.3, -48, -49, -50, -51, -52, -52.8, -53.5, -54, -54.4, -54.7, -54.9, -55]
    Z = [z for i, z in enumerate(Z) if i == 0 or z < Z[i-1]-5e-4]; R = [section(z) for z in Z]; m = len(R[0]); n = len(Z); V = [(s*x, y, z) for s in (1, -1) for z, r in zip(Z, R) for x, y in r]; G = {'hull': [], 'deck': []}
    for k in range(2):
        for i in range(n-1):
            for j in range(m-1):
                a = k*n*m+i*m+j; f = (a, a+m, a+m+1, a+1); mat = 'deck' if j < 2 and Z[i+1] >= WEND and Z[i] < 54.5 else 'hull'; G[mat].append(f[::-1] if k == 0 else f)
    for i in (0, n-1):
        for j in range(m-1): a, b = i*m+j, n*m+i*m+j; G['hull'].append((a, a+1, b+1, b) if i == 0 else (b, b+1, a+1, a))
    for k, g in G.items(): tidy(H, V, [q[::-1] for q in g], k)


def keel(H):
    """The bar under her: ballast in a deep belly forward, straight to its square after end."""
    K = sm([(40.5, -4.1), (38, -4.55), (35.8, -5.5), (33.7, -6.6), (31, -7.12), (27, -7.25), (-39.05, -7.25)]); Z = [40.5, 39.5, 38, 36.8, 35.8, 34.7, 33.7, 32.4, 31, 29, 27, 22, 15, 5, -5, -15, -22, -28, -33, -37, -39.05]; R = []
    for z in Z: t = .3 if z < 36 else lerp(.05, .3, (40.5-z)/4.5); b = K(z); u = LOW(z)+.35; R.append([(t, u, z), (t, b+.05, z), (t-.04, b, z), (-t+.04, b, z), (-t, b+.05, z), (-t, u, z)])
    H.loft([r[::-1] for r in R], 'hull')
    # her shafts, their bosses and brackets, her rudder
    for s in (1, -1):
        H.tube([(s*1.55, -4.15, -28.5), (s*1.35, -4.78, -43.1)], .15, 14, 'hull'); H.lathe([(.16, 0), (.25, .12), (.26, .9), (.2, 1.05), (.15, 1.1)], s*1.35, -4.78, -43.3, 'z', 18, 'hull')
        H.lathe([(.15, -.4), (.3, 0), (.42, 1.6), (.3, 3.2)], s*1.5, -4.36, -33.6, 'z', 16, 'hull')
        for x, z in ((.35, -41.6), (1.9, -41.2)): H.beam((s*1.35, -4.7, -42.7), (s*x, LOW(z)+(.5 if x > 1 else .15), z), .07, .26, 'hull')
    rudder(H, [(-5.76, -47.05), (-5.5, -46.95), (-2.0, -46.9)], [(-5.76, -51.6), (-5.5, -51.8), (-1.0, -52.0)], .17); H.lathe([(.2, 0), (.2, .9), (.14, 1.0)], 0, -2.9, -49.6, 'y', 16, 'hull')


def out_at(z, y):
    """Where her side is, a place and a height."""
    q = section(z)
    for (x0, y0), (x1, y1) in zip(q[2:], q[3:]):
        if y1 <= y <= y0: return lerp(x0, x1, (y0-y)/max(1e-6, y0-y1))
    return q[-2][0]


def sides(out):
    A = P('Side_Fittings'); out.append(A)
    def face(s, z, y, off=0.0):
        x = out_at(z, y); yaw = math.atan2(out_at(z-.3, y)-out_at(z+.3, y), .6); tilt = math.atan2(out_at(z, y-.05)-out_at(z, y+.05), .1); return T(s*(x+off), y, z) @ RY(s*(pi/2-yaw)) @ RX(-tilt)
    def slot(s, z, y, w, h, r=None, rim=.014):
        r = min(w, h)/2 if r is None else r; A.push(face(s, z, y)); q = rrect(-w/2, -h/2, w/2, h/2, r, 5); A.add([(u, v, .008) for u, v in q], [tuple(range(len(q)))], 'black'); A.tube([(u, v, .004) for u, v in q], rim, 5, 'hull', closed=True); A.pop()
    for s in (1, -1):
        for i in range(86): slot(s, 32.0-i*.62, LEDGE(32.0-i*.62)+.13, .25, .085, rim=.008)                                          # the flooding holes along her ledge
        for i in range(24): slot(s, -23.3-i*.63, LEDGE(-23.3-i*.63)+.13, .27, .085, rim=.008)
        for z in (16.47, 17.27, 18.06, 20.43, 21.06, 21.69, 22.26, 23.4, 23.91): slot(s, z, 2.24, .36, .36)
        slot(s, 11.37, 1.52, 2.9, .56, .03); slot(s, -21.15, 2.24, .5, .44); slot(s, -16.17, 1.4, .42, .42)
        # the long slots in her casing's quarters
        slot(s, -31.5, 1.94, 8.6, .62, .28)
        # the two slots of her anchor's well in its bordered plate
        for z in (39.35, 39.87): slot(s, z, 1.62, .2, .95, .03)
        A.tube([tuple(face(s, z, y) @ Vector((0, 0, .012))) for z, y in [(38.77, .72), (38.77, 2.05)]+[(39.14+.37*math.cos(t), 2.05+.37*math.sin(t)) for t in [pi-pi*i/8 for i in range(1, 6)]]+[(39.5, 2.2), (39.75, 2.2)]+[(40.11-.37*math.cos(t), 2.05+.37*math.sin(t)) for t in [pi-pi*i/8 for i in range(3, 8)]][::1]+[(40.48, 2.05), (40.48, .72)]], .022, 5, 'hull')
        # her plating's seams and the bilge keel
        for z in (46, 42.5, 34.5, 27, 15.1, 9.3, 3.5, -2.3, -8.1, -13.9): A.tube([tuple(face(s, z, y) @ Vector((0, 0, .002))) for y in (2.5, 1.9, 1.35, .95)], .009, 4, 'hull')
        for y in (-.35,): A.tube([tuple(face(s, 30-i*2.0, y) @ Vector((0, 0, .003))) for i in range(37)], .012, 4, 'hull')
        R = []
        for i in range(25): z = 20-i*1.75; y = CHINE(z)-.5; x = out_at(z, y); e = min(1, i/2, (24-i)/2); n = Vector((.72, -.7, 0))*(.06+.34*e); R.append([(s*(x-.06), y+.05, z), (s*(x+n.x), y+n.y+.012, z), (s*(x+n.x), y+n.y-.012, z), (s*(x-.06), y-.07, z)])
        A.loft(R if s > 0 else [r[::-1] for r in R], 'hull')
        # the four tubes' shutters in her bow
        for y in (-.72, -1.9):
            q = [(51.3+1.55*math.cos(t), y+.3*math.sin(t)) for t in [2*pi*i/36 for i in range(36)]]; A.tube([tuple(face(s, z, v) @ Vector((0, 0, .004))) for z, v in q], .018, 5, 'hull', closed=True); [A.tube([tuple(face(s, 51.3+u, y+v) @ Vector((0, 0, .004))) for v in (-.27, 0, .27)], .01, 4, 'hull') for u in (-.5, .5)]
        bow_plane(A, s)


def bow_plane(A, s):
    """Her bow planes, out from her side just under her casing: swept forward of her, their after corners round."""
    O = [(2.0, 35.9), (3.2, 36.1), (4.2, 35.55), (4.95, 34.5), (5.0, 33.4), (4.75, 31.9), (4.45, 30.7), (4.0, 30.35), (3.3, 30.5), (2.0, 31.5)]; c = (3.3, 33.4); y = 2.1
    ring = lambda k, v: [(s*(c[0]+(x-c[0])*k), v, c[1]+(z-c[1])*k) for x, z in O]; R = [ring(.2, y+.17), ring(.72, y+.15), ring(.93, y+.085), ring(1, y), ring(.93, y-.085), ring(.72, y-.15), ring(.2, y-.17)]; A.loft(R if s < 0 else [r[::-1] for r in R], 'hull')
    A.cyl(.2, .5, s*2.45, y, 33.7, 'x', 18, .03, 'hull'); A.lathe([(.34, 0), (.34, .07), (.22, .1)], s*out_at(33.7, 2.1)-s*.02, y, 33.7, 'x' if s > 0 else '-x', 20, 'hull'); A.box(.34, .1, .2, s*3.5, y+.2, 32.1, .03, 'hull')
    for z in (32.2, 33.1, 34.4): A.tube([(s*2.3, y+.155, z), (s*3.3, y+.165, z+.05), (s*4.3, y+.1, z+.15)], .008, 4, 'hull')


def deck(out):
    A = P('Casing_Fittings'); out.append(A)
    for s in (1, -1):
        for z0, z1 in ((49.95, 50.6), (-45.4, -44.8)):                                          # her bollards in pairs
            x = s*(CB(z0)-.3); A.box(.3, .05, z1-z0+.36, x, CA+.025, (z0+z1)/2, .015, 'grey'); [A.lathe([(.1, 0), (.085, .05), (.085, .3), (.125, .34), (.125, .4), (.08, .43), (0, .43)], x, CA+.04, z, 'y', 18, 'grey') for z in (z0, z1)]
        for z in (52.1, -46.2): x = s*(CB(z)-.12); [A.tube([(x, CA, z+q*.34), (x, CA+.17, z+q*.33), (x, CA+.25, z+q*.2), (x, CA+.2, z+q*.07)], .045, 8, 'grey') for q in (1, -1)]; A.box(.17, .05, .84, x, CA+.025, z, .015, 'grey')
        # the rails her aeroplane's trolley runs on, from her hangar's door aft
        x = s*1.0; A.box(.07, .05, 26.0, x, CA+.025, -27.4, .01, 'dark'); A.cube(.16, .016, 26.0, x, CA+.008, -27.4, 'dark'); [A.cube(.3, .012, .12, x, CA+.008, z, 'dark') for z in [-14.9-i*1.3 for i in range(20)]]
        for z in (13.5, 15.5): A.box(.1, .05, 2.0, s*1.55, CA+.02, z+1.2, .01, 'grey')                            # the two strips before her turret
        for z0, z1 in ((48.5, 20.0), (-23.0, -44.0)):                                             # the jackstay along each side of her casing
            n = int(abs(z1-z0)/1.6); pts = [(s*(CB(lerp(z0, z1, i/n))-.16), CA+.09, lerp(z0, z1, i/n)) for i in range(n+1)]; A.tube(pts, .013, 5, 'rail'); [A.rod((x, CA, z), (x, CA+.09, z), .012, 5, 'rail') for x, _, z in pts]
    # her hatches, flush and raised, her capstan, the gratings of her casing
    for z, r in ((45.6, .36), (36.5, .42), (25.5, .42), (-16.9, .4), (-24.2, .4), (-36.5, .36)):
        A.lathe([(r+.08, 0), (r+.08, .05), (r, .09), (r*.8, .15), (0, .2)], 0, CA, z, 'y', 32, 'grey'); A.box(.16, .07, .22, 0, CA+.1, z-r-.06, .02, 'grey'); A.bolts(10, r+.035, 0, CA+.05, z, r=.014); A.tube([(-.12, CA+.18, z+.12), (-.12, CA+.25, z+.12), (.12, CA+.25, z+.12), (.12, CA+.18, z+.12)], .014, 5, 'rail')
    A.lathe([(.42, 0), (.42, .05), (.27, .1), (.2, .22), (.2, .4), (.3, .5), (.3, .58), (.12, .62), (0, .62)], 0, CA, 47.6, 'y', 32, 'grey'); [A.box(.05, .26, .05, .22*math.cos(a), CA+.33, 47.6+.22*math.sin(a), .01, 'grey') for a in [2*pi*i/8 for i in range(8)]]
    A.loft([[(x*w, y, z) for x, z in [(1.02, 26.9), (1.02, 31.5), (.75, 34.0), (-.75, 34.0), (-1.02, 31.5), (-1.02, 26.9)]] for w, y in ((1.02, CA-.02), (1, CA+.3), (.94, CA+.35), (.02, CA+.37))], 'deck')   # the low casing over her bow planes' gear
    for s in (1, -1): A.box(.5, .03, .8, s*.45, CA+.365, 29.6, .01, 'grey'); A.cyl(.03, .5, s*.45, CA+.38, 29.15, 'x', 10, .005, 'grey')
    for z in (42.8, 24.0, 22.4, -18.9, -27.6, -31.4, -40.4):
        A.cube(1.1, .012, .7, 0, CA+.006, z, 'black'); [A.cube(.035, .03, .7, -.5+i*.125, CA+.015, z, 'dark') for i in range(9)]; [A.cube(1.16, .034, .04, 0, CA+.017, z+q*.36, 'grey') for q in (1, -1)]
    A.tube([(0, CA-.1, 54.75), (0, 3.35, 54.82)], .045, 8, 'grey'); A.tube([(0, CA, -46.4), (0, 4.4, -46.5)], .03, 7, 'grey')                       # her jack staff's socket, her ensign staff
    A.lathe([(.05, 0), (.05, .06), (0, .08)], 0, 4.38, -46.5, 'y', 10, 'grey'); A.box(.2, .26, .16, 0, 3.4, 54.82, .03, 'grey')


# ---- her turret's drum, her hangar -------------------------------------------------------------------------------------------------------------------
NA = 64
A0 = math.acos((DY-CA-.05)/DR)                                                                       # where the drum goes under her deck
def drum(i): a = lerp(A0, 2*pi-A0, i/NA); return -DR*math.sin(a), DY-DR*math.cos(a)
ARCH = [(-1.68, CA-.02), (-1.68, 3.92), (-1.62, 4.02), (-1.14, 4.36), (0, 4.38), (1.14, 4.36), (1.62, 4.02), (1.68, 3.92), (1.68, CA-.02)]
def arch(i):
    """The same share along her hangar's section."""
    L = [0]; [L.append(L[-1]+math.hypot(b[0]-a[0], b[1]-a[1])) for a, b in zip(ARCH, ARCH[1:])]; t = L[-1]*i/NA; k = min(len(L)-2, max(q for q in range(len(L)) if L[q] <= t+1e-9)); u = (t-L[k])/(L[k+1]-L[k]); return lerp(ARCH[k][0], ARCH[k+1][0], u), lerp(ARCH[k][1], ARCH[k+1][1], u)
FLARE = lin([(0.1, 1), (-.25, .985), (-.6, .93), (-1.0, .8), (-1.4, .64), (-1.8, .49), (-2.3, .34), (-2.9, .2), (-3.6, .09), (-4.3, .025), (-4.9, 0)])
def rj(x, g=0.0): return TUR-math.sqrt((5.66+g)**2-x*x)                                                # the line her turret parts from it on: a circle about its pivot, so that it can turn


def hangar(out):
    A = P('Hangar'); out.append(A); R = []
    for t in (0, .12, .3, .5, .7, .88): R.append([(*drum(i), lerp(rj(drum(i)[0], .03), .1, t)) for i in range(NA+1)])
    for z in (.1, -.25, -.6, -.8, -1.0, -1.2, -1.4, -1.6, -1.8, -2.05, -2.3, -2.6, -2.9, -3.25, -3.6, -3.95, -4.3, -4.9, -7.0, -9.4, -11.85): k = FLARE(z); R.append([(lerp(arch(i)[0], drum(i)[0], k), lerp(arch(i)[1], drum(i)[1], k), z) for i in range(NA+1)])
    V = [v for r in R for v in r]; m = NA+1; A.add(V, [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(len(R)-1) for j in range(NA)], 'grey')
    # the drum's mouth, black within; the lip round it
    e = R[0]; A.add([(x*.99, DY+(y-DY)*.99, z-.02) for x, y, z in e]+[(0, DY, rj(0)-.02)], [(j+1, j, m) for j in range(NA)], 'black'); A.tube([(x*1.002, DY+(y-DY)*1.002, z-.03) for x, y, z in e], .022, 6, 'grey')
    # the plates of its sides, lapped
    for a in (.55, .8, 1.05, 1.3, 1.6, 2.0): [A.tube([(s*DR*1.001*math.sin(a+A0*.3), DY-DR*1.001*math.cos(a+A0*.3), z) for z in (4.6, 2.5, .3)], .011, 4, 'grey') for s in (1, -1)]
    for z in (3.0,): A.tube([(x*1.001, DY+(y-DY)*1.001, z) for x, y in [drum(i) for i in range(NA+1)]], .011, 4, 'grey')
    # her hangar's round after end: upright to its springing, then a dome, its door the whole of it
    zc = -11.85; rz = 1.66; n = 40; rows = []
    for k, (v, f) in enumerate([(CA-.02, 1), (3.3, 1)]+[(3.3+1.53*math.sin(t), math.cos(t)**.86) for t in [pi/2*i/12 for i in range(1, 13)]]): rows.append([(1.66*f*math.cos(a), v, zc-rz*f*math.sin(a)) for a in [pi*i/n for i in range(n+1)]])
    A.add([v for r in rows for v in r], [(i*(n+1)+j, (i+1)*(n+1)+j, (i+1)*(n+1)+j+1, i*(n+1)+j+1) for i in range(len(rows)-1) for j in range(n)], 'grey')
    A.add([(1.68, CA, zc), (1.68, 3.92, zc), (1.62, 4.02, zc), (1.14, 4.36, zc), (-1.14, 4.36, zc), (-1.62, 4.02, zc), (-1.68, 3.92, zc), (-1.68, CA, zc)], [tuple(range(7, -1, -1))], 'grey')
    A.tube([(x, y, zc-.02) for x, y in [(1.7, CA), (1.7, 3.92), (1.62, 4.05), (1.14, 4.38)]], .03, 6, 'grey'); A.tube([(-x, y, zc-.02) for x, y in [(1.7, CA), (1.7, 3.92), (1.62, 4.05), (1.14, 4.38)]], .03, 6, 'grey')
    for v in (2.95, 3.3): A.tube([(1.675*math.cos(a), v, zc-(rz+.012)*math.sin(a)) for a in [pi*i/n for i in range(n+1)]], .016, 5, 'grey')
    A.tube([(0, 3.3+1.535*math.sin(t), zc-(rz+.01)*math.cos(t)**.86) for t in [pi/2*i/12 for i in range(12)]], .014, 5, 'grey')
    for s in (1, -1):
        for v in (2.95, 3.55): A.box(.16, .2, .3, s*1.72, v, zc-.1, .03, 'grey'); A.cyl(.05, .34, s*1.78, v, zc-.1, 'y', 12, .01, 'grey')                          # its hinges and its clips
        for a in (.45, .9, 1.35): x, z = s*1.7*math.cos(a), zc-1.7*math.sin(a); A.push(T(x, 3.1, z) @ RY(math.atan2(s*math.cos(a)/1.7, -math.sin(a)/1.7))); A.box(.1, .26, .07, 0, 0, .02, .015, 'grey'); A.lathe([(.05, 0), (.05, .08), (0, .1)], 0, .04, .05, 'z', 10, 'dark'); A.pop()
        # the sloped cheeks on her hangar's sides, and the plates' laps
        A.add([(s*1.685, 3.55, -9.5), (s*1.79, 3.5, -5.2), (s*1.685, 3.32, -5.15), (s*1.685, 3.66, -5.2)], [(0, 1, 2), (0, 3, 1)] if s < 0 else [(0, 2, 1), (0, 1, 3)], 'grey'); [A.tube([(s*1.685, v, z) for v in (CA, 3.9)], .01, 4, 'grey') for z in (-6.6, -8.4, -10.9)]
    # the steps up her hangar's side to the deck on it, hollow in the plate, and the pair of curved rails over them
    for s in (1, -1):
        for v in (2.86, 3.12, 3.38, 3.64): A.cube(.02, .11, .3, s*1.683, v, -9.56, 'black'); A.tube([(s*1.695, v-.055, -9.4), (s*1.695, v+.055, -9.4), (s*1.695, v+.055, -9.72), (s*1.695, v-.055, -9.72)], .012, 5, 'grey', closed=True)
        A.box(.34, .035, .5, s*1.56, 4.0, -9.75, .01, 'dark')
        for z in (-9.45, -10.05): A.tube([(s*1.66, 4.0, z), (s*1.5, 4.5, z), (s*1.18, 5.0, z), (s*1.12, 5.35, z), (s*1.0, 5.5, z), (s*.9, 5.3, z), (s*.9, GD, z)], .018, 6, 'rail')
        for v, x in ((4.3, 1.58), (4.6, 1.44), (4.86, 1.28)): A.rod((s*x, v, -9.45), (s*x, v, -10.05), .014, 6, 'rail')


DKH = [(1.1, -2.9), (1.1, -10.2), (1.0, -10.85), (.72, -11.3), (.34, -11.55)]
PLT = [(1.06, -2.66), (1.04, -4.94), (1.2, -5.0), (1.2, -10.25), (1.08, -11.0), (.76, -11.5), (.36, -11.78)]
def gun_deck(out):
    """The deck on her hangar's roof that her machine guns stand on, its rails, the mushroom of its after end."""
    A = P('Gun_Deck'); out.append(A); A.prism(mirror(DKH), 4.2, GD-.05, 'grey', bottom=False, top=False); deck_plate(A, mirror(PLT), GD, .06, mat='deck')
    lines_on(A, [(1.1, -4.9), (1.1, -9.15)], GD, h=1.02, every=.95); lines_on(A, [(-1.1, -4.9), (-1.1, -9.15)], GD, h=1.02, every=.95); lines_on(A, [(.95, -10.75), (.68, -11.3), (.3, -11.6), (-.3, -11.6), (-.68, -11.3), (-.95, -10.75)], GD, h=.72, every=.7)
    A.lathe([(.3, 0), (.3, .05), (.22, .1), (.22, .18), (.34, .22), (.33, .3), (.2, .4), (0, .44)], 0, GD, -11.05, 'y', 28, 'grey')
    for s in (1, -1):
        for z in (-5.6, -7.0, -8.4, -10.0): A.tube([(s*1.105, 4.36, z), (s*1.105, GD-.07, z)], .016, 5, 'grey')
        A.locker(s*.78, GD, -7.0, .34, .42, .8, pi/2, 'grey')                                    # ready ammunition
    A.lathe([(.34, 0), (.34, .05), (.28, .09), (.24, .15), (0, .2)], 0, GD, -6.95, 'y', 28, 'grey'); A.handwheel(.13, 0, GD+.28, -6.95, ax='y', mat='dark')
    for z in MG: A.lathe([(.48, 0), (.48, .03), (0, .03)], 0, GD, z, 'y', 32, 'grey')


# ---- her bridge -----------------------------------------------------------------------------------------------------------------------------------------
NOSE = [(0, 1.0), (.3, .97), (.58, .86), (.82, .65), (.98, .36), (1.07, .02), (1.13, -.35), (1.15, -.7), (1.15, -1.5), (1.13, -2.7), (1.11, -4.0), (1.08, -4.95)]
HEAD = sm([(-4.95, 4.86), (-4.81, 4.9), (-4.15, 5.2), (-3.61, 5.6), (-3.19, 6.1), (-2.85, 6.63), (-2.53, 7.16), (-2.23, 7.64), (-1.93, 8.05), (-1.51, 8.34), (-.94, 8.45), (-.5, 8.42), (0, 8.43), (.35, 8.5), (.65, 8.55), (1.0, 8.55)])
FOOT = lin([(1.62, 6.1), (.2, 6.1), (-.4, 6.0), (-1.2, 5.3), (-2.0, 4.6), (-5.0, 4.3)])
def fair(s, t):
    """A place along her bridge's plating from its nose to the end of its wing."""
    L = [0]; [L.append(L[-1]+math.hypot(b[0]-a[0], b[1]-a[1])) for a, b in zip(NOSE, NOSE[1:])]; t *= L[-1]; k = min(len(L)-2, max(q for q in range(len(L)) if L[q] <= t+1e-9)); u = (t-L[k])/(L[k+1]-L[k]); return s*lerp(NOSE[k][0], NOSE[k+1][0], u), lerp(NOSE[k][1], NOSE[k+1][1], u)


def bridge(out):
    A = P('Bridge'); out.append(A); n = 46; Y = 14; ts = [i/n for i in range(n+1)]; path = [fair(-1, t) for t in reversed(ts)]+[fair(1, t) for t in ts[1:]]; m = len(path)
    nor = []
    for i, (x, z) in enumerate(path): a, b = path[max(0, i-1)], path[min(m-1, i+1)]; l = math.hypot(b[0]-a[0], b[1]-a[1]); nor.append((-(b[1]-a[1])/l*1, (b[0]-a[0])/l))
    sg = 1 if nor[m//2][1] > 0 else -1; nor = [(sg*a, sg*b) for a, b in nor]; O = []; I = []
    for (x, z), (a, b) in zip(path, nor):
        lo, hi = FOOT(z), HEAD(z); O.append([(x, lerp(lo, hi, j/Y), z) for j in range(Y+1)]); I.append([(x-a*.055, lerp(lo, hi, j/Y), z-b*.055) for j in range(Y+1)])
    V = [v for c in O for v in c]+[v for c in I for v in c]; w = Y+1; q = m*w; G = []
    for i in range(m-1):
        for j in range(Y): a = i*w+j; G += [(a, a+w, a+w+1, a+1), (q+a+1, q+a+w+1, q+a+w, q+a)]
    A.add(V, G, 'grey'); A.tube([((a[0]+b[0])/2, a[1], (a[2]+b[2])/2) for a, b in zip([c[-1] for c in O], [c[-1] for c in I])], .05, 8, 'grey')                       # a round capping all along its head
    inside = [fair(1, t) for t in ts if fair(1, t)[1] > -2.68]; fl = [(x-.05, z-.02) for x, z in reversed(inside) if x > .02]; fl = [(fl[0][0], -2.69)]+fl; o = mirror(fl)
    A.prism(o, BD-.07, BD, 'deck')                                                                          # her bridge's deck
    # what is under it: the conning tower's after bulkhead and its door, its ports
    A.box(2.16, BD-.05-4.4, .06, 0, (BD-.05+4.4)/2, -2.72, .01, 'grey'); A.door(0, GD+.12, -2.75, 'z-', .6, 1.5); A.beam((-1.08, BD-.05, -2.74), (1.08, BD-.05, -2.74), .09, .12, 'grey')
    A.port(-.72, GD+1.3, -2.75, 'z-', .11)
    for s in (1, -1): [A.beam((s*x, GD, -2.79), (s*x, BD-.1, -2.79), .035, .05, 'grey') for x in (.42, 1.0)]
    # the frames up the inside of her plating, a rail for their hands, the rods over the after opening
    for i in range(4, m-4, 5):
        (x, z), (a, b) = path[i], nor[i]
        if z > -2.5: A.beam((x-a*.09, BD, z-b*.09), (x-a*.07, HEAD(z)-.05, z-b*.07), .035, .07, 'grey'); [A.box(.05, .05, .05, x-a*.1, BD+h, z-b*.1, .01, 'grey') for h in (.95,)]
    A.tube([(x-a*.15, BD+.95, z-b*.15) for (x, z), (a, b) in zip(path, nor) if z > -2.3], .016, 6, 'rail')
    A.tube([(-1.07, BD+.03, -2.66), (-1.07, BD+.95, -2.62), (-.42, BD+.95, -2.66), (-.42, BD, -2.66)], .018, 6, 'rail'); A.tube([(1.07, BD+.95, -2.62), (.42, BD+.95, -2.66), (.42, BD, -2.66)], .018, 6, 'rail'); [A.tube([(s*1.06, BD+.5, -2.66), (s*.42, BD+.5, -2.66)], .013, 5, 'rail') for s in (1, -1)]
    A.rungs(.72, GD+.25, BD-.1, -2.76, 'z-', .34, .3, .14)
    # what a captain has round him: his compass and its repeater, voice pipes, telegraph, chart shelf under its hood, glasses on their stands, the hatch down
    A.lathe([(.24, 0), (.24, .04), (.15, .08), (.13, .7), (.2, .78), (.21, .96), (.17, 1.06), (.08, 1.12), (0, 1.13)], 0, BD, .3, 'y', 26, 'grey'); A.cyl(.15, .03, 0, BD+1.02, .21, 'z', 20, .006, 'glass'); [A.lathe([(.07, -.08), (.095, 0), (.07, .08), (0, .09)], s*.27, BD+.9, .3, 'y', 14, 'dark') for s in (1, -1)]; [A.beam((s*.14, BD+.9, .3), (s*.25, BD+.9, .3), .04, .03, 'grey') for s in (1, -1)]
    for s in (1, -1):
        x = s*.62; A.lathe([(.16, 0), (.16, .03), (.07, .06), (.06, .98), (.1, 1.02), (.1, 1.06), (0, 1.07)], x, BD, -.02, 'y', 18, 'grey'); A.push(T(x, BD+1.15, .01) @ RX(-.15)); [A.lathe([(.035, -.16), (.045, -.1), (.045, .05), (.062, .1), (.062, .19), (0, .19)], e*.06, 0, 0, 'z', 14, 'dark') for e in (1, -1)]; A.box(.14, .05, .1, 0, 0, -.02, .01, 'grey'); A.pop()
        for z, h in ((-.5, 1.12), (-.66, 1.05), (-.82, 1.12)): A.tube([(s*.98, BD, z), (s*.98, BD+h-.12, z), (s*.93, BD+h, z), (s*.84, BD+h+.03, z)], .03, 8, 'grey'); A.lathe([(.032, 0), (.07, .09), (.075, .1), (.04, .03), (0, .02)], s*.85, BD+h+.03, z, 'x' if s < 0 else '-x', 14, 'brass' if False else 'dark')
        A.box(.16, .3, .36, s*.99, BD+.75, -1.6, .025, 'grey'); A.cube(.02, .2, .26, s*.905, BD+.77, -1.6, 'glass'); A.box(.14, .22, .2, s*.99, BD+1.1, -1.15, .02, 'grey'); A.tube([(s*1.0, BD+.63, -1.6), (s*1.02, BD+.3, -1.55), (s*1.02, BD, -1.55)], .012, 5, 'grey')
        A.box(.42, .05, .9, s*.83, BD+.42, -2.05, .015, 'wood'); [A.beam((s*.83, BD, z), (s*.83, BD+.4, z), .05, .05, 'grey') for z in (-1.75, -2.35)]                       # a seat each side for her lookouts
    A.lathe([(.11, 0), (.11, .03), (.06, .06), (.06, .78), (.17, .84), (.17, 1.04), (.15, 1.07), (0, 1.07)], -.42, BD, -.62, 'y', 22, 'grey'); A.cyl(.14, .02, -.42, BD+1.075, -.62, 'y', 20, .004, 'glass'); A.tube([(-.42, BD+.98, -.62), (-.2, BD+1.06, -.62)], .014, 5, 'dark')
    A.box(.56, .06, .44, .36, BD+.98, .46, .015, 'grey'); A.box(.58, .24, .05, .36, BD+1.13, .68, .015, 'grey'); A.box(.6, .03, .3, .36, BD+1.26, .54, .01, 'grey')
    A.lathe([(.27, 0), (.27, .09), (.23, .13), (0, .13)], .47, BD, -1.22, 'y', 28, 'grey'); A.handwheel(.1, .47, BD+.2, -1.22, ax='y', mat='dark'); A.lathe([(.2, 0), (.2, .05), (.155, .09), (.155, .62), (.17, .66), (.13, .68), (0, .68)], 0, BD, -1.25, 'y', 22, 'grey')
    # her mast over it all: the long thin tube in both pictures, and the short one on the deck abaft
    A.lathe([(.15, 0), (.15, .5), (.1, .56), (.085, 1.5), (.07, 1.56), (.055, 3.2), (.035, 3.3), (.03, 4.47), (0, 4.49)], 0, BD, -1.94, 'y', 18, 'grey'); [A.ring(.09, .02, 0, BD+h, -1.94, 'y', 18, 5, 'grey') for h in (1.0, 1.45)]
    A.lathe([(.06, 0), (.05, .3), (.03, .36), (.022, 1.9), (0, 1.92)], .42, GD+1.0, -4.3, 'y', 10, 'grey'); A.beam((.42, GD, -4.3), (.42, GD+1.05, -4.3), .06, .06, 'grey')
    # outside: seams, the plate's lap, steps up to it
    for i in range(3, m-3, 8):
        (x, z), (a, b) = path[i], nor[i]
        if z > -2.6: A.tube([(x+a*.004, max(6.5 if z > -.2 else FOOT(z)+.2, FOOT(z)), z+b*.004), (x+a*.004, HEAD(z)-.05, z+b*.004)], .009, 4, 'grey')
    A.tube([(x+a*.004, 7.4, z+b*.004) for (x, z), (a, b) in zip(path, nor) if HEAD(z) > 7.5], .009, 4, 'grey')
    for s in (1, -1): [A.tube([(s*1.14, v-.03, -1.5), (s*1.26, v, -1.5), (s*1.26, v, -1.85), (s*1.14, v-.03, -1.85)], .014, 5, 'rail') for v in (6.1, 6.4, 6.7, 7.0, 7.3, 7.6, 7.9)]; A.push(T(s*1.17, 7.75, -.75) @ RY(s*pi/2)); A.lathe([(.1, 0), (.12, .05), (.12, .16), (.09, .2), (0, .2)], 0, 0, 0, 'z', 16, 'grey'); A.cyl(.085, .02, 0, 0, .2, 'z', 16, .004, 'glass'); A.box(.3, .02, .2, 0, .15, .1, .005, 'grey'); A.pop()


def rangefinder(out):
    """The step of plate before her bridge, and the long shut house of her five-metre rangefinder across it, a row of eyes along its face."""
    A = P('Rangefinder'); out.append(A)
    A.prism(mirror([(1.02, -.6), (1.02, 2.6), (.92, 3.7), (.55, 4.45), (.2, 4.72)]), 5.9, 6.34, 'grey', bottom=False); A.tube([(x, 6.34, z) for x, z in mirror([(1.02, -.3), (1.02, 2.6), (.92, 3.7), (.55, 4.45), (.2, 4.72)])], .03, 6, 'grey')
    for s in (1, -1): A.loft([[(s*.95, 6.32, 2.0), (s*.95, 6.32, 3.5), (s*1.0, 5.9, 3.45), (s*1.0, 5.9, 2.05)], [(s*1.5, 5.9, 2.35), (s*1.5, 5.9, 3.2), (s*1.3, 5.7, 3.2), (s*1.3, 5.7, 2.4)], [(s*1.97, 5.38, 2.72), (s*1.97, 5.38, 2.98), (s*1.93, 5.36, 2.98), (s*1.93, 5.36, 2.72)]][::s], 'grey')        # the two webs under it down the drum's shoulders
    hl = 2.42; zc = 3.22; y0, y1 = 6.44, 6.94; n = 28
    def half(x): return .16+.42*max(0, 1-(x/hl)**2)**.8
    o = [(x, zc+half(x)) for x in [lerp(hl, -hl, i/n) for i in range(n+1)]]+[(x, zc-half(x)) for x in [lerp(-hl, hl, i/n) for i in range(n+1)]]
    r = lambda k, v, c=zc: [(x*(1 if k > .99 else 1-(1-k)*.25), v, c+(z-c)*k) for x, z in o]; A.loft([r(.9, y0-.02), r(1, y0+.03), r(1, y1-.02), r(.93, y1+.03), r(.55, y1+.085), r(.02, y1+.1)], 'grey')
    A.tube(r(1.0, y1-.02), .016, 5, 'grey', closed=True); A.tube(r(1.0, y0+.03), .014, 5, 'grey', closed=True)
    for x, a in ((-2.02, .105), (-1.12, .1), (-.45, .1), (0, .1), (.45, .1), (1.12, .1), (2.02, .105)):
        d = .02; yaw = math.atan2(-(half(x+d)-half(x-d)), 2*d); A.push(T(x, (y0+y1)/2, zc+half(x)) @ RY(-math.atan((half(x+d)-half(x-d))/(2*d)))); A.ring(a, .018, 0, 0, .006, 'z', 22, 6, 'grey'); A.cyl(a*.97, .012, 0, 0, .004, 'z', 22, .002, 'black'); A.cyl(a*.8, .008, 0, 0, .01, 'z', 20, .002, 'glass'); A.pop()
    for s in (1, -1): A.box(.06, .36, .24, s*(hl+.01), (y0+y1)/2, zc, .02, 'grey'); [A.bolt(s*(hl+.04), (y0+y1)/2+v, zc+w, .016, ax='x') for v in (-.14, .14) for w in (-.08, .08)]; A.tube([(s*1.6, y1+.06, zc-.1), (s*1.6, y1+.16, zc-.1), (s*1.6, y1+.16, zc+.16), (s*1.6, y1+.06, zc+.16)], .012, 5, 'rail')
    A.lathe([(.55, 6.3), (.55, 6.4), (.42, 6.46), (0, 6.46)], 0, 0, zc, 'y', 32, 'grey'); A.lathe([(.16, 0), (.16, .07), (.1, .1), (0, .11)], 0, y1+.08, zc, 'y', 18, 'grey')


# ---- her guns ---------------------------------------------------------------------------------------------------------------------------------------------
def turret203c(b, g):
    """The cruiser submarine's 203 mm twin: a shut drum lying along her, its nose round, the two long guns out of deep slots in it, a tampion door at
    each muzzle. Its seat is on her casing, under the middle of it; its after end is a circle about that, so it turns clear of the drum behind."""
    dy = DY-CA; n = 96; fl = .03; a0 = math.acos((dy-fl)/DR); L = 14.1-TUR; zs = 11.6-TUR; GX = 1.05; GY = 4.36-CA; SX, SU, SD = .37, .92, .4                              # the slots: half breadth, up and down from the bore
    def prof(z): t = max(0, (z-zs)/(L-zs)); return DR*max(0, 1-t**2.7)**(1/2.35)
    Z = [None]+[lerp(-4.4, zs, i/9) for i in range(1, 10)]+[zs+(L-zs)*(1-math.cos(pi/2*i/22))**.72 if False else zs+(L-zs)*math.sin(pi/2*i/26) for i in range(1, 27)]; m = n+1; V = []
    for z in Z:
        q = a0 if z is None else math.acos(min(1, (dy-fl)/max(1e-6, prof(z)))) if prof(z) > dy-fl else 0
        for i in range(m):
            a = lerp(q, 2*pi-q, i/n)
            if z is None: x = -DR*math.sin(a); V.append((x, dy-DR*math.cos(a), -math.sqrt(5.66**2-x*x))); continue
            r = prof(z); y = dy-r*math.cos(a); V.append((-r*math.sin(a), max(fl, y), z))
    # the slots: the corners of the plating near them drawn on to their edge, the cells within left out
    def edge(x, y, s): u, v = (x-s*GX)/SX, (y-GY)/(SU if y > GY else SD); return (abs(u)**3+abs(v)**3)**(1/3)
    first = 7; inn = {}
    for k in range(first*m, len(V)):
        x, y, z = V[k]
        for s in (1, -1):
            e = edge(x, y, s)
            if z > .8 and e < 1.0: inn[k] = s
    G = []; rim = {1: [], -1: []}
    for i in range(len(Z)-1):
        for j in range(n):
            q = (i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j)
            if all(k in inn for k in q) : continue
            G.append(q)
    W = list(V)
    for k, s in inn.items():                                                                     # a corner inside still used by a face outside: out to the edge, and on to the nose
        if any(k in q for q in ()): pass
    used = {k for q in G for k in q}
    for k in used & set(inn):
        s = inn[k]; x, y, z = V[k]; e = max(.05, edge(x, y, s)); nx, ny = s*GX+(x-s*GX)/e, GY+(y-GY)/e; r = math.hypot(nx, ny-dy); t = max(0, 1-min(1, r/DR)**2.35)**(1/2.7); W[k] = (nx, ny, zs+(L-zs)*t if r < DR else z)
    tidy(b, W, [q[::-1] for q in G], 'grey')
    def on(x, y): r = math.hypot(x, y-dy); return zs+(L-zs)*max(0, 1-min(1, r/DR)**2.35)**(1/2.7)
    for s in (1, -1):
        c = [(s*GX+SX*math.copysign(abs(math.cos(t))**(2/3), math.cos(t)), GY+(SU if math.sin(t) > 0 else SD)*math.copysign(abs(math.sin(t))**(2/3), math.sin(t))) for t in [2*pi*i/44 for i in range(44)]]
        b.tube([(x, y, on(x, y)) for x, y in c], .035, 7, 'grey', closed=True); R = [[(x, y, on(x, y)+.0) for x, y in c], [(x, y, .5) for x, y in c]]; b.loft(R, 'black', caps=False); b.add([(x, y, .5) for x, y in c], [tuple(range(44))], 'black')
    # its foot: a low ring on her casing under the drum; the after end's dark face
    b.lathe([(1.86, 0), (1.86, .06), (1.7, .1), (0, .1)], 0, -.02, 0, 'y', 56, 'grey'); e = V[:m]; b.add([(x*.985, dy+(y-dy)*.985, z+.03) for x, y, z in e]+[(0, dy, -5.62)], [(j, j+1, m) for j in range(n)], 'black'); b.tube([(x*1.002, dy+(y-dy)*1.002, z+.03) for x, y, z in e], .022, 6, 'grey')
    for i in range(len(Z)-1):
        q = [V[i*m], V[i*m+n], V[(i+1)*m+n], V[(i+1)*m]]
        if abs(q[0][0]) > 1e-3: tidy(b, q, [(0, 1, 2, 3)], 'grey')
    # seams of its plates, rivets, its hatch, lifting eyes, the sight's hoods
    for z in (-3.3, -.9, 1.0): b.tube([(-DR*1.001*math.sin(a), dy-DR*1.001*math.cos(a), z) for a in [lerp(a0, 2*pi-a0, i/40) for i in range(41)]], .011, 4, 'grey')
    for a in (.95, 1.35, 1.85, 2.45): [b.tube([(s*DR*1.001*math.sin(a), dy-DR*1.001*math.cos(a), z) for z in (-4.7, -1, zs-.1)], .011, 4, 'grey') for s in (1, -1)]
    for z in (-4.95, -3.42, -3.18, -1.02, -.78): [b.bolt(s*DR*math.sin(a), dy-DR*math.cos(a), z, .016, .012, 'x' if 1 < a < 2.1 else 'y') for s in (1, -1) for a in [1.02+i*.17 for i in range(12)] if .9 < a < 2.2 or a > 2.3]
    T_ = dy+DR
    b.lathe([(.46, -.03), (.46, .05), (.39, .09), (0, .11)], .0, T_, -2.2, 'y', 32, 'grey'); b.handwheel(.12, 0, T_+.16, -2.2, ax='y', mat='dark'); b.box(.16, .08, .2, 0, T_+.03, -2.72, .02, 'grey')
    for s in (1, -1):
        b.box(.3, .24, .42, s*.72, T_-.02, .3, .05, 'grey'); b.cube(.2, .11, .02, s*.72, T_+.02, .515, 'glass'); b.cube(.34, .025, .1, s*.72, T_+.1, .54, 'grey')
        for z in (-4.2, .9): b.tube([(s*.9, T_-.22, z-.1), (s*.93, T_-.02, z-.07), (s*.93, T_-.02, z+.07), (s*.9, T_-.22, z+.1)], .022, 6, 'grey')
        b.tube([(s*1.6, dy+1.75, -3.6), (s*1.68, dy+1.83, -3.6), (s*1.68, dy+1.83, 1.2), (s*1.6, dy+1.75, 1.2)], .016, 6, 'rail'); [b.rod((s*1.6, dy+1.72, z), (s*1.68, dy+1.83, z), .013, 5, 'rail') for z in (-2.0, -.4)]
        for v in (.5, .8, 1.1, 1.4, 1.7, 2.0, 2.3, 2.6, 2.9): a = math.acos(max(-1, min(1, (dy-v)/DR))); x = DR*math.sin(a); b.tube([(s*x, v, -1.9), (s*(x+.1), v+.01, -1.9), (s*(x+.1), v+.01, -2.25), (s*x, v, -2.25)], .013, 5, 'rail')
    # the guns
    TY, TZ = GY, .9; ML = 18.95-TUR-TZ
    for s in (1, -1):
        x = s*GX; g.lathe([(0, -.2), (.34, -.2), (.34, 1.7), (.31, 1.95), (.27, 2.05), (.25, 2.9), (.235, 3.0), (.185, ML-.5), (.185, ML-.34), (.19, ML-.26), (.205, ML-.2), (.205, ML-.02), (.19, ML), (.108, ML), (.1, ML-.5), (0, ML-.5)], x, TY, TZ, 'z', 30, 'grey')
        for z in (2.05, 3.0, 4.2): g.ring(.27 if z < 2.5 else .225 if z < 3.5 else .2, .018, x, TY, TZ+z, 'z', 26, 6, 'grey')
        # the tampion: a round door that swings clear on its arm beside the muzzle, the rod along the barrel that works it
        g.push(T(x, TY+.3, TZ+ML-.1) @ RX(-1.15)); g.lathe([(0, 0), (.2, 0), (.225, .03), (.225, .09), (.17, .13), (0, .14)], 0, .12, 0, 'z', 26, 'grey'); g.pop(); g.box(.13, .2, .16, x, TY+.25, TZ+ML-.14, .025, 'grey')
        g.tube([(x, TY+.3, TZ+2.1), (x, TY+.29, TZ+ML-.2)], .022, 7, 'grey'); [g.box(.07, .16, .07, x, TY+.24, TZ+z, .01, 'grey') for z in (2.3, 3.4, 4.5)]
    return TY, TZ


def hotchkiss(b, g):
    """A 13.2 mm Hotchkiss on the round stand it is fought from: its cradle, its box of rounds, its ring sight, the grips behind."""
    ty = 1.28; b.lathe([(.36, 0), (.36, .04), (.3, .07), (.215, .1), (.215, .78), (.26, .8), (.26, .86), (.2, .9), (.11, .95), (.11, 1.02), (0, 1.02)], ax='y', seg=30, mat='grey'); b.bolts(12, .31, 0, .04, 0, r=.015)
    for s in (1, -1): b.side([(-.12, .96), (.12, .96), (.07, ty+.09), (-.07, ty+.09)], .03, s*.13, mat='grey', c=.006); b.cyl(.045, .05, s*.16, ty, 0, 'x', 14, .008, 'dark')
    b.box(.3, .05, .24, 0, .99, 0, .01, 'grey')
    for s in (1, -1): b.tube([(s*.2, .84, -.05), (s*.34, .72, -.4), (s*.36, .98, -.66)], .022, 6, 'grey')
    b.tube([(-.36, .98, -.66), (-.2, .95, -.78), (.2, .95, -.78), (.36, .98, -.66)], .035, 7, 'dark')
    g.box(.13, .17, .72, 0, ty, -.18, .02, 'dark'); g.lathe([(0, 0), (.045, 0), (.05, .1), (.05, .5), (.032, .56), (.025, 1.12), (.042, 1.14), (.046, 1.26), (.034, 1.3), (.012, 1.3), (.012, 1.2), (0, 1.2)], 0, ty+.02, .17, 'z', 18, 'gun'); [g.ring(.052, .008, 0, ty+.02, .24+i*.055, 'z', 16, 5, 'gun') for i in range(8)]
    g.cyl(.022, .9, 0, ty-.055, .5, 'z', 12, .004, 'gun'); g.box(.1, .34, .2, 0, ty+.24, -.06, .02, 'dark'); g.tube([(.09, ty+.02, -.3), (.22, ty+.1, -.3), (.22, ty+.42, -.28)], .011, 5, 'dark')
    g.ring(.09, .008, .22, ty+.5, -.28, 'z', 20, 5, 'dark'); g.ring(.045, .006, .22, ty+.5, -.28, 'z', 14, 5, 'dark'); g.rod((.13, ty+.5, -.28), (.31, ty+.5, -.28), .005, 4, 'dark'); g.rod((.22, ty+.41, -.28), (.22, ty+.59, -.28), .005, 4, 'dark')
    for s in (1, -1): g.tube([(s*.03, ty, -.52), (s*.09, ty+.01, -.62), (s*.09, ty-.1, -.66)], .018, 6, 'dark')
    return ty, 0.0


KINDS = {'t203cs': (turret203c, 2), 'mg13c': (hotchkiss, 1)}
SEATS = [('t203cs', 'Turret', 0, CA, TUR, 0), ('mg13c', 'Hotchkiss_After', 0, GD+.03, MG[0], pi), ('mg13c', 'Hotchkiss_Forward', 0, GD+.03, MG[1], pi)]
SHEET = {'main': ['t203cs'], 'train': 1.5708, 'aa': [('mg13c', '13.2 mm Hotchkiss Mle 1929', 13, .2, 1500, 'aa13', (-.17, 1.48), ['The two 13.2 mm Hotchkiss on her hangar roof.'])]}
VIEWS = {'nose': ((-7, 3.3, 25), (0, 3.9, 13), 40), 'nosefront': ((1.5, 4.5, 27), (0, 4, 13), 40), 'noselow': ((6.5, 2.75, 19), (0, 3.4, 12.5), 50), 'nosetop': ((3, 12, 22), (0, 4, 12), 40), 'port': ((118, 16, 30), (0, -1, 2), 52), 'one': ((-52, 14, 62), (0, 0, 6), 50), 'two': ((-34, 17, -74), (0, -1, -22), 48), 'bridge': ((-10, 10.5, 9.5), (0, 6, .5), 44), 'bridgeaft': ((-7.5, 10.2, -12.5), (0, 5.8, -3.2), 46), 'inside': ((-1.9, 11.6, -5.6), (.1, 7.3, .2), 44), 'turret': ((-11, 7.5, 24), (0, 4, 10), 40),
         'bow': ((-16, 8, 66), (0, .5, 42), 40), 'stern': ((-18, 7, -66), (0, -1.5, -44), 40), 'under': ((-24, -11, 40), (0, -3, 18), 44), 'hangar': ((-8, 6.5, -19), (0, 3.6, -10), 42)}


def build():
    out = []; H = P('Hull'); H.solid = True; H.crease = 34; out.append(H); shell(H); keel(H); sides(out); deck(out); hangar(out); gun_deck(out); bridge(out); rangefinder(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203cs': 30})
