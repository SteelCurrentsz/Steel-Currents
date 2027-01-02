"""Steel Currents: Naval Battles. (Remodeled) HMS Revenge as she fought in the Second World War: eight 15-inch in four twins, the twelve 6-inch set back in the sides of her forecastle,
eight 4-inch high-angle guns in four twins on her shelter deck, two eight-barrelled pom-poms abreast her funnel and a four-barrelled one on the roofs of B and X, her light guns in their tubs,
her bulges, the enclosed bridge on its swept trunk, her big glazed spotting top, the raked black cap on her funnel.
Drawn off the owner's large pictures (2 Jan 2027) of a sister, the Royal Sovereign, and changed where the Revenge differed. What stands above her forecastle deck is in revenge_up.py.
Metres: z from the middle of her length, `h` heights over her keel. What she shares with the Agincourt (walls with ports in them, tops, anchors) is in agincourt.py."""
from common import *
import sys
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
import revenge_up as up
import agincourt as ag, guns as light, rndd
from warspite import oer_tub
from agincourt import anchor_, holder, cab, tray

K_ = Deck(L, .012); MD, ME = K_.MD, K_.ME
Y = lambda h: h-DR
qd = MD
_F = table([(-40, 5.1), (-36, 6.5), (-33.2, 8.0), (-30.2, 9.5), (-26.6, 11.2), (-20.6, 12.85), (-12, 13.0), (10, 13.0), (15.5, 12.85), (19.5, 10.05), (30, 10.2), (40, 10.25), (46, 10.15), (52, 9.9), (60, 8.95), (69, 7.3), (77, 5.5), (83, 3.98), (87, 2.85), (89, 2.16), (90.4, 1.62), (91.3, 1.07), (91.9, .6), (92.2, .36), (92.4, .17)])
FE = lambda z: _F(z)
_fh = table([(-40, 15.72), (45, 15.72), (75, 16.05), (93, 16.6)])
FH = lambda z: Y(_fh(z))
def fc(x, z): w = max(FE(z), .3); return FH(z)+.012*w*max(0, 1-(x/w)**2)
def on(x, z): return fc(x, z) if z > -40.02 and abs(x) <= FE(z)+.02 else qd(x, z)
bk.on = on
SD, AD, S2, CT, P1, P2, P3 = Y(18.1), Y(20.15), Y(22.3), Y(23.9), Y(25.2), Y(28.0), Y(31.2)      # her shelter deck, the after house's roof, the bridge house's, the conning tower's, her two bridges, their roof
LT, DT, SG, UT, HD, PD, LP, MS = Y(35.7), Y(37.5), Y(38.75), Y(40.0), Y(42.0), Y(21.7), Y(26.6), Y(42.0)      # her lower top, the drum over it, the stage, the upper top's floor and roof; the pom-poms' stands, the lamps', her mainmast's stage
FM, AM, F1 = 14.1, -21.5, 4.85
TY = {k: rn.KINDS[k][0](P('b'), P('g'))[0] for k in ('bl15m', 'bl15mu')}
TT = [('A', 49.5, 18.27, 0), ('B', 34.85, 21.32, 0), ('X', -39.1, 18.96, pi), ('Y', -54.05, 16.52, pi)]
CS = [(11.63, 15.8, .2), (11.63, 8.0, .2), (11.63, .33, .2), (11.63, -7.66, .2), (11.55, -15.92, 2.95), (10.15, -24.2, 2.95)]
KINDS = {**rn.KINDS, 'pom4': rndd.KINDS['pom4'], 'aa1': light.KINDS['aa1']}
H4 = [(10.5, 6.6, .25), (10.9, -10.6, .25)]; PP = (7.35, 1.05); T4 = [(0, -80.9), (2.55, -84.9), (-2.55, -84.9), (0, -88.9)]; AFT = [(8.55, -29.9), (8.0, -40.9)]
OE = [(11.5, 15.0, None, 0), (4.0, 21.9, 12.05, .3), (6.5, 16.9, 12.5, .8), (5.75, 13.35, 18.1, 1.2), (5.4, 9.8, 16.2, pi/2), (9.35, -18.3, 8.5, pi/2), (10.0, -23.4, None, pi/2), (8.5, -25.5, 7.75, 2.0), (8.55, -29.9, None, 2.2), (8.0, -40.9, None, 2.0)]      # her light guns, a side
SEATS = [('bl15m', f'Turret_{n}', 0, Y(h)-TY['bl15m'], z, r) for n, z, h, r in TT]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, z, r) in enumerate(CS): SEATS.append(('bl6c', f'Case_{s}{i+1}', sg*w, qd(w, z)+.02, z, sg*r))
    for i, (w, z, r) in enumerate(H4): SEATS.append(('qf4', f'Four_{s}{i+1}', sg*w, SD+.06, z, sg*r))
    SEATS.append(('pom8', f'Pompom_{s}', sg*PP[0], 12.6, PP[1], sg*.35))
    for i, (w, z, y, r) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1}', sg*w, (y if y else on(w, z)+.05)+.06, z, sg*r))
