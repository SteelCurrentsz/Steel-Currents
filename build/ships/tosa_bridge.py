"""Steel Currents: Naval Battles. The fore mast and bridge of the Tosa as she would have been finished in 1922: seven legs,
a thick one in the midst of six thin ones, with few platforms hung on them yet, so the legs show all the way up. From below:
the bent-fronted house at its foot; the round trunk of her conning tower; the closed bridge on it in two storeys, its face
bowed, a row of framed windows round either, the lower standing out under the upper; the walled wings behind it that swell out
into lobes for the signal lamps; the deck of the great searchlights; the lookouts' deck; the ring her rangefinder stands on;
the foretop in two storeys under its little shut sight. Off photographs of the Nagato and the Mutsu as they were new and off
pictures of models of the Kaga class; sizes are the game's own reading. Metres: x to port, z ahead of her middle, y over her
waterline. Outlines run up her port side, aft forward."""
import mutsu_bridge as mb
from mutsu_bridge import *
from amagi_bridge import seamed

D2, BH, LB, CB, RF, WG = 9.05, 12.5, 14.7, 17.2, 19.55, 17.1                              # the upper deck, the house's roof, her two bridges and their roof, the wings
SD, UD, LD, RG, FA, FB, FR = 20.4, 24.0, 27.3, 30.7, 34.0, 36.3, 38.2                    # searchlights, lookouts, the small lamps, the rangefinder's ring, the foretop's floors and roof
SH, TR = 23.4, 30.4                                                                     # the thick leg; the trunk
LEGS = [((2.3, 28.0), (1.05, 24.9)), ((4.6, 23.2), (1.85, 23.4)), ((3.2, 18.3), (1.1, 21.7))]
def leg(i, y): (a, b), (c, d) = LEGS[i]; t = (y-D2)/(FA-D2); return lerp(a, c, t), lerp(b, d, t)


def legs_(B, y0, y1, r=.43):
    for i in range(3):
        for s in (1, -1):
            p = lambda y: (s*leg(i, y)[0], y, leg(i, y)[1]); B.tube([p(y0), p(y1)], r, 22, 'grey')
            for y in run_(y0+.55, y1-.3, 1.55): B.tube([p(y-.07), p(y+.07)], r+.022, 22, 'grey')
            a, b = p(y0), p(y1); B.tube([(a[0]+s*(r+.03), a[1], a[2]), (b[0]+s*(r+.03), b[1], b[2])], .035, 6, 'dark')
    B.lathe([(.95, y0), (.95, y1)], 0, 0, SH, 'y', 40, 'grey'); [B.ring(.965, .024, 0, y, SH, 'y', 40, 5, 'grey') for y in run_(y0+.3, y1-.25, 1.3)]
    for a, rr in ((2.1, .05), (2.35, .03), (-2.1, .07), (.6, .05)): x, z = 1.03*math.sin(a), SH+1.03*math.cos(a); B.tube([(x, y0, z), (x, y1, z)], rr, 7, 'dark' if rr < .05 else 'grey')


def platform(B, o, y, mid=SH, k=.42, drop=.42, ring=(.7,), rail=True):
    f = rnd(o, 1); mb.deckp(B, f, y, .09, .6); mb.under(B, f, y, k, mid, 1.0, drop, ring)
    if rail: q = mirror(f); lines_on(B, q+[q[0]], y, every=.95); return q


# ---- the house, the trunk ----------------------------------------------------------------------------------------------------------------------------------------
HO = [(3.0, 16.6), (4.9, 16.9), (5.5, 18.0), (5.6, 23.4), (5.2, 26.8), (4.0, 29.4), (2.6, 30.6)]
AH = [(4.75, 17.4), (7.3, 17.4), (8.6, 18.4), (8.6, 20.6), (7.6, 21.8), (5.6, 22.2)]           # the wing her fore pair of 8 cm guns stand on
AAG = (7.0, 11.35, 19.4)


