# Warspite (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. HMS Warspite as she was in 1943, rebuilt from the keel up six years before: eight 15-inch
in four twins, eight 6-inch in the ports of her battery, eight 4-inch high-angle guns in four twins, four eight-barrelled
pom-poms and twenty-five Oerlikons, her block of a bridge, one funnel, her hangar with her boats on its roof and the catapult
laid across the well abaft it.

*Measured* off the Office of Naval Intelligence's side view and plan of her (ONI 201, to scale, her heights printed on it) and
off the side view, the plan of her midships and the plan of her bridge in the sheets of a 1:350 kit of her (Academy, 2011).
*Looked at*: that kit's building stages for how each house stands on the next, and a stranger's model of her on Sketchfab for
her bow and her decks. *Worked out*: her sections (warspite_lines.py) and the fittings of her walls. Her kit is her navy's
(royalnavy.py). Metres: z from her middle, y from her waterline. Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
import warspite_lines as ln
from warspite_lines import L, STATIONS, STERN, DR, SKEG, F as FR, G, Zf
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import guns as light
import random
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, shield
from kgv import dct, hacs4, starfish, ladder, raft_wall, panes, front, both, slab, crane_rn, X_
from renown import breakwater
import warspite_up as up

K_ = Deck(L, .018); MD, ME = K_.MD, K_.ME
Z = lambda a: Zf(G(a))                                                                     # a place given in the Iron Duke's feet abaft her fore perpendicular
Y = lambda h: h*FT-DR*FT
zz_ = lambda a, b, n: [lerp(a, b, i/n) for i in range(n+1)]
EDGE = [(-44.05, 0), (-44.0, 4.2), (-43.4, 4.95), *[(z, 4.95+(z+43.4)*.6348) for z in (-42.6, -41, -39, -37, -35, -33.4, -32.6)], (-31.9, 12.22), (-31.0, 12.65), (-13, 12.65), (-12, 13.0), (-11.3, 13.3), (-8.6, 14.6), (-7.4, 14.9), (-6.2, 14.5), (-5.2, 13.8), (-4.2, 13.7), (1, 13.75), (3.8, 13.85), (4.8, 13.85), (5.6, 13.65), (6.6, 13.35), (8.5, 13.3), (10.5, 13.4), (12.2, 13.5), (13.2, 13.35), (14.2, 12.9), (15.4, 12.75), (18.9, 12.8), (20.3, 12.85), (21.2, 12.65), (22.0, 12.0), (22.8, 11.4), (24.2, 11.1), (26.4, 10.9), (27.8, 10.8), (28.7, 10.5), (29.5, 9.75), (30.3, 9.1), (31.2, 8.95), (32.2, 9.05), (34, 9.45), (38, 9.6), (46, 9.6), (60, 9.5), (62, 9.55), (66, 9.4), (70, 9.0), (74, 8.25), (78, 7.3), (82, 6.1), (86, 4.75), (89, 3.55), (91.4, 2.4), (92.7, 1.65), (93.7, 1.0), (94.3, .62), (94.7, .28), (94.9, .05)]
FE = table(EDGE); FH = table([(-45, 6.98), (40, 6.98), (60, 7.2), (80, 7.75), (95, 8.3)])
def fc(x, z): w = max(FE(z), .3); return FH(z)+.02*w*max(0, 1-(x/w)**2)                     # her forecastle deck, which runs back to X turret
def qd(x, z): return MD(x, z)                                                             # her upper deck, and her quarterdeck, which is the same one
def on(x, z): return fc(x, z) if z > -44 and abs(x) <= FE(z)+.02 else qd(x, z)
bk.on = on
up.MD = lambda x, z, k=0: on(x, z) if k else qd(x, z)                                 # her upperworks are in warspite_up.py
up.FE, up.FH, up.ME = FE, FH, ME
S, BD1, PF, BK, HP, AB, AD, FTOP, FM, ST, MM = up.S, up.BD1, up.PF, up.BK, up.HP, up.AB, up.AD, up.FTOP, up.FM, up.ST, up.MM

