"""Steel Currents: Naval Battles. USS Gerald R. Ford (CVN-78): a Nimitz's hull with a new ship on it: a bigger bulb, a broader flight deck with three lifts at its edge, and a small island set far aft, whose walls carry the flat faces of
her radars in place of turning aerials; her bridge runs across the front of it, her flying control sits over that inboard, and a plated mast stands among round domes on its leaning upper house.

How her levels and her island lie is off a detailed model of the ship cut level by level; what they look like is off the Navy's photographs of her at sea.
Metres: x to port, z ahead of her middle, y over her water."""
from supercv import *
from ford_lines import L, STATIONS, STERN, FD, PE, SE, PO, SO
import usn_modern as um

ZE = 167.6; HY = 6.5
LFT = [(-29.68, 11.36, 8.93, 13.5), (-29.68, -64.1, 8.93, 13.5), (28.0, -107.1, 7.4, 13.5)]                       # her lifts: their middles, half as broad, half as long
B = Big(L, FD, PE, SE, PO, SO, LFT, HY, ZE); hx = B.hx
SF, SA = 13.9, 14.9                                                                         # her sponsons' decks, forward and aft
A1, A2, A3, A4, A5, A6 = 24.4, 27.4, 30.4, 34.2, 37.6, 41.8                               # her island: two galleries, the bridge's deck, the roof over it, the flying control's roof, the upper house's
CI = [(-26.0, SF+.1, 91.2, -pi/2), (-16.6, 8.5, -165.4, pi), (40.4, 12.3, .6, pi/2)]
NS = [(-25.2, SF+.1, 98.6, -pi/2), (27.4, SA+.1, -155.0, pi/2)]
RM = [(21.6, SF+.1, 104.6, pi/2), (-34.6, SA+.1, -156.6, -pi/2)]

