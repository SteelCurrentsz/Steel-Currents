"""Steel Currents: Naval Battles. (Remodeled) The G3's upperworks, drawn afresh off the owner's own large pictures of her (2 Jan 2027). A camera was solved for each of the five together, off her
stem, stern, masts, yards, funnels and deck, until every mark fell within three parts in two thousand of where the pictures have it, and the places and heights below were read through them.
Her tower in flat plate: the closed bridge with its white lid before it, a second storey of lights right round above, the armoured director, two lesser ones abaft it, the narrow trunk with
her open top and the two high-angle directors, the pole mast stepped on a bracket behind. Two flat-sided funnels under open cages. Her after works: three directors, pom-poms in coned tubs.
Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from usn_cruiser import pole, yard_on
from kriegsmarine import *
from royalnavy import *
from bismarck import fit, footband, knees, shield
from kgv import ladder, both, slab, X_
from rodney import grown
from kgv_up import float_, motorboat, pulling, picket
from kurfurst_up import eye
import traced as tr
from traced import glazed, body, flat, post_, plate3, knee, ring2, director, hacs_cab, trough, conning_, bundle, cased, drum_, grating, ribbed, coned, gunring, basket, setyard, lantern_, starfish_
MD = ME = None                                                      # her deck and its edge, lent by g3.py
S_ = (1, -1)
SA, CT, UD = 9.85, 11.0, 23.4                                       # the long deck abaft her tower, the one her tower stands on, the one over her bridges
ZF, LF, ZA, LA, WF, FT = -14.35, 3.5, -29.25, 4.55, 2.5, 25.95       # her funnels: where, half how long, half how broad, how high
ZM, MP = -45.3, 31.5                                                # her mainmast and its head
low = lambda x, z: MD(x, z)-.06
def lip(p, o, y, r=.04, close=True): p.tube([(x, y, z) for x, z in both(o)], r, 5, 'grey', closed=close)
def solid_(p, o, y0, y1, **k): p.prism(both(o), y0, y1, 'grey', **k)
def wm(a, b, t, y, off=0.0):
    "a frame on her port wall from a to b (forward to aft or aft to forward), a share t along it, looking out from her middle"
    d = (b[0]-a[0], b[1]-a[1]); l = math.hypot(*d); k = (d[1]/l, -d[0]/l); k = k if k[0] > 0 or (abs(k[0]) < 1e-6 and k[1] > 0) else (-k[0], -k[1]); return T(lerp(a[0], b[0], t)+k[0]*off, y, lerp(a[1], b[1], t)+k[1]*off) @ RY(math.atan2(*k))
def mir(p, s, m, fn):
    (x, y, z), w = m.translation, math.atan2(m[0][2], m[2][2])
    with p.at(T(s*x, y, z) @ RY(s*w)): fn()
def wmir(s, m): (x, y, z), w = m.translation, math.atan2(m[0][2], m[2][2]); return T(s*x, y, z) @ RY(s*w)
def leaning(p, o, y0, h, out=.3, every=1.05):
    "a plated screen along o that leans out as it rises, h its height at each place"
    q = [(a, b) for a, b in grown_open(o, out)]; n = len(o); top = [(a, y0+(h(a, b) if callable(h) else h), b) for a, b in q]; A = [(a, y0, b) for a, b in o]; B = [(a, y0, b) for a, b in grown_open(o, -.05)]; C = [(a*1.0, v, b) for (a, b), (_, v, _) in zip(grown_open(o, out-.05), top)]
    p.add(A+top+B+C, [f for i in range(n-1) for f in ((i, i+1, n+i+1, n+i), (i, n+i, n+i+1, i+1), (2*n+i, 3*n+i, 3*n+i+1, 2*n+i+1), (n+i, n+i+1, 3*n+i+1, 3*n+i), (n+i+1, n+i, 3*n+i, 3*n+i+1)) if f != (i, n+i, n+i+1, i+1)], 'grey'); p.tube(top, .05, 6, 'grey')
    for i in range(n-1):
        l = math.dist(o[i], o[i+1]); k = max(1, round(l/every))
        for j in range(k): t = (j+.5)/k; a, b = Vector(A[i]).lerp(Vector(A[i+1]), t), Vector(top[i]).lerp(Vector(top[i+1]), t); p.beam(tuple(a), tuple(b), .05, .06, 'grey')
def grown_open(o, d):
    n = len(o); r = []
    for i, (x, z) in enumerate(o):
        N = []
        for a, b in ((o[i-1], o[i]) if i else None, (o[i], o[i+1]) if i < n-1 else None) if False else [q for q in ((o[i-1], o[i]) if i else None, (o[i], o[i+1]) if i < n-1 else None) if q]: l = math.dist(a, b) or 1; N.append((-(b[1]-a[1])/l, (b[0]-a[0])/l))
        u, v = sum(q[0] for q in N), sum(q[1] for q in N); l = math.hypot(u, v) or 1; u, v = u/l, v/l; c = max(.5, u*N[0][0]+v*N[0][1]); r.append((x+u*d/c, z+v*d/c))
    return r


# ---- her houses: the round-fronted one under her tower; the long one from before her funnels to the step abaft her boats; the after house -------------------------------
_arc = lambda c, r, a0, a1, n: [(c[0]+r*math.cos(t), c[1]+r*math.sin(t)) for t in [math.radians(lerp(a0, a1, i/n)) for i in range(n+1)]]
HF = [(.9, 17.6), (4.9, 20.1)]+_arc((4.9, 21.6), 1.3, -60, 0, 5)+[(6.15, 24.2), (5.5, 26.8), (4.4, 29.4), (3.35, 32.0), (2.75, 34.2)]+_arc((0, 35.6), 2.65, -4, 90, 12)[:-1]
HX = [(3.6, 31.2), (3.5, 33.6)]+_arc((0, 35.6), 3.3, -8, 90, 14)[:-1]       # the round platform out before it
def HA(): e = lambda z: (ME(z)-.05, z); return [(4.0, -91.5), (5.2, -89.2), (7.4, -87.4), (ME(-82.6)-.05, -82.6), *[e(z) for z in (-78, -73, -68, -63, -58.4)], (5.5, -18.5), (4.5, -9.1)]
HB = [(4.0, -117.0), (5.45, -115.3), (5.45, -95.6), (4.0, -91.5)]


def houses(out):
    A = P('Shelter_Deck'); out.append(A); A.crease = 26; ha = HB[:3]+HA(); o = both(ha); A.prism(o, low, SA-.06, 'grey', bottom=False, top=False); footband(A, o, MD); deck_plate(A, both(grown(ha, .05)), SA, .1, 'deck'); n0 = len(HB)-1; c0, c1, c2 = (ME(-58.4)-.05, -58.4), (5.5, -18.5), (4.5, -9.1)
    for s in S_:
        for z in [lerp(-81.4, -59.8, i/15) for i in range(16)]: eye(A, s*(ME(z)-.045), SA-.95, z, s*pi/2, .16)
        for i in range(26): A.push(wmir(s, wm(c0, c1, (i+.7)/26.5, SA-.95))); A.port(0, 0, 0, 'z+', .16); A.pop()
        for t, y in ((.28, 0), (.52, 0), (.78, 0)): grating(A, wmir(s, wm(c0, c1, t, MD(9, -30)+.95)), 1.7, .52)
        for t in (.12, .245): float_(A, wmir(s, wm(c0, c1, t, MD(13, -50)+1.0, .02)), 2.6, 1.15)
        for t in (.36, .7):                                                                                     # two and two on the plain wall abreast her fore funnel
            for y in (SA-.72, SA-2.1): float_(A, wmir(s, wm(c1, c2, t, y, .02)), 2.75, 1.2)
        for z in [lerp(-114.4, -96.6, i/13) for i in range(14)]: eye(A, s*5.45, SA-.95, z, s*pi/2, .16)
        for z in (-99.6, -112.2): grating(A, T(s*5.46, MD(5, z)+1.0, z) @ RY(s*pi/2), 1.7, .52)
        for z, h in ((-103.4, .7), (-106.9, .7), (-98.0, .7)): A.box(.5, h, 1.5, s*5.75, MD(5.7, z)+h/2+.02, z, .03, 'grey')
        for x, z in ((5.45+.62, -101.6), (5.45+.62, -109.6)): drum_(A, s*x, MD(x, z), z, 1.95, .47)
        for t, d in ((.07, .0), (.45, 0), (.64, 0)): x, z = lerp(c1[0], c0[0], t)+.62, lerp(c1[1], c0[1], t); drum_(A, s*x, MD(x, z), z, 2.0, .48)
        for t in (.13, .22, .34): x, z = lerp(c1[0], c0[0], t)+.45, lerp(c1[1], c0[1], t); A.push(T(s*x, MD(x, z), z) @ RY(s*.22)); A.box(.6, .7, 1.2, 0, .37, 0, .03, 'grey'); A.pop()
        A.door(s*5.45, MD(5.4, -108)+.12, -105.2, X_(s), .7, 1.6); A.door(s*9.2, MD(9, -87)+.12, -85.85, 'z-', .7, 1.6) if 0 else None
        rails(A, [(s*x, z) for x, z in [(4.4, -9.25), (5.4, -18.5), (c0[0]-.08, -58.4), *[(ME(z)-.13, z) for z in (-63, -68, -73, -78, -82.4)], (7.35, -87.3), (5.15, -89.1), (3.95, -91.5), (4.5, -93.4)]], SA, closed=False, every=1.5)
        ribbed(A, [(s*4.75, -9.0), (s*7.6, -15.4), (s*12.6, -24.4)], lambda x, z: MD(x, z), .95, -s, 1.25, .75)
        for x, z, a in ((3.9, -20.4, 0), (8.8, -44.6, 0), (9.5, -48.0, 0), (7.9, -64.7, 0), (8.2, -57.2, .5), (1.2, -70.2, 0), (7.6, -73.6, pi/2), (1.0, -75.6, pi/2), (5.1, -49.9, pi/2)): ready_box(A, s*x, SA, z, 1.0, .8, .5, s*a)
        for x, z in ((5.3, -23.0), (6.9, -28.2), (8.5, -35.6), (10.2, -40.0), (11.4, -46.6), (7.2, -51.6), (12.9, -55.4), (6.6, -55.8), (12.9, -66.2), (8.4, -67.4), (7.4, -70.2), (1.6, -68.2), (10.0, -75.4), (6.0, -78.0), (6.0, -83.6), (3.4, -78.0), (2.7, -93.2)): mushroom(A, s*x, SA, z, .24, .8)
        A.stairs((s*7.0, MD(7, -17.4), -17.6), (s*5.35, SA, -15.0), .7) if 0 else A.rungs(s*5.45, MD(5, -96)+.3, SA-.1, -97.0, X_(s), .42, .33, .12)
    rails(A, [(4.35, -9.2), (-4.35, -9.2)], SA, closed=False, every=1.5); grating(A, T(1.9, SA-1.5, -9.1), 1.8, 1.1); A.door(-1.2, MD(0, -9)+.12, -9.1, 'z+', .7, 1.6); A.door(0, MD(0, -117)+.12, -117.0, 'z-', .7, 1.6); [A.port(x, SA-.95, -117.0, 'z-', .16) for x in (-2.4, 2.4)]
    # the scalloped gallery right round the after house's roof, its screens leaning out, tall at her after end against the wind
    g = [(2.7, -94.2), (4.5, -94.5), (6.15, -96.4), (6.5, -98.5), (6.15, -100.6), (5.3, -101.5), (5.3, -111.9), (6.1, -112.9), (6.35, -115.0), (5.9, -117.2), (4.5, -119.2), (2.4, -120.4)]; FL_ = SA+.45; o = [(x, z) for x, z in g]; a = o+[(-x, z) for x, z in o[::-1]]
    body(A, [flat([(x*.9, lerp(z, -107, .035)) for x, z in a], SA-.02), flat(a, FL_-.1), flat(a, FL_)], top='wood'); h = lambda x, z: 1.1+1.9*max(0, min(1, (-115.4-z)/3.4))+.5*max(0, min(1, (z+96.6)/2.2))
    for s in S_: leaning(A, [(s*x, z) for x, z in o] if s < 0 else o, FL_-.06, h, .34 if s > 0 else -.34)
    leaning(A, [(2.4, -120.4), (0, -120.9), (-2.4, -120.4)], FL_-.06, h, .34)


# ---- the gear of her after works ------------------------------------------------------------------------------------------------------------------------------
def deckhouses(out): pass
def aftergear(out):
    D = P('After_Gear'); out.append(D); D.crease = 28; F = SA+.45
    for z in (-97.8, -116.2): D.lathe([(1.25, F-.02), (1.25, F+2.55), (1.36, F+2.75), (1.36, F+3.9), (1.3, F+3.94), (1.3, F+2.95), (0, F+2.95)], 0, 0, z, 'y', 48, 'grey'); D.lathe([(1.29, F+2.96), (0, F+2.96)], 0, 0, z, 'y', 40, 'wood'); D.ring(1.27, .03, 0, F+1.3, z, 'y', 44, 5, 'grey'); D.door(1.24, F+.1, z, 'x+', .6, 1.5); D.rungs(-1.25, F+.2, F+3.8, z, 'x-', .4, .32, .1)
    for s in S_:
        for x, z, a in ((1.7, -100.6, 0), (1.7, -113.2, 0), (2.2, -117.6, .4), (2.0, -95.6, 0), (.9, -104.2, pi/2), (.9, -109.0, pi/2)): ready_box(D, s*x, F, z, 1.2, 1.15, .6, s*a)


# ---- the tubs of her pom-poms ---------------------------------------------------------------------------------------------------------------------------------
def tubs(out, PM):
    B = P('Pom_Pom_Tubs'); out.append(B); B.crease = 28
    for x, z, v, kind in PM:
        for s in S_:
            if kind == 'cone': coned(B, s*x, z, SA if z > -90 else SA+.45, v, 2.95 if z > -90 else 2.85, lockers=(s*(pi/2+2.4), s*(pi/2-2.4)))
            elif kind == 'ring': gunring(B, s*x, z, SA, 3.0, 1.15, lockers=(s*2.6, s*-.6)) if s > 0 else gunring(B, s*x, z, SA, 3.0, 1.15, lockers=(-2.6, .6))
            elif kind == 'boat':                                            # the broad dish hung either side of her mainmast's house: flat floor, screens drawn up to points fore and aft
                o = [(0, -3.3), (1.5, -3.0), (2.75, -1.5), (2.95, 0), (2.75, 1.5), (1.5, 3.0), (0, 3.3), (-2.0, 2.4), (-2.0, -2.4)]; q = [(s*(x+a), z+b) for a, b in o]; f = [(s*(x+a*.62), z+b*.62) for a, b in o]; c = [(s*(x+1.25*math.sin(t)*.9), z+1.25*math.cos(t)) for t in [pi*.0+2*pi*i/9 for i in range(9)]]
                body(B, [flat(f, v-.95), flat(q, v-.12), flat(q, v)], top='wood'); B.lathe([(1.3, v-2.1), (1.3, v-.85), (0, v-.85)], s*x, 0, z, 'y', 44, 'grey'); r = [(s*(x+a), z+b) for a, b in o[:7]]
                leaning(B, r, v-.05, lambda a, b: 1.0+.55*abs((b-z)/3.3)**3, -.3*s if s > 0 else .3)
            B.push(T(s*x, v+.0, z)); B.lathe([(1.5, 0), (1.5, .05), (0, .05)], ax='y', seg=44, mat='deck'); B.pop()


# ---- her conning tower -------------------------------------------------------------------------------------------------------------------------------------------
def conning(out):
    C = P('Conning_Tower'); out.append(C); C.crease = 28; o = both(HF); C.prism(o, low, CT-.06, 'grey', bottom=False, top=False); footband(C, o, MD); deck_plate(C, both(grown(HF, .04)), CT, .1, 'wood'); W = HF[1:10]+HX
    body(C, [flat(both([(x*.86, lerp(z, 35.6, .1)) for x, z in HX]), CT-.62), flat(both(HX), CT-.2), flat(both(HX), CT+.01)], top='wood'); shield(C, both(W), CT-.25, CT+1.0, every=1.25); conning_(C, CT, 33.6, 14.0)
    a, b = HF[7], HF[8]; sd = [(HF[i], HF[i+1]) for i in range(len(HF)-1)]
    for s in S_:
        W_ = lambda i, t, y, off=0.0: wmir(s, wm(HF[i], HF[i+1], t, y, off))
        for i, t, y in ((7, .5, 9.9), (8, .5, 9.9), (9, .45, 9.9), (10, .5, 9.9), (8, .2, 8.2), (9, .6, 8.2), (10, .4, 7.9)):
            with C.at(W_(i, t, y)): C.port(0, 0, 0, 'z+', .17)
        for m_ in (T(s*3.5, CT+.35, 34.9) @ RY(s*(pi/2-.05)), W_(9, .1, CT+.35, .03), W_(8, .1, CT+.35, .03)): bundle(C, m_, 2.1, .28)
        cased(C, W_(6, .5, MD(6.2, 23)+1.6, .0), 1.2, 2.5, .5); cased(C, T(s*2.5, MD(2.6, 36.4), 36.3) @ RY(s*.95), .55, 3.1, .42); cased(C, T(s*2.05, MD(2.6, 37.1), 37.1) @ RY(s*.72), .5, 3.3, .4)
        for zz in (36.6, 33.2): C.push(T(s*(3.33 if zz > 36 else 3.5), CT-1.35, zz) @ RY(s*pi/2)); C.box(.12, 2.5, .24, 0, 1.15, .1, .02, 'grey'); C.pop()
        C.door(s*5.5*.0+s*6.2, MD(6, 22)+.12, 22.6, X_(s), .66, 1.55); C.push(wmir(s, wm(HF[0], HF[1], .55, 9.4))); C.rungs(0, -2.6, 1.5, 0, 'z+', .42, .33, .1); [C.box(1.0, 1.7, .07, e, -1.4, .02, .05, 'grey') for e in (-1.3, 1.3)]; C.pop()
        # a little desk on a post by her armour; round screens for the light guns on this deck; the drum with a stage on its head
        C.lathe([(.16, CT), (.16, CT+.5), (.3, CT+.62), (.3, CT+.95), (.1, CT+.98), (0, CT+.98)], s*2.55, 0, 31.0, 'y', 20, 'grey'); gunring(C, s*3.75, 28.7, CT, 1.2, 1.5)
        x, z = 5.35, 25.0; C.lathe([(1.1, CT), (1.1, 13.3), (1.0, 13.32), (1.0, 14.05), (1.42, 14.25), (1.46, 14.4), (0, 14.4)], s*x, 0, z, 'y', 44, 'grey'); [(C.push(T(s*x, 12.95, z) @ RY(s*e)), C.cube(.36, .17, .04, 0, 0, 1.1, 'black'), C.box(.44, .05, .16, 0, .14, 1.14, .01, 'grey'), C.pop()) for e in (.1, .95, 1.8, 2.7)]
        o = [(2.55, 27.0)]+[(x+1.5*math.sin(t), z+1.5*math.cos(t)) for t in [lerp(-.35, pi+.1, i/14) for i in range(15)]]+[(4.2, 23.9)]; C.prism(side(o[::-1], s), 14.28, 14.42, 'grey'); deck_plate(C, side(o[::-1], s), 14.45, .04, 'deck'); shield(C, [(s*a, b) for a, b in o], 14.25, 15.45, every=.9); plate3(C, [(s*2.6, 14.3, 27.0), (s*4.4, 14.3, 26.3), (s*3.0, 13.2, 26.4)], .08)


# ---- her tower ----------------------------------------------------------------------------------------------------------------------------------------------------
SL = [(1.8, 15.0), (5.28, 18.75), (5.28, 22.1), (3.23, 25.75)]       # the slab: after corner, quarter, shoulder, fore corner
NO = (1.11, 29.5)                                                   # the bridge's fore corner; her front is flat between the two
FL, LID, U2 = 19.25, 21.2, 21.38                                    # the bridge's floor, its lid's edge, the floor of the storey over it


def tower(out):
    B = P('Tower'); out.append(B); B.crease = 24; a, q, h, f = SL; c = (0, 21.5); solid_(B, SL, 12.0, FL, bottom=True, top=False); deck_plate(B, both(SL), FL, .05, 'lino')
    solid_(B, [(.9, 17.6), (4.75, 20.2), (5.1, 22.0), f], CT, 12.02, bottom=False, top=False); br = [(f[0]-.0, f[1]-.05), NO]; B.prism([(-f[0], f[1]-.05), (-NO[0], NO[1]), NO, (f[0], f[1]-.05)][::-1], CT, FL, 'grey', bottom=False, top=False); deck_plate(B, [(-f[0], f[1]-.05), (-NO[0], NO[1]), NO, (f[0], f[1]-.05)][::-1], FL, .05, 'lino')
    glazed(B, [f, NO, (-NO[0], NO[1]), (-f[0], f[1])], FL-.02, 20.42, 21.02, LID, .95, (0, 26), th=.08, mull=.12)
    for v in (13.4, 15.9, 17.3): [B.tube([(s*x*1.003, v, z*1.0003) for x, z in (NO, f, h, q, a)], .022, 4, 'grey') for s in S_]; B.tube([(-NO[0], v, NO[1]+.01), (NO[0], v, NO[1]+.01)], .022, 4, 'grey')
    # her two storeys of plate, their lights cut through: below, open bays on her quarters; above, lights all round
    for s in S_:
        S = lambda o: [(s*x, z) for x, z in o]; d = lambda u, v, t: (lerp(u[0], v[0], t), lerp(u[1], v[1], t)); cc = (0, 21.0)
        m = d(f, h, .3); glazed(B, S([f, m]), FL-.02, 20.25, 20.85, U2-.05, 9, cc, th=.1, blank=(0,)); glazed(B, S([m, h]), FL-.02, 20.25, 20.85, U2-.05, 3, cc, th=.1); glazed(B, S([h, q]), FL-.02, 20.25, 20.85, U2-.05, 1.7, cc, th=.1); glazed(B, S([q, a]), FL-.02, 20.25, 20.85, U2-.05, 1.7, cc, th=.1, blank=())
        m = d(f, h, .2); glazed(B, S([f, m]), U2-.05, 22.62, 23.12, UD+.02, 9, cc, th=.1, blank=(0,)); glazed(B, S([m, h]), U2-.05, 22.62, 23.12, UD+.02, .84, cc, th=.1); glazed(B, S([h, q]), U2-.05, 22.62, 23.12, UD+.02, .84, cc, th=.1); glazed(B, S([q, a]), U2-.05, 22.62, 23.12, UD+.02, 1.3, cc, th=.1)
    glazed(B, [f, (-f[0], f[1])], LID-.02, 22.62, 23.1, UD+.02, .6, (0, 21), th=.1, mull=.24); [B.cube(3.6, 1.0, .1, 0, v, 15.05, 'grey') for v in ()]; B.cube(3.6, UD-FL, .1, 0, (UD+FL)/2, 15.05, 'grey'); B.cube(6.4, .25, .1, 0, LID+.0, 25.72, 'grey')
    slab(B, [(x*.985, z) for x, z in SL], U2, 'lino', .08); slab(B, [(x*.99, z) for x, z in SL], UD, 'wood', .1)
    # the screen of her open bridge over that, its lip, the round bays on her quarters, a lamp's stage in each
    top = lambda x, z: 24.67; W = [(1.8, 15.0), (3.4, 16.72)]; bay = [(5.28+1.75*math.sin(t), 18.15+1.75*math.cos(t)) for t in [lerp(-.0, 2.35, i/12) for i in range(13)]]
    for s in S_:
        o = [(s*x, z) for x, z in [f, h, (5.28, 19.95)]+bay+[(4.3, 17.3)]]; shield(B, o, UD-.06, 24.67, every=1.2); body(B, [flat([(s*x, z) for x, z in [(4.5, 19.9)]+[(lerp(x, 5.0, .25), lerp(z, 18.4, .25)) for x, z in bay]+[(4.3, 17.5)]], UD-.5), flat([(s*x, z) for x, z in [(4.5, 19.9)]+bay+[(4.3, 17.5)]], UD-.1), flat([(s*x, z) for x, z in [(4.5, 19.9)]+bay+[(4.3, 17.5)]], UD-.01)], top='wood'); rails(B, [(s*4.2, 17.35), (s*1.8, 15.1)], UD, closed=False, every=1.0)
        B.lathe([(.2, UD), (.2, UD+.7), (.34, UD+.9), (.34, UD+1.25), (0, UD+1.3)], s*5.6, 0, 18.1, 'y', 20, 'grey'); target_post(B, s*2.5, UD, 24.4, s*.7); [B.lathe([(.14, 0), (.14, .8), (.2, .9), (.2, 1.05), (0, 1.1)], s*x, UD, z, 'y', 14, 'grey') for x, z in ((1.0, 25.2), (1.9, 25.25), (3.6, 24.0))]
    shield(B, [(f[0], f[1]), (-f[0], f[1])], UD-.06, 24.67, every=1.2)
    # the white lid over her bridge, its edge turned down, drawn up to the slab
    e = [(-f[0]-.1, f[1]), (-NO[0]-.12, NO[1]+.14), (NO[0]+.12, NO[1]+.14), (f[0]+.1, f[1])]; r = [(-2.3, f[1]), (-.9, f[1]+.9), (.9, f[1]+.9), (2.3, f[1])]; body(B, [flat(e, LID-.06), flat(e, LID+.08)]); body(B, [flat(e, LID+.07), flat(r, LID+.85)], 'white')
    for s in S_:
        D_ = lambda t, y, off=0.0: wmir(s, wm(f, NO, t, y, off)); H_ = lambda t, y, off=0.0: wmir(s, wm(f, h, t, y, off)); Q_ = lambda t, y, off=0.0: wmir(s, wm(h, q, t, y, off)); R_ = lambda t, y, off=0.0: wmir(s, wm(q, a, t, y, off))
        for m_, r in ((D_(.14, 18.1), .19), (D_(.48, 18.1), .19), (D_(.8, 18.1), .19), (D_(.4, 15.0), .17), (D_(.66, 12.6), .17), (H_(.15, 13.2), .17), (Q_(.3, 19.0), .2), (Q_(.35, 15.6), .2), (Q_(.7, 13.4), .17), (R_(.3, 18.9), .18), (R_(.55, 15.0), .18)):
            with B.at(m_): B.port(0, 0, 0, 'z+', r)
        with B.at(T(s*NO[0]*.0+s*.55, 18.1, NO[1])): B.port(0, 0, 0, 'z+', .17) if s > 0 else None
        with B.at(D_(.44, 19.15)): body(B, [[(-1.2, -.1, 0), (1.2, -.1, 0), (1.0, -.1, .62), (-1.0, -.1, .62)], [(-1.2, .68, 0), (1.2, .68, 0), (1.05, .72, .7), (-1.05, .72, .7)]]); body(B, [[(-.55, -.72, 0), (.55, -.72, 0), (.5, -.7, .05), (-.5, -.7, .05)], [(-1.2, -.09, 0), (1.2, -.09, 0), (1.0, -.09, .62), (-1.0, -.09, .62)]])
        # the swollen bay under her signal lamp, and the lamp in it
        with B.at(H_(.66, 19.6)): body(B, [[(-.95, -.78, 0), (-.9, -.78, .2), (.9, -.78, .2), (.95, -.78, 0)], [(-1.1, -.55, 0), (-1.0, -.55, .5), (1.0, -.55, .5), (1.1, -.55, 0)], [(-1.1, .62, 0), (-1.0, .62, .5), (1.0, .62, .5), (1.1, .62, 0)]]); B.tube([(-1.1, .62, 0), (-1.0, .62, .5), (1.0, .62, .5), (1.1, .62, 0)], .045, 6, 'grey')
        x, y, z = (wm(f, h, .5, 20.55, -.35)).translation; B.push(T(s*x, y, z) @ RY(s*1.0)); B.lathe([(0, -.24), (.2, -.2), (.25, 0), (.25, .2), (.21, .22)], ax='z', seg=22, mat='dark'); B.lathe([(.21, .19), (0, .19)], ax='z', seg=18, mat='glass'); B.rod((0, -.2, 0), (0, -1.2, 0), .05, 8, 'dark'); B.pop()
        # the gun's stage standing out from her shoulder, her side light's red or green box on its outer corner
        g = [(3.45, 25.35), (5.0, 25.05), (7.35, 24.85), (7.15, 23.75), (5.25, 22.15)]; B.prism(side(g[::-1], s), 16.72, 16.9, 'grey'); deck_plate(B, side(g[::-1], s), 16.93, .04, 'deck'); shield(B, [(s*u, w) for u, w in g], 16.6, 17.85, every=1.05)
        for p0, p1, dr in (((4.3, 23.9), (7.5, 24.5), 1.9), ((5.1, 22.5), (7.3, 23.8), 1.7), ((3.6, 25.1), (4.9, 25.0), 1.2)): knee(B, (s*p0[0], 16.72, p0[1]), (s*p1[0], 16.72, p1[1]), dr, .07, True)
        B.box(1.0, 1.1, .95, s*7.2, 17.6, 24.0, .03, 'red' if s > 0 else 'grey'); B.box(1.06, .06, 1.0, s*7.2, 18.17, 24.0, .02, 'grey')
        # the guns' stage round her after quarter, its tall screen, big holed brackets
        g = [(5.28, 20.75), (6.5, 20.35), (6.65, 17.9), (5.35, 15.95), (3.6, 16.95)]; B.prism(side(g[::-1], s), 16.55, 16.72, 'grey'); deck_plate(B, side(g[::-1], s), 16.75, .04, 'deck'); shield(B, [(s*u, w) for u, w in g], 16.5, 17.6, every=.95); plate3(B, [(s*5.35, 17.5, 15.95), (s*4.0, 17.5, 16.72), (s*3.8, 19.1, 16.84), (s*5.15, 19.2, 16.05)], .07)
        for p0, p1, dr in (((5.28, 20.3), (6.45, 20.2), 2.3), ((5.28, 19.0), (6.55, 18.9), 2.5), ((5.0, 18.45), (6.2, 17.3), 2.5), ((4.2, 17.6), (5.25, 16.2), 2.1)): knee(B, (s*p0[0], 16.56, p0[1]), (s*p1[0], 16.56, p1[1]), dr, .08, True)
        B.push(T(s*3.0, 16.9, 16.2) @ RY(s*2.32)); B.lathe([(.13, 0), (.13, 2.2)], 0, -2.4, .25, 'y', 12, 'grey') if 0 else None; B.pop(); B.tube([(s*2.6, 14.6, 15.72), (s*2.75, 15.0, 15.35), (s*4.9, 17.0, 15.2)], .1, 10, 'grey')
        for t0, n in ((.2, 1),): B.push(wmir(s, wm(f, NO, .22, 0, 0))); B.rungs(0, 12.0, 17.6, 0, 'z+', .42, .33, .1); B.pop(); B.push(wmir(s, wm(f, h, .06, 0))); B.rungs(0, 15.6, 20.0, 0, 'z+', .42, .33, .1); B.pop()
        with B.at(H_(.28, CT+.12)): B.door(0, 0, 0, 'z+', .68, 1.6)
        with B.at(R_(.45, 13.7)): [B.box(.9, 1.5, .07, e, .5, .02, .05, 'grey') for e in (0,)]
        # walks over her back and the steps between them
        w_ = [(3.35, 16.6), (4.35, 15.5), (2.6, 13.6), (1.4, 13.6), (1.4, 15.0)]; deck_plate(B, side(w_[::-1], s), 21.45, .07); rails(B, [(s*u, v) for u, v in w_[1:4]], 21.45, closed=False, every=1.0); B.stairs((s*2.1, 21.45, 13.9), (s*2.1, UD, 15.3), .55); knee(B, (s*2.9, 21.38, 16.1), (s*3.9, 21.38, 15.1), 1.0, .05)
    # the screened tub hung out over her back, its belly drawn in to the wall; the stout post of her mast down behind the trunk
    g = [(1.3, 12.9), (2.0, 13.5), (2.1, 15.0)]; o = both(g); body(B, [flat(both([(.7, 14.8), (1.0, 14.85), (1.1, 15.0)]), 16.2), flat(both([(1.25, 13.0), (1.95, 13.6), (2.1, 15.0)]), 18.8), flat(both([(1.25, 13.0), (1.95, 13.6), (2.1, 15.0)]), 18.95)], top='deck'); shield(B, [(2.1, 15.0), (1.95, 13.6), (1.25, 13.0), (-1.25, 13.0), (-1.95, 13.6), (-2.1, 15.0)], 18.8, 20.35, every=1.0); B.tube([(0, 19.0, 14.7), (0, 28.6, 14.75)], .52, 30, 'grey')
    B.rungs(.9, CT+1.3, 18.6, 15.0, 'z-', .42, .33, .1); B.door(0, 12.3, 15.0, 'z-', .7, 1.6) if 0 else None; [B.port(x, 14.6, 15.0, 'z-', .16) for x in (-.9,)]


# ---- her directors, her open top, the mast behind it -----------------------------------------------------------------------------------------------------------------
TR = [(1.15, 15.35), (1.5, 15.9), (1.3, 18.4), (.66, 20.6)]           # the trunk


def tops(out):
    B = P('Directors'); out.append(B); B.crease = 28; director(B, 0, UD, 24.1-.15, 0, 1.0, True, True, 3.7, True); [director(B, s*3.3, UD, 21.5, s*.95, .76, False, False, 1.85, False, 2) for s in S_]
    bx = [(1.75, 16.9), (1.75, 20.2), (1.1, 21.7)]; solid_(B, bx, UD, 25.62, bottom=False); slab(B, grown(bx, .12), 25.72, 'deck', .09); [eye(B, s*1.75, 24.6, 17.9, s*pi/2, .17) for s in S_]; [B.box(.06, .5, .7, s*1.77, 24.5, 19.4, .02, 'white') for s in S_]
    body(B, [flat(both([(1.3, 15.3), (1.62, 15.9), (1.45, 18.5), (.75, 20.85)]), 23.4), flat(both(TR), 30.9)]); ab = [(1.3, 15.35), (1.78, 15.9), (1.62, 18.3)]; solid_(B, ab, UD, 28.3, bottom=False); lip(B, ab, 28.3, .035)
    for v in (26.0, 28.3): lip(B, [(x*1.02+.03, z) for x, z in TR], v, .024)
    for s in S_:
        [plate3(B, [(s*.5, 30.95, 22.7), (s*.5, 30.95, 20.4), (s*.6, 29.2, 20.55)], .1)]; B.push(T(s*1.79, 0, 17.0) @ RY(s*pi/2)); [B.box(.6, .42, .06, 0, v, .0, .04, 'grey') for v in (24.0, 24.6, 25.2, 25.8)]; eye(B, .55, 25.6, 0, 0, .18); B.pop(); [plate3(B, [(s*1.1, 30.95, z), (s*2.3, 30.95, z), (s*1.15, 29.7, z)], .07) for z in (16.6, 18.6)]
    TP = [(1.1, 14.9), (1.75, 15.2), (1.95, 17.9), (2.5, 18.6), (2.35, 19.6), (1.5, 23.0)]; solid_(B, TP, 30.92, 31.12); deck_plate(B, both(TP), 31.2, .05, 'wood'); pf = [(s*x, z) for s in (1,) for x, z in [(2.42, 19.2), (1.5, 23.0)]]
    shield(B, [(2.38, 19.45), (1.5, 23.0), (-1.5, 23.0), (-2.38, 19.45)], 30.95, 32.4, every=.95); L_ = [(2.62, 19.45), (1.66, 23.22), (-1.66, 23.22), (-2.62, 19.45)]; B.wall(L_, lambda x, z: 32.12, lambda x, z: 32.44, .05); B.tube(flat(L_, 32.44), .045, 6, 'grey')
    for i in range(3):
        a, b = L_[i], L_[i+1]; l = math.dist(a, b); k = round(l/.55); n = ((b[1]-a[1])/l, -(b[0]-a[0])/l)
        for j in range(k): t = (j+.5)/k; x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); sg = 1 if n[0]*x+n[1]*(z-19) > 0 else -1; plate3(B, [(x, 32.14, z), (x-n[0]*sg*.24, 32.14, z-n[1]*sg*.24), (x-n[0]*sg*.24, 31.75, z-n[1]*sg*.24)], .05)
    for s in S_: shield(B, [(s*1.95, 17.9), (s*1.75, 15.2), (s*1.1, 14.9)], 30.95, 32.4, every=.95); rails(B, [(s*1.98, 17.95), (s*2.5, 18.6), (s*2.4, 19.4)], 31.2, closed=False, every=.7); target_post(B, s*1.0, 31.2, 22.0, s*.6); lookout(B, s*1.9, 31.2, 20.4, s*1.2)
    B.lathe([(.78, 31.2), (.78, 33.3), (.95, 33.46), (0, 33.46)], 0, 0, 20.0, 'y', 36, 'grey'); [(B.push(T(0, 31.95, 20.0) @ RY(a)), B.cube(.2, .12, .04, 0, 0, .78, 'black'), B.pop()) for a in (-.9, 0, .9)]; B.rungs(0, 31.4, 33.2, 19.22, 'z-', .36, .3, .1); hacs_cab(B, 0, 33.46, 20.0, 0, .98); B.lathe([(1.15, 31.2), (1.15, 32.05), (0, 32.05)], 0, 0, 16.3, 'y', 40, 'grey'); hacs_cab(B, 0, 32.02, 16.3, 0, .98, 1.05)
    # her pole mast, its heel on a bracket, through a railed walk behind her top; its ladder, the look-out's cage, the two yards of her set
    zt = 13.43; w = [(1.1, 11.5), (1.1, 15.0)]; slab(B, w, 31.18, 'deck', .08); rails(B, [(1.05, 15.0), (1.05, 11.55), (-1.05, 11.55), (-1.05, 15.0)], 31.18, closed=False, every=.85)
    for s in S_: B.rod((s*.85, 31.1, 11.8), (s*.9, 29.7, 15.4), .06, 8, 'grey'); B.rod((s*.85, 31.05, 13.4), (s*.9, 30.3, 15.3), .05, 7, 'grey'); plate3(B, [(s*.5, 28.55, 15.5), (s*.5, 28.55, 12.9), (s*.5, 28.3, 12.9), (s*.5, 26.9, 15.5)], .08) if 0 else B.beam((s*.75, 28.45, 15.4), (s*.25, 28.45, 12.9), .12, .16, 'grey'); B.beam((s*.75, 27.0, 15.4), (s*.25, 28.3, 13.0), .1, .14, 'grey')
    slab(B, [(.35, 12.8), (.55, 14.0), (.8, 15.4)], 28.58, 'grey', .12); pole(B, (0, 28.55, zt), (0, 46.0, zt-.35), table([(28, .3), (31, .29), (40.2, .2), (40.6, .1), (46, .06)])); ladder(B, lambda v: (0, lerp(zt, zt-.35, (v-28.5)/17.5)), 31.6, 39.6, .24, 1); basket(B, 0, 39.1, zt-.35); setyard(B, 42.2, zt-.3, 2.9); setyard(B, 45.85, zt-.35, 2.95); [B.rod((-.25, v, zt-.33), (.25, v, zt-.33), .03, 5, 'grey') for v in (41.2, 43.0, 43.7, 44.4)]; B.tube([(.6, 42.3, zt-.2), (.35, 43.1, zt-.2), (.35, 45.0, zt-.2), (.6, 45.8, zt-.3)], .02, 4, 'dark')


# ---- her funnels ------------------------------------------------------------------------------------------------------------------------------------------------
def funnel_(out, name, zf, l, fore):
    B = P(name); out.append(B); B.crease = 30; y0 = SA; pi_ = [(.55, 23.9, .17, ''), (-.55, 23.9, .17, ''), (.18, 23.2, .1, 'plain'), (-.18, 23.2, .1, 'plain'), (1.02, 23.0, .13, 'plain'), (-1.02, 23.0, .13, 'plain'), (2.55, 23.6, .24, 'bent'), (-2.55, 23.6, .24, 'bent')]
    tr.funnel(B, 0, zf, WF, l, y0, FT, 1.05, pi_, 4, 1, stage=21.6)
    for s in S_: B.tube([(s*(WF+.03), 24.2, zf-l*.42), (s*(WF+.28), 24.25, zf-l*.42)], .17, 14, 'grey'); B.lathe([(.16, 0), (0, 0)], s*(WF+.285), 24.25, zf-l*.42, 'x', 14, 'black') if 0 else None; w_ = [(WF-.1, zf-l*.1), (WF+.62, zf-l*.1), (WF+.62, zf+l*.3), (2.15, zf+l*.84), (1.4, zf+l+.35), (1.2, zf+l-.5)]; deck_plate(B, side(w_, s), 21.6, .07); rails(B, [(s*a, b) for a, b in w_[1:5]], 21.6, closed=False, every=.7); [knee(B, (s*(WF-.02), 21.53, zf+l*q), (s*(WF+.6), 21.53, zf+l*q), .6, .05, False) for q in (-.06, .26)]
    if fore:                                                                  # the lamps' stage round her after end: a round tub either quarter and the walk between them
        v = 18.4; o = [(x, z) for x, z in _arc((3.95, zf-1.85), 1.5, 105, -120, 14)]; g = o+[(2.2, zf-l-.3), (1.2, zf-l-.95)]; g = [(2.3, zf-.7)]+g; a = g+[(-x, z) for x, z in g[::-1]]
        body(B, [flat([(lerp(x, 2.4*(1 if x > 0 else -1), .45) if abs(x) > 2.3 else x*.9, lerp(z, zf-2.0, .2)) for x, z in a], v-.5), flat(a, v-.2), flat(a, v)], top='wood'); shield(B, a, v-.2, v+.16, every=1.6); rails(B, a, v+.02, closed=False, every=.8)
        for s in S_: knee(B, (s*2.45, v-.35, zf-1.2), (s*4.3, v-.25, zf-1.4), 1.5, .07, False); knee(B, (s*2.2, v-.35, zf-2.6), (s*3.9, v-.25, zf-3.0), 1.5, .07, False); B.tube([(s*3.2, SA, zf-2.9), (s*3.2, v-.6, zf-2.9)], .07, 8, 'grey')
    else:                                                                     # the slant casing she stands on, lights along its after part, floats on its slope
        q = [(2.2, zf+l+1.0), (4.6, zf+l-.1), (4.9, zf-l-1.1), (3.0, zf-l-1.9)]; q = q[::-1]; r = [(2.5, zf-l-.9), (2.75, zf-l+1.0), (2.75, zf+l-1.8), (1.3, zf+l+.2)]; body(B, [flat(both(q), SA-.02), flat(both(q), SA+1.25), flat(both(r), SA+3.15)]); [B.tube(flat(both(q), SA+1.25), .04, 5, 'grey', closed=True)]; footband(B, both(q), SA)
        for s in S_:
            with B.at(T(s*4.79, SA+.66, zf-1.9) @ RY(s*(pi/2+.04))): B.cube(5.0, .62, .05, 0, 0, .03, 'glass'); [B.cube(.05, .7, .09, e, 0, .05, 'grey') for e in [lerp(-2.5, 2.5, i/8) for i in range(9)]]; B.cube(5.1, .06, .12, 0, .36, .06, 'grey'); [B.box(.9, .5, .16, e, -.1, .03, .03, 'grey') for e in (3.6,)]
            for e, t in ((-3.2, 0), (-3.75, .12)): float_(B, T(s*(4.25+t), SA+1.78+t*1.4, zf+e) @ RY(s*pi/2) @ RX(-.82), 2.5, 1.1)
            B.box(.9, 1.5, 1.3, s*4.7, SA+.75, zf+l-1.9, .04, 'grey'); B.lathe([(.32, 0), (.32, .5), (.2, .66), (0, .68)], s*3.1, SA+1.95, zf+l-.7, 'y', 18, 'grey')


# ---- her mainmast, its house, her main derrick -----------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    M = P('Mainmast'); out.append(M); M.crease = 28; ft = 11.7; q = [(5.2, -49.2), (7.5, -48.6), (7.5, -38.3), (3.9, -35.6)]; body(M, [flat(both(q), SA-.02), flat(both(q), ft-.25), flat(both([(x*.985, z) for x, z in q]), ft)]); footband(M, both(q), SA); M.tube(flat(both(q), ft-.25), .035, 5, 'grey', closed=True)
    for s in S_: M.door(s*7.5, SA+.1, -41.6, X_(s), .6, 1.4); M.push(T(s*3.5, 0, -49.24)); M.pop(); M.rungs(s*3.0, SA+.2, ft, -49.2, 'z-', .42, .33, .1)
    # the tall open-topped bulwark house across her, notched for the derrick; its orange floor
    w = [(4.1, -44.0), (4.3, -46.6), (1.05, -47.0)]
    for s in S_:
        o = [(s*x, z) for x, z in w]; hh = lambda x, z: 15.3+.9*max(0, min(1, (z+46.7)/2.5))+.0*x; M.wall(o, lambda x, z: ft-.02, hh, .1); M.tube([(x, hh(x, z), z) for x, z in o], .05, 6, 'grey'); M.wall([(s*1.05, -47.0), (s*1.05, -45.2)], lambda x, z: ft-.02, lambda x, z: 15.3, .1); [M.beam((s*x, ft, z), (s*x, 15.2, z), .1, .1, 'grey') for x, z in ((4.18, -45.3), (2.7, -46.8))]; M.push(T(s*2.6, 0, -46.85) @ RY(pi)); M.rungs(0, ft+.2, 15.2, 0, 'z+', .42, .33, .1); M.port(.9*s, 13.9, 0, 'z+', .18); M.pop(); deck_plate(M, side([(1.1, -46.9), (4.2, -46.5), (4.0, -44.1), (1.1, -44.1)], s), 14.1, .06, 'wood')
    M.wall([(1.05, -47.0), (-1.05, -47.0)], lambda x, z: ft-.02, lambda x, z: 13.9, .1)
    # the fore house: boxed, a pom-pom's director on its drum
    o = [(1.5, -40.6), (1.7, -37.2), (1.1, -36.6)]; post_(M, both(o), ft-.02, 14.0); deck_plate(M, both(grown(o, .12)), 14.1, .08); M.lathe([(1.15, 14.1), (1.15, 16.0), (1.2, 16.05), (1.2, 17.0), (1.14, 17.05), (1.14, 16.2), (0, 16.2)], 0, 0, -38.5, 'y', 40, 'grey'); pomdir(M, 0, 16.2, -38.5, 0); [M.box(.5, .7, .6, s*1.3, 14.45, -40.0, .03, 'grey') for s in S_]; rails(M, [(1.55, -40.5), (1.75, -37.2), (1.15, -36.55), (-1.15, -36.55), (-1.75, -37.2), (-1.55, -40.5)], 14.1, closed=False, every=.9)
    # three legs, black, ringed with white
    zp = lambda v: lerp(ZM+.35, ZM+.1, (v-ft)/20); M.tube([(0, ft, zp(ft)), (0, MP-.1, zp(MP))], .5, 30, 'dark'); H = 29.4; lg = lambda s, v: (s*lerp(2.65, .42, (v-ft)/(H-ft)), v, lerp(-40.9, zp(H)+.35, (v-ft)/(H-ft)))
    for s in S_: M.tube([lg(s, ft), lg(s, H)], .37, 24, 'dark'); M.tube([lg(s, 24.5), lg(s, 25.3)], .385, 24, 'white'); M.lathe([(.66, 0), (.66, .12), (.44, .26), (0, .26)], lg(s, ft)[0], ft, lg(s, ft)[2], 'y', 22, 'grey'); M.box(.55, 1.5, .7, s*.34, H-.5, zp(H)+.35, .08, 'dark')
    M.tube([(0, 24.5, zp(24.5)), (0, 25.3, zp(25.3))], .515, 30, 'white'); [M.tube([lg(1, v), lg(-1, v)], .1, 10, 'dark') for v in (22.6, 27.2)]; ladder(M, lambda v: (0, zp(v)), 19.0, MP-.4, .5, -1)
    # the dark casing between them, a light in each face, a hood over its after door
    cs = lambda v, e=.1: [(lg(1, v)[0]*.92, lg(1, v)[2]+e), (-lg(1, v)[0]*.92, lg(1, v)[2]+e), (-.95, ZM-.45), (.95, ZM-.45)]; body(M, [flat(cs(ft), ft), flat(cs(17.4), 17.4), flat(cs(20.0), 20.0)], 'dark'); [M.tube(flat(cs(v), v), .045, 5, 'dark', closed=True) for v in (17.4, 20.0)]
    for s in S_: M.push(T(s*1.42, 18.6, -43.6) @ RY(s*(pi/2+.24))); M.cube(.9, .8, .06, 0, 0, .0, 'black'); M.box(1.1, .07, .22, 0, .46, .08, .01, 'dark'); M.pop()
    # her lamps' round tubs on either bow of it, the deck with its wooden floor about her struts, the bay abaft
    v = 20.0
    for s in S_:
        x, z = s*2.15, -41.2; M.lathe([(.5, v-1.25), (1.1, v-.3), (1.26, v-.12), (1.26, v), (0, v)], x, 0, z, 'y', 40, 'dark'); M.lathe([(1.2, v+.01), (0, v+.01)], x, 0, z, 'y', 36, 'wood'); M.wall(ring2(1.27, 30, 0, 2*pi-.01, x, z), lambda a, b: v-.05, lambda a, b: v+.85, .04, 'dark'); M.ring(1.28, .035, x, v+.86, z, 'y', 36, 5, 'dark'); M.ring(1.3, .02, x, v+1.15, z, 'y', 36, 4, 'rail'); [M.rod((x+1.3*math.cos(t), v+.85, z+1.3*math.sin(t)), (x+1.3*math.cos(t), v+1.15, z+1.3*math.sin(t)), .018, 4, 'rail') for t in [2*pi*i/8 for i in range(8)]]
    o = [(1.3, -42.4), (1.8, -44.2)]+[(1.75*math.sin(t), -46.2+1.75*math.cos(t)) for t in [lerp(1.45, pi, i/9) for i in range(10)]]; a = o+[(-x, z) for x, z in o[:-1][::-1]]; body(M, [flat([(x*.8, lerp(z, -45, .2)) for x, z in a], 19.9), flat(a, 20.5), flat(a, 20.62)], 'dark', top='wood'); M.wall(a+[a[0]], lambda x, z: 20.55, lambda x, z: 21.55, .05, 'dark'); M.tube(flat(a, 21.55), .04, 5, 'dark', closed=True)
    # blocks for the derrick's falls down the after side of the mast
    for v in (23.9, 25.6, 27.3): M.beam((0, v, zp(v)-.4), (0, v+.1, zp(v)-1.15), .12, .2, 'dark'); M.lathe([(0, -.13), (.3, -.13), (.3, .13), (0, .13)], 0, v+.12, zp(v)-1.35, 'x', 18, 'dark')
    # her masthead: the thin dark star her shrouds are spread on, the railed deck, the lantern, the locker with its two little poles before the topmast
    starfish_(M, MP-.5, zp(MP), (5.3, 3.4, 4.2, 3.0, 4.0, 3.0, 4.2, 3.4)); yard_on(M, 29.95, -46.4, 7.45, .11); o = [(2.0, -47.25), (2.0, -42.5), (1.5, -41.95)]; slab(M, o, MP+.02, 'deck', .2); rails(M, both(o), MP+.02, closed=True, every=1.0); lantern_(M, MP+.02, -46.1)
    M.box(.7, 1.3, .9, -.9, MP+.67, -42.9, .03, 'grey'); [M.rod((-.9+e, MP+1.3, -42.9), (-.9+e, MP+2.5, -42.9), .035, 6, 'grey') for e in (-.15, .15)]; M.rod((0, MP-.2, -42.2), (0, MP+2.9, -39.2), .06, 8, 'grey'); M.rod((0, MP-.4, -42.4), (0, MP-1.5, -43.4), .05, 7, 'grey')
    zt = lambda v: lerp(-44.75, -43.95, (v-MP)/18.5); pole(M, (0, MP-.2, zt(MP)), (0, 50.0, zt(50)), table([(31, .3), (37, .26), (44.3, .17), (44.6, .1), (50, .06)])); ladder(M, lambda v: (0, zt(v)), MP+.5, 43.5, .25, 1)
    yard_on(M, 37.4, zt(37.4)+.3, 5.85, .1); yard_on(M, 40.7, zt(40.7)+.25, 1.95, .07); yard_on(M, 42.35, zt(42.3)+.25, 4.1, .08); basket(M, 0, 43.3, zt(43.3), 1); setyard(M, 46.25, zt(46), 2.75); setyard(M, 49.9, zt(50), 2.55); [M.rod((-.22, v, zt(v)), (.22, v, zt(v)), .03, 5, 'grey') for v in (45.2, 47.2, 48.0, 48.8)]
    M.rod((0, 36.6, zt(36.6)), (0, 36.5, zt(36)-1.5), .05, 7, 'grey'); M.lathe([(.16, 0), (.2, .2), (.1, .5), (0, .55)], 0, 36.5, zt(36)-1.5, 'y', 12, 'grey')
    # her main derrick, its heel in the notch, its head raised abaft over her boats
    a, b = Vector((0, 14.7, -45.6)), Vector((0, 17.0, -64.4)); u = (b-a).normalized(); L_ = (b-a).length; M.box(.8, .9, .8, 0, 14.5, -45.5, .06, 'grey'); M.tube([a, a+u*1.5, a+u*(L_-1.6), b], .27, 22, 'grey'); [M.tube([a+u*(L_*t-.1), a+u*(L_*t+.1)], .33, 20, 'grey') for t in (.1, .36, .64, .9, .965)]
    M.lathe([(0, -.2), (.42, -.2), (.42, .2), (0, .2)], 0, b.y+.15, b.z-.1, 'x', 20, 'grey'); [M.lathe([(0, -.1), (.2, -.1), (.2, .1), (0, .1)], 0, b.y+e, b.z-.5, 'x', 16, 'grey') for e in (.55, -.45)]; M.rod((0, b.y-.5, b.z-.5), (0, 14.2, b.z-.5), .02, 5, 'rail'); M.box(.28, .6, .22, 0, 13.9, b.z-.5, .05, 'dark')
    for v, e in ((27.4, .5), (27.4, .25), (25.7, 0), (24.0, -.3)): M.rod((0, v, zp(v)-1.5), (0, b.y+.3+e*.4, b.z), .014, 4, 'rail')


# ---- her after directors: one on a tall post, two side by side abaft it on a wedge of a house ---------------------------------------------------------------------------
def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 28; h = [(.95, -80.0), (4.3, -85.3), (4.45, -87.2), (3.6, -88.8)]; o = both(h[::-1]); post_(B, o, SA-.02, 12.0); footband(B, o, SA); deck_plate(B, both([(x*.985, z) for x, z in h[::-1]]), 12.04, .05)
    director(B, 0, SA, -81.0, pi, .84, True, False, 5.15); [director(B, s*2.3, 12.04, -86.6, pi, .84, True, False, 1.25) for s in S_]; B.door(0, SA+.1, -88.8, 'z-', .64, 1.55); [B.port(s*2.2, 11.1, -88.8, 'z-', .15) for s in S_]


# ---- her boats ---------------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B); D = SA
    def chocks(x, z, w, l): [(B.box(w*.9, .3, .3, x, D+.15, z+l*e, .03, 'wood'), [B.beam((x+s*w*.42, D+.05, z+l*e), (x+s*w*.5, D+1.0, z+l*e), .14, .16, 'wood') for s in S_]) for e in (-.3, .3)]
    motorboat(B, 1.35, D+.55, -58.8, pi, 15.2, 3.6, 1.8); chocks(1.35, -58.8, 3.6, 15.2); picket(B, 4.75, D+.5, -60.2, pi, 11.2, 2.6, 1.35); chocks(4.75, -60.2, 2.6, 11.2); pulling(B, 7.1, D+.45, -59.2, 0, 8.2, 2.1, .95); chocks(7.1, -59.2, 2.0, 8.2)
    pulling(B, -2.2, D+.5, -62.2, pi, 11.0, 2.9, 1.4); chocks(-2.2, -62.2, 2.8, 11.0); pulling(B, -5.2, D+.5, -62.6, pi, 11.6, 2.9, 1.3); chocks(-5.2, -62.6, 2.8, 11.6); pulling(B, 4.3, D+.35, -51.2, pi/2-.25, 5.2, 1.7, .75); pulling(B, -4.3, D+.35, -51.2, -pi/2+.25, 5.2, 1.7, .75)
    for s in S_:
        for x, z, w in ((10.2, -30.6, .22), (13.1, -41.6, .17)):
            v = MD(x, z)+.45; w = -s*w; pulling(B, s*x, v, z, pi-w if 0 else w, 8.6, 2.2, 1.0); [B.box(1.6, .36, .22, s*x+e*math.sin(w), MD(x, z)+.2, z+e*math.cos(w), .02, 'wood') for e in (-2.4, 2.4)]
