"""Steel Currents: Naval Battles. The cruiser Algérie, flagship of the Toulon squadron, as she
steamed in 1941: eight 203 mm in four twins, twelve 100 mm in six, two triple banks of 550 mm
tubes under her gallery, four twin 37 mm and four quadruple 13.2 mm, one funnel under its hood
and the tower that no French cruiser before her had.

Where things stand along her and how high is off the US Navy's recognition plate of her (ONI
203, October 1942: her side and her deck from above), her published sizes, and what the French
Navy's own description of her says of each level of the tower, the lamps on their platform, the
funnel, the boats. Their shapes are drawn for the game with her photographs of 1935 and 1941 to
look at. Metres: x to port, z ahead of her middle, y over her waterline. The girder of her
catapult and her big searchlights are the game's own (seaplaneFits.js, shared/lampSeats.js)."""
from marine import *
from hullform import FT
from algerie_lines import L, STATIONS, STERN, F0, T0
from parts import anchor, bilge_keel, rudder
import marine as mn
import random
from usn_battleship import side, dress, light_shield
from decks import *

P.port_seg = 14; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
CAM = .02
K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT                                       # a place along her as a frame, a height as feet over her keel
SP, P1, P2, P3, PL, SL, TP, DR = 8.2, 11.9, 14.5, 16.75, 20.4, 24.4, 27.7, 30.2          # her spar deck; the intermediate and navigating bridges, the roof over them; the round platform, the searchlights', the rangefinders', the director's path
PG, SD, SH = 10.75, 17.0, 19.1                                                    # the light guns' platform aft; the after searchlights' deck, the house on it


KINDS = mn.KINDS
TT = [(51.7, 6.42), (42.0, 9.36), (-36.0, 9.36), (-45.8, 6.36)]
SEATS = [('t203f' if i in (0, 3) else 't203fr', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
HX, HZ = 8.05, (25.5, -5.05, -11.8)                                              # her 100 mm: off her middle, along her
TX, TZ = 8.12, .35                                                               # her tubes
A37 = [(5.05, 35.3, SP, .5), (3.75, -19.6, PG, 1.7)]; A13 = [(4.75, 20.7, P1, 1.57), (3.9, -24.3, PG, 1.9)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(HZ): SEATS.append(('s100f', f'Hundred_{s}{i+1}', sg*HX, SP+.03, z, 0))
    SEATS.append(('tt3f', f'Tubes_{s}', sg*TX, MD(TX, TZ)+.02, TZ, 0))
    for i, (x, z, v, a) in enumerate(A37): SEATS.append(('aa37f', f'Twin37_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, (x, z, v, a) in enumerate(A13): SEATS.append(('aa13q', f'Quad13_{s}{i+1}', sg*x, v+.03, z, sg*a))

SHEET = {'main': ['t203f', 't203fr'], 'sec': ['s100f'], 'aa': [
    ('aa37f', '37mm Mle 1933 twin', 37, .35, 3000, 'aa37', (-.26, 1.4), ['Her four twin 37 mm: abreast her No.2 turret, and on the platform before her after mast.']),
    ('aa13q', '13.2mm Hotchkiss quad', 13.2, .12, 1500, 'aa20q', (-.17, 1.5), ['Four quadruple 13.2 mm Hotchkiss: on the wings of her bridge and on that platform.'])]}
FIT = dict(seed=34, dense=1.35, bridges=('Bridge', 'Navigating_Bridge', 'Tower', 'Tower_Top'))
VIEWS = {'bow': ((-62, 24, 138), (0, 7, 22), 32), 'quarter': ((62, 25, -140), (0, 6, -22), 32), 'port': ((245, 14, 0), (0, 10, 0), 44), 'stbd': ((-245, 14, 0), (0, 10, 0), 44), 'top': ((0, 256, 0), (0, 0, .01), 43),
         'bridge': ((-30, 24, 66), (0, 18, 28), 38), 'bridgeaft': ((30, 29, -2), (0, 18, 26), 40), 'fcsl': ((22, 18, 104), (0, 6, 66), 42), 'waist': ((-40, 17, -6), (0, 9, 6), 48), 'waist2': ((42, 20, 26), (0, 10, 2), 46),
         'after': ((-30, 24, -52), (0, 11, -20), 44), 'quarterdeck': ((28, 22, -98), (0, 6, -62), 44), 'stern': ((-24, 12, -118), (0, 3, -86), 38), 'under': ((-38, -14, -112), (0, -4, -70), 34), 'towertop': ((-14, 34, 48), (0, 28, 28), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'deck' if -19 < z < 33 else 'wood'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); core(out); galleries(out); lower_bridge(out); nav_bridge(out); tower(out); tower_top(out)
    funnel(out); waist(out); lamp_tower(out); after(out); masts(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203f': 30, 't203fr': 30, 's100f': 28})


def lit(p, a, b, v, step, r=.16, sg=(1, -1), off=.5, skip=()):
    """Scuttles spaced `step` along a wall from a to b."""
    n = max(1, round(math.dist(a, b)/step)); ports(p, a, b, v, [(i+off)/n for i in range(n) if i not in skip], r, sg)


def knees(p, pts, inner, y, drop, th=.05, sg=(1, -1)):
    """Brackets under a platform's edge: from a wall at `inner` out to each (x, z)."""
    for x, z in pts:
        for s in sg: bracket(p, (s*inner, z), (s*x, z), y, drop, th)


# ---- below her waterline ---------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(4.75, -44.5, -4.0, 6.2, -62.2, -4.05, ((-60.8, 3.5, 6.35), (-53.4, 4.2, 5.6)), 5.4), q(2.75, -58.5, -4.25, 3.0, -74.6, -4.15, ((-73.2, 1.0, 3.9),), 7.6)])
    rudder(K, [(-5.72, -78.4), (-4.0, -78.0), (-3.2, -77.9), (-1.6, -78.0)], [(-5.72, -83.6), (-3.4, -84.3), (-1.2, -84.4)], .6); K.lathe([(.4, -2.4), (.4, -1.0)], 0, 0, -80.0, 'y', 20, 'hull')
    bilge_keel(K, L, -28, 26, y=lambda z: -4.55+.5*((z-2)/30)**2, d=.75)


# ---- on her side ----------------------------------------------------------------------------------------
def scuttle(F, sg, z, v, r=.15):
    x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()


def strake(F, sg, z0, z1, v, r=.05, n=60, out=.0, mat='grey'): F.tube([(sg*(L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], r, 6, mat)


def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (3.4, 4.4, 5.4, 6.4, 7.6, 9.2, 11, 12.6, 14.0)]], .07, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), L.sheer(z)+.014, z) for z in [lerp(-91.2, 92.6, i/120) for i in range(121)]], .055, 6, 'grey')                              # her waterway bar
        strake(F, sg, -43, 57, 4.28, .06); strake(F, sg, -88, -43.6, lambda z: L.sheer(z)-1.95, .03); strake(F, sg, 57.6, 79.4, lambda z: L.sheer(z)-2.15, .03); strake(F, sg, -78, -40, 2.55, .028)              # the ledge at the head of her belt, the laps of her strakes
        for e in (-43, 57): F.tube([(sg*(L.half(e, v)+.0), v, e) for v in [lerp(.1, 4.28, i/8) for i in range(9)]], .05, 6, 'grey')
        # her scuttles: a row under her deck from end to end, another lower down aft and forward
        for i in range(40):
            z = -87.5+2.15*i
            if z < -2: scuttle(F, sg, z+(.35 if i % 5 == 2 else 0), L.sheer(z)-1.45)
        for i in range(42):
            z = 1.2+2.05*i
            if z < 80 and i % 9 != 7: scuttle(F, sg, z, L.sheer(z)-1.45)
        for i in range(22):
            z = -85+2.0*i
            if i % 7 != 5: scuttle(F, sg, z, 2.0+.25*max(0, (-z-60)/28), .14)
        for z in (62.0, 64.4, 67.0, 69.2, 72.0): scuttle(F, sg, z, 2.2, .14)
        for z in (76.0, 48.4, 8.6, -20.4, -56.0):                                        # rungs up her side
            v = 1.5; h1 = L.sheer(z)-.35
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for z in (70, 58.4, 45, 33.4, 18.2, -15.2, -26.4, -38, -49, -62, -73): F.tube([(sg*(L.half(z, L.sheer(z)-.7)-.05), L.sheer(z)-.7, z), (sg*(L.half(z, L.sheer(z)-.7)+.1), L.sheer(z)-.76, z), (sg*(L.half(z, 3.2)+.09), 3.2, z)], .05, 6, 'grey')
        # the guards over her screws, standing off her quarter
        v, zc, R = 1.25, -62.4, 3.6; o = lambda a: (sg*(L.half(zc+R*math.cos(a), v)+1.75*math.sin(a)**.8), v, zc+R*math.cos(a)); A_ = [lerp(.02, pi-.02, i/18) for i in range(19)]; F.tube([o(a) for a in A_], .09, 8, 'grey'); F.tube([(o(a)[0]*1.0-sg*.36*math.sin(a), v, zc+(R-.36)*math.cos(a)) for a in A_], .045, 6, 'grey')
        for a in (.42, .86, 1.32, 1.82, 2.28, 2.72): x, _, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v+.0)-.04), v, lerp(z, zc, .22)), .055, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+1.35)-.04), v+1.35, lerp(z, zc, .22)), .045, 6, 'grey')
        # her boat boom along her side, her accommodation ladder triced up on her quarter
        v = lambda z: L.sheer(z)-.62; q_ = [(sg*(L.half(z, v(z))+.22), v(z), z) for z in [lerp(32.4, 44.4, i/6) for i in range(7)]]; F.tube(q_, .13, 10, 'wood'); [F.cube(.42, .1, .14, q_[k][0]-sg*.13, q_[k][1]-.16, q_[k][2], 'grey') for k in (0, 3, 6)]
        z0, z1 = -50.2, -45.2; x, w = sg*(ME(-47.7)+.5), L.sheer(-47.7)-.5; F.stairs((x, w-.05, z0), (x, w+.02, z1), .82); [F.beam((sg*(ME(e)-.3), w-.2, e), (x+sg*.44, w-.16, e), .09, .11, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]; F.box(1.0, .08, 1.3, sg*(ME(-44.5)+.45), L.sheer(-44.5), -44.4, .02, 'grey')


def one_anchor(F, sg, z, v, size=1.0):
    """A stockless bower hove up in its pipe."""
    x = L.half(z, v); a = math.atan2(L.half(z-.5, v)-L.half(z+.5, v), 1); b = math.atan2(L.half(z, v+.4)-L.half(z, v-.4), .8)
    with F.at(T(sg*x, v, z) @ RY(sg*(pi/2-a)) @ RX(b) @ Matrix.Scale(size, 4)):
        F.lathe([(.62, -.25), (.68, .02), (.6, .15), (.42, .1), (.38, -.25)], 0, .55, 0, 'z', 22, 'grey'); F.lathe([(.4, .06), (0, .05)], 0, .55, 0, 'z', 16, 'black'); F.beam((0, .6, .16), (0, -1.05, .3), .26, .24, 'dark'); F.side([(.1, -1.35), (.62, -1.3), (.62, -.95), (.1, -.85)], 1.35, 0, mat='dark')
        for q in (-1, 1): F.plate([(-.24, 0), (.24, 0), (.2, .8), (0, 1.25), (-.2, .8)], .12, m=T(q*.52, -1.15, .42) @ RZ(-q*.14) @ RX(.16), c=.01, mat='dark')


# ---- her forecastle ---------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); one_anchor(F, 1, 81.6, 5.35); one_anchor(F, -1, 81.6, 5.35); one_anchor(F, -1, 86.3, 5.75)
    for sg, zh, xh in ((1, 80.2, 2.6), (-1, 80.2, 2.6), (-1, 85.4, 1.5)):
        # a chain: out of its hawse, along the deck over its stoppers to the capstan
        zc, xc = (70.0, sg*1.35) if zh < 82 else (74.0, 0); n = 22; f = lambda t: (lerp(sg*xh, xc, t), lerp(zh, zc+1.0, t)); F.cable([(f(i/n)[0], MD(f(i/n)[0], f(i/n)[1])+.11, f(i/n)[1]) for i in range(n+1)]+[(xc, MD(0, zc)+.46, zc+.55)], .072)
        F.lathe([(.5, 0), (.5, .15), (.35, .26), (.23, .26), (.23, .02), (0, .02)], sg*xh, MD(xh, zh+.1), zh+.1, 'y', 22, 'grey')
        for t in (.2, .42, .66): x, z = f(t); F.box(.42, .3, .9, x, MD(x, z)+.17, z, .04, 'grey'); F.beam((x, MD(x, z)+.28, z), (x, MD(x, z)+.58, z-.36), .075, .075, 'dark')
        F.box(1.3, .05, (zh-zc)*.8, (sg*xh+xc)/2, MD(1, (zh+zc)/2)+.012, (zh+zc)/2-.4, .02, 'dark', RY(math.atan2(sg*xh-xc, zh-zc)))
    for x, z in ((1.35, 70.0), (-1.35, 70.0), (0, 74.0)):
        v = MD(x, z); F.lathe([(.86, -.03), (.86, .07), (.7, .12), (.58, .22), (.42, .34), (.38, .68), (.44, .92), (.62, 1.04), (.62, 1.16), (.5, 1.26), (0, 1.28)], x, v, z, 'y', 32, 'grey')
        for i in range(8): a = 2*pi*i/8; F.beam((x+.41*math.cos(a), v+.3, z+.41*math.sin(a)), (x+.46*math.cos(a), v+.9, z+.46*math.sin(a)), .07, .07, 'grey')
        F.lathe([(.12, 0), (.09, .76), (0, .78)], x+.9, MD(x, z-1.5), z-1.5, 'y', 12, 'grey'); F.handwheel(.26, x+.9, MD(x, z-1.5)+.86, z-1.5, ax='y', mat='dark', knob=False)
    # her breakwater: a V ahead of No.1's guns, its knees behind it
    q = [(8.05, 55.6), (4.6, 59.6), (1.5, 62.2)]; q = q+[(0, 62.7)]+[(-a, b) for a, b in q[::-1]]; F.wall(q, lambda a, b: MD(a, b)-.05, lambda a, b: MD(a, b)+.85, .05); F.tube([(a, MD(a, b)+.85, b) for a, b in q], .045, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.17, .5, .83):
            if math.dist((a, b), (c, d)) > 2 or t == .5: x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, MD(x, z), z-.04)); F.side([(0, 0), (0, .8), (-.1, .8), (-.7, .05), (-.7, 0)], .04, 0, mat='grey'); F.pop()
    for sg in (1, -1):
        paravane_ = us.paravane; paravane_(F, sg*4.4, MD(4.4, 64.6)+.5, 64.4, pi)
        for z, w, r, hh in ((77.0, 4.1, .3, .9), (66.8, 3.4, .38, 1.05), (57.6, 2.4, .36, .95), (47.6, 5.4, .42, 1.1), (36.6, 7.6, .36, 1.0), (60.4, 6.0, .3, .85)): mushroom(F, sg*w, MD(w, z), z, r, hh)
        cowl(F, sg*3.2, MD(3.2, 68.6), 68.6, 0, .26, 1.35); cowl(F, sg*6.6, MD(6.6, 50.4), 50.4, 0, .28, 1.4)
        hatch(F, sg*3.0, MD(3, 60.0), 59.4, .95, 1.4); hosereel(F, sg*4.6, MD(4.6, 66.8), 67.2, sg*.3, .38, .6); hatch(F, sg*7.2, MD(7.2, 44.4), 44.4, .85, 1.2)
        F.box(1.0, .7, .55, sg*6.9, MD(6.9, 40.4)+.35, 40.4, .04, 'grey', RY(pi/2)); valve(F, sg*5.4, MD(5.4, 54.0)+.7, 54.0, 0, .13, .1, .65)
        F.lathe([(.2, 0), (.2, .1), (.12, .22), (.11, 1.2), (.3, 1.24), (.3, 1.3), (0, 1.32)], sg*5.6, MD(5.6, 69.4), 69.4, 'y', 14, 'grey')
    for z, w, l in ((66.2, .95, 1.4), (88.2, .7, .8)): hatch(F, 0, MD(0, z), z, w, l)
    # the skylight and the T-headed fairlead that stands by it
    z = 64.2; v = MD(0, z); F.lathe([(.3, 0), (.3, .06), (.14, .14), (.12, 1.05), (0, 1.06)], 0, v, z+.0, 'y', 16, 'grey'); F.tube([(0, v+1.05, z-1.0), (0, v+1.05, z+1.0)], .09, 10, 'grey'); [F.lathe([(.16, -.12), (.09, -.08), (.09, .08), (.16, .12)], 0, v+1.05, z+e, 'z', 14, 'dark') for e in (-.95, .95)]
    K_.lines(F, fr(92.4), fr(86.0), 1.5); K_.lines(F, fr(85.6), fr(33.6), 1.7)
    K_.gear(F, tuple(fr(z) for z in (90.6, 83.6, 74.0, 62.6, 45.6)), tuple(fr(z) for z in (76.4, 58.6, 38.6)), (), nets=(), rafts=())
    F.lathe([(.3, -.24), (.36, -.2), (.36, .2), (.3, .24), (.2, .2), (.2, -.2), (.3, -.24)], 0, MD(0, 92.1)+.32, 92.2, 'x', 22, 'dark'); [F.box(.09, .7, .8, q_*.32, MD(0, 92)+.3, 92.1, .03, 'grey') for q_ in (-1, 1)]
    b = MD(0, 91.0); F.tube([(0, b, 91.0), (0, b+5.4, 91.35)], .05, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, b+5.4, 91.35, 'y', 10, 'grey'); [F.rod((q_*.6, b, 90.2), (0, b+2.2, 91.1), .025, 5, 'grey') for q_ in (-1, 1)]
    K_.barbette(F, fr(TT[0][0]), TT[0][1], 2.9)
    for a in (2.4, -2.4): F.push(T(0, 0, 51.7) @ RY(a)); F.pop()


