"""HMS Revenge as she was completed in 1916, a month before Jutland: eight 15-inch in four twins, fourteen 6-inch (twelve set back in
the sides of her forecastle, two on the deck over them abreast her funnel), two 3-inch high-angle guns, four submerged tubes.
Off photographs of her and her sisters in the Great War and pictures of an older model of her turned round and set beside them.
Metres: z from the middle of her length, `h` heights over her keel. What she shares with the Agincourt of the same years (walls with
ports in them, tops, anchors, a 6-inch behind its shield) is in agincourt.py."""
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
import agincourt as ag
from agincourt import anchor_, holder, cab, tray, stack_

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
SD, AD, S2, CT, P1, P2, P3, TOP, UT = Y(19.05), Y(20.15), Y(22.3), Y(23.9), Y(25.15), Y(28.3), Y(31.1), Y(41.0), Y(45.95)      # her shelter deck, the after house's roof, the bridge house's, the conning tower's, her three bridges, her tops
FM, AM, F1 = 14.1, -21.5, 4.85
TY = {k: rn.KINDS[k][0](P('b'), P('g'))[0] for k in ('bl15m', 'bl15mu')}
TT = [('A', 49.5, 18.27, 0), ('B', 34.85, 21.32, 0), ('X', -40.6, 18.96, pi), ('Y', -55.55, 16.52, pi)]
CS = [(11.63, 15.6, .2), (11.63, 7.35, .2), (11.63, -.9, .2), (11.63, -9.2, .2), (11.55, -18.8, 2.95), (9.1, -29.7, 2.95)]
KINDS = {**rn.KINDS, 'bl6p': ag.KINDS['bl6p']}
SEATS = [('bl15m', f'Turret_{n}', 0, Y(h)-TY['bl15m'], z, r) for n, z, h, r in TT]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, z, r) in enumerate(CS): SEATS.append(('bl6c', f'Case_{s}{i+1}', sg*w, qd(w, z)+.02, z, sg*r))
    SEATS += [('bl6p', f'Upper_{s}', sg*11.45, fc(11.45, 8.9)+.03, 8.9, sg*.12), ('ha3', f'HA_{s}', sg*11.3, SD+.06, -11.0, sg*pi/2)]
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['bl15m'], 'sec': ['bl6c', 'bl6p'], 'secpieces': {'bl6p': 'dp2'}, 'names': ['A', 'B', 'X', 'Y'], 'on': {}, 'aa': [
    ('ha3', '3"/45 HA', 76, 3.0, 5500, 'aa', (-.087, 1.40), ['Two 3-inch on her shelter deck, on mountings that point at the sky.'], 'dp')]}
VIEWS = {'plan': ((-900, 14, 0), (0, 15, 0), 12.4), 'bow': ((78, 32, 154), (0, 8, 24), 32), 'quarter': ((-80, 36, -156), (0, 8, -26), 32), 'port': ((270, 18, 0), (0, 14, 0), 43), 'stbd': ((-270, 18, 0), (0, 14, 0), 43), 'top': ((0, 460, 0), (0, 0, .01), 26),
         'bridge': ((28, 32, 50), (0, 17, 15), 40), 'bridgeb': ((-32, 34, -14), (0, 17, 10), 40), 'nav': ((12, 27, 40), (0, 19, 14), 38), 'mid': ((42, 30, -30), (0, 10, -4), 44), 'after': ((30, 24, -58), (0, 11, -28), 40), 'afterf': ((-32, 26, 0), (0, 11, -26), 40), 'fore': ((26, 20, 96), (0, 6, 66), 44),
         'stern': ((22, 12, -118), (0, 4, -84), 40), 'under': ((34, -10, -108), (0, -4, -74), 34), 'case': ((38, 12, 30), (9, 7, 4), 38), 'caseb': ((34, 13, -48), (8, 7, -20), 38), 'nose': ((20, 9, 114), (0, 3, 82), 40), 'tops': ((22, 46, 42), (0, 36, 13), 34)}
