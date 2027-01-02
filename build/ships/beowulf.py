"""Steel Currents: Naval Battles. KMS Beowulf (Remodeled), a large cruiser of the Kriegsmarine's last plans that was
never laid down: eight 30.5 cm in two quadruple turrets, each with two fourfold 2 cm on its roof, sixteen 12.8 cm in
eight twins, eight tubes, six 3.7 cm twins, ten fourfold and six twin 2 cm, two Arados.

Her hull (beowulf_lines.py), her block, tower, funnel, hangar, masts and the gear on her decks were traced off the
owner's five pictures through a solved camera each (beowulf_up.py draws what stands above her weather deck). *Worked
out*: her body under the water, and her guns, which are the game's own. Metres: z from her middle, y from her
waterline. Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from decks import Deck, lockers
from kriegsmarine import *
from parts import bilge_keel, rudder
import kriegsmarine as km
import bismarck as bk
from bismarck import platform, shield, arc_in
import hipper
import hannover as hn
import beowulf_up as up
from beowulf_up import D0, D1, W1, chest, reel, floats, locker_, seat_, mush, screen_, eye, arc, M_, ringbuoy
from traced import body as body_
from beowulf_lines import L, STATIONS, STERN, M as FEET, F as FR

CAM = .014; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on; hipper.on = on
LAMPS = []; DRT = 9.8; S2_ = (1, -1)

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(58.35, 6.6), (-62.35, 6.3)]
S12 = [(9.3, .2, None, 0), (9.3, -7.35, 7.1, 0), (9.3, -14.8, None, pi)]
S12C = [(0, 45.6, 8.0, 0), (0, -49.6, 7.85, pi)]
S37 = [(7.05, 42.45, None, .7), (8.3, 21.75, D1, pi/2), (6.95, -33.2, D1+.3, 1.9)]
S4 = [(6.75, 37.55, D0, .7), (5.15, -45.35, D0, 2.5), (4.5, -91.4, None, 2.6)]
S2 = [(6.9, 29.35, D1, 1.2), (2.2, -5.75, 12.85, 2.2), (3.6, -103.6, None, 2.8)]
TUBES = [(9.6, -36.6)]
up.GUNS.update({'aa37m': S37, 'aa20q': S4, 'aa20z': S2})


def seats():
    S = [('t305', f'Turret_{i+1}', 0, y, z, 0 if z > 0 else pi) for i, (z, y) in enumerate(TT)]
    for i, (x, z, v, a) in enumerate(S12C): S.append(('dp128', f'Five_C{i+1}', 0, v, z, a))
    for sg, s in ((1, 'P'), (-1, 'S')):
        d = lambda x, z, v: on(x, z) if v is None else v
        for i, (x, z, v, a) in enumerate(S12): S.append(('dp128', f'Five_{s}{i+1}', sg*x, d(x, z, v)+.12, z, a))
        for i, (x, z, v, a) in enumerate(S37): S.append(('aa37m', f'Flak37_{s}{i+1}', sg*x, d(x, z, v)+.06, z, sg*a if a != pi else pi))
        for i, (x, z, v, a) in enumerate(S4): S.append(('aa20q', f'Vierling_{s}{i+1}', sg*x, d(x, z, v)+.06, z, sg*a))
        for i, (x, z, v, a) in enumerate(S2): S.append(('aa20z', f'Flak20_{s}{i+1}', sg*x, d(x, z, v)+.06, z, sg*a))
        for i, (x, z) in enumerate(TUBES): S.append(('tt4g', f'Tubes_{s}{i+1}', sg*x, on(x, z)+.12, z, 0))
    return S


SEATS = seats()
SHEET = {'main': ['t305'], 'sec': ['dp128'], 'names': ['Anton', 'Dora'], 'aa': [
    ('aa37m', '3.7 cm Flak M42', 37, .6, 3500, 'aa37', (-.17, 1.57), ['Her six 3.7 cm twins: before her bridge, in her side abreast of it and by her after house.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .12, 2000, 'aa20q', (-.17, 1.57), ['Six fourfold 2 cm about her decks. (Four more ride on the roofs of her turrets and are drawn with them.)']),
    ('aa20z', '2 cm C/38 twin', 20, .12, 2000, 'aa2', (-.17, 1.57), ['And six twins, in her side, on her funnel and right aft.'])]}
VIEWS = {'plan': ((-900, 15, -4), (0, 19, -4), 6.6), 'bow': ((92, 32, 188), (0, 8, 32), 32), 'quarter': ((-94, 38, -196), (0, 8, -32), 32), 'port': ((350, 20, 0), (0, 12, 0), 41), 'stbd': ((-350, 20, 0), (0, 12, 0), 41), 'top': ((0, 350, 0), (0, 0, .01), 41),
         'bridge': ((34, 26, 70), (0, 15, 28), 42), 'towr': ((22, 32, 58), (0, 23, 22), 38), 'towr2': ((-24, 34, -6), (0, 21, 20), 42), 'fun': ((28, 27, -18), (0, 15, 2), 44), 'mid': ((44, 26, 6), (0, 9, -10), 50), 'mid2': ((-44, 26, -40), (0, 9, -12), 46), 'side': ((54, 10, 8), (8, 9, 8), 48), 'after': ((30, 26, -76), (0, 13, -36), 44), 'after2': ((-26, 27, -4), (0, 13, -32), 46),
         'fcsl': ((24, 22, 118), (0, 8, 76), 42), 'bow2': ((24, 9, 152), (0, 5, 106), 36), 'stern': ((28, 18, -148), (0, 4, -100), 38), 'qdk': ((-20, 20, -132), (0, 6, -92), 44), 'under': ((38, -17, -150), (0, -6, -98), 32), 'low': ((32, 8, 58), (4, 12, 30), 46), 'gun': ((17, 15, 82), (0, 9, 60), 40)}


def build():
    LAMPS.clear(); up.LAMPS.clear(); up.MD = on; keep = {k: getattr(hn, k) for k in ('on', 'ME', 'MD', 'L')}; [setattr(hn, k, v) for k, v in (('on', on), ('ME', ME), ('MD', MD), ('L', L))]
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, camber=CAM, across=12, paint=lambda z: 'wood' if z < 112.5 else 'deck'); H.crease = 40; out.append(H)
    try:
        for f in PARTS: f(out)
    finally: [setattr(hn, k, v) for k, v in keep.items()]
    LAMPS.extend(up.LAMPS); return out, stand(out, SEATS, KINDS, crease_by={'t305': 28, 'dp128': 28})


# ---- below her waterline: two shafts, one rudder -----------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(4.9*m, FR(-71.5), 3.1*m, 5.0*m, FR(-97.6), 2.95*m, ((FR(-95.0), 1.5*m, 4.7*m),), 11.0)])
    for s in S2_: K.lathe([(.28, 2.4), (.5, 1.7), (.64, .5), (.64, -1.2), (.52, -2.3)], s*5.0, -6.8, -95.0, 'z', 26, 'hull'); K.lathe([(.5, -8.9), (.66, -7), (.84, -4), (.86, -1), (.68, 3), (.34, 6.5), (.05, 8.5)][::-1], s*4.93, -6.74, -78.5, 'z', 26, 'hull')
    rudder(K, [(-8.5, -103.05), (-8.3, -102.85), (-4.9, -102.45), (-4.6, -102.55), (-3.05, -106.9)], [(-8.5, -108.3), (-8.3, -108.5), (-4.9, -108.72), (-4.6, -108.75), (-3.05, -108.7)], .8, x=0, n=30); K.lathe([(.42, -4.3), (.42, -2.6)], 0, 0, -104.9, 'y', 20, 'hull')
    bilge_keel(K, L, -43.5, 41.5, y=lambda z: -8.3+(.0033 if z > 0 else .0019)*abs(z)**1.75, d=1.15)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def margin(F, zz, w=.5, ME=ME, on=on):
    "the steel margin of her deck, bare along each edge of the planking"
    for s in S2_:
        V = [(s*x, on(x, z)+.02, z) for z in zz for x in (max(0, ME(z)-w), ME(z))]; F.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) if s < 0 else (2*i+2, 2*i+3, 2*i+1, 2*i) for i in range(len(zz)-1)], 'deck')
def tucked(F, x, v, z, L, k, tilt=-.3):
    "a stockless anchor hove up into the round pocket of its pipe, its crown below, its flukes laid back up the plate (port quarter)"
    oc = ((-1, -.7), (-.8, -1), (.8, -1), (1, -.7), (1, .7), (.8, 1), (-.8, 1), (-1, .7))
    with F.at(T(x-.03, v, z) @ RY(pi/2+math.atan2(L.half(z+.6, v)-L.half(z-.6, v), 1.2)) @ RX(math.atan2(L.half(z, v+.5)-L.half(z, v-.5), 1.0)) @ Matrix.Scale(k, 4) @ RZ(tilt)):
        F.lathe([(.8, -.04), (.86, .06), (.78, .12), (.7, .05), (.7, .0), (0, .0)], 0, .05, 0, 'z', 30, 'grey'); F.lathe([(.34, .01), (.34, .04), (0, .04)], 0, .12, 0, 'z', 20, 'black'); F.beam((0, -.45, .12), (0, .3, .1), .17, .16, 'dark')
        F.loft([[(a*w, c+.06*(a*a), .13+b*h) for a, b in oc] for c, w, h in ((-.72, .45, .1), (-.62, .62, .17), (-.4, .62, .17), (-.3, .48, .1))], 'dark', caps=True)
        for q in S2_: F.loft([[(q*x_+a*w, y_, .15+b*h) for a, b in oc] for x_, y_, w, h in ((.5, -.5, .17, .13), (.66, -.1, .18, .1), (.74, .35, .13, .07), (.78, .74, .03, .03))], 'dark', caps=True)
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-118.0, 118.3, i/150) for i in range(151)]; margin(F, zz)
    for s in S2_:
        F.tube([(s*(ME(z)+.015), L.sheer(z)+.012, z) for z in zz], .06, 6, 'grey')
        q = [(s*(L.half(z, v)+.02), v, z) for z, v in [(z, lerp(2.0, 3.0, ((z+20)/90)**1.5) if z > -20 else lerp(2.0, 2.35, ((-20-z)/57.5)**2)) for z in [lerp(-77.5, 69.8, i/90) for i in range(91)]]]; F.tube(q, 1, mat='grey', sq=(.17, .09))                      # the head of her belt
        q = [(s*(L.half(z, 4.15+(z-52)*.018)+.05), 4.15+(z-52)*.018, z) for z in [lerp(58.2, 70, i/8) for i in range(9)]]; F.tube(q, .13, 9, 'grey')
        for z0, z1, n, v, w in ((-112, 101, 62, 1.35, .17), (-113, -76, 14, 3.5, .17), (71, 101, 9, 4.1, .17)):
            for i in range(n):
                z = lerp(z0, z1, i/(n-1))+.35*math.sin(i*2.3)
                if L.sheer(z)-v > .5: side_port(F, L, s, z, L.sheer(z)-v, w)
        for z in (70.4, -105.5): [F.tube([(s*(L.half(z, v)-.02), v, z-.2), (s*(L.half(z, v)+.11), v, z-.2), (s*(L.half(z, v)+.11), v, z+.2), (s*(L.half(z, v)-.02), v, z+.2)], .018, 4, 'rail') for v in [4.0+.3*i for i in range(4)]]
        # the boom housed along her quarter
        q = [(s*(L.half(z, v)+.26), v, z) for z, v in [(lerp(-93.3, -105.0, i/8), 3.85) for i in range(9)]]; F.tube(q, .14, 10, 'grey'); [F.cube(.5, .13, .17, a-s*.16, b-.18, c, 'grey') for a, b, c in q[::2]]
        # her anchor in its tray in the deck's edge, a fat lip under its crown
        dz = -15.6; E_ = Vector((ME(125.0+dz), L.sheer(125.0+dz), 125.0+dz)); v = E_.y; c = Vector((3.3, v, 119.9+dz)); yaw = math.atan2(s*(c.x-E_.x), c.z-E_.z); n_, m_ = 30, 14; R = []
        for i in range(n_+1):
            t = i/n_; c_ = lerp(127.4, 121.6, t)+dz; k = math.sin(pi*t**.8)**.7 if 0 < t < 1 else 0; y_ = L.sheer(c_); R.append([(s*(L.half(c_, y_+.1-1.9*(1-math.cos(a))/2)-.12+(.12+.8*k)*math.sin(a)), y_+.1+.12*k-(.25+1.6*k)*(1-math.cos(a))/2, c_) for a in [pi*q/m_ for q in range(m_+1)]])
        body_(F, R, 'grey')
        # the anchor lies down over that lip, its crown outboard and low, its shank up to the deck's edge chute
        with F.at(T(s*(E_.x+.28), v-.42, E_.z) @ RY(yaw) @ RX(-.15)):
            F.prism([(-.62, 1.9), (.62, 1.9), (.5, 5.4), (-.5, 5.4)], -.1, .1, 'grey'); [F.tube([(q*.66, .16, 1.7), (q*.52, .16, 5.4)], .09, 8, 'grey') for q in S2_]
            F.loft([[(a*.27*w, .34+b*.24*w, c_) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for c_, w in ((-.5, 1.1), (1.5, .95), (4.3, .64), (4.4, .5))], 'grey', caps=True); F.ring(.3, .08, 0, .42, 4.6, 'x', 22, 8, 'dark')
            oc = ((-1, -.7), (-.8, -1), (.8, -1), (1, -.7), (1, .7), (.8, 1), (-.8, 1), (-1, .7)); F.loft([[(a*w, .3+b*h, c_) for a, b in oc] for c_, w, h in ((-.95, .7, .26), (-.8, .86, .4), (-.3, .86, .4), (-.15, .66, .3))], 'grey', caps=True)
            for q in S2_:
                R = [(.7, .3, -.7, .2, .32), (.96, .38, -.2, .22, .3), (1.12, .52, .35, .19, .2), (1.16, .72, .8, .13, .12), (1.1, .92, 1.1, .03, .04)]; F.loft([[(q*x_+a*w, y_+b*h, c_) for a, b in oc] for x_, y_, c_, w, h in R], 'grey', caps=True)
    # the spare anchor hung at her stem's head, and the one at her port quarter
    y = 5.6; z = L.z(L.stem((y+DRT)*FEET))
    with F.at(T(0, y, z) @ Matrix.Scale(.78, 4)):
        F.loft([[(a*w, b*h, c) for a, b in oc] for c, w, h in ((.7, .6, .33), (.54, .76, .46), (.1, .76, .46), (-.1, .6, .37))], 'grey', caps=True); F.beam((0, 0, .3), (0, .95, .15), .24, .24, 'grey')
        for q in S2_: F.push(T(q*.95, .06, .42) @ RZ(q*.16) @ Matrix.Diagonal((1.25, 1, 1, 1))); F.lathe([(0, -.14), (.42, -.1), (.52, 0), (.42, .1), (0, .14)], 0, 0, 0, 'z', 26, 'grey'); F.pop()
        for q in S2_: F.loft([[(q*x_+a*w, y_+b*h, c) for a, b in oc] for x_, y_, c, w, h in ((.72, 0, .3, .16, .34), (.9, -.04, -.5, .13, .27), (1.02, -.1, -1.3, .1, .17), (1.06, -.16, -2.0, .03, .05))], 'grey', caps=True)
    z = -115.0; v = L.sheer(z)-1.9; x = L.half(z, v)
    tucked(F, x, v, z, L, 1.35)


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def bitts(F, s, z): x = s*(ME(z)-1.15); F.push(T(x, on(abs(x), z), z) @ RY(-s*math.atan2(ME(z-1)-ME(z+1), 2.0))); F.box(.6, .07, 2.3, 0, .02, 0, .02, 'dark'); [F.lathe([(.29, .03), (.25, .1), (.25, .62), (.31, .68), (.31, .78), (.22, .83), (0, .83)], 0, 0, e, 'y', 22, 'dark') for e in (-.72, .72)]; F.pop()
def skylid(F, x, z, w=1.15, l=1.7): F.box(w+.34, .14, l+.34, x, on(x, z)+.06, z, .03, 'dark'); F.box(w, .2, l, x, on(x, z)+.13, z, .04, 'grey')
def capstan_(F, x, z, band):
    "a broad low drum, its skirt painted in bars for port and starboard"
    v = on(x, z); F.lathe([(1.3, -.03), (1.3, .07), (0, .07)], x, v, z, 'y', 40, 'grey'); F.lathe([(.98, .05), (1.0, .25), (.84, .3), (.84, .74), (1.0, .8), (1.0, .88), (.92, .93), (0, .95)], x, v, z, 'y', 44, 'grey'); [(F.push(T(x, v+.53, z) @ RY(2*pi*i/16)), F.box(.19, .42, .06, 0, 0, .85, .02, band if i % 2 else 'canvas'), F.pop()) for i in range(16)]
def chain(F, a, b, pitch=.46):
    "a stud-linked cable laid along the deck from a to b, its links turned flat and on edge by turns"
    a, b = Vector(a), Vector(b); l = (b-a).length; n = max(2, round(l/pitch)); yaw = math.atan2(b.x-a.x, b.z-a.z)
    for i in range(n+1):
        c = a.lerp(b, i/n); F.push(T(c.x, on(c.x, c.z)+.17, c.z) @ RY(yaw) @ RZ(.35 if i % 2 else pi/2+.35)); F.tube([(.17*math.cos(t), 0, .17*math.sin(t)+(.16 if math.sin(t) > 0 else -.16)) for t in [2*pi*(k+.5)/10 for k in range(10)]], .085, 6, 'dark', closed=True); F.pop()
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for s in S2_:
        chain(F, (s*2.75, 0, 105.2), (s*2.5, 0, 84.7)); chain(F, (s*1.9, 0, 84.2), (s*1.95, 0, 88.5))
        capstan_(F, s*2.9, 83.7, 'red' if s > 0 else 'deck'); x, z = s*1.95, 89.0; F.loft([[(x+a*k, on(2, z)+b*k_, c) for a, b in ((-.55, 0), (.55, 0), (.48, .36), (.2, .55), (-.2, .55), (-.48, .36))] for c, k, k_ in ((z+1.1, .3, .25), (z+.7, .85, .8), (z-.5, 1, 1), (z-.6, .95, .95))], 'grey', caps=True)
        F.lathe([(.55, 0), (.55, .1), (.4, .12), (0, .05)], s*2.7, on(3, 99.9), 99.9, 'y', 22, 'grey')
        bitts(F, s, 93.5); bitts(F, s, 110.9) if False else None; bitts(F, s, 73.4-7.0); hn.fairlead(F, s, 99.0); hn.fairlead(F, s, 62.4) if False else None
        [F.lathe([(.38, .0), (.34, .1), (.34, .78), (.41, .86), (.41, .98), (.3, 1.04), (0, 1.04)], s*x, on(x, z), z, 'y', 22, 'dark') for x, z in ((1.05, 108.3),)]
        # the danbuoys and nets lashed up at the rail before her anchors' berth
        for z, k in ((105.6, 'net'), (103.6, 'hoop'), (101.9, 'hoop')):
            x = s*(ME(z)-.35); v = on(4, z); a = math.atan2(ME(z-1)-ME(z+1), 2.0); F.push(T(x, v, z) @ RY(s*(pi/2-a)))
            if k == 'net': F.box(1.15, 1.25, .1, 0, .72, 0, .02, 'wood'); [F.cube(.03, 1.25, .13, lerp(-.55, .55, i/8), .72, 0, 'dark') for i in range(9)]; [F.cube(1.15, .03, .13, 0, lerp(.12, 1.32, i/8), 0, 'dark') for i in range(9)]
            else: [F.tube([(e-.38, .05, d), (e-.38, 1.2, d), (e-.2, 1.34, d), (e+.2, 1.34, d), (e+.38, 1.2, d), (e+.38, .05, d)], .05, 7, 'grey') for e in (0,) for d in (-.16, .16)]; [F.rod((e, v_, -.16), (e, v_, .16), .03, 5, 'grey') for e in (-.38, .38) for v_ in (.5, 1.0)]
            F.pop()
        x, z = s*(ME(102.7)-.55), 102.7; F.lathe([(.0, .05), (.26, .2), (.34, .42), (.26, .62), (.08, .72), (0, .74)], x, on(4, z), z, 'y', 18, 'red' if s > 0 else 'deck')
        floats(F, s*8.0, on(8, 72.3), 72.3, 2); floats(F, s*6.1, on(6, 71.6), 71.6, 2) if s > 0 else None; skylid(F, s*3.6, 75.0) if s < 0 else skylid(F, s*3.4, 73.9); reel(F, s*4.7, on(5, 75.2), 75.2, .85, 1.0, 'x'); skylid(F, s*6.4, 66.5) if s > 0 else None
        up.sight(F, s*(ME(69.0)-1.0), on(9, 69.0), 69.0, s*.6) if False else None
        # a twin 3.7 cm in an open-backed tub on the deck by the low house
        x, z = S37[0][:2]; q = [(s*(x+a), z+b) for a, b in arc(0, 0, 2.25, math.radians(-75), math.radians(165), 40)]; screen_(F, q, on(x, z)-.03, on(x, z)+1.05, c=(s*x, z, on(x, z))); seat_(F, s*x, on(x, z), z, .9); [locker_(F, s*a, on(a, b), b, 1.3, .9, .8, s*c) for a, b, c in ((9.9, 39.9, 1.1), (5.3, 46.9, .3))]
        [(F.lathe([(.2, -.75), (.62, -.72), (.66, -.6), (.66, .6), (.62, .72), (.2, .75)], s*(x_), on(7, z_)+.64, z_, 'x', 30, 'wood'), F.lathe([(.68, -.06), (.68, .06)], s*x_, on(7, z_)+.64, z_, 'x', 30, 'canvas')) for x_, z_ in ((5.55, 50.3), (6.9, 49.7))]
        for i in range(3): F.lathe([(0, -1.5), (.2, -1.48), (.22, -1.4), (.22, 1.35), (.14, 1.5), (0, 1.5)], s*(8.0+.5*i), on(8, 51)+.24, 50.3-.3*i, 'z', 16, 'grey')
        floats(F, s*2.9, on(3, 50.4), 50.2, 2) if False else None
    hn.scuttle(F, 0, 95.5, 1.0, 1.1); hn.scuttle(F, 0, 78.9, 1.3, 1.5); chain(F, (0, 0, 115.2), (0, 0, 110.3))
    # her breakwater: two straight wings, knees abaft them
    q = [(ME(74.0)-.3, 74.0), (7.0, 75.3), (3.5, 76.9), (0, 78.5)]; q = q+[(-a, b) for a, b in q[:-1][::-1]]; top = lambda a, b: on(a, b)+1.1-.035*abs(a); F.wall(q, lambda a, b: on(a, b)-.05, top, .07); F.tube([(a, top(a, b), b) for a, b in q], .055, 6, 'grey'); F.tube([(a, on(a, b)+.03, b) for a, b in q], .05, 5, 'dark')
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.14, .38, .62, .86): x, z = lerp(a, c, t), lerp(b, d, t); F.side([(z-.05, on(x, z)), (z-.05, on(x, z)+.9), (z-.85, on(x, z))], .05, x, mat='grey')
    # the jackstaff on its stay, the towing fairlead in her stem's head
    z = 118.1; y = on(0, z); F.tube([(0, y, z), (0, 13.2, z+.7)], .065, 9, 'grey'); [F.rod((s*.75, on(.5, z-3.0), z-3.0), (0, y+2.6, z+.3), .045, 7, 'grey') for s in S2_]; F.lathe([(.09, 0), (.09, .08), (0, .13)], 0, 13.2, z+.7, 'y', 10, 'grey'); F.loft([[(a*w, on(0, 117.5)+y_, c) for a, y_ in ((-1, .0), (1, .0), (1, h), (.62, h), (.55, .16), (-.55, .16), (-.62, h), (-1, h))] for c, w, h in ((116.9, .55, .2), (117.8, .7, .42), (118.9, .62, .4), (119.15, .5, .26))], 'grey', caps=True)
    K_.lines(F, FR(45.8), FR(117.4), 1.9)


# ---- the rings under her turrets ---------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 5.35
    for z, y1 in TT: K_.barbette(A, FR(z), y1-.28, R, R+.05); A.lathe([(R+.1, on(5, z)-.3), (R+.1, on(5, z)+.12), (R+.03, on(5, z)+.2)], 0, 0, z, 'y', 80, 'dark')
    for x, z, v, _ in S12C:
        f = 1 if z > 0 else -1; A.lathe([(2.25, on(2, z)-.1), (2.25, v-.6), (2.32, v-.5), (2.32, v), (0, v)], 0, 0, z, 'y', 60, 'grey'); A.lathe([(2.3, on(2, z)+.14), (2.3, on(2, z)-.1)], 0, 0, z, 'y', 60, 'dark')
    for s in S2_:
        for i, (x, z, v, _) in enumerate(S12):
            g = on(x, z)
            if v is None: A.lathe([(2.5, -.1), (2.5, .06), (2.4, .12), (0, .12)], s*x, g, z, 'y', 52, 'grey')
            else: A.lathe([(2.2, g-.1), (2.2, v-.3), (2.45, v-.12), (2.9, v-.06), (2.9, v+.06), (0, v+.06)], s*x, 0, z, 'y', 60, 'grey'); A.lathe([(2.25, g+.14), (2.25, g-.05)], s*x, 0, z, 'y', 60, 'dark'); [eye(A, s*x+2.21*math.sin(t), 6.4, z+2.21*math.cos(t), t, .15) for t in (s*1.0, s*2.3)]


# ---- along her side and aft --------------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F); K_.lines(F, FR(45.8), FR(-116.8), 1.9)
    for s in S2_:
        for z in (36.0, 11.2, -51.6, -72.2): bitts(F, s, z)
        hn.fairlead(F, s, 9.0); hn.fairlead(F, s, -49.2); hn.fairlead(F, s, -73.6)
        for x, z in ((9.5, 27.2), (9.9, 15.0)): skylid(F, s*x, z)
        # the accommodation ladder stowed along the deck's edge, its net on end beside it; spars in racks
        x = s*(ME(30)-1.0); [F.beam((x+e, on(11, 28)+.3, 33.6), (x+e, on(11, 28)+.3, 25.0), .05, .16, 'grey') for e in (-.36, .36)]; [F.beam((x-.36, on(11, 28)+.3, lerp(33.4, 25.2, i/18)), (x+.36, on(11, 28)+.3, lerp(33.4, 25.2, i/18)), .05, .1, 'grey') for i in range(19)]; [F.box(.9, .22, .12, x, on(11, 28)+.12, z, .02, 'grey') for z in (32, 27)]; F.box(.1, 1.3, 1.1, s*(ME(35)-.7), on(11, 35)+.72, 34.8, .02, 'wood'); [F.cube(.13, .03, 1.1, s*(ME(35)-.7), on(11, 35)+lerp(.12, 1.32, i/8), 34.8, 'dark') for i in range(9)]
        for z0 in (20.0, -22.0, -45.4): x = s*(ME(z0)-.75); [F.cyl(.1, 3.4, x+e, on(11, z0)+.22, z0, 'z', 12, .02, 'dark') for e in (-.3, -.1, .1, .3)]; [F.box(.95, .16, .1, x, on(11, z0)+.1, z0+e, .02, 'grey') for e in (-1.3, 1.3)]
    LAMPS  # (her lamps are her upperworks')


def ready(F, x, z, w, h, l, yaw=0.0): locker_(F, x, on(abs(x), z), z, w, h, l, yaw)
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for s in S2_:
        # the two pairs of round screens, a fourfold in each fore one, a twin in each after one
        for (x, z), r, a0, a1 in ((S4[2][:2], 2.3, -60, 205), (S2[2][:2], 2.15, -50, 200)):
            q = [(s*(x+a), z+b) for a, b in arc(0, 0, r, math.radians(a0), math.radians(a1), 44)]; screen_(F, q, on(x, z)-.03, on(x, z)+1.0, c=(s*x, z, on(x, z))); seat_(F, s*x, on(x, z), z, .95)
        ready(F, s*2.2, -90.0, 1.7, 1.05, .95, 1.3*s); ready(F, s*1.75, -92.6, 1.9, 1.05, .95, 1.75*s); ready(F, s*3.6, -88.1, 1.2, .8, .9, .3*s); ready(F, s*1.3, -101.2, 1.6, 1.1, 1.0, pi/2); ready(F, s*2.6, -100.4, 1.5, 1.1, 1.0, .1); ready(F, s*4.9, -100.7, 1.2, .7, .9, .2*s)
        floats(F, s*3.3, on(3, -98.2), -98.2, 3); floats(F, s*6.3, on(6, -81.2), -81.2, 2); floats(F, s*6.3, on(6, -83.4), -83.4, 2); floats(F, s*7.4, on(7, -73.9), -73.9, 2); bitts(F, s, -107.0); hn.fairlead(F, s, -109.3)
        [(F.lathe([(.2, -.75), (.66, -.72), (.7, -.6), (.7, .6), (.66, .72), (.2, .75)], s*7.0, on(7, z_)+.68, z_, 'x', 30, 'wood'), F.lathe([(.72, -.06), (.72, .06)], s*7.0, on(7, z_)+.68, z_, 'x', 30, 'canvas')) for z_ in (-77.5, -79.0)]; reel(F, s*3.1, on(3, -78.6), -78.6, .85, 1.0, 'x'); skylid(F, s*(4.2 if s < 0 else .2), -78.2 if s < 0 else -84.3)
        house_2(F, s*3.5 if s > 0 else -2.6, -76.4 if s > 0 else -86.6, 2.3 if s > 0 else 2.5, 2.9); [F.lathe([(.5, 0), (.5, .03), (0, .03)], s*x, on(x, z), z, 'y', 24, 'deck') for x, z in ((7.4, -69.8), (8.2, -54.3))]; seat = None
        [F.lathe([(.46, .0), (.46, .05), (.4, .07), (0, .07)], s*.75, on(1, z), z, 'y', 24, 'sail') for z in (-115.9,)]
        [F.lathe([(.38, .0), (.34, .1), (.34, .78), (.41, .86), (.41, .98), (.3, 1.04), (0, 1.04)], s*.9, on(1, z), z, 'y', 22, 'dark') for z in (-106.3,)]
    house_2(F, .7, -87.4, 1.7, 2.6, .75); house_2(F, -.6, -80.6, 1.0, 2.0, .7); reel(F, .45, on(0, -91.3)+.0, -94.0 if False else -91.0, .7, .9, 'x') if False else None
    v = on(0, -94.9); F.lathe([(.85, 0), (.85, .12), (.6, .2), (.46, .55), (.46, .8), (.62, 1.1), (.86, 1.25), (.86, 1.45), (.7, 1.55), (0, 1.56)], .35, v, -94.9, 'y', 34, 'dark'); skylid(F, 2.4, -95.4, 1.3, 1.7); skylid(F, 0, -106.0, 1.2, 1.7); house_2(F, .55, -108.6, 1.25, 2.3, .8)
    # the stern anchor's windlass: a dark low box, its wheel, a chain aft to the pipe
    z = -111.0; v = on(0, z); F.box(.95, .6, 2.1, 0, v+.28, z, .06, 'dark'); F.ring(.4, .04, 0, v+1.15, z+.7, 'y', 26, 6, 'dark'); F.rod((0, v+.5, z+.7), (0, v+1.15, z+.7), .05, 7, 'dark'); [F.rod((0, v+1.15, z+.7), (.4*math.cos(t), v+1.15, z+.7+.4*math.sin(t)), .025, 4, 'dark') for t in (0, pi/2, pi, 3*pi/2)]; F.cable([(.12*i, on(1, z)+.13, z-1.2-i*.42) for i in range(8)], .12); F.box(.5, .25, 1.9, 1.0, on(1, -115.0)+.1, -114.8, .08, 'grey')
    a = -117.2; y = on(0, a); F.tube([(0, y, a), (0, 12.55, -120.75)], .085, 9, 'grey'); [F.rod((s*1.3, on(1.0, a), a+2.9), (0, y+3.9, a-1.95), .05, 7, 'grey') for s in S2_]; F.lathe([(.11, 0), (.11, .1), (0, .16)], 0, 12.55, -120.75, 'y', 10, 'grey')
    o = [(ME(z)-.12, z) for z in (-116.4, -117.5, -118.05)]; lines_on(F, o+[(0, -118.3)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.6)
def house_2(F, x, z, w, l, h=.95):
    "a low companion: upright sides, its lid hipped to a flat, its fore end cut back"
    v = on(abs(x), z); o = [(-w/2, -l/2), (w/2, -l/2), (w/2, l*.25), (w*.28, l/2), (-w*.28, l/2), (-w/2, l*.25)]; body_(F, [[(x+a, v-.03, z+b) for a, b in o], [(x+a, v+h*.72, z+b) for a, b in o], [(x+a*.55, v+h, z+b*.62) for a, b in o]]); F.cube(w*.34, .05, l*.3, x+w*.02, v+h+.02, z-l*.05, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); zm, zf = up.ZM, up.ZF
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    for q in S2_:
        span((q*.3, 38.0, zm), (q*.25, 38.4, zf), .5); span((q*5.8, 31.6, zm+.4), (q*2.8, 36.9, zf-.2), .7); span((q*3.6, 31.6, zm+.4), (q*1.6, 36.9, zf-.2), .6); span((q*5.1, 30.6, zm+.5), (q*1.45, 32.6, 20.3), .7); span((q*3.0, 30.6, zm+.5), (q*1.45, 31.6, 20.1), .6)
        w.rod((q*.2, 37.5, zm-.1), (q*8.1, 34.6, -42.2), .012, 3, 'rail'); w.rod((q*.2, 37.5, zm+.1), (q*5.9, 31.7, zm+.35), .012, 3, 'rail'); w.rod((q*.2, 37.4, zm-.2), (q*3.1, 20.6, -35.2), .012, 3, 'rail')
        for t in (.3, .5, .7, .9): w.rod((q*2.85*t, 36.9, zf-.15), (q*(1.4+3.0*t), D1+3.9, 14.6), .009, 3, 'rail')
        for i in range(5): w.rod((q*(3.3+.3*i), 32.75, 12.2-.35*i), (q*(2.7+.12*i), 18.9, 15.6+.3*i), .01, 3, 'sail')
        w.rod((q*3.7, 20.7, -27.6), (q*5.9, D1+1.6, -19.0), .012, 3, 'rail'); w.rod((-4.5, 28.4, 26.4) if q < 0 else (6.8, 28.35, 16.5), (q*1.6, 24.1, 27.6) if q < 0 else (2.2, 18.9, 15.2), .012, 3, 'rail')
    span((0, 28.2, zf-.3), (0, 25.6, zm+.6), .8)


PARTS = [underwater, sides, forecastle, barbettes, up.raised, up.long_house, up.block, up.tower_, up.funnel, up.waist, up.hangar, up.after_house, up.mainmast, waist, quarterdeck, rigging]


# ---- two things other ships borrow (Frithjof, Graf Zeppelin, the destroyers) --------------------------------------------------------
def tub(p, x, z, r, y, h=1.1, open_=None, sg=1):
    """A round tub of plate for a light gun, its shell boxes round the outside; `open_`: the bearing of the way in."""
    a = [2*pi*k/28 for k in range(28)]; a = [t for t in a if open_ is None or abs((t-open_+pi) % (2*pi)-pi) > .32]
    if open_ is not None: k = max(range(len(a)-1), key=lambda i: a[i+1]-a[i]); a = a[k+1:]+[t+2*pi for t in a[:k+1]]
    shield(p, [(x+r*math.sin(t), z+r*math.cos(t)) for t in a], y-.02, y+h, closed=open_ is None, every=.95)


def lifebuoy_(p, x, y, z, sg): p.push(T(x, y, z) @ RY(sg*pi/2)); p.lathe([(.33+.07*math.cos(2*pi*k/8), .07*math.sin(2*pi*k/8)) for k in range(9)], 0, 0, .1, 'z', 20, 'canvas'); p.pop()
