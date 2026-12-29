"""What the Royal Navy's destroyers of the thirties have in common, drawn once: the 4.7-inch in its open-backed shield on the CP XVIII
and the twin on the CP XIX, the quadruple tubes, the director tower and its rangefinder, the depth charge gear, the lamps, the
Carley floats and lockers. Off photographs of the class and pictures of older models of them. Metres: x to port, z ahead, y up."""
from zerstoerer import *
import royalnavy as rn
from raiders import *
from royalnavy import quad05, carley, lamp44


def plate2(b, V, th=.03, mat='grey'):
    """A flat plate with both its faces, the second set in by its thickness along its normal."""
    A = [Vector(v) for v in V]; n = (A[1]-A[0]).cross(A[2]-A[0]).normalized()*th; b.add([tuple(v) for v in A], [tuple(range(len(A)))], mat); b.add([tuple(v-n) for v in A], [tuple(range(len(A)))[::-1]], mat)


def qf47(b, g):
    """The 4.7-inch Mark IX single on its CP XVIII mounting."""
    ty, tz, L_ = 1.42, .1, 4.1; pr = [(.98, .32), (.72, 2.24), (-.66, 2.38), (-.68, .32)]; wx = lambda z: lerp(1.42, 1.56, max(0, min(1, (.98-z)/1.64))); sl = .42
    b.lathe([(0, 0), (1.12, 0), (1.12, .06), (1.0, .1), (1.0, .2), (1.08, .22), (1.08, .3), (0, .3)], ax='y', seg=44, mat='grey'); b.bolts(24, 1.06, 0, .06, 0, r=.018); fl = [(1.36, .92), (1.5, -.62), (.95, -1.15), (-.95, -1.15), (-1.5, -.62), (-1.36, .92)]; b.prism(fl, .28, .33, 'dark')
    for q in (1, -1):
        s = [(q*wx(z), y, z) for z, y in pr]; [b.add([(x-q*d, y, z) for x, y, z in s], [(0, 1, 2, 3)[::(1 if (q > 0) == (d == 0) else -1)]], 'grey') for d in (0, .03)]; b.tube(s, .018, 5, 'grey', closed=True)
        for d in (0, .035):                                                                                # her face either side of the gun's slot, a port in each half
            f = lambda y: .98-(y-.32)*.26/1.92-d; xx = [sl, .72, 1.16, wx(.8)-.004]; yy = [.32, 1.56, 2.06, 2.24]
            V = [(q*x, y, f(y)) for y in yy for x in xx]; F = [(4*j+i, 4*j+i+1, 4*j+i+5, 4*j+i+4) for j in range(3) for i in range(3) if (i, j) != (1, 1)]; b.add(V, F if (q > 0) == (d == 0) else [k[::-1] for k in F], 'grey')
        c = [(q*x, y, f(y)+.02) for x, y in ((.72, 1.56), (1.16, 1.56), (1.16, 2.06), (.72, 2.06))]; b.tube(c, 1, mat='grey', closed=True, sq=(.05, .07))
        b.push(T(q*1.2, 1.81, .84) @ RY(-q*.5)); b.box(.4, .5, .03, q*.2, 0, .02, .012, 'grey'); b.tube([(q*.1, -.14, .035), (q*.1, -.14, .08), (q*.1, .14, .08), (q*.1, .14, .035)], .01, 4, 'rail'); b.pop(); [b.cyl(.018, .1, q*1.18, y, .82, 'y', 7, .003, 'dark') for y in (1.66, 1.95)]
        # the cheeks of the slot, carried back to the trunnions
        plate2(b, [(q*sl, .32, .97), (q*sl, 2.24, .71), (q*(sl+.02), 2.27, .25), (q*(sl+.02), .34, .45)][::q], .03)
        [b.lathe([(.016, 0), (.012, .012), (0, .014)], q*wx(z), y, z, 'x' if q > 0 else '-x', 5, 'grey') for y in (.4, 1.3, 2.2) for z in (.6, .2, -.2, -.58)]; b.tube([(q*wx(-.66), .4, -.7), (q*(wx(-.66)+.03), .4, -.76), (q*(wx(-.66)+.03), 2.3, -.74), (q*wx(-.66), 2.3, -.68)], .016, 5, 'grey'); [b.box(.08, .05, .1, q*(wx(-.6)+.02), y, -.7, .01, 'grey') for y in (.6, 1.15, 1.7, 2.2)]
        b.push(T(q*(wx(-.4)+.004), 1.32, -.4) @ RY(q*pi/2)); b.box(.12, .16, .06, 0, 0, .03, .015, 'dark'); b.pop()
    # the roof in two, the slot before between them, its edge angle; the back plate cut away for the crew
    for d in (0, .03): V = [(-wx(.72), 2.24-d, .72), (-sl, 2.24-d, .72), (-sl, 2.285-d, .28), (sl, 2.285-d, .28), (sl, 2.24-d, .72), (wx(.72), 2.24-d, .72), (wx(-.66), 2.38-d, -.66), (-wx(-.66), 2.38-d, -.66)]; b.add(V, [tuple(range(8)) if not d else tuple(range(8))[::-1]], 'grey')
    b.tube([(-1.5, 2.44, -.6), (1.5, 2.44, -.6)], .02, 6, 'grey'); [b.box(.05, .08, .05, x, 2.4, -.6, .01, 'grey') for x in (-1.4, -.7, 0, .7, 1.4)]
    k = [(-1.56, 2.36), (-1.56, .33), (-1.42, .33), (-1.42, 1.35), (-1.0, 2.12), (1.0, 2.12), (1.42, 1.35), (1.42, .33), (1.56, .33), (1.56, 2.36)]
    for d in (0, .025):
        V = [(x, y, -.67+d) for x, y in k]; F = [(0, 1, 2, 3), (0, 3, 4), (0, 4, 5, 9), (9, 5, 6), (9, 6, 7, 8)]; b.add(V, F if d else [f[::-1] for f in F], 'grey')
    b.tube([(x, y, -.66) for x, y in k[2:8]], .018, 5, 'grey')
    # the carriage: two brackets on the turntable, the layer's and trainer's seats, their wheels and sights
    for q in (1, -1):
        b.side([(-.62, .3), (.55, .3), (.34, 1.2), (.28, ty+.18), (-.02, ty+.22), (-.16, ty), (-.3, 1.0)], .07, q*.33, mat='grey'); b.lathe([(.14, 0), (.14, .1), (.08, .13), (0, .13)], q*.36, ty, tz, 'x' if q > 0 else '-x', 16, 'dark'); b.box(.26, .34, .34, q*.62, 1.08, .3, .03, 'grey'); b.handwheel(.17, q*.62, 1.2, .06, ax='z', mat='dark'); b.handwheel(.13, q*.86, 1.0, .1, ax='z', mat='dark')
        b.tube([(q*.95, .33, -.2), (q*.95, .74, -.2)], .035, 7, 'grey'); b.lathe([(0, 0), (.17, .01), (.18, .04), (.16, .06), (0, .05)], q*.95, .74, -.2, 'y', 16, 'dark'); b.box(.2, .16, .34, q*.92, 1.8, .42, .03, 'dark'); b.cyl(.045, .4, q*.92, 1.82, .52, 'z', 12, .006, 'dark'); b.beam((q*.36, ty+.12, .2), (q*.86, 1.72, .32), .05, .06, 'grey')
        b.rod((q*.5, .33, .5), (q*.42, 1.1, .3), .03, 6, 'grey')
    b.box(.5, .3, .5, 0, .48, -.1, .03, 'grey')
    # the gun: jacket and cradle, breech with its ring and rammer over a loading tray
    g.box(.4, .36, 1.3, 0, ty-.03, .1, .05, 'grey'); g.box(.42, .46, .5, 0, ty, -.86, .05, 'dark'); g.box(.12, .26, .16, .22, ty+.02, -1.05, .02, 'grey'); g.box(.3, .22, .34, .04, ty+.34, -.9, .03, 'grey'); g.cyl(.05, .7, -.1, ty+.42, -.95, 'z', 10, .008, 'dark'); [g.cyl(.05, 1.5, x, ty-.23, .42, 'z', 12, .008, 'grey') for x in (-.1, .1)]; g.box(.3, .2, .3, 0, ty-.24, 1.12, .03, 'grey')
    g.side([(-1.1, ty-.28), (-1.1, ty-.42), (-1.75, ty-.42), (-2.25, ty-.2), (-2.3, ty-.08), (-1.72, ty-.26)], .34, -.02, mat='grey'); g.lathe([(.1, -2.35), (.11, -2.35), (.11, -1.2), (.1, -1.2)], .2, ty-.02, 0, 'z', 12, 'grey'); g.rod((-.22, ty+.1, -1.0), (-.22, ty+.1, -1.7), .025, 6, 'grey')
    g.box(sl*2-.1, .74, .03, 0, ty+.36, .52, .01, 'grey', RX(-.12))                                     # the shutter that rides up with her in the slot
    barrel(g, 0, ty, tz, [(.2, .4), (.2, .95), (.165, 1.0), (.158, 2.0), (.125, 2.06), (.1, 3.55), (.098, 3.8), (.112, 3.9), (.112, L_)], .06, L_, 26); return ty, tz


