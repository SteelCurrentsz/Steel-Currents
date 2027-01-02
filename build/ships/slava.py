# Slava (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The missile cruiser Slava as the owner's three pictures have her (1 Jan 2027: the whole of her from her port bow, her waist from
the beam, her quarter). A camera was solved for each and she was measured through two of them at once wherever a corner shows in both.

slava_lines.py is her hull, slava_up.py what stands on it, slava_guns.py her guns. Metres: x to port, z ahead of her middle, y over her waterline."""
import algerie as al
import slava_up as up, slava_guns as sg_
from slava_up import *
from slava_lines import L, TOP, EDGE, MN, QD, ZA0, ZA1, F0, T0, STERN
from hullform import FT

K_ = Deck(L, 0); al.L, al.MD, al.ME, al.K_, al.F0, al.T0 = L, MD, ME, K_, F0, T0
KINDS = sg_.KINDS
CW = [(0, 13.3, 53.2), (0, 14.12, 47.5), (8.85, 9.0, -1.95), (8.85, 9.0, -8.1)]
SEATS = [('ak130', 'Turret_1', 0, MN(62.5)+.62, 62.5, 0)]
SEATS += [('ak630k', f'Ciws_{i+1}', x, y, z, a) for i, (x, y, z, a) in enumerate([(*CW[0], 0), (*CW[1], 0), (*CW[2], .2), (-CW[2][0], *CW[2][1:], -.2), (*CW[3], .2), (-CW[3][0], *CW[3][1:], -.2)])]
SEATS += [('rbu6k', f'Rbu_{1 if s > 0 else 2}', s*2.35, up.FH+.02, 40.6, 0) for s in S2]
SHEET = {'main': ['ak130'], 'names': ['No.1'], 'sec': [], 'aa': [('ak630k', 'AK-630 CIWS', 30, .012, 2000, 'ak630', (-.21, 1.54), ['Her six AK-630s, which stop missiles as well as aeroplanes (see stepCiws).'])]}
# no FIT: the owner wants her plating as clean as the pictures have it (1 Jan 2027)
VIEWS = {'bow': ((-70, 34, 150), (0, 8, 24), 30), 'quarter': ((75, 34, -165), (0, 6, -30), 32), 'port': ((270, 20, 0), (0, 12, 0), 44), 'stbd': ((-270, 20, 0), (0, 12, 0), 44), 'top': ((0, 280, 0), (0, 0, .01), 44), 'tower': ((30, 30, 52), (0, 20, 12), 44), 'towerb': ((-34, 34, -36), (0, 18, 0), 44),
         'fcsl': ((26, 26, 92), (0, 8, 56), 42), 'after': ((28, 26, -88), (0, 8, -55), 42), 'stern': ((-26, 18, -122), (0, 5, -75), 40), 'under': ((-50, -14, -130), (0, -3, -70), 34), 'bulb': ((-32, -6, 116), (0, -2, 70), 40)}


def build():
    out = []; H = P('Hull'); L.shell(H); H.crease = 33; out.append(H); decks(out); underwater(out); sides(out); up.LAMPS.clear()
    for f in (up.foredeck, up.fore, up.tubes, up.bridge, up.tower, up.waist, up.mast2, up.stacks, up.crane, up.drums, up.after, up.quarter, up.rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'ak130': 38, 'ak630k': 30, 'rbu6k': 34})


def decks(out):
    D = P('Decks'); D.crease = 30; out.append(D)
    def lay(y, zs, e):
        V, G = [], []; n = 8
        for z in zs: V += [(lerp(-e(z), e(z), j/n), y(z), z) for j in range(n+1)]
        for i in range(len(zs)-1): [G.append((i*(n+1)+j, i*(n+1)+j+1, (i+1)*(n+1)+j+1, (i+1)*(n+1)+j)) for j in range(n)]
        L.add(D, V, G, 'deck')
    tb = table(sorted([(z, x) for x, z in STERN[:-1]]+[(-92.0, .05)]+[(L.Z1, ME(L.Z1))]))
    lay(MN, [-65.6+(92.8+65.6)*i/90 for i in range(91)], ME); ZQ = [-65.6, -66.3, -67.4, -69, -71]+[-71-16.4*i/10 for i in range(1, 11)]; lay(QD, ZQ+[z for x, z in STERN], lambda z: ME(z) if z > L.Z1-.01 else tb(z))
    for s in S2:
        D.tube([(s*(ME(z)-.01), TOP(z), z) for z in [lerp(L.Z1, 92.8, i/170) for i in range(171)]+[] if z > ZA1-.01 or True], .05, 6, 'grey'); D.tube([(s*x, 4.05, z) for x, z in [(ME(L.Z1), L.Z1)]+STERN], .05, 6, 'grey')
        D.add([(s*x, y, z) for x, z, y in ((ME(ZA0), ZA0, 4.0), (7.7, -66.25, 4.0), (7.7, -66.25, MN(-66)), (ME(ZA0), ZA0, MN(ZA0)))], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], 'grey')


def underwater(out):
    K = P('Keel'); K.crease = 38; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, F0-z0, (y0+T0)/FT, x1/FT, F0-z1, (y1+T0)/FT, [(F0-z, a/FT, b/FT) for z, a, b in arms], d/FT)
    K_.screws(K, [q(4.2, -55.0, -4.75, 4.2, -74.1, -5.2, ((-72.4, 3.1, 5.6),), 4.7)])
    for s in S2:                                                                          # two rudders; her bilge keels in the pictures' separate lengths, each drawn up at its ends
        K.loft([[(s*2.5+a*w, y, lerp(zf, za, t)) for a, t in [(0, 0), (.5, .1), (.9, .26), (1, .42), (.75, .66), (.35, .88), (0, 1), (-.35, .88), (-.75, .66), (-1, .42), (-.9, .26), (-.5, .1)]] for y, zf, za, w in ((-2.0, -79.1, -84.1, .3), (-3.9, -79.2, -84.0, .27), (-4.98, -79.5, -83.8, .2))], 'hull', caps=True)
        for z0, z1 in ((16.6, 29.6), (-3.1, 11.0), (-22.6, -8.7), (-44.6, -27.6)):
            R = []
            for z in [lerp(z0, z1, i/20) for i in range(21)]: t = min(1, (z-z0)/2.2, (z1-z)/2.6); y = -4.5; x = L.half(z, y)-.3; d = 1.45*max(.03, t); R.append([(s*x, y+.35, z), (s*(x+.3+.62*d), y-.62*d+.05, z), (s*(x+.3+.58*d), y-.62*d-.04, z), (s*(x-.2), y-.25, z)])
            K.loft(R, 'hull', caps=True)


def sides(out):
    F = P('Hull_Fittings'); F.crease = 34; out.append(F); al.P_ = F
    for s in S2:
        for z in (44.5, 41.5, 30.1, 26.2, 24.5, 17.0, 14.8, 8.2, 3.6, -1.6, -5.2, -8.0, -13.5, -18.6, -21.2, -24.5, -27.6, -30.4, -33.2, -36.2, -39.0, -44.4, -47.5, -57.0): al.scuttle(F, s, z, TOP(z)-.95, .17)
        for z in (52.0, 47.0, 38.0, 33.0, 21.0, -14.0, -35.6, -40.4, -42.6, -46.2, -51.8, -54.0, -56.8, -57.9, -60.4, -62.3): al.scuttle(F, s, z, 4.2 if z > 0 else 3.5, .17)
        h = lambda z, y, o=.02: (s*(L.half(z-.0, y)+o), y, z)                              # the anchor's pocket, dark in the flare of her bow
        q = [(89.9, 8.35), (88.9, 9.1), (87.9, 9.72), (86.9, 9.1), (85.9, 8.3), (88.0, 8.05)]; c = h(88.0, 8.8); R = [h(*a) for a in q]; F.add([c]+R, [(0, i+1, (i+1) % 6+1) for i in range(6)]+[(0, (i+1) % 6+1, i+1) for i in range(6)], 'black'); F.tube(R, .05, 6, 'grey', closed=True)
        al.one_anchor(F, s, 88.1, 8.75, .72)
        q = lambda y, z: (s*(L.half(z, y)+.012), y, z); F.tube([q(5.3, -52.6), q(5.3, -60.0), q(3.3, -60.0), q(3.3, -52.6)], .02, 4, 'dark', closed=True)                                          # the line of her side port