KINDS = {'cwp': um.KINDS['cwp'], 'nssm': um.KINDS['nssm'], 'ramm': um.KINDS['ramm']}
SEATS = [('cwp', f'Phalanx_{i+1}', *q) for i, q in enumerate(CI)]+[('nssm', f'Sea_Sparrow_{i+1}', *q) for i, q in enumerate(NS)]+[('ramm', f'RAM_{i+1}', *q) for i, q in enumerate(RM)]
SHEET = None
FIT = dict(seed=78, dense=1.2, bridges=('Island_Fore', 'Island'))
VIEWS = {'bow': ((130, 50, 300), (0, 12, 60), 34), 'quarter': ((-150, 60, -290), (0, 12, -40), 34), 'port': ((470, 50, 0), (0, 16, 0), 42), 'stbd': ((-470, 50, 0), (0, 16, 0), 42), 'top': ((0, 470, 0), (0, 0, .01), 42), 'under': ((70, -30, -250), (0, -4, -110), 36), 'bows': ((48, 4, 226), (0, 6, 140), 40),
         'island': ((14, 36, -46), (-26, 31, -90), 38), 'islandaft': ((6, 42, -138), (-27, 31, -92), 38), 'islandout': ((-76, 40, -66), (-27, 30, -92), 38), 'islandfore': ((-26, 36, -40), (-26, 33, -84), 34), 'mast': ((8, 56, -52), (-27, 47, -90), 40), 'pri': ((-4, 36, -66), (-24, 32, -84), 40),
         'fores': ((62, 20, 140), (21, 13, 98), 34), 'forest': ((-62, 22, 134), (-24, 13, 94), 34), 'stern': ((44, 18, -236), (0, 9, -160), 36), 'afts': ((-70, 24, -200), (-26, 12, -150), 36), 'aftp': ((66, 20, -200), (22, 11, -148), 36), 'lift': ((-88, 20, 46), (-22, 12, 8), 40), 'bays': ((-84, 18, -16), (-24, 11, -44), 42), 'walk': ((72, 26, 30), (38, 13, -4), 38), 'angle': ((92, 24, 104), (30, 10, 44), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=40, camber=0, across=8); H.crease = 38; out.append(H)
    B.openings(H, out, BAYS, (12.0, 7.6, 13.2, -151.0), (10.8, 15.0)); B.flight_deck(out, 60.0); overhangs(out); sponsons(out); stern_(out); walks(out); side_(out); B.underwater(out, SHAFTS, RUDDERS); island_base(out); island_fore(out); island_top(out); mast(out); after_post(out); deck_gear(out)
    return out, stand(out, SEATS, KINDS, crease_by={'cwp': 34, 'nssm': 32, 'ramm': 32})


SHAFTS = [((8.4, -9.4, -92), (8.95, -8.3, -133.0)), ((3.2, -9.9, -104), (3.38, -8.3, -142.0))]
RUDDERS = [(4.94, -10.4, -2.4, -149.0, -156.2, 1.2)]
BAYS = [(-1, -45.4, -33.4, 7.6, 12.6), (1, -20.6, -8.6, 7.6, 12.0)]


def overhangs(out):
    A = P('Overhangs'); out.append(A); row = lambda sg, z, y0, d=5.0, yk=14.6: (z, y0, max(hx(z, 15)+.3, B.out(sg, z)-d), yk)
    for r in (((-92.8, 5.4), (-78, 5.0), (-62, 4.8), (-44, 4.8), (-32, 4.8), (-21.4, 4.8)), ((-7.8, 4.8), (4, 4.6), (18, 4.4), (30, 4.2), (42, 4.2), (52, 4.4), (58, 4.8), (64, 5.8), (70, 7.2), (76, 9.2), (81, 11.8), (84.8, 14.2)), ((-136.6, 11.4), (-130, 7.2), (-121.6, 6.0))): B.flare(A, 1, [row(1, z, y) for z, y in r])
    for r in (((25.4, 4.6), (38, 4.4), (50, 4.4), (60, 4.8), (66, 5.8), (72, 7.4), (78, 10.0), (83.6, 13.8)), ((-32.6, 4.8), (-18, 4.8), (-2.8, 4.8)), ((-50.0, 4.8), (-46.2, 4.8)), ((-108.0, 6.0), (-96, 5.4), (-78.2, 5.0))): B.flare(A, -1, [row(-1, z, y) for z, y in r])
    for sg, z in ((1, -84), (1, -56), (1, -38), (1, 24), (1, 46), (-1, 48), (-1, -18), (-1, -92)): x = B.out(sg, z)-4.98; A.box(.4, .9, 1.4, sg*x, 15.6, z, .04, 'grey'); [A.beam((sg*(x+.22), 15.3+.2*k, z-.55), (sg*(x+.22), 15.3+.2*k, z+.55), .03, .05, 'dark') for k in range(4)]


# ---- where her launchers and her Phalanxes stand -------------------------------------------------------------------------------------------------------------------------------------------------
def sponsons(out):
    A = P('Sponsons'); out.append(A); pr = lambda x, lo, y: [(0, lo), (x*.72, lo+.8), (x-1.2, y-2.1), (x-.1, y-1.0), (x, y)]
    B.sponson(A, -1, [(86.6, pr(23.6, 9.2, SF)), (88.4, pr(28.0, 8.2, SF)), (95, pr(28.6, 8.0, SF)), (101.4, pr(27.6, 8.2, SF)), (103.6, pr(23.2, 9.0, SF))], SF); B.sponson(A, 1, [(99.6, pr(20.0, 9.4, SF)), (101.2, pr(24.2, 8.4, SF)), (105, pr(24.4, 8.2, SF)), (108.6, pr(23.4, 8.4, SF)), (110.2, pr(19.4, 9.4, SF))], SF)
    # aft: two great boxes under the corners of her deck
    q = lambda x, lo: [(0, lo), (x-6.5, lo+.6), (x-1.0, SA-3.6), (x-.1, SA-1.0), (x, SA)]; B.sponson(A, 1, [(-162.4, q(31.0, 7.4)), (-158, q(32.0, 7.2)), (-150, q(32.4, 7.0)), (-143, q(32.4, 7.0)), (-138.9, q(32.2, 7.0))], SA); B.sponson(A, -1, [(-160.6, q(36.4, 7.4)), (-156, q(37.2, 7.2)), (-150, q(37.4, 7.0)), (-143, q(37.4, 7.0)), (-138.4, q(37.2, 7.0))], SA)
    # abreast her middle to port: a Phalanx on a box hung off her flared side
    y = 12.2; B.sponson(A, 1, [(-6.4, [(28, 6.6), (37.6, 7.4), (40.4, 9.6), (41.4, 11.0), (41.6, y)]), (-4.6, [(28, 6.2), (38.2, 7.0), (41.8, 9.4), (42.8, 11.0), (43.0, y)]), (3.6, [(28, 6.2), (38.2, 7.0), (41.8, 9.4), (42.8, 11.0), (43.0, y)]), (5.6, [(28, 6.6), (37.6, 7.4), (40.4, 9.6), (41.4, 11.0), (41.6, y)])], y); x = B.out(1, 0)-4.6; A.wall([(x, -6.2), (x, 5.4)], y, FD-1.4, .1); [put(A, T(x+.05, y+.1, z) @ RY(pi/2), P.door, 0, 0, 0, 'z+', .8, 1.8) for z in (-4.6, 3.8)]; hosereel(A, 38.0, y, -4.6, pi/2, .4, .6); ready_box(A, 41.6, y, -4.2, 1.2, .85, .55, pi/2); mushroom(A, 38.4, y, 4.4, .3, .8)
    for (X, Y, z, _) in CI+NS+RM: A.lathe([(1.62, -.1), (1.62, .0), (1.5, .04), (0, .04)], X, Y-.06, z, 'y', 40, 'grey')
    for sg, z0, x0, y in ((-1, 102.0, 22.6, SF), (1, 101.4, 19.4, SF), (1, -140.6, 28.4, SA), (1, -147.4, 30.4, SA), (-1, -140.4, 34.0, SA), (-1, -147.0, 35.4, SA)): mushroom(A, sg*x0, y, z0, .34, .8); ready_box(A, sg*(x0+1.3), y, z0+(.0 if abs(z0) > 1 else 0), 1.2, .85, .55, sg*pi/2); hosereel(A, sg*(x0-1.6), y, z0-.6, sg*pi/2, .4, .6)
    [A.stairs((sg*x, y, z), (sg*(x-1.6), FD-.1, z), .72) for sg, x, y, z in ((-1, 21.8, SF, 87.6), (1, 20.4, SF, 109.0))]; [A.stairs((sg*x, SA, z-1.8), (sg*x, FD-.1, z+1.4), .72) for sg, x, z in ((1, 17.6, -141.6), (-1, 26.4, -153.6))]
    from nimitz import twin_dish
    for x, y, z, a in ((-25.4, SF, 102.0, -.6), (29.6, SA, -160.0, 2.2)): twin_dish(A, x, y, z, a)


def stern_(out):
    """Her stern: the gallery out over her mooring deck, the tub her after Phalanx stands in, the reels of her towed decoys on their frames below, doors, the bar of drop lights."""
    A = P('Stern_Gallery'); out.append(A); Z = lambda y: L.z(L.stern((y-L.base)/FT)); y = 7.6; z0 = Z(6)+.4
    A.loft([[(12.4, 5.4, z0), (12.4, 5.4, z0-1.0), (-10.6, 5.4, z0-1.0), (-10.6, 5.4, z0)], [(12.8, 6.6, z0), (12.8, 6.6, z0-4.0), (-10.6, 6.6, z0-4.0), (-10.6, 6.6, z0)], [(12.8, y, z0), (12.8, y, z0-4.1), (-10.6, y, z0-4.1), (-10.6, y, z0)]], 'grey'); A.prism([(12.7, z0+.0), (12.7, z0-4.0), (-10.6, z0-4.0), (-10.6, z0)][::-1], y, y+.02, 'deck', bottom=False); screen(A, [(12.75, z0+.2), (12.75, z0-4.05), (-10.6, z0-4.05)][::-1], y-.1, y+1.05, every=1.4, out=1) if 0 else A.wall([(12.75, z0+.2), (12.75, z0-4.05), (-10.6, z0-4.05)], y-.05, y+.5, .08); lines_on(A, [(12.7, z0+.2), (12.7, z0-4.0), (-10.6, z0-4.0)], y+.1, h=1.05, every=1.6)
    # the tub
    cx, cz, t = -16.6, -165.4, 8.4; lo = [(-11.8, z0), (-11.8, cz-1.2), (-12.8, cz-2.2), (-18.6, cz-2.2), (-18.6, cz+4.0), (-17.0, z0)]; hi = [(-10.6, z0), (-10.6, cz-2.0), (-12.0, cz-3.2), (-20.6, cz-3.2), (-21.6, cz-2.2), (-21.6, cz+6.0)]; hi = hi[:5]+[(-19.4, cz+9.6)]
    A.loft([[(x, 4.4, z) for x, z in lo], [(x, 6.6, z) for x, z in hi], [(x, t, z) for x, z in hi]], 'grey'); A.prism(hi if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(hi, hi[1:]+hi[:1])) > 0 else hi[::-1], t, t+.02, 'deck', bottom=False); A.wall(hi[1:]+[], t-.05, t+1.0, .1); [A.beam((x, t+1.02, z), (u, t+1.02, w), .16, .08, 'grey') for (x, z), (u, w) in zip(hi[1:], hi[2:])]; ready_box(A, -12.4, t, cz+1.4, 1.2, .85, .55, 0); hosereel(A, -20.2, t, cz+4.0, pi/2, .4, .6)
    # her decoys' reels, each hung in a frame off her transom
    for x, yb in ((4.6, 3.7), (-5.2, 4.1)):
        z = Z(yb)-1.9; A.lathe([(0, -2.1), (.9, -2.1), (.94, -2.0), (.94, 2.0), (.9, 2.1), (0, 2.1)], x, yb, z, 'x', 30, 'grey'); [A.ring(.95, .03, x+e, yb, z, 'x', 30, 5, 'dark') for e in (-1.4, -.7, 0, .7, 1.4)]; [A.lathe([(1.2, -.06), (1.26, 0), (1.2, .06), (0, .06)], x+e, yb, z, 'x', 30, 'grey') for e in (-2.2, 2.2)]
        for e in (-1.7, -.56, .56, 1.7): A.tube([(x+e, yb-3.0, Z(1)-.1), (x+e, yb-2.6, z+.2), (x+e, yb+1.2, z+.2), (x+e, yb+1.9, Z(5.4)-.6)], .11, 8, 'grey')
        [A.beam((x+e, yb, z), (x+e, yb+.2, Z(yb)+.1), .3, .5, 'grey') for e in (-2.5, 2.5)]; A.beam((x-2.0, yb-1.4, z+.3), (x+2.0, yb-1.4, z+.3), .14, .14, 'grey')
    A.box(.7, 4.6, .5, 1.0, 15.4, Z(15)-1.1, .05, 'grey'); [A.cyl(.13, .06, 1.0, 13.6+.46*i, Z(15)-1.36, '-z', 12, .01, 'glass') for i in range(9)]; [A.beam((1.0, v, Z(v)+.1), (1.0, v, Z(15)-.9), .16, .2, 'grey') for v in (14.2, 16.6)]
    back = lambda x, v: T(x, v, Z(v)-.02) @ RY(pi); [put(A, back(x, 14.3), THINGS[k][0]) for x, k in ((-8, 'jbox'), (-4, 'hose'), (5, 'stow'), (9, 'pipes'))]; [A.box(1.3, 1.0, .16, x, 15.6, Z(15.6)-.06, .03, 'grey') for x in (-11.2, 11.4)]; [A.beam((x-.55, 15.24+.18*i, Z(15.4)-.17), (x+.55, 15.24+.18*i, Z(15.4)-.17), .05, .03, 'dark') for x in (-11.2, 11.4) for i in range(5)]
    for v in (1.6, 14.0): A.tube([(x, v, Z(v)-.012) for x in [lerp(-12, 12, i/40) for i in range(41)]], .03, 4, 'grey')


