"""Steel Currents: Naval Battles. The destroyer Akizuki as she was in the autumn of 1944: eight 10 cm in
four gunhouses, one shielded bank of four 61 cm tubes with its spares, five triples and fourteen
singles of 25 mm, Type 22 and Type 13 sets.

Where things stand along her, and how high, is taken off a photograph of her sister Harutsuki square
off the beam in 1945, allowing for how far ahead of her middle it was taken, with the US Navy's plate
of the class of March 1943 (ONI 41-42) for her plan; her bridge, her mast, her funnel and her
gunhouses are drawn with that photograph, one of Harutsuki's No.4 gunhouse in dock, one of her other
side in 1947 and the US Navy's of Hanazuki the same year to look at. What no photograph shows is the
game's. Metres: x to port, z ahead of her middle, y over her waterline. Her searchlight is the
game's own (shared/lampSeats.js)."""
from ijn import *
from hullform import FT
from akizuki_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import ijn as jn
import random
from marine import windows
from usn_battleship import side
from decks import *
from yukikaze import soft, blower

P.port_seg = 14; P.door_seg = 3
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb
FC = lambda z: L.upper_y(z); MY = lambda z: L.main_y(z)
def U(x, z): return MD(x, z)
GD, SILL, RF = 9.6, 11.12, 12.06                                                     # her side galleries' and shelter deck, the foot of her windows, her bridge's roof
H1T, PL, H3T = 5.05, 6.2, 5.3                                                        # the roof of the house under her funnel; the triples' platform; the roof of her after house
Z1, Z2, Z3, Z4, T1 = 42.6, 35.6, -29.9, -39.0, -9.0
Y2, Y3 = 8.3, H3T+.27                                                                # where No.2 and No.3 stand
AT, AY = -23.6, 8.55                                                                 # the tower of her after triple, its deck
KINDS = jn.KINDS
SEATS = [('t100', 'Turret_1', 0, U(0, Z1)+.26, Z1, 0), ('t100', 'Turret_2', 0, Y2, Z2, 0), ('t100', 'Turret_3', 0, Y3, Z3, pi), ('t100', 'Turret_4', 0, U(0, Z4)+.3, Z4, pi), ('tt4j', 'Tubes_1', 0, U(0, T1)+.24, T1, 0)]
A3 = [(3.75, PL+.03, .75, 1.3), (3.95, PL+.03, -3.45, 1.7), (0, AY+.03, AT, 1.6)]
AG1 = [(4.55, 30.9, .8), (4.95, 27.2, 1.1), (5.1, 23.0, 1.4), (5.0, -16.2, 1.6), (4.85, -31.6, 1.7), (4.15, -46.2, 2.1), (3.3, -53.2, 2.4)]
SEATS.append(('aa25t', 'Triple25_A', *A3[2]))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A3[:2]): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, v, z, sg*a))
    for i, (x, z, a) in enumerate(AG1): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, U(x, z)+.02, z, sg*a))

SHEET = {'main': ['t100'], 'names': ['No.1', 'No.2', 'No.3', 'No.4'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Five 25 mm triples: two a side on the platform abaft her funnel, and one on the tower that', 'took her after director\'s place.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 3000, 'aa25s', (-.175, 1.396), ['And fourteen singles, seven a side along her weather decks.'])]}
FIT = dict(seed=78, dense=1.25, bridges=('Bridge', 'Compass_Bridge', 'Shelter', 'Lamp_Tower'))
VIEWS = {'bow': ((-48, 18, 108), (0, 4, 22), 32), 'quarter': ((46, 20, -106), (0, 3, -18), 32), 'port': ((170, 9, 0), (0, 7, 0), 46), 'stbd': ((-170, 9, 0), (0, 7, 0), 46), 'top': ((0, 180, 0), (0, 0, .01), 43), 'haru': ((-60, 7, 22), (0, 11, 14), 36), 'haruaft': ((-60, 7, -14), (0, 8, -12), 38),
         'dock': ((38, 22, -26), (0, 4.4, -8), 40), 'bridge': ((-15, 17, 42), (0, 10, 22), 42), 'bridgeaft': ((13, 16, 5), (0, 10.4, 18), 48), 'mast': ((-20, 19, 28), (0, 18, 16), 36), 'fcsl': ((15, 14, 62), (0, 6.5, 41), 46), 'waist': ((-24, 17, 16), (0, 4.8, 2), 44), 'funnel': ((13, 14, 20), (0, 8, 9), 46), 'funnel2': ((-13, 14, -5), (0, 7, 6), 46),
         'lamp': ((11, 12, -26), (0, 7, -17), 44), 'after': ((-16, 14, -48), (0, 5, -32), 46), 'stern': ((-13, 13, -76), (0, 3, -56), 44), 'under': ((-24, -9, -80), (0, -2, -56), 34), 'anchors': ((17, 8, 73), (0, 5.5, 62), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'lino' if ZB < z < 51 else 'grey', 12); dk(low, lambda z: 'lino' if -47.4 < z < ZB else 'grey'); LAMPS.clear()
    for f in (underwater, on_side, break_, forecastle, bridge, compass_bridge, platforms, shelter, foremast, fore_house, funnel, waist, lamp_tower, after_house, mainmast, boats, quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t100': 34, 'tt4j': 34})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K.push(Matrix.Identity(4)); K_.screws(K, [q(2.05, -31.0, -2.3, 2.5, -55.6, -2.75, ((-53.4, .8, 3.3), (-43.0, 1.7, 3.8)), 6.4)]); K.pop()
    rudder(K, [(-4.0, -57.9), (-3.0, -57.4), (-1.7, -57.2), (-1.0, -57.3)], [(-4.0, -61.3), (-2.4, -61.9), (-1.0, -61.7)], .46); K.lathe([(.28, -1.3), (.28, .1)], 0, 0, -58.8, 'y', 18, 'hull')
    bilge_keel(K, L, -24, 22, y=lambda z: -3.25+.3*(z/24)**2, d=.45)


# ---- on her side ----------------------------------------------------------------------------------------------
def scuttle(F, sg, z, v, r=.15):
    x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()


def strake(F, sg, z0, z1, v, r=.04, n=50, out=.0, mat='grey'): F.tube([(sg*(L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], r, 6, mat)


def one_anchor(F, sg, z, v, size=.72):
    x = L.half(z, v); a = math.atan2(L.half(z-.4, v)-L.half(z+.4, v), .8); b = math.atan2(L.half(z, v+.3)-L.half(z, v-.3), .6)
    with F.at(T(sg*(x+.02), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):                            # the well her anchor lies in, shaped to it, its lip turned over her plating
        o = soft([(-1.5, .75), (-.7, 1.1), (.5, 1.0), (1.1, .55), (1.05, -.5), (.75, -1.35), (.2, -1.45), (-.1, -.8), (-.45, -.25), (-1.2, .1)]); o = [(-sg*x_, y_) for x_, y_ in o]; F.tube([(x_, y_, .02) for x_, y_ in o], .065, 8, 'grey', closed=True); F.tube([(x_*.93, y_*.93, .015) for x_, y_ in o], .05, 6, 'grey', closed=True); F.plate([(x_*.95, y_*.95) for x_, y_ in o][::-sg], .02, m=T(0, 0, .0), c=.0, mat='dark')
        with F.at(T(-sg*.28, .02, 0) @ RZ(sg*.42) @ Matrix.Scale(size, 4)):
            F.lathe([(.42, -.2), (.46, .06), (.42, .18), (.3, .14), (.26, -.2)], 0, .85, 0, 'z', 24, 'grey'); F.lathe([(.29, .1), (0, .09)], 0, .85, 0, 'z', 16, 'black'); F.beam((0, .85, .16), (0, -1.0, .3), .2, .2, 'grey'); F.side(soft([(.08, -1.36), (.5, -1.3), (.56, -.98), (.1, -.84)], 1), 1.25, 0, mat='grey')
            for q in (-1, 1): F.plate(soft([(-.24, 0), (.24, 0), (.2, .74), (0, 1.2), (-.2, .74)], 1)[::1], .11, m=T(q*.47, -1.12, .38) @ RZ(-q*.16) @ RX(.14), c=.012, mat='grey')


def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC
    F.tube([(0, h, z) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in [lerp(2.9, 11.6, i/24) for i in range(25)]]], .05, 7, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), sh(z)+.015, z) for z in [lerp(ZB, 66.4, i/56) for i in range(57)]], .045, 6, 'grey'); strake(F, sg, ZB, 65.2, lambda z: sh(z)-.66, .035, 48)
        F.tube([(sg*(ME(z)+.012), MY(z)+.012, z) for z in [lerp(-65.8, ZB-.02, i/120) for i in range(121)]], .045, 6, 'grey'); strake(F, sg, -65, ZB-2.6, lambda z: MY(z)-.7, .05, 90)
        F.tube([(sg*(L.half(z, v)+.02), v, z) for z, v in [(ZB-2.6, MY(ZB)-.7), (ZB-1.4, MY(ZB)+.2), (ZB-.2, sh(ZB)-1.4), (ZB+1.6, sh(ZB)-1.0)]], .05, 7, 'grey'); strake(F, sg, ZB+1.6, 46, lambda z: sh(z)-1.0, .05, 50)                      # her sheer strake steps up over the break, as it shows in every photograph of the class
        strake(F, sg, -63, 60, lambda z: .9+max(0, z-24)*.026, .022, 90); strake(F, sg, 26, 62, lambda z: 2.3+.02*(z-26), .022, 40)
        for i in range(34):
            z = -59+3.45*i; t = MY(z) if z < ZB else sh(z); F.tube([(sg*(L.half(z, v)+.003), v, z) for v in [lerp(.12, t-.05, k/6) for k in range(7)]], .015, 5, 'grey')
        for i in range(17): z = 21.4+2.1*i; (scuttle(F, sg, z, sh(z)-1.75) if i % 6 != 4 and not 55.4 < z < 60 else None)
        for i in range(14): z = 21.0+2.35*i; (scuttle(F, sg, z, 1.95+.01*(z-21)) if i % 5 != 3 and z < 53 else None)
        for i in range(13): z = -58.6+2.35*i; (scuttle(F, sg, z, MY(z)-1.15) if i % 5 != 3 else None)
        for z in (24.6, 33, 45, 15, 4, -6, -18, -29, -38, -49):
            t = sh(z) if z > ZB else MY(z); F.tube([(sg*(L.half(z, t-.5)-.04), t-.5, z)]+[(sg*(L.half(z, v)+.045), v, z) for v in [lerp(t-.58, .9, k/6) for k in range(7)]], .038, 6, 'grey')
        for z in (28.4, 8.4, -8.4, -35.0):
            v = .8; h1 = (sh(z) if z > ZB else MY(z))-.25
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.18), (sg*(x+.1), v, z-.18), (sg*(x+.1), v, z+.18), (sg*(x-.02), v, z+.18)], .013, 4, 'rail'); v += .34
        one_anchor(F, sg, 57.6, 4.95, .8)
        o = lambda a: (sg*(L.half(-55.6+2.9*math.cos(a), .6)+1.1*math.sin(a)**.8), .6, -55.6+2.9*math.cos(a)); F.tube([o(lerp(.02, pi-.02, i/16)) for i in range(17)], .06, 7, 'grey')
        for a in (.5, 1.05, 1.57, 2.1, 2.65): x, v, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.04), v, lerp(z, -55.6, .2)), .035, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+.9)-.04), v+.9, lerp(z, -55.6, .2)), .03, 6, 'grey')
        for e in (0, .07, .14): strake(F, sg, -63, ZB-3.2, lambda z, e=e: MY(z)-.36-e, .022, 100, .02); strake(F, sg, ZB+1.2, 55.0, lambda z, e=e: 2.75+.008*(z-ZB)+e, .022, 44, .02); F.tube([(sg*(L.half(z, v)+.03), v, z) for z, v in [(lerp(ZB-3.2, ZB+1.2, i/6), lerp(MY(ZB)-.36-e, 2.76+e, i/6)) for i in range(7)]], .022, 5, 'grey')


