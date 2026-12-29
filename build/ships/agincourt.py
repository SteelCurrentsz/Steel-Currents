"""HMS Agincourt as she lay at Jutland: fourteen 12-inch in seven twins on her centreline, twenty 6-inch (fourteen in ports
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
S1, S2, CT, BR, UB, TOP = Y(18.3), Y(20.7), Y(23.4), Y(24.95), Y(27.15), Y(41.7)          # her two shelter decks, the conning tower's roof, her bridge, the compass platform, her tops
AR, LP, RF = Y(21.5), Y(23.15), Y(25.4)                                                     # the roof of her after superstructure, its lamps' platform, the rangefinder's
FM, AM = 34.95, -28.3                                                                       # her two masts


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


def qf3c(b, g):
    """The 3-inch in the ports of her superstructures: a drum of a shield, the gun through it."""
    ty, tz, L_ = 1.08, .05, 3.55; R = .86; A = [lerp(-1.25, 1.25, i/18) for i in range(19)]; ring = lambda rr, y: [(rr*math.sin(a), y, rr*math.cos(a)) for a in A]
    b.lathe([(0, 0), (.5, 0), (.5, .05), (.4, .08), (.28, .4), (.3, .62), (0, .62)], ax='y', seg=26, mat='grey'); b.bolts(12, .45, 0, .05, 0, r=.018)
    b.loft([ring(R, .42)+ring(R-.05, .42)[::-1], ring(R, 1.5)+ring(R-.05, 1.5)[::-1], ring(R-.2, 1.68)+ring(R-.25, 1.68)[::-1], ring(.2, 1.7)+ring(.16, 1.66)[::-1]], 'grey'); [b.tube(ring(R+.008, y), .018, 5, 'grey') for y in (.42, 1.5)]
    for i in (0, -1): a = A[i]; b.beam((R*math.sin(a), .42, R*math.cos(a)), (R*math.sin(a), 1.5, R*math.cos(a)), .045, .045, 'grey')
    for q in (1, -1): b.push(T(R*math.sin(q*.6), 1.24, R*math.cos(q*.6)) @ RY(q*.6)); b.box(.26, .16, .04, 0, 0, 0, .015, 'grey'); b.cube(.17, .08, .02, 0, 0, .025, 'black'); b.pop(); b.beam((q*.18, .55, 0), (q*.18, ty+.06, 0), .06, .22, 'grey'); b.handwheel(.12, q*.4, .95, -.1, ax='x', mat='dark', knob=False); b.box(.12, .28, .26, q*.3, .95, -.08, .02, 'grey')
    o = [(.18*math.cos(t), ty+.24*math.sin(t), math.sqrt(R*R-.033*math.cos(t)**2)+.012) for t in [2*pi*i/20 for i in range(20)]]; b.add(o, [tuple(range(20))], 'dark'); b.tube(o, .02, 5, 'grey', closed=True)
    g.lathe([(0, -.5), (.13, -.5), (.14, -.46), (.14, .6), (.12, .66), (0, .66)], 0, ty, tz, 'z', 20, 'grey'); g.box(.24, .26, .24, 0, ty, -.56, .03, 'grey'); g.box(.17, .17, .07, 0, ty, -.72, .02, 'dark'); g.cyl(.045, .8, 0, ty+.17, .08, 'z', 12, .01, 'grey')
    barrel(g, 0, ty, tz, [(.11, .5), (.108, 1.5), (.09, 1.56), (.06, L_-.3)], .038, L_, 20); slate(b, g); return ty, tz


KINDS = {**rn.KINDS, 'bl6d': (bl6d, 1), 'bl6p': (pivot6, 1), 'qf3c': (qf3c, 1)}
TT = [('Sunday', 61.91, 16.42, 0), ('Monday', 50.96, 19.6, 0), ('Tuesday', 10.54, 16.35, 0), ('Wednesday', -5.19, 16.35, pi), ('Thursday', -47.29, 14.32, 0), ('Friday', -58.0, 17.6, pi), ('Saturday', -69.21, 14.35, pi)]
CS = [(9.42, 42.98, .05), (11.4, 29.56, .42), (12.26, 18.55, .52), (12.5, 6.37, .52), (12.5, -5.81, 2.6), (10.72, -14.38, 3.0), (5.93, -24.79, 3.0)]
PORT = [(z-2.15, z+2.15) for _, z, _ in CS[:6]]
SEATS = [('bl12e', n, 0, Y(h), z, r) for n, z, h, r in TT]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, z, r) in enumerate(CS): SEATS.append(('bl6d', f'Case_{s}{i+1}', sg*w, qd(w, z)+.02, z, sg*r))
    SEATS += [('bl6d', f'Fore_{s}', sg*5.72, fc(5.7, 45.3)+.02, 45.3, sg*.3), ('bl6p', f'Pivot_{s}', sg*9.75, fc(9.75, 35.6)+.03, 35.6, sg*.02), ('bl6d', f'After_{s}', sg*4.2, Y(16.35), -28.6, sg*2.85)]
    SEATS += [('qf3c', f'Three_{s}1', sg*6.3, S1+.02, 32.5, sg*.75), ('qf3c', f'Three_{s}2', sg*6.3, S1+.02, 29.0, sg*1.0), ('qf3c', f'Three_{s}3', sg*6.36, S1+.02, -24.07, sg*2.02), ('qf3c', f'Three_{s}4', sg*4.70, S1+.02, -28.15, sg*2.1), ('ha3', f'HA_{s}', sg*5.0, AR+.06, -25.4, sg*pi/2)]
SEATS.sort(key=lambda s: (s[0] != 'bl12e', s[1] if s[0] != 'bl12e' else -s[4]))
SHEET = {'main': ['bl12e'], 'sec': ['bl6d', 'bl6p'], 'secpieces': {'bl6p': 'dp2'}, 'names': [t[0] for t in TT], 'on': {}, 'aa': [
    ('qf3c', '3"/45', 76, 3.0, 5500, 'aa3', (-.12, .52), ['Eight of her ten 3-inch in ports of her two superstructures, two a side in each: guns against torpedo boats.'], 'dp'),
    ('ha3', '3"/45 HA', 76, 3.0, 5500, 'aa', (-.087, 1.40), ['The other two on the roof of her after superstructure, on mountings that point at the sky.'], 'dp')]}
VIEWS = {'plan': ((-900, 14, 0), (0, 15, 0), 13.4), 'bow': ((82, 32, 164), (0, 8, 26), 32), 'quarter': ((-84, 36, -166), (0, 8, -28), 32), 'port': ((270, 18, 0), (0, 14, 0), 45), 'stbd': ((-270, 18, 0), (0, 14, 0), 45), 'top': ((0, 460, 0), (0, 0, .01), 27),
         'bridge': ((30, 30, 72), (0, 15, 34), 38), 'bridgeb': ((-34, 32, 4), (0, 16, 30), 40), 'nav': ((14, 26, 58), (0, 18, 36), 36), 'mid': ((40, 26, -20), (0, 9, 2), 46), 'after': ((34, 26, -62), (0, 11, -28), 40), 'afterf': ((-24, 24, 6), (0, 11, -22), 40), 'fore': ((26, 20, 104), (0, 6, 74), 44),
         'stern': ((22, 12, -128), (0, 4, -92), 40), 'under': ((34, -10, -118), (0, -4, -80), 34), 'case': ((38, 12, 62), (9, 6, 32), 36), 'nose': ((5, 9, 116), (0, 6.4, 99), 18), 'tops': ((22, 42, 60), (0, 34, 34), 34), 'atop': ((22, 42, -52), (0, 32, -28), 34)}
LAMPS = [(3.05, LP, -33.4, 1), (2.2, LP, -28.8, 1), (1.05, Y(38.62), -29.0, 1), (4.3, BR, 32.0, 1)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.012, paint=lambda z: 'wood'); H.crease = 40; out.append(H)
    underwater(out); forward(out); battery(out); sides(out); forecastle(out); waist(out); quarter(out); barbettes(out); shelter(out); conning(out); bridges(out); foremast(out); funnels(out); boats(out); derrick(out); after(out); mainmast(out); sternwalk(out); rigging(out)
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


# ---- below her waterline ------------------------------------------------------------------------------------------------------------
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


def forward(out):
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
        for z in (95.4, 91.6, 88, 84, 80.4, 76.4, 72.6, 69.4, 65.4, 61.4, 57.4, 53.6, 49.6): scuttle_lid(F, sg*(face(z, FH(z)-.95)+.0), FH(z)-.95, z, sg*yaw_(z), .19)
        for z in (38, 34.2, 25, 23.4, 13.4, 11.6, 1.4, -.6, -10.9, -18.6): scuttle_lid(F, sg*FE(z), Y(14.85), z, sg*yaw_(z), .17)
        for z in (39.4, 24.2, 12.5, .4, -19.6): F.push(T(sg*FE(z), 0, z) @ RY(sg*yaw_(z))); F.rungs(0, Y(13.4), FH(z), .0, 'z+', .42, .3, .1) if z != -19.6 else F.door(0, Y(13.4), .0, 'z+', .74, 1.62); F.pop()
        # the long jackstays on her side
        for z0, z1 in ((66, 50.5), (26.4, 22.6), (15.6, 9.8), (3.2, -2.4)): zz = [lerp(z0, z1, i/12) for i in range(13)]; F.tube([(sg*(face(z, Y(14.2))+.1), Y(14.2), z) for z in zz], .025, 5, 'rail'); [F.rod((sg*face(z, Y(14.2)), Y(14.2), z), (sg*(face(z, Y(14.2))+.1), Y(14.2), z), .018, 4, 'rail') for z in zz[::3]]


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
        for z0, z1, n, h in ((93, 46, 16, 11.9), (42, -8, 15, 11.9), (-13, -96, 26, 11.75), (90, 60, 9, 9.7), (-62, -94, 10, 9.7)): [side_port(F, L, sg, lerp(z0, z1, i/(n-1)), Y(h), .165) for i in range(n)]
        for h, z0, z1 in ((10.75, 92, -96), (6.6, 84, -88)): F.tube([(sg*(L.half(z, Y(h))+.02), Y(h), z) for z in [lerp(z0, z1, i/150) for i in range(151)]], 1, mat='grey' if h > 8 else 'hull', sq=(.07, .07))          # the lips of her belt
        for k in range(32): z = 84-5.4*k; F.tube([(sg*(L.half(z, Y(h))+.004), Y(h), z) for h in (8.5, 9.6, 10.7)], .018, 4, 'grey')
        for z in (88, 58, 20, -30, -66, -92):
            v = Y(9.0)
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in (86.6, 72.4, 50.2, 25.6, -34, -52.6, -71.6): x = max(L.half(z, Y(h)) for h in (9.0, 11.5)); F.box(.3, 2.5, .62, sg*(x+.12), Y(10.3), z, .05, 'grey'); [F.cube(.34, .06, .66, sg*(x+.13), Y(v), z, 'grey') for v in (9.3, 10.3, 11.3)]        # the hoods over her discharges
        for z in range(80, -90, -10): F.tube([(sg*(L.half(z, Y(12.6))-.05), Y(12.6), z), (sg*(L.half(z, Y(12.45))+.09), Y(12.45), z), (sg*(L.half(z, Y(10.9))+.09), Y(10.9), z)], .045, 6, 'grey')
        z, y = 44.0, Y(5.0); W = math.atan2(L.half(z-.6, y)-L.half(z+.6, y), 1.2); F.push(T(sg*(L.half(z, y)+.02), y, z) @ RY(sg*(pi/2-W))); F.lathe([(.46, -.2), (.46, .05), (.38, .08), (0, .08)], 0, 0, 0, 'z', 24, 'hull'); F.ring(.42, .03, 0, 0, .06, 'z', 24, 5, 'hull'); F.pop()              # her beam tubes' sluice doors
        # accommodation ladders on her quarter
        z0, z1 = -61.0, -67.4; F.stairs((sg*(L.half(z1, Y(9.4))+.75), Y(9.5), z1), (sg*(ME(z0)+.8), SH(z0)-.05, z0), .75); o = side([(ME(z0)-.02, z0-.2), (ME(z0)+1.3, z0-.2), (ME(z0)+1.3, z0+1.3), (ME(z0)-.02, z0+1.3)], sg); deck_plate(F, o, SH(z0), .07); lines_on(F, [(sg*(ME(z0)+1.25), z0), (sg*(ME(z0)+1.25), z0+1.25)], SH(z0), every=1.0)
        F.tube([(sg*(L.half(z, Y(12.0))+.24), Y(12.0), z) for z in [lerp(20, 5, i/8) for i in range(9)]], .13, 10, 'wood'); [F.cube(.4, .12, .14, sg*(L.half(z, Y(12))+.1), Y(11.82), z, 'grey') for z in (18, 12, 6.4)]                      # her boat boom
        # her anchors: two a side forward under the edge of her forecastle, one a side on her quarter
        for z in (95.6, 91.4): y = Y(14.9); anchor_(F, sg, face, z, y, FH(z))
        anchor_(F, sg, lambda z, y: L.half(z, y), -90.6, Y(12.1), 0, 1.0)
        z, y = -98.0, Y(12.3); x = L.half(z, y); F.push(T(sg*(x+.02), y, z) @ RY(sg*(pi/2+.75))); F.box(.7, .55, .12, 0, 0, .0, .08, 'grey'); F.box(.46, .3, .06, 0, 0, .06, .06, 'black'); F.pop()
    F.lathe([(.5, -.2), (.5, .06), (.4, .1), (0, .1)], 0, Y(6.9), L.z(L.stern(6.9/FT))-.02, '-z', 24, 'hull')                                                                                  # her stern tube


def anchor_(F, sg, b_, z, y, top_, k=.9):
    x = b_(z, y); W = math.atan2(b_(z-.6, y)-b_(z+.6, y), 1.2); B = math.atan2(b_(z, y+.6)-b_(z, y-.9), 1.5)
    with F.at(T(sg*(x+.08), y, z) @ RY(sg*(pi/2-W)) @ RX(B) @ Matrix.Diagonal((k, k, k, 1))):
        F.lathe([(.72, -.24), (.88, -.1), (.88, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.65, .2), .3, .28, 'dark'); F.box(1.8, .42, .36, 0, -1.72, .22, .06, 'dark')
        for q in (-1, 1): F.side([(.06, -1.66), (.42, -1.66), (.37, -.8), (.24, -.45), (.09, -.8)], .3, q*.7, mat='dark')


# ---- her forecastle deck ----------------------------------------------------------------------------------------------------------------
def holder(F, x, v, z, k=1.0): F.lathe([(r*k, h*k) for r, h in ((1.0, -.03), (1.0, .08), (.8, .14), (.6, .3), (.46, .42), (.42, .78), (.5, 1.0), (.7, 1.1), (.7, 1.22), (.5, 1.34), (0, 1.36))], x, v, z, 'y', 32, 'grey')


def forecastle(out):
    F = P('Forecastle'); out.append(F); y = lambda w, z: fc(w, z)
    # four cables, from the hawse pipes over their chafing plates to the holders and down their pipes
    for sg in (1, -1):
        for w0, z0, w1, z1, dw, dz in ((1.35, 95.4, 1.55, 79.6, 2.55, 81.2), (2.35, 91.2, 3.5, 77.0, 4.45, 78.6)):
            at = lambda t: (sg*lerp(w0, w1, t), lerp(z0, z1, t)); n = 40; F.cable([(at(i/n)[0], fc(*at(i/n))+.14, at(i/n)[1]) for i in range(n+1)], .095); F.lathe([(.8, -.02), (.85, .07), (.68, .17), (.48, .17), (.43, .02), (0, .02)], sg*w0, y(w0, z0+.5), z0+.5, 'y', 28, 'grey')
            holder(F, sg*w1, y(w1, z1), z1-.1, .86); F.lathe([(.56, 0), (.56, .28), (.46, .38), (.32, .38), (.32, .04), (0, .04)], sg*dw, y(dw, dz), dz, 'y', 24, 'grey'); F.cable([(sg*lerp(w1+.42, dw-.2, i/8), y(w1, z1)+.42-.05*i, lerp(z1+.1, dz-.1, i/8)) for i in range(9)], .095)
            a = [at(t) for t in (0, .33, .66, .97)]; F.add([(p[0]+.42, fc(*p)+.02, p[1]) for p in a]+[(p[0]-.42, fc(*p)+.02, p[1]) for p in a[::-1]], [tuple(range(8))[::-1]], 'deck'); [F.box(.46, .3, .85, at(t)[0], fc(*at(t))+.16, at(t)[1], .04, 'grey') for t in (.3, .6)]
        # her breakwater before Sunday, swept back, the paravanes lashed behind it
        q = [(0, 74.6), (3.0, 74.2), (6.2, 72.0), (7.9, 69.4)]; top = lambda x, z: fc(x, z)+.95; pt = [(sg*w, z) for w, z in q[::-1]]; F.wall(pt if sg > 0 else pt[::-1], lambda x, z: fc(x, z)-.05, top, .05); F.tube([(x, top(x, z), z) for x, z in pt], .05, 6, 'grey')
        for a, b in zip(q, q[1:]):
            for t in (.2, .6): x, z = sg*lerp(a[0], b[0], t), lerp(a[1], b[1], t); F.beam((x, fc(x, z)+.88, z), (x, fc(x, z)+.02, z-.8), .05, .1, 'grey')
        paravane_(F, sg*5.4, y(5, 69.4)+.62, 69.6, sg*.62); fairlead_(F, sg*(FE(98)-.34), fc(FE(98), 98), 98.0, sg*.4)
        for w, z, r in ((4.9, 86.4, .3), (6.4, 66.8, 0), (7.6, 57.6, 0)): bitts_(F, sg*w*(1 if z < 80 else .72), y(w*.7, z), z, 0, .9)
        for z in (93, 84.6, 74.6, 64.4, 52.6): fairlead_(F, sg*(FE(z)-.26), fc(FE(z), z), z, sg*math.atan2(FE(z-.5)-FE(z+.5), 1))
        for w, z, r, h in ((3.6, 88.6, .24, .65), (5.6, 83.4, .26, .7), (6.3, 78.4, .26, .7), (4.9, 65.4, .28, .75), (7.6, 62.4, .3, .8), (5.4, 56.6, .28, .75), (8.1, 54.4, .3, .8), (7.4, 47.6, .28, .75), (9.0, 41.4, .3, .8), (8.6, 30.4, .3, .8), (10.9, 24.6, .3, .8), (6.2, 20.8, .32, .85), (9.6, 17.0, .3, .8), (6.9, 5.4, .32, .85), (10.6, 1.4, .3, .8), (6.4, -2.4, .3, .8), (9.0, -11.0, .3, .8)): mushroom(F, sg*w, y(w, z), z, r, h)
        for w, z, l in ((6.05, 57.6, 3.2), (7.2, 22.4, 2.2), (4.9, 18.4, 1.7), (9.9, 8.8, 2.0), (6.6, -9.9, 1.6)): skylight(F, sg*w, y(w, z), z, 1.3, l)
        for w, z, r in ((4.7, 55.3, 0), (8.0, 50.4, pi/2), (8.3, 39.4, .4), (11.0, 32.6, pi/2), (7.7, 15.4, 0), (11.2, 12.6, pi/2), (5.2, 3.2, 0), (11.4, -2.0, pi/2), (8.0, -7.6, 0)): ready_box(F, sg*w, y(w, z), z, 1.15, .85, .52, sg*r)
        for w, z in ((3.4, 56.6), (6.1, 49.2), (5.6, 24.0)): hosereel(F, sg*w, y(w, z), z, .3*sg, .34, .55)
        for w, z in ((3.4, 88.0), (5.8, 73.2), (9.3, 19.6)): hatch(F, sg*w, y(w, z), z, .9, 1.2)
        cable_drum(F, sg*4.6, y(4.6, 76), 75.7, sg*.5, .48, .8); trunk_v(F, sg*7.9, y(8, 19.4), 20.4, 1.7, 2.1, 1.35); trunk_v(F, sg*7.4, y(7.4, -1), -1.0, 1.5, 1.7, 1.2)
        zz = [z for z in [lerp(99.4, -10.6, i/112) for i in range(113)]]; rails(F, [(sg*(FE(z)-.13), z) for z in zz], lambda x, z: fc(x, z)-.01, closed=False, every=1.8)
        rails(F, [(sg*(FE(z)-.13), z) for z in [lerp(-10.8, -20.4, i/8) for i in range(9)]], lambda x, z: fc(x, z)-.01, closed=False, every=1.6)
        # the steps down from her forecastle deck to her quarterdeck; davits for her paravanes; lifebuoys at the rail
        x0, z0 = FE(-21.4), -21.4; F.stairs((sg*(x0+1.9), qd(9, -24.6), -24.6), (sg*(x0+.1), fc(x0, z0), z0-.2), .8)
        x, z = sg*(FE(80)-.5), 80; v = fc(x, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.8, v+3.35, z), (x+sg*1.4, v+3.2, z)], .08, 9, 'grey')
        for z in (59, 14): F.push(T(sg*(FE(z)-.04), fc(FE(z), z)+.62, z) @ RY(sg*pi/2)); F.lathe([(.36+.075*math.cos(2*pi*k/8), .1+.075*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=22, mat='canvas'); F.pop()
    v = y(0, 83.4); F.lathe([(.9, -.03), (.9, .08), (.62, .16), (.42, .34), (.38, .74), (.46, .98), (.8, 1.08), (.8, 1.3), (.55, 1.4), (0, 1.42)], 0, v, 83.4, 'y', 34, 'grey'); [F.lathe([(.18, 0), (.18, .1), (.12, .16), (.11, .5), (.17, .56), (0, .6)], e*.75, y(1, z), z, 'y', 14, 'grey') for e in (1, -1) for z in (85.4, 81.6)]
    for z in (88.6, 76.8, 71.6): hatch(F, 0, y(0, z), z, 1.0, 1.25)
    a, b = 99.2, y(0, 99.2); F.tube([(0, b, a), (0, b+7.0, a+.05)], .06, 8, 'grey'); [F.rod((q*.4, b, a-1.0), (0, b+2.6, a+.02), .025, 5, 'grey') for q in (1, -1)]; F.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+7.0, a+.05, 'y', 12, 'grey')


def waist(out):
    """Between her two funnels: what stands about Tuesday and Wednesday."""
    F = P('Waist'); out.append(F); y = lambda w, z: fc(w, z)
    for sg in (1, -1):
        # the long bent pipes of her boiler rooms' vents, the coal shoots' plates down her deck, the awnings' stanchions
        for w, z in ((6.3, 12.0), (6.3, -6.4)): v = y(w, z); F.tube([(sg*w, v, z-1.5), (sg*w, v+.75, z-1.5), (sg*w, v+1.0, z-1.2), (sg*w, v+1.0, z+1.2), (sg*w, v+.75, z+1.5), (sg*w, v, z+1.5)], .19, 12, 'grey'); [F.lathe([(.3, 0), (.3, .06), (.2, .1)], sg*w, v, z+e, 'y', 16, 'grey') for e in (-1.5, 1.5)]
        for k in range(8): z = 22.4-4.2*k; v = y(9.9, z); F.lathe([(.36, 0), (.36, .035), (.3, .05), (0, .05)], sg*9.0, y(9, z), z, 'y', 20, 'dark'); F.lathe([(.36, 0), (.36, .035), (.3, .05), (0, .05)], sg*11.6, y(11.6, z), z, 'y', 20, 'dark')
        for z in (21, 15, 9, 3, -3, -9): x = sg*(FE(z)-1.3); v = fc(x, z); F.rod((x, v, z), (x, v+2.0, z), .035, 6, 'rail'); [F.rod((x, v+1.5, z), (x-sg*.6, v, z+k), .02, 5, 'rail') for k in (-.5, .5)]
        for z in (19.4, .8, -8.8): winch(F, sg*(8.6 if z > 0 else 9.4), y(8.6, z), z, sg*.3) if z != .8 else None
        F.tube([(sg*10.4, y(10.4, z)+.36, z) for z in [lerp(8, -4, i/5) for i in range(6)]], .13, 9, 'wood'); F.tube([(sg*10.75, y(10.7, z)+.34, z) for z in [lerp(6.6, -3, i/5) for i in range(6)]], .1, 9, 'wood'); [F.cube(.95, .22, .16, sg*10.55, y(10.5, z)+.11, z, 'grey') for z in (6, 1.6, -2.6)]


# ---- her quarterdeck --------------------------------------------------------------------------------------------------------------------
def quarter(out):
    F = P('Quarterdeck'); out.append(F); y = lambda w, z: qd(w, z)
    for sg in (1, -1):
        e = lambda z: ME(z)-.14; zz = [lerp(-11.4, -96.4, i/95) for i in range(96)]; rails(F, [(sg*e(z), z) for z in zz], lambda x, z: qd(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(-61), -60.4, .9)])
        F.tube([(sg*(ME(z)-.32), qd(ME(z)-.32, z)+.045, z) for z in [lerp(-22, -95, i/80) for i in range(81)]], 1, mat='grey', sq=(.06, .09))
        for w, z, l in ((6.35, -42.0, 2.6), (3.65, -39.2, 1.5), (7.0, -51.2, 2.5), (5.5, -57.2, 2.2), (8.8, -35.4, 1.5), (8.8, -39.4, 1.3), (3.3, -78.4, 1.6), (4.4, -66.0, 2.2)): skylight(F, sg*w, y(w, z), z, 1.35, l)
        for w, z in ((5.6, -36.0), (8.4, -46.4), (6.8, -62.8), (3.4, -83.6)): hatch(F, sg*w, y(w, z), z, .95, 1.4)
        for w, z, r, h in ((10.0, -30.4, .3, .8), (10.6, -37.6, .3, .8), (4.9, -41.2, .28, .75), (10.0, -44.2, .3, .8), (4.6, -52.4, .3, .8), (9.4, -53.8, .3, .8), (8.0, -58.6, .28, .75), (4.9, -63.6, .3, .8), (7.9, -67.4, .28, .75), (4.8, -71.6, .3, .8), (5.6, -80.4, .28, .75), (2.4, -88.0, .28, .7)): mushroom(F, sg*w, y(w, z), z, r, h)
        for w, z, r in ((9.4, -33.0, 0), (7.4, -47.8, .3), (9.9, -49.2, pi/2), (8.4, -61.0, .1), (6.2, -69.0, .3), (6.6, -74.6, 0)): ready_box(F, sg*w, y(w, z), z, 1.15, .9, .54, sg*r)
        # the lockers in a ring about Thursday, Friday and Saturday
        for zc, a0, a1 in ((-47.29, -.9, .9), (-69.21, 2.2, 3.9)):
            for k in range(6): a = lerp(a0, a1, k/5); X, Z_ = 5.1*math.cos(a), zc+5.1*math.sin(a); ready_box(F, sg*abs(X), y(X, Z_), Z_, .62, .55, .42, sg*(pi/2-a)) if abs(X) > 1.5 else None
        for z in (-34, -55, -74): bitts_(F, sg*(ME(z)-1.25), y(ME(z)-1.2, z), z, sg*math.atan2(ME(z-.5)-ME(z+.5), 1), .92)
        bitts_(F, sg*2.8, y(2.8, -92.4), -92.4, -sg*.5, .9)
        for z in (-30, -46, -64, -80, -92): fairlead_(F, sg*(ME(z)-.26), qd(ME(z), z), z, sg*math.atan2(ME(z-.5)-ME(z+.5), 1))
        for w, z in ((9.6, -41.4), (7.7, -71.4)): hosereel(F, sg*w, y(w, z), z, sg*pi/2, .34, .55)
        for z in (-33, -39, -45, -51, -57, -72, -78, -84): x = sg*(ME(z)-1.35); v = qd(x, z); F.rod((x, v, z), (x, v+2.0, z), .035, 6, 'rail'); [F.rod((x, v+1.5, z), (x-sg*.6, v, z+k), .02, 5, 'rail') for k in (-.5, .5)]
        # the davits that work her stream anchors and her ladders
        for z, s in ((-88.6, 1), (-59.4, 0)): x = sg*(ME(z)-.55); v = qd(x, z); F.lathe([(.2, 0), (.2, .08), (.13, .3), (.13, .62), (.1, .64), (0, .6)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.1, z), (x+sg*.2, v+2.6, z), (x+sg*.8, v+2.85, z), (x+sg*1.4, v+2.7, z)], .08, 9, 'grey')
        x, z = sg*(ME(-94)-.05), -94.0; F.push(T(x, qd(ME(z), z)+.5, z) @ RY(sg*2.0)); F.lathe([(.36+.075*math.cos(2*pi*k/8), .1+.075*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=22, mat='canvas'); F.pop()
        cable_drum(F, sg*6.0, y(6, -76.6), -77.2, sg*.3, .5, .85)
    v = y(0, -84.6); F.lathe([(.9, -.03), (.9, .08), (.62, .16), (.42, .34), (.38, .74), (.46, .98), (.8, 1.08), (.8, 1.3), (.55, 1.4), (0, 1.42)], 0, v, -84.6, 'y', 34, 'grey')
    for z, w, l in ((-80.2, 1.5, 1.0), (-88.6, 1.3, 1.2), (-76.8, 1.2, 1.0)): hatch(F, 0, y(0, z), z, w, l)
    skylight(F, 0, y(0, -92.4), -92.4, 1.4, 1.8)
    a, b = -98.6, y(0, -98.6); F.tube([(0, b, a), (0, b+7.6, a-.5)], .06, 8, 'grey'); [F.rod((q*.45, b, a+1.4), (0, b+3.0, a-.18), .028, 5, 'grey') for q in (1, -1)]; F.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+7.6, a-.5, 'y', 12, 'grey')
    ends = [(sg*(ME(z)-.14), z) for sg, zz in ((1, (-96.4, -97.8, -98.9, -99.6)), (-1, (-99.6, -98.9, -97.8, -96.4))) for z in zz]; lines_on(F, ends, lambda x, z: qd(x, z)-.01, every=1.5)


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


# ---- her fore superstructure, in two storeys --------------------------------------------------------------------------------------------------------
H1 = [(4.75, 23.6), (6.95, 27.4), (6.95, 45.1), (4.7, 48.0), (3.0, 48.4)]
H2 = [(4.75, 23.6), (6.95, 27.4), (6.95, 33.95), (2.5, 42.1), (2.0, 43.2)]


def shelter(out):
    A = P('Shelter_Decks'); out.append(A); A.crease = 26; f0 = lambda x, z: on(x, z)-.06
    for i, (a, b) in enumerate(zip(H1, H1[1:])): holed(A, a, b, f0, S1-.06, [(.35, 3.35, Y(16.6), Y(17.95))] if i == 2 else [])
    for i, (a, b) in enumerate(zip(H2, H2[1:])): holed(A, a, b, S1-.08, S2-.06 if i != 0 else S2+.75, [(.45, 3.1, Y(18.72), Y(20.3)), (3.75, 6.4, Y(18.72), Y(20.3))] if i == 1 else [], back=2.4)
    for h, o, m in ((H1, both(H1), 1),): footband(A, o, on)
    z = H1[0][1]; A.wall([(-4.75, z), (4.75, z)], lambda x, z: on(x, z)-.06, S2+.75, .05); A.tube([(-4.75, S2+.75, z), (4.75, S2+.75, z)], .045, 6, 'grey')                          # her after end, and the bulwark round the funnel's foot
    for s in (1, -1): A.door(s*3.3, on(3, z)+.1, z-.05, 'z-', .74, 1.62); [A.port(s*w, on(3, z)+v, z-.05, 'z-', .17) for w, v in ((1.9, 1.4), (4.2, 1.4), (1.2, 3.6), (2.6, 3.6), (4.0, 3.6))]
    A.rungs(0, on(0, z)+.3, S2+.8, z-.05, 'z-', .42, .33, .12); A.tube([(-4.75, S1, z-.04), (4.75, S1, z-.04)], .04, 5, 'grey'); [A.tube([(w, S2+.7, z-.12), (w, on(0, z)+.2, z-.12)], .05, 7, 'grey') for w in (-.7, 2.2, -2.3)]
    A.wall([(4.75, 23.6), (6.95, 27.4)], S2-.1, S2+.75, .05); A.wall([(-6.95, 27.4), (-4.75, 23.6)], S2-.1, S2+.75, .05); [A.tube([(s*4.75, S2+.75, 23.6), (s*6.95, S2+.75, 27.4), (s*6.95, S2+.02, 27.9)], .045, 6, 'grey') for s in (1, -1)]
    d1 = [(6.9, 33.0), (7.15, 33.95), (7.15, 45.2), (4.85, 48.15), (3.05, 48.6)]; deck_plate(A, both(d1), S1, .1, 'deck'); d2 = [(4.8, 23.55), (7.1, 27.3), (7.1, 34.1), (2.7, 42.3), (2.1, 43.3)]; deck_plate(A, both(d2), S2, .1, 'deck')
    knees(A, H1[2:4], S1-.1, .2, 1.8, .4); knees(A, H2[1:4], S2-.1, .15, 1.8, .4)
    fit(A, H1, on, S1-.12, [(0, .3, 's'), (0, .7, 'd'), (1, .06, 's'), (1, .16, 'd'), (1, .26, 's'), (1, .36, 'g'), (1, .46, 's'), (1, .56, 'd'), (1, .66, 's'), (1, .76, 'g'), (1, .86, 's'), (1, .96, 's')])
    fit(A, H2, S1, S2-.12, [(0, .5, 'g'), (2, .1, 'd'), (2, .24, 's'), (2, .4, 'g'), (2, .56, 's'), (2, .72, 'd'), (2, .88, 's')])
    for sg in (1, -1):
        rails(A, [(sg*x, z) for x, z in d1[1:4]], S1, closed=False, every=1.4); rails(A, [(sg*x, z) for x, z in ((7.0, 28.0), (7.0, 34.1), (2.75, 42.2))], S2, closed=False, every=1.4)
        shield(A, [(sg*7.05, 27.95), (sg*7.05, 34.0)], S2-.1, S2+.02, every=2.0) if False else None
        # the gallery before the 3-inch, on its brackets
        o = side([(6.95, 27.5), (7.95, 27.8), (7.95, 33.6), (6.95, 33.9)], sg); deck_plate(A, o, S1+.0, .08, 'deck'); [bracket(A, (sg*6.95, z), (sg*7.9, z), S1-.08, .6) for z in (28.2, 29.7, 31.2, 32.7)]; rails(A, [(sg*7.88, 27.85), (sg*7.88, 33.55)], S1, closed=False, every=1.4)
        # ladders, reels, ready-use lockers, rafts against the wall
        A.stairs((sg*8.1, fc(8, 38.4), 38.2), (sg*7.1, S1, 41.2), .65); A.stairs((sg*5.0, S1, 41.4), (sg*4.6, S2, 38.4), .6)
        for w, z, r in ((6.1, 43.4, 0), (6.4, 37.6, pi/2), (5.4, 46.2, .6)): ready_box(A, sg*w, S1, z, 1.0, .8, .46, sg*r)
        for w, z, r in ((5.9, 33.0, 0), (4.6, 36.6, -.45), (6.2, 28.8, pi/2)): ready_box(A, sg*w, S2, z, 1.0, .8, .46, sg*r)
        hosereel(A, sg*5.9, S1, 40.0, sg*1.2, .32, .5); hosereel(A, sg*3.9, S2, 31.4, sg*.4, .32, .5); mushroom(A, sg*6.0, S2, 30.6, .26, .7); mushroom(A, sg*5.6, S1, 39.0, .26, .7); flagbag(A, sg*4.9, S2, 34.9, 1.3)
        x, z, W = wallspot((6.95, 27.4), (6.95, 45.1), .62); carley(A, sg*(x+.32), fc(x, z)+1.15, z+.9, 1.2, 2.4, RY(sg*W) @ RX(1.45))
        lamp24(A, sg*6.3, S2, 27.6, sg*1.5) if False else None; signal12(A, sg*3.6, S2, 39.4, sg*.7, 1.3)
        # two spare topmast lengths and the ladders stowed along her slanting wall
        a_, b_ = Vector((sg*6.7, S1+1.75, 34.7)), Vector((sg*3.2, S1+1.75, 41.1)); n_ = Vector((sg*.88, 0, .48)); [A.tube([a_+n_*.2+Vector((0, -.35*k, 0)), b_+n_*.2+Vector((0, -.35*k, 0))], .07, 8, 'wood') for k in (0, 1)]; [A.box(.1, .62, .3, *(a_.lerp(b_, t)+n_*.12+Vector((0, -.18, 0))), .02, 'grey', RY(sg*1.07)) for t in (.2, .8)]


# ---- her conning tower ---------------------------------------------------------------------------------------------------------------------
def conning(out):
    C = P('Conning_Tower'); out.append(C); C.crease = 28; z = 41.45; R = 2.55; n = 40; ov_ = lambda k, h: [((R*k)*math.cos(t), h, z+(R*k)*math.sin(t)*(1.0 if math.sin(t) > 0 else .92)) for t in [2*pi*i/n for i in range(n)]]
    C.loft([ov_(1, S1-.1), ov_(1, CT-.16), ov_(1.02, CT-.14), ov_(1.02, CT-.02), ov_(.96, CT+.05), ov_(.9, CT+.1)], 'grey'); C.tube(ov_(1.012, CT-.82), .035, 5, 'grey', closed=True); C.tube(ov_(1.012, CT-.36), .035, 5, 'grey', closed=True); C.tube(ov_(1.012, S1+.02), .09, 6, 'dark', closed=True)
    for t in [2*pi*k/12+.26 for k in range(12)]: x, zz = R*math.cos(t), z+R*math.sin(t)*(1 if math.sin(t) > 0 else .92); C.push(T(x, CT-.59, zz) @ RY(pi/2-t)); C.box(.86, .3, .08, 0, 0, .0, .03, 'grey'); C.cube(.7, .1, .03, 0, 0, .045, 'black'); [C.bolt(e, .1, .03, .024, ax='z', mat='grey') for e in (-.38, .38)]; C.pop()
    for s in (1, -1): C.push(T(0, 0, z) @ RY(s*1.0)); C.rungs(0, S1+.3, CT, R+.02, 'z+', .42, .32, .12); C.pop()
    C.door(0, S2+.1, z-R*.92, 'z-', .66, 1.55); [C.bolts(26, R*.955, 0, CT+.04, z, r=.026)]
    # the revolving hood on its roof, its rangefinder through it
    y = CT+.08; zz = z-.35; o = lambda k: [(w*k, zz+d*k) for w, d in ((.62, -1.05), (1.25, -.6), (1.35, .15), (.85, .95), (0, 1.15))]; f_ = lambda k: [(-x, q) for x, q in o(k)[:4]]+o(k)[::-1]
    C.loft([[(x, y+h, q) for x, q in f_(k)] for k, h in ((1.06, 0), (1.06, .12), (1, .16), (.86, .95), (.72, 1.12))], 'grey'); C.tube([(x, y+.12, q) for x, q in f_(1.06)], .03, 5, 'grey', closed=True); C.cyl(.15, 3.0, 0, y+.62, zz-.1, 'x', 16, .02, 'grey'); [C.box(.26, .26, .12, e*1.36, y+.62, zz+.06, .03, 'grey') for e in (1, -1)]
    for t, r_ in ((0, 1.02), (.75, 1.0), (-.75, 1.0)): C.push(T(r_*math.sin(t), y+.6, zz+r_*math.cos(t)) @ RY(t) @ RX(-.2)); C.box(.46, .22, .08, 0, 0, 0, .03, 'grey'); C.cube(.34, .09, .03, 0, 0, .045, 'black'); C.pop()


# ---- her bridges -------------------------------------------------------------------------------------------------------------------------------
B1 = [(3.6, 30.1), (4.75, 31.5), (3.55, 35.4), (2.15, 38.3), (1.3, 40.7), (.75, 41.55)]                       # the navigating bridge: a long wedge round the legs of her mast
B2 = [(3.0, 34.5), (3.35, 35.2), (2.2, 38.4), (1.55, 40.6), (.9, 41.7), (.35, 42.0)]                          # the compass platform over it, round-nosed
CH = [(2.35, 34.9), (2.35, 36.6), (1.5, 39.2), (1.1, 40.5), (.5, 41.0)]                                        # the chart house between


def bridges(out):
    B = P('Bridge'); out.append(B); B.crease = 26; b1, b2 = B1, B2
    deck_plate(B, both(b1), BR, .1, 'wood'); pts = [(-x, z) for x, z in b1[1:]]; shield(B, b1[1:]+[(-x, z) for x, z in b1[:0:-1]], BR-.28, BR+1.12, every=1.05); [rails(B, [(s*x, z) for x, z in b1[:2]], BR, closed=False, every=.8) for s in (1, -1)]; rails(B, [(-3.6, 30.1), (3.6, 30.1)], BR, closed=False, every=1.1)
    deck_plate(B, both(b2), UB, .1, 'wood'); shield(B, b2+[(-x, z) for x, z in b2[::-1]], UB-.22, UB+1.45, every=.95); windscreen(B, b2[1:]+[(-x, z) for x, z in b2[:0:-1]], UB+1.45)
    # the chart house: glazed all round before, doors aft; the windows drop in frames
    c = both(CH); B.prism(c, BR-.01, UB-.09, 'grey', bottom=False, top=False); footband(B, c, BR); fit(B, CH, BR, UB-.12, [(0, .5, 'd')])
    for i, n in ((1, 3), (2, 2), (3, 1)):
        for k in range(n):
            x, z, W = wallspot(CH[i], CH[i+1], (k+.5)/n); w = min(.72, math.dist(CH[i], CH[i+1])/n-.14)
            for s in (1, -1): B.push(T(s*x, BR+1.42, z) @ RY(s*W)); B.box(w+.1, .72, .05, 0, 0, 0, .02, 'grey'); B.cube(w, .6, .03, 0, 0, .02, 'glass'); B.cube(.035, .6, .05, 0, 0, .02, 'grey'); B.box(w+.12, .035, .14, 0, .39, .05, .01, 'grey'); B.pop()
    B.box(.78, .72, .05, 0, BR+1.42, CH[-1][1]+.0, .02, 'grey'); B.cube(.68, .6, .03, 0, BR+1.42, CH[-1][1]+.02, 'glass')
    # what stands under her bridge: a light deckhouse abaft the conning tower, the posts and braces that hold her platforms up
    h = [(1.7, 34.6), (1.7, 37.9), (.9, 38.5)]; hc = both(h); B.prism(hc, S2-.02, BR-.12, 'grey', bottom=False, top=False); footband(B, hc, S2); fit(B, h, S2, BR-.12, [(0, .3, 'd'), (0, .75, 's')])
    P_ = [(4.35, 31.7), (3.3, 34.9), (2.55, 36.9)]
    for sg in (1, -1):
        for w, z in P_: B.tube([(sg*w, S2, z), (sg*w, BR-.1, z)], .075, 9, 'grey'); B.lathe([(.16, 0), (.16, .04), (.08, .1)], sg*w, S2, z, 'y', 10, 'grey')
        for (w0, z0), (w1, z1) in zip(P_, P_[1:]): B.rod((sg*w0, S2+.3, z0), (sg*w1, BR-.2, z1), .035, 6, 'grey'); B.rod((sg*w1, S2+.3, z1), (sg*w0, BR-.2, z0), .035, 6, 'grey')
        for (w, z), o in (((4.2, 32.0), 0), ((3.2, 35.2), 0)): B.beam((sg*w, BR-.2, z), (sg*.5, BR-.2, z), .1, .22, 'grey')
        for w, z in ((2.75, 35.6), (1.9, 38.3)): B.tube([(sg*w, BR, z), (sg*w, UB-.1, z)], .055, 8, 'grey'); 
        for a, b in zip(b2[1:4], b2[2:5]): x, z, W = wallspot(a, b, .5); bracket(B, (sg*(x-.75*math.sin(W)), z-.75*math.cos(W)), (sg*x, z), UB-.1, .7)
        lamp24(B, sg*3.35, BR, 33.6, sg*1.4); lamp24(B, sg*2.2, UB, 36.2, sg*1.2); target_post(B, sg*2.75, BR, 36.7, sg*.9); target_post(B, sg*1.0, UB, 39.9, sg*.5); semaphore(B, sg*1.75, UB, 37.6, sg*.4); lookout(B, sg*2.3, UB, 35.4, sg*1.7); ready_box(B, sg*2.9, BR, 31.2, .8, .8, .42, 0)
        voicepipes(B, sg*1.35, UB, 38.6, sg*.3, 3); signal12(B, sg*3.95, BR, 32.6, sg*1.2, 1.25)
        B.stairs((sg*2.9, S2, 28.4), (sg*2.7, BR, 31.0), .6); B.stairs((sg*3.0, BR, 32.4), (sg*2.5, UB, 35.2), .5) if sg > 0 else None
    binnacle(B, 0, UB, 40.6); binnacle(B, 0, UB, 37.4); B.box(1.0, .95, .6, .0, UB+.48, 35.9, .04, 'grey'); duckboard(B, 0, UB+.02, 39.2, 1.8, 2.2); stand_box(B, .9, UB, 41.0, 0, 0); stand_box(B, -.9, UB, 41.0, 0, 1)
    B.tube([(b2[2][0], UB+2.35, b2[2][1])]+[(x, UB+2.35, z) for x, z in b2[3:]]+[(-x, UB+2.35, z) for x, z in b2[:1:-1]], .03, 6, 'grey'); [B.rod((s*x, UB+1.4, z), (s*x, UB+2.35, z), .025, 5, 'grey') for x, z in b2[2:] for s in (1, -1)]                      # the rail her awning is spread on


# ---- her foremast: a tripod, its struts raking aft ---------------------------------------------------------------------------------------------------
def leg(q, h, top=38.6, z0=30.15, z1=34.45): t = (h-20.7)/(top-20.7); return (q*lerp(3.25, .52, t), Y(h), lerp(z0, z1, t))


def cab(M_, zc, y, w, l, h, fd, seed=0):
    """A spotting top's cab: its walls, a row of framed windows all round, a roof that slopes up to its fore end."""
    o = [(w, zc-l/2*fd), (w, zc+l/2*fd-.35*fd), (w-.35, zc+l/2*fd)]; o = o if fd > 0 else o[::-1]; c = both(o); r = lambda x, z: y+h+.16*(z-zc)*fd/l
    M_.prism(c, y, lambda x, z: r(x, z), 'grey', bottom=False, top=False); k = [(x*1.09, zc+(z-zc)*1.07) for x, z in c]; M_.prism(k, lambda x, z: r(x, z)-.01, lambda x, z: r(x, z)+.1, 'grey'); footband(M_, c, y); M_.tube([(x*1.01, y+.98, z) for x, z in c], .03, 5, 'grey', closed=True)
    for (ax, az), (bx, bz) in zip(c, c[1:]+c[:1]):
        l_ = math.dist((ax, az), (bx, bz)); n = max(1, int(l_/.78)); W = math.atan2(bz-az, -(bx-ax)); m = ((ax+bx)/2, (az+bz)/2); W += 0 if m[0]*math.sin(W)+(m[1]-zc)*math.cos(W) > 0 else pi
        for i in range(n): t = (i+.5)/n; x, z = lerp(ax, bx, t), lerp(az, bz, t); v = min(.8, l_/n-.1); M_.push(T(x, y+1.42, z) @ RY(W)); M_.box(v, .72, .05, 0, 0, 0, .02, 'grey'); M_.cube(v-.12, .58, .03, 0, 0, .02, 'glass'); M_.cube(.03, .58, .05, 0, 0, .02, 'grey'); M_.pop()


