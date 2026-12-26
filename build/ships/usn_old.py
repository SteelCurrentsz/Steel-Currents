"""Steel Currents: Naval Battles. The older American battleships' own fittings: the 14-inch
turrets of forty-five calibres, a triple and a twin, slab-sided under a crowned roof, off the
Navy's booklet of plans of the Nevada and her photographs of 1944; their tripods' round
control tops. Outer shapes for the game only: nothing in them works."""
from common import *
from usn_cruiser import *
import usn_cruiser as us


def turret14(b, g, guns=3, hood=False):
    """A gunhouse of upright plates, its face laid back 45 degrees, its roof crowned fore and aft."""
    ty, tz = .92, 1.1; W, H, C = 2.95, 2.08, 2.46; F0, F1, R = 4.66, 2.35, -7.62; GX = (-1.42, 0, 1.42) if guns == 3 else (-1.27, 1.27); L = 14.35
    side_ = [(F0, .05), (F0-.12, .42), (F1, H), (R+.12, H), (R, H-.1), (R, .05)]                               # her side, z and height, from the toe of her face
    roof = lambda x: H+(C-H)*max(0, 1-(abs(x)/W)**2.2)
    # sides, rear, face and roof as one skin across her
    X = [-W, -W*.82, -W*.55, -W*.27, 0, W*.27, W*.55, W*.82, W]; ring = []
    for x in X:
        k = roof(x)-H; ring.append([(x, .05, F0+.12*(1-(x/W)**2)), (x, .42, F0-.12+.1*(1-(x/W)**2)), (x, H+k-.03, F1+.02), (x, H+k, F1-.05), (x, H+k, -2.6), (x, H+k, R+.3), (x, H+k-.04, R+.03-.14*(1-(x/W)**2)), (x, .05, R-.18*(1-(x/W)**2))])
    b.loft(ring, 'grey'); b.lathe([(0, -.05), (4.55 if guns == 3 else 4.35, -.05), (4.55 if guns == 3 else 4.35, .06), (0, .06)], ax='y', seg=60, mat='grey')
    f = lambda t: (lerp(.42, H, t), lerp(F0-.12, F1, t)); n = math.atan2(F0-.12-F1, H-.42)
    # her armour's joints: angles along her edges, the bolted butt straps, her roof's seams with their bolts
    for q in (-1, 1):
        b.tube([(q*W, .08, F0), (q*W, .42, F0-.12), (q*W, H, F1), (q*W, H, R)], .035, 5, 'grey'); b.tube([(q*W, .07, F0), (q*W, .07, R)], .04, 5, 'grey'); b.tube([(q*W, .05, R), (q*W, H, R)], .035, 5, 'grey')
        for z in (1.6, -1.2, -4.2):
            b.beam((q*(W+.004), .12, z), (q*(W+.004), H-.06, z), .02, .2, 'grey')
            for k in range(6): b.lathe([(.022, 0), (.018, .014), (0, .016)], q*(W+.013), .3+.3*k, z-.06, 'x' if q > 0 else '-x', 6, 'grey'); b.lathe([(.022, 0), (.018, .014), (0, .016)], q*(W+.013), .3+.3*k, z+.06, 'x' if q > 0 else '-x', 6, 'grey')
        # the pointer's and trainer's sights under their hoods in her side, forward; rungs; storm rails
        for z in (1.0, .1):
            with b.at(T(q*W, 1.3, z) @ RY(q*pi/2)): b.box(.52, .42, .26, 0, 0, .1, .05, 'grey'); b.cube(.3, .15, .03, 0, 0, .235, 'glass'); b.cube(.62, .04, .3, 0, .235, .13, 'grey')
        for z in (-3.0, -6.6):
            for k in range(6): y = .3+.33*k; b.tube([(q*(W-.02), y, z-.19), (q*(W+.13), y, z-.19), (q*(W+.13), y, z+.19), (q*(W-.02), y, z+.19)], .015, 4, 'rail')
        for y in (.75, 1.55): b.tube([(q*W, y, -4.5), (q*(W+.09), y, -4.6), (q*(W+.09), y, -6.1), (q*W, y, -6.2)], .016, 5, 'rail')
        # two floats lashed on her side, a net basket under them
        for z in (-1.9,): b.push(T(q*(W+.28), 1.2, z) @ RZ(-q*pi/2)); raft_flat(b, 0, 0, 0, 1.3, 2.2, .17); b.pop(); [b.beam((q*W, .62, z+e), (q*(W+.46), .62, z+e), .06, .08, 'grey') for e in (-.7, .7)]; [b.beam((q*(W+.45), .6, z+e), (q*(W+.45), .86, z+e), .05, .05, 'grey') for e in (-.7, .7)]
        # her roof: hatches with their wheels, ventilators, periscopes under hoods, eyebolts, the floats laid flat
        r = roof(q*1.7); b.box(.8, .1, .8, q*1.7, r+.03, -.6, .03, 'grey'); b.handwheel(.13, q*1.7, r+.13, -.6, ax='y', mat='dark', knob=False); b.lathe([(.2, 0), (.2, .26), (.33, .3), (.33, .46), (.22, .54), (0, .56)], q*2.0, roof(q*2.0)-.05, -5.9, 'y', 18, 'grey')
        b.box(.3, .3, .42, q*.72, roof(q*.72)+.12, 1.3, .04, 'grey'); b.cube(.2, .12, .02, q*.72, roof(q*.72)+.15, 1.52, 'glass'); [b.lathe([(.05, 0), (.05, .03), (.02, .05), (.02, .12), (0, .13)], q*2.5, roof(q*2.5)-.02, z, 'y', 8, 'grey') for z in (1.6, -2.4, -6.9)]
        for z in (-2.35, -4.1): raft_flat(b, q*1.42, roof(q*1.42)+.13, z, 1.35, 2.1, .16)
        b.push(T(q*1.7, 1.0, R-.1) @ RY(pi)); b.box(.7, .5, .16, 0, 0, .06, .03, 'grey'); [b.cube(.6, .03, .03, 0, -.18+.09*k, .15, 'dark') for k in range(5)]; b.pop()
    b.push(T(0, .22, R-.16) @ RY(pi)); b.door(0, 0, 0, 'z+', .62, 1.4); b.pop()
    for z in (.9, -1.6, -5.1): b.tube([(x, roof(x)+.004, z) for x in X], 1, mat='grey', sq=(.16, .014))
    b.box(.9, .34, .9, 0, C+.14, -.9, .06, 'grey'); [b.cube(.5, .12, .02, 0, C+.19, -.9+e, 'glass') for e in (.46, -.46)]                    # the turret officer's hood
    pts = [(-W+.15, roof(W-.15), R+.35), (-W+.15, roof(W-.15), .4)]; [stanchions(b, [(q*(W-.14), roof(W-.14)-.02, z) for z in (R+.35, -.3)], h=.9, wires=2, every=1.6) for q in (-1, 1)]
    if hood:                                                                        # a rangefinder of twenty feet across her after end, its armoured hood, its ends out past her sides
        o = [(R-.62, .25), (R-.62, 3.05), (R-.3, 3.3), (R+.55, 3.3), (R+.55, 2.0), (R+.02, 2.0), (R+.02, .25)]; b.loft([[(x, y, z) for z, y in o] for x in (-2.3, 2.3)], 'grey')
        for q in (-1, 1): b.lathe([(.5, 0), (.5, .12), (.36, .2), (.33, 1.0), (.4, 1.04), (.4, 1.32), (.3, 1.38), (0, 1.38)], q*2.28, 2.66, R-.02, 'x' if q > 0 else '-x', 22, 'grey'); b.cube(.24, .3, .03, q*(2.28+1.18), 2.66, R+.37, 'glass'); b.beam((q*2.3, 1.9, R), (q*3.2, 2.3, R), .08, .1, 'grey')
        b.tube([(-2.3, 3.31, R+.55), (2.3, 3.31, R+.55)], .03, 5, 'grey'); [b.beam((x, .3, R-.625), (x, 3.0, R-.625), .1, .02, 'grey') for x in (-1.5, 0, 1.5)]
    # each gun: its slot in her face with the canvas bloomer over it, the hooped barrel
    for x in GX:
        t0 = (ty-.42)/(H-.42); y0, z0 = f(max(.02, t0-.32)); y1, z1 = f(min(.98, t0+.62))
        for q in (-1, 1): b.beam((x+q*.6, y0, z0+.03), (x+q*.6, y1, z1+.03), .07, .07, 'grey')
        rows = []; k = 16; zc = f(t0)[1]
        for rr, zz in ((1.0, .02), (1.0, .1), (.92, .3), (.74, .48), (.6, .6)):
            row = []
            for i in range(k):
                a = 2*pi*i/k+pi/4; c, d = math.cos(a), math.sin(a); u = 1/max(abs(c), abs(d)); sx, sy = c*u*.54, d*u*.62; yy = ty+.12+sy; zf = lerp(F0-.12, F1, (yy-.42)/(H-.42)); m = (1-rr)/.4; row.append((lerp(x+sx, x+c*.46, m), lerp(yy, ty+d*.46, m), lerp(zf, zc+.85, m)+zz*(1-m)))
            rows.append(row)
        b.loft(rows, 'canvas', caps=False); b.lathe([(.49, 0), (.49, .08), (.42, .08)], x, ty, zc+.8, 'z', 18, 'dark')
        g.lathe([(0, 1.4), (.45, 1.4), (.45, 4.6), (.43, 4.7), (.395, 4.75), (.39, 6.4), (.37, 6.5), (.355, 8.4), (.32, 10.8), (.29, L-.42), (.315, L-.3), (.315, L-.05), (.295, L), (.178, L), (.172, L-.3), (.168, L-1.0), (0, L-1.0)], x, ty, 0, 'z', 24, 'grey')
        for z_, r_ in ((4.65, .447), (6.45, .39), (8.4, .36)): g.ring(r_, .018, x, ty, z_, 'z', 22, 5, 'grey')
    return ty, tz


