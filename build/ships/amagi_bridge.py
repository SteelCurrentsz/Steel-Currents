"""Steel Currents: Naval Battles. The tower bridge of the Amagi as she might have carried it, had the treaty and the
earthquake let her live to be rebuilt with her cousins in the 1930s: a thick centre mast and four raking legs, and
built on to the face of them a shut tower of bent plate. From below: the tall round-ended house her conning tower is
part of; the fighting bridge, a wedge-faced storey two decks high with two rows of windows, that overhangs it on a
flared foot; over it three tiers of tower, each drawn in and flared again like the joints of a stem, slit windows
round their brows; four platforms hung round legs and tower, with bays glazed between them; the yard's walkway; the
control tower, its long rangefinder and her main director over all. The ship was never finished: the make-up is the
game's own, after the Nagato's and the Mutsu's pagodas and pictures of models of her as others have imagined her.
Metres: x to port, z ahead of her middle, y over her waterline. Outlines run up her port side, aft forward."""
import mutsu_bridge as mb
from mutsu_bridge import *
from kongo_bridge import slot
import fine as fn

FK, WG, HD, FL, FB_, TP_ = 6.55, 10.3, 16.4, 17.0, 19.25, 21.55                            # her deck, the wings, the house's roof, the two floors of the fighting bridge, its open top
PA, PB, PC, PD, YD = 17.2, 21.4, 25.2, 28.8, 34.2                                          # the platforms round her legs, the yard's walkway
SH = 34.0                                                                               # the thick mast
def scale(o, k, mid): return [(x*k, mid+(z-mid)*k) for x, z in o]


def seamed(B, o, y0, y1, every=1.3, laps=(), row=.3):
    for s in (1, -1):
        L_ = Line(S_(o, s)); n = max(1, round(L_.L/every))
        for i in range(1, n):
            with B.at(L_.frame(L_.L*i/n, 0, .008)): strap(B, .13, y1-y0-.1, 0, (y0+y1)/2, -.01, .018); [stud(B, e, y, .006, .012, .012) for y in run_(y0+.12, y1-.1, row) for e in (-.045, .045)]
        for y in laps: B.tube([(x, y, z) for x, z in outset(S_(o, s), .006)], .016, 4, 'grey')


# where her legs run: two aft, two abreast the thick one
LG = [((3.1, 28.9), (1.35, 32.0)), ((4.1, 34.6), (1.75, 34.4))]
def leg_(i, y): (a, b), (c, d) = LG[i]; t = (y-HD)/(YD-HD); return lerp(a, c, t), lerp(b, d, t)


def rake(B, y0, y1, side_legs=True):
    for i in range(2 if side_legs else 1):
        for s in (1, -1):
            p = lambda y: (s*leg_(i, y)[0], y, leg_(i, y)[1]); B.tube([p(y0), p(y1)], .4, 20, 'grey'); B.lathe([(.7, 0), (.7, .05), (.54, .12), (.43, .4)], p(y0)[0], y0, p(y0)[2], 'y', 22, 'grey')
            for y in run_(y0+.5, y1-.3, 1.4): B.tube([p(y-.06), p(y+.06)], .42, 20, 'grey')
            B.tube([(p(y0)[0]+s*.44, y0, p(y0)[2]), (p(y1)[0]+s*.44, y1, p(y1)[2])], .035, 5, 'dark')
    B.lathe([(1.05, y0), (1.05, y1)], 0, 0, SH, 'y', 36, 'grey'); [B.ring(1.065, .024, 0, y, SH, 'y', 36, 5, 'grey') for y in run_(y0+.3, y1-.3, 1.3)]
    for a, rr in ((2.6, .05), (2.75, .03), (-2.6, .06)): x, z = 1.12*math.sin(a), SH+1.12*math.cos(a); B.tube([(x, y0, z), (x, y1, z)], rr, 7, 'dark' if rr < .05 else 'grey')


# ---- the house, the wings with her guns ------------------------------------------------------------------------------------------------------------
HO = [(2.9, 25.9), (4.3, 26.4), (5.05, 28.0), (5.3, 31.0), (5.2, 34.6), (4.75, 38.2), (4.0, 41.0), (2.8, 42.8), (1.4, 43.6), (0, 43.85)]
WO = [(4.2, 19.9), (8.2, 19.8), (10.6, 20.8), (12.0, 22.9), (12.0, 24.9), (10.8, 27.1), (8.6, 28.9), (7.3, 30.6), (7.3, 36.6), (6.4, 38.6), (4.6, 39.4)]          # the wing deck a side
GUN = (8.2, 23.9)


