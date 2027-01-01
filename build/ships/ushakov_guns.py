"""Steel Currents: Naval Battles. The Ushakov's guns: the 406 mm triple turret, all flat plates, its white bags drawn down off the roof's edge; the quadruple
130 mm, two guns over two in a flat-plated house with slots through its roof and a hooded sight at each shoulder; the quadruple 45 mm sunk in its bucket of
plate; the quadruple 25 mm in its box. Shapes off the owner's pictures of her (1 Jan 2027). The ship kit's rule: foot at the origin, laid along +Z, what
trains in `b`, what elevates about (0, ty, tz) in `g`. Plates are flat where the picture has them flat."""
from marine import *
from richelieu_guns import both
from dunkerque_guns import box_
from lorraine_guns import rungs_, strap_

GX = (-2.67, 0.0, 2.67)


def raft_(p, x, y, z, yaw, L_=3.5, w=1.25):
    "one of her red rafts: a fat oblong ring with yellow ends, its net floor, lashings round it"
    with p.at(T(x, y, z) @ RY(yaw)):
        r = .24; h, l = w/2-r, L_/2-r; c = .34; q = []
        for a, b, a0 in ((h-c, l-c, 0), (-h+c, l-c, pi/2), (-h+c, -l+c, pi), (h-c, -l+c, 1.5*pi)): q += [(a+c*math.cos(a0+k*pi/8), b+c*math.sin(a0+k*pi/8)) for k in range(5)]
        q += [q[0]]; m = lambda v: 'yellow' if abs(v) > l-.55 else 'red'; i = 0
        while i < len(q)-1:
            j = i+1; M_ = m((q[i][1]+q[j][1])/2)
            while j < len(q)-1 and m((q[j][1]+q[j+1][1])/2) == M_: j += 1
            p.tube([(a, r, b) for a, b in q[i:j+1]], r, 10, M_); i = j
        for k in range(1, 9): b = lerp(-l, l, k/9); p.rod((-h, r*.7, b), (h, r*.7, b), .022, 4, 'canvas')
        for k in (-1, 0, 1): p.rod((k*h*.5, r*.72, -l), (k*h*.5, r*.72, l), .022, 4, 'canvas')
        for b in (-l*.45, l*.45): p.tube([(-h-r-.02, r*.4, b), (-h-r*.8, r*1.8, b), (-h, 2*r+.03, b), (h, 2*r+.03, b), (h+r*.8, r*1.8, b), (h+r+.02, r*.4, b)], .03, 5, 'canvas')


def sideladder(q):
    "the open ladder on her side: a small railed stage at its head, two strings of treads down and aft to a lower step"
    q.push(T(0, .1, .02)); t = [(-.1, .55, .62), (-1.5, -1.0, .5)]
    q.beam((-.1, .55, .35), (1.0, .55, .35), .7, .06, 'grey'); [q.rod((k, .52, .62), (k, -.05, .02), .03, 5, 'grey') for k in (.0, .9)]
    for z in (.12, .62): q.beam((t[0][0], t[0][1], z), (t[1][0], t[1][1], z), .05, .14, 'grey')
    for i in range(6): f = (i+.5)/6; q.beam((-.1-1.4*f, .55-1.55*f, .12), (-.1-1.4*f, .55-1.55*f, .62), .04, .2, 'grey')
    q.beam((-2.1, -1.02, .35), (-1.45, -1.02, .35), .62, .06, 'grey'); q.rod((-1.8, -1.04, .6), (-1.8, -1.5, .02), .03, 5, 'grey')
    for v in (.5, .95): q.tube([(-.1, .55+v, .66), (1.0, .55+v, .66), (1.0, .55+v, .05)], .018, 5, 'rail'); q.rod((-.1, .55+v, .66), (-1.5, -1.0+v, .66), .018, 5, 'rail')
    for x, y in ((-.1, .55), (.45, .55), (1.0, .55), (-.8, -.22), (-1.5, -1.0)): q.rod((x, y, .66), (x, y+.95, .66), .02, 5, 'rail')
    q.pop()


