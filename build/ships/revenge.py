"""HMS Revenge as she fought in the Second World War, late in 1942: eight 15-inch in four twins, the twelve 6-inch set back in the
sides of her forecastle, eight 4-inch high-angle guns in four twins on her shelter deck, two eight-barrelled pom-poms abreast her
funnel and a four-barrelled one on the roofs of B and X, ten Oerlikons, her bulges, her bridge built up round her tripod, her two
control tops with the high-angle director over them, the hood on her funnel and the aerials of her radar.
Off photographs of her: at sea in July 1940 from the air, from her own forecastle that year, and home from the East in September 1943;
and a sister's plans printed in 1936. How the parts are held up inside, and just where each Oerlikon stood, is worked out.
Metres: z from the middle of her length, `h` heights over her keel. What she shares with the Agincourt (walls with ports in them,
tops, anchors) is in agincourt.py."""
from common import *
import revenge_lines as ln
from revenge_lines import L, STATIONS, STERN, DR, f as FR
from metre_lines import FT
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, shield
from kgv import starfish, ladder, both
from ironduke import bitts_, fairlead_, semaphore, lamp24, binnacle, winch, trunk_v, skylight, strips
import agincourt as ag, guns as light, rndd
from warspite import oer_tub
from agincourt import anchor_, holder, cab, tray

K_ = Deck(L, .012); MD, ME = K_.MD, K_.ME
Y = lambda h: h-DR
qd = MD
_F = table([(-40, 5.1), (-30.2, 10.35), (-25, 10.3), (-20.6, 12.85), (-12, 13.0), (10, 13.0), (15.5, 12.85), (19.5, 10.05), (30, 10.2), (40, 10.25), (46, 10.15), (52, 9.9), (60, 8.95), (69, 7.3), (77, 5.5), (83, 3.95), (87, 2.65), (90, 1.45), (92.2, .5), (92.9, .16)])
FE = lambda z: _F(z)
_fh = table([(-40, 16.1), (45, 16.1), (75, 16.3), (93, 16.7)])
FH = lambda z: Y(_fh(z))
def fc(x, z): w = max(FE(z), .3); return FH(z)+.012*w*max(0, 1-(x/w)**2)
def on(x, z): return fc(x, z) if z > -40.02 and abs(x) <= FE(z)+.02 else qd(x, z)
bk.on = on
SD, AD, S2, CT, P1, P2, P3 = Y(19.05), Y(20.15), Y(22.3), Y(23.9), Y(25.2), Y(28.0), Y(31.2)      # her shelter deck, the after house's roof, the bridge house's, the conning tower's, her two bridges, their roof
LT, DT, SG, UT, HD, PD, LP, MS = Y(35.7), Y(37.5), Y(38.75), Y(40.0), Y(42.0), Y(21.7), Y(26.6), Y(42.0)      # her lower top, the drum over it, the stage, the upper top's floor and roof; the pom-poms' stands, the lamps', her mainmast's stage
FM, AM, F1 = 14.1, -21.5, 4.85
TY = {k: rn.KINDS[k][0](P('b'), P('g'))[0] for k in ('bl15m', 'bl15mu')}
TT = [('A', 49.5, 18.27, 0), ('B', 34.85, 21.32, 0), ('X', -40.6, 18.96, pi), ('Y', -55.55, 16.52, pi)]
CS = [(11.63, 15.6, .2), (11.63, 7.35, .2), (11.63, -.9, .2), (11.63, -9.2, .2), (11.55, -18.8, 2.95), (9.1, -29.7, 2.95)]
KINDS = {**rn.KINDS, 'pom4': rndd.KINDS['pom4'], 'aa1': light.KINDS['aa1']}
H4 = [(10.3, -7.2, 1.75), (10.3, -15.4, 1.9)]; PP = (9.45, 3.0)
OE = [(5.55, 14.7, S2), (5.15, 28.7, SD), (4.9, -24.8, AD), (7.9, -69.8, None), (5.0, -81.0, None)]      # her Oerlikons, a side
SEATS = [('bl15m', f'Turret_{n}', 0, Y(h)-TY['bl15m'], z, r) for n, z, h, r in TT]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, z, r) in enumerate(CS): SEATS.append(('bl6c', f'Case_{s}{i+1}', sg*w, qd(w, z)+.02, z, sg*r))
    for i, (w, z, r) in enumerate(H4): SEATS.append(('qf4', f'Four_{s}{i+1}', sg*w, SD+.06, z, sg*r))
    SEATS.append(('pom8', f'Pompom_{s}', sg*PP[0], PD+.03, PP[1], sg*pi/2))
    for i, (w, z, y) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1}', sg*w, (y if y else qd(w, z))+.03, z, sg*pi/2))
for q in SEATS[:]:
    if q[1] in ('Turret_B', 'Turret_X'): SEATS.append(('pom4', f'Pom_{q[1][-1]}', 0, q[3]+2.8, q[4]-(1.0 if q[5] == 0 else -1.0), q[5]))
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['bl15m'], 'sec': ['bl6c'], 'names': ['A', 'B', 'X', 'Y'], 'on': {'Pom_B': 'B', 'Pom_X': 'X'}, 'aa': [
    ('qf4', '4" QF Mk XVI twin', 102, 3.0, 5000, 'dp', (-.175, 1.40), ['Her eight 4-inch high-angle guns, in four twins on her shelter deck, two a side.'], 'dp'),
    ('pom8', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pompom', (-.17, 1.40), ['Her two eight-barrelled pom-poms, on their stands abreast her funnel.']),
    ('pom4', '2-pdr Mk VII quad', 40, .6, 3000, 'pom', (-.17, 1.40), ['And two four-barrelled ones, on the roofs of B and X turrets, which carry them round.']),
    ('aa1', '20 mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her ten single Oerlikons: by her bridge, on her shelter deck, on her after house and on her quarterdeck.'])]}
FIT = dict(seed=42, dense=1.2, bridges=('Bridge', 'Foremast'), no=[(-6.2, 6.2, 16.8, 20.5, -3, 8.8), (-6, 6, 32.5, 37, -26, -17)])
VIEWS = {'plan': ((-900, 14, 0), (0, 15, 0), 12.4), 'bow': ((78, 32, 154), (0, 8, 24), 32), 'quarter': ((-80, 36, -156), (0, 8, -26), 32), 'port': ((270, 18, 0), (0, 14, 0), 43), 'stbd': ((-270, 18, 0), (0, 14, 0), 43), 'top': ((0, 460, 0), (0, 0, .01), 26),
         'bridge': ((28, 32, 50), (0, 17, 15), 40), 'bridgeb': ((-32, 34, -14), (0, 17, 10), 40), 'nav': ((12, 27, 40), (0, 19, 14), 38), 'mid': ((42, 30, -30), (0, 10, -4), 44), 'after': ((30, 24, -58), (0, 11, -28), 40), 'afterf': ((-32, 26, 0), (0, 11, -26), 40), 'fore': ((26, 20, 96), (0, 6, 66), 44),
         'stern': ((22, 12, -118), (0, 4, -84), 40), 'under': ((34, -10, -108), (0, -4, -74), 34), 'case': ((38, 12, 30), (9, 7, 4), 38), 'caseb': ((34, 13, -48), (8, 7, -20), 38), 'nose': ((20, 9, 114), (0, 3, 82), 40), 'tops': ((22, 40, 42), (0, 30, 13), 30), 'air': ((-52, 46, 100), (0, 14, 6), 34), 'ahead': ((3.5, 11, 78), (0, 24, 14), 30), 'quart43': ((60, 6, -150), (0, 14, 0), 24), 'topsb': ((-24, 33, -14), (0, 29, 13), 30)}
LAMPS = [(3.1, LP, -.9, 1), (4.5, LP, 7.0, 1)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.012, paint=lambda z: 'wood'); H.crease = 40; out.append(H)
    underwater(out); bulge(out); forward(out); battery(out); sides(out); forecastle(out); quarter(out); barbettes(out); shelter(out); stands(out); house(out); conning(out); bridges(out); foremast(out); funnels(out); boats(out); after(out); mainmast(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl15m': 28, 'bl6c': 30, 'qf4': 30, 'pom8': 30, 'pom4': 30, 'aa1': 35})


# ---- below her waterline ------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); F_ = lambda z: FR(z); k = 1/FT
    K_.screws(K, [(6.2*k, F_(-43), 2.4*k, 8.45*k, F_(-63.3), 2.35*k, ((F_(-62.5), 5.6*k, 6.8*k), (F_(-53.5), 5.2*k, 5.4*k)), 15.0), (2.5*k, F_(-57), 2.5*k, 3.95*k, F_(-74.54), 2.35*k, ((F_(-73.8), .5*k, 4.1*k),), 14.0)])
    sk = [(-64, .06), (-71.4, .06), (-72.2, .5), (-73.4, 1.4), (-74.2, 1.65)]; up = [(-74.4, 2.4), (-73, 1.2), (-71, .6), (-64, .14)]; o = [(z, Y(h)) for z, h in sk+up]; m = len(sk)
    for q in (1, -1): K.add([(q*(.03 if j < m else .34), y, z) for j, (z, y) in enumerate(o)], [tuple(range(len(o)))[::1 if q < 0 else -1]], 'hull')
    K.tube([(0, Y(h), z) for z, h in sk], .07, 8, 'hull')
    # two rudders on her centreline: a small one abaft her inner screws, her great one behind it on its horn
    rudder(K, [(Y(.62), -74.9), (Y(1.7), -74.6), (Y(2.85), -74.95)], [(Y(.62), -78.1), (Y(1.7), -78.8), (Y(2.85), -78.4)], .5); K.lathe([(.3, Y(2.6)), (.3, Y(4.6))], 0, 0, -76.2, 'y', 18, 'hull')
    rudder(K, [(Y(.72), -81.0), (Y(2.9), -80.7), (Y(3.6), -83.6), (Y(6.0), -84.4)], [(Y(.72), -88.0), (Y(2.9), -88.4), (Y(4.6), -88.75), (Y(6.0), -88.9)], .74); K.lathe([(.42, Y(4.4)), (.42, Y(6.6))], 0, 0, -84.4, 'y', 22, 'hull'); K.box(.46, 2.2, 1.5, 0, Y(4.6), -83.3, .12, 'hull')
    bilge_keel(K, L, -38, 38, y=lambda z: Y(1.05)+.0004*abs(z)**2.0, d=.8)


# ---- the side of her forecastle ------------------------------------------------------------------------------------------------------------
face = lambda z, y: lerp(min(FE(z), ME(z)) if z > 46 else FE(z), FE(z), max(0, min(1, (y-K_.L.sheer(z))/(FH(z)-K_.L.sheer(z)))))
yaw_ = lambda z: pi/2-math.atan2(FE(z-.3)-FE(z+.3), .6)


def forward(out):
    F = P('Forecastle_Side'); out.append(F); F.crease = 38
    dz = [92.9, 92.6, 92.2, 91.4, 90.4, 89, 87, 85, 83, 80, 77, 73, 69, 65, 60, 56, 52, 49, 46, 43, 40, 36, 32, 28, 24, 19.5, 18.2, 16.8, 15.5, 13, 10, 5, 0, -6, -12, -16, -20.6, -22, -23.5, -25, -28, -30.2, -33, -36, -40]
    strips(F, [z for z in dz if z >= 83][::-1], FE, fc, 'deck'); strips(F, [z for z in dz if z <= 83][::-1], FE, fc, 'wood')
    for sg in (1, -1):
        far = [z for z in dz if z >= 19.5]
        for a, b in zip(far, far[1:]):
            n = 1 if a > 86 or a < 24.5 else max(1, int((a-b)/.9)); V = []
            for z in [lerp(b, a, i/n) for i in range(n+1)]:
                y0, y1 = K_.L.sheer(z)-.03, FH(z)
                for y, t in ((y0, 0), (lerp(y0, y1, .5), .5), (y1, 1)): q = z-(1-t)*.42*max(0, (z-86)/6.9); w0 = min(FE(z), ME(min(q, 92.3))) if z > 46 else FE(z); V.append((sg*lerp(w0, FE(z), t), y, q))
            F_ = [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3) for i in range(n) for j in (0, 1)]; F.add(V, F_ if sg > 0 else [f[::-1] for f in F_], 'grey')
        zz = [z for z in dz if z > 46]+[lerp(46, -39.8, i/120) for i in range(121)]; F.tube([(sg*(FE(z)+.012), FH(z)+.01, z) for z in zz], .05, 6, 'grey'); F.tube([(sg*(FE(z)-.3), fc(FE(z)-.3, z)+.045, z) for z in zz[6:]], 1, mat='grey', sq=(.06, .09))
        F.tube([(sg*(ME(z)+.02), K_.L.sheer(z)+.012, z) for z in [lerp(56, -92.2, i/190) for i in range(191)]], .06, 6, 'grey'); F.tube([(sg*(ME(z)+.05), K_.L.sheer(z)-.22, z) for z in [lerp(54, -36, i/90) for i in range(91)]], 1, mat='grey', sq=(.09, .07))
        for z in (88.4, 85, 81.6, 78, 74.4, 71, 67.4, 63.8, 60, 56.4, 52.4, 48.6, 43.6, 39.8, 36, 31.4, 27.6, 23.6): scuttle_lid(F, sg*face(z, FH(z)-.95), FH(z)-.95, z, sg*yaw_(z), .19)
        for z in (34, 21.6): F.push(T(sg*FE(z), 0, z) @ RY(sg*yaw_(z))); F.door(0, qd(FE(z), z)+.05, .0, 'z+', .74, 1.62); F.pop()
        for z in (25.6, 38): F.push(T(sg*FE(z), 0, z) @ RY(sg*yaw_(z))); F.rungs(0, qd(10, z)+.3, FH(z), .0, 'z+', .42, .3, .1); F.pop()
        for z0, z1 in ((60, 50.5), (45.4, 40.6)): zz = [lerp(z0, z1, i/12) for i in range(13)]; F.tube([(sg*(face(z, Y(14.3))+.1), Y(14.3), z) for z in zz], .025, 5, 'rail'); [F.rod((sg*face(z, Y(14.3)), Y(14.3), z), (sg*(face(z, Y(14.3))+.1), Y(14.3), z), .018, 4, 'rail') for z in zz[::3]]
    F.tube([(0, lerp(Y(13.9), FH(92.8)+.02, i/8), lerp(92.4, 92.92, (i/8)**1.4)) for i in range(9)], .17, 12, 'grey')
    # the deck over her battery, seen from below: plated, on frames
    o = [(FE(z), z) for z in (-39.9, -35, -30.2, -25, -20.6, -12, 0, 10, 15.5, 19.6)]; deck_plate(F, both(o), Y(16.1)-.03, .16, 'grey')


