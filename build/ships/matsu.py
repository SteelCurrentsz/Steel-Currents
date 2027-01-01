"""Steel Currents: Naval Battles. The escort destroyer Matsu as she was in the summer of 1944: a single
12.7 cm in a tall shield on her forecastle and an open twin aft, one shielded bank of four 61 cm tubes,
four triples and thirteen singles of 25 mm, Type 22 and Type 13 sets.

Where things stand along her, and how high, is taken off a photograph of her sister Take square off
the beam in September 1944; Maki and Momo under way the same autumn show her other side, her funnels,
her waist and her after end, and one of Sugi in dock the front of her bridge and her forecastle. What
no photograph shows is the game's. Metres: x to port, z ahead of her middle, y over her waterline. Her
searchlights are the game's own (shared/lampSeats.js)."""
from ijn import *
from hullform import FT
from matsu_lines import L, STATIONS, STERN, F0, T0
from marine import windows
from usn_battleship import side
from decks import *
from yukikaze import soft, blower
from parts import bilge_keel, rudder
import ijn as jn
import random
import usn

P.port_seg = 14; P.door_seg = 3
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb
FC = lambda z: L.upper_y(z); MY = lambda z: L.main_y(z)
def U(x, z): return MD(x, z)
PF, BD, RF, AF = 6.4, 6.85, 9.0, 8.42                                                 # the floor of her forward triple's house, her bridge's, her bridge's roof, the lookouts' platform abaft it
H1T, PL, H3T, AP, LT = 3.95, 4.52, 4.4, 5.02, 4.95                                   # the casing under her fore funnel; her triples' platform; her after house and the platform on it; her searchlight's
Z1, Z2, T1 = 32.2, -33.0, .1
KINDS = {**jn.KINDS, 'h127m': jn.KINDS['h127t']}                                        # the open twin, as her main battery
SEATS = [('s127', 'Turret_1', 0, U(0, Z1)+.5, Z1, 0), ('h127m', 'Turret_2', 0, U(0, Z2)+.3, Z2, pi), ('tt4j', 'Tubes_1', 0, U(0, T1)+.1, T1, pi)]
A3 = [(0, PF+.03, 24.05, 0), (1.95, PL+.03, -7.05, 1.4), (-1.95, PL+.03, -5.15, -1.4), (0, AP+.03, -22.9, pi)]
AG1 = [(3.85, 24.6, .9), (4.0, 15.4, 1.3), (3.95, 12.9, 1.4), (3.95, -14.7, 1.6), (3.95, -25.4, 1.8), (3.2, -40.6, 2.3)]; A0 = (0, 39.6, 0)
for i, a in enumerate(A3): SEATS.append(('aa25t', f'Triple25_{i+1}', *a))
SEATS.append(('aa25s', 'Single25_0', 0, U(0, A0[1])+.02, A0[1], 0))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(AG1): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, U(x, z)+.02, z, sg*a))

SHEET = {'main': ['s127', 'h127m'], 'pieces': {'s127': 'main1'}, 'reach': {'s127': 4.37}, 'names': ['No.1', 'No.2'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Four 25 mm triples: before her bridge, a pair staggered on the platform between her funnels, and', 'on her after house.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 3000, 'aa25s', (-.175, 1.396), ['And thirteen singles, one in the bow and six a side along her weather decks.'])]}
FIT = dict(seed=79, dense=1.25, bridges=('Bridge', 'Compass_Bridge', 'Shelter', 'Lamp_Tower'))
VIEWS = {'bow': ((-40, 14, 84), (0, 3, 18), 32), 'quarter': ((36, 16, -82), (0, 2.6, -14), 32), 'port': ((130, 7, 0), (0, 5.5, 0), 45), 'stbd': ((-130, 7, 0), (0, 5.5, 0), 45), 'top': ((0, 140, 0), (0, 0, .01), 42), 'take': ((-60, 5, 17), (0, 8.5, 17), 32), 'takeaft': ((-60, 5, -16), (0, 5.5, -14), 38),
         'dock': ((30, 18, -20), (0, 3.6, -6), 40), 'bridge': ((-11, 12.5, 37), (0, 7.4, 20), 42), 'bridgeaft': ((10.5, 13.5, 4.5), (0, 7.6, 16), 48), 'mast': ((-16, 14, 22), (0, 13, 12), 38), 'fcsl': ((12, 11.5, 48), (0, 5, 33), 46), 'waist': ((-17, 13, 10), (0, 3.6, -1), 46), 'funnel': ((11, 11, 15), (0, 5.5, 7), 46), 'funnel2': ((-10, 10, -19), (0, 5.5, -10), 46),
         'lamp': ((9, 10, -28), (0, 5.4, -18.5), 44), 'after': ((-12, 10.5, -40), (0, 3.6, -26), 46), 'stern': ((-10, 9.5, -59), (0, 2.4, -42), 44), 'under': ((-19, -7, -60), (0, -1.6, -41), 34), 'anchors': ((14, 6, 57), (0, 4.0, 46), 40), 'frontal': ((-3, 9.5, 41), (0, 7, 22), 30)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=28); H.crease = 40; out.append(H); dk(top, lambda z: 'lino' if ZB < z < 38 else 'grey', 12); dk(low, lambda z: 'lino' if -37.2 < z < ZB else 'grey'); LAMPS.clear()
    for f in (underwater, on_side, break_, forecastle, bridge, compass_bridge, roof, shelter, foremast, fore_house, funnels, waist, platform, lamp_tower, mainmast, after_house, boats, quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'s127': 34, 'h127m': 34, 'tt4j': 34})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K.push(Matrix.Identity(4)); K_.screws(K, [q(1.6, -23.0, -1.9, 1.95, -41.6, -1.95, ((-40.0, .6, 2.6), (-32.0, 1.3, 3.0)), 4.6)]); K.pop()
    rudder(K, [(-3.05, -43.3), (-2.2, -42.9), (-1.2, -42.7), (-.55, -42.75)], [(-3.05, -46.2), (-1.8, -46.6), (-.55, -46.45)], .36); K.lathe([(.22, -.9), (.22, .1)], 0, 0, -44.0, 'y', 18, 'hull')
    bilge_keel(K, L, -18, 15, y=lambda z: -2.6+.26*(z/18)**2, d=.36)


# ---- on her side ----------------------------------------------------------------------------------------------
def scuttle(F, sg, z, v, r=.14):
    x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()


def strake(F, sg, z0, z1, v, r=.04, n=50, out=.0, mat='grey'): F.tube([(sg*(L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], r, 6, mat)


def one_anchor(F, sg, z, v, size=.72):
    x = L.half(z, v); a = math.atan2(L.half(z-.4, v)-L.half(z+.4, v), .8); b = math.atan2(L.half(z, v+.3)-L.half(z, v-.3), .6)
    with F.at(T(sg*(x+.02), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):                            # the well her anchor lies in, shaped to it, its lip turned over her plating
        o = soft([(-1.2, .62), (-.55, .9), (.4, .82), (.9, .45), (.86, -.4), (.6, -1.1), (.16, -1.18), (-.08, -.65), (-.36, -.2), (-.96, .08)]); o = [(-sg*x_, y_) for x_, y_ in o]; F.tube([(x_, y_, .02) for x_, y_ in o], .055, 8, 'grey', closed=True); F.tube([(x_*.93, y_*.93, .015) for x_, y_ in o], .045, 6, 'grey', closed=True); F.plate([(x_*.95, y_*.95) for x_, y_ in o][::-sg], .02, m=T(0, 0, .0), c=.0, mat='dark')
        with F.at(T(-sg*.22, .02, 0) @ RZ(sg*.42) @ Matrix.Scale(size, 4)):
            F.lathe([(.42, -.2), (.46, .06), (.42, .18), (.3, .14), (.26, -.2)], 0, .85, 0, 'z', 24, 'grey'); F.lathe([(.29, .1), (0, .09)], 0, .85, 0, 'z', 16, 'black'); F.beam((0, .85, .16), (0, -1.0, .3), .2, .2, 'grey'); F.side(soft([(.08, -1.36), (.5, -1.3), (.56, -.98), (.1, -.84)], 1), 1.25, 0, mat='grey')
            for q in (-1, 1): F.plate(soft([(-.24, 0), (.24, 0), (.2, .74), (0, 1.2), (-.2, .74)], 1)[::1], .11, m=T(q*.47, -1.12, .38) @ RZ(-q*.16) @ RX(.14), c=.012, mat='grey')


def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC
    F.tube([(0, h, z) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in [lerp(1.9, 8.7, i/20) for i in range(21)]]], .045, 7, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), sh(z)+.012, z) for z in [lerp(ZB, 49.5, i/48) for i in range(49)]], .04, 6, 'grey'); strake(F, sg, ZB, 48.6, lambda z: sh(z)-.56, .03, 42)
        F.tube([(sg*(ME(z)+.012), MY(z)+.012, z) for z in [lerp(-49.0, ZB-.02, i/96) for i in range(97)]], .04, 6, 'grey'); strake(F, sg, -48.6, ZB-2.6, lambda z: MY(z)-.55, .045, 70)
        F.tube([(sg*(L.half(z, v)+.02), v, z) for z, v in [(ZB-2.6, MY(ZB)-.55), (ZB-1.2, MY(ZB)-.1), (ZB+.2, sh(ZB)-1.3), (ZB+1.8, sh(ZB)-1.02)]], .045, 7, 'grey'); strake(F, sg, ZB+1.8, 34, lambda z: sh(z)-1.02, .045, 40)       # her sheer strake steps up over the break
        strake(F, sg, -46.5, 44, lambda z: .7+max(0, z-18)*.022, .02, 80); strake(F, sg, ZB+1, 45, lambda z: 1.98+.014*(z-20), .02, 40)
        for i in range(29):
            z = -45+3.2*i; t = MY(z) if z < ZB else sh(z); F.tube([(sg*(L.half(z, v)+.003), v, z) for v in [lerp(.1, t-.05, k/6) for k in range(7)]], .013, 5, 'grey')
        for z in (18.7, 20.55, 24.0, 27.5, 29.45, 33.2, 36.6, 39.6): scuttle(F, sg, z, sh(z)-.55-.06*(z > 37))
        for z in (16.8, 19.6, 21.9, 24.35, 27.5, 32.6, 36.0, 40.4): scuttle(F, sg, z, 1.42+.01*max(0, z-30))
        for z in (-27.8, -30.7, -33.4, -38.7, -41.3, -44.4): scuttle(F, sg, z, MY(z)-.72)
        for z in (22.8, 31, 38, 13.6, 4, -4.2, -12.6, -22, -29.4, -36.6):                 # her scuppers' pipes
            t = sh(z) if z > ZB else MY(z); F.tube([(sg*(L.half(z, t-.4)-.04), t-.4, z)]+[(sg*(L.half(z, v)+.04), v, z) for v in [lerp(t-.48, .7, k/6) for k in range(7)]], .034, 6, 'grey')
        for z in (25.8, 9.0, -8.4, -26.6):
            v = .65; h1 = (sh(z) if z > ZB else MY(z))-.25
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.17), (sg*(x+.1), v, z-.17), (sg*(x+.1), v, z+.17), (sg*(x-.02), v, z+.17)], .012, 4, 'rail'); v += .33
        one_anchor(F, sg, 46.9, 4.45, .62)
        o = lambda a: (sg*(L.half(-41.4+2.2*math.cos(a), .75)+.85*max(0, math.sin(a))**.8), .75, -41.4+2.2*math.cos(a)); F.tube([o(lerp(.02, pi-.02, i/16)) for i in range(17)], .05, 7, 'grey')
        for a in (.5, 1.05, 1.57, 2.1, 2.65): x, v, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.04), v, lerp(z, -41.4, .2)), .03, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+.7)-.04), v+.7, lerp(z, -41.4, .2)), .026, 6, 'grey')
        for e in (0, .06, .12): strake(F, sg, -46, ZB-3.2, lambda z, e=e: MY(z)-.3-e, .019, 80, .02); strake(F, sg, ZB+1.2, 40.0, lambda z, e=e: 2.42+.006*(z-ZB)+e, .019, 36, .02); F.tube([(sg*(L.half(z, v)+.03), v, z) for z, v in [(lerp(ZB-3.2, ZB+1.2, i/6), lerp(MY(ZB)-.3-e, 2.43+e, i/6)) for i in range(7)]], .019, 5, 'grey')
    # what her flat stern carries: its seams, a pair of scuttles, the leads of her steering gear's lamp
    for s in (1, -1): F.push(T(s*1.35, 1.75, -49.93) @ RY(pi)); F.port(0, 0, 0, 'z+', .13); F.pop(); F.tube([(s*2.2, .7, -49.9), (s*2.2, 2.45, -50.02)], .014, 4, 'grey')
    v = 0
    for x in [lerp(-.9, .9, i/8) for i in range(9)]: v += 1; F.lathe([(.035, 0), (.035, .012), (0, .012)], x, 1.1, -49.87, '-z', 8, 'grey')


