"""Steel Currents: Naval Battles. USS Baltimore (CA-68) as she left Mare Island in October
1944: nine 8-inch, twelve 5-inch in twins, twelve quadruple Bofors, two catapults and the
pair of cranes at her square stern.

Off the Navy's booklets of general plans for her and her sister Saint Paul (see
baltimore_lines.py) and the photographs of her of April 1943 to October 1944. Positions
are read off the plans: frames (Z), feet of half-breadth, feet over her base line (y).
Her searchlights are the game's own (shared/lampSeats.js), and so are her catapults' girders."""
from common import *
from hullform import number, FT
from baltimore_lines import L, STATIONS, STERN
from parts import onside, anchor, bilge_keel, rudder
import usn_cruiser as us
import guns as light
from usn_cruiser import *

Z, y = L.z, L.y
P.port_seg = 12
CAM = .022
MD = lambda x, z: L.deck(x, z, CAM)                            # her main deck
ME = L.edge
L1, L2, FB, NB, OB, AD = (y(h) for h in (51.1, 58.0, 65.0, 72.5, 79.7, 86.7))      # her decks forward: first and middle levels, flag, navigating and open bridges, air defence
A2, FC, AAD, SCT = y(57.8), y(65.0), y(71.9), y(78.9)                              # aft: middle level, fire control, air defence, over her secondary conn
DF8, DF5, DA8, DA5 = y(91.2), y(99.1), y(77.1), y(84.9)                            # her directors' roller paths
TUBS, WAIST = y(59.6), y(51.6)                                                     # floors of the quads abreast her funnels, of the light guns' tubs between


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))
def nose(w, f0, f1, n=9, k=1.0):
    """The port half of a rounded end, from (w, f0) round to her centreline at f1."""
    return [(w*math.cos(t)**k if i < n else 0.0, lerp(f0, f1, math.sin(t))) for i, t in enumerate([pi/2*i/n for i in range(n+1)])]


KINDS = {**{k: us.KINDS[k] for k in ('t203b3', 's38t', 'aa4')}, 'aa1': light.KINDS['aa1']}
Q_ = [(19.6, 51.2, None, 1.2, 9.4), (24.4, 77.3, TUBS, pi/2, 9.7), (24.0, 87.4, TUBS, pi/2, 9.7), (25.2, 98.2, TUBS, pi/2, 9.7), (22.6, 114.6, None, 1.9, 9.4)]      # her Bofors a side: hw, frame, floor, rest, tub ft
QF = [(0.0, 21.1, 0, 9.4), (4.6, 164.2, pi, 8.5)]                                  # on her forecastle and her fantail
qy = lambda w, f, up: MD(w*FT, Z(f))+up
F51, F56 = (0, 56.9, y(57.2)), (0, 118.7, y(53.6))
FS = [(23.2, 67.5, L1+.32, 1.15), (24.3, 107.3, y(52.9), 2.0)]
OE = [(4.4, 4.3, None, .35), (9.6, 13.2, None, .6), (18.8, 57.6, L1, .8), (19.8, 62.6, L1, 1.2), (28.0, 81.5, WAIST, 1.3), (28.0, 83.4, WAIST, 1.8), (28.6, 93.2, WAIST, pi/2), (28.4, 101.7, None, 1.7), (28.4, 103.6, None, 1.8),
      (28.0, 122.6, None, 2.0), (28.0, 124.7, None, 2.1), (26.6, 135.2, None, 2.4)]
SEATS = [('t203b3', 'Turret_1', 0, y(48.0), Z(35), 0), ('t203b3', 'Turret_2', 0, y(56.4), Z(46), 0), ('t203b3', 'Turret_3', 0, y(49.4), Z(130), pi),
         ('s38t', 'Five_1', F51[0], F51[2], Z(F51[1]), 0), ('s38t', 'Five_6', F56[0], F56[2], Z(F56[1]), pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, v, a) in enumerate(FS): SEATS.append(('s38t', f'Five_{s}{i+1}', sg*w*FT, v, Z(f), sg*a))
    for i, (w, f, v, a, r) in enumerate(Q_): SEATS.append(('aa4', f'Bofors_{s}{i+1}', sg*w*FT, (qy(w, f, .55) if v is None else v)+.02, Z(f), sg*a))
    for i, (w, f, v, a) in enumerate(OE): SEATS.append(('aa1', f'Oerlikon_{s}{i+1}', sg*w*FT, (qy(w, f, 0) if v is None else v)+.03, Z(f), sg*a))
QFY = (qy(0, 21.1, .45), qy(4, 164.2, 1.15))
SEATS += [('aa4', 'Bofors_F', 0, QFY[0]+.02, Z(21.1), 0), ('aa4', 'Bofors_A', QF[1][0]*FT, QFY[1]+.02, Z(164.2), pi)]

SHEET = {'main': ['t203b3'], 'sec': ['s38t'], 'aa': [
    ('aa4', '40mm Bofors', 40, .26, 3400, 'quad', (-.26, 1.57), ['Twelve quads: one on her forecastle, one on her fantail, a pair abreast No.2,', 'three pairs up on towers abreast her funnels, a pair beside No.56.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', None, ['Twenty-four single Oerlikons, from her bow round her bridge and along', 'her waist to her quarterdeck.'])]}
FIT = dict(seed=68, dense=1.4, bridges=('Bridge', 'Bridge_House', 'Fire_Control', 'After_Control'))
VIEWS = {'bow': ((68, 26, 150), (0, 6, 25), 32), 'quarter': ((-70, 28, -150), (0, 6, -25), 32), 'port': ((262, 14, 0), (0, 9, 0), 44), 'stbd': ((-262, 14, 0), (0, 9, 0), 44), 'top': ((0, 272, 0), (0, 0, .01), 43),
         'bridge': ((30, 26, 56), (0, 13, 16), 34), 'bridgeaft': ((-32, 30, -16), (0, 14, 12), 38), 'fcsl': ((18, 17, 104), (0, 7, 72), 40), 'waist': ((32, 20, -34), (0, 8, -8), 44), 'waist2': ((-32, 20, 14), (0, 8, -8), 44),
         'after': ((28, 24, -62), (0, 11, -30), 38), 'quarterdeck': ((-26, 26, -88), (0, 6, -58), 42), 'stern': ((20, 16, -124), (0, 6, -92), 38), 'under': ((36, -14, -122), (0, -3, -72), 34), 'mast': ((28, 38, 40), (0, 28, 10), 38), 'no2': ((14, 14, 70), (0, 8, 46), 44),
         'bow2': ((16, 4, 124), (0, 4, 92), 34), 'funnels': ((40, 18, 0), (0, 14, -4), 36)}


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=30, camber=CAM, paint=lambda z: 'wood' if Z(161.6) < z < Z(22) else 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); forward(out); bridge(out); tower(out); foremast(out); funnels(out); waist(out); after(out); afterworks(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203b3': 30, 's38t': 30})


# ---- below her waterline ---------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); out.append(K)
    # her skeg: the deadwood standing down under the rise of her after body, rounded up at its heel
    a = [(Z(f), y(L.k(f)+1.2)) for f in (126, 130, 134, 138, 142, 144.6)]; prof = [(Z(126), y(.0)), (Z(140.6), y(-.02)), (Z(141.6), y(.5)), (Z(142.6), y(3.2)), (Z(143.6), y(6.4)), (Z(144.6), y(8.0))]
    K.side(prof+a[::-1][1:-1], .44, 0, mat='hull', c=.14)
    bilge_keel(K, L, Z(102), Z(61), y=lambda z: y(8.6-1.1*((z-Z(81.5))/(Z(61)-Z(81.5)))**2), d=1.0)
    for sg in (1, -1):
        for x0, f0, x1, h0, f1, h1, arms in ((22.2, 113, 23.2, 11.0, 141.6, 8.1, ((139.4, 16.5, 27.0), (130, 17.6, 26.4))), (12.8, 131, 11.4, 9.6, 154.4, 6.9, ((152.2, 5.6, 16.4),))):
            A, B = Vector((sg*x0*FT, y(h0), Z(f0))), Vector((sg*x1*FT, y(h1), Z(f1))); d = B-A; u = d.normalized(); at = lambda f: A+d*((f-f0)/(f1-f0))
            K.tube([A, B], .27, 16, 'hull'); q = f0+(7 if x1 > 15 else 14.5); K.tube([at(f0)+Vector((0, .1, 0)), at(q-1.6), at(q), at(q+.9)], .46, 18, 'hull')
            for f, i, o in arms:
                c = at(f); K.tube([c-u*.9, c-u*.72, c+u*.72, c+u*.9], .45, 18, 'hull')
                for X in (i, o):
                    e = Vector((sg*X*FT, 0, c.z+.1)); e.y = next((v for v in [c.y+.02*k for k in range(500)] if L.half(e.z, v) > X*FT), c.y+2.5)+.2; foil(K, c, e, 1.05, .16)
    rudder(K, [(y(.2), Z(156.4)), (y(8), Z(155.9)), (y(14.6), Z(155.6))], [(y(.2), Z(161.2)), (y(2), Z(161.5)), (y(14.6), Z(161.5))], .74)
    K.lathe([(.5, y(13.5)), (.5, y(16.5))], 0, 0, Z(158), 'y', 20, 'hull')


# ---- on her side ----------------------------------------------------------------------------------------
def at_edge(f): z = Z(f); return ME(z), math.atan2(ME(z-.5)-ME(z+.5), 1.0)
def bul(f): return 1.02 if f < 9.5 else lerp(1.02, .02, ((f-9.5)/4.3)**1.6)         # her bow's bulwark, run out at frame 13.8


def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, y(h), L.z(L.stem(h))+.015) for h in (4, 8, 13, 18, 22, 27, 33, 40, 46, 51)], .07, 8, 'hull')
    # the flared bulwark round her bow, on its knees, with the closed chocks through it
    fs = [13.8, 13.0, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1.1, .4, -.2, -.7, -1.1, -1.4]
    q = [(ME(Z(f))+.01, L.sheer(Z(f)), Z(f), bul(f)) for f in fs]
    for th in (0, .04):
        lo = [(x-th, v-.02, z) for x, v, z, b in q]+[(0, L.sheer(Z(-1.56))-.02, Z(-1.56)-th)]; hi = [(x+.2*b-th, v+b, z+.05*b) for x, v, z, b in q]+[(0, L.sheer(Z(-1.56))+1.02, Z(-1.56)+.34-th)]
        lo += [(-a, b, c) for a, b, c in lo[-2::-1]]; hi += [(-a, b, c) for a, b, c in hi[-2::-1]]; n = len(lo); G = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; F.add(lo+hi, G if th else [g[::-1] for g in G], 'grey')
        if not th: F.tube(hi, .06, 7, 'grey')
    for x, v, z, b in q[2:-3]:
        for sg in (1, -1): F.front([(sg*(x-.03), v), (sg*(x-.62), v+.02), (sg*(x+.2*b-.1), v+b-.12), (sg*(x+.2*b-.03), v+b-.12)], .035, z, mat='grey')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), L.sheer(z)+.012, z) for z in [lerp(Z(165), Z(13.6), i/70) for i in range(71)]], .05, 6, 'grey')                              # her waterway bar
        # rungs up her side, boat booms, scupper pipes, her accommodation ladder housed on its rack
        for f in (43.6, 73.0, 93.6, 150.0):
            z = Z(f); v = y(26); h1 = y(L.d(f)-1.9)
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for f0, f1 in ((117.6, 110.4), (150.4, 141.6)):
            v = lambda z: y(L.d(L.f(z))-2.9); q_ = [(sg*(L.half(z, v(z))+.17), v(z), z) for z in [lerp(Z(f0), Z(f1), i/6) for i in range(7)]]; F.tube(q_, .11, 9, 'wood'); [F.cube(.32, .1, .14, q_[k][0]-sg*.1, q_[k][1]-.13, q_[k][2], 'grey') for k in (0, 3, 6)]
        for f in (28, 40, 55, 70, 86, 100, 118, 134): z = Z(f); h = L.d(f); F.tube([(sg*(L.half(z, y(h-1.9))-.05), y(h-1.9), z), (sg*(L.half(z, y(h-1.9))+.1), y(h-2.1), z), (sg*(L.half(z, y(h-4.5))+.09), y(h-4.5), z)], .055, 6, 'grey')
        z0, z1, x, v = Z(80.4), Z(74.6), sg*(ME(Z(77.5))+.42), y(43.6); F.stairs((x, v-.05, z0), (x, v+.02, z1), .74); [F.beam((sg*(ME(Z(77.5))-.3), v-.18, z), (x+sg*.4, v-.14, z), .08, .1, 'grey') for z in (z0+.3, (z0+z1)/2, z1-.3)]; F.box(1.0, .07, 1.1, x, v, z1+.62, .02, 'grey')
        # propeller guards
        g = [(o, f) for f, o in ((137.2, -.1), (138.2, .5), (139.8, .92), (141.6, 1.0), (143.2, .6), (144.4, -.1))]; v = y(31.2); q_ = [(sg*(L.half(Z(f), v)+o), v, Z(f)) for o, f in g]; F.tube(q_, .1, 8, 'grey')
        F.add([(sg*L.half(Z(f), v+e)-sg*.05, v+e, Z(f)) for e in (.02, -.03) for o, f in g]+[(a, v+e, b) for e in (.02, -.03) for a, _, b in q_], [((i, i+1, 13+i, 12+i) if sg > 0 else (12+i, 13+i, i+1, i)) for i in range(5)]+[((18+i, 19+i, 7+i, 6+i) if sg > 0 else (6+i, 7+i, 19+i, 18+i)) for i in range(5)], 'grey')
        for f in (139.2, 141.0, 142.6): z = Z(f); F.rod((sg*(L.half(z, v+1.2)-.05), v+1.2, z), (sg*(L.half(z, v)+.8), v, z), .05, 6, 'grey')
        # the degaussing cable's run along her sheer strake
        F.tube([(sg*(L.half(z, y(L.d(L.f(z))-2.1))+.02), y(L.d(L.f(z))-2.1), z) for z in [lerp(Z(163), Z(4), i/60) for i in range(61)]], .045, 5, 'grey')
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, L, '68', Z(10.4), y(40.0), 1.0); number(N_, L, '68', Z(156.5), y(37.5), .8)


