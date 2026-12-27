"""The inside of one a man can walk through: her lining with her windows let into it, frames and stringers, floors,
bulkheads with their doors, and what stood in her: seats, columns, panels of instruments, wireless sets, tables, guns
and their ammunition, bottles, pipes. Drawn on the same lines (geom.Body) as her outside, a hand within her skin.

A fitting is drawn about its own origin, on the floor, its front to +z, and put where it goes by `lay`. What walking
needs of her is said in `ways` (meta.walk), her crew in `sit` (meta.crew)."""
from heavy import *
import skin as sk
from skin import hx, SOOT, WHITE
DIALS = 'speed alt turn climb horizon gyro mani tach temp press clock compass twin suck oxy flap tune amps freq scope sweep vsi plate warn'.split()
CELL, COLS = .10, 8

class Cabin(Heavy):
    inward = True; inset = .045
    def lay(s, draw, at, yaw=0., pitch=0., scale=1., roll=0., pair=False):
        """What `draw` makes about its own origin, turned (0 facing ahead) and set down at `at`; `pair`: on both sides of her."""
        H, W = s.H, s.W; s.H, s.W = Soup(), Soup(); draw(); a = s.W; s.H, s.W = H, W
        if not a.P: return
        a.done(); M = rot((0, 1, 0), yaw) @ rot((1, 0, 0), -pitch) @ rot((0, 0, 1), roll); (H if pair else W).add(a.P*scale @ M.T+A(at, float), a.N @ M.T, a.G, a.S, a.M, a.U)
    def done(s):
        H, W = Heavy.done(s)
        for S in (H, W): z = np.floor(S.P.mean(1)[:, 2]/3.2).astype(int); S.S = np.array([f'{q}{chr(77+i)}' for q, i in zip(S.S, z)], object)       # a stretch of her at a time: no piece may have too many corners
        return H, W
    # ---- her shell ----
    def skinat(s, B, z, q, inset=None):
        i = s.inset if inset is None else inset; P = B.at(z, q); f = B.f(P[..., 2]); m = f[..., 3]; w, up, dn = f[..., 2], f[..., 0]-m, m-f[..., 1]; h = np.where(P[..., 1] > m, up, dn); return np.stack([P[..., 0]*np.maximum(1-i/w, .02), m+(P[..., 1]-m)*np.maximum(1-i/np.maximum(h, .05), .02), P[..., 2]], -1)
    def lining(s, B, z0, z1, nq=48, gap=.25, chart='lin', q0=0., q1=2.):
        zs = np.linspace(z1, z0, max(2, math.ceil((z1-z0)/gap)+1)); Z, Q = np.meshgrid(zs, np.linspace(q0, q1, nq), indexing='ij'); G = s.skinat(B, Z, Q); T = sheet(G); ar = B.arc(Z, Q); uv = np.stack([-Z, ar], -1); a, b, c, d = uv[:-1, :-1], uv[:-1, 1:], uv[1:, 1:], uv[1:, :-1]; U = np.stack([np.stack([a, b, c], -2), np.stack([a, c, d], -2)], 2).reshape(-1, 3, 2)
        if np.sum(fnorm(T)*np.stack([T.mean(1)[:, 0], T.mean(1)[:, 1]-B.f(T.mean(1)[:, 2])[:, 3], 0*T.mean(1)[:, 0]], -1)) > 0: T, U = T[:, ::-1], U[:, ::-1]
        s.H.add(T, soup_normals(T, 60), 0, 'lin', chart, U)
    def shut(s, P, grow=.03):
        """Whether each point P (inside her skin, +x side) lies in one of her windows."""
        o = np.zeros(len(P), bool)
        for w in s.wins or []:
            q = A(w['poly']); c = q.mean(0); q = c+(q-c)*(1+grow/max(.05, np.abs(q-c).max())); u, v, ok = AXES[w['proj']]; i = holds(q, P[:, u], P[:, v])
            if w['proj'] == 'top': i &= P[:, 1] > w.get('mid', P[:, 1].mean())
            if w['proj'] == 'front': i &= (P[:, 2] > w['lim'][1])&(P[:, 2] < w['lim'][2]) if w['lim'] else False
            o |= i
        return o
    def frames(s, B, zs, deep=.055, fl=.030, low=None, high=None, sw='rib', n=46):
        """Her frames, each a web standing in from her skin with a flange on it, broken where a window is. low(z): nothing beneath this height."""
        for z in zs:
            q = np.linspace(0, 2, n); P = s.skinat(B, np.full(n, float(z)), q); I = s.skinat(B, np.full(n, float(z)), q, s.inset+deep); off = s.shut(P)
            if low is not None: off |= I[:, 1] < low(z)
            if high is not None: off |= I[:, 1] > high(z)
            i = 0
            while i < n:
                if off[i]: i += 1; continue
                j = i
                while j+1 < n and not off[j+1]: j += 1
                if j-i > 1:
                    a, b = P[i:j+1], I[i:j+1]; d = A([0, 0, .0125]); f = A([0, 0, fl]); L = [a-d, b-d, b-f, b-f+(b-a)*.12, b+f+(b-a)*.12, b+f, b+d, a+d]; T = sheet(A(L)); s.h(s.outof(T, a, b), sw, 'in', 32)
                i = j+1
    @staticmethod
    def outof(T, a, b):
        """A strip bent round a frame, turned to look away from its own middle."""
        m = (a+b)/2; n = fnorm(T); k = len(a)-1; c = np.repeat((m[:-1]+m[1:])/2, 2, 0); c = np.tile(c, (len(T)//(2*k), 1)); f = np.sum(n*(T.mean(1)-c)) < 0; return T[:, ::-1] if f else T
    def stringers(s, B, qs, z0, z1, w=.026, h=.020, sw='rib', low=None, gap=.16):
        n = int((z1-z0)/gap)+2; z = np.linspace(z0, z1, n)
        for q in qs:
            P = s.skinat(B, z, np.full(n, float(q))); off = s.shut(P); I = s.skinat(B, z, np.full(n, float(q)), s.inset+.05)
            if low is not None: off |= P[:, 1] < A([low(v) for v in z])
            i = 0
            while i < n:
                if off[i]: i += 1; continue
                j = i
                while j+1 < n and not off[j+1]: j += 1
                if j-i > 1: s.h(ribbon(P[i:j+1:3] if (j-i) % 3 == 0 and j-i > 5 else P[i:j+1], unit(I-P)[i:j+1:3] if (j-i) % 3 == 0 and j-i > 5 else unit(I-P)[i:j+1], w, h), sw, 'in', 38)
                i = j+1
    def cut(s, w, H):
        u = dict(w); u['only'] = ('lin',); u['glass'] = False; return Heavy.cut(s, u, H)
    def edges(s, out, bp, bn, bs, w):
        E = [(bp[f, i], bp[f, j], bn[f, i], bn[f, j]) for f, i, j in rim(bp) if not (abs(bp[f, i, 0]) < 1e-5 and abs(bp[f, j, 0]) < 1e-5)]; c = bp.mean((0, 1)); q = []
        for a, b, na, nb in E: a2, b2 = a-na*(s.inset+.004), b-nb*(s.inset+.004); q += [[a, b, b2], [a, b2, a2]]
        T = each(A(q), lambda m: c-m); out.add(T, soup_normals(T, 30), 0, 'lin', 'misc:rib'); Heavy.edges(s, out, bp, bn, bs, {**w, 'frame': max(w['frame'], .02)*1.3, 'sw': 'rib'})
    def floor(s, z0, z1, y, half, chart='floor', thick=.022, x0=0., gap=.35, edge='rib'):
        """A floor: y and half breadth numbers or tables along z. x0: it starts this far out, a hole down her middle."""
        y, half = table(y), table(half); z = np.linspace(z0, z1, max(2, int((z1-z0)/gap)+2)); m = 6; X = lambda q: x0+(float(half(q))-x0)*np.linspace(0, 1, m); G = A([[(x, float(y(q)), q) for x in X(q)] for q in z]); uv = G[..., [0, 2]]
        a, b, c, d = uv[:-1, :-1], uv[:-1, 1:], uv[1:, 1:], uv[1:, :-1]; U = np.stack([np.stack([a, b, c], -2), np.stack([a, c, d], -2)], 2).reshape(-1, 3, 2); T = sheet(G)
        if fnorm(T)[:, 1].sum() < 0: T, U = T[:, ::-1], U[:, ::-1]
        s.H.add(T, soup_normals(T, 30), 0, 'in', chart, U); lo = G-[0, thick, 0]; s.h(facing(sheet(lo), (0, -1, 0)), edge, 'in'); R = lambda i: np.concatenate([G[:, i]])
        s.h(facing(sheet(A([G[:, -1], lo[:, -1]])), (1, 0, 0)), edge, 'in')
        if x0: s.h(facing(sheet(A([G[:, 0], lo[:, 0]])), (-1, 0, 0)), edge, 'in')
        for i, d in ((0, -1), (-1, 1)): s.h(facing(sheet(A([G[i], lo[i]])), (0, 0, d)), edge, 'in')
    def bulkhead(s, B, z, door=None, thick=.030, chart='bulk', stiff=(), n=64, lip=.045, sw='rib', y0=None, solid=None):
        """A wall across her, with a doorway (half breadth, foot, head[, how round its corners]) on her centreline. y0: it goes no lower."""
        q = np.linspace(0, 2, n); O = s.skinat(B, np.full(n, float(z)), q, s.inset-.012)
        if y0 is not None: O[:, 1] = np.maximum(O[:, 1], y0)
        if door:
            w, a, b = door[:3]; r = min(door[3] if len(door) > 3 else .10, w*.98); c = A([0, (a+b)/2]); th = np.linspace(0, PI, 181); D = []
            for t in th:       # the doorway's own outline, a rounded rectangle, by bearing from its middle
                d = A([math.sin(t), math.cos(t)]); lo, hi = 0., 5.
                for _ in range(30):
                    m = (lo+hi)/2; p = c+d*m; e = np.maximum(A([p[0]-(w-r), abs(p[1]-c[1])-((b-a)/2-r)]), 0); ins = np.linalg.norm(e) <= r and p[0] <= w and abs(p[1]-c[1]) <= (b-a)/2; lo, hi = (m, hi) if ins else (lo, m)
                D.append(c+d*lo)
            D = A(D); an = np.arctan2(O[:, 0], O[:, 1]-c[1]); I = np.stack([np.interp(an, th, D[:, 0]), np.interp(an, th, D[:, 1]), np.full(n, float(z))], -1); I[0, 0] = I[-1, 0] = 0
            G = A([I, (I+O)/2, O])
        else: c0 = A([0, float(B.f(z)[3]), z]); G = A([np.tile(c0, (n, 1)), (c0+O)/2, O])
        s.nbulk = getattr(s, 'nbulk', 0)+1       # every face of every one has a picture to itself, or each wore the others' shadows
        for d in (1, -1):
            T = sheet(G+[0, 0, d*thick/2]); T = facing(T, (0, 0, d)); s.H.add(T, soup_normals(T, 30), 0, 'in', f'{chart}{s.nbulk}{"a" if d > 0 else "b"}', np.stack([T[..., 0], -T[..., 1]], -1))
        if door:
            e = unit((I-G[1])*[1, 1, 0]); L = [I+[0, 0, -lip], I+[0, 0, lip]]; s.h(facing(sheet(A(L)), lambda m: A([0, c[1], z])-m), sw, 'in', 60)
            for sg in (1, -1): Q = I+[0, 0, sg*lip]; s.h(facing(sheet(A([Q, Q-e*.028])), (0, 0, sg)), sw, 'in', 60); s.h(facing(sheet(A([Q-e*.028, Q*[1, 1, 0]+[0, 0, z+sg*thick/2]-e*.028])), lambda m: m-A([0, c[1], z])), sw, 'in', 60)
        for x in stiff:
            top, bot = float(B.top(z, x))-s.inset-.01, float(B.low(z, x))+s.inset+.01; bot = max(bot, y0 or -99); runs = [(bot, top)]
            if door and x < w+.05: runs = [(bot, a-.05), (b+.05, top)]
            for u, v in runs:
                if v-u > .12: [s.h(beam((x, u, z+d*thick/2), (x, v, z+d*thick/2), (0, 0, d), .035, .024), sw, 'in') for d in (1, -1)]
    # ---- runs along her ----
    def run(s, pts, r=.009, sw='wire', n=6, clips=0, pair=False):
        """A pipe or a loom of cable through points."""
        f = s.h if pair else s.w; P = A(pts, float); f(tube(P, r, n, False), sw, 'in', 70)
        if clips:
            for i in range(len(P)-1):
                a, b = P[i], P[i+1]; L = np.linalg.norm(b-a)
                for t in np.arange(clips/2, L, clips): c = a+(b-a)*t/L; d = (b-a)/L; f(tube([c-d*.007, c+d*.007], r*1.5, n), 'metal', 'in')
    def along(s, B, q, z0, z1, r=.009, sw='wire', off=.075, step=.5, clips=1.0, one=0):
        """The same, run fore and aft at q round her, `off` within her skin. one: +1 or -1 for one side alone."""
        n = max(2, int((z1-z0)/step)+1); P = s.skinat(B, np.linspace(z0, z1, n), np.full(n, float(q)), off); s.run(P*[one or 1, 1, 1], r, sw, clips=clips, pair=not one)
    # ---- instruments ----
    def dial(s, at, r, kind, d=(0, 0, 1), up=(0, 1, 0), bezel='black'):
        """An instrument: its face off the sheet of faces, its bezel and its glass's shine."""
        c, d = A(at, float), unit(A(d, float)); u = unit(A(up, float)-d*(A(up, float) @ d)); v = np.cross(u, d); i = DIALS.index(kind); k = 20; an = np.linspace(0, 2*PI, k+1); M = np.stack([v, u, d], -1); s.w(lathe([(r*1.14, 0), (r*1.14, .009), (r*1.02, .014), (r*.95, .008)], (0, 0, 0), 'z', k) @ M.T+c, bezel, 'in', 40)
        P = [c+d*.007+r*(math.sin(a)*v+math.cos(a)*u) for a in an]; T = fan(c+d*.007, P); o = A([(i % COLS+.5)*CELL, (i//COLS+.5)*CELL]); q = .47*CELL; Uo = [o+q*A([math.sin(a), -math.cos(a)]) for a in an]; U = A([[o, Uo[j], Uo[j+1]] for j in range(k)])
        if np.sum(fnorm(T) @ d) < 0: T, U = T[:, ::-1], U[:, ::-1]
        s.W.add(T, soup_normals(T, 30), 0, 'in', 'dials', U)
    def card(s, at, w, h, kind, d=(0, 0, 1), up=(0, 1, 0)):
        """A square cell of the same sheet: a placard, a scope's face, a row of lamps."""
        c, d = A(at, float), unit(A(d, float)); u = unit(A(up, float)-d*(A(up, float) @ d)); v = np.cross(u, d); i = DIALS.index(kind); o = A([(i % COLS+.5)*CELL, (i//COLS+.5)*CELL]); q = .48*CELL; V = A([c+a*v*w/2+b*u*h/2 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); u4 = A([o+[a*q, -b*q] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); T = A([V[[0, 1, 2]], V[[0, 2, 3]]]); U = A([u4[[0, 1, 2]], u4[[0, 2, 3]]])
        if fnorm(T)[0] @ d < 0: T, U = T[:, ::-1], U[:, ::-1]
        s.W.add(T, soup_normals(T, 30), 0, 'in', 'dials', U)
    def knob(s, at, r=.012, l=.018, d=(0, 0, 1), sw='black'): c, d = A(at, float), unit(A(d, float)); s.w(tube([c, c+d*l, c+d*l], [r, r*.9, r*.5], 8), sw, 'in', 40)
    def toggle(s, at, d=(0, 0, 1), up=(0, 1, 0), sw='chrome'): c, d = A(at, float), unit(A(d, float)); s.w(tube([c, c+d*.006], .007, 6), 'metal', 'in'); s.w(tube([c+d*.004, c+d*.016+A(up)*.010], [.0025, .004], 5), sw, 'in', 60, 7)
    def panel(s, w, h, dials, toggles=(), knobs=(), sw='panel', thick=.02, chop=.03, cards=()):
        """A board of instruments about its own middle, looking along +z."""
        c = chop; P = [(-w/2, -h/2), (w/2, -h/2), (w/2, h/2-c), (w/2-c, h/2), (-w/2+c, h/2), (-w/2, h/2-c)]; V = [(x, y, 0) for x, y in P]+[(x, y, -thick) for x, y in P]; n = len(P); s.w(turned(tris(V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n)), tuple(range(n, 2*n))[::-1]])), sw, 'in', 30)
        for x, y, r, k in dials: s.dial((x, y, .001), r, k)
        for q in toggles: s.toggle((*q[:2], .001))
        for q in knobs: s.knob((*q[:2], .001), *(q[2:] or (.012,)), sw='black')
        for x, y, a, b, k in cards: s.card((x, y, .0015), a, b, k)
        for x, y in ((-w/2+.018, -h/2+.018), (w/2-.018, -h/2+.018), (w/2-.03, h/2-.03), (-w/2+.03, h/2-.03)): s.w(tube([(x, y, 0), (x, y, .003)], .006, 6), 'metal', 'in')
    def bank(s, x0, x1, n, y, r=0): return [(x, y) for x in np.linspace(x0, x1, n)]
    # ---- places for her crew ----
    def pilotseat(s, armour=True, h=.40, cush='cushion', sw='seat', arms=True, w=.46):
        """A pilot's: pan, back, arms and headrest on its rails, a plate of armour behind him."""
        b = lambda c, d, q=sw, v=.12: s.w(box(c, d, v), q, 'in')
        b((0, h-.05, 0), (w, .035, .44)); s.w(facing(sheet([[(x, h-.03+.11*abs(x/(w/2))**4, z) for x in np.linspace(-w/2, w/2, 9)] for z in (-.22, .22)]), (0, 1, 0)), sw, 'in', 60); b((0, h, .01), (w-.08, .085, .40), cush, .3); b((0, h+.30, -.225), (w-.09, .50, .075), cush, .3)
        s.w(facing(sheet([[(x, y, -.275+.05*(x/(w/2))**2) for x in np.linspace(-w/2, w/2, 9)] for y in (h-.05, h+.30, h+.60)]), (0, 0, -1)), sw, 'in', 60); s.w(facing(sheet([[(x, y, -.268+.05*(x/(w/2))**2) for x in np.linspace(-w/2, w/2, 9)] for y in (h-.05, h+.30, h+.60)]), (0, 0, 1)), sw, 'in', 60)
        s.w(tube([(-w/2, h-.05, -.225), (-w/2, h+.60, -.225), (-w/2+.05, h+.64, -.23), (w/2-.05, h+.64, -.23), (w/2, h+.60, -.225), (w/2, h-.05, -.225)], .014, 8), sw, 'in', 70); b((0, h+.70, -.235), (.22, .13, .06), cush, .3); [s.w(tube([(x, h+.55, -.25), (x, h+.70, -.25)], .010, 6), 'metal', 'in') for x in (-.06, .06)]
        for x in (-1, 1):
            if arms: b((x*(w/2+.02), h+.21, -.04), (.055, .03, .34), cush, .3); s.w(tube([(x*(w/2+.02), h+.19, -.19), (x*(w/2+.02), h+.19, .10), (x*(w/2), h-.04, .16)], .010, 6), 'metal', 'in', 60)
            s.w(tube([(x*.17, 0, -.24), (x*.17, 0, .24)], .012, 6), 'metal', 'in'); [s.w(tube([(x*.17, .01, z), (x*.15, h-.06, z*.9)], .016, 8), sw, 'in') for z in (-.18, .18)]; s.w(ribbon([(x*.08, h+.57, -.20), (x*.09, h+.45, -.170), (x*.10, h+.2, -.168), (x*.12, h+.055, -.12), (x*.09, h+.05, .05)], [(0, .3, 1), (0, .1, 1), (0, .2, 1), (0, 1, .6), (0, 1, 0)], .042, .006), 'strap', 'in')
        s.w(box((.0, h+.055, .05), (.05, .014, .05)), 'chrome', 'in', tag=7)
        if armour: s.w(box((0, h+.36, -.32), (w+.04, .92, .010)), 'armour', 'in')
    def stool(s, h=.44, back=True, cush='cushion', r=.18, sw='seat'):
        s.w(lathe([(0, h), (r*.8, h), (r, h-.02), (r, h-.05), (r*.8, h-.06), (0, h-.06)], (0, 0, 0), 'y', 20), cush, 'in', 60); s.w(tube([(0, h-.06, 0), (0, .03, 0)], .026, 10), 'metal', 'in'); s.w(lathe([(0, .035), (.05, .03), (.15, .012), (.155, 0)], (0, 0, 0), 'y', 18), sw, 'in', 60)
        if back: s.w(tube([(-.13, h-.04, -.13), (-.15, h+.22, -.21), (-.13, h+.34, -.23), (.13, h+.34, -.23), (.15, h+.22, -.21), (.13, h-.04, -.13)], .010, 6), 'metal', 'in', 70); s.w(box((0, h+.27, -.21), (.28, .17, .035), .3), cush, 'in')
    def yoke(s, h=.78, lean=.10, r=.165, sw='black', open=.32, boss='chrome', z0=.0):
        """A control column and its wheel, the pilot aft of it: he looks along +z, so its face is to -z."""
        c = A([0, h, z0-lean]); s.w(tube([(0, 0, z0), (0, .12, z0), (0, h-.10, z0-lean*.6), (0, h, z0-lean*.35), c], [.040, .028, .026, .028, .024], 10), 'panel', 'in', 60); s.w(lathe([(.075, 0), (.06, .03), (.04, .07), (0, .09)], (0, 0, z0), 'y', 14), 'leatherette', 'in', 60)
        a = np.linspace(open*PI, (2-open)*PI, 25); W_ = [c+[r*1.12*math.sin(t), r*math.cos(t), 0] for t in a]; s.w(tube(W_, .0145, 8), sw, 'in', 70)
        for t in (PI*.62, PI*1.38, PI): s.w(beam(c, c+A([r*1.1*math.sin(t), r*.98*math.cos(t), 0]), (0, 0, -1), .030, .012), 'metal', 'in')
        s.w(lathe([(0, -.03), (.038, -.026), (.045, .0), (.04, .02)], c, 'z', 16), boss, 'in', 50, 7)
    def stick(s, h=.62, lean=.06, grip='black'): s.w(tube([(0, 0, 0), (0, h-.14, -lean), (0, h-.13, -lean)], [.016, .013, .013], 8), 'metal', 'in'); s.w(tube([(0, h-.14, -lean), (0, h-.07, -lean-.012), (0, h, -lean+.004), (0, h+.012, -lean+.004)], [.017, .021, .019, .010], 8, True, .85), grip, 'in', 60); s.w(box((0, h-.035, -lean-.024), (.010, .026, .016)), 'red', 'in')
    def pedals(s, gap=.24, sw='metal'):
        for x in (-gap/2, gap/2): s.w(box((x, .17, 0), (.105, .20, .016)), sw, 'in'); [s.w(box((x, .11+.045*i, -.012), (.10, .008, .008)), 'black', 'in') for i in range(4)]; s.w(tube([(x, .02, .10), (x, .08, .02), (x, .17, .012)], .012, 6), sw, 'in'); s.w(tube([(x, .16, .01), (x, .22, .14)], .010, 6), sw, 'in')
    def quadrant(s, w=.26, h=.55, d=.42, levers=((-.08, 'white'), (-.04, 'white'), (0, 'white'), (.04, 'white'), (.09, 'red'), (.12, 'red')), sw='panel', long=.15, wheel=True, tilt=.35, top=()):
        """Her throttles on their pedestal, the front of it (+z) at her panel."""
        V = [(-w/2, 0, -d/2), (w/2, 0, -d/2), (w/2, h*.86, -d/2), (w/2, h, 0), (w/2, h+tilt*d*.4, d/2), (w/2, 0, d/2)]; P = [(z, y) for _, y, z in ((0, 0, -d/2), (0, h*.86, -d/2), (0, h, -d*.05), (0, h+tilt*d*.4, d/2), (0, 0, d/2))]; s.w(slab(P, -w/2, w), sw, 'in', 30)
        for x, col in levers:
            s.w(box((x, h+.014, .02), (.012, .012, d*.62)), 'black', 'in'); b = A([x, h-.02, .02]); t = b+[0, long, -.05+.02*math.sin(x*60)]; s.w(beam(b, t, (1, 0, 0), .016, .006), 'metal', 'in', tag=7); s.w(lathe([(0, .020), (.013, .015), (.018, 0), (.013, -.015), (0, -.020)], t, 'x', 10), col, 'in', 60)
        if wheel: s.w(lathe([(.10, .012), (.115, .010), (.115, -.010), (.10, -.012), (.09, 0)], (-w/2-.018, h*.62, .02), 'x', 24), 'black', 'in', 40); s.w(tube([(-w/2-.018, h*.62, .02), (-w/2-.018, h*.62+.10, .02)], .006, 5), 'metal', 'in')
        for q in top: s.toggle((q, h*.80, -d/2-.001), (0, 0, -1))
    # ---- what stood in her ----
    def radio(s, w=.42, h=.26, d=.30, plan='recv', sw='black', feet=True):
        """A wireless set about the middle of its foot, its face to +z. plan: recv, xmit, box, scope."""
        y = .03 if feet else 0; s.w(box((0, y+h/2, 0), (w, h, d), .04), sw, 'in'); f = d/2+.002; F = lambda x, v: (x*w, y+v*h, f); [s.w(tube([(sx*w*.42, y+.02, f+.0), (sx*w*.42, y+.02, f+.03), (sx*w*.42, y+h-.02, f+.03), (sx*w*.42, y+h-.02, f)], .006, 6), 'chrome', 'in', 70, 7) for sx in (-1, 1)]
        if feet: [s.w(tube([(sx*w*.38, 0, sz*d*.38), (sx*w*.38, y+.005, sz*d*.38)], .014, 8), 'tyre', 'in') for sx in (-1, 1) for sz in (-1, 1)]
        for sx in (-1, 1): [s.w(box((sx*(w/2+.001), y+h*v, -d*.05), (.003, .010, d*.6)), 'dark', 'in') for v in np.linspace(.35, .8, 4)]
        if plan == 'recv': s.dial(F(0, .60), h*.23, 'tune'); s.knob(F(0, .22), h*.10, .022); [s.knob(F(x, v), .012, .018) for x in (-.30, .30) for v in (.22, .5, .78)]; [s.toggle(F(x, .16)) for x in (-.18, .18)]; s.dial(F(-.21, .78), .018, 'amps')
        elif plan == 'xmit': [s.dial(F(x, .78), h*.12, k) for x, k in ((-.24, 'amps'), (0, 'amps'), (.24, 'amps'))]; [s.dial(F(x, .42), h*.11, 'tune') for x in (-.2, .2)]; [s.knob(F(x, .16), .014, .02) for x in (-.3, -.1, .1, .3)]; s.card(F(0, .42), w*.16, h*.2, 'plate')
        elif plan == 'scope': s.dial(F(0, .60), min(w, h)*.30, 'scope'); [s.knob(F(x, .16), .011, .018) for x in np.linspace(-.34, .34, 5)]
        else: s.card(F(0, .7), w*.5, h*.18, 'plate'); [s.knob(F(x, .3), .012, .016) for x in (-.25, 0, .25)]; [s.toggle(F(x, .48)) for x in (-.3, -.15, .15, .3)]
    def table(s, w=.9, d=.5, h=.72, chart=True, lamp=True, legs=True, sw='wood', gear=True):
        s.w(box((0, h, 0), (w, .024, d), .1), sw, 'in'); s.w(tube([(-w/2, h+.014, d/2), (w/2, h+.014, d/2)], .008, 6), 'metal', 'in')
        if legs: [s.w(tube([(x*w*.46, 0, d*.42), (x*w*.46, h-.01, d*.42)], .013, 8), 'metal', 'in') for x in (-1, 1)]
        if chart:
            c, a, b = A([w*.06, h+.0145, -.01]), w*.36, d*.40; V = A([c+[-a, 0, -b], c+[a, 0, -b], c+[a, 0, b], c+[-a, 0, b]]); U = A([(0, 0), (1, 0), (1, .62), (0, .62)]); T = A([V[[0, 2, 1]], V[[0, 3, 2]]]); Q = A([U[[0, 2, 1]], U[[0, 3, 2]]]); T, Q = (T, Q) if fnorm(T)[0, 1] > 0 else (T[:, ::-1], Q[:, ::-1]); s.W.add(T, soup_normals(T, 30), 0, 'in', 'map', Q)
        if gear: s.w(tube([(-w*.12, h+.022, .05), (w*.10, h+.022, -.09)], .004, 5), 'yellow', 'in'); s.w(beam((w*.0, h+.016, .10), (w*.28, h+.016, .02), (0, 1, 0), .035, .004), 'clear', 'in'); s.w(tube([(w*.22, h+.016, -.1), (w*.22, h+.028, -.1)], .045, 16), 'clear', 'in')
        if lamp: s.w(tube([(-w*.44, h, -d*.42), (-w*.44, h+.18, -d*.42), (-w*.40, h+.27, -d*.36), (-w*.30, h+.28, -d*.26)], .006, 6), 'metal', 'in', 70); s.w(lathe([(.012, .04), (.03, .02), (.045, -.02), (.041, -.02)], (-w*.29, h+.27, -d*.25), 'y', 14), 'panel', 'in', 60); s.w(lathe([(0, -.012), (.025, -.010), (.03, .0)], (-w*.29, h+.262, -d*.25), 'y', 10), 'lamp', 'in')
    def bottle(s, l=.60, r=.075, sw='oxygen', straps=2):
        """A pressure bottle along x, about its middle."""
        s.w(lathe([(0, -l/2), (r*.5, -l/2+.012), (r*.86, -l/2+.04), (r, -l/2+.085), (r, l/2-.085), (r*.86, l/2-.04), (r*.5, l/2-.012), (0, l/2)], (0, 0, 0), 'x', 16), sw, 'in', 60); s.w(tube([(l/2-.005, 0, 0), (l/2+.035, 0, 0)], .013, 8), 'brass', 'in')
        for x in np.linspace(-l*.27, l*.27, straps): s.w(lathe([(r*1.0, .014), (r*1.03, .014), (r*1.03, -.014), (r*1.0, -.014)], (x, 0, 0), 'x', 16), 'metal', 'in', 30)
    def extinguisher(s): s.w(lathe([(0, .0), (.055, .005), (.06, .03), (.06, .28), (.045, .32), (.02, .335), (.02, .36), (0, .365)], (0, 0, 0), 'y', 16), 'red', 'in', 60); s.w(box((0, .375, .01), (.03, .03, .08)), 'brass', 'in'); s.w(lathe([(.061, .1), (.064, .1), (.064, .13), (.061, .13)], (0, 0, 0), 'y', 16), 'metal', 'in')
    def ammo(s, w=.34, h=.30, d=.42, sw='wood', open=False):
        s.w(box((0, h/2, 0), (w, h, d), .04), sw, 'in'); s.w(box((0, h+.008, 0), (w+.012, .016, d+.012), .1), sw, 'in'); [s.w(box((x*w*.3, h-.03, d/2+.006), (.03, .05, .010)), 'metal', 'in') for x in (-1, 1)]; s.w(tube([(-.05, h*.55, d/2), (-.05, h*.55, d/2+.03), (.05, h*.55, d/2+.03), (.05, h*.55, d/2)], .006, 6), 'metal', 'in'); s.card((0, h*.32, d/2+.002), w*.5, h*.22, 'plate')
    def belt(s, pts, n=None, sw='brass', r=.0085):
        """Fifty calibre in its links, strung through points."""
        P = A(pts, float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); n = n or int(d[-1]/.022); t = np.linspace(0, d[-1], n); Q = np.stack([np.interp(t, d, P[:, i]) for i in range(3)], -1)
        for i, q in enumerate(Q): u = unit(Q[min(i+1, n-1)]-Q[max(i-1, 0)]); a = unit(np.cross(u, s.beltup)); s.w(tube([q-a*.05, q+a*.032, q+a*.036, q+a*.075], [r, r, r*.62, r*.1], 5, False), sw, 'in', 60, 7)
    beltup = A([0, 1., .02])
    def chute(s, pts, w=.085, t=.022, sw='chute', up=(1, 0, 0)):
        """The flexible track her belts ran in: a flat hose of steel links."""
        P = A(pts, float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); n = max(4, int(d[-1]/.030)); tt = np.linspace(0, d[-1], n); f = pchip([(a, *p) for a, p in zip(d, P)]); Q = f(tt)
        s.w(ribbon(Q, up, w*.9, t), sw, 'in', 60)
        for i in range(0, n, 1): a = Q[i]; u = unit(Q[min(i+1, n-1)]-Q[max(i-1, 0)]); s.w(beam(a-u*.007+unit(A(up, float))*t*.2, a+u*.007+unit(A(up, float))*t*.2, up, w, t), 'metal', 'in')
    def browning(s, grips=True):
        """A .50's receiver about its trunnion, muzzle to +z, spade grips aft."""
        s.w(box((0, 0, -.22), (.062, .100, .56), .1), 'gun', 'in', tag=7); s.w(box((0, .062, -.20), (.070, .024, .30), .1), 'gun', 'in', tag=7); s.w(box((.045, .01, -.16), (.030, .055, .16)), 'gun', 'in'); s.w(tube([(.05, .012, -.33), (.095, .012, -.33)], .010, 8), 'gun', 'in'); s.w(tube([(0, .0, .06), (0, 0, .42)], .029, 12), 'gun', 'in', tag=7)
        if grips: s.w(box((0, 0, -.52), (.115, .055, .02)), 'gun', 'in'); [s.w(tube([(x, -.055, -.60), (x, .055, -.60)], .016, 8), 'wood', 'in', 60) for x in (-.055, .055)]; [s.w(tube([(x, y, -.52), (x, y, -.605)], .008, 6), 'gun', 'in') for x in (-.055, .055) for y in (-.06, .06)]
        s.w(box((0, .10, -.40), (.012, .06, .012)), 'gun', 'in'); s.w(tube([(.02*math.cos(t), .135+.02*math.sin(t), -.40) for t in np.linspace(0, 2*PI, 13)], .003, 4, False), 'gun', 'in')
    def lampbox(s): s.w(lathe([(0, 0), (.055, 0), (.06, -.018), (.045, -.03)], (0, 0, 0), 'y', 16), 'metal', 'in'); s.w(lathe([(.045, -.03), (.03, -.05), (0, -.055)], (0, 0, 0), 'y', 14), 'lamp', 'in', 60)
    def box_(s, w, h, d, sw='black', knobs=0, cable=False): s.w(box((0, h/2, 0), (w, h, d), .06), sw, 'in'); [s.knob((x*w, h*.5, d/2), .011, .014) for x in np.linspace(-.3, .3, knobs)] if knobs else 0; s.card((0, h*.80, d/2+.002), w*.55, h*.14, 'plate')
    def pack(s, sw='canvas'): s.w(box((0, .11, 0), (.40, .22, .26), .28), sw, 'in', 60); [s.w(ribbon([(x, .0, .132), (x, .222, .10), (x, .224, -.1), (x, 0, -.132)], [(0, 0, 1), (0, 1, .6), (0, 1, -.6), (0, 0, -1)], .035, .006), 'strap', 'in') for x in (-.11, .11)]; s.w(tube([(.20, .13, .03), (.24, .13, .03), (.24, .13, -.03), (.20, .13, -.03)], .006, 6), 'chrome', 'in', tag=7)
    def hose(s, a, b, sag=.12, r=.016, sw='hose'):
        a, b = A(a, float), A(b, float); P = [a+(b-a)*t-[0, sag*4*t*(1-t), 0] for t in np.linspace(0, 1, 11)]; s.w(tube(P, r, 8, False), sw, 'in', 70)
    def bombrack(s, x, z, y0, y1, w=.10, hooks=()):
        """One upright of the frames her bombs hang on, both sides of her: a channel full of holes, with the shackles' notches."""
        s.h(beam((x, y0, z), (x, y1, z), (1, 0, 0), w, .022), 'rack', 'in')
        for y in np.arange(y0+.10, y1-.05, .16):
            for d in (1, -1): s.h(facing(fan(A([x+(.0232 if d > 0 else -.001), y, z]), [(x+(.0232 if d > 0 else -.001), y+.030*math.cos(t), z+.030*math.sin(t)) for t in np.linspace(0, 2*PI, 11)]), (d, 0, 0)), 'dark', 'in')
        for y in hooks: s.h(box((x+.03, y, z), (.05, .05, .07)), 'metal', 'in')
    # ---- who is aboard, and where a man can go ----
    def sit(s, at, yaw=0., pose='seated', scale=1., name=None): s.meta.setdefault('crew', []).append(dict(at=list(at), yaw=round(yaw, 4), pose=pose, scale=scale, name=name))
    def ways(s, floor, half, ceil, start, walls=(), things=(), humps=()):
        z = [q[0] for q in floor]; s.meta['walk'] = dict(floor=[list(q) for q in sorted(floor)], half=[list(q) for q in sorted(half)], ceil=[list(q) for q in sorted(ceil)], start=list(start), z0=min(z), z1=max(z), walls=[list(q) for q in walls], things=[list(q) for q in things], humps=[list(q) for q in humps])

class CabinPaint(sk.Paint):
    """What she was painted within. LIN her lining, FLOOR her floors, WALL her bulkheads; the rest are the swatches."""
    LIN, FLOOR, WALL = hx(0x6f7a52), hx(0x7d6a48), None; frames, stringers = (), (); wear = .8; deck = 'ply'; quilt = 0; quiltz = (-99, 99); zone = None
    SW0 = dict(rib=hx(0x6a744e), panel=hx(0x1d1e1f), black=hx(0x161718), dark=hx(0x08090a), cushion=hx(0x4b3a26), seat=hx(0x5d6748), strap=hx(0x8a8062), armour=hx(0x4c5340), oxygen=hx(0xb99a22), wood=hx(0x7a5c36), chute=hx(0x5d6062), gun=hx(0x26282b), canvas=hx(0x6a6547), hose=hx(0x2c3128), wire=hx(0x2a2622), rack=hx(0x7f8486), yellow=hx(0xc9a227), leatherette=hx(0x2a221c), lamp=hx(0xf3e6c0), white=hx(0xd6d4cb), pane=hx(0x55696f), green=hx(0x3f7a45), quilt=hx(0x6b6f55), frame=hx(0x6a744e), grey=hx(0x6d7274), cream=hx(0xcfc7ae))
    def __init__(s, K): s.UP = s.LIN; s.LOW = s.LIN; s.SW = {**s.SW0, 'rib': s.LIN*.95, 'frame': s.LIN*.95, **s.SW}; sk.Paint.__init__(s, K)
    def base(s, k):
        c = k.chart
        if c == 'floor': k.c[:] = s.FLOOR
        elif c.startswith('bulk'): k.c[:] = s.LIN if s.WALL is None else s.WALL
        else: k.c[:] = s.LIN
        if s.zone and (c in ('lin', 'floor') or c.startswith('bulkF')): s.zone(k)
    def on_lin(s, k):
        for z in s.frames: k.rivets(k.z-z, k.v, off=.02)
        for v in s.stringers: k.rivets(k.v-v, k.z, off=0)
        for z, v, w, h in ((q*2.7+.4, .35*((q*7) % 5-2), .16, .10) for q in range(-8, 5)): k.box(k.z, k.v, z, z+w, v, v+h)
        if s.quilt: keep = [a_.copy() for a_ in (k.c, k.lines, k.riv, k.chips)]; q = s.quilt; a, b = (k.z/q-np.round(k.z/q))*q, (k.v/q-np.round(k.v/q))*q; d = np.minimum(np.abs(a), np.abs(b)); k.c = k.c*(.80+.26*np.clip(d/.05, 0, 1)**.6)[:, None]; k.lines = np.maximum(k.lines, .5*np.clip(1-d/.004, 0, 1)); k.riv *= .2; k.chips[:] = 0; o = (k.z < s.quiltz[0]) | (k.z > s.quiltz[1]); k.c = np.where(o[:, None], keep[0], k.c); k.lines, k.riv, k.chips = (np.where(o, a_, b_) for a_, b_ in zip(keep[1:], (k.lines, k.riv, k.chips)))
        k.streak += .30*fbm_(k.p*[1, .6, 1], 4., 9)*np.clip((1.9-k.y)/.9+.3, 0, 1); k.chips = k.chips+.10+.25*k.lines
    def on_bulk(s, k):
        for x in np.arange(.18, 1.5, .24): k.rivets(k.x-x, k.y, off=0, pitch=.05)
        for y in np.arange(-3, 5, .42): k.rivets(k.y-y, k.x, off=0, pitch=.05)
        k.chips = k.chips+.14; k.streak += .3*fbm_(k.p, 4., 11)
    def on_tun(s, k): s.on_lin(k)
    def __getattr__(s, n):
        if n.startswith('on_bulk'): return s.on_bulk
        raise AttributeError(n)
    def on_floor(s, k):
        if s.deck == 'ply':
            g = fbm_(k.p*[14, 1, 1.1], 3., 5); k.c = k.c*(.78+.40*g)[:, None]; [k.line(k.z-z, w=.006) for z in np.arange(-20, 14, 1.22)]; [k.rivets(k.z-z, k.x, off=.03, pitch=.16) for z in np.arange(-20, 14, 1.22)]
        elif s.deck == 'corr': k.c = k.c*(.84+.22*np.cos(k.x*2*PI/.05))[:, None]; [k.seam(k.z-z, k.x) for z in np.arange(-20, 14, .9)]
        else:
            a, b = k.x/.045, k.z/.045; d = np.hypot((a-np.round(a)), (b-np.round(b))); k.c = k.c*(.90+.18*np.clip(1-d/.32, 0, 1))[:, None]; [k.seam(k.z-z, k.x) for z in np.arange(-20, 14, 1.0)]
        w = np.clip(1-k.x/.42, 0, 1); k.c = k.c*(1-.18*w*fbm_(k.p, 7., 3))[:, None]; k.chips = k.chips+.30*w; k.streak += .55*fbm_(k.p, 2.6, 21)
    def on_map(s, k):
        """A sheet of a wartime chart: sea, a coast, a graticule and a pencilled track."""
        u, v = k.u, k.v; p = np.stack([u, v, 0*u], -1); h = sk.fbm(p, 3.1, 77, 4)+.35*(v-.3); land = np.clip((h-.55)/.006, 0, 1); k.c[:] = hx(0xd3dad3); k.mix(hx(0xe3d9b4), land); [k.mix(hx(0x8fa6a4), k.edge(np.abs(h-t)-.0025, .004)*.6) for t in (.50, .45, .40)]; k.mix(hx(0x5d513a), k.edge(np.abs(h-.553)-.002, .004))
        for t in np.arange(0, 1.1, .125): k.mix(hx(0x55666b), (k.edge(np.abs(u-t)-.0008, .003)+k.edge(np.abs(v-t)-.0008, .003))*.55)
        for a, b in (((.08, .10), (.42, .28)), ((.42, .28), (.63, .33)), ((.63, .33), (.90, .52))):
            a, b = A(a), A(b); e = b-a; t = np.clip(((u-a[0])*e[0]+(v-a[1])*e[1])/(e @ e), 0, 1); k.mix(hx(0x7a1f1c), k.edge(np.hypot(u-a[0]-t*e[0], v-a[1]-t*e[1])-.0018, .004)*.9); k.mix(hx(0x7a1f1c), k.edge(np.abs(np.hypot(u-b[0], v-b[1])-.012)-.0014, .003))
        k.mix(hx(0x4a4231), k.edge(np.abs(np.maximum(np.abs(u-.5)-.485, np.abs(v-.31)-.297))-.002, .004)); k.chips[:] = 0; k.streak += .25*sk.fbm(p, 5., 8)
    def on_dials(s, k):
        """The sheet of instrument faces, a cell each."""
        ci, cj = np.floor(k.u/CELL), np.floor(k.v/CELL); i = (ci+cj*COLS).astype(int); x, y = ((k.u/CELL-ci)*2-1)/.94, -((k.v/CELL-cj)*2-1)/.94; r = np.hypot(x, y); a = np.arctan2(x, y); k.c[:] = hx(0x0f1011); lum = hx(0xdfe3c8); e = lambda d, w=.03: np.clip(.5-d/w, 0, 1); rng = np.random.RandomState(4)
        def ticks(on, a0, a1, n, r0=.78, r1=.93, w=.020, every=5, col=lum):
            for t in range(n+1): b = a0+(a1-a0)*t/n; d = np.abs(np.sin(a-b)*r); f = np.cos(a-b) > 0; big = t % every == 0; k.mix(col, np.where(on & f, e(np.maximum(d-w*(1.5 if big else .8), np.maximum((r0-.10*big)-r, r-r1))), 0))
        def hand(on, b, l=.72, w=.035, col=lum, tail=.18): q = r*np.cos(a-b); d = np.abs(r*np.sin(a-b)); k.mix(col, np.where(on, e(np.maximum(d-w*(1-.65*np.clip(q/l, 0, 1)), np.maximum(-tail-q, q-l))), 0)); k.mix(hx(0x2a2b2c), np.where(on, e(r-.09), 0))
        def text(on, t, cx, cy, h, col=lum): k.mix(col, np.where(on, sk.stamp(sk.text_mask(t, 60), x, y, h, cx, cy), 0))
        def nums(on, a0, a1, L, R=.58, h=.17): [text(on, str(t), R*math.sin(a0+(a1-a0)*j/(len(L)-1)), R*math.cos(a0+(a1-a0)*j/(len(L)-1)), h) for j, t in enumerate(L)]
        for j, n in enumerate(DIALS):
            on = i == j
            if n == 'speed': ticks(on, .3, 5.9, 30); nums(on, .3, 5.9, (50, 100, 150, 200, 250, 300, 350)); hand(on, 2.9)
            elif n == 'alt': ticks(on, 0, 2*PI, 50); nums(on, 0, 2*PI*.9, range(10)); hand(on, 1.1); hand(on, 3.6, .46, .06); text(on, 'ALT', 0, .22, .13)
            elif n == 'turn': k.mix(lum, np.where(on, e(np.maximum(np.abs(r-1.25+.62)-.0, 9)), 0)); [text(on, t, q, .60, .16) for t, q in (('L', -.5), ('R', .5))]; hand(on, .05, .60, .05); k.mix(hx(0x3b4a40), np.where(on, e(np.maximum(np.abs(np.hypot(x, y-.8)-1.25)-.10, np.abs(x)-.55)), 0)); k.mix(SOOT, np.where(on, e(np.hypot(x-.04, y+.45)-.085), 0))
            elif n in ('climb', 'vsi'): ticks(on, -PI/2-2.6, -PI/2+2.6, 26); nums(on, -PI/2, -PI/2+2.4, (0, 1, 2, 3, 4)); nums(on, -PI/2-.6, -PI/2-2.4, (1, 2, 3, 4)); hand(on, -PI/2+.18)
            elif n == 'horizon': k.mix(hx(0x33424c), np.where(on, e(r-.80), 0)); k.mix(hx(0x1b1a17), np.where(on, e(np.maximum(r-.80, y+.05+.08*x)), 0)); k.mix(lum, np.where(on, e(np.maximum(np.abs(y+.05+.08*x)-.018, r-.78)), 0)); k.mix(lum, np.where(on, e(np.maximum(np.abs(y)-.025, np.abs(np.abs(x)-.36)-.18)), 0)); k.mix(lum, np.where(on, e(np.hypot(x, y)-.05), 0)); ticks(on, -1.05, 1.05, 6, .82, .96, every=3)
            elif n in ('gyro', 'compass'):
                if n == 'gyro': k.mix(hx(0x050505), np.where(on, e(np.maximum(np.abs(x)-.72, np.abs(y)-.30)), 0)); [k.mix(lum, np.where(on, e(np.maximum(np.abs(x-t)-.013, np.abs(y-.20)-.08*(1+(q % 2)))), 0)) for q, t in enumerate(np.linspace(-.66, .66, 13))]; [text(on, t, q, -.08, .20) for t, q in (('24', -.44), ('27', 0.), ('30', .44))]; k.mix(hx(0xd8a020), np.where(on, e(np.maximum(np.abs(x)-.012, np.abs(y)-.30)), 0))
                else: ticks(on, 0, 2*PI*35/36, 35, every=3); [text(on, t, .55*math.sin(b), .55*math.cos(b), .20) for t, b in (('N', 0), ('E', PI/2), ('S', PI), ('W', -PI/2))]; hand(on, .6, .74, .05, tail=.70)
            elif n in ('mani', 'twin', 'tach'): ticks(on, -2.4, 2.4, 40); nums(on, -2.4, 2.4, range(10, 80, 10) if n != 'tach' else range(0, 45, 5)); hand(on, .55); hand(on, .72, .66, .03) if n != 'tach' else hand(on, -.3, .66, .03); text(on, 'RPM' if n == 'tach' else 'IN HG', 0, -.35, .13)
            elif n in ('temp', 'press', 'suck', 'oxy', 'flap'): ticks(on, -2.2, 2.2, 20); nums(on, -2.2, 2.2, dict(temp=(0, 50, 100, 150), press=(0, 5, 10, 15, 20), suck=(0, 4, 8), oxy=(0, 1, 2, 3, 4, 5), flap=(0, 15, 30, 45))[n]); hand(on, dict(temp=.4, press=.9, suck=-.4, oxy=1.7, flap=-2.2)[n]); text(on, dict(temp='OIL C', press='FUEL', suck='VAC', oxy='O2', flap='FLAP')[n], 0, -.42, .14); q = (a > .9) & (a < 1.5); k.mix(hx(0x3f8a4a), np.where(on & (a > -.2) & (a < .9), e(np.abs(r-.965)-.022), 0)); k.mix(hx(0xb7281f), np.where(on & (a > 1.8) & (a < 1.9), e(np.abs(r-.93)-.06), 0))
            elif n == 'clock': ticks(on, 0, 2*PI*59/60, 59); nums(on, 0, 2*PI*11/12, (12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11), .60, .15); hand(on, 1.8, .48, .05); hand(on, 5.2, .70, .035)
            elif n == 'tune': ticks(on, -2.7, 2.7, 54, .70, .90, .012); nums(on, -2.7, 2.7, (0, 20, 40, 60, 80, 100), .48, .14); k.mix(hx(0x9aa09a), np.where(on, e(r-.26), 0)); hand(on, .35, .90, .02, hx(0xc23a2a))
            elif n == 'amps': k.mix(hx(0xd9d6c4), np.where(on, e(np.maximum(r-.92, -.30-y)), 0)); [k.mix(SOOT, np.where(on, e(np.maximum(np.abs(np.hypot(x, y+.45)-1.0)-.05-.03*(t % 2 == 0), np.abs(np.arctan2(x, y+.45)-q)-.012)), 0)) for t, q in enumerate(np.linspace(-.7, .7, 11))]; d = np.abs((x-.0)*math.cos(.25)-(y+.45)*math.sin(.25)); k.mix(SOOT, np.where(on, e(np.maximum(d-.012, np.maximum(-.25-y, np.hypot(x, y+.45)-1.05))), 0))
            elif n == 'freq': k.mix(hx(0x26282a), np.where(on, 1, 0)); [text(on, str(rng.randint(10)), q, .2, .34) for q in (-.5, -.17, .17, .5)]; [k.mix(hx(0x55585a), np.where(on, e(np.abs(x-q)-.012), 0)) for q in (-.33, 0, .33)]; text(on, 'KCS', 0, -.45, .2)
            elif n in ('scope', 'sweep'): k.mix(hx(0x0e2b16), np.where(on, e(r-.93), 0)); [k.mix(hx(0x2f6a3b), np.where(on, e(np.abs(r-q)-.006), 0)*.8) for q in (.3, .6, .9)]; k.mix(hx(0x2f6a3b), np.where(on, e(np.minimum(np.abs(x), np.abs(y))-.006)*(r < .92), 0)*.7); sw = np.clip(1-((a-1.0) % (2*PI))/1.4, 0, 1)*0+np.clip(1-((1.0-a) % (2*PI))/1.5, 0, 1); k.c = np.where((on & (r < .92))[:, None], k.c+sw[:, None]*A([.05, .30, .10]), k.c); [k.mix(hx(0x9ff2a8), np.where(on, e(np.hypot(x-p, y-q)-.05, .05), 0)) for p, q in ((.3, .4), (-.45, .2), (.1, -.5))]
            elif n == 'plate': k.mix(hx(0x1a1b1c), np.where(on, 1., 0)); k.mix(hx(0xc9c7ba), np.where(on, e(np.abs(np.maximum(np.abs(x)-.92, np.abs(y)-.86))-.02), 0)); [text(on, t, 0, q, .22, hx(0xc9c7ba)) for t, q in (('CAUTION', .48), ('CHECK FUEL', .12), ('BEFORE USE', -.20), ('NO. 4176', -.56))]
            elif n == 'warn': k.mix(hx(0x202224), np.where(on, 1., 0)); [k.mix(c_, np.where(on, e(np.hypot(x-p, y-q)-.13, .04), 0)) for (p, q), c_ in zip([(p, q) for q in (.55, 0, -.55) for p in (-.55, 0, .55)], [hx(h_) for h_ in (0x2f7a3a, 0x2f7a3a, 0xb58a1a, 0x7a1f1a, 0x2f7a3a, 0xb58a1a, 0x7a1f1a, 0x7a1f1a, 0x2f7a3a)])]
        k.ao[:] = 1; k.chips[:] = 0
    def after(s, k):
        if k.chart in ('dials', 'map'): k.done = lambda wear=1.: np.clip(k.c, 0, 1)
def fbm_(p, f, seed, n=2): return sk.fbm(p, f, seed, n)
FINE = dict(dials=8., map=1.3, bulk=.8, bulkF=.8, floor=.8)
