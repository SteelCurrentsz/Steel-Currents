"""Steel Currents: Naval Battles. KMS Hannover: the H class as its third draft had it, a battleship ordered under a
letter and never built. Eight 50.8 cm in four twins, thirty-two 12.8 cm in sixteen, twelve 3.7 cm twins.

*Measured* off that draft, "Entwurf III, 4-Turm-Schlachtschiff Typ H" (side and plan), carried up to the 277.8 m the
class was ordered at: one funnel, her uptakes in its after half; a tower tapered in tiers; the lamps' platform
aft on a trunk of its own that carries her mainmast; her directors, cranes and hangars, and where her guns stand.
*Worked out*: her 50.8 cm turrets (only the calibre was ever settled), the 12.8 cm where the draft has 15 cm and
10.5 cm, the 3.7 cm where it has its own, her catapult across her waist, the fittings of her walls. What she has
in common with the Grosser Kurfuerst is drawn by kurfurst.py. Metres: z from her middle, y from her waterline. Her
big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from usn_cruiser import pole, yard_on
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from parts import bilge_keel, rudder
import random
import kriegsmarine as km
import bismarck as bk
from bismarck import fit, footband, knees, platform, shield, wall_at, arc_in, capstan
import kurfurst as kf
from hannover_lines import L, STATIONS, STERN, M as FEET, F as FR

CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
LAMPS = []
def hers():
    """The Kurfuerst's drawing, set to this ship's hull."""
    bk.on = on; kf.L, kf.K_, kf.MD, kf.ME, kf.on, kf.FR, kf.FEET, kf.LAMPS, kf.DRT = L, K_, MD, ME, on, FR, FEET, LAMPS, 10.5
    kf.BW = [(11.4, 90.4), (8.6, 91.6), (5.7, 92.8), (2.9, 93.9), (0, 95.0)]
hers()
D1, D2, D3, D4, D5 = 8.8, 11.3, 13.9, 16.1, 20.4                                       # superstructure deck, boat deck, her funnel's house, her bridge, the roof over it
AB, MB_, TB = 25.3, 29.0, 33.0                                                         # up her tower: the admiral's bridge, the lookouts' platform, the foretop
FL, ML, AH = 20.1, 21.4, 17.1                                                          # her funnel's platform, the lamps' platform aft, the after house's roof
CZ, RT_ = -16.0, 12.45                                                                 # her catapult across her, the top of its rails

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(66.9, 7.6), (46.6, 11.75), (-58.4, 11.8), (-78.4, 7.5)]; RR = 6.3
SU = [(11.7, 34.2, 6.95, 0), (11.7, 21.6, 6.95, 0), (15.2, -.5, 6.95, 0), (15.2, -31.8, 6.95, pi)]                     # on her upper deck
SD = [(9.4, 10.6, D1+.4, 0), (10.2, -9.4, D1+.4, 0), (10.2, -21.4, D1+.4, 2.55), (7.3, -33.9, D2+.4, pi)]               # a deck up, and two
S37 = [(7.5, 19.2, D4, pi/2), (5.8, 37.6, D1, .6), (2.9, -12.3, FL, 2.4), (3.0, -34.6, ML, 2.5), (4.72, -38.2, AH, pi/2), (9.0, -97.6, None, 2.2)]
SEATS = [('t508a', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t508', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t508', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('t508', 'Turret_4', 0, TT[3][1], TT[3][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, v, a) in enumerate(SU+SD): SEATS.append(('dp128', f'Five_{s}{i+1}', sg*x, v, z, a if a in (0, pi) else sg*a))
    for i, (x, z, v, a) in enumerate(S37): SEATS.append(('aa37d', f'Flak37_{s}{i+1}', sg*x, (on(x, z)+.5 if v is None else v)+.06, z, sg*a))
SHEET = {'main': ['t508a', 't508'], 'sec': ['dp128'], 'names': ['Anton', 'Bruno', 'Caesar', 'Dora'], 'aa': [
    ('aa37d', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Twelve 3.7 cm twins, up her tower, her funnel and her mast, before her bridge and aft.'])]}
VIEWS = {**kf.VIEWS, 'mid': ((52, 34, 14), (0, 13, -10), 48), 'mid2': ((-50, 34, -48), (0, 13, -20), 44), 'fun': ((34, 40, -44), (0, 16, -14), 44), 'after': ((38, 34, -88), (0, 13, -44), 38), 'cat': ((30, 24, -2), (0, 12, -18), 40)}


def build():
    hers(); LAMPS.clear(); out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=48, camber=CAM, across=12, paint=lambda z: 'wood' if z < 122 else 'deck'); H.crease = 40; out.append(H)
    underwater(out); kf.sides(out); kf.forecastle(out); barbettes(out); deck_one(out); bridge(out); bridge_top(out); tower_(out); funnel_(out); boats(out); catapult_(out); cranes_(out); mast_trunk(out); hangars(out); after_house(out)
    rings(out); waist(out); quarterdeck(out); rigging(out); kf_back()
    return out, stand(out, SEATS, KINDS, crease_by={'t508': 28, 't508a': 28, 'dp128': 28})


def kf_back():
    import importlib
    v = kf.VIEWS; importlib.reload(kf); bk.on = on


# ---- below her waterline: four shafts, two rudders ------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(9.0*m, FR(-72), 4.2*m, 9.0*m, FR(-98.6), 3.9*m, ((FR(-96.4), 5.2*m, 9.0*m),), 11.0), (3.7*m, FR(-86), 3.4*m, 3.7*m, FR(-108.2), 3.4*m, ((FR(-106.2), 1.2*m, 3.7*m),), 11.0)])
    R = []
    for i in range(22):
        z = lerp(-58, -108.0, i/21); b = table([(-108.0, -5.6), (-104.4, -9.0), (-102.4, -10.45), (-58, -10.45)])(z); t = table([(-108.0, .1), (-104, .4), (-96, .75), (-58, .8)])(z); h = L.y(L.foot(FR(z)))+.4; R.append([(t, b, z), (t*1.25, h, z), (-t*1.25, h, z), (-t, b, z)])
    K.loft(R, 'hull')
    for s in (1, -1):
        with K.at(T(s*3.6, -3.6, 0) @ RZ(s*-.06) @ T(0, 3.6, 0)): rudder(K, [(-8.0, -115.6), (-5.6, -115.2), (-2.6, -115.0)], [(-8.0, -120.4), (-5.6, -120.9), (-2.2, -121.0)], .8, x=0); K.lathe([(.48, -3.4), (.48, -1.6)], 0, 0, -116.6, 'y', 20, 'hull')
    bilge_keel(K, L, -46, 30, y=lambda z: -9.3+.0009*abs(z+7)**1.75, d=.95)


def barbettes(out):
    A = P('Barbettes'); out.append(A); r = RR
    for i, (z, y1) in enumerate(TT):
        K_.barbette(A, FR(z), y1-.3, r, r+.05); fd = 1 if z > 0 else -1
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            if i in (1, 2):
                for s in (1, -1):
                    for a in (.3, .62, .94): trunk(A, r, 7.0, 10.9, s*a)
                    for a in (.12, 1.2): A.push(RY(s*a)); A.port(0, 8.2, r, 'z+', .17); A.pop()
                    A.push(RY(s*1.4)); A.rungs(0, 7.2, 11.1, r, 'z+', .42, .33, .11); A.pop()
                A.ring(r+.04, .03, 0, 9.2, 0, 'y', 72, 4, 'grey')
        A.lathe([(r+.12, on(6, z)-.3), (r+.12, on(6, z)+.3), (r+.07, on(6, z)+.3)], 0, 0, z, 'y', 72, 'dark')
        [ready_box(A, s*4.8, on(4.8, z+fd*8.2), z+fd*8.2, 1.3, .8, .6, 0) for s in (1, -1)]


# ---- her superstructure deck and the walls under it ------------------------------------------------------------------------------
A3 = arc_in(SU[3][0], SU[3][1], 4.4, 200, 350, 14); A2 = arc_in(SU[2][0], SU[2][1], 4.4, 190, 340, 14)
D1O = [(13.3, -37.6), (13.3, -36.8)]+A3+[(14.15, -26.6), (14.15, -5.6)]+A2+[(13.4, 4.7), (13.4, 14.4), (11.4, 16.0), (7.4, 17.0), (7.4, 34.8), (8.2, 36.2), (8.2, 39.4), (7.2, 40.8), (7.2, 46.2)]
H1O = [(x-.14, z) for x, z in D1O]


def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); H = mirror(H1O); A.prism(H, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .05, 5, 'dark', closed=True); footband(A, H, on); deck_plate(A, mirror(D1O), D1, .1, 'wood')
    w = lambda z0, z1: next(i for i in range(len(H1O)-1) if abs(H1O[i][1]-z0) < .2 and abs(H1O[i+1][1]-z1) < .2); a, b, c = w(-26.6, -5.6), w(4.7, 14.4), w(17.0, 34.8)
    fit(A, H1O, on, D1-.1, [(a, .05, 's'), (a, .12, 'g'), (a, .18, 'g'), (a, .27, 'd'), (a, .36, 's'), (a, .44, 'l'), (a, .53, 's'), (a, .6, 'b'), (a, .68, 'd'), (a, .77, 'g'), (a, .83, 'g'), (a, .93, 's'), (b, .08, 's'), (b, .2, 'd'), (b, .34, 's'), (b, .46, 'g'), (b, .55, 'g'), (b, .68, 's'), (b, .8, 'b'), (b, .92, 's'), (c, .06, 's'), (c, .16, 'd'), (c, .28, 's'), (c, .38, 'g'), (c, .44, 'g'), (c, .55, 's'), (c, .66, 'l'), (c, .76, 's'), (c, .86, 'd'), (c, .95, 's')])
    for sg in (1, -1):
        for x, z, v, _ in SD[:3]: A.lathe([(2.45, -.04), (2.45, .22), (2.3, .3), (0, .3)], sg*x, D1, z, 'y', 48, 'grey'); A.bolts(32, 2.38, sg*x, D1+.22, z, r=.026)
        x, z = sg*S37[1][0], S37[1][1]; A.lathe([(.95, -.02), (.95, .06), (0, .06)], x, D1, z, 'y', 36, 'grey')
        for (x, z0, z1) in ((14.1, 9.4, 11.8), (8.05, 30.6, 28.2)): A.stairs((sg*x, on(x, z0), z0), (sg*x, D1, z1), .72); s_ = 1 if z1 > z0 else -1; x0 = 13.35 if x > 10 else 7.35; o = side([(x0, z1-.05*s_), (x+.42, z1-.05*s_), (x+.42, z1+1.1*s_), (x0, z1+1.1*s_)], sg); deck_plate(A, o, D1-.003, .09); lines_on(A, [(sg*(x+.36), z1), (sg*(x+.36), z1+1.04*s_), (sg*(x0+.2), z1+1.04*s_)], D1, every=1.0)
        for x, z, r, hh in ((8.9, -1.6, .4, 1.0), (12.2, 5.4, .4, 1.0), (12.6, -26.2, .36, .95), (7.4, -15.6, .36, .95), (8.6, 15.4, .3, .85), (6.2, 41.0, .36, .95), (12.6, -36.9, .4, 1.0), (8.9, 4.4, .3, .85), (13.2, -15.2, .36, .95)): mushroom(A, sg*x, D1, z, r*.8, hh)
        for x, z, a in ((8.3, -4.6, 0), (12.4, -14.6, 0), (12.4, -16.6, 0), (12.6, 13.4, sg*pi/2), (4.4, 40.6, 0), (7.4, 39.0, sg*pi/2), (11.0, -27.4, 0)): ready_box(A, sg*x, D1, z, 1.1, .9, .52, a)
        for x, z, yw in ((8.3, 2.6, 2.2), (11.6, -36.6, .4), (6.6, 15.0, 1.6)): cowl(A, sg*x, D1, z, sg*yw, .3, 1.6)
    holes = [(s*x, z, r) for s in (1, -1) for x, z, r in ((14.0, 12.4, 1.5), (7.9, 27.6, 1.5), (13.3, -37.6, 1.8))]+[(0, TT[1][0], 6.8), (0, -37.6, 13.6)]
    rails(A, [(x-.12*(1 if x > 0 else -1), z) for x, z in mirror(D1O)], D1, holes=holes, every=1.8)


# ---- her bridge ----------------------------------------------------------------------------------------------------------------------
BL = [(5.35, 3.4), (5.35, 14.2), (6.9, 16.0), (6.9, 29.6), (5.0, 34.0), (0, 35.3)]
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; m = mirror(BL)
    B.prism(m, D1-.01, D4-.06, 'grey', bottom=False, top=False); B.tube([(x*1.003, D1+.05, z) for x, z in m], .045, 5, 'dark', closed=True); footband(B, m, D1); [B.tube([(x*1.003, v, z) for x, z in m], .035, 4, 'grey', closed=True) for v in (D2+.02, D3)]
    fit(B, BL, D1, D2-.1, [(0, .06, 'd'), (0, .2, 's'), (0, .34, 'g'), (0, .44, 'g'), (0, .6, 's'), (0, .78, 'd'), (0, .92, 's'), (2, .08, 's'), (2, .18, 'd'), (2, .3, 's'), (2, .4, 'g'), (2, .46, 'g'), (2, .58, 's'), (2, .7, 'b'), (2, .8, 's'), (2, .92, 'd'), (3, .25, 's'), (3, .7, 's'), (4, .15, 's'), (4, .5, 'd'), (4, .82, 's')])
    fit(B, BL, D2-.1, D3-.1, [(0, .12, 's'), (0, .3, 's'), (0, .5, 'G'), (0, .7, 's'), (0, .88, 's'), (2, .06, 's'), (2, .16, 's'), (2, .26, 's'), (2, .38, 'g'), (2, .5, 's'), (2, .6, 's'), (2, .72, 'G'), (2, .84, 's'), (2, .94, 's'), (3, .3, 's'), (3, .7, 's'), (4, .15, 's'), (4, .4, 's'), (4, .65, 's')])
    fit(B, BL, D3-.1, D4-.15, [(0, .12, 's'), (0, .3, 'g'), (0, .4, 'g'), (0, .6, 's'), (0, .8, 's'), (2, .08, 's'), (2, .18, 's'), (2, .3, 'g'), (2, .36, 'g'), (2, .48, 's'), (2, .58, 's'), (2, .68, 's'), (2, .8, 's'), (2, .92, 's'), (3, .2, 's'), (3, .5, 's'), (3, .8, 's'), (4, .1, 's'), (4, .3, 's'), (4, .5, 's'), (4, .7, 's')])
    # her bridge deck, open, screened round her front, a round stage either side for the 3.7 cm
    x0, z0 = S37[0][0], S37[0][1]; by = [(x0+1.75*math.sin(t), z0-1.75*math.cos(t)) for t in [lerp(.25, pi-.25, i/14) for i in range(15)]]
    R = [(5.6, 3.3), (5.6, 14.0), (7.1, 15.8), (7.15, 17.3)]+by+[(7.15, 21.1), (7.15, 29.8), (5.2, 34.4), (0, 35.75)]; deck_plate(B, mirror(R), D4, .11); f = R[2:]; f = f+[(-a, b) for a, b in f[:-1][::-1]]; shield(B, f, D4-.14, D4+1.2, every=1.25); windscreen(B, [(a, b) for a, b in f if b > 27], D4+1.2, .18, .3)
    for sg in (1, -1):
        for t in [lerp(.4, pi-.4, i/5) for i in range(6)]: a, b = x0+1.7*math.sin(t), z0-1.7*math.cos(t); bracket(B, (sg*6.9, b), (sg*a, b), D4-.12, 1.3, .06) if a > 7.6 else None
        lines_on(B, [(sg*5.5, 14.0), (sg*5.5, 3.4), (sg*4.4, 3.4)], D4, every=1.6); B.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x0, D4, z0, 'y', 32, 'grey'); ready_box(B, sg*5.9, D4, 16.9, .9, .8, .45, 0); ready_box(B, sg*5.9, D4, 22.4, .9, .8, .45, sg*pi/2)
        # the wing of her bridge, run out on pierced webs, folding in along her wall
        a0, a1 = 28.0, 29.5; o_ = side([(6.9, a0), (12.7, a0), (13.0, a0+.3), (13.0, a1-.3), (12.7, a1), (6.9, a1)], sg); v = D4-.02; deck_plate(B, o_, v, .1); shield(B, side([(7.25, a0+.06), (12.65, a0+.06), (12.93, a0+.33), (12.93, a1-.33), (12.65, a1-.06), (7.25, a1-.06)], sg), v-.1, v+1.15, every=1.1)
        for z in (a0+.2, a1-.2):
            c = [(6.8, v-.1), (12.8, v-.1), (12.8, v-.26), (11.4, v-.4), (9.8, v-.76), (8.4, v-1.4), (7.6, v-2.0), (6.8, v-2.2)]; q = [(sg*a, b) for a, b in c]; hs = [[(sg*a+k*math.cos(t), b+k*math.sin(t)) for t in [2*pi*i/12 for i in range(12)]] for a, b, k in ((7.3, v-1.6, .2), (7.6, v-.85, .28), (8.7, v-.6, .24), (9.8, v-.44, .16))]
            B.push(T(0, 0, z)); B.plate(q if sg > 0 else q[::-1], .05, holes=[h if sg > 0 else h[::-1] for h in hs], c=0, mat='grey'); B.pop()
        target_post(B, sg*12.2, v, 28.75, sg*pi/2); pelorus(B, sg*10.6, v, 28.75); duckboard(B, sg*11.4, v, 28.75, 1.6, .8)
        B.push(T(sg*13.02, v+.5, 28.75) @ RY(sg*pi/2)); B.box(.5, .4, .24, 0, 0, .1, .03, 'dark'); B.cube(.3, .26, .02, 0, 0, .23, 'glass'); B.pop()
        for x, z, a in ((6.3, 26.0, 1.2), (5.9, 31.6, .8), (2.8, 34.6, .4)): target_post(B, sg*x, D4, z, sg*a)
        lookout(B, sg*5.0, D4, 33.0, sg*.7); voicepipes(B, sg*2.1, D4, 34.8, pi-sg*.3, 3); stand_box(B, sg*3.9, D4, 33.9, pi-sg*.6, 0); stand_box(B, sg*.7, D4, 35.1, pi, 1); duckboard(B, sg*5.8, D4, 28.8, .9, 1.4); duckboard(B, sg*1.9, D4, 33.7, 2.2, .7); B.locker(sg*6.5, D4, 24.4, 1.1, .8, .45, sg*pi/2, 'grey'); speaker(B, sg*5.9, D4+1.2, 32.9, sg*.7); mushroom(B, sg*4.6, D4, 6.2, .3, .85); cowl(B, sg*4.7, D4, 12.6, sg*1.4, .3, 1.6); hosereel(B, sg*4.7, D4, 9.4, sg*pi/2, .34, .5)
    pelorus(B, 0, D4, 34.4); B.rungs(0, D1+.4, D4-.3, 35.32, 'z+', .42, .33, .12); B.lathe([(.3, 0), (.3, .06), (.16, .12), (.14, .95), (.3, 1.0), (.3, 1.1), (0, 1.1)], 0, D4, 7.0, 'y', 20, 'grey')


WH = [(4.2, 18.2), (4.5, 18.6), (4.5, 27.4), (3.5, 30.0), (1.8, 31.1), (0, 31.4)]
CT = [(2.3, 19.4), (3.1, 20.4), (3.4, 23.4), (3.0, 26.4), (1.7, 28.4), (0, 28.8)]
def bridge_top(out):
    B = P('Wheelhouse'); out.append(B); B.crease = 24; o = mirror(WH); B.prism(o, D4-.01, D5-.06, 'grey', bottom=False, top=False); B.tube([(x*1.004, D4+.05, z) for x, z in o], .045, 5, 'dark', closed=True); footband(B, o, D4); B.tube([(x*1.004, D4+2.35, z) for x, z in o], .026, 4, 'grey', closed=True); deck_plate(B, [(x*.985, z) for x, z in o], D4+2.55, .08)
    fit(B, WH, D4, D4+2.3, [(1, .08, 's'), (1, .2, 'd'), (1, .34, 's'), (1, .46, 'g'), (1, .54, 'g'), (1, .68, 's'), (1, .8, 'b')]); fit(B, WH, D4+1.9, D5-.15, [(1, .1, 's'), (1, .24, 's'), (1, .4, 'G'), (1, .56, 's'), (1, .7, 's')])
    for i, n in ((2, 3), (3, 3), (4, 3)):                                                                  # her wheelhouse's windows, hooded
        for k in range(n):
            for sg in (1, -1):
                with B.at(wall_at(B, D4+1.55, WH, i, (k+.5)/n, sg)): B.box(.6, .82, .05, 0, 0, .01, .02, 'grey'); B.cube(.45, .65, .03, 0, 0, .03, 'glass'); B.cube(.7, .04, .2, 0, .46, .1, 'grey'); B.cube(.45, .03, .03, 0, 0, .05, 'grey') if k % 2 else B.lathe([(.16, .046), (.14, .062), (0, .062)], 0, .04, 0, 'z', 16, 'glass')
    for i, ts in ((1, (.8, .92)), (2, (.25, .75)), (3, (.25, .75)), (4, (.3, .75))):                        # the slits of the armoured gallery over them
        for t in ts:
            for sg in (1, -1):
                with B.at(wall_at(B, D5-1.15, WH, i, t, sg)): B.box(.72, .22, .15, 0, 0, .02, .03, 'grey'); B.cube(.56, .1, .03, 0, 0, .095, 'black'); B.cube(.8, .05, .2, 0, .16, .06, 'grey')
    r5 = [(4.4, 17.9), (5.1, 18.4), (5.1, 27.6), (3.95, 30.5), (2.0, 31.7), (0, 32.05)]; deck_plate(B, mirror(r5), D5, .11); f = r5[1:]+[(-a, b) for a, b in r5[1:-1][::-1]]; shield(B, f, D5-.12, D5+1.15, every=1.2); windscreen(B, [(a, b) for a, b in f if b > 25], D5+1.15, .17, .28); knees(B, [(4.5, 18.9), (4.5, 27.2)], D5-.11, .58, 1.9, .5)
    r = lambda k, v: [(x*k, v, 24.0+(z-24.0)*k) for x, z in mirror(CT)]; B.loft([r(1, D5), r(.985, D5+1.1), r(.88, D5+1.28), r(.5, D5+1.34)], 'grey'); B.tube(r(.99, D5+1.08), .04, 5, 'grey', closed=True); B.tube(r(1.005, D5+.06), .05, 5, 'dark', closed=True)
    for i, ts in ((1, (.25, .75)), (2, (.3, .75)), (3, (.3, .75))):
        for t in ts:
            for sg in (1, -1):
                with B.at(wall_at(B, D5+.75, CT, i, t, sg)): B.box(.6, .2, .14, 0, 0, .02, .03, 'grey'); B.cube(.46, .09, .03, 0, 0, .09, 'black'); B.cube(.7, .05, .18, 0, .15, .06, 'grey')
    for x in (1.0, -1.0): B.lathe([(.32, -.12), (.32, .04), (.22, .08), (.18, .4), (.25, .46), (.25, .7), (.18, .78), (0, .8)], x, D5+1.3, 27.4, 'y', 18, 'grey'); B.cube(.28, .14, .04, x, D5+1.88, 27.64, 'glass')
    B.lathe([(1.85, 0), (1.7, .12), (1.7, .6), (0, .6)], 0, D5+1.2, 23.2, 'y', 44, 'grey'); cupola(B, 0, D5+1.5, 23.2, 5.25, True)
    for sg in (1, -1):
        for x, z, a in ((4.4, 20.6, 1.8), (4.4, 26.4, 1.0), (2.7, 30.0, .5)): target_post(B, sg*x, D5, z, sg*a)
        voicepipes(B, sg*1.3, D5, 31.1, pi-sg*.3, 3); lookout(B, sg*3.6, D5, 28.9, sg*.7); stand_box(B, sg*2.2, D5, 30.8, pi-sg*.6, 0); duckboard(B, sg*1.2, D5, 30.2, 1.8, .7); mushroom(B, sg*3.9, D5, 22.4, .26, .7); B.rungs(sg*4.5, D4+.3, D5-.1, 19.6, 'x+' if sg > 0 else 'x-', .42, .33, .12); signal12(B, sg*4.5, D5, 19.4, sg*pi/2, 1.25)


# ---- her tower, tapered in tiers --------------------------------------------------------------------------------------------------------
TS = [(2.7, 8.7), (3.4, 9.4), (3.4, 15.2), (2.6, 17.2), (1.1, 18.0), (0, 18.1)]; TA = [(.05, 8.7)]+TS
TU = [(2.0, 9.4), (2.6, 10.0), (2.6, 14.6), (1.9, 16.2), (.9, 16.8), (0, 16.9)]; TB_ = [(.05, 9.4)]+TU
PA = [(2.4, 7.4), (4.4, 7.4), (5.4, 8.2), (5.4, 13.8), (4.6, 14.8), (3.5, 15.3)]
FH = [(3.55, 13.6), (4.2, 14.1), (4.2, 16.8), (3.0, 18.7), (0, 19.3)]
PM = [(2.6, 10.6), (3.6, 10.8), (5.5, 11.4), (5.9, 12.2), (5.9, 14.0), (5.4, 14.8), (3.4, 16.0), (2.6, 17.0), (1.2, 17.9), (0, 18.1)]
PT = [(2.6, 8.4), (3.5, 9.2), (3.7, 11.0), (3.7, 14.4), (3.0, 16.4), (1.6, 17.8), (0, 18.2)]
def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 24; X = lambda s: 'x+' if s > 0 else 'x-'; rng = random.Random(43); TK = AB+1.9; L_ = lambda q, v, k=1.0: [(x*k, v, 13.2+(z-13.2)*k) for x, z in mirror(q)]
    B.loft([L_(TS, D4), L_(TS, D5), L_(TS, AB), L_(TS, TK, .99)], 'grey'); deck_plate(B, L_(TS, 0, 1.03) and [(x*1.03, 13.2+(z-13.2)*1.03) for x, z in mirror(TS)], TK+.05, .1); B.loft([L_(TU, TK), L_(TU, MB_, .985), L_(TU, TB, .95)], 'grey')
    [B.tube(L_(TS, v, 1.002), .024, 4, 'grey', closed=True) for v in (18.2, 20.4, 22.2, 24.0)]; [B.tube(L_(TU, v, .985), .024, 4, 'grey', closed=True) for v in (28.2, 30.8)]; B.tube(L_(TS, D4+.05, 1.01), .05, 5, 'dark', closed=True)
    fit(B, TA, D4, D4+2.4, [(0, .5, 'd'), (2, .15, 's'), (2, .4, 'd'), (2, .7, 's')]); fit(B, TA, D4+2.2, AB-3.8, [(0, .4, 's'), (2, .14, 's'), (2, .34, 'g'), (2, .56, 's'), (2, .8, 'r'), (3, .5, 's')]); fit(B, TA, AB-3.6, AB-.5, [(0, .55, 's'), (2, .2, 's'), (2, .5, 's'), (3, .5, 's')])
    fit(B, TB_, MB_-.1, TB-.4, [(0, .4, 's'), (2, .2, 's'), (2, .5, 'd'), (2, .8, 's'), (3, .5, 's')])
    P_ = PA+[(-x, z) for x, z in PA[::-1]]; deck_plate(B, P_, AB, .11)                                       # the admiral's bridge: its gallery, the shut house at its front
    for sg in (1, -1):
        shield(B, side(PA[1:], sg), AB-.35, AB+1.2, every=1.0); windscreen(B, side([(5.4, 10.4), (5.4, 13.8), (4.6, 14.8)], sg), AB+1.2, .16, .26); lines_on(B, [(sg*4.3, 7.5), (sg*2.3, 7.5)], AB, every=1.1)
        for z in (8.4, 10.2, 12.0, 13.6): bracket(B, (sg*(3.4 if z > 9 else 2.7), max(z, 8.9)), (sg*5.2, z), AB-.12, 1.4, .06)
        for z in (10.4, 12.6): B.tube([(sg*3.35, D5+1.4, z), (sg*5.0, AB-.2, z)], .09, 9, 'grey')
        for x, z, a in ((4.8, 13.2, 1.1), (4.8, 8.8, 2.2), (3.4, 8.0, 2.8)): target_post(B, sg*x, AB, z, sg*a)
        voicepipes(B, sg*5.1, AB, 12.4, sg*-pi/2, 3); signal12(B, sg*4.2, AB, 10.4, sg*2.0, 1.25); duckboard(B, sg*4.6, AB, 12.0, 1.0, 1.6); lookout(B, sg*4.3, AB, 14.3, sg*.7); phone(B, sg*3.42, AB+1.4, 13.2, sg*pi/2); speaker(B, sg*3.6, AB+1.7, 11.2, sg*pi/2); B.push(wall_at(B, AB+.12, TS, 1, .35, sg)); B.door(0, 0, 0, 'z+', .66, 1.6); B.pop()
    W0_, W1 = AB-.7, AB+2.6; B.prism(mirror(FH), W0_, W1, 'grey', top=False); deck_plate(B, mirror([(3.6, 13.4), (4.35, 13.9), (4.35, 16.9), (3.1, 18.9), (0, 19.5)]), W1+.05, .1); [B.tube([(x*1.003, v, z+.01) for x, z in mirror(FH)], .03, 5, 'grey', closed=True) for v in (W0_, AB+.95)]
    B.loft([[(x*k, v, 16.4+(z-16.4)*k) for x, z in mirror(FH)] for v, k in ((W0_-1.4, .66), (W0_, .99))], 'grey')
    for i, n in ((1, 3), (2, 3), (3, 4)):
        for k in range(n):
            for sg in (1, -1):
                t = (k+.5)/n if i != 3 else 1-(k+.5)/n*.97
                with B.at(wall_at(B, AB+1.6, FH, i, t, sg)): B.box(.6, .8, .05, 0, 0, .01, .02, 'grey'); B.cube(.45, .63, .03, 0, 0, .03, 'glass'); B.cube(.68, .04, .16, 0, .44, .08, 'grey'); B.cube(.45, .03, .03, 0, .0, .05, 'grey') if k % 2 else B.lathe([(.16, .046), (.14, .062), (0, .062)], 0, .04, 0, 'z', 16, 'glass')
    for sg in (1, -1): lines_on(B, [(sg*4.25, 14.0), (sg*4.25, 16.8), (sg*3.0, 18.75), (sg*.3, 19.4)], W1+.05, h=.8, wires=2, every=1.0); mushroom(B, sg*3.6, W1+.05, 16.0, .2, .5); target_post(B, sg*1.6, W1+.05, 18.2, sg*.3)
    platform(B, PM, MB_, 1.15, 14.0); platform(B, PT, TB, 1.25, 13.0)
    for sg in (1, -1):
        for z in (12.0, 13.4): bracket(B, (sg*2.6, z), (sg*5.7, z), MB_-.12, 1.8, .06)
        for z in (11.0, 13.0, 14.4): bracket(B, (sg*2.5, z), (sg*3.5, z), TB-.12, .9, .06)
        bracket(B, (sg*1.3, 9.5), (sg*1.3, 8.7), TB-.12, .7, .06); bracket(B, (sg*1.0, 16.7), (sg*1.0, 17.8), TB-.12, .9, .06); bracket(B, (sg*1.1, 16.6), (sg*1.1, 17.7), MB_-.12, 1.0, .06)
        # the small directors on the wings of the lookouts' platform, each a drum with its two arms
        x, z = sg*4.75, 13.0; B.lathe([(.7, 0), (.7, .1), (.5, .16), (.46, .7), (.8, .85), (.86, 1.1), (.86, 1.6), (.72, 1.9), (.4, 2.08), (0, 2.12)], x, MB_, z, 'y', 28, 'grey'); [B.lathe([(.2, 0), (.2, .9), (.25, .95), (.25, 1.25), (0, 1.28)], x, MB_+1.4, z+q*.7, 'z' if q > 0 else '-z', 14, 'grey') for q in (-1, 1)]; B.cube(.05, .3, .5, x+sg*.86, MB_+1.35, z, 'glass')
        target_post(B, sg*3.2, MB_, 15.6, sg*.8); target_post(B, sg*1.2, MB_, 17.2, sg*.3); target_post(B, sg*3.1, TB, 14.6, sg*1.0); target_post(B, sg*1.6, TB, 17.0, sg*.3); lookout(B, sg*3.1, TB, 10.4, sg*2.2); voicepipes(B, sg*2.3, TB, 16.6, pi-sg*.7, 2); phone(B, sg*3.6, TB+.6, 12.0, sg*-pi/2)
        for v, z, a0, a1 in ((TB-.4, 11.0, 3.4, 9.0), (AB+.7, 9.4, 5.4, 8.2)):
            B.tube([(sg*a0, v, z), (sg*lerp(a0, a1, .5), v+.02, z), (sg*a1, v+.06, z)], .07, 8, 'grey'); B.rod((sg*lerp(a0, a1, .72), v, z), (sg*(a0-.05), v-.8, z), .035, 6, 'grey'); B.rod((sg*lerp(a0, a1, .8), v, z), (sg*(a0-.05), v+.1, z+1.0), .03, 5, 'grey'); [B.box(.05, .12, .05, sg*lerp(a0, a1, k), v-.12, z, .01, 'dark') for k in (.45, .6, .75, .9)]
        # the pair of booms that hold her aerials clear of the foretop's front
        B.tube([(sg*1.1, TB+.1, 17.9), (sg*.35, TB+2.7, 23.6)], .07, 8, 'grey'); B.rod((sg*1.0, TB+1.3, 18.0), (sg*.6, TB+1.75, 21.4), .03, 5, 'grey')
    B.beam((-.45, TB+2.66, 23.6), (.45, TB+2.66, 23.6), .08, .08, 'grey')
    T1 = TB+1.3; g = [(1.6, 10.2), (2.3, 11.0), (2.3, 14.4), (1.4, 15.6), (0, 15.8)]; ring = lambda k, v: [(x*k, v, 13.0+(z-13.0)*k) for x, z in mirror(g)]; B.loft([ring(1, TB), ring(1, T1-.25), ring(.92, T1), ring(.6, T1+.05)], 'grey'); B.tube(ring(1.004, T1-.25), .03, 5, 'grey', closed=True); footband(B, mirror(g), TB)
    for i, t in ((1, .25), (1, .7), (2, .5), (3, .4)):
        for sg in (1, -1):
            with B.at(wall_at(B, TB+.95, g, i, t, sg)): B.box(.42, .2, .12, 0, 0, .03, .02, 'grey'); B.cube(.33, .09, .02, 0, 0, .1, 'black')
    zc = 12.6; B.lathe([(1.85, 0), (1.7, .1), (1.7, .4), (0, .4)], 0, T1, zc, 'y', 44, 'grey'); cupola(B, 0, T1+.35, zc, 5.25, True); y = T1+.35+2.5
    pole(B, (0, y, zc-.5), (0, y+7.6, zc-.5), table([(y, .2), (y+4, .13), (y+7.6, .05)]), 14); yard_on(B, y+6.0, zc-.4, 2.4, .06); [B.rod((q*.95, y+.1, zc-1.1), (0, y+2.6, zc-.5), .04, 6, 'grey') for q in (-1, 1)]; [B.rungs(q*1.35, T1+.7, y, zc-.6, X(q), .4, .3, .12) for q in (-1, 1)] if False else None
    # the ball directors abreast her tower, on flared posts from her bridge deck
    for sg in (1, -1):
        x, z = sg*5.6, 13.4; B.lathe([(1.0, D4), (1.0, 18.6), (1.3, 19.4), (1.75, 20.0), (1.75, 20.2), (0, 20.2)], x, 0, z, 'y', 40, 'grey'); sphere(B, x, 20.18, z, 1.85, 0, 1.3, 1.1); B.push(T(x, 0, z) @ RY(sg*pi/2)); B.rungs(0, D4+.3, 18.6, 1.0, 'z+', .4, .33, .13); B.pop(); tower_gear(B, x, z, 1.0, D4+.4, 18.6, (sg*.4, sg*2.6), rng)
        B.lathe([(.3, D4-3.0), (1.02, D4-2.2), (1.02, D4+.06)], x, 0, z, 'y', 36, 'grey')


# ---- her one funnel -------------------------------------------------------------------------------------------------------------------------
FZ = -3.9
def funnel_(out):
    A = P('Funnel'); out.append(A); h = [(3.4, -13.6), (4.7, -12.4), (4.7, 3.38)]; A.prism(mirror(h), D2-.01, D3-.05, 'grey', bottom=False, top=False); deck_plate(A, mirror([(3.5, -13.8), (4.85, -12.5), (4.85, 3.4)]), D3, .1); footband(A, mirror(h), D2); A.tube([(x*1.003, D2+.05, z) for x, z in mirror(h)], .045, 5, 'dark', closed=True)
    fit(A, h, D2, D3-.1, [(1, .06, 's'), (1, .15, 'g'), (1, .23, 'g'), (1, .34, 'd'), (1, .46, 's'), (1, .56, 'G'), (1, .7, 's'), (1, .8, 'd'), (1, .92, 's')]); [lines_on(A, [(s*4.75, 3.2), (s*4.75, -12.4), (s*3.5, -13.65), (s*.2, -13.65)], D3, every=1.7) for s in (1, -1)]
    b = lambda z: kf.bay(z, 4.1, 7.9); pl = [(0, -14.5), (3.6, -14.5), (4.6, -13.5), (4.6, -11.0), (4.1, -9.4)]+b(-6.3)+b(.5)+[(3.2, 2.6), (1.5, 3.9), (0, 4.0)]; kf.funnel(A, FZ, 6.9, 4.0, D3-.05, 26.4, 29.2, FL, pl, (-6.3, .5), 1, ups=(-.62, -.2), lx=6.5)
    n = [(2.7, -.6), (2.6, 1.2), (1.6, 2.2), (0, 2.6)]; A.prism(mirror(n), 26.6, 27.8, 'dark', bottom=False)                             # the fore half of it, plated over: her uptakes are all aft
    for sg in (1, -1):
        A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*S37[2][0], FL, S37[2][1], 'y', 32, 'grey'); A.tube([(sg*2.9, D3, -13.0), (sg*2.9, FL-.15, -13.3)], .16, 12, 'grey'); A.rod((sg*2.9, D3+.6, -13.0), (sg*.4, FL-.4, -11.0), .06, 6, 'grey'); bracket(A, (sg*1.2, -10.6), (sg*1.6, -14.1), FL-.12, 2.4, .06); ready_box(A, sg*1.2, FL, -12.4, .9, .75, .42, 0)
        for x, z in ((4.1, -11.6), (4.3, 2.6)): cowl(A, sg*x, D3, z, sg*1.2, .28, 1.5)


# ---- her boat deck, the after ball directors ----------------------------------------------------------------------------------
BD = [(11.25, -37.5), (11.25, -28.4), (10.3, -25.6), (6.3, -24.2), (6.3, -6.6), (7.1, -5.4), (7.1, 3.4), (0, 3.4)]
def boats(out):
    A = P('Boat_Deck'); out.append(A); o = mirror(BD); w = [(x-.25 if x else 0, z) for x, z in BD]; A.prism(mirror(w), D1-.01, D2-.08, 'grey', bottom=False, top=False); deck_plate(A, o, D2, .11); footband(A, mirror(w), D1); A.tube([(x*1.002, D1+.05, z) for x, z in mirror(w)], .045, 5, 'dark', closed=True)
    fit(A, w, D1, D2-.15, [(0, .12, 's'), (0, .34, 'd'), (0, .56, 's'), (0, .74, 'g'), (0, .9, 's'), (3, .05, 's'), (3, .14, 'g'), (3, .22, 'g'), (3, .33, 'd'), (3, .52, 's'), (3, .62, 'b'), (3, .72, 's'), (3, .83, 'd'), (3, .94, 's'), (5, .15, 's'), (5, .4, 'd'), (5, .7, 's')]); rails(A, [(x*.985, z) for x, z in o], D2, holes=[(0, -37.5, 11.4), (0, CZ, 7.2), (0, 3.4, 7.6)], every=1.8)
    for sg in (1, -1):
        seabee(A, sg*2.5, D2+.5, -23.4, 7.8, 2.4, 1.3); cradle(A, sg*2.5, D2, -23.4, 7.8, .55)
        F_ = P('Launches') if sg > 0 else F_; out.append(F_) if sg > 0 else None
        for z in (-21.4, -10.6): x = 17.1; v = on(x, z); F_.whaleboat(sg*x, v+.85, z, 8.8, 2.2, 1.05, yaw=0, cover=z > -15, gripes=(-2.6, 2.6)); [F_.side([(z+e-.1, v), (z+e+.1, v), (z+e+.08, v+1.0), (z+e-.08, v+1.0)], 1.7, sg*x, mat='grey') for e in (-2.5, 2.5)]
        x, z = sg*7.8, -27.4; A.lathe([(1.05, D2), (1.05, 14.0), (1.35, 14.8), (1.75, 15.5), (1.75, 15.7), (0, 15.7)], x, 0, z, 'y', 40, 'grey'); sphere(A, x, 15.68, z, 1.85, pi, 1.3, 1.1); A.push(T(x, 0, z) @ RY(sg*pi/2)); A.rungs(0, D2+.3, 14.0, 1.05, 'z+', .4, .33, .13); A.pop()
        A.lathe([(2.45, -.04), (2.45, .22), (2.3, .3), (0, .3)], sg*SD[3][0], D2, SD[3][1], 'y', 48, 'grey'); A.bolts(32, 2.38, sg*SD[3][0], D2+.22, SD[3][1], r=.026); ready_box(A, sg*5.0, D2, -28.2, 1.1, .85, .5, sg*pi/2); mushroom(A, sg*5.3, D2, -20.4, .28, .85); mushroom(A, sg*5.4, D2, -25.8, .26, .7); cowl(A, sg*5.5, D2, -11.8, sg*1.4, .28, 1.5); A.locker(sg*5.7, D2, -8.6, 1.2, .8, .5, sg*pi/2, 'grey')
        for z in (-19.0, -8.0): ready_box(A, sg*5.8, D2, z, .9, .75, .42, sg*pi/2)


def catapult_(out):
    """The girder across her waist, shooting to either beam: two lattice sides, their rails, the struts that carry its ends."""
    C = P('Catapult'); out.append(C); g, X, y0, y1 = .6, 10.9, RT_-.95, RT_-.12; n = 16; xs = [lerp(-X, X, i/n) for i in range(n+1)]; low = lambda x: y1-.3 if abs(x) > X-.05 else y0+max(0, abs(x)-7.0)*.13
    for s in (-1, 1):
        z = CZ+s*g; C.beam((-X, y1, z), (X, y1, z), .16, .14, 'grey'); C.tube([(x, RT_-.02, z) for x in (-X, X)], 1, mat='dark', sq=(.1, .07)); C.beam((-X, RT_-.07, z), (X, RT_-.07, z), .05, .1, 'grey')
        for a, b in zip(xs, xs[1:]): C.beam((a, low(a), z), (b, low(b), z), .12, .1, 'grey'); C.beam((a, y1, z), ((a+b)/2, (low(a)+low(b))/2, z), .06, .07, 'grey'); C.beam(((a+b)/2, (low(a)+low(b))/2, z), (b, y1, z), .06, .07, 'grey'); C.beam((b, low(b), z), (b, y1, z), .06, .06, 'grey')
    for a in xs: C.beam((a, y1, CZ-g), (a, y1, CZ+g), .08, .07, 'grey'); C.beam((a, low(a), CZ-g), (a, low(a), CZ+g), .07, .06, 'grey')
    for a, b in zip(xs, xs[1:]): C.beam((a, y1, CZ-g), (b, y1, CZ+g), .05, .05, 'grey')
    for q in (-1, 1):
        C.box(.35, .4, 1.5, q*(X+.1), y1-.12, CZ, .05, 'grey'); C.lathe([(.22, -.5), (.22, .5)], q*(X-.5), y1-.22, CZ, 'z', 16, 'dark'); C.cable([(q*1.0, y1-.1, CZ), (q*(X-.6), y1-.02, CZ)], .03) if False else None
        for x, v in ((5.9, D2), (2.0, D2)): C.box(.5, .1, 1.7, q*x, v+.05, CZ, .02, 'grey'); [C.beam((q*x, v, CZ+s*g), (q*x, low(x), CZ+s*g), .16, .16, 'grey') for s in (-1, 1)]
        [C.tube([(q*9.4, low(9.4), CZ+s*g), (q*7.0, D1, CZ+s*(g+.1))], .1, 10, 'grey') for s in (-1, 1)]; C.rod((q*8.2, lerp(D1, low(9.4), .5), CZ-g), (q*8.2, lerp(D1, low(9.4), .5), CZ+g), .05, 6, 'grey')
        C.lathe([(.5, -.9), (.5, .9)], q*3.9, D2+.75, CZ, 'x', 24, 'grey'); [C.ring(.52, .04, q*3.9+e, D2+.75, CZ, 'x', 24, 5, 'dark') for e in (-.7, 0, .7)]
    C.box(1.3, .5, .9, 0, D2+.3, CZ, .05, 'grey')


def cranes_(out):
    for sg, nm in ((1, 'Crane_P'), (-1, 'Crane_S')): C = P(nm); out.append(C); C.push(T(sg*6.05, 0, -4.0) @ RY(sg*-.02)); crane(C, 0, D2+.35, 0, 7.6, 3.2, sg); C.lathe([(1.05, D2-2.4), (1.05, D2+.0), (1.0, D2+.06), (1.0, D2+.35)], 0, 0, 0, 'y', 36, 'grey'); C.pop()


# ---- the trunk aft that carries her lamps and her mainmast --------------------------------------------------------------------------------
MZ = -34.0
def mast_trunk(out):
    N = P('Mainmast'); out.append(N); N.crease = 24; t = [(2.0, -36.0), (2.8, -35.2), (2.8, -29.2), (2.0, -28.2)]; r = lambda k, v: [(x*k, v, -32.1+(z+32.1)*k) for x, z in mirror(t)]
    N.loft([r(1.12, D2), r(1.04, D2+1.0), r(1, D2+2.4), r(1, ML-3.0), r(1.28, ML-.1)], 'grey'); N.tube(r(1.125, D2+.05), .045, 5, 'dark', closed=True); [N.tube(r(1.004, v), .026, 4, 'grey', closed=True) for v in (14.2, 16.4, 18.3)]; fit(N, [(x, z) for x, z in t], D2+2.4, D2+4.6, [(1, .2, 's'), (1, .5, 'g'), (1, .8, 's'), (0, .5, 'p')]); fit(N, t, D2+4.7, D2+7.0, [(1, .3, 's'), (1, .7, 's')])
    o = [(0, -37.0), (3.6, -37.0), (4.7, -35.9), (4.7, -33.2), (3.7, -31.8), (3.8, -30.4), (4.9, -29.7), (4.9, -27.4), (4.1, -26.6), (0, -26.4)]; m = o+[(-x, z) for x, z in o[1:-1][::-1]]; deck_plate(N, m, ML, .12, 'dark'); shield(N, m, ML-.12, ML+.95, closed=True, every=1.2)
    for sg in (1, -1):
        LAMPS.append((sg*3.35, ML+.02, -28.5, sg)); N.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*S37[3][0], ML, S37[3][1], 'y', 32, 'grey'); [bracket(N, (sg*2.8, z), (sg*4.5, z), ML-.12, 1.7, .06) for z in (-35.0, -33.4, -29.4)]; N.rungs(sg*2.8, D2+2.6, ML-3.2, -31.0, 'x+' if sg > 0 else 'x-', .42, .33, .12); ready_box(N, sg*1.3, ML, -36.3, .9, .75, .42, pi); mushroom(N, sg*1.5, ML, -30.6, .22, .6); target_post(N, sg*1.5, ML, -27.0, sg*.3)
        N.tube([(sg*2.3, ML, -36.2), (sg*.24, 34.6, MZ-.2)], .15, 12, 'grey') if False else N.tube([(sg*2.3, ML, -31.6), (sg*.24, 34.0, MZ+.2)], .16, 12, 'grey'); N.lathe([(.36, 0), (.36, .08), (.24, .16), (.22, .4)], sg*2.3, ML, -31.6, 'y', 18, 'grey')
    pole(N, (0, ML-1.0, MZ), (0, 38.6, MZ), table([(20, .46), (30, .4), (38.6, .3)]), 22); N.lathe([(.8, 0), (.8, .1), (.55, .2), (.5, .5), (0, .5)], 0, ML, MZ, 'y', 28, 'grey'); pole(N, (0, 37.4, MZ-.44), (0, 53.8, MZ-.44), table([(37.4, .26), (47, .17), (53.8, .05)]), 14); [N.cube(.34, .14, .7, 0, v, MZ-.2, 'grey') for v in (37.7, 38.4)]
    yard_on(N, 39.0, MZ+.2, 6.4, .09); yard_on(N, 49.4, MZ-.3, 2.0, .05); o = [(0, -36.1), (1.2, -35.9), (1.7, -35.0), (1.7, -33.2), (1.1, -32.4), (0, -32.2)]; m = o+[(-x, z) for x, z in o[1:-1][::-1]]; deck_plate(N, m, 30.4, .1, 'dark'); shield(N, m, 30.3, 31.6, closed=True, every=1.0); N.loft([[(x*k, v, MZ+(z-MZ)*k) for x, z in m] for v, k in ((29.4, .3), (30.3, .97))], 'grey')
    N.tube([(0, 33.6, MZ-.4), (0, 41.0, MZ-8.4)], .1, 9, 'grey'); N.rod((0, 39.4, MZ-.4), (0, 41.0, MZ-8.3), .03, 5, 'rail'); N.rod((0, 39.4, MZ-.4), (0, 37.4, MZ-4.5), .03, 5, 'rail'); [N.lathe([(.42, -.06), (.5, -.05), (.5, .05), (.42, .06)], 0, v, MZ, 'y', 22, 'grey') for v in (25.4, 33.6, 36.0, 38.5)]; N.rungs(0, ML+.6, 37.4, MZ+.4, 'z+', .4, .34, .14); tower_gear(N, 0, MZ, .44, ML+.6, 29.0, (pi-.5, pi+.5), random.Random(6))


# ---- her hangars, either side of the after house -------------------------------------------------------------------------------------------------------
HG = [(0, -50.8), (3.2, -51.3), (5.6, -52.8), (7.0, -55.2), (7.2, -56.6), (12.4, -56.6), (13.0, -56.0), (13.3, -37.6), (0, -37.6)]
def hangars(out):
    A = P('Hangars'); out.append(A); A.crease = 24; o = HG[1:-1]; H = mirror(o); A.prism(H, lambda x, z: on(x, z)-.06, D2-.08, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .045, 5, 'dark', closed=True); footband(A, H, on); deck_plate(A, mirror([(x*1.006, z-(.1 if z < -45 else 0)) for x, z in o]), D2-.01, .1)
    a = o.index((13.0, -56.0)); fit(A, o, on, 8.6, [(a, .08, 's'), (a, .2, 'd'), (a, .34, 's'), (a, .46, 'g'), (a, .54, 'g'), (a, .68, 's'), (a, .8, 'd'), (a, .92, 's'), (0, .5, 's'), (1, .4, 's')]); fit(A, o, 8.7, D2-.1, [(a, .1, 's'), (a, .24, 'G'), (a, .4, 's'), (a, .55, 'G'), (a, .7, 's'), (a, .86, 's')]); A.tube([(x*1.002, 8.7, z) for x, z in H], .028, 4, 'grey', closed=True)
    for sg in (1, -1):
        x = sg*9.85; b = on(9.8, -56.6); A.cube(4.6, 4.2, .1, x, b+2.15, -56.62, 'grey'); [A.cube(4.5, .05, .06, x, b+.3+.36*i, -56.69, 'grey') for i in range(11)]; [A.beam((x+e*2.4, b, -56.7), (x+e*2.4, b+4.45, -56.7), .18, .18, 'grey') for e in (-1, 1)]; A.beam((x-2.5, b+4.5, -56.75), (x+2.5, b+4.5, -56.75), .22, .3, 'grey')
        lines_on(A, [(sg*13.2, -37.8), (sg*12.95, -48.4)], D2, every=1.7); A.rungs(sg*12.4, D1+.2, D2-.1, -37.6, 'z+', .42, .33, .12)
        # the folding cranes laid along the roof's edge, that would swing an aircraft in
        C0, C1 = (sg*12.2, D2, -54.6), (sg*12.2, D2, -45.0); A.lathe([(.5, 0), (.5, .1), (.3, .2), (.26, .62), (0, .64)], *C0, 'y', 22, 'grey'); [A.beam((C0[0]+e, D2+v, C0[2]), (C1[0]+e*.5, D2+v, C1[2]), .07, .07, 'grey') for e in (-.22, .22) for v in (.3, .56)]
        for i in range(10): t0, t1 = i/10, (i+1)/10; z0, z1 = lerp(C0[2], C1[2], t0), lerp(C0[2], C1[2], t1); [A.beam((C0[0]+e, D2+.3, z0), (C0[0]+e, D2+.56, z1), .035, .035, 'grey') for e in (-.2, .2)]
        A.box(.6, .3, .3, C1[0], D2+.16, C1[2], .03, 'grey')
        for x, z, r, hh in ((11.0, -40.4, .4, .9), (6.4, -46.0, .3, .6), (8.8, -43.4, .36, .85)): mushroom(A, sg*x, D2, z, r*.8, hh)
        for x, z, a_ in ((9.6, -39.6, 0), (6.0, -40.2, sg*pi/2)): ready_box(A, sg*x, D2, z, 1.1, .9, .5, a_)
        hatch(A, sg*9.4, D2, -46.6, 1.0, 1.4); cowl(A, sg*7.0, D2, -42.6, sg*1.4, .28, 1.4)


def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 24; a = [(1.9, -47.6), (3.7, -46.6), (4.1, -45.9), (4.1, -36.4)]; A.prism(mirror(a), D2-.01, AH-.08, 'grey', bottom=False, top=False); A.tube([(x*1.003, D2+.05, z) for x, z in mirror(a)], .045, 5, 'dark', closed=True); footband(A, mirror(a), D2); A.tube([(x*1.003, 14.1, z) for x, z in mirror(a)], .028, 4, 'grey', closed=True)
    fit(A, a, D2, 14.0, [(0, .5, 's'), (2, .1, 's'), (2, .24, 'd'), (2, .4, 's'), (2, .52, 'g'), (2, .62, 'g'), (2, .78, 's'), (2, .92, 's')]); fit(A, a, 14.0, AH-.2, [(0, .5, 's'), (2, .12, 's'), (2, .32, 's'), (2, .54, 'G'), (2, .8, 's')])
    d = [(2.1, -48.2), (4.2, -47.2), (4.8, -46.2), (4.8, -40.6), (5.6, -39.8), (6.3, -39.2), (6.3, -37.0), (5.8, -36.4)]; deck_plate(A, mirror(d), AH, .11); knees(A, [(4.1, -45.6), (4.1, -37.0)], AH-.11, .7, 1.8, .6); [bracket(A, (sg*4.1, z), (sg*6.1, z), AH-.12, 1.8, .06) for sg in (1, -1) for z in (-39.0, -37.2)]
    q = [(x-.05, z) for x, z in d[::-1]]; q = q[1:]; s = q+[(-x, z) for x, z in q[::-1]]; shield(A, s, AH-.11, AH+1.05, every=1.15); lines_on(A, [(5.7, -36.5), (.0, -36.5), (-5.7, -36.5)], AH, every=1.5)
    c = [(1.6, -46.8), (2.7, -45.9), (3.0, -43.8), (3.0, -42.0), (2.1, -40.9), (0, -40.7)]; r_ = lambda v, k: [(x*k, v, -43.6+(z+43.6)*k) for x, z in mirror(c)]; A.loft([r_(AH, 1), r_(AH+.7, .985), r_(AH+.95, .84), r_(AH+1.0, .5)], 'grey'); A.tube(r_(AH+.7, .99), .04, 5, 'grey', closed=True); A.tube(r_(AH+.08, 1.01), .05, 5, 'dark', closed=True)
    A.lathe([(1.85, 0), (1.7, .1), (1.7, .4), (0, .4)], 0, AH+.95, -43.3, 'y', 44, 'grey'); cupola(A, 0, AH+1.3, -43.3, 5.25, True, -1); y = AH+1.3+2.5; pole(A, (0, y, -42.9), (0, y+6.6, -42.9), table([(y, .16), (y+6.6, .05)]), 12)
    for sg in (1, -1):
        A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*S37[4][0], AH, S37[4][1], 'y', 32, 'grey'); target_post(A, sg*3.9, AH, -45.8, sg*2.2); target_post(A, sg*1.5, AH, -47.6, sg*2.9); lookout(A, sg*4.2, AH, -42.0, sg*pi/2); voicepipes(A, sg*3.3, AH, -47.0, sg*.7, 3); ready_box(A, sg*2.8, AH, -38.0, .9, .75, .42, sg*pi/2); stand_box(A, sg*4.5, AH, -44.4, sg*-pi/2, 0); mushroom(A, sg*1.5, AH, -39.2, .28, .8); A.rungs(sg*4.1, D2+.3, AH-.1, -41.6, 'x+' if sg > 0 else 'x-', .42, .33, .12)


# ---- the rings of her upper deck's 12.8 cm ----------------------------------------------------------------------
def rings(out):
    A = P('Gun_Rings'); out.append(A)
    for sg in (1, -1):
        for x, z, v, _ in SU: r = 2.15; A.lathe([(r, on(x, z)-.1), (r, v-.3), (r+.13, v-.18), (r+.13, v-.1), (0, v-.1)], sg*x, 0, z, 'y', 48, 'grey'); A.tube([(sg*x+(r+.02)*math.sin(t), on(x+sg*r*math.sin(t), z)+.03, z+(r+.02)*math.cos(t)) for t in [2*pi*k/44 for k in range(44)]], .045, 5, 'grey', closed=True)
        x, z = S37[5][0], S37[5][1]; v = on(x, z); A.lathe([(1.05, v-.1), (1.05, v+.4), (.95, v+.5), (.95, v+.56), (0, v+.56)], sg*x, 0, z, 'y', 32, 'grey'); [ready_box(A, sg*x+q*1.9, on(x+q*1.9, z), z+1.6, .9, .75, .42, 0) for q in (-1, 1)]
        A.wall([(sg*x+2.3*math.sin(t), z+2.3*math.cos(t)) for t in [lerp(.35, 2*pi-.35, i/28) for i in range(29)]], lambda a, b: on(a, b)-.03, lambda a, b: v+1.25, .05); A.tube([(sg*x+2.3*math.sin(t), v+1.25, z+2.3*math.cos(t)) for t in [lerp(.35, 2*pi-.35, i/28) for i in range(29)]], .045, 6, 'grey')


def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((48, 4), (-6, -26), (-37, -62)): K_.lines(F, FR(a), FR(b), 1.8)
    K_.gear(F, [FR(z) for z in (41.0, 15.6, -26, -50)], [FR(z) for z in (44.6, 27.8, 9.4, -40.6)])
    for sg in (1, -1):
        for x, z, r, hh in ((12.6, 41.6, .45, 1.05), (15.6, 28.0, .4, 1.0), (15.6, 6.4, .4, 1.0), (15.4, -44.4, .45, 1.1), (15.0, -52.4, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((14.4, 44.0), (15.8, -48.0), (16.0, 11.0)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5)
        F.locker(sg*10.2, on(10.2, 41.2), 41.2, 1.5, .95, .6, sg*pi/2, 'grey'); bx, bz = 16.6, 20.4; v = on(bx, bz); F.whaleboat(sg*bx, v+.75, bz, 8.4, 2.1, 1.05, yaw=0, cover=False, gripes=(-2.6, 2.6)); [F.side([(bz+e-.1, v), (bz+e+.1, v), (bz+e+.08, v+.95), (bz+e-.08, v+.95)], 1.6, sg*bx, mat='grey') for e in (-2.5, 2.5)]
        for e in (-3.4, 3.4): px, pz = sg*(ME(bz+e)-.45), bz+e; v = on(16, pz); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], px, v, pz, 'y', 14, 'grey'); F.tube([(px, v+.2, pz), (px, v+2.4, pz), (px-sg*.25, v+2.95, pz), (px-sg*.7, v+3.2, pz), (px-sg*1.3, v+3.15, pz)], .085, 9, 'grey')


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        for x, z, r, hh in ((11.8, -69.6, .5, 1.15), (10.6, -87.0, .45, 1.05), (4.6, -98.4, .4, 1.0), (4.4, -108.8, .45, 1.05), (4.4, -124.4, .36, .95), (11.6, -76.0, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z, l in ((2.4, -95.6, 1.6), (6.6, -90.4, 1.4), (3.4, -112.6, 1.5), (9.0, -82.4, 1.4)): hatch(F, sg*x, on(x, z), z, 1.05, l)
        capstan(F, sg*3.0, -103.4, .8); F.locker(sg*7.4, on(7.4, -104.0), -104.0, 1.6, .95, .6, sg*pi/2, 'grey'); cable_drum(F, sg*6.0, on(6.0, -109.6), -109.6, 0.0, .72, 1.1); ready_box(F, sg*4.4, on(4.4, -90.8), -90.8, 1.1, .85, .5, 0)
        F.lathe([(.14, 0), (.11, .8), (0, .82)], sg*6.8, on(6.8, -106.6), -106.6, 'y', 12, 'grey'); F.handwheel(.3, sg*6.8, on(6.8, -106.6)+.92, -106.6, ax='y', mat='dark', knob=False)
    F.cable([(1.6+i*.3, on(2, -120)+.14, -115.6-i*.66) for i in range(9)], .09); F.lathe([(.5, 0), (.5, .14), (.34, .26), (.22, .26), (.22, .02), (0, .02)], 1.6, on(1.6, -115.2), -115.2, 'y', 22, 'grey')
    z = -108.6; v = on(0, z); F.loft([[(-.8, v, z-1.4), (.8, v, z-1.4), (.8, v+.5, z-1.4), (0, v+.95, z-1.4), (-.8, v+.5, z-1.4)], [(-.8, v, z+1.4), (.8, v, z+1.4), (.8, v+.5, z+1.4), (0, v+.95, z+1.4), (-.8, v+.5, z+1.4)]], 'wood')
    for q in (-1, 1):
        for e in (-.9, -.3, .3, .9): F.push(T(q*.4, v+.73, z+e) @ RZ(q*-.512)); F.cube(.52, .03, .48, 0, .0, 0, 'wood'); F.cube(.4, .03, .36, 0, .02, 0, 'glass'); F.pop()
    K_.lines(F, FR(-62), FR(-131), 1.8); K_.gear(F, [FR(z) for z in (-68, -85, -101, -116, -128)], [FR(z) for z in (-76, -93.4, -122)]); o = [(ME(z)-.12, z) for z in (-131, -133.4, -135.4, -137.0, -138.1)]; lines_on(F, o+[(0, -138.6)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.6)
    a = -137.1; F.tube([(0, on(0, a), a), (0, on(0, a)+6.0, a-1.5)], .065, 9, 'grey'); [F.rod((q*.7, on(.7, a), a+1.2), (0, on(0, a)+2.1, a-.48), .03, 5, 'grey') for q in (-1, 1)]; F.lathe([(.1, 0), (.1, .1), (0, .15)], 0, on(0, a)+6.0, a-1.5, 'y', 10, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); zm = MZ-.44; yt = TB+1.3+.35+2.5
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    span((0, 53.6, zm), (0, yt+7.5, 12.1), .8); span((0, yt+7.5, 12.1), (0, TB+2.72, 23.6), .15); span((0, AH+10.3, -42.9), (0, 38.0, MZ-.4), .1)
    for q in (-1, 1):
        span((q*6.1, 39.0, MZ+.2), (q*2.3, yt+6.0, 12.2), .8); span((q*4.0, 39.0, MZ+.2), (q*1.5, yt+6.0, 12.2), .8); span((q*1.9, 49.4, MZ-.3), (q*.8, yt+6.0, 12.2), .8)
        w.rod((q*.2, 37.4, MZ), (q*4.6, ML+.95, -35.6), .018, 4, 'rail'); w.rod((q*.06, 49.2, MZ-.3), (q*6.2, 39.05, MZ+.2), .012, 3, 'rail'); w.rod((q*.3, 37.2, MZ), (q*4.7, AH+1.05, -45.6), .016, 4, 'rail')
        for t in (.5, .65, .8, .94): w.rod((q*9.0*t, TB-.4, 11.0), (q*(4.7+1.4*(t-.5)), AB+1.2, 9.4), .008, 3, 'rail')
        for t in (.5, .7, .9): w.rod((q*6.4*t, 38.9, MZ+.2), (q*(3.2+2.8*(t-.5)), ML+.95, -33.0), .008, 3, 'rail')