def tray(M_, o, y, h=1.05, z=0.0, kn=1.4):
    """A platform on a mast behind a bulwark: `o` its port outline from aft; knees with lightening holes from the mast out."""
    c = both(o); deck_plate(M_, c, y, .09, 'deck'); shield(M_, c, y-.2, y+h, closed=True, every=1.0)
    for x, zz in [q for q in c if abs(q[0]) > .3]: r = math.hypot(x, zz-z)-.05; M_.push(T(0, y-.09, z) @ RY(math.atan2(x, zz-z))); M_.side([(.3, 0), (r, 0), (r, -.12), (.4, -min(kn, r*.6))], .05, 0, mat='grey'); M_.pop()


def star(M_, zc, y, fd):
    """The wide pointed platform under her tops, on webs cut out to save weight."""
    o = [(1.5, zc-4.1), (4.75, zc-1.35), (4.75, zc-.95), (1.35, zc+4.15)] if fd > 0 else [(1.35, zc-4.15), (4.75, zc+.95), (4.75, zc+1.35), (1.5, zc+4.1)]; c = both(o); deck_plate(M_, c, y, .09, 'deck'); lines_on(M_, c+[c[0]], y, h=.95, every=1.1)
    for x, zz in c+[(0, zc+4.1), (0, zc-4.1)]:
        r = math.hypot(x, zz-zc)-.06; M_.push(T(0, y-.09, zc) @ RY(math.atan2(x, zz-zc))); d = min(1.45, r*.36); lo = lambda t: -lerp(d, .12, t); n = 4
        M_.beam((0, -.05, .35), (0, -.05, r), .16, .08, 'grey'); M_.beam((0, -d, .35), (0, -.14, r), .16, .08, 'grey')                                              # its two booms
        for k in range(n+1): t = k/n*.92; zz_ = lerp(.35, r, t); M_.box(.05, -lo(t)+.04, .2, 0, lo(t)/2-.02, zz_, .01, 'grey')
        M_.pop()