# ---- the deckhouse from No.3 turret to No.2, and the spar deck over it --------------------------------------------------------------
E0 = 9.96                                                                            # her side abreast her galleries
CORE = [(3.1, -38.9), (4.9, -33.6), (6.2, -29.4), (6.2, -3.9), (4.0, -3.9), (4.0, 4.9), (6.2, 4.9), (6.2, 36.2), (3.1, 40.6)]
SPAR = [(3.35, -39.2), (5.2, -33.8), (6.5, -29.5), (6.5, -18.4), (7.0, -17.4), (E0, -16.2), (E0, 7.0), (6.5, 7.0), (6.5, 19.0), (E0, 19.0), (E0-.02, 29.2), (7.9, 33.0), (6.5, 33.5), (6.5, 36.4), (3.35, 40.9)]


def core(out):
    A = P('Deckhouse'); out.append(A); o = mirror(CORE); A.prism(o, lambda x, z: MD(x, z)-.06, SP-.05, 'grey', top=False, bottom=False); A.tube([(x*1.002, MD(x, z)+.04, z) for x, z in o], .05, 5, 'grey', closed=True); deck_plate(A, mirror(SPAR), SP, .09)
    s0 = MD(6, 0)+.15; v = SP-1.05
    doors(A, CORE[1], CORE[2], s0, (.5,), .7, 1.6); doors(A, CORE[2], CORE[3], s0, (.16, .42, .62, .9), .7, 1.6); doors(A, CORE[6], CORE[7], s0, (.08, .3, .47, .66, .9), .7, 1.6); doors(A, CORE[4], CORE[5], s0, (.12,), .7, 1.6)
    lit(A, CORE[0], CORE[1], v, 1.8); lit(A, CORE[2], CORE[3], v, 2.1, skip=(2, 5, 7, 11)); lit(A, CORE[4], CORE[5], v, 1.9, skip=(0,)); lit(A, CORE[6], CORE[7], v, 2.1, skip=(1, 4, 7, 10, 13)); lit(A, CORE[7], CORE[8], v, 1.7)
    K_.barbette(A, fr(TT[1][0]), TT[1][1], 2.9); K_.barbette(A, fr(TT[2][0]), TT[2][1], 2.9)
    e = [(6.36, -29.4), (5.06, -33.7), (3.3, -38.9)][::-1]; lines_on(A, e, SP, every=1.4); lines_on(A, side(e, -1), SP, every=1.4)
    for sg in (1, -1):
        lines_on(A, side([(6.36, -29.2), (6.36, -18.6), (7.0, -17.5), (E0-.14, -16.3), (E0-.14, -14.4)], sg), SP, every=1.6); lines_on(A, side([(E0-.14, -9.2), (E0-.14, -7.6)], sg), SP, every=1.4); lines_on(A, side([(E0-.14, -2.4), (E0-.14, 6.86)]+([(6.36, 6.86)] if sg < 0 else []), sg), SP, every=1.7); lines_on(A, side(([(6.36, 6.86)] if sg < 0 else [(6.36, 7.1)])+[(6.36, 18.86), (E0-.14, 18.86), (E0-.14, 22.8)], sg), SP, every=1.7)
        q = [(E0-.02, 28.0), (E0-.04, 29.2), (7.9, 33.0), (6.5, 33.5), (6.5, 36.4), (4.2, 39.6)]; shield(A, side(q, sg), SP-.08, SP+1.1, every=1.3)
        for z in (-31.0, -27.0, -22.8): bracket(A, (sg*6.18, z), (sg*6.46, z), SP-.1, .25)
        A.stairs((sg*7.1, MD(7, -21.6), -21.6), (sg*7.1, SP, -18.6), .7); A.stairs((sg*7.4, MD(7.4, 39.4), 39.4), (sg*7.4, SP, 36.0), .7); A.prism(side([(6.4, 36.2), (7.9, 36.2), (7.9, 34.4), (6.4, 33.6)], sg) if False else side([(6.4, 33.6), (7.9, 33.1), (7.9, 36.1), (6.4, 36.1)][::1], sg), SP-.1, SP-.012, 'grey')


