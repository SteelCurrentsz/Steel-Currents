# Hood (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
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
import hood_up as up
from bismarck import fit, footband, knees, platform, shield, wall_at, arc_in, capstan


class Decks(Deck):
    def MD(s, x, z): return s.L.deck(x, z)


K_ = Decks(L, .014); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on; up.MD = on
SH = lambda z: L.sheer_at(z)
D1 = 9.9                                                                                 # her shelter deck
D3 = up.D3                                                                                # her upper platform (her upperworks are in hood_up.py)
PF = up.PF                                                              # the after control's roof, its lower lamps, the after pom-pom's platform
ST, TL = up.ST, up.TL                                                                        # her fore top, the lookouts' platform under it
FT1 = up.FT1                                                                      # her funnels' lips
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

SHEET = {'main': ['bl15', 'bl15u'], 'sec': [], 'names': ['A', 'B', 'X', 'Y'], 'on': {'Up_B': 'B'}, 'aa': [
    ('qf4', '4" QF Mk XVI twin', 102, 3.0, 5500, 'sec', (-.175, 1.40), ['Her seven twin 4-inch Mk XVI HA in their Mk XIX mountings: three a side along her shelter', 'deck and one on her centreline forward of X.'], 'dp'),
    ('pom8', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pompom', (-.17, 1.40), ['Her three eight-barrelled pom-poms: one a side abreast her funnels, and one on its own', 'platform abaft her after control.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 20, -2), 6.9), 'bow': ((104, 36, 206), (0, 8, 36), 32), 'quarter': ((-108, 42, -212), (0, 8, -34), 32), 'port': ((380, 20, 0), (0, 12, 0), 42), 'stbd': ((-380, 20, 0), (0, 12, 0), 42), 'top': ((0, 390, 0), (0, 0, .01), 40), 'bridge': ((36, 32, 78), (0, 17, 34), 36),
         'brsd': ((44, 22, 36), (0, 18, 36), 36), 'brbk': ((-34, 38, 6), (0, 20, 32), 40), 'mid': ((52, 36, 16), (0, 11, -8), 46), 'mid2': ((-46, 34, -44), (0, 12, -14), 46), 'after': ((34, 32, -78), (0, 12, -44), 40), 'aftp': ((40, 16, -44), (0, 13, -44), 40), 'side': ((70, 11, 2), (12, 7, -6), 50), 'under': ((46, -20, -176), (0, -6, -104), 34),
         'fcsl': ((26, 26, 140), (0, 8, 98), 40), 'stern': ((34, 20, -176), (0, 5, -104), 34), 'fun': ((30, 34, -10), (0, 16, 10), 44), 'top_': ((20, 44, 54), (0, 32, 33), 32)}
LAMPS = up.LAMPS
oval_ = lambda hw, hl, z, n=44, sq=.35: [(x, z+q) for x, q in oval(hw, hl, n, sq)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=44, up=9, across=12); H.crease = 40; out.append(H)
    dk(top, lambda z: 'wood' if z < 125 else 'deck'); dk(low, lambda z: 'wood')
    underwater(out); sides(out); forecastle(out); barbettes(out); up.shelter(out, ZB, L.deck, L.main_y); up.conning(out); up.bridge(out); up.foremast(out); up.funnels(out); up.midships(out); up.boats(out); up.control(out, PC); up.mainmast(out); quarterdeck(out); rigging(out)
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
        for z0, z1 in ():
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
        for x, z, r, hh in ((3.4, 121.6, .28, .8), (6.3, 96.0, .42, 1.1), (4.4, 91.8, .34, .9), (9.0, 82.6, .36, .9), (9.6, 66.0, .36, .9)): A_ = on(x, z); F.lathe([(r*.7, 0), (r*.7, hh*.55), (r, hh*.6), (r, hh), (0, hh)], sg*x, A_, z, 'y', 24, 'grey')
        for x, z in ((6.2, 90.0),): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        # the tall ventilating trunks stood round her barbettes, their mushroom heads
        x, z = sg*(ME(110.0)-.65), 110.0; v = on(6, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.3, z), (x+sg*.2, v+2.8, z), (x+sg*.8, v+3.0, z), (x+sg*1.3, v+2.9, z)], .08, 9, 'grey')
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
        for s in (1, -1):                                                                  # plain steel, as the pictures have them
            for a, h in ((.75, 1.0), (2.5, 1.0)): r = RB+1.25; mushroom(A, s*r*math.sin(a), on(r*math.sin(a)*s, z+fd*r*math.cos(a)), z+fd*r*math.cos(a), .26, h)


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for sg in (1, -1):
        for x, z, r, h in ((8.0, -60.6, .36, .95), (7.6, -78.6, .4, 1.0), (6.4, -94.2, .4, 1.0), (4.4, -108.4, .34, .9)): Q.lathe([(r*.7, 0), (r*.7, h*.55), (r, h*.6), (r, h), (0, h)], sg*x, on(x, z), z, 'y', 24, 'grey')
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
        for a, b in ((3.4, 3.4), (2.0, 2.2)): span((q*a, ST-.1, 28.0), (q*b, 42.1, -31.0), .9)
        span((q*6.4, ST+2.0, 29.3), (q*4.6, up.MS, -30.2), 1.0)
        for t in (.3, .5, .7, .9, .98): w.rod((q*10.3*t, TL-.1, 31.6), (q*(4.2+1.4*t), up.D3+.9, 28.0-t), .014, 4, 'rail')
        a_, b_ = Vector((q*3.5, ST-.1, 40.8)), Vector((0, up.D3+1.2, 40.95)); g = lambda t: a_+(b_-a_)*t; w.rod(tuple(a_), tuple(b_), .018, 4, 'rail')
        for x, z in ((.16, 0), (-.16, 0), (0, .16), (0, -.16)): w.tube([tuple(g(.12)), *[tuple(g(t)+Vector((x, 0, z))) for t in (.15, .74)], tuple(g(.78))], .024, 4, 'dark')
        for t in (.15, .3, .45, .6, .74): w.ring(.17, .03, *g(t), 'y', 10, 4, 'dark')
        # her funnels' stays, crossed from two hoops down to the deck's edge
        for z0, hw in ((22.65, 2.95), (3.0, 3.3)):
            for v, es in ((21.7, (-.8, -.45, 0, .45, .8)), (17.3, (-.5, .2))):
                for i, e in enumerate(es):
                    x = hw*math.sqrt(1-min(.9, e*e))+.05; e2 = es[(i+1+(i % 2)*-2) % len(es)] if len(es) > 2 else -e
                    w.rod((q*x, v, z0+4*e), (q*(8.6 if i % 2 else 7.6), D1+.05, z0+4.6*e2+(1.6 if e2 > e else -1.6)), .03, 4, 'dark')
        for z0 in (18.5, 7.0): w.rod((q*1.4, up.FT1-.8, z0), (q*.2-.85 if False else -.85, 20.2, 12.0), .02, 4, 'rail')
    span((0, 41.0, -30.8), (0, ST+2.2, 29.3), 1.6); span((-.0, 46.0, -31.0), (0, on(0, -122)+2.4, -122.0), 1.2)
    for zz_, v in ((18.6, 24.0), (7.0, 24.0), (12.0, 20.2)): w.rod((-.5, 31.4, 13.0), (0 if v > 21 else -.85, v, zz_), .02, 4, 'rail')
