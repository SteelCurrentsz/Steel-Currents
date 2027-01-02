"""Steel Currents: Naval Battles. KMS Frithjof (Remodeled), a large cruiser of the Kriegsmarine's last plans that was
never laid down: nine 28 cm in three triples, eight 15 cm in four twins on her weather deck, each with a fourfold 3 cm
on its roof, fourteen 12.8 cm in seven twins, two banks of five tubes, four 5.5 cm twins and twenty-one fourfold 3 cm.

Her hull (frithjof_lines.py), her block, tower, funnel, hangar, masts and the gear on her decks were traced off the
owner's five pictures through a solved camera each (frithjof_up.py draws what stands above her weather deck). *Worked
out*: her body under the water, and her guns, which are the game's own. Metres: z from her middle, y from her
waterline. Her big searchlights are the game's own (shared/lampSeats.js), and so is her catapult's girder."""
import types
from common import *
from decks import Deck
from kriegsmarine import *
from parts import bilge_keel, rudder
from usn_battleship import side
import kriegsmarine as km
import bismarck as bk
import hipper
import hannover as hn
import beowulf as bw
import frithjof_up as up
from frithjof_up import D1, D3, D5, TB, FL, L2, M_, plate_, at_, ringbuoy, eye, locker_, seat_, mush, reel, floats
from traced import body as body_
from frithjof_lines import L, STATIONS, STERN, M as FEET, F as FR

CAM = .016; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on; hipper.on = on
LAMPS = []; BA = []; DR = 10.5; S2_ = (1, -1)
mine = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__, f.__closure__)                 # the Beowulf's deck gear, laid on this ship's deck
bitts, skylid, capstan_, chain, house_2, ready = [mine(f) for f in (bw.bitts, bw.skylid, bw.capstan_, bw.chain, bw.house_2, bw.ready)]

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(62.1, 5.45), (45.1, 8.7), (-70.9, 5.35)]; RB = 5.45
S15 = [(9.5, 16.0, 0), (9.0, -36.9, pi)]; S15Y = 5.1
S12 = [(10.3, 6.7, 0), (12.3, -4.0, 0), (10.3, -15.6, pi)]; S12C = -56.6
S55 = [(13.3, 1.6), (13.1, -10.2)]
S3 = [(9.0, 35.0, None, .6), (3.9, 15.2, D5, pi/2), (3.7, -10.9, FL, 1.9), (7.0, -30.9, 9.2, pi/2), (2.45, -43.1, L2, .6), (5.65, -47.6, D1, 2.9), (4.4, -53.9, D1, 2.2), (9.8, -55.3, None, 2.1)]
S3F = -13.1; TUBES = (12.7, -22.2)
up.GUNS.update({'dp128': [q[:2] for q in S12], 'aa55': S55, 'c128': S12C, 'fore': S3[0][:2], 'tower': S3[1][:2], 'funnel': (S3[2][0], S3[2][1], S3F), 'side': S3[3][:3], 'after': S3[4][:2], 'quarter': S3[7][:2], 'low': [S3[5][:2], S3[6][:2]]})