def galleries(out):
    """Her side along her waist: the 100 mm stand on the gallery's roof, the tubes and the floats under it."""
    G = P('Galleries'); out.append(G)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; md = lambda x, z: MD(x, z)-.04
        # the bay abaft the boats: a solid piece of side with its door and scuttles
        for a, b, nm in ((5.1, 7.0, 0), (29.3, 32.9, 1)):
            q = [(6.1, a), (E0-.04, a), (E0-.04, b), (6.1, b)] if not nm else [(6.1, 28.9), (E0-.06, 28.9), (E0-.1, 29.6), (7.86, 32.9), (6.1, 33.3)]; o = side(q, sg) if sg > 0 else [(-x, z) for x, z in q[::-1]]; G.prism(o, md, SP-.085, 'grey', top=False, bottom=False); G.tube([(x, MD(x, z)+.03, z) for x, z in o], .04, 5, 'grey', closed=True)
        ports(G, (E0-.04, 5.1), (E0-.04, 7.0), SP-1.05, (.5,), .15, (sg,)); doors(G, (6.1, 5.1), (E0-.04, 5.1), MD(8, 5)+.14, (), sides=(sg,))
        G.push(T(sg*8.2, MD(8.2, 28.9)+.14, 28.9) @ RY(pi)); G.door(0, 0, 0, 'z+', .7, 1.6); G.pop(); G.push(T(sg*8.0, MD(8, 7)+.14, 7.0)); G.door(0, 0, 0, 'z+', .7, 1.6); G.pop()
        a, b = (E0-.1, 29.6), (7.86, 32.9); intake(G, a, b, SP-.95, SP-.35, 3, 1, (sg,)); ports(G, a, b, SP-1.35, (.2, .5, .8), .15, (sg,))
        # the posts along the open lengths, their knees, the beams under the roof
        for z in (-15.9, -13.4, -10.9, -8.4, -5.9, 19.2, 21.6, 24.0, 26.4):
            x = E0-.16; G.beam((sg*x, md(x, z), z), (sg*x, SP-.09, z), .12, .12, 'grey'); G.push(T(sg*x, 0, z)); [G.side([(e*.06, SP-.1), (e*.5, SP-.1), (e*.06, SP-.55)], .03, 0, mat='grey') for e in (-1, 1)]; G.pop(); G.beam((sg*6.2, SP-.18, z), (sg*x, SP-.16, z), .08, .16, 'grey')
        for z in (-3.7, -1.2, 1.2, 3.6): G.beam((sg*4.1, SP-.18, z), (sg*(E0-.1), SP-.16, z), .08, .16, 'grey')
        G.beam((sg*(E0-.06), SP-.17, -16.2), (sg*(E0-.06), SP-.17, 7.0), .08, .2, 'grey'); G.beam((sg*(E0-.06), SP-.17, 19.0), (sg*(E0-.06), SP-.17, 29.2), .08, .2, 'grey')
        lines_on(G, side([(ME(z)-.12, z) for z in (-29, -22, -16.2, -10.2, -3.6)], sg), lambda x, z: MD(x, z)-.01, every=2.1); lines_on(G, side([(ME(z)-.12, z) for z in (17.4, 23, 28.6)], sg), lambda x, z: MD(x, z)-.01, every=2.1); lines_on(G, side([(ME(z)-.12, z) for z in (7.2, 9.4)], sg), lambda x, z: MD(x, z)-.01, every=2.1)
        # the 100 mm's seats on the roof, their ready lockers, the voice pipes and a lamp by each
        for z in HZ:
            G.lathe([(1.42, -.01), (1.42, .03), (1.3, .05), (0, .05)], sg*HX, SP, z, 'y', 44, 'grey') if False else G.lathe([(1.5, -.06), (1.5, .02), (1.24, .025)], sg*HX, SP, z, 'y', 44, 'grey')
        for z in (-8.6, -15.4, 21.2): ready_box(G, sg*(6.9 if z < 0 else 7.0), SP, z, 1.2, .95, .55, sg*pi/2)
        for z in (-1.6, 1.2): ready_box(G, sg*9.2, SP, z, 1.2, .8, .5, sg*pi/2)
        # under it: floats stacked on their racks, lockers against the wall, a hose, the reload torpedo along the deckhouse
        for z in (-14.6, -11.9): [us.raft_flat(G, sg*8.5, MD(8.5, z)+.3+.42*k, z, 1.5, 2.2, .19) for k in range(3)]; [G.beam((sg*(8.5+e), MD(8.5, z), z+f_), (sg*(8.5+e), MD(8.5, z)+1.6, z+f_), .06, .06, 'grey') for e in (-.85, .85) for f_ in (-.8, .8)]
        for z in (22.8, 25.4): [us.raft_flat(G, sg*8.6, MD(8.6, z)+.3+.42*k, z, 1.5, 2.2, .19) for k in range(3)]; [G.beam((sg*(8.6+e), MD(8.6, z), z+f_), (sg*(8.6+e), MD(8.6, z)+1.6, z+f_), .06, .06, 'grey') for e in (-.85, .85) for f_ in (-.8, .8)]
        G.locker(sg*6.55, MD(6.6, -8.0)+.02, -7.6, 1.6, 1.5, .5, sg*pi/2, 'grey'); G.locker(sg*6.55, MD(6.6, 20.6)+.02, 20.7, 1.6, 1.5, .5, sg*pi/2, 'grey'); hosereel(G, sg*7.0, MD(7, -18.2), -17.2, sg*pi/2, .4, .65)
        G.lathe([(0, -3.6), (.12, -3.5), (.2, -3.1), (.275, -2.5), (.275, 2.9), (.24, 3.3), (.14, 3.55), (0, 3.62)], sg*6.62, MD(6.6, -13)+1.5, -13.1, 'z', 18, 'grey'); [bracket(G, (sg*6.2, z), (sg*6.98, z), MD(6.6, -13)+1.24, .5, .07) for z in (-15.3, -13.1, -10.9)]
        x = sg*TX; G.lathe([(1.35, -.08), (1.35, .012), (1.2, .02), (0, .02)], x, MD(TX, TZ), TZ, 'y', 44, 'grey')


# ---- her bridge ---------------------------------------------------------------------------------------------------
B0 = [(3.4, 23.4), (3.8, 24.2), (3.8, 31.6), (3.0, 34.4), (1.3, 35.7)]
D1 = [(3.2, 22.7), (5.35, 22.9), (5.35, 33.2), (2.7, 36.3)]
H1 = [(3.2, 23.6), (3.7, 24.2), (3.7, 29.6), (5.27, 29.7), (5.27, 33.17), (2.66, 36.22)]
D2 = [(3.2, 23.2), (5.35, 23.6), (5.35, 33.2), (2.7, 36.3)]
H2 = [(4.9, 30.6), (5.0, 33.05), (2.5, 35.96)]
D3 = [(5.15, 30.3), (5.2, 33.15), (2.62, 36.2)]


def lower_bridge(out):
    """Her intermediate bridge on its posts over her spar deck, the light guns' tubs at its after corners."""
    B = P('Bridge'); out.append(B); q = B0; house(B, mirror(q), SP, P1-.08, lip=.03); doors(B, q[1], q[2], SP+.15, (.12, .5, .86), .7, 1.65); lit(B, q[1], q[2], SP+1.75, 1.8, skip=(0, 2, 3)); lit(B, q[2], q[3], SP+1.75, 1.5); lit(B, q[3], q[4], SP+1.75, 1.0); lit(B, q[1], q[2], SP+2.95, 1.25)
    deck_plate(B, mirror(D1), P1, .1); f = [(5.35, 22.9), (5.35, 33.2), (2.7, 36.3)]; full = [(5.35, 29.7)]+f[1:]; full = full+[(-x, z) for x, z in reversed(full)]
    shield(B, full, P1-.1, P1+1.3, every=1.1); h = [(x, z) for x, z in H1]; o = mirror(H1)
    # shut in forward: the wall runs up from the shield to the deck over it, windows all round its head
    B.prism(o, P1, P2-.09, 'grey', top=False, bottom=False); w = H1[3:]; windows(B, w+[(-x, z) for x, z in reversed(w)], P1+1.92, .8, .64, .62); doors(B, H1[1], H1[2], P1+.15, (.2, .72), .7, 1.65); lit(B, H1[1], H1[2], P1+1.6, 1.3, skip=(1, 3)); lit(B, H1[0], H1[1], P1+1.6, 1)
    B.push(T(4.5, P1+.15, 29.64) @ RY(pi)); B.door(0, 0, 0, 'z+', .7, 1.65); B.pop(); B.push(T(-4.5, P1+.15, 29.64) @ RY(pi)); B.door(0, 0, 0, 'z+', .7, 1.65); B.pop()
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for z in (23.5, 26.2, 28.9, 31.6): B.beam((sg*5.2, SP, z), (sg*5.2, P1-.1, z), .12, .12, 'grey'); [B.side([(z+e*.06, P1-.11), (z+e*.55, P1-.11), (z+e*.06, P1-.65)], .03, sg*5.2, mat='grey') for e in (-1, 1)]; B.beam((sg*3.7, P1-.19, z), (sg*5.3, P1-.17, z), .07, .16, 'grey')
        B.beam((sg*2.7, SP, 36.0), (sg*2.7, P1-.1, 36.0), .12, .12, 'grey')
        # the tub of the quadruple 13.2, corbelled off the bridge's after corner
        x, z = sg*A13[0][0], A13[0][1]; R = 1.55; B.lathe([(.5, -1.9), (.62, -1.75), (R-.04, -.24), (R-.04, 0), (0, 0)], x, P1, z, 'y', 36, 'grey'); B.lathe([(R-.06, .004), (0, .004)], x, P1, z, 'y', 32, 'deck'); a0 = .72; pillar(B, x, SP, P1-1.85, z, .2); [B.side([(z+e*.18, SP), (z+e*.7, SP), (z+e*.18, SP+.6)], .04, x, mat='grey') for e in (-1, 1)]; shield(B, ring_of(x, z, R, pi+(a0 if sg > 0 else a0), pi+2*pi-a0, 30), P1-.1, P1+1.12, every=1.1); lockers(B, x, P1, z, R, 4, .5, 2*pi-.5-pi*.5 if sg > 0 else 2*pi-.9, .5, .5)
        B.prism(side([(4.0, 21.9), (5.3, 21.9), (5.35, 22.95), (3.25, 22.95)], sg) if sg > 0 else [(-3.25, 22.95), (-5.35, 22.95), (-5.3, 21.9), (-4.0, 21.9)], P1-.1, P1-.012, 'grey'); lines_on(B, side([(3.3, 22.8), (3.3, 22.0)], sg), P1, every=1.2)
        shield(B, side([(5.35, 22.95), (5.35, 29.7)], sg), P1-.1, P1+1.3, every=1.2)
        B.stairs((sg*4.55, SP, 24.0), (sg*4.55, P1, 27.4), .72); B.prism(side([(4.1, 27.1), (5.0, 27.1), (5.0, 27.6), (4.1, 27.6)], sg), P1-.13, P1-.11, 'grey')
        ready_box(B, sg*4.85, P1, 24.4, 1.0, .8, .45, sg*pi/2); flagbag(B, sg*4.2, P1, 23.3, 1.4); us_ = light36_(B, sg*4.7, P1, 28.4, sg*pi/2); lookout(B, sg*4.7, P1, 26.2, sg*pi/2)
        for z in (24.6, 26.6): valve(B, sg*3.7, P1+1.0, z+.9, sg*pi/2, .12, .7, .8)
    for a in (-.4, .4): B.push(T(a*2.2, SP+.15, 35.72)); B.door(0, 0, 0, 'z+', .7, 1.65) if a > 0 else B.box(.9, .7, .1, 0, 1.2, .04, .03, 'grey'); B.pop()


