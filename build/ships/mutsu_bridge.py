"""Steel Currents: Naval Battles. The pagoda of the Mutsu as she wore it from the later 1920s to her rebuilding of
1934: seven legs, the thick one in their midst, and hung round them storey on storey the platforms that gave these
masts their name. From below: the bulwarked deck on the house at its foot; the armoured block of the fighting bridge
on its round trunk, her compass bridge over it under a roof with two shut sights; the plated cape behind it; the deck
of the great signal lamps; the lookouts' deck with its bowed nose; the deck of the hooded night glasses under its
thin awning; the ring her ten-metre rangefinder travels on, its edge scalloped underneath; the foretop in two
storeys. Its make-up is off photographs of her and of her sister at anchor and under way between 1927 and 1933 and
off pictures of detailed models of the two; its sizes are the game's own reading of them. Metres: x to port, z ahead
of the Nagato's middle (mutsu.py sets the ship back), y over her waterline. Outlines run up her port side, aft forward."""
from ijn import *
from decks import *
from fine import *
from bearn import run_
from yukikaze import soft
import takao_bridge as tb
import fine as fn

TB, CB, WB, RB, PA, PB, PC, PD, AW, RG, FA, FB, FR = 13.6, 15.8, 18.45, 20.3, 18.0, 21.2, 24.4, 27.8, 30.35, 31.25, 33.75, 37.35, 39.0
SH = 32.1                                                                               # the thick leg
S_ = lambda o, s: o if s > 0 else [(-x, z) for x, z in reversed(o)]
def pu(p, m): p.push(m); return True
def rnd(o, n=2):
    """A half outline's corners rounded, its two ends kept."""
    for _ in range(n): o = [o[0]]+[q for a, b in zip(o, o[1:]) for q in ((.75*a[0]+.25*b[0], .75*a[1]+.25*b[1]), (.25*a[0]+.75*b[0], .25*a[1]+.75*b[1]))][1:-1]+[o[-1]]
    return o
def shrink(o, k, mid): return [(x*k, mid+(z-mid)*k) for x, z in o]
def cut(o, f): return [q for q in o if f(*q)]


# where each leg stands: its foot on the house, its head under the ring
LEGS = [((2.35, 36.3), (1.25, 34.2)), ((4.3, 32.0), (2.05, 32.0)), ((3.0, 27.5), (1.3, 30.0))]
def leg(i, y): (a, b), (c, d) = LEGS[i]; t = (y-TB)/(RG-TB); return lerp(a, c, t), lerp(b, d, t)


def legs(B, y0, y1, r=.46):
    """Her six thinner legs between two heights, tubes of plate with a butt every so often, and the thick one they stand round, its rungs, pipes and cables."""
    for i in range(3):
        for s in (1, -1):
            p = lambda y: (s*leg(i, y)[0], y, leg(i, y)[1]); B.tube([p(y0), p(y1)], r, 20, 'grey')
            for y in run_(y0+.55, y1-.35, 1.6): B.tube([p(y-.07), p(y+.07)], r+.022, 20, 'grey')
            for e in (-.5, .5): a, b = p(y0), p(y1); q = e+(.0 if i else .4); B.tube([(a[0]+s*r*math.cos(q)*1.03, a[1], a[2]+r*math.sin(q)*1.03), (b[0]+s*r*math.cos(q)*1.03, b[1], b[2]+r*math.sin(q)*1.03)], .035, 6, 'dark')
    B.lathe([(1.16, y0), (1.16, y1)], 0, 0, SH, 'y', 40, 'grey'); [B.ring(1.175, .024, 0, y, SH, 'y', 40, 5, 'grey') for y in run_(y0+.3, y1-.3, 1.3)]
    for k in range(6): B.push(T(0, 0, SH) @ RY(2*pi*(k+.5)/6)); strap(B, .1, y1-y0-.1, 0, (y0+y1)/2, 1.15, .018); B.pop()
    for a, rr in ((2.1, .05), (2.25, .03), (2.36, .03), (-2.1, .07), (-2.3, .035)): x, z = 1.24*math.sin(a), SH+1.24*math.cos(a); B.tube([(x, y0, z), (x, y1, z)], rr, 7, 'dark' if rr < .05 else 'grey'); [B.box(.16, .05, .16, x, y, z, .01, 'grey') for y in run_(y0+.5, y1-.4, 1.5)]


CLOTH = 'awning'                                                                         # the pale canvas she is dressed in


def deckp(B, o, y, th=.1, step=.62):
    """A platform's plate, steel with raised treads, its rolled edge."""
    f = mirror(o); B.prism(f, y-th, y-.002, 'grey', top=False); B.prism(f, y-.002, y, 'deck', bottom=False); tread(B, f, y, step); B.tube([(x, y-th*.5, z) for x, z in f], th*.55, 6, 'grey', closed=True)


def under(B, o, y, k=.4, mid=SH, every=1.15, drop=.46, ring=(.62,)):
    """What carries a platform: plate knees run in from its rim to the legs, holes cut through them, tied by curved girders."""
    f = Line(whole(o)); n = round(f.L/every)
    for i in range(n+1):
        x, z = f.at(f.L*(i+.5)/(n+1)); a = (x*k, mid+(z-mid)*k); l = math.dist(a, (x, z))
        if l < .5: continue
        v = ((x-a[0])/l, (z-a[1])/l); w = math.atan2(v[0], v[1]); H = [[(l*t+.1*math.cos(q), -.21+.1*math.sin(q)) for q in [2*pi*j/8 for j in range(8)]] for t in (.3, .5, .68)]
        with B.at(T(a[0], y-.1, a[1]) @ RY(w)): B.side([(0, 0), (l-.03, 0), (l-.03, -.1), (l*.8, -.3), (0, -drop)], .035, 0, H, mat='grey'); B.beam((0, -drop, 0), (0, -.3, l*.8), .13, .02, 'grey'); B.beam((0, -.3, l*.8), (0, -.1, l-.03), .13, .02, 'grey')
    for r in ring: B.tube([(x*r, y-.14, mid+(z-mid)*r) for x, z in mirror(o)], .05, 6, 'grey', closed=True); B.wall([(x*r, mid+(z-mid)*r) for x, z in mirror(o)], y-.36, y-.08, .03, closed=True)


def bulwark(B, o, y, h, closed=True, every=.85, deflect=None):
    """A solid screen round a platform, its butts strapped and riveted, its knees inside, a coping; `deflect`: ahead of this z a wind plate stands out along its lip."""
    q = mirror(o) if closed else whole(o); screen(B, q, y-.1, y+h, every, closed=closed, plates=True)
    if deflect is not None: w = [(x, z) for x, z in o if z >= deflect]; windscreen(B, whole(w), y+h, .15, .24, .8)