SEATS = [('t28c34a', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t28c34f', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t28c34f', 'Turret_3', 0, TT[2][1], TT[2][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S15): SEATS.append(('s15c28', f'Six_{s}{i+1}', sg*x, S15Y, z, a))
SEATS.append(('dp128', 'Five_C', 0, D1+.25, S12C, pi))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S12): SEATS.append(('dp128', f'Five_{s}{i+1}', sg*x, D1+.27, z, a))
    for i, (x, z) in enumerate(S55): SEATS.append(('aa55', f'Flak55_{s}{i+1}', sg*x, on(x, z)+.12, z, sg*pi/2))
    for i, (x, z, a) in enumerate(S15): SEATS.append(('aa30q', f'Roof_{s}{i+1}', sg*x, S15Y+2.98, z+(-.1 if i == 0 else .1), a))
    for i, (x, z, v, a) in enumerate(S3): SEATS.append(('aa30q', f'Flak30_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.08, z, sg*a))
    SEATS.append(('tt5g', f'Tubes_{s}', sg*TUBES[0], on(*TUBES)+.12, TUBES[1], 0))
SEATS += [('aa30q', 'Flak30_F', 0, FL+.08, S3F, pi)]
SHEET = {'main': ['t28c34a', 't28c34f'], 'sec': ['s15c28'], 'names': ['Anton', 'Bruno', 'Caesar'], 'on': {'Roof_P1': 'sec 0', 'Roof_P2': 'sec 1', 'Roof_S1': 'sec 2', 'Roof_S2': 'sec 3'}, 'aa': [
    ('dp128', '12.8 cm SK C/41', 128, 4.5, 6400, 'dp', (-.17, 1.31), ['Her seven 12.8 cm twins: three a side on round platforms in her waist, and one on her', 'centreline before Caesar.'], 'dp'),
    ('aa55', '5.5 cm Gerät 58 twin', 55, 1.2, 5500, 'aa55', (-.17, 1.57), ['Her four 5.5 cm twins, two a side in round tubs in her waist. (Two more ride on the roofs of Bruno', 'and Caesar and are drawn with them.)'], 'dp'),
    ('aa30q', '3 cm Flak 103/38', 30, .25, 2800, 'aa30', (-.17, 1.57), ['And twenty-one fourfold 3 cm, from before her bridge to abreast Caesar: four of them ride on the', 'roofs of her 15 cm turrets, which carry them round.'])]}
VIEWS = {**bw.VIEWS, 'fun': ((36, 30, -34), (0, 14, -8), 46), 'fbr': ((26, 26, 76), (0, 14, 28), 42), 'step': ((30, 20, -98), (0, 7, -60), 44), 'waist': ((46, 16, 6), (10, 8, -4), 52), 'gun': ((17, 17, 72), (0, 10, 48), 42)}


def build():
    LAMPS.clear(); up.LAMPS.clear(); up.MD = on; up.EDGE = ME; keep = {k: getattr(hn, k) for k in ('on', 'ME', 'MD', 'L')}; [setattr(hn, k, v) for k, v in (('on', on), ('ME', ME), ('MD', MD), ('L', L))]
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, camber=CAM, across=12, paint=lambda z: 'wood' if z < 114 else 'deck'); H.crease = 40; out.append(H)
    try:
        for f in PARTS: f(out)
    finally: [setattr(hn, k, v) for k, v in keep.items()]
    LAMPS.extend(up.LAMPS); return out, stand(out, SEATS, KINDS, crease_by={'t28c34f': 28, 't28c34a': 28, 's15c28': 28, 'dp128': 28})


# ---- below her waterline: three shafts, a pair of rudders -------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(5.5*m, FR(-71.0), 7.1*m, 6.3*m, FR(-99.2), 3.5*m, ((FR(-96.9), 3.3*m, 4.5*m),), 10.6)])
    for s in S2_:
        A_, B_ = Vector((s*5.5, -3.4*1.0, -71.0)), Vector((s*6.3, -7.0, -99.2)); BA.clear(); BA.extend((A_, B_)); R = []
        for i in range(19):
            z = lerp(-66.0, -89.4, i/18); c = A_+(B_-A_)*((z+71.0)/-28.2); t = i/18; r = .5; w = lerp(.95, .5, t**.7); h = max(c.y+.2, min(c.y+6, next((v for v in [c.y-2+.05*k for k in range(200)] if L.half(z, v) > abs(c.x)+.3), c.y+3)+.25)); R.append([(c.x+a*(r if b < .01 else lerp(r, w, b)), (c.y+r*q_ if b < .01 else lerp(c.y, h, b)), z) for a, b, q_ in [(math.cos(k), 0, math.sin(k)) for k in [pi+pi*m/12 for m in range(13)]]+[(1, .5, 0), (1, 1, 0), (-1, 1, 0), (-1, .5, 0)]])
        K.loft(R, 'hull', caps=True)
        u = (B_-A_).normalized(); c = A_+(B_-A_)*((-96.9+71.0)/-28.2); K.tube([tuple(c-u*q) for q in (2.6, 2.3, 1.6, .8, -.9, -1.5)], .5, 20, 'hull'); K.lathe([(.5, -1.5), (.72, -.9), (.8, .2), (.74, 1.2), (.5, 2.3), (.3, 2.9)], c.x, c.y, c.z, 'z', 26, 'hull')
    # the middle one: a long skeg for it, its stern tube out of that, an A-bracket before the screw's boss
    Y = -7.4; K.tube([Vector((0, Y, -84.0)), Vector((0, Y, -98.4))], .28, 18, 'hull'); K.lathe([(.9, 0), (.84, 3.0), (.66, 6.5), (.48, 9.0), (0, 9.0)], 0, Y, -84.5, '-z', 28, 'hull')
    for s in S2_: foil(K, Vector((0, Y, -96.4)), Vector((s*1.9, L.y(L.foot(FR(-96.4)))+.5, -96.2)), 1.1, .17)
    K.tube([(0, Y, -95.6), (0, Y, -95.8), (0, Y, -97.3), (0, Y, -97.5)], .48, 18, 'hull'); R = []
    for z in [lerp(-72, -94.2, i/20) for i in range(21)]:
        t = (z+72)/-22.2; w = .5*max(0, 1-t)**.6+.07; h = L.y(L.foot(FR(z)))+.3; b = lerp(-DR+.02, -DR+.02, t) if z > -87 else lerp(-DR+.02, h-.35, min(1, (z+87)/-7.2)**1.3); R.append([(w, b, z), (w*1.1, h, z), (-w*1.1, h, z), (-w, b, z)])
    K.loft(R, 'hull')
    for s in S2_:
        with K.at(T(s*2.65, -4.0, 0) @ RZ(s*-.1) @ T(0, 4.0, 0)): rudder(K, [(-8.3, -103.4), (-6.2, -102.9), (-2.6, -102.7)], [(-8.3, -108.6), (-6.2, -108.9), (-2.4, -109.0)], .85, x=0); K.lathe([(.3, -2.9), (.3, -1.6)], 0, 0, -105.0, 'y', 20, 'hull')
    bilge_keel(K, L, -40, 32, y=lambda z: -9.1+.0011*abs(z)**1.7, d=.9)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-118.6, 118.6, i/150) for i in range(151)]; wl = lambda z: 1.3+.000095*max(0, abs(z+5)-10)**2*(1.3 if z > 0 else 1)
    for s in S2_:
        F.tube([(s*(ME(z)+.015), L.sheer(z)+.012, z) for z in zz], .06, 6, 'grey'); F.tube([(s*(ME(z)-.32), MD(ME(z)-.32, z)+.05, z) for z in zz[2:-2]], 1, mat='grey', sq=(.06, .1))
        q = [(s*(L.half(z, v)+.02), v, z) for z, v in [(z, wl(z)) for z in [lerp(-85, 60, i/90) for i in range(91)]]]; F.tube(q, 1, mat='grey', sq=(.15, .09))               # the head of her belt
        for z0, z1, n, v, w in ((-113, 103, 76, 1.05, .17), (-110, -60, 20, 2.15, .17), (64, 96.5, 16, 2.4, .17)):
            for i in range(n):
                z = lerp(z0, z1, i/(n-1))+.3*math.sin(i*2.3); side_port(F, L, s, z, L.sheer(z)-v, w) if L.sheer(z)-v > .6 else None
        # the boom housed along her quarter, rungs up her side
        q = [(s*(L.half(z, v)+.26), v, z) for z, v in [(lerp(-105.4, -112.4, i/8), 2.5) for i in range(9)]]; F.tube(q, .14, 10, 'grey'); [F.cube(.5, .13, .17, a-s*.16, b-.18, c, 'grey') for a, b, c in q[::2]]
        a, b = [(s*(L.half(z, v)+.28), v, z) for z, v in ((-98.7, 2.5), (-101.4, 3.9))]; F.tube([a, b], .12, 10, 'grey'); [F.beam(p, (p[0]-s*.5, p[1], p[2]), .14, .14, 'grey') for p in (a, b)]
        for z in (-82.0, -98.3, -104.9, -111.9): [F.tube([(s*(L.half(z, v)-.02), v, z-.2), (s*(L.half(z, v)+.11), v, z-.2), (s*(L.half(z, v)+.11), v, z+.2), (s*(L.half(z, v)-.02), v, z+.2)], .018, 4, 'rail') for v in [2.2+.3*i for i in range(6)] if v < L.sheer(z)-.2]
        # her anchor lies in a tray cut in the deck's edge, the plate swelled out under it
        zc = 105.9; R = []; n_, m_ = 30, 14
        for i in range(n_+1):
            t = i/n_; c_ = lerp(109.2, 104.3, t); k = math.sin(pi*t**.85)**.7 if 0 < t < 1 else 0; y_ = L.sheer(c_); R.append([(s*(L.half(c_, y_+.1-1.9*(1-math.cos(a))/2)-.12+(.12+.5*k)*math.sin(a)), y_+.1+.04*k-(.25+1.9*k)*(1-math.cos(a))/2, c_) for a in [pi*q/m_ for q in range(m_+1)]])
        body_(F, R, 'grey'); E_ = Vector((ME(zc), L.sheer(zc), zc)); yaw = math.atan2(s*(3.3-E_.x), -4.4); oc = ((-1, -.7), (-.8, -1), (.8, -1), (1, -.7), (1, .7), (.8, 1), (-.8, 1), (-1, .7))
        with F.at(T(s*(E_.x-.35), E_.y-.02, E_.z-.1) @ RY(yaw) @ RX(-.03)):
            F.prism([(-.6, 1.5), (.6, 1.5), (.5, 4.2), (-.5, 4.2)], -.1, .1, 'grey'); [F.tube([(q*.64, .16, 1.4), (q*.52, .16, 4.2)], .09, 8, 'grey') for q in S2_]; F.lathe([(.34, -.3), (.34, .3)], 0, .36, 2.3, 'z', 22, 'smooth')
            F.loft([[(a*.27*w, .34+b*.24*w, c_) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for c_, w in ((-.5, 1.1), (1.5, .95), (3.9, .64), (4.0, .5))], 'dark', caps=True); F.ring(.3, .08, 0, .42, 4.2, 'x', 22, 8, 'dark')
            F.loft([[(a*w, .3+b*h, c_) for a, b in oc] for c_, w, h in ((-.95, .7, .34), (-.8, .9, .52), (-.3, .9, .52), (-.15, .7, .4))], 'dark', caps=True)
            for q in S2_: F.loft([[(q*x_+a*w, y_+b*h, c_) for a, b in oc] for x_, y_, c_, w, h in [(.62, .2, -.6, .18, .26), (.84, .2, .0, .17, .2), (.88, .2, .7, .13, .14), (.84, .2, 1.25, .03, .04)]], 'dark', caps=True)
    # the spare one hung at her stem's head, and the one in its pocket at her port quarter
    y = 5.7; z = L.z(L.stem((y+DR)*FEET))
    with F.at(T(0, y, z) @ Matrix.Scale(.78, 4)):
        F.loft([[(a*w, b*h, c) for a, b in oc] for c, w, h in ((.7, .6, .33), (.54, .76, .46), (.1, .76, .46), (-.1, .6, .37))], 'dark', caps=True); F.beam((0, 0, .3), (0, .95, .15), .24, .24, 'dark')
        for q in S2_: F.loft([[(q*x_+a*w, y_+b*h, c) for a, b in oc] for x_, y_, c, w, h in ((.72, 0, .3, .16, .34), (.9, -.04, -.5, .13, .27), (1.02, -.1, -1.3, .1, .17), (1.06, -.16, -2.0, .03, .05))], 'dark', caps=True)
    z = -115.6; v = 3.4; x = L.half(z, v)
    with F.at(T(x+.05, v, z) @ RY(pi/2+math.atan2(L.half(z+.6, v)-L.half(z-.6, v), 1.2))): F.beam((-1.4, 0, .16), (1.0, .2, .16), .2, .22, 'grey'); F.tube([(.75, .9, .16), (1.1, .55, .18), (1.15, .1, .18), (1.0, -.4, .18), (.55, -.75, .16)], .17, 9, 'grey'); F.lathe([(.42, -.05), (.52, .05), (.42, .14), (.3, .1), (0, .05)], -1.5, 0, 0, 'z', 22, 'grey')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def vent_(F, x, z, r=.42, h=1.05): F.lathe([(r*.8, 0), (r*.72, .1), (r*.72, h*.62), (r, h*.68), (r, h*.92), (r*.7, h), (0, h)], x, on(abs(x), z), z, 'y', 24, 'grey')
def post_(F, x, z, h=.95): F.lathe([(.38, .0), (.34, .1), (.34, h*.8), (.41, h*.88), (.41, h), (.3, h+.06), (0, h+.06)], x, on(abs(x), z), z, 'y', 22, 'dark')
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for s in S2_:
        chain(F, (s*3.1, 0, 100.8), (s*2.75, 0, 82.2)); chain(F, (s*2.1, 0, 81.6), (s*2.05, 0, 86.3)); capstan_(F, s*2.9, 81.1, 'red' if s > 0 else 'green'); x, z = s*2.05, 86.9; F.loft([[(x+a*k, on(2, z)+b*k_, c) for a, b in ((-.55, 0), (.55, 0), (.48, .36), (.2, .55), (-.2, .55), (-.48, .36))] for c, k, k_ in ((z+1.1, .3, .25), (z+.7, .85, .8), (z-.5, 1, 1), (z-.6, .95, .95))], 'grey', caps=True)
        F.lathe([(.55, 0), (.55, .1), (.4, .12), (0, .05)], s*3.1, on(3, 96.2), 96.2, 'y', 22, 'grey')
        for z in (84.0, 64.6): x = s*(ME(z)-1.1); [post_(F, x, z+e) for e in (-.72, .72)]
        for z in (94.1, 59.9): hn.fairlead(F, s, z)
        chain(F, (s*.45, 0, 115.0), (s*.5, 0, 110.6 if s > 0 else 109.2)); post_(F, 0, 101.5) if s > 0 else post_(F, 0, 100.1); F.lathe([(.5, 0), (.5, .05), (0, .05)], s*2.9, on(3, 81.1)+.96, 81.1, 'y', 24, 'smooth'); [F.box(w, h, l, s*x, on(x, z)+h/2-.02, z, .08, 'grey') for x, z, w, h, l in ((3.4, 71.6, 1.1, .95, 1.2), (4.7, 71.0, 1.0, .85, 1.1), (4.0, 72.7, 1.0, .8, .9), (1.0, 72.9, 1.8, .9, 1.0))]; vent_(F, s*1.9, 77.3, .34, .95); F.lathe([(.5, 0), (.5, .08), (0, .1)], s*7.2, on(7, 54.0), 54.0, 'y', 20, 'deck')
        q = [(s*(L.half(z, v)+.24), v, z) for z, v in [(z, L.sheer(z)-1.15) for z in [lerp(84.0, 69.5, i/10) for i in range(11)]]]; F.tube(q, .12, 10, 'grey'); [F.cube(.5, .12, .16, a-s*.15, b-.16, c, 'grey') for a, b, c in q[::2]]
        [ringbuoy(F, s*(ME(z)-.14), on(ME(z), z)+.62, z, 'x') for z in (87.2, 66.8)]
    house_2(F, 0, 90.6, 1.6, 2.5, .9); house_2(F, 0, 86.9, 1.6, 2.5, .9)
    q = [(ME(74.0)-.9, 74.0), (6.9, 75.7), (3.5, 77.3), (0, 78.8)]; q = q+[(-a, b) for a, b in q[:-1][::-1]]; top = lambda a, b: on(a, b)+1.2-.035*abs(a); F.wall(q, lambda a, b: on(a, b)-.05, top, .07); F.tube([(a, top(a, b), b) for a, b in q], .055, 6, 'grey'); F.tube([(a, on(a, b)+.03, b) for a, b in q], .05, 5, 'dark')
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.14, .38, .62, .86): x, z = lerp(a, c, t), lerp(b, d, t); F.side([(z-.05, on(x, z)), (z-.05, on(x, z)+1.0), (z-.9, on(x, z))], .05, x, mat='grey')
    z = 119.2; y = on(0, z); F.tube([(0, y, z), (0, 13.5, z+.65)], .065, 9, 'grey'); [F.rod((s*.7, on(.5, z-2.8), z-2.8), (0, y+2.5, z+.27), .045, 7, 'grey') for s in S2_]; F.lathe([(.09, 0), (.09, .08), (0, .13)], 0, 13.5, z+.65, 'y', 10, 'grey'); F.loft([[(a*w, on(0, 118.4)+y_, c) for a, y_ in ((-1, .0), (1, .0), (1, h), (.62, h), (.55, .16), (-.55, .16), (-.62, h), (-1, h))] for c, w, h in ((118.3, .34, .12), (118.8, .42, .26), (119.4, .38, .26), (119.6, .3, .16))], 'grey', caps=True)
    K_.lines(F, FR(42.5), FR(118.4), 1.9)


