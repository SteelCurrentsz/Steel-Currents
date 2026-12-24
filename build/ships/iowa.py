"""Steel Currents: Naval Battles. USS Iowa (BB-61) as she ran in the summer of 1945: nine
16-inch in three triples, twenty 5-inch in ten twins, nineteen quadruple Bofors and
forty-nine Oerlikons, two funnels in their casings, two catapults and the crane at her stern.

Everything is off the Navy's booklet of general plans for the Missouri, built on the same
drawings (see iowa_lines.py for her hull): every deck outline, gun, director and mast stands
where its sheet has it. She had no quad on Turret 2, as her tall conning tower wants the
view. Positions are frames (Z), feet of half-breadth, feet over her base line (y). Her big
searchlights are the game's own (shared/lampSeats.js), and so are her catapults' girders."""
from common import *
from hullform import number, FT
from iowa_lines import L, STATIONS, STERN
from parts import anchor, bilge_keel
import usn_cruiser as us
import usn_battleship as bb
import guns as light
from usn_cruiser import *
from usn_battleship import *
from decks import *
from decks import nose_ as nose

Z, y = L.z, L.y
P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)      # she has a mile of thin beads along her decks: four-sided, as fine as the eye can tell
CAM = .018
K_ = Deck(L, CAM); MD, ME, at_edge = K_.MD, K_.ME, K_.at_edge
S1, S2, FB, NB, PH, U1, U3, U5, U6 = (y(h) for h in (60.9, 68.4, 75.9, 83.4, 90.9, 98.4, 113.4, 129.8, 138.0))      # first and second superstructure decks, flag and navigating bridges, pilothouse top, her tower's levels
QF, QM = y(79.9), y(86.4)                                                          # the floors of her quads amidships


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))
def rr(w0, w1, f0, f1, r=1.6, n=4):
    """A rounded box on her port side: feet off, frames aft and forward, its corners' radius in feet."""
    c = [((w1-r, f0-r/4), -pi/2), ((w1-r, f1+r/4), 0), ((w0+r, f1+r/4), pi/2), ((w0+r, f0-r/4), pi)]; return [((x+r*math.cos(a+pi/2*i/n))*FT, Z(f-r/4*math.sin(a+pi/2*i/n))) for (x, f), a in c for i in range(n+1)]
def side(o, sg): return o if sg > 0 else [(-x, z) for x, z in reversed(o)]
def tr(z0, z1, w, **k): return tear(Z(z0), Z(z1), w*FT, **k)


KINDS = {**{k: us.KINDS[k] for k in ('t406c3', 't406c3q', 's38t', 'aa4')}, 'aa1': light.KINDS['aa1']}
TT = [(55.5, y(55.5)), (74.0, y(64.1)), (160.8, y(58.9))]
LOW, UPP = [(43.9, 106.05, 0), (43.9, 126.65, pi)], [(31.3, 98.6, 0), (31.3, 113.4, 0), (31.3, 134.1, pi)]
RING, PED = .38, .35                                                               # the ring under a five-inch, the pedestal under a quad
QD = [(14.2, 34.4, None, .5), (39.5, 88.9, S1, 1.0), (16.5, 98.0, y(93.3), .8), (19.6, 119.1, QF, 1.1), (18.0, 124.2, QM, pi/2), (19.6, 128.4, QF, 2.1), (16.8, 142.3, S2, 2.3), (44.8, 146.05, None, 1.9), (15.4, 213.0, None, 2.7)]
QR = [9.05, 9.3, 8.9, 8.7, 9.0, 8.7, 8.8, 9.3, 9.2]
OE = [(6.0, -3.2, None, .3), (11.4, 27.3, None, .6), (45.3, 76.5, None, 1.3), (37.8, 73.7, None, .9), (31.6, 70.8, None, .7), (21.6, 105.6, PH, pi/2), (27.0, 108.0, FB, pi/2), (23.8, 105.2, FB, 1.2),
      (49.5, 97.7, S1, pi/2), (49.5, 95.2, S1, pi/2), (42.5, 121.2, S1, pi/2), (42.5, 118.7, S1, pi/2), (42.5, 116.2, S1, pi/2), (42.5, 113.75, S1, pi/2), (42.5, 111.3, S1, pi/2), (32.2, 121.7, S2, pi/2), (32.2, 119.2, S2, pi/2),
      (14.2, 145.7, S2, 2.2), (43.0, 161.1, None, pi/2), (43.0, 158.6, None, pi/2), (24.8, 172.9, None, 1.9), (17.4, 174.7, None, 1.9), (17.6, 180.0, None, 2.5), (4.9, 179.8, None, 2.9)]
SEATS = [('t406c3', 'Turret_1', 0, TT[0][1], Z(TT[0][0]), 0), ('t406c3', 'Turret_2', 0, TT[1][1], Z(TT[1][0]), 0), ('t406c3q', 'Turret_3', 0, TT[2][1], Z(TT[2][0]), pi)]
at = lambda w, f, v: MD(w*FT, Z(f)) if v is None else v
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, a) in enumerate(LOW): SEATS.append(('s38t', f'Five_{s}{i+1}', sg*w*FT, S1+RING, Z(f), sg*a if a < 3 else a))
    for i, (w, f, a) in enumerate(UPP): SEATS.append(('s38t', f'Five_{s}{i+3}', sg*w*FT, S2+RING, Z(f), sg*a if a < 3 else a))
    for i, (w, f, v, a) in enumerate(QD): SEATS.append(('aa4', f'Bofors_{s}{i+1}', sg*w*FT, at(w, f, v)+PED+.05, Z(f), sg*a))
    for i, (w, f, v, a) in enumerate(OE): SEATS.append(('aa1', f'Oerlikon_{s}{i+1}', sg*w*FT, at(w, f, v)+.03, Z(f), sg*a))
SEATS += [('aa1', 'Oerlikon_M', -17.8*FT, MD(17.8*FT, Z(177.3))+.03, Z(177.3), -2.0), ('aa4', 'Bofors_T3', 0, TT[2][1]+2.99+.42+.35, Z(TT[2][0])+7.45, 0)]

SHEET = {'main': ['t406c3', 't406c3q'], 'sec': ['s38t'], 'names': ['No.1', 'No.2', 'No.3'], 'on': {'Bofors_T3': 'No.3'}, 'aa': [
    ('aa4', '40mm Bofors', 40, .24, 3600, 'quad', (-.26, 1.57), ['Her nineteen quads: nine a side, and one on No.3\'s roof, which goes round with it.']),
    ('aa1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Forty-nine single Oerlikons, from her eyes to her quarterdeck.'])]}
VIEWS = {'bow': ((92, 34, 196), (0, 8, 30), 32), 'quarter': ((-96, 38, -198), (0, 8, -28), 32), 'port': ((352, 22, 0), (0, 12, 0), 44), 'stbd': ((-352, 22, 0), (0, 12, 0), 44), 'top': ((0, 366, 0), (0, 0, .01), 43),
         'bridge': ((44, 34, 74), (0, 19, 16), 34), 'bridgeaft': ((-46, 40, -34), (0, 18, 6), 38), 'fcsl': ((26, 24, 134), (0, 8, 92), 40), 'waist': ((52, 26, -34), (0, 12, -10), 44), 'waist2': ((-50, 24, 34), (0, 12, 0), 44),
         'after': ((36, 30, -88), (0, 13, -42), 38), 'quarterdeck': ((-36, 34, -128), (0, 7, -86), 42), 'stern': ((28, 20, -166), (0, 6, -124), 38), 'under': ((46, -18, -162), (0, -5, -96), 34), 'mast': ((36, 44, 48), (0, 33, 4), 38),
         'bow2': ((22, 8, 162), (0, 5, 122), 34), 'funnels': ((52, 30, 4), (0, 20, -14), 40), 'towr': ((-30, 36, 50), (0, 26, 6), 36), 'aftsup': ((-24, 26, -72), (0, 14, -44), 40)}
LAMPS = []                                                                         # where her big searchlights stand: x, y, z, the bearing each looks along


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'wood' if z < Z(20.4) else 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); main_house(out); first_house(out); second_house(out); flag_bridge(out); amidships(out); nav_bridge(out); tower_(out); conning(out); funnels(out); masts(out); after(out); guns_about(out); waist(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t406c3': 30, 't406c3q': 30, 's38t': 30})


# ---- below her waterline ---------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K)
    # her two skegs, an inboard shaft out of the end of each
    foot = table([(150, .0), (193.0, .0), (194.0, 3.4), (195.0, 7.4), (195.6, 9.3)]); wt = table([(150, 5.0), (160, 6.4), (173, 5.9), (181, 4.9), (189, 3.5), (194.6, .5), (195.6, .3)]); wb = table([(150, 3.6), (160, 2.6), (173, 1.7), (185, 1.15), (193, .8), (195.6, .3)]); xs = 12.4
    for sg in (1, -1):
        R = []
        for f in (150, 153, 157, 161, 166, 171, 176, 181, 185, 188.5, 191, 193, 194, 195, 195.6):
            z = Z(f); h0 = foot(f); top = L.k(f)+2.2+(.9 if f < 170 else 0); hh = [h0+(top-h0)*t for t in (0, .03, .12, .3, .5, .7, .86, 1)]; w = [lerp(wb(f), wt(f), (max(0, h-h0)/max(.1, top-h0))**1.5) for h in hh]; w[0] *= .72
            q = [(sg*xs*FT+a*FT, y(h), z) for a, h in zip(w, hh)]; R.append(q+[(sg*xs*FT-a*FT, y(h), z) for a, h in reversed(list(zip(w, hh)))])
        K.loft(R, 'hull')
        c = lambda f, h, r: (Vector((sg*xs*FT, y(h), Z(f))), r)
        K.lathe([(.12, 0), (.34, .5), (.52, 2.4), (.58, 6), (.6, 9.5), (.56, 10.4), (.42, 10.45), (0, 10.45)], sg*xs*FT, y(10.9), Z(187.3), '-z', 24, 'hull'); K.lathe([(.27, 0), (.27, 1.0), (0, 1.0)], sg*xs*FT, y(10.9), Z(195.8), '-z', 18, 'hull')
    # the outboard shafts, each on its strut
    K_.screws(K, [(29.6, 171.5, 11.0, 33.5, 188.9, 12.9, ((187.0, 27.5, 35.6),), 4.5)])
    for sg in (1, -1): spade(K, sg*9.6*FT)
    bilge_keel(K, L, Z(150), Z(66), y=lambda z: y(3.2+1.6*max(0, (Z(80)-z)*-1/18)**1.5 if z > Z(80) else 3.2+.9*max(0, (Z(136)-z)/16)**1.5), d=1.0)


def spade(K, x):
    """One of her two balanced rudders behind the inboard screws."""
    rudder(K, [(y(.5), Z(200.4)), (y(12), Z(199.7)), (y(23.4), Z(198.9))], [(y(.5), Z(203.5)), (y(12), Z(204.1)), (y(25.2), Z(204.7))], .86, x=x); K.lathe([(.5, y(24)), (.5, y(27.5))], x, 0, Z(201.3), 'y', 20, 'hull')


# ---- on her side ----------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, y(h), L.z(L.stem(h))+.02) for h in (3, 7, 12, 18, 24, 30, 35, 41, 45, 50, 55.4, 60, 64, 68)], .09, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), L.sheer(z)+.014, z) for z in [lerp(Z(215.6), Z(-4.2), i/110) for i in range(111)]], .06, 6, 'grey')                              # her waterway bar
        for f in (14, 62, 118, 170, 198):                                          # rungs up her side
            z = Z(f); v = y(38.0); h1 = y(L.d(f)-1.2)
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for f0, f1 in ((96.5, 88.0), (140.0, 131.5)):                               # booms housed along her sheer
            v = lambda z: y(L.d(L.f(z))-3.4); q_ = [(sg*(L.half(z, v(z))+.2), v(z), z) for z in [lerp(Z(f0), Z(f1), i/6) for i in range(7)]]; F.tube(q_, .14, 10, 'wood'); [F.cube(.4, .12, .16, q_[k][0]-sg*.12, q_[k][1]-.16, q_[k][2], 'grey') for k in (0, 3, 6)]
        for f in range(30, 206, 11): z = Z(f); h = L.d(f); F.tube([(sg*(L.half(z, y(h-1.9))-.05), y(h-1.9), z), (sg*(L.half(z, y(h-1.9))+.1), y(h-2.1), z), (sg*(L.half(z, y(h-5))+.09), y(h-5), z)], .06, 6, 'grey')
        # her accommodation ladder triced up along her side, its davit
        z0, z1 = Z(72.2), Z(66.0); z = (z0+z1)/2; x, v = sg*(ME(z)+.55), y(L.d(69)-1.4); F.stairs((x, v-.05, z0), (x, v+.02, z1), .9); [F.beam((sg*(ME(e)-.3), v-.2, e), (x+sg*.46, v-.16, e), .09, .11, 'grey') for e in (z0+.4, z, z1-.4)]
        F.box(1.0, .08, 1.3, sg*(ME(Z(65.4))+.45), y(L.d(65.4)), Z(65.4), .02, 'grey')
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, L, '61', Z(12.5), y(51.0), 1.25); number(N_, L, '61', Z(203.5), y(48.6), 1.0)