LAMPS = [(3.1, Y(24.2), 1.0, 1), (4.75, P1, 9.0, 1), (4.5, P2, 9.6, 1), (4.0, P3, 13.2, 1)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.012, paint=lambda z: 'wood'); H.crease = 40; out.append(H)
    underwater(out); forward(out); battery(out); sides(out); forecastle(out); quarter(out); barbettes(out); shelter(out); house(out); conning(out); bridges(out); foremast(out); funnels(out); boats(out); after(out); mainmast(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl15m': 28, 'bl15mu': 28, 'bl6c': 30, 'bl6p': 34, 'ha3': 32})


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
            n = 1 if a > 86 else max(1, int((a-b)/.9)); V = []
            for z in [lerp(b, a, i/n) for i in range(n+1)]:
                y0, y1 = K_.L.sheer(z)-.03, FH(z)
                for y, t in ((y0, 0), (lerp(y0, y1, .5), .5), (y1, 1)): q = z-(1-t)*.42*max(0, (z-86)/6.9); w0 = min(FE(z), ME(min(q, 92.3))) if z > 46 else FE(z); V.append((sg*lerp(w0, FE(z), t**1.25), y, q))
            F_ = [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3) for i in range(n) for j in (0, 1)]; F.add(V, F_ if sg > 0 else [f[::-1] for f in F_], 'grey'); F.add([(x-sg*.07, y, q) for x, y, q in V], F_ if sg < 0 else [f[::-1] for f in F_], 'grey')                    # and the back of it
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
        for z0, z1, n, h in ((84, 42, 15, 12.2), (38, -8, 12, 11.7), (-34, -88, 20, 12.0), (80, 56, 8, 10.4), (-60, -86, 9, 10.2)): [side_port(F, L, sg, lerp(z0, z1, i/(n-1)), Y(h), .165) for i in range(n)]
        for h, z0, z1 in ((10.95, 84, -88), (7.0, 76, -80)): F.tube([(sg*(L.half(z, Y(h))+.02), Y(h), z) for z in [lerp(z0, z1, i/150) for i in range(151)]], 1, mat='grey' if h > 9 else 'hull', sq=(.07, .07))
        for k in range(29): z = 77-5.4*k; F.tube([(sg*(L.half(z, Y(h))+.004), Y(h), z) for h in (9.1, 10.0, 10.9)], .018, 4, 'grey')
        for z in (81, 53, 28, -26, -50, -84):
            v = Y(9.4)
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in (76.4, 60.2, 44.6, 22.6, -15, -43.6, -64.4): x = max(L.half(z, Y(h)) for h in (9.4, 11.5)); F.box(.3, 2.3, .62, sg*(x+.12), Y(10.6), z, .05, 'grey'); [F.cube(.34, .06, .66, sg*(x+.13), Y(v), z, 'grey') for v in (9.7, 10.6, 11.5)]
        for z in range(72, -84, -10): F.tube([(sg*(L.half(z, Y(12.9))-.05), Y(12.9), z), (sg*(L.half(z, Y(12.75))+.09), Y(12.75), z), (sg*(L.half(z, Y(11.1))+.09), Y(11.1), z)], .045, 6, 'grey')
        for z in (57.5, 53.5): y = Y(5.4); W = math.atan2(L.half(z-.6, y)-L.half(z+.6, y), 1.2); F.push(T(sg*(L.half(z, y)+.02), y, z) @ RY(sg*(pi/2-W))); F.lathe([(.46, -.2), (.46, .05), (.38, .08), (0, .08)], 0, 0, 0, 'z', 24, 'hull'); F.ring(.42, .03, 0, 0, .06, 'z', 24, 5, 'hull'); F.pop()        # her submerged tubes' sluice doors
        z0, z1 = -47.4, -53.6; F.stairs((sg*(L.half(z1, Y(9.8))+.75), Y(9.9), z1), (sg*(ME(z0)+.8), SH(z0)-.05, z0), .75); o = side([(ME(z0)-.02, z0-.2), (ME(z0)+1.3, z0-.2), (ME(z0)+1.3, z0+1.3), (ME(z0)-.02, z0+1.3)], sg); deck_plate(F, o, SH(z0), .07); lines_on(F, [(sg*(ME(z0)+1.25), z0), (sg*(ME(z0)+1.25), z0+1.25)], SH(z0), every=1.0)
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
        zz = [lerp(91.8, 13.2, i/90) for i in range(91)]; rails(F, [(sg*(FE(z)-.13), z) for z in zz], lambda x, z: fc(x, z)-.01, closed=False, every=1.8)
        zz = [lerp(4.6, -33.4, i/50) for i in range(51)]; rails(F, [(sg*(FE(z)-.13), z) for z in zz], lambda x, z: fc(x, z)-.01, closed=False, every=1.8)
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
        for w, z, l in ((7.6, -44.0, 2.4), (3.2, -66.4, 2.4), (6.6, -63.6, 2.2), (5.4, -74.0, 1.8), (8.6, -51.0, 1.6), (2.6, -78.0, 1.6)): skylight(F, sg*w, y(w, z), z, 1.3, l)
        for w, z in ((9.6, -37.2), (6.6, -48.2), (5.8, -68.8), (3.2, -82.4)): hatch(F, sg*w, y(w, z), z, .95, 1.4)
        for w, z, r, h in ((11.4, -24.4, .3, .8), (10.6, -33.6, .3, .8), (10.2, -41.4, .3, .8), (7.0, -52.0, .28, .75), (8.8, -56.6, .3, .8), (4.4, -62.6, .3, .8), (7.4, -67.0, .28, .75), (3.6, -72.4, .3, .8), (5.4, -78.4, .28, .75), (2.0, -85.0, .28, .7)): mushroom(F, sg*w, y(w, z), z, r, h)
        for w, z, r in ((9.2, -39.6, .5), (7.0, -42.0, .8), (9.4, -46.6, pi/2), (7.4, -54.0, 0), (6.8, -59.4, .4), (5.2, -61.0, .7), (6.6, -72.0, 0)): ready_box(F, sg*w, y(w, z), z, 1.25, 1.0, .7, sg*r)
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
D0 = [(2.7, -31.35), (7.95, -22.2), (13.0, -13.0), (13.0, 6.4), (9.65, 13.15), (5.95, 32.2)]
at_ = lambda t: lerp(-19, 13, t)


