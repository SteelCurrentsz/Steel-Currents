"""Steel Currents: Naval Battles. The Imperial Navy's lighter mountings, drawn over again piece by
piece for a look from close by: treads, stiffeners, seats, rails, sights, cables, covers. What a man sees
of each from outside, and no more: whatever is inside a breech, a cradle or a rack is a solid block.
Metres, a mounting's middle at the deck, +z the way it points; `b` turns, `g` lifts as well."""
from ijn import *
from ijn import hood_, arc_
from fine import *


def barrel25(g, x, ty, tz, seg=8):
    """The outside of one, off the gun photographed on Guam in October 1944 (2.296 m over all): its cooling ribs, the step after them, a slim taper, the long cone at its mouth, bored."""
    g.lathe([(0, .2), (.056, .2), (.056, .262)]+[(r, .27+.0627*k+d) for k in range(9) for r, d in ((.049, 0), (.049, .028), (.034, .033), (.034, .058))]+[(.037, .84), (.037, .885), (.03, .895), (.0225, 1.375), (.0285, 1.38), (.0285, 1.402), (.0235, 1.408), (.037, 1.585), (.0325, 1.585), (.0145, 1.48), (.0125, 1.475), (.0125, 1.41), (0, 1.41)], x, ty, tz, 'z', seg, 'gun')


def oval(cx, cy, rx, ry, n=10): return [(cx+rx*math.cos(2*pi*i/n), cy+ry*math.sin(2*pi*i/n)) for i in range(n)]


def box25(p, x, y, z, a=0.0, coarse=False):
    """A box of fifteen: slanted plates pierced with two round windows a side, the rounds showing through behind their bars, its lips and strap. Its foot at (x, y, z)."""
    with p.at(T(x, y, z) @ RX(a)):
        o = [(-.1, 0), (.1, 0), (.045, .44), (-.155, .44)]; p.side([(-.093, .004), (.093, .004), (.04, .43), (-.148, .43)], .052, 0, mat='dark')
        for q in (-1, 1):
            if coarse: p.side(o, .008, q*.034, mat='dark'); continue
            p.side(o, .009, q*.034, [oval(-.018, .13, .046, .046, 7), oval(-.052, .32, .046, .046, 7)], 'dark'); [p.cube(.004, .028, .085, q*.0285, v, w, 'brass') for v, w in ((.13, -.018), (.32, -.052))]
        p.box(.086, .022, .215, 0, .446, -.055, .005, 'gun'); p.box(.082, .03, .012, 0, .2, .078, .004, 'gun') if not coarse else None


def body25(g, x, ty, tz):
    """Its open-topped receiver: two side plates, the bolt lying between them, the block the barrel screws into, the buffer behind with its cap, the gas cylinder under the barrel, the arm the box of rounds is latched by."""
    o = [(-.6, -.075), (.2, -.075), (.2, .062), (.06, .085), (-.24, .085), (-.34, .05), (-.6, .035)]
    for q in (-1, 1): g.side([(z+tz, y+ty) for z, y in o], .014, x+q*.05, mat='gun'); g.cube(.012, .04, .34, x+q*.062, ty-.035, tz-.36, 'gun'); [g.cube(.012, .02, .02, x+q*.06, ty+v, tz+w, 'dark') for v, w in ((.02, .12), (.02, -.16), (-.005, -.52))]
    g.cube(.1, .02, .8, x, ty-.07, tz-.2, 'gun'); g.cyl(.034, .5, x, ty-.012, tz-.32, 'z', 9, .006, 'dark'); g.box(.05, .05, .12, x, ty+.012, tz-.5, .008, 'dark'); g.box(.125, .165, .1, x, ty-.006, tz+.2, .016, 'gun')
    g.lathe([(0, -.735), (.028, -.735), (.036, -.725), (.036, -.665), (.05, -.655), (.05, -.6), (0, -.6)], x, ty-.02, tz, 'z', 10, 'gun'); g.tube(bend([(x+.062, ty+.03, tz-.44), (x+.1, ty+.035, tz-.44), (x+.1, ty+.035, tz-.5)], .02, 3), .008, 5, 'dark')
    g.cyl(.021, .66, x, ty-.078, tz+.53, 'z', 7, .005, 'gun'); g.cyl(.03, .05, x, ty-.078, tz+.86, 'z', 8, .006, 'gun'); g.box(.05, .1, .03, x, ty-.045, tz+.845, .006, 'gun'); g.box(.04, .06, .03, x, ty-.05, tz+.5, .005, 'gun')
    box25(g, x, ty+.075, tz-.06); g.tube(bend([(x, ty+.08, tz-.2), (x, ty+.2, tz-.23), (x, ty+.215, tz-.175)], .03, 3), .01, 5, 'gun'); g.box(.09, .04, .03, x, ty+.105, tz+.055, .006, 'gun')


def seat_(b, x, z, h=.62, y=.3):
    """A layer's seat off the twin on Guam: a round dished pan on a stalk with its bent arm, a back of plate bent round him with a rolled edge, pierced, on two stays."""
    b.tube(bend([(x*.55, y+.08, z*.35), (x, y+.1, z*.8), (x, y+.1, z), (x, h-.02, z)], .1, 4), .026, 7, 'grey'); b.lathe([(0, 0), (.1, 0), (.17, .012), (.2, .05), (.19, .06), (.16, .03), (0, .018)], x, h, z, 'y', 12, 'dark'); b.lathe([(.05, -.06), (.05, 0)], x, h, z, 'y', 8, 'grey')
    ar = [(x+.2*math.sin(a), z-.2*math.cos(a)) for a in [lerp(-1.25, 1.25, i/8) for i in range(9)]]; b.wall(ar, h+.13, h+.37, .012, 'dark'); [b.tube([(u, v, w) for u, w in ar], .011, 5, 'grey') for v in (h+.13, h+.37)]; b.tube([(x, h+.25, z-.187)] + [(x+.17*math.sin(a), h+.25, z-.186*math.cos(a)) for a in (.35, .7, 1.05)], .008, 4, 'canvas') if False else None
    [b.tube(bend([(x+q*.08, h-.0, z-.1), (x+q*.09, h+.05, z-.2), (x+q*.09, h+.16, z-.187)], .04, 3), .011, 5, 'grey') for q in (-1, 1)]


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


def mount25(b, g, X, xs, R=.86, deep=1.12):
    """The Type 96's carriage for two or three, off the mounts photographed on Guam and at Rabul: a bolted ring, the turning table, two pierced stands with rounded heads; the guns in one cradle, a pierced yoke cast over their barrels with an arm of
    lattice out either side to a ring sight; layer and trainer in bent-backed seats at their wheels, the sight's computing drum at the layer's hand, boxes of rounds in a rack behind."""
    ty, tz = 1.42, .05; F_ = X+.1; S = F_+.3
    b.lathe([(0, 0), (R, 0), (R, .045), (R-.05, .06), (R-.13, .075), (R-.15, .19), (0, .19)], ax='y', seg=36, mat='grey'); b.bolts(16, R-.055, 0, .055, 0, r=.019); b.lathe([(R-.17, .19), (R-.09, .2), (R-.09, .27), (0, .27)], ax='y', seg=32, mat='grey')
    fl = mirror([(X+.06, -deep), (S+.24, -.74), (S+.32, -.2), (S+.32, .34), (X+.28, .74)]); b.prism(fl, .27, .3, 'dark'); b.tube([(x, .285, z) for x, z in fl], .02, 5, 'grey', closed=True); tread(b, fl, .3, .24, .085, inside=lambda x, z: abs(x) > X-.05 or z < -.45)
    for q in (-1, 1):
        o = [(-.36, .3), (.36, .3), (.2, 1.02)]+[(tz+.135*math.cos(a), ty+.135*math.sin(a)) for a in [lerp(-.25, pi+.25, i/9) for i in range(10)]]+[(-.12, 1.02)]
        cheek(b, o, .035, q*F_, q, [[(-.13, .42), (.13, .42), (.09, .74), (-.08, .74)], oval(.035, .98, .06, .09)], ((-.25, .32, -.13, .98), (.26, .32, .16, .98))); [b.bolt(q*(F_+.055), .31, z, .015) for z in (-.3, -.1, .1, .3)]; b.beam((q*(F_+.05), .315, -.36), (q*(F_+.05), .315, .36), .09, .03, 'grey')
        b.lathe([(.115, 0), (.115, .045), (.1, .06), (.07, .065), (.06, .1), (0, .105)], q*(F_+.018), ty, tz, 'x' if q > 0 else '-x', 20, 'grey'); b.bolts(6, .092, q*(F_+.076), ty, tz, ax='x', r=.01)
        gearbox(b, q*S, .97, .26, 1, .2, .26, .26); b.beam((q*(F_+.02), .9, .24), (q*(S-.08), .94, .26), .1, .06, 'grey'); b.beam((q*S, .31, .3), (q*S, .84, .28), .07, .07, 'grey'); seat_(b, q*(S+.02), -.5); pedal(b, q*(S+.02), .56)
        b.tube(bend([(q*(S+.19), .3, -.68), (q*(S+.19), .98, -.7), (q*(X+.1), .98, -deep+.05), (q*(X+.04), .3, -deep+.05)], .1, 4), .016, 6, 'rail'); b.tube([(q*(S+.19), .64, -.69), (q*(X+.07), .64, -deep+.05)], .011, 5, 'rail')
    b.beam((-F_, .42, -.28), (F_, .42, -.28), .05, .1, 'grey'); b.beam((-F_, .42, .28), (F_, .42, .28), .05, .1, 'grey')
    # the computing drum of the sight on its bracket at the layer's hand, its two dials, the shaft to it
    c = -(X+.76); b.beam((-(F_+.03), 1.12, -.06), (c, 1.3, -.1), .06, .05, 'grey'); b.lathe([(0, -.1), (.07, -.1), (.08, -.06), (.15, -.045), (.16, -.03), (.16, .03), (.145, .05), (.13, .055), (.125, .045), (0, .045)], c, 1.46, -.1, 'y', 22, 'grey'); b.rod((c, 1.28, -.1), (c, 1.38, -.1), .035, 8, 'grey'); b.lathe([(.1, 0), (.1, .03), (.08, .04), (.075, .03), (0, .03)], c, 1.53, -.16, 'z', 16, 'grey', r=RY(pi)); b.cyl(.012, .16, c, 1.46, -.32, 'z', 6, .002, 'dark'); b.handwheel(.06, c, 1.46, -.4, ax='z', mat='dark', knob=False)
    for k in range(3): box25(b, -.13+.13*k, .3, -deep+.2, 0, True)
    b.box(.46, .1, .03, 0, .42, -deep+.32, .006, 'grey'); b.box(.46, .1, .03, 0, .42, -deep+.04, .006, 'grey'); [b.box(.02, .12, .3, q*.23, .36, -deep+.18, .004, 'grey') for q in (-1, 1)]
    # the cradle
    g.cyl(.06, 2*F_-.05, 0, ty, tz-.0, 'x', 16, .008, 'grey') if False else [g.cyl(.075, F_-X-.02, q*(X+(F_-X)/2-.0), ty, tz, 'x', 16, .006, 'grey') for q in (-1, 1)]
    for q in (-1, 1): g.side([(tz+z, ty+y) for z, y in ((-.5, -.17), (-.1, -.2), (.2, -.2), (.33, -.12), (.33, .1), (.27, .2), (.2, .2), (.16, .1), (-.12, .1), (-.5, -.04))], .024, q*X, [oval(tz-.3, ty-.1, .07, .035), oval(tz+.2, ty-.06, .05, .06)], 'grey')
    w = X+.03; hs = [oval((a+c_)/2, ty+.155, abs(c_-a)/2-.05, .034) for a, c_ in zip(xs, xs[1:])]
    g.front([(-w, ty+.07), (w, ty+.07), (w, ty+.17), (w-.07, ty+.225), (-w+.07, ty+.225), (-w, ty+.17)], .04, tz+.3, hs, 'grey', .008); g.box(2*X, .05, .06, 0, ty-.15, tz+.29, .01, 'grey'); g.flat([(-X, tz-.5), (X, tz-.5), (X, tz+.26), (-X, tz+.26)], .016, ty-.165, [oval(x, tz+z, .055, .13, 10) for x in xs for z in (-.28, .05)], 'grey')
    g.side([(tz+r_*math.sin(a), ty-r_*math.cos(a)) for r_, A in ((.36, [lerp(-1.35, .55, i/14) for i in range(15)]), (.31, [lerp(.55, -1.35, i/14) for i in range(15)])) for a in A], .03, X-.05, mat='dark'); [g.rod((X-.05, ty-.17, tz+z), (X-.05, ty-.32*math.cos(a), tz+.32*math.sin(a)), .013, 5, 'grey') for z, a in ((-.3, -1.2), (.15, .5))]
    for q in (-1, 1):
        e = X+.37; zf = tz+.29; g.tube([(q*X, ty+.19, zf), (q*e, ty+.2, zf-.03)], .014, 6, 'grey'); g.tube([(q*X, ty+.09, zf), (q*e, ty+.17, zf-.03)], .014, 6, 'grey'); [g.rod((q*(X+a), ty+v, zf-.01), (q*(X+c_), ty+u, zf-.02), .007, 4, 'grey') for a, v, c_, u in ((.08, .11, .14, .195), (.14, .195, .2, .135), (.2, .135, .26, .195))]
        g.cyl(.022, .12, q*e, ty+.2, zf-.03, 'y', 10, .005, 'grey'); g.rod((q*e, ty+.26, zf-.03), (q*e, ty+.31, zf-.03), .008, 5, 'dark'); [g.ring(.085*k, .005, q*e, ty+.39, zf-.03, 'z', 14, 3, 'dark') for k in (1, .45)]; [g.rod((q*e-.085*math.cos(a), ty+.39-.085*math.sin(a), zf-.03), (q*e+.085*math.cos(a), ty+.39+.085*math.sin(a), zf-.03), .0038, 4, 'dark') for a in (0, pi/2)]
        g.rod((q*e, ty+.21, zf-.03), (q*e, ty+.21, zf-.32), .009, 5, 'grey'); g.rod((q*e, ty+.21, zf-.31), (q*e, ty+.39, zf-.31), .006, 4, 'dark'); g.lathe([(0, 0), (.011, .011), (0, .022)], q*e, ty+.385, zf-.31, 'y', 6, 'dark')
    for x in xs: body25(g, x, ty, tz); barrel25(g, x, ty, tz)
    return ty, tz


