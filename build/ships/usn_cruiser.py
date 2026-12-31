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
    a, c = l/2-r, w/2-r; pts = []; k = 3 if r < .22 else 6; q = min(a, c)*.62
    for sx, sz, s0 in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3)):
        for i in range(k+1): t = pi/2*(s0+i/k); pts.append((sx*(c-q)+q*math.cos(t), sz*(a-q)+q*math.sin(t)))
    with p.at(T(x, y, z)):
        p.tube([(u, 0, v) for u, v in pts], r, 8 if r < .22 else 14, 'canvas', closed=True); p.tube([(u*1.0, .0, v*1.0) for u, v in [(u*(1+(r+.03)/max(.2, math.hypot(u, v))), v*(1+(r+.03)/max(.2, math.hypot(u, v)))) for u, v in pts]], .018, 4, 'rail', closed=True)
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
def king_crane(p, x, y, z, H=10.4, L=15.2, yaw=0.0, elev=D(50), foot=2.6, drum=True):
    """Her boat and airplane crane: the king post in its drum, a lattice boom topped up, its falls, winches and hook."""
    with p.at(T(x, y, z) @ RY(yaw)):
        if drum:
            p.lathe([(1.32, 0), (1.32, .1), (1.18, .16), (1.18, foot-.15), (1.28, foot-.08), (1.28, foot+.05), (0, foot+.05)], ax='y', seg=36, mat='grey'); p.door(0, .15, -1.18, 'z-', .6, 1.4)
            for k in range(8): a = 2*pi*(k+.5)/8; p.beam((1.2*math.cos(a), .15, 1.2*math.sin(a)), (1.2*math.cos(a), foot-.1, 1.2*math.sin(a)), .06, .08, 'grey')
        else: p.lathe([(.8, 0), (.8, .06), (.6, .12), (.55, foot), (0, foot)], ax='y', seg=28, mat='grey')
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


# ---- the first treaty cruisers' 8-inch: flat-sided houses, the guns of a mount in one slide ----------------------
def turret8(b, g, n=3):
    """The Pensacola's own, twin or triple: a slab-sided house, its roof laid back to the rear, a sloped plate over its face."""
    w = 3.02 if n == 3 else 2.44; ty, tz = 1.74, 1.35; GX = [(i-(n-1)/2)*1.17 for i in range(n)]; roof = lambda z: 3.35-(max(-6.3, z)+6.3)*.0475
    back = [(w*math.cos(t), -6.3-.6*math.sin(t)) for t in [pi*i/12 for i in range(1, 12)]]
    def ring(o, front, top=None):
        """The plan drawn in by `o`, its face at `front`; at height `top`, or lying on the roof."""
        q = [(w-o-.22, front), (w-o-.06, front-.05), (w-o, front-.2), (w-o, -1.2), (w-o, -3.8), (w-o, -6.3)]+[(x*(1-o/w), z+o) for x, z in back]+[(-(w-o), -6.3), (-(w-o), -3.8), (-(w-o), -1.2), (-(w-o), front-.2), (-(w-o-.06), front-.05), (-(w-o-.22), front)]
        return [(x, (roof(z)+top[0]) if isinstance(top, tuple) else top, z) for x, z in q]
    b.loft([ring(.12, 3.1, .0), ring(0, 3.23, .03), ring(0, 3.23, 1.62), ring(.0, 2.17, (-.07,)), ring(.05, 2.1, (-.02,)), ring(.14, 2.0, (0,))], 'grey')
    b.lathe([(0, -.05), (2.86, -.05), (2.86, .06), (0, .06)], ax='y', seg=56, mat='grey')
    # a rolled angle round her foot, the seams of her side plates and their rivets' butt straps
    b.tube([(x*1.003, .07, z) for x, _, z in ring(0, 3.23, 0)], .035, 5, 'grey', closed=True)
    for q in (-1, 1):
        for z in (1.35, -1.2, -3.8): b.beam((q*(w+.004), .12, z), (q*(w+.004), roof(z)-.12, z), .02, .16, 'grey')
        # her rangefinder's hoods out of her sides, open below
        h, l = (1.24, 1.36) if n == 3 else (1.18, .92); z = -5.0; b.box(h, .66, l, q*(w+h/2-.08), 2.42, z, .06, 'grey'); b.side([(z-.36, 2.1), (z+.36, 2.1), (z, 1.5)], .06, q*(w+.12), mat='grey'); b.side([(z-.05, 2.1), (z+.05, 2.1), (z+.05, 1.9), (z-.05, 1.9)], .06, q*(w+h-.3), mat='grey')
        b.beam((q*w, 1.45, z), (q*(w+h-.3), 2.1, z), .09, .12, 'grey'); b.cube(.02, .3, l*.6, q*(w+h-.07), 2.42, z, 'dark'); b.cube(.42, .3, .02, q*(w+h*.55), 2.44, z+l/2+.005, 'glass')
        # door, sight ports with their shutters, rungs, a rail along her roof's edge
        b.push(T(q*(w+.0), .32, 1.75) @ RY(q*pi/2)); b.door(0, 0, 0, 'z+', .62, 1.36); b.pop()
        for zz, yy in ((.42, 2.02), (-.3, 2.02)): b.box(.16, .34, .4, q*(w+.05), yy, zz, .04, 'grey'); b.cube(.02, .15, .24, q*(w+.135), yy, zz, 'glass'); b.cube(.22, .03, .46, q*(w+.09), yy+.2, zz, 'grey')
        for k in range(8): b.tube([(q*(w-.02), .4+.34*k, 1.12), (q*(w+.14), .4+.34*k, 1.12), (q*(w+.14), .4+.34*k, .76), (q*(w-.02), .4+.34*k, .76)], .015, 4, 'rail')
        r = [(q*(w-.16), roof(z)+.0, z) for z in (.6, -1.6, -3.9, -6.2)]; b.rail(r, .62, 2, 1.7)
        # a life raft hung on her side by its brackets
        b.push(T(q*(w+.4), 1.42, -2.35) @ RY(pi/2)); b.push(RX(pi/2)); raft_flat(b, 0, 0, 0, 3.0, 1.55, .2); b.pop(); b.pop()
        for zz in (-1.4, -3.3): b.beam((q*w, .56, zz), (q*(w+.62), .56, zz), .07, .09, 'grey'); b.beam((q*(w+.62), .54, zz), (q*(w+.62), .8, zz), .05, .07, 'grey'); b.rod((q*w, 2.3, zz), (q*(w+.36), 2.1, zz), .02, 4, 'dark')
        # ventilators in her rear, the lifting pads on her roof
        b.push(T(q*w*.55, 1.95, -6.3-.6*math.sqrt(1-.55**2)) @ RY(pi+q*.12)); b.box(.62, .42, .22, 0, 0, .08, .03, 'grey'); [b.cube(.52, .02, .03, 0, -.13+.085*k, .2, 'dark') for k in range(4)]; b.pop()
        for zz in (1.5, -5.6): b.lathe([(.12, 0), (.12, .05), (.05, .08), (.05, .16), (0, .17)], q*(w-.55), roof(zz), zz, 'y', 10, 'grey')
    b.push(T(0, .3, -6.9) @ RY(pi)); b.door(0, 0, 0, 'z+', .66, 1.4); b.pop()
    # her roof: seams, the officer's hatch, periscopes under their hoods, two rafts one in the other
    for z in (1.0, -1.4, -3.4): b.box(2*w-.3, .03, .13, 0, roof(z)+.008, z, .008, 'grey')
    for x, z in ((w*.55, -4.6), (-w*.55, -4.6)): b.box(.76, .1, .76, x, roof(z)+.05, z, .03, 'grey'); b.cyl(.026, .52, x, roof(z)+.1, z-.4, 'x', 8, .005, 'dark'); b.handwheel(.12, x, roof(z)+.14, z, ax='y', mat='dark', knob=False)
    for x, z in ((w*.42, 1.5), (-w*.42, 1.5), (0, -5.6)): b.lathe([(.15, 0), (.15, .16), (.11, .2), (.11, .36), (0, .38)], x, roof(z), z, 'y', 14, 'grey'); b.cube(.13, .09, .02, x, roof(z)+.3, z+.11, 'glass')
    b.push(T(0, roof(-2.5)+.24, -2.5) @ RX(.0475)); raft_flat(b, 0, 0, 0, 1.95, 3.35, .2); raft_flat(b, 0, .02, 0, 1.12, 2.4, .17); b.pop(); [b.cube(2.1, .1, .1, 0, roof(z)+.04, z, 'grey') for z in (-1.5, -3.5)]
    # her gun ports: a frame round each on the sloped plate and the face, black behind the sleeve
    s = math.atan2(2.17-3.23, roof(2.17)-.07-1.62)
    for x in GX:
        b.cube(.86, 1.0, .02, x, 1.18, 3.235, 'black'); b.push(T(x, 1.62, 3.23) @ RX(s)); b.cube(.86, 1.05, .02, 0, .53, .008, 'black'); b.pop()
        for q in (-1, 1): b.beam((x+q*.46, .66, 3.25), (x+q*.46, 1.63, 3.25), .07, .06, 'grey'); b.beam((x+q*.46, 1.6, 3.26), (x+q*.46, 2.5, 3.26-(2.5-1.62)*.83), .07, .06, 'grey')
        b.cube(.99, .07, .06, x, .66, 3.25, 'grey'); b.beam((x-.49, 2.52, 2.52), (x+.49, 2.52, 2.52), .07, .07, 'grey')
        # the sleeve, two hoops, the long chase, a swell at the muzzle
        g.lathe([(0, .55), (.4, .55), (.41, 1.75), (.39, 1.9), (.39, 2.5), (.33, 2.62), (.33, 4.0), (.29, 4.12), (.285, 5.5), (.235, 5.62), (.17, 8.15), (.215, 8.38), (.215, 8.5), (.2, 8.55), (.105, 8.55), (.1, 8.4), (.1, 8.0), (0, 8.0)], x, ty, tz, 'z', 22, 'grey')
        for z in (2.56, 4.06, 5.56): g.ring(.335 if z < 3 else .295 if z < 5 else .25, .022, x, ty, tz+z, 'z', 22, 5, 'grey')
    return ty, tz


