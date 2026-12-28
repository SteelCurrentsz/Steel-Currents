"""Steel Currents: Naval Battles. What the Type VII U-boats share: the skin of the boat, her planes, rudders and screws,
her casing deck with its slats and hatches, her tower's front and its bridge.

A Type VII is three shapes in one: a round pressure hull that is her own outside at either end, saddle tanks laid along it
amidships, and a light free-flooding casing stood on top, with a box keel under it all. `half(z, y)` gives the outline of
the lot at any station, so the shell is one closed piece. After the type's published plan and dimensions: 67.1 m over all,
6.2 m over her tanks, a pressure hull 4.7 m across, 4.74 m from her waterline to her keel. Metres: x to port, z ahead of her
middle, y up from her waterline."""
from common import *
from parts import rudder
from kriegsmarine import *
import kriegsmarine as km
from usn_battleship import side as half_side
from bismarck import scuttle_lid
from raiders import *

def run_(a, b, step): n = max(1, round(abs(b-a)/step)); return [lerp(a, b, i/n) for i in range(n+1)]


P.port_seg = 14; P.door_seg = 3
KEEL_Y = -4.74
_t = lambda rows: table(sorted(rows))
K_ = _t([(33.55, 1.75), (33.4, 1.35), (33.0, .75), (32.4, .05), (31.9, -.5), (30.9, -1.32), (30, -1.85), (28.5, -2.25), (24, -2.98), (14.6, -4.28), (9.5, -4.6), (6, KEEL_Y), (-17.9, KEEL_Y), (-19.4, -3.42), (-23.4, -2.72), (-29.2, -2.62), (-29.7, -1.45), (-31, -.92), (-33.45, -.62)])
YB = _t([(33.55, 1.75), (33.0, .75), (31.9, -.5), (30, -1.85), (24, -2.98), (17, -3.9), (12, -4.28), (-13, -4.28), (-17, -3.85), (-20, -3.15), (-23.5, -2.38), (-27, -1.72), (-29.7, -1.2), (-31, -.92), (-33.45, -.62)])
D_ = _t([(33.55, 2.05), (33.3, 2.24), (32.8, 2.32), (31.5, 2.32), (24, 2.06), (14, 1.86), (4, 1.72), (-8, 1.6), (-15, 1.42), (-22, 1.16), (-28, .85), (-32, .62), (-33.45, .52)])
DW = _t([(33.55, .05), (33.3, .13), (33, .26), (32.6, .4), (31, .82), (28, 1.2), (24, 1.44), (18, 1.6), (8, 1.68), (-8, 1.62), (-15, 1.36), (-21, 1.02), (-27, .66), (-31, .43), (-32.4, .33), (-33.1, .22), (-33.45, .09)])
BW = _t([(33.55, .04), (33, .2), (32, .44), (30.5, .78), (28, 1.2), (25, 1.6), (21, 2.0), (16, 2.27), (10, 2.35), (-10, 2.35), (-15, 2.18), (-20, 1.8), (-24, 1.38), (-28, .92), (-31, .56), (-32.4, .38), (-33.1, .23), (-33.45, .09)])
HM = _t([(33.55, 1.9), (33, 1.4), (32, .7), (30, -.2), (26, -.85), (20, -1.45), (13, -1.93), (-13, -1.93), (-19, -1.3), (-25, -.7), (-30, -.25), (-33.45, -.05)])
FT_ = _t([(33.55, 1.95), (32, 1.5), (26, 1.1), (18, .8), (-14, .74), (-22, .5), (-28, .3), (-33.45, .2)])
TW = _t([(19.6, 1.5), (18.6, 1.98), (17, 2.3), (14, 2.66), (10, 2.9), (4, 3.06), (-2, 3.09), (-8, 2.98), (-13, 2.68), (-17, 2.26), (-19, 1.92), (-20.6, 1.4)])
UP = _t([(19.6, .15), (17.5, .75), (14, 1.12), (8, 1.33), (-8, 1.33), (-14, 1.1), (-18, .72), (-20.6, .15)])
LOW = _t([(19.6, .3), (17.5, 1.1), (13, 1.85), (6, 2.25), (-8, 2.25), (-14, 1.8), (-18, 1.0), (-20.6, .3)])
TY = -.6
ENDS = (33.55, -33.45)


def smax(a, b, k=.1): h = max(0, k-abs(a-b))/k; return max(a, b)+h*h*k*.25


def half(z, y):
    """Half-breadth of all of her at a station and a height, her deck's shoulder left square."""
    k, d = K_(z), D_(z)
    if y < k-1e-6 or y > d+1e-6: return 0.0
    yb, hm, B, ft = YB(z), HM(z), BW(z), FT_(z); fin = (.33 if z > -18.2 else .15) if k < yb-.02 else 0.0
    if y <= hm: s = min(1, max(0, (hm-y)/max(.01, hm-yb))); e = .5 if -14 < z < 12 else .62; b = B*(1-s**2.0)**e if y >= yb else 0.0
    else: t = min(1, (y-hm)/max(.01, ft-hm)) if y < ft else 1; w = DW(z)+.1; b = lerp(B, w, t) if y < ft else lerp(w, DW(z), (y-ft)/max(.01, d-ft)); r = 2.35*B/2.35+max(0, abs(z)-14)*.12; u = min(1, (y-hm)/r); b = max(b, B*math.sqrt(1-u*u)) if y < ft else b
    b = smax(b, fin, .12) if fin else b
    if -20.6 < z < 19.6:
        u = (y-TY)/(UP(z) if y > TY else LOW(z))
        if abs(u) < 1: x0 = min(1.5, TW(z)); b = smax(b, x0+(TW(z)-x0)*(1-abs(u)**2.3)**.5, .14)
    return b


