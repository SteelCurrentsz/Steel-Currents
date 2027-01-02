"""Steel Currents: Naval Battles. (Remodeled) HMS Iron Duke's upperworks, drawn afresh off the owner's own large pictures (2 Jan 2027): one broad funnel, a boxed bridge on a fluted tower, a closed
foretop, two lattice cranes, her light guns of a second war. A camera was solved for each of the five pictures together and every place and height below was read through them.
Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from usn_cruiser import pole, yard_on
from kriegsmarine import *
from royalnavy import *
from bismarck import footband, knees, shield
from kgv import ladder, both
from rodney import grown
from kgv_up import float_, pulling
from kurfurst_up import eye
import traced as tr
from g3_up import wm, wmir
from traced import glazed, body, flat, post_, plate3, knee, ring2, bundle
S_ = (1, -1)
SD, H2, CTD = 9.42, 7.12, 12.0                         # her shelter deck, the boats' deck abaft it, the deck behind the conning tower
W1, W2, GS = 16.77, 14.1, 19.95                        # the pom-poms' wings, the long wings under them, the small guns' stage
FLO, AP, TFL = 20.6, 23.9, 31.26                       # her bridge, the air look-outs' platform, her foretop
FM, FZ, MM = 17.73, 8.55, -31.0
SEA = None                                             # her decks, lent by ironduke.py
fc = lambda x, z: SEA.fc(x, z)
qd = lambda x, z: SEA.qd(x, z)
S = lambda s, o: [(s*x, z) for x, z in o]
area_ = lambda o: sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(o, o[1:]+o[:1]))
RZ_ = lambda t: Matrix.Rotation(t, 4, 'Z')
def deck_(p, o, y, mat='deck', th=.09): deck_plate(p, o if area_(o) > 0 else o[::-1], y, th, mat)
def arc(cx, cz, r, a0, a1, n=12, k=1.0): return [(cx+r*math.sin(lerp(a0, a1, i/n)), cz+k*r*math.cos(lerp(a0, a1, i/n))) for i in range(n+1)]
def walls(p, s, o, lo, hi, th=.07): q = S(s, o); p.wall(q if s < 0 else q[::-1], lo, hi, th)
def bulwark(p, o, y0, y1, every=1.15, lip=.045):
    "a plated screen along o: smooth outside, its stays within, a rolled lip on it"
    p.wall(o, lambda x, z: y0, lambda x, z: y1, .05); p.wall(o[::-1], lambda x, z: y0, lambda x, z: y1, .05); p.tube([(x, y1, z) for x, z in o], lip, 6, 'grey'); p.tube([(x, y0+.02, z) for x, z in o], .03, 5, 'grey')
    c = (sum(x for x, _ in o)/len(o), sum(z for _, z in o)/len(o))
    for a, b in zip(o, o[1:]):
        l = math.dist(a, b); k = max(1, round(l/every))
        for i in range(k):
            t = (i+.5)/k; x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); n = Vector(((b[1]-a[1])/l, 0, -(b[0]-a[0])/l)); n = n if n.x*(c[0]-x)+n.z*(c[1]-z) > 0 else -n
            if l > .35: plate3(p, [(x+n.x*.04, y1-.06, z+n.z*.04), (x+n.x*.04, y0+.02, z+n.z*.04), (x+n.x*.34, y0+.02, z+n.z*.34)], .035)
def carley_w(p, x, y, z, yaw, w, h, roll=0.0): float_(p, T(x, y, z) @ RY(yaw) @ RZ_(roll), w, h)
def sl(p, x, y, z, h=.0):                               # the seat of one of the game's own searchlights
    p.lathe([(.78, 0), (.78, .06), (.66, .1), (0, .1)], x, y, z, 'y', 30, 'grey')


# ---- her shelter deck ---------------------------------------------------------------------------------------------------------------------------------------------
HW = [(4.3, 35.2), (11.0, 22.9), (10.9, 20.4), (9.5, 19.2), (9.3, 13.9), (8.9, 13.6)]                                                     # the house under it
DK = [(4.35, 33.5), (5.6, 33.42), (10.45, 22.8), (11.24, 20.4), (12.2, 18.9), (12.72, 17.3), (12.7, 15.9), (12.1, 14.6), (11.1, 13.85), (9.36, 13.7)]
BH = [(9.5, 13.5), (9.45, 10.5), (1.95, -7.55)]                                                                                         # the long house of the boats


def shelter(out, UP6, HA4):
    A = P('Shelter_Deck'); out.append(A); A.crease = 28; lo = lambda x, z: fc(x, z)-.06
    o = both(HW[:-1]+[(8.9, 13.7)]); A.prism(o, lo, SD-.02, 'grey', bottom=False, top=False); footband(A, o, fc); d = both(DK); body(A, [flat([(x*.985, z) for x, z in (d if area_(d) > 0 else d[::-1])], SD-.2), flat(d if area_(d) > 0 else d[::-1], SD-.06)]); deck_plate(A, d, SD, .1, 'lino')
    for s in S_:
        A.tube([(s*x, SD-.05, z) for x, z in DK], .05, 6, 'grey'); rails(A, S(s, DK[1:]), SD, closed=False, every=1.35)
        # the deep lip round the gun under its after end, the round shelf that gun stands on
        r = DK[3:]; A.wall(S(s, r) if s < 0 else S(s, r)[::-1], lambda x, z: SD-.62, lambda x, z: SD-.02, .06); A.wall(S(s, r)[::-1] if s < 0 else S(s, r), lambda x, z: SD-.62, lambda x, z: SD-.02, .06); A.tube([(s*x, SD-.62, z) for x, z in r], .035, 5, 'grey')
        x, z = UP6; A.lathe([(1.75, -.1), (1.75, .1), (1.66, .16), (0, .16)], s*x, fc(x, z), z, 'y', 48, 'grey')
        # the trough of a screen at its fore end, the boards laid against it; long battens along its edge
        q = [(4.3, 35.25), (5.75, 33.35)]; A.beam((s*4.6, SD+.3, 34.2), (s*5.7, SD+.3, 32.6), .9, .1, 'grey') if 0 else None; bulwark(A, S(s, [(4.4, 33.48), (5.62, 33.4), (6.9, 31.0)]), SD, SD+1.0, 1.1)
        for k, (y, t0, t1) in enumerate(((SD+.16, .18, .82), (SD-.62, .16, .6))): a, b = [(lerp(5.7, 10.55, t), lerp(33.45, 22.85, t)) for t in (t0, t1)]; A.tube([(s*(a[0]+.12), y, a[1]), (s*(b[0]+.12), y, b[1])], .075, 9, 'grey'); [A.beam((s*(lerp(a[0], b[0], e)-.1), y-.1, lerp(a[1], b[1], e)), (s*(lerp(a[0], b[0], e)+.13), y-.1, lerp(a[1], b[1], e)), .08, .06, 'grey') for e in (.08, .36, .64, .92)]
        a, b = HW[0], HW[1]
        for t, y, r_ in ((.1, 8.55, .15), (.62, 8.75, .17), (.7, 8.8, .17), (.5, 7.9, .24), (.66, 7.75, .2)):
            M = wmir(s, wm(a, b, t, y, .02)); A.push(M); A.port(0, 0, 0, 'z+', r_); A.pop()
        for t, h in ((.25, 1.6), (.88, 1.6)):
            with A.at(wmir(s, wm(a, b, t, 0, .0))): A.door(0, fc(0, lerp(a[1], b[1], t))+.12, 0, 'z+', .72, h)
        with A.at(wmir(s, wm(a, b, .78, 8.45, .0))): [A.lathe([(0, 0), (.085, .02), (.085, .09), (0, .12)], (i % 2-.5)*.19, .2*(i//2)-.2, 0, 'z', 12, 'brass') for i in range(6)]
        with A.at(wmir(s, wm(a, b, .36, 7.95, .0))): A.cyl(.3, 1.0, 0, 0, .36, 'x', 22, .02, 'canvas'); [A.cyl(.4, .05, e*.55, 0, .36, 'x', 24, .01, 'grey') for e in S_]; [A.beam((e*.62, -.7, .36), (e*.62, .1, .36), .06, .1, 'grey') for e in S_]
        eye(A, s*11.05, 8.55, 21.7, s*pi/2, .15)
        # lockers, mushroom vents, the small gun on its tripod that faces her side
        for x, z, w, l, h in ((6.0, 29.9, 1.0, .9, .85), (4.0, 31.8, .8, 1.9, .6), (5.1, 27.6, .7, 1.7, .5)): A.box(w, h, l, s*x, SD+h/2, z, .035, 'grey'); A.box(w+.07, .05, l+.07, s*x, SD+h, z, .015, 'grey')
        for x, z, r_, h in ((6.3, 31.4, .22, .7), (8.4, 24.9, .26, .6), (7.5, 27.4, .22, .7), (9.4, 21.9, .3, .55), (8.5, 23.0, .2, .6), (10.9, 18.2, .22, .55), (11.3, 16.9, .2, .5)): mushroom(A, s*x, SD, z, r_, h)
        light3(A, s*6.9, SD, 25.0, s*1.3); A.box(.18, 1.15, 1.2, s*7.55, SD+.6, 23.3, .03, 'grey'); ready_box(A, s*10.6, SD, 16.0, 1.1, .8, .5, s*pi/2); ready_box(A, s*7.2, SD, 20.9, 1.1, .8, .5, 0); cable_drum(A, s*11.0, SD, 14.9, s*.5, .42, .7)
        A.stairs((s*8.1, H2, 12.2), (s*8.1, SD, 14.5), .68)
        # where her side is set in abaft the last casemate: a plain screen with a row of small lights
        q = [(11.9, 14.15), (10.9, 11.2), (9.5, 10.4)]
    # ---- the long low house that carries her boats, drawn in to a point aft
    B = P('Boat_Deck'); out.append(B); B.crease = 28; o = both(BH); B.prism(o, lambda x, z: qd(x, z)-.06, H2-.08, 'grey', bottom=False, top=False); footband(B, o, qd); deck_plate(B, both([(x+.07, z) for x, z in BH[:-1]]+[(2.0, -7.62)]), H2, .09, 'wood')
    a, b = BH[1], BH[2]; w = lambda s, t, y, f=.0: wmir(s, wm(a, b, t, y, f))
    for s in S_:
        rails(B, S(s, [(9.45, 13.4), (9.45, 10.5), (8.9, 9.2)]), H2, closed=False, every=.9)
        for t, r_ in ((.03, .24), (.16, .15), (.3, .24), (.55, .15), (.72, .15)): B.push(w(s, t, 5.95 if r_ > .2 else 6.25, .02)); B.port(0, 0, 0, 'z+', r_); B.pop()
        for t0, t1 in ((.36, .43), (.66, .72)):                                                                 # two barred lattices; the rack of spare planks between them
            with B.at(w(s, (t0+t1)/2, 5.75, .03)): B.box(1.35, 1.25, .05, 0, 0, 0, .02, 'wood'); B.cube(1.1, 1.0, .04, 0, 0, .02, 'dark'); [B.beam((-.55, e, .05), (.55, e, .05), .03, .02, 'rail') for e in [lerp(-.45, .45, i/8) for i in range(9)]]; [B.beam((e, -.5, .05), (e, .5, .05), .03, .02, 'rail') for e in [lerp(-.5, .5, i/9) for i in range(10)]]
        with B.at(w(s, .545, 5.7, .04)): [B.beam((e, -.62, .06), (e, .62, .06), .09, .05, 'wood') for e in [lerp(-2.1, 2.1, i/13) for i in range(14)]]; [B.beam((-2.4, v, .1), (2.4, v, .1), .05, .07, 'wood') for v in (-.66, .66)]
        with B.at(w(s, .07, 0, .0)): pass
        x0, z0 = 9.75, 10.3; B.stairs((s*9.75, qd(9.7, 8.0), 7.9), (s*9.75, H2, 10.35), .6)
        # the after pair of her 4-inch on a low round bed, the davit abaft it
        x, z = HA4; B.lathe([(1.75, -.02), (1.75, .05), (0, .05)], s*x, H2, z, 'y', 48, 'grey'); ready_box(B, s*6.6, H2, 12.3, 1.2, .85, .5, 0); B.box(1.0, 1.1, .5, s*7.0, H2+.55, 13.2, .03, 'grey')
        for zz in (7.0, 3.2, -.6): B.tube([(s*(lerp(a[0], b[0], (a[1]-zz)/(a[1]-b[1]))-.06), H2-.02, zz), (s*(lerp(a[0], b[0], (a[1]-zz)/(a[1]-b[1]))+.1), H2+.9, zz), (s*(lerp(a[0], b[0], (a[1]-zz)/(a[1]-b[1]))+.3), H2+1.35, zz), (s*(lerp(a[0], b[0], (a[1]-zz)/(a[1]-b[1]))+.62), H2+1.5, zz)], .075, 9, 'grey') if zz != 3.2 else None
    for x, z, w_, h, l in ((0, -6.2, 1.5, .7, 1.2), (1.1, -4.8, .8, .9, .7), (-1.1, -4.8, .8, .9, .7), (0, 2.0, 2.2, 1.1, 1.8)): B.box(w_, h, l, x, H2+h/2, z, .035, 'grey'); B.box(w_+.08, .06, l+.08, x, H2+h, z, .02, 'grey')
    cable_drum(B, -.2, H2, -3.2, 0, .42, .9)


def light3(p, x, y, z, yaw):
    "a three-pounder saluting piece on its open trestle"
    with p.at(T(x, y, z) @ RY(yaw)):
        [p.rod((a*.5, 0, b*.6), (a*.12, .85, b*.1), .035, 6, 'grey') for a in S_ for b in S_]; [p.beam((a*.5, .05, -.6), (a*.5, .05, .6), .07, .05, 'grey') for a in S_]; p.beam((-.5, .05, 0), (.5, .05, 0), .07, .05, 'grey'); p.cyl(.16, .3, 0, .9, 0, 'y', 16, .02, 'grey'); p.box(.3, .28, .9, 0, 1.15, -.15, .04, 'grey'); p.lathe([(.1, .2), (.085, .9), (.06, 1.0), (.045, 2.0), (.055, 2.02), (.055, 2.1), (0, 2.1)], 0, 1.17, 0, 'z', 16, 'grey'); p.rod((.16, 1.1, -.5), (.34, 1.0, -.85), .025, 5, 'dark')


# ---- her conning tower, the cabins abaft it ------------------------------------------------------------------------------------------------------------------------
CT = [(2.05, 27.12), (3.45, 23.85), (3.4, 20.0)]
CB = [(3.5, 23.65), (6.64, 17.05), (6.5, 16.6), (5.6, 16.5), (5.5, 14.6)]


def conning(out):
    C = P('Conning_Tower'); out.append(C); C.crease = 30; c = both(CT); g = lambda k, y, d=0: [(x*k, y, 23.4+(z-23.4)*k) for x, z in c]
    # a low round drum; the armoured box that overhangs it, its lid rolled over at the edge
    n = 56; f = [(3.1*math.sin(t), 23.6+3.35*math.cos(t)) for t in [lerp(-1.95, 1.95, i/40) for i in range(41)]]+[(2.9, 20.0), (-2.9, 20.0)]; C.prism(f if area_(f) > 0 else f[::-1], SD-.05, 11.75, 'grey', bottom=False); C.tube([(x, SD+.12, z) for x, z in f[:41]], .07, 6, 'grey')
    body(C, [g(.9, 11.62), g(1.0, 11.72), g(1.0, 14.02), g(.992, 14.16), g(.972, 14.28), g(.94, 14.35), g(.9, 14.38), g(.5, 14.42)]); C.tube(g(1.003, 13.6), .022, 5, 'grey', closed=True); C.tube(g(1.003, 11.8), .03, 5, 'grey', closed=True)
    for s in S_:
        M = wmir(s, wm(CT[0], CT[1], .52, 10.75, .2)); carley_w(C, *M.translation, math.atan2(M[0][2], M[2][2]), 2.5, 1.25); C.rungs(s*3.44, 12.0, 14.2, 21.2, 'x+' if s > 0 else 'x-', .42, .33, .1)
    # on its roof a light gun on a tall pedestal, a pair of vents
    C.lathe([(.55, 14.38), (.55, 14.5), (.3, 14.62), (.26, 15.1), (.34, 15.2), (.34, 15.3), (0, 15.3)], 0, 0, 23.9, 'y', 30, 'grey'); [mushroom(C, s*1.6, 14.38, 21.6, .18, .5) for s in S_]; C.box(.5, .4, .4, 1.3, 14.58, 23.6, .03, 'grey')
    # the cabins: a long plain wall either side, its coping falling as it goes aft; the lamps' stages abaft
    for s in S_:
        q = [(2.4, 23.6)]+CB+[(2.2, 14.6)]; o = side(q[::-1], s); o = o if area_(o) > 0 else o[::-1]; C.prism(o, SD-.05, CTD, 'grey', bottom=False, top=False); C.prism(o, CTD-.06, CTD, 'deck', bottom=False)
        a, b = CB[0], CB[1]; top = lambda x, z: lerp(13.95, 12.75, max(0, min(1, (23.65-z)/6.6))); w = S(s, [a, b]); [C.wall(k, lambda x, z: CTD-.1, top, .06) for k in (w, w[::-1])]; C.tube([(s*x, top(x, z), z) for x, z in (a, b)], .05, 6, 'grey'); C.beam((s*b[0], SD, b[1]), (s*b[0], 12.75, b[1]), .1, .1, 'grey')
        C.tube([(s*x*1.004, 12.0, z) for x, z in (a, b)], .025, 5, 'grey'); W = lambda t, y, f=.0: wmir(s, wm(a, b, t, y, f))
        for t, y, r_ in ((.34, 10.7, .17), (.46, 10.75, .17), (.9, 11.55, .1), (.95, 11.55, .1)): C.push(W(t, y, .02)); C.port(0, 0, 0, 'z+', r_); C.pop()
        with C.at(W(.64, 0)): C.door(0, SD+.1, 0, 'z+', .74, 1.7)
        with C.at(W(.2, 10.15, .3)): C.lathe([(0, -1.35), (.1, -1.3), (.15, -1.1), (.16, .3), (.1, .5), (.08, 1.25), (0, 1.3)], 0, 0, 0, 'x', 16, 'grey'); [C.beam((e, -.25, -.28), (e, 0, 0), .07, .1, 'grey') for e in (-.8, .3)]; C.box(.3, .5, .2, -.9, .1, -.1, .03, 'grey')
        with C.at(W(.79, 10.6, .02)): C.box(1.5, 1.9, .05, 0, 0, 0, .02, 'grey'); [C.beam((-.68, e, .04), (.68, e, .04), .03, .03, 'grey') for e in (-.55, 0, .55)]
        with C.at(W(.955, 10.55, .0)): [C.lathe([(0, 0), (.085, .02), (.085, .09), (0, .12)], (i % 2-.5)*.19, .2*(i//2)-.2, 0, 'z', 12, 'brass') for i in range(6)]
        for x, z, y in ((6.05, 17.75, 12.72), (5.0, 15.75, 12.62)):                         # the seats of her two searchlights
            C.lathe([(.8, CTD-.05), (.8, y-.12), (.92, y-.06), (.92, y), (0, y)], s*x, 0, z, 'y', 36, 'grey')
        rails(C, S(s, [(6.5, 16.55), (5.6, 16.45), (5.5, 14.65), (2.5, 14.65)]), CTD, closed=False, every=.9)
        C.push(T(s*5.57, 0, 15.5) @ RY(s*pi/2)); C.door(0, SD+.1, 0, 'z+', .72, 1.66); C.box(.34, .26, .04, .9, 11.3, .0, .02, 'white'); C.pop(); eye(C, s*4.4, 10.9, 14.58, pi, .15); C.rungs(s*3.0, SD+.3, CTD+.9, 14.58, 'z-', .42, .33, .11)
        eye(C, s*5.55, 11.2, 14.95, s*pi/2, .14)
        for k in range(6): bundle(C, T(s*(3.9+.32*k), CTD, 20.9-.72*k) @ RY(s*1.1), .55, .13) if k < 4 else None


# ---- her bridge: a round-fronted tower, wing over wing, the boxed wheelhouse out on four webs ------------------------------------------------------------------------------------------
TW = [(1.35, 20.15), (2.05, 19.55), (2.35, 18.5), (2.35, 15.2)]                            # the lower tower
TU = [(1.1, 20.1), (1.75, 19.7), (2.05, 18.7), (1.95, 15.3)]                               # the upper
BR = [(2.3, 23.05), (2.9, 19.2)]
G1 = [(2.35, 19.6), (3.1, 19.1), (3.95, 17.9), (4.35, 16.4), (4.25, 14.9), (3.6, 13.9), (2.2, 13.25), (0, 13.07)]
G2 = [(2.35, 18.46), (3.9, 16.1), (5.1, 14.1), (5.95, 12.9), (6.7, 11.9), (6.95, 10.9), (6.7, 9.8), (6.0, 8.9), (5.1, 8.3), (3.5, 8.24)]
PX, PZ = 5.6, 11.0
def smooth(o, k=6):
    "a run of points drawn round through them"
    q = [o[0]]+list(o)+[o[-1]]; r = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for i in range(k): t = i/k; r.append(tuple(.5*((2*b[j])+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in range(len(o[0]))))
    return r+[tuple(o[-1])]
G1, G2 = smooth(G1, 4), smooth(G2, 4)


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 26
    t = both(TW); post_(B, t, CTD-.05, 17.9, bead=0); u = both(TU); body(B, [flat(u, 17.8), flat(u, 22.9), [(x*1.18, 23.45, 18+(z-18)*1.08) for x, z in u], [(x*1.18, AP-.05, 18+(z-18)*1.08) for x, z in u]]); footband(B, t, CTD)
    L_ = [(0, 20.15)]+TW[:3]
    for s in S_:                                                                  # a few pipes up its round front
        for x, z, q in ((.5, 20.1, .05), (.68, 20.05, .035), (1.5, 20.03, .05), (2.0, 19.62, .035), (2.34, 18.7, .05)): B.tube([(s*x, CTD+.25, z+.03), (s*x, 17.7, z+.03)], q, 8, 'grey')
        for y, z in ((16.0, 17.6), (14.9, 17.7), (13.0, 17.7)): eye(B, s*2.37, y, z, s*pi/2, .17)
        for y, z in ((18.9, 18.2), (18.9, 17.3), (21.4, 17.6)): eye(B, s*2.05, y, z, s*pi/2, .15)
        B.push(T(s*2.36, 0, 16.2) @ RY(s*pi/2)); B.door(0, CTD+.1, 0, 'z+', .7, 1.66); B.pop(); B.push(T(s*2.0, 0, 16.2) @ RY(s*pi/2)); B.door(0, W1+.08, 0, 'z+', .7, 1.66); B.door(0, GS+.08, 0, 'z+', .66, 1.6); B.pop()
        B.box(.5, .8, .1, s*1.96, 21.7, 15.9, .03, 'grey') if 0 else None
    for k in range(7): x = lerp(-1.3, 1.3, k/6); B.beam((x, 18.0, 15.28), (x, 23.3, 15.28), .06, .05, 'grey')
    for z in (16.3, 15.8): [B.box(.14, 4.6, .3, s*2.02, 20.4, z, .03, 'grey') for s in S_]
    # ---- the long wings low down, round a post: plated all about, the pom-poms' director out at the end
    for s in S_:
        d = [(1.6, 18.4)]+G2+[(2.6, 9.4), (2.4, 15.3)]; o = side(d, s); deck_(B, o, W2, 'deck', .1); body(B, [flat([(x*.985, z) for x, z in (o if area_(o) > 0 else o[::-1])], W2-.3), flat(o if area_(o) > 0 else o[::-1], W2-.08)]); bulwark(B, S(s, G2), W2-.3, 15.6, 1.2); rails(B, S(s, [(3.5, 8.24), (2.6, 9.4), (2.4, 12.2)]), W2, closed=False, every=.9)
        B.lathe([(.56, SD-2.25), (.56, SD-2.05), (.4, SD-1.85), (.38, W2-1.0), (.5, W2-.5), (.9, W2-.28), (0, W2-.28)], s*PX, 0, PZ, 'y', 34, 'grey'); [B.tube([(s*(PX+.42), v, PZ-.18), (s*(PX+.54), v, PZ-.18), (s*(PX+.54), v, PZ+.18), (s*(PX+.42), v, PZ+.18)], .016, 4, 'rail') for v in [7.6+.34*i for i in range(18)]]
        # the director's tub: straight behind, round before, a white awning rim, its rangefinder's dark ends out fore and aft
        q = [(.95, -.9), (1.05, .1), (.85, .75), (.35, 1.1), (-.35, 1.1), (-.85, .75), (-1.05, .1), (-.95, -.9)]
        with B.at(T(s*PX, W2, PZ) @ RY(s*.35)):
            e = q if area_(q) > 0 else q[::-1]; B.lathe([(.5, 0), (.42, 1.1), (.7, 1.25), (0, 1.25)], ax='y', seg=28, mat='grey'); body(B, [flat([(x*.9, z*.9) for x, z in e], 1.18), flat(e, 1.3)], top='deck'); B.wall(e, lambda x, z: 1.25, lambda x, z: 2.5, .05); B.wall(e[::-1], lambda x, z: 1.25, lambda x, z: 2.5, .05); B.tube(flat([(x*1.03, z*1.03) for x, z in e], 2.5), .085, 8, 'canvas', closed=True)
            B.cyl(.13, 3.9, 0, 1.95, -.15, 'z', 18, .03, 'dark'); [B.cyl(.18, .36, 0, 1.95, -.15+k*1.85, 'z', 18, .03, 'dark') for k in S_]; [B.box(.3, .34, .05, a, 2.05, b, .02, 'dark') for a, b in ((-.5, 1.05), (.45, 1.05))]; B.box(.5, .8, .5, 0, 1.7, -.3, .05, 'grey'); [B.lathe([(0, 0), (.2, .02), (.2, .06), (0, .08)], k*.55, 1.75, -.35, 'y', 14, 'dark') for k in S_]; B.rod((-.3, 2.1, .3), (.5, 2.55, .6), .03, 5, 'grey')
        m = wmir(s, wm(G2[12], G2[15], .1, 14.85, .1)); B.push(m); B.box(.34, .62, .5, .45*s, .05, .18, .03, 'red' if s > 0 else 'red'); B.box(1.05, .4, .34, -.25*s, -.08, .14, .03, 'red' if s > 0 else 'red'); B.cube(.2, .2, .03, .45*s, .1, .44, 'black'); B.pop()
        for z0, x1, z1 in ((16.9, 3.3, 16.9), (15.0, 4.5, 15.0)): knee(B, (s*2.35, W2-.28, z0), (s*x1, W2-.28, z1), 1.1, .07, True)
        # ---- the pom-poms' wing over it, in one sweep from her tower's cheek round to her after side
        d = [(1.5, 19.9)]+G1+[(0, 15.3)]; o = side(d, s); o = o if area_(o) > 0 else o[::-1]; deck_(B, o, W1, 'deck', .1); body(B, [flat([(x*.95, z) for x, z in o], W1-.42), flat(o, W1-.12), flat(o, W1-.08)]); bulwark(B, S(s, G1[:25]), W1-.2, 17.78, 1.1); rails(B, S(s, [(2.2, 13.25), (.35, 13.08)]), W1, closed=False, every=.8)
        for z0, x1, z1 in ((18.0, 3.6, 18.1), (16.4, 4.2, 16.4), (15.4, 4.2, 15.2)): knee(B, (s*2.3, W1-.4, z0), (s*x1, W1-.34, z1), .95, .07, True)
        [B.lathe([(.14, 0), (.14, .75), (.1, .8), (0, .8)], s*(2.75+.3*i), W1, 18.5-.42*i, 'y', 14, 'grey') for i in range(3)]; B.stairs((s*1.6, W2, 9.9), (s*1.6, W1, 12.9), .6); B.stairs((s*3.1, CTD, 14.3), (s*3.1, W2, 15.9), .55) if 0 else B.rungs(s*2.9, CTD+.2, W2+1.0, 15.3, 'z-', .42, .33, .1)
        # ---- the small guns' stage: a flat deck with a round tongue either side
        d = [(1.2, 20.7), (2.2, 20.5), (3.0, 19.0)]+arc(3.35, 17.6, .98, .6, 2.7, 10)+[(3.1, 16.3), (2.4, 15.8), (1.2, 15.8)]; o = side(d, s); o = o if area_(o) > 0 else o[::-1]; deck_(B, o, GS, 'deck', .09); body(B, [flat([(x*.97, z) for x, z in o], GS-.22), flat(o, GS-.07)]); rails(B, S(s, [d[i] for i in (2, 3, 5, 7, 9, 11, 13, 14)]), GS, closed=False, every=.6)
        knee(B, (s*2.0, GS-.2, 17.6), (s*4.1, GS-.2, 17.6), 1.15, .07, True); knee(B, (s*2.0, GS-.2, 18.6), (s*3.2, GS-.2, 18.9), .8, .07, False); B.rungs(s*2.0, W1+.2, GS+1, 15.28, 'z-', .42, .33, .1); B.stairs((s*3.0, W1, 13.9), (s*2.6, GS, 15.95), .5)
        B.box(.28, .5, .2, s*2.25, 21.3, 17.0, .03, 'grey')
    wheelhouse(B)
    # ---- the air look-outs' platform, closed in breast high, round before and square abaft
    o = both([(.9, 20.6), (1.6, 20.1), (1.95, 19.2), (2.15, 17.6), (2.05, 16.08)]); deck_(B, o, AP, 'deck', .1); body(B, [flat([(x*.9, 18+(z-18)*.9) for x, z in o], AP-.42), flat(o, AP-.12), flat(o, AP-.06)]); bulwark(B, o[::-1][:], AP-.3, 24.96, .9); bulwark(B, [o[0], o[-1]], AP-.3, 24.96, .9); bulwark(B, [(1.95, 16.08), (.55, 16.08)], AP-.3, 24.96, .8); bulwark(B, [(-.55, 16.08), (-1.95, 16.08)], AP-.3, 24.96, .8)
    for s in S_:
        for x, z in ((.5, 20.55), (1.5, 20.1)): knee(B, (s*x*.9, AP-.3, 19.6), (s*x, AP-.3, z), .95, .07, True)
        knee(B, (s*1.9, AP-.3, 17.4), (s*2.15, AP-.3, 17.4), .9, .07, False); B.box(.34, .6, .3, s*1.6, AP+.85, 18.1, .03, 'white'); lookout(B, s*1.5, AP, 19.2, s*.8)
    with B.at(T(0, AP, 19.55) @ RY(.45)):                                            # its rangefinder on a two-legged stand
        B.lathe([(.42, 0), (.42, .08), (.2, .16), (.17, .8), (.3, .9), (0, .9)], ax='y', seg=24, mat='grey'); [B.beam((e*.25, .85, 0), (e*.34, 1.35, 0), .08, .14, 'grey') for e in S_]; B.cyl(.11, 2.7, 0, 1.45, 0, 'x', 18, .02, 'grey'); [B.cyl(.14, .34, e*1.25, 1.45, 0, 'x', 18, .02, 'dark') for e in S_]; B.box(.5, .3, .3, 0, 1.43, -.1, .04, 'grey'); B.lathe([(.07, -.14), (.07, .14), (0, .14)], .2, 1.5, .2, 'z', 12, 'dark')
    B.stairs((-1.1, GS, 13.9), (-1.1, AP, 15.9), .5) if 0 else B.rungs(0, GS+.2, 24.9, 15.2, 'z-', .42, .33, .1)
    B.rod((1.9, 25.05, 17.2), (1.2, 25.35, 16.0), .03, 5, 'white')


def wheelhouse(B):
    o = both(BR); A_ = lambda k, y: [(x*k, y, 21.1+(z-21.1)*k) for x, z in o]; body(B, [A_(.94, FLO-.22), A_(1.0, FLO-.12), A_(1.0, FLO-.02)], top='lino'); SI, HE, TO = 22.0, 22.6, 22.72
    c = (0, 21); th = .08
    glazed(B, [(-2.3, 23.05), (2.3, 23.05)], FLO-.1, SI, HE, TO, .92, c, th=th, mull=.1); B.tube([(-2.32, SI, 23.07), (2.32, SI, 23.07)], .03, 5, 'grey')
    for s in S_:
        a, b = BR; q = [(s*x, z) for x, z in (a, (lerp(a[0], b[0], .8), lerp(a[1], b[1], .8)))]; glazed(B, q, FLO-.1, SI, HE, TO, 1.03, c, th=th, mull=.1); glazed(B, [q[1], (s*b[0], b[1])], FLO-.1, SI, HE, TO, 1.0, c, th=th, blank=(0,)); glazed(B, [(s*b[0], b[1]), (s*1.9, 19.2)], FLO-.1, SI, HE, TO, 1, c, th=th, blank=(0,))
        B.tube([(s*a[0]*1.01, SI, a[1]), (s*b[0]*1.01, SI, b[1])], .03, 5, 'grey'); [B.beam((s*x*1.005, FLO-.15, z), (s*x*1.005, TO, z), .1, .1, 'grey') for x, z in BR]
        # its roof: a ridge across, falling forward to the lights, aft into her tower
        V = [(s*2.36, TO, 23.12), (0, TO, 23.12), (0, 23.4, 22.0), (s*2.42, 23.4, 22.0)]; W_ = [(s*2.42, 23.4, 22.0), (0, 23.4, 22.0), (0, 23.28, 19.5), (s*2.0, 23.28, 19.5)]; plate3(B, V, .06); plate3(B, W_, .06); plate3(B, [(s*2.36, TO, 23.12), (s*2.42, 23.4, 22.0), (s*2.94, TO, 19.2)], .05); plate3(B, [(s*2.42, 23.4, 22.0), (s*2.0, 23.28, 19.5), (s*2.94, TO, 19.2)], .05); plate3(B, [(s*2.0, 23.28, 19.5), (s*2.94, TO, 19.2), (s*1.7, TO, 19.3)], .05)
        # the webs that hold it, curved plates fanned down to the foot of her upper tower
        for x0, x1 in ((.48, .4), (1.5, 1.15)):
            p0, p1, p2 = Vector((s*x0, FLO-.2, 22.95)), Vector((s*x1, FLO-.2, 20.0)), Vector((s*x1, 17.95, 20.15)); n = 9; cv = [p0.lerp(p2, i/n)+Vector((0, .42*math.sin(pi*i/n), -.42*math.sin(pi*i/n))) for i in range(n+1)]
            inn = [p1.lerp(p2, .0)]; plate3(B, [tuple(v) for v in cv]+[(s*x1, FLO-.2, 21.9-.0)], .08) if 0 else None
            for i in range(n): a, b = cv[i], cv[i+1]; w0, w1 = lerp(.34, .62, i/n), lerp(.34, .62, (i+1)/n); d = Vector((0, .5, -.5)); plate3(B, [tuple(a), tuple(b), tuple(b+d*w1*1.3), tuple(a+d*w0*1.3)], .09); B.beam(tuple(a), tuple(b), .2, .045, 'grey')
        B.beam((s*.9, FLO-.3, 22.6), (s*.9, FLO-.3, 20.2), .07, .2, 'grey')
        lookout(B, s*1.6, FLO, 22.2, s*.3); B.box(.5, .95, .45, s*2.1, FLO+.48, 20.4, .03, 'grey')
    B.beam((-2.1, FLO-.3, 21.6), (2.1, FLO-.3, 21.6), .08, .2, 'grey'); B.lathe([(.1, 0), (.16, .08), (.16, .2), (.1, .26)], .85, 21.5, 23.06, 'z', 18, 'dark')
    B.lathe([(.24, 0), (.24, .06), (.15, .12), (.15, .85), (.26, .92), (.26, 1.04), (.16, 1.16), (0, 1.2)], 0, FLO, 22.1, 'y', 22, 'grey'); B.box(1.4, .95, .45, 0, FLO+.48, 21.0, .04, 'grey')


# ---- her foremast: the thick pole, its two struts, the closed top -------------------------------------------------------------------------------------------------------------
def leg(s, y): return (s*(1.19+(28.57-y)*.193), y, 16.49-(28.57-y)*.2)
TP = [(.9, 22.35), (.9, 20.15)]+[(2.5*math.sin(t), 17.75+2.5*math.cos(t)) for t in [lerp(.38, 1.62, i/9) for i in range(10)]]+[(2.64, 17.0), (2.64, 14.76)]


def foremast(out):
    M = P('Foremast'); out.append(M); M.crease = 28; M.tube([(0, CTD-.05, FM), (0, 24.0, FM)], .52, 34, 'grey'); M.tube([(0, 24.0, FM), (0, TFL, FM)], .52, 34, 'dark')
    for s in S_: M.tube([leg(s, H2-.0), leg(s, 24.0)], .42, 28, 'grey'); M.tube([leg(s, 24.0), leg(s, 31.0)], .42, 28, 'dark'); a = leg(s, H2); M.lathe([(.72, 0), (.72, .1), (.48, .26), (0, .26)], a[0], H2, a[2], 'y', 26, 'grey')
    ladder(M, lambda v: (0, FM), AP+.1, 27.9, .52, 1)
    # the two huts under her top: the lower plain, the upper with a row of lights low down
    def hut(w, z0, z1, y0, y1): o = [(w, z0), (w, z1), (-w, z1), (-w, z0)]; M.prism(o if area_(o) > 0 else o[::-1], y0, y1, 'dark'); [M.tube(flat([(x*1.005, z) for x, z in o], v), .03, 5, 'dark', closed=True) for v in (y0+.02, y1-.02)]; return o
    hut(1.17, 20.04, 16.97, 27.86, 29.12); body(M, [flat([(1.17, 20.0), (1.17, 17.0), (-1.17, 17.0), (-1.17, 20.0)], 29.0), flat([(1.42, 20.45), (1.42, 17.2), (-1.42, 17.2), (-1.42, 20.45)], 29.25)], 'dark'); c = (0, 18.8)
    for a, b in (((-1.42, 20.47), (1.42, 20.47)), ((1.42, 20.47), (1.42, 17.2)), ((-1.42, 20.47), (-1.42, 17.2)), ((-1.42, 17.2), (1.42, 17.2))): glazed(M, [a, b], 29.15, 29.3, 30.0, 31.15, .58, c, th=.07, mull=.07, mat='dark')
    plate3(M, [(0, 27.86, 17.0), (0, 27.86, 15.3), (0, 25.9, 17.15)], .1, 'dark')
    clock(M, 0, 28.09, 20.66, 0, .93)
    # the railed stage abaft them
    o = [(.95, 17.0), (1.3, 15.4), (1.1, 13.8), (-1.1, 13.8), (-1.3, 15.4), (-.95, 17.0)]; deck_(M, o, 27.97, 'deck', .09); rails(M, o[::-1] if 0 else o, 27.97, closed=False, every=.7); [knee(M, (s*.5, 27.88, 16.6), (s*1.0, 27.88, 14.2), 1.0, .07, False) for s in S_]; M.rungs(-.55, 28.1, 31.0, 15.95, 'z-', .4, .32, .1); lookout(M, .7, 27.97, 14.4, pi-.4); M.lathe([(.12, 0), (.12, .6), (0, .66)], -.9, 27.97, 14.5, 'y', 12, 'white')
    # ---- the star its floor stands on: long flat points ahead, astern and out abeam, deep webs under them
    y = 31.2; pts = [(.16, 25.3), (2.35, 22.3), (2.5, 20.2), (4.5, 17.35), (4.5, 16.85), (2.9, 15.2), (2.1, 12.7), (.2, 11.9)]; full = both(pts); deck_(M, full, y, 'dark', .09)
    for x, z, dp in ((0, 25.2, 1.0), (0, 12.0, 1.1), (4.45, 17.1, 1.15), (-4.45, 17.1, 1.15), (2.3, 22.2, .9), (-2.3, 22.2, .9), (2.05, 12.8, .9), (-2.05, 12.8, .9)):
        d = Vector((x, 0, z-FM)); l = d.length; d /= l; plate3(M, [(d.x*.45, y-.08, FM+d.z*.45), (x, y-.08, z), (x, y-.18, z), (d.x*.45, y-dp, FM+d.z*.45)], .08, 'dark')
    for s in S_:
        M.rod((s*4.3, y+.02, 17.1), (s*10.0, 31.09, 16.74), .075, 8, 'grey'); M.tube([(s*lerp(4.5, 10, i/12), y-.08-.42*abs(math.sin(pi*i/6)), lerp(17.1, 16.74, i/12)) for i in range(13)], .016, 4, 'rail'); M.lathe([(.13, 0), (.15, .1), (.15, .42), (.1, .5), (0, .52)], s*9.9, 31.15, 16.75, 'y', 16, 'white'); M.lathe([(.04, 0), (.04, .3), (.1, .34), (.1, .5), (0, .52)], s*8.2, 31.16, 16.85, 'y', 12, 'grey'); M.rod((s*8.0, 31.6, 16.85), (s*8.45, 31.6, 16.85), .03, 5, 'grey')
        M.rod((s*9.5, 31.15, 16.8), (s*.25, 37.6, 14.3), .014, 4, 'rail'); M.rod((s*4.3, y-.1, 17.1), (s*1.5, 28.6, 18.6), .035, 6, 'grey'); M.rod((s*2.0, y-.1, 21.4), (s*1.2, 29.15, 20.4), .035, 6, 'grey')
        M.rod((s*.5, y, 22.0), (s*.06, y+.05, 25.37), .04, 6, 'grey')
    M.lathe([(.12, 0), (.14, .08), (.14, .4), (0, .46)], 0, y, 25.3, 'y', 16, 'white'); M.rod((0, y+.25, 12.1), (0, y+.3, 11.3), .04, 6, 'grey'); M.lathe([(.12, 0), (.14, .08), (.14, .4), (0, .46)], 0, y+.1, 12.0, 'y', 16, 'white')
    # ---- the top itself: a long box ahead, a round house about the pole, a square one abaft, one row of lights right round
    o = both(TP); SI, HE, RF = 32.54, 33.19, 33.5; c = (0, 17.6); body(M, [flat([(x*.97, 18+(z-18)*.985) for x, z in o], TFL-.06), flat([(x*.97, 18+(z-18)*.985) for x, z in o], TFL+.02), flat([(x*.975, 18+(z-18)*.988) for x, z in o], SI-.1), flat(o, SI-.02)], top='lino')
    for s in S_:
        q = S(s, TP); glazed(M, q[:2], SI-.06, SI, HE, RF, .72, (0, 21), th=.07, mull=.09); glazed(M, [q[1], q[2]], SI-.06, SI, HE, RF, .6, c, th=.07, blank=(0,)) if math.dist(q[1], q[2]) > .25 else None
        r = q[2:12]; glazed(M, [r[0], r[2], r[4], r[6], r[8], r[9]], SI-.06, SI, HE, RF, .9, c, th=.07, mull=.09); glazed(M, q[11:], SI-.06, SI, HE, RF, .74, c, th=.07, mull=.09); M.beam((s*2.64, TFL, 17.0), (s*2.64, RF, 17.0), .12, .3, 'grey')
    glazed(M, [q[0], (-q[0][0], q[0][1])], SI-.06, SI, HE, RF, 2, c, th=.07, mull=.1); glazed(M, [(2.64, 14.76), (-2.64, 14.76)], SI-.06, SI, HE, RF, .88, c, th=.07, mull=.09)
    for y_, r_ in ((SI-.03, .045), (TFL+.03, .025), (HE+.06, .02)): M.tube(flat([(x*1.006, z) for x, z in o], y_), r_, 5, 'grey', closed=True)
    body(M, [flat([(x*1.02, 18+(z-18)*1.008) for x, z in o], RF-.06), flat([(x*1.02, 18+(z-18)*1.008) for x, z in o], RF), flat([(x*.96, 18+(z-18)*.985) for x, z in o], RF+.05)])
    director(M, RF)
    # ---- her topmast abaft it, two yards, the pole above
    zt = 14.42; M.box(.5, .3, 1.6, 0, 28.3, 15.4, .05, 'grey') if 0 else None; pole(M, (0, 27.32, zt), (0, 42.6, zt-.15), table([(27, .3), (35, .25), (42.6, .18)])); pole(M, (0, 39.4, zt+.24), (0, 50.4, zt-.05), table([(39, .13), (50.4, .08)])); pole(M, (0, 50.3, zt-.05), (0, 53.75, zt-.1), table([(50, .05), (53.8, .03)]))
    [M.box(.5, .24, .75, 0, v, zt+.05, .05, 'grey') for v in (39.6, 42.4)]; yard_on(M, 40.92, zt+.3, 5.83, .09); yard_on(M, 48.0, zt+.12, 3.75, .07); ladder(M, lambda v: (0, zt), 33.6, 39.2, .24, 1); M.lathe([(.1, 0), (.12, .06), (0, .14)], 0, 53.75, zt-.1, 'y', 12, 'grey')
    M.box(.9, .05, .9, 0, 42.75, zt-.1, .02, 'grey'); M.lathe([(.1, 0), (.1, .25), (0, .3)], 0, 50.4, zt-.05, 'y', 12, 'white')


def clock(M, x, y, z, yaw, r):
    "a range clock: a deep white ring with its figures, an open middle, two hands"
    with M.at(T(x, y, z) @ RY(yaw)):
        M.lathe([(r*.52, 0), (r, 0), (r+.03, .04), (r+.03, .12), (r, .16), (r*.52, .16), (r*.5, .12), (r*.5, .04), (r*.52, 0)], ax='z', seg=44, mat='white'); [M.rod((0, 0, .06), (r*.56*math.cos(t), r*.56*math.sin(t), .06), .025, 5, 'grey') for t in (.5, 2.6, 4.7)]; M.cyl(.1, .2, 0, 0, .08, 'z', 16, .01, 'grey')
        for i in range(12): t = 2*pi*i/12; a, b = math.sin(t), math.cos(t); M.beam((a*r*.68, b*r*.68, .17), (a*r*.88, b*r*.88, .17), .07, .02, 'black')
        M.beam((0, -.1, .2), (.3*r, .5*r, .2), .06, .02, 'black'); M.beam((0, .1, .22), (-.1*r, -.62*r, .22), .045, .02, 'black'); [M.rod((e*.5, .2, 0), (e*.4, .3, -.45), .03, 5, 'grey') for e in S_]


def director(M, y0):
    "her 13.5-inch director: a fixed drum, a deep cab with a round-browed hood before it, two curved slits, a box on its quarter, its periscopes in a row on the roof"
    z = 17.5; M.lathe([(1.5, y0), (1.5, y0+.08), (1.4, y0+.12), (1.4, y0+.66), (1.46, y0+.68), (0, y0+.68)], 0, 0, z, 'y', 52, 'grey'); yb = 34.14
    bk = [(1.6*math.sin(t), 17.3+1.45*math.cos(t)) for t in [lerp(pi/2, 3*pi/2, i/14) for i in range(15)]]; o = [(-1.5, 18.35), (1.5, 18.35)]+bk; o = o if area_(o) > 0 else o[::-1]
    g = lambda k, y: [(x*k, y, 17.3+(q-17.3)*k) for x, q in o]; body(M, [g(.97, yb), g(1, yb+.06), g(1, 36.7), g(.97, 36.86), g(.9, 36.95)]); [M.tube(g(1.004, v), .018, 4, 'grey', closed=True) for v in (34.95, 36.5)]
    # the hood before it: sides flat, brow rolled over
    pr = [(18.2, yb+.02), (19.35, yb+.02), (19.52, 34.7), (19.56, 35.25), (19.46, 35.45), (19.2, 35.62), (18.9, 35.72), (18.2, 35.9)]; w = 1.28; V = [(s*w, y, q) for s in (-1, 1) for q, y in pr]; body(M, [[(-w, y, q) for q, y in pr], [(w, y, q) for q, y in pr]]); [M.tube([(s*w, y, q) for q, y in pr], .03, 5, 'grey') for s in S_]
    for s in S_:
        q = [(19.59, 35.08), (19.57, 35.28), (19.46, 35.47), (19.2, 35.64), (18.92, 35.74)]; M.add([(s*.42+e*.13, y+.015, z_+.01) for e in S_ for z_, y in q], [(i, i+1, 5+i+1, 5+i) for i in range(4)], 'black'); M.add([(s*.42+e*.13, y+.015, z_+.01) for e in S_ for z_, y in q], [(5+i, 5+i+1, i+1, i) for i in range(4)], 'black')
        for e in S_: M.tube([(s*.42+e*.16, y+.02, z_+.02) for z_, y in q], .028, 5, 'grey')
        M.rungs(s*1.29, yb+.1, 35.5, 18.85, 'x+' if s > 0 else 'x-', .36, .26, .08); M.box(.06, 1.1, .8, s*1.53, 35.9, 17.7, .02, 'grey'); M.tube([(s*1.62, 35.5, 16.5), (s*1.68, 35.5, 16.5), (s*1.68, 36.3, 16.5), (s*1.62, 36.3, 16.5)], .02, 5, 'grey')
    # the cabin on its after port quarter, a slanted light in it
    body(M, [[(x, y, q) for x, q in ((1.4, 16.95), (2.25, 16.95), (2.25, 15.9), (1.2, 15.9))] for y in (34.25, 35.15)]); M.box(.05, .5, .6, 2.28, 34.72, 16.42, .02, 'glass'); M.tube([(1.3, 35.17, 16.98), (2.28, 35.17, 16.98), (2.28, 35.17, 15.88)], .035, 5, 'grey')
    # the sights over the hood, the periscopes' boxes on the roof
    for x, y, h in ((-.75, 36.15, .2), (-.3, 36.3, .24), (.2, 36.28, .24), (-.05, 36.05, .2), (.45, 36.05, .2)): M.box(.3, h, .16, x, y, 18.42, .03, 'grey'); M.cube(.2, h*.6, .03, x, y, 18.51, 'dark')
    M.box(.5, .24, .35, -.3, 37.05, 17.7, .03, 'grey'); M.box(.6, .2, .45, .25, 37.05, 17.5, .03, 'grey'); M.cube(.44, .1, .03, .25, 37.07, 17.74, 'dark'); M.rod((-.55, 35.9, 18.6), (-.6, 37.4, 18.75), .03, 5, 'grey'); M.rod((-.85, 36.35, 18.45), (.75, 36.35, 18.45), .022, 4, 'grey'); M.box(.5, .05, .5, .7, 36.98, 16.8, .02, 'grey')
    M.cube(1.4, .04, .02, 0, 36.62, 18.37, 'dark')


# ---- her one funnel ---------------------------------------------------------------------------------------------------------------------------------------------------------
def funnel(out):
    F = P('Funnel'); out.append(F); F.crease = 30; hw, hl, z = 3.1, 4.3, FZ; n = 96; O = [(math.copysign(abs(math.cos(t))**.94, math.cos(t))*hw, math.copysign(abs(math.sin(t))**.94, math.sin(t))*hl) for t in [2*pi*i/n for i in range(n)]]
    C = lambda e, h: [(x*(1+e/hw), h, z+q*(1+e/hl)) for x, q in O]; top = 22.75
    # its plinth, a round skirt, the shell in lapped courses
    body(F, [C(.5, H2-.05), C(.5, 8.55), C(.44, 8.66), C(.12, 8.72)], caps=False); body(F, [C(.12, 8.6), C(.12, 9.3), C(.02, 9.5), C(0, 9.6), C(0, top)], caps=False); [F.tube(C(.01, h), 1, mat='grey', closed=True, sq=(.1, .025)) for h in (11.4, 14.1, 16.4, 20.0)]; F.tube(C(.14, 9.28), .03, 5, 'grey', closed=True); F.tube(C(.46, 8.62), .035, 5, 'grey', closed=True)
    for i in range(0, n, 8): F.beam(C(.002, 9.6)[i], C(.002, top)[i], .05, .018, 'grey')
    F_ = lambda e, h, a=0.0: [(x*(1+e/hw), h, z+q*(1+(e+(a if q > 0 else 0))/hl)) for x, q in O]
    # the cap: a broad flat brim, black with soot; the raised mouth in it under a cage of bars
    
    R = lambda e, h: [(x/hw*(2.3+e), h, 8.47+q/hl*(3.1+e)) for x, q in O]
    tr.body_(F, [C(.01, top-.05), F_(.3, 23.0, .32), F_(.32, 23.08, .34), F_(.28, 23.14, .32), R(.12, 23.72), R(.12, 24.0), R(.07, 24.07), R(-.06, 24.07), R(-.1, 23.95), R(-.12, 19.0)], 'dark'); m = R(-.1, 19.1); F.add(m, [tuple(range(n)), tuple(range(n))[::-1]], 'black'); tr.body_(F, [R(-.11, 23.9), R(-.125, 21.5), R(-.13, 19.05)], 'black') if 0 else None
    F.tube(R(.1, 23.8), .04, 5, 'dark', closed=True); F.tube(F_(.32, 23.06, .34), .04, 6, 'dark', closed=True)
    dome = lambda x, q: 24.05+.72*max(0, 1-(x/2.3)**2-(q/3.1)**2)**.62
    for i in range(0, n, 8): x, q = O[i][0]/hw*2.3, O[i][1]/hl*3.1; F.tube([(x*t, dome(x*t, q*t), 8.47+q*t) for t in [lerp(.08, 1, j/9) for j in range(10)]], .032, 6, 'dark')
    for k in (.36, .7): F.tube([(O[i][0]/hw*2.3*k, dome(O[i][0]/hw*2.3*k, O[i][1]/hl*3.1*k), 8.47+O[i][1]/hl*3.1*k) for i in range(0, n, 2)], .026, 5, 'dark', closed=True)
    F.lathe([(.25, 24.68), (.25, 24.78), (0, 24.8)], 0, 0, 8.47, 'y', 20, 'dark'); F.beam((-1.95, 22.6, 8.47), (1.95, 22.6, 8.47), .1, .3, 'black'); F.beam((0, 22.6, 5.6), (0, 22.6, 11.3), .1, .3, 'black')
    for x, zz, w, h in ((.35, 12.25, .5, 1.15), (-.55, 12.15, .4, .9), (2.75, 7.0, .42, .8), (-2.75, 7.0, .42, .8), (-.4, 4.75, .5, 1.1)): F.box(w, h, .42, x, 23.25+h/2, zz, .03, 'dark'); F.box(w+.06, .05, .48, x, 23.25+h, zz, .015, 'dark'); F.cyl(.1, .3, x, 23.35+h, zz, 'y', 14, .01, 'dark')
    on_ = lambda q, e=0: (hw+e)*math.sqrt(max(0, 1-(q/(hl+e))**2))                              # her half-breadth there
    for s in S_:
        # the three oval floats each side, in a curve round her after body, rungs between them
        for dz in (.9, -1.95, -3.75):
            x = on_(dz); W = math.atan2(x/hw**2, dz/hl**2); carley_w(F, s*(x+.0*math.sin(W)), 12.6, z+dz, s*W, 3.3, 1.75, pi/2)
        for dz in (-.55, -2.95): x = on_(dz, .03); W = math.atan2(x/hw**2, dz/hl**2); F.push(T(s*x, 0, z+dz) @ RY(s*W)); F.rungs(0, 9.9, 14.6, 0, 'z+', .42, .36, .1); F.pop()
        # the lamp's stage: from abreast round to abaft, its deep screen; the railed shelf under its after end
        a = [lerp(.18, -1.45, i/18) for i in range(19)]; E_ = lambda t, e: ((hw+e)*math.cos(t), z+(hl+e)*math.sin(t)); rim = [E_(t, .0) for t in (a[0]+.12,)]+[E_(t, lerp(1.2, 1.75, min(1, i/5)) if i < 15 else lerp(1.75, 1.2, (i-14)/4)) for i, t in enumerate(a)]; inn = [E_(t, -.06) for t in a[::-1]]; o = side(rim+inn, s); o = o if area_(o) > 0 else o[::-1]
        deck_(F, o, 17.8, 'deck', .1); body(F, [[(x*.985, 17.35, zz) for x, zz in o], flat(o, 17.6), flat(o, 17.72)]); bulwark(F, S(s, rim), 17.5, 18.94, 1.0); [knee(F, (s*E_(t, -.05)[0], 17.35, E_(t, -.05)[1]), (s*E_(t, 1.5)[0], 17.42, E_(t, 1.5)[1]), 1.35, .07, True) for t in (.05, -.35, -.75, -1.1)]; sl(F, s*4.1, 17.82, 8.62)
        F.push(T(s*(on_(-.9)+.02), 0, z-.9) @ RY(s*pi/2)); F.rungs(0, 17.9, 20.6, 0, 'z+', .42, .33, .15); F.pop()
        a = [lerp(-.55, -1.2, i/9) for i in range(10)]; rim = [E_(a[0], -.05)]+[E_(t, 1.35) for t in a]+[E_(a[-1], -.05)]; o = side(rim+[E_(t, -.06) for t in a[::-1]], s); o = o if area_(o) > 0 else o[::-1]; deck_(F, o, 15.5, 'deck', .08); rails(F, S(s, rim), 15.5, closed=False, every=.7); [F.tube([(s*x, 15.5+v, zz) for x, zz in rim], .05, 5, 'grey') for v in (.5,)]
        for t in (-.75, -1.05): x, zz = E_(t, .75); F.push(T(s*x, 15.5, zz) @ RY(s*(pi/2-t))); F.box(1.0, .5, .55, 0, .28, 0, .03, 'grey'); F.pop(); knee(F, (s*E_(t, -.05)[0], 15.42, E_(t, -.05)[1]), (s*E_(t, 1.2)[0], 15.42, E_(t, 1.2)[1]), .9, .06, False)
        # steam pipes up her fore side and a long ladder
        for t, h, r in ((1.2, 22.3, .15), (1.05, 21.9, .1), (.72, 22.1, .1), (-1.3, 21.0, .12)): x, zz = E_(t, r+.06); F.tube([(s*x, 8.7, zz), (s*x, h, zz)], r, 14, 'grey'); [F.beam((s*x, v, zz), (s*E_(t, -.02)[0], v, E_(t, -.02)[1]), .1, .08, 'grey') for v in (10.5, 13.0, 16.0, 19.0, 21.4)]
        x, zz = E_(.9, .03); W = math.atan2(x/hw**2, (zz-z)/hl**2); F.push(T(s*x, 0, zz) @ RY(s*W)); F.rungs(0, 9.6, 22.6, 0, 'z+', .42, .36, .13); [F.tube([(e, 9.6, .15), (e, 22.6, .15)], .02, 5, 'rail') for e in (-.21, .21)]; F.pop()
        # the sirens' bracket by the brim: two spars and a stay, a white lamp on it
        x, zz = E_(.95, 0); F.rod((s*x, 22.35, zz), (s*(x+2.3), 22.45, zz+.3), .035, 6, 'white'); F.rod((s*E_(.55, 0)[0], 22.35, E_(.55, 0)[1]), (s*(x+2.3), 22.45, zz+.3), .035, 6, 'white'); F.rod((s*x, 21.5, zz), (s*(x+1.4), 22.4, zz+.2), .03, 5, 'white'); F.lathe([(.09, -.16), (.11, 0), (.07, .16), (0, .2)], s*(x+2.25), 22.1, zz+.3, 'y', 12, 'white')
        F.push(T(s*E_(-.25, .02)[0], 15.9, E_(-.25, .02)[1]) @ RY(s*(pi/2+.25))); F.box(.5, .6, .18, 0, 0, .06, .03, 'grey'); F.pop()
    # the little stage on her face, the siren over it
    o = [(1.5, 12.5), (1.5, 13.75), (-1.5, 13.75), (-1.5, 12.5)]; deck_(F, o, 20.7, 'deck', .08); rails(F, o, 20.7, closed=False, every=.8); [knee(F, (s*1.1, 20.62, 12.55), (s*1.1, 20.62, 13.7), .9, .06, True) for s in S_]; F.beam((-2.0, 22.4, 13.0), (2.0, 22.4, 13.0), .08, .08, 'grey')
    for s in S_: F.lathe([(.1, 0), (.1, .5), (.2, .6), (.2, .95), (.12, 1.05), (0, 1.1)], s*.45, 21.0, 13.2, 'y', 18, 'brass'); F.beam((s*.45, 21.0, 13.2), (s*.45, 21.0, 12.8), .1, .1, 'grey')
    # what stands on her plinth abaft: lockers, a rack of white planks
    F.box(1.0, 1.9, 1.0, 2.2, H2+.95, 2.9, .04, 'grey'); F.box(1.0, 1.9, 1.0, -2.2, H2+.95, 2.9, .04, 'grey'); [F.box(.5, .2, 2.4, s*(3.3+.2*(i % 2)), 8.95+.2*(i//2), 6.5, .03, 'canvas') for s in S_ for i in range(4)]


# ---- her boats, the two cranes that lift them ------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B); B.crease = 30
    for s in S_:
        for (x0, z0, x1, z1, y, w, h) in ((4.75, 9.2, 4.45, 1.5, 8.05, 1.7, .95), (6.55, 8.3, 5.75, .6, 7.75, 1.8, .95), (10.35, 8.3, 6.85, .9, 7.7, 2.0, 1.0), (5.85, .55, 1.75, -7.75, 7.7, 2.1, 1.0)):
            yaw = s*math.atan2(x0-x1, z0-z1); L_ = math.dist((x0, z0), (x1, z1)); cx, cz = s*(x0+x1)/2, (z0+z1)/2; pulling(B, cx, y, cz, yaw, L_, w, h)
            with B.at(T(cx, 0, cz) @ RY(yaw)):
                [B.tube([(e*(w/2+.01), y+h*.98, lerp(-L_*.3, L_*.3, i/6)) for i in range(7)], .05, 5, 'wood') for e in S_]; [(B.box(w*.7, .3, .22, 0, H2+.12, L_*k, .02, 'wood'), [B.beam((e*w*.3, H2+.2, L_*k), (e*w*.42, y+.5, L_*k), .1, .12, 'wood') for e in S_]) for k in (-.28, .28)]
                [B.tube([(e*.3, y+h*.9, L_*-.3), (e*.36, y+h*.92, L_*.32)], .035, 6, 'wood') for e in (-1, .2, 1)]
                if w > 1.9: B.tube([(-w*.5, y+h+.05, L_*.2), (0, y+h+.12, 0), (w*.5, y+h*.6, -L_*.22)], .05, 5, 'white'); B.tube([(w*.5, y+h+.05, L_*.2), (0, y+h+.14, 0), (-w*.5, y+h*.6, -L_*.22)], .05, 5, 'white')
        # the outer pair hang at low quadrant davits along the edge of the house
        for x, z in ((10.0, 6.6), (7.9, 2.1), (5.3, -1.6), (2.55, -6.6)):
            u = Vector((s*.91, 0, .41)).normalized(); b = Vector((s*(x-.15), H2-1.0, z)); B.tube([b, b+Vector((0, 1.0, 0)), b+u*.15+Vector((0, 1.6, 0)), b+u*.05+Vector((0, 2.15, 0)), b-u*.35+Vector((0, 2.35, 0))], .1, 10, 'grey'); B.lathe([(.2, 0), (.2, .12), (0, .12)], *tuple(b), 'y', 14, 'grey')
        crane(B, s)


def crane(B, s):
    "a lattice jib from its heel on a turntable up over her boats, the winch house and its sheer-legs abaft"
    hd, ft = Vector((s*7.7, 26.5, 7.2)), Vector((s*3.55, 9.35, 1.0)); u = (hd-ft).normalized(); e = Vector((0, 1, 0)).cross(u).normalized(); f = u.cross(e).normalized(); L_ = (hd-ft).length
    w = lambda t: lerp(.62, .34, max(0, t-.25)/.75) if t > .25 else lerp(.34, .62, t/.25)
    at = lambda t, a, b: ft+u*(L_*t)+e*(a*w(t))+f*(b*w(t)*.85)
    for a in S_:
        for b in S_: B.tube([at(t, a, b) for t in (0, .25, .6, 1)], .06, 7, 'grey')
    n = 17
    for i in range(n):
        t0, t1 = i/n, (i+1)/n; c = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
        for j in range(4): p, q = c[j], c[(j+1) % 4]; B.beam(tuple(at(t0, *p)), tuple(at(t0, *q)), .05, .05, 'grey'); B.beam(tuple(at(t0, *(p if i % 2 else q))), tuple(at(t1, *(q if i % 2 else p))), .045, .045, 'grey')
    B.push(Matrix.Translation(hd)); B.cyl(.34, .12, 0, .1, 0, 'x', 24, .02, 'grey'); [B.box(.1, .8, .7, k*.3, .05, 0, .03, 'grey') for k in S_]; B.cyl(.07, .9, 0, .1, 0, 'x', 12, .01, 'dark'); B.pop()
    h = hd+Vector((0, -.5, .35)); B.rod(tuple(h), tuple(h-Vector((0, 1.5, 0))), .02, 5, 'rail'); B.lathe([(.05, 0), (.16, -.1), (.16, -.4), (.05, -.5), (0, -.5)], h.x, h.y-1.5, h.z, 'y', 14, 'dark')
    x, z = 2.75, -1.55; B.lathe([(1.25, H2), (1.25, H2+.16), (1.1, H2+.22), (1.1, H2+.5), (1.3, H2+.6), (1.3, H2+.74), (0, H2+.74)], s*x, 0, z, 'y', 44, 'grey'); y = H2+.74
    with B.at(T(s*x, y, z) @ RY(s*.22)):
        B.box(2.0, .12, 3.9, 0, .06, .25, .03, 'grey'); B.box(1.75, 1.65, 1.5, 0, .95, -.95, .04, 'grey'); B.box(.7, 2.3, 1.1, -.5*s, 1.25, -1.0, .04, 'grey'); [B.cube(.03, .5, .6, k*.89, 1.3, -.8, 'dark') for k in S_]; B.cyl(.34, 1.3, 0, .55, .5, 'x', 26, .02, 'dark'); [B.cyl(.5, .08, k*.68, .55, .5, 'x', 26, .02, 'grey') for k in S_]; B.cyl(.26, 1.3, 0, .5, 1.4, 'x', 22, .02, 'dark'); [B.cyl(.4, .07, k*.68, .5, 1.4, 'x', 22, .02, 'grey') for k in S_]
        for k in S_:                                                     # the legs: one pair raked aft, one upright, the sheaves between their heads
            B.beam((k*.85, .1, 1.9), (k*.6, 4.7, -1.5), .16, .2, 'grey'); B.beam((k*.9, .1, -1.6), (k*.6, 4.7, -1.5), .16, .2, 'grey'); B.beam((k*.78, 2.2, .5), (k*.78, 2.2, -1.55), .1, .12, 'grey'); B.beam((k*.78, 2.2, -1.5), (k*.72, 3.4, -.6), .08, .1, 'grey'); B.cyl(.34, .12, k*.34, 4.75, -1.5, 'x', 24, .02, 'grey'); B.box(.1, .7, .9, k*.9, .6, .95, .03, 'grey')
        B.cyl(.07, 1.5, 0, 4.75, -1.5, 'x', 12, .01, 'dark'); B.beam((-.75, 2.25, .5), (.75, 2.25, .5), .1, .12, 'grey'); B.stairs((1.2*s, -.6, -1.9), (1.2*s, .1, -1.2), .4) if 0 else None; p = Matrix.Translation(Vector((0, 0, 0)))
    c, d = math.cos(s*.22), math.sin(s*.22); hs = lambda k: Vector((s*x+k*.34*c-1.5*d, y+4.95, z-k*.34*d-1.5*c))
    for k in S_: [B.rod(tuple(hs(k)+Vector((0, .1*j, 0))), tuple(hd+e*.2*k+Vector((0, .3-.15*j, -.25))), .016, 4, 'rail') for j in (0, 1, 2)]


# ---- her after house, its tower, her mainmast -----------------------------------------------------------------------------------------------------------------------------------------
AU, AL = 11.5, 8.25                                                     # its upper deck, its lower
AF = [(1.0, -29.05), (6.0, -30.0), (3.55, -38.45), (1.6, -37.0)]
LO = [(5.7, -29.95), (8.55, -35.4), (8.9, -39.6), (4.6, -46.3)]
GT = (8.6, -37.45)


def after(out):
    A = P('After_Superstructure'); out.append(A); A.crease = 28; o = both(AF); A.prism(o, lambda x, z: qd(x, z)-.06, AU-.06, 'grey', bottom=False, top=False); deck_(A, o, AU, 'deck', .08); footband(A, o, qd)
    for s in S_:
        # the walls carried up breast high, swept down in the middle of each side; the rubbing strake under the sill
        f = [(0, -28.9), (1.0, -29.05), (6.0, -30.0)]; g = [(6.0, -30.0), (3.55, -38.45)]; hi = lambda x, z: 12.55-(.34 if -35.6 < z < -33.2 else 0)
        for q in (f, [(lerp(6.0, 3.55, t), lerp(-30, -38.45, t)) for t in (0, .36, .4, .63, .67, 1)], [(3.55, -38.45), (1.6, -37.0)]): w = S(s, q); [A.wall(k, lambda x, z: AU-.1, hi, .06) for k in (w, w[::-1])]; A.tube([(x, hi(x, z), z) for x, z in w], .05, 6, 'grey')
        A.tube([(s*x, AU-.04, z+.03) for x, z in f], .05, 6, 'grey'); A.beam((s*6.0, qd(6, -30), -30.0), (s*6.0, 12.5, -30.0), .1, .1, 'grey'); A.beam((s*3.55, AL, -38.45), (s*3.55, 12.5, -38.45), .1, .1, 'grey')
        W = lambda t, y, e=.02: wmir(s, wm(f[1], f[2], t, y, e)); Wf = lambda t, y, e=.02: (T(s*lerp(1, 6, t), y, lerp(-29.05, -30, t)+e) @ RY(s*.19))
        carley_w(A, *Wf(.62, 9.2, .18).translation, s*.19, 3.0, 1.55, s*-.06)
        for t, y, r_ in ((.3, 10.4, .17), (.5, 10.4, .17), (.35, 6.6, .17), (.75, 6.5, .15), (.1, 6.6, .17)): A.push(Wf(t, y)); A.port(0, 0, 0, 'z+', r_); A.pop()
        A.push(Wf(.9, 0, .0)); A.door(0, qd(5, -30)+.08, 0, 'z+', .7, 1.66); A.pop(); A.tube([(s*.55, qd(0, -29), -28.85), (s*.55, 9.0, -28.85), (s*.75, 9.5, -28.88), (s*.75, 12.3, -28.88)], .07, 8, 'grey'); A.beam((s*1.35, qd(0, -29), -29.05), (s*1.35, 12.4, -29.05), .12, .12, 'grey')
        Wg = lambda t, y, e=.02: wmir(s, wm(g[0], g[1], t, y, e))
        for t in (.16, .36, .52): A.push(Wg(t, 10.35)); A.port(0, 0, 0, 'z+', .17); A.pop()
        M = Wg(.76, 10.4, .16); carley_w(A, *M.translation, math.atan2(M[0][2], M[2][2]), 2.9, 1.45); A.push(Wg(.94, 9.9)); A.box(.32, .26, .03, 0, 0, .01, .01, 'white'); A.pop()
        # the lower house: its fore end open to the round tub, a stair at its after end, ventilators and drums on its deck
        d = [(4.0, -31.5)]+LO+[(3.4, -46.9), (2.0, -46.9), (1.8, -37.4)]; o = side(d, s); o = o if area_(o) > 0 else o[::-1]; A.prism(o, lambda x, z: qd(x, z)-.06, AL-.07, 'grey', bottom=False, top=False); deck_(A, o, AL, 'deck', .08); footband(A, side(LO, s), qd) if 0 else None; A.tube([(s*x, AL-.02, z) for x, z in LO], .045, 6, 'grey')
        for (a, b), ts in (((LO[0], LO[1]), ((.35, 6.9, .17), (.6, 7.0, .17), (.8, 7.0, .17), (.5, 5.9, .24))), ((LO[2], LO[3]), ((.42, 7.3, .15), (.5, 5.9, .24)))):
            for t, y, r_ in ts: A.push(wmir(s, wm(a, b, t, y, .02))); A.port(0, 0, 0, 'z+', r_); A.pop()
        with A.at(wmir(s, wm(LO[0], LO[1], .55, 0, .02))): [A.tube([(lerp(-2.6, 2.6, i/10), 7.3-.28*math.sin(pi*i/10)-.2*k, .05) for i in range(11)], .035, 5, 'grey') for k in (0, 1)]
        with A.at(wmir(s, wm(LO[2], LO[3], .18, 0, .0))): A.door(0, qd(8, -41)+.08, 0, 'z+', .74, 1.66)
        a, b = Vector((s*6.6, AL-.0, -44.0)), Vector((s*7.3, qd(7, -44.6), -44.6)); A.push(T(s*7.25, 0, -42.35) @ RY(s*(pi/2+.57))); A.pop(); m = wmir(s, wm(LO[2], LO[3], .72, 0, .12)); A.push(m); A.rungs(0, qd(6, -44)+.1, AL+.9, 0, 'z+', .6, .34, .16); A.pop()
        rails(A, S(s, [(6.3, -43.6), LO[3], (3.4, -46.8)]), AL, closed=False, every=.9)
        bulwark(A, S(s, [(7.25, -41.9), LO[2], (8.75, -38.9)]), AL-.05, AL+.55, 1.0); bulwark(A, S(s, [(8.5, -35.4), (7.1, -32.6), (5.75, -30.0)]), AL-.05, AL+.55, 1.0)
        for x, z, w, l, h in ((6.0, -41.5, .5, 1.5, 1.0), (5.0, -40.2, .9, .9, .8), (4.3, -43.6, .8, .8, .7)): A.box(w, h, l, s*x, AL+h/2, z, .035, 'grey')
        cable_drum(A, s*5.5, AL, -44.6, s*.4, .42, .6); cable_drum(A, s*5.0, AL, -42.4, s*.4, .42, .6); mushroom(A, s*3.6, AL, -45.0, .2, .6)
        # the round tub: a short stalk, a bowl let into the corner of the house
        x, z = GT; A.lathe([(.95, qd(8, -37)-.06), (.95, 6.4), (1.05, 6.55), (1.72, 7.0), (1.78, 7.06), (1.78, 7.18), (0, 7.18)], s*x, 0, z, 'y', 56, 'grey'); q = ring2(1.76, 40, .15, pi-.05, s*x, z) if s > 0 else ring2(1.76, 40, pi+.05, 2*pi-.15, s*x, z); bulwark(A, q, 7.1, 7.95, .9)
        # her dinghy on its chocks, the boom stowed over it
        pulling(A, s*4.95, AL+.3, -35.7, s*.36, 4.6, 1.5, .7); [A.box(1.0, .3, .2, s*(4.95+k*.5), AL+.14, -35.7+k*1.35, .02, 'wood') for k in S_]
        a, b = Vector((s*6.35, 9.25, -29.6)), Vector((s*6.0, 9.05, -41.4)); A.tube([a, a.lerp(b, .5), b], .17, 14, 'grey'); [A.tube([a.lerp(b, t-.012), a.lerp(b, t+.012)], .21, 14, 'grey') for t in (.04, .35, .7, .96)]; A.beam((s*6.0, 9.15, -30.1), (s*6.4, 9.2, -29.7), .2, .3, 'grey'); A.tube([(s*6.02, AL, -40.9), (s*6.02, 8.92, -40.9)], .07, 8, 'grey')
        # on the upper deck: the seats of her quad machine guns, a light gun at each fore corner, a locker, a rail of duckboard
        light3(A, s*4.6, AU, -31.3, s*.5); A.box(.9, .6, .7, s*3.3, AU+.3, -31.6, .03, 'grey'); A.box(.6, .6, .8, s*2.3, AU+.3, -36.0, .03, 'grey'); A.lathe([(.62, 0), (.62, .06), (0, .06)], s*2.9, AU, -34.5, 'y', 24, 'grey')
    tower_(A)


def tower_(A):
    "her after director's tower: a tall drum, a coned hood that turns on it, a long rangefinder through its shoulders"
    z = -36.7; A.lathe([(1.72, AU-.03), (1.72, AU+.12), (1.66, AU+.16), (1.66, 14.05), (0, 14.05)], 0, 0, z, 'y', 60, 'grey'); [A.ring(1.67, .02, 0, v, z, 'y', 52, 4, 'grey') for v in (12.6, 13.4)]
    A.push(T(0, 0, z)); A.door(0, AU+.06, 1.64, 'z+', .66, 1.6); A.pop()
    with A.at(T(0, 14.05, z) @ RY(pi)):
        A.lathe([(1.66, 0), (1.9, .06), (1.95, .12), (1.95, .55), (1.9, .62), (1.42, 1.95), (1.34, 2.05), (1.2, 2.09), (0, 2.13)], ax='y', seg=60, mat='grey'); A.ring(1.955, .02, 0, .5, 0, 'y', 52, 4, 'grey')
        for e in (-.24, .24): A.push(T(e, 1.28, 1.63) @ RX(-.42)); A.box(.3, .8, .06, 0, 0, 0, .03, 'grey'); A.cube(.17, .62, .03, 0, 0, .035, 'black'); A.pop()
        A.loft([[(x, 1.95+v, zz-.35) for zz, v in rrect(-w, -h, w, h, min(w, h)*.45, 5)] for x, w, h in ((-5.3, .2, .16), (-5.2, .27, .22), (-3.0, .27, .22), (-2.6, .42, .34), (2.6, .42, .34), (3.0, .27, .22), (5.2, .27, .22), (5.3, .2, .16))], 'grey')
        for s in S_: A.box(.42, .34, .1, s*4.9, 1.95, -.04, .03, 'grey'); A.box(.3, .22, .05, s*4.9, 1.95, .02, .02, 'glass'); A.rod((s*1.7, .5, .2), (s*3.3, 1.72, -.3), .045, 7, 'grey'); A.rod((s*1.7, .5, -.6), (s*3.3, 1.72, -.4), .045, 7, 'grey'); A.box(.2, .2, .3, s*.5, 2.3, .2, .03, 'grey'); A.box(.3, .12, .5, s*.7, 2.25, -.5, .03, 'grey')
        o = [(1.9, -1.0), (1.6, -2.6), (-1.6, -2.6), (-1.9, -1.0)]; deck_(A, o, .13, 'deck', .08); rails(A, o, .13, closed=False, every=.7); A.rungs(0, .3, 1.9, -1.9, 'z-', .4, .32, .1)
    A.push(T(0, 0, z) @ RY(pi-.9)); [A.lathe([(0, 0), (.085, .02), (.085, .09), (0, .12)], (i % 2-.5)*.19, 12.3+.2*(i//2), 1.66, 'z', 12, 'brass') for i in range(8)]; A.pop()


def mainmast(out):
    M = P('Mainmast'); out.append(M); M.crease = 28; z = MM; pole(M, (0, AU-.05, z), (0, 31.49, z), table([(11, .36), (17, .34), (24, .22), (31.5, .07)])); M.lathe([(.62, 0), (.62, .1), (.42, .24), (0, .24)], 0, AU, z, 'y', 28, 'grey'); ladder(M, lambda v: (0, z), AU+.4, 25.0, .34, 1); yard_on(M, 28.66, z+.15, 3.0, .07); M.lathe([(.1, 0), (.13, .08), (0, .18)], 0, 31.49, z, 'y', 12, 'grey')
    # its stage: a cross of plate girders run out ahead and to either side, a deep screened tub on them, wasp-waisted
    y = 17.45; o = both([(1.35, -28.25), (1.62, -28.8), (1.62, -30.2), (1.05, -31.0), (1.15, -32.0), (1.3, -33.2), (1.05, -34.0), (.6, -34.35)]); o = o if area_(o) > 0 else o[::-1]; deck_(M, o, y, 'deck', .1); body(M, [[(x*.93, y-.5, -31.2+(q-31.2+62.4-31.2)*.95) if 0 else (x*.93, y-.36, -31.2+(q+31.2)*.95) for x, q in o], flat(o, y-.08)]); g = lambda k: [(x*k, -31.2+(q+31.2)*k) for x, q in o]
    V = flat(g(1.0), y-.1)+flat(g(1.07), y+.86)+flat(g(1.0), y+.86)+flat(g(.95), y+.02); n = len(o); F = [f for i in range(n) for j in [(i+1) % n] for f in ((i, j, n+j, n+i), (2*n+j, 2*n+i, 3*n+i, 3*n+j), (n+i, n+j, 2*n+j, 2*n+i))]; M.add(V, [f[::-1] for f in F], 'grey'); M.tube(flat(g(1.05), y+.87), .06, 7, 'grey', closed=True)
    for x, q in ((0, -27.0), (2.5, -30.3), (-2.5, -30.3), (0, -34.6)):
        d = Vector((x, 0, q-z)); l = d.length; d /= l; plate3(M, [(d.x*.3, y-.34, z+d.z*.3), (x, y-.34, q), (x, y-.46, q), (d.x*.3, y-1.45, z+d.z*.3)], .08); [M.push(T(d.x*l*t, y-.62, z+d.z*l*t) @ RY(math.atan2(d.x, d.z)+pi/2)) or M.cyl(.11, .1, 0, 0, 0, 'z', 14, .005, 'dark') or M.pop() for t in (.4, .58, .74)]
    for s in S_: sl(M, s*.98, y+.02, -29.6)
    M.lathe([(.3, 0), (.3, .5), (.2, .6), (.2, .9), (0, .9)], 0, y, -33.1, 'y', 20, 'grey'); clock(M, 0, 17.3, -34.72, pi, .92)
    for s in S_:
        for a, b in (((.2, 27.6, -31.05), (5.4, 12.5, -30.6)), ((.2, 27.6, -31.0), (4.2, 12.4, -35.8)), ((.2, 26.0, -31.0), (1.65, 18.6, -33.4)), ((.2, 26.0, -31.0), (1.7, 18.6, -28.6))): M.rod((s*a[0], a[1], a[2]), (s*b[0], b[1], b[2]), .014, 4, 'rail')


# ---- the platform for an eight-barrelled pom-pom over a turret's roof; it goes round with the turret -------------------------------------------------------------------------------
def turret_top(turret):
    def made(b, g):
        r = turret(b, g); y = 3.12; o = [(1.5, 1.1), (2.65, .1), (2.65, -3.2), (2.1, -4.15), (-2.1, -4.15), (-2.65, -3.2), (-2.65, .1), (-1.5, 1.1)]; o = o if area_(o) > 0 else o[::-1]; b.prism(o, y-.1, y, 'grey'); b.tube(flat(o, y-.05), .05, 5, 'grey', closed=True)
        for s in S_:
            for x, z, h in ((1.45, .95, 1.95), (2.5, .0, 1.95), (2.5, -1.6, 2.1), (2.5, -3.1, 2.2), (1.9, -4.0, 2.3)): b.tube([(s*x, h-.15, z), (s*x, y-.05, z)], .05, 7, 'grey')
            b.beam((s*.3, 2.35, 0), (s*2.5, y-.12, 0), .05, .07, 'grey'); b.beam((s*.3, 2.6, -3.1), (s*2.5, y-.12, -3.1), .05, .07, 'grey')
        b.rail([(x, y-.02, z) for x, z in o+[o[0]]], .95, 2, 1.0); b.box(.9, .7, .5, 1.9, y+.35, -3.6, .03, 'grey'); b.box(.9, .7, .5, -1.9, y+.35, -3.6, .03, 'grey')
        return r
    return made


# ---- what stands on her long upper deck; her stern and its walk -------------------------------------------------------------------------------------------------------------------------
def decks(out, L, ME, QE, stepz):
    D = P('Deck_Gear'); out.append(D); D.crease = 30; from ironduke import bitts_, fairlead_, skylight; g = lambda x, z: qd(x, z)
    edge = lambda z: (ME(z) if z > stepz else QE(z))-.14
    for s in S_:
        rails(D, S(s, [(edge(z), z) for z in [lerp(10.0, -91.6, i/56) for i in range(57)]]), lambda x, z: g(x, z)-.01, closed=False, every=1.9)
        for x, z, l, w in ((8.15, -43.15, 2.0, 1.25), (8.1, -50.85, 2.2, 1.25), (8.5, -6.15, 1.3, 1.1), (5.2, -9.65, 1.0, .9)): skylight(D, s*x, g(x, z), z, w, l)
        for z in (-32.35, -49.3, -8.0, 4.6): bitts_(D, s*(edge(z)-.75), g(edge(z)-.75, z), z, s*math.atan2(edge(z-.5)-edge(z+.5), 1), .85)
        x = edge(-84.2)-.55; bitts_(D, s*x, g(x, -84.2), -84.2, s*math.atan2(edge(-84.8)-edge(-83.6), 1.2), .9)
        for z in (-26.9, -45.7, -43.9, -13.5, -19.5, -38.6, -56.0, -62.5): x = edge(z)-.5; mushroom(D, s*x, g(x, z), z, .2, .62)
        for z in (-28.8, -51.4, -64.0, -74.5): x = edge(z)-.1; fairlead_(D, s*x, g(x, z), z, s*math.atan2(edge(z-.5)-edge(z+.5), 1))
        for x, z, w, h, l in ((6.6, -26.1, 1.5, 1.4, 1.1), (4.9, -25.3, 1.4, .8, 1.5), (6.3, -8.3, .9, .7, .9), (4.15, -53.44, 1.2, .8, 1.1), (5.3, -53.2, 1.1, .5, 1.6), (6.0, -19.5, 1.0, .8, .8), (6.4, -12.0, 1.1, .6, .9)): D.box(w, h, l, s*x, g(x, z)+h/2, z, .04, 'grey'); D.box(w+.08, .06, l+.08, s*x, g(x, z)+h, z, .015, 'grey')
        for x, z in ((2.06, -27.12), (2.5, -78.7), (4.4, -22.2), (5.4, -18.0)): D.lathe([(.28, 0), (.28, .28), (.42, .34), (.44, .62), (.38, .7), (0, .72)], s*x, g(x, z), z, 'y', 24, 'grey')
        for x, z in ((7.35, .9), (8.2, -3.2), (9.15, -7.4), (5.1, -4.6), (9.6, -15), (9.9, -24.0), (7.4, -58.5), (4.8, -74), (9.4, -35.5), (3.6, -80.5)): D.lathe([(.27, -.01), (.27, .022), (.2, .03), (0, .03)], s*x, g(x, z), z, 'y', 22, 'dark')
        for z in (-77.4, -61.5): x = edge(z); D.ring(.36, .085, s*(x+.02), g(x, z)+.62, z, 'x', 24, 8, 'white')
        cable_drum(D, s*3.0, g(3, -56.1), -56.1, .3, .4, .8); cable_drum(D, s*6.2, g(6.2, -49.6), -49.4, s*.9, .48, 1.1); D.lathe([(.5, 0), (.5, .1), (.44, .14), (.44, 1.5), (.5, 1.54), (.5, 1.62), (0, 1.64)], s*5.0, g(5, -52), -52.0, 'y', 22, 'canvas')
        # the life-buoy's cage over her side
        z = -83.9; x = QE(z)+.05; y = g(x, z); W = s*(pi/2-math.atan2(QE(z-.4)-QE(z+.4), .8))
        with D.at(T(s*(x+.25), y-.15, z) @ RY(W)):
            for e in [lerp(-.85, .85, i/5) for i in range(6)]: D.tube([(e, 1.0, -.25), (e, 1.0, .12), (e, -.55, .18), (e, -.75, -.2)], .028, 5, 'white')
            for v, q in ((1.0, .12), (.25, .15), (-.5, .18)): D.rod((-.85, v, q), (.85, v, q), .028, 5, 'white')
            D.beam((-.5, .2, .28), (.5, .2, .28), .2, .08, 'white'); D.beam((0, -.3, .28), (0, .7, .28), .2, .08, 'white'); [D.lathe([(0, -.16), (.13, -.08), (.13, .08), (0, .16)], a, b, .3, 'z', 14, 'red') for a, b in ((-.5, .2), (.5, .2), (0, .72), (0, -.32))]
        # the stern chocks: open horns bent in over the fairway
        z = -88.9; x = QE(z)-.12
        with D.at(T(s*x, g(x, z), z) @ RY(s*math.atan(QE(z+.5)-QE(z-.5)))): D.box(.42, .2, 2.1, 0, .06, 0, .04, 'dark'); [body(D, [[(a, y_, e*c-.16), (a, y_, e*c+.16), (b, y_, e*c+.16), (b, y_, e*c-.16)][::e] for a, b, y_, c in ((-.2, .2, .1, .82), (-.2, .2, .42, .8), (-.19, .19, .62, .66), (-.16, .16, .72, .46), (-.1, .1, .72, .3), (-.02, .02, .7, .29))], 'dark') for e in S_]
    for x in (-1.2, 1.2): skylight(D, x, g(0, -82.3), -82.3, 1.1, 2.3); skylight(D, x, g(0, -87.9), -87.9, 1.1, 2.3)
    D.lathe([(.55, -.02), (.55, .08), (.42, .16), (.34, .5), (.4, .62), (.62, .7), (.62, .9), (.5, .96), (0, .98)], 0, g(0, -69.7), -69.7, 'y', 32, 'dark'); D.box(1.1, .3, 2.6, .6, g(0, -66.8)+.15, -66.9, .04, 'grey'); D.box(1.2, .06, 2.7, .6, g(0, -66.8)+.32, -66.9, .02, 'grey'); D.box(.9, .35, 1.0, -1.3, g(0, -66)+.17, -66.0, .04, 'grey'); D.box(.6, .06, .6, -1.3, g(0, -66)+.37, -66.0, .02, 'dark')
    D.box(1.5, .3, 1.7, 0, g(0, -75.4)+.15, -75.4, .04, 'grey'); [D.rod((a*.7, g(0, -75.4)+.3, -75.4+b*.8), (a*.7, g(0, -75.4)+1.3, -75.4+b*.8), .025, 5, 'rail') for a in S_ for b in S_]; [D.lathe([(.24, 0), (.24, .24), (.36, .3), (.37, .5), (0, .56)], .12, g(0, z), z, 'y', 22, 'grey') for z in (-71.4, -72.3)]
    D.rod((-.95, g(0, -84), -84.1), (-.95, g(0, -84)+1.5, -84.1), .09, 10, 'grey'); [D.box(.5, .1, .24, x, g(0, z)+.05, z, .02, 'dark') for x, z in ((0, -79.3), (1.9, -85.8), (-1.9, -85.8))]
    # the stern anchor's cable and its pipe
    F_ = lambda t: (-.25*t, g(0, lerp(-87.0, -90.6, t))+.1, lerp(-87.0, -90.6, t)); D.cable([F_(i/22) for i in range(23)], .075); D.tube([(.55*math.sin(t)-.3, g(0, -91)+.05, -90.9+.95*math.cos(t)) for t in [2*pi*i/24 for i in range(24)]], .09, 8, 'grey', closed=True); D.lathe([(.3, .03), (0, .03)], -.3, g(0, -91), -91.0, 'y', 20, 'black')
    # her ensign staff raked over the stern on its two legs
    y = g(0, -91.6); D.tube([(0, y-.05, -91.5), (0, 14.31, -92.5)], .095, 10, 'grey'); [D.rod((s*.75, y, -90.3), (0, y+2.5, -91.75), .05, 7, 'grey') for s in S_]; D.lathe([(.12, 0), (.16, .08), (0, .2)], 0, 14.3, -92.5, 'y', 14, 'grey'); D.ring(.15, .05, 0, y+2.5, -91.75, 'y', 16, 6, 'grey'); D.tube([(0, y+2.4, -91.8), (0, y+2.5, -92.2), (0, y+3.2, -92.35), (0, y+3.25, -92.7)], .03, 5, 'grey')


def sternwalk(out, QE, L):
    "the admiral's walk: a planked gallery drawn round her stern, a curved white awning of plate over it, criss-cross wire in its rail"
    W = P('Stern_Walk'); out.append(W); W.crease = 34; h = lambda z: max(.02, QE(max(z, -93.2)))
    O = smooth([(4.45, 3.72, -87.9), (4.75, 3.45, -88.9), (4.35, 3.2, -90.6), (3.35, 3.05, -92.3), (1.8, 2.98, -93.85), (0, 2.96, -94.3)], 6); R = smooth([(4.0, 4.8, -87.55), (4.7, 4.72, -88.4), (4.5, 4.62, -90.5), (3.5, 4.56, -92.3), (1.95, 4.54, -94.0), (0, 4.54, -94.62)], 6)
    n = len(O); ins = [(h(lerp(-87.6, -93.2, (i/(n-1))**.8))-.1 if i < n-1 else 0, lerp(-87.6, -93.1, (i/(n-1))**.8)) for i in range(n)]
    for s in S_:
        m = lambda q: (s*q[0], *q[1:])
        for (A, B_, t, mt) in ((O, [(x, o[1], z) for (x, z), o in zip(ins, O)], .12, 'wood'), (R, [(max(0, x+.1 if x else 0), qd(x, z)-.03, z) for x, z in ins], .07, 'grey')):
            mid = [tuple(lerp(a[j], b[j], .5)+(.1*(mt == 'grey') if j == 1 else 0) for j in range(3)) for a, b in zip(A, B_)]; rows = [A, mid, B_]
            for up_, e, mm in ((1, 0, mt), (-1, -t, 'grey')):
                V = [(s*p[0], p[1]+e, p[2]) for r in rows for p in r]; F = [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(2) for i in range(n-1)]; v = [Vector(V[k]) for k in F[3]]; f = (v[1]-v[0]).cross(v[2]-v[0]).y*up_ > 0; W.add(V, F if f else [q[::-1] for q in F], mm)
            W.tube([(s*p[0], p[1]-t/2, p[2]) for p in A], t*.62, 8, 'grey')
        rl = [(s*(p[0]-.02), p[1]+.98, p[2]) for p in O]; W.tube(rl, .028, 6, 'grey'); W.tube([(a, b-.86, c) for a, b, c in rl], .02, 5, 'grey')
        for i in range(n-1):
            a, b = Vector(rl[i]), Vector(rl[i+1]); k = max(1, round((b-a).length/.42)); d = Vector((0, -.86, 0))
            for j in range(k): p, q = a.lerp(b, j/k), a.lerp(b, (j+1)/k); W.rod(p, q+d, .01, 4, 'grey'); W.rod(p+d, q, .01, 4, 'grey')
            if i % 3 == 0: r = min(range(n), key=lambda k: (R[k][2]-O[i][2])**2+(R[k][0]-O[i][0])**2); W.rod((s*O[i][0], O[i][1], O[i][2]), (s*R[r][0]*.99, R[r][1], R[r][2]+.02), .028, 7, 'grey')
        W.push(T(s*(h(-89.2)+.02), 3.3, -89.2) @ RY(s*(pi/2+.35))); W.door(0, 0, 0, 'z+', .7, 1.6); W.pop()
        for z in (-90.3, -91.3): W.push(T(s*(h(z)+.03), 4.2, z) @ RY(s*(pi/2+.7))); W.port(0, 0, 0, 'z+', .17); W.pop()


def rudder_(K, x):
    "one of her pair of rudders: a blade rounded fore, drawn to a low curved toe"
    row = [(-4.0, -81.05, -86.1), (-5.3, -81.0, -86.15), (-6.3, -80.97, -86.0), (-7.3, -80.96, -85.9), (-7.8, -81.3, -85.75), (-8.2, -82.3, -85.6), (-8.6, -83.3, -85.4), (-8.85, -84.0, -85.15), (-8.95, -84.45, -84.9)]; R = []
    for i, (y, f, a) in enumerate(row):
        t = .36*min(1, (f-a)/4.5); m = 14; R.append([(x+e*t*(math.sin(pi*(k/m)**.55)), y, lerp(f, a, k/m)) for e, K_ in ((1, range(m+1)), (-1, range(m-1, 0, -1))) for k in K_])
    body(K, R, 'hull'); K.lathe([(.36, -4.3), (.36, -3.1)], x, 0, -83.0, 'y', 22, 'hull')


def grey_(kind):
    "a mounting in her own light grey, its blast bags white, as the pictures show them"
    def made(b, g):
        r = kind(b, g)
        for p in (b, g): p.mats[:] = [{'slate': 'grey', 'canvas': 'white'}.get(m, m) for m in p.mats]
        return r
    return made


def foredeck(F):
    "three cables out of boat-shaped pans over their strips to the holders, the capstan among them; a breakwater bowed across before A turret"
    from ironduke import bitts_, skylight; u = lambda x, z, h=0.0: (x, fc(x, z)+h, z)
    for x0, z0, x1, z1 in ((2.45, 86.3, 2.35, 68.6), (-2.15, 86.3, -.9, 67.3), (-3.3, 83.2, -3.5, 67.3)):
        at = lambda t: (lerp(x0, x1, t), lerp(z0, z1, t)); F.cable([u(*at(i/48), .17) for i in range(49)], .125); st = [u(*at(i/20), .022) for i in range(21)]; F.add([(x+.34, y, z) for x, y, z in st]+[(x-.34, y, z) for x, y, z in st[::-1]], [tuple(range(42))[::-1]], 'deck')
        x, y, z = u(x0, z0-.4); a = math.atan2(x1-x0, z1-z0)+pi; F.push(T(x, y, z) @ RY(a)); g = [(.6*math.sin(t)*(1-.25*math.cos(t)), 0, 2.1*math.cos(t)) for t in [2*pi*i/48 for i in range(48)]]; F.tube([(p, .1, r) for p, _, r in g], .12, 9, 'grey', closed=True); F.add([(p, .07, r) for p, _, r in g], [tuple(range(48))], 'grey'); F.add([(p, .07, r) for p, _, r in g], [tuple(range(48))[::-1]], 'grey'); F.lathe([(.3, .06), (.4, .14), (.32, .22), (.22, .12), (0, .1)], 0, 0, .85, 'y', 26, 'dark'); F.pop()
        for t in (.3, .55): x, y, z = u(*at(t)); F.beam((x-.4, y+.42, z), (x+.4, y+.42, z), .09, .2, 'dark'); [F.beam((x+e*.34, y, z), (x+e*.34, y+.42, z), .09, .16, 'dark') for e in S_]
        x, y, z = u(x1, z1); body(F, [flat([(x-.85, z+1.5), (x+.85, z+1.5), (x+.95, z-1.5), (x-.95, z-1.5)], y-.05), flat([(x-.8, z+1.4), (x+.8, z+1.4), (x+.9, z-1.4), (x-.9, z-1.4)], y+.2)]); F.lathe([(.85, .18), (.85, .32), (.66, .4), (.52, .48), (.48, .74), (.62, .86), (.9, .94), (.9, 1.08), (.7, 1.18), (.2, 1.22), (0, 1.22)], x, y, z, 'y', 44, 'grey'); [F.beam((x+.5*math.cos(t), y+.44, z+.5*math.sin(t)), (x+.58*math.cos(t), y+.88, z+.58*math.sin(t)), .08, .08, 'grey') for t in [2*pi*i/6 for i in range(6)]]
        w = 1 if x1 > 0 else -1; xb, zb = x1+w*.1, z1-2.2; F.lathe([(.62, -.02), (.66, .08), (.55, .3), (.38, .42), (0, .46)], *u(xb, zb), 'y', 30, 'grey'); F.cable([(lerp(x, xb, i/6), lerp(y+.6, fc(xb, zb)+.35, i/6), lerp(z-.6, zb+.3, i/6)) for i in range(7)], .125)
    x, y, z = u(.55, 73.1); F.lathe([(1.25, -.02), (1.25, .08), (1.0, .14), (.78, .2), (.58, .36), (.5, .8), (.6, 1.02), (1.0, 1.12), (1.0, 1.34), (.78, 1.46), (.2, 1.5), (0, 1.5)], x, y, z, 'y', 48, 'grey'); [F.beam((x+.52*math.cos(t), y+.34, z+.52*math.sin(t)), (x+.64*math.cos(t), y+1.04, z+.64*math.sin(t)), .09, .09, 'grey') for t in [2*pi*i/8 for i in range(8)]]
    for a, b in ((-.9, 74.2), (-.9, 71.9), (1.7, 71.0), (3.9, 72.0), (-2.2, 70.6)): F.lathe([(.2, 0), (.2, .08), (.13, .14), (.12, .5), (.2, .56), (.2, .66), (0, .7)], *u(a, b), 'y', 18, 'grey')
    bitts_(F, 0, fc(0, 79.25), 79.25, 0, .95); F.box(.9, .4, 1.9, .2, fc(0, 76.2)+.2, 76.2, .05, 'grey'); F.box(1.0, .06, 2.0, .2, fc(0, 76.2)+.42, 76.2, .02, 'grey'); F.box(.8, .7, .8, 4.2, fc(4.2, 70.3)+.35, 70.3, .04, 'grey'); hatch(F, 0, fc(0, 64.2), 64.2, 1.1, 1.5); hatch(F, 2.6, fc(0, 64.0), 64.0, .8, 1.0)
    for s in S_:
        q = smooth([(0, 60.5), (2.3, 60.0), (4.6, 58.7), (6.3, 56.6), (6.95, 55.1)], 6); p = S(s, q); top = lambda x, z: fc(x, z)+lerp(1.0, .62, abs(x)/7); [F.wall(k, lambda x, z: fc(x, z)-.05, top, .07) for k in (p, p[::-1])]; F.tube([(x, top(x, z), z) for x, z in p], .05, 7, 'grey')
        for i in range(2, 24, 3): x, z = q[i]; plate3(F, [(s*x, top(x, z)-.1, z), (s*(x-.35), fc(x, z), z-.6), (s*x, fc(x, z), z)], .06)
