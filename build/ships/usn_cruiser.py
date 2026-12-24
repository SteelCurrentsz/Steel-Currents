"""Steel Currents: Naval Battles. What the United States Navy's cruisers and
capital ships carry beyond usn.py: turrets, open five-inch, the quadruple
Bofors, their directors, air search radar, cranes. The same rules: foot at the
origin, laid along +Z, what trains in `b`, what elevates about (0, ty, tz) in `g`.

Off the ships' booklets of general plans and photographs of the time. Outer
shapes for a game: nothing inside them is drawn."""
from usn import *


# ---- the 8-inch/55 triple of the New Orleans class, round in front --------------------------------
def turret8r(b, g):
    ty, tz = 1.31, 2.0; H = 2.68; GX = (-1.1, 0, 1.1)
    # her gunhouse in plan: a round front, sides drawing in to a bowed rear
    R, zc = 3.28, .12; a0 = D(98)
    arc = [(R*math.sin(a), zc+R*math.cos(a)) for a in [lerp(0, a0, i/15) for i in range(16)]]
    side = [(3.2, -1.1), (3.1, -2.4), (2.95, -4.2), (2.8, -5.55), (2.66, -5.8), (2.3, -5.92), (1.2, -6.04), (0, -6.08)]
    half = arc+side; plan = half+[(-x, z) for x, z in reversed(half[1:-1])]; n = len(plan)
    def ring(y, d): return [(x*(1-d/3.3), y, zc-1.4+(z-zc+1.4)*(1-d/4.7)) for x, z in plan]
    b.loft([ring(.1, .16), ring(.12, .02), ring(.2, 0), ring(H-.2, .06), ring(H-.07, .1), ring(H, .22), ring(H+.05, 1.3)], 'grey')
    b.lathe([(0, 0), (3.02, 0), (3.02, .1), (2.9, .16), (0, .16)], ax='y', seg=56, mat='grey')
    b.tube([(x*1.004, .2, z) for x, _, z in ring(0, 0)], .035, 5, 'grey', closed=True); b.tube([(x, H-.19, z) for x, _, z in ring(0, .055)], .02, 4, 'grey', closed=True)
    # the canvas over her three gun ports, bellied out, laced to its frame
    for x in GX:
        rows = []
        for j in range(9):
            t = j/8; y = lerp(.55, 2.5, t); bulge = .08+.36*math.sin(pi*(.06+.88*t))**.7*(1+.10*math.cos(6*pi*t)); w = .47-.05*abs(2*t-1)**3
            zf = zc+math.sqrt(R*R-x*x)-.12
            rows.append([(x+w*s, y, zf+bulge*(1-abs(s)**2.6)-.1*abs(s)) for s in (-1, -.82, -.5, 0, .5, .82, 1)])
        V = [p for r in rows for p in r]; F = [(j*7+i, j*7+i+1, (j+1)*7+i+1, (j+1)*7+i) for j in range(8) for i in range(6)]
        b.add(V, F, 'dark')
        b.tube([(x+q*(.47-.05*abs(2*t-1)**3), lerp(.55, 2.5, t), zc+math.sqrt(R*R-(x+q*.45)**2)+.0) for q, ts in ((1, (0, .25, .5, .75, 1)), (-1, (1, .75, .5, .25, 0))) for t in ts], .035, 5, 'grey', closed=True)
    for q in (-1, 1):
        # her rangefinder's ends out of her sides, their shutters
        b.box(1.25, .62, .78, q*3.45, 2.05, -5.05, .06, 'grey'); b.cube(.05, .34, .46, q*4.09, 2.06, -5.02, 'dark'); b.cube(.3, .3, .03, q*3.85, 2.06, -4.65, 'glass')
        b.side([(-5.4, 1.74), (-4.7, 1.74), (-5.05, 1.25)], .05, q*3.1, mat='grey')
        # pointer's and trainer's sights under their hoods
        for yy, zz in ((1.72, .55), (1.72, -.25)):
            xx = math.sqrt(max(0, R*R-(zz-zc)**2)); a = math.atan2(q*xx, zz-zc)
            with b.at(T(q*xx, yy, zz) @ RY(a)): b.box(.36, .3, .3, 0, 0, .06, .05, 'grey'); b.cube(.22, .14, .03, 0, -.01, .215, 'glass')
        # a stowed raft on her side, its brackets; hand rails, a ladder up to her roof
        with b.at(T(q*3.2, 1.0, -2.55) @ RY(q*(pi/2+.06))): pass
        for zz in (-1.7, -3.5): b.beam((q*3.0, .72, zz), (q*3.42, .72, zz), .07, .07, 'grey'); b.beam((q*3.38, .72, zz), (q*3.38, 1.02, zz), .05, .05, 'grey')
        xs = lambda z: lerp(3.18, 2.92, (-z-1.1)/3.2)
        b.tube([(q*(xs(-1.3)), 2.3, -1.3), (q*(xs(-1.3)+.09), 2.3, -1.35), (q*(xs(-4.3)+.09), 2.3, -4.25), (q*xs(-4.3), 2.3, -4.3)], .016, 5, 'rail')
        for k in range(7): b.tube([(q*3.12, .42+.32*k, -.72), (q*3.33, .42+.32*k, -.72), (q*3.33, .42+.32*k, -1.08), (q*3.1, .42+.32*k, -1.08)], .015, 4, 'rail')
        # doors in the overhang under her rear, the vents each side
        b.box(.5, .4, .24, q*1.5, 1.9, -6.02, .03, 'grey'); [b.cube(.42, .02, .03, q*1.5, 1.78+.075*k, -6.15, 'dark') for k in range(4)]
        b.box(.62, .16, .62, q*1.9, H+.1, -4.9, .03, 'grey')
    b.push(T(0, 0, -6.06) @ RY(pi)); b.door(0, .55, 0, 'z+', .62, 1.35); b.pop()
    # her roof: seams, hatches, periscopes in their guards, the officer's blast hood
    for z in (1.1, -.9, -3.1): b.box(3.5 if z < 0 else 3.0, .03, .12, 0, H+.05, z, .008, 'grey')
    for x, z in ((1.6, -4.0), (-1.6, -4.0), (0, -5.1)): b.box(.72, .09, .72, x, H+.08, z, .03, 'grey'); b.cyl(.025, .5, x, H+.13, z-.38, 'x', 8, .005, 'dark')
    for x, z in ((.55, 1.75), (-.55, 1.75), (2.2, .4), (-2.2, .4)): b.lathe([(.13, 0), (.13, .2), (.1, .24), (.1, .44), (0, .46)], x, H, z, 'y', 14, 'grey'); b.cube(.12, .09, .02, x, H+.36, z+.1, 'glass')
    b.lathe([(.07, 0), (.05, .1), (.04, 1.25), (0, 1.26)], 0, H, -3.9, 'y', 8, 'grey')
    # her life rafts and floater nets lashed on it
    for x, z in ((-1.35, .15), (1.35, .15), (-1.3, -2.0), (1.3, -2.0)): raft_flat(b, x, H+.17, z, 1.62, 1.95, .17)
    # ---- the guns: slide's sleeve, the hoops of the tube, a swell at the muzzle
    for x in GX:
        g.lathe([(0, .9), (.33, .9), (.33, 1.5), (.3, 1.56), (.3, 2.55), (.262, 2.62), (.255, 4.1), (.215, 4.18), (.205, 5.9), (.172, 5.98), (.148, 8.42), (.175, 8.62), (.175, 8.72), (.16, 8.75), (.105, 8.75), (.1, 8.6), (.1, 8.2), (0, 8.2)], x, ty, tz-.55, 'z', 22, 'grey')
    return ty, tz


