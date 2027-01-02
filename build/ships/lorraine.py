# Lorraine (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The Lorraine as the owner's three pictures have her (1 Jan 2027: the whole of her from her port bow, her bridge and
waist close to, her starboard quarter): a battleship rebuilt from her keel up, nine 340 mm in three turrets, nine 138.6 mm in three domes on drums one behind
another down her middle, twelve twin 100 mm and twelve twin 57 mm along her sides. No plan of her is to be had, as she was never so built; a camera was
solved for each picture and everything measured through two of them where it could be. By the owner's word a catapult and her scouts stand on her
quarterdeck where the picture has a landing place for a helicopter.

lorraine_lines.py is her hull, lorraine_up.py what stands on it, lorraine_guns.py her guns. Metres: x to port, z ahead of her middle, y over her waterline."""
import algerie as al
from lorraine_up import *
from lorraine_lines import L, STATIONS, STERN, F0, T0, FS_, AS_
import lorraine_up as up, lorraine_guns as lg
from hullform import FT
from parts import bilge_keel, rudder

CAM = .02
K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
al.L, al.MD, al.ME, al.K_, al.F0 = L, MD, ME, K_, F0
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT
Z1, Z2, Z3 = 58.0, 31.7, -69.1                                                         # her three turrets
# the higher deck where it runs on inside her side, before the forward step and abaft the after one: (half breadth, z), from the step out
FI = [(11.55, FS_-.06), (11.4, 6.0), (10.7, 12.8), (10.7, 14.8), (11.35, 17.5), (11.3, 21.6), (10.0, 25.6), (6.7, 28.9), (5.2, 30.0)]
AI = [(11.1, AS_+.06), (11.5, -35.7), (10.7, -44.6), (10.3, -51.6), (9.0, -54.0), (8.5, -59.6), (7.2, -60.6)]
def hw_(I, z): return table(sorted((b, a) for a, b in I))(z)
def inside_isl(x, z): return (FS_-.1 < z < 30.0 and x < hw_(FI, z)) or (-60.6 < z < AS_+.1 and x < hw_(AI, z))
SPD = lambda x, z: 8.0+CAM*.6*(1-min(1, (x/14)**2))
def U(x, z): return SPD(x, z) if inside_isl(abs(x), z) else MD(min(abs(x), ME(z)-.02), z)
al.U = U

KINDS = lg.KINDS
ROWS = {'t57': [(9.4, 20.0, .5), (12.9, 28.6, .7), (14.9, -9.6, 1.45), (14.9, -18.2, 1.7), (6.3, -49.2, 1.9), (13.0, -54.5, 2.2)],
        't100l': [(13.9, 11.1, .8), (14.1, 3.9, 1.1), (14.7, -3.6, 1.35), (14.9, -24.5, 1.75), (14.0, -34.2, 1.9), (13.6, -41.0, 2.1)],
        's20l': [(11.0, 50.0, .8), (11.4, 41.6, 1.0), (9.6, -77.0, 2.3), (11.9, -61.2, 1.9)]}
STAND = {('t57', 2): .7, ('t57', 3): .85, ('t100l', 1): 1.0, ('t100l', 4): .9}          # the ones on a pale drum, and how high
Y1, Y2, Y3 = MD(0, Z1)+1.05, 10.45, MD(0, Z3)+1.05
SEATS = [('t340', 'Turret_1', 0, Y1, Z1, 0), ('t340', 'Turret_2', 0, Y2, Z2, 0), ('t340', 'Turret_3', 0, Y3, Z3, pi)]
SEATS += [('t138', f'Dome_{i+1}', 0, y+.3, z, 0 if z > 0 else pi) for i, (z, y, r) in enumerate((up.B1, up.B2, up.B3))]
for sg, s in ((1, 'P'), (-1, 'S')):
    for k, n in (('t57', 'Light'), ('t100l', 'Hundred'), ('s20l', 'Single')): SEATS += [(k, f'{n}_{s}{i+1}', sg*x, U(x, z)+.02+STAND.get((k, i), 0), z, (sg*a if k == 's20l' else 0 if z > -12 else pi)) for i, (x, z, a) in enumerate(ROWS[k])]
SHEET = {'main': ['t340'], 'names': ['I', 'II', 'III'], 'sec': ['t138'], 'aa': [
    ('t100l', '100 mm/45 Mle 1930', 100, 4.0, 6000, 'dp', (-.175, 1.396), ['Her twelve twin 100 mm in their shut houses, six a side from abreast the bridge to her after director.'], 'dp'),
    ('t57', '57 mm twin', 57, .9, 4200, 'aa37', (-.175, 1.4), ['Twelve twin 57 mm along her deck edge and abreast her raised guns.']),
    ('s20l', '20 mm Oerlikon', 20, .12, 1800, 'oer', (-.087, 1.3), ['And eight single 20 mm in round tubs at her ends.'])]}
FIT = dict(seed=340, dense=1.1, bridges=('Bridge', 'Bridge_House', 'Tower', 'Tower_Gallery', 'Mast_House', 'After_Control'))
LAMPS = []
VIEWS = {'bow': ((-90, 34, 190), (0, 8, 44), 32), 'quarter': ((84, 36, -190), (0, 6, -36), 32), 'port': ((310, 18, 0), (0, 12, 0), 46), 'stbd': ((-310, 18, 0), (0, 12, 0), 46), 'top': ((0, 320, 0), (0, 0, .01), 45), 'tower': ((34, 30, 46), (0, 21, -4), 46),
         'towerb': ((-36, 34, -40), (0, 22, -12), 46), 'mack': ((40, 30, -66), (0, 18, -24), 44), 'waist': ((44, 24, 10), (4, 12, -18), 44), 'fcsl': ((26, 22, 126), (0, 6, 84), 44), 'turrets': ((32, 22, 86), (0, 9, 44), 44), 'after': ((-30, 28, -104), (0, 9, -66), 44), 'stern': ((-30, 20, -150), (0, 5, -108), 40), 'under': ((-50, -16, -142), (0, -4, -96), 34)}
CATZ, CATK = -112.5, .72                                                                          # the drum her catapult turns on, well aft; the Dunkerque's girder at under three quarters of its size (the owner's word)


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'slate' if z > 78.6 else 'wood'); H.crease = 40; out.append(H)
    up.LAMPS.clear(); underwater(out); sides(out); steps(out); forecastle(out); breakwater(out); up.house(out, U); up.bridge(out); up.tower(out); up.tower_top(out); up.mack(out); up.waist(out); up.after(out, U)
    du.CAT, du.CAT_A, du.CAT_B = (0, 10.5, CATZ), -95-7.7, -95+13.3; v = MD(0, CATZ); du.catapult(out, lambda x, z: v, CATZ+95.0, False, 0.0); C = out[-1]; C.V = [(x*CATK, v+(y-v)*CATK, CATZ+(z-CATZ)*CATK) for x, y, z in C.V]; C.rec = []
    spar_deck(out); quarterdeck(out); up.rigging(out, U); LAMPS[:] = up.LAMPS
    return out, stand(out, SEATS, KINDS, crease_by={'t340': 26, 't138': 26, 't100l': 26, 't57': 26})


# ---- below her waterline -----------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(7.3, -66.0, -6.6, 8.0, -92.6, -6.6, ((-90.6, 5.6, 8.0),), 9.4), q(3.7, -80.0, -6.6, 4.5, -106.0, -6.0, ((-104.0, 1.6, 4.9),), 9.4)])
    rudder(K, [(-8.1, -111.6), (-6.6, -111.25), (-5.0, -110.9), (-3.0, -110.9), (-1.7, -111.4), (.3, -112.2)], [(-7.35, -120.7), (-5.4, -121.2), (-3.0, -121.5), (-1.2, -121.5), (.3, -121.0)], 1.0); K.lathe([(.55, -4.4), (.55, -1.4)], 0, 0, -113.8, 'y', 24, 'hull')
    bilge_keel(K, L, -46, 42, y=lambda z: -7.3+.6*((z+2)/42)**2, d=1.1)
    for s in (1, -1):                                                                # the guards over her screws: two curved bars held off her side on knees
        for v in (1.1, 2.0): x = lambda z: L.half(z, v)+1.5*math.sin(pi*max(0, min(1, (z+99.5)/13.5)))**.7; K.tube([(s*x(z), v, z) for z in [lerp(-99.5, -86, i/18) for i in range(19)]], .1, 7, 'grey')
        for i in range(1, 8): z = lerp(-99.5, -86, i/8); w = 1.5*math.sin(pi*i/8)**.7; K.rod((s*(L.half(z, 1.1)+w), 1.1, z), (s*(L.half(z, 2.0)+w), 2.0, z), .05, 6, 'grey'); [K.rod((s*(L.half(z, v)-.05), v, z), (s*(L.half(z, v)+w), v, z), .06, 6, 'grey') for v in (1.1, 2.0)]; K.rod((s*(L.half(z, 2.9)-.03), 2.9, z), (s*(L.half(z, 2.0)+w), 2.0, z), .045, 5, 'grey')


# ---- her side --------------------------------------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); F.crease = 34; out.append(F); sh = L.sheer
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in [lerp(T0-2, T0+7.7, k/12) for k in range(13)]]], .07, 8, 'hull')
    for sg in (1, -1):
        for a, b, n in ((-124.0, AS_-.05, 90), (AS_+.05, FS_-.05, 40), (FS_+.05, 125.2, 110)): F.tube([(sg*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], .055, 6, 'grey')
        for v0, a, b in ((2.3, -118, 117), (4.35, -121, 119)): al.strake(F, sg, a, b, v0, .03, 120)
        al.strake(F, sg, AS_+.2, FS_-.2, 6.0, .04, 40)
        for i in range(47):
            z = -116+5.05*i
            if abs(z-FS_) > .6 and abs(z-AS_) > .6: t = sh(z)-.15; F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(.75, t, k/7) for k in range(8)]], .02, 4, 'grey')
        # her scuttles: pairs and singles under her deck all along, a second row below, a third by her bow and quarter
        for i in range(40): z = 4.0+2.75*i; i % 7 != 5 and al.scuttle(F, sg, z, sh(z)-1.15, .18)
        for i in range(26): z = 8.0+3.9*i; i % 5 != 3 and al.scuttle(F, sg, z, sh(z)-2.95, .18)
        for i in range(10): z = 72+4.1*i; i % 4 != 2 and al.scuttle(F, sg, z, sh(z)-4.55, .17)
        for i in range(10): z = -28.2+2.85*i; i % 5 != 4 and al.scuttle(F, sg, z, 6.85, .18); i % 4 != 1 and al.scuttle(F, sg, z+1.2, 5.1, .18); i % 3 != 2 and al.scuttle(F, sg, z+.4, 3.3, .17)
        for i in range(32): z = -31.6-2.7*i; i % 7 != 4 and al.scuttle(F, sg, z, sh(z)-1.2, .18); i % 5 not in (1, 3) and al.scuttle(F, sg, z-1.1, sh(z)-3.0, .17)
        for z in (102, 78, 52.6, 30.4, 9.2, -12.4, -38.8, -62.4, -84.6, -108.0):
            v = 1.3
            while v < sh(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for z in (64.4, 21.4, -20.4, -52.6, -94.0): F.tube([(sg*(L.half(z, v)+.07), v, z) for v in [lerp(sh(z)-.6, 2.4, k/5) for k in range(6)]], .035, 6, 'grey')
        # the boarding door in her side by each step, its ladder stowed flat over it; the long boom triced along her quarter
        for z in (-7.0, -23.6): x = L.half(z, 5.4); F.cube(.05, 1.9, 1.1, sg*(x+.02), 5.4, z, 'grey'); [F.cube(.08, .06, .9, sg*(x+.05), v, z, 'grey') for v in (4.8, 5.4, 6.0)]; F.tube([(sg*(x+.06), 4.4, z-.6), (sg*(x+.06), 6.4, z-.6), (sg*(x+.06), 6.4, z+.6), (sg*(x+.06), 4.4, z+.6)], .04, 5, 'grey', closed=True)
        q = [(sg*(ME(z)-.75), MD(ME(z)-.75, z)+.45, z) for z in [lerp(-82.5, -98.5, i/8) for i in range(9)]]; sg < 0 and (F.tube(q, .15, 12, 'grey'), [F.box(.5, .3, .25, q[i][0], q[i][1]-.28, q[i][2], .04, 'grey') for i in (0, 3, 6, 8)])
        for z0, z1 in ((-63.6, -72.4), (47.0, 35.6)):                                               # her after gangway folded on the rail, its wooden treads showing
            x = lambda z, e=0: sg*(ME(z)-.3+e); n = round(abs(z1-z0)/.36)
            for v in (.12, .95): F.beam((x(z0), sh(z0)+v, z0), (x(z1), sh(z1)+v, z1), .09, .12, 'wood')
            [F.beam((x(z), sh(z)+.1, z), (x(z), sh(z)+.95, z), .05, .05, 'wood') for z in [lerp(z0, z1, i/n) for i in range(n+1)]]; F.cube(.3, .8, .9, x((z0+z1)/2, -.2), sh(z0)+.5, (z0+z1)/2, 'wood')


def steps(out):
    """The higher deck where it runs on inside her side past each step; the louvred wall across her at the steps and the curved plate that runs down from it to the lower
    deck's edge; the barbettes."""
    A = P('Spar_Deck'); A.crease = 34; out.append(A)
    for I, f in ((FI, 1), (AI, -1)):
        o = mirror(I) if f > 0 else mirror(I[::-1]); A.prism(o, lambda x, z: MD(min(abs(x), ME(z)-.02), z)-.3, lambda x, z: SPD(x, z)-.01, 'grey', top=False, bottom=False)
        zs = sorted({round(z, 3) for _, z in I} | {round(lerp(I[0][1], I[-1][1], i/16), 3) for i in range(17)})
        for a, b in zip(zs, zs[1:]): n = 10; V = [(hw_(I, z)*(2*k/n-1), SPD(hw_(I, z)*(2*k/n-1), z), z) for z in (a, b) for k in range(n+1)]; A.add(V, [(k, n+1+k, n+2+k, k+1) for k in range(n)], 'wood')
        J = I if f > 0 else I[::-1]
        for s in (1, -1):
            A.tube([(s*x, SPD(x, z), z) for x, z in J], .06, 6, 'grey'); lines_on(A, side([(x-.12, z) for x, z in J[(0 if f > 0 else 1):(-1 if f > 0 else None)]], s), 8.02, every=1.5)
            for i in range(len(J)-1):
                l = math.dist(J[i], J[i+1]); m = max(1, int(l/1.5))
                for k in range(m): x, z, w = wallspot(J[i], J[i+1], (k+.5)/m); A.push(T(s*x, 0, z) @ RY(s*w)); A.cube(.09, 2.1, .03, 0, 6.95, .005, 'grey'); k % 2 and A.port(.5, 7.15, 0, 'z+', .17); A.pop()
            for i, t in (((0, .55), (1, .5), (4, .4), (6, .5)) if f > 0 else ((1, .5), (4, .3), (4, .8), (5, .5))): doors(A, J[i], J[i+1], MD(8, J[i][1])+.08, (t,), .74, 1.6, (s,))
            i, t = (0, .2) if f > 0 else (5, .35); x, z, w = wallspot(J[i], J[i+1], t); d = Vector((math.sin(w), 0, math.cos(w))); v = MD(x, z); A.stairs((s*(x+d.x*1.5), v, z+d.z*1.5), (s*(x-d.x*.1), 8.0, z-d.z*.1), .75)
            i, t = (1, .8) if f > 0 else (3, .2); x, z, w = wallspot(J[i], J[i+1], t); v = MD(x, z); A.box(1.0, 1.0, .5, s*(x+.35*math.sin(w)), v+.5, z+.35*math.cos(w), .04, 'grey', RY(s*w))
    for z, q in ((AS_-.03, -1), (FS_+.03, 1)):                                       # across her at each step
        n = 24; top = lambda x: (L.sheer(z-q*.1)+CAM*ME(z-q*.1)*(1-(x/ME(z-q*.1))**2)); e = [lerp(-1, 1, i/n)*(L.half(z-q*.1, 7.0)-.01) for i in range(n+1)]
        A.add([(x, MD(x*.98, z)-.15, z) for x in e]+[(x, top(x), z) for x in e], [(i, i+1, n+2+i, n+1+i) if q > 0 else (i+1, i, n+1+i, n+2+i) for i in range(n)], 'grey')
        for s in (1, -1):
            [(A.cube(3.5, .3, .03, s*14.35, v, z+q*.01, 'black'), A.beam((s*12.6, v+.17, z+q*.08), (s*16.1, v+.17, z+q*.08), .05, .16, 'grey'), A.beam((s*12.6, v-.17, z+q*.05), (s*16.1, v-.17, z+q*.05), .05, .1, 'grey')) for v in (6.35, 6.9, 7.45)]; [A.cube(.1, 1.5, .14, s*(14.35+e), 6.9, z+q*.07, 'grey') for e in (-1.78, 0, 1.78)]; A.door(s*12.15, MD(12, z)+.1, z, 'z+' if q > 0 else 'z-', .66, 1.5)
            lines_on(A, side([(ME(z-q*.2)-.15, z-q*.14), (hw_(FI if q > 0 else AI, z)+.1, z-q*.14)], s), 8.02, every=1.1)
            m = 12; E = [(z+q*6.2*(i/m), lerp(MD(17, z+q*5)+.05, 8.0, (1-i/m)**1.9)) for i in range(m+1)]; x = lambda zz, v: s*(L.edge(zz)-.02); V = [(x(zz, v), MD(17, zz)-.1, zz) for zz, v in E]+[(x(zz, v), v, zz) for zz, v in E]; f_ = [(i, i+1, m+2+i, m+1+i) for i in range(m)]; A.add(V, f_, 'grey'); A.add([(a-s*.05, b, c) for a, b, c in V], [p[::-1] for p in f_], 'grey'); A.tube([(x(zz, v)-s*.02, v, zz) for zz, v in E], .05, 6, 'grey'); [A.loft([[(x(E[i][0], 0)-s*.05, MD(16, E[i][0]), E[i][0]+k), (x(E[i][0], 0)-s*.05, E[i][1]-.1, E[i][0]+k), (x(E[i][0], 0)-s*.6, MD(16, E[i][0]), E[i][0]+k)] for k in (-.03, .03)], 'grey', caps=True) for i in (2, 4, 6, 8)]
    # the barbettes
    for z, y0, y1, r, d in ((Z2, 5.2, Y2-.45, 6.8, 9.97), (Z1, 5.5, Y1-.45, 6.45, 0), (Z3, 5.8, Y3-.45, 6.45, 0)):
        A.lathe([(r+.14, y0), (r+.14, MD(0, z)+.16), (r, MD(0, z)+.26), (r, y1-.16), (r-.1, y1), (5.2, y1)], 0, 0, z, 'y', 104, 'grey')
        for i in range(20): A.push(T(0, 0, z) @ RY(2*pi*i/20)); A.cube(.1, y1-MD(0, z)-.3, .03, 0, (y1+MD(0, z))/2+.05, r, 'grey'); A.pop()
        if d:
            A.lathe([(r+.05, 7.66), (r+.52, 7.72), (r+.52, 7.86), (r, 7.88)], 0, 0, z, 'y', 104, 'grey'); [A.ring(r+.01, .03, 0, v, z, 'y', 104, 4, 'grey') for v in (8.9,)]
            for i in range(24): A.push(T(0, 0, z) @ RY(2*pi*(i+.5)/24)); A.loft([[(k, 7.7, r), (k, 7.7, r+.48), (k, 7.1, r)] for k in (-.035, .035)], 'grey', caps=True); A.pop()
            for a in (.9, -.9, 2.0, -2.0): A.push(T(0, 0, z) @ RY(a)); A.door(0, 5.62, r, 'z+', .7, 1.5); A.pop()
            for a in (1.5, -1.5): A.push(T(0, 0, z) @ RY(a)); A.rungs(0, 5.6, y1, r, 'z+', .42, .3, .2); A.pop()


