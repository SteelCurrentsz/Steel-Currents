"""Steel Currents: Naval Battles. USS Missouri (BB-63) as she fought in the Gulf in 1991: her nine 16-inch guns, six of her ten 5-inch twins, four Phalanx, eight armoured boxes of Tomahawks, sixteen Harpoons.

Her hull, her armoured tower, her lower houses and her great tower are the Iowa's (iowa.py, off the Navy's booklet of general plans for the Missouri herself), less every light gun of the war and what stood
about it. What the yard at Long Beach gave her in 1986 is drawn here: the closed bridge round her conning tower, the lattice mast over her forward funnel with the big air-search aerial on it, the
missile decks between and abaft her funnels, the mast on her after one, the dishes and the boxes that listen, the broad-band aerial in her eyes and the helicopter's circle on her quarterdeck. How those
parts lie is off a detailed model of the ship cut level by level; what they look like is off photographs of her under way in 1986-91."""
import iowa as I
from iowa import *
from usn_modern import *
from usn_modern import phalanx, abl
import usn_modern as um, superbb as sb
from usn_walls import Wall
from fine import framed, screen, louvre, grating, steam, cage, big_glasses
from usn_late import Line
from usn_decks import nose as nose2
import usn_decks as uv
from usn_fine import mk37f, mk38f

none = lambda *a, **k: None
QP = 13.42; TH = 17.02                                                             # the deck her forward Tomahawks lie on, the roof her after Phalanx stand on
UPP_ = I.UPP[:1]
TT = [(55.5, y(55.5)), (74.0, y(64.1)), (160.8, y(58.9))]
SEATS = [('t406c3', 'Turret_1', 0, TT[0][1], Z(TT[0][0]), 0), ('t406c3', 'Turret_2', 0, TT[1][1], Z(TT[1][0]), 0), ('t406c3m', 'Turret_3', 0, TT[2][1], Z(TT[2][0]), pi)]
PX = [(5.4, PH+.02, 7.35, 1.16), (5.4, TH+.02, -21.9, 1.9)]
BOX = [(4.95, QP+.15, -14.35, pi/2), (4.95, QP+.15, -17.45, pi/2), (6.0, FB+.15, -39.8, .56), (6.0, FB+.15, -44.5, .56)]     # the boxes: each hinge, the way it lies
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, a) in enumerate(UPP_): SEATS.append(('s38t', f'Five_{s}1', sg*w*FT, S2+RING, Z(f), sg*a))
    for i, (w, f, a) in enumerate(I.LOW): SEATS.append(('s38t', f'Five_{s}{i+2}', sg*w*FT, S1+RING, Z(f), sg*a if a < 3 else a))
    for i, (x, v, z, a) in enumerate(PX): SEATS.append(('cwp', f'Phalanx_{s}{i+1}', sg*x, v, z, sg*pi/2))
    for i, (x, v, z, a) in enumerate(BOX): SEATS.append(('abl', f'Box_{s}{i+1}', sg*x, v, z, sg*a))
KINDS = {**{k: us.KINDS[k] for k in ('t406c3', 's38t')}, 't406c3m': us.KINDS['t406c3'], 'cwp': um.KINDS['cwp'], 'abl': um.KINDS['abl']}
SHEET = {'more': {'cwp': 'ciws: true'}, 'main': ['t406c3', 't406c3m'], 'sec': ['s38t'], 'names': ['A', 'B', 'Y'], 'aa': [('cwp', 'Phalanx CIWS', 20, .02, 1800, 'ciws', (-.44, 1.4), ['Her four Phalanx.'])]}
FIT = dict(seed=63, dense=1.2, bridges=('Bridge', 'Bridge_1986', 'Tower', 'After_Control'))
VIEWS = {**I.VIEWS, 'missiles': ((40, 30, -8), (0, 14, -24), 36), 'missiles2': ((-34, 32, -62), (0, 13, -34), 40), 'front': ((0, 26, 82), (0, 19, 20), 34), 'topmast': ((40, 42, 34), (0, 36, 0), 34), 'aftmast': ((-36, 36, -64), (0, 28, -34), 40),
         'quarter2': ((-34, 26, -146), (0, 6, -112), 46), 'bow3': ((-24, 18, 144), (0, 7, 106), 40), 'wing': ((30, 24, 32), (3, 15, 12), 40), 'wing2': ((26, 26, -22), (3, 16, 0), 40), 'low': ((36, 14, 30), (6, 9, 4), 44), 'low2': ((38, 15, -48), (6, 9, -30), 46)}
LAMPS = []; HARPOONS = []


def less(fn, *a, skip=(), noop=(), **sub):
    """Draw one of the Iowa's own pieces without what the yard took out of her: `noop` names what is not drawn, `skip` which stairs, walls and brackets, `sub` puts another shape in a name's place."""
    keep = {k: getattr(I, k) for k in (*noop, *sub, 'rails', 'bracket')}; S, W = P.stairs, P.wall; gone = lambda h: h[2] < .8 or 2.6 < h[2] < 2.85 or 2.9 < h[2] < 5 and False or h[2] > 5
    try:
        for k in noop: setattr(I, k, none)
        for k, v in sub.items(): setattr(I, k, v)
        I.rails = lambda p, pts, v, holes=(), **k: rails(p, pts, v, holes=[h for h in holes if gone(h)], **k)
        I.bracket = lambda p, a_, b_, *r, **k: None if 'bracket' in skip and skip['bracket'](a_, b_) else bracket(p, a_, b_, *r, **k)
        if 'stairs' in skip: P.stairs = lambda s, a_, b_, *r, **k: None if skip['stairs'](a_, b_) else S(s, a_, b_, *r, **k)
        if 'wall' in skip: P.wall = lambda s, pts, *r, **k: None if skip['wall'](pts) else W(s, pts, *r, **k)
        return fn(*a)
    finally:
        P.stairs, P.wall = S, W
        for k, v in keep.items(): setattr(I, k, v)


WAR = ('raft_rack', 'oerlikon_seat', 'light_shield', 'mk51', 'mk22', 'seat4', 'lockers', 'five_drill')
MISSILE_DECK = [(3.6, 152.8), (8.4, 151.4), (11.3, 149.2), (13.4, 147.4), (22.4, 145.6), (34.0, 139.8), (34.0, 133.4), (8.7, 133.3), (8.7, 132.0), (8.7, 116.6), (8.7, 115.6)]


