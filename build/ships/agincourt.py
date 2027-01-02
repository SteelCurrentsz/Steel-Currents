"""(Remodeled) HMS Agincourt as she lay at Jutland: fourteen 12-inch in seven twins on her centreline, twenty 6-inch (fourteen in ports
along her upper deck, a pair in each superstructure, a pair behind shields abreast her bridge), ten 3-inch, three submerged tubes.
Off the Office of Naval Intelligence's side view and plan of her, photographs of her at sea and from her own decks, and pictures of
older models of her turned round and set beside them. Metres: z from the middle of her length, `h` heights over her keel."""
from common import *
import agincourt_lines as ln
from agincourt_lines import L, STATIONS, STERN, DR, f as FR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import random
from metre_lines import FT
import royalnavy as rn
import bismarck as bk
import agincourt_up as up
from bismarck import fit, footband, knees, shield
from kgv import starfish, ladder, both
from ironduke import bitts_, fairlead_, semaphore, lamp24, binnacle, winch, trunk_v, skylight, strips

K_ = Deck(L, .012); MD, ME = K_.MD, K_.ME
Y = lambda h: h-DR
qd = MD

# ---- the edge of her forecastle deck: in from her side abreast the bridge, then out to it, then in to her after superstructure ------------
_F = table([(-23.0, 7.65), (-10.6, 13.3), (-10.0, 13.32), (3, 13.36), (18, 13.15), (29, 12.45), (33, 12.05), (36, 11.55), (40, 10.8), (44.6, 9.65), (47.2, 9.1), (50, 8.98), (58, 8.98), (62, 8.84), (67, 8.5), (70, 8.2), (76, 7.4), (82, 6.4), (87, 5.3), (91, 4.12), (95, 2.72), (98, 1.45), (99.6, .62), (100.45, .16)])
FE = lambda z: _F(z)
_fh = table([(-23, 15.85), (60, 15.95), (80, 16.1), (100.5, 16.4)])
FH = lambda z: Y(_fh(z))
def fc(x, z): w = max(FE(z), .3); return FH(z)+.012*w*max(0, 1-(x/w)**2)
def on(x, z): return fc(x, z) if z > -23.02 and abs(x) <= FE(z)+.02 else qd(x, z)
bk.on = on
SEA = type('Sea', (), {'fc': staticmethod(fc), 'qd': staticmethod(qd), 'on': staticmethod(on)}); up.SEA = SEA
S1, S2, AR = up.S1, up.S2, up.AR                                                            # her two shelter decks, the roof of her after superstructure; the rest of her levels in agincourt_up.py