def edge_lines(F, f0, f1, step=1.6, **k):
    """Her lifelines along her deck's edge, frames f0 to f1."""
    n = max(2, round(abs(Z(f0)-Z(f1))/step/4)); zz = [lerp(Z(f0), Z(f1), i/n) for i in range(n+1)]
    for sg in (1, -1): lines_on(F, [(sg*(ME(z)-.12), z) for z in zz], lambda x, z: MD(x, z)-.01, every=step+.4, **k)


def deck_gear(F, chocks, bitts, vents):
    for sg in (1, -1):
        for f in chocks: e, a = at_edge(f); chock(F, sg*(e-.24), MD(e-.2, Z(f)), Z(f), -sg*a, 1.1, .44)
        for f in bitts: e, a = at_edge(f); bitt(F, sg*(e-1.05), MD(e-1, Z(f)), Z(f), -sg*a, .18, .64, .92)
        for f, w, r, hh in vents: mushroom(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)


def barbette(p, f, y1, r=11.1*FT, r1=None):
    """The armoured ring under a turret, flaring to the turret's foot."""
    z = Z(f); r1 = r1 or r; y0 = MD(0, z)-.5
    p.lathe([(r, y0), (r, MD(0, z)+.02), (r1, y1-.12), (r1+.05, y1-.09), (r1+.05, y1-.02), (r1-.1, y1), (0, y1)], 0, 0, z, 'y', 64, 'grey')
    for k in range(6): a = 2*pi*(k+.5)/6; F = lambda e: (e*math.cos(a), z+e*math.sin(a)); p.beam((F(r+.004)[0], MD(0, z)-.1, F(r+.004)[1]), (F(r1+.004)[0], y1-.14, F(r1+.004)[1]), .16, .02, 'grey')
    p.tube([(math.cos(t)*(r+.03), MD(math.cos(t)*r, z+math.sin(t)*r)+.03, z+math.sin(t)*(r+.03)) for t in [2*pi*k/48 for k in range(48)]], .05, 5, 'grey', closed=True)


def oerlikon_seat(p, x, v, z): p.lathe([(.55, -.08), (.55, .03), (0, .03)], x, v, z, 'y', 28, 'grey')


def flared(p, x, z, v, r, h, lift, n=36, gap=None, foot=.74):
    """A quad's tub standing low on her deck: a drum, the plating flared out from it to the splinter shield."""
    b = MD(x, z)-.25; p.lathe([(r*foot, b-v), (r*foot, -.42), (r-.02, -.06), (r-.02, 0), (0, 0)], x, v, z, 'y', n, 'grey'); p.lathe([(r-.05, .004), (0, .004)], x, v, z, 'y', n, 'deck')
    a0, a1 = (0, 2*pi) if gap is None else (gap[0]+gap[1]/2, gap[0]+2*pi-gap[1]/2); shield(p, ring_of(x, z, r, a0, a1, n), v-.04, v+h, closed=gap is None, every=1.45)
    for k in range(10):
        a = a0+(k+.5)*(a1-a0)/10; p.locker(x+(r-.21)*math.sin(a), v+h*.52, z-(r-.21)*math.cos(a), .72, h*.62, .2, math.atan2(-math.sin(a), math.cos(a)), 'grey')


# ---- her forecastle ---------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, Z(6.3), y(45.2), 1.05)
    for sg in (1, -1):
        h, w = (sg*2.05, Z(8.1)), (sg*1.02, Z(16.3)); n = 14
        F.cable([(lerp(h[0], w[0], i/n), MD(lerp(h[0], w[0], i/n), lerp(h[1], w[1], i/n))+.1, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*.9, MD(0, Z(17.2))+.35, Z(17.0))], .068)
        F.lathe([(.48, 0), (.48, .14), (.32, .24), (.2, .24), (.2, .02), (0, .02)], sg*2.12, MD(2.1, Z(7.7)), Z(7.7), 'y', 22, 'grey')
        for f in (10.4, 13.4): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.38, .28, .8, xx, MD(1, z)+.16, z, .04, 'grey'); F.beam((xx, MD(1, z)+.28, z), (xx, MD(1, z)+.54, z-.32), .07, .07, 'dark'); F.beam((xx, MD(1, z)+.03, z-.4), (xx*.95, MD(1, z)+.03, z-1.7), .11, .05, 'dark')
        # wildcats and capstans, their brakes' standards
        for x, z, k in ((sg*1.06, Z(16.75), 1.0), (sg*2.66, Z(16.75), .62)):
            v = MD(x, z); s = k; F.lathe([(a*s, b*(.55+.45*s)) for a, b in ((.82, -.03), (.82, .07), (.66, .12), (.56, .22), (.4, .34), (.36, .68), (.42, .92), (.6, 1.04), (.6, 1.16), (.48, 1.26), (0, 1.28))], x, v, z, 'y', 30, 'grey')
            for i in range(8): a = 2*pi*i/8; F.beam((x+.39*s*math.cos(a), v+.3*s, z+.39*s*math.sin(a)), (x+.44*s*math.cos(a), v+.9*s, z+.44*s*math.sin(a)), .06, .06, 'grey')
        for x in (.42, 1.25): F.lathe([(.12, 0), (.1, .72), (0, .74)], sg*x, MD(x, Z(18.6)), Z(18.6), 'y', 12, 'grey'); F.handwheel(.25, sg*x, MD(x, Z(18.6))+.84, Z(18.6), ax='y', mat='dark', knob=False)
        # the light guns' tubs in her eyes and abaft her hawse
        for (ww, f, _, _), r in ((OE[0], 1.16), (OE[1], 1.36)):
            x, z = sg*ww*FT, Z(f); v = MD(x, z); oerlikon_seat(F, x, v, z); g = D(80); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); pts = ring_of(x, z, r, a0, a0+2*pi-g, 16)
            q = pts; F.wall(q, lambda a, b: MD(a, b)-.03, lambda a, b: v+1.16, .035); F.tube([(a, v+1.16, b) for a, b in q], .045, 6, 'grey')
            for a, b in q[1::3]: c = Vector((x-a, 0, z-b)).normalized(); F.beam((a+c.x*.07, v, b+c.z*.07), (a+c.x*.07, v+1.1, b+c.z*.07), .04, .08, 'grey')
        ready_box(F, sg*4.4, MD(4.4, Z(19.6)), Z(19.6), 1.1, .8, .55, sg*.12); mushroom(F, sg*2.6, MD(2.6, Z(19.4)), Z(19.4), .42, 1.0)
        # life rafts racked and rolled nets in their baskets along her side, paravanes on their chocks
        z = Z(17.4); e, a = at_edge(17.4); netbasket(F, sg*(e-.7), MD(e-.7, z), z, 3.2, .72, .7, -sg*a)
        paravane(F, sg*(ME(Z(41.6))-1.5), MD(6.5, Z(41.6)), Z(41.6), sg*.06); z = Z(37.4); e, a = at_edge(37.4); netbasket(F, sg*(e-.72), MD(e-.7, z), z, 3.0, .72, .7, -sg*a)
        for f in (29.6, 31.0): e, a = at_edge(f); F.push(T(sg*(e-1.35), MD(e-1.3, Z(f))+.2, Z(f)) @ RY(-sg*a)); raft_flat(F, 0, 0, 0, 1.5, 1.45 if f > 30 else 1.45, .17); F.pop()
        hosereel(F, sg*1.5, MD(1.5, Z(27.6)), Z(27.4), sg*.4, .42, .7); vent_goose(F, sg*4.6, MD(4.6, Z(26.4)), Z(26.4), .85, .14, pi)
        for f in (40.2,): mushroom(F, sg*3.9, MD(3.9, Z(f)), Z(f), .6, 1.15)
    edge_lines(F, 43.4, 14.4, 1.7); deck_gear(F, (16.4, 24.6, 31.9, 44.0), (10.6, 28.6, 44.2), ((23.6, 13.0, .28, .9), (33.0, 19.5, .24, .75)))
    bitt(F, 0, MD(0, Z(6.4)), Z(6.4), pi/2, .17, .62, .85)
    for x, f, w, l in ((0, 8.4, 1.0, 1.3), (0, 1.9, .8, 1.0), (1.5, 28.0, .9, 1.2), (0, 13.6, .8, 1.0), (-1.2, 40.6, .95, 1.3)): hatch(F, x, MD(x, Z(f)), Z(f), w, l)
    a, b = Z(-1.35), MD(0, Z(-1.3)); F.tube([(0, b, a-.3), (0, b+5.4, a+.15)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .08), (0, .12)], 0, b+5.4, a+.15, 'y', 10, 'grey'); [F.rod((q*.7, b+.1, a-1.3), (0, b+3.0, a-.03), .03, 5, 'grey') for q in (-1, 1)]
    # her forward quad's tub: many-sided, on the deck, its entrance aft
    flared(F, 0, Z(21.1), QFY[0], 9.4*FT, 1.12, .45, 20, gap=(0, D(38)), foot=.86); ready_box(F, 3.6, MD(3.6, Z(24.2)), Z(24.0), 1.3, .9, .6, .3); ready_box(F, -3.6, MD(3.6, Z(24.2)), Z(24.0), 1.3, .9, .6, -.3); mk51(F, 0, MD(0, Z(24.5)), Z(24.6), 0)
    barbette(F, 35, y(48.0)); barbette(F, 46, y(56.4), 9.9*FT, 11.0*FT)