class Lines:
    """What the kit asks of a ship's lines."""
    def half(s, z, v): return half(z, min(v, D_(z)))
    def deck(s, x, z): return D_(z)
    def edge(s, z): return DW(z)
    def keel(s, z): return K_(z)


L = Lines()
def U(x, z): return D_(z)
def on(z, y, sg=1, off=0.0):
    """A matrix standing on her side: its z square off her plating, its y up it."""
    e = .06; n = Vector((1, -(half(z, y+e)-half(z, y-e))/(2*e), -(half(z+e, y)-half(z-e, y))/(2*e))).normalized(); o = Vector((half(z, y), y, z))+n*off; u = (Vector((0, 1, 0))-n*n.y).normalized(); r = u.cross(n)
    if sg > 0: return Matrix(((r.x, u.x, n.x, o.x), (r.y, u.y, n.y, o.y), (r.z, u.z, n.z, o.z), (0, 0, 0, 1)))
    r = Vector((r.x, -r.y, -r.z)); return Matrix(((r.x, -u.x, -n.x, -o.x), (r.y, u.y, n.y, o.y), (r.z, u.z, n.z, o.z), (0, 0, 0, 1)))


def shell(H, plank):
    """Her skin in one piece: keel to deck in rows that keep to what they follow, station by station."""
    Z = [33.55, 33.5, 33.4, 33.25, 33.1, 32.9, 32.6, 32.3, 31.8, 31.2, 30.5, 29.7, 28.8]+run_(27.8, 20.2, .95)+run_(19.6, 16.0, .4)+run_(15.2, -14.4, .92)+run_(-15.2, -17.8, .45)+[-17.9, -18.3, -18.8, -19.4]+run_(-19.9, -20.9, .35)+run_(-21.6, -28.8, .8)+[-29.2, -29.45, -29.7, -30.2, -31.0, -31.8, -32.5, -33.0, -33.3, -33.45]; R = []
    for z in Z:
        k, d, yb, hm, ft = K_(z), D_(z), YB(z), HM(z), FT_(z); w = DW(z); r = min(.13, .45*w, .3*(d-ft)); q = []
        yb_ = max(yb, k); a = min(hm, TY-.02 if -20 < z < 19 else hm); a = max(a, yb_+.02); top = max(min(ft, d-r-.05), a+.05)
        q += [lerp(k, yb_, t) for t in (0, .35, .7)]+[lerp(yb_, a, (i/11)**1.7) for i in range(12)]
        m = lerp(a, top, .5) if not -20 < z < 19 else max(TY+.02, a+.01) if TY > a else lerp(a, top, .02)
        q += [lerp(a, m, i/4) for i in (1, 2, 3, 4)]+[lerp(m, top, 1-(1-i/13)**1.75) for i in range(1, 14)]+[lerp(top, d-r, i/5) for i in range(1, 6)]
        c = [(half(z, y) if i else (.33 if z > -18.2 else .15) if k < yb-.02 else min(.12, half(z, y+.05)), y) for i, y in enumerate(q)]; b = c[-1][0]
        c += [(b-r*(1-math.cos(t)), d-r+r*math.sin(t)) for t in (pi/8, pi/4, 3*pi/8, pi/2)]; w1 = plank(z); x = min(w1, c[-1][0]*.9) if w1 else c[-1][0]*.9; drop = .05 if w1 else 0; c += [(x, d), (x, d-drop), (0, d-drop)]; R.append([(x, y, z) for x, y in c])
    m = len(R[0]); n = len(R); V = [(sg*x, y, z) for sg in (1, -1) for c in R for x, y, z in c]; G = {'hull': [], 'slate': [], 'dark': []}
    for s, sg in enumerate((1, -1)):
        o = s*n*m
        for i in range(n-1):
            for j in range(m-1): a = (o+i*m+j, o+(i+1)*m+j, o+(i+1)*m+j+1, o+i*m+j+1); G['hull' if j < m-6 else 'slate' if j < m-2 else 'dark'].append(a if sg > 0 else a[::-1])
    for j in range(m-1): G['hull'].append((j, j+1, n*m+j+1, n*m+j)); e = (n-1)*m; G['hull'].append((n*m+e+j, n*m+e+j+1, e+j+1, e+j))
    for i in range(n-1): G['hull'].append((i*m, n*m+i*m, n*m+(i+1)*m, (i+1)*m))
    for k, g in G.items(): tidy(H, V, g, k)


def tidy(p, V, G, mat):
    """Faces with no area left out, corners on top of one another made one."""
    out = []; W = []; used = {}
    for f in G:
        q = []
        for i in f:
            c = tuple(round(a, 4) for a in V[i])
            if c not in used: used[c] = len(W); W.append(V[i])
            if not q or q[-1] != used[c]: q.append(used[c])
        if len(q) > 1 and q[0] == q[-1]: q.pop()
        if len(set(q)) > 2: out.append(tuple(q))
    p.add(W, out, mat)


def slots(F, sg, z0, z1, y, n, w=.34, h=.13):
    """A row of her limber holes: round-ended slots, dark, each in its rolled lip."""
    for z in [lerp(z0, z1, (i+.5)/n) for i in range(n)]:
        o = [(cu*(w/2-h/2)+h/2*math.cos(t), h/2*math.sin(t)) for cu, a in ((1, -pi/2), (-1, pi/2)) for t in [a+pi*k/5 for k in range(6)]]; v = y(z) if callable(y) else y
        with F.at(on(z, v, sg)): F.front([(a, b) for a, b in o], .012, .004, mat='black'); F.tube([(a, b, .008) for a, b in o], .012, 4, 'hull', closed=True)