def raft_flat(p, x, y, z, w, l, r=.18):
    """A Carley float lying down, its line, its slatted floor: a light one, for a turret's roof."""
    a, c = l/2-r, w/2-r; pts = []; k = 3; q = min(a, c)*.62
    for sx, sz, s0 in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3)):
        for i in range(k+1): t = pi/2*(s0+i/k); pts.append((sx*(c-q)+q*math.cos(t), sz*(a-q)+q*math.sin(t)))
    with p.at(T(x, y, z)):
        p.tube([(u, 0, v) for u, v in pts], r, 8, 'canvas', closed=True); p.tube([(u*1.0, .0, v*1.0) for u, v in [(u*(1+(r+.03)/max(.2, math.hypot(u, v))), v*(1+(r+.03)/max(.2, math.hypot(u, v)))) for u, v in pts]], .018, 4, 'rail', closed=True)
        for i in range(4): p.cube(2*(c-.02), .03, .1, 0, -.06, lerp(-a*.66, a*.66, i/3), 'wood')
        for q_ in (-1, 1): p.cube(.09, .05, 2*a, q_*c*.42, -.03, 0, 'wood'); p.beam((-c-r-.02, .02, q_*a*.45), (c+r+.02, .02, q_*a*.45), .05, 2*r+.05, 'grey') if False else p.tube([(-c-r-.02, -r, q_*a*.5), (-c-r*.7, r+.01, q_*a*.5), (c+r*.7, r+.01, q_*a*.5), (c+r+.02, -r, q_*a*.5)], .016, 4, 'rail')