def qf47t(b, g):
    """The twin 4.7-inch Mark XII on its CP XIX mounting: a broad open-backed gunhouse, its face in two slopes, a slot for each gun."""
    ty, tz, L_, X = 1.42, .15, 4.25, .49; pr = [(1.32, .32), (1.2, 1.12), (.62, 2.26), (-1.02, 2.4), (-1.08, .32)]; W = lambda z: lerp(1.5, 1.68, max(0, min(1, (1.32-z)/1.3)))
    b.lathe([(0, 0), (1.4, 0), (1.4, .06), (1.28, .1), (1.28, .2), (1.36, .22), (1.36, .3), (0, .3)], ax='y', seg=48, mat='grey'); b.bolts(30, 1.34, 0, .06, 0, r=.018); fl = [(1.44, 1.24), (1.64, .1), (1.64, -1.0), (1.2, -1.7), (-1.2, -1.7), (-1.64, -1.0), (-1.64, .1), (-1.44, 1.24)]; b.prism(fl, .28, .33, 'dark'); b.tube([(x, .305, z) for x, z in fl], .02, 5, 'grey', closed=True)
    fz = lambda y, d=0.0: (lerp(1.32, 1.2, (y-.32)/.8) if y < 1.12 else lerp(1.2, .62, (y-1.12)/1.14))-d; i0, i1 = X-.24, X+.24                     # the slots' edges
    for q in (1, -1):
        s = [(q*W(z), y, z) for z, y in pr]; [b.add([(x-q*d, y, z) for x, y, z in s], [tuple(range(5))[::(1 if (q > 0) == (d == 0) else -1)]], 'grey') for d in (0, .03)]; b.tube(s, .018, 5, 'grey', closed=True)
        for d in (0, .035):
            f = lambda v, up: [(q*x, y, fz(y, d)) for y in v for x in up]; yy = [.32, 1.12, 1.62, 2.06, 2.26]; xx = [i1, .92, 1.34, 1.52]; V = f(yy, xx); V = [(q*W(z) if k % 4 == 3 else x, y, z) for k, (x, y, z) in enumerate(V)]
            F = [(4*j+i, 4*j+i+1, 4*j+i+5, 4*j+i+4) for j in range(4) for i in range(3) if (i, j) != (1, 2)]; b.add(V, F if (q > 0) == (d == 0) else [k[::-1] for k in F], 'grey')
            V = [(q*x, y, fz(y, d)) for y in (.32, 1.12, 2.26) for x in (0, i0)]; F = [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(2)]; b.add(V, F if (q > 0) == (d == 0) else [k[::-1] for k in F], 'grey')
            V = [(q*x, y, fz(y, d)) for y in (.32, .8) for x in (i0, i1)]; b.add(V, [(0, 1, 3, 2)] if (q > 0) == (d == 0) else [(2, 3, 1, 0)], 'grey')
        c = [(q*x, y, fz(y)+.02) for x, y in ((.92, 1.62), (1.34, 1.62), (1.34, 2.06), (.92, 2.06))]; b.tube(c, 1, mat='grey', closed=True, sq=(.05, .07)); b.push(T(q*1.36, 1.84, 1.0) @ RY(-q*.5)); b.box(.42, .46, .03, q*.2, 0, 0, .012, 'grey'); b.tube([(q*.1, -.14, .02), (q*.1, -.14, .07), (q*.1, .14, .07), (q*.1, .14, .02)], .01, 4, 'rail'); b.pop()
        for x in (i0, i1): plate2(b, [(q*x, .8, 1.2), (q*x, 1.12, 1.18), (q*x, 2.25, .6), (q*x, 2.3, -.1), (q*x, .8, .5)][::q if x == i1 else -q], .025)
        [b.lathe([(.016, 0), (.012, .012), (0, .014)], q*(W(z)+.001), y, z, 'x' if q > 0 else '-x', 5, 'grey') for y in (.42, 1.1) for z in (1.1, .6, .1, -.4, -.9)]; [b.lathe([(.016, 0), (.012, .012), (0, .014)], q*(W(z)+.001), 2.16, z, 'x' if q > 0 else '-x', 5, 'grey') for z in (.4, -.1, -.6)]
        b.push(T(q*(W(-.3)+.004), 0, -.35) @ RY(q*pi/2)); b.door(0, .42, 0, 'z+', .56, 1.45) if False else b.box(.6, .3, .06, 0, 1.75, .02, .02, 'grey'); b.pop(); b.tube([(q*(W(0)+.05), 1.35, .5), (q*(W(0)+.07), 1.35, .5), (q*(W(0)+.07), 1.35, -.7), (q*(W(0)+.03), 1.35, -.7)], .016, 5, 'rail')
        # inside: the carriage's brackets, the seats, sights and wheels of the layer and the trainer, the hoist between the guns' tails
        for x in (X-.31, X+.31): b.side([(-.55, .3), (.5, .3), (.34, 1.2), (.3, ty+.14), (.0, ty+.18), (-.14, ty), (-.26, 1.0)], .06, q*x, mat='grey')
        b.tube([(q*1.22, .33, -.1), (q*1.22, .76, -.1)], .035, 7, 'grey'); b.lathe([(0, 0), (.17, .01), (.18, .04), (.16, .06), (0, .05)], q*1.22, .76, -.1, 'y', 16, 'dark'); b.handwheel(.17, q*1.12, 1.2, .42, ax='z', mat='dark'); b.box(.2, .16, .34, q*1.13, 1.84, .5, .03, 'dark'); b.box(.3, .5, .3, q*1.14, .62, .55, .03, 'grey')
        b.box(.42, .5, .8, q*1.2, .6, -.95, .03, 'grey'); [b.lathe([(.055, 0), (.058, .3), (.045, .44), (0, .5)], q*(1.06+.14*k), .86, -1.2+.17*j, 'y', 8, 'brass') for k in range(3) for j in range(3)]
        b.tube([(q*1.1, .33, -1.66), (q*1.1, 1.25, -1.66), (q*1.58, 1.25, -1.06), (q*1.58, .33, -1.06)], .02, 5, 'rail')
    # the roof, notched for the guns at their steepest, its edge angle, the hoods of its sights and its vent
    for d in (0, .03):
        V = [(-W(.62), 2.26-d, .62), (-i1, 2.26-d, .62), (-i1, 2.3-d, .1), (-i0, 2.3-d, .1), (-i0, 2.26-d, .62), (i0, 2.26-d, .62), (i0, 2.3-d, .1), (i1, 2.3-d, .1), (i1, 2.26-d, .62), (W(.62), 2.26-d, .62), (W(-1.02), 2.4-d, -1.02), (-W(-1.02), 2.4-d, -1.02)]
        F = [(0, 1, 2, 11), (2, 3, 6, 7, 10, 11), (3, 4, 5, 6), (7, 8, 9, 10)]; b.add(V, F if not d else [f[::-1] for f in F], 'grey')
    b.tube([(-1.6, 2.46, -.96), (1.6, 2.46, -.96)], .02, 6, 'grey'); [b.box(.05, .08, .05, x, 2.42, -.96, .01, 'grey') for x in (-1.5, -.75, 0, .75, 1.5)]; [b.box(.34, .16, .4, x, 2.4, -.35, .05, 'grey') for x in (-1.15, 1.15)]; b.lathe([(.12, 0), (.12, .16), (.18, .2), (.18, .26), (0, .3)], 0, 2.32, -.45, 'y', 16, 'grey')
    k = [(-1.68, 2.38), (-1.68, .33), (-1.5, .33), (-1.5, 1.6), (-1.2, 2.16), (1.2, 2.16), (1.5, 1.6), (1.5, .33), (1.68, .33), (1.68, 2.38)]
    for d in (0, .025):
        V = [(x, y, -1.04+d) for x, y in k]; F = [(0, 1, 2, 3), (0, 3, 4), (0, 4, 5, 9), (9, 5, 6), (9, 6, 7, 8)]; b.add(V, F if d else [f[::-1] for f in F], 'grey')
    b.tube([(x, y, -1.03) for x, y in k[2:8]], .018, 5, 'grey'); b.box(.3, 1.0, .5, 0, .8, -.75, .04, 'grey'); b.box(.8, .3, .5, 0, .48, .1, .03, 'grey')
    g.cyl(.1, 1.7, 0, ty, tz, 'x', 16, .01, 'grey')
    for x in (-X, X):
        g.box(.36, .36, 1.3, x, ty-.03, .15, .05, 'grey'); g.box(.38, .44, .5, x, ty, -.78, .05, 'dark'); g.box(.24, .2, .34, x+.03, ty+.31, -.8, .03, 'grey'); g.cyl(.05, .7, x-.08, ty+.38, -.85, 'z', 10, .008, 'dark'); [g.cyl(.05, 1.4, x+e, ty-.23, .45, 'z', 12, .008, 'grey') for e in (-.1, .1)]; g.box(.28, .18, .3, x, ty-.24, 1.14, .03, 'grey')
        g.side([(-1.02, ty-.28), (-1.02, ty-.4), (-1.6, ty-.4), (-1.95, ty-.2), (-2.0, ty-.08), (-1.55, ty-.26)], .3, x, mat='grey'); g.box(.44, .7, .03, x, ty+.32, .62, .01, 'grey', RX(-.45))
        barrel(g, x, ty, tz, [(.2, .4), (.2, 1.0), (.165, 1.05), (.158, 2.1), (.125, 2.16), (.1, 3.7), (.098, 3.95), (.112, 4.05), (.112, L_)], .06, L_, 26)
    return ty, tz


