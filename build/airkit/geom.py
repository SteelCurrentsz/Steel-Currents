"""The shapes every aeroplane of the kit is made of. The plain solids (tubes, beams,
lathes, boxes, soups of triangles) are the Suisei's own, build/suisei/shape.py.

Frame, for every kind: level, metres, nose +z, up +y, her port side +x (the game
calls that R). Heights and stations are the kind's own; make.py stands her on her
wheels. Only her +x half is made, in H, and mirrored; what is not a pair is in W."""
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'suisei'))
from shape import (PI, smooth, pchip, Soup, unit, soup_normals, grid, clip, tris, turned, tube, beam, ribbon, box, lathe, slab, foil)

A = np.array
def lin(a, b, n): return np.linspace(a, b, n+1)
def cosp(n): return (1-np.cos(np.linspace(0, PI, n+1)))/2
def fnorm(T): return np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0])
def facing(T, way):
    """A sheet turned, whole, to look `way`: a direction, or a function of each face's middle."""
    n = fnorm(T); w = way(T.mean(1)) if callable(way) else np.asarray(way, float); return T[:, ::-1] if np.sum(n*w) < 0 else T
def each(T, way):
    """The same a face at a time, for fans."""
    n = fnorm(T); w = way(T.mean(1)) if callable(way) else np.broadcast_to(np.asarray(way, float), n.shape); f = np.sum(n*w, 1) < 0; T = T.copy(); T[f] = T[f][:, ::-1]; return T
def away(c): c = np.asarray(c, float); return lambda m: m-c
def fan(c, ring): return A([[c, ring[i], ring[i+1]] for i in range(len(ring)-1)], float)
def sheet(G): return grid(np.asarray(G, float))[0]
def rot(axis, a):
    x, y, z = unit(np.asarray(axis, float)); c, s = math.cos(a), math.sin(a); k = 1-c
    return A([[c+x*x*k, x*y*k-z*s, x*z*k+y*s], [y*x*k+z*s, c+y*y*k, y*z*k-x*s], [z*x*k-y*s, z*y*k+x*s, c+z*z*k]])
def lerp(tab): t = A(sorted(tab), float); return lambda x: np.interp(x, t[:, 0], t[:, 1])
def table(tab, curved=False):
    if callable(tab): return tab
    if np.isscalar(tab): return lambda x: np.full(np.shape(x), float(tab))
    if curved: f = pchip(tab); return lambda x: f(x)[..., 0]
    return lerp(tab)

class Body:
    """Rounded sections along her: rows of (z, top, bottom, half breadth, height of the widest, n above, n below[, lean]);
    lean: how much narrower her sides are at the top than at the widest, a flying boat's."""
    def __init__(s, rows): s.lean = lerp([(r[0], r[6+1] if len(r) > 7 else 0) for r in rows]) if any(len(r) > 7 for r in rows) else None; rows = [r[:7] for r in rows]; s.f = pchip(rows); s.z = A(sorted(r[0] for r in rows)); s.lo, s.hi = s.z[0], s.z[-1]
    def at(s, z, q):
        """The point q round her: 0 her spine, 1 her widest, 2 her keel."""
        z, q = np.broadcast_arrays(np.asarray(z, float), np.asarray(q, float)); t, b, w, m, nu, nl = np.moveaxis(s.f(z), -1, 0)
        lo = q > 1; a = np.where(lo, q-1, q)*PI/2; n = np.where(lo, nl, nu); sn, c = np.sin(a), np.cos(a)
        x = w*np.where(lo, np.abs(c)**(2/n), np.abs(sn)**(2/n)); y = np.where(lo, m+(b-m)*np.abs(sn)**(2/n), m+(t-m)*np.abs(c)**(2/n))
        if s.lean: x = x*(1-s.lean(z)*np.clip((y-m)/(t-m), 0, 1))
        return np.stack([np.where((q <= 0) | (q >= 2), 0, x), y, z], -1)
    def side(s, z, y):
        t, b, w, m, nu, nl = np.moveaxis(s.f(np.asarray(z, float)), -1, 0); y = np.asarray(y, float)
        u = np.where(y > m, (y-m)/(t-m), (m-y)/(m-b)); n = np.where(y > m, nu, nl); return w*np.clip(1-np.clip(u, 0, 1)**n, 0, 1)**(1/n)*(1-s.lean(z)*np.where(y > m, np.clip(u, 0, 1), 0) if s.lean else 1)
    def top(s, z, x=0.):
        if s.lean and np.any(np.abs(x) > 1e-6):       # by halves, down from her widest
            z, x = np.broadcast_arrays(np.asarray(z, float), np.abs(np.asarray(x, float))); t, _, _, m, *_ = np.moveaxis(s.f(z), -1, 0); lo, hi = m.copy(), t.copy()
            for _ in range(26): c = (lo+hi)/2; f = s.side(z, c) > x; lo, hi = np.where(f, c, lo), np.where(f, hi, c)
            return lo
        t, b, w, m, nu, nl = np.moveaxis(s.f(np.asarray(z, float)), -1, 0); return m+(t-m)*np.clip(1-np.minimum(1, np.abs(x)/w)**nu, 0, 1)**(1/nu)
    def low(s, z, x=0.): t, b, w, m, nu, nl = np.moveaxis(s.f(np.asarray(z, float)), -1, 0); return m+(b-m)*np.clip(1-np.minimum(1, np.abs(x)/w)**nl, 0, 1)**(1/nl)
    def arc(s, z, q):
        """Metres round her from her widest line, down +."""
        z, q = np.broadcast_arrays(np.asarray(z, float), np.asarray(q, float)); out = np.zeros(z.shape); fine = np.linspace(0, 2, 241); memo = {}
        for i in np.ndindex(z.shape):
            k = round(float(z[i]), 4)
            if k not in memo: C = s.at(np.full(241, k), fine); memo[k] = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))])
            out[i] = np.interp(q[i], fine, memo[k])-memo[k][120]
        return out

