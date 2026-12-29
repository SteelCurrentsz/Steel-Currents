"""Steel Currents: Naval Battles. What the Amagi carries amidships and aft: the long house over her boiler rooms, her uptakes gathered
into one trunk that climbs back into a single raked funnel, the light guns' deck round it, and her after tower with its mast and derrick.
Laid out, as her bridge is (amagi_bridge.py), on a picture the owner gave of a detailed model of her: heights and places were read back
through the camera that took it, shapes were looked at only, and every plate is drawn here.
Metres: x to port, z ahead of her middle, y over her waterline. The funnel and what stands about it are set back by FDZ."""
import mutsu_bridge as mb
from amagi_bridge import *
import amagi_bridge as ab
from kitship import *
from fine import *

FDZ = -2.0
HR, AAD = 10.9, 16.5                                                                      # the long house's roof, the light guns' deck
low = lambda z: 24.4-.26*(z-1.6)                                                            # the trunk's sloping head
upp = lambda z: 25.5-.247*(z-1.2)                                                           # the collar over it
cap = lambda z: 28.0+.159*(z-1.7)                                                            # the funnel's lip


def moved(out, T_, d):
    def back(q):
        if isinstance(q, (tuple, list)): return (q[0], q[1], q[2]+d) if len(q) == 3 and all(isinstance(v, (int, float)) for v in q) else type(q)(back(v) for v in q)
        return q
    for p in T_: p.V = [(x, y, z+d) for x, y, z in p.V]; p.rec = [(r[0], *map(back, r[1:])) for r in p.rec]
    out.extend(T_)


# ---- the long house ----------------------------------------------------------------------------------------------------------------------------------------------
HO_ = [(2.6, -4.6), (4.4, -4.4), (5.0, -3.4), (5.9, 1.8), (6.0, 14.6), (5.8, 19.6), (5.4, 20.72)]
AG = [(-3.9, HR, -2.6), (-5.1, HR, .6)]
def house(out, U):
    B = P('Funnel_House'); B.crease = 32; out.append(B); o = [HO_[0]]+rnd(HO_, 1)[1:-1]+[HO_[-1]]; f = mirror(o); y0 = 6.5; B.prism(f, y0, HR-.1, 'grey', top=False, bottom=False); deckp(B, o, HR, .1, .66); [B.tube([(x, y, z) for x, z in outset(S_(o, s), .012)], r, 5, 'grey') for s in (1, -1) for y, r in ((y0+.2, .05), (8.6, .02), (HR-.12, .04))]; seamed(B, o, y0+.2, HR-.14, 1.5)
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for k, t in enumerate(run_(1.6, L_.L-1.2, 1.5)): pat(B, L_.frame(g(t), 0, .02), lambda: B.port(0, 9.45, 0, 'z+', .17) if k % 3 else (pat(B, T(0, 9.4, 0), lambda: louvre(B, 1.0, .8)) if k % 2 else B.door(0, y0+.25, 0, 'z+', .72, 1.65)))
        # her after part walled for the light guns, a step down in the wall to the rails forward
        w = between(o, -9, 1.6); h = [1.15 if z < 1.2 else .35 for x, z in w]; q = S_(w, s); ab.ramp(B, q, HR-.1, [HR+v for v in (h if s > 0 else h[::-1])]); lines_on(B, S_(between(o, 1.7, 30), s), HR, every=1.5, wires=2)
        for x, _, z in AG: B.lathe([(.7, 0), (.7, .05), (.62, .06), (0, .06)], -s*x, HR-.02, z, 'y', 28, 'grey')
        B.locker(s*3.0, HR, -3.6, .9, .75, .45, pi, 'grey'); B.locker(s*4.9, HR, 3.4, .9, .7, .42, s*pi/2, 'grey'); mushroom(B, s*4.7, HR, 7.2, .34, .95); mushroom(B, s*4.9, HR, 11.8, .4, 1.1); cowl(B, s*4.6, HR, 9.4, 0, .32, 1.6); hosereel(B, s*4.9, HR, 17.0, s*pi/2, .38, .6); hatch(B, s*4.7, HR, 14.6, .8, 1.1)
        pat(B, L_.frame(g(12.2), 0, .0), lambda: B.rungs(0, y0+.3, HR+.05, .02, 'z+', .42, .33, .13))
    B.wall([(-2.6, -4.6), (2.6, -4.6)], HR-.1, HR+1.15, .05)


# ---- the trunk and the funnel ----------------------------------------------------------------------------------------------------------------------------------------
def off_(r, d):
    """A closed ring of points spread by d in plan."""
    n = len(r); o = []
    for i, (x, y, z) in enumerate(r):
        a, b = r[i-1], r[(i+1) % n]; u, v = b[0]-a[0], b[2]-a[2]; l = math.hypot(u, v) or 1; q = 1 if (sum(r[j-1][0]*r[j][2]-r[j][0]*r[j-1][2] for j in range(n)) > 0) else -1; o.append((x+q*v/l*d, y, z-q*u/l*d))
    return o


def trunk_ring(w, zc, zf, b, za=1.75, n=12):
    """Her trunk's plan at a level: square aft, flat sides, a front that goes from a round nose (b 0) to a face with corners (b 1)."""
    o = [(0, za), (w*.5, za), (w-.32, za), (w-.1, za+.1), (w, za+.34), (w, lerp(za, zc, .35)), (w, lerp(za, zc, .7)), (w, zc)]
    for i in range(1, n+1):
        t = i/n; a = pi/2*t; x1, z1 = w*math.cos(a), zc+(zf-zc)*math.sin(a); u = max(0, 1-(t-.12)/.88) if t > .12 else 1; x2 = (w-.14*t/.12) if t <= .12 else (w-.14)*u; k = .24*(zf-zc); z2 = zc+k*t/.12 if t <= .12 else zf-(zf-zc-k)*u**2; o.append((lerp(x1, x2, b), lerp(z1, z2, b)))
    o[-1] = (0, zf); return whole(o)


