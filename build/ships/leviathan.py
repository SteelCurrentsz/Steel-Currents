"""Steel Currents: Naval Battles. HMS Leviathan (Remodeled), a British super heavy cruiser that never was: sixteen 8-inch in four
quadruple turrets, twelve 6-inch in six twins that can shoot at aircraft, eight 3-inch singles, two fourfold banks
of 21-inch tubes in hollows in her sides, on a cruiser's hull brought up to 210 m and kept in service into the age of radar.

Her hull (leviathan_lines.py), her houses, bridge tower, funnels, masts, aerials, cranes, boats and the gear on her decks were traced off the
owner's five pictures through a solved camera each (leviathan_up.py draws what stands above her weather deck). *Worked out*: her body under
the water between the places the pictures show, and her guns, which are the game's own: the Fiji's 6-inch triple brought up and widened for a
fourth, the 5.25-inch twin brought up to 6-inch, a little 3-inch gunhouse. Metres: z from her middle, y from her waterline. Her big
searchlights are the game's own (shared/lampSeats.js)."""
import types
from common import *
from leviathan_lines import L, STATIONS, STERN, DR, M as FEET, F as FR
from parts import bilge_keel, rudder
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import royalnavy as rn
import bismarck as bk
import hagen as hg
import hannover as hn
import beowulf as bw
import leviathan_up as up
from leviathan_up import D1, D2, DC, HX, plate_, at_, rail_, ringbuoy, eye, locker_, mush, reel, chest, goose, rafts_flat, steps, ladder, whip
from traced import body as body_, plate3

CAM = .02; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on
LAMPS = []; S2_ = (1, -1); K8, K6 = 1.2, 1.12          # how much bigger her turrets are than the ones they are drawn from
POCKET = (-24.4, -13.2, 4.35, 6.78); SILL = 5.3          # the hollow in her side for the tubes: aft, forward, its floor, its head; the sill it is looked at over
mine = lambda f, **k: types.FunctionType(f.__code__, {**f.__globals__, **globals(), **k}, f.__name__, f.__defaults__, f.__closure__)          # another ship's deck gear, laid on this ship's deck
def jaw(F, s, z):
    "a broad open chock: a pale rounded loop on its foot at the deck's edge"
    x = s*(ME(z)-.4); v = on(abs(x), z); a = math.atan2(ME(z-1)-ME(z+1), 2.0)
    with F.at(T(x, v, z) @ RY(-s*a)): F.push(Matrix.Scale(.68, 4)); F.box(.75, .1, 3.0, 0, .04, 0, .03, 'grey'); F.tube([(0, .05, 1.35), (0, .42, 1.25), (0, .68, .95), (0, .74, .5), (0, .7, .22), (0, .52, .12)], .15, 11, 'grey'); F.tube([(0, .05, -1.35), (0, .42, -1.25), (0, .68, -.95), (0, .74, -.5), (0, .7, -.22), (0, .52, -.12)], .15, 11, 'grey'); F.pop()
bitts, skylid, chain, house_2 = [mine(f) for f in (bw.bitts, bw.skylid, bw.chain, bw.house_2)]; pierce = mine(hg.pierce)


# ---- her mountings ------------------------------------------------------------------------------------------
def scaled(k, f):
    def h(b, g):
        M_ = Matrix.Scale(k, 4); b.push(M_); g.push(M_); r = f(b, g); b.pop(); g.pop(); return tuple(v*k for v in r)
    return h


