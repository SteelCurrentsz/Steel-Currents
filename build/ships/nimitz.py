"""Steel Currents: Naval Battles. USS Nimitz (CVN-68): three hundred and thirty-three metres of flight deck angled off to port, four lifts at its edge, the narrow island well aft to starboard with her number on it, the flag bridge, the
navigating bridge and the flying control one over another at its fore end, the SPS-48's slotted face and a tall plated mast on its roof, and a second tower abaft it for the SPS-49.

How her levels and her island lie is off a detailed model of the ship cut level by level; what they look like is off the Navy's photographs of her in the years when she carried Sea Sparrow, RAM and Phalanx together.
Metres: x to port, z ahead of her middle, y over her water."""
from supercv import *
from nimitz_lines import L, STATIONS, STERN, FD, PE, SE, PO, SO
import usn_modern as um
from ticonderoga import spar

ZE = 166.4; HY = 7.4
LFT = [(-28.35, 26.2, 7.72, 13.66), (-28.35, -20.2, 7.72, 13.66), (-28.35, -98.8, 7.72, 13.66), (27.85, -103.8, 7.45, 13.66)]           # her lifts: their middles, half as broad, half as long
B = Big(L, FD, PE, SE, PO, SO, LFT, HY, ZE); hx = B.hx
SP = 15.4                                                                                 # her sponsons' decks
I1, I2, I3, I4 = 29.6, 33.0, 36.2, 39.4                                                   # her island: the flag bridge's deck, the navigating bridge's, the flying control's, its roof
CI = [(-24.7, SP+.1, 99.8, -pi/2), (19.4, 12.45, -159.0, pi/2)]
NS = [(22.0, SP+.1, 104.6, pi/2), (-20.9, SP+.1, 105.4, -pi/2), (21.6, SP+.1, -143.6, pi/2), (-25.2, SP+.1, -150.4, -pi/2)]
RM = [(25.4, SP+.1, 99.0, pi/2), (-27.4, SP+.1, -157.2, -pi/2)]