def light36_(p, x, y, z, yaw):
    """A signalling lamp of forty centimetres on its pillar: the shutter's slats, its lever."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.22, 0), (.22, .05), (.09, .12), (.08, .86), (.12, .9), (0, .92)], ax='y', seg=14, mat='grey'); p.tube([(-.27, 1.25, 0), (-.25, .98, 0), (0, .92, 0), (.25, .98, 0), (.27, 1.25, 0)], .025, 6, 'grey'); p.lathe([(0, -.3), (.13, -.27), (.21, -.14), (.23, .02), (.23, .2), (.245, .21), (.245, .25), (.2, .25)], 0, 1.27, 0, 'z', 20, 'grey'); p.lathe([(.2, .22), (0, .22)], 0, 1.27, 0, 'z', 16, 'glass'); [p.cube(.4*math.cos(math.asin(k/3.6)), .02, .05, 0, 1.27+.055*k, .25, 'dark') for k in range(-3, 4)]; p.rod((.24, 1.3, .1), (.34, 1.12, -.06), .012, 4, 'dark')


def nav_bridge(out):
    """Her navigating bridge: open along its sides under rails and screens, its wheelhouse across her fore end; the roof over it."""
    B = P('Navigating_Bridge'); out.append(B); deck_plate(B, mirror(D2), P2, .1); f = D2[1:]; full = f+[(-x, z) for x, z in reversed(f)]; shield(B, full, P2-.1, P2+1.3, every=1.1); windscreen(B, [(5.36, 24.2), (5.36, 30.4)], P2+1.3); windscreen(B, [(-5.36, 30.4), (-5.36, 24.2)], P2+1.3)
    w = H2; o = mirror(w); B.prism(o, P2, P3-.09, 'grey', top=False, bottom=False); windows(B, w+[(-x, z) for x, z in reversed(w)], P2+1.62, .82, .66, .6, .2); doors(B, (0.001, 30.6), w[0], P2+.15, (.72,), .7, 1.62) if False else None
    for sg in (1, -1): B.push(T(sg*3.9, P2+.15, 30.58) @ RY(pi)); B.door(0, 0, 0, 'z+', .7, 1.62); B.pop(); B.push(T(sg*2.9, P2+1.6, 30.58) @ RY(pi)); B.port(0, 0, 0, 'z+', .16); B.pop()
    deck_plate(B, mirror(D3), P3, .1); r = D3[1:]; r = [D3[0]]+r; lines_on(B, [(x*.98, z-.06) for x, z in r+[(-x, z) for x, z in reversed(r)]], P3, every=1.3); lines_on(B, [(-5.0, 30.4), (-3.1, 30.4)], P3, every=1.2); lines_on(B, [(3.1, 30.4), (5.0, 30.4)], P3, every=1.2)
    # on the roof: the lookout's sighting post forward, the big glasses, a compass, the speaking tubes
    z = 33.0; B.lathe([(1.05, 0), (1.05, .08), (.86, .16), (.82, .7), (.92, .76), (.92, 1.62), (1.0, 1.66), (1.0, 1.78), (.6, 1.92), (0, 1.96)], 0, P3, z, 'y', 32, 'grey'); [(B.push(T(0, P3+1.2, z) @ RY(a)), B.cube(.4, .22, .03, 0, 0, .915, 'glass'), B.cube(.48, .035, .14, 0, .15, .95, 'grey'), B.pop()) for a in (-1.2, -.6, 0, .6, 1.2)]
    B.lathe([(.13, -.95), (.16, -.9), (.16, -.6), (.12, -.55), (.12, .55), (.16, .6), (.16, .9), (.13, .95)], 0, P3+2.12, z, 'x', 14, 'grey')
    for sg in (1, -1):
        target_post(B, sg*3.3, P3, 33.4, sg*.7); pelorus(B, sg*3.6, P3, 31.6); voicepipes(B, sg*1.9, P3, 34.7, 0, 3, 1.1); lookout(B, sg*4.4, P3, 32.2, sg*1.3)
        lookout(B, sg*4.6, P2, 25.4, sg*pi/2); target_post(B, sg*4.7, P2, 27.4, sg*pi/2); target_post(B, sg*4.7, P2, 29.0, sg*1.2); stand_box(B, sg*4.0, P2, 29.8, sg*.4, 0); voicepipes(B, sg*5.0, P2, 28.2, sg*pi/2, 3, 1.15); light36_(B, sg*4.6, P2, 24.1, sg*2.2)
        duckboard(B, sg*4.3, P2, 27.2, 1.5, 4.6); B.stairs((sg*3.95, P1, 24.9), (sg*3.95, P2, 27.4), .66) if False else B.rungs(sg*3.7, P1+.3, P2+.1, 26.9, 'x+' if sg > 0 else 'x-', .42, .33, .11)
        for z in (24.6, 26.6, 28.6): bracket(B, (sg*3.68, z), (sg*5.28, z), P2-.1, .7, .05)
        B.box(.07, .3, .5, sg*5.42, P2+.55, 31.6, .02, 'grey'); B.lathe([(.12, 0), (.12, .05), (0, .06)], sg*5.45, P2+.55, 31.6, 'x' if sg > 0 else '-x', 12, 'red' if sg > 0 else 'dark')


# ---- the tower -----------------------------------------------------------------------------------------------------------------------------
TC = 27.25
def oval_(hw, hl, n=44, sq=.42, z=TC): return [(x, z+q) for x, q in oval(hw, hl, n, sq)]
def tube_wall(hw, hl, z, sq=.42):
    """Where the tower's skin is at a height: x at a place along her."""
    return hw


PLF = [(1.5, 23.2), (3.3, 23.5), (4.15, 24.4), (4.5, 26.2), (4.5, 28.6), (4.15, 30.4), (3.35, 31.9), (2.2, 32.9), (1.0, 33.3)]
SLF = [(2.35, 28.4), (3.3, 28.9), (3.55, 30.0), (3.3, 31.2), (2.5, 32.0), (1.3, 32.2)]