def foot(out):
    B = P('Bridge_House'); B.crease = 32; out.append(B); o = rnd(HO, 1); f = mirror(o); y0 = D2-.05; B.prism(f, y0, BH-.05, 'grey', top=False, bottom=False); q = [(x*1.02, z) for x, z in f]; B.prism(q, BH-.1, BH-.002, 'grey', top=False); B.prism(q, BH-.002, BH, 'deck', bottom=False); tread(B, q, BH, .64); seamed(B, o, y0+.1, BH-.15, 1.3)
    [B.tube([(x*k, y, z) for x, z in f], r, 5, 'grey', closed=True) for y, r, k in ((y0+.12, .045, 1.003), (10.75, .022, 1.002), (BH-.05, .05, 1.02))]; lines_on(B, S_([(x*1.0, z) for x, z in o if z > 18], 1), BH, every=1.1); lines_on(B, S_([(x*1.0, z) for x, z in o if z > 18], -1), BH, every=1.1); L0 = Line(o)
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for y, ts in ((10.2, run_(3.4, L_.L-.8, 1.5)), (11.7, run_(2.4, L_.L-.8, 1.5))): [(B.push(L_.frame(g(t), y, .02)), B.port(0, 0, 0, 'z+', .17), B.pop()) for t in ts]
        for t in (4.1, 9.9): B.push(L_.frame(g(t), y0+.18, .01)); B.door(0, 0, 0, 'z+', .72, 1.65); B.pop()
        B.push(L_.frame(g(7.2), 11.7, .03)); louvre(B, .8, .7); B.pop(); B.push(L_.frame(g(2.2), 0, 0)); B.rungs(0, y0+.2, BH, .02, 'z+', .42, .33, .13); B.pop(); steam(B, [tuple(L_.frame(g(6.4), y, .12) @ Vector((0, 0, 0))) for y in (y0, BH-.2)], .07, .1, 1.3)
        # the wing for the high-angle gun: a plate on holed knees and two posts
        x, v, z = AAG; w = S_(rnd(AH, 1), s); B.prism(w, v-.1, v-.002, 'grey', top=False); B.prism(w, v-.002, v, 'deck', bottom=False); tread(B, w, v, .62); lines_on(B, w[1:-1], v, every=1.0); B.lathe([(1.0, 0), (1.0, .05), (.9, .06), (0, .06)], s*x, v-.02, z, 'y', 32, 'grey')
        for zz in (18.0, 19.4, 20.9): knee(B, (s*5.5, zz), (s*8.4, zz), v-.1, .9, .045, True, .1)
        for xx, zz in ((8.1, 18.4), (8.1, 20.4)): B.beam((s*xx, D2-.05, zz), (s*xx, v-.1, zz), .13, .13, 'grey')
        B.locker(s*5.95, v, 18.2, .9, .8, .45, s*pi/2, 'grey'); B.locker(s*5.95, v, 21.2, .9, .8, .45, s*pi/2, 'grey'); mushroom(B, s*4.3, BH, 19.6, .32, .85); hosereel(B, s*3.4, BH, 28.4, s*.8, .36, .6); voicepipes(B, s*2.2, BH, 26.2, s*.3, 2, 1.1)
    B.push(T(0, 0, 16.6) @ RY(pi)); [B.port(x, 11.4, .01, 'z+', .16) for x in (-1.9, -.7, .7, 1.9)]; B.door(0, y0+.18, 0, 'z+', .72, 1.65); B.pop()
    # the trunk of the conning tower: its armour in two courses, the slits, the ladder up its face
    r = 2.45; B.lathe([(r+.12, y0), (r+.12, y0+.2), (r, y0+.3), (r, LB-1.0), (r+.5, LB-.12)], 0, 0, TR, 'y', 60, 'grey'); [B.ring(r+.012, .03, 0, y, TR, 'y', 60, 5, 'grey') for y in (10.8, 12.4, 13.5)]
    for a in (0, .5, 1.0, -.5, -1.0): B.push(T(0, 12.95, TR) @ RY(a)); B.box(.8, .32, .12, 0, 0, r, .03, 'grey'); B.cube(.58, .12, .03, 0, 0, r+.06, 'black'); B.pop()
    for a in (.28, .8, 1.35, -.28, -.8, -1.35): B.push(T(0, 0, TR) @ RY(a)); strap(B, .12, 3.0, 0, 11.0, r-.01, .022); B.port(0, 10.0, r+.01, 'z+', .16); B.pop()
    B.rungs(1.0, y0+.4, LB-1.0, TR+2.24, 'z+', .42, .33, .13)
    # the chart house on the roof between the legs
    c = [(1.6, 19.0), (1.95, 19.4), (1.95, 21.4), (1.6, 21.8)]; h = mirror(c); B.prism(h, BH, BH+2.25, 'grey', bottom=False); lit(B, c[1], c[2], BH+1.5, 1.0); [B.tube([(x*1.005, y, z) for x, z in h], .026, 5, 'grey', closed=True) for y in (BH+.08, BH+2.22)]; B.push(T(0, 0, 19.0) @ RY(pi)); B.door(0, BH+.08, 0, 'z+', .66, 1.6); B.pop(); legs_(B, D2, WG-.05)


