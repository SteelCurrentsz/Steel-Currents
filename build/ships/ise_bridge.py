"""Steel Currents: Naval Battles. The pagoda of the Ise and the Hyuga, storey by storey. How high each deck is, how far it
runs and what shape it has are read off a kit maker's advertisement of the class's bridge (three small views, the owner's;
where each was seen from was solved for, and the outlines laid back over the pictures); that she stands as high as she does
is off photographs of the two of 1937 to 1944. Every plate, window and fitting is drawn here.

From below: the house with its two round piers aft and, either side, the lapped belt of plate round a pair of 12.7 cm guns,
her conning tower's drum before it, a walled platform on its head; the shut storey that swells out aft into two barrels
under her high-angle directors; the long compass bridge, drawn in forward, open aft; over it the wide deck of her side
lights, a tub for light guns at each fore corner, the glazed drum at its nose and the sight pods hung on her flanks; a deck
on rails; three walled decks one over another round the plated fore tower, each a different shape, a row of windows in the
tower at each; the foretop, its fore part a bare platform on ribbed plate, with the director's drum and the ten-metre
rangefinder on its tapered trunk. A thick raking trunk aft and two raking legs carry it all, and stairs join every deck.
Metres: x to port, z ahead of her middle, y over her waterline. Outlines run up her port side, aft forward."""
import mutsu_bridge as mb, nagato_bridge as nb
from mutsu_bridge import *
from nagato_bridge import pat, on, knees, girder, stair, hatchway, glasses_
import fine as fn
from kongo_bridge import seamed, slot

FK, PT, WK, CF, RFY, SD = 7.2, 10.95, 15.55, 17.05, 19.5, 20.05                              # her forecastle deck, the guns' pit, the walk round the trunk's foot, compass bridge, its roof, the side lights' deck
RD, LG, LK, YD, FT_, FD_ = 22.95, 25.8, 28.7, 31.35, 34.1, 35.05
GP = SD                                                                                 # where the light guns ahead stand
MID, RZ, CZ, CT, CP_ = 29.0, 27.0, 38.45, 14.1, 15.15                                       # her great rangefinder; her conning tower, its head and the platform on it
LADDERS = True                                                                          # the pair from her deck up to the landing aft
LATE = False                                                                             # the Hyuga of 1944
G0, G1, G2, G3, G4_ = (0, 40.1), (3.35, 32.95), (3.75, 24.95), (3.55, 30.75), (4.5, 24.1)          # light guns: on her conning tower; the fore tubs; the third walled deck aft; the yards' deck; the side lights' deck aft
SL = (3.75, 25.1)                                                                       # a signal lamp a side, on the deck with rails


