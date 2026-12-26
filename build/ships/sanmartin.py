"""Steel Currents: Naval Battles. ARA San Martín, the light cruiser the Armada Argentina might
have bought from the United States in 1946: ten 6-inch in two triples and two twins, the twins
superfiring, nine quadruple Bofors, eight twin Oerlikons, two funnels, a catapult and the
crane at her stern.

Never built. Her hull is the Navy's own light cruiser's grown to two hundred metres
(sanmartin_lines.py), and her upperworks are laid out for the game in the manner of the last
American cruisers: an enclosed pilothouse with windows all round it, an open bridge over that,
her main battery's director on its tube above, and no 5-inch guns at all, their place given to
Bofors. What she shares with the Fargo (her forecastle's gear, her quarterdeck, what hangs
under her) is drawn by the Fargo's own functions on this hull. Frames, feet, as there."""
import re, os
from common import *
from hullform import FT
from sanmartin_lines import L, STATIONS, STERN
from parts import onside, anchor, bilge_keel, rudder
import usn_cruiser as us
from usn_cruiser import *
from decks import *
from decks import nose_ as nose

Z, y = L.z, L.y
P.port_seg = 12
CAM = .022
K_ = Deck(L, CAM); MD, ME, at_edge = K_.MD, K_.ME, K_.at_edge
L1, L2, L3, L4, L5 = (y(h) for h in (50.8, 58.3, 66.2, 74.6, 83.0))                 # her deckhouse's roof, the next, her bridge deck, the open bridge, the lookouts' over it
A3, A4 = y(66.2), y(73.6)                                                          # aft: the control platform, the light directors' tubs
DF, DA = y(94.0), y(84.0)                                                          # her two directors' roller paths
QV = (y(57.2), y(52.4), y(52.4), y(57.2))                                          # floors of her quads a side


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))


KINDS = {k: us.KINDS[k] for k in ('t152c3', 't152c2', 'aa4', 'aa1t')}
TT = [(27.4, y(47.0)), (37.4, y(53.1)), (111.4, y(51.3)), (120.8, y(46.4))]
QB = (2.9, 1.0)                                                                    # the quad in her eyes: its frame, its floor over her deck
Q_ = [(21.5, 57.0, 1.0), (21.5, 67.0, pi/2), (21.5, 88.6, pi/2), (21.5, 98.6, 2.0)]; QR = 8.7
OT = [(17.4, 47.6, .7, None), (15.4, 82.2, pi/2, L1), (17.0, 105.6, 2.2, None), (13.4, 147.6, 2.7, None)]
low = lambda w, f: MD(w*FT, Z(f))
SEATS = [('t152c2' if i in (1, 2) else 't152c3', f'Turret_{i+1}', 0, v, Z(f), 0 if i < 2 else pi) for i, (f, v) in enumerate(TT)]
SEATS.append(('aa4', 'Bofors_Bow', 0, MD(0, Z(QB[0]))+QB[1]+.02, Z(QB[0]), 0))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, ((w, f, a), v) in enumerate(zip(Q_, QV)): SEATS.append(('aa4', f'Bofors_{s}{i+1}', sg*w*FT, v+.02, Z(f), sg*a))
    for i, (w, f, a, v) in enumerate(OT): SEATS.append(('aa1t', f'Oerlikon_{s}{i+1}', sg*w*FT, (low(w, f) if v is None else v)+.03, Z(f), sg*a))

SHEET = {'main': ['t152c3', 't152c2'], 'sec': [], 'aa': [
    ('aa4', '40 mm Bofors quad', 40, .26, 3400, 'quad', (-.26, 1.57), ['Her nine quadruple 40 mm Bofors: one in her eyes, four a side on towers abreast her upperworks.']),
    ('aa1t', '20 mm Oerlikon twin', 20, .1, 1800, 'oer2', (-.17, 1.48), ['And her eight twin 20 mm Oerlikons.'])]}
FIT = dict(seed=1816, dense=1.4, bridges=('Bridge', 'After_Control'))
VIEWS = {'bow': ((68, 26, 148), (0, 6, 22), 32), 'quarter': ((-70, 28, -148), (0, 6, -22), 32), 'port': ((262, 14, 0), (0, 9, 0), 44), 'stbd': ((-262, 14, 0), (0, 9, 0), 44), 'top': ((0, 270, 0), (0, 0, .01), 43),
         'bridge': ((28, 24, 52), (0, 14, 14), 36), 'bridgeaft': ((-30, 28, -10), (0, 14, 10), 40), 'house': ((13, 19, 38), (0, 15, 16), 44), 'fcsl': ((18, 18, 104), (0, 7, 72), 40), 'waist': ((34, 20, -34), (0, 9, -8), 42), 'waist2': ((-34, 18, 18), (0, 9, -4), 44),
         'after': ((26, 24, -62), (0, 11, -26), 38), 'quarterdeck': ((-26, 26, -96), (0, 6, -62), 42), 'stern': ((22, 16, -124), (0, 6, -90), 38), 'under': ((36, -14, -120), (0, -3, -70), 34), 'mast': ((28, 34, 34), (0, 27, 6), 40),
         'bow2': ((14, 13, 114), (0, 6, 92), 36), 'funnels': ((36, 24, 4), (0, 15, -6), 40)}
LAMPS = []                                                                         # where her big searchlights stand: x, y, z, the bearing each looks along


