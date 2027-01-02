"""The Kirov's own guns: her 180 mm triple, her 100 mm single behind its bent shield, her main director with
its three rangefinders. How they look was read off two pictures of a model of her; the sizes are published ones
(the 180 mm B-1-P is 57 calibres, the 100 mm B-34 56) and what the pictures leave out is worked out."""
from soviet import *
import soviet as sv


def outline(k=1.0, d=0.0, n=14):
    """Half of the 180 mm house round from its flat face to the middle of its back: a bow of plate, straight sides, a tapered tail."""
    a0 = math.asin(1.62/3.12); q = [(1.62, .55+3.12*math.cos(a0))]+[(3.12*math.sin(a), .55+3.12*math.cos(a)) for a in [lerp(a0, pi/2, i/n) for i in range(1, n+1)]]+[(3.1, -1.4), (2.95, -2.7), (2.35, -4.3), (1.3, -4.75)]
    return [(x*k, (z+.6)*k-.6+d) for x, z in q]


def turret180(b, g):
    """A tall narrow house bent round its guns like a bow: the three barrels close together in one port, a roof that climbs to the
    hood over its rear, the rangefinder's windows in two boxes that stand out of its flanks."""
    ty, tz = 1.55, .9; GX = (-.82, 0, .82)
    b.lathe([(0, -.22), (2.95, -.22), (3.1, -.14), (3.1, .02), (0, .02)], ax='y', seg=64, mat='grey'); b.ring(3.12, .024, 0, -.06, 0, 'y', 64, 5, 'grey')
    o = outline(); roof = lambda x, z: 2.42-.055*(z+.6)-.12*(abs(x)/3.1)**2.4
    def row(k, y, d=0.0): h = outline(k, d); h = h+[(-x, z) for x, z in reversed(h)]; return [(x, y(x, z) if callable(y) else y, z) for x, z in h]
    b.loft([row(1.015, .02), row(1.015, .1), row(1.0, .14), row(1.0, lambda x, z: roof(x, z)-.2), row(.985, lambda x, z: roof(x, z)-.06), row(.94, roof)], 'grey', caps=False)
    b.loft([row(.94, roof), row(.72, lambda x, z: roof(x, z)+.07, -.1), row(.36, lambda x, z: roof(x, z)+.11, -.2), row(.02, lambda x, z: roof(x, z)+.12, -.3)], 'grey', caps=False)
    b.tube(row(1.018, .06), .03, 5, 'grey', closed=True); b.tube(row(.965, lambda x, z: roof(x, z)-.03), .026, 5, 'grey', closed=True)
    h = [(x, z) for x, _, z in row(1.0, 0)]
    for v in (.34, 1.25, 2.0):                                                            # her rivets, in rows round her plates
        for (x0, z0), (x1, z1) in zip(h[1:], h[2:]):
            l = math.hypot(x1-x0, z1-z0); w = math.atan2(z1-z0, -(x1-x0))
            for i in range(max(1, int(l/.34))): t = (i+.5)/max(1, int(l/.34)); x, z = lerp(x0, x1, t), lerp(z0, z1, t); b.box(.035, .035, .03, x, v, z, .006, 'grey', RY(math.atan2(x, z+.6)))
    for q in (-1, 1):
        for i in (3, 7, 11, 16): x, z = h[i]; b.beam((q*x*1.004, .15, z), (q*x*1.004, roof(x, z)-.22, z), .1, .02, 'grey')
        # the rungs either side of her port, and up her flank
        x, z = 1.95, .55+math.sqrt(3.12**2-1.95**2); w = math.asin(1.95/3.12)
        with b.at(T(q*x, 0, z) @ RY(q*w)): b.rungs(0, .3, 2.1, 0, 'z+', .38, .3, .12)
        with b.at(T(q*3.06, 0, -1.95) @ RY(q*(pi/2+.1))): b.rungs(0, .3, 2.25, 0, 'z+', .38, .3, .12); b.tube([(-1.3, 1.5, .0), (-1.3, 1.5, .12), (-.35, 1.5, .12), (-.35, 1.5, 0)], .018, 5, 'rail')
        # the rangefinder's box, its window forward under a brow
        b.box(1.0, 1.05, 1.5, q*3.05, 1.72, -3.0, .08, 'grey'); b.box(.6, .62, .1, q*3.18, 1.8, -2.24, .03, 'grey'); b.cube(.4, .42, .04, q*3.18, 1.8, -2.18, 'glass'); b.cube(.72, .05, .22, q*3.18, 2.16, -2.16, 'grey'); b.beam((q*2.9, 1.2, -3.5), (q*3.5, 1.2, -3.5), .06, .3, 'grey')
        b.side([(-3.7, 1.22), (-2.3, 1.22), (-2.6, .62), (-3.5, .62)], .05, q*2.95, mat='grey')
        # a door in her tail, sights' hoods, a hatch, vents
        b.push(T(q*1.86, .2, -4.53) @ RY(q*(pi-.42))); b.door(0, 0, .0, 'z+', .62, 1.4); b.pop()
        b.lathe([(.3, 0), (.3, .26), (.22, .38), (0, .42)], q*1.5, roof(1.5, 1.9)+.02, 1.9, 'y', 18, 'grey'); b.cube(.2, .1, .04, q*1.5, roof(1.5, 1.9)+.22, 2.2, 'glass')
        b.box(.7, .09, .7, q*1.5, roof(1.5, -.4)+.08, -.4, .025, 'grey'); b.handwheel(.12, q*1.5, roof(1.5, -.4)+.15, -.4, ax='y', mat='dark', knob=False); b.lathe([(.13, 0), (.13, .2), (.22, .24), (.22, .34), (.12, .42), (0, .44)], q*2.35, roof(2.3, -1.6)-.02, -1.6, 'y', 16, 'grey')
        b.tube([(q*2.5, roof(2.5, .5), .5), (q*2.5, roof(2.5, .5)+.3, .45), (q*2.5, roof(2.5, -1)+.3, -.95), (q*2.5, roof(2.5, -1), -1.0)], .018, 5, 'rail')
    # the hood over her rear: four plates to a flat top
    A = [(1.9, -1.9), (2.35, -2.6), (2.1, -4.15), (1.15, -4.6)]; B_ = [(1.15, -2.7), (1.35, -3.0), (1.2, -3.9), (.7, -4.15)]; R = lambda q, f: [(x, f(x, z), z) for x, z in q+[(-x, z) for x, z in reversed(q)]]
    b.loft([R(A, lambda x, z: roof(x, z)-.05), R(B_, lambda x, z: 3.28), R([(x*.05, -3.4+(z+3.4)*.05) for x, z in B_], lambda x, z: 3.3)], 'grey', caps=False); b.tube(R(B_, lambda x, z: 3.28), .024, 5, 'grey', closed=True)
    b.lathe([(.2, 0), (.2, .16), (.14, .24), (0, .26)], .5, 3.28, -3.4, 'y', 16, 'grey')
    # her port: a frame, the canvas gathered on each barrel
    zf = .55+3.12*math.cos(math.asin(1.62/3.12)); b.cube(2.72, 1.5, .05, 0, 1.55, zf+.015, 'black'); [b.beam((-1.4, y, zf+.03), (1.4, y, zf+.03), .1, .07, 'grey') for y in (.76, 2.32)]; [b.beam((q*1.4, .76, zf+.03), (q*1.4, 2.32, zf+.03), .1, .07, 'grey') for q in (-1, 1)]
    for x in GX:
        n = 20; S = [(.0, .405, .7), (.18, .4, .62), (.34, .36, .5), (.5, .33, .4), (.64, .3, .32), (.72, .24, .25)]
        b.loft([[(x+w*math.copysign(abs(math.cos(a))**.6, math.cos(a)), 1.55+hh*math.copysign(abs(math.sin(a))**.6, math.sin(a)), zf+.02+z) for a in [2*pi*i/n for i in range(n)]] for z, w, hh in S], 'canvas', caps=False)
    z0 = zf-tz
    for x in GX:
        g.lathe([(0, .6), (.3, .6), (.3, z0+.9), (.265, z0+1.0), (.265, 4.1), (.23, 4.2), (.215, 6.2), (.185, 6.3), (.15, 9.7), (.15, 9.8), (.17, 9.9), (.17, 10.02), (.155, 10.05), (.092, 10.05), (.09, 9.8), (.09, 9.4), (0, 9.4)], x, ty, tz, 'z', 22, 'grey'); g.ring(.27, .016, x, ty, tz+4.1, 'z', 20, 5, 'grey')
    return ty, tz


