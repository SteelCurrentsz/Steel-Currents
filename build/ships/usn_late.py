"""Steel Currents: Naval Battles. What the Navy's last gun cruisers carried, drawn piece by piece: the rapid-fire
8-inch triple turret, the twin 3-inch/50, the towers their directors stood on, their Mk 54, Mk 56 and Mk 63 directors
with their dishes. z forward, x to port, y up; every gun's pivot on its own centre, off the Navy's photographs of the
Des Moines and the Salem and a detailed model of the Salem looked at from every side."""
from usn_walls import *
import usn_fine as uf
import usn_cruiser as us
from usn_battleship import radar_sps6, radar_sps8


def dish(p, x, y, z, r, yaw=0.0, up=0.0, solid=True):
    """A round radar dish looking forward: its bowl, rim, ribs behind, the horn on its struts."""
    with p.at(T(x, y, z) @ RY(yaw) @ RX(-up)):
        n = 28; B = [(r*k, .32*r*k*k) for k in (0, .25, .5, .75, 1)]; p.lathe([(a, b) for a, b in B]+[(r, .32*r-.03), (r*.75, .15*r), (r*.5, .05*r), (0, -.05)], 0, 0, 0, 'z', n, 'grey'); p.ring(r, .02, 0, 0, .32*r, 'z', n, 5, 'grey')
        for k in range(8): a = 2*pi*k/8; p.beam((0, 0, -.06), (r*.92*math.cos(a), r*.92*math.sin(a), .25*r), .03, .05, 'grey')
        [p.rod((r*.8*math.cos(a), r*.8*math.sin(a), .22*r), (0, 0, r*.95), .013, 4, 'grey') for a in (.6, 2.6, 4.7)]; p.cyl(.06, .14, 0, 0, r*.95, 'z', 10, .01, 'dark'); p.cyl(.09, .3, 0, 0, -.16, 'z', 12, .01, 'grey')