def turret406(b, g, aft=False):
    """The triple 406: plan and heights off the pictures: a long nose, its sides in four flats, leaning in all round, a nearly level roof."""
    ty, tz = 3.2, 3.4; y0 = 1.35
    lo = [(3.75, 9.1), (4.9, 7.6), (6.1, 4.6), (6.4, 1.2), (6.15, -2.6), (4.7, -8.6)]; tp = [(3.55, 7.3), (4.3, 6.2), (5.15, 4.0), (5.4, 1.0), (5.1, -2.4), (3.75, -8.0)]
    roof = table([(-8.4, 5.05), (-2, 5.42), (3, 5.42), (7.4, 5.12)]); hi = [(lerp(a[0], c[0], .8), lerp(a[1], c[1], .8)) for a, c in zip(lo, tp)]; y1 = lambda z: lerp(y0, roof(z), .8)
    W = box_(b, lo, hi, tp, y0, y1, roof, .03)
    b.lathe([(0, .02), (6.02, .02), (6.02, .16), (5.92, .2), (5.92, 1.2), (6.02, 1.24), (6.02, 1.38), (0, 1.38)], ax='y', seg=120, mat='grey')
    for i in range(20): b.push(RY(2*pi*i/20)); b.cube(.1, .95, .03, 0, .7, 5.92, 'grey'); b.pop()
    F_ = lambda x, v, o=0.0: (x, lerp(y0, roof(7.3), v)+o*.45, lerp(9.1, 7.3, v)+o)                                                                            # her sloping face
    b.add([F_(-3.75, 0), F_(3.75, 0), F_(3.55, 1), F_(-3.55, 1)], [(0, 1, 2, 3)], 'grey')
    for x in GX:
        w = .98; b.add([F_(x-w, .02, .015), F_(x+w, .02, .015), F_(x+w, .99, .015), F_(x-w, .99, .015)], [(0, 1, 2, 3)], 'black')
        for s in (1, -1):
            b.beam(F_(x+s*(w+.06), .0, .03), F_(x+s*(w+.06), 1.0, .03), .1, .14, 'grey'); [b.bolt(*F_(x+s*(w+.06), k/15, .12), r=.03, ax='z', mat='grey') for k in range(1, 15)]
        # a bag: a broad sheet over the roof's edge, drawn in ever deeper folds to the collar on the barrel
        c = lambda t: max(0.0, min(1.0, t)); R = []
        for k, (y, z, a, h) in enumerate([(roof(7.0)+.05, 7.05, w*.96, .06), (roof(7.3)+.03, 7.5, w*.97, .2), (4.72, 7.98, w*.97, .42), (4.25, 8.35, w*.95, .68), (3.8, 8.8, w*.9, .98), (3.5, 9.4, w*.82, 1.0), (3.35, 10.0, w*.74, .84), (3.25, 10.6, .66, .69), (3.2, 11.2, .6, .6), (3.2, 11.6, .585, .585)]):
            R.append([(x+a*math.copysign(abs(math.cos(t))**.6, math.cos(t)), y+h*math.copysign(abs(math.sin(t))**.6, math.sin(t))*(1 if math.sin(t) > 0 or k > 5 else 1.35), z-(h*math.sin(t)*.35 if k < 6 else 0)+(.045 if k in (3, 5, 7) else 0)*math.sin(6*t)) for t in [2*pi*q/28 for q in range(28)]])
        b.loft(R[:6], 'white', caps=True); g.loft(R[5:], 'white', caps=True); [b.tube([p_ for p_ in r], .028, 5, 'canvas', closed=True) for r in R[2:5]]; g.tube(R[7], .028, 5, 'canvas', closed=True); g.ring(.6, .035, x, ty, tz+8.15, 'z', 28, 6, 'dark')
        g.lathe([(0, 2.0), (.56, 2.0), (.56, 10.9), (.53, 10.98), (.49, 11.05), (.47, 14.2), (.44, 14.28), (.33, 18.35), (.355, 18.42), (.355, 18.6), (.25, 18.62), (.16, 18.62), (.155, 18.1), (.155, 16.8), (0, 16.8)], x, ty, tz, 'z', 40, 'smooth'); g.lathe([(.154, 16.9), (0, 16.9)], x, ty, tz, 'z', 20, 'black'); [g.ring(r_, .018, x, ty, tz+z, 'z', 32, 4, 'dark') for z, r_ in ((8.25, .56), (11.0, .53), (14.24, .46))]
    # her roof: seams, the sight hoods at her shoulders, the lids
    for z in (3.4, -2.2, -5.4): b.beam((-4.9 if z > 0 else -4.6 if z > -4 else -4.0, roof(z)+.035, z), (4.9 if z > 0 else 4.6 if z > -4 else 4.0, roof(z)+.035, z), .09, .016, 'grey')
    for x in (-1.9, 1.9): b.beam((x, roof(7)+.035, 7.0), (x, roof(-7.8)+.035, -7.8), .08, .016, 'grey')
    for s in (1, -1):
        b.lathe([(.36, 0), (.36, .1), (.3, .16), (.3, .56), (.22, .74), (0, .8)], s*4.35, roof(3.1)+.02, 3.1, 'y', 24, 'grey'); b.lathe([(.18, .1), (.18, .44), (.13, .46), (0, .44)], s*4.35, roof(3.1)+.42, 3.1, 'z', 16, 'grey'); b.lathe([(.12, .455), (0, .46)], s*4.35, roof(3.1)+.42, 3.1, 'z', 14, 'black')
        for x, z in ((1.0, -3.6), (2.9, .4)): b.box(.85, .08, .85, s*x, roof(z)+.05, z, .03, 'grey')
        both(b, W(3, .78, .5, .006), lambda q: (rungs_(q, 2.6, .18))) if s > 0 else None
        b.door(s*1.6, 1.6, -8.52, 'z-', .8, 1.7); b.rungs(s*3.2, 1.5, 4.8, -8.5, 'z-', .42, .32, .2)
        for z in (-7.9, -7.0, -6.1): b.beam((s*3.6, .1-1.0*0, z), (s*3.6, y0+.05, z), .06, .06, 'grey') if False else None
        # the ladder stage folded against her side, a railed step and its stay
        both(b, W(3, .52, .5, .01), sideladder) if s > 0 else None
    for i, t in ((1, .55), (2, .5), (3, .12), (4, .5)): both(b, W(i, t, .5, .004), lambda q: strap_(q, 3.1, .07))
    if aft: pass
    return ty, tz


