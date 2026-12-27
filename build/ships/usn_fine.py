"""Steel Currents: Naval Battles. The United States Navy's lighter guns and their directors drawn over again,
piece by piece, for a look from close by: the five-inch twin's armoured house with its slots cut right through
her face and roof, the quadruple and the twin Bofors with their drives, seats, sights and loaders' platform, the
Oerlikon, the Mk 37 with its lids and hoods, the Mk 38. What is seen of each from outside, and no more.
Metres, a mounting's foot at the origin, laid along +z; `b` trains, `g` lifts as well about (0, ty, tz).

Shapes off the Bureau of Ordnance's outline drawings, the ships' photographs and good models of the mounts."""
from usn_battleship import *
import usn_cruiser as us
import usn_battleship as bb
import guns as light
from fine import *
from fine import grid as sheet
from ijn_fine import seat_, pedal
from usn import facing, mk51, radar_sg, mk37 as mk37_


def lid(p, w, h, t=.035, dogs=((1, .0),), hinge=-1, bolts=0):
    """A bolted plate or a hinged lid on a wall at +z, round-cornered: its edge, hinges one side, dogs on the other."""
    p.plate(rrect(-w/2, -h/2, w/2, h/2, min(w, h)*.18, 3), t, m=T(0, 0, t/2-.004), c=.008, mat='grey')
    if hinge: [p.cyl(.02, .1, hinge*(w/2+.005), q*h*.3, t, 'y', 6, .004, 'grey') for q in (-1, 1)]
    for s, v in dogs: p.cube(.09, .03, .03, s*(w/2-.02), v*h, t+.01, 'dark')
    if bolts:
        n = max(2, round((w-.1)/bolts)); m = max(2, round((h-.1)/bolts))
        for i in range(n+1): [stud(p, lerp(-w/2+.05, w/2-.05, i/n), q*(h/2-.045), t-.006, .012, .01) for q in (-1, 1)]
        for j in range(1, m): [stud(p, q*(w/2-.05), lerp(-h/2+.045, h/2-.045, j/m), t-.006, .012, .01) for q in (-1, 1)]


