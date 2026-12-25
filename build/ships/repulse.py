"""Steel Currents: Naval Battles. HMS Repulse as she was in December 1941, when she sailed with Force Z: six 15-inch in three
twins, three triple 4-inch, six single high-angle 4-inch, three eight-barrelled pom-poms, four quadruple half-inch guns and
eight Oerlikons; her tripod and its tops, her armoured conning tower, two unequal funnels, the hangars either side of the
after one and the catapult laid across her.

*Measured* off her own profile as fitted, Portsmouth Dockyard, July 1936 (National Maritime Museum, Greenwich), and a plan
and side views of her in colour as she was in 1941. *Looked at* for what those leave out: exploded views of a kit of her,
for the shapes of her decks and houses. *Shared* with her sister, whose hull hers was (renown_lines.py, renown.py): her
lines, her forecastle's gear, her barbettes and what is below her water. Her guns are her navy's (royalnavy.py). Metres: z from her
middle, y from her waterline. Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
import renown as RN
from renown import L, STATIONS, STERN, ZB, FR, K_, MD, ME, SH, on, DR, zz_, breakwater, breakwater as _bw
from usn_cruiser import pole, yard_on, launch, raft_flat
from usn_battleship import side
from kriegsmarine import *
from royalnavy import *
import guns as light
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, ov, shield
from kgv import starfish, ladder, raft_wall, panes, front, both, slab, crane_rn, trunk_, X_

bk.on = on
S, D2, P3, P5, P6, CTY = 9.95, 14.05, 17.1, 20.7, 22.3, 16.5              # shelter deck, the deck over it, the three platforms of her bridge, her conning tower's roof
BD, R1, R2, MGP, LP = 13.7, 9.7, 12.6, 19.2, 15.35                        # boat deck, the two roofs of her after superstructure, the platforms on her mainmast
TB1 = 17.2                                                                # the tubs of her half-inch guns either side of her fore funnel

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = {**rn.KINDS, 'aa1': light.KINDS['aa1']}
TT = RN.TT
T4 = [(8.75, 16.9, D2, 0)]; T4A = (0, -65.2, R1, pi)
HA = [(12.95, 13.5, None), (12.1, -3.9, BD), (8.6, -45.2, R1)]
PM = (12.0, 8.7, D2); PA = (-53.9, 13.5)
MG = [(7.65, 8.6, TB1), (3.45, -39.8, MGP)]
OE = [(12.0, 26.0, None), (8.1, 27.4, S), (11.9, -36.6, None), (10.95, -51.1, None)]
FD = lambda x: 7.44                                                       # her forecastle deck, where it runs on aft between the slopes of her after bulkhead
SEATS = [('bl15m', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('bl15mu', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('bl15m', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('pom8', 'Pom_C', 0, PA[1]+.02, PA[0], pi), ('tri4', 'Four_C', 0, T4A[2]+.02, T4A[1], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    SEATS.append(('tri4', f'Four_{s}', sg*T4[0][0], D2+.02, T4[0][1], 0)); SEATS.append(('pom8', f'Pom_{s}', sg*PM[0], D2+.02, PM[1], sg*pi/2))
    for i, (x, z, y) in enumerate(HA): SEATS.append(('ha4', f'High_{s}{i+1}', sg*x, (y if y else on(12, z))+.03, z, sg*pi/2))
    for i, (x, z, y) in enumerate(MG): SEATS.append(('vick05', f'Vickers_{s}{i+1}', sg*x, y+.03, z, sg*pi/2))
    for i, (x, z, y) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1}', sg*x, (y if y else on(x, z))+.03, z, sg*pi/2))
SEATS.sort(key=lambda s: s[1])

SHEET = {'main': ['bl15m', 'bl15mu'], 'sec': ['tri4'], 'names': ['A', 'B', 'Y'], 'aa': [
    ('ha4', '4"/45 QF Mk V', 102, 4.0, 8500, 'dp', (-.087, 1.40), ['Her six single 4-inch Mk V high-angle guns: two a side about her funnels, one on her', 'forecastle deck and one on the corner of her boat deck, and one a side abreast her mainmast.']),
    ('pom8', '2-pdr Mk VIII octuple', 40, .5, 3400, 'pompom', (-.17, 1.40), ['Her three eight-barrelled pom-poms: one a side in the great sponsons abreast her fore funnel,', 'and one on her after superstructure.']),
    ('vick05', '0.5 in Vickers Mk III', 13, .15, 1400, 'mg', (-.17, 1.40), ['Her four quadruple half-inch Vickers: in tubs either side of her fore funnel, and on the platform', 'on her mainmast.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['And her eight single Oerlikons, fitted in 1941: four abreast her bridge and four about her', 'after superstructure, on her decks.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 18, -2), 6.9), 'bow': ((100, 35, 196), (0, 8, 34), 32), 'quarter': ((-104, 41, -200), (0, 8, -32), 32), 'port': ((360, 20, 0), (0, 12, 0), 42), 'top': ((0, 370, 0), (0, 0, .01), 40), 'bridge': ((36, 30, 74), (0, 17, 28), 36),
         'brsd': ((52, 24, 24), (0, 18, 20), 44), 'brbk': ((-32, 36, -4), (0, 19, 22), 40), 'brfr': ((6, 22, 76), (0, 20, 30), 32), 'mid': ((52, 34, 2), (0, 12, -10), 46), 'mid2': ((-46, 34, -46), (0, 12, -14), 46), 'after': ((34, 28, -84), (0, 11, -52), 40), 'aftp': ((48, 18, -52), (0, 14, -48), 44), 'side': ((62, 11, 10), (12, 9, 4), 40),
         'top_': ((22, 42, 48), (0, 30, 23), 32), 'cat': ((30, 26, -58), (0, 9, -26), 44), 'gal': ((40, 8.5, 22), (12, 10, 12), 34), 'wst': ((44, 12, -30), (6, 10, -12), 44)}
LAMPS = [(3.0, 18.25, -3.2, 1), (2.7, LP+.03, -40.0, 1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=44, up=9, across=12); H.crease = 40; out.append(H)
    dk(top, lambda z: 'wood' if z < 84.2 else 'deck'); dk(low, lambda z: 'wood')
    RN.underwater(out); RN.sides(out); RN.forecastle(out); RN.barbettes(out); decks(out); shelter(out); second(out); conning(out); bridge(out); foremast(out); funnels(out); hangars(out); boats(out); cranes(out); catapult(out); after(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl15m': 28, 'bl15mu': 28, 'tri4': 28, 'ha4': 32, 'pom8': 30, 'vick05': 32, 'aa1': 35})


def oer(p, x, y, z, a0=-1.7, a1=1.7, r=1.42, closed=False):
    """An Oerlikon's pit: a pad under it, a splinter screen round it, open inboard."""
    s = 1 if x > 0 else -1; p.lathe([(r-.04, -.01), (r-.04, .02), (0, .02)], x, y+.005, z, 'y', 32, 'deck'); p.lathe([(.55, .0), (.55, .03), (0, .03)], x, y, z, 'y', 24, 'grey')
    shield(p, [(x+r*math.cos(t), z+r*math.sin(t)) for t in ([lerp(a0, a1, i/18) if s > 0 else pi+lerp(a0, a1, i/18) for i in range(19)])], y-.03, y+1.0, every=1.0); ready_box(p, x-s*1.75, y, z+.9, .8, .8, .42, s*pi/2)


# ---- her long deck forward and in her waist: rails, vents, boats' davits ---------------------------------------------------------
def davit(F, x, y, z, sg, h=2.7, out_=1.5):
    F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .7), (0, .7)], x, y, z, 'y', 14, 'grey'); F.tube([(x, y+.2, z), (x, y+h*.72, z), (x+sg*out_*.14, y+h*.9, z), (x+sg*out_*.55, y+h, z), (x+sg*out_, y+h*.96, z)], .085, 9, 'grey'); F.rod((x+sg*out_, y+h*.96, z), (x+sg*out_, y+h*.96-.5, z), .03, 5, 'dark'); F.box(.12, .22, .1, x+sg*out_, y+h*.96-.55, z, .02, 'wood')