def shelter(out):
    A = P('Shelter_Deck'); out.append(A); A.crease = 28; c = both(H0); f0 = lambda x, z: on(x, z)-.06
    A.prism(c, f0, SD-.06, 'grey', bottom=False, top=False); footband(A, c, on); d = both(D0); deck_plate(A, d, SD, .1, 'wood')
    o = [q for q in D0]
    for sg in (1, -1):
        A.tube([(sg*(x+.02), SD-.07, z) for x, z in o], 1, mat='grey', sq=(.1, .2)); rails(A, [(sg*(x-.12), z) for x, z in o[1:]], SD, closed=False, every=1.6)
        zs = [-13+2.77*k for k in range(8)]                                               # the pillars under its edge
        for z in zs: A.tube([(sg*12.85, fc(12.85, z), z), (sg*12.85, SD-.1, z)], .06, 8, 'grey'); A.beam((sg*12.85, SD-.16, z), (sg*9.5, SD-.16, z), .08, .14, 'grey')
        zz = [lerp(13.4, 31.6, i/20) for i in range(21)]
        A.stairs((sg*10.6, fc(10, -22.0), -21.6), (sg*9.3, SD, -18.3), .7) if False else A.stairs((sg*7.6, fc(7, 25.6), 26.0), (sg*7.35, SD, 23.0), .62)
        A.rungs(sg*9.55, fc(9.5, -3)+.3, SD+.1, -17.2, 'x+' if sg > 0 else 'x-', .42, .32, .12)
        for w, z, r in ((8.7, 9.4, pi/2), (12.2, 2.2, pi/2), (12.2, -7.6, pi/2), (6.4, 27.4, .2), (5.0, 29.6, 0), (6.8, 18.6, .3)): ready_box(A, sg*w, SD, z, 1.1, .85, .5, sg*r)
        for w, z, r, h in ((8.2, 13.8, .28, .75), (5.6, 25.0, .28, .75), (12.0, -2.4, .28, .75), (4.3, -20.4, .3, .8), (7.4, -17.8, .3, .8), (7.6, 21.0, .28, .7)): mushroom(A, sg*w, SD, z, r, h)
        trunk_v(A, sg*4.6, SD, -19.9, 1.6, 2.0, 1.4) if False else None; hosereel(A, sg*6.1, SD, 22.6, sg*1.2, .32, .5)
        F_ = lambda x, z: SD; A.lathe([(1.0, -.02), (1.0, .06), (0, .06)], sg*11.3, SD, -11.0, 'y', 40, 'grey')
        x, z, W = wallspot(H0[2], H0[3], .3); carley(A, sg*(x+.32), fc(x, z)+1.35, z+.1, 1.2, 2.4, RY(sg*W) @ RX(1.45)); carley(A, sg*9.82, fc(9.5, -14)+1.4, -14.6, 1.2, 2.4, RY(sg*pi/2) @ RX(1.45))
    fit(A, H0, on, SD-.2, [(0, .12, 's'), (0, .24, 'd'), (0, .38, 's'), (0, .52, 'g'), (0, .66, 's'), (0, .8, 'd'), (0, .92, 's')]+[(1, (k+.5)/15, 'sdsgssdsgssdssg'[k]) for k in range(15)]+[(2, .06, 's'), (2, .15, 'd'), (2, .45, 's'), (2, .55, 'g'), (2, .65, 's'), (2, .75, 'd'), (2, .84, 's'), (2, .94, 's')])


# ---- the house her bridge stands on ----------------------------------------------------------------------------------------------------------------
H1 = [(7.0, 12.1), (7.75, 12.35), (7.95, 13.0), (3.3, 21.35), (2.6, 21.6)]


def house(out):
    A = P('Bridge_House'); out.append(A); A.crease = 30; c = both(H1); A.prism(c, SD-.02, S2, 'grey', bottom=False, top=False); footband(A, c, SD); A.prism(c, S2-.05, S2, 'deck', bottom=False)
    shield(A, H1[1:4], S2-.02, S2+1.1, every=1.1); shield(A, [(-x, z) for x, z in H1[1:4]][::-1], S2-.02, S2+1.1, every=1.1)
    for a, b in (((-7.75, 12.3), (-4.4, 12.1)), ((-2.6, 12.1), (2.6, 12.1)), ((4.4, 12.1), (7.75, 12.3))): rails(A, [a, b], S2, closed=False, every=1.1)
    fit(A, H1, SD, S2-.1, [(2, .1, 's'), (2, .2, 'd'), (2, .32, 's'), (2, .42, 'g'), (2, .54, 's'), (2, .64, 's'), (2, .76, 'd'), (2, .9, 's')])
    for s in (1, -1):
        A.stairs((s*3.5, SD, 9.4), (s*3.5, S2, 12.0), .66); A.door(s*5.4, SD+.05, 12.12, 'z-', .74, 1.62); [A.port(s*w, SD+1.55, 12.12, 'z-', .16) for w in (1.6, 4.5, 6.4)]; A.door(s*.7, SD+.05, 12.1, 'z-', .74, 1.62) if s > 0 else None
        ready_box(A, s*5.7, S2, 14.6, 1.0, .8, .46, s*.5); mushroom(A, s*4.3, S2, 13.3, .26, .7); flagbag(A, s*4.9, S2, 13.2, 1.3) if False else None; hosereel(A, s*3.9, S2, 17.6, s*.5, .32, .5); mushroom(A, s*2.9, S2, 19.4, .24, .6)
        flagbag(A, s*6.3, S2, 12.9, 1.2)
    # the sea cabins under her bridge
    h = [(3.4, 13.1), (3.4, 13.4), (1.25, 16.9), (.6, 17.05)]; hc = both(h); A.prism(hc, S2-.02, P1-.12, 'grey', bottom=False, top=False); footband(A, hc, S2); fit(A, h, S2, P1-.12, [(1, .2, 's'), (1, .45, 'd'), (1, .7, 's'), (1, .9, 's')]); A.door(0, S2+.05, 13.08, 'z-', .72, 1.6)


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
    # the armoured director on its roof: a drum, a hood sloped up its face, its long rangefinder through it
    z = 22.3; C.lathe([(1.55, CT-.05), (1.55, CT+.12), (1.4, CT+.2), (1.4, CT+.85), (0, CT+.85)], 0, 0, z, 'y', 40, 'grey'); C.ring(1.42, .03, 0, CT+.5, z, 'y', 40, 4, 'grey'); C.bolts(24, 1.48, 0, CT+.13, z, r=.025)
    p = [(z-1.35, .85), (z+1.55, .85), (z+1.45, 1.2), (z+.15, 2.6), (z-1.2, 2.6), (z-1.35, 2.3)]; V = [(q*w, CT+h, zz) for q in (1, -1) for (zz, h), w in zip(p, (1.35, 1.2, 1.2, 1.05, 1.05, 1.3))]; n = len(p); C.add(V, [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)], 'grey'); [C.tube([V[i], V[i+n]], .03, 5, 'grey') for i in range(n)]
    C.cyl(.17, 4.6, 0, CT+1.55, z-.45, 'x', 18, .02, 'grey'); [C.box(.34, .36, .4, e*2.2, CT+1.55, z-.4, .04, 'grey') for e in (1, -1)]; [C.cyl(.1, .06, e*2.2, CT+1.55, z-.18, 'z', 16, .008, 'glass') for e in (1, -1)]
    for e in (-.55, .55): C.push(T(e, CT+1.85, z+.86) @ RX(-pi/4)); C.box(.5, .3, .08, 0, 0, 0, .03, 'grey'); C.cube(.36, .14, .03, 0, 0, .045, 'glass'); C.pop()
    C.door(0, CT+1.0, z-1.36, 'z-', .6, 1.1)