# ---- 5"/25 on its open pedestal --------------------------------------------------------------------
def five25(b, g):
    ty, tz = 1.55, 0.0
    b.lathe([(0, 0), (1.02, 0), (1.02, .06), (.9, .1), (.72, .16), (.66, .5), (.74, .56), (.74, .66), (0, .66)], ax='y', seg=28, mat='grey'); b.bolts(18, .95, 0, .07, 0, r=.026)
    # her carriage's cheeks, the platforms her crew stand on
    for q in (-1, 1):
        b.side([(-.62, .6), (.55, .6), (.42, 1.1), (.2, ty+.2), (-.2, ty+.2), (-.46, 1.15)], .1, q*.45, mat='grey', c=.02); b.cyl(.16, .16, q*.52, ty, tz, 'x', 16, .015, 'grey')
        b.box(.34, .5, .5, q*.78, .96, .1, .04, 'grey'); b.handwheel(.2, q*.98, 1.12, .3, ax='z', mat='dark'); b.handwheel(.16, q*.98, .98, -.12, ax='x', mat='dark')
        b.beam((q*.6, .55, -.35), (q*1.15, .42, -.55), .08, .08, 'grey'); b.rod((q*1.12, .42, -.55), (q*1.12, .78, -.58), .035, 7, 'grey'); b.lathe([(.18, 0), (.2, .03), (0, .06)], q*1.12, .78, -.58, 'y', 14, 'dark')
        b.beam((q*.85, 1.2, .2), (q*.95, 1.78, .28), .05, .05, 'grey'); b.cyl(.05, .56, q*.95, 1.8, .3, 'z', 10, .01, 'dark'); b.cyl(.065, .1, q*.95, 1.8, .02, 'z', 10, .01, 'dark')
        b.plate(rrect(-.42, -.5, .42, .5, .1, 3), .05, m=T(q*1.0, .4, -.15) @ RX(-pi/2), c=.01, mat='grey'); b.beam((q*.6, .3, .1), (q*1.0, .38, .1), .07, .07, 'grey')
    # the fuze setter and the loader's tray to one side
    b.box(.42, .5, .46, .95, .62, -1.05, .04, 'grey'); [b.lathe([(.075, 0), (.075, .16), (0, .18)], .82+.13*k, .87, -1.05, 'y', 10, 'dark') for k in range(3)]; b.beam((.6, .4, -.6), (.95, .4, -1.0), .08, .08, 'grey')
    b.box(.7, .1, .8, 0, .62, -.7, .02, 'grey')
    # what elevates: the slide, its recoil cylinders over and under, the short tube
    g.box(.5, .5, 1.5, 0, ty, -.1, .06, 'grey'); g.lathe([(.3, .6), (.3, .86), (.24, .92), (0, .92)], 0, ty, 0, 'z', 20, 'grey')
    for q in (-1, 1): g.cyl(.085, 1.55, q*.15, ty+.32, .02, 'z', 14, .015, 'grey')
    g.cyl(.11, 1.35, 0, ty-.31, .05, 'z', 14, .015, 'grey')
    g.lathe([(0, -1.18), (.2, -1.18), (.23, -1.12), (.23, -.7), (.21, .6), (.195, 1.0), (.165, 1.08), (.118, 2.42), (.142, 2.5), (.142, 2.6), (.13, 2.63), (.066, 2.63), (.063, 2.4), (0, 2.4)], 0, ty, 0, 'z', 24, 'gun')
    g.box(.34, .34, .2, 0, ty, -1.22, .03, 'dark'); g.tube([(.18, ty, -1.2), (.36, ty+.06, -1.2), (.42, ty+.2, -1.18)], .025, 6, 'dark'); g.box(.12, .1, .62, -.3, ty+.05, -.85, .02, 'dark')
    return ty, tz


