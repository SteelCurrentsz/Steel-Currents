# Dunkerque (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The fast battleship Dunkerque in 1939: eight 330 mm in two quadruple turrets before her bridge, sixteen 130 mm
in three quadruples aft and two twins amidships, six twin 37 mm and six quadruple 13.2 mm, her hangar and catapult on the quarterdeck.

Drawn for the game off the owner's three pictures of her (1 Jan 2027: from her port bow, her bridge close to, from her starboard quarter), a camera
solved for each, with her published sizes: dunkerque_lines.py is her hull, dunkerque_up.py what stands on it, dunkerque_guns.py her own guns.
Her light guns are the French ones of marine.py. Metres: x to port, z ahead of her middle, y over her waterline."""
import algerie as al
from dunkerque_up import *
from dunkerque_lines import L, STATIONS, STERN, F0, T0, BRK, STEP
import dunkerque_up as up, dunkerque_guns as dg, marine as mn
from hullform import FT
from parts import bilge_keel, rudder

CAM = .026
K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
al.L, al.MD, al.ME, al.K_, al.F0 = L, MD, ME, K_, F0
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT
Z1, Z2 = 51.9, 23.9; R2 = 6.05                                                        # her two turrets; the breadth of No.2's barbette
ISL = [(14.6, STEP-.1), (14.35, STEP+.3), (7.6, 19.6), (6.9, 21.0), (.01, 21.2)]      # the higher deck runs on before her step to No.2's barbette
def inside_isl(x, z): return STEP < z < 21 and abs(x) < lerp(14.35, 7.6, (z-STEP)/(19.6-STEP))
SPD = lambda x, z: 9.33-.0009*x*x
def U(x, z): return SPD(x, z) if inside_isl(abs(x), z) else MD(x, z)


KINDS = {**dg.KINDS, 'aa37f': mn.KINDS['aa37f'], 'aa13q': mn.KINDS['aa13q']}
Y1, Y2 = MD(0, Z1)+.42, 10.75; YT, YQ = MD(11.7, TWIN[1])+.02, MD(8.5, BEAM4[1])+.32
SEATS = [('q330', 'Turret_1', 0, Y1, Z1, 0), ('q330', 'Turret_2', 0, Y2, Z2, 0), ('q130', 'Quad_1', 0, 11.75, MID4, pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    SEATS += [('q130', f'Quad_{s}', sg*BEAM4[0], YQ, BEAM4[1], pi), ('t130d', f'Twin_{s}', sg*TWIN[0], YT, TWIN[1], 0)]
    for i, (x, z, a) in enumerate(((12.1, -24.65, 1.2), (10.9, -34.9, 1.9), (11.0, 15.2, .9))): SEATS.append(('aa37f', f'Light_{s}{i+1}', sg*x, MD(x, z)+.02, z, sg*a))
    for i, (x, v, z, a) in enumerate(((6.95, 15.39, 2.45, 1.3), (BULGE[0], AR+.05, BULGE[1], 1.5), (INNER[0], AR+.05, INNER[1], 1.7))): SEATS.append(('aa13q', f'Small_{s}{i+1}', sg*x, v, z, sg*a))
SHEET = {'main': ['q330'], 'names': ['I', 'II'], 'sec': ['q130', 't130d'], 'secreach': {'t130d': 5.75}, 'aa': [
    ('aa37f', '37 mm Mle 1933', 37, .6, 3500, 'aa37', (-.175, 1.4), ['Her six twin 37 mm: a pair before her step, two pairs along her deck abreast the long house.']),
    ('aa13q', '13.2 mm Hotchkiss quad', 13, .1, 2000, 'aa20q', (-.175, 1.5), ['And six quadruple 13.2 mm Hotchkiss: her bridge stages, the after house.'])]}
FIT = dict(seed=330, dense=1.1, bridges=('Bridge', 'Bridge_House', 'Tower', 'Tower_Gallery', 'Tower_Platform', 'Tower_Head', 'Lamp_House', 'After_Control', 'After_House'))
LAMPS = []
VIEWS = {'bow': ((-80, 32, 170), (0, 8, 40), 32), 'quarter': ((74, 34, -170), (0, 6, -32), 32), 'port': ((270, 18, 0), (0, 12, 0), 46), 'stbd': ((-270, 18, 0), (0, 12, 0), 46), 'top': ((0, 290, 0), (0, 0, .01), 45), 'tower': ((34, 30, 40), (0, 21, 2), 46),
         'towerb': ((-34, 32, -34), (0, 22, -8), 46), 'funnel': ((38, 30, -56), (0, 16, -30), 44), 'waist': ((40, 24, 14), (4, 12, -14), 44), 'fcsl': ((24, 20, 112), (0, 6, 76), 44), 'turrets': ((30, 20, 80), (0, 9, 42), 44), 'after': ((-30, 26, -92), (0, 9, -58), 44), 'stern': ((-28, 18, -132), (0, 5, -94), 40), 'under': ((-46, -14, -124), (0, -4, -82), 34)}


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'slate' if z > 63.4 or z < -103.6 else 'wood'); H.crease = 40; out.append(H)
    up.LAMPS.clear(); underwater(out); sides(out); step_(out); forecastle(out); breakwater(out); up.house(out, U); up.bridge(out); up.tower(out); up.funnel(out); up.after(out, U); up.hangar(out, MD); up.catapult(out, MD); up.boats(out, U)
    spar_deck(out); quarterdeck(out); up.rigging(out, U); LAMPS[:] = up.LAMPS
    return out, stand(out, SEATS, KINDS, crease_by={'q330': 26, 'q130': 26, 't130d': 26})


# ---- below her waterline -----------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(7.1, -50.0, -5.9, 7.87, -73.1, -6.25, ((-71.4, 5.6, 8.3),), 9.0), q(3.1, -64.0, -6.2, 4.1, -86.3, -6.5, ((-84.5, 1.6, 5.0),), 9.0)])
    rudder(K, [(-8.5, -92.9), (-7.0, -92.5), (-5.2, -92.4), (-3.9, -92.6), (-2.9, -92.9)], [(-8.5, -100.4), (-7.0, -101.0), (-4.8, -101.2), (-3.0, -101.25), (-1.7, -101.2)], 1.0); K.lathe([(.55, -4.4), (.55, -1.6)], 0, 0, -95.2, 'y', 24, 'hull')
    bilge_keel(K, L, -36, 30, y=lambda z: -6.5+.6*((z+2)/33)**2, d=1.1)


# ---- her side --------------------------------------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); F.crease = 34; out.append(F); sh = L.sheer
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in [lerp(T0-2, T0+8.8, k/12) for k in range(13)]]], .07, 8, 'hull')
    for sg in (1, -1):
        for a, b, n in ((-106.9, BRK-.05, 44), (BRK+.05, STEP-.05, 64), (STEP+.05, 106.9, 80)): F.tube([(sg*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], .055, 6, 'grey')
        for v0, a, b in ((2.15, -101, 99), (4.3, -103, 101)): al.strake(F, sg, a, b, v0, .03, 110)
        al.strake(F, sg, BRK+.3, STEP-.2, 6.45, .03, 60)
        for i in range(41):
            z = -101+5.05*i
            if abs(z-STEP) > .6 and abs(z-BRK) > .6: t = sh(z)-.15; F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(.75, t, k/7) for k in range(8)]], .02, 4, 'grey')
        # her scuttles: a row under the deck all along her, a second and a third below, the pairs close together aft
        for i in range(34): z = 10.4+2.7*i; i % 7 != 5 and al.scuttle(F, sg, z, sh(z)-1.35, .18)
        for i in range(22): z = 11.0+3.9*i; i % 5 != 3 and al.scuttle(F, sg, z, sh(z)-3.5, .18)
        for i in range(28): z = -67.2+2.75*i; i % 8 != 6 and al.scuttle(F, sg, z, 7.35, .18); i % 5 != 4 and al.scuttle(F, sg, z+1.3, 5.3, .18)
        for i in range(15): z = -66.0+5.0*i; i % 5 != 2 and al.scuttle(F, sg, z, 3.2, .17)
        for i in range(13): z = -70.6-2.55*i; al.scuttle(F, sg, z, sh(z)-1.45, .18); i % 2 == 0 and i < 11 and al.scuttle(F, sg, z-1.1, sh(z)-3.3, .17)
        for z in (86, 62.6, 36.4, 11.2, -11.4, -32.8, -54.4, -76.6, -97.0):
            v = 1.3
            while v < sh(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for z in (42.4, 1.4, -40.4, -82.6): F.tube([(sg*(L.half(z, v)+.07), v, z) for v in [lerp(sh(z)-.6, 2.4, k/5) for k in range(6)]], .035, 6, 'grey')
        # the boom triced along her side, the folded gangways hung by the break, the round heads of the ash shoots on her rail
        q_ = [(sg*(L.half(z, sh(z)-.75)+.24), sh(z)-.75, z) for z in [lerp(-49.0, -62.0, i/8) for i in range(9)]]; None
        for z0, z1 in ((-69.8, -78.6),):
            x = lambda z, e=0: sg*(ME(z)-.22+e); n = round(abs(z1-z0)/.36)
            for v in (.12, .95): F.beam((x(z0), sh(z0)+v, z0), (x(z1), sh(z1)+v, z1), .09, .12, 'wood')
            [F.beam((x(z), sh(z)+.1, z), (x(z), sh(z)+.95, z), .05, .05, 'wood') for z in [lerp(z0, z1, i/n) for i in range(n+1)]]; [F.beam((x(lerp(z0, z1, i/6)), sh(z0)+.12, lerp(z0, z1, i/6)), (x(lerp(z0, z1, (i+1)/6)), sh(z0)+.9, lerp(z0, z1, (i+1)/6)), .04, .05, 'wood') for i in range(6)]; F.cube(.08, .8, (z0-z1)*.45, x(z0-(z0-z1)*.25), sh(z0)+.53, z0-(z0-z1)*.25, 'wood'); F.cube(.3, .8, .9, x((z0+z1)/2), sh(z0)+.5, (z0+z1)/2, 'wood')
        for z in (-16.7, 27.5): x = ME(z); F.lathe([(.0, -.5), (.3, -.46), (.46, -.25), (.46, .25), (.3, .46), (0, .5)], sg*(x+.1), sh(z)+.25, z, 'z', 20, 'grey'); F.cube(.34, 2.6, .5, 0, 0, 0, 'grey') if False else None
        # light davits folded on her quarterdeck's rail
        for z in (-81.4, -88.0, -71.4): x = ME(z)-.45; b = MD(x, z); [F.rod((sg*x, b, z+k), (sg*(x+.1), b+1.9, z), .05, 7, 'grey') for k in (-.6, .6)]; F.rod((sg*(x+.1), b+1.9, z), (sg*(x+.6), b+1.1, z), .045, 7, 'grey'); fn.block(F, sg*(x+.6), b+.95, z, .12)


def step_(out):
    """The higher deck where it runs on inside her side before the step; the walls across her at each step of her side; her barbettes."""
    A = P('Spar_Deck'); A.crease = 34; out.append(A); o = mirror(ISL); A.prism(o, lambda x, z: MD(min(abs(x), ME(z)-.02), z)-.3, lambda x, z: SPD(x, z)-.01, 'grey', top=False, bottom=False)
    zs = [STEP-.1]+[lerp(STEP+.3, 19.6, i/8) for i in range(9)]+[21.05]; hw = lambda z: lerp(7.6, 6.9, (z-19.6)/1.4) if z > 19.6 else lerp(14.35, 7.6, (z-STEP-.3)/(19.6-STEP-.3)) if z > STEP+.3 else 14.6
    for a, b in zip(zs, zs[1:]): n = 10; V = [(hw(z)*(2*k/n-1), SPD(hw(z)*(2*k/n-1), z), z) for z in (a, b) for k in range(n+1)]; A.add(V, [(k, n+1+k, n+2+k, k+1) for k in range(n)], 'wood')
    for s in (1, -1):
        a, b = ISL[1], ISL[2]; A.tube([(s*hw(z), SPD(hw(z), z)+.0, z) for z in zs[1:]], .06, 6, 'grey'); ports(A, a, b, 8.35, (.12, .26, .4, .54), .18, (s,)); doors(A, a, b, 7.0, (.72, .86), .78, 1.7, (s,)); lines_on(A, side([(14.3, STEP+.4), (7.7, 19.2)], s), SPD(11, 14), every=1.6)
        x, z, w = wallspot(a, b, .32); d = Vector((math.sin(w), 0, math.cos(w))); A.stairs((s*(x+d.x*1.5), 6.75, z+d.z*1.5), (s*(x-d.x*.1), 9.25, z-d.z*.1), .75)
        for i in range(5): t = .08+.2*i; x, z, w = wallspot(a, b, t); A.push(T(s*x, 0, z) @ RY(s*w)); A.cube(.1, 2.2, .03, 0, 8.0, .01, 'grey'); A.pop()
        A.locker(s*6.6, 9.3, 17.4, 1.5, .7, .7, s*.9, 'grey'); A.locker(s*6.9, 9.3, 26.0-9.6, .8, .6, .6, 0, 'grey') if False else None
    for z, y0, y1, r in ((Z2, 6.5, 10.25, R2), (Z1, 6.2, Y1-.45, 5.55)):
        A.lathe([(r+.12, y0), (r+.12, y0+.2), (r, y0+.3), (r, y1-.16), (r-.1, y1), (4.9, y1)], 0, 0, z, 'y', 96, 'grey')
        if y1 > 9: [A.ring(r+.01, .03, 0, v, z, 'y', 96, 4, 'grey') for v in (8.3, 9.7)]; A.ring(r+.1, .07, 0, 9.28, z, 'y', 96, 6, 'grey'); [(A.push(T(0, 0, z) @ RY(2*pi*i/18)), A.cube(.1, y1-y0-.5, .03, 0, (y0+y1)/2+.1, r, 'grey'), A.pop()) for i in range(18)]
    q = [(6.9*math.sin(a), Z2+6.9*math.cos(a)) for a in [lerp(2.3, -2.3, i/24) for i in range(25)]]; A.prism(q, 9.16, 9.28, 'grey'); lines_on(A, [(x*.985, Z2+(z-Z2)*.985) for x, z in q], 9.28, every=1.5)                                    # the walk round her barbette at the higher deck's height
    for a in (.35, .95, 1.5, -.35, -.95, -1.5): A.push(T(0, 0, Z2) @ RY(a)); A.loft([[(k, 9.16, 6.0), (k, 9.16, 6.85), (k, 9.02, 6.85), (k, 8.3, 6.0)] for k in (-.04, .04)], 'grey', caps=True); A.door(0, 6.95, R2, 'z+', .7, 1.5) if abs(a) in (.95,) else None; A.pop()
    for z, q in ((BRK-.03, -1), (STEP+.03, 1)):                                      # the plate across her at each step of her side
        n = 24; top = lambda x: (L.sheer(z-q*.1)+CAM*ME(z-q*.1)*(1-(x/ME(z-q*.1))**2)); e = [lerp(-1, 1, i/n)*(L.half(z, 8.2)-.01) for i in range(n+1)]
        A.add([(x, MD(x*.98, z)-.15, z) for x in e]+[(x, top(x), z) for x in e], [(i, i+1, n+2+i, n+1+i) if q > 0 else (i+1, i, n+1+i, n+2+i) for i in range(n)], 'grey')
    for s in (1, -1):
        v = MD(6.6, BRK-1.5); A.stairs((s*5.6, v, BRK-1.9), (s*5.6, 8.85, BRK+.05), .75); A.stairs((s*8.6, MD(8.4, BRK-1.5), BRK-1.9), (s*8.6, 8.7, BRK+.05), .75); A.door(s*7.1, 6.85, BRK, 'z-', .7, 1.45); A.port(s*9.2, 7.9, BRK, 'z-', .17); lines_on(A, side([(ME(BRK)-.12, BRK+.12), (9.1, BRK+.12)], s), 8.6, every=.9); lines_on(A, side([(8.1, BRK+.12), (6.1, BRK+.12)], s), 8.75, every=1.0)
        A.tube([(s*x, y, BRK-.1) for x, y in ((9.6, 8.2), (8.9, 7.9), (7.4, 7.9), (6.3, 8.4), (4.2, 8.5))], .05, 6, 'grey')


# ---- her forecastle -------------------------------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); F.crease = 34; out.append(F); al.one_anchor(F, 1, 98.6, 4.7, 1.1); al.one_anchor(F, -1, 98.6, 4.7, 1.1); al.one_anchor(F, -1, 103.2, 5.4, 1.0)
    for xc, zc, xh, zh in ((2.15, 82.0, 2.0, 98.4), (-2.15, 82.0, -2.0, 98.4), (0, 84.6, -.45, 102.0)):
        n = 30; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.2, t)); F.cable([(f(i/n)[0], MD(*f(i/n))+.13, f(i/n)[1]) for i in range(n+1)]+[(xc, MD(0, zc)+.55, zc+.7)], .085)
        F.lathe([(.58, 0), (.58, .18), (.42, .32), (.28, .32), (.28, .02), (0, .02)], xh, MD(xh, zh), zh+.1, 'y', 24, 'grey')
        for t in (.3, .6): x, z = f(t); F.box(.5, .34, 1.1, x, MD(x, z)+.19, z, .05, 'grey'); F.beam((x, MD(x, z)+.32, z), (x, MD(x, z)+.68, z-.4), .09, .09, 'grey')
        v = MD(xc, zc); F.box(2.0, .16, 6.2, xc, v+.06, zc-1.3, .04, 'grey'); F.lathe([(1.15, .1), (1.15, .2), (.95, .26), (.75, .36), (.56, .5), (.48, .9), (.56, 1.12), (.8, 1.24), (.8, 1.4), (.62, 1.5), (0, 1.52)], xc, v, zc, 'y', 36, 'grey')
        for i in range(8): a = 2*pi*i/8; F.beam((xc+.52*math.cos(a), v+.45, zc+.52*math.sin(a)), (xc+.6*math.cos(a), v+1.08, zc+.6*math.sin(a)), .09, .09, 'grey')
        F.box(1.3, .6, 1.5, xc, v+.42, zc-1.9, .14, 'grey'); F.lathe([(0, -.55), (.42, -.5), (.42, .5), (0, .55)], xc, v+.75, zc-2.2, 'x', 22, 'grey'); F.box(1.0, .5, 1.1, xc, v+.38, zc-3.5, .12, 'grey'); [F.lathe([(.2, 0), (.2, .5), (.3, .56), (.3, .72), (0, .76)], xc+q*.6, v+.1, zc-3.9, 'y', 14, 'grey') for q in (-1, 1)]; F.lathe([(.1, 0), (.08, .9), (0, .92)], xc+.35, v, zc-4.9, 'y', 12, 'brass'); F.handwheel(.3, xc+.35, v+.95, zc-4.9, ax='y', mat='brass', knob=False)
    for s in (1, -1):
        for z, w in ((100.0, .84), (92.0, .82), (78.0, .88), (69.6, .88), (36.0, .9)): F.bitts(s*ME(z)*w, MD(ME(z)*w, z), z, 0, .24, .85)
        for z in (103.0, 96.0, 86.4, 74.0, 58.0, 46.0, 30.6, 21.0): chock(F, s*(ME(z)-.16), L.sheer(z), z, s*math.atan2(ME(z-.5)-ME(z+.5), 1)*-1, 1.1, .5)
        for z, w, r, h in ((92.6, 2.9, .36, .8), (75.0, 5.0, .36, .6), (62.0, 7.6, .34, .5), (62.6, 2.2, .34, .5), (40.8, 1.2, .4, .4), (33.4, 9.4, .36, .7)): mushroom(F, s*w, MD(w, z), z, r, h)
        for x, z, a, b, h in ((4.2, 39.6, 2.4, 3.0, 1.7), (6.6, 42.6, 1.3, 1.5, .9), (9.1, 29.4, 1.5, 3.2, 1.5), (9.3, 25.6, 1.2, 1.5, .8)): v = MD(x, z); F.box(a, h, b, s*x, v+h/2-.02, z, .05, 'grey'); F.cube(a+.08, .07, b+.08, s*x, v+h, z, 'grey'); F.door(s*(x+a/2), v+.1, z+.3, 'x+' if s > 0 else 'x-', .6, h-.3) if h > 1.4 else None
        # the two houses against No.2's barbette with their fronts raked, windows along their sides
        q = [(1.3, 29.0), (4.4, 28.4), (4.4, 32.6), (1.3, 32.9)]; o = side(q if True else q, s); o = o if s > 0 else o; A_ = [(s*x, z) for x, z in ((4.5, 27.6), (4.5, 33.0), (1.3, 33.0), (1.3, 29.2))]; A_ = A_[::-1] if s > 0 else A_; F.loft([[(x, 6.5, z) for x, z in A_], [(x, 8.95, z-(.7 if z > 32 else 0)) for x, z in A_]], 'grey', caps=True) if s < 0 else F.loft([[(x, 6.5, z) for x, z in A_], [(x, 8.95, z-(.7 if z > 32 else 0)) for x, z in A_]], 'grey', caps=True)
        F.cube(3.3, .08, 5.0, s*2.9, 8.97, 29.8, 'grey'); [F.cube(.03, .55, .62, s*4.51, 8.2, 29.0+.95*k, 'black') for k in range(3)]; [F.tube([(s*4.52, 7.9, zz-.34), (s*4.52, 7.9, zz+.34), (s*4.52, 8.5, zz+.34), (s*4.52, 8.5, zz-.34)], .03, 4, 'grey', closed=True) for zz in (29.0, 29.95, 30.9)]; lines_on(F, side([(4.45, 27.6), (4.45, 32.2), (1.35, 32.2)][::-1], s), 9.0, every=1.1)
        hatch(F, s*5.8, MD(5.8, 66.0), 66.0, 1.2, 1.0); F.box(.6, .6, .6, s*3.4, MD(3.4, 66.5)+.3, 64.2-1.5, .05, 'grey')
        # spare spars laid along her edge
        for k in range(2): a, b = (s*(ME(44)-1.6-.4*k), 44.0), (s*(ME(33)-1.9-.4*k), 32.6); F.tube([(a[0], MD(a[0], a[1])+.3, a[1]), (b[0], MD(b[0], b[1])+.3, b[1])], .13, 10, 'grey')
        us.paravane(F, s*8.6, MD(8.6, 37.0)+.5, 37.0, pi)
    K_.lines(F, fr(106.9), fr(78.2), 1.9); K_.lines(F, fr(77.0), fr(27.6), 1.9); K_.lines(F, fr(25.0), fr(9.1), 1.9)
    b = MD(0, 106.0); F.tube([(0, b, 106.3), (0, b+6.6, 107.3)], .055, 8, 'grey'); [F.rod((q*.9, MD(.9, 104), 104.2), (0, b+2.7, 106.7), .035, 6, 'grey') for q in (-1, 1)]; F.lathe([(.1, 0), (.1, .1), (0, .14)], 0, b+6.6, 107.3, 'y', 10, 'grey')
    F.lathe([(.34, -.3), (.42, -.24), (.42, .24), (.34, .3), (.24, .24), (.24, -.24), (.34, -.3)], 0, MD(0, 107)+.3, 107.3, 'x', 22, 'dark'); [F.box(.1, .8, .9, q*.38, MD(0, 107)+.25, 107.1, .03, 'grey') for q in (-1, 1)]


def breakwater(out):
    """The V across her before No.1: two raked walls, a close row of knees along the back of each; the planking begins at it."""
    B = P('Breakwater'); B.crease = 34; out.append(B); XB, ZB, ZP = ME(63.4)-.3, 63.4, 77.4; f = lambda t: (XB*(1-t), lerp(ZB, ZP, t))
    w_ = lambda z: min(ME(z)-.14, XB*(ZP-.1-z)/(ZP-ZB)) if z > ZB else ME(z)-.14; ys = [ZB-.1+.55*i for i in range(25)]
    for a, b in zip(ys, ys[1:]):
        b = min(b, ZP-.2)
        if b > a: n = 10; V = [(w_(z)*(2*k/n-1), MD(w_(z)*(2*k/n-1), z)+.02, z) for z in (a, b) for k in range(n+1)]; B.add(V, [(k, n+1+k, n+2+k, k+1) for k in range(n)], 'wood')
    for s in (1, -1):
        d = math.atan2(XB, ZP-ZB); N = Vector((math.cos(d), 0, math.sin(d))); q = [f(i/20) for i in range(21)]; h = lambda t: lerp(.9, 1.45, t); R = lambda t, k: (s*(f(t)[0]+N.x*k), f(t)[1]+N.z*k)
        foot = [(s*x, MD(x, z)-.05, z) for x, z in q]; top = [(s*(x+N.x*.35), MD(x, z)+h(i/20), z+N.z*.35) for i, (x, z) in enumerate(q)]; V = foot+top; m = 21; B.add(V, [((i, i+1, m+i+1, m+i) if s < 0 else (i+1, i, m+i, m+i+1)) for i in range(20)], 'grey'); B.add([(x-s*N.x*.06, y, z-N.z*.06) for x, y, z in V], [((i+1, i, m+i, m+i+1) if s < 0 else (i, i+1, m+i+1, m+i)) for i in range(20)], 'grey'); B.tube(top, .07, 7, 'grey')
        for i in range(25):
            t = (i+.5)/25; x, z = f(t); v = MD(x, z); tng = Vector((-math.sin(d), 0, math.cos(d)))*.05; a = Vector((x, v, z)); q_ = [(0, -.04), (-.95, -.04), (-.95, .12), (-.5, .5*h(t)), (0, h(t)-.12), (.3, h(t)-.06)]; vs = [a+N*u+Vector((0, e, 0))+k*tng for k in (-1, 1) for u, e in q_]; vs = [(s*p.x, p.y, p.z) for p in vs]; m = 6; B.add(vs, [tuple(range(m)), tuple(range(2*m-1, m-1, -1))]+[(j, m+j, m+(j+1) % m, (j+1) % m) for j in range(m)], 'grey')
    hosereel(B, 2.2, MD(2, 73.4), 73.0, .4, .5, .9); hosereel(B, -2.2, MD(2, 73.4), 73.0, -.4, .5, .9)


# ---- the deck by her houses; her quarterdeck -----------------------------------------------------------------------------------------------------------
def spar_deck(out):
    S_ = P('Spar_Deck_Gear'); S_.crease = 34; out.append(S_)
    for s in (1, -1):
        x, z = BEAM4; v = MD(x, z); S_.lathe([(3.72, 8.3), (3.72, v+.12), (3.6, v+.2), (0, v+.2)], s*x, 0, z, 'y', 64, 'grey'); S_.ring(3.73, .04, s*x, v+.1, z, 'y', 64, 5, 'dark'); x, z = TWIN; S_.lathe([(2.12, 8.7), (2.12, MD(x, z)+.1), (2.0, MD(x, z)+.14)], s*x, 0, z, 'y', 52, 'grey')
        for z in (-17.6, -43.0, -56.6, 4.6): S_.bitts(s*(ME(z)-1.1), MD(ME(z)-1.1, z), z, 0, .22, .8)
        for z in (-1.0, -21.0, -38.6, -63.4): chock(S_, s*(ME(z)-.16), L.sheer(z), z, 0, 1.1, .5)
        for x, z, r, h in ((12.9, -3.2+4.0, .4, .5), (6.2, -60.8, .36, .6), (7.6, -43.8, .4, .6), (11.6, -29.8, .36, .5), (6.2, -33.2, .36, .7), (10.4, -41.4, .34, .5)): mushroom(S_, s*x, MD(x, z), z, r, h)
        for x, z, a, b, h in ((6.4, -44.0, .9, 1.4, .9),): S_.box(a, h, b, s*x, MD(x, z)+h/2-.02, z, .05, 'grey')
        for z in (-26.9, -37.2, 12.9): x = {-26.9: 9.55, -37.2: 6.1, 12.9: 12.6}[z]; ready_box(S_, s*x, MD(x, z), z, 1.0, .75, .5, s*pi/2)
        hatch(S_, s*6.9, MD(6.9, -64.6), -64.6, 1.2, 1.7); hosereel(S_, s*5.6, MD(5.6, -54.9), -54.9-1.6, s*.3, .45, .7); None
    K_.lines(S_, fr(8.7), fr(-68.6), 1.9)


def quarterdeck(out):
    Q = P('Quarterdeck'); Q.crease = 34; out.append(Q)
    for s in (1, -1):
        for z in (-83.6, -99.0): Q.bitts(s*(ME(z)-1.0), MD(ME(z)-1, z), z, s*.1, .24, .85)
        for z in (-79.8, -91.0, -103.2): chock(Q, s*(ME(z)-.18), L.sheer(z), z, s*math.atan2(ME(z+.5)-ME(z-.5), 1), 1.1, .5)
        for k in range(3): z = -93.6-.62*k; x = ME(z)-.42; Q.lathe([(.18, 0), (.14, .1), (.14, .45), (.22, .5), (.22, .62), (0, .66)], s*x, MD(x, z), z, 'y', 14, 'grey')
        for x, z, a in ((4.2, -88.6, .7), (4.0, -99.6, .5), (2.4, -102.0, .5)): Q.box(1.1, .16, .8, s*x, MD(x, z)+.08, z, .04, 'grey'); Q.cube(.06, .1, .5, s*x, MD(x, z)+.2, z, 'dark')
        for x, z, r, h in ((5.4, -74.6, .34, .5), (5.2, -80.6, .34, .5), (2.9, -90.2, .3, .4)): mushroom(Q, s*x, MD(x, z), z, r, h)
        Q.tube([(s*(ME(-104.4)-.02), 5.9, -104.4), (s*(L.half(-104.4, 3.2)+.06), 3.2, -104.4)], .05, 7, 'grey')
    # the stern anchor's capstan and its chain, the smoke floats' bin; the anchor in its pipe
    xc, zc = .7, -98.5; v = MD(xc, zc); Q.lathe([(.95, -.03), (.95, .1), (.76, .16), (.58, .28), (.45, .42), (.4, .76), (.47, .96), (.66, 1.08), (.66, 1.24), (.52, 1.33), (0, 1.35)], xc, v, zc, 'y', 34, 'grey'); Q.box(.8, .4, 1.5, xc+.2, v+.18, zc-1.5, .1, 'grey'); Q.cable([(xc, v+.5, zc-.6)]+[(lerp(xc+.1, -.4, i/10), MD(0, lerp(zc-1.6, -105.4, i/10))+.13, lerp(zc-1.6, -105.4, i/10)) for i in range(11)], .075)
    Q.lathe([(.5, 0), (.5, .16), (.36, .3), (.24, .3), (.24, .02), (0, .02)], -.4, MD(0, -105.5), -105.7, 'y', 22, 'grey'); Q.box(1.0, .75, 2.5, 1.6, MD(1.6, -103)+.38, -102.4-.4, .22, 'grey'); al.one_anchor(Q, 1, -104.9, 4.1, .75)
    K_.lines(Q, fr(-79.4), fr(-106.2), 1.9); b = MD(0, -106.6); Q.tube([(0, b, -106.7), (0, b+7.0, -109.8)], .05, 8, 'grey'); [Q.rod((e*.8, b, -105.7), (0, b+2.7, -107.9), .03, 6, 'grey') for e in (-1, 1)]; Q.lathe([(.1, 0), (.1, .1), (0, .14)], 0, b+7.0, -109.8, 'y', 10, 'grey')
    q = [(ME(z)-.18, z) for z in (-105.9, -106.7, -107.2)]; e = [(x, z) for x, z in q]+[(-x, z) for x, z in q[::-1]]; lines_on(Q, e, lambda x, z: MD(x, z), every=.9)