# ---- the 8-inch/55 Mark 16 triple, cased rounds, ten a minute --------------------------------------------------------------
def turret8rf(b, g):
    """A long low house on a broad ring, widest abreast its guns; its face leaning back with three big canvas bags in it, a gunners' platform hung under them, three floats on each side, a boom and periscopes on its roof."""
    ty, tz = 1.42, 1.0; GX = (-1.72, 0, 1.72); H = 3.15; F0, F1 = 5.55, 3.5              # the foot and the head of her face
    fz = lambda y: lerp(F0, F1, max(0, min(1, (y-.25)/(H-.25)))); s = math.atan2(F0-F1, H-.25)
    def ring(o, y):
        f = fz(y)-o; t = y/H; half = [(3.0-.12*t-o*.5, f), (4.55-.1*t-o, -.45+.9*(1-t)*.0), (4.05-.12*t-o, -5.85+o), (3.85-.12*t-o, -6.02+o)]; return [(x, y, z) for x, z in half+[(-x, z) for x, z in reversed(half)]]
    b.loft([ring(.12, .02), ring(0, .06), ring(0, .25), ring(0, H-.06), ring(.05, H), ring(.7, H+.035)], 'grey'); b.lathe([(0, -.35), (3.98, -.35), (3.98, .03), (0, .03)], ax='y', seg=64, mat='grey'); b.lathe([(4.08, -.3), (4.08, -.22), (3.95, -.2)], ax='y', seg=64, mat='grey')
    for y in (.06, H-.02): b.tube([(x*1.002, y, z*1.001) for x, _, z in ring(.02, y)], .03, 5, 'grey', closed=True)
    A = lambda q, z: (q*(lerp(4.05, 4.55, (z+5.85)/5.4) if z < -.45 else lerp(4.55, 3.0, (z+.45)/(fz(1.2)+.45))))      # her side's half-breadth there
    ya, yb = math.atan2(.5, 5.4), math.atan2(1.55, 5.6)
    for q in (1, -1):
        side_ = lambda z, y, fwd=False: T(A(q, z)-q*.02*y, y, z) @ RY(q*(pi/2-(yb if fwd else -ya))) @ RX(-.035)
        # three oval floats on their racks down each side, their gear inside
        for z in (-1.75, -3.35, -4.9):
            with b.at(side_(z, 1.25)): hung_float(b, 1.35, 2.35) if 0 else None; b.tube(rr_(.62, 1.12, .42), .17, 8, 'canvas', closed=True); [b.tube([(e*.7, .5*k, .02), (e*.4, .5*k, .05)], .03, 5, 'grey') for e in (-1, 1) for k in (-1, 1)]; [b.beam((-.5, v, .0), (.5, v, .0), .05, .06, 'wood') for v in (-.6, .0, .6)]; b.lathe([(.09, 0), (.09, .6), (0, .62)], -.18, -.3, .06, 'y', 8, 'grey'); b.lathe([(.09, 0), (.09, .5), (0, .52)], .2, .15, .06, 'y', 8, 'grey'); b.beam((-.55, .98, -.1), (.55, .98, -.1), .06, .08, 'grey')
        # the pointers' and trainers' round sight ports, the hood over them; her door, its step; a long bin before it
        for z, y in ((.35, 1.95), (.95, 1.35)):
            with b.at(side_(z, y, True)): b.cyl(.24, .3, 0, 0, .1, 'z', 20, .02, 'grey'); b.cyl(.16, .02, 0, 0, .26, 'z', 18, .005, 'glass'); b.ring(.235, .02, 0, 0, .245, 'z', 18, 4, 'grey')
        with b.at(side_(.0, 2.62, True)): b.box(1.5, .1, .34, 0, 0, .15, .02, 'grey')
        with b.at(side_(1.95, 1.05, True)): b.door(0, -.75, .0, 'z+', .8, 1.62); b.box(1.0, .06, .5, 0, -.88, .24, .02, 'grey'); [b.tube([(e*.2, -.9, .42), (e*.2, -1.55, .42)], .02, 5, 'rail') for e in (-1, 1)]; [b.rod((-.2, -1.1-.22*k, .42), (.2, -1.1-.22*k, .42), .014, 4, 'rail') for k in range(3)]
        with b.at(side_(3.5, .62, True)): b.box(1.7, .5, .42, 0, 0, .23, .03, 'grey'); b.box(1.74, .05, .46, 0, .27, .23, .015, 'grey'); [b.cube(.05, .5, .03, e, 0, .45, 'grey') for e in (-.6, 0, .6)]
        # ladder up the corner of her face, the handrail round her roof
        L0, L1 = Vector((q*2.86, .3, fz(.3)+.12)), Vector((q*2.74, H, fz(H)+.12)); n = 9; [b.tube([tuple(L0+Vector((e*.19, 0, 0))), tuple(L1+Vector((e*.19, 0, 0)))], .022, 5, 'rail') for e in (-1, 1)]; [b.rod(tuple(L0.lerp(L1, (k+.5)/n)-Vector((.19, 0, 0))), tuple(L0.lerp(L1, (k+.5)/n)+Vector((.19, 0, 0))), .015, 4, 'rail') for k in range(n)]
        r = [(q*2.6, H+.2, fz(H)-.18), (q*4.3, H+.2, -.4), (q*3.78, H+.2, -5.7)]; b.tube(r, .018, 5, 'rail'); [b.rod((x, H, z), (x, H+.2, z), .014, 4, 'rail') for x, z in [(lerp(a[0], c[0], k/4), lerp(a[2], c[2], k/4)) for a, c in zip(r, r[1:]) for k in range(5)]]
        # her sight's covered hood on the fore corner of her roof, the slim periscope mast behind it, vents
        b.lathe([(.2, 0), (.2, .06), (.11, .12), (.1, .5), (.17, .56), (.17, .8), (0, .86)], q*2.95, H, 1.9, 'y', 16, 'grey'); b.side([(1.72, H+.62), (2.12, H+.62), (2.28, H+.95), (2.1, H+1.22), (1.8, H+1.25), (1.66, H+.98)], .34, q*2.95, mat='grey', c=.05); b.cube(.24, .2, .02, q*2.95, H+.94, 2.22, 'glass')
        b.box(.3, .28, .3, q*1.9, H+.15, -2.9, .03, 'grey'); b.box(.16, .95, .16, q*1.9, H+.75, -2.9, .02, 'grey'); b.lathe([(.12, 0), (.02, .3), (0, .3)], q*1.9, H+1.22, -2.9, 'y', 4, 'grey')
        for x, z in ((2.9, -3.6), (3.2, -3.4), (2.6, -4.7)): b.lathe([(.14, 0), (.04, .3), (0, .3)], q*x, H+.02, z, 'y', 10, 'grey')
        with b.at(T(q*2.5, .35, -6.02) @ RY(pi)): b.door(0, 0, 0, 'z+', .7, 1.5)
        with b.at(T(q*.95, 1.9, -6.02) @ RY(pi)): louvre(b, 1.0, .7, 6)
        with b.at(T(q*3.4, .5, -6.05) @ RY(pi)): b.rungs(0, 0, 2.6, 0, 'z+', .4, .32, .12)
    for z in (1.6, -.6, -2.6, -4.6): b.box(8.0-abs(z)*.18, .02, .12, 0, H+.034, z, .006, 'grey')
    # the boom for shifting her guns' gear, folded on its tripod
    f = [(0, H+.62, -1.5), (1.45, H+.12, .9), (-1.45, H+.12, .9), (0, H+.14, -4.1)]; b.box(.42, .5, .3, 0, H+.35, -1.5, .03, 'grey'); [b.beam(f[0], e, .13, .13, 'grey') for e in f[1:]]; [b.box(.36, .2, .36, x, H+.1, z, .03, 'grey') for x, _, z in f[1:]]
    # the three bags in her face, laced to it; the ladders between; the platform under her guns
    Fp = lambda x, v, out=0.0: (x, .25+v*math.cos(s)+out*math.sin(s), F0-v*math.sin(s)+out*math.cos(s)); hv = (H-.25)/math.cos(s)
    for x in GX:
        rows = []
        for j in range(12):
            t = j/11; v = lerp(.12, hv-.1, t); bel = .08+(.95*math.sin(pi*(.02+.94*t)**.8)**.8)*(1+.05*math.cos(9*pi*t)); w = .66-.1*abs(2*t-1)**3
            rows.append([Fp(x+w*k, v, bel*(1-abs(k)**2.4*.96)-.02) for k in (-1, -.88, -.62, -.3, 0, .3, .62, .88, 1)])
        V = [p for r in rows for p in r]; b.add(V, [(j*9+i, j*9+i+1, (j+1)*9+i+1, (j+1)*9+i) for j in range(11) for i in range(8)], 'dark'); b.tube([Fp(x+q*(.66-.1*abs(2*t-1)**3), lerp(.12, hv-.1, t), .02) for q, ts in ((1, (0, .25, .5, .75, 1)), (-1, (1, .75, .5, .25, 0))) for t in ts], .035, 5, 'grey', closed=True)
    for x in (-.86, .86): [b.tube([Fp(x+e*.14, .1, .1), Fp(x+e*.14, hv, .1)], .018, 5, 'rail') for e in (-1, 1)]; [b.rod(Fp(x-.14, .2+.33*k, .1), Fp(x+.14, .2+.33*k, .1), .013, 4, 'rail') for k in range(10)]
    y = -.12; o = [(3.15, 4.9), (2.95, 6.9), (-2.95, 6.9), (-3.15, 4.9)]; b.prism(o, y-.06, y, 'grey'); [b.beam((x, y-.12, 4.4), (x, y-.12, 6.85), .08, .12, 'grey') for x in (-2.6, -.86, .86, 2.6)]; [b.rod((x, y-.75, 3.95), (x, y-.15, 6.5), .05, 6, 'grey') for x in (-2.6, -.86, .86, 2.6)]
    q_ = [(3.1, 5.1), (2.9, 6.85)]; [(b.tube([(e*x, y+v, z) for x, z in q_], .018, 5, 'rail'), [b.rod((e*x, y, z), (e*x, y+1.0, z), .02, 5, 'rail') for x, z in q_]) for e in (-1, 1) for v in (.5, 1.0)]
    for x0, x1 in ((-2.85, -2.1), (-1.32, -.42), (.42, 1.32), (2.1, 2.85)): [b.tube([(x0, y+v, 6.86), (x1, y+v, 6.86)], .018, 5, 'rail') for v in (.32, .62)]; [b.rod((x, y, 6.86), (x, y+.62, 6.86), .018, 5, 'rail') for x in (x0, x1)]
    [(b.box(.05, .95, 1.8, e*3.12, y+.42, 5.85, .01, 'grey')) for e in (-1, 1)]
    for x in GX:
        g.lathe([(0, .6), (.4, .6), (.4, 3.0), (.44, 3.02), (.44, 3.7), (.38, 3.86), (.33, 3.9), (.31, 5.2), (.265, 5.3), (.22, 7.6), (.17, 10.2), (.2, 10.42), (.2, 10.62), (.18, 10.72), (.105, 10.72), (.1, 10.5), (.1, 9.9), (0, 9.9)], x, ty, tz, 'z', 26, 'grey'); [g.ring(r, .022, x, ty, tz+z, 'z', 24, 5, 'grey') for r, z in ((.445, 3.35), (.315, 5.18), (.2, 10.52))]
    return ty, tz


