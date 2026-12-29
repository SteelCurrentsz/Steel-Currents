"""Steel Currents: Naval Battles. The pagoda of the Fuso, the tallest any ship had, storey by storey. What each of her fifteen
levels is, its shape and what stands on it are read off two pictures the owner gave of detailed models of her tower and of the
ship; how high each deck is and how far it runs ahead and abaft off the photograph of her steaming at her trials, scaled by
her own turrets, funnel and mast in it. Shapes were looked at only: every plate, window and fitting is drawn here.

From below: her conning tower, a great plated drum run back into the house at the tower's foot (levels 1 to 4), the wide walled
gun platform on its head; the signal office (5); the compass bridge (6), glazed right round its front, a wind plate sloped
back from its brow; the lower lookout (7) and the long after deck beside it, a round sight's house and a high-angle director a
side; the searchlight deck (8), a tub for light guns abaft it on two raking legs; the fighting bridge (9); the upper lookout
(10), its after lobes pierced with scuttles; the direction finder's room (11) in a ring of sight tubs, the yards run out aft;
the main sights (12); the gunnery deck (13), her main director's drum on it (14); abaft that, on a trunk of its own, the
eight-metre rangefinder with the air search aerial (15). Metres: x to port, z ahead of her middle, y over her waterline.
Outlines run up her port side, aft forward."""
import mutsu_bridge as mb, nagato_bridge as nb
from mutsu_bridge import *
from nagato_bridge import pat, knees, girder, stair, hatchway
import fine as fn
from ise_bridge import half, rail, wall_, drum, pod

GD, GL, CB, AD, SG, AA, P5, P6, P7, P8, P9, TH = 10.3, 17.2, 20.15, 23.65, 26.85, 29.2, 30.3, 33.65, 36.7, 39.0, 41.3, 46.2
# the 12.7 cm guns' deck; the gun platform (5); compass bridge (6); after deck (7); lamps (8); the light guns' tub aft; 9; 10; 11; 12; 13; the rangefinder's trunk's head
MID = 26.0
HR, PT, D2 = 10.15, 11.65, 12.95                                                           # the deckhouse's roof; the 12.7 cm guns' pits; the deck of the second tier round them
PC = (7.7, 25.4, 2.72)                                                                     # a pit: its middle, how far out and round
DC, DR = 31.6, 3.6                                                                       # her conning tower's drum
G2 = [(2.2, GL, 34.1, .6), (1.95, AA, 18.0, 2.5)]                                               # pairs of 25 mm: on her conning tower, in the tub aft
G1 = (4.2, GL, 24.1, 1.7)                                                                  # a single one in the sponson beside the signal office
HD_ = (4.3, 17.1)                                                                         # her high-angle directors
SL1, SL2 = (3.95, 24.9), (1.75, 30.1)                                                      # lamps: the great one on its bracket, the small one on its cone
Z1, Z2 = 28.7, 24.5                                                                        # her main director; the rangefinder


# ---- what it hangs on ------------------------------------------------------------------------------------------------------------------------------
def mast(y): t = (y-GD)/(P7-GD); return lerp(23.6, 24.6, t), lerp(1.12, .84, t)                   # the thick mast: how far ahead its middle is, how thick
def leg(y): t = (y-GD)/(P7-GD); return lerp(2.75, 1.45, t), lerp(21.2, 22.9, t)                       # the pair abaft it
FT = [(1.55, 27.05), (1.72, 27.2), (1.72, 29.0), (.85, 30.4)]                                   # the plated fore tower
def core(): return mirror([(1.6, 22.4), (1.72, 27.2), (1.72, 29.0), (.85, 30.4)])


def legs(B, y0, y1, fore=True):
    """The mast and the legs between two decks: butts, collars, cables, rungs; the ties from leg to leg."""
    n = 32; r = lambda y, e=0.0: [((mast(y)[1]+e)*math.sin(2*pi*i/n), y, mast(y)[0]+(mast(y)[1]+e)*math.cos(2*pi*i/n)) for i in range(n)]
    B.loft([r(y0), r(y1)], 'grey', caps=False); [B.tube(r(y, .01), .024, 5, 'grey', closed=True) for y in run_(y0+.7, y1-.4, 1.1)]; B.tube(r(y0+.05, .04), .06, 6, 'grey', closed=True)
    for i in range(7): a = 2*pi*(i+.5)/7; p = lambda y: ((mast(y)[1]+.004)*math.sin(a), y, mast(y)[0]+(mast(y)[1]+.004)*math.cos(a)); B.beam(p(y0+.1), p(y1-.1), .1, .02, 'grey')
    for a, w in ((2.2, .05), (2.42, .032), (-2.3, .06), (-2.5, .03)): p = lambda y: ((mast(y)[1]+.06)*math.sin(a), y, mast(y)[0]+(mast(y)[1]+.06)*math.cos(a)); B.tube([p(y0), p(y1)], w, 7, 'dark' if w < .05 else 'grey')
    for s in (1, -1):
        c = lambda y: (s*leg(y)[0], y, leg(y)[1]); B.tube([c(y0), c(y1)], .3, 22, 'grey'); [B.tube([c(y-.07), c(y+.07)], .322, 22, 'grey') for y in run_(y0+.8, y1-.5, 1.5)]; B.tube([c(y0), c(y0+.09)], .4, 22, 'grey')
        ym = lerp(y0, y1, .55); a = c(ym); B.beam(a, (s*mast(ym)[1]*.7, ym, mast(ym)[0]-.3), .1, .17, 'grey')
        B.tube([(c(y)[0]+s*.32*math.sin(.7), y, c(y)[2]-.32*math.cos(.7)) for y in (y0, y1)], .03, 6, 'dark')
    ym = lerp(y0, y1, .55); q = leg(ym); B.beam((-q[0], ym, q[1]), (q[0], ym, q[1]), .1, .16, 'grey')
    if y1-y0 > 2.6: a, b = leg(y0+.3), leg(ym); [B.rod((s*a[0], y0+.35, a[1]), (-s*b[0], ym, b[1]), .032, 6, 'grey') for s in (1, -1)]


def deck_(B, o, y, inner, every=1.05, drop=.6, skip=lambda x, z: False, k=.6, mid=MID, aft=True):
    deckp(B, o, y); knees(B, whole(o), y, inner, every, drop, mid, skip); girder(B, mirror(o), y, k, inner, mid, .26)
    if aft: knees(B, [(-o[0][0], o[0][1]), (o[0][0], o[0][1])], y, inner, every, drop, mid)


def tower(B, y0, y1, win=None, h=.55, vis=.1, ports_=(), door=1):
    """A storey of the fore tower: flat plate folded back at its corners, a row of windows round it, a door aft, scuttles."""
    f = whole(FT); L = Line(f); w = [(y0, y1)] if win is None else [(y0, win-.02), (win+h+.02, y1)]
    for a, b in w: B.wall(f, a, b, .05); [B.tube([(x, y, z) for x, z in outset(f, .014)], r, 5, 'grey') for y, r in ((a+.04, .034), (b-.02, .03))]; b-a > .8 and fn.seams(B, L, a+.06, b-.08, .8, rivet=.22)
    if win is not None: panes(B, f, win, h, .5, vis, 3)
    B.wall([(-1.55, 27.05), (1.55, 27.05)], y0, y1, .05)
    with B.at(T(0, 0, 27.05) @ RY(pi)): B.door(door*.7, y0+.1, .02, 'z+', .62, 1.56); B.port(-door*.8, y0+1.5, .02, 'z+', .15); B.box(.16, .12, .14, door*.7, y0+1.86, .07, .02, 'grey')
    for s in (1, -1):
        for y, z in ports_: B.push(T(s*1.74, y, z) @ RY(s*pi/2)); B.port(0, 0, .01, 'z+', .14); B.pop()
        [B.tube([(s*(1.77+.04*i), y, 27.45+.12*i) for y in (y0+.05, y1-.05)], .028, 6, 'dark') for i in (0, 1)]


# ---- walls with glass in them ----------------------------------------------------------------------------------------------------------------
def panes(B, f, sill, h, step=.56, vis=.0, wipe=3, least=.7, bar=.075):
    """A row of windows set face by face, so that none is ever bent round a corner: a post on each fold, a ledge under them that stands out bright."""
    for p, q in zip(f, f[1:]):
        l = math.hypot(q[0]-p[0], q[1]-p[1])
        if l < least: B.wall([p, q], sill-.01, sill+h+.01, .05); continue
        framed(B, Line([p, q]), sill, h, step, bar, l-bar, visor=vis, wipe=wipe)
    e = outset(f, .035); [B.beam((x, sill-.01, z), (x, sill+h+.01, z), .09, .09, 'grey') for x, z in f]; [B.beam((a[0], sill-.035, a[1]), (b[0], sill-.035, b[1]), .05, .15, 'grey') for a, b in zip(e, e[1:])]; [B.beam((a[0], sill+h+.03, a[1]), (b[0], sill+h+.03, b[1]), .05, .09, 'grey') for a, b in zip(e, e[1:])]


def glazed(B, W, y0, sill, h, step=.5, lip=.17, rise=.55, k=.84, mid=28.0, vis=.12, wipe=3, cap=True, laps=()):
    """The shut front of a level: the wall up to its sill, a row of windows, the head over them, a brow standing out, and the wind plate sloped back from it in flat faces, a bar on every fold."""
    f = whole(W); L = Line(f); t = sill+h; B.wall(f, y0-.02, sill, .05); B.wall(f, t, t+.16, .05); [B.tube([(x, y, z) for x, z in outset(f, d)], r, 5, 'grey') for y, d, r in ((y0+.04, .015, .038), (sill-.02, .02, .034), (t+.03, .02, .028))]; [B.tube([(x, y, z) for x, z in outset(f, .012)], .014, 4, 'grey') for y in laps]
    fn.seams(B, L, y0+.05, sill-.06, .9, rivet=.22); panes(B, f, sill, h, step, vis, wipe); e = outset(f, lip); u = [(x*k, mid+(z-mid)*k) for x, z in f]; a, b = [(x, t+.14, z) for x, z in e], [(x, t+.14+rise, z) for x, z in u]
    B.prism(e, t+.1, t+.15, 'grey'); B.tube(a, .04, 6, 'grey'); grid(B, [a, b], 'grey'); [B.beam(p, q, .06, .035, 'grey') for p, q in list(zip(a, b))[1:-1]]
    if cap: B.add(b, [tuple(range(len(b)))], 'grey')
    return b


def flare_(B, lo, y0, hi, y1, t=.03):
    """Plate that spreads from a wall up to the rim over it: flat faces from fold to fold, both sides of it drawn. `lo` and `hi` are half outlines with as many corners each."""
    a, b = [(x, y0, z) for x, z in whole(lo)], [(x, y1, z) for x, z in whole(hi)]; [grid(B, [[(x, y-q, z) for x, y, z in r] for r in (b, a)], 'grey', flip=q > 0) for q in (0, t)]; [B.beam(p, q, .07, .04, 'grey') for p, q in zip(a, b)]; B.tube(a, .032, 5, 'grey'); B.tube(b, .032, 5, 'grey')


def back(B, w, z, y0, y1, door=0.0, xs=()):
    """The wall across the back of a room, its door and scuttles."""
    B.wall([(-w, z), (w, z)], y0, y1, .05); [B.tube([(-w, y, z-.01), (w, y, z-.01)], .028, 5, 'grey') for y in (y0+.05, y1-.05)]
    with B.at(T(0, 0, z) @ RY(pi)): B.door(door, y0+.1, .02, 'z+', .62, 1.56); B.box(.16, .12, .14, door, y0+1.84, .07, .02, 'grey'); [B.port(x, y0+1.5, .02, 'z+', .15) for x in xs]


def tub_(B, x, z, r, y, h, s, face, el=.12, foot=0.0):
    """A sight's tub standing on a deck: a round plate screen open at its back, the big glasses in it."""
    a = [face-2.45+4.9*i/22 for i in range(23)]; q = [(s*x+r*math.sin(s*t), z+r*math.cos(t)) for t in a]; q = q[::-1] if s < 0 else q; B.wall(q[::-1], y, y+h, .035, both=True) if False else screen(B, q[::-1], y, y+h, .5, gusset=.08); big_glasses(B, s*x, y+.02, z, s*face, el)
    if foot: B.lathe([(0, -foot), (.18, -foot+.02), (r*.6, -foot*.6), (r+.02, -.1), (r+.02, 0), (0, 0)], s*x, y, z, 'y', 26, 'grey')