# ---- the quadruple 40 mm, Mk 2 ------------------------------------------------------------------------
def bofors4(b, g):
    ty, tz = 1.2, -.1; XS = (-.9, -.66, .66, .9)
    b.lathe([(0, 0), (1.1, 0), (1.1, .07), (.98, .1), (.92, .28), (0, .28)], ax='y', seg=28, mat='grey'); b.bolts(16, 1.04, 0, .07, 0, r=.026)
    out = [(-1.72, 1.05), (-1.95, .4), (-1.95, -1.35), (-1.45, -1.95), (1.45, -1.95), (1.95, -1.35), (1.95, .4), (1.72, 1.05)]; b.prism(out, .28, .35, 'dark'); b.tube([(x, .32, z) for x, z in out], .03, 4, 'grey', closed=True)
    for q in (-1, 1):
        for x in (q*.42, q*1.14): b.side([(-.8, .35), (.55, .35), (.34, .85), (.1, ty+.14), (-.32, ty+.14), (-.5, .85)], .07, x, mat='grey')
        b.box(.36, .5, .55, q*1.42, .62, .25, .03, 'grey'); b.handwheel(.18, q*1.55, .96, -.05, ax='z', mat='dark', knob=False)
        b.rod((q*1.55, .35, -.45), (q*1.55, .76, -.5), .04, 6, 'grey'); b.box(.36, .06, .34, q*1.55, .78, -.52, .015, 'canvas'); b.box(.34, .28, .05, q*1.55, .97, -.7, .015, 'canvas')
        b.beam((q*1.42, .85, .35), (q*1.55, 1.62, .33), .045, .045, 'grey'); b.ring(.16, .012, q*1.55, 1.7, .33, 'z', 14, 4, 'dark'); b.ring(.07, .01, q*1.55, 1.7, .33, 'z', 10, 4, 'dark'); b.beam((q*1.55-.16, 1.7, .33), (q*1.55+.16, 1.7, .33), .01, .01, 'dark'); b.beam((q*1.55, 1.54, .33), (q*1.55, 1.86, .33), .01, .01, 'dark')
        b.beam((q*1.3, .42, .6), (q*1.75, .5, .66), .09, .05, 'dark')
        # splinter shield, its halves laid back either side of the guns
        b.plate([(q*1.1, .38), (q*1.9, .38), (q*1.9, 1.05), (q*1.68, 1.42), (q*1.1, 1.42)][::q], .02, m=T(0, 0, 1.0) @ RX(-.14), c=0, mat='grey'); b.rod((q*1.5, 1.2, .84), (q*1.42, .8, .4), .025, 5, 'grey')
    b.plate([(-.46, .38), (.46, .38), (.46, 1.36), (-.46, 1.36)], .02, m=T(0, 0, 1.0) @ RX(-.14), c=0, mat='grey')
    b.box(.62, .5, .9, 0, .6, -.75, .04, 'grey'); b.cyl(.17, .5, 0, .98, -.7, 'z', 14, .02, 'grey')
    b.rail([(-1.9, .35, -.5), (-1.9, .35, -1.33), (-1.42, .35, -1.9), (1.42, .35, -1.9), (1.9, .35, -1.33), (1.9, .35, -.5)], .92, 2, 1.1)
    for q in (-1, 1): [b.box(.5, .2, .16, q*.78, .75+.21*k, -1.78, .01, 'dark') for k in range(2)]
    for x in XS:
        q = 1 if x > 0 else -1; o = 1 if abs(x) > .7 else -1
        g.box(.2, .3, 1.05, x, ty, -.42, .02, 'grey'); g.box(.17, .22, .4, x, ty-.02, -1.12, .02, 'grey'); g.box(.19, .36, .36, x+q*o*.02, ty+.3, -.42, .02, 'grey')
        for k in range(3): g.lathe([(0, -.2), (.032, -.2), (.032, .08), (0, .22)], x+q*o*.02, ty+.5, -.53+.1*k, 'y', 6, 'brass')
        g.lathe([(0, .1), (.095, .1), (.095, .3), (.075, .34), (.075, 1.5), (.045, 1.58), (.038, 2.02), (.075, 2.3), (.068, 2.3), (.02, 2.05), (0, 2.05)], x, ty, tz+.05, 'z', 11, 'gun'); g.cyl(.045, .75, x, ty-.14, tz+.5, 'z', 7, .005, 'grey')
    g.cube(1.0, .15, .22, 0, ty, tz, 'grey')
    for q in (-1, 1): g.cube(.52, .06, .5, q*.78, ty-.16, -.35, 'grey')
    return ty, tz