def half(a): return [a[0]]+rnd(a, 1)[1:-1]+[a[-1]]
def arc_(cx, cz, r, a0, a1, n=12): return [(cx+r*math.sin(a), cz+r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]      # bearings off ahead, outboard to port
def rail(B, o, y, s, **k): lines_on(B, S_([(x-.05, z) for x, z in o], s), y, **{**dict(every=.9, wires=3), **k})
def deck_(B, o, y, inner, every=1.05, drop=.6, skip=lambda x, z: False, k=.6):
    """A deck: its plate, the pierced knees that run in to what stands under it, the girder that ties them."""
    deckp(B, o, y); knees(B, whole(o), y, inner, every, drop, MID, skip); girder(B, mirror(o), y, k, inner, MID, .26); knees(B, [(-o[0][0], o[0][1]), (o[0][0], o[0][1])], y, inner, every, drop, MID)


def wall_(B, o, y, h, s, every=.82, lip=True):
    """The bulwark round a deck, both sides of it seen: the plate, its angles, its knees within."""
    screen(B, S_([(x-.02, z) for x, z in o], s), y-.1, y+h, every)


def drum(B, x, z, r, y0, y1, seg=40, bands=(), butts=10, lid=None):
    """A round house of plate: its bands, the butts of its plates with their rivets, a lid."""
    B.lathe([(r, y0), (r, y1)]+([(r-.06, y1+.05), (0, y1+.07)] if lid else []), x, 0, z, 'y', seg, 'grey')
    for y, w in [(y0+.05, .04), (y1-.03, .035)]+[(b, .024) for b in bands]: B.ring(r+.008, w, x, y, z, 'y', seg, 5, 'grey')
    for i in range(butts): B.push(T(x, 0, z) @ RY(2*pi*(i+.5)/butts)); strap(B, .1, y1-y0-.2, 0, (y0+y1)/2, r-.004, .016); [stud(B, q*.03, y, r+.012, .012, .01) for y in run_(y0+.25, y1-.2, .34) for q in (-1, 1)]; B.pop()


def pod(B, x, z, r, y0, ys, h, a0=0.0, k=9, foot=True):
    """A sight's house: a drum with a drawn-in foot, glazed round its face between posts, a brow over the glass, a dished lid."""
    n = 36; B.lathe(([(0, y0-.42), (r*.5, y0-.36), (r-.02, y0)] if foot else [(r, y0)])+[(r, y0+.03), (r, ys)], x, 0, z, 'y', n, 'grey'); [B.ring(r+.008, w, x, y, z, 'y', n, 5, 'grey') for y, w in ((y0+.04, .03), (ys-.03, .03), (lerp(y0, ys, .55), .014))]
    B.lathe([(r-.1, ys-.04), (r-.1, ys+h+.05)], x, 0, z, 'y', n, 'black')
    for i in range(k):
        a = a0+2*pi*(i+.5)/k; w = 2*(r-.02)*math.sin(pi/k); B.push(T(x, ys+h/2, z) @ RY(a)); c = (r-.02)*math.cos(pi/k); B.box(w-.14, h-.06, .02, 0, 0, c-.03, .006, 'glass'); [B.box(w, .05, .06, 0, v, c-.01, .012, 'grey') for v in (-h/2+.02, h/2-.02)]; B.pop()
        B.push(T(x, ys+h/2, z) @ RY(a+pi/k)); B.box(.08, h+.04, .08, 0, 0, r-.05, .012, 'grey'); B.pop()
    y = ys+h; B.lathe([(r-.04, y), (r+.13, y-.05), (r+.15, y-.02), (r+.13, y+.05), (r+.02, y+.1), (r*.55, y+.2), (0, y+.24)], x, 0, z, 'y', n, 'grey'); B.cyl(.09, .1, x, y+.27, z, 'y', 10, .015, 'grey')


# ---- what it all hangs on --------------------------------------------------------------------------------------------------------------------------
def trunk(y): return 24.0+(y-18)*.183, lerp(1.62, 1.18, min(1, max(0, (y-16)/13)))                  # the thick raking trunk aft: how far ahead its middle is, how thick
def flare(B):
    """The trunk's foot, spread to a broad plated skirt from the side lights' deck to the walk: flat faces, a strap on every fold."""
    n = 12; an = [2*pi*(i+.5)/n for i in range(n)]
    def at(y, e=0.0): t = max(0, (18.95-y)/(18.95-WK))**1.25; c, r = trunk(y); return [((lerp(r+.03, 2.28, t)+e)*math.sin(a), y, c+(lerp(r+.03, 2.05, t)+e)*math.cos(a)) for a in an]
    ys = [WK, WK+.75, CF-.02, 17.9, 18.95]; B.loft([at(y) for y in ys], 'grey', caps=False); [B.tube(at(y, .012), w, 5, 'grey', closed=True) for y, w in ((WK+.06, .06), (CF+.05, .04), (17.9, .024), (18.95, .035))]
    for i in range(n): [B.beam(a, b, .1, .024, 'grey') for a, b in zip([at(y, .006)[i] for y in ys], [at(y, .006)[i] for y in ys[1:]])]


def leg(y): t = (y-WK)/(YD-WK); return lerp(4.35, .95, t), lerp(26.7, 29.5, t)


def legs(B, y0, y1):
    n = 34; r = lambda y, e=0.0: [((trunk(y)[1]+e)*math.sin(2*pi*i/n), y, trunk(y)[0]+(trunk(y)[1]+e)*math.cos(2*pi*i/n)) for i in range(n)]; B.loft([r(y0), r((y0+y1)/2), r(y1)], 'grey', caps=False); [B.tube(r(y, .01), .024, 5, 'grey', closed=True) for y in run_(y0+.7, y1-.4, 1.05)]; B.tube(r(y0+.06, .03), .06, 5, 'grey', closed=True)
    for i in range(9):
        a = 2*pi*(i+.5)/9; p = lambda y, e: ((trunk(y)[1]+e)*math.sin(a), y, trunk(y)[0]+(trunk(y)[1]+e)*math.cos(a)); B.beam(p(y0+.1, .004), p(y1-.1, .004), .1, .02, 'grey')
    for s in (1, -1):
        c = lambda y: (s*leg(y)[0], y, leg(y)[1]); B.tube([c(y0), c(y1)], .4, 26, 'grey'); [B.tube([c(y-.08), c(y+.08)], .424, 24, 'grey') for y in run_(y0+.7, y1-.5, 1.45)]; B.tube([c(y0), c(y0+.1)], .52, 24, 'grey')
        for e, w in ((.5, .035), (.8, .025)): B.tube([(c(y)[0]+s*.43*math.sin(e), y, c(y)[2]-.43*math.cos(e)) for y in (y0, y1)], w, 6, 'dark')
        if y1-y0 > 2: ym = (y0+y1)/2; a = c(ym); B.beam(a, (s*trunk(ym)[1]*.8, ym, trunk(ym)[0]+.7), .12, .2, 'grey')


def stair_x(B, s, z, x0, y0, x1, y1, w=.56):
    """A stair that runs athwart her."""
    with B.at(T(0, 0, z) @ RY(s*pi/2)): stair(B, 0, x0, y0, x1, y1, w)


# ---- the house at its foot, her conning tower --------------------------------------------------------------------------------------------------------
PC, PR = (4.6, 22.95), 1.42                                                                # the two round piers it stands on aft
BL = [(5.45, 25.3), (5.5, 26.2), (7.0, 31.8), (4.3, 36.9), (3.95, 37.25), (1.7, 37.95)]             # the belt of plate round her guns
BI = [(2.35, 28.0), (2.35, 35.3), (2.1, 35.55)]                                              # the house her compass bridge stands on, within it
BC, BR = (6.7, 23.55), 1.42                                                                # the barrels under her directors
DI = (7.35, 25.45)
UH = [(4.9, 22.6)]+arc_(*BC, BR, pi*1.28, pi*.33, 16)+[(6.35, 26.0), (5.2, 27.3), (3.5, 28.2), (2.36, 29.4)]     # the shut storey over the piers
WO = [(3.4, 21.2), (5.0, 21.35)]+arc_(*BC, BR+.12, pi*1.12, pi*.35, 14)+[(6.4, 26.2), (5.3, 27.5), (3.6, 28.5), (2.4, 29.6)]     # the walk on its roof


def foot(out):
    B = P('Bridge_House'); B.crease = 34; out.append(B); y0 = FK-.14; top = 12.1
    o = [(3.2, 24.3), (3.18, 23.0)]+arc_(*PC, PR, pi*1.5, pi*.5, 16)+[(6.02, 23.85), (4.1, 24.0), (4.1, 25.3)]+BL[:1]; L0 = Line(o)
    [B.wall(S_(o, e), y0, top, .05) for e in (1, -1)]; B.wall([(-3.2, 24.3), (3.2, 24.3)], y0, top, .05)
    for y, r in ((y0+.18, .05), (8.75, .024), (10.3, .024), (top-.05, .035)): [B.tube([(x, y, z) for x, z in outset(S_(o, s), .012)], r, 5, 'grey') for s in (1, -1)]
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t; fn.seams(B, L_, y0+.2, top-.1, 1.0, rivet=.3)
        B.lathe([(PR, top-.02), (PR-.06, top+.05), (0, top+.1)], s*PC[0], 0, PC[1], 'y', 32, 'grey')
        for a, y in ((.7, 9.5), (.0, 9.5), (-.7, 9.5), (0, 11.2)): B.push(T(s*PC[0], y, PC[1]) @ RY(pi+a)); B.port(0, 0, PR+.02, 'z+', .16); B.pop()
        # the bay between a pier and the belt: a pipe up it, a door, a louvre
        steam(B, [(s*4.75, y0, 24.65), (s*4.75, top, 24.65)], .16, .2, 1.5); B.push(T(s*4.12, y0+.12, 24.7) @ RY(s*pi/2)); B.door(0, 0, .0, 'z+', .66, 1.6); B.pop()
        # the box with a sloping lid at its shoulder
        q = [(5.4, 25.25), (6.75, 25.25), (6.75, 27.25), (5.4, 27.25)]; f = [(s*x, z) for x, z in q]; B.add([(x, y0, z) for x, z in f]+[(x, 10.6 if abs(x) < 6 else 9.7, z) for x, z in f], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (4, 5, 6, 7)] if s < 0 else [(4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 6, 5, 4)], 'grey')
        B.tube([(s*6.76, y0, 25.24), (s*6.76, 9.7, 25.24), (s*6.76, 9.7, 27.26), (s*6.76, y0, 27.26)], .03, 5, 'grey'); B.tube([(s*6.76, 9.7, 25.24), (s*5.4, 10.6, 25.24)], .03, 5, 'grey'); B.tube([(s*6.76, 9.7, 27.26), (s*5.5, 10.56, 27.26)], .03, 5, 'grey')
        with B.at(T(s*6.1, 10.16, 26.25) @ Matrix.Rotation(-s*math.atan(.9/1.35), 4, 'Z')): B.box(.62, .05, .72, 0, .02, 0, .02, 'grey'); [B.cyl(.035, .07, x_, .06, z_, 'y', 8, .01, 'dark') for x_ in (-.24, .24) for z_ in (-.28, .28)]; B.cube(.05, .06, .3, .22*s, .07, 0, 'rail')
        # the belt: three laps of plate one over another, a rolled coping, the strip where its lengths are riveted together, what hangs on it
        b = S_(BL, s); out_ = lambda e: outset(b, e)
        for ya, yb, e in ((y0, 9.68, 0.0), (9.62, 10.86, .06), (10.8, 12.0, .12)): B.wall(out_(e), ya, yb, .05); B.tube([(x, ya+.02, z) for x, z in out_(e+.01)], .035, 5, 'grey')
        B.tube([(x, 12.0, z) for x, z in out_(.1)], .07, 7, 'grey'); W = Line(out_(.0)); G = lambda t: t if s > 0 else W.L-t; W3_ = Line(out_(.12)); G3_ = lambda t: t if s > 0 else W3_.L-t
        for t in run_(.5, W.L-.3, 1.25): B.push(W.frame(G(t), 0)); strap(B, .1, 2.35, 0, 8.4, .0, .02); B.pop(); B.push(W3_.frame(G3_(t), 0)); strap(B, .1, 1.05, 0, 11.4, .0, .02); B.pop()
        t = W3_.where((lambda x, z: z > 36.85) if s > 0 else (lambda x, z: z < 36.95)); B.push(W3_.frame(t, 0)); B.box(.34, 4.7, .06, 0, 9.55, .02, .015, 'grey'); [stud(B, q*.1, y, .05, .028, .02) for y in run_(7.4, 11.8, .2) for q in (-1, 1)]; B.pop()
        for t, y, k in ((1.8, 9.1, 0), (3.2, 8.8, 1), (5.4, 9.15, 0), (8.8, 9.1, 1), (10.6, 8.9, 0)):
            B.push(W.frame(G(t), y, .02)); B.port(0, 0, 0, 'z+', .16) if k == 0 else B.lathe([(.1, 0), (.1, .22), (.17, .26), (.17, .5), (0, .54)], 0, 0, 0, 'z', 14, 'grey'); B.pop()
        # inside it: the pit's floor and lining, its knees, the steps down into it
        i_ = [(5.35, 27.7), (5.78, 28.4), (6.9, 31.8), (4.18, 36.85), (3.8, 37.1), (2.5, 37.2)]; B.wall(S_(i_, s)[::-1], PT, 11.98, .03); fl = S_([(2.3, 27.7)]+i_[:-1]+[(2.5, 37.2), (2.5, 35.2), (2.3, 35.0)], s); B.prism(fl, PT-.08, PT, 'deck', bottom=False)
        c = S_([(2.3, 27.72), (5.86, 27.72), (5.6, 26.2), (5.52, 25.27), (2.3, 25.27)], s); B.prism(c, 11.9, 12.02, 'grey'); [B.wall(q, PT-.1, 11.95, .04) for q in ([(s*2.3, 27.7), (s*5.62, 27.7)], [(s*5.62, 27.72), (s*2.3, 27.72)])]
        I = Line(S_(i_, s)); [pat(B, I.frame(t, PT), lambda: web(B, [(0, 0), (-.26, 0), (0, .85)], .035)) for t in run_(.5, I.L-.4, 1.1)]
        x, z, v = 5.1, 31.5, 11.85; B.lathe([(1.56, PT-.04), (1.56, PT+.02), (1.36, PT+.06), (1.3, PT+.16), (1.3, v-.2), (1.4, v-.1), (1.62, v-.06), (1.62, v+.01), (0, v+.01)], s*x, 0, z, 'y', 56, 'grey'); B.bolts(28, 1.47, s*x, PT+.04, z, r=.022)      # the 12.7 cm stand on a drum, clear of the house as they train
        for a in range(10): pat(B, T(s*x, PT, z) @ RY(2*pi*a/10), lambda: web(B, [(1.28, .06), (1.5, .06), (1.28, .5)], .03))
        for z_, w in ((36.0, .9), (29.0, .7)): B.box(.55, .75, w, s*2.72, PT+.4, z_, .04, 'grey'); [B.cube(.03, .1, .06, s*3.01, PT+.45, z_+q, 'dark') for q in (-.2, .2)]
        B.push(T(s*3.35, 0, 37.55) @ RY(s*.31)); B.rungs(0, y0+.4, 11.9, .12, 'z+', .42, .33, .13); B.pop()
        big_glasses(B, s*3.1, PT, 28.3, s*1.2, .12)
    B.wall([(-2.6, 27.7), (2.6, 27.7)], PT-.1, top, .04)
    # the bay between the piers: a landing across it, a rail round it, stairs up from her deck; the post her derrick is stepped in
    y = 10.4; f = [(3.18, 24.28), (3.18, 21.0)]; B.prism(mirror(f), y-.1, y-.002, 'grey', top=False); B.prism(mirror(f), y-.002, y, 'deck', bottom=False); [B.beam((-3.1, y-.2, z), (3.1, y-.2, z), .08, .22, 'grey') for z in (21.3, 22.4, 23.6)]
    lines_on(B, [(-1.75, 21.05), (1.75, 21.05)], y, every=.8, wires=2)
    for s in (1, -1): LADDERS and ladderway(B, s*2.35, 19.3, FK+.02, 20.95, y, .62); B.tube([(s*3.05, FK, 21.15), (s*3.05, y-.1, 21.15)], .08, 9, 'grey'); stair_x(B, s, 21.75, 1.6, y, 3.75, WK, .58)
    with B.at(T(0, 0, 24.28) @ RY(pi)): B.door(0, y0+.12, .02, 'z+', .74, 1.66); [B.port(x, 9.1, .02, 'z+', .16) for x in (-1.6, 1.6)]
    # the storey over it, flat beneath, swelling out into a barrel at either corner
    p = mirror(UH); B.prism(p, top, WK-.08, 'grey', top=False); U_ = Line(S_(UH, 1))
    for y, r in ((top+.06, .045), (13.8, .024), (WK-.14, .035)): B.tube([(x, y, z) for x, z in outset(p, .012, True)], r, 5, 'grey', closed=True)
    for s in (1, -1):
        L_ = Line(S_(UH, s)); g = lambda t: t if s > 0 else L_.L-t; fn.seams(B, L_, top+.1, WK-.16, 1.0, rivet=.3)
        for t, y in ((1.0, 14.6), (2.6, 14.6), (4.4, 14.6), (3.5, 13.0), (7.4, 14.5), (9.0, 14.5)): B.push(L_.frame(g(min(t, L_.L-.4)), y, .02)); B.port(0, 0, 0, 'z+', .16); B.pop()
        B.push(L_.frame(g(L_.L-2.6), 0, .02)); B.door(0, top+.14, 0, 'z+', .68, 1.6); B.pop()
        for z_, x_ in ((23.0, 5.95), (25.0, 6.2)): B.side([(5.0, 10.6), (7.6 if z_ < 24 else 6.9, top), (5.0, top)], .06, z_, m=RY(-pi/2) if s > 0 else Matrix.Diagonal((-1, 1, 1, 1)) @ RY(-pi/2), mat='grey') if False else [B.beam((s*5.7, 10.7, z_), (s*7.3, top-.05, z_), .1, .16, 'grey')]
    with B.at(T(0, 0, 22.6) @ RY(pi)): [B.port(x, 14.4, .02, 'z+', .17) for x in (-3.6, -1.2, 1.2, 3.6)]; [B.box(.5, .5, .1, x, 13.0, .04, .03, 'grey') for x in (-2.4, 2.4)]
    B.lathe([(.36, y0), (.36, WK)], 0, 0, 22.95, 'y', 26, 'grey'); [B.ring(.37, .03, 0, y, 22.95, 'y', 26, 5, 'grey') for y in run_(8.0, WK-.3, 1.4)]
    # the house within the belt that her compass bridge stands on, up to it
    i = whole(BI); B.wall(i, PT-.1, CF-.08, .05); [B.tube([(x, y, z) for x, z in outset(i, .012)], r, 5, 'grey') for y, r in ((PT+.05, .04), (12.6, .024), (14.35, .03), (CF-.16, .03))]
    for s in (1, -1):
        L_ = Line(S_(BI, s)); g = lambda t: t if s > 0 else L_.L-t; fn.seams(B, L_, PT+.05, CF-.2, .95, laps=(12.6,), rivet=.26); [pat(B, L_.frame(g(t), y, .02), lambda: B.port(0, 0, 0, 'z+', .15)) for t, y in ((2.4, 15.4), (3.6, 15.4), (5.0, 15.4), (6.5, 15.4), (5.0, 13.3), (6.7, 13.3))]; B.push(L_.frame(g(2.9), 0, .02)); B.door(0, PT+.1, 0, 'z+', .66, 1.58); B.pop()
        B.rungs(s*1.55, PT+.2, CF-.2, 35.57, 'z+', .4, .33, .13); B.push(T(s*2.22, 0, 35.44) @ RY(s*pi/4)); B.rungs(0, 12.1, CF-.2, .02, 'z+', .34, .33, .12); B.pop(); steam(B, [(s*2.45, PT, 30.3), (s*2.45, CF-.2, 30.3)], .06, .1, 1.2, sec=8); jbox(B, s*2.36, 13.2, 33.4, s*pi/2)
    with B.at(T(0, 0, 35.55)): [B.port(x, 15.4, .02, 'z+', .15) for x in (-.7, .7)]; [B.port(x, 13.2, .02, 'z+', .15) for x in (-.7, .7)]
    # her conning tower: a drum of thick plate, laps round it, slits under their brows; the walled platform on its head
    R = 1.88; B.lathe([(R+.1, FK-.12), (R+.1, FK+.2), (R, FK+.3), (R, 10.0), (R+.03, 10.04), (R+.03, 12.2), (R, 12.24), (R, CT-.16), (R-.14, CT), (0, CT+.02)], 0, 0, CZ, 'y', 60, 'grey'); [B.ring(R+.02, .03, 0, y, CZ, 'y', 60, 5, 'grey') for y in (9.98, 12.24, CT-.18)]
    for i in range(11): a = (i-5)*.4; B.push(T(0, CT-.62, CZ) @ RY(a)); B.box(.5, .26, .12, 0, 0, R, .03, 'grey'); B.cube(.36, .09, .03, 0, 0, R+.06, 'black'); B.box(.6, .04, .16, 0, .17, R+.05, .012, 'grey'); B.pop()
    for a in (.55, -.55, 1.5, -1.5): B.push(T(0, 8.8, CZ) @ RY(a)); B.port(0, 0, R+.02, 'z+', .15); B.box(.24, .4, .2, .5, .5, R-.02, .03, 'grey'); B.pop()
    B.lathe([(1.3, CT-.04), (1.02, CT+.12), (.96, CT+.34), (.96, CP_-.1)], 0, 0, 38.95, 'y', 40, 'grey'); q = [(1.55, 36.6), (2.1, 37.2), (2.3, 38.4), (2.3, 41.35), (1.4, 42.3)]; ring = ring_of(0, 38.95, .97, 0, 2*pi, 24)
    deckp(B, q, CP_); knees(B, whole(q), CP_, ring, .8, .72, 38.95); girder(B, mirror(q), CP_, .6, ring, 38.95, .26); [screen(B, S_([(x-.02, z) for x, z in q], s), CP_-.1, CP_+.98, .78) for s in (1, -1)]; screen(B, [(1.4, 42.28), (-1.4, 42.28)][::-1] if False else [(1.38, 42.28), (-1.38, 42.28)], CP_-.1, CP_+.98, .78)
    if LATE: B.lathe([(1.12, 0), (1.12, .05), (1.0, .06), (0, .06)], 0, CP_-.02, G0[1], 'y', 36, 'grey')
    else: B.lathe([(1.0, CP_), (1.0, CP_+.08), (.62, CP_+.16), (.62, CP_+.62), (.95, CP_+.7), (.95, CP_+1.5), (.86, CP_+1.62), (0, CP_+1.66)], 0, 0, G0[1]-.5, 'y', 40, 'grey'); [B.ring(.962, .02, 0, CP_+v, G0[1]-.5, 'y', 40, 5, 'grey') for v in (.74, 1.46)]; arm_rf(B, 0, CP_+1.16, G0[1]-.5, 4.5, .19); [(B.push(T(0, CP_+1.2, G0[1]-.5) @ RY(a)), B.box(.36, .3, .1, 0, 0, .95, .02, 'grey'), B.cube(.24, .17, .02, 0, 0, 1.01, 'glass'), B.pop()) for a in (-.5, .5)]
    [B.locker(s*1.75, CP_, 38.0, .8, .6, .45, s*pi/2, 'grey') for s in (1, -1)]; B.rungs(0, CT+.1, CP_+1.0, 36.9, 'z-', .4, .3, .1)