def walks(out):
    A = P('Edge_Walks'); out.append(A); C = P('Rafts'); out.append(C)
    for sg, a, b, seed in ((1, -92, -62, 1), (1, -58, -24, 2), (1, -20, -8, 3), (1, 7, 28, 4), (1, 33, 53, 5), (-1, -49.6, -3, 6), (-1, 25.8, 64, 7), (-1, -106, -78.6, 8), (1, 112, 134, 9), (-1, 106, 130, 10)): B.walk(A, sg, a, b, seed=seed+20)
    for sg, a, b in ((1, -90, -68), (1, -54, -32), (1, 9, 24), (1, 35, 50), (-1, -30, -8), (-1, 30, 58), (-1, -104, -84)): B.rafts(C, sg, a, b)
    for sg, a, b in ((1, -130, -121.4), (1, 60, 84), (-1, 70, 84), (1, 136, 160), (-1, 134, 160), (-1, -136, -118)): B.nets(A, sg, a, b, 1 if a >= 60 else 0)
    # the sight her pilots land by, and the landing officer's platform
    z = -30.0; x = B.out(1, z)+2.4; y = FD-1.6; deck_plate(A, [(x-2.0, z-3.4), (x-2.0, z+3.4), (x+1.8, z+3.4), (x+1.8, z-3.4)][::-1], y, .14); lines_on(A, [(x+1.7, z-3.3), (x+1.7, z+3.3)], y, h=1.0, every=1.5); [knee(A, (B.out(1, z+e)-.4, z+e), (x+1.7, z+e), y-.14, 1.6, .07, True) for e in (-2.8, 0, 2.8)]
    A.box(.5, 2.4, 1.0, x, y+1.5, z, .05, 'grey'); [A.cyl(.17, .06, x, y+.75+.31*k, z-.52, 'z', 14, .01, 'glass') for k in range(6)]; [A.box(.3, .4, 2.0, x, y+1.5, z+q*1.7, .03, 'grey') for q in (-1, 1)]; [A.cyl(.1, .05, x, y+1.5, z+q*(.95+.36*k), '-z', 10, .01, 'glass') for q in (-1, 1) for k in range(5)]; A.beam((x, y+.1, z), (x, y+.5, z), .5, .8, 'grey')
    z = -125.4; x = B.out(1, z)+.6; y = FD-1.1; deck_plate(A, [(x-1.4, z-3.2), (x-1.4, z+3.2), (x+2.4, z+3.2), (x+2.4, z-3.2)][::-1], y, .14, 'dark'); A.wall([(x+2.3, z-3.1), (x+2.3, z+3.1)], y, y+.9, .06); A.box(.9, 1.1, .5, x+.6, y+.55, z+2.7, .04, 'grey'); [knee(A, (x-1.2, z+e), (x+2.3, z+e), y-.14, 1.4, .07) for e in (-2.4, 0, 2.4)]
    # the small aerials' post off her port bow, whips along the edge
    x, z = 41.6+1.0, 52.0; A.box(.7, .6, .7, x, FD-.8, z, .04, 'grey'); A.lathe([(.2, 0), (.2, 1.0), (.12, 1.2), (.09, 9.4), (0, 9.5)], x, FD-.6, z, 'y', 12, 'grey'); [(A.beam((x-.8, FD+h, z), (x+.8, FD+h, z), .08, .1, 'grey'), [A.lathe([(.05, 0), (.05, .5), (.1, .56), (.1, .9), (0, .94)], x+q*.75, FD+h, z, 'y', 10, 'grey') for q in (-1, 1)]) for h in (4.0, 6.2, 8.2)]
    for sg, z in ((1, 152), (1, 140), (1, 118), (-1, 154), (-1, 142), (-1, 128), (1, -132), (-1, -128)): x = sg*(B.out(sg, z)+.95); A.box(.6, .5, .6, x, FD-.75, z, .04, 'grey'); A.lathe([(.13, 0), (.13, .5), (.07, .62), (.055, 5.4), (.022, 10.6), (0, 10.6)], x+sg*.3, FD-.6, z, 'y', 8, 'rail')


