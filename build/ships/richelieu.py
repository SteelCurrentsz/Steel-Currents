# Richelieu (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The battleship Richelieu as she came out of New York in 1943: eight 380 mm in two quadruple turrets, both before
her bridge, nine 152 mm in three triples aft, twelve 100 mm in six twins amidships, fourteen quadruple forties and forty Oerlikons.

Drawn for the game off the owner's three pictures of her (1 Jan 2027: from her port bow, her bridge close to, from her starboard quarter), a camera
solved for each, with her published sizes: richelieu_lines.py is her hull, richelieu_up.py what stands on it, richelieu_guns.py her own guns.
Her forties and Oerlikons are the American ones she was given at Brooklyn (mounts/). Metres: x to port, z ahead of her middle, y over her waterline."""
import algerie as al
from richelieu_up import *
from richelieu_lines import L, STATIONS, STERN, F0, T0, BRK, STEP
import richelieu_up as up, richelieu_guns as rg, usn_mounts as um
from hullform import FT
from parts import bilge_keel, rudder

CAM = .012
K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
al.L, al.MD, al.ME, al.K_, al.F0 = L, MD, ME, K_, F0
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT
ISL = [(16.3, STEP-.1), (16.05, STEP+.25), (9.2, 18.3), (6.9, 19.6), (.01, 19.7)]                  # the higher deck runs on before her step, round No.2's barbette
def inside_isl(x, z): return z > STEP and z < 19.7 and abs(x) < (lerp(16.05, 9.2, (z-STEP)/(18.3-STEP)) if z < 18.3 else 9)
def U(x, z):
    """Her weather deck's height anywhere on it, the piece of the higher one before her step and behind her break with it."""
    x = abs(x)
    if inside_isl(x, z): return SP+.02
    if z < BRK and z > ZC and x < 5.6: return SP+.02
    return MD(x, z)
ZC = -86.4                                                                         # how far aft the higher deck runs amidships


KINDS = {**rg.KINDS, 'bof40q': um.KINDS['bof40q'], 'oer20': um.KINDS['oer20']}
TT = [(51.9, 7.05, 'q380'), (19.7, 10.55, 'q380b')]; T2 = [(0, -51.5, U1+.52, 't152ft'), (8.5, -65.8, 8.98, 't152f'), (-8.5, -65.8, 8.98, 't152f')]
SEATS = [(k, f'Turret_{i+1}', 0, v, z, 0) for i, (z, v, k) in enumerate(TT)]+[(k, f'Six_{i+1}', x, v, z, pi) for i, (x, z, v, k) in enumerate(T2)]
QBOF = [(5.75, -98.2, 2.6), (5.1, -109.8, 2.2)]
CPEN = [(3.9, -72.4, 1.5), (3.95, -75.6, 1.5), (3.95, -78.8, 1.5), (3.95, -82.0, 1.6)]
BPEN = [(7.9, 71.9, .7), (6.4, 73.9, .7), (4.7, 76.0, .5)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(up.HUNDRED): SEATS.append(('s100b', f'Hundred_{s}{i+1}', sg*x, v+.02, z, sg*a))
    for i, (x, v, z, a) in enumerate(up.BOF): SEATS.append(('bof40q', f'Forty_{s}{i+1}', sg*x, (U(x, z)+(.12 if i == 0 else .1) if v is None else v)+.07, z, sg*a))
    for i, (x, z, a) in enumerate(QBOF): SEATS.append(('bof40q', f'Forty_{s}{i+6}', sg*x, MD(x, z)+.25, z, sg*a))
    for i, (x, z, a) in enumerate(BPEN): SEATS.append(('oer20', f'Light_{s}{i+1}', sg*x, MD(x, z)+.02, z, sg*a))
    for i, (x, z) in enumerate(up.SIDE20): SEATS.append(('oer20', f'Light_{s}{i+4}', sg*x, U(x, z)+.02, z, sg*1.5))
    for i, (x, z, a) in enumerate(CPEN): SEATS.append(('oer20', f'Light_{s}{i+11}', sg*x, SP+.1, z, sg*a))
    for i, (x, v, z, a) in enumerate(up.OER_UP): SEATS.append(('oer20', f'Light_{s}{i+15}', sg*x, v, z, sg*a))
    SEATS.append(('oer20', f'Light_{s}17', sg*1.5, 17.44, -42.9, sg*1.9))
    for i, zz in enumerate((-8.3, -10.3)): SEATS.append(('oer20', f'Roof_{s}{i+1}', sg*(4.9 if i else 5.6), TT[1][1]+rg.TUB+.01, TT[1][0]+zz, sg*1.5))
    SEATS.append(('oer20', f'Sixtop_{s}', sg*2.1, T2[0][2]+3.51, T2[0][1]+3.5, sg*2.2))
SHEET = {'main': ['q380', 'q380b'], 'names': ['I', 'II'], 'sec': ['t152ft', 't152f'], 'aa': [
    ('s100b', '100 mm/45 Mle 1930', 100, 4.0, 6000, 'dp', (-.175, 1.396), ['Her six twin 100 mm in their shields, three a side about her mack.'], 'dp'),
    ('bof40q', '40 mm Bofors', 40, .28, 3200, 'quad', (-.175, 1.571), ['Her fourteen quadruple 40 mm Bofors, fitted in New York in 1943.']),
    ('oer20', '20 mm Oerlikon', 20, .12, 1800, 'oer', (-.087, 1.484), ['And her forty single 20 mm Oerlikons.'])],
    'on': {f'Roof_{s}{i}': 'II' for s in 'PS' for i in (1, 2)}}
FIT = dict(seed=380, dense=1.1, bridges=('Bridge', 'Bridge_House', 'Bridge_Walks', 'Tower', 'Tower_Gallery', 'Tower_Platform', 'Mack', 'After_Control'))
LAMPS = []
VIEWS = {'bow': ((-90, 34, 190), (0, 8, 44), 32), 'quarter': ((84, 36, -190), (0, 6, -36), 32), 'port': ((310, 18, 0), (0, 12, 0), 46), 'stbd': ((-310, 18, 0), (0, 12, 0), 46), 'top': ((0, 320, 0), (0, 0, .01), 45), 'tower': ((34, 30, 46), (0, 21, -4), 46),
         'towerb': ((-36, 34, -40), (0, 22, -12), 46), 'mack': ((40, 30, -66), (0, 18, -34), 44), 'waist': ((44, 24, 10), (4, 12, -18), 44), 'fcsl': ((26, 22, 126), (0, 6, 84), 44), 'turrets': ((32, 22, 86), (0, 9, 44), 44), 'after': ((-30, 28, -104), (0, 9, -66), 44), 'stern': ((-30, 20, -150), (0, 5, -108), 40), 'under': ((-50, -16, -142), (0, -4, -96), 34)}


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'deck' if z > 68 or z < -120.6 else 'wood'); H.crease = 40; out.append(H)
    up.LAMPS.clear(); underwater(out); sides(out); step_(out); forecastle(out); breakwater(out); up.house_(out); up.bridge(out); up.tower(out); up.tower_top(out); up.foremast(out); up.mack(out); up.upper_deck(out); up.boats(out); up.gun_decks(out, U)
    spar_deck(out); quarterdeck(out); up.rigging(out, U); LAMPS[:] = up.LAMPS
    return out, stand(out, SEATS, KINDS, crease_by={'q380': 30, 'q380b': 30, 't152f': 30, 't152ft': 30, 's100b': 30})