def walk(out):
    """The walk on that storey's roof, right round the trunk's foot; her high-angle directors on their coned stands over the barrels; the catwalks run out from them."""
    B = P('Bridge_Wings'); B.crease = 34; out.append(B); o = WO; f = mirror(o); B.prism(f, WK-.1, WK-.002, 'grey'); B.prism(f, WK-.002, WK, 'deck', bottom=False); tread(B, f, WK, .7); B.tube([(x, WK-.05, z) for x, z in f], .06, 6, 'grey', closed=True); [B.beam((x, WK-.12, 22.6), (x*1.02, WK-.12, 21.3), .06, .3, 'grey') for x in run_(-4.6, 4.61, 1.15)]
    lines_on(B, [(-3.05, 21.25), (3.05, 21.25)], WK, every=.9, wires=3); legs(B, WK, CF-.05)
    for s in (1, -1):
        rail(B, [(4.45, 21.32), (5.0, 21.4)]+arc_(*BC, BR+.02, pi*1.12, pi*.92, 4), WK, s); rail(B, [(5.2, 27.45), (3.6, 28.45), (2.5, 29.45)], WK, s)
        x, z = DI; y = WK+.12; B.lathe([(0, y-2.62), (.34, y-2.55), (.5, y-2.4), (1.0, y-1.2), (1.62, y-.22), (1.7, y-.12), (1.7, y), (0, y)], s*x, 0, z, 'y', 52, 'grey'); B.ring(1.71, .035, s*x, y-.06, z, 'y', 52, 6, 'grey'); [pat(B, T(s*x, 0, z) @ RY(s*a), lambda: web(B, [(.98, y-1.2), (1.66, y-.2), (1.0, y-.2)], .05)) for a in run_(-.4, 2.7, .52)]
        B.lathe([(1.36, 0), (1.36, .06), (1.24, .1), (1.2, .52), (1.32, .58), (1.32, .66), (0, .66)], s*x, y, z, 'y', 46, 'grey'); B.bolts(20, 1.3, s*x, y+.06, z, r=.02); ha_director(B, s*x, y+.62, z, s*1.35); a0, a1 = (-.3+pi/2, pi+.35) if s > 0 else (pi-.35, 1.5*pi+.3); lines_on(B, ring_of(s*x, z, 1.64, *sorted((a0, a1)), 18), y, every=.75, wires=2)
        q = [(6.9, 20.3), (8.45, 20.3), (8.45, 23.2), (7.7, 24.2), (6.9, 23.0)]; g = [(s*a, b) for a, b in q]; B.prism(g, WK-.04, WK+.03, 'grey'); [B.beam((s*6.95, WK-.5+.1*k, b), (s*8.4, WK-.08, b), .06, .14, 'grey') for k, b in enumerate((20.5, 21.6, 22.7))]; [B.side([(20.3, WK-.02), (23.2, WK-.02), (24.4, WK-1.35)], .05, s*a, [[(22.2+.62*k+.13*math.cos(t), WK-.32-.2*k+.13*math.sin(t)) for t in [2*pi*j/12 for j in range(12)]] for k in range(2)], mat='grey') for a in (7.0, 8.4)]
        lines_on(B, S_([(6.95, 22.0), (6.95, 20.35), (8.4, 20.35), (8.4, 23.4)], s), WK+.03, every=.72, wires=3)
        ladderway(B, s*2.75, 21.75, WK, 22.95, CF, .6); B.locker(s*5.6, WK, 24.6, .9, .8, .5, s*pi/2, 'grey'); hosereel(B, s*4.6, WK, 26.6, s*2.2, .36, .55); mushroom(B, s*3.3, WK, 27.2, .26, .6)