# ---- her forecastle -------------------------------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); F.crease = 34; out.append(F); al.one_anchor(F, 1, 117.6, 5.2, 1.25); al.one_anchor(F, -1, 117.6, 5.2, 1.25)
    for xc, zc, xh, zh in ((2.3, 96.0, 1.7, 114.0), (-2.3, 96.0, -1.7, 114.0)):
        n = 30; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.2, t)); F.cable([(f(i/n)[0], MD(*f(i/n))+.13, f(i/n)[1]) for i in range(n+1)]+[(xc, MD(0, zc)+.55, zc+.7)], .085)
        F.lathe([(.58, 0), (.58, .18), (.42, .32), (.28, .32), (.28, .02), (0, .02)], xh, MD(xh, zh), zh+.1, 'y', 24, 'grey')
        for t in (.3, .6): x, z = f(t); F.box(.5, .34, 1.1, x, MD(x, z)+.19, z, .05, 'grey'); F.beam((x, MD(x, z)+.32, z), (x, MD(x, z)+.68, z-.4), .09, .09, 'grey')
        v = MD(xc, zc); F.box(2.0, .16, 6.2, xc, v+.06, zc-1.3, .04, 'grey'); F.lathe([(1.15, .1), (1.15, .2), (.95, .26), (.75, .36), (.56, .5), (.48, .9), (.56, 1.12), (.8, 1.24), (.8, 1.4), (.62, 1.5), (0, 1.52)], xc, v, zc, 'y', 36, 'grey')
        for i in range(8): a = 2*pi*i/8; F.beam((xc+.52*math.cos(a), v+.45, zc+.52*math.sin(a)), (xc+.6*math.cos(a), v+1.08, zc+.6*math.sin(a)), .09, .09, 'grey')
        F.box(1.3, .6, 1.5, xc, v+.42, zc-1.9, .14, 'grey'); F.lathe([(0, -.55), (.42, -.5), (.42, .5), (0, .55)], xc, v+.75, zc-2.2, 'x', 22, 'grey'); F.box(1.0, .5, 1.1, xc, v+.38, zc-3.5, .12, 'grey'); [F.lathe([(.2, 0), (.2, .5), (.3, .56), (.3, .72), (0, .76)], xc+q*.6, v+.1, zc-3.9, 'y', 14, 'grey') for q in (-1, 1)]; F.lathe([(.1, 0), (.08, .9), (0, .92)], xc+.35, v, zc-4.9, 'y', 12, 'brass'); F.handwheel(.3, xc+.35, v+.95, zc-4.9, ax='y', mat='brass', knob=False)
    for xc, zc, xh, zh in ((.75, 94.6, .55, 110.6), (-.75, 94.6, -.55, 110.6)):        # the spare cables laid between, stoppered to the deck
        f = lambda t: (lerp(xh, xc, t), lerp(zh, zc, t)); F.cable([(f(i/24)[0], MD(*f(i/24))+.12, f(i/24)[1]) for i in range(25)], .075); F.box(.6, .3, 1.5, xc, MD(xc, zc)+.14, zc-.3, .05, 'grey'); F.lathe([(.4, 0), (.4, .14), (.3, .24), (.2, .24), (.2, .02), (0, .02)], xh, MD(xh, zh), zh, 'y', 20, 'grey'); [F.box(.4, .28, .8, f(t)[0], MD(*f(t))+.15, f(t)[1], .04, 'grey') for t in (.3, .65)]
    for s in (1, -1):
        for z, w in ((116.0, .8), (106.0, .82), (92.6, .88), (80.0, .88), (68.0, .9), (36.0, .93)): F.bitts(s*ME(z)*w, MD(ME(z)*w, z), z, 0, .24, .85)
        for z in (119.0, 110.0, 100.4, 88.0, 74.0, 60.0, 46.6, 33.0, 16.0): chock(F, s*(ME(z)-.16), L.sheer(z), z, s*math.atan2(ME(z-.5)-ME(z+.5), 1)*-1, 1.1, .5)
        for z, w, r, h in ((105.6, 3.6, .36, .8), (101.0, .0, .4, .7), (89.0, 5.6, .36, .6), (74.0, 8.6, .36, .6), (70.0, 3.2, .34, .5), (46.8, 6.2, .4, .5), (42.6, 9.0, .36, .6), (24.6, 12.9, .36, .7), (17.4, 14.6, .36, .6)): mushroom(F, s*w, MD(w, z), z, r, h)
        for x, z, a, b, h in ((7.4, 46.2, 1.7, 2.0, 1.65), (7.8, 39.6, 2.6, 3.0, 1.6), (12.9, 21.4, 1.1, 1.9, .9)): v = MD(x, z); F.box(a, h, b, s*x, v+h/2-.02, z, .05, 'grey'); F.cube(a+.08, .07, b+.08, s*x, v+h, z, 'grey'); F.door(s*(x+a/2), v+.1, z+.3, 'x+' if s > 0 else 'x-', .6, h-.3) if h > 1.4 else None
        hatch(F, s*5.8, MD(5.8, 71.0), 71.0, 1.2, 1.4); hatch(F, s*3.6, MD(3.6, 81.0), 81.0, 1.1, 1.3); F.box(.6, .6, .6, s*8.6, MD(8.6, 64.5)+.3, 65.0, .05, 'grey')
        # spare spars laid along her edge
        for k in range(2): a, b = (s*(ME(59)-1.3-.4*k), 59.0), (s*(ME(53)-1.6-.4*k), 53.0); F.tube([(a[0], MD(a[0], a[1])+.3, a[1]), (b[0], MD(b[0], b[1])+.3, b[1])], .13, 10, 'grey')
        us.paravane(F, s*9.8, MD(9.8, 46.0)+.5, 46.6, pi); up.rafts(F, s*7.8, MD(7.8, 39.6)+1.62, 39.6, 1.5, 2.4, 2)
    K_.lines(F, fr(125.0), fr(1.2), 1.9)
    b = MD(0, 124.4); F.tube([(0, b, 124.7), (0, b+6.4, 125.4)], .055, 8, 'grey'); [F.rod((q*.8, MD(.8, 122.6), 122.6), (0, b+2.7, 125.0), .035, 6, 'grey') for q in (-1, 1)]; F.lathe([(.1, 0), (.1, .1), (0, .14)], 0, b+6.4, 125.4, 'y', 10, 'grey')