def break_(out):
    """Where her forecastle ends: the bulkhead, its doors, her side sweeping down to her main deck in a hollow curve."""
    A = P('Break'); out.append(A); z = ZB; w0, w1 = L.half(z, MY(z)), L.half(z, FC(z)); top = [(w1*(1-k/6), U(w1*(1-k/6), z+.01)+.0, z) for k in range(13)]
    A.add([(-w0, MY(z)-.03, z), (w0, MY(z)-.03, z)]+top, [tuple(range(15))[::-1]], 'grey'); A.tube([(x, y+.01, z_-.02) for x, y, z_ in top], .04, 5, 'grey')
    for s in (1, -1):
        n = 10; ln = 2.7; zz = [z-ln*i/n for i in range(n+1)]; hi = lambda q: lerp(MY(q)+.02, FC(z), max(0, 1-(z-q)/ln)**1.45); V = [(s*L.half(q, MY(q)), MY(q)-.02, q) for q in zz]+[(s*lerp(w1, L.half(q, MY(q)), (z-q)/ln), hi(q), q) for q in zz]; I = [(x-s*.05, y, q) for x, y, q in V]; F = [(i, i+1, n+2+i, n+1+i) for i in range(n)]
        A.add(V, [f[::-1] if s > 0 else f for f in F], 'grey'); A.add(I, [f if s > 0 else f[::-1] for f in F], 'grey'); A.tube(V[n+1:], .04, 6, 'grey'); [A.beam((s*(L.half(q, MY(q))-.06), MY(q), q), (s*(L.half(q, MY(q))-.06), hi(q)-.05, q), .05, .1, 'grey') for q in (z-.6, z-1.3)]
        A.push(T(s*3.3, U(3.3, z-.3)+.06, z) @ RY(pi)); A.door(0, 0, 0, 'z+', .62, 1.4); A.pop(); A.push(T(s*4.05, 3.5, z) @ RY(pi)); A.port(0, 0, 0, 'z+', .13); A.pop(); hosecoil(A, s*2.62, 3.4, z-.03, pi); A.rungs(s*3.85, U(3.8, z-.2)+.2, FC(z), z-.03, 'z-', .34, .32, .1)


