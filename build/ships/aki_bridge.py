"""Steel Currents: Naval Battles. The tower of the Aki, a hybrid battleship of the game's own: a closed tower of the Yamato's
time and not a pagoda, but busier. From below: a broad foot with a ship's stem for a face; the wing deck behind it for her
signal lamps, its bulwark in flat facets on deep pierced webs; two shielded 25 mm hung out on cones either side of it; the
compass bridge glazed round its face, wider than what it stands on; on its roof the sights of her high-angle guns in their
hoods, a director, lookouts behind rolled splinter mats; the shaft drawn in as it climbs, a pair of armoured hoods for the
night sights grown out of either after quarter; the horns' little decks; the fighting bridge with its long slits, its visor
and the knees under it; the top, a fifteen-metre rangefinder with a mattress aerial on either arm, her director and a mast of
direction-finding loops. The make-up is after pictures of detailed models of such a ship and photographs of the Yamato and the
Musashi; its sizes are the game's. Metres: x to port, z ahead of her middle, y over her waterline. Outlines run up her port
side, aft forward."""
import mutsu_bridge as mb
from mutsu_bridge import *
import fine as fn
from kongo_bridge import seamed, slot
from ijn import horn22

BY, WD, CB, L1, HP, HN, FB, HD_ = 15.6, 21.4, 21.9, 24.75, 27.4, 30.7, 32.1, 35.9                     # the foot, the wing deck, the compass bridge's floor, its roof, the hoods, the horns, the fighting bridge, the top
S0 = [(2.4, -6.4), (4.2, -5.7), (4.85, -3.4), (4.85, 1.6), (4.0, 4.4), (1.5, 6.9), (0, 7.15)]
S1 = [(2.3, -6.0), (4.0, -5.2), (4.6, -3.2), (4.6, 1.6), (3.8, 4.3), (1.4, 6.7), (0, 6.95)]
C1_ = [(2.6, -5.0), (4.7, -4.2), (5.3, -2.0), (5.3, 1.9), (4.4, 5.0), (1.8, 7.75), (0, 8.0)]
S2 = [(1.9, -4.7), (3.3, -3.9), (3.85, -1.9), (3.8, 1.2), (3.0, 3.3), (1.2, 4.75), (0, 4.95)]
S3 = [(1.7, -4.1), (2.9, -3.4), (3.3, -1.6), (3.25, 1.1), (2.6, 3.0), (1.1, 4.3), (0, 4.5)]
OT = [(2.0, -4.7), (3.5, -4.0), (4.1, -1.9), (4.1, 1.5), (3.3, 3.9), (1.4, 5.7), (0, 5.95)]
RAIL1 = False
T1 = (6.7, 19.2, 3.6)                                                                    # a shielded triple 25 mm a side
SL = (5.6, -6.6)                                                                         # a 110 cm lamp a side on the wing deck
mixo = lambda a, b, t: [(lerp(p[0], q[0], t), lerp(p[1], q[1], t)) for p, q in zip(a, b)]
def soft(o): return [o[0]]+rnd(o, 2)[1:-1]+[o[-1]]
def ring3(o, y, k=1.0, c=0.0): return [(x*k, y, c+(z-c)*k) for x, z in mirror(o)]


class Shaft:
    """A storey of her tower drawn in as it rises: its two outlines, its plates' laps and straps, and what is let into its side at a height."""
    def __init__(s, a, b, y0, y1): s.a, s.b, s.y0, s.y1 = soft(a), soft(b), y0, y1
    def at(s, y, e=0.0): o = mixo(s.a, s.b, (y-s.y0)/(s.y1-s.y0)); return [(x*(1+e/4), z*(1+e/5)) for x, z in o]
    def draw(s, B, laps=(), every=1.35):
        B.loft([ring3(s.at(y), y) for y in run_(s.y0, s.y1, 1.2)], 'grey', caps=False); [B.tube(ring3(s.at(y, .012), y), .028, 5, 'grey', closed=True) for y in laps]
        n = max(3, round(Line(s.a).L/every)); A_, Z_ = Line(s.a), Line(s.b)
        for i in range(n):
            t = (i+.5)/n
            for sg in (1, -1):
                (x0, z0), (x1, z1) = A_.at(A_.L*t), Z_.at(Z_.L*t); B.tube([(sg*lerp(x0, x1, k/3)*1.003, lerp(s.y0+.05, s.y1-.05, k/3), lerp(z0, z1, k/3)*1.003) for k in range(4)], .02, 4, 'grey')
        for y in run_(s.y0+.35, s.y1-.35, .62):                                         # rivets along the laps
            pass
    def let(s, y, ts, fn_, sides=(1, -1), off=.02):
        for sg in sides:
            L_ = Line(S_(s.at(y), sg))
            for t in ts: s_ = t if t < 1 else t/L_.L; yield L_.frame(L_.L*(s_ if sg > 0 else 1-s_), y, off), sg


def ports_(B, S, y, ts, r=.16):
    for m, _ in S.let(y, ts, None): B.push(m); B.port(0, 0, 0, 'z+', r); B.pop()
