"""Steel Currents: Naval Battles. The tower bridge of the Kongō as she wore it from her second rebuilding of 1937 to
the end. From below: the long house at its foot with her conning tower rising out of its fore end; the flat-sided
block over it; her compass bridge, a broad faceted storey of slab plate that overhangs the block, windowed round its
face and cut open aft along either flank by one long round-ended slot; its roof with the hooded night sights and the
signal lamps; the wide platform of her high-angle directors; the great fighting block whose foot is drawn in like an
upturned pyramid, a wedge down the middle of its face and a drum bulged out of either cheek, tubs for the lookouts
hung round its after end; the operations storey glazed over a shelf on knees; the top platform, its bulwark leaning
out; and over all her ten-metre rangefinder and her main director in one stepped house. The make-up is off
photographs of her of 1936 to 1944 and off pictures of detailed models of the class; its sizes are the game's own
reading of them. Metres: x to port, z ahead of her middle, y over her waterline. Outlines run up her port side, aft forward."""
import mutsu_bridge as mb
from mutsu_bridge import *
import fine as fn

FK, HD, FL, CF, RF, HP, BK, PB2, OP, TP = 7.05, 12.3, 16.3, 18.5, 21.35, 23.9, 27.0, 29.75, 30.4, 33.3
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
def leg_(y): t = (y-HD)/(TP-HD); return lerp(4.7, 2.5, t), lerp(24.6, 27.5, t)


def rake(B, y0, y1):
    for s in (1, -1):
        p = lambda y: (s*leg_(y)[0], y, leg_(y)[1]); B.tube([p(y0), p(y1)], .33, 18, 'grey')
        for y in run_(y0+.5, y1-.3, 1.5): B.tube([p(y-.06), p(y+.06)], .35, 18, 'grey')
        B.lathe([(.62, 0), (.62, .05), (.46, .12), (.36, .4)], p(y0)[0], y0, p(y0)[2], 'y', 20, 'grey'); B.tube([(p(y0)[0]+s*.38, y0, p(y0)[2]), (p(y1)[0]+s*.38, y1, p(y1)[2])], .035, 5, 'dark')


# ---- the house at its foot and her conning tower -------------------------------------------------------------------------------------------------
HO = [(4.1, 24.0), (5.2, 24.7), (5.8, 26.6), (6.0, 29.4), (5.8, 32.6), (5.2, 35.8), (4.7, 37.6), (3.05, 38.2)]
CT = [(3.05, 35.6), (3.05, 38.4), (2.75, 39.3), (2.0, 39.85), (0, 40.0)]
CTT = 16.2
DR = (6.35, 15.0, 27.9)                                                                  # the side guns' directors on their posts


