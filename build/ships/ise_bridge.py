"""Steel Currents: Naval Battles. The pagoda of the Ise as she wore it from her rebuilding of 1935-37 to 1943. From
below: the broad house at its foot, a twin 12.7 cm on its roof at either hand, and before it her conning tower with
two rangefinders side by side on its head; the block that carries her compass bridge, a faceted storey tapering to a
flat face; on its roof the walled stand of two twin 25 mm, parted by a tall sheer trunk like a ship's stem; the wings
of her high-angle directors and their glazed sighting drums; the round-cornered deck of her signal lamps; the long
walled deck whose after end carries two more twins; her upper fighting bridge with a prow for a face, its flared head
and the lookouts' deck round it; the deck her signal yards run out from; the foretop, her main director and her
ten-metre rangefinder on its louvred trunk. A thick pole and three raking legs stand up through all of it. The make-up
is off photographs of her and her sister of 1937 to 1942 and off pictures of detailed models of the two; its sizes are
the game's own reading of them. Metres: x to port, z ahead of her middle, y over her waterline. Outlines run up her
port side, aft forward."""
import mutsu_bridge as mb
from mutsu_bridge import *
import fine as fn
from kongo_bridge import seamed, slot

FK, HD, CF, GP, WD, SD, LG, LK, YD, FT_ = 7.2, 12.9, 18.5, 21.4, 21.1, 23.8, 26.8, 29.35, 32.4, 34.75
MID, PZ = 30.6, 31.2
TWO_SIGHTS = True                                                                       # the pair of rangefinders on her conning tower
def rim(B, o, y, r=.03): B.tube([(x*1.003, y, MID+(z-MID)*1.003) for x, z in o], r, 5, 'grey', closed=True)
def P_(o, s, fn_, y, dy=.0): L_ = Line(S_(o, s)); return L_, (lambda t: t if s > 0 else L_.L-t)
def ports_on(B, o, y, ts, r=.16):
    for s in (1, -1):
        L_ = Line(S_(o, s))
        for t in ts: B.push(L_.frame(t if s > 0 else L_.L-t, y, .02)); B.port(0, 0, 0, 'z+', r); B.pop()
def door_on(B, o, y, ts, w=.68, h=1.6, sides=(1, -1)):
    for s in sides:
        L_ = Line(S_(o, s))
        for t in ts: B.push(L_.frame(t if s > 0 else L_.L-t, y+.07, .01)); B.door(0, 0, 0, 'z+', w, h); B.pop()


# ---- what it all hangs on: the pole up its middle, a raking leg at either hand, one astern ---------------------------------------------------------
def side_leg(y): t = (y-HD)/(FT_-HD); return lerp(5.05, .85, t), lerp(25.5, 30.2, t)
def aft_leg(y): t = (y-HD)/(FT_-HD); return lerp(23.3, 26.6, t)


def legs(B, y0, y1, pole=True, aft=True, sides=True):
    for s in (1, -1) if sides else ():
        p = lambda y: (s*side_leg(y)[0], y, side_leg(y)[1]); B.tube([p(y0), p(y1)], .43, 20, 'grey')
        for y in run_(y0+.5, y1-.3, 1.5): B.tube([p(y-.06), p(y+.06)], .452, 20, 'grey')
        B.tube([(p(y0)[0]+s*.4, y0, p(y0)[2]+.18), (p(y1)[0]+s*.4, y1, p(y1)[2]+.18)], .035, 6, 'dark'); B.tube([(p(y0)[0]+s*.42, y0, p(y0)[2]+.06), (p(y1)[0]+s*.42, y1, p(y1)[2]+.06)], .025, 6, 'dark')
    if aft:
        q = lambda y: (0, y, aft_leg(y)); B.tube([q(y0), q(y1)], .36, 18, 'grey'); [B.tube([q(y-.06), q(y+.06)], .38, 18, 'grey') for y in run_(y0+.5, y1-.3, 1.5)]
        for y in run_(y0+.3, y1-.2, .36): z = aft_leg(y)-.36; B.tube([(-.19, y, z+.02), (-.19, y, z-.13), (.19, y, z-.13), (.19, y, z+.02)], .016, 4, 'rail')
    if pole: B.lathe([(.5, y0), (.5, y1)], 0, 0, PZ, 'y', 32, 'grey'); [B.ring(.51, .022, 0, y, PZ, 'y', 32, 5, 'grey') for y in run_(y0+.3, y1-.3, 1.3)]


# ---- the house at its foot, her conning tower --------------------------------------------------------------------------------------------------------
HO = [(3.4, 24.6), (5.4, 25.0), (6.6, 26.4), (6.75, 28.4), (6.75, 33.0), (6.2, 34.8), (4.9, 36.2), (2.3, 36.7)]
GX, GZ = 5.0, 31.2                                                                        # the upper pair of 12.7 cm