def break_(out):
    """Where her forecastle ends: the bulkhead, its doors, her side running down to her main deck in a slope, the ladders."""
    A = P('Break'); out.append(A); z = ZB; w0, w1 = L.half(z, MY(z)), L.half(z, FC(z)); top = [(w1*(1-k/6), U(w1*(1-k/6), z+.01)+.0, z) for k in range(13)]
    A.add([(-w0, MY(z)-.03, z), (w0, MY(z)-.03, z)]+top, [tuple(range(15))[::-1]], 'grey'); A.tube([(x, y+.01, z_-.02) for x, y, z_ in top], .04, 5, 'grey')
    for s in (1, -1):
        n = 8; zz = [z-3.3*i/n for i in range(n+1)]; hi = lambda q: lerp(FC(z), MY(q)+.02, ((z-q)/3.3)**.8); V = [(s*L.half(q, MY(q)), MY(q)-.02, q) for q in zz]+[(s*lerp(w1, L.half(q, MY(q)), (z-q)/3.3), hi(q), q) for q in zz]; I = [(x-s*.05, y, q) for x, y, q in V]; F = [(i, i+1, n+2+i, n+1+i) for i in range(n)]
        A.add(V, [f[::-1] if s > 0 else f for f in F], 'grey'); A.add(I, [f if s > 0 else f[::-1] for f in F], 'grey'); A.tube(V[n+1:], .045, 6, 'grey'); [A.beam((s*(L.half(q, MY(q))-.06), MY(q), q), (s*(L.half(q, MY(q))-.06), hi(q)-.05, q), .05, .12, 'grey') for q in (z-.8, z-1.7)]
        A.push(T(s*3.6, U(3.5, z-.3)+.06, z) @ RY(pi)); A.door(0, 0, 0, 'z+', .7, 1.62); A.pop(); A.push(T(s*4.75, 4.4, z) @ RY(pi)); A.port(0, 0, 0, 'z+', .14); A.pop()
        ladderway(A, s*2.6, z-1.5, U(2.6, z-1.5)+.02, z-.05, FC(z)+.02, .6) if False else A.rungs(s*2.75, U(2.7, z-.2)+.25, FC(z), z-.03, 'z-', .4, .33, .11)
        phone(A, s*4.0, 4.0, z-.04, pi) if False else None; hosecoil(A, s*4.25, 4.4, z-.03, pi)