for q in SEATS[:]:
    if q[1] in ('Turret_B', 'Turret_X'): SEATS.append(('pom4', f'Pom_{q[1][-1]}', 0, q[3]+2.8, q[4]-(1.0 if q[5] == 0 else -1.0), q[5]))
for i, (x, z) in enumerate(T4): SEATS.append(('aa1', f'Oer_T{i+1}', x, qd(x, z)+.37, z, (pi, pi/2, -pi/2, pi)[i]))
for q in SEATS[:]:
    if q[1] in ('Turret_B', 'Turret_X'): d = 1 if q[5] == 0 else -1; SEATS += [('aa1', f'Oer_{q[1][-1]}{e}', sg*d*1.75, q[3]+2.75, q[4]+d*2.3, q[5]) for e, sg in ((1, 1), (2, -1))]
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['bl15m'], 'sec': ['bl6c'], 'names': ['A', 'B', 'X', 'Y'], 'on': {'Pom_B': 'B', 'Pom_X': 'X', 'Oer_B1': 'B', 'Oer_B2': 'B', 'Oer_X1': 'X', 'Oer_X2': 'X'}, 'aa': [
    ('qf4', '4" QF Mk XVI twin', 102, 3.0, 5000, 'dp', (-.175, 1.40), ['Her eight 4-inch high-angle guns, in four twins on her shelter deck, two a side.'], 'dp'),
    ('pom8', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pompom', (-.17, 1.40), ['Her two eight-barrelled pom-poms, on their stands abreast her funnel.']),
    ('pom4', '2-pdr Mk VII quad', 40, .6, 3000, 'pom', (-.17, 1.40), ['And two four-barrelled ones, on the roofs of B and X turrets, which carry them round.']),
    ('aa1', '20 mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her single Oerlikons: on the roofs of B and X, round her bridge, along her sides and in the four tubs right aft.'])]}
FIT = dict(seed=42, dense=1.2, bridges=('Bridge', 'Foremast'), no=[(-6.2, 6.2, 16.8, 20.5, -3, 8.8), (-6, 6, 32.5, 37, -26, -17)])
VIEWS = {'plan': ((-900, 14, 0), (0, 15, 0), 12.4), 'bow': ((78, 32, 154), (0, 8, 24), 32), 'quarter': ((-80, 36, -156), (0, 8, -26), 32), 'port': ((270, 18, 0), (0, 14, 0), 43), 'stbd': ((-270, 18, 0), (0, 14, 0), 43), 'top': ((0, 460, 0), (0, 0, .01), 26),
         'bridge': ((28, 32, 50), (0, 17, 15), 40), 'bridgeb': ((-32, 34, -14), (0, 17, 10), 40), 'nav': ((12, 27, 40), (0, 19, 14), 38), 'mid': ((42, 30, -30), (0, 10, -4), 44), 'after': ((30, 24, -58), (0, 11, -28), 40), 'afterf': ((-32, 26, 0), (0, 11, -26), 40), 'fore': ((26, 20, 96), (0, 6, 66), 44),
         'stern': ((22, 12, -118), (0, 4, -84), 40), 'under': ((34, -10, -108), (0, -4, -74), 34), 'case': ((38, 12, 30), (9, 7, 4), 38), 'caseb': ((34, 13, -48), (8, 7, -20), 38), 'nose': ((20, 9, 114), (0, 3, 82), 40), 'tops': ((22, 40, 42), (0, 30, 13), 30), 'air': ((-52, 46, 100), (0, 14, 6), 34), 'ahead': ((3.5, 11, 78), (0, 24, 14), 30), 'quart43': ((60, 6, -150), (0, 14, 0), 24), 'topsb': ((-24, 33, -14), (0, 29, 13), 30)}