# ---- the five-inch twin of the battleships and cruisers ------------------------------------------------------------
def five38tf(b, g, barrel=None, floats=False):
    """5-inch/38 twin, Mk 28 and Mk 32: a flat raked face over an undercut foot, straight sides, the whole back one round sweep; a slot for each gun."""
    ty, tz = 1.88, .55; GX = (-1.07, 1.07); H = 3.12; y0 = .3; yk = 1.14; W, zc = 2.33, -.42; xf, zf = 2.02, 2.36; hw = .26; zn = .12; ys = 1.36
    FZ = lambda y: lerp(2.14, zf, (y-y0)/(yk-y0)) if y < yk else lerp(zf, .9, (y-yk)/(H-yk)); X = lambda z: lerp(W, xf, max(0, (z-zc)/(zf-zc)))
    b.lathe([(0, 0), (2.12, 0), (2.12, .08), (1.98, .12), (1.98, y0+.02), (0, y0+.02)], ax='y', seg=48, mat='grey'); b.bolts(32, 2.05, 0, .08, 0, r=.026)
    n = 22; arc_ = [pi*i/n for i in range(1, n)]
    def ring(y, o=0.0): f = FZ(y)-o*.6; r = W-o; return [(X(f)-o, y, f), (r, y, zc)]+[(r*math.cos(a), y, zc-r*1.055*math.sin(a)) for a in arc_]+[(-r, y, zc), (-X(f)+o, y, f)]
    R = [ring(y0), ring(yk), ring(H-.03), ring(H, .03)]; m = len(R[0]); V = [q for r in R for q in r]; b.add(V, [(i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1)[::-1] for i in range(3) for j in range(m-1)], 'grey')
    # her face in strips, open where the guns come through; her roof, notched for them
    xs = lambda y: [-X(FZ(y)), GX[0]-hw, GX[0]+hw, GX[1]-hw, GX[1]+hw, X(FZ(y))]
    for a, c, op in ((y0, yk, 0), (yk, ys, 0), (ys, H-.03, 1)):
        for k in range(5):
            if op and k in (1, 3): continue
            facing(b, [(xs(a)[k], a, FZ(a)), (xs(a)[k+1], a, FZ(a)), (xs(c)[k+1], c, FZ(c)), (xs(c)[k], c, FZ(c))], (0, .4, 1), 'grey')
    t = R[-1]; fz = t[0][2]; front = [(x_, H, z_) for q in (0, 1) for x_, z_ in ((GX[q]-hw, fz), (GX[q]-hw, zn), (GX[q]+hw, zn), (GX[q]+hw, fz))]; facing(b, t+front, (0, 1, 0), 'grey')
    for k in range(0, 5, 2): u = xs(H-.03); e = [-t[0][0], *u[1:5], t[0][0]]; facing(b, [(u[k], H-.03, FZ(H-.03)), (u[k+1], H-.03, FZ(H-.03)), (e[k+1], H, fz), (e[k], H, fz)], (0, 1, 1), 'grey')
    for x in GX:
        for q in (-1, 1):
            facing(b, [(x+q*hw, ys, FZ(ys)), (x+q*hw, H-.03, FZ(H-.03)), (x+q*hw, H, fz), (x+q*hw, H, zn), (x+q*hw, ys, zn)], (-q, 0, 0), 'grey')
            o = [(ys-.06, FZ(ys)+.05), (H-.0, fz+.035), (H+.035, zn-.05)]; b.tube([(x+q*(hw+.04), v, z) for v, z in o], .028, 6, 'grey')                          # the rolled bar round its edge
        b.tube([(x-hw-.04, H+.03, zn-.05), (x+hw+.04, H+.03, zn-.05)], .028, 6, 'grey'); b.tube([(x-hw-.04, ys-.05, FZ(ys)+.045), (x+hw+.04, ys-.05, FZ(ys)+.045)], .028, 6, 'grey')
        facing(b, [(x-hw, ys, zn), (x+hw, ys, zn), (x+hw, H, zn), (x-hw, H, zn)], (0, 0, 1), 'dark'); facing(b, [(x-hw, ys, zn), (x+hw, ys, zn), (x+hw, ys, FZ(ys)), (x-hw, ys, FZ(ys))], (0, 1, 0), 'dark')
    # welts: her foot, her knuckle, her roof's edge, the butts of her plates with their rivets
    b.tube([(x*1.004, y0+.03, z) for x, _, z in ring(y0)], .032, 5, 'grey', closed=True); b.tube([(X(zf), yk, zf), (-X(zf), yk, zf)], .016, 4, 'grey'); b.tube([(x, H-.012, z) for x, _, z in ring(H, .012)], .016, 4, 'grey')
    lat = math.atan2(xf-W, zf-zc)                                                    # how far her side turns in going forward
    S = lambda q, y, z, o=0.0: T(q*(X(z)+o*.99), y, z) @ RY(q*(pi/2+lat)); B_ = lambda a, y, o=0.0: T((W+o)*math.sin(a), y, zc-(W*1.055+o)*math.cos(a)) @ RY(pi-a)      # a frame on her side, on her round back
    for q in (-1, 1):
        # the pointer's and the checker's sights: armoured hoods stood out from her side, their windows forward
        for z, y in ((1.42, 1.98), (.62, 2.5)):
            if q < 0 and z < 1: continue
            with b.at(S(q, y, z)): b.loft([[(e*.2, v*.2, -.02) for e, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(e*.2, v*.2, .1) for e, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(e*.15, v*.16, .27) for e, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]], 'grey'); b.box(.44, .04, .2, 0, .215, .1, .008, 'grey'); b.box(.34, .05, .1, 0, -.24, .06, .01, 'grey')
            with b.at(T(q*(X(z)+.14), y, z+.2)): b.box(.2, .24, .06, 0, 0, .0, .015, 'grey'); b.cube(.13, .15, .02, 0, 0, .035, 'glass')
        with b.at(S(q, .86, 1.35)): lid(b, .72, .74, .03, (), 0, .12)                                                         # the plate over her training gear
        with b.at(S(q, 1.45, .1)):                                                                                       # her side door, oval, its two hinges, dogs, grab
            o = [(.33*math.cos(a), .58*math.sin(a)) for a in [2*pi*i/20 for i in range(20)]]; b.plate([(x*1.12, y*1.07) for x, y in o], .022, m=T(0, 0, .008), c=.004, mat='grey'); b.plate(o, .05, m=T(0, 0, .03), c=.014, mat='grey')
            for v in (-.3, .3): b.cyl(.022, .14, -.33*q, v, .05, 'y', 7, .004, 'grey'); b.beam((-.33*q, v, .055), (-.08*q, v, .065), .06, .02, 'grey'); b.cube(.1, .035, .04, .3*q, v*.8, .06, 'dark')
            b.tube([(.16*q, -.1, .05), (.16*q, -.1, .11), (.16*q, .12, .11), (.16*q, .12, .05)], .012, 5, 'dark')
        for k in range(7):
            with b.at(S(q, .56+.34*k, -.32)): b.tube([(-.17, 0, -.01), (-.17, 0, .13), (.17, 0, .13), (.17, 0, -.01)], .013, 4, 'rail')
        for a0, a1, v in ((.95, 1.5, 2.62), (.5, 1.5, .62)): c = [tuple(B_(q*lerp(a0, a1, i/8), v, .09).to_translation()) for i in range(9)]; b.tube(c, .015, 5, 'rail'); [b.rod(c[i], tuple(B_(q*lerp(a0, a1, i/8), v, -.01).to_translation()), .012, 4, 'rail') for i in (0, 4, 8)]
        for a in (1.57, .92):                                                                    # straps down the joints of her plates
            with b.at(B_(q*a, (y0+H)/2)): strap(b, .1, H-y0-.12, 0, 0, -.004, .02); [stud(b, e*.03, lerp(-1.25, 1.25, k/11), .012, .009, .009) for k in range(12) for e in (-1, 1)]
        # round her back: the big hinged doors to the powder and the projectile hoists, small ports in them, the cases' flap, vents
        with b.at(B_(q*.42, 1.62)): lid(b, .8, .86, .04, ((q, .26), (q, -.26)), -q); b.push(T(.06*q, .04, .04)); lid(b, .3, .26, .03, ((q, 0),), -q); b.pop()
        with b.at(B_(q*.4, .86)): lid(b, .42, .34, .04, ((q, 0),), -q)
        with b.at(B_(q*.74, 2.3)): b.box(.52, .34, .16, 0, 0, .06, .02, 'grey'); [b.cube(.44, .02, .03, 0, -.11+.055*k, .145, 'dark') for k in range(5)]
        for z in (.35, -1.6): b.lathe([(.055, 0), (.055, .05), (.02, .07), (.02, .13), (0, .14)], q*1.55, H, z, 'y', 8, 'grey')
        if floats:
            carley(b, q*2.6, 1.5, -.55, RZ(q*pi/2), 1.42, 2.35, .17); [b.beam((q*2.3, v, z), (q*2.64, v, z), .06, .06, 'grey') for z in (-1.3, .2) for v in (.82, 2.2)]
    # her captain's blast hood on the edge of her roof, on her port quarter: a coffer with three windows and a hinged top, the bar round it
    with b.at(T(1.2, H, -2.05) @ RY(.12)):
        b.prism(rrect(-.36, -.34, .36, .34, .13, 3), -.02, .42, 'grey', bottom=False); b.prism(rrect(-.38, -.36, .38, .36, .14, 3), .42, .47, 'grey'); b.cyl(.022, .5, 0, .46, -.36, 'x', 7, .004, 'dark')
        for a, d in ((0, .345), (pi/2, .365), (-pi/2, .365)): b.push(RY(a)); b.box(.34, .19, .05, 0, .27, d, .01, 'grey'); b.cube(.26, .11, .02, 0, .27, d+.03, 'glass'); b.cube(.38, .025, .11, 0, .38, d+.03, 'grey'); b.pop()
        b.tube([(-.45, .0, -.2), (-.45, .3, -.2), (-.45, .3, .44), (.45, .3, .44), (.45, .3, -.2), (.45, 0, -.2)], .014, 5, 'rail')
    for x, z in ((-1.1, -1.75), (0, -2.1)): b.push(T(x, H, z) @ RX(-pi/2)); lid(b, .66, .6, .05, ((1, .25), (1, -.25)), -1); b.pop()
    for x, z, r in ((-.55, -.75, .19), (.55, -.75, .19), (-1.72, -.9, .15), (1.72, -.55, .15)): b.lathe([(r*.7, 0), (r*.7, .16), (r, .18), (r, .27), (r*.7, .33), (0, .35)], x, H, z, 'y', 14, 'grey')
    b.box(4.3, .025, .09, 0, H+.012, -.32, .006, 'grey')
    for x in GX:                                                                         # the drum that shuts each slot, the slide, its two cylinders, the barrel
        g.lathe([(0, -hw+.015), (.46, -hw+.015), (.47, -hw+.03), (.47, hw-.03), (.46, hw-.015), (0, hw-.015)], x, ty, tz, 'x', 28, 'grey'); g.box(.4, .42, .66, x, ty+.01, tz+.62, .05, 'grey')
        for q in (-1, 1): g.cyl(.065, .74, x+q*.12, ty+.26, tz+.62, 'z', 10, .014, 'grey')
        g.lathe(barrel or [(0, .9), (.2, .9), (.2, 1.5), (.182, 1.55), (.182, 1.75), (.166, 1.8), (.155, 2.6), (.13, 3.95), (.143, 4.05), (.143, 4.2), (.13, 4.24), (.068, 4.24), (.064, 4.2), (.0635, 3.4), (0, 3.4)], x, ty, tz, 'z', 20, 'gun')
    return ty, tz