def foot(out):
    B = P('Bridge_House'); B.crease = 32; out.append(B); o = [HO[0]]+rnd(HO, 1)[1:-1]+[HO[-1]]; f = mirror(o); y0 = FK-.12; B.prism(f, y0, HD-.08, 'grey', top=False, bottom=False); deckp(B, o, HD, .1, .7); rim(B, f, y0+.16, .05); rim(B, f, 10.05, .024); rim(B, f, HD-.14, .03); seamed(B, o, y0+.2, HD-.12, 1.45); L0 = Line(o)
    ports_on(B, o, 9.0, [t for t in run_(2.0, L0.L-1.2, 1.35) if abs(t-6.4) > .8 and abs(t-11.2) > .8]); ports_on(B, o, 11.6, run_(1.4, L0.L-.9, 1.35)); door_on(B, o, y0+.12, (6.4, 11.2), .74, 1.66)
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for t, y in ((4.4, 8.0), (8.8, 8.0), (10.0, 10.8)): B.push(L_.frame(g(t), y, .02)); louvre(B, .85, .7); B.pop()
        B.push(L_.frame(g(3.2), 0, 0)); B.rungs(0, y0+.4, HD+.05, .02, 'z+', .42, .33, .13); B.pop(); steam(B, [tuple(L_.frame(g(7.6), y, .14) @ Vector((0, 0, 0))) for y in (y0, HD-.2)], .08, .1, 1.3)
        q = [p for p in o if p[1] < 28.0]; lines_on(B, S_([(x-.12, z) for x, z in q], s), HD, every=.95); w = [p for p in o if p[1] > 28.4]; screen(B, S_(w, s), HD-.1, HD+1.1, .9, plates=True); [knee(B, (s*6.68, z), (s*5.95, z), HD, .0, .04) for z in ()]
        x, z = GX, GZ; B.lathe([(2.02, 0), (2.02, .06), (1.86, .1), (0, .1)], s*x if False else s*x, HD-.04, z, 'y', 56, 'grey') if x+2.02 < 6.9 else B.lathe([(1.7, 0), (1.7, .06), (1.6, .1), (0, .1)], s*x, HD-.05, z, 'y', 56, 'grey')
        for z, a in ((34.6, 1.2), (26.6, 1.9)): big_glasses(B, s*5.3, HD, z, s*a, .12)
        B.locker(s*3.6, HD, 35.7, 1.1, .8, .5, 0, 'grey'); B.locker(s*4.6, HD, 27.6, 1.1, .85, .5, s*pi/2, 'grey'); B.locker(s*3.3, HD, 33.8, .9, .8, .5, s*pi/2, 'grey'); mushroom(B, s*2.6, HD, 25.4, .32, .85); mushroom(B, s*5.6, HD, 28.2, .3, .8); stand_box(B, s*3.2, HD, 28.8, s*pi/2, 1)
    B.push(T(0, 0, 24.55) @ RY(pi)); [B.port(x, v, .02, 'z+', .16) for x in (-2.6, -1.3, 1.3, 2.6) for v in (9.0, 11.6)]; B.door(0, y0+.12, 0, 'z+', .74, 1.66); B.pop(); lines_on(B, [(-3.2, 24.75), (3.2, 24.75)], HD, every=1.0)
    # her conning tower: a drum of thick plate drawn in below, its slits under their brows, the platform on its head reached by a bridge from the storey behind
    CZ, CT = 39.6, 15.6; ov = lambda hw, hl, y, n=52: [(x, y, CZ+q) for x, q in oval(hw, hl, n, .2)]; B.loft([ov(1.95, 1.75, FK-.1), ov(1.95, 1.75, FK+.25), ov(1.72, 1.55, FK+.4), ov(1.72, 1.55, CT-2.5), ov(1.95, 1.8, CT-2.2), ov(1.95, 1.8, CT-.25), ov(1.8, 1.66, CT)], 'grey', caps=True)
    for y, k in ((FK+2.4, 1.73), (FK+4.4, 1.73), (CT-2.2, 1.97), (CT-.25, 1.965)): B.tube(ov(k, k-.17, y), .028, 5, 'grey', closed=True)
    for i in range(9): a = (i-4)*.44; B.push(T(1.95*math.sin(a), CT-.95, CZ+1.8*math.cos(a)) @ RY(a)); B.box(.6, .34, .14, 0, 0, .01, .04, 'grey'); B.cube(.42, .1, .03, 0, 0, .085, 'black'); B.box(.7, .05, .2, 0, .21, .06, .015, 'grey'); B.pop()
    for s in (1, -1):
        for v in (8.8, 11.0): B.push(T(s*1.62, v, CZ+.4) @ RY(s*1.3)); B.port(0, 0, .04, 'z+', .15); B.pop()
        for z, d in ((40.6, 1), (38.4, -1)): B.tube([(s*1.3, CT-2.6, CZ+(z-CZ)*.9), (s*2.35, 17.4, z+d*.2)], .11, 10, 'grey')
    B.push(T(0, 0, CZ-1.58) @ RY(pi)); B.door(0, FK+.1, .0, 'z+', .66, 1.6); B.rungs(.9, FK+1.9, CT-.1, 0, 'z+', .4, .33, .12); B.pop(); B.lathe([(1.15, CT-.02), (1.0, CT+.5), (.95, 17.5)], 0, 0, CZ, 'y', 36, 'grey')
    q = [(2.7, 35.2), (2.85, 37.4), (3.2, 38.6), (3.2, 40.6), (2.5, 41.5), (0, 41.6)]; o = [q[0]]+rnd(q, 1)[1:]; deckp(B, o, 17.65, .1, .6); lines_on(B, S_([(x-.08, z) for x, z in o if z > 35.4], 1), 17.65, every=.95); lines_on(B, S_([(x-.08, z) for x, z in o if z > 35.4], -1), 17.65, every=.95)
    for z in run_(35.9, 41.2, 1.05): e = Line(o); w = next(x for x, zz in [e.at(t) for t in run_(0, e.L, .1)] if zz >= z); B.side([(-w+.05, 17.55), (w-.05, 17.55), (w-.05, 17.44), (.95, 17.1), (-.95, 17.1), (-w+.05, 17.44)], .04, z, m=RY(pi/2), mat='grey') if False else [B.beam((s*.2, 17.4, z), (s*(w-.1), 17.48, z), .05, .22, 'grey') for s in (1, -1)]
    for s in (1, -1) if TWO_SIGHTS else ():
        x, z = 1.72, 40.1; B.lathe([(.95, 17.65), (.95, 17.72), (.7, 17.78), (.62, 18.1), (.95, 18.22), (.98, 18.3), (.98, 19.3), (.9, 19.4), (0, 19.44)], s*x, 0, z, 'y', 40, 'grey'); [B.ring(.985, .018, s*x, v, z, 'y', 40, 5, 'grey') for v in (18.34, 19.26)]; arm_rf(B, s*x, 18.8, z+(.0), 3.1, .19); B.push(T(s*x, 18.85, z+.96)); B.box(.4, .34, .1, 0, 0, 0, .03, 'grey'); B.cube(.26, .18, .03, 0, 0, .06, 'glass'); B.pop(); B.tube([(s*x-.12, 19.42, z), (s*x-.12, 19.66, z), (s*x+.12, 19.66, z), (s*x+.12, 19.42, z)], .025, 5, 'grey')
        B.locker(s*1.9, 17.65, 36.8, .8, .7, .42, s*pi/2, 'grey')