LAMPS = [(3.1, LP, -.9, 1), (4.5, LP, 7.0, 1)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.012, paint=lambda z: 'wood'); H.crease = 40; out.append(H)
    up.SEA = sys.modules[__name__]
    underwater(out); bulge(out); forward(out); battery(out); forecastle(out); quarter(out); barbettes(out)
    up.sides(out, K_.L, Y, ME); up.bays(out, CS); up.shelter(out, H4, [(11.5, 15.0, None, 1.4, 1.35), (9.35, -18.3, 8.5, 1.3, 1.1)]); up.davits(out); up.house(out); up.conning(out); up.bridges(out); up.backstage(out); up.foremast(out); up.funnels(out); up.stands(out, PP); up.boats(out); up.after(out); up.screens(out, AFT); up.mainmast(out); up.stern(out, T4); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl15m': 28, 'bl6c': 30, 'qf4': 30, 'pom8': 30, 'pom4': 30, 'aa1': 35})


# ---- below her waterline ------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); F_ = lambda z: FR(z); k = 1/FT
    K_.screws(K, [(5.2*k, F_(-52), 2.7*k, 6.02*k, F_(-71.8), 3.03*k, ((F_(-71.0), 3.2*k, 5.7*k),), 9.0), (2.1*k, F_(-64), 2.5*k, 2.6*k, F_(-79.3), 2.6*k, ((F_(-78.5), .4*k, 2.5*k),), 8.0)])
    sk = [(-64, .03), (-72.0, .03), (-72.8, .7), (-73.6, 1.4), (-74.2, 1.75)]; up = [(-74.4, 2.4), (-73, 1.2), (-71, .6), (-64, .14)]; o = [(z, Y(h)) for z, h in sk+up]; m = len(sk)
    for q in (1, -1): K.add([(q*(.03 if j < m else .34), y, z) for j, (z, y) in enumerate(o)], [tuple(range(len(o)))[::1 if q < 0 else -1]], 'hull')
    K.tube([(0, Y(h), z) for z, h in sk], .07, 8, 'hull')
    # her one great balanced rudder, hung under her counter
    rudder(K, [(Y(.28), -81.5), (Y(.5), -81.0), (Y(2.9), -80.95), (Y(3.55), -81.9), (Y(4.6), -84.4), (Y(5.3), -87.2)], [(Y(.28), -87.5), (Y(.6), -88.05), (Y(2.8), -88.4), (Y(5.0), -88.7), (Y(5.35), -88.5), (Y(5.5), -87.9)], .78); K.lathe([(.42, Y(4.6)), (.42, Y(6.4))], 0, 0, -85.6, 'y', 22, 'hull')
    bilge_keel(K, L, -38, 38, y=lambda z: Y(1.05)+.0004*abs(z)**2.0, d=.8)


# ---- the side of her forecastle ------------------------------------------------------------------------------------------------------------
face = lambda z, y: lerp(min(FE(z), ME(z)) if z > 46 else FE(z), FE(z), max(0, min(1, (y-K_.L.sheer(z))/(FH(z)-K_.L.sheer(z)))))
yaw_ = lambda z: pi/2-math.atan2(FE(z-.3)-FE(z+.3), .6)