def single100(b, g):
    """One long gun on a low pedestal behind a shield bent over from its foot to its roof, open behind."""
    ty, tz = 1.5, -.15
    b.lathe([(0, 0), (1.3, 0), (1.3, .07), (1.18, .11), (1.18, .2), (0, .2)], ax='y', seg=44, mat='grey'); b.bolts(26, 1.24, 0, .07, 0, r=.02); b.lathe([(.7, .2), (.62, .35), (.55, .8), (0, .8)], ax='y', seg=28, mat='grey')
    w = 1.42; n = 9
    # the shield's side seen square on: foot, a face laid back, a round shoulder, a roof
    C = [(1.62, .28), (1.5, .9), (1.28, 1.6)]+[(.62+.72*math.cos(a), 1.72+.68*math.sin(a)) for a in [lerp(.18, pi/2, i/n) for i in range(n+1)]]+[(-.25, 2.42), (-.95, 2.4)]
    def slot(z, y): return y > .95 and z > .5
    for e, f in ((0, 1), (.03, -1)):
        for (z0, y0), (z1, y1) in zip(C, C[1:]):
            cut = (y0+y1)/2 > .95 and (z0+z1)/2 > .42
            for a, c in (((-w, -.26), (.26, w)) if cut else ((-w, w),)): q = [(a, y0-e, z0-e), (c, y0-e, z0-e), (c, y1-e, z1-e), (a, y1-e, z1-e)]; b.add(q, [(0, 1, 2, 3) if f > 0 else (3, 2, 1, 0)], 'grey')
    for s in (1, -1):
        o = C+[(-.95, 1.5), (-.45, .7), (-.35, .28)]; V = [(s*w, y, z) for z, y in o]; c = (s*w, 1.2, .3); m = len(o)
        for d, f in ((0, s), (-s*.03, -s)): W = [(x+d, y, z) for x, y, z in V]+[(c[0]+d, c[1], c[2])]; b.add(W, [((i, (i+1) % m, m) if f < 0 else ((i+1) % m, i, m)) for i in range(m)], 'grey')
        b.tube(V, .028, 5, 'grey', closed=True); [b.beam((s*(w-.03), .3, z), (s*(w-.03), 2.2, z-.2), .05, .05, 'grey') for z in (.1, .8)]
        b.tube([(s*.26, y, z) for z, y in C if y > .9 and z > .4], .03, 5, 'grey')
        b.box(.34, .26, .1, s*.8, 1.62, 1.28, .025, 'grey'); b.cube(.24, .13, .04, s*.8, 1.62, 1.34, 'black'); b.cube(.4, .04, .18, s*.8, 1.8, 1.36, 'grey')
        b.cube(.42, .05, 1.2, s*.95, .24, -.4, 'dark'); b.box(.34, .05, .32, s*.85, .86, -.55, .02, 'dark'); b.box(.3, .28, .04, s*.85, 1.06, -.72, .02, 'dark'); b.rod((s*.85, .25, -.5), (s*.85, .85, -.55), .035, 7, 'grey'); b.handwheel(.16, s*.75, 1.25, -.1, ax='x', mat='dark', knob=False)
        b.beam((s*.34, .7, tz), (s*.34, ty+.14, tz), .1, .44, 'grey'); b.lathe([(.16, 0), (.16, .07), (.08, .1), (0, .1)], s*.39, ty, tz, 'x' if s > 0 else '-x', 16, 'grey'); b.box(.3, .5, .5, s*1.1, .55, .55, .03, 'grey')
    b.beam((-1.4, 2.43, -.9), (1.4, 2.43, -.9), .06, .05, 'grey')
    g.box(.5, .5, 1.5, 0, ty-.02, -.35, .05, 'grey'); g.box(.34, .44, .42, 0, ty, -1.2, .04, 'dark'); g.lathe([(0, .2), (.2, .2), (.2, 1.5), (.17, 1.6), (.16, 2.3), (.125, 2.4), (.08, 4.35), (.08, 4.4), (.098, 4.47), (.098, 4.56), (.088, 4.6), (.052, 4.6), (.05, 4.4), (0, 4.4)], 0, ty, tz, 'z', 18, 'grey')
    for y in (.3, -.27): g.lathe([(0, -.6), (.085, -.6), (.085, 1.1), (.06, 1.16), (0, 1.16)], 0, ty+y, tz, 'z', 12, 'grey')
    g.box(.22, .1, .9, .12, ty-.3, -1.5, .02, 'grey'); g.box(.48, .8, .04, 0, ty, tz+1.35, .012, 'grey')
    return ty, tz


