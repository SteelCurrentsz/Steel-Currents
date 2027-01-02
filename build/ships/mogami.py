# (Remodeled)
"""Steel Currents: Naval Battles. The cruiser Mogami, first of her class, as the game arms her: the ten 20.3 cm guns
in five twin turrets she was given in 1939, four twin 10 cm in round tubs out over her side, ten twin 40 mm and
twenty-eight single 25 mm, four quadruple banks of 61 cm tubes and two catapults. Her upperworks are in mogami_up.py,
traced off the owner's pictures of her.

What her hull shares with the Suzuya's (scuttles, ground tackle, tubes) is read out of suzuya.py with her own numbers put
in. Metres: x to port, z ahead of her middle, y over her waterline. Her catapults' girders and her searchlights are
the game's own (seaplaneFits.js, lampSeats.js)."""
import os, types
import suzuya as sz
import mogami_up as up

_s = sz.TEXT
def _m(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_m('import suzuya_lines\n', 'import mogami_lines\n'); _s = _s.replace('from suzuya_lines import', 'from mogami_lines import')
_m('SD, HT = 7.0, 9.2', 'SD, HT = 7.2, 9.55'); _m('ZA, ZF = -39.4, 37.4', 'ZA, ZF = -38.7, 34.4')
_m("TT = [(55.6, U(0, 55.6)+.25), (43.1, 8.45), (-48.9, 8.6), (-58.7, U(0, -58.7)+.25)]", "TT = [(65.9, 5.5), (51.9, 5.5), (42.7, 8.45), (-50.9, 8.75), (-58.6, 5.6)]")
_m('SX, SZ, SR = 8.05, (8.8, -4.9), 3.4', 'SX, SZ, SR = 8.75, (7.15, -5.8), 3.3'); _m('for z in SZ: sponson(F, sg, SX, z, SD, SR, 4.0)', 'pass'); _m('near = lambda z: any(abs(z-q) < 3.6 for q in SZ)', 'near = lambda z: False')
_m('TB = [(-38.2, -30.8), (-17.1, -9.7)]', 'TB = [(-37.9, -30.9), (-17.9, -10.8)]')
# her deck gear, clear of five turrets as they train
_m("(70.6, 4.4, .3, .86), (66.4, 4.7, .32, .95), (62.6, 6.4, .3, .9), (57.0, 7.5, .34, 1.0), (55.4, 7.7, .3, .9), (45.6, 5.0, .32, .95), (43.0, 4.4, .3, .9), (39.6, 6.8, .3, .9)", "(76.0, 3.2, .3, .86), (74.4, 4.4, .32, .95), (59.6, 4.6, .3, .9), (58.4, 5.8, .34, 1.0), (57.4, 7.3, .3, .9), (44.4, 6.6, .32, .95), (43.0, 7.6, .3, .9), (39.6, 6.8, .3, .9)")
_m("(94.6, 85.6, 74.6, 58.4, 46.0)", "(94.6, 85.6, 75.4, 59.6, 44.6)"); _m("(92.4, 82.6, 67.6, 48.4, 39.0)", "(92.4, 82.6, 76.8, 57.0, 39.0)")
_m("(6.9, 49.4, .85, 1.2), (6.0, 43.4, .85, 1.2), (4.9, 39.6, .85, 1.2)", "(6.4, 57.0, .85, 1.2), (6.2, 42.6, .85, 1.2), (4.9, 39.6, .85, 1.2)"); _m("((5.7, 60.2, 1.5), (5.6, 41.4, 1.3), (7.0, 51.6, 1.3))", "((5.2, 60.6, 1.5), (5.4, 40.6, 1.3), (7.9, 45.8, 1.3))")
_m("valve(F, sg*6.6, U(6.6, 56.6)+.6, 56.6, 0, .12, .1, .6)", "valve(F, sg*4.0, U(4.0, 58.4)+.6, 58.4, 0, .12, .1, .6)"); _m("hosereel(F, sg*6.6, U(6.6, 47.0), 46.8, sg*pi/2, .4, .62)", "hosereel(F, sg*7.0, U(7.0, 44.2), 44.0, sg*pi/2, .4, .62)"); _m("us.paravane(F, sg*7.1, U(7.1, 53.6)+.44, 52.6, 0)", "us.paravane(F, sg*7.5, U(7.5, 53.6)+.44, 53.4, 0)")
_s = _s.replace("F.wall(w, lambda a, b: U(a, b)-.04, lambda a, b: U(a, b)+hh(a), .05); F.tube([(a, U(a, b)+hh(a), b) for a, b in w], .04, 6, 'grey')", "pass").replace("for x in (1.0, 2.3, 3.6, 4.8): zb_", "for x in (): zb_")      # no breakwater in the owner's pictures
T_ = types.ModuleType('suzuya_for_mogami'); T_.__file__ = sz._p; exec(compile(_s, sz._p, 'exec'), T_.__dict__)
globals().update({k: v for k, v in T_.__dict__.items() if not k.startswith('__') and k != 'FIT'})
from fine import *
import fine as fn
S_ = (1, -1); up.MD = U


def mast_on(ap, feet, bars):
    "a turret with the three-legged mast on its roof that her aerials were led to: its head, its feet, how high its cross bars"
    def f(b, g):
        r = jn.turret203(b, g, True); top = Vector(ap); ft = [Vector(v) for v in feet]
        for p in ft: b.tube([p, top], .05, 8, 'grey'); b.lathe([(.13, 0), (.13, .04), (.07, .1)], *p, 'y', 12, 'grey')
        for k in bars: v = [p+(top-p)*k for p in ft]; [b.rod(tuple(v[i]), tuple(v[(i+1) % 3]), .028, 6, 'grey') for i in range(3)]
        b.rod((-.95, top.y+.03, top.z), (.95, top.y+.03, top.z), .035, 6, 'grey'); return r
    return f
KINDS = {**jn.KINDS, 't203em': (mast_on((0, 6.25, .25), ((-.75, 2.66, 1.2), (.75, 2.66, 1.2), (0, 2.66, -1.3)), (.35, .68)), 2), 't203en': (mast_on((0, 9.55, -.9), ((-1.1, 2.66, 1.0), (1.1, 2.66, 1.0), (0, 2.66, -2.2)), (.3, .62)), 2)}
SEATS = [(('t203e', 't203e', 't203em', 't203en', 't203e')[i], f'Turret_{i+1}', 0, v, z, 0 if i < 3 else pi) for i, (z, v) in enumerate(TT)]
A2 = [(*up.G1[:2], up.G1[2], 1.57), (*up.G2[:2], up.G2[2], 1.57), (3.7, None, -75.6, 2.0), (5.0, None, -69.4, 1.9), (6.6, SD, -42.4, 1.9)]
A1 = [(3.5, None, 84.2, .5), (4.7, None, 76.4, .8), (6.5, None, 58.9, 1.3), (7.5, None, 48.0, 1.3), (*up.FP_, .1), (*up.CU, 1.57), (8.9, SD, 11.3, 1.57), (9.1, SD, 2.7, 1.57), (9.1, SD, -1.5, 1.57), (9.0, SD, -10.2, 1.57), (9.0, SD, 23.3, 1.57), (9.2, SD, -37.2, 1.7), (6.3, None, -62.6, 1.7), (2.9, None, -86.8, 2.6)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(SZ): SEATS.append(('t100s', f'High_{s}{i+1}', sg*SX, SD+.03, z, sg*pi/2))
    for k, n, S__ in (('m40t5', 'Twin40', A2), ('aa25s', 'Single25', A1)):
        for i, (x, v, z, a) in enumerate(S__): SEATS.append((k, f'{n}_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
SHEET = {'main': ['t203e', 't203em', 't203en'], 'sec': ['t100s'], 'aa': [
    ('m40t5', '40 mm Type 5 twin', 40, .5, 3800, 'm40', (-.17, 1.4), ['Her ten twin 40 mm: four on the platforms abreast her after uptake and her mainmast, two by her fourth turret', 'and four on her quarterdeck.']),
    ('aa25s', '25 mm Type 96 single', 25, .24, 3000, 'aa25s', (-.175, 1.396), ['And her twenty-eight singles, four on the platforms of her bridge and the rest along her decks.'])]}
VIEWS = {'bow': ((-66, 26, 150), (0, 7, 30), 32), 'port': ((265, 14, 0), (0, 10, 0), 44), 'top': ((0, 276, 0), (0, 0, .01), 43)}
LAMPS = up.LAMPS; T_.LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'lino' if -95.5 < z < 78.4 else 'grey'); H.crease = 40; out.append(H)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203e': 34, 't203em': 34, 't203en': 34, 't100s': 34, 'm40t5': 34})


# ---- her sides and her shelter deck ------------------------------------------------------------------------------------------------------------------
# the openings in her side: from, to, and the corners of each (z, y)
OPEN = [(-37.7, -31.0, [(-37.5, 4.62), (-37.7, 4.9), (-37.7, 5.5), (-37.2, 5.85), (-31.5, 5.85), (-31.0, 5.5), (-31.0, 5.1), (-31.3, 4.75)]), (-17.9, -10.8, [(-17.6, 4.2), (-17.9, 4.5), (-17.9, 5.7), (-17.4, 6.0), (-11.2, 5.85), (-10.8, 5.45), (-10.8, 5.1), (-11.1, 4.7), (-14.1, 4.7), (-14.9, 4.2)])]
NOSE = [(8.75, 34.4), (7.5, 37.8), (3.3, 41.6), (2.6, 41.9)]                                                      # how the deck draws in to her third barbette
TAIL = [(9.75, -38.7), (4.7, -47.2), (2.9, -48.3), (2.3, -49.3)]                                                               # and to her fourth


def on_side(out):
    """What is on her hull itself: plain plate, the bar of her stem, her deck's edge, two rows of scuttles, her anchors, the guards over her screws."""
    F = P('Hull_Fittings'); out.append(F); sh = T_.SH_
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in [lerp(2.8, 13.3, i/26) for i in range(27)]]], .07, 8, 'hull')
    for sg in S_:
        for z0, z1 in ((-99.6, ZA), (ZF, 100.0)): F.tube([(sg*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(z0, z1, i/80) for i in range(81)]], .05, 6, 'grey')
        for z in (-46.0, -48.6, -51.2, -55.0, -57.4, -60.0, -64.6, -67.0, -70.4, -74.0, -76.4, -80.6, -84.4, -88.0, 37.6, 40.2, 46.0, 48.6, 51.4, 53.0, 54.6, 56.4, 60.8, 66.2, 69.8, 72.6, 74.4, 79.0, 82.6): T_.scuttle(F, sg, z, sh(z)-1.05)
        for z in (-34.9, -32.4, -30.6, -29.6, -25.3, -23.0, -20.8, -19.4, -17.2, -15.7, -13.3, -11.4, -9.3, -8.2, -5.0, -1.4, 1.9, 4.1, 5.3, 8.6, 11.2, 14.3, 17.3, 18.9, 20.7, 22.0, 25.0, 28.4, 30.6, 33.0, 36.4, 41.0, 44.4, 47.0, 50.2, 53.6, 56.0, 59.4, 62.0, 64.6, 67.4, 70.0, 73.0, 77.0, -39.0, -42.0, -45.0, -49.4, -53.0, -56.0, -60.6, -63.0, -66.4, -69.0, -72.6, -76.0, -79.0): T_.scuttle(F, sg, z, sh(z)-(.82 if -36 < z < 36 else 2.6) if not -36 < z < 36 else 3.82)
        T_.one_anchor(F, sg, 93.6, 4.0, 1.0)
        zg = -72.0; o = lambda a: (sg*(L.half(zg+3.7*math.cos(a), .9)+1.5*max(0, math.sin(a))**.8), .9, zg+3.7*math.cos(a)); F.tube([o(lerp(.02, pi-.02, i/18)) for i in range(19)], .08, 8, 'grey')
        for a in (.45, .95, 1.57, 2.2, 2.7): x, v, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.05), v, lerp(z, zg, .2)), .05, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+1.2)-.05), v+1.2, lerp(z, zg, .2)), .04, 6, 'grey')