def pivot6(b, g):
    """The 6-inch on its pedestal behind a shield, as the pair abreast her bridge stand."""
    ty, tz, L_ = 1.3, .1, 5.5
    b.lathe([(0, 0), (.74, 0), (.74, .06), (.6, .1), (.42, .5), (.44, .72), (.52, .8), (0, .8)], ax='y', seg=32, mat='grey'); b.bolts(16, .67, 0, .06, 0, r=.022)
    # the shield: round-nosed in plan, its roof turned over, open behind; a stiffening round its edge
    n = 20; A = [lerp(-pi/2, pi/2, i/n) for i in range(n+1)]; ring = lambda w, d, y, zb: [(-w, y, zb)]+[(w*math.sin(a), y, .15+d*max(0, math.cos(a))**.8) for a in A]+[(w, y, zb)]
    R = [ring(1.12, 1.25, .42, -.75), ring(1.16, 1.3, .9, -.95), ring(1.14, 1.24, 1.55, -1.05), ring(1.02, 1.05, 1.98, -1.1), ring(.78, .78, 2.16, -1.12), ring(.3, .3, 2.22, -1.12)]
    b.loft([r+[(x*.95, y-.02, z*.95-.0) for x, y, z in r[::-1]] for r in R], 'grey'); b.tube(R[0], .03, 5, 'grey')
    for q in (1, -1):
        b.tube([(q*abs(r[0][0]), r[0][1], r[0][2]) for r in R], .03, 5, 'grey'); b.push(T(q*.62, 1.62, 1.18) @ RY(q*.5) @ RX(-.14)); b.box(.34, .2, .06, 0, 0, 0, .02, 'grey'); b.cube(.22, .1, .02, 0, 0, .035, 'black'); b.box(.4, .035, .13, 0, .13, .05, .01, 'grey'); b.pop()
        b.beam((q*.32, .72, 0), (q*.32, ty+.12, 0), .1, .36, 'grey'); b.box(.18, .42, .42, q*.55, 1.1, -.1, .03, 'grey'); b.handwheel(.17, q*.74, 1.12, -.1, ax='x', mat='dark', knob=False); b.rod((q*.3, .5, -.2), (q*.8, .55, -.7), .035, 7, 'grey'); b.box(.32, .06, .32, q*.82, .62, -.72, .02, 'canvas')
        for k in range(6): b.bolt(q*1.17, .62+.22*k, -.6, .022, ax='x' if q > 0 else '-x', mat='grey'); 
        b.beam((q*1.08, .6, -.7), (q*.5, .72, -.1), .05, .07, 'grey')
    o = [(.3*math.cos(t), ty+.36*math.sin(t), 1.46-.1*math.cos(t)**2) for t in [2*pi*i/24 for i in range(24)]]; b.add(o, [tuple(range(24))], 'dark'); b.tube(o, .03, 5, 'grey', closed=True)
    g.cyl(.3, .9, 0, ty, tz-.05, 'z', 26, .03, 'grey'); g.box(.46, .48, .46, 0, ty, -.76, .05, 'grey'); g.box(.32, .32, .12, 0, ty, -1.05, .03, 'dark'); g.cyl(.07, 1.1, 0, ty+.27, .1, 'z', 14, .012, 'grey'); boot(g, 0, ty, 1.3, 1.85, .2, [(0, .26, .3, .3), (.4, .24, .27, .27), (1, .205, .205, .205)], beads=(.35, .7))
    barrel(g, 0, ty, tz, [(.2, .3), (.2, 1.9), (.18, 1.96), (.165, 3.1), (.14, 3.16), (.1, L_-.35)], .076, L_, 26); [g.ring(r_, .01, 0, ty, tz+v, 'z', 22, 4, 'grey') for v, r_ in ((1.93, .2), (3.13, .166))]
    slate(b, g); return ty, tz


def bl6d(b, g):
    """The same gun in her ports, behind the round shield that turns with it: bl6c's, the barrel this ship's longer one."""
    return rn.bl6c(b, g)


def qf3o(b, g):
    """The 3-inch of her open bays: a slim pedestal, the gun on it, no shield."""
    ty, tz, L_ = 1.08, .05, 3.55; b.lathe([(0, 0), (.5, 0), (.5, .05), (.4, .08), (.24, .4), (.22, .72), (.3, .8), (0, .8)], ax='y', seg=26, mat='grey'); b.bolts(12, .45, 0, .05, 0, r=.018)
    for q in (1, -1): b.beam((q*.19, .7, 0), (q*.19, ty+.08, 0), .07, .26, 'grey'); b.handwheel(.14, q*.42, .95, -.12, ax='x', mat='brass', knob=False); b.box(.12, .26, .28, q*.3, .95, -.1, .02, 'grey'); b.rod((q*.34, 1.2, .05), (q*.34, 1.2, .5), .035, 8, 'brass'); b.box(.1, .14, .2, q*.34, 1.24, -.05, .02, 'brass')
    b.box(.34, .05, .34, .0, .55, -.95, .015, 'canvas'); b.rod((0, .5, -.3), (0, .52, -.95), .035, 7, 'grey')
    g.lathe([(0, -.5), (.13, -.5), (.14, -.46), (.14, .6), (.12, .66), (0, .66)], 0, ty, tz, 'z', 20, 'grey'); g.box(.24, .26, .24, 0, ty, -.56, .03, 'grey'); g.box(.17, .17, .07, 0, ty, -.72, .02, 'dark'); g.cyl(.045, .8, 0, ty+.17, .08, 'z', 12, .01, 'grey')
    barrel(g, 0, ty, tz, [(.11, .5), (.108, 1.5), (.09, 1.56), (.06, L_-.3)], .038, L_, 20); slate(b, g); return ty, tz