def shut_sight(B, x, y, z, yaw=0.0, k=1.0):
    """A shut sight: a drum of plate, its face cut flat and its head sloped away from it, the periscopic glasses' boxes standing out of it either side."""
    with B.at(T(x, y, z) @ RY(yaw) @ Matrix.Diagonal((k, k, k, 1))):
        R = .92; N = 40; an = [2*pi*i/N for i in range(N)]; c = lambda a, r=1.0: (R*r*math.sin(a), min(R*r*math.cos(a), .62)); top = lambda z: 1.72-.34*max(0, z+.1)
        B.lathe([(R+.12, 0), (R+.12, .06), (R+.02, .1), (0, .1)], ax='y', seg=N, mat='grey'); B.bolts(20, R+.07, 0, .06, 0, r=.018)
        B.loft([[(c(a)[0], .08, c(a)[1]) for a in an], [(c(a)[0], top(c(a)[1]), c(a)[1]) for a in an], [(c(a, .93)[0], top(c(a, .93)[1])+.07, c(a, .93)[1]) for a in an], [(c(a, .4)[0], top(c(a, .4)[1])+.13, c(a, .4)[1]) for a in an]], 'grey')
        B.tube([(c(a)[0]*1.01, top(c(a)[1]), c(a)[1]*1.01) for a in an], .026, 5, 'grey', closed=True); B.tube([(c(a)[0]*1.012, .82, c(a)[1]*1.012) for a in an], .018, 5, 'grey', closed=True)
        for q in (-1, 1):
            B.lathe([(.2, .5), (.2, 1.02), (.25, 1.06), (.25, 1.3), (.21, 1.34), (0, 1.34)], 0, 1.12, .16, 'x' if q > 0 else '-x', 20, 'grey'); B.box(.24, .22, .08, q*1.18, 1.12, .4, .015, 'grey'); B.cube(.16, .14, .02, q*1.18, 1.12, .45, 'glass'); B.cube(.3, .03, .17, q*1.18, 1.26, .46, 'grey')
        for x_, y_, w, h in ((0, 1.16, .4, .2), (-.34, .78, .16, .14), (.34, .78, .16, .14)): B.box(w+.1, h+.1, .06, x_, y_, .63, .015, 'grey'); B.cube(w, h, .02, x_, y_, .665, 'glass'); B.cube(w+.14, .03, .16, x_, y_+h/2+.07, .69, 'grey')
        for a in (1.2, 1.9, 2.5, -1.2, -1.9, -2.5): B.push(RY(a)); strap(B, .08, 1.4, 0, .86, R-.01, .02); [stud(B, e, .3+.2*j, R+.008, .011, .011) for j in range(6) for e in (-.055, .055)]; B.pop()
        B.push(RY(pi)); B.door(0, .14, R-.02, 'z+', .5, 1.2); B.pop(); B.lathe([(.13, 0), (.13, .16), (.19, .2), (.19, .3), (.12, .36), (0, .37)], .3, 1.78, -.4, 'y', 14, 'grey'); B.box(.36, .05, .36, -.28, 1.83, -.36, .02, 'grey')


def sight_arms(B, x, y, z, yaw=0.0, l=2.0):
    """The tubes of the rangefinder inside a shut sight, standing out of it either side."""
    with B.at(T(x, y, z) @ RY(yaw)):
        for q in (1, -1): B.lathe([(.17, 1.3), (.15, l-.3), (.19, l-.28), (.19, l), (.12, l+.03), (0, l+.03)], 0, 1.12, .16, 'x' if q > 0 else '-x', 18, 'grey'); B.box(.2, .16, .07, q*(l-.14), 1.12, .35, .012, 'grey'); B.cube(.13, .1, .02, q*(l-.14), 1.12, .39, 'glass')


def hooded(B, x, y, z, yaw=0.0, R=.74, h=1.62):
    """One of her hooded night sights: a round shell of plate on the platform's edge, split up its face and over its brow, the fat glasses behind the slot."""
    with B.at(T(x, y, z) @ RY(yaw)):
        g = .4; a0, a1 = math.asin(g*.5/R), 2*pi-math.asin(g*.5/R); n = 30; an = [lerp(a0, a1, i/n) for i in range(n+1)]; brow = lambda z_: h-.42*max(0, z_/R)**1.3
        P_ = lambda a, r, v=None: (r*math.sin(a), brow(r*math.cos(a)) if v is None else v, r*math.cos(a))
        grid(B, [[P_(a, R, 0) for a in an], [P_(a, R) for a in an], [(P_(a, R*.9)[0], P_(a, R*.9)[1]+.08, P_(a, R*.9)[2]) for a in an]], 'grey', flip=True); grid(B, [[P_(a, R-.03, 0) for a in an], [P_(a, R-.03) for a in an]], 'dark')
        for s in (1, -1):                                                                   # the two halves of its brow, the slot between them running back over its top
            c = [P_(a if s > 0 else 2*pi-a, R*.9) for a in [lerp(a0, pi, i/12) for i in range(13)]]; c = [(p[0], p[1]+.08, p[2]) for p in c]; q = [(s*g/2, brow(p[2])+.1, p[2]) for p in c]; q = [p if p[2] > -.12 else (0.0, p[1], p[2]) for p in q]; grid(B, [c, q], 'grey', flip=s < 0); grid(B, [c, q], 'dark', flip=s > 0); B.tube([p for p in q if p[2] > -.12], .024, 5, 'grey')
            B.tube([(s*g/2, 0, R*math.cos(a0)), (s*g/2, brow(R*math.cos(a0))+.02, R*math.cos(a0))], .026, 5, 'grey')
        B.tube([P_(a, R*1.012) for a in an], .024, 5, 'grey'); B.tube([P_(a, R*1.012, .05) for a in an], .024, 5, 'grey'); [(pu(B, RY(a)), strap(B, .07, 1.2, 0, .68, R-.006, .02), B.pop()) for a in (1.1, 1.9, 2.7, -1.1, -1.9, -2.7)]
        big_glasses(B, 0, .02, -.02, 0, .1); B.push(RY(pi)); B.door(0, .06, R-.02, 'z+', .46, 1.15); B.pop()


# ---- the house at its foot, the deck on it --------------------------------------------------------------------------------------------------
HO = [(2.95, 21.9), (4.35, 21.9), (4.55, 24.4), (5.35, 26.6), (5.95, 29.0), (5.85, 31.6), (4.95, 34.6), (3.6, 37.4), (2.9, 38.6)]          # the house's wall, her uptake's bay left open abaft
GUN = (8.05, 11.95, 25.3)                                                               # her fore pair of high-angle twins
TUB = 3.12