def turret8_2(b, g): return turret8(b, g, 2)


# ---- the quadruple 1.1-inch ----------------------------------------------------------------------------------------
def quad11(b, g):
    """The 1.1-inch/75 four on their Mk 2 carriage, side by side in one slide, their clips standing in them."""
    ty, tz = 1.32, -.05; XS = (-.39, -.13, .13, .39)
    b.lathe([(0, 0), (1.0, 0), (1.0, .06), (.88, .1), (.8, .3), (.86, .34), (.86, .42), (0, .42)], ax='y', seg=28, mat='grey'); b.bolts(16, .94, 0, .06, 0, r=.024)
    out = [(-1.05, .85), (-1.5, .35), (-1.5, -.95), (-.95, -1.5), (.95, -1.5), (1.5, -.95), (1.5, .35), (1.05, .85)]; b.prism(out, .42, .48, 'dark'); b.tube([(x, .45, z) for x, z in out], .028, 4, 'grey', closed=True)
    for q in (-1, 1):
        b.side([(-.62, .48), (.5, .48), (.34, .95), (.14, ty+.18), (-.24, ty+.18), (-.44, .95)], .08, q*.64, mat='grey'); b.cyl(.14, .14, q*.68, ty, tz, 'x', 14, .012, 'grey')
        # pointer and trainer: seats, handwheels, ring sights
        b.rod((q*1.12, .48, -.5), (q*1.12, .86, -.54), .04, 6, 'grey'); b.box(.36, .06, .34, q*1.12, .89, -.55, .015, 'canvas'); b.box(.34, .28, .05, q*1.12, 1.08, -.72, .015, 'canvas'); b.box(.3, .42, .4, q*.98, .72, .1, .03, 'grey')
        for s in (-1, 1): b.handwheel(.15, q*1.0+s*.2, .98, -.02, ax='x', mat='dark', knob=False)
        b.beam((q*.98, .9, .2), (q*1.05, 1.66, .2), .045, .045, 'grey'); b.ring(.17, .012, q*1.05, 1.76, .2, 'z', 14, 4, 'dark'); b.ring(.08, .01, q*1.05, 1.76, .2, 'z', 10, 4, 'dark'); b.beam((q*1.05-.17, 1.76, .2), (q*1.05+.17, 1.76, .2), .01, .01, 'dark'); b.beam((q*1.05, 1.59, .2), (q*1.05, 1.93, .2), .01, .01, 'dark')
        b.box(.3, .5, .62, q*1.12, .74, -1.05, .03, 'grey'); [b.cube(.05, .12, .5, q*1.12-.1+.1*k, 1.04, -1.05, 'dark') for k in range(3)]
    b.box(.78, .55, .6, 0, .74, -.62, .04, 'grey'); b.rail([(-1.45, .48, -.55), (-1.45, .48, -.93), (-.93, .48, -1.45), (.93, .48, -1.45), (1.45, .48, -.93), (1.45, .48, -.55)], .9, 2, 1.0)
    g.box(1.12, .34, .82, 0, ty-.02, -.08, .03, 'grey'); g.box(1.06, .12, .5, 0, ty-.22, .42, .02, 'grey')
    for x in XS:
        g.box(.17, .26, .72, x, ty+.02, -.72, .02, 'grey'); g.box(.11, .15, .22, x, ty, -1.16, .015, 'dark')
        g.box(.1, .3, .28, x, ty+.29, -.34, .015, 'grey'); [g.lathe([(0, -.1), (.017, -.1), (.017, .06), (0, .14)], x, ty+.54, -.44+.07*k, 'y', 6, 'brass') for k in range(4)]
        g.lathe([(0, .3), (.075, .3), (.078, .42), (.078, 1.55), (.062, 1.6), (.036, 1.62), (.032, 2.02), (.05, 2.05), (.05, 2.24), (.02, 2.24), (.018, 2.1), (0, 2.1)], x, ty, tz, 'z', 12, 'gun'); [g.ring(.079, .008, x, ty, tz+z, 'z', 12, 4, 'gun') for z in (.75, 1.12)]
    return ty, tz


# ---- the directors and radars of 1942 -----------------------------------------------------------------------------------
def radar_mk4(p, x, y, z, w=1.83):
    """The Mk 4: two troughs, one over the other, in their frame."""
    with p.at(T(x, y, z)):
        for v in (.5, 1.46): radar_mk3(p, 0, v, 0, w, .92)
        for q in (-1, 1): p.beam((q*w*.36, -.1, -.1), (q*w*.36, 1.95, -.1), .06, .08, 'grey'); p.rod((q*w*.36, .1, -.1), (0, 1.0, -.55), .03, 5, 'grey')
        p.beam((0, -.15, -.5), (0, 1.1, -.55), .1, .1, 'grey')


def dir19(p, x, y, z):
    """An open drum of a director: its shield, the long rangefinder through it, the Mk 4's troughs on its after side."""
    with p.at(T(x, y, z)):
        p.lathe([(.95, 0), (.95, .1), (.7, .14), (.66, .72), (1.0, .82), (0, .82)], ax='y', seg=32, mat='grey'); p.bolts(16, .86, 0, .1, 0, r=.022)
        R = 1.32; o = [(R*math.sin(t), R*math.cos(t)) for t in [2*pi*k/36 for k in range(36)]]; p.prism(o, .82, .9, 'grey'); p.wall(o[::-1], .88, 2.0, .035, closed=True); p.tube([(a, 2.0, b) for a, b in o], .035, 5, 'grey', closed=True); p.tube([(a*1.01, .9, b*1.01) for a, b in o], .03, 5, 'grey', closed=True)
        p.cyl(.19, 4.6, 0, 1.52, .25, 'x', 18, .02, 'grey')
        for q in (-1, 1): p.cyl(.24, .5, q*2.12, 1.52, .25, 'x', 18, .03, 'grey'); p.cube(.3, .2, .02, q*2.12, 1.52, .5, 'glass'); p.cyl(.23, .24, q*1.36, 1.52, .25, 'x', 18, .02, 'grey')
        for q in (-1, 1): p.box(.4, .5, .4, q*.5, 1.55, .85, .04, 'grey'); p.cyl(.06, .4, q*.5, 1.86, .95, 'z', 12, .01, 'dark'); p.cube(.4, .22, .03, q*.55, 1.55, 1.27, 'glass') if False else None; p.lathe([(.17, 0), (.18, .04), (0, .06)], q*.6, 1.25, -.35, 'y', 14, 'dark'); p.rod((q*.6, .9, -.35), (q*.6, 1.25, -.35), .03, 6, 'grey')
        p.box(.9, .8, .6, 0, 1.3, .1, .05, 'grey'); p.door(0, .95, -R-.02, 'z-', .5, .95)
        p.beam((-.45, .9, -.85), (-.45, 2.2, -.85), .1, .12, 'grey'); p.beam((.45, .9, -.85), (.45, 2.2, -.85), .1, .12, 'grey'); radar_mk4(p, 0, 2.2, -.55)