KINDS = {k: (up.dark_(f), n) for k, (f, n) in {**rn.KINDS, 'bl6d': (bl6d, 1), 'bl6p': (pivot6, 1), 'qf3c': (qf3o, 1)}.items()}
TT = [('Sunday', 61.91, 16.42, 0), ('Monday', 50.96, 19.6, 0), ('Tuesday', 10.54, 16.35, 0), ('Wednesday', -5.19, 16.35, pi), ('Thursday', -47.29, 14.32, 0), ('Friday', -58.0, 17.6, pi), ('Saturday', -69.21, 14.35, pi)]
CS = [(9.42, 42.98, .05), (11.4, 29.56, .42), (12.26, 18.55, .52), (12.5, 6.37, .52), (12.5, -5.81, 2.6), (10.72, -14.38, 3.0), (5.93, -24.79, 3.0)]
PORT = [(z-2.15, z+2.15) for _, z, _ in CS[:6]]
SEATS = [('bl12e', n, 0, Y(h), z, r) for n, z, h, r in TT]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, z, r) in enumerate(CS): SEATS.append(('bl6d', f'Case_{s}{i+1}', sg*w, qd(w, z)+.02, z, sg*r))
    SEATS += [('bl6d', f'Fore_{s}', sg*5.85, fc(5.7, 45.0)+.02, 44.95, sg*.3), ('bl6p', f'Pivot_{s}', sg*10.0, fc(10.0, 37.4)+.03, 37.4, sg*.02), ('bl6d', f'After_{s}', sg*5.3, 7.97, -28.9, sg*2.85)]
    SEATS += [('qf3c', f'Three_{s}1', sg*6.55, up.FL3+.01, 32.0, sg*1.2), ('qf3c', f'Three_{s}2', sg*6.55, up.FL3+.01, 28.6, sg*.75), ('qf3c', f'Three_{s}3', sg*6.75, 10.03, -25.6, sg*1.45), ('qf3c', f'Three_{s}4', sg*5.1, 10.03, -29.3, sg*2.5), ('ha3', f'HA_{s}', sg*5.9, AR+.06, -26.3, sg*2.75)]
SEATS.sort(key=lambda s: (s[0] != 'bl12e', s[1] if s[0] != 'bl12e' else -s[4]))
SHEET = {'main': ['bl12e'], 'sec': ['bl6d', 'bl6p'], 'secpieces': {'bl6p': 'dp2'}, 'names': [t[0] for t in TT], 'on': {}, 'aa': [
    ('qf3c', '3"/45', 76, 3.0, 5500, 'aa3', (-.12, .52), ['Eight of her ten 3-inch in ports of her two superstructures, two a side in each: guns against torpedo boats.'], 'dp'),
    ('ha3', '3"/45 HA', 76, 3.0, 5500, 'aa', (-.087, 1.40), ['The other two on the roof of her after superstructure, on mountings that point at the sky.'], 'dp')]}
VIEWS = {'plan': ((-900, 14, 0), (0, 15, 0), 13.4), 'bow': ((82, 32, 164), (0, 8, 26), 32), 'quarter': ((-84, 36, -166), (0, 8, -28), 32), 'port': ((270, 18, 0), (0, 14, 0), 45), 'stbd': ((-270, 18, 0), (0, 14, 0), 45), 'top': ((0, 460, 0), (0, 0, .01), 27),
         'bridge': ((30, 30, 72), (0, 15, 34), 38), 'bridgeb': ((-34, 32, 4), (0, 16, 30), 40), 'nav': ((14, 26, 58), (0, 18, 36), 36), 'mid': ((40, 26, -20), (0, 9, 2), 46), 'after': ((34, 26, -62), (0, 11, -28), 40), 'afterf': ((-24, 24, 6), (0, 11, -22), 40), 'fore': ((26, 20, 104), (0, 6, 74), 44),
         'stern': ((22, 12, -128), (0, 4, -92), 40), 'under': ((34, -10, -118), (0, -4, -80), 34), 'case': ((38, 12, 62), (9, 6, 32), 36), 'nose': ((5, 9, 116), (0, 6.4, 99), 18), 'tops': ((22, 42, 60), (0, 34, 34), 34), 'atop': ((22, 42, -52), (0, 32, -28), 34)}
