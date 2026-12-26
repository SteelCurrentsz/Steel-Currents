"""Steel Currents: Naval Battles. The Imperial Navy's lighter mountings, drawn over again piece by
piece for a look from close by: treads, stiffeners, seats, rails, sights, cables, covers. What a man sees
of each from outside, and no more: whatever is inside a breech, a cradle or a rack is a solid block.
Metres, a mounting's middle at the deck, +z the way it points; `b` turns, `g` lifts as well."""
from ijn import *
from ijn import hood_, arc_
from fine import *


def barrel25(g, x, ty, tz, tip=1.56):
    """The outside of one: the ribbed jacket, the long taper, the cone at its mouth."""
    g.lathe([(0, .16), (.055, .16), (.055, .22)]+[(r, .24+.052*k+d) for k in range(11) for r, d in ((.052, 0), (.052, .022), (.034, .027), (.034, .046))]+[(.034, .82), (.029, .9), (.024, tip-.2), (.029, tip-.18), (.031, tip-.12), (.052, tip), (.046, tip), (.016, tip-.12), (0, tip-.12)], x, ty, tz, 'z', 9, 'gun')


def body25(g, x, ty, tz, covers=True):
    """Its body, one eased block; the box of rounds upright in it with its spring handle; the cylinder under the barrel."""
    g.box(.13, .19, .5, x, ty, tz-.1, .02, 'gun'); g.box(.115, .16, .26, x, ty-.005, tz-.46, .03, 'gun'); g.cyl(.052, .07, x, ty, tz-.62, 'z', 12, .015, 'dark'); [g.box(.142, .03, .05, x, ty+q*.06, tz-.02, .006, 'gun') for q in (-1, 1)]
    g.side([(-.26, ty+.09), (.04, ty+.09), (.08, ty+.44), (-.2, ty+.47)], .08, x, mat='dark'); g.side([(-.21, ty+.45), (.09, ty+.42), (.095, ty+.47), (-.205, ty+.5)], .092, x, mat='dark'); [g.side([(-.24+.075*k, ty+.13), (-.222+.075*k, ty+.13), (-.187+.075*k, ty+.43), (-.205+.075*k, ty+.43)], .094, x, mat='dark') for k in range(4)]
    g.tube([(x, ty+.5, tz-.18), (x, ty+.56, tz-.15), (x, ty+.55, tz+.0), (x, ty+.48, tz+.02)], .011, 5, 'gun'); g.cyl(.032, .58, x, ty-.085, tz+.42, 'z', 10, .008, 'gun'); g.cyl(.02, .3, x, ty-.085, tz+.82, 'z', 8, .004, 'dark'); [g.ring(.062, .012, x, ty-.04, tz+k, 'z', 12, 4, 'gun') for k in (.18, .52)]


def seat_(b, x, z, h=.62, y=.3):
    """A layer's seat: its bent arm, a dished pan with a rim, a padded back on two stays, a belt."""
    b.tube(bend([(x*.55, y+.08, z*.35), (x, y+.12, z*.8), (x, h, z)], .12, 4), .028, 7, 'grey'); b.lathe([(0, 0), (.1, 0), (.17, .012), (.2, .05), (.19, .06), (.16, .03), (0, .018)], x, h, z, 'y', 18, 'dark'); b.lathe([(.05, -.05), (.05, 0)], x, h, z, 'y', 10, 'grey')
    [b.tube(bend([(x+q*.08, h+.02, z-.12), (x+q*.1, h+.08, z-.24), (x+q*.1, h+.38, z-.27)], .06, 3), .011, 5, 'grey') for q in (-1, 1)]; b.box(.3, .2, .045, x, h+.32, z-.25, .018, 'canvas')


def pedal(b, x, z, y=.3, a=.5): b.box(.2, .02, .26, x, y+.1, z, .006, 'dark', RX(-a)); [b.cube(.2, .012, .014, x, y+.112+k*.05*math.sin(a), z+k*.05, 'grey') for k in (-1.6, 0, 1.6)]; b.tube([(x, y, z-.06), (x, y+.09, z-.02)], .014, 5, 'grey')


def gearbox(b, x, y, z, s=1, w=.2, h=.32, d=.3):
    """A sight or gear case: an eased box, its lid with screws, a wheel with its crank handle, the shaft out of it."""
    b.box(w, h, d, x, y, z, .03, 'grey'); b.box(w-.04, h-.05, .02, x, y, z+d/2+.005, .006, 'grey'); [b.cube(.016, .016, .012, x+p*(w/2-.035), y+q*(h/2-.045), z+d/2+.018, 'dark') for p in (-1, 1) for q in (-1, 1)]
    b.cyl(.045, .06, x, y+.02, z-d/2-.03, 'z', 12, .008, 'dark'); b.rod((x, y+.02, z-d/2), (x, y+.02, z-d/2-.13), .016, 7, 'dark'); b.handwheel(.16, x, y+.02, z-d/2-.13, ax='z', mat='dark', knob=True); b.rod((x, y-h/2, z), (x, y-h/2-.2, z), .02, 6, 'dark')


def sights(b, x, y, z, r=.15):
    """The ring sight and its bead on a bracket."""
    [b.ring(r*k, .006, x, y, z, 'z', 14, 3, 'dark') for k in (1, .62, .28)]; [b.rod((x-r*math.cos(a), y-r*math.sin(a), z), (x+r*math.cos(a), y+r*math.sin(a), z), .0045, 4, 'dark') for a in (0, pi/2, pi/4, -pi/4)]; b.rod((x, y-r-.1, z), (x, y-r, z), .009, 5, 'grey'); b.rod((x, y-r-.06, z), (x, y-r-.06, z-.42), .009, 5, 'grey'); b.rod((x, y-r-.06, z-.42), (x, y, z-.42), .007, 5, 'grey'); b.lathe([(0, 0), (.012, .012), (0, .024)], x, y-.012, z-.42, 'y', 6, 'dark')


