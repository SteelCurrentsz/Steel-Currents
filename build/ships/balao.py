"""Steel Currents: Naval Battles. USS Balao (SS-285), the name boat of the largest class of
American submarines, as she came home from her patrols early in 1945: her fairwater cut down to
an open bridge between two round gun platforms, both periscope shears, the surface search set
abaft them and the air search mast on its own support, a short 5-inch on her casing forward and
an Oerlikon at each end of her bridge.

Her hull, her casing and her fairwater are off the Navy's booklet of general plans of USS Sand
Lance (SS-381) and the type sections of USS Clamagore (SS-343), sisters of hers; what was hers
alone is off her own photographs: Mare Island, 25 October 1944 (NH 98042 to 98046), Guam early
in 1945 (80-G-325532, -533, -538) and her fairwater ashore (NH 57880, 57881). Positions are
frames, feet of half-breadth and feet over her base line. Her signal lamp is the game's own
(shared/lampSeats.js), and so are her periscopes when they are up (scopemasts.js)."""
from common import *
from parts import rudder
import balao_lines as B_
from balao_lines import L, F, Z, ZX, XZ, y, fr, FT, NOSE, END, DECK, EDGE, PLANK, MEET, KEEL, CLOSE, STEM, side, foot, shoulder, casing, blunt, hull as hull_
import usn_cruiser as us
import guns as light

P.port_seg = 12; P.door_seg = 3
BD = y(29.35); CT = y(34.45); ST = y(47.3)                                              # her bridge deck, the head of her bridge's plating, the head of her shears
def MD(z): return y(DECK(XZ(z)))
def dk(f): return y(DECK(F(f)))


# ---- her guns ---------------------------------------------------------------------------------------------------------
def wet5(b, g):
    """The short 5-inch of the fleet boats, a gun left out in the sea: a drum of a stand, a plain cradle, no shield, a hood over the pointer's sight."""
    ty = 1.42
    b.lathe([(0, 0), (.98, 0), (.98, .07), (.88, .12), (.74, .16), (.68, .46), (.8, .54), (.8, .66), (0, .66)], ax='y', seg=32, mat='grey'); b.bolts(18, .92, 0, .08, 0, r=.026)
    for q in (-1, 1):
        b.side([(-.66, .6), (.5, .6), (.4, 1.0), (.2, ty+.2), (-.2, ty+.2), (-.5, 1.05)], .1, q*.44, mat='grey', c=.02); b.cyl(.17, .14, q*.52, ty, 0, 'x', 18, .015, 'grey')
        b.box(.3, .42, .46, q*.74, .94, .08, .05, 'grey'); b.handwheel(.2, q*.95, 1.08, .28, ax='z', mat='dark'); b.lathe([(.2, 0), (.2, .05), (0, .07)], q*1.08, .84, -.62, 'y', 16, 'dark'); b.tube([(q*.6, .56, -.36), (q*1.08, .5, -.62), (q*1.08, .86, -.62)], .04, 7, 'grey')
        b.plate(rrect(-.36, -.5, .36, .5, .1, 3), .05, m=T(q*.98, .3, -.1) @ RX(-pi/2), c=.01, mat='grey'); b.beam((q*.6, .2, .1), (q*.98, .28, .1), .07, .07, 'grey'); b.tube([(q*.66, .3, -.6), (q*1.3, .3, -.6), (q*1.3, .3, .36), (q*.66, .3, .36)], .025, 6, 'grey')
        b.tube([(q*.9, 1.1, -.1), (q*.94, 1.66, .0), (q*.94, 1.72, .5)], .035, 6, 'grey'); b.cyl(.06, .5, q*.94, 1.74, .22, 'z', 12, .01, 'dark')
    a = [(.36*math.cos(t), .3*math.sin(t)) for t in [pi*k/10 for k in range(11)]]; V = [(-.9+u, 1.86+v, z) for z in (-.42, .42) for u, v in a]; n = len(a)                    # the hood
    b.add(V+[(u*1.0, v-.03, z) for u, v, z in V], [(i, n+i, n+i+1, i+1) for i in range(n-1)]+[(2*n+i, 2*n+i+1, 3*n+i+1, 3*n+i) for i in range(n-1)]+[(i, i+1, 2*n+i+1, 2*n+i) for i in range(n-1)]+[(n+i, 3*n+i, 3*n+i+1, n+i+1) for i in range(n-1)], 'grey'); [b.beam((-.9+e*.34, 1.3, z), (-.9+e*.34, 1.88, z), .05, .05, 'grey') for e in (-1, 1) for z in (-.38, .38)]; b.beam((-.6, 1.2, -.38), (-1.24, 1.32, -.38), .06, .06, 'grey'); b.beam((-.6, 1.2, .38), (-1.24, 1.32, .38), .06, .06, 'grey')
    g.box(.48, .46, 1.4, 0, ty, -.12, .07, 'grey'); g.lathe([(.29, .5), (.29, .8), (.24, .88), (0, .88)], 0, ty, 0, 'z', 24, 'grey')
    for q in (-1, 1): g.cyl(.105, 1.5, q*.19, ty-.36, .12, 'z', 18, .02, 'grey'); [g.cyl(.112, .05, q*.19, ty-.36, z, 'z', 18, .01, 'grey') for z in (-.4, .3, .8)]
    g.lathe([(0, -1.1), (.2, -1.1), (.23, -1.04), (.23, -.7), (.21, .6), (.2, 1.0), (.17, 1.08), (.13, 2.4), (.15, 2.5), (.15, 2.6), (.136, 2.63), (.068, 2.63), (.065, 2.45), (0, 2.45)], 0, ty, 0, 'z', 28, 'gun')
    g.box(.34, .34, .2, 0, ty, -1.14, .03, 'dark'); g.tube([(.18, ty, -1.12), (.36, ty+.06, -1.12), (.42, ty+.2, -1.1)], .025, 6, 'dark')
    return ty, 0.0


KINDS = {'s25w': (wet5, 1), 'aa1': (lambda b, g: light.oerlikon(b, g, False), 1)}
GF = 41.7; OF, OA = 47.9, 59.1                                                             # her deck gun, her Oerlikons
SEATS = [('s25w', 'Deck_Gun', 0, dk(GF)+.05, Z(GF), 0), ('aa1', 'Oerlikon_Forward', 0, BD+.06, Z(OF), 0), ('aa1', 'Oerlikon_After', 0, BD+.06, Z(OA), pi)]