def foot(out):
    B = P('Bridge_House'); B.crease = 32; out.append(B); o = [HO[0]]+rnd(HO, 1)[1:]; f = mirror(o); y0 = FK-.1; B.prism(f, y0, HD-.05, 'grey', top=False, bottom=False); B.prism(f, HD-.06, HD, 'grey')
    for y, r, k in ((y0+.14, .05, 1.004), (8.5, .02, 1.003), (WG+.06, .04, 1.004), (13.35, .075, 1.008), (15.0, .02, 1.003)): B.tube([(x*k, y, 34+(z-34)*k) for x, z in f], r, 6, 'grey', closed=True)
    seamed(B, o, y0+.2, 13.3, 1.5); seamed(B, o, 13.4, HD-.05, 1.5); L0 = Line(o)
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for y, ts in ((7.9, run_(12.6, 21.4, 1.5)), (11.9, run_(2.4, 21.0, 1.5)), (14.4, run_(2.4, 21.6, 1.5))): [(B.push(L_.frame(g(t), y, .02)), B.port(0, 0, 0, 'z+', .17), B.pop()) for t in ts]
        for t, y in ((4.4, y0+.18), (9.8, y0+.18), (5.2, WG+.08), (11.6, WG+.08)): B.push(L_.frame(g(t), y, .01)); B.door(0, 0, 0, 'z+', .72, 1.65); B.pop()
        for t, y in ((7.0, 8.0), (8.6, 11.2), (3.4, 14.4)): B.push(L_.frame(g(t), y, .03)); louvre(B, .85, .75); B.pop()
        steam(B, [tuple(L_.frame(g(1.2), y, .13) @ Vector((0, 0, 0))) for y in (y0, HD-.2)], .08, .1, 1.4); [B.tube([tuple(L_.frame(g(t), y, .05) @ Vector((0, 0, 0))) for t in run_(2.0, 19.0, .9)], .022, 5, 'dark') for y in (12.75, 12.86)]; B.push(L_.frame(g(6.4), 0, 0)); B.rungs(0, WG+.2, HD-.1, .02, 'z+', .42, .33, .13); B.pop()
        # the wing deck: her 100 mm on a rounded stand at its after end, light guns and lockers along it, pillars and knees under it
        q = S_(rnd(WO, 1), s); B.prism(q, WG-.12, WG-.002, 'grey', top=False); B.prism(q, WG-.002, WG, 'deck', bottom=False); tread(B, q, WG, .66); w = S_(rnd(WO, 1)[1:-1], s); screen(B, w, WG-.12, WG+1.0, .85, plates=True); lines_on(B, S_([(4.4, 20.3), (8.1, 19.9)], s), WG, every=1.0)
        x, z = GUN; B.lathe([(2.4, 0), (2.4, .05), (2.25, .06)], s*x, WG, z, 'y', 40, 'grey'); B.lathe([(1.65, FK-.1), (1.65, FK+.12), (1.5, FK+.2), (1.5, WG-.9), (2.2, WG-.12)], s*x, 0, z, 'y', 36, 'grey'); B.push(T(s*x, 0, z) @ RY(s*2.4)); B.door(0, FK+.12, 1.48, 'z+', .64, 1.5); B.pop()
        W = Line(rnd(WO, 1))
        for i in range(15):
            a = W.at(W.L*(i+.7)/15); e = L0.at(min(run_(0, L0.L, .2), key=lambda t: math.dist(L0.at(t), a)))
            if .8 < math.dist(a, e) < 4.2: knee(B, (s*(e[0]-.03), e[1]), (s*(a[0]*.99), a[1]), WG-.12, .8, .045, True, .1)
        for x, z in ((9.3, 26.4), (6.9, 31.2), (6.9, 35.6)): B.beam((s*x, FK-.05, z), (s*x, WG-.12, z), .16, .16, 'grey'); B.box(.42, .06, .42, s*x, FK+.0, z, .01, 'grey')
        for x, z, a in ((9.1, 27.75, 2.2), (7.0, 30.0, 1.57), (6.85, 33.8, 1.57)): B.locker(s*x, WG, z, .85, .8, .45, s*a, 'grey')
        mushroom(B, s*5.9, WG, 28.6, .3, .85); hosereel(B, s*5.55, WG, 38.3, s*.9, .38, .6)
    B.push(T(0, 0, 25.9) @ RY(pi)); [B.port(x, y, .01, 'z+', .17) for x in (-1.9, 1.9) for y in (8.0, 11.9, 14.4)]; B.door(0, y0+.18, 0, 'z+', .74, 1.65); B.door(0, WG+.08, 0, 'z+', .74, 1.65) if False else louvre(pu(B, T(0, 12.0, .02)) and B, 1.6, 1.0); B.pop(); B.pop()