# ---- the block under her compass bridge, and that bridge ----------------------------------------------------------------------------------------------
BO = [(2.1, 26.4), (2.65, 26.9), (2.7, 28.0), (2.7, 33.6), (2.2, 35.0), (0, 35.1)]
CB_ = [(4.2, 27.6), (4.3, 29.4), (4.25, 30.6), (2.35, 35.6), (0, 35.65)]


def block(out):
    B = P('Lower_Bridge'); B.crease = 32; out.append(B); o = [BO[0]]+rnd(BO, 1)[1:]; f = mirror(o); B.prism(f, HD-.02, CF-.1, 'grey', bottom=False); seamed(B, o, HD+.05, CF-.65, 1.3, (15.6,)); rim(B, f, HD+.06, .045); legs(B, HD, CF-.05, pole=False, aft=False); legs(B, FK, CF-.05, pole=False, sides=False); L0 = Line(o)
    ports_on(B, o, 14.5, [t for t in run_(1.6, L0.L-.8, 1.25) if abs(t-4.6) > .7]); ports_on(B, o, 16.8, run_(1.6, L0.L-.8, 1.25)); door_on(B, o, HD, (4.6,))
    B.push(T(0, 0, 26.4) @ RY(pi)); B.door(0, HD+.07, 0, 'z+', .7, 1.62); [B.port(x, 16.8, .02, 'z+', .16) for x in (-1.2, 1.2)]; B.pop()
    m = mirror([(x+.1, z+(.12 if z > 35 else 0)) for x, z in [(4.2, 26.8)]+CB_[1:]]); B.prism(m, CF-.12, CF-.02, 'grey'); rim(B, m, CF-.07, .05)                 # the storey's floor stands out over the block on deep knees
    e = Line(whole(CB_)); n = 18
    for i in range(n+1):
        x, z = e.at(e.L*(i+.5)/(n+1)); a = (x*.56, 30.8+(z-30.8)*.82); l = math.dist(a, (x, z)); w = math.atan2(x-a[0], z-a[1])
        with B.at(T(a[0], CF-.12, a[1]) @ RY(w)): B.side([(0, 0), (l-.04, 0), (l-.04, -.1), (0, -1.5)], .04, 0, [[(l*.34+.13*math.cos(q), -.42+.13*math.sin(q)) for q in [2*pi*j/12 for j in range(12)]]] if l > 1 else (), mat='grey')
    for s in (1, -1): B.rungs(s*2.72, HD+.2, CF-.7, 30.4, 'x+' if s > 0 else 'x-', .42, .33, .13); steam(B, [(s*2.8, HD, 27.4), (s*2.8, CF-.2, 27.4)], .07, .1, 1.3)