def foot(out):
    B = P('Bridge_House'); B.crease = 32; out.append(B); o = [HO[0]]+rnd(HO, 1)[1:-1]+[HO[-1]]; f = whole(o); y0 = FK-.12
    B.prism(mirror(o), y0, HD-.08, 'grey', top=False, bottom=False); deckp(B, o, HD, .1, .66); [B.tube([(x*1.003, y, MID+(z-MID)*1.003) for x, z in mirror(o)], r, 5, 'grey', closed=True) for y, r in ((y0+.16, .05), (9.6, .022), (HD-.1, .03))]
    seamed(B, o, y0+.2, HD-.1, 1.45); L0 = Line(o)
    # its bulwark: high forward where it runs into the tower, stepped down aft, a wind plate along its lip
    q = [p for p in o if p[1] > 25.4]
    for s in (1, -1): screen(B, S_(q, s), HD-.1, HD+1.15, .85, plates=True); w = S_([p for p in q if p[1] > 33], s); windscreen(B, w, HD+1.15, .14, .22, .8); lines_on(B, S_([(3.9, 24.1), (5.0, 24.75), (5.45, 25.4)], s), HD, every=.9)
    lines_on(B, [(-3.9, 24.1), (3.9, 24.1)], HD, every=1.0)
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for t, y in [(t, 9.0) for t in run_(2.2, L_.L-1.2, 1.45)]+[(t, 11.0) for t in run_(1.5, L_.L-1.0, 1.45)]:
            if abs(t-7.3) > .8 or y > 10: B.push(L_.frame(g(t), y, .02)); B.port(0, 0, 0, 'z+', .16); B.pop()
        for t in (7.3, 12.6): B.push(L_.frame(g(t), y0+.2, .01)); B.door(0, 0, 0, 'z+', .72, 1.65); B.pop()
        for t in (4.6, 10.2): B.push(L_.frame(g(t), 8.0, .02)); louvre(B, .8, .7); B.pop()
        steam(B, [tuple(L_.frame(g(1.0), y, .12) @ Vector((0, 0, 0))) for y in (y0, HD-.2)], .07, .1, 1.3); B.push(L_.frame(g(3.4), 0, .0)); B.rungs(0, y0+.4, HD+.05, .02, 'z+', .42, .33, .13); B.pop(); hosereel(B, *(lambda p: (p.x, y0, p.z))(L_.frame(g(8.9), 0, .5) @ Vector((0, 0, 0))), s*pi/2, .38, .6)
        for z in (30.4, 32.2): big_glasses(B, s*5.15, HD+.02, z, s*1.5, .12)
        B.locker(s*4.5, HD, 25.6, 1.1, .8, .5, s*pi/2, 'grey'); B.locker(s*4.95, HD, 33.6, .9, .7, .45, s*(pi/2-.2), 'grey'); stand_box(B, s*3.9, HD, 31.4, s*pi/2, 1); mushroom(B, s*4.6, HD, 29.0, .3, .8)
        # her side guns' directors: a glazed drum on a tall post, a tub round its foot, brackets to the block
        x, y, z = DR; B.lathe([(.62, HD), (.62, HD+.06), (.45, HD+.16), (.42, y-1.0), (.62, y-.6), (1.5, y-.14), (1.72, y-.1), (1.72, y), (0, y)], s*x, 0, z, 'y', 40, 'grey') if x < 5.6 else B.lathe([(.7, FK-.05), (.7, FK+.06), (.48, FK+.2), (.44, y-1.1), (.7, y-.62), (1.55, y-.14), (1.78, y-.1), (1.78, y), (0, y)], s*x, 0, z, 'y', 44, 'grey')
        [B.ring(.47, .03, s*x, v, z, 'y', 24, 5, 'grey') for v in (8.6, 10.4, 12.4)]; lines_on(B, [(s*(x+1.68*math.sin(a)), z+1.68*math.cos(a)) for a in [lerp(.5, 2*pi-1.9, i/16) if s > 0 else -lerp(.5, 2*pi-1.9, i/16) for i in range(17)]], y, h=.95, wires=2, every=1.0); ha_director(B, s*x, y+.02, z, s*1.2)
        for dz in (-.9, .9): knee(B, (s*3.42, z+dz*1.2), (s*(x-1.35), z+dz), y-.12, .7, .05, True, .1)
        B.prism(S_([(3.4, z-.45), (x-1.5, z-.45), (x-1.5, z+.45), (3.4, z+.45)], s), y-.07, y, 'grey')
    # her conning tower: thick plate rounded at the corners, a ledge under its slits, the slits' brows, its crown
    c = rnd(CT, 1); f = whole(c); r = lambda k, y: [(x*k, y, 37.4+(z-37.4)*k) for x, z in f]; B.loft([r(1.02, y0), r(1.02, y0+.3), r(1, y0+.36), r(1, CTT-.28), r(.93, CTT)], 'grey', caps=False); B.prism([(x*.93, 37.4+(z-37.4)*.93) for x, z in f], CTT-.02, CTT, 'grey')
    for y, k, t in ((HD+1.9, 1.02, .05), (CTT-.3, 1.004, .035), (CTT, .934, .03), (9.6, 1.004, .02)): B.tube(r(k, y), t, 6, 'grey')
    for s in (1, -1):
        L_ = Line(S_(c, s)); g = lambda t: t if s > 0 else L_.L-t
        for t in (.8, 1.9, 2.9, 3.75, 4.6, 5.45): B.push(L_.frame(g(t), HD+2.75, .0)); B.box(.62, .34, .14, 0, 0, .03, .04, 'grey'); B.cube(.44, .1, .03, 0, 0, .105, 'black'); B.box(.72, .05, .2, 0, .21, .08, .015, 'grey'); B.pop()
        for t in (1.35, 2.4, 3.35, 4.2, 5.05): B.push(L_.frame(g(t), 0, .0)); strap(B, .13, CTT-y0-.9, 0, (CTT+y0)/2, .0, .022); B.pop()
        for t, y in ((3.0, 9.0), (4.6, 9.0), (3.0, 11.0)): B.push(L_.frame(g(t), y, .02)); B.port(0, 0, 0, 'z+', .16); B.pop()
        B.lathe([(.2, 0), (.2, .3), (.28, .36), (.28, .66), (.2, .74), (0, .76)], s*1.6, CTT, 38.2, 'y', 18, 'grey'); B.cube(.2, .14, .03, s*1.6, CTT+.52, 38.48, 'glass')
    B.push(T(0, 0, 40.0)); B.rungs(.0, FK+.4, CTT-.35, .02, 'z+', .42, .33, .13); B.pop(); B.lathe([(.7, CTT), (.7, CTT+.12), (.58, CTT+.2), (.58, CTT+.62), (.42, CTT+.74), (0, CTT+.76)], 0, 0, 38.6, 'y', 30, 'grey'); arm_rf(B, 0, CTT+.72, 38.6, 3.6, .16)


# ---- the block over it, the signal deck behind ------------------------------------------------------------------------------------------------------
BO = [(2.5, 26.0), (3.2, 26.6), (3.4, 27.8), (3.4, 36.2), (2.95, 37.0), (0, 37.15)]
FO_ = [(0, 21.6), (3.0, 21.6), (4.6, 22.2), (5.3, 23.6), (5.3, 25.4), (4.4, 26.9), (3.35, 27.4)]
CB_ = [(3.72, 27.4), (3.72, 36.5), (2.7, 38.45), (0, 38.6)]                             # her compass bridge