# ---- her compass bridge ------------------------------------------------------------------------------------------------------------------------------
W3 = [(3.3, 29.0), (3.24, 30.4), (2.16, 35.55), (2.0, 35.75)]
O3 = half([(2.0, 23.0), (3.6, 23.0), (4.35, 23.9), (4.8, 26.4), (4.75, 28.3), (4.1, 29.15), (3.34, 29.2)])+[(3.27, 30.45), (2.19, 35.58), (2.03, 35.78)]


def compass(out):
    """The compass bridge: a long shut room drawn in forward, sheer down its front, a row of windows round three sides, its roof's white lip; wings and an open planked deck abaft it among the legs."""
    B = P('Compass_Bridge'); B.crease = 34; out.append(B); deckp(B, O3, CF); f = whole(W3); L = Line(f); sl, h = CF+1.16, .84
    inn = mirror([(2.3, 24.2), (2.34, 35.3), (2.1, 35.55)]); knees(B, whole(O3[:-1]), CF, inn, .95, .8, 30.0, skip=lambda x, z: z > 35.3); girder(B, mirror(O3[:-2]+[(2.24, 35.4)]), CF, .6, inn, 30.0, .26)
    B.prism(mirror([(1.95, 23.05), (3.55, 23.1), (4.3, 24.0), (4.7, 26.4), (4.65, 28.2), (4.0, 29.0)]), CF, CF+.012, 'wood', bottom=False)
    B.wall(f, CF-.02, sl, .05); B.wall(f, sl+h, RFY-.06, .05); [B.tube([(x, y, z) for x, z in outset(f, d)], r, 5, 'grey') for y, d, r in ((CF+.05, .015, .04), (sl-.02, .02, .036), (sl+h+.03, .02, .03), (CF+.6, .012, .015))]
    fn.seams(B, L, CF+.04, sl-.06, .95, rivet=.24); framed(B, L, sl, h, .55, .06, L.L-.06, visor=.1, wipe=3)
    e = [(x+.13, z+(.16 if z > 35 else 0)) for x, z in W3]; E_ = whole(e); u = whole([(x*.8, 30.5+(z-30.5)*.93) for x, z in W3]); B.prism(mirror(e), RFY-.08, RFY, 'grey'); B.tube([(x, RFY-.03, z) for x, z in E_], .055, 6, 'grey'); V = [[(x, RFY+.0, z) for x, z in E_], [(x, RFY+.34, z) for x, z in u]]; grid(B, V, 'grey'); B.add([(x, RFY+.34, z) for x, z in u], [tuple(range(len(u)))], 'grey')          # its roof, folded up from the lip in shallow hips
    for i in range(1, len(E_)-1): B.tube([V[0][i], V[1][i]], .02, 4, 'grey')
    B.wall([(-3.3, 29.0), (3.3, 29.0)], CF, SD-.09, .05)
    with B.at(T(0, 0, 29.0) @ RY(pi)): [B.door(x, CF+.06, .02, 'z+', .64, 1.6) for x in (-2.6, 2.6)]; [B.port(x, CF+1.55, .02, 'z+', .15) for x in (-1.7, 1.7)]
    # the half-round stand hung on its front, a pair of glasses in it
    y = CF-.28; t = [(0, 35.7)]+[(1.36*math.sin(a), 35.85+1.36*math.cos(a)) for a in [lerp(pi*.5, 0, i/9) for i in range(10)]]; B.prism(mirror([(1.36, 35.7)]+t[1:]), y-.1, y, 'grey'); q = whole([(1.36, 35.74)]+t[1:]); screen(B, q, y-.1, y+.98, .62); [knee(B, (x, 35.6), (x, 36.95-abs(x)*.3), y, .8, .05, True, .1) for x in (-.7, 0, .7)]; big_glasses(B, 0, y, 36.35, 0, .12); [B.locker(s*.95, y, 36.1, .42, .5, .34, s*.7, 'grey') for s in (1, -1)]
    legs(B, CF, SD-.1)
    for s in (1, -1):
        w = [p for p in O3 if p[1] > 27.4 and p[1] < 29.25 and p[0] > 3.33]; wall_(B, w, CF, 1.08, s, .7); rail(B, [(3.3, 23.05)]+[p for p in O3 if p[0] > 3.4 and p[1] < 27.6], CF, s)
        rf15(B, s*4.05, CF, 27.7, s*1.6, 1.7); glasses(B, s*3.9, CF, 25.0, s*1.9); stand_box(B, s*3.2, CF, 28.5, pi, 1); B.locker(s*2.4, CF, 28.6, .8, .7, .4, pi, 'grey'); B.tube([(s*4.2, CF, 24.4), (s*4.4, SD-.1, 24.0)], .06, 9, 'grey'); B.tube([(s*4.45, CF, 27.0), (s*4.6, SD-.1, 27.0)], .06, 9, 'grey'); extinguisher(B, s*1.3, CF+.7, 28.93, pi); phone(B, s*.8, CF+1.2, 28.95, pi)
        stair(B, s*2.55, 25.7, CF, 23.95, SD, .56); [voicepipes(B, s*.8, CF, 35.2, 0, 3, 1.0)]; stand_box(B, s*1.35, CF, 34.7, s*.4, 1); big_glasses(B, s*1.55, CF, 33.6, s*.9, .12); big_glasses(B, s*2.0, CF, 32.0, s*1.2, .12)
    tb.compass_stand_(B, 0, CF, 34.0)
    flare(B)


