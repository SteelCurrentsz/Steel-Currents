"""The Littorio's forecastle: the red and white bands, her anchors in their humps, the cables led to their wheels,
her capstans and every ventilator, bollard and davit, each where the pictures of her have it. x port, y up, z forward."""
import math
from math import pi
from common import *
import usn_cruiser as uc
from regia import fungo
from usn import hatch
from grafzeppelin import chock

L = U = ME = None
def hers(**k): globals().update(k)


C0, W = 115.1, 5.97                                                                 # where the first edge crosses her middle line, and how broad each band is
ZC = 34.0
def paint(x, z): return 'red' if math.floor((z-x-C0)/W) % 2 == 0 else 'white'
def end(x): return 34.85+(13.0-min(13.0, abs(x)))*.45                              # they stop at the breakwater before her second turret


def stripes(out):
    """The broad red and white bands across her forecastle that told her own airmen whose she was."""
    A = P('Forecastle_Bands'); out.append(A); N = 22
    def reach(c, s):
        x = 0.0
        for _ in range(60): z = min(119.6, max(28.5, c+x)); x = .5*x+.5*s*max(0, ME(z))
        return x
    for k in range(-17, 1):
        a, b = C0+k*W, C0+(k+1)*W; rows = []
        for j in range(9):
            c = lerp(a, b, j/8); p, s = reach(c, 1), reach(c, -1)
            if c > 119.5: p = s = 0
            lo, hi = -14.0, 14.0
            for _ in range(40): mid = (lo+hi)/2; lo, hi = (mid, hi) if c+mid < end(mid) else (lo, mid)
            s = max(s, lo); p = max(p, s)                                           # the row starts where it meets the breakwater
            r = []
            for i in range(N+1):
                x = lerp(s, p, i/N); z = c+x
                z = min(z, 119.7); r.append((x, U(x, z)+.001, z))
            rows.append(r)
        V = [p for r in rows for p in r]; n = N+1; q = []
        for j in range(8):
            for i in range(N):
                f = (j*n+i, (j+1)*n+i, (j+1)*n+i+1, j*n+i+1); pts = {(round(V[w][0], 3), round(V[w][2], 3)) for w in f}
                if len(pts) >= 3: q.append(f)
        A.add(V, q, 'red' if k % 2 == 0 else 'white')

    xs = [-13.2+.6*i for i in range(45)]; V = []                                     # her own deck from the last of it up to the breakwater
    for x in xs: e = end(x); x = math.copysign(min(abs(x), ME(e)), x); V += [(x, U(x, z)+.001, z) for z in [lerp(ZC, e, k/6) for k in range(7)]]
    A.add(V, [(i*7+k, i*7+k+1, i*7+k+8, i*7+k+7) for i in range(len(xs)-1) for k in range(6)], 'deck')

def drum(F, x, z, prof, n=24, m=None): F.lathe(prof, x, U(x, z)+.02, z, 'y', n, m or paint(x, z))


def mushroom(F, x, z, r=.42, h=.72):
    m = paint(x, z); drum(F, x, z, [(r*.86, 0), (r*.86, .05), (r*.55, .08), (r*.52, h*.5), (r*.66, h*.58), (r*.9, h*.62), (r*.97, h*.66), (r*.97, h*.76), (r*.9, h*.8), (r, h*.83), (r, h*.94), (r*.9, h), (0, h+.02)], 22, m)
    for k in range(6): a = 2*pi*k/6+.2; F.beam((x+r*.52*math.sin(a), U(x, z)+h*.1, z+r*.52*math.cos(a)), (x+r*.72*math.sin(a), U(x, z)+h*.62, z+r*.72*math.cos(a)), .025, .05, m)


def bollard(F, x, z, r=.27, h=.86):
    drum(F, x, z, [(r*1.25, 0), (r*1.25, .05), (r, .09), (r, h*.34), (r*1.05, h*.36), (r*1.05, h*.4), (r, h*.42), (r, h*.72), (r*1.1, h*.78), (r*1.1, h*.92), (r*.95, h), (0, h+.01)], 22)


def post(F, x, z, h, wheel=True, r=.075):
    m = paint(x, z); y = U(x, z); drum(F, x, z, [(r*2.2, 0), (r*2.2, .06), (r, .1), (r, h-.06), (r*1.5, h-.03), (r*1.5, h), (0, h)], 12, m)
    if wheel: F.ring(.36, .026, x, y+h+.03, z, 'y', 28, 6, 'rail'); [F.rod((x-.35*math.cos(a), y+h+.03, z-.35*math.sin(a)), (x+.35*math.cos(a), y+h+.03, z+.35*math.sin(a)), .014, 5, 'rail') for a in (0, pi/3, 2*pi/3)]
    else: F.rod((x-.2, y+h, z), (x+.2, y+h, z), .035, 6, m)


