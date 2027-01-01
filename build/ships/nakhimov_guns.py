"""Steel Currents: Naval Battles. The Nakhimov's 100 mm AK-100, off her owner's pictures: a closed house with everything rounded off, and its one barrel."""
from stalingrad_guns import *
import kuzguns
S2 = (1, -1)


def ak100(b, g):
    ty, tz = 2.0, 1.35; b.lathe([(0, -.02), (2.15, -.02), (2.15, .1), (1.95, .16), (1.95, .32), (0, .32)], ax='y', seg=64, mat='grey')
    def ring(y, w, f, a, r):                                                              # a rounded square at a height
        o = []
        for cx, cz, t0 in ((w-r, f-r, 0), (w-r, a+r, pi/2), (-w+r, a+r, pi), (-w+r, f-r, 1.5*pi)):
            for k in range(8): t = t0+pi/2*k/7; o.append((cx+r*math.cos(t-0) if 0 else cx+r*math.sin(t+0), y, cz+r*math.cos(t)))
        return o[::-1]
    b.loft([ring(y, w, f, a, r) for y, w, f, a, r in ((.3, 1.66, 1.7, -1.95, 1.0), (.75, 1.88, 2.05, -2.2, 1.15), (1.6, 1.95, 2.25, -2.35, 1.2), (2.6, 1.93, 2.2, -2.3, 1.2), (3.3, 1.8, 1.95, -2.05, 1.15), (3.75, 1.5, 1.5, -1.65, 1.05), (4.0, 1.0, .9, -1.1, .8))], 'grey', caps=True)
    b.box(.72, 1.5, .1, 0, 2.1, 2.24, .03, 'black'); [b.beam((e*.4, 1.2, 2.26), (e*.4, 3.1, 2.1), .09, .1, 'grey') for e in S2]; b.box(.7, .55, .1, -1.05, .95, 2.24, .03, 'grey'); b.door(0, .55, -2.33, 'z-', .7, 1.45); b.lathe([(.36, 3.7), (.36, 4.1), (.24, 4.2), (0, 4.22)], .7, 0, -.7, 'y', 20, 'grey'); [b.box(.1, .5, .7, e*1.9, 1.5, .5, .03, 'grey') for e in S2]
    g.lathe([(0, .5), (.3, .5), (.3, 1.25), (.27, 1.3), (.2, 1.5), (.18, 2.6), (.145, 2.68), (.12, 4.2), (.1, 5.9), (.13, 5.94), (.13, 6.1), (.056, 6.12), (.05, 5.7), (0, 5.7)], 0, ty, tz, 'z', 26, 'grey'); return ty, tz


KINDS = {'ak100': (ak100, 1), **kuzguns.KINDS}
