"""Steel Currents: Naval Battles. USS New Orleans (CA-32) as she came out of Mare
Island in March 1945: her bridge cut down and rebuilt, quadruple Bofors in place of
the 1.1-inch, one catapult to starboard and one crane to port.

Off the Navy's booklet of general plans for the class (see neworleans_lines.py) and the
yard's photographs of her of 8 March 1945. Positions are read off the plans: frames
(Z), feet of half-breadth, feet over her base line (y). Her searchlights and signal
lights are the game's own (shared/lampSeats.js), and so is her catapult's girder."""
from common import *
from hullform import number, FT
from neworleans_lines import L, STATIONS, STERN
from parts import onside, anchor, bilge_keel, rudder
import usn_cruiser as us
import guns as light
from usn_cruiser import *

Z, y = L.z, L.y
P.port_seg = 12
UD = lambda x, z: L.deck(x, z, False)                          # her upper deck, forward
MD = lambda x, z: L.deck(x, z, True)                           # her main deck
UE = lambda z: L.edge(z, False)
ME = lambda z: L.edge(z, True)
COMM, SIG, NAV, BAT, FC, FCT = (y(h) for h in (50.75, 62.17, 71, 80, 87, 91.6))
LOW, HIGH = y(53.7), y(62.6)                                   # the light guns' platforms round her funnels
HANG, ADP, ADT = y(55.25), y(66.25), y(75.7)                   # over her hangar, her after director's platform, its house's top


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))


KINDS = {**{k: us.KINDS[k] for k in ('t203r', 's25', 'aa4')}, 'aa1': light.KINDS['aa1']}
Q_ = [(17.75, 53.4, SIG, 10.0), (13.2, 134.5, y(36.75), 9.25)]                                  # her Bofors: hw, frame, floor, tub ft
QP, QS = (16.9, 104.3, HANG, 9.4), (23.0, 99.6, HANG, 9.4)                                      # on her hangar, port and starboard
SEATS = [('t203r', 'Turret_1', 0, y(51.5)-1.31, Z(26.1), 0), ('t203r', 'Turret_2', 0, y(60.7)-1.31, Z(38), 0), ('t203r', 'Turret_3', 0, y(42.6)-1.31, Z(119), pi)]
F5 = [(23.5, 49.0, None), (23.2, 59.4, UD), (20.8, 67.2, UD), (23.5, 74.7, UD)]
OE = [(6.4, 4.4, UD, .5), (13.75, 31.7, UD, .9), (17.2, 44.5, COMM, pi/2), (5.0, 44.9, SIG, .5), (10.6, 75.7, LOW, 2.0), (10.6, 72.1, LOW, 1.1), (12.5, 69.3, LOW, 1.9), (12.5, 65.3, LOW, 1.2),
      (12.6, 109.0, ADP, 2.2), (14.6, 113.2, MD, 2.3)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, d) in enumerate(F5): x, z = sg*w*FT, Z(f); SEATS.append(('s25', f'Five_{s}{i+1}', x, (d(x, z) if d else COMM)+.03, z, sg*(.35 if i == 0 else .45 if i < 3 else 1.9)))
    for i, (w, f, d, a) in enumerate(OE): x, z = sg*w*FT, Z(f); SEATS.append(('aa1', f'Oerlikon_{s}{i+1}', x, (d(x, z) if callable(d) else d)+.03, z, sg*a))
    for i, (w, f, h, r) in enumerate(Q_): SEATS.append(('aa4', f'Bofors_{s}{i+1}', sg*w*FT, h+.02, Z(f), sg*(1.2 if i == 0 else 2.2)))
SEATS += [('aa4', 'Bofors_P3', QP[0]*FT, HANG+.02, Z(QP[1]), 1.7), ('aa4', 'Bofors_S3', -QS[0]*FT, HANG+.02, Z(QS[1]), -1.7),
          ('aa1', 'Oerlikon_P11', 5.0*FT, HIGH+.03, Z(66.0), 1.2), ('aa1', 'Oerlikon_S11', -5.0*FT, HIGH+.03, Z(68.3), -2.0), ('aa1', 'Oerlikon_12', 0, HANG+.03, Z(114.2), pi),
          ('aa1', 'Oerlikon_S13', -18.6*FT, HANG+.03, Z(105.8), -2.0), ('aa1', 'Oerlikon_S14', -22.3*FT, HANG+.03, Z(103.7), -1.9), ('aa1', 'Oerlikon_P13', 27.6*FT, HANG+.03, Z(98.0), 1.6)]