# ---- the two closed bridges ----------------------------------------------------------------------------------------------------------------------------------------------
LO = [(3.5, 25.9), (4.15, 26.6), (4.15, 30.8), (3.7, 32.1), (2.5, 33.2), (1.2, 33.7), (0, 33.85)]
UP = [(3.2, 25.9), (3.75, 26.5), (3.75, 30.4), (3.3, 31.6), (2.3, 32.5), (1.1, 32.95), (0, 33.05)]


def bridges(out):
    """Lower and upper: steel to the sill, teak-framed panes all round the face, a brow over them; the lower's foot drawn in on ribs to the trunk, the upper's roof pitched to its middle with a lip."""
    B = P('Closed_Bridge'); B.crease = 30; out.append(B)
    for o, y, a, wh, y1, th in ((LO, LB, 1.05, .66, CB-.12, .05), (UP, CB, 1.08, .78, RF-.16, .05)):
        f = whole(o); L_ = Line(f); B.wall(f, y-.02, y+a, th); B.wall(f, y+a+wh, y1, th); framed(B, L_, y+a, wh, .62, visor=.16 if o is UP else 0, wipe=2 if o is UP else 4); seamed(B, o, y+.03, y+a-.06, .95); seamed(B, o, y+a+wh+.03, y1-.02, 1.2) if y1-(y+a+wh) > .35 else None
        [B.tube([(x, v, z) for x, z in outset(f, .02)], r, 5, 'grey') for v, r in ((y+.05, .04), (y+a-.03, .028), (y+a+wh+.04, .03), (y1, .035))]; B.prism(mirror([o[0]]+o[1:]), y-.05, y, 'deck'); B.box(2*o[0][0]-.06, y1-y-.02, .08, 0, (y+y1)/2, o[0][1]+.05, 0, 'grey')
        for s in (1, -1): B.push(T(s*(o[0][0]-.7), 0, o[0][1]) @ RY(pi)); B.door(0, y+.08, .0, 'z+', .68, 1.6); B.pop()
    m = 29.6; r = lambda o, k, y: [(x*k, y, m+(z-m)*k) for x, z in whole(o)]; B.loft([r(LO, .64, LB-1.15), r(LO, .68, LB-1.0), r(LO, 1.0, LB-.08), r(LO, 1.0, LB)], 'grey', caps=False)
    q = Line(whole(LO))
    for t in run_(.5, q.L-.3, .92): x, z = q.at(t); B.tube([(x*.685, LB-.98, m+(z-m)*.685), (x*.998, LB-.1, m+(z-m)*.998)], .028, 5, 'grey')
    # the step between them, a narrow deck with its rail and glasses; the roof
    B.prism(mirror(LO), CB-.13, CB-.03, 'grey'); lines_on(B, whole([p for p in LO if p[1] > 26]), CB-.03, every=.9)
    R_ = [(x*1.05, z+.12 if z > 26 else z-.1) for x, z in UP]; f = mirror(R_); B.prism(f, RF-.18, RF-.08, 'grey'); c = lambda k, y: [(x*k, y, 29.2+(z-29.2)*k) for x, z in f]; B.loft([c(1.0, RF-.08), c(.55, RF+.12), c(.02, RF+.2)], 'grey', caps=False); B.tube(c(1.0, RF-.12), .05, 6, 'grey', closed=True); [B.tube([c(1.0, RF-.07)[i], c(.55, RF+.13)[i], c(.03, RF+.21)[i]], .02, 4, 'grey') for i in range(len(f))]
    for s in (1, -1):
        for x, z, a in ((1.0, 32.3, .1), (2.3, 31.6, .6), (3.0, 30.2, 1.2)): big_glasses(B, s*x, CB, z, s*a, .1)
        voicepipes(B, s*.5, CB, 32.3, 0, 2, 1.0); stand_box(B, s*2.4, CB, 28.6, s*.3, 1); voicepipes(B, s*1.4, LB, 32.6, 0, 2, 1.0); mushroom(B, s*1.7, RF+.05, 27.4, .22, .6); lamp60(B, s*2.2, RF+.02, 30.4, s*.7); sight95(B, s*2.5, RF, 27.0, s*1.4)
    tb.compass_stand_(B, 0, CB, 31.4); rf15(B, 0, RF+.16, 29.6, 0)