# ---- her mountings ------------------------------------------------------------------------------------------------------------------
KINDS = {**rn.KINDS, 'bl6c': (up.casemate, 1), 'aa1': light.KINDS['aa1'], 'bl15mt': (up.roofed(rn.turret15m), 2), 'bl15mu': (up.roofed(rn.turret15mu), 2)}
TT = [('A', 52.0, 7.85, 0), ('B', 37.8, 11.15, 0), ('X', -46.0, 8.95, pi), ('Y', -60.4, 5.95, pi)]
CS = up.GUNS[::-1]
SEATS = [('bl15mu' if n == 'B' else 'bl15mt' if n == 'X' else 'bl15m', f'Turret_{n}', 0, y, z, r) for n, z, y, r in TT]
HA = [(11.6, 8.1), (13.0, -8.3)]; PM = [(7.75, 4.5, PF), (8.6, -3.7, BK)]
OE = [(6.4, 37.4, None), (6.35, 26.2, S), (7.9, 18.9, S), (6.0, -39.9, None), (9.7, -42.3, None), (2.4, -87.1, None)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(CS): SEATS.append(('bl6c', f'Case_{s}{4-i}', sg*x, qd(x, z)+.05, z, sg*a))
    for i, (x, z) in enumerate(HA): SEATS.append(('qf4', f'Four_{s}{i+1}', sg*x, fc(x, z)+.02, z, sg*pi/2))
    for i, (x, z, y) in enumerate(PM): SEATS.append(('pom8', f'Pom_{s}{i+1}', sg*x, y+.22, z, sg*pi/2))
    for i, (x, z, y) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1:02d}', sg*x, (y if y else on(x, z))+.03, z, sg*pi/2))
    for t in 'BX': n, z, y, r = TT['ABXY'.index(t)]; SEATS.append(('aa1', f'Oer_{t}_{s}', sg*2.1, y+2.74, z-(1 if r == 0 else -1)*2.1, sg*pi/2))
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['bl15m', 'bl15mt', 'bl15mu'], 'sec': ['bl6c'], 'names': ['A', 'B', 'X', 'Y'], 'on': {'Oer_B_P': 'B', 'Oer_B_S': 'B', 'Oer_X_P': 'X', 'Oer_X_S': 'X'}, 'aa': [
    ('qf4', '4" QF Mk XVI twin', 102, 3.0, 5000, 'dp', (-.175, 1.40), ['Her four twin 4-inch high-angle mountings on her forecastle deck, two a side of her funnel and her hangar.'], 'dp'),
    ('pom8', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pompom', (-.17, 1.40), ['Her four eight-barrelled pom-poms: two a side, on the platforms abreast her funnel and on her boat deck.']),
    ('aa1', '20 mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her sixteen single Oerlikons: on the roofs of B and X turrets, which carry them round, on her forecastle and', 'her shelter deck, by X turret and on her quarterdeck.'])]}
VIEWS = {'plan': ((-900, 14, 0), (0, 16, 0), 8.4), 'bow': ((84, 32, 158), (0, 8, 26), 32), 'quarter': ((-86, 36, -160), (0, 8, -28), 32), 'port': ((290, 18, 0), (0, 13, 0), 42), 'stbd': ((-290, 18, 0), (0, 13, 0), 42), 'top': ((0, 330, 0), (0, 0, .01), 36), 'bridge': ((32, 30, 66), (0, 16, 22), 40), 'brsd': ((42, 20, 24), (0, 17, 20), 42), 'brbk': ((-30, 34, -10), (0, 18, 16), 42), 'brfr': ((5, 21, 70), (0, 17, 28), 32),
         'mid': ((46, 30, -6), (0, 10, -4), 44), 'mid2': ((-42, 32, -36), (0, 10, -8), 44), 'after': ((32, 26, -72), (0, 9, -38), 40), 'side': ((62, 10, 10), (12, 6, 4), 48), 'under': ((38, -14, -124), (0, -4, -78), 34), 'fcsl': ((24, 22, 104), (0, 7, 70), 42), 'stern': ((26, 14, -130), (0, 4, -84), 36), 'fun': ((26, 32, -14), (0, 17, 3), 44), 'tops': ((20, 40, 40), (0, 28, 15), 34), 'well': ((26, 24, -46), (0, 8, -20), 46), 'nose': ((20, 9, 118), (0, 3, 86), 40)}