def forward(out):
    F = P('Forecastle_Side'); out.append(F); F.crease = 38
    dz = [92.4, 92.2, 91.9, 91.3, 90.4, 89, 87, 85, 83, 80, 77, 73, 69, 65, 60, 56, 52, 49, 46, 43, 40, 36, 32, 28, 24, 19.5, 18.2, 16.8, 15.5, 13, 10, 5, 0, -6, -12, -16, -20.6, -22, -23.5, -25, -28, -30.2, -33, -36, -40]
    strips(F, [z for z in dz if z >= 90.4][::-1], FE, fc, 'deck'); strips(F, [z for z in dz if z <= 90.4][::-1], FE, fc, 'wood')
    for sg in (1, -1):
        far = [z for z in dz if z >= 19.5]
        for a, b in zip(far, far[1:]):
            n = 1 if a > 86 or a < 24.5 else max(1, int((a-b)/.9)); V = []
            for z in [lerp(b, a, i/n) for i in range(n+1)]:
                y0, y1 = K_.L.sheer(z)-.03, FH(z)
                for y, t in ((y0, 0), (lerp(y0, y1, .5), .5), (y1, 1)): q = z-(1-t)*.1*max(0, (z-86)/6.4); w0 = min(FE(z), ME(min(q, 92.3))) if z > 46 else FE(z); V.append((sg*lerp(w0, FE(z), t), y, q))
            F_ = [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3) for i in range(n) for j in (0, 1)]; F.add(V, F_ if sg > 0 else [f[::-1] for f in F_], 'grey')
        zz = [z for z in dz if z > 46]+[lerp(46, -39.8, i/120) for i in range(121)]; F.tube([(sg*(FE(z)+.012), FH(z)+.01, z) for z in zz], .05, 6, 'grey'); F.tube([(sg*(FE(z)-.3), fc(FE(z)-.3, z)+.045, z) for z in zz[6:]], 1, mat='grey', sq=(.06, .09))
        F.tube([(sg*(ME(z)+.02), K_.L.sheer(z)+.012, z) for z in [lerp(56, -92.2, i/190) for i in range(191)]], .06, 6, 'grey'); F.tube([(sg*(ME(z)+.05), K_.L.sheer(z)-.22, z) for z in [lerp(54, -36, i/90) for i in range(91)]], 1, mat='grey', sq=(.09, .07))
        for z in (88.9, 83.2, 78.4, 72.9, 65.2, 62.8, 60.2, 57.8, 54.4, 51.6, 48.6, 43.6, 39.8, 36, 31.4, 27.6, 23.6): F.port(sg*face(z, FH(z)-1.15), FH(z)-1.15, z, sg*yaw_(z), .17)
        for z in (86.2, 81.1, 76.0, 73.4, 71.0, 61.2, 60.0, 57.6): v = K_.L.sheer(z)-.85; F.port(sg*(K_.L.half(z, v)+.005), v, z, sg*yaw_(z), .15)
        for z in (34, 21.6): F.push(T(sg*FE(z), 0, z) @ RY(sg*yaw_(z))); F.door(0, qd(FE(z), z)+.05, .0, 'z+', .74, 1.62); F.pop()
        for z in (25.6, 38): F.push(T(sg*FE(z), 0, z) @ RY(sg*yaw_(z))); F.rungs(0, qd(10, z)+.3, FH(z), .0, 'z+', .42, .3, .1); F.pop()
        for z0, z1 in ((60, 50.5), (45.4, 40.6)): zz = [lerp(z0, z1, i/12) for i in range(13)]; F.tube([(sg*(face(z, Y(14.3))+.1), Y(14.3), z) for z in zz], .025, 5, 'rail'); [F.rod((sg*face(z, Y(14.3)), Y(14.3), z), (sg*(face(z, Y(14.3))+.1), Y(14.3), z), .018, 4, 'rail') for z in zz[::3]]
    up.body(F, [[(rx*math.cos(t), v, zc+rz*math.sin(t)) for t in [2*pi*i/16 for i in range(16)]] for v, rx, rz, zc in ((3.7, .15, .08, 92.3), (4.3, .2, .1, 92.24), (4.95, .23, .1, 92.21), (6.2, .2, .1, 92.28), (FH(92.3)+.02, .19, .1, 92.34))])
    # the deck over her battery, seen from below: plated, on frames
    o = [(FE(z), z) for z in (-39.9, -35, -30.2, -25, -20.6, -12, 0, 10, 15.5, 19.6)]; deck_plate(F, both(o), Y(15.72)-.03, .16, 'grey')


# ---- her battery: her side set back in steps, a 6-inch in the angle of each, her deck carried out over them ---------------------------------------------
BW = [(10.05, 19.6), (10.25, 17.4), (10.25, 14.45), (12.5, 14.45), (11.72, 10.9), (10.9, 9.95), (10.3, 9.55), (10.25, 6.65), (12.5, 6.65), (11.72, 3.1), (10.9, 2.15), (10.3, 1.75), (10.25, -1.02), (12.5, -1.02), (11.72, -4.57), (10.9, -5.52), (10.3, -5.92), (10.25, -9.01), (12.5, -9.01), (12.95, -10.0), (12.95, -12.2), (12.2, -14.55), (10.5, -14.55), (10.5, -17.3), (10.6, -19.4), (11.5, -22.85), (8.75, -22.85), (8.75, -26.2), (8.9, -31.0), (7.4, -34.2), (5.9, -37.9), (4.4, -38.8)]