def decks(out):
    F = P('Deck_Gear'); out.append(F)
    for sg in (1, -1):
        rail = lambda a, b, n: lines_on(F, [(sg*(ME(z)-.14), z) for z in zz_(a, b, n)], lambda x, z: MD(x, z)-.01, every=1.7)
        rail(34.4, 16.4, 9); rail(10.6, -8.0, 8); rail(-14.6, -24.0, 5); rail(-29.8, -41.2, 5); rail(-48.6, -51.3, 2)
        # the sponson of her foremost high-angle gun, bellied out from her side, its screen to a man's knee
        x, z = sg*HA[0][0], HA[0][1]; y = on(12, z); R = 2.35; o = [(x+R*math.cos(t)*1.0, z+R*1.12*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]]
        rows = []
        for v, k in ((y-.02, 1.0), (y-.5, .97), (y-1.1, .84), (y-1.7, .6), (y-2.2, .25)): rows.append([(x+(a-x)*k-sg*(1-k)*.9, v, z+(b-z)*k) for a, b in o])
        F.loft(rows[::-1], 'grey', caps=False); F.add([(a, y+.0, b) for a, b in o], [tuple(range(40))[::-1]], 'wood'); F.tube([(a, y+.02, b) for a, b in o if abs(a) > ME(b)-.05], .06, 6, 'grey')
        F.lathe([(1.3, 0), (1.3, .03), (0, .03)], x, y, z, 'y', 32, 'deck'); shield(F, [(a, b) for a, b in ([(x+(R-.04)*math.cos(t), z+(R-.04)*1.12*math.sin(t)) for t in ([lerp(-1.75, 1.75, i/20) if sg > 0 else pi+lerp(-1.75, 1.75, i/20) for i in range(21)])])], y-.02, y+.75, every=1.0)
        for e in (-3.0, 3.1): ready_box(F, sg*11.0, y-.02, z+e*1.0, 1.1, .85, .5, sg*pi/2)
        for x, z, y in OE:
            if y is None: oer(F, sg*x, on(x, z), z)
        for x, z, r, h in ((11.2, 38.4, .36, .95), (11.6, 30.6, .4, 1.0), (11.8, 21.6, .36, .95), (12.2, 2.2, .32, .9), (11.2, -1.2, .34, .95), (9.0, -34.6, .34, .9), (12.0, -39.6, .3, .85), (7.0, -51.6, .32, .9), (9.6, -53.6, .3, .85)): mushroom(F, sg*x, on(x, z) if z > ZB else 7.44, z, r*.85, h)
        for x, z, w, l in ((11.2, 33.6, 1.0, 1.4), (11.4, 18.8, .9, 1.2), (6.4, -33.4, 1.0, 1.4)): hatch(F, sg*x, on(x, z), z, w, l)
        for x, z, a in ((10.9, 42.6, sg*.4), (12.4, 4.8, sg*pi/2), (9.4, -31.6, 0)): ready_box(F, sg*x, on(x, z), z, 1.2, .9, .5, a)
        hosereel(F, sg*10.7, on(10.7, 24.0), 24.0, sg*pi/2, .34, .5); hosereel(F, sg*7.2, on(7, -31.2), -31.2, 0, .34, .5); cable_drum(F, sg*10.6, on(10.6, 36.2), 36.2, sg*pi/2, .55, .8)
        # her sea boat in its davits abreast her mainmast, another pair of davits forward
        x = sg*(ME(-45)+1.5); y = on(12, -45); [davit(F, sg*(ME(z)-.35), on(12, z), z, sg, 2.75, 1.85) for z in (-42.4, -47.4)]; F.whaleboat(x, y+.75, -44.9, 8.2, 2.1, 1.0, cover=False, gripes=(-2.4, 2.4)); F.tube([(x-sg*1.05, y+1.0, z) for z in (-42.4, -47.4)], .07, 8, 'wood'); [F.rod((x, y+1.7, z), (x, y+2.1, z), .02, 5, 'dark') for z in (-42.4, -47.4)]
        [davit(F, sg*(ME(z)-.35), on(12, z), z, sg, 2.6, 1.5) for z in (31.8, 28.9, -20.6)]
        paravane_(F, sg*(ME(-32)-1.3), on(12, -32)+.62, -31.6, 0.0)


# ---- the house on her forecastle deck that carries her shelter deck ----------------------------------------------------------------
W1 = [(11.2, -2.4), (11.2, 5.2), (9.8, 6.4), (9.8, 41.0), (5.2, 46.2)]
D1 = [(12.5, -2.4), (12.5, 5.0), (12.2, 10.4), (10.3, 11.0), (10.0, 12.0), (10.0, 41.1), (5.3, 46.5)]


def shelter(out):
    A = P('Shelter_Deck'); out.append(A); A.crease = 26; o = both(W1); A.prism(o, lambda x, z: on(x, z)-.06, S-.06, 'grey', bottom=False, top=False); deck_plate(A, both(D1), S, .11, 'wood'); footband(A, o, on)
    [A.tube([(x*1.002, 8.75, z) for x, z in [(q*a, b) for a, b in W1]], .035, 5, 'grey') for q in (1, -1)]; knees(A, W1[:2], S-.1, 1.2, 1.7, .6)
    fit(A, W1, on, S-.12, [(0, t, w) for t, w in ((.1, 's'), (.3, 'd'), (.5, 's'), (.72, 'g'), (.9, 's'))]+[(1, .5, 's')]+[(2, t, w) for t, w in ((.03, 's'), (.08, 'g'), (.29, 's'), (.35, 'd'), (.41, 's'), (.47, 'l'), (.53, 's'), (.61, 's'), (.68, 'd'), (.74, 's'), (.8, 'h'), (.86, 's'), (.95, 's'))]+[(3, t, w) for t, w in ((.15, 's'), (.36, 'd'), (.58, 's'), (.8, 's'))])
    for sg in (1, -1):
        lines_on(A, [(sg*(x-.12), z) for x, z in D1[3:]], S, every=1.7); lines_on(A, [(sg*(x-.12), z) for x, z in D1[:3]], S, every=1.5)
        x, z, _ = OE[1]; oer(A, sg*x, S, z)
        for x, z, r, h in ((8.8, 23.6, .34, .95), (6.0, 39.6, .34, .95), (8.6, 36.2, .36, 1.0), (5.0, 42.6, .3, .85), (8.9, 31.6, .3, .9), (9.6, -.6, .32, .9), (6.8, 4.4, .3, .85), (8.9, 13.4, .3, .9)): mushroom(A, sg*x, S, z, r*.85, h)
        for x, z, w, l in ((8.4, 21.4, 1.0, 1.4), (7.0, 34.4, .9, 1.2), (11.0, 2.8, .9, 1.2)): hatch(A, sg*x, S, z, w, l)
        for x, z, a in ((8.7, 38.4, sg*pi/2), (9.0, 33.8, sg*pi/2), (6.6, 41.6, sg*.7), (9.2, 25.0, sg*pi/2)): ready_box(A, sg*x, S, z, 1.1, .9, .5, a)
        cowl(A, sg*7.2, S, 31.0, sg*1.0, .3, 1.7); cowl(A, sg*7.4, S, 1.6, sg*1.8, .3, 1.7); cable_drum(A, sg*7.9, S, 40.6, sg*.7, .5, .8); hosereel(A, sg*6.7, S, 37.0, sg*.5, .34, .5)
        # a skiff on its chocks in the gap between her funnels, a rack of floats
        with A.at(T(sg*9.2, S+.62, 1.2) @ RY(-sg*.35)): A.whaleboat(0, 0, 0, 4.9, 1.6, .75, cover=True, gripes=(-1.2, 1.2)); [A.box(1.2, .45, .2, 0, -.38, e, .02, 'wood') for e in (-1.2, 1.2)]
        for z0, z1 in ((44.2, 41.8),): pass


# ---- the deck over it -----------------------------------------------------------------------------------------------------------------
LOB = [(PM[0]+3.15*math.cos(t), PM[1]+3.15*math.sin(t)) for t in [lerp(-1.95, 1.75, i/20) for i in range(21)]]
D2_ = [(5.0, 5.5), (9.0, 5.5)]+LOB+[(11.65, 12.4), (11.65, 19.3), (8.6, 21.0), (5.35, 29.2), (3.75, 31.0)]
H1 = [(3.6, 5.9), (3.6, 17.4), (9.3, 17.6), (9.3, 19.0), (4.9, 28.6), (3.4, 31.0)]