SHEET = {'main': ['t203r'], 'sec': ['s25'], 'aa': [
    ('aa4', '40mm Bofors', 40, .26, 3400, 'quad', (-.26, 1.57), ['Six quads: a pair in tubs on her signal bridge, a pair on her quarterdeck,', "one either side over her hangar, the port one abaft the other."]),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', None, ['Twenty-six single Oerlikons, from her bow round her bridge, her funnels', 'and her after director to beside No.3.'])]}
VIEWS = {'bow': ((60, 24, 135), (0, 6, 25), 32), 'quarter': ((-62, 26, -135), (0, 6, -25), 32), 'port': ((230, 14, 0), (0, 9, 0), 44), 'stbd': ((-230, 14, 0), (0, 9, 0), 44), 'top': ((0, 240, 0), (0, 0, .01), 43),
         'bridge': ((26, 24, 62), (0, 14, 25), 34), 'bridgeaft': ((-28, 28, 0), (0, 14, 22), 38), 'fcsl': ((16, 15, 88), (0, 7, 60), 40), 'waist': ((30, 20, -20), (0, 8, 2), 44), 'waist2': ((-30, 20, 26), (0, 8, 0), 44),
         'hangar': ((26, 24, -12), (0, 9, -34), 44), 'after': ((-26, 24, -76), (0, 9, -44), 40), 'stern': ((20, 14, -104), (0, 4, -74), 38), 'under': ((34, -14, -110), (0, -3, -58), 34), 'mast': ((26, 36, 44), (0, 27, 22), 38), 'bowlow': ((30, 2.5, 110), (0, 4, 66), 34)}


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN); H.crease = 40; out.append(H)
    dk(top, lambda z: 'wood' if z < Z(23) else 'deck'); dk(low, lambda z: 'wood')
    underwater(out); sides(out); forecastle(out); bridge(out); tower(out); foremast(out); amidships(out); platforms(out); waist(out); hangar(out); after(out); mainmast(out); fantail(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203r': 30})


# ---- below her waterline ---------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); out.append(K)
    # her skeg down to her base line, rounded up at its heel
    a = [(Z(f), y(L.k(f)+1.3)) for f in (104, 108, 112, 116, 120, 124, 126.2)]; prof = [(Z(104), y(-.02)), (Z(122.6), y(-.02)), (Z(123.6), y(.25)), (Z(124.6), y(1.5)), (Z(125.6), y(4.4)), (Z(126.2), y(6.0))]
    K.side(prof+a[::-1][1:-1], .42, 0, mat='hull', c=.14)
    bilge_keel(K, L, Z(103), Z(50), y=lambda z: y(lerp(6.6, 4.9, min(1, max(0, (z-Z(103))/22)))), d=.78)
    # her four shafts, their bossings and struts
    for sg in (1, -1):
        for x0, f0, x1, h0, f1, h1, arms in ((13.5, 104, 22.0, 9.4, 121.6, 6.95, ((119.6, 15.0, 25.2),)), (6.0, 118, 10.0, 8.2, 133.6, 7.0, ((131.4, 5.2, 14.4), (125.5, 4.6, 13.0)))):
            A, B = Vector((sg*x0*FT, y(h0), Z(f0))), Vector((sg*x1*FT, y(h1), Z(f1))); d = B-A; u = d.normalized(); at = lambda f: A+d*((f-f0)/(f1-f0))
            K.tube([A, B], .24, 16, 'hull'); q = f0+(5.5 if x1 > 15 else 2.5); K.tube([at(f0)+Vector((0, .1, 0)), at(q-1.6), at(q), at(q+.9)], .42, 18, 'hull')
            for f, i, o in arms:
                c = at(f); K.tube([c-u*.78, c-u*.62, c+u*.62, c+u*.78], .4, 18, 'hull')
                for X in (i, o):
                    e = Vector((sg*X*FT, 0, c.z+.1)); e.y = next((v for v in [c.y+.02*k for k in range(500)] if L.half(e.z, v) > X*FT), c.y+2.5)+.18; foil(K, c, e, .95, .15)
    rudder(K, [(y(.5), Z(134.2)), (y(7), Z(134.05)), (y(15.4), Z(134.05))], [(y(.5), Z(138.9)), (y(2), Z(139.6)), (y(8), Z(139.75)), (y(15.4), Z(139.6))], .62)
    K.lathe([(.42, y(15)), (.42, y(18.2))], 0, 0, Z(135.6), 'y', 20, 'hull')


# ---- on her side ----------------------------------------------------------------------------------------
BW = lambda z: MD(99, z)+1.05                                 # her waist's bulwark


def sponson(p, pts, yt, drop=1.15, mat='wood'):
    """Decking carried out past her side for a gun's crew: `pts` (hw ft, frame) along its edge, aft to forward."""
    q = [(max(x, UE(z)+.015), z) for x, z in O(pts)]; fine = [q[0]]
    for a, b in zip(q, q[1:]): fine += [(lerp(a[0], b[0], k/3), lerp(a[1], b[1], k/3)) for k in (1, 2, 3)]
    q = fine; n = len(q); m = 5; f = (lambda x, z: yt(x, z)) if callable(yt) else (lambda x, z: yt)
    for sg in (1, -1):
        R = []
        for x, z in q:
            o = x-UE(z); e = f(9, z); d = .16+drop*min(1, o/.75)**.8; row = [(UE(z)-.1, e), (x, e), (x, e-.13)]
            for k in range(1, m+1): t = k/m; row.append((lerp(x, L.half(z, e-d)-.02, t**.8), e-.13-(d-.13)*(1-(1-t)**1.35)))
            R.append([(sg*a, b, z) for a, b in row])
        w = len(R[0]); V = [v for r in R for v in r]
        F = [(i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1) for i in range(n-1) for j in range(w-1)]; F = [g[::-1] if sg > 0 else g for g in F]; F = [g[::-1] for g in F]
        p.add(V, F[0::w-1], mat); p.add(V, [g for i, g in enumerate(F) if i % (w-1)], 'grey')
        for c in (0, n-1): p.add(R[c][1:], [tuple(range(w-1))[::1 if (c == 0) == (sg > 0) else -1]], 'grey')
        p.tube([r[1] for r in R], .045, 6, 'grey')


B8 = [(20.5, 77.6), (26.4, 77.35), (28.0, 77.0), (30.6, 76.1), (32.0, 75.1), (32.0, 74.2), (30.6, 73.0), (28.6, 72.0), (27.75, 71.3)]
B6 = [(27.75, 71.3), (27.75, 69.8), (28.4, 68.4), (28.9, 67.2), (28.4, 65.9), (27.75, 64.6), (27.75, 63.2)]
B4 = [(27.75, 63.2), (28.7, 62.2), (30.7, 61.1), (32.0, 60.0), (32.0, 59.0), (30.7, 57.9), (28.2, 56.8), (26.0, 56.3), (21.5, 56.1)]


def sides(out):
    F = P('Hull_Fittings'); out.append(F); top, low = L.top, L.low
    for q in (top, low):                                       # half rounds at her deck edges; her upper strake's stringer angle
        for sg in (1, -1): F.tube([(sg*(x+.012), v+.01, z) for x, v, z in q], .055, 6, 'grey')
    F.tube([(0, y(h), L.z(L.stem(h))+.015) for h in (3, 8, 13, 18, 22, 27, 33, 40, 46.8, 51.8)], .07, 8, 'hull')
    # her armour belt's edge and the strake along her main deck forward
    for sg in (1, -1):
        zs = [lerp(Z(75), Z(6), i/26) for i in range(27)]; F.tube([(sg*(L.half(z, L.main_y(z))+.012), L.main_y(z), z) for z in zs], .04, 5, 'grey')
        zs = [lerp(Z(107), Z(40), i/20) for i in range(21)]; hb = y(27.2); F.tube([(sg*(L.half(z, hb)+.01), hb, z) for z in zs], .06, 5, 'grey')
    # her scuttles, by decks
    for sg in (1, -1):
        for fs, h in (((8.5, 10.6, 13.0, 15.2, 17.4, 19.6, 21.8, 24.4, 28.0, 29.7, 31.4, 33.4, 35.2, 37.3, 39.5, 41.4, 43.6, 46.0, 48.2, 50.4, 53.0, 56.6, 60.0, 63.2, 66.4, 69.6), 40.0), ((13, 17, 21.8, 26, 30, 34, 38, 42, 46), 31.0), ((104.6, 107.5, 110, 113.4, 116, 119.5, 122.4, 125, 127.6, 130.6, 133, 136, 139), 30.6)):
            for f in fs:
                v = y(h)+(L.main_y(Z(f))-y(34.2))*.8; side_port(F, L, sg, Z(f), v)
        for f, h in ((40, 24), (52, 25), (58, 23.6), (63, 24.4), (71, 23.6), (78, 25), (84, 23.7), (92, 24.6), (101, 23.8), (110, 25), (120, 24), (131, 24.6)):
            x, a, b = onside(L, Z(f), y(h)); F.push(T(sg*(x-.02), y(h), Z(f)) @ RY(sg*(pi/2-a))); F.lathe([(.16, 0), (.16, .07), (.11, .07), (.11, .01), (0, .01)], seg=14, mat='hull'); F.pop()
        # rungs up her side, boat booms swung back along it
        for f in (47.0, 81.8, 128.0):
            z = Z(f); h0, h1 = y(24.5), (MD if f > 76 else UD)(99, z)-.1; v = h0
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for f0, f1, m in ((52.5, 44.2, 0), (124.5, 131.6, 1)):
            v = ((MD if m else UD)(99, Z((f0+f1)/2)))-.42; q = [(sg*(L.half(z, v)+.16), v, z) for z in [lerp(Z(f0), Z(f1), i/6) for i in range(7)]]; F.tube(q, .1, 9, 'wood')
            for k in (0, 3, 6): F.cube(.3, .1, .14, q[k][0]-sg*.1, v-.12, q[k][2], 'grey')
        # propeller guards
        g = [(o, f) for f, o in ((117.8, -.1), (119.0, .62), (121.0, .95), (123.4, .98), (125.2, .6), (126.3, -.1))]; v = y(25.6); q = [(sg*(L.half(Z(f), v)+o), v, Z(f)) for o, f in g]; F.tube(q, .09, 8, 'grey'); F.tube([(a, b-.34, c) for a, b, c in q], .06, 7, 'grey')
        for f in (119.8, 121.8, 123.9): z = Z(f); F.beam((sg*(L.half(z, v)-.1), v-.02, z), (sg*(L.half(z, v)+.92), v-.02, z), .1, .12, 'grey'); F.rod((sg*(L.half(z, v+1.1)-.05), v+1.1, z), (sg*(L.half(z, v)+.86), v, z), .05, 6, 'grey')
    # guns' sponsons on her upper deck, their bulwarks and the screens between them
    for B_ in (B8[1:], B6, B4[:-1]): sponson(F, B_, UD)
    line = O(B8)+O(B6)[1:]+O(B4)[1:]; hb = 1.27
    for sg in (1, -1):
        q = [(sg*x, z) for x, z in line]; q = q if sg > 0 else q[::-1]; F.wall(q, lambda x, z: UD(9, z)-.04, lambda x, z: UD(9, z)+hb, .035); F.tube([(x, UD(9, z)+hb, z) for x, z in q], .045, 6, 'grey')
        for a, b in zip(line, line[1:]):
            n = max(1, round(math.dist(a, b)/1.3))
            for i in range(n):
                x, z = lerp(a[0], b[0], (i+.5)/n), lerp(a[1], b[1], (i+.5)/n); w = math.atan2(b[1]-a[1], -(b[0]-a[0])) if False else math.atan2(b[1]-a[1], b[0]-a[0]); nx, nz = math.sin(w), -math.cos(w); e = UD(9, z)
                F.push(T(sg*x, e, z) @ RY(math.atan2(-sg*nx, -nz))); F.side([(.03, 0), (.42, 0), (.1, hb-.12), (.03, hb-.12)], .03, 0, mat='grey'); F.pop()
        for f, w0, w1 in ((71.3, 19.4, 27.7), (63.2, 19.4, 27.7)):
            z = Z(f); c = [(sg*w1*FT, z), (sg*(w0+1.6)*FT, z), (sg*(w0+.3)*FT, z+(.35 if f < 70 else -.35)), (sg*w0*FT, z+(1.0 if f < 70 else -1.0))]; F.wall(c, lambda x, z: UD(x, z)-.03, lambda x, z: UD(9, z)+hb, .035); F.tube([(x, UD(9, b)+hb, b) for x, b in c], .045, 6, 'grey')
    # her waist's bulwark, swept up at both ends to what stands over it
    zs = [Z(76.2)]+[Z(f) for f in (76.6, 77.0, 77.5, 78.0, 79, 80.5, 82, 83.5, 85, 86.5, 88.0, 88.9)]; za = [Z(f) for f in (90.3, 91.2, 92.6, 93.6, 94.4, 94.9, 95.4, 95.9)]
    def tp(z):
        f = L.f(z)
        if f < 78: t = (f-76.2)/1.8; return lerp(UD(99, Z(76.2)), BW(z), 1-(1-t)**2.6)
        if f > 94.4: t = (f-94.4)/1.5; return lerp(BW(z), y(43.4), t**2.2)
        return BW(z)
    for sg in (1, -1):
        for zz in (zs, za):
            q = [(sg*(ME(z)-.015), z) for z in zz[::-1]]; q = q if sg > 0 else q[::-1]; F.wall(q, lambda x, z: MD(99, z)-.05, lambda x, z: tp(z), .035); F.tube([(x, tp(z), z) for x, z in q], .05, 6, 'grey')
            for x, z in q[1:-1]:
                if tp(z)-MD(99, z) < 1.4: F.front([(x-sg*.03, MD(9, z)), (x-sg*.46, MD(8.5, z)+.0), (x-sg*.09, tp(z)-.12), (x-sg*.03, tp(z)-.12)], .035, z, mat='grey')
        for f in (79.7, 83.0, 87.2, 92.0): z = Z(f); F.cube(.03, .2, .8, sg*(ME(z)+.0), MD(99, z)+.2, z, 'dark')
        # her accommodation ladder, housed along the gap: its head platform and davit
        z = Z(89.6); x = sg*(ME(z)+.55); v = MD(99, z)-.02; F.box(1.1, .07, 1.45, x, v, z, .02, 'grey'); F.stairs((sg*(ME(z)+.42), y(24.2), Z(94.2)), (sg*(ME(z)+.42), v, z-.72), .72); F.box(1.0, .07, 1.0, sg*(ME(Z(94.6))+.5), y(24.1), Z(94.7), .02, 'grey')
        for q in (-.6, .6): F.rod((sg*(ME(z)-.05), v-.95, z+q), (sg*(ME(z)+1.0), v-.05, z+q), .035, 6, 'grey')
        lines_on(F, [(x+sg*.5, z-.65), (x+sg*.5, z+.65)], v, every=1.3)
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, L, '32', Z(9.2), y(40.6), .92); number(N_, L, '32', Z(137.4), y(32.6), .8)


# ---- her forecastle ---------------------------------------------------------------------------------------------
def at_edge(f, main=False): z = Z(f); e = ME if main else UE; return e(z), math.atan2(e(z-.5)-e(z+.5), 1.0)


def forecastle(out):
    F = P('Forecastle'); out.append(F)
    anchor(F, L, Z(5.1), y(43.4), .95)
    for sg in (1, -1):
        # chains from the hawse pipes over the wildcats, down their pipes
        h, w = (sg*1.15, Z(7.4)), (sg*.78, Z(19.6)); n = 14
        F.cable([(lerp(h[0], w[0], i/n), UD(lerp(h[0], w[0], i/n), lerp(h[1], w[1], i/n))+.09, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*.72, UD(0, Z(20.1))+.35, Z(20.0))], .06)
        F.lathe([(.36, 0), (.36, .12), (.25, .2), (.16, .2), (.16, .02), (0, .02)], sg*1.18, UD(1.2, Z(7.0)), Z(7.0), 'y', 20, 'grey')
        for f in (9.6, 12.4): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.34, .26, .7, xx, UD(1, z)+.15, z, .04, 'grey'); F.beam((xx, UD(1, z)+.26, z), (xx, UD(1, z)+.5, z-.3), .06, .06, 'dark'); F.beam((xx, UD(1, z)+.03, z-.35), (xx*.99, UD(1, z)+.03, z-1.6), .1, .05, 'dark')
        # her two capstans, warping heads and brakes
        x, z = sg*.86, Z(20.6); v = UD(.9, z); F.lathe([(.74, -.03), (.74, .06), (.6, .1), (.52, .2), (.36, .3), (.33, .62), (.38, .84), (.54, .95), (.54, 1.06), (.44, 1.14), (0, 1.16)], x, v, z, 'y', 28, 'grey')
        for k in range(8): a = 2*pi*k/8; F.beam((x+.35*math.cos(a), v+.3, z+.35*math.sin(a)), (x+.4*math.cos(a), v+.84, z+.4*math.sin(a)), .06, .06, 'grey'); F.cube(.12, .08, .12, x+.5*math.cos(a), v+1.0, z+.5*math.sin(a), 'dark', RY(-a))
        F.lathe([(.12, 0), (.1, .7), (0, .72)], sg*1.75, UD(1.7, Z(19.8)), Z(19.8), 'y', 12, 'grey'); F.handwheel(.24, sg*1.75, UD(1.7, Z(19.8))+.82, Z(19.8), ax='y', mat='dark', knob=False)
        # the shields round her bow's Oerlikons, a coaming and ready boxes in them
        q = [(2.6, 5.9), (8.9, 5.85), (8.3, 3.3), (6.0, 2.35), (3.0, 2.35)]; c = [(sg*min(w*FT, UE(Z(f))-.12), Z(f)) for w, f in q]; c = c if sg > 0 else c[::-1]
        F.wall(c, lambda x, z: UD(x, z)-.03, lambda x, z: UD(0, Z(4.4))+1.18, .035); F.tube([(a, UD(0, Z(4.4))+1.18, b) for a, b in c], .045, 6, 'grey')
        for (a, b), (e, g) in zip(c, c[1:]):
            for t in (.25, .75): X, Q = lerp(a, e, t), lerp(b, g, t); F.beam((X*.985+sg*.0, UD(X, Q), Q+(-.05 if Q > Z(4.4) else .05)), (X*.985, UD(0, Z(4.4))+1.1, Q+(-.05 if Q > Z(4.4) else .05)), .04, .06, 'grey')
        ready_box(F, sg*1.45, UD(1.4, Z(5.1)), Z(5.1), .8, .62, .4, pi/2)
        lathe_seat = lambda x, z, v: F.lathe([(.55, -.06), (.55, .03), (0, .03)], x, v, z, 'y', 28, 'grey'); lathe_seat(sg*6.4*FT, Z(4.4), UD(6.4*FT, Z(4.4))); lathe_seat(sg*13.75*FT, Z(31.7), UD(13.75*FT, Z(31.7)))
        # beside her first turret: the Oerlikon's shield, paravanes on their chocks, reels, vents
        c = [(sg*(13.75*FT+1.55*math.sin(a)), Z(31.7)+1.55*math.cos(a)) for a in [lerp(D(-35), D(205), i/14) for i in range(15)]]; c = c[::-1] if sg > 0 else c
        F.wall(c, lambda x, z: UD(x, z)-.03, lambda x, z: UD(4, Z(31.7))+1.15, .035); F.tube([(a, UD(4, Z(31.7))+1.15, b) for a, b in c], .045, 6, 'grey')
        ready_box(F, sg*2.75, UD(2.8, Z(32.4)), Z(32.2), .9, .66, .42, sg*pi/2)
        paravane(F, sg*6.4, UD(6.4, Z(35.4)), Z(35.6), sg*.05)
        for f in (.9, 11.0, 22.2, 33.2, 45.4, 54.6): e, a = at_edge(f); chock(F, sg*(e-.22), UD(e-.2, Z(f)), Z(f), -sg*a, 1.05, .42)
        for f in (12.4, 23.8, 34.3, 43.8, 55.6): e, a = at_edge(f); bitt(F, sg*(e-.85), UD(e-.8, Z(f)), Z(f), -sg*a, .17, .62, .85)
        for f, w, r, hh in ((15.7, 8.0, .26, .85), (24.6, 13.0, .3, .95), (28.4, 15.5, .24, .75), (40.4, 22.8, .28, .85)): mushroom(F, sg*w*FT, UD(w*FT, Z(f)), Z(f), r, hh)
        hosereel(F, sg*10.6*FT, UD(3.2, Z(16.4)), Z(16.4), sg*.2, .4, .7); vent_goose(F, sg*4.4*FT, UD(1.3, Z(15.4)), Z(15.4), .8, .13, pi)
        # life nets in a long heap at her side, as she had them
        z = Z(17.6); e, a = at_edge(17.6); netbasket(F, sg*(e-.62), UD(e-.6, z), z, 3.4, .72, .7, -sg*a)
        # her lifelines
        r = [Z(f) for f in (-1.4, .4, 2.2)]; lines_on(F, [(sg*(UE(z)-.1), z) for z in r], lambda x, z: UD(x, z)-.01)
        zz = [lerp(Z(6.1), Z(45.8), i/14) for i in range(15)]; lines_on(F, [(sg*(UE(z)-.1), z) for z in zz], lambda x, z: UD(x, z)-.01, every=2.0); lines_on(F, [(sg*(UE(Z(f))-.1), Z(f)) for f in (52.0, 54, 56.0)], lambda x, z: UD(x, z)-.01, every=2.0)
        # the breakwater abaft her capstans
        A, B = (.03, Z(21.9)), (17.2*FT, Z(23.4)); n = 8; q = [(sg*lerp(A[0], B[0], i/n), lerp(A[1], B[1], (i/n)**1.3)) for i in range(n+1)]; tp = lambda x: 1.0-.45*(abs(x)/5.3)**2
        F.wall(q if sg < 0 else q[::-1], lambda x, z: UD(x, z)-.03, lambda x, z: UD(x, z)+tp(x), .045); F.tube([(x, UD(x, z)+tp(x), z) for x, z in q], .04, 6, 'grey')
        for i in range(1, 8, 2): x, z = q[i]; F.side([(z-.06, UD(x, z)-.02), (z-.75, UD(x, z)-.02), (z-.06, UD(x, z)+tp(x)*.86)], .04, x, mat='grey')
    hatch(F, 0, UD(0, Z(10.8)), Z(10.8), .95, 1.25); hatch(F, 1.6, UD(1.6, Z(15.2)), Z(14.6), .8, 1.1); hatch(F, -1.6, UD(1.6, Z(15.2)), Z(14.6), .8, 1.1); hatch(F, 0, UD(0, Z(17.4)), Z(17.4), 1.1, 1.5)
    F.tube([(0, UD(0, Z(-1.2))-.02, Z(-1.2)), (0, UD(0, Z(-1.2))+4.6, Z(-1.3))], .045, 8, 'grey'); F.lathe([(.07, 0), (.07, .07), (0, .11)], 0, UD(0, Z(-1.2))+4.6, Z(-1.3), 'y', 10, 'grey')
    # paravane gear at her stem: the clump cable's fairlead and its davit
    F.tube([(0, UD(0, Z(-1.6)), Z(-1.75)), (0, UD(0, Z(-1.6))+.9, Z(-1.85)), (0, UD(0, Z(-1.6))+1.35, Z(-2.15)), (0, UD(0, Z(-1.6))+1.4, Z(-2.5))], .06, 8, 'grey'); F.lathe([(.16, -.06), (.16, .06), (0, .06)], 0, UD(0, Z(-1.6))+1.28, Z(-2.5), 'x', 14, 'dark')
    # barbettes under her forward turrets
    barbette(F, Z(26.1), UD(0, Z(26.1))-.35, y(51.5)-1.31); barbette(F, Z(38), COMM-.1, y(60.7)-1.31)


