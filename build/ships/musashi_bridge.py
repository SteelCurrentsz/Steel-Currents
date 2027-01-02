"""Steel Currents: Naval Battles. The Musashi's upperworks: her tower, funnel, after tower and the houses they stand on, laid out
after two pictures of a detailed model of the class the owner chose, and photographs of the ships; the model itself was not opened.
Every wall that was rolled is one smooth skin between measured heights (`Form`), every platform hangs on a bowl of plate run in to
the tower. Small fittings are the game's own arrangement. Metres: x to port, z ahead of her middle, y over her waterline."""
import random
import mutsu_bridge as mb
from mutsu_bridge import *
from mutsu_bridge import S_
import fine as fn
import musashi_guns as mg
from aki_bridge import pod, hood, soft, pu

# Every height and place below was read off the two pictures through a solved camera for each: (x, y, z) as they stand in her.
D1, D2, CT = 14.3, 17.0, 19.8                                          # the roofs of her two houses, her conning tower's head
AZ = -38.6
HAG = [(7.7, 14.45, -11.5), (7.15, 15.68, -22.55), (7.2, 13.65, -31.42)]               # her 12.7 cm pans
P25 = [(5.8, 15.15, 3.2), (7.55, 14.45, .05), (4.1, 18.3, -33.55), (2.45, 18.78, -42.0)]     # her shielded triples' pans
SL = [(4.5, 16.85, -16.1), (5.0, 19.75, -19.8), (4.7, 19.35, -25.0), (4.2, 16.45, -29.7)]  # her searchlights
YARD = ((4.5, 34.25, -3.9), (10.0, 34.8, -10.1))
MAST = dict(foot=(0, 15.0, -29.9), node=(0, 23.3, -30.9), stage=(0, 25.75, -31.55), tip=(0, 42.5, -36.7), leg=(7.2, 38.7, -43.2))
LAMPS = []