def capstan(F, x, z):
    m = paint(x, z); v = U(x, z); drum(F, x, z, [(.72, 0), (.72, .07), (.6, .11), (.5, .2), (.4, .36), (.35, .62), (.36, .86), (.44, 1.0), (.55, 1.06), (.56, 1.1), (.56, 1.27), (.5, 1.32), (0, 1.33)], 32, m)
    for k in range(10): a = 2*pi*k/10; F.tube([(x+r*math.sin(a), v+h, z+r*math.cos(a)) for r, h in ((.58, .16), (.44, .38), (.385, .64), (.4, .86), (.5, 1.04))], .035, 5, m)
    for k in range(8): a = 2*pi*k/8; F.push(T(x+.56*math.sin(a), v+1.2, z+.56*math.cos(a)) @ RY(a)); F.cube(.12, .1, .02, 0, 0, 0, 'black'); F.pop()
    F.lathe([(.3, 0), (.3, .02), (0, .025)], x, v+1.35, z, 'y', 20, 'grey')


def davit(F, x, z, tip):
    y = U(x, z); F.cyl(.1, .5, x, y+.26, z, 'y', 12, .01, 'grey'); F.box(.62, .5, .5, x, y+.72, z, .04, 'grey'); F.cyl(.24, .5, x+.42, y+.72, z, 'x', 18, .02, 'grey'); F.cyl(.2, .06, x+.72, y+.72, z, 'x', 18, .01, 'dark'); F.cube(.1, .3, .7, x-.28, y+.95, z+.1, 'grey')
    a = (tip[0], y+tip[1], tip[2]); [F.rod((x+q*.26, y+.9, z+.24), (a[0]+q*.05, a[1], a[2]), .035, 6, 'grey') for q in (-1, 1)]; [F.rod((lerp(x-.26, a[0]-.05, t), lerp(y+.9, a[1], t), lerp(z+.24, a[2], t)), (lerp(x+.26, a[0]+.05, t), lerp(y+.9, a[1], t), lerp(z+.24, a[2], t)), .02, 5, 'grey') for t in (.3, .6)]
    F.rod((x, y+1.1, z+.1), a, .016, 5, 'rail'); F.cyl(.09, .12, *a, 'x', 14, .01, 'grey'); F.rod(a, (a[0], a[1]-.5, a[2]), .014, 5, 'rail'); F.box(.14, .2, .14, a[0], a[1]-.56, a[2], .02, 'grey')


def hump(F, sg):
    """The swelling her anchor lies in at her deck's edge: its flat head fast against her side, the shank in through it to the cable."""
    zz = [105.25-.28*i for i in range(15)]; z0, z1 = zz[0], zz[-1]; rows = []
    for z in zz:
        t = (z0-z)/(z0-z1); f = (math.sin(pi*t**.8))**.75 if 0 < t < 1 else 0; e = L.half(z, U(ME(z)-.1, z)-.04); yd = U(ME(z)-.1, z); low = yd-1.15*(.25+.75*f); w = 2.0*(.2+.8*f)
        r = [(L.half(z, low)-.04, low), (L.half(z, lerp(low, yd, .5))+.26*f-.01, lerp(low, yd, .5)), (e+.34*f-.01, yd+.2*f), (e+.26*f-.03, yd+.72*f), (e-.02-.05*f, yd+1.02*f), (e-.3*w, yd+.94*f), (e-.55*w, yd+.5*f), (e-.8*w, yd+.13*f), (e-w, yd-.03)]
        rows.append([(sg*a, b, z) for a, b in r])
    m = len(rows[0]); V = [p for r in rows for p in r]; F.add(V, [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) if sg < 0 else (i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1) for i in range(len(zz)-1) for j in range(4)], 'hull'); F.add(V, [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) if sg < 0 else (i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1) for i in range(len(zz)-1) for j in range(4, m-1)], 'red')
    z = 102.95; yd = U(ME(z)-.1, z); xo = L.half(z, yd)+.36; C = [(.16, -1.22), (.34, -.75), (.42, -.1), (.36, .55), (.1, 1.06), (-.05, 1.02), (-.6, .78), (-1.72, .36), (-1.0, .26), (-.5, .16), (-.3, -.1), (-.5, -.4), (-1.0, -.62), (-1.72, -.9), (-.7, -1.02), (-.1, -1.16)]
    F.push(T(sg*xo, yd-.06, z) @ RY(sg*-.2)); F.side(C, .34, 0, mat='dark'); F.side([(-.1, -.3), (.24, -.3), (.24, .3), (-.1, .3)], .5, 0, mat='dark'); F.pop()
    a = (sg*(xo-.1), yd+.1, z); b = (sg*(xo-1.25), yd+.42, z-.75); c = (sg*5.15, U(5.15, 99.1)+.24, 99.1); F.tube([a, b], .17, 12, 'dark'); F.tube([b, c], .16, 12, 'dark')
    d = (Vector(c)-Vector(b)).normalized(); F.ring(.33, .09, *(Vector(b)+d*.15), 'z', 24, 8, 'red')
    # the plate let into her side round it, to take the flukes' chafing
    q = [(106.3, .28), (106.24, -.62), (104.64, -1.56), (100.4, -1.5), (100.5, -.1)]; F.tube([(sg*(L.half(z_, U(ME(z_)-.1, z_)+min(-.1, v))+.01), U(ME(z_)-.1, z_)+min(-.1, v), z_) for (z_, v) in q], .03, 5, 'grey')
    return c