# ---- the side lights' deck --------------------------------------------------------------------------------------------------------------------------------
SO = [(2.9, 22.3), (5.2, 22.35), (5.85, 22.85), (5.92, 24.8), (5.82, 27.2), (4.6, 28.0), (4.1, 29.4), (3.7, 31.0), (4.35, 31.35), (4.68, 32.2), (4.55, 33.5), (3.7, 34.55), (2.5, 34.8), (1.5, 34.85)]
TW = [(1.66, 29.9), (1.66, 33.75), (.88, 34.53)]                                            # her fore tower
NZ = 34.45                                                                              # the glazed drum at its nose


def core(): return mirror([(1.6, 25.6), (1.66, 29.9), (1.66, 33.7), (.9, 34.5)])


def lights_deck(out):
    B = P('Gun_Platform'); B.crease = 34; out.append(B); deck_(B, SO, SD, mirror([(1.6, 24.0), (2.9, 29.0), (2.5, 32.0), (1.9, 34.0)]), 1.0, .7, skip=lambda x, z: z > 33.8); legs(B, SD, RD-.1); lines_on(B, [(-2.85, 22.35), (2.85, 22.35)], SD, every=.9, wires=3)
    for s in (1, -1):
        wall_(B, SO+[(.84, 34.86)], SD, 1.02, s, .8); windscreen(B, S_([p for p in SO if 32 < p[1] < 34.6], s), SD+1.02, .12, .2, .7)
        # her side light in its painted box, the lamp behind two bars
        x, z = 5.94, 23.9; B.push(T(s*x, SD+.45, z) @ RY(s*pi/2)); m = 'red' if s > 0 else 'blue'; B.box(1.35, .92, .05, 0, 0, .03, .01, m); B.box(1.4, .06, .34, 0, .46, .17, .012, 'grey'); B.box(1.4, .06, .34, 0, -.46, .17, .012, 'grey'); B.box(.05, .92, .34, -s*.68 if False else .68*s, 0, .17, .012, 'grey'); B.lathe([(.12, -.24), (.14, -.2), (.14, .2), (.08, .24), (0, .25)], .1, 0, .2, 'y', 14, 'glass'); [B.cube(.5, .03, .03, .1, v, .36, 'grey') for v in (-.12, .12)]; B.pop()
        x, z = G4_; (B.lathe([(1.02, 0), (1.02, .05), (.9, .06), (0, .06)], s*x, SD-.02, z, 'y', 34, 'grey') if LATE else sight95(B, s*x, SD, z, s*1.9)); x, z = G1; B.lathe([(1.12, 0), (1.12, .05), (1.0, .06), (0, .06)], s*x, SD-.02, z, 'y', 36, 'grey')
        for z_ in (25.7, 26.6): B.locker(s*5.5, SD, z_, .8, .75, .46, s*pi/2, 'grey')
        B.locker(s*4.35, SD, 27.5, .7, .6, .4, s*2.4, 'grey'); B.locker(s*2.3, SD, 34.25, .7, .8, .42, 0, 'grey'); B.push(T(s*3.1, SD+.5, 34.67) @ RY(s*.205)); B.box(.66, .74, .3, 0, 0, .15, .03, 'grey'); B.box(.72, .04, .36, 0, .38, .17, .012, 'grey'); [B.cube(.05, .1, .03, q, .2, .31, 'dark') for q in (-.2, .2)]; B.pop()
        # a small director sight in its drum on her flank
        x, z = 3.0, 29.7; drum(B, s*x, z, .66, SD, SD+1.15, 30, (), 7); B.lathe([(.66, SD+1.15), (.58, SD+1.25), (.56, SD+1.75), (.48, SD+1.86), (0, SD+1.9)], s*x, 0, z, 'y', 30, 'grey'); arm_rf(B, s*x, SD+1.52, z, 2.2, .13, s*.35); B.push(T(s*x, SD+1.5, z) @ RY(s*.35)); B.box(.3, .28, .1, 0, 0, .56, .02, 'grey'); B.cube(.2, .16, .02, 0, 0, .62, 'glass'); B.pop()
        # the pods of her sights, hung on brackets off the tower's flank under the deck above
        for x, z, r, y in ((2.18, 33.15, .74, 22.42), (2.5, 31.35, .64, 22.62)): pod(B, s*x, z, r, y, 23.28, .62, s*.2); B.beam((s*1.6, y+.1, z), (s*(x-.3), y-.05, z), .3, .34, 'grey'); B.beam((s*1.6, y-.7, z), (s*(x-.2), y-.2, z), .08, .14, 'grey')
        stair(B, s*2.75, 26.6, SD, 24.75, RD, .56); big_glasses(B, s*5.3, SD, 27.2, s*1.6, .12); voicepipes(B, s*1.72, SD, 32.6, s*pi/2, 3, 1.05); B.tube([(s*4.6, SD, 25.6), (s*4.35, RD-.1, 25.6)], .06, 9, 'grey')
    # the round nose, from the bridge's roof up past the next deck, glazed at its head
    pod(B, 0, NZ, .8, RFY+.3, 23.12, .62, 0, 11, False); [B.ring(.808, .02, 0, y, NZ, 'y', 36, 5, 'grey') for y in (20.8, 21.9)]; [(B.push(T(0, 0, NZ) @ RY(a)), strap(B, .09, 3.0, 0, 21.5, .794, .016), B.pop()) for a in (-1.3, -.65, 0, .65, 1.3)]


