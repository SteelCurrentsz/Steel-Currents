"""Steel Currents: Naval Battles. The destroyer Yukikaze as she came through 1945: two 12.7 cm twins,
her third gone for a pair of 25 mm triples, two shielded banks of four 61 cm tubes with their spares
beside them, five triples and fourteen singles of 25 mm, Type 22 and Type 13 sets.

Her bridge, her foremast and her fore funnel are drawn with the US Army's photographs of her at her
berth in 1947 to look at, square off her side and off her bow; her waist with Shiranui's, her
sister, in dry dock in September 1942; where things stand along her off those, scaled by her
published length and the US Navy's side view of the Asashio class, whose hull hers follows. What no
photograph shows is the game's. Metres: x to port, z ahead of her middle, y over her waterline. Her
searchlight is the game's own (shared/lampSeats.js)."""
from ijn import *
from hullform import FT
from yukikaze_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import ijn as jn
import random
from marine import windows
from usn_battleship import side
from usn_cruiser import raft_flat
from decks import *

P.port_seg = 14; P.door_seg = 3
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb
FC = lambda z: L.upper_y(z); MY = lambda z: L.main_y(z)
def U(x, z): return MD(x, z)
BR, RF = 9.35, 11.72                                                                 # her compass bridge's deck, its roof
H1T, PL, H3T = 4.98, 6.22, 5.0                                                       # the roof of the house round her fore funnel's foot; the triples' platform; the roof of her after house
Z1, Z3, T1, T2 = 41.4, -35.0, 7.5, -10.7
FA, FB = (16.9, 2.05, 1.32, 11.75, .15), (.1, 1.45, 1.05, 10.3, .13)                 # her funnels: where each stands, half its length and its breadth, its head, how much it rakes aft a metre
KINDS = jn.KINDS
SEATS = [('t127c', 'Turret_1', 0, U(0, Z1)+.26, Z1, 0), ('t127c', 'Turret_3', 0, U(0, Z3)+.3, Z3, pi), ('tt4j', 'Tubes_1', 0, U(0, T1)+.24, T1, 0), ('tt4j', 'Tubes_2', 0, U(0, T2)+.24, T2, pi)]
A3 = [(0, 7.72, 35.35, 0), (2.8, PL+.03, 3.45, 1.4), (1.62, H3T+.05, -26.2, 1.75)]
AG1 = [(3.35, 36.1, .5), (3.75, 33.1, .8), (4.1, 28.6, 1.3), (4.4, -14.6, 1.6), (4.45, -28.6, 1.8), (4.05, -39.9, 2.0), (3.05, -48.0, 2.4)]
SEATS.append(('aa25t', 'Triple25_F', 0, A3[0][1], A3[0][2], 0))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A3[1:]): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, v, z, sg*a))
    for i, (x, z, a) in enumerate(AG1): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, U(x, z)+.02, z, sg*a))

SHEET = {'main': ['t127c'], 'names': ['No.1', 'No.3'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Five 25 mm triples: on the stage before her bridge, either wing of the platform ahead of her', 'after funnel, and the pair that took No.2\'s place on her after house.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 3000, 'aa25s', (-.175, 1.396), ['And fourteen singles, seven a side along her weather decks.'])]}
FIT = dict(seed=77, dense=1.25, bridges=('Bridge', 'Compass_Bridge', 'Shelter', 'Lamp_Tower'))
VIEWS = {'bow': ((-44, 17, 98), (0, 4, 18), 32), 'quarter': ((44, 19, -96), (0, 3, -16), 32), 'port': ((150, 9, 0), (0, 7, 0), 46), 'stbd': ((-150, 9, 0), (0, 7, 0), 46), 'top': ((0, 160, 0), (0, 0, .01), 43), 'side47': ((-34, 8.0, 24), (0, 12.4, 24.5), 38), 'bow47': ((26, 7.5, 74), (0, 8.4, 26), 24),
         'dock': ((38, 22, -24), (0, 4.4, -5), 40), 'bridge': ((-15, 16, 45), (0, 9.4, 27), 40), 'bridgeaft': ((13, 15, 9), (0, 9.6, 23), 46), 'mast': ((-20, 18, 32), (0, 17, 21), 34), 'fcsl': ((14, 14, 60), (0, 6, 41), 44), 'waist': ((-24, 17, 22), (0, 4.5, 8), 44), 'funnel': ((13, 12, 27), (0, 7, 16.5), 44), 'funnel2': ((-13, 13, -10), (0, 6, 0), 46),
         'lamp': ((11, 11, -13), (0, 6, -4), 42), 'after': ((-15, 13, -40), (0, 4.6, -25), 44), 'stern': ((-12, 12, -68), (0, 3, -49), 44), 'under': ((-22, -8, -72), (0, -2, -49), 34), 'anchors': ((16, 7, 66), (0, 5, 55), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'lino' if ZB < z < 44.6 else 'grey', 12); dk(low, lambda z: 'lino' if -42.6 < z < ZB else 'grey'); LAMPS.clear()
    for f in (underwater, on_side, break_, forecastle, stage, bridge, compass_bridge, shelter, foremast, fore_house, funnels, waist, lamp_tower, after_house, mainmast, boats, quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t127c': 34, 'tt4j': 34})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K.push(Matrix.Identity(4)); K_.screws(K, [q(1.9, -26.0, -2.0, 2.3, -47.6, -2.55, ((-45.6, .75, 3.0), (-37.0, 1.6, 3.4)), 6.0)]); K.pop()
    rudder(K, [(-3.62, -50.6), (-2.7, -50.2), (-1.5, -50.0), (-.95, -50.1)], [(-3.62, -53.6), (-2.2, -54.1), (-.95, -53.9)], .42); K.lathe([(.26, -1.2), (.26, .1)], 0, 0, -51.4, 'y', 18, 'hull')
    bilge_keel(K, L, -20, 19, y=lambda z: -2.95+.3*(z/20)**2, d=.42)


# ---- on her side ----------------------------------------------------------------------------------------------
def scuttle(F, sg, z, v, r=.15):
    x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()


def strake(F, sg, z0, z1, v, r=.04, n=50, out=.0, mat='grey'): F.tube([(sg*(L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], r, 6, mat)


def soft(o, n=3):
    """An outline with its corners cut away, over and over."""
    for _ in range(n): o = [q for a, b in zip(o, o[1:]+o[:1]) for q in ((.75*a[0]+.25*b[0], .75*a[1]+.25*b[1]), (.25*a[0]+.75*b[0], .25*a[1]+.75*b[1]))]
    return o


def one_anchor(F, sg, z, v, size=.72):
    x = L.half(z, v); a = math.atan2(L.half(z-.4, v)-L.half(z+.4, v), .8); b = math.atan2(L.half(z, v+.3)-L.half(z, v-.3), .6)
    with F.at(T(sg*(x+.02), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):                            # the well her anchor lies in, shaped to it, its lip turned over her plating
        o = soft([(-1.5, .75), (-.7, 1.1), (.5, 1.0), (1.1, .55), (1.05, -.5), (.75, -1.35), (.2, -1.45), (-.1, -.8), (-.45, -.25), (-1.2, .1)]); o = [(-sg*x_, y_) for x_, y_ in o]; F.tube([(x_, y_, .02) for x_, y_ in o], .065, 8, 'grey', closed=True); F.tube([(x_*.93, y_*.93, .015) for x_, y_ in o], .05, 6, 'grey', closed=True); F.plate([(x_*.95, y_*.95) for x_, y_ in o][::-sg], .02, m=T(0, 0, .0), c=.0, mat='dark')
        with F.at(T(-sg*.28, .02, 0) @ RZ(sg*.42) @ Matrix.Scale(size, 4)):
            F.lathe([(.42, -.2), (.46, .06), (.42, .18), (.3, .14), (.26, -.2)], 0, .85, 0, 'z', 24, 'grey'); F.lathe([(.29, .1), (0, .09)], 0, .85, 0, 'z', 16, 'black'); F.beam((0, .85, .16), (0, -1.0, .3), .2, .2, 'grey'); F.side(soft([(.08, -1.36), (.5, -1.3), (.56, -.98), (.1, -.84)], 1), 1.25, 0, mat='grey')
            for q in (-1, 1): F.plate(soft([(-.24, 0), (.24, 0), (.2, .74), (0, 1.2), (-.2, .74)], 1)[::1], .11, m=T(q*.47, -1.12, .38) @ RZ(-q*.16) @ RX(.14), c=.012, mat='grey')


def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC
    F.tube([(0, h, z+.0) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in [lerp(2.6, 10.35, i/22) for i in range(23)]]], .045, 7, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), sh(z)+.015, z) for z in [lerp(ZB, 58.7, i/50) for i in range(51)]], .045, 6, 'grey'); strake(F, sg, ZB, 57.6, lambda z: sh(z)-.62, .035, 44)                   # her deck edge; the rubbing strake under it that shows so plainly from her bow
        F.tube([(sg*(ME(z)+.012), MY(z)+.012, z) for z in [lerp(-58.0, ZB-.02, i/110) for i in range(111)]], .045, 6, 'grey'); strake(F, sg, -57, ZB+14, lambda z: 1.95 if z < ZB else 1.95+.012*(z-ZB)**1.3, .05, 80)
        strake(F, sg, ZB+14, 56, lambda z: 2.32+.012*(z-ZB-14), .022, 30); strake(F, sg, -56, 52, lambda z: .82+max(0, z-24)*.022, .022, 80)
        for i in range(30):
            z = -52+3.35*i; t = MY(z) if z < ZB else sh(z); F.tube([(sg*(L.half(z, v)+.003), v, z) for v in [lerp(.12, t-.05, k/6) for k in range(7)]], .015, 5, 'grey')
        for i in range(17): z = 25.2+1.85*i; (scuttle(F, sg, z, sh(z)-1.18) if i % 6 != 4 and not 48.9 < z < 52.3 else None)
        for i in range(12): z = 26.0+2.15*i; (scuttle(F, sg, z, sh(z)-3.05) if i % 5 != 3 and z < 48 else None)
        for i in range(11): z = -52.6+2.0*i; (scuttle(F, sg, z, MY(z)-1.0) if i % 5 != 3 else None)
        for z in (30.6, 39, 47, 15, 4, -6, -18, -29, -38, -47):                          # waste pipes
            t = sh(z) if z > ZB else MY(z); F.tube([(sg*(L.half(z, t-.5)-.04), t-.5, z)]+[(sg*(L.half(z, v)+.045), v, z) for v in [lerp(t-.58, .9, k/6) for k in range(7)]], .038, 6, 'grey')
        for z in (33.4, 11.4, -8.4, -32.0):
            v = .8; h1 = (sh(z) if z > ZB else MY(z))-.25
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.18), (sg*(x+.1), v, z-.18), (sg*(x+.1), v, z+.18), (sg*(x-.02), v, z+.18)], .013, 4, 'rail'); v += .34
        one_anchor(F, sg, 50.6, 4.35)
        o = lambda a: (sg*(L.half(-47.4+2.7*math.cos(a), .55)+1.05*math.sin(a)**.8), .55, -47.4+2.7*math.cos(a)); F.tube([o(lerp(.02, pi-.02, i/16)) for i in range(17)], .06, 7, 'grey')                          # the guards over her screws
        for a in (.5, 1.05, 1.57, 2.1, 2.65): x, v, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.04), v, lerp(z, -47.4, .2)), .035, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+.9)-.04), v+.9, lerp(z, -47.4, .2)), .03, 6, 'grey')
        # her degaussing cable in its clips
        for e in (0, .07, .14): strake(F, sg, -55, ZB-.5, lambda z, e=e: MY(z)-.42-e, .022, 90, .02); strake(F, sg, ZB+3.2, 48.6, lambda z, e=e: 1.98+.012*(z-ZB)**1.3+.16+e, .022, 40, .02); F.tube([(sg*(L.half(z, v)+.03), v, z) for z, v in [(lerp(ZB-.5, ZB+3.2, i/6), lerp(MY(ZB-.5)-.42-e, 1.98+.012*3.2**1.3+.16+e, i/6)) for i in range(7)]], .022, 5, 'grey')
        for i in range(34): z = -54+2.3*i; F.push(T(sg*(L.half(z, MY(z)-.5)+.03), MY(z)-.49, z)); F.box(.04, .26, .05, 0, 0, 0, .008, 'grey'); F.pop()