def triple25(b, g): return mount25(b, g, .42, (-.27, 0, .27))
def twin25(b, g): return mount25(b, g, .29, (-.15, .15), .72, 1.02)


def single25(b, g):
    """The single on its cone: feet bolted down, webs between, the swivel with its clamp, two shoulder rests with their pads, the ring sight on its stalk."""
    ty, tz = 1.42, .02
    b.lathe([(0, 0), (.42, 0), (.42, .035), (.3, .05), (.2, .12), (.135, .3), (.11, .46), (.115, .54), (.155, .55), (.155, .6), (.17, .61), (.17, .655), (0, .655)], ax='y', seg=24, mat='grey'); b.bolts(9, .37, 0, .035, 0, r=.018)
    for a in range(3): b.push(RY(2*pi/3*a+pi/6)); b.side([(.13, .05), (.4, .04), (.4, .08), (.125, .42)], .018, 0, [oval(.22, .16, .045, .045, 8)], mat='grey'); b.pop()
    b.handwheel(.09, .29, .575, 0, ax='x', mat='dark', knob=False); b.rod((.1, .575, 0), (.29, .575, 0), .014, 5, 'dark')
    for q in (-1, 1): b.side([(-.14, .655), (.14, .655), (.075, 1.05), (.065, ty)]+[(tz+.07*math.cos(a), ty+.07*math.sin(a)) for a in (.3, .9, 1.57, 2.2, 2.8)]+[(-.045, ty), (-.055, 1.05)], .022, q*.115, [oval(0, .8, .05, .07, 8)], 'grey'); b.beam((q*.128, .66, 0), (q*.128, 1.33, .01), .05, .014, 'grey'); b.cyl(.05, .05, q*.15, ty, tz, 'x', 14, .008, 'grey'); b.cyl(.024, .1, q*.17, ty, tz, 'x', 10, .006, 'dark')
    body25(g, 0, ty, tz); barrel25(g, 0, ty, tz); [g.cyl(.035, .05, q*.082, ty, tz, 'x', 10, .004, 'grey') for q in (-1, 1)]
    for q in (-1, 1): g.tube(bend([(q*.21, ty, tz+.06), (q*.21, ty-.03, tz-.55), (q*.22, ty-.08, tz-.9), (q*.22, ty+.08, tz-1.0)], .1, 4), .017, 7, 'grey'); g.cyl(.045, .035, q*.21, ty, tz, 'x', 12, .006, 'grey'); g.box(.09, .2, .05, q*.22, ty+.04, tz-1.02, .018, 'canvas'); g.tube(bend([(q*.214, ty-.04, tz-.62), (q*.2, ty-.15, tz-.66), (q*.2, ty-.24, tz-.72)], .05, 3), .015, 6, 'dark')
    g.tube([(-.06, ty+.05, tz+.18), (-.17, ty+.12, tz+.18), (-.17, ty+.28, tz+.18)], .01, 5, 'grey'); [g.ring(.09*k, .005, -.17, ty+.37, tz+.18, 'z', 16, 4, 'dark') for k in (1, .45)]; [g.rod((-.17-.09*math.cos(a), ty+.37-.09*math.sin(a), tz+.18), (-.17+.09*math.cos(a), ty+.37+.09*math.sin(a), tz+.18), .004, 4, 'dark') for a in (0, pi/2)]
    g.rod((-.17, ty+.14, tz+.18), (-.17, ty+.14, tz-.2), .008, 5, 'grey'); g.rod((-.17, ty+.14, tz-.19), (-.17, ty+.37, tz-.19), .006, 4, 'dark')
    return ty, tz