def breakwater(out):
    """The V across her before No.1: two raked walls, a close row of knees along the back of each; the planking begins at it."""
    B = P('Breakwater'); B.crease = 34; out.append(B); XB, ZB, ZP = ME(78.6)-.3, 78.6, 89.8; f = lambda t: (XB*(1-t), lerp(ZB, ZP, t))
    w_ = lambda z: min(ME(z)-.14, XB*(ZP-.1-z)/(ZP-ZB)) if z > ZB else ME(z)-.14; ys = [ZB-.1+.55*i for i in range(22)]
    for a, b in zip(ys, ys[1:]):
        b = min(b, ZP-.2)
        if b > a: n = 10; V = [(w_(z)*(2*k/n-1), MD(w_(z)*(2*k/n-1), z)+.02, z) for z in (a, b) for k in range(n+1)]; B.add(V, [(k, n+1+k, n+2+k, k+1) for k in range(n)], 'wood')
    for s in (1, -1):
        d = math.atan2(XB, ZP-ZB); N = Vector((math.cos(d), 0, math.sin(d))); q = [f(i/20) for i in range(21)]; h = lambda t: lerp(.9, 1.45, t); R = lambda t, k: (s*(f(t)[0]+N.x*k), f(t)[1]+N.z*k)
        foot = [(s*x, MD(x, z)-.05, z) for x, z in q]; top = [(s*(x+N.x*.35), MD(x, z)+h(i/20), z+N.z*.35) for i, (x, z) in enumerate(q)]; V = foot+top; m = 21; B.add(V, [((i, i+1, m+i+1, m+i) if s < 0 else (i+1, i, m+i, m+i+1)) for i in range(20)], 'grey'); B.add([(x-s*N.x*.06, y, z-N.z*.06) for x, y, z in V], [((i+1, i, m+i, m+i+1) if s < 0 else (i, i+1, m+i+1, m+i)) for i in range(20)], 'grey'); B.tube(top, .07, 7, 'grey')
        for i in range(25):
            t = (i+.5)/25; x, z = f(t); v = MD(x, z); tng = Vector((-math.sin(d), 0, math.cos(d)))*.05; a = Vector((x, v, z)); q_ = [(0, -.04), (-.95, -.04), (-.95, .12), (-.5, .5*h(t)), (0, h(t)-.12), (.3, h(t)-.06)]; vs = [a+N*u+Vector((0, e, 0))+k*tng for k in (-1, 1) for u, e in q_]; vs = [(s*p.x, p.y, p.z) for p in vs]; m = 6; B.add(vs, [tuple(range(m)), tuple(range(2*m-1, m-1, -1))]+[(j, m+j, m+(j+1) % m, (j+1) % m) for j in range(m)], 'grey')
    # the low round breakwater before No.1, its knees behind it
    R0 = 9.0; q = [(R0*math.sin(a), Z1+.6+R0*math.cos(a)) for a in [lerp(1.15, -1.15, i/28) for i in range(29)]]; B.wall(q, lambda x, z: MD(x, z)-.05, lambda x, z: MD(x, z)+.72, .05); B.tube([(x, MD(x, z)+.72, z) for x, z in q], .05, 6, 'grey')
    for i in range(1, 28, 2): x, z = q[i]; a = math.atan2(x, z-Z1-.6); B.push(T(x, MD(x, z), z) @ RY(a)); B.loft([[(k, 0, -.03), (k, .62, -.03), (k, 0, -.5)] for k in (-.03, .03)], 'grey', caps=True); B.pop()
    hosereel(B, 4.2, MD(4, 76.4), 76.0, .4, .5, .9); hosereel(B, -4.2, MD(4, 76.4), 76.0, -.4, .5, .9)