def five38tr(b, g): return five38tf(b, g, None, True)
def five54tf(b, g): return five38tf(b, g, [(0, .9), (.225, .9), (.225, 1.75), (.2, 1.84), (.182, 3.0), (.165, 3.1), (.128, 5.7), (.142, 5.82), (.142, 5.98), (.13, 6.02), (.068, 6.02), (.064, 5.98), (.0635, 5.1), (0, 5.1)])


# ---- the Bofors ----------------------------------------------------------------------------------------------------
def gun40(g, x, o, ty, tz):
    """One 40 mm: its water jacket and flash cone, the recoil spring's case, the breech, its loader's hopper standing up with the clips in it (`o` which side the hopper's lip is)."""
    g.lathe([(0, .02), (.1, .02), (.1, .24), (.088, .26), (.088, .3), (.1, .32), (.1, .5), (.078, .54), (.075, 1.5), (.083, 1.52), (.083, 1.58), (.048, 1.62), (.038, 1.98), (.072, 2.32), (.066, 2.32), (.02, 2.05), (0, 2.05)], x, ty, tz+.05, 'z', 12, 'gun')
    g.box(.2, .27, .78, x, ty, tz-.32, .025, 'grey'); g.box(.17, .2, .5, x, ty-.015, tz-.94, .04, 'grey'); g.cyl(.045, .8, x, ty-.15, tz+.42, 'z', 8, .008, 'grey')
    for q in (-1, 1): g.side([(tz-.62, ty+.11), (tz-.1, ty+.11), (tz-.12, ty+.46), (tz-.5, ty+.52), (tz-.6, ty+.4)], .016, x+q*.09, mat='grey')
    g.cube(.17, .32, .02, x, ty+.29, tz-.115, 'grey')
    for k in range(4): g.lathe([(0, -.17), (.031, -.17), (.031, .1), (.02, .13), (.018, .2), (0, .24)], x, ty+.31, tz-.53+.105*k, 'y', 6, 'brass')
    g.beam((x+o*.1, ty+.03, tz-.5), (x+o*.17, ty+.08, tz-.5), .03, .05, 'dark'); g.beam((x+o*.17, ty+.08, tz-.5), (x+o*.17, ty+.2, tz-.62), .025, .04, 'dark')


def ringsight(b, x, y, z, r=.23):
    """The layers' ring sight: two rings on their spokes, a bead on a stalk behind."""
    for k in (1, .55, .2): b.ring(r*k, .009, x, y, z, 'z', 16, 3, 'dark')
    for a in (0, pi/4, pi/2, 3*pi/4): b.rod((x-r*math.cos(a), y-r*math.sin(a), z), (x+r*math.cos(a), y+r*math.sin(a), z), .006, 3, 'dark')
    b.rod((x, y-r-.02, z), (x, y-r-.02, z-.5), .012, 4, 'grey'); b.rod((x, y-r-.02, z-.5), (x, y+.01, z-.5), .009, 4, 'dark'); b.ring(.03, .008, x, y+.03, z-.5, 'z', 8, 3, 'dark')