def side_(out):
    F = P('Hull_Fittings'); out.append(F); numbers(out, L, [('78', 128.0, 9.4, 4.8), ('78', -128.6, 2.7, 2.5)]); F.tube([(0, v, L.z(L.stem((v-L.base)/FT))+.03) for v in [lerp(-1.0, 16.6, i/50) for i in range(51)]], .16, 8, 'hull')
    from nimitz import _on, _steps
    import nimitz; keep = nimitz.hx; nimitz.hx = hx
    for sg in (1, -1):
        for v, a, b in ((HY-.6, -150, 118), (12.4, 62, 142), (2.6, -140, 100)): F.tube([(sg*(hx(z, v)+.006), v, z) for z in [lerp(a, b, i/90) for i in range(91)]], .03, 4, 'grey')
        zc, yc = 143.0, 11.6; _on(F, sg, zc, yc, lambda: (F.lathe([(1.5, -.2), (1.5, .1), (1.2, .18), (1.05, .04), (0, .04)], 0, .9, 0, 'z', 32, 'grey'), F.beam((0, 1.2, .3), (0, -1.9, .4), .44, .36, 'dark'), F.beam((-1.3, -1.9, .42), (1.3, -1.9, .42), .66, .56, 'dark'), [F.loft([[(q*1.0-.34, -1.9, .2), (q*1.0+.34, -1.9, .2), (q*1.0+.34, -1.9, .66), (q*1.0-.34, -1.9, .66)], [(q*1.26-.1, .6, .24), (q*1.26+.1, .6, .24), (q*1.26+.1, .6, .36), (q*1.26-.1, .6, .36)]], 'dark') for q in (-1, 1)]))
        for z in [lerp(-140, 118, i/26) for i in range(27)]:
            if any(b[0] == sg and b[1]-1 < z < b[2]+1 for b in BAYS) or any(l[0]*sg > 0 and abs(z-l[1]) < 14 for l in LFT): continue
            _on(F, sg, z, 5.2 if int(z) % 2 else 3.4, lambda: F.port(0, 0, .004, 0, .17))
        for z in (108, 54, -14, -52, -128): _steps(F, sg, z)
    nimitz.hx = keep
    # the boats she carries in the bays in her sides
    for sg, z in ((-1, -39.4), (1, -14.6)): x = hx(z, 8)-2.2; um.rhib(F, sg*x, 7.7, z, 0) if 0 else _boat(F, sg*x, 7.62, z)


def _boat(p, x, y, z):
    """A stiff-bottomed inflatable on its cradle: grey tubes round a hull, a console, a motor."""
    with p.at(T(x, y, z)):
        o = [(1.15, -3.4), (1.2, 0), (1.15, 1.6), (.8, 2.9), (0, 3.7)]; o = o+[(-a, b) for a, b in reversed(o[:-1])]; p.tube([(a, 1.35+.05*max(0, b-1)**1.5, b) for a, b in o], .3, 14, 'dark'); R = lambda w, yy: [(-w, yy, -3.3), (w, yy, -3.3), (w, yy, 1.8), (0, yy, 3.3), (-w, yy, 1.8)]; p.loft([R(.2, .75), R(.9, 1.1), R(.95, 1.35)], 'grey'); p.box(.7, .9, .6, 0, 1.75, -.2, .06, 'grey'); p.box(.5, .4, .06, 0, 2.3, -.05, .02, 'glass'); [p.box(.6, .3, .5, 0, 1.55, q, .06, 'dark') for q in (-1.2, -2.0)]; p.box(.5, .9, .5, 0, 1.6, -3.6, .08, 'dark'); [p.side([(-.9, 0), (.9, 0), (.9, .3), (.3, .75), (-.3, .75), (-.9, .3)], .14, 0, zz, mat='grey') if 0 else p.box(1.9, .8, .16, 0, .4, zz, .03, 'grey') for zz in (-2.2, 1.2)]