def pipe_ring(w, za, zb, zc, zf, n=11):
    """The funnel's own plan: flat flanks, round ends."""
    e = .72; a = [pi/2*i/n for i in range(n+1)]; return whole([(w*math.sin(t)**e, zb-(zb-za)*math.cos(t)**.9) for t in a]+[(w, lerp(zb, zc, .5))]+[(w*math.cos(t)**e, zc+(zf-zc)*math.sin(t)**.9) for t in a])


BOT, TOP = (2.62, 2.5, 5.7, 12.2, 15.9), (2.5, 1.75, 4.8, 9.8, 12.95)
def shaft(t, a=lambda z: low(z)-.9, b=lambda z: cap(z)-.02): return [(lerp(p[0], q[0], t), lerp(a(p[1]), b(q[1]), t), lerp(p[1], q[1], t)) for p, q in zip(pipe_ring(*BOT), pipe_ring(*TOP))]
def shaft_at(f):
    """The funnel's skin where a sloping plane y = f(z) cuts it."""
    r = []
    for p, q in zip(shaft(0), shaft(1)):
        a, b = 0.0, 1.0
        for _ in range(30): m = (a+b)/2; y, z = lerp(p[1], q[1], m), lerp(p[2], q[2], m); a, b = (m, b) if y < f(z) else (a, m)
        r.append(tuple(lerp(u, v, a) for u, v in zip(p, q)))
    return r


RINGS = [(9.45, 3.35, 18.0, 25.4, 0), (10.85, 3.35, 18.0, 25.4, 0), (12.0, 3.35, 17.9, 25.2, 0), (13.0, 3.32, 17.7, 24.65, .05), (13.8, 3.3, 17.5, 23.9, .12), (14.6, 3.3, 17.2, 22.9, .25), (15.4, 3.3, 16.85, 21.5, .45), (16.2, 3.3, 16.45, 20.1, .7), (17.0, 3.3, 16.05, 19.0, .9), (18.0, 3.3, 15.55, 18.0, 1), (19.4, 3.3, 14.8, 17.2, 1)]
PIPES = [((27.4, 4.4), (26.7, 4.9), (24.6, 5.4)), ((27.2, 5.6), (26.3, 6.2), (24.1, 6.8)), ((27.8, 7.9), (27.1, 8.5), (23.3, 9.6)), ((27.9, 8.9), (25.7, 9.8), (25.0, 11.0), (22.9, 11.7)), ((28.2, 9.9), (27.0, 10.3), (25.4, 12.0), (22.6, 12.9)), ((28.3, 10.7), (27.0, 11.1), (25.8, 12.5), (22.2, 13.6))]
def funnel(out):
    A = P('Trunk'); A.crease = 30; out.append(A); R = [[(x, y, z) for x, z in trunk_ring(w, zc, zf, b)] for y, w, zc, zf, b in RINGS]; R.append([(x, low(z), z) for x, z in trunk_ring(3.3, 14.2, 16.75, 1)]); A.loft(R, 'grey', caps=False)
    # laps round her sides, a bead down each corner, butts between
    for y in (12.4, 14.0, 15.6): i = max(j for j in range(len(RINGS)) if RINGS[j][0] <= y); t = (y-RINGS[i][0])/(RINGS[i+1][0]-RINGS[i][0]); A.tube([tuple(lerp(u, v, t) for u, v in zip(p, q)) for p, q in zip(off_(R[i], .006), off_(R[i+1], .006))], .02, 4, 'grey', closed=True)
    A.tube(off_(R[1], .02), .06, 6, 'grey', closed=True); n = len(R[0])
    for j in (4, 7, n-4, n-7): A.tube([r[j] for r in off_rows(R, .004)], .022, 4, 'grey')
    for s in (1, -1):
        for z in (3.6, 5.4, 7.2, 9.0, 10.8, 12.6, 14.2):
            y1 = low(z)-.15; A.push(T(s*3.31, 0, z) @ RY(s*pi/2)); strap(A, .13, y1-11.1, 0, (y1+11.1)/2, 0, .016); [stud(A, e, y, .016, .012, .012) for y in run_(11.3, y1-.1, .36) for e in (-.045, .045)]; A.pop()
        for y, z in ((12.6, 4.5), (12.6, 9.9)): pat(A, T(s*3.32, y, z) @ RY(s*pi/2), lambda: louvre(A, 1.1, .8))
        pat(A, T(s*3.32, 0, 6.3) @ RY(s*pi/2), lambda: A.door(0, HR+.1, .01, 'z+', .7, 1.6)); pat(A, T(s*3.32, 0, 11.7) @ RY(s*pi/2), lambda: A.door(0, HR+.1, .01, 'z+', .7, 1.6)); pat(A, T(s*3.32, 0, 13.4) @ RY(s*pi/2), lambda: A.rungs(0, HR+.2, AAD-.1, .02, 'z+', .42, .33, .14))
    # the trunk's flared lip, the plate that shuts it in to the funnel
    lip = R[-1]; q = shaft_at(low); up_ = lambda r, d: [(x, y+d, z) for x, y, z in r]; A.loft([lip, up_(off_(lip, .3), .3), up_(off_(lip, .34), .3), up_(off_(lip, .34), .22), up_(off_(lip, .02), -.1)], 'grey', caps=False); A.loft([up_(off_(lip, .3), .3), up_(off_(lip, -.02), .02), up_(off_(lip, -.25), -.35)], 'grey', caps=False)
    m = len(lip); lid = up_(off_(lip, -.25), -.35)
    A.add(lid, [tuple(range(m))[::-1]], 'dark')
    # the funnel itself, its laps, its collar on knees over the trunk's lip
    F = P('Funnel'); F.crease = 34; out.append(F); K = [shaft(t) for t in (0, .12, .3, .5, .7, .88, 1)]; F.loft(K, 'grey', caps=False); N = len(K[0])
    for t in (.42, .56, .7, .84): F.tube(off_(shaft(t), .004), .022, 5, 'grey', closed=True)
    for j in range(2, N, 4): F.tube([off_(shaft(t), .003)[j] for t in (.3, .5, .7, .9)], .013, 4, 'grey')
    q = shaft_at(upp); F.loft([up_(off_(shaft_at(lambda z: upp(z)+.3), .004), 0), up_(off_(q, .85), -.22), up_(off_(q, .9), -.24), up_(off_(q, .9), -.34), up_(off_(q, .84), -.34), up_(off_(q, .004), -.05)], 'grey', caps=False)
    for i in range(0, len(q), 2): a, b = q[i], off_(q, .82)[i]; F.add([(a[0], a[1]-.06, a[2]), (b[0], b[1]-.34, b[2]), (a[0], a[1]-.75, a[2])], [(0, 1, 2), (2, 1, 0)], 'grey')
    # her head: a deep black band, rolled rims, the plates across her mouth, the cage of bent bars and its fore and aft stringers
    d = shaft(1); band = shaft_at(lambda z: cap(z)-.62); F.loft([off_(band, .01), off_(band, .13), off_(d, .15), up_(off_(d, .1), .07), up_(off_(d, -.06), .07), up_(off_(d, -.1), -.1), off_(shaft_at(lambda z: cap(z)-3.0), -.14)], 'black', caps=False); F.add(off_(shaft_at(lambda z: cap(z)-3.0), -.14), [tuple(range(N))[::-1]], 'black'); F.tube(off_(band, .1), .045, 6, 'black', closed=True); F.tube(up_(off_(d, .12), .0), .045, 6, 'black', closed=True)
    half_w = lambda z: 2.42*(1-abs((z-(4.8 if z < 4.8 else 9.8 if z > 9.8 else z))/3.1)**2.2)**.5 if abs((z-(4.8 if z < 4.8 else 9.8 if z > 9.8 else z))/3.1) < 1 else 0; arch = lambda z, x: cap(z)+.06+.95*max(0, 1-(x/max(.2, half_w(z)))**2)**.55*min(1, half_w(z)/1.6)
    for z in run_(2.15, 12.6, .82): w = half_w(z); F.tube([(w*u, arch(z, w*u), z) for u in [math.sin(pi/2*k/7) for k in range(-7, 8)]], .036, 6, 'black'); F.beam((-w, cap(z)-.35, z), (w, cap(z)-.35, z), .05, .22, 'black')
    for u in (-.78, -.42, 0, .42, .78): F.tube([(half_w(z)*u, arch(z, half_w(z)*u)+.02, z) for z in run_(2.15, 12.6, .82)], .03, 6, 'black')
    F.beam((0, cap(2)-.35, 2.0), (0, cap(12.7)-.35, 12.7), .05, .24, 'black')
    # the steam pipes up her flanks, bent aft under her lip, each with its lagged foot over the collar
    for s in (1, -1):
        for i, p in enumerate(PIPES):
            r = (.1, .1, .13, .12, .13, .09)[i]; X = lambda y, z: skin_x(y, z)+r*.9; P_ = [(s*X(y, z), y, z) for y, z in p]; F.tube(P_, r, 12, 'grey'); [F.lathe([(0, -r*1.02), (r*.7, -r*.7), (r, 0), (r*.7, r*.7), (0, r*1.02)], *c, 'y', 12, 'grey') for c in P_[1:-1]]
            b = P_[-1]; e = (b[0], low(b[2])-.2, b[2]+.3); F.tube([b, e], r, 12, 'grey'); y = upp(b[2])+.75; F.box(r*2+.1, 1.0, r*2+.1, s*(X(y, b[2])+.0), y, b[2]-.05, .03, 'grey'); F.lathe([(r+.05, -.08), (r+.05, .08)], *P_[0], 'y', 12, 'black')
        # sirens on a shelf at the collar's fore end
        F.lathe([(.1, 0), (.1, .5), (.17, .75), (.17, .86), (0, .86)], s*.6, upp(16.2)-.1, 16.2, 'y', 14, 'brass'); F.lathe([(.05, 0), (.07, .5), (.17, .78), (.15, .78), (.05, .5)], s*1.15, upp(16.0), 15.95, 'y', 14, 'brass')
    with F.at(T(0, 0, 2.2) @ RY(pi) @ RX(-.02)): fn.cage(F, T(0, 0, .0), 25.6, 27.6, .42, .16, False)