def doors_(B, S, y, ts, sides=(1, -1), w=.68, h=1.6):
    for m, _ in S.let(y+.07, ts, None, sides, .015): B.push(m); B.door(0, 0, 0, 'z+', w, h); B.pop()
def slit(B, S, y, ts, w=.8, h=.3):
    """A shuttered look-out in thick plate: its frame, the dark behind it, the lid hinged up over it."""
    for m, _ in S.let(y, ts, None): B.push(m); B.box(w+.2, h+.2, .08, 0, 0, .02, .03, 'grey'); B.cube(w, h, .03, 0, 0, .06, 'black'); B.box(w+.16, .05, .26, 0, h/2+.12, .12, .015, 'grey'); [B.box(.05, .1, .1, e*w*.42, h/2+.14, .04, .01, 'dark') for e in (-1, 1)]; B.pop()


def pod(B, o, y, d, root, k=.12, rim_=True):
    """What a hood or a gun hangs on: plate drawn from the platform's rim down and in to the tower's side, in a curve, seamed as it was welded up. `root`: where it runs out, x and z."""
    n = 9; R_ = []
    for i in range(n+1): t = i/n; q = (1-t)**.62*(1-k)+k if t < 1 else k; R_.append([(root[0]+(x-root[0])*q, y-d*t**1.1, root[1]+(z-root[1])*q) for x, z in o])
    B.loft(R_, 'grey', caps=True); m = len(o); [B.tube([(r[j][0], r[j][1], r[j][2]) for r in R_], .018, 4, 'grey') for j in range(0, m, max(1, m//8))]; B.tube([(x, y, z) for x, z in o], .05, 6, 'grey', closed=True) if rim_ else None; B.tube([(p[0], p[1], p[2]) for p in R_[4]], .022, 4, 'grey', closed=True)


def hood(B, x, y, z, yaw, R=.98, h=2.0):
    """An armoured hood over a pair of night glasses: a round shell and a domed crown, cut open before them from the sill up and back over the brow, a coaming round the cut."""
    with B.at(T(x, y, z) @ RY(yaw)):
        g = .62; sill = .78; N = 30; a0 = math.asin(g/R); an = [lerp(a0, 2*pi-a0, i/N) for i in range(N+1)]; pr = [(R, 0), (R, h*.62), (R*.95, h*.78), (R*.8, h*.92), (R*.5, h), (.0, h*1.02)]
        P_ = lambda a, r, v: (r*math.sin(a), v, r*math.cos(a)); back = lambda a: a
        for k, e in ((1.0, 0), (.955, 1)): grid(B, [[P_(a, r*k, v*(1 if not e else .975)) for a in an] for r, v in pr], 'grey' if not e else 'dark', flip=not e)
        fa = [lerp(-a0, a0, i/6) for i in range(7)]; grid(B, [[P_(a, R, 0) for a in fa], [P_(a, R, sill) for a in fa]], 'grey', flip=False); grid(B, [[P_(a, R*.955, 0) for a in fa], [P_(a, R*.955, sill) for a in fa]], 'dark', flip=True); grid(B, [[P_(a, R, sill) for a in fa], [P_(a, R*.955, sill) for a in fa]], 'grey')
        B.add([P_(0, 0, h*1.02)]+[P_(a, r, v) for r, v in pr[3:5] for a in (-a0*.9, a0*.9)], [(1, 2, 4, 3), (3, 4, 2, 1), (3, 4, 0), (0, 4, 3)], 'grey')                    # the crown runs on over the glasses
        for s in (1, -1): B.tube([P_(s*a0, r*1.005, v) for r, v in [(R, sill)]+pr[1:4]], .035, 6, 'grey')
        B.tube([P_(a, R*1.005, sill) for a in fa], .035, 6, 'grey'); [B.tube([P_(a, R*1.004, v) for a in an], .02, 4, 'grey') for v in (.12, h*.6)]; B.tube([P_(a, R*.8, h*.925) for a in fa], .03, 5, 'grey')
        big_glasses(B, 0, 0, .05, 0, .1)


def mats(B, o, y, h=1.0, r=.15):
    """Rolled hammocks and rope mats lashed along a screen against splinters: three rolls one over another, their lashings."""
    L_ = Line(o); n = max(2, round(L_.L/1.15))
    for k in range(3):
        v = y+.18+k*(h-.2)/3+r*.5
        for i in range(n):
            a, b = L_.L*(i+.04)/n, L_.L*(i+.96)/n; q = [a, a+.06, (a+b)/2, b-.06, b]; pts = [tuple(L_.frame(t, v, r*.95) @ Vector((0, 0, 0))) for t in q]; B.tube(pts, r, 9, 'canvas' if MATS else 'wood'); [B.tube([tuple(L_.frame(t+e, v, r*.95) @ Vector((0, r*1.06*math.cos(w), r*1.06*math.sin(w)))) for w in [2*pi*j/8 for j in range(8)] for e in (0,)], .016, 4, 'dark', closed=True) for t in (a+.2, (a+b)/2, b-.2)]
MATS = True


# ---- the foot ----------------------------------------------------------------------------------------------------------------------------------------
def foot(out):
    B = P('Tower_Foot'); B.crease = 32; out.append(B); S = Shaft(S0, S1, BY-.03, CB-.05); S.draw(B, (BY+.08, 17.3, 19.1, 20.7)); L0 = Line(S.at(18)).L
    ports_(B, S, 18.3, [t/L0 for t in run_(1.7, L0-1.1, 1.3) if abs(t-5.9) > .8 and abs(t-10.4) > .8]); ports_(B, S, 20.1, [t/L0 for t in run_(1.4, 5.2, 1.3)]); doors_(B, S, BY, (4.6/L0, 9.3/L0)); slit(B, S, 20.3, [t/L0 for t in (9.4, 11.0, 12.5)], .7, .26)
    B.prism([(x*.995, z*.995) for x, z in mirror(S1)], CB-.12, CB-.02, 'grey')
    for m, sg in S.let(17.0, (2.6/L0, 7.4/L0), None): B.push(m); louvre(B, .9, .75); B.pop()
    B.push(T(0, 0, -6.4) @ RX(.055)); [B.port(x, 18.2, .03, 'z-', .16) for x in (-1.6, 1.6)]; B.pop(); B.push(T(0, BY+.06, -6.42) @ RY(pi)); B.door(0, 0, 0, 'z+', .72, 1.62); B.pop()
    B.tube([(0, y, z) for y, z in ((BY, 7.2), (CB-.1, 7.0))], .07, 8, 'grey')                       # the bar down her stem
    for s in (1, -1):
        for t, y0, y1 in ((3.4, BY, WD-.2), (12.0, BY, CB-.2)): L_ = Line(S_(S.at(18), s)); steam(B, [tuple(Line(S_(S.at(y), s)).frame((t if s > 0 else L_.L-t), y, .13) @ Vector((0, 0, 0))) for y in (y0, (y0+y1)/2, y1)], .08, .1, 1.4)
        for y in run_(BY+.3, CB-.3, .36): m = next(S.let(y, (.44,), None, (s,), .0))[0]; q = [tuple(m @ Vector(v)) for v in ((-.21, 0, 0), (-.21, 0, .13), (.21, 0, .13), (.21, 0, 0))]; B.tube(q, .016, 4, 'rail')
        # the shielded 25 mm: a round floor on a long cone that runs out against her side
        x, y, z = T1; o = [(s*x+1.62*math.sin(a), z+1.62*math.cos(a)) for a in [2*pi*i/40 for i in range(40)]]; pod(B, o, y-.14, 2.9, (s*4.5, z), .1); B.prism(o, y-.15, y-.002, 'grey'); B.prism([(s*4.3, z-1.2), (s*x, z-1.6), (s*x, z+1.6), (s*4.3, z+1.2)][::s], y-.15, y, 'grey'); lines_on(B, ring_of(s*x, z, 1.56, *((-.5, pi+.5) if s > 0 else (pi-.5, 2*pi+.5)), 16), y, h=.85, wires=2, every=.8) if RAIL1 else None
        B.push(T(s*4.62, y, z-1.6) @ RY(s*pi/2)); B.door(0, .02, 0, 'z+', .6, 1.5); B.pop()


# ---- the wing deck behind it ----------------------------------------------------------------------------------------------------------------------------
WO = [(0, -9.9), (3.4, -9.9), (5.9, -9.2), (7.4, -7.4), (7.6, -5.0), (7.0, -3.2), (5.6, -2.2), (4.6, -1.9)]
def wing_deck(out):
    B = P('Wing_Deck'); B.crease = 30; out.append(B); o = WO; f = mirror(o); y = WD; B.prism(f, y-.12, y-.002, 'grey', top=False); B.prism(f, y-.002, y, 'deck', bottom=False); tread(B, f, y, .64); under(B, o, y, .55, -4.6, 1.05, 1.15, (.72,)); B.tube([(x, y-.06, z) for x, z in f], .06, 6, 'grey', closed=True)
    # its bulwark leans out a little, flat from corner to corner, a rolled lip, a knee inside at every strap
    w = whole(o); w = [(x, z) for x, z in w if not (abs(x) < 5 and z > -2)]; q = whole(WO[1:-1]); q = [(-x, z) for x, z in WO[1:-1]][::-1]+WO[1:-1]; hi = lambda k: [(x*1.035, y+1.12, -5+(z+5)*1.035) for x, z in q]; lo_ = [(x, y-.1, z) for x, z in q]; B.loft([lo_, hi(0)], 'grey', caps=False, closed=False) if False else grid(B, [lo_, hi(0)], 'grey'); grid(B, [[(a*.994, b, -5+(c+5)*.994) for a, b, c in r] for r in (lo_, hi(0))], 'grey', flip=True); B.tube(hi(0), .055, 6, 'grey'); L_ = Line(q)
    for i in range(round(L_.L/1.1)+1):
        t = L_.L*(i+.5)/(round(L_.L/1.1)+1); m = L_.frame(t, y, 0); B.push(m); B.box(.12, 1.1, .02, 0, .52, .06, .005, 'grey'); [B.lathe([(.025, 0), (.02, .02), (0, .025)], e, v, .07, 'z', 6, 'grey') for v in (.1, .4, .7, 1.0) for e in (-.04, .04)] if i % 2 else None; B.add([(0, 0, -.05), (0, 1.0, .02), (0, 0, -.5)], [(0, 1, 2), (2, 1, 0)], 'grey'); B.pop()
    for s in (1, -1):
        x, z = SL; B.lathe([(.95, 0), (.95, .08), (.74, .16), (.7, .72), (.92, .8), (.92, .88), (0, .88)], s*x, y, z, 'y', 36, 'grey'); LAMPS.append(('sl_jpn110', s*x, y+.88, z, s))
        lamp60(B, s*6.6, y, -4.3, s*1.6); big_glasses(B, s*3.4, y, -9.0, s*2.7, .1); big_glasses(B, s*1.6, y, -9.2, s*3.0, .1); B.locker(s*3.9, y, -7.4, 1.0, .8, .5, s*pi/2, 'grey'); B.locker(s*5.1, y, -4.0, .8, .7, .42, s*pi/2, 'grey'); stand_box(B, s*2.5, y, -6.9, pi, 1); voicepipes(B, s*.7, y, -9.3, pi, 2, 1.05); mb.hooded(B, s*4.6, y, -8.6, s*2.5)
        B.stairs((s*1.6, y, -9.0), (s*1.6, L1-.05, -6.4), .62) if s > 0 else B.stairs((s*2.6, BY, -9.4), (s*2.6, y-.08, -6.9), .62)
        [B.tube([(s*a, BY, b), (s*c, y-.14, d)], .12, 12, 'grey') for a, b, c, d in ((5.2, -8.2, 6.3, -8.2), (3.0, -9.0, 3.2, -9.3))]
        B.push(T(s*3.1, y+.06, -5.82) @ RY(pi+s*.35)); B.door(0, 0, 0, 'z+', .66, 1.55); B.pop()


# ---- the compass bridge ----------------------------------------------------------------------------------------------------------------------------------
def compass(out):
    B = P('Compass_Bridge'); B.crease = 32; out.append(B); o = soft(C1_); y1, h = CB+1.32, .74; top = L1-.1; f = mirror(o)
    B.loft([ring3(soft(S1), CB-.62), ring3(mixo(soft(S1), o, .55), CB-.3), ring3(o, CB)], 'grey', caps=False); B.prism(f, CB-.03, CB, 'deck', bottom=False); tread(B, f, CB, .7); k = next(i for i, p in enumerate(o) if p[1] > .2 and p[0] > 4); w = o[k:]; fw = whole(w); L_ = Line(fw); bk = o[:k+1]
    B.wall(fw, CB-.02, y1, .05); B.wall(fw, y1+h, top, .05); framed(B, L_, y1, h, .62, visor=.2, wipe=2); plated(B, outset(fw, .015), CB+.02, y1-.06, 1.0); [B.tube([(x, y, z) for x, z in outset(fw, .02)], .03, 5, 'grey') for y in (y1-.03, y1+h+.05, CB+.66)]
    for s in (1, -1):
        q = S_(bk, s); q = q if s > 0 else q; B.wall(q, CB-.02, top, .05); seamed(B, bk, CB+.05, top, 1.15) if s > 0 else None; M = Line(q); g = lambda t: t if s > 0 else M.L-t
        for t in (1.5, 2.9, 6.0): B.push(M.frame(g(t), CB+1.7, .03)); B.port(0, 0, 0, 'z+', .16); B.pop()
        B.push(M.frame(g(4.4), CB+.06, .03)); B.door(0, 0, 0, 'z+', .7, 1.6); B.pop()
        for z, a in ((1.2, 1.55), (2.8, 1.45), (4.6, 1.1)): big_glasses(B, s*(4.45-.42*max(0, z-2)), CB, z, s*a, .12)
        voicepipes(B, s*1.0, CB, 7.0, 0, 3, 1.0); stand_box(B, s*2.2, CB, 4.4, s*.5, 1)
        # wings no wider than a man, out of the doors
        q = [(5.0, -2.6), (6.5, -2.2), (6.7, .4), (6.3, 1.5), (5.2, 1.8)]; u = S_(q, s); B.prism(u, CB-.1, CB, 'grey'); lines_on(B, S_([(6.45, -2.15), (6.62, .4), (6.25, 1.45), (5.3, 1.72)], s), CB, every=.8); [knee(B, (s*4.7, z), (s*6.5, z), CB-.1, .9, .05, True, .12) for z in (-1.7, -.4, .9)]; big_glasses(B, s*6.0, CB, .4, s*1.5, .12)
    B.prism([(x*.99, z) for x, z in mirror([(2.6, -4.98), (2.6, -.4)])], CB, top, 'grey', top=False, bottom=False); tb.compass_stand_(B, 0, CB, 5.4); B.box(1.6, .9, .8, 0, CB+.45, 1.8, .04, 'wood')


# ---- its roof: the high-angle sights, the lookouts ------------------------------------------------------------------------------------------------------------
RO = [(0, -7.0), (3.2, -6.8), (5.0, -5.4), (5.7, -2.6), (5.7, 2.0), (4.8, 5.3), (2.2, 8.0), (0, 8.35)]
def sights(out):
    B = P('Sight_Deck'); B.crease = 32; out.append(B); o = rnd(RO, 1); y = L1; deckp(B, o, y, .1, .62); under(B, o, y, .74, .4, .95, .3, ()); fw = [p for p in o if p[1] > 1.6]; af = [p for p in o if p[1] < 1.9]; bulwark(B, fw, y, 1.05, closed=False)
    for s in (1, -1):
        a = S_([p for p in af if p[0] > 3], s); screen(B, a, y-.05, y+1.0, .9, plates=False); mats(B, a, y, 1.0); lines_on(B, S_([(0, -6.95), (3.1, -6.75)], s), y, every=.9)
        # a hood at either bow on a turned stand, its little pod under it
        x, z = 3.75, 5.6; c = [(s*x+1.12*math.sin(t), z+1.12*math.cos(t)) for t in [2*pi*i/36 for i in range(36)]]; pod(B, c, y-.02, .95, (s*3.0, z-1.0), .35); B.prism(c, y-.06, y+.34, 'grey'); hood(B, s*x, y+.34, z, s*.55, 1.02, 2.0)
        for z_, a_ in ((2.7, 1.45), (1.0, 1.57), (-.7, 1.6), (-3.6, 1.9)): big_glasses(B, s*4.75, y, z_, s*a_, .16)
        B.locker(s*4.4, y, -4.7, .8, .7, .42, s*2.2, 'grey'); voicepipes(B, s*2.6, y, 6.5, s*.4, 2, 1.0); B.locker(s*2.0, y, -6.2, .9, .7, .42, pi, 'grey')
    # the director for her high-angle guns ahead of the shaft, on a glazed drum
    z = 6.35; B.lathe([(1.25, y), (1.25, y+.1), (1.1, y+.18), (1.1, y+1.0), (1.22, y+1.08), (1.22, y+1.2), (0, y+1.2)], 0, 0, z, 'y', 44, 'grey'); [pu(B, T(0, y+.62, z) @ RY(a)) and (B.box(.4, .3, .06, 0, 0, 1.09, .02, 'grey'), B.cube(.3, .2, .03, 0, 0, 1.12, 'glass'), B.pop()) for a in (-1.2, -.6, 0, .6, 1.2)]; ha_director(B, 0, y+1.16, z, 0)


# ---- the shaft, its hoods, the horns ----------------------------------------------------------------------------------------------------------------------------
def shaft(out):
    B = P('Tower'); B.crease = 32; out.append(B); S = Shaft(S2, S3, L1-.02, FB-.55); S.draw(B, (L1+.08, 26.6, 28.5, 30.4)); L0 = Line(S.at(28)).L; doors_(B, S, L1, (3.2/L0,)); ports_(B, S, L1+1.7, [t/L0 for t in (1.0, 5.0, 6.4, 9.0)]); ports_(B, S, 29.4, [t/L0 for t in (6.6, 7.8, 9.2)]); slit(B, S, 27.7, [t/L0 for t in (8.4, 9.8)], .6, .26); ports_(B, S, 30.9, [t/L0 for t in (1.2, 2.6, 4.2)])
    for s in (1, -1):
        # two hoods side by side on one pod grown out of her after quarter
        A_, C_ = (4.15, -3.5), (4.75, -1.35); o = []; R = 1.12
        for (cx, cz), a0, a1 in ((A_, .27-pi/2+pi, .27+pi/2+pi), (C_, .27-pi/2, .27+pi/2)): o += [(cx+R*math.sin(a), cz+R*math.cos(a)) for a in [lerp(a0, a1, i/14) for i in range(15)]]
        o = [(s*x, z) for x, z in o]; o = o if s > 0 else o[::-1]; pod(B, o, HP, 2.0, (s*3.4, -2.3), .22); B.prism(o, HP-.03, HP+.02, 'grey'); hood(B, s*A_[0], HP+.02, A_[1], s*2.1, 1.02, 2.1); hood(B, s*C_[0], HP+.02, C_[1], s*1.55, 1.02, 2.1); [B.beam((s*3.0, HP+v, z), (s*x, HP+v, z), .5, .14, 'grey') for v in (.1, 1.2) for x, z in (A_, C_)]
        # the horns' deck, a flat leaf on a web, a rail round it
        q = [(3.1, -.9), (5.0, -.5), (6.0, .5), (6.0, 1.9), (5.0, 2.7), (2.7, 2.9)]; u = S_(q, s); B.prism(u, HN-.09, HN, 'grey'); B.tube([(x, HN-.05, z) for x, z in u], .045, 5, 'grey', closed=True); lines_on(B, S_(q[1:5], s), HN, every=.75); n = 7; w0 = [(3.05, -.6), (3.0, 1.0), (2.75, 2.4)]
        for z, d in ((-.2, 1.6), (.95, 2.3), (2.1, 1.6)): B.push(T(s*3.0, HN-.09, z) @ RY(s*pi/2)); l = 2.75; B.side([(0, 0), (l, 0), (l, -.12), (l*.5, -d*.4), (0, -d)], .05, 0, [[(l*t+.14*math.cos(a), -.32+.14*math.sin(a)) for a in [2*pi*j/12 for j in range(12)]] for t in (.2, .42)], mat='grey'); B.pop()
        horn22(B, s*5.1, HN+.15, 1.9, s*.55); horn22(B, s*5.2, HN+.15, .3, s*2.1); B.locker(s*3.7, HN, 1.0, .6, .5, .4, s*pi/2, 'grey')
        # the lookouts' perch on her face, halfway
    q = [(1.5, 4.0), (1.9, 5.0), (1.5, 6.1), (0, 6.35)]; o = [q[0]]+rnd(q, 1)[1:]; y = 28.3; B.prism(whole(o), y-.09, y, 'grey'); screen(B, whole(o), y-.08, y+1.0, .8, plates=True); [knee(B, (x, 4.3), (x, 6.0), y-.09, 1.3, .05, True, .1) for x in (-.9, 0, .9)]; [big_glasses(B, x, y, 5.5, x*.5, .12) for x in (-.85, .85)]; B.lathe([(.5, y), (.45, y+.6), (.72, y+.72), (.72, y+1.5), (.6, y+1.7), (0, y+1.76)], 0, 0, 5.0, 'y', 28, 'grey'); arm_rf(B, 0, y+1.15, 5.0, 2.2, .13)
    # ladders up her after face, a landing between them
    z = -4.75; y = 28.0; B.prism(mirror([(1.5, -6.3), (1.5, -3.9)]), y-.08, y, 'grey'); lines_on(B, [(1.45, -4.6), (1.45, -6.25), (-1.45, -6.25), (-1.45, -4.6)], y, every=.8); [knee(B, (x, -4.3), (x, -6.2), y-.08, 1.2, .05, True, .1) for x in (-1.1, 1.1)]; B.stairs((-.9, L1, -6.6), (-.9, y-.02, -5.4), .55) if False else ladderway(B, -.8, -6.7, L1, -5.5, y, .56); ladderway(B, .8, -5.95, y, -5.0, FB-.1, .56)
    for s in (1, -1): steam(B, [(s*2.2, L1, -4.75), (s*2.0, 28.4, -4.55), (s*1.85, FB-.4, -4.4)], .07, .1, 1.3)


# ---- the fighting bridge ------------------------------------------------------------------------------------------------------------------------------------------
def fighting(out):
    B = P('Fighting_Bridge'); B.crease = 32; out.append(B); o = soft(OT); y1, h = FB+1.12, .62; f = mirror(o); top = HD_-.7
    B.loft([ring3(soft(S3), FB-.62), ring3(mixo(soft(S3), o, .5), FB-.34), ring3(o, FB)], 'grey', caps=False); B.prism(f, FB-.03, FB, 'deck', bottom=False); L_ = Line(f+[f[0]])
    # shut in all round: thick plate to the sill, a band of windows from one after quarter round her face to the other, more plate over it
    B.wall(f, FB-.02, y1, .05, closed=True); B.wall(f, y1+h, top, .05, closed=True); bk = o[0]; w = [p for p in o if p[1] > -4.2]; framed(B, Line(whole(w)), y1, h, .6, visor=.16, wipe=2); af = [p for p in o if p[1] <= -4.2]+[w[0]]; B.wall([(-x, z) for x, z in af[::-1]]+af, y1-.03, y1+h+.03, .05); [B.tube(ring3(o, y, 1.004), .03, 5, 'grey', closed=True) for y in (y1-.03, y1+h+.05, FB+.5)]; seamed(B, o, FB+.05, y1-.05, .95); B.push(T(0, FB+.06, -4.72) @ RY(pi)); B.door(0, 0, 0, 'z+', .62, 1.5); B.pop()
    # the visor ahead: a leaf of plate standing out over the windows on a comb of knees, a second row of slits above it
    a = [p for p in o if p[1] > .2]; v = whole(a); y = y1+h+.24; e = outset(v, .72) if False else [(x*1.17, z*1.13) for x, z in v]; grid(B, [[(x, y, z) for x, z in v], [(x, y-.1, z) for x, z in e]], 'grey'); grid(B, [[(x, y-.05, z) for x, z in v], [(x, y-.15, z) for x, z in e]], 'grey', flip=True); B.tube([(x, y-.12, z) for x, z in e], .04, 6, 'grey'); V = Line(v); E_ = Line(e); n = 17
    for i in range(n): t = (i+.5)/n; p, q = V.at(V.L*t), E_.at(E_.L*t); B.add([(p[0], y+.0, p[1]), (q[0], y-.08, q[1]), (p[0], y+.62, p[1])], [(0, 1, 2), (2, 1, 0)], 'grey')
    # the comb under her top, pierced
    r = lambda k, y_: ring3(o, y_, k); B.loft([r(1.0, top-.02), r(1.05, top+.2), r(1.13, HD_-.1)], 'grey', caps=False); C = Line(f); m = 34
    for i in range(m): t = C.L*(i+.5)/m; x, z = C.at(t); B.add([(x, top-.35, z), (x*1.12, HD_-.12, z*1.12), (x, HD_-.12, z)], [(0, 1, 2), (2, 1, 0)], 'grey')
    for s in (1, -1):
        # her signal yard, out and aft from her shoulder: a tapered box girder, pierced, its foot-rope and blocks
        a, b = Vector((s*3.3, HD_-.62, -2.6)), Vector((s*8.6, HD_-.1, -6.2)); d = b-a; l = d.length; d.normalize(); w_ = math.atan2(d.x, d.z); B.push(T(*a) @ RY(w_) @ RX(-math.asin(d.y)))
        for x in (-.26, .26): B.side([(0, -.42), (0, .12), (l, .06), (l, -.1)], .035, x, [[(l*t+(.15-.09*t)*math.cos(q), -.12+.08*t+(.15-.09*t)*math.sin(q)) for q in [2*pi*j/10 for j in range(10)]] for t in (.07, .16, .25, .34, .43, .52, .61, .7, .79, .88)], mat='grey')
        grating(B, -.25, .25, .1, l-.05, .1, .2, 'x', 'dark', .03); B.add([(-.26, -.42, 0), (.26, -.42, 0), (.26, -.1, l), (-.26, -.1, l)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); [B.tube([(x, .1, l*t), (x, .95, l*t)], .016, 4, 'rail') for t in (.04, .24, .44, .64, .84, .99) for x in (-.26, .26)]; [B.tube([(x, .92, 0), (x, .92, l)], .013, 4, 'rail') for x in (-.26, .26)]
        for t in (.3, .4, .5, .6, .7, .8, .92): B.lathe([(.035, 0), (.07, -.05), (.07, -.15), (0, -.2)], 0, -.26, l*t, 'y', 8, 'dark')
        B.lathe([(.09, 0), (.09, .16), (.17, .24), (.17, .5), (0, .56)], 0, .1, l*.97, 'y', 12, 'grey'); B.lathe([(.04, .5), (.02, 1.7), (0, 1.7)], 0, 0, l*.97, 'y', 8, 'grey'); B.pop(); B.rod((s*3.2, FB+.2, -3.2), tuple(a.lerp(b, .45)-Vector((0, .25, 0))), .055, 8, 'grey')


# ---- the top -----------------------------------------------------------------------------------------------------------------------------------------------------------
TO = [(0, -5.7), (2.4, -5.5), (4.0, -4.6), (4.65, -2.2), (4.65, 1.6), (3.8, 4.4), (1.8, 6.5), (0, 6.8)]
def top_(out):
    A = P('Tower_Top'); A.crease = 30; out.append(A); o = rnd(TO, 2); y = HD_; deckp(A, o, y, .1, .6); m = mirror(o); r = lambda k, v: [(x*k, v, z*k) for x, z in m]; yb = y+1.0; A.loft([r(.995, y-.1), r(1.03, yb), r(1.015, yb), r(.98, y-.03)], 'grey', caps=False); [A.tube(r(k, v), t, 6, 'grey', closed=True) for k, v, t in ((1.024, yb, .045), (1.0, y-.1, .03), (1.012, y+.5, .018))]; M = Line(m+[m[0]])
    for i in range(34): t = M.L*(i+.5)/34; x, z = M.at(t); A.tube([(x*.998, y-.1, z*.998), (x*1.033, yb-.03, z*1.033)], .022, 5, 'grey'); A.add([(x*.98, y, z*.98), (x*1.005, y+.85, z*1.005), (x*.88, y, z*.88)], [(0, 1, 2), (2, 1, 0)], 'grey')
    windscreen(A, [(x*1.03, z*1.03) for x, z in whole([p for p in o if p[1] > 1])], yb, .15, .24, .8)
    for s in (1, -1): [big_glasses(A, s*x, y, z, s*a, .18) for x, z, a in ((3.95, .9, 1.55), (3.9, -.8, 1.6), (3.8, 2.4, 1.4), (3.1, 4.1, 1.0), (1.9, 5.5, .5), (3.7, -3.0, 2.0))]; voicepipes(A, s*.6, y, 6.0, 0, 2, .95); A.locker(s*2.2, y, -4.7, .8, .6, .4, pi, 'grey')
    # the fifteen-metre rangefinder's house on its roller path: lap-plated, doors, sights in its face, the arms on their lattice brackets, an aerial on each
    A.lathe([(2.5, y), (2.5, y+.12), (2.3, y+.2), (2.3, y+.62), (2.44, y+.7), (2.44, y+.84), (0, y+.84)], 0, 0, 0, 'y', 60, 'grey'); [pu(A, T(2.32*math.sin(a), y+.42, 2.32*math.cos(a)) @ RY(a)) and (A.box(.08, .44, .08, 0, 0, 0, .01, 'grey'), A.pop()) for a in [2*pi*i/24 for i in range(24)]]
    y0, y1 = y+.86, y+3.0; hz = soft([(1.7, -3.1), (2.35, -2.3), (2.45, -.6), (2.45, 1.2), (1.9, 2.3), (0, 2.65)]); H = lambda k, v: ring3(hz, v, k); A.loft([H(.97, y0-.04), H(1.0, y0+.05), H(1.0, y1-.2), H(.94, y1)], 'grey'); [A.tube(H(1.004, v), .024, 5, 'grey', closed=True) for v in (y0+.3, y1-.24)]; seamed(A, hz, y0+.06, y1-.25, .85); yr = y+1.95; arm_rf(A, 0, yr, .1, 15.2, .5)
    for s in (1, -1):
        A.lathe([(.86, 2.3), (.84, 2.7), (.66, 3.3), (.52, 3.6)], 0, yr, .1, 'x' if s > 0 else '-x', 32, 'grey')
        for v, z in ((.5, -1.5), (-.62, -1.5), (.5, 1.2), (-.62, 1.2)): A.rod((s*2.3, yr+v, z), (s*5.6, yr+(.42 if v > 0 else -.44), .1+(.24 if z > 0 else -.24)), .05, 7, 'grey')
        for a, b in (((2.3, .5, -1.5), (3.9, -.52, -.85)), ((3.9, .46, -.85), (2.3, -.62, -1.5)), ((3.9, .46, -.85), (5.6, -.44, -.14))): A.rod((s*a[0], yr+a[1], a[2]), (s*b[0], yr+b[1], b[2]), .032, 5, 'grey')
        A.push(T(s*1.35, y0+.03, 2.44) @ RY(s*.42)); A.door(0, 0, 0, 'z+', .56, 1.3) if False else (A.box(.5, .4, .12, 0, 1.2, .0, .03, 'grey'), A.cube(.36, .24, .03, 0, 1.2, .07, 'glass'), A.box(.58, .05, .22, 0, 1.44, .08, .01, 'grey')); A.pop(); A.push(T(s*1.0, y0+.05, -3.06) @ RY(pi)); A.door(0, 0, .02, 'z+', .56, 1.3); A.pop()
        [A.rod((s*x, yr+.45, .1), (s*x, yr+1.05, .1), .06, 7, 'grey') for x in (4.0, 6.4)]; A.box(3.6, .1, .3, s*5.2, yr+1.02, .1, .02, 'grey'); radar21(A, s*5.2, yr+1.08, .2, 3.9, 1.35)
        lines_on(A, S_([(.4, 2.2), (1.7, 1.9), (2.15, .9), (2.15, -.7), (2.05, -2.0), (1.5, -2.7)], s), y1, h=.85, wires=2, every=.9)
    A.lathe([(1.35, y1-.02), (1.35, y1+.1), (1.2, y1+.18), (1.2, y1+.5), (0, y1+.5)], 0, 0, .5, 'y', 44, 'grey'); main_director(A, 0, y1+.45, .5)
    # her loops and her little mast on the after end of the house
    z = -2.5; us.pole(A, (0, y1, z), (0, y1+7.4, z-.5), table([(y1, .11), (y1+7.4, .04)]), 12)
    for v, R in ((y1+3.0, .62), (y1+4.5, .5), (y1+5.8, .4)):
        c = z-.5*(v-y1)/7.4
        for a in (0, pi/2): A.push(T(0, v, c) @ RY(a)); A.tube([(R*math.sin(t), R*math.cos(t), 0) for t in [2*pi*i/22 for i in range(22)]], .03, 6, 'grey', closed=True); A.pop()
    [A.rod((s*1.3, y1, z+(.4 if s else -.9)), (0, y1+2.4, z-.15), .03, 5, 'grey') for s in (-1, 1)]; A.beam((-1.5, y1+3.8, z-.27), (1.5, y1+3.8, z-.27), .07, .07, 'grey'); [A.lathe([(.05, 0), (.03, 1.2), (0, 1.2)], s*1.45, y1+3.8, z-.27, 'y', 7, 'grey') for s in (1, -1)]


def tower(out):
    for f in (foot, wing_deck, compass, sights, shaft, fighting, top_): f(out)


KINDS, SEATS, SHEET, LAMPS, FIT = {}, [], {}, [], {}
VIEWS = {'all': ((-34, 30, 44), (0, 27, 0), 40), 'front': ((0, 30, 62), (0, 27, 0), 26), 'side': ((58, 28, 0), (0, 27, 0), 27), 'aft': ((30, 34, -34), (0, 26, -2), 42), 'close': ((18, 26, 24), (0, 26, 1), 46), 'top': ((14, 46, 20), (0, 36, 0), 44)}


def build():
    out = []; tower(out); return out, {}
