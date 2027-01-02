# Stalingrad (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The Stalingrad as the owner's picture has her (1 Jan 2027: from her port bow, close to, her bridge and waist whole): the battlecruiser
of Project 82, flush-decked and plain-sided, nine 305 mm in three triple turrets, twelve 130 mm in six twins. One camera was solved for the picture off where her
guns stand in the game; her ends, which it does not show, are of a kind with the Ushakov's.

stalingrad_lines.py is her hull, stalingrad_up.py what stands on it, stalingrad_guns.py her guns. Metres: x to port, z ahead of her middle, y over her waterline."""
import algerie as al
import ushakov as ush
import stalingrad_up as up, stalingrad_guns as cg
from stalingrad_up import *
from stalingrad_lines import L, STATIONS, STERN, F0, T0
from hullform import FT

CAM = .018
K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
al.L, al.MD, al.ME, al.K_, al.F0 = L, MD, ME, K_, F0
up.MD, up.SIDE = MD, ME; up.uu.MD, up.uu.SIDE = MD, ME
ush.L, ush.MD, ush.ME, ush.K_ = L, MD, ME, K_
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT
Z1, Z2, Z3 = 65.1, 45.23, -72.98                                                       # her three turrets
Y1, Y2, Y3 = MD(0, Z1)+.02, 9.28, MD(0, Z3)+.02
def U(x, z): return MD(min(abs(x), ME(z)-.02), z)
al.U = U
KINDS = cg.KINDS
SEATS = [('sm305', 'Turret_1', 0, Y1, Z1, 0), ('sm305r', 'Turret_2', 0, Y2, Z2, 0), ('sm305', 'Turret_3', 0, Y3, Z3, pi), ('bl109', 'Secondary_1', 0, 13.0, up.ZA, 0), ('bl109', 'Secondary_2', 0, 14.6, up.ZB, 0)]
SEATS += [('bl109', f'Secondary_{"P" if s > 0 else "S"}{i}', s*13.0, U(13.0, z)+.1, z, a) for s in (1, -1) for i, z, a in ((1, 9.24, 0), (2, -33.29, pi))]
SEATS += [('sm45', f'Forty_{"P" if s > 0 else "S"}{i}', s*8.26, y+.03, z, 0) for s in (1, -1) for i, y, z in ((1, up.A1, 4.07), (2, up.B2, -4.0))]+[('sm45', 'Forty_5', 0, up.AD+.01, -54.94, pi), ('sm45', 'Forty_6', 0, 10.43, -61.05, pi)]
SEATS += [('bl25', f'Quad_{"P" if s > 0 else "S"}{i+1}', s*x, y+.01, z, a) for s in (1, -1) for i, (x, y, z, a) in enumerate(up.NESTS)]
SHEET = {'main': ['sm305', 'sm305r'], 'names': ['No.1', 'No.2', 'No.3'], 'sec': ['bl109'], 'aa': [('sm45', '45 mm/78 SM-20-ZIF', 45, .5, 5000, 'forty', (-.175, 1.48), ['Six quadruple 45 mm: four abreast her funnels, two on her centreline aft.'], 'aa'), ('bl25', '25 mm/79 BL-120', 25, .15, 3000, 'light', (-.175, 1.48), ['Ten quadruple 25 mm in plain bays down her waist.'], 'aa')]}
LAMPS = []
VIEWS = {'nest': ((24, 21, -56), (7, 10, -37), 40), 'duct': ((26, 24, 22), (2, 13, 3), 46), 'bow': ((-110, 40, 230), (0, 8, 52), 32), 'quarter': ((100, 44, -230), (0, 6, -44), 32), 'port': ((380, 20, 0), (0, 14, 0), 46), 'stbd': ((-380, 20, 0), (0, 14, 0), 46), 'top': ((0, 390, 0), (0, 0, .01), 45), 'tower': ((36, 32, 44), (0, 22, 2), 46), 'towerb': ((-40, 36, -36), (0, 22, -4), 46), 'waist': ((46, 28, 14), (4, 10, -16), 44),
         'fcsl': ((34, 30, 160), (0, 6, 100), 44), 'turrets': ((36, 24, 90), (0, 9, 48), 44), 'after': ((34, 30, -98), (0, 12, -50), 44), 'stern': ((-36, 26, -172), (0, 6, -120), 40), 'under': ((-60, -18, -160), (0, -4, -100), 34)}


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, camber=CAM, across=12, paint=lambda z: 'wood'); H.crease = 33; out.append(H)
    up.LAMPS.clear(); underwater(out); sides(out); forecastle(out); barbettes(out); up.house(out); up.bridge(out); up.funnels(out); up.after(out); up.masts(out); deckwork(out); up.rigging(out); LAMPS[:] = up.LAMPS
    return out, stand(out, SEATS, KINDS, crease_by={k: 24 for k in KINDS})


# ---- below her waterline -----------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d/FT)
    K_.screws(K, [q(7.9, -63.0, -7.2, 10.1, -91.4, -6.9, ((-89.0, 7.8, 11.0),), 4.9), q(3.8, -84.0, -7.7, 5.4, -107.9, -6.95, ((-105.6, 3.4, 6.4),), 4.9)])
    for s in S2:                                                                          # a pair of balanced rudders hung under her run, each drawn in toward its foot
        R = [[(s*4.6+a*w, y, lerp(zf, za, t)) for a, t in [(0, 0), (.5, .1), (.9, .26), (1, .42), (.75, .66), (.35, .88), (0, 1), (-.35, .88), (-.75, .66), (-1, .42), (-.9, .26), (-.5, .1)]] for y, zf, za, w in ((-1.7, -113.0, -121.6, .46), (-4.5, -113.6, -121.0, .42), (-8.7, -115.2, -119.8, .3), (-9.15, -115.9, -119.3, .18))]; K.loft(R, 'hull', caps=True)
    f = table(sorted((z, v) for z, v in ((-96, -7.3), (-104, -5.6), (-112, -3.9), (-121, -2.25)))); K.loft([[(w, f(z)+.5, z), (w, b, z), (-w, b, z), (-w, f(z)+.5, z)] for z, b, w in ((-97, -7.6, .1), (-100, -7.9, .3), (-105, -7.9, .34), (-108, -7.3, .3), (-109, -5.6, .1))], 'hull', caps=True); K.loft([[(w, f(z)+.5, z), (w, b, z), (-w, b, z), (-w, f(z)+.5, z)] for z, b, w in ((-116.6, -3.4, .1), (-118, -5.1, .3), (-120.4, -5.0, .3), (-121.4, -3.0, .1))], 'hull', caps=True)


# ---- her side --------------------------------------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); F.crease = 34; out.append(F); sh = L.sheer
    for s in S2:
        F.tube([(s*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(-136.0, 135.0, i/240) for i in range(241)]], .06, 6, 'grey'); None
        # her scuttles: two rows at her ends, a short third by her bow; none along her belt
        for i in range(20): z = 74+2.75*i; i % 6 != 4 and al.scuttle(F, s, z, sh(z)-1.5, .17); i % 4 not in (1,) and al.scuttle(F, s, z+.9, sh(z)-3.5, .17)
        for i in range(9): z = 92+3.6*i; i % 3 != 2 and al.scuttle(F, s, z, sh(z)-5.4, .16)
        for i in range(18): z = -88-2.45*i; i % 6 != 3 and al.scuttle(F, s, z, sh(z)-1.5, .17); i % 3 != 1 and al.scuttle(F, s, z-.6, sh(z)-3.3, .17)
        al.one_anchor(F, s, 117.75, 9.0, 1.9)
        lines_on(F, [(s*(ME(z)-.22), z) for z in [lerp(134, -134.4, i/96) for i in range(97)]], lambda x, z: MD(x, z), every=1.9)
    q = [(ME(z)-.16, z) for z in (-134.9, -135.8, -136.35)]; lines_on(F, q+[(-x, z) for x, z in q[::-1]], lambda x, z: MD(x, z), every=.9)


# ---- the barbettes, her decks -----------------------------------------------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); A.crease = 34; out.append(A)
    for z, y1, r in ((Z1, Y1, 5.35), (Z2, Y2, 5.35), (Z3, Y3, 5.35)):
        y0 = MD(0, z); A.lathe([(r+.12, y0-.5), (r+.12, y0+.1), (r, y0+.16), (r, y1-.06), (r-.06, y1), (4.6, y1)] if y1-y0 > 1 else [(r+.1, y0-.5), (r+.1, y0+.01), (4.6, y0+.01)], 0, 0, z, 'y', 112, 'grey')
        if y1-y0 > 1: [(A.push(T(0, 0, z) @ RY(a)), A.rungs(0, y0+.1, y1, r, 'z+', .42, .3, .2), A.pop()) for a in (1.9, -1.9)]
    for s in S2:
        for z in (9.24, -33.29): v = U(13.0, z); A.lathe([(2.1, v-.3), (2.1, v+.04), (2.0, v+.08), (0, v+.08)], s*13.0, 0, z, 'y', 56, 'grey')


def forecastle(out):
    F = P('Forecastle'); F.crease = 34; out.append(F)
    for s in S2:
        # the chain: from the hawse at her edge over two leads to a low drum on its bed, blackened all
        xh = ME(112.5)-.5; pts = [(xh, 112.5), (xh-.5, 109.0), (3.9, 104.0), (3.3, 99.4)]; f = lambda t: (table([(i/3, a) for i, (a, _) in enumerate(pts)])(t), table([(i/3, b) for i, (_, b) in enumerate(pts)])(t)); F.cable([(s*f(i/36)[0], MD(*f(i/36))+.2, f(i/36)[1]) for i in range(37)], .15, mat='dark') if 'mat' in P.cable.__code__.co_varnames else F.cable([(s*f(i/36)[0], MD(*f(i/36))+.2, f(i/36)[1]) for i in range(37)], .15)
        x, z = 3.1, 97.6; v = MD(x, z); F.loft([[(s*(x+a*e), v+h, z+b*e) for a, b in ((-1.5, -1.7), (1.5, -1.7), (1.5, .8), (.7, 2.6), (-.7, 2.6), (-1.5, .8))] if s > 0 else [(s*(x+a*e), v+h, z+b*e) for a, b in ((-1.5, .8), (-.7, 2.6), (.7, 2.6), (1.5, .8), (1.5, -1.7), (-1.5, -1.7))] for h, e in ((-.05, 1), (.2, 1), (.28, .94))], 'dark', caps=True); F.lathe([(1.15, .25), (1.15, .42), (.8, .52), (.74, .95), (.86, 1.12), (1.1, 1.18), (1.1, 1.36), (.6, 1.48), (0, 1.5)], s*x, v, z, 'y', 44, 'dark'); [F.beam((s*x+1.02*math.cos(a), v+1.3, z+1.02*math.sin(a)), (s*x+.7*math.cos(a), v+1.48, z+.7*math.sin(a)), .1, .08, 'gun') for a in [2*pi*i/12 for i in range(12)]]
        ush.knight(F, s*(ME(117.0)-.75), 117.0); ush.knight(F, s*(ME(110.6)-.8), 110.6); [ush.knight(F, s*(ME(z)-.45), z) for z in (132.0, 129.6)]
        F.lathe([(1.2, -.05), (1.2, .05), (.8, .12), (.72, .2), (.42, .24), (0, .24)], s*.9, MD(.9, 103.2), 103.2, 'y', 30, 'dark'); [F.lathe([(.55, 0), (.55, .1), (.38, .2), (0, .22)], s*.8, MD(.8, z), z, 'y', 22, 'dark') for z in (105.6, 101.4)]
        for z, w in ((116.0, .52), (110.0, .45), (95.0, .75), (76.0, .76)): ush.bitts_(F, s*ME(z)*w, z)
        for z in (98.0, 90.6, 73.4): ush.fair4(F, s, z)
        for x, z in ((3.9, 93.4), (1.9, 92.6)): v = MD(x, z); F.lathe([(.85, 0), (.85, .1), (.55, .16), (.5, .6), (.66, .72), (.66, .86), (.4, .94), (0, .95)], s*x, v, z, 'y', 28, 'grey'); F.cube(1.7, .1, 1.7, s*x, v+.03, z, 'dark')                # small capstans
        for x, z, w, l in ((1.2, 119.8, .9, 1.4), (2.2, 115.6, .9, 1.3), (1.5, 107.2, .9, 1.3), (2.6, 90.0, 1.0, 1.8), (1.1, 88.0, .8, .9), (2.6, 84.4, 1.0, 1.6), (4.4, 80.2, 1.0, 1.7), (1.3, 82.6, 1.0, 1.6), (6.4, 70.0, 1.3, 2.0)): ush.pl_(F, s*x, z, w, l)
        for x, z in ((3.0, 94.9), (2.5, 91.4), (4.9, 89.0), (6.0, 66.4)): mushroom(F, s*x, MD(x, z), z, .26, .75)
        for x, z in ((5.6, 121.6-10), (2.5, 118.2)): F.cube(.9, .7, .9, s*min(x, ME(z)-.8), MD(1, z)+.34, z, 'canvas')
        F.rod((s*(ME(103.6)-.4), MD(3, 103.6), 103.6), (s*(ME(103.6)-.4), MD(3, 103.6)+4.4, 103.6), .03, 6, 'grey'); F.rod((s*(ME(82)-.6), MD(8, 82), 82.0), (s*(ME(82)-.6), MD(8, 82)+4.2, 82.0), .03, 6, 'grey')
    for z, w, l in ((125.6, .5, 9.0),): F.loft([[(x, MD(0, zz)+.03, zz) for x in (-.55, .55)]+[(x, MD(0, zz)-.05, zz) for x in (.55, -.55)] for zz in (130.4, 121.0)], 'dark', caps=True)
    # a tall breakwater in a round sweep before No.1, and low straight ones out from No.2's foot
    B = P('Breakwater'); B.crease = 34; out.append(B)
    def bw(q, h, d=.25):
        m = len(q); O_ = outset(q, d)
        V = [(x, MD(x, z)-.05, z) for x, z in q]+[(a, MD(x, z)+h(i/(m-1)), b) for i, ((x, z), (a, b)) in enumerate(zip(q, O_))]; I = outset(q, -.05); V2 = [(x, MD(x, z)-.05, z) for x, z in I]+[(a-.0, MD(x, z)+h(i/(m-1)), b) for i, ((x, z), (a, b)) in enumerate(zip(I, outset(q, d-.05)))]
        up_ = [V[m+i] for i in range(m)]; B.add(V, [(i, i+1, m+i+1, m+i) for i in range(m-1)], 'grey'); B.add(V, [(i+1, i, m+i, m+i+1) for i in range(m-1)], 'grey'); B.tube(up_, .06, 7, 'grey'); L_ = Line(q); n = max(2, round(L_.L/1.3))
        for i in range(n): x, _, z = L_.frame(L_.L*(i+.5)/n, 0).to_translation(); w = h((i+.5)/n); B.push(T(0, MD(x, z), 0) @ L_.frame(L_.L*(i+.5)/n, 0)); B.loft([[(k, -.04, -.02), (k, w-.1, d-.06), (k, -.04, -.75)] for k in (-.03, .03)], 'grey', caps=True); B.pop()
    c = up.curve([(9.9, 73.6), (7.4, 76.3), (4.4, 78.5), (1.6, 79.7), (.01, 80.0)], 5); bw([(x, z) for x, z in c[:-1]]+[(0, 80.0)]+[(-x, z) for x, z in c[:-1][::-1]], lambda t: lerp(.55, 1.15, min(1, 3.0*min(t, 1-t))))
    b = MD(0, 134.6); F.tube([(0, b, 134.9), (0, b+4.4, 135.7)], .055, 8, 'grey'); [F.rod((q*.6, MD(.5, 133.0), 133.0), (0, b+2.0, 135.2), .035, 6, 'grey') for q in S2]; F.lathe([(.1, 0), (.1, .1), (0, .14)], 0, b+4.4, 135.7, 'y', 10, 'grey'); F.beam((-.35, b+1.5, 135.1), (.35, b+1.5, 135.1), .06, .08, 'grey')


def deckwork(out):
    "what little stands on her planks beside her house and aft: flat lids, bitts, two reels, capstans; a clear deck, as the picture has it"
    Q = P('Deck_Fittings'); Q.crease = 34; out.append(Q); pl, bt = lambda x, z, w, l: ush.pl_(Q, x, z, w, l), lambda s, z: [Q.lathe([(.3, 0), (.3, .08), (.22, .12), (.22, .5), (.3, .56), (.3, .68), (0, .7)], s*(ME(z)-1.1), MD(ME(z)-1.1, z+e), z+e, 'y', 22, 'dark') for e in (-.55, .55)]
    for s in S2:
        for x, z, w, l in ((8.3, 41.2, .9, 1.3), (6.6, 37.4, .8, 1.5), (8.6, 31.6, .8, 1.5), (12.2, 14.6, .7, .9), (10.9, 3.6, .9, 1.1), (11.0, -8.6, .9, 1.1), (12.8, -26.0, .9, 1.1), (9.3, -52.6, 1.0, 1.3), (6.6, -87.0, 1.1, 1.5), (3.2, -93.4, 1.1, 2.4), (7.6, -99.0, 1.0, 1.4), (3.0, -105.6, 1.0, 1.4), (4.6, -111.0, 1.0, 1.4)): pl(s*x, z, w, l)
        for z in (40.6, -2.0, -50.4, -88.0, -112.0, -127.0): bt(s, z)
        for z in (-60.0, -94.0, -118.0): ush.fair4(Q, s, z)
        ush.reel(Q, s*2.4, -85.8, .2, .8, 1.3); v = MD(2.6, -108.6); Q.lathe([(.9, 0), (.9, .1), (.55, .18), (.48, .6), (.68, .74), (.68, .9), (.4, .98), (0, 1.0)], s*2.6, v, -108.6, 'y', 30, 'grey')
        for x, z in ((6.2, -89.8), (8.4, -80.0), (4.4, -116.0), (3.2, -122.4)): mushroom(Q, s*x, MD(x, z), z, .26, .65)
    v = MD(0, -113.4); Q.box(3.0, .12, 3.2, 0, v+.05, -113.4, .03, 'grey')
    b = MD(0, -134.0); Q.tube([(0, b, -134.2), (0, b+5.4, -136.6)], .06, 8, 'grey'); [Q.rod((e*.8, b, -132.8), (0, b+2.4, -135.25), .035, 6, 'grey') for e in S2]