def bow_chock(F, sg, z0, z1, h=.86):
    """One of the great triple fairleads at her deck's edge, its two open jaws and the ring between them."""
    n = 30; E = lambda t: lerp(z0, z1, t); xs = lambda z: sg*(ME(z)-.16)
    for a, b in ((0, .03), (.3, .34), (.66, .7), (.97, 1)): z_, zb = E(a), E(b); F.beam((xs(z_), U(0, z_)-.05, (z_+zb)/2), (xs(z_), U(0, z_)+h*.66, (z_+zb)/2), .3, abs(z_-zb)+.06, 'dark')
    F.tube([(xs(E(t)), U(ME(E(t))-.2, E(t))+.07, E(t)) for t in [i/12 for i in range(13)]], .11, 8, 'dark')
    for t0, t1, op in ((.02, .32, 1), (.32, .68, 0), (.68, .98, 2)):
        p = []
        for i in range(17):
            t = i/16
            if op == 1 and .34 < t < .6 or op == 2 and .4 < t < .66: 
                if p: F.tube(p, .1, 8, 'dark'); p = []
                continue
            z = E(lerp(t0, t1, t)); p.append((xs(z), U(ME(z)-.2, z)+.2+h*.72*math.sin(pi*t)**.45, z))
        F.tube(p, .1, 8, 'dark')


def cable_wheel(F, sg, x, z):
    m = paint(x, z); v = U(x, z); drum(F, x, z, [(.95, 0), (.95, .06), (.68, .1), (.66, .9), (.7, .94), (.7, 1.02), (.64, 1.05), (.6, 1.0), (0, .98)], 36, m)
    F.ring(.82, .04, x, v+1.08, z, 'y', 40, 7, 'rail'); [F.rod((x+.66*math.sin(a), v+.86, z+.66*math.cos(a)), (x+.82*math.sin(a), v+1.06, z+.82*math.cos(a)), .022, 5, m) for a in [2*pi*k/12 for k in range(12)]]; F.bolts(14, .55, x, v+1.01, z, r=.03)
    F.prism([(x-sg*.1+1.25*math.cos(t), z-.85+.72*math.sin(t)) for t in [-2*pi*i/24 for i in range(24)]], v-.05, v+.14, m, bottom=False)