# ---- her island ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
P0 = [(-21.4, -101.6), (-21.4, -83.3), (-30.3, -83.3), (-30.3, -101.6)]
BODY = [(-24.2, -101.4), (-21.6, -96.6), (-21.6, -86.95), (-30.2, -86.95), (-30.2, -96.6), (-27.6, -101.4)]
NB = [(-21.6, -89.0), (-19.7, -86.7), (-18.7, -85.7), (-18.7, -82.6), (-19.9, -81.2), (-31.2, -81.2), (-34.0, -83.2), (-34.0, -85.6), (-30.4, -86.8)]
PF = [(-22.0, -88.8), (-19.6, -86.6), (-18.6, -85.7), (-18.6, -82.7), (-19.7, -81.5), (-24.2, -81.5), (-24.2, -86.4)]
U0 = [(-24.4, -99.8), (-22.0, -94.4), (-22.0, -86.4), (-24.0, -86.2), (-24.0, -82.1), (-30.0, -82.1), (-30.0, -94.4), (-27.4, -99.8)]
U1 = [(-25.0, -98.4), (-22.9, -93.4), (-22.9, -87.2), (-24.6, -87.0), (-24.6, -83.6), (-29.3, -83.6), (-29.3, -93.4), (-26.9, -98.4)]


def array_(p, W, t, y, w, h):
    """One of her radars' flat faces, set in its raised frame on a wall."""
    def f(p):
        p.box(w+.5, h+.5, .14, 0, 0, .05, .04, 'grey'); p.box(w, h, .06, 0, 0, .13, .02, 'grey'); [p.beam((q*(w/2+.12), -h/2-.12, .16), (q*(w/2+.12), h/2+.12, .16), .2, .12, 'grey') for q in (-1, 1)]; [p.beam((-w/2-.2, q*(h/2+.12), .16), (w/2+.2, q*(h/2+.12), .16), .2, .12, 'grey') for q in (-1, 1)]
        for q in (-1, 1): [stud(p, q*(w/2+.12), lerp(-h/2, h/2, k/9), .025, .014, .22) for k in range(10)]; [stud(p, lerp(-w/2, w/2, k/9), q*(h/2+.12), .025, .014, .22) for k in range(10)]
    put(p, W.frame(t, y, 1, .0), f)


def walls_(p, lo, hi, y0, y1, seed, doors=(), fill=(), share=.4, plates=2.4, laps=(), what=('hose', 'jbox', 'pipes', 'lamp', 'stow', 'duct')):
    """A house whose walls lean from `lo` to `hi` (all round, as block_), plated. Returns its walls."""
    p.loft([[(x, y0, z) for x, z in lo], [(x, y1, z) for x, z in hi]], 'grey', caps=False); n = len(lo); F = []
    for i in range(n):
        a, b, c, d = lo[i], lo[(i+1) % n], hi[i], hi[(i+1) % n]; F.append(None if math.dist(a, b) < .8 else Face(p, (a[0], y0, a[1]), (b[0], y0, b[1]), (c[0], y1, c[1]), (d[0], y1, d[1]), sides=(1,)))
    [F[k].door(t) for k, t in doors]; [F[k].fill(seed+k, what, .8, share) for k in fill]; [W.plates(plates, laps=laps) for W in F if W]; return F


def island_base(out):
    A = P('Island'); out.append(A); F = block_(A, P0, FD, A2+1.2, 5, doors=((0, 3.0), (0, 11.4), (2, 5.0), (2, 14.0), (3, 2.4)), share=.45, gap=1.2, plates=2.6, laps=(2.9, 5.8, 8.6), roof=True)
    W = F[2]; flat_number(A, W.frame(9.6, 4.4, 1, .04), '78', 4.8, .85); W = F[0]; flat_number(A, W.frame(13.6, 3.9, 1, .04), '78', 3.8, .7); [F[2].put(t, 6.9, louvre, 1.7, 1.2, 8, w=1.9) for t in (3.4, 15.4)]; F[1].put(2.4, 1.2, louvre, 1.6, 1.4, 9, w=1.8); F[3].put(6.4, 1.0, louvre, 1.8, 1.6, 10, w=2.0); F[2].put(17.4, 0, lambda p: p.rungs(0, .4, 9.4, 0, 'z+', .42, .33, .12), w=.5)
    # the stairs up her inboard side, flight over flight, the open galleries they reach
    gallery_(A, [(-21.4, -95.6), (-21.4, -83.9)], A1, 1.5, solid=False); gallery_(A, [(-21.4, -101.4), (-21.4, -97.9)], 21.6, 1.3, solid=False)
    A.stairs((-20.6, FD, -94.4), (-20.6, 21.58, -98.0), .8); A.stairs((-20.4, 21.6, -99.0), (-20.4, A1-.02, -95.2), .8); A.stairs((-20.5, A1, -88.6), (-20.5, A2-.02, -92.4), .8); gallery_(A, [(-21.4, -99.4), (-21.4, -92.0)], A2, 1.5, solid=False)
    # aft: dishes that talk her aircraft down, domes, each on a round-ended stage of its own
    for x, y, k in ((-23.4, 22.6, 0), (-23.4, 26.0, 0), (-28.2, 24.2, 1), (-26.2, 30.6, 2)):
        zw = -101.6 if y < 28 else -101.4; r = 1.45 if k else 1.2; L_ = 3.0; o = [(x-r, zw+.1), (x-r, zw-L_+r)]+[(x-r*math.cos(t), zw-L_+r-r*math.sin(t)) for t in [pi*i/12 for i in range(1, 12)]]+[(x+r, zw-L_+r), (x+r, zw+.1)]; deck_plate(A, o, y, .16); lines_on(A, [(x+(a-x)*.95, b+.03) for a, b in o[1:-1]], y, h=1.0, every=1.1); A.loft([[(x-.5, y-1.9, zw), (x+.5, y-1.9, zw), (x+.5, y-1.9, zw-.12), (x-.5, y-1.9, zw-.12)][::-1], [(x-r*.9, y-.16, zw), (x+r*.9, y-.16, zw), (x+r*.6, y-.16, zw-2.5), (x-r*.6, y-.16, zw-2.5)][::-1]], 'grey')
        if k: dome(A, x, y, zw-1.6, 1.12 if k == 1 else 1.0, .5)
        else: _spn(A, x, y, zw-1.6)
    [A.lathe([(0, 0), (.17, 0), (.18, .05), (.18, 1.1), (.1, 1.25), (0, 1.32)], -20.95, FD, z, 'y', 12, 'red') for z in (-85.0, -85.4)]; [A.box(.9, 1.0, 1.6, -20.8, FD+.5, z, .05, 'grey') for z in (-87.6, -90.2)]