# ---- her bridges -------------------------------------------------------------------------------------------------------------------------------
def wing(w, z, r, a0, a1, n=9): return [(w+r*math.sin(t), z+r*math.cos(t)) for t in [lerp(a0, a1, i/n) for i in range(n+1)]]


B1 = [(1.9, 9.55), (2.7, 9.3)]+wing(4.75, 9.0, 1.35, -2.3+pi*0, -5.6, 12)[0:0]+[(3.5, 8.45), (3.95, 7.9), (4.75, 7.65), (5.55, 7.9), (6.05, 8.6), (6.1, 9.4), (5.75, 10.2), (1.75, 16.85), (1.45, 17.2)]
B2 = [(2.0, 9.9), (2.7, 9.7), (3.3, 9.0), (3.8, 8.5), (4.5, 8.35), (5.2, 8.6), (5.7, 9.2), (5.75, 9.95), (5.4, 10.7), (1.8, 16.7), (1.45, 17.15)]
B3 = [(2.4, 9.6), (4.95, 12.2), (5.05, 12.8), (5.0, 14.1), (1.75, 18.05), (1.15, 18.65), (.55, 18.95)]


def bridges(out):
    B = P('Bridge'); out.append(B); B.crease = 28
    for k, (o, y, th) in enumerate(((B1, P1, 1.12), (B2, P2, 1.1), (B3, P3, 1.12))):
        deck_plate(B, both(o), y, .1, 'wood' if k else 'deck'); shield(B, o+[(-x, z) for x, z in o[::-1]], y-.26, y+th, every=1.0); rails(B, [(-o[0][0], o[0][1]), (o[0][0], o[0][1])], y, closed=False, every=1.0)
        # what carries each: webs fanned out from the mast
        for x, z in o[1:]: r = math.hypot(x, z-FM)-.06; d = min(1.5, r*.36) if k else .4; B.push(T(0, y-.1, FM) @ RY(math.atan2(x, z-FM))); B.side([(.4, 0), (r, 0), (r, -.1), (.5, -d)], .05, 0, mat='grey'); B.pop(); B.push(T(0, y-.1, FM) @ RY(-math.atan2(x, z-FM))); B.side([(.4, 0), (r, 0), (r, -.1), (.5, -d)], .05, 0, mat='grey'); B.pop()
    windscreen(B, B3[4:]+[(-x, z) for x, z in B3[:3:-1]], P3+1.12)
    # the chart house on the lowest, the captain's on the next: framed windows all round
    for y0, y1, o, n in ((P1, P2, [(1.9, 10.6), (1.9, 13.3), (.95, 15.5), (.4, 15.75)], (3, 3)), (P2, P3, [(1.75, 10.9), (1.75, 13.1), (.95, 15.1), (.4, 15.35)], (3, 3))):
        c = both(o); B.prism(c, y0-.01, y1-.09, 'grey', bottom=False, top=False); footband(B, c, y0); B.door(0, y0+.05, o[0][1], 'z-', .68, 1.58)
        for i in (0, 1):
            for q in range(n[i]):
                x, z, W = wallspot(o[i], o[i+1], (q+.5)/n[i]); w = min(.7, math.dist(o[i], o[i+1])/n[i]-.12)
                for s in (1, -1): B.push(T(s*x, y0+1.5, z) @ RY(s*W)); B.box(w+.1, .68, .05, 0, 0, 0, .02, 'grey'); B.cube(w-.02, .56, .03, 0, 0, .02, 'glass'); B.cube(.035, .56, .05, 0, 0, .02, 'grey'); B.box(w+.12, .035, .14, 0, .38, .05, .01, 'grey'); B.pop()
        B.box(.66, .68, .05, 0, y0+1.5, o[-1][1], .02, 'grey'); B.cube(.54, .56, .03, 0, y0+1.5, o[-1][1]+.02, 'glass')
    for s in (1, -1):
        lamp24(B, s*3.9, P3, 15.0, s*1.2); target_post(B, s*2.6, P3, 16.4, s*.7); target_post(B, s*3.2, P1, 13.4, s*1.0); signal12(B, s*4.4, P2, 11.4, s*1.2, 1.25); ready_box(B, s*2.6, P1, 10.4, .8, .8, .42, 0); ready_box(B, s*3.1, P2, 10.6, .8, .8, .42, 0); lookout(B, s*2.9, P2, 13.8, s*1.0); lookout(B, s*4.1, P3, 12.6, s*1.7); semaphore(B, s*4.4, P3, 13.6, s*1.0) if False else None
        voicepipes(B, s*1.5, P3, 16.0, s*.3, 3); semaphore(B, s*2.3, P3, 11.2, s*.6)
        B.stairs((s*2.9, S2, 11.6-.0), (s*2.6, P1, 9.7), .5) if False else B.rungs(s*2.0, S2+.2, P1+.9, 9.35, 'z-', .42, .32, .1); B.stairs((s*3.0, P1, 12.2), (s*2.4, P2, 9.9), .5); B.stairs((s*2.7, P2, 12.4), (s*2.4, P3, 10.2), .5) if s > 0 else None
        for y0, y1, w0, z0, w1, z1 in ((S2, P1, 5.2, 11.6, 5.2, 10.4), (S2, P1, 3.6, 14.4, 3.2, 14.2), (P1, P2, 4.9, 10.9, 4.9, 10.9), (P1, P2, 2.7, 14.9, 2.6, 14.9), (P2, P3, 4.6, 11.4, 4.5, 12.2), (P2, P3, 2.4, 15.2, 2.7, 16.2)): B.tube([(s*w0, y0, z0), (s*w1, y1-.1, z1)], .06, 8, 'grey')
    binnacle(B, 0, P3, 17.6); binnacle(B, 0, P3, 11.2); B.box(1.1, .95, .6, 0, P3+.48, 15.6, .04, 'grey'); duckboard(B, 0, P3+.02, 17.2, 1.9, 1.5); stand_box(B, 1.0, P3, 17.5, 0, 0); stand_box(B, -1.0, P3, 17.5, 0, 1)
    o = B3[3:]; full = o+[(-x, z) for x, z in o[::-1]]; B.tube([(x, P3+2.3, z) for x, z in full], .03, 6, 'grey'); [B.rod((x, P3+1.1, z), (x, P3+2.3, z), .025, 5, 'grey') for x, z in full]
    # the lamps on towers abaft her funnel, a bridge between them
    for s in (1, -1): x, z, y = s*3.1, 1.0, Y(24.2); B.lathe([(.8, SD), (.8, SD+.1), (.6, SD+.2), (.6, y-.6), (1.4, y-.12), (1.45, y-.08), (1.45, y), (0, y)], x, 0, z, 'y', 32, 'grey'); shield(B, ring_of(x, z, 1.42, 0, 2*pi, 22), y-.1, y+.98, closed=True, every=.9); B.push(T(x, 0, z)); B.rungs(0, SD+.3, y+.9, -.6, 'z-', .4, .32, .12); B.pop()
    deck_plate(B, [(-1.9, .5), (1.9, .5), (1.9, 1.35), (-1.9, 1.35)], Y(24.2)-.02, .08); [rails(B, [(-1.75, z), (1.75, z)], Y(24.2), closed=False, every=.9) for z in (.55,)]; [B.beam((-2.4, Y(24.2)-.2, z), (2.4, Y(24.2)-.2, z), .1, .2, 'grey') for z in (.6, 1.3)]