def cheek(b, o, th, x, sg, holes=(), ribs=()):
    """A side frame: its plate, a flange bent out round its edge, stiffeners up it, the bolts along its foot."""
    b.side(o, th, x, holes, mat='grey'); q = [(x+sg*.03, y, z) for z, y in o]; b.tube(q, 1, mat='grey', sq=(.07, .014), closed=True) if False else [b.beam(u, v, .075, .014, 'grey') for u, v in zip(q, q[1:]+q[:1])]
    for (z0, y0, z1, y1) in ribs: b.beam((x+sg*.045, y0, z0), (x+sg*.045, y1, z1), .05, .02, 'grey')


def triple25(b, g):
    """The Type 96 triple as it stood on her walks: a bolted ring, a turning table of tread plate with its toe rail, two pierced cheeks with their stiffeners, a man seated either side at his wheels, the third's stand behind,
    the sight bar over all; the three bodies side by side in one trough."""
    ty, tz = 1.42, .05
    b.lathe([(0, 0), (.86, 0), (.86, .05), (.8, .07), (.74, .1), (.72, .19), (.0, .19)], ax='y', seg=44, mat='grey'); b.bolts(24, .8, 0, .06, 0, r=.018); b.lathe([(.7, .19), (.78, .2), (.78, .27), (0, .27)], ax='y', seg=40, mat='grey')
    fl = mirror([(.5, -1.12), (.95, -.72), (1.06, -.2), (1.06, .34), (.72, .72)]); b.prism(fl, .27, .3, 'dark'); b.tube([(x, .285, z) for x, z in fl], .022, 5, 'grey', closed=True); tread(b, fl, .3, .26, .09, inside=lambda x, z: abs(x) > .34 or z < -.45)
    for q in (-1, 1):
        o = [(-.5, .3), (.46, .3), (.3, .86), (.2, ty+.12), (-.17, ty+.12), (-.3, .86)]; hole = [[(-.02+.13*math.cos(a), .62+.17*math.sin(a)) for a in [2*pi*i/14 for i in range(14)]]]; cheek(b, o, .035, q*.5, q, hole, ((-.32, .34, -.2, 1.2), (.32, .34, .2, 1.2))); [b.bolt(q*.56, .31, z, .015) for z in (-.4, -.2, 0, .2, .38)]
        b.cyl(.13, .05, q*.545, ty, tz, 'x', 20, .012, 'grey'); b.cyl(.085, .09, q*.59, ty, tz, 'x', 16, .012, 'dark'); b.bolts(6, .105, q*.572, ty, tz, ax='x', r=.012)
        gearbox(b, q*.72, 1.04, .24); b.beam((q*.52, .92, .24), (q*.64, .96, .24), .1, .06, 'grey'); seat_(b, q*.8, -.5); pedal(b, q*.8, .5); b.tube(bend([(q*.72, 1.2, .24), (q*.72, 1.36, .2), (q*.58, ty, .16)], .08, 3), .016, 5, 'dark')
        b.tube(bend([(q*.98, .3, -.66), (q*1.0, .98, -.68), (q*.56, .98, -1.08), (q*.52, .3, -1.08)], .1, 4), .017, 6, 'rail'); b.tube([(q*.99, .64, -.67), (q*.54, .64, -1.08)], .012, 5, 'rail'); b.tube(bend([(q*1.02, .3, .3), (q*1.02, .72, .3), (q*1.02, .72, -.22), (q*1.02, .3, -.22)], .1, 4), .016, 6, 'rail')
        b.tube(bend([(q*.55, ty+.1, -.1), (q*.62, 1.86, -.2), (0, 1.88, -.2)], .16, 5), .022, 7, 'grey'); sights(b, q*.62, 2.1, -.02, .14)
        b.box(.3, .3, .16, q*.72, .46, -.94, .02, 'grey') if q > 0 else None; [b.lathe([(.045, 0), (.045, .2), (.03, .24), (0, .24)], q*.3+.12*k, .3, -.98, 'y', 8, 'brass') for k in (-1, 0)] if q < 0 else None
    b.beam((-.5, .42, -.4), (.5, .42, -.4), .06, .1, 'grey'); b.beam((-.5, .42, .38), (.5, .42, .38), .06, .1, 'grey'); b.tube(bend([(-.52, .5, -.3), (-.2, .4, -.36), (.2, .36, -.2), (.3, .3, .1)], .1, 3), .018, 5, 'dark')
    g.cyl(.07, .96, 0, ty, tz, 'x', 18, .01, 'grey'); g.box(.86, .05, .8, 0, ty-.16, tz-.12, .012, 'grey'); [g.side([(-.56, ty-.18), (.3, ty-.18), (.3, ty+.02), (.16, ty+.1), (-.2, ty+.1), (-.56, ty+.0)], .025, x, mat='grey') for x in (-.42, -.135, .135, .42)]; g.box(.87, .16, .035, 0, ty-.06, tz+.3, .008, 'grey'); g.beam((-.43, ty-.19, tz-.4), (.43, ty-.19, tz-.4), .05, .05, 'grey')
    g.lathe([(.05, 0), (.05, .12), (0, .13)], 0, ty-.18, tz+.12, '-y', 10, 'grey') if False else None
    for x in (-.275, 0, .275): body25(g, x, ty, tz); barrel25(g, x, ty, tz)
    return ty, tz