# ---- her deckhouses forward ------------------------------------------------------------------------------------------
H0 = [(6.9, 81.0), (6.9, 73.6), (28.0, 73.6), (28.0, 65.7), (22.4, 65.7), (22.4, 60.1), (8.6, 54.0), (4.6, 53.0)]
COMM = [(28.4, 74.2), (28.4, 70.9), (31.3, 70.4), (31.3, 66.0), (28.4, 65.3), (22.9, 64.9), (22.9, 60.0), (4.8, 52.2)]
H1 = [(7.0, 77.0)]+nose(7.0, 65.0, 62.1)


def forward(out):
    A = P('Deckhouse_Forward'); out.append(A); o = M(H0); lo = lambda x, z: MD(x, z)-.06
    A.prism(o, lo, L1-.02, 'grey', top=False, bottom=False); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in o], .05, 5, 'grey', closed=True); deck_plate(A, M(COMM), L1, .14, 'wood'); q = O(H0)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; v = L1-.95
        for f in (72.4, 71.0, 69.2, 67.9, 66.6): A.port(sg*(28*FT+.01), v, Z(f), X, .17)
        for f in (64.6, 62.8, 61.4): A.port(sg*(22.4*FT+.01), v, Z(f), X, .17)
        A.door(sg*22.4*FT, MD(6.9, Z(63.8))+.25, Z(63.8), X, .74, 1.65); A.door(sg*28*FT, MD(8.6, Z(70.2))+.25, Z(70.2), X, .74, 1.65); A.door(sg*24.8*FT, MD(7.6, Z(65.7))+.25, Z(65.7), 'z+', .7, 1.6); A.door(sg*12*FT, MD(4, Z(73.6))+.25, Z(73.6), 'z-', .74, 1.65); [A.port(sg*w*FT, v, Z(73.6)-.01, 'z-', .17) for w in (16.5, 21, 25)]
        # knees under the wing abreast each mount, the stairs up aft and forward
        for f in (72.0, 69.8, 67.5, 66.6): bracket(A, (sg*28*FT, Z(f)), (sg*(31.1 if f < 70.4 else 28.4)*FT, Z(f)), L1-.14, .75, .06) if f < 70.4 else None
        A.stairs((sg*17.0*FT, MD(5.2, Z(76.6)), Z(76.9)), (sg*17.0*FT, L1, Z(74.3)), .78); A.stairs((sg*12.6*FT, MD(3.8, Z(51.4)), Z(51.7)), (sg*12.6*FT, L1, Z(54.4)), .72) if False else None
        for t in (.3, .55, .8): x, z, w = wallspot(q[5], q[6], t); A.port(sg*x, v, z, sg*w, .17)
        x, z, w = wallspot(q[5], q[6], .12); A.push(T(sg*x, MD(x, z)+.25, z) @ RY(sg*w)); A.door(0, 0, 0, 'z+', .72, 1.62); A.pop()
        # Carley floats on edge along her house's side, baskets of nets under the wing
        raft_rack(A, sg*22.6*FT, MD(6.9, Z(61.9)), Z(61.95), sg*pi/2, 1.2, 1.4, 2.0); netbasket(A, sg*(28*FT+.36), L1-.86, Z(71.6), 2.2, .5, .6); mushroom(A, sg*20.2*FT, L1, Z(72.6), .5, 1.0)
        # the light guns' screen round the fore end of the level
        c = O(COMM[6:]); c = [(sg*a, b) for a, b in c]; shield(A, c if sg > 0 else c[::-1], L1-.14, L1+1.15, every=1.4)
        for ww, f, _, _ in OE[2:4]: oerlikon_seat(A, sg*ww*FT, L1, Z(f))
        ready_box(A, sg*14.6*FT, L1, Z(60.4), 1.4, .95, .6, sg*pi/2); ready_box(A, sg*13.6*FT, L1, Z(64.6), 1.4, .95, .6, sg*pi/2); hosereel(A, sg*9.0*FT, L1, Z(62.6), sg*.9, .4, .6); A.locker(sg*16.6*FT, L1+.45, Z(73.4), 1.6, .9, .6, 0, 'grey')
        A.lathe([(2.45, -.1), (2.45, .3), (2.3, .33), (0, .33)], sg*FS[0][0]*FT, L1, Z(FS[0][1]), 'y', 48, 'grey')
    A.door(0, MD(0, Z(53))+.25, Z(53.0), 'z+', .74, 1.6); [A.port(s*1.0, L1-.95, Z(53)+.01, 'z+', .16) for s in (-1, 1)]
    A.prism([(4.8*FT, Z(52.2)+.0), (4.8*FT, Z(52.2)-.04), (-4.8*FT, Z(52.2)-.04), (-4.8*FT, Z(52.2))], L1-.14, L1+1.15, 'grey')
    rails(A, [(x*.99, z) for x, z in M(COMM)], L1, holes=[(sg*17.0*FT, Z(74.2), .8) for sg in (1, -1)]+[(0, Z(74.2), 14*FT), (0, Z(56), 27.5*FT)], every=1.9)
    # the round house under her superfiring five-inch, and its own low screen
    r = 9.4*FT; A.lathe([(r, 0), (r, F51[2]-L1-.34), (r+.28, F51[2]-L1-.2), (r+.28, F51[2]-L1), (0, F51[2]-L1)], 0, L1, Z(F51[1]), 'y', 48, 'grey')
    for a in (-2.4, 2.4): A.push(T(r*math.sin(a), L1+.14, Z(F51[1])+r*math.cos(a)) @ RY(a)); A.door(0, 0, 0, 'z+', .62, 1.38); A.pop()
    for a in (-1.2, -.5, .5, 1.2): A.push(T(0, 0, Z(F51[1])) @ RY(a)); A.rungs(0, L1+.2, F51[2], r, 'z+', .4, .33, .1) if abs(a) > 1 else A.port(0, L1+1.1, r+.005, 'z+', .16); A.pop()
    # the quads beside No.2 on their drums at her deck's edge
    for sg in (1, -1):
        w, f, _, _, r = Q_[0]; x, z = sg*w*FT, Z(f); flared(A, x, z, qy(w, f, .55), r*FT, 1.14, .55, 14, gap=((-pi/2 if sg > 0 else pi/2), D(46)), foot=.72); ready_box(A, sg*11.4*FT, MD(3.4, Z(50.2)), Z(50.0), 1.4, .95, .6, sg*pi/2); vent_goose(A, sg*27.2*FT, MD(8, Z(48.0)), Z(47.8), 1.0, .16, 0)
    # the house over it, up to her flag bridge
    B = P('Bridge_House'); out.append(B); house(B, M(H1), L1, L2, lip=.03); house(B, M(H1), L2, FB-.02); q = O(H1)
    for v in (L1, L2):
        ports(B, q[0], q[1], v+1.35, (.12, .26, .44, .6, .78, .93), .17); doors(B, q[0], q[1], v+.16, ((.36,) if v == L1 else (.52,)), .72, 1.62)
        for i in (3, 5, 7): ports(B, q[i], q[i+1], v+1.35, (.5,), .16)
    for sg in (1, -1):
        B.stairs((sg*9.6*FT, L1, Z(72.6)), (sg*9.6*FT, L2, Z(69.9)), .68); deck_plate(B, [(sg*7.0*FT, Z(69.9)), (sg*11.0*FT, Z(69.9)), (sg*11.0*FT, Z(67.2)), (sg*7.0*FT, Z(67.2))], L2, .08); lines_on(B, [(sg*10.8*FT, Z(69.8)), (sg*10.8*FT, Z(67.3)), (sg*7.2*FT, Z(67.3))], L2, every=1.3); B.stairs((sg*9.6*FT, L2, Z(67.6)), (sg*9.6*FT, FB, Z(70.2)), .62) if False else B.rungs(sg*7.0*FT, L2+.3, FB, Z(68.0), 'x+' if sg > 0 else 'x-', .42, .33, .11)
        for f in (69.2, 67.8): bracket(B, (sg*7*FT, Z(f)), (sg*10.9*FT, Z(f)), L2-.08, .7)
        raft_rack(B, sg*7.0*FT, L1, Z(65.6), sg*pi/2, 1.25, 1.4, 2.3); B.box(.5, .9, 1.6, sg*(7.0*FT+.28), L2+.75, Z(74.6), .04, 'grey'); [B.cube(.02, .06, 1.4, sg*(7.0*FT+.54), L2+.45+.15*k, Z(74.6), 'dark') for k in range(5)]


# ---- her bridge -------------------------------------------------------------------------------------------------------
FLAG = [(10.8, 77.0), (11.2, 76.6), (19.4, 74.7), (19.4, 73.0), (11.0, 72.4), (11.0, 66.1), (13.9, 65.5), (13.9, 64.3), (8.6, 62.6), (1.7, 60.7)]
NAV_ = [(4.4, 77.0), (4.4, 75.0), (11.8, 73.3)]+nose(11.8, 65.4, 61.3, 12, .86)
OPEN = [(9.6, 73.2), (9.6, 64.9), (7.2, 61.3)]
ADP = [(9.9, 73.4), (9.9, 69.1), (7.4, 67.4), (4.5, 66.1)]


