# Condé (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The Conde as the owner's three pictures have her (1 Jan 2027: the whole of her from her port bow, her upperworks from
abeam, her starboard quarter): a long flush-decked cruiser, twelve 240 mm in three quadruple turrets, eight twin 130 mm stepped at the ends of her houses and
eight twin 100 mm on her raised decks, torpedo tubes in a recess each side, two funnels thrown apart. She was a study, never built, and no plan of her is to be had:
a camera was solved for each picture, the three together with her waterline, and her measured through two of them wherever it could be.

conde_lines.py is her hull, conde_up.py what stands on it, conde_guns.py her guns. Metres: x to port, z ahead of her middle, y over her waterline."""
import algerie as al
from conde_up import *
from conde_lines import L, STATIONS, STERN, F0, T0
import conde_up as up, conde_guns as cg
from hullform import FT
from parts import bilge_keel, rudder

CAM = .02
K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
al.L, al.MD, al.ME, al.K_, al.F0 = L, MD, ME, K_, F0
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT
Z1, Z2, Z3 = 60.8, 42.5, -66.4                                                         # her three turrets
Y1, Y2, Y3 = 5.95, 8.72, 5.98                                                          # the rings they turn on
def U(x, z): return MD(min(abs(x), ME(z)-.02), z)
al.U = U

KINDS = cg.KINDS
ROWS = {'t130c': [(7.5, 26.0, 0), (8.6, 18.4, 0), (7.95, -38.3, pi), (6.9, -46.4, pi)], 't100c': [(7.6, 12.5, 0), (9.5, 6.5, 0), (8.8, -25.5, pi), (7.3, -31.6, pi)]}
STAND = {('t130c', 1): 1.75, ('t130c', 2): 1.75}                                        # the ones on a pale drum, and how high
SEATS = [('q240', 'Turret_1', 0, Y1, Z1, 0), ('q240', 'Turret_2', 0, Y2, Z2, 0), ('q240', 'Turret_3', 0, Y3, Z3, pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    SEATS += [('t130c', f'Secondary_{s}{i+1}', sg*x, U(x, z)+.12+STAND.get(('t130c', i), 0), z, a) for i, (x, z, a) in enumerate(ROWS['t130c'])]; SEATS += [('t100c', f'Hundred_{s}{i+1}', sg*x, RD+.1, z, sg*pi/2) for i, (x, z, a) in enumerate(ROWS['t100c'])]
SHEET = {'main': ['q240'], 'names': ['No.1', 'No.2', 'No.3'], 'sec': ['t130c'], 'aa': [('t100c', '100 mm/45 Model 1930', 100, 4.0, 9000, 'dp', (-.175, 1.396), ['Her eight twin 100 mm on her raised decks, four a side.'], 'dp')]}
FIT = dict(seed=240, dense=.6, bridges=('Bridge', 'Bridge_House', 'Tower', 'Tower_Gallery', 'Tower_Head', 'After_Control'))
LAMPS = []
VIEWS = {'bow': ((-90, 34, 190), (0, 8, 44), 32), 'quarter': ((84, 36, -190), (0, 6, -36), 32), 'port': ((310, 18, 0), (0, 12, 0), 46), 'stbd': ((-310, 18, 0), (0, 12, 0), 46), 'top': ((0, 320, 0), (0, 0, .01), 45), 'tower': ((34, 30, 46), (0, 21, 8), 46), 'towerb': ((-36, 34, -30), (0, 22, 4), 46), 'mack': ((40, 30, -46), (0, 18, -12), 44),
         'waist': ((44, 24, 10), (4, 9, -10), 44), 'fcsl': ((26, 22, 126), (0, 6, 84), 44), 'turrets': ((32, 22, 86), (0, 9, 44), 44), 'after': ((-30, 28, -94), (0, 9, -50), 44), 'stern': ((-30, 20, -140), (0, 5, -98), 40), 'under': ((-50, -16, -132), (0, -4, -86), 34)}
WB, WA = 102.6, -109.6                                                                  # where her planking begins and ends: bare slate plate beyond


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'wood' if WA < z < WB else 'slate'); H.crease = 40; out.append(H)
    up.LAMPS.clear(); underwater(out); sides(out); forecastle(out); barbettes(out); up.house(out, MD); up.tower(out); up.tower_top(out); up.funnel(out); up.rdeck(out, ME, MD); up.gear(out); up.after(out, MD); midships(out); quarterdeck(out); up.rigging(out, MD); LAMPS[:] = up.LAMPS
    return out, stand(out, SEATS, KINDS, crease_by={'q240': 26, 't130c': 26, 't100c': 26})


# ---- below her waterline -----------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(5.7, -56.0, -5.2, 6.68, -81.8, -5.28, ((-79.9, 3.9, 5.0),), 8.4), q(2.7, -70.0, -5.6, 3.34, -94.4, -5.3, ((-92.6, .35, 2.5),), 8.4)])
    rudder(K, [(-7.35, -100.9), (-7.15, -100.25), (-6.8, -100.05), (-5.2, -100.0), (-3.0, -100.0), (-1.9, -100.0), (-1.35, -100.0)], [(-7.0, -106.9), (-6.75, -107.5), (-6.3, -107.72), (-4.0, -107.66), (-2.0, -107.58), (-1.0, -107.5), (-.75, -107.4)], .8); 
    sk = [(-70, -7.44), (-78, -7.12), (-86, -6.72), (-91, -6.4), (-96, -5.72), (-99.75, -5.12)]; hb = lambda z: table(inv_)(z); inv_ = sorted((z, v) for z, v in ((-66, -7.3), (-72, -6.9), (-80, -5.7), (-88, -4.3), (-94, -3.25), (-99, -2.4), (-104, -1.6)))      # the deadwood under her run, between the inner shafts
    K.loft([[(w*.5, b, z), (w*.16, b-.02, z), (-w*.16, b-.02, z), (-w*.5, b, z), (-w*.9, hb(z)+.15, z), (w*.9, hb(z)+.15, z)] for (z, b), w in zip(sk, (.9, .85, .75, .66, .55, .4))], 'hull', caps=True); bilge_keel(K, L, -44, 44, y=lambda z: -5.7+.5*(z/44)**2, d=1.0)
    for s in S2:                                                                     # the guards over her outer screws: one bar bowed out from her side, its ends flattened on to her, five struts up
        g = lambda t: (lambda z, v: (s*(L.half(z, v)+1.75*math.sin(pi*t)**.8), v, z))(lerp(-85.2, -76.0, t), 1.05-.35*t); K.tube([g(i/20) for i in range(21)], .12, 9, 'grey'); [K.loft([[(s*(L.half(z+e, v)+o), v+b, z+e) for o, b in ((-.05, -.25), (.06, -.2), (.06, .2), (-.05, .25))] for e in (-.5, .5)], 'grey', caps=True) for z, v in ((-85.2, 1.05), (-76.0, .7))]
        for t, z in ((.3, -82.6), (.3, -81.0), (.55, -81.0), (.55, -79.4), (.8, -79.0), (.8, -77.6)): K.rod(g(t), (s*(L.half(z, 2.9)-.03), 2.9, z), .05, 6, 'grey')


# ---- her side --------------------------------------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); F.crease = 34; out.append(F); sh = L.sheer
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in [lerp(T0-2, T0+6.8, k/12) for k in range(13)]]], .065, 8, 'hull')
    for sg in S2:
        F.tube([(sg*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(-112.5, 113.3, i/230) for i in range(231)]], .055, 6, 'grey')
        for v0, a, b in ((2.0, -108, 106), (3.7, -110, 108)): al.strake(F, sg, a, b, v0, .03, 120)
        for i in range(44): z = -107+5.0*i; t = sh(z)-.15; F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(.75, t, k/7) for k in range(8)]], .02, 4, 'grey')
        # her scuttles, as the pictures have them: a long row under her deck with gaps, a second below it, a short third by her bow
        for i in range(74): z = -104+2.75*i; i % 7 not in (4,) and al.scuttle(F, sg, z, sh(z)-1.15, .18)
        for i in range(46): z = -98+4.25*i; i % 5 not in (1, 3) and al.scuttle(F, sg, z, sh(z)-2.75, .17)
        for i in range(8): z = 68+4.0*i; i % 4 != 2 and al.scuttle(F, sg, z, sh(z)-4.2, .17)
        for z in (94, 74, 50.6, 31.4, 15.2, -19.4, -36.8, -57.4, -78.6, -99.0):
            v = 1.2
            while v < sh(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for z in (56.4, 21.4, -12.4, -46.6, -84.0): F.tube([(sg*(L.half(z, v)+.07), v, z) for v in [lerp(sh(z)-.6, 2.1, k/5) for k in range(6)]], .035, 6, 'grey')
        for z0, z1 in ((37.2, 28.7), (-54.0, -63.0)):                                                # her gangways folded on the rail, their wooden treads showing
            x = lambda z, e=0: sg*(ME(z)-.28+e); n = round(abs(z1-z0)/.36)
            for v in (.12, .95): F.beam((x(z0), sh(z0)+v, z0), (x(z1), sh(z1)+v, z1), .09, .12, 'wood')
            [F.beam((x(z), sh(z)+.1, z), (x(z), sh(z)+.95, z), .05, .05, 'wood') for z in [lerp(z0, z1, i/n) for i in range(n+1)]]; F.cube(.3, .8, .9, x((z0+z1)/2, -.2), sh(z0)+.5, (z0+z1)/2, 'wood')
        for z in (70.0, 46.0, 24.0, -50.6, -78.0, -97.0): x = ME(z)-.16; F.ring(.33, .075, sg*(x-.05), sh(z)+.6, z, 'x', 22, 8, 'red')                        # lifebuoys on her rail
        for z0, z1 in ((15.0, 11.8), (1.0, -.8)): pass


# ---- the barbettes -------------------------------------------------------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); A.crease = 34; out.append(A)
    for z, y1, r in ((Z1, Y1-.02, 4.74), (Z2, Y2-.02, 4.74), (Z3, Y3-.02, 4.74)):
        y0 = MD(0, z); A.lathe([(r+.14, y0-.4), (r+.14, y0+.12), (r, y0+.2), (r, y1-.12), (r-.1, y1), (4.2, y1)], 0, 0, z, 'y', 96, 'grey')
        if z == Z2:
            for v in (6.2, 7.3): A.ring(r+.01, .025, 0, v, z, 'y', 96, 4, 'grey')
            for i in range(20): A.push(T(0, 0, z) @ RY(2*pi*i/20)); A.cube(.1, y1-y0-.3, .03, 0, (y1+y0)/2, r, 'grey'); A.pop()
            for a in (.9, -.9): A.push(T(0, 0, z) @ RY(a)); A.door(0, y0+.1, r, 'z+', .7, 1.5); A.port(1.1, y0+1.6, r-.13, 'z+', .18); A.pop()
            for a in (1.5, -1.5): A.push(T(0, 0, z) @ RY(a)); A.rungs(0, y0+.1, y1, r, 'z+', .42, .3, .2); A.pop()
    for s in S2:
        for i in (1, 2): x, z, a = ROWS['t130c'][i]; v = U(x, z); h = STAND[('t130c', i)]; A.lathe([(2.3, v-.15), (2.3, v+.1), (1.95, v+.3), (1.8, v+.7), (1.8, v+h-.12), (1.9, v+h-.05), (1.9, v+h), (0, v+h+.01)], s*x, 0, z, 'y', 60, 'grey'); [(A.push(T(s*x, 0, z) @ RY(2*pi*n/10)), A.cube(.08, h-.8, .024, 0, v+h/2+.3, 1.8, 'grey'), A.pop()) for n in range(10)]; A.push(T(s*x, 0, z) @ RY(s*2.4)); A.door(0, v+.2, 1.85, 'z+', .6, 1.3); A.pop()
        for i in (0, 3): x, z, a = ROWS['t130c'][i]; v = U(x, z); A.lathe([(2.1, v-.15), (2.1, v+.06), (1.98, v+.1), (0, v+.1)], s*x, 0, z, 'y', 56, 'slate')
        for x, z, a in ROWS['t100c']: A.lathe([(1.75, RD-.05), (1.75, RD+.05), (1.64, RD+.08), (0, RD+.08)], s*x, 0, z, 'y', 52, 'slate')


# ---- her forecastle -------------------------------------------------------------------------------------------------------------------------------------------------
def pl_(F, x, z, w, l): v = MD(x, z); F.box(w, .2, l, x, v+.08, z, .04, 'grey'); F.cube(w+.08, .05, l+.08, x, v+.19, z, 'grey'); F.beam((x-.12, v+.24, z), (x+.12, v+.24, z), .04, .05, 'dark')
def capstan(F, x, z, r=1.0, d=1):
    "a capstan as the pictures have it: blackened, a fat ribbed drum on a low bed that runs on toward the chain"
    v = MD(x, z); F.loft([[(x+a*r*1.15*e, v+h, z+d*(b*r if b < 2 else b*r)) for a, b in ((-1, -1.3), (1, -1.3), (1, 1.2), (.6, 2.9), (-.6, 2.9), (-1, 1.2))] for h, e in ((-.05, 1), (.2, 1), (.28, .94))][::1], 'dark', caps=True)
    F.lathe([(r*1.1, .2), (r*1.1, .36), (r*.82, .44), (r*.74, .6), (r*.7, .95), (r*.78, 1.1), (r*1.02, 1.18), (r*1.02, 1.36), (r*.86, 1.44), (r*.5, 1.46), (r*.5, 1.54), (0, 1.56)], x, v, z, 'y', 40, 'dark')
    for i in range(10): a = 2*pi*i/10; F.beam((x+r*.76*math.cos(a), v+.5, z+r*.76*math.sin(a)), (x+r*.76*math.cos(a), v+1.08, z+r*.76*math.sin(a)), .1, .1, 'dark'); F.lathe([(.05, 0), (0, .03)], x+r*.93*math.cos(a), v+1.42, z+r*.93*math.sin(a), 'y', 6, 'gun')
    F.box(r*.9, .5, r*.9, x, v+.45, z+d*r*1.7, .1, 'dark')
def forecastle(out):
    F = P('Forecastle'); F.crease = 34; out.append(F); al.one_anchor(F, 1, 104.0, 4.2, 1.05); al.one_anchor(F, -1, 104.0, 4.2, 1.05)
    for s in S2:
        xc, zc, xh, zh = s*2.07, 82.3, s*1.8, 101.6; f = lambda t: (lerp(xh, xc*.75, t), lerp(zh, zc+1.0, t)); F.cable([(f(i/24)[0], MD(*f(i/24))+.14, f(i/24)[1]) for i in range(25)], .1, mat='dark') if 'mat' in P.cable.__code__.co_varnames else F.cable([(f(i/24)[0], MD(*f(i/24))+.14, f(i/24)[1]) for i in range(25)], .1); F.lathe([(.55, 0), (.55, .18), (.4, .32), (.27, .32), (.27, .02), (0, .02)], xh, MD(xh, zh), zh+.1, 'y', 24, 'grey'); capstan(F, xc, zc, .95)
        for t in (.25, .55): x, z = f(t); F.box(.48, .32, 1.05, x, MD(x, z)+.18, z, .05, 'grey'); F.beam((x, MD(x, z)+.3, z), (x, MD(x, z)+.66, z-.4), .09, .09, 'grey')
        F.lathe([(.1, 0), (.08, .9), (0, .92)], xc+s*1.5, MD(3.5, 80.6), 80.6, 'y', 12, 'brass'); F.handwheel(.3, xc+s*1.5, MD(3.5, 80.6)+.95, 80.6, ax='y', mat='brass', knob=False); hosereel(F, s*3.3, MD(3.3, 77.4), 77.0, s*.3, .4, .7) if s < 0 else None
        for z, w in ((108.0, .7), (97.4, .82), (86.4, .86), (73.0, .9), (53.6, .92), (36.4, .93)): F.bitts(s*ME(z)*w, MD(ME(z)*w, z), z, 0, .16, .5)
        for z in (110.0, 104.0, 95.0, 84.0, 70.8, 55.6, 40.4): chock(F, s*(ME(z)-.16), L.sheer(z), z, s*math.atan2(ME(z-.5)-ME(z+.5), 1)*-1, 1.0, .45)
        for z, w, r, h in ((34.0, 7.4, .3, .5),): mushroom(F, s*w, MD(w, z), z, r, h)
        [pl_(F, s*x, z, w, l) for x, z, w, l in ((2.6, 92.0, .8, .9), (3.9, 86.6, .8, .8), (4.2, 74.4, 1.0, 1.2), (1.3, 72.6, .8, .9), (4.6, 56.0, .9, 1.0), (6.1, 50.4, 1.5, .8))]
        F.tube([(s*(ME(z)-.5), MD(ME(z)-.5, z)+.22, z) for z in [lerp(64, 52, i/8) for i in range(9)]], .09, 8, 'grey') if s > 0 else None
    # the spare cable's reel on her middle line, a capstan on the bare plate right forward
    z = 90.0; v = MD(0, z); F.lathe([(0, -.72), (.58, -.72), (.58, -.66), (.34, -.64), (.34, .64), (.58, .66), (.58, .72), (0, .72)], 0, v+.66, z, 'x', 28, 'grey'); F.lathe([(.5, -.6), (.5, .6)], 0, v+.66, z, 'x', 24, 'canvas'); [F.beam((s*.82, v, z+e*.55), (s*.82, v+.68, z), .08, .1, 'grey') for s in S2 for e in S2]
    capstan(F, 0, 106.0, .6); F.cable([(0, MD(0, zz)+.12, zz) for zz in [lerp(105.2, 91.0, i/16) for i in range(17)]], .06)
    # the V of her breakwater: a low smooth wall on knees, its point forward
    B = P('Breakwater'); B.crease = 34; out.append(B); f = lambda t: (6.35*(1-t), lerp(65.4, 70.6, t)); d = math.atan2(6.35, 5.2)
    for s in S2:
        N = Vector((math.cos(d), 0, math.sin(d))); q = [f(i/16) for i in range(17)]; h = lambda t: lerp(.62, .95, t); foot = [(s*x, MD(x, z)-.05, z) for x, z in q]; top = [(s*(x+N.x*.16), MD(x, z)+h(i/16), z+N.z*.16) for i, (x, z) in enumerate(q)]; V = foot+top; m = 17
        B.add(V, [((i, i+1, m+i+1, m+i) if s < 0 else (i+1, i, m+i, m+i+1)) for i in range(16)], 'grey'); B.add([(x-s*N.x*.05, y, z-N.z*.05) for x, y, z in V], [((i+1, i, m+i, m+i+1) if s < 0 else (i, i+1, m+i+1, m+i)) for i in range(16)], 'grey'); B.tube(top, .055, 7, 'grey')
        for i in range(12): x, z = f((i+.5)/12); v = MD(x, z); B.push(T(s*x, v, z) @ RY(s*(pi/2-d) if False else s*math.atan2(N.x, N.z))); B.loft([[(k, -.04, -.03), (k, h((i+.5)/12)-.1, .1), (k, -.04, -.6)] for k in (-.03, .03)], 'grey', caps=True); B.pop()
    K_.lines(F, fr(113.2), fr(15.4), 1.9)
    b = MD(0, 112.4); F.tube([(0, b, 112.9), (0, b+4.6, 113.5)], .05, 8, 'grey'); [F.rod((q*.6, MD(.6, 111.0), 111.0), (0, b+2.0, 113.15), .03, 6, 'grey') for q in S2]; F.lathe([(.09, 0), (.09, .1), (0, .14)], 0, b+4.6, 113.5, 'y', 10, 'grey'); F.beam((0, b+.1, 111.4), (0, b+1.5, 111.6), .1, .1, 'grey'); F.lathe([(0, .5), (.1, .48), (.15, .3), (.17, .12), (.24, 0), (.2, 0), (0, .1)], 0, b+1.0, 111.9, 'y', 20, 'brass'); F.beam((0, b+1.5, 111.55), (0, b+1.5, 112.0), .05, .06, 'grey')


# ---- the deck beside her houses; her quarterdeck --------------------------------------------------------------------------------------------------------
def midships(out):
    M = P('Deck_Fittings'); M.crease = 34; out.append(M); D = lambda x, z: MD(x, z)
    K_.lines(M, fr(15.4), fr(-18.6), 1.9) if False else None; K_.lines(M, fr(-2.6), fr(-18.5), 1.9)
    for s in S2:
        for z in (31.6, 22.4, -36.4, -52.6): M.bitts(s*(ME(z)-.75), D(ME(z)-.75, z), z, 0, .2, .72)
        for z in (28.0, -42.4, -56.6): chock(M, s*(ME(z)-.16), L.sheer(z), z, 0, 1.0, .45)
        for x, z, r, h in ((6.0, 34.6, .34, .6), (5.9, 22.2, .34, .6), (6.0, -42.6, .32, .5), (5.9, -51.2, .32, .5), (7.4, -51.2, .32, .5)): mushroom(M, s*x, D(x, z), z, r, h)
        for x, z in ((5.7, 24.0), (5.6, -44.2)): ready_box(M, s*x, D(x, z), z, 1.1, .8, .5, s*pi/2)
        M.box(1.3, .9, .9, s*9.5, D(9.5, -4.6)+.43, -4.3, .05, 'grey'); hatch(M, s*9.6, D(9.6, -17.3), -17.3, 1.0, 1.2); up.drumbin(M, s*6.4, D(6.4, -53.4), -54.6)


def quarterdeck(out):
    "a clear sweep of planking, as the picture has it: small flats, bitts along her edge, two benches, the one capstan"
    Q = P('Quarterdeck'); Q.crease = 34; out.append(Q); D = lambda x, z: MD(x, z)
    for s in S2:
        for z, x in ((-84.1, 5.6), (-98.9, 3.86), (-106.2, 2.3), (-91.6, 4.8), (-76.6, 6.4), (-68.2, 7.1)): Q.bitts(s*x, D(x, z), z, s*.1, .15, .48)
        for z in (-74.0, -87.4, -95.0, -102.6, -109.4): chock(Q, s*(ME(z)-.18), L.sheer(z), z, s*math.atan2(ME(z+.5)-ME(z-.5), 1), .9, .4)
        up.bench(Q, s*1.5, D(1.5, -80.1), -80.1, pi/2, 2.0); [Q.tube([(s*ME(-112.6)*.8, 5.6, -112.6), (s*.9, 4.9, -113.9-.25)], .035, 6, 'grey') for _ in (0,)]
    for x, z, w, l in ((2.0, -96.3, .9, .9), (-1.4, -85.2, .8, .9), (2.3, -83.3, .9, .9), (-3.55, -76.3, 1.1, 1.5), (2.2, -103.7, .9, 1.0), (-.2, -107.3, .9, 1.1), (3.6, -76.6, 1.1, 1.3), (4.0, -90.2, .8, .9), (-3.0, -92.4, .8, .8)): pl_(Q, x, z, w, l)
    capstan(Q, -.6, -103.6, .85, -1)
    Q.cable([(lerp(-.6, -.3, i/12), D(0, lerp(-106.0, -110.4, i/12))+.14, lerp(-106.0, -110.4, i/12)) for i in range(13)], .09); o = [(-.3+.75*math.sin(a), -110.9+1.5*math.cos(a)) for a in [2*pi*i/24 for i in range(24)]]; v = D(0, -110.9); Q.prism([(x, z) for x, z in o][::-1], v-.06, v+.06, 'grey'); Q.tube([(x, v+.08, z) for x, z in o], .05, 6, 'grey', closed=True); Q.prism([(-.3+(x+.3)*.45, -110.9+(z+110.9)*.5) for x, z in o][::-1], v+.05, v+.07, 'black')
    al.one_anchor(Q, -1, -112.0, 2.0, .7)
    K_.lines(Q, fr(-34.6), fr(-112.0), 1.9); b = D(0, -112.6); Q.tube([(0, b, -112.7), (0, b+7.2, -116.0)], .055, 8, 'grey'); [Q.rod((e*.7, b, -111.6), (0, b+2.7, -113.95), .03, 6, 'grey') for e in S2]; Q.lathe([(.1, 0), (.1, .1), (0, .14)], 0, b+7.2, -116.0, 'y', 10, 'grey')
    q = [(ME(z)-.18, z) for z in (-111.4, -112.3, -113.1)]; lines_on(Q, q+[(-x, z) for x, z in q[::-1]], lambda x, z: D(x, z), every=.8)