# ---- directors and radars ---------------------------------------------------------------------------------
def dir8(p, x, y, z, fd=1):
    """Her main battery's spotting tower: an armoured hood on its roller path, the Mk 3 radar's trough over it. `fd` +1 looks ahead."""
    with p.at(T(x, y, z) @ RY(0 if fd > 0 else pi)):
        p.lathe([(1.12, 0), (1.12, .12), (1.36, .16), (1.4, .3), (1.32, .5), (.92, .88), (.84, .92), (0, .94)], ax='y', seg=36, mat='grey'); p.bolts(16, 1.24, 0, .14, 0, r=.025)
        p.box(.95, .5, 1.05, 0, 1.12, -.05, .05, 'grey'); p.box(1.35, .22, .3, 0, 1.16, .34, .03, 'grey')
        for q in (-1, 1): p.cube(.2, .13, .03, q*.42, 1.17, .5, 'glass'); p.lathe([(.07, 0), (.07, .22), (0, .24)], q*.34, 1.36, -.3, 'y', 10, 'grey'); p.beam((q*.32, 1.36, .1), (q*.32, 1.86, .1), .07, .09, 'grey')
        radar_mk3(p, 0, 1.92, .12)


def radar_mk3(p, x, y, z, w=1.85, h=.92):
    """The Mk 3's reflector: a trough bent round its row of dipoles, on ribs, lattice behind."""
    with p.at(T(x, y, z)):
        A = [(-.02+.36*(1-math.cos(a))/(1-math.cos(1.25)), h/2*math.sin(a)/math.sin(1.25)) for a in [lerp(-1.25, 1.25, i/8) for i in range(9)]]
        V = [(sx*w/2, yy, zz) for sx in (-1, 1) for zz, yy in A]+[(sx*w/2, yy*1.02, zz-.03) for sx in (-1, 1) for zz, yy in A]; n = 9; F = []
        for i in range(n-1): F += [(i, n+i, n+i+1, i+1), (2*n+i+1, 3*n+i+1, 3*n+i, 2*n+i)]
        F += [(0, 2*n, 3*n, n), (n-1, 2*n-1, 4*n-1, 3*n-1)]; F += [(i, i+1, 2*n+i+1, 2*n+i) for i in range(n-1)]+[(n+i+1, n+i, 3*n+i, 3*n+i+1) for i in range(n-1)]
        p.add(V, F, 'grey')
        for i in range(5): X = lerp(-w/2+.02, w/2-.02, i/4); p.tube([(X, yy*1.05, zz-.05) for zz, yy in A], .018, 4, 'grey')
        p.beam((-w/2, 0, .22), (w/2, 0, .22), .05, .05, 'dark'); [p.rod((lerp(-w*.44, w*.44, i/7), -.11, .24), (lerp(-w*.44, w*.44, i/7), .11, .24), .012, 4, 'dark') for i in range(8)]
        for q in (-1, 1): p.rod((q*w*.36, 0, -.02), (q*w*.36, 0, .22), .016, 4, 'dark')