def barbette(p, z, y0, y1, r=10.2*FT):
    p.lathe([(r, y0), (r, y1-.16), (r+.07, y1-.14), (r+.07, y1-.03), (r-.12, y1), (0, y1)], 0, 0, z, 'y', 64, 'grey')
    for k in range(24): a = 2*pi*k/24; p.push(T(0, 0, z) @ RY(a)); p.cube(.07, .05, .05, 0, y1-.2, r+.02, 'grey'); p.pop()


# ---- her deckhouses forward, her bridge -------------------------------------------------------------------------------
COMM_ = [(6.0, 57.4), (20.6, 53.9), (20.6, 52.3), (25.3, 51.95), (28.6, 51.25), (30.7, 50.2), (31.3, 49.1), (30.7, 48.0), (28.4, 46.7), (26.0, 46.05), (19.8, 45.8), (19.8, 43.1), (20.0, 38.3), (7.6, 32.9)]
SIG_ = [(13.4, 57.6), (13.2, 55.4), (14.2, 49.8), (13.0, 48.8), (13.0, 46.3), (6.6, 43.8)]
NAV_ = [(3.3, 57.4), (9.5, 56.06), (12.25, 54.25), (12.25, 49.25), (14.2, 48.6), (14.2, 47.6), (9.3, 47.35), (4.4, 45.75)]
BAT_ = [(8.75, 54.4), (8.75, 49.6), (14.1, 49.5), (14.1, 47.2), (10.0, 44.0)]
FC_ = [(4.7, 54.7), (12.1, 53.3), (12.1, 48.7), (4.4, 47.5)]