# ---- below her waterline -----------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(7.9, -62.0, -6.3, 9.1, -87.8, -7.0, ((-85.9, 6.8, 9.3),), 9.0), q(3.4, -76.0, -6.5, 4.5, -102.7, -6.7, ((-100.8, 2.0, 5.4),), 9.0)])
    rudder(K, [(-9.3, -110.4), (-7.6, -109.9), (-5.4, -109.7), (-3.6, -109.9), (-2.6, -110.2)], [(-9.3, -117.3), (-7.6, -117.8), (-5.0, -118.15), (-3.4, -118.25), (-1.9, -118.2)], 1.1); K.lathe([(.6, -4.2), (.6, -1.2)], 0, 0, -112.6, 'y', 24, 'hull')
    bilge_keel(K, L, -40, 33, y=lambda z: -7.1+.6*((z+2)/36)**2, d=1.15)


# ---- her side --------------------------------------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); F.crease = 34; out.append(F); sh = L.sheer
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in [lerp(T0-2, T0+8.1, k/12) for k in range(13)]]], .07, 8, 'hull')
    for sg in (1, -1):
        for a, b, n in ((-123.2, BRK-.05, 50), (BRK+.05, STEP-.05, 70), (STEP+.05, 123.2, 90)): F.tube([(sg*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], .055, 6, 'grey')
        for v0, a, b in ((2.35, -116, 112), (4.6, -118, 116)): al.strake(F, sg, a, b, v0, .03, 110)
        al.strake(F, sg, BRK+.3, STEP-.2, 6.5, .03, 60)
        # the butts of her plates
        for i in range(44):
            z = -116+5.3*i
            if abs(z-STEP) > .6 and abs(z-BRK) > .6: t = sh(z)-.15; F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(.75, t, k/7) for k in range(8)]], .02, 4, 'grey')
        # her scuttles, in the rows the pictures show: close together along her forecastle and her quarter, two and three deep amidships
        for i in range(38): z = 9.5+2.9*i; i % 7 != 5 and al.scuttle(F, sg, z, sh(z)-1.5, .18)
        for i in range(24): z = 10.8+3.9*i; i % 5 != 3 and al.scuttle(F, sg, z, sh(z)-3.5, .18)
        for i in range(30): z = -81.4+2.9*i; i % 8 != 6 and al.scuttle(F, sg, z, 7.3, .18); i % 6 != 4 and al.scuttle(F, sg, z+1.3, 5.35, .18)
        for i in range(17): z = -80.2+5.1*i; i % 5 != 2 and al.scuttle(F, sg, z, 3.3, .17)
        for i in range(13): z = -86.0-2.55*i; al.scuttle(F, sg, z, sh(z)-1.75, .18); i % 2 == 0 and i < 11 and al.scuttle(F, sg, z-1.1, sh(z)-3.6, .17)
        # rungs, scuppers, the eyes her boats lie to
        for z in (96, 70.6, 40.4, 11.2, -12.4, -36.8, -60.4, -90.6, -112.0):
            v = 1.3
            while v < sh(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for z in (47.4, 1.4, -46.4, -94.6):
            F.tube([(sg*(L.half(z, v)+.07), v, z) for v in [lerp(sh(z)-.6, 2.6, k/5) for k in range(6)]], .035, 6, 'grey')
        # her booms triced up along her side, her gangways on the quarter and by the step
        for z0, z1 in ((36.0, 47.0), (-61.5, -73.0)):
            q_ = [(sg*(L.half(z, sh(z)-.75)+.24), sh(z)-.75, z) for z in [lerp(z0, z1, i/8) for i in range(9)]]; F.tube(q_, .14, 10, 'grey'); [F.cube(.46, .1, .14, q_[k][0]-sg*.14, q_[k][1]-.17, q_[k][2], 'grey') for k in (0, 4, 8)]
        for z0, z1 in ((8.0, 14.6), (-85.0, -94.4)):
            x = lambda z: sg*(ME(z)+.52); w = sh((z0+z1)/2)-.45; F.beam((x(z0)-sg*.4, w, z0), (x(z1)-sg*.4, w, z1), .05, .26, 'grey'); F.beam((x(z0)+sg*.4, w, z0), (x(z1)+sg*.4, w, z1), .05, .26, 'grey'); n = round(abs(z1-z0)/.3); [F.cube(.78, .04, .2, lerp(x(z0), x(z1), (i+.5)/n), w, lerp(z0, z1, (i+.5)/n), 'canvas') for i in range(n)]
            F.rail([(x(z0)+sg*.4, w+.1, z0), (x(z1)+sg*.4, w+.1, z1)], .85, 2, .55); [F.beam((sg*(ME(e)-.2), w-.18, e), (x(e)+sg*.44, w-.16, e), .09, .12, 'grey') for e in (lerp(z0, z1, .1), (z0+z1)/2, lerp(z0, z1, .9))]
            e = z0; F.tube([(sg*(ME(e)-.35), sh(e), e), (sg*(ME(e)-.3), sh(e)+2.1, e), (x(e)+sg*.3, sh(e)+2.3, e)], .06, 7, 'grey'); F.rod((x(e)+sg*.3, sh(e)+2.3, e), (x(e)+sg*.3, w, e), .02, 5, 'rail'); F.rod((sg*(ME(e)-.3), sh(e)+1.6, e), (sg*(ME(e)-.3), sh(e), e+(1.5 if z1 < z0 else -1.5)), .04, 6, 'grey')


def step_(out):
    """The higher deck where it runs on inside her side before the step, and abaft her break amidships; the walls of both."""
    A = P('Spar_Deck'); A.crease = 34; out.append(A); o = mirror(ISL); A.prism(o, lambda x, z: MD(min(abs(x), ME(z)-.02), z)-.3, SP+.01, 'grey', top=False, bottom=False); A.prism(o, SP+.01, SP+.02, 'wood', bottom=False); A.tube([(x, SP, z) for x, z in o if abs(x) > 1], .05, 6, 'grey')
    for s in (1, -1):
        a, b = ISL[1], ISL[2]; ports(A, a, b, 7.75, (.18, .36, .56, .8), .18, (s,)); doors(A, a, b, 6.55, (.68,), .7, 1.6, (s,)); lines_on(A, side([(15.9, STEP+.4), (9.15, 18.0)], s), SP+.02, every=1.6)
        x, z, w = wallspot(a, b, .3); d = Vector((math.sin(w), 0, math.cos(w))); A.stairs((s*(x+d.x*1.5), 6.42, z+d.z*1.5), (s*(x-d.x*.1), SP, z-d.z*.1), .75); hosereel(A, s*12.0, SP, 11.4, s*.9, .5, .8); cowl(A, s*13.4, SP, 8.8, s*.6, .32, 1.1); cowl(A, s*10.5, SP, 14.6, s*.6, .32, 1.1)
        up.rafts(A, s*9.2, SP+.02, 16.4, 1.7, 2.6, 4, s*.5); up.rafts(A, s*9.6, SP+.02, 7.4, 1.7, 2.6, 4, 0); up.rafts(A, s*10.4, SP+.02, 1.2, 1.7, 2.5, 4, s*.2)
        for i in range(5): t = .1+.2*i; x, z, w = wallspot(a, b, t); A.push(T(s*x, 0, z) @ RY(s*w)); A.cube(.1, 2.2, .03, 0, 7.55, .01, 'grey'); A.pop()
    # No.2's barbette, and the house before it with its floats
    for z, y1, r in ((19.7, 11.4, 7.6), (51.9, 7.9, 7.35)):
        q = (SP+.15 if y1 > 8 else 6.0); A.lathe([(r-.35, 5.8), (r-.35, q), (r, q+.12), (r, y1-.2), (r-.06, y1-.1), (6.1, y1-.08), (6.1, y1-.5)], 0, 0, z, 'y', 96, 'grey'); [A.cube(.1, y1-6.5, .03, 0, 0, 0, 'grey') if False else None]
        for i in range(24): a = 2*pi*i/24; A.push(T(0, 0, z) @ RY(a)); A.cube(.12, y1-q-.5, .03, 0, (y1+q)/2, r, 'grey'); A.pop()
        A.ring(r-.33, .04, 0, MD(0, z)+.05, z, 'y', 96, 5, 'grey')
    for a in (.5, 1.1, -.5, -1.1, 2.2, -2.2): A.push(T(0, 0, 19.7) @ RY(a)); A.door(0, 6.6 if abs(a) < 2 else SP+.15, 7.26 if abs(a) < 2 else 7.6, 'z+', .7, 1.45); A.pop()
    h = mirror([(4.0, 26.2), (7.2, 28.6), (7.3, 31.4), (6.3, 33.0), (3.0, 33.8)]); A.prism(h, 6.2, 8.3, 'grey', top=False, bottom=False); deck_plate(A, outset(h, .1, True), 8.32, .09)
    for s in (1, -1):
        doors(A, (7.5, 31.4), (7.4, 27.0), 6.6, (.5,), .7, 1.6, (s,)) if False else None; A.door(s*7.26, 6.6, 30.0, 'x+' if s > 0 else 'x-', .7, 1.6)
        up.rafts(A, s*1.6, 8.33, 30.6, 2.2, 2.1, 3); up.rafts(A, s*4.2, 8.33, 30.6, 2.2, 2.1, 3)
        for x in (1.1, 3.4, 5.7): A.push(T(s*x, 0, 34.0-(.1 if x < 3 else .2 if x < 4 else .7))); A.cyl(.28, 1.25, 0, 7.4, .32, 'y', 18, .06, 'brass' if x == 3.4 else 'grey'); A.pop()
        for x in (.9, 2.6): A.rod((s*x, 8.3, 33.7), (s*x, 6.45, 36.2), .12, 8, 'dark')
    # abaft her break: the higher deck's end amidships, its baskets of nets, ladders down to the quarterdeck; the pen of light guns along it
    o = mirror([(5.5, ZC), (5.6, BRK+.3)]); A.prism(o, 6.4, SP, 'grey', top=False, bottom=False); A.prism(o, SP, SP+.02, 'wood', bottom=False); A.tube([(x, SP+.02, z) for x, z in ((5.6, BRK), (5.5, ZC), (-5.5, ZC), (-5.6, BRK))], .05, 6, 'grey')
    for z, q in ((BRK-.03, -1), (STEP+.03, 1)):                                      # the plate across her at each step of her side
        n = 24; e = [lerp(-1, 1, i/n)*(L.half(z, 8.3)-.01) for i in range(n+1)]; A.add([(x, MD(x*.98, z)-.15, z) for x in e]+[(x, L.sheer(z-q*.1)+CAM*16*(1-(x/e[-1])**2), z) for x in e], [(i, i+1, n+2+i, n+1+i) if q > 0 else (i+1, i, n+1+i, n+2+i) for i in range(n)], 'grey')
    for s in (1, -1):
        up.nets(A, (s*.2, ZC-.45), (s*4.9, ZC-.45), SP-.1, .95, .75); up.nets(A, (s*7.4, BRK-.45), (s*10.6, BRK-.45), SP-.1, .95, .75); A.stairs((s*5.2, MD(5, -88.6), -88.3), (s*5.2, SP, ZC-.05), .75); A.door(s*8.6, 7.05, BRK, 'z-', .72, 1.5); A.door(s*2.4, 7.05, ZC, 'z-', .72, 1.5); A.port(s*10.4, 7.9, BRK, 'z-', .18)
        A.tube([(s*(8.6+.62*math.cos(a)), 8.3+.35*math.sin(a), BRK-.25) for a in [pi*k/8 for k in range(9)]], .04, 6, 'grey'); lines_on(A, side([(ME(BRK)-.15, BRK+.12), (5.75, BRK+.12)], s), SP, every=1.5); A.cyl(.2, .9, s*6.6, 7.9, BRK-.3, 'y', 14, .05, 'grey')
        pen = [(5.0, ZC+.3), (5.0, -71.2), (4.2, -70.1), (1.2, -70.1)]; screen(A, side(pen, s), SP, SP+1.0, 1.1, False, .2); [A.beam((s*5.05, SP+.1, z), (s*5.05, SP+.9, z+1.3), .07, .05, 'grey') for z in (-84.6, -81.0, -77.4, -73.8)]
        for z in (-74.0, -76.1, -78.2, -80.3): A.locker(s*.82, SP+.02, z, 2.05, .85, 1.55, s*pi/2, 'grey')


# ---- her forecastle -------------------------------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); F.crease = 34; out.append(F); al.one_anchor(F, 1, 113.4, 4.6, 1.15); al.one_anchor(F, -1, 113.4, 4.6, 1.15); al.one_anchor(F, -1, 118.2, 5.2, 1.1)
    for xc, zc, xh, zh in ((2.0, 91.0, 2.3, 112.4), (-2.0, 91.0, -2.3, 112.4), (0, 94.0, -.5, 116.6)):
        n = 30; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.3, t)); F.cable([(f(i/n)[0], MD(*f(i/n))+.13, f(i/n)[1]) for i in range(n+1)]+[(xc, MD(0, zc)+.6, zc+.75)], .088)
        F.lathe([(.62, 0), (.62, .18), (.44, .32), (.3, .32), (.3, .02), (0, .02)], xh, MD(xh, zh), zh+.1, 'y', 24, 'grey')
        for t in (.25, .5, .72): x, z = f(t); F.box(.55, .36, 1.2, x, MD(x, z)+.2, z, .05, 'dark'); F.beam((x, MD(x, z)+.34, z), (x, MD(x, z)+.72, z-.42), .09, .09, 'dark')
        v = MD(xc, zc); F.lathe([(1.25, -.03), (1.25, .1), (1.0, .16), (.8, .28), (.6, .42), (.52, .85), (.6, 1.12), (.86, 1.26), (.86, 1.42), (.68, 1.54), (0, 1.56)], xc, v, zc, 'y', 36, 'dark')
        for i in range(8): a = 2*pi*i/8; F.beam((xc+.56*math.cos(a), v+.38, zc+.56*math.sin(a)), (xc+.64*math.cos(a), v+1.08, zc+.64*math.sin(a)), .09, .09, 'dark')
        F.box(1.3, .5, 2.2, xc, v+.25, zc-2.2, .12, 'dark'); F.box(.7, .75, .8, xc+.1, v+.4, zc-2.1, .1, 'dark'); F.handwheel(.34, xc+.95, v+.85, zc-1.4, ax='y', mat='dark', knob=False); F.lathe([(.14, 0), (.1, .82), (0, .84)], xc+.95, v, zc-1.4, 'y', 12, 'dark')
    for s in (1, -1):
        for z, w in ((115.0, .9), (106.6, .85), (97.4, .8), (80.4, .9), (62.0, .9), (40.0, .92)): F.bitts(s*ME(z)*.8, MD(ME(z)*.8, z), z, 0, .24, .85)
        for z in (118.4, 110.4, 101.6, 90.0, 76.0, 66.4, 56.0, 44.6, 34.6, 24.0): chock(F, s*(ME(z)-.16), L.sheer(z), z, s*math.atan2(ME(z-.5)-ME(z+.5), 1)*-1, 1.15, .5)
        for z, w, r, h in ((104.0, 3.6, .36, .9), (98.6, 2.9, .42, .8), (86.4, 6.0, .36, .7), (68.0, 8.2, .44, .85), (61.0, 10.4, .4, .9), (48.0, 12.0, .42, .9), (38.6, 9.4, .46, .8), (37.4, 4.6, .5, .6)): mushroom(F, s*w, MD(w, z), z, r, h)
        F.box(1.3, .95, 1.0, s*6.2, MD(6, 88.4)+.48, 88.4, .05, 'grey'); hatch(F, s*4.6, MD(4.6, 84.6), 100.0-15.4, 1.1, 1.5); hosereel(F, s*5.4, MD(5.4, 102), 102.0, s*.3, .45, .7); hatch(F, s*9.6, MD(9.6, 42.6), 42.6, 1.2, 1.7); F.box(.5, .9, .8, s*3.9, MD(3.9, 110.6)+.45, 110.6, .04, 'canvas')
        F.box(1.7, 1.25, 1.4, s*6.8, MD(6.8, 39.2)+.63, 39.6, .06, 'grey') if s > 0 else None; F.box(1.1, .7, .9, s*9.0, MD(9, 38.0)+.35, 37.2, .05, 'grey')
        # a spare boom on its crutches by No.1, a paravane abaft it, the derrick's spar along her edge
        a, b = (s*8.9, 57.2), (s*9.6, 70.6); up_ = lambda q: (q[0], MD(q[0], q[1])+.55, q[1]); F.tube([up_(a), up_(b)], .17, 12, 'grey'); [F.box(.5, .5, .22, lerp(a[0], b[0], t), MD(9, lerp(a[1], b[1], t))+.26, lerp(a[1], b[1], t), .03, 'grey') for t in (.08, .5, .92)]
        us.paravane(F, s*9.6, MD(9.6, 40.6)+.55, 41.4, pi); z0, z1 = 50, 62; F.tube([(s*(ME(z)-.75), L.sheer(z)+.25, z) for z in [lerp(z0, z1, i/6) for i in range(7)]], .11, 9, 'grey')
        ready_box(F, s*4.4, MD(4.4, 42), 42.4, 1.3, .9, .6); F.lathe([(.3, 0), (.3, 1.1), (0, 1.14)], s*8.3, MD(8.3, 27), 26.9, 'y', 16, 'brass')
    K_.lines(F, fr(122.6), fr(87.0), 1.9); K_.lines(F, fr(69.0), fr(33.0), 1.9); K_.lines(F, fr(26.2), fr(7.2), 1.9)
    b = MD(0, 121.6); F.tube([(0, b, 122.2), (0, b+7.4, 123.4)], .055, 8, 'grey'); [F.rod((q*.9, MD(.9, 119.8), 119.8), (0, b+2.9, 122.6), .035, 6, 'grey') for q in (-1, 1)]; F.lathe([(.1, 0), (.1, .1), (0, .14)], 0, b+7.4, 123.4, 'y', 10, 'grey')
    F.lathe([(.34, -.3), (.42, -.24), (.42, .24), (.34, .3), (.24, .24), (.24, -.24), (.34, -.3)], 0, MD(0, 123)+.35, 123.35, 'x', 22, 'dark'); [F.box(.1, .8, .9, q*.38, MD(0, 123)+.3, 123.2, .03, 'grey') for q in (-1, 1)]


