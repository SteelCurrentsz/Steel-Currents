"""Steel Currents: Naval Battles. What the United States Navy's fast battleships carry beyond
usn_cruiser.py: the sixteen-inch triple, the big directors on their towers, funnels in one
casing with the uptakes' trunk, their raked caps. The same rules: foot at the origin, laid
along +Z, what trains in `b`, what elevates about (0, ty, tz) in `g`.

Off the ships' booklets of general plans and photographs of the time. Outer shapes for a
game: nothing inside them is drawn."""
from usn_cruiser import *
from common import *
from decks import lockers, ready_box
from hullform import FT
import usn_cruiser as us


# ---- the sixteen-inch triple of the Iowa class --------------------------------------------------
def turret16(b, g, L=18.35, tub_=False, guns=3):
    """A long six-sided gunhouse, its face laid back, its rear overhang cut up from below."""
    ty, tz, H = 1.5, 1.6, 2.99; GX = (-3.1, 0, 3.1) if guns == 3 else (-1.7, 1.7); K = 1 if guns == 3 else .82; W = table([(-9.9, 4.55*K), (-8.8, 4.9*K), (0, 6.2*K), (5.55, 4.86*K)])
    lo = lambda z: lerp(.55, .06, min(1, (z+9.9)/2.3)); zs = [5.55, 2.75, 0, -2.9, -5.9, -7.6, -8.8]; m = [(2.6*K, -9.45), (0, -9.95)]
    def ring(kind):
        """Her outline at the foot of her walls, at their head, on her roof."""
        q = []
        for z in zs:
            w, e = W(z), .0
            if kind == 'foot': q.append((w, lo(z), z))
            elif kind == 'head': zz = 3.62 if z == 5.55 else min(z, 2.6); q.append((W(zz), H-.05, zz))
            else: zz = 3.56 if z == 5.55 else max(-8.72, min(z, 2.55)); q.append((W(zz)-.07, H, zz))
        q += [(x, lo(z) if kind == 'foot' else H-.05 if kind == 'head' else H, z+(.07 if kind == 'roof' else 0)) for x, z in m]
        return q+[(-x, y, z) for x, y, z in reversed(q) if x > 1e-6]
    b.loft([ring('foot'), ring('head'), ring('roof')], 'grey')
    b.lathe([(0, -.05), (5.6*K+.02*(3-guns), -.05), (5.6*K+.02*(3-guns), .1), (0, .1)], ax='y', seg=64, mat='grey')
    n = math.atan2(5.55-3.62, H-.05-.06); f = lambda t: (lerp(.06, H-.05, t), lerp(5.55, 3.62, t))                                      # up her sloping face
    # rolled angles along her edges, the butt straps of her side plates, her roof's seams
    r = ring('head'); b.tube(r, .03, 5, 'grey', closed=True); b.tube([(x*1.002, y+.04, z) for x, y, z in ring('foot')], .04, 5, 'grey', closed=True)
    for q in (-1, 1):
        b.tube([(q*W(5.55), .06, 5.55), (q*W(3.62), H-.05, 3.62)], .035, 5, 'grey')
        for z in (1.1, -2.9, -5.9): b.beam((q*(W(z)+.004), lo(z)+.05, z), (q*(W(z)+.004), H-.08, z), .02, .2, 'grey')
        # her rangefinder's hood out of her side, tapering to its window
        z0, z1 = -8.35, -5.95; w = W(-7.1); a = [(z0, H+.06), (z1, H+.06), (z1, H-1.15), (z1-.35, H-1.42), (z0+.35, H-1.42), (z0, H-1.15)]
        o = [[(q*(w-.25), y, z) for z, y in a], [(q*(w+.55), y, z) for z, y in a], [(q*(w+1.95), lerp(H-.62, y, .82), lerp(-7.15, z, .8)) for z, y in a], [(q*(w+2.0), lerp(H-.62, y, .76), lerp(-7.15, z, .74)) for z, y in a]]
        b.loft(o if q > 0 else [r_[::-1] for r_ in o], 'grey'); b.cube(.03, .5, 1.05, q*(w+2.005), H-.62, -7.15, 'dark'); b.box(.6, .42, .05, q*(w+1.35), H-.55, -6.08, .02, 'glass')
        # the layer's and trainer's sights under hoods in her sides, forward
        for z, y in ((2.0, 1.75), (.75, 1.75)):
            with b.at(T(q*W(z), y, z) @ RY(q*(pi/2+.24))): b.box(.72, .52, .3, 0, 0, .1, .06, 'grey'); b.cube(.4, .2, .03, 0, 0, .262, 'glass'); b.cube(.84, .05, .36, 0, .29, .14, 'grey')
        # rungs, grab rails, a net basket and a float hung on her side
        for z in (-4.4, 3.1):
            for k in range(8): y = .35+.34*k; b.tube([(q*(W(z)-.02), y, z-.19), (q*(W(z)+.14), y, z-.19), (q*(W(z)+.14), y, z+.19), (q*(W(z)-.02), y, z+.19)], .016, 4, 'rail')
        for y in (1.05, 2.25): b.tube([(q*W(-.3), y, -.3), (q*(W(-.4)+.1), y, -.4), (q*(W(-3.6)+.1), y, -3.6), (q*W(-3.7), y, -3.7)], .017, 5, 'rail')
        b.push(T(q*(W(-1.6)+.33), 1.5, -1.9) @ RZ(-q*pi/2) @ RY(0)); raft_flat(b, 0, 0, 0, 1.55, 2.9, .2); b.pop()
        for z in (-1.0, -2.8): b.beam((q*W(z), .78, z), (q*(W(z)+.56), .78, z), .07, .09, 'grey'); b.beam((q*(W(z)+.54), .75, z), (q*(W(z)+.54), 1.05, z), .05, .07, 'grey')
        for z in (1.9, -5.4): b.lathe([(.16, 0), (.16, .06), (.06, .1), (.06, .22), (0, .23)], q*(W(z)-.7), H, z, 'y', 12, 'grey')
        for z in (-9.2,): b.push(T(q*3.2*K, 1.45, -9.32) @ RY(pi+q*.2)); b.box(.95, .7, .2, 0, 0, .08, .03, 'grey'); [b.cube(.82, .03, .03, 0, -.24+.12*k, .19, 'dark') for k in range(5)]; b.pop()
    b.push(T(0, .72, -9.93) @ RY(pi)); b.door(.9, -.0, -.08, 'z+', .72, 1.5); b.pop()
    # her roof: straps, hatches with their hinges, the captain's and the gun crews' periscopes under hoods, a ventilator each side
    for z in (1.3, -1.6, -4.5): b.box(2*W(z)-.35, .035, .22, 0, H+.004, z, .01, 'grey')
    for x in (-3.1*K, 3.1*K): b.box(.2, .035, 9.4, x*.52, H+.013, -3.4, .01, 'grey')
    for x, z in ((2.9*K, -3.1), (-2.9*K, -3.1))+(() if tub_ else ((0, -6.3),)): b.box(.95, .12, .95, x, H+.06, z, .04, 'grey'); b.cyl(.03, .7, x, H+.12, z-.5, 'x', 8, .006, 'dark'); b.handwheel(.15, x, H+.2, z, ax='y', mat='dark', knob=False)
    for x, z in ((4.1*K, .4), (-4.1*K, .4))+(((1.55, .9), (-1.55, .9)) if guns == 3 else ((0, .9),))+((3.6*K, -7.6), (-3.6*K, -7.6)): b.lathe([(.22, 0), (.22, .2), (.17, .26), (.17, .5), (.14, .55), (0, .56)], x, H, z, 'y', 16, 'grey'); b.cube(.2, .13, .03, x, H+.42, z+.165, 'glass')
    for x in (-4.0*K, 4.0*K): b.lathe([(.26, 0), (.26, .34), (.42, .38), (.42, .58), (.3, .66), (0, .68)], x, H, -4.2, 'y', 20, 'grey')
    rl = [(q*(W(z)-.14), H, z) for q, zz in ((1, (2.2, -.1, -2.9, -5.6)), (-1, (-5.6, -2.9, -.1, 2.2))) for z in zz]; b.rail(rl[:4], .8, 2, 1.6); b.rail(rl[4:], .8, 2, 1.6)
    # her gun ports: a frame on the sloping face, the canvas round the slide bellied out to it
    s = -n
    for x in GX:
        y, z = f(.5)
        with b.at(T(x, y, z) @ RX(s)):
            for q in (-1, 1): b.beam((q*.98, -1.34, .03), (q*.98, 1.34, .03), .11, .1, 'grey')
            for e in (-1.34, 1.34): b.beam((-1.03, e, .03), (1.03, e, .03), .11, .1, 'grey')
        rows = []; k = 20
        for t, rr, zz in ((0, None, 0), (.3, .5, .42), (.62, .8, .62), (.85, .95, .66), (1, 1, .6)):
            R = []
            for i in range(k):
                a = 2*pi*i/k+pi/4; c, d = math.cos(a), math.sin(a); u = 1/max(abs(c), abs(d)); sx, sy = c*u*.93, d*u*1.28; Y, Z_ = y+sy*math.cos(n), z-sy*math.sin(n)
                if rr is None: R.append((x+sx, Y, Z_+.02))
                else: cx, cy = c*.66, d*.66; w = rr; pucker = 1+.035*math.cos(5*a)*(1-abs(2*t-1)); R.append((x+lerp(sx, cx, w)*pucker, lerp(Y, ty+cy, w)*1.0, lerp(Z_, 5.55, w)+zz*.75))
            rows.append(R)
        b.loft([r_ for r_ in rows], 'dark', caps=False); b.lathe([(.68, 0), (.68, .1), (.6, .1)], x, ty, 5.98, 'z', 20, 'grey')
        # the slide's sleeve, two hoops, the long chase, the lip of the muzzle
        g.lathe([(0, 2.2), (.6, 2.2), (.61, 6.35), (.585, 6.5), (.525, 6.56), (.52, 8.1), (.5, 8.2), (.495, 8.55), (.39, 11.5), (.345, 14.6), (.305, L-.45), (.325, L-.3), (.325, L-.05), (.3, L), (.212, L), (.205, L-.35), (.2, L-1.3), (0, L-1.3)], x, ty, tz-tz, 'z', 28, 'grey')
        for z_ in (6.45, 8.15, 11.5): g.ring((.6 if z_ < 7 else .515 if z_ < 9 else .395), .025, x, ty, z_, 'z', 28, 5, 'grey')
    return ty, tz