def turret406r(b, g):
    "the same with her rafts on its roof, as the picture has them on No.2 and No.3: four abreast forward of two apart, a white dome abaft"
    r = turret406(b, g); roof = lambda z: 5.05+(z+8.4)*.0575 if z < -2 else 5.42
    for i, (x, z) in enumerate(((3.0, -1.9), (1.4, -2.0), (-.2, -2.1), (-1.8, -2.2))): raft_(b, x, roof(z)+.03, z, pi/2*0+.02)
    for x, z in ((2.55, -6.3), (-2.3, -5.9)): raft_(b, x, roof(z)+.03, z, .05)
    b.lathe([(.55, 0), (.55, .12), (.62, .2), (.62, .85), (.52, 1.15), (.3, 1.33), (0, 1.38)], .4, roof(-6.4)+.03, -6.4, 'y', 28, 'grey'); return r


def quad130(b, g, twin=False):
    """The quadruple 130: a long flat-plated house, its after corners cut; before, a face in three flats with a shelf between the guns; the guns two over two
    come up through slots that run back over the roof, white canvas in them; a hooded sight with white lights at each shoulder."""
    ty, tz = 1.95, .75; y0 = .62
    lo = [(1.55, 2.95), (2.25, 2.25), (2.3, -2.3), (1.5, -3.15)]; hi = [(1.5, 2.75), (2.2, 2.1), (2.25, -2.3), (1.45, -3.1)]; tp = [(1.25, 1.9), (1.7, 1.45), (1.7, -2.0), (1.05, -2.65)]
    roof = table([(-2.7, 3.35), (-1.2, 3.62), (.6, 3.6), (1.95, 3.25)]); y1 = table([(-3.2, 2.75), (-1, 2.95), (1.5, 2.85), (2.9, 2.55)]); W = box_(b, lo, hi, tp, y0, y1, roof, .022)
    W_ = 'grey' if twin else 'white'
    b.lathe([(0, .02), (1.86, .02), (1.86, .12), (1.78, .18), (1.78, .6), (1.84, .66), (0, .66)], ax='y', seg=64, mat='grey')
    b.add([(-1.55, y0, 2.95), (1.55, y0, 2.95), (1.5, y1(2.75), 2.75), (-1.5, y1(2.75), 2.75)], [(0, 1, 2, 3)], 'grey'); b.add([(-1.5, y1(2.75), 2.75), (1.5, y1(2.75), 2.75), (1.25, roof(1.9), 1.9), (-1.25, roof(1.9), 1.9)], [(0, 1, 2, 3)], 'grey')
    for x in ((-.5, .5) if twin else (-.78, .78)):
        f = [(.95, 2.96), (1.7, 2.87), (2.55, 2.79), (2.95, 2.15), (3.27, 1.92), (3.5, 1.1), (3.63, .5), (3.645, -.55)]; w = .3
        b.add([(x+q*w, v+.015, z+.02) for v, z in f for q in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(f)-1)], 'black'); [b.tube([(x+q*(w+.04), v+.03, z+.03) for v, z in f], .032, 5, 'grey') for q in (-1, 1)]; b.tube([(x+math.sin(a)*(w+.04), 3.67, -.55-math.cos(a)*.3) for a in [lerp(-pi/2, pi/2, i/8) for i in range(9)]], .032, 5, 'grey')
        g.add([(x+q*.27, ty+1.72*math.sin(a), tz+1.9*math.cos(a)) for a in [lerp(-.55, 2.25, i/22) for i in range(23)] for q in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(22)], W_); [g.add([(x+q*.27, ty, tz)]+[(x+q*.27, ty+1.72*math.sin(a), tz+1.9*math.cos(a)) for a in [lerp(-.55, 2.25, i/16) for i in range(17)]], [((0, i+1, i+2) if q < 0 else (0, i+2, i+1)) for i in range(16)], W_) for q in (-1, 1)]
        for v in ((0,) if twin else (-.24, .24)): g.lathe([(0, 1.6), (.15, 1.6), (.15, 2.5), (.12, 2.56), (.115, 3.3), (.095, 3.38), (.078, 5.1), (.074, 5.4), (.09, 5.45), (.09, 5.62), (.062, 5.64), (.055, 5.4), (0, 5.4)], x, ty+v, tz, 'z', 22, 'smooth'); g.ring(.15, .02, x, ty+v, tz+2.52, 'z', 18, 5, 'dark')
    if not twin: b.loft([[(a, v, z) for a in (-.42, .42)][::1]+[(a, v-.5, z-.02) for a in (.42, -.42)] for v, z in ((2.62, 3.25), (3.3, 1.95))], 'grey', caps=True)                                       # the shelf that runs out between the pairs
    for s in (1, -1):
        b.loft([[(s*1.55+a, v, z) for a, v in ((-.34, 0+h), (.3, -.12+h), (.24, .5+h), (-.26, .56+h))] for z, h in ((.75, 3.25), (1.55, 3.12), (1.85, 2.98))], 'grey', caps=True); b.add([(s*1.55+a, v, 1.865+.0*a) for a, v in ((-.26, 3.06), (.22, 2.95), (.17, 3.38), (-.2, 3.45))], [(0, 1, 2, 3)], W_); b.cube(.03, .3, .3, s*1.84, 3.3, 1.35, W_); b.beam((s*1.27, 3.02, 1.9), (s*1.35, 3.55, 1.86), .05, .06, 'grey')
        both(b, W(0, .5, .42, .01), lambda q: (q.cube(.34, .36, .03, 0, 0, .0, 'black'), q.tube([(-.2, -.22, .03), (.2, -.22, .03), (.2, .22, .03), (-.2, .22, .03)], .03, 5, 'grey', closed=True), q.box(.44, .05, .2, 0, .3, .1, .02, 'grey'))) if s > 0 else None
        b.tube([(s*2.31, 2.35, -1.0), (s*2.4, 2.4, -1.0), (s*2.4, 2.46, -.55), (s*2.31, 2.42, -.5)], .03, 5, 'grey'); b.door(s*.7, .8, -3.16, 'z-', .7, 1.6)
        for x, z in ((.75, -1.9),): b.box(.6, .06, .6, s*x, roof(z)+.05, z, .02, 'grey')
        b.box(.5, .06, .4, s*1.9, .35, -1.9, .02, 'grey'); [b.rod((s*(1.9+a), .36, -1.9), (s*(1.9+a), .7, -1.9), .02, 5, 'rail') for a in (-.2, .2)]
    both(b, W(1, .68, .5, .008), lambda q: rungs_(q, 2.1, .16)); both(b, W(1, .36, .5, .004), lambda q: strap_(q, 2.1, .06)); both(b, W(1, .9, .5, .004), lambda q: strap_(q, 2.1, .06)); [b.tube([(s*.9, 3.5, -2.3), (s*.9, 3.72, -2.3), (s*.6, 3.72, -2.3), (s*.6, 3.5, -2.3)], .016, 4, 'rail') for s in (1, -1)]
    return ty, tz