def break_(out):
    """Where her forecastle ends: the bulkhead, its doors, her side running down to her main deck in a slope, the ladders."""
    A = P('Break'); out.append(A); z = ZB; w0, w1 = L.half(z, MY(z)), L.half(z, FC(z)); top = [(w1*(1-k/6), U(w1*(1-k/6), z+.01)+.0, z) for k in range(13)]
    A.add([(-w0, MY(z)-.03, z), (w0, MY(z)-.03, z)]+top, [tuple(range(15))[::-1]], 'grey'); A.tube([(x, y+.01, z_-.02) for x, y, z_ in top], .04, 5, 'grey')
    for s in (1, -1):
        n = 8; zz = [z-3.3*i/n for i in range(n+1)]; hi = lambda q: lerp(FC(z), MY(q)+.02, ((z-q)/3.3)**.8); V = [(s*L.half(q, MY(q)), MY(q)-.02, q) for q in zz]+[(s*lerp(w1, L.half(q, MY(q)), (z-q)/3.3), hi(q), q) for q in zz]; I = [(x-s*.05, y, q) for x, y, q in V]; F = [(i, i+1, n+2+i, n+1+i) for i in range(n)]
        A.add(V, [f[::-1] if s > 0 else f for f in F], 'grey'); A.add(I, [f if s > 0 else f[::-1] for f in F], 'grey'); A.tube(V[n+1:], .045, 6, 'grey'); [A.beam((s*(L.half(q, MY(q))-.06), MY(q), q), (s*(L.half(q, MY(q))-.06), hi(q)-.05, q), .05, .12, 'grey') for q in (z-.8, z-1.7)]
        A.push(T(s*3.35, U(3.3, z-.3)+.06, z) @ RY(pi)); A.door(0, 0, 0, 'z+', .7, 1.62); A.pop(); A.push(T(s*4.35, 4.3, z) @ RY(pi)); A.port(0, 0, 0, 'z+', .14); A.pop()
        ladderway(A, s*2.6, z-1.5, U(2.6, z-1.5)+.02, z-.05, FC(z)+.02, .6) if False else A.rungs(s*2.55, U(2.5, z-.2)+.25, FC(z), z-.03, 'z-', .4, .33, .11)
        phone(A, s*4.0, 4.0, z-.04, pi) if False else None; hosecoil(A, s*2.95+s*.95, 4.35, z-.03, pi)