# ---- her battery: her side set back in steps, a 6-inch in the angle of each, her deck carried out over them ---------------------------------------------
BW = [(10.05, 19.6), (10.25, 17.2), (10.25, 14.25), (12.5, 14.25), (10.7, 10.15), (10.3, 8.7), (10.3, 6.0), (12.55, 6.0), (10.7, 1.9), (10.3, .4), (10.3, -2.25), (12.55, -2.25), (10.7, -6.4), (10.3, -7.9), (10.3, -10.55), (12.1, -10.55), (12.95, -12.3), (12.95, -14.7), (12.2, -17.45), (10.5, -17.45), (10.5, -20.2), (10.1, -25.4), (9.95, -28.35), (7.95, -28.35), (7.95, -31.0), (7.8, -34.8), (5.9, -37.9), (4.4, -38.8)]


def battery(out):
    B = P('Battery'); out.append(B); lo, hi = (lambda x, z: qd(x, z)-.06), (lambda x, z: Y(16.1)-.1)
    for sg in (1, -1):
        for a, b in zip(BW, BW[1:]): p = [(sg*a[0], a[1]), (sg*b[0], b[1])]; B.wall(p[::-1] if sg > 0 else p, lo, hi, .07); B.beam((p[1][0], lo(*b), b[1]), (p[1][0], hi(*b), b[1]), .1, .1, 'grey')
        footband(B, [(sg*x, z) for x, z in BW], qd) if False else None
        for i, (w, z, r) in enumerate(CS):
            B.lathe([(1.5, -.03), (1.5, .03), (0, .035)], sg*w, qd(w, z), z, 'y', 44, 'grey'); B.lathe([(1.45, -.12), (1.45, .0)], sg*w, Y(16.1)-.18, z, 'y', 40, 'grey')
            B.ring(1.42, .05, sg*w, Y(16.1)-.22, z, 'y', 40, 5, 'grey')
            zi = z-1.0 if i < 4 else z+1.0; ready_box(B, sg*((10.3 if i < 4 else 10.5 if i == 4 else 7.95)+.35), qd(10.5, zi), z+(1.9 if i < 4 else -1.9), 1.1, .85, .46, sg*pi/2)
        fit(B, [BW[k] for k in (15, 16, 17, 18)], qd, Y(15.9), [(0, .5, 's'), (1, .18, 's'), (1, .5, 'g'), (1, .82, 's'), (2, .3, 'd'), (2, .7, 's')], sg=(sg,)) if False else None
        for z, v in ((-13.0, 14.9), (-14.1, 14.9)): scuttle_lid(B, sg*12.98, Y(v), z, sg*pi/2, .17)
        B.push(T(sg*12.98, 0, -13.5) @ RY(sg*pi/2)); B.box(.0, .0, .0, 0, 0, 0, 0, 'grey') if False else None; B.pop()
        for (a, b), ts in (((BW[3], BW[4]), (.35, .7)), ((BW[7], BW[8]), (.35, .7)), ((BW[11], BW[12]), (.35, .7)), ((BW[20], BW[21]), (.55, .85)), ((BW[24], BW[25]), (.4, .8))):
            for t in ts: x, z, W = wallspot(b, a, t); W = W if math.sin(W) > 0 else W+pi; scuttle_lid(B, sg*(x+.04*math.sin(W)), Y(14.95), z+.04*math.cos(W), sg*W, .16)
        for a, b, t in ((BW[24], BW[25], .15), (BW[25], BW[26], .5), (BW[20], BW[21], .2)): x, z, W = wallspot(b, a, t); W = W if math.sin(W) > 0 else W+pi; B.push(T(sg*(x+.04*math.sin(W)), 0, z+.04*math.cos(W)) @ RY(sg*W)); B.door(0, qd(x, z)+.05, 0, 'z+', .74, 1.62); B.pop()
        # frames under her deck's edge, from the wall out
        for z in (17.4, 12.4, 4.2, -4.4, -22.4): w1 = FE(z)-.1; w0 = min(10.6, w1-.4); B.push(T(sg*w0, Y(16.1)-.19, z) @ RY(sg*pi/2)); B.side([(0, 0), (w1-w0, 0), (w1-w0, -.1), (0, -.75)], .06, 0, mat='grey'); B.pop()
        zz = [lerp(18.8, -24, i/60) for i in range(61)]; B.tube([(sg*(FE(z)-.02), Y(16.1)-.14, z) for z in zz], 1, mat='grey', sq=(.1, .3))
        # what runs along her side there: rails between the guns where her deck is open to the sea
        for z0, z1 in ((12.6, 9.0), (4.4, .8), (-3.8, -7.4)): rails(B, [(sg*(ME(z)-.12), z) for z in (z0, (z0+z1)/2, z1)], lambda x, z: qd(x, z)-.01, closed=False, every=1.2)


# ---- on her side ------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH = K_.L.sheer
    F.tube([(0, y, L.z(L.stem((y-L.base)/FT))+.02) for y in [lerp(Y(1.0), Y(14.05), i/34) for i in range(35)]], .1, 8, 'hull')
    for sg in (1, -1):
        for z0, z1, n, h in ((84, 42, 15, 12.2), (38, -8, 12, 11.7), (-34, -88, 20, 12.0), (80, 64, 6, 10.4), (-68, -86, 7, 10.4)): [side_port(F, L, sg, lerp(z0, z1, i/(n-1)), Y(h), .165) for i in range(n)]
        for h, z0, z1 in ((10.95, 84, -88), (7.0, 76, 66), (7.0, -70, -80)): F.tube([(sg*(L.half(z, Y(h))+.02), Y(h), z) for z in [lerp(z0, z1, i/150) for i in range(151)]], 1, mat='grey' if h > 9 else 'hull', sq=(.07, .07))
        for k in range(29): z = 77-5.4*k; F.tube([(sg*(L.half(z, Y(h))+.004), Y(h), z) for h in (10.15, 10.5, 10.9)], .018, 4, 'grey')
        for z in (81, 53, 28, -26, -50, -84):
            v = Y(10.3)
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in (76.4, 60.2, 44.6, 22.6, -15, -43.6, -64.4): x = max(L.half(z, Y(h)) for h in (10.3, 11.5)); F.box(.3, 1.9, .62, sg*(x+.12), Y(11.3), z, .05, 'grey'); [F.cube(.34, .06, .66, sg*(x+.13), Y(v), z, 'grey') for v in (10.5, 11.3, 12.1)]
        for z in range(72, -84, -10): F.tube([(sg*(L.half(z, Y(12.9))-.05), Y(12.9), z), (sg*(L.half(z, Y(12.75))+.09), Y(12.75), z), (sg*(L.half(z, Y(10.7))+.09), Y(10.7), z)], .045, 6, 'grey')
        z0, z1 = -47.4, -53.6; F.stairs((sg*(L.half(z1, Y(9.8))+.55), Y(10.0), z1), (sg*(ME(z0)+.8), SH(z0)-.05, z0), .75); o = side([(ME(z0)-.02, z0-.2), (ME(z0)+1.3, z0-.2), (ME(z0)+1.3, z0+1.3), (ME(z0)-.02, z0+1.3)], sg); deck_plate(F, o, SH(z0), .07); lines_on(F, [(sg*(ME(z0)+1.25), z0), (sg*(ME(z0)+1.25), z0+1.25)], SH(z0), every=1.0)
        F.tube([(sg*(L.half(z, Y(12.4))+.24), Y(12.4), z) for z in [lerp(36, 21, i/8) for i in range(9)]], .13, 10, 'wood'); [F.cube(.4, .12, .14, sg*(L.half(z, Y(12.4))+.1), Y(12.22), z, 'grey') for z in (34, 28.4, 22.6)]
        for z in ((87.0, 82.6) if sg < 0 else (87.0,)): anchor_(F, sg, face, z, Y(15.1), 0)
        anchor_(F, sg, lambda z, y: L.half(z, y), -84.8, Y(12.4), 0, .85) if sg > 0 else None
        z, y = -89.4, Y(12.6); x = L.half(z, y); F.push(T(sg*(x+.02), y, z) @ RY(sg*(pi/2+.55))); F.box(.7, .55, .12, 0, 0, .0, .08, 'grey'); F.box(.46, .3, .06, 0, 0, .06, .06, 'black'); F.pop()
    z = -94.2; F.push(T(0, Y(12.3), z+.02) @ RY(pi)); F.box(1.0, .6, .1, 0, 0, .06, .08, 'grey'); F.box(.7, .34, .06, 0, 0, .12, .08, 'black'); F.pop()                                  # fairlead and scuttles in her transom


