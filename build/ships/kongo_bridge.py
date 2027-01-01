"""Steel Currents: Naval Battles. The tower bridge of the Kongō as she wore it from her second rebuilding of 1937 to
the end. From below: the teak-topped deckhouse the whole stands on; the long house at its foot with her conning tower
rising out of its fore end; a plain block; her compass bridge, a broad faceted storey that overhangs it, windowed round
its face and cut open aft along either flank; its roof with the hooded night sights; the round-cornered platform and
the side tubs of her light guns; a slim trunk with a rounded prow and drums of glass bulged out round its fore end;
lookouts' walks hung round it; the operations storey over a shelf on knees; the top platform; and over all the round
head of her rangefinder and main director. Every level, outline and drum was drawn over two pictures of the class the
owner chose, each picture's camera worked out so that heights and places could be read off it in metres.
Metres: x to port, z ahead of her middle, y over her waterline. Outlines run up her port side, aft forward."""
import mutsu_bridge as mb
from mutsu_bridge import *
import fine as fn

SDK, HD, CTT, BF, CF, RF, G3B, G3, TR, WK, R2, UP, UR, TP, TL = 9.5, 13.0, 15.1, 15.5, 18.1, 20.5, 21.75, 22.3, 25.2, 25.35, 27.6, 28.8, 30.9, 31.0, 32.15
MID = 31.0
def scale(o, k, mid=MID): return [(x*k, mid+(z-mid)*k) for x, z in o]
def rim(B, o, y, r=.03, closed=True, mat='grey'): B.tube([(x*1.003, y, MID+(z-MID)*1.003) for x, z in o], r, 5, mat, closed=closed)
def seamed(B, o, y0, y1, every=1.3, laps=(), row=.3):
    """Butt straps and laps down a run of plating, both sides, their rivets."""
    for s in (1, -1):
        L_ = Line(S_(o, s)); n = max(1, round(L_.L/every))
        for i in range(1, n):
            with B.at(L_.frame(L_.L*i/n, 0, .008)): strap(B, .13, y1-y0-.1, 0, (y0+y1)/2, -.01, .018); [stud(B, e, y, .006, .012, .012) for y in run_(y0+.12, y1-.1, row) for e in (-.045, .045)]
        for y in laps: B.tube([(x, y, z) for x, z in outset(S_(o, s), .006)], .016, 4, 'grey')


# where her two raking after legs run
FD = 7.1
def leg_(y): t = (y-FD)/(TP-FD); return lerp(3.5, 2.2, t), lerp(24.9, 27.1, t)


def rake(B, y0, y1):
    for s in (1, -1):
        p = lambda y: (s*leg_(y)[0], y, leg_(y)[1]); B.tube([p(y0), p(y1)], .33, 18, 'grey')
        for y in run_(y0+.5, y1-.3, 1.5): B.tube([p(y-.06), p(y+.06)], .35, 18, 'grey')
        B.lathe([(.62, 0), (.62, .05), (.46, .12), (.36, .4)], p(y0)[0], y0, p(y0)[2], 'y', 20, 'grey'); B.tube([(p(y0)[0]+s*.38, y0, p(y0)[2]), (p(y1)[0]+s*.38, y1, p(y1)[2])], .035, 5, 'dark')


def slot(z0, z1, y0, y1, r=.42, n=6):
    """A long opening with round ends, as points (z, y)."""
    return [(z1-r+r*math.cos(a), y0+r+r*math.sin(a)) for a in [lerp(-pi/2, 0, i/n) for i in range(n+1)]]+[(z1-r+r*math.cos(a), y1-r+r*math.sin(a)) for a in [lerp(0, pi/2, i/n) for i in range(n+1)]]+[(z0+r+r*math.cos(a), y1-r+r*math.sin(a)) for a in [lerp(pi/2, pi, i/n) for i in range(n+1)]]+[(z0+r+r*math.cos(a), y0+r+r*math.sin(a)) for a in [lerp(pi, 1.5*pi, i/n) for i in range(n+1)]]


def tray(B, o, y, lip, bot, open_=None, every=.95):
    """A platform right across her: its deck, one tall plate round it from its underside to its lip, the flat plate under."""
    f = mirror(o); B.prism(f, bot, bot+.03, 'grey', top=False); B.prism(f, y-.03, y, 'deck', bottom=False); tread(B, f, y, .7); q = [p for p in o if not open_ or open_(*p)]
    screen(B, whole(q) if q[-1][0] < .01 or True else q, bot, lip, every, plates=True) if open_ else screen(B, f, bot, lip, every, closed=True, plates=True)


def wing(B, s, poly, path, y, lip, bot, every=.95, floor='deck'):
    """A platform hung off one flank: `path` is the run of its plate, `poly` all of it back to the wall."""
    q = S_(poly, s); B.prism(q, bot, bot+.03, 'grey', top=False); B.prism(q, y-.03, y, floor, bottom=False); tread(B, q, y, .62); screen(B, S_(path, s), bot, lip, every, plates=True)


def shell(B, o, y0, y1, laps=(), every=1.3, roof=None, floor=False, mat='grey'):
    """A storey: its wall, its seams, its roof with a rolled edge."""
    f = mirror(o); B.prism(f, y0, y1, mat, top=roof is not None, bottom=floor); seamed(B, o, y0+.05, y1-.05, every, laps)
    if roof: B.prism([(x*1.004, MID+(z-MID)*1.004) for x, z in f], y1-.05, y1+.004, roof)
    rim(B, f, y1-.02, .03)


def panes(B, x, y, z, R, a0, a1, h, n, vis=.1):
    """Glass round a drum: `n` panes from bearing a0 to a1 in one dark band, their bars, the brow over them."""
    p = lambda a, v, e=0.0: (x+(R+e)*math.sin(a), v, z+(R+e)*math.cos(a)); an = [lerp(a0, a1, i/(n*2)) for i in range(n*2+1)]; f = a1 < a0
    grid(B, [[p(a, y, .012) for a in an], [p(a, y+h, .012) for a in an]], 'glass', flip=f); [B.tube([p(a, v, .02) for a in an], .028, 5, 'grey') for v in (y, y+h)]
    for i in range(n+1): a = lerp(a0, a1, i/n); B.push(T(*p(a, y+h/2, .02)) @ RY(a)); B.cube(.065, h, .05, 0, 0, 0, 'grey'); B.pop()
    if vis: grid(B, [[p(a, y+h+.05, .0) for a in an], [p(a, y+h+.01, vis+.06) for a in an]], 'grey', flip=not f); grid(B, [[p(a, y+h+.04, .0) for a in an], [p(a, y+h, vis+.06) for a in an]], 'grey', flip=f)