LAMPS = [(3.05, 18.85, 7.75, 1), (6.5, 17.8, 14.0, 1)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, across=12, camber=.018, paint=lambda z: 'wood' if z < -32 else 'deck'); H.crease = 34; out.append(H)
    underwater(out); forward(out); up.battery(out); sides(out); up.side_gear(out[-1], L); forecastle(out); barbettes(out); up.shelter(out); up.tower(out); up.bridge(out); up.foremast(out); up.funnel(out); up.block(out); up.boats(out); up.cranes(out); catapult(out); up.after(out); up.mainmast(out); quarterdeck(out); sternwalk(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl15m': 28, 'bl15mu': 28, 'bl6c': 30, 'qf4': 30, 'pom8': 30, 'aa1': 35})


# ---- below her waterline ------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); k = ln.KH; m = len(SKEG)
    K_.screws(K, [(13.4, G(481), 7.5, 17.6, G(541.4), 10.2, ((G(539.0), 4.7, 15.8),), 17.6), (5.5, G(513), 9.1, 7.1, G(566.6), 9.6, ((G(562.4), 1.5, 8.7),), 14.4)])
    P_ = [(Zf(f), Y(h)) for f, h in SKEG]; o = P_+[(Z(a), Y(h*k)) for a, h in ((571, 15.6), (562, 15.0), (551, 13.4), (539, 11.6), (522, 8.6), (503.5, 4.4), (486, 1.4))]            # her deadwood: a thin blade down to her keel's line, cut up abaft it
    for q in (1, -1): K.add([(q*(.02 if j < m else .34), y, z) for j, (z, y) in enumerate(o)], [tuple(range(len(o)))[::1 if q < 0 else -1]], 'hull')
    K.tube([(0, y, z) for z, y in P_], .06, 8, 'hull')
    for q in (1, -1): rudder(K, [(Y(1.4), Z(577.0)), (Y(4.6), Z(574.6)), (Y(15.4), Z(574.2))], [(Y(1.4), Z(586.6)), (Y(5), Z(590.4)), (Y(15.4), Z(590.8))], .64, x=q*1.82); K.lathe([(.37, Y(15.2)), (.37, Y(19.0))], q*1.82, 0, Z(581), 'y', 20, 'hull')
    bilge_keel(K, L, -34, 40, y=lambda z: Y(4.4)+.0011*abs(z)**1.55, d=.75)


# ---- her forecastle: its deck, its side over her upper deck, the ports of her battery in it ----------------------------------------------
def strips(p, zz, edge, h, mat, n=12):
    V = [(edge(z)*(2*j/n-1), 0, z) for z in zz for j in range(n+1)]; V = [(x, h(x, z), z) for x, _, z in V]; m = n+1; p.add(V, [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j)[::-1] for i in range(len(zz)-1) for j in range(n)], mat)


SHR = lambda z: K_.L.sheer(z)
def fwall(F, z0, z1, lo, hi, sg, n=None):
    """A length of her forecastle's side between two heights: from her own edge right forward, flared out; let in upon her upper deck abaft that."""
    cut = sorted({z0, z1, *[z for z, _ in EDGE if z0 < z < z1]}); zz = [cut[0]]
    for a, b in zip(cut, cut[1:]): k = max(1, int((b-a)/.9)); zz += [lerp(a, b, (i+1)/k) for i in range(k)]
    V = []
    for z in zz:
        b = min(FE(z), ME(z)) if z > 58 else FE(z); u, v, y0, y1 = lo(z), hi(z), SHR(z)-.03, FH(z)
        for y in (u, v): V.append((sg*lerp(b, FE(z), max(0, min(1, (y-y0)/(y1-y0)))), y, z))
    F_ = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(zz)-1)]; F.add(V, F_ if sg < 0 else [f[::-1] for f in F_], 'grey')