def fittings(out, late):
    """What is on her side: her limber holes, the long slot over her tanks, the flood ports under them, her tubes' doors, her anchor."""
    F = P('Hull_Fittings'); F.crease = 40; out.append(F)
    for sg in (1, -1):
        slots(F, sg, 24.6, 8.0, lambda z: D_(z)-.62, 32); slots(F, sg, 20.6, 11.0, lambda z: D_(z)-.86, 18); [slots(F, sg, z+.2, z-.2, D_(z)-.45-.06*i, 1) for i, z in enumerate((27.2, 26.6, 26.0, 25.4))]; slots(F, sg, 1.9, -.9, lambda z: D_(z)-.26, 7); slots(F, sg, 1.9, -.9, lambda z: D_(z)-.44, 7)
        slots(F, sg, -14.4, -20.6, lambda z: D_(z)-.42, 14); slots(F, sg, -21.6, -24.4, lambda z: D_(z)-.36, 6); [slots(F, sg, a, 29.6, v, n, .17, .07) for v, a, n in ((.24, 32.0, 10), (.1, 32.0, 10), (-.92, 31.1, 6))]; [slots(F, sg, 25.4, 21.0, lambda z, v=v: K_(z)+v, 16, .2, .075) for v in (.22, .36, .5)]; [slots(F, sg, -24.0, -26.8, v, 11, .19, .075) for v in (-2.34, -2.2)]; slots(F, sg, -30.6, -31.1, -.55, 2, .19, .08)
        # the long slot between her casing and her tanks, the brackets across it
        zz = run_(12.2, -12.6, .62); y = lambda z: FT_(z)+.055
        for a, b in zip(zz, zz[1:]):
            q = [on(z, v, sg, .006).translation for z, v in ((a, y(a)-.055), (b, y(b)-.055), (b, y(b)+.05), (a, y(a)+.05))]; F.add([tuple(v) for v in q], [(0, 1, 2, 3) if sg > 0 else (3, 2, 1, 0)], 'black')
            with F.at(on(a, y(a), sg)): F.box(.035, .13, .05, 0, 0, .01, .008, 'hull')
        # the flood ports low on her tanks and their hinged doors, the vents on top of them
        for z0 in (7.4, -5.2):
            for k in range(4):
                with F.at(on(z0-k*.62, -2.0, sg)): F.box(.56, .2, .03, 0, 0, .012, .012, 'hull'); F.cube(.5, .025, .04, 0, -.1, .02, 'black'); [F.cyl(.018, .1, e, .1, .035, 'x', 8, .003, 'dark') for e in (-.18, .18)]
        for z in (6.4, 4.9, 3.5, -2.8, -4.2, -10.2, 10.6):
            with F.at(on(z, .52 if abs(z) < 8 else .38, sg)): o = [(.17*math.cos(t), .09*math.sin(t)-.02) for t in [pi*k/12 for k in range(13)]]; F.front(o, .012, .004, mat='black'); F.tube([(a, b, .006) for a, b in o], .012, 5, 'hull', closed=True)
        # her plating's seams and butts, the draught marks' plates, eyes for her crew's lines
        for v in (-1.55, -.75): F.tube([tuple(on(z, v, sg, .004).translation) for z in run_(26.5, -23.5, 1.1)], .011, 4, 'hull')
        for z in (28.6, 24.2, 20.0, -14.6, -21.4, -26.6): lo = max(YB(z)+.3, K_(z)+.3); F.tube([tuple(on(z, v, sg, .004).translation) for v in run_(lo, D_(z)-.2, .22)], .01, 4, 'hull')
        for z in run_(31.0, 27.2, 1.25): F.tube([tuple(on(z, v, sg, .004).translation) for v in run_(D_(z)-.35, -1.2, .25)], .008, 4, 'hull') if z < 30.4 else None
        # the shutters over her bow tubes, flush in her side
        for v in (-.5, -1.35):
            q = [tuple(on(z, v+dv*(1.0 if z < 30 else .8), sg, .005).translation) for z, dv in ((31.2, .22), (30.2, .29), (28.8, .29), (28.6, .2), (28.6, -.2), (28.8, -.29), (30.0, -.29), (30.8, -.2)) if K_(z) < v+dv-.02]; F.tube(q, .012, 5, 'dark', closed=True)
    # her anchor in its recess, starboard side only as she had it
    with F.at(on(27.55, D_(27.5)-.95, -1)):
        o = [(-.42, -.4), (.42, -.4), (.42, .28), (.26, .42), (-.26, .42), (-.42, .28)]; F.front(o, .016, .006, mat='dark'); F.tube([(a, b, .02) for a, b in o], .03, 6, 'hull', closed=True); F.box(.1, .6, .1, 0, .04, .1, .03, 'dark'); F.side([(.05, -.3), (.05, -.06), (.2, -.14), (.2, -.26)], .62, 0, mat='dark')
        for q in (-1, 1): F.beam((q*.26, -.2, .12), (q*.34, .16, .16), .09, .07, 'dark')
        F.lathe([(.1, 0), (.1, .1), (.05, .12), (0, .12)], 0, .32, .04, 'z', 14, 'hull')
    # the net cutter's teeth down her stem; her keel's ballast doors
    F.tube([(0, K_(z)-.004, z+.012) for z in (32.6, 32.2, 31.8, 31.2, 30.4, 29.4)], .035, 7, 'hull')
    for sg in (1, -1):
        for z in run_(3.4, -14.6, 2.0): F.box(.02, .18, 1.5, sg*.335, KEEL_Y+.2, z, .006, 'hull')