def bridge(out):
    B = P('Bridge'); out.append(B)
    fl = M(FLAG); deck_plate(B, fl, FB, .12); shields(B, fl, FB-.12, FB+1.2, holes=[(0, Z(77.2), 11.3*FT)], every=1.35); q = O(FLAG)
    for sg in (1, -1):
        for f, a, b in ((74.2, 7.0, 19.0), (71.0, 7.0, 10.8), (68.4, 7.0, 10.8), (65.0, 6.8, 13.6)): bracket(B, (sg*a*FT, Z(f)), (sg*b*FT, Z(f)), FB-.12, 1.0 if b > 15 else .75, .06)
        pillar(B, sg*18.4*FT, L1, FB-.12, Z(73.9), .1); bracket(B, (sg*3.4*FT, Z(62.6)), (sg*4.6*FT, Z(61.5)), FB-.12, .7)
        flagbag(B, sg*14.8*FT, FB, Z(75.2), 2.2) if False else None
        B.push(T(sg*15.4*FT, FB, Z(75.3)) @ RY(sg*.52)); flagbag(B, 0, 0, 0, 2.5); B.pop()
        pelorus(B, sg*12.7*FT, FB, Z(64.9)); signal12(B, sg*17.6*FT, FB, Z(73.6), sg*pi/2); lookout(B, sg*9.6*FT, FB, Z(67.6), sg*pi/2); lookout(B, sg*9.6*FT, FB, Z(69.8), sg*pi/2)
        B.stairs((sg*9.4*FT, FB, Z(70.6)), (sg*9.4*FT, NB, Z(72.9)), .64) if False else None
    mk51(B, 0, FB, Z(62.0), 0)
    h2 = [(7.6, 76.2), (7.6, 65.4)]+nose(7.4, 65.0, 62.9, 7); p2 = O(h2); house(B, M(h2), FB, NB-.02); v = FB+1.5
    ports(B, p2[0], p2[1], v, (.1, .22, .42, .58, .76, .92), .17); doors(B, p2[0], p2[1], FB+.16, (.32, .66), .72, 1.62)
    for i in range(2, 9): ports(B, p2[i], p2[i+1], v, (.5,), .19)
    # her navigating bridge: rounded forward, its high screen, the pilothouse's windows over it
    n = M(NAV_); deck_plate(B, n, NB, .12); shields(B, n, NB-.12, NB+1.28, holes=[(0, Z(76.4), 11.6*FT*.72)], every=1.3)
    for sg in (1, -1):
        for f, b in ((72.6, 11.6), (70.2, 11.6), (67.8, 11.6), (65.6, 11.6)): bracket(B, (sg*7.5*FT, Z(f)), (sg*b*FT, Z(f)), NB-.12, .75, .06)
        for f in (69.4, 71.6): pillar(B, sg*10.6*FT, FB, NB-.12, Z(f), .07)
        pelorus(B, sg*10.2*FT, NB, Z(65.4)); lookout(B, sg*10.3*FT, NB, Z(70.0), sg*1.8); s = sg*(11.8*FT+.12)
        for hh in (.45, .95): B.box(.24, .3, .55, s, NB+hh, Z(67.3), .02, 'dark'); B.lathe([(.08, 0), (.08, .16), (0, .2)], s+sg*.02, NB+hh-.08, Z(67.3)+.22, 'y', 12, 'glass')
        B.stairs((sg*9.6*FT, NB, Z(68.4)), (sg*9.6*FT, OB, Z(71.2)), .6) if sg < 0 else B.rungs(7.2*FT, NB+.3, OB, Z(71.6), 'x+', .42, .33, .11)
    h3 = [(7.2, 73.9), (7.2, 65.4)]+nose(7.2, 65.0, 62.5, 8); p3 = O(h3); house(B, M(h3), NB, OB-.02); v = NB+1.72
    ports(B, p3[0], p3[1], v-.1, (.12, .3, .52), .17); doors(B, p3[0], p3[1], NB+.16, (.42, .8), .72, 1.68)
    for i in range(2, 10):
        a, b = p3[i], p3[i+1]; x, z, w = wallspot(a, b, .5); l = math.dist(a, b)
        for sg in ((1, -1) if x > .02 else (1,)): B.push(T(sg*x, v+.05, z) @ RY(sg*w)); B.cube(l*.8, .62, .04, 0, 0, .012, 'grey'); B.cube(l*.66, .48, .03, 0, 0, .025, 'glass'); B.cube(l*.86, .04, .16, 0, .35, .06, 'grey'); B.pop()
    # the compass platform abaft it at the foremast's foot; a screen of canvas in frames round her front rail
    B.lathe([(.22, 0), (.22, .05), (.16, .1), (.15, .95), (.25, 1.05), (.27, 1.2), (.17, 1.38), (0, 1.42)], 0, NB, Z(76.4), 'y', 20, 'grey'); [B.lathe([(0, -.13), (.1, -.09), (.13, 0), (.1, .09), (0, .13)], s*.37, NB+1.12, Z(76.4), 'y', 12, 'dark') for s in (-1, 1)]
    # over it her open bridge and forward fire control, with the wind deflector round its front
    om = M(OPEN); deck_plate(B, om, OB, .12); tb = [(sg*12.2*FT, Z(67.6), 4.3*FT) for sg in (1, -1)]; shields(B, om, OB-.12, OB+1.24, holes=tb+[(0, Z(73.2), 9.4*FT)], every=1.3)
    c = O(OPEN)[1:]; c = c+[(-x, z) for x, z in c[::-1]]; hood = [(x*1.05, z+(.19 if i in (1, 2) else .06)) for i, (x, z) in enumerate(c)]; B.wall(hood, OB+1.02, OB+1.56, .025); B.tube([(x, OB+1.56, z) for x, z in hood], .03, 5, 'grey')
    for a, b, e, g in zip(c, c[1:], hood, hood[1:]):
        k = max(2, round(math.dist(a, b)/.75))
        for i in range(k+1): B.beam((lerp(a[0], b[0], i/k), OB+1.22, lerp(a[1], b[1], i/k)), (lerp(e[0], g[0], i/k), OB+1.2, lerp(e[1], g[1], i/k)), .02, .2, 'grey')
    for sg in (1, -1):
        x, z, r = sg*12.2*FT, Z(67.6), 4.3*FT; g = D(96); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); tub(B, x, OB+.02, z, r, 1.24, a0, a0+2*pi-g, 26, .12); mk51(B, x, OB, z, sg*pi/2); B.lathe([(r*.98, -.12), (.5, -.75), (0, -.78)], x, OB, z, 'y', 26, 'grey')
        bracket(B, (sg*7.0*FT, Z(67.6)), (sg*12.4*FT, Z(67.6)), OB-.12, 1.0, .06); [bracket(B, (sg*7.1*FT, Z(f)), (sg*9.5*FT, Z(f)), OB-.12, .6, .05) for f in (72.4, 70.2, 65.3)]
        pelorus(B, sg*7.0*FT, OB, Z(63.0)); lookout(B, sg*7.6*FT, OB, Z(65.2), sg*1.0); bracket(B, (sg*4.6*FT, Z(62.8)), (sg*5.6*FT, Z(61.6)), OB-.12, .6)
    for X in (-1.3, 0, 1.3): B.box(.46, .42, .24, X, OB+.82, Z(61.3)-.22, .02, 'grey')
    B.box(1.2, 1.0, .5, 0, OB+.5, Z(62.6), .04, 'grey')


def tower(out):
    B = P('Fire_Control'); out.append(B)
    h4 = [(9.3, 73.0), (9.3, 68.8), (5.4, 67.3)]; q = O(h4); house(B, M(h4), OB, AD-.02); ports(B, q[0], q[1], OB+1.45, (.2, .5, .85), .16); doors(B, q[1], q[2], OB+.16, (.5,), .66, 1.55)
    ad = M(ADP); deck_plate(B, ad, AD, .1); shields(B, ad, AD-.1, AD+1.2, holes=[(0, Z(65), 4.75*FT)], every=1.3)
    # her heavy guns' forward director on its tube, stepped at the open bridge
    z = Z(65); r = 4.05*FT; B.lathe([(r, 0), (r, DF8-OB-.35), (r+.16, DF8-OB-.2), (r+.16, DF8-OB), (0, DF8-OB)], 0, OB, z, 'y', 44, 'grey'); [B.tube([((r+.01)*math.sin(t), v, z+(r+.01)*math.cos(t)) for t in [2*pi*k/40 for k in range(40)]], .025, 4, 'grey', closed=True) for v in (OB+1.9, AD)]
    B.push(T(0, OB+.15, z) @ RY(2.5)); B.door(0, 0, r-.005, 'z+', .6, 1.45); B.pop(); B.push(T(0, 0, z) @ RY(.9)); B.rungs(0, OB+.3, DF8-.1, r, 'z+', .4, .33, .1); B.pop()
    mk34(B, 0, DF8, z); B.beam((0, AD+.4, z+r), (0, AD+.4, z+r+.9), .1, .1, 'grey'); B.lathe([(.09, 0), (.09, .2), (0, .25)], 0, AD+.45, z+r+.82, 'y', 12, 'glass')
    # the tube of the anti-aircraft director abaft it, the signal lights' platform on it
    z = Z(71); r = 4.6*FT; H = DF5-AD; B.lathe([(r, 0), (r, H-.5), (r+.22, H-.3), (r+.22, H-.02), (0, H-.02)], 0, AD, z, 'y', 48, 'grey'); [B.tube([((r+.01)*math.sin(t), v, z+(r+.01)*math.cos(t)) for t in [2*pi*k/44 for k in range(44)]], .025, 4, 'grey', closed=True) for v in (AD+1.2, AD+2.5)]
    for a in (.55, -.55, 2.2, -2.2): B.push(T(0, 0, z) @ RY(a)); B.rungs(0, AD+.3, DF5-.4, r, 'z+', .42, .33, .11) if a < 0 else B.port(0, AD+1.5, r, 'z+', .16); B.pop()
    B.push(T(0, AD+.15, z) @ RY(1.5)); B.door(0, 0, r-.005, 'z+', .62, 1.5); B.pop(); mk37(B, 0, DF5, z); mk22(B, -1.85, DF5+3.95, z-.1); B.beam((-.95, DF5+3.97, z-.35), (-1.85, DF5+3.97, z-.3), .09, .09, 'grey')
    v = y(92.4); lobes = [(sg*5.7*FT, Z(73.5), 3.0*FT) for sg in (1, -1)]; o = [(lobes[0][0]+lobes[0][2]*math.sin(a), lobes[0][1]-lobes[0][2]*math.cos(a)) for a in [lerp(-1.0, 2.6, i/12) for i in range(13)]]+[(1.2, z-.4)]; deck_plate(B, mirror(o), v, .08)
    c = o[:12]; shield(B, [(x, q_) for x, q_ in c], v-.08, v+1.05, every=1.2); shield(B, [(-x, q_) for x, q_ in c[::-1]], v-.08, v+1.05, every=1.2)
    for x, q_, r_ in lobes: B.searchlight(x, v, q_, math.copysign(2.0, x), .1, .31); B.rod((x, v-.06, q_), (math.copysign(1.1, x), v-1.35, z-.8), .05, 6, 'grey')
    for sg in (1, -1): lookout(B, sg*7.6*FT, AD, Z(69.2), sg*pi/2); signal12(B, sg*8.4*FT, AD, Z(72.6), sg*2.0); B.rungs(sg*9.3*FT, OB+.3, AD+.1, Z(72.0), 'x+' if sg > 0 else 'x-', .4, .33, .1); mk51(B, sg*4.8*FT, AD, Z(67.6), sg*.9)


# ---- her masts ------------------------------------------------------------------------------------------------------------------
def mast(M_, a, h1, rake, r0, r1, yard, zz):
    """A pole with its long crosstree platform: a = (foot y, foot z); `rake` metres aft a metre up. Returns its place at a height."""
    Y = y(h1); f = lambda v: a[1]-rake*(v-a[0]); r = table([(a[0], r0), (lerp(a[0], Y, .6), lerp(r0, r1, .35)), (Y, r1)]); at = pole(M_, (0, a[0], a[1]), (0, Y, f(Y)), r); c = at(Y)
    o = mirror([(.6, c.z-2.4), (1.15, c.z-1.4), (1.3, c.z), (1.15, c.z+1.1), (.7, c.z+2.0)]); deck_plate(M_, o, Y+.06, .07, 'dark')
    for q in (-1, 1):
        M_.beam((q*.55, Y-.06, c.z-2.3), (q*.62, Y-.06, c.z+1.9), .06, .14, 'grey'); [M_.rod((0, Y-1.7, at(Y-1.7).z), (q*.55, Y-.1, c.z+e), .045, 6, 'grey') for e in (-2.0, 1.6)]; M_.rod((0, Y-2.6, at(Y-2.6).z), (q*3.4, Y-.02, c.z-.3), .05, 7, 'grey')
    lines_on(M_, [(x, z) for x, z in o[:3]], Y+.06, h=.9, wires=2, every=1.2); lines_on(M_, [(x, z) for x, z in o[-3:]], Y+.06, h=.9, wires=2, every=1.2); yard_on(M_, Y+.02, c.z-.3, yard)
    M_.lathe([(r0+.28, 0), (r0+.28, .06), (r0+.1, .1), (r0+.1, .22), (0, .22)], 0, a[0], a[1], 'y', 24, 'grey')
    v = a[0]+.5
    while v < Y-.4: q = at(v); R = r(v); M_.tube([(-.18, v, q.z+zz*R*.6), (-.18, v, q.z+zz*(R+.13)), (.18, v, q.z+zz*(R+.13)), (.18, v, q.z+zz*R*.6)], .013, 4, 'rail'); v += .36
    for t in (.35, .55, .75, .9): v = lerp(a[0], Y, t); q = at(v); M_.lathe([(r(v)+.03, -.1), (r(v)+.035, .1), (0, .1)], *q, 'y', 18, 'grey')
    return at, c, Y