def second(out):
    B = P('Flag_Deck'); out.append(B); B.crease = 26; o = both(H1); B.prism(o, S-.01, D2-.06, 'grey', bottom=False, top=False); footband(B, o, S); slab(B, D2_, D2, th=.13); [B.tube([(x*1.002, v, z) for x, z in [(q*a, b) for a, b in H1]], .03, 5, 'grey') for q in (1, -1) for v in (12.25,)]
    fit(B, H1, S, 12.2, [(0, t, w) for t, w in ((.08, 's'), (.2, 'd'), (.8, 's'), (.92, 's'))]+[(1, .5, 'd'), (1, .82, 's'), (3, .08, 's'), (3, .2, 'd'), (3, .32, 's'), (3, .45, 's'), (3, .58, 'g'), (3, .72, 'd'), (3, .87, 's')]); fit(B, H1, 12.3, D2-.1, [(3, t, 's') for t in (.1, .26, .42, .58, .74, .9)])
    [B.port(s*x, S+1.7, 5.9, 'z-', .16) for s in (1, -1) for x in (.8, 2.8)]; B.door(0, S+.12, 5.9, 'z-', .7, 1.6)
    for sg in (1, -1):
        # the round trunk under each pom-pom's sponson, standing on her forecastle deck, and the ribs spread under the sponson
        x, z, _ = PM; X = sg*x; y = on(12, z); B.lathe([(.82, y-.05), (.82, D2-.1), (0, D2-.1)], X, 0, z, 'y', 36, 'grey'); [B.ring(.83, .022, X, v, z, 'y', 36, 4, 'grey') for v in (9.0, 11.4, 13.2)]; B.lathe([(.95, y-.02), (.95, y+.24)], X, 0, z, 'y', 36, 'dark')
        with B.at(T(X, 0, z) @ RY(sg*pi*.5)): B.rungs(0, y+.4, D2-.3, .82, 'z+', .4, .33, .12)
        for i in range(12): a = 2*pi*i/12+.13; B.push(T(X, D2-.12, z) @ RY(a)); B.side([(.75, 0), (3.02, 0), (3.02, -.14), (.8, -1.35)], .06, 0, mat='grey'); B.pop()
        shield(B, side([(9.2, 5.56)]+LOB+[(11.6, 12.3)], sg), D2-.12, D2+.95, every=1.1); B.lathe([(2.3, -.01), (2.3, .02), (0, .02)], X, D2, z, 'y', 40, 'deck')
        for a, b in ((14.2, 7.0), (14.3, 10.2), (11.0, 6.2)): ready_box(B, sg*a, D2, b, .9, .8, .45, sg*.9)
        # her triple 4-inch: a cone from the house up to the ring it stands on, screens before it kept low
        x, z = sg*T4[0][0], T4[0][1]; B.lathe([(.7, S-.02), (.7, 10.4), (1.0, 11.4), (1.75, 13.5), (1.85, D2-.1), (0, D2-.1)], x, 0, z-.0, 'y', 40, 'grey'); B.lathe([(1.85, -.01), (1.85, .02), (0, .02)], x, D2, z, 'y', 40, 'deck'); [ready_box(B, sg*a, D2, b, 1.0, .85, .48, 0) for a, b in ((7.6, 13.0), (9.6, 12.9))]
        lines_on(B, [(sg*(a-.12), b) for a, b in D2_[-5:]], D2, every=1.6); lines_on(B, [(sg*5.0, 5.6), (sg*9.0, 5.6)], D2, every=1.6)
        for a, b in ((11.2, 14.2), (11.2, 18.6), (8.4, 20.7), (6.9, 24.6)): bracket(B, (sg*(a-1.9 if b > 14 else a-1.6), b), (sg*a, b), D2-.1, 1.1, .07)
        B.beam((sg*11.0, D2-.2, 12.6), (sg*11.0, D2-.2, 19.0), .14, .2, 'grey'); [B.beam((sg*9.95, S, b), (sg*10.9, D2-.2, b), .13, .13, 'grey') for b in (13.6, 18.0)]
        # the great fans of her boiler rooms under that deck, a round mouth in an oblong casing
        h = [(3.6, 9.4), (6.6, 9.4), (6.6, 13.6), (3.6, 13.6)]; B.prism(side(h, sg), S-.01, D2-.1, 'grey', bottom=False, top=False)
        with B.at(T(sg*6.6, 11.95, 11.5) @ RY(sg*pi/2)): B.lathe([(1.42, .0), (1.42, .14), (1.3, .2), (1.18, .2), (1.12, .06), (0, .02)], ax='z', seg=40, mat='grey'); B.lathe([(1.12, .07), (0, .06)], ax='z', seg=36, mat='black'); [B.beam((-1.15, v, .12), (1.15, v, .12), .04, .05, 'grey') if abs(v) < .1 else B.beam((-math.sqrt(1.3-v*v), v, .12), (math.sqrt(1.3-v*v), v, .12), .04, .05, 'grey') for v in [-.96+.24*i for i in range(9)]]; B.lathe([(.16, .06), (.16, .22), (0, .24)], ax='z', seg=16, mat='grey'); B.bolts(18, 1.36, 0, 0, .14, r=.02) if False else None
        B.door(sg*5.0, S+.12, 13.6, 'z+', .66, 1.6)
        for a, b, r, h_ in ((4.6, 7.0, .3, .9), (6.4, 12.6, .3, .9), (4.4, 21.6, .28, .85)): mushroom(B, sg*a, D2, b, r, h_)
        signal12(B, sg*7.6, D2, 21.0, sg*1.1, 1.35); target_post(B, sg*6.6, D2, 23.4, sg*1.3); lookout(B, sg*5.5, D2, 26.4, sg*1.1); pomdir(B, sg*9.6, D2, 7.0, sg*1.2)
        raft_wall(B, wall_at(B, 11.6, H1, 3, .52, sg), 1.4, 2.5)
        # her quadruple half-inch: a tub on a round column, a ladder up it, knees under its floor
        x, z, _ = MG[0]; X = sg*x; B.lathe([(.55, D2-.01), (.55, TB1-1.2), (1.9, TB1-.14), (2.05, TB1-.1), (2.05, TB1), (0, TB1)], X, 0, z, 'y', 40, 'grey'); shield(B, ring_of(X, z, 2.0, n=36), TB1-.12, TB1+.88, closed=True, every=1.0); B.lathe([(1.9, .004), (0, .004)], X, TB1, z, 'y', 32, 'deck')
        with B.at(T(X, 0, z)): B.rungs(0, D2+.3, TB1-.9, .56, 'z+', .4, .33, .12)
        for t in (2.4, 3.9): ready_box(B, X+1.45*math.cos(t)*sg, TB1, z+1.45*math.sin(t), .7, .7, .38, sg*t) if False else None
    # flag lockers and halyards' racks abaft her bridge's legs
    for sg in (1, -1): flagbag(B, sg*5.9, D2, 19.4, 1.9)


# ---- her conning tower ------------------------------------------------------------------------------------------------------------------
CTZ = 33.5
CE = lambda k=1.0, c=.0: [(x*k, z) for x, z in ov(3.0, 3.35*k, CTZ+c, 44, .12)]


def conning(out):
    B = P('Conning_Tower'); out.append(B); B.crease = 26; b = S-.02
    B.loft([[(x, v, z) for x, z in CE(k)] for v, k in ((b, 1.0), (D2-.1, 1.0), (D2, 1.04), (D2+.12, 1.04), (D2+.14, 1.0), (CTY-.5, 1.0), (CTY-.46, 1.04), (CTY-.1, 1.04), (CTY, 1.0))], 'grey'); footband(B, CE(1.0), S); [B.tube([(x*1.003, v, z) for x, z in CE(1.0)], .03, 5, 'grey', closed=True) for v in (11.9, 14.9)]
    pt = CE(1.05); deck_plate(B, pt, CTY+.02, .06)
    def slits(v, R, k=1.0, w=.62, h_=.15):
        for a in R: x, z = 3.0*k*math.sin(a), CTZ+3.35*k*math.cos(a); yw = math.atan2(math.sin(a)/3.0, math.cos(a)/3.35); B.push(T(x*1.012, v, CTZ+(z-CTZ)*1.012) @ RY(yw)); B.box(w+.18, h_+.14, .1, 0, 0, .0, .03, 'grey'); B.cube(w, h_, .03, 0, 0, .05, 'black'); B.box(w+.24, .04, .16, 0, h_*.5+.1, .05, .01, 'grey'); B.pop()
    slits(15.35, [s*a for s in (1, -1) for a in (.18, .52, .88, 1.26, 1.66)]); slits(12.9, [s*a for s in (1, -1) for a in (.3, .8, 1.3)])
    for sg in (1, -1):
        B.push(T(0, 0, CTZ) @ RY(sg*1.05)); B.rungs(0, S+.3, CTY, 3.12, 'z+', .42, .33, .14); B.pop(); lookout(B, sg*2.1, CTY+.05, CTZ+1.9, sg*.6)
    # the armoured hood that turns on its roof, faceted, its long rangefinder in a tube across the back of it
    zc, y = 32.5, CTY+.02; B.lathe([(1.95, 0), (1.95, .1), (1.8, .16), (1.8, .34), (0, .34)], 0, y, zc, 'y', 44, 'grey'); B.bolts(26, 1.88, 0, y+.1, zc, r=.022)
    q = [(-1.55, .34), (1.35, .34), (1.95, .85), (1.95, 1.15), (.75, 2.25), (-1.55, 2.25)]; [B.loft([[(x*k, y+v, zc+z*(1 if k > .7 else .92)) for z, v in q] for x, k in ((-1.75, 1), (1.75, 1))], 'grey') for _ in (0,)]; [B.tube([(x, y+v, zc+z) for z, v in q], .035, 5, 'grey', closed=True) for x in (-1.75, 1.75)]
    for x in (-.95, 0, .95): B.push(T(x, y+1.0, zc+1.97)); B.box(.5, .24, .06, 0, 0, 0, .02, 'grey'); B.cube(.36, .11, .02, 0, 0, .035, 'black'); B.pop()
    for s in (1, -1): [B.bolt(s*1.77, y+v, zc+z, .022, ax='x' if s > 0 else '-x', mat='grey') for z, v in ((-1.3, .6), (-.6, .6), (.2, .6), (.9, .6), (-1.3, 2.0), (-.6, 2.0), (.2, 2.0))]; B.port(s*1.75, y+1.35, zc-.2, X_(s), .13)
    B.lathe([(.44, -4.95), (.5, -4.9), (.5, -4.2), (.42, -4.05), (.42, -1.9), (.5, -1.85), (.5, 1.85), (.42, 1.9), (.42, 4.05), (.5, 4.2), (.5, 4.9), (.44, 4.95), (0, 4.95)], 0, y+1.45, zc-1.85, 'x', 28, 'grey'); B.add([(-.44, y+1.45, zc-1.85)], []) if False else None
    for s in (-1, 1): B.cyl(.22, .12, s*4.55, y+1.45, zc-1.42, 'z', 18, .012, 'grey'); B.cyl(.15, .05, s*4.55, y+1.45, zc-1.34, 'z', 16, .006, 'glass'); [B.ring(.44, .025, s*v, y+1.45, zc-1.85, 'x', 24, 4, 'grey') for v in (2.6, 3.4)]; B.lathe([(0, 0), (.44, 0)], s*4.95, y+1.45, zc-1.85, 'x', 20, 'grey')
    B.box(1.5, 1.2, .5, 0, y+1.3, zc-1.6, .05, 'grey'); B.lathe([(.32, 2.2), (.32, 2.4), (.2, 2.46), (0, 2.46)], .7, y, zc-.6, 'y', 18, 'grey')