def single25(b, g):
    """The single on its three-legged cone: feet bolted down, webs between, the swivel with its clamp, shoulder rests with their pads, a rail of spare boxes at its foot."""
    ty, tz = 1.42, .02
    b.lathe([(0, 0), (.42, 0), (.42, .035), (.3, .05), (.2, .14), (.13, .4), (.105, .9), (.11, 1.02), (.17, 1.05), (.17, 1.11), (.2, 1.12), (.2, 1.17), (0, 1.17)], ax='y', seg=24, mat='grey'); b.bolts(9, .37, 0, .035, 0, r=.018)
    for a in range(3): b.push(RY(2*pi/3*a+pi/6)); b.side([(.13, .05), (.4, .04), (.4, .08), (.12, .62)], .018, 0, [[(.22+.045*math.cos(t), .19+.06*math.sin(t)) for t in [2*pi*i/8 for i in range(8)]]], mat='grey'); b.pop()
    b.handwheel(.09, .22, 1.08, 0, ax='x', mat='dark', knob=False); b.rod((.1, 1.08, 0), (.22, 1.08, 0), .014, 5, 'dark')
    for q in (-1, 1): b.side([(-.12, 1.16), (.12, 1.16), (.085, ty+.05), (.04, ty+.08), (-.05, ty+.08), (-.09, ty+.05)], .022, q*.105, mat='grey'); b.cyl(.045, .05, q*.135, ty, tz, 'x', 12, .008, 'dark')
    body25(g, 0, ty, tz); barrel25(g, 0, ty, tz); g.cyl(.03, .26, 0, ty, tz, 'x', 10, .005, 'grey')
    for q in (-1, 1): g.tube(bend([(q*.05, ty-.04, tz-.4), (q*.2, ty-.06, tz-.56), (q*.22, ty-.1, tz-.9), (q*.22, ty+.06, tz-1.0)], .1, 4), .017, 7, 'dark'); g.box(.09, .2, .05, q*.22, ty+.02, tz-1.02, .018, 'canvas'); g.tube(bend([(q*.07, ty-.1, tz-.3), (q*.16, ty-.22, tz-.36), (q*.16, ty-.3, tz-.44)], .06, 3), .016, 6, 'dark')
    g.tube([(-.06, ty+.06, tz+.1), (-.15, ty+.24, tz+.12)], .011, 5, 'grey'); [g.ring(.11*k, .0055, -.15, ty+.36, tz+.12, 'z', 16, 4, 'dark') for k in (1, .5)]; [g.rod((-.15-.11*math.cos(a), ty+.36-.11*math.sin(a), tz+.12), (-.15+.11*math.cos(a), ty+.36+.11*math.sin(a), tz+.12), .004, 4, 'dark') for a in (0, pi/2)]
    return ty, tz