# ---- the deck amidships; her quarterdeck -----------------------------------------------------------------------------------------------------------
def spar_deck(out):
    S_ = P('Spar_Deck_Gear'); S_.crease = 34; out.append(S_)
    for s in (1, -1):
        for (k, i), h in STAND.items(): x, z, a = ROWS[k][i]; v = U(x, z); r = 1.66 if k == 't57' else 1.52; S_.lathe([(r+.08, v-.1), (r+.08, v+.08), (r, v+.14), (r, v+h-.04), (r+.05, v+h), (0, v+h+.01)], s*x, 0, z, 'y', 52, 'grey'); [(S_.push(T(s*x, 0, z) @ RY(2*pi*n/10)), S_.cube(.08, h-.1, .024, 0, v+h/2, r, 'grey'), S_.pop()) for n in range(10)]
        for k in ('t57', 't100l'):
            for i, (x, z, a) in enumerate(ROWS[k]):
                if (k, i) not in STAND: v = U(x, z); r = 1.78 if k == 't57' else 1.64; S_.lathe([(r+.12, v-.15), (r+.12, v+.05), (r, v+.08), (0, v+.08)], s*x, 0, z, 'y', 52, 'slate')
        for x, z, a in ROWS['s20l']: v = U(x, z); S_.lathe([(1.36, v-.1), (1.36, v+.92), (1.32, v+.97), (1.27, v+.92), (1.27, v+.03), (0, v+.03)], s*x, 0, z, 'y', 48, 'grey'); S_.ring(1.38, .035, s*x, v+.06, z, 'y', 44, 5, 'grey'); [(S_.push(T(s*x, 0, z) @ RY(2*pi*n/12)), S_.cube(.06, .8, .05, 0, v+.45, 1.37, 'grey'), S_.pop()) for n in range(12)]
        for z in (-14.0, -21.4, -46.6, -66.0, 7.6): S_.bitts(s*(ME(z)-.9), MD(ME(z)-.9, z), z, 0, .22, .8)
        for z in (-6.6, -27.4, -37.6, -58.4): chock(S_, s*(ME(z)-.16), L.sheer(z), z, 0, 1.1, .5)
        for x, z, r, h in ((11.0, -6.0, .4, .6), (11.2, -15.0, .36, .5), (10.9, -27.0, .36, .6), (9.4, -12.4, .34, .5), (12.5, -46.4, .36, .6), (9.4, -39.4, .36, .7), (8.6, -56.6, .34, .5), (10.4, -66.0, .36, .6)): mushroom(S_, s*x, U(x, z), z, r, h)
        for z, x in ((-6.6, 9.6), (-20.8, 10.2), (-27.4, 9.2), (22.8, 7.2), (-36.0, 9.3)): ready_box(S_, s*x, U(x, z), z, 1.1, .8, .5, s*pi/2)
        for z in (-12.8, -30.8): up.bench(S_, s*8.6, 8.02, z, s*pi/2, 2.2)
        for x, z in ((9.5, -9.0), (9.9, -9.9), (12.6, -20.4), (9.4, -45.8)): up.drumbin(S_, s*x, U(x, z), z)
        hatch(S_, s*10.6, 8.02, -17.6, 1.2, 1.7); hosereel(S_, s*9.0, 8.02, -33.6, s*.3, .45, .7); hosereel(S_, s*8.2, 8.02, 16.6, s*.5, .45, .7)
    K_.lines(S_, fr(FS_-.3), fr(AS_+.3), 1.9); K_.lines(S_, fr(AS_-.8), fr(-76.0), 1.9)