def rr_(w, h, r, n=6): return [(cx+r*math.cos(a+pi/2*i/n), cy+r*math.sin(a+pi/2*i/n), 0) for cx, cy, a in ((w-r, h-r, 0), (-w+r, h-r, pi/2), (-w+r, -h+r, pi), (w-r, -h+r, 3*pi/2)) for i in range(n+1)]


# ---- the twin 3-inch/50, Mark 27 and 33 ----------------------------------------------------------------------------------------
def three50f(b, g):
    """Two guns well apart on one open carriage, each with its own loading machine; the trainers' seats outboard, ready rounds in their racks, a radar dish over the left-hand gun."""
    ty, tz = 1.92, .1; X = .82
    b.lathe([(0, 0), (1.5, 0), (1.5, .08), (1.3, .14), (1.22, .3), (1.32, .34), (1.32, .46), (0, .46)], ax='y', seg=40, mat='grey'); b.bolts(24, 1.4, 0, .08, 0, r=.026)
    b.plate(rrect(-1.95, -1.7, 1.95, 1.0, .5, 4), .07, m=T(0, .5, 0) @ RX(-pi/2), c=.01, mat='grey') if 0 else b.prism([(1.2, -1.75), (2.0, -1.2), (2.0, .5), (1.2, 1.05), (-1.2, 1.05), (-2.0, .5), (-2.0, -1.2), (-1.2, -1.75)][::-1], .46, .53, 'grey')
    for q in (-1, 1):
        for e in (-.47, .47): b.side([(-.62, .5), (.5, .5), (.34, 1.35), (.24, ty+.22), (-.16, ty+.22), (-.4, 1.4)], .1, q*X+e*.88, mat='grey', c=.02); b.cyl(.17, .14, q*X+e*1.02, ty, tz, 'x', 18, .02, 'grey')
        b.box(.5, .62, .6, q*X, .84, -.35, .04, 'grey'); b.box(.36, .34, .4, q*X, .72, .45, .04, 'grey')
        # the trainer's place: drive box, handles, seat, open ring sight; a guard rail round him
        x = q*1.62; b.box(.34, .62, .5, x-q*.05, .95, .12, .05, 'grey'); b.cyl(.13, .34, x, 1.42, .2, 'x', 14, .02, 'grey'); b.tube([(x-.16, 1.42, .32), (x-.16, 1.5, .5), (x+.16, 1.5, .5), (x+.16, 1.42, .32)], .02, 5, 'dark'); b.lathe([(.19, 0), (.21, .04), (0, .07)], x, .98, -.62, 'y', 14, 'dark'); b.rod((x, .53, -.62), (x, .98, -.62), .045, 8, 'grey'); b.box(.3, .34, .05, x, 1.3, -.82, .02, 'dark')
        b.beam((x, 1.6, .15), (x, 2.12, .1), .06, .06, 'grey'); b.beam((q*1.3, 2.1, .1), (x+q*.14, 2.1, .1), .05, .06, 'grey'); [b.ring(r, .009, x, 2.1, .34, 'z', 16, 4, 'dark') for r in (.07, .15)]; b.beam((x-.15, 2.1, .34), (x+.15, 2.1, .34), .01, .01, 'dark')
        b.tube([(q*1.98, .53, .48), (q*1.98, 1.35, .48), (q*1.98, 1.35, -1.15), (q*1.98, .53, -1.15)], .024, 6, 'rail'); b.tube([(q*1.98, .95, .48), (q*1.98, .95, -1.15)], .018, 5, 'rail')
        # ready rounds stood in a rack behind the loaders
        b.box(.9, .06, .42, q*1.0, .56, -1.42, .02, 'grey'); [b.lathe([(.055, 0), (.055, .5), (.04, .55), (.04, .72), (0, .86)], q*(.66+.17*k), .58, -1.42, 'y', 8, 'brass' if k % 2 else 'dark') for k in range(5)]; b.tube([(q*.58, 1.0, -1.62), (q*1.44, 1.0, -1.62), (q*1.44, .58, -1.62)], .016, 4, 'rail')
    b.box(.55, .9, .7, 0, .95, -.55, .05, 'grey'); b.box(.42, .5, .3, 0, 1.52, -.42, .04, 'grey'); b.cyl(.09, 1.3, 0, 1.1, .15, 'x', 12, .01, 'grey'); [b.cube(.16, .1, .02, .0, 1.6-.18*k, -.26, 'dark') for k in range(2)]
    for q in (-1, 1):
        x = q*X; g.box(.4, .34, 1.5, x, ty, -.35, .05, 'grey'); g.box(.3, .2, 1.35, x, ty-.3, .35, .04, 'grey'); g.cyl(.075, 1.2, x, ty+.24, .45, 'z', 12, .01, 'grey'); g.lathe([(.2, .4), (.2, 1.0), (.17, 1.06), (.13, 1.1), (.115, 1.5), (.13, 1.52), (.13, 1.72), (.105, 1.76), (.08, 3.1), (.1, 3.16), (.1, 3.3), (.085, 3.33), (.04, 3.33), (.038, 3.1), (0, 3.1)], x, ty, tz, 'z', 18, 'grey')
        # the loading machine at its breech: the turning hopper, the drums, the tray, the crews' shields
        g.box(.62, .55, .62, x, ty+.18, -1.0, .05, 'grey'); [g.cyl(.2, .46, x+e*.36, ty+.28, -.98, 'z', 16, .02, 'grey') for e in (-1, 1)]; [g.cyl(.045, .5, x+e*.36+.12*math.cos(a), ty+.28+.12*math.sin(a), -1.0, 'z', 8, .005, 'brass') for e in (-1, 1) for a in (0, 1.57, 3.14, 4.71)]; g.box(.3, .12, .6, x, ty-.05, -1.5, .02, 'grey'); g.box(.26, .2, .3, x, ty+.52, -.8, .03, 'grey'); g.beam((x+q*.32, ty+.1, -.7), (x+q*.5, ty+.35, -1.25), .05, .05, 'dark')
    dish(g, -X+.0, ty+.86, .55, .4); g.beam((-X, ty+.3, .1), (-X, ty+.8, .3), .09, .09, 'grey')
    return ty, tz