# ---- the deckhouse under it all, the house at the tower's foot and her conning tower ---------------------------------------------------------------------
SH = [(5.9, 27.3), (6.6, 30.5), (9.4, 31.6), (9.4, 37.1), (8.7, 38.9), (6.9, 41.6), (4.95, 46.4)]
HO = [(5.25, 28.4), (5.25, 34.7), (4.2, 37.1), (3.0, 39.25)]
CT = [(2.3, 36.8), (2.55, 37.5), (2.65, 38.5), (2.45, 39.6), (1.75, 40.45), (.9, 40.8), (0, 40.85)]
DR = (6.35, 15.1, 28.15)                                                                # the side guns' directors on their posts


def foot(out):
    B = P('Bridge_House'); B.crease = 32; out.append(B)
    # the deckhouse the guns of her upper battery once stood in: scuttled walls, a teak deck, a rail round it
    f = mirror(SH); B.prism(f, FD-.12, SDK-.1, 'grey', top=False, bottom=False); B.prism(f, SDK-.1, SDK, 'wood', bottom=False); B.prism(f, SDK-.14, SDK-.1, 'grey', top=False); [B.tube([(x*1.002, y, z) for x, z in f], r, 5, 'grey', closed=True) for y, r in ((SDK-.04, .06), (FD+.18, .045))]
    for s in (1, -1):
        for a, b in zip(SH[1:], SH[2:]):
            L_ = Line(S_([a, b], s)); g = lambda t: t if s > 0 else L_.L-t; n = max(2, round(L_.L/1.5))
            for i in range(1, n): B.push(L_.frame(g(L_.L*i/n), 0, .006)); strap(B, .12, SDK-FD-.4, 0, (SDK+FD)/2, 0, .018); B.pop()
            for i in range(n): t = L_.L*(i+.5)/n; B.push(L_.frame(g(t), FD+1.4, .015)); (B.port(0, 0, 0, 'z+', .17) if not (a[1] == 37.1 and i == 0) else None); B.pop()
        L_ = Line(S_([SH[2], SH[3]], s)); g = lambda t: t if s > 0 else L_.L-t; B.push(L_.frame(g(.75), 0, .02)); B.rungs(0, FD+.3, SDK+.1, 0, 'z+', .44, .33, .12); B.pop(); B.push(L_.frame(g(4.3), FD+1.25, .1)); B.lathe([(.26, -.05), (.34, -.05), (.36, 0), (.34, .05), (.26, .05), (.26, -.05)], 0, 0, 0, 'z', 22, 'red'); B.pop()
        lines_on(B, S_([(x-.12, z) for x, z in SH[2:]], s), SDK, every=1.3); lines_on(B, S_([(9.28, 31.75), (6.7, 30.65), (6.1, 28.6)], s), SDK, every=1.2)
        B.push(T(s*7.9, 0, 31.05) @ RY(s*(pi-.4))); B.door(0, FD+.1, .03, 'z+', .7, 1.6); B.pop(); mushroom(B, s*7.6, SDK, 36.4, .32, .8); hatch(B, s*7.5, SDK, 33.4, .9, 1.2); us.paravane(B, s*7.9, SDK+.45, 39.0 if False else 35.0, s*.25) if False else None
        # the paravane that lies on it
        x, z = 7.3, 38.4; B.push(T(s*x, SDK+.55, z) @ RY(s*-.5)); B.lathe([(0, -1.9), (.16, -1.8), (.3, -1.3), (.33, 0), (.3, 1.1), (.14, 1.8), (0, 2.0)], 0, 0, 0, 'z', 20, 'grey'); B.cube(1.5, .05, .55, 0, 0, .1, 'grey'); B.cube(.05, .7, .4, 0, 0, -1.7, 'grey'); [B.box(.5, .4, .1, 0, -.35, q, .02, 'grey') for q in (-.8, .8)]; B.pop()
        # the long house: scuttles, a door, the butts of its plating
        L_ = Line(S_(HO, s)); g = lambda t: t if s > 0 else L_.L-t
        for t in (1.8, 3.45, 5.1): B.push(L_.frame(g(t), SDK+1.75, .015)); B.port(0, 0, 0, 'z+', .2); B.pop()
        for t in (8.0, 9.9): B.push(L_.frame(g(t), SDK+1.5, .015)); B.port(0, 0, 0, 'z+', .2); B.pop()
        B.push(L_.frame(g(6.65), SDK+.12, .01)); B.door(0, 0, 0, 'z+', .7, 1.6); B.pop()
    o = HO; B.prism(mirror(o), SDK-.05, HD-.08, 'grey', top=False, bottom=False); seamed(B, o, SDK+.15, HD-.4, 1.6); B.tube([(x*1.004, SDK+.1, z) for x, z in mirror(o)], .045, 5, 'grey', closed=True)
    # its deck runs out past the wall under one tall smooth screen, bellied out round the light guns
    e = [(5.55, 28.45), (5.55, 33.2)]+[(5.4+.62*math.sin(a)*1.0+.12, 34.25-1.05*math.cos(a)) for a in [lerp(.3, pi-.5, i/9) for i in range(10)]]+[(4.55, 36.9), (3.3, 39.2)]; B.prism(mirror(e), HD-.45, HD-.42, 'grey', top=False); B.prism(mirror(e), HD-.03, HD, 'deck', bottom=False); tread(B, mirror(e), HD, .7)
    for s in (1, -1):
        screen(B, S_(e, s), HD-.45, HD+.9, 1.0, plates=True); screen(B, S_([(3.3, 39.2), (2.55, 39.35)], s), HD-.45, HD+.9, .8, plates=False)
        big_glasses(B, s*4.6, HD, 32.2, s*1.5, .12); B.locker(s*3.9, HD, 30.9, 1.0, .7, .45, s*pi/2, 'grey'); B.locker(s*3.6, HD, 35.6, .9, .6, .42, s*(pi/2-.3), 'grey'); B.tube([(s*3.95, HD, 32.75), (s*3.8, CF-.05, 33.2)], .13, 14, 'grey'); [B.ring(.15, .02, s*lerp(3.95, 3.8, t), lerp(HD, CF, t), lerp(32.75, 33.2, t), 'y', 14, 5, 'grey') for t in (.05, .5, .95)]
    lines_on(B, [(-5.4, 28.5), (5.4, 28.5)], HD, every=1.1)
    # her conning tower: thick plate, rounded, its crown sloped a little down to its rim
    c = rnd(CT, 1); f = whole(c); r = lambda k, y: [(x*k, y, 37.4+(z-37.4)*k) for x, z in f]; B.loft([r(1.0, SDK-.05), r(1, CTT-.16), r(.985, CTT-.04), r(.95, CTT)], 'grey', caps=False); B.prism([(x*.95, 37.4+(z-37.4)*.95) for x, z in f], CTT-.02, CTT+.002, 'grey'); [B.tube(r(k, y), t, 6, 'grey') for y, k, t in ((SDK+.1, 1.004, .045), (CTT-.14, 1.004, .03), (HD-.4, 1.003, .02))]
    L_ = Line(whole(c)); m = L_.L/2
    for d in (-3.0, -1.55, 0, 1.55, 3.0): B.push(L_.frame(m+d, CTT-1.2, .0)); B.cube(.72, .15, .03, 0, 0, .012, 'black'); B.box(.86, .05, .12, 0, .13, .03, .012, 'grey'); [B.cube(.06, .2, .05, q*.4, 0, .02, 'grey') for q in (-1, 1)]; B.pop()
    for d in (-3.8, -2.25, -.78, .78, 2.25, 3.8): B.push(L_.frame(m+d, 0, .0)); strap(B, .13, CTT-SDK-.5, 0, (CTT+SDK)/2-.1, .0, .02); B.pop()
    # the side guns' directors: a shut drum on a tall post, a ladder up to it, a gallery across from the house
    x, y, z = DR
    for s in (1, -1):
        B.lathe([(.75, SDK), (.75, SDK+.08), (.5, SDK+.2), (.46, y-1.3), (.95, y-.95), (1.0, y-.9), (1.0, y-.1), (1.36, y), (1.38, y+.04)], s*x, 0, z, 'y', 44, 'grey'); B.lathe([(1.38, y), (1.38, y+1.0), (1.42, y+1.03), (1.42, y+1.1), (1.38, y+1.13), (1.38, y+2.2), (1.3, y+2.31), (0, y+2.38)], s*x, 0, z, 'y', 48, 'grey')
        [B.ring(.48, .03, s*x, v, z, 'y', 26, 5, 'grey') for v in (10.4, 11.5, 12.6)]; [B.ring(1.05, .025, s*x, v, z, 'y', 30, 5, 'rail') for v in (y-1.35, y-1.75, y-2.15)]; [B.tube([(s*x+1.05*math.sin(a), y-2.2, z+1.05*math.cos(a)), (s*x+1.02*math.sin(a), y-.5, z+1.02*math.cos(a))], .02, 5, 'rail') for a in [2*pi*k/8 for k in range(8)]]
        B.push(T(s*x, y+1.13, z) @ RY(s*1.2)); [B.box(.5, 1.05, .16, q, .85, 1.32, .02, 'grey') for q in (0.0,)]; B.cube(.36, .8, .02, 0, .88, 1.41, 'black'); B.cube(.26, .28, .1, 0, .7, 1.38, 'dark'); [B.box(.24, .7, .5, q*.62, 1.28, 1.0, .02, 'grey') for q in (-1, 1)]; [B.cube(.14, .4, .02, q*.62, 1.3, 1.26, 'glass') for q in (-1, 1)]; B.box(.95, .3, .75, 0, 1.3, -.45, .03, 'grey'); B.cube(.62, .05, .5, 0, 1.47, -.45, 'dark'); B.pop()
        B.lathe([(.1, 0), (.1, 1.1), (.14, 1.12), (.14, 1.35), (0, 1.36)], s*x, y+1.75, z-1.35, '-z', 14, 'grey'); B.lathe([(.08, 0), (.08, .9), (0, .92)], s*x, y+1.75, z+1.35, 'z', 14, 'grey')
        q = S_([(5.2, z-.3), (x-1.2, z-.3), (x-1.2, z+.9), (5.2, z+.9)], s); B.prism(q, y+.95, y+1.0, 'deck'); B.tube([(a, y+.98, b) for a, b in q], .04, 5, 'grey', closed=True); lines_on(B, S_([(5.1, z+.85), (x-1.15, z+.85)], s), y+1.0, every=.6)
        B.stairs((s*4.95, HD, z+2.9), (s*4.95, y+1.0, z+.9), .6); B.stairs((s*7.35, SDK, z+2.2), (s*6.9, y-1.2, z+.75), .55)
        # the glazed hut abaft it, its lean-to roof, on struts
        h = [(3.3, 24.9), (5.45, 24.9), (5.6, 25.2), (5.6, 27.3), (3.3, 27.3)]; q = S_(h, s); B.prism(q, HD+.95, HD+2.45, 'grey', top=False); B.loft([[(a, HD+2.45, b) for a, b in q], [(a*(.62 if abs(a) > 4 else 1.0), HD+3.0, lerp(26.1, b, .72)) for a, b in q]], 'grey'); L_ = Line(S_([(5.6, 25.1), (5.6, 27.3)], s)); framed(B, L_, HD+1.65, .5, .55, visor=.08, wipe=0); [B.tube([(s*a, HD+.95, b), (s*3.4, SDK+1.2, b+c)], .1, 10, 'grey') for a, b, c in ((5.2, 25.3, .4), (5.2, 27.0, .9))]
    rake(B, FD, CF-.05)
    B.push(T(0, SDK, 28.4) @ RY(pi)); B.door(0, .1, .01, 'z+', .72, 1.65); [B.port(q, 1.7, .01, 'z+', .16) for q in (-3.4, -1.8, 1.8, 3.4)]; B.pop()


