"""Steel Currents: Naval Battles. The Conde's guns: the 240 mm quadruple turret, flat plated, its black blast bags climbing over the roof's edge in two
pairs; the 130 mm twin in its shut house; the twin 100 mm, open before. Shapes off the owner's pictures of her (1 Jan 2027). The ship kit's rule: foot at
the origin, laid along +Z, what trains in `b`, what elevates about (0, ty, tz) in `g`. Plates are flat where the picture has them flat."""
from marine import *
from richelieu_guns import both
from dunkerque_guns import box_
from lorraine_guns import rungs_, strap_

GX = (-2.06, -.78, .78, 2.06)


def quad240(b, g):
    ty, tz = 1.52, 1.5; y0 = .04
    lo = [(3.3, 4.1), (4.3, 3.3), (4.8, 1.3), (4.8, -3.4), (4.5, -7.0), (3.3, -8.3), (1.6, -8.75)]; hi = [(3.55, 2.95), (4.45, 2.55), (4.8, .9), (4.8, -3.6), (4.45, -7.1), (3.25, -8.35), (1.6, -8.7)]
    tp = [(3.4, 2.75), (4.15, 2.4), (4.45, .9), (4.45, -3.6), (4.1, -6.9), (3.0, -8.0), (1.5, -8.35)]; roof = table([(-8.4, 2.3), (-6, 2.42), (-2.6, 2.5), (1.0, 2.42), (2.8, 2.26)]); y1 = table([(-8.8, 1.95), (-3.6, 2.16), (1.2, 2.1), (3.2, 1.84)])
    W = box_(b, lo, hi, tp, y0, y1, roof, .028)
    b.lathe([(0, -.35), (4.5, -.35), (4.5, .1), (0, .1)], ax='y', seg=96, mat='grey'); [b.beam((s*(4.83), .3, 1.0), (s*4.83, .3, -3.0), .03, .1, 'grey') for s in (1, -1)]
    b.add([(-3.35, y0, 4.1), (3.35, y0, 4.1), (3.42, roof(2.75), 2.75), (-3.42, roof(2.75), 2.75)], [(0, 1, 2, 3)], 'grey')
    for s in (1, -1):                                                                # each pair's opening with its frame, a pale post between the pairs
        a, c = s*.2, s*2.68; b.add([(x, lerp(y0, roof(2.75), v)+.02, lerp(4.1, 2.75, v)+.02) for x, v in ((min(a, c), .06), (max(a, c), .06), (max(a, c), 1), (min(a, c), 1))], [(0, 1, 2, 3)], 'black')
        for x in (a, c): b.beam((x, y0+.05, 4.15), (x, roof(2.75)+.06, 2.79), .1, .16, 'grey')
    for x in GX:                                                                     # a bag: a fat fold over the roof's edge, drawn down in three more to the collar on the barrel
        s = math.copysign(1, x); w = .57; c = x+(-.02 if abs(x) < 1 else .02)*s
        F = [(roof(2.5)+.02, 2.5, .5, .05), (roof(2.7)+.08, 2.85, w*.98, .24), (2.14, 3.15, w, .26), (1.8, 3.42, w*.97, .44), (1.62, 3.72, w, .58), (1.54, 4.05, w*.98, .62), (1.53, 4.4, w*.84, .56), (1.52, 4.75, .46, .46), (1.52, 5.2, .36, .36), (1.52, 5.5, .335, .335)]
        R = [[(c*(1-min(1, i/8))+x*min(1, i/8)+a*math.copysign(abs(math.cos(t))**.55, math.cos(t)), y+h*math.copysign(abs(math.sin(t))**.55, math.sin(t))*(.9 if i < 7 else 1), z+(h*math.sin(t)*.35 if i < 6 else 0)) for t in [2*pi*k/24 for k in range(24)]] for i, (y, z, a, h) in enumerate(F)]
        b.loft(R[:7], 'black', caps=True); g.loft([[(u, v, z) for u, v, z in r] for r in R[6:]], 'black', caps=True); [b.tube(r, .03, 5, 'dark', closed=True) for r in R[2:7:2]]; [g.ring(r_, .03, x, ty, z, 'z', 24, 5, 'dark') for z, r_ in ((5.2, .365), (5.5, .345))]
        g.lathe([(0, 1.0), (.32, 1.0), (.32, 5.2), (.29, 5.3), (.265, 7.2), (.235, 9.0), (.205, 10.0)], x, ty, tz, 'z', 34, 'smooth'); g.lathe([(.205, 10.0), (.2, 10.25), (.235, 10.32), (.235, 10.48), (.21, 10.55), (.125, 10.55), (.12, 10.2), (.12, 9.4), (0, 9.4)], x, ty, tz, 'z', 34, 'smooth'); g.lathe([(.118, 9.45), (0, 9.45)], x, ty, tz+.1, 'z', 20, 'black'); g.ring(.272, .016, x, ty, tz+6.9, 'z', 26, 5, 'grey')
    for z in (.6, -3.6): [b.beam((0, roof(z)+.05, z), (s*4.4, roof(z)+.01, z), .1, .02, 'grey') for s in (1, -1)]
    for x in (-2.2, 2.2): b.beam((x, roof(1.0)+.045, 1.0), (x, roof(-7.4)+.04, -7.4), .08, .018, 'grey')
    for i, t in ((1, .5), (2, .25), (2, .6), (3, .3), (4, .5)): both(b, W(i, t, .5, .006), lambda q: strap_(q, 1.3, .09))
    for s in (1, -1):
        both(b, W(2, .1, .42), lambda q: (q.ring(.15, .02, 0, 0, .05, 'z', 16, 5, 'grey'), q.cyl(.05, .16, 0, 0, .06, 'z', 10, .01, 'grey'))) if s > 0 else None
        b.box(.42, .62, .4, s*3.3, roof(.8)+.22, .8, .05, 'grey'); b.cube(.28, .24, .03, s*3.3, roof(.8)+.34, 1.02, 'black'); b.box(.5, .07, .5, s*3.3, roof(.8)+.56, .84, .02, 'grey')
        # the long rangefinder's ears: square shouldered, their after edge eased, a dark light in the fore face of each
        e = lambda x, o=0.0: [(s*x, 1.42+v*(1-o), -6.1+z*(1-o)) for v, z in ((-.62, 1.15), (.5, 1.25), (.72, .95), (.76, -.6), (.55, -1.05), (.1, -1.25), (-.5, -1.1), (-.66, -.7))]
        R = [e(3.9), e(5.35), e(5.58, .05), e(5.68, .16)]; b.loft(R, 'grey', caps=True); b.tube(R[1], .024, 5, 'grey', closed=True); b.cube(.62, .6, .03, s*4.98, 1.46, -4.89, 'black'); b.tube([(s*4.65, 1.13, -4.87), (s*5.31, 1.13, -4.87), (s*5.31, 1.78, -4.87), (s*4.65, 1.78, -4.87)], .045, 5, 'grey', closed=True); b.cube(.8, .05, .3, s*4.98, 1.9, -4.76, 'grey')
        b.door(s*.95, .45, -8.72, 'z-', .68, 1.35); b.ring(.11, .025, s*3.0, roof(-5)+.1, -5.0, 'x', 14, 5, 'rail')
        # the pair of square uptakes under her overhang, as they hang down abaft the ring; the lid on her roof's after corner
        b.box(.5, 1.0, .5, s*2.5, -.25, -6.9, .08, 'grey'); b.box(.5, 1.0, .5, s*1.5, -.25, -7.1, .08, 'grey')
        b.lathe([(.5, 0), (.5, .1), (.42, .14), (0, .14)], s*2.2, roof(-6.6)+.03, -6.6, 'y', 24, 'grey'); b.handwheel(.17, s*2.2, roof(-6.6)+.26, -6.6, ax='y', mat='dark', knob=False); [b.cube(.1, .1, .3, s*2.2+k, roof(-6.6)+.12, -7.1, 'grey') for k in (-.16, .16)]
    both(b, W(2, .62, .5), lambda q: rungs_(q, 1.5, .2)); [b.tube([(s*x, roof(z)+.03, z-.16), (s*x, roof(z)+.15, z-.16), (s*x, roof(z)+.15, z+.16), (s*x, roof(z)+.03, z+.16)], .014, 4, 'rail') for s in (1, -1) for x, z in ((3.45, -1.7), (3.1, -1.7), (2.75, -1.7))]
    b.lathe([(.26, 0), (.26, .5), (.34, .56), (.34, .8), (.2, .9), (0, .92)], -2.9, roof(2.3)+.02, 2.2, 'y', 18, 'grey'); b.box(.9, .24, .6, .6, roof(-3)+.15, -3.0, .05, 'grey')
    for x, z in ((.9, -1.0), (-.9, -4.8), (2.9, -3.0), (-2.9, -3.0)): b.box(.6, .07, .6, x, roof(z)+.05, z, .02, 'grey')
    return ty, tz