def bofors4f(b, g):
    """The quadruple 40 mm, Mk 2: two twin guns a stride apart in one carriage on a turning base, a drive before each, a man on a seat either side with his cranks and ring sight, the loaders' platform behind."""
    ty, tz = 1.24, -.1; XS = (-.9, -.66, .66, .9)
    b.lathe([(0, 0), (1.2, 0), (1.2, .06), (1.08, .1), (1.04, .2), (1.12, .23), (1.12, .33), (0, .33)], ax='y', seg=36, mat='grey'); b.bolts(20, 1.14, 0, .06, 0, r=.024)
    for q in (-1, 1): b.beam((q*.78, .4, -1.1), (q*.78, .4, .72), .2, .16, 'grey')                         # the carriage's two beams, tied across
    for z in (-.95, .1, .62): b.beam((-1.3, .42, z), (1.3, .42, z), .12, .14, 'grey')
    for q in (-1, 1):
        for x in (q*.5, q*1.06):                                                                    # her cheeks, holed, webbed, their trunnion caps
            b.side([(-.72, .46), (.5, .46), (.42, .72), (.14, ty+.12), (tz, ty+.18), (tz-.24, ty+.12), (-.52, .8)], .05, x, [[(-.12+.13*math.cos(a), .74+.12*math.sin(a)) for a in [2*pi*i/9 for i in range(9)]]], mat='grey')
            b.cyl(.1, .1, x, ty, tz, 'x', 14, .012, 'grey')
        # the drive's rounded case under the barrels, its gear box and shafts, the flex conduit to it
        with b.at(T(q*.78, .52, .74)): b.prism(rrect(-.2, -.2, .2, .2, .1, 4), -.12, .52, 'grey'); b.lathe([(.2, 0), (.17, .1), (.08, .14), (0, .14)], 0, .52, 0, 'y', 16, 'grey'); b.box(.3, .3, .08, 0, .2, .2, .03, 'grey'); [stud(b, e*.11, .2+f*.11, .24, .012, .01) for e in (-1, 1) for f in (-1, 1)]
        b.box(.34, .26, .34, q*1.3, .56, .5, .05, 'grey'); b.cyl(.05, .7, q*1.0, .62, .5, 'x', 10, .01, 'dark'); b.tube(bend([(q*.6, .56, .9), (q*.3, .5, 1.0), (q*.18, .4, .6)], .12, 3), .024, 5, 'dark')
        # his station: seat, crank wheels on their column, foot rests out ahead, the sight over all on its braced arm
        seat_(b, q*1.5, -.72, .74, .36); b.lathe([(.07, 0), (.06, .5), (.09, .54), (.09, .66), (0, .68)], q*1.42, .42, -.1, 'y', 10, 'grey'); b.box(.22, .16, .2, q*1.42, 1.02, -.1, .03, 'grey')
        for e in (-1, 1): b.handwheel(.13, q*1.42+e*.16, 1.02, -.12, ax='x', mat='dark', knob=True)
        b.beam((q*1.4, .42, .1), (q*1.62, .4, .78), .07, .05, 'grey'); b.box(.42, .025, .22, q*1.62, .44, .8, .006, 'dark', RX(-.35)); [b.cube(.42, .02, .015, q*1.62, .455+.03*k, .8+.07*k-.05, 'grey') for k in (-1, 0, 1)]
        b.beam((q*1.3, .7, .42), (q*1.44, 1.42, .3), .05, .05, 'grey'); b.beam((q*1.62, .7, .3), (q*1.5, 1.42, .3), .04, .04, 'grey'); ringsight(b, q*1.47, 1.7, .32, .23)
        # splinter plates at her front corners, laid back on their stays
        with b.at(T(q*1.42, 0, 1.0) @ RY(q*.18) @ RX(-.16)): b.plate([(-.36, .42), (.36, .42), (.36, 1.02), (.2, 1.3), (-.36, 1.3)] if q > 0 else [(-.36, .42), (.36, .42), (.36, 1.3), (-.2, 1.3), (-.36, 1.02)], .022, c=0, mat='grey'); [stud(b, lerp(-.3, .3, k/3), .5, .01, .012, .01) for k in range(4)]
        b.rod((q*1.4, .95, .86), (q*1.32, .62, .5), .022, 4, 'grey')
    b.box(.62, .46, .84, 0, .66, -.42, .05, 'grey'); b.cyl(.19, .56, 0, .98, -.4, 'z', 16, .025, 'grey'); [b.ring(.195, .012, 0, .98, -.6+.13*k, 'z', 16, 3, 'grey') for k in range(4)]; b.box(.4, .3, .1, 0, .7, .05, .02, 'dark'); b.cyl(.04, 1.0, 0, .62, .72, 'x', 8, .008, 'dark')
    with b.at(T(0, 0, .98) @ RX(-.16)): b.plate([(-.44, .4), (.44, .4), (.44, 1.2), (-.44, 1.2)], .022, c=0, mat='grey'); [stud(b, e*.38, lerp(.48, 1.12, k/3), .01, .012, .01) for k in range(4) for e in (-1, 1)]
    # the loaders' platform across her back, up two steps, its bearers, posts splayed out, chains; racks of clips under its rail
    out = [(-1.86, -.98), (-1.86, -1.62), (-1.5, -2.06), (1.5, -2.06), (1.86, -1.62), (1.86, -.98), (1.1, -.98), (1.1, -1.24), (-1.1, -1.24), (-1.1, -.98)]
    b.prism(out, .6, .635, 'dark'); b.tube([(x, .61, z) for x, z in out[:6]], .026, 5, 'grey'); [b.beam((x, .42, -.98), (x, .57, -2.0), .06, .09, 'grey') for x in (-1.3, -.45, .45, 1.3)]
    for i in range(9): b.cube(3.3, .012, .018, 0, .64, -1.32-.085*i, 'grey') if i < 8 else None
    p_ = [(-1.84, .62, -1.02), (-1.84, .62, -1.6), (-1.5, .62, -2.03), (-.5, .62, -2.04), (.5, .62, -2.04), (1.5, .62, -2.03), (1.84, .62, -1.6), (1.84, .62, -1.02)]; q_ = [(x*1.05, 1.56, z-(.08 if z < -1.9 else 0)) for x, _, z in p_]
    [b.rod(a, c, .02, 5, 'grey') for a, c in zip(p_, q_)]; [b.tube([tuple(Vector(a).lerp(Vector(c), t)) for a, c in zip(p_, q_)], .015, 4, 'rail') for t in (.5, 1)]
    for q in (-1, 1):
        for s in (.62, 1.18): b.box(.46, .2, .13, q*s, .8, -1.98, .012, 'grey'); [b.lathe([(0, 0), (.028, 0), (.028, .16), (.016, .2), (0, .24)], q*s-.165+.11*k, .88, -1.98, 'y', 6, 'brass') for k in range(4)]
        b.beam((q*1.95, .3, -1.2), (q*1.66, .6, -1.2), .3, .03, 'dark')
    for x in XS: gun40(g, x, 1 if abs(x) > .7 and x > 0 or (abs(x) < .7 and x < 0) else -1, ty, tz)
    for q in (-1, 1): g.box(.5, .17, .36, q*.78, ty-.03, tz+.0, .03, 'grey'); g.cube(.5, .05, .62, q*.78, ty-.17, tz-.34, 'grey'); g.beam((q*.78, ty-.2, tz+.1), (q*.78, ty-.34, tz+.26), .12, .05, 'dark')
    g.cyl(.045, 1.0, 0, ty, tz, 'x', 10, .006, 'dark')
    return ty, tz