def _spn(p, x, y, z):
    from nimitz import spn46
    spn46(p, x, y, z, pi+.15)


def island_fore(out):
    A = P('Island_Fore'); out.append(A); y0, y1 = A2+1.1, A4
    F = walls_(A, BODY, BODY, y0, y1, 21, doors=((1, 3.6), (3, 6.4)), fill=(1, 3), laps=(A3-y0,)); [array_(A, F[k], math.dist(BODY[k], BODY[k+1])/2, 2.7, 3.5, 4.2) for k in (0, 4)]; F[5].put(1.7, .5, louvre, 1.5, 1.6, 9) if F[5] else None
    # the forward house: its front leaning back, her great forward array on it
    lo = [(-23.0, -87.2), (-23.4, -79.0), (-30.7, -79.0), (-30.7, -87.2)]; hi = [(-23.0, -87.2), (-23.4, -81.0), (-30.3, -81.0), (-30.3, -87.2)]; G = walls_(A, lo, hi, 22.6, A3, 25, plates=2.4, laps=(3.9,)); array_(A, G[1], 3.65, 4.0, 4.0, 4.8); A.add([(x, 22.6, z) for x, z in lo], [(0, 1, 2, 3), (3, 2, 1, 0)][:1], 'grey')
    # the round of the bridge tower inboard, swelling as it rises
    q = lambda a, b, y: [(-21.5, y, -88.0-.5*b), (-20.1+a, y, -86.6-.2*b), (-19.8+a, y, -85.6), (-19.8+a, y, -83.0), (-20.5+a, y, -82.0+.6*b), (-23.6, y, -82.0+.6*b)]; A.loft([q(0, 0, A1+.02), q(.1, 0, A2), q(.9, 1, A3-.1)], 'grey', caps=False); W = Face(A, (-20.1, A1, -86.6), (-19.8, A1, -83.0), (-20.0, A2, -86.6), (-19.7, A2, -83.0), sides=(1,)); W.door(1.8)
    gallery_(A, [(-21.6, -96.4), (-21.6, -88.6)], A3, 1.5); gallery_(A, [(-30.3, -83.6), (-30.3, -96.4)], A2+1.2, 1.7); gallery_(A, [(-30.2, -86.9), (-30.2, -96.4)], A3, 1.7)
    # her bridge, across the front of it all and out over either side, a walk before its windows, the roof standing out over it like a hat
    d = outset_(NB, 1.1); deck_plate(A, d, A3, .16); A.prism(outset_(NB, .25), A3-.5, A3-.16, 'grey', top=False); e = [(x, z) for x, z in d]; lines_on(A, [((x+lx)/2*0+x, z) for (x, z), (lx, lz) in zip(outset_(NB, 1.03), NB)][0:8], A3, h=1.05, every=1.3); glazed_(A, NB, A3, A4, (0, 7), A3+1.35, 1.3)
    [knee(A, a, b, A3-.16, 1.2, .07, True) for a, b in (((-30.7, -83.6), (-34.8, -83.6)), ((-30.4, -86.2), (-34.8, -85.8)), ((-21.6, -82.6), (-18.0, -82.4)))]
    r = outset_(NB, 1.0); A.prism(outset_(NB, .55), A4-.12, A4+.1, 'grey', top=False); deck_plate(A, r, A4+.24, .16); r2 = outset_(NB, .92); lines_on(A, r2[4:8], A4+.24, h=1.05, every=1.3); A5_ = outset_(BODY, .9); deck_plate(A, A5_, A4+.2, .16); lines_on(A, outset_(BODY, .82)[1:1]+[outset_(BODY, .82)[k] for k in (3, 4, 5, 0, 1)][0:5], A4+.2, h=1.05, every=1.4)
    # her flying control over the inboard end, its tall glass leaning out over the deck
    c = PF; y = A4+.2; A.prism(c, y-.05, y+.8, 'grey', top=False, bottom=False); lo_, hi_ = c[0:6], outset_(c, .6)[0:6]; ya, yb = y+.8, y+2.5
    for a, b, f, g in zip(lo_, lo_[1:], hi_, hi_[1:]):
        m = max(1, round(math.dist(a, b)/1.1)); P_ = [Vector((a[0], ya, a[1])), Vector((b[0], ya, b[1])), Vector((f[0], yb, f[1])), Vector((g[0], yb, g[1]))]; nn = (P_[2]-P_[0]).cross(P_[1]-P_[0]).normalized(); nn = nn if nn.dot(Vector(((a[0]+b[0])/2+22, 0, (a[1]+b[1])/2+84.5))) > 0 else -nn
        for k in range(m): v = [tuple(P_[0].lerp(P_[1], k/m)), tuple(P_[0].lerp(P_[1], (k+1)/m)), tuple(P_[2].lerp(P_[3], (k+1)/m)), tuple(P_[2].lerp(P_[3], k/m))]; A.add(v, [(0, 1, 2, 3)], 'glass'); A.add([tuple(Vector(u)-nn*.03) for u in v], [(3, 2, 1, 0)], 'grey'); A.tube([tuple(Vector(u)+nn*.01) for u in v], .05, 5, 'grey', closed=True)
    A.wall([c[5], c[6], c[0]], ya-.02, yb+.05, .06); t = outset_(c, .8); A.prism(t, yb-.02, A5-.1, 'grey', top=False); deck_plate(A, outset_(c, .9), A5, .14); lines_on(A, outset_(c, .82)[0:6], A5, h=1.05, every=1.3)
    # what stands on the roof about it
    dome(A, -19.6, A5, -83.4, .74, .5); dome(A, -21.9, A5, -82.7, .95, .5); A.lathe([(.55, 0), (.55, .5), (.7, .56), (.7, 2.0), (.5, 2.5), (.2, 2.72), (0, 2.76)], -20.6, A5, -86.0, 'y', 26, 'grey'); A.lathe([(1.0, 0), (1.0, 1.1), (1.15, 1.2), (1.15, 1.3), (0, 1.3)], -32.4, A4+.24, -83.6, 'y', 30, 'grey'); dome(A, -32.4, A4+1.5, -83.6, 1.15, .4); dome(A, -33.8, A4+.24, -86.0, .6, .9)
    pelorus(A, -33.6, A3, -80.7) if 0 else None; signal12(A, -34.6, A3, -84.4, -pi/2, 1.25); signal12(A, -18.0, A3, -84.2, pi/2, 1.25); big_glasses(A, -30.4, A3, -80.6, 0); um.dish25(A, -29.6, A4+.2, -97.6, -2.4, .74)
    LAMPS.extend([(-34.6, A3, -84.4, -1), (-18.0, A3, -84.2, 1)])