def compass(out):
    B = P('Compass_Bridge'); B.crease = 32; out.append(B); y1, h = CF+1.45, .68; top = GP-.1; zj = 29.4
    B.prism(mirror([(4.2, 26.8)]+CB_[1:]), CF-.03, CF, 'deck', bottom=False); tread(B, mirror(CB_), CF, .7); w = [(4.3, zj)]+CB_[2:]; f = whole(w); L_ = Line(f)
    B.wall(f, CF-.02, y1, .05); B.wall(f, y1+h, top, .05); framed(B, L_, y1, h, .62, visor=.18, wipe=2); plated(B, outset(f, .015), CF+.02, y1-.06, 1.0); [B.tube([(x, y, z) for x, z in outset(f, .02)], .03, 5, 'grey') for y in (y1-.03, y1+h+.05, CF+.72)]; seamed(B, w, CF+.05, y1-.1, .95)
    # shut behind by her chart house, doors to the wings
    q = [(2.2, 26.6), (2.5, 27.0), (2.5, zj-.1)]; B.prism(mirror(q), CF, top, 'grey', top=False, bottom=False)
    for s in (1, -1):
        B.add([(s*4.28, CF, zj), (s*2.5, CF, zj-.12), (s*2.5, top, zj-.12), (s*4.28, top, zj)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); B.push(T(s*3.35, CF+.06, zj-.1) @ RY(pi)); B.door(0, 0, 0, 'z+', .7, 1.6); B.pop(); lit(B, q[1], q[2], CF+1.5, 1.2, sg=(s,))
        for z, a in ((30.4, 1.5), (31.8, 1.3), (33.2, 1.1)): big_glasses(B, s*(4.3-.38*(max(0, z-30.6))-.75), CF, z, s*a, .12)
        voicepipes(B, s*.9, CF, 35.0, 0, 3, 1.0); stand_box(B, s*1.6, CF, 33.8, s*.5, 1)
    B.add([(2.5, CF, zj-.12), (-2.5, CF, zj-.12), (-2.5, top, zj-.12), (2.5, top, zj-.12)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); tb.compass_stand_(B, 0, CF, 33.8); B.box(1.5, .9, .8, 0, CF+.45, 30.8, .04, 'wood'); legs(B, CF, GP-.05, pole=False)


# ---- the wings of her directors, behind the compass bridge ------------------------------------------------------------------------------------------------
WO = [(0, 23.0), (4.6, 23.0), (7.4, 23.3), (8.6, 24.2), (8.7, 26.6), (7.9, 27.9), (6.0, 28.4), (4.4, 29.2)]
SI = (7.35, 25.7)                                                                      # the glazed drums her high-angle fire was sighted from
DI = (6.05, 25.4)                                                                      # the directors over them


def wings(out):
    B = P('Bridge_Wings'); B.crease = 32; out.append(B); o = rnd(WO, 1); y = CF-.9; deckp(B, o, y, .1, .66); under(B, o, y, .5, 27.0, 1.05, .56, (.7,)); lines_on(B, whole(o)[1:-1], y, every=.95)
    for s in (1, -1):
        for a, b, f, c in ((7.6, 24.4, 7.4, 23.6), (7.8, 27.0, 7.3, 27.2), (4.8, 23.6, 4.4, 23.4)): B.tube([(s*f, FK, c), (s*a, y-.1, b)], .1, 10, 'grey'); B.lathe([(.24, 0), (.24, .05), (.14, .12)], s*f, FK, c, 'y', 14, 'grey')
        x, z = SI; B.lathe([(.4, y-.75), (.95, y-.12), (1.02, y), (1.02, y+1.12), (1.08, y+1.16), (1.08, y+1.24)], s*x, 0, z, 'y', 48, 'grey'); N = 12
        for k in range(N):                                                             # a drum glazed all round between its posts, a dished lid on it
            a = 2*pi*(k+.5)/N; B.push(T(s*x, y+1.6, z) @ RY(a)); B.box(.1, .78, .08, -.26, 0, 1.0, .01, 'grey'); B.cube(.44, .6, .02, 0, 0, .96, 'glass'); B.box(.5, .05, .06, 0, .32, 1.0, .01, 'grey'); B.pop()
        B.lathe([(1.12, y+1.94), (1.12, y+2.02), (.7, y+2.2), (0, y+2.26)], s*x, 0, z, 'y', 48, 'grey'); arm_rf(B, s*x, y+2.36, z, 1.5, .07); B.lathe([(.12, y+2.2), (.12, y+2.44), (0, y+2.46)], s*x, 0, z, 'y', 12, 'grey')
        B.locker(s*4.4, y, 23.7, 1.0, .8, .5, 0, 'grey'); B.locker(s*5.6, y, 27.4, .8, .7, .42, s*pi/2, 'grey'); stand_box(B, s*3.6, y, 24.4, pi, 1); lamp60(B, s*5.8, y, 23.9, s*2.4)
        # over it, on a stand of its own off her legs, the director of her high-angle guns
        x, z = DI; yd = WD; q = rnd([(1.6, 23.2), (4.4, 23.2), (7.4, 23.8), (7.7, 25.4), (7.2, 27.0), (4.6, 27.6), (2.4, 28.2)], 1); f = S_(q, s); B.prism(f, yd-.1, yd-.002, 'grey', top=False); B.prism(f, yd-.002, yd, 'deck', bottom=False); B.tube([(a, yd-.05, b) for a, b in f], .055, 6, 'grey', closed=True)
        for b in run_(23.7, 27.2, .85): B.beam((s*2.4, yd-.36, b), (s*7.0, yd-.2, b), .05, .3, 'grey')
        lines_on(B, S_([p for p in q if p[0] > 2.6 and not (p[1] > 27.3 and p[0] < 4)], s), yd, every=.95); [B.tube([(s*a, y, b), (s*(a+e), yd-.12, b)], .07, 9, 'grey') for a, b, e in ((4.9, 23.9, .9), (4.9, 27.2, .8))]
        B.lathe([(1.4, yd), (1.4, yd+.06), (1.28, yd+.1), (1.22, yd+.62), (1.36, yd+.7), (1.36, yd+.78), (0, yd+.78)], s*x, 0, z, 'y', 44, 'grey'); ha_director(B, s*x, yd+.74, z, s*1.75)
    ladderway(B, 1.4, 25.6, HD, 23.6, y, .6) if False else B.stairs((1.5, HD, 26.0), (1.5, y, 23.2), .6) if False else None


# ---- her bridge's roof: the light guns' stand, the trunk that parts it --------------------------------------------------------------------------------------
GO = [(0, 27.4), (3.4, 27.4), (4.3, 28.4), (4.75, 30.4), (4.75, 32.6), (4.1, 34.4), (2.9, 35.7), (1.5, 36.1), (0, 36.1)]
TR = [(2.3, 28.6), (2.45, 29.2), (2.45, 31.0), (1.5, 32.6), (1.25, 34.4), (.62, 35.5), (0, 35.6)]
G1 = (3.35, 32.7)                                                                      # a twin 25 mm a side
SL = (3.55, 26.0)                                                                      # a 60 cm signal lamp a side


def gun_deck(out):
    B = P('Gun_Platform'); B.crease = 32; out.append(B); o = rnd(GO, 2); deckp(B, o, GP, .1, .64); under(B, o, GP, .72, 30.6, 1.05, .34, ()); a = [p for p in o if p[1] > 29.0]; bulwark(B, a, GP, 1.1, closed=False, deflect=None); legs(B, GP, SD-.05)
    c = [TR[0]]+rnd(TR, 1)[1:]; f = mirror(c); r = lambda k, y: [(x*k, y, 31.4+(z-31.4)*k) for x, z in f]; B.loft([r(1, GP), r(1, LG-1.3), r(1.14, LG-.1)], 'grey', caps=False); rim(B, [(p[0], p[2]) for p in r(1, 0)], GP+.06, .045); seamed(B, c, GP+.05, LG-1.4, 1.1, (GP+2.0,)); [B.tube(r(k, y), .03, 5, 'grey', closed=True) for k, y in ((1.004, LG-1.3), (1.142, LG-.12))]
    ports_on(B, c, GP+1.6, (3.4, 4.6)); ports_on(B, c, GP+3.2, (.9, 2.1, 3.4, 4.6)); door_on(B, c, GP, (1.2,))
    B.tube([(0, GP, 35.63), (0, LG-1.3, 35.63), (0, LG-.1, 36.2)], .035, 6, 'grey'); [B.rungs(s*1.32, GP+.2, LG-.3, 33.6, 'x+' if s > 0 else 'x-', .4, .33, .12) for s in (1,)]
    for s in (1, -1):
        x, z = G1; B.lathe([(.9, 0), (.9, .05), (.8, .06), (0, .06)], s*x, GP-.02, z, 'y', 30, 'grey'); hooded(B, s*3.9, GP, 30.2, s*1.45); B.locker(s*2.0, GP, 35.0, .8, .7, .42, s*.6, 'grey'); B.locker(s*3.0, GP, 30.6, .8, .7, .42, s*pi/2, 'grey'); lines_on(B, S_([p for p in o if p[1] < 29.2], s)[0 if s > 0 else 0:], GP, every=.95)
    # the round-cornered deck behind and over it, where her signal lamps and lookouts stood
    A = P('Lamp_Deck'); A.crease = 32; out.append(A); q = [(0, 23.6), (2.9, 23.6), (4.2, 24.3), (4.7, 25.6), (4.6, 27.0), (4.0, 28.6), (3.2, 30.0), (2.4, 30.6)]; o = rnd(q, 2); deckp(A, o, SD, .1, .62); under(A, o, SD, .5, 27.6, 1.0, .46, (.7,)); w = [p for p in o if p[1] < 29.6]; bulwark(A, w, SD, 1.0, closed=False); legs(A, SD, LG-.05)
    for s in (1, -1):
        x, z = SL; A.lathe([(.66, 0), (.66, .08), (.52, .14), (.52, .72), (.66, .78), (.66, .86), (0, .86)], s*x, SD, z, 'y', 30, 'grey'); big_glasses(A, s*3.6, SD, 28.0, s*1.5, .14); big_glasses(A, s*2.0, SD, 24.2, s*2.8, .14); voicepipes(A, s*1.0, SD, 24.0, pi, 2, 1.05); A.locker(s*2.7, SD, 24.6, .8, .7, .42, pi, 'grey')
        # the pierced webs that carry the guns' deck overhead
        for x in (1.1, 2.6): A.side([(23.75, SD+.0), (24.5, SD), (26.2, LG-.1), (23.2, LG-.1)], .05, s*x, [[(24.35+.2*math.cos(a)+.16*k, SD+.75+.62*k+.2*math.sin(a)) for a in [2*pi*j/14 for j in range(14)]] for k in range(4)], mat='grey')
    ladderway(A, 1.6, 27.2, GP, 25.2, SD, .54); ladderway(A, -1.6, 25.4, SD, 27.6, LG, .54)


# ---- the long walled deck, her upper fighting bridge ----------------------------------------------------------------------------------------------------------
LO = [(0, 22.7), (3.2, 22.7), (4.4, 23.5), (4.6, 24.9), (3.9, 26.2), (3.75, 27.0), (4.35, 27.9), (4.45, 30.4), (4.0, 31.7), (2.5, 33.4), (1.15, 34.9), (.75, 35.1), (0, 35.1)]
G2 = (3.0, 24.4)
RM = [(2.3, 28.0), (2.85, 28.5), (2.95, 29.4), (2.95, 32.0), (.95, 34.5), (0, 34.6)]
KO = [(0, 26.9), (3.1, 26.9), (4.2, 27.6), (4.5, 29.0), (4.4, 30.8), (3.9, 32.0), (2.9, 32.9)]


def upper_bridge(out):
    B = P('Fighting_Bridge'); B.crease = 32; out.append(B); o = [LO[0]]+rnd(LO[:-3], 1)[1:-1]+LO[-3:]; deckp(B, o, LG, .1, .62); under(B, o, LG, .62, 29.6, 1.05, .5, ()); bulwark(B, o, LG, 1.05, closed=False); legs(B, LG, LK-.05)
    for s in (1, -1):
        x, z = G2; B.lathe([(.9, 0), (.9, .05), (.8, .06), (0, .06)], s*x, LG-.02, z, 'y', 30, 'grey'); [big_glasses(B, s*3.75, LG, z_, s*a, .14) for z_, a in ((28.4, 1.6), (29.6, 1.55), (30.8, 1.4))]; B.locker(s*1.2, LG, 23.3, .9, .7, .42, pi, 'grey'); B.locker(s*3.4, LG, 26.9, .7, .6, .4, s*pi/2, 'grey'); voicepipes(B, s*3.2, LG, 32.0, s*.7, 2, 1.0)
    # the shut room with a prow for a face: a low row of windows round it, plated over, its head flared out to the deck above
    y1, h = LG+1.12, .58; f = mirror(RM); w = whole(RM[3:]); L_ = Line(w); bk = [RM[3], RM[2], RM[1], RM[0], (-RM[0][0], RM[0][1]), (-RM[1][0], RM[1][1]), (-RM[2][0], RM[2][1]), (-RM[3][0], RM[3][1])]
    B.wall(w, LG, y1, .05); framed(B, L_, y1, h, .56, visor=.15, wipe=2); yb = y1+h; rr = lambda k, y: [(x*k, y, 31+(z-31)*k) for x, z in w]; grid(B, [rr(1.0, yb), rr(1.0, LK+.1), rr(1.12, 30.7), rr(1.14, 30.95)], 'grey'); grid(B, [[(x*.985, y, 31+(z-31)*.985) for x, y, z in r] for r in (rr(1.0, yb), rr(1.0, LK+.1), rr(1.12, 30.7), rr(1.14, 30.95))], 'grey', flip=True); B.wall(bk[::-1], LG, YD-.1, .05); [B.tube(rr(k, y), .03, 5, 'grey') for k, y in ((1.004, yb+.03), (1.004, LK+.1), (1.145, 30.95))]; seamed(B, RM[3:], yb+.05, LK+.05, .85)
    B.prism(mirror([(x*1.13, 31+(z-31)*1.13) for x, z in RM[3:]]+[]), 30.88, 30.94, 'grey'); door_on(B, RM[:4], LG, (2.4,), .64, 1.55)
    g = [(1.0, 33.0), (1.0, 34.6)]; grating(B, -1.0, 1.0, 33.0, 34.7, 31.02, .2, 'x', 'dark', .04)
    # the lookouts' deck round its flanks and behind it
    A = P('Lookout_Deck'); A.crease = 32; out.append(A); o = rnd(KO, 1); deckp(A, o, LK, .1, .6); under(A, o, LK, .6, 29.8, .95, .42, ()); bulwark(A, o, LK, 1.0, closed=False); legs(A, LK, YD-.05)
    for s in (1, -1): [big_glasses(A, s*3.75, LK, z, s*a, .16) for z, a in ((28.3, 1.7), (29.5, 1.57), (30.7, 1.5), (31.8, 1.1))]; big_glasses(A, s*2.0, LK, 27.5, s*2.7, .16); A.locker(s*3.0, LK, 27.6, .7, .6, .4, pi, 'grey')
    ladderway(A, 1.3, 26.0, LG, 27.9 if False else 27.2, LK, .5) if False else A.rungs(1.2, LG+.1, LK+.1, 27.96, 'z-', .42, .33, .12); A.rungs(-1.2, LK+.1, YD+.1, 27.96, 'z-', .42, .33, .12)


# ---- the deck of her yards, the foretop --------------------------------------------------------------------------------------------------------------------------
YO = [(0, 26.0), (2.7, 26.0), (3.6, 26.6), (3.9, 27.9), (4.05, 29.0), (4.3, 30.2), (4.0, 31.7), (3.0, 33.7), (1.9, 34.8), (0, 34.95)]
TO = [(0, 24.6), (2.0, 24.6), (3.0, 25.2), (3.4, 26.6), (3.75, 29.0), (3.7, 31.6), (3.0, 33.7), (1.8, 34.9), (0, 35.05)]
IR = [(2.0, 27.6), (2.6, 28.1), (2.7, 29.0), (2.7, 31.8), (1.9, 33.6), (0, 33.8)]


def foretop(out):
    B = P('Yard_Deck'); B.crease = 32; out.append(B); o = rnd(YO, 1); deckp(B, o, YD, .1, .6); under(B, o, YD, .62, 30.4, 1.0, .44, ()); bulwark(B, [p for p in o if p[1] > 27.4], YD, 1.05, closed=False); lines_on(B, S_([p for p in o if p[1] < 27.6], 1), YD, every=.9); lines_on(B, S_([p for p in o if p[1] < 27.6], -1), YD, every=.9); legs(B, YD, FT_-.05, pole=False)
    B.prism(mirror(IR), YD, FT_-.6, 'grey', top=False, bottom=False); seamed(B, IR, YD+.05, FT_-.7, .95); ports_on(B, IR, YD+1.55, (1.5, 2.8, 4.0, 5.4, 6.3), .15); door_on(B, IR, YD, (2.1,), .6, 1.5, (1,)); rim(B, mirror(IR), YD+.06, .04)
    for s in (1, -1):
        for z, a in ((29.4, 1.57), (30.8, 1.45), (32.4, 1.0)): big_glasses(B, s*(3.45-.3*max(0, z-31)), YD, z, s*a, .16)
        # her signal yards, run out and aft: a walkway between pierced girders, its rail, its blocks and lamps
        a, b = Vector((s*3.5, YD+.05, 27.6)), Vector((s*9.9, YD+.2, 22.0)); d = b-a; l = d.length; d.normalize(); w_ = math.atan2(d.x, d.z); B.push(T(*a) @ RY(w_) @ RX(-math.asin(d.y)))
        for e in (-.3, .3): B.side([(0, -.24), (0, .1), (l, .05), (l, -.08)], .035, e, [[(l*t+.08*math.cos(q), -.05+.08*math.sin(q)) for q in [2*pi*j/10 for j in range(10)]] for t in (.08, .17, .26, .35, .44, .53, .62, .71)], mat='grey')
        grating(B, -.28, .28, .1, l-.05, .08, .2, 'x', 'dark', .03); [B.tube([(e, .08, l*t), (e, .93, l*t)], .018, 5, 'rail') for t in (.02, .18, .34, .5, .66, .82, .99) for e in (-.3, .3)]; [B.tube([(e, v, 0), (e, v, l)], .013, 4, 'rail') for e in (-.3, .3) for v in (.5, .93)]
        for t in (.3, .4, .5, .6, .7, .8, .92): B.lathe([(.035, 0), (.07, -.05), (.07, -.15), (0, -.2)], 0, -.2, l*t, 'y', 8, 'dark')
        B.lathe([(.09, 0), (.09, .2), (.16, .26), (.16, .5), (0, .56)], 0, .08, l*.6, 'y', 12, 'grey'); B.lathe([(.05, .08), (.03, 1.9), (0, 1.9)], 0, 0, l*.97, 'y', 8, 'grey'); B.pop(); B.rod((s*2.9, YD-2.0, 28.6), tuple(a.lerp(b, .5)-Vector((0, .2, 0))), .05, 8, 'grey')
    # the foretop: its bulwark leans out all round, drawn in below to the room
    A = P('Foretop'); A.crease = 30; out.append(A); o = rnd(TO, 2); y = FT_; deckp(A, [(x*.985, 30+(z-30)*.985) for x, z in o], y, .1, .6); m = mirror(o); r = lambda k, v: [(x*k, v, 30+(z-30)*k) for x, z in m]; yb = y+1.12; A.loft([r(.84, y-.62), r(.985, y-.1), r(1.03, yb), r(1.015, yb), r(.972, y-.03)], 'grey', caps=False); [A.tube(r(k, v), t, 6, 'grey', closed=True) for k, v, t in ((1.024, yb, .045), (.988, y-.1, .03), (.843, y-.62, .035), (1.01, y+.55, .018))]; M = Line(m+[m[0]])
    for i in range(32): t = M.L*(i+.5)/32; x, z = M.at(t); A.tube([(x*.988, y-.1, 30+(z-30)*.988), (x*1.033, yb-.03, 30+(z-30)*1.033)], .022, 5, 'grey'); k = [(x*.97, y, 30+(z-30)*.97), (x*1.0, y+.95, 30+(z-30)*1.0), (x*.87, y, 30+(z-30)*.87)]; A.add(k, [(0, 1, 2), (2, 1, 0)], 'grey')
    w = [p for p in o if p[1] > 30.5]; windscreen(A, [(x*1.03, 30+(z-30)*1.03) for x, z in whole(w)], yb, .15, .24, .8)
    for s in (1, -1):
        for x, z, a in ((3.15, 28.0, 1.6), (3.2, 29.3, 1.57), (3.15, 30.6, 1.5), (3.0, 31.9, 1.3), (2.4, 33.3, .8), (1.2, 34.3, .3), (2.5, 26.2, 2.2)): big_glasses(A, s*x, y, z, s*a, .18)
        voicepipes(A, s*.5, y, 34.4, 0, 2, 1.0); A.locker(s*2.2, y, 28.6, .7, .6, .4, s*pi/2, 'grey')
        # the spur ahead, a lantern on it
        A.beam((s*.45, y+.1, 34.8), (s*.25, y+.2, 36.6), .06, .16, 'grey'); A.rod((s*.4, y-.6, 34.4), (s*.25, y+.1, 36.4), .035, 6, 'grey')
    grating(A, -.35, .35, 35.1, 36.6, y+.24, .2, 'x', 'dark', .03); A.lathe([(.05, y+.2), (.05, y+.9), (.13, y+.95), (.13, y+1.2), (0, y+1.26)], 0, 0, 36.4, 'y', 12, 'grey')
    # her main director forward on it; abaft it the louvred trunk, her great rangefinder turning on its head
    z = 31.1; A.lathe([(1.62, y), (1.62, y+.08), (1.5, y+.14), (1.5, y+1.1), (1.62, y+1.18), (1.62, y+1.26), (0, y+1.26)], 0, 0, z, 'y', 52, 'grey'); [A.push(T(0, 0, z) @ RY(2*pi*k/10)) or (A.box(.05, .9, .06, 0, y+.62, 1.5, .01, 'grey'), A.pop()) for k in range(10)]; main_director(A, 0, y+1.22, z)
    z = 27.0; q = lambda hw, hl, v: [(x, v, z+w_) for x, w_ in ((hw, hl*.55), (hw*.7, hl), (-hw*.7, hl), (-hw, hl*.55), (-hw, -hl*.55), (-hw*.7, -hl), (hw*.7, -hl), (hw, -hl*.55))]; A.loft([q(1.5, 1.55, y), q(1.5, 1.55, y+.12), q(1.4, 1.45, y+.2), q(1.2, 1.2, y+2.35), q(1.32, 1.32, y+2.45), q(1.32, 1.32, y+2.6)], 'grey'); [A.tube(q(h, h+.04, v), .03, 5, 'grey', closed=True) for h, v in ((1.32, y+1.1), (1.24, y+1.9))]
    for s in (1, -1): A.push(T(s*1.36, y+.95, z) @ RY(s*pi/2) @ RX(-.09)); louvre(A, 1.0, .9); A.pop()
    A.push(T(0, 0, z-1.42) @ RY(pi) @ RX(-.1)); A.door(0, y+.15, .06, 'z+', .56, 1.35) if False else louvre(A, .9, .8) if False else None; A.pop(); A.rungs(0, y+.2, y+2.5, z-1.42, 'z-', .4, .33, .14)
    yr = y+2.6; A.lathe([(1.25, yr), (1.25, yr+.1), (1.08, yr+.16), (1.08, yr+1.55), (1.0, yr+1.68), (.5, yr+1.84), (0, yr+1.88)], 0, 0, z, 'y', 48, 'grey'); [A.ring(1.09, .02, 0, v, z, 'y', 48, 5, 'grey') for v in (yr+.22, yr+1.5)]; arm_rf(A, 0, yr+.85, z, 10.4, .34)
    for s in (1, -1): A.lathe([(.62, 0), (.5, .9), (.4, 1.7)], s*.8, yr+.85, z, 'x' if s > 0 else '-x', 28, 'grey'); A.push(T(s*.45, yr+.95, z+1.0) @ RY(s*.4)); A.box(.38, .36, .12, 0, 0, .0, .03, 'grey'); A.cube(.26, .2, .03, 0, 0, .07, 'glass'); A.box(.46, .04, .18, 0, .21, .05, .01, 'grey'); A.pop()
    A.push(T(0, yr+.75, z-1.06) @ RY(pi)); A.door(0, -.55, .02, 'z+', .5, 1.15); A.pop(); lines_on(A, [(.95*math.sin(a), z+.95*math.cos(a)) for a in [2*pi*i/18 for i in range(19)]], yr+1.62, h=.75, wires=2, every=.9); us.pole(A, (0, yr+1.8, z), (0, yr+6.0, z-.1), table([(38, .07), (44, .04)]), 10)


def tower(out):
    for f in (foot, block, compass, wings, gun_deck, upper_bridge, foretop): f(out)


KINDS, SEATS, SHEET, LAMPS, FIT = {}, [], {}, [], {}
VIEWS = {'all': ((-34, 28, 74), (0, 22, 30), 40), 'front': ((0, 24, 92), (0, 22, 30), 26), 'side': ((86, 22, 30), (0, 22, 30), 27), 'aft': ((34, 34, -12), (0, 22, 28), 42), 'close': ((16, 22, 56), (0, 20, 32), 44), 'top': ((14, 46, 50), (0, 34, 30), 40)}


def build():
    out = []; tower(out); return out, {}