def block(out):
    B = P('Lower_Bridge'); B.crease = 32; out.append(B); o = [BO[0]]+rnd(BO, 1)[1:]; f = mirror(o); B.prism(f, HD-.02, CF-.6, 'grey', bottom=False); seamed(B, o, HD+.05, CF-.65, 1.35, (15.1,)); rim(B, f, HD+.06, .045); rim(B, f, CF-1.0, .03)
    # its head flares out to carry the storey over it, a plate knee every frame along the overhang
    cb = CB_; e = Line(whole(cb)); i_ = Line(whole(o)); N = 40; rows = []
    B.prism(mirror([(3.42, 27.3), (3.42, 36.3), (2.9, 37.05), (0, 37.2)]), CF-.62, CF-.08, 'grey', top=False, bottom=False); pl = [(3.42+.52, 27.1)]+[(3.94, 36.55), (2.84, 38.68), (0, 38.85)]; B.prism(mirror(pl), CF-.1, CF-.02, 'grey'); rim(B, mirror(pl), CF-.06, .05)
    for s in (1, -1):
        for z in run_(27.8, 36.2, .92): B.push(T(s*3.41, 0, z) @ RY(s*pi/2)); B.side([(0, CF-.1), (.48, CF-.1), (.48, CF-.2), (0, CF-.85)], .04, 0, mat='grey'); B.pop()
        for x in (.45, 1.35, 2.25): B.side([(37.1, CF-.1), (38.55, CF-.1), (38.55, CF-.2), (37.1, CF-1.15)], .045, s*x, [[(37.5+.13*math.cos(a), CF-.42+.13*math.sin(a)) for a in [2*pi*j/12 for j in range(12)]]], mat='grey')
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for y, ts in ((13.75, run_(2.4, 11.2, 1.3)), (16.35, run_(2.0, 13.4, 1.3))): [(B.push(L_.frame(g(t), y, .02)), B.port(0, 0, 0, 'z+', .16), B.pop()) for t in ts]
        for t in (4.1, 9.4): B.push(L_.frame(g(t), HD+.08, .01)); B.door(0, 0, 0, 'z+', .7, 1.62); B.pop()
        for t, y in ((6.6, 13.1), (2.4, 15.2)): B.push(L_.frame(g(t), y, .02)); louvre(B, .7, .6); B.pop()
        [B.tube([tuple(L_.frame(g(t), y, .05) @ Vector((0, 0, 0))) for t in run_(1.4, 12.6, .9)], .022, 5, 'dark') for y in (14.55, 14.66)]; B.push(L_.frame(g(7.8), 0, 0)); B.rungs(0, HD+.3, CF-.7, .02, 'z+', .42, .33, .13); B.pop()
    B.push(T(0, 0, 26.0) @ RY(pi)); [B.port(x, 13.75, .02, 'z+', .16) for x in (-1.6, 1.6)]; B.door(0, HD+.08, 0, 'z+', .72, 1.62); B.pop()
    # the signal deck across its after end, on her raking legs: the flag lockers, the lamps on its rail, the ladders up and down
    o = rnd(FO_, 1); deckp(B, o, FL); under(B, o, FL, .5, 26.0, 1.2); rake(B, HD, FL-.05); lines_on(B, whole(o)[1:-1], FL, every=.95); rake(B, FL, RF-.06)
    for s in (1, -1):
        B.push(T(s*3.0, FL+.8, 21.95)); B.box(1.7, 1.25, .46, 0, 0, 0, .02, 'grey'); [B.box(.2, .22, .05, -.7+.235*i, -.44+.29*j, .23, 0, 'black') for i in range(7) for j in range(4)]; B.box(1.8, .05, .56, 0, .66, 0, .015, 'grey'); B.pop()
        big_glasses(B, s*4.75, FL, 25.0, s*1.7, .1); stand_box(B, s*2.0, FL, 25.6, pi, 1); B.push(T(s*4.9, FL, 23.4)); B.lathe([(.16, 0), (.16, .04), (.06, .08), (.06, 1.0)], ax='y', seg=12, mat='grey'); B.lathe([(0, -.14), (.17, -.1), (.17, .14), (0, .15)], 0, 1.2, 0, 'x' if s > 0 else '-x', 18, 'grey'); B.lathe([(.145, .152), (0, .155)], 0, 1.2, 0, 'x' if s > 0 else '-x', 18, 'glass'); B.pop()
        voicepipes(B, s*1.0, FL, 25.75, pi, 3, 1.1); B.locker(s*1.2, FL, 22.1, .9, .7, .42, 0, 'grey')
    ladderway(B, 1.6, 24.4, HD, 22.5, FL, .58) if False else ladderway(B, 0.0, 24.6, HD, 22.6, FL, .6); ladderway(B, -1.6, 23.2, FL, 26.6, RF, .58)


# ---- her compass bridge ----------------------------------------------------------------------------------------------------------------------------
def slot(z0, z1, y0, y1, r=.42, n=6):
    """A long opening with round ends, as points (z, y)."""
    return [(z1-r+r*math.cos(a), y0+r+r*math.sin(a)) for a in [lerp(-pi/2, 0, i/n) for i in range(n+1)]]+[(z1-r+r*math.cos(a), y1-r+r*math.sin(a)) for a in [lerp(0, pi/2, i/n) for i in range(n+1)]]+[(z0+r+r*math.cos(a), y1-r+r*math.sin(a)) for a in [lerp(pi/2, pi, i/n) for i in range(n+1)]]+[(z0+r+r*math.cos(a), y0+r+r*math.sin(a)) for a in [lerp(pi, 1.5*pi, i/n) for i in range(n+1)]]