def mk33(p, x, y, z, fd=1):
    """The after heavy anti-aircraft director: a shut box of a house on its tube, the rangefinder out of its sides, the Mk 4 over it."""
    with p.at(T(x, y, z) @ RY(0 if fd > 0 else pi)):
        w, h, l = 2.5, 2.0, 3.4; p.lathe([(1.0, -.95), (1.0, -.85), (.82, -.8), (.82, -.2), (1.12, -.06), (1.12, 0), (0, 0)], ax='y', seg=30, mat='grey')
        p.side([(-l*.5, 0), (l*.42, 0), (l*.5, .2), (l*.5, h*.7), (l*.4, h), (-l*.5, h)], w, 0, mat='grey', c=.05)
        for q in (-1, 1):
            p.cyl(.2, 1.1, q*(w/2+.5), 1.25, .55, 'x', 18, .03, 'grey'); p.cyl(.25, .42, q*(w/2+.92), 1.25, .55, 'x', 18, .03, 'grey'); p.cube(.26, .2, .02, q*(w/2+.92), 1.25, .81, 'glass')
            p.push(T(q*w/2, .2, -.8) @ RY(q*pi/2)); p.door(0, 0, 0, 'z+', .58, 1.4); p.pop(); p.box(.5, .1, .6, q*.65, h+.04, -.2, .03, 'grey'); p.lathe([(.14, 0), (.14, .18), (.1, .22), (0, .24)], q*.8, h, .75, 'y', 12, 'grey')
            p.cube(.44, .24, .03, q*.62, 1.18, l*.5+.012, 'glass'); p.cube(.52, .05, .14, q*.62, 1.35, l*.5+.06, 'grey'); p.tube([(q*w*.47, h, -l*.47), (q*w*.47, h+.4, -l*.47), (q*w*.47, h+.4, .4), (q*w*.47, h, .5)], .018, 5, 'rail')
        for zz in (-.95, .2): p.beam((-w/2-.004, .12, zz), (-w/2-.004, h-.1, zz), .02, .12, 'grey'); p.beam((w/2+.004, .12, zz), (w/2+.004, h-.1, zz), .02, .12, 'grey')
        radar_mk4(p, 0, h+.2, -.75)


def launch(p, x, y, z, L=12.2, B=3.35, H=1.75, yaw=0.0, cover=False, cabin=False):
    """A motor launch, keel at y: a raked stem, full amidships, square-sterned; thwarts and engine box, a cover, or a boat's cabins."""
    n, m = 20, 7
    def at(t, u):
        k = max(0, t); a = B/2*(1-.99*k**2.7)*(1-.13*max(0, -t)**2); sh = H*(1+.3*k*k+.05*max(0, -t)); f = lerp(.55, 1.15, k); return max(.02, a*math.sin(pi/2*min(1, 1.1*u))**f if u else .03), lerp(.42*k**5+.18*max(0, -t)**3, sh, u**1.25), t*L/2-.10*L*(1-u)*k**4
    T_ = [-1+2*i/n for i in range(n+1)]
    with p.at(T(x, y, z) @ RY(yaw)):
        R = [[at(t, j/m) for j in range(m+1)] for t in T_]; w = m+1
        for th in (0, .04):
            for sg in (1, -1):
                V = [(sg*max(.012, a-th), b+(th if j < 2 else 0), c+(.05 if th and i == 0 else 0)) for i, r in enumerate(R) for j, (a, b, c) in enumerate(r)]; F = []
                for i in range(n):
                    for j in range(m): q = (i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j); F.append(q if (sg > 0) == (th > 0) else q[::-1])
                p.add(V, F, 'grey')
            s = [(a-th, b, c+(.05 if th else 0)) for a, b, c in R[0]]; V = [q for q in s]+[(-a, b, c) for a, b, c in s]; F = [(j, j+1, w+j+1, w+j) for j in range(m)]; p.add(V, F if th else [f[::-1] for f in F], 'grey')
        for sg in (-1, 1): p.tube([(sg*r[-1][0], r[-1][1], r[-1][2]) for r in R], .055, 6, 'wood'); p.tube([(sg*(at(t, .74)[0]+.006), *at(t, .74)[1:]) for t in T_], .025, 4, 'grey')
        p.tube([(-R[0][-1][0], R[0][-1][1], R[0][-1][2]), (R[0][-1][0], R[0][-1][1], R[0][-1][2])], .055, 6, 'wood'); p.tube([(0, r[0][1]-.05, r[0][2]) for r in R], .055, 6, 'grey'); p.tube([(0, *at(1, u)[1:]) for u in (0, .3, .6, 1)], .06, 6, 'grey')
        p.beam((0, .3, -L/2-.06), (0, H*.9, -L/2-.12), .06, .42, 'wood'); p.cyl(.18, .08, 0, .3, -L*.47, 'z', 12, .01, 'dark')
        if cover:
            k = 8; C, F = [], []
            for t in T_: a, b, c = at(t, 1); C += [((a+.03)*math.sin(q), b+.02+(.5-.1*abs(t)**3)*math.cos(q)**.8 if abs(math.cos(q)) > 1e-6 else b+.02, c) for q in [lerp(-pi/2, pi/2, j/k) for j in range(k+1)]]
            for i in range(n):
                for j in range(k): F.append((i*(k+1)+j, (i+1)*(k+1)+j, (i+1)*(k+1)+j+1, i*(k+1)+j+1))
            o = n*(k+1); p.add(C, F+[tuple(range(k+1))[::1], tuple(range(o, o+k+1))[::-1]], 'canvas')
            for t in (-.8, -.4, 0, .4, .75): a, b, c = at(t, 1); p.tube([((a+.045)*math.sin(q), b+.035+(.5-.1*abs(t)**3)*max(0, math.cos(q))**.8, c) for q in [lerp(-pi/2, pi/2, j/8) for j in range(9)]], .018, 4, 'rail')
        else:
            fl = [(at(t, .36)[0]*.97, H*.34, at(t, .36)[2]) for t in T_[1:-3]]; k = len(fl); p.add([q for q in fl]+[(-a, b, c) for a, b, c in fl], [(i, k+i, k+i+1, i+1) for i in range(k-1)], 'wood')
            if cabin:
                for t0, t1, hh in ((-.62, -.12, .62), (.14, .62, .55)):
                    q = [(at(t, 1)[0]*.8, at(t, 1)[2]) for t in (t0, (t0+t1)/2, t1)]; yy = H*.94; p.prism(mirror_(q), H*.4, yy+hh, 'grey', top=False); p.prism(mirror_([(a+.04, c) for a, c in q]), yy+hh, yy+hh+.05, 'canvas')
                    for sg in (1, -1):
                        for e in (.25, .5, .75): X = lerp(q[0][0], q[2][0], e); p.cube(.02, hh*.4, .34, sg*(X+.012*(1 if t0 < 0 else .5)+.02), yy+hh*.55, lerp(q[0][1], q[2][1], e), 'glass')
                a, b, c = at(-.02, 1); p.box(a*1.5, .8, .1, 0, H*.9, c+.35, .02, 'grey'); p.handwheel(.2, 0, H+.2, c+.2, ax='z', mat='dark', knob=False)
            else:
                for t in (-.78, -.5, .12, .36, .6): a, b, c = at(t, .84); p.cube(2*a-.05, .05, .32, 0, b, c, 'wood')
                p.box(1.1, .9, 1.9, 0, H*.6, -L*.11, .05, 'grey'); p.cyl(.06, .7, .3, H+.1, -L*.11-.5, 'y', 10, .008, 'dark'); [p.cyl(.03, L*.45, q, at(.2, .9)[1]+.05, L*.05, 'z', 7, .004, 'wood') for q in (-.7, .75)]