# ---- directors -------------------------------------------------------------------------------------------------------------------------
def mk56(p, x, y, z, fd=1):
    """The Mk 56: an open tub on its pedestal, two men's hatches in its roof, the big dish between two arms over it."""
    with p.at(T(x, y, z) @ RY(0 if fd > 0 else pi)):
        p.lathe([(.95, 0), (.95, .1), (.72, .16), (.72, .34), (0, .34)], ax='y', seg=30, mat='grey'); o = [(1.25, -.9), (1.35, -.3), (1.35, .5), (.95, 1.05), (-.95, 1.05), (-1.35, .5), (-1.35, -.3), (-1.25, -.9)]; r = lambda y_, k: [(a*k, y_, b*k) for a, b in o]; p.loft([r(.34, .84), r(.5, 1), r(1.25, 1), r(1.36, .92)], 'grey'); p.tube(r(1.25, 1.005), .025, 5, 'grey', closed=True)
        for q in (-1, 1): p.lathe([(.3, 0), (.3, .16), (.26, .2), (0, .2)], q*.62, 1.35, -.3, 'y', 18, 'grey'); p.box(.3, .42, .32, q*.62, 1.7, .25, .04, 'grey'); p.cube(.2, .12, .02, q*.62, 1.74, .42, 'glass'); p.side([(-.2, 1.3), (.24, 1.3), (.14, 2.15), (-.06, 2.15)], .1, q*.25, mat='grey', c=.02); p.cyl(.2, .9, q*1.65, .85, .1, 'x', 16, .03, 'grey')
        p.tube([(1.2, 1.36, -.8), (1.2, 1.95, -.8), (-1.2, 1.95, -.8), (-1.2, 1.36, -.8)], .02, 5, 'rail'); dish(p, 0, 2.12, .15, .82, 0, .12)