# ---- her forecastle ------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for z in [lerp(ZB+.6, 51, i/17) for i in range(18)]: w = ME(z)-.2; F.tube([(x, U(x, z)+.004, z) for x in [lerp(-w, w, k/8) for k in range(9)]], .014, 4, 'brass')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)-.2), U(ME(z)-.2, z)+.004, z) for z in [lerp(ZB+.1, 51, i/24) for i in range(25)]], .014, 4, 'brass')
        zh, xh, zc, xc = 58.6, sg*1.35, 53.4, sg*1.0; n = 14; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+.6, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.09, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.34, zc+.36)], .052)
        F.lathe([(.38, 0), (.38, .1), (.27, .18), (.18, .18), (.18, .02), (0, .02)], xh, U(xh, zh), zh+.05, 'y', 20, 'grey'); x, z = f(.45); F.box(.32, .2, .62, x, U(x, z)+.12, z, .03, 'grey'); F.beam((x, U(x, z)+.2, z), (x, U(x, z)+.44, z-.26), .05, .05, 'dark')
        x, z = xc, zc; v = U(x, z); F.lathe([(.58, -.03), (.58, .06), (.46, .1), (.36, .2), (.28, .3), (.27, .6), (.31, .76), (.42, .84), (.42, .93), (.32, 1.0), (0, 1.02)], x, v, z, 'y', 28, 'grey'); [F.beam((x+.285*math.cos(a), v+.28, z+.285*math.sin(a)), (x+.33*math.cos(a), v+.74, z+.33*math.sin(a)), .05, .05, 'grey') for a in [2*pi*i/8 for i in range(8)]]
        F.lathe([(.08, 0), (.06, .55), (0, .56)], x+sg*.8, U(x, z-1), z-.9, 'y', 10, 'grey'); F.handwheel(.18, x+sg*.8, U(x, z-1)+.6, z-.9, ax='y', mat='dark', knob=False)
        for z, w, r, hh in ((56.0, 2.0, .24, .72), (50.6, 2.7, .26, .78), (47.4, 3.2, .24, .75), (39.4, 4.0, .28, .8), (33.0, 4.1, .26, .85), (28.8, 3.4, .28, .9), (25.0, 4.4, .24, .75), (21.4, 3.7, .24, .75), (60.6, .85, .2, .62)): mushroom(F, sg*w, U(w, z), z, r, hh)
        cowl(F, sg*2.7, U(2.7, 32.0), 31.9, 0, .22, 1.15); hatch(F, sg*2.8, U(2.8, 52.4), 52.4, .75, 1.0) if sg > 0 else None; hatch(F, sg*3.6, U(3.6, 29.6), 29.6-.6, .75, 1.0); hatch(F, sg*4.2, U(4.2, 36.6), 36.6, .7, .95)
        hosereel(F, sg*3.0, U(3, 30.4), 30.6, sg*pi/2, .34, .5); hosereel(F, sg*2.6, U(2.6, 49.0), 48.9, sg*.3, .3, .46) if sg < 0 else None; F.box(1.2, .8, .6, sg*2.3, U(2.3, 29.4)+.42, 29.9, .04, 'grey'); valve(F, sg*1.9, U(2, 32.4)+.5, 32.6, 0, .1, .08, .5)
        for x, z, _ in AG1[:3]: F.lathe([(.6, 0), (.6, .045), (.54, .06)], sg*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(F, sg*(x-1.05), U(x-1, z)-.01, z-.9, .7, .55, .4, sg*pi/2)
        q = [(ME(z)-.14, z) for z in (19.9, 21.4, 22.6)]; F.wall(side(q, sg), lambda a, b: U(a, b)-.03, lambda a, b: U(a, b)+1.02, .03); F.tube([(a, U(a, b)+1.02, b) for a, b in side(q, sg)], .03, 6, 'grey'); q = [(ME(z)-.14, z) for z in (25.4, 27.0, 29.0)]; F.wall(side(q, sg), lambda a, b: U(a, b)-.03, lambda a, b: U(a, b)+1.02, .03); F.tube([(a, U(a, b)+1.02, b) for a, b in side(q, sg)], .03, 6, 'grey')                         # the splinter plates along her side by her bridge
    hatch(F, 0, U(0, 56.2), 56.2, .72, .95); hatch(F, 0, U(0, 62.4), 62.2, .55, .7); hatch(F, 0, U(0, 48.8), 48.4, .72, .95)
    K_.lines(F, fr(65.9), fr(29.2), 1.35, h=.95); K_.lines(F, fr(25.2), fr(22.8), 1.2, h=.95)
    for sg in (1, -1):
        for z in (62.4, 51.6, 34.4): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(F, sg*(e-.16), U(e-.1, z), z, -sg*a, .72, .3)
        for z in (61.0, 49.6, 36.6): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(F, sg*(e-.62), U(e-.6, z), z, -sg*a, .115, .42, .56)
    z = 66.5; v = FC(z)+.02                                                              # the bull ring cast into the head of her stem, her jackstaff over it
    q = lambda w, zz, yy, h: [(w*math.cos(t)*(1 if math.sin(t) > 0 else .9), yy+h*math.sin(t), zz) for t in [2*pi*k/16 for k in range(16)]]; rings_(F, [q(.16, z+.7, v-.02, .1), q(.3, z+.56, v-.05, .17), q(.42, z+.12, v-.06, .2), q(.5, z-.5, v-.08, .18), q(.52, z-1.4, v-.12, .13)]); F.add(q(.16, z+.7, v-.02, .1), [tuple(range(16))[::-1]], 'grey')
    F.tube([(-.4*math.cos(a), v+.06+.5*math.sin(a)**.8, z+.24) for a in [pi*k/16 for k in range(17)]], .12, 10, 'grey'); [F.tube([(e*.4, v+.3, z+.2), (e*.42, v+.22, z-.2), (e*.44, v+.02, z-.8)], .1, 9, 'grey') for e in (-1, 1)]
    [F.lathe([(.16, 0), (.11, .06), (.09, .24), (.14, .28), (.14, .32), (0, .33)], q*.36, U(.3, 65.2), 65.2, 'y', 14, 'grey') for q in (-1, 1)]; F.tube([(.24, v+.02, z-.45), (.24, v+2.7, z-.32), (.24, v+4.2, z-.1)], .035, 8, 'grey'); F.lathe([(.07, 0), (.07, .05), (0, .1)], .24, v+4.2, z-.1, 'y', 10, 'grey'); [F.rod((.24+q*.4, U(.3, 64.2), 64.1), (.24, v+2.6, z-.33), .024, 6, 'grey') for q in (-1, 1)]
    v0 = U(0, Z1); F.lathe([(2.36, v0-.3), (2.36, v0+.2), (2.28, v0+.26), (0, v0+.26)], 0, 0, Z1, 'y', 60, 'grey'); F.ring(2.38, .03, 0, v0+.04, Z1, 'y', 60, 5, 'grey')
    # No.2's tower: a round trunk her gunhouse turns on, a deckhouse behind it with her crew's shelter
    v0 = U(0, Z2); F.lathe([(2.46, v0-.4), (2.46, Y2-.55), (2.62, Y2-.42), (2.62, Y2-.3), (2.36, Y2-.24), (2.36, Y2), (0, Y2)], 0, 0, Z2, 'y', 64, 'grey'); [F.ring(2.47, .028, 0, v, Z2, 'y', 64, 5, 'grey') for v in (v0+.05, lerp(v0, Y2, .45), Y2-.62)]
    for a in (.7, 1.5, -.7, -1.5): F.push(T(0, 0, Z2) @ RY(a)); F.port(0, lerp(v0, Y2, .62), 2.46, 'z+', .14); F.beam((.55, v0, 2.47), (.55, Y2-.6, 2.47), .07, .012, 'grey'); F.pop()
    for a in (2.0, -2.0): F.push(T(0, v0+.1, Z2) @ RY(a)); F.door(0, 0, 2.44, 'z+', .64, 1.52); F.rungs(.75, .3, Y2-v0-.3, 2.44, 'z+', .38, .32, .1); F.pop()
    o = [(1.5, 31.7), (1.7, 32.1), (1.7, 34.0)]; F.prism(mirror(o), lambda a, b: U(a, b)-.05, 7.2, 'grey', top=False, bottom=False); deck_plate(F, lip(mirror(o)), 7.24, .08, 'grey'); ports(F, o[1], o[2], 6.75, (.3, .7), .13); F.push(T(0, U(0, 31.7)+.08, 31.7) @ RY(pi)); F.door(0, 0, 0, 'z+', .66, 1.5); F.pop(); lines_on(F, [(1.65, 33.4), (1.65, 32.1), (1.45, 31.75), (-1.45, 31.75), (-1.65, 32.1), (-1.65, 33.4)], 7.24, h=.85, every=1.0); [F.locker(s*.8, 7.24, 32.5, .7, .6, .36, 0, 'grey') for s in (1, -1)]


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------
LB = [(1.9, 19.7), (2.45, 20.0), (2.64, 20.7), (2.68, 22.0), (2.68, 23.4), (2.54, 24.6), (2.16, 25.6), (1.58, 26.3), (.86, 26.68), (.26, 26.78)]              # the tower, plumb from her forecastle to the foot of its windows
WG = [(2.3, 18.7), (3.5, 18.8), (3.85, 19.5), (3.85, 23.4), (3.3, 24.3), (2.6, 24.5)]                                                                       # the lookouts' gallery at either side of it
UPR = [(2.2, 18.7), (3.2, 18.75), (3.55, 19.4), (3.55, 23.0), (3.1, 23.6), (2.75, 23.7)]                                                                     # her upper bridge's wings over the galleries
r3 = lambda o, y, k=1.0: [(x*k, y, 23+(z-23)*k) for x, z in mirror(o)]


def bridge(out):
    B = P('Bridge'); out.append(B); o = mirror(LB); B.prism(o, lambda a, b: U(a, b)-.05, SILL, 'grey', top=False, bottom=False); rng = random.Random(5); y0 = U(2.6, 23); n = len(LB)
    for v in (y0+.04, 6.9, 8.55, GD+.02): B.tube([(a*1.003, v if v > y0+.1 else U(a, b)+.04, 23+(b-23)*1.003) for a, b in o], .03 if v < 7 else .02, 5, 'grey', closed=True)
    for i in range(1, n-1):
        a, b = LB[i], LB[i+1]; l = math.dist(a, b); k = max(1, round(l/1.05))
        ports(B, a, b, 10.2, [(j+.5)/k for j in range(k)], .15) if i >= 5 else None; ports(B, a, b, 8.0, [(j+.5)/k for j in range(k)], .15) if i != 3 else ports(B, a, b, 8.0, (.25, .75), .15)
        if i in (2, 4, 6, 8): ports(B, a, b, 6.35, (.5,), .15)
        x, z, w = wallspot(a, b, .0); [B.beam((s*x*1.003, y0+.05, 23+(z-23)*1.003), (s*x*1.003, SILL-.05, 23+(z-23)*1.003), .02, .07, 'grey') for s in (1, -1)] if i % 2 else None
    doors(B, LB[3], LB[4], y0+.1, (.6,), .66, 1.55); doors(B, LB[1], LB[2], y0+.1, (.4,), .5, 1.5); doors(B, LB[3], LB[4], GD+.05, (.3,), .62, 1.42)
    for i, busy in ((2, []), (3, [(.6, .3)]), (4, [])): wall_gear(B, LB[i], LB[i+1], y0+.1, 9.3, busy, rng)
    for s in (1, -1):
        # the pair of great ventilators that stand against her side, their heads turned aft; the pipes that climb between them; the flag lockers and what hangs under the gallery
        for z, h, r in ((20.55, 8.6, .36), (21.5, 7.7, .32)):
            x = 2.68+r+.05; yb = U(x, z); B.tube([(s*x, yb-.02, z), (s*x, h-.6, z), (s*x, h-.22, z-.06), (s*x, h-.02, z-.24), (s*x, h, z-.5)], r, 14, 'grey'); B.ring(r+.02, .03, s*x, h, z-.5, 'z', 18, 5, 'grey'); B.lathe([(r*.9, 0), (0, .002)], s*x, h, z-.505, '-z', 16, 'black'); [B.ring(r+.015, .02, s*x, v, z, 'y', 18, 5, 'grey') for v in (yb+.06, lerp(yb, h, .5))]
        for k, z in enumerate((22.0, 22.15, 22.3)): B.tube([(s*2.74, y0+.1, z), (s*2.74, 8.9-.12*k, z), (s*2.78, 9.2-.12*k, z-.1), (s*2.78, 9.38-.1*k, z-.5), (s*2.78, 9.4-.1*k, 20.2)], .035, 6, 'grey')
        B.tube([(s*2.74, y0+.05, 24.0), (s*2.74, GD-.12, 24.0)], .05, 7, 'grey'); extinguisher(B, s*2.7, y0+.9, 22.62, s*pi/2); hosecoil(B, s*2.69, y0+1.35, 22.9, s*pi/2) if False else None; B.locker(s*3.0, U(3, 24)-.01, 23.9, .9, .5, .4, s*pi/2, 'grey')
        q = side([(2.3, 18.7), (3.5, 18.8), (3.85, 19.5), (3.85, 23.4), (3.3, 24.3), (2.5, 24.7), (2.62, 23.4), (2.62, 20.7), (1.9, 19.75)], s); deck_plate(B, q, GD, .1); w = side(WG, s); shield(B, w, GD-.08, GD+1.06, every=1.0); plated(B, w, GD-.04, GD+1.0, 1.2)
        for z in (19.4, 20.8, 22.2, 23.5): bracket(B, (s*2.6, z), (s*3.75, z), GD-.1, 1.0, .05)
        glasses(B, s*3.3, GD, 23.2, s*1.1); glasses(B, s*3.35, GD, 21.9, s*1.6); glasses(B, s*3.2, GD, 19.7, s*2.3); lamp60(B, s*3.25, GD, 20.8, s*1.7); voicepipes(B, s*2.95, GD, 22.6, s*pi/2, 2, 1.0); B.rungs(s*2.7, y0+.3, GD-.1, 23.55, 'x+' if s > 0 else 'x-', .4, .33, .11) if False else None
        with B.at(T(s*3.98, GD+.5, 21.4) @ RY(s*pi/2)): B.ring(.31, .075, 0, 0, .0, 'z', 26, 8, 'white'); [B.box(.17, .06, .17, .31*math.cos(a), .31*math.sin(a), .0, .02, 'dark', RZ(a+pi/2)) for a in (.8, 2.37, 3.94, 5.5)]
        B.beam((s*3.5, GD-.12, 24.0), (s*3.5, GD-.12, 25.5), .5, .05, 'grey'); B.lathe([(.16, 0), (.19, .05), (.19, .34), (.12, .42), (0, .44)], s*3.5, GD-.09, 24.65, 'y', 16, 'grey'); B.lathe([(.196, .08), (.196, .3)], s*3.5, GD-.09, 24.65, 'y', 16, 'glass'); B.cube(.03, .42, 1.2, s*3.27, GD+.1, 24.9, 'black')                     # her side lamp and its screen
    B.prism([(x*.99, 23+(z-23)*.99) for x, z in o], 10.04, 10.1, 'deck')


def compass_bridge(out):
    """The row of windows round the head of her tower, its roof, and the open bridge on it: a screen, glasses, a small rangefinder."""
    B = P('Compass_Bridge'); out.append(B); IN = [(x-.08, z-.08) for x, z in LB[2:]]; B.prism(mirror([(1.85, 19.75), (2.4, 20.1)]+IN), SILL-.1, RF-.1, 'grey', top=False, bottom=False); w = whole(LB[2:]); wi = whole(IN)
    windows(B, wi, SILL+.42, .56, .5, .68, .0); B.tube([(x*1.004, SILL, 23+(z-23)*1.004) for x, z in w], .04, 5, 'grey')
    # her roof, turned down at its edge, run out over the galleries as her upper bridge's wings
    R_ = [(1.9, 18.6), (3.3, 18.65), (3.68, 19.35), (3.68, 23.1), (3.2, 23.75), (2.86, 23.85), (2.72, 24.7), (2.32, 25.72), (1.7, 26.46), (.94, 26.86), (.3, 26.98)]; k_ = lambda k, y: [(x*k, y, 22.6+(z-22.6)*k) for x, z in mirror(R_)]
    rings_(B, [k_(*q)[::-1] for q in ((.985, RF-.2), (1, RF-.17), (1, RF-.05), (.99, RF))]); B.prism([(x, z) for x, _, z in k_(.985, 0)], RF-.22, RF-.2, 'grey', top=False); B.tube(k_(1.002, RF-.11), .03, 5, 'grey', closed=True)
    f = whole([(2.62, 23.85), (2.5, 24.7), (2.12, 25.6), (1.55, 26.25), (.85, 26.62), (.26, 26.72)]); shield(B, f, RF-.02, RF+1.12, every=.85); plated(B, f, RF+.02, RF+1.06, 1.0); [B.beam((x*1.0, RF+1.1, z), (x*1.09, RF+1.36, 22.4+(z-22.4)*1.07), .5, .03, 'grey', ) for x, z in f[1:-1]]
    for s in (1, -1):
        q = side([(1.5, 18.72)]+UPR[1:], s); shield(B, q, RF-.02, RF+1.1, every=1.0); plated(B, q, RF+.02, RF+1.04, 1.2); [bracket(B, (s*2.62, z), (s*3.5, z), RF-.2, .7, .05) for z in (19.6, 21.2, 22.8)]
        for z in (19.0, 21.0, 23.0): B.tube([(s*3.4, GD, z+(.5 if z < 20 else 0)), (s*3.4, RF-.2, z+(.5 if z < 20 else 0))], .045, 7, 'grey')
        glasses(B, s*1.9, RF, 25.0, s*.7); glasses(B, s*2.2, RF, 24.2, s*1.3); glasses(B, s*3.0, RF, 22.8, s*1.5); voicepipes(B, s*.9, RF, 26.2, 0, 2, 1.0); B.locker(s*2.0, RF, 23.5, .8, .5, .4, 0, 'grey'); B.tube([(s*1.6, RF, 26.1), (s*1.62, RF+2.3, 26.2)], .03, 6, 'grey'); B.lathe([(.05, 0), (.07, .05), (.05, .1), (.07, .15), (0, .2)], s*1.62, RF+2.28, 26.2, 'y', 8, 'dark')
    compass_stand(B, 0, RF, 25.7); sight95(B, 0, RF, 24.4, 0); B.box(1.3, .1, .8, 0, RF+.05, 25.6, .02, 'wood')
    # her director, on its trunk at the after end of the wings
    z = 20.9; B.lathe([(1.42, 0), (1.42, .1), (1.3, .16), (1.3, 1.05), (1.44, 1.14), (1.44, 1.24), (0, 1.24)], 0, RF-.02, z, 'y', 46, 'grey'); [B.ring(1.31, .022, 0, RF+v, z, 'y', 46, 5, 'grey') for v in (.4, .85)]; B.push(T(0, RF+.1, z) @ RY(pi)); B.door(0, -.02, 1.29, 'z+', .5, .85); B.pop(); director94(B, 0, RF+1.2, z)
    [B.rungs(s*1.31, RF+.2, RF+1.9, z+.2, 'x+' if s > 0 else 'x-', .36, .3, .1) for s in (1, -1)]


def compass_stand(p, x, y, z): p.lathe([(.24, 0), (.24, .05), (.13, .1), (.11, .8), (.2, .9), (.22, 1.05), (.17, 1.18), (0, 1.22)], x, y, z, 'y', 18, 'grey'); [p.lathe([(0, -.09), (.09, 0), (0, .09)], x+q*.27, y+.98, z, 'y', 10, 'dark') for q in (-1, 1)]


def platforms(out): pass


PB = [(1.75, 13.9), (2.0, 14.3), (2.0, 17.6), (2.3, 18.6)]


def shelter(out):
    """What trails aft of her bridge: the open deck with canvas laced over its rail, the wireless room under it on struts over the break, the ladders."""
    A = P('Shelter'); out.append(A); o = [(1.75, 14.7), (1.75, 19.9)]; A.prism(mirror(o), 7.15, GD-.1, 'grey', top=False, bottom=True); [A.tube([(x*1.004, v, z) for x, z in mirror(o)], .028, 5, 'grey', closed=True) for v in (7.17, 9.2)]; deck_plate(A, mirror(PB+[(2.3, 19.9)]), GD+.0, .1)
    rng = random.Random(8); doors(A, o[0], o[1], 7.27, (.3,), .66, 1.6); ports(A, o[0], o[1], 8.7, (.1, .55, .75), .15); wall_gear(A, o[0], o[1], 7.25, 9.4, [(.3, .13)], rng)
    A.push(T(0, 7.27, 14.7) @ RY(pi)); A.door(-.9, 0, 0, 'z+', .62, 1.5); A.port(.5, 1.4, 0, 'z+', .15); A.port(1.1, 1.4, 0, 'z+', .15); A.box(.5, .4, .3, .6, .5, .16, .03, 'grey'); A.pop()
    for s in (1, -1):
        q = side([(.02, 13.85)]+PB, s); shield(A, q, GD-.08, GD+1.05, every=1.0); plated(A, q, GD-.04, GD+1.0, 1.2)
        V = []; n = 44                                                                   # the canvas over her rail
        for i in range(n+1):
            z = lerp(14.3, 17.6, i/n); d = .028*math.sin(i*1.05)+.02*math.sin(i*2.3+1); w = .05*abs(math.sin(i*pi/8)); f_ = .035*math.sin(i*.6)
            for v, e in ((GD-.02+w, .05), (GD+.14+w, .1+d*.6), (GD+.36, .13+d), (GD+.62+f_, .145-d), (GD+.86+f_, .12+d*.8), (GD+1.03+f_*.6, .08), (GD+1.13+f_, .0), (GD+1.12+f_, -.08), (GD+.98, -.13)): V.append((s*(2.04+e), v, z))
        A.add(V, [g if s < 0 else g[::-1] for g in [(i*9+j, i*9+j+1, (i+1)*9+j+1, (i+1)*9+j) for i in range(n) for j in range(8)]], 'canvas'); [A.tube([(s*2.1, GD-.02, z), (s*2.07, GD-.16, z+.06), (s*1.94, GD-.2, z+.1)], .009, 4, 'rail') for z in [14.5+.39*k for k in range(8)]]
        for z in (15.0, 17.2): A.tube([(s*1.6, 7.15, z), (s*1.6, H1T, z)], .08, 8, 'grey'); A.lathe([(.16, 0), (.16, .03), (.09, .09)], s*1.6, H1T, z, 'y', 10, 'grey')
        A.rod((s*1.6, 7.05, 15.0), (s*1.6, H1T+.1, 17.2), .035, 6, 'grey'); A.rod((s*1.6, 7.05, 17.2), (s*1.6, H1T+.1, 15.0), .035, 6, 'grey')
        w = [(1.75, 14.8), (2.65, 14.8), (2.65, 19.7), (1.75, 19.7)]; A.prism(side(w, s), 7.07, 7.15, 'grey'); lines_on(A, side([(1.8, 14.85), (2.6, 14.85), (2.6, 18.0)], s), 7.15, h=.95, every=1.0); [bracket(A, (s*1.65, z), (s*2.6, z), 7.07, .75, .04) for z in (15.1, 16.8, 18.6)]
        ladderway(A, s*2.2, 20.9 if False else 20.0, FC(ZB)+.02, 18.9, 7.15, .56) if False else A.rungs(s*2.66, H1T+.1, 7.7, 19.2, 'x+' if s > 0 else 'x-', .4, .33, .1); ladderway(A, s*1.2, 13.2, H1T+.02, 14.55, 7.15, .5) if s > 0 else None
        A.beam((s*2.0, GD-.12, 14.6), (s*1.75, 8.5, 14.8), .06, .1, 'grey'); A.beam((s*2.0, GD-.12, 17.4), (s*1.75, 8.5, 17.4), .06, .1, 'grey')
    stand_box(A, -1.0, GD, 19.3, 0, 2); A.box(1.5, .75, .5, .9, GD+.38, 14.4, .04, 'grey'); glasses(A, 1.5, GD, 18.4, 1.9); glasses(A, -1.5, GD, 18.4, -1.9)


def foremast(out):
    """Her foremast: two pairs of legs braced like a crane's, the stage on the fore pair for the surface search set's horns; the after pair run on aloft to carry the air set's ladder, the yards and the lamps."""
    M_ = P('Foremast'); out.append(M_); H = 16.3; fore = [((q*1.05, GD-.02, 17.5), (q*.55, H, 16.95)) for q in (1, -1)]; aft = [((q*.95, GD-.02, 14.6), (q*.2, 20.2, 12.0)) for q in (1, -1)]; at = lambda l, y: tuple(lerp(l[0][k], l[1][k], (y-l[0][1])/(l[1][1]-l[0][1])) for k in range(3))
    for a, b in fore+aft: M_.tube([a, b], .11, 10, 'grey'); M_.lathe([(.24, 0), (.24, .05), (.13, .14)], a[0], a[1]+.02, a[2], 'y', 12, 'grey')
    lv = (GD+.1, 12.2, 14.2, H-.15); L4 = fore+aft
    for v in lv[1:3]: [M_.beam(at(L4[i], v), at(L4[j], v), .07, .14, 'grey') for i, j in ((0, 1), (2, 3), (0, 2), (1, 3))]
    for v0, v1 in zip(lv, lv[1:]):
        for i, j in ((0, 1), (0, 2), (1, 3), (2, 3)): M_.rod(at(L4[i], v0), at(L4[j], v1), .035, 6, 'grey'); M_.rod(at(L4[j], v0), at(L4[i], v1), .035, 6, 'grey')
        for l in L4: M_.lathe([(.13, -.12), (.15, -.1), (.15, .1), (.13, .12)], *at(l, v1), 'y', 10, 'grey')
    o = [(.5, 12.9), (.8, 13.2), (.95, 15.8), (1.25, 16.3), (1.25, 17.6), (.55, 18.5)]; deck_plate(M_, mirror(o), H+.06, .08, 'grey'); [M_.beam((q*.6, H-.1, 13.0), (q*.6, H-.1, 18.4), .05, .26, 'grey') for q in (-1, 1)]; [M_.beam((-1.0, H-.08, z), (1.0, H-.08, z), .05, .22, 'grey') for z in (14.4, 15.8, 17.0)]
    for q in (-1, 1): [M_.lathe([(.08, 0), (.08, .012), (0, .012)], q*.63, H-.1, 13.6+.5*k, 'x' if q > 0 else '-x', 12, 'black') for k in range(9)]; M_.beam((q*.55, H-1.3, 16.98), (q*.95, H-.2, 17.9), .06, .1, 'grey')
    [lines_on(M_, [(q*x, z) for x, z in ((.5, 12.95), (.76, 13.2), (.9, 15.8), (1.2, 16.3), (1.2, 17.2))][::-q], H+.06, h=.9, wires=2, every=1.0) for q in (-1, 1)]; horns22(M_, 0, H+.06, 17.6)
    # aloft: the lookout's nest between the legs, lamps, the set for the air on its bracket ahead, two yards, the pole
    pz = lambda v: 12.0-(v-20.2)*.24; top = 24.1; us.pole(M_, (0, 19.6, pz(19.6)), (0, top, pz(top)), table([(19, .17), (21, .13), (top, .06)]), 16); [M_.lathe([(.2, -.1), (.2, .1), (0, .12)], *at(l, 20.1), 'y', 12, 'grey') for l in aft]
    z = 13.2; M_.lathe([(.2, 17.75), (.44, 17.95), (.5, 18.0), (.5, 19.55), (.44, 19.66), (.3, 19.72), (0, 19.74)], 0, 0, z, 'y', 30, 'grey'); [M_.ring(.51, .02, 0, y, z, 'y', 30, 5, 'grey') for y in (18.05, 18.7, 19.5)]; M_.push(T(0, 19.1, z)); M_.lathe([(.17, .49), (.17, .53), (0, .53)], ax='z', seg=16, mat='black'); M_.ring(.18, .025, 0, 0, .515, 'z', 18, 5, 'grey'); M_.pop(); [M_.beam(at(l, y), (0, y, z), .05, .08, 'grey') for l in aft for y in (18.0, 19.5)]
    for y, n, rr in ((17.0, 4, .16), (20.6, 2, .13)): zz = at(aft[0], y)[2] if y < 20 else pz(y); M_.lathe([p_ for k in range(n) for p_ in ((rr, .02+.12*k), (rr*.8, .06+.12*k), (rr*.8, .1+.12*k))]+[(0, .12*n)], 0, y, zz+.55, 'y', 16, 'brass'); M_.beam((0, y-.02, zz), (0, y-.02, zz+.7), .26, .04, 'grey')
    ladder13(M_, 0, 18.4, 14.95, 4.0, 1.1, 0); [M_.beam((0, y, zz), (0, y, 14.9), .07, .07, 'grey') for y, zz in ((18.6, 13.4), (21.9, pz(21.9)))]; M_.rod((0, 20.4, 13.0), (0, 21.8, 14.6), .03, 5, 'grey')
    for y, hy in ((20.0, 3.9), (22.9, 1.9)): zz = pz(y); us.yard_on(M_, y, zz, hy, .055, (.35, .6, .85)); [M_.rod((q*hy*.62, y, zz), (0, y+1.0, pz(y+1)), .012, 4, 'rail') for q in (-1, 1)]; [M_.lathe([(.02, 0), (.05, -.05), (.05, -.16), (0, -.2)], q*hy*t, y-.05, zz, 'y', 8, 'dark') for q in (-1, 1) for t in (.4, .55, .7, .96)]
    y = 22.9; M_.lathe([(.09, 0), (.11, .05), (.11, .2), (.06, .26), (0, .28)], -1.0, y+.05, pz(y), 'y', 12, 'brass'); M_.lathe([(.02, 0), (.02, .4)], 1.1, y+.04, pz(y), 'y', 6, 'grey'); [M_.lathe([(.0, 0), (.05, .02), (.05, .06), (0, .08)], 1.1+.13*math.cos(a), y+.42, pz(y)+.13*math.sin(a), 'y', 8, 'dark') for a in (0, 2.1, 4.2)]; M_.lathe([(.05, 0), (.05, .1), (.12, .16), (.1, .3), (0, .3)], 0, top-.02, pz(top), 'y', 10, 'grey')
    v = GD+.5
    while v < 20: q = at(aft[0], v); M_.tube([(q[0]-.12, v, q[2]-.08), (q[0]-.12, v, q[2]-.22), (q[0]+.12, v, q[2]-.22), (q[0]+.12, v, q[2]-.08)], .011, 4, 'rail'); v += .33
    M_.tube([(0, 20.9, pz(21)-.1), (0, 21.8, pz(21)-3.4)], .03, 7, 'grey'); M_.rod((0, 23.6, pz(23.6)), (0, 21.8, pz(21)-3.3), .01, 4, 'rail')


# ---- her funnel and the house under it ---------------------------------------------------------------------------------------------------------
HA_ = [(2.1, 2.9), (2.55, 3.5), (2.55, 18.6), (2.35, ZB)]
FAFT, FFWD, FWID = table([(H1T, 3.3), (5.5, 3.9), (6.4, 4.9), (7.6, 5.7), (9.0, 5.75), (12.9, 5.5)]), table([(H1T, 12.2), (6.0, 11.9), (7.4, 11.6), (9.0, 11.35), (12.9, 10.75)]), table([(H1T, 2.35), (5.5, 1.95), (6.3, 1.5), (7.4, 1.28), (12.9, 1.24)])


def lip(o, d=.05):                                                                      # an outline let out a little all round: a deck's edge stands proud of the wall under it
    zs = [z for _, z in o]; a, b = min(zs), max(zs); c = (a+b)/2; return [(x+math.copysign(d, x), z+(d if z > c+.45*(b-a) else -d if z < c-.45*(b-a) else 0)) for x, z in o]


def fore_house(out):
    A = P('Fore_House'); out.append(A); o = mirror(HA_); A.prism(o, lambda a, b: U(a, b)-.05, H1T-.05, 'grey', top=False, bottom=False); deck_plate(A, mirror([(2.15, 2.85), (2.6, 3.48), (2.6, 18.6), (2.4, ZB-.02)]), H1T, .1, 'grey'); A.tube([(x*1.003, U(x, z)+.05, z) for x, z in o], .035, 5, 'grey', closed=True); rng = random.Random(4)
    doors(A, HA_[1], HA_[2], U(2.5, 11)+.1, (.06, .5, .95), .64, 1.5); ports(A, HA_[1], HA_[2], 4.4, (.18, .3, .42, .62, .74, .86), .14); wall_gear(A, HA_[1], HA_[2], U(2.5, 11)+.1, H1T-.1, [(.06, .05), (.5, .05), (.95, .05)], rng); A.push(T(0, U(0, 2.9)+.1, 2.9) @ RY(pi)); A.door(0, 0, 0, 'z+', .66, 1.5); A.port(-1.1, 1.3, 0, 'z+', .14); A.port(1.1, 1.3, 0, 'z+', .14); A.pop()
    # the trunk that brings her foremost boilers' smoke aft into the funnel: a long low back rising to it
    G = []
    for z, h, w in ((17.0, 6.0, 1.15), (16.7, 6.75, 1.3), (15.8, 7.02, 1.34), (13.6, 7.5, 1.34), (11.6, 8.05, 1.3), (10.6, 8.5, 1.24), (9.6, 8.72, 1.1)):
        q = [(w, H1T-.05), (w, h-.75), (w*.97, h-.42), (w*.86, h-.16), (w*.62, h-.02), (0, h)]; G.append([(x, y, z) for x, y in q]+[(-x, y, z) for x, y in q[:-1][::-1]])
    V = [p for g in G for p in g]; n = len(G[0]); A.add(V, [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i)[::1] for j in range(len(G)-1) for i in range(n-1)], 'grey'); A.add(G[0], [tuple(range(n))], 'grey'); [A.tube([(x*1.004, y+.004, z) for x, y, z in g], .022, 4, 'grey') for g in G[1:-1]]
    for s in (1, -1): A.push(T(s*1.35, 6.15, 14.6) @ RY(s*pi/2)); A.box(1.3, .7, .06, 0, 0, 0, .02, 'grey'); [A.cube(1.14, .03, .05, 0, -.26+.13*k, .04, 'dark') for k in range(5)]; [A.cube(.03, .6, .06, -.5+.2*k, 0, .045, 'dark') for k in range(6)]; A.pop()
    for s in (1, -1):
        for x, z, a, k in ((1.95, 17.6, s*1.57, .95), (1.75, 3.9, s*2.2, .95)): blower(A, s*x, H1T, z, a, 1.0*k, 1.15*k, 1.12*k)
        lines_on(A, side([(2.0, 2.98), (2.45, 3.5), (2.45, 18.3)], s), H1T, h=.92, every=1.3); A.rungs(s*2.56, U(2.5, 16)+.2, H1T-.05, 8.6, 'x+' if s > 0 else 'x-', .38, .32, .1); A.rungs(s*2.56, U(2.5, 16)+.2, H1T-.05, 15.4, 'x+' if s > 0 else 'x-', .38, .32, .1); mushroom(A, s*2.0, H1T, 13.0, .22, .7); A.locker(s*2.1, H1T, 11.6, .9, .5, .4, s*pi/2, 'grey'); hosereel(A, s*2.05, H1T, 16.0, s*pi/2, .28, .42)