# ---- the walled wings, the decks up the legs -------------------------------------------------------------------------------------------------------------------------
WO = [(0, 17.4), (2.4, 17.4), (3.5, 17.8), (4.4, 18.8), (5.5, 19.2), (6.1, 20.2), (6.0, 21.4), (5.2, 22.2), (5.0, 23.4), (5.1, 24.8), (4.6, 25.9), (3.6, 26.1)]
SO = [(0, 18.6), (2.5, 18.6), (4.6, 20.2), (5.3, 21.6), (5.3, 25.4), (4.4, 27.2), (2.6, 28.6), (0, 28.6)]
UO = [(0, 19.4), (2.3, 19.4), (4.0, 20.6), (4.5, 21.8), (4.5, 24.8), (3.8, 26.4), (2.2, 27.6), (0, 27.6)]
LA = [(0, 20.2), (1.6, 20.2), (2.8, 21.0), (3.5, 22.6), (3.5, 24.2), (2.8, 25.8), (1.6, 26.6), (0, 26.6)]
RO = [(4.9*math.sin(a), 23.4-4.9*math.cos(a)) for a in [pi*i/14 for i in range(15)]]
LAMP = [(4.15, SD, 25.0), (4.1, SD, 21.4)]


def wings(out):
    B = P('Bridge_Wings'); B.crease = 32; out.append(B); o = rnd(WO, 2); mb.deckp(B, o, WG, .1, .62); mb.under(B, o, WG, .5, 22.4, 1.05, .5, (.8,)); q = whole(o); w = Line(q); mb.bulwark(B, o, WG, 1.12, closed=False)
    for s in (1, -1):                                                                        # the lobes' plating is fluted between its stiffeners
        L_ = Line(S_([p for p in o if 18.9 < p[1] < 22.2 and p[0] > 4.4], s))
        for t in run_(.12, L_.L-.05, .3): p = L_.at(t); B.tube([(p[0], WG-.1, p[1]), (p[0], WG+1.1, p[1])], .024, 5, 'grey')
        lamp60(B, s*5.1, WG, 20.3, s*1.5); big_glasses(B, s*4.3, WG, 24.2, s*1.5, .12); big_glasses(B, s*3.4, WG, 18.7, s*2.6, .12); B.locker(s*1.6, WG, 18.0, 1.0, .75, .42, pi, 'grey'); voicepipes(B, s*4.4, WG, 25.2, s*1.1, 2, 1.0); stand_box(B, s*2.6, WG, 25.2, s*.3, 1)
        B.push(T(s*1.9, WG+.8, 20.4)); B.box(1.5, 1.3, .46, 0, 0, 0, .02, 'grey'); [B.box(.2, .22, .05, -.6+.24*i, -.44+.29*j, -.23, 0, 'black') for i in range(6) for j in range(4)]; B.pop()
    ladderway(B, 1.75, 26.0, BH, 24.0, WG, .56); legs_(B, WG, SD-.05)