class Form:
    """A rolled skin: rows of (height, half breadth, length abaft, length ahead, middle), eased between; n how square its corners are."""
    def __init__(s, rows, n=2.5, N=60): s.f = [table([(r[0], r[k]) for r in rows]) for k in (1, 2, 3, 4)]; s.n, s.N, s.y0, s.y1 = n, N, rows[0][0], rows[-1][0]
    def pt(s, y, t, e=0.0):
        a, ba, bf, c = (f(y) for f in s.f); S, C = math.sin(t), -math.cos(t); q = lambda v: math.copysign(abs(v)**(2/s.n), v); return (q(S)*(a+e), c+q(C)*((ba if C < 0 else bf)+e))
    def o(s, y, e=0.0): return [s.pt(y, 2*pi*(i+.0)/s.N, e) for i in range(s.N)]                 # from right aft up her port side
    def ring(s, y, e=0.0): return [(x, y, z) for x, z in s.o(y, e)]
    def half(s, y, zmin=-99, e=0.0): return [p for p in s.o(y, e)[:s.N//2+1] if p[1] >= zmin]
    def x(s, y, z): L = s.o(y)[:s.N//2+1]; return next((lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(L, L[1:]) if a[1] <= z <= b[1] and b[1] > a[1]), 0.0)
    def frame(s, y, z, sg=1, off=0.0, front=False):
        """Where a thing stands on it at a place along her side: +z out of the wall."""
        L = Line(s.o(y)[:s.N//2+1]); t = L.where(lambda x, q: q >= z); t = L.L*.999 if t is None else t; m = L.frame(t, y, off); return m if sg > 0 else Matrix.Diagonal((-1, 1, 1, 1)) @ m @ Matrix.Diagonal((-1, 1, 1, 1))
    def draw(s, B, laps=(), butts=13, y0=None, y1=None, step=.8, fit=True):
        y0, y1 = y0 or s.y0, y1 or s.y1; n = max(1, round((y1-y0)/step)); Y = [lerp(y0, y1, i/n) for i in range(n+1)]; B.loft([s.ring(y) for y in Y], 'grey', caps=False); [B.tube(s.ring(y, .012), .024, 5, 'grey', closed=True) for y in laps]
        for i in range(butts): t = 2*pi*(i+.5)/butts; B.tube([(lambda p: (p[0], y, p[1]))(s.pt(y, t, .006)) for y in Y], .016, 4, 'grey')
        if fit and y1-y0 > 1: B.note('prism', [(x, y0, z) for x, z in s.o(y0)[::-1]]+[(x, y1, z) for x, z in s.o(y1)[::-1]], s.N, 'grey', False, False, None)
    def ports(s, B, y, zz, r=.16):
        for z in zz:
            for sg in (1, -1): B.push(s.frame(y, z, sg, .01)); B.port(0, 0, 0, 'z+', r); B.pop()
    def door(s, B, y, z, sides=(1, -1), w=.68, h=1.6):
        for sg in sides: B.push(s.frame(y+.08, z, sg, .015)); B.door(0, 0, 0, 'z+', w, h); B.pop()
    def rungs(s, B, z, y0, y1, sides=(1, -1)):
        y = y0
        while y < y1:
            for sg in sides: B.push(s.frame(y, z, sg)); B.tube([(-.2, 0, -.02), (-.2, 0, .13), (.2, 0, .13), (.2, 0, -.02)], .015, 4, 'rail'); B.pop()
            y += .33


def grille(B, m, w, h, nx, ny):
    """A big screened air intake let into a wall: its frame, the dark well, its bars."""
    B.push(m); B.cube(w, h, .03, 0, 0, .015, 'dark'); [B.box(.09, h+.16, .14, q*(w/2+.02), 0, .05, .02, 'grey') for q in (-1, 1)]; [B.box(w+.16, .09, .14, 0, q*(h/2+.02), .05, .02, 'grey') for q in (-1, 1)]
    [B.cube(.035, h, .05, -w/2+w*i/nx, 0, .07, 'grey') for i in range(1, nx)]; [B.cube(w, .035, .05, 0, -h/2+h*i/ny, .065, 'grey') for i in range(1, ny)]; [B.add([(-w/2, v-.05, .035), (w/2, v-.05, .035), (w/2, v+.03, .06), (-w/2, v+.03, .06)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'dark') for v in [-h/2+.1+.16*k for k in range(int((h-.1)/.16))]]; B.pop()


def balcony(B, s, o, y, d, root, scr=1.05, k=.3, n=2, deck=True):
    """A platform on one side of her tower: its plate, its screen, the bowl of plating under it."""
    c = S_(rnd(o, n), s); pod(B, c, y-.1, d, (s*root[0], root[1]), k); B.prism(c, y-.1, y-.002, 'grey', top=False); B.prism(c, y-.002, y, 'grey', bottom=False) if deck else None
    if scr: fn.screen(B, c, y-.08, y+scr, .85, plates=False); fn.plated(B, fn.outset(c, .014), y-.04, y+scr-.08, 1.3)
    return c


def circle(x, z, r, n=36): return [(x+r*math.sin(t), z-r*math.cos(t)) for t in [2*pi*i/n for i in range(n)]]


def pan(B, s, x, y, z, r, d, root, k=.2, lip=.42, rail_=True):
    """A gun's or a light's pan: a rolled rim, a deep dished bowl under it drawn in to its stem."""
    c = circle(s*x, z, r); pod(B, c, y-.45, d, (s*root[0], root[1]), k); B.lathe([(r, y-.47), (r+.05, y-.3), (r+.05, y-.06), (r, y), (0, y)], s*x, 0, z, 'y', 48, 'grey'); B.lathe([(r-.08, y+.004), (0, y+.004)], s*x, 0, z, 'y', 40, 'grey'); [B.ring(r+.056, .02, s*x, y-v, z, 'y', 48, 5, 'grey') for v in (.06, .3)]
    if rail_: q = [(s*x+(r-.06)*math.sin(t), z+(r-.06)*math.cos(t)) for t in [2*pi*i/26 for i in range(27)]]; B.tube([(a, y+lip, b) for a, b in q], .017, 5, 'rail'); [B.tube([(a, y, b), (a, y+lip, b)], .015, 4, 'rail') for a, b in q[::2]]


class Out(Form):
    """Rings through traced half outlines, one over another: (height, outline, how far drawn in), gone over bearing by bearing, so a hard corner stays a corner."""
    def __init__(self, rows, c=(0, -.6), N=96, soft=2):
        self.N, self.c, self.v = N, c, []; self.y0, self.y1 = rows[0][0], rows[-1][0]
        for y, o, e in rows:
            P_ = mirror(rnd(o, soft)) if o[0][0] == 0 else o; P_ = P_+[P_[0]]; self.v.append((y, [self.ray(P_, pi-2*pi*i/N)+e for i in range(N)]))
    def ray(self, P_, a):
        d = (math.sin(a), math.cos(a)); best = .01
        for p, q in zip(P_, P_[1:]):
            ax, az, bx, bz = p[0]-self.c[0], p[1]-self.c[1], q[0]-self.c[0], q[1]-self.c[1]; den = d[0]*(bz-az)-d[1]*(bx-ax)
            if abs(den) > 1e-9:
                t = (ax*(bz-az)-az*(bx-ax))/den; u = (ax*d[1]-az*d[0])/den
                if t > 0 and -1e-6 <= u <= 1+1e-6: best = max(best, t)
        return best
    def pt(self, y, t, e=0.0):
        q = self.o(y, e); u = (t % (2*pi))/(2*pi)*self.N; i = int(u) % self.N; f = u-int(u); a, b = q[i], q[(i+1) % self.N]; return lerp(a[0], b[0], f), lerp(a[1], b[1], f)
    def o(self, y, e=0.0):
        V = self.v; k = next((i for i in range(len(V)-1) if y <= V[i+1][0]), len(V)-2); t = min(1, max(0, (y-V[k][0])/(V[k+1][0]-V[k][0]))); r = [lerp(a, b, t)+e for a, b in zip(V[k][1], V[k+1][1])]
        return [(self.c[0]+q*math.sin(pi-2*pi*i/self.N), self.c[1]+q*math.cos(pi-2*pi*i/self.N)) for i, q in enumerate(r)]


# ---- the houses ----------------------------------------------------------------------------------------------------------------------------------------------------
def slab(B, o, y0, y1, laps=(), R=.32, lean=0.0):
    """A house with rolled corners, its walls going up to a shoulder rolled round its roof."""
    r = rnd(o, 3); q = [r[0]]+[p for p in r[1:-1] if abs(p[0]) > .05]+[r[-1]]; ends = lambda o: [(0.0, o[0][1])]+o[1:-1]+[(0.0, o[-1][1])]; e = lambda d: ends(fn.outset(q, -d)) if d else q; at = lambda h, x, z: h(x, z) if callable(h) else h
    rows = [(0.0, y0), (lean, lambda x, z: at(y1, x, z)-R)]+[(lean+R*(1-math.cos(t)), (lambda t: lambda x, z: at(y1, x, z)-R+R*math.sin(t))(t)) for t in (.35, .7, 1.05, 1.35, pi/2)]; W = [[(x, at(h, x, z), z) for x, z in mirror(e(d))] for d, h in rows]; B.loft(W, 'grey', caps=False); B.prism(mirror(e(lean+R-.01)), lambda x, z: at(y1, x, z)-.03, lambda x, z: at(y1, x, z)+.004, 'grey', bottom=False)
    lo, hi = W[0], W[1]; B.note('prism', lo[::-1]+hi[::-1], len(lo), 'grey', False, False, None)
    for v in laps: B.tube([(x, at(v, x, z), z) for x, z in mirror(fn.outset(q, .01))], .024, 5, 'grey', closed=True)
    return q
def on(q, t, y, sg=1, off=.02): L = Line(q); m = L.frame(L.L*t, y, off); return m if sg > 0 else Matrix.Diagonal((-1, 1, 1, 1)) @ m @ Matrix.Diagonal((-1, 1, 1, 1))
def where(q, f): L = Line(q); return L.where(f)/L.L
def flip(m, s): return m if s > 0 else Matrix.Diagonal((-1, 1, 1, 1)) @ m @ Matrix.Diagonal((-1, 1, 1, 1))
def loft_(B, rows, laps=(), mat='grey', note=True):
    """A rolled house of any outline: rows of (height, half outline)."""
    R = [[(x, y, z) for x, z in mirror(o)] for y, o in rows]; B.loft(R, mat, caps=False)
    if note: B.note('prism', R[0][::-1]+R[-1][::-1], len(R[0]), 'grey', False, False, None)
    for v in laps:
        i = next((i for i in range(len(rows)-1) if rows[i][0] <= v <= rows[i+1][0]), None)
        if i is not None: t = (v-rows[i][0])/(rows[i+1][0]-rows[i][0]); B.tube([(lerp(a[0], b[0], t)*1.002, v, lerp(a[2], b[2], t)) for a, b in zip(R[i], R[i+1])], .022, 5, 'grey', closed=True)
def rolled(B, m, w, h, d, R=.22, mat='grey'):
    """A cabinet standing at a wall in frame m (+z out of the wall): every upright corner rolled, its head rolled over."""
    B.push(m); o = lambda e: [(x, z) for x, z in circ_box(w/2-e, d-e, R)]; rows = [(0, 0), (h-R, 0)]+[(h-R+R*math.sin(t), R*(1-math.cos(t))) for t in (.4, .8, 1.2, pi/2)]
    B.loft([[(x, y, z) for x, z in o(e)] for y, e in rows], mat, caps=True); B.pop()
def circ_box(a, d, R): return [(-a, -.02)]+[(-a+R-R*math.cos(t), d-R+R*math.sin(t)) for t in [pi/2*k/6 for k in range(7)]]+[(a-R+R*math.sin(t), d-R+R*math.cos(t)) for t in [pi/2*k/6 for k in range(7)]]+[(a, -.02)]
DEEP = [(1.0, .06), (.995, .25), (.97, .5), (.92, .68), (.84, .84), (.73, .95), (.6, 1.0), (.3, 1.0)]                    # breadth and depth down a bowl's side
FAT = [(1.0, .08), (1.035, .2), (1.035, .36), (.99, .52), (.88, .68), (.72, .82), (.5, .94), (.3, 1.0)]
def bowl(B, x, y, z, r, d, foot, seg=56, rail_=.5, mid=None, sec=None):
    """A gun's or a light's stand: a rolled rim, a deep round bowl flat underneath. `mid`: where its bottom lies, if not under its middle."""
    mx, mz = mid or (x, z); P_ = [(foot*.5, -d), (foot, -d), (lerp(foot, r, .45), -d*.93), (lerp(foot, r, .75), -d*.76), (lerp(foot, r, .93), -d*.5), (r-.02, -d*.24), (r, -.16), (r+.05, -.13), (r+.06, -.05), (r+.02, .01), (r-.1, .02)]
    if sec: P_ = [(q*r, -v*d) for q, v in sec[::-1]]+[(r+.04, -.04), (r+.03, .02), (r-.08, .03)]
    B.loft([[(lerp(x, mx, min(1, max(0, -v/d-.15)/.85))+q*math.sin(t), y+v, lerp(z, mz, min(1, max(0, -v/d-.15)/.85))+q*math.cos(t)) for t in [2*pi*i/seg for i in range(seg)]] for q, v in P_], 'grey', caps=True); B.lathe([(r-.09, y+.024), (0, y+.024)], x, 0, z, 'y', seg, 'grey'); B.ring(r-.0, .02, x, y-d*.22, z, 'y', seg, 5, 'grey')
    if rail_: q = [(x+(r-.05)*math.sin(t), z+(r-.05)*math.cos(t)) for t in [2*pi*i/28 for i in range(29)]]; B.tube([(a, y+rail_, b) for a, b in q], .015, 5, 'rail'); [B.tube([(a, y, b), (a, y+rail_, b)], .014, 4, 'rail') for a, b in q[::2]]
def crank(B, pts, r=.055): B.tube(fn.bend(pts, .22, 4), r, 9, 'grey')


HA = [(0, -33.0), (5.9, -33.0), (6.0, -30.0), (6.0, -8.0), (6.0, -4.0), (0, -3.9)]
HB = [(0, -28.6), (4.4, -28.5), (4.9, -26.0), (4.95, -12.0), (4.95, -5.0), (0, -4.9)]
RHO = [(0, -43.3), (3.0, -43.1), (5.2, -42.2), (6.7, -40.4), (7.25, -38.2), (7.3, -35.0), (6.9, -32.6), (5.8, -31.9), (0, -31.9)]
RUO = [(0, -43.0), (3.4, -42.95), (3.9, -42.8), (5.4, -41.5), (5.85, -40.6), (6.05, -38.0), (6.05, -34.0), (5.7, -32.4), (0, -32.2)]
RL = Out([(8.0, RHO, .0), (10.2, RHO, -.06), (10.5, RHO, -.14), (10.72, RHO, -.32), (10.86, RHO, -.6), (10.92, RHO, -.9)], (0, -37.4)); RT = Out([(10.88, RUO, 0), (12.6, RUO, -.05), (13.3, RUO, -.12), (13.65, RUO, -.26), (13.92, RUO, -.5), (14.1, RUO, -.8), (14.2, RUO, -1.15)], (0, -37.4), 96, 1); RH = RL
def houses(out, U, S15):
    A = P('Deckhouses'); A.crease = 40; out.append(A); g = lambda x, z: U(x, z)-.06
    q = slab(A, HA, g, D1, laps=(lambda x, z: U(x, z)+.12, 11.0)); w = slab(A, HB, D1-.02, D2, laps=(D1+.12,), R=.5)
    RH.draw(A, (), 13, None, 10.2, .8); A.loft([RL.ring(y) for y in (10.2, 10.5, 10.72, 10.86, 10.92)], 'grey', caps=False); A.prism(RL.o(10.92, .02), 10.89, 10.925, 'grey', bottom=False); A.loft([RT.ring(y) for y in (10.88, 12.4, 13.3, 13.65, 13.92, 14.1, 14.2)], 'grey', caps=False); A.prism(RT.o(14.2, .02), 14.17, 14.205, 'grey', bottom=False); A.tube(RT.ring(11.0, .02), .03, 5, 'grey', closed=True)
    for s in (1, -1):
        grille(A, on(q, where(q, lambda a, b: b >= -18.2), 12.55, s), 4.8, 2.1, 9, 3); grille(A, on(q, where(q, lambda a, b: b >= -26.6), 12.4, s), 1.7, 1.7, 3, 3)
        for z in (-14.6, -23.4, -28.8): x = Line(q).at(Line(q).L*where(q, lambda a, b: b >= z)); A.push(on(q, where(q, lambda a, b: b >= z), U(*x)+.1, s)); A.door(0, 0, 0, 'z+', .72, 1.62); A.pop()
        for z in (-13.2, -22.4, -25.0, -29.6): A.push(on(q, where(q, lambda a, b: b >= z), 11.2, s)); A.port(0, 0, 0, 'z+', .16); A.pop()
        for z in (-14.2, -23.0): A.push(on(w, where(w, lambda a, b: b >= z), D1+.1, s)); A.door(0, 0, 0, 'z+', .66, 1.55); A.pop()
        RH.door(A, 9.05, -34.4, (s,), .7, 1.4); A.push(RT.frame(13.75, -40.2, s)); A.tube(fn.bend([(0, -.4, -.2), (0, .35, -.05), (0, .5, .5)], .25, 4), .2, 16, 'grey'); A.lathe([(.2, .4), (.27, .55), (.3, .75), (.26, .76), (.2, .5), (0, .45)], 0, .5, 0, 'z', 20, 'grey'); A.pop()
        lines_on(A, S_([p for p in RL.half(10.7, -99, -.35) if p[0] > 2.5 and p[1] < -33.5], s), 10.9, every=1.3); lines_on(A, S_([p for p in RT.half(13.9, -99, -.25) if p[0] > .3 and p[1] < -36.0], s), 14.2, every=1.3); A.rungs(s*5.3, 9.2, 10.8, -41.9, 'x+' if s > 0 else 'x-', .4, .33, .3)
        A.push(T(s*1.75, 12.35, -43.0) @ RY(pi)); grille(A, Matrix.Identity(4), 2.9, 1.8, 2, 2); A.pop()
        [(A.push(T(s*1.3, 14.2, -36.7+.0) @ RY(s*(pi/2+.3*(k-1)))), A.pop()) for k in ()]; None
        lines_on(A, S_([(5.7, -8.6), (5.7, -29.4)], s), D1, every=1.5); lines_on(A, S_([(4.5, -13.4), (4.5, -27.6)], s), D2, every=1.5); A.rungs(s*6.02, 9.3, D1, -21.6, 'x+' if s > 0 else 'x-', .42, .33, .11); A.rungs(s*4.97, D1+.2, D2-.1, -21.2, 'x+' if s > 0 else 'x-', .42, .33, .11)
        # the house her after 12.7 cm stands over, its corner cut away
        b = [(5.9, -32.6), (8.5, -32.3), (8.9, -31.7), (8.75, -28.6), (6.9, -27.7), (5.9, -27.7)]; f = S_(b, s); A.prism(f, g, 12.3, 'grey', bottom=False); A.push(T(s*8.85, 10.7, -30.6) @ RY(s*pi/2)); A.lathe([(.2, -.02), (.2, .06), (.12, .12), (0, .13)], 0, 0, 0, 'z', 16, 'grey'); A.pop(); A.push(T(s*7.4, 9.1, -32.45) @ RY(pi)); A.door(0, 0, 0, 'z+', .64, 1.5); A.pop()
        # her air trunks by the forward 15.5 cm: slabs of plate with a broad roll down their outer shoulder
        y1 = 14.7; R = 1.05; pr = [(3.9, 8.6), (3.9, y1), (6.0-R, y1)]+[(6.0-R+R*math.sin(t), y1-R+R*math.cos(t)) for t in [pi/2*k/9 for k in range(1, 10)]]+[(6.05, 8.6)]; Z = [(7.85, .6), (7.9, .33), (8.05, .12), (8.4, 0), (13.0, 0), (13.4, .12), (13.6, .33), (13.66, .6)]
        A.loft([[(s*lerp(x, 4.9, e*.35), v-e*(v > 9) if v > 9 else v, z) for x, v in pr] for z, e in Z], 'grey'); [A.tube([(s*x*1.003, v+.004*(v > 9), z) for x, v in pr[1:]], .02, 5, 'grey') for z in (9.6, 11.2, 12.6)]; grille(A, T(s*4.95, 11.5, 13.67), 1.4, 2.6, 3, 5); A.push(T(s*6.06, 10.3, 12.4) @ RY(s*pi/2)); [A.cyl(.06, 2.6, -s*1.9, .55+.16*k, .16, 'x', 10, .01, 'dark') for k in range(3)]; [A.box(.06, .62, .26, -s*1.9+e, .72, .1, .02, 'grey') for e in (-.8, 0, .8)]; A.ring(.33, .07, s*.35, 1.1, .1, 'z', 20, 6, 'canvas'); [A.box(.5, .32, .4, -s*(1.0+.85*k), -1.3, .4, .05, 'grey') for k in range(3)]; A.pop(); A.push(T(s*6.06, 9.1, 9.2) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .62, 1.5); A.pop()
    # under her fore and after 15.5 cm turrets
    for i, (x, v, z, a) in enumerate(S15):
        if i > 1: A.lathe([(3.05, U(x, z)-.2), (3.05, v-.25), (2.9, v-.09), (0, v-.09)], x, 0, z, 'y', 60, 'grey'); continue
        b = 8.6 if i == 0 else 8.7; r0 = 2.15 if i == 0 else 2.5; dz = 1.6 if i == 0 else 0; v -= .6; A.loft([[(q*math.sin(a), y, z+dz*k+q*math.cos(a)) for a in [2*pi*c/72 for c in range(72)]] for q, y, k in ((r0+.25, b, 1), (r0+.1, b+.25, 1), (r0, b+.6, 1), (r0, v-2.4, 1), (r0+.1, v-2.1, .97), (2.6, v-1.5, .6), (3.15, v-.72, .08), (3.36, v-.58, 0), (3.44, v-.42, 0), (3.42, v-.2, 0), (3.3, v+.02, 0), (3.2, v+.04, 0), (2.3, v+.04, 0))], 'grey', caps=True); [A.ring(q, .024, x, y, z, 'y', 72, 5, 'grey') for q, y in ((3.18, v-.72),)]
        if i: [(A.push(T(x, v-1.15, z) @ RY(2*pi*k/26)), A.lathe([(.09, 0), (.05, .03), (0, .03)], 0, 0, 2.86, 'z', 8, 'dark'), A.pop()) for k in range(26)]
    # the house the after one stands on: its forward shoulders rolled round
    o = [(0, -51.2), (2.2, -51.1), (2.5, -50.95), (5.2, -48.6), (5.42, -48.2), (5.45, -44.4), (5.3, -43.2), (4.5, -42.6), (0, -42.5)]; m = slab(A, o, g, lambda x, z: 11.62, laps=(lambda x, z: U(x, z)+.12,), R=.62)
    for s in (1, -1):
        A.push(on(m, where(m, lambda a, b: b >= -46.3), 10.0, s)); A.ring(.34, .075, 0, .3, .1, 'z', 22, 7, 'canvas'); A.pop(); A.push(on(m, where(m, lambda a, b: b >= -44.6), 9.1, s)); A.door(0, 0, 0, 'z+', .66, 1.5); A.pop(); A.push(on(m, where(m, lambda a, b: b >= -48.0), 10.2, s)); A.lathe([(.2, 0), (.2, .08), (.1, .14), (0, .14)], 0, 0, 0, 'z', 14, 'grey'); A.pop(); lines_on(A, S_([(4.6, -43.0), (4.95, -44.2), (4.95, -48.0), (2.6, -50.3)], s), 11.62, every=1.1); grille(A, on(m, where(m, lambda a, b: b >= -49.8), 10.3, s), 2.0, 2.1, 2, 3); [A.tube([(s*5.46, 9.4+.32*k, -47.2), (s*5.58, 9.4+.32*k, -47.2), (s*5.58, 9.4+.32*k, -47.55), (s*5.46, 9.4+.32*k, -47.55)], .014, 4, 'rail') for k in range(8)]

    g0 = U(1, -52.6); A.lathe([(.62, g0-.1), (.55, g0+.05), (.55, g0+1.5)], 1.2, 0, -52.7, 'y', 28, 'grey'); A.tube(fn.bend([(1.2, g0+1.4, -52.7), (1.2, g0+2.5, -52.7), (2.1, g0+2.6, -52.4)], .6, 8), .55, 26, 'grey'); A.push(T(2.05, g0+2.6, -52.42) @ RY(1.25)); A.lathe([(.55, -.1), (.68, .15), (.74, .4), (.68, .41), (.5, .1), (0, .05)], 0, 0, 0, 'z', 26, 'grey'); A.pop()
    for s in (1, -1):                                                                    # the reels of wire on her deck beside it
        for x, z in ((7.05, -45.9), (6.6, -48.8)):
            y = U(x, z)+.72; A.cyl(.44, 1.7, s*x, y, z, 'z', 28, .02, 'dark'); [A.lathe([(.5, 0), (.5, .06), (0, .06)], s*x, y, z+e, 'z', 28, 'grey') for e in (-.92, .86)]; [A.tube([(s*x-.42, y-.74, z+e), (s*x, y, z+e), (s*x+.42, y-.74, z+e)], .04, 6, 'grey') for e in (-1.0, 1.0)]; [A.rod((s*x-.3, y-.5, z+e), (s*x+.3, y-.5, z+e), .03, 5, 'grey') for e in (-1.0, 1.0)]
        [A.box(.62, .26, .42, s*(8.05-.45*k), U(8, -41.5)+.15, -41.2-.72*k, .08, 'grey') for k in range(3)]


def stands(out, U, deck25):
    """The pans her light and high-angle guns stand in, her searchlights' and directors' pillars."""
    A = P('Gun_Stands'); A.crease = 40; out.append(A); LAMPS.clear(); seat = lambda x, z: U(x, z)
    for s in (1, -1):
        for (x, y, z), ro in zip(HAG, (6.6, 5.6, 7.3)):
            bowl(A, s*x, y, z, 3.17, 2.0, 2.0, 64, .55, (s*(x-.2), z), DEEP); b = U(ro, z)-.1; xf, lo_ = {0: (7.3, U(7.3, z)-.1), 1: (7.0, U(7.0, z)-.1), 2: (7.3, 12.0)}[HAG.index((x, y, z))]; A.loft([[(s*(lerp(x-.2, xf, t)+rx*math.copysign(abs(math.sin(a))**.8, math.sin(a))), v, z+rz*math.copysign(abs(math.cos(a))**.8, math.cos(a))) for a in [2*pi*i/40 for i in range(40)]] for rx, rz, v, t in ((1.95, 1.95, y-1.96, 0), (1.5, 1.6, y-2.35, .3), (.95, 1.25, y-2.95, .7), (.62, 1.02, y-3.7, 1), (.5, .92, y-4.6, 1), (.46, .85, lo_, 1)) if v > lo_ or v == lo_], 'grey', caps=True); A.beam((s*(xf-.2), y-3.2, z), (s*5.6, y-3.6, z), .7, 1.3, 'grey')
            crank(A, [(s*(x+.6), y-1.6, z+3.05), (s*(x+.6), y+1.6, z+3.25), (s*(x-1.6), y+3.1, z+3.4), (s*(x-2.4), y+3.0, z+3.2)], .06); A.push(T(s*(x+2.2), y+.03, z-1.6) @ RY(s*1.9)); A.box(.6, .3, .3, 0, .15, 0, .05, 'grey'); A.pop()
        for k, (x, y, z) in enumerate(P25):
            if k < 2: bowl(A, s*x, y, z, 1.93, 1.3, .55, 52, .0, (s*(x-.3), z), FAT); A.lathe([(.6, y-1.2), (.42, y-1.5), (.4, y-2.5), (.36, y-2.7), (0, y-2.75)], s*(x-.35), 0, z, 'y', 26, 'grey'); A.beam((s*(x-.4), y-2.2, z), (s*(x-1.8), y-2.5, z), .5, .6, 'grey')
            else:
                r = 2.04 if k == 2 else 1.9; bowl(A, s*x, y, z, r-.05, 1.0, 1.4, 52, .0, None, FAT[:-2]+[(.8, .95)])
                if k == 2:                                                                  # it stands on the shoulder of a tall narrow house, rolled at every corner
                    q_ = rnd([(1.6, z-1.9), (4.2, z-1.85), (x+1.45, z-1.2), (x+1.55, z), (x+1.4, z+1.2), (4.0, z+1.8), (1.6, z+1.85)], 2); A.loft([[(s*a, v, b) for a, b in q_] for v in (13.9, y-1.4)]+[[(s*lerp(a, x, .06), y-.9, lerp(b, z, .06)) for a, b in q_]], 'grey', caps=True); A.push(T(s*x, 14.3, z-1.86) @ RY(pi)); A.door(0, 0, .0, 'z+', .56, 1.4); A.pop()
                else: A.loft([[(s*lerp(x, x-.9, t)+rx*math.sin(a), v, lerp(z, -40.6, t)+rz*math.cos(a)) for a in [2*pi*i/32 for i in range(32)]] for rx, rz, v, t in ((1.45, 1.45, y-.94, 0), (1.05, 1.1, y-1.5, .25), (.75, .8, y-2.1, .55), (.6, .5, y-2.7, .9))], 'grey', caps=True); A.rod((s*(x+.5), y-1.2, z-.3), (s*(x+.5), 14.1, z-.3), .06, 8, 'grey')
        for x, z in deck25: y = U(x, z); A.lathe([(1.7, y-.1), (1.7, y+.26), (1.55, y+.3), (0, y+.3)], s*x, 0, z, 'y', 44, 'grey'); [A.locker(s*(x-2.4), y, z+e, .9, .7, .5, s*pi/2, 'grey') for e in (-.9, .5)]
        for k, (x, y, z) in enumerate(SL):
            # a light's pan: half round, its screen open on her middle side, the bracket of plate it hangs on
            c = [(x+1.55*math.sin(t), z+1.72*math.cos(t)) for t in [pi*i/18 for i in range(19)]]; c = [(x-1.0, z+1.72)]+c+[(x-1.0, z-1.72)]; f = S_(c, s); A.prism(f, y-.1, y, 'grey'); fn.screen(A, f, y-.1, y+.62, 1.2, plates=False); q = lambda t, v: [(lerp(a, s*(x-1.0+.7*t*0), t), y-v, lerp(b, z, t*.75)) for a, b in f]; A.loft([q(0, .1), q(.12, .3), q(.45, .6), q(.8, .95)], 'grey', caps=True); LAMPS.append(('sl_jpn110', s*x, y+.02, z, s))
            b, w = ((D1-1.2, 4.4), (D2-.1, 4.3), (D2-.1, 4.0), (D1-.1, 3.7))[k]; A.lathe([(.95, b), (.85, b+.3), (.8, y-1.2), (.95, y-.7), (1.05, y-.1)], s*w, 0, z, 'y', 32, 'grey'); [knee(A, (s*(w+.2), z+e), (s*(x+1.0), z+e), y-.08, .95, .05, True) for e in (-.85, .85)]
        q_ = [(4.9, -26.7), (3.0, -27.9), (0, -28.9)]; f_ = S_(q_, s); A.wall(f_, 19.2, 20.15, .06); A.prism(S_([(0, -27.7), (0, -28.9), (3.0, -27.9), (4.9, -26.7), (3.6, -25.6)], s), 19.2, 19.28, 'grey'); [knee(A, (s*a, -27.5), (s*a, b+.1), 19.2, .9, .06, True) for a, b in ((1.0, -28.5), (3.0, -27.9))]
        # her two high-angle directors a side: one on the deep cone by the tower, one on a pillar abaft it
        x, y, z = 7.5, 16.9, -3.95; A.loft([[(s*lerp(x, 6.7, t)+r*math.sin(a), y-v, z+r*math.cos(a)) for a in [2*pi*i/48 for i in range(48)]] for r, v, t in ((1.45, .0, 0), (1.62, .06, 0), (1.64, .3, 0), (1.62, .85, 0), (1.5, 1.25, .08), (.95, 3.0, .45), (.62, 4.2, .7), (.46, 5.0, .85), (0.01, 5.1, .9))], 'grey', caps=False); A.lathe([(1.6, y+.02), (0, y+.02)], s*x, 0, z, 'y', 40, 'grey'); [A.ring(1.65, .02, s*x, y-v, z, 'y', 48, 5, 'grey') for v in (.1, .8)]; A.push(T(0, y*.16, 0) @ Matrix.Diagonal((1, .84, 1, 1))); cupola(A, s*x, y, z, s*1.35, seed=3); A.pop(); A.push(T(s*x, y-.55, z) @ RY(s*1.0)); A.box(.62, .5, .1, 0, 0, 1.62, .03, 'grey'); A.pop(); A.beam((s*(x-.4), y-1.0, z), (s*5.6, y-1.4, z), 1.0, 1.6, 'grey')
        x, y, z = 4.8, 18.25, -11.5; A.lathe([(1.75, D2-.1), (1.62, D2+.15), (1.5, D2+.3), (1.5, y-.55), (1.7, y-.3), (1.74, y-.08), (1.72, y), (0, y)], s*x, 0, z, 'y', 48, 'grey'); A.push(T(0, y*.16, 0) @ Matrix.Diagonal((1, .84, 1, 1))); cupola(A, s*x, y-.02, z, s*1.2, seed=5); A.pop()
        # a shut sight on a tall drum amidships, for the light guns
        x, y, z = 3.95, 21.2, -22.45; A.lathe([(1.2, D2-.05), (1.02, D2+.3), (1.0, y-.4), (1.12, y-.15), (1.13, y), (0, y)], s*x, 0, z, 'y', 40, 'grey'); [A.ring(1.01, .02, s*x, v, z, 'y', 40, 5, 'grey') for v in (18.6, 20.4)]; tilted(A, s*x, y+.3, z, s*.9)


def away(q, e, c=(3.2, -1.5)):
    """A traced edge set e metres out from c, whichever way round it was traced."""
    if not e: return q
    a = fn.outset(q, e); far = lambda o: sum(math.dist(p, c) for p in o)/len(o); return a if (far(a) > far(q)) == (e > 0) else fn.outset(q, -e)
def tilted(B, x, y, z, yaw):
    """A tilted night glass: a drum cut off aslant under a rolled lid with two slots down it."""
    B.push(T(x, y, z) @ RY(yaw)); C_ = [2*pi*i/40 for i in range(40)]; R_ = 1.0; sl = lambda q: .5-.52*q; B.loft([[(k*R_*math.sin(a), v, k*R_*math.cos(a)) for a in C_] for k, v in ((.9, -.3), (1.05, -.12), (1.07, .02), (1.0, .08))]+[[(k*R_*math.sin(a), .1+h_*max(0, sl(k*R_*math.cos(a))), k*R_*math.cos(a)) for a in C_] for k, h_ in ((1.0, .1), (1.0, .8), (.985, .96), (.94, 1.04), (.85, 1.08), (.5, 1.08))], 'grey', caps=True); B.ring(1.05, .03, 0, .03, 0, 'y', 40, 6, 'grey')
    for q in (-.36, .36): B.push(T(q, .1+1.1*sl(0), 0) @ RX(math.atan(.57))); B.box(.42, .09, 1.5, 0, .0, 0, .03, 'grey'); B.cube(.24, .03, 1.25, 0, .05, 0, 'black'); B.pop()
    B.box(.5, .1, .3, 0, .16, 1.05, .03, 'grey'); B.pop()
def amber(B, x, y, z, r=.085):
    """A little hooded lamp left burning at a lookout's place."""
    return
def glasses(B, x, y, z, yaw):
    """Twin glasses on a post, as they stand along a lookout's rail."""
    B.push(T(x, y, z) @ RY(yaw)); B.lathe([(.09, -.5), (.05, -.42), (.05, 0), (.09, .02), (0, .05)], ax='y', seg=10, mat='dark'); B.box(.34, .05, .1, 0, .08, 0, .015, 'dark')
    for q in (-.11, .11): B.lathe([(.05, -.17), (.06, -.02), (.06, .06), (.085, .16), (.085, .24), (.07, .24), (0, .2)], q, .15, 0, 'z', 10, 'dark')
    B.pop()
def slot(B, F, y, h, back, step=.62, seed=0, tone='dark'):
    """An open bridge front: thin uprights and a rail in the gap, the lit space behind with its lookouts' glasses and lamps."""
    L = Line(F); n = max(2, round(L.L/step)); I = Line(fn.outset(F, -back))
    for k in range(n+1): q = L.at(L.L*min(.9995, max(.0005, k/n))); B.rod((q[0], y-.02, q[1]), (q[0], y+h+.03, q[1]), .026, 6, 'grey')
    for v, e in ((.0, .035), (h*.42, .016), (h, .035)): B.tube([(a, y+v, b) for a, b in F], e, 6, 'grey')
    B.wall(I.pts if hasattr(I, 'pts') else fn.outset(F, -back), y-.55, y+h+.05, .03, tone)
    for k in range(n):
        q = L.at(L.L*(k+.5)/n); w = L.yaw(L.L*(k+.5)/n+.001) if hasattr(L, 'yaw') else 0; c = Line(F).at(L.L*(k+.5)/n); o = Line(fn.outset(F, -.42)); g = o.at(o.L*(k+.5)/n)
        if (k+seed) % 3 == 0: amber(B, g[0], y+.02, g[1])
        elif (k+seed) % 3 == 1: glasses(B, g[0], y+.02, g[1], math.atan2(c[0]-g[0], c[1]-g[1]))
        else: B.box(.3, .26, .22, g[0], y-.02, g[1], .03, 'grey')
def flight(B, a, b, w=.42, mat='rail', rail_=0):
    """A ladder: two sides and its rungs."""
    a, b = Vector(a), Vector(b); d = b-a; u = Vector((d.z, 0, -d.x)); u = (u if u.length > .3 else Vector((1, 0, 0))).normalized()*w/2; n = max(2, round(d.length/.3)); [B.rod(tuple(a+q*u), tuple(b+q*u), .022, 5, mat) for q in (-1, 1)]; [B.rod(tuple(a+d*((k+.5)/n)-u), tuple(a+d*((k+.5)/n)+u), .014, 4, mat) for k in range(n)]
    if rail_: [B.tube([tuple(a+q*u), tuple(a+q*u+Vector((0, rail_, 0))), tuple(b+q*u+Vector((0, rail_, 0))), tuple(b+q*u)], .015, 4, mat) for q in (-1, 1)]
def landing(B, x0, x1, z0, z1, y, sides='ab'):
    """A little stage of bars with its rail."""
    B.cube(x1-x0, .03, z1-z0, (x0+x1)/2, y-.02, (z0+z1)/2, 'dark'); q = [(x0, z1), (x0, z0), (x1, z0), (x1, z1)]; B.tube([(a, y-.03, b) for a, b in q], .035, 5, 'grey', closed=True); lines_on(B, q, y, h=.85, wires=2, every=.7); [B.rod((x, y-.05, z0+.05), (x, y-.75, z1), .025, 5, 'grey') for x in (x0+.05, x1-.05)]


# ---- her tower ------------------------------------------------------------------------------------------------------------------------------------------------------------
# one skin from her weather deck to the foot of the compass bridge: the broad skirt, the shoulder it rolls in over, the round tower standing up out of it
SK = Form([(8.6, 8.42, 9.4, 9.95, -3.1), (10.4, 7.95, 9.2, 9.8, -3.1), (12.4, 7.3, 8.8, 9.6, -3.1), (14.0, 6.85, 8.2, 9.42, -3.1), (14.34, 6.76, 8.0, 9.34, -3.1), (14.36, 6.74, 7.98, 9.3, -3.1), (14.62, 6.0, 6.6, 7.2, -2.4), (14.75, 5.5, 5.75, 5.0, -1.1), (14.8, 5.4, 5.7, 4.3, -1.0), (17.6, 5.12, 5.5, 3.6, -.7), (19.2, 5.03, 5.45, 3.4, -.65), (20.2, 4.98, 5.45, 3.4, -.65), (22.0, 4.9, 5.4, 3.35, -.65)], 3.0, 96)
CON = Form([(8.6, 3.12, 3.8, 4.0, 3.2), (12.5, 2.94, 3.8, 3.84, 3.2), (17.5, 2.94, 3.8, 3.84, 3.2), (17.58, 3.0, 3.8, 3.92, 3.2), (17.72, 3.14, 3.85, 4.08, 3.2), (17.95, 3.18, 3.9, 4.14, 3.2), (19.3, 3.14, 3.95, 4.12, 3.2), (19.6, 3.1, 3.95, 4.08, 3.2), (19.74, 3.02, 3.9, 4.0, 3.2), (CT, 2.9, 3.8, 3.9, 3.2)], 2.3, 60)
# her compass bridge's front as its sill was traced: narrow and nearly pointed, drawn out aft to the breadth of the shaft; below it swells to the round tower
# her compass bridge as its sill was traced: a flat face 3.7 m across between hard corners, the sides running straight aft and outward to the shaft
CBW = [(0, -5.6), (3.0, -5.4), (3.9, -4.4), (3.98, -3.2), (3.8, -.8), (3.38, 1.16), (2.2, 4.1), (1.98, 4.66), (1.84, 4.9), (1.6, 4.98), (0, 5.06)]
CBD = [(4.95*abs(math.sin(a))**.8 if a not in (0, pi) else 0, -.6-5.45*math.copysign(abs(math.cos(a))**.8, math.cos(a))) for a in [pi*k/20 for k in range(21)]]
MIXD = [(lerp(a*4.75/4.95, 0, 0), b) for a, b in CBD]
CBM = [(0, -6.0), (1.6, -5.95), (3.0, -5.65), (3.95, -4.9), (4.35, -3.6), (4.3, -1.6), (3.9, .4), (3.2, 2.0), (1.85, 4.05), (1.5, 4.5), (1.2, 4.58), (0, 4.62)]
CB = Out([(20.12, CBD, .0), (20.3, CBD, -.12), (20.95, CBM, 0), (21.5, CBM, -.1), (21.7, CBW, -.4), (22.3, CBW, -.3), (22.44, CBW, -.28), (22.47, CBW, -.02), (22.6, CBW, 0), (24.0, CBW, 0)])
def SHO(y, e=0.0):
    """The shaft's half outline: a flat face 3.8 m across, flat sides standing out aft to a hard corner, rounded only behind."""
    a = table([(24.0, 3.55), (26, 3.75), (30, 3.95), (34, 4.05)])(y)+e; f = 3.06+e; c = 1.9+e*.6; n = 9
    return [((3.42+e)*math.sin(t), -3.6-(2.2+e)*math.cos(t)**.9) for t in [pi/2*k/9 for k in range(9)]]+[(3.42+e, -3.75), (3.45+e, -3.54), (a-.1, -3.48-e), (a, -3.36)]+[(lerp(a, c, k/n), lerp(-3.36, f, k/n)) for k in range(1, n)]+[(c, f), (c*.5, f), (0, f)]
def hard(B, rows, mat='grey', caps=False):
    """Plates between outlines of as many corners, one over another, every corner kept: rows of (height, half outline)."""
    B.loft([[(x, y, z) for x, z in mirror(o)] for y, o in rows], mat, caps=caps)
def side_at(o, z):
    """Where a half outline's port side stands at a place along her, and which way it faces."""
    for (a, b), (c, d) in zip(o, o[1:]):
        if min(b, d) <= z <= max(b, d) and abs(b-d) > 1e-6 and max(a, c) > .3: t = (z-b)/(d-b); return lerp(a, c, t), math.atan2(abs(d-b), -(c-a)*(1 if d > b else -1)*-1)
    return 0.0, pi/2
AFT_ = [(4.05*math.sin(t), -3.3-2.75*math.cos(t)) for t in [pi/2*k/9 for k in range(9)]]
FTW = AFT_[:0]+[(3.45*math.sin(t), -3.5-2.2*math.cos(t)) for t in [pi/2*k/9 for k in range(9)]]+[(3.62, -3.4), (3.62, -2.0), (3.62, -.4), (3.31, .25), (3.0, .9), (1.86, 3.12), (0, 3.14)]          # the wall in the gap under the top
BRW = [(1.98, 3.74), (3.5, .56)]                                                                       # the brow's two outer corners
TPN = AFT_+[(4.1, -3.2), (4.15, -2.0), (4.12, -.3), (3.98, .97), (3.12, 1.4), (1.82, 3.08), (0, 3.1)]             # the top's screen
WND = [(2.06, 3.56), (3.42, 1.55)]                                                                       # the plate that stands before it to throw the wind up
FT_ = Out([(32.0, FTW, 0), (34.0, FTW, 0)], (0, -.6), 96, 0); TP = Out([(33.9, TPN, 0), (35.33, TPN, 0)], (0, -.6), 96, 0)
FL, LIP = 33.95, 35.33                                                                   # the top's deck, its screen's lip


def tower_foot(out):
    B = P('Tower_Foot'); B.crease = 40; out.append(B); SK.draw(B, (10.6, 13.9, 17.5), 17, None, None, .3); B.tube(CON.ring(17.7, .03), .05, 6, 'grey', closed=True); B.tube(CON.ring(17.5, .02), .025, 5, 'grey', closed=True); CON.draw(B, (12.6,), 11, None, None, .35); B.prism(CON.o(CT, .01), CT-.05, CT, 'grey', bottom=False); lines_on(B, [p for p in fn.outset(CON.o(CT), -.1) if p[1] > 4.2 or abs(p[0]) > 2.4], CT, h=.8, wires=1, every=1.25)
    for s in (1, -1):
        # the block abaft it her breadth is carried up into, its roof falling to its outer edge, the corner sharp
        o = [(4.6, -8.9), (7.55, -8.8), (7.62, -8.6), (7.7, -5.6), (6.6, -3.4), (4.6, -2.6)]; hi = [(4.6, -8.7), (7.05, -8.6), (7.12, -8.4), (7.15, -5.6), (6.2, -3.6), (4.6, -2.9)]; f = [[(s*x, v if v < 9 else 18.45+.27*(z+4.8)-(x-4.6)*.05, z) for x, z in q] for v, q in ((8.6, [(x+(.75 if x > 5 else 0), z) for x, z in o]), (14.0, o), (18.7, hi))]; B.loft(f, 'grey', caps=True); B.tube([(s*(x+.01), 14.0, z) for x, z in o], .022, 5, 'grey'); lines_on(B, S_([(6.95, -8.4), (7.0, -5.8), (6.2, -4.0)], s), 17.7, every=1.1)
        grille(B, SK.frame(18.3, 1.95, s), 1.5, 1.45, 4, 2); B.push(T(s*7.52, 15.3, -6.35) @ RY(s*pi/2) @ RX(-.1)); grille(B, Matrix.Identity(4), 1.35, 2.3, 4, 3); B.pop(); grille(B, SK.frame(12.4, 5.5, s, .14), 1.7, 1.9, 4, 2)
        [(B.push(SK.frame(y_, z_, s)), B.box(w_+.1, .34, .06, 0, 0, .0, .015, 'grey'), [B.box(w_/n_-.07, .24, .04, w_*((k+.5)/n_-.5), 0, .04, .01, 'lit') for k in range(n_)], B.pop()) for y_, z_, w_, n_ in ((20.45, .25, 1.9, 4), (21.0, -2.6, 1.15, 3), (20.65, -2.6, 1.15, 3))]; SK.ports(B, 17.3, (.6, -3.2), .15); SK.rungs(B, 3.6, 9.4, 14.4, (s,)); SK.rungs(B, -1.6, 9.4, 14.0, (s,)); SK.door(B, 9.05, 2.2, (s,), .7, 1.6)
        B.push(SK.frame(10.7, 5.1, s)); inlet(B, .95, 1.1, .8); B.lathe([(.26, -1.4), (.26, -.55)], 0, 0, .3, 'y', 18, 'grey'); B.pop(); B.push(SK.frame(9.95, -5.1, s, .05)); [B.cyl(.07, 2.6, 0, .17*k, .1+.06*(k % 2), 'x', 10, .01, 'dark') for k in range(5)]; [B.box(.07, .95, .3, e, .33, .1, .02, 'grey') for e in (-.95, 0, .95)]; B.pop(); [(B.push(T(s*6.45, 9.42, -9.5-.62*k)), B.lathe([(.26, -.42), (.29, -.38), (.29, .38), (.26, .42), (0, .42)], 0, 0, 0, 'y', 18, 'red'), B.lathe([(.26, -.42), (0, -.42)], 0, 0, 0, 'y', 18, 'red'), B.pop()) for k in range(2)]
        for z, v in ((5.2, 18.95), (6.55, 18.95), (7.22, 18.95)): B.push(CON.frame(v, z, s)); B.box(.62, .2, .06, 0, 0, .01, .02, 'grey'); B.box(.54, .12, .03, 0, 0, .05, .005, 'lit'); B.pop()
        for z, v in ((5.6, 15.6), (5.9, 15.6), (6.2, 15.2)): B.push(CON.frame(v, z, s)); B.lathe([(.13, 0), (.13, .06), (.06, .1), (0, .1)], 0, 0, 0, 'z', 12, 'grey'); B.pop()
        CON.rungs(B, 5.3, 9.4, 19, (s,)); [B.lathe([(.15, 0), (.15, .22), (.2, .26), (.2, .44), (0, .5)], s*x, CT, z, 'y', 16, 'grey') for x, z in ((1.2, 5.6), (2.0, 4.6))]


def tower(out):
    B = P('Tower'); B.crease = 38; out.append(B); Y = [24.2, 25.4, 26.6, 27.8, 29.0, 30.0, 31.0, 32.0, 32.7, 33.16]; B.prism(mirror(SHO(33.16)), 33.1, 33.165, 'grey', bottom=False); loft_(B, [(y, SHO(y)) for y in Y], ())
    fr_ = lambda y, z, s=1: flip((lambda L: L.frame(L.where(lambda x, q: q >= z), y, .0))(Line(SHO(y)[6:])), s)
    for s in (1, -1):
        a_, b_ = (1.9, 3.06), (3.95, -3.36); l_ = math.dist(a_, b_); w_ = math.atan2(a_[1]-b_[1], b_[0]-a_[0]); m_ = flip(T(a_[0], 0, a_[1]) @ RY(w_), s); B.push(m_)      # x runs aft along her side, z out of it
        P_ = [(0, 32.6), (0, 30.72), (l_*.3, 30.7), (l_*.42, 30.52), (l_*.52, 30.1), (l_*.6, 29.5), (l_*.66, 28.7), (l_*.7, 27.8), (l_*.71, 26.0), (l_*.99, 26.0), (l_*.99, 32.6)]; P_ = [(x*s, y) for x, y in P_]; k_ = len(P_); B.add([(x, y, .09) for x, y in P_]+[(x, y, -.1) for x, y in P_], [tuple(range(k_))]+[(i, i+k_, (i+1) % k_+k_, (i+1) % k_) for i in range(k_)], 'grey')
        for x, y in ((.35, 30.35), (2.25, 31.35), (.9, 28.9), (2.9, 31.6)): B.lathe([(.17, 0), (.17, .1), (.12, .13), (.11, .1)], s*x, y, .02+.09*(y > 30.7), 'z', 18, 'grey'); B.lathe([(.11, .08), (0, .08)], s*x, y, .02+.09*(y > 30.7), 'z', 18, 'glass')
        B.door(s*l_*.62, 25.7, .02, 'z+', .72, 1.62); B.box(.62, .5, .1, s*1.25, 31.75, .12, .04, 'grey'); B.cube(.42, .32, .03, s*1.25, 31.75, .18, 'black'); B.box(.72, .06, .3, s*1.25, 32.03, .2, .01, 'grey'); B.box(.42, .16, .4, s*l_*.55, 29.35, .16, .03, 'dark'); B.pop()
        for x, y in ((1.0, 29.9), (1.45, 28.6), (.6, 31.6)): B.lathe([(.16, 0), (.16, .1), (.11, .12), (.11, .1)], s*x, y, 3.05, 'z', 18, 'grey'); B.lathe([(.11, .08), (0, .08)], s*x, y, 3.05, 'z', 18, 'glass')
    for y, z in (): B.push(fr_(y, z)); B.lathe([(.16, 0), (.16, .1), (.1, .16), (0, .17)], 0, 0, 0, 'z', 14, 'grey'); B.pop()
    for s in (1, -1):
        # the round stand on her shoulder with its glasses, the curved screen that runs aft from it
        q_ = [(1.7, 2.7), (1.95, 2.92), (2.25, 2.86), (3.9, 2.14), (4.22, 1.86), (4.34, 1.5), (4.3, .3), (4.1, .02), (3.0, -.1)]; y = 27.12; w = lambda v, e=0.0, k=0.0: [(s*lerp(a-e*(a > 2.5), 3.1, k), v+k*.0, lerp(b-e*(b > 1), 1.2, k)) for a, b in q_]; B.loft([w(24.75, .3, .12), w(25.0, .04), w(25.1, 0), w(y-.05, 0), w(y, .03)], 'grey', caps=True); lines_on(B, [(s*2.2, 2.75), (s*3.9, 2.02), (s*4.2, 1.7), (s*4.2, .3)], y, h=.5, wires=1, every=.55)
        B.lathe([(.3, y), (.3, y+.06), (.2, y+.12), (.2, y+.3), (.3, y+.36), (.3, y+.75), (.22, y+.85), (.13, y+.9), (.13, y+1.05), (0, y+1.1)], s*3.45, 0, 1.55, 'y', 18, 'grey'); [B.lathe([(.09, .2), (.09, .42), (.07, .43), (0, .4)], s*3.45+q, y+.55, 1.55, 'z', 12, 'dark') for q in (-.13, .13)]; B.lathe([(.2, -.1), (.2, .16), (.12, .22), (0, .23)], s*4.32, 26.85, .55, 'x' if s > 0 else '-x', 14, 'white')
        o = [(3.0, 1.35), (4.2, 1.3), (4.78, 1.0), (5.02, .6), (5.02, -.1), (4.62, -3.1), (4.42, -3.45), (4.0, -3.6), (3.2, -3.6)]; c = S_(o, s); y = 25.62; e_ = lambda d: S_(away(o, d, (3.2, -1.2)), s); f_ = lambda v, d: [(a, v-.045*(b+1.2), b) for a, b in e_(d)]; B.loft([[(lerp(a, s*3.2, .35), 25.2-.02*b, b*.8-.3) for a, b in c], f_(25.3, -.16), f_(25.36, .0), f_(26.0, 0), f_(26.36, .03), f_(26.5, .12), f_(26.54, .12), f_(26.38, -.02), f_(y, -.04)], 'grey', caps=False); B.prism(e_(-.03), y-.02, y+.02, 'grey', bottom=False)
        [glasses(B, s*x, 26.42, z, s*a) for x, z, a in ((4.55, .2, 1.3), (4.3, -1.3, 1.5), (4.1, -2.5, 1.6))]; amber(B, s*4.0, 26.42, -2.95); [B.rod((s*x, 25.62, z), (s*(x+.25), 26.75, z+.3), .035, 6, 'dark') for x, z in ((4.1, -.4), (4.25, -.35), (4.4, -.3))]; B.box(.5, .35, .45, s*4.0, 25.95, -.45, .05, 'dark'); B.box(.5, .4, .6, s*3.95, 26.25, -1.9, .1, 'canvas')
        # two hooded night sights hung on her quarter, the after one a step higher
        for x, y, z, a in ((3.7, 27.27, -4.3, 1.2), (3.35, 28.15, -5.35, 1.4)): mg.hood(B, s*x, y, z, s*a, .82, 1.55)
        for x, y, z, d, R_, mz in ((3.35, 28.15, -5.35, 2.4, .97, -5.0),): B.loft([[(s*lerp(x, 3.4, t)+r*math.sin(a), y-v, lerp(z, mz, t)+r*math.cos(a)) for a in [2*pi*i/44 for i in range(44)]] for r, v, t in ((R_-.12, -.02, 0), (R_, .03, 0), (R_+.02, .12, 0), (R_+.02, 1.0, .0), (R_-.06, d*.62, .1), (R_-.4, d*.9, .5), (.1, d, .7))], 'grey', caps=True)
        w_ = rnd([(3.2, -1.75), (3.75, -2.35), (4.75, -3.3), (5.04, -3.9), (5.02, -4.5), (4.7, -5.3), (4.1, -6.0), (3.0, -6.1)], 2); B.loft([[(s*lerp(a, 3.05, t), v, lerp(b, -4.75, t*.9)) for a, b in w_] for v, t in ((27.27, .03), (27.25, 0), (27.0, 0), (26.65, .07), (26.05, .33), (25.55, .62), (25.25, .84), (25.17, .97))], 'grey', caps=True); B.lathe([(.9, 27.25), (.9, 27.33), (.84, 27.35)], s*3.7, 0, -4.3, 'y', 40, 'grey')
        B.prism(S_([(2.4, -5.2), (5.2, -5.25), (5.35, -5.5), (5.3, -6.2), (2.2, -6.3)], s), 31.62, 31.68, 'dark'); [B.rod((s*a, 31.25, z), (s*b, 31.6, z), .03, 5, 'grey') for z in (-5.4, -6.15) for a, b in ((2.6, 5.2),)]; [B.rod((s*x, lerp(31.25, 31.6, (x-2.6)/2.6), z), (s*(x+.4), 31.6, z), .018, 4, 'grey') for z in (-5.4, -6.15) for x in (2.6, 3.1, 3.6, 4.1, 4.6)]; lines_on(B, S_([(3.0, -5.3), (5.2, -5.35), (5.2, -6.15), (2.6, -6.2)], s), 31.68, h=.8, wires=2, every=.8); B.rod((s*5.15, 31.6, -6.0), (s*5.15, 34.3, -6.0), .035, 6, 'grey')
    # the ladders up the round of her after face, from stage to stage
    z = -5.85; landing(B, 1.2, 2.3, -6.35, -5.3, 32.2); landing(B, -.2, 1.75, -6.55, -5.7, 29.85); landing(B, -2.4, -.9, -6.5, -5.6, 25.66)
    for a, b in (((1.9, 32.2, z-.25), (1.95, FL, z-.05)), ((.95, 29.85, z-.35), (1.75, 32.2, z-.25)), ((-1.3, 25.66, z-.3), (.45, 29.85, z-.35)), ((-2.0, 22.4, z-.3), (-1.55, 25.66, z-.3))): flight(B, a, b, .45)
    # before her shaft: the shut sight on its short column, and a tilted night glass in an egg of plate either side of it
    y, z = 27.35, 4.0; B.lathe([(.92, 24.75), (.92, y-.06), (.88, y), (0, y)], 0, 0, z, 'y', 40, 'grey'); B.beam((0, 26.05, z), (0, 26.05, 2.6), 1.84, 2.6, 'grey'); B.lathe([(.56, 0), (.6, .05), (.6, .5), (.52, .72), (.34, .86), (.1, .92), (0, .92)], 0, y, z, 'y', 34, 'grey'); B.ring(.61, .02, 0, y+.07, z, 'y', 34, 5, 'grey')
    for a in (.95, -.95, 0): B.push(T(0, y+.36, z) @ RY(a)); B.lathe([(.13, .54), (.13, .7), (.08, .73), (0, .73)], 0, 0, 0, 'z', 16, 'grey'); B.box(.1, .3, .08, .2, 0, .6, .02, 'grey'); B.pop()
    for s in (1, -1):
        x, y, z = 1.72, 25.72, 3.95; B.lathe([(.98, 24.72), (.98, y-.32), (0, y-.32)], s*x, 0, z, 'y', 44, 'grey'); B.ring(.99, .02, s*x, 25.2, z, 'y', 44, 5, 'grey')
        tilted(B, s*x, y, z, s*.35)


def compass(out):
    """The compass bridge: a round bow of plate, one low slot of glass round its face, the roof running back up into the shaft; the walk that stands out on either beam of it."""
    B = P('Compass_Bridge'); B.crease = 28; out.append(B)
    # a prow of flat plate: its face 4.8 m across under the roof and 1.2 m at the foot, its sides leaning out from there; the lit windows close under the roof's edge
    foot = [(0, -6.05), (3.2, -5.5), (4.1, -3.6), (4.2, -.6), (3.7, 1.2), (2.35, 3.1), (1.5, 4.35), (.62, 5.36), (0, 5.36)]; mid = [(0, -6.0), (3.1, -5.6), (4.3, -3.6), (4.35, -.8), (3.95, 1.0), (3.05, 2.55), (2.15, 3.75), (1.33, 5.38), (0, 5.38)]
    head_ = [(0, -5.9), (3.05, -5.5), (3.95, -3.5), (3.98, -.9), (3.85, .9), (3.6, 2.2), (3.05, 3.4), (2.4, 5.46), (0, 5.46)]; at_ = lambda y, e=0.0: (lambda q: [(x+e*(x > 0)*.8, z+e*(1 if z > 1 else 0)) for x, z in q])([(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for lo, hi, t in [(foot, mid, (y-19.7)/2.6) if y < 22.3 else (mid, head_, (y-22.3)/2.2)] for a, b in zip(lo, hi)]); R9 = 24.8
    hard(B, [(19.7, foot), (22.3, mid), (24.1, at_(24.1))]); hard(B, [(24.1, at_(24.1)), (24.38, at_(24.38)), (24.38, at_(24.38, -.06)), (24.72, at_(24.5, -.06)), (24.72, at_(24.5, .05)), (R9, at_(24.5, .06))]); B.prism(mirror(at_(24.5, .07)), R9-.04, R9+.002, 'grey', bottom=False)
    
    for s in (1, -1):
        q = at_(24.5, -.03)
        for (a, b), (c, d), n in ((q[8], q[7], 5), (q[7], q[6], 4), (q[6], q[5], 3), (q[5], q[4], 3)):                                          # her windows, a pane to each bay
            for k in range(n): u0, u1 = (k+.09)/n, (k+.91)/n; p0, p1 = (s*lerp(a, c, u0), lerp(b, d, u0)), (s*lerp(a, c, u1), lerp(b, d, u1)); w = math.atan2(p1[1]-p0[1], p1[0]-p0[0]); B.beam((p0[0], 24.55, p0[1]), (p1[0], 24.55, p1[1]), .06, .27, 'lit')
        for u, v in ((.3, 21.4), (.72, 20.6), (.45, 23.3)): x, z = lerp(at_(v)[7][0], at_(v)[6][0], u), lerp(at_(v)[7][1], at_(v)[6][1], u); B.push(flip(T(x, v, z) @ RY(1.0), s)); B.lathe([(.16, -.03), (.16, .1), (.11, .12), (.11, .09), (0, .09)], 0, 0, 0, 'z', 16, 'grey'); B.pop()
        for x, v in ((.5, 21.2), (.85, 22.9)): B.lathe([(.15, -.02), (.15, .1), (.1, .12), (.1, .09), (0, .09)], s*x, v, 5.4, 'z', 16, 'grey')
        # the walk: a fat rounded sponson, hooded sights at its fore end and middle, two tall cabinets behind curved screens
        o_ = [(3.0, -5.3), (4.7, -5.2), (5.15, -4.7), (5.3, -3.6), (5.3, -2.2), (5.16, -1.3), (5.05, -.5), (5.05, .5), (5.2, 1.3), (5.12, 2.45), (4.6, 2.98), (3.9, 3.14), (3.0, 3.16)]; c = S_(rnd(o_, 1), s); fy = 22.5; w = lambda v, k, e=0.0: [(lerp(a-s*e*(abs(a) > 3.8), s*3.2, k), v+.012*(-.4-b), lerp(b-e*(b > 2.4), -1.0, k*.3)) for a, b in c]; B.loft([w(fy-1.0, .6), w(fy-.95, .2), w(fy-.85, .05), w(fy-.68, .0), w(fy-.1, 0), w(fy-.03, 0, .02), w(fy, 0, .07)], 'grey', caps=True); B.prism([(p[0], p[2]) for p in w(0, .0, .08)], lambda x, z: fy+.012*(-.4-z)-.02, lambda x, z: fy+.012*(-.4-z)+.006, 'grey', bottom=False)
        for x, z, a in ((4.2, 1.75, 1.2), (4.0, -2.6, 1.35)): v = fy+.012*(-.4-z); B.lathe([(.86, v-.86), (.98, v-.72), (1.0, v-.1), (.98, v+.05), (.9, v+.08), (0, v+.08)], s*x, 0, z, 'y', 40, 'grey'); mg.hood(B, s*x, v+.07, z, s*a, .82, 1.5)
        B.lathe([(.86, 22.2), (.86, 25.3)], s*3.72, 0, -.62, 'y', 40, 'grey'); [B.ring(.865, .018, s*3.72, v, -.62, 'y', 40, 4, 'grey') for v in (22.9, 24.6)]; B.push(T(s*3.72, 24.35, -.62) @ RY(s*1.0)); B.box(.36, .2, .06, 0, 0, .86, .02, 'grey'); B.cube(.28, .13, .03, 0, 0, .9, 'black'); B.pop(); lines_on(B, S_([(4.0, 1.1), (4.75, .4), (4.95, -.6), (4.95, -1.4)], s), fy, h=.55, wires=1, every=.6)
        for z, W_, h_, x in ((-4.1, 1.55, 2.42, 2.95),):
            rolled(B, T(s*x, fy, z) @ RY(s*pi/2), W_, h_, 1.35, .16); [(B.lathe([(.1, 0), (.1, .14), (.15, .18), (.15, .26)], s*(x+.7), fy+h_-.03, z+e, 'y', 14, 'grey'), B.lathe([(.15, -.12), (.17, .05), (.15, .16), (.12, .15), (0, .05)], s*(x+.7), fy+h_+.3, z+e, 'x' if s > 0 else '-x', 14, 'dark')) for e in (-.38, .38)]
        # the prow-shaped screen between the hoods, rolled out at its lip; the round one about the after cabinet
        for q, lo, hi, fl in (([(5.0, -3.1), (5.45, -3.3), (5.72, -3.9), (5.7, -4.7), (5.3, -5.4), (4.6, -5.8)], fy-.3, 23.3, .1),):
            q = rnd(q, 2); B.loft([[(a, v, b) for a, b in S_(away(q, e, (3.0, -1.0 if q[0][1] > 0 else -4.2)), s)] for v, e in ((lo-.35, -.3), (lo-.1, -.04), (lo+.3, 0), (hi-.18, .02), (hi-.05, fl*.7), (hi, fl), (hi+.02, fl), (hi-.06, fl*.6), (hi-.2, -.04), (lo+.3, -.05), (lo+.05, -.1))], 'grey', caps=False); [glasses(B, s*x, hi-.12, z, s*a) for x, z, a in (((4.6, -.2, 1.5),) if q[0][1] > 0 else ((5.1, -4.0, 1.5), (5.0, -4.9, 1.9)))]; amber(B, s*(4.5 if q[0][1] > 0 else 5.2), hi-.1, (-.9 if q[0][1] > 0 else -4.45))
        # and the signalmen's platform behind it, a step lower
        o_ = [(4.4, -5.3), (5.6, -5.25), (5.85, -5.7), (5.6, -6.35), (4.9, -7.0), (3.4, -7.85), (1.7, -8.2), (0, -8.3)]; q = rnd(o_, 1); fy2, t2 = 22.45, 23.62; g_ = lambda v, e: [(a, v, b) for a, b in S_(away(q, e, (0, -4.5)), s)]; B.prism(S_(q+[(0, -5.4), (3.0, -5.2)], s), fy2-.06, fy2, 'grey', bottom=True); B.prism(S_(q+[(0, -5.4), (3.0, -5.2)], s), fy2, fy2+.004, 'grey', bottom=False); B.loft([g_(21.45, -.75), g_(21.65, -.3), g_(21.95, -.06), g_(22.3, 0), g_(t2-.2, .02), g_(t2-.04, .1), g_(t2, .11), g_(t2-.06, .05), g_(t2-.2, -.03), g_(fy2, -.05)], 'grey', caps=False); B.loft([g_(21.45, -.75), [(s*lerp(abs(a), 1.0, .5)*(a != 0), 21.4, lerp(b, -5.6, .55)) for a, _, b in g_(0, 0)]], 'grey', caps=False)
        flagbag(B, s*4.7, fy2+.1, -5.9, 1.3); lamp60(B, s*5.5, t2-.75, -6.45, s*2.2); amber(B, s*5.2, t2-.05, -6.0); amber(B, s*4.6, t2-.05, -6.7); glasses(B, s*2.6, t2, -7.6, pi+s*.3); glasses(B, s*3.7, t2, -7.2, pi-s*.5); B.push(T(s*5.95, fy2, -5.0)); lines_on(B, circle(.35, .1, .5, 10), -.3, h=1.0, wires=3, every=.45); B.prism(circle(.35, .1, .5, 14), -.34, -.3, 'dark'); B.pop(); [B.rod((s*5.9, 22.1, -5.0+e), (s*4.9, 20.6, -5.2+e*.4), .04, 6, 'grey') for e in (-.35, .35)]
    flight(B, (-1.9, 22.0, -8.2), (-3.2, 18.3, -10.2), .55, rail_=.8); landing(B, -2.5, -1.2, -8.95, -8.15, 22.0)


def fighting(out):
    """The upper bridge under her top: a double-lipped brow over a comb of deep knees, its slot of windows, the round balconies on her beams, the top's tall screen over all."""
    B = P('Fighting_Bridge'); B.crease = 28; out.append(B); wall_ = lambda e=0.0: [(x+e*(x > .2), z+e*(1 if z > 0 else -1)) for x, z in FTW]
    hard(B, [(32.3, wall_()), (FL, wall_())]); B.prism(mirror(wall_(-.04)), 32.4, 32.45, 'grey', bottom=False)
    # the pale panes across the face of it, the two dark openings on either beam
    for s in (1, -1):
        for (a, b), (c, d), n in (((0, 3.17), (1.86, 3.15), 4), ((1.88, 3.13), (3.02, .92), 5)):
            for k in range(n): u0, u1 = (k+.07)/n, (k+.93)/n; B.beam((s*lerp(a, c, u0), 33.44, lerp(b, d, u0)), (s*lerp(a, c, u1), 33.44, lerp(b, d, u1)), .05, .62, 'glass'); B.rod((s*lerp(a, c, k/n), 33.08, lerp(b, d, k/n)+.05), (s*lerp(a, c, k/n), 33.82, lerp(b, d, k/n)+.05), .03, 5, 'grey')
        for z0, z1 in ((.05, -1.25), (-1.5, -2.9)):
            q = [(z0-.12, 33.12), (z0, 33.22), (z0, 33.72), (z0-.12, 33.82), (z1+.12, 33.82), (z1, 33.72), (z1, 33.22), (z1+.12, 33.12)]; B.add([(s*3.645, v, z) for z, v in q], [tuple(range(8)) if s < 0 else tuple(range(8))[::-1]], 'black'); B.tube([(s*3.65, v, z) for z, v in q], .045, 6, 'grey', closed=True)
    # the brow: flat plate on three faces, open cells along its top, its under side sloped back into the shaft over a row of knees
    wn = lambda o, y, e=0.0, k=0.0: [(-lerp(x+e, i[0], k), y, lerp(z+e*.6, i[1], k)) for (x, z), i in list(zip(o, ((1.9, 3.1), (3.0, .75))))[::-1]]+[(lerp(x+e, i[0], k), y, lerp(z+e*.6, i[1], k)) for (x, z), i in zip(o, ((1.9, 3.1), (3.0, .75)))]
    rows_ = [wn(BRW, 33.05, -.03), wn(BRW, 33.05, .02), wn(BRW, 32.98, .05), wn(BRW, 32.64, .04), wn(BRW, 32.58, 0), wn(BRW, 32.56, -.08), wn(BRW, 31.5, 0, .97)]; B.loft([[r_[j] for r_ in rows_] for j in range(4)], 'grey', caps=True)
    def cells(o, i, y, n, d):
        """A double wall's open top: the lip of it, dark wells between its webs."""
        for j in range(len(o)-1):
            a, b, c_, e_ = o[j], o[j+1], i[j], i[j+1]; g_ = lambda t, k: (lerp(lerp(a[0], b[0], t), lerp(c_[0], e_[0], t), k), lerp(lerp(a[1], b[1], t), lerp(c_[1], e_[1], t), k)); w0, w1, w2, w3 = g_(0, .0), g_(1, .0), g_(1, 1), g_(0, 1); B.prism([w0, w1, w2, w3], y-d, y-d+.01, 'black', bottom=False)
            for t in [q/n for q in range(n+1)]: p, q = g_(t, 0), g_(t, 1); B.beam((p[0], y-d/2, p[1]), (q[0], y-d/2, q[1]), .035, d, 'grey')
            for k in (0, 1): p, q = g_(0, k), g_(1, k); B.beam((p[0], y-.03, p[1]), (q[0], y-.03, q[1]), .06, .06, 'grey')
    full = lambda o: [(-x, z) for x, z in o[::-1]]+list(o); cells(full([(1.98, 3.74), (3.5, .56)]), full([(1.82, 3.3), (3.12, .52)]), 33.1, 11, .07); B.wall(full([(1.86, 3.36), (3.16, .52)]), 32.7, 33.1, .04)
    for s in (1, -1):
        for k in range(6): t = (k+.5)/6; a, b = (lerp(1.95, 3.0, t), lerp(3.0, .8, t)), (lerp(1.98, 3.5, t), lerp(3.72, .56, t)); w = math.atan2(s*.86, .5); d_ = .62; B.push(T(s*(a[0]+.02), 32.55, a[1]) @ RY(w)); B.side([(-.05, 0), (d_, 0), (d_-.05, -.1), (.02, -1.15), (-.05, -1.15)], .05, 0, mat='grey'); B.pop()
    for k in range(7): B.push(T(lerp(-1.6, 1.6, k/6), 32.55, 3.06)); B.side([(-.05, 0), (.62, 0), (.56, -.1), (.02, -1.1), (-.05, -1.1)], .05, 0, mat='grey'); B.pop()
    for s in (1, -1):
        o = [(3.4, -3.75), (4.2, -3.4), (4.75, -2.6), (4.9, -1.6), (4.75, -.7), (4.2, .1), (3.46, .72), (3.0, .9)]; c = S_(rnd(o, 2), s); w = lambda v, k: [(lerp(a, s*3.6, k), v, lerp(b, -1.4, k*.6)) for a, b in c]; fy = 32.0; B.loft([w(31.0, .8), w(31.06, .3), w(31.12, .06), w(31.2, .0), w(32.1, .0), w(32.9, 0), w(32.95, .01), w(32.9, .03), w(fy, .03)], 'grey', caps=False); B.prism([(p[0], p[2]) for p in w(0, .03)], fy-.01, fy, 'grey', bottom=False)
        B.tube([(x*1.002, 32.2, z) for x, z in c], .02, 4, 'grey')
        [big_glasses(B, s*x, fy, z, s*a, .14) for x, z, a in ((4.5, -2.6, 1.9), (4.6, -1.0, 1.57), (4.2, .2, 1.2))]; B.lathe([(.2, 0), (.2, .5), (.3, .6), (.3, .8), (.2, .85), (0, .85)], s*4.95, 32.3, -2.7, 'y', 14, 'grey')
        q = [(3.4, -3.5), (4.08, -3.5), (4.14, -3.42), (4.0, -1.8), (3.92, -1.7), (3.2, -1.7)]; f = S_(q, s); w = lambda v, k: [(lerp(a, s*4.1, k), v, lerp(b, -2.95, k)) for a, b in f]; B.loft([w(29.72, .25), w(29.76, .08), w(29.86, 0), w(31.6, 0)], 'grey', caps=True); [B.tube([(s*4.1, 30.0, z), (s*4.1, 31.1, z)], .016, 4, 'grey') for z in (-3.1,)]
    # the top: a walk all round behind a tall screen of flat plates; before its fore part a second plate stands clear, webs between, to throw the wind up
    tp = lambda e: [(x+e*(x > .05)*.9, z+e*(1 if z > .9 else (-1 if z < -3.3 else 0))) for x, z in TPN]; hard(B, [(33.72, wall_()), (33.86, tp(-.06)), (33.92, tp(0)), (LIP-.04, tp(.02)), (LIP, tp(.03)), (LIP, tp(-.05)), (LIP-.1, tp(-.06)), (FL, tp(-.06))]); B.prism(mirror(tp(-.05)), FL-.05, FL, 'canvas', bottom=False); B.tube([(x, LIP, z) for x, z in mirror(tp(-.01))], .04, 6, 'grey', closed=True)
    o_, i_ = full(WND), full([(1.82, 3.12), (3.06, 1.33)]); lift = LIP+.03; pf = [(33.8, .04), (33.86, .1), (34.2, .02), (34.6, -.02), (35.0, .02), (35.3, .08), (lift, .1), (lift, .04), (35.2, .02), (34.6, -.07), (34.0, -.03), (33.8, -.02)]; ux = [(-.83, .55), (-.4, .92), (.4, .92), (.83, .55)]; B.loft([[(x+u[0]*e, v, z+u[1]*e) for v, e in pf] for (x, z), u in zip(o_, ux)], 'grey', caps=True)
    cells([(x+u[0]*.05, z+u[1]*.05) for (x, z), u in zip(o_, ux)], i_, lift, 5, .5)
    L_ = Line(TP.o(34.6)+TP.o(34.6)[:1]); [(B.push(L_.frame(L_.L*(k+.5)/34, FL, -.1)), B.side([(0, 0), (-.3, 0), (-.03, 1.1), (0, 1.1)], .025, 0, mat='grey'), B.pop()) for k in range(34)]
    B.lathe([(.16, -.02), (.16, .12), (.24, .18), (.24, .3), (0, .3)], -.9, 34.6, 3.6, 'z', 16, 'grey')
    for s in (1, -1):                                                                                     # her night lamps on the screen's side
        [(B.lathe([(.17, 0), (.2, .06), (.2, .22), (.12, .28), (0, .28)], s*4.12, 34.62+v, z, 'x' if s > 0 else '-x', 16, 'dark')) for z, v in ((.05, 0), (-.35, .22))]
    for s in (1, -1):
        W_ = [(1.5, 2.65), (2.75, 1.0), (3.5, .4), (3.66, -.6), (3.66, -2.2), (3.5, -3.6)]; M_ = Line(W_); [(lambda q, w: (B.lathe([(.17, FL), (.17, FL+.06), (.11, FL+.14), (.09, FL+.75), (0, FL+.75)], s*q[0], 0, q[1], 'y', 12, 'grey'), glasses(B, s*q[0], LIP+.02, q[1], s*w)))(M_.at(M_.L*(k+.3)/8.6), .5+.17*k) for k in range(9)]; voicepipes(B, s*.5, FL, 2.6, 0, 2, .95); B.rod((s*1.4, 34.8, 3.4), (s*1.7, 35.05, 4.5), .035, 6, 'grey'); B.lathe([(.12, -.12), (.14, 0), (.14, .16), (.1, .22), (0, .22)], s*1.7, 35.1, 4.5, 'y', 14, 'grey')
        # the signal yard off her shoulder: a broad root with a walk on it, tapering out and aft; the lighter spar that stays it
        a, b = Vector((s*YARD[0][0], *YARD[0][1:])), Vector((s*YARD[1][0], *YARD[1][1:])); w_, l = math.atan2((b-a).x, (b-a).z), (b-a).length; B.push(T(*a) @ RY(w_) @ RX(-math.asin((b-a).y/l)))
        B.loft([[(-w2, -h2, z), (w2, -h2, z), (w2, .08, z), (-w2, .08, z)] for z, w2, h2 in ((-.35, .4, .5), (.75, .44, .46), (1.25, .2, .34), (3.0, .16, .26), (5.5, .12, .16), (l, .07, .08))], 'grey'); wv = table([(0, .46), (.8, .42), (1.3, .2), (l, .08)]); [B.tube([(q*wv(l*t), .08, l*t), (q*wv(l*t), .8, l*t)], .013, 4, 'rail') for q in (-1, 1) for t in (0, .12, .24, .38, .52, .66, .8, .94)]; [B.tube([(q*wv(l*t), .08+v, l*t) for t in (0, .12, .24, .52, .94)], .012, 4, 'rail') for q in (-1, 1) for v in (.38, .72)]
        [B.lathe([(.035, 0), (.07, -.05), (.07, -.15), (0, -.2)], 0, -lerp(.5, .1, t), l*t, 'y', 8, 'dark') for t in (.35, .47, .58, .69, .8, .92)]; B.lathe([(.13, 0), (.13, .36), (.2, .4), (.2, .62), (.07, .72), (0, .74)], 0, .08, l*.3, 'y', 14, 'grey')
        for t, v in ((.82, 1.0), (.98, .85)): B.lathe([(.05, 0), (.035, v), (0, v)], 0, .08, l*t, 'y', 8, 'grey'); [B.rod((0, v+.06, l*t), (.24*math.sin(q), v+.06, l*t+.24*math.cos(q)), .011, 4, 'dark') for q in (0, 2.1, 4.2)]; [B.lathe([(0, -.06), (.06, 0), (0, .06)], .24*math.sin(q), v+.06, l*t+.24*math.cos(q), 'y', 8, 'dark') for q in (0, 2.1, 4.2)]
        B.lathe([(.0, -.12), (.24, -.1), (.32, 0), (.32, .1), (.0, .14)], .0, .5, .35, 'x', 20, 'dark'); B.pop(); c, d = Vector((s*3.4, 34.5, -5.2)), Vector((s*6.6, 35.35, -8.6)); [B.rod(tuple(c+Vector((0, e, 0))), tuple(d+Vector((0, e*.4, 0))), .03, 6, 'grey') for e in (0, .5)]; [B.rod(tuple(c.lerp(d, k/7)+Vector((0, .5*(1-.6*k/7), 0))), tuple(c.lerp(d, min(1, (k+.6)/7))), .018, 4, 'grey') for k in range(8)]
        for t in (.47, .58, .69, .8, .92): p = a.lerp(b, t)-Vector((0, .5, 0)); B.rod(tuple(p), (s*(3.6+2.0*t), 23.0, -7.2-.5*t), .009, 3, 'rail')
    for z in (-1.0, -2.6): B.lathe([(.05, 0), (.04, .9), (0, .9)], -4.4, LIP, z, 'y', 8, 'grey')


def head(out):
    """What turns over her top: the fifteen-metre rangefinder, its house and its arms, the director on its roof, her loop and the bent mast behind."""
    A = P('Tower_Head'); A.crease = 30; out.append(A); z = -1.7; A.lathe([(2.2, FL), (2.2, 35.3), (2.05, 35.5), (2.05, 36.5), (0, 36.5)], 0, 0, z, 'y', 64, 'grey'); [(A.push(T(0, 34.75, z) @ RY(2*pi*k/18)), A.box(.26, 1.1, .1, 0, 0, 2.18, .02, 'grey'), A.pop()) for k in range(6, 18)]
    fa = [lerp(-1.25, 1.25, k/20) for k in range(21)]; A.loft([[(q*math.sin(a+.35), v-.55*max(0, math.cos(a*1.25))*(v > 35.5), z+q*math.cos(a+.35)) for a in fa] for q, v in ((2.2, FL), (2.62, FL), (2.62, 35.3), (2.66, 36.05), (2.6, 36.1), (2.1, 36.5))], 'grey', caps=True, closed=False) if 0 else A.loft([[(q*math.sin(a+.35), v, z+q*math.cos(a+.35)) for q, v in ((2.1, FL), (2.6, FL), (2.62, 35.3+.5*abs(a/1.25)**2), (2.66, 35.5+.55*abs(a/1.25)**2), (2.1, 36.45))] for a in fa], 'grey', caps=True)
    A.push(T(0, 0, z)); z = 0; g = 36.6; t1 = 38.15; RD = 2.76
    # its floor: a round flange, a narrow walk running out from it under either arm
    A.lathe([(2.0, g-.1), (3.16, g-.1), (3.22, g-.06), (3.22, g-.02), (3.16, g), (0, g)], 0, 0, 0, 'y', 72, 'grey')
    # its house: a plain drum, a rail of plate round its roof; the trainer's and the layer's openings to the fore, a shutter run back on its rails
    A.lathe([(RD, g), (RD, t1-.1), (RD+.05, t1-.08), (RD+.05, t1), (RD-.04, t1+.02), (0, t1+.02)], 0, 0, 0, 'y', 80, 'grey'); A.ring(RD+.03, .03, 0, g+.05, 0, 'y', 72, 5, 'grey')
    def bay(a0, a1, y0, y1, off, mat, th=.04, n=8):
        R_ = RD+off; A.loft([[(q*math.sin(a), y, q*math.cos(a)) for q, y in ((R_, y0), (R_+th, y0), (R_+th, y1), (R_, y1))] for a in [lerp(a0, a1, k/n) for k in range(n+1)]], mat, caps=True)
    for a0, a1 in ((.2, .54), (-.35, -.03), (-.95, -.62)):
        bay(a0, a1, g+.42, g+1.12, .0, 'black', .012); [bay(a0-.03, a1+.03, y-.03, y+.03, .0, 'grey', .07) for y in (g+.4, g+1.14)]; [bay(a-.018, a+.018, g+.4, g+1.14, .0, 'grey', .07, 2) for a in (a0, a1)]
        A.push(RY((a0+a1)/2-.05)); A.box(.3, .5, .1, 0, g+.68, RD+.02, .06, 'canvas'); A.pop()
    for q in (1, -1): bay(*((.56, 1.02) if q > 0 else (-1.46, -1.0)), g+.38, g+1.16, .02, 'grey', .07); [bay(*((.18, 1.4) if q > 0 else (-1.6, -.33)), y-.025, y+.025, .0, 'grey', .1, 14) for y in (g+.33, g+1.21)]
    H = [(2.72*math.sin(a), 2.72*math.cos(a)) for a in [pi*k/12 for k in range(13)]]
    yr, zr = 37.48, -1.4
    for s in (1, -1):
        X = 'x' if s > 0 else '-x'; oc = lambda x, h, c, dz=0.0: [(s*x, yr+a, zr+dz+b) for a, b in ((-h, h-c), (-h+c, h), (h-c, h), (h, h-c), (h, -h+c), (h-c, -h), (-h+c, -h), (-h, -h+c))]      # each arm: a chamfered root, a plain tube, a block with a round nose
        A.loft([oc(1.4, .86, .3), oc(4.05, .8, .3), oc(4.15, .74, .3), oc(4.17, .5, .2)], 'grey', caps=True); A.lathe([(.5, 4.0), (.52, 4.2), (.52, 6.75), (.56, 6.8), (.56, 7.0), (0, 7.0)], 0, yr, zr, X, 36, 'grey'); [A.ring(.53, .028, s*x, yr, zr, 'x', 32, 5, 'grey') for x in (4.5, 5.3, 6.1)]
        A.loft([oc(6.85, .6, .16), oc(7.95, .6, .16), oc(8.0, .57, .16)], 'grey', caps=True); A.loft([[(s*(7.9+.62*math.cos(a)*k), yr+v, zr+.6*math.sin(a)*k) for a in [lerp(-pi/2, pi/2, i/14) for i in range(15)]] for v, k in ((-.58, .94), (-.54, 1), (.54, 1), (.58, .94))], 'grey', caps=True); A.box(.62, .8, .06, s*7.35, yr, zr+.62, .03, 'grey'); A.cube(.46, .62, .03, s*7.35, yr, zr+.655, 'dark'); [A.lathe([(.12, 0), (.12, .05), (0, .05)], s*7.35, yr+b, zr+.65, 'z', 14, 'glass') for b in (-.15, .15)]; [A.rod((s*4.1, yr+b, zr+.45), (s*4.6, yr+b*.6, zr+.4), .035, 6, 'grey') for b in (-.6, -.35, 0)]
        A.loft([[(s*x, y, q) for y, q in ((g-.1, b), (g-.1, a), (g-.01, a), (g-.01, b))] for x, a, b in ((2.2, 1.75, -.4), (3.3, .75, .15), (6.3, zr+.75, zr+.3), (6.9, zr+.85, zr+.35), (7.5, zr+1.25, zr+.75))], 'grey', caps=True)
        c = [(s*3.1*math.sin(a), 3.1*math.cos(a)) for a in (1.3, 1.7, 2.1, 2.5, 2.9)]; [A.tube([(x, g+v, q) for x, q in c], .018, 5, 'rail') for v in (.45, .9)]; [A.tube([(x, g, q), (x, g+.9, q)], .018, 5, 'rail') for x, q in c]
        rz, r0, r1, u0, u1 = zr+.1, yr+.95, yr+2.2, 3.4, 7.7; None
        for zq in (rz+.05, rz-.42):
            [A.rod((s*u0, v, zq), (s*u1, v, zq), .035, 5, 'grey') for v in (r0, r1)]; [A.rod((s*lerp(u0, u1, k/6), r0, zq), (s*lerp(u0, u1, k/6), r1, zq), .03, 5, 'grey') for k in range(7)]
            [A.tube([(s*u0, lerp(r0, r1, (k+.5)/9), zq), (s*u1, lerp(r0, r1, (k+.5)/9), zq)], .011, 3, 'dark') for k in range(9)]; [A.tube([(s*u, r0, zq), (s*u, r1, zq)], .011, 3, 'dark') for u in [lerp(u0+.06, u1-.06, k/30) for k in range(31)]]
        [A.rod((s*lerp(u0, u1, k/6), v, rz-.42), (s*lerp(u0, u1, k/6), v, rz+.05), .025, 4, 'grey') for k in range(7) for v in (r0, (r0+r1)/2, r1)]; [A.box(.3, .3, .26, s*lerp(u0, u1, (k+.5)/6), r1-.35, rz-.2, .05, 'dark') for k in range(6)]; [A.rod((s*lerp(u0, u1, (k+.5)/6), r0, rz-.2), (s*lerp(u0, u1, (k+.5)/6), r1-.4, rz-.2), .03, 5, 'dark') for k in range(6)]
        [A.tube(fn.bend([(s*(4.9+.62*k), yr+.5, rz-.1), (s*(4.9+.62*k), yr+.82, rz-.1), (s*(4.9+.62*k), yr+.88, rz+.3)], .15, 3), .15, 10, 'grey') for k in range(4)]; [A.rod((s*u, yr+.7, rz-.4), (s*u, r0+.1, rz-.4), .05, 6, 'grey') for u in (3.2, 5.0, 6.9)]; A.push(T(s*1.2, g+.05, -2.1) @ RY(pi)); A.door(0, 0, .02, 'z+', .55, 1.3); A.pop()
    ts = [2*pi*k/20 for k in range(20)]; [A.tube([(RD*k*math.sin(t), t1+v, RD*k*math.cos(t)) for t in [2*pi*i/60 for i in range(60)]], .016, 4, 'rail', closed=True) for v, k in ((.42, 1.06), (.85, 1.0))]; [A.tube([(RD*k*math.sin(t), t1+v, RD*k*math.cos(t)) for v, k in ((.02, .98), (.2, 1.04), (.42, 1.06), (.65, 1.04), (.85, 1.0))], .016, 4, 'rail') for t in ts]
    # the director: a plain drum under a low crown, flat boxes stood out on it for its sights, the open sight on its weather side
    v = t1; DR = 1.88; A.lathe([(1.98, 0), (1.98, .08), (1.9, .22), (DR, .4), (DR, 1.6), (DR+.04, 1.63), (DR+.04, 1.7), (DR-.02, 1.74), (1.4, 1.93), (.8, 2.08), (.3, 2.14), (0, 2.15)], 0, v, 0, 'y', 72, 'grey'); A.bolts(32, 1.93, 0, v+.09, 0, r=.02)
    for a, w_ in ((.0, 1.25), (1.72, 1.6), (3.0, 1.2), (-1.8, 1.4)):
        A.push(T(0, v+1.12, 0) @ RY(a)); A.loft([[(x*k, y*k, w) for x, y in ((-w_/2, -.38), (w_/2, -.38), (w_/2, .38), (-w_/2, .38))] for w, k in ((1.2, 1), (2.12, 1), (2.17, .94))], 'grey', caps=True); [(A.box(.22, .16, .2, e, -.42, 2.02, .03, 'grey'), A.lathe([(.07, 0), (.07, .06), (0, .06)], e, -.42, 2.12, 'z', 10, 'dark')) for e in (-w_*.3, w_*.3)]; A.pop()
    A.push(T(0, v+1.12, 0) @ RY(-.78)); A.loft([[(x, y, w) for x, y in ((-.5, -.36), (.5, -.36), (.5, .36), (-.5, .36))] for w in (1.3, 2.7)], 'grey', caps=True); A.cube(.8, .54, .03, 0, 0, 2.72, 'black'); A.box(1.1, .05, 1.0, 0, .4, 2.3, .01, 'grey'); [A.cube(.04, .5, .3, e, 0, 2.6, 'grey') for e in (-.2, .15)]; A.pop()
    # on the crown: a small sight in its shield, the rail
    A.push(T(-.1, v+2.1, .35) @ RY(-.5)); A.box(.62, .22, .6, 0, .1, 0, .04, 'grey'); A.loft([[(x, y, q) for y, q in ((.2, .3), (.62, .22), (.78, -.05), (.6, -.3), (.2, -.3))] for x in (-.26, .22)], 'grey', caps=True); A.box(.16, .42, .16, .3, .75, -.1, .03, 'dark'); A.lathe([(.1, 0), (.1, .1), (0, .1)], -.02, .45, .26, 'z', 14, 'glass'); A.pop(); lines_on(A, [(1.75*math.sin(t), 1.75*math.cos(t)) for t in [2*pi*i/16 for i in range(17)]], v+1.74, h=.62, wires=1, every=.7)
    A.pop(); z = -2.3; t = v+1.95
    # her loop on its post with three stays; the bent mast of two tubes, its rungs, its long stay
    A.rod((0, t, z-1.0), (0, t+2.95, z-1.0), .045, 7, 'grey'); [(A.push(T(0, t+2.2, z-1.0) @ RY(a)), A.tube([(.42*math.sin(q), .42*math.cos(q), 0) for q in [2*pi*i/26 for i in range(26)]], .032, 6, 'grey', closed=True), A.pop()) for a in (.4, .4+pi/2)]; [A.rod((.9*math.sin(a), t-.1, z-1.0+.9*math.cos(a)*.7), (0, t+1.5, z-1.0), .018, 5, 'grey') for a in (.4, 2.5, 4.6)]
    lo = fn.bend([(.0, 39.7, -4.0), (.0, 40.8, -4.75), (.0, 41.6, -5.15), (.0, 42.6, -5.4), (.0, 44.6, -5.5)], .7, 5); up = fn.bend([(.0, 40.4, -3.5), (.0, 40.85, -4.4), (.0, 41.6, -4.9), (.0, 42.6, -5.18), (.0, 44.6, -5.36)], .7, 5); Lo, Up = Line([(p[2], p[1]) for p in lo]), Line([(p[2], p[1]) for p in up])
    A.tube(lo, .05, 7, 'grey'); A.tube(up, .05, 7, 'grey')
    for k in range(9): p, q, w = Lo.at(Lo.L*k/8.5), Up.at(Up.L*k/8.5), Up.at(Up.L*min(1, (k+1)/8.5)); A.rod((0, p[1], p[0]), (0, q[1], q[0]), .026, 5, 'grey'); A.rod((0, p[1], p[0]), (0, w[1], w[0]), .02, 5, 'grey')
    A.lathe([(.09, 0), (.09, .14), (.03, .2), (.02, 1.2), (0, 1.2)], 0, 44.5, -5.42, 'y', 8, 'grey'); A.rod((0, t+1.4, z-1.0), (0, 44.4, -5.36), .014, 4, 'rail'); A.rod((0, 38.9, -3.8), (0, 39.8, -4.0), .06, 7, 'grey')


# ---- her funnel ---------------------------------------------------------------------------------------------------------------------------------------------------------------
FU = Form([(18.2, 4.25, 6.9, 6.6, -20.6), (18.32, 3.85, 6.4, 6.2, -20.65), (18.6, 3.3, 5.9, 5.8, -20.85), (19.2, 2.85, 5.45, 5.4, -21.1), (20.0, 2.55, 5.15, 5.15, -21.35), (22.0, 2.29, 4.76, 4.76, -21.85), (24.0, 2.25, 4.52, 4.52, -22.29), (26.0, 2.17, 4.31, 4.31, -22.72), (28.0, 2.09, 4.05, 4.05, -23.17), (29.46, 2.03, 3.7, 3.7, -23.53)], 3.1, 72)
# each pipe: its radius, its mouths, where it runs (height, bearing round her funnel from right aft), read off both pictures
PIPES = [(.16, 1, [(28.55, 2.84), (27.4, 2.7), (25.4, 2.53), (22.6, 2.45)]), (.14, 2, [(28.45, 2.03), (27.4, 1.98), (26.35, 2.0), (24.9, 2.2), (23.2, 2.15)]), (.14, 2, [(28.2, 1.73), (27.2, 1.73), (26.2, 1.71), (24.9, 1.92), (23.5, 1.92)]), (.19, 1, [(27.75, 1.56), (26.9, 1.58), (24.1, 1.57)]), (.16, 1, [(27.45, 1.23), (26.8, 1.28), (24.8, 1.3)]), (.16, 2, [(27.4, .82), (26.6, .87), (25.3, .87)]), (.16, 1, [(27.15, .2), (26.6, .23), (25.5, .24)])]
def funnel(out):
    A = P('Funnel'); A.crease = 40; out.append(A); top, yc = 29.46, 28.45; FU.draw(A, (21.4, 22.5, 23.8, 25.6), 11, None, 26.7, .45); BLK = 26.9
    # the great round housing it rises out of, over the roof of the house: a rim with a walk on it, the shoulder rolled over below
    H_ = Form([(16.6, 4.95, 7.9, 8.2, -20.4), (17.2, 4.92, 7.85, 8.1, -20.4), (17.6, 4.85, 7.7, 7.9, -20.4), (17.9, 4.72, 7.5, 7.6, -20.4), (18.08, 4.55, 7.3, 7.2, -20.4)], 2.4, 72); H_.draw(A, (17.2,), 11, None, None, .2, False); A.loft([H_.ring(18.05), H_.ring(18.05, .16), H_.ring(18.2, .16), FU.ring(18.2)], 'grey', caps=False); A.tube(H_.ring(18.12, .16), .05, 6, 'grey', closed=True); lines_on(A, H_.o(18.08, .08)+H_.o(18.08, .08)[:1], 18.2, h=.85, every=1.35)
    # the black of its head, the lip, the covered top with its two hooped domes
    SH = lambda v: [(x, y+(.1*(z+23.6)+.0 if y < 28.8 else .16*(z+23.6)+.0), z) for x, y, z in v]; cl = lambda q: tuple(q)
    A.loft([FU.ring(26.7), SH(FU.ring(BLK, .0))], 'grey', caps=False); LF = A.loft; A.loft = lambda R, m, caps=True: LF([SH(v) for v in R], m, caps=caps)
    A.loft([FU.ring(BLK-.01), FU.ring(BLK, .012), FU.ring(27.8, .012), FU.ring(28.7, .012)], 'gun', caps=False); A.loft([FU.ring(28.7, .012), FU.ring(28.82, .05), FU.ring(28.92, .09), FU.ring(29.02, .1), FU.ring(29.06, .05), FU.ring(29.2, .03), FU.ring(29.26, .08), FU.ring(29.36, .1), FU.ring(29.44, .07), FU.ring(top, .0), FU.ring(top, -.1), FU.ring(29.0, -.14)], 'gun', caps=False)
    A.loft([FU.ring(29.3, -.2), FU.ring(28.2, -.25), FU.ring(26.4, -.3)], 'black', caps=False); A.prism(FU.o(26.6, -.28), 26.5, 26.6, 'black'); [A.cube(3.5, 2.5, .1, 0, 28.15, z, 'grey') for z in (-21.4, -23.5, -25.6)]; A.cube(.1, 2.7, 6.9, 0, 28.05, -23.5, 'gun'); del A.loft
    m = FU.o(top, .0); zc = -23.53; tq = lambda x, z, h_: (x, top+.16*(z+23.6)+h_, z); half = lambda z: (lambda e: (lambda a, b: lerp(abs(a[0]), abs(b[0]), (z-a[1])/((b[1]-a[1]) or 1)))(*e))(next((a, b) for a, b in zip(m, m[1:]+m[:1]) if a[1] <= z <= b[1])); zs = [-26.75, -26.1, -25.3, -24.5, -23.7, -22.9, -22.1, -21.2, -20.4]
    dome = lambda x, z: .5*max(0, 1-(abs(x)/2.12)**2.4)**.5*max(0, 1-(abs(z-zc)/3.75)**2.6)**.5*(.72+.28*abs(math.cos((z-zc)*pi/3.75)))
    for z in zs: w = half(z)+.02; A.tube([tq(x, z, dome(x, z)) for x in [w*(k/7-1) for k in range(15)]], .022, 5, 'gun')
    None
    for z0, z1 in ((-21.75, -23.75), (-23.95, -25.85)):                                                      # the two raised covers over her mouth: plate bent up to the fore, cheeks at either end
        pr_ = [(z1, .02), (lerp(z1, z0, .3), .3), (lerp(z1, z0, .6), .6), (lerp(z1, z0, .85), .8), (lerp(z1, z0, .95), .83), (z0, .74), (z0+.04, .6), (z0, .1)]; w_ = min(half(z0), half(z1))-.12; up = lambda x, q: (x, top+.16*(q[0]+23.6)+q[1]*(1-.3*(abs(x)/w_)**3), q[0]); A.loft([[up(x, q) for q in pr_] for x in [w_*(k/6-1) for k in range(13)]], 'gun', caps=True)
    for x in (-1.45, -.75, 0, .75, 1.45): e_ = [q for a, q in m if abs(abs(a)-abs(x)) < .25] or [-27.0, -20.0]; a, b = min(e_), max(e_); A.tube([tq(x, z, dome(x, z)) for z in [lerp(a, b, k/16) for k in range(17)]], .02, 5, 'gun')
    # the collar round it aslant: a smooth gutter, low ahead and high aft, on triangular brackets
    sl = lambda z: min(25.5, max(22.0, 22.3-.395*(z+18.4)))-.12; C = [2*pi*i/72 for i in range(72)]
    def cr(e, dy=0.0): return [(lambda p: (p[0], sl(p[1])+dy, p[1]))(FU.pt(sl(FU.pt(23.5, t)[1]), t, e)) for t in C]
    A.loft([cr(.0, .5), cr(.1, .43), cr(.3, .36), (cr(.58, .25)), cr(.82, .11), cr(.94, .01), cr(.98, -.07), cr(.95, -.15), cr(.86, -.16), cr(.0, -.12)], 'grey', caps=False); u_, l_ = cr(.88, -.15), cr(.76, -.62); A.tube(l_, .045, 6, 'grey', closed=True); A.loft([cr(.74, -.6), cr(.74, -.65), cr(.0, -.95)], 'grey', caps=False); A.loft([cr(.32, -.14), cr(.32, -.78)], 'black', caps=False)
    for k in range(0, 72, 2): A.rod(l_[k], u_[k], .035, 5, 'grey'); A.rod(l_[k], u_[(k+1) % 72], .03, 4, 'grey'); A.rod(l_[(k+2) % 72], u_[(k+1) % 72], .03, 4, 'grey')
    at = lambda y, t, e: (lambda p: (p[0], y, p[1]))(FU.pt(y, t, e))
    for s in (1, -1):
        for r, hd, pts in PIPES:
            yf = lambda t: sl(at(23.5, t, .3)[2])+.3; pts = [q for q in pts[:-1] if q[0] > yf(q[1])+.6]+[(yf(pts[-1][1])+.7, pts[-1][1]), (yf(pts[-1][1]), pts[-1][1])]; p = [at(y, t, r+(.09 if i < len(pts)-2 else .16)) for i, (y, t) in enumerate(pts)]; p = [(s*x, y, z) for x, y, z in p]; body = fn.bend(p, .35, 5); kb = next((i for i, q in enumerate(body) if q[1] < BLK+.1*(q[2]+23.6)), 1); kb = max(1, kb); A.tube(body[kb-1:], r, 16, 'grey'); A.tube(body[:kb+1], r+.006, 16, 'gun'); A.lathe([(r+.1, -.12), (r+.11, .1), (r+.06, .26), (r+.05, .5), (r+.09, .52), (r+.09, .6), (r, .62)], *body[-1], 'y', 18, 'grey'); y0, t0 = pts[0]; h0 = Vector(p[0])
            # its mouth: a sooted elbow turned out from her side and belled; or a pair of them
            for q in ((0,) if hd == 1 else (-1, 1)):
                e = Vector((s*(at(y0, t0, 1.2)[0]-at(y0, t0, .2)[0]), 0, at(y0, t0, 1.2)[2]-at(y0, t0, .2)[2])).normalized(); w = Vector((e.z, 0, -e.x)); k = r if hd == 1 else r*.8; c = h0+w*q*.17; m = [tuple(h0-Vector((0, .05, 0))), tuple(c+Vector((0, .28, 0))), tuple(c+Vector((0, .55, 0))+e*.05), tuple(c+Vector((0, .74, 0))+e*.3)]; b_ = fn.bend(m, .22, 5); A.tube(b_, k+.012, 14, 'gun'); d = (Vector(b_[-1])-Vector(b_[-2])).normalized(); a = Vector(b_[-1]); [A.tube([tuple(a+d*u), tuple(a+d*(u+.05))], k+v, 14, 'gun') for u, v in ((-.12, .03), (-.05, .05), (.02, .065))]; A.tube([tuple(a+d*.06), tuple(a+d*.095)], k+.045, 14, 'black')
            for u in (.04, .3, .62, .95): i = min(len(body)-2, int(u*(len(body)-1))); a, b = Vector(body[i]), Vector(body[i+1]); d = (b-a).normalized(); c = a.lerp(b, .5); [A.tube([tuple(c+d*(o_-.045)), tuple(c+d*(o_+.045))], r+.06, 16, 'grey') for o_ in (-.1, .1)]; i = FU.pt(c.y, pts[-1][1], 0)
        if s > 0: L_ = [at(y, 3.06, .22) for y in (22.4, 25.6, 29.2)]; flight(A, L_[0], L_[1], .42, 'gun'); flight(A, L_[1], L_[2], .42, 'gun')
        p = at(26.0, 2.3, .45); A.prism([(s*(p[0]+a), p[2]+b) for a, b in ((-.7, -.5), (.35, -.5), (.35, .5), (-.7, .5))], 25.84, 25.9, 'grey'); lines_on(A, [(s*(p[0]-.3), p[2]-.48), (s*(p[0]+.33), p[2]-.48), (s*(p[0]+.33), p[2]+.48), (s*(p[0]-.3), p[2]+.48)], 25.9, h=.85, every=.6); amber(A, s*p[0], 26.5, p[2]-.3, .13)
    q = 28.35; [A.tube([(x, q+v, z) for x, z in FU.o(q, .42)], .014, 4, 'rail', closed=True) for v in (0, .1)]; [(A.rod((FU.o(q)[k][0], q, FU.o(q)[k][1]), (FU.o(q, .42)[k][0], q, FU.o(q, .42)[k][1]), .018, 4, 'grey'), A.rod((FU.o(q, .02)[k][0], q-.4, FU.o(q, .02)[k][1]), (FU.o(q, .4)[k][0], q, FU.o(q, .4)[k][1]), .016, 4, 'grey')) for k in range(0, 72, 3)]


# ---- abaft it ----------------------------------------------------------------------------------------------------------------------------------------------------------------
AC = Form([(14.1, 2.5, 3.0, 2.3, -39.6), (14.6, 2.42, 2.9, 2.2, -39.6), (17.2, 2.12, 2.4, 2.05, -39.2), (20.9, 1.85, 1.9, 1.85, -38.7)], 2.1, 60)
ABW = [(0, -38.75), (1.3, -38.7), (2.1, -38.5), (2.5, -38.45), (2.9, -38.55), (3.45, -38.5), (3.95, -38.15), (4.2, -37.55), (4.2, -36.95), (3.95, -36.35), (3.45, -36.0), (2.9, -35.95), (2.5, -36.02), (2.1, -35.95), (1.3, -35.45), (0, -35.25)]
AB = Out([(18.3, ABW, -.1), (18.36, ABW, 0), (20.56, ABW, 0), (20.62, ABW, -.05), (20.63, ABW, -.06)], (0, -37.2), 96)
def after_tower(out):
    A = P('After_Tower'); A.crease = 40; out.append(A); AC.draw(A, (17.2,), 7, None, None, .3); A.loft([AB.ring(v) for v in (18.3, 18.36, 19.4, 20.56, 20.62, 20.63)], 'grey', caps=True); A.tube(AB.ring(19.35, .005), .02, 5, 'grey', closed=True); y = 20.63; [A.loft([[(s*x+q*math.sin(t), v, -37.3-.12*(18.45-v)+q*k*math.cos(t)) for t in [2*pi*i/32 for i in range(32)]] for q, k, v, x in ((1.0, 1.2, 18.45, 2.95), (.82, 1.15, 17.7, 2.65), (.55, 1.1, 16.7, 2.2), (.2, 1.0, 15.8, 1.8))], 'grey', caps=True) for s in (1, -1)]; [A.side([(-36.9-.0*k, 14.1), (-35.4+.22*k, 14.1), (-36.6, 18.3)], .07, x, mat='grey') for k, x in enumerate((-.9, -.45, 0, .45, .9))]
    for s in (1, -1): lines_on(A, S_([p for p in AB.half(20.6, -99, .2) if p[0] > 2.2], s), y, h=.85, every=1.2); A.lathe([(.24, y), (.24, y+.3), (.3, y+.36), (.3, y+.6), (.2, y+.7), (.12, y+.72), (.12, y+.86), (0, y+.9)], s*3.4, 0, -37.0, 'y', 16, 'grey')
    # the ten-metre rangefinder turning on it: a rolled house, its arms tapering to their boxes; the director above
    a, b = 21.0, 23.2; yr, zr = 22.35, AZ+.95; A.lathe([(1.9, a-.4), (1.9, a)], 0, 0, AZ, 'y', 60, 'dark'); [(A.push(T(0, a-.2, AZ) @ RY(2*pi*k/40)), A.box(.07, .36, .1, 0, 0, 1.93, .01, 'grey'), A.pop()) for k in range(40)]
    HO = [(0, -2.3), (.95, -2.15), (1.75, -1.6), (2.25, -.75), (2.38, .1), (2.38, 1.55), (1.7, 2.12), (.85, 2.34), (0, 2.38)]; ho = lambda e: [(x+e*(x > .05), AZ+z+e*(1 if z > .5 else -1 if z < -.5 else 0)) for x, z in HO]
    hard(A, [(a, ho(-.08)), (a+.03, ho(0)), (b-.1, ho(0)), (b-.03, ho(-.03)), (b, ho(-.1))], caps=True); A.tube([(x, a+.12, z) for x, z in mirror(ho(.0))], .025, 5, 'grey', closed=True)
    for s in (1, -1):
        for x0, z0, x1, z1 in ((1.7, 2.12, .85, 2.34),): w = math.atan2(s*(z0-z1)*-1, (x0-x1)); A.push(T(s*(x0+x1)/2, a+1.38, AZ+(z0+z1)/2) @ RY(s*.255)); A.box(.62, .5, .1, 0, 0, .02, .03, 'grey'); A.cube(.46, .34, .03, 0, 0, .085, 'black'); A.lathe([(.07, 0), (.07, .1), (0, .1)], 0, .55, .0, 'z', 12, 'dark'); A.pop()
    A.push(T(0, a+1.3, AZ-2.22)); A.box(.7, 1.5, .1, 0, -.2, 0, .03, 'grey'); A.pop()
    lines_on(A, mirror(ho(-.1))+mirror(ho(-.1))[:1], b, h=.8, wires=2, every=.9); [A.tube([(2.2*math.sin(q)-.0, v, AZ+2.27*math.cos(q)), (2.4*math.sin(q), v, AZ+2.4*math.cos(q)), (2.4*math.sin(q+.16), v, AZ+2.4*math.cos(q+.16)), (2.27*math.sin(q+.16), v, AZ+2.27*math.cos(q+.16))], .015, 4, 'rail') for q in (1.77,) for v in [a+.1+.3*k for k in range(6)]]
    for s in (1, -1): X = 'x' if s > 0 else '-x'; oc = lambda x, h, c: [(s*x, yr+p_, zr+q_) for p_, q_ in ((-h, h-c), (-h+c, h), (h-c, h), (h, h-c), (h, -h+c), (h-c, -h), (-h+c, -h), (-h, -h+c))]; A.loft([oc(2.2, .74, .27), oc(3.2, .7, .27), oc(3.26, .66, .27)], 'grey', caps=True); A.lathe([(.5, 3.2), (.52, 3.3), (.47, 4.6), (.5, 4.62), (.5, 4.7), (.46, 4.74), (.46, 5.3), (.44, 5.34), (0, 5.34)], 0, yr, zr, X, 32, 'grey'); A.loft([oc(5.3, .5, .2), oc(5.62, .5, .2), oc(5.68, .46, .2)], 'grey', caps=True); [A.ring(q, .024, s*x, yr, zr, 'x', 28, 5, 'grey') for x, q in ((3.9, .5),)]; A.box(.6, .8, .5, s*4.7, yr, zr-.42, .04, 'grey'); A.cube(.44, .62, .03, s*4.7, yr, zr-.685, 'white'); [A.lathe([(.07, 0), (.07, .02), (0, .02)], s*4.7+p_, yr+q_, zr-.7, '-z', 10, 'black') for p_ in (-.09, .09) for q_ in (-.1, .1)]; A.prism(S_([(1.6, zr-.9), (4.6, zr-1.0), (4.9, zr-1.35), (3.4, zr-1.45), (1.6, zr-1.5)], s), 21.4, 21.48, 'grey')
    A.lathe([(1.74, b-.05), (1.74, b+.08), (1.66, b+.1), (1.66, b+.2), (1.7, b+.24), (1.7, b+1.52), (1.74, b+1.54), (1.74, b+1.62), (1.66, b+1.68), (1.3, b+1.86), (.7, b+1.98), (0, b+2.02)], 0, 0, AZ, 'y', 52, 'grey'); [A.ring(1.71, .018, 0, b+w, AZ, 'y', 52, 5, 'grey') for w in (.8,)]
    for t in (1.52, 3.3): A.push(T(0, b+1.0, AZ) @ RY(t)); A.loft([[(x*(1+k), y*(1+k), w) for x, y in ((-.54, -.28), (.54, -.28), (.54, .28), (-.54, .28))] for w, k in ((1.45, 0), (2.0, 0), (2.0, -.12), (1.6, -.14))], 'grey', caps=False); A.cube(1.0, .5, .03, 0, 0, 1.68, 'black'); [A.lathe([(.1, 1.6), (.1, 1.84), (0, 1.82)], e, 0, 0, 'z', 14, 'dark') for e in (-.2, .2)]; A.cube(1.3, .04, .66, .1, -.31, 1.95, 'grey'); A.pop()
    A.push(T(0, b+.95, AZ) @ RY(2.58)); A.box(.8, .5, .3, 0, 0, 1.72, .05, 'grey'); A.pop()
    A.lathe([(.36, 0), (.36, .12), (.26, .2), (.24, .5), (.34, .56), (.36, .8), (.2, .92), (.2, 1.05), (0, 1.08)], 0, b+1.94, AZ, 'y', 20, 'grey'); lines_on(A, [(1.45*math.sin(t), AZ-1.45*math.cos(t)) for t in [2*pi*i/13 for i in range(14)]], b+1.7, h=.75, wires=2, every=.8)


def mainmast(out):
    """Her mainmast: a stout leg up from her after house to a crutch, a strut behind it, a lamp's stage over that; from the crutch a dark pole goes up a little aft and two long legs rake away over the after tower, laced to each other."""
    A = P('Mainmast'); A.crease = 40; out.append(A); F, N, S, TP_ = (Vector(MAST[k]) for k in ('foot', 'node', 'stage', 'tip')); G = {s: Vector((s*MAST['leg'][0], *MAST['leg'][1:])) for s in (1, -1)}
    A.tube([tuple(F), tuple(N)], .3, 20, 'grey'); A.lathe([(.55, 0), (.5, .15), (.36, .3)], *F, 'y', 20, 'grey'); A.tube([(-1.5, D1, -29.6), tuple(N-Vector((0, .3, -.05)))], .24, 18, 'grey'); A.tube([(0, 15.9, -33.6), tuple(N-Vector((0, .5, 0)))], .22, 16, 'grey'); A.lathe([(.32, -.65), (.42, -.4), (.46, 0), (.42, .35), (.34, .6)], *N, 'y', 24, 'grey'); A.tube([tuple(N), tuple(S)], .33, 20, 'grey'); [A.ring(q, .03, *F.lerp(N, t), 'y', 20, 5, 'grey') for q, t in ((.31, .3), (.31, .62), (.31, .88))]
    A.prism([(.75, S.z-1.5), (.75, S.z+.55), (-.75, S.z+.55), (-.75, S.z-1.5)], S.y-.1, S.y, 'grey'); lines_on(A, [(-.7, S.z+.5), (-.7, S.z-1.45), (.7, S.z-1.45), (.7, S.z+.5)], S.y, h=.85, every=.9); A.lathe([(.1, 0), (.1, .35), (.3, .5), (.36, .8), (.26, 1.05), (0, 1.12)], .35, S.y, S.z-1.0, 'y', 18, 'grey')
    us.pole(A, tuple(S), tuple(TP_), table([(S.y, .3), (34, .2), (42.5, .1)]), 18); on = lambda y: tuple(S.lerp(TP_, (y-S.y)/(TP_.y-S.y))); base = N+Vector((0, .25, -.05))
    for s in (1, -1):
        p, q = base+Vector((s*.25, 0, 0)), G[s]; n = 7; [A.tube([tuple(p.lerp(q, k/n)), tuple(p.lerp(q, (k+1)/n))], lerp(.26, .11, k/n), 14, 'dark') for k in range(n)]; [A.ring(lerp(.28, .13, k/n), .03, *p.lerp(q, k/n), 'y', 14, 5, 'dark') for k in range(1, n)]; A.lathe([(.11, 0), (.11, .25), (.05, .32), (0, .34)], *q, 'y', 10, 'dark')
        for k in range(2, 44): t = k/46; c = p.lerp(q, t); A.tube([(c.x-.15, c.y+.17, c.z+.1), (c.x-.15, c.y+.32, c.z+.18), (c.x+.15, c.y+.32, c.z+.18), (c.x+.15, c.y+.17, c.z+.1)], .012, 4, 'rail')
        for u, v in ((.33, 28.7), (.6, 32.6)): A.rod(on(v), tuple(p.lerp(q, u)), .065, 8, 'dark')
    P_ = lambda s, t: tuple((base+Vector((s*.25, 0, 0))).lerp(G[s], t)); mid = lambda t: tuple((Vector(P_(1, t))+Vector(P_(-1, t)))/2); [A.rod(P_(1, t), P_(-1, t), .075, 9, 'dark') for t in (.33, .6)]; [A.rod(mid(.6), P_(s, .33), .05, 7, 'dark') for s in (1, -1)]; A.rod(mid(.6), mid(.33), .05, 7, 'dark'); [A.rod(P_(s, .33), on(32.6), .045, 7, 'dark') for s in (1, -1)]; v = 16.0
    while v < 40: c = (F.lerp(N, (v-F.y)/(N.y-F.y)) if v < N.y else Vector(on(max(v, S.y)))) if not N.y <= v < S.y else N.lerp(S, (v-N.y)/(S.y-N.y)); r = .3 if v < S.y else .2; A.tube([(-.18, v, c.z+r-.05), (-.18, v, c.z+r+.12), (.18, v, c.z+r+.12), (.18, v, c.z+r-.05)], .013, 4, 'rail'); v += .36
    [A.lathe([(.12, 0), (.12, .22), (.05, .3), (0, .31)], 0, w, on(w)[2]+.2, 'y', 10, 'dark') for w in (31, 36.4, 39.4)]; us.yard_on(A, 37.6, on(37.6)[2], 1.6, .05, (.5, .9)); A.lathe([(.08, 0), (.03, .2), (.02, 1.1), (0, 1.1)], *TP_, 'y', 8, 'dark')


def dome127(b, g):
    """The 12.7 cm twin under the round shield of this class: a dome of plate bent over the mounting, the guns up two slots shut with canvas, the sight's port beside them, a skirt of steps and rails."""
    ty, tz = 1.75, .1; R = 3.0; pr = [(2.92, .06), (3.0, .2), (2.98, .5), (2.88, 1.0), (2.66, 1.5), (2.32, 2.0), (1.84, 2.46), (1.25, 2.8), (.62, 3.0), (0, 3.06)]; b.lathe([(0, 0), (2.92, 0), (2.92, .08)], ax='y', seg=52, mat='grey'); b.lathe(pr, ax='y', seg=52, mat='grey')
    f = table([(y, r) for r, y in pr[1:]]); m = lambda a, y, e=.0: ((f(y)+e)*math.sin(a), y+e*.3*(y/3), (f(y)+e)*math.cos(a)); [b.tube([m(a, y, .004) for y in (.2, .75, 1.3, 1.85, 2.35, 2.74)], .016, 4, 'grey') for a in [2*pi*(k+.5)/9 for k in range(9)]]; [b.ring(f(y)+.006, .018, 0, y, 0, 'y', 52, 5, 'grey') for y in (.3, 1.3)]
    F_ = lambda x, y, e=0.0: (x, y+e*(y/3), math.sqrt(max(.01, f(y)**2-x*x))+e)
    for x in (-.36, .36):
        Y = [.7+.185*k for k in range(12)]; b.tube([F_(x, y, .04) for y in Y], .2, 14, 'grey'); [b.tube([(x-.21, *F_(x, y, .05)[1:]), (x, *F_(x, y, .26)[1:]), (x+.21, *F_(x, y, .05)[1:])], .02, 5, 'grey') for y in Y[1::2]]; [b.tube([F_(x+q*.27, y, .02) for y in Y], .032, 5, 'grey') for q in (-1, 1)]
        g.lathe([(0, 2.4), (.2, 2.4), (.19, 2.95), (.155, 3.05), (.145, 3.3), (.122, 3.36), (.112, 3.7), (.096, 4.55), (.108, 4.62), (.108, 4.78), (.098, 4.82), (.0655, 4.82), (.0635, 4.6), (.0635, 4.0), (0, 4.0)], x, ty, tz, 'z', 20, 'gun')
    # the layers' opening beside them: a tall slot bent over the dome, dark within, two ribs up it
    U_ = [.8+.075*k for k in range(10)]; V_ = [.5+.195*k for k in range(11)]; fn.grid(b, [[F_(x, y, .012) for x in U_] for y in V_], 'black'); e = [F_(U_[0], y, .03) for y in V_]+[F_(x, V_[-1], .03) for x in U_]+[F_(U_[-1], y, .03) for y in V_[::-1]]+[F_(x, V_[0], .03) for x in U_[::-1]]; b.tube(e, .045, 6, 'grey', closed=True); [b.tube([F_(x, y, .05) for y in V_], .03, 6, 'grey') for x in (1.06, 1.26)]
    for a, y in ((-1.0, 1.7), (-1.5, 1.2), (-.75, 2.3)): b.push(RY(a)); b.push(T(0, y, f(y)) @ RX(-.5*(y/2))); b.lathe([(.17, -.02), (.17, .05), (.1, .09), (0, .1)], 0, 0, 0, 'z', 14, 'grey'); b.pop(); b.pop()
    for s in (1, -1): b.push(RY(s*2.75)); b.door(0, .2, R-.02, 'z+', .6, 1.2); b.pop(); [(b.push(RY(s*1.95)), b.tube([(-.17, y, f(y)-.02), (-.17, y+.02, f(y)+.12), (.17, y+.02, f(y)+.12), (.17, y, f(y)-.02)], .014, 4, 'rail'), b.pop()) for y in [.4+.3*k for k in range(7)]]
    a_ = Vector(F_(1.5, 1.75, .02)); n_ = Vector(F_(1.5, 1.75, .3)); b.add([tuple(n_), F_(1.3, 2.3, .01), F_(1.32, 1.35, .01), F_(1.85, 1.6, .01)], [(0, 1, 2), (0, 2, 3), (0, 3, 1)], 'grey')
    b.lathe([(.26, 0), (.26, .16), (.34, .2), (.34, .32), (0, .38)], 0, 2.98, -.6, 'y', 18, 'grey')
    return ty, tz