def fore_tower(out):
    """Her fore tower from the bridge's roof to the foretop: plate, folded back at its corners, and at each deck a row of windows round it under a brow."""
    B = P('Fore_Tower'); B.crease = 32; out.append(B); f = whole(TW); L = Line(f)
    for y0, y1 in ((SD-.5, 24.45), (24.98, 27.0), (27.62, 30.15), (30.89, 31.3)): B.wall(f, y0, y1, .05); [B.tube([(x, y, z) for x, z in outset(f, .014)], r, 5, 'grey') for y, r in ((y0+.04, .034), (y1-.02, .034), (lerp(y0, y1, .5), .014))]; fn.seams(B, L, y0+.06, y1-.08, .8, rivet=.22)
    for y, h, v in ((24.46, .52, .1), (27.02, .58, 0), (30.17, .72, .12)): framed(B, L, y, h, .46, .05, L.L-.05, visor=v, wipe=4)
    # the plate skirt that stands out over the middle row
    nz = whole([(1.66, 32.7)]+TW[1:]); V = [[(x, 28.42, z) for x, z in outset(nz, .03)], [(x, 27.66, z) for x, z in outset(nz, .34)]]; grid(B, V, 'grey', flip=True); grid(B, [[(x*.995, y, z-.02) for x, y, z in r] for r in V], 'grey'); [B.tube(r, w, 5, 'grey') for r, w in zip(V, (.03, .034))]; Q = Line(nz); [pat(B, Q.frame(t, 0), lambda: web(B, [(.02, 27.7), (.32, 27.68), (.03, 28.36)], .03)) for t in run_(.1, Q.L-.05, .6)]
    B.wall([(-1.66, 29.9), (1.66, 29.9)], SD, YD-.1, .05); B.prism(mirror(TW), 31.24, 31.3, 'grey'); V = [[(x, 31.29, z) for x, z in outset(nz, .02)], [(x, 31.12, z) for x, z in outset(nz, .16)], [(x, 31.05, z) for x, z in outset(nz, .02)]]; grid(B, V, 'grey', flip=True)
    with B.at(T(0, 0, 29.9) @ RY(pi)): [B.door(q, y+.08, .02, 'z+', .6, 1.55) for q, y in ((.8, SD), (-.8, RD), (.8, LG), (-.8, LK))]; [B.port(q, y+1.5, .02, 'z+', .15) for q, y in ((-.8, SD), (.8, RD), (-.8, LG), (.8, LK))]
    for s in (1, -1):
        [B.tube([(s*(1.7+.05*i), y, 30.25+.13*i) for y in (SD+.1, YD-.15)], .03, 6, 'dark') for i in (0, 1)]
        for y, z in ((21.6, 32.0), (26.2, 32.9), (29.4, 32.9), (29.4, 31.6)): B.push(T(s*1.68, y, z) @ RY(s*pi/2)); B.port(0, 0, .01, 'z+', .14); B.pop()
        for y in (26.1, 29.3): B.push(T(s*1.27, y, 34.16) @ RY(s*pi/4)); B.port(0, 0, .02, 'z+', .13); B.pop()


# ---- the decks round it ----------------------------------------------------------------------------------------------------------------------------------------
RO = half([(2.3, 23.1), (4.2, 23.1), (4.75, 23.9), (4.45, 26.4), (4.0, 28.2), (3.1, 30.3), (1.7, 30.9)])
GO = [(2.3, 23.35), (4.7, 23.35), (5.28, 23.9), (5.32, 26.4), (4.8, 27.8), (4.78, 28.5), (4.88, 32.1), (1.7, 31.6)]
KO = half([(2.3, 24.7), (3.4, 25.0), (4.3, 26.5), (4.5, 28.4), (4.35, 31.0), (3.8, 32.7), (1.7, 33.2)])
YO = half([(2.4, 25.3), (3.7, 25.7), (4.3, 27.2), (4.62, 29.8), (4.62, 32.3), (3.5, 33.3), (1.9, 33.6), (.9, 33.6)])


def middle(out):
    """The deck on rails with her signal lamps, and over it the walled deck: light guns in the wide part aft, lookouts forward, a six-sided stand at each of the tower's shoulders."""
    B = P('Lamp_Deck'); B.crease = 34; out.append(B); deck_(B, RO, RD, core(), .95, .55); legs(B, RD, LG-.1); lines_on(B, [(-2.25, 23.15), (2.25, 23.15)], RD, every=.9, wires=3)
    for s in (1, -1):
        rail(B, RO, RD, s); x, z = SL; B.lathe([(.66, 0), (.66, .08), (.52, .14), (.52, .72), (.66, .78), (.66, .86), (0, .86)], s*x, RD, z, 'y', 30, 'grey'); big_glasses(B, s*3.7, RD, 27.6, s*1.5, .14); big_glasses(B, s*3.0, RD, 29.6, s*1.3, .14); B.locker(s*2.1, RD, 28.9, .8, .7, .42, s*pi/2, 'grey'); voicepipes(B, s*1.9, RD, 27.4, pi, 2, 1.05)
    A = P('Fighting_Bridge'); A.crease = 34; out.append(A); deck_(A, GO, LG, core(), 1.0, .72); legs(A, LG, LK-.1); lines_on(A, [(-1.55, 23.4), (1.55, 23.4)], LG, every=.8, wires=3)
    for s in (1, -1):
        wall_(A, [(1.55, 23.35)]+GO[:5], LG, 1.02, s, .8); wall_(A, GO[5:], LG, 1.02, s, .8); rail(A, [(4.8, 27.85), (4.78, 28.45)], LG, s, every=.5)
        x, z = G2; A.lathe([(1.02, 0), (1.02, .05), (.9, .06), (0, .06)], s*x, LG-.02, z, 'y', 34, 'grey'); A.locker(s*4.75, LG, 26.4, .8, .7, .44, s*1.7, 'grey')
        q = [(1.6, 32.55), (2.2, 32.45), (2.95, 32.95), (2.95, 33.65), (2.2, 34.15), (1.45, 33.98)]; g = [(s*x_, z_) for x_, z_ in q]; A.prism(g, LG-.1, LG-.002, 'grey', top=False); A.prism(g, LG-.002, LG, 'deck', bottom=False); screen(A, g if s > 0 else g[::-1], LG-.1, LG+.98, .6); A.add([(x_, LG-.1, z_) for x_, z_ in g]+[(s*1.62, LG-.95, 33.3)], [(i, (i+1) % 6, 6) for i in range(6)]+[(6, (i+1) % 6, i) for i in range(6)], 'grey'); big_glasses(A, s*2.35, LG, 33.3, s*.9, .14)
        [big_glasses(A, s*x_, LG, z_, s*a, .14) for x_, z_, a in ((4.3, 29.3, 1.57), (4.35, 31.2, 1.35), (2.7, 31.1, .3))]; sight95(A, s*3.3, LG, 29.8, s*1.3); A.locker(s*2.2, LG, 30.3, .8, .7, .42, s*pi/2, 'grey'); voicepipes(A, s*2.0, LG, 28.6, s*pi/2, 3, 1.05)
    stair(B, 1.98, 24.3, RD, 26.0, LG, .54); stair(B, -1.98, 24.3, RD, 26.0, LG, .54); stair(A, 1.95, 27.9, LG, 26.25, LK, .54); stair(A, -1.95, 27.9, LG, 26.25, LK, .54)