# ---- the block, her compass bridge on it ------------------------------------------------------------------------------------------------------------------
BA = [(2.85, 28.7), (2.85, 34.4), (2.45, 36.75), (1.5, 37.6), (0, 37.6)]
BB = [(2.95, 28.6), (2.95, 33.8), (2.62, 36.5), (2.1, 38.05), (0, 38.05)]
def block(out):
    B = P('Lower_Bridge'); B.crease = 32; out.append(B); shell(B, BA, HD-.05, BF+.05, (), 1.5); shell(B, BB, BF, CF-.05, (), 1.5, floor=True); rim(B, mirror(BB), BF+.02, .03)
    for s in (1, -1):
        L_ = Line(S_(BB, s)); g = lambda t: t if s > 0 else L_.L-t
        for t, y in ((1.0, CF-.95), (4.2, CF-.95), (6.0, CF-.95)): B.push(L_.frame(g(t), y, .015)); B.port(0, 0, 0, 'z+', .19); B.pop()
        for t in (8.75, 9.4, 10.4, 11.1): B.push(L_.frame(g(t), CF-.95, .0)); B.cube(.52, .3, .03, 0, 0, .012, 'glass'); [B.cube(.05, .4, .06, q*.28, 0, .02, 'grey') for q in (-1, 1)]; [B.cube(.6, .05, .06, 0, q*.17, .02, 'grey') for q in (-1, 1)]; B.pop()
        L_ = Line(S_(BA, s)); g = lambda t: t if s > 0 else L_.L-t
        for t in (2.6, 4.9): B.push(L_.frame(g(t), HD+1.55, .015)); B.port(0, 0, 0, 'z+', .19); B.pop()
        B.push(L_.frame(g(.8), HD+.1, .01)); B.door(0, 0, 0, 'z+', .64, 1.55); B.pop()