def glazed_(p, poly, y0, y1, walls, sill, h): from nimitz import glazed; glazed(p, poly, y0+.02, y1, walls, sill, h, 31, .95)


def island_top(out):
    """Her upper house, its walls leaning in, three smaller arrays on them, domes and rails on its roof."""
    A = P('Island_Roof'); out.append(A); y0 = A4+.15; F = walls_(A, U0, U1, y0, A6, 41, doors=((1, 3.2), (5, 6.0)), fill=(1, 5), share=.5, plates=1.9, laps=(2.6, 5.0)); [array_(A, F[k], w, 5.0, 2.0, 2.7) for k, w in ((0, 2.95), (4, 3.0), (6, 2.95))]; deck_plate(A, outset_(U1, .3), A6, .14); o = outset_(U1, .22); lines_on(A, o+[o[0]], A6, h=1.05, every=1.3)
    A.box(2.4, 1.5, 2.4, -27.3, A6+.75, -86.0, .06, 'grey'); dome(A, -27.3, A6+1.5, -86.0, 1.62, .5); A.lathe([(.8, 0), (.8, .9), (1.1, 1.0), (1.1, 1.12), (0, 1.12)], -25.9, A6, -96.0, 'y', 28, 'grey'); dome(A, -25.9, A6+1.1, -96.0, 1.42, .4)
    for x, z in ((-23.6, -88.6), (-28.8, -92.4)): mushroom(A, x, A6, z, .28, .8)
    for x, z in ((-23.4, -92.2), (-28.9, -88.6), (-29.4, -96.4)): um.whip(A, x, A6 if z > -96 else A4+.2, z, 7.6, ((x+26.4)*.16, .05))


