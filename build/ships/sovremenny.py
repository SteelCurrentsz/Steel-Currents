# Sovremenny (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The destroyer Sovremenny as the owner's three pictures have her (1 Jan 2027: the whole of her from her port bow, her waist, her quarter).
A camera was solved for each and she was measured through two of them at once wherever a corner shows in both. What the owner ringed is left out of her.

sovremenny_lines.py is her hull, sovremenny_up.py what stands on it, sovremenny_guns.py her guns. Metres: x to port, z ahead of her middle, y over her waterline."""
import algerie as al
import sovremenny_up as up, sovremenny_guns as sg_
from sovremenny_up import *
from sovremenny_lines import L, TOP, EDGE, FC, MN, F0, T0, STERN
from hullform import FT

K_ = Deck(L, 0); al.L, al.MD, al.ME, al.K_, al.F0, al.T0 = L, MD, ME, K_, F0, T0
KINDS = sg_.KINDS
CW = [(3.5, 10.75, 21.9), (7.3, PAD, -24.84)]
SEATS = [('ak130s', 'Turret_1', 0, FC(48)+.2, 48.0, 0), ('ak130s', 'Turret_2', 0, MN(-56.5)+.23, -56.5, pi)]
SEATS += [('ak630s', f'Ciws_{2*i+(1 if s > 0 else 2)}', s*x, y, z, s*(.66 if i == 0 else 1.57)) for i, (x, y, z) in enumerate(CW) for s in S2]
SEATS += [('rbu1000', f'Rbu_{1 if s > 0 else 2}', s*6.27, AH+.02, -38.76, s*.15) for s in S2]
SHEET = {'main': ['ak130s'], 'names': ['A', 'Y'], 'sec': [], 'aa': [('ak630s', 'AK-630 CIWS', 30, .012, 2000, 'ak630', (-.21, 1.54), ['Her four AK-630s, which stop missiles as well as aeroplanes (see stepCiws).'])]}
# no FIT: the owner wants her plating as clean as the pictures have it (1 Jan 2027)
VIEWS = {'bow': ((-62, 30, 128), (0, 7, 20), 30), 'quarter': ((62, 30, -140), (0, 5, -25), 32), 'port': ((230, 18, 0), (0, 10, 0), 44), 'stbd': ((-230, 18, 0), (0, 10, 0), 44), 'top': ((0, 235, 0), (0, 0, .01), 44), 'tower': ((26, 27, 42), (0, 17, 8), 44), 'towerb': ((-30, 30, -38), (0, 14, -6), 44),
         'fcsl': ((22, 22, 76), (0, 8, 45), 42), 'after': ((26, 24, -78), (0, 7, -45), 42), 'stern': ((-22, 16, -106), (0, 4, -66), 40), 'under': ((-42, -12, -112), (0, -3, -60), 34), 'bulb': ((-28, -6, 98), (0, -2, 58), 40), 'waist': ((34, 18, 20), (4, 8, -4), 46)}


def build():
    out = []; H = P('Hull'); L.shell(H); H.crease = 33; out.append(H); decks(out); underwater(out); sides(out); up.LAMPS.clear()
    for f in (up.foredeck, up.fore, up.uragan, up.moskit, up.waist, up.bridge, up.tower, up.funnel, up.hangar, up.crane, up.pad, up.after, up.quarter, up.rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'ak130s': 38, 'ak630s': 30, 'rbu1000': 34})


def decks(out):
    D = P('Decks'); D.crease = 30; out.append(D)
    def lay(y, zs, e):
        V, G = [], []; n = 8
        for z in zs: V += [(lerp(-e(z), e(z), j/n), y(z), z) for j in range(n+1)]
        for i in range(len(zs)-1): [G.append((i*(n+1)+j, i*(n+1)+j+1, (i+1)*(n+1)+j+1, (i+1)*(n+1)+j)) for j in range(n)]
        L.add(D, V, G, 'deck')
    tb = table(sorted([(z, x) for x, z in STERN[:-1]]+[(-78.12, .05)]+[(L.Z1, ME(L.Z1))]))
    lay(FC, [26.7+(78.1-26.7)*i/50 for i in range(51)], ME); ZQ = [-76.0-.4*i for i in range(1, 2)]
    lay(MN, sorted([z for x, z in STERN[:-1]])+[L.Z1]+[L.Z1+(23.2-L.Z1)*i/60 for i in range(1, 61)], lambda z: ME(z) if z > L.Z1-.01 else tb(z))
    for s in S2:                                                                          # the forecastle deck's after edge lies on a slant, and the plate falls from it to the main deck
        e = ME(25); q = [(s*3.6, FC(26.7), 26.7), (s*ME(26.7), FC(26.7), 26.7), (s*e, FC(25), 25.0), (s*3.6, FC(26.6), 26.65)]; D.add(q, [(0, 1, 2, 3)] if s < 0 else [(3, 2, 1, 0)], 'deck')
        V = [(s*3.6, FC(26.6), 26.65), (s*e, FC(25), 25.0), (s*ME(23.1), MN(23.1)-.02, 23.1), (s*4.76, MN(15)-.02, 15.1), (s*3.5, MN(15)-.02, 15.1)]; G = [(0, 1, 2), (0, 2, 3), (0, 3, 4)]; D.add(V, G if s < 0 else [g[::-1] for g in G], 'grey')
        D.tube([(s*(ME(z)-.01), TOP(z), z) for z in [lerp(L.Z1, 78.0, i/220) for i in range(221)]], .05, 6, 'grey'); D.tube([(s*x, MN(-77), z) for x, z in [(ME(L.Z1), L.Z1)]+STERN], .05, 6, 'grey')


def underwater(out):
    K = P('Keel'); K.crease = 38; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, F0-z0, (y0+T0)/FT, x1/FT, F0-z1, (y1+T0)/FT, [(F0-z, a/FT, b/FT) for z, a, b in arms], d/FT)
    K_.screws(K, [q(3.2, -50.0, -4.55, 3.2, -68.6, -4.5, ((-66.9, 2.2, 4.3),), 4.2)])
    for s in S2:
        K.loft([[(s*3.1+a*w, y, lerp(zf, za, t)) for a, t in [(0, 0), (.5, .1), (.9, .26), (1, .42), (.75, .66), (.35, .88), (0, 1), (-.35, .88), (-.75, .66), (-1, .42), (-.9, .26), (-.5, .1)]] for y, zf, za, w in ((-1.4, -71.2, -74.9, .26), (-3.6, -71.3, -74.8, .24), (-5.1, -71.6, -74.5, .17))], 'hull', caps=True)
        for z0, z1 in ((0.2, 14.8), (-53.0, -7.0)):
            R = []
            for z in [lerp(z0, z1, i/24) for i in range(25)]: t = min(1, (z-z0)/(.6 if z0 > 0 else 9), (z1-z)/(5.0 if z0 > 0 else 3.0)); y = -2.9; x = L.half(z, y)-.25; d = 1.25*max(.03, t); R.append([(s*x, y+.3, z), (s*(x+.25+.66*d), y-.75*d+.05, z), (s*(x+.25+.6*d), y-.75*d-.04, z), (s*(x-.2), y-.2, z)])
            K.loft(R, 'hull', caps=True)
        x = L.half(-4, -3.0)-.4; K.loft([[(s*x, -2.75, -2.7), (s*x, -2.65, -4.1), (s*x, -2.75, -5.5), (s*(x-.1), -3.05, -5.5), (s*(x-.1), -3.15, -4.1), (s*(x-.1), -3.05, -2.7)], [(s*11.4, -5.55, -2.8), (s*11.4, -5.5, -4.0), (s*11.4, -5.55, -5.2), (s*11.35, -5.7, -5.2), (s*11.35, -5.75, -4.0), (s*11.35, -5.7, -2.8)]], 'hull', caps=True)


def sides(out):
    F = P('Hull_Fittings'); F.crease = 34; out.append(F); al.P_ = F
    for s in S2:
        for z in (59.5, 57.0, 53.8, 51.0, 48.4, 43.2, 40.8, 37.4, 35.0, 30.4, 27.0): al.scuttle(F, s, z, TOP(z)-1.3, .17)
        for z in (12.4, 7.2, 5.9, 4.3, 1.6, .3, -3.0, -5.2, -7.0, -8.9, -14.5, -17.5, -20.0, -22.0, -27.6, -30.2, -36.0, -39.6, -43.5, -46.5, -49.0, -53.2, -56.5, -60.6, -64.2, -67.8): al.scuttle(F, s, z, MN(z)-.72, .17)
        h = lambda z, y, o=.02: (s*(L.half(z, y)+o), y, z); q = [(76.1, 7.9), (75.0, 7.95), (73.9, 7.7), (74.0, 6.7), (75.2, 6.5), (76.2, 7.0)]; c = h(75.0, 7.3); R = [h(*a) for a in q]; F.add([c]+R, [(0, i+1, (i+1) % 6+1) for i in range(6)]+[(0, (i+1) % 6+1, i+1) for i in range(6)], 'black'); F.tube(R, .05, 6, 'grey', closed=True); al.one_anchor(F, s, 75.0, 7.2, .6)