def twin130c(b, g):
    """The 130 mm twin: a shut house with cut corners, a sloped roof forward; two round ports before, a pale ball in each from which a gun comes."""
    ty, tz = 1.72, .9; y0 = .1
    lo = [(1.1, 2.0), (2.0, 1.15), (2.05, -1.25), (1.45, -2.15), (.6, -2.3)]; hi = [(1.1, 1.72), (1.95, .95), (2.0, -1.25), (1.42, -2.1), (.58, -2.25)]; tp = [(1.0, .2), (1.55, .0), (1.62, -1.15), (1.15, -1.8), (.5, -1.92)]
    roof = table([(-2, 2.95), (-.6, 3.08), (.3, 2.95)]); y1 = table([(-2.3, 2.5), (-.6, 2.52), (1.0, 2.1), (1.75, 1.6)]); W = box_(b, lo, hi, tp, y0, y1, roof, .022)
    b.lathe([(0, -.25), (1.9, -.25), (1.9, .05), (1.8, .12), (0, .12)], ax='y', seg=56, mat='grey')
    b.add([(-1.1, y0, 2.0), (1.1, y0, 2.0), (1.1, 1.6, 1.72), (-1.1, 1.6, 1.72)], [(0, 1, 2, 3)], 'grey'); b.add([(-1.1, 1.6, 1.72), (1.1, 1.6, 1.72), (1.0, 2.95, .2), (-1.0, 2.95, .2)], [(0, 1, 2, 3)], 'grey')
    for x in (-.5, .5):
        f = [(1.0, 1.86), (1.6, 1.74), (2.3, .96), (2.97, .2), (3.02, -.4)]; b.add([(x+q*.24, v+.02, z+.03) for v, z in f for q in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(4)], 'black'); [b.tube([(x+q*.28, v+.04, z+.04) for v, z in f], .03, 5, 'grey') for q in (-1, 1)]
        g.add([(x+q*.23, ty+1.02*math.sin(a), tz+1.02*math.cos(a)) for a in [lerp(-.55, 1.3, i/14) for i in range(15)] for q in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(14)], 'slate')
        g.lathe([(0, .5), (.24, .5), (.27, .9), (.2, 1.2), (.14, 1.32), (.125, 2.5), (.105, 2.58), (.085, 4.0), (.075, 4.6), (.1, 4.65), (.1, 4.8), (.066, 4.8), (.064, 4.5), (0, 4.5)], x, ty, tz, 'z', 20, 'dark')
    b.lathe([(.42, 0), (.42, .2), (.3, .4), (.1, .46), (0, .46)], 1.5, 1.55, 1.2, 'z', 22, 'dark'); b.lathe([(.36, 0), (.36, .2), (.24, .36), (0, .38)], -1.5, 1.2, 1.2, 'z', 20, 'dark')
    for i, t in ((1, .3), (1, .75), (2, .5)): both(b, W(i, t, .5, .006), lambda q: strap_(q, 1.9, .09))
    both(b, W(0, .5, .45), lambda q: (q.box(.62, .8, .06, 0, 0, .02, .04, 'grey'), q.port(0, .1, .04, 'z+', .12))); both(b, W(2, .45, .5), lambda q: rungs_(q, 1.8, .16))
    for s in (1, -1): b.door(s*.36, .3, -2.29, 'z-', .58, 1.5) if s > 0 else None; b.box(.5, .08, .5, s*.75, roof(-1)+.04, -1.0, .02, 'grey'); b.ring(.07, .016, s*1.4, roof(-.4)+.02, -.4, 'x', 12, 5, 'rail'); b.box(.2, .5, .3, s*2.05, 1.9, -.3, .04, 'grey'); b.beam((s*2.06, .55, 1.0), (s*2.06, .55, -1.2), .04, .05, 'grey')
    b.beam((-1.5, roof(-.5)+.02, -.5), (1.5, roof(-.5)+.02, -.5), .08, .03, 'grey'); b.lathe([(.28, 0), (.28, .14), (.2, .24), (0, .26)], 0, roof(-1.1)+.02, -1.2, 'y', 20, 'grey')
    return ty, tz