def funnel(out):
    """Her one broad funnel, both her uptakes in it: its after edge swept out at the foot, its head cut away aft; pipes up it, and the drain from her bridge with its two silencers."""
    A = P('Funnel'); out.append(A); N = 56; base = oval(1, 1, N, .24); sl = .38; t_ = lambda y: max(0, (y-9.0)/(11.7-9.0)); bl = 2.0
    def ring(y, k=1.0, e=0.0):
        a, f, w = FAFT(min(y, 12.9)), FFWD(min(y, 12.9)), FWID(min(y, 12.9)); c, l = (a+f)/2, (f-a)/2; return [(x*w*k+e*x, y+sl*l*q*min(1, t_(y)), c+q*l*k+e*q) for x, q in base]
    yt = 11.7; A.loft([ring(H1T-.02), ring(5.3), ring(5.7), ring(6.3), ring(7.0), ring(7.8), ring(9.0), ring(yt-bl)], 'grey', caps=False); A.loft([ring(yt-bl), ring(yt-bl, 1.012), ring(yt-.12, 1.012), ring(yt-.08, 1.0, .05), ring(yt, 1.0, .05), ring(yt+.01, .965), ring(yt-.1, .945), ring(yt-1.3, .93)], 'black', caps=False); q = ring(yt-1.3, .94); A.add(q, [tuple(range(N))[::-1]], 'black'); A.add(q, [tuple(range(N))], 'black')
    A.tube(ring(yt-bl, 1.014), .03, 5, 'grey', closed=True); [A.tube(ring(v, 1, .008), .018, 4, 'grey', closed=True) for v in (6.3, 7.1, 7.9, 8.7, 9.3)]; [A.tube(ring(v, 1.012, .01), .018, 4, 'black', closed=True) for v in (10.4, 11.1)]
    for i in range(0, N, 4): c = [ring(v, 1, .004)[i] for v in (5.7, 6.3, 7.0, 7.8, 9.0, yt-bl)]; [A.beam(a, b, .05, .012, 'grey') for a, b in zip(c, c[1:])]
    c, l, w = (FAFT(11.7)+FFWD(11.7))/2, (FFWD(11.7)-FAFT(11.7))/2, FWID(11.7)
    for e in [lerp(-.88, .88, i/9) for i in range(10)]: x = w*max(0, 1-abs(e)**2.4)**(1/2.4)*.94; A.beam((-x, yt-.2+sl*l*e, c+e*l), (x, yt-.2+sl*l*e, c+e*l), .04, .12, 'black')
    for u in (-.5, 0, .5): x = l*max(0, 1-abs(u)**2.4)**(1/2.4)*.94; A.beam((u*w, yt-.2-sl*x, c-x), (u*w, yt-.2+sl*x, c+x), .04, .12, 'black')
    for t, rr, tp, mat in ((1.2, .08, 9.2, 'grey'), (-1.2, .08, 9.2, 'grey'), (.12, .1, 13.0, 'black'), (-.12, .1, 13.0, 'black'), (3.02, .1, 10.9, 'black'), (-3.02, .1, 10.9, 'black'), (1.9, .07, 9.0, 'grey')):
        i = min(range(N), key=lambda i: abs((math.atan2(base[i][0], base[i][1])-t+pi) % (2*pi)-pi)); nx, nz = math.sin(t), math.cos(t); P_ = lambda v: (lambda p: (p[0]+nx*(rr+.05), v, p[2]+nz*(rr+.05)))(ring(min(v, 11.6))[i]); A.tube([P_(v) for v in [lerp(5.35 if nz < -.5 else 6.0, tp, k/8) for k in range(9)]], rr, 9, 'grey'); A.ring(rr+.012, .02, *P_(tp), 'y', 10, 4, mat); [A.box(rr*2+.08, .05, rr*2+.1, *P_(v), .01, 'grey', RY(t)) for v in (7.4, 8.8)]
    v = 6.2
    while v < 11.2: p = ring(v)[min(range(N), key=lambda i: abs(base[i][0]-.82)+(9 if base[i][1] > 0 else 0))]; A.tube([(p[0], v, p[2]), (p[0]+.12, v, p[2]-.02), (p[0]+.12, v, p[2]-.36), (p[0]-.03, v, p[2]-.36)], .013, 4, 'rail'); v += .34
    for y in (8.6, yt-bl-.5): [A.tube([(x, yy, z) for x, yy, z in ring(y, 1, .12)[i:i+9]], .014, 4, 'rail') for i in range(4, N-8, 13)]
    for s in (1, -1):                                                                    # the screened openings in its foot, a grating stage at either side with its ladder
        p = [(s*1.52, 6.42, 7.6)]; A.push(T(s*1.46, 6.6, 7.6) @ RY(s*pi/2)); A.box(1.5, .8, .06, 0, 0, 0, .02, 'grey'); [A.cube(1.34, .03, .05, 0, -.3+.15*k, .04, 'dark') for k in range(5)]; [A.cube(.03, .7, .06, -.6+.2*k, 0, .045, 'dark') for k in range(7)]; A.pop()
        blower(A, s*2.0, H1T, 6.4, s*1.6, .9, 1.0, 1.0); blower(A, s*2.0, H1T, 9.6, s*1.6, .9, 1.0, 1.0)
    # the drains that cross from her bridge: one ends in the silencers over her funnel's lip, one runs down beside it
    F_ = lambda v: (lambda p: (0, v, p+.32))(FFWD(min(v, 12.9))); r = .15; q = [(.35, 8.2, 14.9), (.32, 8.5, 13.2), (.2, 8.95, 11.95), (0, 9.4, FFWD(9.4)+.34), (0, 10.6, FFWD(10.6)+.32), (0, 13.1, FFWD(12.9)+.3)]; A.tube(q, r, 12, 'grey'); a = q[-1]; A.tube([(a[0], a[1], a[2]-.7), (a[0], a[1], a[2]+.7)], r*.9, 12, 'grey'); [A.lathe([(.19, -.46), (.21, -.44), (.21, .46), (.17, .46), (.17, .28), (0, .28)], a[0], a[1]+.1, a[2]+q_*.74, 'y', 16, 'grey') for q_ in (-1, 1)]
    A.tube([(-.35, 7.9, 14.9), (-.35, 8.2, 13.2), (-.4, 8.5, 12.05), (-.45, 8.3, 11.75), (-.45, 6.6, 11.95)], .12, 11, 'grey'); [A.ring(r+.02, .022, *p, 'z', 14, 5, 'grey') for p in q[1:3]]; [A.box(.36, .05, .3, 0, v, FFWD(v)+.2, .01, 'grey') for v in (9.8, 11.2)]