def bofors2f(b, g):
    """The twin, Mk 1: one such pair between two cheeks, the men's stations close either side."""
    ty, tz = 1.16, -.12
    b.lathe([(0, 0), (.82, 0), (.82, .06), (.7, .1), (.68, .2), (.76, .23), (.76, .31), (0, .31)], ax='y', seg=30, mat='grey'); b.bolts(16, .76, 0, .06, 0, r=.022); b.beam((0, .38, -.9), (0, .38, .6), .5, .14, 'grey')
    for q in (-1, 1):
        b.side([(-.72, .4), (.5, .4), (.4, .68), (.12, ty+.11), (tz, ty+.17), (tz-.24, ty+.11), (-.52, .76)], .05, q*.36, [[(-.12+.12*math.cos(a), .7+.11*math.sin(a)) for a in [2*pi*i/9 for i in range(9)]]], mat='grey'); b.cyl(.1, .1, q*.4, ty, tz, 'x', 14, .012, 'grey')
        with b.at(T(q*.62, .4, .42)): b.prism(rrect(-.16, -.18, .16, .18, .08, 4), 0, .5, 'grey'); b.lathe([(.16, 0), (.13, .08), (0, .1)], 0, .5, 0, 'y', 14, 'grey'); [stud(b, e*.09, .2+f*.11, .176, .012, .01) for e in (-1, 1) for f in (-1, 1)]
        seat_(b, q*.98, -.66, .7, .3); b.lathe([(.06, 0), (.055, .46), (.08, .5), (.08, .62), (0, .64)], q*.92, .36, -.08, 'y', 10, 'grey'); b.box(.2, .15, .18, q*.92, .92, -.08, .025, 'grey'); [b.handwheel(.12, q*.92+e*.14, .92, -.1, ax='x', mat='dark', knob=True) for e in (-1, 1)]
        b.beam((q*.8, .4, .2), (q*1.02, .38, .7), .06, .05, 'grey'); b.box(.34, .025, .2, q*1.02, .42, .72, .006, 'dark', RX(-.35)); b.beam((q*.7, .8, .4), (q*.94, 1.34, .28), .045, .045, 'grey'); b.beam((q*.92, .95, .0), (q*.94, 1.34, .28), .03, .03, 'grey'); ringsight(b, q*.94, 1.58, .28, .2)
    b.box(.46, .4, .5, 0, .6, -.66, .04, 'grey'); b.cube(.62, .26, .04, 0, .66, .5, 'grey')
    out = [(-1.26, -.9), (-1.26, -1.34), (-.96, -1.7), (.96, -1.7), (1.26, -1.34), (1.26, -.9)]; b.prism(out, .5, .535, 'dark'); b.tube([(x, .51, z) for x, z in out], .024, 5, 'grey'); [b.beam((x, .38, -.8), (x, .47, -1.64), .06, .08, 'grey') for x in (-.7, .7)]
    p_ = [(x*.985, .52, z*.985) for x, z in out]; q_ = [(x*1.05, 1.44, z-(.07 if z < -1.6 else 0)) for x, _, z in p_]; [b.rod(a, c, .019, 5, 'grey') for a, c in zip(p_, q_)]; [b.tube([tuple(Vector(a).lerp(Vector(c), t)) for a, c in zip(p_, q_)], .014, 4, 'rail') for t in (.5, 1)]
    for q in (-1, 1): b.box(.46, .2, .13, q*.5, .7, -1.62, .012, 'grey'); [b.lathe([(0, 0), (.028, 0), (.028, .16), (.016, .2), (0, .24)], q*.5-.165+.11*k, .78, -1.62, 'y', 6, 'brass') for k in range(4)]
    for x in (-.123, .123): gun40(g, x, 1 if x > 0 else -1, ty, tz)
    g.box(.5, .17, .36, 0, ty-.03, tz, .03, 'grey'); g.cube(.42, .05, .62, 0, ty-.17, tz-.34, 'grey')
    return ty, tz