# ---- her bridge: a square house in three heights about the legs of her foremast ----------------------------------------------------------
H3 = [(3.3, 17.6), (4.3, 18.4), (4.3, 24.4), (2.4, 28.6)]; Q3 = [(4.6, 17.0), (5.5, 17.8), (5.5, 24.8), (2.9, 29.3)]
H4 = [(2.5, 18.2), (3.1, 18.8), (3.1, 24.0), (1.9, 27.0)]
Q5 = [(5.9, 16.8), (6.5, 17.3), (6.5, 20.6), (5.0, 22.2), (3.1, 26.0), (1.9, 27.6)]
H5 = [(2.7, 17.4), (3.0, 17.8), (3.0, 23.4), (2.0, 26.0)]
Q6 = [(5.7, 16.8), (6.3, 17.3), (6.3, 20.3), (5.3, 21.9), (3.4, 25.7), (1.75, 28.3), (.6, 28.75)]
H6 = [(2.1, 17.5), (2.1, 22.2)]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24
    for h, y0, y1, pl in ((H3, D2, P3, Q3), (H4, P3, P5, Q5), (H5, P5, P6, Q6)):
        o = both(h); B.prism(o, y0-.01, y1-.06, 'grey', bottom=False, top=False); footband(B, o, y0); slab(B, pl, y1, th=.12)
        [bracket(B, (s*x, z), (s*w, z), y1-.1, 1.1, .06) for s in (1, -1) for x, w, z in ((h[1][0], pl[1][0]-.1, lerp(h[1][1], h[2][1], t)) for t in (.06, .36, .66))]
    fit(B, H3, D2, P3-.1, [(1, t, w) for t, w in ((.1, 's'), (.32, 'd'), (.54, 's'), (.74, 's'), (.92, 's'))]+[(2, .22, 's'), (2, .52, 'g'), (2, .8, 's')]); fit(B, H4, P3, P5-.1, [(1, .14, 's'), (1, .4, 'd'), (1, .66, 's'), (1, .88, 's'), (2, .3, 's'), (2, .7, 's')])
    fit(B, H5, P5, P6-.1, [(1, .2, 'p'), (1, .5, 'p'), (1, .8, 'p')]) if False else None
    for y, z, w in ((D2, 28.6, 2.0), (P3, 27.0, 1.3)): [B.port(x, y+1.65, z, 'z+', .16) for x in (-w*.6, 0, w*.6)]
    for y, z in ((D2, 17.6), (P3, 18.2)): B.door(0, y+.12, z, 'z-', .7, 1.6); [B.port(s*1.7, y+1.7, z, 'z-', .15) for s in (1, -1)]
    # the front of her two upper floors stands out over the lower on a deep flare
    a, b, c, d = (1.9, P3+1.4, 27.0), (1.9, P5+.0, 27.6), (3.1, P5+.0, 25.9), (2.5, P3+1.4, 25.6)
    def flare(a, b, c, d): B.add([a, b, c, d]+[(-x, y, z) for x, y, z in (a, b, c, d)], [(0, 1, 5, 4), (0, 3, 2, 1), (4, 5, 6, 7), (0, 4, 7, 3), (3, 7, 6, 2)], 'grey'); B.tube([(-b[0], b[1], b[2]), (b[0], b[1], b[2])], .035, 5, 'grey')
    flare(a, b, c, d); flare((1.8, P5+.1, 26.8), (.9, P6-.02, 28.6), (3.3, P6-.02, 25.6), (2.6, P5+.1, 24.6))
    front(B, 26.0, P5+.95, [-1.4, -.47, .47, 1.4], .68, .5) if False else None
    for sg in (1, -1):
        lines_on(B, [(sg*(x-.1), z) for x, z in Q3], P3, every=1.5); shield(B, side(Q5[1:4], sg), P5-.2, P5+1.05, every=1.05); lines_on(B, [(sg*x, z-.0) for x, z in ((4.9, 22.3), (3.1, 25.9), (1.95, 27.4))], P5, every=1.3); lines_on(B, [(sg*2.8, 16.9), (sg*5.8, 16.9)], P5, every=1.4)
        # lamps, sights and sets on her lower platforms
        signal12(B, sg*5.6, P5, 18.4, sg*1.7, 1.35); lookout(B, sg*5.7, P5, 20.4, sg*1.2); ready_box(B, sg*4.4, P5, 17.4, .8, .8, .42, 0); lookout(B, sg*4.8, P3, 23.4, sg*1.1); signal12(B, sg*4.9, P3, 20.2, sg*1.5, 1.35); ready_box(B, sg*4.7, P3, 18.4, .8, .8, .42, sg*pi/2)
        for z in (18.9, 21.0): B.port(sg*3.0, P5+1.0, z, X_(sg), .15)
        B.rungs(sg*4.3, D2+.3, P3-.1, 19.4, X_(sg), .42, .33, .12); B.rungs(sg*3.1, P3+.3, P5-.1, 19.6, X_(sg), .42, .33, .12); B.rungs(sg*3.0, P5+.3, P6-.1, 22.4, X_(sg), .42, .33, .12) if False else None
        # her compass platform: a screen waist high, glass over it that tips forward, sights and pipes along it
        o = side(Q6[1:], sg); shield(B, o, P6-.16, P6+1.05, every=1.0); windscreen(B, [(x*.985, z) for x, z in o], P6+1.05, .1, .24); lines_on(B, [(sg*2.4, 16.9), (sg*5.6, 16.9)], P6, every=1.3)
        for x, z, a in ((5.6, 19.4, 1.5), (4.3, 23.0, 1.15), (2.9, 25.4, .9)): target_post(B, sg*x, P6, z, sg*a)
        signal12(B, sg*5.6, P6, 17.8, sg*1.6, 1.3); lookout(B, sg*4.9, P6, 21.4, sg*1.3); voicepipes(B, sg*1.2, P6, 26.9, pi-sg*.4, 3); stand_box(B, sg*1.9, P6, 25.0, pi-sg*.3, 0); duckboard(B, sg*2.9, P6, 23.6, .9, 2.2); [B.stairs((sg*3.9, P5, 16.95), (sg*3.9, P6, 18.4), .6) if False else None]
        B.stairs((sg*4.7, P3, 21.8), (sg*4.7, P3, 21.8), .6) if False else None
    shield(B, [(.6, 28.75), (-.6, 28.75)], P6-.16, P6+1.05, every=1.0); windscreen(B, [(.6, 28.7), (-.6, 28.7)], P6+1.05, .1, .24)
    B.lathe([(.16, 0), (.16, 1.0), (.26, 1.05), (.26, 1.2), (0, 1.26)], 0, P6, 25.6, 'y', 16, 'grey')
    # the chart house abaft it, its roof a look-out's deck
    o = both(H6); B.prism(o, P6-.01, 24.55, 'grey', bottom=False, top=False); footband(B, o, P6, .18); slab(B, [(2.35, 17.2), (2.35, 22.5)], 24.6); panes(B, [(2.1, 17.5), (2.1, 22.2)], P6+1.45, ((0, 4),), .62, .5); front(B, 22.2, P6+1.45, [-1.35, 1.35], .6, .5); B.door(0, P6+.12, 17.5, 'z-', .66, 1.6)
    [lines_on(B, [(s*2.25, 17.3), (s*2.25, 22.4)], 24.6, every=1.3) for s in (1, -1)]; [lines_on(B, [(-2.25, z), (2.25, z)], 24.6, every=1.2) for z in (17.3, 22.4)]


# ---- her foremast: a stout pole with two legs raked up to it, three tops ----------------------------------------------------------------------
FM, CTP = 23.6, 34.3
def leg(q, v): t = (v-D2)/(33.4-D2); return (q*lerp(3.3, .55, t), v, lerp(18.8, 22.7, t))


def tray(M_, o, y, h, drop, zc, r=.45, every=1.0):
    """A top: its floor, its plated screen, the cone it stands out on from the mast."""
    q = mirror(o); deck_plate(M_, q, y, .1, 'deck'); shield(M_, q, y-.1, y+h, closed=True, every=every); n = len(q)
    M_.loft([[(x*.97, y-.1, zc+(z-zc)*.97) for x, z in q], [(r*math.sin(math.atan2(x, z-zc)), y-drop, zc+r*math.cos(math.atan2(x, z-zc))) for x, z in q]], 'grey', caps=False)