def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, S2-.05, FM), (0, TOP+.4, FM)], .48, 28, 'grey'); M_.lathe([(.85, 0), (.85, .12), (.6, .24), (0, .24)], 0, S2, FM, 'y', 28, 'grey')
    for q in (1, -1): M_.tube([leg(q, 20.7), leg(q, 38.6)], .42, 24, 'grey'); a = leg(q, 20.75); M_.lathe([(.7, 0), (.7, .1), (.5, .2), (0, .2)], a[0], S2, a[2], 'y', 22, 'grey')
    M_.lathe([(.62, Y(37.4)), (1.05, Y(37.7)), (1.05, Y(38.3)), (.62, Y(38.6))], 0, 0, FM-.28, 'y', 28, 'grey'); ladder(M_, lambda v: (0, FM), S2+.4, TOP-.2, .48, 1)
    # the rangefinder's platform, held out before the mast on one deep web
    y = Y(34.35); tray(M_, [(1.05, 34.5), (1.05, 37.4), (.55, 38.0)], y, 1.0, FM); M_.side([(FM+.4, y-.1), (37.4, y-.1), (FM+.75, y-5.2), (FM+.4, y-5.4)], .16, 0, mat='grey'); M_.lathe([(.26, 0), (.2, .1), (.17, .85), (0, .85)], 0, y, 36.7, 'y', 16, 'grey'); M_.cyl(.14, 2.8, 0, y+1.1, 36.7, 'x', 16, .02, 'grey'); M_.box(.5, .46, .5, 0, y+1.1, 36.6, .05, 'grey'); [M_.box(.24, .24, .12, e*1.25, y+1.1, 36.86, .03, 'grey') for e in (1, -1)]
    # the 6-inch guns' spotting place, a box round the mast; her top over it
    y = Y(38.62); tray(M_, [(1.35, 33.25), (1.35, 38.2), (1.05, 38.5)], y, 1.1, FM); target_post(M_, .7, y, 37.6, .3); target_post(M_, -.7, y, 37.6, -.3); [lookout(M_, s*.8, y, 36.0, s*.7) for s in (1, -1)]
    star(M_, FM, TOP, 1); cab(M_, 35.0, TOP, 1.45, 4.2, 2.1, 1); M_.box(.7, .06, .7, 0, TOP+2.24, 34.4, .02, 'grey'); M_.box(1.5, .5, 1.0, 0, TOP+2.45, 35.9, .06, 'grey'); [M_.cube(.36, .16, .03, e, TOP+2.5, 36.41, 'glass') for e in (-.4, .4)]                              # the director's sight looks out of its roof
    z = 33.4; r = table([(TOP-3.2, .19), (Y(46), .15), (Y(58), .05)]); pole(M_, (0, TOP-3.2, z), (0, Y(58), z), r); [M_.box(.7, .3, 1.7, 0, v, (z+FM)/2, .05, 'grey') for v in (TOP-2.9, TOP-.3)]; yard_on(M_, Y(40.6), z-.35, 5.4, .09); yard_on(M_, Y(51), z, 3.2, .06); M_.lathe([(.1, 0), (.14, .08), (0, .18)], 0, Y(58), z, 'y', 12, 'dark')
    # the range clock on her top's face
    M_.push(T(0, Y(40.35), FM+.55)); M_.lathe([(0, 0), (.62, 0), (.66, .04), (.62, .08), (0, .08)], 0, 0, 0, 'z', 28, 'grey'); M_.lathe([(.55, .085), (0, .085)], 0, 0, 0, 'z', 28, 'white'); M_.beam((0, 0, .1), (.2, .36, .1), .05, .02, 'black'); M_.beam((0, 0, .1), (-.3, .1, .1), .05, .02, 'black'); M_.pop()