def turret16q(b, g, L=18.35):
    """The same with a quadruple Bofors' tub on the after end of her roof."""
    t = turret16(b, g, L, tub_=True); H, z, r = 2.99, -7.45, 2.72; v = H+.42
    q = [(r*math.cos(a), z+r*math.sin(a)) for a in [pi*i/14 for i in range(15)]]; o = [(2.72, -9.3), (2.72, z)]+q[1:-1]+[(-2.72, z), (-2.72, -9.3), (-1.9, -10.1), (1.9, -10.1)]; o = o[::-1] if False else o
    b.prism(o, H-.02, v, 'grey', top=False); b.prism(o, v-.001, v+.002, 'deck', bottom=False); shield(b, o, H+.3, v+1.5, closed=True, every=1.3); b.lathe([(1.2, 0), (1.2, .3), (1.12, .35), (0, .35)], 0, v, z, 'y', 32, 'grey')
    b.lathe([(.62, 0), (.62, 1.02), (.7, 1.06), (.7, 1.14), (0, 1.14)], 0, H, -3.2, 'y', 26, 'grey'); mk51(b, 0, H+1.14, -3.2)
    return t


def turret16f(b, g):
    """The same with a rangefinder of twelve feet on the after end of her roof, as the Montana's third has."""
    t = turret16(b, g, tub_=True); rangefinder(b, 0, 2.99, -7.3, 3.8, pi, .55); lines_on(b, [(-2.6, -8.9), (-2.6, -5.9)], 3.0, h=.9, wires=2, every=1.5); lines_on(b, [(2.6, -5.9), (2.6, -8.9)], 3.0, h=.9, wires=2, every=1.5); return t


def turret16t(b, g):
    """Two of the same guns in a narrower house."""
    return turret16(b, g, 18.35, False, 2)