def battery(out):
    B = P('Battery'); out.append(B); lo, hi = (lambda x, z: qd(x, z)-.06), (lambda x, z: Y(15.72)-.1)
    for sg in (1, -1):
        for a, b in zip(BW, BW[1:]): p = [(sg*a[0], a[1]), (sg*b[0], b[1])]; B.wall(p[::-1] if sg > 0 else p, lo, hi, .07); B.beam((p[1][0], lo(*b), b[1]), (p[1][0], hi(*b), b[1]), .1, .1, 'grey')
        footband(B, [(sg*x, z) for x, z in BW], qd) if False else None
        for i, (w, z, r) in enumerate(CS):
            B.lathe([(1.5, -.03), (1.5, .03), (0, .035)], sg*w, qd(w, z), z, 'y', 44, 'grey'); B.lathe([(1.45, -.12), (1.45, .0)], sg*w, Y(15.72)-.18, z, 'y', 40, 'grey')
            B.ring(1.42, .05, sg*w, Y(15.72)-.22, z, 'y', 40, 5, 'grey')
            zi = z-1.0 if i < 4 else z+1.0; ready_box(B, sg*((10.3 if i < 4 else 10.5 if i == 4 else 7.95)+.35), qd(10.5, zi), z+(1.9 if i < 4 else -1.9), 1.1, .85, .46, sg*pi/2)
        fit(B, [BW[k] for k in (15, 16, 17, 18)], qd, Y(15.5), [(0, .5, 's'), (1, .18, 's'), (1, .5, 'g'), (1, .82, 's'), (2, .3, 'd'), (2, .7, 's')], sg=(sg,)) if False else None
        for z, v in ((-13.0, 14.9), (-14.1, 14.9)): scuttle_lid(B, sg*12.98, Y(v), z, sg*pi/2, .17)
        B.push(T(sg*12.98, 0, -13.5) @ RY(sg*pi/2)); B.box(.0, .0, .0, 0, 0, 0, 0, 'grey') if False else None; B.pop()
        for (a, b), ts in (((BW[3], BW[4]), (.3, .7)), ((BW[8], BW[9]), (.3, .7)), ((BW[13], BW[14]), (.3, .7)), ((BW[24], BW[25]), (.4, .8)), ((BW[27], BW[28]), (.4, .8))):
            for t in ts: x, z, W = wallspot(b, a, t); W = W if math.sin(W) > 0 else W+pi; scuttle_lid(B, sg*(x+.04*math.sin(W)), Y(14.95), z+.04*math.cos(W), sg*W, .16)
        for a, b, t in ((BW[27], BW[28], .15), (BW[28], BW[29], .5), (BW[24], BW[25], .2)): x, z, W = wallspot(b, a, t); W = W if math.sin(W) > 0 else W+pi; B.push(T(sg*(x+.04*math.sin(W)), 0, z+.04*math.cos(W)) @ RY(sg*W)); B.door(0, qd(x, z)+.05, 0, 'z+', .74, 1.62); B.pop()
        # frames under her deck's edge, from the wall out
        for z in (17.4, 12.4, 4.2, -4.4, -22.4): w1 = FE(z)-.1; w0 = min(10.6, w1-.4); B.push(T(sg*w0, Y(15.72)-.19, z) @ RY(sg*pi/2)); B.side([(0, 0), (w1-w0, 0), (w1-w0, -.1), (0, -.75)], .06, 0, mat='grey'); B.pop()
        zz = [lerp(18.8, -24, i/60) for i in range(61)]; B.tube([(sg*(FE(z)-.02), Y(15.72)-.14, z) for z in zz], 1, mat='grey', sq=(.1, .3))
        # what runs along her side there: rails between the guns where her deck is open to the sea
        for z0, z1 in ((12.6, 9.0), (4.4, .8), (-3.8, -7.4)): rails(B, [(sg*(ME(z)-.12), z) for z in (z0, (z0+z1)/2, z1)], lambda x, z: qd(x, z)-.01, closed=False, every=1.2)