def quad130d(b, g):
    "the same with the white dome of a radar on its roof before, as the picture has it on the upper ones"
    r = quad130(b, g); b.lathe([(.44, 0), (.44, .2), (.52, .28), (.52, .95), (.43, 1.25), (.24, 1.42), (0, 1.47)], 0, 3.5, 1.05, 'y', 28, 'grey'); b.ring(.53, .025, 0, 3.8, 1.05, 'y', 26, 5, 'grey'); return r


def quad45(b, g):
    """The quadruple 45 mm SM-20-ZIF: a bucket of flat plate, high sided and open before, its sill broad and bevelled, two seats in hooded wells; the four guns
    two over two up its middle on a tall yoke, a screen of sights behind."""
    ty, tz = 1.85, -.35
    b.lathe([(0, .0), (1.45, .0), (1.45, .08), (1.3, .14), (0, .14)], ax='y', seg=48, mat='grey')
    lo = [(.55, 1.55), (1.3, 1.25), (1.55, .3), (1.5, -1.35), (.9, -1.6)]; H = [(.8, 1.95), (1.6, 1.6), (1.82, .5), (1.72, -1.35), (1.0, -1.65)]; Y_ = [.62, .7, 1.05, 2.45, 2.6]
    a, c = mirror(lo), mirror(H); t = Y_+Y_[::-1]; n = len(a)
    b.add([(x, .14, z) for x, z in a]+[(x, h, z) for (x, z), h in zip(c, t)], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], 'grey'); d = [(x*.95, z*.95) for x, z in c]; e = [(x*.93, z*.93) for x, z in a]
    b.add([(x, h, z) for (x, z), h in zip(c, t)]+[(x, h, z) for (x, z), h in zip(d, t)], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], 'grey'); b.add([(x, h, z) for (x, z), h in zip(d, t)]+[(x, .2, z) for x, z in e], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], 'grey'); b.prism(e, .18, .2, 'slate', bottom=False); b.tube([(x, h+.02, z) for (x, z), h in zip([((p[0]+q[0])/2, (p[1]+q[1])/2) for p, q in zip(c, d)], t)], .04, 6, 'grey', closed=True)
    b.loft([[(-.95*k, .2, z), (.95*k, .2, z), (.8*k, h, z-.08), (-.8*k, h, z-.08)] for z, h, k in ((1.78, .58, .95), (1.2, .78, 1.0), (.6, .95, 1.0), (.5, .3, 1.0))], 'grey', caps=True)
    for s in (1, -1):
        b.loft([[(s*(.98+x), v, z) for x, v in ((-.27, .2), (.27, .2), (.27, h), (.16, h+.14), (-.16, h+.14), (-.27, h))] for z, h in ((1.1, .62), (.75, 1.02), (.15, 1.32), (-.35, 1.34))], 'grey', caps=True); b.box(.42, .5, .1, s*.98, 1.55, -.55, .04, 'grey'); b.box(.44, .1, .44, s*.98, .95, -.75, .04, 'dark'); b.cube(.2, .32, .03, s*.98, 1.02, .74, 'black', RX(-.6))
        b.loft([[(s*(.46+k), .2, .45), (s*(.46+k), .2, -.75), (s*(.46+k), 2.0, -.55), (s*(.46+k), 2.0, -.12)] for k in (-.05, .05)], 'grey', caps=True); b.lathe([(.17, 0), (.17, .09), (0, .11)], s*.5, ty, tz, 'x' if s > 0 else '-x', 18, 'grey')
        b.box(.5, .6, .08, s*.95, 2.3, -1.3, .03, 'grey'); b.rungs(s*1.25, .2, 2.2, -1.72, 'z-', .36, .3, .12) if s > 0 else None; b.handwheel(.16, s*.72, 1.15, .1, ax='x', mat='dark', knob=False)
        for v in (-.2, .2):
            x = s*.24; g.box(.26, .24, 1.0, x, ty+v, tz-.2, .03, 'dark'); g.lathe([(0, .25), (.09, .25), (.09, .95), (.06, 1.0), (.055, 1.7), (.045, 1.74), (.038, 3.5), (.058, 3.56), (.058, 3.84), (.03, 3.86), (.026, 3.6), (0, 3.6)], x, ty+v, tz, 'z', 16, 'smooth'); [g.ring(.06, .014, x, ty+v, tz+.5+.13*k, 'z', 12, 4, 'grey') for k in range(7)]; g.box(.14, .2, .3, x+s*.14, ty+v+.16, tz-.15, .02, 'gun')
    g.box(.3, .74, .5, 0, ty, tz-.1, .03, 'dark'); b.box(1.1, .5, .5, 0, 2.15, -1.3, .05, 'grey'); b.tube([(-1.2, 2.3, -1.2), (-1.2, 2.72, -1.15), (1.2, 2.72, -1.15), (1.2, 2.3, -1.2)], .025, 5, 'rail'); b.tube([(-.4, 2.4, -1.15), (-.4, 2.85, -1.1), (.4, 2.85, -1.1), (.4, 2.4, -1.15)], .025, 5, 'rail')
    return ty, tz


