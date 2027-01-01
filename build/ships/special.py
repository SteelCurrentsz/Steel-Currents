"""Pieces the Navy's destroyers of the Special Type and those that came straight after them have in common: the first gunhouse for a
12.7 cm twin, the bank of three tubes, funnels with two caps and domes of wire over them, the great cranked ventilators that stood
round their boiler rooms, the gallows the spare torpedoes were slung from. Drawn off pictures of detailed models of the Fubuki and
the Samidare and wartime photographs of their sisters. Metres: x to port, z ahead, y over the waterline."""
import inspect
import ijn as _jn
from dd_fine import *
import dd_fine as dd


def _draw(fn_, name, subs):
    q = inspect.getsource(fn_)
    for a, b in subs: assert a in q, a; q = q.replace(a, b)
    ns = dict(_jn.__dict__); exec(compile(q, f'ijn.py for {name}', 'exec'), ns); return ns[name]


tubes3 = _draw(_jn.tubes61, 'tubes3', [("def tubes61", "def tubes3"), ("W = 1.84", "W = 1.5"), ("range(4):\n        x = (i-1.5)*d", "range(3):\n        x = (i-1)*.85"), ("q*1.25, .5", "q*.95, .5"), ("(-1.62, h-.05), (-1.55, .5), (1.55, .5), (1.62, h-.05)", "(-1.26, h-.05), (-1.2, .5), (1.2, .5), (1.26, h-.05)"),
    ("(-1.62, h+.12), (-1.62, h-.06), (1.62, h-.06), (1.62, h+.12)", "(-1.26, h+.12), (-1.26, h-.06), (1.26, h-.06), (1.26, h+.12)"), ("(-.62, 0, .62)", "(-.46, 0, .46)"), ("(.9, -.35, .2), (-.9, -.35, .2)", "(.75, -.35, .2), (-.75, -.35, .2)")])

_a = _draw(_jn.turret127, 'turret127a_', [("def turret127", "def turret127a_"), ("W = 2.06", "W = 2.16"), ("fr_ = [(0, 0), (1.18, 0), (1.62, -.12), (1.92, -.42), (W, -.9)]", "fr_ = [(0, 0), (1.2, 0), (1.62, -.16), (1.96, -.5), (W, -.98)]"),
    ("(W*k, y, zr+.5), (W*.93*k, y, zr+.12), (W*.8*k, y, zr)]", "(W*k, y, zr+1.55), (W*.95*k, y, zr+1.02), (W*.82*k, y, zr+.55), (W*.6*k, y, zr+.2), (W*.32*k, y, zr+.02)]"),
    ("G = [out(.22, 2.02, -1.75), out(.62, 2.05, -2.35), out(1.0, 2.0, -2.86), out(1.75, 1.72, -2.9), out(2.2, 1.5, -2.88, .995), out(2.42, 1.2, -2.8, .97), out(2.52, .7, -2.6, .9)]", "G = [out(.24, 1.7, -2.3, .95), out(.5, 2.08, -2.78), out(1.0, 2.12, -2.84), out(1.36, 2.1, -2.84), out(1.78, 1.5, -2.84), out(2.2, .95, -2.82, .998), out(2.42, .62, -2.74, .975), out(2.52, .3, -2.55, .91)]"),
    ("if z < .7 else lerp(2.52, 2.42, (z-.7)/.5)", "if z < .3 else lerp(2.52, 2.42, (z-.3)/.3)"), ("(.7-z)/3.3", "(.3-z)/2.9"), ("(2.52, .62), (2.52, .1)", "(2.52, .28), (2.545, -.25)"),
    ("T(q*.85, .95, -2.88)", "T(q*.36, .95, -2.83)"), ("b.box(.42, .34, .16, -q*.35, 1.72, .05, .03, 'grey'); b.cube(.27, .15, .02, -q*.35, 1.74, .14, 'black'); b.cube(.5, .035, .22, -q*.35, 1.93, .1, 'grey')", "[b.port(-q*u, v, .0, 'z+', .15) for u, v in ((.55, 1.4), (-.28, 2.12), (-.95, 2.12))]"),
    ("for u in (-.62, .6, 1.8): b.cube(", "for u in (.6, 1.9): b.cube("), ("b.box(.46, .32, .06, q*2.15, 1.5, .02, .012, 'grey'); [b.cube(.38, .03, .05, q*2.15, 1.39+.075*k, .055, 'dark') for k in range(4)]", "pass"), ("T(q*1.73, 1.55, face(1.55)-.25)", "T(q*1.83, 1.14, 1.9)"), ("(q*(1.35+e), 2.5, z), (q*(1.35+e), 2.68, z)", "(q*(1.35+e), 2.4, z), (q*(1.35+e), 2.68, z)")])