def qf3e(b, g):
    """Her 3-inch, alone in a small gunhouse with a round back: a slot up its face and over its roof, a sight's hood either hand."""
    ty, tz, l_ = 1.52, .12, 4.1; yb, yt = .34, 2.2
    b.lathe([(0, 0), (1.34, 0), (1.34, .05), (1.24, .09), (1.2, .12), (1.2, yb), (0, yb)], ax='y', seg=48, mat='grey'); b.bolts(28, 1.29, 0, .05, 0, r=.016); b.ring(1.21, .014, 0, .22, 0, 'y', 48, 5, 'grey')
    arc = [(1.22*math.cos(a), -.12-1.2*math.sin(a)) for a in [pi/2*k/8 for k in range(8)]]; base = [(.92, 1.18), (1.22, .72)]+arc; roof = [(.86, .92), (1.12, .6)]+[(x*.93, -.12+(z+.12)*.93) for x, z in arc]
    V = shell_(b, base, roof, yb-.03, [2.06, yt]+[yt]*len(arc), bead=.016, bolts=0)
    o = [(x*1.03, z*1.03 if z > 0 else z*1.02) for x, z in roof[1:]]; b.prism([(x, z) for x, z in o]+[(-x, z) for x, z in o[::-1]], yt, yt+.035, 'grey')
    for z in (.2, -.6): b.box(2*(1.04 if z > 0 else .94), .02, .1, 0, yt+.04, z, .006, 'grey')
    # the slot: black within, a coaming either hand of it that runs back over her roof
    w = .27; b.add([(-w, .82, 1.2), (w, .82, 1.2), (w, 2.07, .935), (-w, 2.07, .935)], [(0, 1, 2, 3)], 'black'); b.add([(-w, 2.075, .95), (w, 2.075, .95), (w, yt+.045, .55), (-w, yt+.045, .55)], [(0, 1, 2, 3)], 'black'); b.add([(-w, yt+.045, .56), (w, yt+.045, .56), (w, yt+.045, -.1), (-w, yt+.045, -.1)], [(0, 1, 2, 3)], 'black')
    for q in (1, -1): C = [(1.12, .62), (1.24, .62), (1.24, .84), (1.1, 1.5), (1.04, 2.1), (.6, yt+.16), (-.12, yt+.16), (-.12, yt+.02), (.55, yt+.0), (.9, 2.02), (1.12, .8)]; b.side(C, .05, q*(w+.03), mat='grey'); b.tube([(q*(w+.03), y, z) for z, y in C[1:7]], .02, 5, 'grey')
    b.box(2*w+.1, .16, .1, 0, .74, 1.17, .02, 'grey'); b.beam((-w-.05, yt+.09, -.12), (w+.05, yt+.09, -.12), .05, .12, 'grey')
    for q in (1, -1):
        b.push(T(q*.68, yt+.03, .28)); b.box(.36, .24, .42, 0, .11, 0, .04, 'grey'); b.box(.24, .1, .03, 0, .14, .215, .008, 'glass'); b.box(.3, .03, .34, 0, .245, 0, .01, 'grey'); b.pop()
        b.lathe([(.07, 0), (.07, .1), (.13, .12), (.13, .19), (.08, .23), (0, .24)], q*.55, yt+.03, -.75, 'y', 12, 'grey')
        with b.at(T(*[(a+c)/2 for a, c in zip((q*.92, 1.3, 1.1), (q*1.18, 1.3, .7))]) @ RY(q*.99)): b.box(.3, .26, .05, 0, .12, 0, .02, 'grey'); b.cube(.2, .1, .02, 0, .14, .03, 'black'); b.box(.34, .025, .12, 0, .27, .05, .008, 'grey')
        for k in range(4): b.tube([(q*1.17, .62+.36*k, -.3), (q*1.31, .62+.36*k, -.33), (q*1.23, .62+.36*k, -.62), (q*1.1, .62+.36*k, -.58)], .012, 5, 'rail')
        b.tube([(q*1.0, yt+.03, .1), (q*1.0, yt+.15, .06), (q*.92, yt+.15, -.5), (q*.86, yt+.03, -.56)], .012, 5, 'rail'); b.box(.05, .9, .5, q*1.215, 1.2, .12, .015, 'grey'); [b.cyl(.02, .08, q*1.245, y, .37, 'y', 7, .003, 'dark') for y in (.9, 1.5)]
    with b.at(T(0, 0, -1.3) @ RY(pi)): b.door(0, .44, .0, 'z+', .56, 1.35)
    g.cyl(.36, .48, 0, ty, tz+.36, 'x', 28, .02, 'grey'); g.box(.42, .46, .55, 0, ty, tz+.55, .05, 'grey'); g.lathe([(0, .7), (.2, .7), (.2, 1.02), (.17, 1.08), (0, 1.08)], 0, ty, tz, 'z', 24, 'grey'); g.ring(.203, .014, 0, ty, tz+.96, 'z', 24, 5, 'grey')
    barrel(g, 0, ty, tz, [(.15, 1.0), (.145, 2.0), (.12, 2.06), (.082, l_-.42), (.078, l_-.3), (.105, l_-.22), (.105, l_-.04)], .039, l_, 24); g.ring(.148, .009, 0, ty, tz+1.98, 'z', 20, 4, 'grey'); g.cyl(.045, .6, .17, ty+.14, tz+.95, 'z', 12, .008, 'grey')
    slate(b, g); return ty, tz