CA = [(4.05, 29.3), (4.1, 32.6), (4.0, 35.75), (2.55, 38.3), (0, 38.3)]                    # its roof's edge
CB_ = [(4.1, 27.2), (4.1, 32.3), (3.85, 35.8), (2.4, 38.1), (0, 38.1)]                     # the floor under it, drawn in a little forward
SL = [(5.25, 27.3)]                                                                       # her searchlights on their tubs abaft its roof
WG = [(2.2, 23.9), (5.4, 23.9), (7.0, 25.6), (7.05, 28.9), (6.2, 29.6), (4.1, 29.6)]        # the open walk round abaft it


def compass(out):
    B = P('Compass_Bridge'); B.crease = 32; out.append(B); w0, w1 = 19.3, 19.92; B.prism(mirror(CB_), CF-.06, CF-.03, 'grey', top=False); B.prism(mirror(CB_), CF-.03, CF, 'deck', bottom=False); tread(B, mirror(CB_), CF, .7)
    k = lambda y: [(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for a, b in zip(CB_[1:], CA[1:]) for t in [(y-CF)/(RF-CF)]]
    ring = lambda y, e=0.0: [(x, y, z) for x, z in outset(whole(k(y)), e)]; bd = [CF-.06, w0-.02]; grid(B, [ring(y) for y in bd], 'grey'); grid(B, [ring(y) for y in (w1+.02, RF-.02)], 'grey'); grid(B, [ring(y, -.05) for y in bd], 'grey', flip=True); grid(B, [ring(y, -.05) for y in (w1+.02, RF-.02)], 'grey', flip=True)
    L_ = Line(whole(k((w0+w1)/2))); framed(B, L_, w0, w1-w0, .6, visor=.07, wipe=2, mull=.13); [B.tube(ring(y, .012), t, 5, 'grey') for y, t in ((CF-.04, .04), (w0-.05, .024), (w1+.05, .024), (CF+.65, .012))]; seamed(B, k(CF+.6), CF, w0-.1, 1.25); seamed(B, k(RF-.25), w1+.08, RF-.05, 1.25)
    for s in (1, -1):                                                                      # abaft it the flanks stand open over a breastwork, stanchions in the gap, a deep beam above
        screen(B, S_([(4.1, 27.2), (4.1, 32.3)], s), CF-.06, CF+.92, 1.0, plates=True); B.side([(29.3, 19.75), (29.3, RF), (32.4, RF), (32.4, 19.3), (32.1, 19.62), (31.8, 19.75)], .05, s*4.08, mat='grey'); [B.tube([(s*4.05, CF+.9, z), (s*4.05, 19.8, z)], .05, 8, 'grey') for z in (30.1, 31.2)]; B.tube([(s*4.1, 19.75, 29.3), (s*4.1, 19.75, 31.8), (s*4.1, 19.3, 32.35), (s*4.1, CF+.92, 32.32)], .03, 5, 'grey')
        B.wall(S_([(3.6, 32.5), (3.6, 29.1)], s)[::-1], CF, RF-.04, .06); B.push(T(s*3.64, CF, 30.8) @ RY(s*pi/2)); [B.port(q, 1.5, .02, 'z+', .16) for q in (-1.0, 1.0)]; B.pop(); B.beam((s*4.0, CF, 29.35), (s*4.0, RF, 29.35), .34, .2, 'grey'); big_glasses(B, s*3.4, CF, 28.4, s*1.7, .12); B.locker(s*3.5, CF, 31.7, .8, .6, .42, s*pi/2, 'grey')
        # the walk's brown deck, its rails, the canvas-lidded lockers and lamps along it
        q = S_(WG, s); B.prism(q, CF-.12, CF-.03, 'grey'); B.prism(q, CF-.03, CF+.002, 'deck', bottom=False); B.tube([(a, CF-.05, b) for a, b in q], .06, 6, 'grey', closed=True); lines_on(B, S_([(4.2, 29.5), (6.15, 29.5), (6.95, 28.85), (6.9, 25.65), (5.35, 24.0), (2.3, 24.0)], s), CF, every=1.0)
        B.lathe([(.42, 0), (.42, .9), (.34, 1.0), (0, 1.02)], s*6.3, CF, 28.9, 'y', 24, 'grey'); lamp110(B, s*6.35, CF+.1, 26.5, s*1.7, .1) if False else tb.lamp_sight(B, s*6.2, CF, 26.9, s*1.5); B.box(1.5, 1.0, .5, s*5.2, CF+.55, 24.4, .04, 'grey'); B.locker(s*6.3, CF, 25.6, 1.0, .7, .5, s*pi/2, 'grey')
        for z, x in ((29.2, 4.4), (27.4, 4.4), (25.4, 4.2)): knee(B, (s*3.0, z), (s*(6.7 if z < 29 else 6.0), z), CF-.12, .9, .05, True, .12)
        B.wall(S_([(2.9, 28.7), (2.9, 24.4)], s), CF, RF-.05, .05); B.push(T(s*2.93, CF, 26.6) @ RY(s*pi/2)); B.door(0, .08, .02, 'z+', .64, 1.6); B.port(-1.3, 1.5, .02, 'z+', .15); B.pop()
    B.wall([(2.9, 24.4), (-2.9, 24.4)], CF, RF-.05, .05); B.push(T(0, CF, 24.4) @ RY(pi)); B.door(0, .08, .02, 'z+', .7, 1.6); [B.port(q, 1.5, .02, 'z+', .15) for q in (-1.9, 1.9)]; B.pop()
    # the wind scoop that stands off the middle of its face
    B.box(1.9, RF-CF+.05, .5, 0, (CF+RF)/2-.05, 38.55, .04, 'grey'); [B.cube(1.7, .04, .52, 0, y, 38.56, 'grey') for y in (CF+.55, CF+1.25)]


SG = [(2.6, 29.6), (4.1, 29.6), (5.3, 29.0), (6.55, 28.35), (6.8, 27.2), (6.35, 26.1), (5.3, 25.6), (2.6, 25.6)]
def bridge_roof(out):
    B = P('Bridge_Roof'); B.crease = 32; out.append(B); f = mirror([(2.9, 24.3)]+CA); B.prism(f, RF-.06, RF-.002, 'grey', top=False); B.prism(f, RF-.004, RF, 'grey', bottom=False); tread(B, f, RF, .75); B.tube([(x, RF-.04, z) for x, z in mirror(CA)], .05, 6, 'grey', closed=True)
    for s in (1, -1):
        lines_on(B, S_([(4.0, 29.4), (4.0, 32.6), (3.9, 35.7), (2.5, 38.2)], s), RF, every=1.15)
        x, z = 2.05, 36.35; B.lathe([(.72, 0), (.72, .06), (.6, .12), (.6, .62), (.8, .74), (.86, .9), (.8, 1.25), (.62, 1.62), (.5, 1.72), (0, 1.74)], s*x, RF, z, 'y', 40, 'grey'); [B.lathe([(.2, .55), (.2, .82), (.27, .86), (.27, 1.05), (.18, 1.12), (0, 1.12)], s*x, RF+1.05, z, a, 18, 'grey') for a in ('z', '-z')]; [(pu(B, T(s*x, RF+1.0, z) @ RY(a)), B.cube(.03, .7, .03, 0, .1, .82, 'grey'), B.pop()) for a in [2*pi*i/10 for i in range(10)]]
        B.locker(s*3.6, RF, 33.6, .9, .6, .45, s*pi/2, 'grey'); B.lathe([(.12, 0), (.12, .7), (0, .74)], s*3.5, RF, 32.9, 'y', 14, 'red'); voicepipes(B, s*1.2, RF, 37.3, 0, 2, 1.0)
        # the searchlights' tubs abaft it
        wing(B, s, SG, SG[1:-1], RF+.02, RF+.72, RF-.35, .95); B.tube([(s*5.6, RF-.35, 27.3), (s*5.3, CF, 27.3)], .14, 14, 'grey'); knee(B, (s*2.9, 28.6), (s*5.9, 28.6), RF-.35, .6, .05, True, .12); knee(B, (s*2.9, 26.4), (s*5.9, 26.4), RF-.35, .6, .05, True, .12); B.lathe([(.5, 0), (.5, .06), (.36, .1), (.36, .16), (0, .16)], s*SL[0][0], RF+.02, SL[0][1], 'y', 28, 'grey')
    lines_on(B, [(-2.4, 38.2), (2.4, 38.2)], RF, every=1.2)


# ---- the light guns' platforms and her high-angle directors ------------------------------------------------------------------------------------------------
PF = [(2.6, 32.6), (3.7, 32.6), (3.72, 34.9), (3.6, 35.75), (3.05, 36.35), (2.1, 36.65), (0, 36.7)]
TB3 = [(2.5, 32.7), (3.45, 32.75), (4.2, 32.6), (4.95, 32.1), (5.45, 31.3), (5.45, 30.4), (5.0, 29.3), (4.7, 28.3), (2.5, 28.3)]
G25 = (2.35, 35.2); Q25 = (4.2, 30.9); HP = G3B-.05                                         # a twin 25 mm a side on each
HAD = (5.55, 27.4)
TK = [(2.45, 28.2), (2.55, 32.3), (2.35, 32.75), (1.75, 34.5), (.9, 34.95), (0, 35.0)]       # the trunk


def director_deck(out):
    B = P('Director_Deck'); B.crease = 32; out.append(B)
    tray(B, PF, G3, 23.25, G3-.12, lambda x, z: x > 3.6 or z > 33, 1.0); shell(B, TK, RF, UP, (RF+2.6, RF+5.0), 1.25)
    B.prism(mirror([(2.5, 32.6), (3.35, 32.6), (3.35, 34.8), (2.75, 35.9), (0, 36.1)]), RF, G3-.1, 'grey', top=False, bottom=False)                      # what it stands on
    for s in (1, -1):
        L_ = Line(S_([(3.35, 32.6), (3.35, 34.8)], s)); B.push(L_.frame(L_.L/2, RF+1.1, .015)); B.cube(.9, .22, .03, 0, 0, .0, 'dark'); [B.cube(.95, .04, .06, 0, q*.13, .01, 'grey') for q in (-1, 1)]; B.pop()
        wing(B, s, TB3, TB3[:-1], HP, 22.62, G3B-.25, 1.0); B.tube([(s*4.3, RF, 31.0), (s*4.3, G3B-.25, 31.0)], .16, 16, 'grey'); [B.lathe([(.32, 0), (.32, .05), (.2, .12)], s*4.3, RF, 31.0, 'y', 18, 'grey')]; knee(B, (s*2.5, 29.4), (s*4.8, 29.4), G3B-.25, .6, .05, True, .12); knee(B, (s*2.5, 31.9), (s*4.7, 31.9), G3B-.25, .6, .05, True, .12)
        x, z = Q25; B.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*x, HP-.02, z, 'y', 30, 'grey'); B.box(.9, .85, .5, s*3.0, HP+.43, 31.9, .04, 'grey'); B.box(.96, .05, .56, s*3.0, HP+.88, 31.9, .015, 'grey'); B.locker(s*2.95, HP, 29.6, .8, .6, .42, s*pi/2, 'grey')
        x, z = G25; B.lathe([(.8, 0), (.8, .05), (.72, .06), (0, .06)], s*x, G3-.02, z, 'y', 30, 'grey'); B.locker(s*3.2, G3, 33.4, .8, .6, .42, s*pi/2, 'grey'); [B.lathe([(.1, 0), (.1, .16), (.17, .2), (.17, .5), (.1, .56), (0, .57)], s*3.75, 22.75, 35.0, 'x' if s > 0 else '-x', 16, 'grey')]
        # the high-angle directors: a tall drum on a post, lapped twice, the rangefinder's arms out fore and aft of it
        x, z = HAD; r = 1.14; y = G3B+.7; B.lathe([(.55, RF+.02), (.55, RF+.1), (.34, RF+.2), (.32, y-.55), (.95, y-.12), (r-.03, y-.02), (r, y+.05), (r, y+.95), (r+.03, y+.98), (r+.03, y+1.16), (r, y+1.19), (r, y+2.3), (r*.97, y+2.38), (r*.9, y+2.42), (0, y+2.5)], s*x, 0, z, 'y', 46, 'grey')
        with B.at(T(s*x, y+1.75, z) @ RY(s*.12)):
            for q, e in ((1, 'z'), (-1, '-z')): B.lathe([(.38, .85), (.38, 1.25), (.24, 1.32), (.17, 1.36), (.17, 2.0), (.23, 2.03), (.23, 2.42), (.15, 2.46), (0, 2.46)], 0, 0, 0, e, 20, 'grey'); B.cube(.03, .24, .2, s*.25, 0, q*2.22, 'glass')
            B.box(.5, .95, .5, s*.72, .42, 0, .03, 'grey'); B.cube(.04, .5, .3, s*.98, .5, 0, 'black'); [B.box(.14, .5, .12, s*1.02, .1, q*.22, .02, 'grey') for q in (-1, 1)]; B.box(.66, .12, .5, s*.1, 1.02, 0, .03, 'grey')
        for q in (.6, 2.5): a = q*s; knee(B, (s*2.5, z+1.1*math.cos(q)), (s*(x-.9), z+1.0*math.cos(q)), y-.1, .7, .05, True, .1)
        q = S_([(2.4, 28.4), (3.6, 28.4), (4.5, 28.0), (4.5, 26.6), (3.2, 25.9), (2.4, 25.9)], s); B.prism(q, G3B-.1, G3B, 'deck'); B.tube([(a, G3B-.05, b) for a, b in q], .05, 5, 'grey', closed=True); lines_on(B, S_([(3.6, 28.3), (4.4, 27.9), (4.4, 26.7), (3.2, 26.0), (2.5, 26.0)], s), G3B, every=.8)
        L_ = Line(S_(TK, s)); g = lambda t: t if s > 0 else L_.L-t
        for t, y_ in ((2.6, 23.7), (1.6, 26.4)): B.push(L_.frame(g(t), y_, .015)); B.port(0, 0, 0, 'z+', .2); B.pop()
        B.push(L_.frame(g(1.1), 23.55, .05)); B.box(.62, .42, .12, 0, .55, 0, .03, 'grey'); B.pop(); B.push(L_.frame(g(1.0), RF+.1, .01)); B.door(0, 0, 0, 'z+', .62, 1.5); B.pop()
    rake(B, RF, TP-.05)


