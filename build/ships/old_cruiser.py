"""What the Navy's old light cruisers of 1918 to 1923 have in common, drawn once: the 14 cm single behind its shield, their tall round
funnels, the fan trunks with louvred heads that stood in a row down their middles, tripod masts with lamp and control tops, the
fittings along their sides and forecastles. Off pictures of detailed models of the Kitakami, the Tenryū's sister Tatsuta and the
Yūbari and photographs of the ships. Metres: x to port, z ahead, y over the waterline."""
import special as sp
from special import *
from ise import run_
from matsu import raft
from kriegsmarine import valve, hosecoil
from decks import Deck
from usn import chock, bitt
from parts import bilge_keel, rudder
from hullform import FT
from mutsu_bridge import table
from ijn import apron, rivets_, main_director


def single140(b, g):
    """The 14 cm/50 single in the shield these ships carried: broad, its front rounded and laid back, open behind; breech, tray and the layer's and trainer's seats within."""
    ty, tz = 1.62, .3; ft = .22
    b.lathe([(0, 0), (1.25, 0), (1.25, .08), (1.15, .13), (1.15, .2), (0, .2)], ax='y', seg=44, mat='grey'); b.bolts(24, 1.2, 0, .08, 0, r=.022); b.lathe([(.78, .2), (.66, .5), (.5, .98), (0, .98)], ax='y', seg=26, mat='grey'); b.prism(mirror([(1.05, -1.6), (1.28, -1.3), (1.28, .9), (.9, 1.15)]), ft-.05, ft, 'dark')
    o = lambda y: [(1.42-.05*(y > 2), -1.55+.25*(y < .5)), (1.44-.05*(y > 2), .1), (1.4-.06*(y > 2), .75-.2*max(0, y-1)), (1.18, 1.22-.42*max(0, y-.9)), (.8, 1.5-.52*max(0, y-.9)), (.36, 1.62-.55*max(0, y-.9))]
    ys = [ft+.02, .55, .9, 1.4, 1.9, 2.3, 2.52]
    for s in (1, -1):
        R = [[(s*x, y, z) for x, z in o(y)] for y in ys]; I = [[(s*(x-.035), y, z-.03) for x, z in o(y)] for y in ys]; fn.grid(b, R, 'grey', flip=s > 0); fn.grid(b, I, 'grey', flip=s < 0)
        b.tube([r[0] for r in R], .026, 5, 'grey'); b.tube([r[-1] for r in R], .026, 5, 'grey'); b.tube(R[0], .026, 5, 'grey'); b.tube(R[-1], .024, 5, 'grey'); [b.tube([r[k] for r in R], .012, 4, 'grey') for k in (1, 3)]
        X = 'x' if s > 0 else '-x'; rivets_(b, (s*1.445, .4, -.05), (s*1.4, 2.4, -.05), 12, X, .016); rivets_(b, (s*1.43, 2.44, -1.4), (s*1.41, 2.44, .0), 9, X, .016)
        b.push(T(s*1.02, 1.66, 1.05) @ RY(s*.78) @ RX(-.3)); b.box(.36, .3, .06, 0, 0, .04, .012, 'grey'); b.cube(.22, .15, .02, 0, 0, .08, 'black'); b.cube(.42, .03, .14, 0, .18, .08, 'grey'); b.pop()
        for k in range(6): v = .42+.32*k; b.tube([(s*1.41, v, -.55), (s*1.53, v, -.55), (s*1.53, v, -.86), (s*1.41, v, -.86)], .013, 4, 'rail')
        b.box(.28, .5, .36, s*.92, .95, .35, .025, 'grey'); b.handwheel(.18, s*.92, 1.05, .06, ax='z', mat='dark', knob=True); b.rod((s*.92, 1.05, .2), (s*.92, 1.05, .06), .018, 6, 'dark'); b.rod((s*.92, ft, -.38), (s*.92, .74, -.38), .035, 8, 'grey'); b.lathe([(0, 0), (.15, 0), (.18, .035), (0, .045)], s*.92, .74, -.38, 'y', 12, 'dark'); b.rod((s*.92, 1.3, .3), (s*.84, 1.66, .55), .02, 6, 'dark')
        b.side([(-.5, .78), (.72, .78), (.5, ty+.17), (.05, ty+.17)], .08, s*.36, mat='grey'); b.cyl(.15, .11, s*.42, ty, tz, 'x', 16, .012, 'grey'); b.tube([(s*1.2, ft, -1.5), (s*1.2, 1.15, -1.5), (s*.8, 1.15, -1.62), (s*.8, ft, -1.62)], .018, 5, 'rail')
    f = [(x, z) for x, z in o(2.52)]; f = f[::1]; q = [(-x, z) for x, z in f]+[(x, z) for x, z in f[::-1]]
    for d, up in ((0, 1), (-.035, 0)): V = [(x, 2.52+d+.1*max(0, (.6-z))/2.1, z) for x, z in q]; b.add(V, [tuple(range(len(V)))[::-1] if up else tuple(range(len(V)))], 'grey'); b.add(V, [tuple(range(len(V))) if up else tuple(range(len(V)))[::-1]], 'grey') if False else None
    b.tube([(-1.37, 2.62, -1.55), (1.37, 2.62, -1.55)], .03, 5, 'grey'); b.box(.5, .1, .46, -.72, 2.63, -.55, .02, 'grey'); b.lathe([(.12, 0), (.12, .16), (.2, .18), (.2, .27), (0, .31)], .72, 2.58, -.7, 'y', 14, 'grey'); [b.tube([(e*1.05, 2.56, -.1), (e*1.05, 2.72, -.1), (e*1.05, 2.72, -1.2), (e*1.05, 2.58, -1.2)], .014, 4, 'rail') for e in (-1, 1)]; b.box(.72, .42, .05, 0, ft+.34, 1.6, .01, 'grey')
    g.box(.5, .46, 1.35, 0, ty, tz-.25, .04, 'grey'); g.box(.46, .42, .42, 0, ty, tz-1.12, .03, 'dark'); g.lathe([(.09, 0), (.09, .03), (0, .03)], 0, ty, tz-1.34, '-z', 14, 'brass'); g.box(.12, .3, .12, .3, ty-.02, tz-1.16, .02, 'dark'); [g.cyl(.085, 1.7, s*.14, ty+.33, tz+.2, 'z', 14, .015, 'grey') for s in (-1, 1)]; g.box(.42, .06, .9, .0, ty-.3, tz-1.35, .015, 'grey'); apron(g, 0, .36, ty, tz, 1.25, -.5, 1.05)
    g.lathe([(.3, .72), (.32, .9), (.28, 1.02), (.295, 1.16), (.245, 1.28), (.25, 1.4), (.2, 1.52), (.2, 1.6), (0, 1.6)], 0, ty, tz, 'z', 20, 'canvas'); g.lathe([(0, .7), (.18, .7), (.18, 1.9), (.162, 1.98), (.152, 2.7), (.13, 3.6), (.108, 4.5), (.105, 4.58), (.118, 4.66), (.118, 4.78), (.108, 4.82), (.0725, 4.82), (.07, 4.6), (.07, 4.0), (0, 4.0)], 0, ty, tz, 'z', 22, 'grey'); g.ring(.17, .014, 0, ty, tz+1.94, 'z', 20, 4, 'grey'); g.lathe([(.069, 4.1), (0, 4.11)], 0, ty, tz, 'z', 14, 'black')
    return ty, tz