def foot(out):
    B = P('Bridge_House'); B.crease = 34; out.append(B); o = rnd(HO, 1); y0 = 8.95
    # the house's walls, up to its deck and on past it as the bulwark; the bay for the uptake cut round behind
    bay_ = [(2.95*math.cos(a), 21.9+2.75*math.sin(a)) for a in [pi*i/16 for i in range(17)]]; f = whole(o); B.wall(f, y0, TB-.05, .05); full = f+bay_[::-1][1:-1]
    B.wall(bay_, y0, TB-.05, .05); B.prism(full, TB-.1, TB-.002, 'grey', top=False); B.prism(full, TB-.002, TB, 'wood', bottom=False)
    screen(B, f, TB-.06, TB+1.1, .85, plates=True); screen(B, bay_[::-1], TB-.06, TB+.9, .85, plates=False); L_ = Line(o)
    for y in (y0+.06, 10.6, 12.2): B.tube([(x*1.003, y, z) for x, z in f], .03 if y > 9.1 else .05, 5, 'grey')
    for s in (1, -1):
        q = Line(S_(o, s)); g = lambda t: t if s > 0 else q.L-t
        for t in run_(1.0, L_.L-.6, 1.55):
            with B.at(q.frame(g(t), 0, .01)): strap(B, .12, 3.4, 0, (y0+TB)/2, -.01, .02); [stud(B, e, y0+.3+.32*k, .008, .012, .012) for k in range(13) for e in (-.04, .04)]
        for t, y in [(t, 10.35) for t in run_(1.8, L_.L-1.2, 1.55)]+[(t, 12.9) for t in run_(9.2, L_.L-1.2, 1.55)]: B.push(q.frame(g(t), y, .02)); B.port(0, 0, 0, 'z+', .17); B.pop()
        for t in (3.4, 11.1): B.push(q.frame(g(t), y0+.12, .01)); B.door(0, 0, 0, 'z+', .72, 1.65); B.pop()
        for t, y in ((5.0, 9.9), (13.4, 9.9)): B.push(q.frame(g(t), y, .02)); louvre(B, .8, .7); B.pop()
        steam(B, [tuple(q.frame(g(1.6), y, .12) @ Vector((0, 0, 0))) for y in (y0, 13.2)], .07, .1, 1.2); [B.tube([tuple(q.frame(g(t), y, .05) @ Vector((0, 0, 0))) for t in run_(2.2, 14.6, .8)], .025, 5, 'dark') for y in (12.4, 12.5)]
        gun_deck(B, s)
        # the lamp cage and the lookouts' things on the deck, ladders down
        B.push(T(s*5.0, TB, 33.8)); [B.tube([(a*.32, 0, b*.32), (a*.32, 2.3, b*.32)], .02, 5, 'rail') for a in (-1, 1) for b in (-1, 1)]; [B.tube([(a*.32, v, b*.32) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .018, 5, 'rail', closed=True) for v in (1.0, 1.6, 2.3)]; B.box(.6, .04, .6, 0, 1.0, 0, .01, 'dark'); B.lathe([(.17, 1.04), (.2, 1.1), (.2, 1.45), (.12, 1.56), (0, 1.58)], ax='y', seg=16, mat='grey'); B.lathe([(.202, 1.14), (.202, 1.4)], ax='y', seg=16, mat='glass'); B.pop()
        for z, a in ((29.4, 1.6), (30.9, 1.45)): big_glasses(B, s*5.1, TB+.02, z, s*a, .12)
        stand_box(B, s*4.6, TB, 27.2, s*pi/2, 1); B.locker(s*3.95, TB, 25.6, 1.0, .7, .5, s*pi/2, 'grey'); voicepipes(B, s*3.3, TB, 35.4, s*.6, 3, 1.1); ladderway(B, s*3.75, 26.8, TB, 28.3, CB+.35, .56) if False else None
    # the round trunk of her conning tower that the bridge block stands on, its slits, its door
    z, r = 37.6, 3.05; B.lathe([(r, y0), (r, CB-.05)], 0, 0, z, 'y', 60, 'grey'); [B.ring(r+.014, .032, 0, y, z, 'y', 60, 5, 'grey') for y in (y0+.08, 11.0, 13.5, CB-.35)]
    for a in (0, .5, 1.0, -.5, -1.0): B.push(T(0, 12.6, z) @ RY(a)); B.box(.82, .34, .12, 0, 0, r, .03, 'grey'); B.cube(.6, .13, .03, 0, 0, r+.06, 'black'); B.pop()
    for a in (.25, .75, 1.25, -.25, -.75, -1.25): B.push(T(0, 0, z) @ RY(a)); strap(B, .12, 6.2, 0, 12.2, r-.012, .022); B.port(0, 10.0, r+.01, 'z+', .16); B.pop()
    B.rungs(.9, y0+.3, CB-.2, z+2.93, 'z+', .42, .33, .13)
    # the plotting house abaft her thick leg
    q = [(2.1, 24.9), (2.35, 25.15), (2.35, 27.9), (1.5, 29.2)]; h = [(x+.0, z_) for x, z_ in q]; B.prism(mirror(h), TB, PA-.35, 'grey', bottom=False); lit(B, q[1], q[2], TB+1.6, 1.3); doors(B, q[1], q[2], TB+.1, (.2,), .66, 1.6); [B.tube([(x*1.004, y, z_) for x, z_ in mirror(h)], .026, 5, 'grey', closed=True) for y in (TB+.08, TB+2.3, PA-.38)]
    B.push(T(0, TB+1.6, 24.9) @ RY(pi)); [B.port(x, 0, 0, 'z+', .16) for x in (-1.3, 0, 1.3)]; louvre(pu(B, T(0, -.9, .01)) and B, 1.0, .6); B.pop(); B.pop()
    legs(B, TB, PA-.05); ladderway(B, 1.75, 30.5, TB, 33.0, 16.0, .6); B.prism([(2.9, 33.0), (2.9, 34.4), (.9, 34.4), (.9, 33.0)], 15.92, 16.0, 'dark'); lines_on(B, [(2.85, 33.1), (2.85, 34.3), (1.0, 34.3)], 16.0, every=.7); ladderway(B, -1.75, 34.2, 16.0 if False else TB, 30.8, PA, .6)


FLANK = [(5.1, 26.0), (7.3, 27.4), (7.55, 28.6), (6.75, 30.6), (5.0, 33.4)]                    # the flat plates under that deck, out from the house and back


def gun_deck(B, s):
    """The deck abreast the house that her fore high-angle twins stand on: a round tub each side on its bracketed bowl, the bulwark run forward along the house to a point."""
    x, y, z = GUN; o = [(4.4, 22.4), (x-.6, z-TUB+.06)]+[(x+TUB*math.sin(a), z-TUB*math.cos(a)) for a in [lerp(.05, 2.25, i/16) for i in range(17)]]+[(8.0, 29.4), (6.9, 32.0), (5.4, 34.6), (4.6, 35.7)]; q = S_(o, s)
    B.prism(q, y-.1, y-.002, 'grey', top=False); B.prism(q, y-.002, y, 'deck', bottom=False); tread(B, q, y, .6); w = S_(o[1:], s); screen(B, w, y-.1, y+1.05, .85, plates=True); B.wall(S_([(4.45, 22.4), (x-.6, z-TUB+.06)], s), y-.1, y+.02, .06); lines_on(B, S_([(4.6, 22.45), (x-.75, z-TUB+.12)], s), y, every=1.0)
    f = S_(FLANK, s); B.prism(f, 8.95, y-.1, 'grey', top=False, bottom=False); [B.tube([(a, v, b) for a, b in f], .03, 5, 'grey') for v in (9.02, 10.4)]; e = Line(S_(FLANK[1:-1], s)); g = lambda t: t if s > 0 else e.L-t; [(B.push(e.frame(g(t), 0, .0)), strap(B, .12, y-9.2, 0, (y+8.95)/2, -.006, .022), B.pop()) for t in run_(.5, e.L-.4, 1.3)]; [(B.push(e.frame(g(t), 10.3, .02)), B.port(0, 0, 0, 'z+', .17), B.pop()) for t in run_(1.15, e.L-1.0, 1.3)]
    B.lathe([(1.75, 8.95), (1.75, 9.9), (1.95, 10.4), (TUB-.08, y-.14), (TUB-.08, y-.1), (0, y-.1)], s*x, 0, z, 'y', 44, 'grey'); [B.ring(r+.012, .025, s*x, v, z, 'y', 44, 5, 'grey') for r, v in ((1.75, 9.0), (1.75, 9.88))]
    for k in range(10):
        a = s*lerp(-.5, 2.6, k/9)+s*.5; B.push(T(s*x, 0, z) @ RY(a)); web(B, [(1.72, 9.4), (TUB-.12, y-.12), (1.9, y-.12)], .04); B.pop()
    for z_ in (28.6, 30.4, 32.2, 34.0): i = Line(rnd(HO, 1)); t = i.where(lambda a, b: b > z_); a = i.at(t); e = Line(o); b = e.at(e.where(lambda a_, b_: b_ > z_ and a_ > 4.5)); knee(B, (s*(a[0]-.05), z_), (s*b[0], z_), y-.1, .95, .045, True, .1)
    B.push(T(s*x, 0, z) @ RY(s*pi*.62)); B.door(0, 9.05, 1.73, 'z+', .66, 1.45) if False else None; B.pop(); B.push(T(s*x, 0, z) @ RY(s*.9)); B.rungs(0, 9.2, 11.6, 1.75, 'z+', .4, .33, .12); B.pop()
    B.lathe([(1.75, 0), (1.75, .05), (1.6, .06), (0, .06)], s*x, y-.02, z, 'y', 44, 'grey')
    for a in (.35, .85, 1.35, 1.85): B.locker(s*(x+(TUB-.24)*math.sin(a)), y, z-(TUB-.24)*math.cos(a), .82, .82, .34, s*(-a+pi), 'grey')
    B.locker(s*6.0, y, 30.6, 1.2, .8, .5, s*(pi/2-.35), 'grey'); B.box(.5, .5, .3, s*5.75, y+1.0, 28.0, .03, 'grey', RY(s*pi/2)); hosereel(B, s*5.3, y, 25.6, s*pi/2, .38, .6)
    B.rungs(s*(4.62), y+.1, TB+1.0, 25.8, 'x+' if s > 0 else 'x-', .42, .33, .12)
    import mutsu_works as mw; mw.rack(B, s*4.72, y+.62, 23.75, s*pi/2, 8, 2); mw.rack(B, s*3.72, TB, 23.7, -s*pi/2, 8, 2)            # her signal flags: one locker hung outside the bulwark, one inside it


# ---- the armoured block, the compass bridge on it ------------------------------------------------------------------------------------------------------
BL = [(4.5, 35.9), (4.62, 36.3), (4.62, 40.0), (4.35, 40.9), (3.75, 41.7), (3.1, 42.05), (0, 42.2)]
WH = [(2.86, 37.7), (2.95, 38.0), (2.95, 40.75), (1.5, 42.12), (0, 42.18)]                       # flat sided, its corners sharp


def block(out):
    B = P('Lower_Bridge'); B.crease = 34; out.append(B); o = rnd(BL, 1); f = whole(o); lo = [(x*.985, z-.03) for x, z in f]
    # its wall: plumb plates over a foot drawn in under it, two rolled ledges round its flanks
    B.loft([[(x*.93, CB, 37.6+(z-37.6)*.93) for x, z in f], [(x, CB+.28, z) for x, z in f], [(x, WB-.02, z) for x, z in f]], 'grey', caps=False); B.prism([(x*.93, 37.6+(z-37.6)*.93) for x, z in f], CB-.02, CB, 'grey')
    B.prism(f, WB-.08, WB-.002, 'grey', top=False); B.prism(f, WB-.002, WB, 'deck', bottom=False); tread(B, f, WB, .6); B.tube([(x*1.002, WB, z) for x, z in f], .05, 6, 'grey'); B.tube([(x, CB+.28, z) for x, z in f], .03, 6, 'grey')
    B.add([(4.5, CB, 36.0), (-4.5, CB, 36.0), (-4.5, WB, 36.0), (4.5, WB, 36.0)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    for y, m in ((WB-.95, 'grey'), (WB-1.62, CLOTH)):
        for s in (1, -1):
            q = outset(S_(cut(o, lambda x, z: x > 3.0), s), .01); g = [[(x, y+.02, z) for x, z in q], [(x, y-.02, z) for x, z in outset(q, .17)], [(x, y-.09, z) for x, z in outset(q, .17)], [(x, y-.16, z) for x, z in q]]; grid(B, g, m); B.tube([(x, y-.055, z) for x, z in outset(q, .17)], .035, 6, m)
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for t in (1.1, 2.4, 3.7, 5.0, 6.2):
            with B.at(L_.frame(g(t), 0, .008)): strap(B, .13, 1.0, 0, CB+.8, -.01, .02); strap(B, .13, .82, 0, WB-.48, -.01, .02); [stud(B, e, y, .008, .012, .012) for y in run_(CB+.36, WB-.12, .28) for e in (-.045, .045)]
        for t in (1.7, 3.0, 4.3, 5.6): B.push(L_.frame(g(t), WB-1.3, .01)); B.box(.5, .24, .07, 0, 0, .02, .015, 'grey'); B.cube(.36, .11, .02, 0, 0, .06, 'black'); [B.cube(.03, .05, .03, q*.21, .0, .06, 'dark') for q in (-1, 1)]; B.pop()
        # knees out from the trunk under it
        for a in [lerp(-.25, 2.2, k/6) for k in range(7)]:
            x, z = 3.0*math.sin(a), 37.6+3.0*math.cos(a); e = min([Line(o).at(t) for t in run_(0, Line(o).L, .15)], key=lambda p: abs((math.atan2(p[0], p[1]-37.6)-a+pi) % (2*pi)-pi)); d = math.dist((x, z), e)
            if x > .3 and d > .4: knee(B, (s*x, z), (s*lerp(x, e[0], .86), lerp(z, e[1], .86)), CB, .62, .05, d > .8, .1)
    # the box of its sighting gear on its face: rounded at the corners, its head bevelled, glasses in its cheeks
    q = [(1.72, 42.0), (1.72, 42.95), (1.6, 43.25), (1.3, 43.42), (0, 43.45)]; q = rnd(q, 2); y0, y1 = CB+.55, WB+.42; r = lambda k, y, d=0: [(x*k, y, 42.0+(z-42.0)*k-d) for x, z in whole(q)]
    B.loft([r(.9, y0-.12), r(1, y0), r(1, y1-.28), r(.84, y1)], 'grey', caps=False); [B.prism([(x*k, 42.0+(z-42)*k) for x, z in whole(q)], y, y+.005, 'grey') for k, y in ((.9, y0-.125), (.84, y1))]
    for y, k in ((y0, 1.0), (y1-.28, 1.0), (y1, .84)): B.tube(r(k*1.003, y), .026, 5, 'grey')
    for x in (-.95, 0, .95): B.box(.56, .34, .08, x, y1-.75, 43.42, .02, 'grey'); B.cube(.42, .2, .02, x, y1-.75, 43.47, 'glass'); B.cube(.62, .03, .2, x, y1-.53, 43.52, 'grey')
    for x in (-1.2, -.4, .4, 1.2): knee(B, (x, 42.1), (x, 43.2), y0-.1, .55, .045, True, .08)
    for x in (-.48, .48): strap(pu(B, T(x, 0, 43.44)) and B, .1, 1.9, 0, (y0+y1)/2-.35, 0, .02); B.pop()
    # the walk along either side: rails, a rangefinder on its post, the bulkhead lamp's box sunk in the bridge's wall
    for s in (1, -1):
        w = S_([(4.5, 36.1), (4.5, 40.0), (4.2, 40.8), (3.6, 41.55), (2.75, 41.85)], s); lines_on(B, w, WB, h=1.05, every=.85); rf15(B, s*3.75, WB, 37.6, s*1.35, 2.0)
        voicepipes(B, s*3.1, WB, 37.1, s*pi/2, 2, 1.1); big_glasses(B, s*3.85, WB, 39.9, s*1.2, .1); B.locker(s*3.35, WB, 36.5, .8, .7, .42, s*pi/2, 'grey')


def compass(out):
    """Her compass bridge: plated to the breast, a run of framed windows round its front and sides, a flat roof with a lip, the two shut sights on it."""
    B = P('Compass_Bridge'); B.crease = 34; out.append(B); o = list(WH); f = whole(o); L_ = Line(f); y0 = WB+1.02; h = .56
    B.wall(f, WB-.01, y0, .05); B.wall(f, y0+h, RB-.08, .05); B.tube([(x*1.004, y0-.02, z) for x, z in f], .035, 5, 'grey'); B.tube([(x*1.004, WB+.05, z) for x, z in f], .04, 5, 'grey'); framed(B, L_, y0, h, .62, visor=.17)
    B.wall(outset(f, -.12), y0-.02, y0+h+.02, .012, 'black') if False else None; plated(B, outset(f, .02), WB+.02, y0-.05, .95)
    r = [(x+.16, z+(.14 if z > 40 else -.12 if z < 38 else 0)) for x, z in o]; r[-1] = (0, r[-1][1]); rf_ = mirror(r); B.prism(rf_, RB-.1, RB, 'grey'); B.tube([(x, RB-.05, z) for x, z in rf_], .055, 6, 'grey', closed=True); B.tube([(x*.97, RB+.02, 40+(z-40)*.97) for x, z in rf_], .02, 5, 'grey', closed=True); [B.beam((-2.7, RB+.0, z), (2.7, RB+.0, z), .08, .025, 'grey') for z in (39.0, 40.4, 41.5)]
    B.prism([(x*.985, 40+(z-40)*.985) for x, z in rf_], RB+.001, RB+.016, CLOTH, bottom=False); import mutsu_works as mw; mw.valance(B, rf_, RB-.04, .07, .8)
    # shut across behind, its doors; what stands within
    z = 37.75; B.add([(2.86, WB, z), (-2.86, WB, z), (-2.86, RB-.05, z), (2.86, RB-.05, z)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    for x in (-1.9, 1.9): B.push(T(x, WB+.06, z-.02) @ RY(pi)); B.door(0, 0, 0, 'z+', .68, 1.6); B.pop()
    B.push(T(0, WB+1.35, z-.02) @ RY(pi)); [B.port(x, 0, 0, 'z+', .16) for x in (-.7, .7)]; B.pop(); tb.compass_stand_(B, 0, WB, 41.2); [voicepipes(B, x, WB, 41.75, 0, 3, 1.0) for x in (-1.0, 1.0)]; stand_box(B, 1.9, WB, 40.6, .4, 1)
    for s in (1, -1):                                                                        # the lamp's niche in either side
        B.push(T(s*2.98, WB+.55, 38.9) @ RY(s*pi/2)); B.box(1.0, .66, .06, 0, 0, .0, .02, 'grey'); B.cube(.8, .48, .02, 0, 0, .035, 'black'); [B.cube(.02, .3, .02, a, -.04, .09, 'rail') for a in (-.14, 0, .14)]; B.lathe([(.12, -.18), (.12, .1), (.07, .17), (0, .18)], 0, 0, .07, 'y', 12, 'glass'); B.add([(-.5, .36, .02), (.5, .36, .02), (.42, .3, .3), (-.42, .3, .3)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey'); B.pop()
    shut_sight(B, 1.62, RB, 39.0, .0); sight_arms(B, 1.62, RB, 39.0); sight_arms(B, -1.62, RB+.5, 39.5); B.lathe([(.98, RB), (.98, RB+.5)], -1.62, 0, 39.5, 'y', 40, 'grey'); shut_sight(B, -1.62, RB+.5, 39.5, .0); [B.ring(1.0, .022, -1.62, RB+v, 39.5, 'y', 40, 5, 'grey') for v in (.06, .44)]


# ---- the platforms round the legs -----------------------------------------------------------------------------------------------------------------------
OA = [(0, 27.6), (3.2, 27.6), (4.6, 27.7), (5.0, 28.6), (5.0, 30.2), (4.55, 31.4), (4.1, 33.0), (4.2, 35.0), (4.62, 36.0)]
OB = [(0, 28.7), (3.6, 28.7), (4.9, 29.2), (5.4, 30.3), (5.3, 32.0), (4.7, 33.8), (3.7, 35.2), (2.2, 35.95), (0, 36.0)]
OC = [(0, 29.1), (3.7, 29.1), (5.0, 29.7), (5.5, 31.0), (5.45, 32.8), (4.8, 34.5), (3.6, 35.5), (2.5, 36.0), (2.3, 37.0), (2.15, 38.1), (1.7, 38.85), (.9, 39.25), (0, 39.35)]
OD = [(0, 28.7), (3.3, 28.7), (4.5, 29.3), (4.95, 30.6), (4.8, 32.0), (4.3, 33.2), (4.6, 34.0), (4.9, 35.0), (4.6, 36.2), (3.7, 37.05), (2.6, 37.1), (2.15, 37.6), (2.0, 38.5), (1.6, 39.2), (.85, 39.55), (0, 39.65)]
OW = [(0, 28.5), (3.2, 28.5), (4.5, 29.1), (5.0, 30.6), (4.95, 33.0), (4.7, 35.2), (3.9, 36.9), (2.7, 38.4), (1.6, 39.5), (0, 39.95)]


def tier_a(out):
    B = P('Signal_Deck'); B.crease = 34; out.append(B); o = rnd(OA, 2); deckp(B, o, PA); under(B, [q for q in o if q[1] < 36], PA, .45, SH, 1.05); bulwark(B, o, PA, 1.22, closed=False); legs(B, PA, PB-.05); import mutsu_works as mw; mw.floor_(B, o, PA, 'lino', .95)
    # shut to the block's after wall forward; the cape of plate that slopes from the bridge's roof up to the deck over
    for s in (1, -1):
        for z, a in ((28.9, 1.9), (30.2, 1.6), (33.0, 1.4)): big_glasses(B, s*(4.25 if z < 31 else 3.55), PA, z, s*a, .12)
        fn.lamp110 if False else None; stand_box(B, s*3.6, PA, 34.6, s*pi/2, 1); voicepipes(B, s*2.6, PA, 28.2, pi, 3, 1.1); B.locker(s*2.4, PA, 27.95, 1.0, .7, .42, pi, 'grey'); ladderway(B, s*1.9, 29.0, PA, 31.2, PB, .56) if s < 0 else None
        # the flag lockers either side abaft the block
        B.push(T(s*4.1, PA+.75, 34.0) @ RY(-s*pi/2)); B.box(1.5, 1.1, .4, 0, 0, .1, .02, 'grey'); [B.box(.2, .2, .04, -.6+.24*i, -.38+.25*j, .3, 0, 'black') for i in range(6) for j in range(4)]; B.pop()
        B.tube([(s*5.0, PA+1.2, 28.4), (s*5.0, PA+2.3, 28.3)], .03, 6, 'grey'); B.lathe([(.05, 0), (.11, .06), (.11, .9), (.05, .98), (0, 1.0)], s*5.0, PA+2.0, 28.3, 'y', 12, 'dark')
    n = 14; a = [(x, RB+.02, z) for x, z in [(lerp(-2.95, 2.95, i/n), 37.75) for i in range(n+1)]]; b = [(lerp(-4.0, 4.0, i/n), PB+.25-.0, 35.3+.62*(1-abs(2*i/n-1)**2.2)) for i in range(n+1)]; m = [(lerp(p[0], q[0], .45), lerp(p[1], q[1], .34), lerp(p[2], q[2], .5)) for p, q in zip(a, b)]
    grid(B, [a, m, b], CLOTH, flip=True); grid(B, [[(x, y-.05, z) for x, y, z in r] for r in (a, m, b)], 'grey'); [B.tube([r[i] for r in (a, m, b)], .02, 5, 'grey') for i in range(0, n+1, 2)]; [B.tube(r, .035, 6, 'grey') for r in (a, b)]; [B.tube([a[i], m[i], b[i]], .04, 6, 'grey') for i in (0, n)]


def tier_b(out):
    B = P('Lamp_Deck'); B.crease = 34; out.append(B); o = rnd(OB, 2); deckp(B, o, PB); under(B, o, PB, .42, SH, 1.05); bulwark(B, o, PB, 1.18); legs(B, PB, PC-.05); import mutsu_works as mw; mw.floor_(B, o, PB, 'lino', .95); mw.dodger(B, whole(o), PB+.1, PB+1.18, .055, 1.0)
    for s in (1, -1):
        x, z = 4.35, 30.5; B.lathe([(.62, 0), (.62, .08), (.5, .14), (.5, .7), (.62, .76), (.62, .84), (0, .84)], s*x, PB, z, 'y', 30, 'grey'); fn.lamp110(pu(B, T(s*x, PB+.8, z) @ RY(s*1.35) @ Matrix.Scale(.82, 4)) and B, 0, 0, 0, 0, .06); B.pop()
        tb.lamp_sight(B, s*3.9, PB, 32.9, s*1.3); big_glasses(B, s*2.7, PB, 34.8, s*.5, .1); voicepipes(B, s*1.4, PB, 35.4, 0, 3, 1.1); B.locker(s*3.0, PB, 29.2, 1.0, .7, .42, pi, 'grey'); phone(B, s*1.2, PB+1.3, SH-.4, s*pi/2)
        # the struts from its fore edge up under the nose of the deck over it
        B.tube([(s*2.0, PB+.3, 35.4), (s*1.75, PC-.35, 37.9)], .1, 10, 'grey'); B.tube([(s*3.4, PB+1.1, 34.7), (s*3.9, PC-.3, 34.6)], .05, 8, 'grey')
    ladderway(B, 1.95, 29.6, PB, 31.8, PC, .56)


def tier_c(out):
    B = P('Lookout_Deck'); B.crease = 34; out.append(B); o = rnd(OC, 2); deckp(B, o, PC); under(B, o, PC, .42, SH+.6, 1.05); side_ = cut(o, lambda x, z: z < 36.6); nose = cut(o, lambda x, z: z > 35.9); B.tube([(x, PC+1.2, z) for x, z in []], .02, 5) if False else None
    q = side_; bulwark(B, q, PC, 1.2, closed=False); screen(B, whole(nose), PC-.1, PC+1.92, .7, plates=True); legs(B, PC, PD-.05); import mutsu_works as mw; mw.floor_(B, o, PC, 'lino', .95, SH+.6); [mw.dodger(B, S_(q, s), PC+.1, PC+1.2, .055, 1.0) for s in (1, -1)]
    for s in (1, -1):
        B.tube([(s*nose[0][0], PC-.05, nose[0][1]), (s*nose[0][0], PC+1.92, nose[0][1])], .05, 6, 'grey')
        shut_sight(B, s*4.35, PC, 32.8, s*1.3, .92); sight_arms(B, s*4.35, PC, 32.8, s*1.3, 1.75); big_glasses(B, s*4.5, PC, 30.7, s*1.75, .12); big_glasses(B, s*3.6, PC, 34.9, s*.9, .12); big_glasses(B, s*3.9, PC, 29.7, s*2.4, .12)
        # posts of the awning's height round the nose, that carry the deck over; the pair of great glasses standing in it on a grating
        for x, z in [q for i, q in enumerate(nose) if i % 3 == 1]: B.tube([(s*x*.98, PC+1.9, z), (s*x*.98, PD-.1, z)], .035, 7, 'grey')
        big_glasses(B, s*1.35, PC+.5, 37.9, s*.5, .1); big_glasses(B, s*.45, PC+.5, 38.4, s*.1, .1)
        # the shut hut abreast the after legs, windowed aft and to the side
        h = [(1.6, 29.55), (2.95, 29.55), (2.95, 31.3), (1.6, 31.3)]; q = S_(h, s); B.wall(q, PC, PC+1.05, .05, closed=True); B.wall(q, PC+1.6, PD-.12, .05, closed=True); L_ = Line(q); framed(B, L_, PC+1.05, .55, .62, visor=.12, wipe=3)
        B.push(T(s*2.96, PC+.06, 30.95) @ RY(s*pi/2)); B.pop(); voicepipes(B, s*1.9, PC, 36.9, 0, 2, 1.1)
    B.prism(mirror([(1.95, 36.9), (1.85, 38.0), (1.4, 38.7), (.7, 39.0)]), PC, PC+.5, 'grey', bottom=False); grating(B, -1.6, 1.6, 36.95, 38.6, PC+.51, .22); ladderway(B, -1.9, 33.6, PC, 35.9, PD, .56) if False else ladderway(B, 0.0, 34.0, PC, 36.4, PD, .6)


def tier_d(out):
    B = P('Night_Glass_Deck'); B.crease = 34; out.append(B); o = rnd(OD, 2); deckp(B, o, PD); under(B, o, PD, .4, SH+.7, 1.05); nose = cut(o, lambda x, z: z > 37.05 and x < 2.9); pod = cut(o, lambda x, z: 33.2 < z and x > 2.5 and z < 37.2); aft = cut(o, lambda x, z: z < 33.6 and (z < 33.3 or x < 4.6))
    bulwark(B, aft, PD, 1.2, closed=False); screen(B, whole(nose), PD-.1, PD+2.1, .7, plates=True); legs(B, PD, RG-.1); import mutsu_works as mw; mw.floor_(B, o, PD, 'lino', .95, SH+.7)
    for s in (1, -1):
        p = S_(pod, s); screen(B, p, PD-.1, PD+.5, .7, plates=True); B.tube([(s*nose[0][0], PD-.05, nose[0][1]), (s*nose[0][0], PD+2.1, nose[0][1])], .05, 6, 'grey')
        # the pod's own bowl of plate under the pair of hooded glasses
        m = [(x*.0+lerp(3.6, x, .6), lerp(35.2, z, .6)) for x, z in pod]; grid(B, [[(s*a, PD-.72, b) for a, b in m], [(s*a, PD-.1, b) for a, b in pod]], 'grey', flip=s < 0); B.prism(S_(m, s), PD-.73, PD-.7, 'grey')
        hooded(B, s*4.1, PD, 34.75, s*1.35); hooded(B, s*3.45, PD, 36.2, s*.75)
        for z, x, a in ((30.4, 4.1, 1.7), (31.9, 3.95, 1.5), (29.5, 3.1, 2.6)): big_glasses(B, s*x, PD, z, s*a, .12)
        B.push(T(s*3.0, PD, 33.4) @ RY(s*1.2)); B.lathe([(.8, 0), (.8, 1.25)], ax='y', seg=30, mat='grey', a0=.9, a1=2*pi-.9); B.pop()                               # a half-round screen inboard
        B.lathe([(.76, PD), (.76, PD+1.2), (.7, PD+1.2), (.7, PD+.04), (0, PD+.04)], s*2.75, 0, 32.4, 'y', 28, 'grey'); big_glasses(B, s*2.75, PD+.04, 32.4, s*1.2, .15); voicepipes(B, s*1.3, PD, 38.4, 0, 2, 1.1)
        for x, z in [(4.45, 29.5), (4.75, 31.2), (4.15, 33.3), (2.5, 28.85), (4.65, 35.9), (3.4, 37.0)]: B.tube([(s*x, PD+(1.2 if z < 33.5 else .5), z), (s*x*1.0, AW-.04, z)], .035, 7, 'grey')
    for x, z in whole(nose)[1::3]: B.tube([(x*.98, PD+2.08, z), (x*.98, AW-.05, z)], .032, 7, 'grey')
    big_glasses(B, .5, PD+.9, 38.7, .1, .1); big_glasses(B, -.5, PD+.9, 38.7, -.1, .1); B.prism(mirror([(1.75, 37.6), (1.5, 38.9), (.8, 39.3)]), PD, PD+.9, 'grey', bottom=False); B.push(T(0, PD+1.1, 39.72)); B.box(.4, 1.1, .3, 0, 0, .1, .04, 'grey'); B.box(.5, .1, .42, 0, .6, .12, .03, 'grey'); [B.cube(.3, .02, .02, 0, -.35+.2*k, .26, 'dark') for k in range(4)]; B.pop()
    # the thin awning of plate over it all, dished a little, stiffened under
    w = mirror(rnd(OW, 2)); r = lambda k, y: [(x*k, y, 33.2+(z-33.2)*k) for x, z in w]; B.loft([r(1.0, AW-.04), r(1.0, AW), r(.62, AW+.2), r(.3, AW+.26)], CLOTH); mw.valance(B, w, AW-.03, .2, 1.15); B.prism(w, AW-.05, AW-.04, 'grey'); B.tube(r(1.0, AW-.02), .035, 6, 'grey', closed=True)
    for z in run_(29.6, 38.6, 1.5): x = max((abs(a) for a, b in w if abs(b-z) < .5), default=0)*.95; B.beam((-x, AW-.09, z), (x, AW-.09, z), .05, .09, 'grey')


# ---- the rangefinder's ring, the foretop -------------------------------------------------------------------------------------------------------------------
RZ, RR = 32.7, 4.15
def ring(out):
    B = P('Rangefinder_Ring'); B.crease = 34; out.append(B); N = 72; an = [2*pi*i/N for i in range(N)]; c = lambda a, r: (r*math.sin(a), RZ+r*math.cos(a))
    B.lathe([(1.4, RG-.1), (RR, RG-.1), (RR+.03, RG-.05), (RR, RG), (1.4, RG)], 0, 0, RZ, 'y', N, 'grey'); B.lathe([(RR-.05, RG+.004), (3.55, RG+.004)], 0, 0, RZ, 'y', N, 'deck')
    sc = lambda a: RG-.12-.5*abs(math.sin(a*8))**.75; g = [[(*c(a, RR-.04),) for a in an]]                                          # its skirt, cut in sixteen scallops
    q = an+[2*pi]; grid(B, [[(c(a, RR-.03)[0], sc(a), c(a, RR-.03)[1]) for a in q], [(c(a, RR-.03)[0], RG-.05, c(a, RR-.03)[1]) for a in q]], 'grey'); grid(B, [[(c(a, RR-.07)[0], sc(a), c(a, RR-.07)[1]) for a in q], [(c(a, RR-.07)[0], RG-.05, c(a, RR-.07)[1]) for a in q]], 'grey', flip=True); B.tube([(c(a, RR-.05)[0], sc(a), c(a, RR-.05)[1]) for a in an], .028, 5, 'grey', closed=True)
    for i in range(16): a = 2*pi*i/16; knee(B, c(a, 1.5), c(a, RR-.08), RG-.1, .62, .045, True, .12)
    B.lathe([(3.5, RG), (3.5, RG+.52), (3.42, RG+.52), (3.42, RG+.02)], 0, 0, RZ, 'y', N, 'grey'); B.lathe([(2.75, RG), (2.75, RG+.52), (2.67, RG+.52), (2.67, RG)], 0, 0, RZ, 'y', N, 'grey'); [B.ring(r, .03, 0, RG+.53, RZ, 'y', N, 5, 'grey') for r in (3.46, 2.71)]; [B.beam(((r)*math.sin(a), RG+.03, RZ+r*math.cos(a)), ((r)*math.sin(a), RG+.5, RZ+r*math.cos(a)), .05, .05, 'grey') for r in (3.53, 2.64) for a in [2*pi*k/24 for k in range(24)]]
    B.lathe([(3.34, RG+.03), (3.34, RG+.12), (2.84, RG+.12), (2.84, RG+.03)], 0, 0, RZ, 'y', N, 'dark'); screen(B, [c(a, RR-.06) for a in an][::-1], RG-.05, RG+.82, 1.0, closed=True, plates=True)
    # her ten-metre rangefinder on its carriage at the fore side of the ring, the house for its men, the smaller set beside it
    z = RZ+3.05; B.box(2.2, .32, 1.5, 0, RG+.42, z, .05, 'grey'); [B.lathe([(0, -.1), (.17, -.1), (.17, .1), (0, .1)], x, RG+.24, z+e, 'x', 16, 'dark') for x in (-.85, .85) for e in (-.35, .35)]; B.box(1.5, 1.2, 1.35, 0, RG+1.1, z, .1, 'grey'); arm_rf(B, 0, 32.95, z+.1, 10.4, .37); B.box(1.7, 1.0, 1.1, 0, 32.95, z-.25, .12, 'grey'); [B.box(.34, .3, .1, x, 33.1, z+.62, .02, 'grey') for x in (-.5, .5)]; [B.cube(.22, .18, .02, x, 33.1, z+.68, 'glass') for x in (-.5, .5)]
    for x in (-3.6, -2.2, 2.2, 3.6): B.tube([(x-.06, 32.95, z+.1), (x+.06, 32.95, z+.1)], .47, 22, 'grey'); B.box(.3, .1, .3, x, 33.38, z+.1, .02, 'grey')
    B.push(T(0, RG+.45, RZ+RR+.12)); B.box(.42, 1.1, .3, 0, 0, 0, .04, 'grey'); B.box(.5, .1, .4, 0, .6, 0, .03, 'grey'); B.pop()
    for s in (1, -1):
        big_glasses(B, s*3.75, RG, RZ-.9, s*1.7, .15); big_glasses(B, s*2.9, RG, RZ-2.6, s*2.4, .15) if False else None
        # the signal yard each side: a tapered plate girder with holes through its web, its foot-rope, its stay, the halyards' blocks
        a, b = Vector((s*3.6, RG-.25, RZ-1.5)), Vector((s*9.9, RG+.25, RZ-3.1)); d = (b-a).normalized(); w = math.atan2(d.x, d.z); l = (b-a).length; H = [[(l*t+.1*math.cos(q), .0+.1*math.sin(q)) for q in [2*pi*j/10 for j in range(10)]] for t in (.12, .24, .36, .48)]
        B.push(T(*a) @ RY(w) @ RX(-math.asin(d.y))); B.side([(0, -.3), (0, .3), (l, .08), (l, -.08)], .05, 0, H, mat='grey'); B.beam((0, .3, 0), (0, .08, l), .2, .03, 'grey'); B.beam((0, -.3, 0), (0, -.08, l), .2, .03, 'grey'); [B.cube(.16, .5*(1-t)+.12*t, .03, 0, 0, l*t, 'grey') for t in (.06, .3, .54, .78)]
        for t in (.3, .42, .54, .66, .78, .9): B.lathe([(.035, 0), (.07, -.05), (.07, -.15), (0, -.2)], 0, -.3*(1-t)-.1, l*t, 'y', 8, 'dark')
        B.tube([(0, .3, .2), (0, .95, .2)], .02, 5, 'rail'); B.tube([(0, .95, .2), (0, .8, l*.5), (0, .62, l)], .013, 4, 'rail'); [B.tube([(0, .2*(1-t)+.08, l*t), (0, .88-.26*t, l*t)], .016, 4, 'rail') for t in (.35, .7, 1.0)]; B.lathe([(.1, 0), (.1, .22), (.04, .3), (0, .31)], 0, .1, l-.15, 'y', 10, 'dark'); B.pop()
        B.rod((s*2.2, FA-.3, RZ-2.2), tuple(a.lerp(b, .72)+Vector((0, .15, 0))), .016, 4, 'rail')


FO = [(1.5, 28.4), (1.85, 28.75), (1.95, 29.7), (2.7, 30.2), (2.95, 31.2), (2.85, 32.5), (2.45, 33.5), (2.15, 34.4), (2.0, 36.4), (1.85, 36.85), (0, 36.95)]
FP = [(1.95, 29.95), (2.15, 32.5), (1.95, 33.8), (0, 35.5)]


def foretop(out):
    """The foretop: a flared stool off the ring, the lower storey with its wedge of windows ahead and an open lookouts' bay in either flank, a conical roof, the control storey over it open all round under its own cap."""
    import mutsu_works as mw; B = P('Foretop'); B.crease = 34; out.append(B); o = rnd(FO, 1); f = mirror(o)
    st = [(1.5, 30.4), (2.05, 31.6), (1.95, 33.4), (1.35, 34.5)]; g = lambda k, y: [(x*k, y, 32.4+(z-32.4)*k) for x, z in mirror(rnd(st, 1))]; B.loft([g(.92, RG-.05), g(.8, RG+1.3), g(1.0, FA-.35), g(1.3, FA-.06)], 'grey', caps=False); [B.tube(g(k*1.004, y), .028, 5, 'grey', closed=True) for k, y in ((.92, RG+.05), (.8, RG+1.3), (1.0, FA-.35))]
    for x, z in mirror(rnd(st, 1))[::2]: e = (x*1.02, 32.4+(z-32.4)*1.02); d = (x*1.42, 32.4+(z-32.4)*1.42); knee(B, (x*.98, 32.4+(z-32.4)*.98), d, FA-.08, .75, .045, True, .1)
    for s in (1, -1): B.push(T(s*1.62, 0, 32.4) @ RY(s*pi/2)); B.port(0, RG+1.75, .0, 'z+', .15); B.door(0, RG+.1, -.05, 'z+', .56, 1.35) if s > 0 else None; B.pop(); B.tube([(s*1.0, RG, 29.4), (s*1.0, FA-.05, 29.2)], .06, 8, 'grey')
    B.rungs(-1.35, RG+.1, FA+.0, 29.6, 'z-', .42, .33, .1)
    # its floor and wall
    B.prism(f, FA-.1, FA, 'grey'); B.tube([(x, FA-.04, z) for x, z in f], .05, 6, 'grey', closed=True); y1, y2 = FA+1.15, FA+2.05; k = lambda y: 1.0; bay_ = lambda x, z: 30.0 < z < 33.6 and x > 2.3
    B.wall(f, FA-.05, y1, .045, closed=True); B.tube([(x*1.004, y1, z) for x, z in f], .035, 5, 'grey', closed=True); w = whole(cut(o, lambda x, z: z > 33.3)); L_ = Line(w); framed(B, L_, y1, y2-y1, .78, visor=.0, wipe=2); B.wall(w, y2, y2+.12, .045)
    a = whole([q for q in o if q[1] < 30.25]); bk = [(-x, z) for x, z in reversed([q for q in o if q[1] < 30.25])]+[q for q in o if q[1] < 30.25]; B.wall(bk, y1, y2+.12, .045); plated(B, f, FA, y1-.04, .8, closed=True)
    for s in (1, -1):
        for z in (30.3, 31.2, 32.3, 33.25): x = Line(o).at(Line(o).where(lambda a, b: b >= z))[0]; B.tube([(s*x*.98, y1, z), (s*x*.98, y2+.1, z)], .035, 7, 'grey')
        big_glasses(B, s*2.3, FA, 31.4, s*1.5, .15); big_glasses(B, s*2.2, FA, 32.6, s*1.2, .15); B.push(T(s*1.95, FA+1.6, 29.2) @ RY(s*pi/2)); B.port(0, 0, 0, 'z+', .15); B.pop()
    B.push(T(0, FA+1.6, o[0][1]) @ RY(pi)); [B.port(x, 0, 0, 'z+', .15) for x in (-.9, .9)]; B.door(0, -1.52, 0, 'z+', .6, 1.45); B.pop()
    # the roof over it, sloped up to the storey above
    e = [(x+.14, z+(.12 if z > 36 else -.12 if z < 28.8 else 0)) for x, z in o]; e[-1] = (0, e[-1][1]); E_ = mirror(e); n = len(E_); u = mirror(FP); U_ = Line(u+[u[0]]); mid = lambda q: q; an = [math.atan2(x, z-32.6) for x, z in E_]
    def on_(o_, a):                                                                       # where a ray from the middle leaves an outline
        best = None
        for (ax, az), (bx, bz) in zip(o_, o_[1:]+o_[:1]):
            dx, dz = math.sin(a), math.cos(a); ex, ez = bx-ax, bz-az; det = dx*(-ez)+ex*dz
            if abs(det) < 1e-9: continue
            t = (ax*(-ez)+ex*(az-32.6))/det; v = (dx*(az-32.6)-dz*ax)/det
            if t > 0 and -1e-6 <= v <= 1+1e-6: best = t if best is None else max(best, t)
        return (best or 1)*math.sin(a), 32.6+(best or 1)*math.cos(a)
    y3 = y2+.1; U = [on_(u, a) for a in an]; B.loft([[(x, y3, z) for x, z in E_], [(x, y3+.07, z) for x, z in E_], [(x*1.0, y3+.24, z) for x, z in U]], CLOTH, caps=False); B.prism(E_, y3-.03, y3, 'grey'); B.tube([(x, y3+.03, z) for x, z in E_], .045, 6, 'grey', closed=True); [B.tube([(E_[i][0], y3+.08, E_[i][1]), (U[i][0], y3+.25, U[i][1])], .02, 5, CLOTH) for i in range(0, n, 2)]; mw.valance(B, E_, y3+.02, .1, .9)
    # the control storey
    v = y3+.16; y4 = FB+1.02; B.prism(u, v, FB, 'grey', top=False); [B.tube([(x*1.01, q, 32.6+(z-32.6)*1.01) for x, z in u], .04, 6, 'grey', closed=True) for q in (y3+.3, FB-.02)]; B.prism(u, FB-.05, FB, 'lino'); B.wall(u, v, y4, .045, closed=True); B.tube([(x*1.003, y4, z) for x, z in u], .036, 5, 'grey', closed=True); plated(B, u, v+.05, y4-.05, .85, closed=True)
    for x, z in [U_.at(U_.L*(i+.5)/11) for i in range(11)]: k_ = 1.16; B.tube(bend([(x*.99, y4-.1, 32.6+(z-32.6)*.99), (x*1.0, FR-.35, 32.6+(z-32.6)*1.0), (x*k_, FR-.04, 32.6+(z-32.6)*k_)], .25, 4), .032, 6, 'grey')
    cp = lambda k, y: [(x*k, y, 32.6+(z-32.6)*k) for x, z in u]; B.loft([cp(1.2, FR-.04), cp(1.2, FR+.02), cp(.9, FR+.12), cp(.3, FR+.17)], CLOTH); mw.valance(B, [(x, z) for x, _, z in cp(1.2, 0)], FR-.0, .1, .8); B.lathe([(1.05, FR+.08), (1.05, FR+.3), (.98, FR+.36), (0, FR+.38)], 0, 0, 32.3, 'y', 40, 'grey'); B.ring(1.06, .025, 0, FR+.28, 32.3, 'y', 40, 5, 'grey'); B.tube([(0, FR+.26, 31.4), (-.0, FR+.26, 30.3)], .1, 12, 'grey'); B.box(.3, .24, .3, 0, FR+.26, 30.2, .03, 'grey')
    for s in (1, -1): big_glasses(B, s*1.35, FB, 32.0, s*1.5, .12); big_glasses(B, s*1.25, FB, 33.8, s*.8, .12); big_glasses(B, s*1.0, FB, 30.9, s*2.4, .12)
    B.lathe([(.62, FB), (.62, FB+.85), (.74, FB+.92), (.74, FB+1.0), (0, FB+1.0)], 0, 0, 32.7, 'y', 28, 'grey'); rf15(B, 0, FB, 34.5, 0, 1.6); B.locker(.0, FB, 30.6, 1.0, .6, .4, pi, 'grey')
    # the direction finder's lattice behind it, its loop at its head
    lattice(B, (0, y3+.1, 29.2), (0, 40.6, 29.0), .95, .2, 5, .035, .022, 4, False); [B.ring(.42, .025, 0, 41.05, 29.0, ax, 24, 6, 'grey') for ax in ('x', 'z')]; B.lathe([(.09, 0), (.09, .1), (.04, .2), (0, .2)], 0, 40.55, 29.0, 'y', 10, 'grey')


def tower(out):
    for f in (foot, block, compass, tier_a, tier_b, tier_c, tier_d, ring, foretop): f(out)


if __name__ == '__main__':
    pass


KINDS, SEATS, SHEET, LAMPS, FIT = {}, [], {}, [], {}
VIEWS = {'all': ((-30, 30, 72), (0, 24, 33), 40), 'front': ((0, 26, 90), (0, 25, 33), 24), 'side': ((90, 25, 33), (0, 25, 33), 26), 'aft': ((24, 32, -4), (0, 25, 32), 44), 'low': ((-14, 14, 58), (0, 23, 34), 50), 'block': ((13, 21, 54), (0, 17.5, 38), 44), 'mid': ((-13, 28, 52), (0, 26, 34), 44), 'head': ((-12, 41, 50), (0, 35, 33), 44), 'under': ((10, 21.5, 48), (0, 26, 34), 50)}


def build():
    out = []; tower(out); return out, {}