# ---- walls and what is on them ---------------------------------------------------------------------------------
def dress(p, o, v, sg=(1, -1), every=2.55, r=.17, door=(), sill=None, skip=(), least=1.5, off=.5):
    """Scuttles along a deckhouse's port wall `o` (aft to forward), and on the other side; `door`:
    (wall, share of the way) of its doors. A wall in `skip` is left plain."""
    for i, (a, b) in enumerate(zip(o, o[1:])):
        l = math.dist(a, b); D_ = [t for k, t in door if k == i]
        if D_: doors(p, a, b, sill, D_, .72, 1.62, sg)
        if i in skip or l < least: continue
        n = max(1, round(l/every)); ts = [(k+off)/n for k in range(n)]; ts = [t for t in ts if all(abs(t-d)*l > .75 for d in D_)]; ports(p, a, b, v, ts, r, sg)


def ring_(p, x, v, z, r=2.32, h=RING): p.lathe([(r, -.02), (r, h-.1), (r-.1, h-.02), (r-.1, h), (0, h)], x, v, z, 'y', 48, 'grey')


def seat4(p, x, v, z): p.lathe([(1.25, 0), (1.25, PED-.04), (1.17, PED+.04), (0, PED+.04)], x, v+.01, z, 'y', 32, 'grey')


def light_shield(F, pts, v, h=1.16, closed=False):
    """A light guns' screen standing on a deck (v a height, or how it lies)."""
    up = (lambda a, b: v(a, b)+h) if callable(v) else v+h; lo = (lambda a, b: v(a, b)-.03) if callable(v) else v-.02; F.wall(pts, lo, up, .035, closed=closed); F.tube([(a, up(a, b) if callable(up) else up, b) for a, b in pts], .045, 6, 'grey', closed=closed); e = pts+[pts[0]] if closed else pts
    for (ax, az), (bx, bz) in zip(e, e[1:]):
        l = math.hypot(bx-ax, bz-az); n = int(l/1.5+.4); nx, nz = (bz-az)/max(l, 1e-6), -(bx-ax)/max(l, 1e-6)
        for k in range(n): t = (k+.5)/n; x, z = lerp(ax, bx, t)-nx*.075, lerp(az, bz, t)-nz*.075; b = v(x, z) if callable(v) else v; F.beam((x, b, z), (x, b+h-.05, z), .045, .1, 'grey')