def decks_(out):
    B = P('Searchlight_Deck'); B.crease = 34; out.append(B); platform(B, SO, SD, k=.44, drop=.5)
    for s in (1, -1):
        for x, y, z in LAMP: B.lathe([(.78, 0), (.78, .1), (.6, .18), (.6, .5), (.74, .58), (.74, .66), (0, .66)], s*x, y, z, 'y', 34, 'grey'); [web(pu(B, T(s*x, y, z) @ RY(2*pi*k/6)) and B, [(.58, .1), (.95, 0), (.58, .5)], .03) or B.pop() for k in range(0)]
        tb.lamp_sight(B, s*1.5, SD, 27.8, s*.2); B.locker(s*1.5, SD, 19.2, .9, .7, .42, pi, 'grey'); voicepipes(B, s*2.8, SD, 26.9, s*.6, 2, 1.0)
    ladderway(B, -1.7, 20.8, WG, 22.6 if False else 19.4, SD, .5) if False else B.rungs(1.35, WG+.1, SD+.1, 20.2, 'z-', .42, .33, .1); legs_(B, SD, UD-.05)
    A = P('Lookout_Deck'); A.crease = 34; out.append(A); platform(A, UO, UD, k=.4, drop=.42)
    for s in (1, -1):
        for x, z, a in ((3.9, 24.6, 1.4), (3.9, 22.4, 1.7), (3.0, 26.4, .8), (1.0, 27.0, .2), (2.6, 20.3, 2.6)): big_glasses(A, s*x, UD, z, s*a, .14)
        stand_box(A, s*2.0, UD, 25.8, s*.2, 1); A.locker(s*1.2, UD, 20.1, .8, .7, .42, pi, 'grey')
    A.rungs(-1.2, SD+.1, UD+.1, 20.0, 'z-', .42, .33, .1); legs_(A, UD, LD-.05)
    C = P('Small_Lamp_Deck'); C.crease = 34; out.append(C); platform(C, LA, LD, k=.36, drop=.36, ring=())
    for s in (1, -1): lamp60(C, s*2.7, LD, 24.8, s*.9); big_glasses(C, s*2.9, LD, 22.6, s*1.7, .14)
    C.rungs(1.0, UD+.1, LD+.1, 20.6, 'z-', .42, .33, .1); legs_(C, LD, RG-.05)