def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, D2, FM), (0, CTP+.1, FM)], .46, 26, 'grey'); [M_.ring(.47, .03, 0, v, FM, 'y', 26, 4, 'grey') for v in (26.2, 30.6, 33.2)]
    for q in (1, -1):
        M_.tube([leg(q, D2), leg(q, 33.4)], .3, 20, 'grey')
        for v in (25.8, 29.6): x, y, z = leg(q, v); M_.tube([(x, y, z), (0, y, FM)], .07, 8, 'grey')
        M_.tube([leg(q, 25.8), leg(-q, 25.8)], .07, 8, 'grey') if q > 0 else None
    ladder(M_, lambda v: (0, FM), 24.9, CTP-.2, .44, -1)
    # the rangefinder's top, the searchlight sights' over it
    y = 28.2; tray(M_, [(1.15, 23.0), (2.05, 23.9), (2.05, 26.5), (1.2, 27.9), (0, 28.1)], y, 1.2, 1.35, FM); M_.lathe([(.34, 0), (.34, .95), (.6, 1.1), (.6, 1.3), (0, 1.3)], 0, y, 26.0, 'y', 24, 'grey'); M_.cyl(.19, 2.9, 0, y+1.55, 26.0, 'x', 20, .02, 'dark'); [M_.cyl(.1, .08, s*1.3, y+1.55, 26.2, 'z', 14, .008, 'glass') for s in (1, -1)]; [lookout(M_, s*1.45, y, 24.6, s*1.3) for s in (1, -1)]
    y = 31.2; tray(M_, [(1.3, 21.9), (2.45, 22.8), (2.45, 26.0), (1.3, 27.4), (0, 27.6)], y, 1.2, 1.3, FM, .5); M_.lathe([(.9, 0), (.9, 1.25), (.84, 1.5), (.5, 1.8), (0, 1.88)], 0, y, 26.1, 'y', 28, 'canvas'); [M_.ring(.91, .025, 0, y+v, 26.1, 'y', 28, 4, 'grey') for v in (.05, .7, 1.25)]; [target_post(M_, s*1.75, y, 24.6, s*1.2) for s in (1, -1)]
    # her control top: a square cab in two floors, windows all round, the high-angle director on its roof
    o = [(1.7, 20.9), (2.5, 21.6), (2.5, 26.4), (1.7, 27.2)]; slab(M_, o, CTP, th=.12); [lines_on(M_, [(s*x, z) for x, z in ((1.6, 21.0), (2.42, 21.7), (2.42, 26.3), (1.6, 27.1))], CTP, h=.95, every=1.2) for s in (1, -1)]; [M_.beam((s*2.2, CTP-.1, z), (s*.35, CTP-1.8, FM+(z-FM)*.25), .1, .1, 'grey') for s in (1, -1) for z in (21.9, 26.1)]
    c = [(1.45, 21.6), (1.95, 22.0), (1.95, 25.6), (1.45, 26.3)]; c2 = [(1.6, 21.4), (2.3, 21.8), (2.3, 25.9), (1.6, 26.7)]; w = lambda h: [(x, z) for x, z in h]
    M_.prism(both(c), CTP-.01, 35.9, 'grey', bottom=False); M_.loft([[(x, 35.9, z) for x, z in both(c)], [(x, 36.2, z) for x, z in both(c2)], [(x, 37.65, z) for x, z in both(c2)]], 'grey'); [M_.tube([(x*1.003, v, z) for x, z in both(h)], .03, 5, 'grey', closed=True) for v, h in ((35.9, c), (36.2, c2), (37.65, c2))]
    panes(M_, c, 35.35, ((1, 4),), .62, .55); front(M_, 26.3, 35.35, [-.95, -.32, .32, .95], .5, .55); panes(M_, c2, 37.0, ((1, 4),), .7, .6); front(M_, 26.7, 37.0, [-1.1, -.37, .37, 1.1], .58, .6); M_.door(0, CTP+.05, 21.6, 'z-', .6, 1.4)
    slab(M_, [(1.7, 21.2), (2.4, 21.7), (2.4, 26.0), (1.7, 26.8)], 37.72, th=.08); [lines_on(M_, [(s*x, z) for x, z in ((1.6, 21.3), (2.3, 21.8), (2.3, 25.9), (1.6, 26.7))], 37.72, h=.9, every=1.1) for s in (1, -1)]; [lines_on(M_, [(-1.6, z), (1.6, z)], 37.72, h=.9, every=1.1) for z in (21.3, 26.7)]
    y, z = 37.74, 24.1; M_.lathe([(.85, 0), (.85, .3), (1.12, .42), (1.12, 1.25), (1.06, 1.3), (.98, 1.65), (.7, 1.98), (0, 2.12)], 0, y, z, 'y', 36, 'grey'); [M_.ring(1.125, .024, 0, y+v, z, 'y', 36, 4, 'grey') for v in (.45, 1.25)]; M_.cyl(.2, 3.7, 0, y+1.0, z-.25, 'x', 20, .02, 'grey'); [M_.cyl(.23, .3, s*1.75, y+1.0, z-.25, 'x', 20, .015, 'grey') for s in (1, -1)]; M_.box(.7, .34, .2, 0, y+.95, z+1.08, .03, 'grey'); M_.cube(.54, .2, .03, 0, y+.95, z+1.19, 'glass')
    # its signal yards, swept back from the top under it, the staff on its after edge
    for q in (1, -1): a, b = (q*1.3, 31.0, 22.6), (q*8.4, 31.3, 18.4); r = table([(0, .11), (1, .05)]); M_.tube([tuple(lerp(a[i], b[i], t) for i in range(3)) for t in zz_(0, 1, 8)], .085, 10, 'grey'); M_.rod((q*4.8, 31.1, 20.55), (q*.5, 33.0, 22.8), .035, 6, 'grey'); [M_.box(.1, .16, .1, lerp(a[0], b[0], t), 31.0, lerp(a[2], b[2], t), .02, 'dark') for t in (.35, .5, .65, .8, .94)]
    for q in (1, -1): M_.tube([(q*2.4, CTP-.05, 21.8), (q*5.6, CTP+.1, 20.2)], .055, 8, 'grey')
    M_.tube([(0, CTP, 21.25), (0, 41.8, 21.25)], .07, 10, 'grey'); M_.box(.3, .3, .3, 0, 37.7, 21.3, .03, 'grey'); M_.rod((-.9, 41.2, 21.25), (.9, 41.2, 21.25), .025, 5, 'dark'); [M_.rod((q*.45, 40.9, 21.25), (q*.45, 41.5, 21.25), .02, 4, 'dark') for q in (-2, 2)]


# ---- her funnels ------------------------------------------------------------------------------------------------------------------------
FU = [(3.0, 8.6, 16.3, D2, 26.1), (2.7, -10.6, -3.4, BD, 24.6)]


def funnels(out):
    B = P('Funnels'); out.append(B); B.crease = 30
    for k, (w, z0, z1, y0, top) in enumerate(FU):
        zc, hl = (z0+z1)/2, (z1-z0)/2; O = lambda d, v, n=48: [(x, v, z) for x, z in ov(w+d, hl+d, zc, n, .22)]; n = 48
        B.loft([O(.3, y0-.02), O(.3, y0+.9), O(.03, y0+1.2)], 'grey', caps=False); footband(B, [(x, z) for x, _, z in O(.3, 0)], y0); B.tube(O(.31, y0+.9), .035, 5, 'grey', closed=True)
        B.loft([O(0, y0+1.1), O(0, top-1.25), O(.1, top-1.15), O(.1, top-.55), O(.2, top-.48), O(.2, top), O(-.12, top), O(-.14, top-2.6)], 'grey', caps=False); c = O(-.13, top-2.5); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black'); B.tube(O(.21, top-.05), .05, 6, 'dark', closed=True)
        for v in ((17.4, 21.6) if k == 0 else (17.0, 21.9)): B.tube(O(.02, v), 1, mat='grey', closed=True, sq=(.16, .07))
        for i in range(0, n, 4): q = O(.006, 0)[i]; B.beam((q[0], y0+1.2, q[2]), (q[0], top-1.3, q[2]), .08, .02, 'grey')
        B.tube(O(.19, top-2.0), .02, 5, 'rail', closed=True); [B.rod(O(0, top-2.0)[i], O(.19, top-2.0)[i], .015, 4, 'rail') for i in range(0, n, 4)]
        # her cap: ribs that run in from the rim to a spine over it, two hoops round them
        for i in range(0, n, 2):
            q = O(-.05, 0)[i]; sz = max(-hl+w, min(hl-w, q[2]-zc))*.8; B.tube([(q[0]*(1-t), top+.05+.75*math.sin(t*pi/2), zc+lerp(q[2]-zc, sz, t)) for t in zz_(0, 1, 6)], .03, 5, 'dark')
        for t in (.35, .7): B.tube([(x*(1-t), top+.05+.75*math.sin(t*pi/2), zc+lerp(z-zc, max(-hl+w, min(hl-w, z-zc))*.8, t)) for x, _, z in O(-.05, 0)], .025, 5, 'dark', closed=True)
        B.tube([(0, top+.8, zc-(hl-w)*.8), (0, top+.8, zc+(hl-w)*.8)], .05, 6, 'dark')
        # steam pipes up its after end, and her siren on the fore one
        for s in (1, -1):
            for e, r_ in ((.55, .15), (1.15, .12)):
                a = [abs(x) for x, _, z in O(0, 0)]; z = zc-hl*math.sqrt(max(0, 1-(e/w)**2))-.2; B.tube([(s*e, y0+.2, z), (s*e, top-1.4, z), (s*e, top-.2, z-.12)], r_, 12, 'grey'); [B.beam((s*e, v, z), (s*e, v, z+.4), .07, .07, 'grey') for v in (17, 19.6, 22.4)]
            B.rungs(s*(w-.01), y0+1.3, top-1.3, zc, X_(s), .42, .34, .14); B.port(s*(w-.02), top-3.0, zc+1.2, X_(s), .2)
    y = 23.4; q = [(1.7, 15.9), (1.9, 16.6), (1.2, 17.4), (0, 17.5)]; q = q+[(-x, z) for x, z in q[:-1][::-1]]; deck_plate(B, q, y, .08); lines_on(B, [(x*.97, z-.05) for x, z in q], y, h=1.0, every=.9); [B.beam((s*1.2, y-.08, 17.2), (s*.9, y-1.2, 16.2), .08, .08, 'grey') for s in (1, -1)]; [B.lathe([(.07, 0), (.1, .3), (.24, .8), (.26, .84), (.2, .84), (.05, .3)], s*.55, y+.6, 16.35, 'z', 16, 'brass') for s in (1, -1)]
    # the office between her funnels on its own house, four big ventilators in a row on it
    h = [(3.0, -1.1), (3.0, 5.4)]; o = both(h); B.prism(o, S-.01, 16.2, 'grey', bottom=False, top=False); footband(B, o, S); deck_plate(B, [(x*1.08, 2.15+(z-2.15)*1.04) for x, z in o], 16.25, .09); fit(B, h, S, 12.9, [(0, t, w) for t, w in ((.1, 's'), (.28, 'd'), (.48, 's'), (.7, 'G'), (.9, 's'))]); fit(B, h, 13.2, 16.1, [(0, t, w) for t, w in ((.14, 's'), (.38, 'g'), (.62, 's'), (.86, 's'))]); [B.tube([(s*3.01, 13.1, z) for z in (-1.1, 5.4)], .03, 5, 'grey') for s in (1, -1)]
    for z in (-.1, 1.5, 3.1, 4.6): [B.lathe([(.32, 0), (.32, .55), (.62, .72), (.66, .95), (.5, 1.2), (0, 1.3)], s*1.45, 16.27, z, 'y', 24, 'grey') for s in (1, -1)]
    [lines_on(B, [(s*3.15, -1.1), (s*3.15, 5.4)], 16.25, every=1.4) for s in (1, -1)]
    # the platform of her two after searchlights, a lobe a side joined across the face of her after funnel
    y = 18.25; lob = lambda s: [(s*(3.0+1.65*math.cos(t)), -3.2+1.65*math.sin(t)) for t in zz_(-2.2, 2.3, 22)]
    o = lob(1)+[(1.6, -1.4), (-1.6, -1.4)]+lob(-1)[::-1]+[(-1.75, -3.6), (1.75, -3.6)]; deck_plate(B, o, y, .1); shield(B, lob(1)+[(1.7, -1.45), (-1.7, -1.45)]+lob(-1)[::-1], y-.2, y+.7, every=1.1)
    for s in (1, -1): B.lathe([(.5, BD-.01), (.5, y-.9), (1.3, y-.1), (0, y-.1)], s*3.0, 0, -3.2, 'y', 30, 'grey'); B.beam((s*1.0, y-.1, -1.7), (s*1.0, 16.25, -1.0), .1, .1, 'grey'); B.push(T(s*3.0, 0, -3.2)); B.rungs(0, BD+.3, y-.9, .5, 'z+', .4, .33, .12); B.pop()