# ---- her fighting bridge -----------------------------------------------------------------------------------------------------------------------------
FO = [(4.75, 36.2), (4.95, 40.0), (3.5, 45.2), (0, 45.6)]
def fighting_bridge(out):
    """The two-decked storey on the house's fore end: its flanks flared, its face a shallow wedge, a row of windows round either floor; an open platform on its roof."""
    B = P('Fighting_Bridge'); B.crease = 28; out.append(B); f = whole(FO); L_ = Line(f); h = [(x, z) for x, z in HO if z > 36] ; mid = 40.0; r = lambda k, y, kz=None: [(x*k, y, mid+(z-mid)*(kz or k)) for x, z in f]
    B.loft([r(.86, FL-1.35, .62), r(.88, FL-1.2, .64), r(1.0, FL-.1), r(1.0, FL)], 'grey', caps=False); B.prism([(x*.86, mid+(z-mid)*.62) for x, z in f], FL-1.36, FL-1.34, 'grey'); [B.tube(r(k, y, kz), t, 6, 'grey') for k, y, kz, t in ((.88, FL-1.2, .64, .03), (1.003, FL-.05, 1.003, .045))]
    for s in (1, -1):                                                                         # the ribs down its flared foot
        for t in run_(.8, 9.6, .95):
            Q = Line(S_(FO, s)); a = Q.at(t if s > 0 else Q.L-t); B.tube([(a[0]*.885, FL-1.18, mid+(a[1]-mid)*.65), (a[0]*.998, FL-.12, mid+(a[1]-mid)*.998)], .028, 5, 'grey')
    B.prism(f, FL-.03, FL, 'deck', bottom=False); B.prism(f, FB_-.05, FB_, 'grey')
    for y0, wh in ((FL, .62), (FB_, .7)):
        a, b = y0+1.02, y0+1.02+wh; top = (FB_-.05 if y0 == FL else TP_-.08); B.wall(f, y0-.01, a, .05); B.wall(f, b, top, .05); framed(B, L_, a, wh, .7, visor=.17, wipe=2 if y0 > FL else 4); seamed(B, FO, y0+.03, a-.05, 1.2); seamed(B, FO, b+.06, top, 1.2) if top-b > .3 else None; [B.tube([(x, y, z) for x, z in outset(f, .02)], .028, 5, 'grey') for y in (a-.03, b+.05)]
    B.tube([(x, FB_-.02, z) for x, z in outset(f, .03)], .04, 5, 'grey')
    # shut behind, where the tower's own wall does not
    B.box(9.44, TP_-.12-FL, .1, 0, (FL+TP_-.12)/2, 36.26, .0, 'grey')
    for s in (1, -1):
        B.push(T(s*3.6, 0, 36.19) @ RY(pi)); B.door(0, FL+.08, 0, 'z+', .7, 1.62); B.door(0, FB_+.08, 0, 'z+', .7, 1.62); B.pop()
        voicepipes(B, s*1.2, FB_, 44.7, 0, 3, 1.0); big_glasses(B, s*2.6, FB_, 44.4, s*.4, .1); big_glasses(B, s*3.9, FB_, 41.6, s*1.2, .1); stand_box(B, s*2.2, FB_, 42.6, s*.4, 1)
    tb.compass_stand_(B, 0, FB_, 43.6)
    # its roof: a deck with a lip, a screen round it, the lookouts' glasses
    e = [(x+.18*(1 if x > 0 else 0), z+.16) for x, z in FO]; e[0] = (FO[0][0]+.18, 36.0); p = mirror(e); B.prism(p, TP_-.1, TP_-.002, 'grey', top=False); B.prism(p, TP_-.002, TP_, 'deck', bottom=False); tread(B, p, TP_, .66); q = whole(e); screen(B, q, TP_-.1, TP_+1.2, .85, plates=True); windscreen(B, whole(e[1:]), TP_+1.2, .15, .24, .8)
    for s in (1, -1):
        for x, z, a in ((4.45, 38.6, 1.5), (4.2, 40.9, 1.3), (3.6, 43.0, 1.0), (2.5, 44.75, .5), (.9, 45.0, .15)): big_glasses(B, s*x, TP_, z, s*a, .14)
        voicepipes(B, s*1.7, TP_, 45.0, s*.2, 2, 1.1); hooded(B, s*3.7, TP_, 37.2, s*1.4); B.locker(s*3.0, TP_, 40.6, .8, .7, .42, s*pi/2, 'grey')