# ---- her forecastle deck ----------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); y = lambda w, z: fc(w, z)
    for sg in (1, -1):
        for w0, z0, w1, z1, dw, dz in ((1.15, 87.4, 1.7, 72.6, 2.7, 74.2),)+(((2.3, 82.8, 3.6, 70.4, 4.5, 72.0),) if sg < 0 else ()):
            at = lambda t: (sg*lerp(w0, w1, t), lerp(z0, z1, t)); n = 40; F.cable([(at(i/n)[0], fc(*at(i/n))+.14, at(i/n)[1]) for i in range(n+1)], .095); F.lathe([(.8, -.02), (.85, .07), (.68, .17), (.48, .17), (.43, .02), (0, .02)], sg*w0, y(w0, z0+.5), z0+.5, 'y', 28, 'grey')
            holder(F, sg*w1, y(w1, z1), z1-.1, .9); F.lathe([(.56, 0), (.56, .28), (.46, .38), (.32, .38), (.32, .04), (0, .04)], sg*dw, y(dw, dz), dz, 'y', 24, 'grey'); F.cable([(sg*lerp(w1+.42, dw-.2, i/8), y(w1, z1)+.42-.05*i, lerp(z1+.1, dz-.1, i/8)) for i in range(9)], .095)
            a = [at(t) for t in (0, .33, .66, .97)]; F.add([(p[0]+.42, fc(*p)+.02, p[1]) for p in a]+[(p[0]-.42, fc(*p)+.02, p[1]) for p in a[::-1]], [tuple(range(8))[::-1]], 'deck'); [F.box(.46, .3, .85, at(t)[0], fc(*at(t))+.16, at(t)[1], .04, 'grey') for t in (.3, .6)]
        # two breakwaters, one behind the other, each a V open amidships over the cables' run
        for q in ([(.0, 68.0), (3.2, 67.4), (6.4, 64.6), (7.7, 62.4)], [(5.4, 60.6), (7.4, 58.6), (8.7, 56.2)]):
            top = lambda x, z: fc(x, z)+.95; pt = [(sg*w, z) for w, z in q[::-1]]; F.wall(pt if sg > 0 else pt[::-1], lambda x, z: fc(x, z)-.05, top, .05); F.tube([(x, top(x, z), z) for x, z in pt], .05, 6, 'grey')
            for a, b in zip(q, q[1:]):
                for t in (.2, .6): x, z = sg*lerp(a[0], b[0], t), lerp(a[1], b[1], t); F.beam((x, fc(x, z)+.88, z), (x, fc(x, z)+.02, z-.8), .05, .1, 'grey')
        paravane_(F, sg*5.0, y(5, 64.2)+.62, 63.9, sg*.66)
        for w, z in ((3.4, 80.0), (6.6, 60.2), (8.6, 47.0), (8.4, 27.0)): bitts_(F, sg*w, y(w, z), z, 0, .9)
        for z in (89.4, 85, 77.4, 68.4, 58.4, 47.6, 27.4): fairlead_(F, sg*(FE(z)-.26), fc(FE(z), z), z, sg*math.atan2(FE(z-.5)-FE(z+.5), 1))
        for w, z, r, h in ((3.2, 77.6, .24, .65), (4.9, 75.6, .26, .7), (5.4, 70.4, .26, .7), (4.0, 61.0, .28, .75), (7.6, 55.4, .3, .8), (6.9, 51.0, .28, .75), (8.0, 43.2, .3, .8), (6.6, 41.4, .28, .75), (8.9, 36.4, .3, .8), (7.8, 32.0, .3, .8), (8.8, 24.2, .3, .8), (9.0, 17.4, .3, .8), (10.2, -23.6, .28, .75), (7.6, -29.0, .3, .8)): mushroom(F, sg*w, y(w, z), z, r, h)
        for w, z, l in ((7.4, 48.8, 2.4), (6.9, 38.8, 1.8), (8.3, 29.4, 2.0), (8.4, 21.4, 1.7)): skylight(F, sg*w, y(w, z), z, 1.25, l)
        for w, z, r in ((4.6, 56.6, 0), (8.6, 52.4, pi/2), (7.0, 45.0, .4), (8.9, 40.6, pi/2), (7.4, 34.8, 0), (9.2, 33.6, pi/2), (7.9, 25.4, 0), (11.6, 4.4, pi/2), (10.4, -2.4, pi/2), (10.4, -8.6, pi/2), (10.6, -17.4, pi/2), (8.8, -26.4, .5), (5.9, -34.8, .5)): ready_box(F, sg*w, y(w, z), z, 1.15, .85, .52, sg*r)
        for w, z in ((3.0, 57.6), (6.0, 26.8), (10.2, .8)): hosereel(F, sg*w, y(w, z), z, .3*sg, .34, .55)
        for w, z in ((2.9, 84.6-3), (5.8, 67.0), (7.7, 37.0)): hatch(F, sg*w, y(w, z), z, .9, 1.2)
        cable_drum(F, sg*4.4, y(4.4, 69.2), 68.9, sg*.5, .48, .8)
        zz = [lerp(91.8, -33.4, i/130) for i in range(131)]; rails(F, [(sg*(FE(z)-.13), z) for z in zz], lambda x, z: fc(x, z)-.01, closed=False, every=1.8)
        rails(F, [(sg*(FE(z)-.13), z) for z in (-34.8, -37, -38.6)], lambda x, z: fc(x, z)-.01, closed=False, every=1.6)
        x0, z0 = FE(-34.1), -34.1; F.stairs((sg*(x0+.75), qd(9, -37.4), -37.6), (sg*(x0-.35), fc(x0, z0), z0-.0), .8)
        x, z = sg*(FE(73)-.5), 73; v = fc(x, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.8, v+3.35, z), (x+sg*1.4, v+3.2, z)], .08, 9, 'grey')
        for z in (54.4, -15): F.push(T(sg*(FE(z)-.04), fc(FE(z), z)+.62, z) @ RY(sg*pi/2)); F.lathe([(.36+.075*math.cos(2*pi*k/8), .1+.075*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=22, mat='canvas'); F.pop()
        # wash-deck lockers and spare spars along the house abreast her funnel, ladders to her shelter deck
        F.stairs((sg*10.4, fc(10, 16.4), 16.6), (sg*9.5, SD, 13.2), .7) if False else None
        F.tube([(sg*9.95, y(10, z)+.34, z) for z in [lerp(-4, -15, i/5) for i in range(6)]], .12, 9, 'wood'); [F.cube(.5, .22, .16, sg*9.95, y(10, z)+.11, z, 'grey') for z in (-5.4, -9.5, -13.6)]
    v = y(0, 76.4); F.lathe([(.9, -.03), (.9, .08), (.62, .16), (.42, .34), (.38, .74), (.46, .98), (.8, 1.08), (.8, 1.3), (.55, 1.4), (0, 1.42)], 0, v, 76.4, 'y', 34, 'grey')
    for z in (80.6, 70.2, 65.6): hatch(F, 0, y(0, z), z, 1.0, 1.25)
    a, b = 91.6, y(0, 91.6); F.tube([(0, b, a), (0, b+6.4, a+.05)], .06, 8, 'grey'); [F.rod((q*.4, b, a-1.0), (0, b+2.6, a+.02), .025, 5, 'grey') for q in (1, -1)]; F.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+6.4, a+.05, 'y', 12, 'grey')


# ---- her quarterdeck --------------------------------------------------------------------------------------------------------------------
def quarter(out):
    F = P('Quarterdeck'); out.append(F); y = lambda w, z: qd(w, z)
    for sg in (1, -1):
        e = lambda z: ME(z)-.14; zz = [lerp(-24, -90, i/75) for i in range(76)]; rails(F, [(sg*e(z), z) for z in zz], lambda x, z: qd(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(-47.4), -46.8, .9)])
        F.tube([(sg*(ME(z)-.32), qd(ME(z)-.32, z)+.045, z) for z in [lerp(-24, -89, i/75) for i in range(76)]], 1, mat='grey', sq=(.06, .09))
        for w, z, l in ((7.6, -44.0, 2.4), (3.2, -66.4, 2.4), (6.6, -63.6, 2.2), (8.6, -51.0, 1.6), (2.6, -78.0, 1.6)): skylight(F, sg*w, y(w, z), z, 1.3, l)
        for w, z in ((9.6, -37.2), (6.6, -48.2), (3.2, -82.4)): hatch(F, sg*w, y(w, z), z, .95, 1.4)
        for w, z, r, h in ((11.4, -24.4, .3, .8), (10.6, -33.6, .3, .8), (10.2, -41.4, .3, .8), (7.0, -52.0, .28, .75), (8.8, -56.6, .3, .8), (4.4, -62.6, .3, .8), (3.6, -72.4, .3, .8), (2.0, -85.0, .28, .7)): mushroom(F, sg*w, y(w, z), z, r, h)
        for w, z, r in ((9.2, -39.6, .5), (7.0, -42.0, .8), (9.4, -46.6, pi/2), (7.4, -54.0, 0), (6.8, -59.4, .4), (5.2, -61.0, .7), (5.6, -73.6, 0)): ready_box(F, sg*w, y(w, z), z, 1.25, 1.0, .7, sg*r)
        for z in (-30.6, -50, -70): bitts_(F, sg*(ME(z)-1.2), y(ME(z)-1.2, z), z, sg*math.atan2(ME(z-.5)-ME(z+.5), 1), .92)
        bitts_(F, sg*2.4, y(2.4, -86.4), -86.4, -sg*.4, .9)
        for z in (-28, -42, -58, -74, -86): fairlead_(F, sg*(ME(z)-.26), qd(ME(z), z), z, sg*math.atan2(ME(z-.5)-ME(z+.5), 1))
        for w, z in ((8.6, -48.9), (6.9, -65.2)): hosereel(F, sg*w, y(w, z), z, sg*pi/2, .34, .55)
        for z in (-32, -38, -44, -54, -60, -66, -72, -78): x = sg*(ME(z)-1.35); v = qd(x, z); F.rod((x, v, z), (x, v+2.0, z), .035, 6, 'rail'); [F.rod((x, v+1.5, z), (x-sg*.6, v, z+k), .02, 5, 'rail') for k in (-.5, .5)]
        for z in (-82.4, -45.4): x = sg*(ME(z)-.55); v = qd(x, z); F.lathe([(.2, 0), (.2, .08), (.13, .3), (.13, .62), (.1, .64), (0, .6)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.1, z), (x+sg*.2, v+2.6, z), (x+sg*.8, v+2.85, z), (x+sg*1.4, v+2.7, z)], .08, 9, 'grey')
        # the slides of her stream anchors' cables run aft on either side
        F.cable([(sg*lerp(1.4, 1.1, i/20), y(1.3, lerp(-80, -91, i/20))+.12, lerp(-80, -91, i/20)) for i in range(21)], .08); holder(F, sg*1.45, y(1.4, -79.6), -79.6, .72)
        x, z = sg*(ME(-88)-.05), -88.0; F.push(T(x, qd(ME(z), z)+.5, z) @ RY(sg*1.95)); F.lathe([(.36+.075*math.cos(2*pi*k/8), .1+.075*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=22, mat='canvas'); F.pop()
        cable_drum(F, sg*6.2, y(6, -70.4), -70.2, sg*.3, .5, .85)
    for sg in (1, -1): [oer_tub(F, sg, w, z, qd(w, z)+.0, 1.28, 1.0) for w, z, v in OE if v is None]
    v = y(0, -76.0); F.lathe([(.9, -.03), (.9, .08), (.62, .16), (.42, .34), (.38, .74), (.46, .98), (.8, 1.08), (.8, 1.3), (.55, 1.4), (0, 1.42)], 0, v, -76.0, 'y', 34, 'grey')
    for z, w, l in ((-71.4, 1.5, 1.0), (-83.0, 1.3, 1.2)): hatch(F, 0, y(0, z), z, w, l)
    skylight(F, 0, y(0, -87.2), -87.2, 1.4, 1.8)
    a, b = -91.8, y(0, -91.8); F.tube([(0, b, a), (0, b+7.2, a-.5)], .06, 8, 'grey'); [F.rod((q*.45, b, a+1.4), (0, b+3.0, a-.18), .028, 5, 'grey') for q in (1, -1)]; F.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+7.2, a-.5, 'y', 12, 'grey')
    ends = [(sg*(ME(z)-.14), z) for sg, zz in ((1, (-90, -91.4, -92.4, -92.9)), (-1, (-92.9, -92.4, -91.4, -90))) for z in zz]; lines_on(F, ends, lambda x, z: qd(x, z)-.01, every=1.5)


# ---- the armoured rings under her turrets --------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 4.97
    for (n, z, h, _), s in zip(TT, [q for m in 'ABXY' for q in SEATS if q[1] == f'Turret_{m}']):
        y = s[3]-.05; b = on(0, z)-.1 if n != 'X' else qd(0, z)-.1; A.lathe([(R, b-.3), (R, y-.12), (R+.04, y-.1), (R+.04, y-.03), (R-.08, y), (0, y)], 0, 0, z, 'y', 96, 'grey')
        A.lathe([(R+.05, b-.3), (R+.05, b+.42), (R, b+.44)], 0, 0, z, 'y', 96, 'dark')
        if y-b < 2: continue
        A.ring(R+.02, .026, 0, lerp(b, y, .55), z, 'y', 88, 4, 'grey')
        for k in range(12): t = 2*pi*(k+.5)/12; A.beam(((R+.004)*math.cos(t), b, z+(R+.004)*math.sin(t)), ((R+.004)*math.cos(t), y-.12, z+(R+.004)*math.sin(t)), .16, .02, 'grey')
        with A.at(T(0, 0, z)):
            for q in (1, -1): A.push(RY(q*1.35)); A.rungs(0, b+.4, y-.3, R, 'z+', .42, .33, .11); A.pop(); A.push(RY(q*(.7 if n == 'B' else 2.45))); A.box(.9, 1.0, .34, 0, b+.85, R+.14, .04, 'grey'); A.pop()


# ---- the long house on her forecastle deck, her shelter deck over it -----------------------------------------------------------------------------
H0 = [(2.6, -31.2), (9.5, -19.0), (9.5, 13.0), (5.8, 32.0)]
D0 = [(2.7, -31.35), (7.95, -22.2), (9.4, -20.6), (12.3, -19.4), (13.0, -18.2), (13.0, 6.4), (9.65, 13.15), (5.95, 32.2)]
at_ = lambda t: lerp(-19, 13, t)


def shelter(out):
    A = P('Shelter_Deck'); out.append(A); A.crease = 28; c = both(H0); f0 = lambda x, z: on(x, z)-.06
    A.prism(c, f0, SD-.06, 'grey', bottom=False, top=False); footband(A, c, on); d = both(D0); deck_plate(A, d, SD, .1, 'wood')
    o = [q for q in D0]
    for sg in (1, -1):
        A.tube([(sg*(x+.02), SD-.07, z) for x, z in o], 1, mat='grey', sq=(.1, .2)); rails(A, [(sg*(x-.12), z) for x, z in o[1:]], SD, closed=False, every=1.6)
        zs = [-18+3.0*k for k in range(9)]                                               # the pillars under its edge
        for z in zs: A.tube([(sg*12.85, fc(12.85, z), z), (sg*12.85, SD-.1, z)], .06, 8, 'grey'); A.beam((sg*12.85, SD-.16, z), (sg*9.5, SD-.16, z), .08, .14, 'grey')
        zz = [lerp(13.4, 31.6, i/20) for i in range(21)]
        A.stairs((sg*10.6, fc(10, -22.0), -21.6), (sg*9.3, SD, -18.3), .7) if False else A.stairs((sg*7.6, fc(7, 25.6), 26.0), (sg*7.35, SD, 23.0), .62)
        A.rungs(sg*9.55, fc(9.5, -3)+.3, SD+.1, -17.2, 'x+' if sg > 0 else 'x-', .42, .32, .12)
        for w, z, r in ((8.7, 9.4, pi/2), (12.4, 7.0, pi/2), (12.4, -11.4, pi/2), (6.4, 25.4, .3), (6.8, 18.6, .3)): ready_box(A, sg*w, SD, z, 1.1, .85, .5, sg*r)
        for w, z, r, h in ((8.2, 13.8, .28, .75), (12.2, -2.2, .28, .75), (4.3, -20.4, .3, .8), (8.0, -19.6, .3, .8), (7.6, 21.0, .28, .7)): mushroom(A, sg*w, SD, z, r, h)
        trunk_v(A, sg*4.6, SD, -19.9, 1.6, 2.0, 1.4) if False else None; hosereel(A, sg*6.1, SD, 22.6, sg*1.2, .32, .5)
        for w, z, _ in H4: A.lathe([(1.35, -.02), (1.35, .06), (0, .06)], sg*w, SD, z, 'y', 44, 'grey'); A.bolts(28, 1.25, sg*w, SD+.06, z, r=.02); [ready_box(A, sg*(w-3.3+.5*k), SD, z+e, 1.0, .85, .5, sg*pi/2) for k, e in ((0, 1.7), (0, .4))]
        oer_tub(A, sg, OE[1][0], OE[1][1], SD, 1.22, 1.0)
        x, z, W = wallspot(H0[2], H0[3], .3); carley(A, sg*(x+.32), fc(x, z)+1.35, z+.1, 1.2, 2.4, RY(sg*W) @ RX(1.45)); carley(A, sg*9.82, fc(9.5, -14)+1.4, -14.6, 1.2, 2.4, RY(sg*pi/2) @ RX(1.45))
    fit(A, H0, on, SD-.2, [(0, .12, 's'), (0, .24, 'd'), (0, .38, 's'), (0, .52, 'g'), (0, .66, 's'), (0, .8, 'd'), (0, .92, 's')]+[(1, (k+.5)/15, 'sdsgssdsgssdssg'[k]) for k in range(15)]+[(2, .06, 's'), (2, .15, 'd'), (2, .45, 's'), (2, .55, 'g'), (2, .65, 's'), (2, .75, 'd'), (2, .84, 's'), (2, .94, 's')])


# ---- the house her bridge stands on ----------------------------------------------------------------------------------------------------------------
H1 = [(3.45, 8.95), (7.0, 9.2), (7.85, 9.7), (7.95, 13.0), (3.3, 21.35), (2.6, 21.6)]


# ---- the bulge along her side ------------------------------------------------------------------------------------------------------------
def bulge(out):
    """What shows of it over the water: the bead where its shelf turns, the seams across it, the mouths of her drains along its top."""
    F = P('Bulge'); out.append(F); W = lambda z, h: L.half(z, Y(h))
    for sg in (1, -1):
        zz = [lerp(60, -62, i/130) for i in range(131)]; F.tube([(sg*(W(z, 9.35)+.015), Y(9.35), z) for z in zz], .035, 6, 'grey'); F.tube([(sg*(W(z, 10.08)+.02), Y(10.08), z) for z in zz], .045, 6, 'grey')
        for k in range(21): z = 55-5.6*k; F.tube([(sg*(W(z, h)+.012), Y(h), z) for h in (8.9, 9.33, 9.7, 10.05)], .022, 4, 'grey')
        for k in range(17):                                                                    # drains out through her side, a hood over each
            z = 50-6.1*k; x = W(z, 10.5); F.push(T(sg*(x+.02), Y(10.55), z) @ RY(sg*pi/2)); F.lathe([(.13, -.05), (.13, .12), (.09, .12), (.09, .02), (0, .02)], ax='z', seg=16, mat='grey'); F.lathe([(.09, .06), (0, .06)], ax='z', seg=14, mat='black'); F.beam((-.2, .2, .08), (.2, .2, .08), .06, .14, 'grey'); F.pop()
        for z in (39, 12, -16, -43): F.push(T(sg*(W(z, 9.0)+.0), Y(8.95), z) @ RY(sg*pi/2)); F.lathe([(.42, 0), (.42, .03), (0, .03)], ax='z', seg=26, mat='grey'); F.bolts(14, .36, 0, 0, .03, ax='z', r=.018); F.pop()      # the covers of its manholes


# ---- the pom-poms' stands abreast her funnel, her after Oerlikons' deck -------------------------------------------------------------------------
ST_ = [(7.35, -.3), (12.0, -.3), (12.6, .4), (12.6, 5.6), (12.0, 6.3), (7.35, 6.3)]


def stands(out):
    A = P('Pompom_Stands'); out.append(A); A.crease = 30; cz = PP[1]; rr = 3.05
    for sg in (1, -1):
        c = [(sg*x, z) for x, z in ST_]; c = c if sg > 0 else c[::-1]; A.prism(c, SD-.02, PD-.08, 'grey', bottom=False, top=False); footband(A, c, SD)
        o = [(sg*(PP[0]+rr*math.cos(t)), cz+rr*math.sin(t)) for t in [2*pi*(i+.5)/28 for i in range(28)]]; o = o if sg > 0 else o[::-1]; deck_plate(A, o, PD, .1, 'deck'); shield(A, o, PD-.12, PD+1.12, closed=True, every=1.2)
        A.lathe([(1.5, -.02), (1.5, .03), (0, .03)], sg*PP[0], PD, cz, 'y', 40, 'grey')
        for t in [2*pi*(i+.5)/28 for i in range(0, 28, 2)]:                                     # brackets under what stands out over the house
            x, z = PP[0]+rr*math.cos(t), cz+rr*math.sin(t)
            if 7.4 < x < 12.55 and -.25 < z < 6.25: continue
            xi, zi = min(max(x, 7.35), 12.6), min(max(z, -.3), 6.3); d = math.hypot(x-xi, z-zi)
            if d > .12: A.push(T(sg*xi, PD-.1, zi) @ RY(math.atan2(sg*(x-xi), z-zi))); A.side([(0, 0), (d, 0), (d, -.08), (0, -min(1.1, d*1.3+.3))], .05, 0, mat='grey'); A.pop()
        X = 'x+' if sg > 0 else 'x-'
        for z in (1.1, 3.0, 4.9): A.port(sg*12.62, SD+1.6, z, X, .17)
        A.door(sg*12.62, SD+.05, 2.05, X, .74, 1.62) if False else None; A.push(T(sg*12.62, 0, 2.05) @ RY(sg*pi/2)); A.door(0, SD+.05, 0, 'z+', .74, 1.62); A.pop()
        for w in (8.4, 10.9): A.port(sg*w, SD+1.6, 6.33, 'z+', .16); A.port(sg*w, SD+1.6, -.33, 'z-', .16)
        A.door(sg*9.7, SD+.05, 6.32, 'z+', .74, 1.62); A.door(sg*9.7, SD+.05, -.32, 'z-', .74, 1.62)
        A.push(T(sg*7.33, 0, 4.6) @ RY(-sg*pi/2)); A.rungs(0, SD+.3, PD+1.0, 0, 'z+', .42, .32, .12); A.pop()
        for z in (.7, 5.3): ready_box(A, sg*(PP[0]-2.3), PD, z+(.5 if z < 3 else -.5), .8, .7, .42, sg*(pi/2+(.5 if z < 3 else -.5)))
        carley(A, sg*12.82, SD+1.0, 4.3, 1.1, 2.1, RY(sg*pi/2) @ RX(1.5)); carley(A, sg*7.12, SD+1.35, 1.2, 1.2, 2.4, RY(-sg*pi/2) @ RX(1.5))


# ---- the house her bridge stands on ----------------------------------------------------------------------------------------------------------------
H1 = [(3.45, 8.95), (7.0, 9.2), (7.85, 9.7), (7.95, 13.0), (3.3, 21.35), (2.6, 21.6)]


def house(out):
    A = P('Bridge_House'); out.append(A); A.crease = 30; c = both(H1); A.prism(c, SD-.02, S2, 'grey', bottom=False, top=False); footband(A, c, SD); A.prism(c, S2-.05, S2, 'deck', bottom=False)
    for q in (1, -1): shield(A, [(q*x, z) for x, z in H1[1:5]][::q], S2-.02, S2+1.1, every=1.1); rails(A, [(q*3.5, 9.05), (q*6.9, 9.3)], S2, closed=False, every=1.1); oer_tub(A, q, OE[0][0], OE[0][1], S2, 1.2, 1.12)
    rails(A, [(-3.4, 9.05), (3.4, 9.05)], S2, closed=False, every=1.1)
    fit(A, H1, SD, S2-.1, [(0, .4, 's'), (0, .8, 's'), (2, .2, 's'), (2, .5, 'd'), (2, .8, 's'), (3, .1, 's'), (3, .2, 'd'), (3, .32, 's'), (3, .42, 'g'), (3, .54, 's'), (3, .64, 's'), (3, .76, 'd'), (3, .9, 's')])
    for s in (1, -1):
        A.stairs((s*5.6, SD, 6.4), (s*5.6, S2, 9.1), .66); ready_box(A, s*7.0, S2, 12.2, 1.0, .8, .46, s*pi/2); mushroom(A, s*4.3, S2, 18.0, .26, .7); hosereel(A, s*3.6, S2, 18.9, s*.5, .32, .5); flagbag(A, s*6.0, S2, 10.2, 1.4); mushroom(A, s*7.0, S2, 10.6, .24, .6)
    # the cabins and offices under her bridge, plated up to it, her windows forward
    h = [(3.9, 9.5), (4.35, 9.9), (4.35, 13.0), (2.0, 17.6), (1.3, 17.95)]; hc = both(h); A.prism(hc, S2-.02, P1-.1, 'grey', bottom=False, top=False); footband(A, hc, S2); fit(A, h, S2, P1-.1, [(1, .2, 's'), (1, .5, 'd'), (1, .8, 's'), (2, .12, 's'), (2, .3, 'g'), (2, .48, 's'), (2, .66, 'd'), (2, .86, 's')]); A.door(0, S2+.05, 9.48, 'z-', .72, 1.6); [A.port(e*w, S2+1.5, 9.48, 'z-', .16) for e in (1, -1) for w in (1.6, 3.0)]; [A.port(e, S2+1.5, 17.97, 'z+', .16) for e in (-.7, 0, .7)]


# ---- her conning tower ---------------------------------------------------------------------------------------------------------------------
CTO = [(1.95, 20.3), (3.3, 20.95), (3.3, 23.0), (1.35, 26.1), (.6, 26.55)]


def conning(out):
    C = P('Conning_Tower'); out.append(C); C.crease = 30; k = lambda e: [(x*(1-e/3.3), 23.2+(z-23.2)*(1-e/3.2)) for x, z in both(CTO)]; ring_ = lambda e, h: [(x, h, z) for x, z in k(e)]
    C.loft([ring_(0, SD-.05), ring_(0, CT-.32), ring_(.05, CT-.14), ring_(.18, CT-.03), ring_(.36, CT)], 'grey'); footband(C, both(CTO), SD); C.tube(ring_(-.012, CT-.98), .035, 5, 'grey', closed=True); C.tube(ring_(-.012, CT-.52), .035, 5, 'grey', closed=True)
    for a, b, ts in ((CTO[1], CTO[2], (.3, .75)), (CTO[2], CTO[3], (.14, .38, .62, .86))):
        for t in ts:
            x, z, W = wallspot(a, b, t)
            for s in (1, -1): C.push(T(s*x, CT-.75, z) @ RY(s*W)); C.box(.72, .28, .08, 0, 0, 0, .03, 'grey'); C.cube(.56, .09, .03, 0, 0, .045, 'black'); C.pop()
    for e in (-.42, .42): C.box(.66, .28, .08, e, CT-.75, 26.55, .03, 'grey'); C.cube(.5, .09, .03, e, CT-.75, 26.6, 'black')
    for s in (1, -1): x, z, W = wallspot(CTO[1], CTO[2], .52); C.push(T(s*x, 0, z) @ RY(s*W)); C.rungs(0, SD+.3, CT, 0, 'z+', .42, .32, .12); C.pop(); C.door(0, SD+.05, 20.3, 'z-', .7, 1.6) if s > 0 else None
    # the armoured director on its roof: a cone of a drum with a rounded crown, its fifteen-foot rangefinder through the back of it
    z = 22.3; C.lathe([(1.78, CT-.05), (1.78, CT+.14), (1.66, CT+.22), (1.42, CT+2.1), (1.34, CT+2.32), (1.12, CT+2.48), (.6, CT+2.56), (0, CT+2.58)], 0, 0, z, 'y', 48, 'grey'); C.ring(1.6, .03, 0, CT+.8, z, 'y', 48, 4, 'grey'); C.bolts(28, 1.72, 0, CT+.15, z, r=.025)
    C.box(1.9, 1.0, 1.0, 0, CT+1.7, z-1.15, .1, 'grey'); C.lathe([(.2, -2.9), (.24, -2.88), (.24, -2.25), (.18, -2.16), (.18, 2.16), (.24, 2.25), (.24, 2.88), (.2, 2.9), (0, 2.9)], 0, CT+1.75, z-.75, 'x', 22, 'grey'); [C.box(.62, .56, .6, e*2.55, CT+1.75, z-.75, .06, 'grey') for e in (1, -1)]; [C.cyl(.13, .05, e*2.55, CT+1.75, z-.43, 'z', 18, .008, 'glass') for e in (1, -1)]
    for t in (-.42, 0, .42): C.push(T(0, CT+1.5, z) @ RY(t)); C.push(T(0, 0, 1.5) @ RX(-.13)); C.box(.46, .34, .16, 0, 0, 0, .04, 'grey'); C.cube(.34, .17, .03, 0, 0, .085, 'glass'); C.box(.52, .04, .26, 0, .2, .06, .01, 'grey'); C.pop(); C.pop()
    C.cyl(.1, .3, -.55, CT+2.62, z-.1, 'y', 14, .02, 'grey'); C.door(0, CT+.95, z-1.66, 'z-', .56, 1.0) if False else None
    for s in (1, -1): C.push(T(0, 0, z) @ RY(s*1.95)); C.rungs(0, CT+.25, CT+2.2, 1.66, 'z+', .4, .3, .12); C.pop()


# ---- her bridges -------------------------------------------------------------------------------------------------------------------------------
arc_ = lambda w, z, r, a0, a1, n=8: [(w+r*math.cos(t), z+r*math.sin(t)) for t in [lerp(a0, a1, i/n) for i in range(n+1)]]
# the wide one: rounded wings, its front swept back either side of the middle; over it her compass platform, flat across her bow, its
# corners cut; the roof abaft that, her legs through it
B1 = [(2.3, 8.75), (4.0, 8.6)]+arc_(5.0, 9.75, 1.35, -1.9, .0)+[(6.35, 11.6), (6.05, 13.2), (2.35, 18.75), (1.75, 19.15)]
B2 = [(2.3, 9.0), (3.4, 9.0)]+arc_(3.75, 9.6, .6, -1.5, 0, 4)+[(4.35, 13.7), (4.1, 14.6), (3.75, 16.5), (2.75, 18.35), (2.3, 18.6)]
B3 = [(2.3, 8.7), (3.6, 8.7)]+arc_(3.75, 9.2, .5, -1.4, 0, 4)+[(4.25, 13.6), (3.6, 14.7), (1.4, 15.0)]


def window(B, x, y, z, W, w, h=.62, s=1):
    B.push(T(s*x, y, z) @ RY(s*W)); B.box(w+.1, h+.12, .05, 0, 0, 0, .02, 'grey'); B.cube(w-.02, h, .03, 0, 0, .02, 'glass'); B.cube(.035, h, .05, 0, 0, .02, 'grey'); B.box(w+.12, .035, .14, 0, h/2+.08, .05, .01, 'grey'); B.pop()


def struts(B, o, y, r0, foot, zc=FM, top=.1):
    """The deep webs and tubes a platform stands on, fanned out from the mast and the house below it."""
    for x, z in o:
        for q in (1, -1):
            r = math.hypot(x, z-zc)-.08; B.push(T(0, y-top, zc) @ RY(q*math.atan2(x, z-zc))); B.beam((0, -.09, r0*.6), (0, -.09, r), .12, .18, 'grey'); B.side([(r0, 0), (r, 0), (r, -.14), (r0, -foot)], .05, 0, mat='grey'); B.pop()


def bridges(out):
    B = P('Bridge'); out.append(B); B.crease = 28
    for o, y, th, m in ((B1, P1, 1.2, 'wood'), (B2, P2, 1.2, 'wood'), (B3, P3, .42, 'deck')):
        deck_plate(B, both(o), y, .1, m); shield(B, o+[(-x, z) for x, z in o[::-1]], y-.3, y+th, every=1.0)
    full3 = B3+[(-x, z) for x, z in B3[::-1]]; lines_on(B, [(x*.985, 12+(z-12)*.985) for x, z in full3], P3, h=1.1, every=1.1); rails(B, [(-2.3, 8.8), (2.3, 8.8)], P3, closed=False, every=1.0); rails(B, [(-2.3, 9.1), (2.3, 9.1)], P2, closed=False, every=1.0); rails(B, [(-2.3, 8.85), (2.3, 8.85)], P1, closed=False, every=1.0)
    struts(B, B1[4:], P1, 3.9, 1.1); struts(B, B2[2:-1:2]+[B2[-1]], P2, 2.4, 1.15); struts(B, B3[2:], P3, 2.0, .8)
    # the fan of tubes under her compass platform's front, down to the wide bridge's middle; the same under the wide one, to the house
    for x0, x1 in ((2.6, .9), (1.3, .45), (0, 0)):
        for q in (1, -1) if x0 else (1,): B.tube([(q*x0, P2-.12, 18.2), (q*x1, P1+.05, 16.0)], .055, 8, 'grey'); B.tube([(q*x0*.9, P1-.12, 18.6), (q*x1, S2+.6, 17.9)], .065, 8, 'grey')
    # her plotting office on the wide bridge, her chart house and shelter on the compass platform
    o = [(3.05, 9.7), (3.45, 10.1), (3.45, 13.3), (1.75, 15.9), (1.1, 16.15)]; c = both(o); B.prism(c, P1-.01, P2-.09, 'grey', bottom=False, top=False); footband(B, c, P1); fit(B, o, P1, P2-.1, [(1, .5, 'd'), (1, .16, 's'), (1, .84, 's')]); B.door(0, P1+.05, 9.68, 'z-', .68, 1.58)
    for t in (.2, .5, .8): x, z, W = wallspot(o[2], o[3], t); [window(B, x, P1+1.62, z, W, .78, s=s) for s in (1, -1)]
    for e in (-.62, 0, .62): window(B, e, P1+1.62, 16.15, 0, .52)
    o = [(2.65, 9.7), (3.0, 10.1), (3.0, 13.0), (2.1, 14.75), (1.9, 14.95)]; c = both(o); B.prism(c, P2-.01, P3-.09, 'grey', bottom=False, top=False); footband(B, c, P2); fit(B, o, P2, P3-.6, [(1, .5, 'd'), (1, .16, 's'), (1, .84, 's')]); B.door(0, P2+.05, 9.68, 'z-', .68, 1.58)
    for t in (.28, .72): x, z, W = wallspot(o[2], o[3], t); [window(B, x, P2+1.75, z, W, .7, s=s) for s in (1, -1)]
    for e in (-1.2, -.4, .4, 1.2): window(B, e, P2+1.75, 14.96, 0, .66)
    f = B2[-4:]; windscreen(B, f+[(-x, z) for x, z in f[::-1]], P2+1.2, h=.42)
    # the canvas laced over her front to keep the spray off, its rails
    front = [(3.7, 16.6), (2.72, 18.43), (2.28, 18.68)]; full = front+[(-x, z) for x, z in front[::-1]]; ring_ = lambda y, e: [(x*(1+e), y, z+e*2) for x, z in full]; B.loft([ring_(P2-.02, .006), ring_(P2+.4, .014), ring_(P2+.8, .009), ring_(P2+1.16, .012)], 'canvas', caps=False); [B.tube(ring_(v, .02), .022, 5, 'rail') for v in (P2+.03, P2+1.14)]
    # the sighting boxes that stand out of her sides there, each under a sloped hood
    for s in (1, -1):
        x, z = 4.32, 15.2; B.push(T(s*x, P2, z) @ RY(s*.14)); B.box(1.15, 1.2, 1.5, 0, .72, 0, .04, 'grey')
        V = [(e*.6, y, q) for e in (1, -1) for y, q in ((1.3, .78), (2.05, .42), (2.05, -.75), (1.3, -.75))]; B.add(V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)], 'grey'); [B.tube([V[i], V[i+4]], .025, 5, 'grey') for i in range(4)]; B.push(T(0, 1.68, .62) @ RX(-.45)); B.box(.98, .5, .04, 0, 0, 0, .02, 'grey'); B.cube(.86, .38, .03, 0, 0, .02, 'glass'); B.pop()
        [B.cube(.03, .3, .5, e*.61, 1.7, -.15, 'glass') for e in (1, -1)]; [B.tube([(e*.4, .15, .55), (e*.25, -.9, -.4)], .05, 8, 'grey') for e in (1, -1)]; B.pop()
    for s in (1, -1):
        signal12(B, s*5.4, P1, 11.3, s*1.2, 1.25); target_post(B, s*4.6, P1, 14.2, s*1.0); target_post(B, s*2.0, P1, 17.8, s*.35); lookout(B, s*5.2, P1, 12.9, s*1.2); lookout(B, s*3.4, P1, 16.0, s*.7); ready_box(B, s*3.4, P1, 9.3, .8, .8, .42, 0); voicepipes(B, s*1.2, P1, 18.3, s*.3, 3)
        target_post(B, s*3.7, P2, 13.0, s*1.4); lookout(B, s*2.9, P2, 16.9, s*.7); lookout(B, s*3.75, P2, 11.6, s*1.7); signal12(B, s*3.8, P2, 10.2, s*1.4, 1.25); voicepipes(B, s*1.3, P2, 17.9, s*.2, 3); stand_box(B, s*1.0, P2, 16.0, 0, 0)
        # the nine-foot rangefinders on the roof, their stands; her flag signallers' arms abaft them
        x, z = s*2.95, 13.2; B.lathe([(.5, 0), (.5, .08), (.26, .2), (.2, 1.0), (.34, 1.1), (0, 1.1)], x, P3, z, 'y', 20, 'grey'); B.push(T(x, P3+1.32, z) @ RY(s*1.0)); B.lathe([(.14, -1.4), (.19, -1.38), (.19, -1.0), (.13, -.94), (.13, .94), (.19, 1.0), (.19, 1.38), (.14, 1.4), (0, 1.4)], ax='x', seg=18, mat='grey'); B.box(.42, .4, .42, 0, 0, 0, .05, 'grey'); [B.cyl(.08, .04, e*1.2, 0, .2, 'z', 14, .006, 'glass') for e in (1, -1)]; B.pop()
        semaphore(B, s*3.7, P3, 10.6, s*1.0); lookout(B, s*3.7, P3, 12.0, s*1.6)
        B.stairs((s*3.95, P1, 13.6), (s*3.6, P2, 11.0), .5) if False else None; B.rungs(s*1.7, S2+.2, P1+1.0, 9.42, 'z-', .42, .32, .1); B.rungs(s*1.7, P1+.2, P2+1.0, 9.62, 'z-', .42, .32, .1); B.rungs(s*1.5, P2+.2, P3+1.0, 9.62, 'z-', .42, .32, .1)
        for y0, y1, w, z in ((S2, P1, 5.9, 10.4), (S2, P1, 5.6, 12.9), (P1, P2, 4.1, 9.6), (P1, P2, 4.1, 13.6), (P2, P3, 4.05, 9.4), (P2, P3, 4.0, 13.5)): B.tube([(s*w, y0, z), (s*w, y1-.1, z)], .06, 8, 'grey')
    binnacle(B, 0, P2, 16.9); duckboard(B, 0, P2+.02, 16.6, 2.2, 1.6); B.box(1.1, .95, .5, 0, P2+.48, 15.5, .04, 'grey'); binnacle(B, 0, P3, 11.6); target_post(B, 0, P3, 13.6, 0)
    # her searchlights: a pair on plated towers either side of her funnel, a pair on posts abaft it with a bridge between
    for s in (1, -1):
        o = [(s*3.55, 6.1), (s*5.45, 6.1), (s*5.45, 7.95), (s*3.55, 7.95)]; o = o if s > 0 else o[::-1]; B.prism(o, SD, LP-.1, 'grey', bottom=False, top=False); footband(B, o, SD); d = [(s*3.35, 5.6), (s*5.1, 5.45), (s*5.85, 6.1), (s*5.85, 7.95), (s*5.3, 8.5), (s*3.35, 8.5)]; d = d if s > 0 else d[::-1]; deck_plate(B, d, LP, .1, 'deck'); shield(B, d, LP-.14, LP+1.02, closed=True, every=.95)
        for v in (Y(20.6), Y(23.2)): B.push(T(s*5.47, v, 7.0) @ RY(s*pi/2)); B.lathe([(.2, 0), (.2, .04), (.15, .05), (0, .03)], ax='z', seg=18, mat='grey'); B.lathe([(.14, .045), (0, .045)], ax='z', seg=16, mat='glass'); B.pop()
        B.push(T(s*4.5, 0, 6.08) @ RY(pi)); B.rungs(0, SD+.3, LP+.9, 0, 'z+', .42, .32, .12); B.pop(); [B.tube([(s*a, v, b) for a, b in ((3.55, 6.08), (5.47, 6.08), (5.47, 7.97), (3.55, 7.97))], .03, 5, 'grey') for v in (S2, Y(24.6))]
        x, z, y = s*3.1, -.9, LP; B.lathe([(.8, SD), (.8, SD+.1), (.62, SD+.2), (.62, y-.7), (1.45, y-.12), (1.5, y-.08), (1.5, y), (0, y)], x, 0, z, 'y', 36, 'grey'); shield(B, ring_of(x, z, 1.47, 0, 2*pi, 24), y-.1, y+1.0, closed=True, every=.9); B.push(T(x, 0, z)); B.rungs(0, SD+.3, y+.9, -.62, 'z-', .4, .32, .12); B.pop()
    deck_plate(B, [(-1.75, -1.3), (1.75, -1.3), (1.75, -.5), (-1.75, -.5)], LP-.02, .08); [rails(B, [(-1.6, z), (1.6, z)], LP, closed=False, every=.9) for z in (-1.25, -.55)]; [B.beam((-2.5, LP-.2, z), (2.5, LP-.2, z), .1, .2, 'grey') for z in (-1.2, -.6)]


