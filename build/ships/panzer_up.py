# Admiral Graf Spee and Admiral Scheer (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The upperworks of the Admiral Graf Spee and the Admiral Scheer, traced off the owner's pictures of them (2 Jan 2027):
a camera was solved for each picture off where her guns, ends and masts stand, and every place and height below was read through them. Her forecastle
house with the open bridge bent round its front and the low conning house with the long rangefinder on it; the three hooded directors on their flared
feet; the tall wedge of her tower with its lapped plates, its wings, the lamps' tongue before it and the drum of her rangefinder over the foretop; the
pole mast held off it astern; her funnel under its flat black cap, the lamps' gallery round it; her cranes, her boats, the after house with the second
drum; the house let in under the break of her deck and the covered tubes. The two ships share all of it but their turrets and their light guns.
Outlines run up her port side from aft to forward. Metres: z from her middle, y from her waterline."""
from common import *
from usn_cruiser import pole, yard_on
from usn_battleship import side
from kriegsmarine import *
import random
import bismarck as bk, faceout
from kitship import turn_out
from bismarck import footband, shield, wall_at, capstan
from hipper_up import nose, both, grow, lay, ease, port_, fit, launch_, white_, hull_port, settled, near_, smooth_, sheet_, rim as rim_, sights, buoy, hose_, louvres, raftrack, ladder_, fo, km_drum
on = MD = ME = K_ = FR = L = LAMPS = TT = UP = None                                        # lent by panzer.py
def lend(m): globals().update({k: m[k] for k in ('on', 'MD', 'ME', 'K_', 'FR', 'L', 'LAMPS', 'TT', 'UP')})


X_ = lambda s: 'x+' if s > 0 else 'x-'
ZB, ZE, WE = -55.0, -60.1, 5.0                                                          # the break, the end of the house under it, its half-breadth
DF, DM = 8.1, 7.6                                                                       # her forward deck in red, her superstructure deck abaft it
BF = 8.72                                                                               # the floor of her open bridge
W1, W2, LS, FT, RF, RH = 11.45, 14.15, 18.5, 22.0, 23.9, 26.49                          # the lower and upper wings, the lamps' tongue, the foretop, its roof, the rangefinder's upper house
FL, FC = 15.1, 18.09                                                                    # the lamps' gallery on her funnel, the underside of its cap
CAT = (0, 9.76, -13.5)
def da(x, z): return lerp(7.68, 8.17, max(0, min(1, (-18.5-z)/16)))                     # her after house's deck, which rises aft
def ring_(x, z, r, n=40, a0=0.0, a1=2*pi): return [(x+r*math.sin(a), z+r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]
def whole(h): return h+[(-x, z) for x, z in h[1:-1][::-1]]
def lugs(p, x, y, z, a, n=4, w=.34, r=.028): [p.lathe([(r, 0), (r*.8, r), (0, r*1.15)], x+math.cos(a)*(i-(n-1)/2)*w, y, z-math.sin(a)*(i-(n-1)/2)*w, 'z', 6, 'grey') for i in range(n)]


def rim(p, pts, y0, y1, flare=0.0, every=1.3):
    "a bulwark; one whose top runs on a slope gets its plate, its stiffeners and its rolled edge here"
    if not callable(y1): return rim_(p, pts, y0, y1, flare, every=every)
    p.wall(pts, y0, y1, .045); p.tube([(x, y1(x, z), z) for x, z in pts], .04, 6, 'grey')
    for (a, b), (c, d) in zip(pts, pts[1:]):
        n = max(1, round(math.dist((a, b), (c, d))/every))
        for i in range(n): x, z = lerp(a, c, (i+.5)/n), lerp(b, d, (i+.5)/n); p.beam((x, y0, z), (x, y1(x, z), z), .075, .05, 'grey')


def win(p, y, a, b, t, sg, w=.5, h=.46, flap=True):
    "one of the small square windows with its plate hinged down under it"
    with p.at(wall_at(p, y, [a, b], 0, t, sg)):
        p.box(w+.09, h+.09, .04, 0, 0, 0, .012, 'grey'); p.cube(w, h, .02, 0, 0, .022, 'glass')
        if flap: p.box(w*.98, h*1.02, .035, 0, -h-.14, .01, .012, 'grey'); p.ring(w*.26, .013, 0, -h-.14, .035, 'z', 14, 4, 'grey'); [p.cube(.05, .07, .05, e*w*.3, -h/2-.09, .03, 'dark') for e in (-1, 1)]


def director(p, x, y0, y1, z, yaw=0.0):
    """One of her three stabilised directors: a skirt of plate on ribs, the two rolled rings of its roller path, a drum, and over it the tall hood with its
    corners cut, a stub with its glass out of either cheek, a ladder up its face and a rail over the roof. y0 its foot, y1 the hood's top."""
    H = y1-y0; v = lambda t: y0+H*t; M_ = T(x, 0, z) @ RY(yaw)
    with p.at(M_):
        p.lathe([(1.42, v(0)-.03), (1.4, v(.02)), (.98, v(.21)), (.98, v(.23))], ax='y', seg=40, mat='grey'); [(p.push(RY(k*pi/5+.2)), p.side([(.98, v(.2)), (1.0, v(.2)), (1.44, v(.01)), (1.38, v(.01))], .045, 0, mat='grey'), p.pop()) for k in range(10)]
        p.lathe([(.98, v(.22)), (1.26, v(.235)), (1.3, v(.255)), (1.3, v(.285)), (1.14, v(.3)), (1.1, v(.33)), (1.2, v(.345)), (1.2, v(.375)), (1.0, v(.385)), (.98, v(.39))], ax='y', seg=44, mat='smooth'); p.lathe([(.98, v(.385)), (.98, v(.52))], ax='y', seg=44, mat='smooth'); p.ring(1.0, .03, 0, v(.525), 0, 'y', 40, 5, 'grey')
        o = [(.62, -1.02), (1.02, -.62), (1.02, .55), (.62, .98)]; m = mirror(o); r = lambda k, u: lay([(a*k, b*k) for a, b in m], u); c = [(a/max(1e-6, math.hypot(a, b))*1.0, b/max(1e-6, math.hypot(a, b))*1.0) for a, b in m]
        p.loft([lay(c, v(.515)), lay(c, v(.66)), r(1.0, v(.7)), r(1.03, v(.96)), r(.97, v(1.0))], 'grey'); [p.tube(r(1.035, v(u)), .016, 4, 'grey', closed=True) for u in (.71, .955)]
        for a, b in ((.5, .5), (.5, -.5), (-.5, .5), (-.5, -.5)): p.lathe([(.13, 0), (.13, .035), (.08, .05), (0, .05)], a, v(1.0), b, 'y', 14, 'grey')
        p.tube([(-.5, v(1.0), .1), (-.32, v(1.0)+.38, .1), (.1, v(1.0)+.5, .1), (.42, v(1.0)+.1, .1)], .018, 5, 'rail')
        for k in range(8): u = lerp(.42, .94, k/7); p.cube(.3, .06, .05, 0, v(u), 1.06, 'grey'); p.cube(.3, .2, .02, 0, v(u)+.13, 1.0 if u > .66 else 1.005, 'black')
        for q in (-1, 1): p.tube([(q*.17, v(.4), 1.07), (q*.17, v(.95), 1.07)], .02, 5, 'grey')
        for q in (-1, 1):
            p.cyl(.16, .52, q*1.24, v(.8), .1, 'x', 20, .03, 'smooth'); p.cyl(.2, .16, q*1.46, v(.8), .1, 'x', 20, .03, 'smooth'); p.cyl(.11, .24, q*1.46, v(.8), .3, 'z', 14, .02, 'smooth'); p.cyl(.085, .02, q*1.46, v(.8), .43, 'z', 12, 0, 'glass'); p.box(.34, .4, .05, q*.62, v(.82), .97, .02, 'grey', RY(q*.75)); p.push(T(q*.84, v(.84), .79) @ RY(q*.75)); p.cube(.3, .22, .03, 0, 0, .02, 'black'); p.pop()
        p.push(T(0, v(.66), -1.02) @ RY(pi)); p.door(0, 0, 0, 'z+', .5, H*.28); p.pop()


def reel_(p, x, y, z, a, r=.5, w=.9, mat='wood'):
    "rope on a drum between two spoked wheels, on splayed feet"
    with p.at(T(x, y, z) @ RY(a)):
        p.cyl(r, w, 0, r*1.35, 0, 'x', 30, .02, mat); [p.ring(r+.01, .016, w*(k-3.5)/8, r*1.35, 0, 'x', 28, 4, 'canvas') for k in range(8)]
        for q in (-1, 1): p.ring(r*1.25, .032, q*(w/2+.05), r*1.35, 0, 'x', 26, 5, 'grey'); [p.rod((q*(w/2+.05), r*1.35, 0), (q*(w/2+.05), r*1.35+math.cos(e)*r*1.22, math.sin(e)*r*1.22), .022, 5, 'grey') for e in [2*pi*k/6 for k in range(6)]]; [p.beam((q*(w/2+.1), r*1.35, 0), (q*(w/2+.12), 0, e), .07, .08, 'grey') for e in (-r*.9, r*.9)]


def fish_(p, x, y, z, a=0.0):
    "a paravane on its crutches: a round nosed body, the one broad plane stood on edge through it, the small tail"
    with p.at(T(x, y, z) @ RY(a) @ Matrix.Scale(.9, 4)):
        p.lathe([(0, 1.35), (.16, 1.28), (.27, 1.08), (.3, .8), (.27, .1), (.18, -.75), (.1, -1.25), (0, -1.3)], ax='z', seg=22, mat='smooth'); p.box(.07, 1.75, .42, 0, .22, .35, .02, 'smooth', RX(-.24)); p.box(.62, .05, .3, 0, 0, -1.1, .015, 'smooth'); p.box(.05, .55, .3, 0, .05, -1.1, .015, 'smooth'); p.ring(.24, .022, 0, 0, 1.2, 'z', 20, 4, 'grey'); [p.beam((e, -.5, c), (0, -.24, c), .07, .08, 'grey') for c in (-.5, .7) for e in (-.24, .24)]


def chest(p, x, y, z, w=1.3, h=.8, d=.8, a=0.0, mat='canvas'):
    "a locker for her light guns' charges: a shallow lid, straps, clips"
    with p.at(T(x, y, z) @ RY(a)): p.box(w, h, d, 0, h/2+.05, 0, .03, mat); p.box(w+.07, .1, d+.07, 0, h+.03, 0, .03, mat); [p.cube(.05, h*.9, .02, e*w*.3, h/2+.05, d/2+.005, 'grey') for e in (-1, 1)]; [p.cube(.09, .08, .05, e*w*.3, h-.05, d/2+.02, 'dark') for e in (-1, 1)]; [p.cube(.1, .06, d*.9, e*w*.36, .03, 0, 'dark') for e in (-1, 1)]


def smoke_(p, x, y, z):
    "a smoke float stood on its end"
    p.lathe([(.27, 0), (.3, .05), (.3, .84), (.24, .95), (.13, 1.0), (.13, 1.1), (.17, 1.12), (.17, 1.22), (0, 1.24)], x, y, z, 'y', 18, 'grey'); [p.ring(.302, .016, x, y+v, z, 'y', 18, 4, 'grey') for v in (.16, .45, .74)]; p.cube(.78, .05, .78, x, y+.025, z, 'dark')


# ---- her guns ------------------------------------------------------------------------------------------------------------------------------------
def rows28(round_):
    """Her turret's skin, station by station from its tail to its face: z, half-breadth, the knee's height, the crown's height and its half-breadth."""
    if round_: return [(-7.95, 2.2, 1.75, 2.9, 1.5), (-7.7, 3.0, 1.8, 3.02, 1.8), (-7.0, 3.95, 1.86, 3.17, 2.2), (-6.0, 4.62, 1.9, 3.32, 2.45), (-4.8, 4.92, 1.9, 3.43, 2.6), (-3.2, 5.0, 1.9, 3.5, 2.7), (-1.6, 5.0, 1.88, 3.5, 2.8), (-.4, 4.97, 1.86, 3.38, 2.95), (2.0, 4.85, 1.76, 2.66, 3.2), (3.6, 4.68, 1.66, 2.13, 3.4), (4.6, 4.45, 1.56, 1.78, 3.5), (5.0, 4.2, 1.5, 1.62, 3.5)]
    return [(-7.95, 2.35, 1.75, 3.0, 1.6), (-5.9, 4.85, 1.9, 3.32, 2.75), (-4.0, 4.95, 1.92, 3.44, 2.85), (-.7, 4.95, 1.88, 3.44, 2.95), (4.45, 4.75, 1.54, 1.8, 3.3), (4.62, 4.72, 1.5, 1.66, 3.35)]


def horn(b, x, y, z):
    "the blast bag's tongue, laced back up over the roof over each gun"
    R = []
    for t, w, h, v, u in ((-.15, .5, .5, -.45, 1.15), (0, .5, .5, -.05, .9), (.2, .44, .44, .2, .45), (.45, .38, .38, .42, -.1), (.7, .41, .28, .68, -.7), (.88, .44, .18, .9, -1.2), (.96, .36, .12, 1.0, -1.45), (1, .16, .05, 1.04, -1.58)):
        lean = lerp(1.1, .32, min(1, t*1.6)); R.append([(x+w*math.cos(a), y+v+h*math.sin(a)*math.cos(lean), z+u+h*math.sin(a)*math.sin(lean)) for a in [2*pi*k/16 for k in range(16)]])
    b.loft(R, 'smooth')


def turret28(b, g, round_=True):
    """The 28 cm triple, Drh LC/28: her slab sides low on the ring, the dark crown swelling aft over them, the long rangefinder's ears hung on its flanks,
    white canvas at each gun with a tongue laced back over the roof. The Graf Spee's is drawn out smooth and round, the Scheer's of flat plates."""
    UPB = .5; b.push(T(0, UPB, 0)); g.push(T(0, UPB, 0)); F = .3; S = rows28(round_); foot = lambda z: F+(.5*max(0, (-5.4-z)/2.55)**1.4 if round_ else 0); N = 7 if round_ else 1; ty, tz, Lg = 1.22, 2.5, 12.05
    def half(s):
        z, w, k, h, r = s; arc = [(w-(w-.0)*(1-math.cos(pi/2*t))**1.0, k+(h-k)*math.sin(pi/2*t)**.92) for t in [i/N for i in range(1, N+1)]] if round_ else [(r, h)]
        return [(w, foot(z), z), (w, k, z)]+[(x, y, z) for x, y in arc]
    R = [half(s) for s in S]; n = len(R[0])
    for q in (1, -1):
        V = [(q*x, y, z) for r in R for x, y, z in r]
        for lo, hi, mat in ((0, 1, 'grey'), (1, n-1, 'slate')): b.add(V, [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) if q < 0 else (i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1) for i in range(len(R)-1) for j in range(lo, hi)], mat)
        if not round_: b.tube([(q*x, y+.004, z) for x, y, z in [r[1] for r in R]], .02, 5, 'grey'); b.tube([(q*(w+.002-.16), k+.13, z) for z, w, k, h, r in S[1:-1]], .012, 4, 'grey')
    if not round_: V = [(e*r, h, z) for z, w, k, h, r in S for e in (1, -1)]; b.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] for i in range(len(S)-1)], 'slate')
    def cap(r, mat, fore): P_ = r+[(-x, y, z) for x, y, z in r[::-1] if abs(x) > 1e-6]; b.add(P_, [tuple(range(len(P_))) if fore else tuple(range(len(P_)))[::-1]], mat)
    cap(R[0], 'grey', False)
    # her face: it leans back a little, a dark port at each gun
    z1, w1, k1, h1, r1 = S[-1]; e = .45; fr = [(w1-.06, F, z1+e), (w1, k1-.02, z1+.02)]; cap(fr+[(r1, h1, z1)] if not round_ else fr, 'grey', True); [b.add([(q*w1, k1, z1), (q*w1, F, z1), (q*(w1-.06), F, z1+e)], [(0, 1, 2), (2, 1, 0)], 'grey') for q in (1, -1)]
    if round_: b.add([(w1, k1, z1)]+[(x, y, z) for x, y, z in R[-1][2:]]+[(-x, y, z) for x, y, z in R[-1][2:-1][::-1]]+[(-w1, k1, z1)], [tuple(range(2*(n-2)+1)), tuple(range(2*(n-2)+1))[::-1]], 'grey')
    b.add([(w, foot(z), z) for z, w, *_ in S]+[(-w, foot(z), z) for z, w, *_ in S[::-1]], [tuple(range(2*len(S))), tuple(range(2*len(S)))[::-1]], 'dark')
    up = lambda x, z: next((lambda u, a, c: (lambda w, k, h, r: (k+(h-k)*math.sin(math.acos(max(0, min(1, abs(x)/w))))**.92 if round_ else (h if abs(x) < r else lerp(h, k, (abs(x)-r)/(w-r)))))(*(lerp(a[j], c[j], u) for j in (1, 2, 3, 4))))((z-a[0])/(c[0]-a[0]), a, c) for a, c in zip(S, S[1:]) if a[0] <= z <= c[0])
    # the shelf round her ring, the long locker on it, the ring itself
    b.lathe([(0, -.78), (5.1, -.78), (5.1, -.66), (5.04, -.64), (5.04, -.12), (5.3, -.06), (5.42, .0), (5.42, .14), (5.2, .2), (5.0, .3), (0, .3)], ax='y', seg=80, mat='grey')
    X = (-1.95, 0, 1.95)
    for q in (1, -1):
        b.lathe([(0, -.9), (.13, -.88), (.16, -.8), (.16, 2.1), (.13, 2.2), (0, 2.22)], q*5.14, .62, 0, 'z', 14, 'grey'); [b.beam((q*5.14, .2, c), (q*5.14, .5, c), .05, .07, 'grey') for c in (-.5, .6, 1.8)]
        # the ears: smooth boxes let into the crown, their glasses behind two flaps looking ahead
        za, zc = -5.55, -2.35; sec = lambda x, d: [(q*x, 1.74+d, zc-d), (q*x, 3.0-d, zc-d), (q*x, 3.16-d, zc-.2-d), (q*x, 3.16-d, za+.9), (q*x, 2.9-d, za+.25+d), (q*x, 2.1, za+d), (q*x, 1.74+d, za+.3+d)]
        L_ = [sec(3.0, 0), sec(4.95, 0), sec(5.15, .08), sec(5.2, .24)]; b.loft(L_ if q > 0 else [s[::-1] for s in L_], 'grey'); b.add([(q*x, 3.17, z) for x, z in ((3.0, zc-.18), (5.0, zc-.18), (5.0, za+.95), (3.0, za+.95))], [(0, 1, 2, 3) if q < 0 else (3, 2, 1, 0)], 'slate')
        b.box(.9, .9, .05, q*4.25, 2.48, zc+.02, .02, 'grey'); b.cube(.24, .74, .03, q*4.2, 2.48, zc+.045, 'black'); [b.box(.24, .82, .1, q*4.2+a, 2.48, zc+.08, .03, 'smooth') for a in (-.3, .3)]
        # her periscope in its socket, the ladder up her flank and on over the crown, a grab, the hood on her tail
        x, z = 3.9, .55; y = up(x, z); b.lathe([(.26, -.5), (.26, .1), (.22, .2), (.2, .5), (.2, .74), (0, .78)], q*x, y-.04, z, 'y', 18, 'grey'); b.cube(.24, .16, .03, q*x, y+.56, z+.19, 'black'); b.loft([[(q*x+.3*k*math.cos(a), y+.1-.34*t+.0, z-.1+.3*k*math.sin(a)) for a in [2*pi*i/12 for i in range(12)]] for t, k in ((0, .9), (.6, 1), (1, .5))], 'grey')
        w = 4.97; z = -1.75; b.rungs(q*w, F+.12, 1.85, z, X_(q), .42, .28, .1); [b.tube([(q*x, up(x, z)+.07, z+e) for x in (4.9, 4.4, 3.7, 2.9)], .018, 5, 'rail') for e in (-.21, .21)]; [b.rod((q*x, up(x, z)+.07, z-.21), (q*x, up(x, z)+.07, z+.21), .014, 4, 'rail') for x in (4.7, 4.4, 4.1, 3.8, 3.5, 3.2, 2.95)]
        if not round_: b.tube([(q*(w-.33*t), up(w-.33*t, 0)+.02, z) for t, z in ((.5, -6.0), (.5, 0), (.5, 4.0))], .012, 4, 'grey')
        zt, xt = (-7.1, 3.35) if round_ else (-6.95, 3.3); b.push(T(q*xt, 0, zt) @ RY(q*(pi/2+.75))); b.lathe([(.36, .55), (.36, 1.55), (.3, 1.72), (0, 1.78)], 0, 0, .0, 'y', 18, 'grey'); b.pop()
    for x in X:
        slot(b, x, .5, [(F+.02, z1+e), (k1, z1+.03), (h1+.02, z1-.02)], .05, .24, .024, 'black'); horn(b, x, 1.62, 5.05)
        boot(g, x, ty, 4.35, 7.55, .43, [(0, .56, .95, .72), (.16, .62, .86, .78), (.4, .68, .66, .82), (.68, .62, .52, .74), (.9, .5, .47, .52), (1, .45, .45, .45)], 'smooth')
        barrel(g, x, ty, tz, [(.44, 1.2), (.44, 7.1), (.45, 7.12), (.45, 7.26), (.38, 7.3), (.34, 9.6), (.25, 11.7)], .1415, Lg, 28); g.ring(.455, .016, x, ty, tz+7.19, 'z', 28, 4, 'grey')
    for x in (-.98, .98): b.push(T(x, 1.14, z1+.2) @ RX(-math.atan2(e, k1-F))); b.box(.62, .62, .07, 0, 0, .0, .02, 'grey'); b.cube(.3, .2, .03, .0, .04, .035, 'black'); b.cube(.38, .03, .1, 0, .17, .05, 'grey'); b.pop()
    for z in (-7.0,): b.push(T(0, foot(S[0][0])+.02, S[0][0]) @ RY(pi)); b.door(0, .1, 0, 'z+', .7, 1.2); b.pop()
    b.pop(); g.pop(); return ty+UPB, tz