def breakwater(out):
    """The V across her before No.1: two walls, round knees along the back of each, the light guns behind it; the planking begins there."""
    B = P('Breakwater'); B.crease = 34; out.append(B); V_ = [(10.1, 69.4), (0, 85.6)]; f = lambda t: (10.1*(1-t), lerp(69.4, 85.6, t)); up_ = lambda x, z: MD(x, z)
    ys = [67.9+.55*i for i in range(33)]; w_ = lambda z: min(ME(z)-.14, 10.1*(85.5-z)/16.1) if z > 69.5 else ME(z)-.14
    for a, b in zip(ys, ys[1:]):
        b = min(b, 85.4); n = 10; V = [(w_(z)*(2*k/n-1), MD(w_(z)*(2*k/n-1), z)+.02, z) for z in (a, b) for k in range(n+1)]; B.add(V, [(k, n+1+k, n+2+k, k+1) for k in range(n)], 'wood')
    for s in (1, -1):
        q = [f(i/20) for i in range(21)]; e = side([(x, z) for x, z in q], s) if s > 0 else [(-x, z) for x, z in q[::-1]]; B.wall(e, lambda x, z: up_(x, z)-.05, lambda x, z: up_(x, z)+1.5, .07); B.tube([(x, up_(x, z)+1.5, z) for x, z in e], .07, 7, 'grey')
        d = math.atan2(10.1, 16.2); n = 25
        for i in range(n):
            x, z = f((i+.4)/n); B.push(T(s*(x-.0), up_(x, z), z) @ RY(s*(d+pi/2-pi/2))); B.pop(); N = Vector((-math.cos(d), 0, -math.sin(d))); a = Vector((x, 0, z)); th = .07; q = [(0, 0), (1.0, 0), (1.0, .2), (.86, .75), (.5, 1.2), (.1, 1.42), (0, 1.42)]; tng = Vector((-math.sin(d), 0, math.cos(d)))*th
            vs = [a+N*(u+.05)+Vector((0, up_(x, z)+v, 0))-tng for u, v in q]+[a+N*(u+.05)+Vector((0, up_(x, z)+v, 0))+tng for u, v in q]; vs = [(s*v.x, v.y, v.z) for v in vs]; m = len(q); B.add(vs, [tuple(range(m)), tuple(range(2*m-1, m-1, -1))]+[(j, m+j, m+(j+1) % m, (j+1) % m) for j in range(m)], 'grey')
        # the pen behind it: bulwarks along and across, lockers with their lids, the director's little tub
        p = [(9.0, 69.6), (6.0, 70.4), (3.4, 73.4)]; screen(B, side(p[::1], s), up_(6, 71), up_(6, 71)+1.15, 1.0, False, .2); p = [(2.6, 77.4), (3.4, 79.0)]
        x, z = 2.3, 80.0; light_wall(B, C(s*x, z, 1.35, 30), up_(x, z), 1.15, True); target_post(B, s*x, up_(x, z), z, s*.5) if s < 0 else None
        for x, z in ((6.9, 71.6), (5.4, 73.4), (3.9, 75.2)): B.locker(s*(x-.6), up_(x, z), z-.9, 1.2, .8, .6, s*(-d), 'grey')
    target_post(B, 2.3, up_(2.3, 80), 80.0, .5); mushroom(B, 0, up_(0, 83), 82.9, .4, .7)