# ---- her forecastle ---------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, Z(-1.9), y(60.4), 1.25)
    for sg in (1, -1):
        h, w = (sg*1.05, Z(1.0)), (sg*1.15, Z(20.4)); n = 22
        F.cable([(lerp(h[0], w[0], i/n), MD(1, lerp(h[1], w[1], i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*1.2, MD(0, Z(22))+.5, Z(21.9))], .085)
        F.lathe([(.55, 0), (.55, .16), (.38, .28), (.25, .28), (.25, .02), (0, .02)], h[0], MD(1, Z(.6)), Z(.6), 'y', 22, 'grey')
        for f in (6.0, 10.5, 15.5): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.46, .32, .95, xx, MD(1, z)+.18, z, .04, 'grey'); F.beam((xx, MD(1, z)+.3, z), (xx, MD(1, z)+.62, z-.38), .08, .08, 'dark')
        for x, z, k in ((sg*4.7*FT, Z(23.0), 1.25), (sg*10.0*FT, Z(23.0), .74)):
            v = MD(x, z); s = k; F.lathe([(a*s, b*(.55+.45*s)) for a, b in ((.86, -.03), (.86, .07), (.7, .12), (.58, .22), (.42, .34), (.38, .68), (.44, .92), (.62, 1.04), (.62, 1.16), (.5, 1.26), (0, 1.28))], x, v, z, 'y', 32, 'grey')
            for i in range(8): a = 2*pi*i/8; F.beam((x+.41*s*math.cos(a), v+.3*s, z+.41*s*math.sin(a)), (x+.46*s*math.cos(a), v+.9*s, z+.46*s*math.sin(a)), .07, .07, 'grey')
        F.box(2.7, .05, 4.2, sg*4.9*FT, MD(1.5, Z(22.6))+.01, Z(22.6), .02, 'dark')
        for x, f in ((2.0, 26.3), (4.9, 25.6)): F.lathe([(.13, 0), (.1, .78), (0, .8)], sg*x, MD(x, Z(f)), Z(f), 'y', 12, 'grey'); F.handwheel(.28, sg*x, MD(x, Z(f))+.9, Z(f), ax='y', mat='dark', knob=False)
        # the light guns in her eyes, their screen carried up round her stem
        x, z = sg*OE[0][0]*FT, Z(OE[0][1]); oerlikon_seat(F, x, MD(x, z), z); ready_box(F, sg*4.8*FT, MD(1.4, Z(.6)), Z(-.9), 1.2, .85, .5, pi)
        x, z = sg*OE[1][0]*FT, Z(OE[1][1]); oerlikon_seat(F, x, MD(x, z), z); g = D(80); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); light_shield(F, ring_of(x, z, 1.5, a0, a0+2*pi-g, 20), MD); ready_box(F, sg*7.4*FT, MD(2.2, Z(28.6)), Z(28.6), 1.2, .85, .5, 0)
        ready_box(F, sg*6.0*FT, MD(1.8, Z(38.6)), Z(38.6), 1.4, .9, .55, 0); ready_box(F, sg*9.2*FT, MD(2.8, Z(38.0)), Z(37.4), 1.4, .9, .55, 0)
        # its director in a little tub by each forecastle quad
        x, z = sg*4.6*FT, Z(36.6); tub(F, x, MD(x, z)+.35, z, .95, 1.1, n=18, floor=.36); mk51(F, x, MD(x, z)+.35, z, sg*.5)
        for f, ww, r, hh in ((45.7, 14.6, .5, 1.1), (30.4, 1.6, .36, 1.0), (32.2, 8.0, .4, 1.05)): mushroom(F, sg*ww*FT, MD(ww*FT, Z(f)), Z(f), r, hh)
        # her breakwater, bowed forward, its knees behind
    q = [(23.6*math.cos(t)*FT, Z(46.2-2.6*math.sin(t)**.8)) for t in [pi*i/20 for i in range(21)]]; F.wall(q, lambda a, b: MD(a, b)-.05, lambda a, b: MD(a, b)+1.05, .06); F.tube([(a, MD(a, b)+1.05, b) for a, b in q], .05, 6, 'grey')
    for a, b in q[1:-1:2]: F.push(T(a, MD(a, b), b-.05)); F.side([(0, 0), (0, .98), (-.12, .98), (-.85, .06), (-.85, 0)], .05, 0, mat='grey'); F.pop()
    e = [(sg_*ME(Z(f))*.985, Z(f)) for sg_, fs in ((1, (-.6, -1.6, -2.6, -3.4, -4.1, -4.6, -4.95)), (-1, (-4.95, -4.6, -4.1, -3.4, -2.6, -1.6, -.6))) for f in fs]; e = e[:7]+[(0, Z(-5.2))]+e[7:]; light_shield(F, e, MD, 1.2)
    F.wall([(-2.9, Z(-.4)), (-.75, Z(-.4))], lambda a, b: MD(a, b)-.03, lambda a, b: MD(a, b)+1.2, .04); F.wall([(.75, Z(-.4)), (2.9, Z(-.4))], lambda a, b: MD(a, b)-.03, lambda a, b: MD(a, b)+1.2, .04)
    for x, f, w, l in ((0, 5.4, .95, 1.2), (-.0, 11.5, .95, 1.2), (.5, 19.4, .95, 1.2), (0, 28.4, .95, 1.2), (0, 31.6, 1.0, 1.4), (1.3, 40.8, 1.0, 1.4), (-1.3, 40.8, 1.0, 1.4)): hatch(F, x, MD(x, Z(f)), Z(f), w, l)
    F.beam((-ME(Z(20.3))+.3, MD(9, Z(20.3))+.01, Z(20.3)), (0, MD(0, Z(20.3))+.012, Z(20.3)), .16, .03, 'grey'); F.beam((0, MD(0, Z(20.3))+.012, Z(20.3)), (ME(Z(20.3))-.3, MD(9, Z(20.3))+.01, Z(20.3)), .16, .03, 'grey')
    K_.lines(F, 69.0, .2, 1.8); K_.gear(F, (6.4, 14.0, 26.0, 48.0, 60.0), (3.6, 12.6, 42.0, 57.0), (), nets=(20.0, 50.6), rafts=(44.6, 52.6))
    a, b = Z(-4.7), MD(0, Z(-4.6))+1.15; F.tube([(0, b, a), (0, b+5.2, a+.25)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, b+5.2, a+.25, 'y', 10, 'grey')
    K_.barbette(F, 55.5, TT[0][1], 5.65)


# ---- her superstructure, deck by deck -------------------------------------------------------------------------------------
H0 = [(7.4, 150.9), (38.4, 137.3), (37.6, 130.0), (37.4, 99.2), (45.0, 99.1), (42.4, 80.8), (29.4, 74.0)]
D1 = [(7.8, 151.1), (39.2, 137.4), (39.0, 128.6), (39.6, 118.0), (40.0, 105.0), (40.4, 99.4), (45.6, 99.3), (42.9, 80.6), (29.8, 73.9)]
H1 = [(7.2, 150.8), (34.6, 138.8), (34.6, 135.8), (26.6, 135.7), (26.6, 111.6), (27.5, 111.5), (27.5, 103.3), (32.0, 103.1), (35.4, 102.2), (35.4, 99.0), (30.6, 98.9), (30.6, 93.0), (14.0, 86.6)]
D2 = [(7.4, 151.0), (35.1, 138.8), (35.1, 131.9), (27.6, 130.0), (27.6, 116.2), (28.4, 104.6), (36.3, 102.5), (36.3, 95.0), (31.6, 94.8), (31.6, 93.3), (15.0, 86.6)]
H2A, H2B = [(8.2, 150.4), (8.2, 130.3), (26.2, 130.2), (26.2, 118.0), (8.6, 117.9), (8.6, 115.4)], [(8.6, 115.3), (8.6, 109.3), (25.2, 109.2), (25.2, 101.4), (24.2, 100.2), (21.6, 99.4), (21.2, 98.0), (21.6, 96.4), (24.0, 95.2), (25.2, 94.4), (25.2, 90.6), (14.0, 86.6)]
D3A = [(3.6, 152.8), (8.4, 151.4), (11.3, 149.2), (11.3, 146.7), (8.7, 145.6), (8.7, 133.9), (13.0, 131.2), (13.0, 116.6), (8.7, 115.6)]
D3B = [(8.7, 115.5), (14.7, 112.2), (14.7, 109.6), (30.6, 109.5), (32.0, 108.8), (32.0, 107.2), (28.9, 104.4), (28.2, 103.1), (25.0, 103.0), (25.0, 101.0), (20.8, 99.9), (19.4, 98.6), (20.6, 97.2), (25.3, 95.6), (25.3, 92.9), (14.6, 86.6)]
H3 = tr(112.6, 104.0, 8.2, m=.42)[:16]
D4 = [(4.2, 115.3), (5.9, 114.2), (12.6, 112.1), (22.4, 112.0), (22.4, 107.0), (12.8, 106.9), (12.8, 99.5), (24.2, 99.4), (24.2, 97.3), (21.2, 97.0), (21.2, 93.6), (17.9, 91.0), (14.8, 87.2)]
BOW4 = [(14.8*math.cos(t), 87.0-3.7*math.sin(t)) for t in [pi/2*i/9 for i in range(1, 9)]]+[(0, 83.3)]
D5 = [(4.8, 113.7), (9.4, 112.7), (20.0, 112.5), (24.0, 112.0), (26.0, 111.0), (25.6, 109.6), (22.8, 108.0), (25.4, 107.0), (27.4, 105.9), (27.0, 104.6), (24.4, 103.6), (12.2, 103.4), (12.2, 97.7), (9.9, 97.6), (9.9, 86.9)]


def main_house(out):
    A = P('Deckhouse_Main'); out.append(A); q = K_.block(A, H0, S1-.03); deck_plate(A, M(D1), S1, .11); q = O(H0); v = y(58.2); d = lambda f: MD(11, Z(f))+.22
    dress(A, q, v, door=((1, .08), (2, .12), (2, .47), (2, .83), (4, .24), (4, .8), (5, .5)), sill=d(118), every=3.0, r=.18); [doors(A, q[0], q[1], MD(6, Z(145))+.22, (t,), .72, 1.62) for t in (.22, .72)]; [A.door(s*.95, MD(1, Z(151))+.22, Z(150.9), 'z-', .72, 1.62) for s in (1, -1)]
    K_.barbette(A, 74.0, TT[1][1], 5.95, 5.72); o = M([(7.2, 71.0), (7.2, 65.7)]); A.prism(o, lambda x, z: MD(x, z)-.05, y(60.4), 'grey', bottom=False); A.tube([(x, y(60.4), z) for x, z in o], .04, 5, 'grey', closed=True); A.door(0, MD(0, Z(65.7))+.2, Z(65.7), 'z+', .74, 1.6); [A.port(s*1.4, y(58.6), Z(65.7)+.005, 'z+', .17) for s in (1, -1)]
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for w, f, _ in LOW:                                                      # the handling rooms under her outer five-inch, standing out from her house
            o = side(rr(36.6, 50.4, f+1.92, f-1.92), sg); A.prism(o, lambda x, z: MD(x, z)-.06, S1-.012, 'grey', bottom=False, top=False); A.prism(o, S1-.013, S1+.004, 'deck', bottom=False); A.tube([(a, S1, b) for a, b in o], .04, 5, 'grey', closed=True); A.tube([(a*1.001, MD(a, b)+.04, b) for a, b in o], .05, 5, 'grey', closed=True); ring_(A, sg*w*FT, S1, Z(f))
            for e in (1.92, -1.92): A.door(sg*41.4*FT, MD(12.6, Z(f+e))+.2, Z(f+e), 'z-' if e > 0 else 'z+', .7, 1.58)
            A.port(sg*50.4*FT+sg*.004, v, Z(f), X, .18)
        for f0, f1, w in ((101.6, 99.6, 41.8), (133.4, 131.4, 41.6)): A.stairs((sg*w*FT, MD(12.6, Z(f0)), Z(f0)), (sg*w*FT, S1, Z(f1)), .74)
        for f in (81.8, 88.0, 92.0, 97.0): bracket(A, (sg*(42.6 if f < 90 else 44)*FT, Z(f)), (sg*(48.6 if 87 < f < 99 else 42.8)*FT, Z(f)), S1-.11, 1.0, .06) if f > 85 else None
        for f in (110, 113.5, 117, 120.5, 123): bracket(A, (sg*37.5*FT, Z(f)), (sg*46.6*FT, Z(f)), S1-.11, 1.2, .07)
        raft_rack(A, sg*37.5*FT, MD(11.6, Z(121.8)), Z(121.6), sg*pi/2, 1.2, 1.4, 2.4); raft_rack(A, sg*43.0*FT, MD(13.4, Z(84)), Z(84.6), sg*(pi/2-.12), 1.2, 1.4, 2.4)
        for f, w, r, hh in ((103.0, 40.2, .4, 1.0), (111.4, 40.4, .5, 1.15), (130.6, 40.4, .4, 1.0), (149.4, 28.0, .55, 1.2), (156.0, 36.0, .6, 1.25), (153.6, 24.0, .45, 1.05), (72.0, 26.0, .45, 1.1)): mushroom(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        for f, w, l, hh in ((108.9, 38.9, 1.7, 1.0), (124.0, 38.9, 1.7, 1.0), (93.0, 46.4, 1.4, .9)): z = Z(f); A.locker(sg*w*FT, MD(w*FT, z), z, l, hh, .6, sg*pi/2, 'grey')
        for f, w in ((115.4, 38.8), (134.8, 40.6), (87.2, 45.2)): hosereel(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), sg*pi/2, .44, .7)
        hatch(A, sg*28.6*FT, MD(8.6, Z(148.2)), Z(148.8), 1.0, 1.5); hatch(A, sg*28.4*FT, MD(8.6, Z(161)), Z(161), 1.0, 1.5); hatch(A, sg*11.2*FT, MD(3.4, Z(68)), Z(68.2), 1.0, 1.4)
    holes = [(sg*w*FT, Z(f), r*FT) for sg in (1, -1) for w, f, r in ((39.5, 88.9, 9.5), (43.9, 106.05, 9.2), (43.9, 126.65, 9.2), (41.8, 99.6, 2.4), (41.6, 131.4, 2.4))]+[(sg*46*FT, Z(f), 2.4) for sg in (1, -1) for f in (97.6, 95.2)]+[(sg*39.6*FT, Z(f), 2.6) for sg in (1, -1) for f in (121, 118.4, 115.8, 113.4, 111.2)]+[(0, Z(74), 6.4)]
    rails(A, [(x*.99, z) for x, z in M(D1)], S1, holes=holes, every=1.8)


def first_house(out):
    B = P('Deckhouse_First'); out.append(B); house(B, M(H1), S1, S2-.03, lip=.03); deck_plate(B, M(D2), S2, .1); q = O(H1); v = S1+1.35
    dress(B, q, v, door=((3, .16), (3, .5), (3, .86), (5, .3), (9, .5), (11, .25)), sill=S1+.15); dress(B, q[:2], v, door=((0, .5),), sill=S1+.15)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for w, f, _ in UPP:                                                      # the handling rooms under her inner five-inch
            o = side(rr(23.0, 37.0, f+1.85, f-1.85), sg); B.prism(o, S1-.01, S2-.012, 'grey', bottom=False, top=False); B.prism(o, S2-.013, S2+.004, 'deck', bottom=False); B.tube([(a, S2, b) for a, b in o], .04, 5, 'grey', closed=True); ring_(B, sg*w*FT, S2, Z(f)); B.port(sg*(37.0*FT+.004), v, Z(f), X, .17); B.prism([(sg*w*FT+2.36*math.cos(t), Z(f)+2.36*math.sin(t)) for t in [2*pi*k/36 for k in range(36)]], S2-.107, S2-.014, 'grey', top=False)
            for e in (1.85,): B.door(sg*32.4*FT, S1+.15, Z(f+e), 'z-', .68, 1.55) if f < 130 else None
        B.stairs((sg*33.8*FT, S1, Z(92.0)), (sg*33.8*FT, S2, Z(94.6)), .7); B.stairs((sg*30.6*FT, S1, Z(128.0)), (sg*30.6*FT, S2, Z(130.4)), .7); B.stairs((sg*31.4*FT, S1, Z(108.4)), (sg*31.4*FT, S2, Z(106.0)), .7) if False else None
        for f in (123.0, 120.4, 117.9): bracket(B, (sg*26.6*FT, Z(f)), (sg*36.0*FT, Z(f)), S2-.1, 1.1, .06)
        for f in (108.6, 105.2): bracket(B, (sg*27.5*FT, Z(f)), (sg*28.3*FT, Z(f)), S2-.1, .4, .05)
        raft_rack(B, sg*27.6*FT, S1, Z(108.8), sg*pi/2, 1.2, 1.4, 2.4); raft_rack(B, sg*26.7*FT, S1, Z(127.6), sg*pi/2, 1.2, 1.4, 2.2)
        for f, w, l in ((103.9, 33.0, 1.3), (117.4, 28.0, 1.5), (90.2, 27.6, 1.3)): B.locker(sg*w*FT, S1, Z(f), l, .95, .55, sg*pi/2, 'grey')
        for f, w in ((87.0, 24.0), (84.8, 24.0), (81.6, 28.8), (109.9, 32.0)): mushroom(B, sg*w*FT, S1, Z(f), .42, .95)
        hatch(B, sg*20.0*FT, S1, Z(79.6), .95, 1.3); hosereel(B, sg*32.4*FT, S1, Z(120.0), sg*pi/2, .4, .6)
        # the director of her quad abreast the bridge, on its tub
        x, z = sg*26.7*FT, Z(88.9); B.lathe([(1.0, 0), (1.0, .75), (.0, .75)], x, S1, z, 'y', 26, 'grey'); tub(B, x, S1+.76, z, 1.05, 1.1, n=22, floor=.06); mk51(B, x, S1+.76, z, sg*1.1)
    [B.door(s*1.0, S1+.15, Z(150.8), 'z-', .7, 1.58) for s in (1, -1)] if False else None
    holes = [(sg*w*FT, Z(f), r*FT) for sg in (1, -1) for w, f, r in [(31.3, u[1], 9.1) for u in UPP]+[(33.8, 94.6, 2.6), (30.6, 130.4, 2.6), (16.8, 142.3, 9.4), (14.2, 145.7, 6.4)]]+[(sg*27.6*FT, Z(f), 2.0) for sg in (1, -1) for f in (122.4, 120.4, 118.4)]+[(0, Z(83), 6.6)]
    rails(B, [(x*.985, z) for x, z in M(D2)], S2, holes=holes, every=1.8)


def second_house(out):
    B = P('Deckhouse_Second'); out.append(B); v = S2+1.35; house(B, M(H2A), S2, FB-.03, lip=.03); house(B, M(H2B), S2, FB-.03, lip=.03); q, h = O(H2A), O(H2B)
    dress(B, q, v, door=((0, .1), (0, .52), (0, .85), (2, .3), (4, .5)), sill=S2+.15); dress(B, h, v, door=((0, .4), (2, .32), (2, .8), (9, .5)), sill=S2+.15); [B.door(s*13.4*FT, S2+.15, Z(130.3), 'z-', .7, 1.58) for s in (1, -1)]; [B.door(s*17*FT, S2+.15, Z(109.3), 'z-', .7, 1.58) for s in (1, -1)]
    deck_plate(B, M(D3A), FB, .11); deck_plate(B, M(D3B), FB, .11); B.prism([(1.4, Z(115.6)), (1.4, Z(115.4)), (-1.4, Z(115.4)), (-1.4, Z(115.6))], FB-.1, FB+.002, 'deck')
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for f in (108.8, 106.6, 104.2): bracket(B, (sg*25.2*FT, Z(f)), (sg*(31.4 if f > 106 else 28.4)*FT, Z(f)), FB-.11, 1.0, .06)
        for f in (150.6, 148.0): bracket(B, (sg*8.2*FT, Z(f)), (sg*10.6*FT, Z(f)), FB-.11, .7, .05)
        B.stairs((sg*29.6*FT, S2, Z(110.6)), (sg*29.6*FT, FB, Z(108.0)), .66) if False else B.stairs((sg*11.6*FT, S2, Z(113.9)), (sg*11.6*FT, FB, Z(111.6)), .66); B.stairs((sg*10.6*FT, S2, Z(136.8)), (sg*10.6*FT, FB, Z(134.4)), .66)
        for f, w in ((137.6, 24.0), (111.6, 20.0)): mushroom(B, sg*w*FT, S2, Z(f), .45, 1.05)
        B.locker(sg*10.2*FT, S2, Z(139.6), 1.6, 1.0, .6, sg*pi/2, 'grey'); raft_rack(B, sg*8.3*FT, S2, Z(132.4), sg*pi/2, 1.2, 1.4, 2.2); raft_rack(B, sg*26.3*FT, S2, Z(126.6), sg*pi/2, 1.2, 1.4, 2.2)
        # the 26-foot motor whaleboat on its skids, its boom
        z = Z(112.8); [B.beam((sg*17.2*FT, S2+.18, z+e), (sg*25.6*FT, S2+.18, z+e), .2, .34, 'wood') for e in (-2.2, 2.2)] if False else None
        flagbag(B, sg*18.6*FT, FB, Z(97.6), 1.6) if False else None


# ---- her bridges ------------------------------------------------------------------------------------------------------------
def flag_bridge(out):
    B = P('Bridge'); out.append(B); c = H3; hs = c+[(8.2*FT, Z(97.2))]; q = O([(9.5, 95.2), (9.5, 87.2)])
    house(B, mirror(hs), FB, NB-.03, lip=.03); house(B, mirror(q), FB, NB-.03, lip=.03); v = FB+1.4; e = [hs[-2], hs[-1]]; doors(B, *e, FB+.15, (.35, .8), .7, 1.6); ports(B, *e, v, (.1, .22, .52, .64), .17); doors(B, q[0], q[1], FB+.15, (.2,), .7, 1.6); ports(B, q[0], q[1], v, (.4, .55, .7, .85), .17)
    o = rr(6, 15.2, 99.2, 96.9, 2.2)
    for sg in (1, -1): p_ = side(o, sg); B.prism(p_, FB, NB-.1, 'grey', top=False, bottom=False); B.tube([(a, FB+.04, b) for a, b in p_], .045, 5, 'grey', closed=True); B.port(sg*(15.2*FT+.004), v, Z(98.1), 'x+' if sg > 0 else 'x-', .17); B.door(sg*11.4*FT, FB+.15, Z(96.9), 'z+', .68, 1.55); B.door(sg*11.4*FT, FB+.15, Z(99.2), 'z-', .68, 1.55)
    # her signalmen's wings: a splinter shield round the fore part, flag bags against it, lights and glasses
    rail0 = O(D3B)[1:4]; f3 = O(D3B)
    for sg in (1, -1):
        sh = side(f3[3:9], sg); light_shield(B, sh, FB, 1.16); sh = side(f3[12:], sg); shield(B, sh, FB-.11, FB+1.28, every=1.25); lines_on(B, [(sg*x*.985, z) for x, z in f3[8:13]], FB, every=1.5); lines_on(B, [(sg*x*.985, z) for x, z in f3[0:4]], FB, every=1.6)
        for i in (6, 7): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(B, x, FB, z); ready_box(B, sg*17.6*FT, FB, z+.4, 1.1, .85, .5, sg*pi/2)
        flagbag(B, sg*18.4*FT, FB, Z(103.4), 1.9); signal12(B, sg*24.0*FT, FB, Z(94.2), sg*pi/2, 1.3); light36(B, sg*21.6*FT, FB, Z(95.0), sg*pi/2, .1, .32); pelorus(B, sg*20.4*FT, FB, Z(90.6)); lookout(B, sg*17.4*FT, FB, Z(91.8), sg*1.2); mk51(B, sg*28.6*FT, FB, Z(106.6), sg*1.2) if False else None
        B.stairs((sg*11.8*FT, FB, Z(109.2)), (sg*11.8*FT, NB, Z(111.6)), .66); B.stairs((sg*11.4*FT, FB, Z(93.4)), (sg*11.4*FT, NB, Z(95.8)), .62)
        for w, f in ((22.8, 98.6), (22.8, 97.6), (19.8, 94.4), (16.6, 91.2)): pillar(B, sg*w*FT, FB, NB-.12, Z(f), .075)


def amidships(out):
    """The quads between her funnels: two on a platform a side, a third over them on the magazine they are fed from."""
    A = P('Waist_Guns'); out.append(A)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; n = 9; c0, c1, w, r = 128.4, 119.1, 19.6, 8.9
        # the platform's outline: in along her casing, round each gun, straight between
        half = [(12.8*FT, Z(130.7)), (w*FT, Z(130.7))]+[((w+r*math.sin(t))*FT, Z(c0+r/4*math.cos(t))) for t in [pi/2*i/n+.12 for i in range(n)] if t < 1.9]+[(26.6*FT, Z(126.3)), (26.6*FT, Z(121.2))]+[((w+r*math.sin(t))*FT, Z(c1+r/4*math.cos(t))) for t in [pi/2+pi/2*i/n-.12 for i in range(n+1)]]+[(w*FT, Z(116.85)), (12.8*FT, Z(116.85))]
        p_ = side(half, sg); wl = side([(x-.42 if x > 5 else x, lerp(z, Z(123.75), .035)) for x, z in half], sg); A.prism(wl, FB-.05, QF-.1, 'grey', top=False, bottom=False); deck_plate(A, p_, QF, .12); A.tube([(a, FB+.04, b) for a, b in wl], .045, 5, 'grey', closed=True)
        cut = [(sg*12.8*FT, Z(123.8), 8.9)] if False else []; s0 = half[1:-1]; shield(A, side(s0, sg), QF-.12, QF+1.55, every=1.4)
        for f in (129.4, 127.0, 120.6, 118.2): A.port(sg*(half[len(half)//2][0]-.42+.01), QF-.9, Z(f), X, .17) if False else None
        for e in (.25, .7): A.push(T(sg*(26.6*FT-.42), FB+.15, Z(lerp(126.0, 121.4, e))) @ RY(sg*pi/2)); A.door(0, 0, .0, 'z+', .68, .95) if False else A.port(0, .5, 0, 'z+', .15); A.pop()
        for i in (3, 5): x, z = sg*QD[i][0]*FT, Z(QD[i][1]); seat4(A, x, QF, z); lockers(A, x, QF, z, 2.62, 6, (.4 if i == 5 else .9) if sg > 0 else (-.4 if i == 5 else -.9), (2.6 if i == 5 else 2.9) if sg > 0 else (-2.6 if i == 5 else -2.9), .7, .62)
        # the magazine, its rounded outer end, and the tub over it
        m = side([(8.9*FT, Z(126.05)), (22.6*FT, Z(126.05))]+[((22.6+5.2*math.sin(t))*FT, Z(123.9+2.15*math.cos(t))) for t in [pi*i/12 for i in range(1, 12)]]+[(22.6*FT, Z(121.75)), (8.9*FT, Z(121.75))], sg); A.prism(m, QF-.02, QM-.12, 'grey', top=False, bottom=False); A.tube([(a, QF+.04, b) for a, b in m], .045, 5, 'grey', closed=True); [A.door(sg*18.4*FT, QF+.14, Z(f), s_, .7, 1.5) for f, s_ in ((126.05, 'z-'), (121.75, 'z+'))]
        x, z, R = sg*QD[4][0]*FT, Z(QD[4][1]), QR[4]*FT; tb = side([(9.0*FT, z-R), (18*FT, z-R)]+[(18*FT+R*math.sin(t), z-R*math.cos(t)) for t in [pi*i/20 for i in range(1, 20)]]+[(18*FT, z+R), (9.0*FT, z+R)], sg); deck_plate(A, tb, QM, .12); shield(A, tb, QM-.12, QM+1.55, every=1.35, closed=True); seat4(A, x, QM, z); lockers(A, x, QM, z, R, 9, .3 if sg > 0 else -.3, 2.9 if sg > 0 else -2.9, .7, .62)
        for f in (126.0, 121.8): bracket(A, (sg*20.0*FT, Z(f)), (sg*20.0*FT, Z(f)+(-.95 if f > 124 else .95)), QM-.12, .8, .06)
        for f, h in ((127.2, 90.2), (121.3, 90.2)):                               # the light directors that serve them, in tubs at its corners
            a, b = sg*10.6*FT, Z(f); tub(A, a, y(h), b, .84, 1.05, n=20, floor=.1); mk51(A, a, y(h), b, sg*pi/2); A.lathe([(.3, QF-y(h)), (.3, -.5), (.8, -.1)], a, y(h), b, 'y', 16, 'grey')
        A.rungs(sg*15.0*FT, QF+.2, QM+.2, Z(121.75), 'z+', .42, .33, .11); A.stairs((sg*10.2*FT, FB, Z(133.2)), (sg*10.2*FT, QF, Z(131.4)), .62); lines_on(A, [(sg*12.8*FT, Z(130.6)), (sg*12.8*FT, Z(127.6))], QF, every=1.3); lines_on(A, [(sg*12.8*FT, Z(120.6)), (sg*12.8*FT, Z(117.0))], QF, every=1.3)


def nav_bridge(out):
    B = P('Navigating_Bridge'); out.append(B); c = H3; fw = O(BOW4); o = O(D4)+fw; deck_plate(B, mirror(o), NB, .12); v = NB+1.4
    hs = c+[(8.3*FT, Z(99.3)), (9.7*FT, Z(99.3)), (9.7*FT, Z(87.2))]; house(B, mirror(hs), NB, PH-.03, lip=.03); a, b = hs[-4], hs[-3]; doors(B, a, b, NB+.15, (.3, .86), .7, 1.6); ports(B, a, b, v, (.08, .18, .45, .6, .73), .17); a, b = hs[-2], hs[-1]; doors(B, a, b, NB+.15, (.1, .42, .86), .7, 1.6); ports(B, a, b, v, (.2, .3), .17)
    for t in (.52, .6, .68, .76): x, z, w = wallspot(a, b, t); [(B.push(T(sg*x, NB+1.78, z) @ RY(sg*w)), B.cube(.98, .76, .04, 0, 0, .012, 'grey'), B.cube(.84, .62, .03, 0, 0, .026, 'glass'), B.cube(1.04, .05, .18, 0, .44, .07, 'grey'), B.pop()) for sg in (1, -1)]
    # the wind screen round her open bridge: plated to a man's chest, glass in frames over that, right round before the conning tower
    k = 7; s = o[k:]; full = s+[(-x, z) for x, z in reversed(s[:-1])]; shield(B, full, NB-.12, NB+1.3, every=1.2); g = o[10:]; g = g+[(-x, z) for x, z in reversed(g[:-1])]
    B.tube([(x*.995, NB+1.98, z) for x, z in g], .035, 6, 'grey')
    for (ax, az), (bx, bz) in zip(g, g[1:]):
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/1.05)); yaw = math.atan2(bz-az, -(bx-ax))
        for i in range(n): x, z = lerp(ax, bx, (i+.5)/n)*.995, lerp(az, bz, (i+.5)/n); B.push(T(x, NB+1.64, z) @ RY(yaw)); B.cube(l/n-.1, .56, .025, 0, 0, 0, 'glass'); B.cube(l/n-.02, .05, .05, 0, -.31, 0, 'grey'); B.pop(); e = (lerp(ax, bx, i/n)*.995, lerp(az, bz, i/n)); B.tube([(e[0], NB+1.28, e[1]), (e[0], NB+1.98, e[1])], .03, 5, 'grey')
    # the after wings: the compass platform behind her funnel, the boxes that carry her searchlights and side directors
    w = O(D4)[:8]; r = [(x*.985, z) for x, z in w]; lines_on(B, [(0, Z(115.55))]+r[:4], NB, every=1.5); lines_on(B, [(0, Z(115.55))]+[(-x, z) for x, z in r[:4]], NB, every=1.5)
    B.lathe([(.3, 0), (.3, .06), (.2, .12), (.19, .95), (.3, 1.05), (.33, 1.22), (.2, 1.42), (0, 1.46)], 0, NB, Z(114.2), 'y', 22, 'grey'); [B.lathe([(0, -.15), (.11, -.1), (.15, 0), (.11, .1), (0, .15)], s_*.44, NB+1.15, Z(114.2), 'y', 12, 'dark') for s_ in (-1, 1)]
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; p_ = side(O([(8.0, 109.3), (22.0, 109.3), (22.0, 106.9), (8.0, 106.9)]), sg); B.prism(p_, FB+.02, NB-.1, 'grey', top=False, bottom=False); B.prism(p_, NB+.001, PH-.12, 'grey', top=False, bottom=False)
        for vv in (FB, NB): B.port(sg*(22.0*FT+.004), vv+1.4, Z(108.1), X, .17); B.door(sg*15*FT, vv+.15, Z(106.9), 'z+', .68, 1.55); B.port(sg*18.6*FT, vv+1.4, Z(106.9)+.005, 'z+', .17); B.door(sg*15*FT, vv+.15, Z(109.3), 'z-', .68, 1.55)
        lines_on(B, [(sg*x*.985, z) for x, z in w[4:7]], NB, every=1.6); lines_on(B, [(sg*22.1*FT, Z(111.9)), (sg*22.1*FT, Z(109.4))], NB, every=1.4); lines_on(B, [(sg*22.1*FT, Z(106.8)), (sg*22.1*FT, Z(107.0))], NB, every=1.4) if False else None
        # from her wing up to the forward quad over it
        x, z, vq = sg*QD[2][0]*FT, Z(QD[2][1]), QD[2][2]; R = QR[2]*FT; B.lathe([(1.25, NB-vq), (1.25, -1.75), (R-.02, -.14), (R-.02, 0), (0, 0)], x, vq, z, 'y', 44, 'grey'); B.lathe([(R-.05, .004), (0, .004)], x, vq, z, 'y', 44, 'deck'); gp = D(38); a0 = (-pi/2+gp/2 if sg > 0 else pi/2+gp/2); shield(B, ring_of(x, z, R, a0, a0+2*pi-gp, 40), vq-.08, vq+1.5, every=1.4); lockers(B, x, vq, z, R, 11, a0, a0+2*pi-gp, .7, .62); seat4(B, x, vq, z)
        B.push(T(x, NB+.15, z) @ RY(sg*pi*.8)); B.door(0, 0, 1.24, 'z+', .62, 1.5); B.pop(); pelorus(B, sg*22.2*FT, NB, Z(98.0)); pelorus(B, sg*16.4*FT, NB, Z(90.2)); lookout(B, sg*18.6*FT, NB, Z(94.6), sg*pi/2); lookout(B, sg*18.4*FT, NB, Z(92.8), sg*1.2); signal12(B, sg*13.4*FT, NB, Z(104.6), sg*pi/2) if False else None
        B.stairs((sg*11.6*FT, NB, Z(94.6)), (sg*11.6*FT, PH, Z(97.0)), .6); B.stairs((sg*13.0*FT, NB, Z(111.4)), (sg*13.0*FT, PH, Z(109.8)), .6) if False else B.rungs(sg*8.3*FT, NB+.3, PH+.1, Z(105.4), X, .42, .33, .11)
        for w_, f in ((21.6, 111.6), (13.2, 111.7)): pillar(B, sg*w_*FT, NB, PH-.12, Z(f), .08)
        [bracket(B, (sg*22.0*FT, Z(f)), (sg*26.4*FT, Z(f)), PH-.12, 1.0, .06) for f in (107.2, 109.0)]


def tower_(out):
    """The pilothouse's roof, the casing her forward funnel and tower share, her tower with its lookout platforms, the main battery's director on top."""
    B = P('Tower'); out.append(B); o = O(D5); deck_plate(B, mirror(o), PH, .12); v = PH+1.4
    fr = [(8.35*FT, Z(100.0)), (8.1*FT, Z(99.35)), (7.4*FT, Z(99.0)), (6.2*FT, Z(98.85))]; c = tr(112.3, 103.6, 8.35, m=.42)[:16]; hs = c+fr; B.prism(mirror(hs), PH-.02, U3-.02, 'grey', bottom=False, top=False); B.prism(mirror(hs), U3-.021, U3-.02, 'deck', bottom=False); [B.tube([(x*1.003, w, z) for x, z in mirror(hs)], .035, 5, 'grey', closed=True) for w in (PH+.04, U1, y(105.9), U3-.03)]
    a, b = hs[15], hs[16]; X = lambda sg: 'x+' if sg > 0 else 'x-'
    for w in (PH, U1, y(105.9)): ports(B, a, b, w+1.4, (.42, .56, .7, .84) if w > PH else (.3, .62, .78, .92), .17)
    doors(B, a, b, PH+.15, (.46,), .7, 1.6); [B.port(s*1.1, w+1.4, Z(98.85)+.005, 'z+', .17) for s in (1, -1) for w in (U1, y(105.9))]
    # the stowage before it, the forward heavy anti-aircraft director on its tube, her light directors in their bays
    t = M([(4.4, 98.8), (4.4, 95.2)]); house(B, t, PH, U1-.35, lip=.03); [B.door(s*4.4*FT, PH+.15, Z(97.0), X(s), .66, 1.5) for s in (1, -1)]; DF = y(104.7)-1.2; tube_house(B, Z(91.8), PH, DF, 5.0*FT, rings=(PH+1.8,), door=2.4, rungs=-2.2, ports_=((pi/2, PH+2.6), (-pi/2, PH+2.6))); mk37(B, 0, DF, Z(91.8)); mk22(B, -1.85, DF+3.95, Z(91.8)-.1); B.beam((-.95, DF+3.97, Z(91.8)-.35), (-1.85, DF+3.97, Z(91.8)-.3), .09, .09, 'grey')
    for sg in (1, -1):
        x, z = sg*14.0*FT, Z(91.9); e = side([(9.7*FT, z-1.16), (14.0*FT, z-1.16)]+[(14.0*FT+1.16*math.sin(q), z-1.16*math.cos(q)) for q in [pi*i/12 for i in range(1, 12)]]+[(14.0*FT, z+1.16), (9.7*FT, z+1.16)], sg); deck_plate(B, e, PH, .12); shield(B, e if sg > 0 else e, PH-.12, PH+1.15, every=1.2); mk51(B, x, PH, z, sg*1.2); bracket(B, (sg*9.7*FT, z), (sg*17.2*FT, z), PH-.12, 1.0, .06)
        # her side directors on their tall tubes, the light gun behind each, the lamps' bay
        x, z = sg*17.8*FT, Z(107.9); tube_house(B, z, PH, DF, 4.75*FT, rings=(PH+1.8,), door=sg*-1.2, rungs=sg*2.4, ports_=((sg*pi/2, PH+2.4),), x=x); mk37(B, x, DF, z); mk22(B, x+sg*1.85, DF+3.95, z-.1); B.beam((x+sg*.95, DF+3.97, z-.35), (x+sg*1.85, DF+3.97, z-.3), .09, .09, 'grey')
        i = 5; x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(B, x, PH, z); s = side(o[1:12], sg); shield(B, s, PH-.12, PH+1.12, every=1.3); ready_box(B, sg*14.6*FT, PH, Z(104.4), 1.2, .85, .5, sg*pi/2)
        LAMPS.append((sg*22.0*FT, PH+.02, Z(110.55), sg)); lines_on(B, [(sg*12.0*FT, Z(103.3)), (sg*12.0*FT, Z(100.6))], PH, every=1.4); lines_on(B, [(sg*9.8*FT, Z(97.0)), (sg*9.8*FT, Z(93.2))], PH, every=1.4); lines_on(B, [(sg*9.8*FT, Z(90.7)), (sg*9.8*FT, Z(87.6))], PH, every=1.4)
        for f in (111.4, 109.8, 105.4): bracket(B, (sg*(12.4 if f < 106 else 20)*FT, Z(f)), (sg*24.6*FT, Z(f)), PH-.12, 1.1, .06) if f > 109 else None
    # above the casing: her tower by itself, its conning platform bowed out before it
    tw = tr(104.95, 98.4, 7.5, n=12, m=.55)[:12]+[(7.5*FT, Z(100.6)), (7.3*FT, Z(99.95)), (6.7*FT, Z(99.5)), (5.6*FT, Z(99.3))]; B.prism(mirror(tw), U3-.02, U6-.1, 'grey', bottom=False, top=False); [B.tube([(x*1.003, w, z) for x, z in mirror(tw)], .035, 5, 'grey', closed=True) for w in (y(121.6), U5)]
    a, b = tw[11], tw[12]; pl = [(8.3, 102.4), (10.9, 101.6), (11.8, 99.6), (9.6, 97.6), (4.6, 96.9)]; deck_plate(B, M(pl), U3, .12); shield(B, M(pl), U3-.12, U3+1.36, every=1.2)
    for w in (U3, y(121.6), U5): ports(B, a, b, w+1.45, (.3, .8), .17); [B.port(s*1.05, w+1.5, Z(99.3)+.005, 'z+', .17) for s in (1, 0, -1)]
    doors(B, a, b, U3+.15, (.55,), .68, 1.6)
    for sg in (1, -1):
        for w_, f, w1, f1 in ((7.5, 100.8, 11.4, 100.4), (6.4, 99.4, 9.0, 97.7), (2.6, 99.3, 3.6, 97.1)): bracket(B, (sg*w_*FT, Z(f)), (sg*w1*FT, Z(f1)), U3-.12, 1.35, .06)
        lookout(B, sg*8.2*FT, U3, Z(98.3), sg*.6); lookout(B, sg*9.8*FT, U3, Z(100.2), sg*pi/2); pelorus(B, sg*4.4*FT, U3, Z(97.7))
        B.rungs(sg*7.5*FT, U3+.4, U6-.2, Z(101.9), X(sg), .42, .33, .11)
    B.lathe([(.0, .0), (.1, .0), (.13, .32), (.24, .44), (.27, .52), (.2, .52), (0, .5)], 0, U3-1.2, Z(97.6), 'y', 18, 'brass'); B.rod((0, U3-.7, Z(97.6)), (0, U3-.1, Z(97.6)), .03, 6, 'dark')              # her bell
    # the narrow gallery before her fourth level, the surface search set out on its end; whistle and siren
    g = [(7.7, 101.6), (8.8, 100.6), (8.6, 99.2), (2.6, 96.8), (2.0, 95.7)]; deck_plate(B, M(g), U5, .1); lines_on(B, [(x*.97, z) for x, z in M(g)], U5, h=1.0, every=1.3); [bracket(B, (s*2.0*FT, Z(99.3)), (s*2.0*FT, Z(96.2)), U5-.1, 1.5, .06) for s in (1, -1)]; B.lathe([(.3, 0), (.3, .06), (.18, .12), (.16, 1.0), (0, 1.0)], 0, U5, Z(96.6), 'y', 18, 'grey'); radar_sg(B, 0, U5+1.0, Z(96.6), .4)
    for sg, h, r in ((1, .95, .15), (-1, .7, .12)): B.box(.8, .05, .6, sg*(7.4*FT+.35), U5+.9, Z(102.4), .01, 'grey'); B.lathe([(.08, 0), (.08, .2), (r, .3), (r, h), (r*.7, h+.12), (0, h+.14)], sg*(7.4*FT+.4), U5+.92, Z(102.4), 'y', 16, 'brass')
    # her air defence station, its bowed shield and lookouts' chairs, the main battery director's tower in the middle of it
    ad = [(2.0, 105.5), (9.0, 103.4), (9.9, 102.4), (9.9, 98.6), (9.2, 97.7), (7.4, 97.3)]; deck_plate(B, M(ad), U6, .12); shield(B, M(ad), U6-.12, U6+1.34, every=1.2, closed=True); zd = Z(100.4); vd = y(151.5)-.84
    B.loft([[(r*math.cos(2*pi*i/44), w, zd+r*math.sin(2*pi*i/44)) for i in range(44)] for w, r in ((U6, 1.98), (y(148.2), 1.72), (y(149.2), 1.5), (vd-.05, 1.5))], 'grey'); mk38(B, 0, vd, zd); B.push(T(0, 0, zd) @ RY(2.5)); B.door(0, U6+.15, 1.93, 'z+', .62, 1.5); B.pop(); B.push(T(0, 0, zd) @ RY(-2.4)); B.rungs(0, U6+.3, vd-.1, 1.88, 'z+', .42, .33, .11); B.pop()
    for sg in (1, -1):
        for f, a_ in ((98.4, .5), (100.0, 1.3), (101.8, 1.8)): lookout(B, sg*8.4*FT, U6, Z(f), sg*a_)
        [bracket(B, (sg*7.4*FT, Z(f)), (sg*9.6*FT, Z(f)), U6-.12, .8, .05) for f in (102.2, 100.6)]; bracket(B, (sg*5.6*FT, Z(99.3)), (sg*6.4*FT, Z(97.5)), U6-.12, 1.0, .05)


def conning(out):
    """Her conning tower: the armoured oval before the bridge, three levels of it with eyes, its periscopes on top."""
    C = P('Conning_Tower'); out.append(C); n = 48; zc = Z(86.0); lv = ((S1-.05, 13.0, 9.6), (S2, 12.2, 9.2), (FB, 11.0, 8.7), (NB, 10.3, 8.3), (PH, 9.9, 8.0), (y(96.6), 9.7, 7.9), (y(97.3), 9.3, 7.5), (y(97.7), 8.6, 6.9))
    se = lambda t, e: math.copysign(abs(t)**e, t); R = [[(w*FT*se(math.cos(2*pi*i/n), .86), v, zc+l*FT*se(math.sin(2*pi*i/n), .86)) for i in range(n)] for v, w, l in lv]; C.loft(R, 'grey'); [C.tube([(a*1.003, b, c+(c-zc)*.003) for a, b, c in R[k]], .035, 5, 'grey', closed=True) for k in (1, 2, 3, 4, 5)]
    for v0, w, l in ((FB, 10.7, 8.5), (NB, 10.1, 8.15), (PH, 9.75, 7.95)):       # the slits its people look through, each under a lip
        for a in [D(18*k) for k in range(-6, 7)]:
            x, z = w*FT*se(math.sin(a), .86), zc+l*FT*se(math.cos(a), .86); C.push(T(x, v0+1.55, z) @ RY(math.atan2(math.sin(a)/w, math.cos(a)/l))); C.box(.62, .22, .1, 0, 0, .02, .02, 'grey'); C.cube(.5, .1, .03, 0, 0, .075, 'black'); C.pop()
    v = y(97.7)
    for x, z, h, r in ((0, .1, 1.5, .2), (1.3, .5, .95, .15), (-1.3, .5, .95, .15), (1.2, -.7, .7, .13), (-1.2, -.7, .7, .13)): C.lathe([(r*1.7, 0), (r*1.7, .06), (r, .12), (r, h-.3), (r*1.3, h-.26), (r*1.3, h), (0, h+.02)], x, v, zc+z, 'y', 16, 'grey'); C.cube(r*1.3, .14, .03, x, v+h-.13, zc+z+r*1.29, 'glass')
    C.box(.8, .1, .8, 0, v+.05, zc-1.3, .03, 'grey'); lines_on(C, [(8.0*FT*math.cos(t), zc+6.4*FT*math.sin(t)) for t in [2*pi*i/16 for i in range(17)]], v, h=.9, wires=2, every=1.5)
    zl = Z(88.9); C.lathe([(.9, 0), (.9, 1.0), (1.2, 1.55), (1.2, 1.62), (0, 1.62)], 0, PH, zl, 'y', 30, 'grey'); light36(C, 0, PH+1.62, zl, 0, .1)                    # the lamp behind it


# ---- her funnels --------------------------------------------------------------------------------------------------------------
def funnels(out):
    A = P('Funnel_Forward'); out.append(A)
    B0 = y(113.4); c = tr(112.0, 105.6, 7.7, m=.5, a=.8); A.prism(mirror(c), B0-.04, y(114.6), 'grey', bottom=False, top=False); top = smoke_cap(A, Z(112.0), Z(105.6), 7.7*FT, y(114.6), (y(119.6), y(128.6)), Z(107.1), Z(109.0), 1.62, 1.95); A.tube([(x*1.01, y(114.6), z) for x, z in mirror(c)], .05, 6, 'grey', closed=True)
    skirt(A, c, B0, 1.0)
    # the after one stands in a casing of its own from her second level up
    C = P('Funnel_After'); out.append(C); h = tr(134.0, 126.1, 8.2, m=.5, a=.8); T0 = y(111.9); C.prism(mirror(h), FB-.02, T0, 'grey', bottom=False, top=False); C.prism(mirror(h), T0-.001, T0, 'grey', bottom=False); [C.tube([(x*1.003, v, z) for x, z in mirror(h)], .035, 5, 'grey', closed=True) for v in (FB+.04, NB, PH, U1, y(105.4), T0)]
    k = tr(133.6, 127.0, 7.6, m=.5, a=.8); C.prism(mirror(k), T0-.02, y(113.6), 'grey', bottom=False, top=False); top2 = smoke_cap(C, Z(133.6), Z(127.0), 7.6*FT, y(113.6), (y(117.4), y(126.6)), Z(128.6), Z(130.5), 1.62, 1.95); skirt(C, h, T0, .0)
    # the walkway round its fore side with a lamp out on either beam, the screened intakes, its ladders
    vl = y(108.4); o = [(8.1*math.cos(t)*FT*1.42 if i else 10.4*FT, Z(128.6)+(3.6*1.2192)*math.sin(t)) for i, t in enumerate([pi/2*i/9 for i in range(10)])]; o[-1] = (0, o[-1][1]); ow = [(7.4*FT, Z(129.4)), (10.4*FT, Z(129.4))]+o; deck_plate(C, mirror(ow), vl, .09, 'dark'); lines_on(C, [(x*.97, z) for x, z in mirror(ow[2:])], vl, every=1.4)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; x, z = sg*11.6*FT, Z(128.6); p_ = ring_of(x, z, 1.35, n=28); C.prism(p_, vl-.12, vl-.02, 'grey', top=False); C.prism(p_, vl-.021, vl+.003, 'deck', bottom=False); g = D(110); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); shield(C, ring_of(x, z, 1.35, a0, a0+2*pi-g, 22), vl-.12, vl+.55, every=1.1); LAMPS.append((x, vl+.02, z, sg))
        for e in (-.8, .8): C.rod((x+sg*.7, vl-.12, z+e*.6), (sg*8.0*FT, vl-1.9, z+e*.7), .06, 6, 'grey')
        C.rungs(sg*8.2*FT, FB+.3, vl+.2, Z(130.6), X, .42, .34, .11); q = [(a, b) for a, b in h if Z(131.4) < b < Z(128.2)]; intake(C, (8.17*FT, Z(131.2)), (8.17*FT, Z(128.9)), y(100.0), y(106.4), 3, 2, (sg,)); intake(C, (8.17*FT, Z(129.9)), (8.17*FT, Z(128.0)), PH+.9, y(97.4), 3, 1, (sg,)); intake(A, (8.38*FT, Z(108.6)), (8.38*FT, Z(105.4)), y(99.6), y(104.8), 4, 2, (sg,)); intake(A, (8.38*FT, Z(108.6)), (8.38*FT, Z(105.4)), y(107.2), y(112.2), 4, 2, (sg,))
        x, z = sg*8.8*FT, Z(133.0); tub(C, x, y(92.7), z, .9, 1.08, n=22, floor=.1); mk51(C, x, y(92.7), z, sg*2.0); bracket(C, (sg*4.6*FT, z), (x+sg*.7, z), y(92.7)-.1, 1.2, .07); C.prism(side([(4.2*FT, z-.8), (8.6*FT, z-.8), (8.6*FT, z+.8), (6.0*FT, z+.8)], sg), y(92.7)-.09, y(92.7)-.01, 'grey')
        for f, r in ((132.6, .13), (127.6, .1)): w = next(a for a, b in h if b >= Z(f)); C.tube([(sg*(w+r*.7), FB+.6, Z(f)), (sg*(w+r*.7), y(110.6), Z(f)), (sg*(w*.9), y(112.6), Z(f))], r, 9, 'grey'); [C.cube(.12, .06, r*2+.12, sg*(w+.04), y(e), Z(f), 'grey') for e in (82, 90, 98, 106)]


def skirt(p, half, v, d):
    """The lip of the plate her uptakes come up through, a rail round it."""
    o = mirror([(x*1.06, z) for x, z in half]); p.tube([(x, v, z) for x, z in o], .06, 6, 'grey', closed=True)


# ---- her masts -------------------------------------------------------------------------------------------------------------------
YF, YA = y(160.9), y(151.6); ZF, ZA = Z(105.35), Z(134.75)


def masts(out):
    M_ = P('Foremast'); out.append(M_); pole(M_, (0, U3, ZF), (0, YF, ZF), table([(U3, .3), (U6, .26), (YF, .2)])); M_.lathe([(.5, 0), (.5, .06), (.34, .1), (.34, .2), (0, .2)], 0, U3, ZF, 'y', 22, 'grey')
    for q in (-1, 1): M_.tube([(q*2.3, U3+.05, Z(106.9)), (q*.16, y(134), ZF)], .11, 10, 'grey'); M_.rod((q*1.5, y(120.5), Z(106.45)), (0, y(122), ZF), .05, 6, 'grey')
    o = ring_of(0, ZF, 1.05, n=22); deck_plate(M_, o, YF+.05, .07, 'dark'); lines_on(M_, [(x*.95, ZF+(z-ZF)*.95) for x, z in o+[o[0]]], YF+.05, h=.9, wires=2, every=1.1); [M_.rod((.9*math.cos(a), YF, ZF+.9*math.sin(a)), (0, YF-1.3, ZF), .035, 5, 'grey') for a in (.8, 2.4, 3.9, 5.5)]; radar_sk(M_, 0, YF+.06, ZF)
    v = y(143.5); us.yard_on(M_, v, ZF-.32, 5.8, .09); [M_.rod((q*3.6, v, ZF-.32), (0, v-1.7, ZF), .045, 6, 'grey') for q in (-1, 1)]; us.yard_on(M_, y(156.0), ZF-.26, 2.6, .06, (.4, .7))
    M_.beam((0, U6-.2, ZF-.2), (0, U6+1.2, ZF-3.6), .12, .16, 'grey'); [M_.rod((q*.25, U6-1.6, ZF-.2), (0, U6+1.0, ZF-3.4), .05, 6, 'grey') for q in (-1, 1)]                 # the outrigger her backstay leads to
    for s, k in ((1, .55), (1, .85), (-1, .55), (-1, .85)): M_.lathe([(.05, 0), (.05, .5), (.09, .52), (.09, .7), (0, .74)], s*5.8*k, v+.06, ZF-.32, 'y', 10, 'dark')
    N = P('Mainmast'); out.append(N); b = y(111.4); pole(N, (0, b, ZA), (0, YA-1.0, ZA), table([(b, .27), (YA, .19)])); N.box(1.5, .12, 1.2, 0, b, ZA+.2, .03, 'grey'); N.beam((-.55, b-.05, ZA+.1), (-.3, b-1.6, ZA+1.15), .1, .14, 'grey'); N.beam((.55, b-.05, ZA+.1), (.3, b-1.6, ZA+1.15), .1, .14, 'grey')
    for q in (-1, 1): N.tube([(q*.1, y(131), ZA+.1), (q*.9, y(119.2), Z(132.2))], .09, 9, 'grey')
    v = y(140.4); us.yard_on(N, v, ZA-.28, 5.1, .08); [N.rod((q*3.0, v, ZA-.28), (0, v-1.5, ZA), .04, 6, 'grey') for q in (-1, 1)]; N.tube([(0, y(141.6), ZA), (0, y(142.2), ZA-3.6)], .07, 8, 'grey'); N.rod((0, y(148), ZA), (0, y(142.1), ZA-3.2), .014, 4, 'rail')                       # the battle gaff
    o = ring_of(0, ZA, .82, n=20); N.lathe([(.2, -.5), (.75, -.06), (.8, 0), (0, 0)], 0, YA-1.0, ZA, 'y', 24, 'grey'); lines_on(N, [(x*.95, ZA+(z-ZA)*.95) for x, z in o+[o[0]]], YA-1.0, h=.85, wires=2, every=1.0); N.lathe([(.14, 0), (.12, .9), (0, .9)], 0, YA-1.0, ZA, 'y', 14, 'grey'); radar_sg(N, 0, YA-.1, ZA, 2.6)
    [N.rungs(0, b+.4, YA-1.2, ZA-.2, 'z-', .4, .34, .1), M_.rungs(0, U3+.4, YF-.2, ZF-.22, 'z-', .4, .34, .1)]
    for f, x, h in ((153.0, 1.6, 7.0), (133.0, -2.0, 0)): whip9(N, x, FB, Z(152.0), h) if h else None


# ---- her after superstructure ------------------------------------------------------------------------------------------------------
def after(out):
    B = P('After_Control'); out.append(B); a3 = y(84.0); o = O(D3A); q = O([(7.9, 145.4), (7.9, 140.9)]); house(B, mirror(q), FB, a3, lip=.05); ports(B, q[0], q[1], FB+1.4, (.2, .8), .17); doors(B, q[0], q[1], FB+.15, (.5,), .7, 1.6)
    aft = o[:7]; e = [(-x, z) for x, z in reversed(aft)]; shield(B, [(-x, z) for x, z in reversed([])]+([]), 0, 0) if False else None; sh = list(reversed([(-x, z) for x, z in aft[:4]])); sh = [(-x, z) for x, z in reversed(aft[:4])]+aft[:4]; shield(B, sh, FB-.11, FB+1.28, every=1.3)
    for sg in (1, -1): lines_on(B, [(sg*x*.985, z) for x, z in o[4:7]], FB, every=1.6)
    # the after heavy anti-aircraft director low on its tube
    z = Z(150.0); v = y(83.6); tube_house(B, z, FB, v, 4.7*FT, rings=(FB+1.2,), door=.6, rungs=-.7); mk37(B, 0, v, z); mk22(B, 1.85, v+3.95, z-.1); B.beam((.95, v+3.97, z-.35), (1.85, v+3.97, z-.3), .09, .09, 'grey')
    # her main battery's after director on its coned tower, a light director out on either side
    z = Z(142.4); vd = y(102.6)-.84; B.loft([[(r*math.cos(2*pi*i/44), w, zz+r*math.sin(2*pi*i/44)) for i in range(44)] for w, r, zz in ((a3, 2.32, z-.15), (y(97.4), 1.62, z), (y(98.4), 1.5, z), (vd-.04, 1.5, z))], 'grey'); mk38(B, 0, vd, z, -1); B.tube([(2.33*math.cos(t), a3+.05, z-.15+2.33*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]], .045, 5, 'grey', closed=True)
    r = lambda w: lerp(2.32, 1.62, (w-a3)/(y(97.4)-a3)); B.push(T(0, 0, z-.1) @ RY(pi*.9)); B.door(0, a3+.14, 2.27, 'z+', .62, 1.5); [B.tube([(-.2, w, r(w)-.03), (-.2, w, r(w)+.12), (.2, w, r(w)+.12), (.2, w, r(w)-.03)], .016, 4, 'rail') for w in [a3+.4+.35*k+1.7 for k in range(9)]]; B.pop()
    for sg in (1, -1):
        x, zt, w = sg*12.9*FT, Z(141.0), y(88.4); tub(B, x, w, zt, 1.2, 1.12, n=24, floor=.1); mk51(B, x, w, zt, sg*pi/2); B.prism(side([(1.9, z-.6), (12.4*FT, zt-1.0), (12.4*FT, zt+1.0), (1.9, z+1.0)], sg), w-.09, w-.015, 'grey'); [B.rod((x-sg*.1, w-.1, zt+e), (sg*7.8*FT, a3+.05, zt+e*.8), .055, 6, 'grey') for e in (-.6, .6)]; lines_on(B, [(sg*1.95, z+.95), (sg*9.4*FT, zt+.9)], w-.015, h=.95, wires=2, every=1.2)
        lookout(B, sg*8.0*FT, FB, Z(148.6), sg*2.2); pelorus(B, sg*6.6*FT, FB, Z(151.2)); signal12(B, sg*7.8*FT, FB, Z(138.4), sg*pi/2); B.locker(sg*5.6*FT, FB, Z(136.6), 1.5, .95, .6, sg*pi/2, 'grey'); B.rungs(sg*7.9*FT, FB+.2, a3+.1, Z(141.5), 'x+' if sg > 0 else 'x-', .42, .33, .11)
        lines_on(B, [(sg*7.6*FT, Z(145.2)), (sg*7.6*FT, Z(141.2))], a3, every=1.2)
    five_drill(B, 0, FB, Z(138.6))


def five_drill(p, x, v, z):
    """The gunners' loading drill machine: a breech's dummy on a stand."""
    p.box(1.5, .1, 2.2, x, v+.05, z, .02, 'grey'); [p.side([(z-.5, v+.1), (z+.5, v+.1), (z+.25, v+1.0), (z-.25, v+1.0)], .08, x+q*.45, mat='grey') for q in (-1, 1)]; p.box(.6, .6, 1.5, x, v+1.15, z, .05, 'grey'); p.cyl(.16, 1.1, x, v+1.2, z+1.2, 'z', 14, .02, 'dark'); p.box(.4, .1, .8, x+.6, v+.9, z-.3, .02, 'grey')


# ---- the tubs of her other guns ------------------------------------------------------------------------------------------------------
def guns_about(out):
    A = P('Gun_Tubs'); out.append(A)
    def quad(sg, i, gap, base):
        w, f, v, _ = QD[i]; x, z = sg*w*FT, Z(f); R = QR[i]*FT; a, d = gap; a = a if sg > 0 else -a; v = at(w, f, v); n = 44
        A.lathe([(R-.02, base-v), (R-.02, .0), (R-.05, .05), (0, .05)], x, v, z, 'y', n, 'grey'); A.lathe([(R-.06, .054), (0, .054)], x, v, z, 'y', n, 'deck'); a0, a1 = a+d/2, a+2*pi-d/2; shield(A, ring_of(x, z, R, a0, a1, n), v-.02, v+1.6, every=1.4); lockers(A, x, v+.05, z, R, 11, a0+.1, a1-.1, .7, .62); seat4(A, x, v+.04, z)
    for sg in (1, -1):
        quad(sg, 0, (-pi/2, D(30)), y(54)); quad(sg, 7, (-pi/2, D(30)), y(50.5)); quad(sg, 8, (-2.2, D(34)), y(51.5))
        # abreast the bridge: over the edge of the first deck, corbelled up from her side house
        w, f, v, _ = QD[1]; x, z = sg*w*FT, Z(f); R = QR[1]*FT; o = ring_of(x, z, R, n=44); deck_plate(A, o, v+.02, .13); g = D(40); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); shield(A, ring_of(x, z, R, a0, a0+2*pi-g, 40), v-.11, v+1.55, every=1.4); lockers(A, x, v+.02, z, R, 10, a0+.1, a0+2*pi-g-.1, .7, .62); seat4(A, x, v+.02, z)
        for e in (-1.2, 0, 1.2): bracket(A, (sg*43.2*FT, z+e), (sg*(w*FT+math.sqrt(R*R-e*e)-.05), z+e), v-.11, 1.3, .07)
        # by her after funnel, on the second deck
        w, f, v, _ = QD[6]; x, z = sg*w*FT, Z(f); R = QR[6]*FT; o = ring_of(x, z, R, n=44); deck_plate(A, o, v+.02, .13); g = D(46); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); shield(A, ring_of(x, z, R, a0, a0+2*pi-g, 40), v-.11, v+1.55, every=1.4); lockers(A, x, v+.02, z, R, 9, a0+.2, a0+2*pi-g-.2, .7, .62); seat4(A, x, v+.02, z)
        for t in (.5, 1.1, 1.7, 2.2): cx, cz = x+sg*math.sin(t)*R, z-math.cos(t)*R; bracket(A, (x+sg*math.sin(t)*R*.55, z-math.cos(t)*R*.55), (lerp(x, cx, .98), lerp(z, cz, .98)), v-.11, .9, .06)
        x, z = sg*OE[17][0]*FT, Z(OE[17][1]); deck_plate(A, ring_of(x, z, 1.5, n=26), S2+.012, .1); oerlikon_seat(A, x, S2+.01, z); g = D(110); a0 = (-1.0+g/2 if sg > 0 else 1.0+g/2); light_shield(A, ring_of(x, z, 1.5, a0, a0+2*pi-g, 20), S2)
        # the light guns' galleries: five along her waist, two forward of them, two over on the second deck
        for w0, w1, f0, f1, v, ids, base in ((37.6, 47.2, 122.6, 109.95, S1, range(10, 15), 39.4), (45.2, 54.0, 99.05, 93.85, S1, (8, 9), 45.2), (26.9, 36.9, 123.2, 117.7, S2, (15, 16), 27.0)):
            o = O([(w0, f0), (w1-3, f0), (w1-.9, f0-.25), (w1, f0-.8), (w1, f1+.8), (w1-.9, f1+.25), (w1-3, f1), (w0, f1)]); p_ = side(o, sg); deck_plate(A, p_, v+.012, .11); sc = o[1:-1]; light_shield(A, side(sc, sg), v+.012, 1.2)
            for i in ids: x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(A, x, v+.012, z); ready_box(A, sg*(w0+1.9)*FT, v+.012, z, 1.3, .85, .5, -sg*pi/2 if False else sg*pi/2)
        for f in (98.4, 96.4, 94.4): bracket(A, (sg*44.4*FT, Z(f)), (sg*53.4*FT, Z(f)), S1-.1, 1.2, .07)
        # her main deck's: three abreast Turret 2 behind one screen, two abreast Turret 3
        for i in (2, 3, 4, 18, 19): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(A, x, MD(x, z), z)
        s = O([(43.0, 78.0), (46.4, 78.1), (49.4, 77.3), (50.4, 76.2), (49.4, 75.2), (41.6, 72.4), (35.2, 69.7), (32.6, 69.3), (29.4, 69.7), (27.8, 70.6)]); s = [(min(a, ME(b)-.25), b) for a, b in s]; light_shield(A, side(s, sg), MD, 1.2); ready_box(A, sg*39.0*FT, MD(12, Z(75.4)), Z(75.6), 1.3, .85, .5, sg*1.2); ready_box(A, sg*31.4*FT, MD(9.5, Z(72.8)), Z(72.9), 1.3, .85, .5, sg*1.0)
        s = O([(38.0, 162.6), (44.6, 162.6), (47.2, 162.0), (48.0, 161.0), (48.0, 158.7), (47.2, 157.7), (44.6, 157.1), (38.0, 157.1)]); light_shield(A, side(s, sg), MD, 1.2); [ready_box(A, sg*38.2*FT, MD(11.6, Z(f)), Z(f), 1.3, .85, .5, sg*pi/2) for f in (161.2, 158.4)]


