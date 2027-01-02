# CNS Guangzhou (Remodeled)
"""Steel Currents: Naval Battles. The destroyer Guangzhou as the owner's three pictures have her (2 Jan 2027: her starboard bow, her waist and her stern from the quarter).
A camera was solved for each and she was measured through two of them at once wherever a corner shows in both. No star and no number is painted on her.

guangzhou_lines.py is her hull, guangzhou_up.py what stands on it, guangzhou_guns.py her guns. Metres: x to port, z ahead of her middle, y over her waterline."""
import algerie as al
import guangzhou_up as up, guangzhou_guns as gg
from guangzhou_up import *
from guangzhou_lines import L, TOP, EDGE, MN, F0, T0, STERN
from hullform import FT

K_ = Deck(L, 0); al.L, al.MD, al.ME, al.K_, al.F0, al.T0 = L, MD, ME, K_, F0, T0
KINDS = gg.KINDS
SEATS = [('ak130l', 'Turret_1', 0, MN(ZT[0])+.64, ZT[0], 0), ('ak130r', 'Turret_2', 0, MN(ZT[1])+.64, ZT[1], pi)]
SEATS += [('twin57', 'Sec_1', 0, RF(Z57[0])+.46, Z57[0], 0), ('twin57', 'Sec_2', 0, AH+.46, Z57[1], pi)]
SEATS += [('ak630g', f'Ciws_{2*i+(1 if s > 0 else 2)}', s*x, y, z, s*(.75 if i == 0 else 2.2)) for i, (x, y, z) in enumerate(CIWS) for s in S2]
SEATS += [('rbu6s', f'Rbu_{2*i+(1 if s > 0 else 2)}', s*x, MN(z), z, a) for i, (x, z, a) in enumerate(((4.9, 42.6, 0), (4.9, -64.1, pi))) for s in S2]
SHEET = {'main': ['ak130l', 'ak130r'], 'names': ['A', 'Y'], 'sec': ['twin57'], 'aa': [('ak630g', 'AK-630 CIWS', 30, .012, 2000, 'ak630', (-.21, 1.54), ['Her four AK-630s, which stop missiles as well as aeroplanes (see stepCiws).'])]}
# no FIT: her plating is as clean as the pictures have it
VIEWS = {'bow': ((-62, 30, 128), (0, 7, 20), 30), 'quarter': ((62, 30, -140), (0, 5, -25), 32), 'port': ((230, 18, 0), (0, 8, 0), 44), 'stbd': ((-230, 18, 0), (0, 8, 0), 44), 'top': ((0, 235, 0), (0, 0, .01), 44), 'tower': ((-26, 24, 46), (0, 13, 20), 44), 'towerb': ((-30, 27, -4), (0, 11, 18), 44),
         'fcsl': ((22, 20, 78), (0, 8, 50), 42), 'after': ((-26, 24, -52), (0, 9, -14), 42), 'stern': ((-24, 18, -106), (0, 4, -56), 40), 'under': ((-42, -12, -112), (0, -3, -60), 34), 'bulb': ((-28, -6, 98), (0, -2, 58), 40), 'waist': ((-30, 17, -2), (-3, 8, 4), 46)}


def build():
    out = []; H = P('Hull'); L.shell(H); H.crease = 33; out.append(H); decks(out); underwater(out); sides(out); up.LAMPS.clear()
    for f in (up.foredeck, up.fore, up.bridge, up.amid, up.after, up.aft, up.quarter, up.rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'ak130l': 38, 'ak130r': 38, 'ak630g': 30, 'twin57': 32, 'rbu6s': 34})


def decks(out):
    D = P('Decks'); D.crease = 30; out.append(D); n = 8; V, G = [], []; tb = table(sorted([(z, x) for x, z in STERN[:-1]]+[(-77.0, .05)]+[(L.Z1, ME(L.Z1))])); Z = sorted([-77.0]+[z for x, z in STERN[:-1]])+[L.Z1+(76.9-L.Z1)*i/110 for i in range(111)]; e = lambda z: ME(z) if z > L.Z1-.01 else tb(z)
    for z in Z: V += [(lerp(-e(z), e(z), j/n), MN(z), z) for j in range(n+1)]
    for i in range(len(Z)-1): [G.append((i*(n+1)+j, i*(n+1)+j+1, (i+1)*(n+1)+j+1, (i+1)*(n+1)+j)) for j in range(n)]
    L.add(D, V, G, 'deck')
    for s in S2: D.tube([(s*(ME(z)-.01), TOP(z), z) for z in [lerp(L.Z1, 76.9, i/220) for i in range(221)]], .05, 6, 'grey'); D.tube([(s*x, MN(-77), z) for x, z in [(ME(L.Z1), L.Z1)]+STERN], .05, 6, 'grey')