def turret12(b, g):
    """The large cruisers' triple twelve-inch: a low eight-sided house, its face laid well back, its rear rounded, the rangefinder's hoods right aft."""
    ty, tz, H = 1.38, 1.3, 2.72; GX = (-2.23, 0, 2.23); W = table([(-6.9, 3.62), (-6.2, 3.78), (0, 4.57), (4.9, 3.56)]); FZ, HZ = 4.9, 2.86
    lo = lambda z: lerp(.5, .06, min(1, max(0, (z+6.9)/2.4))); zs = [FZ, 2.3, 0, -2.4, -4.5, -5.6, -6.9]; m = [(2.5, -7.35), (1.25, -7.62), (0, -7.7)]
    def ring(kind):
        q = []
        for z in zs:
            if kind == 'foot': q.append((W(z), lo(z), z))
            elif kind == 'head': zz = HZ if z == FZ else min(z, 2.1); q.append((W(zz), H-.05, zz))
            else: zz = HZ-.06 if z == FZ else max(-6.83, min(z, 2.05)); q.append((W(zz)-.06, H, zz))
        q += [(x, lo(z) if kind == 'foot' else H-.05 if kind == 'head' else H, z+(.06 if kind == 'roof' else 0)) for x, z in m]
        return q+[(-x, y, z) for x, y, z in reversed(q) if x > 1e-6]
    b.loft([ring('foot'), ring('head'), ring('roof')], 'grey'); b.lathe([(0, -.05), (4.42, -.05), (4.42, .1), (0, .1)], ax='y', seg=60, mat='grey')
    n = math.atan2(FZ-HZ, H-.05-.06); f = lambda t: (lerp(.06, H-.05, t), lerp(FZ, HZ, t))
    b.tube(ring('head'), .028, 5, 'grey', closed=True); b.tube([(x*1.002, y+.04, z) for x, y, z in ring('foot')], .036, 5, 'grey', closed=True)
    for q in (-1, 1):
        b.tube([(q*W(FZ), .06, FZ), (q*W(HZ), H-.05, HZ)], .032, 5, 'grey')
        for z in (.9, -2.4, -4.5): b.beam((q*(W(z)+.004), lo(z)+.05, z), (q*(W(z)+.004), H-.08, z), .018, .17, 'grey')
        z0, z1 = -6.75, -4.85; w = W(-5.8); a = [(z0, H+.05), (z1, H+.05), (z1, H-.98), (z1-.3, H-1.2), (z0+.3, H-1.2), (z0, H-.98)]
        o = [[(q*(w-.22), y, z) for z, y in a], [(q*(w+.45), y, z) for z, y in a], [(q*(w+1.86), lerp(H-.52, y, .84), lerp(-5.8, z, .82)) for z, y in a], [(q*(w+1.92), lerp(H-.52, y, .78), lerp(-5.8, z, .76)) for z, y in a]]
        b.loft(o if q > 0 else [r_[::-1] for r_ in o], 'grey'); b.cube(.03, .42, .86, q*(w+1.925), H-.52, -5.8, 'dark'); b.box(.52, .36, .05, q*(w+1.2), H-.46, -4.93, .02, 'glass')
        for z in (1.7, .6):
            with b.at(T(q*W(z), 1.62, z) @ RY(q*(pi/2+.2))): b.box(.62, .46, .28, 0, 0, .09, .05, 'grey'); b.cube(.36, .18, .03, 0, 0, .235, 'glass'); b.cube(.72, .045, .32, 0, .255, .12, 'grey')
        for z in (-3.5, 2.75):
            for k in range(7): y = .33+.34*k; b.tube([(q*(W(z)-.02), y, z-.18), (q*(W(z)+.13), y, z-.18), (q*(W(z)+.13), y, z+.18), (q*(W(z)-.02), y, z+.18)], .015, 4, 'rail')
        for y in (.95, 2.05): b.tube([(q*W(-.2), y, -.2), (q*(W(-.3)+.09), y, -.3), (q*(W(-2.9)+.09), y, -2.9), (q*W(-3.0), y, -3.0)], .016, 5, 'rail')
        b.push(T(q*(W(-1.4)+.3), 1.42, -1.5) @ RZ(-q*pi/2)); raft_flat(b, 0, 0, 0, 1.4, 2.4, .18); b.pop()
        for z in (-.8, -2.2): b.beam((q*W(z), .74, z), (q*(W(z)+.5), .74, z), .06, .08, 'grey'); b.beam((q*(W(z)+.49), .71, z), (q*(W(z)+.49), 1.0, z), .05, .06, 'grey')
        for z in (1.5, -4.2): b.lathe([(.15, 0), (.15, .05), (.055, .09), (.055, .2), (0, .21)], q*(W(z)-.55), H, z, 'y', 12, 'grey')
        b.push(T(q*2.0, 1.5, -7.46) @ RY(pi-q*.21)); b.box(.8, .56, .18, 0, 0, .06, .03, 'grey'); [b.cube(.7, .03, .03, 0, -.2+.1*k, .16, 'dark') for k in range(5)]; b.pop()
        b.push(T(q*.62, .62, -7.68) @ RY(pi-q*.05)); b.door(0, 0, 0, 'z+', .62, 1.4); b.pop()
        # the after ends of her roof's rails, the ventilators, the crews' periscopes under hoods
        b.lathe([(.24, 0), (.24, .3), (.38, .34), (.38, .52), (.27, .6), (0, .62)], q*2.7, H, -3.4, 'y', 20, 'grey'); b.box(.85, .11, .85, q*1.9, H+.055, -2.0, .04, 'grey'); b.cyl(.028, .6, q*1.9, H+.11, -2.44, 'x', 8, .006, 'dark'); b.handwheel(.14, q*1.9, H+.19, -2.0, ax='y', mat='dark', knob=False)
        for x, z in ((3.1, .3), (1.12, .8), (2.7, -6.2)): b.lathe([(.2, 0), (.2, .18), (.155, .24), (.155, .46), (.13, .5), (0, .51)], q*x, H, z, 'y', 16, 'grey'); b.cube(.18, .12, .03, q*x, H+.38, z+.15, 'glass')
        b.box(.18, .03, 7.2, q*1.15, H+.012, -2.6, .01, 'grey')
    for z in (1.0, -1.2, -3.4): b.box(2*W(z)-.3, .03, .2, 0, H+.004, z, .01, 'grey')
    b.box(1.1, .1, .8, 0, H+.05, -4.7, .03, 'grey'); b.cyl(.028, .8, 0, H+.1, -5.12, 'x', 8, .006, 'dark')
    rl = [(q*(W(z)-.12), H, z) for q, zz in ((1, (1.8, -.1, -2.4, -4.5)), (-1, (-4.5, -2.4, -.1, 1.8))) for z in zz]; b.rail(rl[:4], .8, 2, 1.5); b.rail(rl[4:], .8, 2, 1.5)
    s = -n; fz = 4.55                                                               # each gun's port in a frame on her face, the canvas round its slide
    for x in GX:
        y, z = f(.5)
        with b.at(T(x, y, z) @ RX(s)):
            for q in (-1, 1): b.beam((q*.76, -1.28, .03), (q*.76, 1.28, .03), .09, .09, 'grey')
            for e in (-1.28, 1.28): b.beam((-.8, e, .03), (.8, e, .03), .09, .09, 'grey')
        rows = []; k = 20
        for t, rr, zz in ((0, None, 0), (.3, .5, .36), (.62, .8, .54), (.85, .95, .57), (1, 1, .5)):
            R = []
            for i in range(k):
                a = 2*pi*i/k+pi/4; c, d = math.cos(a), math.sin(a); u = 1/max(abs(c), abs(d)); sx, sy = c*u*.725, d*u*1.262; Y, Z_ = y+sy*math.cos(n), z-sy*math.sin(n)
                if rr is None: R.append((x+sx, Y, Z_+.02))
                else: pucker = 1+.035*math.cos(5*a)*(1-abs(2*t-1)); R.append((x+lerp(sx, c*.52, rr)*pucker, lerp(Y, ty+d*.52, rr), lerp(Z_, fz, rr)+zz*.75))
            rows.append(R)
        b.loft(rows, 'dark', caps=False); b.lathe([(.54, 0), (.54, .09), (.47, .09)], x, ty, fz+.35, 'z', 20, 'grey')
        L = 14.0; g.lathe([(0, 1.7), (.47, 1.7), (.475, 5.05), (.455, 5.18), (.41, 5.23), (.405, 6.4), (.39, 6.5), (.38, 6.8), (.3, 9.2), (.262, 11.5), (.235, L-.36), (.25, L-.24), (.25, L-.04), (.23, L), (.16, L), (.155, L-.3), (.15, L-1.0), (0, L-1.0)], x, ty, 0, 'z', 26, 'grey')
        for z_, r_ in ((5.12, .468), (6.45, .4), (9.2, .305)): g.ring(r_, .02, x, ty, z_, 'z', 26, 5, 'grey')
    return ty, tz