def mast(out):
    A = P('Island_Mast'); out.append(A); x, z = -27.3, -90.1; yt = 58.0; w0, w1 = .98, .66; ring = lambda y, w: [(x+a*w, y, z+b*w) for a, b in ((1, -.8), (1, .8), (.8, 1), (-.8, 1), (-1, .8), (-1, -.8), (-.8, -1), (.8, -1))]; n = 8; A.loft([ring(lerp(A6-.05, yt, i/n), lerp(w0, w1, i/n)) for i in range(n+1)], 'grey'); [A.tube(ring(lerp(A6, yt, i/n), lerp(w0, w1, i/n)*1.02), .03, 4, 'grey', closed=True) for i in range(1, n)]; A.rungs(x, A6+.4, yt-.3, z-.95, 'z-', .44, .36, .2)
    def stage(y, hw, a, b, box=()):
        o = [(x+hw, z-a), (x+hw, z+b), (x-hw, z+b), (x-hw, z-a)]; deck_plate(A, o, y, .1, 'dark'); lines_on(A, [(p_+(x-p_)*.03, q) for p_, q in o]+[(o[0][0]-.05, o[0][1])], y, h=1.0, every=1.2); [knee(A, (x+q*.7, z), (x+q*hw*.95, z), y-.1, 1.3, .07, True) for q in (-1, 1)]; [knee(A, (x, z+q*.7), (x, z+c*q*.95), y-.1, 1.3, .07, True) for q, c in ((1, b), (-1, a)) if c > 1.3]; [A.box(w, h, l, x+dx, y+h/2, z+dz, .04, 'grey') for dx, dz, w, h, l in box]
    stage(46.4, 2.1, 1.9, 1.9, ((1.5, 1.3, .6, .9, .7), (-1.5, 1.3, .6, .9, .7))); stage(50.4, 1.8, 1.8, 2.6, ((1.2, 1.2, .5, .8, .5), (-1.2, -1.2, .5, .8, .5))); um.sps67(A, x, 50.4, z+1.7, .5, 2.4); stage(54.4, 1.6, 1.6, 1.6, ((1.1, 1.0, .5, .8, .5), (-1.1, 1.0, .5, .8, .5)))
    # the long arms, a caged aerial between two boxes at either end of them
    y = 47.0
    for s in (1, -1):
        A.beam((x+s*.6, y, z), (x+s*8.6, y+.3, z), .42, .5, 'grey'); A.rod((x+s*6.0, y+.1, z), (x+s*.8, y-3.0, z), .11, 8, 'grey'); A.box(.7, 1.3, .7, x+s*6.4, y+.35, z, .04, 'grey'); [A.box(.75, 1.7, .8, x+s*e, y+.35, z, .05, 'grey') for e in (8.7, 11.2)]; [A.rod((x+s*9.0, y+h, z+d), (x+s*10.9, y+h, z+d), .035, 5, 'rail') for h in (-.3, 0, .35, .7, 1.0) for d in (-.3, .3)]; [A.rod((x+s*e, y-.35, z+d), (x+s*e, y+1.05, z+d), .035, 5, 'rail') for e in (9.4, 9.95, 10.5) for d in (-.3, .3)]; A.rod((x+s*9, y+.35, z), (x+s*11, y+.35, z), .16, 10, 'grey')
        [A.lathe([(.05, 0), (.045, .6), (.02, 4.2), (0, 4.2)], x+s*e, y+1.1, z, 'y', 8, 'rail') for e in (6.4, 11.2)]; A.lathe([(.02, -3.0), (.045, -.5), (.05, 0)], x+s*6.4, y-.3, z, 'y', 8, 'rail')
    for y, w in ((52.4, 4.6), (55.8, 3.6)):
        [A.beam((x, y, z-.2), (x+s*w, y+.25, z-.2), .2, .28, 'grey') for s in (1, -1)]; [A.rod((x+s*w*.6, y+.1, z-.2), (x+s*.6, y-1.6, z-.2), .06, 6, 'grey') for s in (1, -1)]
        for s in (1, -1):
            for k in (.4, .6, .8, .97): A.lathe([(.06, -.7 if k == .6 else -.1), (.06, .5), (.13, .56), (.13, 1.1), (.07, 1.18), (0, 1.2)], x+s*w*k, y+.25*k+.05, z-.2, 'y', 10, 'dark' if k == .8 else 'grey')
    deck_plate(A, [(x+a*1.5, z+b*1.5) for a, b in ((1, -1), (1, 1), (-1, 1), (-1, -1))], yt, .12, 'dark'); lines_on(A, [(x+a*1.44, z+b*1.44) for a, b in ((1, -1), (1, 1), (-1, 1), (-1, -1), (1, -1))], yt, h=1.0, every=1.2); dome(A, x, yt, z, 1.5, .6); A.beam((x, 56.6, z-.4), (x, 56.9, z-4.6), .3, .4, 'grey'); A.rod((x, 55.2, z-.6), (x, 56.7, z-3.4), .08, 6, 'grey'); dome(A, x, 57.0, z-4.4, .85, .35); A.lathe([(.05, 0), (.05, 1.6), (.13, 1.7), (.18, 1.8), (.18, 2.1), (0, 2.16)], x, yt+3.1, z, 'y', 12, 'grey')
    w = P('Halyards'); out.append(w); [wire(w, (x+s*8.4*k, 46.9, z-.2), (x+s*(1.4+1.6*k), A6+1.0 if k < .6 else A4+1.2, z-1.4-k), .1) for s in (1, -1) for k in (.45, .7, .9)]


def after_post(out):
    """The stage at her deck's edge abaft her island: a tapered trunk, a dome and a locker on its head, struts out to the edge."""
    A = P('After_Post'); out.append(A); lo = [(-36.4, -113.9), (-36.4, -109.7), (-38.9, -109.7), (-38.9, -113.9)]; hi = [(-36.8, -113.0), (-36.8, -110.4), (-38.6, -110.4), (-38.6, -113.0)]; F = walls_(A, lo, hi, FD, 25.2, 61, doors=((0, 1.8),), plates=1.7, laps=(2.6, 4.8)); F[1].put(1.2, .0, lambda p: p.rungs(0, .4, 6.2, 0, 'z+', .42, .33, .12), w=.5)
    o = [(-35.9, -114.0), (-35.9, -109.4), (-39.4, -109.4), (-42.4, -110.4), (-42.4, -113.0), (-39.4, -114.0)]; deck_plate(A, o, 25.3, .16); q = [(-37+(x+37)*.98, -111.7+(z+111.7)*.97) for x, z in o]; lines_on(A, q+[q[0]], 25.3, h=1.05, every=1.3); [A.beam((-38.8, FD+1.6, z), (-41.8, 25.2, z*1.0), .2, .24, 'grey') for z in (-110.8, -112.6)]; A.beam((-40.4, 22.0, -110.8), (-40.4, 22.0, -112.6), .14, .14, 'grey'); dome(A, -40.6, 25.3, -111.7, 1.3, .6); A.box(1.7, 1.7, 2.0, -37.2, 26.15, -111.7, .06, 'grey')


def deck_gear(out):
    A = P('Deck_Tractors'); out.append(A)
    for x, z in ((-25.4, -105.8), (-28.0, -106.2)):
        with A.at(T(x, FD, z)): A.box(1.7, .5, 3.0, 0, .62, 0, .08, 'yellow'); A.box(1.5, .3, 1.1, 0, .98, .85, .06, 'yellow'); A.box(1.0, .5, .5, 0, 1.05, -.4, .06, 'dark'); [A.lathe([(0, -.16), (.34, -.16), (.38, -.1), (.38, .1), (.34, .16), (0, .16)], q*.72, .38, e, 'x', 18, 'dark') for q in (-1, 1) for e in (-1.0, 1.0)]; A.beam((0, .9, .3), (0, 1.35, -.02), .05, .05, 'dark'); A.handwheel(.2, 0, 1.38, 0, ax='y', mat='dark', knob=False)
