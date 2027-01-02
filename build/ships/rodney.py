# Rodney (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. HMS Rodney as in 1944: nine 16-inch in three triples, all of them forward of her bridge,
twelve 6-inch in six twins, six single 4.7-inch, six eight-barrelled pom-poms and her single Oerlikons.

*Traced* (2 Jan 2027) off the owner's five pictures: all that stands on her deck, in rodney_up.py; her name is the owner's word.
*Measured* off her yard's own profile of her as fitted (Cammell Laird, 1928): where her turrets stand, her hull's length and
sheer. *Worked out*: her sections (rodney_lines.py). Her guns are her navy's (royalnavy.py). Everything in metres: z from her
middle, y from her waterline. Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
from rodney_lines import L, STATIONS, STERN, DR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import guns as light
import random
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, ov, shield
from kgv import dct, hacs4, starfish, ladder, capsule, raft_wall, raft_, panes, front, lobe, both, slab, X_

import rodney_up as UP_

K_ = Deck(L, .02); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on
SH = lambda z: MD(ME(z), z); FR_ = lambda z: L.f(z)
SD = UP_.SD          # her shelter deck

# ---- her mountings ------------------------------------------------------------------------------------------
UP_.on, UP_.ME = on, ME
KINDS = {**rn.KINDS, 'aa1': light.KINDS['aa1'], **UP_.guns(rn.KINDS)}
TT = [(42.1, 8.5), (22.65, 11.0), (-.6, 8.5)]
SX = [(12.6, -54.6, 8.55, 0), (11.65, -63.5, 9.98, 0), (10.1, -72.2, 8.45, pi)]
FO = [(7.75, -30.8, SD, 0), (7.75, -45.9, SD, pi), (3.15, -86.2, None, pi)]
PM = [(4.7, -42.5, 14.03, 0), (4.1, -73.9, 12.53, pi)]
SEATS = [('bl16', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('bl16t', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('bl16x', 'Turret_3', 0, TT[2][1], TT[2][0], 0),
         ('pom8', 'Pom_B', 0, TT[1][1]+2.98, TT[1][0]-3.3, 0), ('pom8', 'Pom_Q', 0, on(0, -99.2)+.1, -99.0, pi)]
OE = [(1.7, 67.4, None), (3.9, 65.2, None), (5.0, 62.6, None), (4.8, 60.2, None), (9.4, 17.3, None), (12.8, -12.6, None), (13.6, -36.6, None), (13.6, -41.8, None),
      (8.75, -40.0, SD), (4.3, -18.6, 12.26), (4.95, -22.7, 15.05), (5.7, -22.9, 18.5), (5.85, -28.9, 17.95), (5.25, -30.7, 17.95), (2.45, -68.6, 20.37), (7.6, -80.4, None), (7.6, -90.6, None), (5.2, -94.6, None)]
OX = [(.8, 2.3, .0), (-1.0, -1.2, -1.2), (-1.9, -4.9, -1.4), (3.5, -1.2, 1.3), (2.5, -6.2, 1.5)]                       # on the roof of X: across, ahead, the way each is left
for i, (x, z, a) in enumerate(OX): SEATS.append(('aa1', f'Oer_X_{i+1}', x, TT[2][1]+2.86, TT[2][0]+z, a))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, y, a) in enumerate(SX): SEATS.append(('bl6' if i < 2 else 'bl6r', f'Six_{s}{i+1}', sg*x, y, z, a))
    for i, (x, z, y, a) in enumerate(FO): SEATS.append(('ha47', f'Four_{s}{i+1}', sg*x, y+.06 if y else on(x, z)+.06, z, a))
    for i, (x, z, y, a) in enumerate(PM): SEATS.append(('pom8', f'Pom_{s}{i+1}', sg*x, y+.02, z, a))
    for i, (x, z, y) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1:02d}', sg*x, (y if y else on(x, z))+.03, z, sg*pi/2))
SEATS.sort(key=lambda s: s[1])