def pom4(b, g):
    """The four-barrelled 2-pounder pom-pom, Mark VII: two over two in a box cradle, a belt tray either side, the layer and trainer before them."""
    ty, tz, L = 1.42, .1, 1.95
    b.lathe([(0, 0), (1.3, 0), (1.3, .08), (1.2, .12), (1.14, .24), (1.14, .32), (0, .32)], ax='y', seg=40, mat='grey'); b.bolts(26, 1.24, 0, .08, 0, r=.02); fl = [(1.5*math.cos(a), 1.5*math.sin(a)) for a in [2*pi*i/32 for i in range(32)]]; b.prism(fl, .32, .37, 'dark'); b.tube([(x, .345, z) for x, z in fl], .024, 5, 'grey', closed=True)
    for q in (1, -1):
        c = [(-.8, .37), (.75, .37), (.48, 1.0), (.28, ty+.18), (-.2, ty+.18), (-.46, 1.0)]; b.side(c, .1, q*.5, mat='grey'); b.tube([(q*.5, y, z) for z, y in c], .022, 5, 'grey', closed=True); b.cyl(.2, .14, q*.58, ty, tz, 'x', 20, .014, 'grey'); b.cyl(.09, .2, q*.6, ty, tz, 'x', 14, .01, 'dark')
        b.box(.56, .6, 1.1, q*.92, 1.0, -.08, .035, 'grey')
        for k in range(2): z = -.36+.5*k; b.box(.54, .14, .4, q*.92, 1.37, z, .015, 'dark'); [b.cyl(.026, .34, q*(.72+.08*j), 1.45, z, 'z', 7, .004, 'brass') for j in range(6)]
        for z in (-.55, -.08, .4): b.beam((q*1.21, .72, z), (q*1.21, 1.3, z), .025, .05, 'grey')
        for z in (-.45, .3): b.beam((q*.92, .36, z), (q*.92, .72, z), .09, .09, 'grey')
        b.rod((q*.92, .37, .86), (q*.92, .74, .86), .04, 8, 'grey'); b.lathe([(0, 0), (.17, .01), (.2, .05), (.17, .04), (0, .03)], q*.92, .74, .86, 'y', 14, 'grey'); b.handwheel(.16, q*.86, 1.1, 1.14, ax='z', mat='dark', knob=False); b.rod((q*.86, 1.1, 1.14), (q*.72, .95, .55), .024, 6, 'dark')
        b.rod((q*.62, ty, .2), (q*.84, 1.98, .62), .022, 6, 'grey'); [b.ring(r, .009, q*.84, 1.98, .64, 'z', 18, 4, 'dark') for r in (.06, .13, .2)]; [b.rod((q*.84-.2*math.cos(a), 1.98-.2*math.sin(a), .64), (q*.84+.2*math.cos(a), 1.98+.2*math.sin(a), .64), .006, 4, 'dark') for a in (0, pi/2)]
        b.tube([(q*.5, .37, -1.36), (q*.5, 1.2, -1.36), (q*1.15, 1.2, -.9), (q*1.15, .37, -.9)], .02, 5, 'rail')
    b.box(.9, .5, .5, 0, .64, .2, .04, 'grey'); b.box(.6, .7, .6, 0, .74, -.85, .04, 'grey'); b.beam((-.5, .8, .58), (.5, .8, .58), .1, .12, 'grey'); g.cyl(.12, .96, 0, ty, tz, 'x', 18, .012, 'grey')
    for y in (-.19, .19):
        g.box(.82, .32, .78, 0, ty+y, tz-.22, .03, 'grey'); g.cube(.03, .34, .8, 0, ty+y, tz-.22, 'dark')
        for x in (-.2, .2):
            g.box(.27, .24, .34, x, ty+y, tz-.74, .025, 'dark'); g.cyl(.045, .08, x, ty+y, tz-.94, 'z', 10, .006, 'dark')
            g.lathe([(0, .16), (.112, .16), (.115, .2), (.115, 1.02), (.1, 1.06), (.075, 1.08), (.05, 1.12), (.046, 1.5), (.05, 1.52), (.058, 1.54), (.105, L), (.098, L), (.05, 1.6), (.02, 1.58), (0, 1.58)], x, ty+y, tz, 'z', 18, 'gun'); [g.ring(.117, .01, x, ty+y, tz+e, 'z', 16, 4, 'gun') for e in (.42, .8)]; g.tube([(x+.05, ty+y+.11, tz+.3), (x+.05, ty+y+.15, tz+.34), (x+.05, ty+y+.15, tz-.1)], .012, 4, 'dark')
    g.box(.92, .05, .1, 0, ty, tz+.95, .01, 'grey'); [g.cube(.05, .5, .07, x, ty, tz+.95, 'grey') for x in (-.44, .44)]
    return ty, tz