# ---- her hangars, a deep box either side of the trunk of her after funnel, and the boat deck over them -------------------------------------
HG = [(11.8, -19.4), (11.8, -5.2), (11.0, -2.4)]
LB = [(12.1+2.75*math.cos(t), -3.9+2.75*math.sin(t)) for t in zz_(-.9, 1.9, 14)]
BK = [(0, -24.0), (3.2, -22.9), (8.8, -20.2), (13.0, -19.2), (13.4, -14.8), (13.4, -6.6)]+LB+[(9.8, -1.15), (0, -1.15)]


def hangars(out):
    B = P('Hangars'); out.append(B); B.crease = 26; o = both(HG); B.prism(o, lambda x, z: on(x, z)-.06, BD-.06, 'grey', bottom=False, top=False); footband(B, o, on); deck_plate(B, BK+[(-x, z) for x, z in BK[1:-1][::-1]], BD, .13)
    fit(B, HG, on, S+.3, [(0, t, w) for t, w in ((.08, 's'), (.24, 'd'), (.4, 's'), (.56, 'g'), (.72, 's'), (.88, 'd'))]); fit(B, HG, S+.5, BD-.1, [(0, t, w) for t, w in ((.12, 's'), (.32, 'g'), (.52, 's'), (.72, 'g'), (.9, 's'))]); [B.tube([(s*x*1.002, S+.38, z) for x, z in HG], .03, 4, 'grey') for s in (1, -1)]; [B.tube([(s*x*1.002, 12.3, z) for x, z in HG], .03, 4, 'grey') for s in (1, -1)]
    y = on(5, -20)
    for sg in (1, -1):
        # its roller shutter in ribs, the lintel over it, the rails that run out to the catapult
        x = sg*8.3; B.box(6.0, 5.6, .14, x, y+2.9, -19.45, .03, 'grey'); [B.beam((x-2.95, y+.25+.3*i, -19.55), (x+2.95, y+.25+.3*i, -19.55), .06, .05, 'grey') for i in range(18)]; [B.beam((x+e, y, -19.56), (x+e, y+5.75, -19.56), .22, .2, 'grey') for e in (-3.15, 3.15)]; B.box(6.6, .5, .5, x, y+5.8, -19.6, .05, 'grey')
        for e in (-1.05, 1.05): B.beam((x+e, y+.06, -19.7), (x+e, y+.06, -25.7), .16, .1, 'dark')
        B.prism(side([(5.2, -25.6), (11.4, -25.6), (11.4, -19.7), (5.2, -19.7)], sg), y-.0, y+.02, 'deck', bottom=False)
        # the round trunk under the corner her high-angle gun stands on; ribs and a girder under the boat deck's edge
        X, z, _ = HA[1]; X *= sg; b = on(12, z); B.lathe([(.88, b-.05), (.88, BD-.1), (0, BD-.1)], X, 0, z-.4, 'y', 36, 'grey'); [B.ring(.89, .022, X, v, z-.4, 'y', 36, 4, 'grey') for v in (9.2, 11.6)]; B.lathe([(1.0, b-.02), (1.0, b+.24)], X, 0, z-.4, 'y', 36, 'dark')
        for i in range(10): a = 2*pi*i/10; B.push(T(X, BD-.12, z) @ RY(a)); B.side([(.8, 0), (2.62, 0), (2.62, -.12), (.86, -1.0)], .06, 0, mat='grey'); B.pop()
        [bracket(B, (sg*11.8, zz), (sg*13.35, zz), BD-.1, 1.0, .06) for zz in (-8.4, -11.0, -13.6)]
        B.lathe([(1.35, -.01), (1.35, .02), (0, .02)], X, BD, z, 'y', 32, 'deck'); [ready_box(B, sg*a, BD, zz, 1.0, .85, .48, w) for a, zz, w in ((9.0, -2.2, 0), (9.2, -6.4, sg*pi/2))]
        lines_on(B, [(sg*(x-.12), zz) for x, zz in BK[2:6]]+[(sg*(x-.1), zz) for x, zz in LB]+[(sg*9.8, -1.25), (sg*3.9, -1.25)], BD, every=1.5); lines_on(B, [(sg*x, zz+.1) for x, zz in BK[:3]], BD, every=1.5)
        # two cutters a side one over another beside the hangar, on chocks at her forecastle deck and under the boat deck's edge
        davit(B, sg*13.0, on(12.6, -9)-.0, -8.7, sg, 2.4, .9); davit(B, sg*13.0, on(12.6, -14)-.0, -13.9, sg, 2.4, .9); xx = sg*13.35; v = on(12.8, -11.3)+.62; B.whaleboat(xx, v, -11.3, 8.4, 1.7, 1.0, cover=True, gripes=(-2.2, 2.2)); [B.box(1.5, .5, .22, xx, v-.38, -11.3+e, .02, 'wood') for e in (-2.2, 2.2)]
        for x, z, r, h in ((5.6, -3.0, .32, .95), (10.8, -17.6, .3, .9), (5.0, -21.4, .3, .9), (2.2, -13.0, .3, .9), (10.9, -9.6, .3, .9)): mushroom(B, sg*x, BD, z, r, h)
        hatch(B, sg*11.2, BD, -14.6, .9, 1.2); [raft_flat(B, sg*11.7, BD+.02, z, 1.5, 2.6) for z in (-11.4,)]
        [raft_wall(B, wall_at(B, 11.6, HG, 0, t, sg), 1.3, 2.4) for t in (.22, .42)] if False else None
    # between the two: the louvred face of her boiler room's uptakes, a door each side of it
    B.box(7.6, 3.4, .1, 0, y+3.2, -19.44, .03, 'grey'); B.box(4.6, 2.2, .06, 0, y+3.4, -19.52, .02, 'black'); [B.beam((-2.3, y+2.4+.22*i, -19.57), (2.3, y+2.4+.22*i, -19.57), .05, .07, 'grey') for i in range(10)]; [B.door(s*3.4, y+.14, -19.45, 'z-', .7, 1.6) for s in (1, -1)]


# ---- her boats, on the boat deck round her after funnel -----------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B); D = BD
    for x, z, l, b, h, kind in ((7.6, -11.4, 12.8, 3.0, 1.6, 'cabin'), (-7.6, -10.6, 12.8, 3.0, 1.6, 'open'), (4.05, -14.0, 11.6, 2.5, 1.35, 'cabin'), (.15, -16.6, 11.0, 2.5, 1.4, 'cabin'), (-3.9, -14.4, 9.6, 2.4, 1.25, 'open')):
        launch(B, x, D+.52, z, l, b, h, 0, cover=False, cabin=kind == 'cabin')
        with B.at(T(x, 0, z)):
            for e in (-.3, 0, .3): B.box(b*.86, .2, .24, 0, D+.1, l*e, .02, 'wood'); [B.beam((s*b*.42, D+.05, l*e), (s*b*.47, D+.95 if h > 1.45 else D+.7, l*e), .13, .13, 'wood') for s in (1, -1)]


# ---- her cranes ---------------------------------------------------------------------------------------------------------------------------
def cranes(out):
    A = P('Crane_Posts'); out.append(A); A.crease = 30
    for sg, s in ((1, 'Port'), (-1, 'Starboard')):
        x, z = sg*12.35, -17.4; b = on(12, z); A.lathe([(1.3, b-.05), (1.3, BD-.0), (1.45, BD+.05), (1.45, BD+.3), (0, BD+.3)], x, 0, z, 'y', 40, 'grey'); [A.ring(1.31, .024, x, v, z, 'y', 40, 4, 'grey') for v in (9.2, 11.4)]; A.lathe([(1.42, b-.02), (1.42, b+.24)], x, 0, z, 'y', 40, 'dark')
        with A.at(T(x, 0, z) @ RY(pi)): A.door(0, b+.12, 1.29, 'z+', .62, 1.55)
        with A.at(T(x, 0, z) @ RY(sg*pi*.5)): A.rungs(0, b+.3, BD-.1, 1.3, 'z+', .42, .33, .13)
        C = P(f'Crane_{s}'); out.append(C); C.crease = 28
        with C.at(T(x, BD+.32, z) @ RY(pi)): crane_rn(C, 0, 0, 0, .72)


# ---- her catapult, built across her ---------------------------------------------------------------------------------------------------------
CZ = -27.0