def tail(out):
    """Her after end: two screws on short shafts, a plane abaft each, a rudder abaft that, the frame that guards them; and her fore planes."""
    K = P('Keel'); K.crease = 38; out.append(K)
    for sg in (1, -1):
        A, B = Vector((sg*.96, -2.3, -21.6)), Vector((sg*.96, -2.57, -27.7)); u = (B-A).normalized(); at = lambda z: A+(B-A)*((z-A.z)/(B.z-A.z)); K.tube([A, B], .085, 14, 'hull'); K.tube([at(-21.6), at(-22.6), at(-23.8), at(-24.6)], [.3, .27, .2, .13] if False else .15, 14, 'hull')
        c = at(-26.9); K.tube([c-u*.42, c-u*.32, c+u*.32, c+u*.42], .16, 16, 'hull'); K.beam(tuple(c), (sg*.12, -2.5, -26.7), .09, .42, 'hull'); K.beam(tuple(c), (sg*half(-26.8, -1.5)*.9, -1.45, -26.8), .09, .42, 'hull')
        # the plane on its stock, balanced, thick in the middle
        with K.at(T(0, -2.5, -28.75)): plane(K, sg, .2, 2.02, [(.62, -.62), (.62, -.62), (.5, -.66), (.2, -.5)], .15)
        # the guard: a strut from the skeg's heel out under the screw, up to her tail
        K.tube([(sg*.14, -2.62, -25.2), (sg*.62, -3.36, -27.6), (sg*.9, -3.62, -28.5), (sg*.8, -3.4, -29.7)], .055, 8, 'hull') if False else None
        K.push(T(sg*.67, 0, 0)); rudder(K, [(-3.31, -30.0), (-2.6, -29.86), (-1.5, -29.74), (-1.22, -29.8)], [(-3.31, -31.2), (-2.4, -31.5), (-1.24, -31.36)], .2); K.lathe([(.075, -1.4), (.075, -.62)], 0, 0, -30.5, 'y', 12, 'hull'); K.pop()
        K.tube([(sg*.67, -3.36, -30.5), (sg*.5, -3.52, -29.2), (sg*.05, -3.72, -28.3)], .05, 8, 'hull')
        # her fore planes, and the bar that keeps a net off them
        with K.at(T(0, -2.02, 25.3)): plane(K, sg, half(25.3, -2.02)-.12, 2.62, [(1.02, -.98), (1.1, -1.02), (.95, -1.05), (.45, -.86)], .2)
        K.tube([tuple(on(28.2, -1.75, sg).translation), (sg*1.7, -1.92, 27.4), (sg*2.5, -2.0, 26.3), (sg*2.66, -2.02, 25.6)], .05, 8, 'hull')
    K.beam((0, -2.62, -28.3), (0, -3.76, -28.35), .16, .34, 'hull'); K.tube([(0, -2.72, -25.0), (0, -3.72, -27.7), (0, -3.78, -28.3), (0, -3.72, -28.8)], .06, 8, 'hull')
    K.lathe([(.3, 0), (.3, .5), (.27, .56), (0, .57)], 0, -.3, -33.2, '-z', 24, 'hull') if False else None


def plane(K, sg, x0, x1, ch, th):
    """A hydroplane: `ch` its chord (ahead, abaft its stock) at four stations out, its section a lens."""
    n = 9; R = []
    for i, (a, b) in enumerate(ch):
        x = lerp(x0, x1, (0, .45, .85, 1)[i]); t = th*(1, .95, .8, .3)[i]; c = []
        for k in range(2*n): q = k/n; s = q if q <= 1 else 2-q; z = lerp(a, b, s); w = t/2*(1-(abs(2*s-1))**2.2)*(1.15-.3*s); c.append((sg*x, w if q <= 1 else -w, z))
        R.append(c)
    K.loft(R if sg > 0 else [r[::-1] for r in R], 'hull')