def tower(out):
    """The tower's shaft up through her bridges, the round platform and the searchlights' under her fire control."""
    B = P('Tower'); out.append(B); hw, hl = 2.62, 3.02; o = oval_(hw, hl); ring = lambda v, k=1.0: [(x*k, v, TC+(z-TC)*k) for x, z in o]
    B.loft([ring(P2-.05), ring(PL-.05), ring(TP-.05, .965)], 'grey', caps=False)
    for v in (P3+.02, 18.6, 22.5, 25.0, 26.4): B.tube(ring(v, 1.003 if v < 21 else .99), .026, 5, 'grey', closed=True)
    for i in range(14):                                                            # the straps up the joints of her plates
        x, z = o[int((i+.5)*len(o)/14)]; n = math.atan2(x/hw, (z-TC)/hl); B.push(T(x, 0, z) @ RY(n)); B.cube(.14, PL-P2-.2, .03, 0, (P2+PL)/2, .004, 'grey'); [B.lathe([(.02, .012), (0, .03)], 0, P2+.4+.55*k, 0, 'z', 5, 'grey') for k in range(10)]; B.pop()
    for a, v in ((1.0, P2+.15), (-1.0, P2+.15), (pi, P3+.15), (1.3, PL+.12), (-1.3, PL+.12), (.5, SL+.1), (-.5, SL+.1), (pi-.5, PL+.12)):
        x, z = hw*math.sin(a), TC+hl*math.cos(a); c = min(o, key=lambda q: abs(math.atan2(q[0]/hw, (q[1]-TC)/hl)-(a if a <= pi else a-2*pi))); k = lerp(1, .965, max(0, (v-PL)/(TP-PL))); B.push(T(c[0]*k, v, TC+(c[1]-TC)*k) @ RY(math.atan2(c[0]/hw**1.0, (c[1]-TC)/hl))); B.door(0, 0, .01, 'z+', .64, 1.6); B.pop()
    for v in (17.9, 19.2, 22.9, 23.6, 25.9):
        for a in ((.22, .8, 1.75, 2.1, 2.62) if v not in (22.9, 23.6) else (.22, .8, 2.1, 2.62)) if v < 25 else (.95, 1.75, 2.1, 2.62):
          for a in (a, -a):
            c = min(o, key=lambda q: abs(math.atan2(q[0]/hw, (q[1]-TC)/hl)-a)); k = lerp(1, .965, max(0, (v-PL)/(TP-PL))); B.push(T(c[0]*k, v, TC+(c[1]-TC)*k) @ RY(math.atan2(c[0]/hw, (c[1]-TC)/hl))); B.port(0, 0, .0, 'z+', .15); B.pop()
    # the round platform: its plate, the deep screen, the rail over it, the brackets and the rounded web under it
    deck_plate(B, mirror(PLF), PL, .1); full = PLF+[(-x, z) for x, z in reversed(PLF)]; shield(B, full, PL-.55, PL+1.02, every=1.0); B.tube([(x, PL+1.42, z) for x, z in outset(full, -.03)], .024, 5, 'rail'); [B.rod((x*.99, PL+1.0, z), (x*.99, PL+1.42, z), .02, 5, 'rail') for x, z in full[::1]]; lines_on(B, [(-1.5, 23.2), (1.5, 23.2)], PL, every=1.0)
    B.loft([[(x*.96, PL-.12, TC+(z-TC)*.96+.02) for x, z in mirror(PLF)], [(x*.62, PL-1.35, TC+(z-TC)*.68) for x, z in mirror(PLF)]], 'grey', caps=False)
    for x, z in ((4.4, 25.4), (4.45, 27.4), (4.3, 29.4)): [bracket(B, (s*2.5, z), (s*x, z), PL-.5, 1.7, .06) for s in (1, -1)]
    for x, z in ((2.6, 32.4), (.9, 33.1), (-.9, 33.1), (-2.6, 32.4)): bracket(B, (x*.55, 29.9), (x, z), PL-.5, 1.7, .06)
    for sg in (1, -1):
        target_post(B, sg*3.7, PL, 29.6, sg*1.1); target_post(B, sg*2.4, PL, 31.9, sg*.5); lookout(B, sg*3.6, PL, 27.6, sg*pi/2); lookout(B, sg*3.5, PL, 25.6, sg*1.9); voicepipes(B, sg*3.1, PL, 30.9, sg*.6, 3, 1.1); stand_box(B, sg*.8, PL, 32.4, 0, 1 if sg > 0 else 2); light36_(B, sg*2.6, PL, 24.0, sg*2.4)
        # the searchlight's half-round platform on each bow of the tower, its lamp the game's
        q = side(SLF, sg) if sg > 0 else [(-x, z) for x, z in SLF[::-1]]; q_ = q+([(1.3, 29.4), (2.35, 28.4)] if sg > 0 else [(-1.3, 29.4)]); c = SLF+[(1.2, 29.7), (2.2, 28.4)]; c = c if sg > 0 else [(-x, z) for x, z in c[::-1]]; deck_plate(B, c, SL, .08); shield(B, q, SL-.1, SL+.5, every=.9); lines_on(B, q, SL+.3, h=.75, wires=2, every=1.0)
        for x, z in ((3.2, 29.3), (3.3, 30.8), (2.0, 31.9)): bracket(B, (sg*(2.2 if z < 31 else 1.5), min(z, 29.8)), (sg*x, z), SL-.08, 1.5, .05)
        LAMPS.append(('sl_eu75', sg*2.45, SL+.02, 30.35, sg))
        B.rungs(sg*2.6, P2+2.6, PL-.7, TC+.0, 'x+' if sg > 0 else 'x-', .42, .33, .1); B.rungs(sg*2.52, PL+.4, TP-.6, TC-.4, 'x+' if sg > 0 else 'x-', .42, .33, .1)
        B.tube([(sg*1.0, P2+.4, TC-hl-.12), (sg*1.0, TP-1.2, TC-hl*.97-.1)], .09, 8, 'grey'); B.tube([(sg*1.35, P2+.4, TC-hl+.0), (sg*1.3, TP-1.2, TC-hl*.94)], .055, 7, 'grey')
        [B.cube(.6, .07, .2, sg*1.15, v, TC-hl+.03, 'grey') for v in (17.4, 19.3, 22.6, 24.4)]
    rng = random.Random(7); [jbox(B, s*2.52, 18.1+rng.random()*.6, TC+e, s*pi/2, .24, .34, .8) for s in (1, -1) for e in (-.9, 1.0)]; [lamp_(B, s*2.58, 19.5, TC+e, s*pi/2) for s in (1, -1) for e in (-1.6, 1.6)]


TPF = [(1.2, 22.8), (2.6, 23.05), (4.2, 23.15), (5.0, 23.75), (5.2, 24.9), (4.85, 25.95), (3.9, 26.6), (3.2, 27.4), (3.1, 28.8), (2.5, 30.0), (1.4, 30.75)]


def tower_top(out):
    """Her fire control: the wings with the 100 mm batteries' directors, the main director on its drum."""
    B = P('Tower_Top'); out.append(B); deck_plate(B, mirror(TPF), TP, .1); full = TPF+[(-x, z) for x, z in reversed(TPF)]; shield(B, full, TP-.5, TP+.72, every=.95); lines_on(B, full, TP+.45, h=.72, wires=2, every=1.6); lines_on(B, [(-1.1, 22.85), (1.1, 22.85)], TP, every=1.0)
    # the wings' webs: a flat plate's thickness under each, tapering down on to the shaft
    for sg in (1, -1):
        r = lambda v, x0, x1, z0, z1: [(sg*x0, v, z0), (sg*x1, v, z0), (sg*x1, v, z1), (sg*x0, v, z1)]; q = [r(TP-.1, 1.4, 4.6, 23.5, 26.1), r(TP-.6, 1.4, 4.35, 23.6, 26.0), r(TP-3.9, 1.4, 2.35, 24.7, 25.9)]; B.loft(q if sg > 0 else [k[::-1] for k in q], 'grey'); [B.tube([(sg*4.35, TP-.6, z), (sg*2.36, TP-3.88, ze)], .03, 5, 'grey') for z, ze in ((23.6, 24.7), (26.0, 25.9))]
        B.lathe([(1.25, 0), (1.25, .1), (1.05, .18), (1.05, .5), (0, .5)], sg*3.65, TP, 24.8, 'y', 36, 'grey'); small_director(B, sg*3.65, TP+.45, 24.8, sg*.12)
        # the lookouts' stands forward on the platform; her signal yard's root
        target_post(B, sg*2.5, TP, 29.2, sg*.8); lookout(B, sg*2.3, TP, 27.9, sg*1.4) if False else voicepipes(B, sg*2.85, TP, 27.7, sg*pi/2, 2, 1.0)
    z = 28.0; B.lathe([(1.5, 0), (1.5, .08), (1.32, .2), (1.32, DR-TP-.32), (1.8, DR-TP-.12), (1.8, DR-TP), (0, DR-TP)], 0, TP, z, 'y', 40, 'grey'); [(B.push(T(0, TP+1.45, z) @ RY(a)), B.port(0, 0, 1.31, 'z+', .15), B.pop()) for a in (-1.5, -.5, .5, 1.5)]; B.push(T(0, TP+.12, z) @ RY(pi)); B.door(0, 0, 1.31, 'z+', .6, 1.5); B.pop()
    v = DR-.55; o = ring_of(0, z, 2.42, n=32); B.prism(o, v-.07, v, 'grey', top=False); B.prism(o, v-.001, v+.002, 'dark', bottom=False); lines_on(B, ring_of(0, z, 2.36, .45, 2*pi-.45, 26), v, h=.95, wires=3, every=1.1); [B.rod((1.32*math.sin(a), v-.95, z+1.32*math.cos(a)), (2.3*math.sin(a), v-.08, z+2.3*math.cos(a)), .04, 6, 'grey') for a in [2*pi*(i+.5)/10 for i in range(10)]]
    big_director(B, 0, DR, z); B.push(T(0, 0, z) @ RY(pi-.5)); B.rungs(0, TP+.3, v, 1.32, 'z+', .4, .33, .1); B.pop()
    # the pole abaft the director, its little gaff and vane; the signal yard across the platform's after edge
    a, b = (0, TP, 25.35), (0, 39.2, 24.9); us.pole(B, a, b, table([(TP, .17), (33, .13), (39.2, .06)])); B.lathe([(.4, 0), (.4, .06), (.2, .14), (.2, .3), (0, .3)], 0, TP, 25.35, 'y', 18, 'grey'); [B.rod((s*1.3, TP+.05, 24.2), (0, TP+3.4, 25.25), .04, 6, 'grey') for s in (1, -1)]
    for v, h in ((35.2, 1.5), (37.6, .9)): zz = lerp(25.35, 24.9, (v-TP)/(39.2-TP)); B.tube([(-h, v, zz), (-h*.5, v, zz), (h*.5, v, zz), (h, v, zz)], .035, 7, 'grey'); [B.lathe([(.05, 0), (.06, .06), (.03, .16), (0, .17)], q*h, v+.03, zz, 'y', 8, 'dark') for q in (-1, 1)]
    B.lathe([(.12, 0), (.12, .03), (.03, .05), (.02, .5), (0, .5)], 0, 39.2, 24.9, 'y', 10, 'grey'); mn_yard(B, TP-.35, 23.3, 9.4, .11, 4.6)


def mn_yard(p, v, z, h, r, inner):
    """A signal yard: tapered spars out from the platform, foot ropes, the halyards' blocks."""
    for q in (-1, 1):
        p.tube([(q*inner*.6, v, z), (q*inner, v, z)], r, 10, 'grey'); p.lathe([(0, 0), (r, 0), (r*.95, (h-inner)*.5), (r*.5, h-inner), (0, h-inner)], q*inner, v, z, 'x' if q > 0 else '-x', 10, 'grey')
        p.tube([(q*inner, v-.1, z), (q*lerp(inner, h, .5), v-.62, z), (q*(h-.2), v-.05, z)], .012, 4, 'rail'); [p.rod((q*x, v-.05, z), (q*x, v-.5, z), .01, 3, 'rail') for x in [lerp(inner, h, t) for t in (.25, .5, .75)]]
        for t in (.12, .3, .48, .66, .84, .97): p.lathe([(.03, 0), (.06, -.05), (.06, -.13), (.03, -.18), (0, -.18)], q*lerp(inner, h, t), v-r*.8, z, 'y', 8, 'dark')
        p.rod((q*(h*.82), v+.05, z), (q*3.0, v+3.0, z+1.6), .012, 4, 'rail')


# ---- her funnel ---------------------------------------------------------------------------------------------------------------------
FZ, FW, FL = 16.7, 1.8, 2.42; CT = 10.75