KINDS = {**rn.KINDS, 'bl8q': (scaled(K8, lambda b, g: rn.turret6t(b, g, False, True)), 4), 'qf6dp': (scaled(K6, rn.qf525), 2), 'qf3e': (qf3e, 1), 'tt4b': (lambda b, g: tubes533(b, g, 4, True), 4)}
TT = [('A', 64.8, 7.75, 0), ('B', 51.4, 10.55, 0), ('X', -46.0, 9.75, pi), ('Y', -58.7, 7.6, pi)]
SC, SD = (40.3, DC+.42), (-35.2, HX+.42)          # the 6-inch on her middle line, over B and over X
SF, SA = (9.35, 5.95, 9.0), (7.75, -26.7, 8.45)          # those on their boxes in her waist, fore and aft
QS = [(7.35, 31.0, D1), (7.35, 24.3, D2), (10.0, -4.85, 8.2), (10.0, -12.1, 8.2)]          # her 3-inch
TU = (10.35, -18.8)          # her tubes
SEATS = [('bl8q', f'Turret_{n}', 0, y, z, r) for n, z, y, r in TT]+[('qf6dp', 'Six_C', 0, SC[1], SC[0], 0), ('qf6dp', 'Six_D', 0, SD[1], SD[0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    SEATS.append(('qf6dp', f'Six_{s}1', sg*SF[0], SF[2]+.06, SF[1], 0)); SEATS.append(('qf6dp', f'Six_{s}2', sg*SA[0], SA[2]+.06, SA[1], pi)); SEATS.append(('tt4b', f'Tubes_{s}', sg*TU[0], POCKET[2]+.05, TU[1], pi))
    for i, (x, z, y) in enumerate(QS): SEATS.append(('qf3e', f'Three_{s}{i+1}', sg*x, y+.03, z, sg*pi/2))
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['bl8q'], 'sec': ['qf6dp'], 'names': ['A', 'B', 'X', 'Y'], 'aa': [
    ('qf3e', '76 mm/62 DP', 76, 1, 6500, 'dp', (-.26, 1.48), ['Her eight 3-inch singles, dual-purpose, each in a little gunhouse: two a side abreast her tower, two a side', 'abreast her after funnel.'], 'dp')]}
VIEWS = {'plan': ((-900, 14, 0), (0, 18, 0), 5.2), 'bow': ((90, 32, 164), (0, 8, 28), 32), 'quarter': ((-92, 38, -168), (0, 8, -28), 32), 'port': ((300, 18, 0), (0, 12, 0), 42), 'top': ((0, 310, 0), (0, 0, .01), 40), 'bridge': ((34, 28, 72), (0, 15, 24), 36), 'brsd': ((46, 22, 28), (0, 15, 20), 42), 'brbk': ((-34, 38, -14), (0, 16, 16), 40),
         'mid': ((46, 30, -4), (0, 10, -4), 46), 'after': ((34, 28, -74), (0, 10, -32), 40), 'aftp': ((40, 17, -40), (0, 10, -30), 42), 'under': ((42, -16, -140), (0, -4, -86), 34), 'fcsl': ((26, 24, 112), (0, 8, 78), 40), 'stern': ((32, 18, -136), (0, 6, -90), 34), 'nose': ((26, 9, 132), (0, 4, 94), 36), 'tub': ((34, 13, -26), (9, 8, -20), 34), 'gun8': ((18, 16, 82), (0, 10, 62), 34), 'gun6': ((24, 15, 26), (9, 10, 16), 34), 'gun3': ((17, 13, -9), (9, 10, -7.6), 34)}


def build():
    LAMPS.clear(); up.LAMPS.clear(); up.MD = on; out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, across=12, camber=CAM, paint=lambda z: 'wood' if z < 83.6 else 'deck'); H.crease = 40; out.append(H); pierce(H, 1); pierce(H, -1)
    for f in PARTS: f(out)
    LAMPS.extend(up.LAMPS); return out, stand(out, SEATS, KINDS, crease_by={'bl8q': 28, 'qf6dp': 28, 'qf3e': 30, 'tt4b': 35})


# ---- below her waterline: four shafts on twin arms, one rudder under a horn ------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda y: (y+DR)*FEET
    for a, b, zs in (((6.75, -4.66, -66.0), (7.0, -5.22, -80.2), -78.5), ((3.5, -4.62, -76.3), (3.35, -5.2, -89.6), -88.0)):
        K_.screws(K, [(a[0]*FEET, FR(a[2]), q(a[1]), b[0]*FEET, FR(b[2]), q(b[1]), (), 11.4)])
        for s in S2_:
            A_, B_ = Vector((s*a[0], a[1], a[2])), Vector((s*b[0], b[1], b[2])); u = (B_-A_).normalized(); c = A_+(B_-A_)*((zs-a[2])/(b[2]-a[2])); K.lathe([(.26, -2.0), (.46, -1.3), (.54, -.5), (.54, .5), (.48, 1.4), (.36, 2.3), (.26, 3.0)], *c, 'z', 24, 'hull')
            for x, y in ((6.3, -1.2), (4.0, -4.2)) if a[0] > 5 else ((1.9, -3.1),):
                h = y
                while h < 2 and L.half(zs, h) < abs(x)+.25: h += .05
                foil(K, c, Vector((s*x, h+.25, zs+.35)), 1.1 if x != 4.0 else .7, .2)
            if a[0] < 5: foil(K, c, Vector((s*.12, c.y-.05, zs+.2)), .7, .18)
            R = []                                                                       # the boot her plating makes round the shaft where it comes out
            for i in range(13):
                t = i/12; z = lerp(a[2]+6.0, a[2]-3.6, t); w = A_+(B_-A_)*((z-a[2])/(b[2]-a[2])); r = lerp(.62, .34, t); v = w.y
                while v < min(1, w.y+.5) and L.half(z, v) < abs(w.x)+.25: v += .05
                R.append([(w.x+r*math.sin(g), (w.y+r*math.cos(g)) if math.cos(g) < .2 else max(w.y+r*math.cos(g), lerp(v+.25, w.y+r, t**1.5)), z) for g in [2*pi*j/18 for j in range(18)]])
            K.loft(R, 'hull', caps=True)
    # the rudder, one broad blade, hung under a horn let down from her counter
    rudder(K, [(-7.25, -92.5), (-7.12, -92.15), (-6.9, -92.0), (-5.35, -92.0), (-5.15, -92.1), (-5.05, -92.5), (-5.0, -94.5), (-2.3, -94.5), (-2.2, -95.1)], [(-7.25, -98.1), (-7.12, -98.5), (-6.9, -98.65), (-5.35, -98.68), (-5.15, -98.68), (-5.05, -98.68), (-5.0, -98.68), (-2.5, -98.62), (-2.2, -98.1)], .8, x=0, n=46); K.lathe([(.3, -2.6), (.3, -1.0)], 0, 0, -95.6, 'y', 22, 'hull'); R = []
    for z, w, b in ((-88.0, .06, -5.0), (-90.0, .16, -4.72), (-92.0, .24, -4.7), (-92.9, .3, -4.95), (-93.7, .34, -4.95), (-94.4, .2, -4.95)): h = L.y(L.foot(FR(z)))+.5; R.append([(w, b, z), (w*1.2, max(h, b+.1), z), (-w*1.2, max(h, b+.1), z), (-w, b, z)])
    K.loft(R, 'hull', caps=True); bilge_keel(K, L, -33.5, 34.5, y=lambda z: -6.5+.00105*abs(z+8)**1.8, d=.95)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def rungs_up(F, s, z, v, top):
    while v < top: x = L.half(z, v); F.tube([(s*(x-.02), v, z-.2), (s*(x+.11), v, z-.2), (s*(x+.11), v, z+.2), (s*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
def light_(F, s, z, v, r=.17):
    "a scuttle lying flat on her flared side"
    x = L.half(z, v); yaw = pi/2-math.atan2(L.half(z-.5, v)-L.half(z+.5, v), 1.0); F.push(T(s*(x+.012), v, z) @ RY(s*yaw) @ RX(math.atan2(L.half(z, v+.3)-L.half(z, v-.3), .6))); F.lathe([(r, 0), (r, .02), (0, .02)], 0, 0, 0, 'z', 18, 'black'); F.ring(r+.012, .022, 0, 0, .012, 'z', 22, 5, 'grey'); F.pop()
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-103.3, 104.0, i/150) for i in range(151)]; f = lambda z, v, d=.02: L.half(z, v)+d
    hole = lambda z: POCKET[0]-.1 < z < POCKET[1]+.1
    for s in S2_:
        F.tube([(s*(ME(z)+.015), L.sheer(z)+.012, z) for z in zz], .05, 6, 'grey'); F.tube([(s*(ME(z)-.3), MD(ME(z)-.3, z)+.05, z) for z in zz[2:-3]], 1, mat='grey', sq=(.06, .1))
        # her armour's three lengths, each its own ledge and a butt at its ends; two laps of plating above
        for za, zb, v in ((37.5, 65.6, 1.1), (-32.2, 37.5, 2.6), (-59.9, -32.2, .8)):
            n = round((zb-za)/1.2); F.tube([(s*f(z, v, .1), v, z) for z in [lerp(za, zb, i/n) for i in range(n+1)]], 1, mat='grey', sq=(.22, .1))
        for za, zb, v in ((37.5, 65.6, 1.1), (-32.2, 37.5, 2.6), (-59.9, -32.2, .8)):                     # the plates themselves, standing off her side
            n = round((zb-za)/1.2); z_ = [lerp(za, zb, i/n) for i in range(n+1)]; h_ = [lerp(-2.0, v, t) for t in (0, .04, .25, .5, .667, .8, .96, 1)]; F.loft([[(s*(L.half(z, h)+(.2 if 0 < i < 7 else 0)), h, z) for i, h in enumerate(h_)]+[(s*(L.half(z, h)-.15), h, z) for h in (v, -2.0)] for z in z_], 'hull', caps=True)
        for v, za, zb in ((3.55, -58, 62), (4.25, -12.6, 60), (4.25, -58, -25)): n = round((zb-za)/1.5); F.tube([(s*f(z, v, .005), v, z) for z in [lerp(za, zb, i/n) for i in range(n+1)]], 1, mat='grey', sq=(.03, .07))
        # scuttles in her upper plating, as the pictures space them, and the few lower ones forward
        for z in (83.5, 78.4, 73.5, 69.0, 66.0, 61.5, 57.0, 55.0, 49.0, 44.5, 40.0, 37.4, 33.0, 30.6, 26.5, 24.9, 22.8, 21.2, 15.0, 12.6, 5.0, 3.9, 1.3, -25.8, -32.5, -37.5, -42.0, -44.0, -49.0, -54.0, -58.5, -60.5, -66.0, -71.0, -77.0, -82.5, -86.0, -91.0, -96.0): v = L.sheer(z)-.82; light_(F, s, z, v, .17)
        for z in (62.0, 52.0, -63.0, -69.0, -80.0, -88.0): v = L.sheer(z)-2.7; light_(F, s, z, v, .1)
        for z in (95.5, 88.8, 86.5, 85.6, 84.7, 82.1, 81.3, 79.9, 78.0): light_(F, s, z, 2.95, .13)
        # one fat pipe down her side from a hopper at her deck's edge
        z = 2.3; q = [(s*f(z, v, .28), v, z) for v in [lerp(6.95, .2, i/8) for i in range(9)]]; F.tube(q, .34, 16, 'grey'); F.loft([[(s*(f(z, 6.9)-.25+a), y, z+b) for a, b in ((0, -.5*k), (.62+.35*k, -.5*k), (.62+.35*k, .5*k), (0, .5*k))] for y, k in ((6.85, .7), (7.35, 1), (7.95, 1), (8.0, .95))][::1], 'grey', caps=True); [F.beam((s*(f(z, v)-.1), v, z), (s*f(z, v, .6), v, z), .74, .07, 'grey') for v in (5.2, 3.3, 1.4)]
        # the hoop that fends the quays off her screws, on its stays
        W = [(L.half(-76.6, .85)-.05, .85, -76.6), (8.1, .85, -77.5), (8.55, .85, -78.7), (8.72, .85, -80.0), (8.6, .85, -81.4), (8.1, .85, -82.9), (L.half(-84.7, .85)-.05, .85, -84.7)]; F.tube([(s*a, b, c) for a, b, c in W], .075, 9, 'grey')
        for (a, b, c), h in zip((W[2], W[3], W[4]), (2.0, 2.9, 2.0)): F.rod((s*a, b, c), (s*(L.half(c, h)-.05), h, c), .05, 7, 'grey')
        # her bower: the hawse's fat lip, the shank drawn up, its arms laid to the plate
        z, v = 98.0, 6.75; x = L.half(z, v); yaw = s*(pi/2-math.atan2(L.half(z-.8, v)-L.half(z+.8, v), 1.6)); lean = math.atan2(L.half(z, v+.8)-L.half(z, v-.8), 1.6)
        with F.at(T(s*(x+.04), v, z) @ RY(yaw) @ RX(lean) @ Matrix.Scale(.85, 4)):
            F.lathe([(.62, -.25), (.82, -.05), (.8, .12), (.6, .2), (.5, .05), (.5, -.15)], 0, .9, 0, 'z', 28, 'grey'); F.lathe([(.5, .0), (0, .0)], 0, .9, 0, 'z', 24, 'black'); F.beam((0, .95, .2), (0, -.75, .24), .26, .24, 'smooth'); oc = ((-1, -.7), (-.8, -1), (.8, -1), (1, -.7), (1, .7), (.8, 1), (-.8, 1), (-1, .7))
            F.loft([[(a*w, c, .26+b*h) for a, b in oc] for c, w, h in ((-1.15, .7, .2), (-1.0, .95, .27), (-.68, .95, .27), (-.55, .7, .2))], 'smooth', caps=True)
            for e in S2_: F.loft([[(e*x_+a*w, c, .26+b*h) for a, b in oc] for c, x_, w, h in ((-.9, .78, .17, .2), (-.3, .82, .17, .17), (.25, .76, .11, .1), (.5, .68, .03, .03))], 'smooth', caps=True)
    stem = [(0, v, L.z(L.stem((v+DR)*FEET))+.015) for v in [lerp(-6.4, L.sheer(104.5)-.15, i/30) for i in range(31)]]; F.tube(stem, .075, 8, 'hull')
def pockets(out):
    "the two hollows: floor, head, back and ends, the sill along each mouth with its rolled lip, the ring the tubes turn on"
    A = P('Tube_Hollows'); out.append(A); za, zf, y0, y1 = POCKET
    for s in S2_:
        x0 = 6.45; zz = [lerp(za, zf, i/20) for i in range(21)]; X = lambda z, y: s*(L.half(z, y)+.012)
        quad = lambda a, b, c, d, n, m='grey': A.add([a, b, c, d], [(0, 1, 2, 3) if (Vector(b)-Vector(a)).cross(Vector(c)-Vector(a)).dot(Vector(n)) > 0 else (3, 2, 1, 0)], m)
        for a, b in zip(zz, zz[1:]):
            quad((s*x0, y0, a), (X(a, y0), y0, a), (X(b, y0), y0, b), (s*x0, y0, b), (0, 1, 0), 'deck'); quad((s*x0, y1, a), (X(a, y1), y1, a), (X(b, y1), y1, b), (s*x0, y1, b), (0, -1, 0))
            quad((X(a, y0), y0, a), (X(b, y0), y0, b), (X(b, SILL), SILL, b), (X(a, SILL), SILL, a), (s, 0, 0)); quad((X(a, y0)-s*.12, y0, a), (X(b, y0)-s*.12, y0, b), (X(b, SILL)-s*.12, SILL, b), (X(a, SILL)-s*.12, SILL, a), (-s, 0, 0)); quad((X(a, SILL)-s*.12, SILL, a), (X(b, SILL)-s*.12, SILL, b), (X(b, SILL), SILL, b), (X(a, SILL), SILL, a), (0, 1, 0))
        quad((s*x0, y0, za), (s*x0, y0, zf), (s*x0, y1, zf), (s*x0, y1, za), (s, 0, 0))
        for z, n in ((za, 1), (zf, -1)): quad((s*x0, y0, z), (X(z, y0), y0, z), (X(z, y1), y1, z), (s*x0, y1, z), (0, 0, n))
        r = [(X(z, SILL), SILL, z) for z in zz]+[(X(zf, lerp(SILL, y1, i/5)), lerp(SILL, y1, i/5), zf) for i in range(1, 5)]+[(X(z, y1), y1, z) for z in zz[::-1]]+[(X(za, lerp(y1, SILL, i/5)), lerp(y1, SILL, i/5), za) for i in range(1, 5)]; A.tube(r, .055, 8, 'grey', closed=True)
        A.lathe([(1.35, 0), (1.35, .04), (0, .04)], s*TU[0], y0, TU[1], 'y', 44, 'dark'); [A.beam((s*x0, y1-.1, z), (X(z, y1)-s*.1, y1-.1, z), .12, .18, 'grey') for z in (za+1.7, zf-1.7)]; [A.box(.3, 1.2, .8, s*(x0+.18), y0+.62, z, .04, 'grey') for z in (za+.95, zf-1.05)]; ladder(A, s*(x0+.02), y0+.1, y1-.1, zf-2.6, 'x+' if s > 0 else 'x-')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def rail_edge(F, za, zb, n):
    for s in S2_: rail_(F, [(s*(ME(z)-.14), z) for z in [lerp(za, zb, i/n) for i in range(n+1)]], lambda x, z: on(abs(x), z)-.01, 1.0, 1.7)
def bollard(F, s, z, d=.8):
    x = s*(ME(z)-.85); v = on(abs(x), z); F.box(.55, .08, 2*d+.7, x, v+.03, z, .03, 'grey')
    for e in S2_: F.lathe([(.25, .03), (.21, .1), (.21, .52), (.28, .58), (.28, .68), (.2, .74), (0, .74)], x, v, z+e*d/1.3, 'y', 22, 'grey')
def winch(F, x, z, yaw=0.0):
    with F.at(T(x, on(abs(x), z), z) @ RY(yaw)): F.box(1.9, .14, 1.3, 0, .05, 0, .03, 'grey'); F.lathe([(.5, -.75), (.5, -.69), (.3, -.67), (.3, -.1), (.5, -.08), (.5, 0), (0, 0)], .2, .6, .0, 'x', 26, 'grey'); F.box(.5, .9, .9, .55, .55, 0, .06, 'grey'); F.lathe([(.33, 0), (.2, .12), (.2, .3), (.33, .42), (0, .42)], .8, .65, 0, 'x', 22, 'grey'); F.box(.3, .7, .7, -.75, .4, 0, .05, 'grey')
def lid(F, x, z, l, w, yaw=0.0):
    "a flush hatch: its low coaming and its plate"
    with F.at(T(x, on(abs(x), z), z) @ RY(yaw)): F.box(w, .16, l, 0, .04, 0, .03, 'grey'); F.box(w-.14, .06, l-.14, 0, .14, 0, .02, 'smooth')
def breakwater(F, q, hh):
    q = [(a, b) for a, b in q]; top = lambda a, b: on(abs(a), b)+hh; F.wall(q, lambda a, b: on(abs(a), b)-.05, top, .07); F.tube([(a, top(a, b), b) for a, b in q], .06, 7, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        l = math.dist((a, b), (c, d)); n = max(1, round(l/1.15)); nx, nz = (d-b)/l, -(c-a)/l; k = -1 if nz > 0 else 1
        for i in range(n): t = (i+.5)/n; x, z = lerp(a, c, t), lerp(b, d, t); u, w = x+nx*k*.8, z+nz*k*.8; plate3(F, [(x, on(abs(x), z)-.02, z), (x, on(abs(x), z)+hh*.92, z), (u, on(abs(u), w)-.02, w)], .05)
def forecastle(out):
    F = P('Forecastle'); out.append(F); F.crease = 30; Z = 88.4
    for s in S2_:
        chain(F, (s*1.15, 0, 96.2), (s*1.35, 0, Z+1.1), .42); v = on(1.3, Z); F.lathe([(.8, -.03), (.8, .07), (.68, .1), (.68, .18), (.5, .22), (.42, .4), (.45, .6), (.62, .67), (.62, .8), (.52, .85), (0, .86)], s*1.35, v, Z, 'y', 42, 'grey'); [F.beam((s*1.35+.42*math.cos(t), v+.25, Z+.42*math.sin(t)), (s*1.35+.45*math.cos(t), v+.62, Z+.45*math.sin(t)), .06, .06, 'grey') for t in [2*pi*i/8 for i in range(8)]]
        F.lathe([(.55, -.02), (.6, .1), (.44, .2), (.34, .18), (.32, .02), (0, .02)], s*1.15, on(1.1, 96.7), 96.7, 'y', 28, 'grey'); F.lathe([(.42, 0), (.42, .12), (.3, .22), (.16, .24), (0, .1)], s*1.35, on(1.3, 86.2), 86.2, 'y', 24, 'grey'); F.box(.5, .36, .9, s*1.25, on(1.2, 92.6)+.18, 92.6, .05, 'grey')
        for z in (103.1, 93.4, 78.0, 62.0, 43.5, 25.4): jaw(F, s, z)
        for z in (87.3, 74.6, 58.4, 47.5, 23.2, 14.2): bollard(F, s, z)
        for x, z, a in ((5.1, 54.7, 0), (5.0, 57.0, .55)): lid(F, s*x, z, 1.4, .8, s*a)
        reel(F, s*7.7, on(7.7, 50.6), 50.6, .42, .8, 'z'); ringbuoy(F, s*(ME(36)-.16), on(10, 36)+.6, 36.0, 'x'); ringbuoy(F, s*(ME(12)-.16), on(11, 12)+.6, 12.2, 'x')
        # a gangway of slats and its davit laid along her deck's edge abreast the long house; the spare booms on chocks
        x = lambda z: ME(z)-.95; [F.beam((s*(x(z)-.32), on(10, z)+.16, z), (s*(x(z)+.32), on(10, z)+.16, z), .09, .04, 'wood') for z in [lerp(23.5, 13.9, i/32) for i in range(33)]] if 0 else None
        for e in (-.34, .34): F.tube([(s*(ME(z)-1.55+e), on(10, z)+.13, z) for z in [lerp(21.6, 12.0, i/8) for i in range(9)]], .05, 6, 'grey')
        [F.beam((s*(ME(z)-1.55-.34), on(10, z)+.13, z), (s*(ME(z)-1.55+.34), on(10, z)+.13, z), .16, .035, 'wood') for z in [lerp(21.4, 12.2, i/30) for i in range(31)]]
        q = [(s*(ME(z)-1.2), on(8, z)+.3, z) for z in (63.5, 52.5)]; F.tube(q, .13, 10, 'grey'); [F.box(.36, .32, .16, s*(ME(z)-1.2), on(8, z)+.13, z, .03, 'grey') for z in (62.5, 58, 53.5)]
    w = ME(76.8)-.2; both = lambda q: [(-a, b) for a, b in q[::-1]]+[(a, b) for a, b in q if a]                # the three low waves of plate that throw the seas off her
    breakwater(F, both([(0, 83.6), (w*.5, 80.2), (w, 76.8)]), .75); breakwater(F, both([(0, 70.1), (1.6, 69.9), (3.2, 69.2), (4.8, 67.8), (6.2, 66.3), (ME(65.1)-.2, 65.1)]), .7); [breakwater(F, [(s*4.9, 51.1), (s*(ME(49.1)-.2), 49.1)], .7) for s in S2_]
    for s in S2_:                                                                     # the plated deck before the first of them, its edge cut to the V
        zz = [lerp(83.6, 76.8, i/12) for i in range(13)]; V = []; G = []
        for i, z in enumerate(zz): a = w*(83.6-z)/6.8; V += [(s*lerp(a, max(a, ME(z)-.32), t), on(lerp(a, max(a, ME(z)-.32), t), z)+.025, z) for t in (0, .25, .5, .75, 1)]
        for i in range(12):
            for k in range(4): q = (5*i+k, 5*i+k+1, 5*i+k+6, 5*i+k+5); G.append(q if s < 0 else q[::-1])
        F.add(V, G, 'deck')
    for x, z, a, b in ((1.05, 76.3, 1.4, .9), (1.1, 94.5, 1.4, .9), (0, 92.0, 1.2, 1.2)): lid(F, x, z, a, b)
    [F.cube(.75, .05, 1.0, x, on(abs(x), z)+.03, z, 'yellow') for x, z in ((2.05, 98.6), (-2.05, 98.6))]
    b = on(0, 103.9); F.tube([(0, b, 103.9), (0, 15.9, 104.85)], .07, 10, 'grey'); F.lathe([(0, 0), (.13, .07), (.13, .16), (0, .22)], 0, 15.9, 104.85, 'y', 14, 'grey'); [F.rod((q*.45, on(.4, 102.3), 102.3), (0, b+3.0, 104.25), .035, 6, 'grey') for q in S2_]; rail_edge(F, 2.9, 103.7, 72)


# ---- the rings under her turrets ----------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); A.crease = 30; R = 4.35
    for n_, z, y1, r_ in TT:
        b = on(0, z); y = y1-.02; A.lathe([(R, b-.5), (R, y-.42), (R-.12, y-.3), (R-.12, y-.06), (R-.2, y), (0, y)], 0, 0, z, 'y', 84, 'grey'); A.tube([(R*math.sin(t)*1.005, on(R*abs(math.sin(t)), z+R*math.cos(t))+.06, z+R*math.cos(t)) for t in [2*pi*i/60 for i in range(60)]], .05, 6, 'dark', closed=True); A.ring(R-.05, .05, 0, y-.28, z, 'y', 84, 6, 'canvas')
        if y1-b < 2.5: continue
        with A.at(T(0, 0, z) @ RY(0 if z > 0 else pi)):
            for s in S2_:
                A.push(RY(s*2.0)); A.rungs(0, b+.3, y1-.6, R, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*2.3)); A.door(0, b+.2, R-.02, 'z+', .66, 1.5); A.pop()
                [(A.push(RY(s*a)), eye(A, 0, b+1.9, R, 0, .16), A.pop()) for a in (.5, 1.25)]; A.push(RY(s*1.6)); A.tube([(-.9, b+.25, R+.1), (.5, b+.25, R+.1), (.62, b+.4, R+.1), (.62, b+1.7, R+.1), (.45, b+1.85, R+.1)], .06, 8, 'grey'); A.pop()
    for z, y, b in ((SC[0], SC[1], DC), (SD[0], SD[1], HX)): A.lathe([(2.55, b-.02), (2.55, y-.1), (2.45, y-.02), (0, y-.02)], 0, 0, z, 'y', 64, 'grey'); A.ring(2.56, .045, 0, y-.14, z, 'y', 64, 6, 'canvas')
    for s in S2_:
        for x, z, y in (SF, SA): A.lathe([(2.35, y-.02), (2.35, y+.02), (2.25, y+.05), (0, y+.05)], s*x, 0, z, 'y', 56, 'grey')


# ---- her quarterdeck ------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q); Q.crease = 30; on_ = lambda x, z: on(abs(x), z)
    za, zb, w = -85.2, -70.7, 4.75; n = 14                                            # the pad for her helicopter: dark, its rim and its letter white
    def strip(x0, x1, z0, z1, h, mat):
        m = max(2, round(abs(x1-x0)/1.2)); r = [(lerp(x0, x1, i/m)) for i in range(m+1)]; k = max(1, round(abs(z1-z0)/2))
        for j in range(k):
            a, b = lerp(z0, z1, j/k), lerp(z0, z1, (j+1)/k); V = [(x, on_(x, a)+h, a) for x in r]+[(x, on_(x, b)+h, b) for x in r]; Q.add(V, [(i, i+1, m+2+i, m+1+i) if (x1-x0)*(z1-z0) < 0 else (i+1, i, m+1+i, m+2+i) for i in range(m)], mat)
    strip(-w, w, za+1, zb-1, .045, 'dark'); [strip(-w+c, w-c, a, b, .045, 'dark') for i in range(10) for c in [1-math.sqrt(1-(1-(i+.5)/10)**2)] for a, b in ((za+i/10, za+(i+1)/10), (zb-(i+1)/10, zb-i/10))]
    for x0, x1, z0, z1 in ((1.75, 2.4, -83.4, -73.0), (-2.4, -1.75, -83.4, -73.0), (-1.75, 1.75, -78.6, -77.7)): strip(x0, x1, z0, z1, .06, 'white')
    for s in S2_:
        for z in (-27.0, -41.5, -62.9, -78.5, -93.8): jaw(Q, s, z)
        for z in (-34.8, -50.2, -66.5, -80.9, -87.4): bollard(Q, s, z)
        for x, z in ((9.0, -38.1), (7.0, -38.1), (5.3, -68.5)): lid(Q, s*x, z, 1.4, .8)
        house_2(Q, s*2.0, -66.5, .8, 1.0, .8); ringbuoy(Q, s*(ME(-40.5)-.16), on(10, -40.5)+.6, -40.5, 'x'); ringbuoy(Q, s*(ME(-73.0)-.16), on(8, -73)+.6, -73.0, 'x')
        for e in (-.34, .34): Q.tube([(s*(ME(z)-1.45+e), on(8, z)+.13, z) for z in [lerp(-56.5, -65.3, i/8) for i in range(9)]], .05, 6, 'grey')
        [Q.beam((s*(ME(z)-1.45-.34), on(8, z)+.13, z), (s*(ME(z)-1.45+.34), on(8, z)+.13, z), .16, .035, 'wood') for z in [lerp(-56.7, -65.1, i/28) for i in range(29)]]
        # her floater nets lie in pairs along the deck's edge abaft the turrets
        for z in (-51.6, -53.7):
            x = ME(z)-2.1
            with Q.at(T(s*x, on(x, z)+.2, z) @ RY(s*.12)):
                o = [(math.copysign(abs(math.cos(t))**.6, math.cos(t))*1.25, 0, math.copysign(abs(math.sin(t))**.6, math.sin(t))*.72) for t in [2*pi*i/32 for i in range(32)]]; Q.tube(o, .18, 10, 'grey', closed=True); [Q.rod((e, 0, -.72), (e, 0, .72), .025, 5, 'wood') for e in (-.9, -.6, -.3, 0, .3, .6, .9)]; [Q.rod((-1.2, 0, e), (1.2, 0, e), .025, 5, 'wood') for e in (-.45, -.15, .15, .45)]
        [goose(Q, s*(ME(z)-.8), z, .5) for z in (-24.0, -25.2, -28.3, -29.1)]
    lid(Q, 0, -101.5, 1.3, .9)
    b = on(0, -104.3); Q.tube([(0, b, -104.3), (0, 14.9, -104.0)], .07, 10, 'grey'); Q.lathe([(0, 0), (.13, .07), (.13, .16), (0, .22)], 0, 14.9, -104.0, 'y', 14, 'grey'); [Q.rod((s*.5, on(.5, -102.8), -102.8), (0, b+3.0, -104.15), .035, 6, 'grey') for s in S2_]
    rail_edge(Q, -104.4, 1.4, 77)
    rail_(Q, [(x, -104.44) for x in (-3.65, -2.6, -1.3, 0, 1.3, 2.6, 3.65)], lambda x, z: on(abs(x), z)-.01, 1.0, 1.4)


# ---- her rigging ----------------------------------------------------------------------------------------------------------------
def rigging(out):
    R = P('Rigging'); out.append(R); wire = lambda a, b, sag=.0, r=.018, n=14: R.tube([(lerp(a[0], b[0], i/n), lerp(a[1], b[1], i/n)-sag*4*(i/n)*(1-i/n), lerp(a[2], b[2], i/n)) for i in range(n+1)], r, 4, 'rail')
    for s in S2_:
        wire((s*1.2, 37.2, 23.6), (s*3.4, 35.2, -12.0), .5); wire((s*.85, 36.9, 23.6), (s*.9, 35.6, -10.9), .35); [wire((s*lerp(1.3, 3.3, k), lerp(37.1, 35.1, .9), lerp(23.6, -12.0, .9)), (s*lerp(1.0, 2.6, k), 27.0 if 0 else 24.6, -3.6), 0, .014, 4) for k in (.3, .7)]
        wire((s*.9, 34.9, -13.4), (s*3.0, on(3.0, -40.6)+.2, -40.6) if 0 else (s*1.0, 29.9, -22.2), .1); wire((s*.4, 36.9, 24.0), (s*3.9, HX+3.4 if 0 else 22.5, 27.2), .0)
        for z, x in ((-15.2, 3.9), (-16.0, 3.9), (-9.7, 3.9)): wire((s*.85, 31.0, -12.45+(.9 if z > -12 else -.9)), (s*x, up.H2, z), 0, .016, 6)


PARTS = (underwater, sides, pockets, forecastle, barbettes, up.fore_low, up.sixfore, up.bridge, up.masts, up.funnels, up.cranes, up.boats, up.midships, up.after, quarterdeck, rigging)