def compass(out):
    B = P('Compass_Bridge'); B.crease = 32; out.append(B); zj = 32.6; y1, h = CF+1.3, .66; top = RF-.09
    B.prism(mirror([(3.7, 27.3)]+CB_[1:]), CF-.03, CF, 'deck', bottom=False); tread(B, mirror(CB_), CF, .7)
    w = [(3.72, zj)]+CB_[1:]; f = whole(w); L_ = Line(f)
    B.wall(f, CF-.02, y1, .05); B.wall(f, y1+h, top, .05); framed(B, L_, y1, h, .66, visor=.18, wipe=2); plated(B, outset(f, .015), CF+.02, y1-.06, 1.0); B.tube([(x, y1-.03, z) for x, z in outset(f, .02)], .03, 5, 'grey'); B.tube([(x, y1+h+.05, z) for x, z in outset(f, .02)], .026, 5, 'grey'); seamed(B, w, y1+h+.08, top, 1.0)
    S0 = slot(28.15, 31.9, CF+1.15, CF+2.3)
    for s in (1, -1):
        B.side([(27.4, CF-.02), (zj, CF-.02), (zj, top), (27.4, top)], .05, s*3.695, [S0], mat='grey'); B.tube([(s*3.73, y, z) for z, y in S0], .035, 5, 'grey', closed=True)
        for z in (28.6, 29.8, 31.0): B.push(T(s*3.72, 0, z) @ RY(s*pi/2)); strap(B, .13, 1.0, 0, CF+.56, .0, .02); [stud(B, e, y, .02, .012, .012) for y in run_(CF+.14, CF+1.0, .22) for e in (-.045, .045)]; B.pop()
        for z in (29.3, 30.7): B.tube([(s*3.66, CF+1.15, z), (s*3.66, CF+2.3, z)], .035, 7, 'grey')                       # the posts that stand in the slot
        big_glasses(B, s*3.0, CF, 28.9, s*1.55, .12); big_glasses(B, s*3.0, CF, 31.1, s*1.45, .12); tb.lamp_sight(B, s*2.9, CF, 30.0, s*1.5); voicepipes(B, s*1.0, CF, 37.9, 0, 3, 1.0); stand_box(B, s*2.2, CF, 36.4, s*.5, 1); big_glasses(B, s*1.9, CF, 37.3, s*.35, .1)
        B.tube([(s*3.72, CF, 27.4), (s*3.72, top, 27.4)], .05, 6, 'grey')
    # what shuts it behind: the chart house, its doors on to the open wings
    q = [(2.25, 27.2), (2.4, 27.5), (2.4, 32.4)]; B.prism(mirror(q), CF, top, 'grey', top=False, bottom=False); B.add([(3.7, CF, zj), (2.4, CF, zj-.2), (2.4, top, zj-.2), (3.7, top, zj)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); B.add([(-3.7, CF, zj), (-2.4, CF, zj-.2), (-2.4, top, zj-.2), (-3.7, top, zj)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    for s in (1, -1):
        B.push(T(s*3.05, CF+.06, zj-.13) @ RY(pi)); B.door(0, 0, 0, 'z+', .68, 1.6); B.pop(); lit(B, q[1], q[2], CF+1.5, 1.35, sg=(s,)); doors(B, q[1], q[2], CF+.08, (.24,), .66, 1.6, sides=(s,)) if s > 0 else None
    B.add([(2.4, CF, zj-.2), (-2.4, CF, zj-.2), (-2.4, top, zj-.2), (2.4, top, zj-.2)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    tb.compass_stand_(B, 0, CF, 36.6); [B.box(1.5, .9, .8, x, CF+.45, 34.0, .04, 'wood') for x in (-1.6, 1.6)]


OR = [(0, 25.0), (3.4, 25.0), (5.3, 25.5), (6.05, 26.7), (6.05, 28.9), (4.9, 30.8), (3.95, 32.3), (3.95, 36.62), (2.86, 38.72), (0, 38.88)]
C1_ = [(2.2, 27.2), (2.8, 27.7), (2.95, 28.6), (2.95, 33.4), (2.5, 34.6), (0, 34.8)]
SL = [(5.25, 27.9)]                                                                    # her signal lamps on its wings


def bridge_roof(out):
    B = P('Bridge_Roof'); B.crease = 32; out.append(B); o = OR[:1]+rnd(OR[1:7], 1)+OR[7:]; deckp(B, o, RF, .1, .66); under(B, [q for q in o if q[1] < 32.4], RF, .56, 29.5, 1.05); a = [q for q in o if q[1] < 31.9]
    for s in (1, -1): lines_on(B, S_(a, s), RF, every=.95); lines_on(B, S_([(3.9, 32.4), (3.9, 36.55), (2.8, 38.62), (.05, 38.78)], s), RF, every=1.05)
    c = C1_[:1]+rnd(C1_, 1)[1:]; B.prism(mirror(c), RF, BK-1.7, 'grey', bottom=False); seamed(B, c, RF+.05, HP-.15, 1.3); rim(B, mirror(c), RF+.06, .045); rake(B, RF, HP-.05)
    for s in (1, -1):
        hooded(B, s*2.85, RF, 36.6, s*.5); x, z = SL[0]; B.lathe([(.62, 0), (.62, .08), (.5, .14), (.5, .55), (.62, .6), (.62, .68), (0, .68)], s*x, RF, z, 'y', 30, 'grey')
        tb.lamp_sight(B, s*4.9, RF, 29.8, s*1.3); big_glasses(B, s*4.6, RF, 25.7, s*2.4, .1); B.push(T(s*2.96, 0, 30.6) @ RY(s*pi/2)); B.door(0, RF+.08, 0, 'z+', .66, 1.6); [B.port(x, RF+1.55, .01, 'z+', .15) for x in (-1.6, 1.4)]; jbox(B, -.8, RF+1.2, .02, 0, .26, .34, .7); B.pop(); B.locker(s*3.5, RF, 31.6, .8, .7, .42, s*pi/2, 'grey'); voicepipes(B, s*1.2, RF, 35.4, 0, 2, 1.1); stand_box(B, s*3.45, RF, 34.0, s*pi/2, 1)
    for x in (-.9, .9): B.push(T(x, RF+1.45, 34.82)); B.port(0, 0, 0, 'z+', .16); B.pop()
    mushroom(B, 0, RF, 37.4, .34, .8); ladderway(B, 1.7, 24.6 if False else 25.5, RF, 27.0, HP, .56) if False else B.rungs(1.5, RF+.1, HP+.1, 27.2, 'z-', .42, .33, .12)


# ---- the platform of her high-angle directors --------------------------------------------------------------------------------------------------------
OH = [(0, 24.6), (3.0, 24.6), (4.8, 25.0), (6.2, 26.0), (6.65, 27.4), (6.3, 28.9), (5.75, 30.1), (5.8, 32.4), (5.2, 34.2), (3.9, 36.2), (3.0, 37.2), (1.7, 37.55), (0, 37.6)]
HAD = (5.05, 27.4)
Q25 = (4.45, 31.95)                                                                    # a twin 25 mm a side on it


def director_deck(out):
    B = P('Director_Deck'); B.crease = 32; out.append(B); o = rnd(OH, 2); deckp(B, o, HP); under(B, o, HP, .46, 30.4, 1.05, .6); c = [q for q in o if q[1] > 29.4]; bulwark(B, c, HP, 1.15, closed=False, deflect=33.4); rake(B, HP, BK-.05)
    for s in (1, -1):
        lines_on(B, S_([q for q in o if q[1] < 29.5], s), HP, every=.95); x, z = HAD; B.lathe([(1.6, 0), (1.6, .06), (1.5, .1), (1.5, .4), (0, .4)], s*x, HP, z, 'y', 44, 'grey'); ha_director(B, s*x, HP+.36, z, s*1.9)
        x, z = Q25; B.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*x, HP-.02, z, 'y', 30, 'grey'); big_glasses(B, s*3.4, HP, 35.5, s*.7, .12); big_glasses(B, s*1.6, HP, 36.8, s*.2, .12); lockers(B, s*4.4, HP, 31.9, 1.28, 2, s*1.0+(0 if s > 0 else 0), s*2.0, .5, .5) if False else None
        B.locker(s*5.25, HP, 30.3, .8, .7, .42, s*pi/2, 'grey'); B.locker(s*4.75, HP, 34.0, .8, .7, .42, s*(pi/2-.5), 'grey'); voicepipes(B, s*2.2, HP, 36.2, 0, 2, 1.1); B.push(T(s*2.96, 0, 29.6) @ RY(s*pi/2)); B.door(0, HP+.08, 0, 'z+', .64, 1.55); B.port(-1.5, HP+1.3, .01, 'z+', .14); B.pop()
    B.rungs(-1.5, HP+.1, BK+.1, 27.25, 'z-', .42, .33, .12)


# ---- the fighting block, the tubs round its after end -----------------------------------------------------------------------------------------------------
KB = [(2.0, 27.7), (3.1, 28.1), (3.3, 29.3), (3.3, 31.7), (3.62, 32.2), (3.95, 32.75), (4.02, 33.5), (3.85, 34.25), (3.4, 34.75), (2.75, 34.85), (2.3, 34.6), (2.05, 34.35), (1.5, 34.45), (1.05, 35.0), (.62, 35.75), (0, 36.2)]
TA = [(0, 25.4), (2.4, 25.4), (3.9, 25.8), (4.8, 26.9), (4.95, 28.3), (4.8, 29.7), (4.2, 30.8), (3.25, 31.3)]
TB_ = [(0, 25.9), (2.3, 25.9), (3.7, 26.3), (4.5, 27.3), (4.5, 28.5), (3.9, 29.5), (3.2, 29.9)]


def fighting_block(out):
    B = P('Fighting_Block'); B.crease = 30; out.append(B); f = mirror(KB); r = lambda k, y, m=31.6: [(x*k, y, m+(z-m)*k) for x, z in f]
    B.loft([r(.70, BK-1.75), r(.72, BK-1.6), r(.97, BK-.12), r(1, BK), r(1, OP-.04)], 'grey', caps=False); B.prism([(x*.7, 31.6+(z-31.6)*.7) for x, z in f], BK-1.76, BK-1.74, 'grey')
    for k, y, t in ((1.004, BK, .04), (.725, BK-1.6, .03), (1.004, OP-.08, .035), (1.003, BK+1.7, .018)): B.tube(r(k, y), t, 5, 'grey', closed=True)
    for i, (x, z) in enumerate(KB):                                                         # the ribs down its drawn-in foot, one to every knuckle
        for s in (1, -1):
            if i % 2 and i < 15: B.tube([(s*x*.722, BK-1.6, 31.6+(z-31.6)*.722), (s*x*.972, BK-.12, 31.6+(z-31.6)*.972)], .03, 5, 'grey')
    B.tube([(0, BK-1.6, 31.6+4.6*.725), (0, BK, 36.215), (0, OP-.05, 36.215)], .035, 6, 'grey'); seamed(B, KB[:5], BK+.05, OP-.1, 1.15); [B.lathe([(.07, 0), (.07, .16), (.12, .18), (0, .22)], 0, y, 36.18, 'z', 12, 'grey') for y in (BK+.2, OP-.5)]
    for s in (1, -1):
        # the sights' ports in each cheek drum, their brows; the half drum that stands in the angle between it and the wedge, glasses on its head
        for a, y in ((.25, BK+2.05), (.95, BK+2.05), (1.6, BK+2.05), (.6, BK+.95), (1.3, BK+.95)):
            c = Line(S_(KB, s)); p = Line(KB); t = min(run_(5.0, 9.4, .05), key=lambda t: abs(math.atan2(p.at(t)[0]-3.0, p.at(t)[1]-33.5)-a)); B.push(c.frame(t if s > 0 else c.L-t, y, .01)); B.box(.42, .3, .1, 0, 0, .01, .03, 'grey'); B.cube(.3, .17, .03, 0, 0, .06, 'glass' if y > BK+1.5 else 'black'); B.box(.5, .04, .17, 0, .19, .07, .01, 'grey'); B.pop()
        x, z = 1.8, 34.6; B.lathe([(.05, BK-.75), (.5, BK-.2), (.64, BK), (.64, BK+1.75), (.7, BK+1.8), (.7, BK+1.88), (0, BK+1.88)], s*x, 0, z, 'y', 30, 'grey'); [B.ring(.65, .02, s*x, y, z, 'y', 30, 5, 'grey') for y in (BK+.05, BK+1.1)]; big_glasses(B, s*x, BK+1.88, z+.02, s*.3, .1) if False else B.lathe([(.22, 0), (.22, .3), (.3, .36), (.3, .62), (.2, .7), (0, .72)], s*x, BK+1.88, z+.1, 'y', 16, 'grey'); B.cube(.24, .14, .03, s*x, BK+2.4, z+.41, 'glass')
        B.push(T(s*3.31, 0, 30.5) @ RY(s*pi/2)); [B.port(x_, BK+1.75, .01, 'z+', .15) for x_ in (-.6, .5)]; B.pop()
    # her lookouts' tubs, one over the other
    for q, y, hh in ((TA, BK, 1.15), (TB_, PB2, 1.05)):
        o = rnd(q, 2); deckp(B, o, y, .1, .6); under(B, o, y, .5, 29.0, 1.0, .5, ()); bulwark(B, o, y, hh, closed=False)
        for s in (1, -1):
            for x, z, a in (((4.2, 27.6, 1.6), (4.25, 29.2, 1.5), (3.0, 26.3, 2.5)) if y < 28 else ((3.85, 27.9, 1.5), (2.9, 26.8, 2.3))): big_glasses(B, s*x, y, z, s*a, .14)
            voicepipes(B, s*1.3, y, q[1][1]+.45, pi, 2, 1.0); B.locker(s*2.2, y, q[1][1]+.4, .7, .6, .4, pi, 'grey')
            # the struts from the lower tub's rim up under the upper
            if y < 28: [B.tube([(s*a, BK+1.1, b), (s*c, PB2-.1, d)], .05, 8, 'grey') for a, b, c, d in ((4.55, 26.7, 4.0, 26.9), (4.75, 29.6, 3.9, 29.2))]
        if y < 28: sight95(B, 0, y, 26.4, pi) if False else None
    rake(B, BK, PB2-.05); rake(B, PB2, TP-.1); B.rungs(1.4, BK+.1, PB2+.1, 27.72, 'z-', .42, .33, .12); B.push(T(-1.0, BK+.08, 27.7) @ RY(pi)); B.door(0, 0, 0, 'z+', .62, 1.5); B.pop()


# ---- the operations storey, the top platform ------------------------------------------------------------------------------------------------------------
OO = [(1.9, 27.6), (3.0, 28.0), (3.15, 28.9), (3.15, 34.0), (2.35, 35.6), (0, 35.75)]
OT = [(0, 26.0), (2.1, 26.0), (3.2, 26.6), (3.5, 27.9), (3.5, 33.4), (3.3, 34.35), (2.45, 36.05), (0, 36.2)]


def operations(out):
    B = P('Operations_Bridge'); B.crease = 30; out.append(B); y1, h, yt = OP+1.15, .7, TP-.12; f = mirror(OO); B.prism(f, OP-.06, OP, 'grey'); za, zb = 28.9, 31.7
    w = [(3.15, zb)]+OO[3:]; F_ = whole(w); L_ = Line(F_); B.wall(F_, OP-.02, y1, .05); B.wall(F_, y1+h, yt, .05); framed(B, L_, y1, h, .64, visor=.16, wipe=2); b = [(3.15, za)]+[OO[1], OO[0]]; bk = [(3.15, za), OO[1], OO[0], (-OO[0][0], OO[0][1]), (-OO[1][0], OO[1][1]), (-3.15, za)][::-1]; B.wall(bk, OP-.02, yt, .05)
    seamed(B, w, y1+h+.04, yt, .9); seamed(B, w, OP, y1-.05, .9)
    for s in (1, -1):                                                                      # the open bay in either flank, its breastwork, posts, what stands in it
        B.wall(S_([(3.15, za), (3.15, zb)], s), OP-.02, OP+1.05, .05); B.wall(S_([(3.15, za), (3.15, zb)], s), yt-.45, yt, .05); B.tube([(s*3.15, OP+1.05, za), (s*3.15, OP+1.05, zb)], .035, 6, 'grey'); [B.tube([(s*3.13, OP+1.0, z), (s*3.13, yt-.4, z)], .04, 7, 'grey') for z in (za+.95, za+1.9)]; [B.tube([(s*3.15, OP, z), (s*3.15, yt, z)], .045, 6, 'grey') for z in (za, zb)]
        big_glasses(B, s*2.55, OP, za+.5, s*1.6, .14); big_glasses(B, s*2.55, OP, za+1.45, s*1.5, .14); big_glasses(B, s*2.55, OP, zb-.4, s*1.4, .14)
    B.add([(3.1, OP, zb), (-3.1, OP, zb), (-3.1, yt, zb), (3.1, yt, zb)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); B.prism(mirror([(1.5, 28.0), (1.5, 31.6)]), OP, yt, 'grey', top=False, bottom=False); B.push(T(0, OP+.06, 27.6) @ RY(pi)); B.door(0, 0, 0, 'z+', .62, 1.5); [B.port(x, 1.5, 0, 'z+', .14) for x in (-1.0, 1.0)]; B.pop()
    # the shelf round its face that throws the wind up past the windows: a sloped plate on a row of three-cornered knees
    q = outset(whole([(3.15, 32.6)]+OO[3:]), .0); G = [[(x, y1-.42, z) for x, z in outset(q, .02)], [(x, y1-.42, z) for x, z in outset(q, .62)], [(x, y1-.05, z) for x, z in outset(q, .74)]]; grid(B, G, 'grey'); grid(B, [[(x, y-.04, z) for x, y, z in r] for r in G], 'grey', flip=True); B.tube(G[2], .035, 6, 'grey'); K = Line(q)
    for i in range(18): t = K.L*(i+.5)/18; B.push(K.frame(t, 0, 0)); web(B, [(0, y1-.44), (.6, y1-.46), (0, y1-1.12)], .04) if i not in (4, 13) else None; B.pop()
    # the top platform: its floor, the bulwark leaning out all round, drawn in below to the storey's wall
    o = rnd(OT, 1); deckp(B, [(x*.985, 31+(z-31)*.985) for x, z in o], TP, .1, .62); m = mirror(o); r = lambda k, y: [(x*k, y, 31+(z-31)*k) for x, z in m]; yb = TP+1.18
    B.loft([r(.92, TP-.72), r(.985, TP-.12), r(1.03, yb), r(1.015, yb), r(.972, TP-.05)], 'grey', caps=False); [B.tube(r(k, y), t, 6, 'grey', closed=True) for k, y, t in ((1.024, yb, .045), (.988, TP-.12, .03), (.922, TP-.72, .035), (1.01, TP+.55, .018))]
    M = Line(m+[m[0]])
    for i in range(30):
        t = M.L*(i+.5)/30; x, z = M.at(t); a, b_ = (x*.988, TP-.1, 31+(z-31)*.988), (x*1.033, yb-.03, 31+(z-31)*1.033); B.tube([a, b_], .022, 5, 'grey'); knee_ = [(x*.97, TP, 31+(z-31)*.97), (x*1.0, TP+1.0, 31+(z-31)*1.0), (x*.86, TP, 31+(z-31)*.86)]; B.add(knee_, [(0, 1, 2), (2, 1, 0)], 'grey')
    for s in (1, -1):
        for x, z, a in ((2.95, 28.0, 1.7), (2.95, 29.3, 1.57), (2.95, 32.6, 1.5), (2.75, 34.2, 1.0), (1.9, 35.3, .45), (.7, 35.55, .1), (1.7, 26.7, 2.7)): big_glasses(B, s*x, TP, z, s*a, .16)
        voicepipes(B, s*1.3, TP, 35.6, 0, 2, 1.0)
        # the signal yards: a walkway of pierced girders, railed, run out and aft
        a, b = Vector((s*3.0, TP+.3, 27.0)), Vector((s*8.1, TP+.55, 21.4)); d = b-a; l = d.length; d.normalize(); w_ = math.atan2(d.x, d.z)
        B.push(T(*a) @ RY(w_) @ RX(-math.asin(d.y)))
        for e in (-.32, .32): B.side([(0, -.2), (0, .14), (l, .06), (l, -.1)], .035, e, [[(l*t+.085*math.cos(q_), -.03+.085*math.sin(q_)) for q_ in [2*pi*j/10 for j in range(10)]] for t in (.1, .2, .3, .4, .5, .6, .7, .8)], mat='grey')
        grating(B, -.3, .3, .1, l-.05, .1, .2, 'x', 'dark', .03); [B.tube([(e, .1, l*t), (e, .95, l*t)], .018, 5, 'rail') for t in (.02, .22, .42, .62, .82, .99) for e in (-.32, .32)]; [B.tube([(e, v, 0), (e, v, l)], .013, 4, 'rail') for e in (-.32, .32) for v in (.52, .95)]; B.tube([(-.32, .95, l), (.32, .95, l)], .013, 4, 'rail')
        for t in (.3, .42, .54, .66, .78, .9): B.lathe([(.035, 0), (.07, -.05), (.07, -.15), (0, -.2)], 0, -.2, l*t, 'y', 8, 'dark')
        B.lathe([(.09, 0), (.09, .2), (.16, .26), (.16, .5), (0, .56)], 0, .1, l*.52, 'y', 12, 'grey'); [B.rod((0, .9, l*.86), (.22*math.cos(q_), .9, l*.86+.22*math.sin(q_)), .012, 4, 'dark') for q_ in (0, 2.1, 4.2)]; B.rod((0, .1, l*.86), (0, .9, l*.86), .02, 5, 'dark'); B.pop()
        B.rod((s*2.6, TP-1.6, 28.0), tuple(a.lerp(b, .55)-Vector((0, .15, 0))), .04, 7, 'grey')


# ---- her rangefinder and her main director ----------------------------------------------------------------------------------------------------------------
RZ_ = 30.6
def head(out):
    B = P('Rangefinder_Tower'); B.crease = 30; out.append(B); y0, y1, y2 = TP+1.25, TP+2.95, TP+3.55
    B.lathe([(1.7, TP), (1.7, TP+.08), (1.4, TP+.16), (1.3, TP+.95), (1.3, y0-.1)], 0, 0, RZ_, 'y', 44, 'grey')
    for k in range(12): B.push(T(0, 0, RZ_) @ RY(2*pi*k/12)); web(B, [(1.3, TP+.1), (1.72, TP+.1), (1.32, TP+1.0)], .04); B.pop()
    # the house: a long octagon whose foot slopes in to the drum, its flanks drawn out into two tapering arms, the smaller round upper storey set back on it
    o = [(1.35, 28.35), (2.05, 29.2), (2.2, 30.0), (2.2, 31.2), (1.95, 32.0), (1.1, 32.75)]; f = mirror(o); r = lambda k, y: [(x*k, y, RZ_+(z-RZ_)*k) for x, z in f]
    B.loft([r(.62, y0-.35), r(.98, y0+.12), r(1, y0+.2), r(1, y1-.12), r(.95, y1)], 'grey', caps=False); B.prism([(x*.62, RZ_+(z-RZ_)*.62) for x, z in f], y0-.36, y0-.34, 'grey'); B.prism([(x*.95, RZ_+(z-RZ_)*.95) for x, z in f], y1-.02, y1, 'grey'); [B.tube(r(k, y), .028, 5, 'grey', closed=True) for k, y in ((1.004, y0+.16), (1.004, y1-.12), (.955, y1))]
    plated(B, f, y0+.22, y1-.16, .95, closed=True); y = y0+.95; arm_rf(B, 0, y, RZ_, 10.6, .36)
    for s in (1, -1):
        c = lambda w, h, x: [(s*x, y+h*math.sin(a), RZ_+w*math.cos(a)) for a in [2*pi*(k+.5)/8 for k in range(8)]]; B.loft([c(.92, .84, 2.15), c(.8, .74, 2.9), c(.5, .5, 3.65), c(.46, .46, 3.85)], 'grey'); [B.tube(c(w*1.01, h*1.01, x), .022, 5, 'grey', closed=True) for w, h, x in ((.92, .84, 2.2), (.8, .74, 2.9), (.5, .5, 3.65))]
        B.push(T(s*1.5, y+.1, 32.45) @ RY(s*.55)); B.box(.42, .4, .1, 0, 0, .0, .03, 'grey'); B.cube(.28, .24, .03, 0, 0, .06, 'glass'); B.box(.5, .04, .18, 0, .23, .06, .01, 'grey'); B.pop(); B.rungs(s*.0-1.0, y0, y1+.1, 28.3, 'z-', .4, .33, .1) if s > 0 else None
    B.push(T(.3, y0+.18, 28.33) @ RY(pi)); B.door(0, 0, 0, 'z+', .56, 1.25); B.pop()
    # the ring it turns on, her main director on it, the rail and the aerials round its head
    B.lathe([(1.9, y1-.02), (1.9, y1+.05), (1.55, y1+.3), (1.55, y2-.06), (1.7, y2), (0, y2)], 0, 0, RZ_, 'y', 48, 'grey'); [B.ring(1.56, .02, 0, y1+v, RZ_, 'y', 48, 5, 'grey') for v in (.32, .5)]; main_director(B, 0, y2, RZ_)
    for s in (1, -1):                                                                      # the boxed sights at its four corners
        for z in (.85, -.85): B.push(T(s*1.3, y2+1.72, RZ_+z) @ RY(s*(pi/2-(.5 if z > 0 else -.5)))); B.box(.62, .5, .55, 0, 0, .1, .05, 'grey'); B.cube(.4, .24, .03, 0, .03, .385, 'glass'); B.box(.7, .05, .3, 0, .28, .3, .015, 'grey'); B.pop()
    lines_on(B, [(1.22*math.sin(a), RZ_+1.22*math.cos(a)) for a in [2*pi*i/24 for i in range(25)]], y2+2.2, h=.8, wires=2, every=.95)
    B.tube([(0, y2+2.3, RZ_-.9), (0, y2+4.0, RZ_-1.0)], .035, 7, 'grey'); [B.ring(.36, .022, 0, y2+4.35, RZ_-1.0, a, 22, 5, 'grey') for a in ('x', 'z')]


def tower(out):
    for f in (foot, block, compass, bridge_roof, director_deck, fighting_block, operations, head): f(out)


KINDS, SEATS, SHEET, LAMPS, FIT = {}, [], {}, [], {}
VIEWS = {'all': ((-30, 28, 74), (0, 23, 31), 40), 'front': ((0, 26, 92), (0, 24, 33), 24), 'side': ((92, 24, 31), (0, 24, 31), 26), 'aft': ((24, 30, -4), (0, 23, 29), 46), 'low': ((-14, 13, 60), (0, 22, 33), 50), 'cb': ((13, 21, 53), (0, 19.5, 35), 44), 'mid': ((-13, 28, 50), (0, 27, 32), 44), 'top': ((-11, 40, 47), (0, 35, 31), 46), 'flank': ((15, 22, 22), (2, 20.5, 29), 50), 'under': ((10, 21.5, 48), (0, 26, 32), 50)}


def build():
    out = []; tower(out); return out, {}