# ---- the aerials of her radar -------------------------------------------------------------------------------------------------------------------
def fish(p, x, y, z, yaw=0.0, n=5, w=.36, k=1.0):
    """The fishbone aerials laid along a director's line of sight (Types 282 and 285)."""
    with p.at(T(x, y, z) @ RY(yaw)):
        qs = [(i-(n-1)/2)*w for i in range(n)]
        for q in qs: p.rod((q, 0, -.5*k), (q, 0, 1.5*k), .02, 5, 'dark'); [p.rod((q, -.17*b, e*k), (q, .17*b, e*k), .012, 4, 'dark') for e, b in ((1.45, .8), (1.15, .85), (.85, .9), (.55, .95), (.25, 1.0), (-.05, 1.05), (-.35, 1.2))]
        [p.rod((qs[0]-.08, 0, e*k), (qs[-1]+.08, 0, e*k), .024, 5, 'grey') for e in (-.2, .7)]; [p.rod((q, -.55, e*.55*k), (q, 0, e*k), .024, 5, 'grey') for q in (qs[0]*.75, qs[-1]*.75) for e in (-.2, .7)]


def warn(p, y, z):
    """The rods of her air-warning set (Type 279) at a masthead: two dipoles one over the other, a reflector behind each."""
    for v in (-.95, .95):
        p.rod((0, y+v, z-.75), (0, y+v, z+.75), .035, 6, 'grey'); p.tube([(-1.55, y+v, z+.75), (1.55, y+v, z+.75)], .035, 6, 'dark'); p.tube([(-1.75, y+v, z-.75), (1.75, y+v, z-.75)], .035, 6, 'dark'); [p.rod((q*.9, y+v, z+.75), (0, y+v*.55, z), .014, 4, 'rail') for q in (1, -1)]
    p.rod((0, y-1.2, z), (0, y+1.15, z), .06, 9, 'grey'); p.lathe([(.16, -1.35), (.16, -1.05), (.09, -.95)], 0, y, z, 'y', 14, 'grey')