KINDS = dict(sp.KINDS); KINDS['g140s'] = (single140, 1)


def tall_funnel(A, z, y0, y1, r=(1.9, 1.75), base=None, black=2.2, pipes=(), cowl=True, band=None):
    """A tall upright funnel, nearly round: its casing in strakes, a jacket at its foot, bands and stay plates, the cap's lip, the bars across its mouth, the rungs and the steam pipes with their clips."""
    fl, fw = r; N = 48; o = oval(fw, fl, N, .5); ring = lambda y, e=0.0: [(x+e*x/fw, y, z+q+e*q/fl) for x, q in o]
    jy = y0+(base or 2.2); A.loft([ring(y0-.05, .32), ring(jy-.35, .3), ring(jy-.05, .1), ring(jy, .0), ring(y1-black)], 'grey', caps=False); A.loft([ring(y1-black, .012), ring(y1-.35, .012), ring(y1-.28, .09), ring(y1-.04, .1), ring(y1, .06), ring(y1, -.05), ring(y1-.9, -.07)], 'black', caps=False); A.prism([(p[0], p[2]) for p in ring(y1-.92, -.06)], y1-.94, y1-.92, 'black')
    [A.tube(ring(v, .008), .018, 4, 'grey', closed=True) for v in run_(jy+1.0, y1-black-.3, 1.25)]; A.tube(ring(y1-black, .02), .035, 5, 'grey', closed=True); A.tube(ring(y0+.03, .34), .04, 5, 'grey', closed=True); [A.beam(ring(jy+.05, .005)[i], ring(y1-black-.1, .005)[i], .05, .012, 'grey') for i in range(1, N, 6)]
    if band: A.loft([ring(band-.12, .012), ring(band-.1, .06), ring(band+.1, .06), ring(band+.12, .012)], 'grey', caps=False); [A.box(.16, .2, .1, *ring(band, .09)[i], .01, 'grey') for i in range(0, N, 8)]
    for e in [lerp(-.8, .8, i/5) for i in range(6)]: w = fw*max(0, 1-abs(e)**2.4)**(1/2.4)*.96; A.beam((-w, y1-.12, z+e*fl), (w, y1-.12, z+e*fl), .035, .1, 'black')
    A.beam((0, y1-.12, z-fl*.96), (0, y1-.12, z+fl*.96), .035, .1, 'black'); [A.tube([ring(y1, 0)[i], tuple(c+d for c, d in zip(ring(y1, 0)[i], (0, .55, 0))), (ring(y1, 0)[i][0]*.35, y1+.75, z+(ring(y1, 0)[i][2]-z)*.35)], .025, 5, 'dark') for i in range(0, N, 8)]
    for t, rr, a, b, mat in pipes:                                                       # the steam pipes: bearing round her, radius, from, to
        i = min(range(N), key=lambda i: abs((math.atan2(o[i][0]/fw, o[i][1]/fl)-t+pi) % (2*pi)-pi)); P_ = lambda v: tuple(c+d*(rr+.36) for c, d in zip(ring(v)[i], (math.sin(t), 0, math.cos(t)))); A.tube([P_(a), P_((a+b)/2), P_(b)], rr, 9, 'grey'); A.ring(rr+.014, .024, *P_(b), 'y', 10, 4, mat)
        for v in run_(a+1.2, b-.3, 2.1): p, q = P_(v), ring(v)[i]; A.beam(p, q, .06, .05, 'grey'); A.box(rr*2+.1, .06, rr*2+.1, *p, .01, 'grey', RY(t))
    for s in (1, -1):
        v = y0+.6
        while v < y1-.5: e = .34 if v < jy-.3 else .02; a = ring(v, e)[0 if s > 0 else N//2]; A.tube([(a[0], v, a[2]-.18), (a[0]+s*.13, v, a[2]-.18), (a[0]+s*.13, v, a[2]+.18), (a[0], v, a[2]+.18)], .014, 4, 'rail'); v += .36
    return ring


def fan_trunk(A, z, o, y0, y1, heads=(), top=None, doorway=True, every=.9):
    """A fan room's trunk: walls strapped and riveted, ports, a door; `heads`, louvred mushroom heads on its roof (z, half width, half length, height)."""
    walled(A, o, y0, y1, ((y1-.75, (.8,)),) if y1-(y0(1, z) if callable(y0) else y0) > 1.6 else (), (1.5,) if doorway else (), every=every)
    for x, zz, w, l, h in heads: louvred_head(A, x, y1, zz, w, l, h)


def louvred_head(A, x, y, z, w, l, h, n=4):
    """A ventilator's head of slats: plates one over another on corner posts, a dark core behind them, a lid."""
    A.box(w*1.62, h, l*1.62, x, y+h/2, z, .02, 'black')
    for i in range(n):
        v = y+h*(i+.15)/n; V = [(x+a*w*k, v+d, z+b*l*k) for k, d in ((1.0, 0), (.8, h/n*.55)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; F = [(j, 4+j, 4+(j+1) % 4, (j+1) % 4) for j in range(4)]; A.add(V, F+[f[::-1] for f in F], 'grey'); A.tube(V[:4], .014, 4, 'grey', closed=True)
    A.box(w*2.04, .06, l*2.04, x, y+h+.02, z, .012, 'grey'); [A.rod((x+a*w*.92, y, z+b*l*.92), (x+a*w*.92, y+h, z+b*l*.92), .025, 5, 'grey') for a in (-1, 1) for b in (-1, 1)]


def top_(A, at, y, o, ribs=8, h=1.05, solid=True, foot=1.5):
    """A platform round a mast: `o` its half outline about the mast, plate under it on webs drawn in to the mast, a screen or rails round it."""
    c = at(y); q = [(x, c+z) for x, z in o]; f = mirror(q); A.prism(f, y-.09, y-.002, 'grey', top=False); A.prism(f, y-.002, y, 'deck', bottom=False); A.tube([(a, y-.05, b) for a, b in f], .04, 6, 'grey', closed=True)
    screen(A, f, y-.07, y+h, .7, closed=True) if solid else lines_on(A, f+[f[0]], y, h=.95, wires=3, every=.7)
    L_ = Line(f+[f[0]])
    for i in range(ribs):
        a, b = L_.at(L_.L*(i+.5)/ribs); m = at(y-foot); d = math.hypot(a, b-m) or 1; e = .24/d; A.add([(a*e, y-.09, m+(b-m)*e), (a*.96, y-.09, m+(b-m)*.96), (a*.96, y-.2, m+(b-m)*.96), (a*e, y-foot, m+(b-m)*e)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); A.rod((a*.96, y-.2, m+(b-m)*.96), (a*e, y-foot, m+(b-m)*e), .022, 5, 'grey')
    return f


def davits(A, xs, z, L, y, xb, vb, h=3.2, span=.36):
    """A pair of radial davits: heels, the bow of the arm, blocks and falls down to a boat at xb, griped between them."""
    s = 1 if xs > 0 else -1
    for e in (-span*L, span*L):
        q = [(xs, y, z+e), (xs, y+h*.62, z+e), (xs+s*.08, y+h*.85, z+e), (xs+(xb-xs)*.45, y+h, z+e), (xb, y+h*.985, z+e)]; A.tube(q, .085, 10, 'grey'); A.lathe([(.22, 0), (.22, .06), (.14, .2), (.13, .75), (0, .75)], xs, y, z+e, 'y', 14, 'grey'); fn.block(A, xb, y+h*.985-.16, z+e, .1); [A.rod((xb+k, y+h*.985-.3, z+e), (xb+k, vb+1.0, z+e*.95), .011, 4, 'rail') for k in (-.05, .05)]; fn.block(A, xb, vb+1.05, z+e*.95, .09)
    A.rod((xs, y+h*.8, z-span*L), (xs, y+h*.8, z+span*L), .012, 4, 'rail'); [A.rod((xs, y+h*.8, z+q*span*L), (xs-s*.3, y+.05, z+q*(span*L+2.0)), .011, 4, 'rail') for q in (-1, 1)]


def torpedo_rails(A, pts, y, gauge=.42):
    """A railway for torpedoes let into her deck: two rails and their sleepers along `pts`."""
    from mutsu_bridge import Line as L2
    M = L2(pts); n = max(2, round(M.L/1.1))
    for d in (-gauge/2, gauge/2): A.tube([(p[0], (y(abs(p[0]), p[1]) if callable(y) else y)+.035, p[1]) for p in outset(pts, d)], .03, 4, 'dark')
    for i in range(n+1):
        x, z = M.at(M.L*i/n); a, b = M.at(max(0, M.L*i/n-.2)), M.at(min(M.L, M.L*i/n+.2)); t = math.atan2(b[0]-a[0], b[1]-a[1]); A.box(gauge+.2, .03, .09, x, (y(abs(x), z) if callable(y) else y)+.02, z, .005, 'dark', RY(t))


class Dress:
    """The fittings along an old cruiser's sides and forecastle, off her lines: deck edges, strakes, butts, scuttles, waste pipes, anchors, cable and capstans, bitts, fairleads, lifelines."""
    def __init__(s, L, brk_z, z1, z0): s.L, s.K = L, Deck(L, None); s.U, s.ME = s.K.MD, s.K.ME; s.FC, s.MY = L.upper_y, L.main_y; s.ZB, s.Z1, s.Z0 = brk_z, z1, z0
    def strake(s, F, q, z0, z1, v, r=.04, n=50, out=0.0, mat='grey'): F.tube([(q*(s.L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], r, 5, mat)
    def scuttle(s, F, q, z, v, r=.15):
        x = s.L.half(z, v); a = math.atan2(s.L.half(z-.4, v)-s.L.half(z+.4, v), .8); e = math.atan2(s.L.half(z, v+.25)-s.L.half(z, v-.25), .5)
        with F.at(T(q*x, v, z) @ RY(q*(pi/2-a)) @ RX(e)): F.port(0, 0, 0, 'z+', r)
    def sides(s, out, name, upper, lower, aft, cable=True, wastes=(), ladders=(), skip=lambda z: False, plates=3.6):
        F = P(name); out.append(F); FC, MY, ZB, L = s.FC, s.MY, s.ZB, s.L
        for q in (1, -1):
            F.tube([(q*(s.ME(z)+.012), FC(z)+.012, z) for z in [lerp(ZB, s.Z1-.4, i/60) for i in range(61)]], .05, 6, 'grey'); F.tube([(q*(s.ME(z)+.012), MY(z)+.012, z) for z in [lerp(s.Z0+.6, ZB-.02, i/110) for i in range(111)]], .05, 6, 'grey'); s.strake(F, q, ZB, s.Z1-1.6, lambda z: FC(z)-.75, .035, 50); s.strake(F, q, ZB, s.Z1-5, lambda z: lerp(MY(z), FC(z), .02), .04, 50); s.strake(F, q, s.Z0+3, s.Z1-6, lambda z: 1.35+max(0, z-30)*.02, .022, 90)
            for i in range(int((s.Z1-s.Z0-8)/plates)): z = s.Z0+4+plates*i; t = MY(z) if z < ZB else FC(z); F.tube([(q*(L.half(z, v)+.003), v, z) for v in [lerp(.12, t-.05, k/8) for k in range(9)]], .015, 5, 'grey')
            for (z0, z1, st, dv, om) in upper: [s.scuttle(F, q, z, FC(z)-dv) for i, z in enumerate(run_(z0, z1, st)) if i % om != om-1]
            for (z0, z1, st, dv, om) in aft: [s.scuttle(F, q, z, MY(z)-dv) for i, z in enumerate(run_(z0, z1, st)) if i % om != om-1 and not skip(z)]
            for z in wastes: t = FC(z) if z > ZB else MY(z); F.tube([(q*(L.half(z, t-.5)-.04), t-.5, z)]+[(q*(L.half(z, v)+.05), v, z) for v in [lerp(t-.58, .9, k/6) for k in range(7)]], .042, 6, 'grey')
            for z in ladders:
                v = .8; h1 = (FC(z) if z > ZB else MY(z))-.25
                while v < h1: x = L.half(z, v); F.tube([(q*(x-.02), v, z-.18), (q*(x+.1), v, z-.18), (q*(x+.1), v, z+.18), (q*(x-.02), v, z+.18)], .013, 4, 'rail'); v += .34
            if cable:
                for e in (0, .08, .16): s.strake(F, q, s.Z0+4, ZB-.5, lambda z, e=e: MY(z)-.45-e, .024, 90, .02); s.strake(F, q, ZB+.5, s.Z1-9, lambda z, e=e: FC(z)-1.75-e, .024, 50, .02); F.tube([(q*(L.half(z, v)+.03), v, z) for z, v in [(lerp(ZB-.5, ZB+.5, i/4), lerp(MY(ZB-.5)-.45-e, FC(ZB+.5)-1.75-e, i/4)) for i in range(5)]], .024, 5, 'grey')
        return F
    def head(s, out, z_a, v_a, zc, name='Forecastle', chain=None, size=.8, y1=2.2):
        """Her anchors, cable, capstans and the gear round them: hawse at z_a, v_a; the capstans at zc."""
        import yukikaze as yk
        F = P(name); out.append(F); U = s.U; old = yk.L; yk.L = s.L
        for q in (1, -1):
            yk.one_anchor(F, q, z_a, v_a, size); zh, xh, xc = z_a-.4, q*max(.7, s.ME(z_a-.4)-1.15), q*1.05; n = 16; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+.7, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.1, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.36, zc+.4)], .06); F.lathe([(.44, 0), (.44, .12), (.3, .2), (.2, .2), (.2, .02), (0, .02)], xh, U(xh, zh), zh+.05, 'y', 20, 'grey')
            for t in (.3, .62): x, z = f(t); F.box(.38, .24, .7, x, U(x, z)+.13, z, .03, 'grey'); F.beam((x, U(x, z)+.22, z), (x, U(x, z)+.5, z-.3), .06, .06, 'dark')
            x, z = xc, zc; v = U(x, z); F.lathe([(.72, -.03), (.72, .07), (.56, .12), (.44, .24), (.35, .36), (.33, .72), (.38, .9), (.5, .98), (.5, 1.08), (.38, 1.16), (0, 1.18)], x, v, z, 'y', 30, 'grey'); [F.beam((x+.345*math.cos(a), v+.34, z+.345*math.sin(a)), (x+.4*math.cos(a), v+.88, z+.4*math.sin(a)), .06, .06, 'grey') for a in [2*pi*i/8 for i in range(8)]]
            F.lathe([(.09, 0), (.07, .6), (0, .61)], x+q*.95, U(x, z-1.2), z-1.1, 'y', 10, 'grey'); F.handwheel(.2, x+q*.95, U(x, z-1.2)+.66, z-1.1, ax='y', mat='dark', knob=False)
        yk.L = old; return F
    def deck_gear(s, F, chocks=(), bitts=(), vents=(), hatches=(), reels=(), boxes=()):
        U, ME = s.U, s.ME
        for q in (1, -1):
            for z in chocks: a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(F, q*(ME(z)-.2), U(ME(z)-.2, z), z, -q*a, .9, .36)
            for z in bitts: a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(F, q*(ME(z)-.8), U(ME(z)-.8, z), z, -q*a, .15, .54, .74)
            for x, z, r, h in vents: mushroom(F, q*x, U(x, z), z, r, h)
            for x, z, a in reels: hosereel(F, q*x, U(x, z), z, q*a, .36, .56)
            for x, z, w, d, h in boxes: F.locker(q*x, U(x, z)-.01, z, w, d, h, q*pi/2, 'grey')
        for x, z, w, l in hatches: us.hatch(F, x, U(abs(x), z), z, w, l)
    def rails(s, F, spans, h=1.0, every=1.7):
        for z0, z1 in spans: n = max(2, round(abs(z0-z1)/4)); zz = [lerp(z0, z1, i/n) for i in range(n+1)]; [lines_on(F, [(q*(s.ME(z)-.12), z) for z in zz], lambda x, z: s.U(abs(x), z)-.01, every=every, h=h) for q in (1, -1)]
    def battens(s, F, spans, step=1.85):
        """The brass strips her linoleum is held down with."""
        for z0, z1 in spans:
            for z in run_(z0, z1, step): w = s.ME(z)-.25; F.tube([(x, s.U(abs(x), z)+.004, z) for x in [lerp(-w, w, k/8) for k in range(9)]], .014, 4, 'brass')
            for q in (1, -1): F.tube([(q*(s.ME(z)-.25), s.U(s.ME(z)-.25, z)+.004, z) for z in [lerp(z0, z1, i/30) for i in range(31)]], .014, 4, 'brass')
    def ends(s, F, zj, ze, h=4.2):
        """Her jackstaff and her ensign staff."""
        for z, d in ((zj, 1), (ze, -1)): v = s.U(0, z); F.tube([(.24, v, z), (.24, v+h, z+d*h*.16)], .04, 8, 'grey'); F.lathe([(.08, 0), (.08, .06), (0, .11)], .24, v+h, z+d*h*.16, 'y', 10, 'grey'); [F.rod((.24+q*.5, v, z-d*.9), (.24, v+h*.55, z+d*h*.09), .022, 5, 'grey') for q in (-1, 1)]



def tubes3o(b, g):
    """The old open triple bank of 53 cm tubes: three long tubes side by side on saddles over a turntable, bands and rivets round them, breech doors, the air flasks, the layer's seat and sight between."""
    h, d, r = 1.05, .8, .31
    b.lathe([(0, 0), (1.18, 0), (1.18, .08), (1.05, .14), (1.05, .3), (1.12, .34), (1.12, .44), (0, .44)], ax='y', seg=44, mat='grey'); b.bolts(26, 1.12, 0, .08, 0, r=.022); [b.beam((q*.75, .5, -2.3), (q*.75, .5, 2.2), .12, .16, 'grey') for q in (-1, 1)]
    for z in (-2.2, -.9, .7, 2.1): b.front([(-1.18, h-.06), (-1.1, .5), (1.1, .5), (1.18, h-.06)], .1, z, mat='grey'); b.front([(-1.18, h+.1), (-1.18, h-.06), (1.18, h-.06), (1.18, h+.1)], .08, z, mat='grey')
    for i in range(3):
        x = (i-1)*d; b.lathe([(0, -3.6), (.14, -3.59), (.26, -3.5), (.33, -3.42), (.335, -3.24), (r, -3.22), (r, -2.5), (.325, -2.48), (.325, -2.38), (r, -2.36), (r, -.4), (.325, -.38), (.325, -.28), (r, -.26), (r, 1.4), (.325, 1.42), (.325, 1.52), (r, 1.54), (r, 2.9), (.33, 2.92), (.33, 3.02), (.285, 3.02), (.28, 2.2), (0, 2.2)], x, h, 0, 'z', 20, 'grey'); b.lathe([(.275, 2.4), (0, 2.42)], x, h, 0, 'z', 16, 'black')
        b.tube([(x+.265*math.cos(a), h+.265*math.sin(a), 3.0+.55*max(0, math.sin(a))**.7) for a in [pi*k/12 for k in range(13)]], .02, 5, 'grey'); V = [(x+.28*math.cos(a), h+.28*math.sin(a), z) for a in [pi*k/10 for k in range(11)] for z in (3.0, 3.0+.55*max(0, math.sin(a))**.7)]; b.add(V, [f for k in range(10) for f in ((2*k, 2*k+1, 2*k+3, 2*k+2), (2*k+2, 2*k+3, 2*k+1, 2*k))], 'grey')
        b.lathe([(0, -1.9), (.09, -1.87), (.12, -1.8), (.12, -.75), (.09, -.68), (0, -.66)], x, h+.42, 0, 'z', 14, 'grey'); b.tube([(x, h+.42, -1.88), (x, h+.42, -2.3), (x, h+.32, -2.6), (x, h+.3, -3.1)], .025, 6, 'dark'); [b.box(.1, .12, .09, x, h+.33, z, .015, 'grey') for z in (-1.6, -.95)]; b.handwheel(.13, x, h, -3.64, ax='z', mat='dark', knob=False); [b.cube(.05, .05, .11, x+.33*math.cos(a), h+.33*math.sin(a), -3.33, 'dark') for a in [2*pi*k/6+.3 for k in range(6)]]
    b.lathe([(.1, 0), (.1, .5), (.16, .54), (.16, .62), (0, .64)], .4, h+.2, .35, 'y', 14, 'grey'); b.tube([(-.2, h+.95, .35), (1.0, h+.95, .35)], .035, 7, 'dark'); b.box(.2, .16, .3, .4, h+.92, .35, .02, 'grey'); b.lathe([(0, 0), (.17, 0), (.2, .04), (0, .05)], .4, h+.42, -.35, 'y', 14, 'dark'); b.rod((.4, h+.3, -.35), (.4, h+.43, -.35), .03, 6, 'grey'); b.handwheel(.19, .4, h+.6, .12, ax='z', mat='dark', knob=True); b.tube([(-1.2, h-.1, -1.0), (-1.45, h-.1, -1.0), (-1.45, h-.1, .9), (-1.2, h-.1, .9)], .02, 5, 'rail')
    return h, 0.0


KINDS['tt3o'] = (tubes3o, 3)


def mats(A, pts, y0, h=1.05, r=.085, closed=False):
    """Splinter mats: hammocks rolled up tight and lashed upright side by side along a rail."""
    M = Line(pts+([pts[0]] if closed else [])); n = round(M.L/(r*2.05))
    for i in range(n):
        x, z = M.at(M.L*(i+.5)/n); k = 1+.05*math.sin(i*2.7); A.lathe([(0, 0), (r*.75, .015), (r*k, .07), (r*.98, h*.24), (r*.86, h*.26), (r*.99, h*.28), (r*k, h*.5), (r*.99, h*.72), (r*.86, h*.74), (r*.98, h*.76), (r*k, h*.94), (r*.7, h*1.0), (0, h*1.01)], x, y0+.02*math.sin(i*1.9), z, 'y', 9, 'canvas')
    for v in (.26, .74): A.tube([(x, y0+h*v, z) for x, z in outset(pts, r*.6, closed)], .016, 4, 'dark', closed=closed)
    A.tube([(x, y0+h*.62, z) for x, z in outset(pts, -r*1.1, closed)], .025, 5, 'rail', closed=closed)