# ---- the Oerlikon ----------------------------------------------------------------------------------------------------
def oerlikonf(b, g, shield=True, twin=False):
    """20 mm on its tripod pedestal or its column: a coned foot with webs, the raising wheel, the fork; the shield in two leaves, the drum, the shoulder rests, the lead-computing sight."""
    ty, tz = 1.4, 0.0
    b.lathe([(0, 0), (.42, 0), (.42, .04), (.34, .07), (.2, .34), (.155, .8), (.19, .83), (.19, .95), (.12, .98), (.115, 1.12), (0, 1.12)], ax='y', seg=14, mat='grey'); b.bolts(8, .37, 0, .04, 0, r=.022)
    for a in range(4): b.push(RY(pi/2*a+pi/4)); b.side([(.14, .07), (.36, .07), (.16, .52)], .018, 0, mat='grey'); b.pop()
    b.handwheel(.14, .25, .88, 0, ax='x', mat='dark', knob=True)
    for q in (-1, 1):
        b.side([(-.07, 1.08), (.07, 1.08), (.06, ty+.09), (-.06, ty+.09)], .03, q*(.14 if not twin else .3), mat='grey'); b.beam((0, 1.11, 0), (q*(.15 if not twin else .31), 1.11, 0), .12, .06, 'grey')
        if shield:
            x0 = .12 if not twin else .28
            b.plate([(q*x0, -.66), (q*(x0+.52), -.66), (q*(x0+.6), -.34), (q*(x0+.6), .3), (q*(x0+.32), .56), (q*x0, .56)][::q], .014, m=T(0, ty-.02, .42) @ RX(-.1), c=0, mat='grey')
            for v in (-.42, .18): b.beam((q*x0*1.1, ty+v-.02, .44-v*.1), (q*(x0+.56), ty+v-.02, .44-v*.1), .035, .018, 'grey'); b.rod((q*(x0+.03), 1.22, .03), (q*(x0+.26), ty+v, .4), .016, 4, 'grey')
    for x in ((0,) if not twin else (-.13, .13)):
        g.box(.13, .15, .82, x, ty, -.06, .02, 'gun'); g.cyl(.05, .3, x, ty, -.6, 'z', 10, .012, 'gun'); g.lathe([(0, .34), (.056, .34), (.056, .42)]+[(r, .44+.05*k+d) for k in range(7) for r, d in ((.052, 0), (.052, .026), (.04, .03), (.04, .046))]+[(.036, .82), (.028, .9), (.024, 1.36), (.036, 1.42), (.036, 1.52), (.016, 1.52), (0, 1.44)], x, ty, 0, 'z', 9, 'gun')
        g.lathe([(0, -.095), (.13, -.095), (.155, -.075), (.155, .075), (.13, .095), (.05, .095), (.05, .13), (0, .13)], x, ty+.2, -.05, 'z', 16, 'dark'); [g.beam((x, ty+.2, .1), (x+.13*math.cos(a), ty+.2+.13*math.sin(a), .1), .016, .012, 'dark') for a in (pi/6, 5*pi/6, -pi/2)]; g.tube([(x-.05, ty+.34, -.1), (x-.05, ty+.4, -.05), (x+.05, ty+.4, -.05), (x+.05, ty+.34, -.1)], .01, 4, 'dark')
    w = .1 if not twin else .22
    for q in (-1, 1): g.cyl(.045, .07, q*w, ty, 0, 'x', 9, .006, 'grey'); g.tube(bend([(q*.06, ty-.04, -.46), (q*.19, ty-.05, -.62), (q*.22, ty-.05, -.86), (q*.22, ty+.1, -1.02)], .1, 3), .02, 6, 'dark'); g.box(.09, .2, .05, q*.22, ty+.0, -.99, .02, 'canvas', RX(.2)); g.tube([(q*.05, ty-.07, -.5), (q*.09, ty-.2, -.56)], .016, 5, 'dark')
    g.beam((0, ty+.08, -.42), (0, ty+.33, -.42), .05, .04, 'grey'); g.box(.17, .13, .2, 0, ty+.4, -.42, .025, 'dark'); g.box(.09, .1, .02, 0, ty+.42, -.53, .006, 'glass'); g.cube(.12, .08, .012, 0, ty+.42, -.315, 'glass')
    if not twin: g.box(.1, .3, .22, 0, ty-.24, -.1, .03, 'canvas')
    return ty, tz


def oerlikon2f(b, g): return oerlikonf(b, g, True, True)


def quad11f(b, g): return us.quad11(b, g)