def _fargo(name, *subs):
    """One of the Fargo's own functions, on this hull: `subs`, what differs."""
    t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fargo.py')).read(); s = re.search(r'^def '+name+r'\(.*?(?=^\S|\Z)', t, re.S | re.M).group(0)
    for a, b in subs: assert a in s, (name, a); s = s.replace(a, b)
    exec(compile(s, f'fargo.py: {name}', 'exec'), globals())


_fargo('underwater')
_fargo('ring_tub')
_fargo('sides', ("N_ = P('Hull_Number')", "return; N_ = P('Hull_Number')"))
_fargo('forecastle', ('((OE[0], 1.3, D(96)), (OE[1], 1.45, D(80)))', '()'), ('K_.barbette(F, 27.0, TT[0][1], 9.0*FT); K_.barbette(F, 37.0, TT[1][1], 9.0*FT, 9.5*FT)', 'K_.barbette(F, TT[0][0], TT[0][1], 9.0*FT); K_.barbette(F, TT[1][0], TT[1][1], 8.0*FT, 8.2*FT)'))
_fargo('quarterdeck', ('K_.barbette(F, 111.4, TT[2][1], 9.0*FT, 9.5*FT); K_.barbette(F, 120.5, TT[3][1], 9.0*FT)', 'K_.barbette(F, TT[2][0], TT[2][1], 8.0*FT, 8.2*FT); K_.barbette(F, TT[3][0], TT[3][1], 9.0*FT)'),
       ('x, z = sg*20.7*FT, Z(134.4); v = MD(x, z); F.lathe(', 'x, z = sg*20.7*FT, Z(134.4); v = MD(x, z); (F.lathe if sg > 0 else (lambda *a: None))('), ('F.bolts(28, 1.68, x, v+.1, z, r=.03)', 'sg > 0 and F.bolts(28, 1.68, x, v+.1, z, r=.03)'),
       ('x, z = sg*OE[3][0]*FT, Z(OE[3][1]); oerlikon_seat(F, x, MD(x, z), z); g = D(70); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); ring_tub(F, x, z, 1.45, a0, g); x, z = sg*OE[4][0]*FT, Z(OE[4][1]); oerlikon_seat(F, x, MD(x, z), z); ring_tub(F, x, z, 1.4, a0, g)', 'pass'),
       ('hatch(F, sg*12.6*FT, MD(3.8, Z(113.4))', 'hatch(F, sg*14.6*FT, MD(4.2, Z(113.4))'))


def build():
    out = []; LAMPS.clear(); H = P('Hull'); L.shell(H, STATIONS, STERN, rows=30, camber=CAM, paint=lambda z: 'wood' if Z(125.9) < z < Z(22.9) else 'deck'); H.crease = 40; out.append(H)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t152c3': 30, 't152c2': 30})


def level(p, half, y0, y1, ports_=(), doors_=(), vp=1.35, **k):
    """A storey: its walls, its roof; scuttles [(corner, places along the wall from it)] and doors the same, on both sides of her."""
    q = O(half); house(p, M(half), y0, y1-.02, lip=.03, **k)
    for i, ts in ports_: ports(p, q[i], q[i+1], y0+vp, ts, .17)
    for i, ts in doors_: doors(p, q[i], q[i+1], y0+.15, ts, .7, 1.62)
    return q


def windows(p, pts, v, w=.78, h=.74):
    """A pilothouse's row of square windows along a wall that turns: each in its frame, a hood over it, a wiper on it."""
    d = [0.0]
    for a, b in zip(pts, pts[1:]): d.append(d[-1]+math.dist(a, b))
    n = int(d[-1]/(w+.14)); s = d[-1]/n
    for k in range(n):
        t = (k+.5)*s; i = next(i for i in range(len(pts)-1) if t <= d[i+1]+1e-9); a, b = pts[i], pts[i+1]; x, z, yaw = wallspot(a, b, (t-d[i])/(d[i+1]-d[i]))
        with p.at(T(x, v, z) @ RY(yaw)):
            p.cube(w+.1, h+.12, .05, 0, 0, .02, 'grey'); p.cube(w-.04, h-.02, .03, 0, 0, .04, 'glass'); p.cube(w+.16, .05, .2, 0, h/2+.1, .1, 'grey'); p.cube(w+.1, .05, .09, 0, -h/2-.08, .05, 'grey')
            if k % 2: p.beam((-.2, h/2-.02, .062), (.08, -h/2+.14, .062), .018, .014, 'dark')
            else: p.lathe([(.2, 0), (.2, .02), (.17, .03), (0, .03)], 0, .02, .05, 'z', 16, 'glass'); p.ring(.2, .016, 0, .02, .066, 'z', 16, 5, 'grey')


def dress(p, half, y0, y1, holes=(), every=1.9):
    """What a bulwark's plating shows outside: its butt straps, the angle along its foot, the grab rail under its coping, a scupper at each deck corner."""
    for pts in runs(M(half), holes):
        o = outset(pts, .035); carry = every*.4
        p.tube([(x, y0+.17, z) for x, z in o], .016, 4, 'grey'); p.tube([(x, y1-.17, z) for x, z in outset(pts, .1)], .016, 5, 'rail'); k = 0
        for (ax, az), (bx, bz) in zip(o, o[1:]):
            l = math.dist((ax, az), (bx, bz)); t = carry
            while t < l:
                x, z = lerp(ax, bx, t/l), lerp(az, bz, t/l); w = math.atan2(bz-az, -(bx-ax))
                with p.at(T(x, 0, z) @ RY(w)):
                    p.cube(.075, y1-y0-.1, .014, 0, (y0+y1)/2, 0, 'grey'); p.beam((.12, y1-.17, -.02), (.12, y1-.17, .075), .03, .03, 'grey')
                    if k % 2: p.cube(.2, .09, .02, .5, y0+.27, -.008, 'dark')
                t += every; k += 1
            carry = t-l


def deflector(p, pts, v, h=.34, out=.3):
    """A venturi along a bridge screen's top: a slatted lip stood off it on knees, that throws the wind up over the watch."""
    a = outset(pts, .07); b = outset(pts, out)
    n = len(a); V = [(x, v-h, z) for x, z in a]+[(x, v+.05, z) for x, z in b]; W = [(x*.997, w+.02, z-.02) for x, w, z in V]
    p.add(V, [(i, n+i, n+i+1, i+1) for i in range(n-1)], 'grey'); p.add(W, [(i+1, n+i+1, n+i, i) for i in range(n-1)], 'grey'); p.tube([(x, v+.055, z) for x, z in b], .025, 5, 'grey')
    for (x, z), (X_, Z_) in zip(a, b): p.beam((x, v-.12, z), (X_, v+.03, Z_), .03, .05, 'grey')


# ---- the quad in her eyes ----------------------------------------------------------------------------------
def eyes(out):
    F = P('Bow_Tub'); out.append(F); z = Z(QB[0]); v = MD(0, z)+QB[1]; r = QR*FT
    F.lathe([(1.5, -QB[1]-.25), (1.5, -.62), (r-.03, -.12), (r-.03, 0), (0, 0)], 0, v, z, 'y', 44, 'grey'); F.lathe([(r-.05, .004), (0, .004)], 0, v, z, 'y', 44, 'deck'); g = D(38); a0, a1 = g/2, 2*pi-g/2
    shield(F, ring_of(0, z, r, a0, a1, 40), v-.05, v+1.14, every=1.45); lockers(F, 0, v, z, r, 10, a0+.4, a1-.4)
    for k in range(8): a = 2*pi*(k+.5)/8; F.push(T(0, 0, z) @ RY(a)); F.side([(1.49, v-.14), (r-.2, v-.14), (r-.2, v-.2), (1.49, v-.75)], .05, 0, mat='grey'); F.pop()
    F.stairs((0, MD(0, z-r-1.0), z-r-.85), (0, v, z-r+.02), .66)
    for sg in (1, -1): x, zz = sg*2.7, Z(6.2); ready_box(F, x, MD(x, zz), zz, 1.1, .8, .5, sg*pi/2)
    for (w, f, a, h), R, gg in ((OT[0], 1.6, D(80)),):
        for sg in (1, -1):
            x, z = sg*w*FT, Z(f); oerlikon_seat(F, x, MD(x, z), z); a0 = (-pi/2+gg/2 if sg > 0 else pi/2+gg/2); ring_tub(F, x, z, R, a0, gg)


# ---- her deckhouses ----------------------------------------------------------------------------------------------
HD = nose(10.4, 100.6, 104.2)[::-1]+[(10.4, 100.4), (10.4, 81.0), (12.6, 79.8), (12.6, 48.2), (10.2, 47.0)]+nose(10.2, 46.8, 44.2)
D1 = nose(11.4, 100.6, 104.7)[::-1]+[(11.4, 100.4), (11.4, 81.4), (13.8, 80.2), (13.8, 47.9), (11.2, 46.6)]+nose(11.2, 46.4, 43.7)
H1 = [(9.0, 70.4), (9.0, 54.4)]+nose(9.0, 54.2, 50.6)
D2 = [(10.6, 71.0), (10.6, 54.6)]+nose(10.6, 54.3, 50.0)
H1A = [(7.6, 100.4), (7.6, 89.4)]
D2A = [(8.8, 101.0), (8.8, 88.9)]


def hatch_(p, x, v, z, w, l):
    """A small hatch: its coaming, its cover with two dogs and a wheel."""
    p.box(w, .3, l, x, v+.15, z, .03, 'grey'); p.box(w+.08, .06, l+.08, x, v+.34, z, .02, 'grey'); p.handwheel(.14, x, v+.42, z, ax='y', mat='grey', knob=False); [p.box(.1, .08, .12, x+a*(w/2+.02), v+.32, z+b*l*.3, .01, 'dark') for a in (-1, 1) for b in (-1, 1)]


def houses(out):
    A = P('Deckhouse_Main'); out.append(A); K_.block(A, HD, L1-.02); deck_plate(A, M(D1), L1, .12); q = O(HD); v = L1-.95
    k = next(j for j, h in enumerate(HD) if h == (10.4, 100.4)); a, b, c, d = q[k], q[k+1], q[k+2], q[k+3]
    ports(A, a, b, v, (.05, .15, .33, .44, .56, .74, .92), .17); doors(A, a, b, MD(3, Z(92))+.22, (.24, .65, .84), .74, 1.62); ports(A, b, c, v, (.5,), .16)
    ports(A, c, d, v, (.04, .1, .22, .28, .34, .46, .52, .64, .7, .76, .88, .95), .17); doors(A, c, d, MD(3.8, Z(64))+.22, (.16, .4, .58, .82), .74, 1.62)
    [ports(A, q[j], q[j+1], v, (.5,), .16) for j in (2, 4, 6, k+5, k+7, k+9)]; A.door(0, MD(0, Z(104.2))+.24, Z(104.2)+.01, 'z-', .7, 1.55); A.door(0, MD(0, Z(44.2))+.24, Z(44.2)-.01, 'z+', .7, 1.55)
    qh = [(sg*w*FT, Z(f), (QR+.2)*FT) for sg in (1, -1) for w, f, _ in Q_]; ot = [(sg*OT[1][0]*FT, Z(OT[1][1]), 1.75) for sg in (1, -1)]
    rails(A, [(x*.985, z) for x, z in M(D1)], L1, holes=qh+ot+[(sg*13.6*FT, Z(74.2), .8) for sg in (1, -1)]+[(sg*11.2*FT, Z(103.2), .8) for sg in (1, -1)], every=1.7)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        A.stairs((sg*15.1*FT, MD(4.6, Z(77.0)), Z(77.0)), (sg*15.1*FT, L1, Z(74.6)), .72); deck_plate(A, [(sg*x*FT, Z(f)) for x, f in ((13.7, 74.65), (16.5, 74.65), (16.5, 73.6), (13.7, 73.6))][::sg], L1+.035, .07); lines_on(A, [(sg*16.4*FT, Z(74.6)), (sg*16.4*FT, Z(73.65)), (sg*13.9*FT, Z(73.65))], L1+.03, every=1.2)
        A.rungs(sg*10.4*FT, MD(3, Z(99.0))+.3, L1+.1, Z(99.8), X, .42, .33, .11); A.rungs(sg*12.6*FT, MD(3.8, Z(49.4))+.3, L1+.1, Z(49.2), X, .42, .33, .11)
        raft_rack(A, sg*12.7*FT, MD(3.9, Z(62.0)), Z(62.0), sg*pi/2, 1.2, 1.4, 2.4); raft_rack(A, sg*10.5*FT, MD(3.2, Z(93.6)), Z(93.6), sg*pi/2, 1.2, 1.4, 2.4)
        for f, w, r, hh in ((51.6, 21.0, .36, 1.0), (62.0, 25.6, .4, 1.05), (72.0, 20.4, .42, 1.1), (84.6, 17.0, .4, 1.05), (93.6, 21.6, .36, 1.0), (103.0, 17.6, .5, 1.2)): mushroom(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        for f, w, l, hh in ((71.0, 15.4, 1.5, 1.0), (79.2, 15.2, 1.6, 1.1), (92.0, 24.6, 1.3, .95)): z = Z(f); A.locker(sg*w*FT, MD(w*FT, z), z, l, hh, .6, pi/2, 'grey')
        hosereel(A, sg*13.6*FT, MD(4.1, Z(52.6)), Z(52.6), sg*pi/2, .42, .7); hosereel(A, sg*11.4*FT, MD(3.4, Z(84.4)), Z(85.6), sg*pi/2, .4, .6)
        ready_box(A, sg*12.6*FT, L1, Z(61.8), 1.4, .95, .6, sg*pi/2); ready_box(A, sg*10.2*FT, L1, Z(93.6), 1.4, .95, .5, sg*pi/2); vent_goose(A, sg*12.2*FT, L1, Z(78.4), .85, .13, pi)
        # what stands on its open roof, ahead of her bridge and abaft her after control
        for f, w, r, hh in ((46.0, 5.2, .32, .8), (48.8, 11.6, .34, .85), (102.6, 4.6, .32, .8)): mushroom(A, sg*w*FT, L1, Z(f), r, hh)
        hosereel(A, sg*11.8*FT, L1, Z(51.4), sg*pi/2, .38, .6); us.raft_flat(A, sg*8.4*FT, L1+.2, Z(47.4), 1.3, 2.2, .15); A.locker(sg*3.6*FT, L1, Z(49.4), 1.2, .75, .5, 0, 'grey'); hatch_(A, sg*2.4*FT, L1, Z(47.0), .85, 1.15); A.locker(sg*7.4*FT, L1, Z(102.0), 1.0, .7, .45, sg*pi/2, 'grey')
        # the twin Oerlikons amidships, on tubs built out from her deckhouse
        w, f, a, h = OT[1]; x, z = sg*w*FT, Z(f); r = 1.55; g = D(74); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); tub(A, x, L1+.03, z, r, 1.14, a0, a0+2*pi-g, 28, .11); b = MD(x, z)-L1-.05; A.lathe([(r*.98, -.08), (.62, -.85), (.52, -1.1), (.52, b+.3), (.72, b), (0, b)], x, L1, z, 'y', 26, 'grey'); oerlikon_seat(A, x, L1+.03, z); A.push(T(x, 0, z) @ RY(sg*pi/2)); A.rungs(0, MD(x, z)+.3, L1-.5, .53, 'z+', .4, .33, .1); A.pop()
        for w, f, a, h in OT[2:]: x, z = sg*w*FT, Z(f); oerlikon_seat(A, x, MD(x, z), z); ring_tub(A, x, z, 1.55 if f < 120 else 1.42, a0, g)
        ready_box(A, sg*20.6*FT, MD(6, Z(104.0)), Z(104.0), 1.2, .85, .5, sg*pi/2)
    B = P('Deckhouse_First'); out.append(B)
    q = level(B, H1, L1, L2, ((0, (.06, .14, .3, .46, .54, .7, .86, .94)), (3, (.5,)), (5, (.5,)), (7, (.5,)), (9, (.5,))), ((0, (.22, .62)),)); deck_plate(B, M(D2), L2, .1)
    level(B, H1A, L1, L2, ((0, (.08, .3, .42, .68, .92)),), ((0, (.19, .55, .8)),)); deck_plate(B, M(D2A), L2, .1); [B.port(s*1.4, L1+1.35, Z(100.4)-.005, 'z-', .16) for s in (-1, 1)]; B.door(0, L1+.15, Z(100.4), 'z-', .66, 1.55); B.door(1.0, L1+.15, Z(89.4), 'z+', .66, 1.55); B.port(-1.0, L1+1.35, Z(89.4)+.005, 'z+', .16)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for f in (69.4, 66.0, 62.4, 58.8, 55.6): bracket(B, (sg*9.0*FT, Z(f)), (sg*10.5*FT, Z(f)), L2-.1, .55, .05)
        for f in (99.6, 96.0, 92.6, 90.0): bracket(B, (sg*7.6*FT, Z(f)), (sg*8.7*FT, Z(f)), L2-.1, .5, .05)
        B.rungs(sg*7.6*FT, L1+.3, L2+.1, Z(97.6), X, .42, .33, .11); B.stairs((sg*8.0*FT, L1, Z(73.4)), (sg*8.0*FT, L2, Z(71.0)), .66)
        B.box(.42, .9, 1.5, sg*(9.0*FT+.22), L1+.95, Z(57.4), .04, 'grey'); [B.cube(.02, .06, 1.3, sg*(9.0*FT+.44), L1+.62+.15*k, Z(57.4), 'dark') for k in range(5)]
        # the light directors amidships, each in its tub on a post beside her after house
        x, z, v_ = sg*13.2*FT, Z(94.0), y(60.6); r = 4.6*FT; g = D(70); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); tub(B, x, v_, z, r, 1.1, a0, a0+2*pi-g, 26, .1); mk51(B, x, v_, z, sg*pi/2); b = MD(x, z)-v_-.05; B.lathe([(r*.98, -.08), (.5, -1.4), (.36, -1.7), (.36, b+.5), (.7, b), (0, b)], x, v_, z, 'y', 26, 'grey'); B.beam((x-sg*r*.9, v_-.12, z), (sg*8.6*FT, L2-.02, z), .5, .06, 'grey')
        mushroom(B, sg*8.6*FT, L2, Z(69.6), .3, .8); lookout(B, sg*9.6*FT, L2, Z(61.6), sg*pi/2); lookout(B, sg*9.6*FT, L2, Z(64.6), sg*pi/2)
    rails(B, [(x*.985, z) for x, z in M(D2)], L2, holes=[(sg*8.0*FT, Z(70.9), .8) for sg in (1, -1)], every=1.6); rails(B, [(x*.985, z) for x, z in M(D2A)], L2, holes=[(sg*8.6*FT, Z(97.6), .5) for sg in (1, -1)], every=1.6)