def catapult(out):
    K = P('Catapult_Track'); out.append(K); y = on(0, CZ)-.02; cat_track(K, y, CZ, 14.9, 1.0)
    for sg in (1, -1):
        o = side([(ME(CZ)-.1, CZ-2.4), (ME(CZ)-.1, CZ+2.4), (15.1, CZ+1.3), (15.1, CZ-1.3)], sg); K.prism(o, y-.62, y-.12, 'grey'); [bracket(K, (sg*(ME(CZ)-.02), z), (sg*14.9, z), y-.6, 1.5, .08) for z in (CZ-1.6, CZ, CZ+1.6)]
        K.lathe([(1.35, -.01), (1.35, .06), (1.25, .08), (0, .08)], sg*8.3, on(8.3, CZ), CZ, 'y', 40, 'dark'); K.bolts(20, 1.3, sg*8.3, on(8.3, CZ)+.07, CZ, r=.02)
        hatch(K, sg*2.4, on(2, -22.6), -22.6, 1.2, 1.5); K.box(1.2, .8, .9, sg*3.8, on(4, -30.2)+.4, -30.2, .06, 'grey'); [K.cyl(.32, .3, sg*3.8+e, on(4, -30.2)+.7, -30.2, 'x', 18, .02, 'grey') for e in (-.75, .75)]
        for x, z in ((12.2, -30.0), (4.2, -24.0)): mushroom(K, sg*x, on(x, z), z, .26, .8)


# ---- her after superstructure ----------------------------------------------------------------------------------------------------------------
VV = [(0, -69.6), (1.5, -69.3), (2.7, -68.2), (ME(-51.7)-.03, -51.75), (ME(-51.2)-.03, -51.2)]
A1 = [(0, -69.62), (1.5, -69.32), (2.72, -68.22), (5.35, -64.0), (5.35, -35.2)]
A2 = [(0, -61.4), (.7, -61.1), (4.6, -56.6), (4.6, -36.4)]
GP = [(5.3, -49.6), (9.9, -49.6), (11.6, -47.4), (11.6, -40.9), (5.3, -40.9)]
AH = lambda h, y0, y1, p, m='grey': p.prism(h[:1]+h[1:]+[(-x, z) for x, z in h[1:][::-1]], y0, y1, m, bottom=False, top=False)


def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 26; low = lambda x, z: L.deck(x, z, True)-.06; ful = lambda h: h+[(-x, z) for x, z in h[1:][::-1]]; FY = on(0, -50)-.02
    B.prism(ful(VV), low, FY-.05, 'grey', bottom=False, top=False); deck_plate(B, ful(VV), FY+.0, .1, 'wood'); AH(A1, FY-.1, R1-.06, B); footband(B, ful(A1), FY); deck_plate(B, [(x*1.006, z) for x, z in ful(A1)], R1, .11, 'wood')
    fit(B, VV, low, FY-.1, [(2, t, w) for t, w in ((.07, 's'), (.2, 'd'), (.33, 's'), (.45, 's'), (.56, 'g'), (.68, 's'), (.8, 'd'), (.92, 's'))]); fit(B, A1, FY, R1-.1, [(2, t, w) for t, w in ((.3, 's'), (.75, 's'))]+[(3, t, w) for t, w in ((.07, 's'), (.15, 'd'), (.23, 's'), (.33, 'g'), (.42, 's'), (.86, 's'), (.93, 'd'))])
    [B.port(s*x, FY+1.6, -35.2, 'z+', .16) for s in (1, -1) for x in (3.2, 4.6)]; [B.tube([(s*x*1.002, v, z) for x, z in VV[1:4]], .03, 5, 'grey') for s in (1, -1) for v in (6.0,)]
    # the great vents before it, two black mouths under slats
    B.box(5.0, 1.5, 2.1, 0, FY+.75, -34.2, .05, 'grey'); [(B.cube(1.9, .03, 1.5, s*1.2, FY+1.52, -34.2, 'black'), [B.beam((s*1.2-.95, FY+1.56, -34.85+.26*i), (s*1.2+.95, FY+1.56, -34.85+.26*i), .05, .08, 'grey') for i in range(6)]) for s in (1, -1)]
    for sg in (1, -1):
        o = side(GP, sg); B.prism(o, FY-.05, R1-.06, 'grey', bottom=False, top=False); footband(B, o, FY); deck_plate(B, o, R1, .11, 'deck'); fit(B, GP, FY, R1-.1, [(0, .4, 's'), (0, .78, 's'), (2, .15, 's'), (2, .38, 'd'), (2, .62, 's'), (2, .85, 's'), (3, .3, 's'), (3, .7, 's')], sg=(sg,))
        x, z, _ = HA[2]; B.lathe([(1.35, .0), (1.35, .02), (0, .02)], sg*x, R1, z, 'y', 32, 'deck'); [ready_box(B, sg*a, R1, zz, 1.0, .85, .48, w) for a, zz, w in ((6.2, -48.4, sg*pi/2), (6.1, -42.0, sg*pi/2), (10.6, -41.6, 0))]
        lines_on(B, [(sg*x, z) for x, z in ((5.5, -49.5), (9.85, -49.5), (11.5, -47.35), (11.5, -41.0), (5.5, -41.0))], R1, every=1.4); lines_on(B, [(sg*5.25, -40.7), (sg*5.25, -35.3)], R1, every=1.4); lines_on(B, [(sg*5.25, -49.7), (sg*5.25, -63.8)], R1, every=1.5)
        shield(B, side(A1[1:4], sg), R1-.05, R1+.8, every=1.0); lines_on(B, [(sg*(x-.12), z) for x, z in ((7.0, -61.0), (12.7, -51.9))], FY, every=1.5)
        B.rungs(sg*5.35, FY+.3, R1-.1, -52.6, X_(sg), .42, .33, .12); mushroom(B, sg*3.9, R1, -63.2, .28, .85); ready_box(B, sg*2.6, R1, -62.4, 1.0, .85, .48, 0); ready_box(B, sg*7.6, FY, -53.0, 1.1, .9, .5, 0); hatch(B, sg*8.0, FY, -56.4, .9, 1.2)
        B.stairs((sg*8.6, low(8.6, -61.4)+.06, -61.8), (sg*7.0, FY, -59.4), .7) if False else B.push(T(0, 0, 0)); B.pop() if True else None
        [mushroom(B, sg*a, R1, zz, .26, .8) for a, zz in ((4.95, -59.0),)]
    [lines_on(B, [(-5.2, -35.35), (5.2, -35.35)], R1, every=1.4)]
    # the house on that
    o = ful(A2); AH(A2, R1-.01, R2-.06, B); footband(B, o, R1); deck_plate(B, [(x*1.05, z-(.25 if z < -58 else -.15 if z > -40 else 0)) for x, z in o], R2, .11); [B.tube([(x*1.002, 11.2, z) for x, z in o], .025, 4, 'grey', closed=True)]
    fit(B, A2, R1, R2-.1, [(1, t, w) for t, w in ((.2, 's'), (.5, 'g'), (.8, 's'))]+[(2, t, w) for t, w in ((.05, 's'), (.13, 'd'), (.21, 's'), (.3, 's'), (.38, 'g'), (.47, 's'), (.55, 'd'), (.63, 's'), (.72, 'l'), (.81, 's'), (.9, 'd'), (.96, 's'))]); [B.port(s*x, R1+1.6, -36.4, 'z+', .16) for s in (1, -1) for x in (1.2, 3.6)]; [B.door(s*2.4, R1+.12, -36.4, 'z+', .68, 1.6) for s in (1, -1)]
    [lines_on(B, [(s*4.7, -36.35), (s*4.7, -56.6), (s*.8, -61.2)], R2, every=1.5) for s in (1, -1)]; lines_on(B, [(-4.6, -36.35), (4.6, -36.35)], R2, every=1.5); lines_on(B, [(-.8, -61.3), (.8, -61.3)], R2, every=1.2)
    # on its roof: the after control's house, the trunk and the round head of her after high-angle director, its stays
    h = [(2.3, -50.2), (2.3, -43.6)]; o = both(h); B.prism(o, R2-.01, 14.75, 'grey', bottom=False, top=False); footband(B, o, R2, .18); deck_plate(B, [(x*1.06, -46.9+(z+46.9)*1.03) for x, z in o], 14.8, .08); fit(B, h, R2, 14.7, [(0, t, w) for t, w in ((.12, 's'), (.32, 'd'), (.52, 's'), (.7, 'g'), (.88, 's'))]) if False else [B.port(s*2.3, R2+1.4, z, X_(s), .15) for s in (1, -1) for z in (-49.2, -47.4, -45.6, -44.4)]; [B.door(s*1.2, R2+.12, -43.6, 'z+', .64, 1.6) for s in (1, -1)]
    z = -46.9; B.lathe([(.85, 14.75), (.85, 17.5), (0, 17.5)], 0, 0, z, 'y', 32, 'grey'); [B.ring(.86, .022, 0, v, z, 'y', 32, 4, 'grey') for v in (15.6, 16.6)]
    for a in (pi/4, 3*pi/4, 5*pi/4, 7*pi/4): B.tube([(2.0*math.sin(a), 14.8, z+2.0*math.cos(a)), (.8*math.sin(a), 17.2, z+.8*math.cos(a))], .07, 8, 'grey')
    B.lathe([(.8, 0), (1.05, .3), (1.05, 1.35), (.98, 1.42), (.88, 1.85), (.55, 2.2), (0, 2.32)], 0, 17.5, z, 'y', 36, 'grey'); [B.ring(1.055, .024, 0, 17.5+v, z, 'y', 36, 4, 'grey') for v in (.35, 1.35)]; B.cyl(.19, 3.6, 0, 18.45, z+.2, 'x', 20, .02, 'grey'); [B.cyl(.22, .3, s*1.7, 18.45, z+.2, 'x', 20, .015, 'grey') for s in (1, -1)]; B.box(.66, .32, .2, 0, 18.4, z-1.02, .03, 'grey'); B.cube(.5, .18, .03, 0, 18.4, z-1.13, 'glass'); B.push(T(0, 0, z) @ RY(pi)); B.rungs(0, 14.95, 17.4, .85, 'z+', .4, .33, .12); B.pop()
    # her after pom-pom's stand
    z, y = PA; B.lathe([(2.35, R2-.01), (2.35, y-.12), (2.75, y-.04), (2.75, y), (0, y)], 0, 0, z, 'y', 52, 'grey'); B.lathe([(2.5, .004), (0, .004)], 0, y, z, 'y', 44, 'deck'); shield(B, ring_of(0, z, 2.72, n=40), y-.1, y+.85, closed=True, every=1.1)
    for s in (1, -1): ready_box(B, s*3.6, R2, -52.4, 1.0, .85, .48, s*pi/2); mushroom(B, s*3.8, R2, -48.0, .26, .8); mushroom(B, s*2.4, R2, -58.2, .26, .8); pomdir(B, s*3.3, R2, -57.2, pi-s*.4); ready_box(B, s*3.9, R2, -44.6, .95, .85, .48, s*pi/2)


