"""Steel Currents: Naval Battles. HMS Hood as she sailed in May 1941: eight 15-inch in four twins, seven 4-inch twins, three
eight-barrelled pom-poms, five rocket mountings, four fourfold half-inch.

*Measured* off the yard's own drawings of her, an eighth of an inch to the foot (National Maritime Museum, Greenwich): her
sheer drawing of 1917 (hood_lines.py), her profile and her decks as fitted in 1931. *Off a coloured side and plan of her in
1941* (B S, "HMS Hood 1941"), set to the same scale: what was changed in her after that. *Worked out*: the fittings of her
walls. Her kit is her navy's (royalnavy.py) and her walls are fitted out as the Bismarck's are (bismarck.py). Everything in
metres: z from her middle, y from her waterline. Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
from hood_lines import L, STATIONS, STERN, M as FEET, F as FR, ZB
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side, light_shield
from decks import Deck, lockers
from kriegsmarine import *
from royalnavy import *
import random
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, platform, shield, wall_at, arc_in, capstan


class Decks(Deck):
    def MD(s, x, z): return s.L.deck(x, z)


K_ = Decks(L, .014); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on
SH = lambda z: L.sheer_at(z)
D1 = 9.9                                                                                 # her shelter deck
D2, D3, C3, D4, D5 = 13.6, 18.1, 20.65, 22.6, 24.0                                          # her bridge: signal deck, admiral's bridge and its ceiling, the roof over it, the compass platform
CT1, HF = 17.9, 15.2                                                                       # her conning tower's head, the house before her bridge
AC, AL, PF = 18.3, 15.35, 13.35                                                              # the after control's roof, its lower lamps, the after pom-pom's platform
ST, TL = 33.4, 29.7                                                                        # her fore top, the lookouts' platform under it
FT1, FT2 = 24.0, 24.0                                                                      # her funnels' lips
zf = lambda x: 5.81+.0453*x

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = rn.KINDS
TT = [(75.4, 8.75), (61.1, 11.75), (-72.9, 8.95), (-88.0, 5.95)]; RB = 4.62
S4 = [(12.1, -2.8, 0), (10.35, -26.4, 0), (9.05, -44.2, pi)]; S4C = -61.2
SP = [(12.45, 13.8)]; PC = (-1.5, -51.6)
SU = [(10.85, 22.5), (12.75, -16.2)]
SEATS = [('bl15', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('bl15u', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('bl15', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('bl15', 'Turret_4', 0, TT[3][1], TT[3][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S4): SEATS.append(('qf4', f'Four_{s}{i+1}', sg*x, D1+.06, z, a))
SEATS.append(('qf4', 'Four_C', 0, D1+.06, S4C, pi))
for sg, s in ((1, 'P'), (-1, 'S')): SEATS.append(('pom8', f'Pom_{s}', sg*SP[0][0], D1+.35, SP[0][1], 0))
SEATS.append(('pom8', 'Pom_A', PC[0], PF+.1, PC[1], pi))
SEATS.append(('up20', 'Up_B', 0, TT[1][1]+4.59, TT[1][0]-5.05, 0))
for i, (x, z) in enumerate(SU):
    for sg, s in ((1, 'P'), (-1, 'S')): SEATS.append(('up20', f'Up_{s}{i+1}', sg*x, D1+.06, z, sg*pi/2))
SEATS.sort(key=lambda s: s[1])          # as Blender writes them out, so the sheet and the model stand in one order

SHEET = {'main': ['bl15', 'bl15u'], 'sec': [], 'names': ['A', 'B', 'X', 'Y'], 'on': {'Up_B': 'turret 1'}, 'aa': [
    ('qf4', '4" QF Mk XVI twin', 102, 3.0, 5500, 'sec', (-.175, 1.40), ['Her seven twin 4-inch Mk XVI HA in their Mk XIX mountings: three a side along her shelter', 'deck and one on her centreline forward of X.'], 'dp'),
    ('pom8', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pompom', (-.17, 1.40), ['Her three eight-barrelled pom-poms: one a side abreast her funnels, and one on its own', 'platform abaft her after control.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 20, -2), 6.9), 'bow': ((104, 36, 206), (0, 8, 36), 32), 'quarter': ((-108, 42, -212), (0, 8, -34), 32), 'port': ((380, 20, 0), (0, 12, 0), 42), 'stbd': ((-380, 20, 0), (0, 12, 0), 42), 'top': ((0, 390, 0), (0, 0, .01), 40), 'bridge': ((36, 32, 78), (0, 17, 34), 36),
         'brsd': ((44, 22, 36), (0, 18, 36), 36), 'brbk': ((-34, 38, 6), (0, 20, 32), 40), 'mid': ((52, 36, 16), (0, 11, -8), 46), 'mid2': ((-46, 34, -44), (0, 12, -14), 46), 'after': ((34, 32, -78), (0, 12, -44), 40), 'aftp': ((40, 16, -44), (0, 13, -44), 40), 'side': ((70, 11, 2), (12, 7, -6), 50), 'under': ((46, -20, -176), (0, -6, -104), 34),
         'fcsl': ((26, 26, 140), (0, 8, 98), 40), 'stern': ((34, 20, -176), (0, 5, -104), 34), 'fun': ((30, 34, -10), (0, 16, 10), 44), 'top_': ((20, 44, 54), (0, 32, 33), 32)}
LAMPS = []
oval_ = lambda hw, hl, z, n=44, sq=.35: [(x, z+q) for x, q in oval(hw, hl, n, sq)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=44, up=9, across=12); H.crease = 40; out.append(H)
    dk(top, lambda z: 'wood' if z < 125 else 'deck'); dk(low, lambda z: 'wood')
    underwater(out); sides(out); forecastle(out); barbettes(out); shelter(out); conning(out); bridge(out); foremast(out); funnels(out); midships(out); boats(out); control(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl15': 28, 'bl15u': 28, 'qf4': 28, 'pom8': 30, 'up20': 30})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(5.9*m, FR(-74), 3.6*m, 6.9*m, FR(-103.2), 3.45*m, ((FR(-101.0), 4.2*m, 6.05*m),), 9.0), (2.6*m, FR(-92), 2.9*m, 3.45*m, FR(-115.6), 2.35*m, ((FR(-113.4), 1.15*m, 3.35*m),), 8.0)])
    # the frame of her deadwood that runs aft to her rudder's heel, her rudder hung balanced on it
    K.box(.5, .5, 7.6, 0, -6.3, -114.6, .1, 'hull')
    rudder(K, [(-8.95, -118.0), (-7.4, -117.5), (-3.7, -117.4)], [(-8.95, -123.6), (-7.0, -124.4), (-3.4, -124.9)], .72, x=0); K.lathe([(.5, -4.4), (.5, -2.6)], 0, 0, -119.3, 'y', 22, 'hull')
    bilge_keel(K, L, -46, 42, y=lambda z: -7.95+.0011*abs(z)**1.6, d=.9)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y, L.z(L.stem((y+9.0)/FT))+.02) for y in [lerp(-7.9, 8.5, i/24) for i in range(25)]], .12, 8, 'hull'); up = [z for z in [lerp(ZB, 130.6, i/120) for i in range(121)]]; lo = [lerp(-130.9, ZB-.05, i/60) for i in range(61)]
    for sg in (1, -1):
        for zz in (up, lo):
            F.tube([(sg*(ME(z)+.015), SH(z)+.012, z) for z in zz], .06, 6, 'grey'); F.tube([(sg*(ME(z)-.32), MD(ME(z)-.32, z)+.05, z) for z in zz[2:-2]], 1, mat='grey', sq=(.06, .1))
        # her armour: the lip along the head of the belt, the thinner strakes before and abaft it, the vertical butts
        for q in ([(z, 1.62) for z in [lerp(-84, 72, i/90) for i in range(91)]], [(z, 3.52) for z in [lerp(ZB, 86, i/76) for i in range(77)]], [(z, .9) for z in [lerp(72, 103, i/24) for i in range(25)]], [(z, 1.2) for z in [lerp(-104, -84, i/16) for i in range(17)]]): F.tube([(sg*(L.half(z, v)+.02), v, z) for z, v in q], 1, mat='grey', sq=(.11, .1))
        for z, a, b in ((86, 1.6, 3.5), (72, .9, 1.62), (-84, 1.2, 1.62)): F.tube([(sg*(L.half(z, v)+.02), v, z) for v in [lerp(a, b, i/5) for i in range(6)]], 1, mat='grey', sq=(.1, .1))
        for z0, z1, n, v in ((-124, -46, 33, 2.55), (88, 122, 20, 4.9), (52, 84, 16, 5.0), (-38, 48, 34, 4.95), (92, 118, 14, 2.9)): [side_port(F, L, sg, z, v+max(0, (SH(z)-(3.6 if z < ZB else 6.45))*.6), .16) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (98, 56, 34, -24, -66, -100):                                                          # rungs up her side
            v = .8
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in range(-112, 116, 12): h = 4.4 if z > ZB else 2.2; F.tube([(sg*(L.half(z, h)-.05), h, z), (sg*(L.half(z, h)+.1), h-.1, z), (sg*(L.half(z, 1.9)+.1), 1.9, z)], .05, 6, 'grey')
        # the soil pipes and the scupper trunks that ran down her side by her galley, her accommodation ladders
        for z in (-9.0, 13.2): F.beam((sg*(L.half(z, 5.9)+.1), 6.0, z), (sg*(L.half(z, 1.8)+.12), 1.75, z), .26, .5, 'grey')
        for z0, z1 in ((-20.5, -28.5), (-91.0, -98.0)):
            v = SH(z0)-.1; F.stairs((sg*(L.half(z1, 1.6)+.62), 1.55, z1), (sg*(ME(z0)+.62), v, z0), .75); o = side([(ME(z0)-.02, z0-.1), (ME(z0)+1.1, z0-.1), (ME(z0)+1.1, z0+1.3), (ME(z0)-.02, z0+1.3)], sg); deck_plate(F, o, v+.03, .07); lines_on(F, [(sg*(ME(z0)+1.05), z0-.1), (sg*(ME(z0)+1.05), z0+1.25)], v+.03, h=.95, every=1.2)
        # boat booms stowed along her side, the paravane derricks, the fairleads forward
        F.tube([(sg*(L.half(z, 5.7)+.24), 5.7, z) for z in [lerp(64, 48, i/8) for i in range(9)]], .13, 10, 'wood'); [F.cube(.42, .12, .14, sg*(L.half(z, 5.7)+.1), 5.52, z, 'grey') for z in (62, 56, 50)]
        # her anchors in their hawses: two to starboard, one to port
        for z in ((118.6,) if sg > 0 else (118.6, 111.6)):
            v = SH(z)-1.75; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
            with F.at(T(sg*(x+.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
                F.lathe([(.74, -.24), (.9, -.1), (.9, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.75, .2), .3, .28, 'dark'); F.box(1.9, .42, .36, 0, -1.82, .22, .06, 'dark')
                for q in (-1, 1): F.side([(.06, -1.76), (.42, -1.76), (.37, -.85), (.24, -.5), (.09, -.85)], .3, q*.74, mat='dark')
    # the admiral's stern walk's ladder, her name's place left bare; the boom at her stem
    F.lathe([(.5, -.4), (.58, -.26), (.58, .26), (.5, .4), (.36, .32), (.36, -.32), (.5, -.4)], 0, SH(130)+.5, 129.8, 'z', 24, 'grey')
    for sg in (1, -1): F.rod((sg*.3, SH(-131)+.0, -131.25), (sg*.3, .5, -131.3), .03, 6, 'rail')
    [F.rod((-.3, .6+.34*i, -131.3), (.3, .6+.34*i, -131.3), .018, 5, 'rail') for i in range(13)]


def holes_(F, pts, y, gaps=()): rails(F, pts, y, holes=gaps, every=1.75)


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); X, Z = 1.75, 100.2
    for sg in (1, -1):
        h, w = (sg*3.0, 117.6), (sg*X, Z+1.6); n = 34; F.cable([(lerp(h[0], w[0], i/n), on(2.6, lerp(h[1], w[1], i/n))+.15, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*(X-.3), on(1.6, Z-1.6)+.3, Z-1.7), (sg*1.3, on(1.2, Z-3.0)+.2, Z-3.4)], .11)
        F.lathe([(.7, 0), (.7, .18), (.5, .33), (.32, .33), (.32, .02), (0, .02)], sg*1.3, on(1.2, Z-3.8), Z-3.8, 'y', 24, 'grey'); capstan(F, sg*X, Z, .95)
        F.lathe([(1.0, -.02), (1.05, .1), (.85, .22), (.6, .22), (.55, .02), (0, .02)], sg*3.2, on(3.0, 118.2), 118.2, 'y', 28, 'grey')               # the hawsepipe's mouth in her deck
        for z in (113.6, 108.6): xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.56, .36, 1.1, xx, on(2.6, z)+.2, z, .04, 'grey'); F.beam((xx, on(2.6, z)+.34, z), (xx, on(2.6, z)+.74, z-.44), .09, .09, 'dark')
        o = [(sg*(lerp(3.0, X, (117.6-z)/16)+e), on(2.6, z)+.02, z) for z, e in [(117, .75), (112, .75), (107, .75), (102, .9)]+[(102, -.8), (107, -.7), (112, -.7), (117, -.75)]]; F.add(o, [tuple(range(8)) if sg < 0 else tuple(range(8))[::-1]], 'deck')
        for x, z, r, hh in ((1.0, 124.6, .28, .85), (3.0, 122.2, .28, .85), (5.2, 104.4, .4, 1.0), (6.6, 96.0, .42, 1.1), (8.2, 88.8, .4, 1.0), (4.4, 91.8, .36, .95), (6.4, 83.8, .45, 1.15), (9.7, 80.6, .4, 1.0), (7.3, 68.2, .45, 1.15), (9.6, 66.0, .36, .95), (8.0, 54.2, .4, 1.0), (10.8, 56.6, .4, 1.05), (11.6, 47.0, .4, 1.0), (9.3, 44.6, .34, .9)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((3.6, 94.6), (6.2, 90.0), (9.4, 60.8), (10.2, 50.6)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        for x, z, a in ((6.6, 80.4, 0), (8.2, 70.6, 0), (8.0, 65.4, sg*.6), (6.4, 55.6, 0), (9.6, 52.4, sg*pi/2)): ready_box(F, sg*x, on(x, z), z, 1.2, .9, .55, a)
        for x, z, a in ((7.2, 73.0, sg*.5), (7.0, 58.4, sg*.7)): cable_drum(F, sg*x, on(x, z), z, a, .6, .9)
        # the tall ventilating trunks stood round her barbettes, their mushroom heads
        x, z = sg*(ME(110.0)-.65), 110.0; v = on(6, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.3, z), (x+sg*.2, v+2.8, z), (x+sg*.8, v+3.0, z), (x+sg*1.3, v+2.9, z)], .08, 9, 'grey')
        paravane_(F, sg*(ME(50)-1.3), on(12, 50)+.62, 50.0, 0.0); hosereel(F, sg*9.0, on(9.0, 58.6), 58.6, sg*pi/2, .34, .5)
        # her breakwaters: the after one runs back from A's barbette to her side, the forward one is a tall wedge of plate before him
        for q, hh in (([(5.1, 67.6), (7.4, 65.4), (11.4, 61.4)], 1.0), ([(3.6, 90.0), (6.2, 86.2), (8.8, 82.0)], 1.25), ([(3.2, 80.0), (9.0, 73.4)], .8) if False else ([(3.6, 90.0), (0, 90.0)], 1.25)):
            q = [(sg*a, b) for a, b in q]; top = lambda a, b: on(a, b)+hh; F.wall(q, lambda a, b: on(a, b)-.05, top, .05); F.tube([(a, top(a, b), b) for a, b in q], .05, 6, 'grey')
            for (a, b), (c, d) in zip(q, q[1:]):
                l = math.dist((a, b), (c, d)); nx, nz = (d-b)/l, -(c-a)/l; s_ = -1 if nz > 0 else 1; k_ = max(1, int(l/1.3))
                for i in range(k_): t = (i+.5)/k_; x, z = lerp(a, c, t), lerp(b, d, t); F.rod((x, on(x, z)+hh*.9, z), (x+nx*s_*.8, on(x, z)+.02, z+nz*s_*.8), .035, 6, 'grey')
    capstan(F, 0, 105.2, .7)
    for x, z, w, l in ((0, 109.6, 1.4, 1.8), (0, 96.0, 1.4, 1.8), (-2.2, 113.2, .8, 1.1)):
        b = on(0, z)+.02; F.loft([[(x-w*.5, b, z-l*.5), (x+w*.5, b, z-l*.5), (x+w*.5, b+.55, z-l*.5), (x-w*.5, b+.55, z-l*.5)], [(x-w*.5, b, z+l*.3), (x+w*.5, b, z+l*.3), (x+w*.5, b+.45, z+l*.3), (x-w*.5, b+.45, z+l*.3)], [(x-.06, b, z+l*.9), (x+.06, b, z+l*.9), (x+.06, b+.08, z+l*.9), (x-.06, b+.08, z+l*.9)]], 'grey')
    # the sided shelters for her deck's gear either hand of A's muzzles, sloped like tent roofs
    for sg in (1, -1):
        o = side([(3.3, 88.6), (5.8, 85.2), (4.0, 83.8), (1.7, 87.4)], sg); F.prism(o, lambda x, z: on(x, z)-.04, lambda x, z: on(x, z)+(1.3 if abs(x) > 3.2 and z > 84.9 else .4), 'grey', bottom=False)
    a, b = 129.4, on(0, 129.4); F.tube([(0, b, a), (0, b+6.2, a+.35)], .055, 8, 'grey'); [F.rod((q*.4, b, a-1.0), (0, b+2.4, a+.12), .025, 5, 'grey') for q in (1, -1)]
    K_.gear(F, [FR(z) for z in (127, 114, 98, 78, 58)], [FR(z) for z in (123.4, 104, 74, 50)])
    zz = [lerp(41.0, 129.6, i/52) for i in range(53)]
    for sg in (1, -1): lines_on(F, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, every=1.8)


# ---- the rings under her turrets ----------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); rng = random.Random(5)
    for i, (z, y1) in enumerate(TT):
        fd = 1 if z > 0 else -1; b = on(0, z); K_.barbette(A, FR(z), y1-.17, RB, RB+.02); A.lathe([(RB+.1, b-.3), (RB+.1, b+.28), (RB+.05, b+.28)], 0, 0, z, 'y', 72, 'dark')
        tall = y1-b > 4
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            for s in (1, -1):
                if tall:
                    for a in ((.34, .62, 1.9, 2.15, 2.4) if fd > 0 else (.5, .85, 1.5, 2.2)): trunk(A, RB, b, y1-(1.0 if a < 1 else 1.6), s*a, .62, .5)
                    A.push(RY(s*1.25)); A.rungs(0, b+.3, y1-.5, RB, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*2.75)); A.door(0, b+.22, RB-.02, 'z+', .68, 1.55); A.pop()
                    for a in (.1, 1.65): A.push(RY(s*a)); A.port(0, b+2.9, RB, 'z+', .15); A.pop()
                for a, h in ((.75, 1.0), (1.35, .8), (2.5, 1.15)): r = RB+1.25; mushroom(A, s*r*math.sin(a), on(r*math.sin(a)*s, z+fd*r*math.cos(a)), r*math.cos(a), .26, h)
            if tall: [A.ring(RB+.03, .028, 0, lerp(b, y1, t), 0, 'y', 72, 4, 'grey') for t in (.38, .72)]


# ---- her shelter deck, the walls under it ----------------------------------------------------------------------------------------
DG = [(0, -65.2), (1.5, -64.85), (2.8, -64.1), (3.8, -63.0), (8.2, -53.6), (14.05, -43.4)]                     # the wedge she carries aft over her quarterdeck
SDK = DG+[(14.35, -42.0), (14.55, -28.0), (13.55, -27.2), (13.55, -20.0), (14.55, -19.0), (14.75, -14.8), (13.1, -13.6), (13.1, -9.6), (14.55, -8.4), (14.5, .2), (13.35, 1.2), (13.35, 7.4)]
SDK += [(SP[0][0]+3.45*math.cos(t), SP[0][1]+3.45*math.sin(t)) for t in [lerp(-1.18, 1.18, i/14) for i in range(15)]]+[(13.9, 18.6), (13.75, 22.6), (11.5, 25.6), (11.2, 35.6), (7.2, 40.0)]
WALL = DG+[(14.05, -41.9), (14.3, -28.0), (13.35, -27.2), (13.35, -20.0), (14.3, -19.0), (14.35, -14.8), (12.9, -13.6), (12.9, -9.6), (14.25, -8.4), (14.2, .2), (13.15, 1.2), (13.0, 19.0), (11.2, 25.4), (10.0, 34.6), (7.1, 39.9)]


def shelter(out):
    A = P('Shelter_Deck'); out.append(A); rng = random.Random(3)
    full = lambda q: q[1:]+[(0, q[-1][1])]+[(-x, z) for x, z in q[1:][::-1]]+[q[0]]
    W, O = full(WALL), full(SDK); foot = lambda x, z: on(x, z)-.05 if z > ZB+.02 else L.main_y(z)+.0
    # her side under it, foot on her upper deck abaft the break and on her forecastle deck before it
    A.prism(W, lambda x, z: (L.deck(x, z, z < ZB+.2))-.06, D1-.06, 'grey', bottom=False, top=False); deck_plate(A, O, D1, .11, 'wood'); aft = [q for q in WALL if q[1] < ZB-.5]
    for v in (6.42,): A.tube([(x*1.003, v, z-.02) for x, z in mirror(aft[::-1])] if False else [(-x*1.003, v, z-.02) for x, z in aft[::-1]]+[(x*1.003, v, z-.02) for x, z in aft[1:]], .045, 5, 'grey')
    # the dark steel laid round her guns and her funnels in place of teak
    for sg in (1, -1):
        for o in ([(8.0, -33.2), (14.45, -33.2), (14.45, -28.0), (13.45, -27.1), (13.45, -20.0), (14.45, -19.0), (14.6, -14.9), (13.0, -13.7), (11.4, -13.7), (11.4, -23.4), (5.6, -23.4), (5.6, -32.0), (8.0, -32.0)],): A.prism(side(o, sg), D1+.004, D1+.012, 'deck', bottom=False)
        o = [(0, -8.5), (14.45, -8.5)]+[q for q in SDK if q[1] > -8.4]+[(0, 40.0)]; A.prism(side([(x*.994, z) for x, z in o], sg), D1+.004, D1+.012, 'deck', bottom=False)
    seg = lambda z0, z1: next(i for i in range(len(WALL)-1) if abs(WALL[i][1]-z0) < .06 and abs(WALL[i+1][1]-z1) < .06)
    lowr = lambda x, z: L.deck(x, z, z < ZB+.2)
    d1, d2 = seg(-63.0, -53.6), seg(-53.6, -43.4)
    fit(A, WALL, lowr, 6.3, [(d1, .2, 's'), (d1, .42, 's'), (d1, .62, 'd'), (d1, .84, 's'), (d2, .1, 's'), (d2, .26, 'l'), (d2, .4, 's'), (d2, .6, 'd'), (d2, .8, 's'), (1, .5, 's'), (2, .5, 's')])
    fit(A, WALL, 6.45, D1-.1, [(d1, .12, 's'), (d1, .3, 's'), (d1, .5, 's'), (d1, .7, 's'), (d1, .88, 's'), (d2, .08, 's'), (d2, .24, 's'), (d2, .36, 'd'), (d2, .52, 's'), (d2, .7, 'g'), (d2, .86, 's'), (0, .5, 's'), (1, .5, 's'), (2, .5, 's')])
    a, b, c, d, e, f, g = seg(-41.9, -28.0), seg(-27.2, -20.0), seg(-19.0, -14.8), seg(-13.6, -9.6), seg(-8.4, .2), seg(1.2, 19.0), seg(25.4, 34.6)
    fit(A, WALL, on, D1-.1, [(a, t, w) for t, w in ((.06, 's'), (.14, 's'), (.24, 'd'), (.34, 's'), (.44, 's'), (.54, 'g'), (.62, 'h'), (.72, 's'), (.82, 's'), (.92, 'b'))]+[(b, .12, 's'), (b, .3, 'G'), (b, .55, 's'), (b, .76, 'd'), (b, .92, 's'), (c, .25, 's'), (c, .7, 's'), (d, .5, 'G'), (e, .1, 's'), (e, .26, 'd'), (e, .42, 's'), (e, .6, 'G'), (e, .84, 's')]
        +[(f, t, w) for t, w in ((.05, 's'), (.13, 'G'), (.24, 's'), (.32, 'd'), (.42, 's'), (.52, 'G'), (.64, 's'), (.73, 'h'), (.82, 's'), (.93, 'd'))]+[(f+1, .3, 's'), (f+1, .7, 's'), (g, .12, 's'), (g, .3, 'd'), (g, .5, 's'), (g, .68, 's'), (g, .86, 'l'), (g+1, .3, 's'), (g+1, .7, 's')])
    for sg in (1, -1):
        # the open embrasures her 5.5-inch once looked out of, their lids turned up; the bays under the pom-poms
        for z in (-36.8, -24.4, -5.6, 5.4): x = next(lerp(p[0], q[0], (z-p[1])/(q[1]-p[1])) for p, q in zip(WALL, WALL[1:]) if p[1] <= z <= q[1] and q[1]-p[1] > 1); A.push(T(sg*x, 8.75, z) @ RY(sg*pi/2)); A.box(1.7, .95, .05, 0, 0, .0, .04, 'grey'); A.box(1.5, .76, .03, 0, 0, .02, .03, 'black'); A.push(T(0, .46, .03) @ RX(-.9)); A.box(1.5, .7, .03, 0, .36, 0, .01, 'grey'); A.pop(); A.pop()
        X, Z = SP[0]; r = 3.3; n = 14
        for i in range(n):                                                      # corbels of the round bay, down to her side
            t = lerp(-1.1, 1.1, i/(n-1)); a_, b_ = (X+r*math.cos(t), Z+r*math.sin(t)); xw = 13.0; bracket(A, (sg*xw, b_), (sg*a_, b_), D1-.1, 1.7*max(.25, (a_-xw)/3), .06) if a_ > xw+.3 else None
        A.lathe([(1.9, -.02), (1.9, .27), (1.78, .3), (0, .3)], sg*X, D1, Z, 'y', 44, 'grey'); A.bolts(28, 1.84, sg*X, D1+.27, Z, r=.026)
        c_ = [(X+3.3*math.cos(t), Z+3.3*math.sin(t)) for t in [lerp(-1.9, 1.9, i/26) for i in range(27)]]; shield(A, side(c_, sg), D1-.05, D1+.95, every=1.2)
        for x, z, _ in S4: A.lathe([(1.5, -.02), (1.5, .04), (0, .04)], sg*x, D1, z, 'y', 40, 'grey')
        for x, z in SU: A.lathe([(1.25, -.02), (1.25, .04), (0, .04)], sg*x, D1, z, 'y', 36, 'grey')
        # splinter shields: round the rocket mountings, before the after pair of 4-inch
        for (x, z), a0, a1 in ((SU[0], -1.5, 1.2), (SU[1], -1.35, 1.35)): r = 2.35 if z > 0 else 1.95; shield(A, side([(x+r*math.cos(t), z+r*math.sin(t)) for t in [lerp(a0, a1, i/14) for i in range(15)]], sg), D1-.04, D1+1.0, every=1.1)
        shield(A, side([(9.9, -50.4), (12.7, -45.4), (14.05, -43.0), (14.15, -41.2)], sg), D1-.04, D1+1.05, every=1.2)
        # what stands about the deck
        for x, z, a in ((13.6, -30.6, sg*pi/2), (12.4, -21.6, 0), (9.7, -21.8, 0), (13.7, -6.8, sg*pi/2), (13.6, .0-.4, sg*pi/2), (9.4, .6, 0), (9.6, -6.6, 0), (9.2, 17.4, sg*pi/2), (9.0, 27.4, sg*pi/2), (9.0, 29.0, sg*pi/2), (12.3, 26.0-.6, sg*.6), (6.8, -48.4, 0), (4.0, -58.6, 0), (12.0, -47.0, sg*.5), (10.4, -18.0, sg*pi/2), (10.4, -14.6, sg*pi/2)): ready_box(A, sg*x, D1, z, 1.15, .95, .55, a)
        for x, z, w, l in ((8.6, -37.6, .95, 1.3), (5.4, -47.2, 1.0, 1.4), (2.6, -57.4, .9, 1.2), (9.6, 32.2, 1.0, 1.4), (8.4, 7.4, .9, 1.2), (9.6, -10.8, 1.0, 1.4)): hatch(A, sg*x, D1, z, w, l)
        for x, z, r, h in ((5.0, -52.8, .4, 1.0), (7.4, -51.0, .34, .9), (3.0, -60.4, .34, .9), (10.9, -37.0, .4, 1.05), (12.4, -36.0, .3, .85), (7.4, -20.6, .36, .95), (9.9, 9.6, .4, 1.0), (7.0, 28.6, .4, 1.0), (10.4, 34.0, .36, .95), (12.6, -11.4, .3, .8), (8.8, 24.6, .5, 1.2), (10.6, -31.2, .36, .9)): mushroom(A, sg*x, D1, z, r*.85, h)
        for x, z, yw in ((7.6, -34.4, .4), (9.0, 3.4, 1.2), (8.6, 20.2, 1.0), (6.6, -55.0, 2.6)): cowl(A, sg*x, D1, z, sg*yw, .3, 1.7)
        for z0, z1, x in ((-55.0, -52.6, 8.9), (-48.0, -45.6, 12.95)):                                      # ladders down on to her quarterdeck
            pass
        for (x, z0, z1) in ((10.6, 39.4, 36.9),): A.stairs((sg*x, on(x, z0), z0), (sg*x, D1, z1), .75)
        hosereel(A, sg*8.2, D1, -41.2, sg*pi/2, .34, .5); hosereel(A, sg*10.6, D1, 28.2+2, sg*pi/2, .34, .5); cable_drum(A, sg*11.9, D1, -39.6+1.6, 0, .55, .8)
        quad05(A, sg*6.7, D1+.42, -39.4, sg*2.2); A.lathe([(1.45, -.02), (1.45, .4), (1.4, .44), (0, .44)], sg*6.7, D1, -39.4, 'y', 36, 'grey')
        A.stairs((sg*12.05, L.deck(12, -48.8, True), -50.6), (sg*12.05, 6.5, -47.6), .75) if False else None
        # carley floats: racked on the forward house's wall, laid flat amidships
        for x, z in ((11.0, -34.6), (9.0, 11.4)): raft_flat_(A, sg*x, D1, z)
    ho = [(s*x, z, r) for s in (1, -1) for x, z, r in ((SP[0][0], SP[0][1], 3.6), (SU[0][0], SU[0][1], 2.7), (SU[1][0], SU[1][1], 2.35), (10.6, 37.6, 1.5), (12.3, -46.4, 5.2))]+[(0, 40, 7.6)]
    rails(A, [(x-.12*(1 if x > 0 else -1 if x < 0 else 0), z+(.12 if z < -60 else 0)) for x, z in O], D1, holes=ho, every=1.8)


def raft_flat_(p, x, y, z):
    from usn_cruiser import raft_flat
    for k in range(2): raft_flat(p, x, y+.24+.4*k, z, 1.5, 2.7, .18)


# ---- her conning tower and the house before her bridge ---------------------------------------------------------------------------------
HO = [(6.2, 38.6), (7.05, 40.2), (6.5, 43.9), (4.7, 47.3), (0, 47.3)]
CE = lambda k=1.0, zc=47.7, hw=3.55, hl=4.25: oval_(hw*k, hl*k, zc, 52, .1)


def conning(out):
    B = P('Conning_Tower'); out.append(B); B.crease = 26
    h = mirror(HO); B.prism(h, lambda x, z: on(x, z)-.06, HF-.05, 'grey', bottom=False, top=False); footband(B, h, on); deck_plate(B, mirror([(6.3, 38.6), (7.2, 40.1), (6.65, 44.0), (4.8, 47.45), (0, 47.45)]), HF, .1)
    [B.tube([(x*1.002, v, z) for x, z in h], .03, 4, 'grey', closed=True) for v in (D1, 12.5)]
    fit(B, HO, on, D1-.1, [(1, .2, 's'), (1, .5, 'd'), (1, .8, 's'), (2, .25, 's'), (2, .7, 's')]); fit(B, HO, D1, 12.4, [(1, .75, 's'), (2, .2, 's'), (2, .5, 'g')]); fit(B, HO, 12.5, HF-.1, [(1, .2, 'g'), (1, .45, 'g'), (1, .75, 's'), (2, .25, 'g'), (2, .55, 's'), (2, .85, 's')])
    for sg in (1, -1):
        for i, t, v in ((1, .36, 11.2), (2, .4, 10.6)):                             # carley floats hung on the wall, one above another
            M_ = wall_at(B, v, HO, i, t, sg)
            with B.at(M_ @ T(0, 0, .26)): B.tube([(x, y, 0) for x, y in rrect(-1.32, -.72, 1.32, .72, .62, 5)], .2, 10, 'canvas', closed=True); [B.beam((e, -.66, .0), (e, .66, .0), .1, .05, 'wood') for e in (-.9, -.6, -.3, 0, .3, .6, .9)]; [B.beam((e, -.95, -.22), (e, .95, -.22), .08, .1, 'grey') for e in (-.8, .8)]
        with B.at(wall_at(B, 8.4, HO, 2, .55, sg) @ T(0, 0, .5)): paravane_(B, 0, 0, 0, pi/2, 3.0); [B.beam((e, -.1, -.5), (e, -.1, .1), .1, .1, 'grey') for e in (-.9, .9)]
        quad05(B, sg*5.4, HF, 42.3, sg*.9); shield(B, side([(6.35, 38.9), (7.05, 40.2), (6.55, 43.9), (5.2, 46.6)], sg), HF-.05, HF+1.0, every=1.1); ready_box(B, sg*4.0, HF, 40.6, .9, .8, .45, 0)
    # the tower itself: the oval of thick plate, its foot stepped out, slits round its head, the hood that looks over it
    b = on(0, 48)-.2
    B.loft([[(x, v, z) for x, z in CE(k)] for v, k in ((b, 1.1), (D1+.25, 1.1), (D1+.35, 1.0), (15.4, 1.0), (15.42, 1.05), (CT1-.12, 1.05), (CT1, 1.03))], 'grey'); [B.tube([(x, v, z) for x, z in CE(k)], .035, 5, 'grey', closed=True) for v, k in ((D1+.3, 1.1), (12.7, 1.003), (15.42, 1.055), (CT1-.06, 1.05))]; footband(B, CE(1.1), on)
    for i in range(24):                                                       # her plates' butts
        if i % 4 == 0: a = 2*pi*i/24+.13; x, z = 3.55*math.sin(a)*1.002, 47.7+4.25*math.cos(a)*1.002; B.beam((x, D1+.4, z), (x, 15.3, z), .1, .025, 'grey')
    def slits(v, R, zc, hw, hl, w=.62, h_=.14):
        for a in R: x, z = hw*math.sin(a), zc+hl*math.cos(a); yw = math.atan2(math.sin(a)/hw, math.cos(a)/hl); B.push(T(x, v, z) @ RY(yw)); B.box(w+.18, h_+.14, .1, 0, 0, .0, .03, 'grey'); B.cube(w, h_, .03, 0, 0, .05, 'black'); B.box(w+.24, .04, .16, 0, h_*.5+.1, .05, .01, 'grey'); B.pop()
    slits(17.2, [s*a for s in (1, -1) for a in (.18, .5, .85, 1.25, 1.7)], 47.7, 3.72, 4.46)
    deck_plate(B, CE(1.0), CT1+.02, .06)
    c2 = lambda k, v: [(x, v, z) for x, z in oval_(2.25*k, 2.5*k, 47.0, 44, .1)]; B.loft([c2(1, CT1-.02), c2(1, 19.3), c2(.96, 19.42), c2(.7, 19.44)], 'grey'); B.tube(c2(1.005, 19.3), .03, 5, 'grey', closed=True); slits(18.9, [s*a for s in (1, -1) for a in (.2, .6, 1.05)], 47.0, 2.25, 2.5, .5, .12)
    zc = 46.0; B.lathe([(1.75, 0), (1.62, .12), (1.62, .4), (0, .4)], 0, 19.4, zc, 'y', 40, 'grey')                                 # the revolving hood, faceted, its fifteen-foot rangefinder across the back of it
    q = [(-1.7, 19.8), (1.05, 19.8), (1.75, 20.3), (1.75, 20.85), (.7, 22.15), (-1.7, 22.15)]; R = [[(x, y, zc+z) for z, y in (q if x < 0 else q)] for x in (-1.5, 1.5)]; B.loft([[(x*k, y, zc+z) for z, y in q] for x, k in ((-1.62, 1), (1.62, 1))], 'grey')
    [B.tube([(x, y, zc+z) for z, y in q], .035, 5, 'grey', closed=True) for x in (-1.62, 1.62)]
    for x in (-.85, 0, .85): B.push(T(x, 20.58, zc+1.76)); B.box(.5, .26, .06, 0, 0, 0, .02, 'grey'); B.cube(.36, .12, .02, 0, 0, .035, 'black'); B.pop()
    B.lathe([(.34, -2.6), (.4, -2.56), (.4, -2.1), (.33, -2.0), (.33, 2.0), (.4, 2.1), (.4, 2.56), (.34, 2.6), (0, 2.6)], 0, 21.7, zc-1.15, 'x', 24, 'grey')
    for s in (-1, 1): B.cyl(.2, .1, s*2.34, 21.7, zc-.76, 'z', 18, .012, 'grey'); B.cyl(.14, .05, s*2.34, 21.7, zc-.7, 'z', 16, .006, 'glass'); B.rungs(s*1.62, 19.9, 22.0, zc-.7, 'x+' if s > 0 else 'x-', .36, .3, .1)
    for s in (1, -1): lookout(B, s*2.75, CT1, 49.6, s*.5)
    lines_on(B, [(x*1.0, z) for x, z in CE(1.0) if z < 46.4][::1][:1] or [(0, 0)], CT1) if False else None
    B.push(T(0, 0, 47.7) @ RY(pi*.62)); B.rungs(0, HF+.3, CT1-.1, 3.62, 'z+', .42, .33, .16); B.pop()


# ---- her bridge ------------------------------------------------------------------------------------------------------------------------
B1 = [(5.2, 26.0), (5.9, 27.4), (5.9, 34.0), (5.0, 38.4), (5.0, 40.0)]
B2 = [(3.3, 28.7), (3.75, 29.6), (3.75, 36.4), (2.9, 38.9), (1.3, 39.9), (0, 40.0)]
P2 = [(5.3, 25.8), (6.3, 27.3), (6.3, 34.1), (5.5, 38.7), (5.5, 41.0)]
P3 = [(3.4, 26.2), (4.9, 27.0), (5.0, 33.5), (4.7, 36.8), (3.2, 39.4), (1.4, 40.3), (0, 40.45)]
B3 = [(2.5, 31.6), (2.95, 32.2), (2.95, 36.4), (2.3, 38.2), (1.1, 39.0), (0, 39.1)]
P4 = [(2.4, 28.6), (3.75, 29.3), (3.85, 33.0), (3.6, 35.0), (2.9, 35.6)]
CP = [(2.55, 33.0), (3.0, 34.2), (3.0, 36.9), (2.2, 38.6), (1.0, 39.35), (0, 39.5)]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; X = lambda s: 'x+' if s > 0 else 'x-'
    o1 = B1+[(-x, z) for x, z in B1[::-1]]; B.prism(o1, D1-.01, D2-.06, 'grey', bottom=False, top=False); footband(B, o1, D1); [B.tube([(x*1.003, v, z) for x, z in o1], .03, 4, 'grey', closed=True) for v in (11.8,)]
    fit(B, B1, D1, D2-.1, [(0, .5, 's'), (1, .08, 's'), (1, .2, 'd'), (1, .32, 's'), (1, .44, 's'), (1, .56, 'g'), (1, .68, 's'), (1, .82, 's'), (1, .93, 'r'), (2, .2, 's'), (2, .5, 's'), (2, .8, 's')])
    [B.door(s*2.6, D1+.2, 26.0, 'z-', .7, 1.6) for s in (1, -1)]; [B.port(s*4.2, D1+1.8, 26.0, 'z-', .16) for s in (1, -1)]
    p2 = P2+[(-x, z) for x, z in P2[::-1]]; deck_plate(B, p2, D2, .11)
    for sg in (1, -1): lines_on(B, [(sg*4.0, 25.95), (sg*5.2, 25.95), (sg*6.18, 27.4), (sg*6.18, 34.1), (sg*5.4, 38.7), (sg*5.4, 40.9)], D2, every=1.5); knees(B, B1[:-1], D2-.1, .4, 1.6, .5) if sg > 0 else None
    # the tall middle of it, rounded at its face: plotting offices below, her admiral's bridge over them
    o2 = mirror(B2); B.prism(o2, D2-.02, D3-.06, 'grey', bottom=False, top=False); footband(B, o2, D2); B.tube([(x*1.003, 15.9, z) for x, z in o2], .03, 4, 'grey', closed=True)
    fit(B, B2, D2, 15.8, [(0, .5, 's'), (1, .1, 'd'), (1, .26, 's'), (1, .42, 's'), (1, .58, 'g'), (1, .72, 's'), (1, .88, 's'), (2, .3, 's'), (2, .7, 's'), (3, .5, 's')]); fit(B, B2, 15.95, D3-.4, [(1, .12, 's'), (1, .3, 's'), (1, .48, 'g'), (1, .64, 's'), (1, .82, 's'), (2, .5, 's')])
    [B.door(s*1.6, D2+.2, 28.7, 'z-', .7, 1.6) for s in (1, -1)]
    for i, t in ((2, .3), (2, .75), (3, .4), (4, .4)):
        for sg in (1, -1):
            with B.at(wall_at(B, 14.9, B2, i, t, sg)): B.box(.7, .5, .05, 0, 0, .01, .02, 'grey'); B.cube(.54, .34, .03, 0, 0, .03, 'glass'); B.cube(.8, .04, .16, 0, .28, .08, 'grey')
    p3 = mirror(P3); deck_plate(B, p3, D3, .11); shield(B, P3+[(-x, z) for x, z in P3[1:-1][::-1]]+[(-P3[0][0], P3[0][1])], D3-.4, D3+1.05, every=1.05); knees(B, B2[1:-1], D3-.3, 1.0, 1.5, .9)
    # her lamps abreast her fore funnel, on brackets off this deck; the look-outs' sights round it
    for sg in (1, -1):
        signal12(B, sg*4.3, D3, 28.2, sg*2.0, 1.3); signal12(B, sg*5.5, D2, 28.4, sg*1.9, 1.3); flagbag(B, sg*2.6, D3, 27.2, 1.8) if sg > 0 else flagbag(B, -2.6, D3, 27.2, 1.8)
        for x, z, a in ((4.45, 34.4, 1.3), (3.7, 37.6, .8), (1.8, 39.7, .3), (4.4, 30.6, 1.6)): target_post(B, sg*x, D3, z, sg*a)
        x, z = sg*4.9, 36.4                                                                                 # the high-angle and pom-pom directors either side of her, on their own round posts from the deck below
        B.lathe([(1.0, 0), (1.0, 2.4), (1.12, 2.7), (1.12, 2.85), (0, 2.85)], x, D2, z, 'y', 36, 'grey'); hacs(B, x, D2+2.85, z, 0, 1.4); B.push(T(x, 0, z) @ RY(sg*pi/2)); B.rungs(0, D2+.3, D2+2.6, 1.0, 'z+', .4, .33, .12); B.pop()
        pomdir(B, sg*4.9, D2, 31.2, sg*.6)
        for x, z, a in ((5.3, 33.6, sg*pi/2), (4.7, 39.4, 0)): ready_box(B, sg*x, D2, z, .95, .85, .48, a)
        B.stairs((sg*4.6, D1, 40.9) if False else (sg*6.55, D1, 32.6), (sg*6.55, D2, 36.0), .7); B.stairs((sg*4.25, D2, 29.6), (sg*4.25, D3, 33.4), .62) if False else B.rungs(sg*3.75, D2+.3, D3-.1, 33.0, X(sg), .42, .33, .12)
        voicepipes(B, sg*1.2, D3, 39.9, pi-sg*.2, 3); lookout(B, sg*4.3, D3, 33.0, sg*1.4); jbox(B, sg*2.95, D3+1.5, 34.2, sg*pi/2, .24, .32, .5, 2); stand_box(B, sg*2.4, D3, 39.2, pi-sg*.5, 0)
    # the admiral's bridge: a windowed house, its own ceiling in it, the roof carried up into the compass platform
    o3 = mirror(B3); B.prism(o3, D3-.01, D4-.05, 'grey', bottom=False, top=False); footband(B, o3, D3); deck_plate(B, [(x*.985, z) for x, z in o3], C3, .08); B.tube([(x*1.003, C3+.3, z) for x, z in o3], .028, 4, 'grey', closed=True)
    fit(B, B3, D3, C3+.1, [(1, .14, 'd'), (1, .36, 's'), (0, .5, 's')]); fit(B, B3, C3+.2, D4-.1, [(1, .3, 'g'), (1, .7, 's')]); [B.door(s*1.3, D3+.2, 31.6, 'z-', .66, 1.6) for s in (1, -1)]
    def windows(o, v, rows, w=.6, h=.78):
        for i, n in rows:
            for k in range(n):
                for sg in (1, -1):
                    t = (k+.5)/n if o[i+1][0] > .01 else 1-(k+.5)/n*.94
                    with B.at(wall_at(B, v, o, i, t, sg)): B.box(w, h, .05, 0, 0, .01, .02, 'grey'); B.cube(w-.15, h-.17, .03, 0, 0, .03, 'glass'); B.cube(w+.1, .04, .18, 0, h/2+.06, .09, 'grey'); B.cube(w-.15, .03, .03, 0, 0, .05, 'grey') if k % 2 else B.lathe([(.15, .046), (.13, .06), (0, .06)], 0, .04, 0, 'z', 16, 'glass')
    windows(B3, D3+1.55, ((1, 0), (2, 2), (3, 2), (4, 1))); 
    for z in (34.9, 35.75):
        for sg in (1, -1): B.push(T(sg*2.95, D3+1.55, z) @ RY(sg*pi/2)); B.box(.6, .78, .05, 0, 0, .01, .02, 'grey'); B.cube(.45, .61, .03, 0, 0, .03, 'glass'); B.cube(.7, .04, .18, 0, .45, .09, 'grey'); B.pop()
    # the after gallery with its remote sights, and the compass platform: deep screened, a canopied hut behind it
    o4 = P4+[(-x, z) for x, z in P4[::-1]]; deck_plate(B, o4, D4, .1); shield(B, [(x, z) for x, z in P4[::-1]]+[(-x, z) for x, z in P4], D4-.3, D4+1.1, every=1.0); [bracket(B, (sg*2.9, z), (sg*3.7, z), D4-.1, 1.0, .06) for sg in (1, -1) for z in (32.6, 34.2)]; [bracket(B, (sg*2.0, 31.7), (sg*2.0, 29.0), D4-.1, 1.6, .07) for sg in (1, -1)]
    o5 = mirror(CP); B.loft([[(x*k, v, 35.6+(z-35.6)*k) for x, z in o5] for v, k in ((D4-.6, .97), (D5, 1.0))], 'grey'); deck_plate(B, o5, D5, .1); shield(B, CP+[(-x, z) for x, z in CP[1:-1][::-1]]+[(-CP[0][0], CP[0][1])], D5-.1, D5+1.35, every=.95)
    windows(CP, D5-.62, ((1, 3), (2, 2), (3, 1), (4, 1)), .5, .42); windscreen(B, [(x, z) for x, z in CP[2:]]+[(-x, z) for x, z in CP[2:-1][::-1]], D5+1.35, .17, .3)
    hut = [(1.9, 31.4), (1.9, 34.1)]; ho = hut+[(-x, z) for x, z in hut[::-1]]; B.prism(ho, D4-.0, 26.35, 'grey', bottom=False); deck_plate(B, [(x*1.06, 32.75+(z-32.75)*1.07) for x, z in ho], 26.42, .09); [B.port(s*1.9, 25.2, z, X(s), .15) for s in (1, -1) for z in (32.1, 33.2)]; B.door(-.9, D5+.1, 34.1, 'z+', .62, 1.6); [B.port(s*.9, 25.4, 31.4, 'z-', .15) for s in (1, -1)]
    for sg in (1, -1):
        for x, z, a in ((2.65, 35.2, 1.4), (2.3, 37.9, .7), (3.3, 30.4, 1.9)): target_post(B, sg*x, D5 if z > 33 else D4, z, sg*a)
        lookout(B, sg*2.55, D5, 36.6, sg*1.1); voicepipes(B, sg*1.0, D5, 38.9, pi-sg*.3, 3); duckboard(B, sg*1.6, D5, 36.8, 1.3, 1.5); phone(B, sg*1.92, D5+1.2, 33.7, sg*pi/2); speaker(B, sg*1.95, 25.9, 32.4, sg*pi/2); stand_box(B, sg*1.9, D5, 38.4, pi-sg*.6, 0)
    pelorus(B, 0, D5, 38.3); B.lathe([(.3, 0), (.3, .06), (.2, .1), (.2, .95), (.28, 1.0), (.28, 1.25), (.12, 1.4), (0, 1.4)], 0, D5, 36.4, 'y', 24, 'grey')
    # the walk from her bridge to the house round her conning tower
    w = mirror([(1.1, 39.6), (1.1, 43.6)]); w = [(1.1, 39.7), (1.1, 44.0), (-1.1, 44.0), (-1.1, 39.7)]; deck_plate(B, w, 16.4, .1); [lines_on(B, [(s*1.02, 39.8), (s*1.02, 43.8)], 16.4, every=1.3) for s in (1, -1)]; [pillar(B, s*.95, HF, 16.3, 41.6, .06) for s in (1, -1)]


# ---- her foremast: a tripod, its great top ---------------------------------------------------------------------------------------------
SM = dict(a=(0, D1, 33.2), b=(0, ST+.1, 33.2))
def strut(q, v): t = (v-D1)/(ST-D1); return (q*lerp(3.3, .62, t), v, lerp(25.6, 32.2, t))


def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([SM['a'], SM['b']], .62, 28, 'grey')
    for q in (1, -1):
        M_.tube([strut(q, D1), strut(q, ST)], .42, 22, 'grey'); M_.lathe([(.75, 0), (.75, .1), (.5, .2), (0, .2)], strut(q, D1)[0], D1, strut(q, D1)[2], 'y', 24, 'grey')
        for v in (24.6, 26.4, 28.2, 31.6): x, y, z = strut(q, v); M_.tube([(x, y, z), (0, y, 33.2)], .07, 8, 'grey')
        v = 26.6
        while v < ST-.4: x, y, z = strut(q, v); M_.tube([(x-.2, y, z-.38), (x-.2, y, z-.56), (x+.2, y, z-.56), (x+.2, y, z-.38)], .014, 4, 'rail'); v += .35
    v = 24.4
    while v < ST-.3: M_.tube([(-.2, v, 33.78), (-.2, v, 33.98), (.2, v, 33.98), (.2, v, 33.78)], .014, 4, 'rail'); v += .35
    # the look-outs' platform half way up, its signal yard
    o = mirror([(1.7, 29.4), (2.2, 30.2), (2.2, 32.6), (1.3, 33.9)]); deck_plate(M_, o, TL, .09, 'deck'); lines_on(M_, o+[o[0]], TL, every=1.1); [M_.rod((s*.4, TL-1.5, 32.6), (s*1.9, TL-.08, 30.4), .06, 7, 'grey') for s in (1, -1)]
    # the great top: a flat star of girders, the house on it rounded at its front, a screen at its back, the director over all
    s_ = [(1.8, 26.8), (3.6, 29.0), (3.9, 31.4), (3.7, 34.4), (2.6, 37.2), (1.1, 38.8), (0, 39.0)]; o = mirror(s_); deck_plate(M_, o, ST, .1, 'deck', bottom='grey')
    for q in (1, -1):
        for (x, z), d in (((1.6, 27.1), 1.5), ((3.4, 29.4), 1.6), ((3.7, 33.6), 1.6), ((2.4, 37.0), 1.6), ((.5, 38.7), 1.6)):
            r = math.dist((x, z), (0, 33.2)); M_.push(T(0, ST-.1, 33.2) @ RY(math.atan2(q*x, z-33.2))); M_.side([(.45, 0), (r, 0), (r, -.12), (.55, -d-.3)], .06, 0, mat='grey'); M_.beam((0, -.02, .5), (0, -.02, r), .18, .05, 'grey'); M_.pop()
        lines_on(M_, [(q*.3, 26.9), (q*1.7, 26.95), (q*3.45, 29.1), (q*3.7, 31.0)], ST, every=1.0)
    h = [(1.6, 30.2), (3.0, 31.0), (3.35, 32.6), (3.15, 34.8), (2.2, 37.2), (1.0, 38.4), (0, 38.6)]; H = mirror(h); M_.prism(H, ST, ST+2.0, 'grey', bottom=False, top=False); M_.tube([(x, ST+2.0, z) for x, z in H], .04, 5, 'grey', closed=True); footband(M_, H, ST, .16); deck_plate(M_, H, ST+1.98, .06); [M_.tube([(x*1.003, ST+v, z) for x, z in H], .024, 4, 'grey', closed=True) for v in (.95,)]
    for i, ts in ((2, (.5,)), (3, (.2, .5, .8)), (4, (.3, .75)), (5, (.45,))):
        for t in ts:
            for sg in (1, -1):
                with M_.at(wall_at(M_, ST+1.5, h, i, t, sg)): M_.box(.52, .5, .05, 0, 0, .01, .02, 'grey'); M_.cube(.38, .36, .03, 0, 0, .03, 'glass'); M_.cube(.6, .04, .18, 0, .29, .09, 'grey')
    M_.door(0, ST+.12, 30.2, 'z-', .62, 1.55); y = ST+2.0
    lines_on(M_, [(3.2, 33.6), (3.05, 34.8), (2.1, 37.1), (.95, 38.25), (-.95, 38.25), (-2.1, 37.1), (-3.05, 34.8), (-3.2, 33.6)], y, h=.9, every=1.1)
    zc = 32.7; M_.lathe([(1.95, 0), (1.95, .8), (2.05, .9), (2.05, 1.0), (0, 1.0)], 0, y, zc, 'y', 44, 'grey'); M_.bolts(24, 1.98, 0, y+.86, zc, r=.02)
    q = [(-1.7, y+1.0), (1.35, y+1.0), (1.85, y+1.45), (1.85, y+1.9), (1.0, y+2.75), (-1.7, y+2.75)]; M_.loft([[(x, a, zc+b) for b, a in q] for x in (-1.6, 1.6)], 'grey'); [M_.tube([(x, a, zc+b) for b, a in q], .034, 5, 'grey', closed=True) for x in (-1.6, 1.6)]
    for x in (-.85, 0, .85): M_.push(T(x, y+1.68, zc+1.86)); M_.box(.5, .26, .06, 0, 0, 0, .02, 'grey'); M_.cube(.36, .12, .02, 0, 0, .035, 'black'); M_.pop()
    M_.lathe([(.3, -2.5), (.36, -2.46), (.36, -2.05), (.3, -1.96), (.3, 1.96), (.36, 2.05), (.36, 2.46), (.3, 2.5), (0, 2.5)], 0, y+2.0, zc-1.25, 'x', 24, 'grey'); [M_.cyl(.13, .06, s*2.26, y+2.0, zc-.88, 'z', 16, .006, 'glass') for s in (-1, 1)]
    for v in (3.05, 3.5):                                                 # the two long troughs of her gunnery radar, one over the other
        M_.tube([(-1.9, y+v, zc+.55), (1.9, y+v, zc+.55)], .05, 6, 'grey'); R = [[(x, y+v+.2*math.sin(t), zc+.62+.2*(1-math.cos(t))) for t in [lerp(-1.4, 1.4, i/8) for i in range(9)]]+[(x, y+v+.19*math.sin(t), zc+.64+.2*(1-math.cos(t))) for t in [lerp(1.4, -1.4, i/8) for i in range(9)]] for x in (-1.9, 1.9)]; M_.loft(R, 'dark')
    [M_.rod((s*.9, y+2.7, zc+.4), (s*.9, y+3.75, zc+.56), .045, 6, 'grey') for s in (1, -1)]
    M_.rod((0, y+2.7, zc-1.2), (0, y+4.6, zc-1.2), .04, 7, 'grey'); M_.rod((2.4, y, 36.4), (2.4, y+1.5, 36.4), .025, 6, 'grey'); M_.beam((2.1, y+1.5, 36.4), (2.7, y+1.5, 36.4), .04, .04, 'grey'); M_.lathe([(.12, 0), (.12, .16), (0, .2)], -2.3, y+1.1, 36.6, 'y', 12, 'dark'); M_.rod((-2.3, y, 36.6), (-2.3, y+1.1, 36.6), .02, 5, 'grey')
    yard_on(M_, ST-.35, 29.6, 10.9, .1)
    for q in (1, -1): M_.rod((q*6.0, ST-.35, 29.6), (q*.7, ST-2.2, 31.8), .035, 6, 'grey'); M_.rod((q*3.4, ST-.35, 29.6), (q*3.4, ST, 29.6), .05, 6, 'grey')
    yard_on(M_, TL-.3, 30.0, 6.4, .07)


# ---- her funnels ------------------------------------------------------------------------------------------------------------------------
FU = [(22.3, 3.35, 4.0), (2.8, 3.05, 3.7)]                                                    # where each stands, how wide and how long, halved


def funnels(out):
    B = P('Funnels'); out.append(B); B.crease = 30
    for k, (z, w, l) in enumerate(FU):
        o = lambda g, v, sq=.45: [(x, v, zz) for x, zz in oval_(w*g, l*g, z, 56, sq)]; y0 = D1+2.3; base = rrect(-5.1, z-l-(.95 if k else .9), 5.1, z+l+(1.35 if k else .35), .5, 5); bb = [(x, zz) for x, zz in base]
        B.prism(bb, D1-.02, y0, 'grey', bottom=False); B.tube([(x, y0, zz) for x, zz in bb], .05, 5, 'grey', closed=True); footband(B, bb, D1)
        # the casing at its foot: gratings to her stokeholds, doors, louvres
        for s in (1, -1):
            for e in (-.62, -.22, .18, .58): zz = z+l*e; B.push(T(s*5.1, D1+1.45, zz) @ RY(s*pi/2)); B.box(1.15, .8, .06, 0, 0, .01, .02, 'grey'); [B.cube(1.0, .06, .05, 0, -.3+.12*i, .04, 'dark') for i in range(6)]; B.pop()
            B.door(s*5.1, D1+.18, z-l*.98, 'x+' if s > 0 else 'x-', .66, 1.55); [mushroom(B, s*4.4, y0, z+l*e, .26, .7) for e in (-1.0, 1.0)]
            for e in (-.35, .4): hatch(B, s*4.35, y0, z+l*e, .8, 1.3)
        lines_on(B, [(x*.98, z+(zz-z)*.985) for x, zz in bb]+[(bb[0][0]*.98, z+(bb[0][1]-z)*.985)], y0, h=.9, wires=2, every=1.6)
        B.loft([o(1.12, y0-.02), o(1.12, y0+.35), o(1.0, y0+.75), o(1.0, FT1-.55), o(1.035, FT1-.5), o(1.05, FT1-.05), o(1.03, FT1), o(.95, FT1), o(.93, FT1-2.6)], 'grey', caps=False); B.tube(o(1.045, FT1-.03), .06, 6, 'dark', closed=True)
        c = o(.935, FT1-2.5); B.add(c, [tuple(range(len(c)))[::-1]], 'black'); B.add(c, [tuple(range(len(c)))], 'black')
        for q in (o(1.052, FT1-.5), o(1.055, FT1-.1)): B.tube(q, .03, 5, 'grey', closed=True)
        # its plates: rings of straps, butts up it, a ring of foot-rails under the lip, stays' eyes
        for v in (13.9, 16.0, 18.2, 20.4, 22.4): B.tube(o(1.004, v), 1, mat='grey', closed=True, sq=(.12, .03))
        for i in range(18): a = 2*pi*i/18+.1; q0 = o(1.004, 0)[int(i*56/18)]; [B.beam((q0[0], v0, q0[2]), (q0[0], v1, q0[2]), .09, .02, 'grey') for v0, v1 in ((y0+.8, FT1-.6),)]
        B.tube(o(1.05, FT1-1.5), .022, 5, 'rail', closed=True); [B.rod(o(1.0, FT1-1.5)[i], o(1.05, FT1-1.5)[i], .016, 4, 'rail') for i in range(0, 56, 4)]
        # the cage over it: ribs bent up to a flat oval, that keeps the canvas cover off
        for i in range(0, 56, 7): p0, p1 = o(1.0, FT1)[i], o(.42, FT1+.85)[i]; B.tube([p0, tuple(lerp(p0[j], p1[j], .45)+(.36 if j == 1 else 0) for j in range(3)), p1], .035, 5, 'dark')
        B.tube(o(.42, FT1+.85), .035, 5, 'dark', closed=True); B.tube(o(.76, FT1+.62), .028, 5, 'dark', closed=True); B.rod((0, FT1+.85, z-l*.42), (0, FT1+.85, z+l*.42), .035, 5, 'dark'); B.rod((-w*.42, FT1+.85, z), (w*.42, FT1+.85, z), .035, 5, 'dark')
        # steam pipes at its four shoulders, a siren on the fore one, rungs up its side
        for s in (1, -1):
            for e, top in ((.62, 20.6), (-.62, 20.6)):
                x, zz = s*w*.86, z+l*e*1.05; x += s*.16; B.tube([(x, y0, zz), (x, top, zz), (x+s*.05, top+.5, zz)], .17, 14, 'grey'); B.lathe([(.17, 0), (.24, .2), (.24, .5), (.18, .52)], x+s*.05, top+.45, zz, 'y', 16, 'grey'); [B.beam((x-s*.3, v, zz), (x+s*.05, v, zz), .07, .1, 'grey') for v in (14.4, 17.0, 19.6)]
            B.rungs(s*(w*1.0-.01), y0+.8, FT1-.6, z, 'x+' if s > 0 else 'x-', .42, .34, .14)
        if k == 0:
            for s in (1, -1): B.tube([(s*w*.7, 21.0, z+l*.74), (s*w*.7, 21.0, z+l*.95)], .05, 6, 'grey'); B.lathe([(.07, 0), (.1, .3), (.24, .8), (.26, .84), (.2, .84), (.05, .3)], s*w*.7, 21.1, z+l*.9, 'z', 16, 'brass')


# ---- between her funnels, abaft them ---------------------------------------------------------------------------------------------------
def midships(out):
    A = P('Midships'); out.append(A); A.crease = 26; X = lambda s: 'x+' if s > 0 else 'x-'
    # her wireless office's house between the funnels, the finder's cabin on it, its lantern
    a = rrect(-4.95, 8.2, 4.95, 15.6, .35, 4); A.prism(a, D1-.02, 12.9, 'grey', bottom=False, top=False); footband(A, a, D1); deck_plate(A, [(x*1.03, 11.9+(z-11.9)*1.05) for x, z in a], 12.95, .1); q = [(4.95, 8.6), (4.95, 15.2)]
    fit(A, q, D1, 12.85, [(0, .1, 's'), (0, .24, 'd'), (0, .4, 's'), (0, .55, 'g'), (0, .7, 's'), (0, .88, 's')]); [A.port(s*x, D1+1.7, 15.6, 'z+', .16) for s in (1, -1) for x in (1.4, 3.6)]
    lines_on(A, [(x*1.01, 11.9+(z-11.9)*1.02) for x, z in a]+[(a[0][0]*1.01, 11.9+(a[0][1]-11.9)*1.02)], 12.95, every=1.5)
    b = rrect(-2.7, 9.2, 2.7, 13.9, .3, 4); A.prism(b, 12.93, 17.3, 'grey', bottom=False, top=False); deck_plate(A, [(x*1.06, 11.55+(z-11.55)*1.06) for x, z in b], 17.35, .1); footband(A, b, 12.95); q = [(2.7, 9.5), (2.7, 13.6)]; fit(A, q, 12.95, 15.1, [(0, .2, 'd'), (0, .5, 's'), (0, .8, 'g')]); fit(A, q, 15.1, 17.2, [(0, .2, 's'), (0, .5, 's'), (0, .8, 's')]); A.tube([(x*1.004, 15.1, z) for x, z in b], .028, 4, 'grey', closed=True)
    lines_on(A, [(x*1.03, 11.55+(z-11.55)*1.03) for x, z in b]+[(b[0][0]*1.03, 11.55+(b[0][1]-11.55)*1.03)], 17.35, h=.95, every=1.3); c = rrect(-.95, 11.2, .95, 13.1, .2, 4); A.prism(c, 17.33, 19.75, 'grey', bottom=False); A.tube([(x, 19.75, z) for x, z in c], .035, 5, 'grey', closed=True); A.door(0, 17.45, 11.2, 'z-', .6, 1.5); [A.port(s*.95, 18.7, 12.2, X(s), .14) for s in (1, -1)]
    A.lathe([(.5, 0), (.5, .12), (.3, .2), (.26, .75), (.42, .8), (.42, .95), (.2, 1.05), (0, 1.1)], 0, 19.75, 12.15, 'y', 24, 'grey'); [A.ring(.5, .03, 0, 21.3, 12.15, ax, 24, 5, 'dark') for ax in ('x', 'z')]; A.rungs(2.7, 13.2, 17.2, 11.4, 'x+', .42, .33, .12)
    for sg in (1, -1):
        for x, z, a_ in ((3.9, 9.2, 0), (3.9, 14.6, 0)): ready_box(A, sg*x, 12.95, z, 1.0, .85, .5, a_)
        mushroom(A, sg*3.7, 12.95, 11.6, .3, .85); mushroom(A, sg*1.8, 17.35, 10.0, .24, .7)
        # her searchlights abreast the after funnel, on flared round towers
        x, z, v = 7.25, -3.3, 13.35; A.lathe([(1.0, D1), (1.0, 12.3), (1.3, 12.75), (1.95, 13.2), (1.95, v), (0, v)], sg*x, 0, z, 'y', 40, 'grey'); A.lathe([(1.12, D1), (1.12, D1+.24), (1.0, D1+.26)], sg*x, 0, z, 'y', 40, 'dark'); A.prism(ring_of(sg*x, z, 1.93, n=32), v, v+.004, 'deck', bottom=False); shield(A, ring_of(sg*x, z, 1.95, n=32), v-.1, v+.55, closed=True, every=1.0); LAMPS.append((x, v, z, sg)) if sg > 0 else None
        A.push(T(sg*x, 0, z) @ RY(sg*pi/2)); A.rungs(0, D1+.3, v-.6, 1.0, 'z+', .4, .33, .13); A.pop(); A.push(T(sg*x, 0, z) @ RY(-sg*pi/2)); A.door(0, D1+.18, .98, 'z+', .62, 1.5); A.pop()
        # derricks for her fore boats, stepped at the after funnel's shoulder
        a0 = (sg*5.35, D1+.6, 6.9); A.lathe([(.32, 0), (.32, .1), (.17, .3), (.16, 7.6), (0, 7.7)], sg*5.45, D1, 6.6, 'y', 18, 'grey'); A.tube([(sg*5.45, D1+1.0, 6.4), (sg*6.7, D1+3.7, -2.0) if False else (sg*5.9, D1+3.2, -1.2)], .13, 12, 'grey'); A.rod((sg*5.45, D1+7.4, 6.6), (sg*5.9, D1+3.3, -1.1), .018, 5, 'rail'); A.rod((sg*5.9, D1+3.3, -1.1), (sg*5.9, D1+1.6, -1.1), .016, 4, 'rail'); A.box(.2, .3, .14, sg*5.9, D1+1.5, -1.1, .03, 'dark')
        A.box(1.3, .9, .9, sg*6.7, D1+.46, 8.6, .06, 'grey'); [A.cyl(.32, .3, sg*6.7+e, D1+.75, 8.6, 'x', 18, .02, 'grey') for e in (-.8, .8)]
    # her galley's skylights and the low houses down her middle abaft the funnel, tanks and lockers between her boats
    for x0, x1, z0, z1, h in ((-1.55, 1.55, -12.4, -8.6, 1.5), (-2.2, 2.2, -5.6, -2.2, 1.9), (-1.2, 1.2, -25.6, -21.0, 1.35)):
        o = [(x1, z0), (x1, z1), (x0, z1), (x0, z0)]; A.prism(o, D1-.01, D1+h, 'grey', bottom=False); A.tube([(x, D1+h, z) for x, z in o], .04, 5, 'grey', closed=True); footband(A, o, D1, .18)
        for s in (1, -1):
            for t in (.25, .75): A.push(T(s*x1, D1+h*.55, lerp(z0, z1, t)) @ RY(s*pi/2)); A.box(.7, .5, .05, 0, 0, .01, .02, 'grey'); [A.cube(.6, .04, .04, 0, -.16+.1*i, .03, 'dark') for i in range(4)]; A.pop()
        for t in (.3, .7): hatch(A, 0, D1+h, lerp(z0, z1, t), .9, 1.0)
    for s in (1, -1):
        for z, l in ((-22.4, 2.4), (-17.6, 1.9), (-9.4, 2.0)): A.push(T(s*(1.9 if z > -20 else 2.3), D1, z)); A.box(1.2, .7, l*.6, 0, .35, 0, .04, 'grey'); [A.box(.52, .05, l*.52, e, .73, 0, .01, 'dark') for e in (-.28, .28)]; A.pop()


# ---- her boats --------------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B); D = D1
    for x, z, l, b, h, yw, kind in ((7.1, -14.3, 10.6, 2.6, 1.35, 0, 'cabin'), (-6.8, -14.3, 10.6, 2.6, 1.35, 0, 'cabin'), (3.75, -14.0, 12.4, 3.1, 1.6, 0, 'open'), (-3.75, -14.0, 12.4, 3.1, 1.6, 0, 'open'), (6.3, -29.6, 10.6, 2.7, 1.4, -.12, 'cabin'), (-6.3, -29.6, 10.2, 2.7, 1.35, .12, 'open'), (11.6, 4.3, 7.6, 2.1, 1.15, 0, 'cabin'), (-11.6, 4.3, 7.6, 2.1, 1.15, 0, 'open')):
        v = D+.52; launch(B, x, v, z, l, b, h, yw, cover=False, cabin=kind == 'cabin')
        with B.at(T(x, 0, z) @ RY(yw)):                                                          # chocks, gripes
            for e in (-.3, 0, .3): B.box(b*.86, .2, .24, 0, D+.1, l*e, .02, 'wood'); [B.side([(-.1, 0), (.1, 0), (.1, h*.72), (-.1, h*.72)], .14, 0, mat='wood') if False else B.beam((s*b*.42, D+.05, l*e), (s*b*.47, D+.95, l*e), .14, .14, 'wood') for s in (1, -1)]
    B.whaleboat(8.3, D+.36, 11.4, 7.6, 2.1, 1.0, yaw=.12, gripes=(-2.2, 2.2)); B.whaleboat(-8.3, D+.36, 11.4, 7.6, 2.1, 1.0, yaw=-.12, gripes=(-2.2, 2.2))
    for s in (1, -1): [B.box(1.5, .3, .22, s*8.3, D+.15, z, .02, 'wood') for z in (9.2, 13.6)]
    # her sea boats, one either side, griped in to their davits at the edge of her shelter deck
    for s in (1, -1):
        x, z, v = s*15.15, -36.4, D+.8; B.whaleboat(x, v, z, 8.2, 2.2, 1.05, gripes=(-2.4, 2.4))
        for e in (-3.2, 3.2):
            a = s*13.75; B.lathe([(.26, 0), (.26, .1), (.16, .3), (.15, .9), (0, .9)], a, D, z+e, 'y', 14, 'grey'); B.tube([(a, D+.2, z+e), (a, v+1.55, z+e), (a+s*.14, v+2.1, z+e), (a+s*.5, v+2.45, z+e), (x, v+2.6, z+e)], .1, 10, 'grey'); B.cube(.14, .26, .14, x, v+2.44, z+e, 'dark'); [B.rod((x+o_, v+2.4, z+e), (x+o_, v+1.1, z+e), .014, 4, 'rail') for o_ in (-.05, .05)]
        B.beam((s*13.95, v+.7, z-3.6), (s*13.95, v+.7, z+3.6), .16, .16, 'wood'); [B.beam((s*13.95, D, z+e), (s*13.95, v+.7, z+e), .1, .1, 'grey') for e in (-2.4, 2.4)]


# ---- her after control, the pom-pom's platform ----------------------------------------------------------------------------------------
AO = [(0, -45.6), (.9, -45.4), (1.55, -44.6), (2.0, -43.0), (3.1, -38.6), (3.1, -36.4)]


def control(out):
    B = P('After_Control'); out.append(B); B.crease = 26; o = AO[1:]+[(-x, z) for x, z in AO[1:][::-1]]+[AO[0]]; B.prism(o, D1-.02, AC-.06, 'grey', bottom=False, top=False); footband(B, o, D1); [B.tube([(x*1.003, v, z) for x, z in o], .028, 4, 'grey', closed=True) for v in (12.6, 15.3)]
    q = AO[2:]
    fit(B, q, D1, 12.5, [(0, .5, 's'), (1, .2, 'd'), (1, .45, 's'), (1, .65, 's'), (1, .85, 'g')]); fit(B, q, 12.6, 15.2, [(0, .5, 's'), (1, .2, 's'), (1, .45, 'g'), (1, .8, 's')]); fit(B, q, 15.3, AC-.3, [(0, .5, 's'), (1, .25, 's'), (1, .6, 's'), (1, .85, 'g')])
    for sg in (1, -1):                                                         # carley floats on end against its sides
        with B.at(wall_at(B, 13.6, q, 1, .33, sg) @ T(0, 0, .26)): B.tube([(x, y, 0) for x, y in rrect(-.72, -1.3, .72, 1.3, .62, 5)], .2, 10, 'canvas', closed=True); [B.beam((-.66, e, 0), (.66, e, 0), .05, .1, 'wood') for e in (-.9, -.45, 0, .45, .9)]
    r = [(x*1.12+(.2 if x > .1 else 0), -41+(z+41)*1.08) for x, z in AO]; ro = r[1:]+[(-x, z) for x, z in r[1:][::-1]]+[r[0]]; deck_plate(B, ro, AC, .1); f = [(-x, z) for x, z in r[::-1]]+r[1:]; shield(B, f, AC-.1, AC+1.05, every=1.1)
    B.lathe([(.95, 0), (.95, 1.0), (1.1, 1.2), (0, 1.2)], 0, AC, -40.6, 'y', 36, 'grey'); hacs(B, 0, AC+1.2, -40.6, pi, 1.5)
    for sg in (1, -1):
        for x, z, v, r0 in ((3.35, -37.2, AC+.1, .85), (5.6, -35.4, AL, .75)):
            B.lathe([(r0, D1), (r0, v-1.2), (1.2, v-.75), (1.75, v-.28), (1.75, v), (0, v)], sg*x, 0, z, 'y', 40, 'grey'); B.lathe([(r0+.1, D1), (r0+.1, D1+.24), (r0, D1+.26)], sg*x, 0, z, 'y', 36, 'dark'); B.prism(ring_of(sg*x, z, 1.73, n=30), v, v+.004, 'deck', bottom=False); shield(B, ring_of(sg*x, z, 1.75, n=30), v-.1, v+.55, closed=True, every=1.0); [B.ring(r0+.015, .022, sg*x, y, z, 'y', 32, 4, 'grey') for y in (12.6,)]
            LAMPS.append((x, v, z, sg)) if sg > 0 else None; B.push(T(sg*x, 0, z) @ RY(sg*2.2)); B.rungs(0, D1+.3, v-1.3, r0, 'z+', .4, .33, .13); B.pop()
        target_post(B, sg*1.7, AC+.02, -43.6, sg*2.4); B.rungs(sg*2.6, D1+.3, AC-.1, -40.55, 'x+' if sg > 0 else 'x-', .42, .33, .3); B.locker(sg*2.0, AC, -38.4, 1.1, .8, .45, 0, 'grey')
        ready_box(B, sg*4.6, D1, -44.0, 1.1, .9, .5, sg*.3); mushroom(B, sg*4.6, D1, -41.8, .3, .9)
    # the round platform of the after pom-pom on its drum, the ammunition house behind it
    x, z = PC; r = 3.85; B.lathe([(1.95, D1), (1.95, PF-1.0), (2.6, PF-.55), (3.75, PF-.12), (0, PF-.12)], x, 0, z, 'y', 52, 'grey'); B.lathe([(2.05, D1), (2.05, D1+.24), (1.95, D1+.26)], x, 0, z, 'y', 44, 'dark'); B.lathe([(1.8, 0), (1.8, .06), (0, .06)], x, PF, z, 'y', 40, 'grey')
    for i in range(16): a = 2*pi*i/16; B.beam((x+1.95*math.cos(a), PF-1.05, z+1.95*math.sin(a)), (x+3.6*math.cos(a), PF-.14, z+3.6*math.sin(a)), .05, .12, 'grey')
    ea = [(x+r*math.sin(t), z+r*math.cos(t)) for t in [lerp(.55, 2*pi-.55, i/40) for i in range(41)]]; e0 = [(x-2.0, z+6.2), (x+2.0, z+6.2)]; ext = [ea[0], (x+2.0, z+6.0), (x-2.0, z+6.0), ea[-1]]; pl = ea+[(x-2.0, z+6.0), (x+2.0, z+6.0)]; B.prism(pl, PF-.12, PF+.006, 'grey', top=False); B.prism(pl, PF+.005, PF+.01, 'deck', bottom=False); shield(B, [(x-2.0, z+6.0)]+ea[::-1]+[(x+2.0, z+6.0)], PF-.12, PF+.75, every=1.2)
    [pillar(B, x+s*1.8, D1, PF-.12, z+5.7, .08) for s in (1, -1)]; B.stairs((x+.9, D1, z+8.6), (x+.9, PF, z+6.1), .7); [ready_box(B, x+s*1.4, PF, z+4.6, .95, .8, .45, 0) for s in (1, -1)]
    for a in (.8, 2.6, 4.2): B.push(T(x, 0, z) @ RY(a)); B.door(0, D1+.18, 1.93, 'z+', .66, 1.5) if a < 1 else B.port(0, D1+1.7, 1.95, 'z+', .15); B.pop()
    pomdir(B, 0, AC+.02, -44.0, pi)


# ---- her mainmast: a tripod too, her main derrick at its foot ---------------------------------------------------------------------------------
MT = 25.2; MS = 29.1; MZ = -30.0


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; M_.tube([(0, D1, MZ), (0, MS+1.1, MZ)], .52, 26, 'grey'); M_.lathe([(.9, 0), (.9, .12), (.6, .24), (0, .24)], 0, D1, MZ, 'y', 28, 'grey')
    st_ = lambda q, v: (q*lerp(4.1, .5, (v-D1)/(MS-D1)), v, lerp(-34.0, -30.7, (v-D1)/(MS-D1)))
    for q in (1, -1):
        M_.tube([st_(q, D1), st_(q, MS)], .36, 20, 'grey'); M_.lathe([(.66, 0), (.66, .1), (.42, .2), (0, .2)], st_(q, D1)[0], D1, -34.0, 'y', 22, 'grey')
        v = D1+.5
        while v < MT-.3: x, y, z = st_(q, v); M_.tube([(x-.18, y, z-.33), (x-.18, y, z-.5), (x+.18, y, z-.5), (x+.18, y, z-.33)], .014, 4, 'rail'); v += .35
    for v in (14.6, 19.4, 23.6): a, b = st_(1, v), st_(-1, v); M_.tube([a, b], .07, 8, 'grey'); [M_.tube([c, (0, v, MZ)], .06, 8, 'grey') for c in (a, b)]
    for v, o, h in ((MT, [(1.2, -31.6), (1.5, -30.8), (1.5, -29.4), (.9, -28.6)], .95), (MS, [(1.3, -34.6), (2.5, -33.0), (2.9, -30.4), (2.2, -27.9), (1.0, -26.8)], .95)):
        o = mirror(o); deck_plate(M_, o, v, .09, 'deck'); lines_on(M_, o+[o[0]], v, h=h, every=1.0)
        for x, z in o: M_.push(T(0, v-.08, -30.4) @ RY(math.atan2(x, z+30.4))); r = math.hypot(x, z+30.4); M_.side([(.4, 0), (r, 0), (r, -.1), (.45, -min(1.5, r*.5))], .05, 0, mat='grey'); M_.pop()
    # the topmast fidded abaft her lower mast, its yards and gaff, the wireless on its head
    zt = -31.35; r = table([(MT, .27), (36, .2), (48.2, .08)]); at = pole(M_, (0, MT-.3, zt), (0, 48.2, zt), r); [M_.box(.9, .4, 1.9, 0, v, -30.65, .06, 'grey') for v in (MT+.4, MS+.7)]
    v = MS+1.2
    while v < 46: M_.tube([(-.17, v, zt-r(v)), (-.17, v, zt-r(v)-.14), (.17, v, zt-r(v)-.14), (.17, v, zt-r(v))], .012, 4, 'rail'); v += .4
    yard_on(M_, 40.6, zt, 3.6, .06); yard_on(M_, 45.4, zt+.2, 2.3, .05); M_.tube([(0, MT+.6, -31.6), (0, 31.4, -38.3)], .11, 10, 'grey'); M_.rod((0, 31.4, -38.2), (0, 37.0, zt-.1), .014, 4, 'rail'); M_.lathe([(.12, 0), (.18, .12), (.12, .3), (0, .34)], 0, 48.2, zt, 'y', 14, 'dark')
    for q in (1, -1): M_.rod((q*.16, 41.5, zt), (q*2.5, MS+.05, -32.9), .016, 5, 'rail'); M_.rod((q*.12, 46.5, zt), (q*3.5, 40.6, zt), .012, 4, 'rail')
    # the main derrick, lowered forward along her middle on its crutch, its topping lift and purchase
    a, b = Vector((0, 13.0, -29.2)), Vector((0, 13.35, -8.3)); M_.lathe([(.55, -.5), (.62, -.4), (.62, .4), (.55, .5), (0, .5)], 0, 13.0, -29.35, 'y', 22, 'grey'); R = table([(0, .2), (.3, .3), (.7, .3), (1, .17)])
    M_.tube([a, a+(b-a)*.05], .24, 14, 'grey'); M_.loft([[(R(t)*math.cos(u), a.y+(b.y-a.y)*t+R(t)*math.sin(u), a.z+(b.z-a.z)*t) for u in [2*pi*i/18 for i in range(18)]] for t in [i/10 for i in range(11)]], 'grey'); [M_.ring(R(t)+.02, .03, 0, a.y+(b.y-a.y)*t, a.z+(b.z-a.z)*t, 'z', 20, 5, 'grey') for t in (.12, .5, .9, .985)]
    for q in (1, -1): M_.beam((q*.95, D1+1.5, -9.4), (q*.28, 13.1, -9.4), .12, .14, 'grey'); M_.rod((q*.35, 13.3, -8.7), (q*.35, 24.4-.0, -29.4), .02, 5, 'rail'); M_.rod((q*.15, 13.4, -8.7), (q*.2, 22.6, -29.4), .02, 5, 'rail'); M_.rod((q*.2, 13.4, -8.7), (q*.5, 20.9, -29.4), .02, 5, 'rail')
    M_.beam((-.6, 13.05, -9.4), (.6, 13.05, -9.4), .14, .14, 'grey'); M_.box(.4, .55, .5, 0, 13.0, -8.4, .06, 'dark')
    for v in (20.9, 22.6, 24.4): M_.box(.7, .5, .44, 0, v, -29.35, .05, 'dark'); M_.cyl(.26, .3, 0, v, -29.05, 'x', 18, .02, 'grey')
    for q in (1, -1): M_.box(1.5, 1.0, 1.3, q*2.1, D1+.5, -27.6, .06, 'grey'); [M_.cyl(.42, .35, q*2.1+e, D1+.95, -27.6, 'x', 20, .025, 'grey') for e in (-.95, .95)]; M_.cyl(.3, 1.4, q*2.1, D1+1.1, -27.6, 'x', 18, .02, 'dark')


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for sg in (1, -1):
        for x, z, r, h in ((4.8, -68.0, .34, .9), (8.0, -60.6, .36, .95), (9.4, -66.6, .4, 1.0), (7.6, -78.6, .42, 1.05), (9.0, -82.4, .36, .95), (6.4, -94.2, .4, 1.0), (3.2, -102.0, .34, .9), (4.4, -108.4, .34, .9), (2.4, -115.6, .3, .85), (7.4, -89.0, .3, .85)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z, a in ((6.8, -80.6, 0), (7.0, -66.2, sg*.5), (6.2, -95.4, 0)): ready_box(Q, sg*x, on(x, z), z, 1.2, .9, .55, a)
        for x, z in ((4.4, -100.2), (3.0, -110.6), (8.2, -73.6)): hatch(Q, sg*x, on(x, z), z, 1.0, 1.5)
        Q.stairs((sg*10.45, on(10.4, -52.8), -53.0), (sg*8.7, 6.5, -50.4), .7) if False else None
        x, z = sg*(ME(-93)-.7), -93.0; v = on(7, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.9, v+3.3, z), (x+sg*1.4, v+3.2, z)], .085, 9, 'grey')
        hosereel(Q, sg*9.4, on(9.4, -78), -78.0, sg*pi/2, .34, .5); cable_drum(Q, sg*5.2, on(5.2, -98), -98.0, 0, .6, .9)
    capstan(Q, 0, -112.4, .8); Q.push(T(0, on(0, -106), -106) @ RY(.6)); Q.box(1.3, .55, 3.0, 0, .28, 0, .08, 'grey'); Q.pop(); hatch(Q, 0, on(0, -120.6), -120.6, 1.1, 1.3)
    # (Her ensign staff a foot to port of her middle: on it, it stood in Y's sights right astern.)
    a, b = -129.8, on(0, -129.8); e = .34; Q.tube([(e, b, a), (e, b+7.4, a-.5)], .07, 8, 'grey'); [Q.rod((e+q*.6, b, a+1.4), (e, b+3.2, a-.2), .03, 5, 'grey') for q in (1, -1)]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], e, b+7.4, a-.5, 'y', 12, 'grey')
    K_.gear(Q, [FR(z) for z in (-126, -116, -100, -78, -56)], [FR(z) for z in (-121, -106, -72)])
    zz = [lerp(-129.4, -45.6, i/50) for i in range(51)]
    for sg in (1, -1): lines_on(Q, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, every=1.8)
    lines_on(Q, [(-1.6, -130.3), (0, -130.95), (1.6, -130.3)], lambda x, z: MD(0, -130)-.0, every=1.6)


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    for q in (1, -1):
        for a, b in ((9.6, 3.4), (7.2, 2.6)): span((q*a, ST-.2, 29.6), (q*b, 40.65, -31.3), .9)
        span((q*4.0, ST-.2, 29.6), (q*1.9, 45.45, -31.1), 1.1)
        for t in (.42, .54, .66, .78, .9): w.rod((q*10.9*t, ST-.45, 29.6), (q*(4.0+1.6*(t-.42)), D3+.9, 27.6), .008, 3, 'rail')
        for t in (.5, .7, .9): w.rod((q*6.4*t, TL-.35, 30.0), (q*(3.6+1.6*(t-.5)), D3+.9, 27.3), .008, 3, 'rail')
        w.rod((q*.5, MS, -29.6), (q*9.6, D1+.05, -20.4), .018, 4, 'rail'); w.rod((q*.5, MS, -31.0), (q*8.6, D1+.05, -41.6), .018, 4, 'rail'); w.rod((q*3.6, ST-.1, 31.0), (q*9.4, D1+.05, 24.8), .018, 4, 'rail')
        for z0 in (22.3, 2.8):                                                                 # her funnels' stays
            for e in (-1, 1): w.rod((q*2.6, FT1-.7, z0+e*2.6), (q*7.4, D1+.05, z0+e*4.2), .012, 3, 'rail')
    span((0, 48.0, -31.4), (0, ST+6.4, 31.5), 1.3); span((0, 46.0, -31.4), (0, on(0, -122)+2.4, -122.0), 1.2)