def tub_guns(b):
    "the pair of open tubs the Scheer's turrets were given: white inside, built on a low ring, a locker hung on the back of each"
    for q in (1, -1):
        x, z, y = q*2.3, -3.9, 3.88; r = 1.62; b.lathe([(1.3, -.5), (1.3, .1), (r, .16), (r, .24), (0, .24)], x, y, z, 'y', 36, 'grey')
        for k, m, n_ in ((1, 'smooth', 1), (.975, 'smooth', -1)): P_ = [[(x+r*k*math.sin(a), y+v, z+r*k*math.cos(a)) for a in [lerp(.3, 2*pi-.3, i/30) for i in range(31)]] for v in (.2, 1.12)]; sheet_(b, P_ if n_ > 0 else P_[::-1], m)
        b.tube([(x+r*math.sin(a), y+1.12, z+r*math.cos(a)) for a in [lerp(.3, 2*pi-.3, i/30) for i in range(31)]], .03, 5, 'smooth'); [b.cube(.07, .07, .07, x+r*1.02*math.sin(a), y+v, z+r*1.02*math.cos(a), 'grey') for a in [lerp(.3, 2*pi-.3, i/20) for i in range(21)] for v in (.3, 1.0)]
        for e in (-.5, .5): b.push(T(x, 0, z) @ RY(pi+e*.72)); b.box(.72, .95, .36, 0, y+.68, r+.2, .03, 'grey'); [b.cube(.56, .03, .03, 0, y+v, r+.4, 'dark') for v in (.45, .7, .95)]; b.beam((0, y-.3, r+.15), (0, y+.2, r+.15), .08, .1, 'grey'); b.pop()


def turret28s(b, g): t = turret28(b, g, False); tub_guns(b); return t


def six(b, g):
    """The 15 cm C/28 behind her tall shield: a broad face that leans back to a knee over the gun, a roof that climbs from it to a short flat top, sides of one
    plate each with their upper edge cut in to meet it; the gun in a rounded slot between two sighting ports; open behind, her crew's floor standing out."""
    ty, tz, Lg = 1.82, .2, 6.75
    zf = lambda v: lerp(1.52, .62, (v-.04)/2.84)
    # half of her outline at each of five places from her face to the after lip of her roof: foot, top of the side, two turns of the shoulder, edge of the roof, its middle
    sec = [[(1.05, .04, 1.52), (.97, 2.28, .806), (.945, 2.52, .73), (.87, 2.7, .673), (.74, 2.79, .644), (0, 2.82, .635)], [(1.09, .04, .75), (1.0, 2.36, .3), (.975, 2.64, .25), (.9, 2.84, .2), (.76, 2.94, .18), (0, 2.97, .18)],
           [(1.14, .04, -.3), (1.06, 2.46, -.5), (1.03, 2.79, -.55), (.94, 3.02, -.6), (.78, 3.14, -.62), (0, 3.17, -.62)], [(1.17, .04, -1.2), (1.1, 2.53, -1.3), (1.06, 2.9, -1.4), (.96, 3.15, -1.5), (.78, 3.28, -1.55), (0, 3.31, -1.55)],
           [(1.19, .04, -1.95), (1.12, 2.55, -1.95), (1.08, 2.93, -2.2), (.97, 3.2, -2.42), (.78, 3.33, -2.5), (0, 3.36, -2.5)]]
    R = [[(-x, y, z) for x, y, z in h]+[(x, y, z) for x, y, z in h[-2::-1]] for h in sec]; N_ = [[(x*.95, y-.06*(y > 1), z-.05) for x, y, z in r] for r in R]
    sheet_(b, R[::-1], 'smooth'); sheet_(b, N_, 'dark'); n = len(R[0]); b.add(R[0], [tuple(range(n))[::-1]], 'smooth'); b.add(N_[0], [tuple(range(n))], 'dark'); b.tube(R[-1], .025, 5, 'grey'); b.tube(R[2][1:-1], .01, 4, 'grey')
    b.tube(R[0], .016, 5, 'smooth')
    for q in (1, -1):
        a = [(q*x, y, z) for x, y, z in ((1.19, .04, -1.95), (1.05, .04, 1.52))]; b.tube([a[0], a[1]], .03, 5, 'grey')
        for u in [k/9 for k in range(10)]: b.lathe([(.02, 0), (.016, .015), (0, .018)], *(lerp(a[0][k], a[1][k], .03+.94*u)+(q*.003 if k == 0 else .1 if k == 1 else 0) for k in range(3)), 'x' if q > 0 else '-x', 5, 'grey')
        b.tube([(q*1.1, 1.5, -.9), (q*1.2, 1.5, -.85), (q*1.14, 1.5, .1), (q*1.03, 1.5, .15)], .014, 5, 'rail')
        b.tube([(q*1.19, .12, -1.9), (q*1.0, .12, -2.6)], .04, 6, 'grey'); b.tube([(q*1.0, 2.7, -2.1), (q*1.0, .14, -2.6)], .025, 5, 'grey')
        b.push(T(q*.6, 1.95, zf(1.95)+.005) @ RX(-math.atan2(.9, 2.84))); b.box(.26, .5, .05, 0, 0, 0, .015, 'smooth'); b.cube(.17, .36, .03, 0, .02, .025, 'black'); b.lathe([(.08, 0), (.08, .1), (0, .12)], 0, -.2, .02, 'z', 12, 'smooth'); b.pop()
    slot(b, 0, .27, [(1.25, zf(1.25)), (2.55, zf(2.55))], .05, .16, .02, 'black')
    b.prism([(1.0, -2.6), (1.1, -1.0), (1.0, .9), (-1.0, .9), (-1.1, -1.0), (-1.0, -2.6)], .1, .15, 'dark')
    b.lathe([(0, -.02), (1.0, -.02), (1.0, .06), (.85, .1), (.62, .5), (.5, 1.3), (0, 1.3)], ax='y', seg=36, mat='grey')
    for q in (1, -1): b.side([(-.45, 1.1), (.5, 1.1), (.4, ty+.1), (-.25, ty+.1)], .1, q*.36, mat='grey'); b.handwheel(.2, q*.66, 1.35, -.9, ax='z', mat='dark', knob=False); b.rod((q*.7, .15, -1.3), (q*.7, .7, -1.3), .035, 7, 'grey'); b.box(.34, .06, .32, q*.7, .72, -1.3, .02, 'canvas')
    c = [[(x, ty+.74*math.sin(a), tz+.74*math.cos(a)) for x in (-.25, -.12, .12, .25)] for a in [lerp(-.75, 1.5, i/16) for i in range(17)]]; sheet_(g, c[::-1], 'smooth'); sheet_(g, [[(x, y-.02, z-.03) for x, y, z in r] for r in c], 'dark')      # the hood that closes the slot behind her gun
    g.box(.56, .6, .8, 0, ty, tz-1.55, .07, 'grey'); g.box(.34, .34, .14, 0, ty, tz-2.0, .04, 'dark'); g.lathe([(.14, -1.5), (.14, .5), (0, .5)], 0, ty+.4, tz, 'z', 12, 'grey'); g.beam((0, ty-.38, tz-2.3), (0, ty-.38, tz-1.2), .26, .06, 'grey')
    g.lathe([(0, .55), (.2, .56), (.235, .7), (.235, 1.05), (.21, 1.1), (.2, 1.5)], 0, ty, tz, 'z', 22, 'canvas'); barrel(g, 0, ty, tz, [(.19, -1.2), (.19, 2.3), (.18, 2.34), (.165, 3.9), (.125, 6.3)], .0746, Lg, 24)
    return ty, tz

def tubes_(b, g):
    """Her fourfold 53.3 cm bank under its weather house: a long white box of plate, round shouldered, stiffened with straps and studded with clips, which
    comes down over the tubes to their mouths; the four spoons stand out under its lip."""
    h, tz = tubes533(b, g, 4, False, 1.1); W = 1.92; H = 2.05
    def rg(z, w, top, k=1.0): return [(w*k, .3, z), (w*k, top*.5, z)]+[(w*k*math.cos(a)**.62 if a < pi/2-1e-6 else 0, top*.5+top*.5*k*math.sin(a)**.8, z) for a in [pi/2*i/7 for i in range(1, 8)]]
    S = [(-3.6, 1.5, 1.7), (-3.45, 1.78, 1.94), (-3.1, W, H), (-2, W, H), (-.6, W, H), (.8, W, H), (1.8, W*.985, 1.98), (3.2, W*.95, 1.78), (4.75, W*.9, 1.5)]; R = [rg(*s) for s in S]; n = len(R[0]); M_ = [r+[(-x, y, z) for x, y, z in r[:-1][::-1]] for r in R]; N = 2*n-1
    for k, mat, out in ((0, 'smooth', 1), (.03, 'dark', 0)): V = [(x*(1-k), y-k, z) for r in M_ for x, y, z in r]; b.add(V, [((i*N+j, (i+1)*N+j, (i+1)*N+j+1, i*N+j+1) if out else (i*N+j, i*N+j+1, (i+1)*N+j+1, (i+1)*N+j)) for i in range(len(S)-1) for j in range(N-1)], mat)
    b.add(M_[0], [tuple(range(N))[::-1]], 'smooth'); b.add([(x, max(y, 1.2), z-.06) for x, y, z in M_[-1]], [tuple(range(N))], 'dark')
    for z, w, t in ((-3.1, W, H), (-2, W, H), (-.6, W, H), (.8, W, H), (1.8, W*.985, 1.98), (3.2, W*.95, 1.78), (4.75, W*.9, 1.5)): q = rg(z, w+.008, t+.008); b.tube(q+[(-x, y, z_) for x, y, z_ in q[:-1][::-1]], .024, 5, 'smooth'); [b.lathe([(.03, 0), (.03, .03), (0, .035)], x, y, z+.16, 'y', 6, 'grey') for x, y, _ in q[3:8:2]]; [b.lathe([(.03, 0), (.03, .03), (0, .035)], -x, y, z+.16, 'y', 6, 'grey') for x, y, _ in q[3:8:2]]
    for q in (1, -1):
        for v in (.34, 1.08): b.tube([(q*(w+.01), v*t/H, z) for z, w, t in S[2:]], .022, 5, 'smooth')
        for z in (-2.7, -1.3, .1, 1.3, 2.5): b.box(.05, .34, .5, q*(W*.985), .72, z, .02, 'smooth'); b.cube(.07, .07, .07, q*(W+.0), .95, z, 'grey')
        for z, x in ((-2.7, .9), (-1.3, .8), (.1, .9)): b.lathe([(.26, -.1), (.26, .05), (.2, .09), (0, .09)], q*x, H*.97, z, 'y', 18, 'smooth')
        b.push(T(q*1.0, .35, -3.55) @ RY(pi-q*.35)); b.door(0, 0, 0, 'z+', .62, 1.2); b.pop()
        for z in (-3.2, 0, 2.2, 4.3): b.beam((q*1.5, .0, z), (q*1.5, .34, z), .12, .12, 'grey') if abs(z) > 1 else None
    b.lathe([(.4, -.1), (.4, .1), (.3, .2), (0, .24)], 0, H, -.9, 'y', 22, 'smooth')
    return 1.12, tz


def outside(f, box=(-.4, 5, -9, 9, 6)):
    def made(b, g): t = f(b, g); turn_out(b); faceout.each([b], *box, step=.15, passes=2, tilts=(.05, .5, 1.1), ways=12); b.sided = True; return t
    return made


def pale(f):
    "a mounting of her navy's in her own light grey in place of its slate"
    def made(b, g):
        t = f(b, g)
        for p in (b, g):
            if 'slate' in p.mats: p.mats.append('smooth') if 'smooth' not in p.mats else None; k, n = p.mats.index('slate'), p.mats.index('smooth'); p.M[:] = [n if m == k else m for m in p.M]
        return t
    return made


KINDS_ = {'dp105p': (pale(flak105), 2), 'aa37p': (pale(flak37), 2), 'aa37mp': (pale(flak37m), 2), 'aa20p': (pale(flak20), 1), 'aa20qp': (pale(flak20q), 4), 't28v': (outside(turret28), 3), 't28q': (outside(turret28s), 3), 's15p': (outside(six), 1), 'tt4p': (outside(tubes_), 4)}


# ---- below her waterline, and on her side --------------------------------------------------------------------------------------------------------------
def underwater(out):
    from parts import bilge_keel, rudder
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/.3048
    K_.screws(K, [(3.1*m, FR(-54.5), 2.2*m, 3.36*m, FR(-79.0), 2.45*m, ((FR(-76.6), 1.7*m, 3.15*m),), 9.0)])
    for sg in (1, -1):                                                                  # a fin of plate carries each shaft out to where it stands clear
        c = lambda z: (sg*lerp(3.1, 3.36, (z+54.5)/-24.5), lerp(2.2-7.95, 2.45-7.95, (z+54.5)/-24.5)); R = []
        for z in [lerp(-50, -66.0, i/14) for i in range(15)]:
            x, y = c(z); t = min(1, (-66.0-z)/-3.5); w = .1+.3*t; h = next((v for v in [y+.05*k for k in range(90)] if L.half(z, v) > abs(x)*.93), y+1.5)+.15; R.append([(x+w*.8, y, z), (x+w, h, z), (x-w, h, z), (x-w*.8, y, z), (x-w*.5, y-w*.6, z), (x+w*.5, y-w*.6, z)][::-1])
        K.loft(R, 'hull')
    rudder(K, [(-6.8, -78.9), (-5.2, -78.7), (-3.9, -78.5)], [(-6.8, -84.2), (-5.0, -84.9), (-3.15, -84.6)], .74, x=0); K.lathe([(.5, -3.9), (.5, -2.3)], 0, 0, -80.8, 'y', 20, 'hull')
    bilge_keel(K, L, -34, 46, y=lambda z: -5.9+.0009*abs(z-4)**1.8, d=.75)


def taper(p, pts, rs, mat='smooth', n=10):
    "a horn of steel: a round drawn along a line, its breadth changing as it goes"
    Q = [Vector(q) for q in pts]; R = []
    for i, (q, r) in enumerate(zip(Q, rs)): d = (Q[min(i+1, len(Q)-1)]-Q[max(i-1, 0)]).normalized(); u = d.cross(Vector((0, 1, .01))).normalized(); v = u.cross(d); R.append([tuple(q+u*r*math.cos(a)+v*r*math.sin(a)) for a in [2*pi*k/n for k in range(n)]])
    p.loft(R, mat)


def bower(p, sg, zc, yc, k=1.0):
    "one of her bower anchors drawn up into the shallow pocket in her flare, a rolled lip all round it"
    at = lambda u, v, o=0.0: (sg*(L.half(zc-u*.030*k, yc-v*.0395*k)+o*k), yc-v*.0395*k, zc-u*.030*k); q = [(-54, -3), (-40, -20), (-4, -34), (14, -37), (22, -32), (50, -9), (52, 0), (46, 9), (18, 35), (6, 40), (-10, 36), (-44, 14)]
    for _ in range(2): q = [c for a, b in zip(q, q[1:]+q[:1]) for c in (tuple(lerp(e, f, .25) for e, f in zip(a, b)), tuple(lerp(e, f, .75) for e, f in zip(a, b)))]
    p.tube([at(u, v, .0) for u, v in q], .1, 8, 'grey', closed=True); g = [[at(u*h, v*h, .015) for u, v in q] for h in (1, .5, .02)]
    for a, b in zip(g, g[1:]): n = len(a); p.add(a+b, [(i, (i+1) % n, n+(i+1) % n, n+i)[::(1 if sg < 0 else -1)] for i in range(n)], 'dark')
    for r, l in (((.17, .2, .17, .05), ((-4, 22, .12), (-14, 2, .2), (-24, -10, .22), (-38, -9, .16))), ((.2, .2, .17, .05), ((-8, 14, .14), (-4, -6, .22), (3, -22, .22), (15, -33, .14))), ((.2, .22, .18, .05), ((-6, 24, .12), (12, 20, .22), (28, 11, .22), (47, -1, .14))), ((.17, .18, .12, .04), ((-8, 24, .12), (0, 28, .2), (6, 33, .18), (12, 38, .12)))): taper(p, [at(*c) for c in l], [e*k for e in r])
    a, b = at(-12, 19, .2), at(11, -1, .1); p.beam(a, b, .3*k, .26*k, 'smooth'); taper(p, [at(-24, 8, .1), at(-20, 20, .18), at(-8, 27, .18)], [e*k for e in (.16, .3, .2)])


CREST = True                                                                             # the Graf Spee's arms on her bow; her sister had none
def crest(p):
    "the arms of the Counts Spee either side of her stem: quartered, red cocks on silver and red lozenges on gold"
    for sg in (1, -1):
        at = lambda u, v, o=.03: (sg*(L.half(91.55-u, 5.35-v)+o), 5.35-v, 91.55-u); f = lambda c: c if sg < 0 else c[::-1]
        def patch(u0, u1, v0, v1, mat, o=.03, n=4): W = [at(lerp(u0, u1, i/n), lerp(v0, v1, j/n), o) for i in range(n+1) for j in range(n+1)]; p.add(W, [f((i*(n+1)+j, (i+1)*(n+1)+j, (i+1)*(n+1)+j+1, i*(n+1)+j+1)) for i in range(n) for j in range(n)], mat)
        for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
            u, v = .68*i, .83*j; gold = (i+j) % 2; patch(u, u+.68, v, v+.83, 'yellow' if gold else 'white')
            if gold: [p.add([at(u+c, v+d-.13, .04), at(u+c+.09, v+d, .04), at(u+c, v+d+.13, .04), at(u+c-.09, v+d, .04)], [f((0, 1, 2, 3))], 'red') for c, d in ((.2, .27), (.48, .27), (.34, .56))]
            else: o = [(.14, .24), (.22, .16), (.3, .24), (.3, .38), (.42, .4), (.46, .2), (.58, .24), (.58, .46), (.46, .58), (.4, .7), (.3, .7), (.3, .58), (.2, .5), (.2, .32)]; c = at(u+.32, v+.45, .04); q = [at(u+a, v+b, .04) for a, b in o]; p.add([c]+q, [f((0, k+1, (k+1) % len(q)+1)) for k in range(len(q))], 'red')


R_ = lambda x0, x1, z0, z1: [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]