def off_rows(R, d): return [off_(r, d) for r in R]
def skin_x(y, z):
    """How far out her funnel's flank stands at a height and place."""
    t = max(0, min(1, (y-low(z)+.9)/(cap(z)-low(z)+.9))); w, za, zb, zc, zf = (lerp(a, b, t) for a, b in zip(BOT, TOP)); k = (zb-z)/(zb-za) if z < zb else (z-zc)/(zf-zc) if z > zc else 0; return w*max(0, 1-min(1, k)**2.22)**.4


# ---- the light guns' deck, the sights on their posts, the lamps, the stages abaft ---------------------------------------------------------------------------------------------------------
ED = [(3.28, 2.0), (4.05, 2.2), (4.05, 14.3), (4.5, 15.2), (6.1, 17.8), (6.3, 20.6), (6.2, 25.6), (5.2, 28.6)]
A25F = [(4.85, 20.6, 1.5), (4.85, 24.4, 1.45), (3.5, 27.2, 1.0)]
LAMP2 = [(4.55, 6.7), (4.55, 10.7)]
def decks(out, L_):
    A = P('Lower_Platforms_Aft'); A.crease = 32; out.append(A); o = ED[:2]+rnd(ED[1:], 1)[1:]; f = o+[(-x, z) for x, z in reversed(o)]+[(-3.28, 19.4), (3.28, 19.4)]; A.prism(f, AAD-.1, AAD-.002, 'grey', top=False); A.prism(f, AAD-.002, AAD, 'deck', bottom=False); tread(A, f, AAD, .66)
    for s in (1, -1):
        e = S_(o[1:], s); A.wall(e, AAD-.5, AAD-.05, .05); A.tube([(x, AAD-.5, z) for x, z in e], .04, 5, 'grey'); A.tube([(x, AAD-.02, z) for x, z in e], .045, 5, 'grey'); lines_on(A, e, AAD, every=1.25, wires=2)
        for z in run_(3.0, 14.2, 1.6): knee(A, (s*3.28, z), (s*4.0, z), AAD-.1, .7, .045, True, .1)
        [A.beam((-6.2, AAD-.28, z), (6.2, AAD-.28, z), .09, .34, 'grey') for z in (21.4, 23.6, 25.8, 27.6)] if s > 0 else None; [A.beam((s*x, AAD-.28, 19.6), (s*x, AAD-.28, 28.4), .09, .34, 'grey') for x in (2.2, 4.4)]
        # what holds it up: posts off the long house's edge and off the bridge's deckhouse, one upright and one raked
        for a, b in (((5.6, HR, 17.2), (5.75, AAD-.45, 17.6)), ((5.2, HR, 18.6), (5.7, AAD-.45, 22.6)), ((3.9, HR, 18.8), (4.0, AAD-.45, 19.8))): A.tube([(s*a[0], a[1], a[2]), (s*b[0], b[1], b[2])], .17, 14, 'grey'); A.lathe([(.36, 0), (.36, .05), (.2, .2)], s*a[0], a[1], a[2], 'y', 16, 'grey'); A.lathe([(.18, -.25), (.34, 0)], s*b[0], b[1], b[2], 'y', 16, 'grey')
        # the guns' rings, their lockers, the eight-sided tub forward
        for i, (x, z, _) in enumerate(A25F): A.lathe([(.86, 0), (.86, .05), (.76, .06), (0, .06)], s*x, AAD-.02, z, 'y', 30, 'grey')
        x, z = A25F[2][:2]; q = [(s*(x+1.42*math.sin(a)), z+1.42*math.cos(a)) for a in [s*(pi/8+pi/4*i) for i in range(-1, 6)]]; screen(A, q, AAD-.02, AAD+1.0, .7, plates=True)
        for x, z, a in ((2.7, 20.0, 0), (3.2, 21.75, 0), (5.8, 22.5, s*pi/2)): A.locker(s*x, AAD, z, .95, .85, .55, a, 'grey')
        # the two tall hooded sights side by side before her funnel
        x, z = 2.05, 23.6; r = 1.02; fb.drum(A, s*x, z, r, AAD, AAD+2.35, 38, (AAD+.6, AAD+1.6), 10); pat(A, T(s*x, AAD+.1, z) @ RY(pi), lambda: A.door(0, 0, r-.01, 'z+', .55, 1.5))
        with A.at(T(s*x, AAD+2.35, z) @ RY(s*pi/2)):
            pr = [(-.98, 0), (.98, 0), (.98, .42), (.74, 1.32)]+[(.74*math.cos(a)+.0, 1.32+.62*math.sin(a)) for a in [pi*i/12 for i in range(1, 12)]]+[(-.74, 1.32), (-.98, .5)]; A.loft([[(u*k, y, zz*(k if abs(u) > .9 else 1)) for zz, y in pr] for u, k in ((-.93, 1), (.93, 1))], 'grey', caps=True); [A.beam((u, .02, .99), (u, .42, .99), .05, .05, 'grey') for u in (-.93, .93)]
            with A.at(T(0, .87, .87) @ RX(-.262)): [(A.box(.74, .86, .06, u, 0, .02, .03, 'grey'), A.cube(.58, .7, .03, u, 0, .045, 'glass')) for u in (-.43, .43)]
            [A.tube([(u, y, zz*1.01) for zz, y in pr[2:-1]], .028, 5, 'grey') for u in (-.93, .93)]
    # the sights on posts hung off the ledge: the great rangefinder's drum, the open one ahead of it
    D = P('Funnel_Directors'); D.crease = 32; out.append(D)
    for s in (1, -1):
        for x, z, r, y0, y1, ft, k in ((6.05, 11.2, 1.45, 15.35, 18.75, 12.9, dict(arms=1.15)), (6.05, 14.75, 1.3, 15.0, 17.6, 15.9, dict(open_=True))):
            ab.sight_drum(D, s, x, z, r, y0, y1, pi/2, **k); D.tube([(s*5.45, HR, ft), (s*(x-.1), y0+.02, z+.1)], .2, 16, 'grey'); D.lathe([(.4, 0), (.4, .05), (.24, .22)], s*5.45, HR, ft, 'y', 18, 'grey'); D.lathe([(.22, -.35), (.7, 0)], s*(x-.1), y0+.01, z+.1, 'y', 20, 'grey'); pat(D, T(0, 0, z), lambda: D.front([(s*3.3, y0-1.0), (s*(x-.35), y0-.62), (s*(x-.35), y0-.15), (s*3.3, y0-.15)][::s], .08, 0, [[(s*(3.75+.5*j)+.14*math.cos(a), y0-.44+.14*math.sin(a)) for a in [2*pi*n/12 for n in range(12)]] for j in range(3)], mat='grey'))
    # the lamps' round stages on the trunk's shoulder, a ladder up to them
    C = P('Lamp_Stages'); C.crease = 32; out.append(C); y = 20.3
    for s in (1, -1):
        for x, z in LAMP2:
            a = [(3.25, z-1.5)]+[(x-.1+1.5*math.cos(t), z+1.5*math.sin(t)) for t in [lerp(-1.75, 1.75, i/18) for i in range(19)]]+[(3.25, z+1.5)]; q = S_(a, s); C.prism(q, y-.1, y-.002, 'grey', top=False); C.prism(q, y-.002, y, 'deck', bottom=False); tread(C, q, y, .6); lines_on(C, q[1:-1], y, every=.95, wires=3); C.tube([(u, y-.05, v) for u, v in q], .05, 6, 'grey'); C.loft([[(u, y-.1, v) for u, v in S_(a[1:-1], s)], [(s*lerp(abs(u), 3.3, .75), y-1.1, lerp(v, z, .55)) for u, v in S_(a[1:-1], s)]], 'grey', caps=False)
            C.lathe([(.66, 0), (.66, .08), (.5, .16), (.46, .9), (.64, 1.0), (.64, 1.1), (0, 1.1)], s*x, y, z, 'y', 30, 'grey'); L_.append(('sl_jpn110', s*x, y+1.1, z+FDZ, s))
        C.beam((s*4.3, y-.06, 8.2), (s*4.3, y-.06, 9.2), 1.3, .08, 'deck'); pat(C, T(s*3.75, 0, 8.7) @ RY(s*pi/2), lambda: C.rungs(0, AAD+.05, y+.9, .0, 'z+', .42, .33, .14))
    # the two stages abaft her trunk, one over the other on a post and its raked fellow, a light gun on each
    G = P('After_Stages'); G.crease = 32; out.append(G)
    for y in (19.45, 15.65):
        a = [(2.3, 1.72), (2.35, .6)]+[(2.35*math.cos(t), .4-2.6*math.sin(t)) for t in [pi/2*i/9 for i in range(1, 9)]]+[(0, -2.2)]; q = whole(a); G.prism(q, y-.1, y-.002, 'grey', top=False); G.prism(q, y-.002, y, 'deck', bottom=False); tread(G, q, y, .6); screen(G, q, y-.28, y+1.0, .75, plates=True); G.tube([(x, y-.28, z) for x, z in q], .035, 5, 'grey'); G.lathe([(.7, 0), (.7, .05), (.62, .06), (0, .06)], 0, y-.02, -.7, 'y', 28, 'grey'); [G.beam((s*1.4, y-.24, 1.7), (s*.7, y-.24, -1.6), .08, .26, 'grey') for s in (1, -1)]; G.locker(-1.4, y, .9, .8, .7, .42, 0, 'grey')
    [G.tube([(s*1.1, HR, -1.3), (s*1.1, 19.2, -1.3)], .13, 12, 'grey') for s in (1, -1)]; [G.tube([(s*1.7, HR, 1.2), (s*1.25, 15.4, -.9)], .13, 12, 'grey') for s in (1, -1)]; [G.lathe([(.3, 0), (.3, .05), (.16, .18)], s*x, HR, z, 'y', 14, 'grey') for s in (1, -1) for x, z in ((1.1, -1.3), (1.7, 1.2))]
    pat(G, T(0, 0, 1.72) @ RY(pi), lambda: (G.rungs(.0, HR+.1, 15.6, .02, 'z+', .42, .33, .14), G.rungs(1.0, 15.7, 20.3, .02, 'z+', .42, .33, .14)))