# ---- her foremast ------------------------------------------------------------------------------------------------------------------------------------------
def leg(q, h): t = (h-19.05)/(39.8-19.05); return (q*lerp(5.35, .55, t), Y(h), lerp(8.5, 13.2, t))


def star5(M_, zc, y, o, d0):
    """A pointed platform on deep plate webs, holes cut in them."""
    c = both(o); deck_plate(M_, c, y, .09, 'deck'); lines_on(M_, c+[c[0]], y, h=.98, every=1.1)
    for x, zz in c+[(0, o[0][1]), (0, o[-1][1])]:
        r = math.hypot(x, zz-zc)-.05; M_.push(T(0, y-.09, zc) @ RY(math.atan2(x, zz-zc))); M_.beam((0, -.04, .35), (0, -.04, r), .16, .07, 'grey'); d = min(d0, r*.5); M_.side([(.35, 0), (r, 0), (r, -.12), (.45, -d)], .05, 0, mat='grey')
        for t in (.28, .5): zz_ = lerp(.45, r, t); [M_.lathe([(d*(1-t)*.3, 0), (0, 0)], e*.028, -d*(1-t)*.48, zz_, 'x' if e > 0 else '-x', 14, 'dark') for e in (1, -1)]
        M_.pop()


def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, S2-.05, FM), (0, TOP+.2, FM)], .62, 32, 'grey'); M_.lathe([(1.0, 0), (1.0, .12), (.72, .24), (0, .24)], 0, S2, FM, 'y', 30, 'grey')
    for q in (1, -1): M_.tube([leg(q, 19.0), leg(q, 39.7)], .36, 24, 'grey'); a = leg(q, 19.1); M_.lathe([(.64, 0), (.64, .1), (.44, .2), (0, .2)], a[0], SD, a[2], 'y', 22, 'grey'); [M_.tube([(leg(q, h)[0], leg(q, h)[1], leg(q, h)[2]-.36), (leg(q, h)[0], leg(q, h)[1], leg(q, h)[2]-.5), (leg(q, h)[0]+.4*q, leg(q, h)[1], leg(q, h)[2]-.5), (leg(q, h)[0]+.4*q, leg(q, h)[1], leg(q, h)[2]-.2)], .016, 4, 'rail') for h in [19.6+.34*k for k in range(56)]] if q > 0 else None
    M_.lathe([(.78, Y(38.0)), (1.15, Y(38.3)), (1.15, Y(39.2)), (.78, Y(39.6))], 0, 0, FM-.25, 'y', 30, 'grey'); ladder(M_, lambda v: (0, FM), P3+.4, TOP-.3, .62, 1)
    star5(M_, FM, TOP, [(2.2, 8.3), (3.8, 13.3), (3.8, 13.9), (1.2, 17.8)], 2.4)
    # the rangefinder's tower on her lower top
    z = 16.3; M_.lathe([(.98, TOP), (.98, TOP+1.4), (1.05, TOP+1.42), (1.05, TOP+1.52), (.98, TOP+1.54), (.98, TOP+2.2), (.9, TOP+2.28), (0, TOP+2.3)], 0, 0, z, 'y', 36, 'grey'); M_.cyl(.14, 2.8, 0, TOP+1.95, z, 'x', 16, .02, 'grey'); [M_.box(.24, .24, .3, e*1.32, TOP+1.95, z+.04, .03, 'grey') for e in (1, -1)]; M_.door(0, TOP+.05, z-.98, 'z-', .1, .1) if False else None
    # the upper pole, the top on it: a pointed stage, the round spotting top with its windows and its domed roof
    M_.tube([(0, TOP, FM), (0, UT+.2, FM)], .43, 26, 'grey'); star5(M_, FM, UT, [(.5, 10.6), (2.4, 13.4), (2.4, 15.4), (1.0, 17.9)], 1.2); ladder(M_, lambda v: (0, FM), TOP+.3, UT, .43, -1)
    z = 14.75; r = 2.02; n = 16; M_.lathe([(r-.06, UT), (r, UT+.0), (r, UT+1.12), (r+.05, UT+1.14), (r+.05, UT+1.24), (r-.08, UT+1.24)], 0, 0, z, 'y', 56, 'grey'); M_.lathe([(r-.06, UT+1.2), (r-.06, UT+2.1)], 0, 0, z, 'y', 56, 'glass'); M_.lathe([(r-.09, UT+2.1), (r-.09, UT+1.2)], 0, 0, z, 'y', 56, 'dark')
    [M_.beam((r*math.cos(t), UT+1.2, z+r*math.sin(t)), (r*math.cos(t), UT+2.12, z+r*math.sin(t)), .09, .09, 'grey') for t in [2*pi*(i+.5)/n for i in range(n)]]; M_.lathe([(r-.1, UT+2.08), (r+.16, UT+2.1), (r+.2, UT+2.18), (r+.02, UT+2.36), (1.5, UT+2.62), (.8, UT+2.8), (0, UT+2.86)], 0, 0, z, 'y', 56, 'grey'); M_.box(.8, .08, .8, 0, UT+2.8, z-.6, .02, 'grey')
    M_.box(1.15, .62, .9, 0, UT+3.0, z+.45, .06, 'grey'); [M_.cube(.3, .18, .03, e, UT+3.05, z+.91, 'glass') for e in (-.3, .3)]
    # her topmast abaft, its yards; the range clock
    z = 12.05; q = table([(Y(38.2), .2), (Y(48), .15), (Y(60), .05)]); pole(M_, (0, Y(38.2), z), (0, Y(60), z), q); [M_.box(.6, .3, 2.0, 0, v, (z+FM)/2, .05, 'grey') for v in (Y(38.7), TOP-.3)]; M_.box(.44, .26, 2.0, 0, UT-.25, (z+FM)/2, .04, 'grey'); yard_on(M_, Y(39.9), z-.4, 7.2, .1); yard_on(M_, Y(53), z, 3.6, .06); M_.lathe([(.1, 0), (.14, .08), (0, .18)], 0, Y(60), z, 'y', 12, 'dark')
    M_.push(T(0, Y(36.6), FM+.66)); M_.lathe([(0, 0), (.62, 0), (.66, .04), (.62, .08), (0, .08)], 0, 0, 0, 'z', 28, 'grey'); M_.lathe([(.55, .085), (0, .085)], 0, 0, 0, 'z', 28, 'white'); M_.beam((0, 0, .1), (.2, .36, .1), .05, .02, 'black'); M_.beam((0, 0, .1), (-.3, .1, .1), .05, .02, 'black'); M_.pop()