# her scuttles as the picture of her side has them: where along her and how far under her deck edge
SCU = [(-90.4, 0.87), (-89.2, 0.95), (-87.5, 0.91), (-85.6, 0.96), (-82.7, 0.99), (-81.1, 0.95), (-78.4, 0.83), (-77.0, 0.85), (-75.8, 0.8), (-74.7, 0.76), (-73.3, 0.8), (-72.0, 0.76), (-70.4, 0.71), (-68.9, 0.67), (-67.8, 0.72), (-66.5, 0.67), (-65.3, 0.62), (-63.8, 0.63), (-62.7, 0.59), (-61.6, 0.56), (-53.7, 0.71), (-52.4, 0.7), (-51.0, 0.69), (-49.8, 0.68), (-48.7, 0.75), (-47.1, 0.73), (-45.4, 0.72), (-44.0, 0.7), (-42.5, 0.69), (-41.1, 0.76), (-39.6, 0.75), (-38.0, 0.73), (-36.7, 0.72), (-35.3, 0.71), (-34.1, 0.79), (-32.9, 0.78), (-32.1, 0.78), (-30.9, 0.77), (-29.5, 0.76), (-28.1, 0.76), (-26.7, 0.75), (-25.3, 0.75), (-24.1, 0.74), (-22.7, 0.73), (-21.4, 0.73), (-20.1, 0.81), (-18.5, 0.8), (-17.4, 0.8), (-16.2, 0.79), (-14.8, 0.78), (-13.6, 0.78), (-12.7, 0.77), (-11.5, 0.77), (-10.2, 0.76), (-9.0, 0.76), (-7.6, 0.75), (-6.5, 0.75), (-5.2, 0.74), (-3.6, 0.73), (-1.7, 0.73), (0.3, 0.81), (2.1, 0.73), (4.4, 0.73), (6.7, 0.73), (9.0, 0.74), (10.9, 0.74), (13.0, 0.75), (15.0, 0.76), (16.5, 0.77), (17.9, 0.77), (19.5, 0.7), (22.1, 0.72), (24.0, 0.73), (25.9, 0.74), (27.9, 0.76), (29.8, 0.78), (31.8, 0.82), (33.8, 0.85), (35.4, 0.8), (37.0, 0.83), (38.6, 0.87), (40.2, 0.82), (41.9, 0.87), (43.8, 0.93), (45.9, 0.91), (47.9, 0.89), (49.9, 0.95), (51.9, 0.92), (53.8, 0.97), (55.9, 1.02), (58.1, 1.0), (60.4, 1.07), (62.5, 1.05), (65.0, 1.14), (66.9, 1.12), (68.8, 1.11), (70.9, 1.19), (72.7, 1.16), (74.4, 1.22), (76.1, 1.19), (78.0, 1.25), (79.8, 1.13), (81.6, 1.18)]
SCL = [(-54.5, 2.81), (-53.6, 2.8), (-52.3, 2.79), (-50.9, 2.85), (-49.8, 2.84), (-48.6, 2.91), (-45.4, 2.87), (-43.5, 2.93), (-41.8, 2.92), (-40.0, 2.98), (-38.1, 2.96), (-36.2, 3.02), (-34.3, 3.01), (-32.6, 3.0), (-30.9, 2.99), (-29.0, 2.98), (-24.3, 3.03), (-22.8, 3.03), (-21.0, 3.02), (-19.0, 3.01), (-17.1, 3.0), (-15.0, 2.99), (-13.0, 2.98), (-10.9, 2.96), (-9.0, 2.95), (-6.8, 2.94), (-4.8, 2.93), (-2.6, 2.93), (-0.5, 2.92), (1.3, 2.92), (3.7, 2.92), (5.9, 2.85), (8.0, 2.85), (9.9, 2.85), (11.4, 2.86), (12.8, 2.87), (14.5, 2.88), (15.6, 2.88), (16.7, 2.81), (17.7, 2.82), (19.0, 2.82), (21.2, 2.84), (23.2, 2.86), (25.1, 2.87), (27.4, 2.89), (29.5, 2.83), (31.5, 2.86), (35.1, 2.93), (36.1, 2.95), (37.1, 2.97), (38.2, 2.99), (39.2, 3.02), (40.2, 3.04), (42.3, 3.1), (44.3, 3.16), (46.5, 3.15), (49.0, 3.24), (51.3, 3.3), (53.4, 3.28), (55.6, 3.35), (57.8, 3.42), (60.0, 3.5), (61.4, 3.55), (62.9, 3.6), (65.1, 3.69), (66.5, 3.66), (67.9, 3.72), (69.5, 3.78), (70.9, 3.75), (72.5, 3.82), (74.2, 3.79), (75.7, 3.85), (77.2, 3.81), (78.6, 3.77), (80.0, 3.82), (81.3, 3.77), (82.5, 3.81)]


def sides(out):
    F = P('Hull_Fittings'); out.append(F); FT_ = .3048; SH = L.sheer_at; F.tube([(0, y, L.z(L.stem((y-L.base)/FT_))+.02) for y in [lerp(-7.0, 6.2, i/22) for i in range(23)]], .08, 8, 'hull')
    up = [lerp(ZB, 92.3, i/110) for i in range(111)]; lo = [lerp(-92.4, ZB-.05, i/50) for i in range(51)]
    if CREST: crest(F)
    for sg in (1, -1):
        for zz in (up, lo): F.tube([(sg*(ME(z)-.02), SH(z)-.1, z) for z in zz], .115, 10, 'grey'); F.tube([(sg*(ME(z)-.24), MD(ME(z)-.24, z)+.03, z) for z in zz[2:-2]], 1, mat='grey', sq=(.07, .07))      # her deck edge rolled over in one long round
        for z, v in SCU+SCL: hull_port(F, L, sg, z, SH(z)-v, .2)
        for z in (72, 53.0, 42.9, 17.2, -18, -38.8, -46.2, -76.4):                                                                                                      # rungs up her side
            v = .5
            while v < SH(z)-.35: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        # the long boom lashed along her side, its collars and its claw
        y = lambda z: SH(z)-2.05; q = [(sg*(L.half(z, y(z))+.2), y(z), z) for z in [lerp(55.5, 41.4, i/10) for i in range(11)]]; F.tube(q, .1, 10, 'grey'); [F.lathe([(.16, -.1), (.19, 0), (.16, .1)], *q[i], 'z', 12, 'grey') for i in (0, 4, 8)]; [F.cube(.34, .1, .12, a-sg*.1, b-.14, c, 'grey') for a, b, c in q[1::3]]; x0, y0, z0 = q[-1]; [F.rod((x0, y0, z0), (x0+sg*.15, y0+e, z0-.9), .05, 6, 'grey') for e in (-.4, 0, .4)]
        x0 = L.half(-49.2, 3.4); F.tube([(sg*(x0+.05), 3.9, -48.4), (sg*(x0+.35), 3.0, -49.4), (sg*(x0+.1), 3.05, -51.4)], .06, 7, 'grey'); F.tube([(sg*(x0+.05), 3.9, -50.4), (sg*(x0+.35), 3.0, -49.4)], .05, 6, 'grey')
        # her anchors: one each bow in its hawse, a second abaft it to port; the lip a fat ring on the flare
        for z, v in (((84.6, 4.08), (88.3, 4.37)) if sg > 0 else ((84.6, 4.08),)): bower(F, sg, z, v)
        for z0 in (86.45, 82.6): [F.tube([(sg*(L.half(z0+e, v)+o), v, z0+e) for e, o in ((-.26, -.02), (-.26, .1), (.26, .1), (.26, -.02))], .016, 4, 'rail') for v in [5.1-.3*k for k in range(8)]]
        # her side falls in one sweep from her upper deck to her quarterdeck
        n = 16; pts = [(ZB+.02, SH(ZB))]+[(lerp(ZB, ZB-3.3, t), lerp(SH(ZB), L.main_y(ZB-3)+.02, 1-(1-t)**2.0)) for t in [i/n for i in range(1, n+1)]]; V = []
        for z, y_ in pts: V += [(sg*L.half(z, y_), y_, z), (sg*L.half(z, L.main_y(z)), L.main_y(z)-.02, z)]
        fs = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)]; F.add(V, [f if sg > 0 else f[::-1] for f in fs], 'grey'); V2 = [(x-sg*.06, y_, z) for x, y_, z in V]; F.add(V2, [f[::-1] if sg > 0 else f for f in fs], 'grey'); F.tube([V[2*i] for i in range(n+1)], .07, 7, 'grey')


def roller(p, sg, z):
    "a fairlead: two drums standing in a cast base at her deck edge"
    e = ME(z)-.42; a = math.atan2(ME(z+1)-ME(z-1), 2)
    with p.at(T(sg*e, on(e, z), z) @ RY(sg*a)):
        p.loft([lay(R_(-.24, .24, -.95, .95), -.03), lay(R_(-.24, .24, -.95, .95), .1), lay(R_(-.18, .18, -.85, .85), .16)], 'smooth')
        for q in (-.42, .42): p.lathe([(.19, .14), (.15, .22), (.15, .48), (.21, .56), (.21, .62), (0, .66)], 0, 0, q, 'y', 16, 'dark')
        for q in (-1, 1): p.side([(q*.9, .1), (q*.72, .6), (q*.56, .62), (q*.6, .1)], .3, 0, mat='smooth')


def forecastle(out):
    F = P('Forecastle'); out.append(F); X, Z = 2.2, 65.0
    for sg in (1, -1):
        # the cable comes up out of her, goes round its holder and runs forward through the breakwater to the hawse
        h, w = (sg*1.45, 86.6), (sg*1.75, 69.2); n = 34; F.cable([(lerp(h[0], w[0], i/n), on(1.6, lerp(h[1], w[1], i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)], .14)
        for e in (-.78, .78): F.cable([(sg*lerp(1.75+e*.3, X+e, i/8), on(2, lerp(68.9, Z, i/8))+.3, lerp(68.9, Z, i/8)) for i in range(9)], .13)
        F.cable([(sg*X+.8*math.cos(a), on(2, Z)+.3, Z-.8*math.sin(a)) for a in [pi*k/8 for k in range(9)]], .13)
        v = on(X, Z); q = side([(X-.75, Z-1.5), (X+.75, Z-1.5), (X+.95, Z-.5), (X+.5, Z+4.1), (X-.75, Z+4.1), (X-.95, Z-.5)], sg); F.prism(q, lambda a, b: on(a, b)-.04, lambda a, b: on(a, b)+.1, 'dark', bottom=False)
        F.loft([lay([(sg*1.6+.42*math.cos(a), 69.0+.55*math.sin(a)) for a in [-2*pi*k/16 for k in range(16)]], on(1.6, 69)+.05), lay([(sg*1.6+.36*math.cos(a), 69.1+.42*math.sin(a)) for a in [-2*pi*k/16 for k in range(16)]], on(1.6, 69)+.42), lay([(sg*1.6+.15*math.cos(a), 69.2+.2*math.sin(a)) for a in [-2*pi*k/16 for k in range(16)]], on(1.6, 69)+.56)], 'dark')
        F.lathe([(.95, .08), (.95, .16), (.7, .2), (.72, .45)], sg*X, v, Z, 'y', 32, 'dark')                # the holder: a waisted drum in white and her side's colour
        for k in range(20):
            a = 2*pi*k/20; b = 2*pi*(k+1)/20; q = lambda t, r, y: (sg*X+r*math.sin(t), v+y, Z+r*math.cos(t)); m = 'white' if k % 2 else 'red' if sg > 0 else 'green'
            for (r0, y0), (r1, y1) in (((.86, .42), (.76, .62)), ((.76, .62), (.78, .84)), ((.78, .84), (.92, .98))): F.add([q(a, r0, y0), q(b, r0, y0), q(b, r1, y1), q(a, r1, y1)], [(0, 1, 2, 3)], m)
        F.lathe([(.9, .96), (.98, 1.0), (.98, 1.14), (.86, 1.2), (.3, 1.24), (.26, 1.3), (0, 1.3)], sg*X, v, Z, 'y', 32, 'smooth'); F.lathe([(.72, .1), (.72, .44), (.88, .42)], sg*X, v, Z, 'y', 32, 'dark')
        # the chain stoppers and the scooped plates at the hawse holes
        for z in (84.9, 82.3): F.box(.5, .2, .9, sg*1.5, on(1.5, z)+.1, z, .04, 'grey'); F.beam((sg*1.5, on(1.5, z)+.2, z), (sg*1.5, on(1.5, z)+.5, z-.34), .07, .07, 'dark'); F.cable([(sg*(1.5+.25*i/5), on(1.6, z)+.1, z-1.3-.45*i) for i in range(6)], .06)
        F.lathe([(.62, 0), (.62, .1), (.45, .22), (.3, .22), (.3, .02), (0, .02)], sg*1.42, on(1.4, 87.0), 87.0, 'y', 24, 'grey'); F.beam((sg*1.45, on(1.4, 87)+.2, 86.2), (sg*1.3, on(1.3, 88)+.06, 88.2), .5, .1, 'grey')
        for x, z in ((2.0, 59.3),): o = [(x+.55*math.cos(a), z+(.75 if math.sin(a) > 0 else -.75)+.55*math.sin(a)) for a in [2*pi*(k+.5)/24 for k in range(24)]]; o = [(sg*a, b) for a, b in o]; o = o if sg > 0 else o[::-1]; c = lambda k: [(sg*x+(a-sg*x)*k, z+(b-z)*k) for a, b in o]; y = on(x, z); F.loft([lay(o[::-1], y-.05), lay(o[::-1], y+.55), lay(c(.85)[::-1], y+.72)], 'smooth'); F.tube(lay(o, y+.06), .04, 5, 'dark', closed=True)
        hatch(F, sg*3.6, on(3.6, 61.5), 61.5, 1.0, 1.4); F.cyl(.3, .03, sg*1.0, on(1, 73.9)+.02, 73.9, 'y', 24, .01, 'grey') if sg > 0 else None
        # the breakwater: a chevron of raked plate falling to nothing at its ends, parted where each cable passes
        zb = lambda x: lerp(70.7, 66.9, (x/6.7)**1.15); hb = lambda x: lerp(.98, .12, max(0, x-1.5)/5.2)
        for xs in ([0, .6, 1.25], [2.15, 3.3, 4.6, 5.8, 6.7]):
            a = [(sg*x, on(x, zb(x))-.03, zb(x)) for x in xs]; b = [(sg*x, on(x, zb(x))+hb(x), zb(x)+.28*hb(x)) for x in xs]; r = [a, b] if sg > 0 else [b, a]; sheet_(F, r, 'grey'); sheet_(F, [[(x, y, z-.05) for x, y, z in c] for c in r[::-1]], 'grey'); F.tube(b, .05, 6, 'grey')
            for x in [lerp(xs[0], xs[-1], t) for t in (.08, .36, .64, .9)]: F.push(T(sg*x, on(x, zb(x)), zb(x)-.05)); F.side([(0, 0), (.26*hb(x), hb(x)*.92), (-.1, hb(x)*.9), (-.75*hb(x), .05), (-.75*hb(x), 0)], .05, 0, mat='grey'); F.pop()
    # a ventilator with its round eye, a low chest between the cables
    v = on(.3, 77.6); F.loft([lay([(a+.3, b) for a, b in ((-.45, 77.2), (.45, 77.2), (.45, 78.0), (-.45, 78.0))], v-.02), lay([(a+.3, b) for a, b in ((-.42, 77.24), (.42, 77.24), (.42, 77.96), (-.42, 77.96))], v+.8), lay([(a+.3, b) for a, b in ((-.25, 77.4), (.25, 77.4), (.25, 77.8), (-.25, 77.8))], v+1.1)], 'smooth'); F.cyl(.22, .14, .3, v+.68, 78.0, 'z', 18, .03, 'dark'); v = on(0, 81.7); F.loft([lay([(-.55, 80.9), (.55, 80.9), (.55, 82.5), (-.55, 82.5)], v-.02), lay([(-.55, 80.9), (.55, 80.9), (.55, 82.5), (-.55, 82.5)], v+.4), lay([(-.3, 81.1), (.3, 81.1), (.3, 82.3), (-.3, 82.3)], v+.52)], 'smooth')
    # her stem head: a pale shield of plate over the tip, its edge turned up, and the jackstaff's foot
    for sg in (1, -1):
        Z_ = [lerp(91.0, 92.75, i/8) for i in range(9)]; f = lambda x, h: [(sg*max(.02, L.half(z, L.sheer_at(z))*x+.02), L.sheer_at(z)+.04+h*(1-((92.75-z)/1.75)**2), z) for z in Z_]; r = [f(1, .0), f(1.0, .42), f(.8, .5), f(.05, .3)]; sheet_(F, r if sg < 0 else r[::-1], 'smooth')
    a, b = 90.0, on(0, 90.0); F.tube([(0, b, a), (0, b+1.7, a+.1)], .04, 8, 'grey'); [F.rod((q_*.3, b, a-.5), (0, b+1.1, a+.05), .025, 5, 'grey') for q_ in (-1, 1)]; F.lathe([(.1, 0), (.15, .08), (.15, .3), (.08, .42), (0, .44)], 0, on(0, 92.5)+.05, 92.55, 'y', 14, 'smooth')
    K_.lines(F, FR(36), FR(91), 1.9); [roller(F, sg, z) for sg in (1, -1) for z in (79.8, 48.5)]; K_.gear(F, [], [FR(z) for z in (75.6, 54.3)])


def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for z, y1 in TT:
        v = min(on(0, z+5), on(5, z-5), on(0, z-5))-.3; A.lathe([(5.5, v), (5.5, y1-.34), (5.44, y1-.3), (0, y1-.3)], 0, 0, z, 'y', 80, 'grey'); A.lathe([(5.55, on(5, z)-.2), (5.55, on(5, z)+.24), (5.5, on(5, z)+.28)], 0, 0, z, 'y', 80, 'dark')
        fd = 1 if z > 0 else -1
        for q in (-1, 1): hose_(A, q*5.02, on(5, z)+.62, z+fd*2.3, q*1.16 if fd > 0 else q*(pi-1.16)); A.tube([(q*5.56, on(5, z), z-.2), (q*5.6, on(5, z)+.8, z-.2), (q*5.75, on(5, z)+.86, z-.2), (q*5.78, on(5, z)+.6, z-.2)], .05, 6, 'grey')
    for x, z, a in ((2.4, -49.4, .5), (1.2, -49.9, .2), (-1.5, -49.9, -.2), (-2.6, -49.3, -.5), (6.3, -51.2, .2), (-6.1, -50.7, 0)): chest(A, x, on(x, z), z, 1.15, .72, .72, a, 'grey')


# ---- her decks over the houses ---------------------------------------------------------------------------------------------------------------------------
HW = [(1.9, -34.4), (4.49, -29.5), (4.49, -20.2), (3.7, -18.6), (3.62, 24.0), (4.6, 29.0), (4.3, 29.5), (3.02, 30.7), (3.02, 36.3), (3.2, 38.7), (2.6, 39.7), (1.3, 40.9), (0, 41.05)]
DFO = [(3.9, 24.2), (4.35, 24.9), (4.06, 26.4), (4.67, 26.9), (5.2, 28.0), (5.2, 28.7), (4.6, 29.6), (3.2, 30.6), (2.9, 31.75), (2.9, 33.2), (2.7, 36.4)]
DMA = [(4.7, -18.2), (4.7, -9.0)]                                                         # the catapult's house; before it her upper deck lies open to the funnel
DMO = [(4.7, -2.0), (6.3, -1.9), (7.15, 1.0), (7.2, 4.55), (9.6, 4.87), (10.74, 4.8), (10.96, 7.8), (10.55, 9.6), (9.8, 10.7), (7.4, 11.6), (4.35, 9.3), (4.35, 24.2)]
DAO = [(0, -35.35), (1.0, -35.2), (5.2, -29.1), (5.02, -24.0), (6.3, -23.6), (6.54, -22.8), (6.5, -20.6), (6.1, -19.9), (4.9, -18.9), (4.7, -18.2)]


def decks(out):
    A = P('Superstructure_Deck'); out.append(A); tp = lambda x, z: (DF if z > 24.1 else DM if z > -18.4 else da(x, z))-.06
    for h in (mirror(HW[:4]+[(3.7, -9.05)]), mirror([(4.55, -1.95), (4.55, 1.2), (3.62, 1.8)]+HW[4:])): A.prism(h, lambda x, z: on(x, z)-.06, tp, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in h], .045, 5, 'dark', closed=True); footband(A, h, on)
    deck_plate(A, mirror(DFO), DF, .1, 'lino'); deck_plate(A, mirror(DMO), DM, .1, 'deck'); deck_plate(A, mirror(DMA), DM, .1, 'deck'); deck_plate(A, ([(-x, z) for x, z in DAO[::-1][:-1]]+DAO)[::-1], da, .1, 'deck'); A.prism(mirror([(3.9, 24.15), (3.9, 24.25)]), DM-.05, DF, 'grey', bottom=False)
    lin = ([(-x, z) for x, z in [(4.9, -28.9), (.9, -34.95)]]+[(.9, -34.95), (4.9, -28.9)])[::-1]; A.prism(lin, lambda x, z: da(x, z)+.002, lambda x, z: da(x, z)+.008, 'lino', bottom=False)
    fit(A, HW, on, 7.5, [(0, .68, 'o'), (0, .74, 'o'), (1, .04, 'o'), (1, .26, 'o'), (1, .62, 'o'), (1, .84, 'o'), (0, .2, 'o'), (0, .32, 'o'), (0, .44, 'o'), (0, .58, 'r'), (0, .8, 'o'), (0, .9, 'o'), (1, .1, 'G'), (1, .2, 'h'), (1, .34, 'G'), (1, .45, 'o'), (1, .56, 'o'), (1, .68, 'o'), (1, .78, 'o'), (1, .9, 'o'), (2, .5, 'd'), (3, .07, 's'), (3, .15, 'd'), (3, .5, 'h'), (3, .57, 's'), (3, .64, 'g'), (3, .7, 's'), (3, .74, 'h'), (3, .8, 's'), (3, .86, 's'), (3, .95, 'h'), (4, .25, 'o'), (4, .5, 'o'), (4, .8, 'd'), (6, .15, 'd'), (8, .2, 'd'), (8, .6, 'h'), (9, .3, 'o'), (9, .7, 'o'), (10, .3, 's'), (10, .7, 's')])
    for sg in (1, -1):
        S_ = lambda q: side(q, sg)
        # the 10.5 cm gun's house out at her side, its deck in red, the pale shelves of plate that join it to hers
        h = S_([(7.9, 4.95), (9.72, 4.95), (9.72, 9.4), (9.2, 10.3), (7.9, 10.3)]); A.prism(h, lambda a, b: on(a, b)-.05, DM-.05, 'grey', bottom=False, top=False); footband(A, h, on); r = S_([(4.9, 5.2), (10.55, 5.2), (10.72, 7.8), (10.3, 9.5), (9.6, 10.45), (7.5, 11.0), (4.9, 8.9)]); A.prism(r, DM+.002, DM+.012, 'lino', bottom=False)
        for z in (5.3, 6.9, 8.5): bracket(A, (sg*9.7, z), (sg*10.85, z), DM-.1, 1.0, .06)
        for z in (-1.4, .2, 2.4): bracket(A, (sg*3.6, z), (sg*(5.9 if z < -1 else 7.0), z), DM-.1, 1.3, .06)
        A.tube([(sg*3.7, DM-1.4, 10.6), (sg*7.0, DM-.14, 11.2)], .07, 7, 'grey'); A.port(sg*9.73, on(9.7, 6.5)+1.5, 6.3, X_(sg), .17); A.beam((sg*9.73, 6.0, 5.1), (sg*9.73, 6.0, 9.3), .03, .05, 'grey'); hose_(A, sg*9.74, 6.3, 8.6, sg*pi/2); [A.tube([(sg*9.75, 5.0, z), (sg*9.75, 7.4, z)], .03, 5, 'grey') for z in (5.5, 9.0)]
        x, z = 8.93, 7.82; A.lathe([(1.5, -.02), (1.5, .06), (0, .06)], sg*x, DM, z, 'y', 36, 'grey')
        lines_on(A, S_([(7.1, 1.2), (7.12, 4.5)]), DM, every=1.1); lines_on(A, S_([(7.5, 4.62), (9.6, 4.97), (10.65, 4.9), (10.85, 7.8), (10.45, 9.55), (9.75, 10.55), (7.45, 11.45), (4.8, 9.6)]), DM, every=1.25)
        # skids under her forward boats run out past the wall, with the triangular shelf at the corner
        for z in (11.0, 14.0, 17.6): A.beam((sg*3.5, DM-.2, z), (sg*5.6, DM-.2, z), .16, .22, 'grey'); A.rod((sg*3.65, DM-1.5, z), (sg*5.4, DM-.3, z), .05, 7, 'grey')
        A.beam((sg*5.6, DM-.2, 10.9), (sg*5.5, DM-.2, 19.8), .14, .2, 'grey')
        # the red deck's rounded gallery for the 3.7 cm pair, railed close with bars
        x, z = 4.31, 28.07; A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, DF, z, 'y', 32, 'grey'); g = S_([(4.3, 24.9), (4.0, 26.45), (4.62, 26.95), (5.14, 28.0), (5.14, 28.65), (4.55, 29.55), (3.15, 30.55), (2.86, 31.75), (2.86, 33.2)]); [A.tube([(a, DF-.05-.1*k, b) for a, b in g], .035, 6, 'smooth') for k in range(5)]; lines_on(A, g, DF, every=1.05)
        for a, b in ((4.55, 27.0), (4.85, 28.2), (4.3, 29.4)): bracket(A, (sg*(a-.6), b-.0), (sg*(a+.3), b), DF-.5, .7, .05)
        q = S_([(4.9, -29.1), (4.95, -24.05), (6.25, -23.6), (6.45, -22.8), (6.42, -20.65), (6.05, -19.95), (4.85, -18.95)]); q0 = S_([(.9, -35.1), (5.1, -29.15)]); [A.tube([(a, da(a, b)-.05-.1*k, b) for a, b in c], .035, 6, 'smooth') for c in (q, q0) for k in range(4)]; lines_on(A, q, da, every=1.15); lines_on(A, q0, da, every=1.2)
        for b in (-22.6, -21.0): bracket(A, (sg*4.5, b), (sg*6.4, b), da(0, b)-.4, 1.0, .06)
        x, z = 4.72, -21.6; A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, da(x, z), z, 'y', 32, 'grey')
        # the house let out forward for her paravanes: a low locker with two of them on it, tubes of spare charges in a rack at its after end
        s = S_([(2.95, 28.7), (5.15, 28.7), (5.15, 33.6), (4.5, 34.95), (2.95, 34.95)]); A.prism(s, lambda a, b: on(a, b)-.05, 6.58, 'grey', bottom=False, top=False); deck_plate(A, s, 6.62, .06); footband(A, s, on); fish_(A, sg*4.6, 7.15, 33.35, sg*-.12); fish_(A, sg*3.75, 7.15, 31.2, sg*-.12)
        for k in range(3): A.cyl(.09, 2.1, sg*5.3, 6.35-.34*k, 29.9, 'z', 12, .02, 'smooth'); A.cyl(.09, 2.1, sg*5.3, 6.15-.34*k, 29.9, 'z', 12, .02, 'smooth')
        [A.beam((sg*5.18, 5.3, z), (sg*5.45, 6.5, z), .05, .08, 'grey') for z in (29.2, 30.6)]; A.box(.5, .34, .1, sg*4.9, 6.1, 34.6, .03, 'blue', RY(sg*.45)); A.tube([(sg*5.3, on(5, 33)+.22, 33.4), (sg*5.3, on(5, 30)+.22, 29.2)], .17, 12, 'dark')
        for e in (-.2, .2): A.tube([(sg*5.62, on(5.6, 27.3), 27.5+e), (sg*5.3, DF+.1, 27.5+e)], .024, 5, 'rail')
        for k in range(8): t = (k+.6)/8.4; A.rod((sg*lerp(5.62, 5.3, t), lerp(on(5.6, 27.3), DF+.1, t), 27.3), (sg*lerp(5.62, 5.3, t), lerp(on(5.6, 27.3), DF+.1, t), 27.7), .018, 5, 'rail')
        # the hut abreast her tower with its hooded porch, two reels of rope over it
        h = S_([(4.55, 22.75), (6.6, 22.75), (6.6, 25.4), (4.55, 25.4)]); A.prism(h, lambda a, b: on(a, b)-.05, 7.0, 'grey', bottom=False, top=False); footband(A, h, on); deck_plate(A, S_([(4.45, 22.6), (6.72, 22.6), (6.72, 26.7), (4.45, 26.7)]), 7.06, .07); [A.port(sg*6.61, on(6.6, z)+1.75, z, X_(sg), .15) for z in (23.2, 23.9, 24.6)]
        A.side([(25.4, 5.0), (25.7, 5.0), (25.8, 6.2), (26.1, 6.75), (26.65, 7.0), (25.4, 7.0)], .09, sg*6.55, mat='grey'); A.side([(25.4, 5.0), (25.7, 5.0), (25.8, 6.2), (26.1, 6.75), (26.65, 7.0), (25.4, 7.0)], .09, sg*4.62, mat='grey'); reel_(A, sg*5.35, 7.08, 23.6, .2*sg, .46, .95); A.cyl(.17, 1.45, sg*5.6, 7.45, 25.6, 'x', 18, .02, 'wood'); [A.box(.1, .5, .3, sg*5.6+e, 7.3, 25.6, .02, 'grey') for e in (-.8, 0, .8)]
        A.push(T(sg*5.5, 5.0, 25.42)); A.door(0, 0, 0, 'z+', .9, 1.7); A.pop()
        # the hut abaft the boats
        h = S_([(4.75, -19.3), (6.6, -19.0), (6.75, -16.75), (4.75, -16.75)]); A.prism(h, lambda a, b: on(a, b)-.05, 7.5, 'grey', bottom=False, top=False); footband(A, h, on); deck_plate(A, S_([(4.6, -19.4), (6.7, -19.1), (6.85, -16.65), (4.6, -16.65)]), 7.56, .06); A.push(T(sg*6.7, on(6.7, -18)+.1, -17.8) @ RY(sg*(pi/2+.07))); A.door(0, 0, 0, 'z+', .75, 1.65); A.pop(); A.port(sg*5.7, on(5.7, -19)+1.6, -19.17, 'z-', .15)
        # boxes, ventilators and reels about the decks
        for x, z, a in ((3.2, 24.9, 0), (3.2, 26.1, 0), (3.6, 23.6, sg*pi/2)): A.box(1.0, 1.5, .95, sg*x, (DF if z > 24.2 else DM)+.75, z, .03, 'grey', RY(a)); A.box(1.08, .06, 1.03, sg*x, (DF if z > 24.2 else DM)+1.52, z, .02, 'deck', RY(a))
        for x, z in ((2.05, 30.9), (2.3, 32.0)): chest(A, sg*(x-.1), DF, z-.2, 1.25, .75, .75, sg*-.25) if z < 31.5 else chest(A, sg*1.5, DF, 31.35, 1.25, .75, .75, sg*-.15)
        for z in (8.05, 9.25): A.box(1.05, 1.5, 1.15, sg*5.35, DM+.75, z, .03, 'grey'); A.loft([lay([(sg*5.35+e*.58, z+c*.62) for e, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))], DM+1.5), lay([(sg*5.35+e*.5, z+c*.1) for e, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))], DM+1.78)], 'grey')
        reel_(A, sg*3.53, da(0, -25), -25.1, .25*sg, .42, .85); chest(A, sg*3.7, da(0, -19.6), -19.5, 1.1, .7, .7, sg*.2); [chest(A, sg*x, da(x, z), z, .95, .5, .6, sg*(pi/2+.1)) for x, z in ((4.35, -26.6), (4.35, -28.2))]
        A.stairs((sg*5.6, on(5.6, -27.4), -28.1), (sg*5.35, da(0, -25)-.05, -25.9), .62)
        hose_(A, sg*3.64, 6.5, 20.9, sg*pi/2); [A.cube(.06, .08, 2.6, sg*3.68, 6.15+.2*k, 12.6, 'grey') for k in range(4)]
    for q in (-1, 1): lines_on(A, [(q*4.25, 11.0), (q*4.25, 22.0)], DM, every=1.4); lines_on(A, [(q*4.6, -17.9), (q*4.6, -9.1), (q*.6, -9.1)], DM, every=1.4); lines_on(A, [(q*.5, -1.95), (q*6.2, -1.85)], DM, every=1.3)