# ---- the platforms round her legs ----------------------------------------------------------------------------------------------------------------------
QA = [(0, 24.8), (3.2, 24.8), (5.2, 25.6), (6.3, 27.4), (6.5, 29.6), (6.0, 32.2), (5.4, 34.6), (4.95, 36.2)]
QB = [(0, 27.4), (3.0, 27.4), (4.9, 28.2), (5.9, 29.8), (6.1, 32.0), (5.6, 34.2), (5.0, 36.2)]
QC = [(0, 28.0), (3.0, 28.0), (4.8, 28.8), (5.5, 30.3), (5.4, 32.4), (4.6, 34.2), (4.4, 35.6), (5.2, 36.6), (5.75, 38.0), (5.5, 39.6), (4.5, 41.4), (3.0, 43.6), (1.6, 44.3), (0, 44.4)]
QD = [(0, 28.4), (2.9, 28.4), (4.6, 29.2), (5.2, 30.8), (5.0, 32.8), (4.2, 34.6), (4.3, 36.2), (4.8, 38.0), (4.7, 40.2), (3.9, 42.4), (2.6, 44.1), (1.3, 44.6), (0, 44.7)]
A25 = [(5.35, PA, 29.4), (4.5, PC, 30.4)]
HAD = (4.45, 38.0)


def bay(B, y0, y1, k=1.0, seed=0):
    """A glazed bay between two platforms round her legs: breastwork, a long row of openings with posts, a brow sloped out over them."""
    o = scale([(1.9, 29.6), (3.0, 30.2), (3.5, 31.8), (3.45, 33.8), (2.9, 35.4), (2.4, 36.4)], k, SH); w = whole(o); bk = [(-x, z) for x, z in reversed(o[:1])]+o[:1]; a, b = y0+1.1, y0+1.85
    B.wall(w[::1], y0, a, .05) if False else B.wall(mirror(o), y0, a, .05, closed=True); f = mirror(o); r = lambda k_, y: [(x*k_, y, SH+(z-SH)*k_) for x, z in f]; B.loft([r(1.16, b), r(1.16, b+.05), r(.96, y1-.12)], 'grey', caps=False); B.loft([r(1.13, b), r(.93, y1-.12)], 'grey', caps=False) if False else None; B.prism([(x*1.15, SH+(z-SH)*1.15) for x, z in f], b, b+.03, 'grey'); [B.tube(r(k_, y), t, 5, 'grey', closed=True) for k_, y, t in ((1.004, a, .035), (1.004, y0+.06, .035), (1.162, b+.02, .035))]
    for x, z in f[::1]: B.tube([(x*.985, a, SH+(z-SH)*.985), (x*.985, b+.02, SH+(z-SH)*.985)], .04, 7, 'grey')
    for i in range(0, len(f), 1): p, q = r(1.162, b+.03)[i], r(.965, y1-.12)[i]; B.tube([p, q], .02, 5, 'grey')
    plated(B, f, y0+.04, a-.04, .9, closed=True); [big_glasses(B, s*x*k, y0+.02, SH+(z-SH)*k, s*ang, .12) for s in (1, -1) for x, z, ang in ((2.6, 31.4, 1.9), (2.75, 33.4, 1.5))]