def twin127(b, g):
    """The 12.7 cm twin in its half shield: ring and roller path, a table of tread plate with rails and steps; the shield bent out of plates over a frame of angle one can see from behind, with its rivets, sliding ports, hoods and rungs;
    layer, trainer and fuze setters at their cases; the cradle as one block in its cheeks, the ramming trays folded back, cylinders over the two barrels."""
    ty, tz = 1.95, -.05; W, w, ft = 1.66, .78, .34
    b.lathe([(0, 0), (1.72, 0), (1.72, .06), (1.66, .09), (1.5, .12), (1.5, .2), (0, .2)], ax='y', seg=56, mat='grey'); b.bolts(36, 1.64, 0, .075, 0, r=.022); b.lathe([(1.46, .2), (1.56, .21), (1.56, .27), (0, .27)], ax='y', seg=56, mat='grey')
    fl = mirror([(1.0, -2.35), (1.72, -1.95), (1.74, 1.2), (1.3, 1.72)]); b.prism(fl, .27, ft, 'dark'); b.tube([(x, .3, z) for x, z in fl], .034, 6, 'grey', closed=True); tread(b, fl, ft, .3, .11, inside=lambda x, z: z < -.2 or abs(x) > .8)
    # the shield: rings of its half profile from its open after edge round to the slot, up over the shoulder and back along the roof
    P0 = [(W, -1.05), (W, .2), (W, .95), (1.5, 1.4), (1.18, 1.72), (w, 1.8)]; lv = [(ft+.02, 1, 0, 0), (1.45, 1, 0, 0), (2.18, .99, -.07, 0), (2.5, .955, -.22, 0), (2.72, .89, -.48, 0), (2.84, .8, -.82, 0), (2.88, .7, -1.2, 0)]
    for q in (-1, 1):
        G = [[(q*(w+(x-w)*k), y, max(-1.05, z+(dz if z > -.5 else 0))) for x, z in P0] for y, k, dz, _ in lv]; n = len(P0); X = 'x' if q > 0 else '-x'
        for d, fl_ in ((0, q > 0), (1, q < 0)): V = [(x-q*.03*d, y-(.018 if y > 2.4 else 0)*d, z-.03*d) for r in G for x, y, z in r]; F = [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(len(G)-1) for i in range(n-1)]; b.add(V, [f[::-1] for f in F] if fl_ else F, 'grey')
        for e in ([r[0] for r in G], [r[-1] for r in G], G[-1], G[0]): b.tube(e, .026, 6, 'grey')
        for i in (2, 3, 4): b.tube([(x+q*.004, y, z+.004) for x, y, z in (r[i] for r in G)], .016, 5, 'grey')                     # its welts
        for j in (1, 2): b.tube(G[j], .013, 4, 'grey')
        for i in (1, 2, 4): b.tube([(x-q*.06, y-.03, z-.05) for x, y, z in (r[i] for r in G[:-1])], 1, mat='grey', sq=(.05, .05))                       # the angle frame inside
        rivets_(b, (q*(W+.004), ft+.1, -.98), (q*(W+.004), ft+.1, .9), 14, X, .017); rivets_(b, (q*(W+.004), 1.4, -.98), (q*(W+.004), 1.4, .9), 14, X, .017); rivets_(b, (q*(W+.004), .5, -1.0), (q*(W+.004), 2.1, -1.0), 12, X, .017); rivets_(b, (q*(W+.004), .5, .88), (q*(W+.004), 2.1, .88), 12, X, .017)
        # ports: a sliding one in its side, a hooded one on the bevel, a round hatch low on the face; rungs, a grab, a lamp
        with b.at(T(q*W, 1.76, .45) @ RY(q*pi/2)): b.box(.58, .4, .06, 0, 0, .02, .015, 'grey'); b.cube(.34, .2, .02, -.06, 0, .055, 'black'); b.box(.16, .24, .03, .2, 0, .065, .006, 'grey'); [b.cube(.62, .03, .04, 0, e, .06, 'grey') for e in (-.17, .17)]; b.add([(-.32, .23, .03), (.32, .23, .03), (.32, .16, .26), (-.32, .16, .26)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey')
        with b.at(T(q*1.36, 1.8, 1.585) @ RY(q*.785)): b.box(.36, .32, .06, 0, 0, -.0, .012, 'grey'); b.cube(.2, .14, .02, 0, 0, .035, 'black'); b.add([(-.19, .18, .02), (.19, .18, .02), (.19, .12, .2), (-.19, .12, .2)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey')
        b.lathe([(.17, 0), (.17, .03), (.14, .04), (0, .04)], q*1.0, .78, 1.755, 'z', 16, 'grey'); b.box(.05, .1, .04, q*1.18, .78, 1.75, .008, 'dark')
        for k in range(7): v = .52+.29*k; b.tube([(q*(W-.01), v, -.36), (q*(W+.13), v, -.36), (q*(W+.13), v, -.72), (q*(W-.01), v, -.72)], .014, 5, 'rail')
        b.tube([(q*(W+.01), 1.1, .15), (q*(W+.08), 1.1, .15), (q*(W+.08), 1.1, .8), (q*(W+.01), 1.1, .8)], .014, 5, 'rail'); b.tube([(q*1.3, 2.62, -.2), (q*1.34, 2.72, -.2), (q*1.3, 2.74, -.8), (q*1.24, 2.7, -.8)], .015, 5, 'rail')
        # the men's stations behind it
        gearbox(b, q*1.2, 1.12, .42, q, .3, .5, .4); gearbox(b, q*1.24, 1.0, -.62, q, .24, .36, .3); seat_(b, q*1.2, -.36, .8, ft); pedal(b, q*1.2, .72, ft); b.cyl(.055, .5, q*1.2, 1.62, .62, 'z', 14, .01, 'dark'); b.cyl(.075, .1, q*1.2, 1.62, .34, 'z', 14, .02, 'dark'); b.beam((q*1.2, 1.36, .5), (q*1.2, 1.58, .55), .06, .06, 'grey')
        b.box(.46, .78, .46, q*1.2, ft+.39, -1.45, .03, 'grey'); b.box(.36, .06, .36, q*1.2, ft+.81, -1.45, .015, 'grey'); [b.lathe([(.08, 0), (.08, .05), (.06, .06), (.06, .03), (0, .03)], q*(1.1+.2*k), ft+.84, -1.45, 'y', 14, 'brass') for k in (0, 1)]; b.push(T(q*1.2, ft+.4, -1.69) @ RY(pi)); b.box(.34, .5, .03, 0, 0, 0, .008, 'grey'); b.pop(); b.handwheel(.13, q*.93, ft+.55, -1.45, ax='x', mat='dark', knob=True)
        rl = bend([(q*1.68, ft, -1.12), (q*1.68, 1.36, -1.14), (q*1.68, 1.36, -1.95), (q*1.04, 1.36, -2.31), (q*1.04, ft, -2.31)], .12, 4); b.tube(rl, .02, 6, 'rail'); b.tube([(q*1.68, .86, -1.13), (q*1.68, .86, -1.94), (q*1.04, .86, -2.31)], .014, 5, 'rail'); b.rod((q*1.68, ft, -1.95), (q*1.68, 1.36, -1.95), .018, 5, 'rail')
        b.tube(bend([(q*1.2, .86, .42), (q*1.35, .7, .3), (q*1.4, .5, -.4), (q*1.3, ft+.06, -1.0)], .2, 4), .022, 6, 'dark'); b.box(.2, .28, .1, q*1.5, 1.05, -.86, .015, 'grey')
        # the cheeks the cradle hangs in
        o = [(-.62, ft), (.7, ft), (.46, 1.1), (.3, ty+.16), (-.26, ty+.16), (-.42, 1.1)]; cheek(b, o, .07, q*.74, q, [[(.02+.17*math.cos(a), .9+.24*math.sin(a)) for a in [2*pi*i/16 for i in range(16)]]], ((-.46, .4, -.3, 1.8), (.5, .4, .34, 1.8))); b.cyl(.22, .06, q*.8, ty, tz, 'x', 24, .015, 'grey'); b.cyl(.13, .12, q*.86, ty, tz, 'x', 18, .02, 'dark'); b.bolts(8, .18, q*.83, ty, tz, ax='x', r=.018)
    b.beam((-w, ft+.16, 1.76), (w, ft+.16, 1.76), .05, .34, 'grey'); rivets_(b, (-w+.05, ft+.26, 1.79), (w-.05, ft+.26, 1.79), 9, 'z', .015); b.beam((-1.2, 2.86, -1.02), (1.2, 2.86, -1.02), .07, .09, 'grey'); [b.rod((q*1.15, 2.84, -1.02), (q*1.5, ft, -1.06), .03, 6, 'grey') for q in (-1, 1)]
    [b.tube([(-.24, ft+.02+.0*k, -2.36-.0*k), (-.24, ft-.22, -2.4), (.24, ft-.22, -2.4), (.24, ft+.02, -2.36)], .018, 5, 'rail') for k in (0,)]
    # what lifts: one cradle block with its bands, the trays behind, cylinders over, the round apron before
    g.box(1.24, .5, 1.5, 0, ty, tz+.0, .05, 'grey'); [g.box(1.28, .54, .08, 0, ty, tz+k, .02, 'grey') for k in (-.5, .1, .62)]; g.box(1.12, .4, .4, 0, ty, tz-.92, .05, 'dark')
    A_ = [lerp(-.72, 1.0, i/14) for i in range(15)]; r = 1.34; V = [(e*.72, ty+r*math.sin(a), tz+r*math.cos(a)) for a in A_ for e in (-1, 1)]; g.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(14)], 'grey')
    for e in (-1, 1): g.add([(e*.72, ty, tz)]+[(e*.72, ty+r*math.sin(a), tz+r*math.cos(a)) for a in A_], [((0, i+1, i+2) if e < 0 else (0, i+2, i+1)) for i in range(14)], 'grey'); g.tube([(e*.72, ty+r*math.sin(a), tz+r*math.cos(a)) for a in A_], .02, 5, 'grey')
    [g.tube([(-.7, ty+r*math.sin(a), tz+r*math.cos(a)+.004), (.7, ty+r*math.sin(a), tz+r*math.cos(a)+.004)], .014, 4, 'grey') for a in A_[3:12:4]]
    for x in (-.36, .36):
        s = 1 if x > 0 else -1; g.box(.36, .42, .5, x, ty, tz-1.22, .05, 'grey'); g.cyl(.15, .06, x, ty, tz-1.49, 'z', 18, .02, 'dark'); g.box(.1, .16, .2, x+s*.22, ty+.04, tz-1.22, .02, 'dark'); g.tube(bend([(x+s*.2, ty+.1, tz-1.1), (x+s*.34, ty+.16, tz-1.1), (x+s*.36, ty+.2, tz-1.4)], .06, 3), .018, 6, 'dark')
        g.cyl(.1, 1.7, x, ty+.36, tz+.16, 'z', 18, .025, 'grey'); [g.ring(.108, .014, x, ty+.36, tz+k, 'z', 18, 4, 'grey') for k in (-.55, .1, .85)]; g.cyl(.06, .2, x, ty+.36, tz+1.08, 'z', 14, .01, 'dark'); g.cyl(.07, 1.3, x+s*.02, ty-.33, tz+.0, 'z', 14, .02, 'grey')
        g.side([(-1.95, ty-.12), (-1.0, ty-.12), (-1.0, ty-.05), (-1.95, ty-.05)], .3, x+s*.42, mat='dark'); [g.side([(-1.95, ty-.12), (-1.0, ty-.12), (-1.0, ty+.04), (-1.95, ty+.04)], .02, x+s*.42+e*.15, mat='grey') for e in (-1, 1)]; g.beam((x+s*.2, ty-.05, tz-1.1), (x+s*.36, ty-.08, tz-1.1), .06, .06, 'grey')
        g.lathe([(0, 1.0), (.19, 1.0), (.19, 1.28), (.215, 1.3), (.215, 1.4), (.19, 1.42), (.17, 1.66), (.152, 1.72), (.15, 2.4), (.13, 2.46), (.116, 3.4), (.097, 4.33), (.108, 4.4), (.11, 4.58), (.099, 4.62), (.066, 4.62), (.0635, 4.5), (.0635, 3.9), (0, 3.9)], x, ty, tz, 'z', 24, 'gun'); g.ring(.158, .014, x, ty, tz+1.72, 'z', 24, 4, 'gun')
    return ty, tz


def twin127s(b, g):
    """The same twin under the closed smoke hood carriers gave those down-wind of their funnel: a drum of plates over a frame, two slots up its face; ventilators, hoods over its ports, ladders, a rail, doors in its back."""
    ty, tz = 1.95, 0.0; W, ft = 1.98, .32; ca = ty-.25
    b.lathe([(0, 0), (1.78, 0), (1.78, .06), (1.7, .1), (1.6, .13), (1.6, .25), (0, .25)], ax='y', seg=56, mat='grey'); b.bolts(36, 1.71, 0, .08, 0, r=.022)
    pr = [(1.55, ft), (1.86, .95)]+arc_(0, ca, 2.02, -.32, 2.25, 22)+[(-1.95, 2.3), (-2.05, ft)]; b.prism([(-W, -2.03), (-W, 1.52), (W, 1.52), (W, -2.03)], ft-.07, ft, 'dark'); b.tube([(-W, ft-.03, -2.03), (-W, ft-.03, 1.52), (W, ft-.03, 1.52), (W, ft-.03, -2.03)], .035, 6, 'grey', closed=True)
    S1 = hood_(b, W, pr, [(-.5, .26), (.5, .26)], 3, 16, .3, .16); [b.tube([(q*W*.996, y, z) for z, y in S1], .022, 6, 'grey') for q in (-1, 1)]
    for i in (3, 7, 11, 14, 17, 20): z, y = pr[i]; [b.beam((s*(W-.17), y, z), (s*.8, y, z), .09, .016, 'grey') for s in (-1, 1)]
    at_ = lambda a, r=2.02: (ca+r*math.sin(a), r*math.cos(a))
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'; b.push(T(q*W, 0, 0) @ RY(q*pi/2)); b.box(.7, .52, .08, 0, 2.35, .02, .02, 'grey'); b.cube(.44, .26, .02, -.06, 2.35, .07, 'black'); b.box(.2, .32, .03, .24, 2.35, .075, .008, 'grey'); [b.cube(.74, .03, .05, 0, 2.35+e*.2, .07, 'grey') for e in (-1, 1)]; b.add([(-.4, 2.66, .02), (.4, 2.66, .02), (.4, 2.56, .32), (-.4, 2.56, .32)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey'); [b.side([(.03, 2.66), (.32, 2.56), (.03, 2.3)], .018, e*.4, mat='grey') for e in (-1, 1)]
        b.door(q*.95, ft+.06, .0, 'z+', .68, 1.52); b.push(T(-q*.85, 1.15, .02)); louvre(b, .6, .44, 5, d=.07); b.pop(); b.pop()
        for z0, z1, y in ((-1.3, 1.45, ft+.1), (-1.6, 1.7, 1.86)): rivets_(b, (q*(W+.004), y, z0), (q*(W+.004), y, z1), 16, X, .017) if y < 1 else None
        b.beam((q*(W+.0), 1.92, -1.9), (q*(W+.0), 1.92, 1.95), .03, .06, 'grey'); [b.beam((q*(W+.0), ft+.04, z), (q*(W+.0), 1.9, z), .03, .05, 'grey') for z in (-.42, 1.3)]
        for k in range(10): a = .12+.175*k; (y, z), (y2, z2) = at_(a, 2.03), at_(a, 2.17); b.tube([(q*1.42-.18, y, z), (q*1.42-.18, y2, z2), (q*1.42+.18, y2, z2), (q*1.42+.18, y, z)], .014, 5, 'rail')
        b.push(T(q*.86, ft+.05, -2.02) @ RY(pi)); b.door(0, 0, 0, 'z+', .72, 1.5); b.pop(); b.tube(bend([(q*1.6, ft+.2, -2.0), (q*1.6, 2.1, -2.2), (q*1.6, 2.3, -2.0)], .1, 3), .016, 5, 'rail')
        y, z = at_(1.9, 2.02); b.lathe([(.22, -.1), (.22, .2), (.32, .24), (.32, .38), (.22, .46), (0, .48)], q*1.2, y, z, 'y', 20, 'grey'); y, z = at_(1.12); b.push(T(q*1.05, y, z) @ RX(-1.12)); b.box(.46, .4, .16, 0, 0, .04, .03, 'grey') if False else None; b.pop()
        (y, z), = (at_(.98),); b.box(.46, .34, .42, q*1.12, y+.02, z-.06, .05, 'grey'); b.cube(.3, .15, .02, q*1.12, y+.06, z+.16, 'glass'); b.add([(q*1.12-.25, y+.2, z+.12), (q*1.12+.25, y+.2, z+.12), (q*1.12+.25, y+.15, z+.34), (q*1.12-.25, y+.15, z+.34)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey')
        hr = [(q*1.74, *at_(a, 2.02+.0)) for a in (1.2, 2.0)]; b.tube([(q*1.7, at_(1.15, 2.02)[0], at_(1.15, 2.02)[1]), (q*1.7, at_(1.15, 2.4)[0], at_(1.15, 2.4)[1]), (q*1.7, at_(1.6, 2.42)[0], at_(1.6, 2.42)[1]), (q*1.7, at_(2.05, 2.4)[0], at_(2.05, 2.4)[1]), (q*1.7, at_(2.05, 2.02)[0], at_(2.05, 2.02)[1])], .016, 5, 'rail'); b.rod((q*1.7, at_(1.6, 2.02)[0], at_(1.6, 2.02)[1]), (q*1.7, at_(1.6, 2.42)[0], at_(1.6, 2.42)[1]), .013, 5, 'rail')
    b.box(.74, .26, .74, 0, ca+2.1, -.1, .06, 'grey'); b.cube(.48, .12, .02, 0, ca+2.12, .28, 'glass'); b.lathe([(.26, 0), (.26, .07), (.2, .11), (0, .12)], 0, ca+2.2, -.12, 'y', 18, 'grey')
    for x in (-.5, .5):
        apron(g, x, .235, ty, tz, 1.83, -.55, 1.15); g.lathe([(.2, 1.7), (.27, 1.74)]+[(r_, 1.78+.05*k) for k in range(5) for r_ in ((.28 if k % 2 == 0 else .24),)]+[(.18, 2.04), (0, 2.04)], x, ty, tz, 'z', 20, 'canvas'); [g.beam((x-.235, ty+1.84*math.sin(a), tz+1.84*math.cos(a)), (x+.235, ty+1.84*math.sin(a), tz+1.84*math.cos(a)), .05, .012, 'grey') for a in (-.3, .35, .8)]
        g.lathe([(0, 1.7), (.19, 1.7), (.19, 1.95), (.155, 2.0), (.15, 2.4), (.128, 2.46), (.115, 3.4), (.096, 4.45), (.108, 4.52), (.11, 4.68), (.099, 4.72), (.066, 4.72), (.0635, 4.5), (.0635, 3.9), (0, 3.9)], x, ty, tz, 'z', 24, 'gun')
    return ty, tz


def triple25s(b, g):
    """The triple under its own smoke hood: the drum's welts and rivets, the layer's cupola on either shoulder, hooded ports, louvres, ladder, rail, the door behind."""
    ty, tz = 1.42, .05; W, ft = 1.42, .3; ca = ty-.2
    b.lathe([(0, 0), (1.12, 0), (1.12, .05), (1.02, .09), (1.0, .22), (0, .22)], ax='y', seg=44, mat='grey'); b.bolts(24, 1.07, 0, .06, 0, r=.018); b.prism([(-W, -1.35), (-W, 1.2), (W, 1.2), (W, -1.35)], ft-.06, ft, 'dark'); b.tube([(-W, ft-.03, -1.35), (-W, ft-.03, 1.2), (W, ft-.03, 1.2), (W, ft-.03, -1.35)], .028, 6, 'grey', closed=True)
    pr = [(1.2, ft), (1.42, .85)]+arc_(0, ca, 1.48, -.22, 2.3, 18)+[(-1.32, 1.7), (-1.38, ft)]; S1 = hood_(b, W, pr, [(-.27, .1), (0, .1), (.27, .1)], 3, 14, .24, .12, .018); [b.tube([(q*W*.996, y, z) for z, y in S1], .018, 6, 'grey') for q in (-1, 1)]
    for i in (4, 8, 12, 16): z, y = pr[i]; [b.beam((s*(W-.13), y, z), (s*.43, y, z), .07, .012, 'grey') for s in (-1, 1)]
    at_ = lambda a, r=1.48: (ca+r*math.sin(a), r*math.cos(a))
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'; b.push(T(q*W, 0, 0) @ RY(q*pi/2)); b.box(.46, .34, .06, 0, 1.75, .015, .015, 'grey'); b.cube(.28, .17, .02, -.04, 1.75, .05, 'black'); b.box(.13, .22, .025, .16, 1.75, .055, .006, 'grey'); b.add([(-.27, 1.97, .02), (.27, 1.97, .02), (.27, 1.9, .24), (-.27, 1.9, .24)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey'); b.door(q*.5, ft+.05, 0, 'z+', .56, 1.16); b.push(T(-q*.72, .9, .015)); louvre(b, .4, .32, 4, d=.05); b.pop(); b.pop()
        rivets_(b, (q*(W+.004), ft+.1, .2), (q*(W+.004), ft+.1, 1.05), 9, X, .014); b.beam((q*W, 1.42, -1.25), (q*W, 1.42, 1.4), .024, .05, 'grey')
        y, z = at_(.78); b.lathe([(.27, -.14), (.27, .2), (.24, .26), (.12, .32), (0, .33)], q*.98, y, z-.1, 'y', 20, 'grey'); [b.push(T(q*.98, y+.1, z-.1) @ RY(a)) and b.box(.18, .13, .03, 0, 0, .265, .008, 'grey') and None or b.cube(.12, .07, .02, 0, 0, .285, 'glass') or b.pop() for a in (-.8, 0, .8)] and None
        for k in range(6): a = .1+.21*k; (y1, z1), (y2, z2) = at_(a, 1.49), at_(a, 1.61); b.tube([(q*.72-.13, y1, z1), (q*.72-.13, y2, z2), (q*.72+.13, y2, z2), (q*.72+.13, y1, z1)], .012, 5, 'rail') if q > 0 else None
        y, z = at_(1.95); b.lathe([(.13, -.06), (.13, .14), (.2, .17), (.2, .26), (.12, .31), (0, .32)], q*.9, y, z, 'y', 16, 'grey'); b.tube(bend([(q*.42, 1.6, -1.36), (q*.42, 1.6, -1.46), (q*1.2, 1.6, -1.46), (q*1.2, 1.6, -1.36)], .05, 3), .014, 5, 'rail')
    b.push(T(0, ft+.05, -1.38) @ RY(pi)); b.door(0, 0, 0, 'z+', .7, 1.2); b.pop(); b.box(.36, .08, .4, 0, ca+1.5, -.1, .02, 'grey')
    for x in (-.27, 0, .27): apron(g, x, .088, ty, tz, 1.26, -.45, 1.3, 12, 'dark'); g.lathe([(0, 1.1), (.06, 1.1), (.06, 1.16)]+[(r, 1.18+.052*k+d) for k in range(6) for r, d in ((.052, 0), (.052, .022), (.034, .027), (.034, .046))]+[(.032, 1.5), (.026, 1.72), (.03, 1.74), (.052, 1.92), (.046, 1.92), (.016, 1.8), (0, 1.8)], x, ty, tz, 'z', 12, 'gun')
    return ty, tz


def rack28(b, g):
    """The 12 cm rocket mounting: the bolted ring and pedestal with its webs, the turning table, two pierced arms, the aimer's cab with its splinter plates, glass, seat and wheels to one side, his mate's case to the other;
    between them the rack, four rows of seven tubes held in three frames, a tie round it, blast plate behind. The tubes are solid."""
    ty, tz = 1.5, .0
    b.lathe([(0, 0), (.9, 0), (.9, .05), (.82, .08), (.62, .13), (.46, .28), (.4, .6), (.52, .68), (.52, .74), (0, .74)], ax='y', seg=40, mat='grey'); b.bolts(22, .85, 0, .055, 0, r=.018); [put(b, RY(2*pi*k/8), P.side, [(.42, .1), (.78, .08), (.42, .56)], .025, 0, mat='grey') for k in range(8)]
    b.box(1.62, .1, .84, 0, .8, 0, .02, 'grey'); [b.beam((-.8, .74, z), (.8, .74, z), .08, .1, 'grey') for z in (-.3, .3)]
    for q in (-1, 1): o = [(-.36, .85), (.36, .85), (.2, ty+.1), (.1, ty+.18), (-.1, ty+.18), (-.2, ty+.1)]; cheek(b, o, .04, q*.72, q, [[(.12*math.cos(a), 1.12+.12*math.sin(a)) for a in [2*pi*i/12 for i in range(12)]]], ((-.26, .9, -.15, 1.5), (.26, .9, .15, 1.5))); b.cyl(.13, .06, q*.77, ty, tz, 'x', 18, .012, 'grey'); b.cyl(.07, .08, q*.83, ty, tz, 'x', 14, .012, 'dark')
    # the aimer's side: floor, plates before and beside him, glass, seat, wheels, sight
    fl = [(-1.75, -.7), (-.86, -.7), (-.86, .52), (-1.75, .52)]; b.prism(fl, .5, .535, 'dark'); tread(b, fl, .535, .24, .08); [b.beam((-.7, .78, z), (-1.7, .52, z), .06, .08, 'grey') for z in (-.3, .3)]; b.tube([(x, .52, z) for x, z in fl], .02, 5, 'grey', closed=True)
    sh = [(-1.78, -.1), (-1.78, .34), (-1.6, .56), (-.92, .56)]; b.wall(sh[::-1] if False else sh, .52, 1.86, .025); b.tube([(x, 1.86, z) for x, z in sh], .024, 6, 'grey'); [b.beam((x, .54, z), (x, 1.84, z), .04, .03, 'grey') for x, z in ((-1.74, .3), (-1.3, .52), (-.95, .52))]
    b.push(T(-1.25, 1.6, .56)); b.box(.5, .32, .05, 0, 0, .02, .012, 'grey'); b.cube(.36, .18, .02, 0, 0, .05, 'glass'); b.add([(-.27, .19, .02), (.27, .19, .02), (.27, .13, .22), (-.27, .13, .22)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey'); b.pop()
    seat_(b, -1.3, -.32, .86, .53); gearbox(b, -1.12, 1.18, .3, 1, .24, .34, .24); gearbox(b, -1.5, 1.05, .3, 1, .18, .26, .2); pedal(b, -1.3, .2, .53); sights(b, -1.3, 1.98, .3, .13); b.tube(bend([(-1.75, .53, -.66), (-1.75, 1.4, -.68), (-1.75, 1.4, -.12)], .1, 4), .017, 6, 'rail')
    b.box(.36, .6, .5, 1.02, 1.14, 0, .03, 'grey'); b.box(.3, .5, .02, 1.02, 1.14, .26, .006, 'grey'); b.handwheel(.16, 1.02, 1.2, -.36, ax='z', mat='dark', knob=True); b.rod((1.02, 1.2, -.24), (1.02, 1.2, -.36), .016, 6, 'dark'); b.beam((.8, .84, 0), (1.02, .86, 0), .3, .05, 'grey'); b.tube(bend([(1.02, .84, .1), (1.02, .6, .1), (.6, .5, .1), (.45, .3, .1)], .12, 4), .024, 6, 'dark')
    for z in (-.66, .0, .62): g.box(1.3, .84, .05, 0, ty, z, .012, 'grey'); [g.beam((-.65, ty+q*.42, z), (.65, ty+q*.42, z), .075, .02, 'grey') for q in (-1, 1)]
    for q in (-1, 1): g.box(.04, .84, 1.32, q*.64, ty, -.02, .01, 'grey'); [g.beam((q*.665, ty-.36, z0), (q*.665, ty+.36, z1), .05, .02, 'grey') for z0, z1 in ((-.6, -.05), (-.05, -.6), (.05, .58), (.58, .05))]
    [g.beam((-.64, ty+q*.43, 0), (.64, ty+q*.43, 0), .06, .03, 'grey') for q in (-1, 1)]; g.box(1.3, .84, .04, 0, ty, -.94, .01, 'dark'); [g.beam((p*.6, ty+q*.38, -.94), (p*.6, ty+q*.38, -.66), .05, .05, 'grey') for p in (-1, 1) for q in (-1, 1)]
    for i in range(7):
        for j in range(4): g.lathe([(0, -.82), (.066, -.82), (.066, .86), (.074, .87), (.074, .9), (.058, .9), (.054, .88), (.04, .95), (0, .99)], -.51+.17*i, ty-.285+.19*j, 0, 'z', 9, 'dark')
    g.cyl(.075, 1.42, 0, ty, tz, 'x', 16, .01, 'grey'); return ty, tz


KINDS = {**KINDS, 'h127t': (twin127, 2), 'h127m': (twin127, 2), 'h127sf': (twin127s, 2), 'aa25t': (triple25, 3), 'aa25tf': (triple25s, 3), 'aa25s': (single25, 1), 'rk12': (rack28, 28)}