def mk28(p, x, y, z, dish=True):
    """The heavy anti-aircraft director on its tube: an open-backed box house, sights, its radar's dish out before it."""
    with p.at(T(x, y, z)):
        w, h, l = 2.15, 2.0, 2.35
        p.lathe([(.5, -.35), (.62, -.3), (.95, -.08), (.95, 0), (0, 0)], ax='y', seg=24, mat='grey')
        o = [(-l*.5, .0), (l*.42, .0), (l*.5, .18), (l*.5, h*.72), (l*.36, h), (-l*.5, h)]; p.side(o, w, 0, mat='grey', c=.04)
        for q in (-1, 1):
            p.box(.55, .62, .7, q*(w/2+.26), 1.05, .1, .06, 'grey'); p.cube(.03, .3, .4, q*(w/2+.545), 1.08, .1, 'dark'); p.cube(.34, .24, .03, q*.62, 1.18, l*.5+.012, 'glass'); p.cube(.42, .05, .14, q*.62, 1.34, l*.5+.06, 'grey')
            p.box(.6, .1, .66, q*.52, h+.03, -.35, .03, 'grey'); p.tube([(q*w*.48, h, -l*.48), (q*w*.48, h+.42, -l*.48), (q*w*.48, h+.42, .1), (q*w*.48, h, .2)], .018, 5, 'rail')
        p.door(-.0, .2, -l*.5, 'z-', .58, 1.4)
        if dish:
            p.box(.32, .4, .5, 0, 1.35, l*.5+.2, .04, 'grey'); p.cyl(.07, .7, 0, 1.35, l*.5+.68, 'z', 10, .01, 'grey')
            p.lathe([(.0, .0), (.22, .02), (.42, .09), (.57, .21), (.6, .21), (.44, .06), (.22, -.03), (0, -.05)], 0, 1.35, l*.5+1.05, 'z', 24, 'grey'); p.rod((0, 1.35, l*.5+1.05), (0, 1.35, l*.5+1.42), .025, 6, 'dark'); p.cyl(.07, .05, 0, 1.35, l*.5+1.43, 'z', 10, .005, 'dark')


def radar_sk(p, x, y, z, s=5.18):
    """The SK's bedspring, 17 feet square: its frame, six rows of dipoles before their wires, on a turning post."""
    with p.at(T(x, y, z)):
        p.lathe([(.42, 0), (.42, .1), (.3, .16), (.3, .7), (.36, .74), (.36, .86), (0, .88)], ax='y', seg=18, mat='grey'); p.box(.5, .4, .5, 0, 1.0, 0, .04, 'grey')
        y0, y1 = .72, .72+s; z0 = .28
        for i in range(7): X = lerp(-s/2, s/2, i/6); p.beam((X, y0, z0), (X, y1, z0), .05 if i in (0, 3, 6) else .03, .06 if i in (0, 3, 6) else .035, 'grey')
        for j in range(7): Y = lerp(y0, y1, j/6); p.beam((-s/2, Y, z0), (s/2, Y, z0), .05 if j in (0, 3, 6) else .035, .05 if j in (0, 3, 6) else .035, 'grey')
        for k in range(24): Y = lerp(y0, y1, (k+.5)/24); p.rod((-s/2, Y, z0+.02), (s/2, Y, z0+.02), .008, 3, 'rail')
        for j in range(6):
            Y = lerp(y0, y1, (j+.5)/6)
            for i in range(6): X = lerp(-s/2, s/2, (i+.5)/6); p.rod((X, Y, z0), (X, Y, z0+.36), .014, 4, 'dark'); p.rod((X-.33, Y, z0+.37), (X+.33, Y, z0+.37), .016, 4, 'dark')
        for q in (-1, 1):
            p.rod((q*.2, 1.05, -.1), (q*1.72, y0+.9, z0-.02), .035, 5, 'grey'); p.rod((q*.2, 1.1, -.12), (q*.86, y0+s*.66, z0-.02), .035, 5, 'grey'); p.rod((q*.2, 1.1, -.12), (q*.86, y0+s*.36, z0-.02), .03, 5, 'grey')
        p.beam((0, 1.1, -.15), (0, y1-.6, z0-.03), .07, .09, 'grey'); p.box(1.5, .5, .12, 0, y1+.3, z0+.05, .02, 'grey') if False else None
        for i in range(5): X = lerp(-1.0, 1.0, i/4); p.rod((X, y1, z0+.1), (X, y1+.42, z0+.1), .012, 4, 'dark')
        p.beam((-1.1, y1+.21, z0+.06), (1.1, y1+.21, z0+.06), .03, .03, 'grey')