def twin100c(b, g):
    """The 100 mm twin as the pictures have it: a square-built shield of flat plates, open before in a broad V, two slots up its face with a white drum between them that the guns ride on."""
    ty, tz = 1.42, .35; o = [(.95, 1.5), (1.45, .9), (1.52, -1.0), (1.05, -1.5), (.01, -1.55)]; b.lathe([(0, -.1), (1.5, -.1), (1.5, .06), (1.35, .12), (0, .12)], ax='y', seg=48, mat='grey')
    f = lambda e, y, d=0.0: [(x*e, y, z*e-d) for x, z in o]; sh = lambda R: R+[(-x, y, z) for x, y, z in R[::-1]]
    R = [sh(f(1, .1)), sh(f(1.03, 1.15)), sh([(.95, 2.3, .72), (1.42, 2.35, .3), (1.48, 2.42, -1.0), (1.02, 2.42, -1.48), (.01, 2.42, -1.54)]), sh([(.8, 2.55, .2), (1.15, 2.6, -.05), (1.2, 2.66, -.9), (.85, 2.66, -1.25), (.01, 2.66, -1.3)])]
    b.loft(R, 'grey', caps=True); [b.tube(r, .022, 5, 'grey', closed=True) for r in R[1:3]]; [b.rod(R[k][i], R[k+1][i], .02, 5, 'grey') for k in (0, 1) for i in (0, 1, 2, 3, 6, 7, 8, 9)]
    for s in (1, -1):
        q = [(s*x, y, z) for x, y, z in ((.24, 1.0, 1.58), (.62, 1.0, 1.58), (.62, 2.33, .76), (.24, 2.33, .76))]; b.add(q if s > 0 else q[::-1], [(0, 1, 2, 3)], 'black'); b.tube(q, .03, 5, 'grey', closed=True); b.cube(.03, .5, .6, s*1.53, 1.75, -.2, 'dark') if False else b.box(.5, .08, .5, s*.55, 2.68, -.6, .02, 'grey'); b.rungs(s*.5, .3, 2.2, -1.52, 'z-', .34, .3, .14) if s > 0 else b.door(s*.5, .3, -1.53, 'z-', .55, 1.4)
        b.loft([[(s*.95, .5, 1.5), (s*.2, .5, 1.95), (s*.2, 1.0, 1.72), (s*.95, 1.0, 1.52)], [(s*.95, .45, 1.45), (s*.2, .45, 1.5), (s*.2, .95, 1.5), (s*.95, .95, 1.45)]], 'grey', caps=True); b.lathe([(.14, 0), (.14, .05), (0, .07)], s*1.54, 1.7, .1, 'x' if s > 0 else '-x', 12, 'dark'); b.bolts(0, 0, 0, 0, 0) if False else None
        x = s*.43; g.box(.3, .42, .9, x, ty, tz+.35, .05, 'dark'); g.lathe([(0, .7), (.11, .7), (.11, 1.1), (.1, 1.2), (.09, 2.4), (.075, 2.5), (.062, 3.9), (.085, 3.95), (.085, 4.15), (.05, 4.15), (.05, 3.8), (0, 3.8)], x, ty, tz, 'z', 14, 'dark')
    g.lathe([(0, -.22), (.62, -.22), (.62, .22), (0, .22)], 0, ty+.02, tz+.34, 'x', 30, 'white'); g.box(.3, .3, 1.0, 0, ty-.1, tz+.5, .05, 'grey')
    return ty, tz


KINDS = {'q240': (quad240, 4), 't130c': (twin130c, 2), 't100c': (twin100c, 2)}