def lantern_(p, y, z, r=1.12):
    """Her surface set's lantern (Type 273): the office's drum, the perspex house over it, its ribs and its crown."""
    p.lathe([(r*.98, 0), (r, .04), (r, 1.55), (r+.08, 1.6), (r+.08, 1.7), (r-.04, 1.72), (0, 1.72)], 0, y, z, 'y', 40, 'grey'); [p.ring(r+.01, .022, 0, y+v, z, 'y', 40, 5, 'grey') for v in (.5, 1.05)]
    p.lathe([(r-.08, 1.7), (r-.08, 3.35), (r-.2, 3.62), (r*.55, 3.86), (0, 3.95)], 0, y, z, 'y', 40, 'canvas'); [p.beam(((r-.07)*math.cos(a), y+1.7, z+(r-.07)*math.sin(a)), ((r-.07)*math.cos(a), y+3.36, z+(r-.07)*math.sin(a)), .06, .06, 'grey') for a in [2*pi*i/10 for i in range(10)]]; [p.ring(r-.06, .03, 0, y+v, z, 'y', 40, 5, 'grey') for v in (2.5, 3.36)]
    p.lathe([(.12, 3.93), (.12, 4.1), (.18, 4.14), (0, 4.22)], 0, y, z, 'y', 16, 'grey')
    p.push(T(0, 0, z)); p.door(0, y+.06, -r-.0, 'z-', .56, 1.36); p.pop(); [(p.push(T(0, 0, z) @ RY(a)), p.port(0, y+1.08, r, 'z+', .12), p.pop()) for a in (.7, -.7, 1.9, -1.9)]