def director_main(p, x, y, z):
    """Her main battery's director: a house of flat plates on its roller path, one six-metre rangefinder before it and two behind it one
    over the other, their turned ends standing out either side; a conning hump and the officer's round hood on its roof."""
    with p.at(T(x, y, z)):
        p.lathe([(1.75, 0), (1.75, .1), (1.6, .18), (1.6, .34), (0, .34)], ax='y', seg=44, mat='grey'); p.bolts(28, 1.68, 0, .1, 0, r=.022)
        plates(p, [(1.1, .34, 2.0), (1.75, .34, 1.25), (1.75, .34, -1.3), (1.15, .34, -1.75)], [(.85, 2.1, 1.35), (1.45, 2.3, .75), (1.5, 2.5, -1.2), (1.0, 2.5, -1.6)], (0, 1.3, 0), .05, .1)
        for v, zz, l, r in ((1.6, 1.1, 3.7, .27), (1.05, -.5, 3.1, .29), (2.05, -.62, 3.1, .29)):
            for q in (-1, 1):
                d = 'x' if q > 0 else '-x'; p.lathe([(r+.13, 0), (r+.13, .2), (r+.04, .26), (r, .3), (r*.96, l-2.25), (r*.96, l-2.2), (r+.05, l-2.16), (r+.05, l-1.98), (r, l-1.94), (r, l-1.62), (r*.7, l-1.55), (0, l-1.54)], q*1.5, v, zz, d, 24, 'grey')
                X = q*(l-.5); p.box(.34, .3, .14, X, v, zz+r, .025, 'grey'); p.cube(.23, .19, .03, X, v, zz+r+.085, 'glass'); p.cube(.4, .035, .15, X, v+.18, zz+r+.07, 'grey'); p.ring(r+.006, .016, q*2.1, v, zz, 'x', 22, 5, 'grey')
        for q in (-1, 1):
            p.box(.42, .3, .12, q*.5, 1.72, 1.62, .025, 'grey'); p.cube(.3, .17, .03, q*.5, 1.72, 1.69, 'glass'); p.cube(.5, .04, .18, q*.5, 1.9, 1.66, 'grey')
            [p.tube([(q*1.64, v, .1), (q*1.84, v, .1), (q*1.84, v, .44), (q*1.64, v, .44)], .014, 4, 'rail') for v in (.7, 1.0, 1.6, 1.9)]
            p.lathe([(.11, 0), (.11, .14), (.18, .18), (.18, .26), (.1, .32), (0, .34)], q*1.0, 2.45, -1.0, 'y', 14, 'grey'); p.tube([(q*1.35, 2.35, .55), (q*1.35, 2.7, .5), (q*1.4, 2.85, -1.0), (q*1.4, 2.5, -1.05)], .016, 5, 'rail')
        p.box(1.5, .42, 1.1, 0, 2.55, .05, .1, 'grey'); p.cube(.9, .17, .03, 0, 2.62, .61, 'glass'); p.cube(1.1, .04, .2, 0, 2.77, .65, 'grey'); p.lathe([(.36, 0), (.36, .3), (.3, .42), (.14, .5), (0, .52)], 0, 2.74, -.35, 'y', 22, 'grey')
        for a in (-.7, 0, .7): p.push(T(0, 2.92, -.35) @ RY(a)); p.cube(.17, .1, .03, 0, 0, .36, 'glass'); p.pop()
        p.push(T(0, .4, -1.72) @ RY(pi)); p.door(0, 0, .03, 'z+', .58, 1.4); p.pop()


