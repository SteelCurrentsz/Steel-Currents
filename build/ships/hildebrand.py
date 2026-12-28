"""Steel Currents: Naval Battles. KMS Hildebrand, a large cruiser of the Kriegsmarine's last plans that was never laid
down: a battleship's eight 38 cm on a cruiser's hull, sixteen 12.8 cm in eight twins, four tubes behind either side.

She has no photographs. What the game has always given her is kept: her length, where her guns stand and the shape she
shows against the sky. She is the Hagen's younger sister: the long houses under her funnels, her catapult, cranes,
boats, after house and mast are drawn by hagen.py and raiders.py, set on this lower, narrower hull; her tower is the
Hipper class's (hipper.py). Her bridge is her own, a pointed block in three steps with the tower on its back.
*Worked out*: her decks, stands and tubs, and what is on them. Metres: z from her middle, y from her waterline. Her big
searchlights are the game's own (shared/lampSeats.js), and so is her catapult's car."""
from common import *
from hildebrand_lines import L, STATIONS, STERN, M as FEET, F as FR
from parts import bilge_keel, rudder
from usn_battleship import side, light_shield
from decks import Deck
from kriegsmarine import *
import random
import kriegsmarine as km
import bismarck as bk
from bismarck import fit, footband, knees, platform, shield, wall_at
import kurfurst as kf, beowulf as bw, frithjof as fj, scharnhorst as sh, hipper, hagen as hg
from hipper import raft, X_, nightsight
from raiders import *
from beowulf import tub, lifebuoy_

CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
LAMPS = []; D1, D2, D3, D4 = 6.9, 11.9, 14.3, 16.7                                    # superstructure deck, the gallery round her bridge, the deck over it, the top of her bridge house
DY, ZF, ZA = -1.9, 4.4, 6.9                                                            # how the Hagen's fore and after halves are set on her
TWZ, TWY = -7.6, 2.0                                                                   # the Hipper's tower
CZ, CY = -12.0, 5.05                                                                   # her catapult
RF = hg.D3+DY; RA = hg.D2+DY; FP = hg.FP+DY                                            # the long houses' roofs, the after house's, her fore funnel's platform

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(62.4, 6.2), (45.5, 9.55), (-52.8, 9.3), (-69.4, 5.75)]
S12 = [(11.1, 17.8, None, 0), (11.1, 8.6, 6.9, 0), (10.2, -35.1, 6.8, pi), (9.6, -43.9, None, pi)]
S55 = [(7.6, 12.6, RF), (6.4, -25.5, RF)]
S37 = [(5.1, 25.6, D3, 1.2)]
S30 = [(9.6, 44.2, None, .6), (9.9, 34.6, None, .8), (10.6, 27.6, None, pi/2), (5.4, 36.4, D1, .8), (6.75, 22.0, D2, pi/2), (3.3, -41.5, RA, 2.3)]
S20 = [(2.6, .8, FP, 2.4), (3.0, -82.6, None, 2.6)]
SEATS = [('t38c34a', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t38c34f', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t38c34f', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('t38c34', 'Turret_4', 0, TT[3][1], TT[3][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, v, a) in enumerate(S12): SEATS.append(('dp128', f'Five_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.4, z, a))
    for i, (x, z, v) in enumerate(S55): SEATS.append(('aa55', f'Flak55_{s}{i+1}', sg*x, v+.06, z, sg*pi/2))
    for i, (x, z, v, a) in enumerate(S37): SEATS.append(('aa37m', f'Flak37_{s}{i+1}', sg*x, v+.06, z, sg*a))
    for i, (x, z, v, a) in enumerate(S30): SEATS.append(('aa30q', f'Flak30_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.06, z, sg*a))
    for i, (x, z, v, a) in enumerate(S20): SEATS.append(('aa20q', f'Vierling_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.06, z, sg*a))
SHEET = {'main': ['t38c34a', 't38c34f', 't38c34'], 'sec': ['dp128'], 'names': ['Anton', 'Bruno', 'Caesar', 'Dora'], 'aa': [
    ('aa55', '5.5 cm Gerät 58 twin', 55, 1.2, 5500, 'aa55', (-.17, 1.57), ['Her 5.5 cm twins: two a side on her long houses. (Two more ride on the roofs of Bruno and Caesar', 'and are drawn with them.)'], 'dp'),
    ('aa37m', '3.7 cm Flak M42 twin', 37, .6, 3500, 'aa37', (-.17, 1.57), ['A 3.7 cm twin on either shoulder of her bridge.']),
    ('aa30q', '3 cm Flak 103/38', 30, .25, 2800, 'aa30', (-.17, 1.57), ['Twelve fourfold 3 cm, from abreast Bruno to her after house.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .12, 2000, 'aa20q', (-.17, 1.57), ['And four fourfold 2 cm, abaft her fore funnel and on her quarterdeck.'])]}
VIEWS = {**hg.VIEWS, 'bridge': ((40, 28, 74), (0, 13, 22), 38), 'low': ((36, 15, 60), (0, 10, 24), 40), 'towr': ((26, 38, 50), (0, 23, 18), 34), 'towr2': ((-28, 36, -10), (0, 22, 16), 38), 'mid': ((52, 28, 26), (0, 9, 0), 46), 'after': ((36, 28, -78), (0, 9, -38), 40), 'step': ((30, 20, -98), (0, 7, -58), 44)}


def hers(): bk.on = hipper.on = on; [setattr(m, k, v) for m in (bw, fj, sh, hg) for k, v in (('L', L), ('K_', K_), ('MD', MD), ('ME', ME), ('on', on), ('FR', FR), ('FEET', FEET), ('LAMPS', LAMPS)) if hasattr(m, k)]
def back():
    import importlib
    for m in (sh, bw, kf, fj, hipper, hg): importlib.reload(m)


def build():
    hers(); LAMPS.clear(); out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, camber=CAM, across=12, paint=lambda z: 'wood' if z < 109 else 'deck'); H.crease = 40; out.append(H)
    F = lambda mods, fn, dz, dy=0.0, cut=(): shifted(out, mods, fn, L, CAM, dz, dy, cut)
    underwater(out); bw.sides(out); port_lids(out); F((bw, bk), bw.forecastle, 6.4); barbettes(out); deck_one(out); bridge(out); bridge_top(out); F((hipper, bk), hipper.tower_, TWZ, TWY)
    fore, aft = (lambda fn: F((hg, bk, hipper), fn, ZF, DY)), (lambda fn: F((hg, bk, hipper), fn, ZA, DY))
    fore(lambda o: hg.long_house(o, True)); fore(hg.funnel_fore); aft(hg.cranes_); aft(lambda o: hg.long_house(o, False)); LAMPS.extend(aft(hg.funnel_after)); aft(hg.after_house); aft(hg.mainmast)
    LAMPS.append((0, FP+.02, 14.1, 0)) if False else None
    waist_(out); stands(out); waist(out); F((fj, bk), fj.quarterdeck, -6.2); after_deck(out); rigging(out); back()
    return out, stand(out, SEATS, KINDS, crease_by={'t38c34f': 28, 't38c34': 28, 't38c34a': 28, 'dp128': 28})


# ---- below her waterline, and her tubes' ports over it -------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(5.49*m, FR(-72), 2.4*m, 5.49*m, FR(-95.9), 2.2*m, ((FR(-93.6), 2.4*m, 5.6*m),), 10.0)])
    Y = -6.83; K.tube([Vector((0, Y, -84.0)), Vector((0, Y, -106.9))], .26, 18, 'hull'); K.lathe([(.92, 0), (.9, 4.0), (.76, 8.4), (.5, 12.4), (0, 12.4)], 0, Y, -91.6, '-z', 26, 'hull'); R = []
    for z in [lerp(-84, -103.6, i/18) for i in range(19)]: t = (z+84)/-19.6; w = .5*max(0, 1-t)**.6+.07; h = L.y(L.foot(FR(z)))+.3; b = min(Y, h-.05); R.append([(w, b, z), (w*1.2, h, z), (-w*1.2, h, z), (-w, b, z)])
    K.loft(R, 'hull')
    rudder(K, [(-7.4, -109.8), (-5.2, -109.4), (-2.8, -109.1)], [(-7.4, -113.0), (-5.2, -113.6), (-2.8, -113.8)], .95, x=0); K.lathe([(.5, -3.4), (.5, -1.8)], 0, 0, -110.6, 'y', 20, 'hull')
    for s in (1, -1): rudder(K, [(-6.8, -99.9), (-5.0, -99.6), (-2.9, -99.5)], [(-6.8, -102.8), (-5.0, -103.2), (-2.9, -103.4)], .8, x=s*4.6); K.lathe([(.44, -3.6), (.44, -1.6)], s*4.6, 0, -101.0, 'y', 20, 'hull')
    bilge_keel(K, L, -38, 36, y=lambda z: -7.9+.0011*abs(z)**1.7, d=.8)


def port_lids(out):
    """The four lids in either side her tubes fire through, a row in a stiffened frame, each on its hinge over an eyebrow."""
    A = P('Tube_Ports'); out.append(A); y, z0 = 2.9, 2.6
    for sg in (1, -1):
        for i in range(4):
            z = z0-1.02+.68*i; x = L.half(z, y)
            with A.at(T(sg*(x-.01), y, z) @ RY(sg*pi/2)):
                A.lathe([(.33, -.05), (.33, .05), (.29, .07), (.29, .035), (.27, .035), (.26, .06), (.1, .1), (0, .1)], ax='z', seg=28, mat='grey'); [A.lathe([(.02, .05), (0, .075)], .305*math.cos(t), .305*math.sin(t), 0, 'z', 5, 'grey') for t in [2*pi*k/10 for k in range(10)]]; A.cube(.1, .2, .07, 0, .36, .05, 'grey'); A.cyl(.035, .3, 0, .42, .07, 'x', 8, .005, 'grey')
        q = [(z0-1.55, y-.62), (z0+1.55, y-.62), (z0+1.55, y+.66), (z0-1.55, y+.66)]; A.tube([(sg*(L.half(z, v)+.015), v, z) for z, v in q], .045, 6, 'grey', closed=True); A.tube([(sg*(L.half(z, y+.78)+.05), y+.78+.08*math.sin(pi*(z-z0+1.6)/3.2), z) for z in [lerp(z0-1.6, z0+1.6, k/10) for k in range(11)]], .04, 6, 'grey')


def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for i, (z, y1) in enumerate(TT):
        K_.barbette(A, FR(z), y1-.3, 5.0, 5.06); fd = 1 if z > 0 else -1
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            if i in (1, 2):
                b = D1 if i == 1 else on(4, z)
                for s in (1, -1):
                    for a in (.36, .74, 1.12): trunk(A, 5.0, b-.1, y1-.6, s*a, 1.0, .45)
                    A.push(RY(s*1.5)); A.rungs(0, b+.3, y1-.5, 5.0, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*2.2)); A.port(0, y1-1.7, 5.0, 'z+', .17); A.pop()
                A.ring(5.04, .03, 0, y1-1.2, 0, 'y', 64, 4, 'grey')
        if i != 1: A.lathe([(5.12, on(5.1, z)-.3), (5.12, on(5.1, z)+.3), (5.07, on(5.1, z)+.3)], 0, 0, z, 'y', 64, 'dark'); [ready_box(A, s*4.6, on(4.6, z+fd*7.2), z+fd*7.2, 1.3, .8, .6, 0) for s in (1, -1)] if i != 2 else None


# ---- the low deck round Bruno and her bridge, the low deck aft ------------------------------------------------------------
F1 = [(6.35, 6.8), (6.35, 48.6), (4.6, 50.4), (3.5, 52.4), (0, 52.9)]
A1 = [(3.4, -47.4), (5.6, -45.2), (5.6, -34.0), (4.95, -32.0), (4.95, -26.9)]
def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); rl = lambda sg, q, v, **k: lines_on(A, [(sg*x, z) for x, z in q], v, **k)
    H = mirror(F1); A.prism(H, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .05, 5, 'dark', closed=True); footband(A, H, on); deck_plate(A, mirror([(6.55, 28.0), (6.55, 48.7), (4.75, 50.55), (3.6, 52.6), (0, 53.1)]), D1, .1, 'wood')
    fit(A, F1, on, D1-.1, [(0, .06, 's'), (0, .12, 'd'), (0, .19, 's'), (0, .25, 's'), (0, .31, 'g'), (0, .37, 's'), (0, .43, 'd'), (0, .49, 's'), (0, .55, 's'), (0, .6, 'g'), (0, .66, 's'), (0, .72, 'w'), (0, .78, 's'), (0, .84, 'd'), (0, .9, 's'), (0, .96, 'h'), (1, .5, 's'), (2, .5, 's'), (3, .25, 'g'), (3, .7, 's')])
    H = mirror(A1); A.prism(H, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .05, 5, 'dark', closed=True); footband(A, H, on); deck_plate(A, mirror([(3.5, -47.6), (5.8, -45.3), (5.8, -34.0), (5.15, -32.0), (5.15, -26.9)]), D1, .1, 'wood')
    fit(A, A1, on, D1-.1, [(0, .5, 's'), (1, .08, 's'), (1, .2, 'd'), (1, .34, 's'), (1, .48, 'g'), (1, .62, 's'), (1, .76, 'd'), (1, .9, 's'), (3, .3, 's'), (3, .7, 's')])
    for sg in (1, -1):
        rl(sg, [(6.45, 28.2), (6.45, 38.8)], D1, every=1.7); light_shield(A, side([(6.45, 39.0), (6.45, 48.5), (4.7, 50.4), (3.55, 52.45), (.03, 52.95)], sg), lambda a, b: D1, .62); rl(sg, [(5.1, -27.0), (5.1, -32.0), (5.72, -34.1), (5.72, -45.2), (3.6, -47.4)], D1, every=1.7)
        A.stairs((sg*7.0, on(7.0, 41.4), 41.4), (sg*7.0, D1, 38.9), .72); deck_plate(A, side([(6.3, 37.8), (7.45, 37.8), (7.45, 38.95), (6.3, 38.95)], sg), D1-.003, .09); rl(sg, [(7.4, 38.8), (7.4, 37.85), (6.5, 37.85)], D1, every=1.0)
        A.stairs((sg*6.3, on(6.3, -45.0), -45.0), (sg*6.3, D1, -42.5), .72); deck_plate(A, side([(5.6, -42.55), (6.75, -42.55), (6.75, -41.4), (5.6, -41.4)], sg), D1-.003, .09)
        for x, z, h in ((5.8, 32.0, .95), (5.5, 45.6, .9), (4.2, 50.8, .8), (5.2, -36.2, .85), (4.9, -43.4, .9)): mushroom(A, sg*x, D1, z, .27, h)
        for x, z, a in ((5.9, 41.0, sg*pi/2), (5.9, 42.8, sg*pi/2), (2.4, 51.6, 0), (5.1, -40.6, sg*pi/2), (4.55, -28.6, sg*pi/2)): ready_box(A, sg*x, D1, z, 1.15, .85, .52, a)
        cowl(A, sg*5.8, D1, 33.6, sg*1.2, .28, 1.55); cowl(A, sg*4.9, D1, -38.4, sg*2.2, .28, 1.55); hosereel(A, sg*5.9, D1, 30.4, sg*pi/2, .36, .56); cable_drum(A, sg*4.5, D1, -45.4, 0.0, .5, .8)


# ---- her bridge: a pointed block in three steps ---------------------------------------------------------------------------------
BL = [(6.35, 13.9), (6.35, 29.6), (3.2, 34.5), (1.1, 35.1), (0, 35.12)]
BU = [(4.3, 14.0), (4.3, 23.2), (5.6, 24.6), (5.6, 29.4), (3.5, 32.7), (1.3, 33.6), (0, 33.65)]
OB = [(4.5, 14.0), (4.5, 21.4), (6.9, 23.6), (6.9, 27.6), (6.1, 29.7), (3.8, 33.4), (1.45, 34.4), (0, 34.45)]
TH = [(2.7, 22.4), (3.0, 23.4), (3.0, 28.0), (2.2, 30.0), (.9, 31.2), (0, 31.4)]
def lit(B, y, o, rows, w=.72, h=.8):
    """A row of her bridge's lights along the walls of `o`: (wall, how many)."""
    for i, n in rows:
        for k in range(n):
            for sg in (1, -1):
                t = (k+.5)/n if i != len(o)-2 else .5
                with B.at(wall_at(B, y, o, i, t, sg)):
                    B.box(w+.16, h+.18, .06, 0, 0, .01, .02, 'grey'); B.cube(w, h, .03, 0, 0, .035, 'glass'); B.cube(w+.26, .045, .24, 0, h*.62, .12, 'grey'); [B.lathe([(.022, 0), (0, .024)], e*(w/2+.04), c*(h/2+.045), .04, 'z', 5, 'grey') for e in (-1, 1) for c in (-1, 1)]
                    B.cube(w, .03, .03, 0, .02, .055, 'grey') if k % 2 else B.lathe([(.2, .05), (.175, .068), (0, .068)], 0, .02, 0, 'z', 18, 'glass')


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; m = mirror(BL); B.prism(m, D1-.01, D2-.06, 'grey', bottom=False, top=False); footband(B, m, D1); B.tube([(x*1.003, D1+.05, z) for x, z in m], .045, 5, 'dark', closed=True); [B.tube([(x*1.003, v, z) for x, z in m], .035, 4, 'grey', closed=True) for v in (9.35,)]
    fit(B, BL, D1, 9.3, [(0, .5, 's'), (0, .6, 'g'), (0, .7, 's'), (0, .8, 'd'), (0, .9, 's'), (0, .96, 'l'), (1, .1, 's'), (1, .28, 'd'), (1, .48, 's'), (1, .66, 'g'), (1, .86, 's'), (2, .3, 's'), (2, .75, 's')]); fit(B, BL, 9.35, D2-.1, [(0, .06, 's'), (0, .18, 'd'), (0, .3, 's'), (0, .42, 'g'), (0, .54, 's'), (0, .66, 's'), (0, .78, 'G'), (0, .92, 's'), (1, .1, 's'), (1, .3, 's'), (1, .5, 'G'), (1, .7, 's'), (1, .9, 's'), (2, .25, 's'), (2, .7, 's')])
    deck_plate(B, mirror([(6.7, 13.9), (6.7, 29.75), (3.4, 34.8), (1.15, 35.42), (0, 35.44)]), D2, .1, 'wood')
    u = mirror(BU); B.prism(u, D2-.01, D3-.08, 'grey', bottom=False, top=False); footband(B, u, D2); B.tube([(x*1.003, D2+.05, z) for x, z in u], .04, 5, 'dark', closed=True); [B.tube([(x*1.004, v, z) for x, z in u], 1, mat='grey', sq=(.05, .13), closed=True) for v in (D2+.9, D2+2.05)]
    fit(B, BU, D2, D3-.15, [(0, .1, 's'), (0, .28, 'd'), (0, .46, 's'), (0, .64, 'g'), (0, .84, 's'), (2, .2, 'd')]); lit(B, D2+1.46, BU, ((3, 4), (4, 2), (5, 1))); lit(B, D2+1.46, [(0, 0), (0, 0), (5.6, 26.2), (5.6, 29.4), (0, 0)], ((2, 3),))
    for sg in (1, -1):
        s = side([(6.62, 16.0), (6.62, 29.7), (3.35, 34.72), (1.12, 35.33), (.03, 35.36)], sg); shield(B, s, D2-.12, D2+.7, every=1.15); lines_on(B, [(sg*6.6, 14.0), (sg*6.6, 15.9)], D2, every=1.5); [bracket(B, (sg*6.35, z), (sg*6.65, z), D2-.1, .5, .05) for z in [lerp(15.2, 28.6, k/7) for k in range(8)]]
        for x, z, a in ((6.15, 28.6, 1.4), (4.6, 32.3, .9), (2.3, 34.6, .4)): target_post(B, sg*x, D2, z, sg*a)
        for x, z in ((6.1, 26.6), (5.1, 17.2)): ready_box(B, sg*x, D2, z, .8, .7, .4, sg*pi/2)
        x, z = S30[4][:2]; o = side([(6.5, z-2.3), (7.4, z-2.1), (8.6, z-1.2), (8.75, z), (8.6, z+1.2), (7.4, z+2.1), (6.5, z+2.3)], sg); deck_plate(B, o, D2+.004, .1, 'grey'); shield(B, o, D2-.12, D2+1.0, every=.95); B.lathe([(1.1, -.02), (1.1, .06), (0, .06)], sg*x, D2, z, 'y', 32, 'grey'); [bracket(B, (sg*6.35, z+e), (sg*8.4, z+e), D2-.1, 1.6, .06) for e in (-1.2, 0, 1.2)]
        B.rungs(sg*6.35, D1+.3, D2+.2, 19.0, X_(sg), .42, .33, .13); x, z = S30[3][:2]; tub(B, sg*x, z, 1.95, D1, 1.0, open_=sg*-pi/2); B.lathe([(1.1, -.02), (1.1, .06), (0, .06)], sg*x, D1, z, 'y', 32, 'grey')
        lifebuoy_(B, sg*6.68, D2+.4, 18.2, sg)
    B.rungs(0, D1+.4, D2-.1, 35.13, 'z+', .42, .33, .12)


def bridge_top(out):
    B = P('Bridge_Top'); out.append(B); B.crease = 24; deck_plate(B, mirror(OB), D3, .11, 'wood'); f = OB[2:]+[(-a, b) for a, b in OB[2:-1][::-1]]; shield(B, side(OB[1:-1]+[(.03, 34.45)], 1), D3-.14, D3+1.15, every=1.1); shield(B, side(OB[1:-1]+[(.03, 34.45)], -1), D3-.14, D3+1.15, every=1.1); windscreen(B, [(a, b) for a, b in f if b > 27], D3+1.15, .18, .3)
    for sg in (1, -1):
        for z in (25.0, 26.8, 28.6): bracket(B, (sg*5.6, z), (sg*6.75, z), D3-.12, .9, .06)
        lines_on(B, [(sg*4.45, 14.1), (sg*4.45, 21.2)], D3, every=1.5); x, z = S37[0][:2]; B.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, D3, z, 'y', 32, 'grey')
    # the house on it: her admiral's bridge, its lights right round, the fore rangefinder on its roof
    h = mirror(TH); B.prism(h, D3-.01, D4-.06, 'grey', bottom=False, top=False); footband(B, h, D3); [B.tube([(x*1.004, v, z) for x, z in h], .03, 5, 'grey', closed=True) for v in (D3+.95, D4-.35)]; fit(B, TH, D3, D4-.1, [(1, .2, 'd'), (1, .45, 's')]); lit(B, D3+1.5, TH, ((2, 2), (3, 2), (4, 1)), .6, .66); lit(B, D3+1.5, [(0, 0), (3.0, 25.8), (3.0, 28.0), (0, 0)], ((1, 2),), .6, .66)
    deck_plate(B, mirror([(2.9, 22.2), (3.25, 23.3), (3.25, 28.1), (2.4, 30.25), (1.0, 31.5), (0, 31.75)]), D4, .1); [lines_on(B, [(sg*2.8, 22.4), (sg*3.15, 23.4), (sg*3.15, 28.0), (sg*2.33, 30.15), (sg*.95, 31.4)], D4, h=.95, every=1.1) for sg in (1, -1)]
    B.lathe([(1.75, 0), (1.62, .1), (1.62, .45), (0, .45)], 0, D4-.02, 26.0, 'y', 44, 'grey'); cupola(B, 0, D4+.38, 26.0, 4.0, True)
    for sg in (1, -1):
        for x, z, a in ((5.6, 29.4, 1.2), (3.6, 32.4, .7)): target_post(B, sg*x, D3, z, sg*a)
        pelorus(B, sg*4.6, D3, 30.4); nightsight(B, sg*6.0, D3, 28.2, sg) if False else None; voicepipes(B, sg*1.1, D3, 33.9, pi-sg*.3, 3); stand_box(B, sg*2.6, D3, 33.2, pi-sg*.6, 0); duckboard(B, sg*1.4, D3, 32.6, 1.6, .7); duckboard(B, sg*4.6, D3, 28.6, .9, 1.6); lookout(B, sg*5.0, D3, 30.9, sg*.8); mushroom(B, sg*2.2, D4, 29.0, .2, .5); mushroom(B, sg*3.9, D3, 16.4, .24, .7); ready_box(B, sg*3.6, D3, 23.4 if False else 20.4, .9, .75, .42, sg*pi/2); speaker(B, sg*3.05, D3+1.9, 24.6, sg*pi/2); phone(B, sg*3.02, D3+1.2, 25.4, sg*pi/2)


# ---- the waist between her funnels ------------------------------------------------------------------------------------------------
GY = 10.6
def waist_(out):
    C = P('Catapult'); out.append(C); bollard_rail(C, CZ, .6, 12.0, CY, on); [turntable(C, s*9.0, CZ-2.9, 1.5, on) for s in (1, -1)]
    A = P('Boat_Grid'); out.append(A); boat_grid(A, -18.4, -5.7, [-4.6, -3.35, -2.0, -.65, .65, 2.0, 3.35, 4.6], GY, (-3.35, 0, 3.35))
    for s in (1, -1): lines_on(A, [(s*4.72, -18.3), (s*4.72, -5.8)], GY, every=1.9); [A.tube([(s*4.55, GY-.3, z), (s*5.9, 7.5, z+d)], .09, 8, 'grey') for z, d in ((-18.0, -.35), (-6.1, .35))]
    F = P('Boats'); out.append(F); [launch(F, x, GY+.05, -12.0, 9.8, 2.5) for x in (-3.4, 3.4)]; launch(F, 0, GY+.05, -11.8, 9.4, 2.2)
    for s in (1, -1):
        for z in (-7.4, -16.6): F.locker(s*2.6, on(2.6, z), z, 1.7, 1.1, .8, 0, 'grey')
        cable_drum(F, s*1.0, on(1, -17.0), -17.0, 0.0, .7, 1.0); mushroom(F, s*5.4, on(5.4, -7.6), -7.6, .3, .85); hatch(F, s*5.4, on(5.4, -16.8), -16.8, 1.05, 1.4)
        x, z = s*11.9, -1.6; F.whaleboat(x, on(11.9, z)+.75, z, 8.6, 2.3, 1.05, yaw=0, cover=s > 0, gripes=(-2.6, 2.6)); [F.side([(z+e-.1, on(11.9, z)), (z+e+.1, on(11.9, z)), (z+e+.08, on(11.9, z)+.95), (z+e-.08, on(11.9, z)+.95)], 1.7, x, mat='grey') for e in (-2.5, 2.5)]
        for e in (-3.4, 3.4): px, pz = s*(ME(z+e)-.42), z+e; v = on(13, pz); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], px, v, pz, 'y', 14, 'grey'); F.tube([(px, v+.2, pz), (px, v+2.4, pz), (px-s*.3, v+2.95, pz), (px-s*.9, v+3.2, pz), (px-s*1.4, v+3.15, pz)], .085, 9, 'grey')


def stands(out):
    A = P('Gun_Stands'); out.append(A)
    for sg in (1, -1):
        for x, z, v, a in S12: drum_stand(A, sg*x, z, 2.35, v, on, v+.4, 1.0) if v else (A.lathe([(2.42, on(x+2.3, z)-.1), (2.42, on(x, z)+.22), (2.3, on(x, z)+.28), (0, on(x, z)+.28)], sg*x, 0, z, 'y', 48, 'grey'), A.bolts(32, 2.36, sg*x, on(x, z)+.25, z, r=.026))
        x, z, v = S55[0]; deck_plate(A, ring_of(sg*x, z, 1.98, n=32), v+.004, .1); A.lathe([(.5, v-2.1), (1.0, v-1.5), (1.9, v-.12), (1.9, v-.08)], sg*x, 0, z, 'y', 36, 'grey')
        for x, z, v in S55: tub(A, sg*x, z, 1.95, v, 1.1, open_=sg*-pi/2); A.lathe([(1.4, -.02), (1.4, .04), (1.32, .06), (0, .06)], sg*x, v, z, 'y', 36, 'grey')
        for i in (0, 1, 2): x, z = S30[i][:2]; v = on(x, z); A.lathe([(1.1, -.06), (1.1, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey'); tub(A, sg*x, z, 1.95, v, 1.05, open_=sg*-pi/2); ready_box(A, sg*x, on(x, z-2.7), z-2.7, 1.0, .8, .45, 0)
        x, z = S20[1][:2]; v = on(x, z); A.lathe([(1.0, -.06), (1.0, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey'); tub(A, sg*x, z, 1.8, v, 1.0, open_=sg*-pi/2)


def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((58, 3.6), (-6.4, -10.9), (-13.2, -58)): K_.lines(F, FR(a), FR(b), 1.8)
    K_.gear(F, [FR(z) for z in (48.0, 30.6, -18.0, -46.0)], [FR(z) for z in (40.0, 23.4, -24.0, -49.0)])
    for sg in (1, -1):
        for x, z, r, hh in ((10.6, 31.6, .42, 1.0), (11.4, 24.6, .4, 1.0), (11.9, -21.6, .45, 1.05), (11.6, -16.6, .42, 1.0), (7.8, -47.6, .4, 1.0), (9.2, 53.0, .42, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((8.8, 31.4), (9.8, -50.6), (9.0, 48.4), (11.0, -26.0)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5)
        F.locker(sg*7.3, on(7.3, 25.6), 25.6, 1.6, .95, .6, sg*pi/2, 'grey'); cable_drum(F, sg*7.6, on(8, -48.8), -48.8, 0.0, .72, 1.1); [raft(F, sg*8.2, on(8.2, 23.0)+.05+.42*k, 23.0, 1.5, 2.0) for k in range(3)]


def after_deck(out):
    F = P('After_Deck'); out.append(F)
    for sg in (1, -1):
        for x, z in ((8.4, -60.6), (7.8, -77.0), (6.4, -80.0)): mushroom(F, sg*x, on(x, z), z, .3, .7)
        for x, z in ((5.8, -62.4), (3.4, -78.6)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5)
    K_.lines(F, FR(-58), FR(-60.5), 1.8)


def rigging(out):
    w = P('Rigging'); out.append(w); zm = hg.MZ-.42+ZA; Y = DY; T0 = hipper.TB+TWY+1.3
    def span(a, b, sag=.4, r=.02, n=9):
        A, B = Vector(a), Vector(b); w.tube([A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)) for t in [i/n for i in range(n+1)]], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    for q in (-1, 1):
        span((q*5.2, 36.6+Y, zm+.2), (q*2.4, T0, 12.4), .9); span((q*3.6, 36.6+Y, zm+.2), (q*1.6, T0, 12.2), .9); span((q*1.8, 44.6+Y, zm+.1), (q*.8, T0, 12.1), .8)
        w.rod((q*.1, 44.4+Y, zm), (q*5.4, 36.65+Y, zm+.2), .012, 3, 'rail'); w.rod((q*.15, 26.0+Y, zm-.2), (q*5.7, RA+1.05, -50.6+ZA), .016, 4, 'rail'); w.rod((q*.15, 27.0+Y, zm+.3), (q*2.9, 21.2+Y, -33.6+ZA), .016, 4, 'rail')
        for t in (.4, .65, .9): w.rod((q*5.5*t, 36.5+Y, zm+.2), (q*(1.4+3.0*(t-.4)), hg.MA+1.1+Y, -39.6+ZA), .008, 3, 'rail')