# ---- her waist -------------------------------------------------------------------------------------------------------------------
def waist(out):
    A = P('Waist'); out.append(A)
    for sg in (1, -1):
        for f in (115.6,):                                                       # her whaleboats, chocked down inboard of her rail
            z = Z(f); x = sg*48.2*FT; v = MD(14.7, z)+.62; A.whaleboat(x, v, z, yaw=0, cover=sg < 0, gripes=(-2.4, 2.4)); [A.side([(z+e-.12, v-.62), (z+e+.12, v-.62), (z+e+.12, v+.18), (z+e-.12, v+.18)], 1.5, x, mat='wood') for e in (-2.0, 2.0)]
            for e in (-3.2, 3.2): a = sg*(ME(z)-.5); A.lathe([(.22, 0), (.22, .1), (.14, .3), (.13, .9), (0, .9)], a, MD(16, z), z+e, 'y', 14, 'grey'); A.tube([(a, MD(16, z)+.2, z+e), (a, v+1.9, z+e), (a-sg*.14, v+2.5, z+e), (a-sg*.5, v+2.85, z+e), (x, v+2.95, z+e*.92)], .1, 10, 'grey'); A.cube(.14, .26, .14, x, v+2.76, z+e*.92, 'dark'); [A.rod((x+o_, v+2.7, z+e*.92), (x+o_, v+1.1, z+e*.86), .014, 4, 'rail') for o_ in (-.05, .05)]
    F = P('Lifelines'); out.append(F)
    for a, b in ((143.4, 80.2), (182.0, 148.8)): K_.lines(F, a, b, 1.8)
    K_.gear(F, (82.0, 94.4, 109.0, 130.6, 141.0, 166.0, 184.0), (84.6, 101.6, 139.0, 164.0, 186.4), (), nets=(103.8, 130.4), rafts=(89.4, 136.4, 166.4, 170.0))


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); K_.barbette(F, 160.8, TT[2][1], 5.72)
    # the light guns abaft Turret 3 behind one screen
    s = O([(23.6, 171.4), (28.0, 171.9), (29.8, 172.7), (29.6, 173.7), (27.4, 174.5), (22.4, 176.0), (22.4, 180.2), (21.2, 181.0), (18.6, 181.3)]); q = s[::-1]; sc = [(-a, b) for a, b in s]+[(a, b) for a, b in q]; light_shield(F, [(a, b) for a, b in reversed(sc)][::-1], MD, 1.2)
    for sg in (1, -1):
        for i in (20, 21, 22, 23): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(F, x, MD(x, z), z)
        for x, f, a in ((20.4, 171.8, .6), (16.0, 171.9, 0), (8.6, 178.2, 0), (2.2, 177.4, pi/2), (12.6, 179.0, pi/2)): ready_box(F, sg*x*FT, MD(x*FT, Z(f)), Z(f), 1.3, .85, .5, a)
        hosereel(F, sg*15.6*FT, MD(4.8, Z(169.6)), Z(169.4), .3*sg, .5, .9)
        # her catapults' turntables, the light directors by the quads right aft
        x, z = sg*28.3*FT, Z(201.4); v = MD(x, z); F.lathe([(1.75, -.1), (1.75, .1), (1.6, .14), (1.6, .2), (0, .2)], x, v, z, 'y', 44, 'grey'); F.bolts(28, 1.68, x, v+.1, z, r=.03)
        x, z = sg*8.86*FT, Z(210.2); v = MD(x, z)+.5; tub(F, x, v, z, 1.12, 1.12, n=24, floor=.52); mk51(F, x, v, z, sg*2.4)
        for f, w, r, hh in ((168.0, 22.0, .55, 1.2), (188.8, 9.4, .5, 1.1), (191.6, 5.0, .4, 1.0), (208.6, 9.0, .34, .95), (184.6, 1.8, .4, 1.0), (195.4, 14.0, .4, 1.0)): mushroom(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        hatch(F, sg*12.4*FT, MD(3.8, Z(176.4)), Z(176.6), 1.0, 1.5); hatch(F, sg*7.4*FT, MD(2.2, Z(192.4)), Z(192.6), 1.0, 1.5); hatch(F, sg*8.4*FT, MD(2.5, Z(204.6)), Z(204.8), .95, 1.2); hatch(F, sg*9.8*FT, MD(3, Z(186)), Z(186.4), 1.0, 1.4)
        for f, w0, l in ((202.0, 8.2, 3.0),): x, z = sg*w0*FT, Z(f); F.box(1.9, .06, l, x, MD(x, z)+.02, z, .02, 'grey')
        x, z = sg*1.0, Z(185.4); F.lathe([(.55, 0), (.55, .12), (.32, .24), (.32, .8), (.55, .92), (.55, 1.04), (0, 1.06)], sg*3.0*FT, MD(1, z), z, 'y', 24, 'grey') if sg > 0 else None
        bitt(F, sg*4.4*FT, MD(1.5, Z(212.6)), Z(212.6), pi/2, .18, .64, .92)
    z = Z(195.0); F.box(3.4, .3, 1.8, 0, MD(0, z)+.12, z, .04, 'grey'); [F.box(.14, .06, 1.7, X, MD(0, z)+.3, z, .01, 'grey') for X in (-1.2, -.4, .4, 1.2)]
    K_.lines(F, 209.0, 182.0, 1.8); K_.gear(F, (198.0, 207.0), (196.0,), ())
    stern_crane(F, 0, MD(0, Z(214.7))+.05, Z(214.7), 0.0, 6.7, 9.0)
    o = [(ME(Z(f))-.12, Z(f)) for f in (214.9, 215.5, 216.0, 216.3)]; lines_on(F, o+[(0, Z(216.42))]+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.5)
    F.tube([(0, MD(0, Z(216.2)), Z(216.2)), (0, MD(0, Z(216.2))+5.6, Z(216.2)-1.1)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, MD(0, Z(216.2))+5.6, Z(216.2)-1.1, 'y', 10, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); vf, va = y(143.5)+.05, y(140.4)+.05; zf, za = ZF-.4, ZA-.3
    for q in (-1, 1):
        for x0, x1 in ((4.9, 4.3), (2.9, 2.5)):
            A, B = Vector((q*x0, vf, zf)), Vector((q*x1, va, za)); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.45*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.05, .95): c = A+(B-A)*t-Vector((0, 4*.45*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        w.rod((q*.14, YF-.4, ZF), (q*1.6, U6+1.3, Z(104.8)), .016, 4, 'rail'); w.rod((q*.1, YA-1.4, ZA), (q*2.2, y(111.9), Z(130.6)), .016, 4, 'rail'); w.rod((q*.1, YA-1.4, ZA-.1), (q*2.0, y(88.4), Z(141.6)), .016, 4, 'rail') if False else None
        for t in (.45, .55, .65, .75): w.rod((q*5.8*t, vf-.1, zf), (q*(4.2+2.0*(t-.45)), FB+.95, Z(103.6)), .008, 3, 'rail')