def upper(out):
    B = P('Lookout_Deck'); B.crease = 34; out.append(B); deck_(B, KO, LK, core(), .95, .7); legs(B, LK, YD-.1); lines_on(B, [(-1.6, 24.75), (1.6, 24.75)], LK, every=.8, wires=3)
    for s in (1, -1):
        wall_(B, [(1.6, 24.7)]+KO, LK, 1.0, s, .8); [big_glasses(B, s*x, LK, z, s*a, .16) for x, z, a in ((3.75, 26.7, 1.9), (3.95, 28.2, 1.6), (3.9, 29.7, 1.55), (3.8, 31.1, 1.4), (3.1, 32.3, .8))]; sight95(B, s*2.7, LK, 30.0, s*1.4); B.locker(s*2.8, LK, 25.6, .8, .7, .42, s*2.6, 'grey'); hooded(B, s*2.9, LK, 28.2, s*1.45, .6, 1.5); voicepipes(B, s*1.95, LK, 32.4, s*.8, 2, 1.0)
    stair(B, 1.9, 25.4, LK, 27.0, YD, .54); stair(B, -1.9, 25.4, LK, 27.0, YD, .54)
    # the deck of her yards
    A = P('Yard_Deck'); A.crease = 34; out.append(A); deck_(A, YO, YD, core(), .95, .7, skip=lambda x, z: z > 33.4); legs_ = lambda y0, y1: legs(A, y0, y1); n = 34; r = lambda y, e=0.0: [((trunk(y)[1]+e)*math.sin(2*pi*i/n), y, trunk(y)[0]+(trunk(y)[1]+e)*math.cos(2*pi*i/n)) for i in range(n)]; A.loft([r(YD), r(FT_-.1)], 'grey', caps=False); [A.tube(r(y, .01), .024, 5, 'grey', closed=True) for y in (YD+.1, YD+1.2, FT_-.4)]
    lines_on(A, [(-2.35, 25.35), (2.35, 25.35)], YD, every=.8, wires=3)
    for s in (1, -1):
        a = [p for p in YO if p[1] < 28.3]; b = [(4.5, 28.6)]+[p for p in YO if p[1] > 28.6 and p[0] > 1.7]; rail(A, a, YD, s); wall_(A, b, YD, 1.05, s, .78); x, z = G3; (A.lathe([(1.02, 0), (1.02, .05), (.9, .06), (0, .06)], s*x, YD-.02, z, 'y', 34, 'grey') if LATE else (sight95(A, s*x, YD, z, s*1.2), big_glasses(A, s*3.7, YD, 32.2, s*.8, .16)))
        A.locker(s*2.15, YD, 33.1, .8, .75, .44, 0, 'grey'); big_glasses(A, s*3.5, YD, 28.2, s*1.6, .16); big_glasses(A, s*3.2, YD, 26.6, s*2.2, .16); voicepipes(A, s*1.5, YD, 32.0, s*pi/2, 2, 1.05); A.locker(s*1.95, YD, 29.4, .7, .6, .4, s*pi/2, 'grey')
        # her signal yard, run out and aft: a footway between two pierced girders, its rail, its lantern, its blocks
        a, b = Vector((s*3.55, YD+.05, 27.0)), Vector((s*9.8, YD+.16, 20.5)); d = b-a; l = d.length; d.normalize(); w_ = math.atan2(d.x, d.z); A.push(T(*a) @ RY(w_) @ RX(-math.asin(d.y)))
        for e in (-.3, .3): A.side([(-.3, -.42), (-.3, .1), (l, .05), (l, -.1), (1.2, -.3)], .035, e, [[(l*t+.085*math.cos(q), -.08+.085*math.sin(q)) for q in [2*pi*j/10 for j in range(10)]] for t in run_(.06, .95, .062)], mat='grey')
        grating(A, -.28, .28, .1, l-.05, .08, .2, 'x', 'dark', .03); [A.tube([(e, .08, l*t), (e, .98, l*t)], .018, 5, 'rail') for t in (.01, .06, .12, .3, .5, .66, .82, .99) for e in (-.3, .3)]; [A.tube([(e, v, 0), (e, v, l)], .013, 4, 'rail') for e in (-.3, .3) for v in (.52, .98)]
        for t in (.3, .4, .5, .6, .7, .8, .92): A.lathe([(.035, 0), (.07, -.05), (.07, -.15), (0, -.2)], 0, -.22, l*t, 'y', 8, 'dark')
        A.lathe([(.09, 0), (.09, .2), (.16, .26), (.16, .5), (.09, .54), (.09, .7), (.16, .76), (.16, 1.0), (0, 1.06)], 0, .08, l*.62, 'y', 12, 'grey'); A.pop(); A.rod((s*2.2, YD-1.5, 27.6), tuple(a.lerp(b, .42)-Vector((0, .25, 0))), .06, 8, 'grey')
        if LATE: x, z = 5.0, 28.1; A.lathe([(0, -.52), (.34, -.5), (.6, -.14), (.6, 0), (0, 0)], s*x, YD, z, 'y', 24, 'grey'); A.beam((s*3.9, YD-.25, 28.1), (s*4.9, YD-.25, 28.1), .3, .22, 'grey'); horn22(A, s*x, YD, z, s*.5)
        stair(A, s*1.85, 28.4, YD, 26.75, FT_, .54)
    # the tower's head: the glazed drum, then the cone it spreads into under the foretop
    pod(A, 0, 33.25, .8, 31.0, 32.5, .68, 0, 11, False); B_ = [(1.66, 29.9), (1.66, 32.0), (.9, 32.6)]; A.wall(whole(B_), YD, FT_-.08, .05); [A.tube([(x, v, z) for x, z in outset(whole(B_), .012)], w, 5, 'grey') for v, w in ((YD+.05, .035), (32.7, .016), (FT_-.5, .024))]; seams(A, Line(whole(B_)), YD+.1, FT_-.55, .8, rivet=.22); A.wall([(-1.66, 29.9), (1.66, 29.9)], YD, FT_-.08, .05); A.lathe([(.86, 33.3), (.9, 33.42), (1.25, FT_-.02)], 0, 0, 33.25, 'y', 36, 'grey')


# ---- the foretop --------------------------------------------------------------------------------------------------------------------------------------------------
FA = [(2.1, 25.5), (2.85, 25.85), (3.2, 26.7), (3.18, 28.2), (3.05, 31.3)]                          # its walled part aft
FB = [(3.05, 31.3), (1.45, 35.05), (1.2, 35.25)]                                             # the bare platform ahead