def foremast(out):
    M_ = P('Foremast'); out.append(M_); at, c, Y = mast(M_, (FB, Z(75.3)), 122, .045, .36, .22, 6.1, -1)
    radar_sk(M_, 0, Y+.06, c.z+1.15); sg_pole(M_, 0, Y+.06, c.z-1.7)
    q = at(y(112)); yard_on(M_, q.y, q.z-.2, 4.2, .06, (.4, .7))
    for s, k in ((1, .55), (1, .85), (-1, .55), (-1, .85)): M_.lathe([(.05, 0), (.05, .5), (.09, .52), (.09, .7), (0, .74)], s*6.1*k, Y+.08, c.z-.3, 'y', 10, 'dark')
    # the little platform at its foot abaft her bridge
    v = NB; o = [(1.4, Z(75.3)-1.2), (1.4, Z(75.3)+1.1)]


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); at, c, Y = mast(M_, (A2, Z(100.6)), 114.5, .06, .36, .2, 4.6, 1)
    for s in (1, -1): q = at(y(84)); M_.tube([(s*.1, q.y, q.z+.1), (s*1.9, A2, Z(98.9))], .16, 12, 'grey') if False else None
    sg_pole(M_, 0, Y+.06, c.z-1.7, 6.0); zz = c.z+1.1; M_.lathe([(.36, 0), (.36, .1), (.22, .16), (.2, .75), (.3, .8), (.3, 1.0), (0, 1.02)], 0, Y+.06, zz, 'y', 18, 'grey')
    with M_.at(T(0, Y+1.55, zz)):                                                           # the jammer's dish
        M_.box(.7, .3, .5, 0, 0, -.1, .04, 'grey'); [M_.ring(.3+.13*k, .014, 0, 0, .1+.42*(.3+.13*k)**2, 'z', 24, 4, 'grey') for k in range(6)]
        for k in range(16): t = 2*pi*k/16; M_.tube([(u*math.cos(t), u*math.sin(t), .1+.42*u*u) for u in (.14, .4, .7, .95)], .014, 4, 'grey')
        M_.rod((0, 0, 0), (0, 0, .95), .03, 6, 'dark'); M_.cyl(.09, .1, 0, 0, .95, 'z', 12, .01, 'dark')


# ---- her funnels ----------------------------------------------------------------------------------------------------------
def octo(w, f0, f1, k=.42, c=1.1):
    """A casing's outline, frames f0 aft to f1 forward, its corners cut off by `k` of its breadth and `c` frames: port half."""
    return [(w*k, f0), (w, f0-c), (w, f1+c), (w*k, f1)]


def funnel(p, f, y0, ysh, ytop, hl=2.32, hw=1.72, rake=.085):
    """One of her funnels: the round-ended casing to its shoulder, the coned hood, the slanted cap over the uptakes, its pipes."""
    n = 44; O_ = oval(hw, hl, n, .3); z0 = Z(f); zc = lambda v: z0-rake*(v-y0)
    ring = lambda k, v, e=0.0: [(x*k, v+e*(q/hl), zc(v)+q*k) for x, q in O_]
    p.loft([ring(1, y0-.4), ring(1, lerp(y0, ysh, .33)), ring(1, lerp(y0, ysh, .66)), ring(1, ysh-.1), ring(1.045, ysh-.06), ring(1.05, ysh+.05), ring(1.0, ysh+.1), ring(.8, ysh+.95), ring(.8, ysh+1.0, 0)], 'grey', caps=False)
    h = ytop-ysh-1.0; cap = lambda k, t: [(x*k*.8, ysh+1.0+h*t*(.5+.5*(q/hl)*.86)+.0, zc(ysh+1.0+h*t*.5)+q*k*.8-(.12*t)) for x, q in O_]
    p.loft([cap(1, 0), cap(1, .5), cap(1, .97), cap(1.045, .985), cap(1.045, 1.0), cap(.96, 1.0), cap(.95, .97), cap(.93, .4)], 'grey', caps=False); p.add(cap(.93, .4), [tuple(range(n))[::-1]], 'black')
    for q in (-.5, 0, .5): e = cap(.94, .96); i = min(range(n), key=lambda j: abs((e[j][2]-zc(ytop))/(hl*.75)-q)+(0 if e[j][0] > 0 else 9)); a, b, c = e[i]; p.beam((-a, b-.1, c), (a, b-.1, c), .05, .16, 'dark')
    for v in (lerp(y0, ysh, .3), lerp(y0, ysh, .62), ysh-.7): p.tube(ring(1.004, v), .024, 5, 'grey', closed=True)
    p.tube([(x*1.02, v, z) for x, v, z in ring(1.07, ysh-.5)], .016, 5, 'rail', closed=True); p.tube(ring(.86, ysh+1.15), .018, 5, 'rail', closed=True); [p.rod(tuple(ring(.8, ysh+1.02)[i]), tuple(ring(.86, ysh+1.15)[i]), .014, 4, 'rail') for i in range(0, n, 4)]
    for k in range(int((ysh-y0-.3)/.34)): v = y0+.3+.34*k; Q = zc(v)+hl*.995; p.tube([(-.2, v, Q-.03), (-.2, v, Q+.12), (.2, v, Q+.12), (.2, v, Q-.03)], .013, 4, 'rail')
    # escape and exhaust pipes up its after side, their elbows; the siren and whistle on its fore side
    for x, r, t in ((.42, .16, 1.9), (-.5, .12, 1.1), (0, .09, .4)):
        q = [(x, v, zc(v)-math.sqrt(max(0, 1-(x/hw)**2))*hl-r-.05) for v in (y0-.2, lerp(y0, ysh, .5), ysh+.4)]; p.tube(q+[(x, q[-1][1]+t*.6, q[-1][2]-.05), (x, q[-1][1]+t*.6+.25, q[-1][2]-.22)], r, 10, 'grey'); [p.cube(.1, .06, r+.2, x, v, q[1][2]+(q[1][1]-v)*rake+r*.5, 'grey') for v in (lerp(y0, ysh, .3), lerp(y0, ysh, .75))]
    v = lerp(y0, ysh, .84); Q = zc(v)+hl; p.box(.9, .06, .55, 0, v, Q+.26, .015, 'grey'); p.lathe([(.09, 0), (.09, .3), (.16, .5), (.16, .55), (0, .55)], .2, v+.03, Q+.3, 'y', 14, 'brass'); p.lathe([(.07, 0), (.07, .45), (.1, .46), (.1, .7), (0, .72)], -.2, v+.03, Q+.3, 'y', 12, 'brass')
    return zc


def intake(p, a, b, y0, y1, cols, rows, sides=(1, -1)):
    """Banks of screened intake openings along a casing's wall."""
    l = math.dist(a, b)
    for sg in sides:
        for i in range(cols):
            for j in range(rows):
                x, z, w = wallspot(a, b, (i+.5)/cols); hh = (y1-y0)/rows; p.push(T(sg*x, y0+hh*(j+.5), z) @ RY(sg*w)); W = l/cols*.82; p.cube(W, hh*.8, .03, 0, 0, .005, 'dark'); [p.cube(.03, hh*.8, .03, lerp(-W/2, W/2, k/4), 0, .025, 'grey') for k in range(5)]; p.cube(W+.06, .05, .05, 0, hh*.42, .02, 'grey'); p.cube(W+.06, .05, .05, 0, -hh*.42, .02, 'grey'); p.pop()


def funnels(out):
    A = P('Funnel_Forward'); out.append(A)
    # forward: the uptakes' casing up through her decks, the flag deck round it, then the funnel out of its shoulder
    lo = M(octo(7.4, 82.4, 76.9, .6, .7)); A.prism(lo, lambda x, z: MD(x, z)-.06, FB, 'grey', top=False, bottom=False); up = octo(7.4, 82.2, 77.0, .55, .75); A.prism(M(up), FB, NB, 'grey', bottom=False); u = O(up); [A.tube([(x*1.003, v, z) for x, z in M(up)], .035, 5, 'grey', closed=True) for v in (L1, L2, FB+.03, NB)]
    w = [(12.0, 83.4), (12.0, 77.1), (7.0, 77.1)]; deck_plate(A, M(w), FB, .1); rails(A, [(x*.985, z) for x, z in M(w)], FB, holes=[(0, Z(77.1), 11.6*FT)], every=1.6)
    intake(A, u[1], u[2], FB+.5, NB-.35, 5, 2); intake(A, u[0], u[1], FB+.5, NB-.35, 2, 2); ports(A, u[2], u[3], FB+1.4, (.5,), .17); doors(A, u[1], u[2], L2+.12, (.7,), .7, 1.6); doors(A, u[1], u[2], L1+.12, (.3,), .7, 1.6)
    zc = funnel(A, 79.7, NB, y(97.6), y(104.6))
    for sg in (1, -1):
        for f in (82.6, 80.4, 78.4): bracket(A, (sg*7.4*FT, Z(min(f, 81.4))), (sg*11.8*FT, Z(f)), FB-.1, .8, .06)
        A.stairs((sg*9.8*FT, L2+.05, Z(78.6)), (sg*9.8*FT, FB, Z(81.2)), .62) if False else A.rungs(sg*7.4*FT, L1+.4, FB+.1, Z(80.9), 'x+' if sg > 0 else 'x-', .42, .33, .11)
        A.beam((sg*7.0*FT, MD(2, Z(81))+.0, Z(82.4)-.02), (sg*7.0*FT, L1, Z(82.4)-.02), .06, .1, 'grey')
    # the platform round its after side for the big lights, on its struts
    platform_round(A, zc, y(80.6), (81.2, 79.0), 9.4, True)
    B = P('Funnel_After'); out.append(B)
    lo = octo(8.0, 97.9, 92.3, .6, .8); B.prism(M(lo), lambda x, z: MD(x, z)-.06, A2, 'grey', top=False, bottom=False); q = O(lo); wk = [(9.6, 98.3), (11.2, 97.3), (11.2, 92.6), (8.0, 91.4)]; deck_plate(B, M(wk), A2, .1); rails(B, [(x*.985, z) for x, z in M(wk)], A2, holes=[(0, Z(99.0), 8.6*FT)], every=1.6)
    up = octo(7.6, 97.6, 92.6, .55, .9); B.prism(M(up), A2, y(74.6), 'grey', bottom=False); u = O(up); [B.tube([(x*1.003, v, z) for x, z in M(up)], .035, 5, 'grey', closed=True) for v in (A2+.04, FC, y(74.6))]
    intake(B, u[1], u[2], FC+.45, y(74.6)-.35, 4, 2); intake(B, u[2], u[3], FC+.45, y(74.6)-.35, 2, 2); doors(B, u[1], u[2], A2+.12, (.75,), .7, 1.6); doors(B, q[1], q[2], y(44.4), (.3, .8), .72, 1.62); ports(B, q[1], q[2], A2-1.0, (.15, .55), .17); ports(B, u[1], u[2], A2+1.35, (.2, .45), .16)
    zc = funnel(B, 95.2, y(74.6), y(92.6), y(101.2))
    for sg in (1, -1):
        for f in (97.2, 95.0, 93.0): bracket(B, (sg*7.9*FT, Z(f)), (sg*11.0*FT, Z(f)), A2-.1, .7, .06)
        B.rungs(sg*7.6*FT, A2+.3, y(74.6)+.1, Z(96.3), 'x+' if sg > 0 else 'x-', .42, .33, .11); B.rungs(sg*8.0*FT, MD(2.4, Z(96))+.3, A2+.1, Z(96.6), 'x+' if sg > 0 else 'x-', .42, .33, .11)
    platform_round(B, zc, y(76.2), (97.4, 93.2), 9.8, False)


LAMPS = []                                                    # where her big searchlights stand: x, y, z, the bearing each looks along


def platform_round(p, zc, v, fs, w, aft):
    """A pair of searchlight platforms off a funnel's sides: a round pan a side, its low screen, the lattice under it."""
    for sg in (1, -1):
        r = 1.42; x, z = sg*w*FT, Z((fs[0]+fs[1])/2+(.25 if aft else 0)); o = ring_of(x, z, r, n=26); p.prism(o, v-.1, v, 'grey', top=False); p.prism(o, v-.001, v+.001, 'deck', bottom=False); shield(p, o, v-.1, v+.46, closed=True, every=1.1)
        p.prism([(sg*1.2, z-.95), (sg*1.2, z+.95), (x-sg*.4, z+1.25), (x-sg*.4, z-1.25)], v-.085, v+.002, 'grey')
        for e in (-.75, .75): p.rod((x+sg*.7, v-.1, z+e*.8), (sg*1.55, v-1.55, z+e*.75), .05, 6, 'grey'); p.rod((x-sg*.4, v-.1, z+e), (sg*1.6, v-1.0, z+e), .04, 6, 'grey'); p.rod((sg*2.2, v-.1, z+e), (x+sg*.35, v-.55, z+e*.8), .028, 5, 'grey')
        LAMPS.append((x, v+.02, z, sg))