# ---- her spar deck abaft her bridge; her quarterdeck -----------------------------------------------------------------------------------------------------------------
def spar_deck(out):
    S_ = P('Spar_Deck_Gear'); S_.crease = 34; out.append(S_)
    for s in (1, -1):
        S_.lathe([(3.1, SP-.25), (3.1, 8.72), (3.0, 8.82), (2.9, 8.99), (0, 8.99)], s*8.5, 0, -65.8, 'y', 64, 'grey'); S_.ring(3.11, .05, s*8.5, 8.84, -65.8, 'y', 64, 5, 'dark')
        for x, z, a in ((11.9, -26.0, 0), (13.9, -38.2, 0), (11.1, -46.9, .1), (9.0, -71.2, 0), (6.9, -72.6, 0), (7.6, -75.8, 0), (13.9, -24.3, 0)): up.rafts(S_, s*x, U(x, z)+.01, z, 1.5, 2.5, 3, a)
        for x, z, r, h in ((12.2, -3.0, .46, .5), (12.6, 9.9-10, .4, .5), (9.9, -56.6, .5, .5), (9.2, -58.6, .42, .5), (11.0, -60.6, .4, .8), (11.2, -76.8, .4, .8), (7.0, -80.4, .36, .9), (14.3, -26.8, .36, .8), (14.0, -35.9, .4, .9)): mushroom(S_, s*x, U(x, z), z, r, h)
        S_.box(2.2, 1.2, 1.4, s*11.5, SP+.6, -58.6, .06, 'grey'); S_.box(1.3, .6, .9, s*10.4, SP+.3, -2.2, .05, 'grey'); S_.box(1.4, .5, .8, s*9.0, SP+.25, -79.0, .05, 'grey')
        for z in (-23.2, -38.9, -59.8, -79.0): S_.bitts(s*(ME(z)-1.15), U(5, z), z, 0, .22, .8)
        for z in (-27.0, -36.4, -46.6-11, -70.0, -81.2): chock(S_, s*(ME(z)-.16), L.sheer(z), z, 0, 1.15, .5)
        S_.tube([(s*(ME(z)-.6), L.sheer(z)+.35, z) for z in (-62.0, -66.0, -70.0, -74.0)], .12, 9, 'grey'); [S_.box(.4, .36, .2, s*(ME(z)-.6), L.sheer(z)+.16, z, .03, 'grey') for z in (-63.0, -68.0, -73.0)]
        hatch(S_, s*11.9, SP, -28.6+.2, 1.0, 1.4) if False else None; cowl(S_, s*9.6, SP, -68.6-4.4, s*.4, .34, 1.1)
    K_.lines(S_, fr(-9.2), fr(-40.4), 1.9); K_.lines(S_, fr(-57.2), fr(-83.1), 1.9)
    for s in (1, -1): lines_on(S_, side([(ME(STEP-.3)-.2, STEP-.12), (16.2, STEP-.12)], s), SP, every=1.0) if False else None