HB = [(1.2, -3.3), (1.5, -2.9), (1.5, 1.9), (1.2, 2.3)]


def waist(out):
    """Her open deck amidships: the platform for her triples and what stands under it, her tubes' table, the rails the torpedoes are run along, ventilators, hatches, reels."""
    A = P('Waist'); out.append(A)
    for z in [lerp(-47.4, ZB-.6, i/36) for i in range(37)]: w = ME(z)-.2; A.tube([(x, U(x, z)+.004, z) for x in [lerp(-w, w, k/8) for k in range(9)]], .014, 4, 'brass')
    for s in (1, -1): A.tube([(s*(ME(z)-.2), U(ME(z)-.2, z)+.004, z) for z in [lerp(-47.4, ZB-.1, i/36) for i in range(37)]], .014, 4, 'brass')
    o = mirror(HB); A.prism(o, lambda a, b: U(a, b)-.05, PL-.05, 'grey', top=False, bottom=False); A.tube([(x*1.003, U(x, z)+.05, z) for x, z in o], .035, 5, 'grey', closed=True); doors(A, HB[1], HB[2], U(1.5, 0)+.1, (.25, .8), .62, 1.5); ports(A, HB[1], HB[2], 4.7, (.45, .62), .14); wall_gear(A, HB[1], HB[2], U(1.5, 0)+.1, PL-.15, [(.25, .13), (.8, .13)], random.Random(6))
    q = [(.4, -5.3), (2.5, -5.35), (4.7, -5.2), (5.35, -4.5), (5.45, -3.2), (5.2, -2.0), (4.9, -1.35), (5.1, -.4), (5.2, .9), (4.9, 1.9), (4.2, 2.5), (1.5, 2.65), (.4, 2.65)]; deck_plate(A, mirror(q), PL, .09); [A.beam((-5.0, PL-.2, z), (5.0, PL-.2, z), .08, .2, 'grey') for z in (-4.5, -1.9, .4, 2.0)]; [A.beam((s*x, PL-.2, -4.9), (s*x, PL-.2, 2.3), .08, .2, 'grey') for s in (1, -1) for x in (2.2, 4.3)]
    A.lathe([(1.5, 0), (1.5, .05), (0, .05)], 0, PL-.02, -.4, 'y', 30, 'grey') if False else None
    for s in (1, -1):
        f = side(q[1:12], s); shield(A, f, PL-.07, PL+1.0, every=.95); plated(A, f, PL-.03, PL+.94, 1.25)
        for x, z in ((4.7, -3.9), (4.7, -.9), (4.6, 1.5), (2.6, -4.3)): v = U(x, z); A.tube([(s*x, v-.02, z), (s*x, PL-.2, z)], .09, 9, 'grey'); A.lathe([(.2, 0), (.2, .04), (.11, .12)], s*x, v, z, 'y', 12, 'grey'); [A.side([(z+e*.08, PL-.28), (z+e*.6, PL-.28), (z+e*.08, PL-.9)], .03, s*x, mat='grey') for e in (-1, 1)] if x > 4 else None
        for z0, z1 in ((-3.9, -.9), (-.9, 1.5)): A.rod((s*4.68, U(4.6, z0)+.2, z0), (s*4.68, PL-.4, z1), .03, 6, 'grey'); A.rod((s*4.68, U(4.6, z1)+.2, z1), (s*4.68, PL-.4, z0), .03, 6, 'grey')
        for x, _, z, _ in A3[:2]: A.lathe([(.95, 0), (.95, .05), (.88, .07)], s*x, PL-.02, z, 'y', 30, 'grey')
        for x, z, a in ((4.85, -4.35, s*1.1), (4.85, -2.45, s*1.6), (4.65, 1.75, s*1.0), (2.2, 2.2, 0), (2.3, -4.95, 0)): A.locker(s*x, PL, z, .66, .62, .34, a, 'grey')
        A.rungs(s*1.51, U(1.5, -2.6)+.2, PL-.1, -2.45, 'x+' if s > 0 else 'x-', .38, .32, .1); A.rungs(s*4.82, U(4.7, .4)+.2, PL+.4, .5, 'x+' if s > 0 else 'x-', .36, .32, .1); mushroom(A, s*1.0, PL, -4.3, .24, .75); cowl(A, s*.9, PL, 1.6, 0, .24, 1.2)
    lines_on(A, [(-2.4, -5.3), (2.4, -5.3)], PL, h=.95, every=1.2); lines_on(A, [(1.5, 2.6), (-1.5, 2.6)], PL, h=.95, every=1.2); sight95(A, 0, PL, -3.6, pi); sight95(A, 0, PL, 1.0, 0)
    us.pole(A, (0, PL, -1.3), (0, 11.0, -1.35), table([(6, .1), (11, .04)]), 12); us.yard_on(A, 10.2, -1.34, 1.0, .03, (.5, .9)); [A.rod((s*1.1, PL+.05, -1.3), (0, 8.6, -1.32), .02, 5, 'grey') for s in (1, -1)]
    # her tubes' table
    v = U(0, T1); A.lathe([(1.62, v-.3), (1.62, v+.17), (1.55, v+.24), (0, v+.24)], 0, 0, T1, 'y', 48, 'grey'); A.tube([(2.9*math.sin(a), U(2.9*math.sin(a), T1+2.9*math.cos(a))+.02, T1+2.9*math.cos(a)) for a in [2*pi*k/48 for k in range(48)]], .03, 5, 'dark', closed=True)
    for s in (1, -1):
        for x in (4.0, 4.32): A.tube([(s*x, U(x, z)+.03, z) for z in [lerp(-18.4, -5.0, i/14) for i in range(15)]], .025, 4, 'dark')
        for x, z, r, h in ((3.4, 12.6, .24, .75), (3.6, 8.2, .24, .75), (3.1, -.2, .26, .8), (3.5, -5.6, .22, .6), (4.9, -7.0, .2, .6), (3.0, -15.0, .22, .7), (3.4, 4.6, .24, .75)): mushroom(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((3.4, 14.4, .75, 1.0), (3.4, 10.4, .75, 1.0), (3.2, 1.2, .72, .95), (3.6, -13.2, .75, 1.0), (4.9, -10.2, .7, .9), (3.4, 6.4, .72, .95)): hatch(A, s*x, U(x, z), z, w, l)
        hosereel(A, s*3.2, U(3.2, 11.4), 11.5, s*pi/2, .32, .5); hosereel(A, s*5.0, U(5, -11.8), -11.8, s*pi/2, .3, .46); A.locker(s*3.2, U(3.2, 9.0), 9.2, 1.1, .6, .42, s*pi/2, 'grey'); A.locker(s*5.2, U(5.2, -8.4), -8.4, 1.0, .5, .4, s*pi/2, 'grey'); valve(A, s*2.9, U(2.9, 5.4)+.5, 5.4, 0, .1, .08, .5)
        torpedo_gantry(A, s, 1.5, 4.45, U(4.4, -14.2)-.02, 6.2, -14.2, 5.9); x, z, _ = AG1[3]; A.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(A, s*(x-.95), U(x-1, z)-.01, z+.9, .7, .55, .4, s*pi/2)
        for z in (13.0, -6.2, -17.6): e = ME(z); chock(A, s*(e-.16), U(e-.1, z), z, 0, .72, .3)
        for z in (15.2, -12.6, -20.0): e = ME(z); bitt(A, s*(e-.55), U(e-.5, z), z, 0, .115, .42, .56)
    K_.lines(A, fr(ZB-3.4), fr(-34.0), 1.35, h=.95)


# ---- the tower abaft her tubes: her searchlight ------------------------------------------------------------------------------------------------
def lamp_tower(out):
    A = P('Lamp_Tower'); out.append(A); z = -16.4; o = [(1.2, -18.7), (1.45, -18.4), (1.45, -14.9), (1.15, -14.5)]; LT = 5.75; A.prism(mirror(o), lambda a, b: U(a, b)-.05, LT-.05, 'grey', top=False, bottom=False); A.tube([(x*1.004, U(x, q)+.04, q) for x, q in mirror(o)], .03, 5, 'grey', closed=True); doors(A, o[1], o[2], U(1.4, -16)+.1, (.3,), .62, 1.48); ports(A, o[1], o[2], 4.7, (.6, .82), .14); wall_gear(A, o[1], o[2], U(1.4, -16)+.1, LT-.15, [(.3, .16)], random.Random(9))
    q = [(1.6, -18.82), (2.9, -18.36), (3.4, -17.2), (3.4, -15.4), (2.8, -14.4), (1.3, -14.15), (.3, -14.1)]; deck_plate(A, mirror(q), LT, .09); [A.beam((-3.1, LT-.18, e), (3.1, LT-.18, e), .07, .17, 'grey') for e in (-17.6, -15.2)]
    for s in (1, -1): f = side(q, s); shield(A, f, LT-.07, LT+.98, every=.95); plated(A, f, LT-.03, LT+.92, 1.25); [A.tube([(s*2.9, U(2.9, e)-.02, e), (s*2.9, LT-.2, e)], .08, 9, 'grey') for e in (-17.6, -15.2)]; [A.lathe([(.18, 0), (.18, .04), (.1, .12)], s*2.9, U(2.9, e), e, 'y', 12, 'grey') for e in (-17.6, -15.2)]; A.rod((s*2.9, U(2.9, -17)+.2, -17.6), (s*2.9, LT-.4, -15.2), .03, 6, 'grey'); A.rod((s*2.9, U(2.9, -15)+.2, -15.2), (s*2.9, LT-.4, -17.6), .03, 6, 'grey'); A.rungs(s*3.02, U(3, -16)+.2, LT+.4, -16.4, 'x+' if s > 0 else 'x-', .36, .32, .1); A.locker(s*2.6, LT, -17.9, .7, .6, .36, s*.6, 'grey'); glasses(A, s*2.8, LT, -16.2, s*1.6); glasses(A, s*2.3, LT, -14.9, s*.5)
    # the room under the lamp, its round tub over it
    c = [(1.05, -17.9), (1.3, -17.6), (1.3, -15.6), (1.0, -15.2)]; A.prism(mirror(c), LT, 7.55, 'grey', bottom=False); [A.tube([(x*1.004, v, e) for x, e in mirror(c)], .025, 5, 'grey', closed=True) for v in (LT+.04, 7.4)]; doors(A, c[1], c[2], LT+.05, (.35,), .6, 1.4); ports(A, c[1], c[2], 7.0, (.8,), .13); ports(A, c[2], c[3], 7.0, (.5,), .13); wall_gear(A, c[1], c[2], LT+.05, 7.4, [(.35, .3)], random.Random(3))
    A.lathe([(1.2, 7.1), (1.36, 7.45), (1.68, 7.6), (1.68, 7.72), (0, 7.72)], 0, 0, z, 'y', 48, 'grey'); f = ring_of(0, z, 1.62, .45, 2*pi-.45, 26); shield(A, f, 7.66, 8.2, every=.8); lines_on(A, f, 8.18, h=.5, wires=2, every=.9); A.push(T(0, 0, z) @ RY(pi)); A.rungs(0, LT+.2, 8.0, 1.52, 'z+', .38, .32, .1); A.pop()
    A.lathe([(.62, 0), (.62, .06), (.5, .08), (0, .08)], 0, 7.72, z, 'y', 26, 'grey'); LAMPS.append(('sl_jpn110', 0, 7.8, z, 1))
    A.tube([(.95, LT, -18.5), (.95, 8.4, -18.5)], .04, 7, 'grey'); [A.tube([(.95+.33*math.sin(a)*c_, 8.75+.33*math.cos(a), -18.5+.33*math.sin(a)*s_) for a in [2*pi*k/24 for k in range(24)]], .03, 6, 'dark', closed=True) for c_, s_ in ((1, 0), (0, 1))]


# ---- her after house, the tower of her after triple, No.3, her mainmast ----------------------------------------------------------------------
HC = [(2.3, -33.6), (2.7, -33.1), (2.7, -27.0), (2.45, -26.6), (2.45, -20.4), (2.1, -19.6), (1.2, -19.3)]


def after_house(out):
    A = P('After_House'); out.append(A); o = mirror(HC); A.prism(o, lambda a, b: U(a, b)-.05, H3T-.05, 'grey', top=False, bottom=False); deck_plate(A, lip(o), H3T, .08, 'grey'); A.tube([(x*1.003, U(x, z)+.05, z) for x, z in o], .035, 5, 'grey', closed=True); rng = random.Random(12)
    doors(A, HC[1], HC[2], U(2.7, -30)+.1, (.2, .85), .64, 1.5); ports(A, HC[1], HC[2], 4.45, (.4, .52, .64), .14); wall_gear(A, HC[1], HC[2], U(2.7, -30)+.1, H3T-.1, [(.2, .08), (.85, .08)], rng); doors(A, HC[3], HC[4], U(2.4, -23)+.1, (.12, .9), .64, 1.5); ports(A, HC[3], HC[4], 4.45, (.3, .44, .58, .72), .14); wall_gear(A, HC[3], HC[4], U(2.4, -23)+.1, H3T-.1, [(.12, .08), (.9, .08)], rng)
    A.push(T(0, U(0, -33.6)+.1, -33.6) @ RY(pi)); A.door(-.9, 0, 0, 'z+', .64, 1.5); A.port(.4, 1.3, 0, 'z+', .14); A.port(1.2, 1.3, 0, 'z+', .14); A.pop()
    A.lathe([(2.4, H3T-.02), (2.4, Y3-.06), (2.32, Y3), (0, Y3)], 0, 0, Z3, 'y', 60, 'grey'); A.ring(2.42, .03, 0, H3T+.05, Z3, 'y', 60, 5, 'grey')
    # the tower: a drum that spreads to a round stage, its screen, the triple on it
    A.lathe([(1.32, H3T-.02), (1.32, 7.45), (1.42, 7.6), (2.35, 8.38), (2.62, 8.45), (2.62, AY-.02), (0, AY-.02)], 0, 0, AT, 'y', 56, 'grey'); A.lathe([(2.6, AY-.021), (2.6, AY), (0, AY)], 0, 0, AT, 'y', 56, 'deck'); [A.ring(r, .028, 0, v, AT, 'y', 56, 5, 'grey') for v, r in ((H3T+.05, 1.33), (6.5, 1.33), (7.45, 1.33), (8.42, 2.62))]; f = ring_of(0, AT, 2.56, 0, 2*pi, 40)[:-1]; shield(A, f, AY-.08, AY+1.0, closed=True, every=.95); plated(A, f, AY-.04, AY+.94, 1.25, True); A.lathe([(.95, 0), (.95, .05), (.88, .07)], 0, AY-.02, AT, 'y', 30, 'grey')
    for k in range(10): a = 2*pi*(k+.5)/10; A.push(T(0, 0, AT) @ RY(a)); A.side([(1.33, 7.3), (1.5, 7.62), (2.38, 8.36), (2.5, 8.42), (2.5, 8.46)][:5]+[(1.33, 6.9)], .045, 0, mat='grey') if False else A.beam((0, 7.0, 1.36), (0, 8.3, 2.36), .05, .14, 'grey'); A.pop()
    for a in (1.2, -1.2, 2.2, -2.2): A.push(T(0, 0, AT) @ RY(a)); A.port(0, 6.9, 1.32, 'z+', .14); A.pop()
    A.push(T(0, H3T+.05, AT) @ RY(pi/2)); A.door(0, 0, 1.31, 'z+', .6, 1.45); A.pop(); A.push(T(0, 0, AT) @ RY(.0)); A.rungs(0, H3T+.3, 8.3, 1.33, 'z+', .38, .32, .1); A.pop()
    for a in (.5, 2.6, -2.6, -.5): A.locker(2.05*math.sin(a), AY, AT+2.05*math.cos(a), .66, .62, .34, a+pi, 'grey')
    for s in (1, -1):
        reload_locker(A, s*4.15, U(4.1, -24.6)-.02, -24.6, 8.9, s); lines_on(A, side([(2.2, -33.5), (2.6, -33.1), (2.6, -27.0), (2.35, -26.6), (2.35, -20.4), (2.0, -19.7)], s), H3T, h=.92, every=1.3); A.rungs(s*2.46, U(2.4, -21)+.2, H3T, -21.6, 'x+' if s > 0 else 'x-', .38, .32, .1); A.rungs(s*2.71, U(2.7, -31)+.2, H3T, -31.6, 'x+' if s > 0 else 'x-', .38, .32, .1)
        mushroom(A, s*1.95, H3T, -26.0, .22, .7); mushroom(A, s*1.95, H3T, -21.4, .22, .7); blower(A, s*1.75, H3T, -25.0 if False else -22.4, s*1.57, .75, .85, .85) if False else None; cowl(A, s*1.0, H3T, -20.9, 0, .2, 1.1)
        x, z, _ = AG1[4]; A.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(A, s*(x-1.1), U(x-1, z)-.01, z-1.1, .7, .55, .4, s*pi/2); mushroom(A, s*3.4, U(3.4, -33.8), -33.6, .22, .7)


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); z = -20.1; y = H3T; H = 13.4; legs = [((0, y, z-.9), (0, H, z-.25)), ((1.1, y, z+.7), (.12, H, z+.0)), ((-1.1, y, z+.7), (-.12, H, z+.0))]; at = lambda i, v: tuple(lerp(legs[i][0][k], legs[i][1][k], (v-y)/(H-y)) for k in range(3))
    for a, b in legs: M_.tube([a, b], .085, 9, 'grey'); M_.lathe([(.2, 0), (.2, .05), (.1, .12)], a[0], a[1], a[2], 'y', 12, 'grey')
    for v0, v1 in ((6.9, 8.6), (8.6, 10.3), (10.3, 11.9)):
        for i, j in ((0, 1), (0, 2), (1, 2)): M_.rod(at(i, v0), at(j, v0), .035, 6, 'grey'); M_.rod(at(i, v0), at(j, v1), .025, 5, 'grey'); M_.rod(at(j, v0), at(i, v1), .025, 5, 'grey')
    us.pole(M_, (0, 11.2, z-.2), (0, 17.6, z-.3), table([(11, .12), (14, .09), (17.6, .045)]), 14); us.yard_on(M_, 15.6, z-.27, 2.4, .05, (.35, .6, .85)); [M_.rod((q*1.7, 15.6, z-.27), (0, 16.8, z-.3), .012, 4, 'rail') for q in (-1, 1)]; ladder13(M_, 0, 10.2, z+1.55, 4.6, 1.0, 0); [M_.beam((0, v, z-.2), (0, v, z+1.5), .06, .08, 'grey') for v in (10.5, 14.4)]
    v = y+.4
    while v < H: q = at(0, v); M_.tube([(-.14, v, q[2]-.07), (-.14, v, q[2]-.2), (.14, v, q[2]-.2), (.14, v, q[2]-.07)], .011, 4, 'rail'); v += .33
    M_.tube([(0, 12.6, z-.3), (0, 14.3, z-3.4)], .035, 7, 'grey'); M_.rod((0, 16.2, z-.3), (0, 14.3, z-3.3), .01, 4, 'rail'); M_.lathe([(.08, 0), (.08, .2), (0, .24)], 0, 14.9, z-.05, 'y', 10, 'brass'); M_.lathe([(.06, 0), (.06, .06), (0, .1)], 0, 17.6, z-.3, 'y', 8, 'grey')