# ---- 8-inch/55 triple of the Baltimores: flat-sided, narrowed to a sloping face -------------------------------
def turret8b(b, g):
    ty, tz = 1.29, 1.75; GX = (-1.7, 0, 1.7); H = 2.66; s = math.atan2(1.52, H-.3)
    face = lambda y: 3.36-1.52*max(0, y-.3)/(H-.3)                                   # its plate leans back from the foot
    def ring(o, y, e=0.0):
        f = face(y)-o; half = [(2.42-o*.6, f), (3.5-o, f-2.16), (3.5-o, -2.0), (3.5-o, -5.94+o), (3.36-o, -6.06+o), (1.8, -6.1+o)]
        return [(x, y+e*(z < -1), z) for x, z in half+[(-x, z) for x, z in reversed(half)]]
    b.loft([ring(.1, .02), ring(0, .05), ring(0, .3), ring(0, H-.05), ring(.05, H), ring(.6, H+.03)], 'grey')
    b.lathe([(0, -.04), (3.05, -.04), (3.05, .04), (0, .04)], ax='y', seg=56, mat='grey')
    b.tube([(x*1.002, .07, z) for x, _, z in ring(0, .05)], .03, 5, 'grey', closed=True); b.tube([(x, H, z) for x, _, z in ring(.04, H)], .025, 4, 'grey', closed=True)
    for q in (-1, 1):
        for z in (-1.2, -3.5): b.beam((q*3.505, .1, z), (q*3.505, H-.06, z), .02, .14, 'grey')                    # butt straps of her side plates
        # her rangefinder's ends: a hood out of each side, its window forward, the bracket under
        b.box(1.0, .66, 1.05, q*3.92, 1.92, -4.75, .06, 'grey'); b.side([(-5.2, 1.6), (-4.3, 1.6), (-4.75, .92)], .06, q*3.62, mat='grey'); b.beam((q*3.5, .98, -4.75), (q*4.25, 1.6, -4.75), .08, .1, 'grey')
        b.cube(.5, .3, .02, q*4.05, 1.95, -4.215, 'glass'); b.cube(.02, .36, .7, q*4.425, 1.93, -4.75, 'dark')
        # the sights' hoods on her chamfered corner plates
        for yy, k in ((1.72, .36), (1.72, .74)):
            z0 = face(yy); x, z = lerp(2.42, 3.5, k), z0-2.16*k; b.push(T(q*x, yy, z) @ RY(q*math.atan2(2.16, 1.08)) @ RX(-.38)); b.box(.42, .36, .3, 0, 0, .06, .05, 'grey'); b.cube(.26, .16, .02, 0, 0, .215, 'glass'); b.pop()
        # rungs up her side, a grab rail, doors, a raft on edge
        for k in range(7): b.tube([(q*3.49, .36+.33*k, -.5), (q*3.63, .36+.33*k, -.5), (q*3.63, .36+.33*k, -.88), (q*3.49, .36+.33*k, -.88)], .015, 4, 'rail')
        b.tube([(q*3.5, 2.3, -1.5), (q*3.6, 2.3, -1.55), (q*3.6, 2.3, -3.8), (q*3.5, 2.3, -3.85)], .016, 5, 'rail'); b.tube([(q*3.5, .5, -1.5), (q*3.6, .5, -1.55), (q*3.6, .5, -5.4), (q*3.5, .5, -5.45)], .016, 5, 'rail')
        b.push(T(q*2.35, .5, -6.1) @ RY(pi)); b.door(0, 0, 0, 'z+', .64, 1.4); b.pop()
        b.box(.7, .5, .2, q*.85, 1.72, -6.14, .03, 'grey'); [b.cube(.6, .025, .03, q*.85, 1.55+.085*k, -6.25, 'dark') for k in range(5)]
        for z in (.2, -5.5): b.lathe([(.12, 0), (.12, .05), (.05, .08), (.05, .15), (0, .16)], q*2.8, H+.02, z, 'y', 10, 'grey')
        b.box(.8, .1, .8, q*1.9, H+.07, -3.9, .03, 'grey'); b.cyl(.026, .54, q*1.9, H+.13, -4.32, 'x', 8, .005, 'dark'); b.handwheel(.12, q*1.9, H+.16, -3.9, ax='y', mat='dark', knob=False)
    # her roof: the seams, four ventilators in a row along its fore edge, periscopes, the officer's hatch
    for z in (-.4, -2.4, -4.6): b.box(6.7, .03, .13, 0, H+.03, z, .008, 'grey')
    for x in (-2.0, -.72, .72, 2.0): b.lathe([(.2, 0), (.2, .3), (.24, .31), (.24, .42), (.18, .48), (0, .5)], x, H, .7, 'y', 18, 'grey')
    for x, z in ((1.25, -1.2), (-1.25, -1.2), (0, -5.3)): b.lathe([(.15, 0), (.15, .16), (.11, .2), (.11, .36), (0, .38)], x, H+.02, z, 'y', 14, 'grey'); b.cube(.13, .09, .02, x, H+.32, z+.11, 'glass')
    for x in (-1.45, 1.45): raft_flat(b, x*.62, H+.2, -2.9 if x > 0 else -2.9, 1.5, 2.6, .17)
    # her face: three gun ports in black, their canvas bellied out over them, ladders between
    F = lambda x, v, out=0.0: (x, .3+v*math.cos(s)+out*math.sin(s), 3.36-v*math.sin(s)+out*math.cos(s))      # a place on her sloping plate, v metres up it
    for x in GX:
        rows = []
        for j in range(10):
            t = j/9; v = lerp(.16, 2.42, t); bel = .07+.34*math.sin(pi*(.05+.9*t))**.7*(1+.09*math.cos(7*pi*t)); w = .52-.06*abs(2*t-1)**3
            rows.append([F(x+w*k, v, bel*(1-abs(k)**2.6)-.01) for k in (-1, -.84, -.5, 0, .5, .84, 1)])
        V = [p for r in rows for p in r]; b.add(V, [(j*7+i, j*7+i+1, (j+1)*7+i+1, (j+1)*7+i) for j in range(9) for i in range(6)], 'dark')
        b.tube([F(x+q*(.52-.06*abs(2*t-1)**3), lerp(.16, 2.42, t), .015) for q, ts in ((1, (0, .25, .5, .75, 1)), (-1, (1, .75, .5, .25, 0))) for t in ts], .035, 5, 'grey', closed=True)
    for x in (-.85, .85):
        for q in (-1, 1): b.beam(F(x+q*.17, .1, .09), F(x+q*.17, 2.6, .09), .03, .04, 'grey')
        for k in range(8): b.rod(F(x-.17, .25+.32*k, .09), F(x+.17, .25+.32*k, .09), .013, 4, 'rail')
    b.beam(F(-2.35, 2.66, .02), F(2.35, 2.66, .02), .05, .07, 'grey')
    for x in GX:                                                                       # sleeve, the hoops, the long chase, the bell of the muzzle
        g.lathe([(0, .75), (.36, .75), (.36, 1.5), (.335, 1.56), (.335, 2.6), (.29, 2.7), (.285, 4.1), (.25, 4.2), (.215, 5.9), (.155, 8.0), (.185, 8.28), (.185, 8.4), (.17, 8.44), (.105, 8.44), (.1, 8.3), (.1, 7.9), (0, 7.9)], x, ty, tz, 'z', 22, 'grey')
        for z in (2.62, 4.14): g.ring(.3 if z < 3 else .27, .022, x, ty, tz+z, 'z', 22, 5, 'grey')
    return ty, tz