# ---- her two funnels, the fore one fat, the after one narrow -------------------------------------------------------------------------------------------
F1, F2 = 26.7, -21.1


def stack_(B, z, hw, hl, h0, top, base):
    n = 60; sq = .22; O = oval(hw, hl, n, sq); C = lambda e, h: [(x*(1+e/hw), h, z+q*(1+e/hl)) for x, q in O]
    B.loft([C(.55, h0-.1), C(.55, h0+.5), C(.5, h0+.62), C(.02, h0+.95)], 'grey', caps=False); B.tube(C(.55, h0+.5), .045, 6, 'grey', closed=True)
    B.loft([C(0, h0), C(0, top-1.5), C(.05, top-1.46), C(.05, top-1.3), C(0, top-1.25), C(0, top-.85), C(.22, top-.5), C(.24, top-.42), C(.24, top-.34), C(.05, top-.28), C(.05, top), C(-.08, top), C(-.12, top-2.6)], 'grey', caps=False); c = C(-.11, top-2.5); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black')
    for i in range(0, n, 5): a, b = C(.004, h0+.9)[i], C(.004, top-1.5)[i]; B.beam(a, b, .08, .03, 'grey')                        # the straps over the joints of her plates
    for h in [lerp(h0+2.6, top-3.0, i/3) for i in range(4)]: B.tube(C(.012, h), 1, mat='grey', closed=True, sq=(.12, .05))
    B.tube(C(.16, top-2.2), .02, 5, 'rail', closed=True); [B.rod(C(0, top-2.2)[i], C(.16, top-2.2)[i], .015, 4, 'rail') for i in range(0, n, 5)]
    # the cage over its mouth: ribs up to a ridge
    for i in range(0, n, 6): a = C(-.02, top)[i]; B.tube([a, (a[0]*.62, top+.72, z+(a[2]-z)*.72), (0, top+1.0, z+max(-hl*.35, min(hl*.35, a[2]-z)))], .03, 5, 'dark')
    B.tube([(0, top+1.0, z-hl*.35), (0, top+1.0, z+hl*.35)], .035, 5, 'dark'); B.tube([(x*.62, top+.72, z+q*.72) for x, q in O], .025, 5, 'dark', closed=True)
    for e in (1, -1):                                                                                                           # steam pipes before and abaft it
        for x in (-.36, .36) if hw > 2 else (-.24, .24): zz = z+e*(hl+.24); B.tube([(x, h0+.6, zz), (x, top-2.6-(.8 if e < 0 else 0), zz)], .13, 12, 'grey'); hh = top-2.65-(.8 if e < 0 else 0); B.lathe([(.13, 0), (.19, .14), (.19, .36), (.13, .38)], x, hh, zz, 'y', 14, 'grey'); [B.cube(.32, .08, .34, x, lerp(h0+1.5, top-4, k/2), z+e*(hl+.14), 'grey') for k in range(3)]
    for s in (1, -1): x = s*(hw+.0); B.rungs(x, h0+1.1, top-1.4, z+.6*s, 'x+' if s > 0 else 'x-', .42, .33, .13)