# ---- the walks and the drums of glass round the trunk ------------------------------------------------------------------------------------------------------
W4 = [(2.4, 32.45), (2.85, 32.35), (3.35, 32.1), (3.95, 31.5), (4.2, 30.8), (4.0, 30.3), (3.5, 29.95), (3.42, 29.4), (3.4, 27.4), (2.4, 27.4)]
W5 = [(2.45, 30.6), (2.8, 30.2), (3.05, 29.2), (3.55, 27.9), (3.95, 27.1), (3.98, 26.5), (3.7, 25.95), (3.1, 25.62), (2.4, 25.6), (1.0, 26.2), (1.0, 28.0)]


def fighting_block(out):
    B = P('Fighting_Block'); B.crease = 30; out.append(B)
    # her prow: a rounded face down the middle, windowed under its lid, its foot swept back into the trunk
    N = 14; pr_ = lambda R, zc, y, h=1.0: [(R*math.sin(a), y, zc+R*h*math.cos(a)) for a in [lerp(-pi/2, pi/2, i/N) for i in range(N+1)]]
    B.loft([pr_(.75, 34.35, 25.15, .7), pr_(1.2, 34.3, 26.3, .85), pr_(1.42, 34.1, 27.1), pr_(1.45, 34.08, 28.55)], 'grey', caps=False); B.prism([(x, z) for x, _, z in pr_(1.5, 34.08, 0)]+[(1.5, 33.6), (-1.5, 33.6)], 28.5, 28.6, 'grey'); panes(B, 0, 27.72, 34.08, 1.46, 1.5, -1.5, .5, 11); [B.tube([(x, y, z) for x, _, z in pr_(R, 34.08, 0)], .026, 5, 'grey') for R, y in ((1.46, 28.5), (1.455, 27.2))]
    [B.lathe([(.07, 0), (.07, .14), (.12, .16), (0, .2)], 0, y, 35.5-e, 'z', 12, 'grey') for y, e in ((28.3, 0), (27.35, 0), (26.25, .22))]
    for s in (1, -1):
        # a small drum, a large one abaft it
        for (x, z), R, y0, y1, wy, wh, a0, a1, n in (((1.55, 33.95), .78, 25.05, 27.42, 26.62, .45, -.5, 1.9, 5), ((2.12, 32.85), 1.12, 25.2, 28.72, 27.42, .62, -.25, 2.35, 8)):
            B.lathe([(R*.9, y0), (R, y0+.12), (R, y1-.03), (R+.03, y1), (R*.97, y1+.05), (0, y1+.06)], s*x, 0, z, 'y', 44, 'grey'); B.lathe([(0, 0), (R*.9, 0)][::-1], s*x, y0, z, 'y', 40, 'grey'); panes(B, s*x, wy, z, R, s*a0, s*a1, wh, n, .07); [B.ring(R+.004, .02, s*x, y, z, 'y', 44, 5, 'grey') for y in (y0+.14, wy-.35)]
        # the lookouts' walk with its round bay, its after end a round tub
        wing(B, s, W4, W4[:-1], WK, 26.22, WK-.12, .85); C = (3.3, 26.5); R = 1.12; B.lathe([(R*.7, WK-.5), (R, WK-.35), (R, WK-.3)], s*C[0], 0, C[1], 'y', 36, 'grey'); B.lathe([(R*.7, WK-.5), (0, WK-.5)], s*C[0], 0, C[1], 'y', 30, 'grey'); B.lathe([(R, WK-.3), (0, WK-.3)], s*C[0], 0, C[1], 'y', 30, 'deck'); screen(B, ring_of(s*C[0], C[1], R, 0, 2*pi, 32)[:-1], WK-.36, 26.02, .8, closed=True, plates=True)
        for x, z, a in ((3.35, 31.1, 1.2), (3.0, 29.0, 1.5), (3.3, 26.5, 1.9)): big_glasses(B, s*x, WK-(.3 if z < 27 else 0), z, s*a, .12)
        for z in (31.4, 29.3, 27.9): knee(B, (s*2.45, z), (s*(3.9 if z > 31 else 3.35), z), WK-.12, .5, .04, z > 31, .1)
        # the broader walk over it, swept out aft
        wing(B, s, W5, W5[:-2], R2, 28.45, R2-.2, .95); big_glasses(B, s*3.35, R2, 26.7, s*1.7, .12); big_glasses(B, s*2.6, R2, 26.3, s*2.6, .12); knee(B, (s*2.3, 27.2), (s*3.6, 27.2), R2-.2, .6, .05, True, .1); B.lathe([(.05, 0), (.05, .7), (.12, .74), (.12, .9), (0, .92)], s*3.6, R2, 27.9, 'y', 10, 'grey')
        L_ = Line(S_(TK, s)); g = lambda t: t if s > 0 else L_.L-t
        for t in (2.7,): B.push(L_.frame(g(t), 27.05, .015)); B.port(0, 0, 0, 'z+', .22); B.pop()
        B.rungs(s*1.6, WK, UP, 28.16, 'z-', .42, .33, .12)
    B.prism(mirror([(1.05, 26.2), (1.05, 28.1)]), R2-.03, R2, 'deck'); B.prism(mirror([(2.4, 26.6), (2.4, 28.3)]), WK-.1, WK, 'deck')