def mk63(p, x, y, z, yaw=0.0):
    """The Mk 63's man-aimed director behind its low shield."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.36, 0), (.36, .06), (.2, .12), (.18, .95), (.26, 1.0), (0, 1.02)], ax='y', seg=20, mat='grey'); p.box(.7, .5, .4, 0, 1.28, .05, .05, 'grey'); p.box(.34, .26, .5, 0, 1.68, .1, .04, 'grey'); p.cube(.22, .14, .02, 0, 1.68, .36, 'glass')
        for q in (-1, 1): p.tube([(q*.35, 1.3, -.1), (q*.55, 1.3, -.4), (q*.55, 1.3, -.7)], .025, 6, 'dark'); p.cyl(.12, .3, q*.48, 1.5, .1, 'z', 14, .02, 'grey')
        p.lathe([(.18, 0), (.2, .04), (0, .07)], 0, .62, -.6, 'y', 14, 'dark'); p.rod((0, .3, -.15), (0, .62, -.6), .04, 6, 'grey')


def mk54(p, y, z, r, fd=1):
    """The main battery's director on the head of its cone: a faceted house with the rangefinder's arms, the Mk 13's scanner turned over it."""
    with p.at(T(0, y, z) @ RY(0 if fd > 0 else pi)):
        p.lathe([(r+.25, 0), (r+.3, .1), (r+.3, .22), (r-.05, .3)], ax='y', seg=44, mat='grey'); o = [(1.0, -1.4), (1.45, -.8), (1.45, .7), (.85, 1.55), (-.85, 1.55), (-1.45, .7), (-1.45, -.8), (-1.0, -1.4)]; R = lambda y_, k: [(a*k, y_, b*k) for a, b in o]; p.loft([R(.28, .92), R(.36, 1), R(1.55, 1), R(1.68, .9)], 'grey'); [p.tube(R(v, 1.005), .022, 4, 'grey', closed=True) for v in (.4, 1.52)]
        for q in (-1, 1): p.cyl(.27, .8, q*1.8, 1.0, .05, 'x', 20, .03, 'grey'); p.cyl(.2, .03, q*2.2, 1.0, .05, 'x', 18, .005, 'dark'); p.cube(.36, .24, .03, q*.45, 1.15, 1.56, 'glass'); p.cube(.44, .05, .18, q*.45, 1.32, 1.62, 'grey'); p.push(T(q*.55, 1.69, -.5) @ RX(-pi/2)); uf.lid(p, .5, .5, .05, ((q, 0),), -q); p.pop()
        g_ = [(1.1, 1.68, -1.2), (1.35, 1.68, .5)]; [(p.tube([(q*a, h+.75, c) for a, h, c in g_], .018, 5, 'rail'), [p.rod((q*a, h, c), (q*a, h+.75, c), .016, 4, 'rail') for a, h, c in g_]) for q in (-1, 1)]
        p.lathe([(.4, 1.66), (.4, 1.8), (.26, 1.9), (.24, 2.35), (.34, 2.4), (.34, 2.5), (0, 2.5)], ax='y', seg=20, mat='grey'); p.box(.5, .4, .7, 0, 2.62, -.1, .04, 'grey')
        q_ = [[(x, 2.95+.26*math.cos(a)*(1-(x/1.25)**2*.35), .35-.42*math.sin(a)*.0+.22*math.sin(a)-.28*(x/1.25)**2) for a in [2*pi*k/16 for k in range(16)]] for x in [lerp(-1.25, 1.25, i/12) for i in range(13)]]; p.loft(q_, 'grey'); p.beam((0, 2.7, .1), (0, 2.9, .3), .2, .2, 'grey')


