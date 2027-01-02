# HMS Repulse (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. HMS Repulse as the owner's five pictures have her (1 Jan 2027): six 15-inch in three twins, three triple 4-inch, six single high-angle 4-inch, three
eight-barrelled pom-poms, four quadruple half-inch guns and eight Oerlikons; her tripod and its tops, her stepped conning tower, two flared funnels, the hangars either side of the
after one and the catapult laid across her.

*Traced* off those pictures: her upperworks, sides and decks (repulse_up.py) and her bow and sheer (repulse_lines.py). *Shared* with her sister, whose hull hers was (renown.py,
renown_lines.py): the rest of her body and what is below her water. Her guns are her navy's (royalnavy.py). Plain plate: nothing is hung on her that the pictures do not show. Metres:
z from her middle, y from her waterline. Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
import renown as RN
import repulse_lines as RL
import repulse_up as up
from repulse_lines import L, STATIONS, STERN, DR, ZB, F as FR
from decks import Deck
from usn_battleship import side
from kriegsmarine import *
from royalnavy import *
import guns as light
import royalnavy as rn
import bismarck as bk
from bismarck import capstan

K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on; up.MD, up.ME, up.L_ = MD, ME, L
SH = lambda z: MD(ME(z), z)
S, D2, BD, R1, R2, MGP, LP = up.S, up.D2, up.BD, up.RA, up.RB, 19.1, 15.2

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = {**rn.KINDS, 'aa1': light.KINDS['aa1']}
TT = RN.TT
T4 = (8.75, 16.9); T4A = (-65.2, R1+.05)
HA = [(12.95, 13.5, None), (11.1, -4.9, BD), (8.0, -44.9, R1)]
PM = (12.0, 8.7, D2); PA = (-52.9, R2+.08)
MG = [(7.3, 8.75, 16.5), (3.0, -38.5, MGP)]
OE = [(12.0, 28.2, None), (6.3, 34.3, S), (11.9, -33.6, None), (9.2, -52.35, None)]
SEATS = [('bl15m', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('bl15mu', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('bl15m', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('pom8', 'Pom_C', 0, PA[1]+.02, PA[0], pi), ('tri4', 'Four_C', 0, T4A[1]+.02, T4A[0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    SEATS.append(('tri4', f'Four_{s}', sg*T4[0], D2+.05, T4[1], 0)); SEATS.append(('pom8', f'Pom_{s}', sg*PM[0], D2+.03, PM[1], sg*pi/2))
    for i, (x, z, y) in enumerate(HA): SEATS.append(('ha4', f'High_{s}{i+1}', sg*x, (y if y else on(12, z)+.05)+.06, z, sg*pi/2))
    for i, (x, z, y) in enumerate(MG): SEATS.append(('vick05', f'Vickers_{s}{i+1}', sg*x, y+.02, z, sg*pi/2))
    for i, (x, z, y) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1}', sg*x, (y if y else on(x, z))+.03, z, sg*pi/2))
SEATS.sort(key=lambda s: s[1])

SHEET = {'main': ['bl15m', 'bl15mu'], 'sec': ['tri4'], 'names': ['A', 'B', 'Y'], 'aa': [
    ('ha4', '4"/45 QF Mk V', 102, 4.0, 8500, 'dp', (-.087, 1.40), ['Her six single 4-inch Mk V high-angle guns: two a side about her funnels, one on her', 'forecastle deck and one on the corner of her boat deck, and one a side abreast her mainmast.']),
    ('pom8', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pompom', (-.17, 1.40), ['Her three eight-barrelled pom-poms: one a side in the great sponsons abreast her fore funnel,', 'and one on her after superstructure.']),
    ('vick05', '0.5 in Vickers Mk III', 13, .15, 1400, 'mg', (-.17, 1.40), ['Her four quadruple half-inch Vickers: in tubs either side of her fore funnel, and on the platform', 'on her mainmast.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['And her eight single Oerlikons, fitted in 1941: four abreast her bridge and four about her', 'after superstructure, on her decks.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 18, -2), 6.9), 'bow': ((100, 35, 196), (0, 8, 34), 32), 'quarter': ((-104, 41, -200), (0, 8, -32), 32), 'port': ((360, 20, 0), (0, 12, 0), 42), 'top': ((0, 370, 0), (0, 0, .01), 40), 'bridge': ((36, 30, 74), (0, 17, 28), 36),
         'brsd': ((52, 24, 24), (0, 18, 20), 44), 'brbk': ((-32, 36, -4), (0, 19, 22), 40), 'brfr': ((6, 22, 76), (0, 20, 30), 32), 'mid': ((52, 34, 2), (0, 12, -10), 46), 'mid2': ((-46, 34, -46), (0, 12, -14), 46), 'after': ((34, 28, -84), (0, 11, -52), 40), 'aftp': ((48, 18, -52), (0, 14, -48), 44), 'side': ((62, 11, 10), (12, 9, 4), 40),
         'top_': ((22, 42, 48), (0, 30, 23), 32), 'cat': ((30, 26, -58), (0, 9, -26), 44), 'gal': ((40, 8.5, 22), (12, 10, 12), 34), 'wst': ((44, 12, -30), (6, 10, -12), 44)}
LAMPS = [(3.95, 18.18, -4.35, 1), (3.68, LP+.02, -40.05, 1), (4.1, 18.86, 22.2, 1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=44, up=9, across=12); H.crease = 40; out.append(H)
    dk(top, lambda z: 'wood' if z < 84.45 else 'deck'); dk(low, lambda z: 'wood')
    up.underwater(out, L, K_, DR, RL.FIN, RN.rudder, RN.bilge_keel, FR, lambda z: RL.k(FR(z))+.8); up.sides(out, L, SH, ZB); up.forecastle(out, L, capstan); barbettes(out); up.shelter(out); up.second(out); up.conning(out); up.bridge(out); up.foremast(out); up.funnels(out); up.hangars(out); up.sponsons(out); up.boats(out)
    up.cranes(out); catapult(out); up.after(out, ZB, lambda x, z, low: MD(x, min(z, ZB-.1)) if low else MD(x, max(z, ZB+.1))); up.mainmast(out); up.quarterdeck(out, None, SH, ZB); up.rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl15m': 28, 'bl15mu': 28, 'tri4': 28, 'ha4': 32, 'pom8': 30, 'vick05': 32, 'aa1': 35})


def barbettes(out):
    "plain drums; a ladder in a slot up the face of B's"
    A = P('Barbettes'); out.append(A); R = 4.9
    for z, y1 in TT:
        K_.barbette(A, FR(z), y1-.17, R, R+.02); b = on(0, z); A.lathe([(R+.07, b-.3), (R+.07, b+.2), (R, b+.24)], 0, 0, z, 'y', 72, 'grey')
        if y1-b > 4:
            for s in (1, -1):
                with A.at(T(0, 0, z) @ RY(s*.55)): A.rungs(0, b+.3, y1-.5, R, 'z+', .42, .33, .1); [A.beam((e, b+.2, R-.02), (e, y1-.4, R-.02), .08, .14, 'grey') for e in (-.34, .34)]
                with A.at(T(0, 0, z) @ RY(s*.95)): up.vent_(A, 0, b, R+.9, .3, .9)


# ---- her catapult, built across her ---------------------------------------------------------------------------------------------------------
CZ = -27.0


def catapult(out):
    K = P('Catapult_Track'); out.append(K); y = on(0, CZ)-.02; cat_track(K, y, CZ, 14.9, 1.0)
    for sg in (1, -1):
        o = side([(ME(CZ)-.1, CZ-2.4), (ME(CZ)-.1, CZ+2.4), (15.1, CZ+1.3), (15.1, CZ-1.3)], sg); K.prism(o, y-.62, y-.12, 'grey'); [bracket(K, (sg*(ME(CZ)-.02), z), (sg*14.9, z), y-.6, 1.5, .08) for z in (CZ-1.6, CZ, CZ+1.6)]
        K.lathe([(1.35, -.01), (1.35, .06), (1.25, .08), (0, .08)], sg*8.3, on(8.3, CZ), CZ, 'y', 40, 'dark'); K.bolts(20, 1.3, sg*8.3, on(8.3, CZ)+.07, CZ, r=.02)
        hatch(K, sg*2.4, on(2, -22.6), -22.6, 1.2, 1.5); K.box(1.2, .8, .9, sg*3.8, on(4, -30.2)+.4, -30.2, .06, 'grey'); [K.cyl(.32, .3, sg*3.8+e, on(4, -30.2)+.7, -30.2, 'x', 18, .02, 'grey') for e in (-.75, .75)]
        for x, z in ((12.2, -30.0), (4.2, -24.0)): mushroom(K, sg*x, on(x, z), z, .26, .8)