LAMPS = []                                               # her searchlights' seats, filled as she is drawn: (x, y, z, which way)


def build():
    LAMPS.clear(); out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.012, paint=lambda z: 'wood'); H.crease = 40; out.append(H)
    underwater(out); foreside(out); battery(out); sides(out); up.foredeck(out, FE, strips); up.quarter(out, ME); barbettes(out)
    up.forward(out, holed); up.trestles(out); up.conning(out); up.bridges(out); up.foremast(out, LAMPS); up.funnels(out); up.flying(out); up.derrick(out, LAMPS); up.after(out, holed, LAMPS); up.mainmast(out, LAMPS); up.sternwalk(out, L.half, ME); rigging(out)
    LAMPS.extend([(sg*3.95, up.S2+.1, 37.25, sg) for sg in (1, -1)]+[(sg*2.35, up.UPD+.1, 35.65, sg) for sg in (1, -1)])
    return out, stand(out, SEATS, KINDS, crease_by={'bl12e': 28, 'bl6d': 30, 'bl6p': 34, 'qf3c': 30, 'ha3': 32})


def holed(p, a, b, y0, y1, holes, sg=(1, -1), deep=.22, mat='grey', back=1.7):
    """A wall between two port points, aft to forward, with ports cut in it: holes [(from, to, sill, head)], metres along it and heights.
    Each is framed, cheeked, and closed off behind by a dark screen."""
    l = math.dist(a, b); w = math.atan2(b[1]-a[1], -(b[0]-a[0])); nx, nz = math.sin(w), math.cos(w); f0, f1 = [q if callable(q) else (lambda x, z, q=q: q) for q in (y0, y1)]
    at = lambda u, v, d=0.0: (lerp(a[0], b[0], u/l)-nx*d, v, lerp(a[1], b[1], u/l)-nz*d); foot = lambda u: f0(*at(u, 0)[::2]); head = lambda u: f1(*at(u, 0)[::2])
    def quad(s, q, m=mat, two=False): V = [(s*x, y, z) for x, y, z in q]; n = Vector(V[1])-Vector(V[0]); n = n.cross(Vector(V[2])-Vector(V[0])); good = n.x*s*nx+n.z*nz > 0; p.add(V, [(0, 1, 2, 3)[::1 if good else -1]]+([(0, 1, 2, 3)[::-1 if good else 1]] if two else []), m)
    for s in sg:
        e = 0
        for u0, u1, v0, v1 in sorted(holes)+[(l, l, 0, 0)]:
            if u0 > e+1e-3: k = max(1, round((u0-e)/1.6)); [quad(s, [at(lerp(e, u0, i/k), foot(lerp(e, u0, i/k))), at(lerp(e, u0, (i+1)/k), foot(lerp(e, u0, (i+1)/k))), at(lerp(e, u0, (i+1)/k), head(lerp(e, u0, (i+1)/k))), at(lerp(e, u0, i/k), head(lerp(e, u0, i/k)))]) for i in range(k)]
            if u1 <= u0: break
            quad(s, [at(u0, foot(u0)), at(u1, foot(u1)), at(u1, v0), at(u0, v0)]); quad(s, [at(u0, v1), at(u1, v1), at(u1, head(u1)), at(u0, head(u0))]); e = u1
            c = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
            for (p0, q0), (p1, q1) in zip(c, c[1:]+c[:1]): V = [(s*x, y, z) for x, y, z in (at(p0, q0), at(p1, q1), at(p1, q1, deep), at(p0, q0, deep))]; p.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], mat)
            p.tube([(s*x, y, z) for x, y, z in [at(u, v, -.02) for u, v in c]], 1, mat='grey', closed=True, sq=(.13, .09)); quad(s, [at(u0-.6, v0-.6, back), at(u1+.6, v0-.6, back), at(u1+.6, v1+.4, back), at(u0-.6, v1+.4, back)], 'black')
            for u in (u0+.32, u1-.32):                                   # the lids' leaves, folded up under the head of the port
                x, y, z = at(u, v1-.05, .12); p.push(T(s*x, y, z) @ RY(s*w) @ RX(1.42)); p.box(.5, .05, .7, 0, 0, -.1, .015, 'grey'); p.pop()
    return at


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); F_ = lambda z: FR(z); k = 1/FT
    K_.screws(K, [(5.1*k, F_(-55.5), 2.5*k, 6.1*k, F_(-76.75), 2.35*k, ((F_(-76.0), 3.9*k, 6.6*k),), 15.0), (2.1*k, F_(-68), 2.6*k, 2.95*k, F_(-86.44), 2.3*k, ((F_(-85.7), .5*k, 3.6*k),), 12.0)])
    # her deadwood: a thin blade under her cut-up, from her keel's end to the heel her rudder hangs on
    sk = [(-66, .06), (-80.6, .06), (-81.6, .5), (-83.4, 1.5), (-84.6, 1.75), (-87.6, 1.8)]; up = [(-87.6, 3.5), (-84, 2.7), (-80, 1.6), (-76, .8), (-72, .35), (-66, .12)]; o = [(z, Y(h)) for z, h in sk+up]; m = len(sk)
    for q in (1, -1): K.add([(q*(.03 if j < m else .34), y, z) for j, (z, y) in enumerate(o)], [tuple(range(len(o)))[::1 if q < 0 else -1]], 'hull')
    K.tube([(0, Y(h), z) for z, h in sk], .07, 8, 'hull')
    rudder(K, [(Y(.12), -88.5), (Y(3.4), -88.3), (Y(4.35), -89.2)], [(Y(.12), -96.4), (Y(3.0), -96.75), (Y(4.75), -96.6)], .78); K.lathe([(.46, Y(3.4)), (.46, Y(5.4))], 0, 0, -90.4, 'y', 22, 'hull'); K.box(.5, .5, 1.4, 0, Y(1.75), -88.3, .1, 'hull')
    bilge_keel(K, L, -44, 40, y=lambda z: Y(1.05)+.0004*abs(z)**2.0, d=.8)