# ---- directors ---------------------------------------------------------------------------------------------------------
def mk37f(p, x, y, z, radar=4, mk22=0):
    """The Mk 37 with what shows on it close by: raised lids over its roof and its front, hoods, the trunk of its cables, a railed step round its after side; `radar` 4 its twin troughs, 12 those with the
    nodding dish of the Mk 22 on side `mk22`."""
    mk37_(p, x, y, z, bool(radar))
    with p.at(T(x, y, z)):
        for q in (-1, 1):
            for zz in (.02, -1.18): p.push(T(q*1.0, 1.985, zz) @ RX(-pi/2)); lid(p, .5, .42, .05, ((q, 0),), -q); p.pop()
            with p.at(T(q*1.0, 1.98-(.62-.35)*.72+.02, .66) @ RX(-pi/2+math.atan(.72))): lid(p, .52, .4, .045, ((q, 0),), -q)
            with p.at(T(q*1.2, 1.0, 1.34) @ RY(q*.72)): b_ = p; b_.box(.3, .36, .14, 0, 0, .03, .04, 'grey'); b_.cube(.18, .2, .02, 0, .0, .11, 'glass'); b_.cube(.36, .03, .2, 0, .2, .06, 'grey')
            for v in (.5, 1.0, 1.5): p.beam((q*1.464, v, -1.05), (q*1.464, v, -.92), .16, .012, 'grey')
            with p.at(T(q*1.46, 1.05, -.86) @ RY(q*pi/2)): strap(p, .09, 1.75, 0, 0, -.004, .018); [stud(p, e*.028, lerp(-.8, .8, k/9), .012, .008, .008) for k in range(10) for e in (-1, 1)]
            p.tube([(q*.95, .32, -1.68), (q*1.05, .32, -2.05), (q*.2, .32, -2.12)], .016, 4, 'rail'); p.lathe([(.05, 0), (.05, .2), (.09, .22), (.09, .3), (0, .33)], q*1.28, 1.98, -.55, 'y', 10, 'grey')
        p.prism([(-1.1, -1.66), (1.1, -1.66), (1.05, -2.1), (-1.05, -2.1)], -.02, .02, 'dark'); [p.beam((q*.8, -.03, -1.5), (q*.8, -.03, -2.08), .06, .07, 'grey') for q in (-1, 1)]; o = [(-1.04, .02, -1.72), (-1.02, .02, -2.07), (0, .02, -2.09), (1.02, .02, -2.07), (1.04, .02, -1.72)]; [p.rod(a, (a[0], .95, a[2]), .018, 5, 'rail') for a in o]; [p.tube([(a, v, c) for a, _, c in o], .013, 4, 'rail') for v in (.5, .95)]
        p.tube(bend([(.5, 1.98, -1.3), (.5, 2.6, -1.2), (.3, 3.3, -.66)], .3, 4), .03, 6, 'dark'); p.push(T(-.55, .3, -1.72) @ RY(pi)); lid(p, .5, 1.15, .045, ((1, .3), (1, -.3)), -1); p.pop()
    if mk22: us.mk22(p, x+mk22*1.85, y+3.95, z-.1); p.beam((x+mk22*.95, y+3.97, z-.35), (x+mk22*1.85, y+3.97, z-.3), .09, .09, 'grey')


def mk38f(p, x, y, z, fd=1):
    """The Mk 38 with its roof's rail, lids, the steps and straps on its armour, the cables up to its aerial."""
    bb.mk38(p, x, y, z, fd)
    with p.at(T(x, y, z) @ RY(0 if fd > 0 else pi)):
        for q in (-1, 1):
            for zz in (.35, -.72): p.push(T(q*1.626, .8, zz) @ RY(q*pi/2)); strap(p, .1, 1.15, 0, 0, -.004, .02); [stud(p, e*.03, lerp(-.5, .5, k/6), .014, .009, .009) for k in range(7) for e in (-1, 1)]; p.pop()
            [p.tube([(q*1.4+e, .35+.3*k, -1.46) for e in (0,)]+[(q*1.46, .35+.3*k, -1.56), (q*1.2, .35+.3*k, -1.8), (q*1.12, .35+.3*k, -1.7)], .013, 4, 'rail') for k in range(4)]
            p.push(T(q*1.12, 1.6, .0) @ RX(-pi/2)); p.pop()
            for k in range(3): p.ring(.345, .014, q*(1.45+1.2+.5*k), .84, -.05, 'x', 20, 4, 'grey')
        p.rail([(-1.2, 1.74, .3), (-1.38, 1.74, -.9), (-1.0, 1.74, -1.36), (1.0, 1.74, -1.36), (1.38, 1.74, -.9), (1.2, 1.74, .3)], .8, 2, 1.0); p.tube(bend([(.3, 1.74, -1.0), (.3, 2.4, -.9), (.2, 2.7, -.3)], .2, 4), .035, 6, 'dark')


def turret45(b, g):
    """The 16-inch/45 triple, Mk 6: the Iowas' house, guns five calibres shorter; the bolts down its face plates' edges and along its roof's, the lids over its sights."""
    t = turret16(b, g, 16.35); _house45(b); return t


def turret45q(b, g):
    """The same with a quadruple Bofors' round tub on a drum on the after end of its roof, its director's pedestal before it."""
    t = turret16(b, g, 16.35, True); _house45(b); H, z, r = 2.99, -6.55, 2.72; v = H+.34
    b.lathe([(1.95, -.02), (1.95, .1), (1.7, .16), (1.7, v-.14), (r, v-.1), (r, v), (0, v)], 0, 0, z, 'y', 44, 'grey')
    b.lathe([(r-.05, .004), (0, .004)], 0, v, z, 'y', 44, 'deck'); g0 = D(40); screen(b, ring_of(0, z, r, g0/2, 2*pi-g0/2, 34), v-.1, v+1.42, every=.95); seat4(b, 0, v, z); lockers_(b, 0, v, z, r, 9, g0/2+.2, 2*pi-g0/2-.2)
    for a in (.7, 1.5, 2.3, -.7, -1.5, -2.3): b.push(T(0, v-.1, z) @ RY(pi+a)); web(b, [(1.69, 0), (r-.05, 0), (r-.05, -.05), (1.69, -.2)], .04); b.pop()
    b.push(T(0, 0, z) @ RY(pi*.62)); b.rungs(0, H+.2, v+1.4, r, 'z+', .4, .32, .1); b.pop()
    b.box(1.5, .95, 1.3, 0, H+.48, -2.75, .05, 'grey'); b.push(T(.755, H+.48, -2.75) @ RY(pi/2)); lid(b, .6, .75, .04, ((1, .2), (1, -.2)), -1); b.pop(); mk51(b, 0, H+.96, -2.75); return t