def funnels(out):
    B = P('Funnels'); out.append(B); B.crease = 32; stack_(B, F1, 2.36, 2.95, S2, Y(31.2), 0); stack_(B, F2, 1.52, 2.8, AR, Y(31.2), 0)
    o = both([(2.0, 23.4), (3.05, 24.4), (3.05, 29.2), (2.2, 30.0)]); B.prism(o, S2-.02, S2+.42, 'grey', bottom=False); B.tube([(x, S2+.42, z) for x, z in o], .04, 5, 'grey', closed=True)
    for s in (1, -1):
        [louvre(B, s*3.06, S2+.22, z, s, 1.2, .3, 3, .06) if False else B.cube(.05, .26, .24, s*3.06, S2+.2, z, 'dark') for z in [24.8+.42*k for k in range(10)]]
        x, zz = s*.95, F1+2.95+.75; B.box(.7, .08, .8, x, Y(27.6), F1+2.95+.42, .02, 'grey'); bracket(B, (x, F1+2.8), (x, zz), Y(27.56), .5); B.lathe([(.09, 0), (.12, .3), (.3, .85), (.32, .9), (.24, .9), (.06, .3)], x, Y(27.64), zz-.2, 'y', 16, 'brass')                         # her sirens


# ---- her boats at their davits abreast the bridge, on tall frames ------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B)
    for sg in (1, -1):
        x, v, z = sg*8.65, Y(24.1), 31.0; B.whaleboat(x, v, z, 9.1, 2.35, 1.1, cover=False, gripes=(-2.4, 2.4)); xi = 7.25
        for zz in (27.7, 34.3):
            B.tube([(sg*xi, S1, zz), (sg*xi, Y(26.2), zz), (sg*(xi+.12), Y(26.75), zz), (sg*(xi+.6), Y(27.05), zz), (sg*8.65, Y(26.95), zz)], .1, 10, 'grey'); B.cube(.14, .26, .14, x, Y(26.75), zz, 'dark'); e = 1 if zz > z else -1; B.rod((x, Y(26.7), zz), (x, v+1.35, zz-e*.5), .014, 4, 'rail'); B.rod((x+.08, Y(26.7), zz), (x+.08, v+1.35, zz-e*.5), .014, 4, 'rail')
            B.beam((sg*(xi-.05), v+.0, zz), (sg*8.9, v-.08, zz), .1, .16, 'grey'); B.rod((sg*xi, Y(22.6), zz), (sg*8.5, v-.12, zz), .05, 7, 'grey'); B.beam((sg*xi, S2-.05, zz), (sg*7.0, S2-.05, zz), .1, .1, 'grey')
        lo, hi = Y(20.8), Y(23.9)
        for a, b in (((lo, 27.7), (hi, 34.3)), ((hi, 27.7), (lo, 34.3))): B.rod((sg*xi, a[0], a[1]), (sg*xi, b[0], b[1]), .045, 7, 'grey')
        for h in (22.4, 24.0): B.rod((sg*xi, Y(h), 27.7), (sg*xi, Y(h), 34.3), .05, 7, 'grey')
        B.lathe([(0, 0), (.42, 0), (.42, .04), (0, .04)], sg*xi, Y(22.38), z, 'x' if sg > 0 else '-x', 18, 'grey')
        for zz in (29.6, 32.4): B.box(.3, .3, .2, x, v-.02, zz, .03, 'wood')