def qr4(b, g):
    """The quadruple tubes, QR Mark VIII, trained fore and aft: four tubes on a low carriage with a flask of air on the back of each,
    the spoons at their mouths, the trainer's seat and his gear amidships."""
    from mathutils import Matrix
    b.push(Matrix.Diagonal((1.12, .98, .92, 1.0))); h, z_ = tubes533(b, g, 4, False, -1.35); b.pop(); h *= .98; X = [(i-1.5)*.74 for i in range(4)]
    b.push(T(0, 0, -1.3))
    for x in X: b.lathe([(0, -2.3), (.05, -2.28), (.06, -2.05), (.16, -1.9), (.16, -1.0), (.07, -.86), (.05, -.6), (0, -.58)], x, h+.46, 0, 'z', 14, 'grey'); [b.beam((x, h+.28, z), (x, h+.36, z), .22, .05, 'dark') for z in (-1.75, -1.15)]; b.lathe([(.045, 0), (.05, .1), (.09, .12), (.09, .16), (0, .17)], x+.16, h+.24, -.35, 'y', 10, 'dark')
    b.box(3.3, .06, .34, 0, h+.36, 1.86, .015, 'grey'); [b.tube([(x, h+.3, -.6), (x+.2, h+.36, -.6)], .03, 6, 'dark') for x in X]; b.tube([(-1.5, h+.62, -.45), (1.5, h+.62, -.45)], .02, 6, 'grey'); [b.rod((x, h+.3, -.45), (x, h+.62, -.45), .018, 5, 'grey') for x in (-1.5, 0, 1.5)]
    # the trainer's place: seat, handwheels, the deflection sight, a little platform over the side
    b.box(.9, .34, .7, .1, h+.42, .45, .03, 'grey'); b.box(.4, .3, .5, -.75, h+.44, .1, .03, 'grey'); [b.handwheel(.17, x, h+.66, .02, ax='z', mat='dark') for x in (-.1, .34)]; b.rod((.12, h+.3, -.5+.2), (.12, h+.62, -.3), .03, 7, 'grey'); b.lathe([(0, 0), (.18, .01), (.19, .04), (0, .05)], .12, h+.62, -.3, 'y', 16, 'dark')
    b.rod((.9, h+.3, 1.0), (.9, h+.95, 1.0), .04, 8, 'grey'); b.box(.32, .24, .4, .9, h+1.05, 1.0, .03, 'grey'); b.cyl(.04, .5, .9, h+1.22, 1.05, 'z', 10, .006, 'dark'); b.lathe([(.15, 0), (.15, .24), (.1, .3), (0, .3)], .9, h+.94, 1.42, 'y', 16, 'grey') if False else None
    o = [(1.6, -.2), (2.0, -.2), (2.0, 1.3), (1.6, 1.3)]; b.prism(o[::-1], h-.12, h-.08, 'dark'); b.tube([(1.62, h-.1, -.2), (1.98, h-.1, -.2), (1.98, h+.8, -.2), (1.98, h+.8, 1.3), (1.98, h-.1, 1.3), (1.62, h-.1, 1.3)], .018, 5, 'rail'); b.box(.3, .4, .3, 1.78, h+.12, .1, .03, 'grey'); b.pop()
    return h, 0.0