SILL, LINT = .5, 1.98
def forward(out):
    F = P('Forecastle_Side'); out.append(F); F.crease = 32; lo = lambda z: SHR(z)-.05; hi = FH; sl, li = lambda z: SHR(z)+SILL, lambda z: SHR(z)+LINT
    ds = sorted({z for z, _ in EDGE}|set(zz_(-31, 1, 16))|set(zz_(1, 33, 65))|set(zz_(33, 60, 14))|set(zz_(60, 94, 20))|set(zz_(-43.4, -31.9, 8))); strips(F, [z for z in ds if z <= 82.0]+[82.0], FE, fc, 'wood'); strips(F, [82.0]+[z for z in ds if z > 82.0], FE, fc, 'wood')
    ze = sorted({z for z, _ in EDGE if z > -44.02}|set(zz_(-43.4, 94, 260)))
    for sg in (1, -1):
        e = 94.9
        fwall(F, 32.0, e, lo, hi, sg); fwall(F, -44.0, 2.2, lo, hi, sg); F.add([(0, SHR(-44)-.05, -44.0), (sg*4.2, SHR(-44)-.05, -44.0), (sg*4.2, FH(-44), -44.0), (0, FH(-44), -44.0)], [(0, 1, 2, 3)[::-sg]], 'grey')
        F.tube([(sg*(FE(z)+.012), FH(z)+.01, z) for z in ze], .05, 6, 'grey'); F.tube([(sg*(FE(z)-.3), fc(FE(z)-.3, z)+.045, z) for z in ze if -43 < z < 92], 1, mat='grey', sq=(.06, .09)); F.tube([(sg*(ME(z)+.015), SHR(z)+.012, z) for z in zz_(-96.6, 94, 190)], .05, 6, 'grey')
        side_ = lambda zs, v: [F.port(sg*FE(z), v(z), z, sg*(pi/2-math.atan2(FE(z-.3)-FE(z+.3), .6)), .19) for z in zs]
        side_([33.9, 38.7, 40.9, 42.4, 44.7, 47, 49.3, 51.5, 53.8, 56.2, 58.4, 59.8, 60.9, 63.4, 66.9, 70.6, 73.1, 80.1, 82.5, 85.1, 87], lambda z: FH(z)-.82); side_([-10, -12.3, -13.6, -18.4, -22.1, -23.4, -25.7, -28.3, -29.4, -31.6], lambda z: SHR(z)+1.1)
        w = [(5.6, -42.4), (12.0, -32.3)]; fit(F, [(FE(z), z) for _, z in w], lambda x, z: qd(x, z), FH(-40)-.1, [(0, .14, 's'), (0, .28, 's'), (0, .4, 's'), (0, .55, 's'), (0, .7, 'd')], sg=(sg,))