# ---- her mainmast: a pole and two legs, two platforms -----------------------------------------------------------------------------------------
MM, MS = -35.9, 29.9
def leg2(q, v): t = (v-R2)/(28.4-R2); return (q*lerp(3.0, .4, t), v, lerp(-41.4, -36.6, t))


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; M_.tube([(0, R1, MM), (0, MS+.1, MM)], .42, 26, 'grey'); [M_.ring(.43, .028, 0, v, MM, 'y', 26, 4, 'grey') for v in (16, 22, 27)]
    for q in (1, -1):
        M_.tube([leg2(q, R2), leg2(q, 28.4)], .26, 18, 'grey'); M_.lathe([(.5, 0), (.5, .1), (.33, .2), (0, .2)], leg2(q, R2)[0], R2, -41.4, 'y', 20, 'grey')
        for v in (17.4, 23.6): x, y, z = leg2(q, v); M_.tube([(x, y, z), (0, y, MM)], .06, 8, 'grey')
        M_.tube([leg2(q, 23.6), leg2(-q, 23.6)], .06, 8, 'grey') if q > 0 else None
    ladder(M_, lambda v: (0, MM), 13.2, MS-.2, .42, 1)
    # the platform of her lamps, then that of her half-inch guns over it: a lobe a side, hung from the mast and its legs
    for y, X, r, zz, sc in ((LP, 2.7, 1.5, -40.0, .95), (MGP, MG[1][0], 1.75, MG[1][1], .85)):
        lob = lambda s: [(s*(X+r*math.cos(t)), zz+r*math.sin(t)) for t in zz_(-2.5, 1.7, 22)]
        o = lob(1)+[(1.6, -36.4), (.9, -35.1), (-.9, -35.1), (-1.6, -36.4)]+lob(-1)[::-1]; deck_plate(M_, o, y, .1); shield(M_, o, y-.12, y+sc, closed=True, every=1.1)
        for s in (1, -1):
            for t in (-.9, .1, 1.1): M_.push(T(s*X*.5, y-.1, zz+.4) @ RY(math.atan2(s*(X*.5+r*math.cos(t)), r*math.sin(t)-.4))); M_.side([(.3, 0), (X*.5+r*.9, 0), (X*.5+r*.9, -.1), (.4, -1.2)], .06, 0, mat='grey'); M_.pop()
            M_.tube([(s*(X+.4), y-.1, zz-.6), (leg2(s, y-2.0)[0], y-2.0, leg2(s, y-2.0)[2])], .07, 8, 'grey')
    starfish(M_, MM, MS, [(.9, -39.6), (2.2, -38.2), (1.3, -36.6), (2.4, -34.6), (1.2, -33.2)]); M_.box(2.0, 2.2, 1.9, 0, MS+1.15, -34.3, .06, 'grey'); [M_.port(s*1.0, MS+1.3, -34.3, X_(s), .16) for s in (1, -1)]; M_.lathe([(.12, 0), (.12, .9), (.07, 1.0), (.07, 2.2), (0, 2.2)], 0, MS+2.2, -34.3, 'y', 12, 'grey'); M_.rod((-.7, MS+4.2, -34.3), (.7, MS+4.2, -34.3), .03, 5, 'dark')
    zt = MM-1.1; r = table([(25.6, .19), (36, .13), (45.8, .055)]); pole(M_, (0, 25.4, zt), (0, 45.8, zt), r); [M_.box(.75, .4, 1.6, 0, v, MM-.5, .05, 'grey') for v in (25.7, 28.6)]; ladder(M_, lambda v: (0, zt), MS+.6, 37.0, .15, -1)
    o = [(1.0, zt-.9), (1.0, zt+.9)]; slab(M_, o, 38.6, th=.07); lines_on(M_, both(o)+[(1.0, zt-.9)], 38.6, h=.9, every=.9); [M_.beam((s*.9, 38.5, zt+e), (0, 36.9, zt), .06, .06, 'grey') for s in (1, -1) for e in (-.8, .8)]; yard_on(M_, 38.3, zt-.25, 3.0, .055); yard_on(M_, 42.6, zt-.15, 1.9, .045); yard_on(M_, MS-.4, MM-2.0, 5.2, .07)
    M_.tube([(0, 25.6, MM-.4), (0, 29.6, -42.9)], .09, 10, 'grey'); M_.rod((0, 29.6, -42.8), (0, 37.0, zt-.1), .014, 4, 'rail'); M_.lathe([(.1, 0), (.15, .1), (.1, .26), (0, .3)], 0, 45.8, zt, 'y', 14, 'dark')


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for sg in (1, -1):
        for x, z, r, h in ((9.4, -65.2, .4, .95), (7.4, -71.8, .38, .95), (8.4, -78.6, .4, .85), (7.2, -84.6, .36, .85), (5.4, -89.8, .36, .85), (5.0, -95.0, .34, .8), (3.4, -103.0, .3, .8), (2.4, -109.0, .28, .75), (10.8, -57.4, .34, .85)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z, a in ((8.6, -72.6, 0), (6.6, -87.4, 0), (4.8, -92.6, 0), (9.9, -62.6, sg*.6)): ready_box(Q, sg*x, on(x, z), z, 1.1, .8, .55, a)
        for x, z in ((4.2, -88.4), (3.0, -100.2), (6.6, -68.6), (9.6, -68.2)): hatch(Q, sg*x, on(x, z), z, 1.0, 1.4)
        [davit(Q, sg*(ME(z)-.5), on(7, z), z, sg, 3.2, 1.6) for z in (-62.0, -73.6, -82.0)]
        hosereel(Q, sg*7.6, on(7.6, -76), -75.6, sg*pi/2, .34, .5); cable_drum(Q, sg*4.8, on(4.8, -99), -99.0, 0, .6, .9)
        for i in range(3): Q.cyl(.3, 1.0, sg*1.9, on(2, -114)+.42, -113.0-.72*i, 'x', 16, .03, 'grey')
        [Q.beam((sg*e, on(2, -114)+.08, -112.4), (sg*e, on(2, -114)+.08, -115.0), .1, .12, 'grey') for e in (1.5, 2.3)]
        # floats on their racks beside her after turret, ladders down from the forecastle deck
        for z in (-71.0, -74.4): raft_rack(Q, sg*(ME(z)-1.6), on(8, z), z, sg*pi/2, 1.0, 1.4, 2.8)
        x0, z0 = 8.35, -59.0; Q.stairs((sg*9.6, on(9.6, -61.6), -61.6), (sg*8.0, on(0, -50), -58.9), .7)
    capstan(Q, 0, -105.4, .85); hatch(Q, 0, on(0, -94.6), -94.6, 1.3, 1.6); hatch(Q, 0, on(0, -86.8), -87.4, 1.3, 1.6)
    a, b = -119.4, on(0, -119.4); e = .34; Q.tube([(e, b, a), (e, b+7.0, a-.5)], .065, 8, 'grey'); [Q.rod((e+q*.6, b, a+1.3), (e, b+3.0, a-.2), .03, 5, 'grey') for q in (1, -1)]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], e, b+7.0, a-.5, 'y', 12, 'grey')
    K_.gear(Q, [FR(z) for z in (-117, -108, -96, -80, -60)], [FR(z) for z in (-112, -100, -70)])
    zz = [lerp(-119.2, -52.8, i/44) for i in range(45)]
    for sg in (1, -1): lines_on(Q, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, every=1.8)
    lines_on(Q, [(-1.5, -119.9), (0, -120.6), (1.5, -119.9)], lambda x, z: MD(0, -119.5), every=1.6)


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    m = MM-1.1
    for q in (1, -1):
        span((q*5.5, CTP+.1, 20.1), (q*2.9, 38.35, m-.2), 1.2); span((q*2.4, CTP-.05, 21.0), (q*1.5, 38.35, m-.2), 1.3); span((q*.9, 41.2, 21.2), (q*1.8, 42.65, m-.1), 1.3)
        for t in (.35, .5, .65, .8, .94): x, z = lerp(1.3, 8.4, t), lerp(22.6, 18.4, t); w.rod((q*x, 30.95, z), (q*(5.0+1.8*t), D2+1.1, 19.4), .008, 3, 'rail')
        w.rod((q*.2, 44.0, m), (q*2.1, MS+.05, -38.2), .014, 4, 'rail'); w.rod((q*.3, MS-.4, MM), (q*12.4, on(12, -34)+.05, -34.0), .016, 4, 'rail'); w.rod((q*.45, 33.6, FM), (q*8.3, D2+.05, 20.8), .016, 4, 'rail')
        for (W, z0, z1, y0, top), X in zip(FU, (5.6, 9.0)):
            for e in (-1, 1): w.rod((q*W*.8, top-1.0, (z0+z1)/2+e*2.2), (q*X, y0+.05, (z0+z1)/2+e*3.4), .012, 3, 'rail')
    a = -119.4; w.rod((.34, on(0, -119)+6.9, a-.5), (0, on(0, -112)+.1, -112.0), .012, 3, 'rail')