# ---- her waist -----------------------------------------------------------------------------------------------------------------
def gun_tower(p, sg, w, f, r, f0, f1, w0, w1, door=True):
    """A quad's tower: the handling house on her deck, corbelled out to the tub over it."""
    x, z = sg*w*FT, Z(f); o = [(sg*a*FT, Z(b)) for a, b in ((w0, f0), (w1, f0), (w1, f1), (w0, f1))]; k = .5; e = []
    for (a, b), (sa, sb) in zip(o, ((-1, -1), (1, -1), (1, 1), (-1, 1))): e.append([(a-sg*sa*k, b), (a, b-sb*k)])
    c = [e[0][1], e[0][0], e[1][0], e[1][1], e[2][1], e[2][0], e[3][0], e[3][1]]; p.prism(c, lambda a, b: MD(a, b)-.06, TUBS-.1, 'grey', top=False, bottom=False); p.tube([(a, MD(a, b)+.04, b) for a, b in c], .05, 5, 'grey', closed=True)
    R = r*FT; p.lathe([(R*.62, -1.25), (R-.02, -.14), (R-.02, 0), (0, 0)], x, TUBS, z, 'y', 40, 'grey'); p.lathe([(R-.05, .004), (0, .004)], x, TUBS, z, 'y', 40, 'deck'); g = D(34); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); shield(p, ring_of(x, z, R, a0, a0+2*pi-g, 40), TUBS-.05, TUBS+1.14, every=1.45)
    for i in range(12): a = a0+(i+.5)*(2*pi-g)/12; p.locker(x+(R-.2)*math.sin(a), TUBS+.62, z-(R-.2)*math.cos(a), .7, .74, .2, math.atan2(-math.sin(a), math.cos(a)), 'grey')
    X = 'x+' if sg > 0 else 'x-'; zm = (Z(f0)+Z(f1))/2
    p.rungs(sg*w1*FT, MD(w1*FT, zm)+.3, TUBS-.9, zm-.5, X, .42, .33, .11); p.port(sg*(w1*FT+.01), TUBS-2.1, zm+.7, X, .17); p.door(sg*w0*FT, MD(w0*FT, zm)+.25, zm, 'x-' if sg > 0 else 'x+', .74, 1.65); p.door(sg*(w0+w1)/2*FT, MD(w0*FT, Z(f0))+.25, Z(f0), 'z-', .74, 1.65)
    # the ready-service racks boxed out from its corners, a boom for hoisting ammunition stowed on it
    for s_, F_ in ((-1, f0), (1, f1)): p.box(1.3, 1.7, .5, sg*((w0+w1)/2+3.4)*FT, TUBS-2.4, Z(F_)+s_*.24, .05, 'grey') if s_ > 0 else None
    p.rod((sg*(w1*FT+.16), MD(w1*FT, zm)+2.0, Z(f0)+.7), (sg*(w1*FT+.16), TUBS-1.5, Z(f1)-.5), .05, 7, 'grey')


def waist(out):
    A = P('Waist'); out.append(A)
    for sg in (1, -1):
        gun_tower(A, sg, *Q_[1][:2], Q_[1][4], 79.4, 75.1, 18.0, 29.8); gun_tower(A, sg, *Q_[2][:2], Q_[2][4], 89.4, 85.4, 17.6, 28.0); gun_tower(A, sg, *Q_[3][:2], Q_[3][4], 100.4, 96.1, 19.0, 31.0)
        X = 'x+' if sg > 0 else 'x-'
        # catwalks from the tubs in to her flag deck and her after casing
        for f, a, b, v in ((78.0, 11.8, 15.2, FB), (97.0, 11.0, 15.9, A2)):
            if v == FB: continue
            z = Z(f); deck_plate(A, [(sg*a*FT, z-.42), (sg*b*FT, z-.42), (sg*b*FT, z+.42), (sg*a*FT, z+.42)], v, .07); [lines_on(A, [(sg*a*FT, z+e), (sg*b*FT, z+e)], v, every=1.2) for e in (-.4, .4)]; bracket(A, (sg*a*FT, z), (sg*b*FT, z), v-.07, .4)
        for f, ad_ in ((74.6, .0),): A.rungs(sg*18.0*FT, MD(5.4, Z(76.2))+2.4, TUBS, Z(76.2), 'x-' if sg > 0 else 'x+', .42, .33, .11)
        A.rungs(sg*17.6*FT, MD(5.4, Z(86.4))+2.2, TUBS, Z(86.2), 'x-' if sg > 0 else 'x+', .42, .33, .11)
        # the light guns' tubs between: a pair on a drum, a single up on a box at her side
        x, z = sg*28.0*FT, Z(82.45); o = [(x+sg*a, z+b) for a, b in ((-1.15, -2.35), (1.1, -2.35), (1.5, -1.7), (1.5, 1.7), (1.1, 2.35), (-1.15, 2.35))]; ln = o if sg > 0 else o[::-1]
        A.prism(o, WAIST-.12, WAIST, 'grey', top=False); A.prism(o, WAIST-.001, WAIST+.001, 'deck', bottom=False)
        shield(A, ln, WAIST-.12, WAIST+1.16, every=1.25); A.lathe([(1.12, MD(8.5, z)-.06), (1.12, WAIST-.7), (1.35, WAIST-.12), (0, WAIST-.12)], x, 0, z, 'y', 28, 'grey'); A.port(x+sg*1.1, MD(8.5, z)+1.5, z, X, .16); [oerlikon_seat(A, x, WAIST, Z(f)) for f in (81.5, 83.4)]; A.rungs(x-sg*1.12, MD(8.5, z)+.3, WAIST, z, 'x-' if sg > 0 else 'x+', .4, .33, .1)
        ready_box(A, x-sg*.75, WAIST, z, 1.0, .75, .42, sg*pi/2)
        x, z = sg*28.6*FT, Z(93.2); o = [(x+a, z+b) for a, b in ((-1.25, -1.35), (1.25, -1.35), (1.25, 1.35), (-1.25, 1.35))]; A.prism([(x+a*.96, z+b*.96) for a, b in ((-1.25, -1.35), (1.25, -1.35), (1.25, 1.35), (-1.25, 1.35))], lambda a, b: MD(a, b)-.06, WAIST-.1, 'grey', top=False, bottom=False); A.prism(o, WAIST-.12, WAIST, 'grey', top=False); A.prism(o, WAIST-.001, WAIST+.001, 'deck', bottom=False)
        shield(A, o if sg > 0 else [(2*x-a, b) for a, b in o][::-1], WAIST-.12, WAIST+1.16, every=1.2); oerlikon_seat(A, x, WAIST, z); A.door(x, MD(8.7, z)+.25, z-1.35*.96, 'z-', .66, 1.5); A.rungs(x-sg*1.2, MD(8.7, z)+.3, WAIST, z, 'x-' if sg > 0 else 'x+', .4, .33, .1)
        # her motor whaleboat at its davits, griped in, its boat rope boom
        z = Z(87.4); xb = sg*(ME(z)-.05); v = MD(9, z)+1.15; A.whaleboat(xb, v, z, yaw=0, cover=sg < 0, gripes=(-2.4, 2.4))
        for e in (-3.05, 3.05):
            a = sg*(ME(z)-1.0); A.lathe([(.26, 0), (.26, .1), (.16, .3), (.15, .9), (0, .9)], a, MD(9, z), z+e, 'y', 14, 'grey'); q = [(a, MD(9, z)+.2, z+e), (a, v+1.55, z+e), (a+sg*.14, v+2.15, z+e), (a+sg*.5, v+2.55, z+e), (xb, v+2.68, z+e)]; A.tube(q, .1, 10, 'grey'); A.cube(.14, .26, .14, xb, v+2.52, z+e, 'dark'); [A.rod((xb+o_, v+2.45, z+e), (xb+o_, v+1.1, z+e), .014, 4, 'rail') for o_ in (-.05, .05)]
            A.beam((a, v+.1, z+e*.72), (xb+sg*.2, v-.04, z+e*.72), .12, .14, 'wood'); A.beam((a, MD(9, z), z+e*.72), (a, v+.16, z+e*.72), .1, .1, 'grey')
        for q_ in (-1.6, 1.6): A.rod((xb, v+2.68, z+q_*1.9), (sg*(ME(z)-1.0), v+2.0, z+q_*.2), .013, 4, 'rail')
        # the main deck's guns under the after superstructure, their screen; lockers, reels, vents along her passages
        for w, f, _, _ in OE[7:9]: x = sg*w*FT; z = Z(f); oerlikon_seat(A, x, MD(x, z), z)
        x0, zz = sg*28.4*FT, (Z(102.65)); c = [(sg*24.0*FT, Z(104.5)), (sg*31.0*FT, Z(104.5)), (sg*31.8*FT, Z(104.0)), (sg*31.8*FT, Z(101.3)), (sg*31.0*FT, Z(100.8)), (sg*26.4*FT, Z(100.7))]; ln = c if sg > 0 else c[::-1]; A.wall(ln, lambda a, b: MD(a, b)-.03, lambda a, b: MD(a, b)+1.12, .035); A.tube([(a, MD(a, b)+1.12, b) for a, b in ln], .042, 5, 'grey')
        for f, w, l, hh in ((83.2, 16.0, 1.7, 1.1), (92.0, 15.0, 1.5, 1.0), (102.4, 14.0, 1.8, 1.1), (76.4, 12.4, 1.4, 1.0)): z = Z(f); A.locker(sg*w*FT, MD(w*FT, z)+hh/2, z, l, hh, .7, pi/2, 'grey')
        for f, w, r, hh in ((84.0, 21.4, .42, 1.1), (91.6, 24.4, .3, .9), (94.6, 15.4, .5, 1.2), (74.4, 26.4, .3, .9)): mushroom(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        hosereel(A, sg*14.0*FT, MD(4.3, Z(90.4)), Z(90.4), sg*pi/2, .42, .7); hosereel(A, sg*13.0*FT, MD(4.0, Z(80.4)), Z(80.4), sg*pi/2, .42, .7)
        hatch(A, sg*12.6*FT, MD(3.8, Z(84.4)), Z(84.4), .95, 1.4); hatch(A, sg*20.4*FT, MD(6.2, Z(93.4)), Z(93.4), .95, 1.4)
    # the ventilation house on her centreline between the uptakes: trunks, louvres, the loading machine by it
    h = [(8.6, 90.6), (8.6, 84.4)]; q = O(h); A.prism(M(h), lambda x, z: MD(x, z)-.06, L2, 'grey', bottom=False, top=False); A.prism(M(h), L2, L2+.001, 'deck', bottom=False); A.tube([(x, L2, z) for x, z in M(h)], .04, 5, 'grey', closed=True); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in M(h)], .05, 5, 'grey', closed=True); rails(A, [(x*.97, z*1.0) for x, z in M([(8.6, 90.4), (8.6, 84.6)])], L2, every=1.7)
    doors(A, q[0], q[1], MD(2.6, Z(88))+.22, (.2, .72), .74, 1.65); intake(A, wallspot(q[0], q[1], .32)[:2], wallspot(q[0], q[1], .62)[:2], L2-1.9, L2-.4, 3, 2); ports(A, q[0], q[1], L2-1.2, (.12, .88), .17); [A.door(s*1.2, MD(1, Z(90.6))+.22, Z(90.6), 'z-', .74, 1.65) for s in (-1, 1)]
    for x, f, w, hh in ((-1.4, 89.2, 1.5, 1.35), (1.4, 89.2, 1.5, 1.35), (0, 86.3, 2.4, 1.15)): z = Z(f); A.box(w, hh, 1.5, x, L2+hh/2, z, .06, 'grey'); [A.cube(w*.86, .03, .04, x, L2+hh*.3+.12*k, z+.76, 'dark') for k in range(5)]; [A.cube(w*.86, .03, .04, x, L2+hh*.3+.12*k, z-.76, 'dark') for k in range(5)]
    for s in (-1, 1): A.lathe([(.36, 0), (.36, 1.3), (.5, 1.34), (.5, 1.56), (.3, 1.72), (0, 1.74)], s*2.0, L2, Z(86.8), 'y', 20, 'grey'); A.rungs(s*1.3, MD(1, Z(84.4))+.3, L2, Z(84.4), 'z+', .42, .33, .11); raft_flat(A, s*1.45, L2+.22, Z(84.9)+.1, 1.5, .9 if False else 1.4, .17) if False else None
    A.lathe([(.18, 0), (.18, .9), (.3, 1.0), (.3, 1.2), (0, 1.22)], 0, L2, Z(88.0), 'y', 16, 'grey')
    # her lifelines along her waist, open where the boats and ladders come
    F = P('Lifelines'); out.append(F)
    for a, b in ((60.4, 44.6), (74.2, 60.8), (84.2, 80.8), (96.0, 90.6), (104.4, 96.4), (128.0, 105.0), (143.0, 128.4), (161.4, 143.4)): edge_lines(F, a, b, 1.7)
    deck_gear(F, (62.4, 88.9, 96.6, 116.2, 128.6, 141.6, 156.6), (60.2, 117.2, 131.6, 157.4), ())