# ---- cranes --------------------------------------------------------------------------------------------------
def king_crane(p, x, y, z, H=10.4, L=15.2, yaw=0.0, elev=D(50), foot=2.6):
    """Her boat and airplane crane: the king post in its drum, a lattice boom topped up, its falls, winches and hook."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.32, 0), (1.32, .1), (1.18, .16), (1.18, foot-.15), (1.28, foot-.08), (1.28, foot+.05), (0, foot+.05)], ax='y', seg=36, mat='grey'); p.door(0, .15, -1.18, 'z-', .6, 1.4)
        for k in range(8): a = 2*pi*(k+.5)/8; p.beam((1.2*math.cos(a), .15, 1.2*math.sin(a)), (1.2*math.cos(a), foot-.1, 1.2*math.sin(a)), .06, .08, 'grey')
        p.lathe([(.44, foot), (.42, foot+1.2), (.36, H-1.0), (.33, H), (.4, H+.04), (.4, H+.2), (0, H+.22)], ax='y', seg=22, mat='grey')
        for q in (-1, 1): p.side([(.0, H-.1), (.62, H+.05), (.62, H+.45), (.0, H+.55)], .05, q*.26, mat='grey'); p.cyl(.26, .1, q*.1, H+.28, .4, 'x', 18, .02, 'dark')
        for q in (-1, 1): p.box(.5, .7, .8, q*.62, foot+.42, -.5, .05, 'grey'); p.cyl(.24, .5, q*.62, foot+.75, .05, 'x', 16, .02, 'dark')
        p.rungs(.0, foot+.2, H-.2, -.38, 'z-', .4, .34, .1)
        # her boom: four chords, laced, thick in the middle and drawn in at both ends
        o = Vector((0, foot+.45, .75)); d = Vector((0, math.sin(elev), math.cos(elev))); u = Vector((0, math.cos(elev), -math.sin(elev))); s = Vector((1, 0, 0)); N = 15; tip = o+d*L
        half = lambda t: lerp(.14, .42, min(1, t/.25)) if t < .25 else .42 if t < .62 else lerp(.42, .13, (t-.62)/.38)
        C = [[o+d*(L*i/N)+s*(half(i/N)*a)+u*(half(i/N)*b) for i in range(N+1)] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for c in C: p.tube([tuple(v) for v in c], .05, 5, 'grey')
        for k in range(4):
            e, f = C[k], C[(k+1) % 4]
            for i in range(N): p.rod(tuple(e[i] if i % 2 else f[i]), tuple(f[i+1] if i % 2 else e[i+1]), .024, 4, 'grey')
        for q in (-1, 1): p.beam(tuple(o+s*q*.3-d*.45), tuple(o+s*q*.2+d*.4), .09, .16, 'grey'); p.cyl(.22, .07, *(tip+s*q*.08+d*.1), 'x', 16, .015, 'dark')
        # topping lift and hoists
        top = Vector((0, H+.4, .5)); far = o+d*L*.95+u*.18; mid = o+d*L*.66+u*.4
        for q in (-1, 1): p.rod(tuple(top+s*q*.12), tuple(far+s*q*.12), .014, 4, 'rail'); p.rod(tuple(top+s*q*.06), tuple(mid+s*q*.15), .014, 4, 'rail'); p.rod(tuple(Vector((q*.5, foot+.75, .3))), tuple(top+s*q*.12), .012, 3, 'rail')
        h = tip+Vector((0, -2.6, .25)); [p.rod(tuple(tip+Vector((q*.05, -.05, .25))), tuple(h+Vector((q*.05, 0, 0))), .012, 4, 'rail') for q in (-1, 1)]; p.box(.18, .42, .16, *(h+Vector((0, -.2, 0))), .03, 'dark'); p.tube([tuple(h+Vector(v)) for v in ((0, -.42, 0), (0, -.55, .0), (0, -.68, .08), (0, -.66, .2), (0, -.55, .22))], .03, 6, 'dark')


def paravane(p, x, y, z, yaw=0):
    """A paravane on its chocks."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(0, -1.6), (.12, -1.5), (.2, -1.1), (.24, -.5), (.24, .9), (.18, 1.35), (0, 1.55)], 0, .42, 0, 'z', 14, 'grey'); p.box(1.5, .05, .7, 0, .46, .35, .02, 'grey', RZ(.5)); p.box(.6, .04, .3, 0, .42, -1.45, .01, 'grey'); p.box(.04, .6, .3, 0, .42, -1.45, .01, 'grey')
        for q in (-1, 1): p.front([(-.32, 0), (.32, 0), (.26, .3), (0, .16), (-.26, .3)], .08, q*.7, mat='grey')


KINDS.update({'t203r': (turret8r, 3), 's25': (five25, 1), 'aa4': (bofors4, 4)})
