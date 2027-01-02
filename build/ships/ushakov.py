# Admiral Ushakov (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The Ushakov as the owner's three pictures have her (1 Jan 2027: the whole of her from her port bow, her bridge and waist close to,
her quarterdeck from aft): a great flush-decked battleship with a bulge below her belt and a sharp fold along it, nine 406 mm in three triple turrets, eight quadruple
130 mm, twelve quadruple 45 mm in tiers amidships, quadruple 25 mm in nests. She was never built and no plan of her is to be had: a camera was solved for each
picture, the three together with her waterline, and her measured through two of them wherever it could be.

ushakov_lines.py is her hull, ushakov_up.py what stands on it, ushakov_guns.py her guns. Metres: x to port, z ahead of her middle, y over her waterline."""
import algerie as al
NESTS = [(s*x, z) for s in (1, -1) for x, z in ((8.5, 23.2), (10.1, 15.8), (5.1, -125.0))]
UPNEST = [(s*x, y, z) for s in (1, -1) for x, y, z in ((6.25, 12.3, -12.2), (6.15, 13.75, -18.6), (6.15, 13.4, -26.5), (6.35, 12.5, -32.5))]
import ushakov_up as up, ushakov_guns as cg
from ushakov_up import *
from ushakov_lines import L, STATIONS, STERN, F0, T0
from hullform import FT
from parts import rudder

CAM = .018
K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
al.L, al.MD, al.ME, al.K_, al.F0 = L, MD, ME, K_, F0
up.MD, up.SIDE = MD, ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT
Z1, Z2, Z3 = 59.6, 37.1, -75.6                                                         # her three turrets
R1, R2, R3 = 5.6, 6.85, 5.6                                                            # the rings they turn in
Y1, Y2, Y3 = MD(0, Z1)+.05, 9.9, MD(0, Z3)+.05
def U(x, z): return MD(min(abs(x), ME(z)-.02), z)
al.U = U
KINDS = cg.KINDS
SEATS = [('sm406', 'Turret_1', 0, Y1, Z1, 0), ('sm406r', 'Turret_2', 0, Y2, Z2, 0), ('sm406r', 'Turret_3', 0, Y3, Z3, pi),
         ('bl130', 'Secondary_1', 0, up.D1+.4, 20.5, 0), ('bl130d', 'Secondary_2', 0, up.D2+.4, 12.2, 0)]
SEATS += [('bl130', f'Secondary_{"P" if s > 0 else "S"}1', s*12.3, U(12.3, -.6)+.12, -.6, 0) for s in (1, -1)]+[('bl130', f'Secondary_{"P" if s > 0 else "S"}2', s*12.6, U(12.6, -40.2)+.12, -40.2, pi) for s in (1, -1)]+[('bl130d', 'Secondary_7', 0, up.A3+.02, -53.4, pi), ('bl130', 'Secondary_8', 0, up.A4+.02, -62.0, pi)]
Z45 = [(8.9, up.L1, 6.0), (9.9, up.ZP, -5.6), (11.0, up.ZP, -15.5), (11.1, up.ZP, -25.0), (11.0, up.ZP, -38.6), (8.6, up.L1, -46.6)]
SEATS += [('sm45', f'Forty_{"P" if s > 0 else "S"}{i+1}', s*x, y+.02, z, s*a) for s in (1, -1) for i, ((x, y, z), a) in enumerate(zip(Z45, (pi/2,)*6))]
SEATS += [('bl25', f'Quad_{i+1}', x, MD(x, z)+.09, z, 0 if z > 0 else pi) for i, (x, z) in enumerate(NESTS)]+[('bl25', f'Quad_{len(NESTS)+i+1}', x, y+.01, z, (1 if x > 0 else -1)*pi/2) for i, (x, y, z) in enumerate(UPNEST)]
SHEET = {'main': ['sm406', 'sm406r'], 'names': ['No.1', 'No.2', 'No.3'], 'sec': ['bl130', 'bl130d'], 'aa': [('sm45', '45 mm/78 SM-20-ZIF', 45, .5, 5000, 'forty', (-.175, 1.48), ['Twelve quadruple 45 mm in their buckets, six a side amidships.'], 'aa'), ('bl25', '25 mm/79 BL-120', 25, .15, 3000, 'light', (-.175, 1.48), ['Fourteen quadruple 25 mm in nests: forward, aft and up beside her funnels.'], 'aa')]}
# no FIT: the owner wants her plating as clean as her pictures have it (1 Jan 2027), nothing hung on it that they do not show
LAMPS = []
VIEWS = {'bow': ((-110, 40, 230), (0, 8, 52), 32), 'quarter': ((100, 44, -230), (0, 6, -44), 32), 'port': ((380, 20, 0), (0, 14, 0), 46), 'stbd': ((-380, 20, 0), (0, 14, 0), 46), 'top': ((0, 390, 0), (0, 0, .01), 45), 'tower': ((36, 32, 44), (0, 22, 2), 46), 'towerb': ((-40, 36, -36), (0, 22, -4), 46), 'waist': ((46, 28, 14), (4, 10, -16), 44),
         'fcsl': ((34, 30, 160), (0, 6, 100), 44), 'turrets': ((36, 24, 90), (0, 9, 48), 44), 'after': ((34, 30, -98), (0, 12, -50), 44), 'stern': ((-36, 26, -172), (0, 6, -120), 40), 'under': ((-60, -18, -160), (0, -4, -100), 34)}


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, camber=CAM, across=12, paint=lambda z: 'wood'); H.crease = 33; out.append(H)
    up.LAMPS.clear(); underwater(out); sides(out); forecastle(out); barbettes(out); up.house(out); up.bridge(out); up.funnels(out); up.after(out); up.masts(out); midships(out); quarterdeck(out); up.rigging(out); LAMPS[:] = up.LAMPS
    return out, stand(out, SEATS, KINDS, crease_by={k: 24 for k in KINDS})


# ---- below her waterline -----------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d/FT)
    K_.screws(K, [q(7.6, -66.0, -7.4, 9.7, -95.0, -7.5, ((-92.6, 7.6, 10.6),), 4.9), q(3.6, -80.0, -7.9, 5.0, -104.0, -7.6, ((-101.8, 3.2, 6.0),), 4.9)])
    for s in S2:                                                                          # a pair of balanced rudders hung under her run, each drawn in toward its foot
        R = [[(s*6.0+a*w, y, lerp(zf, za, t)) for a, t in [(0, 0), (.5, .1), (.9, .26), (1, .42), (.75, .66), (.35, .88), (0, 1), (-.35, .88), (-.75, .66), (-1, .42), (-.9, .26), (-.5, .1)]] for y, zf, za, w in ((-1.7, -111.6, -121.0, .46), (-4.5, -112.4, -120.4, .42), (-8.7, -114.6, -119.3, .3), (-9.15, -115.4, -118.9, .18))]; K.loft(R, 'hull', caps=True)
    f = table(sorted((z, v) for z, v in ((-96, -7.3), (-104, -5.6), (-112, -3.9), (-121, -2.25)))); K.loft([[(w, f(z)+.5, z), (w, b, z), (-w, b, z), (-w, f(z)+.5, z)] for z, b, w in ((-97, -7.6, .1), (-100, -7.9, .3), (-105, -7.9, .34), (-108, -7.3, .3), (-109, -5.6, .1))], 'hull', caps=True); K.loft([[(w, f(z)+.5, z), (w, b, z), (-w, b, z), (-w, f(z)+.5, z)] for z, b, w in ((-116.6, -3.4, .1), (-118, -5.1, .3), (-120.4, -5.0, .3), (-121.4, -3.0, .1))], 'hull', caps=True)
    for s in S2:                                                                          # bilge keels, deep and straight
        R = []
        for z in [lerp(-16, 55, i/36) for i in range(37)]: t = min(1, (z+16)/4, (55-z)/5); x = L.half(z, -8.0)-.25; d = 1.35*max(.04, t)**.6; R.append([(s*x, -7.75, z), (s*(x+.72*d), -7.9-.72*d, z), (s*(x+.68*d), -8.0-.72*d, z), (s*(x-.15), -8.25, z)])
        K.loft(R if s > 0 else [r[::-1] for r in R], 'hull', caps=True)


# ---- her side --------------------------------------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); F.crease = 34; out.append(F); sh = L.sheer
    for s in S2:
        F.tube([(s*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(-136.0, 135.0, i/240) for i in range(241)]], .06, 6, 'grey'); al.strake(F, s, -96, 78, 3.06, .045, 140)
        for d0, a, b in ((1.5, -132, 130), (3.1, 30, 128)): F.tube([(s*(L.half(z, sh(z)-d0)+.004), sh(z)-d0, z) for z in [lerp(a, b, i/120) for i in range(121)]], .02, 4, 'grey')
        # her scuttles: two rows at her ends, a short third by her bow; none along her belt
        for i in range(20): z = 74+2.75*i; i % 6 != 4 and al.scuttle(F, s, z, sh(z)-1.5, .17); i % 4 not in (1,) and al.scuttle(F, s, z+.9, sh(z)-3.5, .17)
        for i in range(9): z = 92+3.6*i; i % 3 != 2 and al.scuttle(F, s, z, sh(z)-5.4, .16)
        for i in range(18): z = -88-2.45*i; i % 6 != 3 and al.scuttle(F, s, z, sh(z)-1.5, .17); i % 3 != 1 and al.scuttle(F, s, z-.6, sh(z)-3.3, .17)
        al.one_anchor(F, s, 117.75, 9.0, 1.9)
        # the red star on her bow in its white edge
        for k, m, o in ((1.0, 'white', .02), (.84, 'red', .035)):
            zc = 126.6; yc = sh(zc)-2.2; r = .3*k; q = [(r*(1 if i % 2 == 0 else .4)*math.sin(pi*i/5), r*(1 if i % 2 == 0 else .4)*math.cos(pi*i/5)) for i in range(10)]; V = [(s*(L.half(zc+a, yc+b)+o), yc+b, zc+a) for a, b in q]+[(s*(L.half(zc, yc)+o), yc, zc)]; F.add(V, [((i, (i+1) % 10, 10) if s < 0 else ((i+1) % 10, i, 10)) for i in range(10)], m)
        for z in (88, 44.0, -12.4, -58.0, -96.0): F.tube([(s*(L.half(z, v)+.07), v, z) for v in [lerp(sh(z)-.6, 3.3, k/5) for k in range(6)]], .035, 6, 'grey')
        for z in (34.0, 4.6, -70.4): a = z; F.tube([(s*(ME(a)+.05), sh(a)-.55, a), (s*(ME(a)+.28), sh(a)-.5, a), (s*(ME(a-2.6)+.28), sh(a)-.5, a-2.6), (s*(ME(a-2.6)+.25), sh(a)-1.5, a-2.6), (s*(ME(a-2.6)+.03), sh(a)-1.55, a-2.6)], .06, 8, 'grey')     # the davits for her gangways folded against her side
        F.tube([(s*(ME(z)+.12), sh(z)-.95, z) for z in (57.0, 52.0, 47.0, 42.8)], .1, 8, 'grey'); [F.rod((s*(ME(z)-.02), sh(z)-.95, z), (s*(ME(z)+.12), sh(z)-.95, z), .05, 5, 'grey') for z in (56, 50, 44)]
        for z0, z1 in ((11.4, 2.4), (-64.8, -73.8)):                                                # her wooden gangways laid along the edge of the deck
            x = lambda z: s*(ME(z)-.75); y = lambda z: MD(ME(z)-.75, z); n = round(abs(z1-z0)/.34); [F.beam((x(z0)+e, y(z0)+.2, z0), (x(z1)+e, y(z1)+.2, z1), .07, .16, 'wood') for e in (-.42, .42)]; [F.cube(.82, .05, .2, x(z), y(z)+.2, z, 'wood') for z in [lerp(z0, z1, i/n) for i in range(n+1)]]; [F.cube(1.15, .1, .8, x(z), y(z)+.26, z, 'wood') for z in (z0, (z0+z1)/2, z1)]
        for z in (92.0, 62.0, -52.4, -76.6, -101.6): x = ME(z)-.16; F.ring(.33, .075, s*(x-.05), sh(z)+.6, z, 'x', 22, 8, 'red')
    K_.lines(F, fr(134.0), fr(-134.8), 1.9)
    q = [(ME(z)-.16, z) for z in (-134.9, -135.8, -136.35)]; lines_on(F, q+[(-x, z) for x, z in q[::-1]], lambda x, z: MD(x, z), every=.9)


# ---- the barbettes -------------------------------------------------------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); A.crease = 34; out.append(A)
    for z, y1, r in ((Z1, Y1, 6.05), (Z2, Y2+1.2, R2), (Z3, Y3, 6.05)):
        y0 = MD(0, z); A.lathe([(r+.12, y0-.5), (r+.12, y0+.1), (r, y0+.16), (r, y1-.06), (r-.06, y1), (5.4, y1)] if y1-y0 > 1 else [(r+.1, y0-.5), (r+.1, y0+.03), (r, y0+.05), (5.4, y0+.05)], 0, 0, z, 'y', 120, 'grey')
        if y1-y0 > 1:
            [(A.push(T(0, 0, z) @ RY(a)), A.door(0, y0+.1, r, 'z+', .7, 1.6), A.pop()) for a in (2.6, -2.6)]; [(A.push(T(0, 0, z) @ RY(a)), A.rungs(0, y0+.1, y1, r, 'z+', .42, .3, .2), A.pop()) for a in (1.9, -1.9)]
            for s in S2:
                for a in (1.25, 2.1): x = (r+.55)*math.sin(a); zz = z+(r+.55)*math.cos(a); A.push(T(s*(r+.28)*math.sin(a), y0+1.5, z+(r+.28)*math.cos(a)) @ RY(s*a) @ RX(pi/2)); up.raft_(A, 0, -.2, 0, 0, 2.7, 1.1); A.pop()
                for a in (.55, 1.7): up.drumbin(A, s*(r+.6)*math.sin(a), y0, z+(r+.6)*math.cos(a), .42, 1.35)
    for s in S2:
        for x, z in ((12.3, -.6), (12.6, -40.2)): v = U(x, z); A.lathe([(2.15, v-.2), (2.15, v+.06), (2.02, v+.1), (0, v+.1)], s*x, 0, z, 'y', 56, 'grey')


# ---- her forecastle -------------------------------------------------------------------------------------------------------------------------------------------------
def pl_(F, x, z, w, l, h=.3): v = MD(x, z); F.box(w, h, l, x, v+h*.4, z, .05, 'grey'); F.cube(w+.08, .05, l+.08, x, v+h*.9, z, 'grey'); F.beam((x-.12, v+h+.04, z), (x+.12, v+h+.04, z), .04, .05, 'dark')
def bitts_(F, x, z, r=.3, h=1.0, gap=.95): v = MD(x, z); F.box(.95, .16, 2.9, x, v+.08, z, .04, 'dark'); [(F.lathe([(r*1.12, .1), (r, .2), (r, h-.14), (r*1.18, h-.08), (r*1.18, h), (0, h+.02)], x, v, z+e*gap, 'y', 24, 'dark')) for e in S2]
def knight(F, x, z):
    "a low fitting of cast plate with an eye through it: the chain's leads"
    v = MD(x, z); F.loft([[(x+k, v+b, z+a) for a, b in ((-1.7, 0), (1.7, 0), (1.5, .28), (.75, .42), (.55, .95), (.15, 1.25), (-.25, 1.2), (-.6, .8), (-.85, .4), (-1.5, .28))] for k in (-.24, .24)], 'dark', caps=True); F.cube(.5, .34, .5, x, v+.72, z, 'black')
def fair4(F, s, z):
    "a fairlead on her deck's edge, its horns apart"
    x = ME(z)-.3; v = MD(x, z); a = s*math.atan2(ME(z-.5)-ME(z+.5), 1); F.push(T(s*x, v, z) @ RY(-a)); F.box(.5, .12, 1.5, 0, .05, 0, .03, 'dark'); [F.lathe([(.2, .08), (.17, .34), (.24, .44), (0, .46)], 0, 0, e, 'y', 16, 'dark') for e in (-.45, .45)]; F.pop()
def reel(F, x, z, yaw=0, R=.75, w=1.2):
    v = MD(x, z)
    with F.at(T(x, v+R+.1, z) @ RY(yaw)): F.lathe([(0, -w/2), (R, -w/2), (R, -w/2+.06), (R*.5, -w/2+.07), (R*.5, w/2-.07), (R, w/2-.06), (R, w/2), (0, w/2)], ax='x', seg=28, mat='grey'); F.lathe([(R*.72, -w/2+.08), (R*.72, w/2-.08)], ax='x', seg=26, mat='canvas'); [F.beam((s*(w/2+.06), -R-.08, e*R*.8), (s*(w/2+.06), .05, 0), .07, .09, 'grey') for s in S2 for e in S2]; F.tube([(-w/2, .0, -R), (-w/2, R*1.25, -R*.5), (w/2, R*1.25, -R*.5), (w/2, 0, -R)], .03, 5, 'grey')
def forecastle(out):
    F = P('Forecastle'); F.crease = 34; out.append(F)
    for s in S2:
        # the chain: from the hawse at her edge over two leads to a low drum on its bed, blackened all
        xh = ME(112.5)-.5; pts = [(xh, 112.5), (xh-.5, 109.0), (3.9, 104.0), (3.3, 99.4)]; f = lambda t: (table([(i/3, a) for i, (a, _) in enumerate(pts)])(t), table([(i/3, b) for i, (_, b) in enumerate(pts)])(t)); F.cable([(s*f(i/36)[0], MD(*f(i/36))+.2, f(i/36)[1]) for i in range(37)], .15, mat='dark') if 'mat' in P.cable.__code__.co_varnames else F.cable([(s*f(i/36)[0], MD(*f(i/36))+.2, f(i/36)[1]) for i in range(37)], .15)
        x, z = 3.1, 97.6; v = MD(x, z); F.loft([[(s*(x+a*e), v+h, z+b*e) for a, b in ((-1.5, -1.7), (1.5, -1.7), (1.5, .8), (.7, 2.6), (-.7, 2.6), (-1.5, .8))] if s > 0 else [(s*(x+a*e), v+h, z+b*e) for a, b in ((-1.5, .8), (-.7, 2.6), (.7, 2.6), (1.5, .8), (1.5, -1.7), (-1.5, -1.7))] for h, e in ((-.05, 1), (.2, 1), (.28, .94))], 'dark', caps=True); F.lathe([(1.15, .25), (1.15, .42), (.8, .52), (.74, .95), (.86, 1.12), (1.1, 1.18), (1.1, 1.36), (.6, 1.48), (0, 1.5)], s*x, v, z, 'y', 44, 'dark'); [F.beam((s*x+1.02*math.cos(a), v+1.3, z+1.02*math.sin(a)), (s*x+.7*math.cos(a), v+1.48, z+.7*math.sin(a)), .1, .08, 'gun') for a in [2*pi*i/12 for i in range(12)]]
        knight(F, s*(ME(117.0)-.75), 117.0); knight(F, s*(ME(110.6)-.8), 110.6); [knight(F, s*(ME(z)-.45), z) for z in (132.0, 129.6)]
        F.lathe([(1.2, -.05), (1.2, .05), (.8, .12), (.72, .2), (.42, .24), (0, .24)], s*.9, MD(.9, 103.2), 103.2, 'y', 30, 'dark'); [F.lathe([(.55, 0), (.55, .1), (.38, .2), (0, .22)], s*.8, MD(.8, z), z, 'y', 22, 'dark') for z in (105.6, 101.4)]
        for z, w in ((116.0, .52), (110.0, .45), (95.0, .75), (76.0, .76), (41.4, .8)): bitts_(F, s*ME(z)*w, z)
        for z in (98.0, 90.6, 73.4, 45.4, 30.4): fair4(F, s, z)
        for x, z in ((3.9, 93.4), (1.9, 92.6)): v = MD(x, z); F.lathe([(.85, 0), (.85, .1), (.55, .16), (.5, .6), (.66, .72), (.66, .86), (.4, .94), (0, .95)], s*x, v, z, 'y', 28, 'grey'); F.cube(1.7, .1, 1.7, s*x, v+.03, z, 'dark')                # small capstans
        for x, z, w, l in ((1.2, 119.8, .9, 1.4), (2.2, 115.6, .9, 1.3), (1.5, 107.2, .9, 1.3), (2.6, 90.0, 1.0, 1.8), (1.1, 88.0, .8, .9), (2.6, 84.4, 1.0, 1.6), (4.4, 80.2, 1.0, 1.7), (1.3, 82.6, 1.0, 1.6), (6.4, 70.0, 1.3, 2.0), (6.9, 53.0, 1.2, 1.2), (8.9, 48.8, 1.3, 1.4), (7.9, 30.6, 1.4, 1.7), (5.4, 28.2, .9, 1.1)): pl_(F, s*x, z, w, l)
        for x, z in ((3.0, 94.9), (2.5, 91.4), (4.9, 89.0), (6.0, 66.4), (7.2, 62.0), (7.6, 57.2), (6.8, 50.2), (8.0, 46.8), (6.9, 32.6)): mushroom(F, s*x, MD(x, z), z, .26, .75)
        for x, z in ((5.6, 121.6-10), (2.5, 118.2)): F.cube(.9, .7, .9, s*min(x, ME(z)-.8), MD(1, z)+.34, z, 'canvas')
        reel(F, s*7.9, 28.0, .3); reel(F, s*9.2, 54.4, .3, .6, 1.0); F.rod((s*(ME(103.6)-.4), MD(3, 103.6), 103.6), (s*(ME(103.6)-.4), MD(3, 103.6)+4.4, 103.6), .03, 6, 'grey'); F.rod((s*(ME(82)-.6), MD(8, 82), 82.0), (s*(ME(82)-.6), MD(8, 82)+4.2, 82.0), .03, 6, 'grey')
        up.bench(F, s*5.6, MD(5.6, 26.0), 26.0, pi/2, 2.2)
    for z, w, l in ((125.6, .5, 9.0),): F.loft([[(x, MD(0, zz)+.03, zz) for x in (-.55, .55)]+[(x, MD(0, zz)-.05, zz) for x in (.55, -.55)] for zz in (130.4, 121.0)], 'dark', caps=True)
    # a tall breakwater in a round sweep before No.1, and low straight ones out from No.2's foot
    B = P('Breakwater'); B.crease = 34; out.append(B)
    def bw(q, h, d=.25):
        m = len(q); O_ = outset(q, d)
        V = [(x, MD(x, z)-.05, z) for x, z in q]+[(a, MD(x, z)+h(i/(m-1)), b) for i, ((x, z), (a, b)) in enumerate(zip(q, O_))]; I = outset(q, -.05); V2 = [(x, MD(x, z)-.05, z) for x, z in I]+[(a-.0, MD(x, z)+h(i/(m-1)), b) for i, ((x, z), (a, b)) in enumerate(zip(I, outset(q, d-.05)))]
        up_ = [V[m+i] for i in range(m)]; B.add(V, [(i, i+1, m+i+1, m+i) for i in range(m-1)], 'grey'); B.add(V, [(i+1, i, m+i, m+i+1) for i in range(m-1)], 'grey'); B.tube(up_, .06, 7, 'grey'); L_ = Line(q); n = max(2, round(L_.L/1.3))
        for i in range(n): x, _, z = L_.frame(L_.L*(i+.5)/n, 0).to_translation(); w = h((i+.5)/n); B.push(T(0, MD(x, z), 0) @ L_.frame(L_.L*(i+.5)/n, 0)); B.loft([[(k, -.04, -.02), (k, w-.1, d-.06), (k, -.04, -.75)] for k in (-.03, .03)], 'grey', caps=True); B.pop()
    c = up.curve([(9.9, 73.6), (7.4, 76.3), (4.4, 78.5), (1.6, 79.7), (.01, 80.0)], 5); bw([(x, z) for x, z in c[:-1]]+[(0, 80.0)]+[(-x, z) for x, z in c[:-1][::-1]], lambda t: lerp(.55, 1.15, min(1, 3.0*min(t, 1-t))))
    bw([(11.6, 39.6), (6.4, 43.4)], lambda t: lerp(.4, 1.1, t)); bw([(-6.4, 43.4), (-11.6, 39.6)], lambda t: lerp(1.1, .4, t))
    b = MD(0, 134.6); F.tube([(0, b, 134.9), (0, b+4.4, 135.7)], .055, 8, 'grey'); [F.rod((q*.6, MD(.5, 133.0), 133.0), (0, b+2.0, 135.2), .035, 6, 'grey') for q in S2]; F.lathe([(.1, 0), (.1, .1), (0, .14)], 0, b+4.4, 135.7, 'y', 10, 'grey'); F.beam((-.35, b+1.5, 135.1), (.35, b+1.5, 135.1), .06, .08, 'grey')


# ---- the deck beside her houses; her quarterdeck --------------------------------------------------------------------------------------------------------
def midships(out):
    M = P('Deck_Fittings'); M.crease = 34; out.append(M)
    for i, z in enumerate((29.3, 28.1, 26.9)): v = MD(0, z); M.box(7.4, .75, .72, -1.4, v+.42, z, .05, 'grey'); [M.cube(.08, .8, .78, x, v+.42, z, 'grey') for x in (-4.4, -2.4, -.4, 1.6)]                                    # three long spare-part boxes across the deck
    for s in S2: boom_(M, (s*9.6, MD(9.6, 35)+.12, 35.0), (s*12.9, MD(12.9, 27.6)+.12, 27.8))
    for s in S2:
        for z in (26.0, -21.0-4.0, -56.4): bitts_(M, s*(ME(z)-1.1), z, .26, .85, .8)
        for z in (23.0, -34.6, -61.4): fair4(M, s, z)
        for x, z, w, l in ((11.6, 7.4, 1.0, 1.9), (13.1, -5.0, 1.0, 1.3), (11.0, -7.2, .9, 1.0), (13.6, -36.0, .9, 1.1), (12.6, -45.4, 1.0, 1.3), (11.0, 20.0, .9, 1.0)): pl_(M, s*x, z, w, l)
        for x, z in ((10.0, -8.3), (10.2, -9.2), (9.9, 12.2), (9.3, -18.6), (9.4, -31.0), (12.6, -25.2)): mushroom(M, s*x, MD(x, z), z, .26, .6)
        for x, z in ((9.4, -14.9), (8.9, -33.4)): up.bench(M, s*x, MD(x, z), z, pi/2, 1.8)
        M.box(.9, .7, 2.6, s*6.6, MD(6, 20)+.36, 21.2, .05, 'grey'); M.box(.6, .5, 4.0, s*6.4, MD(6, 15)+.26, 15.8, .05, 'grey') ; hosereel(M, s*13.9, MD(13.9, -23.4), -23.4, 0, .36, .6); hosereel(M, s*8.6, MD(8.6, 2.9+9), 11.9, s*.6, .36, .6)


def boom_(M, a, b, w=.7, h=.55):
    "a lattice boom lying along the planks"
    a, b = Vector(a), Vector(b); d = b-a; e = Vector((d.z, 0, -d.x)).normalized()*w/2; n = max(4, round(d.length/.9)); f = lambda t, s, v: tuple(a+d*t+e*s*(1-.5*t)+Vector((0, v*h*(1-.4*t), 0)))
    for s in S2: M.beam(f(0, s, 0), f(1, s, 0), .09, .1, 'grey'); M.beam(f(0, s, 1), f(1, s, 1), .07, .08, 'grey'); [M.rod(f(i/n, s, i % 2), f((i+1)/n, s, (i+1) % 2), .025, 4, 'grey') for i in range(n)]
    for i in range(n+1): M.rod(f(i/n, 1, 0), f(i/n, -1, 0), .025, 4, 'grey'); M.rod(f(i/n, 1, 1), f(i/n, -1, 1), .025, 4, 'grey')


def quarterdeck(out):
    "a broad clear sweep of planking: the landing circle painted on it, flats and vents, reels, capstans and chain right aft"
    Q = P('Quarterdeck'); Q.crease = 34; out.append(Q); D = MD
    zc = -107.2
    for r0, r1 in ((4.3, 3.85), (2.45, 2.15)): n = 64; V = [(r*math.cos(2*pi*i/n), D(r*math.cos(2*pi*i/n), zc+r*math.sin(2*pi*i/n))+.018, zc+r*math.sin(2*pi*i/n)) for r in (r0, r1) for i in range(n)]; Q.add(V, [(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)], 'white')
    for x0, z0, x1, z1, m, w in ((-.8, -1.1, -.8, 1.1, 'white', .32), (.8, -1.1, .8, 1.1, 'white', .32), (-.8, 0, .8, 0, 'white', .32), (-5.0, -5.0, -5.0, 5.0, 'yellow', .14), (5.0, -5.0, 5.0, 5.0, 'yellow', .14), (-5.0, -5.0, 5.0, -5.0, 'yellow', .14), (-5.0, 5.0, 5.0, 5.0, 'yellow', .14)):
        d = Vector((x1-x0, 0, z1-z0)); l = d.length; d.normalize(); e = Vector((d.z, 0, -d.x))*w/2; n = max(1, round(l/1.5)); V = []
        for i in range(n+1):
            p = Vector((x0, 0, zc+z0))+d*l*i/n
            for g in (p-e, p+e): V.append((g.x, D(g.x, g.z)+.017, g.z))
        f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)]; a, b, c = [Vector(V[i]) for i in f[0][:3]]; Q.add(V, f if (b-a).cross(c-a).y > 0 else [g[::-1] for g in f], m)
    for s in S2:
        for z in (-66.4, -91.6, -113.4, -127.6): bitts_(Q, s*(ME(z)-1.3), z)
        for z in (-63.0, -84.0, -95.4, -116.8, -130.4): fair4(Q, s, z)
        for x, z, w, l in ((4.6, -88.2, .9, 1.1), (8.9, -84.4, 1.2, 1.5), (7.4, -69.0, 1.1, 1.4), (10.2, -74.0, 1.1, 1.4), (7.4, -101.0, 1.0, 1.4), (4.2, -98.4, 1.0, 1.3), (6.9, -112.6, 1.0, 1.4), (2.4, -116.4, 1.0, 1.4), (3.4, -127.0, .9, 1.1), (1.4, -130.2, .8, 1.0), (9.8, -66.6, 1.0, 1.3)): pl_(Q, s*x, z, w, l)
        for x, z in ((6.6, -71.2), (7.2, -74.2), (6.6, -79.4), (3.6, -86.4), (5.9, -96.0), (7.2, -106.0), (5.2, -115.4), (2.2, -119.4), (6.4, -119.8)): mushroom(Q, s*x, D(x, z), z, .26, .7)
        reel(Q, s*2.0, -89.2, .25); reel(Q, s*4.6, -91.0, .25); up.raft_(Q, s*5.6, D(5.6, -117.6), -117.6, .5, 2.4, 1.2); up.raft_(Q, s*(ME(-111)-.9), D(8, -111), -111.0, 0, 2.6, 1.1)
        for z in (-82.4, -99.0): x = ME(z)-1.1; [Q.lathe([(0, -.9), (.26, -.86), (.26, .86), (0, .9)], s*x, D(x, z)+.3, z+e*2.0, 'z', 18, 'grey') for e in (0, 1)]                                                   # smoke floats in their racks along her edge
        zc2, x = -104.0, ME(-104)-1.7; Q.whaleboat(s*x, D(x, zc2)+.3, zc2, 5.6, 1.7, .9, s*.09, True, 'canvas', ()); [Q.tube([(s*(ME(zc2+e)-.3), D(8, zc2+e)+v, zc2+e+(h if e < 0 else -h)) for h, v in ((0, 0), (0, 1.3), (.35, 1.85), (1.1, 1.95), (1.8, 1.55), (2.3, .9))], .11, 9, 'grey') for e in (-3.0, 2.8)]
        x, z = 2.1, -124.8+1.2; v = D(x, z-4); Q.lathe([(1.0, 0), (1.0, .12), (.66, .2), (.58, .7), (.8, .84), (.8, 1.0), (.45, 1.1), (0, 1.12)], s*1.9, D(1.9, -126.4), -126.4, 'y', 34, 'dark')
        Q.rod((s*(ME(-97)-.6), D(9, -97), -97), (s*(ME(-97)-.6), D(9, -97)+4.6, -97), .03, 6, 'grey')
    Q.cable([(lerp(.6, .35, i/20), D(0, lerp(-127.4, -134.4, i/20))+.16, lerp(-127.4, -134.4, i/20)) for i in range(21)], .12); Q.loft([[(x+.35, D(0, z)+h, z) for x, h in ((-.5, -.05), (.5, -.05), (.42, .1), (-.42, .1))] for z in (-135.6, -130.4)], 'dark', caps=True); al.one_anchor(Q, -1, -134.6, 6.0, .95)
    b = D(0, -134.4); Q.tube([(0, b, -134.6), (0, b+6.4, -137.4)], .06, 8, 'grey'); [Q.rod((e*.8, b, -133.2), (0, b+2.6, -135.75), .035, 6, 'grey') for e in S2]; Q.lathe([(.1, 0), (.1, .1), (0, .14)], 0, b+6.4, -137.4, 'y', 10, 'grey')
    Q.add([(x, y, z) for x, y, z in ((0, b+6.3, -137.35), (0, b+4.4, -136.55), (0, b+4.1, -139.6), (0, b+6.0, -140.3))], [(0, 1, 2, 3), (3, 2, 1, 0)], 'white') if False else None