def sight_(B, s, x, z, r, y, h, face, foot=0.0, arms=.5):
    """A sight's round house: a plated drum with a lid, a port under a brow, an ear out of either side; `foot` carries it down outside the wall it stands at."""
    drum(B, s*x, z, r, y-foot, y+h, 34, (y+.05, y+h*.62), 8); B.lathe([(r, y+h), (r+.05, y+h+.02), (r+.05, y+h+.08), (r*.5, y+h+.2), (0, y+h+.24)], s*x, 0, z, 'y', 34, 'grey')
    if foot: B.lathe([(0, y-foot-.02), (r, y-foot)], s*x, 0, z, 'y', 34, 'grey')
    for a in (0, .9, -.9): pat(B, T(s*x, y+h*.8, z) @ RY(s*face+a), lambda: (B.box(.34, .26, .08, 0, 0, r, .02, 'grey'), B.cube(.23, .15, .02, 0, 0, r+.05, 'glass'), B.box(.42, .03, .15, 0, .15, r+.04, .01, 'grey')))
    for q in (-1, 1): pat(B, T(s*x, y+h*.72, z) @ RY(s*face+q*pi/2), lambda: B.lathe([(.17, r-.1), (.17, r+arms*.8), (.22, r+arms*.82), (.22, r+arms), (.1, r+arms+.03), (0, r+arms+.03)], 0, 0, 0, 'z', 16, 'grey'))
    pat(B, T(s*x, y+.06, z) @ RY(s*face+pi), lambda: B.door(0, 0, r, 'z+', .46, min(1.4, h-.2)))


# ---- levels 1 to 4 ---------------------------------------------------------------------------------------------------------------------------------
def drum_(r, z0=27.7, n=22): return [(r, z0)]+[(r*math.cos(a), DC+r*math.sin(a)) for a in [lerp(0, pi/2, i/n) for i in range(n+1)]]
HB = [(2.5, 22.35), (2.8, 22.65), (2.95, 27.75)]                                                    # the house abaft the drum