def platforms(out):
    B = P('Lower_Platforms'); B.crease = 34; out.append(B); o = [QA[0], QA[1]]+rnd(QA[1:], 2)[1:]; deckp(B, o, PA, .12, .66); under(B, o, PA, .74, 32.0, 1.05, .6, (.88,)); bulwark(B, o, PA, 1.05, closed=False); rake(B, HD, PB-.05)
    for s in (1, -1):
        x, y, z = A25[0]; B.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*x, y-.02, z, 'y', 30, 'grey'); big_glasses(B, s*4.6, PA, 26.2, s*2.3, .12); lamp60(B, s*5.4, PA, 32.6, s*1.5); B.locker(s*3.0, PA, 25.3, 1.0, .75, .45, pi, 'grey'); B.locker(s*5.1, PA, 34.3, .9, .7, .42, s*pi/2, 'grey'); voicepipes(B, s*1.6, PA, 25.3, pi, 2, 1.1); mushroom(B, s*2.2, PA, 27.0, .28, .8)
        # the flag lockers against the bridge's back
        B.push(T(s*2.5, PA+.8, 35.75) @ RY(pi)); B.box(1.7, 1.25, .46, 0, 0, 0, .02, 'grey'); [B.box(.2, .22, .05, -.7+.235*i, -.44+.29*j, .23, 0, 'black') for i in range(7) for j in range(4)]; B.pop()
    ladderway(B, 1.75, 29.3, PA, 31.6, PB, .6)
    # the deck of her signal lamps over it, small bay round the mast
    A = P('Lamp_Platform'); A.crease = 34; out.append(A); o = [QB[0], QB[1]]+rnd(QB[1:], 2)[1:]; deckp(A, o, PB, .1, .62); under(A, o, PB, .5, 32.6, 1.05, .5, (.7,)); bulwark(A, o, PB, 1.1, closed=False); rake(A, PB, PC-.05, True); bay(A, PB, PC, 1.0)
    for s in (1, -1):
        x, z = 4.85, 31.0; A.lathe([(.62, 0), (.62, .08), (.5, .14), (.5, .55), (.62, .6), (.62, .68), (0, .68)], s*x, PB, z, 'y', 30, 'grey'); tb.lamp_sight(A, s*5.0, PB, 33.0, s*1.4); big_glasses(A, s*4.4, PB, 29.0, s*2.2, .12); A.locker(s*2.6, PB, 28.0, .9, .7, .42, pi, 'grey'); voicepipes(A, s*1.2, PB, 28.0, pi, 2, 1.0)
        A.tube([(s*4.9, PB+1.05, 29.0), (s*4.2, PC-.1, 29.2)], .05, 8, 'grey')
    ladderway(A, -1.4, 28.0, PB, 29.6, PC, .5) if False else A.rungs(1.0, PB+.1, PC+.1, 29.5, 'z-', .42, .33, .12)


SL = (4.85, 31.0)
def upper_platforms(out):
    B = P('Director_Platform'); B.crease = 34; out.append(B); o = rnd(QC, 2); deckp(B, o, PC, .1, .62); under(B, o, PC, .62, 36.0, 1.05, .5, (.8,)); rake(B, PC, PD-.05); bay(B, PC, PD, .92); a = [q for q in o if q[1] < 34.6]; c = [q for q in o if q[1] > 40.0]; bulwark(B, a, PC, 1.05, closed=False); bulwark(B, c, PC, 1.05, closed=False)
    for s in (1, -1):
        m = [q for q in o if 34.4 < q[1] < 40.2]; lines_on(B, S_(m, s), PC, every=.9); x, z = HAD; B.lathe([(1.45, -1.0), (1.6, -.12), (1.6, 0)], s*x, PC, z, 'y', 40, 'grey'); [web(pu(B, T(s*x, PC, z) @ RY(s*k*.5+.3)) and B, [(.5, -1.5), (1.45, -.95), (.5, -.9)], .04) or B.pop() for k in range(0)]; B.lathe([(1.25, 0), (1.25, .1), (1.1, .16), (1.1, .5), (1.25, .56), (1.25, .62), (0, .62)], s*x, PC, z, 'y', 40, 'grey'); ha_director(pu(B, T(s*x, PC+.6, z) @ RY(s*1.5) @ Matrix.Diagonal((.86, .92, .86, 1))) and B, 0, 0, 0, 0); B.pop()
        x, y, z = A25[1]; B.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*x, y-.02, z, 'y', 30, 'grey'); big_glasses(B, s*3.4, PC, 42.4, s*.7, .12); B.locker(s*2.2, PC, 28.5, .9, .7, .42, pi, 'grey'); big_glasses(B, s*3.9, PC, 33.4, s*1.6, .12); tb.lamp_sight(B, s*1.5, PC, 43.8, s*.2)
        B.tube([(s*2.2, PC-2.2, 38.0), (s*4.3, PC-.95, 38.0)], .1, 10, 'grey')
    A = P('Lookout_Platform'); A.crease = 34; out.append(A); o = rnd(QD, 2); deckp(A, o, PD, .1, .62); under(A, o, PD, .6, 36.0, 1.05, .5, (.8,)); bulwark(A, o, PD, 1.12, closed=False, deflect=41.0); rake(A, PD, YD-.05, True); bay(A, PD, PD+3.3, .84)
    for s in (1, -1):
        for x, z, a in ((4.15, 37.6, 1.5), (4.1, 39.6, 1.4), (3.4, 41.8, .95), (2.2, 43.5, .5), (.8, 44.0, .15), (4.5, 31.4, 1.6), (3.6, 29.4, 2.4)): big_glasses(A, s*x, PD, z, s*a, .15)
        lamp60(A, s*3.95, PD, 35.4, s*1.5); A.locker(s*2.0, PD, 28.95, .9, .7, .42, pi, 'grey'); voicepipes(A, s*1.5, PD, 43.6, s*.2, 2, 1.0)