# ---- her boats --------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        for z, l, cab in ((13.7, 9.0, True), (4.7, 7.0, False)):
            xb = s*(ME(z)+.3); v = MY(z)+2.15
            (us.launch(A, xb, v, z, l, 2.3, 1.25, cover=cab) if cab else A.whaleboat(xb, v+.1, z, yaw=0, cover=False, gripes=(-1.9, 1.9)))
            for e in (-l*.36, l*.36):
                a = s*(ME(z)-.5); t = MY(z); q = [(a, t, z+e), (a, t+2.3, z+e), (a+s*.05, t+3.0, z+e), (a+s*.25, t+3.5, z+e), (a+s*.6, t+3.72, z+e), (xb+s*.05, t+3.7, z+e)]; A.tube(q, .085, 9, 'grey'); A.lathe([(.22, 0), (.22, .06), (.14, .2), (.13, .8), (0, .8)], a, t, z+e, 'y', 14, 'grey'); A.lathe([(.05, 0), (.1, -.05), (.1, -.22), (0, -.26)], xb, t+3.66, z+e, 'y', 10, 'dark')
                [A.rod((xb+k, t+3.42, z+e), (xb+k, v+1.0, z+e*.96), .011, 4, 'rail') for k in (-.05, .05)]; A.box(.13, .22, .12, xb, v+1.1, z+e*.96, .02, 'dark'); A.beam((a, v+.35, z+e*.7), (xb+s*.1, v+.2, z+e*.7), .1, .12, 'wood')
            A.rod((s*(ME(z)-.4), MY(z)+3.4, z-l*.36), (s*(ME(z)-.4), MY(z)+3.4, z+l*.36), .012, 4, 'rail')


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); v0 = U(0, Z4); F.lathe([(2.36, v0-.3), (2.36, v0+.24), (2.28, v0+.3), (0, v0+.3)], 0, 0, Z4, 'y', 60, 'grey'); F.ring(2.38, .03, 0, v0+.04, Z4, 'y', 60, 5, 'grey')
    y_gun(F, 0, U(0, -50.6)-.01, -50.6); import usn
    for s in (1, -1):
        usn.dc_track(F, s*1.75, U(1.75, -62), -64.9, 6.4, 11); charge_rack(F, s*2.2, U(2.2, -50.6)-.01, -50.6, 5, pi/2)
        v = U(1.4, -48.8); F.tube([(s*1.5, v, -48.6), (s*1.5, v+1.9, -48.6), (s*1.45, v+2.25, -48.7), (s*1.1, v+2.4, -49.2), (s*.6, v+2.35, -49.9)], .045, 7, 'grey'); F.rod((s*.6, v+2.33, -49.9), (s*.6, v+1.5, -49.9), .01, 4, 'rail')
        us.paravane(F, s*3.5, U(3.5, -48.6)+.32, -48.0, pi)
        for x, z, r, h in ((2.8, -43.4, .24, .75), (1.5, -45.6, .22, .7), (4.1, -36.6, .22, .7), (2.4, -56.2, .2, .65), (1.0, -57.8, .2, .62), (3.0, -35.2, .22, .7)): mushroom(F, s*x, U(x, z), z, r, h)
        for x, z, _ in AG1[5:]: F.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(F, s*(x-1.05), U(x-1, z)-.01, z+1.0, .7, .55, .4, s*pi/2)
        for z in (-36.0, -47.6, -60.0): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(F, s*(e-.16), U(e-.1, z), z, -s*a, .72, .3)
        for z in (-37.8, -49.6, -58.0): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(F, s*(e-.6), U(e-.6, z), z, -s*a, .115, .42, .56)
        hosereel(F, s*2.4, U(2.4, -45.0), -45.0, s*pi/2, .3, .46)
    for z, w, l in ((-44.0, .75, 1.0), (-47.4, .75, 1.0), (-55.2, .72, .95), (-63.0, .5, .65)): hatch(F, 0, U(0, z), z, w, l)
    z = -57.6; v = U(0, z); F.lathe([(.44, -.03), (.44, .05), (.34, .09), (.24, .2), (.21, .46), (.25, .6), (.33, .66), (.33, .74), (0, .8)], 0, v, z, 'y', 24, 'grey')
    for q in (-1, 1): F.lathe([(0, 0), (.22, .01), (.24, .05), (.24, .95), (.18, 1.06), (.07, 1.1), (.07, 1.18), (0, 1.19)], q*.36, U(0, -65), -65.2, 'y', 18, 'grey')
    K_.lines(F, fr(-34.0), fr(-63.4), 1.35, h=.95); o = [(ME(z)-.12, z) for z in (-63.6, -64.8, -65.8)]+[(.5, -66.5)]; lines_on(F, whole(o), lambda x, z: U(x, z)-.01, h=.95, every=1.1)
    z = -66.3; v = U(0, z); F.tube([(.24, v, z), (.24, v+4.4, z-1.2)], .035, 8, 'grey'); F.lathe([(.07, 0), (.07, .05), (0, .1)], .24, v+4.4, z-1.2, 'y', 10, 'grey'); [F.rod((.24+q*.4, v, z+.6), (.24, v+1.7, z-.45), .02, 5, 'grey') for q in (-1, 1)]