# ---- her foremast ------------------------------------------------------------------------------------------------------------------------------------------
def leg(q, h): t = (h-19.05)/(39.8-19.05); return (q*lerp(5.35, .55, t), Y(h), lerp(8.5, 13.2, t))


def star5(M_, zc, y, o, d0, rail=True):
    """A pointed platform on deep plate webs, holes cut in them."""
    c = both(o); deck_plate(M_, c, y, .09, 'deck')
    if rail: lines_on(M_, c+[c[0]], y, h=.98, every=1.1)
    for x, zz in c+[(0, o[0][1]), (0, o[-1][1])]:
        r = math.hypot(x, zz-zc)-.05; M_.push(T(0, y-.09, zc) @ RY(math.atan2(x, zz-zc))); M_.beam((0, -.04, .35), (0, -.04, r), .16, .07, 'grey'); d = min(d0, r*.5); M_.side([(.35, 0), (r, 0), (r, -.12), (.45, -d)], .05, 0, mat='grey')
        for t in (.28, .5): zz_ = lerp(.45, r, t); [M_.lathe([(d*(1-t)*.3, 0), (0, 0)], e*.028, -d*(1-t)*.48, zz_, 'x' if e > 0 else '-x', 14, 'dark') for e in (1, -1)]
        M_.pop()


UTO = [(1.55, 12.0), (2.2, 12.5), (2.35, 13.4), (2.35, 15.4), (1.75, 16.85), (.0, 17.4)]


