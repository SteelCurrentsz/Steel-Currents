"""Steel Currents: Naval Battles. The Admiral Kuznetsov's mountings, as the game draws them: the round gunhouse of her
30 mm, the Kashtan, her rocket launchers. Read by eye off photographs of her; outer shapes for a game, plain and solid,
nothing inside them drawn. Foot at the origin, laid along +Z, `b` trains, `g` elevates."""
from kitship import *
from common import *


def ak630(b, g):
    """A low round house with a flat face cut in its front, one stubby gun out of it."""
    ty, tz = .92, .1
    b.lathe([(0, 0), (.98, 0), (.98, .1), (.9, .16), (.86, .2), (.86, .3)], ax='y', seg=44, mat='grey'); b.bolts(22, .93, 0, .1, 0, r=.018)
    b.lathe([(.84, .3), (.92, .4), (.95, .8), (.9, 1.2), (.74, 1.5), (.5, 1.66), (0, 1.72)], ax='y', seg=44, mat='grey'); b.ring(.955, .018, 0, .78, 0, 'y', 44, 5, 'grey')
    b.box(.56, 1.0, .5, 0, .98, .62, .05, 'dark'); [b.box(.12, 1.1, .62, q*.34, .96, .62, .04, 'grey') for q in (-1, 1)]
    b.box(.4, .5, .06, 0, .85, -.95, .02, 'grey'); b.lathe([(.14, 0), (.14, .1), (0, .13)], .4, 1.58, -.2, 'y', 14, 'grey'); [b.cube(.05, .34, .05, q*.12, .9, -1.0, 'rail') for q in (-1, 1)]
    g.lathe([(0, .3), (.2, .3), (.2, .75), (.17, .8), (.17, 1.0), (.13, 1.06), (.13, 1.72), (.155, 1.76), (.155, 1.9), (.06, 1.9), (0, 1.8)], 0, ty, tz, 'z', 18, 'gun')
    return ty, tz


def kashtan(b, g):
    """A broad head on a round foot: the radar's hood in its middle, a gun in a square jacket low on each side, eight plain tubes over them."""
    ty, tz = 1.5, 0
    b.lathe([(0, 0), (1.15, 0), (1.15, .12), (1.02, .18), (.92, .24), (.88, .62), (1.02, .7), (0, .7)], ax='y', seg=44, mat='grey'); b.bolts(24, 1.08, 0, .12, 0, r=.02)
    b.side([(-.8, .68), (.55, .68), (.72, 1.0), (.62, 2.5), (.3, 2.75), (-.6, 2.75), (-.86, 2.3)], 1.0, 0, mat='grey'); b.lathe([(.36, 0), (.36, .12), (.3, .2), (0, .24)], 0, 2.1, .6, 'z', 26, 'white'); b.box(.7, .5, .1, 0, 1.3, .68, .03, 'grey'); b.lathe([(.16, 0), (.16, .1), (.1, .12), (0, .1)], .18, 1.35, .72, 'z', 16, 'glass'); b.lathe([(.12, 0), (.12, .1), (0, .1)], -.2, 1.35, .72, 'z', 14, 'glass')
    b.lathe([(.5, 0), (.5, .08), (.42, .14), (.36, .5), (.2, .68), (0, .72)], 0, 2.74, -.15, 'y', 28, 'grey'); [b.beam((q*.42, 2.76, -.5), (q*.42, 3.0, -.5), .05, .05, 'rail') for q in (-1, 1)]; b.door(0, .82, -.88, 'z-', .5, 1.2)
    for q in (-1, 1):
        b.lathe([(.3, 0), (.3, .22), (0, .22)], q*.5, ty, tz, 'x' if q > 0 else '-x', 22, 'grey')
        g.box(.5, .62, 1.5, q*1.02, ty-.18, tz+.1, .07, 'grey'); g.lathe([(0, .8), (.17, .8), (.17, 1.15), (.14, 1.2), (.14, 1.72), (.165, 1.76), (.165, 1.9), (.06, 1.9), (0, 1.8)], q*1.02, ty-.18, tz, 'z', 16, 'gun'); g.box(.36, .5, .5, q*1.02, ty-.2, tz-.85, .05, 'grey')
        for i in (0, 1):
            for j in (0, 1): g.lathe([(0, -1.05), (.13, -1.05), (.13, 1.2), (.15, 1.22), (.15, 1.34), (0, 1.36)], q*(.86+.33*i), ty+.42+.33*j, tz, 'z', 14, 'grey')
        g.box(.74, .06, .5, q*1.02, ty+.24, tz-.1, .015, 'grey')
    return ty, tz


def rbu12(b, g):
    """Ten short tubes in two rows of four and one of two, open at both ends, on a yoke."""
    ty, tz = 1.7, 0
    b.lathe([(0, 0), (1.3, 0), (1.3, .12), (1.15, .2), (.95, .5), (.95, .62), (0, .62)], ax='y', seg=40, mat='grey'); b.bolts(24, 1.23, 0, .12, 0, r=.02)
    for q in (-1, 1): b.side([(-.6, .6), (.6, .6), (.3, 1.95), (-.3, 1.95)], .14, q*1.02, mat='grey'); b.lathe([(.22, 0), (.22, .1), (0, .12)], q*1.09, ty, 0, 'x' if q > 0 else '-x', 20, 'grey'); b.box(.3, .5, .5, q*1.28, .9, -.2, .04, 'grey')
    tube = [(.155, -1.1), (.175, -1.1), (.175, 1.28), (.19, 1.3), (.19, 1.38), (.172, 1.4), (.172, 1.46), (.15, 1.46), (.15, .9), (0, .9)]
    for x, y in [(q*.21+e*.42, v) for v in (-.21, .21) for q in (-1, 1) for e in ((0, 1) if q > 0 else (0, -1))]+[(-.21, .63), (.21, .63)]: g.lathe(tube, x, ty+y, tz, 'z', 24, 'grey')
    [g.box(1.7, .06, .12, 0, ty+y, tz+z, .02, 'grey') for y in (-.42, 0) for z in (-.7, .75)]; g.box(1.72, .9, .1, 0, ty, tz-.3, .02, 'grey')
    return ty, tz


KINDS = {'ak630k': (ak630, 6), 'kashtk': (kashtan, 12), 'rbu12k': (rbu12, 10)}