def rigging(out):
    w = P('Rigging'); out.append(w); mz = -20.35
    def aerial(A, B, sag=.5, n=12, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .009, 4, 'rail')
        for t in ins:
            for d in (-.012, 0, .012): c = pt(t+d); w.lathe([(0, -.05), (.04, -.03), (.04, .03), (0, .05)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*3.6, 20.0, 12.0), (s*2.2, 15.6, mz)); aerial((s*1.7, 22.85, 11.3), (s*1.1, 15.65, mz), .7)
        for t in (.45, .6, .75, .9): x = s*3.9*t; w.rod((x, 19.9, 12.0), (s*(1.7+.3*t), GD+1.05, 13.9+3.2*t), .008, 3, 'rail')
        w.rod((s*.08, 22.0, 11.6), (s*3.4, RF+1.0, 19.0), .012, 4, 'rail'); w.rod((s*.05, 17.0, mz), (s*4.6, U(4.6, -28), -28.0 if False else -29.4), .011, 4, 'rail'); w.rod((s*.05, 17.0, mz), (s*3.3, 6.7, -15.6), .011, 4, 'rail')
        for v, z, x1, y1, z1 in ((9.55, 9.0, 5.0, MY(10.2)+.02, 10.2), (9.3, 7.3, 5.05, PL+1.0, 1.6)): w.rod((s*1.24, v, z), (s*x1, y1, z1), .011, 4, 'rail')
    a, b = (0, 24.0, 11.1), (.24, FC(66)+4.2, 66.4); w.tube([(.24*t, lerp(a[1], b[1], t)-2.4*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail'); aerial((0, 23.8, 11.1), (0, 17.4, mz), .6); a, b = (0, 17.4, mz-.02), (.24, U(0, -66)+4.2, -67.4); w.tube([(.24*t, lerp(a[1], b[1], t)-1.8*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail')