def bridge(out):
    A = P('Deckhouse_Forward'); out.append(A)
    h0 = [(9.5, 56.4), (9.5, 54.0), (20.0, 54.0), (19.6, 38.2), (7.0, 33.0)]
    A.prism(M(h0), lambda x, z: UD(x, z)-.06, COMM-.02, 'grey', top=False, bottom=False); A.tube([(x*1.003, UD(x, z)+.04, z) for x, z in M(h0)], .045, 5, 'grey', closed=True)
    deck_plate(A, M(COMM_), COMM, .12, 'wood')
    w = O(h0)
    for sg in (1, -1):
        # doors and ports in her house's sides, the blast baffles over them
        for f in (52.6, 45.2, 40.2): A.door(sg*19.8*FT*(1.003 if f > 45 else 1.0), UD(5.9, Z(f))+.28, Z(f), 'x+' if sg > 0 else 'x-', .72, 1.65)
        for f in (51.0, 49.3, 47.4, 43.6, 42.0): A.port(sg*(lerp(20, 19.6, (54-f)/15.8)*FT+.01), COMM-.85, Z(f), 'x+' if sg > 0 else 'x-', .17)
        # the sponson's pillars and its brackets
        for f, x in ((51.6, 25.6), (47.0, 25.6), (54.0, 20.4)): z = Z(f); pillar(A, sg*x*FT*.98, UD(x*FT, z), COMM-.12, z, .09) if f < 53 else None
        for f, x in ((51.2, 28.0), (49.6, 30.6), (48.2, 30.4), (46.8, 27.6)): bracket(A, (sg*20.0*FT, Z(f)), (sg*x*FT, Z(f)), COMM-.12, .95, .06)
        for f, x in ((44.0, 19.7),): pass
        # rafts on their skids abreast it, life lines on the platform, the stairs up
        raft_rack(A, sg*22.6*FT, UD(6.9, Z(42.0)), Z(42.0), sg*pi/2, 1.15)
        A.stairs((sg*17.4*FT, UD(5.3, Z(56.6)), Z(56.9)), (sg*17.4*FT, COMM, Z(54.6)), .75); A.stairs((sg*11.0*FT, COMM, Z(54.8)), (sg*11.0*FT, SIG, Z(52.4)), .7)
        A.tube([(sg*(19.9*FT+.08), COMM-.32, Z(f)) for f in (53.8, 48, 42, 38.6)], .04, 6, 'grey')
        # her boat boom's heel and ladder rungs forward
        A.rungs(sg*(lerp(19.6, 7, .35)*FT), UD(4, Z(36.4))+.3, COMM, Z(lerp(38.2, 33, .35)), 'x+' if sg > 0 else 'x-', .42, .34, .1)
        ready_box(A, sg*12.6*FT, UD(3.8, Z(55.4)), Z(55.4), 1.3, .95, .6, 0); mushroom(A, sg*21.9*FT, UD(6.7, Z(55.2)), Z(55.2), .24, .7)
        # the gun's bulwark, the Oerlikon's little screen forward of it
        b = O(COMM_[3:10]); b = [(sg*x, z) for x, z in b]; shield(A, b if sg > 0 else b[::-1], COMM-.12, COMM+1.12, every=1.4)
        c = [(sg*(17.2*FT+1.5*math.sin(a)), Z(44.5)+1.4*math.cos(a)) for a in [lerp(D(-60), D(62), i/8) for i in range(9)]]; shield(A, c[::-1] if sg > 0 else c, COMM, COMM+1.1, every=1.2)
        A.lathe([(.52, 0), (.52, .03), (0, .03)], sg*17.2*FT, COMM, Z(44.5), 'y', 26, 'grey')
        ready_box(A, sg*14.4*FT, COMM, Z(50.4), 1.5, .95, .6, sg*pi/2); ready_box(A, sg*16.8*FT, COMM, Z(52.9), 1.4, .95, .6, 0); hosereel(A, sg*10.2*FT, COMM, Z(44.6), sg*.7, .4, .6)
        netbasket(A, sg*(20*FT+.36), COMM-.72, Z(40.6), 3.2, .62, .7)
        A.beam((sg*20*FT, COMM-.72, Z(39.6)), (sg*(20*FT+.66), COMM-.74, Z(39.6)), .07, .08, 'grey'); A.beam((sg*20*FT, COMM-.72, Z(41.6)), (sg*(20*FT+.66), COMM-.74, Z(41.6)), .07, .08, 'grey')
        # life rafts on edge abaft the sponson
        carley(A, sg*(20.9*FT), COMM+.98, Z(53.1)+.1, RZ(sg*(pi/2-.12)), 1.4, 2.0, .17) if False else None
    rails(A, [(x*.99, z) for x, z in M(COMM_)], COMM, holes=[(sg*23.5*FT, Z(49), 11*FT) for sg in (1, -1)]+[(sg*17.4*FT, Z(54.6), .75) for sg in (1, -1)]+[(0, Z(57.4), 2.4)], every=1.9)
    for i, (a, b) in enumerate(zip(w[-2:], w[-1:])): ports(A, a, b, COMM-.85, (.25, .55, .85), .17)
    A.door(0, UD(0, Z(33))+.3, Z(33.0), 'z+', .74, 1.65); [A.port(q*1.35, COMM-.85, Z(33.0)+.005, 'z+', .17) for q in (-1, 1)]; [A.door(q*1.6, UD(1.6, Z(56.4))+.28, Z(56.4), 'z-', .72, 1.65) for q in (-1, 1)]
    # ---- the house on her communication platform
    B = P('Bridge'); out.append(B); h1 = [(12.0, 51.9), (12.0, 48.3), (3.2, 45.5)]; h1b = [(9.2, 56.4), (9.2, 53.6), (5.0, 53.6), (5.0, 51.8)]
    for h in (h1, h1b): house(B, M(h), COMM, SIG-.02)
    a, b, c = O(h1); ports(B, a, b, COMM+2.3, (.35, .65), .17); ports(B, b, c, COMM+2.3, (.15, .4, .65, .9), .17); doors(B, a, b, COMM+.18, (.12,)); ports(B, *O(h1b[:2]), COMM+2.3, (.3, .7), .17); doors(B, *O(h1b[:2]), COMM+.18, (.5,))
    B.port(0, COMM+2.3, Z(45.5), 'z+', .17); hosereel(B, 0, COMM, Z(45.5)+.5, 0, .36, .6)
    # her signal bridge: its Bofors tubs, their gussets down to the platform below
    tubs = [(sg*17.75*FT, Z(53.4), 10*FT) for sg in (1, -1)]; deck_plate(B, M(SIG_), SIG, .1)
    shields(B, M(SIG_), SIG-.1, SIG+1.12, holes=tubs+[(sg*11*FT, Z(52.4)-.2, 0.01) for sg in (1, -1)])
    for sg in (1, -1):
        x, z, r = sg*17.75*FT, Z(53.4), 10*FT; g = D(62); a0 = (-pi/2+g/2) if sg > 0 else (pi/2+g/2); tub(B, x, SIG+.005, z, r, 1.12, a0, a0+2*pi-g, 36, .16)
        B.lathe([(1.7, -.1), (1.05, -.62), (.95, -.7), (.95, -.72), (0, -.72)], x, SIG, z, 'y', 28, 'grey')
        for k in range(10): t = 2*pi*k/10; B.push(T(x, SIG-.14, z) @ RY(t)); B.side([(1.0, 0), (r-.06, 0), (r-.06, -.1), (1.0, -.52)], .05, 0, mat='grey'); B.pop()
        for f, X in ((55.2, 19.4), (51.8, 24.2)): pillar(B, sg*X*FT, COMM, SIG-.16, Z(f), .1)
        for f in (47.4,): bracket(B, (sg*7.8*FT, Z(f)), (sg*12.9*FT, Z(f)), SIG-.1, .7)
        for k in range(8): t = a0+(k+.5)*(2*pi-g)/8; B.locker(x+(r-.22)*math.sin(t), SIG+.55, z-(r-.22)*math.cos(t), .7, .62, .2, pi-t if False else math.atan2(-math.sin(t), math.cos(t)), 'grey')
        B.lathe([(.52, 0), (.52, .03), (0, .03)], sg*5.0*FT, SIG, Z(44.9), 'y', 26, 'grey'); pelorus(B, sg*10.8*FT, SIG, Z(46.9)); mk51(B, sg*11.0*FT, SIG, Z(48.8), sg*1.2); ready_box(B, sg*2.0*FT, SIG, Z(44.6), .7, .6, .4, pi/2) if sg > 0 else None
        flagbag(B, sg*8.6*FT, SIG, Z(57.0), 2.3)
        B.stairs((sg*11.0*FT, SIG, Z(50.0)), (sg*11.0*FT, NAV, Z(52.2)), .68)
    h2 = [(8.9, 54.3), (8.9, 48.7), (5.3, 46.8), (2.3, 45.6)]; house(B, M(h2), SIG, NAV-.02); q = O(h2)
    ports(B, q[0], q[1], SIG+1.7, (.28, .62, .9), .17); doors(B, q[0], q[1], SIG+.16, (.1, .75)); ports(B, q[1], q[2], SIG+1.7, (.3, .75), .17); ports(B, q[2], q[3], SIG+1.7, (.5,), .17); B.port(0, SIG+1.7, Z(45.6), 'z+', .17)
    # her navigating bridge, the pilothouse's front through it
    deck_plate(B, M(NAV_), NAV, .1); h3 = [(9.4, 54.5), (9.4, 47.5), (4.5, 45.9)]; q = O(h3); o = M(h3); house(B, o, NAV, BAT-.02)
    n1 = M(NAV_[:-1]); k = len(n1)//2; port = O(NAV_[:-1]); sh = [(-x, z) for x, z in port[::-1]]+port      # starboard forward end round her stern side to port
    shields(B, sh, NAV-.1, NAV+1.2, holes=[], closed=False)
    ports(B, q[1], q[2], NAV+1.62, (.12, .37, .62, .87), .2); [B.port(X*FT, NAV+1.62, Z(45.9), 'z+', .2) for X in (-3.2, -1.1, 1.1, 3.2)]; ports(B, q[0], q[1], NAV+1.62, (.45, .62, .8), .17); doors(B, q[0], q[1], NAV+.16, (.2, .93), .7, 1.7)
    B.tube([(x*1.02, NAV+1.98, z+.05) for x, z in (lambda e: e)([(q[1][0], q[1][1]), (q[2][0], q[2][1]), (-q[2][0], q[2][1]), (-q[1][0], q[1][1])])], .03, 5, 'grey')
    for i in range(12): t = i/11; a_, b_ = q[1], q[2]; X, Q2 = lerp(-a_[0], a_[0], t), 0; Q2 = b_[1] if abs(X) < b_[0] else lerp(b_[1], a_[1], (abs(X)-b_[0])/(a_[0]-b_[0])); B.rod((X, NAV+1.98, Q2+.05), (X, NAV+1.98, Q2-.02), .015, 4, 'grey')
    B.lathe([(.2, 0), (.2, .05), (.15, .1), (.14, .95), (.24, 1.05), (.26, 1.2), (.16, 1.38), (0, 1.42)], 0, NAV, Z(56.5), 'y', 20, 'grey'); [B.lathe([(0, -.13), (.1, -.09), (.13, 0), (.1, .09), (0, .13)], q_*.36, NAV+1.12, Z(56.5), 'y', 12, 'dark') for q_ in (-1, 1)]
    for sg in (1, -1):
        pelorus(B, sg*12.9*FT, NAV, Z(48.1)); s = sg*(14.2*FT+.1); [B.box(.2, .3, .5, s, NAV+hh, Z(48.1), .02, 'dark') for hh in (.35, .85)]; [B.lathe([(.08, 0), (.08, .16), (0, .2)], s+sg*.02, NAV+hh-.08, Z(48.1)+.2, 'y', 12, 'glass') for hh in (.35, .85)]
        for f in (56.0, 53.8, 51.6): bracket(B, (sg*8.9*FT, Z(min(54.2, f))), (sg*(9.4 if f > 55 else 12.1)*FT, Z(f)), NAV-.1, .7)
        bracket(B, (sg*8.6*FT, Z(48.5)), (sg*14.0*FT, Z(48.1)), NAV-.1, .8); pillar(B, sg*8.6*FT, SIG, NAV-.1, Z(56.1), .07)
        lookout(B, sg*10.9*FT, NAV, Z(53.6), sg*1.9)
    # over it her battle lookout, open, with the wind deflector round its front
    BM = M(BAT_); deck_plate(B, BM, BAT, .1); fr = O(BAT_)[2:]; fr = fr+[(-x, z) for x, z in fr[::-1]]; shield(B, fr, BAT-.1, BAT+1.22)
    hood = [(x*1.045+(.0), z+(.17 if z > Z(47) else .05)) for x, z in fr]
    for i, (a, b) in enumerate(zip(hood, hood[1:])): L_ = math.dist(a, b); u = ((b[0]-a[0])/L_, (b[1]-a[1])/L_); B.beam((a[0], BAT+1.3, a[1]), (b[0], BAT+1.3, b[1]), .025, .5, 'grey') if False else B.wall([a, b], BAT+1.0, BAT+1.52, .02)
    for e in (0, -1): a, b = fr[e], hood[e]; B.add([(a[0]*.98, BAT+1.0, a[1]-.0), (b[0], BAT+1.0, b[1]), (b[0], BAT+1.52, b[1]), (a[0]*.98, BAT+1.52, a[1])], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    for a, b, c_, d in zip(fr, fr[1:], hood, hood[1:]):
        n = max(2, round(math.dist(a, b)/.75))
        for i in range(n+1): B.beam((lerp(a[0], b[0], i/n), BAT+1.2, lerp(a[1], b[1], i/n)), (lerp(c_[0], d[0], i/n), BAT+1.12, lerp(c_[1], d[1], i/n)), .02, .1, 'grey')
    rails(B, [(x*.985, z) for x, z in BM], BAT, holes=[(0, Z(43.4), 26*FT)], every=1.5)
    for sg in (1, -1):
        a = O(BAT_)[2]; shield(B, [(9.0*FT, a[1]-.02), (a[0]+.03, a[1]-.02)] if sg > 0 else [(-a[0]-.03, a[1]-.02), (-9.0*FT, a[1]-.02)], BAT-.1, BAT+1.22); lookout(B, sg*11.6*FT, BAT, Z(48.2), sg*1.3); pelorus(B, sg*8.8*FT, BAT, Z(45.7)); bracket(B, (sg*9.3*FT, Z(48.4)), (sg*13.9*FT, Z(48.4)), BAT-.1, .85)
        bracket(B, (sg*7.5*FT, Z(47.0)), (sg*12.2*FT, Z(45.8)), BAT-.1, .8); bracket(B, (sg*3.9*FT, Z(45.9)), (sg*5.4*FT, Z(44.1)), BAT-.1, .8); B.stairs((sg*8.3*FT-sg*.0, NAV, Z(56.2)) if False else (sg*11.0*FT, NAV, Z(49.7)), (sg*8.0*FT, BAT, Z(52.4)), .62) if sg < 0 else B.rungs(sg*9.4*FT, NAV+.3, BAT+.1, Z(53.2), 'x+', .42, .34, .1)
    # a row of telephones and a chart shelf inside her windscreen
    for X in (-2.1, -.7, .7, 2.1): B.box(.42, .4, .2, X, BAT+.8, Z(44.0)-.2, .02, 'grey')
    h4 = [(6.5, 52.8), (6.5, 48.8), (2.4, 47.4)]; q = O(h4); house(B, M(h4), BAT, FC-.02); ports(B, q[0], q[1], BAT+1.5, (.55, .85), .16); ports(B, q[1], q[2], BAT+1.5, (.35, .75), .16); doors(B, q[0], q[1], BAT+.16, (.2,)); B.port(0, BAT+1.5, Z(47.4), 'z+', .16)


def tower(out):
    B = P('Fire_Control'); out.append(B); fm = M(FC_); deck_plate(B, fm, FC, .1); shields(B, fm, FC-.1, FC+1.15, holes=[(0, Z(54.7), 1.0)])
    for sg in (1, -1):
        for f, x in ((52.6, 11.9), (50.7, 12.0), (48.8, 11.8)): bracket(B, (sg*6.4*FT, Z(f)), (sg*x*FT, Z(f)), FC-.1, .85)
        # the Bofors' directors in their tubs at its after corners, the sky lookouts
        x, z = sg*11.4*FT, Z(53.3); tub(B, x, FC+.95, z, .95, 1.05, n=20, floor=.08); B.lathe([(.4, 0), (.4, .88), (0, .88)], x, FC, z, 'y', 18, 'grey'); mk51(B, x, FC+.95, z, sg*pi/2); lookout(B, sg*9.9*FT, FC, Z(50.4), sg*pi/2); pelorus(B, sg*9.4*FT, FC, Z(48.8))
        B.rungs(sg*7.8*FT, FC+.2, FCT+.05, Z(51.0), 'x+' if sg > 0 else 'x-', .4, .33, .1)
    h = [(7.8, 51.9), (7.8, 48.7), (3.0, 47.85)]; q = O(h); house(B, M(h), FC, FCT, top='grey', lip=.03); ports(B, q[0], q[1], FC+.95, (.45, .85), .14); doors(B, q[0], q[1], FC+.08, (.14,), .55, 1.18)
    # her main battery director, the anti-aircraft one behind it on its tube
    dir8(B, 0, FCT, Z(49.2)); T0, T1, z = FCT, y(103), Z(51.75)
    B.lathe([(.95, 0), (.95, .05), (.66, .12), (.62, .25), (.62, T1-T0-.2), (.8, T1-T0-.05), (.8, T1-T0), (0, T1-T0)], 0, T0, z, 'y', 32, 'grey'); [B.tube([(.64*math.cos(t), v, z+.64*math.sin(t)) for t in [2*pi*k/28 for k in range(28)]], .02, 4, 'grey', closed=True) for v in (T0+1.2, T0+2.4)]
    B.rungs(0, T0+.2, T1-.35, z-.62, 'z-', .4, .33, .1); mk28(B, 0, T1, z)
    # the target designators' box abaft it, on legs
    q = [(4.6*FT, Z(54.5)), (4.6*FT, Z(52.75))]; v = y(94.2); o = mirror(q); deck_plate(B, o, v, .08); shield(B, o, v-.05, v+1.5, closed=True, every=1.2); [pillar(B, sx*4.2*FT, FC, v-.05, Z(f), .06) for sx in (-1, 1) for f in (54.2, 53.0)]
    for sg in (1, -1): B.lathe([(.16, 0), (.16, .04), (.08, .08), (.07, 1.1), (.16, 1.15), (.16, 1.35), (0, 1.37)], sg*.9, v, Z(53.4), 'y', 14, 'grey'); B.box(.46, .26, .34, sg*.9, v+1.5, Z(53.4), .03, 'dark'); [B.cyl(.05, .3, sg*.9+q_*.1, v+1.52, Z(53.4)+.2, 'z', 10, .008, 'dark') for q_ in (-1, 1)]


# ---- her masts -----------------------------------------------------------------------------------------------------------------------
def pole(p, a, b, r, n=18):
    """A mast from a to b: r is a table over its height."""
    A, B = Vector(a), Vector(b); at = lambda v: A+(B-A)*((v-A.y)/(B.y-A.y)); k = max(2, round((B.y-A.y)/2.5))
    p.loft([[tuple(at(v)+Vector((r(v)*math.cos(2*pi*j/n), 0, r(v)*math.sin(2*pi*j/n)))) for j in range(n)] for v in [lerp(A.y, B.y, i/k) for i in range(k+1)]], 'grey'); return at


def yard_on(p, v, z, hy, r=.075, drops=(.3, .46, .62, .78)):
    p.tube([(-hy, v+.05, z), (-hy*.5, v+.02, z), (0, v, z), (hy*.5, v+.02, z), (hy, v+.05, z)], r, 9, 'grey')
    for q in (-1, 1):
        p.tube([(q*.2, v-.08, z), (q*.4, v-.55, z-.05), (q*hy*.6, v-.48, z-.05), (q*hy*.96, v+.02, z)], .012, 4, 'rail'); [p.rod((q*hy*t, v+.03, z), (q*hy*t, v-.5+.4*max(0, t-.6)*2, z-.05), .009, 3, 'rail') for t in (.25, .45, .65, .85)]
        p.lathe([(.08, 0), (.08, .05), (.06, .06), (.06, .24), (.08, .25), (.08, .29), (0, .33)], q*hy*.96, v+.1, z, 'y', 12, 'glass'); p.lathe([(.09, -.03), (.09, .05), (0, .05)], q*hy*.96, v+.1, z, 'y', 12, 'grey')
        for t in drops: p.box(.06, .14, .06, q*hy*t, v-.12, z, .01, 'dark')


def sg_pole(p, x, v, z, h=6.6):
    """The surface search set on its pole, stayed to the platform's corners, the truck light's cage under it."""
    pole(p, (x, v, z), (x, v+h, z), table([(v, .13), (v+h, .1)]), 12); [p.rod((x+a*.02, v+h-1.2, z+b*.02), (x+a*.75, v+.05, z+b*.75), .014, 4, 'rail') for a in (-1, 1) for b in (-1, 1)]
    for k in range(int((h-1.6)/.36)): p.tube([(x-.16, v+.3+.36*k, z-.06), (x-.16, v+.3+.36*k, z-.2), (x+.16, v+.3+.36*k, z-.2), (x+.16, v+.3+.36*k, z-.06)], .012, 4, 'rail')
    w = v+h-1.1; o0 = [(x+.42*math.cos(t), z+.42*math.sin(t)) for t in [2*pi*k/8 for k in range(8)]]; p.prism(o0, w-.04, w, 'dark')
    for vv, s in ((w+.02, 1), (w+.45, 1.12), (w+.88, 1.22)): p.tube([(x+(a-x)*s, vv, z+(b-z)*s) for a, b in o0], .016, 5, 'grey', closed=True)
    for a, b in o0: p.rod((a, w, b), (x+(a-x)*1.22, w+.88, z+(b-z)*1.22), .014, 4, 'grey')
    for q in (-1, 1): p.lathe([(.07, 0), (.07, .16), (0, .2)], x+q*.32, w+.03, z, 'y', 10, 'glass')
    radar_sg(p, x, v+h, z, .3)


def foremast(out):
    M_ = P('Foremast'); out.append(M_); f = lambda h: 53.4+(h-62)*(1.16/12)/4; h1 = 118.0; a, b = (0, SIG, Z(f(62.2))), (0, y(h1), Z(f(h1))); r = table([(SIG, .3), (y(100), .27), (y(h1), .2)]); at = pole(M_, a, b, r)
    c = at(y(h1)); Y = y(h1)
    # its top: a long platform fore and aft, narrowed forward, framed beneath
    o = mirror([(.55, c.z-2.25), (1.05, c.z-1.4), (1.25, c.z-.2), (1.05, c.z+.9), (.7, c.z+1.85)]); deck_plate(M_, o, Y+.06, .07, 'dark')
    for q in (-1, 1):
        M_.beam((q*.5, Y-.06, c.z-2.2), (q*.6, Y-.06, c.z+1.8), .06, .14, 'grey'); M_.rod((0, Y-1.5, at(Y-1.5).z), (q*.5, Y-.1, c.z-1.9), .045, 6, 'grey'); M_.rod((0, Y-1.5, at(Y-1.5).z), (q*.6, Y-.1, c.z+1.5), .045, 6, 'grey')
        M_.rod((0, Y-2.3, at(Y-2.3).z), (q*3.6, Y+.0, c.z-.3), .05, 7, 'grey')
    lines_on(M_, [(x, z) for x, z in o[:3]], Y+.06, h=.9, wires=2, every=1.2); lines_on(M_, [(x, z) for x, z in o[-3:]], Y+.06, h=.9, wires=2, every=1.2)
    yard_on(M_, Y+.02, c.z-.3, 5.9)
    radar_sk(M_, 0, Y+.06, c.z+1.05); sg_pole(M_, 0, Y+.06, c.z-1.65)
    for q, k in ((1, .55), (1, .85), (-1, .55), (-1, .85)): M_.lathe([(.05, 0), (.05, .5), (.09, .52), (.09, .7), (0, .74)], q*5.9*k, Y+.08, c.z-.3, 'y', 10, 'dark')
    v = SIG+.4
    while v < Y-.4: q = at(v); R = r(v); M_.tube([(-.18, v, q.z-R*.6), (-.18, v, q.z-R-.13), (.18, v, q.z-R-.13), (.18, v, q.z-R*.6)], .013, 4, 'rail') if v > FC+1.3 or v < NAV-.2 else None; v += .36
    for h in (96, 104, 112): q = at(y(h)); M_.lathe([(r(y(h))+.03, -.1), (r(y(h))+.035, .1), (0, .1)], *q, 'y', 18, 'grey')
    for s in (1, -1): q = at(y(114.6)); M_.beam((0, q.y, q.z), (s*.55, q.y, q.z+.1), .05, .06, 'grey'); M_.box(.12, .7, .14, s*.58, q.y, q.z+.1, .02, 'dark')
    q = at(y(107)); M_.beam((0, q.y, q.z), (0, q.y+.1, q.z+.62), .06, .08, 'grey') if False else None


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); f = lambda h: 103.4+(h-59.7)*(1.16/12)/4; h1 = 116.8; Y = y(h1); r = table([(HANG, .34), (y(95), .29), (Y, .2)]); at = pole(M_, (0, HANG, Z(f(55.25))), (0, Y, Z(f(h1))), r); c = at(Y)
    M_.lathe([(.55, 0), (.55, .06), (.4, .1), (.4, .2), (0, .2)], 0, HANG, Z(f(55.25)), 'y', 22, 'grey')
    q = at(y(80.7))
    for s in (1, -1): M_.tube([(s*.12, q.y, q.z), (s*2.0, HANG, Z(107.4))], .17, 12, 'grey') if False else M_.tube([(s*.1, q.y, q.z-.1), (s*2.9, HANG, Z(106.0))], .16, 12, 'grey'); M_.lathe([(.32, 0), (.32, .05), (.2, .12), (0, .12)], s*2.9, HANG, Z(106.0), 'y', 16, 'grey')
    M_.lathe([(r(q.y)+.06, -.3), (r(q.y)+.07, .3), (0, .3)], *q, 'y', 18, 'grey')
    # its top, longer forward, on a braced bracket; the surface search pole at its fore end, a jammer's dish abaft
    o = mirror([(.6, c.z-1.6), (1.05, c.z-.6), (1.05, c.z+.8), (.6, c.z+2.3)]); deck_plate(M_, o, Y+.06, .07, 'dark')
    for s in (-1, 1):
        M_.beam((s*.5, Y-.06, c.z-1.5), (s*.5, Y-.06, c.z+2.2), .06, .14, 'grey'); M_.rod((0, Y-2.2, at(Y-2.2).z), (s*.5, Y-.1, c.z+2.0), .05, 7, 'grey'); M_.rod((0, Y-1.4, at(Y-1.4).z), (s*.5, Y-.1, c.z-1.3), .045, 6, 'grey'); M_.rod((0, Y-2.2, at(Y-2.2).z), (s*3.0, Y, c.z+.1), .05, 7, 'grey')
    rails(M_, o, Y+.06, holes=[(0, c.z+2.6, .7)], h=.9, wires=2, every=1.2); yard_on(M_, Y+.02, c.z+.1, 4.7); sg_pole(M_, 0, Y+.06, c.z+1.7, 6.2)
    zz = c.z-.95; M_.lathe([(.36, 0), (.36, .1), (.22, .16), (.2, .75), (.3, .8), (.3, 1.0), (0, 1.02)], 0, Y+.06, zz, 'y', 18, 'grey')
    with M_.at(T(0, Y+1.55, zz) @ RY(pi)):
        for s in (-1, 1): M_.beam((s*.34, -.5, 0), (s*.34, .1, 0), .06, .1, 'grey')
        M_.box(.7, .3, .5, 0, 0, -.1, .04, 'grey')
        for k in range(6): rr = .3+.13*k; dz = .1+.42*(rr/1.0)**2; M_.ring(rr, .014, 0, 0, dz, 'z', 24, 4, 'grey')
        for k in range(16): t = 2*pi*k/16; M_.tube([(u*math.cos(t), u*math.sin(t), .1+.42*u*u) for u in (.14, .4, .7, .95)], .014, 4, 'grey')
        M_.rod((0, 0, 0), (0, 0, .95), .03, 6, 'dark'); M_.cyl(.09, .1, 0, 0, .95, 'z', 12, .01, 'dark')
    # the compass transmitter's trestle before it, rungs, fighting lights
    Q = y(104.2); q = at(Q); b = mirror([(.5, q.z+.2), (.5, q.z+1.75)]); M_.prism(b, Q-.05, Q, 'dark'); M_.box(.4, .5, .4, 0, Q+.25, q.z+1.4, .04, 'grey')
    for s in (-1, 1): [M_.rod((s*.5, Q-.02, q.z+.25+.5*k), (s*.5, Q-.75+.2*(k == 3), q.z+.25+.5*(k if k < 3 else 2)), .02, 4, 'grey') for k in range(4)]; M_.tube([(s*.1, Q-.8, q.z+.1), (s*.5, Q-.75, q.z+.25), (s*.5, Q-.75, q.z+1.25), (s*.5, Q-.05, q.z+1.75)], .025, 5, 'grey'); lines_on(M_, [(s*.48, q.z+.3), (s*.48, q.z+1.7)], Q, h=.85, wires=2, every=1.4)
    v = HANG+.5
    while v < Y-.4: q = at(v); R = r(v); M_.tube([(-.18, v, q.z+R*.6), (-.18, v, q.z+R+.13), (.18, v, q.z+R+.13), (.18, v, q.z+R*.6)], .013, 4, 'rail'); v += .36
    for h in (90, 100, 110): q = at(y(h)); M_.lathe([(r(y(h))+.03, -.1), (r(y(h))+.035, .1), (0, .1)], *q, 'y', 18, 'grey')