# ---- her open bridge, the conning house and the director behind it ------------------------------------------------------------------------------------------
BB = [(3.72, 36.76), (4.31, 37.2), (4.47, 37.9), (4.04, 38.76), (2.76, 40.06), (1.35, 41.17), (0, 41.3)]
CH = [(0, 32.0), (1.5, 32.0), (2.3, 32.4), (2.6, 34.0), (2.19, 35.7), (1.43, 37.16), (.6, 37.95), (0, 38.1)]


def scope(p, x, y, z, a, big=False):
    "one of the white sights that stand round her bridge: a post, a fork, the twin glasses under a slotted shield; the bigger sort a boxed torpedo sight"
    with p.at(T(x, y, z) @ RY(a)):
        if big:
            p.lathe([(.3, 0), (.3, .06), (.2, .1), (.18, .5), (.3, .55), (.3, .66), (0, .66)], ax='y', seg=20, mat='smooth'); p.box(.62, .72, .5, 0, 1.03, 0, .09, 'smooth'); p.box(.2, .46, .36, -.42, 1.04, .03, .05, 'smooth'); p.box(.2, .46, .36, .42, 1.04, .03, .05, 'smooth')
            p.cyl(.1, .06, -.14, 1.12, .27, 'z', 16, .01, 'black'); p.cyl(.05, .05, .16, 1.2, .27, 'z', 12, .01, 'dark'); p.box(.36, .07, .34, 0, 1.42, 0, .02, 'dark'); p.cyl(.07, .3, 0, .9, -.34, 'z', 12, .01, 'dark')
        else:
            p.lathe([(.24, 0), (.24, .05), (.1, .1), (.08, .78), (0, .8)], ax='y', seg=16, mat='smooth'); p.tube([(-.2, 1.1, 0), (-.18, .84, 0), (.18, .84, 0), (.2, 1.1, 0)], .035, 6, 'smooth'); p.push(T(0, 1.15, 0) @ RX(-.42)); p.box(.5, .1, .8, 0, .06, .05, .02, 'dark'); [p.cyl(.06, .62, e, .17, .12, 'z', 12, .01, 'smooth') for e in (-.1, .1)]; [p.cyl(.05, .02, e, .17, .44, 'z', 10, 0, 'glass') for e in (-.1, .1)]; p.box(.05, .52, .42, .27, .12, -.02, .015, 'smooth'); p.box(.05, .52, .42, -.27, .12, -.02, .015, 'smooth'); p.pop()


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; fl = both(BB)
    deck_plate(B, fl, BF, .1, 'lino'); W_ = both(HW[7:]); ins = [(2.7, 36.4), (3.72, 36.76)]
    # the house's front carried up into the bulwark, its edge capped, drawn out at either side over the deck below
    lo = lambda x, z: 8.05; top = lambda x, z: lerp(9.72, 10.13, max(0, min(1, (z-36.76)/3.0))); rim(B, fl, 7.95, top, .02, every=1.25); B.loft([lay(mirror([(3.2, 36.3), (3.2, 38.7), (2.6, 39.7), (1.3, 40.9), (.5, 41.05)]), 7.2), lay(mirror([(3.72, 36.76), (4.47, 37.9), (4.04, 38.76), (2.76, 40.06), (1.35, 41.17)]), 8.0)], 'grey')
    fit(B, BB, 8.3, 9.9, [])
    w = whole(CH); roof = lambda x, z: lerp(10.63, 10.5, max(0, min(1, (z-33)/5))); B.prism(w, DF, lambda x, z: roof(x, z)-.06, 'grey', bottom=False, top=False); deck_plate(B, grow(w, 1.012, 35), roof, .08, 'deck'); footband(B, [c for c in w], DF)
    for sg in (1, -1):
        S_ = lambda q: side(q, sg)
        B.wall(S_([(2.62, 35.0), (3.72, 36.76)]), DF, 9.72, .05); win(B, 9.5, CH[4], CH[5], .5, sg, .52, .34, False); win(B, 9.55, CH[5], CH[6], .5, sg, .5, .34, False); B.rungs(*(lambda s: (sg*(s[0]+.02), DF+.25, 10.45, s[1]))(wallspot(CH[2], CH[3], .55)), X_(sg), .44, .3, .12)
        for v, t in ((9.0, .2), (9.75, .2)): lugs(B, *(lambda s: (sg*s[0], v, s[1]))(wallspot(CH[3], CH[4], t)), sg*1.3, 3)
        # the sights round the bulwark, three boxed ones among them
        for x, z, a, big in ((3.85, 37.45, 1.9, 0), (3.95, 38.1, 1.5, 1), (3.35, 38.95, .95, 0), (2.55, 39.55, .8, 1), (1.75, 40.35, .6, 0), (.72, 40.65, .1, 1)): scope(B, sg*x, BF, z, sg*a, big)
        for x, z in ((3.1, 37.2), (1.2, 39.0)): B.cyl(.5, .012, sg*x, BF+.012, z, 'y', 28, 0, 'yellow'); B.cyl(.4, .014, sg*x, BF+.014, z, 'y', 28, 0, 'lino')
        voicepipes(B, sg*2.15, BF, 40.35, pi-sg*.7, 3); phone(B, sg*4.3, BF+.7, 37.9, sg*-pi/2); stand_box(B, sg*1.35, BF, 39.95, pi, 1); duckboard(B, sg*2.9, BF, 38.2, .7, 1.4)
        # periscopes and their hoods about the roof
        for x, z, k in ((.35, 37.3, 1), (.95, 36.9, 1), (1.55, 36.0, 1), (.5, 36.2, 1.1), (1.1, 35.5, .9), (1.9, 34.7, 1), (1.7, 33.0, 1)): v = roof(x, z); B.lathe([(.15*k, -.02), (.15*k, .05), (.1*k, .08), (.1*k, .2)], sg*x, v, z, 'y', 12, 'dark'); B.box(.34*k, .22, .26*k, sg*x, v+.28, z, .03, 'dark', RY(sg*.3*x)); B.cube(.24*k, .1, .02, sg*x, v+.3, z+.14*k, 'glass')
        for z in (33.35, 35.15): B.push(T(sg*1.15, roof(1, z), z) @ RY(sg*.25)); B.box(.07, .95, .8, -.2, .45, 0, .02, 'smooth', RX(-.3)); B.box(.07, .95, .8, .2, .45, 0, .02, 'smooth', RX(-.3)); B.cube(.36, .5, .3, 0, .5, .05, 'dark'); B.pop()
        B.box(1.2, .5, .1, sg*1.4, 10.75, 37.5, .02, 'smooth', RY(sg*.8)) if sg < 0 else None
    # the long rangefinder across the roof, trained a little round
    z = 34.3; B.lathe([(1.15, -.02), (1.15, .42), (1.05, .5), (.72, .52), (.72, .66), (0, .66)], 0, 10.6, z, 'y', 36, 'grey')
    with B.at(T(0, 11.62, z) @ RY(.16)):
        for q in (-1, 1): B.lathe([(.27, 0), (.27, .16), (.34, .2), (.34, .42), (.25, .46), (.22, 2.5), (.3, 2.56), (.3, 3.22), (.24, 3.3), (0, 3.3)], 0, 0, 0, 'x' if q > 0 else '-x', 24, 'smooth'); B.cyl(.11, .22, q*2.9, 0, .3, 'z', 14, .02, 'smooth'); B.cyl(.09, .02, q*2.9, 0, .42, 'z', 12, 0, 'glass'); B.beam((q*.42, -.35, 0), (q*.42, 0, 0), .16, .36, 'smooth'); B.box(.36, .3, .5, q*.95, -.14, -.42, .05, 'smooth')
        B.rod((.5, .1, -.1), (.75, 1.0, -2.0), .035, 6, 'rail')
    # the tall screen of plate at the conning house's after corner, the bell on its bracket, the lamp
    B.prism([(-2.25, 32.1), (-1.75, 32.1), (-1.75, 29.6), (-2.25, 29.6)], DF, 11.3, 'grey', bottom=False); B.lathe([(.05, .5), (.1, .42), (.14, .3), (.19, .06), (.25, 0), (0, 0)], -1.1, 10.75, 32.35, 'y', 16, 'yellow'); B.tube([(-1.1, 11.25, 32.35), (-1.3, 11.5, 32.2), (-1.7, 11.2, 32.0)], .025, 5, 'grey')
    # the block under the forward director
    o = mirror([(1.6, 26.3), (1.6, 30.3)]); B.prism(o, DF, 9.24, 'grey', bottom=False, top=False); deck_plate(B, [(x*1.05, 28.3+(z-28.3)*1.03) for x, z in o], 9.3, .07, 'deck'); footband(B, o, DF); director(B, 0, 9.3, 12.88, 28.55, .1); [B.door(0, 0, 0, 'z+', .01, .01) for _ in ()]; B.push(T(1.62, DF+.12, 27.2) @ RY(pi/2)); B.box(.16, .8, .1, 0, .5, .03, .02, 'dark'); B.pop()