# ---- on her side ------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); stem = lambda y: L.z(L.stem((y-L.base)/FT)); yb = SHR(94)
    F.tube([(0, y, stem(y)+.02) for y in zz_(Y(1), yb, 34)], .1, 8, 'hull'); F.tube([(0, y, lerp(stem(yb)+.02, 94.88, min(1, max(0, (y-yb)/.8)))) for y in zz_(yb-.1, 8.32, 12)], .13, 10, 'grey')
    for sg in (1, -1):
        for v, zs in ((3.6, (-51.2, -55.9, -59.9, -62.3, -63.6, -66.2, -67.2, -69.3, -71.9, -74.1, -75.5, -77.5, -79.2, -80.2, -83.8, -85.9, -87.2, -90.9)), (1.2, (-80.3, -81.9, -84.9, -86, -87.1, -88.6, -90.6)), (3.9, (53.8, 56.3, 58.6, 61.2, 63.6, 66.2, 79.5, 82.1))): [side_port(F, L, sg, z, v, .17) for z in zs]
        # the edge of her bulge's top, the seams across it, the lip along the head of her armour
        F.tube([(sg*(L.half(z, 2.52)+.02), 2.52, z) for z in zz_(-60, 62, 90)], 1, mat='grey', sq=(.08, .08)); F.tube([(sg*(L.half(z, .6)+.012), .6, z) for z in zz_(-66, 70, 90)], .03, 5, 'grey')
        x = L.half(-77, 2.6)+.12; F.rungs(sg*x, 1.0, 4.2, -77.0, 'x+' if sg > 0 else 'x-', .42, .33, .12)
        # her anchors in their hawses, two to starboard and one to port
        b_ = lambda zz, yy: lerp(min(FE(zz), ME(zz)), FE(zz), max(0, min(1, (yy-SHR(zz))/(FH(zz)-SHR(zz)))))
        for z in ((88.6,) if sg > 0 else (89.2, 84.6)):
            y = FH(z)-.95; x = b_(z, y); W = math.atan2(b_(z-.6, y)-b_(z+.6, y), 1.2); B = math.atan2(b_(z, y+.6)-b_(z, y-.9), 1.5)
            with F.at(T(sg*(x+.08), y, z) @ RY(sg*(pi/2-W)) @ RX(B)):
                F.lathe([(.72, -.24), (.88, -.1), (.88, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.65, .2), .3, .28, 'dark'); F.box(1.8, .42, .36, 0, -1.72, .22, .06, 'dark')
                for q in (-1, 1): F.side([(.06, -1.66), (.42, -1.66), (.37, -.8), (.24, -.45), (.09, -.8)], .3, q*.7, mat='dark')


# ---- her forecastle deck ----------------------------------------------------------------------------------------------------------------
def bitts_(F, x, y, z, yaw=0.0, k=1.0):
    with F.at(T(x, y, z) @ RY(yaw)): F.box(.62*k, .07, 1.9*k, 0, .035, 0, .02, 'grey'); [F.lathe([(.27*k, .05), (.27*k, .12), (.21*k, .17), (.2*k, .74), (.28*k, .8), (.28*k, .88), (0, .92)], 0, 0, e*.55*k, 'y', 18, 'grey') for e in (1, -1)]


def fairlead_(F, x, y, z, yaw):
    with F.at(T(x, y, z) @ RY(yaw)): F.box(.42, .1, 1.5, 0, .05, 0, .02, 'grey'); [F.lathe([(.13, .08), (.13, .3), (.17, .34), (0, .38)], 0, 0, e, 'y', 14, 'grey') for e in (-.3, .3)]; [F.box(.3, .3, .22, 0, .2, e, .06, 'grey') for e in (-.64, .64)]


def oer_tub(p, sg, x, z, v, r=1.35, h=1.0, a=1.75):
    """The round screen of a single Oerlikon, open inboard."""
    p.lathe([(r-.04, -.01), (r-.04, .02), (0, .02)], sg*x, v+.004, z, 'y', 32, 'deck'); p.lathe([(.55, 0), (.55, .04), (0, .04)], sg*x, v, z, 'y', 24, 'grey')
    shield(p, [(sg*x+r*math.cos(t), z+r*math.sin(t)) for t in [lerp(-a, a, i/16) if sg > 0 else pi+lerp(-a, a, i/16) for i in range(17)]], v-.03, v+h, every=1.0)
    p.locker(sg*(x-r-.35), v+.4, z, .9, .7, .4, sg*pi/2, 'grey') if False else None


def forecastle(out):
    F = P('Forecastle'); out.append(F); y = fc
    # three cables from the hawse pipes over their plates to the holders and down
    for x0, z0, x1, z1, dx, dz in ((2.1, 87.6, 1.95, 71.6, 2.55, 73.6), (-2.1, 88.2, -1.6, 71.6, -.75, 73.6), (-3.2, 83.6, -3.3, 69.7, -2.6, 73.4)):
        at = lambda t: (lerp(x0, x1, t), lerp(z0, z1, t)); n = 44; zp = lambda t: (at(t)[0], fc(*at(t))+.14, at(t)[1]); F.cable([zp(i/n) for i in range(n+1)], .1); F.lathe([(.95, -.02), (1.0, .08), (.8, .2), (.56, .2), (.5, .02), (0, .02)], x0, y(x0, z0+.6), z0+.6, 'y', 28, 'grey')
        F.lathe([(r, h) for r, h in ((1.0, -.03), (1.0, .08), (.8, .14), (.6, .3), (.46, .42), (.42, .78), (.5, 1.0), (.7, 1.1), (.7, 1.22), (.5, 1.34), (0, 1.36))], x1, fc(x1, z1), z1, 'y', 32, 'grey'); F.lathe([(.62, 0), (.62, .3), (.5, .42), (.34, .42), (.34, .04), (0, .04)], dx, y(dx, dz), dz, 'y', 26, 'grey')
        a = [at(t) for t in (0, .33, .66, .97)]; F.add([(p[0]+.5, fc(*p)+.02, p[1]) for p in a]+[(p[0]-.5, fc(*p)+.02, p[1]) for p in a[::-1]], [tuple(range(8))[::-1]], 'deck'); [F.box(.5, .32, .95, at(t)[0], fc(*at(t))+.17, at(t)[1], .04, 'grey') for t in (.25, .5)]
    capstan(F, 0, 76.6, .8); hatch(F, 0, y(0, 80.4), 80.4, 1.3, 1.5); hatch(F, 0, y(0, 68.2), 68.2, 1.0, 1.3); hatch(F, 0, y(0, 61.0), 61.0, 1.0, 1.2); hatch(F, 0, y(0, 44.6), 44.0, 1.0, 1.2); bitts_(F, 0, y(0, 83.4), 83.4)
    for sg in (1, -1):
        [bitts_(F, sg*x, y(x, z), z, 0, .95) for x, z in ((5.4, 79.6), (7.4, 63.0), (8.6, 47.8))]; breakwater(F, [(FE(59.2)-.2, 59.2), (2.4, 66.4), (0, 66.4)], lambda z: .95, sg); oer_tub(F, sg, 6.4, 37.4, on(6.4, 37.4), r=1.3, h=1.15)
        for x, z, r, h in ((5.4, 60.4, .3, .8), (6.0, 68.0, .26, .7), (4.2, 77.8, .26, .7), (7.6, 52.8, .34, .9), (7.9, 43.6, .32, .85)): mushroom(F, sg*x, y(x, z), z, r*.85, h)
        for x, z, a in ((4.4, 57.6, 0), (7.4, 46.6, 0)): ready_box(F, sg*x, y(x, z), z, 1.1, .85, .5, sg*a)
        x, z = sg*(FE(74.6)-.6), 74.6; v = fc(x, z)
        F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.8, v+3.35, z), (x+sg*1.4, v+3.2, z)], .08, 9, 'grey')
        lines_on(F, [(sg*(FE(z)-.13), z) for z in zz_(33.4, 94.0, 40)], lambda x, z: fc(x, z)-.01, every=1.8); lines_on(F, [(sg*(FE(z)-.13), z) for z in zz_(10.6, 32.6, 14)], lambda x, z: fc(x, z)-.01, every=1.8)
        [fairlead_(F, sg*(FE(z)-(.5 if z > 90 else .24)), fc(FE(z), z), z, sg*math.atan2(FE(z-.5)-FE(z+.5), 1)) for z in (92.2, 80.8, 70.6, 57.4)]
    a, b = 94.2, y(0, 94.2); F.tube([(0, b, a), (0, b+6.4, a+.05)], .06, 8, 'grey'); [F.rod((q*.4, b, a-1.0), (0, b+2.6, a+.02), .025, 5, 'grey') for q in (1, -1)]; F.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+6.4, a+.05, 'y', 12, 'grey')