# ---- amidships: her funnels and what stands round them ------------------------------------------------------------------------
S1, S2 = Z(60.2), Z(74.25); RK = 1.1*1.2192/(42.5*FT)          # her funnels' middles at their feet, their rake
UPPER = [(15.6, 82.0), (15.6, 77.5), (26.6, 77.35)]


def amidships(out):
    A = P('Deckhouse_Midships'); out.append(A); ud = lambda x, z: UD(0, Z(70))-.02
    # the bulkhead under her upper deck's after end, the galley house below, the deck carried out over it
    zb = Z(76.2); W = L.edge(zb, False)-.02; bh = [(-W, zb), (W, zb)]
    A.prism([(ME(zb)-.05, zb+.06), (ME(zb)-.05, zb), (-ME(zb)+.05, zb), (-ME(zb)+.05, zb+.06)], lambda x, z: MD(x, z)-.05, lambda x, z: L.deck(x, z, False)-.03, 'grey', top=False, bottom=False)
    A.prism(M([(15.6, 82.0), (20.0, 81.4), (20.0, 76.2)]), lambda x, z: MD(x, z)-.05, lambda x, z: UD(x, Z(76))-.14, 'grey', top=False, bottom=False)
    dk = [(15.6, 82.3), (20.4, 82.3), (20.4, 77.6), (27.3, 77.6), (27.3, 76.15)]; deck_plate(A, M(dk), lambda x, z: UD(x, Z(76))+.0, .14, 'wood')
    s = 'x+'
    for sg in (1, -1):
        s = 'x+' if sg > 0 else 'x-'; X = sg*20.0*FT; [A.door(X, MD(6, Z(f))+.28, Z(f), s, .72, 1.65) for f in (80.4,)]; [A.port(X+sg*.005, MD(6, Z(f))+1.75, Z(f), s, .17) for f in (79.2, 78.2, 77.3)]
        A.stairs((sg*18.0*FT, MD(5.5, Z(85.4)), Z(84.4)), (sg*18.0*FT, UD(5.5, Z(76)), Z(82.3)), .75); A.door(sg*3.2, MD(3.2, Z(82))+.28, Z(82.0), 'z-', .72, 1.65); A.port(sg*1.6, MD(1.6, Z(82))+1.75, Z(82.0)-.005, 'z-', .17)
        for f, w in ((77.55, 26.6), (77.55, 23.5)): pillar(A, sg*w*FT, MD(w*FT, Z(f)), UD(9, Z(76))-.14, Z(f)+.0, .09)
        lines_on(A, [(sg*20.2*FT, Z(77.7)), (sg*20.2*FT, Z(82.15)), (sg*(18*FT+.5), Z(82.15))], lambda x, z: UD(x, Z(76)), every=1.7); lines_on(A, [(sg*(18*FT-.5), Z(82.15)), (0, Z(82.15))], lambda x, z: UD(x, Z(76)), every=1.7)
    u0 = lambda x, z: UD(x, max(z, Z(76)))-.05
    # generator room and workshop on it abaft the after funnel; the fire rooms' air house between the two
    for h, t in (([(9.3, 80.3), (9.3, 79.1), (7.3, 79.1), (7.3, 77.2)], y(51.2)), ([(4.2, 82.05), (4.2, 80.3)], y(50.0))): A.prism(M(h), u0, t, 'grey', top=False, bottom=False); deck_plate(A, M([(w+.3, f) for w, f in h]), t+.05, .08)
    air = [(9.4, 68.85), (9.4, 65.15)]; A.prism(M(air), u0, y(51.4), 'grey', top=False, bottom=False); hv = [(11.4, 69.6), (11.4, 64.4)]; o0, o1, o2 = (M(hv), M([(9.6, 68.9), (9.6, 65.1)]), None)
    A.loft([[(x, y(50.3), z) for x, z in M([(9.4, 68.86), (9.4, 65.14)])], [(x, y(50.15), z) for x, z in o0], [(x, y(50.45), z) for x, z in o0], [(x, y(51.5), z) for x, z in o1]], 'grey')
    for sg in (1, -1):
        s = 'x+' if sg > 0 else 'x-'; X = sg*9.4*FT
        for f in (67.9, 66.1): louvre(A, X, u0(2.8, Z(f))+1.35, Z(f), s, 1.5, 1.3, 10, .1)
        A.door(sg*1.7, u0(1.7, 0)+.24, Z(68.85), 'z-', .68, 1.6); A.door(sg*1.7, u0(1.7, 0)+.24, Z(65.15), 'z+', .68, 1.6)
        louvre(A, sg*9.3*FT, u0(2.8, 0)+1.3, Z(79.7), s, 1.1, 1.1, 9, .1); A.door(sg*7.3*FT, u0(2.2, 0)+.22, Z(78.2), s, .68, 1.6)
        # her five-inch's ready boxes, hoists, the lockers between the guns
        for f, w, a in ((71.4, 12.4, 0), (63.9, 13.6, sg*.5), (70.6, 6.2, 0), (56.9, 12.2, sg*.4), (78.6, 13.4, 0)): z = Z(f); ready_box(A, sg*w*FT, u0(w*FT, z)+.05, z, 1.5, 1.0, .65, a)
        for f, w in ((71.0, 17.4), (62.8, 17.2), (57.5, 17.9)): z = Z(f); A.lathe([(.34, 0), (.34, .06), (.26, .1), (.26, .62), (.32, .66), (.32, .76), (0, .78)], sg*w*FT, u0(w*FT, z)+.04, z, 'y', 20, 'grey')
        for f, w in ((74.7, 23.5), (67.2, 20.8), (59.4, 23.2)): z = Z(f); A.lathe([(1.12, -.06), (1.12, .03), (0, .03)], sg*w*FT, UD(w*FT, z), z, 'y', 36, 'grey')
        mushroom(A, sg*12.0*FT, u0(3.6, 0)+.04, Z(80.9), .26, .85); hosereel(A, sg*8.6*FT, u0(2.6, 0)+.04, Z(70.0), pi/2, .38, .6)
        # life nets in their long basket at the deck edge between the bulges
        netbasket(A, sg*(UE(Z(70.6))-.55), UD(8, Z(70.6))+.02, Z(70.5), 1.9, .62, .66)
    A.lathe([(.98, 0), (.98, .03), (0, .03)], 0, 0, 0, 'y', 8, 'grey') if False else None
    # ---- the funnels: the casings at their feet, their pipes up their fore and after sides, the caps
    K = P('Stacks'); out.append(K); y0, y1 = y(47.0), y(89.5); hl, hw = 2.8, 1.8
    for n_, z in ((0, S1), (1, S2)):
        oval_skirt(K, z, hl*1.0, hw*1.0, 3.55, 2.62, u0, y(45.6), y0+.12); zc = stack(K, z, hl, hw, y0, y1, RK, .5, 1.0)
        for yy in (y(60), y(74)): K.tube([(x*1.004, yy, zc(yy)+(q-0)*1.004) for x, q in oval(hw, hl, 40, .35)], .03, 5, 'grey', closed=True)
        # steam pipes: a fat one abaft each, slimmer ones before
        pipes = ((0, -1, .27, .42), (.52, 1, .12, .1), (-.52, 1, .12, .1)) if n_ else ((0, -1, .2, .1), (.5, -1, .1, .05), (-.5, -1, .1, .05), (0, 1, .13, .3))
        for x, e, r, up in pipes:
            off = hl*math.sqrt(1-(x/hw)**2)*(.99 if x else 1)+r+.06; q = [(x, v, zc(v)+e*off) for v in (y(44.0), y1-1.3, y1+up)]; K.tube(q, r, 13, 'grey'); K.ring(r+.015, .025, *q[-1], 'y', 16, 5, 'grey'); K.lathe([(r*.8, 0), (0, .001)], q[-1][0], q[-1][1]+.002, q[-1][2], 'y', 13, 'black')
            for t in (.2, .45, .7, .9): v = lerp(y0, y1, t); K.cube(r*1.3, .06, .34, x, v, zc(v)+e*(off-r-.05), 'grey')
        if n_: v = y1+.35; K.lathe([(.3, 0), (.4, .16), (.4, .5), (.3, .6), (0, .62)], 0, v, zc(v)-hl-.33, 'y', 16, 'dark')
        # the walk round her under the cap: a grating on brackets with its rail
        v = y1-1.75; O_ = [(x*1.30, z_) for x, z_ in [(a*1.0, zc(v)+b*1.17) for a, b in oval(hw, hl, 40, .35)]]; I_ = [(a*1.01, zc(v)+b*1.01) for a, b in oval(hw, hl, 40, .35)]
        K.add([(x, v, z_) for x, z_ in O_+I_]+[(x, v-.04, z_) for x, z_ in O_+I_], [f for i in range(40) for f in ((i, 40+i, 40+(i+1) % 40, (i+1) % 40), (80+i, 80+(i+1) % 40, 120+(i+1) % 40, 120+i), (i, (i+1) % 40, 80+(i+1) % 40, 80+i))], 'dark')
        for vv in (.45, .85): K.tube([(x*.985, v+vv, z_) for x, z_ in O_], .015, 4, 'rail', closed=True)
        for i in range(0, 40, 4): (a, b), (c, d) = O_[i], I_[i]; K.rod((a*.985, v, b), (a*.985, v+.87, b), .018, 4, 'rail'); K.rod((a*.97, v-.03, b), (c, v-.5, d), .025, 4, 'grey')
        # stays from under the cap to the deck
        for sx in (-1, 1):
            for e, w in ((1, 1), (-1, 1)): K.rod((sx*hw*.72, y1-2.0, zc(y1-2)+e*hl*.62), (sx*4.6, UD(4.6, z)+.02, z+e*5.6), .014, 4, 'rail'); K.lathe([(.05, -.2), (.05, .2)], *(Vector((sx*hw*.72, y1-2.0, zc(y1-2)+e*hl*.62)).lerp(Vector((sx*4.6, UD(4.6, z)+.02, z+e*5.6)), .9)), 'y', 6, 'dark')
    # whistle and siren on the fore funnel; the direction finder's bracket on its after side
    v = y(80); z = S1-RK*(v-y0)+hl; K.box(1.3, .07, .62, 0, v, z+.36, .015, 'grey'); [K.lathe([(.06, 0), (.06, .16), (.11, .2), (.11, .66), (.07, .7), (0, .72)], q*.4, v+.04, z+.42, 'y', 12, 'brass') for q in (-1, 1)]; [K.beam((q*.5, v-.7, z), (q*.55, v-.05, z+.6), .05, .06, 'grey') for q in (-1, 1)]
    v = y(79.0); z = S1-RK*(v-y0)-hl; K.box(1.5, .07, 2.3, 0, v, z-1.55, .015, 'grey'); [K.beam((q*.55, v-1.5, z+.1), (q*.6, v-.05, z-2.2), .07, .09, 'grey') for q in (-1, 1)]; rails(K, [(.7, z-2.65), (.7, z-.45), (-.7, z-.45), (-.7, z-2.65)], v+.03, holes=[(0, z-.4, .6)], wires=2, every=1.1)
    zz = z-2.0; K.lathe([(.2, 0), (.2, .05), (.1, .1), (.1, .45), (0, .45)], 0, v+.03, zz, 'y', 14, 'grey')
    for r_ in (0, pi/2): K.push(T(0, v+1.25, zz) @ RY(r_)); K.tube([(.36*math.copysign(abs(math.cos(t))**.6, math.cos(t)), .78*math.copysign(abs(math.sin(t))**.75, math.sin(t)), 0) for t in [2*pi*k/28 for k in range(28)]], .04, 7, 'grey', closed=True); K.pop()
    whip9(K, .0, v+.2, z-1.0, 7.4)