def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, S2-.05, FM), (0, UT+.2, FM)], .62, 32, 'grey'); M_.lathe([(1.0, 0), (1.0, .12), (.72, .24), (0, .24)], 0, S2, FM, 'y', 30, 'grey')
    for q in (1, -1): M_.tube([leg(q, 19.0), leg(q, 38.0)], .36, 24, 'grey'); a = leg(q, 19.1); M_.lathe([(.64, 0), (.64, .1), (.44, .2), (0, .2)], a[0], SD, a[2], 'y', 22, 'grey'); [M_.tube([(leg(q, h)[0], leg(q, h)[1], leg(q, h)[2]-.36), (leg(q, h)[0], leg(q, h)[1], leg(q, h)[2]-.5), (leg(q, h)[0]+.4*q, leg(q, h)[1], leg(q, h)[2]-.5), (leg(q, h)[0]+.4*q, leg(q, h)[1], leg(q, h)[2]-.2)], .016, 4, 'rail') for h in [31.6+.34*k for k in range(12)]] if q > 0 else None
    ladder(M_, lambda v: (0, FM), P3+.4, LT-.3, .62, 1); [M_.tube([(leg(1, h)[0], Y(h), leg(1, h)[2]), (0, Y(h), FM), (leg(-1, h)[0], Y(h), leg(-1, h)[2])], .07, 8, 'grey') for h in (33.4,)]
    # the lamps on her legs, each on its bracket
    for q in (1, -1): x, y, z = leg(q, 33.3); x += q*.95; M_.lathe([(.5, 0), (.52, .05), (.52, .1), (0, .1)], x, y, z, 'y', 24, 'grey'); M_.side([(0, 0), (0, 0), (0, 0)], .01, 0, mat='grey') if False else None; [M_.tube([(x+q*.3, y, z+e), (x-q*.75, y-.75, z+e*.4)], .03, 6, 'grey') for e in (.3, -.3)]; M_.beam((x-q*.9, y+.03, z), (x, y+.03, z), .3, .07, 'grey'); signal12(M_, x, y+.1, z, q*1.2, 1.0)
    # her lower top: the box at the head of her tripod, the pom-poms' two directors in it, their radar on them
    o = [(1.3, 11.5), (2.6, 11.7), (3.0, 12.2), (3.0, 14.4), (2.2, 15.9), (1.5, 16.2)]; c = both(o); deck_plate(M_, c, LT, .09, 'deck'); shield(M_, c, LT-.5, LT+1.15, closed=True, every=1.0)
    M_.loft([[(x*.98, LT-.5, FM+(z-FM)*.98) for x, z in c], [(x*.6, LT-1.5, FM+(z-FM)*.56) for x, z in c], [(x*.32, LT-2.3, FM+(z-FM)*.34) for x, z in c]], 'grey', caps=False); [M_.tube([(x*a, LT+v, FM+(z-FM)*b) for x, z in c], .035, 5, 'grey', closed=True) for a, b, v in ((.985, .985, -.5), (.605, .565, -1.5), (.33, .35, -2.3))]
    for x, z in c: M_.tube([(x*.985, LT-.5, FM+(z-FM)*.985), (x*.605, LT-1.5, FM+(z-FM)*.565), (x*.33, LT-2.3, FM+(z-FM)*.35)], .04, 6, 'grey')
    for q in (1, -1): pomdir(M_, q*2.0, LT, 13.3, q*1.1); fish(M_, q*2.0, LT+2.28, 13.3, q*1.1, 2, .62, .75); lookout(M_, q*1.5, LT, 15.4, q*.4)
    # the drum over it, her old control top, looking out all round; the posts it stands on
    z = 14.35; M_.lathe([(.7, DT-.1), (1.75, DT-.02), (2.18, DT+.18), (2.22, DT+.24), (2.22, DT+.95), (2.27, DT+.98), (2.27, DT+1.06), (2.2, DT+1.08)], 0, 0, z, 'y', 60, 'grey'); M_.lathe([(2.14, DT+1.06), (2.14, DT+1.62)], 0, 0, z, 'y', 60, 'glass'); M_.lathe([(2.11, DT+1.62), (2.11, DT+1.06)], 0, 0, z, 'y', 60, 'dark'); M_.lathe([(2.1, DT+1.6), (2.3, DT+1.6), (2.34, DT+1.66), (2.2, DT+1.78), (1.3, DT+1.95), (0, DT+2.0)], 0, 0, z, 'y', 60, 'grey')
    [M_.beam((2.17*math.cos(t), DT+1.04, z+2.17*math.sin(t)), (2.17*math.cos(t), DT+1.64, z+2.17*math.sin(t)), .09, .09, 'grey') for t in [2*pi*(i+.5)/20 for i in range(20)]]; [M_.tube([(q*1.45, LT, zz), (q*1.45, DT+.0, zz)], .07, 8, 'grey') for q in (1, -1) for zz in (12.6, 15.7)]
    # the stage about it: galleries bowed out either side, the webs that carry them run on to a point as her signal yard's arms
    g = [(1.2, 10.9), (2.3, 10.9)]+arc_(2.3, 12.5, 1.6, -1.25, 1.0, 9)+[(2.3, 14.6)]; star5(M_, FM-.6, SG, g, 1.1, rail=False); sh = [p for p in g[1:-1]]
    for q in (1, -1): pts = [(q*x, zz) for x, zz in sh]; shield(M_, pts if q > 0 else pts[::-1], SG-.05, SG+1.05, every=.9); lookout(M_, q*3.1, SG, 12.4, q*1.6)
    rails(M_, [(-2.3, 10.95), (2.3, 10.95)], SG, closed=False, every=1.0)
    for q in (1, -1):
        M_.push(T(0, SG-.1, 12.9) @ RY(q*pi/2)); M_.side([(1.2, 0), (5.2, 0), (5.2, -.12), (1.2, -.95)], .06, 0, mat='grey'); M_.beam((0, .02, 1.2), (0, .02, 5.2), .34, .06, 'grey'); [M_.lathe([(.26*(1-t*.6), 0), (0, 0)], e*.034, -.38*(1-t*.62), 1.9+2.4*t, 'x' if e > 0 else '-x', 14, 'dark') for e in (1, -1) for t in (0, .33, .66)]; M_.pop()
        M_.tube([(q*2.2, SG-.35, 12.7), (q*8.2, SG-.75, 12.4)], .075, 9, 'grey'); [M_.rod((q*w, SG-.35-.4*(w-2.2)/6, 12.7-.05*(w-2.2)), (q*w, SG-.75-.4*(w-2.2)/6, 12.7), .012, 4, 'rail') for w in (5.6, 6.6, 7.6)]; M_.rod((q*5.1, SG-.12, 12.9), (q*7.9, SG-.72, 12.42), .03, 6, 'grey')
        M_.tube([(q*1.9, LT-.2, 12.5), (q*5.4, LT-.05, 12.3)], .055, 8, 'grey'); M_.rod((q*2.6, LT-.9, 12.6), (q*4.6, LT-.09, 12.35), .028, 6, 'grey')
    # her upper top: its underside swept in, a wall, windows right round under a brow, its flat roof
    c = both(UTO); rr = lambda y, e: [(x*(1+e), y, 14.3+(z_-14.3)*(1+e)) for x, z_ in c]; M_.loft([rr(DT+1.9, -.52), rr(UT-.25, -.2), rr(UT+.12, .0), rr(UT+.2, .012), rr(UT+.85, .012), rr(UT+.88, .03), rr(UT+.95, .03), rr(UT+.96, -.02)], 'grey', caps=False); M_.loft([rr(UT+.94, -.02), rr(UT+1.58, -.02)], 'glass', caps=False); M_.loft([rr(UT+1.58, -.035), rr(UT+.94, -.035)], 'dark', caps=False)
    M_.loft([rr(UT+1.55, -.03), rr(UT+1.56, .07), rr(UT+1.66, .085), rr(UT+1.8, .02), rr(HD-.02, .0), rr(HD, -.02)], 'grey'); [M_.tube(rr(v, e), .03, 5, 'grey', closed=True) for v, e in ((UT+.12, .004), (UT-.25, -.195))]
    n = len(c)
    for i in range(n):
        a, b = c[i], c[(i+1) % n]; L_ = math.dist(a, b); m = max(1, round(L_/.62))
        for j in range(m): x, z_ = lerp(a[0], b[0], j/m), lerp(a[1], b[1], j/m); x, z_ = x*.985, 14.3+(z_-14.3)*.985; M_.beam((x, UT+.92, z_), (x, UT+1.6, z_), .07, .07, 'grey')
        M_.tube([(a[0], UT+.12, a[1]), (14.3*0+a[0]*.8, UT-.25, 14.3+(a[1]-14.3)*.8), (a[0]*.48, DT+1.9, 14.3+(a[1]-14.3)*.48)], .035, 6, 'grey')
    for q in (1, -1): M_.tube([(q*2.2, UT+1.72, 13.4), (q*3.05, UT+1.72, 13.4)], .06, 8, 'grey'); M_.lathe([(0, -.16), (.12, -.1), (.16, 0), (.12, .1), (0, .16)], q*3.1, UT+1.72, 13.4, 'x', 14, 'grey'); target_post(M_, q*1.55, HD, 16.0, q*.4)
    lines_on(M_, [(x*.96, 14.3+(z_-14.3)*.96) for x, z_ in c+[c[0]]], HD, h=.95, every=1.0); M_.rungs(.0, SG+.2, HD+.9, 11.98, 'z-', .42, .32, .12)
    hacs(M_, 0, HD+.02, 14.2, 0, 1.42); fish(M_, 0, HD+2.75, 14.2); [M_.tube([(q*.95, HD+1.6, 13.4), (q*.6, HD+2.7, 14.0)], .03, 6, 'grey') for q in (1, -1)]
    # the pole abaft them: her air-warning set's aerial at its head, a lamp under it, a short yard
    z = 11.35; r_ = table([(LT+.5, .17), (Y(46), .12), (Y(52), .06)]); pole(M_, (0, LT+.5, z), (0, Y(51.6), z), r_); [M_.box(.5, .3, 2.6, 0, v, (z+FM-.3)/2, .05, 'grey') for v in (LT+.75, DT+.6)]; [M_.box(.4, .24, .9, 0, v, 11.7, .04, 'grey') for v in (UT+.4, HD-.2)]
    yard_on(M_, Y(45.2), z-.25, 3.2, .06); M_.lathe([(.12, 0), (.32, .1), (.32, .2), (.24, .24), (.24, .62), (.34, .66), (.12, .8), (0, .82)], 0, Y(46.4), z-.0, 'y', 20, 'dark'); warn(M_, Y(50.4), z); M_.lathe([(.08, 0), (.12, .08), (0, .18)], 0, Y(51.6), z, 'y', 12, 'dark')


# ---- her one funnel -------------------------------------------------------------------------------------------------------------------------------------------
def funnels(out):
    """The casing, and over its mouth the hood that threw her smoke clear of her tops: plated up from its rim, rounded over ahead, open abaft."""
    B = P('Funnel'); out.append(B); B.crease = 32; hw, hl, z, h0, top = 2.5, 3.62, F1, SD, Y(31.1); n = 72; O = oval(hw, hl, n, .22); C = lambda e, h: [(x*(1+e/hw), h, z+q*(1+e/hl)) for x, q in O]
    B.loft([C(.55, h0-.1), C(.55, h0+.5), C(.5, h0+.62), C(.02, h0+.95)], 'grey', caps=False); B.tube(C(.55, h0+.5), .045, 6, 'grey', closed=True)
    B.loft([C(0, h0), C(0, top-1.0), C(.05, top-.96), C(.05, top-.8), C(0, top-.75), C(0, top-.35), C(.16, top-.12), C(.18, top-.04), C(.18, top+.04), C(.05, top+.1), C(-.08, top+.1), C(-.12, top-2.6)], 'grey', caps=False); c = C(-.11, top-2.5); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black')
    for i in range(0, n, 6): a, b = C(.004, h0+.9)[i], C(.004, top-1.0)[i]; B.beam(a, b, .08, .03, 'grey')
    for h in [lerp(h0+2.6, top-2.6, i/3) for i in range(4)]: B.tube(C(.012, h), 1, mat='grey', closed=True, sq=(.12, .05))
    B.tube(C(.16, top-1.8), .02, 5, 'rail', closed=True); [B.rod(C(0, top-1.8)[i], C(.16, top-1.8)[i], .015, 4, 'rail') for i in range(0, n, 6)]
    # the hood: its height over the rim at each place along it
    H_ = lambda q: .16+2.45*math.sin(min(1, max(0, (q/hl+1)/1.42))*pi/2)**.85; W = lambda e, k: [(x*(1+e/hw), top+.08+H_(q)*k, z+q*(1+e/hl)) for x, q in O]
    B.loft([W(-.02, 0), W(-.03, .33), W(-.05, .66), W(-.08, 1)], 'dark', caps=False); B.loft([W(-.13, 1), W(-.1, .66), W(-.08, .33), W(-.07, 0)], 'black', caps=False); B.tube(W(-.1, 1), .05, 6, 'dark', closed=True); [B.tube(W(-.012-.02*k, k), .022, 5, 'dark', closed=True) for k in (.33, .66)]
    for i in range(0, n, 6): B.tube([W(-.02, 0)[i], W(-.03, .33)[i], W(-.05, .66)[i], W(-.08, 1)[i]], .03, 5, 'dark')
    # its crown ahead, bowed from side to side
    half = sorted([(q, x) for x, q in O if x > 1e-6], key=lambda t: t[0]); wd = table([(-hl, 0)]+half+[(hl, 0)]); qs = [lerp(-.55, hl-.09, (i/22)) for i in range(23)]; m = 12; V = []
    for q in qs:
        w = max(wd(q)*(1-.09/hw), .02); y = top+.08+H_(q)
        for j in range(m+1): t = -1+2*j/m; V.append((w*t, y+.34*(w/hw)*(1-t*t), z+q*.975))
    B.add(V, [(i*(m+1)+j, (i+1)*(m+1)+j, (i+1)*(m+1)+j+1, i*(m+1)+j+1) for i in range(22) for j in range(m)], 'dark'); B.add([(x, y-.05, zz) for x, y, zz in V], [(i*(m+1)+j+1, (i+1)*(m+1)+j+1, (i+1)*(m+1)+j, i*(m+1)+j) for i in range(22) for j in range(m)], 'black'); B.tube(V[:m+1], .05, 6, 'dark'); [B.tube(V[i*(m+1):(i+1)*(m+1)], .022, 5, 'dark') for i in (5, 10, 15)]
    for q in (-2.9, -2.2, -1.4): w = wd(q)*.95; y = top+.06+H_(q); B.tube([(-w, y, z+q), (0, y+.2, z+q), (w, y, z+q)], .035, 5, 'dark')
    B.tube([(0, top+.2+H_(q)+(.0 if q < -.6 else .12), z+q) for q in (-3.4, -2.9, -2.2, -1.4, -.55)], .035, 5, 'dark')
    for e in (1, -1):                                                                                                           # steam pipes before and abaft it
        for x in (-.75, 0, .75): zz = z+e*(hl+.24); hh = top-.6-(.8 if e < 0 else 0); B.tube([(x, h0+.6, zz), (x, hh, zz)], .13, 12, 'grey'); B.lathe([(.13, 0), (.19, .14), (.19, .36), (.13, .38)], x, hh-.05, zz, 'y', 14, 'grey'); [B.cube(.32, .08, .34, x, lerp(h0+1.5, top-2.6, k/2), z+e*(hl+.14), 'grey') for k in range(3)]
    for s in (1, -1): x = s*hw; B.rungs(x, h0+1.1, top-.9, z-1.6, 'x+' if s > 0 else 'x-', .42, .33, .13)
    o = both([(2.5, .9), (3.3, 1.9), (3.3, 7.8), (2.5, 8.75)]); B.prism(o, SD-.02, SD+.5, 'grey', bottom=False); B.tube([(x, SD+.5, zz) for x, zz in o], .04, 5, 'grey', closed=True)
    for s in (1, -1): [B.cube(.05, .3, .26, s*3.31, SD+.24, 2.4+.46*k, 'dark') for k in range(11)]; x = s*1.0; zz = z-hl-.45; B.box(.8, .08, .8, x, Y(27.6), zz, .02, 'grey'); B.lathe([(.09, 0), (.12, .3), (.3, .85), (.32, .9), (.24, .9), (.06, .3)], x, Y(27.64), zz, 'y', 16, 'brass')