# ---- the armoured rings under her turrets --------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 4.66
    for n, z, h, _ in TT:
        y = h-.17; b = (qd if n in 'XY' else on)(0, z)-.15; A.lathe([(R, b-.3), (R, y-.12), (R+.04, y-.1), (R+.04, y-.03), (R-.08, y), (0, y)], 0, 0, z, 'y', 88, 'grey'); A.lathe([(R+.05, b-.3), (R+.05, b+.42), (R, b+.44)], 0, 0, z, 'y', 88, 'dark')
        for k in range(8): t = 2*pi*(k+.5)/8; A.beam(((R+.004)*math.cos(t), b, z+(R+.004)*math.sin(t)), ((R+.004)*math.cos(t), y-.12, z+(R+.004)*math.sin(t)), .16, .02, 'grey')
        if y-b < 2: continue
        A.ring(R+.02, .026, 0, lerp(b, y, .55), z, 'y', 80, 4, 'grey')
        with A.at(T(0, 0, z) @ RY(pi if n == 'X' else 0)):
            for s in (1, -1):
                A.push(RY(s*1.2)); A.rungs(0, b+.4, y-.3, R, 'z+', .42, .33, .11); A.pop(); [up.turned(A, (R-.02)*math.sin(s*a), (R-.02)*math.cos(s*a), s*a, b, y-.75, .55, .36) for a in (.45, .9)]