SHEET = {'sec': ['s25w'], 'aa': [('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), [])]}


# ---- her skin -----------------------------------------------------------------------------------------------------------
def at(X, h, sg=1, off=0.0):
    """A place on her side, stood off by `off` metres square to her plating."""
    b = side(h, X)*FT; e = .25; n = Vector((1, -(side(h+e, X)-side(h-e, X))/(2*e), (side(h, X+e)-side(h, X-e))/(2*e))).normalized(); return Vector((sg*(b+n.x*off), y(h)+n.y*off, ZX(X)+n.z*off))


def frame_on(X, h, sg):
    """A matrix standing on her side: z square off her plating, y up her side."""
    o = at(X, h, 1); n = (at(X, h, 1, 1)-o).normalized(); u = Vector((0, 0, 1)); u = (Vector((0, 1, 0))-n*n.y).normalized(); r = u.cross(n); M = Matrix(((r.x, u.x, n.x, o.x), (r.y, u.y, n.y, o.y), (r.z, u.z, n.z, o.z), (0, 0, 0, 1)))
    if sg > 0: return M
    r = Vector((r.x, -r.y, -r.z)); return Matrix(((r.x, -u.x, -n.x, -o.x), (r.y, u.y, n.y, o.y), (r.z, u.z, n.z, o.z), (0, 0, 0, 1)))


NH = 22
def rows_at(X):
    """Heights (ft) of her casing's rows over its foot: two for each line of her limber holes."""
    m, t = MEET(X), DECK(X)-shoulder(X); f = fr(X); w = max(0, min(1, (f-19.6)/1.6, (109.5-f)/2.5)); w2 = max(0, min(1, (50.5-f)/3))
    lo = [18.22, 19.02, 19.24, 20.04]; hi = [m+.12*(19.3-m), m+.6*(19.3-m), 19.34, 20.02]; fx = [lerp(b, a, w2) for a, b in zip(lo, hi)]; fr_ = [lerp(m, t, q) for q in (.18, .36, .5, .7)]
    return [lerp(a, b, w) for a, b in zip(fr_, fx)]


def limber(f):
    """Which holes are cut through her casing between frames f and f+1: (row, width ft, height ft)."""
    if not 21 <= f < 107 or f in (86, 96): return []                                        # round access plates stand there
    a = [(2, 1.62 if f < 77 else 1.42, .66 if f < 77 else .42)]; return a+([(0, 1.62, .56)] if f < 47 else [])


def stations():
    q = [-5.5, -5.47, -5.38, -5.24, -5.05, -4.8, -4.5, -4.1, -3.4, -2, -.4, 1.5, 3.6, 6, 9, 12, 15, 18, 21.5, 25, 28.5, 32, 35.5, 38.8]+[F(f) for f in range(21, 121)]+[F(121)-.6, F(122)-.6, F(122)+.6, F(123)+.1, F(123.8), 279.1, 279.8, 280.4, 280.9, 281.25, NOSE]
    return q+[283, 285, 287, 289, 291, 293, 295, 297, 298.8, 300.4, 301.8, 303, 304, 304.8, 305.4, 305.8, 306.05, END]


def shell(H):
    cols = stations(); top = 27.85; S0 = STEM(top); R = []
    fade = lambda X: max(0, 1-(X+5.5)/62)**1.5
    def place(Xc, hf):                                             # hf(X): this row's height; forward the columns rake with her stem
        X = Xc
        for _ in range(14): h = hf(X); s = STEM(max(6.1, min(top, h))); X = max(s, Xc+(s+5.5)*fade(Xc))
        return X, hf(X)
    for Xc in cols:
        c = []
        for j in range(NH+1):
            t = j/NH; t = t**1.25
            def hf(X): k = KEEL(X) if X > 15.6 else 6.1; m = CLOSE(X) if X >= NOSE else MEET(X); return k+(m-k)*t
            X, h = place(Xc, hf); b = (hull_(h, X) if X < NOSE or h < CLOSE(X)-1e-4 else 0)*(blunt(h, X) if X < 16 else 1); c.append((b*FT, y(h), ZX(X)))
        for j in range(16):                                        # her casing: its foot, four rows, two to its shoulder, the shoulder, its steel edge, her planking's bed
            if Xc >= NOSE: c.append((0.0, y(CLOSE(Xc)), ZX(Xc))); continue
            def hf(X):
                d, r = DECK(X), shoulder(X)
                if j == 0: return MEET(X)
                if j < 5: return rows_at(X)[j-1]
                if j < 7: a = rows_at(X)[3]; return lerp(a, d-r, (j-4)/2)
                if j < 13: return d-r+r*math.sin(pi/2*(j-6)/6)
                return d
            X, h = place(Xc, hf); d, r = DECK(X), shoulder(X)
            b = foot(X) if j == 0 else side(h, X) if j < 13 else min(PLANK(X), .97*(EDGE(X)-r)) if j == 13 else min(PLANK(X), .97*(EDGE(X)-r)) if j == 14 else 0
            if j == 0 and X < 40: b = max(b, hull_(h, X))*(blunt(h, X) if X < 16 else 1)
            c.append((b*FT, y(h-(.13 if j >= 14 and PLANK(X) > 1.4 and F(1.5) < X < F(121.3) else 0)), ZX(X)))
        R.append((Xc, c))
    m = len(R[0][1]); V = [(sg*x, a, z) for sg in (1, -1) for _, c in R for x, a, z in c]; n = len(R); G = {'hull': [], 'slate': [], 'dark': []}
    holes = []
    for s, sg in enumerate((1, -1)):
        o = s*n*m
        for i in range(n-1):
            f = fr(R[i][0]); cut = {r for r, *_ in limber(round(f))} if abs(f-round(f)) < 1e-3 and F(round(f)) in cols and R[i+1][0] == F(round(f)+1) else set(); q0 = o+i*m; q1 = q0+m
            for j in range(m-1):
                a = (q0+j, q1+j, q1+j+1, q0+j+1); r = j-NH-2
                if r in cut: holes.append((a, sg, next(q for q in limber(round(f)) if q[0] == r))); continue
                k = 'hull' if j < NH+1+9 else 'slate' if j < NH+1+13 else 'dark'
                G[k].append(a if sg > 0 else a[::-1])
        # her stem's own face, and the flat of her keel
    for j in range(m-1): G['hull'].append((j, j+1, n*m+j+1, n*m+j))
    for i in range(n-1): G['hull'].append((i*m, n*m+i*m, n*m+(i+1)*m, (i+1)*m))
    for k, g in G.items(): tidy(H, V, g, k)
    # the holes: a round-ended slot in each cell, its lip turned in, dark behind
    for (a, b, c, d), sg, (_, w, h) in holes:
        A, B, C, D_ = (Vector(V[q]) for q in (a, b, c, d)); ul = ((B-A).length+(C-D_).length)/2; vl = ((D_-A).length+(C-B).length)/2
        S = lambda u, v: A*(1-u)*(1-v)+B*u*(1-v)+C*u*v+D_*(1-u)*v; nn = (B-A).cross(D_-A).normalized()*(1 if sg > 0 else -1)
        hw, hh = min(.46, w*FT/ul/2), min(.44, h*FT/vl/2); rr = hh*vl/ul; k = 4; O = []
        for q, (cu, cv) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
            for e in range(k+1): t = pi/2*(q+e/k); O.append((.5+cu*(hw-rr)+rr*math.cos(t), .5+hh*math.sin(t)))
        N = len(O); W = [S(0, 0), S(1, 0), S(1, 1), S(0, 1)]+[S(u, v) for u, v in O]+[S(u, v)-nn*.05 for u, v in O]+[S(u, v)-nn*.05 for u, v in O]; cn = {0: 2, 1: 3, 2: 0, 3: 1}; Q = []
        for q in range(4):
            for e in range(k): Q.append((cn[q], 4+q*(k+1)+e+1, 4+q*(k+1)+e))
            nx = (q+1) % 4; Q.append((cn[q], cn[nx], 4+nx*(k+1), 4+q*(k+1)+k))
        lip = [(4+i, 4+(i+1) % N, 4+N+(i+1) % N, 4+N+i) for i in range(N)]; back = [tuple(4+2*N+i for i in range(N))]
        flip = lambda g: g if sg > 0 else [t[::-1] for t in g]
        tidy(H, W, flip(Q), 'hull'); tidy(H, W, flip(lip), 'hull'); tidy(H, W, flip(back), 'black')


def tidy(p, V, G, mat):
    """Faces with no area left out."""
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


# ---- what stands on her casing ----------------------------------------------------------------------------------------------
HATCH = [(0, 27.5, 1), (-3.3, 64.1, 0), (.75, 94.4, 0), (0, 115.5, 1)]                          # her four hatches: ft off, frame, whether a fairing is laid round it
BUOY = [(2.55, 21.9), (4.0, 105.3)]; CAPS = [(-1.25, 16.3), (-.5, 118.7)]
SAIL = [(0, 59.2), (.75, 58.9), (1.6, 58.45), (2.93, 57.7), (3.72, 57.0), (4.25, 56.2), (4.55, 55.2), (4.63, 54.2), (4.63, 48.8), (4.5, 48.2), (4.1, 47.7), (3.4, 47.32), (2.4, 47.06), (1.2, 46.94), (0, 46.9)]       # her fairwater, half of it
def O(half): return [(w*FT, Z(f)) for w, f in half]


def blocked():
    """What her planking is cut round: circles (x, z, r) and boxes (x0, x1, z0, z1), metres."""
    c = [(w*FT, Z(f), .62 if t else .52) for w, f, t in HATCH]+[(w*FT, Z(f), .58) for w, f in BUOY]+[(w*FT, Z(f), .36) for w, f in CAPS]+[(0, Z(GF), 1.3)]
    b = [(-.38, .38, Z(37.9), Z(35.6)), (-.38, .38, Z(111.2), Z(107.4)), (.12, .62, Z(30.9), Z(29.0)), (-.42, .1, Z(8.9), Z(7.6))]
    return c, b


def planking(p):
    """Her deck: slats laid fore and aft with the sea's way between them, over the dark of her casing."""
    C, B = blocked(); w, pitch = .1, .132; sail = table([(Z(f), a*FT) for a, f in SAIL]); n = int(6.7*FT/pitch)+1
    zz = [Z(120.9)+(Z(2.2)-Z(120.9))*i/2600 for i in range(2601)]
    for k in range(-n, n+1):
        x = k*pitch; lo, hi = x-w/2, x+w/2; e = max(abs(lo), abs(hi)); s = min(abs(lo), abs(hi)) if lo*hi > 0 else 0; run = []; runs_ = []
        def ok(z):
            if e > PLANK(XZ(z))*FT-.03: return False
            if Z(59.2) < z < Z(46.9) and s < sail(z)+.03: return False
            if any((x-a)**2+(z-c)**2 < (r+w*.4)**2 for a, c, r in C): return False
            return not any(a-w/2 < x < b+w/2 and c < z < d for a, b, c, d in B)
        for z in zz:
            if ok(z): run.append(z)
            else:
                if len(run) > 1: runs_.append(run)
                run = []
        if len(run) > 1: runs_.append(run)
        for r in runs_:
            m = max(1, round((r[-1]-r[0])/4.9)); off = (k % 3)*.33
            cuts = [r[0]]+[z for z in [zz[0]+4.88*(q+off) for q in range(22)] if r[0]+.6 < z < r[-1]-.6]+[r[-1]]
            for a, b in zip(cuts, cuts[1:]):
                q = max(1, round((b-a)/2.4)); Q = [lerp(a+.006, b-.006, i/q) for i in range(q+1)]; V = [(X_, MD(z)+v, z) for z in Q for X_, v in ((lo, -.034), (lo, -.004), (lo+.008, .002), (hi-.008, .002), (hi, -.004), (hi, -.034))]; F_ = []
                for i in range(q): F_ += [(i*6+j, i*6+j+1, i*6+j+7, i*6+j+6) for j in range(5)]
                F_ += [(5, 4, 3, 2, 1, 0), tuple(q*6+j for j in range(6))]; p.add(V, F_, 'deck')


def cleat(p, x, z, yaw=0, s=1.0):
    with p.at(T(x, MD(z), z) @ RY(yaw) @ Matrix.Scale(s, 4)):
        p.plate(rrect(-.13, -.3, .13, .3, .08, 3), .03, m=T(0, .012, 0) @ RX(-pi/2), c=.008, mat='grey')
        for q in (-1, 1): p.tube([(0, .0, q*.11), (0, .11, q*.13), (0, .165, q*.24), (0, .215, q*.4), (0, .25, q*.47)], .042, 8, 'grey')
        p.tube([(0, .13, -.17), (0, .15, 0), (0, .13, .17)], .042, 8, 'grey')


def escape(p, w, f, fair):
    """A hatch: its trunk's coaming through the deck, a domed cover with its handwheel, spring hinge and dogs, the fairing laid round it."""
    x, z = w*FT, Z(f); v = MD(z)
    p.lathe([(.5 if fair else .44, -.05), (.5 if fair else .44, .015), (.36, .02), (.36, .13), (.4, .14), (.4, .17), (.37, .185), (.36, .2), (.3, .25), (.18, .285), (0, .295)], x, v, z, 'y', 32, 'grey')
    p.handwheel(.12, x, v+.34, z, 'y', 'dark'); p.cyl(.02, .06, x, v+.31, z, 'y', 8, .004, 'dark')
    for t in range(6): a = 2*pi*t/6+.3; p.cube(.05, .05, .09, x+.39*math.sin(a), v+.17, z+.39*math.cos(a), 'dark', RY(a))
    q = 1 if w <= 0 else -1; p.box(.1, .09, .2, x+q*.43, v+.13, z, .015, 'dark'); p.cyl(.035, .26, x+q*.47, v+.17, z, 'z', 10, .006, 'dark')
    if fair:                                                            # the low steel skirt that keeps a wire from fouling it
        a = [(.62*math.cos(t), .62*math.sin(t)) for t in [2*pi*k/36 for k in range(36)]]; p.loft([[(x+u, v-.03, z+c) for u, c in a], [(x+u, v+.012, z+c) for u, c in a], [(x+u*.82, v+.03, z+c*.82) for u, c in a], [(x+u*.8, v-.0, z+c*.8) for u, c in a]], 'grey', caps=False)


def capstan(p, w, f):
    x, z = w*FT, Z(f); p.lathe([(.34, -.02), (.34, .015), (.27, .02), (.27, .08), (.2, .11), (.165, .2), (.16, .32), (.185, .4), (.25, .45), (.25, .5), (.2, .53), (.06, .54), (.06, .56), (0, .56)], x, MD(z), z, 'y', 28, 'grey')
    for t in range(6): a = 2*pi*t/6; p.beam((x+.21*math.cos(a), MD(z)+.13, z+.21*math.sin(a)), (x+.18*math.cos(a), MD(z)+.41, z+.18*math.sin(a)), .03, .05, 'grey')
    p.bolts(10, .3, x, MD(z)+.015, z, r=.014)


def marker(p, w, f):
    """The buoy a crew lets up when they cannot come up themselves: it lies flush in its well, its eye and its telephone's plate on top."""
    x, z = w*FT, Z(f); v = MD(z); p.lathe([(.57, -.06), (.57, .012), (.52, .012), (.52, -.05), (.49, -.05)], x, v, z, 'y', 36, 'grey'); p.lathe([(.49, -.05), (.48, .02), (.4, .06), (.2, .085), (0, .09)], x, v, z, 'y', 36, 'yellow'); p.ring(.06, .013, x, v+.13, z, 'x', 14, 6, 'dark'); p.lathe([(.13, .08), (.13, .1), (0, .1)], x+.24, v-.02, z, 'y', 14, 'dark'); [p.cube(.05, .02, .09, x+.5*math.sin(a), v+.02, z+.5*math.cos(a), 'dark', RY(a)) for a in [2*pi*k/4+.4 for k in range(4)]]


def lid(p, x0, x1, z0, z1, h=.05, c=.12, mat='grey', n=3):
    """A hatch cover on her casing: its plate, its hinges, its ring bolts."""
    cz = (z0+z1)/2; p.prism(rrect(x0, z0, x1, z1, c, 4), lambda x, z: MD(z)-.05, lambda x, z: MD(z)+h, mat, bottom=False)
    p.tube([(x, MD(z)+h, z) for x, z in rrect(x0+.03, z0+.03, x1-.03, z1-.03, c, 4)], .012, 4, mat, closed=True)
    for i in range(n): z = lerp(z0, z1, (i+.5)/n); p.cube(.1, .03, .07, x0+.05, MD(z)+h+.012, z, 'dark'); p.cyl(.018, .11, x0+.0, MD(z)+h+.012, z, 'z', 8, .003, 'dark'); p.ring(.035, .009, x1-.1, MD(z)+h+.015, z, 'y', 12, 5, 'dark')


def seam(p, pts, w=.045):
    """A joint in her planking where a plate lifts out: a flat bar round it."""
    q = pts+[pts[0]]; r = [((lerp(a[0], b[0], i/6)), lerp(a[1], b[1], i/6)) for a, b in zip(q, q[1:]) for i in range(6)]; p.tube([(x, MD(z)+.004, z) for x, z in r], 1, mat='grey', sq=(w, .012), closed=True)


def gear(out):
    G = P('Deck_Gear'); out.append(G); planking(G)
    for w, f, t in HATCH: escape(G, w, f, t)
    for w, f in CAPS: capstan(G, w, f)
    for w, f in BUOY: marker(G, w, f)
    for f, w in ((13.6, 3.7), (45.8, 6.1), (67.8, 5.35), (79.6, 5.35), (113.2, 3.55)): a = math.atan2(PLANK(F(f)-3)-PLANK(F(f)+3), 6); [cleat(G, sg*w*FT, Z(f), sg*a) for sg in (1, -1)]
    cleat(G, 0, Z(4.2), pi/2, .85)
    lid(G, -.36, .36, Z(37.8), Z(35.7), .07); lid(G, -.36, .36, Z(111.1), Z(107.5), .07); lid(G, .13, .61, Z(30.8), Z(29.1), .045, .06, n=2)                       # her torpedo hatches, the way below under her deck
    [G.lathe([(.2, -.02), (.2, .02), (.16, .02), (.16, .004), (0, .004)], w*FT, MD(Z(f)), Z(f), 'y', 20, 'dark') for w, f in ((-.7, 8.25), (.4, 3.4))]; [G.beam((w*FT-.15, MD(Z(f))+.014, Z(f)+e), (w*FT+.15, MD(Z(f))+.014, Z(f)+e), .018, .02, 'grey') for w, f in ((-.7, 8.25), (.4, 3.4)) for e in (-.1, -.05, 0, .05, .1)]
    boat = [(.35, 38.9), (6.1, 38.9), (6.1, 35.8), (5.6, 34.7), (4.0, 33.8), (2.2, 33.9), (.35, 34.9)]; seam(G, O([(w*.98, f) for w, f in boat]))                       # the lid over her motorboat, to port
    for f0, f1, w in ((96.4, 93.9, 3.4), (85.5, 83.2, 3.4), (12.8, 9.9, 2.0), (17.0, 15.1, 2.05)): seam(G, O([(w, f0), (w, f1), (-w, f1), (-w, f0)]))
    # the gun's own bed: a round of steel let into the planking
    G.lathe([(1.28, -.05), (1.28, .02), (1.2, .035), (0, .035)], 0, dk(GF), Z(GF), 'y', 48, 'slate'); G.bolts(20, 1.22, 0, dk(GF)+.03, Z(GF), r=.018)
    # the listening gear on its post, to starboard
    x, z = -6.0*FT, Z(32.3); v = MD(z); G.lathe([(.16, 0), (.16, .05), (.09, .1), (.085, .62), (.13, .66), (.13, .76), (0, .76)], x, v, z, 'y', 18, 'grey'); G.cyl(.095, .92, x, v+.86, z, 'x', 18, .02, 'dark'); [G.ring(.098, .01, x+q, v+.86, z, 'x', 18, 5, 'grey') for q in (-.4, -.2, 0, .2, .4)]; G.box(.2, .14, .2, x, v+.76, z, .02, 'grey')
    # her torpedo derrick, struck down along her deck in its chocks
    a, b = Vector((-3.35*FT, 0, Z(104.4))), Vector((-3.35*FT, 0, Z(99.6))); a.y = MD(a.z)+.2; b.y = MD(b.z)+.2; G.tube([a, b], .06, 10, 'grey'); G.tube([a+Vector((0, .13, .2)), b+Vector((0, .13, -.1))], .02, 6, 'grey'); [G.box(.26, .2, .1, a.x, MD(z)+.09, z, .015, 'grey') for z in (lerp(a.z, b.z, .12), lerp(a.z, b.z, .5), lerp(a.z, b.z, .88))]; G.lathe([(0, -.04), (.13, -.04), (.13, -.02), (.1, 0), (.13, .02), (.13, .04), (0, .04)], a.x, a.y, a.z, 'x', 18, 'dark'); G.box(.18, .2, .26, b.x, b.y, b.z, .02, 'dark')
    # the bullring let into her stem head
    zb, vb = ZX(-5.5), y(26.75); G.tube([(.2*math.sin(t), vb+.2*math.cos(t), zb-.05*math.cos(t)**2+.02) for t in [2*pi*k/28 for k in range(28)]], .06, 12, 'grey', closed=True); G.lathe([(.19, -.1), (.17, .012), (0, .012)], 0, vb, zb, 'z', 28, 'black'); G.loft([[(w*math.cos(t), y(DECK(c))-.05+(h+.05)*math.sin(t), ZX(c)) for t in [pi*k/12 for k in range(13)]] for c, w, h in ((-5.25, .03, -.03), (-5.15, .1, .02), (-4.95, .15, .05), (-4.6, .19, .075), (-4.0, .21, .08), (-3.3, .2, .06), (-2.6, .16, .03), (-2.0, .11, -.01))], 'grey')
    G.ring(.06, .016, 0, y(27.75)+.1, ZX(-3.9), 'x', 14, 6, 'dark')
    # the lamp on its post right aft
    z = Z(121.6); G.lathe([(.12, 0), (.12, .04), (.055, .08), (.05, .56), (.09, .6), (.09, .64), (.065, .65)], 0, MD(z), z, 'y', 14, 'grey'); G.lathe([(.065, .65), (.065, .78), (0, .78)], 0, MD(z), z, 'y', 14, 'glass'); G.lathe([(.1, .78), (.09, .82), (.03, .88), (0, .9)], 0, MD(z), z, 'y', 14, 'grey')
    [G.rod((.075*math.cos(t), MD(z)+.64, z+.075*math.sin(t)), (.075*math.cos(t), MD(z)+.8, z+.075*math.sin(t)), .007, 4, 'grey') for t in [2*pi*k/4 for k in range(4)]]


def lines(out):
    """Her lifelines: down both sides of her fairwater on hinged stanchions, then one line to each end of her."""
    W = P('Lifelines'); out.append(W); rail = lambda a, b, r=.011: W.tube([a, b], r, 4, 'rail')
    def post(x, z, h=.92, stay=0):
        v = MD(z)-.005; W.lathe([(.07, 0), (.07, .03), (.03, .05)], x, v, z, 'y', 8, 'grey'); W.tube([(x, v, z), (x, v+h, z)], .024, 7, 'grey'); [W.ring(.03, .007, x, v+q, z, 'z', 8, 4, 'grey') for q in (h, h*.52)]
        if stay: W.tube([(x, v+h*.92, z), (x, v+.02, z+stay)], .018, 5, 'grey')
        return Vector((x, v+h, z))
    fs = [66.4, 63.4, 60.6, 57.6, 54.6, 51.6, 48.4, 45.2]
    for sg in (1, -1):
        q = [post(sg*(PLANK(F(f))*FT-.05), Z(f), stay=(.5 if i == 0 else -.5 if i == len(fs)-1 else 0)) for i, f in enumerate(fs)]
        for a, b in zip(q, q[1:]): rail(a, b); rail(a-Vector((0, .44, 0)), b-Vector((0, .44, 0)))
        fw = [post(sg*(PLANK(F(f))*FT-.05), Z(f)) for f in (39.4, 36.6, 33.6)]
        for a, b in zip([q[-1]]+fw, fw): rail(a, b)
        c = Vector((0, MD(Z(31.0))+.98, Z(31.0))); rail(fw[-1], c); W.box(.05, .05, .2, *(fw[-1]+(c-fw[-1])*.9), .01, 'dark')
        p = Vector((sg*.72, MD(Z(99.2))+2.92, Z(99.2))); rail(q[0], p-Vector((0, 1.9, 0)))
    c = post(0, Z(31.0), .98, -.7); d = post(0, Z(21.5), .98); e = post(0, Z(10.6), 1.0); rail(c, d); rail(d, e); rail(e, Vector((0, y(27.75)+.16, ZX(-3.9))))
    a = Vector((0, MD(Z(99.2))+1.02, Z(99.2))); b = post(0, Z(109.6), .92); rail(a, b); rail(b, Vector((0, MD(Z(121.6))+.6, Z(121.6)+.08)))
    # the frame her aerials are led to: a pole, its head spread like a Y, its stays
    z = Z(99.2); v = MD(z); W.lathe([(.16, 0), (.16, .04), (.075, .1), (.06, 2.35), (0, 2.35)], 0, v, z, 'y', 14, 'grey'); W.tube([(-.74, v+2.92, z), (0, v+2.92, z), (.74, v+2.92, z)], .035, 8, 'grey')
    for q in (-1, 1):
        W.tube([(0, v+2.2, z), (q*.7, v+2.9, z)], .032, 8, 'grey'); W.lathe([(0, 0), (.05, .02), (.03, .07), (.05, .12), (.03, .17), (.05, .22), (0, .25)], q*.72, v+2.94, z, 'y', 10, 'dark'); W.tube([(q*.05, v+1.5, z), (q*.55, v+.02, z-.9)], .026, 6, 'grey')
        s = Vector((q*.55, y(43.7), Z(53.95)-.7)); t = Vector((q*.72, v+3.16, z)); n = 14; W.tube([s+(t-s)*(i/n)-Vector((0, 1.6*(i/n)*(1-i/n), 0)) for i in range(n+1)], .009, 3, 'rail')
        for k in (.03, .965): m = s+(t-s)*k-Vector((0, 1.6*k*(1-k), 0)); W.cyl(.03, .26, *m, 'z', 8, .01, 'dark')


# ---- her fairwater and her bridge -----------------------------------------------------------------------------------------------
def disc(f, r, a0, a1, n=20): return [(r*FT*math.sin(a), Z(f)-r*FT*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]
RA, RF = 5.5, 5.2; aA, aF = pi-math.asin(4.63/RA), math.asin(4.63/RF)
WALK = mirror(disc(OA, RA, 0, aA)+disc(OF, RF, aF, pi))                                  # her bridge deck: a round platform at each end, the fairwater's own breadth between
COWL = [(4.04, 55.3), (4.04, 52.3)]+[(4.04*math.cos(t), 52.3-2.75*math.sin(t)) for t in [pi/2*k/12 for k in range(1, 13)]]
def cowl(v, off=0.0):
    """The bridge's plating at a height: its front leans aft."""
    t = max(0, (v-BD)/(CT-BD)); return outset(O([(w, f+.42*t*max(0, (52.3-f)/2.75)) for w, f in COWL])+[(-x, z) for x, z in reversed(O([(w, f+.42*t*max(0, (52.3-f)/2.75)) for w, f in COWL])) if x > 1e-6], off)


def inside(poly, x, z):
    c = False; j = len(poly)-1
    for i in range(len(poly)):
        (a, b), (u, w) = poly[i], poly[j]
        if (b > z) != (w > z) and x < (u-a)*(z-b)/(w-b)+a: c = not c
        j = i
    return c


def slats(p, poly, v, cut=(), w=.075, pitch=.1, mat='deck'):
    """Wooden gratings on a platform: slats fore and aft inside an outline, cut round circles (x, z, r)."""
    X = max(abs(q[0]) for q in poly); z0, z1 = min(q[1] for q in poly), max(q[1] for q in poly); N = 220
    for k in range(-int(X/pitch), int(X/pitch)+1):
        x = k*pitch; ok = lambda z: all(inside(poly, x+e, z) for e in (-w/2, w/2)) and not any((x-a)**2+(z-c)**2 < (r+w/2)**2 for a, c, r in cut); run = None
        for i in range(N+2):
            z = z0+(z1-z0)*i/N; good = i <= N and ok(z)
            if good and run is None: run = z
            elif not good and run is not None:
                e = z-(z1-z0)/N
                if e-run > .08: p.cube(w, .022, e-run-.05, x, v+.011, (run+e)/2, mat)
                run = None


def pipes(p, pts, v, h=.95, bars=3, every=.95, lean=0.0, closed=False, r=.021):
    """Rails of pipe on their stanchions, leant out by `lean` metres at the top."""
    out = outset(pts, lean, closed); L_ = lambda t: [(lerp(a[0], b[0], t), v+h*t, lerp(a[1], b[1], t)) for a, b in zip(pts, out)]
    for k in range(bars): p.tube(L_((k+1)/bars), r if k == bars-1 else r*.75, 7, 'grey', closed=closed)
    a, b = L_(0), L_(1); d = 0; nxt = 0.0; seg = list(zip(a, a[1:], b, b[1:]))+([(a[-1], a[0], b[-1], b[0])] if closed else [])
    for a0, a1, b0, b1 in seg:
        l = math.dist(a0, a1)
        while nxt <= d+l+1e-6 and l > 1e-6: t = (nxt-d)/l; A, B = Vector(a0).lerp(Vector(a1), t), Vector(b0).lerp(Vector(b1), t); p.tube([A, B], r*1.14, 8, 'grey'); p.lathe([(.045, 0), (.03, .03)], *A, 'y', 8, 'grey'); nxt += every
        d += l
    if not closed: p.tube([a[-1], b[-1]], r*1.14, 8, 'grey')


def tbt(p, x, v, z, yaw=0.0, h=1.05):
    """A target bearing transmitter: binoculars shut in a watertight case on their pelorus stand."""
    with p.at(T(x, v, z) @ RY(yaw)):
        p.lathe([(.13, 0), (.13, .03), (.06, .07), (.055, h-.14), (.14, h-.1), (.15, h-.02), (.12, h), (0, h)], ax='y', seg=18, mat='grey'); p.box(.2, .1, .12, 0, h+.09, 0, .015, 'grey')
        for q in (-1, 1): p.cyl(.045, .24, q*.06, h+.12, .04, 'z', 14, .008, 'dark'); p.lathe([(.04, .165), (0, .166)], q*.06, h+.12, 0, 'z', 12, 'glass'); p.tube([(q*.1, h+.06, -.02), (q*.2, h+.04, -.14)], .016, 6, 'dark')


def fairwater(out):
    A = P('Fairwater'); out.append(A); o = mirror(O(SAIL)); A.prism(o, lambda x, z: MD(z)-.06, BD-.07, 'grey', top=False, bottom=False)
    A.tube([(x*1.004, MD(z)+.03, z) for x, z in o], .035, 6, 'grey', closed=True); wall = table([(Z(f), a*FT) for a, f in SAIL])
    # its plating's joints, the bolted strap along its middle
    for f in (57.0, 55.4, 53.8, 52.2, 50.6, 49.0): [A.cube(.012, BD-.1-dk(f)-.05, .07, sg*wall(Z(f)), (BD-.1+dk(f)+.05)/2, Z(f), 'grey') for sg in (1, -1)]
    q = [(x, z) for x, z in O(SAIL)]; hb = lerp(dk(53), BD, .5)
    for sg in (1, -1):
        A.tube([(sg*(x+.008), hb, z) for x, z in q[2:]], 1, mat='grey', sq=(.012, .09)); X = 'x+' if sg > 0 else 'x-'
        # a rail to hold on by, all along it
        w = lambda f, d: sg*(wall(Z(f))+d); fs = [56.6-.65*k for k in range(12)]; A.tube([(w(f, .085), dk(f)+1.02, Z(f)) for f in fs], .017, 7, 'grey'); [A.tube([(w(f, 0), dk(f)+1.02, Z(f)), (w(f, .085), dk(f)+1.02, Z(f))], .013, 5, 'grey') for f in fs[::2]]
        # rungs up to her gun platforms
        for f in (56.0,): A.rungs(w(f, 0), dk(f)+.3, BD-.12, Z(f), X, .36, .3, .1)
        # her side lights in their cut-outs, the slots air comes in by, small plates over what is behind
        A.lathe([(.17, -.02), (.17, .012), (.13, .018), (.13, .004), (0, .004)], w(53.2, 0), BD-.62, Z(53.2), 'x', 24, 'grey', r=RZ(0) if sg > 0 else RY(pi)); A.lathe([(.125, .006), (0, .006)], w(53.2, 0), BD-.62, Z(53.2), 'x', 20, 'black', r=RZ(0) if sg > 0 else RY(pi)); A.lathe([(.05, 0), (.05, .05), (.03, .08), (0, .085)], w(53.2, 0), BD-.62, Z(53.2), 'x', 14, 'red' if sg > 0 else 'glass', r=RZ(0) if sg > 0 else RY(pi))
        louvre(A, w(51.2, 0), BD-.55, Z(51.2), X, .62, .34, 5, .07)
        for f, v, a, b in ((54.6, .55, .5, .62), (52.6, .45, .4, .5), (50.6, 1.35, .34, .3)): A.push(T(w(f, 0), dk(f)+v, Z(f)) @ RY(sg*pi/2)); A.plate(rrect(-a/2, -b/2, a/2, b/2, .05, 3), .022, m=T(0, 0, .008), c=.004, mat='grey'); [A.bolt(e*(a/2-.03), g*(b/2-.03), .018, .012, .008, 'z', 'grey', 6) for e in (-1, 0, 1) for g in (-1, 1)]; A.pop()
        for f in (55.7, 54.9, 50.2, 49.0, 48.7): A.cube(.03, .012, .3, w(f, .012), BD-.24, Z(f), 'grey')
        for h in (dk(53)+.09, hb-.03, hb+.03, BD-.15): [A.cube(.03, .022, .022, sg*(wall(Z(49.2+.075*k))+.009), h+(dk(49.2+.075*k)-dk(53) if h < hb-.2 else 0), Z(49.2+.075*k), 'grey') for k in range(108)]
        for k in range(4): A.push(T(w(49.75, .003), dk(49.7)+.34+.3*k, Z(49.75)) @ RY(sg*pi/2)); c = [(.09*math.cos(t), .075*math.sin(t)) for t in [pi*e/10 for e in range(11)]]; A.add([(u, v, .003) for u, v in c], [tuple(range(11))], 'black'); A.tube([(u, v, .004) for u, v in c], .01, 5, 'grey', closed=True); A.pop()
    # the way in from her casing: a tall opening to port with its door swung back, a shut one to starboard
    f = 48.35; x, z, a = wallspot(o[13], o[12], .5); zf = Z(48.6)
    A.push(T(wall(zf)+.014, dk(48.6)+.14, zf) @ RY(pi/2)); A.plate(rrect(-.34, 0, .34, 1.45, .1, 4), .03, m=T(0, 0, .0), c=.004, mat='grey'); A.plate(rrect(-.28, .06, .28, 1.39, .08, 4), .03, m=T(0, 0, .004), c=.0, mat='black'); A.pop()
    A.door(-wall(zf)-.002, dk(48.6)+.16, zf, 'x-', .56, 1.4)
    A.door(-wall(Z(55.0))-.002, dk(55)+.16, Z(55.0), 'x-', .54, 1.3)
    # a ladder up its after end, a life ring each side
    zl = Z(OA)-RA*FT-.02; [A.tube([(q*.23, MD(zl)-.0, zl), (q*.23, BD+.95, zl), (q*.23, BD+1.02, zl+.12), (q*.23, BD+1.0, zl+.32)], .022, 7, 'grey') for q in (-1, 1)]; [A.tube([(-.23, MD(zl)+.25+.28*k, zl), (.23, MD(zl)+.25+.28*k, zl)], .015, 6, 'grey') for k in range(6)]; [A.beam((q*.23, MD(zl)+1.0, zl), (q*.2, MD(zl)+1.0, Z(59.1)), .03, .04, 'grey') for q in (-1, 1)]


def ring_life(p, x, v, z, m):
    with p.at(T(x, v, z) @ m):
        p.ring(.3, .062, 0, 0, .07, 'z', 28, 9, 'white'); [p.ring(.066, .008, .3*math.cos(t), .3*math.sin(t), .07, 'z', 12, 4, 'canvas', r=RZ(t) @ RX(pi/2)) for t in [pi/4+pi/2*k for k in range(4)]]; p.beam((-.1, -.3, .0), (-.1, -.3, .1), .03, .03, 'dark'); p.beam((.1, -.3, 0), (.1, -.3, .1), .03, .03, 'dark')


def bridge(out):
    B = P('Bridge'); out.append(B); W = WALK; deck_plate(B, W, BD, .07, 'dark'); cz = [(0, Z(OF), .46), (0, Z(OA), .46)]
    slats(B, outset(W, -.06, True), BD, cz+[(0, Z(53.9), .4), (0, Z(52.75), .4), (0, Z(56.6), .3), (-1.8*FT, Z(50.75), .44)])
    [B.lathe([(.46, -.03), (.46, .05), (0, .05)], 0, BD, Z(f), 'y', 30, 'grey') for f in (OF, OA)]
    # knees under what overhangs, the beam round its edge
    B.tube([(x, BD-.09, z) for x, z in outset(W, -.03, True)], 1, mat='grey', sq=(.03, .1), closed=True); sail = mirror(O(SAIL))
    for f, r, angs in ((OA, RA, (.0, .5, 1.0, 1.5, 1.95)), (OF, RF, (1.35, 1.8, 2.25, 2.7, pi))):
        for a in angs:
            for sg in ((1, -1) if .01 < a < 3.1 else (1,)):
                e = (sg*(r*FT-.04)*math.sin(a), Z(f)-(r*FT-.04)*math.cos(a)); c = (0, Z(f)); t = 1.0
                while t > .05 and not inside(sail, lerp(c[0], e[0], t), lerp(c[1], e[1], t)): t -= .01
                b = (lerp(c[0], e[0], t-.02), lerp(c[1], e[1], t-.02))
                if math.dist(b, e) > .16: bracket(B, b, e, BD-.07, min(.75, .2+.55*math.dist(b, e)), .035)
    # rails round both platforms, a gap over the ladder aft
    q = [e for e in W if abs(e[0]) > .01]; aft = [e for e in disc(OA, RA, .16, aA)]; fwd = disc(OF, RF, aF, pi); [pipes(B, side_(aft, sg), BD, .95, 3, .92, .1) for sg in (1, -1)]; pipes(B, fwd+[(-x, z) for x, z in reversed(fwd) if x > 1e-6], BD, .95, 3, .92, .1)
    [pipes(B, side_([(4.5*FT, Z(57.7)), (4.5*FT, Z(55.5))], sg), BD, .95, 3, .9) for sg in (1, -1)]
    # the plating round her bridge: outside, inside, its head; stiffeners within
    n = 6; vs = [lerp(BD-.02, CT, i/n) for i in range(n+1)]; R0 = [[(x, v, z) for x, z in cowl(v)] for v in vs]; R1 = [[(x, v, z) for x, z in cowl(v, -.045)] for v in vs]; m = len(R0[0])
    V = [q for r in R0+R1 for q in r]; F_ = []; K = (n+1)*m
    for i in range(n):
        for j in range(m-1): a = i*m+j; F_ += [(a, a+m, a+m+1, a+1), (K+a, K+a+1, K+a+m+1, K+a+m)]
    F_ += [(n*m+j, K+n*m+j, K+n*m+j+1, n*m+j+1) for j in range(m-1)]+[(i*m+e, K+i*m+e, K+(i+1)*m+e, (i+1)*m+e) for i in range(n) for e in (0, m-1)]; B.add(V, F_, 'grey')
    top = cowl(CT, -.02); B.tube([(x, CT, z) for x, z in top], .038, 8, 'grey'); [B.tube([(x, v, z) for x, z in cowl(v, .004)], 1, mat='grey', sq=(.01, .08)) for v in (BD+.06, lerp(BD, CT, .52))]
    # the lip that throws the spray up and over her watch
    arc_ = lambda v, d: [c for c in cowl(v, d) if c[1] > Z(51.9)]
    prof = [(CT-.46, .0), (CT-.4, .1), (CT-.24, .19), (CT-.04, .22), (CT+.02, .2), (CT-.04, .17), (CT-.24, .14), (CT-.36, .06), (CT-.4, .0)]; k = [[(x, v, z) for x, z in arc_(v, d)] for v, d in prof]; m = min(len(r) for r in k); k = [r[(len(r)-m)//2:(len(r)-m)//2+m] for r in k]; B.add([q for r in k for q in r], [(i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1) for i in range(len(k)-1) for j in range(m-1)], 'grey'); [B.side([(0, 0), (.17, .2), (.17, .36), (0, .4)], .02, 0, mat='grey') if False else None]
    inn = cowl(BD+.3, -.045)
    for j in range(1, len(inn)-1, 2):
        (x, z), (u, w) = inn[j], cowl(CT, -.045)[j]
        if z > Z(52.0): B.beam((x*.985, BD+.05, z-.01), (u*.985, CT-.06, w-.01), .05, .03, 'grey')
    B.tube([(x, BD+.98, z) for x, z in cowl(BD+.98, -.13) if z > Z(51.9)], .018, 7, 'grey')
    # abaft her watch, the box round the feet of her shears: its fore and after sides, its roof
    fz, az = Z(52.05), Z(55.3); w = 4.0*FT
    for z, d in ((fz, 1), (az+.02, -1)): B.cube(2*w-.06, CT-BD, .045, 0, (BD+CT)/2, z-d*.02, 'grey')
    roof = [(w+.02, az), (w+.02, fz+.02), (-w-.02, fz+.02), (-w-.02, az)]; deck_plate(B, roof, CT+.02, .06, 'slate'); B.tube([(x, CT+.0, z) for x, z in roof], .04, 7, 'grey', closed=True)
    B.push(T(0, BD+.1, az-.005) @ RY(pi)); B.door(-.62, 0, 0, 'z+', .5, 1.2); B.pop(); [B.cyl(.045, CT-BD-.05, x, (BD+CT)/2, az-.05, 'y', 10, .004, 'grey') for x in (-.05, .08, .2)]; B.box(.34, .44, .16, .72, BD+.9, az-.08, .02, 'grey'); B.box(.24, .3, .14, .36, BD+1.1, az-.07, .02, 'grey')
    # what her watch stands among: the hatch below, the sights, the repeater, the talkers, the lamps' switches
    x, z = -1.8*FT, Z(50.75); B.lathe([(.4, 0), (.4, .1), (.36, .12), (.33, .12), (.33, .02)], x, BD, z, 'y', 30, 'grey'); B.lathe([(.32, .02), (0, .02)], x, BD, z, 'y', 24, 'black'); B.push(T(x, BD+.14, z-.4) @ RX(-1.25)); B.lathe([(.38, 0), (.38, .04), (.2, .09), (0, .1)], 0, 0, .38, 'y', 28, 'grey'); B.handwheel(.11, 0, -.05, .38, 'y', 'dark'); B.pop()
    tbt(B, 0, BD+.02, Z(50.5), 0, 1.4); pelorus(B, .62, BD, Z(50.85)); B.box(.42, .26, .14, .0, BD+.6, Z(50.12), .02, 'grey')
    for i, (X, v, a, b) in enumerate(((-.95, 1.12, .24, .34), (-.55, 1.2, .2, .2), (-.22, 1.15, .16, .26), (.16, 1.2, .22, .22), (.6, 1.1, .3, .36), (1.0, 1.15, .18, .24))): B.box(a, b, .12, X, BD+v, fz+.06, .015, 'grey'); B.tube([(X, BD+v-b/2, fz+.05), (X, BD+.05, fz+.05)], .013, 5, 'dark'); (B.lathe([(a*.36, .125), (a*.36, .135), (0, .135)], X, BD+v, fz, 'z', 16, 'glass') if i % 2 else B.cyl(.03, .05, X, BD+v, fz+.14, 'z', 10, .005, 'dark'))
    B.lathe([(.06, 0), (.07, .02), (.14, .12), (.15, .14), (.13, .14), (.05, .02)], .84, BD+1.5, fz+.1, 'z', 18, 'grey'); B.lathe([(.05, 0), (.05, .14), (.11, .2), (.13, .24), (.12, .24), (0, .1)], -.84, CT-.18, fz+.16, 'y', 16, 'brass')               # her loudspeaker, her bell
    # sights aft, lockers of shot for the light guns, a raft of small gear
    tbt(B, 1.05, BD+.02, Z(57.2), pi)
    for f, sg in ((57.0, -1), (57.45, -1), (49.0, 1), (49.0, -1)): x = sg*(3.75 if f > 50 else 4.0)*FT; B.lathe([(.17, 0), (.17, .04), (.155, .06), (.155, .6), (.175, .62), (.175, .68), (.12, .73), (0, .74)], x, BD+.02, Z(f)+(.1 if f < 50 else 0), 'y', 22, 'grey'); B.handwheel(.07, x, BD+.79, Z(f)+(.1 if f < 50 else 0), 'y', 'dark', knob=False)
    for sg in (1, -1): ring_life(B, sg*(4.04*FT+.004), BD+.95, Z(53.7), RY(sg*pi/2)); [B.port(sg*(4.04*FT+.004), BD+1.1, Z(f), 'x+' if sg > 0 else 'x-', .11) for f in (51.9,)]
    for sg in (1, -1): B.tube([(sg*(4.04*FT+.07), BD+.62, Z(f)) for f in (55.1, 52.0)], .016, 6, 'grey'); [B.tube([(sg*4.04*FT, BD+.62, Z(f)), (sg*(4.04*FT+.07), BD+.62, Z(f))], .012, 5, 'grey') for f in (55.1, 54.1, 53.0, 52.0)]; B.rungs(sg*(4.04*FT), BD+.3, CT-.05, Z(54.75), 'x+' if sg > 0 else 'x-', .34, .3, .09)


def side_(o, sg): return o if sg > 0 else [(-x, z) for x, z in reversed(o)]


# ---- her shears and masts -----------------------------------------------------------------------------------------------------------
LAMP = (-.62, y(36.3), Z(55.15))
def shears(out):
    S = P('Shears'); out.append(S); zf, za = Z(52.75), Z(53.9); r = table([(BD, .43), (CT, .37), (y(41), .275), (y(47.0), .175)])
    for z in (zf, za):
        n = 14; S.lathe([(r(lerp(BD, ST-.1, i/n)), lerp(BD, ST-.1, i/n)) for i in range(n+1)]+[(.2, ST-.1), (.205, ST-.02), (.19, ST), (.125, ST), (.12, ST-.06), (.0, ST-.06)], 0, 0, z, 'y', 36, 'grey')
        for h in (35.4, 37.2, 39.4, 41.6, 43.4, 45.2): S.lathe([(r(y(h))-.01, -.04), (r(y(h))+.014, -.03), (r(y(h))+.014, .03), (r(y(h))-.01, .04)], 0, y(h), z, 'y', 36, 'grey')
        S.lathe([(.47, 0), (.47, .03), (.39, .1)], 0, CT+.02, z, 'y', 32, 'grey'); S.bolts(14, .435, 0, CT+.05, z, r=.013)
        for a in (.6, 2.54, -.6, -2.54): S.tube([(r(v)*1.012*math.sin(a), v, z+r(v)*1.012*math.cos(a)) for v in [lerp(CT+.1, ST-.25, i/5) for i in range(6)]], 1, mat='grey', sq=(.05, .012))
    # steps up her forward one's face and her after one's back
    for z, d in ((zf, 1), (za, -1)):
        for k in range(12): v = CT+.25+.3*k; c = z+d*(r(v)-.01); S.tube([(-.13, v, c-d*.02), (-.13, v, c+d*.11), (.13, v, c+d*.11), (.13, v, c-d*.02)], .012, 5, 'grey')
    # flat ties between the two, the shelf forward, the bridle at their heads
    for h, w in ((37.35, .34), (40.4, .3), (43.6, .26), (46.7, .24)): S.cube(2*w, .035, zf-za, 0, y(h), (zf+za)/2, 'grey'); [S.cube(.03, .1, zf-za, q*w, y(h), (zf+za)/2, 'grey') for q in (-1, 1)]
    S.prism([(.24, zf+.1), (.2, zf+.62), (.06, zf+.74), (-.06, zf+.74), (-.2, zf+.62), (-.24, zf+.1)], y(43.55), y(43.68), 'grey'); S.side([(zf+.1, y(43.55)), (zf+.6, y(43.55)), (zf+.1, y(42.4))], .025, 0, mat='grey')
    S.lathe([(.05, 0), (.05, .1), (.075, .12), (.075, .3), (.05, .34), (0, .35)], 0, y(43.68), zf+.55, 'y', 16, 'grey'); S.lathe([(.078, .14), (.078, .28)], 0, y(43.68), zf+.55, 'y', 16, 'glass')                                    # her masthead light
    S.lathe([(0, 0), (.1, .02), (.2, .09), (.22, .15), (.19, .16), (.05, .15), (.05, .24), (.07, .27), (.05, .34), (0, .35)], .0, y(45.4), zf+.42, 'y', 20, 'dark'); S.beam((0, y(45.4), zf+.12), (0, y(45.4), zf+.42), .06, .06, 'grey')          # a listening aerial's bowl
    # her lookouts' perches: one each side of the after shear and one of the forward, their hoops and kneerails
    for sg in (1, -1):
        zc = (zf+za)/2; v = y(37.35)+.02; o = [(sg*.3, zc-.62), (sg*.62, zc-.62), (sg*.98, zc-.38), (sg*1.06, zc), (sg*.98, zc+.38), (sg*.62, zc+.62), (sg*.3, zc+.62)]
        S.prism(o, v-.03, v, 'grey'); slats(S, o, v, (), .055, .08, 'grey'); S.tube([(x, v-.015, z) for x, z in o], .025, 6, 'grey', closed=True); [S.rod((sg*.95, v-.03, zc+e), (sg*.36, v-.72, zc+e*1.2), .024, 6, 'grey') for e in (-.34, .34)]
        for h in (.5, .98): S.tube([(sg*.2, v+h, zc-.72), (sg*.7, v+h, zc-.68), (sg*1.08, v+h, zc-.4), (sg*1.16, v+h, zc), (sg*1.08, v+h, zc+.4), (sg*.7, v+h, zc+.68), (sg*.2, v+h, zc+.72)], .021 if h > .6 else .016, 7, 'grey')
        [S.tube([(sg*x, v, zc+z), (sg*x*1.09, v+.98, zc+z*1.06)], .018, 6, 'grey') for x, z in ((.66, -.64), (1.02, -.36), (1.02, .36), (.66, .64))]
        S.tube([(sg*.24, CT+.1, za-.25), (sg*.2, y(40), za-.2), (sg*.13, y(46.4), za-.13)], .02, 6, 'dark'); S.tube([(sg*.33, CT+.1, zf-.1), (sg*.26, y(40), zf-.08), (sg*.17, y(46.2), zf-.05)], .016, 6, 'dark')
    # the surface search set: its mast up through three bearings, its dish
    zs = Z(54.72); S.tube([(0, BD+.1, zs), (0, y(47.1), zs)], .085, 16, 'grey')
    for h in (36.2, 40.2, 43.4, 46.2): S.box(.26, .1, .24, 0, y(h), zs, .02, 'grey'); S.box(.12, .09, abs(zs-za)-.2, 0, y(h), (zs+za)/2-.05, .012, 'grey')
    with S.at(T(0, y(47.1), zs) @ RY(2.45)):
        S.lathe([(.13, 0), (.14, .05), (.12, .16), (0, .17)], ax='y', seg=20, mat='grey'); S.box(.16, .3, .16, 0, .28, -.02, .02, 'grey'); W_, H_ = 13, 7; g = lambda i, j: ((lerp(-1, 1, i/W_)), (lerp(-1, 1, j/H_)))
        V = []
        for t in (0, -.018): V += [(.42*a*(1-.1*b*b), .42+.24*b*(1-.12*a*a), .24*a*a+.1*b*b-.08+t) for j in range(H_+1) for i in range(W_+1) for a, b in (g(i, j),)]
        w = W_+1; N = w*(H_+1); Q = [(j*w+i, j*w+i+1, (j+1)*w+i+1, (j+1)*w+i) for j in range(H_) for i in range(W_)]; S.add(V, Q+[tuple(N+k for k in reversed(q)) for q in Q], 'grey'); rim = [i for i in range(w)]+[j*w+W_ for j in range(1, H_+1)]+[H_*w+i for i in range(W_-1, -1, -1)]+[j*w for j in range(H_-1, 0, -1)]; S.tube([V[i] for i in rim], .014, 5, 'grey', closed=True)
        S.tube([(0, .2, .0), (0, .26, .28), (0, .4, .3)], .02, 7, 'dark'); S.box(.09, .06, .06, 0, .42, .28, .01, 'dark'); [S.beam((q*.2, .42, -.06), (0, .3, -.08), .025, .025, 'grey') for q in (-1, 1)]
    # her direction finder's loop on the after shear's back
    S.ring(.2, .026, 0, y(44.6), zs-.38, 'x', 28, 8, 'dark'); S.box(.09, .16, .09, 0, y(44.6)-.27, zs-.38, .012, 'grey'); S.beam((0, y(44.6)-.33, zs-.38), (0, y(43.4), zs), .05, .05, 'grey')
    # the bracket her signal lamp stands on
    x, v, z = LAMP; S.lathe([(.14, -.05), (.14, 0), (0, 0)], x, v, z, 'y', 18, 'grey'); S.beam((x, v-.06, z), (-.1, v-.32, za-.2), .06, .08, 'grey'); S.beam((x, v-.06, z), (-.2, v-.05, za-.12), .04, .05, 'grey')
    # her air search mast on its own support, its steps, its aerial, the gaff her colours fly from
    zd = Z(56.62); rr = table([(BD, .27), (y(37), .2), (y(45), .12)]); n = 10; S.lathe([(rr(lerp(BD, y(45.2), i/n)), lerp(BD, y(45.2), i/n)) for i in range(n+1)]+[(.15, y(45.2)), (.15, y(45.5)), (.08, y(45.7)), (.07, y(50.4)), (.05, y(50.5)), (0, y(50.5))], 0, 0, zd, 'y', 28, 'grey')
    S.lathe([(.36, 0), (.36, .03), (.29, .08)], 0, BD+.02, zd, 'y', 28, 'grey'); S.bolts(12, .325, 0, BD+.05, zd, r=.012); [S.lathe([(rr(y(h))-.005, -.035), (rr(y(h))+.012, -.025), (rr(y(h))+.012, .025), (rr(y(h))-.005, .035)], 0, y(h), zd, 'y', 28, 'grey') for h in (32.5, 35.5, 38.5, 41.5, 44)]
    for k in range(14): v = BD+.5+.3*k; c = zd-rr(v)+.01; S.tube([(-.12, v, c), (-.12, v, c-.1), (.12, v, c-.1), (.12, v, c)], .011, 5, 'grey')
    S.lathe([(.055, 0), (.1, .06), (.1, .16), (.04, .24), (.04, .3), (0, .3)], 0, y(50.4), zd, 'y', 16, 'dark')
    for q in (-1, 1):
        S.tube([(0, y(50.95), zd), (q*.62, y(50.95), zd)], .022, 7, 'grey'); S.tube([(0, y(50.95), zd-.12), (q*.62, y(50.95), zd-.12)], .016, 6, 'grey') if q > 0 else S.tube([(0, y(50.95), zd-.12), (-.62, y(50.95), zd-.12)], .016, 6, 'grey'); S.lathe([(0, -.04), (.035, 0), (0, .04)], q*.62, y(50.95), zd, 'x', 10, 'dark')
    g0, g1 = Vector((0, y(41.2), zd-.14)), Vector((0, y(45.6), zd-1.35)); S.tube([g0, g1], .028, 8, 'grey'); S.lathe([(0, -.04), (.045, 0), (0, .05)], *g1, 'y', 12, 'grey'); S.rod(tuple(g1), (0, BD+.9, zd-1.0), .007, 3, 'rail')
    # whips at the after rail, their insulators
    for sg, h in ((1, 5.2), (-1, 4.0)): x, z = sg*4.9*FT, Z(58.3); S.box(.12, .1, .12, x, BD+.06, z, .012, 'grey'); S.lathe([(.05, .1), (.035, .16), (.055, .2), (.035, .24), (.055, .28), (.03, .34), (.02, .4), (.012, h), (0, h)], x, BD, z, 'y', 9, 'grey')


# ---- what is under water ------------------------------------------------------------------------------------------------------------------
SCREW = (6.1, 6.75, 128.5)
def stern(out):
    K = P('Stern_Gear'); K.solid = True; out.append(K); rx = Z(131.4)
    for sg in (1, -1):
        A, B_v = Vector((sg*4.45*FT, y(7.75), Z(108.5))), Vector((sg*SCREW[0]*FT, y(SCREW[1]), Z(SCREW[2])+.1)); u = (B_v-A).normalized(); at_ = lambda f: A+(B_v-A)*((F(f)-F(108.5))/(F(SCREW[2])-F(108.5)))
        K.tube([A, B_v], .105, 16, 'hull'); q = next(f for f in [109+.1*k for k in range(150)] if hull_((at_(f).y-y(0))/FT, F(f))*FT < abs(at_(f).x)-.1); K.tube([at_(q-3), at_(q-.4), at_(q+.5), at_(q+1.1)], .2, 18, 'hull'); K.tube([at_(q+1.1), at_(q+1.3)], .15, 16, 'hull')
        c = at_(126.9); K.tube([c+u*.46, c+u*.4, c-u*.4, c-u*.46], .235, 20, 'hull'); K.lathe([(.2, 0), (.24, .02), (.24, .06), (.2, .08)], *(c+u*.47), 'z', 20, 'hull')
        for h, w in ((14.4, 5.0), (9.7, 1.0)):                      # the arms of her shaft's bracket, up and in
            e = Vector((sg*w*FT, y(h), c.z)); foil(K, c, e, .62, .085)
        # her stern planes, tapering to round tips, hung on their stock through the heel
        def pl(t):
            x = lerp(.32, 7.85*FT, t); z1 = lerp(Z(130.6), Z(130.75), t) if t < .9 else Z(130.75)-.42*((t-.9)/.1)**2; z0 = lerp(Z(133.3), Z(134.75), min(1, t/.35)) if t < .9 else Z(134.75)+.42*((t-.9)/.1)**2; th = lerp(.15, .075, t)*(1 if t < .9 else math.sqrt(max(.03, 1-((t-.9)/.1)**2))); prof = [(s, 1.4845*math.sqrt(s)-.63*s-1.758*s*s+1.4215*s**3-.5075*s**4) for s in (0, .03, .1, .24, .45, .7, .9, 1)]
            hf = [(z1-(z1-z0)*s, th*2*k) for s, k in prof]; return [(sg*x, y(7.35)+k, z) for z, k in hf]+[(sg*x, y(7.35)-k, z) for z, k in reversed(hf[1:-1])]
        K.loft([pl(t) for t in (0, .12, .24, .35, .5, .7, .9, .94, .97, .99, 1.0)], 'hull'); K.cyl(.13, .7, sg*.3, y(7.35), Z(131.4), 'x', 16, .02, 'hull')
        # her sound gear's low domes under her bow are drawn up; the guards before her planes
        K.tube([(sg*4.3*FT, y(12.6), Z(127.2)), (sg*6.9*FT, y(11.3), Z(129.5)), (sg*7.4*FT, y(8.4), Z(130.35))], .05, 10, 'hull') if False else None
    K.side([(Z(123.6), y(9.4)), (Z(124.9), y(8.3)), (Z(126.2), y(7.75)), (Z(127.4), y(6.6)), (Z(128.6), y(5.1)), (Z(131.95), y(5.3)), (Z(131.95), y(6.6)), (Z(130.2), y(8.4)), (Z(129.6), y(10.9)), (Z(127), y(11))][::-1], .26, 0, mat='hull', c=.06)
    H = P('Rudder'); H.solid = True; out.append(H)
    te = [(y(.25), Z(134.9)), (y(.7), Z(135.2)), (y(1.4), Z(135.3)), (y(9.6), Z(135.3)), (y(10.8), Z(134.9))]; le = [(y(.25), Z(131.0)), (y(1.4), Z(130.2)), (y(3.2), Z(129.4)), (y(4.7), Z(128.9)), (y(4.95), Z(128.95)), (y(5.0), Z(132.05)), (y(9.6), Z(132.05)), (y(10.8), Z(132.05))]
    rudder(H, le, te, .2, n=26); H.lathe([(.12, y(4.9)), (.12, y(11.2))], 0, 0, Z(132.15), 'y', 16, 'hull')
    # bilge keels, her intakes, the bars over them
    from parts import bilge_keel
    bilge_keel(K, L, Z(97.5), Z(43), table([(Z(98), y(8.5)), (Z(88), y(6.4)), (Z(79), y(4.4)), (Z(70), y(3.4)), (Z(60), y(3.1)), (Z(52), y(3.4)), (Z(43), y(4.9))]), .34)


def outline(p, sg, X0, X1, h0, h1, r=.014, mat='dark', c=.35):
    """The joint round a door in her plating, laid to her side."""
    n = 5; q = []
    for cx, ch, a0 in ((X1-c, h1-c, 0), (X0+c, h1-c, pi/2), (X0+c, h0+c, pi), (X1-c, h0+c, 3*pi/2)): q += [(cx+c*math.cos(a0+pi/2*k/4), ch+c*math.sin(a0+pi/2*k/4)) for k in range(5)]
    e = []
    for a, b in zip(q, q[1:]+q[:1]): m = max(1, int(math.dist(a, b)/.6)); e += [(lerp(a[0], b[0], i/m), lerp(a[1], b[1], i/m)) for i in range(m)]
    p.tube([at(X, h, sg, r*.75) for X, h in e], r, 5, mat, closed=True)


def ends(out):
    """On her side at both ends of her: her tubes' doors, the holes her bow floods by, her anchor, her bow planes folded up."""
    E = P('Side_Gear'); out.append(E); xo = lambda px: 14-(px-1028)/17.77; ho = lambda py: (748.5-py)/17.77
    xs = lambda px: 305.5-(px-67)/17.77; hs = lambda py: (715.5-py)/17.77
    for sg in (1, -1):
        for a, b, c, d in ((1158, 944, 502, 465), (1143, 947, 552, 513), (1080, 952, 605, 566)): outline(E, sg, max(STEM(max(6.1, ho(c)))+1.0, xo(a)), xo(b), ho(c), ho(d))
        for a, b, c, d in ((228, 100, 438, 405), (228, 104, 495, 458)): outline(E, sg, xs(a), xs(b), hs(c), hs(d))
        for px in (977, 1013, 1048, 1083, 1121, 1156, 1192, 1227): hole(E, xo(px), ho(436), sg, .2, .19); hole(E, xo(px), ho(451), sg, .15, .05)
        for px in (755, 795): hole(E, xo(px), ho(405), sg, .24, .12)
        for f, h, r in ((86.5, 20.35, .27), (96.5, 20.35, .27)): E.push(frame_on(F(f), h, sg)); E.lathe([(r, -.01), (r, .02), (r-.03, .026), (0, .026)], ax='z', seg=26, mat='hull'); E.bolts(8, r-.06, 0, 0, .026, ax='z', r=.014); E.pop()
        plane(E, sg)
        # draught marks, forward and aft
        for k in range(9): h = 16+k*.95; [E.cube(.012, .15, .1, *at(F(9.3) if h < 24 else F(9.3), h, sg, .004), 'white')] if False else None
        # eyes and rungs up her side abreast her hatches
        for f in (30.4, 105.2):
            for k in range(3): E.push(frame_on(F(f), 20.7+1.0*k if f > 100 else 18.6+1.6*k, sg)); E.tube([(-.15, 0, -.02), (-.15, 0, .09), (.15, 0, .09), (.15, 0, -.02)], .014, 5, 'grey'); E.pop()
    # her anchor, hove up in its recess to port
    E.push(frame_on(F(11.3), 20.6, 1)); E.plate(rrect(-.62, -.72, .62, .66, .12, 4), .02, m=T(0, 0, .004), c=.004, mat='dark'); [E.tube([(q*.63, -.72, .015), (q*.63, .66, .015)], .03, 6, 'hull') for q in (-1, 1)]; E.beam((0, .7, .1), (0, -.42, .14), .13, .12, 'dark'); E.ring(.1, .03, 0, .62, .12, 'z', 16, 6, 'dark'); E.side([(.04, -.62), (.24, -.6), (.24, -.36), (.04, -.32)], .86, 0, mat='dark')
    for q in (-1, 1): E.plate([(-.13, 0), (.13, 0), (.11, .52), (0, .8), (-.11, .52)], .07, m=T(q*.36, -.5, .2) @ RZ(-q*.1), c=.01, mat='dark')
    E.pop()


def hole(p, X, h, sg, a, b):
    """A flooding hole in her bow: its rim, dark inside."""
    p.push(frame_on(X, h, sg)); c = [(max(0, a-b)*(1 if math.cos(t) >= 0 else -1)+b*math.cos(t), b*math.sin(t)) for t in [2*pi*(k+.5)/20 for k in range(20)]] if a > b else [(a*math.cos(t), b*math.sin(t)) for t in [2*pi*k/20 for k in range(20)]]
    p.add([(u, v, .006) for u, v in c], [tuple(range(20))], 'black'); p.tube([(u, v, .003) for u, v in c], .016, 6, 'hull', closed=True); p.pop()


def plane(p, sg):
    """A bow plane folded up against her side: its blade, the pocket's edge behind it, its hinge and the horn that swings it."""
    X = table([(17.7, 32.4), (18.6, 32.2), (25.3, 36.2)]); Y_ = table([(17.7, 38.0), (18.4, 40.8), (19.2, 41.5), (24.8, 41.5), (25.3, 41.0)])
    prof = [(s, 1.4845*math.sqrt(s)-.63*s-1.758*s*s+1.4215*s**3-.5075*s**4) for s in (0, .03, .1, .24, .45, .7, .9, 1)]; R = []
    for h in (17.75, 18.1, 18.6, 19.4, 20.6, 22.0, 23.4, 24.6, 25.1, 25.3):
        a, b = X(h), Y_(h); th = lerp(.3, .14, (h-17.75)/7.55)*(1 if 18 < h < 25 else .55); q = []
        for s, k in prof: c = lerp(a, b, s); q.append((c, k*th))
        base = max(side(h, c) for c in (a, (a+b)/2, b)); g = lambda c, o: (sg*(lerp(side(min(h, 24.6), c), base, .5)*FT+.2+o), y(h), ZX(c)); R.append([g(c, k) for c, k in q]+[g(c, -k) for c, k in reversed(q[1:-1])])
    p.loft(R if sg > 0 else [r[::-1] for r in R], 'hull')
    for c in (33.6, 36.9): o = at(c, 17.7, sg, .1); p.box(.34, .42, .5, *o, .05, 'hull')
    a, b = at(33.0, 17.65, sg, .16), at(37.6, 17.65, sg, .16); p.tube([a, b], .12, 14, 'hull')
    outline(p, sg, 31.4, 42.3, 17.2, 25.0, .02, 'hull', .8)


def build():
    out = []; H = P('Hull'); H.solid = True; out.append(H); shell(H); H.crease = 38
    gear(out); lines(out); fairwater(out); bridge(out); shears(out); stern(out); ends(out)
    return out, stand(out, SEATS, KINDS)


FZ = Z(53)
VIEWS = {'port': ((62, 14, 34), (0, 1, 2), 48), 'beam': ((78, 6, 0), (0, 2, 0), 64), 'bow': ((13, 6, 62), (0, 1.5, 36), 38), 'stern': ((12, 6, -62), (0, 1, -36), 36), 'sail': ((13, 8.5, FZ+13), (0, 5.4, FZ), 42), 'sailaft': ((-9, 9.5, FZ-14), (0, 5.4, FZ-1), 42), 'top': ((0.01, 60, 5), (0, 0, 5), 84), 'under': ((14, -6, -52), (0, -3.5, -38), 38), 'side': ((9, 3.6, 21), (1, 1.6, 21), 46), 'nose': ((7, 4.0, 52), (0, 1.8, 42), 42), 'bridge': ((4.6, 9.2, FZ+7.5), (0, 5.0, FZ+1), 46), 'deck': ((3.0, 5.2, 34), (0, 2.0, 24), 50)}