# ---- the derrick post between Tuesday and Wednesday, the house on legs at its foot --------------------------------------------------------------------------
def derrick(out):
    B = P('Derrick_Post'); out.append(B); B.crease = 30; z = 2.65; d = fc(0, z); y0, y1 = Y(20.55), Y(21.95)
    B.tube([(0, d-.1, z), (0, Y(36.6), z)], .47, 30, 'grey'); B.lathe([(.9, 0), (.9, .14), (.62, .3), (0, .3)], 0, d, z, 'y', 28, 'grey'); r = table([(Y(35.6), .2), (Y(47), .06)]); pole(B, (0, Y(35.6), z-.55), (0, Y(47), z-.55), r); [B.box(.6, .26, 1.0, 0, Y(h), z-.3, .04, 'grey') for h in (35.8, 36.5)]; B.lathe([(.55, 0), (.55, .14), (.2, .24), (0, .24)], 0, Y(36.6), z, 'y', 28, 'grey')
    # the house: a flat box athwart her on six legs, a gangway through under it, lamps' switches and lockers on its roof
    o = [(3.4, z-1.15), (3.4, z+1.15)]; c = both(o); B.prism(c, y0, y1, 'grey'); [B.tube([(x, y, zz) for x, zz in c], .04, 5, 'grey', closed=True) for y in (y0, y1)]; k = both([(3.75, z-1.4), (3.75, z+1.4)]); deck_plate(B, k, y1+.08, .08, 'deck'); lines_on(B, k+[k[0]], y1+.08, every=1.2)
    for x in (-3.1, -1.5, 1.5, 3.1):
        for e in (-.95, .95): B.tube([(x, d-.05, z+e), (x, y0, z+e)], .09, 10, 'grey'); B.lathe([(.18, 0), (.18, .05), (.1, .1)], x, d-.02, z+e, 'y', 12, 'grey')
    for s in (1, -1):
        B.rod((s*3.1, d+.2, z-.95), (s*3.1, y0-.1, z+.95), .035, 6, 'grey'); B.rod((s*3.1, d+.2, z+.95), (s*3.1, y0-.1, z-.95), .035, 6, 'grey'); B.rod((s*1.5, d+.4, z-.95), (s*3.1, y0-.1, z-.95), .035, 6, 'grey'); B.rungs(s*2.3, d+.3, y1+.9, z+1.15, 'z+', .42, .33, .11)
        carley(B, s*3.62, (y0+y1)/2-.2, z, 1.2, 2.3, RY(s*pi/2) @ RX(1.48)); [B.port(x*s, y0+.75, z+1.152, 'z+', .16) for x in (.8, 1.5)]; [B.port(x*s, y0+.75, z-1.152, 'z-', .16) for x in (.8, 1.5, 2.6)]; ready_box(B, s*2.6, y1+.08, z+.5, .9, .8, .42, 0); ready_box(B, s*2.6, y1+.08, z-.6, .9, .8, .42, 0); lamp24(B, s*1.45, y1+.08, z-.2, s*1.5)
        [bracket(B, (s*3.4, z+e), (s*3.72, z+e), y1, .5) for e in (-.8, .8)]
    B.door(0, y0-.0, z-1.15, 'z-', .1, .1) if False else None
    # the two round stages up it, the goosenecks of her two booms, the booms themselves laid aft to rest on their crutch at the after funnel
    for h, r_ in ((28.65, 1.25), (31.45, 1.3)): y = Y(h); B.lathe([(.47, y-.5), (.8, y-.12), (r_, y-.08), (r_, y), (0, y)], 0, 0, z, 'y', 32, 'grey'); shield(B, ring_of(0, z, r_-.02, 0, 2*pi, 20), y-.08, y+.95, closed=True, every=.9); [bracket(B, (.44*math.sin(t), z+.44*math.cos(t)), ((r_-.05)*math.sin(t), z+(r_-.05)*math.cos(t)), y-.08, .75) for t in (.4, 1.45, 2.5, 3.5, 4.6, 5.6)]
    ladder(B, lambda v: (0, z), y1+.4, Y(36), .47, 1); B.lathe([(.8, Y(24.0)), (.8, Y(24.2)), (.5, Y(24.4))], 0, 0, z, 'y', 28, 'grey')
    for s in (1, -1):
        a, b = Vector((s*.52, Y(24.75), z-.75)), Vector((s*.95, Y(26.2), -15.6)); u = b-a; B.box(.34, .5, .5, s*.5, Y(24.7), z-.52, .05, 'grey'); [B.tube([a+u*t0, a+u*t1], q, 18, 'grey') for t0, t1, q in ((0, .06, .16), (.06, .94, .23), (.94, 1, .15))]; [B.tube([a+u*(t-.006), a+u*(t+.006)], .27, 18, 'grey') for t in (.07, .36, .66, .93)]
        for e in (0, .12): B.rod((s*(.2+e), Y(35.4), z-.4), tuple(b+Vector((e, .25, .3))), .016, 4, 'rail')
        B.cyl(.2, .22, s*.3, Y(35.4), z-.45, 'x', 16, .02, 'dark'); B.lathe([(.2, -.09), (.24, 0), (.2, .09), (0, .1)], b.x, b.y+.35, b.z+.4, 'x', 16, 'dark'); B.lathe([(0, -.26), (.12, -.2), (.16, 0), (.12, .2), (0, .26)], b.x, b.y-.55, b.z+.3, 'y', 12, 'dark')
    for s in (1, -1): B.tube([(s*2.2, AR, -16.95), (s*1.35, Y(25.85), -15.6)], .08, 8, 'grey')
    B.beam((-1.5, Y(25.86), -15.6), (1.5, Y(25.86), -15.6), .16, .2, 'grey')