# ---- the light guns' platforms round her funnels, her searchlights' -------------------------------------------------------------------
def platforms(out):
    A = P('Gun_Platforms'); out.append(A); u0 = UD(0, Z(70)); s0 = lambda v: v
    # round her after funnel
    o = [(8.9, 76.95), (13.3, 76.05), (13.3, 71.5), (8.9, 70.8)]; q = M(o); deck_plate(A, q, LOW, .1); shields(A, q, LOW-.1, LOW+1.05)
    for sg in (1, -1):
        for f in (75.7, 72.1): A.lathe([(.5, 0), (.5, .03), (0, .03)], sg*10.6*FT, LOW, Z(f), 'y', 24, 'grey')
        mk51(A, sg*10.4*FT, LOW, Z(73.9), sg*pi/2); ready_box(A, sg*7.4*FT, LOW, Z(74.0), 1.7, .7, .42, sg*pi/2)
        for f in (76.0, 74.6, 73.0, 71.6): bracket(A, (sg*6.4*FT, Z(f)), (sg*13.1*FT, Z(f)), LOW-.1, .7)
        for f in (76.0, 71.6): pillar(A, sg*12.6*FT, u0, LOW-.1, Z(f), .08)
        A.rungs(sg*13.35*FT, u0+.3, LOW+1.0, Z(73.2), 'x+' if sg > 0 else 'x-', .42, .34, .1) if sg < 0 else None
    # between the two: a dumbbell of a platform with the clipping room on it
    lobe = lambda sx: None; r = 3.05; o = [(8.4*FT, Z(70.45))]
    for i in range(7): t = pi/2*i/6; o.append((16.9*FT-1.4+1.4*math.sin(t), Z(70.45)+1.4-1.4*math.cos(t)))
    for i in range(7): t = pi/2*i/6; o.append((16.9*FT-1.4+1.4*math.cos(t), Z(64.15)-1.4+1.4*math.sin(t)))
    o.append((8.4*FT, Z(64.15))); q = [(11.3*FT, Z(69.4))]; o = [(x, z) for x, z in o]; q = mirror(o); deck_plate(A, q, LOW, .1); shields(A, q, LOW-.1, LOW+1.05, holes=[(0, Z(70.45), 1.0), (0, Z(64.15), 1.0)])
    h = [(5.8, 68.75), (5.8, 66.05)]; house(A, M(h), LOW, y(61.2)); A.door(0, LOW+.12, Z(68.75), 'z-', .66, 1.6); [A.port(sg*5.8*FT, LOW+1.6, Z(f), 'x+' if sg > 0 else 'x-', .15) for sg in (1, -1) for f in (68.0, 66.8)]
    for sg in (1, -1):
        for f in (69.3, 65.3): A.lathe([(.5, 0), (.5, .03), (0, .03)], sg*12.5*FT, LOW, Z(f), 'y', 24, 'grey')
        mk51(A, sg*12.4*FT, LOW, Z(67.3), sg*pi/2); ready_box(A, sg*8.0*FT, LOW, Z(67.3), 1.6, .7, .42, sg*pi/2)
        for f in (69.6, 68.0, 66.4, 64.8): bracket(A, (sg*9.6*FT, Z(f)), (sg*16.5*FT, Z(f)), LOW-.1, .75)
        for f in (69.9, 64.7): pillar(A, sg*15.0*FT, u0, LOW-.1, Z(f), .08)
        # the net baskets hung on its ends
        netbasket(A, sg*4.7*FT, LOW-.05, Z(70.45)-.38, 1.6, .5, .56, pi/2) if False else None
    A.rungs(-13.0*FT, u0+.3, LOW+1.0, Z(70.45), 'z-', .42, .34, .1)
    # the searchlights' and upper Oerlikons' platform, four tubs on their lattice of legs
    v = HIGH; G = [(5.0, 66.0, 0, 1.28), (-5.0, 68.3, 0, 1.28), (5.0, 68.35, .61, 1.12), (-5.3, 65.9, .61, 1.12)]
    base = M([(5.6, 69.0), (5.6, 65.3)]); deck_plate(A, base, v-.02, .08)
    for w, f, up, r in G: hs = [(a*FT, Z(b), c+.02) for a, b, d, c in G if (a, b) != (w, f) and d >= up and (up == 0 or False)]; x, z = w*FT, Z(f); c = ring_of(x, z, r, n=24); A.prism(c, v-.12, v+up, 'grey', top=False); A.prism(c, v+up-.001, v+up+.001, 'deck', bottom=False); shields(A, c, v-.12, v+up+1.0, holes=hs, every=1.6)
    lg = y(61.2)
    for sx in (-1, 1):
        for f, b in ((69.1, 70.0), (65.2, 64.5)): A.tube([(sx*5.9*FT, v-.1, Z(f)), (sx*7.4*FT, LOW, Z(b))], .09, 9, 'grey')
        A.rod((sx*5.9*FT, v-.15, Z(69.1)), (sx*7.4*FT, LOW+.1, Z(64.5)), .035, 5, 'grey') if False else None
        A.tube([(sx*6.1*FT, v-.35, Z(69.1)), (sx*6.1*FT, v-.35, Z(65.2))], .05, 7, 'grey')
    for f in (69.1, 65.2): A.rod((-6.0*FT, v-.2, Z(f)), (6.9*FT, y(56), Z(69.7 if f > 67 else 64.8)), .035, 5, 'grey'); A.rod((6.0*FT, v-.2, Z(f)), (-6.9*FT, y(56), Z(69.7 if f > 67 else 64.8)), .035, 5, 'grey')
    A.rungs(1.0*FT, lg+.1, v+.1, Z(69.05), 'z-', .4, .3, .12)


# ---- her waist: catapult foundations, boats -----------------------------------------------------------------------------------------------
def waist(out):
    W = P('Waist'); out.append(W); z = Z(85.9); r = 5.75*FT; x = 23.4*FT; top = y(53.6)
    for sg in (1, -1):
        W.lathe([(r, MD(x, z)-.08), (r, top-.12), (r+.09, top-.09), (r+.09, top), (r-.1, top+.04), (0, top+.04)], sg*x, 0, z, 'y', 48, 'grey')
        for v in (MD(x, z)+.12, y(41.5), y(48)): W.tube([(sg*x+(r+.01)*math.cos(t), v, z+(r+.01)*math.sin(t)) for t in [2*pi*k/40 for k in range(40)]], .03, 5, 'grey', closed=True)
        a = -sg*pi/2*1.0; W.push(T(sg*x, MD(x, z)+.28, z) @ RY(a)); W.door(0, 0, r-.03, 'z+', .72, 1.62); W.pop()
        for t, h in ((.55, 40.5), (2.6, 40.5), (.2, 47.5), (3.0, 47.5)): W.port(sg*(x+math.sin(t+.01)*(r+.0)), y(h), z+math.cos(t+.01)*r, sg*(t+.01), .16)
        W.push(T(sg*x, 0, z) @ RY(sg*pi)); W.rungs(0, MD(x, z)+.3, top, r, 'z+', .42, .34, .11); W.pop()
        # the gallery round it, eight feet down
        g = y(49.2); c = [(sg*(x+(r+.72)*math.sin(t)), z+(r+.72)*math.cos(t)) for t in [lerp(D(195), D(345), i/12) for i in range(13)]]; ci = [(sg*(x+(r-.02)*math.sin(t)), z+(r-.02)*math.cos(t)) for t in [lerp(D(345), D(195), i/12) for i in range(13)]]
        W.prism(c+ci, g-.06, g, 'dark'); lines_on(W, [(a_, b_) for a_, b_ in c], g, every=1.2)
        for i in (1, 4, 8, 11): a_, b_ = c[i]; W.beam(((a_*.0+ci[12-i][0]), g-.6, ci[12-i][1]), (a_, g-.07, b_), .06, .08, 'grey')
    # to port, where she has lost her catapult, a cover over the turning ring and rails round it
    W.lathe([(r*.8, top+.03), (r*.8, top+.14), (r*.55, top+.24), (0, top+.3)], x, 0, z, 'y', 40, 'grey'); [W.rod((x+r*.75*math.sin(pi*k/3), top+.18, z+r*.75*math.cos(pi*k/3)), (x+.3*math.sin(pi*k/3), top+.31, z+.3*math.cos(pi*k/3)), .035, 5, 'grey') for k in range(6)]
    lines_on(W, [(x+(r-.1)*math.sin(t), z+(r-.1)*math.cos(t)) for t in [lerp(D(205), D(520), i/20) for i in range(21)]], top+.04, h=.9, wires=2, every=1.3)
    # to starboard the ring her catapult turns on
    W.lathe([(r*.92, top+.03), (r*.92, top+.2), (r*.84, top+.24), (r*.62, top+.24), (r*.62, top+.06), (0, top+.06)], -x, 0, z, 'y', 48, 'grey'); W.bolts(28, r*.73, -x, top+.24, z, r=.035)
    # ---- her boats: a thirty-foot pulling whaleboat to port, the twenty-six-foot motor one to starboard
    for sg, L_, B_, f in ((1, 9.1, 2.35, 80.95), (-1, 7.92, 2.24, 81.0)):
        z = Z(f); x = 24.1*FT; v = y(45.0); yaw = sg*D(3); W.whaleboat(sg*x, v, z, L_, B_, 1.08, yaw=yaw, cover=sg > 0, gripes=(-L_*.25, L_*.25)); at = lambda t: (sg*x+math.sin(yaw)*t, z+math.cos(yaw)*t)
        for t in (-L_*.25, L_*.25):
            a, b = at(t); e = v-.62; W.beam((sg*20.2*FT, e, b), (sg*(ME(b)-.2), e, b), .12, .18, 'grey'); pillar(W, sg*(ME(b)-.35), MD(8.4, b), e-.05, b, .08); W.beam((sg*20.0*FT, e-.9, b), (sg*22.5*FT, e-.1, b), .07, .08, 'grey')
            W.front([(a-.66, e+.08), (a+.66, e+.08), (a+.8, v+.42), (a+.64, v+.27), (a+.36, v+.1), (a, v+.03), (a-.36, v+.1), (a-.64, v+.27), (a-.8, v+.42)], .11, b, mat='grey')
        for t in ((-3.35, 3.45) if sg > 0 else (-3.2, 3.2)):
            a, b = at(t); X = ME(b)-.3; yd = MD(X, b); H_ = v+(3.35 if sg > 0 else 2.6); hd = abs(a)      # to starboard under her catapult's girder
            W.lathe([(.32, 0), (.32, .08), (.2, .18), (.18, .7), (0, .7)], sg*X, yd, b, 'y', 18, 'grey'); W.beam((sg*(X-.12), BW(b)-.1, b), (sg*(ME(b)), BW(b)-.1, b), .3, .12, 'grey')
            q = [(X, yd+.1)]+[(lerp(X, hd, 1-math.cos(k)), H_-1.9+1.9*math.sin(k)) for k in [pi/2*i/10 for i in range(11)]]; W.tube([(sg*p_, q_, b) for p_, q_ in q], .125, 14, 'grey')
            W.box(.16, .36, .16, sg*hd, H_-.33, b, .02, 'dark'); W.box(.16, .3, .16, sg*hd, v+1.6, b, .02, 'dark'); [W.rod((sg*hd+k, H_-.45, b), (sg*hd+k, v+1.7, b), .012, 4, 'dark') for k in (-.05, .05)]; W.rod((sg*hd, v+1.5, b), (sg*hd, v+1.05, b), .022, 5, 'dark')
        a, b = at(3.2)[1], at(-3.2)[1]; W.rod((sg*(ME(a)-.6), H_-.4, a), (sg*(ME(b)-.6), H_-.4, b), .014, 4, 'rail')
    # on the well deck: the airplane rails to her hangar, hatches, lockers
    for q in (-2.7, 2.7):
        for e in (-.42, .42): zz = [lerp(Z(83.6), Z(95.4), i/8) for i in range(9)]; W.tube([(q+e, MD(q, z)+.035, z) for z in zz], .04, 5, 'dark')
        for k in range(12): z = lerp(Z(83.8), Z(95.2), k/11); W.cube(1.1, .03, .12, q, MD(q, z)+.02, z, 'dark')
    hatch(W, 0, MD(0, Z(84.6)), Z(84.8), 1.2, 1.7); hatch(W, 0, MD(0, Z(91)), Z(91), 1.6, 2.2); [mushroom(W, sg*4.7, MD(4.7, Z(88.4)), Z(88.4), .28, .9) for sg in (1, -1)]; [W.locker(sg*7.6, MD(7.6, Z(92.6))+.42, Z(92.6), 2.0, .85, .6, sg*pi/2) for sg in (1, -1)]
    [bitt(W, sg*(ME(Z(91.0))-.6), MD(8, Z(91.0)), Z(91.6), 0, .17, .62, .85) for sg in (1, -1)]