# ---- the rings under her turrets ---------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for z, y1 in TT: K_.barbette(A, FR(z), y1-.3, RB, RB+.05); A.lathe([(RB+.11, on(5.1, z)-.3), (RB+.11, on(5.1, z)+.2), (RB+.05, on(5.1, z)+.26)], 0, 0, z, 'y', 80, 'dark')
    for s in S2_:
        for x, z, _ in S15: g = on(x, z); A.lathe([(2.05, g-.14), (2.05, S15Y-.3), (2.18, S15Y-.18), (2.18, S15Y-.1), (0, S15Y-.1)], s*x, 0, z, 'y', 52, 'grey'); A.lathe([(2.1, g+.16), (2.1, g-.1)], s*x, 0, z, 'y', 52, 'dark')
        # the 5.5 cm twins' round tubs, each open toward her middle
        for x, z in S55: g = on(x, z); a = [lerp(-.95, pi+.95, i/44) for i in range(45)]; r = 2.55; x_ = lambda t: min(x+r*math.sin(t), ME(z)-.05); q = [(s*x_(t), z+r*math.cos(t)) for t in a]; plate_(A, q, g-.06, g+1.05, th=.07); A.lathe([(1.2, -.05), (1.2, .06), (1.1, .12), (0, .12)], s*x, g, z, 'y', 40, 'grey')
        x, z = TUBES; A.lathe([(1.5, -.1), (1.5, .06), (1.35, .12), (0, .12)], s*x, on(x, z), z, 'y', 48, 'grey')