DHO = [(2.6, 22.3), (8.3, 21.9), (10.4, 23.9), (10.4, 26.2), (8.4, 32.7), (2.7, 32.7)]                       # the deckhouse: flat sides, sharp corners
def pit_(r, a0=-2.2, a1=2.2, n=26): return [(PC[0]+r*math.cos(a), PC[1]+r*math.sin(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]


def deckhouse(out):
    """What the tower stands in: a deckhouse a deck high, flat sided, railed round its planked roof; on it a second tier that carries each 12.7 cm pair sunk in a pit, its wall cut down to seaward so that the guns can bear."""
    B = P('Bridge_House'); B.crease = 32; out.append(B); y0 = CT0(27)-.05; f = DHO; B.wall([(-x, z) for x, z in f[::-1]], y0, HR, .05); B.wall(f, y0, HR, .05); B.wall([(2.6, 22.3), (-2.6, 22.3)][::-1], y0, HR, .05); B.prism(mirror(f), HR-.06, HR, 'wood'); e = [(x+.05*(1 if x > 3 else 0), z+(.05 if z > 30 else -.05 if z < 22.4 else 0)) for x, z in f]
    for y, r in ((y0+.16, .05), (HR-.05, .05), (y0+1.35, .02)): B.tube([(x, y, z) for x, z in mirror(e)], r, 5, 'grey', closed=True)
    for s in (1, -1):
        for (p, q), ts, ds in zip(zip(f, f[1:]), ((.25, .5, .8), (.5,), (.5,), (.2, .28, .62, .84), (.2, .5, .8)), ((.65,), (), (), (.45,), (.34,))):
            L = Line(S_([p, q], s)); g = lambda t: L.L*(t if s > 0 else 1-t); fn.seams(B, L, y0+.18, HR-.08, 1.15, laps=(), rivet=.26)
            for t in ts:
                with B.at(L.frame(g(t), HR-.62, .02)): B.port(0, 0, 0, 'z+', .16); B.tube([(.24*math.cos(a), .24*math.sin(a), .07) for a in [lerp(.35, pi-.35, i/8) for i in range(9)]], .022, 4, 'grey')
            for t in ds:
                with B.at(L.frame(g(t), y0+.2, .01)): B.door(0, 0, 0, 'z+', .72, 1.6); B.box(.95, .05, .28, 0, 1.72, .12, .012, 'grey')
        with B.at(Line(S_(f[3:5], s)).frame((2.1 if s > 0 else Line(f[3:5]).L-2.1), 0, .01)): jbox(B, 0, y0+1.0, 0, 0); B.box(.34, .3, .18, .5, HR-.55, .08, .02, 'grey')
        with B.at(Line(S_(f[2:4], s)).frame(1.2, 0, .01)): B.rungs(0, y0+.2, HR, 0, 'z+', .42, .33, .12)
        o = [(x-.12*(x > 5), z-(.12 if z > 30 else 0)) for x, z in f[1:]]; lines_on(B, S_(o, s), HR, every=1.25, wires=3)
        # the second tier's wall: from the drum out and round the pit, high within, cut down to seaward, a rolled lip on its edge
        a = pit_(PC[2]); w = [(2.62, 22.4), (5.1, 22.26)]+a+[(5.4, 28.9), (3.55, 29.3)]; hi, lo = D2+.5, PT+.72; top = lambda x, z: hi if x < PC[0]-.9 else lerp(hi, lo, min(1, max(0, (x-PC[0]+.9)/1.5))); w = [w[0]]+[v for p, q in zip(w, w[1:]) for v in ([q] if math.hypot(q[0]-p[0], q[1]-p[1]) < 1 else [(lerp(p[0], q[0], .5), lerp(p[1], q[1], .5)), q])]; q = [(s*x, z) for x, z in w]
        grid(B, [[(x, HR, z) for x, z in q], [(x, top(abs(x), z), z) for x, z in q]], 'grey', flip=s > 0); i_ = [(s*(x+(PC[0]-x)*.018 if x > 5.2 else x), z+(PC[1]-z)*.018) for x, z in w]; grid(B, [[(x, HR, z) for x, z in i_], [(x, top(abs(x), z), z) for x, z in i_]], 'grey', flip=s < 0); B.tube([(x, top(abs(x), z)+.01, z) for x, z in q], .055, 7, 'grey')
        for y in (HR+.06, HR+1.0): B.tube([(x, y, z) for x, z in q], .026, 5, 'grey')
        for x, z in q[3:-2:2]: d = Vector((x-s*PC[0], 0, z-PC[1])).normalized(); B.beam((x+d.x*.02, HR+.05, z+d.z*.02), (x+d.x*.02, top(abs(x), z)-.04, z+d.z*.02), .05, .05, 'grey')
        # the pit: its floor, its ring, the plates that stiffen its wall within
        B.prism([(s*x, z) for x, z in pit_(PC[2]-.03, 0, 2*pi, 44)[:-1]][::s], PT-.06, PT, 'deck'); B.lathe([(1.75, 0), (1.75, .05), (1.6, .07)], s*PC[0], PT-.02, PC[1], 'y', 44, 'grey')
        for t in run_(-1.9, 1.9, .42): x, z = PC[0]+2.66*math.cos(t), PC[1]+2.66*math.sin(t); h = top(x, z)-PT-.08; pat(B, T(s*x, PT, z) @ RY(s*(-pi/2-t)), lambda: web(B, [(0, 0), (.2, 0), (.05, h), (0, h)], .025))
        # the tier's own deck, level with the wall's head, stepped down to the pit by a coaming
        n = [(x, z) for x, z in pit_(PC[2]+.02, 2.2, 2*pi-2.2, 20)]; o = [(5.4, 28.9)]+n+[(5.08, 22.3), (2.65, 22.43), (2.95, 27.7), (3.55, 29.3)]; B.prism([(s*x, z) for x, z in o][::-s], D2-.08, D2, 'deck'); grid(B, [[(s*x, PT-.05, z) for x, z in n], [(s*x, D2, z) for x, z in n]], 'grey', flip=s > 0); B.tube([(s*x, D2+.02, z) for x, z in n], .045, 6, 'grey'); lines_on(B, [(s*x, z) for x, z in n[3:-3]], D2, h=.9, every=.95, wires=2); B.rungs(s*(PC[0]-PC[2]+.06), PT+.05, D2, PC[1], 'x+' if s > 0 else 'x-', .4, .3, .1)
        # on its walls and its decks
        L = Line([(s*5.4, 28.9), (s*3.55, 29.3)][::s]); pat(B, L.frame(L.L*.5, HR+.1, .02), lambda: B.door(0, 0, 0, 'z+', .66, 1.6)); steam(B, [(s*4.75, HR, 29.2), (s*4.75, D2-.1, 29.2)], .09, .12, 1.2, sec=10); pat(B, L.frame(L.L*.86, HR+1.9, .02), lambda: jbox(B, 0, 0, 0, 0))
        for x, z, a_ in ((6.0, 29.7, s*.2), (9.6, 28.3, s*1.27)): B.locker(s*x, HR, z, .8, .7, .42, a_, 'grey')
        mushroom(B, s*3.95, HR, 32.0, .28, .7); mushroom(B, s*7.9, HR, 30.0, .24, .65); ladderway(B, s*4.6, 30.4+.2, HR, 28.4, D2, .54) if False else B.rungs(s*4.35, HR+.1, D2, 29.13, 'z+', .42, .33, .13); B.locker(s*3.4, D2, 24.2, .8, .7, .42, s*pi/2, 'grey'); voicepipes(B, s*3.15, D2, 26.4, s*pi/2, 3, 1.05); ladderway(B, s*6.4, 20.1, CT0(20.1), 21.92, HR, .6)
    # the drum's own foot shuts the gap between the two halves of the front wall


def foot(out):
    B = P('Bridge_Foot'); B.crease = 32; out.append(B); y0 = CT0(24)-.05; top = GL-.1; f = HB; B.wall(whole(f), y0, top, .05); L_ = Line(f); back(B, 2.5, 22.35, GD, top, .0, ()); B.wall([(-2.5, 22.35), (2.5, 22.35)], y0, GD, .05)
    for y, r in ((GD+.06, .05), (12.6, .024), (14.9, .024), (top-.05, .035)): B.tube([(x, y, z) for x, z in outset(whole(f), .012)], r, 5, 'grey')
    with B.at(T(0, 0, 22.35) @ RY(pi)): [B.port(x, y, .02, 'z+', .16) for x in (-1.6, 1.6) for y in (11.9, 14.3, 16.0)]; pat(B, T(-1.3, 13.1, 0), lambda: louvre(B, .8, .6)); [strap(B, .12, 6.6, x, 13.8, 0, .02) for x in (-.8, .8)]; B.rungs(.0, 12.4, top-.3, .02, 'z+', .42, .33, .13)
    for s in (1, -1):
        L = Line(S_(f, s)); g = lambda t: t if s > 0 else L.L-t; fn.seams(B, L, GD+.1, top-.1, 1.05, laps=(), rivet=.28)
        for t, y in ((1.6, 14.2), (3.0, 14.2), (4.8, 14.2), (6.0, 14.2), (2.2, 16.2), (5.4, 16.2)): pat(B, L.frame(g(t), y, .02), lambda: B.port(0, 0, 0, 'z+', .16))
        pat(B, L.frame(g(2.6), GD+.1, .01), lambda: None); pat(B, L.frame(g(2.6), D2+.1, .01), lambda: B.door(0, 0, 0, 'z+', .7, 1.65)); pat(B, L.frame(g(5.6), 13.9, .01), lambda: louvre(B, .8, .7)); pat(B, L.frame(g(4.4), 13.9, .02), lambda: jbox(B, 0, 0, 0, 0)); [pat(B, L.frame(g(t), 15.6, .02), lambda: jbox(B, 0, 0, 0, 0)) for t in (3.5, 5.9)]
        steam(B, [(s*3.06, y0, 27.2), (s*3.06, 16.6, 27.2)], .11, .15, 1.3); steam(B, [(s*3.04, y0, 26.8), (s*3.04, 16.2, 26.8)], .06, .09, 1.3, sec=8); pat(B, T(s*2.9, 0, 23.9) @ RY(s*pi/2), lambda: B.rungs(0, GD+.3, top-.2, .0, 'z+', .42, .33, .13))
        # hoses hung in coils on the wall
        hosecoil(B, s*2.99, 14.6, 25.6, s*pi/2); hosecoil(B, s*2.99, 14.6, 25.0, s*pi/2)
        # the raking leg: a round tube from the deck up to the after deck's outer corner under the director, a strut ahead of it
        a, b = (s*4.45, D2, 22.95), (s*5.05, AD-1.0, 16.7); B.tube([a, b], .3, 24, 'grey'); m = lambda t: tuple(lerp(u, v, t) for u, v in zip(a, b)); [B.tube([m(t-.008), m(t+.008)], .33, 24, 'grey') for t in (.12, .36, .62, .88)]; B.lathe([(.43, 0), (.43, .06), (.34, .2)], a[0], D2, a[2], 'y', 20, 'grey'); B.lathe([(.36, -.24), (.6, -.03), (.6, 0)], b[0], b[1], b[2], 'y', 20, 'grey')
        # the tapered trunk of plate under the wing gallery, narrow at its foot
        r = lambda hw, hl, y, zc, xc: [(s*(xc+u*hw), y, zc+v*hl) for u, v in ((-1, -.6), (-.6, -1), (.6, -1), (1, -.6), (1, .6), (.6, 1), (-.6, 1), (-1, .6))][::s]; R_ = [r(.3, .34, D2, 22.95, 3.6), r(.34, .42, D2+.7, 22.6, 3.7), r(.7, 1.5, WG-.62, 20.9, 3.35), r(.75, 1.55, WG-.42, 20.9, 3.35)]; B.loft(R_, 'grey', caps=False)
        [B.beam(p, q, .06, .04, 'grey') for A_, C_ in zip(R_, R_[1:]) for p, q in zip(A_, C_)]; [B.tube(q, .03, 5, 'grey', closed=True) for q in R_[1:3]]; B.lathe([(.55, 0), (.55, .05), (.3, .2)], s*3.6, D2, 22.95, 'y', 18, 'grey'); [(B.lathe([(q_, 0), (q_, .02), (0, .021)], s*xx, yy, zz, 'x' if s > 0 else '-x', 18, 'black'), B.ring(q_, .03, s*(xx+.01), yy, zz, 'x', 18, 5, 'grey')) for q_, xx, yy, zz in ((.3, 4.03, 15.75, 21.35), (.22, 4.07, 14.7, 21.95))]
    # -- her conning tower: the drum, thicker by a lap below, its rows of rivets, rungs, scuttles and slits
    C = P('Control_Tower'); C.crease = 32; out.append(C); y0 = CT0(DC)-.1; lap = 12.5; lo, hi = drum_(DR), drum_(DR-.05)
    C.wall(whole(lo), y0, lap, .05); C.wall(whole(hi), lap-.02, CTH, .05); C.wall([(-DR, 27.7), (DR, 27.7)], y0, CTH, .05); C.prism(whole(hi)+[], CTH-.05, CTH, 'grey'); j_ = [(x, z) for x, z in outset(whole(hi), .2)]; C.wall(outset(whole(hi), .02), CTH-.62, CTH-.5, .03, 'black') if False else None; C.prism(j_, CTH-.48, CTH-.02, 'grey'); [C.tube([(x, v, z) for x, z in j_], .035, 5, 'grey') for v in (CTH-.48, CTH-.03)]; C.tube([(x, CTH-.56, z) for x, z in outset(whole(hi), .015)], .05, 4, 'black')
    for o, y, r in ((lo, y0+.16, .06), (lo, 9.9, .028), (lo, lap, .035), (hi, 14.6, .016)): C.tube([(x, y, z) for x, z in outset(whole(o), .016)], r, 6, 'grey')
    L = Line(whole(lo)); H = Line(whole(hi)); n = 18
    for i in range(1, n):
        with C.at(L.frame(L.L*i/n, 0, .006)): strap(C, .15, lap-y0-.4, 0, (lap+y0+.3)/2, -.01, .022); [stud(C, e, y, .012, .014, .014) for y in run_(y0+.4, lap-.15, .3) for e in (-.05, .05)]
    for i in range(1, n-4):
        with C.at(H.frame(H.L*i/(n-4), 0, .006)): strap(C, .13, CTH-lap-.3, 0, (CTH+lap)/2, -.01, .018); [stud(C, e, y, .01, .012, .012) for y in run_(lap+.2, CTH-.3, .3) for e in (-.045, .045)]
    for i in range(13): pat(C, H.frame(lerp(3.6, H.L-3.6, i/12), CTH-1.0, .0), lambda: (C.box(.56, .3, .16, 0, 0, .04, .03, 'grey'), C.cube(.42, .1, .03, 0, 0, .125, 'black'), C.box(.66, .04, .2, 0, .19, .1, .012, 'grey')))
    for t, y in [(t, 11.6) for t in (4.6, 6.6, 7.4, L.L-7.4, L.L-6.6, L.L-4.6)]+[(t, 9.0) for t in (5.4, 7.0, L.L-7.0, L.L-5.4)]+[(2.2, 13.8), (L.L-2.2, 13.8)]: pat(C, L.frame(t, y, .02), lambda: C.port(0, 0, 0, 'z+', .17))
    pat(C, L.frame(L.L/2-.5, 0, .02), lambda: C.rungs(0, y0+.5, GL-.2, 0, 'z+', .44, .33, .13)); [pat(C, L.frame(t, y0+.35, .02), lambda: C.door(0, 0, 0, 'z+', .7, 1.65)) for t in (1.6, L.L-1.6)]; [steam(C, [tuple(L.frame(t, y, d) @ Vector((0, 0, 0))) for y, d in ((y0, .14), (15.7, .14), (15.85, .02))], .1, .13, 1.5, sec=10) for t in (5.9, L.L-5.9)]
    # the platform on its head and right back round the signal office, walled in flat lengths, a deep dark lip under it
    o = O5_; inn = mirror([(2.9, 27.3), (3.55, 27.8)]+[(DR*math.cos(a), DC+DR*math.sin(a)) for a in (.0, .4, .8, 1.2)]); deckp(C, o, GL); knees(C, whole(o), GL, inn, .95, .75, 30.5); girder(C, mirror(o), GL, .55, inn, 30.5, .26); w = [(x*.975, 30.5+(z-30.5)*.975) for x, z in o]; C.wall(whole(w), GL-.3, GL-.08, .03); C.tube([(x, GL-.3, z) for x, z in whole(w)], .035, 5, 'grey')
    # its wall leans out from foot to head, flat between sharp corners
    f = whole(o); a, b = [(x, GL-.1, z) for x, z in f], [(x*1.05, GL+1.12, 30.5+(z-30.5)*1.035) for x, z in f]; grid(C, [a, b], 'grey', flip=True); grid(C, [[(x*.992, y, 30.5+(z-30.5)*.992) for x, y, z in q] for q in (a, b)], 'grey'); C.tube(b, .045, 6, 'grey'); C.tube(a, .035, 5, 'grey'); K_ = Line(f)
    for t in run_(.35, K_.L-.35, .85): x, z = K_.at(t); C.beam((x*.985, GL, 30.5+(z-30.5)*.985), (x*1.035, GL+1.08, 30.5+(z-30.5)*1.022), .05, .09, 'grey')
    A = P('Signal_Gallery'); A.crease = 32; out.append(A); g_ = OG; inn = mirror(HB); deckp(A, g_, GL)
    for s in (1, -1):
        rail(A, g_[1:], GL, s, every=.8); [A.beam((s*2.9, GL-.2, z), (s*4.95, GL-.16, z), .09, .18, 'grey') for z in (23.4, 25.0, 26.6, 28.1)]; A.beam((s*4.95, GL-.14, 23.0), (s*4.95, GL-.14, 28.4), .08, .14, 'grey')
        for z in (23.6, 26.0): A.tube([(s*4.9, D2, z), (s*4.9, GL-.1, z)], .055, 9, 'grey'); A.lathe([(.16, 0), (.16, .04), (.07, .08)], s*4.9, D2, z, 'y', 12, 'grey')
        A.rod((s*4.9, D2+.1, 23.6), (s*4.9, GL-.3, 26.0), .035, 6, 'grey'); A.rod((s*4.9, D2+.1, 26.0), (s*4.9, GL-.3, 23.6), .035, 6, 'grey'); x, _, z, _ = G1; A.lathe([(.55, 0), (.55, .05), (.44, .06), (0, .06)], s*x, GL-.02, z, 'y', 26, 'grey'); A.locker(s*3.45, GL, 23.5, .7, .6, .4, s*pi/2, 'grey')
        ladderway(A, s*3.75, 28.0, D2, 25.7, GL, .54); hatchway(A, s*3.75, 25.6, 26.8, GL, .6, 'aft')
        x, _, z, _ = G2[0]; C.lathe([(1.0, 0), (1.0, .05), (.86, .06), (0, .06)], s*x, GL-.02, z, 'y', 36, 'grey'); C.locker(s*3.85, GL, 31.6, 1.0, .75, .46, s*pi/2, 'grey'); C.locker(s*.75, GL, 36.7, .9, .7, .44, 0, 'grey'); voicepipes(C, s*1.1, GL, 32.1, 0, 3, 1.1); mushroom(C, s*2.9, GL, 32.0, .28, .8)
    lines_on(A, [(-3.1, 21.75), (3.1, 21.75)], GL, every=.9, wires=3) if False else None; sight95(C, 0, GL, 36.4, 0); C.lathe([(.62, 0), (.62, .3), (.7, .34), (.7, .4), (.3, .5), (0, .52)], 0, GL, 33.4, 'y', 30, 'grey')


OG = [(2.9, 22.9), (5.0, 22.9), (5.0, 28.5), (4.5, 29.1), (3.4, 29.1)]                                    # the railed gallery beside her signal office
CT0 = None                                                                                 # her forecastle deck, told by fuso.py
CTH = 16.75                                                                                # the drum's head
WG = GL                                                                                    # the wing galleries' floor
O5_ = [(3.2, 28.5), (4.5, 29.2), (5.0, 31.0), (4.95, 34.0), (2.5, 37.4)]


# ---- the signal office and the compass bridge -------------------------------------------------------------------------------------------------------------
R5 = [(2.5, 21.6), (2.85, 21.9), (3.0, 26.6), (3.0, 29.4), (1.2, 31.9)]
W6 = [(4.1, 26.9), (4.15, 29.0), (1.5, 33.1)]
O6_ = [(2.4, 22.6), (4.3, 22.8), (4.6, 24.0), (4.6, 26.35), (4.14, 26.9)]
WGO = [(1.9, 17.7), (3.9, 17.75), (4.25, 18.3), (4.28, 20.35), (4.98, 20.95), (5.2, 21.6), (5.15, 22.2), (4.7, 22.8), (3.1, 22.8)]                # the wing galleries abreast the mast


def compass(out):
    """The signal office under her compass bridge, the bridge itself, the wing galleries abaft it on two floors."""
    B = P('Compass_Bridge'); B.crease = 32; out.append(B); f = whole(R5); B.wall(f, GL, CB-.08, .05); back(B, 2.5, 21.6, GL, CB-.1, .9, (-1.2,)); L = Line(f); fn.seams(B, L, GL+.05, CB-.5, .95, rivet=.24); [B.tube([(x, y, z) for x, z in outset(f, .012)], r, 5, 'grey') for y, r in ((GL+.05, .04), (CB-.45, .024))]
    for s in (1, -1):
        L_ = Line(S_(R5, s)); g = lambda t: t if s > 0 else L_.L-t; [pat(B, L_.frame(g(t), GL+2.1, .02), lambda: B.port(0, 0, 0, 'z+', .16)) for t in (1.4, 3.2, 4.6, 6.0, 7.4, 8.8, 9.6)]; [pat(B, L_.frame(g(t), GL+.1, .01), lambda: B.door(0, 0, 0, 'z+', .66, 1.6)) for t in (2.3, 6.7)]; pat(B, L_.frame(g(5.4), GL+1.1, .01), lambda: louvre(B, .7, .6)); extinguisher(B, s*3.08, GL+.7, 28.6, s*pi/2)
    # the bridge: its floor stands out over the office on plate knees, a boxed wing either side
    o = O6_+[(4.18, 29.02), (1.52, 33.14)]; inn = mirror(R5); deckp(B, o, CB); knees(B, whole(o), CB, inn, .95, .5, 27.5); girder(B, mirror(o), CB, .7, inn, 27.5, .22); sl, h = CB+1.12, .82
    b = glazed(B, W6, CB, sl, h, .56, .05, AD-.1-(sl+h+.14), .9, 28.6, .0, 3); back(B, 4.1, 26.9, CB, AD-.12, 3.2, (-1.5, 0, 1.2)); pat(B, T(-3.2, 0, 26.9) @ RY(pi), lambda: B.door(0, CB+.1, .02, 'z+', .64, 1.58))
    for s in (1, -1):
        w = [(4.12, 27.0), (5.0, 27.1), (5.15, 27.5), (5.15, 28.6), (4.75, 29.1), (4.1, 29.12)]; g = S_(w, s); B.prism(g, CB-.42, CB-.02, 'grey'); screen(B, g, CB-.42, CB+1.0, .6); B.tube([(x, CB-.42, z) for x, z in g], .035, 5, 'grey'); B.box(.5, .42, .5, s*4.7, CB+1.2, 28.2, .03, 'grey'); [B.cube(.02, .2, .28, s*4.96, CB+1.22, 28.2, 'glass')]; B.lathe([(.16, 0), (.16, .5), (.1, .54), (0, .55)], s*4.7, CB-.4, 28.2, 'y', 14, 'grey')
        wall_(B, [(4.3, 22.82), (4.6, 24.0), (4.6, 26.4)], CB, 1.05, s, .7); rf15(B, s*4.1, CB, 25.5, s*1.57); big_glasses(B, s*4.0, CB, 24.2, s*1.75, .12); stand_box(B, s*2.7, CB, 25.9, s*pi/2, 1); voicepipes(B, s*2.0, CB, 32.0, s*.5, 2, 1.0); [big_glasses(B, s*x, CB, z, s*a, .12) for x, z, a in ((3.2, 29.6, 1.0), (2.2, 31.2, .7))]; B.tube([(s*4.3, CB, 24.4), (s*4.2, AD-.1, 24.4)], .06, 9, 'grey')
        stair(B, s*3.6, 25.2 if False else 26.9-1.2, GL, 23.9, CB, .54) if False else ladderway(B, s*3.6, 26.2, GL, 24.2, CB, .54); hatchway(B, s*3.6, 24.1, 25.2, CB, .6, 'aft')
    tb.compass_stand_(B, 0, CB, 31.3)
    # the chart house abaft it
    c = [(1.75, 21.7), (2.35, 22.0), (2.35, 26.3)]; B.prism(mirror(c), CB, AD-.1, 'grey', top=False, bottom=False); [B.tube([(x*1.004, y, z) for x, z in mirror(c)], .028, 5, 'grey', closed=True) for y in (CB+.05, AD-.4)]; lit(B, c[1], c[2], CB+1.55, 1.2, .15, skip=(1,)); doors(B, c[1], c[2], CB+.1, (.42,), .64, 1.58); fn.seams(B, Line(whole(c)), CB+.06, AD-.42, 1.0, rivet=.28)
    # the wing galleries: a walled floor, an open slot to look out of, a second walled floor over it
    A = P('Bridge_Wings'); A.crease = 32; out.append(A); inn = mirror([(2.3, 20.2), (2.4, 23.0), (2.0, 24.0)]); c = WGO; y2 = CB
    for y, hh in ((WG, 1.36), (y2, 1.3)):
        deckp(A, c, y); knees(A, whole(c), y, inn, 1.0, .5, 21.5); girder(A, mirror(c), y, .6, inn, 21.5, .22); [wall_(A, c, y, hh, s, .75) for s in (1, -1)]; w = [(x*.985, 21+(z-21)*.985) for x, z in c]; A.wall(whole(w), y-.45, y-.06, .03); A.tube([(x, y-.45, z) for x, z in whole(w)], .04, 5, 'grey')
    lines_on(A, [(-1.85, 17.75), (1.85, 17.75)], WG, every=.8, wires=3); lines_on(A, [(-1.85, 17.75), (1.85, 17.75)], y2, every=.8, wires=3); q = Line(whole(c))
    for t in run_(.3, q.L-.3, 1.5): x, z = q.at(t); A.tube([(x*.98, WG+1.3, 21+(z-21)*.98), (x*.98, y2-.1, 21+(z-21)*.98)], .04, 8, 'grey')
    for s in (1, -1):
        [big_glasses(A, s*x, WG, z, s*a, .1) for x, z, a in ((4.5, 21.7, 1.5), (3.5, 18.5, 2.6))]; [big_glasses(A, s*x, y2, z, s*a, .14) for x, z, a in ((4.45, 22.1, 1.3), (3.55, 18.45, 2.4))]; sight95(A, s*4.3, y2, 21.2, s*1.6); A.locker(s*2.9, WG, 21.9, .8, .7, .42, s*2.8, 'grey'); voicepipes(A, s*2.6, WG, 20.9, s*pi/2, 2, 1.05); ladderway(A, s*2.9, 18.4, WG, 20.1, y2, .5); hatchway(A, s*2.9, 20.2, 19.1, y2, .56, 'fore'); A.locker(s*3.75, WG, 19.6, .7, .6, .4, s*pi/2, 'grey')
    legs(A, GL, AD-.1)


# ---- level 7, the after deck ---------------------------------------------------------------------------------------------------------------------------
O7_ = half([(2.7, 15.7), (4.9, 15.75), (5.7, 16.5), (5.75, 17.8), (5.0, 19.3), (4.75, 20.6), (4.95, 22.2), (4.55, 23.6), (4.3, 26.0), (3.5, 27.8), (3.3, 29.4)])
W7 = [(2.35, 26.9), (2.65, 27.3), (2.65, 28.8), (1.1, 31.4)]
O8 = [(2.6, 26.4), (3.25, 27.0), (3.25, 29.5), (1.4, 32.6)]                              # the lamp deck forward, over the lower lookout
O8A = [(1.7, 21.6), (2.9, 21.8), (3.1, 23.6), (2.6, 26.4)]                                        # its narrow part aft


def after_deck(out):
    B = P('Gun_Platform'); B.crease = 32; out.append(B); fin = mirror([(2.6, 16.6), (2.6, 21.0), (2.35, 26.3), (3.0, 28.0), (2.7, 31.0)]); o = O7_; deckp(B, o+[(1.45, 32.55)], AD); [rail(B, [(3.25, 29.5), (1.45, 32.5), (.02, 32.5)], AD, s, every=.7) for s in (1, -1)]; knees(B, whole(o), AD, fin, 1.0, .7, 22.5, lambda x, z: z > 27.0 or z < 16.5); girder(B, mirror(o), AD, .55, fin, 22.5, .26); [B.beam((-2.55, AD-.3, z), (2.55, AD-.3, z), .1, .4, 'grey') for z in (16.6, 18.0, 19.4, 20.8)]
    [wall_(B, [p for p in o if p[0] > 2.75], AD, 1.12, s, .8) for s in (1, -1)]; v = [(2.72, 15.7)]+[p for p in o if p[0] > 2.75 and p[1] < 19.8]; [(B.wall(S_(v, s) if s > 0 else S_(v, s), AD-1.0, AD-.05, .05), [B.tube([(x, y, z) for x, z in S_(v, s)], .035, 5, 'grey') for y in (AD-1.0, AD-.05)], fn.seams(B, Line(S_(v, s)), AD-.96, AD-.1, .8, laps=(), rivet=.22)) for s in (1, -1)]; B.prism(mirror(v+[(2.6, 20.2)]), AD-1.0, AD-.95, 'grey'); [B.wall([(s*v[-1][0], v[-1][1]), (s*2.6, 20.2)][::-s], AD-1.0, AD-.08, .05) for s in (1, -1)]; B.wall([(2.6, 20.2), (-2.6, 20.2)][::-1], AD-1.0, AD-.08, .05); screen(B, [(-2.72, 15.7), (2.72, 15.7)], AD-1.0, AD+1.12, .8); legs(B, AD, SG-.1)
    # the lower lookout: tall flat plates, its windows, the brow over them that is the lamp deck's rim
    f = whole(W7); L = Line(f); sl, h = AD+1.22, .92; B.wall(f, AD-.02, sl, .05); B.wall(f, sl+h, SG-.28, .05); [B.tube([(x, y, z) for x, z in outset(f, d)], r, 5, 'grey') for y, d, r in ((AD+.05, .015, .036), (sl-.02, .02, .034), (AD+.65, .012, .014), (sl+.46, .03, .024))]; fn.seams(B, L, AD+.05, sl-.06, .85, rivet=.22); panes(B, f, sl, h, .6, .0, 3); back(B, 2.35, 26.9, AD, SG-.1, -.9, (.9,)); flare_(B, W7, sl+h+.06, [(x*.99, z-.02) for x, z in O8], SG-.08)
    # the shut rooms abaft it round the mast
    r = [(1.5, 21.0), (2.1, 21.4), (2.1, 25.2)]; B.prism(mirror(r), AD, SG-.1, 'grey', top=False, bottom=False); [B.tube([(x*1.005, y, z) for x, z in mirror(r)], .028, 5, 'grey', closed=True) for y in (AD+.05, AD+1.3, SG-.16)]; fn.seams(B, Line(whole(r)), AD+.06, SG-.16, .95, rivet=.26); lit(B, r[1], r[2], AD+1.6, 1.1, .15, skip=(1,)); doors(B, r[1], r[2], AD+.1, (.5,), .64, 1.58); pat(B, T(0, 0, 21.0) @ RY(pi), lambda: (B.door(.6, AD+.08, .02, 'z+', .64, 1.6), pat(B, T(-.6, AD+1.5, 0), lambda: louvre(B, .7, .6))))
    for s in (1, -1):
        # the round sight's house let into the wall, its lid, slots and door
        x, z = 4.15, 21.1; drum(B, s*x, z, 1.24, AD, AD+2.05, 46, (AD+.62, AD+1.25), 10); B.lathe([(1.24, AD+2.05), (1.32, AD+2.08), (1.32, AD+2.16), (1.1, AD+2.24), (0, AD+2.3)], s*x, 0, z, 'y', 46, 'grey'); [pat(B, T(s*x, AD+1.66, z) @ RY(s*a), lambda: (B.box(.44, .28, .1, 0, 0, 1.24, .02, 'grey'), B.cube(.32, .16, .02, 0, 0, 1.3, 'glass'), B.box(.52, .04, .18, 0, .17, 1.28, .01, 'grey'))) for a in (.5, 1.2, 1.9)]; pat(B, T(s*x, AD+.06, z) @ RY(-s*1.7), lambda: B.door(0, 0, 1.24, 'z+', .54, 1.45)); B.lathe([(.16, 0), (.16, .26), (.24, .3), (.24, .42), (0, .48)], s*(x-.3), AD+2.26, z-.2, 'y', 14, 'grey')
        # her high-angle director at the quarter
        x, z = HD_; drum(B, s*x, z, 1.12, AD, AD+.42, 44, (), 10); B.lathe([(1.12, AD+.42), (1.24, AD+.45), (1.24, AD+.52), (0, AD+.52)], s*x, 0, z, 'y', 44, 'grey'); ha_director(B, s*x, AD+.5, z, s*1.7)
        # her side light in its painted box
        x, z = 4.72, 23.3; B.push(T(s*x, AD+.5, z) @ RY(s*(pi/2+.24))); m = 'red' if s > 0 else 'blue'; B.box(1.2, .9, .05, 0, 0, .03, .01, m); B.box(1.25, .06, .34, 0, .45, .17, .012, 'grey'); B.box(1.25, .06, .34, 0, -.45, .17, .012, 'grey'); B.box(.05, .9, .34, .6*s, 0, .17, .012, 'grey'); B.lathe([(.12, -.24), (.14, -.2), (.14, .2), (.08, .24), (0, .25)], .1, 0, .2, 'y', 14, 'glass'); [B.cube(.5, .03, .03, .1, v, .36, 'grey') for v in (-.12, .12)]; B.pop()
        big_glasses(B, s*3.75, AD, 26.2, s*1.6, .12); big_glasses(B, s*3.2, AD, 27.6, s*1.4, .12); B.locker(s*3.4, AD, 18.9, .9, .8, .44, s*1.8, 'grey'); B.locker(s*2.2, AD, 16.2, 1.0, .8, .44, pi, 'grey'); voicepipes(B, s*2.25, AD, 23.0, s*pi/2, 3, 1.05); hosereel(B, s*3.1, AD, 17.4, s*2.0, .32, .5); B.locker(s*3.75, AD, 25.0, .8, .7, .42, s*pi/2, 'grey')
        stair(B, s*2.9, 22.4, CB, 24.3, AD, .54)
        # the great lamp's round stand, held out over this deck on a post and a bracket
        x, z = SL1; y = SG-.35; B.lathe([(0, -.62), (.2, -.6), (.5, -.3), (.86, -.12), (.9, -.08), (.9, 0), (0, 0)], s*x, y, z, 'y', 32, 'grey'); B.ring(.92, .03, s*x, y-.03, z, 'y', 32, 5, 'grey'); B.tube([(s*x, AD, z), (s*x, y-.5, z)], .13, 12, 'grey'); B.beam((s*2.6, y-.14, z), (s*(x-.6), y-.14, z), .34, .2, 'grey'); lines_on(B, ring_of(s*x, z, .86, -.4 if s > 0 else pi-1.4, 1.4+.0 if s > 0 else pi+.4, 10), y, h=.8, every=.6, wires=2); B.lathe([(.4, 0), (.4, .06), (.26, .1), (.26, .4), (.4, .46), (.4, .52), (0, .52)], s*x, y, z, 'y', 24, 'grey')


AAO = [(1.6, 16.1), (2.9, 16.25), (3.55, 17.2), (3.45, 19.6), (2.2, 20.9)]                             # the light guns' tub abaft the mast
def lamp_deck(out):
    """The searchlight deck: a wall round its fore part, the small lamps on their cones; the tub for a pair of light guns a side abaft the mast, on the raking legs' heads."""
    A = P('Lamp_Deck'); A.crease = 32; out.append(A); o = O8A+O8[1:]; inn = mirror([(1.6, 21.0), (2.1, 21.4), (2.1, 25.0), (2.35, 27.0), (2.75, 29.6), (1.8, 31.3)]); deckp(A, o, SG); knees(A, whole(O8A), SG, inn, .9, .45, 25.0); [wall_(A, O8+[(.02, 32.6)], SG, 1.0, s, .72) for s in (1, -1)]; [rail(A, O8A, SG, s) for s in (1, -1)]; legs(A, SG, P5-.1); tower(A, SG, P5-.1, None, ports_=((SG+1.6, 28.2),), door=-1)
    t_ = [(1.35, 16.9), (1.75, 17.3), (1.75, 21.2)]; A.prism(mirror(t_), AD, AA-.1, 'grey', top=False, bottom=False); A.prism(mirror([(1.2, 16.2), (1.55, 16.5), (1.55, 17.4)]), AD, SG+.4, 'grey', bottom=False); fn.seams(A, Line(whole(t_)), AD+.06, AA-.2, 1.0, rivet=.26); [A.tube([(x*1.005, y, z) for x, z in mirror(t_)], .03, 5, 'grey', closed=True) for y in (AD+.05, SG+.4, AA-.2)]
    for s in (1, -1): [pat(A, T(s*1.75, y, z) @ RY(s*pi/2), lambda: A.port(0, 0, .02, 'z+', .16)) for y, z in ((SG-.3, 18.2), (SG+1.0, 20.2))]; pat(A, T(s*1.75, AD+.08, 19.6) @ RY(s*pi/2), lambda: A.door(0, 0, .02, 'z+', .62, 1.55)); A.rungs(s*1.78, AD+1.8, AA-.1, 18.9, 'x+' if s > 0 else 'x-', .4, .33, .12)
    c = AAO; inn = mirror(t_); deckp(A, c, AA); knees(A, whole(c), AA, inn, .8, .75, 18.6); f = whole(c); a, b = [(x*.93, AA-.55, 18.6+(z-18.6)*.93) for x, z in f], [(x*1.02, AA+1.12, 18.6+(z-18.6)*1.02) for x, z in f]; grid(A, [a, b], 'grey', flip=True); grid(A, [[(x*.99, y, 18.6+(z-18.6)*.99) for x, y, z in q] for q in (a, b)], 'grey'); [A.tube(q, .04, 6, 'grey') for q in (a, b)]; A.prism([(x, z) for x, y, z in a], AA-.56, AA-.5, 'grey'); screen(A, [(-1.6, 16.1), (1.6, 16.1)], AA-.5, AA+1.12, .8)
    fn.seams(A, Line(whole([(x*.985, 18.6+(z-18.6)*.985) for x, z in c])), AA-.3, AA+1.0, .9, laps=(), rivet=.22)
    for s in (1, -1):
        x, _, z, _ = G2[1]; A.lathe([(.92, 0), (.92, .05), (.8, .06), (0, .06)], s*x, AA-.02, z, 'y', 32, 'grey'); A.locker(s*2.0, AA, 20.2, .8, .75, .42, s*.6, 'grey'); A.lathe([(.95, 0), (.95, .06), (.86, .1), (.6, .95), (.6, 1.02), (.7, 1.08), (.7, 1.14), (0, 1.14)], s*SL2[0], SG, SL2[1], 'y', 32, 'grey'); [A.ring(.8-.12*q, .02, s*SL2[0], SG+.3+.3*q, SL2[1], 'y', 32, 5, 'grey') for q in (0, 1)]
        sight_(A, s, 2.95, 28.3, .68, SG, 1.55, 1.5, .85); A.locker(s*2.4, SG, 24.6, .8, .7, .42, s*pi/2, 'grey'); voicepipes(A, s*1.95, SG, 28.0, s*pi/2, 2, 1.05); ladderway(A, s*2.45, 25.6, AD, 23.7, SG, .5) if False else ladderway(A, s*2.5, 22.0+.0, AD, 23.8, SG, .5); hatchway(A, s*2.5, 23.9, 22.8, SG, .56, 'fore'); big_glasses(A, s*.6, SG, 31.9, s*.2, .14)


# ---- levels 9 and 10 --------------------------------------------------------------------------------------------------------------------------------------
W9 = [(2.35, 27.0), (2.6, 27.4), (2.6, 28.9), (1.1, 31.5)]
O9A = half([(1.6, 21.6), (2.9, 21.6), (3.4, 22.6), (3.1, 24.6), (2.95, 26.2), (2.62, 27.4)])
O10 = [(2.55, 25.6), (3.6, 26.2), (4.0, 27.4), (4.0, 29.2), (1.75, 32.3)]
OL = half([(1.6, 21.2), (3.0, 21.1), (4.0, 21.9), (4.05, 23.5), (3.3, 24.7), (2.4, 25.0)])                     # the after lobes of the upper lookout
YL = P6-1.05


def platforms(out):
    B = P('Fighting_Bridge'); B.crease = 32; out.append(B); y = P5; c = core(); o = O9A+[(2.62, 28.92), (1.12, 31.54)]; deck_(B, o, y, c, .9, .6, mid=26.4); legs(B, y, P6-.1); [wall_(B, O9A, y, 1.02, s, .78) for s in (1, -1)]; screen(B, [(-1.62, 21.6), (1.62, 21.6)], y-.1, y+1.02, .8)
    flare_(B, [(x*.8, 28+(z-28)*.8) for x, z in W9], y-.62, W9, y-.09); glazed(B, W9, y, y+1.0, .74, .6, .16, .6, .72, 28.2, .0, 2, laps=(y+.5,)); back(B, 2.35, 27.0, y, y+2.0, .9, (-.9,)); tower(B, y+2.0, P6-.1, None, door=1) if False else B.wall(whole(FT), y+2.0, P6-.1, .05)
    for s in (1, -1): [big_glasses(B, s*x, y, z, s*a, .16) for x, z, a in ((2.7, 23.0, 1.9), (2.5, 25.4, 1.6))]; stair(B, s*2.1, 25.9, SG, 24.2, y, .5) if False else ladderway(B, s*2.55, 25.7, SG, 24.0, y, .5); hatchway(B, s*2.55, 23.9, 25.0, y, .56, 'aft') if False else None; voicepipes(B, s*2.0, y, 30.0, s*.6, 2, 1.0); B.locker(s*1.9, y, 22.2, .8, .7, .4, pi, 'grey'); jbox(B, s*1.0, y+1.3, 26.96, pi)
    # -- the upper lookout: a wide walled deck spread out from the tower on flat plates, the lobes abaft it a step lower, scuttles through them
    A = P('Lookout_Deck'); A.crease = 32; out.append(A); y = P6; lo = [(1.72, 26.9), (1.85, 27.2), (1.95, 28.2), (1.95, 29.1), (.95, 30.9)]; deckp(A, [(1.6, 24.9)]+O10, y); flare_(A, lo, y-1.1, [(x*.99, z-.01) for x, z in O10], y-.09); [wall_(A, O10+[(.02, 32.3)], y, 1.2, s, .75) for s in (1, -1)]; legs(A, y, P7-.1); tower(A, y, P7-.1, y+1.25, 1.05, .0, (), -1)
    inn = mirror([(1.3, 22.3), (1.7, 23.2), (1.7, 26.9), (1.0, 28.0)]); deckp(A, OL, YL); knees(A, whole(OL), YL, inn, .95, .5, 24.0); L = Line(whole(OL)); A.wall(whole(OL), YL-.12, YL+1.22, .05); [A.tube([(x, v, z) for x, z in outset(whole(OL), .014)], r, 5, 'grey') for v, r in ((YL-.08, .035), (YL+1.22, .04), (YL+.55, .014))]; A.wall([(-1.6, 21.2), (1.6, 21.2)], YL-.12, YL+1.22, .05); A.tube([(-1.6, YL+1.22, 21.2), (1.6, YL+1.22, 21.2)], .04, 5, 'grey')
    for s in (1, -1):
        Q = Line(S_(OL, s)); g = lambda t: t if s > 0 else Q.L-t; fn.seams(A, Q, YL-.06, YL+1.18, .9, rivet=.2); [pat(A, Q.frame(g(t), YL+.62, .02), lambda: A.port(0, 0, 0, 'z+', r)) for t, r in ((Q.L-1.0, .2), (Q.L-1.9, .18), (Q.L-2.7, .13), (2.9, .17))]; sight_(A, s, 2.95, 22.35, .92, YL, 1.95, 2.0, 0, arms=1.25); A.rod((s*3.3, YL-.1, 22.7), (s*3.55, SG-.5, 24.2), .07, 9, 'grey'); A.locker(s*2.4, YL, 24.3, .8, .7, .4, s*.3, 'grey')
        [big_glasses(A, s*x, y, z, s*a, .16) for x, z, a in ((3.3, 27.4, 1.55), (3.35, 28.9, 1.35), (2.8, 30.6, .9), (1.4, 31.6, .3))]; sight95(A, s*2.5, y, 29.5, s*1.0); voicepipes(A, s*1.95, y, 28.4, s*pi/2, 2, 1.05); A.locker(s*2.5, y, 26.4, .8, .7, .4, s*pi/2, 'grey'); [A.tube([(s*x, y, z), (s*(x+.05), P7-.12, z)], .055, 9, 'grey') for x, z in ((3.1, 30.0), (3.6, 27.9))]
        A.beam((s*1.6, P5+.6, 23.2), (s*3.2, YL-.2, 22.6), .12, .16, 'grey'); ladderway(A, s*2.4, 22.3, P5, 23.6, YL, .48); ladderway(A, s*2.35, 23.9, YL, 25.0, y, .5)


# ---- levels 11 and 12 --------------------------------------------------------------------------------------------------------------------------------------
def round_(w, zc, z0, n=14): return [(w, z0)]+[(w*math.cos(a), zc+w*math.sin(a)) for a in [lerp(0, pi/2, i/n) for i in range(n+1)]]
def bays(o, at):
    """An outline with round bays let into its sides: at = (which side, how far along it, how big)."""
    r_ = []
    for i, p in enumerate(o):
        r_.append(p)
        if i+1 < len(o):
            q = o[i+1]; dx, dz = q[0]-p[0], q[1]-p[1]; l = math.hypot(dx, dz); dx /= l; dz /= l; nx, nz = dz, -dx
            for j, t, r in at:
                if j == i: c = (p[0]+dx*l*t, p[1]+dz*l*t); r_ += [(c[0]-dx*r*math.cos(a)+nx*r*.8*math.sin(a), c[1]-dz*r*math.cos(a)+nz*r*.8*math.sin(a)) for a in [pi*k/12 for k in range(13)]]
    return r_
O11 = half([(1.8, 21.5), (3.3, 21.6), (3.95, 22.6), (3.95, 24.4)])+bays([(3.95, 25.0), (4.2, 29.3), (2.0, 32.6)], ((0, .3, .62), (0, .72, .62), (1, .5, .66)))
O12 = half([(1.7, 21.3), (3.2, 21.4), (3.7, 22.4), (3.55, 24.6), (3.0, 26.2), (2.32, 27.0)])
O13 = half([(1.8, 20.9), (3.2, 21.0), (3.6, 22.0), (3.4, 24.4)])+[(3.9, 26.6), (3.9, 28.4)]+[(3.9*math.cos(a), 28.4+3.95*math.sin(a)) for a in [.16+1.3*i/9 for i in range(10)]]
DW = 2.3
W12 = [(2.42, 25.2), (2.42, 28.95), (1.2, 31.0)]                                                 # the row of glass over it, straight sided
S12 = P9-1.62


def yard_deck(out):
    B = P('Yard_Deck'); B.crease = 32; out.append(B); y = P7; o = O11; deck_(B, o, y, core(), .92, .72, mid=26.6); [wall_(B, o+[(.02, 32.6)], y, 1.25, s, .75) for s in (1, -1)]; screen(B, [(-1.82, 21.5), (1.82, 21.5)], y-.1, y+1.25, .8); legs(B, y, P8-.1); w = [(x*.985, 27+(z-27)*.985) for x, z in o]; B.wall(whole(w), y-.32, y-.06, .03); B.tube([(x, y-.32, z) for x, z in whole(w)], .03, 5, 'grey')
    # the direction finder's room: round ahead, flat sided aft, scuttles about it; over it the main sights behind a row of glass
    h = round_(DW, 28.5, 25.2); f = whole(h); L = Line(f); B.wall(f, y, S12-.05, .05); back(B, DW, 25.2, y, P8-.1, 1.2, (-1.2,)); [B.tube([(x, v, z) for x, z in outset(f, .014)], r, 5, 'grey') for v, r in ((y+.05, .038), (y+1.2, .014), (P8-.02, .034), (S12-.12, .034))]; fn.seams(B, L, y+.06, P8-.06, .95, rivet=.24); fn.seams(B, L, P8+.04, S12-.14, .95, rivet=.2); [pat(B, L.frame(t, y+1.72, .02), lambda: B.port(0, 0, 0, 'z+', .17)) for t in run_(1.0, L.L-1.0, 1.42)]; g = whole(W12); B.prism(mirror(W12), S12-.09, S12-.02, 'grey'); panes(B, g, S12, .52, .52, .0, 3); B.wall(g, S12+.52, P9-.1, .05); back(B, DW, 25.2, P8, P9-.1, -1.2, (1.2,))
    A = P('Sight_Deck'); A.crease = 32; out.append(A); inn = mirror([(1.0, 23.8), (2.3, 25.3), (2.3, 28.5)]); deckp(A, O12, P8); knees(A, whole(O12), P8, inn, .9, .5, 26.0); girder(A, mirror(O12), P8, .6, inn, 26.0, .22); [wall_(A, O12, P8, 1.0, s, .75) for s in (1, -1)]; screen(A, [(-1.72, 21.3), (1.72, 21.3)], P8-.1, P8+1.0, .8); legs_top(A, P8, P9-.12)
    for s in (1, -1):
        # the ring of sight tubs, the one at her bow standing out over the rim
        for x, z, a in ((4.1, 26.3, 1.57), (4.15, 28.1, 1.5), (3.2, 31.0, .95)): big_glasses(B, s*x, y, z, s*a, .12)
        tub_(B, 1.35, 31.75, .5, y, 1.5, s, .25); hooded(B, s*3.2, y, 25.4, s*1.7, .56, 1.55); B.locker(s*2.9, y, 23.9, .8, .7, .42, s*pi/2, 'grey'); voicepipes(B, s*2.55, y, 28.0, s*pi/2, 2, 1.05); sight95(B, s*2.9, y, 22.6, s*2.2); jbox(B, s*2.36, y+1.1, 27.0, s*pi/2)
        stair(B, s*1.95, 24.9, P6, 23.3, y, .5) if False else ladderway(B, s*2.35, 25.6, P6, 24.0, y, .5); hatchway(B, s*2.35, 23.9, 25.0, y, .56, 'aft'); ladderway(A, s*2.0, 24.8, y, 23.3, P8, .48); hatchway(A, s*2.0, 23.2, 24.2, P8, .54, 'aft')
        [big_glasses(A, s*x_, P8, z_, s*a, .18) for x_, z_, a in ((2.95, 23.6, 1.7), (2.9, 22.2, 2.3), (2.65, 25.4, 1.4))]; [A.tube([(s*x_, P8, z_), (s*x_, P9-.1, z_)], .06, 9, 'grey') for x_, z_ in ((3.1, 22.0), (2.9, 24.6))]; A.locker(s*1.5, P8, 21.8, .7, .6, .4, pi, 'grey')
        x, z = 3.5, 20.9; A.tube([(s*3.3, P8+.5, 21.9), (s*x, P8+.5, z)], .07, 8, 'grey'); pat(A, T(s*x, P8+.62, z) @ RY(s*2.5), lambda: (A.lathe([(.1, -.34), (.13, -.3), (.13, .3), (.17, .36), (.17, .48), (.11, .48), (.1, .34), (0, .34)], 0, 0, 0, 'z', 14, 'grey')))
        # her signal yard: a footway between two pierced girders, its rail, its lantern, its blocks
        a, b = Vector((s*3.5, y+.08, 22.9)), Vector((s*10.4, y+.45, 18.2)); d = b-a; l = d.length; d.normalize(); w_ = math.atan2(d.x, d.z); B.push(T(*a) @ RY(w_) @ RX(-math.asin(d.y)))
        for e in (-.3, .3): B.side([(-.3, -.42), (-.3, .1), (l, .05), (l, -.1), (1.2, -.3)], .035, e, [[(l*t+.085*math.cos(q), -.08+.085*math.sin(q)) for q in [2*pi*j/10 for j in range(10)]] for t in run_(.06, .95, .06)], mat='grey')
        grating(B, -.28, .28, .1, l-.05, .08, .2, 'x', 'dark', .03); [B.tube([(e, .08, l*t), (e, .98, l*t)], .018, 5, 'rail') for t in (.12, .3, .5, .66, .82, .99) for e in (-.3, .3)]; [B.tube([(e, v, .9), (e, v, l)], .013, 4, 'rail') for e in (-.3, .3) for v in (.52, .98)]
        for t in (.3, .42, .54, .66, .78, .92): B.lathe([(.035, 0), (.07, -.05), (.07, -.15), (0, -.2)], 0, -.22, l*t, 'y', 8, 'dark')
        B.lathe([(.09, 0), (.09, .2), (.16, .26), (.16, .5), (.09, .54), (.09, .7), (.16, .76), (.16, 1.0), (0, 1.06)], 0, .08, l*.6, 'y', 12, 'grey'); B.pop(); B.rod((s*1.6, y-1.5, 23.0), tuple(a.lerp(b, .4)-Vector((0, .25, 0))), .055, 8, 'grey')
        x, z = 4.75, 24.6; B.lathe([(0, -.52), (.34, -.5), (.6, -.14), (.6, 0), (0, 0)], s*x, y, z, 'y', 24, 'grey'); B.beam((s*3.8, y-.25, z), (s*4.6, y-.25, z), .3, .22, 'grey'); horn22(B, s*x, y, z, s*.35)


def legs_top(B, y0, y1):
    n = 32; r = lambda y, e=0.0: [((.84+e)*math.sin(2*pi*i/n), y, 23.9+(.84+e)*math.cos(2*pi*i/n)) for i in range(n)]; B.loft([r(y0), r(y1)], 'grey', caps=False); [B.tube(r(y, .01), .024, 5, 'grey', closed=True) for y in run_(y0+.7, y1-.4, 1.1)]; B.tube(r(y0+.05, .04), .06, 6, 'grey', closed=True)


# ---- levels 13 to 15 ----------------------------------------------------------------------------------------------------------------------------------------
def foretop(out):
    A = P('Foretop'); A.crease = 30; out.append(A); y = P9; o = O13; h = round_(DW, 28.5, 25.2)
    deckp(A, o, y); [wall_(A, o+[(.02, 32.35)], y, 1.0, s, .75) for s in (1, -1)]; screen(A, [(-1.82, 20.9), (1.82, 20.9)], y-.1, y+1.0, .8); f = whole(o); u = Line(f); inn = mirror(h); knees(A, [p for p in f], y, mirror([(1.0, 23.2), (2.3, 25.3)]+h[1::3]), .9, .5, 27.5); w = [(x*.98, 27+(z-27)*.98) for x, z in o]; A.wall(whole(w), y-.36, y-.06, .03); A.tube([(x, y-.36, z) for x, z in whole(w)], .035, 5, 'grey')
    # the main battery's post, hung under the rim: a lip round its head, a curved face stiffened by upright ribs, a second lip, and a skin that sweeps in under it to the room below
    e = [(3.55, 25.6)]+[p for p in o if p[1] > 26.0]; E_ = whole([(x*.985, 27+(z-27)*.985) for x, z in e]); L_ = Line(E_); A.wall(E_, y-1.05, y-.08, .05); [A.tube([(x, y+v, z) for x, z in outset(E_, .02)], .035, 5, 'grey') for v in (-1.05, -.62)]
    for t in run_(.25, L_.L-.25, .5): pat(A, L_.frame(t, y-.56, .0), lambda: A.box(.05, .9, .1, 0, 0, .05, .01, 'grey'))
    for d, v, h in ((.17, -.09, .3), (.12, -1.03, .2)): u_ = outset(E_, d); [A.beam((a_[0], y+v, a_[1]), (b_[0], y+v, b_[1]), .05, h, 'grey') for a_, b_ in zip(u_, u_[1:])]
    n_ = Line(whole([(2.44, 25.62), (2.44, 28.97), (1.22, 31.04)])); f_ = [n_.at(n_.L*i/(len(E_)-1)) for i in range(len(E_))]; [grid(A, [[(x, y-1.05+v, z) for x, z in E_], [(lerp(a_[0], b_[0], .55), y-1.24+v, lerp(a_[1], b_[1], .55)) for a_, b_ in zip(E_, f_)], [(x, y-1.1+v, z) for x, z in f_]], 'grey', flip=v > 0) for v in (0, .03)]; [A.wall([(s*3.5, 25.62), (s*2.4, 25.62)][::s], y-1.05, y-.08, .05) for s in (1, -1)]
    for s in (1, -1):
        [big_glasses(A, s*x, y, z, s*a, .2) for x, z, a in ((3.2, 27.2, 1.57), (3.25, 28.8, 1.35), (2.8, 30.2, 1.0), (1.8, 31.2, .55), (.6, 31.6, .15))]; A.locker(s*2.75, y, 25.2, .8, .7, .42, s*pi/2, 'grey'); A.locker(s*2.5, y, 21.7, .8, .7, .42, pi, 'grey'); voicepipes(A, s*2.3, y, 26.2, s*pi/2, 3, 1.05); ladderway(A, s*2.1 if s > 0 else -2.1, 21.9 if False else 25.4, P8, 23.9, y, .46) if s < 0 else None
        # the big sights that stand up off her after corners on their frame
        x, z = 3.35, 21.5; [A.tube([(s*(x+p), y+.9, z+q), (s*(x+p), y+2.0, z+q)], .035, 6, 'grey') for p, q in ((-.28, .2), (.28, -.2))]; [pat(A, T(s*x, y+v, z) @ RY(s*2.3), lambda: (A.lathe([(.12, -.32), (.2, -.28), (.24, .1), (.3, .3), (.3, .4), (.22, .4), (.2, .3), (0, .3)], .2*q, 0, 0, 'z', 16, 'grey') if True else None)) for v in (1.3, 1.9) for q in (-1, 1)]
    hatchway(A, -2.1, 23.8, 24.9, y, .52, 'aft')
    # the loop of her direction finder on its three-cornered bracket ahead
    for s in (1, -1): A.beam((s*1.0, y-.06, 32.15), (0, y-.02, 33.9), .1, .16, 'grey'); A.rod((s*1.0, y+.9, 32.15), (0, y+.06, 33.8), .035, 6, 'grey')
    A.prism([(.8, 32.2), (.1, 33.75), (-.1, 33.75), (-.8, 32.2)], y-.03, y, 'grey'); A.lathe([(.09, 0), (.09, .3), (.05, .34), (.05, .5)], 0, y, 33.75, 'y', 12, 'grey'); A.ring(.42, .03, 0, y+.9, 33.75, 'x', 30, 7, 'grey'); A.tube([(-.25, y+1.35, 33.75), (.25, y+1.35, 33.75)], .012, 4, 'rail') if False else None
    # -- her main director: a great flat-lidded drum in three laps, sights' ports under brows, scuttles about its foot
    z = Z1; R = 1.95; t1, t2 = y+2.15, y+4.75; A.lathe([(R+.1, y), (R+.1, y+.08), (R+.02, y+.14), (R+.02, t1-.3), (R, t1-.28), (R, t2-.1), (R-.06, t2-.03), (R-.25, t2+.02), (0, t2+.08)], 0, 0, z, 'y', 64, 'grey'); [A.ring(R+w, .024, 0, v, z, 'y', 64, 5, 'grey') for v, w in ((y+.18, .03), (t1-.3, .03), (t1+.7, .01), (t2-.12, .012))]; A.bolts(34, R+.06, 0, y+.08, z, r=.018)
    for i in range(14): A.push(T(0, 0, z) @ RY(2*pi*(i+.5)/14)); strap(A, .1, t1-y-.6, 0, (t1+y)/2-.05, R+.012, .018); strap(A, .1, t2-t1-.3, 0, (t1+t2)/2-.1, R-.006, .018); [stud(A, e, v, R+.032 if v < t1-.3 else R+.014, .012, .01) for v in run_(y+.35, t2-.3, .26) for e in (-.03, .03)]; A.pop()
    for a in (.35, 1.0, 1.7, -.35, -1.0, -1.7): pat(A, T(0, y+.72, z) @ RY(a), lambda: A.port(0, 0, R+.03, 'z+', .13))
    for a, w in ((0, .7), (.55, .36), (-.55, .36), (1.25, .4), (-1.25, .4)): pat(A, T(0, t2-1.0, z) @ RY(a), lambda: (A.box(w+.14, .42, .12, 0, 0, R+.02, .025, 'grey'), A.cube(w, .26, .03, 0, 0, R+.085, 'glass'), A.box(w+.24, .045, .24, 0, .25, R+.1, .012, 'grey')))
    [A.lathe([(.13, 0), (.13, .2), (.19, .24), (.19, .42), (0, .46)], x_, t2+.02, z+q, 'y', 14, 'grey') for x_, q in ((-.9, .5), (.95, .6), (.5, -.8))]; A.box(.7, .09, .7, -.3, t2+.1, z-.5, .03, 'grey')
    # -- the rangefinder's trunk close abaft it: flat plated sides, round back, a landing round its head, two raking legs with the ladder between
    zc = Z2; q = lambda hw, zf, r, v: [(x, v, z_) for x, z_ in [(hw, zf), (-hw, zf)]+[(-r*math.cos(a), zc-.5-r*math.sin(a)) for a in [lerp(0, pi, i/18) for i in range(19)]]]; K = lambda t: (lerp(1.62, 1.18, t), 26.72, lerp(1.62, 1.18, t)); A.loft([q(*K(0), y), q(*K(.55), lerp(y, TH, .55)), q(*K(1), TH-.12)], 'grey', caps=False)
    A.prism([(x, z_) for x, v, z_ in q(*K(1), 0)], TH-.16, TH-.1, 'grey')
    for t in (.02, .3, .62, .96): A.tube([(a_*1.004, b_, c_) for a_, b_, c_ in q(*K(t), lerp(y, TH, t))], .028, 5, 'grey', closed=True)
    for s in (1, -1):
        for zz in (26.4, 25.4, 24.4): c = lambda t: (s*(K(t)[0]+.012), lerp(y, TH, t), zz); A.beam(c(.02), c(.96), .02, .11, 'grey'); [A.cube(.014, .02, .02, c(t)[0]+s*.012, c(t)[1], zz+e) for t in run_(.04, .94, .055) for e in (-.035, .035)]
        pat(A, T(s*K(.2)[0], y+.1, 24.9) @ RY(s*pi/2) @ RX(-.09), lambda: A.door(0, 0, .02, 'z+', .56, 1.5)); pat(A, T(s*K(.6)[0], y+3.1, 25.9) @ RY(s*pi/2) @ RX(-.09), lambda: louvre(A, .6, .6)); [pat(A, T(s*K(t)[0], lerp(y, TH, t), 24.95) @ RY(s*pi/2), lambda: A.port(0, 0, .03, 'z+', .14)) for t in (.55, .82)]
        a, b = (s*1.35, y, 21.35), (s*.75, TH-.2, 23.0); m = lambda t: tuple(lerp(u_, v_, t) for u_, v_ in zip(a, b)); A.tube([a, b], .1, 12, 'grey'); A.lathe([(.24, 0), (.24, .05), (.12, .16)], a[0], y, a[2], 'y', 14, 'grey'); [A.beam(m(t), (s*.6, m(t)[1], zc-.5-K(t)[2]*.9), .07, .09, 'grey') for t in (.3, .55, .8)]
        c = (s*1.35, y, 21.35); A.rod(m(.0), (-s*lerp(1.35, .75, .45), lerp(y, TH-.2, .45), lerp(21.35, 23.0, .45)), .03, 6, 'grey'); A.rod(m(.45), (-s*lerp(1.35, .75, .9), lerp(y, TH-.2, .9), lerp(21.35, 23.0, .9)), .03, 6, 'grey')
    for t in (.45, .9): x_, y_, z_ = lerp(1.35, .75, t), lerp(y, TH-.2, t), lerp(21.35, 23.0, t); A.beam((-x_, y_, z_), (x_, y_, z_), .07, .09, 'grey')
    A.rungs(0, y+.3, TH-.2, zc-.5-1.42, 'z-', .4, .33, .3)
    p = ring_of(0, zc, 1.78, 0, 2*pi, 28)[:-1]; A.prism(p, TH-.1, TH, 'deck'); A.tube([(x, TH-.05, z_) for x, z_ in p], .06, 6, 'grey', closed=True); [pat(A, T(0, 0, zc) @ RY(2*pi*i/12), lambda: web(A, [(1.1, TH-.6), (1.74, TH-.12), (1.1, TH-.12)], .03)) for i in range(12)]; lines_on(A, ring_of(0, zc, 1.72, 1.9, 4.4, 12), TH, h=.8, every=.6, wires=2)
    # the eight-metre rangefinder, the round house its arms run through
    R = 1.22; yc = TH+1.15; t3 = TH+4.55; A.lathe([(R+.12, TH), (R+.12, TH+.08), (R, TH+.14), (R, t3-.1), (R+.06, t3-.08), (R+.06, t3), (R-.1, t3+.06), (.2, t3+.42), (.12, t3+.5), (.12, t3+.62), (0, t3+.66)], 0, 0, zc, 'y', 56, 'grey'); [A.ring(R+.012, .022, 0, v, zc, 'y', 56, 5, 'grey') for v in (TH+.2, TH+1.95, TH+2.75, TH+3.65, t3-.16)]; arm_rf(A, 0, yc, zc, 10.2, .5)
    for i in range(12): A.push(T(0, 0, zc) @ RY(2*pi*(i+.5)/12)); strap(A, .09, 2.3, 0, t3-1.32, R-.004, .018); [stud(A, e, v, R+.014, .012, .01) for v in run_(t3-2.4, t3-.24, .26) for e in (-.03, .03)]; A.pop()
    for s in (1, -1): A.lathe([(.82, .7), (.76, 1.25), (.46, 2.5), (.42, 2.62)], 0, yc, zc, 'x' if s > 0 else '-x', 30, 'grey'); A.ring(.78, .025, s*1.24, yc, zc, 'x', 30, 5, 'grey'); pat(A, T(s*.5, yc+.55, zc+1.08) @ RY(s*.4), lambda: (A.box(.4, .34, .14, 0, 0, .0, .03, 'grey'), A.cube(.27, .19, .03, 0, 0, .08, 'glass'), A.box(.48, .04, .2, 0, .2, .05, .01, 'grey')))
    pat(A, T(0, TH, zc-R) @ RY(pi), lambda: (A.door(0, .3, .02, 'z+', .5, 1.3), A.rungs(.6, .25, 2.6, -.14, 'z+', .3, .3, .2)))
    # the air search aerial: its mattress stood up ahead of the house's head on a frame of its own
    [A.beam((s*.7, TH+2.75, zc+.85), (s*.9, TH+2.85, zc+1.5), .08, .1, 'grey') for s in (1, -1)]; [A.beam((s*.7, TH+3.9, zc+.85), (s*.9, TH+3.95, zc+1.5), .06, .08, 'grey') for s in (1, -1)]; radar21(A, 0, TH+1.95, zc+1.6, 4.4, 2.3)
    # the pole over all, the spreaders of her aerials, the arm that hangs her signal halyards
    A.tube([(0, t3+.5, zc), (0, 52.4, zc-.05)], .05, 9, 'grey'); A.lathe([(.09, 0), (.09, .08), (0, .13)], 0, 52.4, zc-.05, 'y', 10, 'grey'); A.tube([(-.5, 52.0, zc-.04), (.5, 52.0, zc-.04)], .022, 6, 'grey')
    for s in (1, -1):
        a, b = (s*1.0, TH-.7, 23.6), (s*7.6, TH-1.6, 20.9); A.tube([a, b], .065, 8, 'grey'); [A.lathe([(.03, 0), (.055, -.05), (.055, -.12), (0, -.16)], *[lerp(u_, v_, t)-(.05 if i == 1 else 0) for i, (u_, v_) in enumerate(zip(a, b))], 'y', 8, 'dark') for t in (.35, .6, .85, .98)]; A.rod((s*.9, TH+.1, 23.2), tuple(lerp(u_, v_, .6) for u_, v_ in zip(a, b)), .014, 4, 'rail'); A.lathe([(.08, 0), (.08, .16), (.04, .22), (0, .24)], b[0]*.93, lerp(a[1], b[1], .92)+.05, lerp(a[2], b[2], .92), 'y', 10, 'grey')


def spine(out):
    """The plated trunk that ties her front rooms to the mast from the lamps up to the direction finder's room: flat sides, a round back
    to the mast, and the skirt that sweeps down off it on to the after lobes' roof."""
    B = P('Tower_Trunk'); B.crease = 32; out.append(B); h = [(1.22, 23.6), (1.5, 24.2), (1.5, 27.9)]
    for y0, y1 in ((SG, P5-.09), (P5, P6-.09), (P6, P7-.09)):
        f = whole(h); L = Line(f); B.wall([q for q in f if q[0] < 0][::1], y0, y1, .05); B.wall([q for q in f if q[0] > 0], y0, y1, .05); B.wall([(-1.22, 23.6), (1.22, 23.6)], y0, y1, .05)
        for s in (1, -1):
            e = S_(h, s); K = Line(e); g = lambda t: t if s > 0 else K.L-t; [B.tube([(x, y, z) for x, z in outset(e, .012)], .026, 5, 'grey') for y in (y0+.05, y0+1.5, y1-.05)]; fn.seams(B, K, y0+.06, y1-.06, .9, rivet=.24); [pat(B, K.frame(g(t), y0+1.75, .02), lambda: B.port(0, 0, 0, 'z+', .14)) for t in (1.3, 3.6)]; pat(B, K.frame(g(2.4), y0+.1, .01), lambda: B.door(0, 0, 0, 'z+', .6, 1.55)); pat(B, K.frame(g(3.55), y0+.85, .01), lambda: louvre(B, .5, .42)); jbox(B, s*1.52, y0+1.1, 25.0, s*pi/2)
            [B.tube([(s*1.56, y0, z), (s*1.56, y1, z)], .022, 6, 'grey') for z in (24.45, 24.55)]
    # the skirt: rows of plate from the trunk's back out over the lobes, hollow in its sweep
    y0, y1 = YL+1.24, P7-.75
    for s in (1, -1):
        rows = []
        for i in range(9):
            t = i/8; k = (1-t)**2.2; rows.append([(s*lerp(1.52, 2.55, k), lerp(y0, y1, t), 25.0), (s*lerp(1.52, 3.0, k), lerp(y0, y1, t), 23.9), (s*lerp(1.3, 2.7, k), lerp(y0, y1, t), 22.5), (s*lerp(1.0, 1.7, k), lerp(y0, y1, t), 21.6)])
        grid(B, rows, 'grey', flip=s > 0); grid(B, [[(x*.985, y-.02, z) for x, y, z in r] for r in rows], 'grey', flip=s < 0); [B.beam(p, q, .05, .03, 'grey') for c in (0, 1, 2, 3) for p, q in zip([r[c] for r in rows], [r[c] for r in rows][1:])]; B.tube(rows[0], .03, 5, 'grey'); B.tube(rows[-1], .03, 5, 'grey')


# ---- her after tower: a flat-sided shaft with a pylon at each fore corner, spread at its head to carry the sights --------------------------------------------
PA, PF, PB, PY = 16.9, 18.5, 21.9, 15.3                                                    # the 12.7 cm guns' tubs; the light guns' box ahead; the sights' deck; the pylons' heads
A6 = [(1.3, -45.0), (2.1, -44.3), (2.1, -42.3), (1.4, -41.3)]
AT = [(1.7, -49.7), (3.0, -49.5)]+[(4.45+2.78*math.cos(a), -46.4+2.78*math.sin(a)) for a in [-1.55+3.2*i/18 for i in range(19)]]+[(3.0, -43.3), (2.1, -43.1)]
AF = [(1.2, -41.3), (3.5, -41.35), (3.95, -40.9), (3.95, -38.9), (3.3, -38.25)]
AU = [(1.6, -49.7), (2.45, -48.9), (2.45, -45.4), (3.7, -44.2), (3.9, -42.2), (3.1, -40.5), (1.5, -40.15)]


def slot(B, L, t, y, w=.62):
    with B.at(L.frame(t, y, .02)): B.box(w+.16, .3, .06, 0, 0, .02, .015, 'grey'); B.cube(w, .15, .03, 0, 0, .05, 'black'); B.box(w+.2, .03, .16, 0, .17, .06, .01, 'grey')


def after_tower(out, y0, director):
    B = P('After_Tower'); B.crease = 32; out.append(B); k = lambda y: lerp(1.1, 1.0, min(1, (y-y0)/(PA-y0))); o = lambda y, e=0.0: [(x*(k(y)+e), y, -43.6+(z+43.6)*(k(y)+e)) for x, z in mirror(A6)]
    B.loft([o(y0-.05), o(PA), o(PB-2.5)], 'grey', caps=False); [B.tube(o(y, .006), r, 5, 'grey', closed=True) for y, r in ((y0+.12, .05), (9.7, .026), (11.7, .026), (13.7, .026), (15.7, .026), (PA+.05, .04), (PA+1.9, .026), (PB-2.5, .035))]; [B.beam(p, q, .07, .04, 'grey') for p, q in zip(o(y0), o(PA))]
    for a, b in ((y0+.15, 9.65), (9.75, 11.65), (11.75, 13.65), (13.75, 15.65), (PA+.1, PA+1.85)):
        y = (a+b)/2; c = o(y); [strap(B, .09, b-a-.1, 0, 0, 0, .016) if False else pat(B, T(s*2.1*k(y), y, z) @ RY(s*pi/2), lambda: strap(B, .1, b-a-.1, 0, 0, .004, .016)) for s in (1, -1) for z in run_(-44.2, -42.5, .8)]
    for s in (1, -1):
        w = lambda y, z: T(s*2.1*k(y), y, z) @ RY(s*pi/2)
        [pat(B, w(y, z), lambda: B.port(0, 0, .02, 'z+', .16)) for y, z in ((8.9, -44.2), (10.7, -44.2), (12.8, -44.2), (14.7, -44.2), (10.7, -43.1), (14.7, -43.1), (PA+1.55, -43.6))]; pat(B, w(y0+.15, -43.2), lambda: B.door(0, 0, .02, 'z+', .7, 1.65)); pat(B, w(PA+.08, -44.1), lambda: B.door(0, 0, .02, 'z+', .62, 1.5)); pat(B, w(12.7, -43.1), lambda: louvre(B, .8, .7)); pat(B, w(0, -43.75), lambda: B.rungs(0, y0+2.6, PA-.2, .02, 'z+', .42, .33, .12)); hosecoil(B, s*2.3, 9.0, -42.6, s*pi/2); jbox(B, s*2.24, 11.2, -43.3, s*pi/2)
        with B.at(T(0, 0, -45.14) @ RY(pi)): [B.port(s*.6, y, .0, 'z+', .16) for y in (9.2, 12.6, 14.8)]; s > 0 and (B.door(0, y0+.15, .04, 'z+', .7, 1.65), pat(B, T(0, 11.0, .02), lambda: louvre(B, .9, .7)))
        steam(B, [(s*.95, y0, -45.3), (s*.95, 15.8, -45.2)], .1, .14, 1.5)
        # the pylon at her fore corner: a flat-faced plated column with a cut corner, a round sight's house on its spread head
        r = lambda hw, hl, y, xc, zc: [(s*(xc+u*hw), y, zc+v*hl) for u, v in ((-1, -1), (.6, -1), (1, -.55), (1, .55), (.6, 1), (-1, 1))][::s]; R_ = [r(.86, 1.0, y0-.05, 2.3, -41.95), r(.72, .84, 9.4, 2.35, -41.9), r(.62, .74, PY-1.5, 2.4, -41.9), r(1.08, 1.12, PY-.3, 2.62, -41.9), r(1.12, 1.16, PY, 2.62, -41.9)]; B.loft(R_, 'grey', caps=True); [B.tube(q, .032, 5, 'grey', closed=True) for q in R_[1:]]; [B.beam(p, q, .06, .035, 'grey') for A_, C_ in zip(R_, R_[1:]) for p, q in zip(A_, C_)]
        for y in (10.9, 12.4): B.tube(r(.68 if y < 12 else .65, .8 if y < 12 else .77, y, 2.37, -41.9), .022, 4, 'grey', closed=True)
        [pat(B, T(s*3.0, y, -41.9) @ RY(s*pi/2), lambda: B.port(0, 0, .06, 'z+', .13)) for y in (10.2, 13.0)]; pat(B, T(s*2.35, 0, -41.0) @ RY(0), lambda: B.rungs(0, y0+.4, PY-1.3, -.12, 'z+', .36, .33, .16))
        x, z = 2.62, -41.9; drum(B, s*x, z, .96, PY, PY+1.5, 38, (PY+.4, PY+1.0), 8); B.lathe([(.96, PY+1.5), (1.04, PY+1.53), (1.04, PY+1.6), (.5, PY+1.86), (0, PY+1.92)], s*x, 0, z, 'y', 38, 'grey'); [pat(B, T(s*x, PY+1.18, z) @ RY(s*a), lambda: (B.box(.4, .26, .1, 0, 0, .96, .02, 'grey'), B.cube(.28, .15, .02, 0, 0, 1.02, 'glass'), B.box(.48, .035, .17, 0, .15, 1.0, .01, 'grey'))) for a in (.3, 1.0, 1.7)]
        for q in (.0, pi): pat(B, T(s*x, PY+.75, z) @ RY(q+s*.2), lambda: B.lathe([(.2, .9), (.2, 1.3), (.25, 1.33), (.25, 1.6), (.2, 1.62), (0, 1.62)], 0, 0, 0, 'z', 16, 'grey')) if q == 0 else None
    # -- the guns' tubs, joined across her back
    A = P('After_Guns'); A.crease = 32; out.append(A); inn = mirror([(x, z) for x, z in A6]); deckp(A, AT, PA); knees(A, whole(AT), PA, inn, .9, 1.0, -44.5); girder(A, mirror(AT), PA, .55, inn, -44.5, .26); [wall_(A, AT[2:-1], PA, 1.05, s, .7) for s in (1, -1)]; lines_on(A, [(-3.0, -49.5), (-1.7, -49.7), (1.7, -49.7), (3.0, -49.5)], PA, every=1.0, wires=3); w = [(x*.985, -45+(z+45)*.985) for x, z in AT[1:-1]]; A.wall([(x, z) for x, z in w], PA-.5, PA-.06, .03); A.wall([(-x, z) for x, z in w[::-1]], PA-.5, PA-.06, .03); [A.tube([(s*x, PA-.5, z) for x, z in w], .035, 5, 'grey') for s in (1, -1)]
    for s in (1, -1):
        A.lathe([(1.75, 0), (1.75, .05), (1.6, .07)], s*4.45, PA-.02, -46.4, 'y', 44, 'grey'); A.locker(s*2.3, PA, -48.9, .9, .75, .45, pi, 'grey'); A.locker(s*1.0, PA, -48.9, .8, .75, .45, pi, 'grey')
        for z in (-45.3, -47.5): A.side([(z-.05, 0), (z+.05, 0)], .01, 0, mat='grey') if False else pat(A, T(0, 0, z), lambda: A.front([(s*1.8, PA-3.0), (s*6.2, PA-.45), (s*6.2, PA-.12), (s*1.8, PA-.12)][::s], .07, 0, mat='grey'))
    # -- the box ahead of her for the light guns
    C = P('After_Light_Guns'); C.crease = 32; out.append(C); lo = [(1.2, -41.35), (1.5, -41.4), (1.6, -41.2), (1.6, -40.2), (1.0, -39.9)]; deckp(C, AF, PF); flare_(C, lo, PF-2.2, [(x*.985, z) for x, z in AF], PF-.1); [wall_(C, AF[1:]+[(.02, -38.25)], PF, 1.02, s, .72) for s in (1, -1)]; C.prism(mirror(lo), PF-2.24, PF-2.2, 'grey')
    for s in (1, -1): C.lathe([(.92, 0), (.92, .05), (.8, .06), (0, .06)], s*2.5, PF-.02, -39.85, 'y', 32, 'grey'); C.locker(s*1.1, PF, -38.65, .8, .7, .42, 0, 'grey'); ladderway(C, s*2.7, -42.6, PF+.0 if False else PA, -41.2, PF, .46) if False else None; C.rungs(s*1.62, PA+.1, PF+.0, -41.0, 'x+' if s > 0 else 'x-', .36, .3, .1)
    # -- the sights' deck on the shaft's spread head: a deep wall with slots to look out by
    D = P('After_Sights'); D.crease = 32; out.append(D); lo = [(1.3, -45.0), (2.1, -44.3), (2.1, -43.9), (2.1, -43.4), (2.1, -42.6), (1.75, -41.8), (1.4, -41.3)]; deckp(D, AU, PB); flare_(D, lo, PB-2.5, [(x*.99, -44.5+(z+44.5)*.99) for x, z in AU], PB-.09); c_ = (1.6*.99, -44.5-5.2*.99); [grid(D, [[(-1.3, PB-2.5+q, -45.0+q), (1.3, PB-2.5+q, -45.0+q)], [(-c_[0], PB-.09+q, c_[1]+q), (c_[0], PB-.09+q, c_[1]+q)]], 'grey', flip=q == 0) for q in (0, .03)]; D.tube([(-1.3, PB-2.5, -45.0), (1.3, PB-2.5, -45.0)], .032, 5, 'grey')
    f = whole(AU); L = Line(f); D.wall(f, PB-.1, PB+1.3, .05); [D.tube([(x, v, z) for x, z in outset(f, .014)], r, 5, 'grey') for v, r in ((PB-.08, .035), (PB+1.3, .04), (PB+.42, .014))]; fn.seams(D, L, PB-.05, PB+1.26, .95, rivet=.22); D.wall([(-1.6, -49.7), (1.6, -49.7)], PB-.1, PB+1.3, .05); D.tube([(-1.6, PB+1.3, -49.7), (1.6, PB+1.3, -49.7)], .04, 5, 'grey')
    for t in (2.6, 4.2, 6.2, 8.0, 9.8): slot(D, L, t, PB+.86); slot(D, L, L.L-t, PB+.86)
    # a cased trunk about the mast, flat faced, a sighting hood on its head
    h = [(.75, -42.3), (.95, -42.0), (.95, -40.95), (.62, -40.35)]; D.prism(mirror(h), PB, PB+3.3, 'grey', bottom=False); [D.tube([(x*1.01, v, z) for x, z in mirror(h)], .026, 5, 'grey', closed=True) for v in (PB+.05, PB+1.6, PB+3.3)]; [pat(D, T(s*.95, PB+2.5, -41.5) @ RY(s*pi/2), lambda: D.port(0, 0, .02, 'z+', .15)) for s in (1, -1)]; pat(D, T(0, PB+.08, -42.3) @ RY(pi), lambda: D.door(0, 0, .02, 'z+', .6, 1.55))
    for s in (1, -1):
        x, z = 2.5, -42.4; drum(D, s*x, z, 1.12, PB, PB+1.25, 40, (PB+.6,), 10); D.lathe([(1.12, PB+1.25), (1.3, PB+1.3), (1.3, PB+1.38), (0, PB+1.38)], s*x, 0, z, 'y', 40, 'grey'); ha_director(D, s*x, PB+1.36, z, s*2.0)
        x, z = 1.5, -48.75; drum(D, s*x, z, .66, PB, PB+1.75, 30, (PB+.9,), 6); D.lathe([(.66, PB+1.75), (.72, PB+1.78), (.72, PB+1.84), (.3, PB+1.98), (0, PB+2.0)], s*x, 0, z, 'y', 30, 'grey'); pat(D, T(s*x, PB+1.5, z) @ RY(s*2.2), lambda: (D.box(.42, .24, .1, 0, 0, .66, .02, 'grey'), D.cube(.3, .14, .02, 0, 0, .72, 'glass'))); pat(D, T(s*x, PB+1.45, z) @ RY(s*2.75), lambda: D.lathe([(.11, .6), (.11, .95), (.15, .98), (.15, 1.2), (0, 1.2)], 0, 0, 0, 'z', 14, 'grey'))
        big_glasses(D, s*2.05, PB, -46.6, s*1.7, .14); voicepipes(D, s*1.2, PB, -42.5, pi, 2, 1.05)
        ladderway(D, s*1.55, -47.6, PA, -46.75, PB, .44) if False else D.rungs(s*2.1, PA+.2, PB-2.5, -43.0, 'x+' if s > 0 else 'x-', .4, .33, .1)
    D.lathe([(1.4, 0), (1.4, .1), (1.2, .2), (1.2, 1.5), (1.5, 1.62), (1.5, 1.72), (0, 1.72)], 0, PB, -46.0, 'y', 40, 'grey'); [D.ring(1.21, .024, 0, PB+v, -46.0, 'y', 40, 5, 'grey') for v in (.5, 1.1)]; director(D, 0, PB+1.72, -46.0, pi)


def lamps_(L):
    for s in (1, -1): L.extend([('sl_jpn110', s*SL1[0], SG-.35+.52, SL1[1], s), ('sl_jpn60', s*SL2[0], SG+1.14, SL2[1], s)])


def build_all(out):
    for f in (deckhouse, foot, compass, after_deck, lamp_deck, platforms, yard_deck, spine, foretop): f(out)


KINDS, SEATS, SHEET, LAMPS, FIT, CRISP = {}, [], {}, [], {}, .07
VIEWS = {'side': ((90, 28, 25), (0, 28, 25), 26), 'front': ((0, 28, 118), (0, 28, 25), 21), 'kit': ((60, 44, 78), (0, 28, 25), 27), 'aft': ((36, 34, -24), (0, 27, 23), 40), 'head': ((22, 50, 48), (0, 42.5, 26), 34), 'low': ((-18, 9, 52), (0, 16, 29), 46), 'mid': ((17, 33, 47), (0, 30, 27), 38), 'foot': ((24, 26, 54), (0, 17, 28), 42)}


def build():
    global CT0
    if CT0 is None: CT0 = lambda z: 7.7
    out = []; build_all(out); return out, {}
