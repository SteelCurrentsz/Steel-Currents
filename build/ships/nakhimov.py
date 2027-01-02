# Admiral Nakhimov (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The Admiral Nakhimov as the owner's four pictures have her (1 Jan 2027: the whole of her from her port bow, her missile deck and bridge,
her quarter, her waist). A camera was solved for each and she was measured through two or more of them at once wherever a corner shows in both.

nakhimov_lines.py is her hull, nakhimov_up.py what stands on it, nakhimov_guns.py her guns. Metres: x to port, z ahead of her middle, y over her waterline."""
import algerie as al
import nakhimov_up as up, nakhimov_guns as ng
from nakhimov_up import *
from nakhimov_lines import L, TOP, EDGE, FC, MN, QD, KN, ZF0, ZF1, ZA0, ZA1, F0
from hullform import FT

T0 = 9.1
K_ = Deck(L, 0); al.L, al.MD, al.ME, al.K_, al.F0, al.T0 = L, MD, ME, K_, F0, T0
KINDS = ng.KINDS
SEATS = [('ak100', 'Turret_1', 0, MN(-79)+.02, -79.0, pi), ('ak100', 'Turret_2', 0, 12.02, -66.6, pi)]
CW = [(11.7, 12.0, 38.3), (11.85, 12.55, 32.9), (10.63, 8.55, -95.3), (10.66, 7.75, -99.9)]
SEATS += [('ak630k', f'Ciws_{2*i+(1 if s > 0 else 2)}', s*x, y+.01, z, s*pi/2) for i, (x, y, z) in enumerate(CW) for s in S2]
SHEET = {'main': ['ak100'], 'names': ['No.1', 'No.2'], 'sec': [], 'aa': [('ak630k', 'AK-630 CIWS', 30, .012, 2000, 'ak630', (-.21, 1.54), ['Her eight AK-630s, which stop missiles as well as aeroplanes (see stepCiws).'])]}
# no FIT: the owner wants her plating as clean as her pictures have it (1 Jan 2027)
VIEWS = {'bow': ((-90, 40, 200), (0, 10, 30), 30), 'quarter': ((95, 44, -215), (0, 8, -40), 32), 'port': ((350, 24, 0), (0, 16, 0), 46), 'stbd': ((-350, 24, 0), (0, 16, 0), 46), 'top': ((0, 360, 0), (0, 0, .01), 45), 'tower': ((36, 40, 40), (0, 26, -6), 44), 'towerb': ((-40, 40, -52), (0, 26, -16), 44),
         'fcsl': ((34, 36, 110), (0, 8, 52), 42), 'after': ((34, 30, -98), (0, 14, -50), 42), 'stern': ((-36, 26, -165), (0, 6, -100), 40), 'under': ((-60, -18, -160), (0, -4, -90), 34), 'bulb': ((-40, -8, 150), (0, -2, 90), 40)}


def build():
    out = []; H = P('Hull'); L.shell(H); H.crease = 33; out.append(H); decks(out); underwater(out); sides(out)
    up.LAMPS.clear(); up.foredeck(out); up.missiles(out); up.fore(out); up.bridge(out); up.tower(out); up.waist(out); up.after(out); up.quarter(out); up.rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'ak100': 40, 'ak630k': 30})


def decks(out):
    "her three decks, steel all of them, and the launcher's well cut out of the forecastle"
    D = P('Decks'); D.crease = 30; out.append(D)
    def lay(y, zs, inner=None):
        V, G = [], []; n = 8
        for sg in ((1, -1) if inner else (0,)):
            o = len(V)
            for z in zs: e = ME(z) if z > -121.2 else tb(z); a, b = (sg*inner(z), sg*e) if inner else (-e, e); V += [(lerp(a, b, j/n), y(z), z) for j in range(n+1)]
            for i in range(len(zs)-1): [G.append((o+i*(n+1)+j, o+i*(n+1)+j+1, o+(i+1)*(n+1)+j+1, o+(i+1)*(n+1)+j)) for j in range(n)]
        L.add(D, V, G, 'deck')
    tb = table(sorted([(-121.2, 11.9), (-122.5, 11.0), (-123.9, 9.4), (-125.0, 7.9), (-125.9, 6.4), (-126.2, 3.5), (-126.25, .05)]))
    lay(FC, [79.5+(126.0-79.5)*i/30 for i in range(31)]); lay(FC, [ZF0+(79.5-ZF0)*i/5 for i in range(6)], lambda z: lerp(9.1, 5.3, (z-ZF0)/(79.5-ZF0))); w = lambda z: 9.1-(z-ZF0)*3.8/9.3
    zs = [ZA0+(ZF1-ZA0)*i/50 for i in range(51)]; lay(MN, zs); V = [(x, MN(z), z) for z, x in ((ZF1, ME(ZF1)), (ZF0, ME(ZF0)-.1))]; D.add([(-ME(ZF1), MN(ZF1), ZF1), (ME(ZF1), MN(ZF1), ZF1), (ME(ZF0)-.1, MN(ZF0), ZF0), (9.1, MN(ZF0), ZF0), (5.3, MN(79.5), 79.5), (-5.3, MN(79.5), 79.5), (-9.1, MN(ZF0), ZF0), (-ME(ZF0)+.1, MN(ZF0), ZF0)], [tuple(range(8))], 'deck')
    lay(QD, [ZA0]+[ZA0-.01-(121.2+ZA0-.01)*i/14 for i in range(1, 15)]+[-122.5, -123.9, -125.0, -125.9, -126.2, -126.25])
    for s in S2:
        for y, zs in ((FC, [lerp(ZF0, 125.8, i/60) for i in range(61)]), (TOP, [lerp(ZA1, ZF1, i/110) for i in range(111)]), (QD, [lerp(-121.2, ZA1, i/20) for i in range(21)])): D.tube([(s*(ME(z)-.01), y(z), z) for z in zs], .05, 6, 'grey')
        D.tube([(s*tb(z), QD(z), z) for z in (-121.2, -122.5, -123.9, -125.0, -125.9, -126.2, -126.25)], .05, 6, 'grey')
        D.tube([(s*(5.1 if z < 90 else 4.0)+(s*(z-80)/10*-.3 if z < 90 else 0), FC(z)+.02, z) for z in (79.6, 84, 89.9)], .045, 5, 'grey')


def underwater(out):
    K = P('Keel'); K.crease = 38; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, F0-z0, (y0+T0)/FT, x1/FT, F0-z1, (y1+T0)/FT, [(F0-z, a/FT, b/FT) for z, a, b in arms], d/FT)
    K_.screws(K, [q(5.0, -78.0, -6.9, 5.0, -107.3, -5.85, ((-105.4, 3.4, 6.8),), 4.6)])
    # the sonar's bulb before her keel, blunt and deep
    R = []
    for z, lo, hi, w in ((110.45, -6.55, -6.15, .05), (110.15, -7.3, -5.4, .75), (109.4, -8.5, -4.2, 1.3), (108.1, -9.6, -3.1, 1.75), (105.5, -10.25, -2.5, 2.15), (101.5, -10.45, -2.2, 2.4), (97, -10.5, -2.2, 2.5), (92, -10.5, -3.0, 2.4), (88, -10.1, -4.0, 2.0), (84, -9.6, -5.0, 1.5), (79, -9.0, -6.0, .7)):
        c = lerp(lo, hi, .42); R.append([(w*math.sin(a)*(1 if math.cos(a) < 0 else 1-.25*math.cos(a)**2), c+((hi-c) if math.cos(a) > 0 else (c-lo))*math.cos(a), z) for a in [2*pi*i/32 for i in range(32)]])
    K.loft(R, 'hull', caps=True)
    for s in S2:                                                                          # two rudders, the long bilge keels in two lengths, a stabiliser fin between them
        K.loft([[(s*5.0+a*w, y, lerp(zf, za, t)) for a, t in [(0, 0), (.5, .1), (.9, .26), (1, .42), (.75, .66), (.35, .88), (0, 1), (-.35, .88), (-.75, .66), (-1, .42), (-.9, .26), (-.5, .1)]] for y, zf, za, w in ((-1.6, -111.4, -117.4, .42), (-5.5, -111.8, -117.1, .36), (-8.5, -112.6, -116.6, .24))], 'hull', caps=True)
        for z0, z1 in ((-5.8, 24.6), (-58.0, -26.5)):
            R = []
            for z in [lerp(z0, z1, i/24) for i in range(25)]: t = min(1, (z-z0)/4, (z1-z)/4); y = -6.3; x = L.half(z, y)-.3; d = 1.5*max(.03, t); R.append([(s*x, y+.35, z), (s*(x+.3+.62*d), y-.62*d+.05, z), (s*(x+.3+.58*d), y-.62*d-.04, z), (s*(x-.2), y-.25, z)])
            K.loft(R, 'hull', caps=True)
        x = L.half(-20, -5.2)-.3; K.loft([[(s*(x+u*3.3), -5.2-u*3.0+a*k, z) for a, z in ((0, zf), (.2, lerp(zf, zb, .3)), (.12, lerp(zf, zb, .7)), (0, zb), (-.12, lerp(zf, zb, .7)), (-.2, lerp(zf, zb, .3)))] for u, k, zf, zb in ((0, 1, -16.9, -22.6), (1, .7, -17.4, -22.2))], 'hull', caps=True)


def sides(out):
    F = P('Hull_Fittings'); F.crease = 34; out.append(F); al.P_ = F
    for s in S2:
        F.tube([(s*(L.half(z, KN(z))+.01), KN(z), z) for z in [lerp(-117.5, 107, i/300) for i in range(301)] if KN(z) < TOP(z)-.4], .045, 6, 'grey')
        for z in (54.5, 51.0, 41.4, 37.0, 31.2, 28.0, 22.0, 18.6, 11.5, 5.0, -2.4, -7.8, -43.0, -45.0, -49.4, -51.6, -61.0, -63.4, -67.0, -70.2, -73.4, -76.6): al.scuttle(F, s, z, TOP(z)-1.5, .2)
        for z in (58.0, 50.0, 47.6, 40.0, 36.6, 28.4, 21.6, -51.0, -56.0, -61.4, -66.4, -73.0, -78.0, -84.0, -90.0): al.scuttle(F, s, z, 6.05 if z > -85 else 5.4, .2)
        al.one_anchor(F, s, 119.7, 12.35, .62)
