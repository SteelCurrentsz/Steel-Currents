# Vanguard (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. HMS Vanguard, the last battleship to be launched, as she was completed in 1946: the four
15-inch twins that the Courageous and the Glorious had carried, sixteen 5.25-inch in eight twins, ten six-barrelled Bofors, a
twin that aims itself on the roof of B turret and eleven singles, on a hull that climbs and flares to her bow.

*Measured* off a sheet of her in three views with her body plan, all to one scale (Dr Dan Saranga's, 1946), and off the plan of
her decks with every mounting named in the building sheets of a 1:450 kit of her (Hasegawa). *Looked at*: those sheets and the
sheets of a 1:700 kit for how each house stands on the next and for her turrets, her directors, her light guns and her masts.
*Worked out*: the fittings of her walls. Her kit is her navy's (royalnavy.py). Metres: z from her middle, y from her waterline.
Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
from vanguard_lines import L, STATIONS, STERN, DR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck, tube_house
from kriegsmarine import *
from royalnavy import *
import guns as light
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, shield
import vanguard_up as up
from kgv import breakwater, dct, starfish, ladder, raft_wall, raft_, panes, front, both, slab, trunk_, lobe, X_

K_ = Deck(L, .02); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on
SH = lambda z: MD(ME(z), z)
FR = lambda z: L.f(z)
zz_ = lambda a, b, n: [lerp(a, b, i/n) for i in range(n+1)]
S1, S2, S3, B1, B2, OB = 9.4, 11.8, 14.5, 16.8, 19.5, 22.1          # her superstructure's three decks; the bridge tower's galleries; her open bridge


# ---- her mountings ------------------------------------------------------------------------------------------
def turret15v(b, g):
    """B's: the same house with the stand for the self-aiming twin on its roof."""
    r = turret15m(b, g, True); b.lathe([(1.35, 2.5), (1.35, 2.9), (1.42, 2.95), (1.42, 3.02), (0, 3.02)], 0, 0, -2.35, 'y', 40, 'grey'); b.bolts(20, 1.38, 0, 3.02, -2.35, r=.02); return r


KINDS = {**rn.KINDS, 'bl15v': (turret15v, 2)}
TT = [('A', 55.0, 7.5, 0), ('B', 42.0, 11.55, 0), ('X', -56.9, 11.4, pi), ('Y', -70.3, 7.65, pi)]
S5 = [(12.2, 17.4, None, 0), (12.55, 6.4, 8.95, 0), (12.55, -21.3, 8.95, pi), (12.2, -32.2, None, pi)]
B1S = [(6.75, 37.7, None, pi/2), (5.5, -33.9, up.QH, pi/2), (4.3, -40.4, up.QH, pi/2), (6.6, -54.0, None, pi/2), (7.65, -96.7, None, pi/2)]
SEATS = [('bl15v' if n == 'B' else 'bl15mu', f'Turret_{n}', 0, y, z, r) for n, z, y, r in TT]+[('staag', 'Twin_B', 0, TT[1][2]+3.03, TT[1][1]-2.35, 0), ('bof6', 'Six_Q', 0, on(0, -119.6)+.69, -119.6, pi), ('bof6', 'Six_X', 0, 17.51, -39.77, pi), ('bof1', 'Bof_Q', 0, on(0, -90.2)+.03, -90.2, pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, y, a) in enumerate(S5): SEATS.append(('qf525', f'Five_{s}{i+1}', sg*x, y+.06 if y else on(x, z)+.1, z, a))
    for i, (x, z, y) in enumerate(up.SIX): SEATS.append(('bof6', f'Six_{s}{i+1}', sg*x, y+.01, z, sg*pi/2))
    for i, (x, z, y, a) in enumerate(B1S): SEATS.append(('bof1', f'Bof_{s}{i+1}', sg*x, (y if y else on(x, z))+.03, z, sg*a))
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['bl15mu', 'bl15v'], 'sec': ['qf525'], 'names': ['A', 'B', 'X', 'Y'], 'on': {'Twin_B': 'B'}, 'aa': [
    ('bof6', '40 mm Bofors Mk VI sextuple', 40, .26, 3400, 'aa2', (-.17, 1.40), ['Her ten sextuple Bofors: four a side abreast her funnels, one over her after superstructure and one', 'right aft on her quarterdeck.']),
    ('staag', '40 mm Bofors STAAG twin', 40, .3, 3600, 'aa3', (-.17, 1.40), ['The twin that aims itself by the dish it carries, on the roof of B turret, which takes it round.']),
    ('bof1', '40 mm Bofors Mk VII', 40, .5, 3400, 'aa1', (-.17, 1.45), ['Her eleven power-worked singles: abreast B and X, on her after superstructure and along her quarterdeck.'])]}
VIEWS = {'skfb': ((62, 9, 205), (0, 8, 30), 30), 'skfc': ((44, 22, 92), (0, 20, 14), 30), 'plan': ((-900, 14, -2), (0, 18, -2), 6.4), 'bow': ((100, 34, 190), (0, 9, 32), 32), 'quarter': ((-104, 42, -192), (0, 9, -30), 32), 'port': ((350, 20, 0), (0, 14, 0), 42), 'top': ((0, 360, 0), (0, 0, .01), 40), 'bridge': ((38, 32, 74), (0, 18, 22), 36), 'brsd': ((50, 24, 24), (0, 18, 16), 42), 'brbk': ((-36, 42, -18), (0, 19, 14), 40), 'brfr': ((6, 22, 74), (0, 18, 28), 30),
         'mid': ((52, 36, -4), (0, 11, -8), 46), 'mid2': ((-46, 36, -50), (0, 12, -20), 46), 'after': ((36, 32, -90), (0, 12, -40), 40), 'aftp': ((44, 18, -46), (0, 13, -38), 42), 'side': ((72, 12, 8), (12, 8, 0), 50), 'under': ((46, -20, -164), (0, -5, -100), 34), 'fcsl': ((28, 26, 134), (0, 8, 92), 40), 'stern': ((36, 20, -162), (0, 6, -106), 34), 'nose': ((30, 10, 158), (0, 4, 112), 36), 'tops': ((24, 44, 44), (0, 30, 16), 34), 'five': ((36, 16, 26), (12, 8, 10), 34)}
LAMPS = []


def build():
    out = []; H = P('Hull'); H.crease = 40; out.append(H); L.shell(H, STATIONS, STERN, rows=46, across=12, camber=.02, paint=lambda z: 'wood' if z < 78 else 'deck'); transom(H)
    up.MD, up.ME = MD, ME; underwater(out); sides(out); forecastle(out); barbettes(out); up.fore(out); wings(out); up.bridge(out); up.tops(out); up.foremast(out); up.funnels(out, LAMPS); up.midships(out); up.cranes(out); up.after(out); up.mainmast(out); up.quarterdeck(out); gear(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl15mu': 28, 'bl15v': 28, 'qf525': 28, 'bof6': 30, 'staag': 30, 'bof1': 32})


def transom(H):
    """Her stern's flat end: what the shell leaves open is closed here, and framed."""
    z = min(v[2] for v in H.V)+.0; ys = zz_(L.base+7.35/1.0*1.0-.6, SH(z), 24); r = [(L.half(z+.05, y), y) for y in ys if L.half(z+.05, y) > .05]
    H.tube([(x, y, z-.02) for x, y in r]+[(-x, y, z-.02) for x, y in r[::-1]], .05, 6, 'hull', closed=True)


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT; q = lambda y: (y-L.base)/FT; K_Z = Deck(L, .02); K_Z.Z = lambda z: z; K_Z.y = lambda h: h*FT+L.base
    K_Z.screws(K, [(9.2*m, -66.0, q(-6.6), 9.3*m, -88.6, q(-6.55), ((-86.4, 5.6*m, 9.0*m),), -8.0), (5.1*m, -82.0, q(-7.0), 5.3*m, -104.6, q(-6.5), ((-102.6, 1.4*m, 4.9*m),), -8.0)])
    K.box(.62, 1.1, 8.0, 0, -4.3, -107.2, .1, 'hull')
    rudder(K, [(-9.3, -108.8), (-6.9, -108.6), (-3.7, -110.6)], [(-9.3, -115.6), (-6.2, -116.7), (-3.4, -116.9)], .85, x=0); K.lathe([(.6, -4.4), (.6, -2.6)], 0, 0, -112.6, 'y', 22, 'hull')
    bilge_keel(K, L, -52, 34, y=lambda z: -8.3+.0011*abs(z+8)**1.72, d=.9)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = zz_(-123.8, 122.8, 170); stem = lambda y: L.z(L.stem((y-L.base)/FT)); tip = SH(123)
    F.tube([(0, y, stem(y)+.02) for y in zz_(-8.6, tip-.1, 26)], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), SH(z)+.012, z) for z in zz], .055, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.05, z) for z in zz[2:-3]], 1, mat='grey', sq=(.06, .1))
        # the ledge along the top of her belt, tapered off at either end; a row of scuttles; the two upright fenders
        LZ = zz_(-76, 64, 90); pr = lambda z: .55*min(1, (z+76)/4+.15, (64-z)/2+.15); by = lambda z: lerp(3.55, 4.75, max(0, min(1, (z+76)/140)))
        F.loft([[(sg*(L.half(z, by(z)+d)+e), by(z)+d, z) for d, e in ((.95, -.05), (.0, pr(z)), (-.35, pr(z)), (-1.6, -.05))] for z in LZ], 'hull', caps=True)
        for z0, z1, n, d in ((-117, -80, 6, 1.6), (50, 106, 9, 1.6), (70, 104, 7, 4.2)): [side_port(F, L, sg, z, SH(z)-d, .17) for z in zz_(z0, z1, n-1)]
        for z0, z1, d in ((40, 58, 1.5), (-91, -79, 2.3)): F.tube([(sg*(L.half(z, SH(z)-d)+.2), SH(z)-d, z) for z in zz_(z0, z1, 6)], .13, 10, 'wood')
        for z in (29.0, -43.6): F.beam((sg*(L.half(z, 5.6)+.2), SH(z)+.25, z), (sg*(L.half(z, 1.6)+.45), 1.6, z), .34, .5, 'grey'); F.beam((sg*(ME(z)-.9), SH(z)+.3, z), (sg*(ME(z)+.25), SH(z)+.3, z), .34, .3, 'grey')
        for z in ((110.4,) if sg > 0 else (112.4, 107.6)):                                                 # her anchors: one to port, two to starboard
            v = SH(z)-3.0; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
            with F.at(T(sg*(x+.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
                F.lathe([(.8, -.3), (.98, -.1), (.98, .05), (.76, .16), (.64, .02), (.64, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.64, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .14), (0, -1.75, .22), .32, .3, 'dark'); F.box(2.0, .44, .38, 0, -1.82, .24, .06, 'dark')
                for q in (-1, 1): F.side([(.06, -1.76), (.44, -1.76), (.39, -.85), (.25, -.5), (.09, -.85)], .32, q*.78, mat='dark')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); X, Z = 2.7, 91.0
    def cable(x0, z0, x1, z1): n = 36; F.cable([(lerp(x0, x1, i/n), on(lerp(x0, x1, i/n), lerp(z0, z1, i/n))+.14, lerp(z0, z1, i/n)) for i in range(n+1)], .11)
    for x0, z0, x1 in ((3.35, 109.4, 2.95), (-3.35, 111.4, -1.5), (-4.1, 106.4, -3.9)):                                # three cables: one to port, two to starboard
        cable(x0, z0, x1, Z+1.0); capstan(F, x1, Z, .92); F.lathe([(.7, 0), (.7, .18), (.5, .33), (.32, .33), (.32, .02), (0, .02)], x1*.92, on(x1, Z-2.9), Z-2.9, 'y', 24, 'grey')
        F.lathe([(1.0, -.02), (1.05, .1), (.85, .22), (.6, .22), (.55, .02), (0, .02)], x0, on(x0, z0+.6), z0+.6, 'y', 28, 'grey')
        for t in (.25, .62): z = lerp(z0, Z, t); xx = lerp(x0, x1, t); F.box(.56, .36, 1.1, xx, on(xx, z)+.2, z, .04, 'grey'); F.beam((xx, on(xx, z)+.34, z), (xx, on(xx, z)+.74, z-.44), .09, .09, 'dark')
    for sg in (1, -1):
        for x, z, r, hh in ((2.6, 113.6, .28, .85), (5.8, 95.4, .4, .95), (6.6, 87.4, .42, 1.0), (7.4, 74.0, .42, .95), (9.6, 66.0, .4, .95)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((3.6, 77.6), (8.6, 33.6)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        for x, z, a in ((9.8, 61.6, sg*pi/2),): ready_box(F, sg*x, on(x, z), z, 1.2, .9, .55, a)
        # her breakwaters: the great V before the turrets, a lower pair abreast A, a plate abreast B
        pass
    up.breakwaters(F)
    capstan(F, 0, 97.6, .7)
    for x, z, w, l in ((.2, 101.6, 1.3, 1.9), (0, 79.4, 1.4, 1.8), (0, 93.6, .9, 1.2)): hatch(F, x, on(x, z), z, w, l)
    a, b = 122.6, on(0, 122.6); F.tube([(0, b, a), (0, b+7.2, a+.35)], .06, 8, 'grey'); [F.rod((q*.4, b, a-1.0), (0, b+2.6, a+.12), .025, 5, 'grey') for q in (1, -1)]
    K_.gear(F, [FR(z) for z in (118.4, 107, 93, 72, 50)], [FR(z) for z in (114.6, 96, 75, 47.6)])
    for sg in (1, -1): rails(F, [(sg*(ME(z)-.14), z) for z in zz_(-4.0, 122.0, 90)], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*15.8, 25.4, 1.0)])


# ---- the rings under her turrets ----------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 4.72
    for _, z, y1, _r in TT:
        b = on(0, z); y = y1-.17; A.lathe([(R, b-.4), (R, y-.1), (R+.04, y-.08), (R+.04, y-.02), (R-.1, y), (0, y)], 0, 0, z, 'y', 80, 'grey'); A.lathe([(R+.06, b-.3), (R+.06, b+.26), (R, b+.28)], 0, 0, z, 'y', 80, 'dark')
        for k in range(0): a = 2*pi*(k+.5)/8; A.beam(((R+.004)*math.cos(a), b, z+(R+.004)*math.sin(a)), ((R+.004)*math.cos(a), y-.1, z+(R+.004)*math.sin(a)), .16, .02, 'grey')
        if y1-b < 3: continue
        with A.at(T(0, 0, z) @ RY(0 if z > 0 else pi)):
            for v in (): A.ring(R+.02, .026, 0, lerp(b, y1, v), 0, 'y', 80, 4, 'grey')
            for s in (1, -1):
                for a in (): trunk(A, R, b, y1-(.9 if a < 1 else 1.4), s*a, .62, .5)
                A.push(RY(s*1.6)); A.rungs(0, b+.3, y1-.5, R, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*2.2)); A.door(0, b+.22, R-.02, 'z+', .68, 1.55); A.pop()
                for a in (.15, 1.02): A.push(RY(s*a)); A.port(0, b+2.9, R, 'z+', .15); A.pop()


# ---- the low houses her inner 5.25-inch stand on ------------------------------------------------------------------------------------------
W5F = [(7.0, 2.6), (10.4, 2.6)]+lobe(12.55, 6.4, 2.75, -2.2, 1.7, 22)+[(11.6, 11.0), (9.4, 11.8), (7.0, 11.8)]
W5A = [(6.5, -28.6), (11.0, -28.6), (11.9, -27.6), (12.0, -26.2)]+lobe(12.55, -21.3, 2.75, -1.7, 2.2, 22)+[(14.2, -17.1), (7.0, -17.1)]
def wings(out):
    B = P('Side_Houses'); out.append(B); B.crease = 26
    for sg in (1, -1):
        for W, (x, z, y, a) in ((W5F, S5[1]), (W5A, S5[2])):
            o = side(W, sg); B.prism(o, lambda x_, z_: on(x_, z_)-.06, y-.04, 'grey', bottom=False, top=False); up.deck_(B, o, y, .09); B.lathe([(2.5, -.02), (2.5, .05), (0, .05)], sg*x, y, z, 'y', 56, 'grey')
        for i in (0, 3): x, z = S5[i][:2]; b = on(x, z); B.lathe([(2.5, b-.25), (2.5, b+.09), (0, b+.09)], sg*x, 0, z, 'y', 56, 'grey')
        up.floats(B, T(sg*9.2, 9.05, 10.0) @ RY(pi/2) @ RX(-pi/2), 3, 2.5, 1.5); up.floats(B, T(sg*9.2, 9.05, -25.2) @ RY(pi/2) @ RX(-pi/2), 3, 2.5, 1.5)
        B.push(T(sg*12.6, on(12, -28)+.55, -28.0) @ RY(sg*.35)); B.box(.8, 1.1, 4.6, 0, 0, 0, .04, 'grey'); B.pop()
        for x, z in ((10.4, 11.5), (10.6, -28.4)): cable_drum(B, sg*(x+1.6), on(x, z), z+(1.6 if z > 0 else -1.6), 0, .55, .8)


# ---- bollards and rails round her after deck ---------------------------------------------------------------------------------------------
def gear(out):
    Q = P('Quarterdeck_Rails'); out.append(Q); K_.gear(Q, [FR(z) for z in (-110, -94, -74, -48)], [FR(z) for z in (-97, -62)])
    for sg in (1, -1): rails(Q, [(sg*(ME(z)-.14), z) for z in zz_(-123.4, -4.0, 80)], lambda x, z: MD(x, z)-.01, closed=False, every=1.8)


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = 11.2, -23.1
    for q in (1, -1):
        for a, b in ((4.4, 4.0), (2.2, 2.0)): span((q*a, 42.5, f), (q*b, 43.0, m), .7)
        for t in (2.9, 3.5, 4.1, 4.7): w.rod((q*t, 38.9, f+.1), (q*(2.2+.35*(t-2.9)), 23.0, lerp(20.0, 17.4, (t-2.9)/1.8)), .012, 3, 'rail')
        for t in (2.6, 3.4, 4.2): w.rod((q*t, 43.0, m+.1), (q*(1.6+.5*(t-2.6)), 21.0 if t < 3 else 18.7, -25.0-.6*(t-2.6)), .012, 3, 'rail')
        for zz in (8.1, -15.8): w.rod((q*1.75, 26.5, zz-2.2), (q*(3.6 if zz > 0 else 2.0), 38.0, zz-9.0), .01, 3, 'rail') if 0 else None
    span((0, 45.0, f), (0, 44.6, m), .8)