def twin76(b, g):
    """The twin three-inch of fifty calibres in its weather shield: a rounded house on a low ring, laid-back face, the loaders' rows of shells along each side."""
    ty, tz = 1.42, .1; W, H = 1.72, 2.36; GX = (-.42, .42)
    b.lathe([(0, 0), (1.62, 0), (1.62, .08), (1.5, .12), (1.5, .26), (0, .26)], ax='y', seg=40, mat='grey'); b.bolts(24, 1.56, 0, .08, 0, r=.022)
    fz = lambda y: 1.78 if y < .95 else 1.78-(y-.95)*.62
    def ring(o, y):
        half = [(W-.42-o, fz(y)-o*.5), (W-.12-o, fz(y)-.14-o*.5), (W-o, fz(y)-.46), (W-o, -1.0), (W-.12-o, -1.45), (W-.5-o, -1.78+o*.5), (W-1.1-o*.6, -1.9+o)]
        return [(x, y, z) for x, z in half+[(-x, z) for x, z in reversed(half)]]
    b.loft([ring(.07, .2), ring(0, .25), ring(0, .95), ring(0, H-.22), ring(.05, H-.08), ring(.2, H), ring(.75, H+.03)], 'grey'); b.tube([(x*1.003, .28, z) for x, _, z in ring(0, .28)], .026, 5, 'grey', closed=True)
    s = math.atan(.62)
    for x in GX:                                                                     # the slot each barrel lifts through, in its frame
        for q in (-1, 1): b.beam((x+q*.2, 1.0, fz(1.0)+.02), (x+q*.2, H-.06, fz(H-.06)+.02), .05, .06, 'grey')
        with b.at(T(x, (1.0+H-.06)/2, fz((1.0+H-.06)/2)+.012) @ RX(-s)): b.cube(.34, (H-1.06)/math.cos(s), .02, 0, 0, 0, 'dark')
        g.box(.24, .3, .9, x, ty, tz+1.0, .04, 'grey'); g.lathe([(0, 1.0), (.135, 1.0), (.135, 1.7), (.105, 1.78), (.085, 2.7), (.066, 4.02), (.082, 4.1), (.082, 4.3), (.074, 4.33), (.041, 4.33), (.04, 3.6), (0, 3.6)], x, ty, tz, 'z', 16, 'gun')
    for q in (-1, 1):
        b.push(T(q*W, .3, -.35) @ RY(q*pi/2)); b.door(0, 0, 0, 'z+', .6, 1.4); b.pop()
        for k in range(6): y = .42+.3*k; b.tube([(q*(W-.02), y, .55), (q*(W+.11), y, .55), (q*(W+.11), y, .86), (q*(W-.02), y, .86)], .013, 4, 'rail')
        b.push(T(q*1.05, 1.52, fz(1.52)) @ RX(-s)); b.box(.34, .3, .2, 0, 0, .05, .03, 'grey'); b.cube(.22, .13, .02, 0, 0, .16, 'glass'); b.pop(); b.lathe([(.13, 0), (.13, .15), (.2, .17), (.2, .28), (0, .3)], q*.95, H, -.95, 'y', 14, 'grey'); b.box(.5, .07, .55, q*.8, H+.05, -.1, .02, 'grey'); b.beam((q*W*.96, .26, -.9), (q*(W+.22), .26, -.9), .05, .06, 'grey')
        b.box(.5, .3, .12, q*.75, 1.4, -1.86, .02, 'grey', RY(q*-.12)); [b.cube(.42, .02, .03, q*.75, 1.3+.07*k, -1.93, 'dark') for k in range(4)]
    b.lathe([(.3, 0), (.3, .22), (.26, .26), (0, .28)], 0, H, -.75, 'y', 18, 'grey'); b.cube(.14, .08, .02, 0, H+.16, -.44, 'glass')
    return ty, tz