def midships(out, U, L_):
    T_ = []; house(T_, U); funnel(T_); decks(T_, L_); moved(out, T_, FDZ)


# ---- her after tower ---------------------------------------------------------------------------------------------------------------------------------------------------------------
G0, G1, G2, G3 = 10.1, 13.0, 16.4, 21.4
AGUN = (8.1, -9.0)
A0_ = [(2.6, -18.0), (3.4, -17.2), (3.4, -10.4), (3.0, -7.6)]
A1_ = [(2.3, -17.6), (2.9, -17.0), (2.9, -10.2), (2.4, -7.8)]
A2_ = [(2.0, -17.2), (2.5, -16.7), (2.5, -10.4), (2.0, -8.2)]
A3_ = [(1.4, -17.2), (1.7, -16.9), (1.7, -11.2), (1.4, -10.9)]
P0_ = [(2.6, -18.3), (3.9, -17.6), (4.6, -13.2), (5.0, -11.4)]
P1_ = [(2.6, -18.3), (3.8, -17.7), (4.1, -14.0), (3.7, -9.4), (2.7, -7.9), (1.2, -7.6)]
P2_ = [(2.2, -18.2), (3.6, -17.7), (3.9, -14.4), (3.4, -9.6), (2.6, -8.3), (1.1, -8.0)]
SD = [(3.35, -17.5, 1.3, 18.5, 21.4, 2.3, dict(arms=1.05)), (4.75, -12.7, 1.42, 18.7, 22.2, 1.45, dict(open_=True)), (2.95, -9.9, 1.12, 21.4, 23.8, 1.2, {})]
def after_tower(out, U):
    B = P('After_Tower'); B.crease = 30; out.append(B); y0 = 6.4
    for o, a, b in ((A0_, y0, G0-.1), (A1_, G0, G1-.1), (A2_, G1, G2-.1), (A3_, G2, G3-.1)):
        f = mirror(o); B.prism(f, a, b, 'grey', top=False, bottom=False); [B.tube([(x, y, z) for x, z in outset(S_(o, s), .012)], r, 5, 'grey') for s in (1, -1) for y, r in ((a+.12, .045), ((a+b)/2, .02), (b-.05, .03))]; seamed(B, o, a+.1, b-.05, 1.3)
        for s in (1, -1):
            l = Line(S_(o, s)); g = lambda t: t if s > 0 else l.L-t; [pat(B, l.frame(g(t), a+(1.75 if b-a < 5 else 3.1), .02), lambda: B.port(0, 0, 0, 'z+', .16)) for t in (2.0, 4.6, 6.6)]; pat(B, l.frame(g(3.3), a+.12, .01), lambda: B.door(0, 0, 0, 'z+', .7, 1.6)); pat(B, l.frame(g(5.6), a+1.5, .01), lambda: louvre(B, .8, .6))
        [pat(B, T(0, 0, o[0][1]) @ RY(pi), lambda: B.port(x, a+1.7, .02, 'z+', .15)) for x in (-1.0, 1.0)]; pat(B, T(0, 0, o[0][1]) @ RY(pi), lambda: B.door(0, a+.12, .02, 'z+', .66, 1.6))
    f = mirror([(x+.12, z) for x, z in A0_]); B.prism(f, G0-.1, G0-.002, 'grey', top=False); B.prism(f, G0-.002, G0, 'deck', bottom=False); [lines_on(B, S_([(2.7, -17.95), (3.45, -17.2), (3.45, -13.4)], s), G0, every=1.0, wires=3) for s in (1, -1)]; lines_on(B, [(-2.7, -17.95), (2.7, -17.95)], G0, every=1.0, wires=3)
    # the after high-angle pair on a round tub built up off her deck, tied to the house by a flat
    gx, gz = AGUN; R = 3.25
    for s in (1, -1):
        c = [(gx+R*math.sin(t), gz+R*math.cos(t)) for t in [2*pi*i/40 for i in range(40)]]; q = [(s*x, z) for x, z in c][::s]; B.prism(q, y0, G0-.1, 'grey', top=False, bottom=False); k = [(3.0, -13.2), (5.2, -12.2), (6.0, -11.5)]+[(gx+R*math.sin(t), gz+R*math.cos(t)) for t in [lerp(pi+.45, -.55, i/22) for i in range(23)]]+[(5.2, -6.2), (3.0, -6.6)]; d = S_(k, s); B.prism(d, G0-.1, G0-.002, 'grey', top=False); B.prism(d, G0-.002, G0, 'deck', bottom=False); tread(B, d, G0, .66); wall(B, k[:-1], G0, 1.08, s); B.tube([(x, G0-.06, z) for x, z in d], .05, 6, 'grey'); [B.tube([(x, v, z) for x, z in q], .03, 5, 'grey', closed=True) for v in (y0+.2, 8.4)]
        B.lathe([(2.3, 0), (2.3, .05), (2.15, .06)], s*gx, G0, gz, 'y', 40, 'grey'); [pat(B, T(s*gx, 0, gz) @ RY(s*a), lambda: B.port(0, 8.0, R+.01, 'z+', .16)) for a in (.7, 1.5, 3.1)]; pat(B, T(s*gx, 0, gz) @ RY(s*2.3), lambda: B.door(0, y0+.2, R, 'z+', .74, 1.65)); [pat(B, T(s*gx, 0, gz) @ RY(2*pi*i/14), lambda: strap(B, .12, G0-y0-.3, 0, (G0+y0)/2, R-.004, .018)) for i in range(14)]
        ladderway(B, s*4.3, -4.2, U(4.3, -4.6), -6.3, G0, .7); B.locker(s*4.0, G0, -7.4, .95, .8, .45, 0, 'grey'); B.locker(s*4.0, G0, -12.0, .95, .8, .45, pi, 'grey')
    # her stages: the lower two walled, the third railed, the block's roof
    for o, y, sc in ((P1_, G1, 1), (P2_, G2, 0)):
        q = [o[0]]+rnd(o, 1)[1:]; deckp(B, q, y, .1, .66); under(B, q, y, .7, -13.0, 1.0, .5, (.8,))
        for s in (1, -1):
            wall(B, q[:-1], y, 1.1, s) if sc else lines_on(B, S_(q, s), y, every=1.0, wires=3)
        screen(B, [(-o[0][0], o[0][1]), (o[0][0], o[0][1])], y-.1, y+1.1, .8) if sc else lines_on(B, [(-o[0][0], o[0][1]), (o[0][0], o[0][1])], y, every=1.0, wires=3)
    deckp(B, [(1.6, -17.4), (1.9, -17.0), (1.9, -11.1), (1.5, -10.7)], G3, .1, .6); [lines_on(B, S_([(1.55, -17.3), (1.85, -16.9), (1.85, -11.2)], s), G3, every=.95, wires=3) for s in (1, -1)]
    # sights on their posts about it
    D = P('After_Directors'); D.crease = 32; out.append(D)
    for s in (1, -1):
        for i, (x, z, r, a, b, f, k) in enumerate(SD):
            ab.sight_drum(D, s, x, z, r, a, b, f, foot=.3 if i < 2 else 0, **k)
            if i == 0: [D.beam((s*2.6, G2+.1, -16.2+e), (s*(x-.1), a-.28, z+e*.6), .16, .24, 'grey') for e in (0,)]; pat(D, T(0, 0, -17.0), lambda: D.front([(s*1.6, a-.95), (s*2.6, a-.6), (s*2.6, a-.1), (s*1.6, a-.1)][::s], .1, 0, mat='grey'))
            if i == 1: pat(D, T(s*3.3, 0, z), lambda: D.front([(-s*.9, G2-2.6), (-s*.2, G2-2.6), (s*1.75, a-.3), (s*.5, a-.3)][::s], .42, 0, mat='grey')); pat(D, T(0, 0, z+.1), lambda: D.front([(s*1.6, a-.7), (s*3.5, a-.55), (s*3.5, a-.05), (s*1.6, a-.05)][::s], .09, 0, [[(s*(2.1+.5*j)+.13*math.cos(t), a-.33+.13*math.sin(t)) for t in [2*pi*n/12 for n in range(12)]] for j in range(3)], mat='grey'))
            if i == 2: D.tube([(s*(x-.1), G2, z-.1), (s*(x-.1), a+.02, z-.1)], .2, 16, 'grey'); D.lathe([(.4, 0), (.4, .05), (.22, .2)], s*(x-.1), G2, z-.1, 'y', 16, 'grey'); D.lathe([(.2, -.5), (.6, 0)], s*(x-.1), a+.01, z-.1, 'y', 18, 'grey'); D.beam((s*1.5, a-.6, z-1.2), (s*(x-.2), a-.6, z-.1), .1, .3, 'grey')
        big_glasses(D, s*3.0, G2, -15.8, s*2.0, .12); D.locker(s*2.9, G2, -11.6, .8, .7, .42, s*pi/2, 'grey'); lookout(D, s*3.2, G1, -16.4, s*2.2); lamp60(D, s*1.35, G3, -12.0, s*1.2); D.locker(s*3.2, G1, -13.4, .8, .7, .42, s*pi/2, 'grey')
        B.rungs(s*2.55, G1+.1, G2+.05, -9.6, 'x+' if s > 0 else 'x-', .42, .33, .12); B.rungs(s*1.75, G2+.1, G3+.9, -12.4, 'x+' if s > 0 else 'x-', .42, .33, .12); B.rungs(s*2.95, G0+.1, G1+.05, -14.8, 'x+' if s > 0 else 'x-', .42, .33, .12)
    # the after control: a round house, the hood over its layers, the drum on its head, the lattice of the wireless mast
    z = -15.6; D.lathe([(1.5, G3), (1.5, G3+.08), (1.42, G3+.14), (1.42, G3+1.5), (1.55, G3+1.62), (1.55, G3+1.72), (0, G3+1.72)], 0, 0, z, 'y', 44, 'grey'); [D.ring(1.44, .022, 0, y, z, 'y', 44, 5, 'grey') for y in (G3+.5, G3+1.1)]; y = G3+1.72; p = ring_of(0, z, 1.95, 0, 2*pi, 28)[:-1]; D.prism(p, y-.08, y, 'deck'); D.tube([(x, y-.04, q) for x, q in p], .05, 6, 'grey', closed=True); lines_on(D, ring_of(0, z, 1.9, 0, 2*pi, 28), y, h=.9, every=.8, wires=3); [pat(D, T(0, 0, z) @ RY(2*pi*i/10), lambda: web(D, [(1.4, y-.7), (1.9, y-.1), (1.4, y-.1)], .03)) for i in range(10)]
    D.lathe([(1.02, y), (1.02, y+1.35), (1.1, y+1.4), (1.1, y+1.5), (1.04, y+1.55), (1.04, y+3.25), (.95, y+3.36), (0, y+3.42)], 0, 0, z, 'y', 44, 'grey'); [D.ring(1.05, .02, 0, y+v, z, 'y', 44, 5, 'grey') for v in (1.7, 2.4, 3.1)]
    for a in (pi, 2.3, -2.3): pat(D, T(0, y+2.75, z) @ RY(a), lambda: (D.box(.56, .42, .1, 0, 0, 1.03, .02, 'grey'), D.cube(.42, .28, .03, 0, 0, 1.09, 'glass'), D.box(.64, .04, .2, 0, .24, 1.08, .01, 'grey')))
    for s in (1, -1): big_glasses(D, s*1.45, y, z-.4, s*2.4, .2)
    lines_on(D, ring_of(0, z, .92, 0, 2*pi, 20), y+3.38, h=.8, every=.75, wires=2); h0, h1 = y+3.4, 32.2; w = .24; [D.tube([(u*w, h0, z-.3+v*w), (u*w*.8, h1, z-.3+v*w*.8)], .026, 5, 'white') for u in (1, -1) for v in (1, -1)]
    for i, v in enumerate(run_(h0+.1, h1-.02, .46)):
        k = lerp(w, w*.8, (v-h0)/(h1-h0)); [D.tube([(a*k, v, z-.3+b*k), (c*k, v, z-.3+d*k)], .016, 4, 'white') for a, b, c, d in ((1, 1, -1, 1), (-1, 1, -1, -1), (-1, -1, 1, -1), (1, -1, 1, 1))]
        if v+.46 < h1: [D.tube([(a*k, v, z-.3+b*k), (c*k, v+.46, z-.3+d*k)], .013, 4, 'white') for a, b, c, d in ((1, 1, -1, 1), (-1, -1, 1, -1), (1, -1, 1, 1), (-1, 1, -1, -1))]
        if i % 3 == 2: D.tube([(-.62, v, z-.3), (.62, v, z-.3)], .014, 4, 'white')