def quad25(b, g):
    "the quadruple 25 mm BL-120: a tall open-topped box of plate, its back higher, the four guns in two rows across its face"
    ty, tz = 1.32, .1
    b.lathe([(0, 0), (1.05, 0), (1.05, .1), (.95, .16), (0, .16)], ax='y', seg=44, mat='grey'); q = mirror([(1.02, -1.0), (1.02, .75), (.72, 1.0)]); h = [1.95, 1.3, 1.02, 1.02, 1.3, 1.95]; n = 6; e = [(x*.94, z*.94) for x, z in q]
    b.add([(x, .14, z) for x, z in q]+[(x, v, z) for (x, z), v in zip(q, h)], [((i+1) % n, i, n+i, n+(i+1) % n)[::-1] for i in range(n)], 'grey'); b.add([(x, v, z) for (x, z), v in zip(q, h)]+[(x, v, z) for (x, z), v in zip(e, h)]+[(x, .2, z) for x, z in e], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[(n+i, n+(i+1) % n, 2*n+(i+1) % n, 2*n+i) for i in range(n)], 'grey'); b.prism(e, .18, .2, 'slate', bottom=False); b.tube([(x, v+.015, z) for (x, z), v in zip(q, h)], .028, 5, 'grey', closed=True)
    for s in (1, -1): b.loft([[(s*(.8+k), .2, .4), (s*(.8+k), .2, -.5), (s*(.8+k), ty+.2, -.1), (s*(.8+k), ty+.2, .25)] for k in (-.05, .05)], 'grey', caps=True); b.box(.4, .5, .08, s*.45, 1.5, -.7, .03, 'grey'); b.box(.4, .08, .4, s*.45, .85, -.6, .03, 'dark'); b.cube(.05, 1.0, .02, s*1.025, .8, -.2, 'grey')
    g.box(1.5, .14, .34, 0, ty, tz, .03, 'dark')
    for x in (-.5, -.17, .17, .5): g.box(.17, .22, .8, x, ty+.08, tz-.15, .02, 'dark'); g.lathe([(0, .2), (.06, .2), (.055, .5), (.04, .54), (.028, 1.5), (.045, 1.54), (.045, 1.72), (.02, 1.73), (0, 1.7)], x, ty+.08, tz, 'z', 12, 'dark'); g.box(.13, .22, .24, x, ty+.28, tz-.1, .02, 'gun')
    b.tube([(-.8, 1.95, -1.0), (-.8, 2.2, -.95), (.8, 2.2, -.95), (.8, 1.95, -1.0)], .02, 5, 'rail'); return ty, tz


KINDS = {'sm406': (turret406, 3), 'sm406r': (turret406r, 3), 'bl130': (quad130, 4), 'bl130d': (quad130d, 4), 'sm45': (quad45, 4), 'bl25': (quad25, 4)}
