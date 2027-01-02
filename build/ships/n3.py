"""Steel Currents: Naval Battles. (Remodeled) The N3, the 18-inch battleship the Admiralty drew beside the G3 in 1921 and never ordered, as she
might have stood after a modernisation: nine 18-inch in three triples, sixteen 5.25-inch in eight twins, eight eight-barrelled
pom-poms and thirty-eight Oerlikons.

*Off the owner's own large pictures of her* (2 Jan 2027): her upperworks whole (n3_up.py), and where her turrets, her 5.25-inch,
her pom-poms and her boats stand. Her hull is n3_lines.py's. Her turret is the Rodney's 16-inch brought up to the 18-inch's size.
Everything in metres: z from her middle, y from her waterline. Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
from n3_lines import L, STATIONS, STERN, DR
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
from kgv import dct, hacs4, starfish, ladder, capsule, raft_wall, raft_, panes, front, lobe, both, slab, X_, trunk_, crane_rn
from rodney import grown, aerial
import n3_up as up, traced

K_ = Deck(L, .02); MD, ME = K_.MD, K_.ME
OF = [0.0, 0.0]          # how far along her, and up, the part in hand is moved
def on(x, z): return MD(x, z+OF[0])-OF[1]
def me(z): return ME(z+OF[0])


def Q_(name, dz=0.0, dy=0.0):
    p = P(name); OF[0], OF[1] = dz, dy; p.push(T(0, dy, dz)); return p


bk.on = on
SH = lambda z: MD(ME(z), z); FR_ = lambda z: L.f(z)
K18 = 1.13          # how much bigger her turret is than the 16-inch
up.MD = up.g3.MD = lambda x, z: MD(x, z); up.ME = up.g3.ME = lambda z: ME(z)
SA, UH, CT = up.SA, up.UH, up.CT


# ---- her mountings ------------------------------------------------------------------------------------------
def turret18(b, g):
    M_ = Matrix.Scale(K18, 4); b.push(M_); g.push(M_); r = turret16(b, g); b.pop(); g.pop(); return tuple(v*K18 for v in r)


def ha47s(b, g): r = rn.ha47(b, g); traced.gunscreen(b); return r
KINDS = {**rn.KINDS, 'aa1': light.KINDS['aa1'], 'bl18': (turret18, 3), 'ha47': (ha47s, 1)}
TT = [(55.2, 8.1), (37.0, 11.2), (-11.6, 7.4)]
S5 = [(10.6, 26.0, 8.2, 0), (9.6, 19.0, 9.4, 0), (9.0, -79.6, SA+.9, pi), (11.0, -87.6, 7.9, pi)]
PM = [(5.95, -43.9, 13.6, 'cone', pi/2), (8.6, -67.4, SA, 'ring', pi/2)]
TB = [(5.5, -65.2, 13.9, 'cone')]
FO = [(5.5, -65.2, 13.9, pi/2), (6.8, -55.4, SA, .5), (3.2, -109.8, SA, pi)]
SEATS = [('bl18', f'Turret_{i+1}', 0, y, z, pi if i == 2 else 0) for i, (z, y) in enumerate(TT)]+[
         ('pom8', 'Pom_B', 0, TT[1][1]+2.99*K18, TT[1][0]-4.0, 0), ('pom8', 'Pom_X', 0, TT[2][1]+2.72*K18, TT[2][0]+4.0, pi), ('pom8', 'Pom_Y', 0, SA+.02, -118.6, pi)]
OE = [(1.15, 84.7, None), (3.7, 83.1, None), (4.3, 80.6, None), (4.4, 77.7, None), (12.9, 8.6, None), (9.6, -34.6, None), (11.4, -40.4, None), (12.9, -49.0, None), (13.2, -66.0, None), (10.0, -101.0, None),
      (6.3, 4.7, 10.96), (6.35, 3.3, 10.96), (5.45, 4.7, 18.26), (5.55, 3.3, 18.26), (5.75, 10.9, 18.66), (4.95, 11.2, 15.88), (2.95, 16.6, CT), (4.0, 14.1, CT), (5.5, 1.4, up.UD),
      (1.9, -31.9, UH), (7.0, -47.8, SA), (8.9, -51.2, SA), (9.9, -71.6, SA), (1.7, -100.4, 17.76), (5.0, -104.6, SA), (5.2, -116.0, SA), (4.9, -119.2, SA)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, y, a) in enumerate(S5): SEATS.append(('qf525', f'Five_{s}{i+1}', sg*x, y+.06 if y else MD(x, z)+.1, z, a))
    for i, (x, z, y, k_, a) in enumerate(PM): SEATS.append(('pom8', f'Pom_{s}{i+1}', sg*x, y+.05, z, sg*a))
    for i, (x, z, y, a) in enumerate(FO): SEATS.append(('ha47', f'Four_{s}{i+1}', sg*x, y+.06, z, a if a == pi else sg*a))
    for i, (x, z, y) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1:02d}', sg*x, (y if y else on(x, z))+.03, z, sg*pi/2))
SEATS.sort(key=lambda s: s[1])

SHEET = {'on': {'Pom_B': 'B', 'Pom_X': 'X'}, 'main': ['bl18'], 'sec': ['qf525'], 'names': ['A', 'B', 'X'], 'aa': [
    ('ha47', '4.7" QF Mk VIII', 120, 3.6, 5200, 'ha', (-.087, 1.57), ['Her six single 4.7-inch, in shields open behind: two a side abaft her funnel, and a pair in the', 'screened house right aft.']),
    ('pom8', '2-pdr Mk VIII octuple', 40, .5, 3400, 'pompom', (-.17, 1.40), ['Her seven eight-barrelled pom-poms: one on the roof of B turret and one on X, a pair in tall', 'tubs abreast her funnel, a pair in low ones abaft it, and one right aft.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her fifty-four single Oerlikons: along her decks, and on the stages of her tower and her', 'mainmast.'])]}
VIEWS = {'plan': ((-900, 14, 0), (0, 18, 0), 5.9), 'bow': ((96, 34, 188), (0, 8, 34), 32), 'quarter': ((-100, 40, -192), (0, 8, -34), 32), 'port': ((345, 20, 0), (0, 12, 0), 42), 'stbd': ((-345, 20, 0), (0, 12, 0), 42), 'top': ((0, 355, 0), (0, 0, .1), 44),
         'brsd': ((46, 24, 20), (0, 18, 4), 42), 'brbk': ((-34, 38, -34), (0, 17, 0), 40), 'brfr': ((10, 22, 56), (0, 17, 8), 40), 'mid': ((46, 34, -38), (0, 11, -56), 46), 'mid2': ((-46, 36, -104), (0, 11, -76), 46), 'after': ((34, 28, -140), (0, 9, -106), 42), 'nose': ((30, 14, 144), (0, 4, 106), 36),
         'fcsl': ((24, 24, 126), (0, 7, 86), 40), 'stern': ((34, 18, -164), (0, 4, -104), 34), 'under': ((40, -18, -156), (0, -5, -98), 40), 'top_': ((20, 42, 30), (0, 26, 2), 34), 'xt': ((28, 26, -36), (0, 9, -12), 44), 'five': ((26, 20, 40), (4, 9, 17), 44)}
LAMPS = [(3.95, 18.5, up.ZF-2.35, 1), (2.65, 15.7, -104.9, 1)]


def build():
    out = []; H = P('Hull'); H.crease = 40; out.append(H); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.02, paint=lambda z: 'wood')
    underwater(out); sides(out); forecastle(out); OF[:] = [0, 0]; barbettes(out); up.houses(out); up.conning(out); up.tower(out); up.tops(out); up.funnel_(out); up.foretripod(out)
    up.tubs(out, [q[:4] for q in PM]+TB); up.boats(out); up.mainmast(out); up.after(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl18': 28, 'qf525': 28, 'ha47': 28, 'pom8': 30, 'aa1': 35})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT
    K_.screws(K, [(7.3*m, FR_(-64.0), 10.2, 7.7*m, FR_(-95.9), 10.0, ((FR_(-93.3), 4.6*m, 6.8*m),), 24.0), (3.9*m, FR_(-77.0), 8.6, 4.35*m, FR_(-106.4), 8.2, ((FR_(-103.6), 1.6*m, 3.9*m),), 24.0)])
    rudder(K, [(-9.6, -109.0), (-7.7, -109.0), (-4.2, -109.2)], [(-9.6, -116.0), (-7.1, -116.6), (-3.3, -116.9)], .85, x=0); K.lathe([(.6, -5.4), (.6, -3.0)], 0, 0, -111.6, 'y', 22, 'hull'); bilge_keel(K, L, -48, 34, y=lambda z: -8.45+.0011*abs(z)**1.6, d=.9)


# ---- on her side ---------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-124.0, 124.0, i/172) for i in range(173)]; stem = lambda y: L.z(L.stem((y-L.base)/FT))
    F.tube([(0, y, stem(y)+.02) for y in [lerp(-9.8, SH(124.0)-.22, i/24) for i in range(25)]], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), SH(z)+.012, z) for z in zz], .055, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.05, z) for z in zz[2:-4]], 1, mat='grey', sq=(.06, .1))
        for z0, z1, n, d in ((-112, -86, 11, 1.15), (-82, 54, 44, 1.2), (58, 112, 18, 1.1), (-118, 112, 74, 3.2)): [side_port(F, L, sg, z, SH(z)-d, .17) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in ((114.8,) if sg > 0 else (114.8, 119.4)):                                                 # her anchors: one to port, two to starboard
            v = SH(z)-1.8; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
            traced.anchored(F, T(sg*(x+.02), v, z) @ RY(sg*(pi/2-a)) @ RX(b), -sg*.7)
        # her torpedo tube's door, low in her bow
        with F.at(T(sg*(L.half(82.0, -5.6)+.02), -5.6, 82.0) @ RY(sg*1.36)): F.lathe([(.48, -.1), (.48, .05), (.4, .08), (0, .08)], 0, 0, 0, 'z', 24, 'hull'); F.ring(.44, .03, 0, 0, .06, 'z', 24, 5, 'hull')
    F.lathe([(.5, -.4), (.58, -.26), (.58, .26), (.5, .4), (.36, .32), (.36, -.32), (.5, -.4)], 0, SH(124.0)+.42, 124.2, 'z', 24, 'grey')


# ---- her forecastle ------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); traced.foredeck(F, on, ME, 0.0, .9, 75.5, (9.3, 56.6, 10.5, 51.2), [((7.2, 59.3), (0, 53.5)), ((7.6, 44.0), (0, 36.4))])
    for sg in (1, -1):
        for x, z, r, hh in ((12.4, 7.6, .36, .8), (11.8, -7.6, .36, .85), (10.4, -13.6, .34, .8)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((10.8, -9.6),): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        for x, z, a in ((12.6, 10.0, sg*pi/2), (13.2, .6, 0), (13.0, -6.2, 0)): ready_box(F, sg*x, on(x, z), z, 1.2, .9, .55, a)
        paravane_(F, sg*7.6, on(7.6, 34.6)+.62, 34.6, 0.0); hosereel(F, sg*12.6, on(12.6, 14.8), 14.8, sg*pi/2, .34, .5)
    a, b = 122.0, on(0, 122.0); F.tube([(0, b, a), (0, b+6.4, a+.35)], .055, 8, 'grey'); [F.rod((q*.3, b, a-1.0), (0, b+2.4, a+.12), .025, 5, 'grey') for q in (1, -1)]
    K_.gear(F, [FR_(z) for z in (117.0, 104.0, 90, 68, 47, 14, -18)], [FR_(z) for z in (113.0, 95.6, 74.4, 42, 9.0)])
    zz = [lerp(-28.0, 122.2, i/92) for i in range(93)]
    for sg in (1, -1): rails(F, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, closed=False, every=1.8)


# ---- the rings under her turrets -----------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 5.15*K18
    for z, y1 in TT:
        b = on(0, z); y = y1-.21; A.lathe([(R, b-.4), (R, y-.1), (R+.04, y-.08), (R+.04, y-.02), (R-.1, y), (0, y)], 0, 0, z, 'y', 88, 'grey'); A.lathe([(R+.06, b-.3), (R+.06, b+.26), (R, b+.28)], 0, 0, z, 'y', 88, 'dark')
        for k in range(8): a = 2*pi*(k+.5)/8; A.beam(((R+.004)*math.cos(a), b, z+(R+.004)*math.sin(a)), ((R+.004)*math.cos(a), y-.1, z+(R+.004)*math.sin(a)), .16, .02, 'grey')
        with A.at(T(0, 0, z)):
            for s in (1, -1):
                if y1-b > 3:
                    for a in (.34, .72, 1.2, 1.9, 2.5): trunk(A, R, b, y1-(.8 if a < 1 else 1.1), s*a, .62, .5)
                    A.push(RY(s*1.6)); A.rungs(0, b+.3, y1-.5, R, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*2.2)); A.door(0, b+.22, R-.02, 'z+', .68, 1.55); A.pop(); A.ring(R+.02, .026, 0, lerp(b, y1, .55), 0, 'y', 80, 4, 'grey')
                    for a in (.1, 1.0): A.push(RY(s*a)); A.port(0, b+2.2, R, 'z+', .15); A.pop()
                for a, h in ((.8, .55), (2.3, .55)): r = R+1.2; A.lathe([(.2, 0), (.2, .3), (.34, .33), (.34, .46), (.2, .52), (0, .54)], s*r*math.sin(a), on(r*math.sin(a), z+r*math.cos(a)), r*math.cos(a), 'y', 18, 'grey')


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for sg in (1, -1):
        b = on(11.0, -87.6); Q.lathe([(2.5, b-.2), (2.5, 7.95), (0, 7.95)], sg*11.0, 0, -87.6, 'y', 56, 'grey'); Q.lathe([(2.5, SA-.1), (2.5, SA+.95), (0, SA+.95)], sg*9.0, 0, -79.6, 'y', 56, 'grey'); [Q.lathe([(2.5, on(x, z)-.2), (2.5, y+.05), (0, y+.05)], sg*x, 0, z, 'y', 56, 'grey') for x, z, y in ((10.6, 26.0, 8.2), (9.6, 19.0, 9.4))]
        for x, z, a in ((12.8, -30.6, 0), (12.6, -44.0, 0), (13.4, -68.0, 0), (12.6, -78.8, 0), (10.2, -90.6, sg*.3), (9.6, -101.4, 0)): ready_box(Q, sg*x, on(x, z), z, 1.1, .85, .5, a)
        for x, z, r, h in ((11.6, -33.4, .36, .85), (12.2, -40.4, .36, .85), (12.6, -48.0, .36, .8), (13.6, -72.6, .34, .7), (11.6, -92.6, .36, .85), (9.8, -98.6, .36, .85)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z in ((10.6, -36.6), (13.6, -62.6), (9.4, -95.4)): hatch(Q, sg*x, on(x, z), z, 1.0, 1.5)
        x, z = sg*(ME(-103)-.7), -103.0; v = on(9, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.9, v+3.3, z), (x+sg*1.4, v+3.2, z)], .085, 9, 'grey')
        hosereel(Q, sg*13.0, on(13, -38.0), -38.0, sg*pi/2, .34, .5)
    a, b = -124.0, SA; e = .78; Q.tube([(e, b, a), (e, b+8.0, a-.5)], .065, 8, 'grey'); [Q.rod((x, b+.0, a-.1), (e, b+2.9, a-.2), .03, 5, 'grey') for x in (.2, 1.4)]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], e, b+8.0, a-.5, 'y', 12, 'grey')
    K_.gear(Q, [FR_(z) for z in (-108, -91, -64, -42)], [FR_(z) for z in (-99.6, -60.4)])
    zz = [lerp(-112.6, -28.0, i/62) for i in range(63)]
    for sg in (1, -1): rails(Q, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, closed=False, every=1.8)


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w); d, e_ = -1.3, -3.2
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, zt, zm = -4.5, up.ZT, up.ZM
    for q in (1, -1):
        for a, b in ((.9, 6.0), (.75, 4.4), (.6, 3.0)): span((q*a, 33.4, -6.0), (q*b, 38.7, zt+.2), .5, .016); span((q*b, 38.7, zt-.1), (q*(.5+b*.45), 33.1, zm-1.2), 1.1, .014)          # from her top to her fore tripod's yard, and on to her mainmast's
        span((q*.12, 27.9, zt-1.4), (q*1.2, 36.3, zm-1.2), .6, .014); w.rod((q*.15, 40.9, f), (q*.9, 32.5, -5.7), .014, 4, 'rail'); w.rod((q*.15, 40.9, f), (q*1.0, 33.6, -1.3), .014, 4, 'rail')
        for t in (3.0, 4.0, 5.0, 6.0): w.rod((q*t, 38.6, zt), (q*(t*.55+1.0), UH+.05, zt-7.6), .01, 3, 'rail')
        w.rod((q*6.6, 38.8, zt), (0, 43.0, zt-.3), .01, 3, 'rail')
        for e, r in ((1.0, 2.0), (-1.6, 1.9)): w.rod((q*.2, 39.5, zm-1.6), (q*r, up.MP+.1, zm-.6+e), .014, 4, 'rail')
        w.rod((q*6.3, 25.9, zm+.9), (q*5.2, 33.1, zm-1.3), .01, 4, 'rail')
        for t in (3.4, 4.3, 5.2, 6.1): w.rod((q*t, 25.9, zm+.9), (q*(t+.5), SA+.05, zm+3.6), .01, 3, 'rail')
    for q in (1, -1): w.rod((q*.1, 26.7, 23.2), (q*.4, 31.6, 9.6), .012, 4, 'rail')
    w.rod((0, on(0, 119.8), 119.8), (0, on(0, 119.8)+1.9, 119.8), .04, 6, 'grey')
