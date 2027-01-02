# Admiral Hipper (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. KMS Admiral Hipper late in the war: eight 20.3 cm in four twins, twelve 10.5 cm in
six, eight single 4 cm, two 3.7 cm twins, two fourfold, six twin and six single 2 cm, four triple banks of 53.3 cm
tubes, three Arados.

Her hull, decks, anchors, rigging and guns' places are here; everything that stands on her deck is hipper_up.py, traced
off the owner's five pictures: each one's camera was solved first, then every height and corner read through two of them.
*Worked out*: the fittings of her walls where no picture shows them. Her kit is her navy's (kriegsmarine.py). What
stands on here that she no longer uses (`hooded`, `raft`, `nightsight`, `post_ball`, `jib`, `fo`) is taken by the
Beowulf, the Frithjof, the Hagen, the Hildebrand, the raiders, the destroyers and the Graf Zeppelin. Everything in
metres: z from her middle, y from her waterline. Her searchlights are the game's own (shared/lampSeats.js), and so is
her catapult's girder."""
from common import *
from hullform import FT
from hipper_lines import L, STATIONS, STERN, M as FEET, F as FR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on
from usn_battleship import side, light_shield
from decks import Deck, lockers
from kriegsmarine import *
import random
import kriegsmarine as km
import bismarck as bk
from bismarck import fit, footband, knees, platform, shield, wall_at, arc_in, capstan
import scharnhorst, panzer                                                              # her navy's kit that is written with them
from panzer import rangetube, hood_, window, span
import royalnavy as rn, hipper_up as up

CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on
X_ = lambda s: 'x+' if s > 0 else 'x-'
D1, D2, D3 = 8.0, 10.05, 12.35                                                          # superstructure deck, the first deck over it, her open bridge
SA, AB, FP, TB = 14.85, 18.95, 23.1, 25.6                                                  # the rafts' stage, the admiral's bridge, the forward stage, the foretop
FL, HS, HR = 16.95, 10.35, 13.2                                                         # her funnel's platform, the hangar's shoulder, its roof
MA = 16.25                                                                              # the lamps' stage on her mainmast

def flak40(b, g):
    "the 4 cm Flak 28, the army's Bofors on a ship's pedestal, behind the tall shield in two leaves her pictures show"
    ty, tz = 1.32, .0; b.lathe([(0, 0), (.72, 0), (.72, .06), (.62, .09), (.56, .34), (0, .34)], ax='y', seg=32, mat='grey'); b.bolts(16, .67, 0, .06, 0, r=.02); o = [(1.05, .7), (1.05, -.9), (.5, -1.15), (-.5, -1.15), (-1.05, -.9), (-1.05, .7)]; b.prism(o[::-1], .34, .4, 'dark')
    for q in (1, -1):
        c = [(-.45, .4), (.4, .4), (.2, ty+.16), (-.2, ty+.16)]; b.side(c, .07, q*.26, mat='grey'); b.cyl(.13, .1, q*.32, ty, tz, 'x', 18, .012, 'grey'); n = lambda y: lerp(1.0, .42, (y-.1)/1.9)
        for x0, x1, y0, y1 in ((.17, .74, .1, 2.0), (.74, .9, .1, 1.05), (.9, 1.1, .1, 1.9), (.74, .9, 1.72, 1.9)): v = [(q*x, y, n(y)+e) for e in (0, .035) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]; b.add(v, f if q > 0 else [t[::-1] for t in f], 'grey')
        b.beam((q*.6, .4, .3), (q*.6, 1.5, n(1.5)), .04, .05, 'grey'); b.beam((q*1.0, .4, .3), (q*1.0, 1.4, n(1.4)), .04, .05, 'grey'); b.rod((q*.78, .4, -.4), (q*.78, .78, -.4), .04, 8, 'grey'); b.box(.36, .07, .34, q*.78, .82, -.4, .025, 'canvas'); b.box(.34, .3, .05, q*.78, 1.05, -.58, .02, 'canvas')
    g.cyl(.09, .56, 0, ty, tz, 'x', 16, .01, 'grey'); g.box(.3, .1, .7, 0, ty-.2, tz-.2, .02, 'grey'); rn.bofors_(g, 0, ty, tz); return ty, tz


def grey_(f, top=None):
    "one of her navy's mountings in her own light grey instead of slate, its roof in the dark of her decks above `top`"
    def made(b, g):
        keep, km.slate = km.slate, lambda *p: None
        try: r = f(b, g)
        finally: km.slate = keep
        if top: topcoat(b, top)
        return r
    return made


# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = {**km.KINDS, **up.KINDS_, 'aa40': (up.outside(flak40), 1), **{k: (up.outside(grey_(km.KINDS[k][0], t)) if k == 'dp105' else grey_(km.KINDS[k][0], t), km.KINDS[k][1]) for k, t in (('dp105', 0), ('aa37d', 0), ('aa20q', 0), ('aa20z', 0), ('aa20', 0), ('tt3g', 0))}}
TT = [(60.35, 6.12), (50.1, 8.52), (-51.1, 8.5), (-61.5, 6.1)]
S10 = [(x, z, None if i == 1 else up.d1(x, z), a) for i, ((x, z), a) in enumerate(zip(up.S10, (0, pi, pi)))]
S40 = [(6.35, 34.9, up.D2+.06, .3), (6.45, 42.6, up.d1(0, 42.6), .5), (5.15, -44.4, up.d1(0, -44), 2.7)]                     # the single 4 cm, as her pictures show them
S40C = (0, 27.7, up.FP+.06, 0); ZB = 82.3
S4 = (4.55, -28.1, up.E2+.59, pi/2), (2.95, -41.1, up.E2, 2.6)                                                                     # to port the fourfold 2 cm, to starboard the 3.7 cm twins
S2Z = [(3.35, 20.6, up.TB+.05, pi/2), (1.35, 3.7, up.FL+.05, 2.8), (2.72, -32.9, up.E3+.05, pi/2)]
S2 = [(6.5, -41.9, up.d1(0, -42), 2.1), (3.6, -90.6, None, 2.9), (2.75, -95.2, None, 2.9)]
TUBES = [(8.78, 21.0), (8.7, -20.85)]


