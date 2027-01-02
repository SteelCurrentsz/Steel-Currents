"""Steel Currents: Naval Battles. (Remodeled) HMS Revenge's upperworks, drawn afresh off the owner's own large pictures (2 Jan 2027) of a sister, the Royal Sovereign, as she was late in the war.
A camera was solved for each of the five together and every place and height below was read through them. What was the sister's own is changed to suit the Revenge: her name on the screen before X,
her six 6-inch a side where the sister had landed a pair.
Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from usn_cruiser import pole, yard_on
from kriegsmarine import *
from royalnavy import *
from bismarck import footband, knees, shield
from kgv import ladder, both, slab, X_
from rodney import grown
from kgv_up import float_, motorboat, pulling, picket
from kurfurst_up import eye
import traced as tr
from g3_up import solid_, lip, wm, wmir, _arc
from traced import glazed, body, flat, post_, plate3, knee, ring2, hacs_cab, bundle, cased, drum_, grating, ribbed, gunring, basket, setyard
S_ = (1, -1)
SD, S2, S3, BK, TB, PF = 9.0, 12.5, 11.5, 14.9, 17.5, 16.2          # her shelter deck, the house over it, its lower after part, the blocks under her bridge, the stage by her funnel
FLO, LIP, RF, UB = 21.55, 22.85, 24.3, 24.6                          # her enclosed bridge: its floor, the lip under its lights, its roof; her open bridge
FM, FZ, AM = 14.1, 4.12, -21.5
SEA = None                                                           # her forecastle deck, lent by revenge.py
fc = lambda x, z: SEA.fc(x, z)
qd = lambda x, z: SEA.qd(x, z)
S = lambda s, o: [(s*x, z) for x, z in o]
M2 = lambda o: list(o)+[(-x, z) for x, z in o[::-1]]                  # an outline from its port half, forward end at either end


def plate_(p, o, y, mat='deck', th=.09, edge=True): deck_plate(p, o, y, th, mat)
def wallat(p, s, a, b, t, y, off=0.0): return p.at(wmir(s, wm(a, b, t, y, off)))
def rolls(p, a, b, y, n=4, r=.17, rows=2, ties=3):
    "pale rolled screens lashed in a stack from a to b"
    a, b = Vector((a[0], 0, a[1])), Vector((b[0], 0, b[1])); d = (b-a).normalized(); q = Vector((d.z, 0, -d.x))
    for j in range(rows):
        m = n-j
        for i in range(m):
            e = (i-(m-1)/2)*r*1.9; c = q*e+Vector((0, y+r+j*r*1.66, 0)); k = .1*((i*7+j*3) % 3); p.tube([a+c+d*k, a+c+d*(k+.02), b+c-d*(.2-k)], r, 12, 'canvas')
            for t in (.0, .33, .66): w = [a+c+(b-a)*lerp(.04, .96, t2)+Vector((0, r*math.sin(t*6.28), 0))+q*r*math.cos(t*6.28) for t2 in (0, 1)]; p.tube(w, .035, 4, 'canvas')
    h = rows*r*1.66+r*.5; w = n*r*.95+.03
    for t in [(i+.5)/ties for i in range(ties)]: c = a+(b-a)*t; p.tube([c+q*w+Vector((0, y, 0)), c+q*w+Vector((0, y+r*1.6, 0)), c+q*w*.55+Vector((0, y+h, 0)), c-q*w*.55+Vector((0, y+h, 0)), c-q*w+Vector((0, y+r*1.6, 0)), c-q*w+Vector((0, y, 0))], .035, 5, 'dark')


# ---- her shelter deck and the house under it --------------------------------------------------------------------------------------------------------------------
HF = [(4.2, 33.4), (5.65, 33.1), (7.9, 23.3), (10.7, 16.3), (10.5, 12.6), (9.5, 12.5), (9.5, -12.4), (9.0, -17.4), (6.5, -21.6), (5.6, -25.2), (3.3, -31.75), (1.2, -32.1)]
DK = [(4.2, 33.4), (5.7, 33.12), (7.95, 23.32), (10.78, 16.3), (10.72, 12.5), (12.1, 10.2), (12.92, 7.2), (13.0, 1.5), (13.0, -11.7), (9.56, -12.5), (9.06, -17.4), (6.56, -21.65), (5.66, -25.2), (3.35, -31.8), (1.2, -32.15)]
low = lambda x, z: (fc(x, z) if z > -33 else qd(x, z))-.06


def shelter(out, H4, tub):
    A = P('Shelter_Deck'); out.append(A); A.crease = 28; c = both(HF); A.prism(c, low, SD-.06, 'grey', bottom=False, top=False); footband(A, c, lambda x, z: fc(x, z)); deck_plate(A, both(DK), SD, .1, 'deck')
    bw = DK[1:8]; aft = [(13.0, -6.7), (13.0, -11.7), (9.56, -12.5), (9.06, -17.4)]
    for s in S_:
        # her screen: plated from the barbette to the boat's davits, a gap there, then plated round the after gun
        shield(A, S(s, DK[1:5]), SD-.14, SD+1.42, every=1.3); q = [(11.6, 11.1), (12.1, 10.2), (12.92, 7.2), (13.0, 1.5)]; shield(A, S(s, q), SD-.26, SD+1.42, every=1.3); shield(A, S(s, aft), SD-.26, SD+1.42, every=1.3)
        rails(A, S(s, [(13.0, 1.4), (13.0, -6.6)]), SD, closed=False, every=1.5); rails(A, S(s, DK[10:14]), SD, closed=False, every=1.4)
        for a, b in zip(DK[5:9], DK[6:9]): A.tube([(s*a[0], SD-.16, a[1]), (s*b[0], SD-.16, b[1])], 1, mat='grey', sq=(.08, .22))
        for z in (9.6, 6.9, 3.95, 1.2, -1.6, -4.5, -7.3, -10.2):                            # the pillars under its edge: each a flat stanchion spread at head and foot
            x = 12.78 if z < 8 else 12.1; y0 = fc(x, z); A.tube([(s*x, y0, z), (s*x, SD-.1, z)], 1, mat='grey', sq=(.16, .13)); [plate3(A, [(s*x, v, z-.24), (s*x, v, z+.24), (s*x, v+u*.5, z+.06), (s*x, v+u*.5, z-.06)], .09) for u, v in ((1, y0), (-1, SD-.1))]; A.beam((s*x, SD-.16, z), (s*9.5, SD-.16, z), .08, .16, 'grey')
        w_ = lambda i, t, y, off=0.0: wmir(s, wm(HF[i], HF[i+1], t, y, off))
        for i, t, y in ((1, .1, 8.3), (1, .22, 8.3), (1, .4, 8.25), (1, .55, 8.25), (1, .68, 8.2), (1, .86, 8.2), (2, .1, 8.2), (2, .34, 8.2), (2, .62, 8.2), (2, .85, 8.2), (5, .16, 8.2), (5, .24, 8.2), (5, .46, 8.2), (5, .56, 8.2), (5, .66, 8.2), (5, .86, 8.2), (7, .3, 8.2), (7, .72, 8.2), (8, .5, 8.1), (9, .16, 8.1), (9, .46, 8.1), (9, .82, 8.1)):
            with A.at(w_(i, t, y)): A.port(0, 0, 0, 'z+', .17)
        for i, t in ((1, .32), (5, .34), (5, .76), (9, .62), (9, .94)):
            x, y, z = w_(i, t, 0).translation; A.push(T(x, 0, z) @ RY(math.atan2(w_(i, t, 0)[0][2], w_(i, t, 0)[2][2]))); A.door(0, fc(x, z)+.12, 0, 'z+', .72, 1.62); A.pop()
        for i, t, y in ((5, .2, 8.05), (5, .52, 8.05), (6, .4, 8.1), (7, .12, 8.1)): grating(A, w_(i, t, y, .02), .62, .42)
        rolls(A, [(7.95, 9.0)][0] if 0 else tuple(v for v in (w_(2, .12, 0, .2).translation.x, w_(2, .12, 0, .2).translation.z)), tuple(v for v in (w_(2, .47, 0, .2).translation.x, w_(2, .47, 0, .2).translation.z)), 7.75, 2, .14, 2)
        # a pair of paravanes stowed on her side there, each in two cradles
        for t in (.72, 1.02):
            M = w_(1, min(t, .999), 7.45, .42) if t < 1 else w_(2, .18, 7.45, .42); A.push(M @ RY(0)); A.lathe([(0, -1.35), (.1, -1.3), (.2, -1.0), (.24, -.5), (.24, .5), (.2, 1.0), (.1, 1.4), (0, 1.5)], 0, 0, 0, 'x', 22, 'grey')
            k = -s; A.box(1.0, .05, .5, k*.62, .36, 0, .02, 'grey'); A.box(.06, .36, .34, k*.62, .2, 0, .01, 'grey'); A.box(.9, .05, .5, k*.5, -.34, 0, .02, 'grey'); A.box(.05, .5, .06, -k*1.25, 0, 0, .01, 'grey'); A.box(.05, .06, .5, -k*1.25, 0, 0, .01, 'grey'); [A.ring(.27, .025, e, 0, 0, 'x', 20, 5, 'bronze') for e in (-.4, .45)]; [A.beam((e, -.2, 0), (e, -.3, -.42), .07, .07, 'grey') for e in (-.4, .45)]; A.pop()
        # the stair down through the break in her screen, the cranked rail over it
        A.stairs((s*11.35, fc(11, 14.7), 14.9), (s*11.25, SD, 11.7), .62); A.tube([(s*11.0, SD+1.2, 12.4), (s*11.4, SD+1.25, 12.9), (s*11.8, SD+.9, 13.4), (s*11.85, fc(11.8, 13.4)+.1, 13.4)], .035, 6, 'rail')
        # the booms stowed down her side and along her rail there
        a, b = Vector((s*5.9, fc(5.7, 36.0)+.35, 36.2)), Vector((s*7.95, SD+1.5, 22.0)); A.tube([a, a+(b-a)*.05, a+(b-a)*.95, b], .2, 14, 'wood'); [A.ring(.215, .035, 0, 0, 0, 'z', 18, 6, 'white') if 0 else A.tube([a+(b-a)*(t-.012), a+(b-a)*(t+.012)], .235, 14, 'canvas') for t in (.03, .32, .66, .965)]
        for t in (.3, .62): c = a+(b-a)*t; A.beam(c-Vector((0, .2, 0)), (c.x-s*.3, c.y-.75, c.z), .07, .07, 'grey')
        a, b = Vector((s*8.1, SD+1.42, 22.5)), Vector((s*10.7, SD+1.42, 13.6)); A.tube([a, b], .11, 10, 'wood')
        a, b = Vector((s*5.6, 13.25, 20.9)), Vector((s*10.9, SD+1.55, 13.0)); A.tube([a, b], .15, 12, 'wood'); [A.tube([a+(b-a)*(t-.012), a+(b-a)*(t+.012)], .18, 12, 'canvas') for t in (.03, .5, .97)]
        # lockers, vents, reels about that deck
        for x, z, a in ((6.0, 26.6, .2), (6.9, 23.2, .3), (7.6, 21.0, .3), (10.0, 9.6, 1.57), (11.9, 2.9, 1.57), (10.3, 3.7, 0), (12.1, -9.4, 1.57), (8.9, -13.4, 1.57)): ready_box(A, s*x, SD, z, 1.1, .8, .5, s*a)
        for x, z in ((5.0, 29.0), (6.3, 24.9), (9.2, 15.2), (10.2, .6), (8.1, -18.0), (4.6, -26.8)): mushroom(A, s*x, SD, z, .25, .75)
        for z in (-8.4, -15.4): A.box(1.0, 2.05, 1.5, s*9.3, SD+1.05, z, .04, 'grey'); A.box(1.1, .07, 1.6, s*9.3, SD+2.1, z, .02, 'grey'); [A.cube(.03, 1.7, .03, s*9.81, SD+1.05, z+e, 'grey') for e in (-.37, 0, .37)]
        for x, z, _ in H4: A.lathe([(1.42, -.02), (1.42, .07), (0, .07)], s*x, SD, z, 'y', 44, 'grey'); A.bolts(28, 1.3, s*x, SD+.07, z, r=.02); A.lathe([(1.35, fc(x, z)), (1.35, SD-.1)], s*x, 0, z, 'y', 44, 'grey'); A.lathe([(1.42, fc(x, z)), (1.42, fc(x, z)+.2), (1.35, fc(x, z)+.22)], s*x, 0, z, 'y', 44, 'dark')
        # five floats hung outside her screen, each in its two lashings
        for x, z, r_ in ((12.05, 10.45, .62), (12.99, 6.3, 1.57), (13.03, 3.1, 1.57), (13.03, -10.1, 1.57)):
            M = T(s*x, 9.62, z) @ RY(s*r_); float_(A, M, 2.35, 1.3); A.push(M); [A.tube([(.12*e, .72, .1), (.35*e, .1, .5), (.62*e, -.62, .3)], .03, 5, 'canvas') for e in S_]; A.pop()
        # the round tubs: one before the stair on her forecastle deck, one on the corner abaft her after gun, a tall screen about the winch
        for x, z, y0, h, r in tub: gunring(A, s*x, z, y0 if y0 is not None else fc(x, z), r, h); A.lathe([(.55, 0), (.55, .05), (0, .05)], s*x, (y0 if y0 is not None else fc(x, z)), z, 'y', 24, 'grey')
        A.lathe([(1.28, fc(9.3, -18.3)), (1.28, 8.5), (1.3, 8.5), (0, 8.5)], s*9.35, 0, -18.3, 'y', 44, 'grey'); gunring(A, s*6.7, -20.9, SD, 1.35, 1.9)
        A.stairs((s*7.9, fc(8, -23.0), -23.3), (s*7.0, SD, -20.6 if 0 else -21.2), .7)
        A.box(1.0, 1.0, 1.0, s*5.0, SD+.5, -19.4, .05, 'grey'); tr.cased(A, T(s*4.9, SD, -18.7), .9, 1.9, .9) if 0 else None
    # the low house between the barbette and her conning tower
    for s in S_: hosereel(A, s*3.4, SD, 29.5, s*.4, .32, .5); cable_drum(A, s*5.0, SD, -28.6, s*.4, .42, .7)


def davits(out):
    B = P('Davits'); out.append(B); B.crease = 30
    for s in S_:
        for z in (.85, -6.2):                                                          # the curved arms, from her upper deck up over the boat
            f = qd(13.3, z); q = [(13.42, f+.0), (13.42, SD+.8), (13.34, SD+2.2), (13.0, SD+3.3), (12.4, SD+3.95), (11.75, SD+4.1)]; B.tube([(s*x, y, z) for x, y in tr_cat(q)], .125, 12, 'grey'); B.lathe([(.3, f), (.3, f+.1), (.17, f+.3)], s*13.42, 0, z, 'y', 18, 'grey')
            B.lathe([(.14, SD-.35), (.46, SD-.1), (.46, SD), (.2, SD+.1), (.2, SD+.5), (.13, SD+.55)], s*13.42, 0, z, 'y', 22, 'grey'); [B.rod((s*(11.75+e), SD+4.0, z), (s*(11.75+e), 11.65, z), .02, 5, 'rail') for e in (-.1, .1)]; B.box(.16, .4, .2, s*11.75, SD+3.85, z, .03, 'dark'); B.box(.14, .36, .18, s*11.75, 11.75, z, .03, 'dark'); [B.beam((s*13.42, SD+.3, z), (s*13.42, SD+1.0, z+e*.35), .05, .05, 'grey') for e in S_]
        pulling(B, s*11.6, 9.95, -2.55, 0, 9.5, 2.3, 1.15); B.tube([(s*12.85, 10.45, 2.0), (s*12.85, 10.45, -7.1)], .075, 10, 'wood'); [B.cube(.3, .22, .4, s*12.78, 10.45, z, 'canvas') for z in (-.6, -4.4)]
        for z in (.85, -6.2): B.tube([(s*12.8, 10.4, z), (s*12.0, 9.95, z), (s*11.5, 9.85, z), (s*10.6, 10.4, z)], .03, 5, 'canvas')
def tr_cat(q):
    from kgv_up import catm
    return catm(q, 6)


# ---- the house on it, and the blocks piled on that under her bridge ------------------------------------------------------------------------------------------------------
H2 = [(3.9, 21.75), (6.0, 21.35), (8.55, 13.75), (6.4, 13.6), (6.4, 3.4)]
D2 = [(3.9, 21.75), (6.05, 21.4), (8.6, 13.7), (6.4, 13.6)]
B1 = [(1.7, 19.55), (2.15, 19.2), (2.3, 15.8), (2.3, 14.3)]           # the block with her plotting room
B2 = [(2.3, 14.25), (5.1, 14.15), (5.55, 13.3), (5.55, 11.2), (2.3, 11.2)]           # the one abaft it
B3 = [(.95, 18.35), (1.35, 18.1), (2.9, 15.2), (2.9, 11.6)]           # the small one right under her bridge


def house(out):
    A = P('Bridge_House'); out.append(A); A.crease = 28; c = both(H2); A.prism(c, SD-.02, S3-.02, 'grey', bottom=False, top=False); footband(A, c, SD); f = both(D2); A.prism(f, S3-.05, S2-.06, 'grey', bottom=False, top=False); deck_plate(A, f, S2, .09, 'deck')
    g = [(8.05, 13.6), (8.05, 3.5), (2.0, 3.4), (2.0, 13.6)]
    for s in S_:
        deck_plate(A, side(g, s), S3, .1, 'deck'); w_ = lambda i, t, y, off=0.0: wmir(s, wm(H2[i], H2[i+1], t, y, off)); [A.beam((s*8.0, S3-.14, z), (s*6.4, S3-.14, z), .07, .14, 'grey') for z in (4.4, 6.9, 9.4, 11.9)]; [knee(A, (s*6.42, S3-.1, z), (s*8.0, S3-.1, z), .9, .06, False) for z in (4.4, 9.4)]
        for i, t in ((1, .2), (1, .36), (1, .52), (1, .7), (1, .88)):
            with A.at(w_(i, t, 11.3)): A.port(0, 0, 0, 'z+', .18)
        for t in (.12, .44): A.push(w_(3, t, 0)); A.door(0, SD+.08, 0, 'z+', .72, 1.62); A.pop()
        with A.at(w_(0, .5, 11.0)): A.port(0, 0, 0, 'z+', .17)
        # the rail on it, the light guns there, one in a cone-footed tub at its fore corner
        rails(A, S(s, [(6.0, 20.6), (8.5, 13.75), (6.4, 13.65)]), S2, closed=False, every=1.3); x, z = 4.0, 21.9; A.lathe([(.25, 10.85), (.85, 11.35), (1.5, 11.95), (1.52, 12.05), (0, 12.05)], s*x, 0, z, 'y', 44, 'grey'); gunring(A, s*x, z, 12.05, 1.5, .7); A.lathe([(.5, 0), (.5, .05), (0, .05)], s*6.5, S2, 16.9, 'y', 24, 'grey')
        # the tall boxed screen that stands out at its after corner
        post_(A, side([(8.5, 13.75), (10.55, 13.75), (10.55, 12.25), (8.5, 12.25)], s), SD-.02, 12.95); A.push(T(s*9.5, 0, 13.77)); A.door(0, SD+.08, 0, 'z+', .74, 1.7); A.pop(); A.push(T(s*9.7, 0, 12.23) @ RY(pi)); A.rungs(0, SD+.3, 12.9, 0, 'z+', .42, .33, .11); A.pop()
        # pale screens rolled along the edge of its after part
        for z0, z1 in ((12.0, 11.0), (10.7, 7.4), (7.0, 3.7)): rolls(A, (s*8.05, z0), (s*8.05, z1), S3+.02, 2, .13, 3, 2); [A.beam((s*8.08, S3-.2, z), (s*8.08, S3+.72, z), .06, .1, 'wood') for z in (z0+.14, z1-.14)]
        pulling(A, s*6.75, S3+.28, 8.2, 0, 8.0, 1.95, .95); [A.box(1.5, .3, .2, s*6.75, S3+.16, z, .03, 'wood') for z in (10.4, 6.0)]
        rolls(A, (s*2.85, 18.2+.9), (s*2.85, 15.9), BK, 3, .15, 3) if 0 else None
        # the rolls and lockers on the walks round her conning tower's back
        ready_box(A, s*5.0, S2, 19.2, 1.0, .7, .5, s*.3); ready_box(A, s*7.1, S2, 14.9, 1.1, .7, .55, s*.3); ready_box(A, s*6.2, S2, 15.2, 1.0, .7, .5, s*.3); A.box(.06, .5, .34, s*5.57, 13.7, 12.9, .02, 'white'); mushroom(A, s*4.6, S2, 20.4, .2, .7); mushroom(A, s*3.4, S2, 17.2, .22, .8)
        with wallat(A, s, B1[1], B1[2], .3, 13.4): A.port(0, 0, 0, 'z+', .17)
        with wallat(A, s, B1[1], B1[2], .68, S2): A.door(0, .08, 0, 'z+', .72, 1.62)
    post_(A, both(B1), S2-.02, BK, bead=.035); footband(A, both(B1), S2)
    for s in S_: post_(A, side(B2, s), S2-.02, BK, bead=.035); footband(A, side(B2, s), S2)
    deck_plate(A, both([(x*.985, z-.02) for x, z in B1]), BK+.02, .04, 'deck'); [deck_plate(A, side([(x-.04, z-.04) for x, z in B2[:2]]+[(5.5, 13.25), (5.5, 11.25), (2.3, 11.25)], s), BK+.02, .04, 'deck') for s in S_]
    rolls(A, (-1.5, 19.15), (1.5, 19.15), BK+.03, 5, .19, 4, 3)
    for s in S_: rolls(A, (s*1.9, 18.3), (s*2.05, 15.2), BK+.03, 3, .19, 4, 3); rolls(A, (s*2.7, 13.75), (s*5.35, 13.65), BK+.03, 4, .19, 4, 3); rolls(A, (s*5.0, 13.1), (s*5.0, 11.3), BK+.03, 4, .19, 4, 3); rolls(A, (s*1.25, 18.9), (s*1.75, 18.55), BK+.75, 2, .15, 3) if 0 else None
    post_(A, both(B3), BK-.02, TB, bead=.04); deck_plate(A, both([(x*.97, z-.03) for x, z in B3]), TB+.02, .04, 'lino'); footband(A, both(B3), BK)
    for s in S_:
        for t in (.25, .6):
            with wallat(A, s, B3[0], B3[1], t, TB-.34): A.cube(.3, .1, .05, 0, 0, .0, 'black'); A.box(.38, .05, .1, 0, .09, .03, .01, 'grey')
        with wallat(A, s, B3[1], B3[2], .2, TB-.4): A.cube(.34, .1, .05, 0, 0, 0, 'black'); A.box(.42, .05, .1, 0, .09, .03, .01, 'grey')
        with wallat(A, s, B3[2], B3[3], .6, BK): A.door(0, .08, 0, 'z+', .7, 1.6)
        A.stairs((s*3.6, S2, 10.5), (s*3.6, BK+.02, 12.0), .6) if 0 else None
    A.lathe([(.42, TB), (.42, TB+.08), (.2, TB+.16), (.16, TB+.55), (.3, TB+.62), (.34, TB+.9), (.1, TB+.95), (0, TB+.95)], 0, 0, 17.75, 'y', 24, 'grey'); A.beam((-.45, TB+.8, 17.75), (.45, TB+.8, 17.75), .1, .1, 'grey'); [A.cyl(.1, .2, s*.5, TB+.8, 17.85, 'z', 14, .02, 'grey') for s in S_]


# ---- her conning tower: the armoured ring, its lid, the revolving hood with the long trough of her gunnery set over it ------------------------------------------------------------
def conning(out):
    C = P('Conning_Tower'); out.append(C); C.crease = 26; n = 64; zc, a, b = 24.5, 2.62, 3.1
    def R(k, y, p=.82): return [(a*k*math.copysign(abs(math.sin(t))**p, math.sin(t)), y, zc+b*k*math.copysign(abs(math.cos(t))**p, math.cos(t))) for t in [2*pi*i/n for i in range(n)]]
    body(C, [R(.93, SD-.02), R(.93, 12.3), R(1.0, 12.42), R(1.0, 15.0), R(.985, 15.12), R(.94, 15.24), R(.8, 15.4)]); C.tube(R(.935, SD+.25), .05, 5, 'dark', closed=True); C.tube(R(1.003, 14.96), .03, 5, 'grey', closed=True)
    body(C, [R(1.0, 12.42), R(1.03, 12.5), R(1.045, 13.0), R(1.03, 13.62), R(1.0, 13.72)], 'canvas', caps=False); [C.tube(R(1.04, v), .035, 5, 'canvas', closed=True) for v in (12.52, 13.6)]           # the laced apron round its waist
    for i in range(0, n, 2): q, r = R(1.045, 13.05)[i], R(1.033, 13.6)[i]; C.tube([R(1.032, 12.52)[i], q, r], .02, 4, 'canvas')
    for t0, t1, y in ((.25, .7, 14.55), (.95, 1.55, 14.2), (-.2, .2, 14.55), (1.75, 2.2, 14.5)):                                   # its slits
        for s in S_:
            P_ = [(s*a*1.004*math.copysign(abs(math.sin(t))**.82, math.sin(t)), zc+b*1.004*math.copysign(abs(math.cos(t))**.82, math.cos(t))) for t in [lerp(t0, t1, i/10) for i in range(11)]]; C.tube([(x, y, z) for x, z in P_], 1, mat='black', sq=(.05, .13)); C.tube([(x, y+.11, z) for x, z in P_], 1, mat='grey', sq=(.12, .05)); C.tube([(x, y-.1, z) for x, z in P_], 1, mat='grey', sq=(.09, .04))
    C.tube(R(1.003, 13.85), .03, 4, 'grey', closed=True)
    for s in S_: C.tube([(s*2.32, SD, 26.3), (s*2.32, 14.1, 26.3)], .07, 8, 'grey'); C.lathe([(.07, 0), (.17, .04), (.17, .12), (0, .14)], s*2.32, 14.05, 26.3, 'y', 14, 'grey')
    for s in S_: rolls(C, (s*2.55, 25.7), (s*2.62, 22.7), 11.15, 2, .17, 3); [C.beam((s*2.35, 11.1, z), (s*2.95, 11.1, z), .1, .08, 'grey') for z in (25.2, 23.2)]
    C.box(1.4, 1.5, .7, 0, SD+.75, 27.55, .12, 'grey'); [C.box(.9, 1.2, .6, s*1.9, SD+.6, 27.0, .1, 'grey') for s in S_]; C.door(0, SD+.1, 21.52, 'z-', .7, 1.6)
    # the hood: a cone whose back stands upright, its crown flat, slit and lights in its face, her rangefinder through its head
    m = 48; z0, r0, z1, r1 = 23.55, 1.84, 22.75, 1.22; K = lambda z, r, y: [(r*math.sin(t), y, z+r*math.cos(t)) for t in [2*pi*i/m for i in range(m)]]; k = lambda t: K(lerp(z0, z1, t), lerp(r0, r1, t), lerp(15.9, 17.35, t))
    body(C, [K(z0, r0+.02, 15.28), K(z0, r0+.02, 15.86), K(z0, r0, 15.9), k(.5), k(1), K(z1, r1*.93, 17.52), K(z1, r1*.72, 17.6)]); C.tube(K(z0, r0+.03, 15.88), .03, 5, 'grey', closed=True)
    for s in S_: P_ = [((r0+.03)*s*math.sin(t), 15.55, z0+(r0+.03)*math.cos(t)) for t in [lerp(.35, 1.45, i/10) for i in range(11)]]; C.tube(P_, 1, mat='black', sq=(.04, .11)); C.tube([(x, y+.1, z) for x, y, z in P_], 1, mat='grey', sq=(.09, .04)); [(C.push(T(s*.2+e, 16.95, 22.87+1.02) @ RX(-.48)), C.box(.13, .44, .05, 0, 0, .24, .02, 'black'), C.pop()) for e in (s*.06,)]
    C.cube(.5, .12, .05, 0, 15.55, z0+r0+.02, 'black'); C.lathe([(.3, -3.25), (.34, -3.2), (.34, -2.72), (.24, -2.6), (.27, -1.0), (.27, 1.0), (.24, 2.6), (.34, 2.72), (.34, 3.2), (.3, 3.25), (0, 3.25)], 0, 17.12, 22.5, 'x', 26, 'grey'); body(C, [[(x, y, z) for y, z in ((16.75, 22.0), (17.5, 22.05), (17.55, 22.95), (16.75, 23.1))] for x in (-1.9, -1.1, 1.1, 1.9)])
    for s in S_: C.cube(.3, .26, .04, s*2.95, 17.12, 22.85, 'black'); C.box(.4, .05, .2, s*2.95, 17.34, 22.9, .01, 'grey'); [C.rod((s*1.55, 17.5, 22.4+e), (s*1.55, 18.85, 22.6), .045, 7, 'grey') for e in (-.25, .3)]; C.rod((s*1.55, 18.8, 22.6), (s*.9, 17.6, 22.5), .03, 6, 'grey')
    # the trough, its many dipoles and their fences
    y, z, w = 19.1, 22.7, 3.05; q = [(.3*math.cos(t), .34*math.sin(t)) for t in [lerp(.9, pi+1.1, i/10) for i in range(11)]]; body(C, [[(x, y-b_, z-a_) for a_, b_ in q+[(u*.9, v*.9) for u, v in q[::-1]]] for x in (-w, w)]); C.rod((-w, y+.1, z+.12), (w, y+.1, z+.12), .025, 5, 'grey'); [C.ring(.33, .02, e, y, z, 'x', 16, 4, 'grey') for e in [lerp(-w, w, i/12) for i in range(13)]]
    for i in range(36): e = lerp(-w*.98, w*.98, i/35); C.rod((e, y-.2, z+.16), (e, y+.42, z+.2), .018, 4, 'grey'); C.rod((e, y+.42, z+.2), (e, y+.44, z-.16), .014, 4, 'grey')
    [C.rod((-w, y+v, z+.2), (w, y+v, z+.2), .024, 5, 'grey') for v in (-.2, .42)]; C.rod((-w, y+.44, z-.18), (w, y+.44, z-.18), .024, 5, 'grey')


# ---- her bridges ----------------------------------------------------------------------------------------------------------------------------------------------------
NB = [(1.15, 20.85), (2.5, 19.15), (3.15, 16.6), (3.15, 14.6), (2.6, 13.2), (2.2, 11.2)]           # her enclosed bridge
OB = [(2.5*math.sin(t), 15.9+2.55*math.cos(t)) for t in [lerp(.0, pi/2, i/9) for i in range(10)]]+[(2.55, 12.6), (2.15, 9.8)]           # the open one over it
WG = [(3.0, 15.9), (3.85, 15.75), (4.35, 15.1), (4.45, 14.2), (4.35, 12.2), (3.9, 11.1), (2.3, 11.0)]


def bridges(out):
    B = P('Bridge'); out.append(B); B.crease = 26; nb = both(NB)
    # the trumpet: a trunk of plate whose front sweeps up and out under the bridge, its two edges beaded, its sides flat
    prof = [(TB, 17.15, 1.75), (18.1, 17.3, 1.78), (18.8, 17.7, 1.85), (19.5, 18.35, 1.95), (20.05, 19.15, 2.05), (20.4, 19.9, 1.9), (20.62, 20.45, 1.5)]; rg = [[(-w, y, zf-(.3 if y > 20 else .0)), (-w*.5, y, zf), (w*.5, y, zf), (w, y, zf-(.3 if y > 20 else .0)), (w, y, 11.6), (-w, y, 11.6)] for y, zf, w in prof]; body(B, rg)
    for s in S_: B.tube([(s*w, y, zf-(.3 if y > 20 else 0)) for y, zf, w in prof], .05, 6, 'grey'); [B.cube(.04, .34, .5, s*1.8, 18.5+.0, z, 'dark') for z in (13.1,)]; eye(B, s*1.84, 19.0, 15.8, s*pi/2, .17); eye(B, s*1.98, 19.9, 16.9, s*pi/2, .17)
    B.door(0, TB+.06, 11.58, 'z-', .7, 1.6)
    # the floor's underside drawn in to it, webs fanned out to the corners
    fl = lambda k, y: [(x*k, y, 15.5+(z-15.5)*k) for x, z in nb]; body(B, [fl(.8, 20.45), fl(.985, 20.85), fl(1.0, 20.9), fl(1.0, FLO-.06)]); deck_plate(B, nb, FLO, .05, 'lino'); B.tube(fl(1.003, 20.9), .035, 5, 'grey', closed=True)
    for s in S_:
        for i in range(len(NB)-1):
            a, b = NB[i], NB[i+1]; l = math.dist(a, b); k = max(2, round(l/.55))
            for j in range(k): t = (j+.5)/k; x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); d = Vector((x, 0, z-15.5)).normalized(); plate3(B, [(s*x, 20.95, z), (s*(x-d.x*.75), 20.5, z-d.z*.75), (s*(x-d.x*1.0), 20.25, z-d.z*1.0), (s*(x-d.x*.12), 20.3+.42, z-d.z*.12)], .05)
    # its walls up to the lip; the lip, a shelf right round that stands well out; the lights over it, cut through
    gl = [(1.05, 20.5), (2.35, 18.95), (3.0, 16.6), (3.0, 14.7)]; c = (0, 16.5); full = both(NB); wall = M2([(0, 20.85)]+NB) if 0 else None
    for s in S_: B.wall(S(s, [(0, 20.85)]+NB) if s < 0 else S(s, ([(0, 20.85)]+NB)[::-1]), lambda x, z: FLO-.08, lambda x, z: LIP, .07); [B.beam((s*x*1.003, 20.95, z), (s*x*1.003, LIP, z), .07, .05, 'grey') for x, z in NB[:5]]
    B.wall([(2.2, 11.2), (-2.2, 11.2)], lambda x, z: FLO-.08, lambda x, z: RF, .07); B.wall([(-2.2, 11.2), (2.2, 11.2)], lambda x, z: FLO-.08, lambda x, z: RF, .07)
    O_, I_ = grown(NB[:5], .38), grown(NB[:5], -.25)
    for s in S_:
        q = [(0, 20.85+.38)]+[O_[0], *O_[1:]]; r = [(0, 20.3)]+[(x-.55*(x/3.2)**.5, z-.4) for x, z in NB[:5]]; n = len(q); V = [(s*x, LIP+.05, z) for x, z in q]+[(s*x, LIP+.05, z) for x, z in r]+[(s*x, LIP-.03, z) for x, z in q]+[(s*x, LIP-.03, z) for x, z in r]
        for i in range(n-1): [B.add([V[j] for j in f], [(0, 1, 2, 3) if (s > 0) == u else (3, 2, 1, 0)], 'grey') for f, u in (((i, i+1, n+i+1, n+i), True), ((2*n+i, 2*n+i+1, 3*n+i+1, 3*n+i), False), ((i, i+1, 2*n+i+1, 2*n+i), False))]
        B.tube([(s*x, LIP+.01, z) for x, z in q], .045, 6, 'grey')
        glazed(B, S(s, gl), LIP+.0, 23.05, 23.68, 23.8, .95, c, th=.09, mull=.13, hood=.0); glazed(B, S(s, [gl[-1], (2.2, 11.2)]), LIP-.05, 23.05, 23.68, 23.8, .9, c, th=.08, blank=(0,))
    glazed(B, [gl[0], (-gl[0][0], gl[0][1])], LIP, 23.05, 23.68, 23.8, .95, c, th=.09, mull=.13)
    g = both(gl+[(2.2, 11.2)]); rf = lambda k, y, dz=0.0: [(x*k, y, 15.5+(z-15.5)*k+dz) for x, z in g]; body(B, [rf(1.045, 23.76), rf(1.045, 23.84), rf(.93, 24.12), rf(.78, RF)]); B.tube(rf(1.048, 23.8), .035, 5, 'grey', closed=True)
    for s in S_: [B.beam((s*x*1.03, 23.84, 15.5+(z-15.5)*1.03), (s*x*.79, RF+.01, 15.5+(z-15.5)*.79), .06, .03, 'grey') for x, z in gl]; lookout(B, s*1.5, FLO, 18.4, s*.7); B.box(.6, 1.0, .5, s*2.3, FLO+.5, 15.9, .04, 'grey')
    binnacle_(B, 0, FLO, 18.6); B.box(1.6, 1.0, .5, 0, FLO+.5, 17.2, .05, 'grey'); B.box(2.2, 1.05, .7, 0, FLO+.52, 13.2, .05, 'grey')
    # what stands out on brackets before her lip: a caged loop-aerial, two small lamps
    for s in S_:
        o = [(s*.5, 21.0), (s*.5, 22.3), (s*.95, 22.3), (s*.95, 21.0)]; B.rod((s*.72, 21.95, 22.25), (s*.72, 20.6, 20.5), .035, 6, 'grey'); [B.tube([(s*.45, v, 20.9), (s*.45, v, 22.3), (s*1.0, v, 22.3), (s*1.0, v, 20.9)], .024, 5, 'grey') for v in (21.95, 22.8)]; [B.rod((s*x, 21.95, 22.3), (s*x, 22.8, 22.3), .022, 4, 'grey') for x in (.45, 1.0)]
        B.lathe([(.14, -.22), (.17, -.1), (.17, .16), (.13, .2)], s*.95, 22.4, 21.6, 'z', 16, 'grey'); B.lathe([(.13, .17), (0, .17)], s*.95, 22.4, 21.6, 'z', 14, 'glass')
    # her open bridge: a round-fronted screen, a row of baffle plates round its brow
    ob = both(OB[1:]) ; ob = [(0, 18.45)]+OB[1:]; U = ob+[(-x, z) for x, z in ob[::-1][:-1]]; U = U[::-1]; deck_plate(B, U if area_(U) > 0 else U[::-1], UB, .12, 'wood'); body(B, [[(x*.985, RF-.45, z) for x, z in U], [(x, UB-.1, z) for x, z in U]], caps=False)
    for s in S_: shield(B, S(s, ob), UB-.16, 26.02, every=1.2); B.tube([(s*x*1.03, 26.05, 15.9+(z-15.9)*1.03) for x, z in ob[:10]], .035, 5, 'grey'); B.rod((s*0, 0, 0), (s*0, .001, 0), .001, 3, 'grey') if 0 else None
    for i in range(23):
        t = lerp(-1.45, 1.45, i/22); u, v = math.sin(t), math.cos(t); B.beam((2.56*u, 25.15, 15.9+2.61*v), (2.82*u, 26.12, 15.9+2.87*v), .05, .2, 'grey')
    B.tube([(2.84*math.sin(t), 26.12, 15.9+2.89*math.cos(t)) for t in [lerp(-1.48, 1.48, i/24) for i in range(25)]], .04, 6, 'grey'); B.tube([(2.62*math.sin(t), 25.2, 15.9+2.67*math.cos(t)) for t in [lerp(-1.48, 1.48, i/24) for i in range(25)]], .03, 5, 'grey')
    shield(B, [(2.15, 9.8), (-2.15, 9.8)], UB-.16, 26.02, every=1.1)
    binnacle_(B, 0, UB, 16.6); B.box(1.0, 1.0, .5, 0, UB+.5, 15.2, .04, 'grey'); duckboard(B, 0, UB+.02, 16.9, 2.2, 1.4)
    for s in S_:
        target_post(B, s*1.5, UB, 16.9, s*.6); lookout(B, s*2.0, UB, 15.0, s*1.1); target_post(B, s*.75, UB, 17.6, s*.2); B.lathe([(.07, 0), (.1, .2), (.2, .34), (.22, .36), (.1, .3)], s*1.6, 26.05, 17.7, 'y', 14, 'brass')
        # the signal boxes either side abaft, on their own stage; her red lamp cases
        o = [(2.3, 12.3), (3.35, 12.1), (3.45, 10.3), (2.3, 9.9)]; post_(B, side(o, s), 23.75, 26.25, bead=.03); knee(B, (s*2.3, 23.75, 11.2), (s*3.35, 23.75, 11.2), 1.5, .07, True); B.push(T(s*2.9, 0, 9.98) @ RY(pi)); B.door(0, 24.0, 0, 'z+', .6, 1.5); B.pop(); [B.cube(.03, .36, .44, s*3.42, 25.5, z, 'glass') for z in (10.9, 11.6)]
        B.box(.34, .5, .5, s*2.72, 24.85, 13.4, .03, 'red'); B.box(.3, .34, .9, s*2.72, 24.72, 13.95, .03, 'red'); B.cube(.03, .2, .24, s*2.9, 24.85, 13.4, 'black')
        B.box(.9, .7, .8, s*2.95, 25.9, 9.3, .04, 'grey') if 0 else None; signal12(B, s*2.9, 26.25, 11.1, s*1.3, 1.05)
        # the wing either side: a deep screened bay with a white-eyed director drum in it, another under it with a dark gap between
        w = side(WG, s); body(B, [flat([(x*.96, z) for x, z in w], 20.1), flat(w, 20.4), flat(w, FLO-.05)], top='wood'); shield(B, S(s, WG[:-1]), 20.38, 22.0, every=1.0); B.tube([(s*x, 20.42, z) for x, z in WG[:-1]], .035, 5, 'grey')
        lo = [(2.0, 15.7), (3.5, 15.55), (4.1, 14.9), (4.2, 13.9), (4.05, 12.2), (3.6, 11.5), (2.0, 11.4)]; l_ = side(lo, s); body(B, [flat([(x*.9, z) for x, z in l_], 18.0), flat(l_, 18.25), flat(l_, 19.98)], top='deck'); B.prism(side([(1.8, 14.9), (3.3, 14.9), (3.6, 14.2), (3.5, 12.2), (1.8, 12.0)], s), 19.9, 20.4, 'black'); [B.tube([(s*x, v, z) for x, z in lo], .03, 5, 'grey') for v in (18.27, 19.95)]
        for z in (15.0, 14.1, 13.0, 12.1): B.rod((s*4.02, 19.95, z), (s*4.25, 20.4, z), .045, 6, 'grey')
        x, z = 3.5, 13.75; B.lathe([(.5, FLO), (.5, FLO+.12), (.62, FLO+.2), (.74, FLO+.9), (.74, FLO+1.62), (.8, FLO+1.66), (.8, FLO+1.74), (.5, FLO+1.86), (0, FLO+1.88)], s*x, 0, z, 'y', 36, 'grey'); B.push(T(s*x, FLO+1.25, z) @ RY(s*1.1)); B.box(.62, .46, .12, 0, 0, .74, .03, 'grey'); B.box(.5, .34, .05, 0, 0, .79, .01, 'glass'); B.box(.72, .05, .26, 0, .28, .78, .01, 'grey'); [B.cyl(.13, .5, e*.95, 0, .1, 'x', 16, .02, 'grey') for e in S_]; B.pop()
        for z in (12.0, 11.6): B.lathe([(.1, 0), (.1, .9), (.17, .96), (.17, 1.2), (0, 1.22)], s*4.0, FLO, z, 'y', 14, 'grey')
        B.box(.3, .5, .55, s*4.3, 18.75, 14.6, .03, 'red'); B.box(.3, .34, .9, s*4.24, 18.6, 15.1, .03, 'red')
        # the round tub on a pillar outboard of it, its rim scalloped with small knees
        x, z = 5.75, 13.35; B.lathe([(.62, BK), (.62, 17.0), (.68, 17.3), (1.08, 17.95), (1.16, 18.02), (1.16, 18.12), (0, 18.12)], s*x, 0, z, 'y', 44, 'grey'); gunring(B, s*x, z, 18.1, 1.16, .92); B.lathe([(1.18, 18.96), (1.34, 18.98), (1.34, 19.05), (1.16, 19.06)], s*x, 0, z, 'y', 44, 'grey'); [(B.push(T(s*x, 0, z) @ RY(2*pi*i/14)), plate3(B, [(0, 18.0, 1.05), (0, 18.0, 1.34), (0, 17.62, .9)], .05), B.pop()) for i in range(14)]
        B.beam((s*3.9, 18.08, 13.2), (s*5.0, 18.08, 13.3), .7, .08, 'grey'); rails(B, [(s*4.1, 13.6), (s*4.7, 13.7)], 18.12, closed=False, every=.6)
        B.stairs((s*4.55, 14.95, 8.6) if 0 else (s*3.9, PF, 9.2), (s*3.5, 20.1+.3, 11.6), .6) if 0 else B.stairs((s*3.4, PF, 8.9), (s*3.4, 19.98, 11.5), .6)
        B.rungs(s*1.6, 20.0, UB+1.2, 11.16, 'z-', .42, .33, .1)
def backstage(out):
    "abaft her bridge, round the feet of her after legs: two walks on posts, the ladders between them, a pair of tall flared ventilators"
    B = P('Bridge_Walks'); out.append(B); B.crease = 28
    for s in S_:
        for v, o in ((19.98, [(1.0, 11.5), (3.9, 11.5), (3.9, 9.3), (1.0, 9.3)]), (23.7, [(.6, 11.0), (2.3, 11.0), (2.3, 9.0), (.6, 9.0)])): deck_plate(B, side(o, s), v, .08, 'deck'); rails(B, S(s, [o[1], o[2], o[3]]), v, closed=False, every=.75); [B.beam((s*o[1][0]*.97, v-.12, z), (s*.3, v-.12, z), .08, .14, 'grey') for z in (o[0][1]-.3, o[2][1]+.3)]
        for x, z in ((3.7, 9.5), (1.3, 9.5)): B.tube([(s*x, PF, z), (s*x, 19.9, z)], .07, 8, 'grey')
        B.stairs((s*3.0, 19.98, 10.9), (s*1.5, 23.7, 10.0), .55) if 0 else B.rungs(s*1.5, 20.1, 24.7, 9.05, 'z-', .42, .33, .1); B.door(s*1.2, PF+.08, 11.62, 'z-', .7, 1.6)
        # the ventilators: square trunks opened out to a hooded mouth
        x, z = 1.75, 8.75; body(B, [[(s*x+a*w, v, z+b*w*.8) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for v, w in ((PF-.02, .42), (17.6, .42), (18.3, .78), (19.2, .78))]); B.box(1.66, .07, 1.34, s*x, 19.23, z, .02, 'grey'); [B.cube(1.4, .05, .04, s*x, 18.5+.14*i, z-.64, 'dark') for i in range(5)]; [B.cube(.04, .05, 1.1, s*x+e*.79, 18.5+.14*i, z, 'dark') for i in range(5) for e in S_]
        B.box(.9, 1.3, .6, s*4.3, PF+.65, 11.9, .03, 'grey'); [B.cube(.05, .9, .5, s*4.78, PF+.7, 11.9, 'dark')]; mushroom(B, s*5.7, PF, 11.5, .2, .7); B.box(.6, .5, .4, s*5.0, PF+.25, 11.3, .03, 'wood')
def area_(o): return sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(o, o[1:]+o[:1]))
def binnacle_(p, x, y, z): p.lathe([(.24, 0), (.24, .06), (.15, .12), (.15, .85), (.26, .92), (.26, 1.04), (.16, 1.16), (0, 1.2)], x, y, z, 'y', 22, 'grey'); [p.lathe([(0, -.1), (.09, -.05), (.1, 0), (.09, .05), (0, .1)], x+s*.3, y+.98, z, 'y', 14, 'red' if s > 0 else 'green') if s > 0 else p.lathe([(0, -.1), (.09, -.05), (.1, 0), (.09, .05), (0, .1)], x+s*.3, y+.98, z, 'y', 14, 'dark') for s in S_]


# ---- her tripod and its tops -------------------------------------------------------------------------------------------------------------------------------------------
leg = lambda s, y: (s*lerp(2.55, .55, (y-PF)/17.3), y, lerp(10.75, 13.75, (y-PF)/17.3))
TP = [(.95, 19.75), (1.95, 18.75), (2.35, 16.4), (2.3, 14.2), (1.4, 12.15)]


def star(p, y, zc, pts, drop, r0=.7, th=.09, tipd=.14, mat='grey'):
    "a stage drawn out to points: its plate, a deep web under each arm that runs to nothing at the tip"
    o = [(x, z) for x, z in pts]; deck_plate(p, o if area_(o) > 0 else o[::-1], y, th, 'deck')
    for x, z in pts:
        r = math.hypot(x, z-zc); d = (x/r, (z-zc)/r); dr = min(drop, r*.55); plate3(p, [(d[0]*r0*.5, y-th, zc+d[1]*r0*.5), (x, y-th, z), (x, y-th-tipd, z), (d[0]*r0*.5, y-dr, zc+d[1]*r0*.5)], .07, mat); p.beam((d[0]*r0, y-th-.03, zc+d[1]*r0), (x*.99, y-th-.03, zc+(z-zc)*.99), .24, .05, mat)


def foremast(out):
    M = P('Foremast'); out.append(M); M.crease = 28; M.tube([(0, BK, FM), (0, 27.4, FM)], .8, 40, 'grey'); M.tube([(0, 27.4, FM), (0, 33.9, FM+.15)], .74, 40, 'grey')
    for s in S_: M.tube([leg(s, S3+.05), leg(s, 33.0)], .47, 30, 'grey'); a = leg(s, S3); M.lathe([(.8, 0), (.8, .12), (.52, .3), (0, .3)], a[0], S3, a[2], 'y', 26, 'grey')
    ladder(M, lambda v: (0, FM+.0), UB+.5, 30.2, .8, 1)
    # the look-outs' little tubs out either side of her legs
    for s in S_:
        x, z, y = s*2.35, 12.9, 27.2; M.lathe([(.28, y-.5), (.7, y-.06), (.74, y), (0, y)], x, 0, z, 'y', 28, 'grey'); M.lathe([(.72, y), (.72, y+.08)], x, 0, z, 'y', 28, 'grey'); rails(M, ring2(.7, 10, x=x, z=z), y, closed=True, every=.5, h=.95) if 0 else [M.tube([(x+.7*math.sin(t), y+v, z+.7*math.cos(t)) for t in [2*pi*i/18 for i in range(18)]], .022, 4, 'grey', closed=True) for v in (.5, .95)]; [M.rod((x+.7*math.sin(t), y, z+.7*math.cos(t)), (x+.7*math.sin(t), y+.95, z+.7*math.cos(t)), .02, 4, 'grey') for t in [2*pi*i/8 for i in range(8)]]
        knee(M, (s*.7, y, 13.4), (s*1.8, y, 13.0), 1.0, .06, False); M.beam((s*.7, y-.03, 13.5), (s*1.9, y-.03, 13.0), .4, .06, 'grey'); M.lathe([(.1, 0), (.1, .5), (.17, .55), (.17, .85), (.08, .95), (0, .95)], x+s*.4, y, z, 'y', 14, 'amber')
    # the railed stage under her spotting top: a round drum of a director on its fore end, arms out at its corners
    y = 30.6; o = [(.9, 20.0), (2.2, 18.9), (1.9, 16.2), (1.8, 12.9), (1.05, 11.4)]; full = both(o); body(M, [[(x*.3, y-2.1, FM+(z-FM)*.14) for x, z in full], [(x*.55, y-1.25, FM+(z-FM)*.42) for x, z in full], [(x*.9, y-.25, FM+(z-FM)*.9) for x, z in full], [(x, y-.16, z) for x, z in full]]); deck_plate(M, full, y, .09, 'deck'); rails(M, full, y, closed=True, every=.85)
    for s in S_: [knee(M, (0, y-.1, FM+.5), (s*x, y-.1, z), 1.8, .07, False) for x, z in o[:2]]; M.beam((s*.7, y-.06, 19.9), (s*2.0, y-.02, 21.6), .12, .1, 'grey'); M.rod((s*2.0, y, 21.6), (s*2.0, y+.5, 21.6), .05, 7, 'white'); M.rod((s*1.9, y-.05, 15.0), (s*4.4, y+.05, 14.0), .05, 7, 'grey')
    z = 17.3; M.lathe([(.6, y), (.6, y+.15), (1.15, y+.3), (1.2, y+.4), (1.2, y+1.55), (1.28, y+1.6), (1.28, y+1.72), (1.1, y+1.82), (0, y+1.9)], 0, 0, z, 'y', 48, 'grey'); M.ring(1.21, .025, 0, y+1.0, z, 'y', 44, 4, 'grey')
    for s in S_: M.push(T(0, y+1.28, z) @ RY(s*.8)); M.box(1.0, .62, .12, 0, 0, 1.17, .03, 'grey'); M.box(.84, .46, .05, 0, 0, 1.22, .01, 'glass'); M.box(1.1, .05, .3, 0, -.36, 1.28, .015, 'grey'); M.pop(); M.push(T(0, y+1.28, z) @ RY(s*1.75)); M.box(.5, .5, .5, 0, 0, 1.25, .04, 'grey'); M.pop(); lookout(M, s*1.2, y, 13.6, s*1.4)
    # the star under her spotting top, long yards out at its points
    y = 33.72; pts = [(.5, 20.4), (.3, 22.7), (-.3, 22.7), (-.5, 20.4), (-2.3, 18.6), (-4.9, 16.4), (-4.9, 15.9), (-2.3, 14.4), (-1.6, 11.9), (-3.0, 7.9), (-2.6, 7.7), (-.5, 11.0), (.5, 11.0), (2.6, 7.7), (3.0, 7.9), (1.6, 11.9), (2.3, 14.4), (4.9, 15.9), (4.9, 16.4), (2.3, 18.6)]
    deck_plate(M, pts if area_(pts) > 0 else pts[::-1], y, .09, 'deck'); body(M, [[(x*.4, 32.35, FM+.1+(z-FM)*.18) for x, z in both(TP)], [(x*.8, 33.3, FM+(z-FM)*.74) for x, z in both(TP)], [(x, 33.63, z) for x, z in both(TP)]])
    for x, z in ((0, 22.6), (-4.85, 16.15), (4.85, 16.15), (-2.8, 7.8), (2.8, 7.8)):
        d = Vector((x, 0, z-FM)); l = d.length; d /= l; plate3(M, [(d.x*.6, y-.08, FM+d.z*.6), (x, y-.08, z), (x, y-.2, z), (d.x*.6, y-1.5, FM+d.z*.6)], .09)
    for s in S_: M.rod((s*4.7, y, 16.15), (s*8.6, y+.05, 15.6), .07, 8, 'grey'); M.rod((s*4.4, y-.35, 16.1), (s*7.0, y-.2, 15.8), .045, 6, 'grey'); M.rod((s*8.5, y, 15.6), (s*8.5, y+.55, 15.6), .05, 7, 'grey'); M.rod((s*2.7, y, 7.9), (s*3.7, y+.1, 5.1), .07, 8, 'grey'); M.rod((s*2.6, y-.2, 8.2), (s*3.5, y-.15, 5.6), .04, 6, 'grey'); M.rod((s*.25, y, 22.6), (s*.4, y+.03, 24.9), .055, 7, 'grey'); M.rod((s*2.2, 34.4, 12.6), (s*3.4, y+.2, 6.8), .035, 6, 'grey')
    for e in (23.6, 24.2): [M.beam((x, y+.5, e), (x, y+.02, e), .03, .03, 'grey') for x in (-.34, .34)]; M.ring(.1, .02, .34, y+.55, e, 'x', 10, 4, 'grey')
    # the top itself: plated to the sills, its lights, a rim, a bevelled roof
    c = both(TP); k = lambda g, v, d=0.0: [(x*g, v, 15.9+(z-15.9)*g+d) for x, z in c]; body(M, [k(.94, 33.7), k(.975, 33.9), k(1.0, 34.82)], top='lino'); M.tube(k(1.02, 34.84), 1, mat='grey', closed=True, sq=(.12, .07)); glazed(M, [(x*.985, 15.9+(z-15.9)*.985) for x, z in c], 34.82, 34.98, 35.42, 35.52, .72, (0, 15.9), th=.08, mull=.1, closed=True)
    body(M, [k(1.03, 35.5), k(1.035, 35.56), k(.93, 35.88), k(.84, 35.98)]); [M.beam(k(1.0, 35.58)[i], k(.85, 35.98)[i], .07, .03, 'grey') for i in range(len(c))]; M.tube(k(.975, 34.3), .02, 4, 'grey', closed=True)
    [M.beam(k(1.004, 33.95)[i], k(1.006, 34.78)[i], .05, .02, 'grey') for i in range(len(c))]
    M.box(.55, .55, .5, .9, 36.3, 18.2, .03, 'grey'); [M.rod((.9+e, 36.5, 18.2), (.9+e*1.6, 37.1, 18.3), .03, 5, 'grey') for e in (-.2, .2)]; M.lathe([(.07, 0), (.07, .5), (.14, .55), (.14, .7), (0, .72)], -1.1, 35.95, 17.6, 'y', 12, 'grey')
    # her high-angle director on it, the tall lattice of its aerial
    M.lathe([(1.0, 35.95), (1.0, 36.15), (.85, 36.2)], 0, 0, 14.45, 'y', 40, 'grey'); hacs_cab(M, 0, 36.12, 14.45, 0, .98, 1.15, lids='grey')
    # her topmast abaft it
    zt = 11.95; M.box(.5, .3, 1.5, 0, 30.9, 12.6, .05, 'grey'); M.box(.5, .3, 1.1, 0, 34.3, 12.3, .05, 'grey'); pole(M, (0, 30.4, zt), (0, 48.2, zt-.2), table([(30, .25), (36, .22), (42.4, .16), (42.8, .09), (48.2, .05)])); basket(M, 0, 40.7, zt-.05, -1); setyard(M, 44.25, zt-.1, 3.0, .35); setyard(M, 47.96, zt-.18, 3.0, .35); ladder(M, lambda v: (0, zt), 35.0, 40.6, .22, -1); M.rod((-.3, 43.4, zt), (.3, 43.4, zt), .03, 5, 'grey')
    for s in S_: M.rod((0, 39.0, zt), (s*1.2, 39.45, 9.3), .04, 6, 'grey'); M.rod((s*1.2, 39.45, 9.3), (0, 40.6, zt-.9), .018, 4, 'rail')
    M.rod((-1.25, 39.45, 9.3), (1.25, 39.45, 9.3), .035, 6, 'grey')


# ---- her funnel, its raked black cap; the stage beside it, the lamps' house abaft ---------------------------------------------------------------------------------------------
def funnels(out):
    B = P('Funnel'); out.append(B); B.crease = 30; hw, hl, z, h0, top = 2.55, 3.78, FZ, SD, 22.85; n = 84; O = oval(hw, hl, n, .1); C = lambda e, h: [(x*(1+e/hw), h, z+q*(1+e/hl)) for x, q in O]; N = range(0, n, 6)
    body(B, [C(.5, h0-.05), C(.45, h0+.6), C(0, h0+1.0), C(0, top)], caps=False); [B.tube(C(.014, h), 1, mat='grey', closed=True, sq=(.12, .04)) for h in (12.0, 14.4, 16.8, 19.2, 21.6)]; [B.beam(C(.003, h0+1)[i], C(.003, top)[i], .07, .025, 'grey') for i in N]
    # the cap: a broad black rim, plates raked from high ahead to low abaft; inside them the uptakes' mouth
    T_ = lambda q: 24.2+2.45*((q+hl)/(2*hl))**.94; ck = lambda e, k: [(x*(1+(e-.1*k*(1 if q > 0 else .1))/hw), lerp(top+.28, T_(q), k), z+q*(1+e/hl)-max(0, q/hl)*.55*k) for x, q in O]
    tr.body_(B, [C(0, top-.02), C(.16, top+.02), C(.16, top+.2), C(.03, top+.26), ck(.02, .02), ck(.02, .35), ck(.02, .7), ck(.0, 1), ck(-.09, 1), ck(-.11, .5), ck(-.13, 0), C(-.2, 18.2)], 'black'); m = C(-.19, 18.3); B.add(m, [tuple(range(n)), tuple(range(n))[::-1]], 'black'); B.tube(ck(-.045, 1), .05, 6, 'dark', closed=True); [B.tube(ck(.035, k), .022, 5, 'black', closed=True) for k in (.33, .66)]; [B.tube([ck(.03, k)[i] for k in (.02, .35, .7, 1)], .03, 5, 'black') for i in N]
    for e in (-2.5, -1.2, 0, 1.2, 2.5): w = hw*math.sqrt(1-(e/hl)**2)-.1; B.beam((-w, T_(e)-.9, z+e), (w, T_(e)-.9, z+e), .07, .18, 'dark')
    B.beam((0, T_(-hl)-.6, z-hl+.15), (0, T_(hl)-1.0, z+hl-.6), .1, .2, 'dark'); [B.tube([(a*hw*.9*(1-(q/hl)**2)**.5, T_(q)+.12, z+q-.2) for q in [lerp(-hl*.96, hl*.9, i/12) for i in range(13)]], .025, 5, 'dark') for a in (-.5, 0, .5)]; [B.tube([(x*.98, T_(q)+.14, z+q) for x in [lerp(-1, 1, i/8)*hw*math.sqrt(1-(q/hl)**2) for i in range(9)]], .025, 5, 'dark') for q in (-2.6, -1.3, 0, 1.3, 2.6)]; [B.rod(ck(-.04, 1)[i], (ck(-.04, 1)[i][0], ck(-.04, 1)[i][1]+.14, ck(-.04, 1)[i][2]), .025, 4, 'dark') for i in N]
    B.tube([(0, 24.4, z+hl-.15), (0, 26.9, z+hl-1.15)], .16, 14, 'black'); B.tube([(.7, 24, z+1.7), (.7, 26.6, z+1.7)], .1, 12, 'black')
    # pipes up its face and back
    for x, e, h, r in ((.0, 1, 22.5, .2), (.62, 1, 21.9, .16), (-.62, 1, 21.9, .16), (1.2, 1, 19.6, .13), (-1.2, 1, 19.6, .13), (.5, -1, 21.8, .17), (-.5, -1, 21.8, .17), (1.1, -1, 20.4, .13), (-1.1, -1, 20.4, .13)):
        zz = z+e*(hl*math.sqrt(1-(x/hw)**2)+r+.1); B.tube([(x, h0+.6, zz), (x, h, zz)], r, 14, 'grey'); B.lathe([(r, 0), (r*1.3, .05), (r*1.3, .4), (r*.8, .45), (r*.8, .1)], x, h-.04, zz, 'y', 16, 'grey'); [B.beam((x, v, zz), (x, v, zz-e*(r+.16)), .1, .1, 'grey') for v in [lerp(h0+2, h-.6, i/5) for i in range(6)]]
    for s in S_: B.push(T(s*(hw+.02), 0, z-.9) @ RY(s*pi/2)); B.rungs(0, PF+.2, top, 0, 'z+', .42, .33, .15); B.pop(); [B.tube([(s*(hw*math.sqrt(1-(e/hl)**2)+.05), PF, z+e), (s*(hw*math.sqrt(1-(e/hl)**2)+.05), 21.9, z+e)], .035, 6, 'grey') for e in (-1.6, .6, 2.1)]; B.push(T(s*(hw+.03), 18.0, z+1.4) @ RY(s*pi/2)); [B.lathe([(0, 0), (.1, .03), (.1, .1), (0, .13)], (i % 2-.5)*.2, .2*(i//2)-.2, 0, 'z', 12, 'brass') for i in range(6)]; B.pop()
    # the stage either side, planked; its deep edge; the posts it stands on; the racks of timber under it
    for s in S_:
        o = [(2.0, 12.25), (6.35, 12.25), (6.35, 4.45), (2.0, 4.45)]; B.prism(side(o, s), PF-.12, PF-.02, 'grey'); deck_plate(B, side(o, s), PF, .05, 'wood'); rim = [(2.9, 12.25), (6.35, 12.25), (6.35, 4.45)]; B.wall(S(s, rim) if s < 0 else S(s, rim[::-1]), lambda x, z: PF-.72, lambda x, z: PF+.04, .07); B.tube([(s*x, PF+.05, zz) for x, zz in rim], .05, 6, 'grey'); B.tube([(s*x, PF-.72, zz) for x, zz in rim], .035, 5, 'grey'); rails(B, S(s, rim), PF+.02, closed=False, every=1.3)
        for zz in (11.0, 8.9, 5.5): B.tube([(s*5.25, S3, zz), (s*5.25, PF-.7, zz)], 1, mat='grey', sq=(.2, .16)); plate3(B, [(s*5.25, PF-.72, zz-.35), (s*5.25, PF-.72, zz+.35), (s*5.25, PF-1.25, zz+.08), (s*5.25, PF-1.25, zz-.08)], .12); B.beam((s*2.7, PF-.2, zz), (s*6.3, PF-.2, zz), .1, .2, 'grey')
        for v in (13.35, 14.15): B.beam((s*4.95, v, 11.2), (s*4.95, v, 4.7), .05, .07, 'grey')
        for j in range(4): [B.box(.28, .17, 6.1, s*(3.3+.31*i), 13.3+.19*j, 7.9+.1*((i*3+j) % 3), .012, 'wood') for i in range(5)]
        for zz in (10.6, 8.0, 5.3): B.beam((s*3.05, 13.14, zz), (s*5.0, 13.14, zz), .1, .12, 'grey'); [B.tube([(s*x, S3, zz), (s*x, 14.2, zz)], .035, 6, 'grey') for x in (3.05, 4.95)]
        B.box(.9, .8, .6, s*5.6, PF+.4, 5.3, .04, 'grey'); [B.box(.5, .5, .2, s*(3.4+.55*i), PF+.3, 11.9, .03, 'wood') for i in range(3)]; ready_box(B, s*5.9, PF, 7.3, 1.1, .8, .4, s*pi/2); B.lathe([(.5, 0), (.5, .05), (0, .05)], s*5.4, PF, 9.8, 'y', 24, 'grey'); mushroom(B, s*3.6, PF, 6.2, .22, .8)
        B.stairs((s*4.1, S3, 3.0) if 0 else (s*5.9, S3, 1.0+2.9), (s*5.9, PF, 6.2), .6) if 0 else None
    # her lamps' house, the stage on its head, the round tub standing on that
    h = [(4.2, 3.0), (4.2, -1.0)]; B.prism([(-4.2, -1.0), (4.2, -1.0), (4.2, .25), (-4.2, .25)], SD-.02, 16.2, 'grey', bottom=False)
    for s in S_:
        o = [(2.0, 3.0), (4.5, 3.0), (4.9, 2.4), (4.9, -1.0), (2.0, -1.0)]; B.prism(side(o, s), SD-.02, 16.9, 'grey', bottom=False, top=False); footband(B, side(o, s), SD); g = [(1.9, 4.5), (5.3, 4.6), (6.55, 3.3), (6.55, -1.35), (1.9, -1.35)]; B.prism(side(g, s), 16.85, 17.0, 'grey'); deck_plate(B, side(g, s), 17.02, .04, 'deck'); shield(B, S(s, g), 16.85, 17.9, every=1.2); [knee(B, (s*4.9, 16.85, zz), (s*6.5, 16.85, zz), 1.15, .07, True) for zz in (2.2, .5, -.9)]; knee(B, (s*4.3, 16.85, 3.0), (s*4.6, 16.85, 4.5), 1.1, .07, False)
        x, zz = 4.55, -.05; B.lathe([(1.32, 17.0), (1.32, 18.55), (0, 18.55)], s*x, 0, zz, 'y', 44, 'grey'); gunring(B, s*x, zz, 18.55, 1.32, .72); B.push(T(s*x, 0, zz) @ RY(s*.5)); B.box(.5, .3, .05, 0, 18.15, 1.33, .02, 'white'); B.lathe([(.07, -.25), (.09, -.2), (.09, .15), (0, .2)], .55, 17.5, 1.3, 'y', 12, 'red'); B.pop()
        B.prism(side([(2.4, -1.3), (5.4, -1.3), (5.0, -2.9), (2.4, -2.9)], s), 16.85, 17.0, 'grey'); shield(B, S(s, [(5.45, -1.3), (5.0, -2.9), (2.4, -2.9)]), 16.85, 17.9, every=1.1); knee(B, (s*4.2, 16.85, -1.0), (s*4.3, 16.85, -2.85), 1.3, .07, True); signal12(B, s*4.0, 17.0, -2.3, s*2.2, 1.1)
        for v in (10.9, 13.6): eye(B, s*4.9, v, 1.2, s*pi/2, .17)
        B.push(T(s*3.2, 0, -1.02) @ RY(pi)); B.door(0, SD+.08, 0, 'z+', .72, 1.62); B.rungs(.9, SD+.4, 17.8, 0, 'z+', .42, .33, .11); B.pop(); [B.cube(.05, .5, .3, s*4.93, 12.0+1.3*i, -.4, 'dark') for i in range(3)]
        B.box(.5, 1.4, .4, s*5.1, 15.0, .9, .04, 'grey'); [B.lathe([(0, 0), (.1, .03), (.1, .1), (0, .13)], s*4.92, 15.8+.2*(i//2), 2.0+.2*(i % 2), 'x' if s > 0 else '-x', 12, 'brass') for i in range(4)]


def stands(out, PP):
    "her eight-barrelled pom-poms' tubs, each on its house abreast her funnel"
    A = P('Pompom_Stands'); out.append(A); A.crease = 30; x, z = PP; v = 12.55; R = 2.68
    for s in S_:
        o = [(4.9, 2.75), (8.3, 2.75), (8.75, 2.2), (8.75, -.3), (8.3, -.85), (4.9, -.85)]; A.prism(side(o, s), SD-.02, 11.8, 'grey', bottom=False, top=False); footband(A, side(o, s), SD); A.lathe([(1.75, 11.35), (1.95, 11.62), (R-.12, v-.34), (R, v-.25), (R, v), (0, v)], s*x, 0, z, 'y', 64, 'grey'); A.lathe([(R-.1, v+.01), (0, v+.01)], s*x, 0, z, 'y', 48, 'deck')
        shield(A, ring2(R, 48, x=s*x, z=z), v-.05, v+1.0, closed=True, every=1.1); A.lathe([(1.5, v), (1.5, v+.05), (0, v+.05)], s*x, 0, z, 'y', 40, 'grey'); [(A.push(T(s*x, 0, z) @ RY(2*pi*i/16)), plate3(A, [(0, v-.3, 2.0), (0, v-.3, R-.1), (0, v-.85, 1.9)], .05), A.pop()) for i in range(16)]
        for a in (2.4, -2.4, .5, -.5): A.push(T(s*x, v, z) @ RY(a)); A.box(.9, .62, .4, 0, .31, R-.34, .03, 'grey'); A.pop()
        eye(A, s*8.75, 10.5, 1.0, s*pi/2, .17); A.push(T(s*6.9, 0, 2.77)); A.door(0, SD+.08, 0, 'z+', .72, 1.62); A.pop(); A.box(.9, 1.9, .7, s*6.0, SD+.95, 3.15, .04, 'grey'); A.push(T(s*7.9, 0, -.87) @ RY(pi)); A.rungs(0, SD+.3, v+.9, 0, 'z+', .42, .33, .12); A.pop()
        rails(A, S(s, [(5.1, -1.9), (5.1, -2.0)]), v, closed=False) if 0 else None


# ---- her boats, the trays and nets among them ---------------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B)
    def crib(x, z, l, b): [(B.box(b*.85, .34, .24, x, SD+.17, z+l*e, .03, 'wood'), [B.beam((x+s*b*.38, SD+.05, z+l*e), (x+s*b*.47, SD+1.35, z+l*e), .13, .15, 'wood') for s in S_]) for e in (-.3, .02, .32)]
    def cruiser(x, z): motorboat(B, x, SD+1.05, z, 0, 11.6, 2.9, 1.65); crib(x, z, 11.6, 2.9); y = SD+2.72; B.box(1.5, 1.05, 2.2, x, y+.45, z-2.6, .06, 'wood'); B.box(1.35, .7, 1.4, x, y+.3, z-4.3, .05, 'wood'); [B.port(x+s*.76, y+.55, z-2.6+e, X_(s), .12) for s in S_ for e in (-.6, 0, .6)]; B.tube([(x, y+1.35, z+.9), (x, y+1.35, z-.9)], .24, 14, 'black'); B.lathe([(.12, 0), (.12, .7), (.2, .95), (.3, 1.05), (.3, 1.1), (.1, .9)], x+.35, y+.6, z-.6, 'y', 16, 'white'); [B.tube([(x+s*.6, y+1.0, z-1.7), (x+s*.6, y+1.2, z-1.7), (x+s*.6, y+1.2, z-3.5), (x+s*.6, y+1.0, z-3.5)], .025, 5, 'brass') for s in S_]
    cruiser(3.3, -11.9); cruiser(.15, -11.6); picket(B, 6.35, SD+.95, -12.2, 0, 10.6, 2.6, 1.3); crib(6.35, -12.2, 10.6, 2.4)
    pulling(B, -3.3, SD+1.0, -10.9, 0, 11.4, 2.9, 1.5); crib(-3.3, -10.9, 11.4, 2.8); pulling(B, -3.3, SD+2.15, -11.2, 0, 9.0, 2.1, .95); pulling(B, -6.3, SD+1.0, -11.4, 0, 9.8, 2.5, 1.2); crib(-6.3, -11.4, 9.8, 2.4)
    for s in S_:                                                                   # the trays of float-netting beside them
        x, z = 7.5, -4.75; o = [(.75, 2.0), (.75, -2.0), (-.75, -2.0), (-.75, 2.0)]; B.push(T(s*x, SD+1.0, z)); body(B, [flat([(a*.6, b*.8) for a, b in o], .25), flat(o, 1.5), flat(o, 1.62)], top='dark'); [B.tube([(lerp(-.6, .6, i/5), 1.72+.05*((i*5+j) % 3), lerp(-1.8, 1.8, j/6)-.1), (lerp(-.6, .6, i/5), 1.72+.05*((i*5+j) % 3), lerp(-1.8, 1.8, j/6)+.14)], .1, 8, 'canvas' if (i+j) % 3 else 'dark') for i in range(6) for j in range(7)]; [B.beam((e, -1.0, b), (e*.9, .3, b), .1, .1, 'grey') for e in (-.55, .55) for b in (-1.4, 1.4)]; B.pop()
        for z in (-4.0, -12.6): B.box(.7, .7, 1.0, s*8.6, SD+.35, z, .04, 'grey') if z > -5 else None
    # her main derrick, topped up forward over them from the foot of her mainmast, its head in a crutch by the lamps' stage
    a, b = Vector((0, 11.45, -19.9)), Vector((0, 18.25, -2.6)); u = b-a; B.tube([a+u*t for t in (0, .03)], .22, 20, 'grey'); B.tube([a+u*t for t in (.02, .2, .8, .97)], .3, 24, 'grey'); [B.tube([a+u*(t-.006), a+u*(t+.006)], .345, 20, 'grey') for t in (.05, .33, .62, .93)]; B.tube([a+u*.97, b], .2, 16, 'grey')
    B.box(.9, .9, .7, 0, 11.3, -20.3, .08, 'grey'); B.box(.5, .6, .6, 0, 18.3, -2.5, .06, 'grey'); [B.cyl(.28, .16, e, 18.1, -2.5, 'x', 20, .03, 'dark') for e in (-.2, .2)]; B.beam((-2.4, 17.4, -2.6), (2.4, 17.4, -2.6), .3, .3, 'grey'); [B.beam((s*.45, 17.5, -2.6), (s*.5, 18.6, -2.6), .1, .2, 'grey') for s in S_]
    c = a+u*.86; B.rod(c, c-Vector((0, .9, 0)), .02, 5, 'rail'); B.lathe([(.3, 0), (.08, .2), (0, .22)], c.x, c.y-1.15, c.z, 'y', 16, 'grey')


# ---- abaft her mainmast: the block about its foot, the high-angle director's tower ------------------------------------------------------------------------------------------
def after(out):
    A = P('After_House'); out.append(A); A.crease = 28; o = [(1.7, -22.2), (2.0, -22.6), (2.0, -25.4), (1.6, -25.7)]; post_(A, both(o), SD-.02, 12.55); footband(A, both(o), SD); deck_plate(A, both([(x*.97, z) for x, z in o]), 12.58, .04, 'deck'); rails(A, [(1.9, -22.4), (1.9, -25.5), (-1.9, -25.5), (-1.9, -22.4)], 12.6, closed=False, every=.95)
    for x, z, w, d, h in ((.35, -23.0, 1.1, 1.1, 14.7), (1.25, -24.7, 1.0, .9, 14.1), (-1.2, -24.3, 1.0, 1.0, 14.0)): A.box(w, h-12.5, d, x, (h+12.5)/2, z, .04, 'grey'); A.box(w+.22, .2, d+.22, x, h, z, .04, 'grey'); [A.cube(w*.8, .05, .05, x, h-.3-.13*i, z-d/2-.02, 'dark') for i in range(5)]; [A.cube(.05, .05, d*.8, x+w/2+.02, h-.3-.13*i, z, 'dark') for i in range(5)]
    for s in S_:
        [A.box(.7, .5, .5, s*1.3, 12.9, -23.2-.0*i, .03, 'wood') for i in range(1)]; A.push(T(s*2.02, 0, -24.0) @ RY(s*pi/2)); A.door(0, SD+.08, 0, 'z+', .72, 1.62); A.pop(); eye(A, s*2.0, 11.4, -23.2, s*pi/2, .17); eye(A, s*2.0, 11.4, -25.0, s*pi/2, .17)
        M = T(s*3.55, SD+1.72, -25.2) @ RY(s*1.25) @ RX(-.2) @ RZ_(pi/2); float_(A, M, 3.5, 2.0); float_(A, M @ T(-.35, 0, .42), 2.4, 1.25); [A.beam((s*(3.1+.2*i), SD, -24.6-1.1*i), (s*(2.7+.2*i), SD+2.6, -24.5-1.1*i), .1, .1, 'grey') for i in (0, 1)]
    w = [(1.1*math.sin(t)*1.95, -28.9+1.95*math.cos(t)) for t in [lerp(.12, 1.5, i/10) for i in range(11)]]+[(2.15, -31.4), (1.7, -32.0)]; post_(A, both(w), SD-.02, 12.5, bead=.04); deck_plate(A, both([(x*.98, z) for x, z in w]), 12.53, .04, 'deck'); footband(A, both(w), SD)
    for s in S_:
        rails(A, S(s, [(1.9, -28.2), (2.1, -29.2), (2.1, -31.4)]), 12.53, closed=False, every=.9); eye(A, s*2.15, 11.3, -30.4, s*pi/2, .17); A.push(T(s*2.17, 0, -31.0) @ RY(s*pi/2)); A.rungs(0, SD+.3, 12.9, 0, 'z+', .42, .33, .11); A.box(.9, 1.3, .07, -1.1 if s > 0 else 1.1, 10.4, -.02, .03, 'grey'); A.pop()
        q = [(1.15, SD, -32.25), (1.15, 13.0, -32.25), (1.15, 13.5, -32.1), (1.15, 13.75, -31.7), (1.15, 13.6, -31.3)]; A.tube([(s*x, y, z) for x, y, z in q], .24, 16, 'grey')
        [(float_(A, T(s*1.0, 12.95, -31.0) @ RX(-pi/2), 1.6, 1.0))]
    z = -28.9; A.lathe([(.95, 12.5), (.95, 12.62), (.62, 12.7), (.55, 13.6), (.95, 13.85), (.95, 13.95), (0, 13.95)], 0, 0, z, 'y', 36, 'grey'); [(A.push(T(0, 0, z) @ RY(2*pi*i/6)), plate3(A, [(0, 12.53, .6), (0, 12.53, 1.5), (0, 13.6, .55)], .07), A.pop()) for i in range(6)]; hacs_cab(A, 0, 13.92, z, pi, .98, .0, lids='grey')
    # the winch's drum and the boom stowed from her deck up to the tower's corner
    for s in S_:
        a, b = Vector((s*8.0, 8.1, -22.3)), Vector((s*2.75, 11.85, -31.75)); A.tube([a, b], .19, 14, 'wood'); [A.tube([a+(b-a)*(t-.011), a+(b-a)*(t+.011)], .225, 14, 'canvas') for t in (.03, .46, .56, .97)]; A.beam((s*2.1, 11.7, -31.3), (s*2.75, 11.7, -31.7), .12, .12, 'grey'); A.box(.3, .9, .3, s*8.0, 7.5, -22.3, .03, 'grey')
        A.rungs(s*3.0, fc(3, -31.5)+.2, SD+.9, -31.85, 'z-', .42, .33, .11)
def RZ_(t): return Matrix.Rotation(t, 4, 'Z')


# ---- the screen before X with her name on it, the boxed tub over her aftermost 6-inch ----------------------------------------------------------------------------------------
LET = {'R': [((0, 0), (0, 1)), ((0, 1), (.55, 1)), ((.55, 1), (.6, .75)), ((.6, .75), (.55, .52)), ((.55, .52), (0, .52)), ((.25, .52), (.62, 0))], 'E': [((0, 0), (0, 1)), ((0, 1), (.58, 1)), ((0, .52), (.48, .52)), ((0, 0), (.58, 0))], 'V': [((0, 1), (.32, 0)), ((.32, 0), (.64, 1))], 'N': [((0, 0), (0, 1)), ((0, 1), (.6, 0)), ((.6, 0), (.6, 1))], 'G': [((.6, .85), (.45, 1)), ((.45, 1), (.12, 1)), ((.12, 1), (0, .8)), ((0, .8), (0, .2)), ((0, .2), (.12, 0)), ((.12, 0), (.6, 0)), ((.6, 0), (.6, .45)), ((.6, .45), (.34, .45))]}


def screens(out, AFT):
    A = P('After_Screens'); out.append(A); A.crease = 28
    for s in S_:
        a, b = (9.15, -33.1), (6.2, -37.9); q = S(s, [a, b]); A.wall(q if s < 0 else q[::-1], lambda x, z: qd(x, z)-.05, lambda x, z: 8.2, .08); A.tube([(s*a[0], 8.2, a[1]), (s*b[0], 8.2, b[1])], .05, 6, 'grey'); A.tube([(s*b[0], qd(6, -38), b[1]), (s*b[0], 8.2, b[1])], .05, 6, 'grey'); A.wall([(s*b[0], b[1]), (s*4.4, -36.4)][::1 if s < 0 else -1], lambda x, z: qd(x, z)-.05, lambda x, z: 8.0, .07)
        M = wmir(s, wm(a, b, .5, 0, .05)); wd = 'REVENGE'; k = .46; L = len(wd)*.42
        with A.at(M):
            A.box(L+.5, .68, .05, 0, 7.45, .02, .05, 'wood')
            for i, c in enumerate(wd):
                x0 = (i-len(wd)/2)*.42+.06
                for u, v in LET[c]: A.beam((x0+u[0]*k, 7.24+u[1]*k, .07), (x0+v[0]*k, 7.24+v[1]*k, .07), .05, .03, 'brass')
            # the scrolls of her battle honours under it, set in steps
            for x, y, w in ((.9, 6.75, 1.1), (-.1, 6.5, 1.5), (.35, 6.22, 1.6), (-.7, 5.98, 1.3)): A.tube([(x-w/2, y-.05, .05), (x-w*.3, y+.03, .07), (x, y-.02, .06), (x+w*.3, y+.04, .07), (x+w/2, y-.01, .05)], 1, mat='wood', sq=(.04, .2))
            A.cube(.04, 2.6, .04, 2.0 if s < 0 else -2.0, 6.0, .03, 'grey')
        # her bell under its little davit by X barbette, the trunks up the barbette's side, the stair to her quarterdeck
        A.tube([(s*4.9, qd(5, -40.9), -40.4), (s*4.9, 7.0, -40.4), (s*5.1, 7.25, -40.55), (s*5.35, 7.0, -40.75)], .12, 12, 'grey'); A.lathe([(0, .5), (.1, .48), (.14, .3), (.24, .04), (.26, 0), (.22, 0), (0, .3)], s*5.35, 6.3, -40.75, 'y', 18, 'brass')
        for t in (2.0, 2.45): A.push(T(0, 0, -39.0) @ RY(s*t)); A.tube([(0, qd(5, -41), 5.25), (0, 7.9, 5.25), (0, 8.2, 5.15), (0, 8.25, 4.9)], .17, 12, 'grey'); A.pop()
        A.stairs((s*9.75, qd(9.7, -35.6), -35.7), (s*8.9, fc(8.9, -32.6), -32.9), .72); rails(A, S(s, [(9.1, -31.4), (9.25, -32.7)]), lambda x, z: fc(x, z), closed=False, every=.7)
        # the box round the two guns over the last casemate: plated outboard, open inboard
        o = [(8.6, -21.75), (10.3, -21.75), (10.95, -22.2), (10.95, -25.9), (10.5, -26.4), (9.7, -26.4)]; shield(A, S(s, o), fc(10, -24)-.5, 8.35, every=1.2); A.tube([(s*x, fc(10, -24)-.02, z) for x, z in o], .05, 6, 'grey'); gunring(A, s*8.5, -25.5, fc(8.5, -25.5), 1.28, 2.2); A.lathe([(.55, 0), (.55, 1.05), (0, 1.05)], s*8.5, fc(8.5, -25.5), -25.5, 'y', 24, 'grey')
        ready_box(A, s*7.6, qd(7.6, -42.0), -42.2, 1.1, .9, .55, s*.5); ready_box(A, s*8.9, qd(8.9, -43.2), -43.4, 1.0, .9, .7, s*.6); cable_drum(A, s*6.9, fc(7, -29.8), -29.6, s*.9, .46, .8)
        for x, z in AFT: A.lathe([(.72, -.01), (.72, .07), (.55, .1), (0, .1)], s*x, (fc if z > -33 else qd)(x, z), z, 'y', 28, 'grey')


# ---- her mainmast ----------------------------------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    M = P('Mainmast'); out.append(M); M.crease = 28; z = AM+.2; M.tube([(0, SD-.05, z), (0, 20.0, z)], .64, 36, 'grey'); M.tube([(0, 20.0, z), (0, 30.8, z)], .58, 36, 'grey'); M.lathe([(1.05, 0), (1.05, .14), (.72, .32), (0, .32)], 0, SD, z, 'y', 32, 'grey'); ladder(M, lambda v: (0, z), SD+.5, 25.6, .6, -1)
    for h in (21.7, 24.2): M.box(.7, .5, .5, 0, h, z+.75, .05, 'grey'); M.cyl(.34, .3, 0, h, z+1.1, 'x', 20, .03, 'grey')
    # its star, points out abeam, ahead and abaft, lanterns hung from them
    y = 30.9; pts = [(.9, -18.7), (.35, -17.9), (-.35, -17.9), (-.9, -18.7), (-1.5, -20.6), (-4.4, -22.0), (-4.4, -22.5), (-1.3, -23.3), (-.3, -28.4), (.3, -28.4), (1.3, -23.3), (4.4, -22.5), (4.4, -22.0), (1.5, -20.6)]; deck_plate(M, pts if area_(pts) > 0 else pts[::-1], y, .09, 'deck')
    for x, zz in ((0, -17.95), (-4.35, -22.2), (4.35, -22.2), (0, -28.3)): d = Vector((x, 0, zz-z)); l = d.length; d /= l; plate3(M, [(d.x*.4, y-.08, z+d.z*.4), (x, y-.08, zz), (x, y-.22, zz), (d.x*.4, y-2.0, z+d.z*.4)], .09); M.lathe([(.16, 0), (.16, .45), (.1, .5), (0, .5)], x, y-.85, zz, 'y', 14, 'dark')
    body(M, [[(x*.5, y-1.9, z+(zz-z)*.3) for x, zz in both([(1.1, -18.9), (1.3, -23.3)])], [(x, y-.08, zz) for x, zz in both([(1.1, -18.9), (1.3, -23.3)])]]); rails(M, [(1.1, -23.4), (1.5, -21.0), (1.0, -18.8), (-1.0, -18.8), (-1.5, -21.0), (-1.1, -23.4)], y, closed=False, every=.9)
    # the lantern cabin on a trunk at its fore side: a railed gallery, a tall ribbed glass
    c = -19.75; post_(M, [(.95, c+.95), (.95, c-1.1), (-.95, c-1.1), (-.95, c+.95)], y, 32.75); body(M, [[(.95*a, 32.1, c+.95*b) for a, b in RING24], [(1.62*a, 32.7, c+1.62*b) for a, b in RING24], [(1.62*a, 32.8, c+1.62*b) for a, b in RING24]], top='deck'); rails(M, ring2(1.56, 14, z=c), 32.8, closed=True, every=.7); R = 1.2; M.lathe([(1.05, 32.8), (R, 33.0), (R, 33.6)], 0, 0, c, 'y', 48, 'grey'); M.lathe([(R-.06, 33.55), (R-.06, 35.1)], 0, 0, c, 'y', 48, 'glass'); M.lathe([(R-.02, 35.05), (R+.05, 35.08), (R+.05, 35.22), (R*.6, 35.36), (0, 35.4)], 0, 0, c, 'y', 48, 'grey')
    for i in range(16): t = 2*pi*i/16; M.beam((R*math.cos(t), 33.55, c+R*math.sin(t)), (R*math.cos(t), 35.1, c+R*math.sin(t)), .07, .07, 'grey')
    [M.ring(R, .035, 0, v, c, 'y', 44, 5, 'grey') for v in (33.62, 34.3, 35.0)]; M.lathe([(.16, 0), (.16, .2), (.24, .26), (.24, .42), (0, .46)], 0, 35.35, c, 'y', 16, 'grey')
    # her topmast: its tub low down abaft, gaff, nest, the set's yards
    zt = -22.55; M.lathe([(.3, 27.5), (.95, 28.15), (1.0, 28.25), (0, 28.25)], 0, 0, zt-.6, 'y', 30, 'grey'); rails(M, ring2(.95, 12, z=zt-.6), 28.25, closed=True, every=.6); pole(M, (0, 28.3, zt), (0, 39.9, zt-.35), table([(26, .3), (34, .27), (39.9, .2)])); pole(M, (0, 37.2, zt-.75), (0, 44.9, zt-1.0), table([(37, .09), (44.9, .05)])); [M.box(.4, .24, .9, 0, v, zt+.1, .04, 'grey') for v in (31.1, 33.9)]; basket(M, 0, 37.4, zt-.25, -1)
    setyard(M, 40.82, zt-.88, 2.7, .3); setyard(M, 44.56, zt-.98, 2.7, .3); [M.rod((-.3, v, zt-.9), (.3, v, zt-.9), .025, 5, 'grey') for v in (39.4, 40.0)]; M.rod((0, 31.1, zt-.4), (0, 34.6, -28.6), .075, 8, 'grey'); M.rod((0, 34.5, -28.5), (0, 37.4, zt-1.6), .016, 4, 'rail'); M.beam((0, 28.6, z), (0, 28.6, zt), .3, .3, 'grey')
    for v in (28.3, 26.4): M.rod((0, v, z+.5), (0, v, z+2.6), .05, 7, 'grey'); M.rod((-.5, v, z+2.3), (.5, v, z+2.3), .035, 6, 'grey'); [M.ring(.16, .025, s*.4, v, z+2.3, 'z', 14, 5, 'grey') for s in S_]
RING24 = [(math.sin(2*pi*i/28), math.cos(2*pi*i/28)) for i in range(28)]


# ---- along her side: the trunks, the ribs on her bulge, the boom on her step -------------------------------------------------------------------------------------------------
def sides(out, L, Yk, ME):
    F = P('Hull_Fittings'); out.append(F); H = lambda z, y: L.half(z, y); SH = L.sheer
    for s in S_:
        for z in range(58, -74, -11): z += .0; x0, x1 = H(z, .95), H(z, 2.3); F.tube([(s*(x0+.05), .9, z), (s*(H(z, 1.5)+.1), 1.5, z+.12), (s*(x1+.07), 2.35, z+.3)], .14, 10, 'grey'); F.box(.4, .2, .34, s*(x0+.06), .86, z, .04, 'grey')
        for z, y1 in ((38.4, 7.2), (-9.7, 8.9)):                                                    # the square trunks up her side
            xt = max(SEA.FE(z), ME(z))+.18; y0 = 1.75; F.tube([(s*(H(z, y0)+.18), y0, z), (s*(H(z, 3.4)+.22), 3.4, z), (s*xt, 4.6, z), (s*xt, y1, z)], 1, mat='grey', sq=(.6, .5)); F.box(.6, .3, .7, s*(H(z, y0)+.12), y0-.1, z, .05, 'dark'); F.beam((s*xt, y1, z), (s*(xt-.9), y1+.55, z), .6, .4, 'grey') if z > 0 else F.beam((s*xt, y1, z), (s*(xt-.35), y1+.9, z), .5, .6, 'grey')
        x = lambda z: ME(z)+.2; F.tube([(s*(x(z)), SH(z)+.28, z) for z in [lerp(36, 21, i/8) for i in range(9)]], .12, 10, 'wood'); [F.beam((s*(x(z)-.4), SH(z)+.1, z), (s*(x(z)+.1), SH(z)+.1, z), .1, .1, 'grey') for z in (34.5, 28.5, 22.5)]
        for z in (46.5, 24.6, -14.0, -47.0):
            v = 2.4
            while v < SH(z)-.2: F.tube([(s*(H(z, v)-.02), v, z-.2), (s*(H(z, v)+.11), v, z-.2), (s*(H(z, v)+.11), v, z+.2), (s*(H(z, v)-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in [70-6.5*i for i in range(21)]: F.tube([(s*(H(z, y)+.006), y, z) for y in (2.4, 3.2, 4.0)], .014, 4, 'grey')


# ---- what stands right aft: four round tubs set in a diamond, lockers round them ------------------------------------------------------------------------------------------
def stern(out, T4):
    F = P('Stern_Tubs'); out.append(F); F.crease = 28
    for x, z in T4:
        y = qd(x, z); F.lathe([(1.4, y-.05), (1.4, y+1.35), (1.44, y+1.37), (1.44, y+1.43), (1.35, y+1.43), (1.35, y+.3), (0, y+.3)], x, 0, z, 'y', 56, 'grey'); F.lathe([(1.5, y), (1.5, y+.06), (1.4, y+.08)], x, 0, z, 'y', 52, 'dark'); [F.beam((x+1.43*math.cos(t), y+.05, z+1.43*math.sin(t)), (x+1.43*math.cos(t), y+1.35, z+1.43*math.sin(t)), .05, .05, 'grey') for t in [2*pi*i/12 for i in range(12)]]; F.lathe([(.55, y+.3), (.55, y+.36), (0, y+.36)], x, 0, z, 'y', 24, 'grey')
        for a in (2.3, -2.3): F.push(T(x, y, z) @ RY(a)); F.box(.7, .6, .36, 0, .85, 1.64, .03, 'grey'); [F.rod((e, .55, 1.5), (e, 0, 1.75), .025, 5, 'grey') for e in (-.3, .3)]; F.pop()
    for x, z, a in ((1.7, -78.9, .2), (-1.8, -78.8, -.2), (3.6, -82.2, .6), (-3.6, -82.2, -.6), (2.2, -88.0, .6), (-2.2, -88.0, -.6)): ready_box(F, x, qd(x, z), z, 1.2, .6, .5, a)
    for s in S_: F.push(T(s*4.0, 0, -84.4) @ RY(-s*.2) @ T(0, 0, 84.4)); x = 0; F.box(.8, .1, 5.6, x, qd(5, -85)+.14, -84.6, .02, 'wood'); [F.cube(.84, .05, .07, x, qd(5, -85)+.22, -87.2+.43*i, 'wood') for i in range(13)]; [F.beam((x+e*.42, qd(5, -85)+.26, -87.4), (x+e*.42, qd(5, -85)+.26, -81.8), .05, .12, 'wood') for e in S_]; F.pop()


# ---- the round bays her 6-inch look out of: a low apron bowed out past her side before each, a shelf on it, the drum of the gun's shield behind -----------------------------------
def bays(out, CS):
    B = P('Casemate_Bays'); out.append(B); B.crease = 30
    for s in S_:
        for i, (w, z, r) in enumerate(CS):
            d = 1 if i < 4 else -1; o = [(9.0, 2.7), (11.3, 2.75), (12.35, 2.45), (13.0, 1.85), (13.3, 1.0), (13.36, .1), (13.36, -1.75), (9.0, -1.75)]; e = -1.3 if i == 5 else 0; o = [(max(9.0, x+e) if x > 9 else 9.0+e*.3, z+d*b) for x, b in o]; y = 5.02; q = side(o, s); q = q if area_(q) > 0 else q[::-1]
            body(B, [flat(q, lambda a, b: qd(min(abs(a), 12.6), b)-.3), flat(q, y)]); B.tube([(s*x, y, b) for x, b in o[1:7]], .04, 6, 'grey'); B.tube([(s*x, 4.5, b) for x, b in o[1:7]], .03, 5, 'grey')
            B.lathe([(.85, y), (.85, 6.5), (0, 6.5)], s*(w+e*.2-.9), 0, z-d*1.55, 'y', 32, 'grey')


# ---- her cables and what works them --------------------------------------------------------------------------------------------------------------------------------------
def foredeck(F):
    """Three cables, one from her port hawse and two from her starboard, each out of a boat-shaped pan, over its clamp to a holder on a raised bed and down under a bonnet; the capstan among them; the one
    breakwater, a wide V; the chocks right forward; an anchor home at each hawse."""
    u = lambda x, z, h=0.0: (x, fc(x, z)+h, z)
    for x0, z0, x1, z1 in ((2.0, 85.9, 1.75, 68.1), (-1.75, 87.1, -1.3, 67.5), (-3.3, 81.6, -3.9, 66.8)):
        at = lambda t: (lerp(x0, x1, t), lerp(z0, z1, t)); q = [u(*at(i/48), .2) for i in range(49)]; F.cable(q, .115); st = [u(*at(i/20), .022) for i in range(21)]; F.add([(x+.36, y, z) for x, y, z in st]+[(x-.36, y, z) for x, y, z in st[::-1]], [tuple(range(42))[::-1]], 'deck')
        x, y, z = u(x0, z0-.5); a = math.atan2(x1-x0, z1-z0)+pi; F.push(T(x, y, z) @ RY(a)); g = [(.56*math.sin(t)*(1-.25*math.cos(t)), 0, 2.0*math.cos(t)) for t in [2*pi*i/40 for i in range(40)]]; F.tube([(p, .07, r) for p, _, r in g], .11, 8, 'grey', closed=True); F.add([(p, .05, r) for p, _, r in g], [tuple(range(40))], 'grey'); F.add([(p, .05, r) for p, _, r in g], [tuple(range(40))[::-1]], 'grey'); F.lathe([(.3, .03), (.38, .1), (.3, .17), (.22, .1), (0, .08)], 0, 0, .75, 'y', 22, 'dark'); F.pop()
        for t in (.34, .62): x, y, z = u(*at(t)); [F.box(.1, .44, .5, x+e, y+.2, z, .02, 'grey') for e in (-.26, .26)]; F.cube(.64, .08, .24, x, y+.45, z, 'grey')
        x, y, z = u(x1, z1); body(F, [flat([(x-.85, z+1.7), (x+.85, z+1.7), (x+.95, z-.9), (x-.95, z-.9)], y-.05), [(x-.8, y+.1, z+1.6), (x+.8, y+.1, z+1.6), (x+.9, y+.3, z-.85), (x-.9, y+.3, z-.85)]]); F.lathe([(.8, .2), (.8, .34), (.62, .42), (.5, .5), (.47, .78), (.6, .9), (.84, .98), (.84, 1.12), (.66, 1.22), (0, 1.25)], x, y, z, 'y', 40, 'grey'); [F.beam((x+.49*math.cos(t), y+.45, z+.49*math.sin(t)), (x+.56*math.cos(t), y+.9, z+.56*math.sin(t)), .08, .08, 'grey') for t in [2*pi*i/6 for i in range(6)]]
        w = -1 if x1 < -2 else 1; xb, zb = x1+w*1.35, z1-.7; F.lathe([(.62, -.02), (.66, .08), (.5, .16), (.34, .16), (.3, .05), (0, .05)], *u(xb, zb), 'y', 28, 'grey'); F.cable([(lerp(x+w*.5, xb, i/8), lerp(y+.85, fc(xb, zb)+.1, (i/8)**1.6), lerp(z-.2, zb, i/8)) for i in range(9)], .115)
    x, y, z = u(.25, 72.3); F.lathe([(1.15, -.02), (1.15, .08), (.95, .14), (.72, .2), (.52, .36), (.46, .74), (.54, .94), (.86, 1.04), (.86, 1.24), (.66, 1.34), (.2, 1.38), (0, 1.38)], x, y, z, 'y', 40, 'grey'); [F.beam((x+.48*math.cos(t), y+.34, z+.48*math.sin(t)), (x+.56*math.cos(t), y+.96, z+.56*math.sin(t)), .09, .09, 'grey') for t in [2*pi*i/8 for i in range(8)]]; F.lathe([(.16, 0), (.16, .5), (.26, .56), (.26, .68), (0, .7)], *u(1.0, 70.6), 'y', 18, 'grey')
    from ironduke import bitts_
    bitts_(F, .1, fc(.1, 81.2), 81.2, pi/2 if 0 else 0, .9); F.box(1.0, .5, 2.6, .3, fc(.3, 77.6)+.25, 77.6, .05, 'grey'); F.box(1.1, .06, 2.7, .3, fc(.3, 77.6)+.52, 77.6, .02, 'grey'); ready_box(F, -.1, fc(0, 75.0), 75.0, .8, .6, .6, .2)
    for s in S_:
        q = [(0, 62.3), (4.4, 60.3), (8.95, 57.9)]; p = S(s, q); F.wall(p if s < 0 else p[::-1], lambda x, z: fc(x, z)-.05, lambda x, z: fc(x, z)+lerp(1.15, .75, abs(x)/9), .07); F.tube([(x, fc(x, z)+lerp(1.15, .75, abs(x)/9), z) for x, z in p], .05, 6, 'grey')
        for t in [(i+.5)/9 for i in range(9)]: x, z = lerp(0, 8.95, t), lerp(62.3, 57.9, t); plate3(F, [(s*x, fc(x, z)+.85, z), (s*(x-.3), fc(x, z), z-.85), (s*x, fc(x, z), z)], .06)
        # the open chock right forward, the smaller one abaft it; the mouth of the hawse, her anchor in it
        x, z = .98, 90.5; y = fc(x, z); F.push(T(s*(x+.12), y, z) @ RY(s*.42)); F.tube([(0, .02, 1.3), (.06, .22, .8), (.1, .62, .35), (.1, .7, 0), (.1, .62, -.35), (.06, .22, -.8), (0, .02, -1.3)], .13, 10, 'grey'); F.box(.3, .12, 2.7, 0, .03, 0, .04, 'grey'); F.pop()
        za, ya = 87.3, 5.75; xa = SEA.face(za, ya); tr.anchored(F, T(s*(xa+.02), ya, za) @ RY(s*SEA.yaw_(za)) @ RX(.16), -s*1.05)
        F.lathe([(.5, -.12), (.52, .06), (.4, .1), (.36, -.05)], s*3.6 if 0 else s*(SEA.FE(82.4)-.1), fc(3, 82.4)+.45, 82.4, 'x', 22, 'grey')