def cone_tower(p, y0, z, y1, r0, r1, laps=5, rungs=pi):
    """The tall plated cone her main battery's director stands on."""
    R = lambda v: lerp(r0, r1, (v-y0)/(y1-y0)); p.lathe([(r0+.12, 0), (r0+.12, .1), (r0, .2)]+[(R(lerp(y0, y1, k/6)), lerp(y0, y1, k/6)-y0) for k in range(1, 6)]+[(r1, y1-y0-.7), (r1+.32, y1-y0)], 0, y0, z, 'y', 48, 'grey'); [p.tube([(R(v)*1.004*math.sin(a), v, z+R(v)*1.004*math.cos(a)) for a in [2*pi*k/40 for k in range(40)]], .02, 4, 'grey', closed=True) for v in [lerp(y0, y1, (k+1)/(laps+1)) for k in range(laps)]]
    for k in range(6):
        with p.at(T(0, 0, z) @ RY(2*pi*k/6+.3)): p.beam((0, y0+.2, R(y0+.2)+.004), (0, y1-.75, R(y1-.75)+.004), .012, .1, 'grey')
    a = Vector((0, y0+.4, R(y0)+.02)); c = Vector((0, y1-.1, R(y1)+.1))
    with p.at(T(0, 0, z) @ RY(rungs)): [p.tube([tuple(a.lerp(c, t)+Vector((e*.2, 0, .13))) for t in (0, 1)], .018, 4, 'rail') for e in (-1, 1)]; n = int((y1-y0)/.36); [p.rod(tuple(a.lerp(c, k/n)+Vector((-.2, 0, .13))), tuple(a.lerp(c, k/n)+Vector((.2, 0, .13))), .013, 4, 'rail') for k in range(n)]
    for v, b in ((.3, .8), (.3, -.8), (.62, 1.4), (.62, -1.4)):
        h = lerp(y0, y1, v)
        with p.at(T(0, h, z) @ RY(b)): p.port(0, 0, R(h)-.01, 'z+', .16)


KINDS = {'t203rf': (turret8rf, 3), 'dp76f': (three50f, 2)}