def turret127a(b, g):
    """The A type's gunhouse, the first in any destroyer: plumb plate, its back rounded, its face laid well back over a low front with a slot for either gun; scuttles in its sides, a rail to hold round it at two heights."""
    r = _a(b, g); W = 2.16
    def o(y, d, zf): h = [(1.2, zf), (1.62, zf-.16), (1.96, zf-.5), (W, zf-.98), (W, -.6), (W, -1.29), (W*.95, -1.82), (W*.82, -2.29), (W*.6, -2.64), (W*.32, -2.82)]; h = outset(h, d); h = h if h[4][0] > W else outset([(1.2, zf), (1.62, zf-.16), (1.96, zf-.5), (W, zf-.98), (W, -.6), (W, -1.29), (W*.95, -1.82), (W*.82, -2.29), (W*.6, -2.64), (W*.32, -2.82)], -d); return h
    for y, k0 in ((.74, 0), (1.56, 4)):
        h = o(y, .1, 2.12)[k0:]; w = o(y, .0, 2.12)[k0:]
        for s in (1, -1): b.tube([(s*x, y, z) for x, z in h], .022, 5, 'rail'); [b.rod((s*a[0], y, a[1]), (s*c[0], y, c[1]), .016, 4, 'rail') for a, c in list(zip(w, h))[::2]]
    f = [(-1.7, .3), (-1.96, -.4), (-1.98, -1.3), (-1.7, -2.1), (-.7, -2.56)]; f = f+[(-x, z) for x, z in f[::-1]]; b.tube([(x*.97, 2.74, z) for x, z in f], .018, 5, 'rail'); [b.rod((x*.97, 2.4, z), (x*.97, 2.74, z), .014, 4, 'rail') for x, z in f]
    return r


KINDS = dict(_jn.KINDS); KINDS.update({'t127a': (turret127a, 2), 'tt3j': (tubes3, 3), 'tt5j': (tubes5, 5)})


