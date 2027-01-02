"""Steel Currents: Naval Battles. KMS Hannover (Remodeled): the H class as the owner's pictures have her, a battleship ordered under a letter and never built. Eight
50.8 cm in four twins, two twin 3.7 cm in round tubs on the roofs of Bruno and Caesar, thirty-two 12.8 cm in sixteen twins along two decks, ten 3.7 cm twins and
fourteen 2 cm twins in all.

Her hull (hannover_lines.py), her two funnels, tower, block of a bridge house and after control, her boats, masts and the gear on her decks were traced off five
pictures through a solved camera each (hannover_up.py draws what stands above her weather deck). *Worked out*: her 50.8 cm turrets, of which only the calibre was ever
settled, her 12.8 cm and her light guns, which are the game's own. Metres: z from her middle, y from her waterline. Her big searchlights are the game's own
(shared/lampSeats.js)."""
from common import *
from decks import Deck
from kriegsmarine import *
from parts import bilge_keel, rudder
import kriegsmarine as km
import kurfurst as kf
import hannover_up as up
from hannover_up import plate_, rail_, deck_, arc, both, ladder, reel, chest, boxes, louvre, ringbuoy, launch
from traced import body as body_
from scharnhorst_up import ringbuoy
from hannover_lines import L, STATIONS, STERN, M as FEET, F as FR

CAM = .012; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
LAMPS = []; D1 = up.D1; DRT = 10.5; S2_ = (1, -1)

# ---- her mountings ------------------------------------------------------------------------------------------
def tubbed(b, g):
    "the 3.7 cm twin in the round tub it rides in on a turret's roof"
    n = 48; r = 1.78; q = [(r*math.sin(2*pi*i/n), r*math.cos(2*pi*i/n)) for i in range(n)]; b.lathe([(0, 0), (r-.02, 0), (r-.02, .1), (0, .1)], ax='y', seg=n, mat='dark'); b.wall(q, lambda x, z: 0, lambda x, z: 1.05, .07, closed=True); b.tube([(x, 1.05, z) for x, z in q], .05, 6, 'grey', closed=True); b.tube([(x, .04, z) for x, z in q], .06, 6, 'grey', closed=True)
    with b.at(T(0, .1, 0)), g.at(T(0, .1, 0)): ty, tz = km.flak37m(b, g)
    return ty+.1, tz
def plain(p, house):
    "a mounting in the ship's own light grey, the flat of its roof dark, as the pictures have her"
    if 'slate' not in p.mats: return
    for q in ('grey', 'deck'): p.mats.append(q) if q not in p.mats else None
    a, b, c = (p.mats.index(q) for q in ('slate', 'grey', 'deck'))
    for i, f in enumerate(p.F):
        if p.M[i] != a: continue
        v = [Vector(p.V[j]) for j in f]; n = Vector((0, 0, 0))
        for u, w in zip(v[1:], v[2:]): n += (u-v[0]).cross(w-v[0])
        p.M[i] = c if house and n.length > .9 and abs(n.y) > .985*n.length and v[0].y > 1.2 else b
def less(k, f):
    "one of the yard's guns at another size"
    def g_(b, g):
        M_ = Matrix.Scale(k, 4)
        with b.at(M_), g.at(M_): ty, tz = f(b, g)
        for p in (b, g): plain(p, p is b)
        return ty*k, tz*k
    return g_