def twin127(b, g):
    """The 12.7 cm twin Type 89 with its shield (A1 Mod. 1), laid out by measure off the owner's two pictures of it, front and rear, and set beside the Australian War Memorial's photograph of one at Balikpapan. Three parts, no two alike: to port the
    layer's tall house, bent up and over him with two long lights in it, standing out past the ring on a pierced web; to starboard the trainer's low round-topped pod, two lids on its crown; between them a leaning face with its door, and over the guns
    a hood that lifts with them, four round-nosed cylinders through it. Behind: breeches, the loading platform with its trays of three, a fuze setter's station either side."""
    ty, tz = 2.49, -.05; ft = .19
    # ---- the ring and the floor, a well in it behind the guns
    b.lathe([(1.2, 0), (1.55, 0), (1.55, .185), (1.535, .2), (1.47, .2), (1.46, ft)], ax='y', seg=48, mat='grey'); b.bolts(24, 1.503, 0, .2, 0, r=.016)
    fl = [(1.47*math.cos(a), 1.47*math.sin(a)) for a in [2*pi*i/40 for i in range(40)]]; well = [(-.5, -.3), (-.5, -1.02), (.5, -1.02), (.5, -.3)]
    b.flat(fl, .03, ft-.015, [well], 'dark'); b.flat([(x*1.02, z*1.02) for x, z in well], .02, .05, mat='black'); b.tube([(x, ft+.004, z) for x, z in well], .018, 5, 'grey', closed=True); tread(b, fl, ft, .3, .1, inside=lambda x, z: z < -.1 and not (abs(x) < .62 and -1.15 < z < -.2))

    # ---- to port: the layer's house. P is its outline from the side, (z, y), from the floor up its face, over, and down to the eave behind
    ez, ey, rz, ry = -.29, 2.47, 1.05, 1.25; top_ = [(ez+rz*math.cos(a), ey+ry*math.sin(a)) for a in [lerp(0, 2.51, i/18) for i in range(19)]]
    P_ = [(.86, 1.43), (.83, 1.9), (.79, 2.33)]+top_[1:]; X0, W = .8, 2.29; B = Bent(P_); n = len(P_); I = B.inset(.028); a_hi = 11                                          # the lights run from (.79, 2.33) to the crown
    LX = [(1.27, 1.57), (1.8, 2.12)]; xs = [X0, 1.27, 1.57, 1.8, 2.12, W]
    for u, v in zip(xs, xs[1:]):
        for O_, m_, s in ((P_, 'grey', 1), (I, 'dark', -1)): b.add([(x, y, z) for x in (u, v) for z, y in O_], [(i, n+i, n+i+1, i+1)[::s] for i in range(n-1) if not ((u, v) in LX and 2 <= i < a_hi)], m_)
    for u, v in LX:                                                        # the plate's thickness round each light, its bead, the coaming within
        for x, s in ((u, 1), (v, -1)): b.add([(x, y, z) for O_ in (P_, I) for z, y in O_[2:a_hi+1]], [(i, i+1, 10+i+1-10+(a_hi-1), i+(a_hi-1)) if s > 0 else (i, i+(a_hi-1), i+1+(a_hi-1), i+1) for i in range(a_hi-2)], 'grey'); b.tube([(x-s*.012, y+.008*(k > 3), z+.01) for k, (z, y) in enumerate(P_[2:a_hi+1])], .013, 5, 'grey')
        for i, s in ((2, 1), (a_hi, -1)): (z0, y0), (z1, y1) = P_[i], I[i]; b.add([(u, y0, z0), (v, y0, z0), (v, y1, z1), (u, y1, z1)], [(0, 3, 2, 1) if s > 0 else (0, 1, 2, 3)], 'grey'); b.tube([(u, y0, z0+.01), (v, y0, z0+.01)], .013, 5, 'grey')
    b.tube([(1.685, y, z) for z, y in B.inset(-.004)], .014, 5, 'grey'); b.tube([(1.72, y, z) for z, y in B.inset(-.004)], .009, 4, 'grey')                                  # the joint of its two plates, welted
    b.tube([(X0, .015+P_[0][1], P_[0][0]), (W, .015+P_[0][1], P_[0][0])], .02, 5, 'grey'); [b.rod((x, 1.455, .885), (x+.42, 1.455, .885), .011, 5, 'rail') for x in (.98, 1.45)]; [b.box(.05, .05, .03, x, 1.455, .875, .008, 'grey') for x in (.98, 1.2, 1.4, 1.45, 1.66, 1.87)]
    # its outer side: one flat plate, its foot rising aft with three holes through it, flanged, two long stays down it, the steps, its rivets
    sp = P_[:-1]+[(-1.03, P_[-2][1]-.05), (-1.0, 1.44), (-.1, 1.2), (.58, 1.24)]; ho = [oval(-.23, 1.36, .06, .075, 12), oval(-.42, 1.4, .05, .065, 12), oval(-.6, 1.44, .04, .05, 10)]; b.side(sp, .028, W-.014, ho, 'grey', .006)
    b.tube([(W-.006, y, z) for z, y in P_], .02, 6, 'grey'); b.beam((W+.006, 1.44, .84), (W+.006, 1.24, .58), .03, .02, 'grey'); b.beam((W+.006, 1.24, .58), (W+.006, 1.2, -.1), .03, .02, 'grey'); b.beam((W+.006, 1.2, -.1), (W+.006, 1.44, -1.0), .03, .02, 'grey')
    for a, c, w in (((-.67, 3.56), (.72, 2.17), .06), ((-.98, 3.16), (.73, 1.46), .035), ((-.98, 3.06), (.63, 1.44), .035)): b.beam((W+.018, a[1], a[0]), (W+.018, c[1], c[0]), .045, w, 'grey')
    b.lathe([(.085, 0), (.085, .018), (.07, .03), (0, .034)], W, 1.62, .66, 'x', 14, 'grey')
    with b.at(T(W, 0, 0) @ RY(pi/2)):
        for k in range(7): b.push(T(.31+.05*(k % 2), 1.55+.27*k, .012)); b.tube([(-.13, .07, 0), (-.13, 0, .11), (.13, 0, .11), (.13, .07, 0)], .013, 5, 'rail'); b.pop()
        [stud(b, -z, y, .001, .011, .01) for z, y, *_ in [Bent(B.inset(.06)).at(k*.155) for k in range(1, 26)]]; [stud(b, x, y, .001, .011, .01) for k in range(8) for x, y in ((.93, 1.56+.2*k),)]; [stud(b, lerp(-.52, .9, k/9), lerp(1.3, 1.5, abs(k-4)/5), .001, .011, .01) for k in range(10)]
    # behind: the eave's lip, the wall that is left either side of the way in, a box on it, the step slung below
    zc, yc = P_[-1]; b.beam((X0, yc-.055, zc+.005), (W, yc-.055, zc+.005), .02, .13, 'grey'); b.beam((X0, yc-.115, zc+.05), (W, yc-.115, zc+.05), .1, .02, 'grey'); b.box(.3, 1.66, .025, W-.16, 2.27, -.995, .006, 'grey'); b.beam((W-.31, 1.44, -1.0), (W-.31, 3.1, -1.0), .03, .05, 'grey'); b.beam((X0+.03, 2.55, -1.0), (X0+.03, 3.1, -1.0), .05, .05, 'grey')
    [b.beam((1.72+.3*k, 1.46, -.97), (1.72+.3*k, .42, -1.1), .03, .03, 'grey') for k in (0, 1)]; b.beam((1.72, .75, -1.06), (2.02, .75, -1.06), .02, .02, 'grey'); b.flat([(1.68, -1.05), (2.06, -1.05), (2.06, -1.33), (1.68, -1.33)], .02, .41, [oval(1.76+.11*i, -1.12-.07*j, .024, .024, 6) for i in range(3) for j in range(3)], 'grey')
    # inboard: the lunette over the hood, and the narrow tread of steps that runs from the floor up its face and over
    lu = [q for q in P_ if q[1] > 3.12]; b.side(lu+[(lu[-1][0], 3.16), (lu[0][0], 3.05)], .022, X0+.011, mat='grey', c=.004); b.beam((X0+.025, 3.05, lu[0][0]), (X0+.025, 3.16, lu[-1][0]), .05, .03, 'grey')
    Lf = Bent([(.97, ft), (.93, .7), (.885, 1.2), (.86, 1.62), (.845, 1.86)]); x0, x1 = .6, .9
    for d, m_, r_ in ((0, 'grey', 1), (.03, 'dark', -1)): o = Lf.inset(d) if d else Lf.o; b.add([(x, y, z) for x in (x0, x1) for z, y in o], [(i, 5+i, 6+i, i+1)[::r_] for i in range(4)], m_)
    for x, s in ((x0, -1), (x1, 1)): b.add([(x, y, z) for z, y in Lf.o]+[(x, y, z-.2) for z, y in Lf.o], [(i, i+1, 6+i, 5+i)[::-s] for i in range(4)], 'grey'); b.add([(x-s*.02, y, z) for z, y in Lf.o]+[(x-s*.02, y, z-.2) for z, y in Lf.o], [(i, i+1, 6+i, 5+i)[::s] for i in range(4)], 'dark'); b.tube([(x, y, z) for z, y in Lf.o], .016, 5, 'grey'); b.tube([(x, y, z-.2) for z, y in Lf.o], .012, 5, 'grey')
    for k in range(6): [(b.push(Lf.frame(.12+.29*k+.06*j, x, .0)), b.tube([(-.075, .055, 0), (-.075, 0, .085), (.075, 0, .085), (.075, .055, 0)], .011, 5, 'rail'), b.pop()) for j, x in enumerate((.675, .825))]
    b.box(.4, .36, .03, .82, 1.76, .87, .01, 'grey', RX(-.06)); [b.bolt(.66+.32*i, 1.62+.27*j, .885, .014, ax='z') for i in (0, 1) for j in (0, 1)]                              # the lap between the two
    xa, xb = X0+.02, 1.13; V = B.span(.5, B.c[a_hi+4]); b.add([(x, B.at(t)[1]-B.at(t)[2]*o, B.at(t)[0]+B.at(t)[3]*o) for x, o in ((xa, .002), (xa+.01, .02), (xb-.01, .02), (xb, .002)) for t in V], [(j*len(V)+i, (j+1)*len(V)+i, (j+1)*len(V)+i+1, j*len(V)+i+1) for j in range(3) for i in range(len(V)-1)], 'grey')
    for k in range(9): [(b.push(B.frame(.62+.265*k+.05*j, x, .02)), b.tube([(-.07, .055, 0), (-.07, 0, .085), (.07, 0, .085), (.07, .055, 0)], .011, 5, 'rail'), b.pop()) for j, x in enumerate((.895, 1.055))]
    # the web it stands out on: pierced, flanged along its foot, a bracket to the ring; the frames inside it
    wa, wb = Vector((.88, 0, .8)), Vector((2.26, 0, .6)); u_ = (wb-wa).normalized(); L_ = (wb-wa).length
    with b.at(Matrix(((u_.x, 0, -u_.z, wa.x), (0, 1, 0, 0), (u_.z, 0, u_.x, wa.z), (0, 0, 0, 1)))): b.plate([(0, .3), (.62, .56), (L_, 1.12), (L_, 1.44), (0, 1.44)], .025, [oval(.24, .98, .15, .18, 18), oval(.68, 1.08, .14, .16, 18), oval(1.08, 1.22, .1, .11, 16)], None, .005, 'grey'); b.beam((0, .3, -.03), (.62, .56, -.03), .02, .07, 'grey'); b.beam((.62, .56, -.03), (L_, 1.12, -.03), .02, .07, 'grey')
    b.side([(.55, ft), (.55, 1.3), (-.95, 1.44), (-.95, 1.3), (-.55, .75), (-.4, ft)], .03, 1.24, [oval(.2, .72, .2, .3, 14), oval(-.36, 1.02, .13, .17, 12)], 'grey'); b.beam((1.24, 1.38, -.6), (W-.03, 1.4, -.6), .06, .06, 'grey'); b.beam((1.24, 1.3, .1), (W-.03, 1.28, .1), .06, .06, 'grey'); b.rod((1.28, ft, -.2), (1.9, 1.3, -.2), .03, 7, 'grey')
    for t in (1.7, 2.75, 3.6): z, y, dz, dy = B.at(t); [b.beam((p0, y+dz*.06, z-dy*.06), (p1, y+dz*.06, z-dy*.06), .06, .05, 'grey') for p0, p1 in ((X0+.03, 1.25), (1.6, 1.78), (2.14, W-.03))]
    b.beam((1.685, 1.44, .8), (1.685, 2.4, .72), .05, .06, 'grey'); [b.beam((1.685, B.inset(.06)[i][1], B.inset(.06)[i][0]), (1.685, B.inset(.06)[i+1][1], B.inset(.06)[i+1][0]), .05, .06, 'grey') for i in range(2, n-1, 1)]
    # the layer at his sight: the long glass on its stand, its cases and wheels, his seat
    b.flat([(1.26, -.92), (2.24, -.92), (2.24, -.14), (1.26, -.14)], .025, 1.42, [oval(1.4+.23*i, -.78+.17*j, .05, .035, 6) for i in range(4) for j in range(4)], 'dark'); b.beam((1.44, 1.4, .24), (1.44, 2.42, .2), .09, .09, 'grey'); gearbox(b, 1.5, 2.12, .1, 1, .26, .34, .3); gearbox(b, 2.0, 2.0, .16, 1, .22, .28, .26); b.beam((2.0, 1.4, .2), (2.0, 1.9, .2), .07, .07, 'grey')
    for y, z0, z1, r in ((2.66, -.34, .5, .05), (2.84, -.1, .42, .035)): b.cyl(r, z1-z0, 1.42, y, (z0+z1)/2, 'z', 12, .008, 'grey'); b.cyl(r*1.35, .09, 1.42, y, z1, 'z', 12, .012, 'dark'); b.cyl(r*1.25, .1, 1.42, y, z0, 'z', 12, .02, 'dark')
    b.beam((1.42, 2.4, .2), (1.42, 2.86, .2), .07, .05, 'grey'); b.cyl(.13, .1, 1.98, 2.36, .16, 'z', 18, .02, 'grey'); [b.ring(.05, .008, 1.98+q*.055, 2.36, .1, 'z', 12, 4, 'dark') for q in (-1, 1)]; seat_(b, 1.72, -.52, 1.86, 1.42)

    # ---- to starboard: the trainer's pod, round over the top fore and aft, its outer side in two flats
    cz, cy, r, yb, xi = .33, 1.65, .55, .32, -1.07; xo = lambda z: lerp(-1.97, -2.17, (z+.22)/.52) if z < .3 else lerp(-2.17, -1.98, (z-.3)/.58); zf = cz+r; za = cz-r
    A_ = [lerp(pi, 0, i/16) for i in range(17)]; Q = [(za, yb)]+[(cz+r*math.cos(a), cy+r*math.sin(a)) for a in A_]+[(zf, yb)]; m_ = len(Q); QB = Bent(Q); QI = [(z+dy*.025*(1), y-dz*.025*(1)) for z, y, dz, dy in [QB.at(c) for c in QB.c]]
    F = [(i, i+1, m_+i+1, m_+i) for i in range(1, m_-1)]; b.add([(x_, y, z) for k in (0, 1) for z, y in Q for x_ in ((xi, xo(z))[k],)], F, 'grey'); b.add([(x_, y, z) for k in (0, 1) for z, y in QI for x_ in ((xi, xo(z)+.025)[k],)], [f[::-1] for f in F], 'dark')
    for z0, z1 in ((za, .3), (.3, zf)):                                    # the outer flats, in upright slips so each stays flat
        zs = [z0]+[z for z, _ in Q[1:-1] if z0+1e-4 < z < z1-1e-4]+[z1]; yt = lambda z: cy+math.sqrt(max(0, r*r-(z-cz)**2)); V = [(xo(z), y, z) for z in zs for y in (yb, yt(z))]; b.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(zs)-1)], 'grey'); b.add([(x+.025, y-.01, z) for x, y, z in V], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(len(zs)-1)], 'dark')
    b.add([(xi, y, z) for z, y in Q[1:-1]]+[(xi, yb, zf), (xi, yb, za)], [tuple(range(m_))[::-1]], 'grey'); b.add([(xi-.02, y, z) for z, y in Q[1:-1]]+[(xi-.02, yb, zf), (xi-.02, yb, za)], [tuple(range(m_))], 'dark')
    b.tube([(xo(z)+.004, y, z) for z, y in Q], .02, 6, 'grey'); b.tube([(xi, y, z) for z, y in Q], .016, 5, 'grey'); ft_ = [(xi, za), (xo(za), za), (xo(.3), .3), (xo(zf), zf), (xi, zf)]; b.flat(ft_, .03, yb, mat='grey'); b.tube([(x, yb, z) for x, z in ft_], .02, 5, 'grey', closed=True); b.tube([(xo(.3), yb, .3), (xo(.3), cy+r, .3)], .009, 4, 'grey')
    for y in (.95, 1.5): b.tube([(xo(za)-.004, y, za), (xo(.3)-.004, y, .3), (xo(zf)-.004, y, zf)], .011, 4, 'grey')
    ah = [(-1.84, .5), (-1.44, .5), (-1.44, 1.42)]+[(-1.64+.2*math.cos(a), 1.42+.16*math.sin(a)) for a in [pi*k/8 for k in range(1, 8)]]+[(-1.84, 1.42)]; b.front([(xi, yb), (xi, cy), (xo(za), cy), (xo(za), yb)][::-1], .025, za+.0125, [ah], 'grey', .005); b.tube([(x, y, za-.008) for x, y in ah], .014, 5, 'grey', closed=True); b.cube(.4, .03, .05, -1.64, .98, za+.03, 'grey')
    for x, rr in ((-1.25, .15), (-1.79, .195)): z = .12 if rr < .18 else .13; y = cy+math.sqrt(r*r-(z-cz)**2); b.lathe([(rr*.86, -.12), (rr*.86, .035), (rr, .045), (rr, .095), (rr*.93, .115), (rr*.8, .12), (rr*.74, .132), (0, .135)], x, y, z, 'y', 22, 'grey', r=RX(-.2)); b.box(.09, .035, .06, x, y+.07, z-rr-.01, .01, 'grey')
    [(b.push(QB.frame(QB.L-.16-.27*k-.05*j, x, 0) @ RX(pi) @ RY(pi) @ RX(pi) @ RZ(pi)) if False else b.push(T(x, *[QB.at(QB.L-.16-.27*k-.05*j)[1], QB.at(QB.L-.16-.27*k-.05*j)[0]]) @ RX(-max(0, math.asin(max(-1, min(1, (QB.at(QB.L-.16-.27*k-.05*j)[1]-cy)/r)))) if QB.at(QB.L-.16-.27*k-.05*j)[1] > cy else 0)), b.tube([(-.1, .055, 0), (-.1, 0, .095), (.1, 0, .095), (.1, .055, 0)], .012, 5, 'rail'), b.pop()) for k in range(7) for j, x in enumerate((-1.8, -1.46))]
    b.beam((-1.3, .27, -.1), (-1.3, .27, .8), .1, .08, 'grey'); b.beam((-1.1, .27, .4), (-2.0, .27, .4), .08, .08, 'grey'); b.side([(.72, .3), (-.1, .3), (-.1, .06), (.5, .06)], .03, -1.5, mat='grey') if False else None
    b.beam((-1.62, .34, .2), (-1.62, 1.05, .3), .09, .09, 'grey'); b.box(.3, .34, .24, -1.62, 1.2, .34, .025, 'grey'); b.handwheel(.15, -1.62, 1.2, .16, ax='z', mat='dark', knob=True); b.lathe([(0, 0), (.15, .01), (.17, .05), (0, .03)], -1.62, .84, -.02, 'y', 14, 'dark'); b.rod((-1.62, .33, -.02), (-1.62, .84, -.02), .03, 7, 'grey')

    # ---- between: the leaning face, its corner turned to port, the door; pipes and levers in the gap beside the pod
    lean = lambda y: 1.39-.405*(y-ft); yt = 2.06; fp = [(-.52, .0), (.33, .0), (.57, -.18)]
    for d, mt, f in ((0, 'grey', 1), (.025, 'dark', -1)): V = [(x-(d if x > .5 else -d if x < 0 else 0), y, lean(y)+dz-d) for x, dz in fp for y in (ft, yt)]; b.add(V, [(0, 2, 3, 1)[::f], (2, 4, 5, 3)[::f]], mt)
    for x, dz, s in ((-.52, 0, -1), (.57, -.18, 1)): V = [(x, y, z) for y in (ft, yt) for z in (lean(y)+dz, .42)]; b.add(V, [(0, 2, 3, 1)[::-s]], 'grey'); b.add([(x-s*.022, y, z) for _, y, z in V], [(0, 2, 3, 1)[::s]], 'dark')
    b.tube([(x, yt, lean(yt)+dz) for x, dz in fp], .02, 6, 'grey'); b.tube([(x, ft+.01, lean(ft)+dz) for x, dz in fp], .02, 5, 'grey'); [b.tube([(x, ft, lean(ft)+dz), (x, yt, lean(yt)+dz)], .013, 5, 'grey') for x, dz in fp]
    with b.at(T(0, ft, lean(ft)) @ RX(-math.atan(.405))):                 # on the slope: +y up it, +z out
        dr = [(-.47, .36), (.24, .3), (.24, 1.15)]+[(.24-.12*(1-math.cos(a)), 1.15+.12*math.sin(a)) for a in (.5, 1.05, pi/2)]+[(-.36, 1.3), (-.47, 1.2)]; b.plate(dr, .022, (), T(0, 0, .008), .006, 'grey'); b.tube([(x, y, .012) for x, y in dr], .011, 5, 'grey', closed=True)
        for x, y, a in ((.245, .5, 0), (.245, .92, 0), (.02, 1.29, pi/2), (-.25, 1.3, pi/2)): b.push(T(x, y, .02) @ RZ(a)); b.box(.05, .085, .035, 0, 0, 0, .008, 'grey'); b.cyl(.014, .12, .02, 0, .014, 'y', 6, .002, 'dark'); b.pop()
        b.tube([(-.36, .62, .018), (-.36, .62, .07), (-.36, .8, .07), (-.36, .8, .018)], .011, 5, 'rail'); [stud(b, x, y, .001, .011, .01) for y in [.1+.2*k for k in range(10)] for x in (.29,)]; [stud(b, lerp(-.46, .28, k/6), 1.93, .001, .011, .01) for k in range(7)]
    for pts, r_ in (([(-.7, ft, .72), (-.7, .9, .74), (-.74, 1.5, .62), (-.74, 1.95, .5)], .022), ([(-.8, ft, .8), (-.8, .7, .82), (-.66, .85, .8), (-.66, 1.7, .58)], .016), ([(-.88, .5, .84), (-.62, .52, 1.02)], .014)): b.tube(bend(pts, .1, 3), r_, 6, 'dark')
    b.cyl(.075, .1, -.72, 1.0, .82, 'z', 14, .015, 'dark'); b.handwheel(.09, -.72, 1.0, .9, ax='z', mat='dark', knob=False); b.box(.14, .2, .12, -.74, 1.56, .66, .02, 'grey'); b.cyl(.05, .08, -.74, 1.6, .74, 'z', 12, .01, 'dark'); b.beam((-.76, ft, .62), (-.76, 2.0, .42), .06, .04, 'grey')

    # ---- the carriage: two cheeks up from the floor to the trunnions, struts out to the shield, the gear at their feet
    for q in (-1, 1):
        o = [(-.66, ft), (.6, ft), (.4, 1.2), (.2, ty)]+[(tz+.21*math.cos(a), ty+.21*math.sin(a)) for a in [lerp(.15, pi-.15, i/7) for i in range(8)]]+[(-.29, ty), (-.44, 1.2)]
        cheek(b, o, .05, q*.655, q, [oval(-.03, .85, .16, .3, 14), oval(-.03, 1.62, .13, .24, 12)], ((-.5, .4, -.3, 2.1), (.46, .4, .25, 2.1))); b.lathe([(.17, 0), (.17, .025), (.13, .035), (.1, .04), (.09, .05), (0, .052)], q*.7, ty, tz, 'x' if q > 0 else '-x', 20, 'dark'); b.beam((q*.66, ft+.02, -.66), (q*.66, ft+.02, .6), .16, .03, 'grey')
    b.beam((-.68, 1.25, .34), (-1.08, 1.1, .5), .06, .06, 'grey'); b.beam((.68, 1.1, .36), (.92, 1.1, .7), .06, .06, 'grey'); b.beam((-.66, .3, .56), (.66, .3, .56), .06, .14, 'grey')
    b.box(.24, .5, .3, -.88, ft+.25, .43, .03, 'grey'); b.box(.3, .34, .26, 1.0, ft+.17, .42, .03, 'grey'); b.cyl(.1, .24, 1.0, ft+.44, .42, 'x', 14, .02, 'dark'); b.cyl(.08, .16, -.88, ft+.58, .43, 'y', 14, .015, 'dark')
    # either side behind, a fuze setter's station: a wedge of plate with his rail bent over it, his cases and wheel, hung off a bracket from the floor
    for q, up, zb in ((-1, .12, 0), (1, .78, -.16)):
        x = q*1.5; b.push(T(x, up, zb) @ Matrix.Scale(1.0, 4)); b.side([(-.94, .92), (-1.5, .56), (-1.66, .56), (-1.66, 1.02), (-1.58, 1.1), (-.94, 1.6)], .024, q*.17, [oval(-1.22, .98, .11, .085, 12)], 'grey'); b.box(.38, .5, .03, 0, .82, -1.66, .01, 'grey'); b.beam((q*.17, 1.1, -1.58), (q*.17, 1.6, -.94), .055, .03, 'grey')
        b.tube([(-.19, .57, -1.68), (.19, .57, -1.68), (.19, 1.07, -1.68), (-.19, 1.07, -1.68)], .012, 5, 'grey', closed=True); b.box(.26, .36, .34, 0, .92, -1.28, .025, 'grey'); b.box(.2, .05, .24, 0, 1.12, -1.28, .012, 'dark'); b.cyl(.05, .03, -.04, 1.16, -1.28, 'y', 12, .006, 'brass'); b.handwheel(.12, -q*.2, .96, -1.28, ax='x', mat='dark', knob=True); b.rod((-q*.1, .96, -1.28), (-q*.2, .96, -1.28), .014, 5, 'dark')
        b.cyl(.06, .3, 0, 1.0, -1.0, 'z', 12, .012, 'dark'); b.tube(bend([(0, .8, -1.2), (.06, .66, -1.1), (.04, .6, -.9)], .06, 3), .016, 5, 'dark')
        b.tube(bend([(q*.15, 1.06, -1.64), (q*.15, 1.7, -1.64), (q*.15, 2.08, -1.0), (q*.15, 1.52, -.98)], .16, 4), .018, 6, 'rail'); b.tube([(q*.15, 1.44, -1.64), (q*.15, 1.6, -.98)], .011, 5, 'rail'); b.beam((q*.02, .6, -.92), (q*.02, .6, -1.62), .32, .03, 'grey'); b.pop(); yb_ = .58+up
        if q > 0: b.beam((1.5, yb_, -1.02+zb), (1.5, 1.4, -.3), .07, .08, 'grey'); b.beam((1.62, yb_, -1.5+zb), (1.62, .9, -.75), .05, .06, 'grey'); b.beam((1.62, .9, -.75), (1.3, .62, -.5), .05, .06, 'grey'); b.box(.2, .5, .14, 1.93, 2.1, -1.09, .015, 'dark'); b.rod((1.93, 2.3, -1.09), (1.93, 2.75, -1.03), .02, 6, 'dark')
        else: b.beam((-1.3, ft-.02, -.55), (-1.46, yb_, -1.36), .07, .08, 'grey'); b.beam((-1.28, .74, -.2), (-1.5, yb_+.02, -1.3), .06, .05, 'grey'); [b.rod((-1.36, y, -1.0), (-1.62, y-.02, -.21), .016, 6, 'grey') for y in (.98, 1.12)]
    b.tube(bend([(1.75, B.at(B.L-.12)[1], B.at(B.L-.12)[0]), (1.75, B.at(B.L-.12)[1]+.17, B.at(B.L-.12)[0]-.08), (2.05, B.at(B.L-.12)[1]+.17, B.at(B.L-.12)[0]-.08), (2.05, B.at(B.L-.12)[1], B.at(B.L-.12)[0])], .04, 3), .014, 5, 'rail')

    # ---- what lifts. The hood: a flat face notched over the barrels, bent back to a roof in two leaves that climbs a little aft and is cut away to a tail
    G = [(.315, 2.86), (.3, 2.98), (.25, 3.08), (.16, 3.17), (.04, 3.23), (-.12, 3.27), (-.7, 3.34)]; hw = .75; H = lambda x, z, y: (x, y-.07*abs(x)/hw, z); k_ = len(G)
    for d, mt, f in ((0, 'grey', 1), (.024, 'dark', -1)):
        o = Bent(G).inset(d) if d else G
        for s in (-1, 1): b_ = [H(0, z, y) for z, y in o]+[H(s*(hw-d), z, y) for z, y in o]; g.add(b_, [(i, k_+i, k_+i+1, i+1)[::s*f] for i in range(k_-1)], mt)
        for s in (-1, 1): t0, t1, t2, t3 = H(0, -.7, 3.34-d), H(s*(hw-d), -.7, 3.34-d), H(s*(hw-d), -.93, 3.37-d), H(s*.25, -1.41, 3.43-d); t4 = (0, 3.43-d, -1.41); g.add([t0, t1, t2, t3, t4], [(0, 1, 2, 3, 4)[::s*f]], mt)
    [g.tube([H(s*hw, z, y) for z, y in G]+[H(s*hw, -.93, 3.37), H(s*.25, -1.41, 3.43)]+([(0, 3.43, -1.41)] if s > 0 else [(0, 3.43, -1.41)]), .013, 5, 'grey') for s in (-1, 1)]; g.tube([(0, y+.003, z) for z, y in G]+[(0, 3.433, -1.41)], .009, 4, 'dark')
    fx = [-.343-.206, -.343+.206, .343-.206, .343+.206]; nt = []
    for x in (.343, -.343): nt += [(x+.155*math.cos(a), 2.44+.16*math.sin(a)) for a in [lerp(.02, pi-.02, i/9) for i in range(10)]]
    g.front([(-hw, 2.40), (-hw, 2.80), (0, 2.875), (hw, 2.80), (hw, 2.40)]+nt, .024, .303, (), 'grey', .004); g.tube([(-hw, 2.40, .315), (-hw, 2.79, .315)], .012, 5, 'grey'); g.tube([(hw, 2.40, .315), (hw, 2.79, .315)], .012, 5, 'grey')
    for s in (-1, 1): sd = [(z, y-.075) for z, y in G]+[(-.93, 3.295), (-.93, 3.2), (-.5, 2.97), (.0, 2.66), (.2, 2.40), (.315, 2.40)]; g.side(sd, .022, s*(hw-.011), mat='grey', c=.004)
    for x in (-.4, .4):                                                    # a hatch on either leaf, its hinge bar and toggles
        zz, yy = -.02, 3.245-.07*abs(x)/hw; g.push(T(x, yy, zz) @ RX(-.1)); g.box(.3, .016, .28, 0, .008, 0, .005, 'grey'); g.tube([(.17, .022, .13), (.17, .022, -.13)], .011, 5, 'dark'); [g.box(.05, .03, .04, .16, .012, z, .006, 'grey') for z in (-.09, .09)]; [g.box(.03, .035, .03, -.16, .014, z, .006, 'dark') for z in (-.09, 0, .09)]; g.tube([(-.05, .016, .05), (-.05, .055, .05), (-.05, .055, -.05), (-.05, .016, -.05)], .008, 4, 'rail'); g.pop()
    # the four cylinders, each through its collar, a band round its nose and the blunt cone after it
    for x in fx: g.lathe([(0, -.6 if abs(x) < .4 else -.2), (.1, -.6 if abs(x) < .4 else -.2), (.122, -.58 if abs(x) < .4 else -.18), (.122, 1.43), (.134, 1.44), (.134, 1.52), (.124, 1.535), (.09, 1.59), (.05, 1.625), (.044, 1.625), (.04, 1.61), (0, 1.61)], x, ty+.39, tz, 'z', 16, 'grey'); g.lathe([(.124, .35), (.155, .35), (.155, .372), (.14, .385), (.124, .385)], x, ty+.39, tz, 'z', 16, 'grey')
    # the cradle under it, its round apron closing the gap under the guns, the breeches with their gear
    g.box(1.2, .42, .9, 0, ty-.02, tz-.1, .04, 'dark'); r_ = .62; aa = [lerp(-1.75, -.12, i/12) for i in range(13)]; g.add([(x, ty+r_*math.sin(a), tz+r_*math.cos(a)) for a in aa for x in (-.6, .6)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(12)], 'dark'); [g.add([(s*.6, ty, tz)]+[(s*.6, ty+r_*math.sin(a), tz+r_*math.cos(a)) for a in aa], [((0, i+1, i+2) if s < 0 else (0, i+2, i+1)) for i in range(12)], 'dark') for s in (-1, 1)]
    for x in (-.343, .343):
        s = 1 if x > 0 else -1
        g.lathe([(0, .3), (.15, .3), (.15, 1.5), (.142, 1.9), (.128, 2.3), (.108, 3.4), (.094, 4.2), (.1, 4.27), (.106, 4.33), (.106, 4.37), (.1, 4.38), (.067, 4.38), (.0635, 4.36)], x, ty, tz, 'z', 22, 'grey'); g.lathe([(.0635, 4.36), (.0635, 3.95), (0, 3.95)], x, ty, tz, 'z', 22, 'dark'); g.ring(.146, .01, x, ty, tz+1.72, 'z', 22, 4, 'grey')
        g.box(.36, .38, .34, x, ty, tz-.78, .035, 'grey'); g.box(.33, .33, .22, x, ty, tz-1.05, .03, 'grey'); g.box(.2, .25, .05, x-s*.03, ty, tz-1.17, .012, 'dark'); g.cyl(.075, .06, x-s*.03, ty, tz-1.19, 'z', 16, .012, 'gun'); [g.bolt(x+a, ty+c, tz-1.16, .016, ax='-z') for a in (-.13, .13) for c in (-.12, .12)]
        g.box(.07, .2, .3, x+s*.205, ty+.03, tz-.86, .02, 'dark'); g.tube(bend([(x+s*.19, ty+.12, tz-.9), (x+s*.24, ty+.24, tz-.9), (x+s*.24, ty+.3, tz-1.12)], .06, 3), .017, 6, 'dark'); g.cyl(.045, .5, x-s*.24, ty+.12, tz-.86, 'z', 10, .01, 'grey'); g.box(.07, .16, .12, x-s*.24, ty-.02, tz-1.06, .015, 'dark'); [g.box(.04, .05, .08, x+a, ty+.19, tz-.72, .008, 'dark') for a in (-.12, .12)]; g.box(.3, .04, .5, x, ty-.215, tz-1.42, .01, 'grey'); [g.box(.02, .09, .5, x+a, ty-.17, tz-1.42, .006, 'grey') for a in (-.14, .14)]; g.cyl(.035, .34, x-s*.13, ty+.2, tz-1.0, 'z', 10, .008, 'dark'); g.box(.12, .07, .2, x, ty+.21, tz-.98, .015, 'dark'); g.tube([(x-.1, ty-.19, tz-.66), (x-.1, ty-.27, tz-.8), (x+.1, ty-.27, tz-.8), (x+.1, ty-.19, tz-.66)], .014, 5, 'dark')
        # its tray, laid back beside it: a trough with three rounds in their setter, its rocker
        t = s*.905; z0, z1 = tz-1.16, tz-2.08; g.box(.25, .03, z0-z1, t, ty+.0, (z0+z1)/2, .008, 'grey'); [g.box(.02, .1, z0-z1, t+e*.125, ty+.05, (z0+z1)/2, .006, 'grey') for e in (-1, 1)]; g.box(.23, .16, .1, t, ty+.07, z0-.05, .02, 'dark')
        for e in (-1, 0, 1): g.lathe([(0, -.98), (.054, -.98), (.057, -.97), (.057, -.95), (.05, -.94), (.049, -.3), (.044, -.24)], t+e*.058, ty+.075+(.086 if e == 0 else 0), tz-1.02, 'z', 10, 'brass')
        g.lathe([(0, 0), (.14, 0), (.14, .05), (.1, .065), (0, .07)], s*.79, ty, tz, 'x' if s > 0 else '-x', 18, 'grey'); [g.beam((s*.83, ty+.0*e, tz), (s*(.83+.12*(e > 0)), ty-.05, tz-2.02), .045, .1, 'grey') for e in (0, 1)]; g.beam((s*.83, ty-.05, tz-.45), (s*.85, ty-.05, tz-.45), .04, .08, 'grey')
        g.rod((x+s*.12, ty-.27, tz-1.5), (x+s*.12, ty+.42, tz-1.56), .02, 6, 'dark'); g.tube(bend([(x+s*.12, ty+.42, tz-1.56), (x+s*.12, ty+.55, tz-1.6), (x+s*.02, ty+.5, tz-1.74)], .06, 3), .024, 6, 'dark'); g.box(.11, .12, .14, x+s*.12, ty+.2, tz-1.54, .02, 'dark'); g.beam((x+s*.12, ty-.27, tz-1.2), (x+s*.12, ty-.27, tz-1.96), .05, .05, 'grey')
    # the loading platform at its tail: two long bearers, a pierced plate across, the men's hand bars on their posts
    for x in (-.12, .12): g.beam((x, ty-.3, tz-.5), (x, ty-.42, tz-1.96), .07, .11, 'grey')
    g.beam((-.6, ty-.16, tz-1.96), (.6, ty-.16, tz-1.96), .07, .09, 'grey'); g.beam((-.6, ty-.16, tz-1.3), (.6, ty-.16, tz-1.3), .06, .08, 'grey'); g.flat([(-.59, tz-1.52), (.59, tz-1.52), (.59, tz-1.93), (-.59, tz-1.93)], .018, ty-.4, [oval(-.48+.19*i, tz-1.63-.18*j, .05, .035, 6) for i in range(6) for j in range(2)], 'dark'); [g.beam((x, ty-.16, tz-1.95), (x, ty-.4, tz-1.93), .04, .03, 'grey') for x in (-.56, .56)]
    for x0, x1, y, z in ((-.58, .3, .14, -1.62), (-.3, .58, .02, -1.9)): g.tube([(x0, ty+y, tz+z), (x1, ty+y, tz+z)], .02, 7, 'rail'); [g.rod((x, ty-.16 if z < -1.8 else ty-.4, tz+z-.0), (x, ty+y, tz+z), .016, 6, 'grey') for x in (x0+.14, x1-.14)]
    return ty, tz