# ---- the side of her forecastle, the ports of her battery in it --------------------------------------------------------------------------------
def fwall(F, z0, z1, lo, hi, sg, n=None):
    n = n or max(1, int(abs(z1-z0)/.9)); zz = [lerp(z0, z1, i/n) for i in range(n+1)]; V = []
    for z in zz:
        b = min(FE(z), ME(z)) if z > 60 else FE(z); u, v, y0, y1 = lo(z), hi(z), K_.L.sheer(z)-.03, FH(z)
        for y in (u, v): t = max(0, min(1, (y-y0)/(y1-y0))); q = z-(1-t)*.3*max(0, (z-93)/7.45); V.append((sg*lerp(min(FE(z), ME(min(q, 100.1))) if z > 60 else b, FE(z), t), y, q))      # her stem still rakes above her upper deck
    F_ = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)]; F.add(V, F_ if sg > 0 else [f[::-1] for f in F_], 'grey')


face = lambda z, y: lerp(min(FE(z), ME(z)) if z > 60 else FE(z), FE(z), max(0, min(1, (y-K_.L.sheer(z))/(FH(z)-K_.L.sheer(z)))))
yaw_ = lambda z: pi/2-math.atan2(FE(z-.3)-FE(z+.3), .6)                                       # the way her forecastle's side faces