# ---- her hangar and the houses on it -------------------------------------------------------------------------------------------------------------
HD = [(3.1, 115.2), (8.9, 112.9), (8.9, 111.3), (29.7, 102.2), (29.1, 95.84)]


def hangar(out):
    A = P('Hangar'); out.append(A); h = [(8.0, 112.4), (20.6, 105.8), (28.4, 102.0), (28.4, 95.9)]; q = O(h); md = lambda x, z: MD(x, z)-.05
    A.prism([(min(x, ME(z)-.04) if x > 0 else max(x, -ME(z)+.04), z) for x, z in M(h)], md, HANG-.02, 'grey', top=False, bottom=False); A.tube([(x*1.002, MD(x, z)+.04, z) for x, z in M(h)], .05, 5, 'grey', closed=True)
    deck_plate(A, M(HD), HANG, .14, 'deck')
    # the hangar's mouth: jambs and head, the roller curtain down behind them, its drum overhead
    z0 = Z(95.9); W = 16.2*FT; v0, v1 = MD(0, z0)-.02, y(51.6)
    for sg in (1, -1): A.box(.34, v1-v0+.3, .3, sg*(W+.1), (v0+v1)/2, z0+.12, .03, 'grey'); A.beam((sg*(W+.42), v0, z0+.03), (sg*(W+.42), v1+.3, z0+.03), .06, .1, 'grey')
    A.box(2*W+.6, .42, .4, 0, v1+.2, z0+.16, .03, 'grey'); A.cyl(.36, 2*W+.3, 0, v1+.78, z0+.44, 'x', 24, .03, 'grey'); [A.side([(z0, v1+.36), (z0+.5, v1+.36), (z0+.86, v1+.8), (z0+.5, v1+1.2), (z0, v1+1.2)], .1, sg*(W+.2), mat='grey') for sg in (1, -1)]
    n = 26
    for i in range(n): a, b = lerp(v0+.1, v1, i/n), lerp(v0+.1, v1, (i+1)/n); A.side([(z0, a), (z0+.075, a+.02), (z0+.1, (a+b)/2), (z0+.075, b-.02), (z0, b)], 2*W, 0, mat='dark')
    for k in range(6): X = lerp(-W, W, k/5); A.beam((X, v0, z0+.11), (X, v1, z0+.11), .1, .05, 'grey') if 0 < k < 5 else None
    [ports(A, q[2], q[3], v, (.2, .46, .72), .18) for v in (y(45.5),)]
    for sg in (1, -1):
        A.door(sg*20.2*FT, MD(6, z0)+.28, z0, 'z+', .75, 1.7); s = 'x+' if sg > 0 else 'x-'; X = sg*28.4*FT
        # the stairs from the well deck by way of a landing, the splinter screen at their head
        ln = y(43.6); A.box(1.5, .08, 1.9, sg*25.6*FT, ln, z0+.95, .02, 'grey'); lines_on(A, [(sg*(25.6*FT-.7), z0+1.85), (sg*(25.6*FT-.7), z0+.1)], ln+.04, every=.9); [pillar(A, sg*(25.6*FT-.65), MD(7, z0+1.8), ln-.04, z0+w, .06) for w in (1.8,)]
        A.stairs((sg*25.4*FT, MD(7.7, Z(92.6)), z0+3.9), (sg*25.4*FT, ln+.04, z0+1.8), .72); A.stairs((sg*(22.2*FT), ln+.04, z0+.42), (sg*(22.2*FT), ln+.04, z0+.43), .7) if False else A.rungs(sg*26.6*FT, ln+.2, HANG+.05, z0, 'z+', .5, .33, .12)
        # her side: doors, ports, rafts hung on it, the pipes and the rungs
        a, b, c, d = [(sg*x, z) for x, z in q]
        doors(A, q[1], q[2], y(34.9), (.55,), .72, 1.65, (sg,)); doors(A, q[0], q[1], y(35.0), (.35,), .72, 1.65, (sg,)); ports(A, q[0], q[1], y(39.4), (.2, .55, .8), .17, (sg,)); ports(A, q[0], q[1], y(47.4), (.15, .42, .7, .9), .17, (sg,)); ports(A, q[1], q[2], y(47.4), (.3, .75), .17, (sg,)); ports(A, q[1], q[2], y(39.4), (.2,), .17, (sg,))
        for t, v in ((.72, 43.2), (.3, 43.6)):
            X_, Z_, w = wallspot(q[0], q[1], t) if t > .5 else wallspot(q[0], q[1], t); A.push(T(sg*X_, y(v), Z_) @ RY(sg*w)); A.push(T(0, 0, .42) @ RX(pi/2)); raft_flat(A, 0, 0, 0, 3.0 if t > .5 else 2.7, 1.5, .19); A.pop(); [A.beam((k, -.75, 0), (k, -.75, .66), .08, .08, 'grey') for k in (-.8, .8)]; [A.beam((k, .75, .0), (k, .7, .36), .05, .05, 'grey') for k in (-.8, .8)]; A.pop()
        X_, Z_, w = wallspot(q[1], q[2], .1); A.push(T(sg*X_, 0, Z_) @ RY(sg*w)); A.tube([(0, y(35.2), .16), (0, y(41.6), .16), (.2*sg, y(42.7), .16), (.75*sg, y(42.9), .16)], .13, 10, 'grey'); [A.cube(.34, .07, .2, 0, y(k), .1, 'grey') for k in (36.5, 40)]; A.pop()
        A.rungs(sg*28.4*FT, MD(8.6, Z(100.6))+.4, HANG+.05, Z(101.45), s, .42, .34, .11) if sg > 0 else None; A.cube(.05, 1.0, 1.0, X, y(37.8), Z(99.8), 'grey') if False else None
        for f in (96.6, 98.6, 100.6): A.beam((X, y(35.2), Z(f)), (X, HANG-.2, Z(f)), .06, .05, 'grey')
        # knees under the deck's overhang
        for t in (.15, .4, .65, .9): X_, Z_, w = wallspot(O(HD)[2], O(HD)[3], t); i_, j_, _ = wallspot(q[0], q[1], min(1, t*1.45)); bracket(A, (sg*(X_-1.3*math.sin(w)), Z_-1.3*math.cos(w)), (sg*X_, Z_), HANG-.14, .8)
    A.door(.0, MD(0, Z(112.4))+.28, Z(112.4), 'z-', .75, 1.7); [A.port(sg*1.5, y(47.4), Z(112.4)-.005, 'z-', .17) for sg in (1, -1)]; bracket(A, (0, Z(112.4)), (0, Z(115.1)), HANG-.14, 1.3); [bracket(A, (sg*1.9, Z(112.4)), (sg*1.4, Z(114.4)), HANG-.14, 1.0) for sg in (1, -1)]
    # the shield round this deck, broken for her tubs, her crane and the ladders
    tp, ts = (QP[0]*FT, Z(QP[1]), QP[3]*FT), (-QS[0]*FT, Z(QS[1]), QS[3]*FT); cr = (26*FT, Z(100.6), 1.32); lobe = (27.9*FT, Z(98.0), 1.6)
    ring = M(HD); shields(A, ring, HANG-.14, HANG+1.15, holes=[tp, ts, cr, lobe, (26.6*FT, z0, .5), (-26.6*FT, z0, .5)])
    tub(A, tp[0], HANG+.004, tp[1], tp[2], 1.15, D(-10), D(265), 32, .2); tub(A, ts[0], HANG+.004, ts[1], ts[2], 1.15, D(105), D(400), 32, .2)
    c = ring_of(lobe[0], lobe[1], lobe[2], D(20), D(215), 14); A.prism(c+[(22*FT, lobe[1])], HANG-.15, HANG, 'grey', top=False); A.prism(c+[(22*FT, lobe[1])], HANG, HANG+.007, 'deck', bottom=False); shield(A, c, HANG-.14, HANG+1.15)
    # the cones of plating that carry the tubs out of her sides, the crane's under it
    X_, Z_, w = wallspot(q[1], q[2], .28); A.lathe([(tp[2]*.98, -.2), (1.0, -1.7), (.34, -2.1), (0, -2.1)], tp[0], HANG, tp[1], 'y', 36, 'grey'); A.lathe([(ts[2]*.98, -.2), (1.3, -1.5), (.5, -1.9), (0, -1.9)], ts[0], HANG, ts[1], 'y', 36, 'grey')
    cx, cz = 26*FT, Z(100.6); A.loft([[(cx-i_+r_*math.cos(t), HANG+v, cz+r_*math.sin(t)) for t in [2*pi*k/32 for k in range(32)]] for r_, v, i_ in ((1.42, -.0, 0), (1.42, -.2, 0), (1.3, -.7, .05), (.85, -2.3, .12), (.3, -3.8, .12), (.05, -4.1, .1))], 'grey')
    for tb, s0 in ((tp, 1), (ts, -1)):
        for k in range(8): t = lerp(D(10), D(245), (k+.5)/8) if s0 > 0 else lerp(D(125), D(380), (k+.5)/8); r = tb[2]-.24; A.locker(tb[0]+r*math.sin(t), HANG+.55, tb[1]-r*math.cos(t), .72, .62, .2, math.atan2(-math.sin(t), math.cos(t)), 'grey')
    king_crane(A, 26*FT, HANG, Z(100.6), H=10.74, L=15.2, yaw=-.12, elev=D(52))
    # Oerlikons' rings, rafts lying on the deck, ready boxes, the loading machine, reels
    for x, f in ((0, 114.2), (-18.6*FT, 105.8), (-22.3*FT, 103.7), (27.6*FT, 98.0)): A.lathe([(.5, 0), (.5, .03), (0, .03)], x, HANG, Z(f), 'y', 24, 'grey')
    for x, f in ((13.5, 97.4), (-6.5, 100.0)): [raft_flat(A, x*FT, HANG+.24+.4*k, Z(f), 2.9, 1.9, .2) for k in range(3)]; [A.cube(3.1, .06, .1, x*FT, HANG+.03, Z(f)+e, 'grey') for e in (-.5, .5)]
    for x, f, a in ((-15.0, 104.6, .5), (-18.2, 102.9, .5), (8.0, 101.7, -.5), (4.8, 103.0, -.3), (24.0, 97.0, 0), (-16.4, 97.5, 0), (3.0, 113.0, .3)): ready_box(A, x*FT, HANG, Z(f), 1.3, .85, .55, a)
    A.box(1.0, .9, 1.6, -.9*FT, HANG+.47, Z(103.0)+1.9, .05, 'grey') if False else None; hosereel(A, -6.0*FT, HANG, Z(104.9), .3, .38, .6); [mushroom(A, x*FT, HANG, Z(f), .28, .8) for x, f in ((-2.6, 97.2), (3.5, 98.6), (11.0, 105.6), (-10.5, 107.6))]
    [lines_on(A, [(sg*(26.6*FT-.5), z0-.05), (sg*(26.6*FT-.5), z0-1.1)], HANG, every=1.1) for sg in (1, -1)]