def top(out):
    B = P('Rangefinder_Ring'); B.crease = 34; out.append(B); o = [(0, RO[0][1])]+RO[1:-1]+[(0, RO[-1][1])]; mb.deckp(B, o, RG, .12, .62); mb.under(B, o, RG, .3, 23.4, .95, .46, (.62,)); q = mirror(o); n = 66
    for a in [2*pi*i/n for i in range(n)]: B.push(T(4.93*math.sin(a), RG-.2, 23.4+4.93*math.cos(a)) @ RY(a)); B.lathe([(0, -.03), (.23, -.03), (.23, .03), (0, .03)], ax='z', seg=14, mat='grey'); B.pop()                         # the scallops under its edge
    lines_on(B, [(x*.98, 23.4+(z-23.4)*.98) for x, z in q]+[(q[0][0]*.98, 23.4+(q[0][1]-23.4)*.98)], RG, every=1.0); [B.ring(r, .04, 0, RG+.05, 23.4, 'y', 72, 5, 'dark') for r in (3.7, 4.4)]
    z = 27.4; B.lathe([(.95, 0), (.95, .1), (.62, .2), (.55, .75), (.75, .85), (.75, .95), (0, .95)], 0, RG, z, 'y', 32, 'grey'); B.box(1.5, .95, 1.1, 0, RG+1.35, z, .08, 'grey'); arm_rf(B, 0, RG+1.4, z, 6.6, .24); [B.cube(.24, .16, .03, x, RG+1.5, z+.57, 'glass') for x in (-.42, .42)]; legs_(B, RG, FA-.05, .38)
    for s in (1, -1): big_glasses(B, s*3.9, RG, 22.4, s*1.7, .14); big_glasses(B, s*3.0, RG, 20.4, s*2.5, .14); B.locker(s*2.3, RG, 26.8, .7, .7, .4, s*.5, 'grey')
    # the foretop: eight-sided and bowed at its fore end, open over a windowed storey
    A = P('Foretop'); A.crease = 30; out.append(A); t_ = [(2.3, 20.2), (3.3, 21.2), (3.5, 22.6), (3.5, 25.0), (2.9, 26.5), (1.6, 27.5), (0, 27.75)]; f = whole(t_); m = 23.8; r = lambda k, y: [(x*k, y, m+(z-m)*k) for x, z in f]
    A.loft([r(.74, FA-1.05), r(.78, FA-.95), r(1.0, FA-.08), r(1.0, FA)], 'grey', caps=False); g = Line(f); [A.tube([(x*.785, FA-.93, m+(z-m)*.785), (x*.998, FA-.1, m+(z-m)*.998)], .026, 5, 'grey') for x, z in [g.at(t) for t in run_(.5, g.L-.3, .9)]]; mb.deckp(A, [(0, 20.2)]+t_, FA, .08, .6)
    A.wall(f, FA-.01, FA+.95, .05); A.wall(f, FA+1.6, FB-.06, .05); framed(A, g, FA+.95, .65, .66, visor=.14, wipe=4); seamed(A, t_, FA+.03, FA+.9, .95); A.box(4.5, FB-FA-.1, .08, 0, (FA+FB)/2, 20.24, 0, 'grey'); A.push(T(0, 0, 20.2) @ RY(pi)); A.door(1.2, FA+.08, 0, 'z+', .62, 1.55); [A.port(x, FA+1.4, 0, 'z+', .15) for x in (-.4, -1.3)]; A.pop()
    e = [(0, 20.0), (2.4, 20.0)]+[(x*1.04, z+(.12 if z > 24 else 0)) for x, z in t_[1:]]; mb.deckp(A, e, FB, .1, .6); k = whole([(x*.94, m+(z-m)*.94) for x, z in t_]); screen(A, k, FB-.05, FB+1.1, .8, plates=True); windscreen(A, whole([(x*.94, m+(z-m)*.94) for x, z in t_ if z > 24]), FB+1.1, .15, .24, .8); [A.tube([(x, y, z) for x, z in outset(f, .02)], .03, 5, 'grey') for y in (FA+.05, FA+.92, FA+1.64)]
    for s in (1, -1):
        for x, z, a in ((2.9, 24.6, 1.3), (2.3, 26.0, .8), (.9, 26.8, .2), (2.7, 22.0, 1.8)): big_glasses(A, s*x, FB, z, s*a, .14)
        voicepipes(A, s*1.6, FB, 26.4, s*.3, 2, 1.0)
    A.lathe([(1.2, FB), (1.2, FB+1.5), (1.45, FB+1.65), (1.45, FB+1.75), (0, FB+1.8)], 0, 0, 22.8, 'y', 40, 'grey'); [(pu(A, T(0, FB+1.05, 22.8) @ RY(a)), A.port(0, 0, 1.2, 'z+', .14), A.pop()) for a in (.5, 1.3, 2.2, -.5, -1.3, -2.2)]; A.push(T(0, 0, 22.8) @ RY(pi)); A.door(0, FB+.06, 1.18, 'z+', .54, 1.35); A.pop()
    arm_rf(A, 0, FB+2.4, 22.8, 3.6, .17); A.lathe([(.7, FB+1.78), (.7, FB+2.75), (.5, FB+2.95), (0, FB+3.0)], 0, 0, 22.8, 'y', 32, 'grey'); [A.cube(.2, .14, .03, x, FB+2.45, 23.5, 'glass') for x in (-.25, .25)]; A.tube([(0, FB+2.95, 22.3), (0, FB+6.4, 22.1)], .05, 7, 'grey'); A.rungs(0, LD+.2, FA-.9, 20.9, 'z-', .4, .33, .1)
    for s in (1, -1):                                                                       # the signal yard, stepped on the ring's after side
        a, b = Vector((s*.6, RG-1.5, 21.4)), Vector((s*8.2, RG-1.1, 20.6)); A.tube([tuple(a), tuple(a.lerp(b, .5)), tuple(b)], .13, 12, 'grey'); A.rod((s*1.2, RG-3.6, 21.6), tuple(a.lerp(b, .55)), .05, 7, 'grey'); [A.lathe([(.03, 0), (.065, -.05), (.065, -.14), (0, -.19)], *tuple(a.lerp(b, t)-Vector((0, .12, 0))), 'y', 8, 'dark') for t in (.3, .44, .58, .72, .86, .97)]; A.tube([tuple(a.lerp(b, t)-Vector((0, .75, 0))) for t in (.25, .6, .98)], .014, 4, 'rail'); [A.rod(tuple(a.lerp(b, t)), tuple(a.lerp(b, t)-Vector((0, .75, 0))), .01, 3, 'rail') for t in (.25, .43, .61, .8, .98)]


def tower(out):
    for f in (foot, bridges, wings, decks_, top): f(out)


KINDS, SEATS, SHEET, LAMPS, FIT = {}, [], {}, [], {}
VIEWS = {'all': ((-30, 28, 70), (0, 23, 25), 42), 'front': ((0, 26, 86), (0, 23, 25), 28), 'side': ((84, 23, 25), (0, 23, 25), 28), 'aft': ((26, 32, -8), (0, 23, 23), 46), 'close': ((14, 20, 52), (0, 17, 29), 44), 'top': ((-13, 40, 44), (0, 33, 23.5), 46), 'mid': ((-16, 24, 42), (0, 21, 24), 48), 'flank': ((18, 21, 8), (2, 17, 22), 50)}


def build():
    out = []; tower(out); return out, {}