def seats():
    S = [('t20h' if i in (1, 2) else 't20ha', f'Turret_{i+1}', 0, y, z, 0 if z > 0 else pi) for i, (z, y) in enumerate(TT)]; x, z, v, a = S40C; S += [('aa40', 'Flak40_C1', x, v, z, a), ('aa40', 'Flak40_C2', 0, on(0, ZB)+.04, ZB, 0)]
    for sg, s in ((1, 'P'), (-1, 'S')):
        for i, (x, z, v, a) in enumerate(S10): S.append(('dp105', f'Ten_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.42, z, a if i else sg*.06))
        for i, (x, z, v, a) in enumerate(S40): S.append(('aa40', f'Flak40_{s}{i+1}', sg*x, v, z, sg*a))
        for i, (x, z, v, a) in enumerate(S4): S.append(('aa20q' if sg > 0 else 'aa37d', f'{"Vierling" if sg > 0 else "Flak37"}_{s}{i+1}', sg*x, v+.06, z, sg*a))
        for i, (x, z, v, a) in enumerate(S2Z): S.append(('aa20z', f'Zwilling_{s}{i+1}', sg*x, v, z, sg*a))
        for i, (x, z, v, a) in enumerate(S2): S.append(('aa20', f'Flak20_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.03, z, sg*a))
        for i, (x, z) in enumerate(TUBES): S.append(('tt3g', f'Tubes_{s}{i+1}', sg*x, on(x, z)+.12, z, 0))
    return S


SEATS = seats()
SHEET = {'main': ['t20ha', 't20h'], 'sec': ['dp105'], 'names': ['Anton', 'Bruno', 'Caesar', 'Dora'], 'aa': [
    ('aa40', '4 cm Flak 28', 40, .5, 3500, 'bofors', (-.1, 1.571), ['Her eight single 4 cm: on her forecastle, either side of her bridge, in the pockets in its shoulders,', 'on the stage before her tower and before Caesar.']),
    ('aa37d', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Two 3.7 cm twins, to starboard of her after house; its port side has the fourfold 2 cm in their places.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .1, 1900, 'aa20q', (-.17, 1.571), ['Two fourfold 2 cm, to port of her after house.']),
    ('aa20z', '2 cm C/38 twin', 20, .12, 1900, 'aa2', (-.17, 1.571), ['Six 2 cm twins: on her foretop, at the after end of her funnel\'s platform and round her after tower.']),
    ('aa20', '2 cm C/38', 20, .12, 1900, 'aa1', (-.192, 1.571), ['And six single, abreast Caesar and right aft.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 18, -2), 6.3), 'bow': ((84, 30, 168), (0, 8, 28), 32), 'quarter': ((-86, 36, -172), (0, 8, -28), 32), 'port': ((310, 18, 0), (0, 11, 0), 40), 'stbd': ((-310, 18, 0), (0, 11, 0), 40), 'top': ((0, 310, 0), (0, 0, .01), 40),
         'bridge': ((32, 26, 66), (0, 15, 28), 40), 'towr': ((20, 32, 52), (0, 22, 22), 36), 'towr2': ((-20, 34, 2), (0, 20, 22), 42), 'fun': ((26, 26, -6), (0, 16, 10), 44), 'mid': ((40, 24, 2), (0, 9, -8), 50), 'side': ((52, 9, 8), (8, 8, 8), 48), 'after': ((26, 24, -62), (0, 12, -28), 44), 'after2': ((-24, 26, 2), (0, 13, -24), 46), 'step': ((26, 16, -76), (0, 7, -50), 44),
         'fcsl': ((22, 20, 104), (0, 7, 72), 42), 'bow2': ((22, 8, 134), (0, 5, 92), 36), 'stern': ((26, 16, -128), (0, 4, -88), 38), 'qdk': ((-18, 18, -112), (0, 6, -80), 44), 'under': ((36, -16, -128), (0, -5, -82), 32), 'low': ((30, 7, 52), (4, 12, 30), 46)}
LAMPS = []
FACE_EACH = (4.5, 50, -105, 105, 12)


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, camber=CAM, across=12, paint=lambda z: 'wood' if z < 90 else 'deck'); H.crease = 40; out.append(H)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t20c34': 28, 't20c34a': 28, 'dp105': 30})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(3.9*m, FR(-56.0), 2.3*m, 5.6*m, FR(-77.6), 2.75*m, ((FR(-75.8), 2.3*m, 4.5*m),), 9.6)])
    Y = -5.3; K.tube([Vector((0, Y, -66.0)), Vector((0, Y, -81.6))], .22, 18, 'hull'); K.lathe([(.76, 0), (.72, 3.0), (.56, 6.5), (.4, 9.0), (0, 9.0)], 0, Y, -66.4, '-z', 26, 'hull')
    K.tube([(0, Y, -78.6), (0, Y, -78.8), (0, Y, -80.6), (0, Y, -80.8)], .4, 18, 'hull'); R = []
    for z in [lerp(-66.5, -80.0, i/14) for i in range(15)]: t = (z+66.5)/-13.5; w = .34*max(0, 1-t)**.6+.06; h = L.y(L.foot(FR(z)))+.25; R.append([(w, Y, z), (w*1.1, h, z), (-w*1.1, h, z), (-w, Y, z)])
    K.loft(R, 'hull')
    rudder(K, [(-5.75, -85.0), (-4.0, -84.6), (-1.6, -84.4)], [(-5.75, -90.2), (-4.0, -90.7), (-1.5, -90.8)], .8, x=0); K.lathe([(.44, -2.9), (.44, -1.3)], 0, 0, -86.2, 'y', 20, 'hull')
    bilge_keel(K, L, -30, 32, y=lambda z: -6.15+.0011*abs(z)**1.7, d=.75)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y, L.z(L.stem((y+7.2)/FT))+.02) for y in [lerp(-6.6, 8.1, i/22) for i in range(23)]], .09, 8, 'hull'); zz = [lerp(-102.4, 102.0, i/130) for i in range(131)]
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), L.sheer(z)+.012, z) for z in zz], .055, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.045, z) for z in zz[2:-2]], 1, mat='grey', sq=(.055, .09))
        q = [(sg*(L.half(z, 2.75)+.02), 2.75, z) for z in [lerp(-62, 62, i/60) for i in range(61)]]; F.tube(q, 1, mat='grey', sq=(.12, .1))                       # the head of her belt
        q = [(sg*(L.half(z, v)+.03), v, z) for z, v in [(lerp(62, 90, i/24), 2.75+1.4*(i/24)**1.6) for i in range(25)]]; F.tube(q, 1, mat='grey', sq=(.1, .1))
        for z0, z1, n, v in ((-97, 84, 74, 3.95), (-94, -62, 12, 1.95), (64, 88, 9, 2.2)): [up.hull_port(F, L, sg, z, L.sheer(z)-5.6+v, .16) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (76, 34, 20, -36, -76):
            v = .7
            while v < L.sheer(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for z0, z1 in ((-82, -90), (46, 36)): v = 3.2; q = [(sg*(L.half(z, v)+.22), v, z) for z in [lerp(z0, z1, i/6) for i in range(7)]]; F.tube(q, .12, 10, 'wood'); [F.cube(.38, .11, .15, a-sg*.12, b-.16, c, 'grey') for a, b, c in q[::3]]
        for z in range(-86, 88, 12): F.tube([(sg*(L.half(z, 4.4)-.05), 4.4, z), (sg*(L.half(z, 4.4)+.1), 4.3, z), (sg*(L.half(z, 2.9)+.1), 2.9, z)], .045, 6, 'grey')
        z0, z1 = -36.5, -43.5; z = -40; x, v = sg*(ME(z)+.5), 4.9; F.stairs((x, v-.05, z0), (x, v+.03, z1), .85); [F.beam((sg*(ME(e)-.3), v-.18, e), (x+sg*.44, v-.14, e), .09, .11, 'grey') for e in (z0-.5, z, z1+.5)]
        # her anchors, lying in the scoops let into the deck's edge: the shank along the deck, the crown hung over her side, rust run down under it
        z = 93.6; v = L.sheer(z); x = L.half(z, v-.3); a = math.atan2(L.half(z-.6, v-.3)-L.half(z+.6, v-.3), 1.2); b = math.atan2(L.half(z, v-.1)-L.half(z, v-1.3), 1.2)
        with F.at(T(sg*(x+.02), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
            n = 12; A_ = [(1.15*math.cos(t), .04-1.25*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]; F.loft([[(u, w, -.02) for u, w in A_], [(u*1.04, w*1.04, .07) for u, w in A_], [(u*.94, w*.94, .09) for u, w in A_]], 'grey', caps=False); F.plate([(u*.96, w*.96) for u, w in A_][::-1], .05, c=0, mat='dark')
            F.box(1.5, .42, .42, 0, -.28, .3, .08, 'grey'); [F.side([(.12, -.3), (.5, -.3), (.42, .5), (.24, .95), (.12, .5)], .26, q*.56, mat='grey') for q in (-1, 1)]; F.beam((0, -.2, .28), (0, .3, .1), .26, .24, 'grey'); F.beam((0, .3, .1), (-sg*.9, .34, -1.9), .24, .2, 'grey')
            F.tube([(0, -1.2, .1), (0, -1.7, .05)], .12, 6, 'dark') if False else None
        [F.box(.1, .75, .55, sg*(ME(91.0)-.5), on(ME(91)-.5, 91)+.6, 91.2-q*.8, .02, 'grey') for q in (0, 1)]; F.box(.06, .5, .4, sg*(ME(91.0)-.44), on(ME(91)-.5, 91)+.62, 90.4, .02, 'red' if sg > 0 else 'dark')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); X, Z = 2.3, 72.6
    for sg in (1, -1):
        h, w = (sg*2.4, 91.6), (sg*X, Z+1.3); n = 28; F.cable([(lerp(h[0], w[0], i/n), on(2.4, lerp(h[1], w[1], i/n))+.13, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*(X-.4), on(2.3, Z-1.4)+.28, Z-1.4), (sg*1.7, on(1.7, Z-2.4)+.2, Z-2.7)], .09)
        F.cable([(lerp(sg*(ME(92.2)-.25), h[0], i/3), on(3, 92)+.15, 92.0-.1*i) for i in range(4)], .09); F.lathe([(.56, 0), (.56, .15), (.4, .28), (.26, .28), (.26, .02), (0, .02)], sg*1.7, on(1.7, Z-3.0), Z-3.0, 'y', 24, 'grey'); capstan(F, sg*X, Z, .88); v = on(X, Z); F.lathe([(.74, .3), (.74, .98), (.8, 1.0), (.8, 1.08), (0, 1.1)], sg*X, v, Z, 'y', 32, 'white'); [F.cube(.16, .6, .03, sg*X+.745*math.sin(t), v+.64, Z+.745*math.cos(t), 'red' if sg > 0 else 'dark', RY(t)) for t in [2*pi*k/12 for k in range(12)]]
        for z in (89.6, 86.0, 80.4): xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.46, .3, .9, xx, on(2.4, z)+.17, z, .04, 'grey'); F.beam((xx, on(2.4, z)+.28, z), (xx, on(2.4, z)+.6, z-.36), .07, .07, 'dark')
        for z, x in ((83.6, 1.1), (70.4, 4.6)): F.lathe([(.13, 0), (.1, .75), (0, .77)], sg*x, on(x, z), z, 'y', 12, 'grey'); F.handwheel(.28, sg*x, on(x, z)+.86, z, ax='y', mat='dark', knob=False)
        for z, x, r, hh in ((95.4, 1.0, .28, .85), (78.6, 3.6, .42, 1.05), (74.8, 4.9, .45, 1.1), (68.0, 6.0, .4, 1.0), (57.2, 7.4, .42, 1.05), (64.6, 3.4, .38, .95), (87.0, .9, .28, .8), (53.2, 7.9, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        hatch(F, sg*4.0, on(4, 69.0), 68.6, 1.0, 1.4); hatch(F, sg*6.2, on(6.2, 60.0), 62.0, 1.0, 1.4); paravane_(F, sg*7.0, on(7, 54.6)+.56, 55.2, 0.0); F.locker(sg*5.4, on(5.4, 64.6), 65.2, 1.4, .9, .55, sg*pi/2, 'grey')
        cable_drum(F, sg*5.6, on(5.6, 70.6), 71.4, .3*sg, .6, .95)
    # her breakwaters: a wedge of plate before Anton, its knees behind it
    q = [(7.6, 66.6), (5.2, 67.8), (2.6, 69.1), (0, 70.4)]; q = q+[(-a, b) for a, b in q[:-1][::-1]]; top = lambda a, b: on(a, b)+1.2-.03*abs(a); F.wall(q, lambda a, b: on(a, b)-.05, top, .055); F.tube([(a, top(a, b), b) for a, b in q], .05, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.14, .38, .62, .86): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, on(x, z), z-.05)); F.side([(0, 0), (0, .9), (-.11, .9), (-.85, .06), (-.85, 0)], .045, 0, mat='grey'); F.pop()
    F.lathe([(.95, -.05), (.95, .04), (0, .04)], 0, on(0, ZB), ZB, 'y', 32, 'grey')
    a = 102.3; b = on(0, a); F.tube([(0, b-.05, a), (0, b+5.9, a+.45)], .05, 8, 'grey'); [F.rod((q*.45, b-.1, a-1.9), (0, b+2.2, a+.15), .035, 6, 'grey') for q in (-1, 1)]; F.lathe([(.075, 0), (.075, .08), (0, .12)], 0, b+5.9, a+.45, 'y', 10, 'grey')
    K_.lines(F, FR(47.6), FR(101.0), 1.7); K_.gear(F, [FR(z) for z in (97.4, 87, 75, 61, 50)], [FR(z) for z in (94.2, 77, 58.6, 48.8)])


# her upperworks are hipper_up.py  ------------------------------------------------------------


# ---- her bridge: the wedge of the forward house, the open bridge overhanging it, the conning tower --------------------------------


def hooded(p, x, y, z, yaw=0.0, r=1.05):
    """A director under its round-topped hood of plate in a railed tub: the hood on its turntable, the flap over the sights, the glasses' ends."""
    with p.at(T(x, y, z) @ RY(yaw)):
        shield(p, ring_of(0, 0, r, n=26), -.06, .7, closed=True, every=.8); p.lathe([(.72, 0), (.72, .08), (.6, .14), (.6, .3), (0, .3)], ax='y', seg=30, mat='smooth')
        o = [(-.92, .3), (.86, .3), (.92, .75), (.86, 1.3), (.66, 1.62), (.3, 1.76), (-.4, 1.76), (-.74, 1.62), (-.92, 1.3)]; p.loft([[(X, v, w) for w, v in o] for X in (-.84, .84)], 'smooth'); [p.tube([(X, v, w) for w, v in o[1:]], .025, 5, 'grey') for X in (-.85, -.3, .3, .85)]
        p.box(1.2, .36, .08, 0, 1.12, .92, .03, 'grey'); p.cube(1.02, .2, .02, 0, 1.12, .97, 'glass'); p.cube(1.3, .04, .24, 0, 1.34, 1.0, 'grey')
        for q in (-1, 1): p.lathe([(.17, 0), (.17, .3), (.21, .32), (.21, .48), (0, .5)], q*.84, 1.12, .3, 'x' if q > 0 else '-x', 16, 'smooth'); p.cube(.1, .14, .02, q*1.24, 1.12, .52, 'glass'); [p.cube(.05, .1, .05, q*.86, v, -.3, 'dark') for v in (.6, 1.2)]
        p.push(T(0, .34, -.92) @ RY(pi)); p.door(0, 0, 0, 'z+', .6, 1.05); p.pop(); p.lathe([(.09, 0), (.09, .16), (.14, .18), (.14, .24), (0, .26)], .4, 1.76, -.2, 'y', 12, 'grey')


# ---- her tower ---------------------------------------------------------------------------------------------------------------------
ST = [(1.42, 20.5), (1.42, 24.7), (1.18, 25.5), (.66, 26.05), (0, 26.2)]                             # the shaft: flat sides, a round front
PA = [(1.0, 18.0), (2.3, 18.35), (2.75, 19.2), (2.75, 23.2)]                                          # the gallery of the admiral's bridge
AH = [(2.7, 23.0), (2.7, 26.0), (2.05, 27.4), (0, 27.75)]
PF = [(1.42, 24.4), (2.25, 25.6), (2.4, 27.2), (2.1, 29.2), (1.2, 30.7), (0, 31.3)]
PT = [(3.2, 19.7), (4.0, 20.3), (4.35, 21.4), (4.35, 24.6), (3.95, 26.0), (3.0, 26.7), (0, 26.95)]


def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 24; rng = random.Random(37); ring = lambda v, k=1.0: [(x*k, v, 23.2+(z-23.2)*k) for x, z in mirror(ST)]
    # the house at her foot, its flat roof the rafts' stage and the walk round the shaft
    h = [(3.0, 21.3), (3.0, 27.0), (2.2, 28.0), (0, 28.05)]; S1 = 15.0; B.prism(mirror(h), D3-.02, S1-.06, 'grey', bottom=False, top=False); footband(B, mirror(h), D3); [B.tube([(x*1.003, v, z) for x, z in mirror(h)], .024, 4, 'grey', closed=True) for v in (13.4, 14.4)]; fit(B, h, D3, S1-.1, [(0, .12, 's'), (0, .34, 'd'), (0, .58, 'g'), (0, .84, 's'), (1, .5, 's')]); deck_plate(B, mirror([(3.15, 21.1), (3.15, 27.1), (2.3, 28.2), (0, 28.25)]), S1, .1)
    for x in (-1.35, -.45, .45, 1.35): B.push(T(x, 14.05, 28.05)); window(B, .62, .5); B.pop()
    for sg in (1, -1):
        B.push(wall_at(B, 14.05, h, 1, .5, sg)); window(B, .56, .46) if False else None; B.pop(); lines_on(B, side([(3.05, 21.2), (3.05, 27.05), (2.25, 28.1), (.4, 28.15)], sg), S1, every=1.1)
        B.rungs(sg*3.0, D3+.3, S1-.1, 26.4, X_(sg), .4, .33, .12); jbox(B, sg*3.02, 14.0, 24.7, sg*pi/2, .3, .4, .6, 3)
    # the after stage: her rafts, on a foot that sweeps in to the shaft
    q = [(1.42, 20.6), (2.7, 20.6), (2.7, 17.9), (0, 17.75)]; deck_plate(B, mirror(q), SA, .1); m = [(2.65, 20.55), (2.65, 17.95), (-2.65, 17.95), (-2.65, 20.55)]; shield(B, m, SA-.1, SA+.95, every=1.1); B.loft([[(x, SA-.1, z) for x, z in ((2.65, 20.6), (2.65, 18.0), (-2.65, 18.0), (-2.65, 20.6))], [(x, SA-.9, z) for x, z in ((1.9, 21.2), (1.9, 19.8), (-1.9, 19.8), (-1.9, 21.2))], [(x, D3+.02, z) for x, z in ((1.42, 21.35), (1.42, 20.95), (-1.42, 20.95), (-1.42, 21.35))]], 'grey', caps=False)
    for sg in (1, -1):
        for k in range(2): raft(B, sg*1.75, SA+.04+.4*k, 19.0, 1.4, 1.5)
    # the shaft itself, its plates' laps, its rivets, pipes and ladders
    B.loft([ring(D3), ring(TB-1.8), ring(TB, .98)], 'grey'); [B.tube(ring(v, 1.003), .022, 4, 'grey', closed=True) for v in (16.6, 18.2, 21.6, 22.8, 24.0)]
    for sg in (1, -1):
        for z in (21.4, 23.0, 24.6): [B.lathe([(.016, 0), (0, .018)], sg*1.42, v, z, 'x' if sg > 0 else '-x', 5, 'grey') for v in [S1+.3+.3*k for k in range(33)] if not AB-.6 < v < 21.6]
        for z, v in ((22.2, 17.4), (24.0, 17.4), (21.4, 22.4), (23.8, 22.4), (22.6, 24.4)): B.port(sg*1.42, v, z, X_(sg), .15)
        B.push(T(sg*1.42, S1+.1, 23.1) @ RY(sg*pi/2)); B.door(0, 0, 0, 'z+', .64, 1.6); B.pop(); B.push(T(sg*1.42, 21.45, 22.0) @ RY(sg*pi/2)); B.door(0, 0, 0, 'z+', .6, 1.45); B.pop()
        for z, r_ in ((20.9, .07), (21.12, .045), (25.0, .05)): B.tube([(sg*(1.44+r_), S1+.1, z), (sg*(1.44+r_), TB-1.5, z)], r_, 7, 'grey'); [B.cube(.12, .06, r_*2+.1, sg*1.46, v, z, 'grey') for v in (16.2, 18.0, 22.0, 23.4)]
        B.rungs(sg*.6, D3+.4, AB-.2, 20.5, 'z-', .4, .34, .13); jbox(B, sg*1.42, 16.6, 21.9, sg*pi/2, .26, .34, .6, 2)
    # a hooded director on the front of the shaft: its tub on a dished bracket over the bridge
    z = 28.7; v = 16.75; B.loft([[(x, v, zz) for x, zz in ((1.05, 26.0), (1.1, 28.7), (.6, 29.7), (-.6, 29.7), (-1.1, 28.7), (-1.05, 26.0))], [(x, v-.75, zz) for x, zz in ((.8, 26.0), (.7, 28.0), (.4, 28.6), (-.4, 28.6), (-.7, 28.0), (-.8, 26.0))], [(x, v-1.45, zz) for x, zz in ((.5, 26.0), (.3, 26.5), (.2, 26.6), (-.2, 26.6), (-.3, 26.5), (-.5, 26.0))]], 'grey'); hooded(B, 0, v+.06, z, 0.0, 1.12); lines_on(B, [(1.05, 27.6), (1.05, 26.2)], v, every=.9); lines_on(B, [(-1.05, 27.6), (-1.05, 26.2)], v, every=.9)
    # her admiral's bridge: the gallery round the shaft, the windowed house at the front of it, its sights on their arms
    g = PA+[(2.7, 23.4)]; o = mirror(g); deck_plate(B, o, AB, .1); shield(B, [(x, z) for x, z in PA[::-1]]+[(-x, z) for x, z in PA], AB-.3, AB+1.3, every=.95); windscreen(B, [(2.75, 23.2), (2.75, 19.2), (2.3, 18.35)], AB+1.3, .15, .26)
    B.loft([[(x*.98, AB-.3, z) for x, z in mirror(PA)], [(x*.62, AB-1.35, 21.6+(z-21.6)*.62) for x, z in mirror(PA)]], 'grey', caps=False)
    W0_, W1_ = AB-.5, AB+2.25; H_ = mirror(AH); B.prism(H_, W0_, W1_, 'grey', top=False); deck_plate(B, mirror([(2.8, 22.85), (2.85, 26.1), (2.15, 27.6), (0, 27.95)]), W1_+.05, .09); [B.tube([(x*1.003, u, z+.01) for x, z in H_], .028, 5, 'grey', closed=True) for u in (W0_, AB+.95)]; B.loft([[(x*k, u, 24.6+(z-24.6)*k) for x, z in H_] for u, k in ((W0_-.6, .6), (W0_, .97))], 'grey')
    for i, n in ((0, 3), (1, 2), (2, 3)):
        for k in range(n):
            for sg in (1, -1):
                t = (k+.5)/n if i != 2 else 1-(k+.5)/n*.97
                with B.at(wall_at(B, AB+1.55, AH, i, t, sg)): B.box(.6, .72, .05, 0, 0, .01, .02, 'grey'); B.cube(.46, .56, .03, 0, 0, .03, 'glass'); B.cube(.68, .04, .18, 0, .4, .09, 'grey'); B.lathe([(.15, .046), (.13, .062), (0, .062)], 0, .03, 0, 'z', 16, 'glass') if k % 2 else B.cube(.46, .03, .03, 0, 0, .05, 'grey')
    q_ = [(2.75, 24.6), (2.75, 26.05), (2.08, 27.5), (0, 27.85)]; q_ = q_+[(-a, b) for a, b in q_[:-1][::-1]]; lines_on(B, q_, W1_+.05, h=.75, wires=2, every=.95)
    for sg in (1, -1):
        B.box(1.0, 1.0, 1.7, sg*3.15, AB+.9, 23.55, .05, 'grey'); B.beam((sg*3.6, AB+.95, 23.55), (sg*4.05, AB+.95, 23.55), .5, .5, 'grey'); nightsight(B, sg*4.55, AB+.95, 23.55, sg); bracket(B, (sg*2.6, 23.55), (sg*3.55, 23.55), AB+.4, .8, .06)
        for x, z, a in ((2.3, 21.0, pi/2), (2.0, 19.1, 2.3)): target_post(B, sg*x, AB, z, sg*a)
        voicepipes(B, sg*2.55, AB, 22.4, sg*-pi/2, 2); phone(B, sg*2.68, AB+.7, 20.0, sg*-pi/2); duckboard(B, sg*2.1, AB, 21.4, .8, 2.0); lookout(B, sg*1.9, AB, 20.0, sg*1.9) if False else None; speaker(B, sg*1.5, AB+1.9, 21.0, sg*pi/2); mushroom(B, sg*1.6, W1_+.05, 25.0, .18, .45)
        for z in (19.6, 21.6): bracket(B, (sg*1.42, z), (sg*2.7, z), AB-.12, 1.1, .05)
    # the forward stage high on the shaft, a boat-shaped screen of plate with one 2 cm in its bows
    o = mirror(PF); deck_plate(B, o, FP, .1); f = PF+[(-a, b) for a, b in PF[:-1][::-1]]; shield(B, f, FP-.45, FP+1.0, every=.95); windscreen(B, [(a, b) for a, b in f if b > 27], FP+1.0, .15, .26); B.tube([(a, FP-.45, b) for a, b in f], .035, 5, 'grey'); lo = [(a*.985, b) for a, b in f]; B.loft([[(a, FP-.42, b) for a, b in lo], [(a*.6, FP-1.05, 25.6+(b-25.6)*.52) for a, b in lo], [(a*.3, FP-2.2, 25.6+(b-25.6)*.14) for a, b in lo]], 'grey')
    B.lathe([(.55, -.02), (.55, .03), (0, .03)], 0, FP, 28.75, 'y', 28, 'grey'); [ready_box(B, q*1.75, FP, 26.4, .7, .6, .36, q*pi/2) for q in (-1, 1)]; [target_post(B, q*1.7, FP, 28.0, q*.9) for q in (-1, 1)]
    # her foretop: a broad platform on a dished foot, screened right round, two fourfold 2 cm on it
    platform(B, PT, TB, 1.3, 24.0); m = mirror(PT); B.loft([[(x*.99, TB-.3, z) for x, z in m], [(x*.7, TB-.75, 23.2+(z-23.2)*.72) for x, z in m], [(x*.36, TB-1.75, 23.2+(z-23.2)*.86 if abs(z-23.2) < 1 else 23.2+(z-23.2)*.8) for x, z in m]], 'grey', caps=False)
    for sg in (1, -1):
        for z in (20.8, 22.4, 24.0): bracket(B, (sg*1.42, z), (sg*4.1, z), TB-.12, 1.35, .06)
        B.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*2.75, TB, 21.7, 'y', 32, 'grey'); target_post(B, sg*3.5, TB, 24.9, sg*1.0); target_post(B, sg*2.0, TB, 26.2, sg*.3); voicepipes(B, sg*3.8, TB, 23.6, sg*-pi/2, 2); phone(B, sg*4.28, TB+.6, 22.9, sg*-pi/2); lookout(B, sg*3.1, TB, 25.7, sg*.6); ready_box(B, sg*1.2, TB, 20.2, .7, .6, .36, 0)
        # her signal yards at its foot, the spreaders of her aerials
        for v, z, x0, x1 in ((TB-.1, 20.4, 4.0, 7.4), (AB+.6, 19.0, 2.75, 5.6)):
            B.tube([(sg*x0, v, z), (sg*lerp(x0, x1, .5), v+.02, z), (sg*x1, v+.06, z)], .065, 8, 'grey'); B.rod((sg*lerp(x0, x1, .72), v, z), (sg*(x0-.3), v-.9, z), .035, 6, 'grey'); [B.box(.05, .12, .05, sg*lerp(x0, x1, k), v-.12, z, .01, 'dark') for k in (.3, .45, .6, .75, .95)]; B.lathe([(.07, 0), (.07, .05), (.055, .06), (.055, .22), (.07, .23), (0, .29)], sg*(x1-.08), v+.09, z, 'y', 9, 'glass')
        B.tube([(sg*2.6, TB+1.0, 26.6), (sg*3.9, TB+1.3, 28.8)], .035, 6, 'grey')
    # over it the drum of her main director, the 7 m hood on it, her radar's cabin and its mattress over that
    zc = 23.3; T1 = TB+1.75; g = [(1.0, 21.9), (1.65, 22.6), (1.65, 24.0), (1.0, 24.7)]; r2 = lambda k, v: [(x*k, v, zc+(z-zc)*k) for x, z in mirror(g)]; B.loft([r2(1, TB), r2(1, T1-.2), r2(.92, T1), r2(.6, T1+.05)], 'grey'); B.tube(r2(1.004, T1-.2), .03, 5, 'grey', closed=True); footband(B, mirror(g), TB); B.push(T(0, TB+.12, 21.9) @ RY(pi)); B.door(0, 0, 0, 'z+', .6, 1.35); B.pop()
    for sg in (1, -1): B.port(sg*1.65, TB+1.1, zc, X_(sg), .14)
    B.lathe([(1.62, 0), (1.5, .1), (1.5, .4), (0, .4)], 0, T1, zc, 'y', 44, 'grey'); cupola(B, 0, T1+.35, zc, 3.7, False); y = T1+.35+2.5; o = mirror([(1.15, zc-1.2), (1.15, zc+.7), (.8, zc+1.1)]); B.prism(o, y, y+2.55, 'smooth', bottom=False); deck_plate(B, [(a*1.04, zc+(b-zc)*1.04) for a, b in o], y+2.6, .07); [B.tube([(a*1.004, u, b) for a, b in o], .025, 5, 'grey', closed=True) for u in (y+.12, y+.95, y+1.8, y+2.48)]
    mattress(B, 0, y+1.35, zc+1.55, 3.9, 1.95); [B.beam((q*.9, y+u, zc+.8), (q*.9, y+u, zc+1.5), .08, .1, 'grey') for q in (-1, 1) for u in (.7, 2.0)]; B.push(T(0, y+.12, zc-1.2) @ RY(pi)); B.door(0, 0, 0, 'z+', .58, 1.35); B.pop(); mattress(B, 0, y+1.4, zc-1.55, 1.9, 1.2, pi); [B.beam((q*.5, y+u, zc-1.2), (q*.5, y+u, zc-1.5), .06, .07, 'grey') for q in (-1, 1) for u in (1.1, 1.8)]
    for q in (-1, 1): B.rungs(q*1.15, y+.2, y+2.5, zc-.5, X_(q), .38, .3, .11); jbox(B, q*1.15, y+1.2, zc+.3, q*pi/2, .24, .32, .5, 2); lines_on(B, [(q*1.05, zc+.6), (q*1.05, zc-1.1), (q*.1, zc-1.1)], y+2.63, h=.7, wires=2, every=.85)
    B.lathe([(.16, 0), (.16, .08), (.09, .12), (.08, .9), (.28, .95), (.28, 1.0), (.05, 1.02), (.05, 1.6), (0, 1.65)], 0, y+2.6, zc+.2, 'y', 14, 'grey'); LAMPS.append((0, S1+.02, 27.3, 0)) if False else None
    # the balls of her flak directors on their tall flared posts, either side of the shaft
    for sg in (1, -1): post_ball(B, sg*5.05, 23.35, D1, 13.0, 1.92, rng, sg)
    # her foremast, a pole close abaft the tower, stepped on the first deck
    zp = 18.9; deck_plate(B, mirror([(4.35, 21.65), (4.35, 17.0), (0, 17.0)]), D2, .1); lines_on(B, [(4.2, 17.08), (-4.2, 17.08)], D2, every=1.2); hh = mirror([(2.4, 17.6), (2.4, 21.6)]); B.prism(hh, D1-.01, D2-.05, 'grey', bottom=False, top=False); footband(B, hh, D1); fit(B, [(2.4, 21.6), (2.4, 17.6)], D1, D2-.1, [(0, .25, 's'), (0, .55, 'd'), (0, .85, 's')])
    pole(B, (0, D2, zp), (0, 40.6, zp), table([(D2, .28), (22, .24), (30, .17), (36, .11), (40.6, .05)]), 18); B.lathe([(.55, 0), (.55, .08), (.36, .16), (.33, .5), (0, .5)], 0, D2, zp, 'y', 24, 'grey') if False else None
    for q in (-1, 1): B.tube([(q*1.1, TB-.2, 20.2), (q*.14, TB-.3, zp+.1)], .07, 8, 'grey'); B.tube([(q*.9, AB, 18.4), (q*.14, AB-.1, zp-.1)], .06, 8, 'grey') if False else None
    yard_on(B, 34.6, zp-.1, 2.8, .055); B.rungs(0, TB, 36.0, zp-.17, 'z-', .34, .34, .12); [B.lathe([(.26, -.06), (.3, -.05), (.3, .05), (.26, .06)], 0, v, zp, 'y', 18, 'grey') for v in (14.0, 17.4, 21.4)]


def raft(p, x, y, z, w, l):
    """A float of her life rafts: the canvas-covered ring, its lashings and the grating slung in it."""
    r = .19; o = rrect(-w/2+r, -l/2+r, w/2-r, l/2-r, .28, 5); q = [(x+a, y+r, z+b) for a, b in o]; p.tube(q, r, 10, 'canvas', closed=True)
    for a, b in ((-w*.28, 0), (0, 0), (w*.28, 0)): p.cube(.1, .03, l-.3, x+a, y+.06, z, 'wood')
    for t in range(0, len(o), 3): a, b = o[t]; p.push(T(x+a, y+r, z+b) @ RY(math.atan2(a, b))); p.ring(r+.012, .012, 0, 0, 0, 'x', 12, 4, 'rail'); p.pop()


def nightsight(p, x, y, z, sg):
    """The twin big glasses of her torpedo officers: two eight-sided barrels side by side on a cradle."""
    with p.at(T(x, y, z)):
        p.box(1.7, .16, .5, 0, -.42, 0, .03, 'grey'); p.lathe([(.2, -.9), (.16, -.8), (.14, -.5)], 0, 0, 0, 'y', 16, 'grey')
        for q in (-.45, .45): p.lathe([(0, -.55), (.24, -.55), (.24, -.4), (.3, -.3), (.36, .2), (.36, .5), (.3, .5), (.28, .4), (0, .4)], q, 0, 0, 'z', 8, 'grey'); p.lathe([(.27, .42), (0, .44)], q, 0, 0, 'z', 16, 'glass'); p.ring(.365, .02, q, 0, .1, 'z', 16, 4, 'dark')


def post_ball(p, x, z, y0, y1, r, rng, sg):
    """A flak director's ball on its tall post, flared to carry it."""
    a = 1.3; p.lathe([(a, y0-.02), (a, y1-.4), (a+.12, y1+.2), (a+.34, y1+.8), (r-.08, y1+1.35), (r-.08, y1+1.5), (0, y1+1.5)], x, 0, z, 'y', 44, 'grey'); [p.tube([(x+(a+.006)*math.cos(q), v, z+(a+.006)*math.sin(q)) for q in [2*pi*k/36 for k in range(36)]], .02, 4, 'grey', closed=True) for v in (y0+.06, y0+1.9, y0+3.6)]
    sphere(p, x, y1+1.48, z, r, 0, 1.3, 1.1); tower_gear(p, x, z, a, y0+.1, y1-.5, (sg*.5, sg*2.4), rng); p.push(T(x, y0+.14, z) @ RY(sg*pi/2)); p.door(0, 0, a-.01, 'z+', .62, 1.5); p.pop(); p.push(T(x, 0, z) @ RY(sg*2.7)); p.rungs(0, y0+.3, y1-.3, a, 'z+', .4, .33, .13); p.pop()


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------
def fo(w, za, zf, n=9, e=2.35):
    """A round-ended oblong: half breadth w, from za to zf, each end an ellipse e deep."""
    a = [(w*math.cos(pi/2*i/n), zf-e+e*math.sin(pi/2*i/n)) for i in range(n+1)]; b = [(w*math.cos(pi/2*i/n), za+e-e*math.sin(pi/2*i/n)) for i in range(n+1)]
    r = b[::-1]+[(w, lerp(za+e, zf-e, t)) for t in (.25, .5, .75)]+a; return r+[(-x, z) for x, z in r[1:-1][::-1]]


FA, FZ1 = 6.1, 15.2


def siren_(p, x, y, z):
    p.beam((x*.6, y-.05, z-.5), (x, y-.05, z), .07, .07, 'grey'); p.lathe([(.09, 0), (.09, .22), (.16, .32), (.16, .8), (.1, .95), (0, .97)], x, y, z, 'y', 16, 'dark'); p.box(.42, .05, .42, x, y-.02, z, .01, 'grey')


# ---- her cranes ------------------------------------------------------------------------------------------------
def jib(p, J, d, w, every=.55):
    """A plated box jib along J (z, y), its depth and width at each point, its frames and rivets."""
    n = len(J); dirs = []
    for i in range(n): a, b = J[max(0, i-1)], J[min(n-1, i+1)]; l = math.hypot(b[0]-a[0], b[1]-a[1]); dirs.append(((b[0]-a[0])/l, (b[1]-a[1])/l))
    R = [[(-k, v-dz*h, z+dv*h), (k, v-dz*h, z+dv*h), (k, v+dz*h, z-dv*h), (-k, v+dz*h, z-dv*h)] for (z, v), (dz, dv), h, k in zip(J, dirs, d, w)]
    p.loft([[r[0], r[3], r[2], r[1]] for r in R], 'grey')
    for e in range(4): p.tube([r[e] for r in R], .04, 5, 'grey')
    for i in range(n-1):
        l = math.dist(J[i], J[i+1]); m = max(1, int(l/every/2))
        for k in range(m):
            t = k/m; r = [tuple(lerp(a, b, t) for a, b in zip(R[i][e], R[i+1][e])) for e in range(4)]; p.tube(r, .03, 4, 'grey', closed=True)
        for q in (1, 2):                                                                        # lightening holes through its flanks: dark lozenges
            pass


# her mainmast -----------------------------------------------------------------------------------------------------
# ---- her after house ------------------------------------------------------------------------------------------------------------------------


# ---- along her waist ---------------------------------------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((47.4, 27.6), (13.6, -5.6), (-14.4, -14.8), (-27.2, -47)): K_.lines(F, FR(a), FR(b), 1.8)
    K_.gear(F, [FR(z) for z in (43.4, 8.0, -34, -45)], [FR(z) for z in (40.2, 5.4, -37.4, -46.4)])
    for sg in (1, -1):
        for x, z, r, hh in ((8.4, 41.6, .4, 1.0), (8.7, 14.6, .38, .95), (8.5, -33.6, .4, 1.0), (7.4, -43.4, .36, .95)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((7.8, 44.0), (7.6, -39.6)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        cable_drum(F, sg*7.0, on(7, 47.4), 47.0, .4*sg, .62, 1.0); F.locker(sg*7.4, on(7.4, 1.4), 1.6, 1.4, .9, .55, sg*pi/2, 'grey'); [cable_drum(F, sg*6.7, on(6.7, z), z, pi/2, .5, .8) for z in (.0, -2.2+.4)]; ready_box(F, sg*8.0, on(8, -7.2), -7.0, 1.1, .8, .5, 0); ready_box(F, sg*7.0, on(7, -12.6), -12.9, 1.0, .8, .48, sg*pi/2)
        for x, z in TUBES: F.lathe([(1.42, -.1), (1.42, .06), (1.3, .12), (0, .12)], sg*x, on(x, z), z, 'y', 44, 'grey'); F.bolts(24, 1.36, sg*x, on(x, z)+.08, z, r=.024)


# ---- her quarterdeck ------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        for x, z, r, hh in ((7.2, -56.0, .42, 1.05), (5.2, -67.6, .4, 1.0), (3.2, -77.6, .36, .95), (3.9, -88.0, .36, .95), (1.6, -94.4, .32, .85), (6.8, -62.4, .38, .95), (5.8, -74.0, .34, .9)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z, l in ((1.7, -70.2, 1.5), (3.9, -72.4, 1.3), (2.2, -86.2, 1.4)): hatch(F, sg*x, on(x, z), z, 1.0, l)
        capstan(F, sg*2.0, -80.8, .66); F.locker(sg*5.2, on(5, -78.2), -78.4, 1.5, .9, .55, sg*pi/2, 'grey'); cable_drum(F, sg*3.7, on(3.7, -80.6), -80.8, 0.0, .62, .95); ready_box(F, sg*2.4, on(2.4, -90), -90.0, .9, .72, .4, sg*pi/2); ready_box(F, sg*3.2, on(3, -84.6), -84.6, .9, .72, .4, sg*pi/2)
        for x, z, v, _ in S2:
            if v is None: F.lathe([(.55, -.08), (.55, .03), (0, .03)], sg*x, on(x, z), z, 'y', 28, 'grey')
        F.lathe([(.13, 0), (.1, .75), (0, .77)], sg*4.8, on(4.8, -83), -82.6, 'y', 12, 'grey'); F.handwheel(.28, sg*4.8, on(4.8, -83)+.86, -82.6, ax='y', mat='dark', knob=False)
        # smoke floats' racks right aft
        for z in (-96.0, -97.4): x = sg*(ME(z)-.75); F.box(.5, .1, 1.1, x, on(3, z)+.06, z, .02, 'grey'); [F.cyl(.24, .8, x, on(3, z)+.35, z+e, 'x', 16, .02, 'dark') for e in (-.28, .28)]
    F.cable([(1.2+i*.26, on(2, -92)+.13, -88.8-i*.55) for i in range(10)], .078); F.lathe([(.46, 0), (.46, .13), (.31, .24), (.2, .24), (.2, .02), (0, .02)], 1.2, on(1.2, -88.4), -88.4, 'y', 22, 'grey')
    z = -76.0; v = on(0, z); F.loft([[(-.7, v, z-1.2), (.7, v, z-1.2), (.7, v+.46, z-1.2), (0, v+.86, z-1.2), (-.7, v+.46, z-1.2)], [(-.7, v, z+1.2), (.7, v, z+1.2), (.7, v+.46, z+1.2), (0, v+.86, z+1.2), (-.7, v+.46, z+1.2)]], 'wood')
    for q in (-1, 1):
        for e in (-.78, -.26, .26, .78): F.push(T(q*.35, v+.665, z+e) @ RZ(q*-.52)); F.cube(.46, .03, .42, 0, .0, 0, 'wood'); F.cube(.35, .03, .31, 0, .02, 0, 'glass'); F.pop()
    K_.lines(F, FR(-47), FR(-96.6), 1.75); K_.gear(F, [FR(z) for z in (-54, -66, -78, -88, -95)], [FR(z) for z in (-59, -72, -92)]); o = [(ME(z)-.12, z) for z in (-96.6, -98.8, -100.6, -101.8, -102.5)]; lines_on(F, o+[(0, -102.8)]+[(-x, z) for x, z in o[::-1]], on, every=1.6)
    a = -102.2; F.tube([(0, on(0, a), a), (0, on(0, a)+8.3, a-3.1)], .06, 9, 'grey'); [F.rod((q*.9, on(.9, a), a+1.4), (0, on(0, a)+3.2, a-1.2), .035, 6, 'grey') for q in (-1, 1)]; F.lathe([(.09, 0), (.09, .1), (0, .15)], 0, on(0, a)+8.3, a-3.1, 'y', 10, 'grey')


# ---- her rigging ----------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w); zf, zm = 18.2, -17.6
    for q in (-1, 1):
        span(w, (q*.1, 38.6, zf), (q*1.3, 45.2, zm), .5); span(w, (q*4.4, 37.9, zm), (q*3.4, TB+1.6, 19.2), .8); span(w, (q*2.4, 37.9, zm), (q*1.6, TB+2.2, 19.4), .8)
        # the fan of halyards from her flag spars down to her bridge, and from her mainmast's yard and gaff to her after decks
        e = (q*8.75, 25.5, 25.85); [w.rod(e, b, .009, 3, 'rail') for b in ((q*4.8, 14.5, 31.6), (q*5.3, 13.9, 38.2), (q*4.4, 20.1, 23.0), (q*4.6, 26.9, 24.6))]; w.rod((q*1.9, 22.9, 28.6), (q*5.1, 14.1, 39.0), .009, 3, 'rail'); w.rod((q*7.2, 25.7, 17.7), (q*5.2, 20.1, 21.6), .009, 3, 'rail')
        for t in (.3, .5, .7, .9): w.rod((q*4.6*t, 37.65, zm-.1), (q*(2.3+2.2*t), 10.6, -23.6-t), .01, 3, 'canvas'); w.rod((q*.12, lerp(37.0, 37.95, t), lerp(-18, -21.6, t)), (q*(1.0+1.3*t), 13.4, -24.9-1.6*t), .01, 3, 'canvas')
        w.rod((0, 23.4, -33.2), (q*1.2, 21.0, -33.1), .01, 3, 'rail')
    span(w, (0, 38.1, -21.7), (0, on(0, -96)+1.0, -96.5), 1.2)


up.lend(globals())
PARTS = [underwater, sides, forecastle, up.barbettes, up.deck_one, up.near_(up.bridge, 6, 24, 14, 50, 9), up.near_(up.tower_, 10, 40, 8, 40, 7, step=.2), up.near_(up.funnel, 7, 26, 0, 22, 7), up.boats, up.cranes_, up.near_(up.hangar, 7, 17, -16, 8, 7), up.near_(up.mainmast, 7, 20, -26, -12, 7), up.near_(up.after_house, 7, 24, -46, -16, 8, step=.18), waist, quarterdeck, rigging]