def funnel(out):
    A = P('Funnel'); out.append(A); c = [(1.6, 10.2), (3.0, 10.4), (3.2, 11.2), (3.2, 22.6)]; o = mirror(c); A.prism(o, SP-.05, CT, 'grey', bottom=False, top=False); A.prism(o, CT, CT+.001, 'deck', bottom=False); A.tube([(x*1.004, CT-.02, z) for x, z in o], .05, 5, 'grey', closed=True); A.tube([(x*1.004, SP+.05, z) for x, z in o], .04, 5, 'grey', closed=True)
    intake(A, (3.2, 12.4), (3.2, 20.8), SP+1.25, CT-.25, 7, 1); doors(A, c[2], c[3], SP+.12, (.06, .94), .68, 1.6); A.push(T(0, SP+.12, 10.2) @ RY(pi)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop()
    lines_on(A, [(3.05, 10.6), (3.05, 22.5)], CT, every=1.6); lines_on(A, [(-3.05, 22.5), (-3.05, 10.6)], CT, every=1.6); lines_on(A, [(-3.0, 10.5), (3.0, 10.5)], CT, every=1.3)
    ov = lambda k, v, dz=0.0, e=0.0: [(x*k+(e*x/FW), v, FZ+dz+q*k+(e*q/FL)) for x, q in oval(FW, FL, 48, .3)]; Y1 = 17.0; YT = 19.35
    A.loft([ov(1.28, CT-.02), ov(1.28, CT+.55), ov(1.2, CT+.7), ov(1.0, CT+1.5), ov(1.0, Y1)], 'grey', caps=False)
    for v in (CT+.58, 12.8, 14.2, 15.6, 16.9): A.tube(ov(1.29 if v < 12 else 1.0, v, 0, .0 if v < 12 else .008), .028 if v < 16.5 else .045, 5, 'grey', closed=True)
    # the hood of 1940: it swells out of the funnel, is carried up round the front in a cowl and cut away aft
    N = 48; base = oval(FW, FL, N, .3); ang = [math.atan2(x/FW, q/FL) for x, q in base]; fwd = [(1+math.cos(a))/2 for a in ang]; top = [Y1+1.0+1.5*f**.8 for f in fwd]
    R = [[(x*k, v(i), FZ+q*k) for i, (x, q) in enumerate(base)] for k, v in ((1.0, lambda i: Y1), (1.13, lambda i: Y1+.12), (1.14, lambda i: Y1+.5), (1.13, lambda i: lerp(Y1+.5, top[i], .55)), (1.02, lambda i: lerp(Y1+.5, top[i], .85)), (.86, lambda i: top[i]))]
    A.loft(R, 'black', caps=False); A.loft([[(x*.97, y-.02, FZ+(z-FZ)*.97) for x, y, z in r] for r in R[::-1]]+[[(x*.93, Y1-1.2, FZ+q*.93) for x, q in base]], 'black', caps=False); A.tube(R[-1], .045, 6, 'black', closed=True); A.prism([(x*.94, FZ+q*.94) for x, q in base], Y1-1.15, Y1-1.1, 'black')
    for x in (-1.1, -.55, 0, .55, 1.1): w = FL*math.sqrt(max(0, 1-(x/FW)**2))*.92; A.beam((x, Y1+.55, FZ-w), (x, Y1+.55, FZ+w), .05, .16, 'dark')
    for e in (-1.5, -.5, .5, 1.5): w = FW*math.sqrt(max(0, 1-(e/FL)**2))*.92; A.beam((-w, Y1+.55, FZ+e), (w, Y1+.55, FZ+e), .05, .16, 'dark')
    # steam pipes up her fore side and abaft, the sirens on their bracket, the walk round it and its ladders
    for t, rr, tp in ((.5, .17, 1.5), (.18, .12, 1.1), (-.18, .12, .9), (-.5, .17, 1.6), (pi-.3, .13, .5), (pi+.3, .13, .5)):
        i = min(range(N), key=lambda i: abs((ang[i]-t+pi) % (2*pi)-pi)); x, q = base[i]; l = math.hypot(x/FW, q/FL); nx, nz = math.sin(t), math.cos(t); e = lambda d=0: (x+nx*(rr+.1+d), FZ+q+nz*(rr+.1+d)); a = e(); A.tube([(a[0], CT, a[1]), (a[0], 13, a[1]), (a[0], 16.4, a[1]), (e(.3)[0], 17.1, e(.3)[1]), (e(.3)[0], Y1+tp, e(.3)[1])], rr, 10, 'grey'); A.lathe([(rr+.03, 0), (rr+.03, .1), (rr, .12)], e(.3)[0], Y1+tp-.1, e(.3)[1], 'y', 12, 'grey'); [A.cube(rr*2+.1, .07, .34, (x+a[0])/2, v, (FZ+q+a[1])/2, 'grey', RY(t)) for v in (12.8, 14.2, 15.6)]
    v = 15.3; ow = ov(1.0, v, 0, .75); A.prism([(x, z) for x, _, z in ow], v-.05, v, 'dark', top=True) if False else None; A.loft([[(x, v, z) for x, _, z in ov(1.0, v, 0, .02)], [(x, v, z) for x, _, z in ov(1.0, v, 0, .62)], [(x, v-.05, z) for x, _, z in ov(1.0, v, 0, .62)], [(x, v-.05, z) for x, _, z in ov(1.0, v, 0, .02)]], 'dark', caps=False); lines_on(A, [(x, z) for x, _, z in ov(1.0, v, 0, .58)][:: 3], v, h=.95, wires=2, every=2.2, )
    for i in range(0, N, 6): x, q = base[i]; A.rod((x, v-.7, FZ+q), (x+.56*x/FW, v-.06, FZ+q+.56*q/FL), .03, 5, 'grey')
    A.push(T(0, 0, FZ) @ RY(0)); [A.lathe([(.1, 0), (.1, .4), (.17, .62), (.17, .7), (0, .7)], s*.5, 15.35, FL+.35, 'y', 14, 'brass') for s in (1, -1)]; A.pop()
    for sg in (1, -1): A.rungs(sg*FW, CT+1.6, Y1-.1, FZ, 'x+' if sg > 0 else 'x-', .42, .33, .12); cowl(A, sg*2.3, CT, 21.6, 0, .34, 1.7); cowl(A, sg*2.4, CT, 12.0, sg*.4, .3, 1.5); A.box(1.0, .7, 1.4, sg*2.3, CT+.36, 19.9, .05, 'grey'); mushroom(A, sg*1.0, CT, 11.4, .34, .9)


# ---- her waist: boats, the catapult's column ---------------------------------------------------------------------------------------
def pulling(p, x, y, z, L_, B_, yaw=0.0, cover=True): p.whaleboat(x, y, z, L=L_, B=B_, H=1.15, yaw=yaw, cover=cover)


def waist(out):
    A = P('Boats'); out.append(A)
    cradle(A, -4.85, SP, 13.9, 11.0, .5); seabee(A, -4.85, SP+.5, 13.9, 11.5, 2.75, 1.5); cradle(A, 4.85, SP, 14.45, 9.2, .5); seabee(A, 4.85, SP+.5, 14.45, 9.5, 2.6, 1.4)
    # her whaler at its davits, abreast the funnel to starboard
    x0, z = -(ME(13.4)-.75), 13.4; v = 7.0; A.whaleboat(x0, v, z, L=8.5, B=2.2, H=1.05, cover=False, gripes=(-2.4, 2.4))
    for e in (-2.9, 2.9):
        a = -(ME(z)-2.25); b = MD(8, z+e); A.lathe([(.26, 0), (.26, .1), (.16, .3), (.14, .9), (0, .9)], a, b, z+e, 'y', 14, 'grey'); A.tube([(a, b+.2, z+e), (a, v+1.5, z+e), (a-.1, v+2.1, z+e), (a-.45, v+2.5, z+e), (x0, v+2.64, z+e)], .095, 10, 'grey'); A.cube(.14, .26, .14, x0, v+2.5, z+e, 'dark'); [A.rod((x0+o_, v+2.42, z+e), (x0+o_, v+.95, z+e), .014, 4, 'rail') for o_ in (-.05, .05)]; A.beam((a, b, z+e*.6), (a, v+.15, z+e*.6), .1, .1, 'grey'); A.beam((a, v-.02, z+e*.6), (x0+.2, v-.14, z+e*.6), .1, .12, 'wood')
    # the column her catapult turns on, up from her main deck to port
    x, z = 7.95, 8.6; b = MD(x, z); A.lathe([(1.5, 0), (1.5, .1), (1.28, .2), (1.24, 3.05), (1.36, 3.2), (1.36, 3.64), (1.2, 3.7), (0, 3.7)], x, b, z, 'y', 40, 'grey'); A.bolts(24, 1.42, x, b+.1, z, r=.026); A.tube([(x+1.26*math.sin(t), b+1.3, z+1.26*math.cos(t)) for t in [2*pi*k/36 for k in range(36)]], .025, 5, 'grey', closed=True); A.push(T(x, b+.2, z) @ RY(.9)); A.door(0, 0, 1.24, 'z+', .62, 1.5); A.pop(); A.push(T(x, 0, z) @ RY(-.7)); A.rungs(0, b+.3, b+2.5, 1.25, 'z+', .4, .33, .1); A.pop()
    for z in (11.6, 15.2): A.box(1.1, .75, .55, 6.75, MD(6.7, z)+.38, z, .04, 'grey', RY(pi/2)); mushroom(A, 8.6, MD(8.6, z+1.6), z+1.6, .34, .9)
    for z in (10.0, 17.2): mushroom(A, -7.0, MD(7, z), z, .32, .85)
    hatch(A, 7.9, MD(7.9, 14.0), 13.2, .9, 1.3); K_.gear(A, (fr(8.0), fr(17.6)), (fr(16.4),), (), nets=(), rafts=())
    # the open deck before the derrick, where a second aeroplane rests: the rails its trolley runs on, chocks, hatches and heads
    for x in (-1.5, -.5): A.beam((x-1.2, SP+.05, -2.2), (x-1.2, SP+.05, 9.4), .09, .09, 'dark'); [A.box(.34, .05, .24, x-1.2, SP+.03, z, .012, 'grey') for z in [lerp(-2.0, 9.2, i/9) for i in range(10)]]
    for z in (.6, 5.4): A.beam((-3.1, SP+.13, z), (-1.3, SP+.13, z), .16, .14, 'grey')
    for x, z, w_, l in ((2.6, 3.2, .95, 1.5), (-5.6, 5.4, .9, 1.3), (5.4, -1.0, .85, 1.2)): hatch(A, x, SP, z, w_, l)
    for x, z, r_, h_ in ((4.6, 5.6, .4, 1.0), (-4.9, 2.4, .36, .95), (1.2, 8.2, .34, .9), (-7.8, 5.6, .3, .85), (3.8, .4, .3, .8), (-4.4, -1.6, .34, .9)): mushroom(A, x, SP, z, r_, h_)
    cowl(A, 2.4, SP, 6.4, 0, .32, 1.6); cowl(A, -5.8, SP, .2, .5, .3, 1.5); hosereel(A, 4.4, SP, 2.4, pi/2, .4, .65); hosereel(A, -8.6, SP, 3.6, pi/2, .38, .6); ready_box(A, 1.6, SP, -1.2, 1.3, .9, .55, 0); A.box(1.5, .95, .9, -5.4, SP+.48, 8.6, .05, 'grey'); bitt(A, 9.1, SP, 4.4, 0, .15, .5, .8); bitt(A, -9.1, SP, 5.8, 0, .15, .5, .8)
    F = P('Waist_Rails'); out.append(F)
    for s, (a, b) in ((1, (10.2, 17.4)), (-1, (9.6, 17.2))): lines_on(F, side([(ME(z)-.12, z) for z in (a, (a+b)/2, b)], s), lambda x, z: MD(x, z)-.01, every=2.0)
    # the boats nested on her deck each side abaft the gallery, one over another on their crutches
    for sg in (1, -1):
        for x, dy, z, L_, B_, cv in ((7.75, .55, -24.8, 9.0, 2.35, True), (7.75, 1.95, -24.6, 7.0, 2.0, sg > 0)):
            b = MD(x, z); pulling(A, sg*x, b+dy, z, L_, B_, 0, cv)
        b = MD(7.7, -24.8)
        for e in (-2.2, 2.2): A.side([(-24.8+e-.1, b), (-24.8+e+.1, b), (-24.8+e+.08, b+.7), (-24.8+e-.08, b+.7)], 1.7, sg*7.75, mat='wood'); [A.beam((sg*(7.75+q*1.3), b, -24.8+e), (sg*(7.75+q*1.22), b+2.35, -24.8+e), .08, .1, 'grey') for q in (-1, 1)]; A.beam((sg*6.45, b+2.02, -24.8+e), (sg*9.05, b+2.02, -24.8+e), .1, .14, 'grey')


# ---- the after searchlights' tower and the derricks that stand at its feet -------------------------------------------------------------------
QZ = -8.7
def oct_(hw, hl, c=.45): return mirror([(hw-c, QZ-hl), (hw, QZ-hl+c), (hw, QZ+hl-c), (hw-c, QZ+hl)])


def lamp_tower(out):
    A = P('Searchlight_Tower'); out.append(A); lv = lambda v, hw, hl, c=.45: [(x, v, z) for x, z in oct_(hw, hl, c)]
    A.loft([lv(SP-.02, 1.95, 2.3), lv(13.2, 1.95, 2.3), lv(14.6, 3.35, 2.3), lv(15.9, 3.35, 2.3), lv(SD-.1, 4.9, 2.35)], 'grey', caps=False); [A.tube([(x*1.003, v, z) for x, _, z in lv(v, w, 2.3)], .035, 5, 'grey', closed=True) for v, w in ((SP+.05, 1.96), (11.0, 1.96), (13.2, 1.96), (14.6, 3.36), (15.9, 3.36))]
    q = [(1.95, QZ-1.85), (1.95, QZ+1.85)]; doors(A, *q, SP+.12, (.5,), .7, 1.62); ports(A, *q, 10.1, (.18, .82), .15); ports(A, *q, 12.2, (.25, .75), .15); ports(A, (3.35, QZ-1.85), (3.35, QZ+1.85), 15.25, (.2, .5, .8), .15)
    for s, zz in ((0, QZ+2.3), (pi, QZ-2.3)):
        A.push(T(0, 0, zz) @ RY(s)); A.beam((0, SP, .0), (0, SD-.1, .06), 1.5, .34, 'grey'); [A.cube(1.56, .05, .4, 0, v, .02, 'grey') for v in (9.8, 11.4, 13.0, 14.6, 16.2)]; A.rungs(.0, SP+.3, SD-.2, .19, 'z+', .42, .33, .1); [A.port(e, 15.2, .0, 'z+', .15) for e in (-2.1, 2.1)]; [A.port(e, 12.2, .0, 'z+', .15) for e in (-1.2, 1.2)]; A.pop()
    o = [(5.25, QZ-1.7), (5.25, QZ+1.7), (4.4, QZ+2.55)]; o = [(4.4, QZ-2.55)]+o; full = mirror(o); deck_plate(A, full, SD, .1); shield(A, o, SD-.1, SD+.62, every=1.0); shield(A, side(o, -1), SD-.1, SD+.62, every=1.0); lines_on(A, o, SD+.35, h=.75, wires=2, every=1.3); lines_on(A, side(o, -1), SD+.35, h=.75, wires=2, every=1.3)
    for s in (1, -1): lines_on(A, [(-4.3, QZ+s*2.47), (-1.6, QZ+s*2.47)] if s > 0 else [(-1.6, QZ-2.47), (-4.3, QZ-2.47)], SD, every=1.3); lines_on(A, [(1.6, QZ+s*2.47), (4.3, QZ+s*2.47)], SD, every=1.3)
    h = [(1.35, QZ-1.75), (1.45, QZ-1.6), (1.45, QZ+1.6), (1.35, QZ+1.75)]; house(A, mirror(h), SD, SH-.11, lip=.03); doors(A, h[1], h[2], SD+.12, (.3,), .64, 1.55); ports(A, h[1], h[2], SD+1.45, (.75,), .15); r = mirror([(1.6, QZ-2.0), (1.6, QZ+2.0)]); deck_plate(A, r, SH, .08); lines_on(A, r+r[:1], SH, h=.95, wires=3, every=1.2)
    for sg in (1, -1):
        LAMPS.append(('sl_eu120', sg*3.55, SD+.02, QZ, sg)); us_ = target_post(A, sg*2.1, SD, QZ+1.7, sg*.6); jbox(A, sg*1.46, SD+.8, QZ+.2, sg*pi/2, .3, .4, .9, 3)
        for z in (QZ-1.5, QZ, QZ+1.5): bracket(A, (sg*3.3, z), (sg*5.15, z), SD-.1, 1.3, .06)
        A.lathe([(.3, 0), (.3, .06), (.12, .12), (.1, 1.0), (.22, 1.05), (.22, 1.15), (0, 1.16)], sg*4.6, SD, QZ-1.6, 'y', 14, 'grey')
    LAMPS.append(('sl_eu120', 0, SH+.02, QZ, 1))
    # her derricks: each on its turning pedestal at the tower's foot, its winch house behind it, its topping lifts up to the platform
    D_ = P('Derricks'); out.append(D_)
    for zc, dr, pts in ((-12.35, -1, [(10.3, -13.0), (14.4, -21.0), (17.9, -27.0+.9)]), (-4.7, 1, [(10.3, -4.05), (14.6, 1.4), (18.9, 7.4), (16.9, 12.6)])):
        D_.lathe([(1.2, 0), (1.2, .1), (1.0, .18), (.95, .5), (1.08, .56), (1.08, .7), (0, .7)], 0, SP, zc, 'y', 36, 'grey'); D_.bolts(20, 1.1, 0, SP+.1, zc, r=.026); D_.push(T(0, SP+.7, zc) @ RY(0 if dr > 0 else pi)); D_.side([(-1.1, 0), (.95, 0), (.95, 1.3), (.55, 1.95), (-.6, 1.95), (-1.1, 1.4)], 1.5, 0, mat='grey', c=.03); [D_.lathe([(.36, 0), (.36, .16), (.3, .2), (0, .2)], q*.76, 1.0, -.2, 'x' if q > 0 else '-x', 20, 'dark') for q in (-1, 1)]; D_.box(.9, .5, .06, 0, 1.3, .96, .02, 'grey'); D_.cube(.7, .3, .02, 0, 1.3, .995, 'glass'); [D_.box(.12, .5, .7, q*.4, 2.0, .7, .02, 'grey') for q in (-1, 1)]; D_.pop()
        N_, at = derrick(D_, (0, 0), pts); e = pts[-1]
        k = pts[2 if dr > 0 else -1]
        for q in (-1, 1):
            D_.rod((q*1.0, SD-.3, QZ+dr*2.5), (q*.15, k[0]+.3, k[1]), .02, 5, 'rail'); D_.rod((q*.2, SD-.35, QZ+dr*2.5), (q*.12, k[0]+.32, k[1]), .016, 4, 'rail'); D_.lathe([(.16, -.05), (.16, .05), (0, .05)], q*1.0, SD-.3, QZ+dr*2.52, 'x', 14, 'dark')
        D_.rod((.1, e[0]-.2, e[1]), (.06, e[0]-2.4, e[1]), .013, 4, 'rail'); D_.rod((-.1, e[0]-.2, e[1]), (-.06, e[0]-2.4, e[1]), .013, 4, 'rail'); D_.box(.26, .42, .22, 0, e[0]-2.6, e[1], .05, 'dark'); D_.tube([(0, e[0]-2.8, e[1]), (.09, e[0]-2.94, e[1]), (0, e[0]-3.06, e[1]), (-.1, e[0]-2.96, e[1])], .03, 6, 'dark')


# ---- abaft it: the light guns' platform, her after mast ------------------------------------------------------------------------------
def after(out):
    A = P('After_Platform'); out.append(A); o = [(2.6, -26.6), (5.3, -25.8), (5.5, -24.4), (5.5, -19.2), (5.2, -17.8), (2.6, -17.2)]; deck_plate(A, mirror(o), PG, .1); lines_on(A, [(-2.5, -26.5), (2.5, -26.5)], PG, every=1.4); lines_on(A, [(-2.5, -17.3), (2.5, -17.3)], PG, every=1.4)
    h = [(1.8, -26.0), (2.0, -25.8), (2.0, -18.2), (1.8, -18.0)]; house(A, mirror(h), SP, PG-.1, lip=.02); doors(A, h[1], h[2], SP+.12, (.2, .66), .68, 1.6); lit(A, h[1], h[2], SP+1.5, 1.7, skip=(1, 3)); [(A.push(T(s*.8, SP+.12, -26.0) @ RY(pi)), A.door(0, 0, 0, 'z+', .68, 1.6), A.pop()) for s in (1,)]
    for sg in (1, -1):
        shield(A, side(o, sg), PG-.1, PG+1.05, every=1.15)
        for z in (-25.4, -22.0, -18.4): A.beam((sg*5.25, SP, z), (sg*5.25, PG-.1, z), .11, .11, 'grey'); [A.side([(z+e*.055, PG-.11), (z+e*.45, PG-.11), (z+e*.055, PG-.55)], .03, sg*5.25, mat='grey') for e in (-1, 1)]; A.beam((sg*2.0, PG-.18, z), (sg*5.4, PG-.17, z), .07, .14, 'grey')
        for x, z in ((A37[1][0], A37[1][1]), (A13[1][0], A13[1][1])): A.lathe([(.78, -.04), (.78, .025), (.66, .03)], sg*x, PG, z, 'y', 28, 'grey')
        for z in (-22.6, -21.4): A.locker(sg*5.15, PG+.05, z, .9, .75, .4, sg*pi/2, 'grey')
        A.stairs((sg*3.9, SP, -28.6), (sg*3.9, PG, -26.3), .66); target_post(A, sg*1.0, PG, -22.0, sg*1.2); voicepipes(A, sg*2.2, PG, -20.8, sg*pi/2, 2, 1.0); mushroom(A, sg*4.0, SP, -21.0, .34, .9); cowl(A, sg*2.9, SP, -30.6, pi, .3, 1.5); ready_box(A, sg*5.2, SP, -30.4, 1.1, .8, .5, sg*pi/2); ready_box(A, sg*4.4, SP, -15.8, 1.1, .8, .5, 0); mushroom(A, sg*5.4, SP, -13.6, .34, .9)
        hosecoil(A, sg*2.02, SP+1.3, -19.6, sg*pi/2); extinguisher(A, sg*2.02, SP+.8, -23.9, sg*pi/2)
    A.box(1.5, 1.0, .9, 0, PG+.5, -19.4, .06, 'grey')


MZ = -28.2
def masts(out):
    M_ = P('Mainmast'); out.append(M_); H = 21.4; f = lambda v: MZ-.012*(v-SP); at = us.pole(M_, (0, SP, MZ), (0, H, f(H)), table([(SP, .24), (H, .2)]), 22); M_.lathe([(.5, 0), (.5, .06), (.3, .12), (.3, .26), (0, .26)], 0, SP, MZ, 'y', 24, 'grey')
    for q in (-1, 1):
        a, b = Vector((q*1.75, SP, MZ-2.9)), Vector((q*.16, H-.7, f(H)-.2)); us.pole(M_, tuple(a), tuple(b), table([(SP, .17), (H, .14)]), 16); M_.lathe([(.36, 0), (.36, .06), (.2, .12), (.2, .2), (0, .2)], *a, 'y', 18, 'grey')
        for t in (.3, .62): c = a+(b-a)*t; M_.rod(tuple(c), (0, c.y, f(c.y)), .06, 8, 'grey')
    for t in (.3, .62): c = Vector((1.75, SP, MZ-2.9)).lerp(Vector((.16, H-.7, f(H)-.2)), t); M_.rod((-c.x, c.y, c.z), (c.x, c.y, c.z), .06, 8, 'grey')
    o = ring_of(0, f(H), 1.15, n=24); M_.prism(o, H-.06, H, 'grey'); shield(M_, ring_of(0, f(H), 1.15, .35, 2*pi-.35, 20), H-.06, H+.95, every=.85); [M_.rod((.2*math.sin(a), H-1.0, f(H)+.2*math.cos(a)), (1.05*math.sin(a), H-.06, f(H)+1.05*math.cos(a)), .035, 5, 'grey') for a in [2*pi*(i+.5)/6 for i in range(6)]]; us.yard_on(M_, H-1.0, f(H)+.32, 3.4)
    zt = lambda v: f(H)+.42-.03*(v-H); us.pole(M_, (0, H-1.6, zt(H-1.6)), (0, 35.6, zt(35.6)), table([(H-1.6, .13), (30, .09), (35.6, .05)]), 14); [M_.box(.34, .16, .6, 0, v, f(H)+.24, .02, 'grey') for v in (H-1.3, H-.3)]; us.yard_on(M_, 32.4, zt(32.4), 2.9, .05); M_.lathe([(.32, -.3), (.36, 0), (.32, .3), (0, .34)], 0, 26.0, zt(26), 'y', 14, 'dark'); M_.lathe([(.09, 0), (.1, .06), (0, .12)], 0, 35.6, zt(35.6), 'y', 10, 'grey')
    v = SP+.6
    while v < H-1.2: M_.tube([(-.2, v, f(v)+.1), (-.2, v, f(v)+.36), (.2, v, f(v)+.36), (.2, v, f(v)+.1)], .013, 4, 'rail'); v += .36
    M_.tube([(0, 16.4, f(16.4)-.1), (0, 18.4, f(16.4)-3.6)], .055, 8, 'grey'); M_.rod((0, H-.6, f(H)-.2), (0, 18.4, f(16.4)-3.5), .013, 4, 'rail')                # her ensign's gaff


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); K_.barbette(F, fr(TT[3][0]), TT[3][1], 2.9)
    for sg in (1, -1):
        for z, w, r, hh in ((-52.4, 5.6, .42, 1.05), (-57.0, 3.4, .36, .95), (-66.4, 4.4, .34, .9), (-73.0, 3.4, .3, .85), (-41.6, 7.4, .38, 1.0), (-85.6, 2.3, .28, .8)): mushroom(F, sg*w, MD(w, z), z, r, hh)
        cowl(F, sg*6.2, MD(6.2, -60.4), -60.4, pi, .28, 1.4); cowl(F, sg*4.0, MD(4, -78.4), -78.4, pi, .24, 1.25); hatch(F, sg*4.4, MD(4.4, -55.2), -55.0, .95, 1.4); hatch(F, sg*2.6, MD(2.6, -70.0), -70.0, .9, 1.3); hatch(F, sg*7.3, MD(7.3, -36.0), -36.0, .85, 1.2)
        F.box(1.0, .8, 1.2, sg*7.0, MD(7, -47.6)+.4, -50.2, .05, 'grey'); hosereel(F, sg*5.2, MD(5.2, -63.6), -63.6, sg*pi/2, .4, .65); us.paravane(F, sg*6.6, MD(6.6, -53.8)+.5, -54.4, 0)
        # smoke floats on their chutes at her quarter
        for z in (-83.4, -84.9): e, a = K_.at_edge(fr(z)); x = e-.75; F.push(T(sg*x, MD(x, z), z) @ RY(-sg*a)); F.lathe([(.36, -.55), (.38, -.5), (.38, .5), (.36, .55), (.0, .56)], 0, .55, 0, 'z', 18, 'grey'); F.lathe([(0, -.56), (.36, -.55)], 0, .55, 0, 'z', 18, 'grey'); [F.beam((q*.42, 0, e_), (q*.3, .4, e_), .06, .08, 'grey') for q in (-1, 1) for e_ in (-.35, .35)]; F.pop()
        q = [(sg*2.6, -61.4), (sg*2.6, -59.6), (sg*4.8, -59.6), (sg*4.8, -61.4)]
    # the after capstans and their controls; the T-headed fairlead, the skylight of the admiral's quarters
    for x, z in ((0, -76.0), (0, -62.4)):
        v = MD(x, z); F.lathe([(.8, -.03), (.8, .07), (.62, .12), (.5, .22), (.38, .34), (.34, .66), (.4, .88), (.56, 1.0), (.56, 1.1), (.44, 1.2), (0, 1.22)], x, v, z, 'y', 30, 'grey'); [F.beam((x+.37*math.cos(a), v+.3, z+.37*math.sin(a)), (x+.42*math.cos(a), v+.86, z+.42*math.sin(a)), .065, .065, 'grey') for a in [2*pi*i/8 for i in range(8)]]
        F.lathe([(.12, 0), (.09, .76), (0, .78)], x+1.1, MD(1, z), z, 'y', 12, 'grey'); F.handwheel(.24, x+1.1, MD(1, z)+.86, z, ax='y', mat='dark', knob=False)
    z = -68.0; v = MD(0, z); F.lathe([(.3, 0), (.3, .06), (.14, .14), (.12, 1.05), (0, 1.06)], 0, v, z, 'y', 16, 'grey'); F.tube([(0, v+1.05, z-1.0), (0, v+1.05, z+1.0)], .09, 10, 'grey'); [F.lathe([(.16, -.12), (.09, -.08), (.09, .08), (.16, .12)], 0, v+1.05, z+e, 'z', 14, 'dark') for e in (-.95, .95)]
    z = -57.6; v = MD(0, z); F.prism([(1.0, z-1.5), (1.0, z+1.5), (-1.0, z+1.5), (-1.0, z-1.5)], v-.05, v+.42, 'grey', bottom=False, top=False); F.front([(-1.08, v+.42), (1.08, v+.42), (0, v+.86)], 3.1, z, mat='grey'); 
    for q in (-1, 1):
        for e in (-.95, 0, .95):
            with F.at(T(q*.54, v+.655, z+e) @ RZ(-q*.385)): F.cube(.62, .03, .62, 0, .02, 0, 'glass')
    for z, w, l in ((-52.6, .95, 1.4), (-72.4, .9, 1.2), (-81.6, .85, 1.0), (-88.4, .7, .8)): hatch(F, 0, MD(0, z), z, w, l)
    K_.lines(F, fr(-29.4), fr(-90.0), 1.7); o = [(ME(z)-.12, z) for z in (-90.2, -90.8, -91.2)]+[(1.2, -91.6)]; lines_on(F, (o+[(-x, z) for x, z in o[::-1]])[::-1], lambda x, z: MD(x, z)-.01, every=1.4)
    K_.gear(F, tuple(fr(z) for z in (-32.4, -44.0, -58.6, -72.0, -84.0)), tuple(fr(z) for z in (-40.0, -66.0, -80.4)), (), nets=(), rafts=())
    z = -89.6; F.tube([(0, MD(0, z), z), (0, MD(0, z)+6.0, z-2.4)], .05, 8, 'grey'); F.lathe([(.09, 0), (.09, .08), (0, .12)], 0, MD(0, z)+6.0, z-2.4, 'y', 10, 'grey'); [F.rod((q*.6, MD(0, z), z+.8), (0, MD(0, z)+2.2, z-.85), .025, 5, 'grey') for q in (-1, 1)]