def forecastle(out, hatch_=hatch):
    F = P('Forecastle'); out.append(F)
    for sg in (1, -1):
        c = hump(F, sg); xw = sg*1.9; zw = 88.6; cable_wheel(F, sg, xw, zw); Y = lambda x, z, h=.17: (x, U(x, z)+h, z)
        F.cable([c, Y(sg*3.7, 97.7), Y(sg*2.86, 92.8), Y(sg*2.72, 90.2, .3), (sg*2.62, U(2, zw)+.55, zw+.1)], .115); F.cable([(sg*1.25, U(1, zw)+.55, zw+.2), Y(sg*1.62, 90.2, .34), Y(sg*2.0, 92.0, .3)], .115)
        x, z = sg*2.1, 92.55; m = paint(x, z); F.push(T(x, U(x, z), z) @ RY(sg*.13)); F.box(.62, .5, 1.15, 0, .24, .1, .1, m); F.box(.5, .2, 2.6, 0, .09, -1.9, .03, m); F.pop()            # the pipe the cable goes down, and the sill it runs on
        for z, x in ((97.9, sg*3.78), (93.6, sg*3.0)): F.push(T(x, U(x, z), z) @ RY(sg*.17)); F.box(.62, .22, 1.3, 0, .1, 0, .04, 'dark'); [F.beam((q*.2, .2, -.4), (q*.2, .44, .3), .08, .1, 'dark') for q in (-1, 1)]; F.rod((-.5, .5, .1), (.5, .5, .1), .04, 6, 'dark'); F.pop()   # slips
        bow_chock(F, sg, 114.6, 110.7); bow_chock(F, sg, 118.6, 115.3, .7); bow_chock(F, sg, 82.0, 79.6, .7)
    for x, z in ((-.1, 108.4), (-.55, 103.85), (.35, 102.15), (-.5, 101.2), (-.4, 100.2), (-1.0, 98.2), (.68, 98.55), (-.55, 97.5), (1.03, 97.6), (.8, 93.0), (-.1, 89.5), (.2, 82.4), (0, 81.3), (1.05, 80.5), (-.1, 79.3), (3.25, 83.45), (5.2, 87.1), (-2.28, 78.2), (-2.55, 77.1), (-2.2, 76.2), (-.13, 77.3), (.86, 77.3), (3.1, 78.45), (-.14, 75.35), (.9, 75.3), (2.95, 76.5), (-.35, 73.45), (2.8, 74.3), (2.0, 68.8), (1.6, 64.9), (4.3, 64.0), (4.5, 61.5), (3.45, 58.4), (4.3, 58.4), (6.0, 57.55)): mushroom(F, x, z)
    for x, z in ((1.75, 101.9), (1.75, 100.3), (-1.5, 101.25), (-1.5, 100.2), (1.42, 81.6), (-8.72, 75.95), (-8.72, 75.0), (8.84, 76.8), (8.8, 75.6), (-10.75, 54.4), (-11.0, 50.35), (-11.1, 49.1)): bollard(F, x, z)
    for x, z in ((-.19, 113.95), (-.12, 112.85)): F.box(.62, .22, .42, x, U(x, z)+.1, z, .03, paint(x, z))
    for x, z in ((1.08, 109.4), (5.3, 89.8), (.7, 73.45)): drum(F, x, z, [(.4, 0), (.4, .06), (.3, .1), (.3, .42), (.4, .46), (.4, .6), (.24, .78), (0, .84)], 20)
    x, z = 3.37, 94.9; drum(F, x, z, [(.6, 0), (.6, .06), (.49, .1), (.49, 1.18), (.53, 1.2), (.53, 1.32), (.46, 1.36), (0, 1.38)], 30); F.box(1.3, .16, .9, x+.3, U(x, z)+.07, z-.1, .02, paint(x, z))           # the tall drum before the port cable
    post(F, -.35, 102.4, 1.0, False); F.box(.34, .62, .07, -.35, U(0, 102.4)+1.2, 102.4, .01, 'white'); post(F, -.5, 84.5, 1.45); post(F, .4, 84.45, 1.15, False); post(F, 2.9, 84.6, 1.4); post(F, 3.75, 84.6, 1.15); post(F, 1.7, 80.3, 1.0, False, .12); post(F, -9.5, 72.8, 1.2, False); post(F, -2.05, 74.0, 1.25, False); post(F, 9.3, 73.5, 1.3, False)
    x, z = 1.65, 85.05; F.push(T(x, U(x, z), z) @ RY(pi/4)); F.prism([(-.45, -1.1), (.45, -1.1), (.45, .7), (0, 1.15), (-.45, .7)][::-1], -.03, .24, 'red'); F.pop()
    for x, z in ((-4.15, 67.75), (0, 70.3), (3.78, 68.15)): capstan(F, x, z)
    davit(F, -10.55, 69.7, (-10.9, 1.75, 71.9)); davit(F, -4.26, 74.1, (-4.1, 1.5, 72.6)); davit(F, 9.68, 70.45, (9.6, 1.8, 73.0))
    # the wash-deck engine and its reels under the guns' muzzles
    for x, z, m in ((-.3, 68.5, 'red'), (.0, 67.3, 'white')): y = U(x, z); F.box(.3, 1.0, 1.0, x, y+.52, z, .04, m); F.cyl(.34, .34, x+.05, y+.56, z, 'x', 24, .02, 'grey'); F.cyl(.14, .42, x+.05, y+.56, z, 'x', 14, .02, 'dark')
    x, z = .3, 65.0; y = U(x, z); F.box(1.2, .34, 3.6, x, y+.15, z, .03, 'white'); F.cyl(.42, 3.3, x, y+.66, z, 'z', 26, .05, 'white'); [F.ring(.44, .03, x, y+.66, z-1.5+.43*k, 'z', 26, 5, 'white') for k in range(8)]; [F.cyl(.06, .3, x+.1, y+1.1, z-1.3+.43*k, 'y', 10, .01, 'dark') for k in range(7)]; F.cyl(.3, .1, x, y+.66, z+1.72, 'z', 20, .01, 'dark'); F.tube([(x+.7, y+.05, z-1.5), (x+.7, y+.5, z-1.5), (x+.45, y+.6, z-1.3)], .07, 7, 'white')
    # a paravane on its stand
    x, z = 4.3, 63.3; y = U(x, z); [F.beam((x+a, y-.03, z+b), (x+a*.5, y+.86, z+b), .07, .07, paint(x, z)) for a in (-.5, .5) for b in (-.8, .8)]; [F.beam((x-.3, y+.84, z+b), (x+.3, y+.84, z+b), .08, .08, 'grey') for b in (-.8, .8)]; uc.paravane(F, x, y+.66, z, 0)
    F.tube([Y_(-1.9, 73.55), Y_(-1.6, 72.9), Y_(-.9, 72.4)], .14, 10, 'white'); F.tube([(9.2, U(9.2, 61.7)-.02, 61.7), Y_(9.2, 61.7, .42), Y_(9.45, 60.9, .5), Y_(10.0, 59.85, .5)], .17, 12, 'white'); F.cyl(.26, .1, 10.02, U(10, 59.8)+.5, 59.8, 'z', 18, .01, 'grey'); drum(F, 9.2, 61.7, [(.36, 0), (.36, .1), (.2, .12), (0, .12)])
    x, z = -11.0, 61.0; y = U(x, z); F.tube([(x, y-.02, z), (x, y+.7, z+.05), (x-.03, y+1.15, z+.4), (x-.05, y+1.45, z+1.0)], .27, 18, 'red'); F.lathe([(.27, 0), (.34, .3), (.3, .3), (0, .1)], x-.05, y+1.45, z+1.0, 'z', 18, 'white'); drum(F, x, z, [(.42, 0), (.42, .08), (.28, .12), (0, .12)])
    for sg, z in ((1, 74.6), (-1, 77.0)): x = sg*(ME(z)-.45); F.push(T(x, U(x, z), z) @ RY(sg*.28)); F.box(.5, .5, 1.3, 0, .24, .3, .04, 'wood'); F.pop(); drum(F, sg*(ME(z-1)-.5), z-1.0, [(.26, 0), (.26, .5), (.34, .54), (.34, .62), (0, .64)], 18, 'dark')
    for z, sg in ((79.3, 1), (78.8, -1), (57.0, 1), (57.0, -1)): x = sg*(ME(z)-.1); F.ring(.34, .065, x, U(x, z)+.55, z, 'x', 26, 8, 'red')