# ---- the operations storey, the top platform -----------------------------------------------------------------------------------------------------------------
OO = [(3.05, 28.4), (3.28, 31.65), (2.35, 34.55), (1.95, 34.85), (0, 34.95)]
OT = [(0, 26.3), (1.6, 26.35), (2.8, 26.5), (3.4, 26.9), (3.7, 27.6), (3.5, 29.9), (3.18, 32.2), (2.66, 33.6), (1.75, 35.05), (0, 35.1)]


def operations(out):
    B = P('Operations_Bridge'); B.crease = 30; out.append(B); w0, w1 = 30.05, 30.72; w = OO[1:]; F_ = whole(w); L_ = Line(F_); B.prism(mirror(OO), UP-.05, UP, 'grey'); B.prism(mirror(OO), UP, UP+.02, 'deck', bottom=False)
    B.wall(F_, UP-.05, w0, .05); B.wall(F_, w1, TP-.1, .05); framed(B, L_, w0, w1-w0, .58, visor=.08, wipe=2); seamed(B, w, UP, w0-.05, 1.1); [B.tube([(x, y, z) for x, z in outset(F_, .012)], .026, 5, 'grey') for y in (UP, w0-.05)]
    # the shelf out round its face under the windows, the wind thrown up over them, on three-cornered knees
    q = whole(OO[2:]); q = [(OO[1][0]*.93+OO[2][0]*.07, 31.95)][:0]+q; G = [[(x, 29.42, z) for x, z in outset(q, .02)], [(x, 29.55, z) for x, z in outset(q, .5)], [(x, 29.95, z) for x, z in outset(q, .56)]]; grid(B, G, 'grey'); grid(B, [[(x, y+.03, z) for x, y, z in r] for r in G], 'grey', flip=True); B.tube(G[2], .032, 6, 'grey'); K = Line(q)
    for i in range(9): B.push(K.frame(K.L*(i+.5)/9, 0, 0)); web(B, [(0, 29.45), (.45, 29.52), (0, 28.85)], .035); B.pop()
    for s in (1, -1):
        # abaft the windows a plain round-backed wall, a boxed-out shelf along its foot
        ba = [(3.28, 31.65), (3.35, 30.4), (3.3, 29.3), (3.0, 28.5), (2.3, 28.05), (1.2, 27.9), (0, 27.9)]; B.wall(S_(rnd(ba, 1), s)[::(-1 if s > 0 else 1)][::-1], UP, TP-.1, .05); seamed(B, ba[:4], UP+.05, TP-.15, 1.4) if s > 0 else None
        b = S_([(3.2, 28.75), (3.98, 28.75), (4.02, 31.35), (3.3, 31.7)], s); B.prism(b, UP-.02, UP+1.02, 'grey'); B.tube([(x, UP+1.03, z) for x, z in b], .04, 5, 'grey', closed=True)
        B.push(T(s*2.1, UP+.06, 27.96) @ RY(pi-s*.15)); B.door(0, 0, .03, 'z+', .6, 1.5); B.pop()
        # the triangular struts under it, over the large drums
        web_ = [(0, UP), (.95, UP), (0, UP-.2)]; B.push(T(s*2.75, 0, 33.3) @ RY(s*1.1)); web(B, [(.0, UP+.4), (.55, UP-.02), (.0, UP-.1)], .04); B.pop()
        B.prism(S_([(1.0, 26.0), (3.0, 26.4), (3.0, 28.4), (1.0, 28.0)], s), UP-.08, UP, 'deck'); lines_on(B, S_([(3.0, 28.3), (3.0, 26.45), (1.0, 26.05)], s), UP, every=.8)
    # the top platform: a deck, one deep plate round it, deeper across its face
    f = mirror(OT); B.prism(f, TP-.1, TP-.07, 'grey', top=False); B.prism(f, TP-.04, TP, 'deck', bottom=False); tread(B, f, TP, .7); screen(B, whole(OT[1:]), TP-.12, TL, 1.0, plates=True); screen(B, [(-1.6, 26.35), (1.6, 26.35)], TP-.12, TL, 1.0)
    q = whole([(2.55, 33.75), (1.72, 35.1), (0, 35.15)]); lo = outset(q, -.04); grid(B, [[(x, 30.62, z) for x, z in lo], [(x, 31.0, z) for x, z in outset(q, .06)], [(x, 31.45, z) for x, z in outset(q, .02)]], 'grey'); B.tube([(x, 30.62, z) for x, z in lo], .03, 5, 'grey')
    for s in (1, -1):
        for x, z, a in ((1.35, 34.6, .1), (2.3, 33.4, .7), (2.75, 32.0, 1.3), (2.95, 30.2, 1.5), (3.1, 28.4, 1.6), (2.7, 27.2, 2.3), (1.0, 26.8, 3.0)): big_glasses(B, s*x, TP, z, s*a, .14)
        voicepipes(B, s*.6, TP, 34.6, 0, 2, 1.0); B.lathe([(.05, 0), (.05, 1.7), (.16, 1.76), (.16, 1.9), (0, 1.94)], s*2.3, TP, 26.75, 'y', 12, 'grey'); B.lathe([(.13, 0), (.13, 2.0), (.2, 2.05), (0, 2.1)], s*1.75, TP, 26.8, 'y', 14, 'grey')
    # her three signal yards: open ladders of pipe, one dead aft, one out on either quarter
    y0, y1 = TP-.55, TP+.48
    for a, b, n in (((0, 26.3), (0, 21.1), 3), ((1.5, 26.6), (8.1, 21.2), 5), ((-1.5, 26.6), (-8.1, 21.2), 5)):
        p = lambda t, y: (lerp(a[0], b[0], t), y+.12*t, lerp(a[1], b[1], t)); B.tube([p(0, y0), p(1, y0)], .065, 9, 'grey'); B.tube([p(0, y1), p(1, y1)], .042, 8, 'grey')
        for i in range(n+1): t = lerp(.12, 1, i/n) if i else .05; B.tube([p(t, y0), p(t, y1)], .035, 7, 'grey')
        for t in (.3, .45, .6, .75, .9): B.lathe([(.03, 0), (.06, -.05), (.06, -.15), (0, -.2)], *(lambda q: (q[0], q[1]-.06, q[2]))(p(t, y0)), 'y', 8, 'dark')
        B.lathe([(.1, 0), (.1, .05), (.05, .1), (.05, .5), (.12, .54), (.12, .75), (0, .8)], *p(.42, y0), 'y', 12, 'grey') if a[0] else None; B.tube([p(.0, TP-.1), p(.42, y0)], .04, 6, 'grey')