# ---- 6-inch/47 triple, the light cruisers' ---------------------------------------------------------------------
def turret6(b, g, GX=(-1.37, 0, 1.37), dw=0.0):
    """A long house, widest over its roller path and drawn in to the rear, its face sloping back over three guns close together: or over two, the house `dw` narrower a side."""
    ty, tz = 1.42, 1.35; H = 2.52; s = math.atan2(1.24, H-.3)
    face = lambda y: 2.86-1.24*max(0, y-.3)/(H-.3)
    def ring(o, y, e=0.0):
        f = face(y)-o; half = [(2.36-dw-o*.6, f), (3.22-dw-o, f-1.72), (3.24-dw-o, -.6), (2.5-dw-o, -5.2+o), (2.3-dw-o, -5.42+o), (1.2-dw*.5, -5.46+o)]
        return [(x, y+e*(z < -1), z) for x, z in half+[(-x, z) for x, z in reversed(half)]]
    b.loft([ring(.1, .02), ring(0, .05), ring(0, .3), ring(0, H-.05), ring(.05, H), ring(.6, H+.03)], 'grey')
    b.lathe([(0, -.04), (2.72-dw*.6, -.04), (2.72-dw*.6, .04), (0, .04)], ax='y', seg=52, mat='grey')
    b.tube([(x*1.002, .07, z) for x, _, z in ring(0, .05)], .028, 5, 'grey', closed=True); b.tube([(x, H, z) for x, _, z in ring(.04, H)], .024, 4, 'grey', closed=True)
    W = lambda z: (lerp(3.24, 2.5, (-.6-z)/4.6) if z < -.6 else 3.24)-dw; A = math.atan2(.74, 4.6)              # her side's place at z, and how far it is drawn in
    for q in (-1, 1):
        for z in (-1.5, -3.4): b.beam((q*(W(z)+.005), .1, z), (q*(W(z)+.005), H-.06, z), .02, .13, 'grey')
        # the rangefinder's ends, hooded, their windows forward
        b.box(.86, .56, .95, q*(W(-4.1)+.34), 1.86, -4.1, .06, 'grey'); b.side([(-4.5, 1.58), (-3.7, 1.58), (-4.1, 1.0)], .06, q*(W(-4.1)+.1), mat='grey')
        b.cube(.42, .26, .02, q*(W(-4.1)+.44), 1.9, -3.615, 'glass'); b.cube(.02, .3, .6, q*(W(-4.1)+.775), 1.88, -4.1, 'dark')
        # the sights' round hoods on her side by the face
        for yy, z in ((1.72, .55), (.98, .2)): b.lathe([(.26, 0), (.26, .16), (.2, .2), (.2, .3), (.15, .32), (0, .32)], q*(3.22-dw), yy, z, 'x' if q > 0 else '-x', 20, 'grey'); b.lathe([(.14, 0), (0, 0)], q*(3.545-dw), yy, z, 'x' if q > 0 else '-x', 16, 'glass')
        for k in range(6): v = .4+.34*k; z = -1.0; b.tube([(q*(W(z)-.01), v, z), (q*(W(z)+.13), v, z), (q*(W(z-.38)+.13), v, z-.38), (q*(W(z-.38)-.01), v, z-.38)], .015, 4, 'rail')
        b.tube([(q*W(-1.8), 2.28, -1.8), (q*(W(-1.85)+.1), 2.28, -1.85), (q*(W(-3.3)+.1), 2.28, -3.3), (q*W(-3.35), 2.28, -3.35)], .016, 5, 'rail')
        b.push(T(q*(1.55-dw*.62), .42, -5.46) @ RY(pi)); b.door(0, 0, 0, 'z+', .6, 1.36); b.pop(); b.box(.6, .46, .18, q*(.55-dw*.28), 1.62, -5.5, .03, 'grey'); [b.cube(.5, .025, .03, q*(.55-dw*.28), 1.48+.08*k, -5.6, 'dark') for k in range(4)]
        # a Carley float on edge along each side, on its hooks
        z = -2.55; b.push(T(q*(W(z)+.2), 1.12, z) @ RY(q*(pi/2+A)) @ RX(pi/2)); raft_flat(b, 0, 0, 0, 2.3, 1.22, .15); b.pop(); [b.beam((q*(W(z+e)-.02), .56, z+e), (q*(W(z+e)+.3), .5, z+e), .06, .05, 'grey') for e in (-.7, .7)]
        for z in (.4, -4.9): b.lathe([(.11, 0), (.11, .05), (.05, .08), (.05, .15), (0, .16)], q*(W(z)-.5), H+.02, z, 'y', 10, 'grey')
    # her roof: seams, ventilators, periscopes, the floater nets in their long low baskets
    for z in (.2, -1.6, -3.4): b.box(2*W(z)-.4, .03, .12, 0, H+.03, z, .008, 'grey')
    for x in [k*(1-dw*.36) for k in (-1.95, -.66, .66, 1.95)]: b.lathe([(.18, 0), (.18, .24), (.22, .25), (.22, .36), (.16, .42), (0, .44)], x, H, .95, 'y', 18, 'grey')
    for x, z in ((1.1, -3.9), (-1.1, -3.9), (0, -4.6)): b.lathe([(.14, 0), (.14, .16), (.1, .2), (.1, .36), (0, .38)], x, H+.02, z, 'y', 14, 'grey'); b.cube(.12, .09, .02, x, H+.32, z+.1, 'glass')
    for x in [k*(1-dw*.36) for k in (-1.72, -.58, .58, 1.72)]:
        z0, z1 = -3.0, .25; b.box(.7, .3, z1-z0, x, H+.23, (z0+z1)/2, .07, 'canvas'); [b.tube([(x-.39, H+.03, z), (x-.39, H+.42, z), (x+.39, H+.42, z), (x+.39, H+.03, z)], .016, 4, 'rail') for z in [lerp(z0+.05, z1-.05, i/5) for i in range(6)]]; [b.tube([(x+e, H+.24, z0), (x+e, H+.24, z1)], .014, 4, 'rail') for e in (-.39, .39)]
    F = lambda x, v, out=0.0: (x, .3+v*math.cos(s)+out*math.sin(s), 2.86-v*math.sin(s)+out*math.cos(s))
    for x in GX:
        rows = []
        for j in range(10):
            t = j/9; v = lerp(.14, 2.3, t); bel = .07+.32*math.sin(pi*(.05+.9*t))**.7*(1+.09*math.cos(7*pi*t)); w = .46-.06*abs(2*t-1)**3
            rows.append([F(x+w*k, v, bel*(1-abs(k)**2.6)-.01) for k in (-1, -.84, -.5, 0, .5, .84, 1)])
        V = [p for r in rows for p in r]; b.add(V, [(j*7+i, j*7+i+1, (j+1)*7+i+1, (j+1)*7+i) for j in range(9) for i in range(6)], 'dark')
        b.tube([F(x+q*(.46-.06*abs(2*t-1)**3), lerp(.14, 2.3, t), .015) for q, ts in ((1, (0, .25, .5, .75, 1)), (-1, (1, .75, .5, .25, 0))) for t in ts], .032, 5, 'grey', closed=True)
    for x in [(a+c)/2 for a, c in zip(GX, GX[1:])]:
        for q in (-1, 1): b.beam(F(x+q*.15, .1, .08), F(x+q*.15, 2.5, .08), .03, .035, 'grey')
        for k in range(7): b.rod(F(x-.15, .28+.33*k, .08), F(x+.15, .28+.33*k, .08), .012, 4, 'rail')
    b.beam(F(-2.28+dw, 2.52, .02), F(2.28-dw, 2.52, .02), .045, .06, 'grey')
    for x in GX:
        g.lathe([(0, .7), (.29, .7), (.29, 1.35), (.265, 1.4), (.265, 2.2), (.225, 2.3), (.215, 3.3), (.18, 3.4), (.15, 4.6), (.115, 5.85), (.135, 5.98), (.135, 6.06), (.122, 6.1), (.076, 6.1), (.07, 5.95), (.07, 5.6), (0, 5.6)], x, ty, tz, 'z', 20, 'grey')
        g.ring(.24, .018, x, ty, tz+2.24, 'z', 20, 5, 'grey')
    return ty, tz


def turret6_2(b, g): return turret6(b, g, (-.8, .8), .7)