def quarterdeck(out):
    Q = P('Quarterdeck'); Q.crease = 34; out.append(Q)
    for s in (1, -1):
        for i, (x, z, a) in enumerate(QBOF):
            v = MD(x, z); up.bof_tub(Q, s*x, v+.18, z, 2.72, 1.42, 0, ((.5, 1.5), (4.6, 5.6)) if s > 0 else ((4.8, 5.8), (.7, 1.7))); Q.lathe([(2.7, -.5), (2.7, .1)], s*x, v+.1, z, 'y', 48, 'grey')
            for a in (2.6, 3.4): ready_box(Q, s*x+3.0*math.sin(a)*s, v, z-3.0*math.cos(a), .9, .75, .45, s*a)
            x1, z1 = (2.5, z+2.1) if i == 0 else (2.2, z+2.7); v1 = MD(x1, z1); Q.lathe([(.78, 0), (.78, 1.5), (1.05, 1.9), (1.1, 1.98), (0, 1.98)], s*x1, v1-.02, z1, 'y', 30, 'grey'); light_wall(Q, [(s*x1+1.08*math.sin(a), z1-1.08*math.cos(a)) for a in [lerp(.5, 2*pi-.5, k/22) for k in range(23)]], v1+1.9, 1.0); light_wall(Q, [(s*x1+1.1*math.sin(a), z1-1.1*math.cos(a)) for a in [lerp(2.1, 4.2, k/10) for k in range(11)]], v1+2.85, .6); target_post(Q, s*x1, v1+1.97, z1, s*2.4); ladder_(Q, s*x1, v1+.1, v1+2.2, z1-.78, pi, .36)
        for x, z, a in (((1.3, -89.4, 1.57), (3.9, -93.0, 1.57)) if s > 0 else ((1.5, -89.2, 1.57), (1.2, -92.4, 1.57), (4.0, -91.9, 1.57))): up.rafts(Q, s*x, MD(x, z)+.01, z, 1.5, 2.3, 3, a)
        for x, z, r, h in ((4.6, -95.6, .4, .5), (1.5, -96.6, .42, .45), (.9, -101.6, .5, .4), (2.3, -108.0, .36, .6), (3.4, -114.9, .36, .6), (7.4, -89.8, .36, .8)): mushroom(Q, s*x, MD(x, z), z, r, h)
        for z in (-102.9, -115.0): Q.bitts(s*(ME(z)-1.5), MD(5, z), z, s*.12, .26, .95)
        for z, n in ((-105.0, 3), (-117.0, 3)):
            for k in range(n): zz = z-.62*k; x = ME(zz)-.45; Q.lathe([(.2, 0), (.15, .1), (.15, .5), (.24, .54), (.24, .66), (0, .7)], s*x, MD(x, zz), zz, 'y', 14, 'grey')
            x = ME(z-.6)-.45; Q.box(.55, .08, 2.1, s*x, MD(x, z-.6)+.03, z-.62, .02, 'grey', RY(-s*math.atan2(ME(z)-ME(z-1.2), 1.2)) if False else None)
        for z in (-89.0, -99.0, -112.4, -119.9): chock(Q, s*(ME(z)-.2), L.sheer(z), z, s*math.atan2(ME(z+.5)-ME(z-.5), 1), 1.1, .5)
        # the smoke makers' bottles in their cradles at the corners of her stern
        for k in range(3):
            for j in range(2): c = Vector((s*(2.3+.2*j), MD(0, -122)+.42+.5*j, -121.5-.56*k+.28*j)); Q.lathe([(0, -1.05), (.2, -1.02), (.26, -.9), (.26, .8), (.18, .95), (.08, 1.0), (.08, 1.12), (0, 1.14)], *c, 'x' if s > 0 else '-x', 18, 'grey')
        for x in (1.6, 3.0): Q.beam((s*x, MD(0, -122)+.1, -120.9), (s*x, MD(0, -122)+.1, -123.0), .1, .14, 'grey'); [Q.beam((s*x, MD(0, -122), z), (s*x, MD(0, -122)+1.3, z), .08, .08, 'grey') for z in (-121.0, -122.95)]
        ready_box(Q, s*3.0, MD(3, -112), -111.4-1.6, .9, .6, .5); hatch(Q, s*3.0, MD(3, -96), -99.4, 1.0, 1.3)
    zc = -112.7; v = MD(1, zc); Q.lathe([(1.0, -.03), (1.0, .1), (.8, .16), (.62, .28), (.48, .42), (.42, .8), (.5, 1.02), (.7, 1.14), (.7, 1.3), (.55, 1.4), (0, 1.42)], -1.0, v, zc, 'y', 34, 'dark'); Q.box(1.0, .45, 3.0, -.95, v+.2, zc-1.9, .1, 'dark'); Q.cable([(-.9, v+.55, zc-.6), (-.85, v+.14, zc-3.4)]+[(lerp(-.85, -.1, i/12), MD(0, lerp(zc-3.5, -121.4, i/12))+.13, lerp(zc-3.5, -121.4, i/12)) for i in range(1, 13)], .085)
    Q.lathe([(.5, 0), (.5, .16), (.36, .3), (.24, .3), (.24, .02), (0, .02)], -.1, MD(0, -121.5), -121.7, 'y', 22, 'dark'); z = -117.4; Q.box(.6, .36, 1.3, -.4, MD(0, z)+.2, z, .05, 'dark'); hatch(Q, 0, MD(0, -105.4), -105.4, 1.3, 1.7)
    K_.lines(Q, fr(-95.0), fr(-122.2), 1.9); b = MD(0, -122.8); Q.tube([(0, b, -122.9), (0, b+7.6, -126.4)], .05, 8, 'grey'); [Q.rod((e*.8, b, -121.8), (0, b+2.9, -124.2), .03, 6, 'grey') for e in (-1, 1)]; Q.lathe([(.1, 0), (.1, .1), (0, .14)], 0, b+7.6, -126.4, 'y', 10, 'grey')
    q = [(ME(z)-.18, z) for z in (-121.6, -122.6, -123.2)]; lines_on(Q, [(x, z) for x, z in q[::-1]]+[], lambda x, z: MD(x, z), every=.9); lines_on(Q, [(-x, z) for x, z in q], lambda x, z: MD(x, z), every=.9)
    # the spare anchor at her sternpost
    al.one_anchor(Q, 1, -119.6, 4.0, .8)