KINDS = {**km.KINDS, **rn.KINDS, 'qf47': (qf47, 1), 'qr4': (qr4, 0), 'qf47t': (qf47t, 2), 'pom4': (pom4, 4)}


def dct(p, x, y, z, yaw=0.0):
    """The destroyers' director tower: a drum on its ring, a boxed hood with the layer's and trainer's glasses in its sloped face."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.0, 0), (1.0, .08), (.92, .12), (.92, .2), (0, .2)], ax='y', seg=40, mat='grey'); o = lambda k, h, f: [(-.92*k, h, -.95*k), (.92*k, h, -.95*k), (.98*k, h, .2), (.62*k, h, f), (-.62*k, h, f), (-.98*k, h, .2)][::-1]
        p.loft([o(1, .16, .98), o(1, .3, .98), o(1, 1.0, .94), o(.96, 1.62, .55), o(.9, 1.7, .48)], 'grey'); [p.tube(o(1.005, v, f), .018, 4, 'grey', closed=True) for v, f in ((.3, .985), (1.0, .945))]
        for q in (-.3, .3): p.push(T(q, 1.3, .78) @ RX(-.55)); p.box(.34, .3, .05, 0, 0, 0, .015, 'grey'); p.cube(.22, .18, .03, 0, 0, .02, 'glass'); p.box(.38, .03, .14, 0, .17, .06, .01, 'grey'); p.pop()
        for q in (1, -1): p.lathe([(.16, 0), (.16, .22), (.2, .24), (.2, .4), (0, .42)], q*.94, 1.12, -.2, 'x' if q > 0 else '-x', 16, 'grey'); p.push(T(q*.96, .3, -.55) @ RY(q*pi/2)); p.door(0, 0, 0, 'z+', .5, 1.1); p.pop() if q > 0 else p.pop()
        p.rungs(0, .3, 1.7, -.97, 'z-', .34, .3, .09); p.box(.6, .1, .7, 0, 1.74, -.25, .02, 'grey'); p.lathe([(.1, 0), (.1, .14), (.05, .2), (0, .2)], .45, 1.7, .2, 'y', 12, 'grey')


def finder9(p, x, y, z, yaw=0.0):
    """The nine-foot rangefinder on its open mounting."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.55, 0), (.55, .05), (.3, .12), (.22, .2), (.2, .9), (.34, .98), (0, .98)], ax='y', seg=24, mat='grey'); w = [(.62, -.7), (.7, .1), (.36, .52), (-.36, .52), (-.7, .1), (-.62, -.7)]; p.wall(w, .8, 1.62, .025); p.tube([(a, 1.62, c) for a, c in w], .02, 5, 'grey'); p.tube([(a, .8, c) for a, c in w], .02, 5, 'grey')
        p.cyl(.13, 2.75, 0, 1.45, .2, 'x', 18, .015, 'grey'); [p.box(.22, .24, .26, q*1.28, 1.45, .22, .03, 'grey') for q in (1, -1)]; [p.cyl(.065, .05, q*1.28, 1.45, .37, 'z', 12, .005, 'glass') for q in (1, -1)]; p.box(.4, .3, .3, 0, 1.45, -.02, .03, 'grey')