def radar_sk2(p, x, y, z, r=2.6, yaw=0.0):
    """The SK-2's dish, seventeen feet across, of wire mesh on its ribs, its feed out before it, on a turning post."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.42, 0), (.42, .1), (.26, .16), (.22, .8), (.3, .86), (.3, 1.05), (0, 1.07)], ax='y', seg=20, mat='grey')
        with p.at(T(0, 1.05+r*.92, -.1)):
            d = lambda q: .34*(q/r)**2*r*.62; k_ = r/2.6
            p.box(.7*k_, 1.5*k_, .5*k_, 0, 0, -.42*k_, .05, 'grey'); p.beam((0, -r*.92, -.1), (0, -.6*k_, -.45*k_), .22*k_, .26*k_, 'grey')
            for i in range(1, 8): q = r*i/7; p.ring(q, .024 if i == 7 else .013, 0, 0, d(q), 'z', 40, 4, 'grey' if i == 7 else 'rail')
            for k in range(28): t = 2*pi*k/28; p.tube([(q*math.cos(t), q*math.sin(t), d(q)) for q in ((.35*k_, .9*k_, 1.5*k_, 2.1*k_, r) if k % 2 == 0 else (1.1*k_, 1.6*k_, 2.1*k_, r))], .012, 4, 'rail')
            for k in range(8): t = 2*pi*(k+.5)/8; c, s_ = math.cos(t), math.sin(t); p.tube([(q*c, q*s_, d(q)-.05-.2*(1-q/r)) for q in (.3*k_, k_, 1.8*k_, r)], .032, 5, 'grey')
            for q in (-1, 1): p.rod((q*.9*k_, 0, d(.9*k_)), (0, 0, 1.15*k_), .025, 5, 'grey'); p.rod((0, q*.9*k_, d(.9*k_)), (0, 0, 1.15*k_), .025, 5, 'grey')
            p.box(.5*k_, .5*k_, .12*k_, 0, 0, 1.18*k_, .03*k_, 'dark'); [p.lathe([(.03, 0), (.03, .16*k_), (0, .17*k_)], a*k_, b_*k_, 1.12*k_, '-z', 7, 'dark') for a in (-.15, .15) for b_ in (-.15, .15)]


def lattice_crane(p, x, y, z, yaw=0.0, H=9.4, L=10.6, lean=1.7, fall=(2.4, 1.5)):
    """The light cruisers' aeroplane crane: a lattice mast leaning over its turntable, a lattice jib bent off its head, the stays back over a sheer frame behind."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.0, -.2), (1.0, .14), (.88, .2), (.88, .46), (0, .46)], ax='y', seg=36, mat='grey'); p.bolts(18, .94, 0, .14, 0, r=.028); p.box(1.5, .5, 1.5, 0, .7, 0, .05, 'grey')
        def truss(A, B, wa, wb, n, up):
            """Four chords from A to B, square at each end, laced on every face."""
            u = (B-A).normalized(); r_ = Vector((1, 0, 0)); v = u.cross(r_).normalized(); c = lambda t, i: A+(B-A)*t+(r_*(-1, 1, 1, -1)[i]*lerp(wa[0], wb[0], t)+v*(-1, -1, 1, 1)[i]*lerp(wa[1], wb[1], t))/2
            for i in range(4): p.tube([tuple(c(0, i)), tuple(c(1, i))], .055, 6, 'grey')
            for k in range(n):
                for i in range(4): j = (i+1) % 4; a, b_ = (i, j) if k % 2 else (j, i); p.rod(tuple(c(k/n, a)), tuple(c((k+1)/n, b_)), .026, 4, 'grey'); p.rod(tuple(c((k+1)/n, i)), tuple(c((k+1)/n, j)), .024, 4, 'grey')
        hd = Vector((0, H, lean)); truss(Vector((0, .9, .15)), hd, (1.15, 1.0), (.7, .62), 8, 0); tip = Vector((0, H+.35, lean+L)); truss(hd+Vector((0, .1, .1)), tip, (.7, .72), (.36, .3), 10, 1)
        p.beam((0, H-1.5, lean-.05), (0, H+.05, lean+1.9), .16, .12, 'grey'); [p.side([(lean-.4, H-.5), (lean-.3, H+.55), (lean+.55, H+.55), (lean+.7, H-.35)], .05, q, mat='grey') for q in (-.36, .36)]
        # the sheer frame leaning aft, its struts, the stays from it over the head
        s_ = Vector((0, 3.6, -2.9))
        for q in (-1, 1): p.beam((q*.6, .6, -.4), tuple(s_+Vector((q*.2, 0, 0))), .1, .14, 'grey'); p.rod((q*.5, .9, .2), tuple(s_+Vector((q*.2, -.6, .2))), .035, 6, 'grey'); [p.rod(tuple(s_+Vector((q*o, .15, 0))), (q*o, H+.45, lean-.1), .014, 4, 'rail') for o in (.08, .2)]; p.rod((q*.14, H+.5, lean+.1), (q*.14, tip.y+.2, tip.z-.4), .013, 4, 'rail')
        for t in (.3, .6, .9): a = Vector((0, .6, -.4))+(s_-Vector((0, .6, -.4)))*t; w = lerp(.6, .2, t); p.rod((-w, a.y, a.z), (w, a.y, a.z), .03, 5, 'grey')
        p.cyl(.3, .56, 0, s_.y+.1, s_.z, 'x', 20, .02, 'grey'); p.cyl(.28, .8, 0, 1.25, .1, 'x', 18, .02, 'dark'); p.cyl(.24, .5, 0, H+.45, lean, 'x', 18, .02, 'dark'); p.cyl(.2, .26, 0, tip.y+.1, tip.z+.05, 'x', 16, .015, 'dark')
        for zz, d, r_ in ((tip.z+.22, fall[0], .013), (tip.z-1.9, fall[1], .016)): v = H-d; p.rod((0, H+.3, zz), (0, v, zz), r_, 4, 'rail'); p.box(.17, .38, .15, 0, v-.12, zz, .03, 'dark'); p.tube([(0, v-.3, zz), (0, v-.44, zz), (0, v-.54, zz+.08), (0, v-.44, zz+.16)], .025, 5, 'dark')
        p.box(.9, .75, .8, .95, .84, -.3, .05, 'grey'); p.handwheel(.2, .95, 1.4, -.1, ax='y', mat='dark', knob=False); p.box(.5, .9, .1, -.85, .95, .35, .03, 'grey')


# ---- 5-inch/38 twin in its enclosed house ---------------------------------------------------------------------
def five38t(b, g, barrel=None):
    ty, tz = 1.88, .55; GX = (-1.07, 1.07); W = 2.33; H = 3.12
    b.lathe([(0, 0), (2.12, 0), (2.12, .08), (1.98, .12), (1.98, .3), (0, .3)], ax='y', seg=48, mat='grey'); b.bolts(32, 2.05, 0, .08, 0, r=.026)
    FZ = lambda y: 2.36 if y < 1.12 else 2.36-(y-1.12)*.72                             # her face: upright, then laid back to the roof
    def ring(o, y):
        half = [(W-.2-o, FZ(y)-o*.4), (W-.04-o, FZ(y)-.1-o*.4), (W-o, FZ(y)-.32), (W-o, -1.3), (W-.1-o, -2.0), (W-.42-o, -2.56+o*.5), (W-1.0-o, -2.86+o), (W-1.65-o*.6, -2.96+o)]
        return [(x, y, z) for x, z in half+[(-x, z) for x, z in reversed(half)]]
    b.loft([ring(.08, .22), ring(0, .27), ring(0, 1.12), ring(0, H-.12), ring(.03, H-.04), ring(.12, H), ring(.7, H+.02)], 'grey')
    b.tube([(x*1.003, .3, z) for x, _, z in ring(0, .3)], .03, 5, 'grey', closed=True); b.tube([(x, H-.05, z) for x, _, z in ring(.025, H)], .02, 4, 'grey', closed=True)
    s = math.atan(.72); F = lambda x, v, out=0.0: (x, 1.12+v*math.cos(s)+out*math.sin(s), 2.36-v*math.sin(s)+out*math.cos(s))
    for x in GX:                                                                       # gun ports and the canvas buckled into them
        rows = []
        for j in range(9):
            t = j/8; v = lerp(-.42, 2.2, t); bel = .06+.26*math.sin(pi*(.05+.9*t))**.7*(1+.12*math.cos(6*pi*t)); w = .36-.05*abs(2*t-1)**3; p = F(0, max(v, 0), 0); z0, y0 = p[2], (1.12+v if v < 0 else p[1])
            rows.append([(x+w*k, y0+(bel*(1-abs(k)**2.6)*math.sin(s) if v > 0 else 0), z0+bel*(1-abs(k)**2.6)*(math.cos(s) if v > 0 else 1)-.005) for k in (-1, -.8, -.45, 0, .45, .8, 1)])
        V = [p for r in rows for p in r]; b.add(V, [(j*7+i, j*7+i+1, (j+1)*7+i+1, (j+1)*7+i) for j in range(8) for i in range(6)], 'dark')
        b.tube([(r[0][0], r[0][1], r[0][2]+.01) for r in rows]+[(r[-1][0], r[-1][1], r[-1][2]+.01) for r in reversed(rows)], .03, 5, 'grey', closed=True)
    for q in (-1, 1):
        # pointer's and trainer's sights at her shoulders, ladder at the corner, doors, rafts' nets in their basket under her face
        b.push(T(*F(q*1.78, .72, 0)) @ RX(-s)); b.box(.4, .36, .28, 0, 0, .05, .04, 'grey'); b.cube(.24, .16, .02, 0, 0, .2, 'glass'); b.pop()
        for k in range(8): y = .5+.32*k; b.tube([(q*(W-.02), y, 1.02), (q*(W+.13), y, 1.02), (q*(W+.13), y, .66), (q*(W-.02), y, .66)], .014, 4, 'rail')
        b.push(T(q*W, .4, -.25) @ RY(q*pi/2)); b.door(0, 0, 0, 'z+', .64, 1.42); b.pop()
        b.tube([(q*W, 2.4, -.9), (q*(W+.09), 2.4, -.95), (q*(W+.09), 2.4, -1.75), (q*(W-.07), 2.4, -1.82)], .015, 5, 'rail')
        b.box(.12, .3, .5, q*(W+.02), 2.35, .1, .02, 'grey'); [b.cube(.03, .022, .42, q*(W+.09), 2.25+.05*k, .1, 'dark') for k in range(4)]
        b.box(.66, .09, .66, q*1.2, H+.05, -1.5, .025, 'grey'); b.cyl(.024, .44, q*1.2, H+.1, -1.86, 'x', 8, .005, 'dark')
        b.lathe([(.16, 0), (.16, .2), (.2, .21), (.2, .31), (.14, .36), (0, .38)], q*1.75, H, -.35, 'y', 16, 'grey')
        b.push(T(q*1.15, .42, -2.84) @ RY(pi-q*.06)); b.box(.5, .36, .16, 0, 1.85, .02, .02, 'grey'); [b.cube(.42, .02, .03, 0, 1.74+.07*k, .11, 'dark') for k in range(4)]; b.pop()
        b.beam((q*W*.98, .34, -1.2), (q*(W+.3), .34, -1.2), .05, .06, 'grey')
    b.push(T(0, .42, -2.96) @ RY(pi)); b.door(0, 0, 0, 'z+', .6, 1.4); b.pop()
    b.box(3.9, .06, .34, 0, .42, 2.54, .015, 'grey'); [b.beam((X, .44, 2.7), (X, .78, 2.7), .03, .03, 'grey') for X in (-1.9, -.95, 0, .95, 1.9)]; b.tube([(-1.92, .78, 2.38), (-1.92, .78, 2.7), (1.92, .78, 2.7), (1.92, .78, 2.38)], .018, 5, 'rail'); b.box(3.7, .24, .26, 0, .58, 2.53, .09, 'canvas')
    b.lathe([(.42, 0), (.42, .28), (.38, .32), (0, .34)], 0, H, -1.75, 'y', 22, 'grey'); [b.cube(.16, .08, .02, .0+.41*math.sin(a), H+.2, -1.75+.41*math.cos(a), 'glass', RY(a)) for a in (-.7, 0, .7)]
    b.box(4.2, .03, .1, 0, H+.02, -.9, .008, 'grey')
    for x in GX:
        g.box(.4, .42, .5, x, ty, tz+1.15, .05, 'grey'); g.cyl(.065, .6, x, ty+.29, tz+1.2, 'z', 12, .012, 'grey')
        g.lathe(barrel or [(0, .9), (.2, .9), (.2, 1.55), (.178, 1.62), (.158, 2.6), (.13, 3.95), (.143, 4.05), (.143, 4.2), (.13, 4.24), (.068, 4.24), (.064, 4.2), (.0635, 3.4), (0, 3.4)], x, ty, tz, 'z', 22, 'gun')
    return ty, tz