SHEET = {'main': ['bl16', 'bl16t', 'bl16x'], 'sec': ['bl6', 'bl6r'], 'sectrain': (-.35, 3.75), 'names': ['A', 'B', 'X'], 'on': {'Pom_B': 'B', **{f'Oer_X_{i+1}': 'X' for i in range(5)}}, 'aa': [
    ('ha47', '4.7" QF Mk VIII', 120, 3.6, 5200, 'ha', (-.087, 1.57), ['Her six single 4.7-inch, on open mountings: two a side on her shelter deck, two on her', 'quarterdeck.'], 'dp'),
    ('pom8', '2-pdr Mk VIII octuple', 40, .5, 3400, 'pompom', (-.17, 1.40), ['Her six eight-barrelled pom-poms: abreast her funnel, abaft her mainmast, one on her', 'quarterdeck and one on the roof of B turret, which rides round with it.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her forty-one single Oerlikons: along her forecastle, her waist and her quarterdeck, on the', 'balconies of her tower, before her mainmast, and five on the roof of X turret.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 18, -2), 6.2), 'bow': ((92, 34, 176), (0, 8, 26), 32), 'quarter': ((-96, 40, -180), (0, 8, -30), 32), 'port': ((330, 20, 0), (0, 12, 0), 42), 'stbd': ((-330, 20, 0), (0, 12, 0), 42), 'top': ((0, 340, 0), (0, 0, .01), 40),
         'brsd': ((46, 24, -8), (0, 19, -24), 42), 'brbk': ((-34, 38, -62), (0, 18, -28), 40), 'brfr': ((8, 20, 24), (0, 18, -20), 40), 'mid': ((46, 34, -44), (0, 11, -56), 46), 'mid2': ((-44, 32, -88), (0, 12, -58), 46), 'after': ((30, 26, -116), (0, 11, -80), 40),
         'fcsl': ((24, 24, 112), (0, 7, 74), 40), 'stern': ((32, 18, -146), (0, 5, -88), 34), 'under': ((40, -16, -140), (0, -4, -84), 40), 'fun': ((26, 32, -66), (0, 17, -46), 44), 'top_': ((20, 42, 2), (0, 28, -24), 34), 'tur': ((26, 24, 60), (0, 10, 24), 46)}
FACE_EACH = (4.5, 50, -84, 40, 20)
LAMPS = [(3.3, 18.2, -48.7, 1), (2.75, 18.37, -72.2, 1)]


def build():
    out = []; H = P('Hull'); H.crease = 40; out.append(H); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.02, paint=lambda z: 'wood' if z < 98 else 'deck')
    underwater(out); sides(out); forecastle(out); barbettes(out); quarterdeck(out)
    for f in (UP_.conning, UP_.shelter, UP_.tower, UP_.tops, UP_.funnels, UP_.boats, UP_.mainmast, UP_.after, UP_.quarter, UP_.crane, UP_.rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl16': 28, 'bl16t': 28, 'bl16x': 28, 'bl6': 28, 'bl6r': 28, 'ha47': 28, 'pom8': 30, 'aa1': 35})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT
    K_.screws(K, [(3.9*m, FR_(-60.0), 11.6, 4.7*m, FR_(-87.4), 13.2, ((FR_(-85.2), 1.9*m, 5.2*m),), 12.0)])
    rudder(K, [(-8.9, -92.5), (-6.6, -92.1), (-3.2, -92.0)], [(-8.9, -98.4), (-6.6, -99.5), (-2.9, -99.8)], .85, x=0); K.lathe([(.6, -4.4), (.6, -2.0)], 0, 0, -94.4, 'y', 22, 'hull'); bilge_keel(K, L, -36, 34, y=lambda z: -7.75+.0012*abs(z)**1.6, d=.9)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    "her side as the pictures have it: plain plate, two staggered rows of scuttles, the spars and ladders stowed along her deck's edge"
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-106.6, 107.0, i/160) for i in range(161)]; stem = lambda y: L.z(L.stem((y-L.base)/FT))
    F.tube([(0, y, stem(y)+.02) for y in [lerp(-8.2, SH(107)-.1, i/24) for i in range(25)]], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), SH(z)+.012, z) for z in zz], .055, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.05, z) for z in zz[2:-2]], 1, mat='grey', sq=(.06, .1))
        for z0, z1, n, d in ((-101, 92, 36, 1.3), (-96, 86, 33, 2.95)):
            for i in range(n):
                z = lerp(z0, z1, i/(n-1))+.7*math.sin(5.1*i); y = SH(z)-d; x = L.half(z, y); a = math.atan2(L.half(z-.6, y)-L.half(z+.6, y), 1.2); b = math.atan2(L.half(z, y+.3)-L.half(z, y-.3), .6); UP_.hole(F, T(sg*x, y, z) @ RY(sg*(pi/2-a)) @ RX(b) @ T(0, 0, .0), .19)
        for z0, z1 in ((43.0, 28.0), (-46.5, -61.0)):                                                     # a boat boom either end, lashed along her side
            F.tube([(sg*(L.half(z, SH(z)-.75)+.2), SH(z)-.75, z) for z in [lerp(z0, z1, i/8) for i in range(9)]], .12, 10, 'grey'); [F.cube(.4, .1, .14, sg*(L.half(z, SH(z)-.9)+.1), SH(z)-.92, z, 'grey') for z in (z0-1, (z0+z1)/2, z1+1)]
        z0, z1 = -79.6, -90.4; A_ = lambda z, o, h: (sg*(ME(z)+o), SH(z)+h, z); n = 24                       # her accommodation ladder, housed at her rail
        for o in (.1, .75): F.tube([A_(z, o, -.05) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], 1, mat='grey', sq=(.05, .2))
        for i in range(n*2): z = lerp(z0, z1, (i+.5)/(2*n)); F.beam(A_(z, .1, .0), A_(z, .75, .0), .04, .16, 'wood')
        F.tube([A_(z, .75, .55) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], .022, 5, 'rail'); [F.rod(A_(z, .75, 0), A_(z, .75, .55), .02, 5, 'rail') for z in [lerp(z0, z1, i/7) for i in range(8)]]; F.box(1.0, .07, 1.0, sg*(ME(z0)+.45), SH(z0), z0+.5, .02, 'grey')
        for z in ((94.8,) if sg > 0 else (94.8, 99.4)):                                                 # her anchors: one to port, two to starboard
            v = SH(z)-1.7; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
            with F.at(T(sg*(x+.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
                F.lathe([(.74, -.24), (.9, -.1), (.9, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.75, .2), .3, .28, 'dark'); F.box(1.9, .42, .36, 0, -1.82, .22, .06, 'dark')
                for q in (-1, 1): F.side([(.06, -1.76), (.42, -1.76), (.37, -.85), (.24, -.5), (.09, -.85)], .3, q*.74, mat='dark')
        # her torpedo tube's door, low in her bow
        with F.at(T(sg*(L.half(71.6, -5.2)+.02), -5.2, 71.6) @ RY(sg*1.32)): F.lathe([(.48, -.1), (.48, .05), (.4, .08), (0, .08)], 0, 0, 0, 'z', 24, 'hull'); F.ring(.44, .03, 0, 0, .06, 'z', 24, 5, 'hull')
    F.lathe([(.5, -.4), (.58, -.26), (.58, .26), (.5, .4), (.36, .32), (.36, -.32), (.5, -.4)], 0, SH(107)+.42, 107.2, 'z', 24, 'grey')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def breakwater(F, q, hh, sg, lean=.8):
    q = [(sg*a, b) for a, b in q]; top = lambda a, b: on(a, b)+hh; F.wall(q, lambda a, b: on(a, b)-.05, top, .05); F.tube([(a, top(a, b), b) for a, b in q], .05, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        l = math.dist((a, b), (c, d)); nx, nz = (d-b)/l, -(c-a)/l; s_ = -1 if nz > 0 else 1; k_ = max(1, int(l/1.3))
        for i in range(k_): t = (i+.5)/k_; x, z = lerp(a, c, t), lerp(b, d, t); F.beam((x, on(x, z)+hh*.92, z), (x+nx*s_*lean, on(x, z)+.02, z+nz*s_*lean), .05, .1, 'grey')


def winch_(F, x, z, yw):
    with F.at(T(x, on(x, z), z) @ RY(yw)):
        F.box(1.5, .14, 1.0, 0, .07, 0, .03, 'grey'); F.cyl(.26, .8, 0, .55, 0, 'x', 20, .03, 'grey'); [F.lathe([(0, -.03), (.38, -.03), (.38, .03), (0, .03)], e, .55, 0, 'x', 22, 'grey') for e in (-.4, .4)]; F.box(.4, .7, .6, .68, .45, 0, .05, 'grey'); F.lathe([(.14, 0), (.14, .2), (.28, .3), (.2, .36), (.26, .5), (0, .5)], -.6, .55, 0, '-x', 18, 'grey')
def drum_(F, x, z, l, ax, r=.45):
    b = on(x, z); F.cyl(r, l, x, b+r+.16, z, ax, 24, .12, 'grey'); [F.box(*((r*1.7, .24, .12) if ax == 'z' else (.12, .24, r*1.7)), x+(0 if ax == 'z' else e*l), b+.12, z+(e*l if ax == 'z' else 0), .02, 'grey') for e in (-.3, .3)]
def trunk_(F, x, z, w, l, h, raft):
    "a hatch's armoured head: sides drawn in, a flat top, a float lashed on it"
    b = on(x, z)-.05; o = lambda k, y: [(x-w/2*k, y, z-l/2*k), (x+w/2*k, y, z-l/2*k), (x+w/2*k, y, z+l/2*k-.25*(1-k)), (x-w/2*k, y, z+l/2*k-.25*(1-k))]
    F.loft([o(1, b)[::-1], o(.97, b+h*.55)[::-1], o(.8, b+h-.08)[::-1], o(.76, b+h)[::-1]], 'grey'); F.door(x, b+.1, z-l/2, 'z-', .66, 1.3); UP_.raft_(F, T(x, b+h-.2, z) @ RY(pi/2 if l < w else 0) @ RY(pi/2) @ RX(-pi/2), raft, 1.15)
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    # her three cables, two to starboard and one to port, from the hawse over their stoppers to the gypsies, a cast bonnet by each
    for sg, x0, z0, x1 in ((1, 3.4, 95.6, 1.6), (-1, 1.5, 98.4, 1.75), (-1, 3.6, 95.0, 3.75)):
        z1 = 78.2; n = 30; at = lambda t: (sg*lerp(x0, x1, t), lerp(z0, z1, t)); F.cable([(at(i/n)[0], on(2, at(i/n)[1])+.15, at(i/n)[1]) for i in range(n+1)], .125)
        F.lathe([(1.0, -.02), (1.05, .1), (.85, .22), (.6, .22), (.55, .02), (0, .02)], sg*(x0+.05), on(x0, z0+.8), z0+.8, 'y', 28, 'grey'); capstan(F, sg*x1, 76.9, .92); F.box(1.3, .07, 3.6, sg*x1, on(x1, 76)+.03, 76.1, .03, 'grey'); F.lathe([(.3, 0), (.3, .5), (.2, .6), (0, .6)], sg*x1, on(x1, 75), 75.0, 'y', 16, 'grey')
        for z in (90.4, 85.6): x, _ = at((z0-z)/(z0-z1)); F.box(.56, .36, 1.1, x, on(2.6, z)+.2, z, .04, 'grey'); F.beam((x, on(2.6, z)+.34, z), (x, on(2.6, z)+.74, z-.44), .09, .09, 'dark')
    for x, z in ((3.2, 81.0), (.25, 80.8), (-2.5, 80.6)): F.lathe([(.85, -.02), (.85, .08), (.62, .2), (.34, .75), (.26, 1.05), (.1, 1.16), (0, 1.17)], x, on(x, z), z, 'y', 26, 'grey')
    capstan(F, -.2, 83.2, .8); F.lathe([(.16, 0), (.16, .8), (.24, .85), (.24, 1.0), (0, 1.02)], 1.0, on(1, 82), 82.4, 'y', 14, 'grey')
    # the great breakwater with a hatch's head standing behind it to either hand, the low one before A, the one that runs out from B
    top = lambda h: lambda a, b: on(a, b)+h*min(1, .2+max(0, 10.2-abs(a))/3.0)
    for q, hh, ln in (([(-10.2, 66.1), (-7.2, 69.3), (-3.4, 73.2), (3.4, 73.2), (7.2, 69.3), (10.2, 66.1)], 1.35, .42), ):
        lo_, hi_ = [(x, on(x, z)-.04, z) for x, z in q], [(x*1.03, top(hh)(x, z), z+ln) for x, z in q]; n = len(q); f = [(i, i+1, n+i+1, n+i) for i in range(n-1)]
        [UP_.solid(F, [v for k in (i, i+1, n+i+1, n+i) for v in ((lo_+hi_)[k], ((lo_+hi_)[k][0], (lo_+hi_)[k][1], (lo_+hi_)[k][2]-.08))], [(0, 2, 4), (0, 4, 6), (1, 3, 5), (1, 5, 7), (0, 2, 3, 1), (2, 4, 5, 3), (4, 6, 7, 5), (6, 0, 1, 7)]) for i in range(n-1)]; F.tube([(x, y, z-.04) for x, y, z in hi_], .06, 7, 'grey')
        for a, b in zip(q, q[1:]):
            for t in (.15, .4, .65, .9): x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); F.side([(z-1.0, on(x, z)), (z-.02, on(x, z)), (z+ln*.8-.06, top(hh)(x, z)-.1)], .05, x, mat='grey')
    trunk_(F, -2.1, 71.0, 2.9, 2.7, 2.35, 2.2); trunk_(F, 4.9, 68.9, 2.7, 3.0, 1.9, 2.3)
    for sg in (1, -1): breakwater(F, [(8.0, 54.5), (4.8, 57.2), (0, 57.2)], .9, sg, .5); breakwater(F, [(15.0, 14.6), (5.0, 24.2)], .9, sg, .5)
    [drum_(F, x, 58.0, 1.7, 'x') for x in (-3.9, -2.0, 0, 2.0, 3.9)]; [drum_(F, 1.0, z, 1.3, 'z', .5) for z in (65.2, 63.7, 62.2)]
    for sg in (1, -1):
        [drum_(F, sg*9.9, z, 1.7, 'z') for z in (43.0, 41.0, 39.0)]; [F.tube([(sg*(7.5+.34*k), on(8, 40)+.34, z) for z in (46.4-.3*k, 34.4+.4*k)], .13, 10, 'grey') for k in (0, 1)]; [F.box(1.1, .2, .2, sg*7.7, on(8, z)+.1, z, .03, 'grey') for z in (44.5, 40.4, 36.0)]
        for x, z, a in ((7.9, 52.4, .3), (8.6, 33.2, .5), (8.0, 9.6, .4), (6.6, 31.0, 1.2)): winch_(F, sg*x, z, sg*a)
        for x, z, r, hh in ((6.3, 50.9, .4, 1.0), (7.5, 50.4, .34, .8), (4.0, 75.6, .34, .8), (8.9, 29.6, .36, .85), (6.6, 12.8, .4, 1.0), (7.5, 11.8, .34, .8), (9.7, 7.4, .36, .9), (9.9, 5.2, .36, .9), (10.4, 2.6, .36, .9), (9.5, -1.6, .42, 1.2), (8.4, -9.6, .36, .9), (9.4, -10.4, .36, .9), (11.4, 20.6, .36, .9), (2.2, 101.6, .28, .7), (1.2, 103.4, .26, .7)): mushroom(F, sg*x, on(x, z), z, r*.9, hh)
        for x, z in ((7.4, 48.2), (9.4, 26.6), (8.6, 14.4)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        for x, z, w, l in ((6.9, 8.0, .9, 1.5), (10.8, 6.0, .8, 1.3), (10.6, 30.4, .8, 1.4)): F.box(w, .5, l, sg*x, on(x, z)+.25, z, .06, 'grey'); F.box(w+.08, .07, l+.08, sg*x, on(x, z)+.52, z, .02, 'grey')
        hosereel(F, sg*6.6, on(6.6, 31.9), 29.4, sg*.4, .34, .5)
        # round ready-use canisters by X turret, upright, tall ones by the conning tower's foot
        for x, z in ((3.9, -11.4), (4.8, -12.2)): F.lathe([(.5, 0), (.5, 2.9), (.58, 2.95), (.58, 3.1), (0, 3.15)], sg*x, on(x, z), z, 'y', 26, 'grey')
    hatch(F, 0, on(0, 88.4), 88.4, 1.1, 1.5); hatch(F, 1.2, on(1, 92), 92.6, .9, 1.2); F.box(1.6, .3, .8, 1.4, on(1, 86.8)+.15, 87.0, .05, 'grey')
    a, b = 105.6, on(0, 105.6); F.tube([(0, b, a), (0, b+7.6, a+.45)], .06, 8, 'grey'); [F.rod((q*.45, b, a-1.0), (0, b+1.6, a+.1), .04, 6, 'grey') for q in (1, -1)]; F.lathe([(.1, 0), (.1, .22), (0, .25)], 0, b+7.6, a+.45, 'y', 12, 'grey')
    K_.gear(F, [FR_(z) for z in (103.0, 92.4, 78, 58, 38, 4)], [FR_(z) for z in (99.4, 73.2, 41.0, 10.0)])
    zz = [lerp(-20.0, 105.6, i/80) for i in range(81)]
    for sg in (1, -1): rails(F, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, closed=False, every=2.4)


# ---- the rings under her turrets ----------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 6.05
    for z, y1 in TT:
        b = on(0, z); y = y1-.21; A.lathe([(R, b-.4), (R, y-.1), (R+.04, y-.08), (R+.04, y-.02), (R-.1, y), (0, y)], 0, 0, z, 'y', 88, 'grey'); A.lathe([(R+.06, b-.3), (R+.06, b+.26), (R, b+.28)], 0, 0, z, 'y', 88, 'dark')
        for k in range(8): a = 2*pi*(k+.5)/8; A.beam(((R+.004)*math.cos(a), b, z+(R+.004)*math.sin(a)), ((R+.004)*math.cos(a), y-.1, z+(R+.004)*math.sin(a)), .16, .02, 'grey')
        with A.at(T(0, 0, z)):
            for s in (1, -1):
                if y1-b > 3:
                    for a, r_, t_ in ((.28, .16, 1), (.62, .1, 1), (.7, .1, 1), (.95, .1, 1), (1.03, .22, 1), (1.18, .32, .6), (1.72, .14, 1), (1.8, .14, 1), (1.88, .26, .8), (2.4, .16, 1), (2.7, .24, .7)): A.cyl(r_, y1-b-.35*t_, s*(R+r_*.5)*math.sin(a), (b+y1-.35*t_)/2, (R+r_*.5)*math.cos(a), 'y', 16, .04, 'grey')
                    A.push(RY(s*1.6)); A.rungs(0, b+.3, y1-.5, R, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*2.2)); A.door(0, b+.22, R-.02, 'z+', .68, 1.55); A.pop(); A.ring(R+.02, .026, 0, lerp(b, y1, .55), 0, 'y', 80, 4, 'grey')
                for a, h in ((.8, .55), (2.3, .55)): r = R+1.2; A.lathe([(.2, 0), (.2, .3), (.34, .33), (.34, .46), (.2, .52), (0, .54)], s*r*math.sin(a), on(r*math.sin(a), z), r*math.cos(a), 'y', 18, 'grey')


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for x, z, y, _ in SX:                                                       # the rings under her 6-inch turrets
        for sg in (1, -1): b = on(x, z); Q.lathe([(2.5, b-.2), (2.5, y-.22), (2.54, y-.2), (2.54, y-.14), (0, y-.14)], sg*x, 0, z, 'y', 60, 'grey'); Q.lathe([(2.54, b-.2), (2.54, b+.16), (2.5, b+.18)], sg*x, 0, z, 'y', 60, 'dark'); (Q.push(T(sg*x, 0, z) @ RY(sg*pi/2)), Q.rungs(0, b+.3, y-.3, 2.5, 'z+', .4, .32, .1), Q.pop()) if y-b > 1.5 else None
    for sg in (1, -1):                                                         # two cages of smoke floats at her after rail
        x, z = ME(-97.0)-.35, -97.0; b = on(x, z)
        with Q.at(T(sg*x, b+.12, z)):
            [Q.ring(.62, .03, 0, y, 0, 'y', 20, 5, 'grey') for y in (0, .55, 1.1)]; [Q.rod((.62*math.cos(a), 0, .62*math.sin(a)), (.62*math.cos(a), 1.1, .62*math.sin(a)), .025, 5, 'grey') for a in [2*pi*k/8 for k in range(8)]]
            [Q.cyl(.2, .9, .3*math.cos(a), .5, .3*math.sin(a), 'y', 14, .05, 'canvas') for a in [pi/4+pi/2*k for k in range(4)]]; Q.lathe([(.66, -.14), (.66, .0), (0, 0)], ax='y', seg=20, mat='grey')
    Q.lathe([(1.7, -.1), (1.7, .09), (0, .09)], 0, on(0, -99.0), -99.0, 'y', 52, 'grey')
    for sg in (1, -1):
        for x, z, r, h in ((12.6, -18.0, .36, .85), (13.8, -29.6, .36, .85), (13.4, -47.4, .36, .8), (14.3, -57.6, .34, .7), (13.4, -67.4, .34, .7), (8.8, -83.6, .36, .85), (7.4, -92.4, .36, .85), (1.4, -92.6, .34, .8), (2.0, -104.2, .28, .75)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z, a in ((11.4, -21.6 if sg < 0 else -19.4, 0), (12.0, -44.6, 0), (9.6, -81.2, sg*.5), (4.4, -92.6, 0)): ready_box(Q, sg*x, on(x, z), z, 1.2, .9, .55, a)
        for x, z in ((11.6, -38.2), (10.4, -83.8+.0), (3.6, -91.9)): hatch(Q, sg*x, on(x, z), z, 1.0, 1.5)
        x, z = sg*(ME(-91)-.7), -91.0; v = on(7, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.9, v+3.3, z), (x+sg*1.4, v+3.2, z)], .085, 9, 'grey')
        hosereel(Q, sg*13.6, on(13.6, -44.2), -44.2, sg*pi/2, .34, .5); cable_drum(Q, sg*6.4, on(6.4, -90.6), -90.6, 0, .6, .9) if False else None; paravane_(Q, sg*(ME(-32)-1.4), on(14, -31)+.62, -30.6, 0.0) if False else None
    capstan(Q, 0, -91.0+1.0, .8); a, b = -105.2, on(0, -105.2); e = .78; Q.tube([(e, b, a), (e, b+8.0, a-.5)], .065, 8, 'grey'); [Q.rod((x, b, a+z), (e, b+2.9, a-.2), .03, 5, 'grey') for x, z in ((.61, 1.3), (1.1, .6))]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], e, b+8.0, a-.5, 'y', 12, 'grey')
    K_.gear(Q, [FR_(z) for z in (-103.4, -94, -78, -50, -28)], [FR_(z) for z in (-101.6, -84.6, -46.4)])
    zz = [lerp(-106.0, -20.0, i/60) for i in range(61)]
    for sg in (1, -1): rails(Q, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(-77.4), -77.4, .9)])