# ---- the shut tower on the face of her mast --------------------------------------------------------------------------------------------------------------
TO = [(2.1, 35.2), (2.6, 36.0), (2.75, 37.6), (2.7, 39.4), (2.3, 41.0), (1.5, 42.1), (.7, 42.6), (0, 42.7)]
def tower_wall(out):
    """Three tiers of bent plate, one on another: each stands plumb from its floor, flares to its brow over a row of slit windows, and is drawn in again under the next."""
    B = P('Tower'); B.crease = 26; out.append(B); o = [TO[0]]+rnd(TO, 1)[1:]; f = whole(o); m = 38.0; r = lambda k, y, dz=0.0: [(x*k, y, m+(z-m)*k+dz) for x, z in f]
    T_ = [(TP_-.05, 1.0, PC-.1), (PC, 1.0, PD-.1), (PD, .93, 32.3), (32.3, .76, YD-.02)]
    for i, (y0, k, y1) in enumerate(T_):
        y0_ = y0 if i else FL-.5; kw = 1.0 if i < 2 else 1.0; mid_ = lerp(y0, y1, .52)
        rows = [r(k, y0_), r(k, mid_), r(k*1.1, mid_+.45), r(k*1.1, min(y1-.28, mid_+1.35)), r(k*.98, y1)] if i < 3 else [r(k, y0), r(k, y1)]; B.loft(rows, 'grey', caps=False)
        for q, t in ((rows[1], .02), (rows[2] if i < 3 else rows[0], .035), (rows[-2], .03), (rows[0], .045)): B.tube(q, t, 5, 'grey')
        if i == 2: B.prism([(p[0], p[2]) for p in r(k*1.0, 0)], y1-.05, y1-.02, 'grey')
        if i < 3:                                                                                # the slit windows under its brow, each in its frame with a drip strip
            Q = Line([(p[0], p[2]) for p in rows[2]]); n = 9; yw = mid_+.88
            for j in range(n):
                t = Q.L*lerp(.13, .87, j/(n-1))
                with B.at(Q.frame(t, yw, .0)): B.box(.62, .36, .08, 0, 0, .02, .02, 'grey'); B.cube(.48, .22, .02, 0, 0, .07, 'glass'); B.box(.7, .035, .16, 0, .2, .08, .01, 'grey'); [B.cube(.03, .06, .03, e, -.14, .07, 'dark') for e in (-.27, .27)]
            for t in run_(.7, Q.L-.6, 1.35): B.push(Q.frame(t, 0, -.27 if False else 0)); B.pop()
            V = Line([(p[0], p[2]) for p in rows[0]])
            for t in run_(.8, V.L-.7, 1.2):
                if mid_-y0 > .6: B.push(V.frame(t, 0, .0)); strap(B, .11, mid_-y0-.2, 0, (y0+mid_)/2+.05, 0, .02); B.pop()
            for t in (2.2, V.L-2.2): B.push(V.frame(t, y0+.1, .0)); B.door(0, 0, 0, 'z+', .6, min(1.5, mid_-y0-.2)) if mid_-y0 > 1.2 else None; B.pop()
            for t in (3.6, V.L-3.6, V.L/2-1.0, V.L/2+1.0): B.push(V.frame(t, y0+1.0, .01)); B.port(0, 0, 0, 'z+', .14); B.pop()
        # what joins it to the mast behind
        B.box(4.24*k, y1-y0_-.06, .1, 0, (y0_+y1)/2, 38-2.76*k, .0, 'grey')
    # the hump on its head: a shut sight and the spotting rangefinder
    y = YD; B.prism([(x*.76, m+(z-m)*.76) for x, z in f], YD-.07, YD-.03, 'grey'); B.lathe([(1.35, y), (1.35, y+.1), (1.15, y+.2), (1.1, y+.55), (.75, y+.95), (.35, y+1.1), (0, y+1.12)], 0, 0, 39.4, 'y', 36, 'grey'); arm_rf(B, 0, y+.62, 39.4, 6.4, .2); [B.cube(.24, .14, .03, x, y+.42, 40.52, 'glass') for x in (-.4, .4)]
    B.push(T(0, 0, 42.72)); B.rungs(0, TP_+.2, 27.4, .0, 'z+', .42, .33, .15); B.pop()