def lockers_(p, x, v, z, R, n, a0, a1):
    """Ready lockers round a tub, each with its two lids and their dogs."""
    for i in range(n):
        a = a0+(i+.5)*(a1-a0)/n
        with p.at(T(x+(R-.33)*math.sin(a), v+.02, z-(R-.33)*math.cos(a)) @ RY(-a)): p.box(.72, .72, .3, 0, .4, 0, .02, 'grey'); [p.cube(.32, .6, .02, q*.17, .4, .155, 'grey') for q in (-1, 1)]; [p.cube(.05, .035, .03, q*.17, e, .17, 'dark') for q in (-1, 1) for e in (.24, .56)]


def turret12f(b, g):
    """The large cruisers' 12-inch/50 triple, Mk 8, with the floats stowed on its roof and the bolts along its plates."""
    t = bb.turret12(b, g); H = 2.72; W = table([(-6.9, 3.62), (-6.2, 3.78), (0, 4.57), (4.9, 3.56)]); n = math.atan2(4.9-2.86, H-.11)
    for q in (-1, 1):
        for k in range(14): z = lerp(1.9, -6.6, k/13); b.push(T(q*(W(z)-.17), H+.002, z) @ RX(-pi/2)); stud(b, 0, 0, 0, .024, .018); b.pop()
        for x in (q*1.12, q*3.4):
            with b.at(T(x, (H+.01)/2, 3.88) @ RX(-n)): strap(b, .22, 2.9, 0, 0, 0, .022); [stud(b, e*.07, lerp(-1.35, 1.35, k/10), .022, .018, .014) for k in range(11) for e in (-1, 1)]
        for z in (.9, -2.4, -4.5):
            with b.at(T(q*(W(z)+.02), 1.4, z) @ RY(q*pi/2)): [stud(b, e*.055, lerp(-1.0, 1.1, k/7), 0, .018, .014) for k in range(8) for e in (-1, 1)]
        for z in (.55, -3.15, -4.95): b.push(T(q*(1.9 if z > -4 else 2.2), H+.06, z)); us.raft_flat(b, 0, .2, 0, 1.25, 2.1 if z < 0 else 1.7, .15); b.pop() if True else None
    b.push(T(0, H+.06, -1.4)); us.raft_flat(b, 0, .2, 0, 1.3, 2.4, .15); b.pop(); return t


def _house45(b):
    H = 2.99; K = 1; W = table([(-9.9, 4.55), (-8.8, 4.9), (0, 6.2), (5.55, 4.86)]); n = math.atan2(5.55-3.62, H-.05-.06)
    for q in (-1, 1):
        for x in (q*1.55, q*4.62):                                                    # the straps down her face between her guns, and at its edges
            y, z = (H+.01)/2, (5.55+3.62)/2; x = x if abs(x) < 3 else q*(W(z)-.24)
            with b.at(T(x, y, z) @ RX(-n)): strap(b, .26, 3.2, 0, 0, 0, .025); [stud(b, e*.08, lerp(-1.5, 1.5, k/11), .025, .02, .016) for k in range(12) for e in (-1, 1)]
        for k in range(17): z = lerp(2.4, -8.6, k/16); b.push(T(q*(W(z)-.2), H+.002, z) @ RX(-pi/2)); stud(b, 0, 0, 0, .026, .02); b.pop()
        for z in (1.1, -2.9, -5.9):
            with b.at(T(q*(W(z)+.024), 1.5, z) @ RY(q*(pi/2))): [stud(b, e*.06, lerp(-1.1, 1.2, k/8), 0, .02, .016) for k in range(9) for e in (-1, 1)]
        with b.at(T(q*(W(-4.6)), 1.62, -4.95) @ RY(q*(pi/2-.12))): lid(b, .7, .9, .06, ((1, .25), (1, -.25)), -1, 8)
        b.tube(bend([(q*(W(-6.2)+.05), .7, -6.2), (q*(W(-6.2)+.05), 1.9, -6.2), (q*(W(-5.7)+.05), 2.1, -5.7), (q*(W(-5.4)+.05), 2.1, -5.4)], .15, 3), .035, 6, 'grey')
    for k in range(20): x = lerp(-4.6, 4.6, k/19); b.push(T(x, H+.002, 2.42) @ RX(-pi/2)); stud(b, 0, 0, 0, .026, .02); b.pop()


def _dirs(b, g): mk37f(b, 0, 0, 0, 4, 1); mk38f(b, -5.5, 0, 0); return 0, 0


KINDS = {'t305m8': (turret12f, 3), 't406m6': (turret45, 3), 't406m6q': (turret45q, 3), 's38f': (five38tf, 2), 'bof4': (bofors4f, 4), 'bof2': (bofors2f, 2), 'oer1': (oerlikonf, 1), 'oer2': (oerlikon2f, 2), 's54f': (five54tf, 2), 'dirs': (_dirs, 0), **bb.KINDS, 's38t': (five38tf, 2), 's38tr': (five38tr, 2), 's54t': (five54tf, 2), 'aa4': (bofors4f, 4), 'aa2': (bofors2f, 2), 'aa1': (oerlikonf, 1), 'aa12': (oerlikon2f, 2)}