class Surf:
    """A wing or a tailplane. le, te: z along x; y: height of its chord line at 0.3 chord; t: thickness over chord.
    round = (x where the tip starts, z of its end, power fore, power aft)."""
    def __init__(s, le, te, y, t, root, tip, clip=None, round=None, inc=0., wash=0., m=.02, curved=False, extra=()):
        s._le, s._te, s._y, s.t = table(le, curved), table(te, curved), table(y), table(t); s.root, s.tip, s.clip = root, tip, clip; s.rd = round; s.inc, s.wash, s.m = inc, wash, m; s.extra = extra
    def _r(s, f, x, p):
        x = np.asarray(x, float); l = f(x)
        if not s.rd: return l
        x0, zm = s.rd[:2]; u = np.clip((x-x0)/(s.tip+1e-4-x0), 0, 1); return zm+(l-zm)*np.sqrt(1-u**p)
    def le(s, x): return s._r(s._le, x, s.rd[2] if s.rd else 2)
    def te(s, x): return s._r(s._te, x, s.rd[3] if s.rd else 2)
    def ch(s, x): return np.maximum(s.le(x)-s.te(x), 1e-4)
    def y(s, x, c, side):
        x, c = np.asarray(x, float), np.asarray(c, float); ch = s.ch(x); yc, yt = foil(c, s.t(x), s.m, .3) if s.m else (0*c, foil(c, s.t(x), 0, .3)[1])
        return s._y(x)+ch*(yc+side*yt)+(.3-c)*ch*np.tan(np.radians(s.inc-s.wash*np.abs(x)))
    def at(s, x, z, side): return s.y(x, np.clip((s.le(x)-z)/s.ch(x), 0, 1), side)
    def pt(s, x, z, side, off=0.): return A([x, float(s.at(x, z, side))+off, z])
    def loop(s, x, n):
        """Trailing edge over the top to the leading edge and back beneath."""
        c = cosp(n); c = np.concatenate([c[::-1], c[1:]]); sd = np.concatenate([np.ones(n+1), -np.ones(n)]); return np.stack([np.full(2*n+1, float(x)), s.y(x, c, sd), s.le(x)-c*s.ch(x)], -1)
    def stations(s, hi):
        xs = [s.root, s.tip-.004]+([s.clip] if s.clip else [])+list(s.extra); x0 = s.rd[0] if s.rd else s.tip-.004; xs.append(x0)
        if s.rd: xs += list(x0+(s.tip-.004-x0)*np.sin(np.linspace(0, PI/2, 10 if hi else 5)))
        xs = sorted(set(np.round(xs, 4))); out = [xs[0]]; gap = .55 if hi else 2.2
        for x in xs[1:]:
            if x-out[-1] < .012 and x not in (s.clip, *s.extra): continue
            k = max(1, math.ceil((x-out[-1])/gap)); out += list(np.linspace(out[-1], x, k+1)[1:])
        return A(out)

class Fin:
    """An upright surface: le, te as z up y; top rounded; x0 where it stands."""
    def __init__(s, le, te, lo, hi, round, t=.09, x0=0.): s.s = Surf([(y, z) for y, z in le], [(y, z) for y, z in te], 0., t, lo, hi, round=round, m=0); s.lo, s.hi, s.x0 = lo, hi, x0
    def le(s, y): return s.s.le(np.clip(y, s.lo, s.hi))
    def te(s, y): return s.s.te(np.clip(y, s.lo, s.hi))

class Under:
    """Her underside where a wheel's bay runs in from her wing beneath her body: whichever of the two is lower."""
    def __init__(s, W, B): s.W, s.B, s.clip = W, B, W.clip
    def pt(s, x, z, side, off=0.): a = float(s.W.at(max(x, .3), z, -1)); w = float(s.B.side(z, float(s.B.f(z)[3]))); b = float(s.B.low(z, x)) if x < w*.985 else 9.; return A([x, min(a, b)+off, z])
    def le(s, x): return s.W.le(x)
def folded(*turns):
    """Turns (axis, angle), the first made first, as one: its axis and angle."""
    M = np.eye(3)
    for ax, a in turns: M = rot(ax, a) @ M
    t = math.acos((np.trace(M)-1)/2); return tuple(float(v) for v in unit(A([M[2, 1]-M[1, 2], M[0, 2]-M[2, 0], M[1, 0]-M[0, 1]]))), t
def swung(hip, wheel, to):
    """The turn about `hip` that takes a wheel's middle toward `to`: its axis and angle."""
    a, b = unit(A(wheel, float)-A(hip, float)), unit(A(to, float)-A(hip, float)); n = np.cross(a, b); return tuple(float(v) for v in unit(n)), float(math.atan2(np.linalg.norm(n), a @ b))