# ---- the yard's walkway, the control tower, the director ---------------------------------------------------------------------------------------------------
YO = [(0, 29.6), (2.4, 29.6), (3.4, 30.6), (3.9, 32.6), (3.9, 35.0), (3.4, 36.4), (2.3, 37.2), (0, 37.3)]
RZ = 33.6
def head(out):
    B = P('Control_Tower'); B.crease = 32; out.append(B); o = rnd(YO, 2); deckp(B, o, YD, .1, .62); under(B, o, YD, .4, SH, 1.0, .5, (.7,)); lines_on(B, whole([q for q in o if q[1] < 36.9])[1:-1] if False else [q for q in mirror(o)][3:-3], YD, every=.95)
    for s in (1, -1):
        a, b = Vector((s*3.3, YD+.02, 33.4)), Vector((s*9.6, YD+.22, 31.6)); d = b-a; l = d.length; d.normalize(); w_ = math.atan2(d.x, d.z); B.push(T(*a) @ RY(w_) @ RX(-math.asin(d.y)))
        for e in (-.36, .36): B.side([(0, -.42), (0, .02), (l, .02), (l, -.1)], .035, e, [[(l*t+.1*(1-.45*t)*math.cos(q_), -.15+.06*t+.1*(1-.45*t)*math.sin(q_)) for q_ in [2*pi*j/10 for j in range(10)]] for t in (.08, .19, .3, .41, .52, .63, .74)], mat='grey')
        grating(B, -.34, .34, .05, l-.05, .02, .2, 'x', 'dark', .03); [B.tube([(e, .02, l*t), (e, .92, l*t)], .018, 5, 'rail') for t in (.02, .2, .38, .56, .74, .92) for e in (-.36, .36)]; [B.tube([(e, v, 0), (e, v, l*.98)], .013, 4, 'rail') for e in (-.36, .36) for v in (.5, .92)]
        for t in (.3, .42, .54, .66, .78, .9, .98): B.lathe([(.035, 0), (.07, -.05), (.07, -.15), (0, -.2)], 0, -.2*(1-t)-.14, l*t, 'y', 8, 'dark')
        B.pop(); B.rod((s*2.0, YD-1.7, 33.6), tuple(a.lerp(b, .55)-Vector((0, .25, 0))), .05, 8, 'grey')
        x, z = 4.9, 33.0; B.lathe([(.4, YD-.5), (.75, YD-.05), (.95, YD+.05), (.95, YD+.75), (1.02, YD+.8), (1.02, YD+.86), (0, YD+.86)], s*x, 0, z, 'y', 34, 'grey'); [B.ring(.965, .02, s*x, YD+v, z, 'y', 34, 5, 'grey') for v in (.12, .45)]; sight95(B, s*x, YD+.86, z, s*1.4); lamp60(B, s*3.2, YD, 30.8, s*2.2); big_glasses(B, s*3.4, YD, 35.4, s*1.3, .15)
    # the control tower: eight-sided, two storeys, windows in the wedge of its upper one; the rangefinder's round house on it; the director
    q = [(1.0, 31.3), (1.9, 31.9), (2.15, 32.8), (2.15, 34.6), (1.9, 35.5), (1.2, 36.15)]; f = mirror(q); r = lambda k, y: [(x*k, y, RZ+(z-RZ)*k) for x, z in f]; y1, y2 = YD+1.5, YD+3.1
    B.loft([r(1.12, YD), r(1.12, YD+.14), r(1.0, YD+.3), r(1.0, y1), r(1.06, y1+.1), r(1.06, y2-.12), r(.96, y2)], 'grey', caps=False); B.prism([(p[0], p[2]) for p in r(.96, 0)], y2-.02, y2, 'grey'); [B.tube(r(k, y), .03, 5, 'grey', closed=True) for k, y in ((1.004, YD+.32), (1.064, y1+.1), (1.064, y2-.12))]; plated(B, f, YD+.34, y1-.02, .95, closed=True)
    Q = Line([(p[0], p[2]) for p in r(1.06, 0)][1:5]); W = Line(whole([(x*1.06, RZ+(z-RZ)*1.06) for x, z in q[3:]]))
    for t in run_(.45, W.L-.4, .82): B.push(W.frame(t, y1+.75, .0)); B.box(.6, .5, .08, 0, 0, .02, .02, 'grey'); B.cube(.46, .36, .02, 0, 0, .07, 'glass'); B.box(.68, .04, .2, 0, .28, .09, .01, 'grey'); B.pop()
    B.push(T(0, 0, 31.3) @ RY(pi)); B.door(0, YD+.36, 0, 'z+', .6, 1.1); [B.port(x, y1+.7, .14, 'z+', .14) for x in (-.55, .55)]; B.pop(); [(pu(B, T(s*2.16, 0, 33.7) @ RY(s*pi/2)), B.port(0, YD+1.0, 0, 'z+', .14), B.rungs(-.7*s, YD+.3, y2+.1, .06, 'z+', .38, .33, .1), B.pop()) for s in (1, -1)]
    y3 = y2+2.25; B.lathe([(1.75, y2), (1.75, y2+.12), (1.55, y2+.2), (1.55, y2+.35), (1.72, y2+.42), (1.72, y3-.35), (1.55, y3-.12), (1.3, y3), (0, y3+.02)], 0, 0, RZ, 'y', 48, 'grey'); [B.ring(1.735, .022, 0, y, RZ, 'y', 48, 5, 'grey') for y in (y2+.5, y3-.4)]; arm_rf(B, 0, y2+1.2, RZ+.15, 10.6, .37); B.box(1.9, 1.05, .5, 0, y2+1.2, RZ+1.62, .12, 'grey'); [(B.box(.36, .32, .1, x, y2+1.35, RZ+1.9, .02, 'grey'), B.cube(.24, .2, .02, x, y2+1.35, RZ+1.96, 'glass')) for x in (-.5, .5)]
    for s in (1, -1): B.lathe([(.62, 0), (.56, .5), (.46, .75)], s*1.65, y2+1.2, RZ+.15, 'x' if s > 0 else '-x', 26, 'grey'); B.push(T(0, y2+.45, RZ) @ RY(s*2.4)); B.door(0, 0, 1.7, 'z+', .52, 1.2); B.pop()
    main_director(pu(B, T(0, y3, RZ) @ Matrix.Diagonal((.92, .95, .92, 1))) and B, 0, 0, 0); B.pop(); yt = y3+2.2; lines_on(B, [(1.12*math.sin(a), RZ+1.12*math.cos(a)) for a in [2*pi*i/24 for i in range(25)]], yt-.08, h=.75, wires=2, every=.9)
    B.tube([(0, yt, RZ-.9), (0, yt+1.7, RZ-1.0)], .035, 7, 'grey'); [B.ring(.36, .022, 0, yt+2.05, RZ-1.0, a, 22, 5, 'grey') for a in ('x', 'z')]


def tower(out):
    for f in (foot, fighting_bridge, platforms, upper_platforms, tower_wall, head): f(out)


KINDS, SEATS, SHEET, LAMPS, FIT = {}, [], {}, [], {}
VIEWS = {'all': ((-32, 28, 78), (0, 24, 34), 40), 'front': ((0, 26, 96), (0, 24, 34), 25), 'side': ((94, 24, 35), (0, 24, 35), 26), 'aft': ((26, 32, -2), (0, 24, 32), 46), 'low': ((-14, 13, 64), (0, 22, 36), 50), 'fb': ((13, 21, 58), (0, 19.5, 40), 44), 'mid': ((-15, 28, 54), (0, 27, 35), 44), 'top': ((-12, 41, 50), (0, 36, 34), 46), 'flank': ((17, 24, 26), (2, 23.5, 33), 50), 'wing': ((22, 15, 42), (5, 10, 30), 46)}


def build():
    out = []; tower(out); return out, {}