# ---- her boats on her shelter deck, abaft and beside her funnel -----------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B)
    def cradle(x, z, l, b, v):
        for e in (-.28, .28): B.box(b*.8, .2, .22, x, SD+.12, z+l*e, .02, 'wood'); [B.beam((x+s*b*.4, SD+.05, z+l*e), (x+s*b*.45, v+.45, z+l*e), .12, .12, 'wood') for s in (1, -1)]
    for s in (1, -1):
        for x, z, l, b, h, kind in ((1.85, -11.2, 14.4, 3.1, 1.6, 'steam'), (5.55, -10.6, 12.2, 2.8, 1.45, 'open' if s > 0 else 'steam')):
            v = SD+.5; launch(B, s*x, v, z, l, b, h, 0, cover=False, cabin=kind == 'steam'); cradle(s*x, z, l, b, v)
            if kind == 'steam': B.lathe([(.19, 0), (.19, 1.5), (.23, 1.54), (.23, 1.62), (.16, 1.62), (.16, 1.2)], s*x, v+h+.3, z+l*.12, 'y', 16, 'brass')
        for x, z, l, b in ((5.0, 1.75, 7.6, 1.9),):
            v = SD+.55; B.whaleboat(s*x, v, z, l, b, 1.15, cover=False, gripes=(-2.6, 2.6)); cradle(s*x, z, l*.9, b*.8, v)
    # her main derrick off the foot of her mainmast, laid forward over the boats
    a, b = Vector((0, Y(22.5), AM+.95)), Vector((0, Y(23.0), -3.6)); u = b-a; [B.tube([a+u*t0, a+u*t1], q, 18, 'grey') for t0, t1, q in ((0, .05, .18), (.05, .95, .26), (.95, 1, .17))]; [B.tube([a+u*(t-.007), a+u*(t+.007)], .31, 18, 'grey') for t in (.06, .36, .66, .94)]; B.box(.5, .7, .6, 0, Y(22.5), AM+.72, .05, 'grey')
    for e, h in ((-.12, 38.2), (.12, 34.4)): B.rod((e, Y(h), AM+.5), (e*.6, b.y+.25, b.z-(0 if h > 36 else 3.2)), .018, 4, 'rail'); B.cyl(.2, .3, 0, Y(h), AM+.62, 'x', 16, .02, 'dark')
    B.lathe([(0, -.3), (.14, -.24), (.18, 0), (.14, .24), (0, .3)], 0, b.y-.6, b.z-.2, 'y', 14, 'dark')
    for s in (1, -1): winch(B, s*2.4, SD, -20.2, 0); B.tube([(s*1.1, SD, -4.6), (0, b.y-.27, -4.6)], .07, 8, 'grey')


# ---- her after house ------------------------------------------------------------------------------------------------------------------------------------------
E = [(2.6, -31.15), (7.75, -22.1)]; HA, HZ = Y(23.0), -28.2


def after(out):
    A = P('After_House'); out.append(A); A.crease = 28; c = both(E); A.prism(c, SD-.02, AD, 'grey', bottom=False, top=False); A.prism(c, AD-.08, AD, 'grey', top=False); A.prism(c, AD, AD+.002, 'deck', bottom=False); A.tube([(x, AD, z) for x, z in c], .05, 6, 'grey', closed=True); lines_on(A, [(x*.98, z*.995-.13) for x, z in c]+[(c[0][0]*.98, c[0][1]*.995-.13)], AD, every=1.4)
    [A.port(w, SD+.6, -22.05, 'z+', .16) for w in (-6.2, -4.6, 4.6, 6.2)]; [A.port(w, SD+.6, -31.2, 'z-', .16) for w in (-1.4, 1.4)]; [A.port(w, on(0, -31.2)+1.55, -31.22, 'z-', .16) for w in (-1.6, 1.6)]; A.door(0, on(0, -31.2)+.08, -31.22, 'z-', .74, 1.62)
    # her after high-angle director, where the torpedo officer's tower had stood: the tower, the walk round its head, its radar
    z = HZ; o = [(1.05, z-1.45), (1.55, z-.95), (1.55, z+1.1), (1.15, z+1.5)]; t = both(o); A.prism(t, AD-.02, HA-.1, 'grey', bottom=False, top=False); footband(A, t, AD); d = ring_of(0, z, 2.25, 0, 2*pi, 28)[:-1]; deck_plate(A, d, HA, .1, 'deck'); lines_on(A, d+[d[0]], HA, h=1.0, every=1.1)
    for a in [2*pi*(i+.5)/10 for i in range(10)]: A.push(T(0, HA-.1, z) @ RY(a)); A.side([(1.0, 0), (2.18, 0), (2.18, -.1), (1.0, -.95)], .05, 0, mat='grey'); A.pop()
    hacs(A, 0, HA+.02, z, pi, 1.42); fish(A, 0, HA+2.75, z, pi); [A.tube([(q*.95, HA+1.6, z+.8), (q*.6, HA+2.7, z+.2)], .03, 6, 'grey') for q in (1, -1)]; A.door(0, AD+.05, z+1.52, 'z+', .66, 1.5); [A.port(q*1.57, AD+1.5, z+.1, 'x+' if q > 0 else 'x-', .15) for q in (1, -1)]; A.push(T(.0, 0, z-1.47) @ RY(pi)); A.rungs(0, AD+.25, HA+.9, 0, 'z+', .42, .32, .12); A.pop()
    for s in (1, -1):
        oer_tub(A, s, OE[2][0], OE[2][1], AD, 1.22, 1.0); mushroom(A, s*2.9, AD, -30.0, .26, .7) if False else None; skylight(A, s*1.9, AD, -24.6, 1.1, 1.6); hosereel(A, s*3.1, AD, -26.8, s*1.0, .32, .5); A.rungs(s*3.4, SD+.2, AD+.7, -22.05, 'z+', .42, .32, .12); ready_box(A, s*2.9, AD, -23.0, .9, .8, .46, 0)
        x, z_, W = wallspot(E[0], E[1], .45); carley(A, s*(x+.3*math.sin(W)), Y(18.1), z_+.3*math.cos(W), 1.2, 2.4, RY(s*W) @ RX(1.48))


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; z = AM; M_.tube([(0, SD-.05, z), (0, MS+.2, z)], .5, 28, 'grey'); M_.lathe([(.95, 0), (.95, .14), (.64, .3), (0, .3)], 0, SD, z, 'y', 28, 'grey'); ladder(M_, lambda v: (0, z), SD+.5, MS-.2, .5, -1)
    # the stand low on it, her after signal lamps in it
    y = Y(25.6); M_.lathe([(.5, y-1.3), (2.1, y-.14), (2.25, y-.1), (2.25, y), (0, y)], 0, 0, z, 'y', 44, 'grey'); shield(M_, ring_of(0, z, 2.22, 0, 2*pi, 28), y-.12, y+1.05, closed=True, every=.95)
    for q in (1, -1): signal12(M_, q*1.45, y, z+.3, q*1.4, 1.25); lookout(M_, q*1.2, y, z-1.3, q*2.6)
    # the tub under her stage; the stage on its webs, its long yard; the lantern of her surface radar
    y = Y(37.7); M_.lathe([(.5, y-1.0), (1.05, y-.12), (1.12, y-.08), (1.12, y), (0, y)], 0, 0, z, 'y', 32, 'grey'); shield(M_, ring_of(0, z, 1.1, 0, 2*pi, 20), y-.1, y+.95, closed=True, every=.9)
    star5(M_, z, MS, [(1.1, -25.6), (2.4, -24.4), (4.1, -22.3), (4.1, -20.8), (2.0, -18.6), (.9, -17.9)], 2.3); lantern_(M_, MS+.0, -20.55)
    zt = -23.1; q = table([(Y(39.4), .19), (Y(48), .13), (Y(58), .05)]); pole(M_, (0, Y(39.4), zt), (0, Y(58), zt), q); [M_.box(.5, .28, 1.9, 0, v, (z+zt)/2, .04, 'grey') for v in (Y(39.9), MS-.3)]; ladder(M_, lambda v: (0, zt), MS+.4, Y(55), .13, -1)
    yard_on(M_, MS+.22, zt-.3, 8.0, .1); yard_on(M_, Y(51.3), zt, 5.3, .075); warn(M_, Y(55.6), zt); M_.lathe([(.1, 0), (.14, .08), (0, .18)], 0, Y(58), zt, 'y', 12, 'dark'); M_.lathe([(.2, 0), (.42, .12), (.42, .2), (.3, .24), (.3, .7), (.42, .74), (0, .95)], 0, Y(52.6), zt, 'y', 20, 'dark')
    M_.tube([(0, Y(33.4), z-.4), (0, Y(37.4), -27.2)], .065, 8, 'grey'); M_.rod((0, MS, -25.5), (0, Y(37.4), -27.1), .012, 4, 'rail')
    for q in (1, -1): M_.rod((q*3.9, MS-.05, -21.6), (q*8.8, SD+.05, -18.6), .018, 4, 'rail'); M_.rod((q*2.3, MS-.05, -24.4), (q*6.8, AD+.05, -23.4), .018, 4, 'rail')


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = 11.35, -23.1
    for q in (1, -1):
        for a, b in ((3.0, 5.0), (1.5, 2.5)): span((q*a, Y(45.2), f-.25), (q*b, Y(51.3), m), 1.0)
        for t in (.62, .7, .78, .86, .94): w.rod((q*8.2*t, SG-.75, 12.4), (q*(3.0+3.2*t), S2+.9, 10.2), .008, 3, 'rail')
        w.rod((q*.1, Y(49), f), (q*3.6, SG+.1, 12.4), .014, 4, 'rail'); w.rod((q*2.9, LT-.05, 12.2), (q*12.6, SD+.05, 6.9), .018, 4, 'rail')
        for e in (-1, 1): w.rod((q*2.2, Y(30.0), F1+e*2.0), (q*(7.0 if e > 0 else 7.2), SD+.05, F1+e*3.0-(.5 if e > 0 else 0)), .012, 3, 'rail')
        for t in (.3, .5, .7, .9): w.rod((q*8.0*t, MS+.22, m-.3), (q*(2.6+4*t), AD+.9, -23.0), .008, 3, 'rail')
    span((0, Y(48.6), f), (0, fc(0, 91)+6.0, 91.6), 1.6); span((0, Y(54), m), (0, qd(0, -91)+6.6, -92.2), 1.2)