def underwater(out):
    K = P('Keel'); K.crease = 38; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, F0-z0, (y0+T0)/FT, x1/FT, F0-z1, (y1+T0)/FT, [(F0-z, a/FT, b/FT) for z, a, b in arms], d/FT)
    K_.screws(K, [q(3.2, -36.0, -3.9, 3.95, -66.6, -5.0, ((-62.6, 2.5, 4.9),), 3.9)])
    K.loft([[(x*w, y, 53.5+(z-53.5)*w) for x, z in [(1.25*math.sin(2*pi*i/32), 53.5+1.9*math.cos(2*pi*i/32)) for i in range(32)][::-1]] for y, w in ((-4.4, 1.0), (-5.6, 1.0), (-6.0, .9), (-6.28, .66), (-6.4, .3))], 'hull', caps=True)
    for s in S2:
        # her rudders: a fixed post that rakes down from her bottom, the blade behind it with its foot run on ahead under the post
        foil = lambda o, w: [[(s*3.9+a*w, y, z) for y, z in o] for a in (-1, 1)]
        for o, w in (([(-2.0, -65.9), (-5.5, -67.5), (-5.55, -69.45), (-2.0, -69.45)], .2), ([(-2.15, -69.5), (-5.6, -69.5), (-5.6, -67.0), (-6.55, -67.15), (-6.65, -71.7), (-3.4, -71.95), (-2.15, -70.7)], .17)):
            a, b = foil(o, w); m = len(o); K.add(a+b, [tuple(range(m)), tuple(range(2*m-1, m-1, -1))]+[(i, m+i, m+(i+1) % m, (i+1) % m) for i in range(m)], 'hull')
        # the rubbing ledge on her quarter
        K.loft([[(s*(L.half(z, .55)-.05), .75, z), (s*(L.half(z, .55)+.38*e), .55, z), (s*(L.half(z, .4)-.05), .35, z)] for z, e in ((-66.5, .05), (-65.8, .7), (-65, 1), (-64, .8), (-63.1, .05))], 'grey', caps=True)
        R = []
        for z in [lerp(-21, 12, i/30) for i in range(31)]: t = min(1, (z+21)/2.5, (12-z)/3.0); y = -3.5; x = L.half(z, y)-.25; d = 1.15*max(.03, t); R.append([(s*x, y+.3, z), (s*(x+.25+.66*d), y-.75*d+.05, z), (s*(x+.25+.6*d), y-.75*d-.04, z), (s*(x-.2), y-.2, z)])
        K.loft(R, 'hull', caps=True)


def sides(out):
    F = P('Hull_Fittings'); F.crease = 34; out.append(F); al.P_ = F
    for s in S2:
        for z in (61.0, 57.5, 54.0, 50.6, 46.8, 41.0, 37.2, 33.5, 29.4, 25.0, 21.2, 16.6, 12.0, 7.8, 3.4, -1.2, -6.0, -10.8, -15.5, -20.3, -25.2, -30.4, -35.4, -39.0, -43.5, -47.6, -52.0, -56.4, -60.6, -65.0): al.scuttle(F, s, z, MN(z)-.85, .17)
        # her anchor, hove up on its side in a round pocket
        z, y = 64.9, 6.75; h = lambda z, y: L.half(z, y); a = Vector((s*(h(z+.5, y)-h(z-.5, y)), 0, 1)).normalized(); u = Vector((s*(h(z, y+.5)-h(z, y-.5)), 1, 0)).normalized(); n = u.cross(a)*(1 if s > 0 else 1); n = n if n.x*s > 0 else -n
        F.push(Matrix(((a.x, u.x, n.x, s*h(z, y)), (a.y, u.y, n.y, y), (a.z, u.z, n.z, z), (0, 0, 0, 1))) if a.cross(u).dot(n) > 0 else Matrix(((-a.x, u.x, n.x, s*h(z, y)), (-a.y, u.y, n.y, y), (-a.z, u.z, n.z, z), (0, 0, 0, 1)))); e = 1 if a.cross(u).dot(n) > 0 else -1
        F.lathe([(1.2, -.1), (1.2, .05), (1.1, .09), (.98, .03), (0, .03)], ax='z', seg=40, mat='grey'); F.box(.34, 1.5, .34, e*.35, 0, .16, .06, 'dark'); F.beam((e*.3, 0, .16), (-e*.5, 0, .12), .2, .2, 'dark')
        for q in S2: F.loft([[(e*x, q*(y_+d), .15+t) for d, t in ((-.13*w, -.1*w), (.13*w, -.1*w), (.13*w, .12*w), (-.13*w, .12*w))] for x, y_, w in ((.3, .5, 1), (-.25, .52, 1.2), (-.7, .46, .9), (-1.0, .36, .25))], 'dark', caps=True)
        F.pop()