us.KINDS.update({'t356c3': (turret14, 3), 't356c2': (lambda b, g: turret14(b, g, 2, True), 2)})


def control_top(p, x, v, z, r=1.95, dish=1, yaw=0.0):
    """A tripod's round control top: the director's flared cup, its station with windows all round, the walk round it, its roof."""
    n = 40; p.lathe([(r*.42, -.2), (r*.62, .0), (r, 1.05), (r, 2.0), (0, 2.0)], x, v, z, 'y', n, 'grey'); p.lathe([(r+.42, 1.9), (r+.42, 2.0), (0, 2.0)], x, v, z, 'y', n, 'grey'); p.lathe([(r+.42, 2.004), (0, 2.004)], x, v, z, 'y', n, 'deck')
    p.lathe([(r-.12, 2.0), (r-.12, 2.75)], x, v, z, 'y', n, 'grey'); p.lathe([(r-.12, 3.55), (r-.12, 3.85), (r+.16, 3.9), (r+.16, 3.98), (.4, 4.3), (0, 4.32)], x, v, z, 'y', n, 'grey'); p.lathe([(r-.2, 2.7), (r-.2, 3.6)], x, v, z, 'y', n, 'glass')
    for i in range(16): a = 2*pi*i/16; p.beam((x+(r-.13)*math.sin(a), v+2.7, z+(r-.13)*math.cos(a)), (x+(r-.13)*math.sin(a), v+3.6, z+(r-.13)*math.cos(a)), .09, .07, 'grey')
    for i in range(12): a = 2*pi*(i+.5)/12; p.tube([(x+r*.5*math.sin(a), v-.1, z+r*.5*math.cos(a)), (x+(r+.02)*math.sin(a), v+1.05, z+(r+.02)*math.cos(a))], .03, 5, 'grey'); p.beam((x+(r+.01)*math.sin(a), v+1.05, z+(r+.01)*math.cos(a)), (x+(r+.01)*math.sin(a), v+1.9, z+(r+.01)*math.cos(a)), .06, .03, 'grey')
    c = [(x+(r+.36)*math.sin(t), v+2.0, z+(r+.36)*math.cos(t)) for t in [2*pi*i/20 for i in range(21)]]; stanchions(p, c, h=.95, wires=2, every=1.0); p.tube([(a, v+1.95, b) for a, _, b in c[:-1]], .035, 5, 'grey', closed=True)
    for a in (.9, 2.4, 3.9, 5.4): p.push(T(x, 0, z) @ RY(a)); p.port(0, v+1.5, r, 'z+', .14); p.pop()
    p.push(T(x, 0, z) @ RY(pi+yaw)); p.door(0, v+2.03, r-.13, 'z+', .5, 1.4); p.pop()