def plank(z): return .87*DW(z) if -26.5 < z < 28.6 else 0
def casing(out, keep, late):
    """Her casing deck: slats along her with a gap between them, hatches let into them, bollards and cleats that fold into her deck."""
    D = P('Casing_Deck'); D.solid = True; out.append(D); zz = [28.4]+run_(26.6, -24.6, 1.7)+[-26.3]; p = .135
    for a, b in zip(zz, zz[1:]):
        n = int(max(plank(a), plank(b))/p)+1
        for i in range(-n, n+1):
            x = i*p; w = min(plank(a), plank(b))
            if abs(x)+.05 > w or any(q(x, (a+b)/2, (a-b)/2) for q in keep): continue
            y0, y1 = D_(a-.02), D_(b+.02); V = [(x+e, y, z) for z, y in ((a-.02, y0), (b+.02, y1)) for e, y in ((-.052, y-.045), (.052, y-.045), (.052, y+.004), (-.052, y+.004))]; D.add(V, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'deck')
    F = P('Casing_Fittings'); out.append(F); d = lambda x, z: D_(z)
    for z in (15.6, -11.9, -19.6): round_hatch(F, 0, d(0, z), z)
    for x, z, w, l in ((.0, 21.6, .8, 2.6), (0, 11.8, .7, 1.0), (.55, 18.4, .5, .8), (-.55, 6.9 if not late else 5.9, .5, .7), (.6, -9.0, .5, .8), (-.45, -14.6, .5, .8), (0, -16.8, .7, 1.6)): F.box(w, .02, l, x, d(x, z)+.012, z, .008, 'deck'); F.tube([(x+a*w/2, d(x, z)+.022, z+b*l/2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .01, 4, 'dark', closed=True); [F.tube([(x+e*w*.3, d(x, z)+.02, z-.07), (x+e*w*.3, d(x, z)+.05, z-.05), (x+e*w*.3, d(x, z)+.05, z+.05), (x+e*w*.3, d(x, z)+.02, z+.07)], .01, 4, 'dark') for e in (-1, 1)]
    for sg in (1, -1):
        for z in (29.4, 22.8, 12.9, -15.8, -23.4):
            x = DW(z)*.72; [F.lathe([(.1, 0), (.1, .03), (.07, .05), (.07, .24), (.105, .27), (.105, .32), (0, .335)], sg*x, d(x, z), z+e, 'y', 16, 'grey') for e in (-.24, .24)]; F.box(.26, .02, .8, sg*x, d(x, z)+.01, z, .008, 'grey')
        for z in (31.2, 25.4, 9.6, -13.0, -20.8, -27.8): x = DW(z)*.86; F.tube([(sg*x, d(x, z), z-.16), (sg*x, d(x, z)+.11, z-.12), (sg*x, d(x, z)+.11, z+.12), (sg*x, d(x, z), z+.16)], .024, 6, 'grey')
    # her capstan, the towing eye at her stem, the sound gear's head on her fore casing
    z = 25.0; F.lathe([(.3, 0), (.3, .04), (.2, .08), (.15, .22), (.15, .38), (.22, .46), (.22, .54), (0, .56)], 0, d(0, z), z, 'y', 24, 'grey'); [F.beam((.15*math.sin(t), d(0, z)+.2, z+.15*math.cos(t)), (.16*math.sin(t), d(0, z)+.4, z+.16*math.cos(t)), .03, .02, 'grey') for t in [2*pi*k/8 for k in range(8)]]
    z = 23.6; F.lathe([(.16, 0), (.16, .05), (.07, .09), (.07, .5), (0, .5)], .38, d(0, z), z, 'y', 16, 'grey'); F.box(.5, .15, .09, .38, d(0, z)+.56, z, .03, 'grey')
    F.beam((0, 2.2, 33.0), (0, 2.5, 32.9), .09, .34, 'grey'); F.ring(.07, .022, 0, 2.5, 33.0, 'x', 14, 6, 'grey')
    # the fin her stern light and ensign staff stand on; the towing fairleads
    F.side([(-28.2, d(0, -28.2)), (-26.6, d(0, -26.6)), (-27.9, d(0, -27.9)+.42), (-28.15, d(0, -28)+.42)], .07, 0, mat='grey'); F.lathe([(.06, 0), (.06, .05), (.045, .06), (.045, .15), (0, .17)], 0, d(0, -28)+.42, -28.02, 'y', 12, 'glass')
    for sg in (1, -1): F.tube([(sg*.2, d(0, -31.4), -31.6), (sg*.2, d(0, -31.4)+.12, -31.5), (sg*.2, d(0, -31.4)+.12, -31.2), (sg*.2, d(0, -31.4), -31.1)], .025, 6, 'grey')
    trestle(F, -22.6, 1)


def trestle(F, z, k):
    """The tripod her jumping wire comes down over."""
    d = D_(z); [F.rod((x, d, z+e), (0, d+1.1*k, z), .025, 7, 'grey') for x, e in ((-.45, .3), (.45, .3), (0, -.5))]; F.lathe([(.06, -.05), (.06, .05), (0, .07)], 0, d+1.1*k, z, 'y', 10, 'grey')


def round_hatch(F, x, y, z):
    F.lathe([(.46, 0), (.46, .06), (.42, .08), (.36, .15), (.2, .2), (0, .21)], x, y, z, 'y', 30, 'grey'); F.ring(.24, .016, x, y+.24, z, 'y', 22, 5, 'dark'); [F.rod((x, y+.24, z), (x+.24*math.sin(t), y+.24, z+.24*math.cos(t)), .012, 5, 'dark') for t in (0, 2*pi/3, 4*pi/3)]; F.lathe([(.04, .15), (.04, .26), (0, .27)], x, y, z, 'y', 10, 'dark'); [F.box(.08, .06, .2, x+e*.2, y+.1, z-.48, .02, 'grey') for e in (-1, 1)]; F.cyl(.025, .56, x, y+.12, z-.5, 'x', 8, .004, 'dark')


# ---- her tower --------------------------------------------------------------------------------------------------------------------
TF, TR_, TT, BF = 3.25, 1.12, 5.2, 3.72                                   # the middle of her tower's round front, its radius, the head of its plating, her bridge's floor
def front_(r, zb, n=16, k=1.0):
    """The port half of her tower's front: from (r, zb) forward and round to her centreline; `k` draws the nose out."""
    return ([(r, z) for z in run_(zb, TF, .25)[:-1]] if TF-zb > .3 else [(r, zb)])+[(r*math.cos(t), TF+r*k*math.sin(t)) for t in [pi/2*i/n for i in range(n+1)]]


def tower(out, late, aft, zb):
    """Her tower from her casing to her bridge's rail. `aft(x)`: the outline that shuts its lower part abaft `zb`, port half, from aft forward."""
    B = P('Bridge'); B.crease = 30; out.append(B); lo = aft+front_(TR_, zb); o = lo+[(-x, z) for x, z in lo[::-1] if x > 1e-6]
    B.prism(o, lambda x, z: D_(z)-.03, BF, 'grey', bottom=False, top=False)
    # her bridge: two skins with the slats her watch leant on inside, a rounded rail along its head
    f = front_(TR_, .62); O = half_all(front_(TR_+.006, .62)); I = half_all(front_(TR_-.085, .62)); head = lambda z: TT if z > .95 else lerp(TT-.55, TT, max(0, (z-.55)/.4)); n = len(O); V = [(x, y(z), z) for y in (lambda z: BF-.3, head) for x, z in O]+[(x, y(z), z) for y in (lambda z: BF-.05, head) for x, z in I]
    B.add(V, [(i, i+1, n+i+1, n+i) for i in range(n-1)]+[(2*n+i+1, 2*n+i, 3*n+i, 3*n+i+1) for i in range(n-1)]+[(n+i, n+i+1, 3*n+i+1, 3*n+i) for i in range(n-1)]+[(0, n, 3*n, 2*n), (2*n-1, n-1, 3*n-1, 4*n-1)], 'grey'); B.tube([(x, head(z), z) for x, z in O], .028, 7, 'grey')
    # the lip that throws the wind up over her watch's heads, the spray's under it
    lip(B, 1.5, TT-.02, .15, .1); lip(B, .9 if not late else .62, BF-.1, .36, -.02)
    J = half_all([(x-.0, z) for x, z in front_(TR_-.1, .75)]); L_ = [0]
    for a, b in zip(J, J[1:]): L_.append(L_[-1]+math.dist(a, b))
    m = int(L_[-1]/.15)
    for i in range(m+1):
        s = L_[-1]*i/m; k = max(q for q in range(len(L_)-1) if L_[q] <= s+1e-9); t = (s-L_[k])/max(1e-6, L_[k+1]-L_[k]); x, z = (lerp(a, b, t) for a, b in zip(J[k], J[k+1])); B.beam((x*.985, BF+.42, z), (x*.985, TT-.24, z), .05, .035, 'wood')
    for v in (BF+.62, TT-.4): B.tube([(x*.955, v, z-.0) for x, z in J], .014, 5, 'grey')
    # the floor: slats over a steel plate, the hatch to her tower to one side of it
    fl = [(TR_-.09, .3)]+front_(TR_-.09, .62)[1:]; deck_plate(B, fl+[(-x, z) for x, z in fl[::-1] if x > 1e-6], BF, .05, 'dark', edge=False)
    for i in range(-7, 8):
        x = i*.135; z1 = TF+math.sqrt(max(0, (TR_-.12)**2-x*x)); z0 = .3
        for a, b in (((z0, z1),) if not .13 < x < 1.07 else ((z0, 1.92), (2.9, z1))): B.box(.1, .03, b-a, x, BF+.018, (a+b)/2, .006, 'wood') if b-a > .1 else None
    round_hatch(B, .6, BF, 2.42)
    # the housings of her periscopes, the target sight's column between them, the compass, the voice pipes
    B.loft([[(x, y, z) for x, z in rrect(-.3*k, 1.8-.32*k, .3*k, 1.8+.32*k, .2*k, 4)] for k, y in ((1.12, BF), (1, BF+.12), (.82, BF+.95), (.62, BF+1.28), (.5, BF+1.32))], 'grey'); B.lathe([(.19, 0), (.19, .2), (.14, .24), (.14, .34), (0, .34)], 0, BF+1.3, 1.86, 'y', 20, 'grey'); B.lathe([(.24, 0), (.24, .5), (.19, .56), (.19, .74), (0, .74)], 0, BF, 3.05, 'y', 20, 'grey')
    B.lathe([(.16, 0), (.16, .05), (.09, .1), (.075, .92), (.13, .98), (.13, 1.06), (0, 1.06)], 0, BF, 3.78, 'y', 20, 'grey'); B.box(.44, .1, .12, 0, BF+1.14, 3.78, .03, 'dark'); [B.lathe([(.05, 0), (.05, .22), (.035, .24), (.035, .3), (0, .3)], q*.09, BF+1.22, 3.67, 'z', 12, 'dark') for q in (-1, 1)]; B.ring(.17, .014, 0, BF+1.0, 3.78, 'y', 20, 5, 'brass')
    B.lathe([(.12, 0), (.12, .6), (.17, .68), (.17, .8), (.1, .86), (0, .87)], -.55, BF, 3.45, 'y', 18, 'grey'); B.lathe([(.1, 0), (0, .02)], -.55, BF+.87, 3.45, 'y', 14, 'glass'); [B.tube([(x, BF, z), (x, BF+.78, z), (x*.96, BF+.9, z-.09), (x*.96, BF+.93, z-.16)], .032, 7, 'brass') for x, z in ((.62, 3.55), (.74, 3.35))]
    for q in (1, -1):
        B.box(.12, .3, .36, q*(TR_-.17), BF+.35, 1.3, .03, 'grey'); B.box(.1, .22, .22, q*(TR_-.17), BF+.32, 2.0, .025, 'dark'); B.tube([(q*(TR_-.11), BF+.55, 1.15), (q*(TR_-.2), BF+.55, 1.15), (q*(TR_-.2), BF+.55, 2.7), (q*(TR_-.11), BF+.55, 2.7)], .016, 6, 'dark')
        # outside: running lights in their screens, the horseshoe buoys, hand rails, rungs, the air trunk's louvres, washports
        z = 2.35; x = TR_; B.box(.2, .04, .4, q*(x+.12), BF+.34 if late else BF+.02, z, .012, 'grey'); v = BF+(.36 if late else .04); B.box(.17, .2, .05, q*(x+.1), v+.1, z-.16, .012, 'grey'); B.lathe([(.075, 0), (.075, .13), (.05, .17), (0, .18)], q*(x+.1), v, z, 'y', 14, 'glass'); [B.lathe([(.085, 0), (.085, .02)], q*(x+.1), v+e, z, 'y', 14, 'grey') for e in (0, .12)]
        B.push(T(q*(TR_+.03), 4.55, .98) @ RY(q*pi/2)); B.tube([(.13*math.sin(t)*(1.0), .2*math.cos(t)-.02, .035) for t in [lerp(-2.6, 2.6, k/16) for k in range(17)]], .055, 8, 'canvas'); B.beam((-.2, .05, .02), (.2, .05, .02), .03, .03, 'dark'); B.pop()
        for v in (2.35, 2.75, 3.15): B.tube([(q*TR_, v, zb+.05), (q*(TR_+.1), v, zb+.05), (q*(TR_+.1), v, zb+.5), (q*TR_, v, zb+.5)], .016, 6, 'dark')
        for v, a, b in ((2.62, 1.6, 3.3), (4.5, 1.7, 2.9)): B.tube([(q*TR_, v, a), (q*(TR_+.08), v, a+.03), (q*(TR_+.08), v, b-.03), (q*TR_, v, b)], .016, 6, 'dark')
        for k in range(5): B.push(T(q*(TR_+.005), 4.93-.075*k, 1.0) @ RY(q*pi/2)); B.box(.42, .04, .05, 0, 0, .012, .008, 'grey', RX(.5)); B.cube(.4, .02, .02, 0, -.035, .003, 'black'); B.pop()
        for z in (1.3, 2.0, 2.7): B.push(T(q*(TR_+.003), D_(z)+.14, z) @ RY(q*pi/2)); B.box(.32, .12, .012, 0, 0, .004, .004, 'black'); B.pop()
        for v in (D_(2)+.02,): B.tube([(x*1.01, v+.0, z) for x, z in (half_side(lo, q))], .03, 6, 'grey')
        B.tube([(q*(TR_+.012), v, 1.75) for v in run_(D_(1.7), BF-.15, .4)], .009, 4, 'grey')
        # the eyes of the watertight boxes and the siren on her front
    for v in (2.6, 4.45): o_ = half_all(front_(TR_+.004, 1.75)); B.tube([(x, v, z) for x, z in o_], .01, 4, 'grey')
    B.push(T(.42, 4.2, TF+math.sqrt(TR_**2-.42**2)) @ RY(.39)); B.lathe([(.11, -.02), (.11, .1), (.09, .13), (0, .08)], 0, 0, 0, 'z', 18, 'grey'); B.lathe([(.075, 0), (0, .01)], 0, 0, .1, 'z', 14, 'glass'); B.pop(); B.push(T(-.5, 4.3, TF+math.sqrt(TR_**2-.5**2)) @ RY(-.46)); B.lathe([(.07, -.02), (.05, .12), (.12, .22), (.11, .22), (.03, .12), (0, .12)], 0, 0, 0, 'z', 16, 'brass'); B.pop()
    # the magnetic compass's housing at her foot, forward
    z = TF+TR_; q = [(.5*math.cos(t), z-.35+.98*max(0, math.sin(t))) for t in [pi*k/16 for k in range(17)]]; B.loft([[(x*k, y, z-.35+(c-z+.35)*j) for x, c in q] for k, j, y in ((1.06, 1.03, D_(z)-.03), (1, 1, D_(z)+.1), (.98, .98, D_(z)+.34), (.86, .9, D_(z)+.52), (.55, .7, D_(z)+.63), (.12, .4, D_(z)+.66))], 'grey')
    return B


def half_all(h): return h+[(-x, z) for x, z in h[::-1] if x > 1e-6]
def lip(B, zb, y, w, up):
    """A deflector round her tower's front from `zb`: a curved blade run out `w`, its edge `up` over its root, dying into her sides aft."""
    o = half_all(front_(TR_, zb)); O = half_all(front_(TR_+w, zb)); n = len(o); k = lambda z: (lambda u: u*u*(3-2*u))(min(1, max(.0, (z-zb)/1.3)))+.03; R = []
    for s, r_ in ((0, -.16), (.55, -.05), (1, 0)): R.append([(lerp(a[0], b[0], s*k(a[1])), y+r_*k(a[1])*1.0+up*s*k(a[1]), lerp(a[1], b[1], s*k(a[1]))) for a, b in zip(o, O)])
    T_ = [[(x, v+.03, z) for x, v, z in r] for r in R]; T_[0] = [(a[0], y+up*.0+.03, a[1]) for a in o]; V = [v for r in R+T_[::-1] for v in r]; m = 6
    B.add(V, [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) if False else (i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1) for i in range(m-1) for j in range(n-1)], 'grey'); B.tube(R[2], .018, 6, 'grey')


def garten(B, z, r, y, low, z_front, n=22):
    """A round gun platform abaft her bridge on a flared skirt: `low` the outline it grows from (port half, aft end first) at `y`-1.0."""
    a = [(r*math.sin(t), z-r*math.cos(t)) for t in [lerp(0, pi*.5, i/n) for i in range(n+1)]]+[(r, z_front)]; L_ = [0]
    for p, q in zip(low, low[1:]): L_.append(L_[-1]+math.dist(p, q))
    def at(s): s *= L_[-1]; k = max(q for q in range(len(L_)-1) if L_[q] <= s+1e-9); t = (s-L_[k])/max(1e-6, L_[k+1]-L_[k]); return tuple(lerp(u, v, t) for u, v in zip(low[k], low[k+1]))
    A = [0]
    for p, q in zip(a, a[1:]): A.append(A[-1]+math.dist(p, q))
    lo = [at(s/A[-1]) for s in A]; rows = []
    for k, v in ((0, y-1.0), (.05, y-.78), (.24, y-.5), (.56, y-.26), (.88, y-.09), (1, y-.045)): h = [(lerp(p[0], q[0], k), lerp(p[1], q[1], k)) for p, q in zip(lo, a)]; rows.append([(x, v, c) for x, c in half_rev(h)])
    m = len(rows[0]); B.add([v for q in rows for v in q], [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(len(rows)-1) for j in range(m-1)], 'grey')
    for s in (1, -1): q = [(s*abs(c[-1][0]), c[-1][1], c[-1][2]) for c in rows]+[(s*(TR_-.04), y, z_front), (s*(TR_-.04), y-1.0, z_front)]; q = [p for i, p in enumerate(q) if i == 0 or math.dist(p, q[i-1]) > 1e-3]; B.add(q, [tuple(range(len(q)))[::s]], 'grey')
    return a


def half_rev(h): return [(-x, z) for x, z in h[::-1]]+[(x, z) for x, z in h if x > 1e-6]
def rails(B, o, y, h=1.02, mid=2, lean=.12, c=None, every=.72, closed=False):
    """Her platforms' railings: stout tube, posts leaning out."""
    cx, cz = c or (0, 0); f = lambda x, z, t: (x+(x-cx)*lean*t/max(.4, math.hypot(x-cx, z-cz)), y+h*t, z+(z-cz)*lean*t/max(.4, math.hypot(x-cx, z-cz)))
    for i in range(1, mid+1): B.tube([f(x, z, i/mid) for x, z in o], .024 if i == mid else .017, 7, 'grey', closed=closed)
    L_ = [0]
    for p, q in zip(o, o[1:]): L_.append(L_[-1]+math.dist(p, q))
    n = max(1, round(L_[-1]/every))
    for i in range(n+1): s = L_[-1]*i/n; k = max(q for q in range(len(L_)-1) if L_[q] <= s+1e-9); t = (s-L_[k])/max(1e-6, L_[k+1]-L_[k]); x, z = (lerp(u, v, t) for u, v in zip(o[k], o[k+1])); B.tube([f(x, z, 0), f(x, z, 1)], .02, 7, 'grey')


def grating(B, x0, x1, z0, z1, y, inside, p=.135):
    """Slats across a platform wherever `inside(x, z)`."""
    for i in range(round((x1-x0)/p)+1):
        x = x0+i*p; run = None; q = run_(z0, z1, .06)
        for z in q+[None]:
            ok = z is not None and inside(x, z)
            if ok and run is None: run = z
            if not ok and run is not None: b = last; B.box(.1, .03, abs(b-run), x, y+.018, (run+b)/2, .006, 'wood') if abs(b-run) > .12 else None; run = None
            last = z


def wires(out, late, za):
    """Her jumping wires, which were her aerials too: from her tower's head to her stem and, in a pair, to her stern; the ventilation mast's stays."""
    w = P('Rigging'); out.append(w)
    def span(a, b, sag, eggs):
        A_, B_ = Vector(a), Vector(b); f = lambda t: A_+(B_-A_)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([f(i/12) for i in range(13)], .009, 4, 'rail'); [w.lathe([(0, -.07), (.045, -.05), (.05, 0), (.045, .05), (0, .07)], *f(t), 'z', 9, 'dark') for t in eggs]
    d = lambda z: D_(z); span((0, TT+.02, TF+TR_+.1), (0, 2.55, 32.95), .28, (.05, .062, .074, .086, .93, .945)); [span((q*(TR_+.04), TT-.5, .95), (0, d(-22.6)+1.12, -22.6), .3, (.07, .08, .09, .1)) for q in (1, -1)]; span((0, d(-22.6)+1.12, -22.6), (0, d(-28)+.44, -27.95), .05, (.5,))


def gun88(b, g):
    """The 8.8 cm SK C/35 of the U-boats: a gun left out in the sea on a low conical stand, a curved shoulder rest for its layer
    either side, sights on both, a tampion's chain, no shield at all."""
    ty = .92
    b.lathe([(0, 0), (.62, 0), (.62, .05), (.55, .08), (.4, .3), (.34, .44), (.42, .48), (.42, .56), (0, .56)], ax='y', seg=36, mat='grey'); b.bolts(16, .57, 0, .05, 0, r=.022); [b.push(RY(pi/4*k)) or None for k in ()]
    for k in range(8): b.push(RY(pi/4*k)); b.side([(.3, .07), (.54, .07), (.36, .34), (.3, .34)], .024, 0, mat='grey'); b.pop()
    b.box(.72, .1, .62, 0, .6, 0, .03, 'grey')
    for q in (1, -1):
        b.side([(-.24, .62), (.24, .62), (.13, ty+.12), (-.13, ty+.12)], .06, q*.29, mat='grey', c=.01); b.lathe([(.12, 0), (.12, .05), (.08, .08), (0, .08)], q*.32, ty, 0, 'x' if q > 0 else '-x', 20, 'grey'); b.box(.16, .24, .26, q*.42, .74, .02, .03, 'grey'); b.handwheel(.17, q*.58, .78, .1, ax='x', mat='dark'); b.rod((q*.46, .78, .1), (q*.58, .78, .1), .02, 6, 'dark')
        b.tube([(q*.4, .66, -.16), (q*.62, .62, -.42), (q*.66, .78, -.72), (q*.62, 1.02, -.8), (q*.4, 1.14, -.8), (q*.3, 1.12, -.72)], .036, 8, 'grey'); b.tube([(q*.78, .98, -.86), (q*.66, 1.0, -.8), (q*.5, .98, -.78), (q*.36, 1.02, -.84)], .06, 8, 'canvas')
        b.tube([(q*.34, .62, .2), (q*.36, 1.08, .12), (q*.4, 1.24, .02)], .026, 6, 'grey'); b.lathe([(.045, 0), (.045, .3), (.06, .32), (.06, .4), (0, .4)], q*.42, 1.28, -.22, 'z', 12, 'dark'); b.box(.1, .14, .16, q*.42, 1.24, .04, .02, 'dark')
        b.plate(rrect(-.22, -.3, .22, .3, .06, 3), .035, m=T(q*.66, .06, -.25) @ RX(-pi/2), c=.006, mat='grey'); b.beam((q*.3, .07, -.1), (q*.6, .07, -.2), .05, .04, 'grey')
    g.box(.3, .26, .95, 0, ty-.02, -.1, .05, 'grey'); [g.cyl(.075, 1.25, 0, ty+v, .15, 'z', 18, .015, 'grey') for v in (.2, -.22)]; [g.box(.18, .5, .06, 0, ty, z, .02, 'grey') for z in (-.4, .34, .66)]
    g.lathe([(0, -.92), (.13, -.92), (.15, -.88), (.15, -.5), (.14, .3), (.125, .7), (.105, .78), (.082, 1.7), (.07, 2.52), (.085, 2.56), (.085, 2.64), (.046, 2.66), (.045, 2.4), (0, 2.4)], 0, ty, 0, 'z', 26, 'gun'); g.box(.26, .3, .22, 0, ty, -.86, .025, 'dark'); g.tube([(.13, ty, -.9), (.26, ty+.05, -.9), (.3, ty+.17, -.88)], .018, 6, 'dark'); g.lathe([(.022, 0), (.022, .02), (.03, .03), (0, .05)], 0, ty+.07, 2.5, 'y', 8, 'dark')
    return ty, 0.0


KINDS = {**km.KINDS, 's88u': (gun88, 1), 'm37u': (km.flak37s, 1)}