# ---- her catapult, built across the well ---------------------------------------------------------------------------------------------------------------------
CZ = -20.8


def catapult(out):
    K = P('Catapult_Track'); out.append(K); up.decks(K); y = on(0, CZ)-.02; up.track(K, y+.02, CZ, 12.9)
    for sg in (1, -1):
        up.tub_(K, sg*6.0, on(6, -39.9), -39.9, 1.3, 1.25); up.tub_(K, sg*9.7, qd(9.7, -42.3), -42.3, 1.3, 1.25); up.tub_(K, sg*2.4, qd(2.4, -87.1), -87.1, 1.25, 1.0)
        w = [(10.2, -36.0), (6.9, -40.55), (4.75, -43.6)]; up.plate_(K, [(sg*x, z) for x, z in w], lambda x, z: fc(x, z)-.1, lambda x, z: fc(x, z)+1.05)
        lines_on(K, [(sg*(FE(z)-.14), z) for z in zz_(-30.8, -22.8, 5)], lambda x, z: fc(x, z)-.01, every=1.6); lines_on(K, [(sg*(FE(z)-.14), z) for z in zz_(-17.8, -12.0, 4)], lambda x, z: fc(x, z)-.01, every=1.6)


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q); up.quarterboat(Q); y = qd
    for sg in (1, -1):
        for x, z, w, h, l in ((8.1, -49.6, 1.2, 1.0, 1.0), (5.2, -48.8, 1.2, 1.0, 1.0), (6.9, -50.9, 1.2, .8, 1.0), (3.5, -52.4, 1.3, .8, 1.3), (7.0, -54.4, 1.0, .8, 1.5), (1.4, -83.2, 1.2, .6, 1.2), (3.9, -69.0, 1.4, .55, 1.4)): Q.box(w, h, l, sg*x, y(x, z)+h/2, z, .03, 'grey'); Q.cube(w+.08, .05, l+.08, sg*x, y(x, z)+h, z, 'grey')
        [bitts_(Q, sg*x, y(x, z), z, 0, .95) for x, z in ((12.3, -39.9), (12.4, -45.6), (6.0, -84.5), (ME(-58)-1.2, -58))]
        x, z = sg*(ME(-78)-.7), -78.0; v = y(x, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.9, v+3.3, z), (x+sg*1.4, v+3.2, z)], .085, 9, 'grey')
        lines_on(Q, [(sg*(ME(z)-.14), z) for z in zz_(-95.2, -44.4, 34)], lambda x, z: qd(x, z)-.01, every=1.8); lines_on(Q, [(sg*(ME(z)-.14), z) for z in zz_(-43.4, 1.0, 26) if ME(z) > FE(z)+.6], lambda x, z: qd(x, z)-.01, every=1.8)
        lines_on(Q, [(sg*(ME(z)-.14), z) for z in zz_(33.6, 57.0, 14)], lambda x, z: qd(x, z)-.01, every=1.8); [fairlead_(Q, sg*(ME(z)-.24), qd(ME(z), z), z, -sg*math.atan2(ME(z+.5)-ME(z-.5), 1)) for z in (-52, -70, -90)]
    Q.lathe([(1.25, -.01), (1.25, .02), (0, .02)], 0, y(0, -88.4)+.004, -88.4, 'y', 32, 'deck'); shield(Q, [(1.3*math.cos(t), -88.4+1.3*math.sin(t)) for t in zz_(pi*.85, pi*2.15, 18)], y(0, -88.4)-.03, y(0, -88.4)+.95, every=1.0)
    capstan(Q, 0, -75.6, .8); hatch(Q, 0, y(0, -70.0), -70.4, 1.3, 1.6); hatch(Q, 0, y(0, -81.0), -80.6, 1.2, 1.5)
    a, b = -95.6, y(0, -95.6); Q.tube([(0, b, a), (0, b+6.8, a-.3)], .06, 8, 'grey'); [Q.rod((q*.45, b, a+1.4), (0, b+3.0, a-.12), .028, 5, 'grey') for q in (1, -1)]; Q.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+6.8, a-.3, 'y', 12, 'grey')