# ---- her rangefinder and her main director --------------------------------------------------------------------------------------------------------------------
RZ_ = 30.4
def head(out):
    B = P('Rangefinder_Tower'); B.crease = 30; out.append(B); y1, y2, y3 = 34.15, 35.95, 36.72; R1, R2_ = 2.16, 2.2
    # the house of the rangefinder: a drum flattened across its face
    N = 48; fl = lambda R, k, y, fz=1.75: [(max(-1.45, min(1.45, R*k*math.sin(a))) if math.cos(a) > .72 else R*k*math.sin(a), y, RZ_+min(fz*k, R*k*math.cos(a)) if math.cos(a) > .72 else RZ_+R*k*math.cos(a)) for a in [2*pi*i/N for i in range(N)]]
    B.lathe([(2.0, TP), (2.0, TP+.12), (1.9, TP+.2), (1.9, TP+.4)], 0, 0, RZ_, 'y', 44, 'grey'); B.loft([fl(R1, .985, TP+.3), fl(R1, 1, TP+.36), fl(R1, 1, y1-.1), fl(R1, 1.06, y1-.02), fl(R1, 1.06, y1+.03)], 'grey', caps=False); B.prism([(x, z) for x, _, z in fl(R1, 1.06, 0)], y1+.01, y1+.032, 'grey'); [B.tube(fl(R1, 1.004, y), t, 5, 'grey', closed=True) for y, t in ((TP+.4, .03), (y1-.1, .025))]
    B.push(T(0, 33.1, RZ_+1.76)); [B.box(.62, .8, .06, q, 0, 0, .015, 'grey') for q in (-.95, .95)]; [B.cube(.48, .66, .02, q, 0, .035, 'glass') for q in (-.95, .95)]; B.cube(.05, 2.4, .03, 0, -.4, .0, 'grey'); B.pop()
    for k in range(14):
        a = 2*pi*(k+.5)/14
        if math.cos(a) < .7: B.push(T(0, 0, RZ_) @ RY(a)); strap(B, .1, y1-TP-.7, 0, (y1+TP)/2+.1, R1, .016); B.pop()
    # its two arms, hooded where they leave the drum, a round end to each
    for s in (1, -1):
        e = 'x' if s > 0 else '-x'; y, z = 33.05, 29.0; B.lathe([(.78, 1.0), (.78, 1.85), (.72, 1.95), (.55, 2.02), (.5, 2.1), (.5, 2.75), (.62, 2.8), (.62, 3.5), (.55, 3.56), (0, 3.56)], 0, y, z, e, 32, 'grey'); [B.ring(r, .02, s*q, y, z, 'x', 32, 5, 'grey') for r, q in ((.63, 2.95), (.63, 3.35), (.45, 3.57), (.25, 3.57))]
        B.box(.7, .5, .12, s*3.15, y, z+.62, .02, 'grey'); B.cube(.5, .32, .03, s*3.15, y, z+.69, 'glass'); B.box(.95, .5, 1.5, s*1.55, y+.62, z, .1, 'grey')
    # the director over it, broader a little, under a low domed lid; its sights boxed out fore, aft and on either beam
    B.lathe([(R1*.98, y1+.02), (R1*.98, y1+.12), (R2_, y1+.18), (R2_, y2-.1), (R2_+.07, y2-.04), (R2_+.07, y2+.02), (R2_*.98, y2+.06), (1.5, y2+.42), (.85, y2+.68), (.5, y3), (0, y3+.01)], 0, 0, RZ_, 'y', 64, 'grey'); [B.ring(R2_+.004, .02, 0, y, RZ_, 'y', 64, 5, 'grey') for y in (y1+.2, y1+.95)]
    for k in range(12): B.push(T(0, 0, RZ_) @ RY(2*pi*(k+.35)/12)); strap(B, .1, y2-y1-.4, 0, (y1+y2)/2, R2_, .016); B.pop()
    for a, w, h, d in ((0, 1.15, .82, .62), (pi, 1.15, .82, .5), (pi/2+.12, 1.5, .66, .12), (-pi/2-.12, 1.5, .66, .12)): B.push(T(0, y2-h/2+.05, RZ_) @ RY(a)); B.box(w, h, d*2, 0, 0, R2_, .03, 'grey'); (B.cube(w-.3, h-.36, .03, 0, .02, R2_+d+.01, 'glass') if d > .3 else [B.bolt(q, r, R2_+d+.01, .02, .02, 'z') for q in (-.65, 0, .65) for r in (-.24, .24)]); B.pop()
    ang = [2*pi*k/8 for k in range(8)]; rr = 1.9
    for a in ang: B.tube([(2.05*math.sin(a), y2, RZ_+2.05*math.cos(a)), (rr*math.sin(a), y2+1.12, RZ_+rr*math.cos(a))], .026, 6, 'rail')
    [B.tube([(rr*math.sin(a), y2+h, RZ_+rr*math.cos(a)) for a in ang], .022, 6, 'rail', closed=True) for h in (1.12,)]
    # the loop on its tripod, the bent whip beside it
    m = (.35, RZ_-1.75); B.tube([(m[0], y2, m[1]), (m[0], y2+3.3, m[1])], .035, 7, 'grey'); [B.tube([(m[0]+q, y2-.0, m[1]+r), (m[0], y2+1.7, m[1])], .022, 5, 'grey') for q, r in ((.45, .2), (-.45, .2), (0, -.4))]; [B.ring(.52, .022, m[0], y2+2.75, m[1], a, 24, 5, 'grey') for a in ('x', 'z')]
    B.tube([(-.6, y2, RZ_-2.0), (-.8, y2+1.9, RZ_-3.0), (-.8, y2+3.4, RZ_-2.8)], .035, 7, 'grey'); B.rod((-.8, y2+1.9, RZ_-3.0), (m[0], y2+1.9, m[1]), .012, 4, 'rail')


def tower(out):
    for f in (foot, block, compass, bridge_roof, director_deck, fighting_block, operations, head): f(out)


KINDS, SEATS, SHEET, LAMPS, FIT = {}, [], {}, [], {}
VIEWS = {'all': ((-30, 28, 74), (0, 23, 31), 40), 'front': ((0, 26, 92), (0, 24, 33), 24), 'side': ((92, 24, 31), (0, 24, 31), 26), 'aft': ((24, 30, -4), (0, 23, 29), 46), 'low': ((-14, 13, 60), (0, 22, 33), 50), 'cb': ((13, 21, 53), (0, 19.5, 35), 44), 'mid': ((-13, 28, 50), (0, 27, 32), 44), 'top': ((-11, 40, 47), (0, 35, 31), 46), 'flank': ((15, 22, 22), (2, 20.5, 29), 50), 'under': ((10, 21.5, 48), (0, 26, 32), 50)}


def build():
    out = []; tower(out); return out, {}