def five38r(b, g):
    """The same mount with a Carley float slung on edge along each side of its house."""
    t = five38t(b, g)
    for q in (-1, 1):
        carley(b, q*2.56, 1.5, -.62, RZ(q*pi/2), 1.42, 2.35, .17)
        for z in (-1.35, .12): b.beam((q*2.3, .84, z), (q*2.62, .84, z), .06, .06, 'grey'); b.beam((q*2.3, 2.2, z), (q*2.6, 2.2, z), .05, .05, 'grey')
    return t


def mk34(p, x, y, z, fd=1):
    """The heavy guns' director: a flared cup on its roller path, the armoured house, the long rangefinder through it, the Mk 8's bank of rods on a railed roof."""
    with p.at(T(x, y, z) @ RY(0 if fd > 0 else pi)):
        p.lathe([(1.26, -.05), (1.3, 0), (1.3, .12), (1.24, .16), (1.55, .8), (1.62, .84), (1.62, .95), (0, .95)], ax='y', seg=40, mat='grey'); p.bolts(20, 1.29, 0, .06, 0, r=.024)
        o = [(1.2, 1.25), (1.5, .8), (1.5, -1.0), (1.1, -1.45), (.4, -1.55)]; o = o+[(-a, c) for a, c in reversed(o)]; p.prism(o, .95, 1.78, 'grey', bottom=False); p.tube([(a, 1.78, c) for a, c in o], .03, 5, 'grey', closed=True)
        for q in (-1, 1):
            p.lathe([(.36, 0), (.36, .12), (.27, .16), (.25, .95), (.24, 1.18), (.3, 1.2), (.3, 1.5), (.25, 1.54), (0, 1.54)], q*1.4, 1.35, .05, 'x' if q > 0 else '-x', 22, 'grey'); p.cube(.2, .17, .04, q*2.74, 1.35, .33, 'glass')
            p.push(T(q*.62, 1.42, 1.25)); p.box(.42, .28, .34, 0, 0, .06, .03, 'grey'); p.cube(.28, .15, .02, 0, 0, .24, 'glass'); p.pop()
            p.box(.5, .08, .55, q*.75, 1.82, -.95, .02, 'grey')
            p.beam((q*.62, 1.78, -.25), (q*.62, 2.1, -.05), .08, .12, 'grey')
        p.push(T(0, .98, -1.55) @ RY(pi)); p.plate(rrect(-.24, 0, .24, .7, .07, 3), .05, m=T(0, 0, .01), c=.01, mat='grey'); p.pop()
        # its radar: three rows of fourteen rods from a shallow box, on a trunnion frame
        with p.at(T(0, 2.42, .15)):
            p.box(3.2, .98, .34, 0, 0, -.2, .04, 'grey'); [p.beam((lerp(-1.5, 1.5, i/6), -.5, -.4), (lerp(-1.5, 1.5, i/6), .5, -.4), .05, .06, 'grey') for i in range(7)]
            for j in (-1, 0, 1):
                for i in range(14): X = lerp(-1.46, 1.46, i/13); p.lathe([(.05, 0), (.045, .3), (.03, .62), (0, .64)], X, j*.3, -.03, 'z', 7, 'dark')
        p.rail([(a*.96, 1.8, c*.96) for a, c in o[3:7]], .85, 2, 1.0)


def mk22(p, x, y, z):
    """The height-finder's `orange peel` beside the heavy anti-aircraft director's troughs."""
    with p.at(T(x, y, z)):
        n = 10; R = [[(w*q, 1.15*math.sin(a), .55*(1-math.cos(a))+.35*q*q*w) for q in (-1, -.5, 0, .5, 1)] for a in [lerp(-1.2, 1.2, i/n) for i in range(n+1)] for w in (.3*math.cos(a*1.12)**.7+.02,)]
        V = [v for r in R for v in r]+[(a, b_, c-.025) for r in R for a, b_, c in r]; o = 5*(n+1); F = [(i*5+j, i*5+j+1, (i+1)*5+j+1, (i+1)*5+j) for i in range(n) for j in range(4)]; p.add(V, F+[tuple(o+t for t in f[::-1]) for f in F], 'grey')
        p.tube([r[0] for r in R]+[r[-1] for r in reversed(R)], .02, 5, 'grey', closed=True); p.beam((0, -.5, -.12), (0, .5, -.12), .07, .1, 'grey'); p.box(.22, .34, .3, 0, 0, -.2, .03, 'grey'); p.tube([(0, -.2, -.05), (0, -.35, .5), (0, 0, .78)], .022, 5, 'grey'); p.box(.1, .16, .08, 0, 0, .8, .01, 'dark')