# ---- the admiral's walk, round her stern -----------------------------------------------------------------------------------------------------------------------------
def sternwalk(out):
    W = P('Stern_Walk'); out.append(W); W.crease = 30; y0, y1 = 2.35, 4.5; inn = lambda z, v=y0: L.half(z, v)
    zs = [-90.4, -91.6, -92.8, -94.0, -95.0, -95.8, -96.4]; I = [(max(.05, inn(z)-.08), z) for z in zs]+[(0, -96.9)]
    O_ = [(inn(-90.4)+.12, -90.4), (inn(-91.6)+.95, -91.4), (inn(-92.8)+1.2, -93.0), (inn(-94)+1.35, -94.6), (inn(-95)+1.35, -96.0), (1.9, -97.4), (1.0, -98.0), (0, -98.2)]
    O_ = [(max(0, x), z) for x, z in smooth(O_, 4)]; O_[-1] = (0, -98.2)
    for sg in (1, -1):
        o = [(sg*x, z) for x, z in I[::-1]]+[(sg*x, z) for x, z in O_]
        for v, th, m in ((y0, .1, 'wood'), (y1, .07, 'grey')): deck_plate(W, o[::sg], v, th, m)
        W.push(T(sg*(inn(-93.4)+.0), y0+.05, -93.4) @ RY(sg*(pi/2+.6))); W.door(0, 0, 0, 'z+', .72, 1.55); W.pop()
        for x, z in O_[6:20:4]: W.rod((sg*x, y0-.1, z), (sg*max(.1, L.half(min(-90, z+1.0), 1.0)-.05), 1.0, max(-95.4, z+1.0)), .06, 8, 'grey')
    pts = [(-x, z) for x, z in O_[:-1]]+O_[::-1]; W.tube([(x, y0+1.0, z) for x, z in pts], .04, 6, 'grey'); W.tube([(x, y0+.1, z) for x, z in pts], .03, 6, 'grey'); W.tube([(x, y1-.02, z) for x, z in pts], .045, 6, 'grey')
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/.34)); at = lambda t, y: (lerp(ax, bx, t), y, lerp(az, bz, t))
        for k in range(n): W.rod(at(k/n, y0+.1), at((k+1)/n, y0+1.0), .013, 4, 'rail'); W.rod(at((k+1)/n, y0+.1), at(k/n, y0+1.0), .013, 4, 'rail')
        W.rod(at(0, y0), at(0, y1), .03, 7, 'grey')


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f = FM-1.55
    for q in (1, -1):
        for a, b in ((3.9, 2.8), (2.4, 1.4)): span((q*a, 35.45, f+.2), (q*b, 27.05, MM-.3), 1.1)
        span((q*2.4, 39.65, f-.2), (q*1.2, 33.25, MM-.16), 1.2)
        for t in (.42, .56, .7, .84): w.rod((q*4.2*t, 35.3, f+.2), (q*(3.4+1.5*(t-.42)), HP+1.0, 9.8), .008, 3, 'rail')
        w.rod((q*.2, 38.6, f), (q*2.9, ST+.05, 12.0), .014, 4, 'rail'); w.rod((q*.45, ST-1.0, FM), (q*7.6, HP+.05, 10.4), .016, 4, 'rail'); w.rod((q*.2, 26.4, MM), (q*11.6, on(11, -30.4)+.05, -30.6), .016, 4, 'rail'); w.rod((q*.2, 26.4, MM), (q*4.9, AD+.05, -28.5), .014, 4, 'rail')
        for e in (-1, 1): w.rod((q*1.9, FTOP-.8, 4.0+e*2.4), (q*8.4, (BK if e < 0 else PF)+.05, 4.0+e*(4.9 if e < 0 else 3.6)), .012, 3, 'rail')
    span((0, 43.6, f), (0, 35.9, MM), 1.4); span((0, 34.8, MM), (0, qd(0, -92)+3.0, -92.6), 1.2); w.rod((0, qd(0, -92.6), -92.6), (0, qd(0, -92.6)+3.1, -92.6), .04, 6, 'grey'); span((.3, 43.0, f), (.4, fc(0, 92)+4.6, 93.6), 1.5)