KINDS = {**km.KINDS, 'aa37t': (tubbed, 2), **{n: (less(k, km.KINDS[n][0]), 2) for n, k in (('t508', .86), ('t508a', .86), ('dp128', .78))}}      # (to the size they have in the pictures)
TT = [(70.6, 6.6), (51.3, 9.95), (-59.4, 9.95), (-78.6, 6.4)]; RR = 6.15
S12 = [(11.0, 17.0, D1+.26, 0), (13.2, -1.2, D1+.26, 0), (8.8, 27.9, None, 0), (15.5, 5.6, None, 0), (15.4, -24.3, None, pi), (10.7, -38.8, None, pi), (12.2, -19.8, D1+.26, pi), (9.5, -29.0, D1+.26, pi)]
S12 = [(x, z, on(x, z)+.24 if v is None else v, a) for x, z, v, a in S12]
S37 = [(5.9, 22.2, up.R1+.74, .5), (5.95, -39.2, 12.56, 2.2)]
S20 = [(12.9, 70.8, None, .6), (4.5, 43.2, 8.0, .6), (4.0, 23.2, 24.4, .9), (3.2, -2.0, 17.6, 1.9), (3.4, -26.2, 17.9, 1.9), (5.85, -47.6, D1, 1.9), (8.0, -101.4, None, 2.4)]
up.GUNS.update({'dp128': S12, 'aa37g': S37, 'aa20z': S20}); RT = 3.15                                                                                 # the roof of a turret over its seat
SEATS = [('t508a', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t508', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t508', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('t508', 'Turret_4', 0, TT[3][1], TT[3][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, v, a) in enumerate(S12): SEATS.append(('dp128', f'Five_{s}{i+1}', sg*x, v, z, a))
    for i, (x, z, v, a) in enumerate(S37): SEATS.append(('aa37m', f'Flak37_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, (x, z, v, a) in enumerate(S20): SEATS.append(('aa20z', f'Flak20_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.05, z, sg*a))
SEATS += [('aa37m', 'Flak37_Bow', 0, on(0, 99.6)+.2, 99.6, 0), ('aa37m', 'Flak37_Stern', 0, on(0, -111.1)+.2, -111.1, pi)]
ROOF = [('Flak37_B1', 1, 1.55), ('Flak37_B2', 1, -2.15), ('Flak37_C1', 2, 2.8), ('Flak37_C2', 2, -1.1)]                          # (which turret, how far before its middle as the ship lies)
SEATS += [('aa37t', n, 0, TT[i][1]+RT, TT[i][0]+d, 0 if i == 1 else pi) for n, i, d in ROOF]

SHEET = {'main': ['t508a', 't508'], 'sec': ['dp128'], 'names': ['Anton', 'Bruno', 'Caesar', 'Dora'], 'on': {n: 'Bruno' if i == 1 else 'Caesar' for n, i, _ in ROOF}, 'aa': [
    ('aa37t', '3.7 cm Flak M42 twin', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Ten 3.7 cm twins: two in tubs on each of Bruno\'s and Caesar\'s roofs, riding them round,']),
    ('aa37m', '3.7 cm Flak M42 twin', 37, .75, 3200, 'aa37', (-.157, 1.484), ['the others by her tower, by her after control, on her forecastle and right aft.']),
    ('aa20z', '2 cm C/38 twin', 20, .12, 2000, 'aa2', (-.17, 1.57), ['And fourteen 2 cm twins, up her tower, on both funnels and along her decks.'])]}
VIEWS = {**kf.VIEWS, 'mid': ((52, 34, 14), (0, 13, -10), 48), 'mid2': ((-50, 34, -48), (0, 13, -20), 44), 'fun': ((34, 40, -44), (0, 16, -14), 44), 'after': ((38, 34, -88), (0, 13, -44), 38), 'cat': ((30, 24, -2), (0, 12, -18), 40)}


def build():
    LAMPS.clear(); up.LAMPS.clear(); up.MD = on; out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=48, camber=CAM, across=12, paint=lambda z: 'wood' if z < 136.4 else 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); barbettes(out); up.deck_one(out); up.house(out); up.tower_(out); up.funnels(out); up.boats(out); up.cranes(out); up.track(out); up.after_house(out); up.mainmast(out); waist(out); quarterdeck(out); rigging(out)
    LAMPS.extend(up.LAMPS); return out, stand(out, SEATS, KINDS, crease_by={'t508': 28, 't508a': 28, 'dp128': 28})


# ---- below her waterline: four shafts, two rudders ------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(9.0*m, FR(-72), 4.2*m, 9.0*m, FR(-105.0), 3.25*m, ((FR(-102.9), 5.2*m, 9.0*m),), 11.0), (3.7*m, FR(-86), 3.4*m, 3.7*m, FR(-112.3), 3.5*m, ((FR(-110.3), 1.2*m, 3.7*m),), 11.0)])
    R = []
    for i in range(22):
        z = lerp(-58, -108.0, i/21); b = table([(-108.0, -5.6), (-104.4, -9.0), (-102.4, -10.45), (-58, -10.45)])(z); t = table([(-108.0, .1), (-104, .4), (-96, .75), (-58, .8)])(z); h = L.y(L.foot(FR(z)))+.4; R.append([(t, b, z), (t*1.25, h, z), (-t*1.25, h, z), (-t, b, z)])
    K.loft(R, 'hull')
    for s in (1, -1):
        with K.at(T(s*3.6, -3.6, 0) @ RZ(s*-.06) @ T(0, 3.6, 0)): rudder(K, [(-8.3, -119.3), (-5.6, -118.9), (-2.4, -118.7)], [(-8.5, -123.2), (-5.6, -124.1), (-2.0, -124.5)], .8, x=0); K.lathe([(.48, -3.4), (.48, -1.6)], 0, 0, -120.4, 'y', 20, 'hull')
    bilge_keel(K, L, -46, 30, y=lambda z: -9.3+.0009*abs(z+7)**1.75, d=.95)



# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-138.4, 138.4, i/160) for i in range(161)]
    for s in S2_:
        F.tube([(s*(ME(z)+.015), L.sheer(z)+.012, z) for z in zz], .06, 6, 'grey')
        # her anchor, lying in a tray let into the deck's edge: a fat lip swelling out of her side under its crown, the shank run in and aft to the cable, a fluke folded back each side of it
        z = 125.0; v = L.sheer(z); E = Vector((ME(z), v, z)); c = Vector((3.95, v, 119.6)); yaw = math.atan2(s*(c.x-E.x), c.z-E.z)
        n_, m_ = 30, 14; R = []
        for i in range(n_+1):
            t = i/n_; c_ = lerp(127.4, 121.6, t); k = math.sin(pi*t**.8)**.7 if 0 < t < 1 else 0; y_ = L.sheer(c_); R.append([(s*(L.half(c_, y_+.1-1.9*(1-math.cos(a))/2*1.0)-.12+(.12+.85*k)*math.sin(a)), y_+.1+.12*k-(.25+1.75*k)*(1-math.cos(a))/2, c_) for a in [pi*q/m_ for q in range(m_+1)]])
        body_(F, R, 'grey')
        with F.at(T(s*E.x, v, E.z) @ RY(yaw)):
            F.prism([(-1.25, -.5), (1.25, -.5), (1.15, 2.4), (.5, 5.9), (-.5, 5.9), (-1.15, 2.4)], -.02, .16, 'grey'); [F.tube([(q*1.2, .2, -.4), (q*1.1, .2, 2.4), (q*.47, .2, 5.8)], .1, 8, 'grey') for q in S2_]
            F.loft([[(a*.3*w, .36+b*.26*w, c_) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for c_, w in ((-.9, 1.0), (1.5, .9), (4.6, .62), (4.7, .5))], 'grey', caps=True); F.ring(.3, .08, 0, .42, 4.95, 'x', 22, 8, 'dark')
            F.loft([[(a*w, .36+b*h, c_) for a, b in ((-1, -.7), (-.8, -1), (.8, -1), (1, -.7), (1, .7), (.8, 1), (-.8, 1), (-1, .7))] for c_, w, h in ((-1.25, .8, .3), (-1.05, .98, .44), (-.55, .98, .44), (-.4, .8, .32))], 'grey', caps=True)
            for q in S2_: F.loft([[(q*x_+a*w, y_+b*h, c_) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for x_, y_, c_, w, h in ((.95, .42, -.9, .2, .34), (1.02, .55, .3, .26, .2), (.95, .68, 1.3, .2, .13), (.78, .78, 2.1, .03, .04))], 'grey', caps=True)
        # two rows of scuttles right aft, and under her forecastle
        for z0, z1, n, v in ((-84, -133, 22, 4.15), (-108, -131, 9, 2.75), (96, 122, 12, 4.3), (100, 120, 7, 2.9)): [side_port(F, L, s, c, v+max(0, (L.sheer(c)-5.5)*.5), .17) for c in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        # a boom housed along her side aft
        q = [(s*(L.half(c, 4.75)+.3), 4.75, c) for c in [lerp(-113, -122.8, i/6) for i in range(7)]]; F.tube(q, .15, 10, 'grey'); [F.cube(.6, .14, .18, a_-s*.2, b_-.2, c_, 'grey') for a_, b_, c_ in q[::3]]; q = [(s*(L.half(c, 4.3)+.3), 4.3, c) for c in [lerp(74.8, 64.9, i/6) for i in range(7)]]; F.tube(q, .15, 10, 'grey'); [F.cube(.6, .14, .18, a_-s*.2, b_-.2, c_, 'grey') for a_, b_, c_ in q[::3]]
    # the spare anchor hung at her stem's head, its flukes back along her bows, and the one at her port quarter
    y = 7.0; z = L.z(L.stem((y+DRT)*FEET)); F.loft([[(a*w, y+b*h, c) for a, b in ((-1, -.7), (-.8, -1), (.8, -1), (1, -.7), (1, .7), (.8, 1), (-.8, 1), (-1, .7))] for c, w, h in ((z+.72, .75, .36), (z+.55, .92, .5), (z+.1, .92, .5), (z-.05, .75, .4))], 'grey', caps=True); F.lathe([(.5, 0), (.62, .12), (.5, .24), (.3, .2), (0, .1)], 0, y+.75, z-.05, 'z', 26, 'grey'); F.beam((0, y, z+.35), (0, y+.95, z+.1), .26, .26, 'grey')
    for q in S2_: F.loft([[(q*x_+a*w, y_+b*h, c) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for x_, y_, c, w, h in ((.86, y, z+.3, .15, .42), (1.05, y-.1, z-.8, .12, .36), (1.22, y-.2, z-1.9, .08, .22), (1.3, y-.28, z-2.7, .02, .04))], 'grey', caps=True)
    z = -131.6; v = L.sheer(z)-1.3; x = L.half(z, v)
    with F.at(T(x+.1, v, z) @ RY(pi/2+math.atan2(L.half(z+.6, v)-L.half(z-.6, v), 1.2))): F.beam((-1.4, 0, .16), (1.0, .2, .16), .2, .22, 'grey'); F.tube([(.75, .9, .16), (1.1, .55, .18), (1.15, .1, .18), (1.0, -.4, .18), (.55, -.75, .16)], .17, 9, 'grey'); F.lathe([(.42, -.05), (.52, .05), (.42, .14), (.3, .1), (0, .05)], -1.5, 0, 0, 'z', 22, 'grey')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def drumhead(F, x, z, k=1.0):
    "a capstan as the pictures have it: a broad ribbed drum on a dark ring"
    v = on(x, z); F.lathe([(1.35*k, -.03), (1.35*k, .06), (0, .06)], x, v, z, 'y', 36, 'dark'); F.lathe([(1.0*k, .05), (1.0*k, .2), (.78*k, .28), (.7*k, .5), (.78*k, .74), (.96*k, .82), (.96*k, .95), (.5*k, 1.02), (0, 1.02)], x, v, z, 'y', 36, 'grey'); [F.beam((x+.72*k*math.cos(t), v+.28, z+.72*k*math.sin(t)), (x+.8*k*math.cos(t), v+.76, z+.8*k*math.sin(t)), .1, .1, 'grey') for t in [2*pi*i/12 for i in range(12)]]
def scuttle(F, x, z, w=1.1, l=1.5): F.box(w+.2, .16, l+.2, x, on(x, z)+.07, z, .03, 'grey'); F.box(w, .1, l, x, on(x, z)+.18, z, .03, 'grey')
def bollards(F, s, z): x = s*(ME(z)-1.15); v = on(abs(x), z); a = math.atan2(ME(z-1)-ME(z+1), 2.0); F.push(T(x, v, z) @ RY(-s*a)); F.box(.9, .1, 2.5, 0, .04, 0, .03, 'dark'); [F.lathe([(.38, .05), (.34, .12), (.34, .74), (.41, .82), (.41, .94), (.3, 1.0), (0, 1.0)], 0, 0, e, 'y', 24, 'dark') for e in (-.72, .72)]; F.pop()
def capstans(F, x, z):
    "a pair of dark warping heads with the gear between them, on a plate"
    v = on(x, z); F.box(1.9, .18, 2.9, x, v+.06, z, .04, 'dark'); [F.lathe([(.5, .1), (.44, .2), (.4, .72), (.5, .8), (.5, .92), (.3, .98), (0, .98)], x, v, z+e, 'y', 28, 'dark') for e in (-.85, .85)]; F.lathe([(.3, .1), (.3, .8), (.46, .84), (.46, .98), (.2, 1.02), (0, 1.02)], x+.3, v, z, 'y', 24, 'dark'); [F.cube(.16, .12, 1.14, x+.3, v+.91, z, 'dark') if q else F.cube(1.14, .12, .16, x+.3, v+.91, z, 'dark') for q in (0, 1)]
def fairlead(F, s, z):
    "two open jaws on a foot at the deck's edge"
    x = s*(ME(z)-.42); v = on(abs(x), z); a = math.atan2(ME(z-1)-ME(z+1), 2.0); F.push(T(x, v, z) @ RY(-s*a)); F.box(.55, .12, 2.5, 0, .05, 0, .03, 'grey'); [F.tube([(0, .08, e*1.1), (0, .5, e*.95), (0, .58, e*.6), (0, .45, e*.36), (0, .08, e*.28)], .11, 10, 'grey') for e in (-1, 1)]; F.pop()
def tub(F, z, r=2.3):
    v = on(0, z); F.lathe([(r, -.08), (r, .1), (0, .18)], 0, v, z, 'y', 48, 'grey'); q = arc(0, z, r, math.radians(205), math.radians(515), 48) if z > 0 else arc(0, z, r, math.radians(25), math.radians(335), 48); plate_(F, q, lambda a, b: on(a, b)-.03, lambda a, b: v+1.0, th=.07); e = 1 if z < 0 else -1; [(F.push(T(0, v, z) @ RY((0 if z > 0 else pi)+t)), F.box(.95, .8, .5, 0, .42, r+.3, .05, 'grey'), F.pop()) for t in (-.55, 0, .55)]
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for s in S2_:
        h, w = (s*3.95, 119.7), (s*4.25, 92.6); n = 40; F.cable([(lerp(h[0], w[0], i/n), on(4, lerp(h[1], w[1], i/n))+.14, lerp(h[1], w[1], i/n)) for i in range(n+1)], .155)
        drumhead(F, s*4.35, 91.1, 1.15); F.lathe([(.62, 0), (.62, .16), (.44, .3), (.28, .3), (.28, .02), (0, .02)], s*3.0, on(3, 88.9), 88.9, 'y', 24, 'grey'); F.cable([(lerp(s*3.5, s*3.0, i/5), on(3, 90)+.2, lerp(90.4, 89.0, i/5)) for i in range(6)], .13)
        fairlead(F, s, 116.6); fairlead(F, s, 104.6); capstans(F, s*1.45, 109.0); [ringbuoy(F, s*(ME(z)-.22), on(3, z)+.62, z, 'x') for z in (131.0, 101.5, 58.0)]
        for z in (113.7, 100.6, 84.6, 63.0): bollards(F, s, z)
        for x, z in ((1.0, 117.9), (1.0, 119.6)): F.box(.95, .08, .95, s*x, on(x, z)+.04, z, .02, 'dark'); F.lathe([(.38, .05), (.34, .12), (.34, .74), (.41, .82), (.41, .94), (.3, 1.0), (0, 1.0)], s*x, on(x, z), z, 'y', 24, 'dark')
        for x, z in ((4.5, 109.4), (1.8, 84.2), (6.6, 79.6)): scuttle(F, s*x, z)
        for x, z in ((8.4, 77.6), (11.4, 64.0)): mushroom(F, s*x, on(x, z), z, .3, .7)
        x, z, _, _ = S20[0]; F.lathe([(1.0, -.02), (1.0, .05), (0, .05)], s*x, on(x, z), z, 'y', 32, 'grey'); chest(F, s*10.6, on(10.6, 70.4), 70.4, pi/2); chest(F, s*9.6, on(9.6, 62.0), 62.0, 0)
        # the low plate swept out from Bruno's ring to her side
        q = [(s*a, b) for a, b in ((6.0, 49.0), (8.0, 47.6), (10.2, 46.7), (14.0, 46.0), (ME(45.7)-.3, 45.7))]; top = lambda a, b: on(a, b)+1.05; F.wall(q if s < 0 else q[::-1], lambda a, b: on(a, b)-.05, top, .07); F.tube([(a, top(a, b), b) for a, b in q], .055, 6, 'grey'); [F.side([(b-.05, on(a, b)), (b-.05, on(a, b)+.95), (b-.9, on(a, b))], .05, s*a, mat='grey') for a, b in ((8.0, 47.5), (10.2, 46.6), (12.6, 46.2), (15.2, 45.8))]
        reel(F, s*13.6, on(13.6, 52.4), 52.4, .85, .9, 'x'); chest(F, s*11.2, on(11.2, 51.0), 51.0, 0); chest(F, s*8.6, on(8.6, 41.6), 41.6, pi/2); [F.lathe([(.33, 0), (.36, .3), (.36, .75), (.33, 1.05), (0, 1.05)], s*(7.6+.8*i), on(8, 38.4), 38.4, 'y', 20, 'canvas') for i in range(2)]; reel(F, s*8.3, on(8.3, 36.4), 36.4, .8, .8, 'x')
        reel(F, s*9.75, on(9.8, 22.5), 22.5, .85, .8, 'x'); reel(F, s*10.8, on(10.8, 20.9)-.02, 20.5+.9, .85, .8, 'x') if False else reel(F, s*12.1, on(12, 20.6), 20.6, .85, .8, 'x'); chest(F, s*13.4, on(13.4, 19.4), 19.4, .4*s)
    tub(F, 99.6); scuttle(F, .5, 122.1, .9, 1.1); scuttle(F, 0, 95.2, 1.1, 1.3); scuttle(F, 0, 90.0, 1.0, 1.0); F.cable([(0, on(0, c)+.2, c) for c in (135.0, 133.5, 132.0, 130.4)], .13); F.prism([(-.5, 134.4), (.5, 134.4), (.3, 137.0), (-.3, 137.0)], lambda x, z: on(x, z)-.02, lambda x, z: on(x, z)+.22, 'grey')
    # her breakwater: a low V, its knees abaft it
    q = [(14.6, 77.3), (10.4, 80.2), (6.7, 82.9), (3.0, 86.6), (0, 88.0)]; q = q+[(-a, b) for a, b in q[:-1][::-1]]; top = lambda a, b: on(a, b)+1.25-.02*abs(a); F.wall(q, lambda a, b: on(a, b)-.05, top, .07); F.tube([(a, top(a, b), b) for a, b in q], .06, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.12, .37, .62, .87): x, z = lerp(a, c, t), lerp(b, d, t); F.side([(z-.05, on(x, z)), (z-.05, on(x, z)+1.1), (z-.95, on(x, z))], .05, x, mat='grey')
    z = 138.0; y = on(0, z); F.tube([(0, y, z), (0, 12.8, z+.5)], .06, 9, 'grey'); [F.rod((s*.55, on(.5, z-1.2), z-1.2), (0, y+2.0, z+.2), .03, 5, 'grey') for s in S2_]; F.lathe([(.09, 0), (.09, .08), (0, .13)], 0, 12.8, z+.5, 'y', 10, 'grey'); F.lathe([(.5, -.4), (.58, -.26), (.58, .26), (.5, .4), (.36, .3), (.36, -.3), (.5, -.4)], 0, on(0, 138.2)+.4, 138.5, 'z', 22, 'grey')
    K_.lines(F, FR(46), FR(137.2), 1.8)


def barbettes(out):
    A = P('Barbettes'); out.append(A); r = RR
    for i, (z, y1) in enumerate(TT): K_.barbette(A, FR(z), y1-.28, r, r+.05); A.lathe([(r+.12, on(6, z)-.3), (r+.12, on(6, z)+.12), (r+.03, on(6, z)+.2)], 0, 0, z, 'y', 72, 'dark')
    for s in S2_:
        for i, f in ((1, 1), (2, -1)):
            z, y1 = TT[i]
            for a in (.55, 1.0): A.push(T(0, 0, z) @ RY(s*a if f > 0 else pi-s*a)); A.port(0, 7.4, r+.02, 'z+', .18); A.pop()
            A.push(T(0, 0, z) @ RY(s*.8 if f > 0 else pi-s*.8)); A.rungs(0, 5.7, y1-.4, r+.02, 'z+', .42, .33, .12); A.pop()
            for a in (.22,): [(A.push(T(0, 0, z) @ RY((s*a if f > 0 else pi-s*a))), A.box(.8, 2.9, .5, 0, 7.1, r+.2, .06, 'grey'), A.box(.95, .35, .8, 0, 8.7, r+.3, .05, 'grey'), A.pop()) for _ in (0,)]


# ---- along her side and aft --------------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F); K_.lines(F, FR(44.5), FR(-136.4), 1.8)
    for s in S2_:
        for z in (36.0, -33.4, -62.0, -86.0, -98.2, -121.8): bollards(F, s, z)
        for x, z in ((15.4, 31.0), (16.9, -29.6), (13.4, -48.6), (15.8, 12.4)): mushroom(F, s*x, on(x, z), z, .3, .7)
        reel(F, s*12.4, on(12, -34.0), -34.4, .9, .9, 'x'); reel(F, s*7.9, on(8, -57.6), -57.4, .85, .9, 'x'); [F.lathe([(.33, 0), (.36, .3), (.36, .75), (.33, 1.05), (0, 1.05)], s*(8.1+.0*i), on(8, -60), -59.2-.85*i, 'y', 20, 'canvas') for i in range(2)]
        for x, z, a in ((9.8, -49.2, 0), (7.0, -62.6, 0), (14.5, -36.2, .5), (12.9, 1.2, 0)): chest(F, s*x, on(x, z), z, s*a)
        z = -64.6; x = 8.4; v = on(x, z); F.lathe([(.62, 0), (.62, .08), (.3, .2), (.24, 1.2), (0, 1.2)], s*x, v, z, 'y', 24, 'grey'); F.box(.9, .7, .6, s*x, v+1.45, z, .05, 'grey'); F.tube([(s*x, v+1.5, z), (s*x, v+2.4, z+1.2)], .09, 9, 'grey')


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for s in S2_:
        capstans(F, s*2.7, -107.6); fairlead(F, s, -129.6)
        x, z, _, _ = S20[6]; F.lathe([(1.0, -.02), (1.0, .05), (0, .05)], s*x, on(x, z), z, 'y', 32, 'grey'); plate_(F, [(s*a, b) for a, b in arc(x, z, 1.75, math.radians(-60), math.radians(190), 36)], lambda a, b: on(a, b)-.03, lambda a, b: on(x, z)+.85, th=.07)
        reel(F, s*4.1, on(4, -89.4), -89.4, .85, .9); chest(F, s*6.2, on(6, -95.6), -95.6, pi/2)
        for x, z in ((5.0, -107.6), (1.5, -123.4), (2.6, -129.8)): scuttle(F, s*x, z, 1.0, 1.3)
        mushroom(F, s*9.4, on(9.4, -88.0), -88.0, .32, .7);
    tub(F, -111.1); F.box(2.6, .6, 1.7, 2.7, on(2.7, -103.1)+.28, -103.1, .06, 'grey'); F.box(2.6, .6, 1.7, -2.7, on(2.7, -103.1)+.28, -103.1, .06, 'grey'); scuttle(F, 0, -94.5, 1.4, 1.4); scuttle(F, 0, -91.9, 1.1, 1.1)
    z = -117.8; v = on(0, z); F.loft([[(-.9*k, v, c), (.9*k, v, c), (.9*k, v+.45, c), (0, v+.5+.4*k, c), (-.9*k, v+.45, c)] for c, k in ((z-1.5, 1), (z+1.5, 1), (z+2.9, .12))], 'grey'); [(F.push(T(q*.45, v+.68, z+e) @ RZ(q*-.464)), F.cube(.62, .03, .6, 0, 0, 0, 'grey'), F.cube(.46, .03, .44, 0, .02, 0, 'glass'), F.pop()) for q in S2_ for e in (-1.0, -.33, .33, 1.0)]
    F.box(.8, .6, 1.9, 0, on(0, -126.2)+.28, -126.2, .06, 'dark'); F.ring(.34, .035, 0, on(0, -126.2)+.86, -126.2, 'y', 24, 6, 'dark'); F.rod((0, on(0, -126.2)+.5, -126.2), (0, on(0, -126.2)+.86, -126.2), .04, 7, 'dark'); scuttle(F, -1.0, -132.0, 1.0, 1.1); F.cable([(.17*i, on(1, -128)+.15, -127.2-i*.55) for i in range(13)], .13); F.push(T(2.35, on(2, -134.6)+.14, -134.6) @ RY(-.3)); F.box(.7, .3, 1.8, 0, 0, 0, .05, 'grey'); F.pop()
    a = -137.3; y = on(0, a); F.tube([(0, y, a), (0, 11.2, -140.8)], .085, 9, 'grey'); [F.rod((s*1.3, on(1.0, a), a+1.8), (0, y+2.8, a-1.7), .045, 6, 'grey') for s in S2_]; F.lathe([(.11, 0), (.11, .1), (0, .16)], 0, 11.2, -140.8, 'y', 10, 'grey')
    o = [(ME(z)-.12, z) for z in (-136.4, -137.6, -138.3)]; lines_on(F, o+[(0, -138.7)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.6)


def rigging(out):
    w = P('Rigging'); out.append(w); zm = up.ZM+.3; zf = 13.9
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    for q in S2_:
        span((q*4.6, 36.4, zm), (q*4.6, 35.8, zf), .7); span((q*2.6, 36.4, zm), (q*2.6, 35.8, zf), .7); span((q*3.0, 41.5, zm), (q*3.2, 35.8, zf), .6); span((q*1.2, 41.5, zm), (q*1.2, 35.8, zf), .6); span((q*4.4, 36.4, zm), (q*4.5, 33.6, zf-.1), .5)
        w.rod((q*.15, 41.3, zm-.3), (q*4.6, 36.5, zm), .012, 3, 'rail'); w.rod((q*.2, 36.0, zm-.3), (q*3.7, 15.1, -49.0), .014, 4, 'rail'); w.rod((q*.15, 38.0, 13.7), (q*2.6, 22.2, 4.6), .012, 4, 'rail')
        for t in (.3, .5, .7, .9): w.rod((q*4.75*t, 33.5, zf-.1), (q*(1.2+1.2*t), up.L2+1.1, 12.9), .009, 3, 'rail'); w.rod((q*4.7*t, 36.3, zm), (q*(2.3+.6*t), 15.1, -30.9), .009, 3, 'rail')
    span((0, 42.1, zm-.3), (0, 38.4, zf), .6); span((0, 23.8, -44.7), (0, 30.6, up.ZM-.3), .1)
