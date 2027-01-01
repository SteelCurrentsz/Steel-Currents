"""Steel Currents: Naval Battles. The Sovremenny's guns off her owner's pictures: the twin 130 mm in its round house with the layer's cab let into one shoulder, the
30 mm of the Slava's drawing at her own size, the six-barrelled RBU-1000. Foot at the origin, laid along +Z, `b` trains, `g` elevates."""
import slava_guns as sg
from slava_guns import *


def ak130(b, g):
    ty, tz = 2.75, .55; n = 48
    b.lathe([(0, -.02), (2.72, -.02), (2.72, .36), (2.62, .42), (2.2, .42), (2.2, .82), (0, .82)], ax='y', seg=64, mat='grey')
    # the round house, plated flat across its face
    R = [(.82, 2.2), (1.1, 2.4), (1.6, 2.53), (2.2, 2.57), (2.8, 2.52), (3.35, 2.34), (3.85, 2.02), (4.25, 1.55), (4.5, 1.0), (4.64, .4)]
    def ring(y, r): return [(r*math.sin(2*pi*i/n), y+(0 if y < 4.5 else 0), min(r*math.cos(2*pi*i/n), 1.95-max(0, y-2.4)*.42)) for i in range(n)]
    b.loft([ring(*q) for q in R], 'grey', caps=True)
    b.add([(x, y, z) for x, y, z in ((-2.0, .84, 1.2), (2.0, .84, 1.2), (1.75, .78, 3.1), (-1.75, .78, 3.1))], [(0, 3, 2, 1)], 'grey'); b.add([(x, y, z) for x, y, z in ((-2.0, .7, 1.2), (2.0, .7, 1.2), (1.75, .7, 3.1), (-1.75, .7, 3.1))], [(0, 1, 2, 3)], 'grey')   # the apron under the barrels
    b.add([(-1.75, .7, 3.1), (1.75, .7, 3.1), (1.75, .78, 3.1), (-1.75, .78, 3.1)], [(0, 1, 2, 3)], 'grey')
    for s in S2:
        b.loft([[(s*.5+e, y+o, z+o*.5) for e in (-.3, .3)]+[(s*.5+e, y-.25, z-.4) for e in (.3, -.3)] for y, z, o in ((1.9, 2.0, .03), (2.5, 1.97, .03), (3.3, 1.63, .05), (4.1, 1.27, .06))], 'black', caps=True)
        b.tube([(s*.5+s*.4, y, z) for y, z in ((1.7, 2.0), (2.45, 1.99), (3.3, 1.62), (4.25, 1.2))], .06, 7, 'grey')
        for k in range(7): y = 1.9+.36*k; b.cube(.16, .07, .12, s*1.04, y, (1.95-max(0, y-2.4)*.42)+.05, 'grey')
        g.lathe([(0, .6), (.3, .6), (.3, 1.6), (.24, 1.7), (.24, 2.6), (.21, 2.7), (.2, 4.1), (.15, 4.2), (.14, 6.5), (.18, 6.55), (.18, 7.0), (.08, 7.0), (.065, 6.6), (0, 6.6)], s*.5, ty, 0, 'z', 26, 'gun')
        g.tube([(s*.5+s*.16, ty+.22, 1.4), (s*.5+s*.3, ty+.2, 2.6), (s*.5+s*.26, ty+.02, 4.2), (s*.5+s*.1, ty+.05, 6.3)], .045, 7, 'gun')
    b.tube([(0, 4.2, 1.15), (0, 4.42, .7), (0, 4.66, 0)], .09, 8, 'grey')
    with b.at(T(-1.95, .9, .35) @ RY(.0)):                                                 # the layer's cab on her starboard shoulder, its sight box on top
        b.loft([[(x*k, y, z*k) for x, z in ((-.5, -1.0), (-.85, -.6), (-.85, .7), (-.5, 1.2), (.8, 1.2), (.8, -1.0))] for y, k in ((0, .86), (.6, 1), (3.2, 1), (3.95, .72))], 'grey', caps=True); b.box(.42, .34, .6, .1, 4.1, .1, .04, 'grey'); b.cube(.3, .2, .03, .1, 4.12, .41, 'glass')
        b.door(-.85, .55, -.05, 'x-', .62, 1.5)
    b.push(RY(pi/2-.35) @ T(0, 1.5, 2.3)); b.door(0, -.1, .12, 'z+', .66, 1.5); b.pop()
    for a in (-.1, .75): b.push(RY(pi/2+a) @ T(0, 3.05, 2.33)); b.box(.9, .09, .1, 0, 0, 0, .02, 'grey'); b.pop()
    b.push(RY(pi+.35) @ T(0, 1.9, 2.42)); b.box(.9, 1.0, .1, 0, 0, 0, .04, 'grey'); b.pop()
    return ty, 0


def scaled(f, k):
    def q(b, g):
        for p in (b, g): p.push(Matrix.Scale(k, 4))
        ty, tz = f(b, g); b.pop(); g.pop(); return ty*k, tz*k
    return q


def rbu1000(b, g):
    "six barrels in two banks, ribbed, on a flat plate"
    ty, tz = 1.28, 0; b.box(1.95, .1, 1.95, 0, .05, 0, .03, 'grey'); b.box(1.3, .08, 1.3, 0, .13, 0, .03, 'grey'); b.lathe([(.42, .16), (.34, .26), (.26, .55), (.3, .78), (0, .78)], ax='y', seg=28, mat='grey')
    for q in S2: b.side([(-.25, .6), (.25, .6), (.17, 1.45), (-.17, 1.45)], .09, q*.24, mat='grey')
    tube = [(.16, -.78), (.185, -.78), (.185, -.5), (.2, -.48), (.2, -.4), (.185, -.38), (.185, 0), (.2, .02), (.2, .1), (.185, .12), (.185, .5), (.2, .52), (.2, .6), (.185, .62), (.185, .85), (.145, .85), (.145, .4), (0, .4)]
    for s in S2:
        for k in range(3): g.lathe(tube, s*(.42 if k != 1 else .56), ty+(k-1)*.39, tz, 'z', 20, 'grey')
    g.box(.5, .8, .9, 0, ty, tz-.1, .05, 'grey'); return ty, tz


KINDS = {**sg.KINDS, 'ak130s': (ak130, 2), 'ak630s': (scaled(sg.ak630, .84), 6), 'rbu1000': (rbu1000, 6)}