# ---- her after superstructure ----------------------------------------------------------------------------------------------------------------------
E = [(2.25, -34.3), (7.65, -23.0), (4.2, -16.95)]


def after(out):
    A = P('After_Superstructure'); out.append(A); A.crease = 26; f0 = lambda x, z: qd(x, z)-.06; f1 = AR
    holed(A, E[0], E[1], f0, f1, [(9.55, 12.6, Y(13.8), Y(15.5)), (5.0, 8.2, Y(16.65), Y(18.25)), (9.9, 12.7, Y(18.72), Y(20.35)), (5.3, 8.1, Y(18.72), Y(20.35))][:0] or [])if False else None
    # its long slanting walls in four strakes, each with its own ports: her last 6-inch low down, the pair above it, the 3-inch over them
    for y0, y1, h in ((f0, Y(15.85), [(9.5, 12.5, Y(13.75), Y(15.45))]), (Y(15.85), S1, [(5.6, 8.7, Y(16.65), Y(18.1))]), (S1, AR, [(5.3, 7.9, Y(18.72), Y(20.3)), (9.7, 12.3, Y(18.72), Y(20.3))])): holed(A, E[0], E[1], y0, y1, h, back=2.4 if y0 != f0 else 2.0)
    holed(A, E[1], E[2], lambda x, z: on(x, z)-.06, AR, []); c = both(E); A.wall([(-2.25, -34.3), (2.25, -34.3)], f0, AR, .05); [A.wall([(0, -18.15), (4.2, -16.95)][::s] if s > 0 else [(-4.2, -16.95), (0, -18.15)], lambda x, z: on(x, z)-.06, AR, .05) for s in (1, -1)]
    o = [(-2.25, -34.3), (2.25, -34.3), (7.65, -23.0), (4.2, -16.95), (0, -18.15), (-4.2, -16.95), (-7.65, -23.0)]; A.prism(o, AR-.09, AR, 'grey', top=False); A.prism(o, AR, AR+.002, 'deck', bottom=False); A.tube([(x, AR, z) for x, z in o], .05, 6, 'grey', closed=True); footband(A, [q for q in o[:3]]+[(0, -23.0)], qd) if False else None
    a_ = math.atan2(1.2, 4.2)                                                       # the hollow its fore end leaves for Wednesday's muzzles, and what is let into it
    for s in (1, -1):
        A.push(T(s*2.1, 0, -17.55) @ RY(-s*a_) @ T(0, 0, .06)); [A.port(e, on(0, -17)+v, .0, 'z+', .16) for v in (1.55, 4.0) for e in ((-1.2, 1.2) if v > 2 else (s*1.3,))]; A.door(-s*.5, on(0, -17)+.12, .0, 'z+', .72, 1.62); A.box(1.0, .7, .07, 0, on(0, -17)+3.95, .03, .03, 'grey'); [A.cube(.86, .05, .05, 0, on(0, -17)+3.7+.13*k, .08, 'dark') for k in range(5)]; A.pop()
    for h in (15.85, 18.3): [A.tube([(s*(x+.02), Y(h), z) for x, z in E[:2]], .035, 5, 'grey') for s in (1, -1)]
    fit(A, E[:2], qd, Y(15.85), [(0, .07, 's'), (0, .16, 'd'), (0, .26, 's'), (0, .36, 'g'), (0, .46, 's'), (0, .56, 'd'), (0, .65, 's')]); fit(A, E[:2], Y(15.85), S1, [(0, .08, 's'), (0, .2, 's'), (0, .32, 's'), (0, .76, 's'), (0, .88, 's')]); fit(A, E[:2], S1, AR-.7, [(0, .1, 's'), (0, .2, 's'), (0, .3, 's')]); fit(A, E[1:], lambda x, z: on(x, z), Y(18.4), [(0, .3, 'd'), (0, .6, 's'), (0, .85, 's')]); fit(A, E[1:], Y(18.4), AR, [(0, .3, 's'), (0, .6, 'g'), (0, .85, 's')])
    [A.port(w, qd(0, -34.3)+v, -34.32, 'z-', .17) for w in (-1.5, 1.5) for v in (1.6, 4.1, 6.4)]; A.door(0, qd(0, -34.3)+.1, -34.32, 'z-', .8, 1.7); A.push(T(0, Y(17.2), -34.32) @ RY(pi)); A.box(1.2, .9, .06, 0, 0, .03, .03, 'grey'); A.pop()
    for s in (1, -1):
        rails(A, [(s*x, z) for x, z in ((2.2, -34.2), (7.55, -23.0), (4.2, -17.05))], AR, closed=False, every=1.4)
        x, z, W = wallspot(E[0], E[1], .13); carley(A, s*(x+.3*math.sin(W)), Y(19.6), z+.3*math.cos(W), 1.2, 2.4, RY(s*W) @ RX(1.48))
        A.push(T(s*wallspot(E[0], E[1], .47)[0], 0, wallspot(E[0], E[1], .47)[1]) @ RY(s*W)); A.rungs(0, qd(4, -29)+.4, AR+.6, .0, 'z+', .42, .33, .12) if False else None; A.pop()
        # the shutters of her upper ports swung out flat, spars and a boom in brackets along the wall
        for u, h, w_ in ((3.4, 18.9, 2.9), (3.6, 16.2, 2.4)):
            x, z, W = wallspot(E[0], E[1], u/13.07); A.push(T(s*(x+.06*math.sin(W)), Y(h)+.75, z+.06*math.cos(W)) @ RY(s*W)); A.box(w_, 1.3, .06, 0, 0, .02, .04, 'grey'); [A.cube(w_*.96, .05, .05, 0, v, .06, 'grey') for v in (-.4, .4)]; [A.cyl(.03, .22, e, .66, .06, 'x', 8, .005, 'dark') for e in (-w_*.35, 0, w_*.35)]; A.pop()
        a_, b_ = [wallspot(E[0], E[1], t) for t in (.12, .44)]; A.tube([(s*(q[0]+.32*math.sin(q[2])), Y(18.42), q[1]+.32*math.cos(q[2])) for q in (a_, b_)], .11, 10, 'wood')
        trunk_v(A, s*3.55, AR, -20.4, 1.7, 2.2, 1.15); trunk_v(A, s*3.5, AR, -23.6, 1.3, 1.4, .95); ready_box(A, s*6.3, AR, -23.6, 1.0, .8, .46, 0); ready_box(A, s*3.3, AR, -28.7, .9, .8, .42, 0); A.lathe([(.85, -.02), (.85, .06), (0, .06)], s*5.0, AR, -25.4, 'y', 40, 'grey'); cowl(A, s*2.0, AR, -26.0, .3*s, .26, 1.5); mushroom(A, s*5.0, AR, -21.4, .28, .75)
    # her after control tower and its hood
    z = -32.6; A.lathe([(1.72, AR), (1.72, Y(22.75)), (1.66, Y(22.86)), (0, Y(22.9))], 0, 0, z, 'y', 44, 'grey'); A.ring(1.73, .03, 0, Y(22.3), z, 'y', 44, 4, 'grey'); [(A.push(T(0, Y(22.52), z) @ RY(t)), A.box(.6, .24, .1, 0, 0, 1.7, .03, 'grey'), A.cube(.46, .09, .03, 0, 0, 1.755, 'black'), A.pop()) for t in (.45, 1.35, 2.25, pi, -.45, -1.35, -2.25)]; A.door(0, AR+.1, z+1.7, 'z+', .1, .1) if False else None
    # the lamps' platform over it: a cross in plan, its two wings rounded; the rangefinder's tub up behind it on four legs
    lp = [(0, -35.3), (1.5, -35.2), (2.4, -34.75), (3.3, -34.6), (3.9, -33.9), (3.95, -33.1), (3.5, -32.4), (2.95, -32.0), (2.95, -27.9), (0, -27.9)]; c = [(x, z) for x, z in lp]+[(-x, z) for x, z in lp[-2:0:-1]]; deck_plate(A, c, LP, .1, 'deck'); shield(A, c, LP-.2, LP+1.08, closed=True, every=1.05)
    for s in (1, -1):
        for w, z in ((2.7, -28.2), (2.7, -31.6), (1.5, -34.4)): A.tube([(s*w, AR, z), (s*w, LP-.1, z)], .07, 9, 'grey')
        for z in (-29.0, -31.0): A.beam((-2.8, LP-.2, z), (2.8, LP-.2, z), .09, .2, 'grey')
        for x, z, x1, z1 in ((1.15, -34.0, 1.05, -34.4), (1.0, -35.0, 1.15, -36.1)): A.tube([(s*x, LP, z), (s*x1, RF-.1, z1)], .06, 8, 'grey')
        A.rod((s*1.15, LP+.1, -34.0), (s*1.12, RF-.15, -36.0), .035, 6, 'grey'); lamp24(A, s*2.3, LP, -31.0, s*1.5); target_post(A, s*.75, RF, -34.6, s*2.2)
    z = -35.0; A.lathe([(0, RF-.09), (1.6, RF-.09), (1.6, RF), (0, RF)], 0, 0, z, 'y', 36, 'grey'); shield(A, ring_of(0, z, 1.58, 0, 2*pi, 24), RF-.12, RF+1.05, closed=True, every=1.0); A.lathe([(.26, 0), (.2, .1), (.17, .9), (0, .9)], 0, RF, z, 'y', 16, 'grey'); A.cyl(.14, 2.75, 0, RF+1.3, z, 'x', 16, .02, 'grey'); A.box(.5, .46, .5, 0, RF+1.3, z, .05, 'grey'); [A.box(.24, .24, .12, e*1.22, RF+1.3, z-.16, .03, 'grey') for e in (1, -1)]; [A.tube([(1.5*math.sin(t), RF+1.0, z+1.5*math.cos(t)), (1.5*math.sin(t), RF+2.1, z+1.5*math.cos(t)), (1.3*math.sin(t), RF+2.3, z+1.3*math.cos(t))], .025, 5, 'rail') for t in (.8, 2.35, 3.93, 5.5)]
    A.stairs((0, AR, -26.4), (0, LP, -28.4), .6)