# ---- her tower ------------------------------------------------------------------------------------------------------------------------------------------------
TW = [(7.5, (2.45, 25.85), (2.95, 24.9), (2.95, 20.35), (1.6, 18.9)), (11.5, (2.4, 25.75), (2.6, 24.55), (2.72, 20.2), (1.4, 19.05)), (14, (2.25, 25.42), (2.42, 24.45), (2.48, 20.15), (1.2, 19.2)), (15.5, (1.72, 25.35), (2.25, 24.4), (2.1, 20.05), (.95, 19.27)), (17, (1.55, 25.18), (2.15, 24.3), (1.82, 20.05), (.75, 19.38)), (19, (1.42, 25.0), (2.12, 24.25), (1.45, 20.0), (.6, 19.55)), (21.75, (1.5, 24.85), (2.07, 24.2), (1.07, 20.0), (.45, 19.72))]
def tw(y): a = next((i for i in range(len(TW)-1) if TW[i][0] <= y <= TW[i+1][0]), 0 if y < 8 else len(TW)-2); u = (y-TW[a][0])/(TW[a+1][0]-TW[a][0]); return [tuple(lerp(p, q, u) for p, q in zip(c, d)) for c, d in zip(TW[a][1:], TW[a+1][1:])]      # front, shoulder, after corner, stern: port side from forward aft
def tws(y): return tw(y)[::-1]                                                          # the same from aft to forward


def on_tower(B, y, k, t, sg):
    "a place on her tower's wall: k 0 its after face, 1 its flank, 2 its shoulder, lying to the plate"
    a, b = tws(y)[k], tws(y)[k+1]; x, z, w = wallspot(a, b, t); u = .5; a2, b2 = tws(y+u)[k], tws(y+u)[k+1]; x2, z2, _ = wallspot(a2, b2, t); n = (math.sin(w), math.cos(w)); d = (x2-x)*n[0]+(z2-z)*n[1]; return T(sg*x, y, z) @ RY(sg*w) @ RX(math.atan2(d, u))


def tower(out):
    B = P('Tower'); out.append(B); B.crease = 20; ring = lambda y, k=0.0: lay(mirror([(x+k, z) for x, z in tws(y)]), y); B.loft([ring(t[0]) for t in TW], 'grey', caps=False); B.tube(ring(DM+.05, .01), .045, 5, 'dark', closed=True); footband(B, mirror(tws(DM)), DM)
    for v in (8.9, 10.2, 11.9, 13.0, 15.9, 16.9, 17.9, 18.9, 19.9, 20.9): B.tube(ring(v, .012), .024, 5, 'grey', closed=True)                                      # her plates lapped, course over course
    for v0, v1 in zip((8.9, 10.2, 11.9, 13.0, 15.9, 16.9, 17.9, 18.9, 19.9), (10.2, 11.9, 13.0, 14.1, 16.9, 17.9, 18.9, 19.9, 20.9)):
        for sg in (1, -1):
            for t in (.3, .72): a, b = [tuple(lerp(p, q, t) for p, q in zip(tws(v)[1], tws(v)[2])) for v in (v0, v1)]; B.beam((sg*(a[0]+.004), v0, a[1]), (sg*(b[0]+.004), v1, b[1]), .014, .06, 'grey') if (int(v0*3)+int(t*10)) % 2 else None
    for sg in (1, -1):
        for y, k, t, r in ((15.62, 1, .55, .2), (15.62, 1, .76, .2), (17.66, 1, .33, .2), (17.66, 1, .93, .2), (19.63, 2, .55, .2), (20.3, 1, .2, .17), (20.3, 1, .42, .17), (17.3, 0, .3, .18), (18.6, 1, .1, .17), (16.3, 0, .6, .18), (12.3, 1, .15, .18), (10.0, 1, .3, .18), (9.1, 2, .5, .18)):
            if y == 15.62:
                with B.at(on_tower(B, y-.25, k, t, sg)): B.box(.6, .62, .04, 0, 0, 0, .012, 'grey'); B.cube(.5, .5, .02, 0, 0, .022, 'glass')
                continue
            with B.at(on_tower(B, y, k, t, sg)): B.lathe([(r+.13, -.02), (r+.13, .03), (r+.04, .05), (r+.02, .11), (r, .11), (r, .01)], ax='z', seg=24, mat='grey'); B.cyl(r+.002, .04, 0, 0, -.005, 'z', 20, 0, 'glass')
        for y, t in ((15.0, .62), (11.55, .35)):
            with B.at(on_tower(B, y, 1, t, sg)): B.door(0, .1, 0, 'z+', .66, 1.55)
        with B.at(on_tower(B, 16.9, 1, .5, sg)): B.box(.3, .36, .12, 0, 0, .05, .02, 'grey')
        for d, r in ((.16, .05), (.34, .035)): B.tube([(sg*(tws(v)[1][0]+.05), v, tws(v)[1][1]-.0+d) for v in (11.6, 14, 17, 19, 21.6)], r, 6, 'grey')
        B.tube([(sg*(tw(v)[1][0]+.02), v, tw(v)[1][1]+.03) for v in (14.2, 15.5, 17, 19, 21.7)], .035, 6, 'grey')
        # her front's windows: a row of four under the lower wings, a row of four under the upper, each with its flap; scuttles below them
        for x in (.55, 1.45):
            for y in (13.25, 15.35):
                zf = tw(y)[0][1]; X = sg*min(x, tw(y)[0][0]-.3); B.push(T(X, y, zf+.005) @ RX(-math.atan2(tw(y-.5)[0][1]-tw(y+.5)[0][1], 1.0))); B.box(.56, .54, .04, 0, 0, 0, .012, 'grey'); B.cube(.46, .44, .02, 0, 0, .022, 'glass'); B.box(.48, .48, .035, 0, -.6, .01, .012, 'grey'); B.ring(.13, .013, 0, -.6, .035, 'z', 14, 4, 'grey'); [B.cube(.05, .07, .05, e*.15, -.32, .03, 'dark') for e in (-1, 1)]; B.pop()
        for x, y in ((.7, 11.3), (1.75, 10.0), (.75, 9.1)): B.port(sg*x, y, tw(y)[0][1]+.0, 'z+', .17)
        with B.at(on_tower(B, 13.25, 2, .5, sg)): B.box(.5, .54, .04, 0, 0, 0, .012, 'grey'); B.cube(.4, .44, .02, 0, 0, .022, 'glass')
    yf = 16.5; B.box(1.9, .5, .05, 0, yf, tw(yf)[0][1]+.05, .02, 'dark'); [B.cube(.13, .28, .03, .21*(k-3.5), yf, tw(yf)[0][1]+.08, 'yellow') for k in range(8)]
    lower(B); upper(B); tongue(B); foretop(B); aft_mast(B)


LW = [(6.0, 19.0), (6.12, 20.0), (6.1, 24.0), (5.8, 24.5), (5.2, 24.95), (4.5, 25.05), (2.4, 25.3)]
TS = [(2.75, 21.0), (5.4, 20.4), (6.5, 21.3), (7.03, 22.3), (7.06, 23.5), (6.5, 24.5), (5.76, 24.9), (4.7, 25.05), (2.8, 25.05)]


def lower(B):
    "the lower wing either side: a wheelhouse at its fore end with windows round it, the open walk aft of it; the round tub under it with a sight of her own"
    for sg in (1, -1):
        S_ = lambda q: side(q, sg); i = [(2.5, 19.0), (2.5, 25.3)]; f = S_(LW+i[::-1]); deck_plate(B, f, W1+.42, .1, 'deck'); rim(B, S_(LW), W1-.13, lambda x, z: lerp(12.99, 13.1, (z-19)/6), .02, every=1.3); B.tube([(a, lerp(13.02, 13.13, (b-19)/6), b) for a, b in S_(LW)], .05, 6, 'deck')
        [bracket(B, (sg*2.55, z), (sg*5.9, z), W1+.3, 1.1, .06) for z in (20.2, 22.0, 23.6)]; y = W1+.42
        # the screen of holed plate that shuts its after end, a lifebuoy by it
        B.push(T(sg*5.6, 12.0, 18.96) @ RY(pi)); B.box(.9, 1.95, .05, 0, .25, 0, .015, 'smooth'); [B.cyl(.045, .02, -.34+.136*a, -.58+.17*c, .03, 'z', 8, 0, 'dark') for a in range(6) for c in range(11)]; B.pop(); B.wall(S_([(2.6, 18.98), (5.2, 18.98)]), W1-.1, 12.95, .04); buoy(B, sg*4.2, 12.35, 18.93, pi, .36)
        # the wheelhouse
        h = [(2.35, 22.7), (4.55, 22.7), (4.9, 23.2), (4.75, 24.5), (4.1, 25.0), (2.4, 25.28)]; B.wall(S_(h[:2]+h[1:]), y, 13.15, .05); deck_plate(B, S_([(2.3, 22.3), (4.75, 22.3), (5.15, 23.1), (4.98, 24.65), (4.2, 25.2), (2.35, 25.45)]), 14.2, .09, 'grey'); B.prism(S_(h), 13.9, 14.12, 'grey', bottom=False)
        for (a, b), n in (((h[1], h[2]), 1), ((h[2], h[3]), 2), ((h[3], h[4]), 1), ((h[4], h[5]), 3)):
            for t in [(k+.5)/n for k in range(n)]:
                x, z, w = wallspot(a, b, t); l = math.dist(a, b)/n
                with B.at(T(sg*x, 13.53, z) @ RY(sg*w)): B.box(l, .84, .04, 0, 0, 0, .01, 'grey'); B.cube(l-.13, .66, .02, 0, 0, .022, 'glass'); B.rod((0, .3, .04), (.1, -.1, .04), .01, 4, 'dark')
        B.push(T(sg*3.4, y+.05, 22.68) @ RY(pi)); B.door(0, 0, 0, 'z+', .7, 1.7); B.pop(); [B.tube([(sg*x, y, 20.9), (sg*x, 14.2, 20.9), (sg*x, 14.2, 22.3)], .035, 6, 'smooth') for x in (4.7,)]; B.tube([(sg*3.0, 14.2, 20.9), (sg*4.7, 14.2, 20.9)], .035, 6, 'smooth')
        sights(B, sg*5.2, y, 21.6, sg*1.7); pelorus(B, sg*5.1, y, 20.1); chest(B, sg*3.3, y, 20.6, .9, .7, .45, sg*pi/2, 'grey'); phone(B, sg*6.0, y+.75, 22.6, sg*-pi/2)
        B.lathe([(.2, 0), (.2, .07), (.1, .12), (.1, .2), (.22, .24), (.22, .34), (0, .38)], sg*5.6, 13.1, 20.6, 'y', 18, 'smooth')
        B.box(1.0, .28, .05, sg*5.35, 11.15, 24.75, .01, 'red', RY(sg*.4))
        # the tub under it: a round ended stand on her red deck's level, its own small rangefinder inside
        t = S_(smooth_(TS[1:-1], 2)); v = 9.22; fl = S_(TS); deck_plate(B, fl, v+.05, .09, 'deck'); rim(B, t, 9.1, 10.48, .03, every=1.1); B.tube(lay(t, 10.5), .045, 6, 'deck'); [bracket(B, (sg*2.9, z), (sg*6.0, z), v-.06, 1.1, .07) for z in (21.9, 23.9)]; B.loft([lay([(sg*a, b) for a, b in TS][::sg], 9.12), lay([(sg*lerp(2.9, a, .45), lerp(23, b, .55)) for a, b in TS][::sg], 8.35)], 'grey', caps=False)
        with B.at(T(sg*5.1, v+.05, 23.0) @ RY(sg*.35) @ Matrix.Scale(1.3, 4)):
            B.lathe([(.55, 0), (.55, .08), (.3, .16), (.26, .6), (.4, .66), (.4, .76), (0, .76)], ax='y', seg=24, mat='smooth'); B.cyl(.14, 2.3, 0, 1.08, 0, 'x', 18, .03, 'smooth'); [B.cyl(.19, .3, q*1.05, 1.08, 0, 'x', 18, .03, 'smooth') for q in (-1, 1)]; [B.cyl(.06, .05, q*1.05, 1.08, .2, 'z', 12, .01, 'dark') for q in (-1, 1)]; B.box(.5, .36, .5, 0, 1.0, -.15, .06, 'smooth'); [B.box(.24, .3, .3, q*.5, .72, -.28, .05, 'smooth') for q in (-1, 1)]; B.handwheel(.14, .3, .8, -.5, ax='z', mat='dark', knob=False); B.box(.75, .3, .06, .1, 1.62, -.2, .02, 'red'); B.beam((0, 1.2, -.2), (0, 1.5, -.2), .05, .05, 'grey')


UW = [(3.95, 21.05), (4.24, 22.1), (4.2, 23.3), (3.8, 24.3), (3.0, 24.8), (1.72, 25.3)]


def upper(B):
    "the upper wing: a rounded gallery with a swelling lip along its top, and the high sided walk that runs aft of it round the tower to the mast"
    for sg in (1, -1):
        S_ = lambda q: side(q, sg); o = S_(smooth_(UW, 2)); deck_plate(B, S_([(2.0, 21.05)][:0]+UW+[(1.7, 24.9), (1.9, 21.0)]), W2+.4, .1, 'deck')
        pr = [(14.03, 1.0), (14.7, 1.0), (14.86, 1.028), (15.0, 1.035), (15.32, 1.035), (15.45, 1.02)]; g = lambda k, y: [(sg*(1.7+(abs(x)-1.7)*(1+(k-1)*2.2)), y, 22.9+(z-22.9)*(1+(k-1)*1.5)) for x, z in o]
        sheet_(B, [g(k, y) for y, k in pr], 'smooth'); sheet_(B, [g(k-.035, y) for y, k in pr[::-1]], 'grey'); B.tube(g(1.02, 15.46), .05, 6, 'deck'); B.tube(g(1.0, 14.03), .035, 5, 'grey')
        for x, z, a, b in ((3.55, 22.0, 1.7, 0), (3.5, 23.5, 1.2, 1), (2.6, 24.4, .5, 0)): scope(B, sg*x, W2+.4, z, sg*a, b) if not b else scope(B, sg*x, W2+.1, z, sg*a, 1)
        # the walk aft: bulwarks as high as a man's chest, hung on struts
        q = S_([(3.26, 18.0), (3.45, 18.6), (3.0, 19.3), (2.95, 21.1)]); y = 12.98; deck_plate(B, S_([(.9, 18.0), (3.26, 18.0), (3.45, 18.6), (3.0, 19.3), (2.95, 21.1), (1.9, 21.1), (1.0, 19.35)]), y, .09, 'deck'); rim(B, q, y-.5, 14.15, .0, every=1.0)
        for x, z in ((3.1, 18.3), (2.9, 19.6)): B.tube([(sg*x, DM, z-.2), (sg*x, y-.1, z)], .055, 7, 'grey'); B.rod((sg*x, DM+1.5, z-.2), (sg*1.4, y-.2, z), .035, 6, 'grey')
        B.stairs((sg*2.3, DM, 15.4), (sg*2.3, 11.55, 18.1), .58); B.rungs(sg*2.0, 13.1, 14.5, 20.6, X_(sg), .4, .3, .2); buoy(B, sg*3.47, 13.4, 18.3, sg*pi/2, .3) if sg < 0 else None
        # the small stage by the mast for her flags and a lamp
    o = [(2.4, 15.9), (2.4, 18.0), (-2.4, 18.0), (-2.4, 15.9)]; y = 12.35; deck_plate(B, o, y, .1, 'deck'); lines_on(B, [(2.35, 18.0), (2.35, 15.95), (-2.35, 15.95), (-2.35, 18.0)], y, h=1.0, every=.8)
    for q in (-1, 1): B.cyl(.28, 1.15, q*1.75, y+.6, 16.9, 'y', 20, .03, 'smooth'); B.lathe([(.32, 0), (.32, .07), (.1, .14), (.1, .25), (.2, .3), (0, .36)], q*1.75, y+1.17, 16.9, 'y', 20, 'grey'); B.box(.9, 1.35, .09, q*1.6, y+.85, 16.0, .02, 'grey'); flagbag(B, q*1.0, y, 17.6, .9)
    k = [(1.0, 17.9), (2.2, 17.9), (2.2, 19.4), (1.0, 19.4)]; o = mirror([(.95, 16.6), (1.3, 17.2), (1.3, 19.0)]); B.prism(o, DM, 11.5, 'grey', bottom=False, top=False); deck_plate(B, [(x*1.06, 17.8+(z-17.8)*1.06) for x, z in o], 11.55, .07); footband(B, o, DM); [B.push(T(0, DM+.12, 16.58) @ RY(pi)), B.door(0, 0, 0, 'z+', .7, 1.62), B.pop()]


def tongue(B):
    "the stage for her big lamp, a shallow boat of plate that springs out of her front on a dished web, two lines strung from its tip"
    o = [(1.47, 25.0), (1.47, 25.6), (1.44, 27.1), (1.37, 27.8), (1.12, 28.35), (.82, 28.62), (.4, 28.88), (0, 28.95)]; f = both(o); q = smooth_(f, 1); m = lambda k, y, e=1.0: [(x*k, y(z) if callable(y) else y, 25.0+(z-25.0)*e) for x, z in q]; ft = lambda z: lerp(18.25, 18.42, (z-25)/3.9)
    sheet_(B, [m(.3, 17.46, .1), m(.72, lambda z: lerp(17.5, 18.2, (z-25)/3.95), .72), m(.96, ft, .975), m(1.0, lambda z: ft(z)+.12), m(1.03, 19.44, 1.015)], 'smooth'); sheet_(B, [m(1.0, 19.44, 1.0), m(.97, LS+.02, .985)], 'grey'); B.tube(m(1.02, 19.45, 1.01), .04, 6, 'grey'); B.prism([(x*.975, 25+(z-25)*.987) for x, z in f], LS-.02, LS+.02, 'deck', bottom=False); [B.cube(.06, .06, .05, x*1.03, 19.3, 25+(z-25)*1.018, 'grey') for x, z in q[::2]]
    LAMPS.append((0, LS+.02, 27.4, 0)); B.lathe([(.6, 0), (.6, .05), (0, .05)], 0, LS+.02, 27.4, 'y', 28, 'grey'); B.tube([(0, 18.25, 28.7), (0, 18.2, 30.2)], .05, 7, 'grey'); B.lathe([(.1, 0), (.1, .3), (.06, .36), (0, .4)], 0, 18.45, 29.9, 'y', 12, 'smooth'); [B.rod((q*.9, 18.4, 28.2), (0, 18.2, 30.1), .03, 5, 'grey') for q in (-1, 1)]; B.lathe([(.12, 0), (.09, .3), (.04, .42), (0, .42)], .9, LS+.02, 25.5, 'y', 12, 'red')


FO_ = [(0, 18.0), (1.25, 18.1), (2.25, 19.2), (2.72, 20.9), (2.62, 23.4), (1.55, 25.65), (.95, 26.06), (0, 26.1)]
FI = [(0, 18.9), (1.4, 19.0), (2.0, 20.4), (2.02, 23.3), (1.25, 25.1), (0, 25.6)]