# ---- her after superstructure -----------------------------------------------------------------------------------------------------------
FCP = [(8.6, 114.2), (12.4, 113.6), (14.4, 112.4), (14.4, 110.4), (12.0, 109.2), (12.0, 104.4), (15.4, 103.4), (15.4, 101.3), (13.6, 100.9)]
AADP = [(4.4, 110.9), (7.3, 110.3), (7.3, 108.5), (5.6, 107.6), (7.5, 107.0), (7.5, 104.0), (6.9, 103.4), (6.9, 101.4)]


def after(out):
    A = P('Deckhouse_After'); out.append(A); lo = lambda x, z: MD(x, z)-.06; f1 = L1-.12
    # her main-deck house, narrow between the mounts; the five-inch handling houses each side and aft
    h = [(7.2, 114.4), (7.2, 97.6)]; q = O(h); A.prism(M(h), lo, f1, 'grey', top=False, bottom=False); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in M(h)], .05, 5, 'grey', closed=True)
    ports(A, q[0], q[1], f1-1.0, (.12, .3, .42, .6, .74, .9), .17); doors(A, q[0], q[1], MD(2.2, Z(106))+.22, (.2, .52, .82), .74, 1.65)
    lv = [(10.6, 116.0), (10.6, 104.0), (7.8, 103.4), (7.8, 98.0)]; deck_plate(A, M(lv), L1, .12, 'wood'); rails(A, [(x*.985, z) for x, z in M(lv)], L1, holes=[(sg*10.6*FT, Z(107.4), 1.5) for sg in (1, -1)]+[(0, Z(98.0), 7.9*FT), (0, Z(116.0), 10.8*FT)], every=1.8)
    v6 = F56[2]; r = 10.6*FT; z6 = Z(F56[1]); A.lathe([(8.4*FT, -4.0), (8.4*FT, -.75), (r, -.2), (r, 0), (0, 0)], 0, v6-.05, z6, 'y', 48, 'grey') if False else A.lathe([(8.2*FT, MD(0, z6)-v6-.3), (8.2*FT, -1.0), (r, -.24), (r, -.02), (0, -.02)], 0, v6, z6, 'y', 52, 'grey')
    for a in (pi, 2.2, -2.2): A.push(T(0, MD(0, z6)+.2, z6) @ RY(a)); A.door(0, 0, 8.2*FT-.02, 'z+', .72, 1.55); A.pop()
    for a in (1.25, -1.25, .7, -.7): A.push(T(0, 0, z6) @ RY(a)); A.port(0, MD(0, z6)+1.5, 8.2*FT, 'z+', .16); A.pop()
    rails(A, ring_of(0, z6, r-.08, n=40), v6-.02, holes=[(0, Z(115.6), 2.0)], every=1.5, h=.9)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; w, f, v, _ = FS[1]; x, z = sg*w*FT, Z(f); o = [(sg*a*FT, Z(b)) for a, b in ((18.4, 109.6), (30.6, 109.6), (30.6, 104.9), (18.4, 104.9))]; A.prism(o, lo, v-.3, 'grey', top=False, bottom=False); A.tube([(a, MD(a, b)+.04, b) for a, b in o], .05, 5, 'grey', closed=True)
        R = 11.0*FT; A.lathe([(R*.76, -.75), (R, -.2), (R, -.02), (0, -.02)], x, v, z, 'y', 52, 'grey'); rails(A, ring_of(x, z, R-.08, n=40), v-.02, holes=[(sg*12.6*FT, Z(107.3), 1.1)], every=1.5, h=.9)
        A.port(sg*(30.6*FT+.01), v-1.2, Z(108.6), X, .17); A.port(sg*(30.6*FT+.01), v-1.2, Z(105.9), X, .17); A.door(sg*18.4*FT, MD(5.6, Z(107.4))+.22, Z(107.4), 'x-' if sg > 0 else 'x+', .72, 1.6); A.door(sg*24*FT, MD(7.3, Z(109.6))+.22, Z(109.6), 'z-', .72, 1.6); A.rungs(sg*30.6*FT, MD(9.3, Z(107.3))+.3, v-.7, Z(107.3), X, .42, .33, .11)
        netbasket(A, sg*(30.6*FT+.34), MD(9.3, Z(107))+.35, Z(106.6), 2.4, .5, .6) if False else None
        # the bridge across to it, stairs, the quads beside No.56
        d = [(sg*10.6*FT, Z(108.4)), (sg*14.2*FT, Z(108.4)), (sg*14.2*FT, Z(106.4)), (sg*10.6*FT, Z(106.4))]; deck_plate(A, d, L1, .08); A.stairs((sg*9.0*FT, MD(2.7, Z(112.6)), Z(112.9)), (sg*9.0*FT, L1, Z(110.6)), .68) if False else A.stairs((sg*13.0*FT, MD(3.9, Z(112.0)), Z(112.2)), (sg*13.0*FT, L1, Z(109.4)), .74); deck_plate(A, [(sg*10.6*FT, Z(109.4)), (sg*14.2*FT, Z(109.4)), (sg*14.2*FT, Z(108.4)), (sg*10.6*FT, Z(108.4))], L1, .08)
        w, f, _, _, r5 = Q_[4]; flared(A, sg*w*FT, Z(f), qy(w, f, .55), r5*FT, 1.14, .55, 32, gap=((-pi/2 if sg > 0 else pi/2), D(46)), foot=.72); ready_box(A, sg*12.4*FT, MD(3.7, Z(117.4)), Z(117.4), 1.4, .95, .6, sg*pi/2)
        raft_rack(A, sg*7.2*FT, MD(2.2, Z(103.6)), Z(103.2), sg*pi/2, 1.2, 1.4, 2.6); mushroom(A, sg*10.0*FT, MD(3, Z(100.2)), Z(100.2), .45, 1.2); hosereel(A, sg*8.4*FT, L1, Z(114.6), 0, .4, .6)
    B = P('After_House'); out.append(B)
    h1 = [(7.1, 113.2), (7.1, 99.0)]; q = O(h1); house(B, M(h1), L1, A2, lip=.03); ports(B, q[0], q[1], L1+1.35, (.08, .2, .36, .5, .7, .9), .17); doors(B, q[0], q[1], L1+.16, (.28, .6, .8), .72, 1.62); [B.port(s*.9, L1+1.35, Z(113.2)-.005, 'z-', .17) for s in (-1, 1)]
    h2 = [(5.0, 113.6), (7.2, 112.6), (7.2, 101.6)]; q = O(h2); house(B, M(h2), A2, FC-.02); ports(B, q[1], q[2], A2+1.35, (.08, .24, .5, .66, .92), .17); doors(B, q[1], q[2], A2+.16, (.36, .8), .72, 1.62); B.door(0, A2+.16, Z(101.6), 'z+', .72, 1.62)
    for sg in (1, -1):
        B.stairs((sg*9.2*FT, L1, Z(105.0)), (sg*9.2*FT, A2, Z(102.4)), .62) if False else B.rungs(sg*7.15*FT, L1+.3, FC, Z(110.6), 'x+' if sg > 0 else 'x-', .42, .33, .11); raft_rack(B, sg*7.1*FT, L1, Z(108.6), sg*pi/2, 1.25, 1.4, 2.2); B.box(.4, .8, 1.4, sg*(7.2*FT+.22), A2+.9, Z(104.4), .04, 'grey'); [B.cube(.02, .05, 1.2, sg*(7.2*FT+.44), A2+.62+.14*k, Z(104.4), 'dark') for k in range(5)]