def foreside(out):
    F = P('Forecastle_Side'); out.append(F); F.crease = 38; lo = lambda z: K_.L.sheer(z)-.03; hi = FH; s0, s1 = lambda z: Y(13.75), lambda z: Y(15.4)
    dz = [100.45, 100.1, 99.6, 99, 98, 96.6, 95, 93, 91, 87, 82, 76, 70, 67, 62, 58, 54, 50, 47.2, 44.6, 42, 40, 38, 36, 33, 29, 24, 18, 10, 3, -4, -10, -10.6, -13, -16, -19, -21, -23.0]
    strips(F, [z for z in dz if z >= 91][::-1], FE, fc, 'deck'); strips(F, [z for z in dz if z <= 91][::-1], FE, fc, 'wood')
    for sg in (1, -1):
        far = [z for z in dz if z >= 47.2]; [fwall(F, b, a, lo, hi, sg, 1 if b > 90 else None) for a, b in zip(far, far[1:])]; e = 47.2
        for a, b in PORT:
            if b < e: [fwall(F, c, d, lo, hi, sg) for d, c in ((e, max(b, -10.0)), (-10.0, -10.6), (-10.6, b)) if d > c+1e-6 and c >= b-1e-6]
            fwall(F, a, b, lo, s0, sg, 6); fwall(F, a, b, s1, hi, sg, 6); e = a
        fwall(F, -23.0, e, lo, hi, sg)
        zz = [z for z in dz if z > 47.2]+[lerp(47.2, -22.9, i/90) for i in range(91)]; F.tube([(sg*(FE(z)+.012), FH(z)+.01, z) for z in zz], .05, 6, 'grey'); F.tube([(sg*(FE(z)-.3), fc(FE(z)-.3, z)+.045, z) for z in zz[6:]], 1, mat='grey', sq=(.06, .09))
        # the ledge along the edge of her upper deck where her side comes in, its strake and gutter
        F.tube([(sg*(ME(z)+.02), K_.L.sheer(z)+.012, z) for z in [lerp(67, -99.4, i/190) for i in range(191)]], .06, 6, 'grey'); F.tube([(sg*(ME(z)+.05), K_.L.sheer(z)-.22, z) for z in [lerp(66, -20, i/90) for i in range(91)]], 1, mat='grey', sq=(.09, .07))
        for a, b in PORT:
            zz = [lerp(a, b, i/8) for i in range(9)]; [F.tube([(sg*(FE(z)+.03), y, z) for z in zz], 1, mat='grey', sq=(.18, t)) for y, t in ((Y(13.75)-.08, .18), (Y(15.4)+.08, .18))]
            for z, s in ((a, -1), (b, 1)): x = FE(z); F.beam((sg*x, Y(13.7), z), (sg*x, Y(15.46), z), .15, .15, 'grey'); F.add([(sg*x, Y(13.6), z), (sg*x, Y(15.5), z), (sg*(x-1.5), Y(15.5), z+s*.4), (sg*(x-1.5), Y(13.6), z+s*.4)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
            for t in (.1, .9): z = lerp(a, b, t); x = FE(z); F.push(T(sg*(x-.3), Y(15.32), z) @ RY(sg*yaw_(z)) @ RX(1.42)); F.box(.66, .05, .95, 0, 0, -.1, .015, 'grey'); F.pop()
            z = b+.85; F.push(T(sg*(FE(z)+.03), Y(14.55), z) @ RY(sg*yaw_(z))); F.box(1.35, 1.45, .06, 0, 0, .03, .03, 'grey'); [F.cyl(.03, .2, -.62, v, .07, 'y', 8, .005, 'dark') for v in (-.45, .45)]; [F.cube(.07, .16, .05, .6, v, .08, 'dark') for v in (-.4, 0, .4)]; F.pop()    # the outer lid of it, swung back on her side
            for k in range(4): z = lerp(a, b, k/3); F.lathe([(.05, 0), (.05, .09), (.09, .12), (0, .15)], sg*(FE(z)+.02), Y(15.72), z, 'x' if sg > 0 else '-x', 10, 'dark')
        for z in (39.4, 24.2, 12.5, .4, -19.6): F.push(T(sg*FE(z), 0, z) @ RY(sg*yaw_(z))); F.rungs(0, Y(13.4), FH(z), .0, 'z+', .42, .3, .1) if z != -19.6 else F.door(0, Y(13.4), .0, 'z+', .74, 1.62); F.pop()


def battery(out):
    """Seen through the ports: her upper deck behind them, a bulkhead, screens between gun and gun."""
    B = P('Battery'); out.append(B)
    for sg in (1, -1):
        zz = [lerp(-17.4, 46.4, i/40) for i in range(41)]; pts = [(sg*max(.5, FE(z)-3.6), z) for z in zz]; B.wall(pts if sg > 0 else pts[::-1], lambda x, z: qd(x, z)-.05, lambda x, z: fc(x, z)-.04, .05)
        for z in (46.2, 36, 24.2, 12.4, .3, -10.2, -17.2): w = FE(z)-.06; B.slab(*sorted((sg*(w-3.6), sg*w)), qd(w, z)-.05, FH(z), z-.03, z+.03, 'grey')
        for w, z, _ in CS[:6]: B.lathe([(.8, -.02), (.8, .02), (0, .02)], sg*w, qd(w, z), z, 'y', 36, 'grey'); ready_box(B, sg*(FE(z)-3.2), qd(8, z), z-.9, 1.3, .9, .5, sg*pi/2)


# ---- on her side ------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH = K_.L.sheer
    F.tube([(0, y, L.z(L.stem((y-L.base)/FT))+.02) for y in [lerp(Y(.8), Y(14.05), i/34) for i in range(35)]], .1, 8, 'hull'); F.tube([(0, lerp(Y(13.9), FH(100.4)+.02, i/8), lerp(100.17, 100.47, i/8)) for i in range(9)], .17, 12, 'grey')
    for sg in (1, -1):
        for h, z0, z1 in ((10.75, 97, -96), (6.6, 84, -88)): F.tube([(sg*(L.half(z, Y(h))+.02), Y(h), z) for z in [lerp(z0, z1, i/150) for i in range(151)]], 1, mat='grey' if h > 8 else 'hull', sq=(.07, .07))          # the lips of her belt
        for z in (58, 20, -30, -64):
            v = Y(9.0)
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        z, y = 44.0, Y(5.0); W = math.atan2(L.half(z-.6, y)-L.half(z+.6, y), 1.2); F.push(T(sg*(L.half(z, y)+.02), y, z) @ RY(sg*(pi/2-W))); F.lathe([(.46, -.2), (.46, .05), (.38, .08), (0, .08)], 0, 0, 0, 'z', 24, 'hull'); F.ring(.42, .03, 0, 0, .06, 'z', 24, 5, 'hull'); F.pop()              # her beam tubes' sluice doors
        up.quarter_anchor(F, L.half, sg); z, y = -97.0, 2.35; x = L.half(z, y); F.push(T(sg*(x+.02), y, z) @ RY(sg*(pi/2+.3))); F.box(.9, .7, .12, 0, 0, .0, .08, 'grey'); F.box(.62, .46, .06, 0, 0, .06, .06, 'black'); F.pop()
    up.sideworks(F, L.half, SH, face, FE, FH); up.nets(out, L.half, SH, CS); up.aprons(F, CS, FE, SH)
    F.lathe([(.5, -.2), (.5, .06), (.4, .1), (0, .1)], 0, Y(6.9), L.z(L.stern(6.9/FT))-.02, '-z', 24, 'hull')                                                                                  # her stern tube


def anchor_(F, sg, b_, z, y, top_, k=.9):
    x = b_(z, y); W = math.atan2(b_(z-.6, y)-b_(z+.6, y), 1.2); B = math.atan2(b_(z, y+.6)-b_(z, y-.9), 1.5)
    with F.at(T(sg*(x+.08), y, z) @ RY(sg*(pi/2-W)) @ RX(B) @ Matrix.Diagonal((k, k, k, 1))):
        F.lathe([(.72, -.24), (.88, -.1), (.88, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.65, .2), .3, .28, 'dark'); F.box(1.8, .42, .36, 0, -1.72, .22, .06, 'dark')
        for q in (-1, 1): F.side([(.06, -1.66), (.42, -1.66), (.37, -.8), (.24, -.45), (.09, -.8)], .3, q*.7, mat='dark')


# ---- the armoured rings under her turrets --------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 4.15
    for n, z, h, _ in TT:
        y = Y(h)-.11; b = on(0, z)-.1; A.lathe([(R, b-.3), (R, y-.12), (R+.04, y-.1), (R+.04, y-.03), (R-.08, y), (0, y)], 0, 0, z, 'y', 88, 'grey')
        if y-b < 2: continue
        A.lathe([(R+.05, b-.3), (R+.05, b+.42), (R, b+.44)], 0, 0, z, 'y', 88, 'dark'); A.ring(R+.02, .026, 0, lerp(b, y, .55), z, 'y', 80, 4, 'grey')
        for k in range(10): t = 2*pi*(k+.5)/10; A.beam(((R+.004)*math.cos(t), b, z+(R+.004)*math.sin(t)), ((R+.004)*math.cos(t), y-.12, z+(R+.004)*math.sin(t)), .16, .02, 'grey')
        with A.at(T(0, 0, z)):
            for s in (1, -1): A.push(RY(s*1.35)); A.rungs(0, b+.4, y-.3, R, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*(.8 if n == 'Monday' else 2.3))); A.box(.9, 1.0, .34, 0, b+.85, R+.14, .04, 'grey'); A.pop()


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = 33.2, -27.9
    for q in (1, -1):
        for a, b in ((3.1, 3.1), (1.6, 1.6)): span((q*a, 54.6, f), (q*b, 54.1, m), 1.4)
        for t, x, z in ((.97, 1.3, 38.6), (.84, 1.5, 38.0), (.7, 1.7, 37.2), (.56, 2.6, 35.0), (.42, 3.3, 34.4), (.9, 4.6, 31.4), (.76, 4.4, 30.8), (.62, 4.2, 30.2)): w.rod((q*8.6*t, 28.7, 35.4), (q*x, up.UPD+1.0 if z > 34 else up.BRD+1.0, z), .01, 3, 'canvas')
        w.rod((q*5.7, 38.3, f), (q*8.6, 28.9, 35.4), .01, 3, 'canvas'); w.rod((q*3.8, 44.5, f), (q*5.6, 38.5, f), .01, 3, 'canvas')
        for x, z in ((2.2, 38.9), (2.2, 30.3)): w.rod((q*.12, 50.6, f), (q*x, 34.7, z), .014, 4, 'rail')
        for x, z in ((2.2, -25.4), (2.2, -34.1)): w.rod((q*.12, 50.6, m), (q*x, 34.7, z), .014, 4, 'rail')
        for x, z in ((2.02, 30.4), (2.0, 38.7)): w.rod((q*x, 33.2, z), (q*(11.4 if z < 34 else 9.6), fc(9, 24)+.15, 25.0 if z < 34 else 29.0), .016, 4, 'rail')
        for x, z, a, b in ((2.0, -25.6, 10.6, -24.8), (2.0, -33.9, 9.6, -37.5)): w.rod((q*x, 33.2, z), (q*a, qd(9, b)+.15, b), .016, 4, 'rail')
        for t, x, z in ((.9, 1.2, -36.9), (.7, 1.0, -36.6), (.5, 3.4, -31.0)): w.rod((q*5.6*t, 41.4, m), (q*x, up.CP+1.0 if z < -33 else up.LP+1.0, z), .01, 3, 'canvas')
        w.rod((q*.4, 31.0, 2.1), (q*12.2, fc(11, -4)+.1, -7.4), .016, 4, 'rail'); w.rod((q*.4, 31.0, 2.1), (q*12.2, fc(11, 9)+.1, 11.6), .016, 4, 'rail'); span((q*.2, 46.0, m), (q*1.1, qd(0, -94)+3.4, -94.4), 1.2)
    span((0, 63.2, f), (0, 14.9, 100.5), 1.8); span((0, 60.0, m), (0, 14.6, -101.5), 1.6); w.tube([(0, 33.4, 2.1), (0, 28.9, 33.9)], .014, 4, 'rail'); w.tube([(0, 33.4, 2.1), (0, 29.2, -29.0)], .014, 4, 'rail')