def shelter(out):
    """Her sides carried up a deck higher amidships: the walls with their openings, the deck on them drawn in to her third and fourth barbettes, the round tubs out over her side her high-angle guns stand in, the seats of her catapults."""
    NOSE[0], TAIL[0] = (ME(ZF), ZF), (ME(ZA), ZA)
    A = P('Shelter'); A.crease = 30; out.append(A); lo = lambda x, z: SH_(z)-.06
    zz = [lerp(ZA, ZF, i/48) for i in range(49)]; span = lambda a, b: [(ME(z), z) for z in [a]+[q for q in zz if a+.05 < q < b-.05]+[b]]; ends = [ZA]+[c for a, b, _ in OPEN for c in (a, b)]+[ZF]
    for s in S_:
        for k in range(0, len(ends), 2): A.wall(up.mir(s, span(ends[k], ends[k+1])[::-1]), lo, SD-.02, .07, 'grey')
        for a, b, o in OPEN:
            B_ = 5.0; lw = [p for p in o if p[1] < B_]; hi = [p for p in o if p[1] >= B_]; cut = sorted({a, b}|{p[0] for p in o}); cut = sorted(set(cut)|{lerp(a, b, i/6) for i in range(7)})
            def edge(z, hig):
                v = []
                for (z0, y0), (z1, y1) in zip(o, o[1:]+o[:1]):
                    if min(z0, z1)-1e-6 <= z <= max(z0, z1)+1e-6: v += [y0, y1] if abs(z1-z0) < 1e-6 else [lerp(y0, y1, (z-z0)/(z1-z0))]
                return max(v) if hig else min(v)
            for z0, z1 in zip(cut, cut[1:]):
                if z1-z0 < 1e-3: continue
                e = 1e-4; q = up.mir(s, [(ME(z1), z1), (ME(z0), z0)]); m = {z1: z1-e, z0: z0+e}
                A.wall(q, lo, lambda x, z: edge(m[z], False), .07, 'grey'); A.wall(q, lambda x, z: edge(m[z], True), SD-.02, .07, 'grey')
            A.tube([(s*(ME(z)+.02), y, z) for z, y in o], .085, 8, 'grey', closed=True)
        A.tube([(s*(ME(z)+.02), SD-.02, z) for z in zz], .055, 6, 'grey')
        # the ends of it, drawn in to her barbettes: their scuttles, doors, ladders, rails
        for e, sg in ((NOSE, 1), (TAIL, -1)):
            q = up.mir(s, e) if sg > 0 else up.mir(s, e[::-1]); A.wall(q if sg > 0 else q, lo, SD-.02, .07, 'grey'); A.tube([(x, SD-.02, z) for x, z in q], .05, 6, 'grey'); up.rails(A, up.mir(s, [(x-.1*(i == 0), z-.12*sg) for i, (x, z) in enumerate(e[:3])]), SD)
            (x0, z0), (x1, z1) = (e[1], e[2]) if sg > 0 else (e[0], e[1]); w = math.atan2(sg*(x0-x1), 1)*0+math.atan2(abs(z1-z0), abs(x1-x0)); w = s*w if sg > 0 else s*(pi-w)
            for t in ((.3, .5, .72) if sg > 0 else (.1, .22, .34, .46, .58)): up.port_(A, T(s*lerp(x0, x1, t), 6.35, lerp(z0, z1, t)) @ RY(w), .15)
        for z in (37.0, 35.6): x = 8.75-(z-34.4)*.37; A.door(s*x, U(x, z)+.08, z, 'x+' if s > 0 else 'x-', .72, 1.6) if z < 36 else None
        A.push(T(s*6.6, U(6.6, -43.9)+.08, -43.98) @ RY(s*(pi-1.03))); A.door(0, 0, 0, 'z+', .75, 1.7); A.pop()
        A.stairs((s*6.4, U(6.4, -47.2), -47.4), (s*5.0, SD, -46.2), .6); A.stairs((s*8.7, U(8.6, 39.4), 39.6), (s*7.9, SD, 36.7), .6)
        # inside, behind the openings
        A.wall([(s*3.2, -38.4), (s*3.2, -8.9)][::s], U, SD-.05, .06, 'grey')
        for z in (-38.4, -29.9, -18.8, -8.9): A.wall([(s*3.2, z), (s*(ME(z)-.05), z)][::s], U, SD-.05, .06, 'grey')
        for a, b in ((-23.0, -11.0), (-37.6, -30.0), (-9.0, -1.2), (2.6, 3.9), (10.4, 12.2), (20.8, 24.6), (26.6, 34.2)): n = max(1, round((b-a)/2.4)); lines_on(A, side([(ME(z)-.1, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], s), SD, h=.72 if b < -10 else .95, every=1.5)
        for z in SZ: tub(A, s, z)
        # the seat of her catapult: a round table on half a cone let into her side
        x, z, r = s*9.6, CZ_, 2.35; R = [[(x+r*k*math.sin(a), y, z+r*k*1.13*math.cos(a)) for a in [2*pi*i/40 for i in range(40)]] for k, y in ((.16, 4.95), (.5, 5.75), (.96, 6.95), (1.0, 7.05), (1.0, 7.3))]; A.loft(R[::-1], 'grey', caps=True); A.lathe([(2.05, 7.3), (2.05, 7.5), (1.9, 7.56), (0, 7.56)], x, 0, z, 'y', 40, 'grey')
    d = [(ME(z), z) for z in zz]; h = TAIL[::-1]+d[1:-1]+NOSE; deck_plate(A, h+[(-x, z) for x, z in h[::-1]], SD, .12, 'lino')
CZ_ = -26.5


def tub(A, s, z):
    "the round tub each of her high-angle twins stands in, half of it out over her side on a bowl of plate, cut down a little where the guns look out"
    x, n = s*SX, 56; c = lambda k: [(x+SR*k*math.sin(a), z+SR*k*math.cos(a)) for a in [2*pi*i/n for i in range(n)]]
    A.loft([[(a, y, b) for a, b in c(k)] for k, y in ((1.0, SD+.02), (.985, 7.0), (.93, 6.62), (.8, 6.26), (.6, 6.0), (.34, 5.88))], 'grey', caps=True); top = lambda a, b: 8.1+.5*max(0, min(1, (s*a-SX)*-1/SR+.9))*0+.45
    A.wall(c(1.0), SD, top, .05, closed=True); [A.tube([(a, v, b) for a, b in c(1.006)], .045, 6, 'grey', closed=True) for v in (8.55, 7.24)]; A.lathe([(SR-.03, SD+.03), (0, SD+.03)], x, 0, z, 'y', 56, 'lino')
    A.box(.5, .8, .95, s*(SX-SR-.3), SD+.42, z+.9, .03, 'grey')


def barbettes(out):
    F = P('Barbettes'); out.append(F)
    for i, (z, y1) in enumerate(TT):
        r = 2.88; y0 = U(0, z); F.lathe([(r+.14, y0-.4), (r+.14, y0+.06), (r, y0+.1), (r, y1-.1), (r-.1, y1-.02), (0, y1)], 0, 0, z, 'y', 72, 'grey')
        if i in (2, 3):
            F.lathe([(r, y1-1.3), (r+.2, y1-1.1), (r+.2, y1-.1), (r-.1, y1-.03)], 0, 0, z, 'y', 72, 'grey')
            for k in range(14): a = 2*pi*(k+.5)/14; F.push(T((r-.02)*math.sin(a), 0, z+(r-.02)*math.cos(a)) @ RY(a-pi/2)); up.fin(F, [(0, y1-1.25, 0), (.2, y1-1.25, 0), (0, y1-2.1, 0)], th=.07); up.fin(F, [(0, y0, 0), (.3, y0, 0), (0, y0+.9, 0)], th=.07); F.pop()


PARTS = [T_.underwater, on_side, shelter, T_.tubes, T_.forecastle, barbettes, up.lower, up.tower, up.bridge, up.foremast, up.uptakes, up.funnel, up.platforms, up.after_house, up.boats, up.aircraft_deck, up.mainmast, T_.quarterdeck, up.rigging]