# ---- her forecastle ------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for sg in (1, -1):
        zh, xh, zc, xc = 51.6, sg*1.25, 47.0, sg*.95; n = 14; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+.6, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.09, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.34, zc+.36)], .05)
        F.lathe([(.36, 0), (.36, .1), (.26, .18), (.17, .18), (.17, .02), (0, .02)], xh, U(xh, zh), zh+.05, 'y', 20, 'grey'); x, z = f(.45); F.box(.32, .2, .62, x, U(x, z)+.12, z, .03, 'grey'); F.beam((x, U(x, z)+.2, z), (x, U(x, z)+.44, z-.26), .05, .05, 'dark')
        x, z = xc, zc; v = U(x, z); F.lathe([(.58, -.03), (.58, .06), (.46, .1), (.36, .2), (.28, .3), (.27, .6), (.31, .76), (.42, .84), (.42, .93), (.32, 1.0), (0, 1.02)], x, v, z, 'y', 28, 'grey'); [F.beam((x+.285*math.cos(a), v+.28, z+.285*math.sin(a)), (x+.33*math.cos(a), v+.74, z+.33*math.sin(a)), .05, .05, 'grey') for a in [2*pi*i/8 for i in range(8)]]
        F.lathe([(.08, 0), (.06, .55), (0, .56)], x+sg*.8, U(x, z-1), z-.9, 'y', 10, 'grey'); F.handwheel(.18, x+sg*.8, U(x, z-1)+.6, z-.9, ax='y', mat='dark', knob=False)
        for z, w, r, hh in ((49.2, 1.9, .24, .72), (44.6, 2.5, .26, .78), (36.2, 2.0, .28, .85), (33.0, 1.9, .24, .75), (39.2, 3.4, .22, .7), (31.2, 3.9, .24, .75), (26.4, 4.2, .24, .75), (53.6, .8, .2, .62)): mushroom(F, sg*w, U(w, z), z, r, hh)
        cowl(F, sg*1.35, U(1.3, 34.2), 38.0-.4, 0, .2, 1.05); hatch(F, sg*2.6, U(2.6, 45.4), 46.4, .75, 1.0) if sg > 0 else None; hatch(F, sg*3.5, U(3.5, 35.0), 35.0, .72, 1.0)
        hosereel(F, sg*2.5, U(2.5, 34.6), 34.4, sg*pi/2, .34, .5); hosereel(F, sg*2.2, U(2.2, 43.9)+.0, 45.6-1.0, sg*.3, .3, .46) if sg < 0 else None; F.box(.9, .62, .5, sg*3.9, U(3.9, 30.4)+.34, 26.0+4.9, .04, 'grey', RY(pi/2)) if False else None
        for x, z, _ in AG1[:3]: F.lathe([(.6, 0), (.6, .045), (.54, .06)], sg*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(F, sg*(x-1.05), U(x-1, z)-.01, z-.9, .7, .55, .4, sg*pi/2)
        # her side fenced where her bridge stands: the splinter plates and mats hung on her lifelines
        q = [(ME(z)-.14, z) for z in (24.2, 25.6, 27.0)]; shield(F, side(q, sg), lambda x, z: U(x, z), lambda x, z: U(x, z)+1.02, every=.9) if False else F.wall(side(q, sg), lambda a, b: U(a, b)-.03, lambda a, b: U(a, b)+1.02, .03); F.tube([(a, U(a, b)+1.02, b) for a, b in side(q, sg)], .03, 6, 'grey')
        us.paravane(F, sg*2.75, U(2.7, 28)+.34, 24.9+.1, 0) if False else None
    for z, w, l in ((43.9+1.4, .0, .0),): pass
    hatch(F, 0, U(0, 49.6), 49.4, .72, .95); hatch(F, 0, U(0, 55.0), 54.6, .55, .7)
    K_.lines(F, fr(58.2), fr(27.2), 1.35, h=.95); K_.lines(F, fr(24.0), fr(ZB+.1), 1.2, h=.95)
    for sg in (1, -1):
        for z in (55.4, 45.2, 30.0): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(F, sg*(e-.16), U(e-.1, z), z, -sg*a, .72, .3)
        for z in (54.2, 43.2, 32.2): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(F, sg*(e-.62), U(e-.6, z), z, -sg*a, .115, .42, .56)
    z = 58.75; v = FC(z)+.02                                                             # the bull ring cast into the head of her stem, her jackstaff over it
    q = lambda w, zz, yy, h: [(w*math.cos(t)*(1 if math.sin(t) > 0 else .9), yy+h*math.sin(t), zz) for t in [2*pi*k/16 for k in range(16)]]; rings_(F, [q(.16, z+.62, v-.02, .1), q(.3, z+.5, v-.05, .17), q(.42, z+.1, v-.06, .2), q(.5, z-.5, v-.08, .18), q(.5, z-1.3, v-.12, .13)]); F.add(q(.16, z+.62, v-.02, .1), [tuple(range(16))[::-1]], 'grey')
    F.tube([(-.4*math.cos(a), v+.06+.5*math.sin(a)**.8, z+.22) for a in [pi*k/16 for k in range(17)]], .12, 10, 'grey'); [F.tube([(e*.4, v+.3, z+.2), (e*.42, v+.22, z-.2), (e*.44, v+.02, z-.8)], .1, 9, 'grey') for e in (-1, 1)]; [F.lathe([(.16, 0), (.11, .06), (.09, .24), (.14, .28), (.14, .32), (0, .33)], q*.34, U(.3, 57.4), 57.5, 'y', 14, 'grey') for q in (-1, 1)]
    F.tube([(.24, v+.02, z-.42), (.24, v+2.6, z-.3), (.24, v+4.1, z-.1)], .035, 8, 'grey'); F.lathe([(.07, 0), (.07, .05), (0, .1)], .24, v+4.1, z-.1, 'y', 10, 'grey'); [F.rod((.24+q*.4, U(.3, 56.6), 56.5), (.24, v+2.5, z-.3), .024, 6, 'grey') for q in (-1, 1)]
    v0 = U(0, Z1); F.lathe([(1.86, v0-.3), (1.86, v0+.2), (1.8, v0+.26), (0, v0+.26)], 0, 0, Z1, 'y', 60, 'grey'); F.ring(1.88, .03, 0, v0+.04, Z1, 'y', 60, 5, 'grey')
    q = [(3.2, 45.4), (1.7, 46.2), (.02, 46.7)]; F.wall(whole(q), lambda a, b: U(a, b)-.04, lambda a, b: U(a, b)+.42, .035) if False else None


def stage(out):
    """The stage for the triple before her bridge: a round-fronted deckhouse under it, a splinter shield round it, its ready boxes."""
    A = P('Gun_Stage'); out.append(A); z, y = A3[0][2], A3[0][1]-.03; o = [(1.05, 32.4), (1.1, 34.6), (.95, 35.7), (.5, 36.4)]; A.prism(mirror(o), lambda a, b: U(a, b)-.05, y-.08, 'grey', top=False, bottom=False); A.tube([(a*1.004, U(a, b)+.04, b) for a, b in mirror(o)], .035, 5, 'grey', closed=True); doors(A, o[0], o[1], U(1, 33.4)+.1, (.5,), .6, 1.45); ports(A, o[1], o[2], 6.9, (.5,), .13)
    q = [(1.0, 32.5), (1.75, 33.1), (2.0, 34.4), (1.9, 35.8), (1.3, 36.9), (.45, 37.35)]; deck_plate(A, mirror(q), y, .08); f = whole(q); shield(A, f, y-.06, y+.98, every=.9); plated(A, f, y-.02, y+.92, 1.1)
    for a, b, w in ((1.72, 33.6, 1.5), (1.62, 36.0, 1.1)): [A.locker(s*a, y, b, .62, .6, .34, s*w, 'grey') for s in (1, -1)]
    for s in (1, -1): [bracket(A, (s*1.05, b), (s*1.85, b), y-.08, .8, .04) for b in (33.4, 34.4, 35.4)]; A.rungs(s*1.12, U(1.1, 34)+.25, y+.6, 33.0, 'x+' if s > 0 else 'x-', .36, .32, .1)
    A.lathe([(.95, 0), (.95, .05), (.88, .07)], 0, y-.02, z, 'y', 30, 'grey')


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------
LB = [(1.7, 22.9), (2.5, 23.2), (2.72, 24.2), (2.75, 26.4), (2.75, 28.4), (2.62, 29.6), (2.24, 30.6), (1.66, 31.4), (.95, 31.95), (.3, 32.15)]                      # the round-fronted tower
CB = [(2.95, 24.9), (3.04, 26.4), (3.04, 28.4), (2.9, 29.8), (2.5, 30.95), (1.86, 31.85), (1.06, 32.45), (.34, 32.68)]                                                # her compass bridge, swelling out over it
WB = [(2.6, 24.75), (3.95, 24.75), (3.95, 27.35), (3.02, 27.35)]                                                                                             # the box at either side of it
r3 = lambda o, y, k=1.0: [(x*k, y, 27+(z-27)*k) for x, z in mirror(o)]


def bridge(out):
    B = P('Bridge'); out.append(B); o = mirror(LB); B.prism(o, lambda a, b: U(a, b)-.05, 9.29, 'grey', top=False, bottom=False); rng = random.Random(5); y0 = U(2.7, 27)
    for v in (y0+.04, 6.62, 7.02): B.tube([(a*1.003, v if v > y0+.1 else U(a, b)+.04, 27+(b-27)*1.003) for a, b in o], .03, 5, 'grey', closed=True)
    B.tube([(a*1.004, 8.62, 27+(b-27)*1.004) for a, b in o], .022, 5, 'grey', closed=True); n = len(LB)
    for i in range(1, n-1):                                                              # two rows of scuttles, the upper close under the swell with a brow over each
        a, b = LB[i], LB[i+1]; l = math.dist(a, b); k = max(1, round(l/1.05))
        ports(B, a, b, 8.22, [(j+.5)/k for j in range(k)], .15) if i != 2 else ports(B, a, b, 8.22, (.2, .72), .15)
        if i in (2, 3, 5, 7): ports(B, a, b, 6.18, (.3,) if i < 4 else (.5,), .15)
        x, z, w = wallspot(a, b, .0); [B.beam((s*x*1.003, y0+.05, 27+(z-27)*1.003), (s*x*1.003, 8.9, 27+(z-27)*1.003), .02, .07, 'grey') for s in (1, -1)] if i % 2 else None
    doors(B, LB[2], LB[3], y0+.1, (.72,), .66, 1.55); doors(B, LB[0], LB[1], y0+.1, (.5,), .6, 1.5)
    for i, busy in ((2, [(.72, .2)]), (3, [(.3, .1)]), (4, [])): wall_gear(B, LB[i], LB[i+1], y0+.1, 8.0, busy, rng)
    for s in (1, -1):
        # the great ventilators that stand against her side, their heads turned to it; the pipes that climb to her bridge between them
        for z, h, r in ((25.35, 7.55, .36), (28.0 if False else 24.0, 6.95, .3)):
            x = 2.76+r+.04; yb = U(x, z); B.tube([(s*x, yb-.02, z), (s*x, h-.55, z), (s*(x-.03), h-.2, z), (s*(x-.22), h, z), (s*2.55, h+.04, z)], r, 14, 'grey'); B.ring(r+.02, .025, s*x, yb+.06, z, 'y', 18, 5, 'grey'); B.ring(r+.015, .02, s*x, lerp(yb, h, .5), z, 'y', 18, 5, 'grey')
        B.box(.62, .8, .5, s*3.05, 7.95, 25.4, .05, 'grey'); [B.cube(.5, .035, .08, s*3.05, 7.66+.12*k, 25.68, 'dark') for k in range(6)]; [B.cube(.02, .66, .4, s*3.365, 7.95, 25.4, 'dark')]
        for k, z in enumerate((26.05, 26.2, 26.35)): B.tube([(s*2.8, y0+.1, z), (s*2.8, 7.6-.12*k, z), (s*2.84, 7.9-.12*k, z-.1), (s*2.84, 8.1-.12*k, z-.6), (s*2.84, 8.12-.12*k, 23.6)], .035, 6, 'grey')
        B.tube([(s*2.8, y0+.05, 28.15), (s*2.8, 8.7, 28.15)], .05, 7, 'grey'); [B.box(.07, .05, .16, s*2.78, v, 28.15, .008, 'grey') for v in (5.9, 6.9, 7.9)]
        B.locker(s*3.05, U(3, 27)-.01, 27.2, .9, .5, .4, s*pi/2, 'grey'); extinguisher(B, s*2.79, y0+.9, 28.9 if False else 27.75, s*pi/2) ; hosecoil(B, s*2.78, y0+1.35, 26.72, s*pi/2)
        for v in (6.0, 7.3): B.tube([(s*2.79, v, 26.9), (s*2.9, v, 26.9), (s*2.9, v, 27.6), (s*2.79, v, 27.6)], .013, 4, 'rail')


def compass_bridge(out):
    B = P('Compass_Bridge'); out.append(B); C0 = [(2.7, 24.9), (2.755, 26.4), (2.755, 28.42), (2.625, 29.62), (2.245, 30.62), (1.665, 31.42), (.955, 31.97), (.3, 32.17)]; sill = 10.52
    B.loft([r3(C0, 8.6), r3(CB, 9.28), r3(CB, sill)], 'grey', caps=False); B.prism([(x*.99, 27+(z-27)*.99) for x, z in mirror(CB)], BR-.06, BR, 'deck'); IN = [(x-.1, z-.1) for x, z in CB]; B.prism(mirror(IN), sill-.1, RF-.2, 'grey', top=False, bottom=False); w = whole(CB)
    windows(B, whole(IN), sill+.45, .56, .5, .74, .0); [B.tube([(x*1.004, v, 27+(z-27)*1.004) for x, z in w], r, 5, 'grey') for v, r in ((sill, .04), (9.28, .03), (9.9, .018), (8.62, .025))]
    rivets = lambda v: [B.lathe([(.014, 0), (.01, .012), (0, .014)], x_*1.004, v, 27+(z_-27)*1.004, 'z', 4, 'grey') for x_, z_ in []]; rivets(0)
    # the roof: a shallow dome of plate turned down at its edge, over the boxes at her sides too
    R_ = [(2.3, 24.55), (4.05, 24.6), (4.06, 27.45), (3.14, 27.6), (3.14, 28.45), (3.0, 29.88), (2.58, 31.05), (1.92, 31.97), (1.1, 32.57), (.35, 32.8)]; k_ = lambda k, y: [(x*k, y, 27.4+(z-27.4)*k) for x, z in mirror(R_)]; rings_(B, [k_(*q)[::-1] for q in ((.985, RF-.24), (1, RF-.2), (1, RF-.1), (.985, RF-.04), (.93, RF))]); B.prism([(x*.985, 27.4+(z-27.4)*.985) for x, z in mirror(R_)], RF-.26, RF-.24, 'grey', top=False); B.tube([(x, y, z) for x, y, z in k_(1.002, RF-.15)], .03, 5, 'grey', closed=True)
    for s in (1, -1):
        q = side(WB, s); B.prism(side(WB+[(2.6, 27.35)] if False else [(2.6, 24.75), (3.95, 24.75), (3.95, 27.35), (2.6, 27.35)], s), 8.72, sill, 'grey', bottom=True); W2 = [(2.62, 24.85), (3.86, 24.85), (3.86, 27.26), (2.62, 27.26)]; B.prism(side(W2, s), sill, RF-.24, 'grey', top=False, bottom=False)
        windows(B, side([(3.86, 24.85), (3.86, 27.26)], s), sill+.45, .56, .5, .74, .0); windows(B, side([(3.86, 27.26), (3.05, 27.26)], s), sill+.45, .5, .44, .74, .0); windows(B, side([(2.75, 24.85), (3.86, 24.85)], s), sill+.45, .5, .44, .74, .0)
        for v, r in ((sill, .035), (8.74, .03)): B.tube([(s*x, v, z) for x, z in ((2.7, 24.73), (3.97, 24.73), (3.97, 27.37), (3.04, 27.37))], r, 5, 'grey')
        for x, z in ((3.97, 25.6), (3.97, 26.5)): B.beam((s*x, 8.78, z), (s*x, sill, z), .02, .08, 'grey')
        [bracket(B, (s*2.74, z), (s*3.9, z), 8.72, .85, .05) for z in (25.0, 27.1)]; B.push(T(s*3.98, 9.45, 26.05) @ RY(s*pi/2)); B.box(.9, .5, .05, 0, 0, .02, .02, 'grey'); [B.lathe([(.02, .04), (.014, .055), (0, .06)], u, v, 0, 'z', 6, 'grey') for u in (-.38, 0, .38) for v in (-.2, .2)]; B.pop()
        # her side lamp in its box under the wing, the screen ahead of it
        B.beam((s*3.35, 8.72, 27.5), (s*3.35, 8.72, 29.6), .5, .05, 'grey'); B.lathe([(.16, 0), (.19, .05), (.19, .34), (.12, .42), (0, .44)], s*3.35, 8.75, 28.0, 'y', 16, 'grey'); B.lathe([(.196, .08), (.196, .3)], s*3.35, 8.75, 28.0, 'y', 16, 'glass'); B.cube(.03, .42, 1.3, s*3.12, 8.96, 28.4, 'black')
        for z in (29.1, 30.2): x = 3.0 if z < 29.5 else 2.8; B.tube([(s*x, 9.7, z), (s*(x+.28), 9.72, z+.08)], .02, 5, 'grey'); B.tube([(s*(x+.28), 9.72, z+.08), (s*(x+.3), 9.0, z+.1), (s*(x-.1), 8.4, z)], .01, 4, 'rail')
    # on its roof: her director forward of the middle, two aerial spars at the front corner, glasses, a voice pipe, a rail aft
    B.lathe([(1.36, 0), (1.36, .12), (1.24, .2), (0, .2)], 0, RF-.04, 27.7, 'y', 44, 'grey'); director94(B, 0, RF+.14, 27.7)
    for x, z in ((-2.0, 30.4), (-1.35, 31.2)): B.tube([(x, RF-.05, z), (x-.12, RF+1.35, z+.35)], .035, 7, 'grey'); B.lathe([(.05, 0), (.07, .05), (.05, .1), (.07, .15), (0, .2)], x-.12, RF+1.33, z+.35, 'y', 8, 'dark')
    B.tube([(1.9, RF-.04, 30.0), (1.9, RF+.6, 30.0), (1.9, RF+.6, 30.7), (1.9, RF-.04, 30.7)], .016, 5, 'rail'); lines_on(B, [(2.2, 24.7), (2.5, 24.75), (3.9, 24.75), (3.92, 26.6)], RF-.03, h=.85, wires=2, every=1.0) if False else None; [B.locker(s*2.9, RF-.03, 26.0, .6, .42, .4, 0, 'grey') for s in (1, -1)]
    B.lathe([(.13, 0), (.13, .22), (.2, .26), (.2, .36), (0, .42)], 1.5, RF-.02, 25.4, 'y', 14, 'grey')


PB = [(1.75, 18.6), (1.95, 19.0), (1.95, 21.7), (2.95, 22.1), (3.35, 22.9), (3.3, 24.0), (2.95, 24.75)]                                                       # the open deck abaft her compass bridge


def shelter(out):
    """What trails aft of her bridge: the open deck with its lookouts, the wireless room under it carried on struts over the break, the ladders."""
    A = P('Shelter'); out.append(A); o = [(1.7, 18.8), (1.7, 22.95)]; A.prism(mirror(o), 7.0, BR-.1, 'grey', top=False, bottom=True); [A.tube([(x*1.004, v, z) for x, z in mirror(o)], .028, 5, 'grey', closed=True) for v in (7.02, 9.0)]; deck_plate(A, mirror(PB+[(2.6, 25.0)]), BR, .1)
    rng = random.Random(8); doors(A, o[0], o[1], 7.12, (.3,), .66, 1.6); ports(A, o[0], o[1], 8.5, (.62, .84), .15); wall_gear(A, o[0], o[1], 7.1, 9.2, [(.3, .16)], rng)
    A.push(T(0, 7.12, 18.8) @ RY(pi)); A.door(-.9, 0, 0, 'z+', .62, 1.5); A.port(.5, 1.4, 0, 'z+', .15); A.port(1.1, 1.4, 0, 'z+', .15); A.box(.5, .4, .3, .6, .5, .16, .03, 'grey'); A.pop()
    f = [(.6, 18.52)]+PB; F_ = whole(PB[:-1])
    for s in (1, -1): q = side([(.02, 18.55)]+PB, s); shield(A, q, BR-.08, BR+1.05, every=1.0); plated(A, q, BR-.04, BR+1.0, 1.2)
    for s in (1, -1):
        # canvas laced over its after half, as she wore it at her berth
        q = [(1.99, 18.62), (1.99, 21.6)]; V = []; n = 40
        for i in range(n+1):
            z = lerp(q[0][1], q[1][1], i/n); d = .028*math.sin(i*1.05)+.02*math.sin(i*2.3+1); w = .05*abs(math.sin(i*pi/8)); f_ = .035*math.sin(i*.6)
            for v, e in ((BR-.02+w, .05), (BR+.14+w, .1+d*.6), (BR+.36, .13+d), (BR+.62+f_, .145-d), (BR+.86+f_, .12+d*.8), (BR+1.03+f_*.6, .08), (BR+1.13+f_, .0), (BR+1.12+f_, -.08), (BR+.98, -.13)): V.append((s*(1.99+e), v, z))
        FF = [(i*9+j, i*9+j+1, (i+1)*9+j+1, (i+1)*9+j) for i in range(n) for j in range(8)]; [A.tube([(s*2.06, BR-.02, z), (s*2.03, BR-.16, z+.06), (s*1.9, BR-.2, z+.1)], .009, 4, 'rail') for z in [18.8+.37*k for k in range(8)]]; A.add(V, [g if s < 0 else g[::-1] for g in FF], 'canvas')
        # struts under the wireless room, the walk either side of it, the ladder to the deck
        for z in (19.1, 21.0): A.tube([(s*1.55, 7.0, z), (s*1.55, U(1.5, z)-.02, z)], .075, 8, 'grey'); A.lathe([(.16, 0), (.16, .03), (.09, .09)], s*1.55, U(1.5, z), z, 'y', 10, 'grey')
        A.rod((s*1.55, 6.9, 19.1), (s*1.55, U(1.5, 21)+.1, 21.0), .035, 6, 'grey'); A.rod((s*1.55, 6.9, 21.0), (s*1.55, U(1.5, 19)+.1, 19.1), .035, 6, 'grey')
        w = [(1.7, 18.9), (2.55, 18.9), (2.55, 22.7), (1.7, 22.7)]; A.prism(side(w, s), 6.92, 7.0, 'grey'); lines_on(A, side([(1.75, 18.95), (2.5, 18.95), (2.5, 20.6)], s), 7.0, h=.95, every=1.0); [bracket(A, (s*1.6, z), (s*2.5, z), 6.92, .7, .04) for z in (19.2, 20.6, 22.0)]
        ladderway(A, s*2.12, 24.4 if False else 23.0, FC(ZB)+.02, 21.9, 7.0, .56)
        glasses(A, s*3.0, BR, 23.2, s*1.5); glasses(A, s*2.6, BR, 22.2, s*2.4); lamp60(A, s*2.55, BR+.0, 24.2, s*1.9); A.beam((s*2.4, BR-.12, 22.3), (s*1.75, 8.1, 22.3), .06, .1, 'grey'); A.beam((s*3.1, BR-.12, 23.0), (s*2.45, 8.0, 23.4), .06, .1, 'grey')
        with A.at(T(s*3.46, BR+.52, 22.95) @ RY(s*(pi/2-.05))):                             # a lifebuoy hung on the screen
            A.ring(.31, .075, 0, 0, .06, 'z', 26, 8, 'white'); [A.ring(.31, .079, 0, 0, .06, 'z', 26, 8, 'grey', a0=a-.16, a1=a+.16) if False else A.box(.17, .06, .17, .31*math.cos(a), .31*math.sin(a), .06, .02, 'dark', RZ(a+pi/2)) for a in (.8, 2.37, 3.94, 5.5)]
        A.box(.6, .5, .3, s*3.05, BR+.7, 24.3, .03, 'grey') if False else None
    sight95(A, 0, BR, 23.6, pi) if False else None; voicepipes(A, 0, BR, 24.6, 0, 3, 1.0); stand_box(A, -1.0, BR, 24.5, 0, 2); A.box(1.5, .75, .5, .9, BR+.38, 19.4, .04, 'grey'); A.push(T(0, BR+.05, 24.92) @ RY(pi)); A.door(-1.5, 0, .02, 'z+', .62, 1.55) ; A.door(1.5, 0, .02, 'z+', .62, 1.55); A.pop()
    A.prism([(2.72, 24.86), (2.72, 24.95), (-2.72, 24.95), (-2.72, 24.86)], BR, RF-.24, 'grey', top=False, bottom=False)                                     # the after wall of her compass bridge


MZ = 20.3


def foremast(out):
    """Her foremast: a tripod braced like a crane's leg, the stage at its head for the surface search set's horns, the pole over it with the lookout's nest, its yards and lamps."""
    M_ = P('Foremast'); out.append(M_); H = 16.1; legs = [((1.12, BR-.02, 21.5), (.5, H, 20.95)), ((-1.12, BR-.02, 21.5), (-.5, H, 20.95)), ((.62, BR-.02, 18.75), (.3, H, 19.75)), ((-.62, BR-.02, 18.75), (-.3, H, 19.75))]
    at = lambda i, y: tuple(lerp(legs[i][0][k], legs[i][1][k], (y-legs[i][0][1])/(H-legs[i][0][1])) for k in range(3))
    for a, b in legs: M_.tube([a, b], .11, 10, 'grey'); M_.lathe([(.24, 0), (.24, .05), (.13, .14)], a[0], a[1]+.02, a[2], 'y', 12, 'grey')
    lv = (BR+.1, 11.6, 13.7, H-.15)
    for v in lv[1:3]: [M_.beam(at(i, v), at(j, v), .07, .14, 'grey') for i, j in ((0, 1), (2, 3), (0, 2), (1, 3))]
    for v0, v1 in zip(lv, lv[1:]):
        for i, j in ((0, 1), (0, 2), (1, 3), (2, 3)): M_.rod(at(i, v0), at(j, v1), .035, 6, 'grey'); M_.rod(at(j, v0), at(i, v1), .035, 6, 'grey')
        for i in range(4): x, y, z = at(i, v1); M_.box(.3, .3, .05, x, y, z, .02, 'grey', RY(pi/2)) if False else M_.lathe([(.13, -.12), (.15, -.1), (.15, .1), (.13, .12)], x, y, z, 'y', 10, 'grey')
    o = [(.55, 18.9), (1.0, 19.4), (1.15, 20.6), (1.0, 21.8), (.45, 22.4)]; deck_plate(M_, mirror(o), H+.06, .08, 'grey'); [M_.beam((q*.5, H-.08, 18.9), (q*.5, H-.08, 22.3), .05, .22, 'grey') for q in (-1, 1)]; [M_.beam((-1.05, H-.08, z), (1.05, H-.08, z), .05, .22, 'grey') for z in (19.6, 20.9, 21.9)]
    for q in (-1, 1): [M_.lathe([(.075, 0), (.075, .012), (0, .012)], q*.53, H-.08, 19.3+.45*k, 'x' if q > 0 else '-x', 12, 'black') for k in range(6)]
    lines_on(M_, [(.55, 18.95), (.98, 19.45), (1.1, 20.6)], H+.06, h=.85, wires=2, every=.9); lines_on(M_, [(-1.1, 20.6), (-.98, 19.45), (-.55, 18.95)], H+.06, h=.85, wires=2, every=.9)
    # the set's two horns, one a step over the other, on their turning head
    z = 21.65; M_.lathe([(.42, 0), (.42, .06), (.34, .1), (.34, .4), (.42, .44), (.42, .5), (0, .5)], 0, H+.06, z, 'y', 24, 'grey'); [M_.cube(.07, .28, .03, .345*math.sin(a), H+.32, z+.345*math.cos(a), 'dark') for a in [2*pi*k/10 for k in range(10)]]; M_.box(.46, 1.5, .4, 0, H+1.3, z-.26, .04, 'grey')
    for x, v, l in ((.2, .9, 1.5), (-.16, 1.62, 1.3)):
        M_.lathe([(.08, -.1), (.08, .12), (.12, .2), (.24, l*.75), (.33, l), (.34, l+.01), (.31, l), (.1, .24), (0, .22)], x, H+v, z+.05, 'z', 24, 'grey'); M_.lathe([(.29, l-.06), (0, l*.4)], x, H+v, z+.05, 'z', 18, 'black'); M_.tube([(x, H+v, z-.05), (x*.6, H+v-.2, z-.2)], .06, 7, 'grey')
    # the pole
    top = 23.6; pz = lambda v: 20.5-(v-H)*.035; [M_.beam(at(i, 13.7), at(3-i, 13.7), .07, .14, 'grey') for i in (0, 1)]; M_.lathe([(.26, -.1), (.26, .1), (.2, .16)], 0, 13.7, pz(13.7), 'y', 16, 'grey'); us.pole(M_, (0, 13.66, pz(13.66)), (0, top, pz(top)), table([(13, .17), (19, .13), (top, .06)]), 16); [M_.rod(at(i, H-.3), (0, H+2.2, pz(18)), .035, 6, 'grey') for i in (2, 3)]
    v = H+.4
    while v < top-.8: z = pz(v); M_.tube([(-.13, v, z-.12), (-.13, v, z-.27), (.13, v, z-.27), (.13, v, z-.12)], .011, 4, 'rail'); v += .33
    z = pz(20); M_.lathe([(.2, 19.05), (.42, 19.25), (.47, 19.3), (.47, 20.95), (.42, 21.05), (.3, 21.1), (0, 21.12)], 0, 0, z+.62, 'y', 30, 'grey'); [M_.ring(.48, .02, 0, y, z+.62, 'y', 30, 5, 'grey') for y in (19.35, 20.0, 20.9)]; M_.push(T(0, 20.45, z+.62)); M_.lathe([(.17, .46), (.17, .5), (0, .5)], ax='z', seg=16, mat='black'); M_.ring(.18, .025, 0, 0, .485, 'z', 18, 5, 'grey'); M_.pop()
    [M_.beam((q*.12, 19.4+1.3*k, z), (q*.2, 19.4+1.3*k, z+.3), .05, .08, 'grey') for q in (-1, 1) for k in (0, 1)]
    for y, n, rr in ((18.05, 5, .16), (18.72, 2, .13)): M_.lathe([p_ for k in range(n) for p_ in ((rr, .02+.12*k), (rr*.8, .06+.12*k), (rr*.8, .1+.12*k))]+[(0, .12*n)], 0, y, pz(y)+.45, 'y', 16, 'brass'); M_.beam((0, y-.02, pz(y)), (0, y-.02, pz(y)+.6), .26, .04, 'grey')
    for y, hy, sl in ((19.0, 3.9, 0), (22.55, 1.75, 0)): us.yard_on(M_, y, pz(y)+.0, hy, .055, (.35, .6, .85)); [M_.rod((q*hy*.62, y, pz(y)), (0, y+1.35, pz(y)), .012, 4, 'rail') for q in (-1, 1)]; [M_.lathe([(.02, 0), (.05, -.05), (.05, -.16), (0, -.2)], q*hy*t, y-.05, pz(y), 'y', 8, 'dark') for q in (-1, 1) for t in (.4, .55, .7, .96)]
    y = 22.55; M_.lathe([(.09, 0), (.11, .05), (.11, .2), (.06, .26), (0, .28)], -.9, y+.05, pz(y), 'y', 12, 'brass'); M_.lathe([(.02, 0), (.02, .4)], 1.0, y+.04, pz(y), 'y', 6, 'grey'); [M_.lathe([(.0, 0), (.05, .02), (.05, .06), (0, .08)], 1.0+.13*math.cos(a), y+.42, pz(y)+.13*math.sin(a), 'y', 8, 'dark') for a in (0, 2.1, 4.2)]
    M_.prism([(.32, pz(21.9)-.1), (.4, pz(21.9)+.9), (-.4, pz(21.9)+.9), (-.32, pz(21.9)-.1)], 21.62, 21.66, 'grey'); M_.beam((0, 21.4, pz(21.9)), (0, 21.6, pz(21.9)+.8), .06, .1, 'grey'); M_.lathe([(.05, 0), (.05, .1), (.12, .16), (.1, .3), (0, .3)], 0, top-.02, pz(top), 'y', 10, 'grey')
    M_.tube([(0, 21.2, pz(21)-.1), (0, 22.0, pz(21)-3.4)], .03, 7, 'grey'); M_.rod((0, 23.2, pz(23)), (0, 22.0, pz(21)-3.3), .01, 4, 'rail')


# ---- her funnels and the houses round their feet ---------------------------------------------------------------------------------------------
HA_ = [(2.05, 12.9), (2.3, 13.5), (2.3, 21.6), (2.05, ZB)]


def blower(p, x, y, z, yaw=0.0, w=1.05, l=1.2, h=1.15):
    """One of the fat hooded intakes that crowd round her funnels: a swollen box, its mouth turned down and screened."""
    with p.at(T(x, y, z) @ RY(yaw)):
        o = lambda a, b, c, v, zo: [(a*sx*math.copysign(abs(math.cos(t))**.55, math.cos(t)), v, zo+b*math.copysign(abs(math.sin(t))**.55, math.sin(t))) for t in [2*pi*k/20 for k in range(20)] for sx in (1,)]
        R = [o(w*.4, l*.34, 0, 0, 0), o(w*.42, l*.36, 0, h*.35, .02), o(w*.5, l*.5, 0, h*.5, .1), o(w*.5, l*.52, 0, h*.8, .1), o(w*.42, l*.44, 0, h*.95, .08), o(w*.25, l*.28, 0, h, .06)]; rings_(p, [[(a, b, c) for a, b, c in r[::-1]] for r in R]); [p.tube(R[k], .016, 4, 'grey', closed=True) for k in (2, 3)]
        p.box(w*.66, h*.3, .04, 0, h*.62, l*.615, .02, 'grey'); [p.cube(w*.58, .025, .05, 0, h*.52+.065*k, l*.64, 'dark') for k in range(4)]


def funnel(A, spec, y0, seed, pipes, black=2.1, hat=1.42):
    fz, fl, fw, yt, rk = spec; N = 44; base = oval(fw, fl, N, .3); C = lambda y: fz-(y-y0)*rk; ring = lambda y, k=1.0, e=0.0: [(x*k+e*x/fw, y, C(y)+q*k+e*q/fl) for x, q in base]; cut = lambda q, y: y-(q/fl)*.34
    slant = lambda y, k=1.0, e=0.0, s_=.16: [(x*k+e*x/fw, y-s_*q/fl*fl*.5, C(y)+q*k+e*q/fl) for x, q in base]                                             # a band that runs down forward, as the paint on her does
    A.loft([ring(y0-.02, hat), ring(y0+.3, hat*.985), ring(y0+.55, lerp(1, hat, .55)), ring(y0+.85, 1.04), ring(y0+1.2), ring(yt-black-1.0), slant(yt-black)], 'grey', caps=False); A.loft([slant(yt-black, 1.0), slant(yt-black, 1.012), slant(yt-.12, 1.012, 0, .05), slant(yt-.08, 1.045, 0, .05), slant(yt, 1.045, 0, .05), slant(yt+.01, .97, 0, .05), slant(yt-.1, .95, 0, .05), ring(yt-1.4, .93)], 'black', caps=False); A.prism([(x, z) for x, _, z in ring(yt-1.4, .94)], yt-1.42, yt-1.4, 'black')
    A.tube(ring(y0+.3, hat*.99), .03, 5, 'grey', closed=True); A.tube(slant(yt-black, 1.014), .03, 5, 'grey', closed=True); [A.tube(ring(v, 1, .006), .016, 4, 'grey', closed=True) for v in [lerp(y0+1.5, yt-black-.7, i/3) for i in range(4)]]
    for v in (y0+2.0, yt-black-.55): [A.tube([(x, y, z) for x, y, z in ring(v, 1, .12)[i:i+7]], .014, 4, 'rail') for i in range(2, N-6, 9)]
    for i in range(0, N, 4): x, q = base[i]; n = math.atan2(x/fw, q/fl); a, b = ring(y0+1.2, 1, .004)[i], ring(yt-black-.4, 1, .004)[i]; A.beam(a, b, .05, .012, 'grey')
    for e in [lerp(-.8, .8, i/6) for i in range(7)]: w = fw*max(0, 1-abs(e)**2.4)**(1/2.4)*.94; A.beam((-w, yt-.2, C(yt)+e*fl), (w, yt-.2, C(yt)+e*fl), .035, .1, 'black')
    for x in (-.45, .45): w = fl*max(0, 1-abs(x)**2.4)**(1/2.4)*.94; A.beam((x*fw, yt-.2, C(yt)-w), (x*fw, yt-.2, C(yt)+w), .035, .1, 'black')
    for t, rr, tp, mat in pipes:                                                         # steam pipes up it
        i = min(range(N), key=lambda i: abs((math.atan2(base[i][0]/fw, base[i][1]/fl)-t+pi) % (2*pi)-pi)); P_ = lambda v: tuple(c+d*(rr+.05) for c, d in zip(ring(v)[i], (math.sin(t), 0, math.cos(t)))); A.tube([P_(y0+.7), P_(lerp(y0, tp, .5)), P_(tp)], rr, 9, 'grey'); A.ring(rr+.012, .02, *P_(tp), 'y', 10, 4, mat); [A.box(rr*2+.08, .05, rr*2+.1, *P_(v), .01, 'grey', RY(t)) for v in (lerp(y0, yt, .35), lerp(y0, yt, .6))]
    v = y0+1.1
    while v < yt-.3: a = ring(v, 1)[N//4*3+1]; A.tube([(-.17, v, C(v)+fl), (-.17, v, C(v)+fl+.12), (.17, v, C(v)+fl+.12), (.17, v, C(v)+fl)], .013, 4, 'rail'); v += .34
    return ring, C


def fore_house(out):
    A = P('Fore_House'); out.append(A); o = mirror(HA_); A.prism(o, lambda a, b: U(a, b)-.05, H1T-.05, 'grey', top=False, bottom=False); deck_plate(A, [(x*1.0, z) for x, z in mirror(HA_[:-1]+[(2.05, ZB-.02)])], H1T, .1, 'grey'); A.tube([(x*1.003, U(x, z)+.05, z) for x, z in o], .035, 5, 'grey', closed=True); rng = random.Random(4)
    doors(A, HA_[1], HA_[2], U(2.3, 17)+.1, (.08, .93), .64, 1.5); ports(A, HA_[1], HA_[2], 4.35, (.3, .5, .7), .14); wall_gear(A, HA_[1], HA_[2], U(2.3, 17)+.1, H1T-.1, [(.08, .07), (.93, .07)], rng); A.push(T(0, U(0, 12.9)+.1, 12.9) @ RY(pi)); A.door(0, 0, 0, 'z+', .66, 1.5); A.port(-1.1, 1.3, 0, 'z+', .14); A.port(1.1, 1.3, 0, 'z+', .14); A.pop()
    ring, C = funnel(A, FA, H1T, 1, ((.45, .09, 9.6, 'grey'), (-.45, .09, 9.6, 'grey'), (2.7, .1, 11.4, 'black'), (-2.7, .1, 11.4, 'black'), (1.9, .07, 8.9, 'grey')))
    for s in (1, -1):
        for x, z, a, k in ((1.55, 20.3, s*1.57, 1.0), (1.6, 13.75, s*1.9, .95)): blower(A, s*x, H1T, z, a, 1.0*k, 1.15*k, 1.12*k)
        reload_locker(A, s*3.45, U(3.4, 17.3)-.02, 17.35, 8.9, s); torpedo_gantry(A, s, 1.35, 4.35, U(4.3, 12.2)-.02, 7.0, 12.15, 6.6); A.beam((s*1.3, 6.55, 12.2), (s*1.15, 6.3, 14.9), .3, .06, 'grey')
        lines_on(A, side([(1.95, 12.98), (2.2, 13.5), (2.2, 18.6)], s), H1T, h=.92, every=1.2); A.rungs(s*2.31, U(2.3, 21)+.2, H1T-.05, 21.4, 'x+' if s > 0 else 'x-', .38, .32, .1); mushroom(A, s*1.5, H1T, 22.4, .24, .75); hosereel(A, s*.95, H1T, 21.6, 0, .28, .42) if s > 0 else A.locker(-.95, H1T, 21.6, .8, .5, .4, 0, 'grey')
    # the drain that climbs from her starboard side across to her funnel and up it, ending in two silencers
    r = .16; F_ = lambda v, e: (-(FA[2]+e), v, C(v)-.2); A.tube([(-3.0, U(3, 24.4)-.1, 25.0), (-3.12, 5.9, 24.5), (-3.05, 6.5, 23.7), (-2.75, 7.35, 21.4), (-2.1, 8.0, 18.6), F_(8.35, .3), F_(8.9, .22), F_(11.3, .22), F_(12.2, .22)], r, 12, 'grey'); a = F_(12.15, .22); A.tube([(a[0], a[1], a[2]-.75), (a[0], a[1], a[2]+.75)], r*.9, 12, 'grey'); [A.lathe([(.2, -.5), (.22, -.48), (.22, .5), (.18, .5), (.18, .3), (0, .3)], a[0], a[1]+.1, a[2]+q*.8, 'y', 16, 'grey') for q in (-1, 1)]
    for v, z, x in ((7.35, 21.4, -2.75), (8.0, 18.6, -2.1)): A.ring(r+.02, .025, x, v, z, 'z', 14, 5, 'grey')
    [A.box(.4, .05, .3, *F_(v, .1), .01, 'grey') for v in (9.4, 10.8)]


HB = [(1.15, -2.7), (1.4, -2.3), (1.4, 1.7), (1.1, 2.4)]


def funnels(out):
    A = P('After_Funnel'); out.append(A); o = mirror(HB); A.prism(o, lambda a, b: U(a, b)-.05, H1T-.05, 'grey', top=False, bottom=False); deck_plate(A, o, H1T, .08, 'grey'); A.tube([(x*1.003, U(x, z)+.05, z) for x, z in o], .035, 5, 'grey', closed=True); doors(A, HB[1], HB[2], U(1.4, 0)+.1, (.75,), .62, 1.48); ports(A, HB[1], HB[2], 4.3, (.2, .45), .14); wall_gear(A, HB[1], HB[2], U(1.4, 0)+.1, H1T-.1, [(.75, .2)], random.Random(6))
    ring, C = funnel(A, FB, H1T, 2, ((.5, .08, 9.2, 'grey'), (-.5, .08, 9.2, 'grey'), (2.75, .09, 10.0, 'black'), (-2.75, .09, 10.0, 'black')), 1.75, 1.3)
    for s in (1, -1): blower(A, s*1.0, H1T, -1.95, s*2.2, .8, .9, .95); A.box(.55, .9, .9, s*1.28, H1T+.95, 1.05, .05, 'grey') if False else None; A.push(T(s*1.62, 6.2, -.75) @ RY(s*pi/2)); A.box(1.0, .8, .06, 0, 0, 0, .02, 'grey'); [A.cube(.86, .03, .05, 0, -.3+.15*k, .04, 'dark') for k in range(5)]; [A.cube(.03, .7, .06, -.36+.18*k, 0, .045, 'dark') for k in range(5)]; A.pop()
    # the platform for the pair of triples, on posts from her deck, its boxes and its screen
    q = [(1.15, 1.5), (2.3, 1.45), (3.7, 2.05), (4.25, 3.1), (4.1, 4.25), (3.2, 5.05), (1.6, 5.25), (.4, 5.25)]; deck_plate(A, mirror(q), PL, .09); [A.beam((-3.9, PL-.2, z), (3.9, PL-.2, z), .08, .2, 'grey') for z in (2.6, 4.3)]; [A.beam((s*1.6, PL-.2, 1.6), (s*1.6, PL-.2, 5.1), .08, .2, 'grey') for s in (1, -1)]
    f = whole(q); shield(A, f, PL-.07, PL+1.0, every=.95); plated(A, f, PL-.03, PL+.94, 1.25)
    for s in (1, -1):
        for z in (2.6, 4.3): A.tube([(s*3.6, U(3.6, z)-.02, z), (s*3.6, PL-.2, z)], .09, 9, 'grey'); A.lathe([(.2, 0), (.2, .04), (.11, .12)], s*3.6, U(3.6, z), z, 'y', 12, 'grey'); [A.side([(z+e*.08, PL-.28), (z+e*.6, PL-.28), (z+e*.08, PL-.9)], .03, s*3.6, mat='grey') for e in (-1, 1)]
        A.rod((s*3.6, U(3.6, 2.6)+.2, 2.6), (s*3.6, PL-.4, 4.3), .03, 6, 'grey'); A.rod((s*3.6, U(3.6, 4.3)+.2, 4.3), (s*3.6, PL-.4, 2.6), .03, 6, 'grey'); A.rungs(s*3.72, U(3.6, 3.4)+.2, PL+.5, 3.45, 'x+' if s > 0 else 'x-', .36, .32, .1); A.lathe([(.95, 0), (.95, .05), (.88, .07)], s*A3[1][0], PL-.02, A3[1][2], 'y', 30, 'grey')
        for x, z, a in ((3.85, 2.55, s*1.1), (3.6, 4.4, s*.7), (1.95, 4.95, 0)): A.locker(s*x, PL, z, .66, .62, .34, a, 'grey')
    sight95(A, 0, PL, 4.4, 0)


def waist(out):
    """Her open deck amidships: her tubes' tables, the rails the torpedoes are run along, ventilators, hatches, reels."""
    A = P('Waist'); out.append(A)
    for z in [lerp(-42.6, 44.6, i/48) for i in range(49)]:                               # the brass strips her linoleum is held down with, across her
        if abs(z-ZB) > .5: w = ME(z)-.2; A.tube([(x, U(x, z)+.004, z) for x in [lerp(-w, w, k/8) for k in range(9)]], .014, 4, 'brass')
    for s in (1, -1):
        for z0, z1 in ((-42.6, ZB-.1), (ZB+.1, 44.6)): A.tube([(s*(ME(z)-.2), U(ME(z)-.2, z)+.004, z) for z in [lerp(z0, z1, i/30) for i in range(31)]], .014, 4, 'brass')
    for z in (T1, T2): v = U(0, z); A.lathe([(1.62, v-.3), (1.62, v+.17), (1.55, v+.24), (0, v+.24)], 0, 0, z, 'y', 48, 'grey'); A.tube([(2.9*math.sin(a), U(2.9*math.sin(a), z+2.9*math.cos(a))+.02, z+2.9*math.cos(a)) for a in [2*pi*k/48 for k in range(48)]], .03, 5, 'dark', closed=True)
    for s in (1, -1):
        for x in (4.0, 4.32): A.tube([(s*x, U(x, z)+.03, z) for z in [lerp(-14.6, 12.0, i/14) for i in range(15)]], .025, 4, 'dark')                          # the torpedoes' railway
        for x, z, r, h in ((4.0, 11.0, .24, .75), (3.2, .4, .24, .75), (2.6, -.9, .26, .8), (3.9, -4.4, .22, .7), (3.3, -7.0, .24, .75), (4.4, 6.2, .2, .65), (2.9, -14.9, .22, .7)): mushroom(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((3.3, 9.6, .75, 1.0), (3.1, -3.0, .75, 1.0), (3.5, -12.6, .72, .95), (3.4, 6.4, .7, .9)): hatch(A, s*x, U(x, z), z, w, l)
        hosereel(A, s*2.0, U(2, -3.8), -3.6, s*pi/2, .32, .5); hosereel(A, s*4.45, U(4.4, 10.2), 10.2, s*pi/2, .3, .46); A.locker(s*2.05, U(2, 1), .6, 1.1, .6, .42, s*pi/2, 'grey'); A.locker(s*4.5, U(4.5, 1), 1.0, 1.0, .5, .4, s*pi/2, 'grey'); valve(A, s*2.3, U(2.3, 1.9)+.5, 1.9, 0, .1, .08, .5)
        x, z, _ = AG1[3]; A.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(A, s*(x-.95), U(x-1, z)-.01, z-1.0, .7, .55, .4, s*pi/2)
        for z in (9.0, -7.6, -19.8): e = ME(z); chock(A, s*(e-.16), U(e-.1, z), z, 0, .72, .3)
        for z in (11.6, -5.8, -21.6): e = ME(z); bitt(A, s*(e-.6), U(e-.6, z), z, 0, .115, .42, .56)
        charge_rack(A, s*4.45, U(4.4, -19)-.02, -18.6, 4, pi/2) if False else None
    K_.lines(A, fr(ZB-3.4), fr(-31.0), 1.35, h=.95)


# ---- the tower abaft her after funnel: her searchlight --------------------------------------------------------------------------------------
def lamp_tower(out):
    A = P('Lamp_Tower'); out.append(A); z = -4.75; o = [(1.15, -5.7), (1.3, -5.3), (1.3, -3.2), (1.1, -2.75)]; A.prism(mirror(o), lambda a, b: U(a, b)-.05, H1T, 'grey', top=False, bottom=False); A.tube([(x*1.004, U(x, q)+.04, q) for x, q in mirror(o)], .03, 5, 'grey', closed=True); doors(A, o[1], o[2], U(1.3, -4)+.1, (.3,), .62, 1.48); wall_gear(A, o[1], o[2], U(1.3, -4)+.1, H1T-.05, [(.3, .28)], random.Random(9)); A.prism(mirror(o), H1T-.04, H1T, 'grey', bottom=False)
    A.lathe([(1.18, H1T-.9), (1.42, H1T-.1), (1.42, 6.35), (1.42, 6.4), (1.5, 6.5), (1.72, 6.92), (1.72, 7.05), (0, 7.05)], 0, 0, z, 'y', 48, 'grey'); [A.ring(r, .025, 0, v, z, 'y', 48, 5, 'grey') for v, r in ((H1T-.08, 1.43), (5.7, 1.425), (6.4, 1.43), (6.95, 1.73))]
    for a in (.8, 1.5, 2.3, -.8, -1.5, -2.3): A.push(T(0, 0, z) @ RY(a)); A.port(0, 5.75, 1.42, 'z+', .14); A.beam((.5, H1T-.05, 1.425), (.5, 6.4, 1.425), .06, .012, 'grey'); A.pop()
    A.push(T(0, 0, z) @ RY(0)); A.pop(); f = ring_of(0, z, 1.66, .55, 2*pi-.55, 26); shield(A, f, 7.0, 7.52, every=.8); lines_on(A, f, 7.5, h=.5, wires=2, every=.9); A.push(T(0, 0, z) @ RY(pi)); A.rungs(0, 5.2, 7.4, 1.43, 'z+', .38, .32, .1); A.pop()
    A.lathe([(.62, 0), (.62, .06), (.5, .08), (0, .08)], 0, 7.05, z, 'y', 26, 'grey'); LAMPS.append(('sl_jpn110', 0, 7.13, z, 1))
    # the direction finder's loop on its post, the awning's frame
    A.tube([(.55, 7.05, z-1.45), (.55, 9.3, z-1.45)], .04, 7, 'grey'); [A.tube([(.55+.33*math.sin(a)*c, 9.65+.33*math.cos(a), z-1.45+.33*math.sin(a)*s_) for a in [2*pi*k/24 for k in range(24)]], .03, 6, 'dark', closed=True) for c, s_ in ((1, 0), (0, 1))]
    for s in (1, -1): A.beam((s*1.3, H1T-.2, -5.2), (s*1.05, H1T-.2, -7.0 if False else -5.7), .06, .12, 'grey'); ladderway(A, s*1.75, -5.4, U(1.7, -5.4)+.02, -3.7, H1T, .52); A.prism(side([(1.3, -3.75), (2.05, -3.75), (2.05, -2.9), (1.3, -2.9)], s), H1T-.05, H1T, 'grey'); lines_on(A, side([(2.0, -3.7), (2.0, -2.95), (1.35, -2.95)], s), H1T, h=.92, every=.9)


# ---- her after house, the pair of triples on it, her mainmast --------------------------------------------------------------------------------
HC = [(1.55, -31.6), (1.85, -31.2), (1.85, -17.2), (1.5, -16.35), (.8, -16.1)]


def after_house(out):
    A = P('After_House'); out.append(A); o = mirror(HC); A.prism(o, lambda a, b: U(a, b)-.05, H3T-.05, 'grey', top=False, bottom=False); deck_plate(A, o, H3T, .08, 'grey'); A.tube([(x*1.003, U(x, z)+.05, z) for x, z in o], .035, 5, 'grey', closed=True); rng = random.Random(12)
    doors(A, HC[1], HC[2], U(1.85, -24)+.1, (.06, .55, .93), .64, 1.5); ports(A, HC[1], HC[2], 4.32, (.16, .26, .38, .46, .68, .8), .14); wall_gear(A, HC[1], HC[2], U(1.85, -24)+.1, H3T-.1, [(.06, .05), (.55, .05), (.93, .05)], rng); doors(A, HC[3], HC[4], U(1, -16)+.1, (.5,), .5, 1.45) if False else None
    A.push(T(0, U(0, -31.6)+.1, -31.6) @ RY(pi)); A.door(-.7, 0, 0, 'z+', .64, 1.5); A.port(.4, 1.3, 0, 'z+', .14); A.port(1.0, 1.3, 0, 'z+', .14); A.pop()
    q = [(1.6, -30.4), (2.5, -30.2), (3.3, -29.0), (3.45, -26.2), (3.2, -23.6), (2.4, -22.5), (1.75, -22.4)]; deck_plate(A, mirror(q), H3T+.03, .1)
    for s in (1, -1):
        e = side([(.5, -30.42)]+q, s); shield(A, e, H3T-.07, H3T+1.0, every=.95); plated(A, e, H3T-.03, H3T+.94, 1.25); [bracket(A, (s*1.84, z), (s*3.2, z), H3T-.09, .95, .05) for z in (-29.0, -27.4, -25.4, -23.9)]; A.lathe([(.95, 0), (.95, .05), (.88, .07)], s*A3[2][0], H3T+.0, A3[2][2], 'y', 30, 'grey')
        for x, z, a in ((3.05, -28.3, 1.45), (3.15, -24.4, 1.65), (2.0, -29.9, 2.8)): A.locker(s*x, H3T, z, .66, .62, .34, s*a, 'grey')
        reload_locker(A, s*3.35, U(3.3, -20.7)-.02, -20.7, 8.9, s); torpedo_gantry(A, s, 1.6, 4.25, U(4.2, -15.7)-.02, 6.1, -15.75, 5.7)
        mushroom(A, s*1.2, H3T, -21.4, .22, .7); cowl(A, s*1.25, H3T, -18.2, 0, .2, 1.1); lines_on(A, side([(1.75, -22.3), (1.75, -17.3), (1.4, -16.45)], s), H3T, h=.92, every=1.2); A.rungs(s*1.86, U(1.85, -31)+.2, H3T, -30.95, 'x+' if s > 0 else 'x-', .38, .32, .1); blower(A, s*1.0, H3T, -20.0, s*1.57, .75, .85, .85)
        x, z, _ = AG1[4]; A.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(A, s*(x-1.2), U(x-1, z)-.01, z-1.2, .7, .55, .4, s*pi/2)
        for z in (-26.4, -30.4): mushroom(A, s*2.9, U(2.9, z), z, .22, .7)
    # her after conning place: a round tub at the fore end of the house, glasses and a sight in it
    z = -17.35; A.lathe([(.5, 0), (.5, .5), (.95, 1.0), (1.0, 1.05), (0, 1.05)], 0, H3T-.02, z, 'y', 36, 'grey'); f = ring_of(0, z, .97, 0, 2*pi, 26)[:-1]; shield(A, f, H3T+1.0, H3T+1.95, closed=True, every=.8); glasses(A, .0, H3T+1.03, z, pi)
    sight95(A, 0, H3T, -23.6, pi)


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); z = -19.4; y = H3T; H = 11.2; legs = [((0, y, z+.9), (0, H, z)), ((1.05, y, z-1.4), (.12, H, z-.15)), ((-1.05, y, z-1.4), (-.12, H, z-.15))]; at = lambda i, v: tuple(lerp(legs[i][0][k], legs[i][1][k], (v-y)/(H-y)) for k in range(3))
    for a, b in legs: M_.tube([a, b], .085, 9, 'grey'); M_.lathe([(.2, 0), (.2, .05), (.1, .12)], a[0], a[1], a[2], 'y', 12, 'grey')
    for v0, v1 in ((6.6, 8.2), (8.2, 9.7)):
        for i, j in ((0, 1), (0, 2), (1, 2)): M_.rod(at(i, v0), at(j, v0), .035, 6, 'grey'); M_.rod(at(i, v0), at(j, v1), .025, 5, 'grey'); M_.rod(at(j, v0), at(i, v1), .025, 5, 'grey')
    us.pole(M_, (0, 9.2, z-.02), (0, 16.4, z-.2), table([(9, .12), (13, .09), (16.4, .045)]), 14); us.yard_on(M_, 12.9, z-.1, 2.5, .05, (.35, .6, .85)); [M_.rod((q*1.7, 12.9, z-.1), (0, 14.2, z-.14), .012, 4, 'rail') for q in (-1, 1)]; ladder13(M_, 0, 11.4, z+.08, 3.6, .85, 0); [M_.beam((0, v, z), (0, v, z+.14), .1, .08, 'grey') for v in (11.7, 13.4, 14.8)]
    v = y+.4
    while v < H: q = at(0, v); M_.tube([(-.14, v, q[2]+.07), (-.14, v, q[2]+.2), (.14, v, q[2]+.2), (.14, v, q[2]+.07)], .011, 4, 'rail'); v += .33
    M_.tube([(0, 10.4, z-.2), (0, 12.2, z-3.6)], .035, 7, 'grey'); M_.rod((0, 13.6, z-.15), (0, 12.2, z-3.5), .01, 4, 'rail'); M_.lathe([(.08, 0), (.08, .2), (0, .24)], 0, 12.3, z+.2, 'y', 10, 'brass'); M_.lathe([(.06, 0), (.06, .06), (0, .1)], 0, 16.4, z-.2, 'y', 8, 'grey')


# ---- her boats --------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        for z, l, cab in ((16.2, 7.5, True), (-4.2, 7.0, False)):
            xb = s*(ME(z)+.35); v = MY(z)+2.15
            (us.launch(A, xb, v, z, l, 2.0, 1.15, cover=cab) if cab else A.whaleboat(xb, v+.1, z, yaw=0, cover=False, gripes=(-1.9, 1.9)))
            for e in (-l*.36, l*.36):                                                    # her davits: a goose neck of box section, its foot on her deck, the falls down to the boat
                a = s*(ME(z)-.5); t = MY(z); q = [(a, t, z+e), (a, t+2.3, z+e), (a+s*.05, t+3.0, z+e), (a+s*.25, t+3.5, z+e), (a+s*.6, t+3.72, z+e), (xb+s*.05, t+3.7, z+e)]; A.tube(q, .085, 9, 'grey'); A.lathe([(.22, 0), (.22, .06), (.14, .2), (.13, .8), (0, .8)], a, t, z+e, 'y', 14, 'grey'); A.lathe([(.05, 0), (.1, -.05), (.1, -.22), (0, -.26)], xb, t+3.66, z+e, 'y', 10, 'dark')
                [A.rod((xb+k, t+3.42, z+e), (xb+k, v+1.0, z+e*.96), .011, 4, 'rail') for k in (-.05, .05)]; A.box(.13, .22, .12, xb, v+1.1, z+e*.96, .02, 'dark'); A.beam((a, v+.35, z+e*.7), (xb+s*.1, v+.2, z+e*.7), .1, .12, 'wood')
            A.rod((s*(ME(z)-.4), MY(z)+3.4, z-l*.36), (s*(ME(z)-.4), MY(z)+3.4, z+l*.36), .012, 4, 'rail')


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); v0 = U(0, Z3); F.lathe([(1.86, v0-.3), (1.86, v0+.24), (1.8, v0+.3), (0, v0+.3)], 0, 0, Z3, 'y', 60, 'grey'); F.ring(1.88, .03, 0, v0+.04, Z3, 'y', 60, 5, 'grey')
    y_gun(F, 0, U(0, -45.2)-.01, -45.2)
    for s in (1, -1):
        us_dc(F, s*1.75, U(1.75, -54), -57.3, 6.2); charge_rack(F, s*2.0, U(2.0, -45.2)-.01, -45.2, 5, pi/2); charge_rack(F, s*.0+s*1.0, U(1, -48.6)-.01, -48.4, 3, pi/2) if False else None
        F.tube([(s*1.4, U(1.4, -43.6), -43.4), (s*1.4, U(1.4, -43.6)+1.9, -43.4), (s*1.35, U(1.4, -43.6)+2.25, -43.5), (s*1.05, U(1.4, -43.6)+2.4, -44.0), (s*.6, U(1.4, -43.6)+2.35, -44.6)], .045, 7, 'grey'); F.rod((s*.6, U(1.4, -43.6)+2.33, -44.6), (s*.6, U(1.4, -43.6)+1.5, -44.6), .01, 4, 'rail')                    # the davit that lifts her charges
        us.paravane(F, s*3.0, U(3, -43.4)+.32, -42.6, pi)
        for x, z, r, h in ((2.6, -39.0, .24, .75), (1.4, -41.4, .22, .7), (3.6, -37.0, .22, .7), (2.2, -50.6, .2, .65), (.9, -52.2, .2, .62)): mushroom(F, s*x, U(x, z), z, r, h)
        for x, z, _ in AG1[5:]: F.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(F, s*(x-1.05), U(x-1, z)-.01, z+1.0, .7, .55, .4, s*pi/2)
        for z in (-33.0, -44.4, -53.6): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(F, s*(e-.16), U(e-.1, z), z, -s*a, .72, .3)
        for z in (-35.0, -46.4, -51.8): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(F, s*(e-.6), U(e-.6, z), z, -s*a, .115, .42, .56)
        hosereel(F, s*2.3, U(2.3, -40.6), -40.5, s*pi/2, .3, .46)
    for z, w, l in ((-39.6, .75, 1.0), (-42.6, .75, 1.0), (-49.4, .72, .95), (-55.6, .5, .65)): hatch(F, 0, U(0, z), z, w, l)
    z = -51.6; v = U(0, z); F.lathe([(.44, -.03), (.44, .05), (.34, .09), (.24, .2), (.21, .46), (.25, .6), (.33, .66), (.33, .74), (0, .8)], 0, v, z, 'y', 24, 'grey')
    for q in (-1, 1): F.lathe([(0, 0), (.22, .01), (.24, .05), (.24, .95), (.18, 1.06), (.07, 1.1), (.07, 1.18), (0, 1.19)], q*.36, U(0, -57.4), -57.5, 'y', 18, 'grey')                                      # her smoke floats
    K_.lines(F, fr(-31.0), fr(-56.0), 1.35, h=.95); o = [(ME(z)-.12, z) for z in (-56.2, -57.2, -58.0)]+[(.5, -58.6)]; lines_on(F, whole(o), lambda x, z: U(x, z)-.01, h=.95, every=1.1)
    z = -58.5; v = U(0, z); F.tube([(.24, v, z), (.24, v+4.2, z-1.2)], .035, 8, 'grey'); F.lathe([(.07, 0), (.07, .05), (0, .1)], .24, v+4.2, z-1.2, 'y', 10, 'grey'); [F.rod((.24+q*.4, v, z+.6), (.24, v+1.7, z-.45), .02, 5, 'grey') for q in (-1, 1)]


def us_dc(F, x, y, z, l):
    import usn; usn.dc_track(F, x, y, z, l, 11)


def rigging(out):
    w = P('Rigging'); out.append(w); pz = 20.3
    def aerial(A, B, sag=.5, n=12, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .009, 4, 'rail')
        for t in ins:
            for d in (-.012, 0, .012): c = pt(t+d); w.lathe([(0, -.05), (.04, -.03), (.04, .03), (0, .05)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*3.6, 19.0, pz), (s*2.3, 12.9, -19.5)); aerial((s*1.6, 22.5, pz-.1), (s*1.1, 12.95, -19.5), .7)
        for t in (.45, .6, .75, .9): x = s*3.9*t; w.rod((x, 18.9, pz), (s*(1.75+.25*t), BR+1.05, 19.4+1.6*t), .008, 3, 'rail')
        w.rod((s*.08, 21.4, pz), (s*3.3, BR+1.0, 23.0), .012, 4, 'rail'); w.rod((s*.05, 15.6, -19.55), (s*4.2, U(4.2, -23.4), -23.4), .011, 4, 'rail'); w.rod((s*.05, 15.6, -19.55), (s*4.4, U(4.3, -14.9), -14.0), .011, 4, 'rail')
        for spec, y0 in ((FA, H1T), (FB, H1T)):
            fz, fl, fw, yt, rk = spec
            for d, e in ((1, 3.6), (-1, 4.2)): v = yt-2.0; w.rod((s*fw*.9, v, fz-(v-y0)*rk+d*fl*.5), (s*(fw+2.6 if spec is FA else 3.9), U(4, fz)+(1.2 if spec is FA and d > 0 else 0), fz+d*e), .011, 4, 'rail')
    a, b = (0, 23.4, pz-.25), (.24, FC(58)+4.0, 58.6); w.tube([(.24*t, lerp(a[1], b[1], t)-2.0*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail'); aerial((0, 23.2, pz-.3), (0, 16.2, -19.6), .6); a, b = (0, 16.2, -19.6), (.24, U(0, -58)+4.0, -59.6); w.tube([(.24*t, lerp(a[1], b[1], t)-1.6*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail')
    aerial((-2.12, RF+1.5, 30.75), (-2.9, BR-1.3, 31.2), .1, 4, ())