# ---- what other ships of her navy take from her file ---------------------------------------------------------------------------------------------------
def grown(o, d):
    """The outline a plate's breadth further out."""
    n = len(o); r = []
    for i, (x, z) in enumerate(o):
        ns = [];
        for a, b in ((o[i-1], o[i]) if i else ((0, z), (x, z)), (o[i], o[i+1]) if i < n-1 else ((x, z), (0, z))): l = math.dist(a, b); ns.append(((b[1]-a[1])/l, -(b[0]-a[0])/l))
        (a, b), (c, e) = ns; k = 1+a*c+b*e; r.append((x+d*(a+c)/k, z+d*(b+e)/k))
    return r


def lamp18(p, x, y, z, yaw):
    """An eighteen-inch signalling projector on its post."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.24, 0), (.24, .05), (.08, .1), (.07, .95), (0, .95)], ax='y', seg=16, mat='grey'); p.side([(-.06, .9), (.06, .9), (.06, 1.0), (-.06, 1.0)], .56, 0, mat='grey'); [p.beam((q*.27, .95, 0), (q*.27, 1.35, 0), .04, .06, 'grey') for q in (1, -1)]
        p.lathe([(0, -.26), (.2, -.24), (.25, -.16), (.25, .2), (.27, .21), (.27, .25), (.22, .25), (.22, .2), (0, .2)], 0, 1.32, 0, 'z', 24, 'grey'); p.lathe([(.22, .215), (0, .215)], 0, 1.32, 0, 'z', 24, 'glass'); [p.cube(.4, .02, .02, 0, 1.32+e, .235, 'dark') for e in (-.12, 0, .12)]


def aerial(B, zt, v=47.6):
    """The frame of an air warning set on her masthead: two rows of dipoles on a cross."""
    for e in (-.9, .9): B.rod((-.85, v+e, zt), (.85, v+e, zt), .028, 5, 'dark'); [B.rod((x, v+e, zt-.55), (x, v+e, zt+.75), .016, 4, 'dark') for x in (-.8, 0, .8)]
    [B.rod((x, v-.9, zt), (x, v+.9, zt), .022, 5, 'dark') for x in (-.8, .8)]