def foretop(out):
    A = P('Foretop'); A.crease = 30; out.append(A); fa = half(FA); y = FT_; deckp(A, fa+[(3.0, 31.4)], y); knees(A, whole(fa), y, core(), .95, .6, MID); lines_on(A, [(-1.5, 25.55), (1.5, 25.55)], y, every=.7, wires=2) if False else screen(A, [(-2.12, 25.52), (2.12, 25.52)], y-.1, y+1.0, .8)
    [wall_(A, fa, y, 1.0, s, .8) for s in (1, -1)]
    # the fore part: a bare platform a metre higher, a deep lip to it, the ribbed plate that spreads under it from the tower's head
    p = mirror(FB); yb = FD_; A.prism(mirror([(3.05, 29.6)]+FB), yb-.02, yb, 'deck', bottom=False); tread(A, mirror([(3.05, 29.6)]+FB), yb, .62); w = whole(FB); U = Line(w); mid = 31.2; k = lambda q, v: [(x*q, v, mid+(z-mid)*q) for x, z in w]
    A.wall(outset(w, .02), yb-.24, yb+.02, .05); [A.tube([(x, v, z) for x, z in outset(w, .03)], .045, 6, 'grey') for v in (yb, yb-.24)]; [grid(A, [k(1.0, yb-.24), k(.9, yb-.3), k(.86, y-.05), k(.8, y-.2)], 'grey', flip=e) for e in (False, True)]; A.prism([(x, z) for x, _, z in k(.8, 0)], y-.22, y-.18, 'grey'); [A.tube(k(q, v), .035, 5, 'grey') for q, v in ((.862, y-.05), (.8, y-.2))]
    for t in run_(.25, U.L-.2, .62):
        x, z = U.at(t); q = lambda e: (x*e, mid+(z-mid)*e); A.add([(q(.865)[0], y+.02, q(.865)[1]), (q(.89)[0], yb-.3, q(.89)[1]), (q(.995)[0], yb-.24, q(.995)[1])], [(0, 1, 2), (2, 1, 0)], 'grey')
    A.wall([(-3.03, 29.62), (-3.03, 31.3)], y, yb, .04); A.wall([(3.03, 31.3), (3.03, 29.62)], y, yb, .04); A.wall([(-3.03, 29.6), (3.03, 29.6)], y, yb, .05); [A.add([(s*3.07, y-.1, z_), (s*2.3, y-.2, z_), (s*2.66, yb-.28, z_), (s*3.07, yb-.02, z_)], [(0, 1, 2, 3) if (s > 0) == e else (3, 2, 1, 0)], 'grey') for s in (1, -1) for z_, e in ((31.33, False), (31.3, True))]; [A.rungs(s*2.45, y+.05, yb+.05, 29.57, 'z-', .4, .24, .1) for s in (1, -1)]
    lines_on(A, [(x*.985, mid+(z-mid)*.985) for x, z in w], yb, h=.9, wires=2, every=.72)
    for s in (1, -1):
        [big_glasses(A, s*x, yb, z, s*a, .18) for x, z, a in ((2.6, 31.2, 1.35), (2.2, 32.2, 1.2), (1.8, 33.2, 1.1), (1.35, 34.2, .8), (.5, 34.7, .15))]; [big_glasses(A, s*x, y, z, s*a, .18) for x, z, a in ((2.65, 26.8, 2.1), (2.7, 28.6, 1.6))]
        A.push(T(s*2.75, y+.95, 27.75) @ RY(s*1.35)); A.lathe([(.17, -.5), (.22, -.44), (.22, .4), (.3, .5), (.3, .62), (.24, .62), (.2, .45), (0, .45)], 0, .12, 0, 'z', 18, 'grey'); A.beam((0, -.95, 0), (0, 0, 0), .12, .12, 'grey'); A.pop(); A.locker(s*2.3, y, 29.2, .7, .55, .4, pi, 'grey'); voicepipes(A, s*1.7, y, 29.45, pi, 2, .85)
    # the loop of her direction finder off its fore corner, the ladder and little gallery under it
    A.ring(.4, .03, -1.7, yb+.35, 34.95, 'x', 28, 7, 'grey'); A.rod((-1.35, yb-.12, 34.9), (-1.7, yb-.05, 34.95), .04, 6, 'grey')
    # her main director: a round house with a flat lid, sights' ports round it under brows
    z = 30.85; R = 1.72; A.lathe([(R+.12, yb), (R+.12, yb+.06), (R, yb+.12), (R, yb+1.86), (R-.05, yb+1.92), (R-.22, yb+1.98), (0, yb+2.04)], 0, 0, z, 'y', 60, 'grey'); [A.ring(R+.012, w_, 0, v, z, 'y', 60, 5, 'grey') for v, w_ in ((yb+.14, .035), (yb+1.0, .018), (yb+1.86, .035))]; A.bolts(30, R+.06, 0, yb+.06, z, r=.018)
    for i in range(12): A.push(T(0, 0, z) @ RY(2*pi*(i+.5)/12)); strap(A, .1, 1.6, 0, yb+1.0, R-.004, .018); [stud(A, q*.03, v, R+.014, .012, .01) for v in run_(yb+.3, yb+1.8, .25) for q in (-1, 1)]; A.pop()
    for a, w_ in ((0, .62), (.62, .34), (-.62, .34), (pi/2, .4), (-pi/2, .4)): A.push(T(0, yb+1.42, z) @ RY(a)); A.box(w_+.14, .4, .1, 0, 0, R+.01, .025, 'grey'); A.cube(w_, .24, .03, 0, 0, R+.055, 'glass'); A.box(w_+.24, .045, .22, 0, .24, R+.08, .012, 'grey'); A.pop()
    A.push(T(0, yb, z) @ RY(pi*.8)); A.door(0, .1, R+.0, 'z+', .56, 1.4); A.pop(); A.box(.7, .1, .8, .5, yb+2.06, z-.3, .03, 'grey'); [A.lathe([(.14, 0), (.14, .22), (.2, .26), (.2, .44), (0, .48)], x, yb+2.0, z+q, 'y', 14, 'grey') for x, q in ((-.7, .5), (.75, .7), (-.5, -.8))]
    # the tapered trunk her ten-metre rangefinder turns on
    z = RZ; q = lambda hw, hl, v: [(x, v, z+w_) for x, w_ in ((hw, hl*.6), (hw*.62, hl), (-hw*.62, hl), (-hw, hl*.6), (-hw, -hl*.6), (-hw*.62, -hl), (hw*.62, -hl), (hw, -hl*.6))]; v1 = 36.85; A.loft([q(1.42, 1.32, y), q(1.42, 1.32, y+.1), q(1.3, 1.22, y+.16), q(1.08, 1.04, v1-.2), q(1.2, 1.16, v1-.1), q(1.2, 1.16, v1)], 'grey'); [A.tube(q(lerp(1.3, 1.08, t)+.01, lerp(1.22, 1.04, t)+.01, lerp(y+.16, v1-.2, t)), .024, 5, 'grey', closed=True) for t in (.33, .68)]
    A.push(T(0, y+.1, z-1.2) @ RY(pi) @ RX(-.075)); A.door(0, .02, .0, 'z+', .62, 1.55); A.pop(); [(A.push(T(s*1.22, y+1.5, z) @ RY(s*pi/2) @ RX(-.085)), louvre(A, .8, .7), A.pop()) for s in (1, -1)]
    yr = v1; R = 1.02; A.lathe([(1.14, yr), (1.14, yr+.1), (R, yr+.16), (R, yr+2.05), (R-.08, yr+2.15), (0, yr+2.2)], 0, 0, z, 'y', 48, 'grey'); [A.ring(R+.012, .024, 0, v, z, 'y', 48, 5, 'grey') for v in (yr+.22, yr+.8, yr+2.0)]; A.bolts(22, 1.09, 0, yr+.1, z, r=.018); yc = 38.2; arm_rf(A, 0, yc, z, 10.4, .3)
    for s in (1, -1): A.lathe([(.66, .55), (.62, 1.0), (.36, 2.5), (.34, 2.6)], 0, yc, z, 'x' if s > 0 else '-x', 30, 'grey'); A.push(T(s*.42, yc+.2, z+.96) @ RY(s*.4)); A.box(.38, .36, .12, 0, 0, .0, .03, 'grey'); A.cube(.26, .2, .03, 0, 0, .07, 'glass'); A.box(.46, .04, .18, 0, .21, .05, .01, 'grey'); A.pop(); A.beam((s*.7, yc-.95, z), (s*2.3, yc-.3, z), .1, .14, 'grey')
    A.push(T(0, yr, z-R) @ RY(pi)); A.door(0, .3, .02, 'z+', .5, 1.2); A.rungs(.55, .25, 2.2, -.1, 'z+', .3, .3, .16); A.pop()
    # her air search aerial over it: the mattress and its frame ahead, the shut house and the footway abaft
    yh = yr+2.15; A.lathe([(1.12, yh), (1.12, yh+.06), (.8, yh+.1), (.8, yh+1.5), (.74, yh+1.58), (0, yh+1.62)], 0, 0, z-.1, 'y', 40, 'grey'); [A.ring(.812, .02, 0, yh+v, z-.1, 'y', 40, 5, 'grey') for v in (.2, .85, 1.45)]; lines_on(A, ring_of(0, z-.1, 1.08, -1.9, 1.9, 22), yh+.06, h=1.0, wires=3, every=.55); A.push(T(0, yh+.1, z-.1) @ RY(pi*.9)); A.door(0, .05, .8, 'z+', .5, 1.2); A.pop()
    radar21(A, 0, yh+.3, z+1.02, 3.5, 1.9, trunk=False); [A.beam((s*.6, yh+v, z+.4), (s*.9, yh+v, z+.98), .07, .1, 'grey') for s in (1, -1) for v in (.4, 1.4)]
    A.lathe([(.1, yh+1.6), (.1, yh+1.9), (.05, yh+1.95), (.04, yh+2.7), (0, yh+2.72)], 0, 0, z-.1, 'y', 12, 'grey'); A.tube([(-.42, yh+2.35, z-.1), (.42, yh+2.35, z-.1)], .02, 5, 'grey')


def tower(out):
    for f in (foot, walk, compass, lights_deck, fore_tower, middle, upper, foretop): f(out)


KINDS, SEATS, SHEET, LAMPS, FIT, CRISP = {}, [], {}, [], {}, .07
def eye(dx, dy, dz, d=150.0, at=(0, 24.0, 30)): return tuple(a+d*q for a, q in zip(at, (dx, dy, dz)))
_a, _b, _e = 45.5*pi/180, 32*pi/180, 10*pi/180
VIEWS = {'nose': ((-3, 33, 50), (0, 30, 31), 44), 'bay': ((22, 9, 12), (4.5, 10, 25), 34), 'neck': ((-9, 13, 47), (0, 14.5, 38), 44), 'kit': (eye(-math.sin(_a)*math.cos(_e), math.sin(_e), math.cos(_a)*math.cos(_e)), (0, 24.0, 30), 14.6), 'kitaft': (eye(-math.sin(_b), .02, -math.cos(_b)), (0, 24.0, 27), 14.0), 'all': ((-34, 28, 74), (0, 23, 30), 40), 'front': ((0, 24, 92), (0, 23, 30), 26), 'side': ((86, 24, 30), (0, 24, 30), 27), 'aft': ((34, 34, -12), (0, 22, 28), 42), 'close': ((-15, 24, 53), (0, 22, 32), 44), 'low': ((-18, 9, 52), (-1, 14, 33), 46), 'pit': ((-16, 22, 42), (-4, 11, 31), 38), 'head': ((-13, 41, 48), (0, 35.5, 30), 38), 'under': ((-14, 14, 46), (0, 27, 31), 40), 'stairs': ((-9, 17, 4), (0, 14, 24), 48), 'top': ((-12, 52, 44), (0, 34, 30), 34)}


def build():
    out = []; tower(out); return out, {}