def twin127s(b, g):
    """The same twin under the closed smoke hood carriers gave those down-wind of their funnel: a drum of plates over a frame, two slots up its face; ventilators, hoods over its ports, ladders, a rail, doors in its back."""
    ty, tz = 1.95, 0.0; W, ft = 1.98, .32; ca = ty-.25
    b.lathe([(0, 0), (1.78, 0), (1.78, .06), (1.7, .1), (1.6, .13), (1.6, .25), (0, .25)], ax='y', seg=56, mat='grey'); b.bolts(36, 1.71, 0, .08, 0, r=.022)
    pr = [(1.55, ft), (1.86, .95)]+arc_(0, ca, 2.02, -.32, 2.25, 22)+[(-1.95, 2.3), (-2.05, ft)]; b.prism([(-W, -2.03), (-W, 1.52), (W, 1.52), (W, -2.03)], ft-.07, ft, 'dark'); b.tube([(-W, ft-.03, -2.03), (-W, ft-.03, 1.52), (W, ft-.03, 1.52), (W, ft-.03, -2.03)], .035, 6, 'grey', closed=True)
    S1 = hood_(b, W, pr, [(-.5, .26), (.5, .26)], 3, 20, .3, .16); [b.tube([(q*W*.996, y, z) for z, y in S1], .022, 6, 'grey') for q in (-1, 1)]
    at_ = lambda a, r=2.02: (ca+r*math.sin(a), r*math.cos(a))
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'; b.push(T(q*W, 0, 0) @ RY(q*pi/2)); b.box(.7, .52, .08, 0, 2.35, .02, .02, 'grey'); b.cube(.44, .26, .02, -.06, 2.35, .07, 'black'); b.box(.2, .32, .03, .24, 2.35, .075, .008, 'grey'); [b.cube(.74, .03, .05, 0, 2.35+e*.2, .07, 'grey') for e in (-1, 1)]; b.add([(-.4, 2.66, .02), (.4, 2.66, .02), (.4, 2.56, .32), (-.4, 2.56, .32)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey'); [b.side([(.03, 2.66), (.32, 2.56), (.03, 2.3)], .018, e*.4, mat='grey') for e in (-1, 1)]
        b.door(q*.95, ft+.06, .0, 'z+', .68, 1.52); b.push(T(-q*.85, 1.15, .02)); louvre(b, .6, .44, 5, d=.07); b.pop(); b.pop()
        for z0, z1, y in ((-1.3, 1.45, ft+.1), (-1.6, 1.7, 1.86)): rivets_(b, (q*(W+.004), y, z0), (q*(W+.004), y, z1), 16, X, .017) if y < 1 else None
        b.beam((q*(W+.0), 1.92, -1.9), (q*(W+.0), 1.92, 1.95), .03, .06, 'grey')
        b.push(T(q*.86, ft+.05, -2.02) @ RY(pi)); b.door(0, 0, 0, 'z+', .72, 1.5); b.pop(); b.tube(bend([(q*1.6, ft+.2, -2.0), (q*1.6, 2.1, -2.2), (q*1.6, 2.3, -2.0)], .1, 3), .016, 5, 'rail')
        y, z = at_(1.9, 2.02); b.lathe([(.22, -.1), (.22, .2), (.32, .24), (.32, .38), (.22, .46), (0, .48)], q*1.2, y, z, 'y', 20, 'grey'); y, z = at_(1.12); b.push(T(q*1.05, y, z) @ RX(-1.12)); b.box(.46, .4, .16, 0, 0, .04, .03, 'grey') if False else None; b.pop()
        (y, z), = (at_(.98),); b.box(.46, .34, .42, q*1.12, y+.02, z-.06, .05, 'grey'); b.cube(.3, .15, .02, q*1.12, y+.06, z+.16, 'glass'); b.add([(q*1.12-.25, y+.2, z+.12), (q*1.12+.25, y+.2, z+.12), (q*1.12+.25, y+.15, z+.34), (q*1.12-.25, y+.15, z+.34)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey')
        hr = [(q*1.76, *at_(a_, 2.44)) for a_ in [lerp(1.12, 2.1, m/8) for m in range(9)]]; b.tube([(q*1.76, *at_(1.12, 2.02))]+hr+[(q*1.76, *at_(2.1, 2.02))], .017, 5, 'rail'); b.tube([(q*1.76, *at_(a_, 2.24)) for a_ in [lerp(1.12, 2.1, m/8) for m in range(9)]], .012, 4, 'rail'); [b.rod((q*1.76, *at_(a_, 2.02)), (q*1.76, *at_(a_, 2.44)), .014, 5, 'rail') for a_ in (1.45, 1.78)]
    t_ = lambda a_: .83+2.02*(a_+.32)
    dress_hood(b, W, pr, S1, ft, [(0, 2.35, .46, .34), (-.95, ft+.82, .4, .82), (.85, 1.15, .36, .28)], [(x, .04, 9) for x in (-1.75, -.86, 0, .86, 1.75)], [(t, e*.93, e*1.67) for t in (.55, t_(.05), t_(.72), t_(1.42), t_(2.12)) for e in (-1, 1)]+[(t, e*.08, e*.79) for t in (.55, t_(1.98)) for e in (-1, 1)],
        1.0, [(e*1.42, .36+.32*m) for m in range(14) for e in (-1, 1) if not 3.05 < .36+.32*m < 3.8], (1.35, .56, -.5, -1.42))
    b.box(.38, .26, .74, 0, ca+2.1, -.1, .05, 'grey'); b.cube(.26, .12, .02, 0, ca+2.12, .28, 'glass'); b.lathe([(.17, 0), (.17, .07), (.13, .11), (0, .12)], 0, ca+2.2, -.12, 'y', 18, 'grey')
    for x in (-.5, .5):
        apron(g, x, .19, ty, tz, 1.43, -.55, 1.72); g.lathe([(.2, 1.7), (.27, 1.74)]+[(r_, 1.78+.05*k) for k in range(5) for r_ in ((.28 if k % 2 == 0 else .24),)]+[(.18, 2.04), (0, 2.04)], x, ty, tz, 'z', 20, 'canvas'); [g.beam((x-.19, ty+1.44*math.sin(a), tz+1.44*math.cos(a)), (x+.19, ty+1.44*math.sin(a), tz+1.44*math.cos(a)), .04, .012, 'grey') for a in (-.3, .35, .8, 1.25)]
        g.lathe([(0, 1.41), (.19, 1.41), (.19, 1.95), (.155, 2.0), (.15, 2.4), (.128, 2.46), (.115, 3.4), (.096, 4.45), (.108, 4.52), (.11, 4.68), (.099, 4.72), (.066, 4.72), (.0635, 4.5), (.0635, 3.9), (0, 3.9)], x, ty, tz, 'z', 24, 'gun')
    return ty, tz


def triple25s(b, g):
    """The triple under its own smoke hood: the drum's welts and rivets, the layer's cupola on either shoulder, hooded ports, louvres, ladder, rail, the door behind."""
    ty, tz = 1.42, .05; W, ft = 1.42, .3; ca = ty-.2
    b.lathe([(0, 0), (1.12, 0), (1.12, .05), (1.02, .09), (1.0, .22), (0, .22)], ax='y', seg=44, mat='grey'); b.bolts(24, 1.07, 0, .06, 0, r=.018); b.prism([(-W, -1.35), (-W, 1.2), (W, 1.2), (W, -1.35)], ft-.06, ft, 'dark'); b.tube([(-W, ft-.03, -1.35), (-W, ft-.03, 1.2), (W, ft-.03, 1.2), (W, ft-.03, -1.35)], .028, 6, 'grey', closed=True)
    pr = [(1.2, ft), (1.42, .85)]+arc_(0, ca, 1.48, -.22, 2.3, 18)+[(-1.32, 1.7), (-1.38, ft)]; S1 = hood_(b, W, pr, [(-.27, .1), (0, .1), (.27, .1)], 2, 16, .24, .12, .018); [b.tube([(q*W*.996, y, z) for z, y in S1], .018, 6, 'grey') for q in (-1, 1)]
    at_ = lambda a, r=1.48: (ca+r*math.sin(a), r*math.cos(a))
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'; b.push(T(q*W, 0, 0) @ RY(q*pi/2)); b.box(.46, .34, .06, 0, 1.75, .015, .015, 'grey'); b.cube(.28, .17, .02, -.04, 1.75, .05, 'black'); b.box(.13, .22, .025, .16, 1.75, .055, .006, 'grey'); b.add([(-.27, 1.97, .02), (.27, 1.97, .02), (.27, 1.9, .24), (-.27, 1.9, .24)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey'); b.door(q*.5, ft+.05, 0, 'z+', .56, 1.16); b.push(T(-q*.72, .9, .015)); louvre(b, .4, .32, 4, d=.05); b.pop(); b.pop()
        rivets_(b, (q*(W+.004), ft+.1, .2), (q*(W+.004), ft+.1, 1.05), 9, X, .014); b.beam((q*W, 1.42, -1.25), (q*W, 1.42, 1.4), .024, .05, 'grey')
        y, z = at_(.78); b.lathe([(.27, -.14), (.27, .2), (.24, .26), (.12, .32), (0, .33)], q*.98, y, z-.1, 'y', 20, 'grey'); [b.push(T(q*.98, y+.1, z-.1) @ RY(a)) and b.box(.18, .13, .03, 0, 0, .265, .008, 'grey') and None or b.cube(.12, .07, .02, 0, 0, .285, 'glass') or b.pop() for a in (-.8, 0, .8)] and None
        y, z = at_(1.95); b.lathe([(.13, -.06), (.13, .14), (.2, .17), (.2, .26), (.12, .31), (0, .32)], q*.9, y, z, 'y', 16, 'grey'); b.tube(bend([(q*.42, 1.6, -1.36), (q*.42, 1.6, -1.46), (q*1.2, 1.6, -1.46), (q*1.2, 1.6, -1.36)], .05, 3), .014, 5, 'rail')
    t_ = lambda a_: .645+1.48*(a_+.22)
    dress_hood(b, W, pr, S1, ft, [(0, 1.75, .3, .25), (-.5, .93, .36, .66), (.72, .9, .28, .24)], [(x, .04, 9) for x in (-1.22, -.45, .45, 1.22)], [(t, e*.5, e*1.16) for t in (.4, t_(.2), t_(1.3), t_(1.85)) for e in (-1, 1)]+[(t, -.39, .39) for t in (.4, t_(1.98))],
        .75, [(.78, .3+.27*m) for m in range(12) if not 1.62 < .3+.27*m < 2.4], (.98, .37, -1.02))
    b.push(T(0, ft+.05, -1.38) @ RY(pi)); b.door(0, 0, 0, 'z+', .7, 1.2); b.pop(); b.box(.36, .08, .4, 0, ca+1.38, -.58, .02, 'grey', RX(-.42))
    for x in (-.27, 0, .27): apron(g, x, .066, ty, tz, 1.02, -.4, 1.72, 14, 'dark'); g.lathe([(0, 1.0), (.06, 1.0), (.06, 1.16)]+[(r, 1.18+.052*k+d) for k in range(6) for r, d in ((.052, 0), (.052, .022), (.034, .027), (.034, .046))]+[(.032, 1.5), (.026, 1.72), (.03, 1.74), (.052, 1.92), (.046, 1.92), (.016, 1.8), (0, 1.8)], x, ty, tz, 'z', 12, 'gun')
    return ty, tz


def rack28(b, g):
    """The 12 cm rocket mounting: the bolted ring and pedestal with its webs, the turning table, two pierced arms, the aimer's cab with its splinter plates, glass, seat and wheels to one side, his mate's case to the other;
    between them the rack, four rows of seven tubes held in three frames, a tie round it, blast plate behind. The tubes are solid."""
    ty, tz = 1.69, .0
    b.lathe([(0, 0), (.9, 0), (.9, .05), (.82, .08), (.62, .13), (.46, .28), (.4, .6), (.52, .68), (.52, .74), (0, .74)], ax='y', seg=40, mat='grey'); b.bolts(22, .85, 0, .055, 0, r=.018); [put(b, RY(2*pi*k/8), P.side, [(.42, .1), (.78, .08), (.42, .56)], .025, 0, mat='grey') for k in range(8)]
    b.box(1.62, .1, .84, 0, .8, 0, .02, 'grey'); [b.beam((-.8, .74, z), (.8, .74, z), .08, .1, 'grey') for z in (-.3, .3)]
    for q in (-1, 1): o = [(-.36, .85), (.36, .85), (.2, ty+.1), (.1, ty+.18), (-.1, ty+.18), (-.2, ty+.1)]; cheek(b, o, .04, q*.72, q, [[(.12*math.cos(a), 1.12+.12*math.sin(a)) for a in [2*pi*i/12 for i in range(12)]]], ((-.26, .9, -.15, 1.5), (.26, .9, .15, 1.5))); b.cyl(.13, .06, q*.77, ty, tz, 'x', 18, .012, 'grey'); b.cyl(.07, .08, q*.83, ty, tz, 'x', 14, .012, 'dark')
    # the aimer's side: floor, plates before and beside him, glass, seat, wheels, sight
    fl = [(-1.75, -.7), (-.86, -.7), (-.86, .52), (-1.75, .52)]; b.prism(fl, .5, .535, 'dark'); tread(b, fl, .535, .24, .08); [b.beam((-.7, .78, z), (-1.7, .52, z), .06, .08, 'grey') for z in (-.3, .3)]; b.tube([(x, .52, z) for x, z in fl], .02, 5, 'grey', closed=True)
    sh = [(-1.78, -.1), (-1.78, .34), (-1.6, .56), (-.92, .56)]; b.wall(sh[::-1] if False else sh, .52, 1.86, .025); b.tube([(x, 1.86, z) for x, z in sh], .024, 6, 'grey'); [b.beam((x, .54, z), (x, 1.84, z), .04, .03, 'grey') for x, z in ((-1.74, .3), (-1.3, .52), (-.95, .52))]
    b.push(T(-1.25, 1.6, .56)); b.box(.5, .32, .05, 0, 0, .02, .012, 'grey'); b.cube(.36, .18, .02, 0, 0, .05, 'glass'); b.add([(-.27, .19, .02), (.27, .19, .02), (.27, .13, .22), (-.27, .13, .22)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey'); b.pop()
    seat_(b, -1.3, -.32, .86, .53); gearbox(b, -1.12, 1.18, .3, 1, .24, .34, .24); gearbox(b, -1.5, 1.05, .3, 1, .18, .26, .2); pedal(b, -1.3, .2, .53); sights(b, -1.3, 1.98, .3, .13); b.tube(bend([(-1.75, .53, -.66), (-1.75, 1.4, -.68), (-1.75, 1.4, -.12)], .1, 4), .017, 6, 'rail')
    b.box(.36, .6, .5, 1.02, 1.14, 0, .03, 'grey'); b.box(.3, .5, .02, 1.02, 1.14, .26, .006, 'grey'); b.handwheel(.16, 1.02, 1.2, -.36, ax='z', mat='dark', knob=True); b.rod((1.02, 1.2, -.24), (1.02, 1.2, -.36), .016, 6, 'dark'); b.beam((.8, .84, 0), (1.02, .86, 0), .3, .05, 'grey'); b.tube(bend([(1.02, .84, .1), (1.02, .6, .1), (.6, .5, .1), (.45, .3, .1)], .12, 4), .024, 6, 'dark')
    g.push(T(0, 0, .26))                                            # it hangs well forward in its arms, or its tail would meet the table as it rises
    for z in (-.66, .0, .62): g.box(1.3, .84, .05, 0, ty, z, .012, 'grey'); [g.beam((-.65, ty+q*.42, z), (.65, ty+q*.42, z), .075, .02, 'grey') for q in (-1, 1)]
    for q in (-1, 1): g.box(.04, .84, 1.32, q*.64, ty, -.02, .01, 'grey'); [g.beam((q*.665, ty-.36, z0), (q*.665, ty+.36, z1), .05, .02, 'grey') for z0, z1 in ((-.6, -.05), (-.05, -.6), (.05, .58), (.58, .05))]
    [g.beam((-.64, ty+q*.43, 0), (.64, ty+q*.43, 0), .06, .03, 'grey') for q in (-1, 1)]; g.box(1.3, .84, .04, 0, ty, -.94, .01, 'dark'); [g.beam((p*.6, ty+q*.38, -.94), (p*.6, ty+q*.38, -.66), .05, .05, 'grey') for p in (-1, 1) for q in (-1, 1)]
    for i in range(7):
        for j in range(4): g.lathe([(0, -.82), (.066, -.82), (.066, .86), (.074, .87), (.074, .9), (.058, .9), (.054, .88), (.04, .95), (0, .99)], -.51+.17*i, ty-.285+.19*j, 0, 'z', 9, 'dark')
    g.pop(); g.cyl(.075, 1.42, 0, ty, tz, 'x', 16, .01, 'grey'); return ty, tz


def twin40(b, g):
    """The twin 40 mm Type 91, off the one that stands at Phra Chulachomklao Fort in Thailand and one taken on Kolombangara in 1943: a bolted ring with the turning table on it, two pierced stands; in front the elevating gear's case with its
    shafts running out to layer and trainer, each at a post of his own on a boom, a flat wheel over it and an upright one beside; the guns side by side in a cradle with a pierced face plate, in water jackets with trumpet mouths."""
    ty, tz = 1.45, 0.0
    b.lathe([(0, 0), (.98, 0), (.98, .045), (.9, .06), (.9, .15), (.93, .16), (.93, .2), (.84, .23), (0, .23)], ax='y', seg=40, mat='grey'); b.bolts(20, .945, 0, .05, 0, r=.018)
    for q in (-1, 1):
        o = [(-.46, .23), (.44, .23), (.3, .66), (.19, 1.12)]+[(.15*math.cos(a), ty+.15*math.sin(a)) for a in [lerp(0, pi, i/8) for i in range(9)]]+[(-.19, 1.12), (-.32, .66)]
        cheek(b, o, .045, q*.55, q, [oval(0, .5, .14, .12, 12), oval(0, .88, .09, .15, 12)], ((-.36, .26, -.15, 1.3), (.35, .26, .15, 1.3))); b.lathe([(.13, 0), (.13, .05), (.115, .065), (.08, .07), (.07, .1), (0, .105)], q*.575, ty, tz, 'x' if q > 0 else '-x', 18, 'grey'); b.bolts(6, .1, q*.642, ty, tz, ax='x', r=.011)
        b.beam((q*.55, .245, -.46), (q*.55, .245, .44), .15, .03, 'grey')
        # his post on its boom: a flanged tee with a step for each foot, the flat wheel on its head, the upright one beside, his seat behind
        X = q*1.17; b.lathe([(.1, 0), (.1, .03), (.066, .045), (.066, .5), (.085, .51), (.085, .56)], q*.58, .62, .16, 'x' if q > 0 else '-x', 14, 'grey'); b.side([(-.05, .3), (.37, .3), (.24, .42), (.22, 1.12), (.1, 1.12), (.08, .42)], .03, X, mat='grey', c=.005); b.beam((X, .3, .16), (X, 1.12, .16), .11, .02, 'grey')
        b.box(.1, .12, .16, X, .62, .16, .02, 'grey'); b.box(.12, .2, .13, X, 1.2, .16, .025, 'grey'); b.rod((X, 1.28, .16), (X, 1.4, .16), .02, 8, 'grey'); b.handwheel(.155, X, 1.4, .16, ax='y', mat='grey', knob=True); b.rod((X, 1.2, .16), (X+q*.17, 1.2, .16), .02, 8, 'grey'); b.handwheel(.165, X+q*.17, 1.2, .16, ax='x', mat='grey', knob=True)
        for e in (-1, 1): b.tube(bend([(X, .33, .3), (X+e*.12, .3, .32), (X+e*.12, .23, .5)], .04, 3), .016, 6, 'grey'); b.flat([(X+e*.12-.05, .42), (X+e*.12+.05, .42), (X+e*.12+.05, .64), (X+e*.12-.05, .64)], .016, .235, [oval(X+e*.12, .48+.09*k, .03, .028, 8) for k in (0, 1)], 'grey')
        b.tube(bend([(X, .56, .14), (X, .5, -.1), (X, .5, -.44), (X, .84, -.5)], .1, 4), .026, 7, 'grey'); b.lathe([(0, .0), (.1, .0), (.18, .02), (.205, .06), (.195, .066), (.16, .036), (0, .022)], X, .84, -.5, 'y', 16, 'dark'); b.lathe([(.05, -.07), (.05, 0)], X, .84, -.5, 'y', 10, 'grey')
        b.tube([(q*.16, .98, .52), (q*.62, .99, .44), (X-q*.05, 1.18, .19)], .024, 8, 'grey'); [b.ring(.036, .012, x, y, z, 'x', 10, 4, 'grey') for x, y, z in ((q*.62, .99, .44),)]; b.beam((q*.55, .9, .28), (q*.62, .96, .43), .06, .05, 'grey'); b.tube([(q*.52, .3, .4), (X, .34, .12)], .022, 7, 'grey')
        # his belt of fifty in an open box on the stand's outer face, the rounds in their links
        b.box(.2, .3, .02, q*.74, 1.03, -.12, .005, 'grey'); b.box(.2, .3, .02, q*.74, 1.03, -.5, .005, 'grey'); b.box(.2, .02, .4, q*.74, .89, -.31, .005, 'grey'); b.box(.02, .3, .4, q*.84, 1.03, -.31, .006, 'grey'); [b.beam((q*.856, .89, z), (q*.856, 1.17, z), .035, .014, 'grey') for z in (-.2, -.42)]; b.beam((q*.58, .92, -.31), (q*.7, .89, -.31), .3, .03, 'grey')
        [b.lathe([(0, -.085), (.024, -.085), (.024, .05), (.021, .06), (.008, .1), (0, .102)], q*.74, 1.12-.055*(i % 2), -.16-.038*i, 'x' if q > 0 else '-x', 7, 'brass') for i in range(9)]
    # the gear in front: its case with a round housing upright through it, the pinion's, the balance rod in its fork, a motor's dome, the box of switches
    b.box(.34, .2, .2, 0, .98, .55, .03, 'grey'); b.lathe([(.085, .8), (.085, 1.08), (.1, 1.09), (.1, 1.12), (.07, 1.13), (.06, 1.18), (0, 1.19)], 0, 0, .57, 'y', 16, 'grey'); b.bolts(6, .085, 0, 1.12, .57, r=.009); b.cyl(.075, .16, -.0, .98, .68, 'z', 14, .015, 'grey'); b.beam((-.5, .82, .36), (.5, .82, .36), .07, .1, 'grey'); [b.beam((q*.12, .82, .38), (q*.12, .95, .5), .05, .06, 'grey') for q in (-1, 1)]
    for e in (-1, 1): b.beam((.24+e*.045, .25, .72), (.3+e*.045, .95, .5), .07, .016, 'grey')
    b.rod((.24, .3, .71), (.29, .8, .56), .024, 8, 'dark'); b.cyl(.03, .12, .24, .3, .71, 'x', 10, .006, 'dark'); b.lathe([(.11, .23), (.11, .33), (.09, .4), (.05, .44), (.05, .5), (0, .505)], 0, 0, .56, 'y', 16, 'dark')
    b.box(.42, .32, .22, -.46, .42, .72, .025, 'grey'); b.box(.4, .03, .24, -.46, .6, .72, .008, 'grey'); [b.cyl(.024, .05, -.6+.14*i, .4, .85, 'z', 8, .006, 'dark') for i in range(3)]; [b.box(.05, .02, .03, -.6+.14*i, .57, .84, .004, 'dark') for i in range(3)]; b.tube(bend([(-.3, .28, .78), (-.2, .26, .84), (-.05, .26, .7)], .05, 3), .014, 5, 'dark')
    # ---- the cradle: side plates, a face plate pierced over and under the jackets, the toothed arc between the guns
    g.cyl(.085, .1, .49, ty, tz, 'x', 16, .01, 'grey'); g.cyl(.085, .1, -.49, ty, tz, 'x', 16, .01, 'grey')
    for q in (-1, 1): g.side([(-.42, ty-.16), (.24, ty-.17), (.24, ty+.14), (.12, ty+.17), (-.2, ty+.12), (-.42, ty-.02)], .025, q*.44, [oval(-.2, ty-.04, .1, .05, 10)], 'grey')
    g.front([(-.46, ty-.12), (-.36, ty-.2), (-.12, ty-.2), (-.07, ty-.15), (.07, ty-.15), (.12, ty-.2), (.36, ty-.2), (.46, ty-.12), (.46, ty+.1), (.4, ty+.15), (-.4, ty+.15), (-.46, ty+.1)], .03, .25, [oval(q*.25+e*.055, ty-.145+.02*abs(e), .02, .02, 8) for q in (-1, 1) for e in (-1, 0, 1)]+[oval(e*.045, ty+.02+.06*(e == 0), .024, .024, 8) for e in (-1, 1)], 'grey')
    ar = [(r_*math.sin(a), ty-r_*math.cos(a)) for r_, A in ((.42, [lerp(-.55, 1.12, i/14) for i in range(15)]), (.35, [lerp(1.12, -.55, i/14) for i in range(15)])) for a in A]; g.side(ar, .035, 0, mat='dark'); [put(g, T(0, ty-.425*math.cos(a), .425*math.sin(a)) @ RX(-a), P.cube, .035, .022, .018, 0, 0, 0, 'dark') for a in [lerp(-.5, 1.08, i/17) for i in range(18)]]; [g.beam((0, ty-.12, z0), (0, ty-.36*math.cos(a), .36*math.sin(a)), .03, .03, 'grey') for z0, a in ((-.2, -.45), (.2, .95))]; g.box(.86, .03, .12, 0, ty-.13, .0, .006, 'grey')
    for x in (-.25, .25):
        s = 1 if x > 0 else -1
        # the gun: a flat-sided receiver with its lid, the round cover of its spring, the feed block, a cap behind; the jacket with filler and drain; the trumpet
        g.side([(-1.0, ty-.15), (-.12, ty-.17), (.24, ty-.12), (.24, ty+.1), (.08, ty+.13), (-1.0, ty+.09)], .15, x, mat='gun', c=.012); g.box(.165, .02, .92, x, ty+.108, -.52, .004, 'gun'); [g.box(.04, .025, .05, x, ty+.125, z, .006, 'dark') for z in (-.9, -.5, -.12)]; g.box(.2, .12, .24, x, ty+.09, .06, .018, 'gun'); g.box(.13, .1, .02, x, ty-.02, -1.008, .005, 'gun'); g.cyl(.04, .05, x, ty-.02, -1.03, 'z', 12, .008, 'dark')
        g.push(T(x+s*.075, ty-.02, -.58)); g.box(.035, .15, .36, 0, 0, 0, .016, 'gun'); g.pop(); g.beam((x+s*.09, ty+.06, -.3), (x+s*.09, ty-.06, -.12), .03, .02, 'dark'); g.cyl(.02, .1, x+s*.12, ty-.06, -.12, 'x', 8, .005, 'dark'); [g.bolt(x+s*.078, ty+y, z, .009, ax='x' if s > 0 else '-x') for y in (-.12, .06) for z in (-.94, -.34, .1)]
        g.lathe([(0, .22), (.118, .22), (.118, .28), (.1, .29), (.094, .3), (.094, 1.16), (.106, 1.17), (.106, 1.215), (.06, 1.22), (.045, 1.225), (.045, 1.27), (.036, 1.28), (.036, 1.3), (.05, 1.41), (.06, 1.5), (.055, 1.5), (.044, 1.41), (.0205, 1.3), (.02, 1.2), (0, 1.2)], x, ty, tz, 'z', 18, 'gun'); g.bolts(8, .083, x, ty, 1.219, ax='z', r=.008)
        g.cyl(.018, .05, x, ty+.105, .36, 'y', 8, .004, 'gun'); g.tube(bend([(x, ty-.09, 1.1), (x, ty-.15, 1.1), (x, ty-.15, 1.02)], .03, 3), .01, 5, 'dark'); g.rod((x, ty-.115, .3), (x, ty-.115, 1.0), .009, 5, 'gun')
    # the sights go up with the guns: an arm out over either stand's head, the ring on its end, the bead behind, a bar joining the two
    for q in (-1, 1): g.side([(-.06, ty+.12), (.12, ty+.12), (.09, ty+.27), (-.03, ty+.27)], .02, q*.44, mat='grey'); g.beam((q*.42, ty+.25, .03), (q*.98, ty+.3, .03), .05, .035, 'grey'); g.tube([(q*.98, ty+.3, -.3), (q*.98, ty+.3, .34)], .013, 6, 'grey'); g.rod((q*.98, ty+.3, .34), (q*.98, ty+.37, .34), .01, 5, 'dark'); [g.ring(.11*k, .006, q*.98, ty+.48, .34, 'z', 16, 3, 'dark') for k in (1, .5)]; [g.rod((q*.98-.11*math.cos(a), ty+.48-.11*math.sin(a), .34), (q*.98+.11*math.cos(a), ty+.48+.11*math.sin(a), .34), .0045, 4, 'dark') for a in (0, pi/2)]; g.rod((q*.98, ty+.3, -.3), (q*.98, ty+.47, -.3), .008, 5, 'dark'); g.lathe([(0, 0), (.013, .013), (0, .026)], q*.98, ty+.465, -.3, 'y', 7, 'dark')
    g.tube([(-.44, ty+.255, .05), (.44, ty+.255, .05)], .016, 6, 'grey'); return ty, tz


def single76(b, g):
    """The 8 cm/40 3rd Year Type high-angle gun, off the one in the Kure museum (3.203 m over all): a coned pedestal, its bolted collar and training rack, a carriage of two hollowed arms with big capped trunnions, the toothed arc, the gun in its
    sleeve with the recoil cylinder over it, a sliding block set at forty-five degrees; pointer's and trainer's bars with their glasses and wheels."""
    ty, tz = 1.99, .02
    b.lathe([(0, 0), (.62, 0), (.62, .045), (.55, .06), (.44, .1), (.4, .16), (.3, .86), (.31, .88), (.36, .9), (.36, .95), (0, .95)], ax='y', seg=32, mat='grey'); b.bolts(14, .57, 0, .05, 0, r=.02); b.ring(.385, .012, 0, .3, 0, 'y', 28, 4, 'grey'); b.box(.2, .26, .03, 0, .5, -.35, .01, 'grey', RX(.14)); [b.bolt(x, y, -.375+.14*(y-.5), .01, ax='-z') for x in (-.08, .08) for y in (.4, .6)]
    b.lathe([(.4, .95), (.42, .96), (.42, 1.02), (.37, 1.04), (0, 1.04)], ax='y', seg=32, mat='grey'); b.bolts(12, .39, 0, 1.03, 0, r=.014); [put(b, T(.364*math.sin(a), .925, .364*math.cos(a)) @ RY(a), P.cube, .016, .04, .02, 0, 0, 0, 'dark') for a in [2*pi*i/40 for i in range(40)]]
    for q in (-1, 1):
        o = [(-.35, 1.03), (.33, 1.03), (.29, 1.15), (.16, 1.34), (.12, 1.62), (.15, 1.88)]+[(tz+.155*math.cos(a), ty+.155*math.sin(a)) for a in [lerp(-.35, pi+.35, i/10) for i in range(11)]]+[(-.15, 1.88), (-.16, 1.62), (-.2, 1.38), (-.31, 1.16)]
        cheek(b, o, .05, q*.235, q, (), ((-.24, 1.06, -.08, 1.8), (.24, 1.06, .06, 1.8))); b.lathe([(.14, 0), (.14, .06), (.125, .075), (.06, .08), (.05, .11), (0, .115)], q*.26, ty, tz, 'x' if q > 0 else '-x', 20, 'grey'); b.bolts(6, .1, q*.337, ty, tz, ax='x', r=.012); b.box(.1, .05, .2, q*.31, 1.06, 0, .012, 'grey')
        # the bar the man leans to: out from the arm, his glass on it, eye-piece aft, a wheel below with its shaft into the gear, a shoulder pad
        X = q*.52; b.beam((q*.27, 1.62, -.06), (X, 1.66, -.12), .06, .05, 'grey'); b.beam((X, 1.64, .22), (X, 1.64, -.42), .05, .05, 'grey'); b.cyl(.034, .5, X, 1.74, -.12, 'z', 12, .006, 'dark'); b.cyl(.044, .07, X, 1.74, .14, 'z', 12, .01, 'dark'); b.cyl(.04, .06, X, 1.74, -.36, 'z', 12, .014, 'dark'); [b.box(.03, .08, .035, X, 1.69, z, .005, 'grey') for z in (-.24, .04)]
        gearbox(b, q*.36, 1.3, .1, 1, .16, .24, .22) if False else (b.box(.17, .24, .22, q*.36, 1.3, .02, .025, 'grey'), b.lathe([(.075, 0), (.075, .03), (.05, .045), (0, .045)], q*.445, 1.3, .02, 'x' if q > 0 else '-x', 14, 'grey'), b.rod((q*.36, 1.3, -.08), (q*.36, 1.3, -.34), .017, 7, 'dark'), b.handwheel(.16, q*.44, 1.3, -.34, ax='z', mat='dark', knob=True), b.beam((q*.36, 1.3, -.3), (q*.44, 1.3, -.34), .03, .03, 'dark'), b.tube(bend([(q*.4, 1.4, .06), (q*.46, 1.55, .08), (X, 1.62, .1)], .04, 3), .014, 5, 'dark'))
        b.tube(bend([(X, 1.62, -.4), (X, 1.54, -.52), (X, 1.42, -.54)], .05, 3), .016, 6, 'grey'); b.box(.12, .16, .035, X, 1.4, -.55, .014, 'canvas'); b.tube(bend([(q*.37, .98, -.12), (q*.62, .8, -.2), (q*.62, .42, -.3)], .08, 4), .022, 7, 'grey'); b.flat([(q*.62-.1, -.42), (q*.62+.1, -.42), (q*.62+.1, -.14), (q*.62-.1, -.14)], .02, .4, [oval(q*.62-.05+.1*i, -.35+.14*j, .025, .025, 7) for i in (0, 1) for j in (0, 1)], 'dark')
    b.cyl(.045, .1, -.17, ty-.45, .3, 'x', 10, .01, 'dark') if False else None; b.box(.1, .12, .12, -.17, 1.47, .28, .02, 'grey'); b.beam((-.21, 1.2, .22), (-.18, 1.45, .28), .07, .06, 'grey')
    # ---- what lifts: the sleeve in its trunnions, the arc with its teeth, the cylinder and its rod, the gun and its block
    g.cyl(.085, .07, .185, ty, tz, 'x', 16, .008, 'grey'); g.cyl(.085, .07, -.185, ty, tz, 'x', 16, .008, 'grey'); g.lathe([(.12, -.42), (.158, -.42), (.158, -.36), (.148, -.34), (.148, .4), (.16, .41), (.16, .47), (.128, .48)], 0, ty, tz, 'z', 22, 'grey'); [g.box(.1, .14, .07, 0, ty+.17, tz+z, .014, 'grey') for z in (-.36, .4)]; g.beam((0, ty+.15, tz-.36), (0, ty+.15, tz+.4), .05, .03, 'grey')
    g.lathe([(0, -.62), (.05, -.62), (.055, -.6), (.075, -.58), (.075, .8), (.082, .81), (.082, .92), (.07, .94), (.045, .945), (.04, .96), (0, .962)], 0, ty+.245, tz, 'z', 16, 'dark'); [g.ring(.078, .008, 0, ty+.245, tz+z, 'z', 16, 4, 'grey') for z in (-.36, .4)]; g.rod((0, ty+.245, tz-.6), (0, ty+.245, tz-.74), .024, 8, 'gun'); g.box(.09, .2, .05, 0, ty+.17, tz-.735, .012, 'gun')
    R0, R1 = .47, .4; A = [lerp(-.86, .8, i/16) for i in range(17)]; g.side([(tz+R0*math.sin(a), ty-R0*math.cos(a)) for a in A]+[(tz+R1*math.sin(a), ty-R1*math.cos(a)) for a in A[::-1]], .035, -.17, mat='grey'); [put(g, T(-.17, ty-.476*math.cos(a), tz+.476*math.sin(a)) @ RX(-a), P.cube, .035, .024, .02, 0, 0, 0, 'dark') for a in [lerp(-.82, .76, i/21) for i in range(22)]]; [g.beam((-.165, ty-.1*math.cos(a), tz+.1*math.sin(a)), (-.17, ty-.41*math.cos(a), tz+.41*math.sin(a)), .05, .03, 'grey') for a in (-.7, 0, .66)]
    g.lathe([(0, -.8), (.045, -.8), (.045, -.796), (.1, -.796), (.13, -.78), (.135, -.76), (.135, -.42), (.12, -.4), (.12, .6), (.114, .62), (.102, 1.1), (.082, 2.0), (.074, 2.28), (.082, 2.33), (.086, 2.38), (.08, 2.4), (.041, 2.4), (.038, 2.385), (.038, 2.2), (0, 2.2)], 0, ty, tz, 'z', 22, 'gun'); g.ring(.119, .009, 0, ty, tz+.62, 'z', 22, 4, 'gun')
    with g.at(T(0, ty, tz-.64) @ RZ(-pi/4)): g.box(.2, .36, .15, 0, .02, 0, .014, 'gun'); g.box(.14, .03, .1, 0, .21, 0, .008, 'dark'); g.cyl(.022, .06, .12, .1, 0, 'x', 10, .005, 'dark'); g.tube(bend([(.12, .1, 0), (.18, .1, 0), (.18, .1, -.16)], .03, 3), .012, 5, 'dark')
    g.lathe([(0, 0), (.044, 0), (.044, -.012), (.05, -.014)], 0, ty, tz-.795, 'z', 14, 'dark') if False else None; return ty, tz


KINDS = {**KINDS, 'm40v': (twin40, 2), 's76j': (single76, 1), 'h127t': (twin127, 2), 'h127m': (twin127, 2), 'h127sf': (twin127s, 2), 'h127s': (twin127s, 2), 'aa25ts': (triple25s, 3), 'aa25t': (triple25, 3), 'aa25d': (twin25, 2), 'aa25tf': (triple25s, 3), 'aa25s': (single25, 1), 'rk12': (rack28, 28)}