# ---- her forecastle deck ----------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); y = lambda w, z: fc(w, z)
    for sg in (1, -1):
        for w, z in ((4.6, 77.0), (7.4, 55.2), (8.6, 47.0), (8.4, 27.0)): bitts_(F, sg*w, y(w, z), z, 0, .9)
        for z in (89.4, 85, 77.4, 68.4, 58.4, 47.6, 27.4): fairlead_(F, sg*(FE(z)-.26), fc(FE(z), z), z, sg*math.atan2(FE(z-.5)-FE(z+.5), 1))
        for w, z, r, h in ((4.6, 74.0, .24, .65), (5.4, 70.4, .26, .7), (4.0, 61.0, .28, .75), (7.6, 55.4, .3, .8), (6.9, 51.0, .28, .75), (8.0, 43.2, .3, .8), (6.6, 41.4, .28, .75), (8.9, 36.4, .3, .8), (7.8, 32.0, .3, .8), (8.8, 24.2, .3, .8), (9.0, 17.4, .3, .8), (10.2, -23.6, .28, .75), (7.6, -29.0, .3, .8)): mushroom(F, sg*w, y(w, z), z, r, h)
        for w, z, l in ((7.4, 48.8, 2.4), (6.9, 38.8, 1.8), (8.3, 29.4, 2.0), (8.4, 21.4, 1.7)): skylight(F, sg*w, y(w, z), z, 1.25, l)
        for w, z, r in ((4.6, 56.6, 0), (8.6, 52.4, pi/2), (7.0, 45.0, .4), (8.9, 40.6, pi/2), (7.4, 34.8, 0), (9.2, 33.6, pi/2), (7.9, 25.4, 0), (11.6, 4.4, pi/2), (10.4, -2.4, pi/2), (10.4, -8.6, pi/2), (10.6, -17.4, pi/2), (8.8, -26.4, .5), (5.9, -34.8, .5)): ready_box(F, sg*w, y(w, z), z, 1.15, .85, .52, sg*r)
        for w, z in ((3.0, 57.6), (6.0, 26.8), (10.2, .8)): hosereel(F, sg*w, y(w, z), z, .3*sg, .34, .55)
        for w, z in ((2.9, 84.6-3), (7.7, 37.0)): hatch(F, sg*w, y(w, z), z, .9, 1.2)
        cable_drum(F, sg*6.0, y(6, 53), 52.8, sg*.5, .48, .8)
        zz = [lerp(91.8, -33.4, i/130) for i in range(131)]; rails(F, [(sg*(FE(z)-.13), z) for z in zz], lambda x, z: fc(x, z)-.01, closed=False, every=1.8)
        rails(F, [(sg*(FE(z)-.13), z) for z in (-34.8, -37, -38.6)], lambda x, z: fc(x, z)-.01, closed=False, every=1.6)
        x0, z0 = FE(-34.1), -34.1; F.stairs((sg*(x0+.75), qd(9, -37.4), -37.6), (sg*(x0-.35), fc(x0, z0), z0-.0), .8)

        for z in (54.4, -15): F.push(T(sg*(FE(z)-.04), fc(FE(z), z)+.62, z) @ RY(sg*pi/2)); F.lathe([(.36+.075*math.cos(2*pi*k/8), .1+.075*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=22, mat='canvas'); F.pop()
        # wash-deck lockers and spare spars along the house abreast her funnel, ladders to her shelter deck
        F.stairs((sg*10.4, fc(10, 16.4), 16.6), (sg*9.5, SD, 13.2), .7) if False else None
        F.tube([(sg*9.95, y(10, z)+.34, z) for z in [lerp(-4, -15, i/5) for i in range(6)]], .12, 9, 'wood'); [F.cube(.5, .22, .16, sg*9.95, y(10, z)+.11, z, 'grey') for z in (-5.4, -9.5, -13.6)]
    up.foredeck(F)
    for z in (64.2, 57.0): hatch(F, 0, y(0, z), z, 1.0, 1.25)
    a, b = 91.9, y(0, 91.6); F.tube([(0, b, a), (0, b+6.4, a+.05)], .06, 8, 'grey'); [F.rod((q*.4, b, a-1.0), (0, b+2.6, a+.02), .025, 5, 'grey') for q in (1, -1)]; F.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+6.4, a+.05, 'y', 12, 'grey')


# ---- her quarterdeck --------------------------------------------------------------------------------------------------------------------
def quarter(out):
    F = P('Quarterdeck'); out.append(F); y = lambda w, z: qd(w, z)
    for sg in (1, -1):
        e = lambda z: ME(z)-.14; zz = [lerp(-24, -90, i/75) for i in range(76)]; rails(F, [(sg*e(z), z) for z in zz], lambda x, z: qd(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(-47.4), -46.8, .9)])
        F.tube([(sg*(ME(z)-.32), qd(ME(z)-.32, z)+.045, z) for z in [lerp(-24, -89, i/75) for i in range(76)]], 1, mat='grey', sq=(.06, .09))
        for w, z, l in ((7.6, -44.0, 2.4), (3.2, -66.4, 2.4), (6.6, -63.6, 2.2), (8.6, -51.0, 1.6), (2.6, -78.0, 1.6)): skylight(F, sg*w, y(w, z), z, 1.3, l)
        for w, z in ((9.6, -37.2), (6.6, -48.2)): hatch(F, sg*w, y(w, z), z, .95, 1.4)
        for w, z, r, h in ((11.4, -24.4, .3, .8), (10.6, -33.6, .3, .8), (10.2, -41.4, .3, .8), (7.0, -52.0, .28, .75), (8.8, -56.6, .3, .8), (4.4, -62.6, .3, .8), (3.6, -72.4, .3, .8)): mushroom(F, sg*w, y(w, z), z, r, h)
        for w, z, r in ((9.2, -39.6, .5), (7.0, -42.0, .8), (9.4, -46.6, pi/2), (7.4, -54.0, 0), (6.8, -59.4, .4), (5.2, -61.0, .7), (5.6, -73.6, 0)): ready_box(F, sg*w, y(w, z), z, 1.25, 1.0, .7, sg*r)
        for z in (-30.6, -50, -70): bitts_(F, sg*(ME(z)-1.2), y(ME(z)-1.2, z), z, sg*math.atan2(ME(z-.5)-ME(z+.5), 1), .92)
        bitts_(F, sg*5.4, y(5.4, -81.2), -81.2, sg*.25, .9)
        for z in (-28, -42, -58, -74, -86): fairlead_(F, sg*(ME(z)-.26), qd(ME(z), z), z, sg*math.atan2(ME(z-.5)-ME(z+.5), 1))
        for w, z in ((8.6, -48.9), (6.9, -65.2)): hosereel(F, sg*w, y(w, z), z, sg*pi/2, .34, .55)
        for z in (-32, -38, -44, -54, -60, -66, -72, -78): x = sg*(ME(z)-1.35); v = qd(x, z); F.rod((x, v, z), (x, v+2.0, z), .035, 6, 'rail'); [F.rod((x, v+1.5, z), (x-sg*.6, v, z+k), .02, 5, 'rail') for k in (-.5, .5)]
        for z in (-45.4, -62.0, -70.6): F.tube([(sg*(ME(z+d)-.32), qd(ME(z), z)+h, z+d) for d, h in ((1.5, .0), (1.35, .5), (.9, .95), (.2, 1.18), (-.6, 1.1), (-1.2, .72), (-1.45, .2))], .06, 8, 'grey'); F.lathe([(.16, 0), (.16, .3), (.1, .36), (0, .36)], sg*(ME(z)-.32), qd(ME(z), z), z-1.45, 'y', 14, 'grey')      # a boat-rope davit laid down along her side
        for z in (-51, -54.5, -58.5, -61.5, -65.5, -69.2, -70.8, -74.5, -77.8, -81.2, -84.6, -86.6, -90.2): v = K_.L.sheer(z)-1.35; F.port(sg*(K_.L.half(z, v)+.005), v, z, sg*(pi/2-math.atan2(K_.L.half(z-.3, v)-K_.L.half(z+.3, v), -.6) if 0 else pi/2+math.atan2(K_.L.half(z+.3, v)-K_.L.half(z-.3, v), .6)), .16)
        # the slides of her stream anchors' cables run aft on either side
        F.cable([(sg*lerp(1.9, 1.1, i/20), y(1.3, lerp(-87.0, -92.6, i/20))+.12, lerp(-87.0, -92.6, i/20)) for i in range(21)], .08);
        x, z = sg*(ME(-88)-.05), -88.0; F.push(T(x, qd(ME(z), z)+.5, z) @ RY(sg*1.95)); F.lathe([(.36+.075*math.cos(2*pi*k/8), .1+.075*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=22, mat='canvas'); F.pop()
        cable_drum(F, sg*6.2, y(6, -70.4), -70.2, sg*.3, .5, .85)
    v = y(0, -74.6); F.lathe([(.9, -.03), (.9, .08), (.62, .16), (.42, .34), (.38, .74), (.46, .98), (.8, 1.08), (.8, 1.3), (.55, 1.4), (0, 1.42)], 0, v, -74.6, 'y', 34, 'grey')
    up.tr.anchored(F, T(0, 3.3, -94.98) @ RY(pi), .5)      # her stern anchor
    for z, w, l in ((-71.0, 1.5, 1.0),): hatch(F, 0, y(0, z), z, w, l)
    a, b = -94.0, y(0, -93); F.tube([(0, b, a), (0, b+7.2, a-.5)], .06, 8, 'grey'); [F.rod((q*.45, b, a+1.4), (0, b+3.0, a-.18), .028, 5, 'grey') for q in (1, -1)]; F.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+7.2, a-.5, 'y', 12, 'grey')
    ends = [(sg*(ME(z)-.14), z) for sg, zz in ((1, (-90, -92, -93.4, -94.3)), (-1, (-94.3, -93.4, -92, -90))) for z in zz]; lines_on(F, ends, lambda x, z: qd(x, z)-.01, every=1.5)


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


# ---- the bulge along her side ------------------------------------------------------------------------------------------------------------
def bulge(out):
    """What shows of it over the water: the bead where its shelf turns, the seams across it, the mouths of her drains along its top."""
    F = P('Bulge'); out.append(F); W = lambda z, h: L.half(z, Y(h))
    for sg in (1, -1):
        zz = [lerp(60, -62, i/130) for i in range(131)]; F.tube([(sg*(W(z, 10.1)+.015), Y(10.1), z) for z in zz], .035, 6, 'grey'); F.tube([(sg*(W(z, 11.25)+.02), Y(11.25), z) for z in zz], .045, 6, 'grey')
        for k in range(21): z = 55-5.6*k; F.tube([(sg*(W(z, h)+.012), Y(h), z) for h in (9.3, 10.08, 10.7, 11.22)], .022, 4, 'grey')
        for k in range(17):                                                                    # drains out through her side, a hood over each
            z = 50-6.1*k; x = W(z, 11.6); F.push(T(sg*(x+.02), Y(11.65), z) @ RY(sg*pi/2)); F.lathe([(.13, -.05), (.13, .12), (.09, .12), (.09, .02), (0, .02)], ax='z', seg=16, mat='grey'); F.lathe([(.09, .06), (0, .06)], ax='z', seg=14, mat='black'); F.beam((-.2, .2, .08), (.2, .2, .08), .06, .14, 'grey'); F.pop()
        for z in (39, 12, -16, -43): F.push(T(sg*(W(z, 10.7)+.03), Y(10.7), z) @ RY(sg*pi/2)); F.lathe([(.42, 0), (.42, .03), (0, .03)], ax='z', seg=26, mat='grey'); F.bolts(14, .36, 0, 0, .03, ax='z', r=.018); F.pop()      # the covers of its manholes


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = 11.9, -23.3
    for q in (1, -1):
        for a, b in ((3.0, 2.7), (1.5, 1.3)): span((q*a, 44.25, f-.1), (q*b, 40.82, m), 1.0)
        for t in (.55, .66, .77, .88, .99): w.rod((q*8.5*t, 33.7, lerp(16.2, 15.6, t)), (q*(3.2+.4*t), 26.3, 10.6), .008, 3, 'rail')
        w.rod((q*.1, 42, f), (q*3.9, 33.7, 14.5), .014, 4, 'rail'); w.rod((q*4.2, 33.6, 15.9), (q*12.9, SD+.1, 7.4), .016, 4, 'rail'); w.rod((q*1.7, 30.5, 13), (q*6.2, 16.2, 6.4), .016, 4, 'rail')
        for e in (-1, 1): w.rod((q*2.5, 21.8, 4.1+e*1.6), (q*6.4, 16.3, 4.1+e*2.6+1.6), .012, 3, 'rail')
        for i, t in enumerate((.25, .5, .75, 1)):                            # her main shrouds: wire down to black and white screws on her deck
            a, b = Vector((q*.55, 27.6-.3*i, -21.7-.25*i)), Vector((q*(6.3-.35*i), SD+.1, -22.6-2.3*i)); w.rod(a, b, .035, 5, 'black'); u = b-a; w.tube([a+u*.82, a+u*.9], .07, 8, 'black'); w.tube([a+u*.9, a+u*.985], .085, 8, 'white')
        w.rod((q*4.3, 30.8, -22.3), (q*9.0, SD+.1, -17.6), .016, 4, 'rail')
    span((0, 41, f), (0, fc(0, 91)+6.0, 91.9), 1.6); span((0, 39.5, m), (0, qd(0, -91)+6.6, -94.4), 1.2); span((0, 30.8, -18.0), (0, 31.5, 11.6), .6)