def quarterdeck(out):
    Q = P('Quarterdeck'); Q.crease = 34; out.append(Q); D = lambda x, z: MD(x, z)
    # the ribbed cover over the way down to her store: a low hipped house, close seams over it
    v = D(0, -80); o = [(3.5, -84.4), (3.2, -74.6+.3)]; o = [(3.55, -84.3), (3.25, -76.9), (-3.25, -76.9), (-3.55, -84.3)][::-1]; Q.prism(o, v-.2, v+.42, 'grey', top=False); R = lambda e, h: [(x*e, v+h, -80.6+(z+80.6)*e) for x, z in o]; Q.loft([R(1.02, .4), R(1.02, .46), R(.9, .74)], 'slate', caps=True)
    for i in range(1, 15): z = lerp(-84.0, -77.2, i/15); w = lerp(3.53, 3.27, i/15); Q.tube([(-w, v+.44, z), (-w*.9, v+.75, z), (w*.9, v+.75, z), (w, v+.44, z)], .035, 4, 'grey')
    for s in (1, -1):
        for z in (-82.0, -94.0, -108.0, -117.0): Q.bitts(s*(ME(z)-1.0), D(ME(z)-1, z), z, s*.1, .24, .85)
        for z in (-79.8, -90.4, -102.0, -113.0, -121.0): chock(Q, s*(ME(z)-.18), L.sheer(z), z, s*math.atan2(ME(z+.5)-ME(z-.5), 1), 1.1, .5)
        for x, z, r, h in ((6.4, -78.6, .34, .5), (7.4, -86.6, .36, .6), (5.6, -87.6, .34, .5), (5.9, -110.4, .36, .6), (4.0, -113.0, .34, .5), (3.0, -118.4, .3, .4)): mushroom(Q, s*x, D(x, z), z, r, h)
        up.bench(Q, s*8.4, D(8.4, -79.6), -79.6, s*pi/2); up.drumbin(Q, s*6.6, D(6.6, -91.6), -91.2); hatch(Q, s*5.2, D(5.2, -114.6), -114.6, 1.1, 1.3); Q.box(1.1, .9, 1.6, s*6.3, D(6.3, -84.0)+.43, -83.2, .05, 'grey'); Q.cube(1.16, .06, 1.66, s*6.3, D(6.3, -84.0)+.9, -83.2, 'grey')
        ready_box(Q, s*8.3, D(8.3, -74.6), -74.2, 1.1, .8, .5, s*pi/2); Q.tube([(s*(ME(-122.4)-.02), 5.2, -122.4), (s*(L.half(-122.4, 2.9)+.06), 2.9, -122.4)], .05, 7, 'grey')
    # the turning plate and the rails her scouts are run on from the store's cover to the foot of the catapult
    [Q.beam((x, D(x, -86)+.03, -85.0), (x, D(x, -109)+.03, -109.4), .09, .07, 'grey') for x in (-.75, .75)]; [Q.beam((-.9, D(0, z)+.015, z), (.9, D(0, z)+.015, z), .16, .03, 'grey') for z in [-85.4-1.1*i for i in range(22)]]
    rib_ = D(8, -91.5); up.rib(Q, -7.7, rib_, -90.4, pi-.08, 7.6, False)
    # the stern anchor's capstan, its chain, the smoke floats' bin
    xc, zc = .2, -119.3; v = D(xc, zc); Q.lathe([(.95, -.03), (.95, .1), (.76, .16), (.58, .28), (.45, .42), (.4, .76), (.47, .96), (.66, 1.08), (.66, 1.24), (.52, 1.33), (0, 1.35)], xc, v, zc, 'y', 34, 'grey'); Q.box(.8, .4, 1.5, xc+.2, v+.18, zc-1.5, .1, 'grey'); Q.cable([(xc, v+.5, zc-.6)]+[(lerp(xc+.1, -.4, i/10), D(0, lerp(zc-1.6, -122.6, i/10))+.13, lerp(zc-1.6, -122.6, i/10)) for i in range(11)], .075)
    Q.lathe([(.5, 0), (.5, .16), (.36, .3), (.24, .3), (.24, .02), (0, .02)], -.4, D(0, -122.8), -123.0, 'y', 22, 'grey'); Q.box(1.0, .75, 2.5, 3.0, D(3.0, -118)+.38, -118.0, .22, 'grey'); al.one_anchor(Q, 1, -121.6, 3.9, .75)
    K_.lines(Q, fr(-78.0), fr(-124.2), 1.9); b = D(0, -124.6); Q.tube([(0, b, -124.6), (0, b+6.8, -127.6)], .05, 8, 'grey'); [Q.rod((e*.8, b, -123.6), (0, b+2.7, -125.8), .03, 6, 'grey') for e in (-1, 1)]; Q.lathe([(.1, 0), (.1, .1), (0, .14)], 0, b+6.8, -127.6, 'y', 10, 'grey')
    q = [(ME(z)-.18, z) for z in (-123.6, -124.5, -125.2)]; e = [(x, z) for x, z in q]+[(-x, z) for x, z in q[::-1]]; lines_on(Q, e, lambda x, z: D(x, z), every=.9)