# ---- along her side and aft --------------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((42.5, 5.6), (-13.6, -19.4), (-26.6, -33.8), (-42.2, -117.2)): K_.lines(F, FR(a), FR(b), 1.9)
    for s in S2_:
        for z in (39.6, 8.2, -58.4): hn.fairlead(F, s, z)
        reel(F, s*(ME(23.6)-1.5), on(12, 23.6), 23.6, .75, 1.1, 'x'); [ringbuoy(F, s*(ME(z)-.14), on(ME(z), z)+.62, z, 'x') for z in (34.6, 20.4, -28.4)]


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for s in S2_:
        ready(F, s*3.0, -81.0, 1.6, .95, 1.0, .2*s); ready(F, s*1.9, -86.2, 1.4, .95, .9, 1.3*s); vent_(F, s*2.6, -90.4, .55, 1.25); hn.fairlead(F, s, -102.0)
        for z in (-94.9, -79.6, -64.0): x = s*(ME(z)-1.1); [post_(F, x, z+e) for e in (-.72, .72)]
        for z in (-62.6, -89.5, -108.4): ringbuoy(F, s*(ME(z)-.14), on(ME(z), z)+.62, z, 'x')
        x = s*5.9; F.lathe([(.3, 0), (.3, .06), (.12, .14), (.1, .95), (.16, 1.0), (0, 1.05)], x, on(6, -86.6), -86.6, 'y', 16, 'grey'); up.aldis(F, x, on(6, -86.6)+.75, -86.6, s*2.2)
    house_2(F, 0, -94.2, 1.3, 2.4, .85); house_2(F, 0, -101.4, 1.25, 2.3, .8)
    z = -109.4; v = on(0, z); F.box(.95, .6, 2.1, 0, v+.28, z, .06, 'dark'); F.ring(.4, .04, 0, v+1.15, z+.7, 'y', 26, 6, 'dark'); F.rod((0, v+.5, z+.7), (0, v+1.15, z+.7), .05, 7, 'dark'); [F.rod((0, v+1.15, z+.7), (.4*math.cos(t), v+1.15, z+.7+.4*math.sin(t)), .025, 4, 'dark') for t in (0, pi/2, pi, 3*pi/2)]; chain(F, (0, 0, -110.8), (.3, 0, -115.2)); F.box(.5, .25, 1.6, .9, on(1, -114.0)+.1, -114.0, .08, 'grey')
    a = -118.0; y = on(0, a); F.tube([(0, y, a), (0, 12.7, -122.9)], .085, 9, 'grey'); [F.rod((s*1.2, on(1.0, a+2.6), a+2.6), (0, y+3.4, a-2.15), .05, 7, 'grey') for s in S2_]; F.lathe([(.11, 0), (.11, .1), (0, .16)], 0, 12.7, -122.9, 'y', 10, 'grey')
    o = [(ME(z)-.12, z) for z in (-117.2, -118.4, -119.2)]; lines_on(F, o+[(0, -119.75)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.6)


def rigging(out):
    w = P('Rigging'); out.append(w); zm, zf = up.ZM, 5.3
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    for q in S2_:
        e, b = Vector((q*5.5, 35.1, -39.78)), Vector((q*5.35, 35.2, -45.4)); top = Vector((q*.2, 39.5, zm))
        span(e, (q*4.6, TB+1.4, 11.0), .8); span(e*.55+Vector((0, 35.1*.45, -39.78*.45)), (q*3.0, TB+1.4, 11.0), .8); span(b, (q*2.4, 22.4, -8.0), .6); span((q*.2, 46.5, zm), (q*.15, 37.8, zf), .7)
        w.rod(tuple(top), tuple(e), .012, 3, 'rail'); w.rod(tuple(top+Vector((0, .6, 0))), tuple(b), .012, 3, 'rail'); w.rod(tuple(e), tuple(b), .01, 3, 'rail')
        for t, f in ((.95, 3.3), (.6, 2.6)): w.rod((q*5.6*t, 34.6, -39.78), (q*f, up.MA+1.1, -38.4), .01, 3, 'rail'); w.rod((q*5.4*t, 34.65, lerp(zm, -45.48, t)), (q*f*.9, up.MA+1.1, -42.2), .01, 3, 'rail')
        w.rod((q*.15, 33.6, zf), (q*6.0, 23.05, 6.2), .012, 3, 'rail')
    w.rod((0, 20.5, -45.1), (0, 25.6, zm-.3), .012, 3, 'rail')


PARTS = [underwater, sides, forecastle, barbettes, up.low_house, up.block, up.tower_, up.funnel, up.boats, up.cranes, up.hangar, up.mainmast, up.after_house, up.deckgear, waist, quarterdeck, rigging]