def after(out):
    A = P('After_Bridge'); out.append(A)
    # battle lookouts' station and the combat information center, a passage between, on the hangar's roof
    a = [(6.9, 112.3), (6.9, 109.9)]; b = [(7.8, 108.9), (7.8, 106.4)]; c = [(5.6, 110.0), (5.6, 108.8)]
    for h in (a, b, c): house(A, M(h), HANG, ADP-.02)
    qa, qb = O(a), O(b); ports(A, *qa, HANG+1.75, (.2, .5, .8), .17); ports(A, *qb, HANG+1.75, (.75,), .17); doors(A, *qb, HANG+.16, (.3,)); [A.port(x, HANG+1.75, Z(112.3)-.005, 'z-', .17) for x in (-1.4, 0, 1.4)]; doors(A, *O(c), HANG+.16, (.5,), .66, 1.6); A.door(1.2, HANG+.16, Z(106.4), 'z+', .7, 1.65); A.port(-1.2, HANG+1.75, Z(106.4)+.005, 'z+', .17)
    for sg in (1, -1): A.box(.4, 2.2, .4, sg*7.2*FT, HANG+1.1, Z(106.4)+.24, .03, 'grey'); A.rungs(sg*6.9*FT, HANG+.3, ADP, Z(110.6), 'x+' if sg > 0 else 'x-', .42, .34, .1); hosereel(A, sg*8.9*FT, HANG, Z(107.4), pi/2, .34, .5) if sg < 0 else None
    # the platform over them: its shield, Oerlikons, directors, lookouts, flag bags
    o = [(8.75, 114.0), (8.75, 112.8), (17.5, 109.4), (17.5, 107.9), (13.5, 107.6), (13.0, 107.0), (6.5, 105.9)]; q = M(o); deck_plate(A, q, ADP, .1); shields(A, q, ADP-.1, ADP+1.12, holes=[(sg*15.5*FT, Z(107.9), .5) for sg in (1, -1)]+[(0, Z(105.9), 1.0)])
    for sg in (1, -1):
        A.lathe([(.5, 0), (.5, .03), (0, .03)], sg*12.6*FT, ADP, Z(109.0), 'y', 24, 'grey'); mk51(A, sg*12.0*FT, ADP, Z(107.4), sg*2.0); lookout(A, sg*6.6*FT, ADP, Z(113.4), sg*2.6); ready_box(A, sg*8.4*FT, ADP, Z(110.6), 1.4, .75, .45, sg*pi/2); flagbag(A, sg*3.6*FT, ADP, Z(106.2), 1.7)
        for f, w0, w1 in ((113.4, 6.0, 8.6), (110.8, 6.9, 13.6), (109.2, 6.9, 17.3), (108.0, 7.8, 17.3), (106.8, 7.8, 11.6)): bracket(A, (sg*w0*FT, Z(max(f, 106.45) if f < 112.3 else 112.3)), (sg*w1*FT, Z(f)), ADP-.1, 1.0)
        A.stairs((sg*15.5*FT, HANG, Z(104.9)), (sg*15.5*FT, ADP, Z(107.8)), .68); pillar(A, sg*16.6*FT, HANG, ADP-.1, Z(109.0), .08)
    h = [(4.6, 113.4), (6.9, 112.2), (6.9, 106.9)]; q = O(h); house(A, M(h), ADP, ADT-.02, top='grey'); ports(A, q[1], q[2], ADP+1.75, (.35, .55, .92), .17); doors(A, q[1], q[2], ADP+.16, (.18, .74)); ports(A, q[0], q[1], ADP+1.75, (.5,), .17); [A.port(x, ADP+1.75, Z(106.9)+.005, 'z+', .17) for x in (-1.3, 0, 1.3)]; [A.port(x, ADP+1.75, Z(113.4)-.005, 'z-', .17) for x in (-.7, .7)]
    lp = M([(4.4, 113.3), (6.7, 112.1), (6.7, 107.0)]); rails(A, lp, ADT, holes=[(-6.7*FT, Z(108.6), .5)], every=1.7); A.rungs(-6.9*FT, ADP+.3, ADT+.05, Z(108.6), 'x-', .42, .34, .1)
    # the after main battery director, the anti-aircraft one on its tube, the target designators' box
    dir8(A, 0, ADT, Z(112.2), -1); z = Z(109.6); T1 = y(85.8)
    A.lathe([(.95, 0), (.95, .05), (.66, .12), (.62, .25), (.62, T1-ADT-.2), (.8, T1-ADT-.05), (.8, T1-ADT), (0, T1-ADT)], 0, ADT, z, 'y', 32, 'grey'); [A.tube([(.64*math.cos(t), v, z+.64*math.sin(t)) for t in [2*pi*k/28 for k in range(28)]], .02, 4, 'grey', closed=True) for v in (ADT+1.1, ADT+2.2)]
    A.rungs(.62, ADT+.2, T1-.3, z, 'x+', .4, .33, .1)
    A.push(T(0, T1, z) @ RY(pi)); mk28(A, 0, 0, 0); A.pop()
    v = y(77.4); o = M([(5.6, 108.3), (5.6, 106.7)]); deck_plate(A, o, v, .08); shield(A, o, v-.05, v+1.25, closed=True, every=1.2); [pillar(A, sx*5.2*FT, ADT, v-.05, Z(f), .06) for sx in (-1, 1) for f in (108.0, 107.0)]
    for sg in (1, -1): A.lathe([(.16, 0), (.16, .04), (.08, .08), (.07, 1.1), (.16, 1.15), (.16, 1.35), (0, 1.37)], sg*1.05, v, Z(107.5), 'y', 14, 'grey'); A.box(.46, .26, .34, sg*1.05, v+1.5, Z(107.5), .03, 'dark')


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------------
def fantail(out):
    F = P('Quarterdeck'); out.append(F); barbette(F, Z(119), MD(0, Z(119))-.3, y(42.6)-1.31)
    v = y(36.75); r = 9.25*FT; z = Z(134.5)
    for sg in (1, -1):
        x = sg*13.2*FT; a0 = D(-40) if sg > 0 else D(100); c = ring_of(x, z, r, n=36); F.prism(c, v-.22, v, 'grey', top=False); F.prism(c, v-.001, v+.001, 'deck', bottom=False); shield(F, ring_of(x, z, r, a0, a0+D(300), 34), v-.22, v+1.45, every=1.5)
        F.lathe([(r*.985, -.2), (r*.62, -1.1), (.5, -1.3), (0, -1.3)], x, v, z, 'y', 36, 'grey')
        for k in range(8): t = a0+D(300)*(k+.5)/8; F.locker(x+(r-.24)*math.sin(t), v+.62, z-(r-.24)*math.cos(t), .72, .66, .2, math.atan2(-math.sin(t), math.cos(t)), 'grey')
        # the Oerlikon beside her after turret in its shield; the Bofors' director in its tub
        X, Q = sg*14.6*FT, Z(113.2); q = [(sg*(14.6*FT+1.7*math.sin(t)), Q+1.6*math.cos(t)) for t in [lerp(D(25), D(200), i/12) for i in range(13)]]; q = q[::-1] if sg > 0 else q; F.wall(q, lambda a, b: MD(a, b)-.03, lambda a, b: MD(4.4, Q)+1.1, .035); F.tube([(a, MD(4.4, Q)+1.1, b) for a, b in q], .045, 6, 'grey'); [F.beam((X+(a-X)*.95, MD(a, b), Q+(b-Q)*.95), (X+(a-X)*.95, MD(4.4, Q)+1.04, Q+(b-Q)*.95), .04, .08, 'grey') for a, b in q[1::3]]
        F.lathe([(.52, -.06), (.52, .03), (0, .03)], X, MD(X, Q), Q, 'y', 24, 'grey'); ready_box(F, sg*9.6*FT, MD(3, Z(113.6)), Z(113.8), 1.1, .8, .5, 0)
        X, Q = sg*8.3*FT, Z(130.6); w = MD(X, Q); F.lathe([(.5, 0), (.5, .75), (0, .75)], X, w, Q, 'y', 20, 'grey'); tub(F, X, w+.8, Q, .95, 1.0, D(20), D(340), 20, .08); mk51(F, X, w+.8, Q, sg*2.2); F.rungs(X, w+.15, w+.8, Q-.5, 'z-', .36, .28, .08) if False else None
        for f in (99.4, 116.6, 126.6, 142.4): e, a = at_edge(f, True); chock(F, sg*(e-.22), MD(e-.2, Z(f)), Z(f), -sg*a, 1.05, .42)
        for f in (117.6, 127.8, 139.4): e, a = at_edge(f, True); bitt(F, sg*(e-.9), MD(e-.9, Z(f)), Z(f), -sg*a, .17, .62, .85)
        for f, w_, rr, hh in ((123.8, 16.5, .3, .9), (126.0, 7.5, .26, .8), (139.0, 4.4, .24, .75), (115.6, 18.5, .28, .85)): mushroom(F, sg*w_*FT, MD(w_*FT, Z(f)), Z(f), rr, hh)
        hatch(F, sg*6.2*FT, MD(1.9, Z(127.6)), Z(127.8), .95, 1.3); hosereel(F, sg*11.6*FT, MD(3.5, Z(125.2)), Z(125.4), sg*.4, .45, .8); netbasket(F, sg*(ME(Z(123.6))-.62), MD(7, Z(123.6)), Z(123.4), 3.2, .72, .7, sg*.05)
        # her lifelines, stopped at her tubs
        for f0, f1 in ((103.0, 112.3), (114.6, 131.9), (137.0, 143.0)):
            n = max(3, round(abs(f1-f0)/1.4)); lines_on(F, [(sg*(ME(Z(f))-.1), Z(f)) for f in [lerp(f0, f1, i/n) for i in range(n+1)]], lambda a, b: MD(a, b)-.01, every=2.0)
        st = [(L.half(Z(f), 99)*0+ME(Z(f))-.09, Z(f)) for f in (143.0, 143.8, 144.4, 144.8, 145.02)]; lines_on(F, [(sg*max(0, a), b) for a, b in st], lambda a, b: MD(a, b)-.01, every=1.4)
        # smoke generators at her stern on their rack
        F.box(1.0, .1, 1.0, sg*1.45, MD(1.4, Z(142.8))+.06, Z(142.8), .02, 'grey'); [F.lathe([(.26, 0), (.26, 1.05), (.18, 1.16), (0, 1.18)], sg*(1.45+.29*k), MD(1.4, Z(142.8))+.1, Z(142.8), 'y', 16, 'grey') for k in (-1, 1)]
        F.lathe([(.62, 0), (.62, .05), (.5, .1), (.42, .3), (.4, .7), (.52, .8), (.52, .92), (.44, 1.0), (0, 1.02)], sg*1.3, MD(1.5, Z(140.6)), Z(140.6), 'y', 24, 'grey') if sg > 0 else F.locker(sg*1.5, MD(1.5, Z(140.4))+.45, Z(140.2), 1.6, .9, .7, 0)
    lines_on(F, [(a, Z(145.05)+.0) for a in (-1.35, 0, 1.35)], lambda a, b: MD(a, b)-.01, every=1.3)
    hatch(F, 0, MD(0, Z(130.8)), Z(131.6), 1.3, 1.8); hatch(F, 0, MD(0, Z(137.8)), Z(137.6), 1.1, 1.5); hatch(F, 0, MD(0, Z(124.8)), Z(125.0), 1.2, 1.6)
    F.tube([(0, MD(0, Z(144.7))-.02, Z(144.5)), (0, MD(0, Z(144.7))+4.4, Z(145.6))], .05, 8, 'grey'); F.lathe([(.07, 0), (.07, .07), (0, .11)], 0, MD(0, Z(144.7))+4.4, Z(145.6), 'y', 10, 'grey'); [F.rod((s*.7, MD(.7, Z(144.3)), Z(144.2)), (0, MD(0, Z(144.7))+1.9, Z(144.98)), .025, 5, 'grey') for s in (-1, 1)]


# ---- her wireless and her stays --------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w); yf, ym = y(118.0), y(116.8); zf, zm = Z(54.75), Z(104.78)
    for q in (-1, 1):
        for x0, x1 in ((4.6, 3.8), (2.6, 2.2)):
            A, B = Vector((q*x0, yf, zf-.3)), Vector((q*x1, ym, zm+.1)); n = 14; w.tube([A+(B-A)*(i/n)-Vector((0, 4*1.1*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.035, .965): c = A+(B-A)*t-Vector((0, 4*1.1*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        w.rod((q*.12, y(112), Z(54.6)), (q*3.7, SIG+1.12, Z(57.4)), .016, 4, 'rail'); w.rod((q*.12, y(108), Z(54.5)), (q*4.2, NAV+1.2, Z(54.3)), .016, 4, 'rail')
        w.rod((q*.12, y(112), Z(104.7)), (q*5.0, HANG+1.0, Z(108.6)), .016, 4, 'rail'); w.rod((q*.12, y(112), Z(104.7)), (q*7.6, HANG+1.1, Z(97.6)), .016, 4, 'rail') if q < 0 else w.rod((q*.12, y(112), Z(104.7)), (3.0, HANG+.1, Z(97.0)), .016, 4, 'rail')
        for t in (.4, .5, .6, .7, .8): w.rod((q*5.9*t, yf-.1, zf-.3), (q*(1.8+1.6*(t-.4)), SIG+1.0, Z(57.0)), .008, 3, 'rail')