# ---- her one funnel -------------------------------------------------------------------------------------------------------------------------------------------
def funnels(out):
    B = P('Funnel'); out.append(B); B.crease = 32; stack_(B, F1, 2.5, 3.62, SD, Y(32.8), 0); o = both([(2.5, .9), (3.3, 1.9), (3.3, 7.8), (2.5, 8.75)]); B.prism(o, SD-.02, SD+.5, 'grey', bottom=False); B.tube([(x, SD+.5, z) for x, z in o], .04, 5, 'grey', closed=True)
    for s in (1, -1):
        [B.cube(.05, .3, .26, s*3.31, SD+.24, 2.4+.46*k, 'dark') for k in range(11)]
        x, zz = s*1.0, F1+3.62+.4; B.box(.8, .08, .8, x, Y(28.6), zz, .02, 'grey'); bracket(B, (x, F1+3.4), (x, zz+.36), Y(28.56), .5); B.lathe([(.09, 0), (.12, .3), (.3, .85), (.32, .9), (.24, .9), (.06, .3)], x, Y(28.64), zz, 'y', 16, 'brass')
        cowl(B, s*4.4, SD, 7.0, s*.4, .42, 2.3); cowl(B, s*4.4, SD, 2.9, s*.4, .42, 2.3)


# ---- her boats on her shelter deck, abaft and beside her funnel -----------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B)
    def cradle(x, z, l, b, v):
        for e in (-.28, .28): B.box(b*.8, .2, .22, x, SD+.12, z+l*e, .02, 'wood'); [B.beam((x+s*b*.4, SD+.05, z+l*e), (x+s*b*.45, v+.45, z+l*e), .12, .12, 'wood') for s in (1, -1)]
    for s in (1, -1):
        for x, z, l, b, h, kind in ((1.85, -11.2, 14.4, 3.1, 1.6, 'steam'), (5.55, -10.6, 12.2, 2.8, 1.45, 'open' if s > 0 else 'steam')):
            v = SD+.5; launch(B, s*x, v, z, l, b, h, 0, cover=False, cabin=kind == 'steam'); cradle(s*x, z, l, b, v)
            if kind == 'steam': B.lathe([(.19, 0), (.19, 1.5), (.23, 1.54), (.23, 1.62), (.16, 1.62), (.16, 1.2)], s*x, v+h+.3, z+l*.12, 'y', 16, 'brass')
        for x, z, l, b in ((9.55, -4.2, 10.4, 2.7), (6.55, 3.4, 9.6, 2.45)):
            v = SD+.55; B.whaleboat(s*x, v, z, l, b, 1.15, cover=False, gripes=(-2.6, 2.6)); cradle(s*x, z, l*.9, b*.8, v)
            if x > 9:                                                                       # cutters under davits, inboard for sea
                for e in (-3.0, 3.0): xx = s*(x+1.9); zz = z+e; B.lathe([(.26, 0), (.26, .1), (.16, .3), (.15, .9), (0, .9)], xx, SD, zz, 'y', 14, 'grey'); B.tube([(xx, SD+.2, zz), (xx, SD+2.9, zz), (xx-s*.2, SD+3.5, zz), (xx-s*.8, SD+3.9, zz), (s*x, SD+3.85, zz)], .095, 10, 'grey'); B.cube(.14, .26, .14, s*x, SD+3.6, zz, 'dark'); B.rod((s*x, SD+3.5, zz), (s*x, v+1.2, zz), .014, 4, 'rail')
    # her main derrick off the foot of her mainmast, laid forward over the boats
    a, b = Vector((0, Y(22.5), AM+.95)), Vector((0, Y(23.0), -3.6)); u = b-a; [B.tube([a+u*t0, a+u*t1], q, 18, 'grey') for t0, t1, q in ((0, .05, .18), (.05, .95, .26), (.95, 1, .17))]; [B.tube([a+u*(t-.007), a+u*(t+.007)], .31, 18, 'grey') for t in (.06, .36, .66, .94)]; B.box(.5, .7, .6, 0, Y(22.5), AM+.72, .05, 'grey')
    for e, h in ((-.12, 38.2), (.12, 34.4)): B.rod((e, Y(h), AM+.5), (e*.6, b.y+.25, b.z-(0 if h > 36 else 3.2)), .018, 4, 'rail'); B.cyl(.2, .3, 0, Y(h), AM+.62, 'x', 16, .02, 'dark')
    B.lathe([(0, -.3), (.14, -.24), (.18, 0), (.14, .24), (0, .3)], 0, b.y-.6, b.z-.2, 'y', 14, 'dark')
    for s in (1, -1): winch(B, s*2.4, SD, -20.2, 0); B.tube([(s*1.1, SD, -4.6), (0, b.y-.27, -4.6)], .07, 8, 'grey')