def stern_crane(p, x, y, z, yaw=0.0, H=9.3, L=8.0, side=1):
    """An aeroplane crane on her quarter: a leaning column of two holed plates, its back stay, a short level jib with a strut at its head."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.12, -.2), (1.12, .16), (.98, .22), (.98, .42), (0, .42)], ax='y', seg=36, mat='grey'); p.bolts(18, 1.05, 0, .16, 0, r=.028)
        def holed(a, b_, wa, wb, xs, r0, n, th=.035):
            """A plate web from a to b (z, y), its depth from wa to wb, with a row of round holes."""
            A, B = Vector((0, a[1], a[0])), Vector((0, b_[1], b_[0])); d = (B-A); l = d.length; u = d/l; v = Vector((0, -u.z, u.y)); C = []
            for i in range(n+1): t = i/n; C.append(t)
            for sx in xs:
                for i in range(n):
                    t0, t1 = i/n, (i+1)/n; tm = (t0+t1)/2; k = 16; c = A+d*tm; hw = lerp(wa, wb, tm)/2; r = min(r0, hw*.56); O_, I = [], []
                    for j in range(k):
                        q = 2*pi*j/k+pi/k; cu, cv = math.cos(q), math.sin(q); I.append(c+u*r*cu+v*r*cv); f = 1/max(abs(cu), abs(cv)); su = cu*f; sv = cv*f; tt = tm+su/(2*n); O_.append(A+d*tt+v*(lerp(wa, wb, tt)/2*sv))
                    for o in (th/2, -th/2):
                        V = [tuple(w+Vector((sx+o, 0, 0))) for w in O_+I]; F = [(j, (j+1) % k, k+(j+1) % k, k+j) for j in range(k)]; p.add(V, F if o < 0 else [f_[::-1] for f_ in F], 'grey')
                    p.tube([tuple(w+Vector((sx, 0, 0))) for w in I], .022, 4, 'grey', closed=True)
            for sg in (1, -1):                                                             # flanges, laced across
                P0, P1 = A+v*sg*wa/2, B+v*sg*wb/2; m = (xs[0]+xs[-1])/2; w = abs(xs[0]-xs[-1])+.16
                for sx in xs: p.beam(tuple(P0+Vector((sx, 0, 0))), tuple(P1+Vector((sx, 0, 0))), .13, .05, 'grey')
                for i in range(2*n): e, f_ = P0+(P1-P0)*(i/(2*n)), P0+(P1-P0)*((i+1)/(2*n)); s0 = xs[0] if i % 2 else xs[-1]; s1 = xs[-1] if i % 2 else xs[0]; p.rod(tuple(e+Vector((s0, 0, 0))), tuple(f_+Vector((s1, 0, 0))), .024, 4, 'grey')
        X = (-.42, .42)
        holed((.05, .4), (1.55, H), 1.0, 1.0, X, .27, 7); holed((1.3, H+.02), (1.55+L, H+.95), 1.02, .55, (-.38, .38), .24, 7)
        # its head and heel, the sheaves, the stay out to the bracket behind it
        for q in (-.446, .446): p.side([(.9, H-.5), (1.2, H+.62), (2.0, H+.66), (2.1, H-.45)], .05, q, mat='grey')
        for q in (-.2, .2): p.cyl(.3, .1, q, H+.72, 1.35, 'x', 20, .02, 'dark'); p.cyl(.24, .09, q, H+1.0, 1.55+L, 'x', 18, .02, 'dark'); p.rod((q, H+1.0, 1.35), (q, 3.1, -1.75), .016, 4, 'rail'); p.rod((q, H+1.02, 1.4), (q, H+1.24, 1.5+L), .014, 4, 'rail')
        for q in X: p.beam((q, .45, -.5), (q, 3.0, -1.75), .1, .16, 'grey'); p.beam((q, .42, .4), (q, 3.0, -1.75), .08, .12, 'grey') if False else p.beam((q, 1.3, .1), (q, 3.0, -1.75), .07, .1, 'grey')
        for t in (.25, .5, .75, 1): p.rod((X[0], lerp(.45, 3.0, t), lerp(-.5, -1.75, t)), (X[1], lerp(.45, 3.0, t), lerp(-.5, -1.75, t)), .03, 5, 'grey')
        p.cyl(.34, .5, 0, 3.05, -1.75, 'x', 22, .02, 'grey'); p.cyl(.26, .62, 0, 1.0, -.62, 'x', 18, .02, 'dark'); p.box(.8, .7, .7, side*.95, .8, -.45, .05, 'grey')
        z1 = 1.55+L; p.beam((0, H+.75, z1-.2), (0, H+1.35, z1+1.5), .1, .16, 'grey'); [p.beam((q*.36, H+.72, z1-.3), (0, H+1.32, z1+1.45), .05, .08, 'grey') for q in (-1, 1)]; p.cyl(.16, .1, 0, H+1.36, z1+1.52, 'x', 14, .012, 'dark')
        for zz, d in ((z1+1.62, 2.2), (z1+.2, 1.3)): p.rod((0, H+1.2 if d > 2 else H+.9, zz), (0, H-d, zz), .013, 4, 'rail'); p.box(.16, .36, .14, 0, H-d-.1, zz, .03, 'dark'); p.tube([(0, H-d-.28, zz), (0, H-d-.42, zz), (0, H-d-.52, zz+.08), (0, H-d-.42, zz+.15)], .024, 5, 'dark')
        p.rungs(0, .7, H-.3, 0, 'z-', .4, .34, .1) if False else None


# ---- her masts' gear ----------------------------------------------------------------------------------------------
def pole(p, a, b, r, n=18):
    """A mast from a to b: r is a table over its height."""
    A, B = Vector(a), Vector(b); at = lambda v: A+(B-A)*((v-A.y)/(B.y-A.y)); k = max(2, round((B.y-A.y)/2.5))
    p.loft([[tuple(at(v)+Vector((r(v)*math.cos(2*pi*j/n), 0, r(v)*math.sin(2*pi*j/n)))) for j in range(n)] for v in [lerp(A.y, B.y, i/k) for i in range(k+1)]], 'grey'); return at


def yard_on(p, v, z, hy, r=.075, drops=(.3, .46, .62, .78)):
    p.tube([(-hy, v+.05, z), (-hy*.5, v+.02, z), (0, v, z), (hy*.5, v+.02, z), (hy, v+.05, z)], r, 9, 'grey')
    for q in (-1, 1):
        p.tube([(q*.2, v-.08, z), (q*.4, v-.55, z-.05), (q*hy*.6, v-.48, z-.05), (q*hy*.96, v+.02, z)], .012, 4, 'rail'); [p.rod((q*hy*t, v+.03, z), (q*hy*t, v-.5+.4*max(0, t-.6)*2, z-.05), .009, 3, 'rail') for t in (.25, .45, .65, .85)]
        p.lathe([(.08, 0), (.08, .05), (.06, .06), (.06, .24), (.08, .25), (.08, .29), (0, .33)], q*hy*.96, v+.1, z, 'y', 12, 'glass'); p.lathe([(.09, -.03), (.09, .05), (0, .05)], q*hy*.96, v+.1, z, 'y', 12, 'grey')
        for t in drops: p.box(.06, .14, .06, q*hy*t, v-.12, z, .01, 'dark')


def sg_pole(p, x, v, z, h=6.6):
    """The surface search set on its pole, stayed to the platform's corners, the truck light's cage under it."""
    pole(p, (x, v, z), (x, v+h, z), table([(v, .13), (v+h, .1)]), 12); [p.rod((x+a*.02, v+h-1.2, z+b*.02), (x+a*.75, v+.05, z+b*.75), .014, 4, 'rail') for a in (-1, 1) for b in (-1, 1)]
    for k in range(int((h-1.6)/.36)): p.tube([(x-.16, v+.3+.36*k, z-.06), (x-.16, v+.3+.36*k, z-.2), (x+.16, v+.3+.36*k, z-.2), (x+.16, v+.3+.36*k, z-.06)], .012, 4, 'rail')
    w = v+h-1.1; o0 = [(x+.42*math.cos(t), z+.42*math.sin(t)) for t in [2*pi*k/8 for k in range(8)]]; p.prism(o0, w-.04, w, 'dark')
    for vv, s in ((w+.02, 1), (w+.45, 1.12), (w+.88, 1.22)): p.tube([(x+(a-x)*s, vv, z+(b-z)*s) for a, b in o0], .016, 5, 'grey', closed=True)
    for a, b in o0: p.rod((a, w, b), (x+(a-x)*1.22, w+.88, z+(b-z)*1.22), .014, 4, 'grey')
    for q in (-1, 1): p.lathe([(.07, 0), (.07, .16), (0, .2)], x+q*.32, w+.03, z, 'y', 10, 'glass')
    radar_sg(p, x, v+h, z, .3)


def mirror_(a): return a+[(-x, z) for x, z in reversed(a) if abs(x) > 1e-6]


def oerlikon_twin(b, g):
    """The twin 20 mm: two guns side by side on one column, a drum over each, one shield with a slot for the pair."""
    from guns import oerlikon
    ty, tz = 1.38, 0.0
    b.lathe([(0, 0), (.46, 0), (.46, .05), (.33, .09), (.22, .3), (.19, .75), (.23, .8), (.23, .92), (.15, .95), (.15, 1.1), (0, 1.1)], ax='y', seg=18, mat='grey'); b.bolts(8, .4, 0, .05, 0, r=.024); b.handwheel(.13, .26, .85, 0, ax='x', mat='dark', knob=False)
    b.box(.78, .08, .16, 0, 1.12, 0, .02, 'grey')
    for q in (-1, 1):
        b.beam((q*.37, 1.1, 0), (q*.37, ty+.08, 0), .05, .13, 'grey'); b.lathe([(.075, 0), (.075, .05), (0, .06)], q*.39, ty, 0, 'x' if q > 0 else '-x', 12, 'grey')
        b.plate([(q*.34, -.62), (q*.78, -.62), (q*.86, -.3), (q*.86, .28), (q*.58, .5), (q*.34, .5)][::q], .014, m=T(0, ty-.02, .42) @ RX(-.12), c=0, mat='grey'); b.tube([(q*.34, ty-.62, .5), (q*.78, ty-.62, .5), (q*.86, ty-.31, .46), (q*.86, ty+.26, .39), (q*.58, ty+.48, .36), (q*.34, ty+.48, .36)], .014, 5, 'grey')
        b.rod((q*.37, 1.2, .02), (q*.5, 1.05, .44), .022, 5, 'grey'); b.rod((q*.37, 1.34, .02), (q*.5, 1.64, .37), .022, 5, 'grey')
    b.plate([(-.34, -.62), (.34, -.62), (.34, -.2), (-.34, -.2)], .014, m=T(0, ty-.02, .42) @ RX(-.12), c=0, mat='grey')
    one = type(g)('one'); oerlikon(type(b)('none'), one)
    for q in (-1, 1):
        n = len(g.V); g.V += [(v[0]+q*.19, v[1], v[2]) for v in one.V]; k = [g.mats.index(m) if m in g.mats else (g.mats.append(m) or len(g.mats)-1) for m in one.mats]; g.F += [tuple(i+n for i in f) for f in one.F]; g.M += [k[m] for m in one.M]
    g.box(.62, .07, .12, 0, ty-.06, 0, .02, 'grey'); return ty, tz


KINDS.update({'t203b3': (turret8b, 3), 't152c3': (turret6, 3), 't152c2': (turret6_2, 2), 's38t': (five38t, 2), 'm38t': (five38t, 2), 'm38r': (five38r, 2), 't203p2': (turret8_2, 2), 't203p3': (turret8, 3), 'aa11': (quad11, 4), 't203r': (turret8r, 3), 's25': (five25, 1), 'aa4': (bofors4, 4), 'aa1t': (oerlikon_twin, 2)})