def foretop(B):
    o = whole(FO_); lo = [(x*.985, 22+(z-22)*.985) for x, z in o]; B.loft([lay([(x*.5, 22.3+(z-22.3)*.6) for x, z in o], 21.3), lay([(x*.82, 22.1+(z-22.1)*.86) for x, z in o], 21.55), lay(lo, 21.8)], 'grey', caps=False); deck_plate(B, o, FT, .22, 'deck')
    # its bulwark of flat plates, the after half a hand higher, a capping round it
    top = lambda x, z: 23.28 if z > 22.5 else 23.42; B.wall(outset(o, .0, True), 21.8, top, .05, closed=True); B.tube([(x, top(x, z)+.01, z) for x, z in o], .055, 6, 'deck', closed=True); [B.tube([(x*1.002, v, z) for x, z in o], .02, 4, 'grey', closed=True) for v in (21.82, 22.0)]; [B.beam((x*.985, 22, 22+(z-22)*.985), (x*.985, 23.25, 22+(z-22)*.985), .05, .07, 'grey') for x, z in o]
    # the closed house on it, its roof a drip's breadth wider, slits round it and the two sights on top
    h = whole(FI); B.prism(h, FT, 23.8, 'grey', bottom=False, top=False); deck_plate(B, [(x*1.03, 22.2+(z-22.2)*1.02) for x, z in h], RF-.02, .1, 'deck')
    for sg in (1, -1):
        for i, t in ((2, .3), (2, .75), (3, .35), (3, .8), (4, .5), (1, .5)):
            with B.at(wall_at(B, 23.35, FI, i, t, sg)): B.cube(.42, .09, .04, 0, 0, .02, 'black'); B.cube(.52, .03, .1, 0, .09, .04, 'grey')
        B.push(T(sg*2.03, FT+.06, 21.1) @ RY(sg*pi/2)); B.door(0, 0, 0, 'z+', .6, 1.35); B.pop(); B.box(.1, .3, .5, sg*2.06, 22.85, 22.6, .02, 'smooth')
        x, z = sg*1.35, 24.15; B.lathe([(.5, 0), (.5, .07), (0, .07)], x, RF, z, 'y', 24, 'grey'); R_ = [[(x-.42, RF+.06, z-.5), (x+.42, RF+.06, z-.5), (x+.42, RF+.06, z+.5), (x-.42, RF+.06, z+.5)], [(x-.32, RF+.72, z-.3), (x+.32, RF+.72, z-.3), (x+.32, RF+.72, z+.1), (x-.32, RF+.72, z+.1)]]; B.loft(R_, 'smooth'); B.cube(.16, .42, .04, x, RF+.38, z+.34, 'black', RX(-.55))
        x, z = 1.15, 20.0; B.lathe([(.4, 0), (.4, .07), (0, .07)], sg*x, RF, z, 'y', 22, 'grey'); B.loft([lay([(sg*x+a*.32, z+c*.42) for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))], RF+.06), lay([(sg*x+a*.22, z-.1+c*.2) for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))], RF+.62)], 'smooth')
    # the walk from its after end to the mast
    w = mirror([(.9, 16.3), (1.0, 18.2)]); deck_plate(B, w, 21.95, .09, 'dark'); lines_on(B, [(.95, 18.1), (.85, 16.35), (-.85, 16.35), (-.95, 18.1)], 21.95, h=1.05, wires=4, every=.5); [B.side([(19.7, 20.9), (20.1, 21.8), (16.4, 21.86), (16.4, 21.7)], .07, q*.7, mat='grey') for q in (-1, 1)]
    # the rangefinder: a round fronted column, the square shouldered boxes its arms come out of, a taller house over them
    z = 22.35; D_ = lambda k, d=0.0: [(1.32*k*math.sin(a), z+d+(1.32 if math.cos(a) > 0 else 1.28)*k*math.cos(a)) for a in [2*pi*i/36 for i in range(36)]]; q = lambda o_: o_[::-1]; B.loft([lay(q(D_(1)), RF), lay(q(D_(1)), RH)], 'smooth', caps=False); B.loft([lay(q(D_(1.06, .1)), RH-.02), lay(q(D_(1.1, .14)), RH+.06), lay(q(D_(1.1, .14)), 28.1), lay(q(D_(1.04, .12)), 28.28), lay(q(D_(.5, .1)), 28.36)], 'smooth'); B.tube(lay(q(D_(1.12, .14)), RH+.05), .035, 5, 'grey', closed=True); B.tube(lay(q(D_(1.03)), RF+.06), .04, 5, 'grey', closed=True)
    for s in (1, -1):
        b = [(s*x, y, c) for x, y, c in ((1.0, 25.1, 0), (2.0, 25.1, 0), (2.28, 25.32, 0), (2.28, 26.4, 0), (2.05, 26.72, 0), (1.0, 26.72, 0))]; R_ = [[(x, y, z+e) for x, y, _ in b] for e in (-.72, .62)]; B.loft(R_ if s < 0 else [r[::-1] for r in R_], 'smooth'); B.loft([[(s*1.0, 24.3, z-.3), (s*1.3, 24.3, z-.3), (s*1.3, 24.3, z+.3), (s*1.0, 24.3, z+.3)][::s], [(s*1.0, 25.12, z-.6), (s*2.05, 25.12, z-.6), (s*2.05, 25.12, z+.5), (s*1.0, 25.12, z+.5)][::s]], 'grey')
        B.box(.06, .9, .95, s*2.3, 25.88, z-.02, .05, 'grey'); B.lathe([(.4, 2.25), (.4, 2.45), (.34, 2.5), (.34, 3.6), (.37, 3.63), (.37, 3.75), (.33, 3.78), (.33, 4.65), (.38, 4.7), (.38, 5.5), (.3, 5.58), (0, 5.58)], 0, 25.9, z, 'x' if s > 0 else '-x', 26, 'smooth')
        for v, d in ((25.9, .42), (26.12, .4)): B.cyl(.07, .5, s*2.55, v, z+d, 'x', 10, .01, 'smooth'); B.cyl(.07, .5, s*4.7, v-.05, z+.38, 'x', 10, .01, 'smooth')
        B.cyl(.14, .1, s*5.1, 25.9, z+.38, 'z', 16, .02, 'dark'); [B.tube([(s*2.3, v, z+d), (s*5.5, v, z+d)], .022, 5, 'rail') for v, d in ((26.42, .25), (26.42, -.3), (25.35, .3), (25.35, -.35))]; [B.tube([(s*x, 25.35, z-.35), (s*x, 26.42, z-.3)], .016, 4, 'rail') for x in (3.3, 4.4, 5.5)]; B.tube([(s*2.3, 25.35, z+.3), (s*5.5, 25.35, z+.3)], .03, 5, 'grey'); B.beam((s*3.9, 25.33, z-.35), (s*3.9, 25.33, z+.35), .3, .04, 'dark')
    # the mattress of her radar before the upper house: fifteen dark panes in a pale frame
    x0, x1, y0, y1, zm = -1.78, 1.78, 26.35, 28.0, z+1.95
    B.box(x1-x0, y1-y0, .04, 0, (y0+y1)/2, zm, .01, 'black'); [B.beam((lerp(x0, x1, i/5), y0, zm+.03), (lerp(x0, x1, i/5), y1, zm+.03), .05, .05, 'smooth') for i in range(6)]; [B.beam((x0, lerp(y0, y1, j/3), zm+.03), (x1, lerp(y0, y1, j/3), zm+.03), .05, .05, 'smooth') for j in range(4)]; [B.beam((x0, lerp(y0, y1, j/3), zm-.03), (x1, lerp(y0, y1, j/3), zm-.03), .05, .05, 'grey') for j in range(4)]; [B.beam((q_*.8, v, z+1.3), (q_*.8, v, zm), .07, .08, 'grey') for q_ in (-1, 1) for v in (26.8, 27.7)]
    B.push(T(0, RH+.1, z-1.25) @ RY(pi)); B.door(0, 0, 0, 'z+', .6, 1.3); B.pop()
    # the lantern over all
    B.lathe([(.45, 28.3), (.45, 28.42), (.16, 28.5), (.13, 29.6), (.3, 29.66), (.3, 29.78), (.12, 29.82), (.1, 30.35), (.42, 30.4), (.42, 30.47), (.06, 30.5), (.05, 30.65), (0, 30.65)], 0, 0, z, 'y', 20, 'grey'); [B.lathe([(.08, 0), (.09, .06), (.09, .2), (0, .26)], .24*math.cos(a), 29.8, z+.24*math.sin(a), 'y', 10, 'glass') for a in (.6, 2.2, 3.8, 5.3)]; B.rod((0, 30.0, z), (.9, 30.25, z-.1), .02, 5, 'grey'); [B.rod((.9, 30.25, z-.1), (.9+.2*math.cos(a), 30.27, z-.1+.2*math.sin(a)), .012, 4, 'grey') for a in (0, 2.1, 4.2)]; B.rungs(-1.5, RF+.2, 28.1, z-.3, 'x-', .36, .3, .1)
    # the yards at its foot, out to either side, the raked spreaders of her aerials
    for sg in (1, -1):
        for z0, z1 in ((25.0, 25.6), (19.2, 17.4)): a, b = (sg*1.9, 21.7, z0), (sg*6.25, 21.77, z1); B.tube([a, b], .07, 8, 'smooth'); [B.box(.05, .12, .05, *(lerp(a[k], b[k], t)-(.1 if k == 1 else 0) for k in range(3)), .01, 'dark') for t in (.3, .5, .7, .92)]; B.rod((sg*4.4, 21.73, lerp(z0, z1, .57)), (sg*2.1, 20.9, z0-.1), .03, 5, 'grey')


def aft_mast(B):
    "her pole mast stands clear astern of the tower, held off it by two legs, pegs for the feet up its fore side"
    zf, zt = 16.57, 16.7; B.lathe([(.4, 0), (.4, .1), (.3, .2)], 0, 11.6, zf, 'y', 20, 'grey'); pole(B, (0, 11.55, zf), (0, 30.9, zt), table([(11.5, .3), (20, .26), (27, .19), (30.9, .13)]), 20); pole(B, (0, 29.1, zt+.22), (0, 32.7, zt+.24), table([(29.1, .09), (32.7, .04)]), 10); [B.cube(.3, .1, .5, 0, v, zt+.1, 'grey') for v in (29.3, 30.6)]
    for k in range(52): v = 12.4+.34*k; B.beam((0, v, zf+.22), (0, v, zf+.58-.1*(v > 24)), .13, .05, 'smooth')
    for q in (-1, 1): B.tube([(q*1.0, 21.2, 18.54), (q*1.0, 15.9, 19.3)], .1, 9, 'grey'); B.tube([(q*.95, 21.9, 17.2), (q*.16, 21.4, zt)], .05, 7, 'grey'); B.tube([(q*2.2, 12.35, 16.2), (q*.15, 16.2, zf-.05)], .06, 7, 'grey')
    yard_on(B, 29.9, zt-.1, 2.4, .05); B.lathe([(.34, 0), (.34, .12), (0, .14)], 0, 24.6, zt, 'y', 18, 'grey'); B.rod((0, 20.6, zt), (0, 20.6, zt-.7), .04, 6, 'smooth')


# ---- her funnel -----------------------------------------------------------------------------------------------------------------------------------------------
GL = [(0, -2.5), (.9, -2.5), (2.33, -2.3), (3.05, -.3), (3.5, 2.02), (4.0, 2.5), (4.6, 4.4), (4.74, 6.3), (4.55, 7.3), (3.86, 8.75), (2.62, 10.24), (1.55, 11.16), (0, 11.2)]


def funnel(out):
    A = P('Funnel'); out.append(A); A.crease = 30; R = lambda w, za, zf, v, e=2.5, n=12: lay(fo(w, za, zf, n, e), v)
    # the casing flares forward into her deck, and goes up plain and upright through the gallery
    A.loft([R(2.75, .5, 8.75, DM-.02), R(2.6, .55, 8.55, 8.2), R(2.42, .62, 8.1, 9.6), R(2.34, .68, 7.7, 11.2), R(2.3, .7, 7.58, 13.5)], 'grey', caps=False); A.loft([R(2.3, .7, 7.58, 13.5), R(2.3, .7, 7.55, 16.6)], 'grey', caps=False); A.loft([R(2.3, .7, 7.55, 16.6), R(2.28, .7, 7.55, 18.15)], 'dark', caps=False); [A.tube(R(2.3*1.004+.0, .69, 7.6, v), .02, 5, 'grey', closed=True) for v in (11.3, 12.5, 13.6, 14.6)]; A.tube(R(2.77, .48, 8.78, DM+.05), .045, 5, 'dark', closed=True)
    # her cap: a broad flat lid in black, its edge rolled up to a lip, the mouths of two great pipes and three small let into it
    zc = 4.05; A.loft([R(2.25, .72, 7.5, 18.05), R(2.36, .1, 8.05, 18.1, 2.3), R(2.52, -.08, 8.25, 18.34, 2.2), R(2.5, -.06, 8.22, 18.55, 2.2), R(2.22, .08, 7.9, 18.66, 2.3), R(2.06, .1, 7.64, 18.9, 2.5), R(2.06, .1, 7.64, 19.2, 2.5), R(1.94, .22, 7.52, 19.21, 2.5), R(1.92, .24, 7.5, 18.86, 2.5)], 'black', caps=False); t = R(1.93, .23, 7.51, 18.87, 2.5); A.loft([lay([(x, z) for x, y, z in t], 18.9), lay([(x, z) for x, y, z in t], 19.06)], 'deck'); A.tube(R(2.0, .16, 7.58, 19.22, 2.5), .05, 6, 'black', closed=True); A.tube(R(2.53, -.1, 8.27, 18.45, 2.2), .035, 5, 'dark', closed=True)
    for z in (5.55, 2.95): A.lathe([(.78, 18.86), (.78, 19.2), (.7, 19.26), (.64, 19.2), (.64, 18.5)], .12, 0, z, 'y', 36, 'black'); A.cyl(.64, .02, .12, 18.75, z, 'y', 30, 0, 'black')
    for x, z, r in ((1.2, 6.7, .3), (-1.1, 4.25, .26), (1.3, 4.3, .2), (-.9, 1.3, .24), (.9, 1.2, .18), (-.9, 6.8, .2)): A.lathe([(r, 18.86), (r, 19.1), (r-.05, 19.12), (r-.06, 18.9)], x, 0, z, 'y', 18, 'black'); A.cyl(r-.05, .02, x, 18.95, z, 'y', 14, 0, 'black')
    # the gallery for her lamps: a boat of riveted plate right round her, its floor in red
    fl = whole(GL); deck_plate(A, fl, FL, .1, 'lino'); q = smooth_(GL[1:-1], 1); m = lambda s, k, y, e: [(s*x*k, y, 4+(z-4)*e) for x, z in q]
    for c in (q[0], q[-1]):                                                               # closed across her middle line at both ends
        e = lambda k, y, h: [(c[0]*k*(1-2*i/6), y, 4+(c[1]-4)*h) for i in range(7)]; r = [e(.955, 14.96, .965), e(.985, 15.15, .985), e(1.0, 16.3, 1.0)]; r = r if c[1] < 4 else [a[::-1] for a in r]
        sheet_(A, r, 'smooth'); sheet_(A, [[(x, y, 4+(z-4)*.99) for x, y, z in a] for a in r[::-1]], 'grey'); A.tube(e(1.0, 16.31, 1.0), .04, 6, 'deck')
    for s in (1, -1):
        r = [m(s, .955, 14.96, .965), m(s, .985, 15.15, .985), m(s, 1.0, 16.3, 1.0)]; r = r if s > 0 else [c[::-1] for c in r]; sheet_(A, r, 'smooth'); sheet_(A, [[(x*.985, y, 4+(z-4)*.99) for x, y, z in c] for c in r[::-1]], 'grey'); A.tube(m(s, 1.0, 16.31, 1.0), .04, 6, 'deck'); [A.lathe([(.03, 0), (.03, .03), (0, .035)], x*1.0, 16.18, 4+(z-4)*1.0, 'x' if s > 0 else '-x', 5, 'grey') for x, _, z in m(s, 1.003, 0, 1.0)[::1]]
        for z, x in ((-1.4, 2.5), (1.0, 2.9), (3.2, 4.0), (5.0, 4.4), (6.8, 4.4)): a = 2.2 if z > .9 else .8; bracket(A, (s*a, max(z, .75)), (s*x, z), FL-.1, 1.9, .07)
        bracket(A, (s*1.1, 7.5), (s*1.6, 10.9), FL-.1, 1.9, .07)
        LAMPS.append((s*3.67, FL+.02, 6.9, s)); LAMPS.append((s*2.3, FL+.02, -.9, 2*s)); A.lathe([(.62, 0), (.62, .05), (0, .05)], s*3.67, FL, 6.9, 'y', 28, 'grey'); A.lathe([(.5, 0), (.5, .05), (0, .05)], s*1.75, FL, -1.3, 'y', 28, 'grey')
        for x, z, a in ((2.9, 9.1, .7), (1.9, 10.2, .4)): chest(A, s*x, FL, z, 1.0, .62, .55, s*a+pi)
        for x, z, a in ((3.1, 2.2, 1.45),): chest(A, s*x, FL, z, .8, .6, .45, s*a+pi)
        A.lathe([(.14, 0), (.1, .5), (.05, .62), (0, .62)], s*2.75, FL, 3.3, 'y', 12, 'red'); A.ring(.95, .03, s*2.6, FL+.02, 4.9, 'y', 28, 4, 'yellow'); [A.lathe([(.42, 0), (.42, .05), (0, .05)], s*x, FL, z, 'y', 24, 'grey') for x, z in ((1.62, 9.2), (3.85, 4.0))]
        # steam pipes and rungs up the casing, the louvred box at its foot, the great cowls either side of its front
        for z, r, v in ((6.9, .1, 18.0), (6.45, .06, 17.7), (2.0, .11, 18.0), (1.6, .06, 17.6)): x = s*2.32*(max(0, 1-abs((z-4.13)/3.45)**2.5))**(1/2.5)+s*r; A.tube([(x+s*.1, DM+.1, z), (x+s*.05, 10.2, z), (x, 12, z), (x, v, z)], r, 9, 'grey')
        A.rungs(s*2.36, 8.0, 14.9, 4.9, X_(s), .44, .34, .16); A.rungs(s*2.3, 15.3, 18.0, 5.3, X_(s), .42, .33, .13); A.ring(.3, .02, s*2.33, 17.2, 3.4, 'x', 18, 4, 'rail')
        b = side([(2.3, 2.7), (3.75, 2.7), (3.75, 5.5), (2.3, 5.5)], s); A.prism(b, DM, 9.55, 'grey', bottom=False); A.cube(.05, 1.25, 2.6, s*3.76, 8.78, 4.1, 'black'); [A.box(.3, .07, 2.85, s*3.84, 8.3+.3*k, 4.1, .02, 'grey', RZ(-s*.28)) for k in range(5)]; A.cube(1.3, 1.2, .05, s*3.05, 8.78, 5.51, 'black'); [A.box(1.45, .07, .3, s*3.05, 8.3+.3*k, 5.6, .02, 'grey', RX(.28)) for k in range(5)]
        for x, z, v, r, a in ((1.55, 9.2, 10.35, .5, .25), (3.1, 8.0, 9.9, .44, .5)):
            A.lathe([(r*.98, DM), (r*.98, DM+.14), (r*.8, DM+.18), (r*.8, v-.75)], s*x, 0, z, 'y', 26, 'grey'); A.ring(r*.82, .03, s*x, v-1.0, z, 'y', 24, 5, 'grey')
            with A.at(T(s*x, v-.75, z) @ RY(s*a)): C = [[(r*.8*k*math.cos(t), r*.95*(1-math.cos(u))*.9+r*.8*k*math.sin(u)*-math.sin(t)*1.0+0*u+r*.55*math.sin(u), r*.95*math.sin(u)*.9+r*.8*k*math.cos(u)*math.sin(t)) for t in [2*pi*i/24 for i in range(24)]] for u, k in ((0, 1), (.35, 1.02), (.75, 1.08), (1.15, 1.18), (1.5, 1.3))]; A.loft([c[::-1] for c in C], 'grey', caps=False); A.tube(C[-1], .04, 6, 'grey', closed=True); A.add([(x_*.97, y_, z_-.05) for x_, y_, z_ in C[-1]], [tuple(range(24)), tuple(range(24))[::-1]], 'black')
        A.loft([[(s*3.0, DM, 9.4), (s*3.9, DM, 9.4), (s*3.9, DM, 10.8), (s*3.0, DM, 10.8)][::s], [(s*3.0, 9.4, 9.4), (s*3.6, 9.2, 9.4), (s*3.6, 9.2, 9.9), (s*3.0, 9.4, 9.9)][::s]], 'grey')
        siren = s*.8; A.lathe([(.1, 0), (.1, .25), (.17, .33), (.17, .85), (.11, 1.0), (0, 1.02)], siren, 16.5, 7.85, 'y', 16, 'grey'); A.beam((siren, 16.45, 7.4), (siren, 16.45, 8.0), .1, .08, 'grey')
    # her mainmast steps in the cap's after edge: a pole, two legs forward, the lower yard with its struts
    z = .3; pole(A, (0, 14.9, -.1), (0, 31.1, z), table([(14.9, .24), (24, .19), (28, .11), (31.1, .05)]), 18)
    for q in (-1, 1): A.tube([(q*1.35, 18.9, 3.9), (q*.1, 24.6, .55)], .11, 10, 'grey'); A.rod((q*.72, 21.7, 2.25), (0, 21.5, .1), .045, 6, 'grey'); A.rod((q*2.6, 23.66, z-.1), (q*.14, 21.9, .1), .05, 7, 'grey')
    yard_on(A, 23.7, z-.1, 5.9, .085); yard_on(A, 30.1, z-.1, 3.3, .05); [A.beam((0, 17.2+.34*k, z-.35), (0, 17.2+.34*k, z-.62), .12, .05, 'grey') for k in range(32)]
    o = [(.75, -3.6), (.75, -2.4), (-.75, -2.4), (-.75, -3.6)]; deck_plate(A, o, 15.2, .07, 'grey'); lines_on(A, [(.72, -2.45), (.72, -3.55), (-.72, -3.55), (-.72, -2.45)], 15.2, h=1.05, every=.6); [A.beam((q*.6, 14.9, -2.3), (q*.6, 15.1, -3.5), .06, .12, 'grey') for q in (-1, 1)]; A.cyl(.3, .5, 0, 16.0, -3.0, 'z', 18, .04, 'smooth'); A.lathe([(.08, 0), (.07, .6)], 0, 15.2, -3.0, 'y', 10, 'grey')