def five54t(b, g):
    """The twin five-inch of fifty-four calibres meant for the Montanas: the enclosed mount's house, longer, heavier barrels."""
    return us.five38t(b, g, [(0, .9), (.225, .9), (.225, 1.75), (.2, 1.84), (.182, 3.0), (.165, 3.1), (.128, 5.7), (.142, 5.82), (.142, 5.98), (.13, 6.02), (.068, 6.02), (.064, 5.98), (.0635, 5.1), (0, 5.1)])


us.KINDS.update({'t406c3': (turret16, 3), 't406c3q': (turret16q, 3), 't406c3f': (turret16f, 3), 's54t': (five54t, 2), 't406c2': (turret16t, 2), 'dp76t': (twin76, 2), 't305c3': (turret12, 3)})
KINDS = us.KINDS


# ---- the main battery's director ------------------------------------------------------------------------
def mk38(p, x, y, z, fd=1):
    """The heavy guns' director head on its tower: an armoured house, a rangefinder of twenty-six feet through it, the Mk 8's bank of rods over its roof."""
    with p.at(T(x, y, z) @ RY(0 if fd > 0 else pi)):
        p.lathe([(1.5, -.06), (1.56, 0), (1.56, .14), (1.42, .18), (0, .18)], ax='y', seg=44, mat='grey'); p.bolts(24, 1.5, 0, .1, 0, r=.026)
        A = [(1.0, 1.75), (1.55, 1.2), (1.62, .3), (1.62, -1.1), (1.25, -1.6), (.45, -1.75)]; o = A+[(-a, c) for a, c in reversed(A)]
        p.loft([[(a, .18, c) for a, c in o], [(a, 1.42, c) for a, c in o], [(a*.9, 1.74, c*.88) for a, c in o]], 'grey'); p.tube([(a, 1.42, c) for a, c in o], .03, 5, 'grey', closed=True); p.tube([(a, .22, c) for a, c in o], .035, 5, 'grey', closed=True)
        for q in (-1, 1):
            p.lathe([(.55, 0), (.55, .22), (.4, .3), (.34, .36), (.32, 1.9), (.3, 2.62), (.37, 2.66), (.37, 3.05), (.31, 3.1), (0, 3.1)], q*1.45, .84, -.05, 'x' if q > 0 else '-x', 24, 'grey'); p.cube(.26, .2, .04, q*4.33, .84, .3, 'glass'); p.cube(.34, .28, .03, q*4.33, .84, .285, 'grey')
            p.beam((q*1.6, .3, .1), (q*2.5, .62, .02), .07, .1, 'grey')
            p.push(T(q*.6, .98, 1.55)); p.box(.5, .3, .4, 0, 0, .06, .03, 'grey'); p.cube(.34, .16, .02, 0, 0, .27, 'glass'); p.cube(.58, .04, .5, 0, .17, .08, 'grey'); p.pop()
            p.push(T(q*1.62, .26, -.5) @ RY(q*pi/2)); p.plate(rrect(-.28, 0, .28, 1.05, .08, 3), .05, m=T(0, 0, .012), c=.01, mat='grey'); p.pop()
            p.beam((q*.75, 1.7, -.45), (q*.6, 2.3, -.12), .09, .12, 'grey'); p.beam((q*.75, 1.7, .5), (q*.6, 2.3, .05), .07, .09, 'grey')
        p.box(.6, .1, .6, -.75, 1.76, -.95, .03, 'grey'); p.lathe([(.26, 1.7), (.26, 2.02), (.22, 2.06), (0, 2.08)], .72, 0, -.95, 'y', 18, 'grey')
        with p.at(T(0, 2.72, .1)):
            p.box(3.2, 1.0, .36, 0, 0, -.2, .04, 'grey'); [p.beam((lerp(-1.5, 1.5, i/6), -.5, -.42), (lerp(-1.5, 1.5, i/6), .5, -.42), .05, .06, 'grey') for i in range(7)]; p.cyl(.1, 1.9, 0, -.42, -.2, 'x', 12, .01, 'grey')
            for j in (-1, 0, 1):
                for i in range(14): X = lerp(-1.46, 1.46, i/13); p.lathe([(.05, 0), (.045, .3), (.03, .62), (0, .64)], X, j*.3, -.02, 'z', 7, 'dark')


# ---- funnels ------------------------------------------------------------------------------------------------
def tear(z0, z1, w, n=16, m=.56, a=1.0):
    """The port half of a funnel casing's plan, pointed aft at z0, round forward at z1: (x, z) from its aft end."""
    zm = lerp(z0, z1, m); q = [(0.0 if i == 0 else w*math.sin(pi/2*i/n)**a, lerp(z0, zm, i/n)) for i in range(n)]
    return q+[(w*math.cos(pi/2*i/n) if i < n else 0.0, lerp(zm, z1, math.sin(pi/2*i/n))) for i in range(n+1)]