# ---- her after house ------------------------------------------------------------------------------------------------------------------------------------------
E = [(2.6, -31.15), (7.75, -22.1)]


def after(out):
    A = P('After_House'); out.append(A); A.crease = 28; c = both(E); A.prism(c, SD-.02, AD, 'grey', bottom=False, top=False); A.prism(c, AD-.08, AD, 'grey', top=False); A.prism(c, AD, AD+.002, 'deck', bottom=False); A.tube([(x, AD, z) for x, z in c], .05, 6, 'grey', closed=True); lines_on(A, [(x*.98, z*.995-.13) for x, z in c]+[(c[0][0]*.98, c[0][1]*.995-.13)], AD, every=1.4)
    fit(A, E, Y(18.6), AD-.06, [(0, .14, 's'), (0, .3, 's'), (0, .46, 's'), (0, .62, 's'), (0, .78, 's')]) if False else None
    [A.port(w, SD+.6, -22.05, 'z+', .16) for w in (-6.2, -4.6, 4.6, 6.2)]; [A.port(w, SD+.6, -31.2, 'z-', .16) for w in (-1.4, 1.4)]; [A.port(w, on(0, -31.2)+1.55, -31.22, 'z-', .16) for w in (-1.6, 1.6)]; A.door(0, on(0, -31.2)+.08, -31.22, 'z-', .74, 1.62)
    # the torpedo officer's tower, a rangefinder on its roof
    z = -28.3; A.lathe([(1.55, AD-.02), (1.55, AD+2.0), (1.48, AD+2.14), (1.3, AD+2.2), (0, AD+2.24)], 0, 0, z, 'y', 44, 'grey'); A.ring(1.56, .03, 0, AD+1.4, z, 'y', 44, 4, 'grey'); [(A.push(T(0, AD+1.66, z) @ RY(t)), A.box(.6, .24, .1, 0, 0, 1.53, .03, 'grey'), A.cube(.46, .09, .03, 0, 0, 1.585, 'black'), A.pop()) for t in (.4, 1.2, 2.0, 2.8, -.4, -1.2, -2.0, -2.8)]; A.door(0, AD+.05, z+1.55, 'z+', .1, .1) if False else None
    A.lathe([(.34, AD+2.2), (.2, AD+2.3), (.17, AD+2.75), (0, AD+2.75)], 0, 0, z, 'y', 18, 'grey'); A.cyl(.13, 2.75, 0, AD+2.9, z, 'x', 16, .02, 'grey'); A.box(.46, .4, .46, 0, AD+2.9, z, .05, 'grey'); [A.box(.22, .22, .3, e*1.28, AD+2.9, z-.05, .03, 'grey') for e in (1, -1)]
    for s in (1, -1):
        A.push(T(s*1.15, 0, z) @ RY(s*pi/2)); A.pop(); mushroom(A, s*4.2, AD, -24.2, .28, .75); mushroom(A, s*2.6, AD, -29.6, .26, .7); skylight(A, s*2.6, AD, -25.4, 1.2, 1.7); ready_box(A, s*5.4, AD, -23.8, 1.0, .8, .46, 0); hosereel(A, s*3.4, AD, -27.6, s*1.0, .32, .5); target_post(A, s*2.0, AD, -26.8, s*1.4); A.rungs(s*3.4, SD+.2, AD+.7, -22.05, 'z+', .42, .32, .12); cowl(A, s*5.0, AD, -25.4, s*.4, .28, 1.5)
        x, z_, W = wallspot(E[0], E[1], .45); carley(A, s*(x+.3*math.sin(W)), Y(18.1), z_+.3*math.cos(W), 1.2, 2.4, RY(s*W) @ RX(1.48))


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; z = AM; T2 = Y(41.2); M_.tube([(0, SD-.05, z), (0, T2+.2, z)], .46, 28, 'grey'); M_.lathe([(.9, 0), (.9, .14), (.6, .3), (0, .3)], 0, SD, z, 'y', 28, 'grey'); ladder(M_, lambda v: (0, z), SD+.5, T2-.2, .46, -1)
    y = Y(26.05); M_.lathe([(.46, y-.9), (1.35, y-.12), (1.45, y-.08), (1.45, y), (0, y)], 0, 0, z, 'y', 36, 'grey'); shield(M_, ring_of(0, z, 1.42, 0, 2*pi, 22), y-.1, y+1.0, closed=True, every=.9)
    star5(M_, z, T2, [(1.0, -25.3), (2.3, -22.4), (2.3, -20.7), (.9, -19.2)], 1.2)
    y = Y(37.6); M_.box(1.9, .09, 1.9, 0, y-.04, -23.0, .02, 'grey'); shield(M_, [(.95, -22.1), (.95, -23.95), (-.95, -23.95), (-.95, -22.1)], y-.1, y+1.0, every=.9); M_.side([(-23.9, y-.1), (-21.8, y-.1), (-21.8, y-1.3)], .1, 0, mat='grey'); target_post(M_, 0, y, -23.4, pi)
    q = table([(Y(37.2), .17), (Y(46), .12), (Y(55), .05)]); zt = -23.0; pole(M_, (0, Y(37.2), zt), (0, Y(55), zt), q); [M_.box(.5, .28, 1.8, 0, v, (z+zt)/2, .04, 'grey') for v in (Y(39.4), T2-.3)]; yard_on(M_, Y(44.6), zt, 3.8, .075); M_.lathe([(.1, 0), (.14, .08), (0, .18)], 0, Y(55), zt, 'y', 12, 'dark')
    M_.tube([(0, Y(33.4), z-.4), (0, Y(37.4), -27.2)], .065, 8, 'grey'); M_.rod((0, T2, -25.2), (0, Y(37.4), -27.1), .012, 4, 'rail')
    for q in (1, -1): M_.rod((q*2.2, T2-.05, -21.6), (q*8.8, SD+.05, -18.2), .018, 4, 'rail'); M_.rod((q*2.2, T2-.05, -21.6), (q*7.4, AD+.05, -23.0), .018, 4, 'rail')


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = 12.05, -23.0
    for q in (1, -1):
        for a, b in ((3.4, 3.6), (1.7, 1.8)): span((q*a, Y(53), f), (q*b, Y(44.6), m), 1.0)
        for t in (.3, .42, .54, .66, .78, .9): w.rod((q*7.2*t, Y(39.9), f-.4), (q*(3.3+2.4*t), S2+.9, 12.7), .008, 3, 'rail')
        w.rod((q*.12, Y(58), f), (q*3.7, TOP+.1, 13.4), .014, 4, 'rail'); w.rod((q*3.6, TOP-.05, 13.4), (q*9.2, SD+.1, 12.9), .018, 4, 'rail'); w.rod((q*3.0, TOP-.05, 11.4), (q*12.6, SD+.05, 5.6), .018, 4, 'rail')
        for e in (-1, 1): w.rod((q*2.0, Y(30.6), F1+e*2.0), (q*7.6, SD+.05, F1+e*3.4-(1.0 if e > 0 else 0)), .012, 3, 'rail')
    span((0, Y(59), f), (0, fc(0, 91)+6.0, 91.6), 1.6); span((0, Y(54), m), (0, qd(0, -91)+6.6, -92.2), 1.2)