def afterworks(out):
    B = P('After_Control'); out.append(B)
    fm = M(FCP); deck_plate(B, fm, FC, .12); shields(B, fm, FC-.12, FC+1.2, holes=[(0, Z(100.4), 13.5*FT)], every=1.35)
    for sg in (1, -1):
        for f, b in ((111.4, 14.2), (108.6, 11.8), (106.4, 11.8), (102.4, 15.2)): bracket(B, (sg*7.2*FT, Z(f)), (sg*b*FT, Z(f)), FC-.12, 1.0 if b > 13 else .75, .06)
        pillar(B, sg*13.4*FT, L1 if False else FC-3.2, FC-.12, Z(102.3), .001) if False else None; lines_on(B, [(sg*13.4*FT, Z(100.95)), (sg*5.0*FT, Z(100.95))], FC, every=1.3)
        mk51(B, sg*13.2*FT, FC, Z(102.4), sg*pi/2); mk51(B, sg*12.2*FT, FC, Z(111.5), sg*2.0); lookout(B, sg*10.4*FT, FC, Z(107.9), sg*pi/2); lookout(B, sg*10.4*FT, FC, Z(105.6), sg*pi/2); pelorus(B, sg*10.0*FT, FC, Z(109.4)); B.locker(sg*6.4*FT, FC+.45, Z(104.6), 1.4, .9, .5, sg*pi/2, 'grey')
    # her heavy guns' after director, on its tube
    z = Z(111.7); r = 4.1*FT; B.lathe([(r, 0), (r, DA8-FC-.35), (r+.16, DA8-FC-.2), (r+.16, DA8-FC), (0, DA8-FC)], 0, FC, z, 'y', 44, 'grey'); [B.tube([((r+.01)*math.sin(t), v, z+(r+.01)*math.cos(t)) for t in [2*pi*k/40 for k in range(40)]], .025, 4, 'grey', closed=True) for v in (FC+1.9, AAD)]
    B.push(T(0, 0, z) @ RY(pi-.7)); B.rungs(0, FC+.3, DA8-.1, r, 'z+', .4, .33, .1); B.pop(); B.push(T(0, FC+.15, z) @ RY(pi+.5)); B.door(0, 0, r-.005, 'z+', .6, 1.45); B.pop(); mk34(B, 0, DA8, z, -1)
    for a in (pi, pi-1.5, pi+1.5): B.push(T(0, 0, z) @ RY(a)); B.port(0, FC+1.4, r, 'z+', .15); B.pop()
    h3 = [(5.0, 110.6), (5.0, 101.8)]; q = O(h3); house(B, M(h3), FC, AAD-.02); ports(B, q[0], q[1], FC+1.4, (.1, .3, .48, .85), .16); doors(B, q[0], q[1], FC+.16, (.2, .68), .7, 1.6); B.door(0, FC+.16, Z(101.8), 'z+', .7, 1.6)
    ad = M(AADP); deck_plate(B, ad, AAD, .1); shields(B, ad, AAD-.1, AAD+1.18, holes=[(0, Z(111.7), 4.8*FT), (0, Z(101.2), 5.2*FT)], every=1.3)
    # the anti-aircraft director's tube, her secondary conn against it, the light directors' tubs out on either side
    z = Z(105.8); r = 4.6*FT; H = DA5-AAD; B.lathe([(r, 0), (r, H-.5), (r+.22, H-.3), (r+.22, H-.02), (0, H-.02)], 0, AAD, z, 'y', 48, 'grey'); [B.tube([((r+.01)*math.sin(t), v, z+(r+.01)*math.cos(t)) for t in [2*pi*k/44 for k in range(44)]], .025, 4, 'grey', closed=True) for v in (AAD+1.6, AAD+2.9)]
    for a in (pi-.8, pi+.8): B.push(T(0, 0, z) @ RY(a)); B.rungs(0, AAD+.3, DA5-.4, r, 'z+', .42, .33, .11); B.pop()
    B.push(T(0, AAD+.15, z) @ RY(pi)); B.door(0, 0, r-.005, 'z+', .62, 1.5); B.pop(); mk37(B, 0, DA5, z); mk22(B, 1.85, DA5+3.95, z-.1); B.beam((.95, DA5+3.97, z-.35), (1.85, DA5+3.97, z-.3), .09, .09, 'grey')
    h4 = [(4.6, 104.6), (4.6, 102.3), (3.2, 101.7)]; q = O(h4); house(B, M(h4), AAD, SCT); ports(B, q[0], q[1], AAD+1.45, (.3, .75), .17); ports(B, q[1], q[2], AAD+1.45, (.5,), .17); [B.cube(.7, .4, .03, s*.5, AAD+1.5, Z(101.7)+.01, 'glass') for s in (-1, 1)]; doors(B, q[0], q[1], AAD+.14, (.5,), .62, 1.5)
    v = y(79.6)
    for sg in (1, -1):
        x, zt, R = sg*9.6*FT, Z(104.2), 3.7*FT; tub(B, x, v, zt, R, 1.12, n=26, floor=.1); mk51(B, x, v, zt, sg*pi/2); B.prism([(sg*3.8*FT, zt-.55), (x-sg*.8, zt-.7), (x-sg*.8, zt+.7), (sg*3.8*FT, zt+.55)], v-.1, v, 'grey'); [B.rod((x+sg*.5, v-.1, zt+e), (sg*6.9*FT, AAD+1.15, zt+e*.8), .05, 6, 'grey') for e in (-.6, .6)]; signal12(B, sg*6.2*FT, AAD, Z(103.2), sg*pi/2); lookout(B, sg*6.1*FT, AAD, Z(109.4), sg*2.0)


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); barbette(F, 130, y(49.4))
    # the hangar's hatch: its coaming, the sliding cover on its rails, the rails run on forward
    z0, z1, zr = Z(162.4), Z(153.2), Z(143.4); w = 7.3*FT
    F.prism([(w, z0), (w, z1), (-w, z1), (-w, z0)], lambda x, z: MD(x, z)-.05, lambda x, z: MD(0, z)+.34, 'grey', bottom=False); F.tube([(x, MD(0, z)+.34, z) for x, z in ((w, z0), (w, z1), (-w, z1), (-w, z0))], .06, 6, 'grey', closed=True)
    for i in range(9): z = lerp(z0+.4, z1-.4, i/8); F.beam((-w+.1, MD(0, z)+.37, z), (w-.1, MD(0, z)+.37, z), .14, .06, 'grey')
    for x in (-w*.5, 0, w*.5): F.beam((x, MD(0, z0)+.36, z0+.15), (x, MD(0, z1)+.36, z1-.15), .1, .04, 'grey')
    for sg in (1, -1):
        F.beam((sg*(w+.16), MD(w, z0)+.1, z0), (sg*(w+.16), MD(w, zr)+.1, zr), .09, .2, 'grey'); [F.box(.3, .08, .24, sg*(w+.16), MD(w, z)+.04, z, .02, 'grey') for z in [lerp(z0+.3, zr-.3, i/13) for i in range(14)]]
        # her catapults' turntables: the ring in the deck, the low drum
        x, z = sg*21.4*FT, Z(146.4); v = MD(x, z); F.lathe([(1.75, -.1), (1.75, .1), (1.6, .14), (1.6, .2), (0, .2)], x, v, z, 'y', 44, 'grey'); F.bolts(28, 1.68, x, v+.1, z, r=.03)
        F.box(1.1, .8, 1.3, sg*14.0*FT, MD(4.3, Z(140.6))+.4, Z(140.6), .06, 'grey'); F.cyl(.3, .7, sg*14.0*FT, MD(4.3, Z(141.4))+.5, Z(141.5), 'x', 18, .02, 'dark')
        # her aeroplane cranes at the corners of her stern
        stern_crane(F, sg*17.4*FT, MD(5.3, Z(163.0))+.02, Z(163.0), -sg*.1, side=-sg)
        # the light guns on her quarterdeck behind their screens
        for ww, f, _, _ in OE[9:]: oerlikon_seat(F, sg*ww*FT, MD(ww*FT, Z(f)), Z(f))
        c = [(24.4, 126.0), (30.0, 126.0), (31.0, 125.4), (31.4, 121.9), (30.6, 121.2), (25.4, 121.2)]; ln = [(sg*a*FT, Z(b)) for a, b in c]; ln = ln if sg > 0 else ln[::-1]; F.wall(ln, lambda a, b: MD(a, b)-.03, lambda a, b: MD(a, b)+1.12, .035); F.tube([(a, MD(a, b)+1.12, b) for a, b in ln], .042, 5, 'grey')
        c = [(23.4, 136.7), (28.0, 136.7), (29.6, 135.8), (29.7, 134.4), (28.6, 133.7), (25.0, 133.7)]; ln = [(sg*a*FT, Z(b)) for a, b in c]; ln = ln if sg > 0 else ln[::-1]; F.wall(ln, lambda a, b: MD(a, b)-.03, lambda a, b: MD(a, b)+1.12, .035); F.tube([(a, MD(a, b)+1.12, b) for a, b in ln], .042, 5, 'grey')
        for ww, f in ((22.6, 123.4), (21.8, 135.2)): ready_box(F, sg*ww*FT, MD(ww*FT, Z(f)), Z(f), 1.3, .85, .55, sg*pi/2)
        for f, ww, r, hh in ((121.6, 10.6, .55, 1.2), (132.2, 22.0, .3, .9), (141.6, 9.8, .42, 1.0), (159.6, 11.4, .3, .8), (138.6, 6.4, .3, .9)): mushroom(F, sg*ww*FT, MD(ww*FT, Z(f)), Z(f), r, hh)
        for f in (126.9, 128.3, 129.7): e, a = at_edge(f); F.push(T(sg*(e-2.0), MD(e-2, Z(f))+.2, Z(f)) @ RY(-sg*a)); raft_flat(F, 0, 0, 0, 1.6, 1.4, .17); F.pop()
        for f in (119.8, 128.2): z = Z(f); e, a = at_edge(f); netbasket(F, sg*(e-.72), MD(e-.7, z), z, 2.8, .72, .7, -sg*a)
        hatch(F, sg*9.4*FT, MD(2.9, Z(143.0)), Z(143.0), .95, 1.4); hatch(F, sg*11.0*FT, MD(3.3, Z(123.8)), Z(123.8), .95, 1.4); vent_goose(F, sg*13.2*FT, MD(4, Z(136.4)), Z(136.4), .9, .14, 0); hosereel(F, sg*7.4*FT, MD(2.2, Z(121.8)), Z(121.8), pi, .42, .7)
    # along her stern: lifelines, chocks, bitts, the smoke screen's tanks, her ensign staff
    o = [(ME(Z(f))-.12, Z(f)) for f in (161.8, 163.0, 164.2, 165.2, 165.9, 166.4, 166.7)]; ln = o+[(-x, z) for x, z in o[::-1]]; lines_on(F, ln, lambda x, z: MD(x, z)-.01, every=1.8)
    for s in (1, -1): chock(F, s*ME(Z(165.6))*.93, MD(4, Z(165.4)), Z(165.5), s*.9, 1.1, .44); bitt(F, s*3.4, MD(3.4, Z(165.2)), Z(165.15), pi/2, .17, .62, .9) if s < 0 else None
    chock(F, 0, MD(0, Z(166.6)), Z(166.55), pi/2, 1.1, .44); F.tube([(0, MD(0, Z(166.3)), Z(166.3)), (0, MD(0, Z(166.3))+5.6, Z(166.3)-1.1)], .05, 8, 'grey'); F.lathe([(.09, 0), (.09, .08), (0, .12)], 0, MD(0, Z(166.3))+5.6, Z(166.3)-1.1, 'y', 10, 'grey')
    for x in (-4.1, -3.4): F.cyl(.3, 1.5, x, MD(3.6, Z(164))+.42, Z(164.0), 'z', 16, .06, 'grey'); [F.box(.8, .14, .14, x, MD(3.6, Z(164))+.07, Z(164)+e, .02, 'grey') for e in (-.5, .5)]
    # the fantail's quad, raised on its drum over the hatch's after end
    w_, f, _, r = QF[1]; x, z, v = w_*FT, Z(f), QFY[1]; R = r*FT; b = MD(x, z)-.1-v; F.lathe([(1.5, b), (1.5, -.55), (R-.02, -.1), (R-.02, 0), (0, 0)], x, v, z, 'y', 40, 'grey'); F.lathe([(R-.05, .004), (0, .004)], x, v, z, 'y', 40, 'deck'); g = D(40); shield(F, ring_of(x, z, R, pi-.0+g/2-pi*1.25, pi+g/2-pi*1.25+2*pi-g, 40), v-.05, v+1.12, every=1.4)
    for i in range(10): a = g/2-pi*.25+(i+.5)*(2*pi-g)/10; F.locker(x+(R-.2)*math.sin(a), v+.58, z-(R-.2)*math.cos(a), .7, .7, .2, math.atan2(-math.sin(a), math.cos(a)), 'grey')
    a = -pi*.25; F.push(T(x, 0, z) @ RY(pi-a)); F.rungs(0, MD(0, z)+.2, v, 1.5, 'z+', .42, .33, .11); F.pop()
    for x_, f_ in ((0, 139.4), (0, 136.8)): hatch(F, x_, MD(0, Z(f_)), Z(f_), 1.0, 1.4)


def rigging(out):
    w = P('Rigging'); out.append(w); yf, ym = y(122)+.06, y(114.5)+.06; zf, zm = Z(75.3)-.045*(yf-FB)-.3, Z(100.6)-.06*(ym-A2)-.3
    for q in (-1, 1):
        for x0, x1 in ((4.9, 3.7), (2.7, 2.1)):
            A, B = Vector((q*x0, yf, zf)), Vector((q*x1, ym, zm)); n = 14; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.9*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.035, .965): c = A+(B-A)*t-Vector((0, 4*.9*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        w.rod((q*.14, y(116), zf+.5), (q*3.2, FB+1.0, Z(76.8)), .016, 4, 'rail'); w.rod((q*.14, y(109), zm+.5), (q*3.2, A2+1.0, Z(98.6)), .016, 4, 'rail'); w.rod((q*.14, y(109), zm+.5), (q*4.0, FC+.1, Z(100.96)), .016, 4, 'rail')
        for t in (.42, .52, .62, .72, .82): w.rod((q*6.1*t, yf-.1, zf), (q*(3.9+1.8*(t-.42)*2.4), FB+1.0, Z(75.3)+.05), .008, 3, 'rail')