# ---- her bridge -------------------------------------------------------------------------------------------------------
H2 = [(7.8, 67.6), (7.8, 55.6)]+nose(7.8, 55.4, 52.2)
D3 = [(9.0, 68.6), (9.0, 65.8), (15.6, 64.6), (15.6, 60.6), (9.6, 58.4), (9.6, 55.8)]+nose(9.6, 55.5, 50.9)
PH = [(7.6, 66.8), (7.6, 57.4)]+nose(7.6, 57.2, 54.2, 7)
D4 = [(8.8, 67.6), (8.8, 57.6)]+nose(8.8, 57.3, 53.5)
H4 = [(5.6, 66.6), (5.6, 61.0)]+nose(5.6, 60.8, 59.0)
D5 = [(6.6, 67.2), (7.6, 66.0), (7.6, 61.0)]+nose(7.6, 60.7, 58.0)


def bridge(out):
    B = P('Bridge'); out.append(B)
    level(B, H2, L2, L3, ((0, (.08, .2, .4, .52, .72, .92)), (3, (.5,)), (5, (.5,)), (7, (.5,)), (9, (.5,))), ((0, (.3, .62)),)); deck_plate(B, M(D3), L3, .12)
    # the conning station's sight slits under her bridge deck
    for a in [D(20*k) for k in range(-4, 5)]:
        with B.at(T(0, L3-.72, Z(55.4)) @ RY(a)): R = 1/math.hypot(math.sin(a)/(7.8*FT), math.cos(a)/(Z(52.2)-Z(55.4))); B.box(.5, .17, .06, 0, 0, R+.02, .015, 'grey'); B.cube(.38, .08, .03, 0, 0, R+.05, 'black')
    shields(B, M(D3), L3-.12, L3+1.24, holes=[(0, Z(69.6), 9.4*FT)], every=1.3); dress(B, D3, L3-.12, L3+1.24, [(0, Z(69.6), 9.4*FT)]); f_ = O(D3)[5:]; deflector(B, f_+[(-x, z) for x, z in f_[::-1] if x > 1e-6], L3+1.24)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for f, a, b, h in ((64.0, 7.8, 15.3, 1.5), (62.4, 7.8, 15.3, 1.5), (60.9, 7.8, 15.3, 1.5), (57.6, 7.8, 9.4, .6), (55.9, 7.8, 9.4, .6)): bracket(B, (sg*a*FT, Z(f)), (sg*b*FT, Z(f)), L3-.12, h, .06)
        pelorus(B, sg*13.6*FT, L3, Z(61.6)); signal12(B, sg*14.4*FT, L3, Z(64.0), sg*pi/2); lookout(B, sg*11.6*FT, L3, Z(61.4), sg*1.2); mk51(B, sg*11.6*FT, L3, Z(63.9), sg*pi/2)
        s = sg*(15.6*FT+.12); B.box(.24, .3, .55, s, L3+.6, Z(62.6), .02, 'dark'); B.lathe([(.08, 0), (.08, .16), (0, .2)], s+sg*.02, L3+.52, Z(62.6)+.22, 'y', 12, 'glass'); B.rungs(sg*7.8*FT, L2+.3, L3+.1, Z(66.8), X, .42, .33, .11)
        ready_box(B, sg*8.6*FT, L3, Z(57.4), .8, .8, .4, sg*pi/2)
    # her pilothouse: windows round its face and along its sides to her wings, its roof the open bridge's deck
    p = level(B, PH, L3, L4, ((0, (.06, .16)),), ((0, (.27, .5)),)); s_ = [(lerp(p[0][0], p[1][0], t), lerp(p[0][1], p[1][1], t)) for t in (.62, 1)]+p[2:]; windows(B, s_+[(-x, z) for x, z in reversed(s_[:-1])], L3+1.62)
    B.tube([(x*1.004, L3+1.02, z) for x, z in M(PH)], .03, 5, 'grey', closed=True)
    # the open bridge over it: its screen with the glass wind shield along its top, its chart table, its conning gear
    o = M(D4); deck_plate(B, o, L4, .12); shields(B, o, L4-.12, L4+1.24, holes=[(0, Z(67.8), 8.0*FT)], every=1.2); dress(B, D4, L4-.12, L4+1.24, [(0, Z(67.8), 8.0*FT)]); c = O(D4)[1:]; c = c+[(-x, z) for x, z in c[::-1] if x > 1e-6]; hood = outset(c, .2)
    B.wall(hood, L4+.9, L4+1.68, .025); B.tube([(x, L4+1.68, z) for x, z in hood], .032, 5, 'grey'); B.tube([(x, L4+.9, z) for x, z in hood], .025, 5, 'grey')
    for (x, z), (X_, Z_) in zip(c, hood): B.tube([(X_, L4+.9, Z_), (X_, L4+1.68, Z_)], .03, 6, 'grey'); B.beam((x, L4+1.22, z), (X_, L4+1.26, Z_), .03, .06, 'grey')
    level(B, H4, L4, L5, ((0, (.12, .8)), (3, (.5,)), (5, (.5,)), (7, (.5,)), (9, (.5,))), ((0, (.45,)),), 1.5); deck_plate(B, M(D5), L5, .1); shields(B, M(D5), L5-.1, L5+1.2, holes=[(0, Z(68.0), 6.2*FT)], every=1.2); dress(B, D5, L5-.1, L5+1.2, [(0, Z(68.0), 6.2*FT)]); f_ = O(D5)[2:]; deflector(B, f_+[(-x, z) for x, z in f_[::-1] if x > 1e-6], L5+1.2)
    # the after faces of her storeys: doors, scuttles, their ladders, the lines across the open ends of her decks, her signalmen's flag bags and lockers
    for v, w, f, e, fe, k in ((L2, 7.8, 67.6, 10.2, 70.8, 1), (L3, 7.6, 66.8, 8.6, 68.5, 0), (L4, 5.6, 66.6, 8.4, 67.5, 0)):
        B.door(-.9, v+.15, Z(f), 'z-', .66, 1.6); B.port(.1, v+1.4, Z(f)-.005, 'z-', .16); B.port(1.35 if w > 6 else 1.2, v+1.4, Z(f)-.005, 'z-', .16)
        if not k: lines_on(B, [(-e*FT, Z(fe)), (e*FT, Z(fe))], v, every=1.3)
        B.box(.34, .5, .16, .72, v+1.15, Z(f)-.1, .02, 'grey'); B.tube([(.72, v+1.4, Z(f)-.08), (.72, v+2.25, Z(f)-.08)], .022, 5, 'grey'); B.tube([(-1.45, v+.05, Z(f)-.07), (-1.45, v+2.2, Z(f)-.07)], .06, 8, 'grey')
    lines_on(B, [(-6.4*FT, Z(67.1)), (6.4*FT, Z(67.1))], L5, every=1.3)
    for sg in (1, -1): B.push(T(sg*1.75, 0, 0)); flagbag(B, 0, L3, Z(67.7), 1.25); B.pop(); B.locker(sg*2.0, L4, Z(67.05), .9, .7, .4, 0, 'grey')
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for f in (66.4, 63.0, 59.6): bracket(B, (sg*7.6*FT, Z(f)), (sg*8.7*FT, Z(f)), L4-.12, .55, .05)
        for f in (65.8, 63.4, 61.2): bracket(B, (sg*5.6*FT, Z(f)), (sg*7.4*FT, Z(f)), L5-.1, .6, .05)
        lookout(B, sg*7.4*FT, L4, Z(62.4), sg*pi/2); lookout(B, sg*7.4*FT, L4, Z(60.0), sg*1.2); signal12(B, sg*7.4*FT, L4, Z(65.0), sg*pi/2); pelorus(B, sg*5.6*FT, L4, Z(57.2)); B.rungs(sg*7.6*FT, L3+.3, L4+.1, Z(66.2), X, .42, .33, .11); B.rungs(sg*5.6*FT, L4+.3, L5+.1, Z(65.9), X, .42, .33, .11)
        lookout(B, sg*6.2*FT, L5, Z(63.4), sg*1.7); lookout(B, sg*6.0*FT, L5, Z(60.6), sg*.8); B.box(.46, .42, .26, sg*1.25, L4+.98, Z(53.9)-.35, .02, 'grey')
        whip9(B, sg*7.2*FT, L5+1.2, Z(66.0), 5.0)
        B.tube([(sg*.55, L4+.05, Z(56.4)), (sg*.55, L4+1.05, Z(56.4)), (sg*.55, L4+1.2, Z(56.4)-.14)], .05, 8, 'brass'); B.lathe([(.05, 0), (.11, .1), (.09, .1), (0, .04)], sg*.55, L4+1.17, Z(56.4)-.12, 'y', 12, 'brass')
    B.box(.46, .42, .24, 0, L4+.98, Z(53.7)-.32, .02, 'grey'); B.box(1.3, 1.0, .6, 0, L4+.5, Z(58.0), .04, 'grey'); B.box(1.4, .05, .7, 0, L4+1.03, Z(58.0), .015, 'grey', RX(-.12))
    B.lathe([(.22, 0), (.22, .05), (.16, .1), (.15, .95), (.25, 1.05), (.27, 1.2), (.17, 1.38), (0, 1.42)], 0, L4, Z(55.7), 'y', 20, 'grey')
    for s in (-1, 1): B.lathe([(0, -.13), (.1, -.09), (.13, 0), (.1, .09), (0, .13)], s*.37, L4+1.12, Z(55.7), 'y', 12, 'dark')
    # her main battery's fore director on its tube, over everything
    z = Z(62.6); tube_house(B, z, L5, DF, 4.05*FT, rings=(L5+1.4,), door=2.7, rungs=-1.9, ports_=((1.2, L5+1.9), (-1.2, L5+1.9))); mk34(B, 0, DF, z)