def smoke_cap(p, z0, z1, w, y0, lid, zt, mouth, hw, hl):
    """The hood over the uptakes: her sides carried up to a lid that rises forward from
    `lid[0]` at z0 to `lid[1]` at zt and is rounded over down to y0 at z1; the pipe's oval
    mouth stands in the lid at `mouth` (z), `hw` by `hl`."""
    pl = tear(z0, z1, w, 14, .5, .8); W = lambda z: next((lerp(a[0], b[0], (z-a[1])/max(1e-9, b[1]-a[1])) for a, b in zip(pl, pl[1:]) if a[1] <= z <= b[1]), 0.0)
    top = lambda z: lerp(lid[0], lid[1], (z-z0)/(zt-z0)) if z <= zt else y0+(lid[1]-y0)*math.sqrt(max(0, 1-((z-zt)/(z1-zt))**2.2))
    S = [z0+(z1-z0)*t for t in (.004, .03, .08, .15, .24, .34, .44, .54)]; S = [z for z in S if z < zt-.1]+[zt]+[lerp(zt, z1, math.sin(pi/2*i/9)) for i in range(1, 9)]+[lerp(zt, z1, .998)]
    R = []
    for z in S:
        h, x = top(z), max(.03, W(z)); r = min(.42, x*.6, max(.02, (h-y0)*.5)); a = [(x-r+r*math.cos(t), h-r+r*math.sin(t)) for t in [pi/2*i/5 for i in range(6)]]; half = [(x, y0)]+a
        R.append([(u, v, z) for u, v in half]+[(-u, v, z) for u, v in reversed(half)])
    p.loft(R, 'grey')
    for i in range(1, len(R)-1, 2): p.tube(R[i], .016, 4, 'grey')
    k = math.atan2(lid[1]-lid[0], zt-z0); n = 40; o = oval(hw, hl, n, .3)
    with p.at(T(0, top(mouth), mouth) @ RX(-k)):
        ring = lambda s, v: [(u*s, v, q*(1+(s-1)*hw/hl)) for u, q in o]
        p.loft([ring(1.1, -.12), ring(1.1, .02), ring(1.04, .06), ring(1.04, .34), ring(1.07, .36), ring(1.07, .44), ring(1.0, .44), ring(1.0, .2), ring(.99, .12)], 'grey', caps=False); p.add(ring(.995, .13), [tuple(range(n))[::-1]], 'black')
        for t in (-.62, -.31, 0, .31, .62): x = hw*math.sqrt(max(0, 1-t*t))*.99; p.beam((-x, .3, hl*t), (x, .3, hl*t), .05, .16, 'dark')
        p.beam((0, .3, -hl*.98), (0, .3, hl*.98), .05, .18, 'dark')
    return top


def tower(p, rings, mat='grey', n=40):
    """A round tower lofted through (y, radius, z) rings."""
    p.loft([[(r*math.cos(2*pi*i/n), y, z+r*math.sin(2*pi*i/n)) for i in range(n)] for y, r, z in rings], mat)


# ---- walls and what is on them, the seats of her guns ------------------------------------------------------
RING, PED = .38, .35                                                               # the ring under a five-inch, the pedestal under a quad


def side(o, sg): return o if sg > 0 else [(-x, z) for x, z in reversed(o)]


def rr_(Z, w0, w1, f0, f1, r=1.6, n=4):
    """A rounded box on her port side: feet off, frames aft and forward, its corners' radius in feet."""
    c = [((w1-r, f0-r/4), -pi/2), ((w1-r, f1+r/4), 0), ((w0+r, f1+r/4), pi/2), ((w0+r, f0-r/4), pi)]; return [((x+r*math.cos(a+pi/2*i/n))*FT, Z(f-r/4*math.sin(a+pi/2*i/n))) for (x, f), a in c for i in range(n+1)]


def dress(p, o, v, sg=(1, -1), every=2.55, r=.17, door=(), sill=None, skip=(), least=1.5, off=.5):
    """Scuttles along a deckhouse's port wall `o` (aft to forward), and on the other side; `door`:
    (wall, share of the way) of its doors. A wall in `skip` is left plain."""
    for i, (a, b) in enumerate(zip(o, o[1:])):
        l = math.dist(a, b); D_ = [t for k, t in door if k == i]
        if D_: doors(p, a, b, sill, D_, .72, 1.62, sg)
        if i in skip or l < least: continue
        n = max(1, round(l/every)); ts = [(k+off)/n for k in range(n)]; ts = [t for t in ts if all(abs(t-d)*l > .75 for d in D_)]; ports(p, a, b, v, ts, r, sg)


def ring_(p, x, v, z, r=2.32, h=RING): p.lathe([(r, -.02), (r, h-.1), (r-.1, h-.02), (r-.1, h), (0, h)], x, v, z, 'y', 48, 'grey')


def seat4(p, x, v, z): p.lathe([(1.25, 0), (1.25, PED-.04), (1.17, PED+.04), (0, PED+.04)], x, v+.01, z, 'y', 32, 'grey')


def light_shield(F, pts, v, h=1.16, closed=False):
    """A light guns' screen standing on a deck (v a height, or how it lies)."""
    up = (lambda a, b: v(a, b)+h) if callable(v) else v+h; lo = (lambda a, b: v(a, b)-.03) if callable(v) else v-.02; F.wall(pts, lo, up, .035, closed=closed); F.tube([(a, up(a, b) if callable(up) else up, b) for a, b in pts], .045, 6, 'grey', closed=closed); e = pts+[pts[0]] if closed else pts
    for (ax, az), (bx, bz) in zip(e, e[1:]):
        l = math.hypot(bx-ax, bz-az); n = int(l/1.5+.4); nx, nz = (bz-az)/max(l, 1e-6), -(bx-ax)/max(l, 1e-6)
        for k in range(n): t = (k+.5)/n; x, z = lerp(ax, bx, t)-nx*.075, lerp(az, bz, t)-nz*.075; b = v(x, z) if callable(v) else v; F.beam((x, b, z), (x, b+h-.05, z), .045, .1, 'grey')


def skirt(p, half, v, d):
    """The lip of the plate her uptakes come up through, a rail round it."""
    o = mirror([(x*1.06, z) for x, z in half]); p.tube([(x, v, z) for x, z in o], .06, 6, 'grey', closed=True)


def five_drill(p, x, v, z):
    """The gunners' loading drill machine: a breech's dummy on a stand."""
    p.box(1.5, .1, 2.2, x, v+.05, z, .02, 'grey'); [p.side([(z-.5, v+.1), (z+.5, v+.1), (z+.25, v+1.0), (z-.25, v+1.0)], .08, x+q*.45, mat='grey') for q in (-1, 1)]; p.box(.6, .6, 1.5, x, v+1.15, z, .05, 'grey'); p.cyl(.16, 1.1, x, v+1.2, z+1.2, 'z', 14, .02, 'dark'); p.box(.4, .1, .8, x+.6, v+.9, z-.3, .02, 'grey')


def seat76(p, x, v, z): p.lathe([(1.66, 0), (1.66, .1), (1.6, .14), (0, .14)], x, v+.01, z, 'y', 36, 'grey')


