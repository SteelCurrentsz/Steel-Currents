"""Steel Currents: Naval Battles. The guns of the Royal Navy's cruisers between the wars: the 8-inch twin of the Counties
(Mark II) and the 6-inch twin of the Leanders (Mark XXI). Off photographs of them and what their handbooks say of their sizes.
Both are one kind of house: a front plate rolled back into the roof over the ports, shoulders bent round to the sides, the
sides drawn in aft to a rounded back. A mounting's own frame: y up from its roller path, z the way it points."""
from common import *
from kitship import table
from royalnavy import onface
from kriegsmarine import barrel, boot, slate, slot, bag
import royalnavy as rn


def house(b, side_, lean, front, back, n=7):
    """side_: [(z, half breadth at her foot)] from the face aft; lean: how far her sides lie in, to the metre; front: [(y, z)] of her
    face, foot to roof; back: [(x, z)] round her after end. Returns the breadth at (z, y) and the roof's height."""
    X = table(sorted(side_)); F = table(front); H = front[-1][0]; ys = [y for y, _ in front]; z_ = [z for z, _ in side_ if z < front[-1][1]-.05]
    zs = lambda y: [lerp(F(y), z_[0], i/n) for i in range(n)]+z_
    x_ = lambda z, y: X(z)-lean*y; R = []
    for y in ys:
        k = 1-lean*y*.32; h = [(x_(z, y), y, z) for z in zs(y)]+[(x-lean*y*.6 if x > .3 else x, y, z) for x, z in back]; R.append(h+[(-x, a, z) for x, a, z in reversed(h) if x > .001])
    m = len(R[0]); V = [p for r in R for p in r]; b.add(V, [(i*m+j, (i+1)*m+j, (i+1)*m+(j+1) % m, i*m+(j+1) % m) for i in range(len(R)-1) for j in range(m)], 'grey')
    q = len([1 for x, a, z in R[0] if x >= -.001]); r = R[-1]; k = len(zs(0))+len(back); one = back[-1][0] < .001; T_ = [(r[i][0], H+.035*(1-(r[i][0]/3.2)**2), r[i][2]) for i in range(m)]
    # her roof, crowned a finger's breadth: strips across from side to side
    P_ = []; rows = [(r[i], r[m-1-i]) for i in range((m)//2)]
    for (a, c) in rows: P_ += [(lerp(a[0], c[0], t), H+(.03 if 0 < t < 1 else 0), lerp(a[2], c[2], t)) for t in (0, .18, .5, .82, 1)]
    b.add(P_, [(5*i+j, 5*i+j+1, 5*i+j+6, 5*i+j+5) for i in range(len(rows)-1) for j in range(4)], 'grey')
    if one: b.add([*P_[-5:], r[m//2]], [(i, i+1, 5) for i in range(4)], 'grey')
    b.add(R[0], [tuple(range(m))], 'dark'); b.tube(R[0], .025, 5, 'grey', closed=True); b.tube(r, .018, 5, 'grey', closed=True); return x_, F, H


def bolts_on(b, pts, every, out, r=.024):
    acc = 0
    for a, c in zip(pts, pts[1:]):
        d = math.dist(a, c); k = max(1, int(d/every))
        for i in range(k): t = (i+.5)/k; b.cube(r*1.6, r*1.6, r*1.6, *[lerp(a[j], c[j], t)+out[j] for j in range(3)], 'grey')


def facing(F, y, o=0.0):
    """Where her face stands at a height, and how it leans there."""
    d = (F(y+.04)-F(y-.04))/.08; t = math.atan(d); return T(0, y+o*math.sin(-t), F(y)+o*math.cos(t)) @ RX(t)


# ---- the 8-inch twin, Mark II ---------------------------------------------------------------------------------
def bl8t(b, g):
    ty, tz, L = 1.08, .62, 8.62
    b.lathe([(0, -.5), (2.95, -.5), (2.95, -.06), (3.07, -.05), (3.07, .0), (0, .0)], ax='y', seg=64, mat='grey'); b.bolts(48, 3.02, 0, .0, 0, r=.02)
    side_ = [(3.04, 1.62), (2.7, 2.02), (2.2, 2.42), (1.6, 2.74), (.9, 2.98), (.1, 3.1), (-1.2, 3.06), (-3.0, 2.95), (-5.2, 2.78), (-5.9, 2.68)]
    front = [(0, 3.02), (.5, 3.0), (.9, 2.93), (1.25, 2.78), (1.55, 2.54), (1.8, 2.22), (2.0, 1.84), (2.13, 1.46), (2.2, 1.08), (2.23, .85)]
    x_, F, H = house(b, side_, .235, front, [(2.5, -6.14), (1.9, -6.26), (0, -6.36)])
    top = H+.036
    # the seams of her roof plates, bolted; a strap down the middle of each side
    for z in (.62, -1.5, -3.7): x = x_(z, H)-.08; b.box(2*x, .022, .16, 0, top+.006, z, .006, 'grey'); [b.cube(.036, .03, .036, lerp(-x+.1, x-.1, i/22), top+.02, z+e, 'grey') for i in range(23) for e in (-.05, .05)]
    prof = [(y, z) for y, z in front if y < 2.19]
    for q in (1, -1):
        x = q*1.05
        # her ports, laced up with canvas round the guns: the collar bolted round each, the bag swelling out of it over the barrel
        slot(b, x, .5, [(.36, F(.36))]+[p for p in prof if p[0] > .4]+[(2.17, 1.25)], .06, .2, .03, 'black')
        boot(g, x, ty, tz+1.35, tz+4.75, .29, [(0, .5, .86, .62), (.22, .55, .74, .72), (.45, .53, .52, .74), (.68, .42, .38, .56), (.86, .38, .37, .4), (1, .355, .355, .355)])
        barrel(g, x, ty, tz, [(.34, 1.4), (.34, 4.6), (.29, 4.72), (.285, 5.6), (.265, 5.68), (.18, L-.5), (.172, L-.34), (.186, L-.16)], .1015, L, 30)
        for v, r in ((5.6, .29), (4.76, .3)): g.ring(r, .011, x, ty, tz+v, 'z', 26, 4, 'grey')
        # the sights' ports between the guns, each with its lid thrown up beside it
        slot(b, q*.27, .1, [(.95, F(.95)), (1.25, F(1.25)), (1.55, F(1.55)), (1.8, F(1.8)), (1.93, F(1.93))], .035, .3, .018, 'black')
        with b.at(facing(F, 1.5, .05)): b.box(.035, .86, .16, q*.45, 0, .06, .012, 'grey'); [b.cyl(.018, .12, q*.45, e, .02, 'y', 7, .003, 'dark') for e in (-.3, .3)]; b.tube([(q*.47, -.12, .14), (q*.53, -.12, .16), (q*.53, .12, .16), (q*.47, .12, .14)], .011, 5, 'dark')
        # the layer's and trainer's hoods low on her shoulders; the lids over their scuttles
        z = 1.05; w = x_(z, .95); a = math.atan2(x_(.7, .95)-x_(1.4, .95), .7)
        with b.at(T(q*w, .98, z) @ RY(q*(pi/2-a)) @ RX(-.23)): b.box(.44, .4, .07, 0, 0, .01, .03, 'grey'); b.box(.36, .32, .06, 0, 0, .05, .03, 'grey'); [b.bolt(c, d, .08, .016, ax='z', mat='grey') for c in (-.14, .14) for d in (-.12, .12)]; b.box(.5, .035, .16, 0, .24, .05, .01, 'grey')
        with b.at(T(q*(x_(1.9, .75)-.0), .75, 1.9) @ RY(q*(pi/2-.62))): b.box(.34, .3, .34, 0, 0, .13, .035, 'grey'); b.box(.2, .15, .03, 0, .01, .31, .008, 'glass')
        # her sides: the straps over the joints of the plates, the hand rails, rungs up her quarter
        for z in (-.9, -3.4):
            with b.at(T(q*x_(z, H/2), H/2, z) @ RY(q*pi/2) @ RX(-math.atan(.235))): b.box(.14, H*1.0, .024, 0, 0, .006, .008, 'grey'); [b.cube(.034, .034, .034, e, v, .024, 'grey') for e in (-.045, .045) for v in [lerp(-1.0, 1.0, i/11) for i in range(12)]]
        for z in (-2.1, -4.3):
            with b.at(T(q*x_(z, 1.86), 1.86, z) @ RY(q*pi/2)): b.tube([(-.72, 0, 0), (-.68, 0, .1), (.68, 0, .1), (.72, 0, 0)], .015, 5, 'rail'); b.rod((0, 0, 0), (0, 0, .1), .012, 5, 'rail')
        for k in range(6): v = .22+.33*k; z = -4.85; w = x_(z, v); b.tube([(q*(w-.02), v, z-.17), (q*(w+.12), v, z-.17), (q*(w+.12), v, z+.17), (q*(w-.02), v, z+.17)], .014, 5, 'rail')
        b.ring(.07, .02, q*(x_(-2.6, .5)+.04), .5, -2.6, 'x', 12, 5, 'dark')
        # her rangefinder's arms: a box out through each side, its window ahead with the flap swung open
        x0, x1 = 2.2, 3.66; c, w = q*(x0+x1)/2, x1-x0; b.box(w, .74, 1.22, c, 1.8, -5.02, .07, 'grey'); b.box(w+.02, .035, 1.28, c, 2.18, -5.02, .012, 'grey'); b.box(.5, .5, .05, q*3.32, 1.8, -4.4, .02, 'dark'); b.cube(.36, .36, .03, q*3.32, 1.8, -4.37, 'glass'); b.box(.5, .52, .035, q*3.02, 1.8, -4.2, .012, 'grey', RY(q*.7)); b.tube([(q*2.7, 2.2, -4.62), (q*2.7, 2.24, -5.4), (q*3.5, 2.24, -5.4), (q*3.5, 2.24, -4.62)], .012, 4, 'grey', closed=True)
        for z in (-4.6, -5.45): b.box(.07, .5, .05, q*3.67, 1.8, z, .012, 'grey')
        b.prism([(q*a_, z) for a_, z in ((2.3, -4.5), (2.75, -4.5), (2.75, -5.5), (2.3, -5.5))][::q], 1.1, 1.43, 'grey') if False else None
        # on her roof: the periscopes and their guards, hatches, eyes, the wire rail on its stanchions
        b.lathe([(.2, 0), (.2, .06), (.11, .1), (.1, .42), (0, .44)], q*2.0, top, .42, 'y', 18, 'grey'); b.box(.2, .17, .3, q*2.0, top+.47, .47, .03, 'grey'); b.cube(.13, .1, .02, q*2.0, top+.47, .63, 'glass')
        b.push(T(q*1.05, top, -2.4)); b.box(.86, .07, .7, 0, .035, 0, .025, 'grey'); b.box(.7, .05, .56, 0, .085, 0, .015, 'grey'); b.tube([(-.13, .1, .16), (-.13, .16, .16), (.13, .16, .16), (.13, .1, .16)], .012, 4, 'dark'); [b.cyl(.026, .16, e, .08, -.33, 'x', 8, .004, 'dark') for e in (-.22, .22)]; b.pop()
        b.box(1.0, .05, .6, q*1.05, top+.02, -5.1, .02, 'grey'); b.lathe([(.1, 0), (.1, .13), (.19, .16), (.19, .25), (0, .31)], q*2.05, top, -1.0, 'y', 16, 'grey')
        for x, z in ((2.2, .2), (2.05, -3.0), (1.9, -5.8), (.6, -.6)): b.ring(.065, .018, q*x, top+.05, z, 'x', 12, 5, 'dark')
    S = [(x_(z, H)-.1, z) for z in (.7, -.9, -2.5, -4.2)]+[(3.5, -4.55), (3.5, -5.5), (2.2, -5.95)]; S = S+[(0, -6.2)]+[(-x, z) for x, z in S[::-1]]
    for x, z in S: b.rod((x, top-.02, z), (x, top+.52, z), .016, 5, 'rail')
    for v in (.27, .52): b.tube([(x, top+v, z) for x, z in S], .007, 4, 'rail')
    # her back: its door, the plate over the rangefinder's middle, a ladder
    b.door(-1.1, .12, -6.3, 'z-', .62, 1.5); b.box(1.5, .46, .06, .35, 1.72, -6.35, .03, 'grey'); [b.bolt(.35+e, 1.72+d, -6.39, .02, ax='z', mat='grey') for e in (-.6, -.2, .2, .6) for d in (-.16, .16)]; b.rungs(1.5, .2, 2.2, -6.3, 'z-', .36, .32, .12)
    b.lathe([(.12, 0), (.12, .12), (0, .16)], 0, top, -3.0, 'y', 14, 'grey')
    slate(b, g); return ty, tz


# ---- the 6-inch twin, Mark XXI ----------------------------------------------------------------------------------
def bl6l(b, g):
    ty, tz, L = 1.27, .5, 7.2
    b.lathe([(0, -.5), (2.6, -.5), (2.6, -.06), (2.71, -.05), (2.71, 0), (0, 0)], ax='y', seg=60, mat='grey'); b.bolts(44, 2.66, 0, .0, 0, r=.018)
    side_ = [(2.36, 1.62), (2.1, 1.84), (1.7, 2.12), (1.2, 2.38), (.6, 2.56), (0, 2.64), (-1.2, 2.55), (-2.6, 2.36), (-3.5, 2.22)]
    front = [(0, 2.36), (.45, 2.35), (.72, 2.32), (.8, 2.28), (1.75, 1.56), (1.93, 1.4), (2.05, 1.2), (2.11, .98), (2.13, .76)]
    x_, F, H = house(b, side_, .06, front, [(2.12, -3.95), (1.75, -4.28), (1.1, -4.5), (0, -4.6)]); top = H+.036
    for z in (.5, -1.3, -2.9): x = x_(z, H)-.08; b.box(2*x, .022, .15, 0, top+.006, z, .006, 'grey'); [b.cube(.034, .03, .034, lerp(-x+.1, x-.1, i/20), top+.02, z+e, 'grey') for i in range(21) for e in (-.045, .045)]
    P_ = [(.74, F(.74)), (.8, F(.8)), (1.75, F(1.75)), (1.93, F(1.93)), (2.05, F(2.05)), (2.1, 1.0)]
    for q in (1, -1):
        x = q*1.08; w = .33; slot(b, x, w, P_, .05, .2, .026, 'black')
        # the cheeks that stand out either side of each port, wider at the foot, and the sill between them
        for s in (1, -1): e = x+s*(w+.05); b.side([(F(.62)-.02, .62), (F(.62)+.3, .7), (F(.95)+.26, .95), (F(1.75)+.13, 1.8), (1.3, 2.17), (.98, 2.2), (.98, 2.1), (1.35, 1.9), (F(1.4), 1.4), (F(.8), .8)], .035, e, mat='grey')
        b.box(2*w+.16, .05, .34, x, .63, F(.62)+.14, .015, 'grey'); b.rod((x, .02, F(.3)+.2), (x, .62, F(.3)+.2), .05, 10, 'grey'); b.box(.3, .1, .3, x, .04, F(.2)+.14, .02, 'grey'); b.box(.18, .1, .18, x, .56, F(.3)+.2, .02, 'grey')
        boot(g, x, ty, tz+1.0, tz+2.35, .235, [(0, .3, .5, .42), (.3, .3, .4, .4), (.6, .27, .3, .33), (.85, .26, .26, .27), (1, .243, .243, .243)], beads=(.3, .55, .75))
        barrel(g, x, ty, tz, [(.23, 1.2), (.228, 3.0), (.21, 3.08), (.2, 4.3), (.178, 4.38), (.128, L-.4), (.124, L-.28), (.138, L-.14)], .0762, L, 28)
        for v, r in ((3.0, .235), (4.3, .206)): g.ring(r, .009, x, ty, tz+v, 'z', 24, 4, 'grey')
        # the sight ports on the middle line, their lids standing up
        slot(b, q*.27, .13, [(.95, F(.95)), (1.35, F(1.35)), (1.75, F(1.75)), (1.86, F(1.86))], .035, .3, .018, 'black')
        with b.at(facing(F, 1.45, .05)): b.box(.03, .9, .3, q*.07, 0, .15, .012, 'grey'); [b.cyl(.017, .1, q*.07, e, .02, 'y', 7, .003, 'dark') for e in (-.32, .32)]
        # a float hung on each side, the straps of the plates, rungs, eyes
        z0 = -1.95; a = math.atan2(2.6-2.24, 3.4); b.push(T(q*(x_(z0, 1.1)+.13), 1.12, z0) @ RY(q*(pi/2+a)) @ RX(-.06)); b.tube([(u, v, 0) for u, v in rrect(-1.32, -.62, 1.32, .62, .6, 6)], .17, 12, 'canvas', closed=True); [b.beam((-1.2, v, -.04), (1.2, v, -.04), .07, .03, 'wood') for v in (-.3, 0, .3)]; [b.tube([(u, -.78, -.1), (u, -.78, .15), (u, -.45, .2), (u, .45, .2), (u, .78, .15), (u, .78, -.1)], .015, 4, 'dark') for u in (-.75, .75)]; b.pop()
        for z in (-.2, -3.45):
            with b.at(T(q*x_(z, H/2), H/2, z) @ RY(q*pi/2) @ RX(-.06)): b.box(.13, H*.99, .022, 0, 0, .006, .008, 'grey'); [b.cube(.032, .032, .032, e, v, .022, 'grey') for e in (-.042, .042) for v in [lerp(-.95, .95, i/10) for i in range(11)]]
        with b.at(T(q*x_(.75, 1.35), 1.35, .75) @ RY(q*(pi/2-.28))): b.box(.4, .34, .06, 0, 0, .01, .03, 'grey'); b.box(.32, .26, .05, 0, 0, .05, .025, 'grey'); b.box(.46, .03, .15, 0, .2, .05, .01, 'grey'); [b.bolt(c, d, .075, .014, ax='z', mat='grey') for c in (-.12, .12) for d in (-.09, .09)]
        with b.at(T(q*x_(.6, 1.92), 1.92, .6) @ RY(q*(pi/2-.2))): b.tube([(-.4, 0, 0), (-.36, 0, .09), (.36, 0, .09), (.4, 0, 0)], .014, 5, 'rail')
        for k in range(6): v = .2+.32*k; b.tube([(q*1.32-.17, v, -4.36), (q*1.32-.17, v, -4.54), (q*1.32+.17, v, -4.54), (q*1.32+.17, v, -4.36)], .014, 5, 'rail')
        b.push(T(q*1.1, top, -2.05)); b.box(.74, .07, .7, 0, .035, 0, .025, 'grey'); b.box(.6, .05, .56, 0, .085, 0, .015, 'grey'); b.tube([(-.12, .1, .16), (-.12, .155, .16), (.12, .155, .16), (.12, .1, .16)], .012, 4, 'dark'); [b.cyl(.024, .14, e, .08, -.33, 'x', 8, .004, 'dark') for e in (-.18, .18)]; b.pop()
        b.lathe([(.1, 0), (.1, .13), (.19, .16), (.19, .25), (0, .31)], q*1.9, top, -.7, 'y', 16, 'grey')
        for x, z in ((2.1, .1), (1.95, -2.7), (1.2, -4.1), (.5, -.3)): b.ring(.062, .017, q*x, top+.05, z, 'x', 12, 5, 'dark')
        with b.at(T(q*.95, .95, -4.5) @ RY(pi-q*.2)): b.box(.62, .8, .05, 0, .1, 0, .03, 'grey'); [b.bolt(c, d, .035, .018, ax='z', mat='grey') for c in (-.24, .24) for d in (-.2, .1, .4)]
    # the officer's periscope at the back of her roof, her door
    b.lathe([(.17, 0), (.17, .05), (.1, .09), (.085, .4), (0, .42)], 0, top, -3.45, 'y', 18, 'grey'); b.box(.17, .3, .2, 0, top+.55, -3.45, .035, 'grey'); b.cube(.1, .1, .02, 0, top+.6, -3.34, 'glass'); b.door(0, .12, -4.58, 'z-', .6, 1.45)
    b.box(.9, .04, .7, 0, top+.02, .2, .015, 'grey')
    slate(b, g); return ty, tz


rn.KINDS.update({'bl8t': (bl8t, 2), 'bl6l': (bl6l, 2)}); KINDS = rn.KINDS