def ball(p, x, y, z, yaw=0.0):
    """The stabilised director of her 100 mm guns: a shut ball slung in a ring on its column, its rangefinder's two eyes looking out in front of
    it under hoods, the officer's lid on top."""
    with p.at(T(x, y, z) @ RY(yaw)):
        c = 1.72; R = 1.36; p.lathe([(1.0, 0), (1.0, .12), (.86, .2), (.84, .45), (1.0, .55), (1.0, .62), (0, .62)], ax='y', seg=36, mat='grey'); p.bolts(18, .93, 0, .12, 0, r=.022)
        p.lathe([(R*math.sin(a), c-R*math.cos(a)) for a in [lerp(.5, pi-.02, i/24) for i in range(25)]], ax='y', seg=48, mat='grey'); p.ring(R+.02, .05, 0, c-.35, 0, 'y', 48, 6, 'grey') if False else p.tube([((R+.03)*math.sin(a), c-.1, (R+.03)*math.cos(a)) for a in [2*pi*i/44 for i in range(44)]], .05, 6, 'grey', closed=True)
        for b in [2*pi*(k+.5)/8 for k in range(8)]: p.tube([((R+.008)*math.sin(a)*math.sin(b), c-(R+.008)*math.cos(a), (R+.008)*math.sin(a)*math.cos(b)) for a in [lerp(.55, pi-.3, i/12) for i in range(13)]], .014, 4, 'grey')
        p.tube([((R+.008)*math.cos(a), c+.5, 0) if False else (math.sqrt(R*R-.25)*1.006*math.sin(a), c+.5, math.sqrt(R*R-.25)*1.006*math.cos(a)) for a in [2*pi*i/40 for i in range(40)]], .014, 4, 'grey', closed=True)
        for q in (-1, 1):
            p.lathe([(.3, 0), (.3, .5), (.34, .52), (.34, .75), (.29, .8), (.24, .8), (.24, .7), (0, .7)], q*.95, c+.32, .62, 'z', 22, 'grey'); p.cyl(.22, .02, q*.95, c+.32, 1.33, 'z', 20, .004, 'glass'); p.beam((q*.64, c+.66, 1.15), (q*1.26, c+.66, 1.15), .05, .6, 'grey')
            p.box(.16, .5, .3, q*(R+.06), c-.1, 0, .04, 'grey'); p.box(.3, .2, .12, q*.42, c+.72, 1.06, .025, 'grey'); p.cube(.2, .1, .03, q*.42, c+.72, 1.13, 'glass'); p.tube([(q*.45, c+1.28, -.2), (q*.5, c+1.42, -.3), (q*.75, c+1.2, -.5), (q*.7, c+1.05, -.5)], .016, 5, 'rail')
        p.lathe([(.42, 0), (.42, .2), (.36, .3), (.16, .38), (0, .4)], 0, c+R-.1, -.1, 'y', 24, 'grey'); p.box(.3, .34, .5, 0, c+R+.2, .28, .05, 'grey'); p.cube(.2, .18, .03, 0, c+R+.24, .545, 'glass'); p.push(T(0, c-.35, -R+.03)); p.box(.6, .9, .1, 0, 0, 0, .03, 'grey'); p.pop()


KINDS = {'t180k': (turret180, 3), 's100b': (single100, 1)}
