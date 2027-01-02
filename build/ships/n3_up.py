"""Steel Currents: Naval Battles. (Remodeled) The N3's upperworks, drawn afresh off the owner's own large pictures of her (2 Jan 2027). A camera was solved for each of the five together, off her
stem, stern, masts and yards, and every place and height below was read through them, then set to her real length, breadth and draught (the model in the pictures stands a twelfth taller for her
length than the ship the Admiralty drew). Her fittings are those of the G3's pictures, and are drawn by the same hands (traced.py, g3_up.py): one tall tower of flat plate whose front goes up square
through two storeys of lights; a tripod before a single broad funnel with its white directors either side; her boats on the long after deck, a second tripod, a screened house right aft.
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
import traced as tr, g3_up as g3
from g3_up import solid_, lip, wm, wmir, leaning, _arc, low
from traced import glazed, body, flat, post_, plate3, knee, ring2, director, hacs_cab, conning_, bundle, cased, drum_, grating, ribbed, coned, gunring, basket, setyard, lantern_, starfish_
MD = ME = None
S_ = (1, -1)
SA, UH = 9.4, 11.8                          # her long after deck, the deck on it that carries her funnel
CT, FL, U2, UD = 13.5, 21.25, 23.55, 25.5       # the deck of the house under her tower, her two bridges, the open one over them
ZF, LF, WF, FT = -50.1, 4.6, 2.75, 24.4         # her funnel
ZT, ZM, TH, MP = -34.6, -101.2, 29.3, 27.6     # her two tripods, their heads
low = lambda x, z: MD(x, z)-.06


# ---- her houses -----------------------------------------------------------------------------------------------------------------------------------------------
HF = [(1.5, -1.15), (4.7, 2.0)]+_arc((4.65, 3.1), 1.15, -55, 0, 4)+[(5.8, 9.6), (5.1, 11.8), (4.0, 15.0), (3.0, 18.6), (2.6, 21.4)]+_arc((0, 22.9), 2.55, -6, 90, 12)[:-1]
HX = [(3.55, 18.4), (3.45, 21.2)]+_arc((0, 22.9), 3.3, -10, 90, 14)[:-1]
UW = [(2.9, -58.2), (4.9, -55.0), (3.1, -30.4)]           # the upper house
AB = [(1.0, -69.3), (2.3, -68.9), (2.3, -62.2), (1.5, -61.2)]           # the block between her after tubs
def HA(): e = lambda z: (ME(z)-.05, z); return [e(-124.86), e(-121), e(-118), e(-113.8), (7.85, -90.6), (6.2, -89.6), (5.5, -87.8), (5.5, -85.6), (6.6, -83.6), (8.7, -82.5), (11.2, -79.0), (10.6, -50.0), (3.6, -30.4)]


def houses(out):
    A = P('Long_Deck'); out.append(A); A.crease = 26; h = HA(); o = both(h); A.prism(o, low, SA-.06, 'grey', bottom=False, top=False); deck_plate(A, both(grown(h, .05)), SA, .1, 'deck'); footband(A, [q for q in o if q[1] > -113], MD); i9 = h.index((7.85, -90.6))
    Wl = lambda a, b, t, y, off=0.0: wm(h[a], h[b], t, y, off)
    for s in S_:
        for j in range(18): A.push(wmir(s, Wl(-3, -2, (j+.6)/18.4, SA-.85))); A.port(0, 0, 0, 'z+', .155); A.pop()
        for j in range(9): A.push(wmir(s, Wl(i9-1, i9, (j+.6)/9.4, SA-.85))); A.port(0, 0, 0, 'z+', .155); A.pop()
        for z in (-115.4, -117.2, -119.8, -121.6): eye(A, s*(ME(z)-.05), SA-.85, z, s*pi/2, .15)
        for t in (.3, .72): float_(A, wmir(s, Wl(-2, -1, 1-t, MD(8, -42)+1.35, .02)), 2.6, 1.15)
        for t in (.22, .55): float_(A, wmir(s, Wl(-3, -2, 1-t, MD(11, -62)+1.3, .02)), 2.5, 1.1)
        for t in (.42, .56, .7): float_(A, wmir(s, Wl(i9-1, i9, 1-t, MD(8, -102)+1.25, .02)), 2.5, 1.1)
        for a, b, t in ((-2, -1, .48), (-3, -2, .9), (-3, -2, .55), (-3, -2, .2)): grating(A, wmir(s, Wl(a, b, t, MD(9, -50)+1.2)), 1.7, .5)
        for t, d in ((.56, .62), (.2, .62)): x, z = lerp(h[-2][0], h[-1][0], t), lerp(h[-2][1], h[-1][1], t); drum_(A, s*(x+d), MD(x+d, z), z, 1.95, .47)
        for t in (.7, .4, .12): x, z = lerp(h[-2][0], h[-1][0], t)+.5, lerp(h[-2][1], h[-1][1], t); A.push(T(s*x, MD(x, z), z) @ RY(s*.34)); A.box(.6, .75, 1.3, 0, .38, 0, .03, 'grey'); A.pop()
        for z in (-52.4, -73.6): A.rungs(s*(lerp(10.6, 11.2, (-50-z)/29)+.02), MD(11, z)+.2, SA+.5, z, X_(s), .44, .32, .14)
        rails(A, [(s*(x-.09), z) for x, z in [*h[3:][::-1][:-10], *[q for q in h[3:][::-1][1:]]]], SA, closed=False, every=1.6) if 0 else rails(A, [(s*(x-.1), z) for x, z in h[::-1]], SA, closed=False, every=1.6)
        ribbed(A, [(s*3.9, -30.0), (s*8.0, -36.0), (s*13.2, -44.6)], lambda x, z: MD(x, z), .95, -s, 1.25, .75); A.door(s*(h[i9][0]+.36), MD(8, -95)+.12, -95.0, X_(s), .7, 1.6) if 0 else None
        for x, z in ((8.2, -43.2), (9.4, -49.4), (9.9, -58.6), (10.3, -62.0), (4.2, -59.6), (10.6, -73.0), (10.3, -76.4), (4.5, -83.8), (7.1, -92.6), (7.2, -98.4), (7.0, -103.0), (5.0, -116.2), (4.6, -121.8)): mushroom(A, s*x, SA, z, .23, .75)
        for x, z, a in ((5.1, -50.6, 0), (4.95, -52.6, 0), (9.0, -60.9, .4), (9.2, -70.0, 0), (6.4, -71.2, 0), (3.6, -70.4, 0), (5.6, -58.9, .3)): ready_box(A, s*x, SA, z, 1.0, .8, .5, s*a)
        for z in (-41.0, -47.2): x = lerp(UW[2][0], UW[1][0], (z+30.4)/-24.6)+.62; drum_(A, s*x, SA, z, 1.95, .46)
        # the upper house: lights along it, its rail, a stair down its after end; her lesser works there
        for j in range(13): A.push(wmir(s, wm(UW[1], UW[2], (j+.6)/13.4, UH-.8))); A.port(0, 0, 0, 'z+', .15); A.pop()
        for t in (.32, .74): grating(A, wmir(s, wm(UW[1], UW[2], t, SA+.85)), 1.7, .5)
        rails(A, [(s*.0, -58.15), (s*2.85, -58.15), (s*4.85, -55.0), (s*3.05, -30.45), (0, -30.45)], UH, closed=False, every=1.5); A.stairs((s*3.9, SA, -60.2), (s*3.3, UH, -57.4), .6)
        for x, z in ((2.3, -31.8), (3.3, -41.2), (3.9, -56.0)): mushroom(A, s*x, UH, z, .21, .65)
        for x, z, a in ((1.6, -33.0, 0), (2.9, -39.4, 0)): ready_box(A, s*x, UH, z, .9, .7, .45, a)
    o = both(UW); A.prism(o, SA-.02, UH-.06, 'grey', bottom=False, top=False); footband(A, o, SA); deck_plate(A, both(grown(UW, .05)), UH, .1, 'deck'); A.door(0, SA+.1, -58.2, 'z-', .7, 1.6); rails(A, [(3.5, -30.5), (-3.5, -30.5)], SA, closed=False, every=1.2) if 0 else None
    tb = ME(-124.86)-.05; rails(A, [(tb-.1, -124.75), (-tb+.1, -124.75)], SA, closed=False, every=1.3)
    # the block between her after tubs: a boxed house with a walk of wood on it
    post_(A, both(AB), SA-.02, 14.05); deck_plate(A, both([(x*.98, z) for x, z in AB]), 14.08, .05, 'wood'); footband(A, both(AB), SA); [A.port(s*2.3, 11.9, z, X_(s), .16) for s in S_ for z in (-63.0, -67.8)]; A.door(0, SA+.1, -69.3, 'z-', .66, 1.55); rails(A, [(1.0, -69.2), (-1.0, -69.2)], 14.1, closed=False, every=.9); A.rungs(1.7, SA+.3, 14.0, -69.12, 'z-', .42, .33, .12)


# ---- her pom-poms' tubs, her guns' -------------------------------------------------------------------------------------------------------------------------------
def tubs(out, PM):
    B = P('Gun_Tubs'); out.append(B); B.crease = 28
    for s in S_:
        for x, z, v, k in PM:
            if k == 'cone': coned(B, s*x, z, SA, v, 2.9, lockers=(s*2.2, s*-.5))
            elif k == 'ring': gunring(B, s*x, z, SA, 2.95, 1.1, lockers=(s*2.5, s*-.6)); B.lathe([(1.5, SA), (1.5, SA+.05), (0, SA+.05)], s*x, 0, z, 'y', 44, 'deck')


# ---- her conning tower, and the round-fronted house under it ------------------------------------------------------------------------------------------------------------
def conning(out):
    C = P('Conning_Tower'); out.append(C); C.crease = 28; o = both(HF); C.prism(o, low, CT-.06, 'grey', bottom=False, top=False); footband(C, o, MD); deck_plate(C, both(grown(HF[2:], .04)), CT, .1, 'wood'); W = HF[6:11]+HX
    body(C, [flat(both([(x*.86, lerp(z, 22.9, .1)) for x, z in HX]), CT-.62), flat(both(HX), CT-.2), flat(both(HX), CT+.01)], top='wood'); shield(C, both(W), CT-.25, CT+1.0, every=1.25); conning_(C, CT, 20.8, 16.2)
    for s in S_:
        W_ = lambda i, t, y, off=0.0: wmir(s, wm(HF[i], HF[i+1], t, y, off)); N = len(HF)
        for i, t, y in ((7, .35, 12.3), (8, .3, 12.3), (8, .9, 12.3), (9, .5, 12.3), (10, .5, 12.3), (8, .2, 10.3), (9, .25, 10.3), (9, .85, 10.3), (8, .75, 8.4), (9, .6, 8.2), (10, .5, 9.3)):
            with C.at(W_(i, t, y)): C.port(0, 0, 0, 'z+', .17)
        for i, t in ((7, .25), (8, .75)): bundle(C, W_(i, t, CT+.35, .03), 2.1, .28)
        bundle(C, T(s*3.52, CT+.35, 19.4) @ RY(s*pi/2), 2.1, .28); [(C.push(T(s*(3.35 if z > 20 else 3.45), CT-1.35, z) @ RY(s*pi/2)), C.box(.12, 2.5, .24, 0, 1.15, .1, .02, 'grey'), C.pop()) for z in (20.9, 17.9)]
        cased(C, T(s*2.15, MD(2.6, 24.2), 24.25) @ RY(s*.95), .55, 5.3, .42); cased(C, T(s*2.48, MD(2.6, 23.4), 23.4) @ RY(s*1.3), .5, 5.1, .4); cased(C, W_(8, .55, 9.0), .22, 3.2, .14)
        for z in (9.9, 6.5):                                                                 # two and two floats on her side under her tower
            for y in (8.95, 7.6): float_(C, T(s*5.83, y, z) @ RY(s*pi/2), 2.75, 1.2)
        gunring(C, s*2.95, 16.6, CT, 1.15, 1.35); gunring(C, s*4.0, 14.1, CT, 1.15, 1.35); C.lathe([(.16, CT), (.16, CT+.5), (.3, CT+.62), (.3, CT+.95), (.1, CT+.98), (0, CT+.98)], s*2.45, 0, 18.4, 'y', 20, 'grey')
        x, z = 4.95, 11.2; C.lathe([(1.1, CT), (1.1, 15.15), (1.0, 15.18), (1.0, 15.5), (1.42, 15.72), (1.46, 15.85), (0, 15.85)], s*x, 0, z, 'y', 44, 'grey'); [(C.push(T(s*x, 14.8, z) @ RY(s*e)), C.cube(.36, .17, .04, 0, 0, 1.1, 'black'), C.box(.44, .05, .16, 0, .14, 1.14, .01, 'grey'), C.pop()) for e in (.1, .95, 1.8)]
        o = [(3.0, 14.1)]+[(x+1.5*math.sin(t), z+1.5*math.cos(t)) for t in [lerp(-.3, pi-.1, i/14) for i in range(15)]]+[(4.1, 9.2)]; C.prism(side(o[::-1], s), 15.7, 15.84, 'grey'); deck_plate(C, side(o[::-1], s), 15.87, .04, 'deck'); shield(C, [(s*a, b) for a, b in o], 15.65, 16.95, every=.9); plate3(C, [(s*3.1, 15.7, 14.0), (s*4.3, 15.7, 12.8), (s*3.4, 14.6, 13.2)], .08)
        # the light guns' stage on the after corner of the house, on its holed brackets
        stage(C, s, 5.75, 10.95, .95, 3.9)
    with C.at(T(0, 9.6, 25.48)): C.lathe([(.05, .42), (.08, .4), (.13, .15), (.2, 0), (.17, 0), (0, .3)], ax='y', seg=18, mat='brass'); C.beam((0, .45, -.05), (0, .45, .1), .05, .05, 'grey')


def stage(C, s, x, y, h, z):
    "a stage for two light guns stood out from her after corner, screened, tall at its after end, three holed brackets and a slant pipe under it"
    g = [(x-.5, z+2.1), (x+.95, z+1.7), (x+1.15, z-.9), (x-.2, z-2.9), (x-2.0, z-2.6)]; C.prism(side(g[::-1], s), y-.18, y-.02, 'grey'); deck_plate(C, side(g[::-1], s), y, .04, 'deck'); shield(C, [(s*u, w) for u, w in g], y-.25, y+h, every=.95)
    plate3(C, [(s*(x-.2), y+h-.1, z-2.9), (s*(x-1.6), y+h-.1, z-2.68), (s*(x-1.6), y+2.3, z-2.68), (s*(x-.4), y+2.45, z-2.86)], .07); [knee(C, (s*a, y-.2, b), (s*c, y-.2, d), 2.3, .08, True) for a, b, c, d in ((x-.25, z+1.7, x+.85, z+1.5), (x-.25, z+.3, x+1.0, z+.1), (x-.4, z-1.2, x+.55, z-1.6))]


# ---- her tower ----------------------------------------------------------------------------------------------------------------------------------------------------
SL = [(1.7, -1.0), (4.8, 2.6), (4.62, 7.5), (3.35, 12.85)]           # after corner, quarter, shoulder, fore corner
NO = (1.38, 18.6)                                                   # the corner of her square front


def tower(out):
    B = P('Tower'); out.append(B); B.crease = 24; a, q, h, f = SL; c = (0, 7.5); solid_(B, SL, CT-.1, FL, bottom=False, top=False); deck_plate(B, both(SL), FL, .05, 'lino')
    pr = [(-f[0], f[1]-.05), (-NO[0], NO[1]), NO, (f[0], f[1]-.05)]; B.prism(pr[::-1], CT, FL, 'grey', bottom=False, top=False); deck_plate(B, pr[::-1], FL, .05, 'lino'); cw = pr[::-1]
    for v in (16.1, 17.9, 19.3):
        [B.tube([(s*x*1.003, v, z*1.0003) for x, z in (NO, f, h, q, a)], .022, 4, 'grey') for s in S_]; B.tube([(-NO[0], v, NO[1]+.01), (NO[0], v, NO[1]+.01)], .022, 4, 'grey')
    d = lambda u, v, t: (lerp(u[0], v[0], t), lerp(u[1], v[1], t)); S = lambda s, o: [(s*x, z) for x, z in o]; m, m2 = d(f, NO, .2), d(f, h, .25)
    # two storeys: on her front and the fore part of her sides a belt of lights to each; abaft the step belts again, the lower of them open bays
    for y0, ya, yb, y1, yc, yd in ((FL-.02, 22.42, 23.05, U2-.05, 22.1, 22.72), (U2-.05, 24.58, 25.12, UD+.02, 24.5, 25.05)):
        glazed(B, [NO, (-NO[0], NO[1])], y0, ya, yb, y1, .95, c, th=.08, mull=.14)
        for s in S_:
            glazed(B, S(s, [f, m]), y0, ya, yb, y1, 9, c, th=.08, blank=(0,)); glazed(B, S(s, [m, NO]), y0, ya, yb, y1, 1.25, c, th=.08, mull=.13); glazed(B, S(s, [f, m2]), y0, yc, yd, y1, 9, c, th=.1, blank=(0,)); up = y0 > FL
            glazed(B, S(s, [m2, h]), y0, yc, yd, y1, 1.05 if up else 3, c, th=.1); glazed(B, S(s, [h, q]), y0, yc, yd, y1, .98 if up else 1.7, c, th=.1); glazed(B, S(s, [q, a]), y0, yc, yd, y1, 1.5 if up else 1.8, c, th=.1)
    for s in S_:                                                                                  # the round clear-view screens in the outer lights of her front
        for y in (22.73, 24.85): B.ring(.24, .04, s*.95, y, NO[1]-.02, 'z', 24, 6, 'grey')
    B.cube(3.4, UD-FL, .1, 0, (UD+FL)/2, -.95, 'grey'); full = [a, q, h, f, NO]; slab(B, [(x*.985, z-.02) for x, z in full], U2, 'lino', .08); slab(B, [(x*.985, z-.02) for x, z in full], UD, 'wood', .1)
    # the screen of her open bridge, a proud lip right round before, the round bays on her quarters
    bay = [(4.85+1.7*math.sin(t), 1.55+1.7*math.cos(t)) for t in [lerp(0, 2.35, i/12) for i in range(13)]]; top = UD+1.1
    for s in S_:
        o = S(s, [NO, f, h, (4.78, 3.3)]+bay+[(4.0, .75)]); shield(B, o, UD-.06, top, every=1.25); g = [(4.2, 3.1)]+[(lerp(x, 4.6, .25), lerp(z, 1.8, .25)) for x, z in bay]+[(4.0, 1.0)]; G = [(4.2, 3.2)]+bay+[(4.0, .9)]; body(B, [flat(S(s, g), UD-.5), flat(S(s, G), UD-.1), flat(S(s, G), UD-.01)], top='wood'); rails(B, S(s, [(3.9, .8), (1.7, -.9)]), UD, closed=False, every=1.0)
        L_ = S(s, [(0, NO[1]+.2), (NO[0]+.16, NO[1]+.2), (f[0]+.16, f[1]+.1)]); B.wall(L_, lambda x, z: top-.3, lambda x, z: top+.02, .05); B.tube(flat(L_, top+.02), .05, 6, 'grey')
        for x, z, r in ((.9, 17.4, 0), (1.55, 15.6, 0), (2.4, 13.4, 0), (2.9, 11.3, 0)): B.lathe([(.16, 0), (.16, .5), (.11, .55), (.11, .95), (.22, 1.0), (.22, 1.14), (0, 1.16)], s*x, UD, z, 'y', 16, 'grey'); B.box(.36, .26, .3, s*x, UD+1.24, z, .05, 'grey')
        target_post(B, s*1.2, UD, 14.6, s*.5); lookout(B, s*2.75, UD, 9.6, s*1.3)
    shield(B, [NO, (-NO[0], NO[1])], UD-.06, top, every=1.2)
    # the wireless spars run out ahead from her top, and the caged look-out on its bracket
    for s in S_: B.rod((s*1.3, top-.15, NO[1]+.1), (s*.12, 26.75, 23.3), .055, 7, 'grey'); B.rod((s*3.4, top-.1, 12.6), (s*1.5, 26.7, 19.2), .04, 6, 'grey'); B.rod((s*.7, 25.3, NO[1]), (s*.45, 25.5, 20.9), .045, 6, 'grey')
    B.rod((-.55, 26.75, 22.0), (.55, 26.75, 22.0), .035, 6, 'grey'); B.rod((-.3, 26.75, 23.0), (.3, 26.75, 23.0), .03, 6, 'grey'); o = [(.5, 20.0), (.5, 20.95), (-.5, 20.95), (-.5, 20.0)]; deck_plate(B, o, 25.55, .05); [B.tube(flat(o, 25.55+v), .022, 4, 'grey', closed=True) for v in (.55, 1.05)]; [B.rod((x, 25.55, z), (x, 26.6, z), .022, 4, 'grey') for x, z in o]; B.beam((0, 25.45, NO[1]), (0, 25.5, 20.9), .1, .1, 'grey')
    for s in S_:
        D_ = lambda t, y, off=0.0: wmir(s, wm(f, NO, t, y, off)); H_ = lambda t, y, off=0.0: wmir(s, wm(f, h, t, y, off)); Q_ = lambda t, y, off=0.0: wmir(s, wm(h, q, t, y, off)); R_ = lambda t, y, off=0.0: wmir(s, wm(q, a, t, y, off))
        for m_, r in ((D_(.2, 20.1), .29), (D_(.55, 20.1), .29), (D_(.84, 20.1), .29), (D_(.5, 16.9), .28), (Q_(.1, 17.3), .28), (Q_(.8, 17.3), .27), (Q_(.25, 20.3), .22), (R_(.3, 20.4), .2), (R_(.5, 16.2), .2)):
            with B.at(m_): B.port(0, 0, 0, 'z+', r)
        if s > 0: B.port(.1, 20.1, NO[1], 'z+', .26); B.lathe([(.16, 0), (.2, .05), (.14, .14), (0, .16)], .1, 23.55, NO[1]-.02, 'z', 18, 'brass')
        with B.at(D_(.52, 21.3)): body(B, [[(-1.45, -.1, 0), (1.45, -.1, 0), (1.15, -.1, .62), (-1.15, -.1, .62)], [(-1.45, .62, 0), (1.45, .62, 0), (1.2, .66, .7), (-1.2, .66, .7)]]); body(B, [[(-.65, -.78, 0), (.65, -.78, 0), (.6, -.76, .05), (-.6, -.76, .05)], [(-1.45, -.09, 0), (1.45, -.09, 0), (1.15, -.09, .62), (-1.15, -.09, .62)]])
        with B.at(D_(.42, 23.75)): body(B, [[(-.5, -.5, 0), (.5, -.5, 0), (.45, -.48, .05), (-.45, -.48, .05)], [(-.95, .32, 0), (.95, .32, 0), (.8, .34, .5), (-.8, .34, .5)]])
        with B.at(H_(.66, 21.35)): q0 = lambda w, d_: [(-w, 0)]+[(w*math.sin(t), d_*math.cos(t)**.5) for t in [lerp(-1.45, 1.45, i/10) for i in range(11)]]+[(w, 0)]; body(B, [[(x, v, z) for x, z in q0(w, d_)] for w, d_, v in ((1.0, .25, -.85), (1.2, .58, -.6), (1.2, .58, .72))]); B.tube([(x, .72, z) for x, z in q0(1.2, .58)], .045, 6, 'grey')
        x, y, z = (wm(f, h, .5, 22.42, -.35)).translation; B.push(T(s*x, y, z) @ RY(s*1.25)); B.lathe([(0, -.24), (.2, -.2), (.25, 0), (.25, .2), (.21, .22)], ax='z', seg=22, mat='dark'); B.lathe([(.21, .19), (0, .19)], ax='z', seg=18, mat='glass'); B.rod((0, -.2, 0), (0, -1.1, 0), .05, 8, 'dark'); B.pop()
        g = [(3.45, 12.45), (4.75, 12.5), (6.75, 11.35), (6.55, 10.0), (4.55, 7.9)]; B.prism(side(g[::-1], s), 18.45, 18.62, 'grey'); deck_plate(B, side(g[::-1], s), 18.65, .04, 'deck'); shield(B, [(s*u, w) for u, w in g], 18.35, 19.55, every=1.05)
        for p0, p1, dr in (((3.85, 10.9), (6.5, 11.0), 1.9), ((4.35, 8.9), (6.2, 9.9), 1.7)): knee(B, (s*p0[0], 18.45, p0[1]), (s*p1[0], 18.45, p1[1]), dr, .07, True)
        B.box(1.0, 1.1, .95, s*6.6, 19.3, 10.3, .03, 'red' if s > 0 else 'grey'); B.box(1.06, .06, 1.0, s*6.6, 19.87, 10.3, .02, 'grey'); stage(B, s, 4.95, 18.25, .9, 3.9); B.tube([(s*2.8, 15.5, -.1), (s*2.9, 15.9, -.55), (s*4.4, 17.6, -.6)], .1, 10, 'grey')
        for t0, y0, y1, M_ in ((.1, CT, 19.6, D_), (.1, 17.4, 21.8, H_)): B.push(M_(t0, 0)); B.rungs(0, y0, y1, 0, 'z+', .42, .33, .1); B.pop()
        # walks over her back, the steps between
        w_ = [(3.5, .9), (4.0, -.7), (2.6, -3.3), (1.2, -3.3), (1.2, -1.0)]; deck_plate(B, side(w_[::-1], s), 23.2, .07); rails(B, [(s*u, v) for u, v in w_[1:4]], 23.2, closed=False, every=1.0); B.stairs((s*2.0, 23.2, -2.9), (s*2.0, UD, -1.3), .55); knee(B, (s*2.9, 23.13, .2), (s*3.6, 23.13, -1.0), 1.0, .05)
    rails(B, [(1.2, -3.3), (-1.2, -3.3)], 23.2, closed=False, every=.8); deck_plate(B, [(1.25, -3.3), (1.25, -1.0), (-1.25, -1.0), (-1.25, -3.3)][::-1], 23.2, .07); B.tube([(0, 20.5, -1.05), (0, 29.9, -1.1)], .5, 30, 'grey')
    B.door(0, MD(0, -1)+.12, -1.17, 'z-', .7, 1.6); B.rungs(.9, MD(0, -1)+2.2, 23.1, -1.05, 'z-', .42, .33, .1)


# ---- her directors, her open top, the pole mast behind it ------------------------------------------------------------------------------------------------------------
TR = [(1.15, -.95), (1.5, -.35), (1.3, 3.0), (.62, 5.9)]


def tops(out):
    B = P('Directors'); out.append(B); B.crease = 28; director(B, 0, UD, 10.8, 0, 1.0, True, True, 3.7, True); [director(B, s*3.0, UD, 6.9, s*.95, .76, False, False, 1.85, False, 2) for s in S_]; zt = -4.45; Y = 32.35
    bx = [(1.75, .8), (1.75, 5.4), (1.1, 7.2)]; solid_(B, bx, UD, 27.6, bottom=False); slab(B, grown(bx, .12), 27.7, 'deck', .09); [eye(B, s*1.75, 26.6, 2.0, s*pi/2, .17) for s in S_]; [B.box(.06, .5, .7, s*1.77, 26.5, 3.9, .02, 'white') for s in S_]
    body(B, [flat(both([(1.3, -1.0), (1.62, -.35), (1.45, 3.1), (.72, 6.15)]), UD), flat(both(TR), Y-.25)]); ab = [(1.3, -.95), (1.78, -.3), (1.62, 2.8)]; solid_(B, ab, UD, 29.7, bottom=False); lip(B, ab, 29.7, .035); [lip(B, [(x*1.02+.03, z) for x, z in TR], v, .024) for v in (27.9, 29.7)]
    for s in S_: plate3(B, [(s*.5, Y-.2, 8.3), (s*.5, Y-.2, 5.7), (s*.6, 30.5, 5.85)], .1); B.push(T(s*1.79, 0, .9) @ RY(s*pi/2)); [B.box(.6, .42, .06, 0, v, .0, .04, 'grey') for v in (26.0, 26.6, 27.2, 27.8)]; eye(B, .55, 27.6, 0, 0, .18); B.pop(); [plate3(B, [(s*1.1, Y-.2, z), (s*2.3, Y-.2, z), (s*1.15, 31.0, z)], .07) for z in (.6, 3.2)]
    TP = [(1.1, -1.45), (1.75, -1.1), (1.95, 2.6), (2.5, 3.4), (2.35, 4.5), (1.5, 8.6)]; solid_(B, TP, Y-.23, Y-.03); deck_plate(B, both(TP), Y+.05, .05, 'wood'); F_ = [(2.38, 4.35), (1.5, 8.6), (-1.5, 8.6), (-2.38, 4.35)]; shield(B, F_, Y-.2, Y+1.25, every=.95)
    L_ = [(2.62, 4.35), (1.66, 8.82), (-1.66, 8.82), (-2.62, 4.35)]; B.wall(L_, lambda x, z: Y+.97, lambda x, z: Y+1.29, .05); B.tube(flat(L_, Y+1.29), .045, 6, 'grey')
    for i in range(3):
        a, b = L_[i], L_[i+1]; l = math.dist(a, b); k = round(l/.55); n = ((b[1]-a[1])/l, -(b[0]-a[0])/l)
        for j in range(k): t = (j+.5)/k; x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); g = 1 if n[0]*x+n[1]*(z-4) > 0 else -1; plate3(B, [(x, Y+.99, z), (x-n[0]*g*.24, Y+.99, z-n[1]*g*.24), (x-n[0]*g*.24, Y+.6, z-n[1]*g*.24)], .05)
    for s in S_: shield(B, [(s*1.95, 2.6), (s*1.75, -1.1), (s*1.1, -1.45)], Y-.2, Y+1.25, every=.95); rails(B, [(s*1.98, 2.65), (s*2.5, 3.4), (s*2.4, 4.3)], Y+.05, closed=False, every=.7); target_post(B, s*1.0, Y+.05, 7.4, s*.6); lookout(B, s*1.85, Y+.05, 5.8, s*1.2)
    B.lathe([(.78, Y), (.78, Y+2.1), (.95, Y+2.26), (0, Y+2.26)], 0, 0, 4.45, 'y', 36, 'grey'); [(B.push(T(0, Y+.8, 4.45) @ RY(a)), B.cube(.2, .12, .04, 0, 0, .78, 'black'), B.pop()) for a in (-.9, 0, .9)]; B.rungs(0, Y+.2, Y+2.0, 3.67, 'z-', .36, .3, .1); hacs_cab(B, 0, Y+2.26, 4.45, 0, .98); B.lathe([(1.15, Y), (1.15, Y+.85), (0, Y+.85)], 0, 0, .05, 'y', 40, 'grey'); hacs_cab(B, 0, Y+.82, .05, 0, .98, 1.05)
    w = [(1.0, -6.0), (1.0, -1.45)]; slab(B, w, Y+.05, 'deck', .08); rails(B, [(.95, -1.45), (.95, -5.95), (-.95, -5.95), (-.95, -1.45)], Y+.05, closed=False, every=.85)
    for s in S_: B.rod((s*.8, Y, -5.7), (s*.9, 31.1, -1.0), .06, 8, 'grey'); B.beam((s*.75, 29.85, -1.0), (s*.22, 29.85, -5.0), .12, .16, 'grey'); B.beam((s*.75, 28.5, -1.0), (s*.22, 29.7, -4.9), .1, .14, 'grey'); [B.rod((s*lerp(.75, .22, t), 29.85, lerp(-1, -5, t)), (s*lerp(.75, .22, t-.12), lerp(28.5, 29.7, t-.12), lerp(-1, -5, t-.12)), .04, 5, 'grey') for t in (.3, .6)]
    slab(B, [(.32, -5.1), (.5, -4.0), (.8, -1.0)], 29.98, 'grey', .1); pole(B, (0, 29.95, zt), (0, 46.9, zt-.1), table([(28, .3), (32, .29), (41.2, .2), (41.6, .1), (47, .06)])); ladder(B, lambda v: (0, zt), 32.6, 40.6, .24, 1); basket(B, 0, 40.1, zt); setyard(B, 43.1, zt-.1, 2.9); setyard(B, 46.7, zt-.1, 2.95); [B.rod((-.25, v, zt), (.25, v, zt), .03, 5, 'grey') for v in (42.1, 43.9, 44.6, 45.3)]


# ---- her funnel, with what stands on it ----------------------------------------------------------------------------------------------------------------------------------
def funnel_(out):
    B = P('Funnel'); out.append(B); B.crease = 30; zf, l = ZF, LF; pi_ = [(.55, 22.4, .17, ''), (-.55, 22.4, .17, ''), (.18, 21.8, .1, 'plain'), (-.18, 21.8, .1, 'plain'), (1.02, 21.2, .13, 'plain'), (-1.02, 21.2, .13, 'plain'), (2.9, 23.2, .27, ''), (-2.9, 23.2, .27, '')]
    tr.funnel(B, 0, zf, WF, l, UH, FT, 1.05, pi_, 4, 1, stage=19.9)
    for s in S_:
        B.tube([(s*(WF+.16), UH+.1, zf-l*.34), (s*(WF+.16), 21.4, zf-l*.34)], .15, 14, 'grey'); [B.beam((s*(WF-.05), v, zf-l*.34), (s*(WF+.18), v, zf-l*.34), .1, .12, 'grey') for v in (14, 16, 18, 20.4)]; B.tube([(s*(WF+.03), 22.6, zf-l*.3), (s*(WF+.28), 22.65, zf-l*.3)], .17, 14, 'grey')
        w_ = [(WF-.1, zf-l*.05), (WF+.62, zf-l*.05), (WF+.62, zf+l*.3), (2.3, zf+l*.84), (1.4, zf+l+.35), (1.2, zf+l-.5)]; deck_plate(B, side(w_, s), 19.9, .07); rails(B, [(s*a, b) for a, b in w_[1:5]], 19.9, closed=False, every=.7); [knee(B, (s*(WF-.02), 19.83, zf+l*q), (s*(WF+.6), 19.83, zf+l*q), .6, .05, False) for q in (0, .26)]
    # the stage right round the fore side of it, swelling to a round sponson either hand for her white high-angle directors
    v, x0, z0, R = 16.35, 4.35, zf+1.55, 1.95; o = [(WF-.15, zf-.85)]+[(x0+R*math.sin(t), z0+R*math.cos(t)) for t in [lerp(pi-.35, -.15, i/16) for i in range(17)]]+[(2.9, zf+l+.5), (1.5, zf+l+1.35)]; a = o+[(-x, z) for x, z in o[::-1]]
    def ringed(a, v, h, flat_, drop, mat='wood'):
        n = len(a); inn = lambda k: [(x*lerp(1, k, .6), lerp(z, zf, 1-k)) for x, z in a]; body(B, [flat(inn(.8), v-drop), flat(a, v-.15), flat(a, v)], top=mat); shield(B, a+([a[0]] if flat_ else []), v-.12, v+h, every=1.1)
    ringed(a, v, 1.05, False, .55)
    for s in S_:
        [knee(B, (s*(WF-.1), v-.4, z), (s*(x0+1.1), v-.2, z), 1.9, .07, True) for z in (z0-.8, z0+.6)]; B.lathe([(1.35, v), (1.35, v+.25), (1.2, v+.3), (0, v+.3)], s*x0, 0, z0, 'y', 40, 'grey')
        q = P('w'); hacs_cab(q, 0, 0, 0, 0, 1.2); M = T(s*x0, v+.3, z0) @ RY(s*pi/2); st = len(B.V); B.V += [tuple(M @ Vector(k)) for k in q.V]; W_ = 'white'; B.add([], [], 'white') if 0 else None
        mm = {m_: (m_ if m_ in ('black', 'glass', 'dark') else 'white') for m_ in q.mats}; B.V[st:] = []; by = {}
        for f_, mi in zip(q.F, q.M): by.setdefault(mm[q.mats[mi]], []).append(f_)
        for m_, fs in by.items(): B.add([tuple(M @ Vector(k)) for k in q.V], fs, m_)
    # her lamps' tubs abaft them, joined round her after end
    v = 18.5; x1, z1 = 3.95, zf-2.35; o = [(WF-.1, zf-.95)]+[(x1+1.4*math.sin(t), z1+1.4*math.cos(t)) for t in [lerp(.1, pi-.1, i/12) for i in range(13)]]+[(3.0, zf-l-.15), (1.6, zf-l-1.2)]; a = o+[(-x, z) for x, z in o[::-1]]; ringed(a, v, .95, False, .5)
    for s in S_: knee(B, (s*(WF-.1), v-.35, z1), (s*(x1+.9), v-.2, z1), 1.5, .07, True); B.tube([(s*3.3, UH, zf-l+.3), (s*3.3, v-.4, zf-l+.3)], .07, 8, 'grey')


# ---- the tripod before her funnel -------------------------------------------------------------------------------------------------------------------------------------
def legs(M, zm, y0, H, foot, spread, black, r0=.46, r1=.34):
    lg = lambda s, v: (s*lerp(spread, .4, (v-y0)/(H-y0)), v, lerp(foot, zm-.45, (v-y0)/(H-y0))); bl = y0+2.6
    M.tube([(0, y0, zm), (0, bl, zm)], r0+.02, 30, 'grey'); M.tube([(0, bl, zm), (0, H, zm)], r0, 30, black); M.lathe([(r0+.3, y0), (r0+.3, y0+.12), (r0+.05, y0+.3)], 0, 0, zm, 'y', 30, 'grey')
    for s in S_: M.tube([lg(s, y0), lg(s, bl)], r1+.02, 24, 'grey'); M.tube([lg(s, bl), lg(s, H-.5)], r1, 24, black); M.lathe([(r1+.28, 0), (r1+.28, .12), (r1+.05, .26), (0, .26)], lg(s, y0)[0], y0, lg(s, y0)[2], 'y', 22, 'grey')
    return lg
def foretripod(out):
    M = P('Fore_Tripod'); out.append(M); M.crease = 28; zm, y0, H = ZT, UH, TH; lg = legs(M, zm, y0, H, zm-3.3, 2.85, 'dark'); w0, w1 = 23.3, 24.1; M.tube([(0, w0, zm), (0, w1, zm)], .475, 30, 'white'); [M.tube([lg(s, w0+.6), lg(s, w1+.6)], .355, 24, 'white') for s in S_]
    for s in S_: M.box(.5, 2.4, .6, s*.3, H-1.4, zm-.35, .08, 'dark')
    M.lathe([(.62, H-.4), (.66, H-.2), (.66, H+.1), (.4, H+.2), (0, H+.2)], 0, 0, zm, 'y', 28, 'dark'); M.beam((0, H-1.2, zm-.4), (0, H-1.5, zm-1.4), .3, .1, 'dark'); [M.tube([lg(1, v), lg(-1, v)], .09, 10, 'dark') for v in (16.4, 26.6)]
    # the long oval look-out's stage about the three of them
    v = 21.3; o = [(2.85*math.sin(t)*(1 if abs(math.sin(t)) < 1 else 1), zm-.7+1.3*math.cos(t)) for t in [2*pi*i/40 for i in range(40)]]; body(M, [flat([(x*.86, lerp(z, zm-.7, .16)) for x, z in o], v-.5), flat(o, v-.12), flat(o, v)], 'dark', top='wood'); M.wall(o+[o[0]], lambda x, z: v-.05, lambda x, z: v+1.0, .05, 'dark'); M.tube(flat(o, v+1.0), .045, 6, 'dark', closed=True)
    for s in S_: knee(M, (s*.4, v-.45, zm-.2), (s*2.2, v-.4, zm-.5), 1.5, .07, False, 'dark')
    ladder(M, lambda y: (0, zm), UH+.4, H-.4, .5, 1); zt = lambda y: lerp(zm+.05, zm-.35, (y-H)/16); pole(M, (0, H-.3, zt(H)), (0, 45.6, zt(45.6)), table([(29, .3), (38, .24), (45.3, .17), (45.6, .12)])); ladder(M, lambda y: (0, zt(y)), H+.5, 44.5, .24, 1)
    yard_on(M, 38.75, zt(38.7)+.3, 6.8, .11); yard_on(M, 41.85, zt(41.8)+.25, 2.15, .07); yard_on(M, 43.6, zt(43.6)+.25, 4.8, .09); basket(M, 0, 44.5, zt(44.5)); M.rod((0, 38.3, zt(38)), (0, 38.2, zt(38)+2.2), .05, 7, 'grey'); M.rod((0, 38.2, zt(38)+2.2), (0, 39.6, zt(38)+2.2), .04, 6, 'grey'); [M.rod((-.3, v, zt(38)+2.2), (.3, v, zt(38)+2.2), .025, 5, 'grey') for v in (39.0, 39.5)]


# ---- her mainmast, the house it stands in, her main derrick ------------------------------------------------------------------------------------------------------------------
MW = [(4.2, -101.2), (6.1, -104.6), (6.0, -111.0), (4.2, -112.9), (1.6, -113.2), (2.4, -114.9), (3.9, -117.0), (4.0, -119.6), (2.6, -121.6), (1.0, -122.5)]


def mainmast(out):
    M = P('Mainmast'); out.append(M); M.crease = 28; y0, zm = SA, ZM
    for s in S_: shield(M, [(s*x, z) for x, z in MW], SA-.02, SA+1.45, every=1.1)
    shield(M, [(1.0, -122.5), (-1.0, -122.5)], SA-.02, SA+1.45, every=1.1); M.box(3.0, 1.9, 1.7, 0, SA+.95, -114.1, .05, 'grey'); [bundle(M, T(e, SA+1.88, -114.1) @ RY(pi/2) @ RX(-pi/2), 1.7, .34) for e in (-.95, 0, .95)]; M.ring(.34, .07, 4.02, SA+.8, -118.3, 'x', 24, 8, 'white')
    # the high boxes before it, notched between them for the derrick
    for s in S_:
        o = [(s*.95, -97.9), (s*3.0, -98.2), (s*3.4, -100.9), (s*4.2, -101.2)]; hh = lambda x, z: 13.0 if z > -101 else 10.85; M.wall(o[:3], lambda x, z: SA-.02, lambda x, z: 13.0, .1); M.tube(flat(o[:3], 13.0), .05, 6, 'grey'); M.wall(o[2:], lambda x, z: SA-.02, lambda x, z: 10.85, .1); M.wall([(s*.95, -97.9), (s*.95, -100.3)], lambda x, z: SA-.02, lambda x, z: 13.0, .1); deck_plate(M, side([(1.0, -98.0), (2.95, -98.25), (3.35, -100.8), (1.0, -100.8)][::-1], s), 11.9, .06, 'wood')
        [M.beam((s*x, SA, z), (s*x, 12.9, z), .1, .1, 'grey') for x, z in ((3.08, -98.9), (2.0, -98.05))]; M.push(T(s*1.9, 0, -98.0)); M.rungs(0, SA+.2, 12.9, .02, 'z+', .42, .33, .1); M.pop(); M.port(s*2.6, 12.3, -98.15, 'z+', .17)
    M.wall([(.95, -97.9), (-.95, -97.9)], lambda x, z: SA-.02, lambda x, z: 11.7, .1)
    lg = legs(M, zm, y0, MP-1.8, -105.2, 3.15, 'dark', .5, .4); w0, w1 = 21.1, 21.95; M.tube([(0, w0, zm), (0, w1, zm)], .515, 30, 'white'); [M.tube([lg(s, w0), lg(s, w1)], .415, 24, 'white') for s in S_]; M.tube([(0, MP-2.3, zm), (0, MP-.1, zm)], .5, 30, 'dark'); [M.box(.6, 1.7, .75, s*.34, MP-2.4, zm-.45, .08, 'dark') for s in S_]; ladder(M, lambda v: (0, zm), 18.5, MP-.5, .52, 1)
    # the dark casing between the legs, a light in each side; the guns' oval stage before, her lamps' tubs either hand abaft
    cs = lambda v: [(lg(1, v)[0]*.8, lg(1, v)[2]+.5), (-lg(1, v)[0]*.8, lg(1, v)[2]+.5), (-.95, zm+.3), (.95, zm+.3)]; body(M, [flat(cs(SA), SA), flat(cs(15.6), 15.6), flat(cs(17.6), 17.6)], 'dark'); [M.tube(flat(cs(v), v), .045, 5, 'dark', closed=True) for v in (15.2, 17.6)]
    v = 17.75; o = [(2.9*math.sin(t), zm+.35+1.55*math.cos(t)) for t in [2*pi*i/40 for i in range(40)]]; body(M, [flat([(x*.84, lerp(z, zm+.3, .18)) for x, z in o], v-.6), flat(o, v-.12), flat(o, v)], 'dark', top='wood'); M.wall(o+[o[0]], lambda x, z: v-.05, lambda x, z: v+1.0, .05, 'dark'); M.tube(flat(o, v+1.0), .045, 6, 'dark', closed=True)
    for s in S_: x, z, v = s*2.65, -104.9, 15.7; M.lathe([(.8, v-.5), (1.2, v-.22), (1.26, v-.12), (1.26, v), (0, v)], x, 0, z, 'y', 40, 'dark'); M.beam((x*.55, v-.35, z), (x, v-.35, z), .3, .3, 'dark'); M.lathe([(1.2, v+.01), (0, v+.01)], x, 0, z, 'y', 36, 'wood'); M.wall(ring2(1.27, 30, 0, 2*pi-.01, x, z), lambda a, b: v-.05, lambda a, b: v+.9, .04, 'dark'); M.ring(1.28, .035, x, v+.91, z, 'y', 36, 5, 'dark')
    for v in (20.3, 23.0, 24.8): M.beam((0, v, zm+.4), (0, v+.1, zm+1.15), .12, .2, 'dark'); M.lathe([(0, -.13), (.3, -.13), (.3, .13), (0, .13)], 0, v+.12, zm+1.35, 'x', 18, 'dark')
    # her masthead
    starfish_(M, MP-.5, zm-.6, (4.4, 3.4, 4.2, 3.2, 5.0, 3.2, 4.2, 3.4)); yard_on(M, 26.0, zm+.95, 6.4, .11); o = [(2.0, -104.9), (2.0, -99.5)]; slab(M, o, MP+.02, 'deck', .2); rails(M, both(o), MP+.02, closed=True, every=1.0); lantern_(M, MP+.02, -100.6); M.box(.7, 1.3, .9, .95, MP+.67, -104.3, .03, 'grey'); [M.rod((.95+e, MP+1.3, -104.3), (.95+e, MP+2.5, -104.3), .035, 6, 'grey') for e in (-.15, .15)]; M.rod((0, MP-.2, -104.7), (0, MP+2.7, -107.6), .06, 8, 'grey')
    zt = lambda v: lerp(-102.55, -102.85, (v-MP)/18); pole(M, (0, MP-.1, zt(MP)), (0, 45.4, zt(45.4)), table([(27, .3), (33, .26), (40.3, .17), (40.6, .1), (46, .06)])); ladder(M, lambda v: (0, zt(v)), MP+.5, 39.6, .25, -1); yard_on(M, 33.15, zt(33)+.3, 5.3, .1); yard_on(M, 36.3, zt(36)+.25, 1.9, .07); yard_on(M, 38.0, zt(38)+.25, 3.9, .08); basket(M, 0, 39.3, zt(39.3)); setyard(M, 41.9, zt(42), 2.75); setyard(M, 45.3, zt(45.3), 2.55); [M.rod((-.22, v, zt(v)), (.22, v, zt(v)), .03, 5, 'grey') for v in (40.9, 42.9, 43.6, 44.4)]
    M.beam((0, 33.0, zt(33)), (0, 33.0, zt(33)+2.1), .07, .07, 'grey'); M.lathe([(.16, 0), (.2, .2), (.1, .5), (0, .55)], 0, 33.0, zt(33)+2.1, 'y', 12, 'grey')
    # her main derrick, pointing forward over her boats
    a, b = Vector((0, 12.3, -99.4)), Vector((0, 14.9, -81.6)); u = (b-a).normalized(); L_ = (b-a).length; M.box(.8, .9, .8, 0, 12.1, -99.5, .06, 'grey'); M.tube([a, a+u*1.5, a+u*(L_-1.6), b], .27, 22, 'grey'); [M.tube([a+u*(L_*t-.1), a+u*(L_*t+.1)], .33, 20, 'grey') for t in (.1, .36, .64, .9, .965)]
    M.lathe([(0, -.2), (.42, -.2), (.42, .2), (0, .2)], 0, b.y+.15, b.z+.1, 'x', 20, 'grey'); [M.lathe([(0, -.1), (.2, -.1), (.2, .1), (0, .1)], 0, b.y+e, b.z+.5, 'x', 16, 'grey') for e in (.55, -.45)]; M.rod((0, b.y-.5, b.z+.5), (0, 13.0, b.z+.5), .02, 5, 'rail'); M.box(.28, .6, .22, 0, 12.7, b.z+.5, .05, 'dark'); [M.rod((0, v, zm+1.5), (0, b.y+.3+e, b.z), .014, 4, 'rail') for v, e in ((24.9, .2), (24.9, .1), (23.1, 0), (20.4, -.1))]


# ---- her after director ------------------------------------------------------------------------------------------------------------------------------------------
def after(out): B = P('After_Director'); out.append(B); B.crease = 28; director(B, 0, UH, -56.4, pi, .84, True, False, 1.0)


# ---- her boats: two launches with a dinghy in each, four motor boats under her derrick --------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B); D = SA
    def chocks(x, z, w, l): [(B.box(w*.9, .3, .3, x, D+.15, z+l*e, .03, 'wood'), [B.beam((x+s*w*.42, D+.05, z+l*e), (x+s*w*.5, D+1.0, z+l*e), .14, .16, 'wood') for s in S_]) for e in (-.3, .3)]
    for s in S_:
        pulling(B, s*3.35, D+.5, -76.7, 0, 12.6, 3.0, 1.45); chocks(s*3.35, -76.7, 2.9, 12.6); pulling(B, s*3.35, D+1.25, -75.6, 0, 7.2, 1.9, .8)
        motorboat(B, s*4.75, D+.55, -91.6, 0 if s > 0 else 0, 13.6, 3.3, 1.65); chocks(s*4.75, -91.6, 3.3, 13.6)
    for z in (-86.9, -95.0): picket(B, 0, D+.5, z, 0, 7.9, 2.3, 1.15); chocks(0, z, 2.2, 7.9)