def goose(A, x, y, z, yaw, r=.55, h=3.4, k=1.0, reach=1.0, flat=1.0):
    """A great cranked ventilator: its trunk up from her deck, bent over in plates to a flared mouth; `flat` broadens it across."""
    with A.at(T(x, y, z) @ RY(yaw)):
        n = 20; path = [(0, 0, 0.0), (h*.5, 0, 0.0), (h*.66, .0, .12), (h*.78, .1, .42), (h*.88, .3*reach, .8), (h*.93, .58*reach, 1.15), (h*.925, .92*reach, 1.45), (h*.89, 1.28*reach, 1.7)]; G = []
        for i, (y_, z_, a) in enumerate(path):
            e = r*(1+.0*i) if i < 6 else r*(1.06 if i == 6 else 1.24*k); c, s_ = math.cos(a), math.sin(a); G.append([(e*flat*math.cos(t), y_+e*s_*math.sin(t)*-1*-1*(1), z_-e*c*math.sin(t)) for t in [2*pi*j/n for j in range(n)]])
        rings_(A, G, cap=False); I = [[(p[0]*.95, p[1]+.0, p[2]-.02) for p in g] for g in (G[-1], G[-2], G[-3])]; rings_(A, [G[-1]]+I, 'black', cap=False); rings_(A, ([G[-1]]+I)[::-1], 'black', cap=False); A.add(I[-1], [tuple(range(n)), tuple(range(n))[::-1]], 'black')
        A.tube(G[-1], .04, 6, 'grey', closed=True); [A.tube(g, .02, 4, 'grey', closed=True) for g in G[1:-1]]; c = G[-1]; [A.rod(c[j], c[-j % n if False else (n//2-j) % n], .014, 4, 'dark') for j in (n-3, n-1, 1, 3)]; A.rod(c[5], c[15], .014, 4, 'dark')
        A.lathe([(r*flat*1.15, 0), (r*flat*1.15, .06), (r*flat, .1)], 0, 0, 0, 'y', 28, 'grey') if flat < 1.1 else A.tube([(p[0]*1.03, .05, p[2]*1.05) for p in G[0]], .05, 5, 'grey', closed=True)
        for q in (-1, 1): A.handwheel(.13, q*r*flat, h*.3, 0, ax='x', mat='dark', knob=False)


def funnel2(A, z0, y0, zt, yt, fl=1.72, fw=1.28, black=2.3, seed=1, pipes=(), hat=True):
    """A funnel two uptakes share: laid well aft, seamed plate with its stays' bands, a thick rolled cap in two lobes, a dome of wire over the mouth of each; steam pipes up its faces."""
    N = 48; base = oval(fw, fl, N, .36); H = yt-y0; rk = (zt-z0)/H; C = lambda y: z0+(y-y0)*rk; sl = lambda q: -.0+.16*q/fl
    ring = lambda y, k=1.0, e=0.0, t=0.0: [(x*k+e*x/fw, y+t*sl(q), C(y)+q*k+e*q/fl) for x, q in base]
    A.loft([ring(y0-.05, 1.0, .28), ring(y0+.12, 1.0, .2), ring(y0+.3, 1.0, .06), ring(y0+.6), ring(yt-black-.6), ring(yt-black, 1, 0, 1)], 'grey', caps=False); A.loft([ring(yt-black, 1, .012, 1), ring(yt-.95, 1, .012, 1), ring(yt-.82, 1, .06, 1), ring(yt-.7, 1, .17, 1), ring(yt-.3, 1, .19, 1), ring(yt-.12, 1, .13, 1), ring(yt-.06, 1, .02, 1), ring(yt-.08, .9, 0, 1)], 'black', caps=False)
    for v in [lerp(y0+.9, yt-black-.4, i/5) for i in range(6)]: A.tube(ring(v, 1, .008), .018, 4, 'grey', closed=True)
    A.tube(ring(yt-black, 1, .02, 1), .03, 5, 'grey', closed=True); [A.tube(ring(v, 1, .19, 1), .03, 5, 'black', closed=True) for v in (yt-.7, yt-.3)]
    for i in range(2, N, 4): a, b = ring(y0+.5, 1, .004)[i], ring(yt-black-.1, 1, .004)[i]; A.beam(a, b, .05, .012, 'grey')
    # the head: a plate between the uptakes, two mouths, their rolled lips, the wire domes
    A.add(ring(yt-.08, .93, 0, 1), [tuple(range(N)), tuple(range(N))[::-1]], 'black'); lo = lambda s, k, d=0.0: [(x, yt-.08+d+sl(q), C(yt)+q) for x, q in [(fw*.86*k*math.copysign(abs(math.cos(a))**.8, math.cos(a)), s*(.09+(fl*.44)*(1+k*math.copysign(abs(math.sin(a))**.8, math.sin(a))))) for a in [2*pi*j/28 for j in range(28)]]]
    for s in (1, -1):
        A.tube(lo(s, 1.0, .05), .07, 7, 'black', closed=True); [A.tube(lo(s, k, d), .02, 5, 'dark', closed=True) for k, d in ((.86, .3), (.58, .5), (.28, .6))]
        for j in range(0, 14, 2): A.tube([lo(s, k, d)[j] for k, d in ((1, .06), (.86, .3), (.58, .5), (.28, .6))]+[lo(s, k, d)[j+14] for k, d in ((.28, .6), (.58, .5), (.86, .3), (1, .06))], .02, 5, 'dark')
        A.prism([(p[0], p[2]) for p in lo(s, .92)], yt-1.0, yt-.98, 'black', bottom=False) if False else None
    for t, rr, tp, mat in pipes:                                                         # steam pipes up it, in their clips
        i = min(range(N), key=lambda i: abs((math.atan2(base[i][0]/fw, base[i][1]/fl)-t+pi) % (2*pi)-pi)); P_ = lambda v: tuple(c+d*(rr+.07) for c, d in zip(ring(v)[i], (math.sin(t), 0, math.cos(t)))); A.tube([P_(y0+.5), P_(lerp(y0, tp, .5)), P_(tp)], rr, 9, 'grey'); A.ring(rr+.014, .024, *P_(tp), 'y', 10, 4, mat); [A.box(rr*2+.1, .05, rr*2+.12, *P_(v), .01, 'grey', RY(t)) for v in (lerp(y0, tp, .3), lerp(y0, tp, .62), tp-.3)]
    for s in (1, -1):                                                                    # her siren's landing and the rungs up her
        v = y0+1.0; i = N//4*(0 if s > 0 else 2)
        while v < yt-1.0: a = ring(v)[i]; A.tube([(a[0], v, a[2]-.17), (a[0]+s*.12, v, a[2]-.17), (a[0]+s*.12, v, a[2]+.17), (a[0], v, a[2]+.17)], .013, 4, 'rail'); v += .34
    return ring, C


def gallows(A, s, z, x0, x1, U, h, w=.24, inner=None):
    """An arch of box girder over her side deck, a rail along its head: spare torpedoes slung from it into the tubes."""
    a, b = (s*x0, U(x0, z)-.03), (s*x1, inner if inner else U(x1, z)-.03); q = [a, (s*x0, a[1]+h*.74), (s*(x0-.5), a[1]+h), (s*(x1+.35), a[1]+h), (s*x1, a[1]+h-.3), b]
    for p, r in zip(q, q[1:]): A.beam((p[0], p[1], z), (r[0], r[1], z), w, w*.8, 'grey')
    for p in q[1:-1]: A.box(w*1.06, w*1.06, w*.86, p[0], p[1], z, .03, 'grey')
    A.box(w*2, .05, w*2, a[0], a[1]+.05, z, .01, 'grey'); [A.beam((a[0], a[1]+.05, z+e*w*.9), (a[0], a[1]+.55, z+e*w*.35), .03, .1, 'grey') for e in (-1, 1)]; fn.block(A, s*(x0-.9), a[1]+h-.45, z, .12); A.rod((s*(x0-.9), a[1]+h-.1, z), (s*(x0-.9), a[1]+h-.4, z), .02, 5, 'dark')


def moved(out, f, makers):
    """What `makers` make, every point of it put through f."""
    A = []; back = lambda V: [f(*v) for v in V] if V and isinstance(V[0], (tuple, list)) else f(*V) if V and len(V) == 3 and isinstance(V, tuple) else V
    for m in makers: m(A)
    for p in A: p.V = [f(*v) for v in p.V]; p.stack = [Matrix.Identity(4)]; p.rec = [(r[0], *[back(q) if isinstance(q, (list, tuple)) else q for q in r[1:]]) for r in p.rec]
    out += A