# ---- her mainmast and the derrick -------------------------------------------------------------------------------------------------------------------------------------------------
MF, MH = Vector((0, 10.0, -8.6)), Vector((0, 36.7, -11.9))
def mast_(y): return tuple(MF.lerp(MH, (y-MF.y)/(MH.y-MF.y)))
DF, DH = (0, 13.3, -7.75), (0, 32.4, -4.3)
def mainmast(out, U):
    A = P('Mainmast'); A.crease = 34; out.append(A); y0 = 7.0; r = lambda y: lerp(.56, .36, (y-7)/30); A.loft([[(r(y)*math.cos(t), y, mast_(y)[2]+r(y)*math.sin(t)) for t in [2*pi*i/24 for i in range(24)]] for y in (y0, 14, 20, 26, 32, 36.7)], 'grey', caps=True); [A.ring(r(y)+.02, .035, 0, y, mast_(y)[2], 'y', 24, 6, 'grey') for y in run_(11.5, 36, 2.6)]
    with A.at(T(0, 0, 0)): [A.tube([(q*.2, y, mast_(y)[2]+r(y)+.13) for y in (G2+.2, 33.0)], .02, 5, 'rail') for q in (1, -1)]; [A.tube([(-.2, y, mast_(y)[2]+r(y)+.13), (.2, y, mast_(y)[2]+r(y)+.13)], .013, 4, 'rail') for y in run_(G2+.4, 32.9, .33)]
    # the splayed pair of plated legs abaft it, the arch that ties them, the top they carry
    leg = lambda s, y: (s*lerp(3.2, .62, (y-G1)/(33.1-G1)), y, lerp(-14.6, -13.5, (y-G1)/(33.1-G1)))
    for s in (1, -1):
        q = lambda y: (lambda c, k: [(c[0]+u*.24*k, y, c[2]+v*.44*k) for u, v in ((-1, -.7), (-.6, -1), (.6, -1), (1, -.7), (1, .7), (.6, 1), (-.6, 1), (-1, .7))])(leg(s, y), lerp(1.15, .85, (y-G1)/20)); Y = [G1, 16, 20, 24, 28, 33.1]; A.loft([q(y) for y in Y], 'grey', caps=True); [A.tube(q(y), .024, 5, 'grey', closed=True) for y in run_(G1+1.6, 32.6, 2.3)]
    a = 27.2; zm = mast_(a)[2]; A.loft([[(u*.55, a+h, z) for z, h in ((zm, .0), (lerp(zm, -13.8, .5), .55), (-13.8, .0), (-13.8, 1.0), (zm, 1.0))] for u in (-1, 1)], 'grey', caps=True); [A.beam((s*.5, a+.95, zm-.2), (s*1.25, a+.95, -13.8), .1, .16, 'grey') for s in (1, -1)]; A.beam((-leg(1, a+.5)[0], a+.5, -13.85), (leg(1, a+.5)[0], a+.5, -13.85), .34, .9, 'grey')
    y = 33.2; o = [(.6, -15.4), (1.35, -14.6), (1.35, -11.2), (.7, -10.2)]; deckp(A, o, y, .08, .5); [lines_on(A, S_(o, s), y, every=.8, wires=3) for s in (1, -1)]; lines_on(A, [(-.6, -15.4), (.6, -15.4)], y, every=.6, wires=3)
    for s in (1, -1):
        A.loft([[(s*1.2, y-.95, -13.9), (s*1.2, y-.06, -14.9), (s*1.2, y-.06, -12.8)], [(s*5.6, y-.16, -16.9), (s*5.7, y-.06, -17.0), (s*5.6, y-.06, -16.75)]], 'grey', caps=True); A.lathe([(.04, 0), (.07, -.06), (.07, -.2), (0, -.26)], s*5.5, y-.15, -16.85, 'y', 8, 'dark')
        # her lower yard with its brackets and lamps, the spreaders forward for the aerials
        v = 36.2; zy = mast_(v)[2]-.45; A.tube([(0, v, zy), (s*4.0, v, zy), (s*7.2, v, zy)], .095, 9, 'grey'); A.tube([(0, 38.6, topm(38.6)[2]), (s*6.6, v+.05, zy)], .02, 5, 'rail'); A.lathe([(.05, 0), (.05, .25), (.16, .3), (.16, .75), (.1, .85), (0, .88)], s*3.4, v+.06, zy, 'y', 14, 'white'); [A.lathe([(.03, 0), (.06, -.05), (.06, -.14), (0, -.2)], s*x, v-.09, zy, 'y', 8, 'dark') for x in (2.4, 4.4, 5.6, 6.9)]
        A.tube([(0, 36.6, -11.9), (s*3.4, 37.4, -6.6)], .07, 8, 'grey'); A.tube([(0, 34.4, -11.5), (s*2.4, 37.1, -8.1)], .05, 7, 'grey'); A.tube([(-s*.02, 36.75, -11.9), (s*1.5, 39.2, -11.0)], .05, 7, 'grey')
        # the upper yard on the topmast, its struts
        v = 46.9; zt = topm(v)[2]; A.tube([(0, v, zt), (s*4.2, v, zt)], .07, 8, 'grey'); A.tube([(0, v-1.0, topm(v-1)[2]), (s*1.3, v-.03, zt)], .035, 6, 'grey'); A.lathe([(.03, 0), (.06, -.05), (.06, -.14), (0, -.2)], s*4.05, v-.07, zt, 'y', 8, 'dark')
    A.tube([(-3.4, 37.4, -6.6), (3.4, 37.4, -6.6)], .035, 6, 'grey')
    A.tube([topm(33.2), topm(44)], .15, 12, 'grey'); A.tube([topm(44), topm(54.4)], .09, 10, 'grey'); [A.lathe([(.2, -.12), (.2, .12)], *topm(v), 'y', 14, 'grey') for v in (33.35, 36.2, 44.0)]; A.lathe([(.05, 0), (.13, .05), (.13, .13), (0, .18)], *topm(54.4), 'y', 12, 'grey'); A.beam((0, 36.3, mast_(36.3)[2]), topm(36.3), .22, .2, 'grey')
    # her derrick: its heel on the mast's step, the boom, the tackle that tops it, the purchase and its hook
    C = P('Derrick'); C.crease = 34; out.append(C); f, h = Vector(DF), Vector(DH); C.box(1.0, .7, .9, 0, f.y-.55, f.z-.2, .05, 'grey'); C.lathe([(.3, -.3), (.3, .1), (.2, .2)], 0, f.y-.1, f.z, 'y', 18, 'grey'); d = (h-f).normalized(); q = lambda t, k: [tuple(f+(h-f)*t+Vector((k*math.cos(a), 0, k*math.sin(a)))) for a in [2*pi*i/16 for i in range(16)]]; C.loft([q(t, k) for t, k in ((0, .16), (.06, .2), (.3, .27), (.7, .27), (.97, .19), (1, .19))], 'grey', caps=True); [C.tube(q(t, .285 if .2 < t < .8 else .23), .022, 5, 'grey', closed=True) for t in (.1, .3, .5, .7, .9)]
    blk = lambda p: C.lathe([(0, -.12), (.26, -.11), (.3, 0), (.26, .11), (0, .12)], *p, 'x', 18, 'dark'); m = mast_(32.6); g = (0, 32.4, m[2]+.75); blk((0, h.y-.1, h.z-.5)); [blk((0, y, mast_(y)[2]+.75)) for y in (31.4, 30.2, 29.0)]
    for e, y in ((-.09, 31.4), (0, 30.2), (.09, 29.0), (.05, 31.2)): C.rod((e, h.y-.1, h.z-.6), (e, y, mast_(y)[2]+.8), .014, 4, 'rail')
    blk((0, h.y-.9, h.z+.45)); C.rod((0, h.y-.1, h.z+.1), (0, h.y-.7, h.z+.45), .03, 5, 'dark'); [C.rod((e, h.y-.9, h.z+.45), (e, 28.0, h.z+.45), .012, 4, 'rail') for e in (-.2, -.07, .07, .2)]; blk((0, 27.9, h.z+.45)); C.lathe([(.05, 27.0), (.07, 27.5)], 0, 0, h.z+.45, 'y', 8, 'dark'); C.tube([(0, 27.0, h.z+.45), (0, 26.75, h.z+.6), (0, 26.55, h.z+.45), (0, 26.65, h.z+.28)], .045, 7, 'dark'); [C.rod((s*.12, h.y-.3, h.z), (s*4.6, HR+.2, -2.4), .012, 4, 'rail') for s in (1, -1)]
topm = lambda y: (0, y, lerp(-13.0, -16.6, (y-33.2)/21.2))