def bare(b, g):
    """Her triple turret with the war's floats taken off its flanks."""
    keep = bb.raft_flat; bb.raft_flat = none
    try: return us.KINDS['t406c3'][0](b, g)
    finally: bb.raft_flat = keep


def geared(s, F, chocks=(), bitts=(), vents=(), nets=(), rafts=()): return GEAR(s, F, chocks, bitts, vents)
GEAR = Deck.gear


def build():
    Deck.gear = geared; KINDS['t406c3'] = KINDS['t406c3m'] = (bare, 3)
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'wood' if z < Z(20.4) else 'deck'); H.crease = 40; out.append(H)
    I.underwater(out); less(I.sides, out, number=lambda p, L_, t, z, v, h: number(p, L_, '63', *((Z(17.0), y(43.5), 3.1) if h > 1.1 else (z, v-.3, 1.3)), lift=.05)); eyes(out)
    less(I.main_house, out, noop=WAR, skip={'bracket': lambda a, b: abs(b[0]) > 46*FT and not Z(93) < b[1] < Z(87)})
    less(I.first_house, out, noop=WAR, UPP=UPP_); less(I.second_house, out, noop=WAR, D3A=MISSILE_DECK, skip={'stairs': lambda a, b: a[2] < Z(130), 'bracket': lambda a, b: a[1] < Z(140)})
    less(I.flag_bridge, out, noop=WAR); I.conning(out); wings(out); bridge(out); less(I.tower_, out, noop=WAR+('radar_sg',), LAMPS=LAMPS, mk37=director, mk38=lambda p, x, v, z, fd=1: mk38f(p, x, v, z))
    funnels(out); foremast(out); missiles(out); aftermast(out); less(I.after, out, noop=WAR, D3A=MISSILE_DECK, mk37=director, mk38=lambda p, x, v, z, fd=1: mk38f(p, x, v, z, -1)); abaft(out); I.waist(out); about(out); quarterdeck(out); ropes(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t406c3': 30, 't406c3m': 30, 's38t': 30, 'cwp': 34, 'abl': 30})


def director(p, x, v, z, *a):
    """A Mk 37 with the round dish of the Mk 25 on its roof."""
    mk37f(p, x, v, z, 0); dish25(p, x, v+1.98, z-.35)


# ---- her forecastle -----------------------------------------------------------------------------------------------------------------------------------------------------------
def eyes(out):
    less(I.forecastle, out, noop=WAR+('tub', 'ready_box'), skip={'wall': lambda p: len(p) == 2})
    F = P('Bow_Aerial'); out.append(F); z = 109.6; v = MD(0, z); discone(F, 0, v, z, 7.4, 2.5); F.box(1.1, 1.0, .9, 0, v+.5, z-3.4, .04, 'grey'); F.door(0, v+.12, z-3.85, 'z-', .5, .8); F.tube([(0, v+.9, z-3.0), (0, v+1.6, z-1.0), (0, v+2.0, z-.3)], .06, 7, 'dark')
    for sg in (1, -1):
        um.lifeboat(F, sg*4.4, MD(4.4, 98.0), 98.0, sg*.2, 1); [us.mushroom(F, sg*x, MD(x, zz), zz, r, h) for x, zz, r, h in ((2.4, 90.0, .36, .9), (5.0, 83.0, .4, 1.0))]


# ---- the bridge her second yard gave her --------------------------------------------------------------------------------------------------------------------------------------------------
FRONT = [(5.45, 17.9), (3.75, 25.55), (2.35, 27.55)]                                # her port half: the box's after corner, its shoulder, its face
WING = [(2.9, 6.0), (4.6, 6.0), (4.6, 7.6), (7.3, 7.9), (7.3, 10.7), (6.55, 11.3), (6.25, 14.8), (5.5, 17.9)]


def bridge(out):
    """A closed box round the conning tower's head: plate to a man's chest, a row of windows right round, plate over them, a screened walk on its roof; two long wings aft of it over her five-inch."""
    B = P('Bridge_1986'); out.append(B); full = [(3.0, 17.9)]+FRONT+[(-x, z) for x, z in reversed(FRONT)]+[(-3.0, 17.9)]; run = FRONT+[(-x, z) for x, z in reversed(FRONT)]; ln = Line(run); y0 = 13.0; sill = NB+1.0; h = .84; top = PH+.02
    low = [(x*.97, 17.9+(z-17.9)*.985) for x, z in full]; B.prism(low, y0, y0+.02, 'grey', top=False); B.loft([[(x, y0, z) for x, z in low], [(x, y0+.42, z) for x, z in full], [(x, sill, z) for x, z in full]], 'grey', caps=False)
    deck_plate(B, M_([(3.0, 17.9)]+FRONT), NB+.004, .08); framed(B, ln, sill, h, .62, mull=.075, visor=.2, wipe=3); B.wall(run, sill+h, top, .06); [B.wall([(s*3.0, 17.93), (s*5.45, 17.93)][::s], sill-.03, top, .06) for s in (1, -1)]
    B.prism([(x*.95, 18.1+(z-17.9)*.965) for x, z in full], NB+.02, NB+.04, 'dark', bottom=False); [B.tube([(x*k, v, 17.9+(z-17.9)*k) for x, z in run], .03, 5, 'grey') for v, k in ((y0+.42, 1.004), (sill-.02, 1.006), (sill+h+.05, 1.006))]
    for t in (.1, .3, .5, .7, .9): B.push(ln.frame(ln.L*t, y0+1.1, .012)); B.box(.5, .5, .03, 0, 0, 0, .015, 'grey'); [stud(B, e*.2, f*.2, .02, .012, .01) for e in (-1, 1) for f in (-1, 1)]; B.pop()
    for t in (.2, .42, .58, .8): B.push(ln.frame(ln.L*t, y0+.44, .01)); B.box(.05, .54, .05, 0, .27, .02, .01, 'grey'); B.pop()
    # its roof, the screen round it with a lip that turns the wind up, the two tall whips at its face, chart tables, repeaters
    deck_plate(B, M_([(3.03, 17.85), (5.55, 17.85), (3.84, 25.62), (2.4, 27.66)]), top, .1); o = [(5.4, 18.1), (3.72, 25.5), (2.3, 27.5)]; o = o+[(-x, z) for x, z in reversed(o)]; screen(B, o, top-.08, top+1.18, every=.95); l2 = Line(o)
    a = [l2.at(l2.L*(.1+.8*i/24)) for i in range(25)]; B.tube([(x*1.05, top+1.5, 18+(z-18)*1.03) for x, z in a], .035, 5, 'grey'); [B.beam((x, top+1.1, z), (x*1.05, top+1.5, 18+(z-18)*1.03), .03, .04, 'grey') for x, z in a[::2]]
    for p_, q_ in zip(a, a[1:]): v = [(p_[0]*1.004, top+1.2, p_[1]+.02), (q_[0]*1.004, top+1.2, q_[1]+.02), (q_[0]*1.05, top+1.49, 18+(q_[1]-18)*1.03), (p_[0]*1.05, top+1.49, 18+(p_[1]-18)*1.03)]; B.add(v, [(0, 1, 2, 3)], 'grey'); B.add([(x, y_-.02, z-.02) for x, y_, z in v], [(3, 2, 1, 0)], 'grey')
    B.box(4.0, .05, .5, 0, sill+h+.3, 27.86, .015, 'grey'); [B.beam((q*1.4, sill+h-.1, 27.62), (q*1.4, sill+h+.27, 28.0), .05, .06, 'grey') for q in (-1, 0, 1)]; [whip(B, q*1.5, sill+h+.33, 27.86, 9.6, (q*.4, 1.4)) for q in (-1, 1)]
    for sg in (1, -1):
        pelorus(B, sg*3.7, top, 22.6); pelorus(B, sg*1.5, top, 26.4) if sg > 0 else lookout(B, -1.5, top, 26.0, -.2); big_glasses(B, sg*4.3, top, 20.6, sg*1.1); B.locker(sg*3.4, top, 18.6, 1.2, .9, .45, 0, 'grey'); [B.tube([(sg*(.5+.14*k), top, 26.9), (sg*(.5+.14*k), top+1.0, 26.9), (sg*(.5+.14*k), top+1.14, 27.02)], .03, 6, 'brass') for k in (0, 1)]
        B.box(.5, .8, .34, sg*2.7, top+.95, 25.6, .03, 'grey'); B.beam((sg*2.7, top, 25.6), (sg*2.7, top+.6, 25.6), .08, .08, 'grey')
        # her wings: deck, screen, struts down to the deck under them, her lights
        w = side(WING, sg); deck_plate(B, w, NB-.004, .1); s_ = side([(x, z) for x, z in WING[2:]], sg); screen(B, [(a*.996, b) for a, b in s_], NB-.1, NB+1.16, every=1.0); lines_on(B, [(sg*4.5, 6.1), (sg*4.5, 7.6)], NB, every=1.0)
        [knee(B, (sg*3.0, z), (sg*x, z), NB-.1, 1.3, .06, True) for z, x in ((9.2, 7.1), (12.6, 6.3), (15.6, 5.9))]; [pillar(B, sg*x, FB, NB-.1, z, .08) for x, z in ((6.9, 8.3), (6.1, 11.8), (5.8, 15.0))]
        signal12(B, sg*6.5, NB, 9.2, sg*pi/2, 1.25); signal12(B, sg*5.7, NB, 13.6, sg*pi/2, 1.25); pelorus(B, sg*5.4, NB, 16.0); flagbag(B, sg*4.7, NB, 11.6, 1.7); B.box(.5, .9, .3, sg*3.2, NB+.9, 14.4, .03, 'grey'); lookout(B, sg*6.6, NB, 10.0+.6, sg*pi/2) if sg < 0 else None
        # the walk abreast her tower's casing, one level under her tower's deck
        q = side([(2.5, -7.4), (4.5, -7.4), (4.5, 6.0), (2.5, 6.0)], sg); deck_plate(B, q, NB, .09); lines_on(B, [(sg*4.42, 5.9), (sg*4.42, -7.3), (sg*2.7, -7.3)], NB, every=1.5); [knee(B, (sg*2.55, z), (sg*4.45, z), NB-.09, 1.0, .05, True) for z in (4.6, 2.0, .8, -5.2)]
        B.stairs((sg*3.7, FB, 1.2), (sg*3.7, NB, 3.6), .62); B.stairs((sg*3.3, NB, 10.2), (sg*3.3, PH, 12.6), .6)
    # the houses at her bridge's own level: the pilothouse behind the tower, the casing her forward funnel shares with it
    hs = I.H3+[(8.3*FT, Z(99.3)), (2.95, Z(99.3)), (2.95, 18.0)]; B.prism(mirror(hs), NB-.02, PH-.09, 'grey', top=False, bottom=False); [B.tube([(x*1.003, v, z) for x, z in mirror(hs)], .035, 5, 'grey', closed=True) for v in (NB+.05,)]
    W = Wall(B, [(2.95, Z(99.3)), (2.95, 17.8)], NB, PH-.1); W.door(W.z(9.6), W.z(16.6)); W.fill(7, ('jbox', 'pipes', 'lamp', 'hose', 'stow'), .3, .6); W.ports(1.4, 1.5, .17); W.plates(1.8)
    V = Wall(B, [(2.55, -6.4), (2.55, 6.4)], NB, PH-.1); V.door(V.z(4.4)); V.fill(9, ('pipes', 'jbox', 'duct', 'hose', 'stow', 'spares'), .3, .7); V.plates(2.0)
    [B.port(s*4.2, NB+1.55, 17.93, 'z-', .17) for s in (1, -1)]; [B.door(s*4.9, NB+.12, 17.93, 'z-', .66, 1.5) for s in (1, -1)]


def wings(out):
    """Beside her tower: the forward pair of Phalanx on their stage, her side directors on lattices where a box of a house was, the stage of her listening boxes."""
    A = P('Phalanx_Stage'); out.append(A)
    for sg in (1, -1):
        x, v, z, _ = PX[0]; deck_plate(A, side([(2.5, 5.45), (7.1, 5.45), (7.1, 9.45), (2.9, 9.45)], sg), PH+.012, .14); lines_on(A, side([(2.8, 9.38), (7.02, 9.38), (7.02, 5.52), (4.0, 5.52)], sg), PH+.01, every=1.35)
        [knee(A, (sg*2.55, e), (sg*7.0, e), PH-.13, 1.7, .08, True) for e in (6.1, 7.6, 9.0)]; [A.beam((sg*2.6, PH-.24, e), (sg*7.05, PH-.24, e), .1, .22, 'grey') for e in (5.6, 9.3)]; [pillar(A, sg*6.8, NB, PH-.13, e, .08) for e in (8.4,)]
        x, z = sg*17.8*FT, Z(107.9); A.push(T(x, 0, 0)); uv.lattice(A, (1.3, 1.3), (1.3, 1.3), S2, PH-.1, 4, .09, z); A.pop(); A.box(2.2, 2.1, 2.2, x, S2+1.05, z, .04, 'grey'); put(A, T(x+sg*1.11, S2+.12, z) @ RY(sg*pi/2), P.door, 0, 0, 0, 'z+', .66, 1.5); A.tube([(x, S2+2.0, z), (x, PH-.1, z)], .2, 12, 'grey')
        whip(A, sg*6.6, PH, -4.6, 8.0, (sg*.8, 0)); wsc3(A, sg*6.2, PH, -5.9, sg*2.2, .62); [srboc_locker(A, sg*4.4, FB, 1.6-3*k, sg*pi/2) for k in (0,)]


# ---- her funnels --------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def funnels(out):
    A = P('Funnel_Forward'); out.append(A); B0 = y(113.4); c = I.tr(112.0, 105.6, 7.7, m=.5, a=.8); A.prism(mirror(c), B0-.04, y(114.6), 'grey', bottom=False, top=False); smoke_cap(A, Z(112.0), Z(105.6), 7.7*FT, y(114.6), (y(119.6), y(128.6)), Z(107.1), Z(109.0), 1.62, 1.95); A.tube([(x*1.01, y(114.6), z) for x, z in mirror(c)], .05, 6, 'grey', closed=True); skirt(A, c, B0, 1.0)
    C = P('Funnel_After'); out.append(C); h = I.tr(134.0, 126.1, 8.2, m=.5, a=.8); T0 = y(111.9); C.prism(mirror(h), QP-.05, T0, 'grey', bottom=False, top=False); C.prism(mirror(h), FB-.02, QP-.04, 'grey', bottom=False, top=False); C.prism(mirror(h), T0-.001, T0, 'grey', bottom=False); [C.tube([(x*1.003, v, z) for x, z in mirror(h)], .035, 5, 'grey', closed=True) for v in (QP+.06, PH, U1, y(105.4), T0)]
    k = I.tr(133.6, 127.0, 7.6, m=.5, a=.8); C.prism(mirror(k), T0-.02, y(113.6), 'grey', bottom=False, top=False); smoke_cap(C, Z(133.6), Z(127.0), 7.6*FT, y(113.6), (y(117.4), y(126.6)), Z(128.6), Z(130.5), 1.62, 1.95); skirt(C, h, T0, .0)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; intake(A, (8.38*FT, Z(108.6)), (8.38*FT, Z(105.4)), y(99.6), y(104.8), 4, 2, (sg,)); intake(A, (8.38*FT, Z(108.6)), (8.38*FT, Z(105.4)), y(107.2), y(112.2), 4, 2, (sg,))
        intake(C, (8.17*FT, Z(131.2)), (8.17*FT, Z(128.9)), y(100.0), y(106.4), 3, 2, (sg,)); intake(C, (8.17*FT, Z(129.9)), (8.17*FT, Z(128.0)), TH+.4, y(97.4), 3, 1, (sg,)); C.rungs(sg*8.2*FT, FB+.3, T0-.1, Z(130.6), X, .42, .34, .11)
        for f, r in ((132.6, .13), (127.6, .1)): w = next(a for a, b in h if b >= Z(f)); C.tube([(sg*(w+r*.7), QP+.3, Z(f)), (sg*(w+r*.7), y(110.6), Z(f)), (sg*(w*.9), y(112.6), Z(f))], r, 9, 'grey'); [C.cube(.12, .06, r*2+.12, sg*(w+.04), y(e), Z(f), 'grey') for e in (90, 98, 106)]
    # the bar across the after funnel's shoulders, the dome out ahead of it
    z = -24.5; v = 27.7; C.beam((-4.6, v, z), (4.6, v, z), .26, .3, 'grey'); [C.rod((s*3.4, v-.1, z), (s*1.9, 23.0, z-1.5), .08, 7, 'grey') for s in (1, -1)]; [C.rod((s*1.2, v, z), (s*1.2, 23.0, z-.9), .08, 7, 'grey') for s in (1, -1)]
    deck_plate(C, M_([(1.5, z-.7), (1.5, z+2.9)]), v+.17, .1, 'dark'); [C.beam((s*1.1, v+.06, z+2.8), (s*1.1, 23.3, z-.7), .1, .12, 'grey') for s in (1, -1)]; lines_on(C, [(1.45, z-.6), (1.45, z+2.8), (-1.45, z+2.8), (-1.45, z-.6)], v+.17, h=.95, every=1.1); dome(C, 0, v+.17, z+1.5, 1.08); [um.whip(C, s*4.4, v+.15, z, 5.0) for s in (1, -1)]; [whip9(C, s*2.6, v+.3, z, 1.2) for s in (1, -1)]


def M_(half): return mirror(half)


# ---- her foremast ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def foremast(out):
    """Two legs that straddle her forward funnel from the deck beside it, leaning in and forward, a third standing on the head of her tower; five bays of lattice between; the spread platform they carry."""
    A = P('Foremast'); out.append(A); R = .17; lg = lambda v: (lerp(3.35, 2.45, (v-PH)/(39.8-PH)), lerp(-6.4, -2.3, (v-PH)/(39.8-PH))); fz = lambda v: lerp(.4, 1.1, (v-27)/13)
    pt_ = lambda k, v: (0, v, fz(v)) if k == 0 else (k*lg(v)[0], v, lg(v)[1])
    for s in (1, -1): A.tube([pt_(s, PH), pt_(s, 28), pt_(s, 39.8)], R, 12, 'grey'); A.lathe([(.42, 0), (.42, .06), (.3, .12), (.22, .4)], s*3.35, PH, -6.4, 'y', 16, 'grey'); [A.rod(pt_(s, v), (s*2.45, v-.3, max(-7.4, min(-1.0, pt_(s, v)[2]))), .07, 6, 'grey') for v in (19.6, 22.6)]
    A.tube([pt_(0, 26.6), pt_(0, 40)], R, 12, 'grey'); A.beam((0, 26.7, .5), (0, 27.0, 1.9), .2, .26, 'grey'); [A.rod((s*.0, 26.8, .45), pt_(s, 26.6), .1, 8, 'grey') for s in (1, -1)]; A.beam((0, 31.0, .85), (0, U6-.1, 2.6), .16, .2, 'grey')
    vv = [26.6, 29.9, 33.2, 36.5, 39.6]
    for a, b in zip(vv, vv[1:]):
        for s in (1, -1): A.rod(pt_(0, a), pt_(s, b), .075, 7, 'grey') if vv.index(a) % 2 else A.rod(pt_(s, a), pt_(0, b), .075, 7, 'grey'); A.rod(pt_(s, b), pt_(0, b), .085, 8, 'grey')
        A.rod(pt_(1, b), pt_(-1, b), .085, 8, 'grey'); A.rod(pt_(1, a), pt_(-1, b), .065, 6, 'grey') if vv.index(a) % 2 else A.rod(pt_(-1, a), pt_(1, b), .065, 6, 'grey')
    for v, w in ((33.2, 2.45), (36.5, 2.4)):                                              # two small stages on the way up, what stands on them
        q = [(-2.3, lg(v)[1]-.2), (2.3, lg(v)[1]-.2), (2.3, lg(v)[1]-1.5), (-2.3, lg(v)[1]-1.5)]; deck_plate(A, q[::-1], v+.06, .06, 'dark'); lines_on(A, [q[0], q[3], q[2], q[1]], v+.06, h=.9, every=1.2); [knee(A, (s*2.2, lg(v)[1]), (s*2.2, lg(v)[1]-1.4), v, .8, .05) for s in (1, -1)]
    sps67(A, 0, 36.56, -4.0, .5, 2.4); [um.sps67(A, 0, 33.3, -4.6, .2, 1.5)]; A.box(.7, .8, .5, 1.4, 33.7, -4.4, .04, 'grey')
    # the platform: pointed forward, cut off square aft, its girders and struts under it
    v = 40.1; pf = [(2.9, -5.2), (2.9, 1.4), (1.3, 3.2), (.45, 6.6)]; deck_plate(A, M_(pf), v, .16, 'dark'); lines_on(A, M_([(2.82, -5.1), (2.82, 1.4), (1.25, 3.1)]), v, every=1.4); [A.beam((-2.8, v-.24, z), (2.8, v-.24, z), .12, .2, 'grey') for z in (-5.0, -2.4, 1.2)]; [A.beam((s*2.4, v-.24, -5.1), (s*2.4, v-.24, 1.3), .12, .2, 'grey') for s in (1, -1)]; A.beam((0, v-.22, 1.0), (0, v-.16, 6.5), .16, .2, 'grey')
    for s in (1, -1): A.rod(pt_(s, 35.6), (s*2.6, v-.2, -5.0), .09, 7, 'grey'); A.rod(pt_(0, 36.8), (s*2.4, v-.2, 1.2), .08, 7, 'grey'); A.rod(pt_(s, 34.4), (s*3.4, v-.9, 1.4), .07, 6, 'grey'); A.box(.42, 1.5, .42, s*3.35, v-.8, 1.4, .04, 'grey'); A.lathe([(.3, 0), (.34, .3), (.34, .9), (.2, 1.1), (0, 1.12)], s*3.35, v-.05, 1.4, 'y', 18, 'grey')
    A.rod(pt_(0, 37.4), (0, v-.24, 4.4), .08, 7, 'grey'); sps49(A, 0, v, -1.9, .35); A.lathe([(.16, 0), (.16, .5), (.3, .56), (.3, .9), (0, .94)], 0, v, 5.6, 'y', 18, 'grey'); sps67(A, 0, v+.9, 5.6, .9, 1.7)
    for z, w, e in ((-5.0, 6.9, .1), (1.3, 6.9, .1), (-2.4, 5.4, .08)):                          # her yards
        A.rod((-w, v-.1, z), (w, v-.1, z), e, 8, 'grey'); [A.rod((s*w*.8, v-.1, z), (s*2.6, v-1.9, z), .05, 6, 'grey') for s in (1, -1)]
        for s in (1, -1):
            for k in (.62, .8, .98): A.lathe([(.05, -.3), (.05, .5), (.1, .54), (.1, .95), (0, 1.0)], s*w*k, v-.1, z, 'y', 10, 'dark' if k == .8 else 'grey')
    A.tube([(0, v, -4.7), (0, v+7.4, -4.9)], .1, 9, 'grey'); [A.rod((s*1.6, v, -5.0), (0, v+3.4, -4.8), .045, 5, 'grey') for s in (1, -1)]; A.rod((-1.6, v+5.2, -4.85), (1.6, v+5.2, -4.85), .05, 6, 'grey'); [A.lathe([(.05, 0), (.05, .3), (.11, .34), (.11, .7), (0, .74)], s*1.5, v+5.2, -4.85, 'y', 10, 'grey') for s in (1, -1)]; A.lathe([(.2, 0), (.24, .1), (.24, .5), (0, .56)], 0, v+7.4, -4.9, 'y', 14, 'grey')
    A.rungs(0, 27.0, 39.6, fz(33)+.2, 'z+', .4, .34, .1)
    # on her tower: the boxes that listen on their stages either side, the dish ahead on its long boom
    B = P('Tower_1986'); out.append(B)
    for sg in (1, -1):
        deck_plate(B, side([(2.4, 2.6), (4.2, 2.9), (4.5, 3.6), (4.5, 5.9), (3.0, 6.6)], sg), U6+.02, .12, 'dark'); [knee(B, (sg*2.1, z), (sg*4.4, z), U6-.1, 1.7, .07, True) for z in (3.3, 4.6, 5.7)]; slq32(B, sg*3.85, U6+.03, 4.55, sg*pi/2, True)
        um.whip(B, sg*2.9, U6+.02, 8.0, 5.2, (sg*.5, .5)); B.box(.6, .9, .5, sg*2.6, U6+.6, 2.2, .04, 'grey')
    v = 28.2; B.beam((0, v, 8.2), (0, v, 14.4), .8, .3, 'grey'); [B.rod((s*.7, v-2.6, 8.35), (s*.36, v-.1, 12.6), .08, 7, 'grey') for s in (1, -1)]; [B.rod((s*.36, v-.1, z), (s*.36, v+1.0, z), .02, 4, 'rail') for s in (1, -1) for z in (8.9, 10.1, 11.3, 12.3)]; [B.rod((s*.36, v+e, 8.6), (s*.36, v+e, 12.4), .016, 4, 'rail') for s in (1, -1) for e in (.55, 1.0)]
    o = um.ring_of(0, 14.0, 1.5, n=24); deck_plate(B, o, v+.17, .1, 'dark'); lines_on(B, [(a, b) for a, b in o if b > 12.9 or abs(a) > .6], v+.17, h=.9, every=1.0); dome(B, 0, v+.17, 14.0, 1.05)


# ---- her missile decks -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def missiles(out):
    A = P('Missile_Deck'); out.append(A); w0, w1 = 26.2*FT, 13.2; zf, zb, ze = Z(117.9), -19.4, Z(130.2); body = [(2.62, ze), (w0, ze), (w0, zf), (6.0, zf+1.5), (2.62, zf+1.5)]
    A.prism(M_(body), FB-.02, QP-.12, 'grey', top=False, bottom=False); W = Wall(A, [(w0, ze+.1), (w0, zf-.1)], FB-.9, QP-.1); W.plates(2.3)
    o = [(9.6, -31.7), (9.6, zb), (w1, zb), (w1, -12.3)]; deck_plate(A, M_([(2.6, -31.7)]+o), QP, .16); rl = [(2.8, -31.6), (9.5, -31.6), (9.5, zb-.1), (13.1, zb-.1), (13.1, -12.4), (7.4, -12.4)]
    lines_on(A, [(7.4, -12.4), (-7.4, -12.4)], QP, every=1.5)
    for sg in (1, -1):
        lines_on(A, [(sg*a, b) for a, b in rl], QP, every=1.5)
        for i in range(8):                                                                            # the girders that carry it out over her side, a sloping web on each, a stringer along their ends
            z = lerp(-12.7, zb+.3, i/7); A.beam((sg*(w0-.1), QP-.28, z), (sg*(w1-.05), QP-.28, z), .1, .24, 'grey'); knee(A, (sg*w0, z), (sg*(w1-.15), z), QP-.38, 1.9, .07, True)
        A.beam((sg*(w1-.05), QP-.3, zb+.1), (sg*(w1-.05), QP-.3, -12.4), .1, .3, 'grey'); [knee(A, (sg*w0, z), (sg*9.5, z), QP-.16, .8, .06, True) for z in (-21.4, -24.0, -26.6, -29.2)]
        for x, v, z, a in BOX[:2]: abl_bed(A, sg*x, QP, z, sg*a)
        for x, v, z, a in BOX[2:]: abl_bed(A, sg*x, FB, z, sg*a)
        for z in (-26.45, -29.35): HARPOONS.extend(harpoon(A, sg*6.3, QP, z, sg*pi/2))
        A.box(.14, 2.6, 5.2, sg*3.55, QP+1.3, -27.9, .04, 'grey'); [A.beam((sg*3.55, QP, z), (sg*3.0, QP+2.3, z), .08, .1, 'grey') for z in (-26.0, -28.0, -30.0)]              # the plate that turns their blast off her funnel
        A.stairs((sg*8.7, S2, -31.6-2.3), (sg*8.7, QP, -31.6), .66) if False else A.stairs((sg*4.6, FB, -34.8), (sg*4.6, QP, -31.8), .66)
        um.lifeboat(A, sg*8.7, QP, -21.6, 0, 1); um.lifeboat(A, sg*8.7, QP, -23.6, 0, 1); us.hosereel(A, sg*8.2, QP, -19.9+1.2, sg*pi/2, .4, .6); [A.box(1.1, .9, .6, sg*x, QP+.45, -15.9, .03, 'grey') for x in (3.2,)]
    # the tall house across her with her after Phalanx on its roof
    H = P('Phalanx_House'); out.append(H); z0, z1, w = -24.35, -19.35, 8.05; H.prism(M_([(w, z0), (w, z1)]), QP-.02, TH-.12, 'grey', top=False, bottom=False); deck_plate(H, M_([(w+.05, z0-.05), (w+.05, z1+.05)]), TH, .13); lines_on(H, [(w-.05, z0), (w-.05, z1), (-w+.05, z1), (-w+.05, z0), (w-.05, z0)], TH, every=1.6)
    V = Wall(H, [(w, z0+.02), (w, z1-.02)], QP, TH-.12); V.door(V.z(-20.4)); V.ladder(V.z(-23.4)); V.fill(5, ('duct', 'jbox', 'pipes', 'hose', 'lamp'), .3, .6); V.plates(1.6)
    for s in (1, -1): put(H, T(s*4.6, QP+.12, z1), P.door, 0, 0, 0, 'z+', .7, 1.6); put(H, T(s*6.6, QP+1.9, z1+.02), louvre, 1.5, 1.4, 8); put(H, T(s*2.0, QP+1.9, z1+.02), louvre, 1.5, 1.4, 8); H.tube([(s*3.4, QP+.2, z1+.1), (s*3.4, TH-.5, z1+.1), (s*3.2, TH-.3, z1+.1)], .06, 7, 'grey'); us.mushroom(H, s*1.6, TH, -20.8, .4, .9); H.box(1.2, 1.0, .8, s*1.6, TH+.5, -23.2, .04, 'grey'); H.box(.9, 1.1, .6, s*7.2, TH+.55, -20.2, .04, 'grey')
    [H.beam((x, QP+.02, z1+.012), (x, TH-.14, z1+.012), .05, .03, 'grey') for x in (-7.9, -5.6, -3.0, -.4, .4, 3.0, 5.6, 7.9)]
    # under the after deck: the two long houses that hold it up, open between them and her own
    D = P('After_Missile_House'); out.append(D); W = Wall(D, [(33.6*FT, Z(139.4)+.1), (33.6*FT, Z(135.2)-.1)], S2, FB-.1); W.door(W.z(Z(138.0))); W.fill(3, ('hose', 'jbox', 'pipes'), .3, .6); W.ports(1.4, 1.5)
    for sg in (1, -1):
        o = [(19.2*FT, Z(144.8)), (22.6*FT, Z(144.8)), (33.6*FT, Z(139.4)), (33.6*FT, Z(135.2)), (19.2*FT, Z(135.2))]; D.prism(side(o, sg), S2-.02, FB-.1, 'grey', top=False, bottom=False); [D.beam((sg*8.3*FT, FB-.2, z), (sg*19.4*FT, FB-.2, z), .1, .2, 'grey') for z in (-36.0, -38.4, -40.8, -43.2, -45.6)]
        put(D, T(sg*8.2, S2+.12, Z(135.2)), P.door, 0, 0, 0, 'z+', .7, 1.6); put(D, T(sg*6.8, S2+1.4, Z(135.2)+.02), louvre, 1.0, .9, 6)
        [knee(D, (sg*x0, z), (sg*x1, z), FB-.1, .5, .05) for x0, x1, z in ((2.6, 5.0, -48.6),)]
        ed = [(34.0*FT-.08, Z(133.5)), (34.0*FT-.08, Z(139.8)), (22.4*FT, Z(145.5)), (13.4*FT, Z(147.3)), (11.4*FT, Z(149.0))]; lines_on(D, [(sg*2.8, Z(133.5)-.08)]+[(sg*a, b) for a, b in ed], FB, every=1.5)
        [us.mushroom(D, sg*x, FB, z, .36, .9) for x, z in ((3.6, -36.4), (3.8, -46.6))]


# ---- her after mast -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def aftermast(out):
    A = P('Mainmast'); out.append(A); hd = (0, 34.4, -39.6); ft = (0, 21.6, -37.9)
    A.tube([ft, (0, 28, -38.8), hd, (0, 41.4, -40.2)], .16, 12, 'grey')
    for s in (1, -1): A.tube([(s*2.35, 23.6, -31.6), (s*2.2, 26, -34.0), (s*.14, 34.0, -39.3)], .15, 11, 'grey'); A.rod(ft, (s*1.9, 21.4, -33.2), .11, 8, 'grey'); A.rod((s*2.2, 26, -34.0), (0, 26.6, -38.55), .08, 7, 'grey'); A.rod((s*1.35, 29.6, -36.35), (0, 30.4, -39.1), .07, 7, 'grey'); A.rod((s*2.2, 26, -34.0), (0, 22.4, -38.0), .07, 7, 'grey'); A.rod((s*1.35, 29.6, -36.35), (0, 26.8, -38.6), .06, 6, 'grey')
    A.rod((-1.35, 29.6, -36.35), (1.35, 29.6, -36.35), .07, 7, 'grey'); A.rod((-2.2, 26, -34.0), (2.2, 26, -34.0), .08, 7, 'grey')
    q = [(-1.3, -38.8), (1.3, -38.8), (1.3, -41.9), (-1.3, -41.9)]; deck_plate(A, q[::-1], 34.5, .1, 'dark'); lines_on(A, [q[0], q[3], q[2], q[1]], 34.5, h=.95, every=1.1); [A.rod((s*1.1, 34.4, -41.7), (0, 32.0, -39.3), .06, 6, 'grey') for s in (1, -1)]
    with A.at(T(0, 34.52, -41.2)):                                                                          # the round dish that talks to her helicopters and drones
        A.lathe([(.2, 0), (.2, .8), (.26, .86), (.26, 1.1), (0, 1.1)], ax='y', seg=16, mat='grey')
        with A.at(T(0, 1.5, -.1) @ RY(pi)): A.lathe([(0, -.35), (.3, -.35), (.32, -.06), (0, -.06)], seg=18, mat='grey'); A.lathe([(0, -.05), (.4, 0), (.7, .1), (.98, .24), (1.0, .3), (.7, .16), (.4, .06), (0, .02)], seg=28, mat='grey'); [A.rod((.7*math.cos(a), .7*math.sin(a), .15), (0, 0, .72), .016, 4, 'rail') for a in (pi/2, pi/2+2.1, pi/2-2.1)]
    for v, w, e in ((32.6, 4.6, .09), (37.2, 3.0, .07)): z = -39.35 if v < 34 else -39.8; A.rod((-w, v, z), (w, v, z), e, 8, 'grey'); [A.rod((s*w*.62, v, z), (0, v-1.6, z+.05), .045, 5, 'grey') for s in (1, -1)]; [A.lathe([(.05, -.2), (.05, .45), (.1, .5), (.1, .85), (0, .9)], s*w*k, v, z, 'y', 10, 'dark' if k > .8 else 'grey') for s in (1, -1) for k in (.55, .97)]
    A.lathe([(.5, 0), (.56, .06), (.56, .9), (.5, 1.0), (.3, 1.06), (0, 1.08)], 0, 41.3, -40.2, 'y', 24, 'grey'); A.tube([(0, 42.3, -40.2), (0, 45.4, -40.2)], .035, 5, 'rail'); A.tube([(0, 33.4, -39.6), (0, 33.9, -43.0)], .07, 7, 'grey'); [climb(A, a, b) for a, b in ((ft, (0, 28, -38.8)), ((0, 28, -38.8), hd), (hd, (0, 41.2, -40.2)))]


def climb(p, a, b, w=.38, off=.3):
    """A ladder up the after side of a raking pole."""
    a, b = Vector(a)-Vector((0, 0, off)), Vector(b)-Vector((0, 0, off)); n = int((b-a).length/.34); [p.rod((s*w/2, *a[1:]), (s*w/2, *b[1:]), .02, 4, 'rail') for s in (1, -1)]
    for i in range(n): c = a.lerp(b, (i+.5)/n); p.rod((-w/2, *c[1:]), (w/2, *c[1:]), .014, 3, 'rail'); [p.rod((s*w/2, *c[1:]), (s*.08, c.y, c.z+off), .014, 3, 'rail') for s in (1, -1)] if i % 5 == 2 else None


def abaft(out):
    """What stands about on the after missile deck and round her after director's tower."""
    A = P('After_Fittings'); out.append(A)
    for sg in (1, -1): wsc3(A, sg*12.9*FT, y(88.4)+.1, Z(141.0), pi+sg*.4, .84); um.whip(A, sg*3.0, FB, -50.6, 9.0, (sg*.9, -.8)); srboc_locker(A, sg*4.9, FB, -48.0, sg*1.2)


# ---- along her sides ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def about(out):
    A = P('Decoys'); out.append(A)
    for sg in (1, -1):
        # the screened stage over her side abreast the bridge, where a quad stood: decoy mortars on it now
        q = [(42.8, 93.8), (47.6, 93.8), (49.0, 93.0), (49.0, 85.6), (47.6, 84.8), (42.6, 84.8)]; o = O(q); deck_plate(A, side(o, sg), S1+.014, .13); screen(A, side(o[1:-1], sg), S1-.11, S1+1.1, every=1.0); [bracket(A, (sg*43.2*FT, Z(f)), (sg*48.8*FT, Z(f)), S1-.12, 1.3, .07) for f in (85.4, 89.4, 93.2)]
        for f in (91.6, 87.4): srboc(A, sg*46.6*FT, S1+.02, Z(f), sg*pi/2)
        srboc_locker(A, sg*41.4*FT, S1, Z(89.4), sg*pi/2)
        # the gallery under her missile deck, on the first house's roof
        o = [(8.1, Z(123.4)), (10.9, Z(123.4)), (11.25, Z(123.1)), (11.25, Z(117.2)), (10.9, Z(116.9)), (8.1, Z(116.9))]; deck_plate(A, side(o, sg), S2+.012, .11); screen(A, side(o[1:-1], sg), S2-.1, S2+1.1, every=1.0); [A.beam((sg*8.0, S2-.24, Z(f)), (sg*11.0, S2-.24, Z(f)), .1, .2, 'grey') for f in (117.6, 120.2, 122.8)]; [srboc_locker(A, sg*8.6, S2, Z(f), sg*pi/2) for f in (118.6, 121.6)]
        # rafts in their white drums along the houses, where Oerlikons were
        for f, n in ((112.2, 2), (116.6, 2)): um.lifeboat(A, sg*11.3, S1, Z(f), 0, n)
        for f in (114.8, 119.8): um.lifeboat(A, sg*10.2, S1, Z(f), 0, 1)
        um.lifeboat(A, sg*9.5, S2, Z(110.6), 0, 1); um.lifeboat(A, sg*7.0, S2, Z(113.0), sg*.0, 1)
        I.hatch(A, sg*9.2, S2, Z(133.6), 1.0, 1.4); us.hosereel(A, sg*10.0, S2, Z(141.0), sg*pi/2, .4, .6)


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); K_ = I.K_; K_.barbette(F, 160.8, TT[2][1], 5.72); z = Z(192.6); helo_marks(F, 0, MD, z, 5.2, .22)
    for a, b in (((-5.2, z), (5.2, z)), ((0, z-9.0), (0, z+9.0))): n = 24; q = [Vector((lerp(a[0], b[0], i/n), 0, lerp(a[1], b[1], i/n))) for i in range(n+1)]; w = Vector((0, 0, .11)) if a[1] == b[1] else Vector((.11, 0, 0)); v = lambda p: (p.x, MD(p.x, p.z)+.014, p.z); [F.add([v(p-w), v(p+w), v(q2+w), v(q2-w)], [(0, 1, 2, 3) if a[1] == b[1] else (3, 2, 1, 0)], 'white') for p, q2 in zip(q, q[1:])]
    for sg in (1, -1):
        for f, w, r, hh in ((168.0, 22.0, .55, 1.2), (172.0, 16.4, .5, 1.1), (176.0, 9.4, .5, 1.1), (178.0, 27.0, .4, 1.0), (208.6, 9.0, .34, .95), (182.0, 24.0, .4, 1.0)): us.mushroom(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        for w, f, a, b in ((12.4, 176.4, 1.0, 1.5), (8.4, 206.2, .95, 1.2), (21.0, 174.4, 1.0, 1.4)): I.hatch(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), a, b)
        us.hosereel(F, sg*15.6*FT, MD(4.8, Z(169.6)), Z(169.4), .3*sg, .5, .9); um.lifeboat(F, sg*28.0*FT, MD(8.5, Z(175.6)), Z(175.6), sg*pi/2, 3); um.lifeboat(F, sg*24.6*FT, MD(7.4, Z(203.0)), Z(203.0), sg*pi/2, 2); bitt(F, sg*4.4*FT, MD(1.5, Z(212.6)), Z(212.6), pi/2, .18, .64, .92)
        # the two round pits right aft that held her quads, empty but for what the crew keep in them
        w, f, _, _ = I.QD[8]; x, zq = sg*w*FT, Z(f); R = I.QR[8]*FT; v = MD(x, zq); F.lathe([(R-.02, y(51.5)-v), (R-.02, 0), (R-.05, .05), (0, .05)], x, v, zq, 'y', 44, 'grey'); F.lathe([(R-.06, .054), (0, .054)], x, v, zq, 'y', 44, 'deck'); g = D(34); a = -2.2 if sg > 0 else 2.2; shield(F, ring_of(x, zq, R, a+g/2, a+2*pi-g/2, 44), v-.02, v+1.6, every=1.4); F.lathe([(1.25, .06), (1.25, .3), (1.17, .36), (0, .36)], x, v, zq, 'y', 30, 'grey'); srboc_locker(F, x+sg*.9, v+.05, zq+1.5, sg*.5)
        x, zq = sg*8.86*FT, Z(210.2); v = MD(x, zq)+.5; tub(F, x, v, zq, 1.12, 1.12, n=24, floor=.52); signal12(F, x, v, zq, sg*2.6, 1.1)
    F.lathe([(.55, 0), (.55, .12), (.32, .24), (.32, .8), (.55, .92), (.55, 1.04), (0, 1.06)], 3.0*FT, MD(1, Z(173.4)), Z(173.4), 'y', 24, 'grey')
    K_.lines(F, 209.0, 182.0, 1.8); K_.gear(F, (198.0, 207.0), (196.0,), ()); o = [(ME(Z(f))-.12, Z(f)) for f in (214.9, 215.5, 216.0, 216.3)]; lines_on(F, o+[(0, Z(216.42))]+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.5)
    F.tube([(0, MD(0, Z(216.2)), Z(216.2)), (0, MD(0, Z(216.2))+5.6, Z(216.2)-1.1)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, MD(0, Z(216.2))+5.6, Z(216.2)-1.1, 'y', 10, 'grey')


def ropes(out):
    w = P('Rigging'); out.append(w)
    for s in (1, -1):
        for k in (.62, .8, .98): fine.wire(w, (s*6.9*k, 40.0, -5.0), (s*4.6*min(1, k), 32.7, -39.35), .5); w.rod((s*6.9*k, 39.9, 1.3), (s*(4.4+1.4*k), NB+1.0, 10.8+k), .008, 3, 'rail')
        fine.wire(w, (s*.4, 28.2, 14.2), (s*2.2, PH+1.2, 26.8), .1); fine.wire(w, (s*2.6, 40.0, -5.0), (s*3.4, 28.0, -24.5), .4); fine.wire(w, (s*.2, 41.0, -40.2), (s*3.0, FB+1.0, -52.0), .3)