def deck_quad(A, x, z, v, R, gap, base, n=11, h=1.55, seat=seat4):
    """A quad's tub standing on her deck: v its floor, `base` where its plating starts, `gap` (the bearing its entrance looks, how wide)."""
    sg = 1 if x > 0 else -1; a, d = gap; a *= sg; a0, a1 = a+d/2, a+2*pi-d/2
    A.lathe([(R-.02, base-v), (R-.02, 0), (R-.05, .05), (0, .05)], x, v, z, 'y', 44, 'grey'); A.lathe([(R-.06, .054), (0, .054)], x, v, z, 'y', 44, 'deck'); shield(A, ring_of(x, z, R, a0, a1, 44), v-.02, v+.05+h, every=1.4); lockers(A, x, v+.05, z, R, n, a0+.1, a1-.1, .7, .62); seat(A, x, v+.04, z)


def wing_quad(A, x, z, v, R, gap, n=10, h=1.55, cone=0, seat=seat4):
    """A quad's tub on a deck's edge, standing out over it on its own plate; `cone`: how deep the plating corbels in under it."""
    sg = 1 if x > 0 else -1; a, d = gap; a *= sg; a0, a1 = a+d/2, a+2*pi-d/2
    deck_plate(A, ring_of(x, z, R, n=44), v+.02, .14); shield(A, ring_of(x, z, R, a0, a1, 40), v-.12, v+h, every=1.4); lockers(A, x, v+.02, z, R, n, a0+.1, a1-.1, .7, .62); seat(A, x, v+.02, z)
    if cone: A.lathe([(R*.36, -cone), (R*.36, -cone*.92), (R-.05, -.12)], x, v, z, 'y', 44, 'grey')


def oval_tower(C, zc, lv, slits, cap, e=.86, n=48, decks=()):
    """An armoured conning tower: `lv` its levels (height, half-breadth, half-length, metres), `slits` (floor, half-breadth, half-length) where its people look out, `cap` the height of its roof."""
    if decks: armour_dress(C, zc, lv, decks, e)
    se = lambda t: math.copysign(abs(t)**e, t); R = [[(w*se(math.cos(2*pi*i/n)), v, zc+l*se(math.sin(2*pi*i/n))) for i in range(n)] for v, w, l in lv]; C.loft(R, 'grey'); [C.tube([(a*1.003, b, c+(c-zc)*.003) for a, b, c in R[k]], .035, 5, 'grey', closed=True) for k in range(1, len(R)-1)]
    for v0, w, l in slits:
        for a in [D(18*k) for k in range(-6, 7)]:
            x, z = w*se(math.sin(a)), zc+l*se(math.cos(a)); C.push(T(x, v0+1.55, z) @ RY(math.atan2(math.sin(a)/w, math.cos(a)/l))); C.box(.62, .22, .1, 0, 0, .02, .02, 'grey'); C.cube(.5, .1, .03, 0, 0, .075, 'black'); C.pop()
    for x, z, h, r in ((0, .1, 1.5, .2), (1.3, .5, .95, .15), (-1.3, .5, .95, .15), (1.2, -.7, .7, .13), (-1.2, -.7, .7, .13)): C.lathe([(r*1.7, 0), (r*1.7, .06), (r, .12), (r, h-.3), (r*1.3, h-.26), (r*1.3, h), (0, h+.02)], x, cap, zc+z, 'y', 16, 'grey'); C.cube(r*1.3, .14, .03, x, cap+h-.13, zc+z+r*1.29, 'glass')
    C.box(.8, .1, .8, 0, cap+.05, zc-1.3, .03, 'grey')


def armour_dress(C, zc, lv, decks, e=.86, seams=(28, 76, 128, 180), rungs=(150,)):
    """What hangs on an armoured conning tower: the bolted straps over its plates' butts, grab rods round it over each of `decks`,
    a bank of pipes and rungs up its after side. `lv` its levels as `oval_tower` has them, half-breadths and lengths in metres."""
    se = lambda t: math.copysign(abs(t)**e, t)
    def at(v, a, o=0.0):
        i = next((k for k in range(len(lv)-1) if v <= lv[k+1][0]), len(lv)-2); (v0, w0, l0), (v1, w1, l1) = lv[i], lv[i+1]; t = (v-v0)/(v1-v0); w, l = lerp(w0, w1, t)+o, lerp(l0, l1, t)+o; return Vector((w*se(math.sin(a)), v, zc+l*se(math.cos(a))))
    top = lv[-3][0]; bot = lv[0][0]+.3; yaw = lambda v, a: (lambda d: math.atan2(-d.z, d.x))(at(v, a+.03)-at(v, a-.03))
    for q in (1, -1):
        for g in seams if q > 0 else seams[:-1]:
            a = D(g)*q; n = max(2, round((top-bot)/1.2)); C.tube([at(lerp(bot, top, i/n), a, .006) for i in range(n+1)], 1, mat='grey', sq=(.026, .2))
            for i in range(int((top-bot)/.42)):
                v = bot+.2+.42*i
                for u in (-.055, .055): C.push(T(*at(v, a, .018)) @ RY(yaw(v, a))); C.lathe([(.024, 0), (.02, .016), (0, .018)], u, 0, 0, 'z', 6, 'grey'); C.pop()
        for d in decks:
            for g0, g1 in ((34, 70), (82, 122)):
                k = 7; P_ = [at(d+1.08, D(lerp(g0, g1, i/k))*q, .09) for i in range(k+1)]; C.tube([at(d+1.08, D(g0)*q)]+P_+[at(d+1.08, D(g1)*q)], .017, 5, 'rail'); [C.rod(at(d+1.08, D(lerp(g0, g1, i/k))*q), P_[i], .011, 4, 'rail') for i in (2, 5)]
        for g in rungs:
            v = bot+.2
            while v < top-.2:
                C.push(T(*at(v, D(g)*q)) @ RY(yaw(v, D(g)*q))); C.tube([(-.2, 0, -.03), (-.2, 0, .11), (.2, 0, .11), (.2, 0, -.03)], .016, 4, 'rail'); C.pop(); v += .34
        n = max(2, round((top-bot)/1.2))
        for i, R in enumerate((.045, .03, .03)): C.tube([at(lerp(bot-.3, top, j/n), D(162+3.2*i)*q, R+.03) for j in range(n+1)], R, 6, 'grey')