def Y_(x, z, h=.16): return (x, U(x, z)+h, z)


def breakwater(out):
    """The low screen swept forward across her deck before her second turret, in the colours of the bands that run up to it; its outer ends round down to the deck."""
    A = P('Breakwater'); out.append(A)
    for sg in (1, -1):
        xs = [13.0-.25*i for i in range(28)]; hh = lambda x: .88*min(1, math.sin(min(1, (13.02-x)/1.1)*pi/2)**.6) if x < 13.02 else 0
        for a, b in zip(xs, xs[1:]):
            m = paint(sg*a, end(a)+.6); q = [(sg*x, y, end(x)+d) for x in (a, b) for y, d in ((U(x, end(x))-.03, .02), (U(x, end(x))+hh(x), .02), (U(x, end(x))+hh(x), -.03), (U(x, end(x))-.03, -.03))]
            f = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)]; A.add(q, [f[0]] if sg > 0 else [f[0][::-1]], m); A.add(q, f[1:] if sg > 0 else [w[::-1] for w in f[1:]], 'grey')
        A.tube([(sg*x, U(x, end(x))+hh(x), end(x)) for x in xs], .035, 6, 'grey')
        for x in (12.2, 11.1, 10.0, 8.9, 7.8, 6.7): A.push(T(sg*x, U(x, end(x)), end(x)-.03)); A.side([(0, 0), (0, hh(x)-.06), (-.1, hh(x)-.06), (-.6, .05), (-.6, 0)], .035, 0, mat='grey'); A.pop()