def dc_thrower(p, x, y, z, sg):
    """A depth charge thrower on its bed, a charge on its arbor, its loading rack beside it."""
    p.box(.8, .12, .8, x, y+.06, z, .02, 'grey'); a = Vector((x-sg*.1, y+.12, z)); b = a+Vector((sg*.55, .75, 0)); p.tube([a, b], .16, 14, 'grey'); p.tube([a+Vector((0, 0, .0)), a+Vector((-sg*.2, .45, 0))], .13, 12, 'grey')
    c = b+Vector((sg*.2, .28, 0)); p.lathe([(0, -.36), (.21, -.36), (.23, -.33), (.23, .33), (.21, .36), (0, .36)], c.x, c.y, c.z, 'z', 20, 'dark'); [p.ring(.235, .02, c.x, c.y, c.z+e, 'z', 20, 4, 'grey') for e in (-.18, .18)]


def dc_rack(p, x, y, z, n=3, yaw=0.0):
    """Spare charges upright in a rack."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for i in range(n): p.lathe([(0, 0), (.21, 0), (.23, .03), (.23, .67), (.21, .7), (0, .7)], (i-(n-1)/2)*.52, .06, 0, 'y', 18, 'dark')
        w = n*.26+.04; p.tube([(-w, .4, -.27), (w, .4, -.27), (w, .4, .27), (-w, .4, .27)], .02, 5, 'grey', closed=True); [p.rod((a, 0, c), (a, .42, c), .02, 5, 'grey') for a in (-w, w) for c in (-.27, .27)]


def dan_reel(p, x, y, z, yaw=0.0): cable_drum(p, x, y, z, yaw, .5, .62)


def winch_(p, x, y, z, yaw=0.0):
    """The paravane winch: a drum between two flanged wheels, its engine and warping ends."""
    with p.at(T(x, y, z) @ RY(yaw)):
        [p.side([(-.62, 0), (.62, 0), (.4, .5), (.14, .8), (-.14, .8), (-.4, .5)], .07, q*.56, mat='grey') for q in (1, -1)]; p.cyl(.3, 1.0, 0, .72, 0, 'x', 22, .02, 'canvas'); [p.lathe([(.62, -.03), (.62, .03), (0, .03)], q*.44, .72, 0, 'x' if q > 0 else '-x', 28, 'grey') for q in (1, -1)]; p.cyl(.06, 2.0, 0, .72, 0, 'x', 10, .01, 'dark'); [p.lathe([(.2, 0), (.13, .08), (.12, .2), (.2, .3), (0, .3)], q*.68, .72, 0, 'x' if q > 0 else '-x', 16, 'grey') for q in (1, -1)]; p.box(.7, .5, .5, 0, .25, .7, .04, 'grey'); p.handwheel(.18, .62, 1.0, .5, ax='x', mat='dark')


def shell_racks(p, pts, y, every=.62):
    """Ready-use shell stood in clips along a gun platform's edge."""
    for a, b in zip(pts, pts[1:]):
        n = max(1, round(math.dist(a, b)/every))
        for i in range(n): t = (i+.5)/n; x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); p.box(.14, .3, .14, x, y+.15, z, .02, 'grey'); p.lathe([(.055, .28), (.058, .42), (.045, .52), (.02, .6), (0, .62)], x, y, z, 'y', 10, 'brass')