# ---- her masts ------------------------------------------------------------------------------------------------------------------
YF, YM = y(127.0), y(121.0); ZF, ZM = Z(69.3), Z(88.0); RF, RM = .02, .06


_fargo('foremast', ('(L3, ZF)', '(L2, ZF)'))
_fargo('mainmast', ('(A3, ZM)', '(L1, ZM)'))


# ---- her funnels ----------------------------------------------------------------------------------------------------------
FN = (74.7, 84.5); HL, HW, RK = 2.75, 1.72, .07; FT_ = (y(99.4), y(97.0))              # their frames, their half length and breadth, their rake, their lips


def funnels(out):
    A = P('Funnels'); out.append(A); n = 48; O_ = oval(HW, HL, n, .24); k0, k1 = L1, y(60.6)
    for i, (f, top) in enumerate(zip(FN, FT_)):
        z0 = Z(f); lo = M([(5.0, f+2.75), (6.9, f+2.2), (6.9, f-2.2), (5.0, f-2.75)]); zc = lambda v: z0-RK*(v-k1); u = O([(6.9, f+2.2), (6.9, f-2.2)])
        A.prism(lo, k0-.02, k1, 'grey', top=False, bottom=False)
        for v in (k0+.05, k1-.02): A.tube([(x*1.003, v, z) for x, z in lo], .035, 5, 'grey', closed=True)
        intake(A, u[0], u[1], k0+1.0, k1-.45, 4, 2); A.rungs(6.9*FT, k0+.2, k1+.1, z0-2.5, 'x+', .42, .33, .11)
        ring = lambda k, v, d=0.0: [(x*(k+d/HW), v, zc(v)+q*(k+d/HL)) for x, q in O_]; ys = top-1.75; E = [(x, z) for x, z in lo]
        A.prism(lo, k1-.02, k1, 'grey', bottom=False); A.loft([ring(1.16, k1-.01), ring(1.1, k1+.14), ring(1.02, k1+.5), ring(1, k1+.9), ring(1, lerp(k1, ys, .5)), ring(1, ys)], 'grey', caps=False)
        # the walk round its shoulder, on its knees, and its lines; the flared cap over it, open to the uptakes, its bars across
        A.loft([ring(1, ys-.09), ring(1, ys-.09, .52), ring(1, ys, .52), ring(1, ys)], 'grey', caps=False); r = ring(1, ys, .46); lines_on(A, [(x, z) for x, _, z in r]+[(r[0][0], r[0][2])], ys, h=.9, wires=2, every=1.3); A.tube(ring(1, ys-.05, .53), .035, 5, 'grey', closed=True)
        for j in range(0, n, 4): a, b = ring(1, ys-.6)[j], ring(1, ys-.1, .46)[j]; A.beam(a, b, .05, .07, 'grey')
        cap = lambda k, t: [(x*k, ys+1.75*t*(.8+.2*q/HL), zc(ys)+q*k-.12*t) for x, q in O_]
        A.loft([cap(1, 0), cap(1, .42), cap(1.05, .74), cap(1.12, .95), cap(1.12, 1), cap(1.04, 1), cap(1.02, .9), cap(.93, .55), cap(.93, .2)], 'grey', caps=False); A.add(cap(.93, .2), [tuple(range(n))[::-1]], 'black'); A.tube(cap(1.12, .975), .04, 6, 'grey', closed=True); A.tube(cap(1.004, .42), .03, 5, 'grey', closed=True)
        for q in (-.6, -.2, .2, .6):
            e = cap(1.03, .9); j = min((j for j in range(n) if e[j][0] > 0), key=lambda j: abs((e[j][2]-zc(ys))/HL-q)); a, b, c = e[j]; A.beam((-a, b, c), (a, b, c), .06, .14, 'dark')
        a, b = cap(1.03, .88)[n//4 if cap(1, .9)[n//4][2] > zc(ys) else 3*n//4], cap(1.03, .88)[3*n//4 if cap(1, .9)[n//4][2] > zc(ys) else n//4]; A.beam((0, a[1]-.05, a[2]), (0, b[1]-.05, b[2]), .06, .14, 'dark')
        for t in (.3, .62): A.tube(ring(1.004, lerp(k1, ys, t)), .024, 5, 'grey', closed=True)
        for sg in (1, -1):
            A.rungs(sg*HW*1.0, k1+1.0, ys-.1, zc(lerp(k1, ys, .5))+.75, 'x+' if sg > 0 else 'x-', .42, .34, .13)
            for t, R in ((-.55, .085), (-.72, .065), (.5, .07)):                    # steam pipes up its shoulders, clipped to it, turned out over the walk
                j = min((j for j in range(n) if O_[j][0]*sg > 0), key=lambda j: abs(O_[j][1]/HL-t)); q = [(O_[j][0]*(1+(R+.03)/HW), v, zc(v)+O_[j][1]*(1+(R+.03)/HL)) for v in (k1+.95, lerp(k1, ys, .5), ys-.2, top-.5)]; e = Vector((O_[j][0], 0, O_[j][1])).normalized()*.34
                A.tube([(q[0][0]*1.08, k1+.4, q[0][2])]+q[:3]+[(q[3][0]+e.x, ys+.35, q[3][2]+e.z), (q[3][0]+e.x, top-.2+.3*t, q[3][2]+e.z)], R, 9, 'grey')
                for g_ in (.28, .5, .78): v = lerp(k1, ys, g_); A.cube(.1, .05, R*2+.12, O_[j][0]*(1+(R+.02)/HW), v, zc(v)+O_[j][1]*(1+(R+.02)/HL), 'grey')
            lamp_pan(A, sg*9.8*FT, y(78.0 if i == 0 else 75.4), Z(f)-1.35, 1.3, HW*.86, LAMPS)
        # its siren and its whistle on their shelf before it
        v = lerp(k1, ys, .72); q = zc(v)+HL; A.box(.95, .06, .55, 0, v, q+.24, .015, 'grey'); A.beam((0, v-.03, q+.4), (0, v-.6, q-.02), .05, .06, 'grey'); A.lathe([(.09, 0), (.09, .3), (.16, .5), (.16, .55), (0, .55)], .22, v+.03, q+.28, 'y', 14, 'brass'); A.lathe([(.07, 0), (.07, .45), (.1, .46), (.1, .7), (0, .72)], -.22, v+.03, q+.28, 'y', 12, 'brass')


# ---- her waist -----------------------------------------------------------------------------------------------------------------
def waist(out):
    A = P('Waist'); out.append(A)
    for sg in (1, -1):
        for i, ((w, f, _), v) in enumerate(zip(Q_, QV)): K_.quad_tower(A, sg, w, f, v, QR*FT, (-pi/2, D(36)))
        for f, v, a in ((57.0, QV[0], L2), (98.6, QV[3], L2)):                      # short walks from the high tubs in to her decks
            z = Z(f); w = 10.4 if f < 80 else 8.7; d = [(sg*w*FT, z-.45), (sg*13.3*FT, z-.45), (sg*13.3*FT, z+.45), (sg*w*FT, z+.45)]; deck_plate(A, d[::sg], lambda x, zz, v=v, a=a, w=w: lerp(a, v, min(1, max(0, (abs(x)/FT-w)/(13.0-w))))+.02, .07)
            for e in (-.42, .42): lines_on(A, [(sg*w*FT, z+e), (sg*13.0*FT, z+e)], lambda x, zz, v=v, a=a, w=w: lerp(a, v, (abs(x)/FT-w)/(13.0-w))+.02, every=1.1)
        K_.davit_boat(A, sg, 78.0, sg < 0)
        hatch(A, sg*17.6*FT, MD(5.4, Z(62.0)), Z(62.2), .95, 1.4); hatch(A, sg*20.2*FT, MD(6.2, Z(83.4)), Z(83.8), .95, 1.4); hatch(A, sg*15.4*FT, MD(4.7, Z(101.6)), Z(101.8), .95, 1.4)
    # blowers and lockers down the middle of her between her funnels
    for x, f, r, hh in ((1.2, 79.0, .42, 1.5), (-1.2, 79.0, .42, 1.5), (0, 80.6, .5, 1.3)): mushroom(A, x, L1, Z(f), r, hh)
    for sg in (1, -1): A.box(1.0, 1.15, 1.6, sg*2.3, L1+.57, Z(80.3), .05, 'grey'); [A.cube(.86, .05, .03, sg*2.3, L1+.3+.17*k, Z(80.3)+.81, 'dark') for k in range(5)]; netbasket(A, sg*3.3, L1, Z(86.9), 1.8, .6, .7)
    F = P('Lifelines'); out.append(F)
    for a, b in ((73.9, 41.9), (110.0, 82.2), (120.0, 110.6)): K_.lines(F, a, b, 1.7)
    K_.gear(F, (52.0, 72.2, 84.0, 107.4, 118.4), (50.0, 92.8, 122.6), ())


# ---- her after superstructure -----------------------------------------------------------------------------------------------------------
HB = [(6.2, 98.4), (6.2, 91.2)]
DB = [(7.2, 99.2), (9.6, 98.2), (9.6, 91.8), (7.2, 90.6)]


def after(out):
    B = P('After_Control'); out.append(B); level(B, HB, L2, A3, ((0, (.08, .32, .5, .72, .92)),), ((0, (.2, .61)),)); B.door(0, L2+.15, Z(91.2), 'z+', .7, 1.6); B.door(0, L2+.15, Z(98.4), 'z-', .66, 1.55)
    for s in (-1, 1): B.port(s*1.2, L2+1.35, Z(98.4)-.005, 'z-', .16); B.port(s*1.2, L2+1.35, Z(91.2)+.005, 'z+', .16)
    o = M(DB); deck_plate(B, o, A3, .12); shields(B, o, A3-.12, A3+1.2, holes=[(0, Z(90.4), 5.0*FT)], every=1.3); dress(B, DB, A3-.12, A3+1.2, [(0, Z(90.4), 5.0*FT)]); lines_on(B, [(-5*FT, Z(90.65)), (5*FT, Z(90.65))], A3, every=1.2)
    for sg in (1, -1):
        for f in (97.4, 94.8, 92.4): bracket(B, (sg*6.2*FT, Z(f)), (sg*9.4*FT, Z(f)), A3-.12, .75, .05)
        B.rungs(sg*6.2*FT, L2+.3, A3+.1, Z(92.0), 'x+' if sg > 0 else 'x-', .42, .33, .11); lookout(B, sg*7.6*FT, A3, Z(97.6), sg*2.4); signal12(B, sg*8.3*FT, A3, Z(92.8), sg*pi/2); pelorus(B, sg*7.8*FT, A3, Z(96.2)); whip9(B, sg*9.2*FT, A3+1.1, Z(98.0), 5.0)
    z = Z(95.2); tube_house(B, z, A3, DA, 4.05*FT, rings=(A3+1.6, A3+3.3), door=pi-.6, rungs=pi+.7, ports_=((pi/2, A3+1.5), (-pi/2, A3+1.5), (pi, A3+3.9))); mk34(B, 0, DA, z, -1)
    B.box(1.2, 1.0, .5, 0, A3+.5, Z(98.4)+.2, .04, 'grey'); [B.locker(sg*2.0, L2, Z(100.2), 1.0, .8, .45, 0, 'grey') for sg in (1, -1)]


# ---- on her quarterdeck -----------------------------------------------------------------------------------------------------------------------
def launches(out):
    A = P('Launch'); out.append(A); f = 134.0; z = Z(f); x = -17.6*FT; e = math.atan2(ME(z-2)-ME(z+2), 4.0)
    us.launch(A, x, MD(abs(x), z)+.55, z, 9.6, 2.7, 1.55, e, cover=True)
    for d in (-2.6, 2.4): A.box(2.3, .5, .3, x+d*math.sin(e)*-1, MD(5, z+d)+.22, z+d, .03, 'wood')


_fargo('rigging', ('(yf-L3)', '(yf-L2)'), ('(ym-A3)', '(ym-L1)'), ('(q*2.5, L3+.05, Z(71.0))', '(q*2.9, L2+.05, Z(70.6))'), ('(q*2.2, A3+.05, Z(80.2))', '(q*2.6, L1+.05, Z(87.3))'), ('(q*2.9, A3+1.2, Z(89.8))', '(q*2.6, L2+.05, Z(90.0))'), ('L2+.9, Z(71.2)', 'L2+.9, Z(70.7)'))


PARTS = [underwater, sides, forecastle, eyes, houses, bridge, foremast, funnels, waist, after, mainmast, quarterdeck, launches, rigging]