def rangefinder(p, x, v, z, L=3.8, yaw=0.0, foot=.9):
    """A rangefinder of twelve feet on its pedestal, in its little armoured house."""
    with p.at(T(x, v, z) @ RY(yaw)):
        p.lathe([(.62, 0), (.62, .1), (.4, .2), (.4, foot-.1), (.75, foot), (0, foot)], ax='y', seg=28, mat='grey'); o = rrect(-.72, -.85, .72, .85, .22, 3); p.prism([(a, b) for a, b in o], foot, foot+1.15, 'grey'); p.tube([(a, foot+1.15, b) for a, b in o], .025, 5, 'grey', closed=True)
        for q in (-1, 1): p.lathe([(.26, 0), (.26, .1), (.19, .16), (.17, L/2-.95), (.22, L/2-.9), (.22, L/2-.72), (0, L/2-.7)], q*.7, foot+.62, .1, 'x' if q > 0 else '-x', 20, 'grey'); p.cube(.14, .12, .03, q*(L/2-.1), foot+.62, .3, 'glass'); p.box(.3, .2, .16, q*.36, foot+.75, .88, .03, 'grey'); p.cube(.2, .1, .02, q*.36, foot+.75, .97, 'glass')


# ---- what she would have carried by 1948 ----------------------------------------------------------------
def mk56(p, x, y, z, yaw=0.0):
    """The light guns' radar director: two men's cockpit on a turning post, a dish on its brow."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.62, 0), (.62, .1), (.46, .16), (.46, .7), (.66, .78), (.66, .86), (0, .86)], ax='y', seg=28, mat='grey'); o = rrect(-.72, -.78, .72, .62, .2, 3); p.prism(o, .86, 1.62, 'grey', top=False, bottom=False); p.tube([(a, 1.62, b) for a, b in o], .025, 5, 'grey', closed=True); p.prism(rrect(-.7, -.76, .7, .6, .19, 3), 1.0, 1.02, 'dark', bottom=False)
        for q in (-1, 1): p.box(.4, .08, .4, q*.34, 1.3, -.4, .02, 'canvas'); p.box(.4, .45, .07, q*.34, 1.55, -.62, .02, 'canvas'); p.beam((q*.5, 1.6, .5), (q*.2, 1.95, .62), .06, .08, 'grey')
        p.box(.5, .4, .42, 0, 1.92, .55, .04, 'grey'); d = lambda t: .16*t*t; p.loft([[(.62*t*math.cos(2*pi*i/24), 1.98+.62*t*math.sin(2*pi*i/24), .8+d(t)) for i in range(24)] for t in (.03, .4, .75, 1)], 'grey', caps=False); p.loft([[(.62*t*math.cos(-2*pi*i/24), 1.98+.62*t*math.sin(-2*pi*i/24), .79+d(t)) for i in range(24)] for t in (.03, .4, .75, 1)], 'grey', caps=False); p.ring(.62, .02, 0, 1.98, .96, 'z', 24, 5, 'grey'); p.cyl(.04, .42, 0, 1.98, 1.02, 'z', 10, .01, 'dark')


def radar_sps6(p, x, y, z, w=5.4, h=1.5, yaw=0.0):
    """The air search set of 1948: a long bowed reflector of slats on its turning post, its feed horn out before it."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.42, 0), (.42, .12), (.3, .2), (.26, .7), (.36, .76), (.36, .95), (0, .97)], ax='y', seg=22, mat='grey'); f = lambda t: .55*t*t
        for j in range(9): v = 1.1+h*j/8; r_ = 1 if 0 < j < 8 else .94; p.tube([(w/2*t*r_, v, f(t)-.12*(2*j/8-1)**2) for t in [lerp(-1, 1, i/14) for i in range(15)]], .028 if 0 < j < 8 else .04, 5, 'grey')
        for t in (-.94, -.6, -.25, .25, .6, .94): p.tube([(w/2*t, 1.1+h*j/6, f(t)-.05-.12*(2*j/6-1)**2) for j in range(7)], .035, 5, 'grey')
        p.beam((-w*.3, 1.35, -.1), (w*.3, 1.35, -.1), .1, .16, 'grey'); p.beam((0, .9, 0), (0, 1.1+h*.8, -.1), .18, .2, 'grey'); [p.rod((q*w*.3, 1.35, -.08), (0, 1.0, 0), .04, 6, 'grey') for q in (-1, 1)]
        p.beam((0, 1.0, .1), (0, 1.25, 1.55), .08, .12, 'grey'); p.box(.5, .24, .2, 0, 1.42, 1.62, .03, 'dark')


def radar_sps8(p, x, y, z, h=4.0, yaw=0.0):
    """The height finder: a tall nodding dish cut narrow, in its fork on a turning table."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.05, 0), (1.05, .14), (.9, .2), (.9, .5), (0, .52)], ax='y', seg=32, mat='grey'); [p.beam((q*.75, .5, -.2), (q*.75, 2.2, -.1), .14, .5, 'grey') for q in (-1, 1)]; p.cyl(.16, 1.7, 0, 2.2, -.1, 'x', 16, .02, 'grey')
        c = 2.2; f = lambda t: .75*t*t
        for sgn, o in ((1, 0), (-1, -.03)):
            R = [[(.62*u*math.sqrt(max(.04, 1-t*t*.8)), c+h/2*t, .05+f(t)+.1*u*u+o) for u in (-1, -.5, 0, .5, 1)[::sgn]] for t in [lerp(-1, 1, i/14) for i in range(15)]]; V = [q for r_ in R for q in r_]; p.add(V, [(i*5+k, i*5+k+1, (i+1)*5+k+1, (i+1)*5+k) for i in range(14) for k in range(4)], 'grey')
        for t in (-.7, -.35, 0, .35, .7): p.beam((-.55, c+h/2*t, f(t)-.02), (.55, c+h/2*t, f(t)-.02), .05, .1, 'grey')
        p.beam((0, c-1.2, -.1), (0, c+1.2, -.1), .16, .2, 'grey'); p.beam((0, c-.4, 0), (0, c-.1, 1.7), .08, .1, 'grey'); p.box(.24, .3, .3, 0, c, 1.75, .03, 'dark')