# ---- her mainmast, a tripod like the fore one ------------------------------------------------------------------------------------------------------------
def mleg(q, h): t = (h-21.5)/(38.8-21.5); return (q*lerp(2.35, .45, t), Y(h), lerp(-31.75, -28.75, t))


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; M_.tube([(0, AR-.05, AM), (0, TOP+.4, AM)], .42, 28, 'grey'); M_.lathe([(.75, 0), (.75, .12), (.52, .24), (0, .24)], 0, AR, AM, 'y', 28, 'grey')
    for q in (1, -1): M_.tube([mleg(q, 21.5), mleg(q, 38.8)], .34, 22, 'grey'); a = mleg(q, 21.55); M_.lathe([(.58, 0), (.58, .1), (.4, .2), (0, .2)], a[0], AR, a[2], 'y', 22, 'grey')
    M_.lathe([(.55, Y(37.6)), (.95, Y(37.9)), (.95, Y(38.45)), (.55, Y(38.7))], 0, 0, AM-.2, 'y', 28, 'grey'); ladder(M_, lambda v: (0, AM), LP+1.4, TOP-.2, .42, 1)
    y = Y(33.6); o = both([(.9, -31.9), (.9, -29.2)]); deck_plate(M_, o, y, .08); lines_on(M_, o+[o[0]], y, h=.95, every=.9); M_.side([(-31.8, y-.08), (-28.7, y-.08), (-28.7, y-1.7), (-29.2, y-1.7)], .12, 0, mat='grey'); target_post(M_, 0, y, -31.2, pi)
    y = Y(38.62); tray(M_, [(1.0, -32.6), (1.35, -32.2), (1.35, -27.0)], y, 1.1, AM); star(M_, AM, TOP, -1); cab(M_, -28.95, TOP, 1.45, 4.1, 2.1, -1); M_.box(.7, .06, .7, 0, TOP+2.24, -28.4, .02, 'grey')
    z = -26.75; r = table([(TOP-3.2, .17), (Y(46), .13), (Y(55.5), .05)]); pole(M_, (0, TOP-3.2, z), (0, Y(55.5), z), r); [M_.box(.6, .3, 1.9, 0, v, (z+AM)/2, .05, 'grey') for v in (TOP-2.9, TOP-.3)]; yard_on(M_, Y(40.6), z+.35, 4.4, .08); yard_on(M_, Y(50), z, 2.8, .055); M_.lathe([(.1, 0), (.14, .08), (0, .18)], 0, Y(55.5), z, 'y', 12, 'dark')
    # her gaff for the ensign, off the back of the top
    M_.tube([(0, Y(37.0), -32.0), (0, Y(40.2), -37.4)], .06, 8, 'grey'); M_.rod((0, TOP, -32.3), (0, Y(40.2), -37.3), .012, 4, 'rail')


# ---- the admiral's walk, round her stern ---------------------------------------------------------------------------------------------------------------
def sternwalk(out):
    W = P('Stern_Walk'); out.append(W); W.crease = 30; y0, y1 = Y(10.95), Y(13.35); b = lambda z: L.half(z, Y(12))
    i_ = [(b(z)-.02, z) for z in (-96.4, -97.6, -98.6, -99.4, -100.0)]+[(0, -100.9)]; o_ = [(5.0, -96.6), (5.05, -98.2), (4.3, -100.4), (3.0, -102.0), (1.5, -102.8), (0, -103.0)]; full = [(-x, z) for x, z in o_[:-1]]+o_[::-1]
    for y, th, m in ((y0, .1, 'wood'), (y1, .07, 'grey')): [deck_plate(W, [(sg*x, z) for x, z in (i_+o_[::-1])][::sg], y, th, m) for sg in (1, -1)]
    pts = full; W.tube([(x, y0+1.0, z) for x, z in pts], .04, 6, 'grey'); W.tube([(x, y0+.1, z) for x, z in pts], .03, 6, 'grey'); W.tube([(x, y1-.02, z) for x, z in pts], .045, 6, 'grey')
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/.34)); at = lambda t, y: (lerp(ax, bx, t), y, lerp(az, bz, t))
        for k in range(n): W.rod(at(k/n, y0+.1), at((k+1)/n, y0+1.0), .013, 4, 'rail'); W.rod(at((k+1)/n, y0+.1), at(k/n, y0+1.0), .013, 4, 'rail'); W.lathe([(.05, -.01), (.05, .01), (0, .01)], *at((k+.5)/n, y0+.55), 'x', 8, 'rail')
        for t in (0, .5): W.rod(at(t, y0), at(t, y1), .035, 7, 'grey')
    for sg in (1, -1):
        for w, z, z1 in ((4.6, -97.0, -97.0), (4.4, -99.0, -98.4), (2.6, -101.2, -99.6), (1.0, -102.2, -100.4)): x1 = max(.2, L.half(z1, Y(9.6))-.05); W.rod((sg*w, y0-.1, z), (sg*x1, Y(9.6), z1), .06, 8, 'grey')
        z = -98.0; W.push(T(sg*b(z), y0+.05, z) @ RY(sg*(pi/2+.75))); W.door(0, 0, .0, 'z+', .72, 1.6); W.pop()


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = 33.4, -26.75
    for q in (1, -1):
        for a, b in ((3.0, 2.6), (1.5, 1.3)): span((q*a, Y(51), f), (q*b, Y(50), m), 1.6)
        for t in (.42, .56, .7, .84): w.rod((q*5.4*t, Y(40.6), f-.35), (q*(1.9+2.0*(t-.4)), BR+1.1, 33.4), .008, 3, 'rail')
        for t in (.5, .75): w.rod((q*4.4*t, Y(40.6), m+.35), (q*2.6, LP+1.1, -28.4), .008, 3, 'rail')
        w.rod((q*.12, Y(55), f), (q*4.4, TOP+.1, 33.7), .014, 4, 'rail'); w.rod((q*.12, Y(53), m), (q*4.4, TOP+.1, -27.2), .014, 4, 'rail')
        w.rod((q*4.7, TOP-.05, 33.8), (q*8.9, fc(9, 24.6)+.1, 25.0), .018, 4, 'rail'); w.rod((q*4.7, TOP-.05, 33.8), (q*9.6, fc(9, 21.6)+.1, 22.0), .018, 4, 'rail'); w.rod((q*4.7, TOP-.05, -27.2), (q*9.7, qd(9, -33)+.1, -30.6), .018, 4, 'rail'); w.rod((q*4.7, TOP-.05, -27.2), (q*9.5, qd(9, -36)+.1, -34.0), .018, 4, 'rail')
        for z, hw, hl, d in ((F1, 2.36, 2.95, S2), (F2, 1.52, 2.8, AR)):
            for e in (-1, 1): w.rod((q*hw*.8, Y(29.0), z+e*hl*.55), (q*(6.4 if z > 0 else (3.9 if e > 0 else 6.2)), d+.05, z+e*(2.6 if z < 0 else (1.6 if e > 0 else 1.0))), .012, 3, 'rail')
        w.rod((q*.2, Y(36.4), 2.4), (q*11.2, fc(11, -4)+.05, -4.4), .016, 4, 'rail'); w.rod((q*.2, Y(36.4), 2.9), (q*11.2, fc(11, 9)+.05, 9.4), .016, 4, 'rail')
    span((0, Y(56), f), (0, fc(0, 99)+6.6, 99.1), 1.6); span((0, Y(54), m), (0, qd(0, -98)+6.8, -98.9), 1.4); w.tube([(0, Y(46.5), 2.1), (0, Y(43.9), 30.9)], .012, 4, 'rail'); w.tube([(0, Y(46.5), 2.1), (0, Y(43.9), -26.8)], .012, 4, 'rail')