KINDS = {'cwp': um.KINDS['cwp'], 'nssm': um.KINDS['nssm'], 'ramm': um.KINDS['ramm']}
SEATS = [('cwp', f'Phalanx_{i+1}', *q) for i, q in enumerate(CI)]+[('nssm', f'Sea_Sparrow_{i+1}', *q) for i, q in enumerate(NS)]+[('ramm', f'RAM_{i+1}', *q) for i, q in enumerate(RM)]
SHEET = None
FIT = dict(seed=68, dense=1.2, bridges=('Island_Fore', 'Island'))
VIEWS = {'bow': ((130, 50, 300), (0, 12, 60), 34), 'quarter': ((-150, 60, -290), (0, 12, -40), 34), 'port': ((470, 50, 0), (0, 16, 0), 42), 'stbd': ((-470, 50, 0), (0, 16, 0), 42), 'top': ((0, 470, 0), (0, 0, .01), 42), 'under': ((70, -30, -250), (0, -4, -110), 36), 'bows': ((48, 6, 220), (0, 9, 140), 40),
         'island': ((16, 36, 6), (-29, 31, -46), 38), 'islandaft': ((6, 40, -104), (-30, 30, -64), 40), 'islandout': ((-86, 40, -26), (-30, 27, -56), 40), 'islandfore': ((-30, 36, 0), (-30, 33, -46), 34), 'mast': ((6, 56, -18), (-31, 48, -56), 38), 'pri': ((-6, 38, -30), (-28, 34, -42), 40),
         'fores': ((62, 22, 140), (21, 14, 98), 34), 'forest': ((-62, 24, 140), (-22, 14, 98), 34), 'stern': ((40, 22, -236), (0, 11, -160), 34), 'afts': ((-64, 24, -196), (-22, 14, -148), 34), 'aftp': ((62, 20, -198), (18, 12, -146), 34), 'lift': ((-88, 22, 58), (-22, 13, 20), 40), 'bays': ((-84, 18, -20), (-22, 12, -56), 42), 'walk': ((66, 30, 6), (36, 18, -20), 40), 'angle': ((92, 26, 104), (30, 12, 44), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=40, camber=0, across=8); H.crease = 38; out.append(H)
    openings(out); B.flight_deck(out, 62.0); overhangs(out); sponsons(out); walks(out); side_(out); B.underwater(out, SHAFTS, RUDDERS); island_base(out); island_fore(out); island_top(out); mast(out); tower(out); deck_gear(out)
    return out, stand(out, SEATS, KINDS, crease_by={'cwp': 34, 'nssm': 32, 'ramm': 32})


SHAFTS = [((9.8, -8.2, -86), (10.5, -7.3, -127.0)), ((4.0, -8.9, -100), (4.3, -7.6, -138.0))]
RUDDERS = [(6.2, -9.6, -2.6, -146.4, -153.0, 1.15)]
BAYS = [(-1, -44.6, -39.8, 8.6, 11.8), (-1, -56.4, -49.4, 8.6, 11.8), (-1, -66.6, -59.4, 8.6, 11.8), (-1, -80.2, -72.4, 8.6, 11.8), (1, -9.7, 6.4, 7.6, 11.4), (1, -76.0, -66.8, 7.6, 11.4)]


def openings(out): B.openings(out[0], out, BAYS, (12.6, 6.6, 11.2, -151.0), (11.4, 15.8))


def overhangs(out):
    A = P('Overhangs'); out.append(A); row = lambda sg, z, y0, d=5.2, yk=15.6: (z, y0, max(hx(z, 16)+.3, B.out(sg, z)-d), yk)
    B.flare(A, 1, [row(1, z, y) for z, y in ((-89.6, 6.2), (-80, 5.6), (-62, 5.2), (-44, 5.0), (-26, 5.0), (-8, 4.8), (8, 4.6), (20, 4.4), (30, 4.2), (42, 4.2), (54, 4.4), (60, 4.8), (66, 5.8), (72, 7.2), (78, 9.4), (84, 13.0), (87.4, 15.0))]); B.flare(A, 1, [row(1, z, y) for z, y in ((-128.0, 13.8), (-125.4, 10.4), (-121.6, 8.0), (-118.0, 6.6))])
    for r in (((40.4, 5.2), (52, 5.4), (62, 5.8), (68, 7.2), (74, 9.0), (80, 11.8), (86.4, 15.0)), ((-6.0, 5.0), (3, 5.0), (12.0, 5.0)), ((-84.6, 6.2), (-74, 5.6), (-60, 5.2), (-46, 5.0), (-34.4, 5.0)), ((-141, 8.6), (-134, 8.2), (-126, 7.6), (-117, 7.0), (-113.2, 6.8))): B.flare(A, -1, [row(-1, z, y) for z, y in r])
    # the row of tall vents and doors let into the plating under her island
    for z in (-36.8, -47.2, -58.0, -69.6, -82.4): x = lerp(hx(z, 5), B.out(-1, z)-5.2, .5); A.box(.5, .9, 1.3, -(B.out(-1, z)-5.1), 16.4, z, .04, 'grey')


# ---- where her launchers and her Phalanxes stand -------------------------------------------------------------------------------------------------------------------------------------------------
def sponsons(out):
    A = P('Sponsons'); out.append(A); pr = lambda x, lo: [(0, lo), (x*.7, lo+.9), (x-1.0, SP-2.3), (x-.1, SP-1.0), (x, SP)]
    B.sponson(A, 1, [(92.0, pr(21.6, 10.6)), (94.4, pr(27.4, 9.4)), (100, pr(27.9, 9.0)), (106, pr(26.4, 9.4)), (109.4, pr(23.2, 10.6)), (111.6, [(0, 12.6), (16.4, 12.9), (16.8, 13.8), (17.2, 14.6), (17.4, SP)])], SP)
    B.sponson(A, -1, [(92.4, pr(21.6, 10.6)), (94.8, pr(26.6, 9.4)), (100, pr(27.2, 9.0)), (106, pr(25.4, 9.4)), (110, pr(23.0, 10.6)), (112.4, [(0, 12.6), (16.4, 12.9), (16.8, 13.8), (17.2, 14.6), (17.4, SP)])], SP)
    B.sponson(A, 1, [(-150.4, pr(22.6, 9.8)), (-147, pr(25.0, 9.2)), (-141, pr(25.4, 9.0)), (-136.4, pr(24.6, 9.4)), (-133.6, [(0, 12.4), (19.8, 12.7), (20.2, 13.6), (20.8, 14.6), (21.2, SP)])], SP); B.sponson(A, -1, [(-161.4, pr(27.4, 10.2)), (-159, pr(29.8, 9.6)), (-152, pr(30.0, 9.2)), (-146.8, pr(29.6, 9.2)), (-143.2, pr(28.4, 9.6))], SP)
    y = 12.35; B.sponson(A, 1, [(-162.2, [(0, 8.6), (17.6, 9.0), (20.6, 10.6), (21.4, 11.4), (21.6, y)]), (-157, [(0, 8.4), (17.6, 8.8), (20.8, 10.4), (21.7, 11.4), (21.9, y)]), (-153.6, [(0, 9.4), (17.6, 9.8), (18.6, 10.8), (19.4, 11.6), (19.6, y)])], y)
    for (x, y, z, _) in CI+NS+RM: A.lathe([(1.62, -.1), (1.62, .0), (1.5, .04), (0, .04)], x, y-.06, z, 'y', 40, 'grey')
    for sg, z0, x0 in ((1, 107.4, 19.6), (-1, 109.0, 18.8), (1, -138.4, 21.4), (-1, -145.6, 26.6)): mushroom(A, sg*x0, SP, z0, .34, .8); ready_box(A, sg*(x0+1.6), SP, z0, 1.2, .85, .55, sg*pi/2); hosereel(A, sg*(x0+.2), SP, z0-1.6, sg*pi/2, .4, .6)
    for sg, x, z in ((1, 17.9, 96.4), (-1, 17.9, 96.6)): A.stairs((sg*(x+1.4), SP, z), (sg*(x+.2), FD-.1, z), .72)
    # the directors that light her targets for the Sea Sparrow, each on a post beside its launcher
    for x, z, a in ((22.6, 108.0, .6), (-22.0, 108.8, -.6), (23.4, -138.0, 2.2), (-28.6, -146.6, -2.2)): twin_dish(A, x, SP, z, a)


def twin_dish(p, x, y, z, yaw):
    """The Sea Sparrow's Mk 95: two round dishes side by side on a yoke over a tall post."""
    p.lathe([(.5, 0), (.5, .08), (.34, .16), (.3, 1.7), (.46, 1.78), (.46, 1.94), (0, 1.94)], x, y, z, 'y', 26, 'grey')
    with p.at(T(x, y+1.9, z) @ RY(yaw)):
        p.box(1.3, .2, .6, 0, .1, 0, .03, 'grey'); [p.side([(-.24, .1), (.24, .1), (.12, .9), (-.12, .9)], .1, q*.62, mat='grey') for q in (-1, 1)]
        with p.at(T(0, .78, 0) @ RX(-.25)): p.box(1.06, .5, .5, 0, 0, 0, .04, 'grey'); [(p.lathe([(0, .2)]+[(.52*t, .2+.2*t*t) for t in (.4, .7, 1)]+[(.55, .4), (.55, .48)]+[(.52*t, .28+.2*t*t) for t in (1, .7, .4)]+[(0, .28)], q*.6, 0, 0, 'z', 26, 'grey'), p.rod((q*.6, 0, .28), (q*.6, 0, .8), .03, 6, 'dark')) for q in (-1, 1)]


# ---- the walk under her edge ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def walks(out):
    A = P('Edge_Walks'); out.append(A); C = P('Rafts'); out.append(C)
    for sg, a, b, seed in ((1, -89.4, -52, 1), (1, -48, -8, 2), (1, -4, 24, 3), (1, 30.4, 53.6, 4), (1, -164, -152, 5), (-1, -84.2, -35, 6), (-1, -5.6, 11.6, 7), (-1, 40.8, 63.6, 8), (-1, -140.6, -117.6, 9), (1, 113, 132, 10), (-1, 114, 132, 11)): B.walk(A, sg, a, b, seed=seed)
    for sg, a, b in ((1, -86, -64), (1, -44, -26), (1, -20, -12), (1, 2, 16), (-1, -83, -52), (-1, -50, -38), (-1, 43, 62), (-1, -138, -122)): B.rafts(C, sg, a, b)
    for sg, a, b in ((1, -132, -119), (1, 62, 84), (-1, 69, 84), (1, 134, 158), (-1, 134, 158), (1, 57.8, 62)): B.nets(A, sg, a, b, 1 if a >= 62 else 0)
    # the sight her pilots land by, on its own stage off her port side; the officer's platform aft of it
    z = -22.0; x = B.out(1, z)+2.4; y = FD-1.6; deck_plate(A, [(x-2.0, z-3.4), (x-2.0, z+3.4), (x+1.8, z+3.4), (x+1.8, z-3.4)][::-1], y, .14); lines_on(A, [(x+1.7, z-3.3), (x+1.7, z+3.3)], y, h=1.0, every=1.5); [knee(A, (B.out(1, z+e)-.4, z+e), (x+1.7, z+e), y-.14, 1.6, .07, True) for e in (-2.8, 0, 2.8)]
    A.box(.5, 2.4, 1.0, x, y+1.5, z, .05, 'grey'); [A.cyl(.17, .06, x, y+.75+.31*k, z-.52, 'z', 14, .01, 'glass') for k in range(6)]; [A.box(.3, .4, 2.0, x, y+1.5, z+q*1.7, .03, 'grey') for q in (-1, 1)]; [A.cyl(.1, .05, x, y+1.5, z+q*(.95+.36*k), '-z', 10, .01, 'glass') for q in (-1, 1) for k in range(5)]; A.beam((x, y+.1, z), (x, y+.5, z), .5, .8, 'grey')
    z = -108-9.8-1.6; x = B.out(1, -119.6)+.6; y = FD-1.1; deck_plate(A, [(x-1.4, z-3.2), (x-1.4, z+3.2), (x+2.4, z+3.2), (x+2.4, z-3.2)][::-1], y, .14, 'dark'); A.wall([(x+2.3, z-3.1), (x+2.3, z+3.1)], y, y+.9, .06); A.box(.9, 1.1, .5, x+.6, y+.55, z+2.7, .04, 'grey'); [knee(A, (x-1.2, z+e), (x+2.3, z+e), y-.14, 1.4, .07) for e in (-2.4, 0, 2.4)]
    for sg, z in ((1, 150), (1, 138), (1, 126), (1, 116), (-1, 152), (-1, 140), (-1, 128), (-1, 117), (1, -134), (-1, -124)): x = sg*(B.out(sg, z)+.95); A.box(.6, .5, .6, x, FD-.75, z, .04, 'grey'); A.lathe([(.13, 0), (.13, .5), (.07, .62), (.055, 5.4), (.022, 10.6), (0, 10.6)], x+sg*.3, FD-.6, z, 'y', 8, 'rail')


def side_(out):
    F = P('Hull_Fittings'); out.append(F); number(F, L, '68', 128.0, 10.6, 4.8, lift=.04); number(F, L, '68', -146.0, 6.0, 2.6, lift=.04); F.tube([(0, v, L.z(L.stem((v-L.base)/FT))+.03) for v in [lerp(-6, 17.6, i/50) for i in range(51)]], .16, 8, 'hull')
    for sg in (1, -1):
        for v, a, b in ((HY-.6, -150, 118), (13.4, 60, 140), (2.6, -140, 100)): F.tube([(sg*(hx(z, v)+.006), v, z) for z in [lerp(a, b, i/90) for i in range(91)]], .03, 4, 'grey')
        zc, yc = 141.0, 12.6; B_ = lambda fn: _on(F, sg, zc, yc, fn)
        B_(lambda: (F.lathe([(1.5, -.2), (1.5, .1), (1.2, .18), (1.05, .04), (0, .04)], 0, .9, 0, 'z', 32, 'grey'), F.beam((0, 1.2, .3), (0, -1.9, .4), .44, .36, 'dark'), F.beam((-1.3, -1.9, .42), (1.3, -1.9, .42), .66, .56, 'dark'), [F.loft([[(q*1.0-.34, -1.9, .2), (q*1.0+.34, -1.9, .2), (q*1.0+.34, -1.9, .66), (q*1.0-.34, -1.9, .66)], [(q*1.26-.1, .6, .24), (q*1.26+.1, .6, .24), (q*1.26+.1, .6, .36), (q*1.26-.1, .6, .36)]], 'dark') for q in (-1, 1)]))
        for z in [lerp(-140, 118, i/26) for i in range(27)]:
            if any(b[0] == sg and b[1]-1 < z < b[2]+1 for b in BAYS) or any(l[0]*sg > 0 and abs(z-l[1]) < 14 for l in LFT): continue
            _on(F, sg, z, 5.6 if int(z) % 2 else 3.4, lambda: F.port(0, 0, .004, 0, .17))
        for z in (108, 52, 0, -48, -124): _steps(F, sg, z)

    fantail(F)


def _on(F, sg, z, v, fn):
    x = hx(z, v); dz = hx(z+.2, v)-hx(z-.2, v); dy = hx(z, v+.12)-hx(z, v-.12)
    with F.at(T(sg*x, v, z) @ RY(sg*(pi/2+math.atan2(dz, .4))) @ RX(math.atan2(dy, .24))): fn()
def _steps(F, sg, z):
    v = 1.2
    while v < 4.6: x = hx(z, v); F.tube([(sg*(x-.02), v, z-.22), (sg*(x+.13), v, z-.22), (sg*(x+.13), v, z+.22), (sg*(x-.02), v, z+.22)], .02, 4, 'rail'); v += .38


def fantail(F):
    """What hangs on her stern: a walk across it over her mooring deck, the bar of drop lights her pilots line up on, doors, scuttles, ladders, a light's stage, pipes."""
    Z = lambda y: L.z(L.stern((y-L.base)/FT)); y = 13.0; z = Z(y); o = [(10.4, z+.1), (10.4, z-1.35), (-10.4, z-1.35), (-10.4, z+.1)]; deck_plate(F, o, y, .12); lines_on(F, [(10.35, z), (10.35, z-1.3), (-10.35, z-1.3), (-10.35, z)], y, h=1.05, every=1.5); [knee(F, (x, z+.05), (x, z-1.3), y-.12, 1.1, .07, True) for x in [lerp(-10, 10, i/8) for i in range(9)]]
    back = lambda x, v: T(x, v, Z(v)-.02) @ RY(pi); [put(F, back(x, y+.12), P.door, 0, 0, 0, 'z+', .85, 1.85) for x in (-8.6, -3.2, 4.4, 9.0)]; [put(F, back(x, y+1.0), THINGS[k][0]) for x, k in ((-6.6, 'jbox'), (-1.4, 'hose'), (2.4, 'stow'), (6.6, 'pipes'))]; hosereel(F, 7.6, y, z-.6, pi, .36, .5)
    F.box(.7, 6.4, .5, 0, 13.2, Z(13.2)-1.62, .05, 'grey'); [F.cyl(.13, .06, 0, 10.5+.5*i, Z(13.2)-1.88, '-z', 12, .01, 'glass') for i in range(12)]; [F.beam((0, v, Z(v)), (0, v, Z(13.2)-1.5), .16, .2, 'grey') for v in (10.6, 13.0, 15.9)]
    for x in (-13.2, 13.2): F.rungs(x, 2.0, 15.6, Z(9)-.02, 'z-', .44, .36, .16) if abs(Z(15)-Z(2)) < .4 else F.tube([(x, v, Z(v)-.1) for v in [lerp(5.8, 16.2, i/20) for i in range(21)]], .05, 5, 'grey')
    for v in (3.6, 5.6): F.tube([(x, v, Z(v)-.012) for x in [lerp(-13, 13, i/40) for i in range(41)]], .03, 4, 'grey')
    for x in (-11.4, -7.6, -3.8, 0, 3.8, 7.6, 11.4): put(F, back(x, 4.6), P.port, 0, 0, .02, 0, .17)
    for x in (-11.6, 11.6): F.box(1.2, .9, .16, x, 14.8, Z(14.8)-.06, .03, 'grey'); [F.beam((x-.5, 14.5+.16*i, Z(14.6)-.16), (x+.5, 14.5+.16*i, Z(14.6)-.16), .05, .03, 'dark') for i in range(5)]


# ---- her island ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
P0 = [(-29.2, -66.8), (-27.4, -51.5), (-27.4, -40.3), (-34.2, -40.3), (-34.2, -66.8)]
P1 = [(-29.0, -64.9), (-27.4, -51.5), (-27.4, -39.2), (-34.2, -39.2), (-34.2, -64.9)]
FW = {1: [(-27.4, -46.2), (-25.5, -45.4), (-24.6, -44.4), (-24.6, -39.9), (-25.5, -38.9), (-35.3, -38.9), (-36.2, -39.8), (-36.2, -46.2)],
      2: [(-27.4, -46.6), (-25.7, -45.9), (-24.8, -45.0), (-24.8, -39.7), (-25.7, -38.7), (-36.3, -38.7), (-37.2, -39.6), (-37.2, -45.4), (-36.4, -46.6)],
      3: [(-27.4, -47.6), (-25.2, -47.0), (-24.3, -46.1), (-24.3, -39.4), (-25.2, -38.5), (-29.8, -38.5), (-30.7, -39.4), (-30.7, -47.6)]}


def island_base(out):
    A = P('Island'); out.append(A); F = block_(A, P0, FD, I1, 5, doors=((0, 2.2), (0, 8.0), (1, 3.0), (1, 8.6), (2, 1.6), (3, 6.0), (3, 20.4), (4, 1.5)), share=.45, gap=1.2, plates=2.7, laps=(3.1, 6.2), roof=False)
    # her number, great and white, on both sides of it; the bay doors aft; a ladder of rungs up each corner
    W = F[0]; flat_number(A, W.frame(9.2, 5.5, 1, .04), '68', 5.4, .95); W = F[3]; flat_number(A, W.frame(10.6, 5.5, 1, .04), '68', 5.4, .95); [F[i].put(t, 0, lambda p: p.rungs(0, .4, 9.2, 0, 'z+', .42, .33, .12), w=.5) for i, t in ((0, 1.0), (1, 10.4), (3, 24.8))]
    for i in range(3): F[4].put(2.2+1.2*i if 0 else 1.0+1.25*i, 3.4, lambda p: louvre(p, 1.0, 1.5, 9))
    [F[0].put(t, 7.6, louvre, 1.6, 1.1, 7, w=1.8) for t in (3.6, 13.6)]; [F[3].put(t, 7.4, louvre, 1.8, 1.2, 8, w=2.0) for t in (4.0, 16.6, 21.0)]
    # the round-fronted lobby at its inboard fore corner, the stage out before it with two domes on it
    o = [(-27.7, -43.5)]+[(-25.9+1.5*math.sin(a)+.0, -42.0-1.5*math.cos(a)) for a in [pi*k/14 for k in range(15)]]+[(-27.7, -40.45)]; A.prism(o, 26.2, I1-.05, 'grey', bottom=True); deck_plate(A, outset_(o, .5), 26.3, .12); [A.tube([(x, y, z) for x, z in o[1:-1]], .03, 4, 'grey') for y in (27.4, 28.5)]; [knee(A, (-27.4, z), (-24.6, z), 26.18, 1.7, .08, True) for z in (-43.0, -42.0, -41.0)]
    o = [(-26.6, -40.3), (-26.6, -35.8), (-34.4, -35.8), (-34.4, -40.3)]; deck_plate(A, o, 25.9, .14); lines_on(A, [(x*.998, z) for x, z in o], 25.9, h=1.05, every=1.4); [knee(A, (x, -40.35), (x, -36.0), 25.76, 2.9, .09, True) for x in (-27.4, -30.5, -33.6)]; dome(A, -32.8, 25.9, -37.8, 1.02, .5); dome(A, -28.2, 25.9, -37.8, .8, .45); A.box(.8, 1.4, .8, -30.6, 26.6, -39.7, .04, 'grey')
    # two stages at its after inboard corner, a landing radar's dish on each
    for y in (24.6, 28.0): o = [(-29.3, -67.0), (-27.6, -67.0), (-27.0, -67.8), (-27.0, -69.6), (-30.2, -69.6), (-30.2, -67.0)]; deck_plate(A, o[::-1], y, .1); lines_on(A, [(x, z) for x, z in o[1:5]][::-1], y, h=1.0, every=1.2); knee(A, (-29.4, -66.9), (-28.4, -69.4), y-.1, 1.4, .07, True); spn46(A, -28.4, y, -68.5, pi-.2)
    # what stands on her deck round its foot
    [A.box(.9, 1.0, 1.6, -26.7, FD+.5, z, .05, 'grey') for z in (-43.4, -47.4)]; [A.lathe([(0, 0), (.17, 0), (.18, .05), (.18, 1.1), (.1, 1.25), (0, 1.32)], -26.95, FD, z, 'y', 12, 'red') for z in (-49.2, -49.6)]


def spn46(p, x, y, z, yaw):
    """The landing radar's dish: a deep round bowl on a yoke and a square post."""
    p.lathe([(.34, 0), (.34, .06), (.26, .1), (.24, .8), (.36, .86), (.36, 1.0), (0, 1.0)], x, y, z, 'y', 22, 'grey')
    with p.at(T(x, y+1.0, z) @ RY(yaw)):
        p.box(.9, .12, .5, 0, .06, 0, .02, 'grey'); [p.side([(-.18, .1), (.18, .1), (.1, .8), (-.1, .8)], .08, q*.42, mat='grey') for q in (-1, 1)]; d = lambda t: .1+.3*t*t; r = .66
        with p.at(T(0, .7, 0)): p.lathe([(0, d(0)-.05)]+[(r*t, d(t)-.05) for t in (.4, .7, .97)]+[(r+.02, d(1)-.02), (r+.02, d(1)+.03)]+[(r*t, d(t)) for t in (1, .7, .4)]+[(0, d(0))], seg=30, mat='grey'); p.box(.6, .5, .5, 0, 0, -.16, .04, 'grey'); [p.rod((r*.8*math.cos(a), r*.8*math.sin(a), d(.8)), (0, 0, 1.0), .014, 4, 'rail') for a in (pi/2, pi/2+2.1, pi/2-2.1)]; p.lathe([(0, .92), (.06, .92), (.06, 1.08), (0, 1.08)], seg=10, mat='dark')


def glazed(p, poly, y0, y1, walls, sill, h, seed, step=.92, doors=()):
    """One of her bridges: a house on `poly` with a band of windows round the walls named, from its first to its last."""
    n = len(poly); a, b = walls; run = [poly[i % n] for i in range(a, b+2)]; rest = [poly[i % n] for i in range(b+1, a+n+1)]; p.prism(poly, y0-.05, sill, 'grey', top=False, bottom=False); p.prism(poly, sill+h, y1-.08, 'grey', top=False, bottom=False); framed(p, Line(run), sill, h, step, mull=.1, visor=.26, wipe=2); p.wall(rest, sill-.02, sill+h+.02, .05)
    c = outset_(poly, -.12); p.prism(c, y0+.03, y0+.05, 'dark', bottom=False)
    for i in range(n):
        q, r = poly[i], poly[(i+1) % n]
        if math.dist(q, r) < .9: continue
        W = Face(p, (q[0], y0, q[1]), (r[0], y0, r[1]), (q[0], sill-.05, q[1]), (r[0], sill-.05, r[1]), sides=(1,)); W.plates(1.5); [W.door(t) for k, t in doors if k == i and False]


def island_fore(out):
    A = P('Island_Fore'); out.append(A)
    block_(A, [(-29.0, -64.9), (-27.4, -51.5), (-27.4, -46.1), (-34.2, -46.1), (-34.2, -64.9)], I1, I3+.1, 21, doors=((0, 3.0), (1, 2.6), (3, 9.0), (3, 18.0), (4, 2.4)), share=.55, gap=.8, plates=2.4, laps=(I2-I1,), roof=False)
    block_(A, [(-29.0, -64.9), (-27.4, -51.5), (-27.4, -47.4), (-30.5, -47.4), (-30.5, -39.2), (-34.2, -39.2), (-34.2, -64.9)], I3, I4, 27, doors=((0, 6.0), (1, 2.0), (5, 7.0), (5, 17.0)), share=.5, gap=.8, plates=2.4)
    deck_plate(A, outset_(FW[1], .1), I1, .14); glazed(A, FW[1], I1, I2, (1, 6), I1+1.35, .95, 31); deck_plate(A, outset_(FW[2], .35), I2, .15); glazed(A, FW[2], I2, I3, (0, 7), I2+1.25, 1.0, 33); deck_plate(A, outset_(FW[3], .3), I3, .15)
    # her flying control: its glass leaning out, tall, all along the inboard side
    c = FW[3]; lo, hi = c[0:6], outset_(c, .55)[0:6]; A.prism(c, I3-.05, I3+.95, 'grey', top=False, bottom=False); y0, y1 = I3+.95, I3+2.45
    for a, b, d, e in zip(lo, lo[1:], hi, hi[1:]):
        m = max(1, round(math.dist(a, b)/1.15)); A0, B0, A1, B1 = Vector((a[0], y0, a[1])), Vector((b[0], y0, b[1])), Vector((d[0], y1, d[1])), Vector((e[0], y1, e[1])); nn = (A1-A0).cross(B0-A0).normalized(); nn = nn if nn.dot(Vector((a[0]+b[0], 0, a[1]+b[1]))/2-Vector((-28, 0, -43))) > 0 else -nn
        for k in range(m): q = [tuple(A0.lerp(B0, k/m)), tuple(A0.lerp(B0, (k+1)/m)), tuple(A1.lerp(B1, (k+1)/m)), tuple(A1.lerp(B1, k/m))]; A.add(q, [(0, 1, 2, 3)], 'glass'); A.add([tuple(Vector(v)-nn*.03) for v in q], [(3, 2, 1, 0)], 'grey'); A.tube([tuple(Vector(v)+nn*.01) for v in q], .05, 5, 'grey', closed=True)
    A.wall([c[5], c[6], c[7], c[0]], y0-.02, y1+.05, .06); r_ = outset_(c, .75); A.prism(r_, y1-.02, I4+.05, 'grey', top=False); deck_plate(A, outset_(c, .85), I4+.1, .14)
    # round tower outboard of the navigating bridge, a sight's stage
    A.lathe([(1.35, 0), (1.35, 2.6), (1.5, 2.7), (1.5, 2.85), (0, 2.85)], -38.0, I2+.1, -40.2, 'y', 34, 'grey'); [A.tube([(-38.0+1.36*math.cos(t), y, -40.2+1.36*math.sin(t)) for t in [2*pi*i/30 for i in range(30)]], .03, 4, 'grey', closed=True) for y in (I2+1.0, I2+1.9)]; [A.port(-38.0+1.35*math.cos(t), I2+1.5, -40.2+1.35*math.sin(t), pi/2-t, .15) for t in (pi/2, pi/2+.8, pi, pi+.7)] if 0 else None
    deck_plate(A, [(-36.4, -46.8), (-36.4, -42.0), (-40.0, -42.0), (-40.0, -46.8)], I2, .14); lines_on(A, [(-37.3, -46.7), (-39.9, -46.7), (-39.9, -42.1), (-39.3, -42.1)][::-1], I2, h=1.05, every=1.2); dome(A, -38.6, I2, -45.0, .74, .5); knee(A, (-36.2, -44.4), (-39.8, -44.4), I2-.14, 2.4, .09, True); knee(A, (-36.2, -46.2), (-39.8, -46.2), I2-.14, 2.4, .09, True)
    # the open galleries along both sides and aft, one over another
    for y in (I1, I2, I3): gallery_(A, [(-29.0, -64.9), (-27.4, -51.5), (-27.4, -47.2)], y, 1.25)
    for y, za in ((I1, -46.2), (I3, -39.4)): gallery_(A, [(-34.2, za), (-34.2, -64.9)], y, 1.45)
    for y in (I1, I2): gallery_(A, [(-34.2, -64.9), (-29.0, -64.9)], y, 2.0)
    [A.stairs((-28.2, a, -50.4), (-28.2, b, -53.6), .6) for a, b in ()]; slq = [(A.box(.3, 1.0, 1.0, -36.2-1.0, I2+1.3, z, .04, 'grey')) for z in ()]
    for x, z in ((-27.0, -67.0), (-34.6, -67.0)): A.box(.9, 1.1, .9, x-.0, I2+.55, z+.4, .04, 'grey') if 0 else None
    lines_on(A, [(-34.2, -47.6), (-36.9, -46.4)], I3, h=1.0, every=1.4) if 0 else None; q = outset_(FW[2], .25); lines_on(A, [(-30.9, -38.5), (-36.4, -38.5), (-37.4, -39.5), (-37.4, -45.5), (-36.5, -46.8), (-34.4, -46.8)], I3, h=1.05, every=1.3)
    pelorus(A, -34.6, I3, -40.4); signal12(A, -36.4, I3, -42.4, -pi/2, 1.25); big_glasses(A, -33.0, I3, -39.6, 0); flagbag(A, -35.6, I3, -45.0, 1.4)
    for sg in (0,): LAMPS.append((-36.2, I3, -44.0, -1))


def island_top(out):
    """What stands on her island's roof: rails, domes, the SPS-48 on its drum, a small house, whips."""
    A = P('Island_Roof'); out.append(A); lines_on(A, [(-28.9, -64.6), (-27.6, -51.4), (-27.6, -47.9)], I4, h=1.05, every=1.4); lines_on(A, [(-31.0, -39.3), (-34.0, -39.3), (-34.0, -64.6), (-28.9, -64.6)], I4, h=1.05, every=1.4); lines_on(A, [(-27.6, -48.2), (-24.4, -47.4), (-23.6, -46.2), (-23.6, -39.2), (-24.9, -37.8), (-30.2, -37.8)], I4+.1, h=1.05, every=1.4)
    dome(A, -26.6, I4+.1, -41.0, 1.35, .6); dome(A, -28.6, I4+.1, -44.9, .72, .5); block_(A, [(-28.8, -53.4), (-28.8, -46.9), (-33.6, -46.9), (-33.6, -53.4)], I4, I4+2.5, 41, doors=((0, 1.2), (2, 5.0)), share=.6, gap=.4, plates=1.6); A.lathe([(1.5, 0), (1.5, 1.3), (1.7, 1.42), (1.7, 1.54), (0, 1.54)], -31.2, I4+2.5, -49.4, 'y', 36, 'grey'); sps48(A, -31.2, I4+4.04, -49.4, .35)
    lines_on(A, [(-28.9, -53.2), (-28.9, -47.0), (-33.5, -47.0), (-33.5, -53.2)], I4+2.5, h=1.0, every=1.2); um.dish25(A, -32.9, I4+.05, -41.4, -.4, .74); A.box(1.4, 1.0, 1.0, -31.0, I4+.5, -40.6, .05, 'grey'); [mushroom(A, x, I4, z, .3, .8) for x, z in ((-33.2, -44.6), (-29.4, -61.2), (-33.2, -62.4))]
    for x, z in ((-28.2, -55.2), (-33.8, -45.8), (-33.8, -55.4), (-29.6, -64.2), (-33.8, -64.2)): um.whip(A, x, I4, z, 8.4, ((x+31.2)*.18, .1))
    for x, z in ((-29.9, -62.6), (-32.8, -60.4)): spn46(A, x, I4+.1, z, pi+.2)
    A.box(1.6, 1.4, 1.2, -31.6, I4+.7, -62.8, .05, 'grey'); [A.lathe([(.3, 0), (.34, .1), (.34, .9), (.2, 1.1), (0, 1.12)], x, I4, -60.6, 'y', 18, 'grey') for x in (-30.4,)]


def mast(out):
    A = P('Island_Mast'); out.append(A); x, z = -31.4, -57.4; yt = 56.4; w0, w1 = 1.15, .7; ring = lambda y, w: [(x+a*w, y, z+b*w) for a, b in ((1, -.8), (1, .8), (.8, 1), (-.8, 1), (-1, .8), (-1, -.8), (-.8, -1), (.8, -1))]; n = 9; A.loft([ring(lerp(I4-.05, yt, i/n), lerp(w0, w1, i/n)) for i in range(n+1)], 'grey'); [A.tube(ring(lerp(I4, yt, i/n), lerp(w0, w1, i/n)*1.02), .03, 4, 'grey', closed=True) for i in range(1, n)]
    A.lathe([(1.9, 0), (1.9, .1), (1.2, .5), (1.2, .9)], x, I4, z, 'y', 32, 'grey') if 0 else None; A.rungs(x, I4+.4, yt-.3, z-1.1, 'z-', .44, .36, .2)
    def stage(y, hw, a, b, box=()):
        o = [(x+hw, z-a), (x+hw, z+b), (x-hw, z+b), (x-hw, z-a)]; deck_plate(A, o, y, .1, 'dark'); lines_on(A, [(p_*1.0+(x-p_)*.03, q) for p_, q in o]+[(o[0][0]-.05, o[0][1])], y, h=1.0, every=1.2); [knee(A, (x+q*.8, z), (x+q*hw*.95, z), y-.1, 1.4, .07, True) for q in (-1, 1)]; [knee(A, (x, z+q*.8), (x, z+c*q*.95), y-.1, 1.4, .07, True) for q, c in ((1, b), (-1, a)) if c > 1.3]; [A.box(w, h, l, x+dx, y+h/2, z+dz, .04, 'grey') for dx, dz, w, h, l in box]
    stage(43.6, 1.9, 1.8, 2.8, ((1.2, 1.9, .7, 1.0, .8), (-1.2, 1.9, .7, .8, .8))); um.sps67(A, x, 43.6, z+1.9, .4, 2.6); stage(48.2, 2.2, 2.2, 2.2, ((1.6, 1.5, .7, 1.0, .7), (-1.6, 1.5, .7, 1.0, .7), (1.6, -1.5, .6, .9, .6), (-1.6, -1.5, .6, .9, .6))); stage(52.8, 1.7, 1.7, 1.7, ((1.2, 1.1, .5, .8, .5), (-1.2, -1.1, .5, .8, .5)))
    for y, w in ((45.6, 5.4), (50.6, 6.4), (54.6, 4.2)):
        [A.beam((x, y, z-.2), (x+s*w, y+.25, z-.2), .22, .3, 'grey') for s in (1, -1)]; [A.rod((x+s*w*.6, y+.1, z-.2), (x+s*.7, y-1.8, z-.2), .07, 6, 'grey') for s in (1, -1)]
        for s in (1, -1):
            for k in (.38, .58, .78, .97): A.lathe([(.06, -.7 if k == .58 else -.1), (.06, .5), (.13, .56), (.13, 1.1), (.07, 1.18), (0, 1.2)], x+s*w*k, y+.25*k+.05, z-.2, 'y', 10, 'dark' if k == .78 else 'grey')
            A.rod((x+s*w*.97, y+.3, z-.2), (x+s*w*.97, y+3.2, z-.3), .03, 5, 'rail')
    A.lathe([(.7, -.05), (.9, .02), (.9, .14), (.4, .2), (.4, 1.3), (.95, 1.42), (.95, 1.56), (.8, 1.6), (.8, 2.7), (.66, 2.9), (0, 2.95)], x, yt, z, 'y', 30, 'grey'); A.rod((x, yt+2.9, z), (x, yt+6.0, z), .06, 6, 'grey'); A.lathe([(.13, 0), (.18, .1), (.18, .4), (0, .46)], x, yt+6.0, z, 'y', 12, 'glass')
    w = P('Halyards'); out.append(w); [wire(w, (x+s*6.4*k, 50.5, z-.2), (x+s*(1.6+1.6*k), I4+1.0, z-1.4-k), .1) for s in (1, -1) for k in (.5, .7, .9)]


def tower(out):
    """The second tower abaft her island: a tall square trunk, stages up its after face, the SPS-49 on its head, a great dome out on a bracket."""
    A = P('Radar_Tower'); out.append(A); x0, x1, z0, z1 = -36.0, -32.4, -79.6, -76.0; po_ = [(x1, z0), (x1, z1), (x0, z1), (x0, z0)]; F = block_(A, po_, FD, 35.4, 51, doors=((0, 1.8),), share=.35, gap=1.0, plates=1.8, laps=(3.4, 6.8, 10.2), roof=False); F[3].ladder(.5) if 0 else None; F[1].ladder(.7); xm, zm = (x0+x1)/2, (z0+z1)/2
    ring = lambda y, w: [(xm+a*w, y, zm+b*w) for a, b in ((1, -1), (1, 1), (-1, 1), (-1, -1))]; deck_plate(A, outset_(po_, 1.1), 35.4, .14); lines_on(A, (lambda o: o+[o[0]])(outset_(po_, 1.0)), 35.4, h=1.05, every=1.4); [knee(A, (xm+a*1.75, zm+b*1.75), (xm+a*2.75, zm+b*2.75), 35.26, 1.2, .07, True) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1))]
    A.loft([ring(35.4, 1.55), ring(38.6, .85), ring(39.6, .8)], 'grey'); o = [(xm+a*2.3, zm+b*2.3) for a, b in ((1, -1), (1, 1), (-1, 1), (-1, -1))]; deck_plate(A, o, 39.7, .14, 'dark'); lines_on(A, [(xm+(p_-xm)*.96, zm+(q-zm)*.96) for p_, q in o+[o[0]]], 39.7, h=1.05, every=1.3); [A.beam((xm+a*.7, 37.4, zm+b*.7), (xm+a*2.1, 39.6, zm+b*2.1), .12, .12, 'grey') for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1))]; sps49(A, xm, 39.7, zm, .5)
    for y in (23.4, 26.4, 32.4): deck_plate(A, [(x1-.1, z0-1.7), (x1-.1, z0), (x0+.1, z0), (x0+.1, z0-1.7)], y, .1); lines_on(A, [(x1-.15, z0-.1), (x1-.15, z0-1.6), (x0+.15, z0-1.6), (x0+.15, z0-.1)], y, h=1.0, every=1.2); [knee(A, (x, z0), (x, z0-1.6), y-.1, 1.1, .06, True) for x in (x0+.6, x1-.6)]; spn46(A, xm+.6, y, z0-.95, pi) if y != 26.4 else A.box(1.2, 1.1, .7, xm, y+.55, z0-.8, .04, 'grey')
    y = 27.0+2.2; o = [(xm+1.9, z0-5.8), (xm+1.9, z0), (xm-1.9, z0), (xm-1.9, z0-5.8)]; deck_plate(A, o, y, .16); lines_on(A, [(o[1][0]-.06, z0-.1), (o[0][0]-.06, o[0][1]+.06), (o[3][0]+.06, o[3][1]+.06), (o[2][0]+.06, z0-.1)], y, h=1.05, every=1.4); [knee(A, (xm+s*1.4, z0), (xm+s*1.4, z0-5.6), y-.16, 3.0, .1, True) for s in (-1, 1)]; dome(A, xm, y, z0-3.6, 1.5, .5)
    [um.whip(A, xm+s*2.6, 35.4, zm-2.4, 7.6, (s*.6, -.3)) for s in (1, -1)]


def deck_gear(out):
    """What is parked in the lee of her island: two tow tractors and the crash crew's truck."""
    A = P('Deck_Tractors'); out.append(A)
    for x, z, a in ((-31.0, -71.2, .0), (-33.2, -71.6, .0)):
        with A.at(T(x, FD, z) @ RY(a)): A.box(1.7, .5, 3.0, 0, .62, 0, .08, 'yellow'); A.box(1.5, .3, 1.1, 0, .98, .85, .06, 'yellow'); A.box(1.0, .5, .5, 0, 1.05, -.4, .06, 'dark'); [A.lathe([(0, -.16), (.34, -.16), (.38, -.1), (.38, .1), (.34, .16), (0, .16)], q*.72, .38, e, 'x', 18, 'dark') for q in (-1, 1) for e in (-1.0, 1.0)]; A.beam((0, .9, .3), (0, 1.35, -.02), .05, .05, 'dark'); A.handwheel(.2, 0, 1.38, 0, ax='y', mat='dark', knob=False)