def rigging(out):
    w = P('Rigging'); out.append(w); f0 = (TP-.35, 23.3); m0 = (32.4, -28.1)
    for q in (-1, 1):
        for x0, x1 in ((8.6, 2.6), (6.0, 1.7)):
            A, B = Vector((q*x0, f0[0], f0[1])), Vector((q*x1, m0[0], m0[1])); n = 14; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.9*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.05, .95): c = A+(B-A)*t-Vector((0, 4*.9*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        for x, z in ((6.0, -32.6), (6.1, -30.4)): w.rod((q*.14, 21.2, -28.4), (q*x, SP+.05, z), .015, 4, 'rail')
        w.rod((q*.08, 31.6, -28.0), (q*6.1, SP+.05, -28.4), .012, 4, 'rail'); w.rod((q*.05, 37.6, 24.95), (q*2.4, TP+.6, 23.1), .01, 3, 'rail')
        for t in (.3, .48, .66, .84): x = lerp(4.6, 9.4, t); w.rod((q*x, TP-.5, 23.3), (q*(4.0+.9*t), P1+.98, 23.2), .008, 3, 'rail')
    w.tube([(0, 35.0, -28.3)]+[(0, lerp(35.0, 13.6, t)-3.0*t*(1-t), lerp(-28.3, -91.2, t)) for t in (.25, .5, .75)]+[(0, 12.2, -91.9)], .011, 4, 'rail'); w.tube([(0, 35.0, 24.9)]+[(0, lerp(35.0, 13.0, t)-3.4*t*(1-t), lerp(24.9, 91.3, t)) for t in (.25, .5, .75)]+[(0, 13.0, 91.3)], .011, 4, 'rail')
