"""Steel Currents: Naval Battles. The Slava's guns off her owner's pictures: the twin 130 mm AK-130 in its rounded house, the twelve-barrelled RBU-6000 whose
barrels lie in a broken ring. The 30 mm is the Kuznetsov's (kuzguns.py), the same gun. Foot at the origin, laid along +Z, `b` trains, `g` elevates."""
from stalingrad_guns import *
import kuzguns
S2 = (1, -1); K = .82


def ak130(b, g):
    "its house drawn four fifths of the size the rest is written at"
    for p in (b, g): p.push(Matrix.Scale(K, 4))
    ty, tz = ak130_(b, g); b.pop(); g.pop(); return ty*K, tz*K
def ak130_(b, g):
    ty, tz = 2.55, 1.5; b.lathe([(0, -.02), (2.55, -.02), (2.55, .14), (2.3, .2), (2.3, .78), (0, .78)], ax='y', seg=64, mat='grey')
    def ring(y, w, f, a, r, n=7):
        o = []
        for cx, cz, t0 in ((w-r, f-r, 0), (w-r, a+r, pi/2), (-w+r, a+r, pi), (-w+r, f-r, 1.5*pi)):
            for k in range(n): t = t0+pi/2*k/(n-1); o.append((cx+r*math.sin(t), y, cz+r*math.cos(t)))
        return o[::-1]
    b.loft([ring(*q) for q in ((.76, 1.95, 1.55, -2.7, 1.0), (1.15, 2.2, 2.0, -3.0, 1.15), (1.9, 2.38, 2.35, -3.2, 1.3), (2.8, 2.4, 2.35, -3.15, 1.35), (3.5, 2.22, 2.0, -2.8, 1.35), (4.05, 1.85, 1.35, -2.25, 1.2), (4.4, 1.2, .55, -1.5, .9), (4.5, .5, -.1, -.8, .4))], 'grey', caps=True)
    for s in S2:                                                                          # the slots the barrels rise in, dark, with a lip each side; louvres, a hatch and a round port in her side
        b.loft([[(s*.62+e, y+o, z+o*.6) for e in (-.34, .34)]+[(s*.62+e, y-.2, z-.3) for e in (.34, -.34)] for y, z, o in ((1.75, 2.34, .03), (2.9, 2.36, .03), (3.55, 2.0, .05), (4.0, 1.45, .06))], 'black', caps=True)
        for e in (-.42, .42): b.tube([(s*.62+e, y, z) for y, z in ((1.7, 2.36), (2.9, 2.4), (3.58, 2.05), (4.06, 1.5))], .05, 6, 'grey')
        for k in range(3): b.box(.05, .1, .5, s*2.38, 2.0+.28*k, -1.5, .02, 'dark')
        b.push(T(s*2.35, 2.35, .1) @ RY(s*pi/2)); b.lathe([(.34, 0), (.34, .07), (.28, .1), (0, .1)], ax='z', seg=22, mat='grey'); b.pop()
        g.lathe([(0, .5), (.34, .5), (.34, 1.35), (.3, 1.42), (.24, 1.5), (.22, 3.0), (.19, 3.1), (.17, 4.6), (.13, 4.7), (.115, 7.5), (.15, 7.54), (.15, 7.7), (.07, 7.7), (.065, 7.2), (0, 7.2)], s*.62, ty, tz, 'z', 26, 'grey')
    b.lathe([(.62, 4.2), (.62, 4.62), (.48, 4.78), (0, 4.82)], -.95, 0, -1.25, 'y', 26, 'grey'); b.box(.62, .42, .5, -.95, 4.95, -1.1, .08, 'grey'); b.box(.5, .24, .05, -.95, 4.97, -.84, .02, 'glass')   # the layer's hood
    b.lathe([(.3, 4.3), (.3, 4.52), (0, 4.56)], .8, 0, -1.2, 'y', 20, 'grey'); b.door(0, 1.0, -3.14, 'z-', .7, 1.5); return ty, tz


def rbu6(b, g):
    ty, tz = 1.5, 0; b.box(1.9, .12, 1.9, 0, .06, 0, .03, 'grey'); b.lathe([(.5, .1), (.42, .2), (.36, .75), (.5, .9), (0, .9)], ax='y', seg=30, mat='grey')
    for q in S2: b.side([(-.34, .8), (.34, .8), (.24, 1.75), (-.24, 1.75)], .1, q*.34, mat='grey')
    tube = [(.118, -.95), (.14, -.95), (.14, .9), (.155, .92), (.155, 1.0), (.13, 1.02), (.108, 1.02), (.108, .5), (0, .5)]
    for k in range(6):
        for s in S2: a = math.radians(38+k*26.5); g.lathe(tube, s*.72*math.sin(a), ty+.72*math.cos(a), tz, 'z', 18, 'grey')
    g.box(.5, .9, .5, 0, ty, tz-.1, .05, 'grey')
    for z in (-.55, .5): g.lathe([(.5, z-.05), (.86, z-.05), (.86, z+.05), (.5, z+.05)], 0, ty, tz, 'z', 40, 'grey')
    return ty, tz


def ak630(b, g):
    "the 30 mm as her pictures have it: a low flat drum on a dark slatted skirt, the one stubby gun out of its side"
    ty, tz = .92, .1; b.lathe([(0, -.02), (1.16, -.02), (1.08, .6), (.98, .62), (0, .62)], ax='y', seg=44, mat='dark')
    for i in range(22): a = 2*pi*i/22; b.beam((1.17*math.sin(a), 0, 1.17*math.cos(a)), (1.09*math.sin(a), .6, 1.09*math.cos(a)), .05, .05, 'grey')
    b.lathe([(.98, .6), (1.02, .66), (1.02, 1.16), (.95, 1.3), (.7, 1.44), (.35, 1.5), (0, 1.52)], ax='y', seg=48, mat='grey'); b.box(.42, .6, .3, 0, .98, .9, .05, 'dark'); [b.box(.1, .62, .34, q*.27, .98, .9, .03, 'grey') for q in S2]; b.lathe([(.17, 0), (.17, .12), (0, .15)], .45, 1.38, -.3, 'y', 16, 'grey')
    g.lathe([(0, .3), (.2, .3), (.2, .9), (.16, .95), (.16, 1.2), (.13, 1.25), (.13, 1.95), (.155, 1.98), (.155, 2.1), (.06, 2.1), (0, 2.0)], 0, ty, tz, 'z', 18, 'gun'); return ty, tz


KINDS = {'ak130': (ak130, 2), **kuzguns.KINDS, 'rbu6k': (rbu6, 2), 'ak630k': (ak630, 6)}