# ---- the two after directors, her boats, cranes and catapult --------------------------------------------------------------------------------------------------
def midships(out):
    A = P('Midships'); out.append(A)
    for sg in (1, -1):
        o = side([(4.1, -.75), (6.3, -.75), (6.75, .1), (6.75, 2.5), (6.3, 2.95), (4.1, 2.95)], sg); A.prism(o, DM-.02, 9.98, 'grey', bottom=False, top=False); deck_plate(A, side([(4.0, -.85), (6.35, -.85), (6.85, .05), (6.85, 2.55), (6.35, 3.05), (4.0, 3.05)], sg), 10.05, .08, 'deck'); footband(A, o, DM); director(A, sg*5.3, 10.05, 13.72, 1.3, sg*.05); A.rungs(sg*5.3, DM+.2, 10.0, 2.96, 'z+', .42, .3, .12); A.port(sg*6.76, DM+1.5, 1.2, X_(sg), .17); A.push(T(sg*5.3, DM+.1, -.76) @ RY(pi)); A.door(0, 0, 0, 'z+', .7, 1.62); A.pop(); hose_(A, sg*6.77, DM+1.3, 1.9, sg*pi/2)


def house_(p, H, secs, panes, front=None, back=None, mat='strip'):
    "a boat's house: sections (z, half-breadth at its foot and eave, heights of foot, eave and crown), glass let into its sides and its front"
    R = []
    for z, w0, w1, y0, y1, yc in secs: a = [(w0, y0, z), (w1, y1, z), (w1*.82, lerp(y1, yc, .62), z), (w1*.45, lerp(y1, yc, .93), z), (0, yc, z)]; R.append(a+[(-x, y, z_) for x, y, z_ in a[-2::-1]])
    p.loft(R[::-1], mat)
    f = lambda a, b, u, v: tuple(lerp(lerp(a[0][k], b[0][k], u), lerp(a[1][k], b[1][k], u), v) for k in range(3))
    for n, u0, u1, v0, v1 in panes:
        for sg in (1, -1):
            a, b = [[(sg*(q[k][0]+.012), q[k][1], q[k][2]) for k in (0, 1)] for q in (R[n], R[n+1])]; q = [f(a, b, u, v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]; p.add(q, [(0, 1, 2, 3), (3, 2, 1, 0)], 'glass'); p.tube(q, .02, 4, mat, closed=True)
    for r, e in ((R[0], front), (R[-1], back)):
        for u0, u1 in e or ():
            s_ = .014 if r is R[0] else -.014; a, b = [(r[0][0], r[0][1], r[0][2]+s_), (r[1][0], r[1][1], r[1][2]+s_)], [(r[-1][0], r[-1][1], r[-1][2]+s_), (r[-2][0], r[-2][1], r[-2][2]+s_)]; q = [f(a, b, u, v) for u, v in ((u0, .3), (u1, .3), (u1, .92), (u0, .92))]; p.add(q, [(0, 1, 2, 3), (3, 2, 1, 0)], 'glass'); p.tube(q, .02, 4, mat, closed=True)


def grab_(p, q, h=.16, r=.018):
    "a white grab rail over a line of points, its feet under it"
    p.tube([q[0]]+[(x, y+h, z) for x, y, z in q]+[q[-1]], r, 5, 'white'); [p.rod((x, y, z), (x, y+h, z), r*.8, 4, 'white') for x, y, z in q[1:-1]]


def bitts_(p, at, H, ts):
    for t in ts:
        for sg in (1, -1): a, b, c = at(t, 1); p.beam((sg*(a-.16), b+.05, c-.13), (sg*(a-.16), b+.05, c+.13), .05, .05, 'white'); p.rod((sg*(a-.16), b-.1, c), (sg*(a-.16), b+.05, c), .03, 5, 'white')


def pinnace_top(p, L, B, H, at):
    "the forward pair: a glazed wheelhouse with a raked screen, an open well abaft it, hand rails along her foredeck"
    y0 = H-.16; house_(p, H, [(L*.17, B*.27, B*.2, y0, H+.62, H+.72), (L*.135, B*.335, B*.27, y0, H+.72, H+.86), (L*.03, B*.35, B*.3, y0, H+.74, H+.9), (-L*.035, B*.35, B*.3, y0, H+.72, H+.86)], [(0, .18, .85, .4, .9), (1, .06, .46, .36, .9), (1, .54, .95, .36, .9), (2, .12, .85, .36, .9)], [(.06, .33), (.38, .62), (.67, .94)])
    for sg in (1, -1): grab_(p, [(sg*B*.24, H+.8, L*(.12-.04*k)) for k in range(4)], .1); grab_(p, [(sg*(at(t, 1)[0]*.62), at(t, 1)[1]-.13, t*L/2) for t in (.36, .48, .6, .72)], .34); p.box(.34, .1, L*.27, sg*B*.28, 1.0, -L*.23, .02, 'strip')
    p.box(B*.55, .1, .45, 0, 1.0, -L*.38, .02, 'strip'); p.box(.5, .5, .9, 0, .85, -L*.12, .06, 'white'); bitts_(p, at, H, (-.8, -.1, .25, .84))
    x, z = .32, L*.255; y = at(.51, 1)[1]-.14; p.lathe([(.07, 0), (.07, .2), (.1, .24)], x, y, z, 'y', 12, 'white'); p.lathe([(0, -.14), (.1, -.1), (.13, .06), (.15, .1)], x, y+.3, z, 'z', 14, 'white'); p.lathe([(.13, 0), (.13, .08), (0, .14)], -x, y, L*.3, 'y', 14, 'white')


def barge_top(p, L, B, H, at):
    "the after pair: a long foredeck, a well for her coxswain with its cowls, a low cabin with a canvas-topped roof, red cushions round the after well"
    y0 = H-.16; house_(p, H, [(L*.03, B*.36, B*.33, y0, H+.34, H+.46), (-L*.01, B*.37, B*.34, y0, H+.38, H+.66), (-L*.19, B*.37, B*.34, y0, H+.38, H+.66), (-L*.235, B*.36, B*.33, y0, H+.34, H+.5)], [(1, .1, .42, .42, .86), (1, .56, .88, .42, .86)])
    p.loft([[(-B*.3, H+.5, z), (-B*.27, H+.69, z), (0, H+.76, z), (B*.27, H+.69, z), (B*.3, H+.5, z)] for z in (-L*.215, L*.005)], 'strip')
    for sg in (1, -1):
        grab_(p, [(sg*B*.33, H+.44, L*(.02-.06*k)) for k in range(5)], .07); grab_(p, [(sg*(at(t, 1)[0]*.7), at(t, 1)[1]-.13, t*L/2) for t in (.26, .38, .5, .62, .74)], .34)
        p.box(.36, .12, L*.16, sg*B*.25, 1.02, -L*.325, .03, 'red'); p.box(.3, .12, L*.06, sg*B*.24, 1.05, L*.08, .03, 'red'); y = at(.2, 1)[1]-.14; z = L*.135; x = sg*B*.2; p.lathe([(.11, 0), (.11, .24), (.15, .3)], x, y, z, 'y', 14, 'white'); p.lathe([(0, -.2), (.14, -.15), (.18, .05), (.2, .12)], x, y+.38, z, 'z', 16, 'white')
    p.box(B*.5, .12, .36, 0, 1.02, -L*.4, .03, 'red'); bitts_(p, at, H, (-.86, .05, .22, .86)); t = .45; p.lathe([(.26, 0), (.26, .08), (.2, .16), (0, .18)], 0, at(t, 1)[1]-.14, t*L/2, 'y', 18, 'white')


def boats(out):
    A = P('Boats'); out.append(A); A.crease = 30
    for sg in (1, -1):
        A.push(T(sg*4.55, 0, 14.25) @ RY(sg*.085)); launch_(A, 0, 7.98, 0, 11.3, 2.75, 1.62, wells=[(2, 11)], top=pinnace_top); [A.loft([[(e*.95, DM, z-.1), (e*1.15, DM, z-.1), (e*1.15, DM, z+.1), (e*.95, DM, z+.1)][::e], [(e*.5, 8.35, z-.1), (e*.95, 8.75, z-.1), (e*.95, 8.75, z+.1), (e*.5, 8.35, z+.1)][::e]], 'wood') for z in (-3.0, .2, 3.2) for e in (1, -1)]; [A.beam((-1.15, DM+.1, z), (1.15, DM+.1, z), .16, .2, 'grey') for z in (-3.0, .2, 3.2)]; A.pop()
        A.push(T(sg*5.5, 0, -13.45) @ RY(sg*.03)); launch_(A, 0, 8.3, 0, 10.6, 2.6, 1.45, wells=[(2, 7), (13, 15)], top=barge_top); [A.beam((-1.5, DM+.42, z), (1.2, DM+.42, z), .16, .22, 'grey') for z in (-3.2, 0, 3.2)]; [A.beam((e, DM-.1, z), (e, DM+.4, z), .13, .13, 'grey') for z in (-3.2, 0, 3.2) for e in (-1.1, .0)]; A.pop()
        for z in (-16.65, -13.45, -10.25): A.beam((sg*3.6, DM-.2, z), (sg*6.9, DM-.2, z), .16, .22, 'grey'); A.rod((sg*3.7, DM-1.5, z), (sg*6.5, DM-.3, z), .06, 7, 'grey'); A.rod((sg*6.75, DM-.2, z), (sg*6.75, DM+1.0, z), .035, 5, 'grey')
        # the pulling boat in its davits at her rail
        z, xb = -.2, sg*9.55; v = 5.62; white_(A, A.whaleboat, xb, v, z, 8.7, 2.3, 1.05, yaw=0, cover=False, gripes=())
        for e in (-3.0, 3.0):
            a = sg*8.15; A.lathe([(.26, 0), (.26, .1), (.16, .28), (.15, .9), (0, .9)], a, on(8.1, z+e), z+e, 'y', 16, 'smooth'); q = [(a, on(8.1, z)+.2, z+e), (a, v+1.5, z+e), (a+sg*.12, v+2.1, z+e), (a+sg*.5, v+2.45, z+e), (xb, v+2.55, z+e)]; A.tube(q, .085, 9, 'smooth'); A.rod((xb, v+2.45, z+e), (xb, v+.95, z+e*.95), .016, 4, 'rail'); A.box(.16, .28, .16, xb, v+1.1, z+e*.96, .03, 'dark'); A.rod((xb+.1, v+2.4, z+e), (xb+.1, v+1.1, z+e*.95), .016, 4, 'rail')
        for e in (-2.5, 2.5): A.lathe([(.3, 0), (.3, .06), (.12, .1), (.1, .55)], xb, on(9.5, z+e), z+e, 'y', 14, 'smooth'); A.beam((xb-.4, v-.02, z+e), (xb+.4, v-.02, z+e), .12, .1, 'grey')
        x, z = 7.4, -4.6; smoke_(A, sg*x, on(x, z), z)


        # the skids across the open deck between, their wooden chocks stood empty
        for a, b in ((3.45, 3.4), (4.85, 4.25)): A.beam((sg*a, DM-.14, -1.95), (sg*b, DM-.14, -9.05), .14, .18, 'grey')
        for z in (-3.6, -5.3, -7.3): x0, x1 = 3.43, lerp(4.85, 4.25, (-1.95-z)/7.1); A.beam((sg*x0, DM-.14, z), (sg*x1, DM-.14, z), .1, .14, 'grey')
        for z in (-5.3, -7.3): A.rod((sg*3.43, DM-.2, z), (sg*3.3, on(3.3, z), z+.5), .06, 7, 'grey'); A.rod((sg*3.43, DM-.2, z), (sg*3.3, on(3.3, z), z-1.0), .05, 7, 'grey'); A.rod((sg*4.5, DM-.2, z), (sg*3.5, on(3.5, z)+1.2, z), .045, 6, 'grey'); [A.loft([[(sg*(c+e*.35-.2), DM, z-.1), (sg*(c+e*.35+.2), DM, z-.1), (sg*(c+e*.35+.2), DM, z+.1), (sg*(c+e*.35-.2), DM, z+.1)][::sg], [(sg*(c+e*.75-.1), DM+.95, z-.1), (sg*(c+e*.75+.1), DM+.95, z-.1), (sg*(c+e*.75+.1), DM+.95, z+.1), (sg*(c+e*.75-.1), DM+.95, z+.1)][::sg]], 'wood') for c in (4.0,) for e in (-1, 1)]
    for x, z in ((-.9, -4.5), (-1.3, -6.5), (.9, -4.5)): v = on(x, z); A.lathe([(.36, 0), (.36, .08), (.29, .12), (.29, 1.8), (.24, 1.92), (0, 1.94)], x, v, z, 'y', 20, 'grey')
    hatch(A, 1.0, on(1, -6.8), -6.8, 1.1, 1.5); A.box(1.0, 1.1, 1.3, 2.6, on(2.6, -8)+.55, -8.0, .04, 'grey')

def cranes(out):
    "her two big cranes: a round pillar out of her upper deck, the winch house turning on it, a post with its sheaves, and the long girder of the jib laid aft along her"
    for sg, nm in ((1, 'Crane_P'), (-1, 'Crane_S')):
        C = P(nm); out.append(C); C.crease = 28; x, z = sg*8.2, .3; C.lathe([(1.05, on(8.2, z)-.05), (1.05, on(8.2, z)+.1), (.82, on(8.2, z)+.3), (.78, 7.4), (1.05, 7.7), (1.05, 7.9), (0, 7.9)], x, 0, z, 'y', 32, 'grey')
        with C.at(T(x, 0, z) @ RY(pi+sg*.045)):
            C.lathe([(1.2, 7.9), (1.25, 7.96), (1.25, 8.14), (1.1, 8.2), (0, 8.2)], ax='y', seg=36, mat='smooth'); C.box(1.9, .9, 2.5, 0, 8.6, -.35, .08, 'smooth'); C.loft([lay([(-.9, -1.5), (.9, -1.5), (.9, .5), (-.9, .5)], 9.02), lay([(-.55, -1.3), (.55, -1.3), (.5, .1), (-.5, .1)], 9.5)], 'smooth'); [C.cyl(.34, .9, e, 9.3, -.95, 'x', 22, .04, 'smooth') for e in (-.55, .55)]; C.cyl(.42, .5, 0, 9.35, .2, 'x', 22, .03, 'dark'); [C.cyl(.3, .22, e*1.02, 8.65, -.5+.9*k, 'x', 18, .03, 'smooth') for e in (-1, 1) for k in (0, 1)]
            C.loft([lay([(-.34, .2), (.34, .2), (.34, .85), (-.34, .85)], 8.9), lay([(-.2, .32), (.2, .32), (.2, .72), (-.2, .72)], 11.45)], 'smooth'); [C.cyl(.34, .09, e, 11.55, .55, 'x', 24, .02, 'smooth') for e in (-.14, .14)]; C.cyl(.1, .6, 0, 11.55, .55, 'x', 12, .01, 'dark'); [C.beam((0, 11.55, .55), (0, 11.55+.3*math.cos(a), .55+.3*math.sin(a)), .36, .03, 'grey') for a in [pi*k/3 for k in range(6)]]
            p = side([(.95, -1.7), (1.7, -1.7), (1.7, .4), (.95, .4)], 1); deck_plate(C, p, 8.3, .05, 'dark'); lines_on(C, [(1.66, .35), (1.66, -1.65), (1.0, -1.65)], 8.3, h=1.0, wires=2, every=.8); C.handwheel(.24, 1.25, 9.35, -.2, ax='y', mat='smooth', knob=False); C.rod((1.25, 8.3, -.2), (1.25, 9.35, -.2), .04, 7, 'smooth'); C.handwheel(.2, 1.3, 9.2, -.9, ax='y', mat='smooth', knob=False); C.rod((1.3, 8.3, -.9), (1.3, 9.2, -.9), .04, 7, 'smooth')
            # the jib
            Z0, Z1 = 1.0, 17.9; wd = lambda q: lerp(.72, .26, (q-Z0)/(Z1-Z0)); ya, yb = (lambda q: lerp(8.35, 8.32, (q-Z0)/(Z1-Z0))), (lambda q: 8.32+.62*math.sin(pi*(.28+.62*(q-Z0)/(Z1-Z0))))
            for e in (-1, 1): C.beam((e*wd(Z0), ya(Z0), Z0), (e*wd(Z1), ya(Z1), Z1), .12, .1, 'smooth'); C.tube([(e*wd(q), yb(q), q) for q in [lerp(Z0, Z1, i/12) for i in range(13)]], .05, 6, 'smooth'); N = 15; [C.beam((e*wd(q), ya(q), q), (e*wd(q), yb(q), q), .05, .07, 'smooth') for q in [lerp(Z0, Z1, i/N) for i in range(N+1)]]; [C.rod((e*wd(lerp(Z0, Z1, i/N)), ya(8), lerp(Z0, Z1, i/N)), (e*wd(lerp(Z0, Z1, (i+1)/N)), yb(lerp(Z0, Z1, (i+1)/N)), lerp(Z0, Z1, (i+1)/N)), .028, 5, 'smooth') for i in range(N)]
            for i in range(16): q = lerp(Z0, Z1, i/15); C.beam((-wd(q), ya(q), q), (wd(q), ya(q), q), .06, .06, 'smooth'); C.beam((-wd(q), yb(q), q), (wd(q), yb(q), q), .05, .05, 'smooth')
            C.ring(.38, .05, 0, 8.55, Z1+.2, 'x', 26, 6, 'smooth'); [C.rod((0, 8.55, Z1+.2), (0, 8.55+.38*math.cos(a), Z1+.2+.38*math.sin(a)), .03, 5, 'smooth') for a in [pi*k/3 for k in range(6)]]; C.cyl(.08, .5, 0, 8.55, Z1+.2, 'x', 12, .01, 'dark'); [C.rod((e*.14, 11.85, .6), (e*.1, 8.95, q), .016, 4, 'rail') for e in (-1, 1) for q in (Z1+.1, 11.5)]; C.lathe([(.05, .45), (.16, .2), (.16, .0), (0, -.1)], 0, 7.75, Z1-.5, 'y', 12, 'dark'); C.rod((0, 8.4, Z1-.5), (0, 8.1, Z1-.5), .02, 4, 'rail')
        xr, zr = x-sg*math.sin(.045)*15.8, z-15.8; C.beam((xr, DM-.1, zr), (xr, 8.3, zr), .12, .12, 'grey'); C.beam((xr-sg*1.2, DM-.15, zr), (xr+sg*.1, DM-.15, zr), .12, .14, 'grey')


def catapult(out):
    A = P('Catapult_Seat'); out.append(A); x, y, z = CAT; A.lathe([(2.42, DM-.02), (2.42, DM+.1), (2.36, DM+.14), (2.36, 9.1)], 0, 0, z, 'y', 48, 'grey'); A.ring(2.38, .025, 0, 8.4, z, 'y', 48, 4, 'grey')
    o = [(x_, z_) for x_, z_ in ring_(0, z, 3.15, 10, pi/10)[:-1]]; deck_plate(A, o[::-1], 9.2, .1, 'deck'); [A.tube([(a*k, 9.2-v, z+(b-z)*k) for a, b in o], r, 5, 'grey', closed=True) for k, v, r in ((1.0, .06, .05), (.9, .3, .04))]; A.lathe([(1.9, 9.2), (1.9, 9.3), (1.6, 9.36), (1.5, y-.02), (0, y)], 0, 0, z, 'y', 48, 'grey'); A.bolts(32, 1.76, 0, 9.3, z, r=.026)
    for t in [2*pi*(k+.5)/10 for k in range(10)]: A.push(T(0, 0, z) @ RY(t)); A.side([(2.34, 8.2), (2.34, 9.1), (3.0, 9.1), (3.0, 9.0)], .05, 0, mat='grey'); A.pop()
    for t in (.8, 2.3, -.8, -2.3): A.push(T(0, 0, z) @ RY(t)); A.port(0, 8.3, 2.37, 'z+', .17); A.pop()
    for q in (-1, 1): chest(A, q*3.3, DM, z+3.4, 1.0, .7, .6, 0, 'grey'); cable_drum(A, q*2.9, DM, z-3.7, 0, .4, .8)
    A.prism(mirror([(1.6, -1.9), (1.6, .8)]), DM, 9.3, 'grey', bottom=False); [A.cube(.04, .9, .09, q*1.62, 8.6, -1.5+.3*k, 'dark') for q in (-1, 1) for k in range(7)]
def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 26; z = -21.8; f = da(0, z)-.03
    # the drum: a stout column, a low collar, the wide turning head with its flat white roof and the arms let into square pads
    A.lathe([(1.34, f), (1.34, 10.36), (1.46, 10.42), (1.46, 10.5), (1.34, 10.55), (1.34, 12.56), (1.28, 12.7), (0, 12.74)], 0, 0, z, 'y', 52, 'smooth'); A.lathe([(1.35, 12.55), (1.38, 12.6), (1.36, 12.72), (1.2, 12.75), (0, 12.76)], 0, 0, z, 'y', 52, 'smooth'); [A.ring(1.345, .016, 0, v, z, 'y', 52, 4, 'grey') for v in (8.9, 9.7, 11.6)]
    for a, v in ((.5, 9.0), (-.5, 9.0), (2.4, 10.0), (-2.4, 10.0)): A.push(T(0, 0, z) @ RY(a)); A.port(0, v, 1.345, 'z+', .15); A.pop()
    for a in (1.15, -1.15, 2.9): A.push(T(0, 0, z) @ RY(a)); A.rungs(0, f+.3, 12.6 if abs(a) > 2 else 10.3, 1.34, 'z+', .44, .32, .14); A.pop()
    with A.at(T(0, 0, z) @ RY(-.12)):
        for s in (1, -1):
            A.box(.42, 1.35, 1.35, s*1.32, 11.78, 0, .14, 'smooth'); A.box(.3, 1.1, 1.1, s*1.52, 11.78, 0, .1, 'smooth'); A.lathe([(.4, 1.6), (.4, 1.8), (.3, 1.85), (.27, 3.6), (.31, 3.63), (.31, 3.75), (.27, 3.8), (.27, 4.8), (.36, 4.86), (.36, 5.6), (.28, 5.68), (0, 5.68)], 0, 11.75, 0, 'x' if s > 0 else '-x', 24, 'smooth')
            for v in (-.2, .05): A.cyl(.07, .7, s*4.55, 11.75+v, -.36, 'x', 10, .01, 'smooth')
            A.cyl(.13, .1, s*5.2, 11.75, -.38, 'z', 16, .02, 'dark'); [A.tube([(s*1.6, v, d), (s*5.5, v, d)], .02, 5, 'rail') for v, d in ((11.2, .3), (11.2, -.35), (12.2, -.3))]; [A.tube([(s*x, 11.2, -.35), (s*x, 12.2, -.3)], .015, 4, 'rail') for x in (3.2, 4.4, 5.5)]; A.rod((s*1.6, 10.7, 0), (s*3.4, 11.2, -.1), .035, 6, 'grey')
    p0 = 12.74; [A.tube([(.62*math.cos(t), p0, z+.62*math.sin(t)), (0, 13.9, z)], .04, 6, 'grey') for t in (.5, 2.07, 3.64, 5.2)]; A.lathe([(.13, 13.8), (.13, 14.0), (.09, 14.05)], 0, 0, z, 'y', 14, 'grey'); pole(A, (0, 13.8, z), (0, 19.8, z), table([(13.8, .08), (17, .065), (19.8, .035)]), 12); yard_on(A, 19.3, z, 1.8, .035); A.lathe([(.3, 0), (.3, .2), (.36, .24), (.36, .34), (0, .36)], .7, 12.72, z-.5, 'y', 18, 'grey')
    # the oval house abaft it with its open top, two sights, the round hood forward
    o = [(1.2, -27.95), (2.2, -27.2), (2.5, -26.1), (2.45, -24.2), (1.6, -23.1)]; m = mirror(o); fl = 9.3; A.prism(m, lambda a, b: da(a, b)-.03, fl, 'grey', bottom=False, top=False); deck_plate(A, m, fl, .07, 'deck'); footband(A, m, da); rim(A, [(x, z_) for x, z_ in m[len(o):]]+[(x, z_) for x, z_ in m[:len(o)]], fl-.1, 9.88, .01, every=1.1)
    for i, t, k in ((1, .5, 's'), (2, .25, 'g'), (2, .7, 's'), (0, .5, 's')): fit(A, o, lambda a, b: da(a, b), 9.2, [(i, t, k)])
    for sg in (1, -1): A.push(T(sg*2.48, da(0, -24)+.1, -24.45) @ RY(sg*pi/2)); A.door(0, 0, 0, 'z+', .68, 1.3); A.pop(); scope(A, sg*1.55, fl, -26.3, sg*2.3); A.lathe([(.34, 0), (.34, .5), (.44, .54), (.44, .8), (.34, .86), (0, .88)], sg*.75, fl, -27.2, 'y', 20, 'smooth'); mushroom(A, sg*2.9, da(0, -29.5), -29.3, .32, .8); [A.box(.34, .05, .07, sg*(2.51-.0), 9.3, -25.3+.5*k, .01, 'grey') for k in range(2)]; A.tube([(sg*3.1, da(0, -28.6), -28.4), (sg*3.1, 10.3, -28.4)], .05, 7, 'smooth')
    A.lathe([(1.22, fl), (1.22, 10.5), (1.1, 10.62), (0, 10.64)], 0, 0, -24.95, 'y', 40, 'grey'); A.ring(1.225, .02, 0, 10.45, -24.95, 'y', 40, 4, 'grey'); A.loft([lay([(-.36, -25.6), (.36, -25.6), (.36, -24.9), (-.36, -24.9)], 10.62), lay([(-.3, -25.45), (.3, -25.45), (.3, -25.15), (-.3, -25.15)], 11.15)], 'smooth'); A.cube(.3, .22, .03, 0, 10.88, -25.52, 'black')
    A.lathe([(1.35, -.02), (1.35, .05), (0, .05)], 0, da(0, -31.6), -31.6, 'y', 36, 'grey')


# ---- her upper deck, the break, her quarterdeck -----------------------------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((35.8, 10.9), (4.4, 4.0), (-5.0, ZB+.3)): K_.lines(F, FR(a), FR(b), 1.9)
    K_.gear(F, [FR(z) for z in (24.6, -23.5, -38.0)], [FR(z) for z in (29.5, 12.2, -10.4, -31.5, -46)])
    for sg in (1, -1):
        for x, z, r, h in ((6.9, 30.6, .34, .8), (8.7, -24.4, .36, .8), (6.2, -32.8, .34, .8)): mushroom(F, sg*x, on(x, z), z, r*.72, h*.66)
        for x, z in ((7.2, 36.9), (6.0, -33.6)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        reel_(F, sg*3.95, on(4, 36.0), 35.6, sg*.3, .55, .95); chest(F, sg*8.5, on(8.5, -29.9), -29.9, 1.2, .72, .7, sg*pi/2, 'grey')
        chest(F, sg*3.9, on(3.9, 40.9), 40.7, .95, .55, .6, sg*.7, 'grey')
        x, z = 5.9, 20.2
        F.beam((sg*6.7, on(6.7, 24)+.2, 25.3), (sg*7.9, on(7.9, 22)+.14, 23.1), .3, .3, 'grey')


def step(out):
    A = P('Break'); out.append(A); y0, y1 = L.main_y(ZB), L.upper_y(ZB); wq = lambda y: L.half(ZB, y)-.03; U = lambda x: L.deck(x, ZB+.01); n = 12
    V = [(lerp(-1, 1, i/n)*wq(v), v if v < y1 else U(lerp(-1, 1, i/n)*wq(v)), ZB+.02) for v in (y0-.02, y1+.02) for i in range(n+1)]; m = n+1; A.add(V, [(i, i+1, m+i+1, m+i)[::-1] for i in range(n)], 'grey')
    E, W = ZE, WE; o = [(W-.45, E), (W-.12, E+.13), (W, E+.5), (W, ZB+.03), (-W, ZB+.03), (-W, E+.5), (-W+.12, E+.13), (-W+.45, E)]; A.prism(o, lambda x, z: UP(x, z)-.05, lambda x, z: U(x)-.06, 'grey', bottom=False, top=False); footband(A, o, UP)
    za = table([(0, E-.12), (W-.45, E-.12), (W+.0, E+.06), (W+.14, E+.5)]); xs = sorted(set([lerp(-W-.14, W+.14, i/18) for i in range(19)]+[W-.45, -W+.45, W, -W])); n = len(xs); A.add([(x, U(x)+.006, za(abs(x))) for x in xs]+[(x, U(x)+.006, ZB+.1) for x in xs], [(i, n+i, n+i+1, i+1) for i in range(n-1)]+[(i, i+1, n+i+1, n+i) for i in range(n-1)], 'wood'); d = [(x, za(abs(x))) for x in xs]+[(W+.14, ZB+.1), (-W-.14, ZB+.1)]; A.tube([(x, U(x)-.04, z) for x, z in d], .075, 7, 'grey', closed=True)
    r = lambda q: lines_on(A, q, lambda x, z: U(x), every=1.2)
    for sg in (1, -1):
        r([(sg*(wq(y1)-.12), ZB+.14), (sg*(W+.1), ZB+.14), (sg*(W+.1), E+.5), (sg*(W-.5), E)]); f = lambda x, z: UP(x, z)
        # the recess under it: a pale awning plate over a row of windows, the rack of slats with a pipe shelf, smoke floats stood along her rail
        zc = (E+ZB)/2; A.box(.55, .05, 4.1, sg*(W+.3), 4.55, zc-.1, .02, 'canvas', RZ(-sg*.12)); [A.beam((sg*W, 4.25, z), (sg*(W+.5), 4.5, z), .04, .05, 'grey') for z in (zc-1.8, zc, zc+1.6)]
        for z in (zc+1.25, zc+.55, zc-.95, zc-1.6): A.push(T(sg*(W+.005), 4.05, z) @ RY(sg*pi/2)); A.box(.42, .52, .04, 0, 0, 0, .012, 'grey'); A.cube(.32, .42, .02, 0, 0, .022, 'glass'); A.pop()
        [A.cube(.1, .95, .07, sg*(W+.12), 3.15, lerp(zc-1.9, zc+1.9, k/19), 'grey') for k in range(20)]; A.cube(.02, .95, 3.9, sg*(W+.03), 3.15, zc, 'black'); A.box(.5, .05, 4.0, sg*(W+.27), 3.66, zc, .015, 'grey'); A.tube([(sg*(W+.52), 3.72, zc-2.0), (sg*(W+.52), 3.72, zc+2.0)], .05, 7, 'grey'); [A.beam((sg*(W+.5), f(W, zc), z), (sg*(W+.5), 3.66, z), .06, .06, 'grey') for z in (zc-1.9, zc, zc+1.9)]; [A.rod((sg*(W+.5), 2.9, zc-.6+e), (sg*(W+.5), 3.6, zc-.6-e), .02, 4, 'grey') for e in (-.5, .5)]
        for z in (ZB-.9, ZB-1.75, ZB-2.6): smoke_(A, sg*(W+1.0), f(W+.9, z), z)
        smoke_(A, sg*(W+.2), f(W, E-.5), E-.45); A.box(.3, .3, .5, sg*(W+.18), 4.0, E+.35, .03, 'smooth'); scuttle_lid(A, sg*(W-.06), 4.0, E+.3, sg*2.2, .15)
        # two ladders down it, windows and a door between, the rope reels at their feet
        A.stairs((sg*4.05, f(4, E-1.9), E-1.75), (sg*4.05, U(4), E-.1), .78); reel_(A, sg*3.0, f(3, E-.4), E-.55, .15*sg, .48, .95)
        for x in (3.25, 2.05, .9): A.push(T(sg*x, 4.05, E-.005) @ RY(pi)); A.box(.42, .58, .04, 0, 0, 0, .012, 'grey'); A.cube(.32, .48, .02, 0, 0, .022, 'glass'); A.pop()
        r([(sg*3.55, E-.0), (sg*.1, E-.0)])
        # the long sloping trough of plate that lies along the edge over the face
        q = [(sg*.25, E+.35), (sg*3.45, E+.35)]; x0, x1 = sorted((q[0][0], q[1][0])); v = U(1.5); A.add([(x0, v+.35, E+.55), (x1, v+.35, E+.55), (x1, v+1.0, E-.15), (x0, v+1.0, E-.15)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); [A.tube([(x0, a, b), (x1, a, b)], .05, 6, 'grey') for a, b in ((v+.35, E+.55), (v+1.0, E-.15))]; [A.beam((x, v, E+.2), (x, v+.65, E+.2), .05, .07, 'grey') for x in (x0+.1, (x0+x1)/2, x1-.1)]
    A.push(T(-1.45, UP(0, E)+.14, E) @ RY(pi)); A.door(0, 0, 0, 'z+', .72, 1.62); A.pop(); A.box(.55, .95, .4, 2.2, 4.25, E-.2, .03, 'smooth')
    # the great ventilator on the middle line against the face: a slab drawn up to a round neck with a banded lid, a lifebuoy on it
    v = UP(0, E-1); A.loft([lay([(-.85, E-1.75), (.85, E-1.75), (.85, E-.45), (-.85, E-.45)], v), lay([(-.82, E-1.7), (.82, E-1.7), (.82, E-.45), (-.82, E-.45)], v+.35), lay([(-.48, E-1.05), (.48, E-1.05), (.48, E-.3), (-.48, E-.3)], v+1.95)], 'smooth'); A.tube(lay([(-.87, E-1.77), (.87, E-1.77), (.87, E-.43), (-.87, E-.43)], v+.05), .05, 5, 'dark', closed=True); A.lathe([(.4, 1.9), (.4, 2.05), (.5, 2.1), (.5, 2.26), (.4, 2.34), (0, 2.4)], 0, v, E-.68, 'y', 18, 'smooth'); [A.cyl(.06, .05, .48*math.cos(t), v+2.18, E-.68+.48*math.sin(t), 'y', 8, .01, 'grey') for t in [2*pi*k/8 for k in range(8)]]
    A.push(T(.45, v+1.05, E-1.42) @ RY(pi) @ RX(-.35)); A.ring(.3, .07, 0, 0, .06, 'z', 24, 8, 'red'); [A.cube(.16, .16, .05, .3*math.cos(t), .3*math.sin(t), .07, 'smooth') for t in (.8, 2.4, 3.9, 5.5)]; A.pop()


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); x0, z0 = TUBES_
    (F.lathe([(.95, 0), (.95, .06), (.6, .1), (.5, .2), (.42, .5), (.5, .82), (.68, .98), (.7, 1.1), (.6, 1.18), (0, 1.2)], 0, on(0, -63.4), -63.4, 'y', 28, 'grey'), [F.beam((.5*math.cos(t), on(0, -63.4)+.2, -63.4+.5*math.sin(t)), (.64*math.cos(t), on(0, -63.4)+.95, -63.4+.64*math.sin(t)), .07, .1, 'grey') for t in [2*pi*k/12 for k in range(12)]])
    for sg in (1, -1):
        F.lathe([(1.7, -.05), (1.7, .06), (1.5, .1), (0, .1)], sg*x0, on(x0, z0), z0, 'y', 44, 'grey'); F.tube([(a, on(a, b)+.03, b) for a, b in ring_(sg*x0, z0, 1.85)[:-1]], .03, 5, 'dark', closed=True)
        # the spare wires' reels by the banks' mouths, two larger right aft, all of them plain barrels in cradles
        for x, z, r, w, a in ((3.0, -76.4, .34, .62, .1), (1.9, -87.1, .42, .95, 0)):
            with F.at(T(sg*x, on(x, z), z) @ RY(sg*a)): F.cyl(r, w, 0, r*1.3, 0, 'x', 24, .05, 'smooth'); [F.ring(r+.02, .035, q*w, r*1.3, 0, 'x', 24, 5, 'grey') for q in (-.5, -.17, .17, .5)]; [F.beam((q*w*.4, 0, c), (q*w*.4, r*.7, c*.7), .07, .09, 'grey') for q in (-1, 1) for c in (-r*.9, r*.9)]
    # the low hatches on her middle line, a flat plate before them
    F.cyl(.3, .03, 0, on(0, -78.8)+.02, -78.8, 'y', 24, .01, 'grey')
    for z, l, w in ((-80.75, 1.15, .6), (-83.6, 1.05, .55)): v = on(0, z); o = lambda k: [(x*k, z+(q-z)*k) for x, q in mirror([(w*.45, z-l), (w, z-l*.45), (w, z+l*.45), (w*.45, z+l)])]; F.loft([lay(o(1), v-.02), lay(o(1), v+.22), lay(o(.72), v+.4)], 'smooth'); F.tube(lay(o(1.02), v+.05), .03, 5, 'dark', closed=True)
    F.lathe([(.07, 0), (.06, .35), (.11, .38), (.11, .5), (0, .55)], .15, on(0, -84)+.3, -84.0, 'y', 12, 'grey')
    # her stream anchor in a hawse on the port quarter, its cable
    bower(F, 1, -89.95, 1.55, .72)
    # a boom lashed up along each quarter with its stay, a net rolled along the deck edge abaft it
    h = lambda z, y, o: (L.half(z, y)+o, y, z)
    for sg in (1, -1):
        a, b = [(sg*x, y, z) for x, y, z in (h(-77.3, 1.3, .18), h(-80.5, 2.35, .18))]; F.tube([a, b], .1, 10, 'smooth'); F.rod((sg*h(-78.5, 2.55, .1)[0], 2.55, -78.5), b, .03, 6, 'grey'); [F.beam((sg*h(z, y, -.04)[0], y, z), (sg*h(z, y, .2)[0], y, z), .1, .1, 'grey') for z, y in ((-77.3, 1.3), (-80.3, 2.28))]
        F.tube([(sg*h(z, 2.62, .07)[0], 2.62, z) for z in [lerp(-81.7, -84.7, q/8) for q in range(9)]], .11, 8, 'canvas')
    F.cable([(.15+i*.14, on(1, -87)+.1, -86.9-i*.3) for i in range(9)], .08); F.lathe([(.4, 0), (.42, .1), (.3, .2), (.2, .2), (.2, .02), (0, .02)], 1.35, on(1.3, -89.4), -89.45, 'y', 22, 'grey')
    K_.lines(F, FR(ZB-3.8), FR(-63.0), 1.8); K_.lines(F, FR(-76.6), FR(-89.6), 1.8); [roller(F, sg, z) for sg in (1, -1) for z in (-62.0, -84.8)]; K_.gear(F, [], [FR(z) for z in (-64.9, -78.0)])
    o = [(ME(z)-.12, z) for z in (-89.6, -90.9, -91.8, -92.4)]; lines_on(F, o+[(0, -92.7)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.5)
    a = -91.6; F.tube([(0, on(0, a), a), (0, on(0, a)+2.3, a-.7)], .045, 9, 'grey'); [F.rod((q*.6, on(.6, a), a+1.1), (0, on(0, a)+1.3, a-.4), .028, 5, 'grey') for q in (-1, 1)]; F.lathe([(.09, 0), (.09, .1), (0, .15)], 0, on(0, a)+2.3, a-.7, 'y', 10, 'grey')


def rigging(out):
    from panzer import span
    w = P('Rigging'); out.append(w); zm, za, zt = .2, 16.6, 22.35
    for q in (-1, 1):
        span(w, (q*6.0, 21.75, 17.5), (q*5.6, 23.72, zm), .5); span(w, (q*2.3, 29.9, za), (q*3.1, 30.1, zm), .5); span(w, (q*3.1, 30.1, zm), (q*1.6, 19.3, -21.8), .6); [w.rod((q*a, 21.7, 25.55), (q*b, 10.0, c), .009, 3, 'rail') for a, b, c in ((6.1, 4.3, 37.6), (5.2, 3.4, 39.2), (4.2, 2.3, 40.3))]; w.rod((q*.05, 18.2, 30.1), (q*1.2, 10.1, 41.0), .009, 3, 'rail')
        w.rod((q*.15, 24.4, za), (q*3.4, 12.0, 19.1), .015, 4, 'rail'); w.rod((q*.15, 28.5, za), (q*2.5, 23.4, 19.4), .014, 4, 'rail'); w.rod((q*.12, 23.5, zm), (q*4.4, DM+.05, -6.0), .018, 4, 'rail'); w.rod((q*.1, 29.5, zm), (q*3.9, 16.3, 2.5), .014, 4, 'rail')
        for t in (.45, .6, .75, .92): w.rod((q*6.25*t, 21.7, lerp(19.2, 17.4, t)), (q*(1.2+1.4*(t-.45)), 13.3, 16.1+t), .008, 3, 'rail')
        for t in (.5, .7, .9): w.rod((q*5.9*t, 23.65, zm-.1), (q*(2.2+1.2*(t-.5)), 16.3, -2.2), .008, 3, 'rail')
    span(w, (0, 32.5, za+.3), (0, 31.0, zm), .4); span(w, (0, 19.7, -21.8), (0, 30.9, zm), .4)


TUBES_ = (3.08, -70.0)
PARTS = [underwater, sides, forecastle, barbettes, decks, bridge, tower, funnel, midships, boats, cranes, catapult, after_house, waist, step, quarterdeck, rigging]