# ---- her forecastle ------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for z in [lerp(ZB+.5, 38, i/13) for i in range(14)]: w = ME(z)-.18; F.tube([(x, U(x, z)+.004, z) for x in [lerp(-w, w, k/8) for k in range(9)]], .012, 4, 'brass')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)-.18), U(ME(z)-.18, z)+.004, z) for z in [lerp(ZB+.1, 38, i/20) for i in range(21)]], .012, 4, 'brass')
        zh, xh, zc, xc = 46.9, sg*1.0, 43.4, sg*.75; n = 12; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+.5, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.075, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.28, zc+.3)], .042)
        F.lathe([(.32, 0), (.32, .08), (.23, .15), (.15, .15), (.15, .02), (0, .02)], xh, U(xh, zh), zh+.05, 'y', 20, 'grey'); x, z = f(.45); F.box(.28, .17, .52, x, U(x, z)+.1, z, .025, 'grey'); F.beam((x, U(x, z)+.17, z), (x, U(x, z)+.38, z-.22), .045, .045, 'dark')
        for z, w, r, hh in ((45.0, 1.5, .2, .62), (41.6, 2.1, .22, .66), (39.9, 2.9, .2, .6), (36.2, 3.5, .2, .6), (28.4, 2.3, .24, .76), (27.6, 3.5, .22, .7), (21.6, 3.9, .22, .7), (48.2, .55, .16, .5)): mushroom(F, sg*w, U(w, z), z, r, hh)
        cowl(F, sg*1.5, U(1.5, 26.9), 26.8, 0, .2, 1.0); hatch(F, sg*2.4, U(2.4, 40.4), 40.4, .66, .9) if sg > 0 else None; hatch(F, sg*3.4, U(3.4, 30.0), 29.3, .66, .9); hosereel(F, sg*3.2, U(3.2, 26.0), 26.3, sg*pi/2, .28, .42); valve(F, sg*2.0, U(2, 38.0)+.45, 38.3, 0, .09, .07, .45)
        # the ready rounds behind her gun; her rafts against the splinter mats at her rail
        F.box(1.0, .75, .55, sg*1.75, U(1.7, 27.7)+.38, 27.8, .035, 'grey'); [F.cube(.03, .66, .02, sg*1.75+q*.2, U(1.7, 27.7)+.4, 28.09, 'dark') for q in (-1, 0, 1)]; F.locker(sg*.62, U(.6, 27.3)-.01, 27.4, .9, .6, .45, 0, 'grey')
        for x, z, _ in AG1[:1]: F.lathe([(.6, 0), (.6, .045), (.54, .06)], sg*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(F, sg*(x-.95), U(x-1, z)-.01, z+.3, .7, .55, .4, sg*pi/2)
    x, z, _ = A0; F.lathe([(.6, 0), (.6, .045), (.54, .06)], x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(F, 1.0, U(1, z)-.01, z-.5, .7, .55, .4, 0)
    # her windlass, abreast its two gypsies, with the warping head between them
    z = 43.4; v = U(0, z); F.box(1.0, .5, .9, 0, v+.25, z-.75, .05, 'grey'); [F.lathe([(.46, -.03), (.46, .05), (.37, .08), (.28, .16), (.22, .24), (.21, .5), (.25, .62), (.34, .68), (.34, .76), (.25, .82), (0, .84)], q*.75, v-.01, z, 'y', 26, 'grey') for q in (-1, 1)]; [F.beam((q*.75+.225*math.cos(a), v+.22, z+.225*math.sin(a)), (q*.75+.26*math.cos(a), v+.6, z+.26*math.sin(a)), .04, .04, 'grey') for q in (-1, 1) for a in [2*pi*i/8 for i in range(8)]]; F.lathe([(.3, 0), (.3, .06), (.2, .12), (.17, .5), (.26, .6), (.26, .68), (0, .72)], 0, v+.48, z-.75, 'y', 20, 'grey'); [F.handwheel(.16, q*.38, v+.72, z-1.15, ax='y', mat='dark', knob=False) for q in (-1, 1)]; [F.rod((q*.38, v+.45, z-1.15), (q*.38, v+.72, z-1.15), .02, 6, 'dark') for q in (-1, 1)]
    hatch(F, 0, U(0, 45.4), 45.4, .6, .8); hatch(F, 0, U(0, 41.0), 40.9, .66, .9)
    # the breakwater: a V of plate across her deck, stayed from behind
    z = 38.7; q = [(0, z), (1.6, z-.62), (3.3, z-1.28)]
    for s in (1, -1):
        w = side(q, s); F.wall(w, lambda a, b: U(a, b)-.03, lambda a, b: U(a, b)+.72-.05*abs(a), .035); F.tube([(a, U(a, b)+.72-.05*abs(a), b) for a, b in w], .028, 6, 'grey')
        for x in (.6, 1.4, 2.2, 3.0): zb_ = z-.39*x; F.prism([(s*x-.02, zb_-.02), (s*x+.02, zb_-.02), (s*x+.02, zb_-.5), (s*x-.02, zb_-.5)], lambda a, b: U(a, b)-.02, lambda a, b: U(a, b)+(.6-.05*abs(a) if b > zb_-.1 else .05), 'grey')
    K_.lines(F, fr(49.0), fr(35.9), 1.25, h=.9); K_.lines(F, fr(28.6), fr(ZB+.4), 1.2, h=.9)
    for sg in (1, -1):
        for z in (46.4, 36.9, 26.8): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(F, sg*(e-.15), U(e-.1, z), z, -sg*a, .62, .26)
        for z in (45.2, 35.6, 30.9): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(F, sg*(e-.5), U(e-.5, z), z, -sg*a, .1, .37, .5)
    z = 49.35; v = FC(z)+.02; s_ = .78                                                    # the bull ring cast into the head of her stem, her jackstaff over it
    q = lambda w, zz, yy, h: [(w*s_*math.cos(t)*(1 if math.sin(t) > 0 else .9), yy+h*s_*math.sin(t), zz) for t in [2*pi*k/16 for k in range(16)]]; rings_(F, [q(.16, z+.64, v-.02, .1), q(.3, z+.5, v-.05, .17), q(.42, z+.12, v-.06, .2), q(.5, z-.4, v-.08, .18), q(.52, z-1.1, v-.12, .13)]); F.add(q(.16, z+.64, v-.02, .1), [tuple(range(16))[::-1]], 'grey')
    F.tube([(-.31*math.cos(a), v+.05+.4*math.sin(a)**.8, z+.2) for a in [pi*k/16 for k in range(17)]], .095, 10, 'grey'); [F.tube([(e*.31, v+.24, z+.16), (e*.33, v+.18, z-.16), (e*.35, v+.02, z-.6)], .08, 9, 'grey') for e in (-1, 1)]
    F.tube([(.24, v+.02, z-.4), (.24, v+2.1, z-.3), (.24, v+3.5, z-.12)], .03, 8, 'grey'); F.lathe([(.06, 0), (.06, .05), (0, .1)], .24, v+3.5, z-.12, 'y', 10, 'grey'); [F.rod((.24+q*.34, U(.3, 48.0), 47.9), (.24, v+2.0, z-.31), .02, 6, 'grey') for q in (-1, 1)]
    # her gun's round stand, planked, with a rail of netting round the back of it
    v0 = U(0, Z1); F.lathe([(3.05, v0-.4), (3.05, v0+.4), (2.97, v0+.5), (0, v0+.5)], 0, 0, Z1, 'y', 72, 'grey'); [F.ring(3.07, .025, 0, v0+e, Z1, 'y', 72, 5, 'grey') for e in (.02, .38)]; [F.beam((3.06*math.sin(a), v0-.05, Z1+3.06*math.cos(a)), (3.06*math.sin(a), v0+.38, Z1+3.06*math.cos(a)), .05, .012, 'grey', ) for a in [2*pi*k/24 for k in range(24)]]
    o = ring_of(0, Z1, 2.92, .5, 1.15, 9); [lines_on(F, side(o, s) if s > 0 else side(o, s), v0+.5, h=.85, wires=2, every=.8) for s in (1, -1)]
    for a in (2.6, -2.6, 1.8, -1.8): F.push(T(0, 0, Z1) @ RY(a)); F.rungs(0, v0+.1, v0+.45, 3.06, 'z+', .36, .2, .08); F.pop()


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------
LB = [(1.95, 14.65), (2.25, 14.95), (2.3, 17.0), (2.45, 18.1), (2.45, 22.35)]                                                                               # the house: plumb plates, no curve in it anywhere
GH = [(2.2, 22.36), (2.2, 24.75), (1.72, 25.7)]                                                                                                              # the narrower house before it, her forward triple's
RM = [(1.85, 17.75), (1.85, 20.1), (2.5, 20.35), (2.5, 21.2), (2.0, 21.95)]                                                                                  # her compass bridge
WG = [(1.85, 17.3), (3.3, 17.45), (3.5, 17.75), (3.5, 19.8), (3.05, 20.3), (2.5, 20.36)]                                                                      # its wings


def raft(p, x, y, z, yaw, w=2.0, h=1.35):
    """One of her rafts stood on edge against a wall: a ring of cork under canvas, a net of line across it, lashings."""
    with p.at(T(x, y, z) @ RY(yaw)):
        r = .16; o = soft([(-w/2+r, r), (w/2-r, r), (w/2-r, h-r), (-w/2+r, h-r)], 2); p.tube([(a, b, r) for a, b in o], r, 10, 'canvas', closed=True)
        for i in range(1, 7): u = -w/2+r+(w-2*r)*i/7; p.rod((u, r, r), (u, h-r, r), .012, 4, 'rail')
        for i in range(1, 4): v = r+(h-2*r)*i/4; p.rod((-w/2+r, v, r), (w/2-r, v, r), .012, 4, 'rail')
        for a, b in o[::2]: p.ring(r+.012, .016, a, b, r, 'x' if abs(b-h/2) > h/2-r-.02 else 'y', 10, 4, 'dark')


def bridge(out):
    B = P('Bridge'); out.append(B); o = mirror(LB); rng = random.Random(5); y0 = FC(20)+.02; foot = lambda a, b: U(a, b)-.05 if b > ZB else FC(ZB)-.12
    B.prism(o, foot, BD-.09, 'grey', top=False, bottom=False); deck_plate(B, lip(o), BD-.04, .1, 'grey')
    [B.tube([(x*1.003, v, z) for x, z in o], .02, 5, 'grey', closed=True) for v in (5.6, BD-.2)]; B.tube([(x*1.003, U(x, z)+.03, z) for x, z in LB[3:]], .03, 5, 'grey'); B.tube([(-x*1.003, U(x, z)+.03, z) for x, z in LB[3:]], .03, 5, 'grey')
    g = mirror(GH); B.prism(g, lambda a, b: U(a, b)-.05, PF-.02, 'grey', top=False, bottom=False); deck_plate(B, g, PF, .08, 'deck'); [B.tube([(x*1.003, v, 23+(z-23)*1.003) for x, z in whole(GH)], .02, 5, 'grey') for v in (5.4, PF-.05)]; B.tube([(x*1.003, U(x, z)+.03, 23+(z-23)*1.003) for x, z in whole(GH)], .03, 5, 'grey')
    # her forward triple's screen: plate all round the top of its house, standing out a little over it, its lockers
    f = whole([(2.24, 22.42), (2.24, 24.78), (1.75, 25.76)]); B.wall(f, PF-.3, PF+.8, .035); shield(B, f, PF-.02, PF+.8, every=.8); plated(B, f, PF-.26, PF+.74, .9); B.lathe([(.98, 0), (.98, .05), (.9, .07)], 0, PF-.02, 24.05, 'y', 32, 'grey')
    for s in (1, -1): B.locker(s*1.78, PF, 22.85, .66, .6, .36, -s*pi/2, 'grey'); B.locker(s*1.78, PF, 24.4, .66, .6, .36, -s*pi/2, 'grey'); B.box(.85, .45, .5, s*1.5, PF+.42, 25.98, .05, 'grey'); B.beam((s*1.5, PF-.25, 25.7), (s*1.5, PF+.2, 26.1), .5, .04, 'grey')
    B.push(T(0, U(0, 25.7), 25.7)); B.door(-.95, .08, 0, 'z+', .62, 1.4); [B.port(x, 1.35, 0, 'z+', .13) for x in (-.1, .55, 1.25)]; B.box(.42, .32, .16, .3, .5, .08, .02, 'grey'); B.tube([(1.55, 0, .06), (1.55, PF-U(0, 25.7)-.3, .06)], .04, 6, 'grey'); [B.cube(.7, .03, .16, x, 2.02-.0, .07, 'grey') for x in (-.95,)]; B.pop(); raft(B, .95, U(1, 25.9)+.02, 25.75, 0, 1.25, .9) if False else None; hosereel(B, .55, U(.5, 26.1)+.0, 26.35, 0, .3, .5)
    doors(B, GH[0], GH[1], U(2.2, 23)+.08, (.3,), .6, 1.4); ports(B, GH[0], GH[1], 5.85, (.12, .62, .85), .13); ports(B, GH[1], GH[2], 5.85, (.5,), .13)
    doors(B, LB[3], LB[4], y0+.08, (.04, .26), .62, 1.42); ports(B, LB[3], LB[4], 6.1, (.42, .56, .88), .13); ports(B, LB[1], LB[2], 6.1, (.25, .65), .13); ports(B, LB[2], LB[3], 6.1, (.5,), .13); wall_gear(B, LB[3], LB[4], y0+.1, BD-.2, [(.04, .09), (.26, .09), (.75, .24)], rng); wall_gear(B, LB[1], LB[2], FC(ZB)+.1, BD-.2, [(.25, .06), (.65, .06)], rng)
    B.push(T(0, FC(ZB), 14.65) @ RY(pi)); B.door(.9, .06, 0, 'z+', .6, 1.4); B.port(-.2, 1.7, 0, 'z+', .13); B.port(-.95, 1.7, 0, 'z+', .13); B.box(.5, .4, .22, -.6, .5, .1, .025, 'grey'); [B.tube([(-1.5+.13*k, 0, .06), (-1.5+.13*k, BD-FC(ZB)-.1, .06)], .035, 6, 'grey') for k in range(3)]; B.pop()
    for s in (1, -1):
        raft(B, s*2.47, y0+.06, 21.55, s*pi/2, 1.75, 1.4); B.push(T(s*2.5, 5.55, 19.75) @ RY(s*pi/2)); B.ring(.3, .07, 0, 0, .05, 'z', 26, 8, 'white'); [B.box(.16, .055, .16, .3*math.cos(a), .3*math.sin(a), .05, .02, 'dark', RZ(a+pi/2)) for a in (.8, 2.37, 3.94, 5.5)]; B.pop()
        for k, z in enumerate((16.0, 16.14, 16.28)): B.tube([(s*2.34, FC(ZB)+.0, z), (s*2.34, BD-.35-.1*k, z), (s*2.4, BD-.24-.1*k, z+.14), (s*2.5, BD-.22-.1*k, 18.4), (s*2.5, BD-.22-.1*k, 22.2)], .03, 6, 'grey')
        B.tube([(s*2.5, y0+.05, 20.35), (s*2.5, BD-.12, 20.35)], .045, 7, 'grey'); extinguisher(B, s*2.47, y0+.9, 20.1, s*pi/2); B.locker(s*2.75, U(2.7, 19.2)-.01, 18.95, .8, .5, .4, s*pi/2, 'grey')
        q = side([(1.6, 17.3)]+WG[1:]+[(2.2, 20.5), (1.6, 20.5)], s); deck_plate(B, q, BD, .1); w = side(WG, s); shield(B, w, BD-.08, BD+1.05, every=.95); plated(B, w, BD-.04, BD+.99, 1.1); [bracket(B, (s*2.42, z), (s*3.42, z), BD-.1, .85, .045) for z in (17.9, 18.9, 19.8)]
        glasses(B, s*3.05, BD, 19.5, s*1.0); glasses(B, s*3.1, BD, 18.7, s*1.6); glasses(B, s*3.0, BD, 17.85, s*2.4); voicepipes(B, s*2.2, BD, 19.8, s*pi/2, 2, 1.0)
        # her side lamp and its screen under the wing's fore end
        B.beam((s*2.9, BD-.12, 20.3), (s*2.9, BD-.12, 21.3), .42, .05, 'grey'); B.lathe([(.14, 0), (.17, .05), (.17, .3), (.1, .38), (0, .4)], s*2.95, BD-.09, 20.75, 'y', 16, 'grey'); B.lathe([(.176, .07), (.176, .27)], s*2.95, BD-.09, 20.75, 'y', 16, 'glass'); B.cube(.03, .4, .95, s*2.74, BD+.1, 20.82, 'black')


def lip(o, d=.05):
    zs = [z for _, z in o]; a, b = min(zs), max(zs); c = (a+b)/2; return [(x+math.copysign(d, x), z+(d if z > c+.45*(b-a) else -d if z < c-.45*(b-a) else 0)) for x, z in o]


def compass_bridge(out):
    """Her compass bridge: a plain box of plate, a row of windows across the front of it and round its corners, its wings open under its roof."""
    B = P('Compass_Bridge'); out.append(B); o = mirror(RM); B.prism(o, BD-.02, RF-.1, 'grey', top=False, bottom=False); B.prism([(x*.985, 20+(z-20)*.985) for x, z in o], BD-.03, BD+.012, 'deck'); f = whole(RM[2:])
    windows(B, f, 8.1, .6, .5, .6, .12); B.tube([(x*1.004, 7.98, 20+(z-20)*1.004) for x, z in f], .035, 5, 'grey'); B.tube([(x*1.004, BD+.03, 20+(z-20)*1.004) for x, z in f], .03, 5, 'grey'); [B.beam((x*1.006, BD, 20+(z-20)*1.006), (x*1.006, 7.95, 20+(z-20)*1.006), .05, .014, 'grey') for x, z in ((-1.2, 21.95), (0, 21.95), (1.2, 21.95))]
    for s in (1, -1):
        a, b = (s*RM[0][0], RM[0][1]), (s*RM[1][0], RM[1][1]); doors(B, RM[0], RM[1], BD+.05, (.76,), .6, 1.5) if s > 0 else None; ports(B, RM[0], RM[1], 8.4, (.2, .46), .15) if s > 0 else None
        for z in (17.9, 19.0, 20.0): B.tube([(s*3.4, BD, z), (s*3.32, RF-.1, z)], .035, 7, 'grey')                              # the light posts her roof's wings stand on
        extinguisher(B, s*1.88, BD+.6, 18.95, s*pi/2); B.locker(s*2.1, BD, 18.2, .7, .5, .36, s*pi/2, 'grey'); [B.tube([(s*1.9, 7.4, z), (s*1.9, RF-.1, z)], .022, 5, 'grey') for z in (18.62, 18.7)]
    B.push(T(0, BD, 17.75) @ RY(pi)); B.door(-.6, .05, 0, 'z+', .62, 1.5); B.port(.4, 1.55, 0, 'z+', .15); B.port(1.1, 1.55, 0, 'z+', .15); B.box(.45, .5, .2, .8, .55, .09, .025, 'grey'); B.pop()
    # her roof: thin plate, its edge turned down, out over the wings on either side
    R_ = [(1.95, 17.15), (3.25, 17.25), (3.5, 17.55), (3.5, 19.75), (3.1, 20.25), (2.66, 20.34), (2.66, 21.28), (2.1, 22.1)]; k_ = lambda k, y: [(x*k, y, 19.7+(z-19.7)*k) for x, z in mirror(R_)]
    rings_(B, [k_(*q)[::-1] for q in ((.985, RF-.15), (1, RF-.12), (1, RF-.03), (.99, RF))]); B.prism([(x, z) for x, _, z in k_(.985, 0)], RF-.16, RF-.145, 'grey', top=False); B.tube(k_(1.002, RF-.075), .022, 5, 'grey', closed=True); [B.beam((-3.2, RF-.2, z), (3.2, RF-.2, z), .05, .1, 'grey') for z in (18.0, 19.2) if False]


def roof(out):
    """What stands on it: the open bridge's screen, the pen her rangefinder works in, her signalling lamps, glasses, voice pipes, whip aerials."""
    B = P('Upper_Bridge'); out.append(B); f = whole([(2.55, 20.3), (2.55, 21.22), (2.02, 21.98)]); shield(B, f, RF-.02, RF+.36, every=.8); plated(B, f, RF, RF+.32, .8); lines_on(B, f, RF+.34, h=.62, wires=2, every=.95)
    # her rangefinder's pen, its sides cut down aft, and the three metre instrument in it
    z0, z1, w = 18.55, 20.05, 1.32; o = [(-w, z0), (-w, z1-.2), (-w+.25, z1), (w-.25, z1), (w, z1-.2), (w, z0)]; h = 1.12; B.wall(o, RF-.02, RF+h, .035); B.tube([(x, RF+h, z) for x, z in o], .03, 6, 'grey'); [B.tube([(x*1.01, RF+v, 19.3+(z-19.3)*1.01) for x, z in o], .016, 4, 'grey') for v in (.04, .55)]; [B.beam((x, RF, z), (x, RF+h, z), .05, .05, 'grey') for x, z in o]
    for s in (1, -1): B.beam((s*(w+.02), RF+.05, z0+.1), (s*(w+.02), RF+h-.06, z1-.35), .05, .03, 'grey'); B.box(.06, .3, .34, s*(w+.06), RF+.62, 18.85, .015, 'grey')
    B.push(T(0, RF-.02, 19.2)); B.lathe([(.62, 0), (.62, .06), (.4, .1), (.28, .7), (.36, .78), (.36, .9), (0, .9)], ax='y', seg=28, mat='grey'); B.box(.9, .5, .62, 0, 1.12, -.02, .05, 'grey'); L_ = 3.2; B.lathe([(0, -L_/2), (.17, -L_/2), (.18, -L_/2+.05), (.18, -L_/2+.42), (.135, -L_/2+.48), (.135, L_/2-.48), (.18, L_/2-.42), (.18, L_/2-.05), (.17, L_/2), (0, L_/2)], 0, 1.4, .05, 'x', 20, 'grey'); [B.cube(.2, .16, .02, q*(L_/2-.24), 1.4, .235, 'glass') for q in (-1, 1)]; [B.ring(.145, .02, q*.75, 1.4, .05, 'x', 18, 5, 'dark') for q in (-1, 1)]; [B.handwheel(.13, q*.3, 1.05, -.42, ax='z', mat='dark', knob=True) for q in (-1, 1)]; [B.rod((q*.2, 1.36, -.12), (q*.2, 1.42, -.42), .035, 8, 'dark') for q in (-1, 1)]; B.pop()
    for s in (1, -1):
        x, z = s*1.45, 17.75; B.lathe([(.44, 0), (.44, .05), (.36, .1), (.26, .16), (.2, .34), (.2, .6), (.3, .68), (.3, .76), (0, .76)], x, RF-.01, z, 'y', 26, 'grey'); [B.beam((x+.2*math.cos(a), RF+.55, z+.2*math.sin(a)), (x+.36*math.cos(a), RF+.06, z+.36*math.sin(a)), .03, .05, 'grey') for a in [2*pi*k/6 for k in range(6)]]; LAMPS.append(('sl_jpn60', x, RF+.75, z, s))
        glasses(B, s*1.8, RF, 21.4, s*.8); glasses(B, s*2.2, RF, 20.75, s*1.4); voicepipes(B, s*.7, RF, 21.6, 0, 2, .9); B.tube([(s*1.98, RF, 21.75), (s*2.0, RF+2.4, 21.95)], .022, 6, 'grey'); B.lathe([(.04, 0), (.055, .05), (.04, .1), (.055, .15), (0, .2)], s*1.98, RF, 21.75, 'y', 8, 'dark')
        q = [(2.6, 20.2), (3.0, 20.15), (3.4, 19.7), (3.4, 17.6), (3.2, 17.32), (1.9, 17.22)]; lines_on(B, side(q, s), RF, h=.9, every=1.0); B.locker(s*2.4, RF, 19.2, .8, .5, .4, s*pi/2, 'grey'); glasses(B, s*2.95, RF, 19.4, s*1.5)
        with B.at(T(s*2.75, RF, 18.2) @ RY(s*1.2)): B.lathe([(.2, 0), (.2, .05), (.08, .1), (.07, .95), (.11, 1.0), (0, 1.02)], ax='y', seg=12, mat='grey'); B.box(.5, .1, .16, 0, 1.08, 0, .02, 'dark'); [B.lathe([(.06, 0), (.06, .28), (0, .28)], q_*.18, 1.18, -.12, 'z', 12, 'dark') for q_ in (-1, 1)]
    compass_stand(B, 0, RF, 21.2); lines_on(B, [(1.9, 17.22), (-1.9, 17.22)], RF, h=.9, every=1.0)


def compass_stand(p, x, y, z): p.lathe([(.24, 0), (.24, .05), (.13, .1), (.11, .8), (.2, .9), (.22, 1.05), (.17, 1.18), (0, 1.22)], x, y, z, 'y', 18, 'grey'); [p.lathe([(0, -.09), (.09, 0), (0, .09)], x+q*.27, y+.98, z, 'y', 10, 'dark') for q in (-1, 1)]


PB = [(1.05, 13.95), (1.6, 14.2), (1.6, 17.1)]


def shelter(out):
    """What trails aft of her bridge: the lookouts' platform on its struts, the pierced column her surface set's horns turn on, the lower house her forecastle runs aft over, ladders."""
    A = P('Shelter'); out.append(A); rng = random.Random(8)
    # the house on her main deck under the after end of her bridge
    q = [(2.0, 14.35), (2.2, 14.6), (2.2, ZB+.02)]; o = mirror(q); A.prism(o, lambda a, b: U(a, min(b, ZB-.05))-.05, FC(ZB)-.13, 'grey', top=False, bottom=False); deck_plate(A, mirror([(2.1, 14.15), (2.75, 14.5), (2.95, 16.0), (4.3, 17.0), (4.36, ZB+.03)]), FC(ZB)-.03, .1, 'grey'); A.tube([(x*1.003, U(x, min(z, ZB-.05))+.04, z) for x, z in o[1:-1]], .03, 5, 'grey') if False else None
    doors(A, q[1], q[2], U(2.2, 16)+.08, (.72,), .6, 1.4); ports(A, q[1], q[2], 3.6, (.2, .42), .13); A.push(T(0, U(0, 14.35)+.08, 14.35) @ RY(pi)); A.door(-.8, 0, 0, 'z+', .6, 1.4); A.port(.5, 1.2, 0, 'z+', .13); A.pop()
    deck_plate(A, mirror(PB), AF, .08, 'deck'); [A.beam((-1.55, AF-.14, z), (1.55, AF-.14, z), .06, .14, 'grey') for z in (14.5, 15.7, 16.8)]
    for s in (1, -1):
        w = side([(.02, 13.9)]+PB, s); lines_on(A, w, AF, h=1.0, every=.95); V = []; n = 36           # canvas laced along her rail
        for i in range(n+1):
            z = lerp(14.25, 17.05, i/n); d = .022*math.sin(i*1.05)+.016*math.sin(i*2.3+1); g = .04*abs(math.sin(i*pi/7))
            for v, e in ((AF+.02+g, .03), (AF+.2, .06+d), (AF+.48, .07-d), (AF+.74, .06+d*.8), (AF+.93, .035), (AF+1.02, .0), (AF+.95, -.05)): V.append((s*(1.6+e), v, z))
        A.add(V, [g if s < 0 else g[::-1] for g in [(i*7+j, i*7+j+1, (i+1)*7+j+1, (i+1)*7+j) for i in range(n) for j in range(6)]], 'canvas'); A.add([(x-s*.012, v, z) for x, v, z in V], [g if s > 0 else g[::-1] for g in [(i*7+j, i*7+j+1, (i+1)*7+j+1, (i+1)*7+j) for i in range(n) for j in range(6)]], 'canvas')
        for z in (14.4, 16.9): A.tube([(s*1.48, BD-.05, z), (s*1.48, AF-.1, z)], .06, 8, 'grey'); A.lathe([(.14, 0), (.14, .03), (.08, .08)], s*1.48, BD-.0, z, 'y', 10, 'grey')
        A.rod((s*1.48, BD+.05, 14.4), (s*1.48, AF-.2, 16.9), .025, 5, 'grey'); A.rod((s*1.48, BD+.05, 16.9), (s*1.48, AF-.2, 14.4), .025, 5, 'grey')
        lines_on(A, side([(1.6, 14.72), (1.98, 14.72), (2.2, 15.0), (2.25, 17.0), (2.3, 17.25)], s), BD+.01, h=.92, every=1.0); A.locker(s*1.9, BD, 15.8, .9, .7, .36, -s*pi/2, 'grey'); glasses(A, s*1.25, AF, 16.6, s*1.7); glasses(A, s*1.2, AF, 15.2, s*2.1)
        A.box(.34, .8, 1.3, s*1.0, BD+.42, 16.35, .03, 'grey'); [A.cube(.02, .15, .15, s*1.18, BD+.2+.19*j, 15.9+.19*k, 'dark') for j in range(3) for k in range(6)]        # her flag lockers, a pigeonhole to a flag
        x0 = s*3.0; ladderway(A, x0, 14.2, U(3, 14.2)+.02, 15.75, FC(ZB)-.02, .52); A.rungs(s*1.61, BD+.2, AF, 15.6, 'x+' if s > 0 else 'x-', .36, .32, .1)
        for x, z in ((2.62, 14.62), (4.1, 17.0)): v = U(x, z); A.tube([(s*x, v, z), (s*x, FC(ZB)-.12, z)], .05, 7, 'grey')
        q3 = [(2.0, 14.22), (2.7, 14.55), (2.9, 16.05), (4.24, 17.05)]; lines_on(A, side(q3[2:], s), FC(ZB)-.02, h=.9, every=1.1)
    # the column: four corners of plate, pierced down every face, its turning head
    z, h0, h1, w = 14.72, AF, 11.0, .43
    A.lathe([(.62, 0), (.62, .05), (.5, .1), (.36, .55), (.36, .7)], 0, BD-.02, z, 'y', 28, 'grey'); A.lathe([(.36, BD+.6), (.36, AF-.6), (.56, AF-.1), (.56, AF+.0)], 0, 0, z, 'y', 28, 'grey')
    A.box(2*w, h1-h0+.1, 2*w, 0, (h0+h1)/2-.03, z, .05, 'grey'); [A.box(2*w+.1, .06, 2*w+.1, 0, v, z, .02, 'grey') for v in (h0+.06, h0+.95, h0+1.8, h1-.05)]; [A.tube([(a*(w+.005), h0, z+b*(w+.005)), (a*(w+.005), h1, z+b*(w+.005))], .04, 6, 'grey') for a in (-1, 1) for b in (-1, 1)]
    for a in range(4):
        A.push(T(0, 0, z) @ RY(a*pi/2))
        for k in range(8):
            for q_ in (-1, 1): v = h0+.24+.31*k; A.lathe([(.088, 0), (.1, .016), (.112, .0)], q_*.21, v, w+.002, 'z', 14, 'grey'); A.lathe([(.088, .006), (0, .006)], q_*.21, v, w+.002, 'z', 12, 'black')
        A.pop()
    A.lathe([(.5, 0), (.5, .06), (.44, .1), (.44, .16), (0, .16)], 0, h1, z, 'y', 28, 'grey'); horns22(A, 0, h1+.12, z); A.push(T(0, 0, z) @ RY(pi)); A.rungs(0, AF+.1, h1, w+.03, 'z+', .3, .32, .09); A.pop()


def foremast(out):
    """Her foremast: three legs with a flat stage between them at every bay, its corners bent out of the bar; the lookout's drum hung before its head, two yards, the pole."""
    M_ = P('Foremast'); out.append(M_); top = (0, 16.3, 11.72); y0 = MY(11.2); legs = [((1.25, U(1.2, 11.1), 11.1), (.13, 16.0, 11.62)), ((-1.25, U(1.2, 11.1), 11.1), (-.13, 16.0, 11.62)), ((0, U(0, 13.55), 13.55), (0, 16.0, 11.95))]; at = lambda i, y: tuple(lerp(legs[i][0][k], legs[i][1][k], (y-legs[i][0][1])/(legs[i][1][1]-legs[i][0][1])) for k in range(3))
    for a, b in legs: M_.tube([a, b], .105, 12, 'grey'); M_.lathe([(.24, 0), (.24, .05), (.13, .14)], a[0], a[1]-.02, a[2], 'y', 14, 'grey')
    for v in (4.35, 9.0, 10.55, 12.2, 13.9):
        for i, j in ((0, 1), (0, 2), (1, 2)):
            a, b = Vector(at(i, v)), Vector(at(j, v)); d = b-a; l = d.length; e = min(.22, .3*l)/l; k = Vector((0, .26, 0)); M_.tube([tuple(a-k*1.0+d*.0), tuple(a+d*e*.35-k*.32), tuple(a+d*e), tuple(b-d*e), tuple(b-d*e*.35-k*.32), tuple(b-k)], .048, 8, 'grey')
        [M_.lathe([(.12, -.08), (.135, -.06), (.135, .06), (.12, .08)], *at(i, v-.24), 'y', 12, 'grey') for i in range(3)]
    v = 12.24; M_.add([at(0, v), at(1, v), at(2, v), tuple(Vector(at(0, v))-Vector((0, .05, 0))), tuple(Vector(at(1, v))-Vector((0, .05, 0))), tuple(Vector(at(2, v))-Vector((0, .05, 0)))], [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], 'grey')
    us.pole(M_, (0, 15.2, 11.7), (0, 19.4, 11.5), table([(15, .13), (17, .1), (19.4, .045)]), 14); M_.lathe([(0, 15.6), (.24, 15.6), (.3, 15.66), (.3, 16.06), (.2, 16.12), (0, 16.12)], 0, 0, 11.72, 'y', 20, 'grey')
    z = 12.52; M_.lathe([(0, 14.14), (.18, 14.16), (.4, 14.3), (.47, 14.36), (.5, 15.55), (.47, 15.62), (.42, 15.6), (.4, 14.45), (0, 14.45)], 0, 0, z, 'y', 32, 'grey'); [M_.ring(r, .02, 0, y, z, 'y', 32, 5, 'grey') for y, r in ((14.42, .48), (14.95, .49), (15.52, .505))]; [M_.beam((q*.12, y, 11.85), (q*.12, y, z-.4), .05, .07, 'grey') for q in (-1, 1) for y in (14.35, 15.4)]; [M_.beam((.49*math.sin(a), 14.42, z+.49*math.cos(a)), (.505*math.sin(a), 15.52, z+.505*math.cos(a)), .04, .012, 'grey') for a in [2*pi*k/10 for k in range(10)]]; glasses(M_, 0, 14.45, z+.02, 0, .07)
    for y, zz, hy, r in ((13.9, 11.62, 3.1, .055), (16.75, 11.6, 1.7, .045)):
        us.yard_on(M_, y, zz-.12, hy, r, (.35, .6, .85)); [M_.rod((q*hy*.7, y, zz-.12), (0, y+1.0, zz), .011, 4, 'rail') for q in (-1, 1)]; [M_.lathe([(.02, 0), (.05, -.05), (.05, -.16), (0, -.2)], q*hy*t, y-.05, zz-.12, 'y', 8, 'dark') for q in (-1, 1) for t in (.4, .55, .7, .96)]
    for y, i in ((10.0, 2), (9.45, 2), (11.4, 0), (11.4, 1)): p = at(i, y); e = .2; M_.box(.16, .22, .16, p[0]*1.0+(math.copysign(e, p[0]) if i < 2 else 0), y, p[2]+(e if i == 2 else 0), .02, 'dark'); M_.lathe([(.07, 0), (.085, .04), (.085, .16), (.05, .2), (0, .21)], p[0]+(math.copysign(e, p[0]) if i < 2 else 0), y+.1, p[2]+(e if i == 2 else 0), 'y', 12, 'brass')   # her steaming lamps in their brackets down the legs
    y = 16.75; M_.lathe([(.08, 0), (.1, .05), (.1, .18), (.05, .24), (0, .25)], -.9, y+.04, 11.48, 'y', 12, 'brass'); M_.lathe([(.02, 0), (.02, .36)], 1.0, y+.04, 11.48, 'y', 6, 'grey'); [M_.lathe([(.0, 0), (.045, .02), (.045, .06), (0, .08)], 1.0+.12*math.cos(a), y+.38, 11.48+.12*math.sin(a), 'y', 8, 'dark') for a in (0, 2.1, 4.2)]; M_.lathe([(.05, 0), (.05, .08), (.1, .13), (.08, .26), (0, .26)], 0, 19.38, 11.5, 'y', 10, 'grey')
    v = y0+.5
    while v < 15.9: q = at(0, v); M_.tube([(q[0]+.02, v, q[2]-.1), (q[0]+.02, v, q[2]-.24), (q[0]-.24, v, q[2]-.24), (q[0]-.24, v, q[2]-.02)] if False else [(q[0]-.13, v, q[2]-.08), (q[0]-.13, v, q[2]-.21), (q[0]+.13, v, q[2]-.21), (q[0]+.13, v, q[2]-.08)], .011, 4, 'rail'); v += .33
    M_.tube([(0, 16.3, 11.55), (0, 17.0, 8.9)], .028, 7, 'grey'); M_.rod((0, 18.8, 11.5), (0, 17.0, 9.0), .01, 4, 'rail')
    # the skids across her between her mast and her bridge, that her dinghies lie on
    S = 6.45
    for z in (11.1, 13.05): M_.beam((-3.75, S, z), (3.75, S, z), .12, .16, 'grey'); [(M_.tube([(s*3.2, U(3.2, z)-.02, z), (s*3.2, S-.45, z), (s*3.32, S-.18, z), (s*3.6, S-.07, z)], .065, 9, 'grey'), M_.tube([(s*3.2, S-.6, z), (s*3.05, S-.2, z), (s*2.7, S-.07, z)], .045, 7, 'grey'), M_.lathe([(.16, 0), (.16, .04), (.08, .1)], s*3.2, U(3.2, z)-.02, z, 'y', 12, 'grey')) for s in (1, -1)]
    for s in (1, -1): M_.beam((s*3.2, S, 11.1), (s*2.2, S, 14.9), .1, .14, 'grey') if False else M_.beam((s*2.05, S, 10.95), (s*2.05, S, 14.9), .1, .14, 'grey'); M_.beam((s*3.45, S, 10.95), (s*3.45, S, 13.2), .1, .14, 'grey'); M_.tube([(s*3.2, 4.4, 11.1), (s*3.2, 4.4, 13.05)], .035, 6, 'grey')


# ---- her funnels and the casings under them ---------------------------------------------------------------------------------------------------------
HA_ = [(1.55, 5.05), (1.85, 5.35), (1.85, 10.4), (1.6, 10.7)]


def fore_house(out):
    A = P('Fore_House'); out.append(A); o = mirror(HA_); A.prism(o, lambda a, b: U(a, b)-.05, H1T-.05, 'grey', top=False, bottom=False); deck_plate(A, lip(o), H1T, .08, 'grey'); A.tube([(x*1.003, U(x, z)+.04, z) for x, z in o], .03, 5, 'grey', closed=True); rng = random.Random(4)
    doors(A, HA_[1], HA_[2], U(1.85, 8)+.06, (.88,), .56, 1.25); ports(A, HA_[1], HA_[2], 3.45, (.12, .36, .62), .12); wall_gear(A, HA_[1], HA_[2], U(1.85, 8)+.08, H1T-.1, [(.88, .08), (.12, .04), (.36, .04), (.62, .04)], rng); A.push(T(0, U(0, 5.05)+.06, 5.05) @ RY(pi)); A.door(-.7, 0, 0, 'z+', .56, 1.25); A.box(.6, .5, .2, .5, .6, .09, .025, 'grey'); A.pop()
    for s in (1, -1):
        for z in (9.95, 10.25): cowl(A, s*(1.35 if z < 10 else .75), H1T, z-.05, pi, .2, 1.45)
        lines_on(A, side([(1.0, 5.1), (1.5, 5.12), (1.78, 5.4), (1.78, 6.0)], s), H1T, h=.85, every=1.0); A.rungs(s*1.86, U(1.85, 6)+.2, H1T, 6.1, 'x+' if s > 0 else 'x-', .34, .3, .09); mushroom(A, s*1.35, H1T, 8.9, .2, .55); mushroom(A, s*1.3, H1T, 5.8, .2, .55); hosereel(A, s*2.5, U(2.5, 9.6), 9.6, s*pi/2, .28, .42); A.locker(s*2.35, U(2.3, 11.6), 11.8, .9, .55, .4, s*pi/2, 'grey')
        x, z, _ = AG1[2]; A.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(A, s*(x-1.0), U(x-1, z)-.01, z-.6, .7, .55, .4, s*pi/2); x, z, _ = AG1[1]; A.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey')
    # the after funnel's casing, and the big cowl that feeds the engines abaft it
    q = [(1.45, -15.6), (1.75, -15.3), (1.75, -9.6), (1.5, -9.3)]; h = 3.0; o = mirror(q); A.prism(o, lambda a, b: U(a, b)-.05, h-.05, 'grey', top=False, bottom=False); deck_plate(A, lip(o), h, .08, 'grey'); A.tube([(x*1.003, U(x, z)+.04, z) for x, z in o], .03, 5, 'grey', closed=True)
    for s in (1, -1): [A.box(.05, .3, .8, s*1.77, 2.72, z, .012, 'grey') for z in (-14.6, -13.2, -10.6)]; [A.cube(.02, .02, .7, s*1.805, 2.62+.07*k, z, 'dark') for z in (-14.6, -13.2, -10.6) for k in range(4)]; mushroom(A, s*1.2, h, -15.1, .22, .5); mushroom(A, s*1.25, h, -13.0, .2, .5); mushroom(A, s*1.3, h, -9.7, .2, .5); hatch(A, s*1.1, h-.02, -14.1, .55, .8)
    big_cowl(A, 0, h, -13.7)


def big_cowl(p, x, y, z, r=.62):
    """Her engine rooms' great cowl: a trunk that swells over into a quarter of a ball, its mouth aft."""
    G = []; N = 24
    for a, k, c in ((0, .8, 0), (0, .86, .4), (.2, .93, .64), (.5, 1.0, .9), (.85, 1.07, 1.1), (1.15, 1.13, 1.18), (1.34, 1.18, 1.2)):
        zc, yc = -.75*(1-math.cos(a)), c; u = (0, math.sin(a), math.cos(a)); G.append([(x+r*k*math.cos(t), y+yc+r*k*math.sin(t)*math.sin(a), z+zc*1.0-.0+r*k*math.sin(t)*math.cos(a)) for t in [2*pi*i/N for i in range(N)]])
    V = [q for g in G for q in g]; F = [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(len(G)-1) for i in range(N)]; p.add(V, [f[::-1] for f in F], 'grey'); p.tube(G[-1], .035, 6, 'grey', closed=True); [p.tube(g, .012, 4, 'grey', closed=True) for g in G[1:-1:2]]
    c = [sum(q[k] for q in G[-1])/N for k in range(3)]; I = [tuple(lerp(q[k], c[k], .06)+(0, 0, .12)[k] for k in range(3)) for q in G[-1]]; p.add(G[-1]+I, [(i, (i+1) % N, N+(i+1) % N, N+i) for i in range(N)], 'grey'); p.add(I, [tuple(range(N))], 'black'); p.add(I, [tuple(range(N))[::-1]], 'black'); [p.rod(I[i], I[(N//2-i) % N], .012, 4, 'rail') for i in (2, 4, 20, 22)]; p.lathe([(r*.98, 0), (r*.98, .06), (r*.8, .1)], x, y-.02, z, 'y', 26, 'grey')


def one_funnel(A, z0, z1, yb, yt, first):
    """One of her two funnels: a tall narrow oval raked aft, its head cut on a slope under a black cap, hoops, steam pipes, rungs, the wires' eyes."""
    N = 48; base = oval(1, 1, N, .2); W, Lh = .72, .86; sl = .24; bl = 1.0; c = lambda y: lerp(z0, z1, (y-yb)/(yt-yb)); s_ = lambda y: sl*max(0, min(1, (y-yb-1.5)/(yt-yb-2.5)))
    ring = lambda y, k=1.0, e=0.0: [(x*(W*k+e), y+s_(y)*q, c(y)+q*(Lh*k+e)) for x, q in base]; ys = [lerp(yb, yt-bl, i/5) for i in range(6)]
    A.loft([ring(yb-.06, 1.1), ring(yb+.05, 1.08), ring(yb+.12)]+[ring(y) for y in ys[1:]], 'grey', caps=False); A.loft([ring(yt-bl), ring(yt-bl, 1.02), ring(yt-.12, 1.02), ring(yt-.08, 1.07), ring(yt, 1.07), ring(yt+.02, 1.0), ring(yt-.1, .93), ring(yt-1.0, .91)], 'black', caps=False); q = ring(yt-1.0, .92); A.add(q, [tuple(range(N))[::-1]], 'black'); A.add(q, [tuple(range(N))], 'black')
    A.tube(ring(yt-bl, 1.02, .01), .026, 5, 'grey', closed=True); [A.tube(ring(v, 1, .008), .02, 5, 'grey', closed=True) for v in ys[1:-1]]; A.tube(ring(yt-.55, 1.02, .01), .016, 4, 'black', closed=True)
    for i in range(0, N, 6): p = [ring(v, 1, .004)[i] for v in ys]; [A.beam(a, b, .045, .012, 'grey') for a, b in zip(p, p[1:])]
    cz = c(yt)
    for e in [lerp(-.8, .8, i/6) for i in range(7)]: x = W*max(0, 1-abs(e)**2.2)**(1/2.2)*.93; A.beam((-x, yt-.16+sl*e, cz+e*Lh), (x, yt-.16+sl*e, cz+e*Lh), .03, .09, 'black')
    for u in (-.4, .4): x = Lh*max(0, 1-abs(u)**2.2)**(1/2.2)*.92; A.beam((u*W, yt-.16-sl*x/Lh, cz-x), (u*W, yt-.16+sl*x/Lh, cz+x), .03, .09, 'black')
    for t, rr, tp, mat, far in ((.5, .075, yt+.35, 'grey', .34), (-.5, .06, yt-.2, 'grey', .34), (2.55, .06, yt-.5, 'grey', .05), (-2.55, .075, yt+.1, 'grey', .05), (1.75, .05, yt-1.6, 'grey', .05)):
        i = min(range(N), key=lambda i: abs((math.atan2(base[i][0], base[i][1])-t+pi) % (2*pi)-pi)); nx, nz = (0, 1) if far > .1 else (math.sin(t), math.cos(t)); g = lambda v: (lambda p: (p[0]+nx*(rr+far), v, p[2]+nz*(rr+far)))(ring(min(v, yt-.05))[i]); A.tube([g(v) for v in [lerp(yb+.02, tp, k/8) for k in range(9)]], rr, 9, 'grey'); A.ring(rr+.01, .018, *g(tp), 'y', 10, 4, mat)
        for v in (lerp(yb, yt, .35), lerp(yb, yt, .72)): a = g(v); b = ring(v)[i]; A.beam(a, b, .05, .05, 'grey'); A.ring(rr+.012, .018, *a, 'y', 10, 4, 'grey')
        A.lathe([(rr+.07, 0), (rr+.07, .04), (rr, .08)], *g(yb+.0), 'y', 12, 'grey')
    v = yb+.4; k = min(range(N), key=lambda i: abs(base[i][0]-.0)+(9 if base[i][1] > 0 else 0))
    while v < yt-.1: p = ring(v)[k]; A.tube([(p[0]-.16, v, p[2]+.02), (p[0]-.16, v, p[2]-.13), (p[0]+.16, v, p[2]-.13), (p[0]+.16, v, p[2]+.02)], .012, 4, 'rail'); v += .33
    for q in (-1, 1): A.push(T(q*(W+.0), yb+.75, c(yb+.75)) @ RY(q*pi/2)); A.box(.55, .7, .05, 0, 0, 0, .02, 'grey'); [A.cube(.46, .025, .04, 0, -.24+.12*k_, .035, 'dark') for k_ in range(5)]; A.pop(); A.lathe([(.04, -.03), (.04, .06), (0, .06)], q*(W+.01), yt-bl-.12, c(yt-bl-.12), 'x' if q > 0 else '-x', 8, 'dark')
    return ring, c


def funnels(out):
    A = P('Funnel'); out.append(A); ring, c = one_funnel(A, 7.55, 6.85, H1T, 8.55, True); one_funnel(A, -11.2, -11.85, 3.0, 8.65, False)
    # the waste pipe out of her bridge: over to the fore funnel, up the front of it, into the pair of silencers across its mouth
    r = .13; q = [(-.35, 5.0, 14.6), (-.35, 5.1, 13.9), (-.3, 5.55, 11.6), (-.15, 6.05, 9.15), (0, 6.3, 8.4), (0, 6.75, 8.15), (0, 8.4, 7.98), (0, 9.05, 7.9)]; A.tube(q, r, 12, 'grey'); [A.ring(r+.02, .022, *p, 'z', 14, 5, 'grey') for p in (q[0], q[2], q[3])]; [A.box(.34, .05, .34, 0, v, lerp(8.15, 7.98, (v-6.75)/1.65)-.12, .01, 'grey') for v in (7.0, 8.0)]
    a = (0, 9.12, 7.2); A.tube([(0, 9.05, 7.9), (0, 9.12, 7.75), (0, 9.12, 6.3)], r*.9, 12, 'grey'); [A.lathe([(.17, -.38), (.19, -.36), (.19, .36), (.15, .38), (.15, .22), (0, .22)], 0, 9.14, z, 'y', 16, 'grey') for z in (7.62, 6.22)]; A.rod((0, 9.0, 6.6), (0, 8.4, 6.45), .03, 6, 'grey')
    A.beam((-.3, 5.42, 12.4), (-.3, 4.3, 12.4), .0 or .05, .05, 'grey') if False else None; A.tube([(.35, 5.0, 14.6), (.4, 4.95, 14.1), (.45, 4.7, 11.4), (.45, 4.3, 10.6), (.45, H1T, 10.55)], .06, 9, 'grey')


# ---- her waist -------------------------------------------------------------------------------------------------------------------------------
def waist(out):
    """Her open deck amidships: her tubes' table, the rails the torpedoes are run along, ventilators, hatches, reels."""
    A = P('Waist'); out.append(A)
    for z in [lerp(-37.2, ZB-.6, i/28) for i in range(29)]: w = ME(z)-.18; A.tube([(x, U(x, z)+.004, z) for x in [lerp(-w, w, k/8) for k in range(9)]], .012, 4, 'brass')
    for s in (1, -1): A.tube([(s*(ME(z)-.18), U(ME(z)-.18, z)+.004, z) for z in [lerp(-37.2, ZB-.1, i/28) for i in range(29)]], .012, 4, 'brass')
    v = U(0, T1); A.lathe([(1.62, v-.3), (1.62, v+.04), (1.55, v+.1), (0, v+.1)], 0, 0, T1, 'y', 48, 'grey'); A.tube([(2.9*math.sin(a), U(2.9*math.sin(a), T1+2.9*math.cos(a))+.02, T1+2.9*math.cos(a)) for a in [2*pi*k/48 for k in range(48)]], .03, 5, 'dark', closed=True)
    for s in (1, -1):
        for x in (3.5, 3.82): A.tube([(s*x, U(x, z)+.03, z) for z in [lerp(-14.0, 9.0, i/16) for i in range(17)]], .022, 4, 'dark')
        for x, z, r, h in ((2.7, 8.4, .22, .7), (2.5, -8.6, .22, .65), (2.6, -12.4, .24, .7), (2.4, -16.2, .22, .65)): mushroom(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((2.9, 7.0, .6, .85), (2.7, -10.4, .62, .9), (3.0, 4.6, .55, .75), (2.8, -17.6, .6, .8)): hatch(A, s*x, U(x, z), z, w, l) if abs(z-T1) > 4.9 or z > 9 else None
        hosereel(A, s*2.45, U(2.4, -14.6), -14.6, s*pi/2, .28, .42); valve(A, s*2.6, U(2.6, 10.6)+.45, 10.6, 0, .09, .07, .45); x, z, _ = AG1[3]; A.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(A, s*(x-.95), U(x-1, z)-.01, z+1.0, .7, .55, .4, s*pi/2)
        # the small derrick at her side that swings her torpedoes in
        x, z = s*3.95, -9.2; v = U(3.95, z); A.lathe([(.24, 0), (.24, .06), (.13, .14), (.12, 1.1), (.15, 1.14), (.15, 1.26), (0, 1.26)], x, v, z, 'y', 16, 'grey'); A.tube([(x, v+1.2, z), (x, v+2.0, z), (x, v+2.45, z+.25), (x, v+2.6, z+.8)], .065, 9, 'grey'); A.lathe([(.09, -.03), (.09, .03), (0, .03)], x, v+2.55, z+.84, 'x', 14, 'dark'); A.rod((x, v+2.5, z+.9), (x, v+1.2, z+.3), .01, 4, 'rail')
        for z in (9.4, -9.9, -17.0): e = ME(z); chock(A, s*(e-.15), U(e-.1, z), z, 0, .62, .26)
        for z in (12.0, -11.4, -19.2): e = ME(z); bitt(A, s*(e-.42), U(e-.4, z), z, 0, .1, .37, .5)
    K_.lines(A, fr(ZB-3.0), fr(5.0), 1.25, h=.9); K_.lines(A, fr(-4.9), fr(-31.0), 1.25, h=.9)


def platform(out):
    """The platform between her tubes and her after funnel, her pair of triples staggered on it: girders, posts, a screen of plate."""
    A = P('Gun_Platform'); out.append(A); q = [(1.6, -8.35), (2.75, -8.3), (3.3, -7.75), (3.35, -4.6), (3.0, -4.05), (1.2, -3.8), (.4, -3.8)]; deck_plate(A, mirror(q), PL, .08); [A.beam((-3.1, PL-.16, z), (3.1, PL-.16, z), .07, .17, 'grey') for z in (-7.9, -6.2, -5.0)]; [A.beam((s*x, PL-.15, -8.2), (s*x, PL-.15, -4.0), .07, .15, 'grey') for s in (1, -1) for x in (1.3, 2.75)]
    hs = [(1.0, -8.0), (1.25, -7.75), (1.25, -5.3), (1.0, -5.05)]; o = mirror(hs); A.prism(o, lambda a, b: U(a, b)-.05, PL-.08, 'grey', top=False, bottom=False); A.tube([(x*1.003, U(x, z)+.04, z) for x, z in o], .03, 5, 'grey', closed=True); doors(A, hs[1], hs[2], U(1.2, -6.5)+.06, (.3,), .58, 1.4); ports(A, hs[1], hs[2], 3.75, (.68, .88), .12)
    for s in (1, -1):
        f = side(q[1:6], s); shield(A, f, PL-.22, PL+.62, every=.85); plated(A, f, PL-.18, PL+.56, 1.0)
        for x, z in ((2.85, -7.7), (2.85, -5.05)): v = U(x, z); A.tube([(s*x, v-.02, z), (s*x, PL-.2, z)], .085, 9, 'grey'); A.lathe([(.18, 0), (.18, .04), (.1, .12)], s*x, v, z, 'y', 12, 'grey'); [A.side([(z+e*.08, PL-.24), (z+e*.5, PL-.24), (z+e*.08, PL-.75)], .03, s*x, mat='grey') for e in (-1, 1)]
        A.rod((s*2.85, U(2.8, -7.7)+.2, -7.7), (s*2.85, PL-.35, -5.05), .026, 6, 'grey'); A.rod((s*2.85, U(2.8, -5)+.2, -5.05), (s*2.85, PL-.35, -7.7), .026, 6, 'grey'); x, _, z, _ = A3[1 if s > 0 else 2]; A.lathe([(.95, 0), (.95, .05), (.88, .07)], x, PL-.02, z, 'y', 30, 'grey')
        for x, z, a in ((2.7, -4.6 if s > 0 else -7.6, s*1.2), (.9, -8.0, 0), (.8, -4.2, 0)): A.locker(s*x, PL, z, .62, .58, .34, a, 'grey')
        A.rungs(s*3.38, U(3.3, -6.3)+.2, PL+.3, -6.35, 'x+' if s > 0 else 'x-', .34, .32, .1); lines_on(A, side([(.0, -8.32), (1.6, -8.32), (2.6, -8.28)], s), PL, h=.9, every=1.1); lines_on(A, side([(2.9, -4.02), (1.2, -3.84), (.0, -3.84)], s), PL, h=.6, wires=2, every=1.1)
    sight95(A, 0, PL, -6.1, pi)


# ---- the platform abaft her funnels: her searchlight --------------------------------------------------------------------------------------------
def lamp_tower(out):
    A = P('Lamp_Tower'); out.append(A); z = -17.75; hs = [(.85, -18.5), (1.05, -18.3), (1.05, -17.1), (.85, -16.9)]; o = mirror(hs); A.prism(o, lambda a, b: U(a, b)-.05, LT-.08, 'grey', top=False, bottom=False); [A.tube([(x*1.004, v, q) for x, q in o], .025, 5, 'grey', closed=True) for v in (U(1, z)+.04, 3.9)]; doors(A, hs[1], hs[2], U(1, z)+.06, (.5,), .56, 1.35); wall_gear(A, hs[1], hs[2], U(1, z)+.1, LT-.7, [(.5, .3)], random.Random(9))
    q = [(1.0, -19.0), (1.55, -18.75), (1.75, -18.3), (1.75, -17.0), (1.45, -16.4), (.9, -16.2), (.3, -16.15)]; deck_plate(A, mirror(q), LT, .08); [A.beam((-1.6, LT-.15, e), (1.6, LT-.15, e), .06, .15, 'grey') for e in (-18.3, -17.1)]
    for s in (1, -1): f = side(q, s); shield(A, f, LT-.07, LT+.8, every=.75); plated(A, f, LT-.03, LT+.74, .9); [A.beam((s*1.03, 3.7, e), (s*1.65, LT-.12, e), .06, .1, 'grey') for e in (-18.2, -17.2)]; A.beam((s*.5, 3.6, -16.92), (s*.5, LT-.1, -16.25), .06, .1, 'grey'); A.rungs(s*1.06, U(1, z)+.2, LT+.0, -17.0, 'x+' if s > 0 else 'x-', .3, .32, .1) if s < 0 else None; A.locker(s*1.35, LT, -18.4, .55, .5, .3, s*pi/2, 'grey'); glasses(A, s*1.3, LT, -16.75, s*1.0)
    lines_on(A, [(.95, -18.98), (-.95, -18.98)], LT, h=.8, every=1.0); A.lathe([(.62, 0), (.62, .06), (.5, .1), (.42, .3), (.52, .36), (.52, .44), (0, .44)], 0, LT-.01, z, 'y', 28, 'grey'); LAMPS.append(('sl_jpn110', 0, LT+.43, z, 1))


def mainmast(out):
    """Her mainmast: a tripod over the end of her after house, its short yard on struts, the air set's ladder up it."""
    M_ = P('Mainmast'); out.append(M_); H = 12.1; b = U(0, -20); legs = [((0, H3T, -20.75), (0, H, -20.05)), ((.95, U(1, -19.35), -19.35), (.1, H, -19.8)), ((-.95, U(1, -19.35), -19.35), (-.1, H, -19.8))]; at = lambda i, v: tuple(lerp(legs[i][0][k], legs[i][1][k], (v-legs[i][0][1])/(H-legs[i][0][1])) for k in range(3))
    for a, c in legs: M_.tube([a, c], .075, 10, 'grey'); M_.lathe([(.18, 0), (.18, .05), (.09, .12)], a[0], a[1]-.02, a[2], 'y', 12, 'grey')
    for v in (6.9, 8.85, 10.6): [M_.rod(at(i, v), at(j, v), .032, 6, 'grey') for i, j in ((0, 1), (0, 2), (1, 2))]; [M_.lathe([(.09, -.05), (.105, -.03), (.105, .03), (.09, .05)], *at(i, v), 'y', 10, 'grey') for i in range(3)]
    for v0, v1 in ((5.0, 6.9), (6.9, 8.85)): [(M_.rod(at(i, v0), at(j, v1), .02, 5, 'grey'), M_.rod(at(j, v0), at(i, v1), .02, 5, 'grey')) for i, j in ((1, 2),)]
    z = -19.92; us.pole(M_, (0, 11.0, z), (0, 14.6, z-.08), table([(11, .1), (13, .075), (14.6, .04)]), 12); us.yard_on(M_, 11.7, z-.1, 2.0, .045, (.4, .7, .92)); [M_.rod((q*1.2, 11.7, z-.1), (0, 10.95, z), .025, 5, 'grey') for q in (-1, 1)]; [M_.rod((q*1.4, 11.7, z-.1), (0, 13.2, z-.05), .011, 4, 'rail') for q in (-1, 1)]; [M_.lathe([(.02, 0), (.045, -.05), (.045, -.14), (0, -.18)], q*t, 11.66, z-.1, 'y', 8, 'dark') for q in (-1, 1) for t in (.8, 1.4, 1.9)]
    ladder13(M_, 0, 7.2, -18.6, 3.6, .95, 0); M_.beam((0, 7.5, at(1, 7.5)[2]), (0, 7.5, -18.6), .05, .07, 'grey'); M_.rod(at(1, 7.5), at(2, 7.5), .03, 6, 'grey'); M_.beam((0, 10.5, at(1, 10.5)[2]), (0, 10.5, -18.6), .05, .07, 'grey'); M_.rod(at(1, 10.5), at(2, 10.5), .03, 6, 'grey')
    v = H3T+.4
    while v < H-.2: q = at(0, v); M_.tube([(-.13, v, q[2]-.06), (-.13, v, q[2]-.18), (.13, v, q[2]-.18), (.13, v, q[2]-.06)], .011, 4, 'rail'); v += .33
    M_.tube([(0, 11.2, z-.1), (0, 12.4, z-2.5)], .03, 7, 'grey'); M_.rod((0, 13.6, z-.06), (0, 12.4, z-2.4), .01, 4, 'rail'); [M_.lathe([(.07, 0), (.085, .04), (.085, .16), (.05, .2), (0, .21)], 0, y, at(0, y)[2]-.3, 'y', 12, 'brass') for y in (9.9, 9.1)]; [M_.beam((0, y-.02, at(0, y)[2]), (0, y-.02, at(0, y)[2]-.42), .16, .03, 'grey') for y in (9.9, 9.1)]; M_.lathe([(.05, 0), (.05, .06), (0, .1)], 0, 14.58, z-.08, 'y', 8, 'grey')


# ---- her after house, the platform of her after triple ------------------------------------------------------------------------------------------
HC = [(1.7, -26.0), (2.05, -25.65), (2.05, -20.6), (1.7, -20.25)]


def after_house(out):
    A = P('After_House'); out.append(A); o = mirror(HC); A.prism(o, lambda a, b: U(a, b)-.05, H3T-.05, 'grey', top=False, bottom=False); deck_plate(A, lip(o), H3T, .08, 'grey'); A.tube([(x*1.003, U(x, z)+.04, z) for x, z in o], .03, 5, 'grey', closed=True); rng = random.Random(12)
    doors(A, HC[1], HC[2], U(2, -23)+.06, (.12, .82), .6, 1.45); ports(A, HC[1], HC[2], 3.72, (.3, .45, .6), .13); wall_gear(A, HC[1], HC[2], U(2, -23)+.1, H3T-.1, [(.12, .08), (.82, .08), (.3, .04), (.45, .04), (.6, .04)], rng); A.push(T(0, U(0, -26)+.06, -26.0) @ RY(pi)); A.door(-.8, 0, 0, 'z+', .6, 1.45); A.port(.35, 1.2, 0, 'z+', .13); A.port(1.05, 1.2, 0, 'z+', .13); A.pop()
    c = [(1.35, -24.6), (1.6, -24.35), (1.6, -21.4), (1.35, -21.15)]; A.prism(mirror(c), H3T-.02, AP-.08, 'grey', top=False, bottom=False); q = [(1.0, -25.05), (1.9, -24.85), (2.3, -24.35), (2.3, -21.5), (1.85, -21.0), (.9, -20.95)]; deck_plate(A, mirror(q), AP, .08); A.lathe([(.98, 0), (.98, .05), (.9, .07)], 0, AP-.02, -22.9, 'y', 32, 'grey')
    for s in (1, -1):
        f = side(q, s); shield(A, f, AP-.1, AP+.84, every=.8); plated(A, f, AP-.06, AP+.78, 1.0); [A.beam((s*1.6, H3T+.05, z), (s*2.25, AP-.1, z), .05, .09, 'grey') for z in (-24.2, -22.9, -21.6)]
        for x, z, a in ((1.75, -24.35, s*2.4), (1.75, -21.5, s*.8)): A.locker(s*x, AP, z, .6, .58, .34, a, 'grey')
        A.rungs(s*2.06, U(2, -25)+.2, H3T, -25.2, 'x+' if s > 0 else 'x-', .34, .32, .1); lines_on(A, side([(1.65, -25.95), (1.98, -25.6), (1.98, -25.0)], s), H3T, h=.85, every=1.0); mushroom(A, s*1.2, H3T, -25.6, .18, .5); cowl(A, s*1.4, H3T, -20.75, 0, .17, .95)
        raft(A, s*2.07, U(2.1, -21.9)+.02, -21.75, s*pi/2, 1.5, 1.2) if False else None; A.box(.5, .95, 1.7, s*1.55, U(1.5, -27)+.47, -27.1, .05, 'grey'); [A.cube(.02, .85, .03, s*1.81, U(1.5, -27)+.47, -27.1+.4*k, 'dark') for k in (-1, 0, 1)]; x, z, _ = AG1[4]; A.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(A, s*(x-1.0), U(x-1, z)-.01, z-.9, .7, .55, .4, s*pi/2); mushroom(A, s*2.9, U(2.9, -20.6), -20.6, .2, .6); hosereel(A, s*2.7, U(2.7, -23.4), -23.2, s*pi/2, .28, .42)
    lines_on(A, [(.95, -25.05), (-.95, -25.05)], AP, h=.85, every=1.0); lines_on(A, [(-.85, -20.96), (.85, -20.96)], AP, h=.85, every=1.0)


# ---- her boats --------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        z, l = 7.35, 6.6; xb = s*(ME(z)-.72); v = U(3.9, z)+.62
        us.launch(A, xb, v+.0, z, l, 1.95, 1.1, cover=True) if s < 0 else A.whaleboat(xb, v+.1, z, yaw=0, cover=False, gripes=(-1.7, 1.7))
        for e in (-l*.42, l*.42):                                                        # her radial davits, stepped at her side
            a = s*(ME(z)-.16); t = MY(z)-.3; k = 1 if e > 0 else -1; q = [(a, t, z+e*1.05), (a, t+2.0, z+e*1.05), (a-s*.04, t+2.55, z+e*1.03), (a-s*.2, t+2.95, z+e*.95), (a-s*.42, t+3.05, z+e*.84), (xb, t+3.0, z+e*.72)]; A.tube(q, .07, 9, 'grey'); A.lathe([(.18, 0), (.18, .06), (.11, .16), (.105, .5), (0, .5)], a, MY(z)-.02, z+e*1.05, 'y', 14, 'grey'); A.lathe([(.05, 0), (.09, -.05), (.09, -.2), (0, -.24)], xb, t+2.97, z+e*.72, 'y', 10, 'dark'); [A.rod((xb+k_, t+2.75, z+e*.72), (xb+k_, v+.75, z+e*.72), .01, 4, 'rail') for k_ in (-.05, .05)]; A.box(.12, .2, .11, xb, v+.85, z+e*.72, .02, 'dark')
            u = U(3.9, z+e*.6); A.prism([(xb-.62, z+e*.6-.07), (xb+.62, z+e*.6-.07), (xb+.62, z+e*.6+.07), (xb-.62, z+e*.6+.07)], u-.03, v+.12, 'wood')
        # the dinghy up on her skids, laced under its canvas
        x, z, l, w, S = s*2.78, 12.35, 4.6, .74, 6.53; G = []; n = 14; m = 9
        for i in range(n+1):
            t = i/n; u = 2*t-1; k = max(.12 if u < 0 else .045, (1-abs(u)**2.6)); h = .62+.14*u*u; ry = .06*math.sin(i*1.7); q = [(0, S+.1+.25*abs(u)**3), (.45*k, S+.12+.25*abs(u)**3), (.85*k, S+.32+.12*abs(u)**3), (k, S+h), (k*1.04, S+h+.05), (.66*k, S+h+.17+ry*.3), (.3*k, S+h+.27+ry), (0, S+h+.31+ry*.5)]; G.append([(x+w*a, b, z+u*l/2) for a, b in q]+[(x-w*a, b, z+u*l/2) for a, b in q[1:-1][::-1]])
        M = len(G[0]); V = [p for g in G for p in g]; hull_ = [i for i in range(M) if i < 3 or i >= M-3]; F = [(j*M+i, j*M+(i+1) % M, (j+1)*M+(i+1) % M, (j+1)*M+i) for j in range(n) for i in hull_]; C = [(j*M+i, j*M+(i+1) % M, (j+1)*M+(i+1) % M, (j+1)*M+i) for j in range(n) for i in range(M) if i not in hull_]
        A.add(V, F, 'grey'); A.add(V, C, 'canvas'); A.add(G[0], [tuple(range(M))[::-1]], 'canvas'); A.add(G[-1], [tuple(range(M))], 'canvas'); [A.tube([(p[0]+(p[0]-x)*.012, p[1]+.008, p[2]) for p in g[2:-1]], .012, 4, 'rail') for g in G[1:-1:3]]; A.tube([(g[4][0], g[4][1], g[4][2]) for g in G], .022, 5, 'wood'); A.tube([(g[M-4][0], g[M-4][1], g[M-4][2]) for g in G], .022, 5, 'wood')
        for zz in (11.1, 13.05): A.prism([(x-.5, zz-.06), (x+.5, zz-.06), (x+.5, zz+.06), (x-.5, zz+.06)], S-.02, S+.2, 'wood')


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); v0 = U(0, Z2); F.lathe([(2.3, v0-.3), (2.3, v0+.24), (2.22, v0+.3), (0, v0+.3)], 0, 0, Z2, 'y', 60, 'grey'); F.ring(2.32, .03, 0, v0+.04, Z2, 'y', 60, 5, 'grey'); y_gun(F, 0, U(0, -41.6)-.01, -41.6)
    for s in (1, -1):
        usn.dc_track(F, s*1.45, U(1.45, -46), -48.3, 4.7, 8); [charge_rack(F, s*1.75, U(1.7, z)-.01, z, 4, pi/2) for z in (-41.6, -39.0)]
        v = U(1.1, -39.7); F.tube([(s*1.15, v, -39.7), (s*1.15, v+1.7, -39.7), (s*1.1, v+2.0, -39.8), (s*.8, v+2.12, -40.2), (s*.45, v+2.08, -40.7)], .04, 7, 'grey'); F.rod((s*.45, v+2.06, -40.7), (s*.45, v+1.3, -40.7), .01, 4, 'rail'); F.lathe([(.16, 0), (.16, .04), (.07, .1)], s*1.15, v, -39.7, 'y', 12, 'grey')
        us.paravane(F, s*2.75, U(2.75, -37.4)+.3, -36.9, pi)
        for x, z, r, h in ((2.2, -28.6, .22, .7), (3.3, -29.3, .2, .6), (2.9, -36.0, .2, .6), (.75, -45.2, .16, .5), (3.2, -30.6, .2, .6)): mushroom(F, s*x, U(x, z), z, r, h)
        x, z, _ = AG1[5]; F.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(F, s*(x-.1), U(x, z+1.3)-.01, z+1.4, .7, .55, .4, 0)
        for z in (-28.4, -36.2, -46.6): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(F, s*(e-.15), U(e-.1, z), z, -s*a, .62, .26)
        for z in (-29.8, -37.8, -45.2): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(F, s*(e-.48), U(e-.45, z), z, -s*a, .1, .37, .5)
        F.box(.5, .7, 1.2, s*.75, U(.7, -29.4)+.35, -29.4, .04, 'grey'); hosereel(F, s*2.4, U(2.4, -44.4), -44.4, s*pi/2, .26, .4)
    for x, z, w, l in ((0, -28.0, .66, .9), (0, -36.6, .66, .9), (1.6, -36.0, .55, .75), (0, -45.6, .55, .75)): hatch(F, x, U(x, z), z, w, l)
    z = -47.4; v = U(0, z); F.lathe([(.36, -.03), (.36, .05), (.28, .08), (.2, .17), (.17, .38), (.21, .5), (.28, .55), (.28, .62), (0, .67)], 0, v, z, 'y', 24, 'grey'); [F.lathe([(0, 0), (.2, .01), (.22, .05), (.22, .85), (.16, .95), (.06, .99), (.06, 1.06), (0, 1.07)], q*.34, U(0, -48.7), -48.75, 'y', 18, 'grey') for q in (-1, 1)]          # her smoke floats
    K_.lines(F, fr(-31.0), fr(-47.6), 1.25, h=.9); o = [(ME(z_)-.12, z_) for z_ in (-47.8, -48.6)]+[(2.6, -49.55), (2.15, -49.75)]; [lines_on(F, side(o, s), lambda x, z: U(x, max(z, -49.4))-.01, h=.9, every=1.0) for s in (1, -1)]
    z = -49.4; v = U(0, z); F.tube([(.24, v, z), (.24, v+3.6, z-.9)], .03, 8, 'grey'); F.lathe([(.06, 0), (.06, .05), (0, .1)], .24, v+3.6, z-.9, 'y', 10, 'grey'); [F.rod((.24+q*.34, v, z+.5), (.24, v+1.4, z-.35), .018, 5, 'grey') for q in (-1, 1)]


def rigging(out):
    w = P('Rigging'); out.append(w); mz = -20.0
    def aerial(A, B, sag=.4, n=12, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .008, 4, 'rail')
        for t in ins:
            for d in (-.012, 0, .012): c = pt(t+d); w.lathe([(0, -.045), (.036, -.03), (.036, .03), (0, .045)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*2.9, 13.9, 11.5), (s*1.8, 11.7, mz)); aerial((s*1.5, 16.75, 11.48), (s*.9, 11.72, mz), .6)
        for t in (.45, .6, .75, .9): x = s*3.1*t; w.rod((x, 13.85, 11.5), (s*(.75+.75*t), AF+1.0, 14.05+1.2*t), .007, 3, 'rail')
        w.rod((s*.06, 17.6, 11.55), (s*3.3, RF+.9, 17.5), .011, 4, 'rail'); w.rod((s*.05, 13.8, mz), (s*3.9, U(3.9, -28), -28.2), .01, 4, 'rail'); w.rod((s*.05, 13.8, mz), (s*3.9, U(3.9, -12.6), -12.8), .01, 4, 'rail')
        for v, z, x1, y1, z1 in ((7.43, 7.0, 4.2, U(4.2, 9.2)+.02, 9.2), (7.43, 7.0, 4.2, U(4.2, 5.2)+.02, 5.2), (7.53, -11.72, 4.15, U(4.15, -9.6)+.02, -9.6), (7.53, -11.72, 4.1, U(4.1, -14)+.02, -13.8)): w.rod((s*.76, v, z), (s*x1, y1, z1), .01, 4, 'rail')
    a, b = (0, 19.4, 11.5), (.24, FC(49.35)+3.5, 49.23); w.tube([(.24*t, lerp(a[1], b[1], t)-2.0*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .008, 4, 'rail'); aerial((0, 19.2, 11.5), (0, 14.5, mz), .5); a, b = (0, 14.5, mz-.02), (.24, U(0, -49.4)+3.6, -50.3); w.tube([(.24*t, lerp(a[1], b[1], t)-1.4*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .008, 4, 'rail')
