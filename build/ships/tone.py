"""Steel Currents: Naval Battles. The scouting cruiser Tone as she was in 1944 and 1945: eight 20.3 cm in four
twins all before her bridge, four twin 12.7 cm on sponsons, four triple banks of 61 cm tubes behind the
openings in her side, twelve triple, four twin and eighteen single 25 mm, and the whole of her after part
given to her floatplanes, a catapult at either side of it.

Where things stand along her, and how high, is taken off the photograph of her at anchor in 1942, square
off her side; the shapes of her bridge, her masts and her funnel off the photograph of her taking in oil
in 1944 and the US Navy's of her sunk at Kure in 1945 -- from ahead, off either bow, off her quarter, and
down on to her guns from her own bridge; the US Navy's plate of her for how her aircraft deck falls to her
quarterdeck. What no photograph shows is the game's. Metres: x to port, z ahead of her middle, y over her
waterline. Her catapults' girders and her searchlights are the game's own (seaplaneFits.js, lampSeats.js)."""
import os, types

import tone_lines

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'furutaka.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r('from furutaka_lines import L, STATIONS, STERN, F0, T0', 'from tone_lines import L, STATIONS, STERN, F0, T0\nZC = 18.0')
_i = _s.index('def tier('); _j = _s.index('\ndef bridge(out)'); _s = _s[:_i]+_s[_i:_j].replace('26+(z-26)*1.003', 'ZC+(z-ZC)*1.003').replace('b(0, 26)', 'b(0, ZC)').replace('b(3, 26)', 'b(3, ZC)')+_s[_j:]
F_ = types.ModuleType('furutaka_for_tone'); F_.__file__ = _p; exec(compile(_s, _p, 'exec'), F_.__dict__)
globals().update({k: v for k, v in F_.__dict__.items() if not k.startswith('__')})
tier = F_.tier

SD, HT = 7.05, 10.0                                                                      # her shelter deck, flush with her sides amidships; the top of the house on it
ZA, ZF = -56.0, 19.5                                                                    # where it ends aft and forward
B1, B2, B3, B4, B5 = 11.45, 14.1, 16.9, 19.75, 23.2                                     # the decks of her bridge: over its foot, the lookouts', the compass bridge, its roof, the top of the drum her director stands on
PA, LP, HD = 11.6, 12.0, 12.3                                                            # the light guns' platforms, her lamps', the pans of her high-angle directors
TT = [(66.2, .25), (58.6, None), (51.6, .25), (35.0, .25)]; TT = [(z, U(0, z)+d if d else 9.05) for z, d in TT]
SX, SZ, SR = 7.95, (1.4, -11.9), 3.5
CX, CZ, CY = 8.55, -38.6, 8.0                                                           # the heads of her catapults' columns
TB = [(-50.7, -42.9), (-28.9, -21.6)]; BT = (-35.3, -30.1)                               # the openings in her side: her tubes', a boat's
KINDS = jn.KINDS
SEATS = [('t203er' if i == 1 else 't203e', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
A3 = [(2.35, B1, 22.7, .35), (7.35, SD, 15.2, 1.2), (3.5, PA+.4, -24.4, 1.9), (5.7, None, -62.6, 1.6), (4.95, None, -71.0, 1.6), (4.1, None, -79.4, 2.2)]
A2 = [(4.35, PA, 6.6, 1.4), (4.35, PA, -5.6, 1.7)]
A1 = [(7.35, None, 43.6, 1.2), (7.8, None, 28.6, 1.4), (4.65, None, 76.4, .8), (3.3, None, 84.6, .5), (8.5, SD, 7.6, 1.5), (8.55, SD, -5.2, 1.57), (8.5, SD, -18.6, 1.6), (6.9, None, -57.4, 1.6), (2.9, None, -87.6, 2.6)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(SZ): SEATS.append(('h127t', f'High_{s}{i+1}', sg*SX, SD+.03, z, sg*pi/2))
    for k, n, S_ in (('aa25t', 'Triple25', A3), ('aa25d', 'Twin25', A2), ('aa25s', 'Single25', A1)):
        for i, (x, v, z, a) in enumerate(S_): SEATS.append((k, f'{n}_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
SHEET = {'main': ['t203e', 't203er'], 'sec': ['h127t'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her twelve triple 25 mm: a pair on the platform before her bridge, a pair abreast its foot, a pair by', 'her mainmast and three a side along her quarterdeck.']),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.17, 1.4), ['Four twins, two a side on the platforms abreast her funnel.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 2500, 'aa25s', (-.175, 1.396), ['And eighteen singles along her weather decks.'])]}
FIT = dict(seed=82, dense=1.3, bridges=('Bridge', 'Compass_Bridge', 'Tower_Top', 'Bridge_Wings'))
VIEWS = {'trunk': ((-15, 20, 9), (-1, 14, 3), 40), 'bow': ((-66, 26, 150), (0, 7, 26), 32), 'quarter': ((66, 27, -152), (0, 6, -24), 32), 'port': ((265, 14, 0), (0, 10, 0), 44), 'stbd': ((-265, 14, 0), (0, 10, 0), 44), 'top': ((0, 276, 0), (0, 0, .01), 43),
         'at42': ((-150, 12, 0), (0, 11, 0), 32), 'bridge': ((-24, 21, 52), (0, 15, 16), 40), 'front': ((-7, 13, 56), (0, 15, 16), 36), 'oiler': ((-34, 21, 2), (0, 15.5, 15), 44), 'bridgeaft': ((24, 28, -10), (0, 15.5, 12), 44), 'guns': ((-5, 20, 25), (0, 5, 56), 56), 'fcsl': ((20, 17, 106), (0, 6, 70), 42),
         'funnel': ((-32, 19, 8), (0, 12, -4), 46), 'waist': ((-30, 20, -34), (0, 8, -12), 48), 'waist2': ((30, 24, -40), (0, 8.5, -14), 48), 'acdeck': ((-32, 21, -74), (0, 7, -42), 46), 'mast': ((24, 24, -50), (0, 16, -28), 44), 'stern': ((-20, 14, -122), (0, 3, -84), 42), 'under': ((-36, -13, -118), (0, -3.8, -78), 34),
         'sponson': ((-26, 6, 12), (-8, 7, -4), 40), 'opening': ((-24, 7, -52), (-8, 5.8, -44), 34), 'anchors': ((24, 9, 112), (0, 5.4, 92), 40), 'kure': ((-26, 9, 60), (0, 14, 14), 40)}
LAMPS = []; F_.LAMPS = LAMPS


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'lino' if -94 < z < 78.4 else 'grey'); H.crease = 40; out.append(H); LAMPS.clear()
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203e': 34, 't203er': 34, 'h127t': 34})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(4.9, -47.0, -4.4, 6.0, -72.6, -4.3, ((-70.9, 3.3, 5.7), (-60.4, 4.3, 6.4)), 6.0), q(2.3, -61.0, -4.4, 2.55, -83.6, -4.1, ((-81.9, .8, 3.3),), 7.6)])
    rudder(K, [(-5.75, -87.6), (-3.8, -87.1), (-2.1, -86.9), (-1.0, -87.0)], [(-5.75, -93.6), (-3.4, -94.2), (-1.0, -94.1)], .56); K.lathe([(.37, -1.6), (.37, -.3)], 0, 0, -89.2, 'y', 20, 'hull')
    bilge_keel(K, L, -34, 31, y=lambda z: -4.75+.5*((z-1)/34)**2, d=.8)


# ---- on her side ----------------------------------------------------------------------------------------------
def hs(z, v): return L.half(z, min(v, SH_(z)))                                           # her side, carried straight up to her shelter deck


def sponson(F, sg, x, z, y, R, v0):
    """The great round shelf each of her high-angle twins stands on: a bowl drawn in to her plating."""
    N = 34; a1 = math.acos(max(-1, min(1, (hs(z, y)-.3-x)/R))); A_ = [lerp(-a1, a1, i/N) for i in range(N+1)]; rim = [(x+R*math.cos(a), z+R*math.sin(a)) for a in A_]; G = []; n = 12
    for t in [i/n for i in range(n+1)]:
        v = lerp(y-.85, v0, t); row = []
        for rx, rz in rim: qz = z+(rz-z)*math.sqrt(max(0, 1-t**1.9)); hx = hs(qz, v)-.05; row.append((sg*max(hx, hx+(rx-hx)*math.sqrt(max(0, 1-t**1.7))), v, qz))
        G.append(row)
    V = [p for g in G for p in g]; M_ = N+1; f = [(j*M_+i, j*M_+i+1, (j+1)*M_+i+1, (j+1)*M_+i) for j in range(n) for i in range(N)]; F.add(V, f if sg > 0 else [q[::-1] for q in f], 'grey'); [F.tube(g[2:-2], .022, 4, 'grey') for g in G[3:11:3]]
    [F.tube([(p[0]+sg*.012, p[1], p[2]) for p in (G[j][i] for j in range(n+1))], .02, 4, 'grey') for i in range(4, N-2, 5)]
    w = [(sg*rx, rz) for rx, rz in rim]; f = w if sg > 0 else w[::-1]; o = [(sg*(hs(rz, y)-.4), rz) for _, rz in (rim[0], rim[-1])]; c = w+[o[1], o[0]]; deck_plate(F, c if sg > 0 else c[::-1], y+.012, .1, 'lino')      # her gun's floor, the wall round it
    f = f[::-1] if (f[0][1]-f[-1][1])*sg > 0 else f; f = f if sg > 0 else f; shield(F, f, y-.86, y+.95, every=1.1); F.tube([(px, y-.02, pz) for px, pz in outset(f, .03)], .028, 5, 'grey')
    for q_ in (-2.35, 2.35): F.locker(sg*(x+.4), y+.02, z+q_*1.18, 1.0, .7, .5, sg*pi/2, 'grey')


def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = SH_
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in [lerp(2.8, 14.2, i/26) for i in range(27)]]], .07, 8, 'hull')
    for sg in (1, -1):
        for z0, z1 in ((-99.6, ZA), (ZF, 100.4)): F.tube([(sg*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(z0, z1, i/80) for i in range(81)]], .05, 6, 'grey')
        strake(F, sg, -96, 98.0, lambda z: sh(z)-.95, .045, 120); strake(F, sg, -87, 94, lambda z: .98+max(0, z-44)*.014, .028, 96); strake(F, sg, -60, 78, lambda z: 2.75+.012*max(0, z-22), .028, 84); strake(F, sg, 66, 98, lambda z: sh(z)-2.5, .03, 34)
        for i in range(48):
            z = -92+3.95*i; t = sh(z); F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(.14, t-.05, k/7) for k in range(8)]], .018, 5, 'grey')
        near = lambda z: any(abs(z-q) < 3.6 for q in SZ)
        for i in range(66):
            z = -76+2.6*i
            if i % 7 != 5 and not near(z) and not 86 < z < 93.5 and not (TB[0][0]-.6 < z < TB[0][1]+.6 or BT[0]-.6 < z < TB[1][1]+.6): scuttle(F, sg, z, sh(z)-1.3)
        for i in range(62):
            z = -72+2.35*i
            if i % 6 != 4 and not near(z) and not -26 < z < 28: scuttle(F, sg, z, sh(z)-3.3+.1*(z > 66))
        for z in (85, 77, 69.4, 58.4, 47, 39, 29.6, 14.4, -7.4, -18.4, -31.6, -41.6, -53, -64, -74, -82):               # her scuppers' pipes
            t = sh(z); F.tube([(sg*(L.half(z, t-.6)-.05), t-.6, z)]+[(sg*(L.half(z, v)+.055), v, z) for v in [lerp(t-.7, 1.0, k/7) for k in range(8)]], .048, 6, 'grey')
        for z in (72.4, 40.4, 21.6, -19.8, -58.6):
            v = 1.0; h1 = sh(z)-.35
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.13), v, z-.2), (sg*(x+.13), v, z+.2), (sg*(x-.02), v, z+.2)], .015, 4, 'rail'); v += .36
        one_anchor(F, sg, 90.0, 5.85, 1.0)
        for z in SZ: sponson(F, sg, SX, z, SD, SR, 4.0)
        for e in (0, .075, .15): strake(F, sg, -84, 82, lambda z, e=e: sh(z)-.42-e, .024, 130, .03)                       # the coils that hide her from mines, in their clips
        for i in range(42): z = -82+3.95*i; x = L.half(z, sh(z)-.5); F.box(.05, .3, .1, sg*(x+.05), sh(z)-.5, z, .01, 'grey')
        zg = -72.0; o = lambda a: (sg*(L.half(zg+3.7*math.cos(a), .9)+1.5*max(0, math.sin(a))**.8), .9, zg+3.7*math.cos(a)); F.tube([o(lerp(.02, pi-.02, i/18)) for i in range(19)], .08, 8, 'grey')      # the guard over her screws
        for a in (.45, .95, 1.57, 2.2, 2.7): x, v, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.05), v, lerp(z, zg, .2)), .05, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+1.2)-.05), v+1.2, lerp(z, zg, .2)), .04, 6, 'grey')
    for q in (-1.5, 0, 1.5):
        z = F0-L.stern((2.8+T0)/FT)
        if q: z = min((z+.02*k for k in range(1, 300)), key=lambda c: abs(L.half(c, 2.8)-abs(q))); a = math.atan2(L.half(z+.15, 2.8)-L.half(z-.15, 2.8), .3)
        with F.at(T(q, 2.8, z) @ RY(pi if not q else (pi/2+a if q > 0 else -pi/2-a))): F.port(0, 0, 0, 'z+', .14)


# ---- her sides carried up a deck: the shelter deck, the openings her tubes fire through ----------------------------------------------------------
OY0, OY1 = 5.2, 6.72


def shelter(out):
    """Her sides amidships run up a deck higher than her upper deck, flush from one catapult to her bridge: the walls with their openings, the deck on them, the bulkheads across either end."""
    A = P('Shelter'); out.append(A); lo = lambda x, z: SH_(z)-.06; cuts = sorted([(a, b, OY0, OY1) for a, b in TB]+[(BT[0], BT[1], OY0+.25, OY1)])
    zz = [ZA]
    while zz[-1] < ZF-1e-6: zz.append(min(ZF, zz[-1]+2.0))
    zz = sorted(set([round(z, 3) for z in zz]+[c for a, b, _, _ in cuts for c in (a, b)])); zz = [z for i, z in enumerate(zz) if i == 0 or z-zz[i-1] > .05]; span = lambda a, b: [(ME(z), z) for z in [a]+[q for q in zz if a+.05 < q < b-.05]+[b]]
    ends = [ZA]+[c for a, b, _, _ in cuts for c in (a, b)]+[ZF]
    for s in (1, -1):
        for k in range(0, len(ends), 2): A.wall(side(span(ends[k], ends[k+1]), s), lo, SD-.02, .07, 'grey')
        for a, b, v0, v1 in cuts:
            w = side(span(a, b), s); A.wall(w, lo, v0, .07, 'grey'); A.wall(w, v1, SD-.02, .07, 'grey'); q = [(s*(ME(z)+.01), v, z) for v, z in [(v0, a+.3), (v0, b-.3), (v0+.1, b-.08), (v0+.3, b), (v1-.3, b), (v1-.1, b-.08), (v1, b-.3), (v1, a+.3), (v1-.1, a+.08), (v1-.3, a), (v0+.3, a), (v0+.1, a+.08)]]; A.tube(q, .055, 7, 'grey', closed=True)
            for z, sz in ((a, 1), (b, -1)):                                              # its corners
                for v, sv in ((v0, 1), (v1, -1)): x = ME(z)-.005; A.plate([(0, 0), (.3, 0), (.1, .1), (0, .3)], .06, m=T(s*(x-.03), v, z) @ RY(-pi/2 if sz > 0 else pi/2) @ Matrix.Scale(sv, 4, (0, 1, 0)), c=0, mat='grey')
        A.tube([(s*(ME(z)+.02), SD-.02, z) for z in zz], .055, 6, 'grey'); A.tube([(s*(ME(z)+.012), SH_(z)+.02, z) for z in zz], .03, 5, 'grey')
        for i in range(19):
            z = ZA+1.6+3.95*i
            if not any(a-.2 < z < b+.2 for a, b, _, _ in cuts) and z < ZF: A.tube([(s*(ME(z)+.006), SH_(z), z), (s*(ME(z)+.006), SD-.05, z)], .018, 5, 'grey')
        for z in (-54.2, -52.4, -41.2, -37.2, -18.0, -7.4, -5.0, 6.6, 9.2, 11.8, 14.4, 17.0):
            a = math.atan2(ME(z-.4)-ME(z+.4), .8)
            with A.at(T(s*ME(z), 5.95, z) @ RY(s*(pi/2-a))): A.port(0, 0, .004, 'z+', .16)
        for z in (-40.0, 12.9):                                                          # doors to her deck inside, rungs up her side
            v = 4.9
            while v < SD-.2: x = ME(z); A.tube([(s*(x-.02), v, z-.2), (s*(x+.13), v, z-.2), (s*(x+.13), v, z+.2), (s*(x-.02), v, z+.2)], .015, 4, 'rail'); v += .36
        for a, b in ((ZA+.3, -45.0), (-32.0, -15.6), (-8.2, -2.2), (5.1, ZF-.2)): n = max(2, round((b-a)/3)); lines_on(A, side([(ME(z)-.1, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], s), SD, h=.95, every=1.5)
        # inside, behind the openings
        A.wall([(s*3.3, -51.6), (s*3.3, -20.6)][::s], U, SD-.05, .06, 'grey')
        for z in (-51.6, -42.2, -35.9, -29.5, -20.6): A.wall([(s*3.3, z), (s*(ME(z)-.05), z)][::s], U, SD-.05, .06, 'grey')
    o = mirror([(ME(z), z) for z in zz]); deck_plate(A, o, SD, .12, 'lino')
    for z, d in ((ZA, -1), (ZF, 1)):                                                     # the bulkheads across her
        w = [(x, z) for x in [lerp(-ME(z), ME(z), i/10) for i in range(11)]]; A.wall(w if d > 0 else w[::-1], lambda x, z: U(x, z)-.05, SD-.04, .07, 'grey')
        with A.at(T(0, 0, z+d*.05) @ RY(0 if d > 0 else pi)):
            for q in (-1, 1):
                x = 6.6 if d > 0 else 5.4; A.door(q*x, U(x, z)+.1, 0, 'z+', .68, 1.55); [A.port(q*e, 6.45, 0, 'z+', .15) for e in ((5.5, 7.6) if d > 0 else (4.2, 6.6))]; A.beam((q*(x+1.9), U(x, z), .03), (q*(x+1.9), SD-.1, .03), .09, .05, 'grey')
    # what stands along its edge and shows on it
    for zc in [lerp(ZA+2.4, ZF-1.5, i/27) for i in range(28)]: w = ME(zc)-.28; [A.tube([(s*x, SD+.005, zc) for x in (4.95, w)], .015, 4, 'brass') for s in (1, -1)] if zc > -30 else A.tube([(x, SD+.005, zc) for x in (-w, w)], .015, 4, 'brass')
    # the ramp down which her aeroplanes were wheeled from it to her quarterdeck, its rails
    R0, R1 = ZA, -63.8; f = lambda z: lerp(SD-.03, U(0, R1)+.03, (R0-z)/(R0-R1)); W = 3.0; A.add([(W, f(R0), R0), (-W, f(R0), R0), (-W, f(R1), R1), (W, f(R1), R1), (W, f(R0)-.12, R0), (-W, f(R0)-.12, R0), (-W, U(W, R1)-.04, R1), (W, U(W, R1)-.04, R1)], [(0, 1, 2, 3)[::-1]], 'lino'); A.tube([(W, f(R0), R0), (W, f(R1), R1), (-W, f(R1), R1), (-W, f(R0), R0)], .045, 6, 'grey')
    for s in (1, -1): A.add([(s*W, f(R0), R0), (s*W, f(R1), R1), (s*W, U(W, R1)-.04, R1), (s*W, U(W, R0)-.04, R0)], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], 'grey'); lines_on(A, side([(W-.08, R1+.4), (W-.08, R0-.1)], s), lambda x, z: f(z), h=.9, every=1.6); [A.beam((s*(W+.01), U(W, z), z), (s*(W+.01), f(z)-.1, z), .08, .03, 'grey') for z in (-57.6, -59.2, -60.8)]
    [A.beam((e, f(R0)+.05, R0), (e, f(R1)+.05, R1), .09, .1, 'dark') for e in (-1.02, -.34, .34, 1.02)]


def tubes(out):
    """Her four triple banks, stowed fore and aft behind their openings: the table each turns on, three tubes in their bands, the doors at their after ends, the trainer's seat."""
    A = P('Torpedo_Tubes'); out.append(A); r = .36; d = .76
    for s in (1, -1):
        for a, b in TB:
            z = (a+b)/2; x = s*6.35; v = U(6.35, z)
            with A.at(T(x, v, z)):
                A.lathe([(1.5, 0), (1.5, .08), (1.32, .13), (1.32, .26), (1.4, .3), (1.4, .42), (0, .42)], ax='y', seg=44, mat='grey'); [A.beam((q*1.05, .46, -3.2), (q*1.05, .46, 3.2), .14, .16, 'grey') for q in (-1, 1)]; h = .98
                for c in (-3.1, -1.4, 1.4, 3.0): A.front([(-1.3, h-.12), (-1.24, .42), (1.24, .42), (1.3, h-.12)], .12, c, mat='grey')
                for i in (-1, 0, 1):
                    t = i*d; A.lathe([(0, -4.12), (.16, -4.1), (.29, -4.02), (.34, -3.9), (.39, -3.86), (.39, -3.7), (r, -3.68), (r, -2.8), (.376, -2.78), (.376, -2.68), (r, -2.66), (r, 2.6), (.376, 2.62), (.376, 2.72), (r, 2.74), (r, 3.3), (.39, 3.32), (.39, 3.44), (.33, 3.44), (.328, 2.7), (0, 2.7)], t, h, 0, 'z', 20, 'grey'); A.lathe([(.32, 2.8), (0, 2.82)], t, h, 0, 'z', 16, 'black')
                    A.handwheel(.16, t, h, -4.2, ax='z', mat='dark', knob=False); [A.cube(.06, .06, .12, t+.37*math.cos(e), h+.37*math.sin(e), -3.78, 'dark') for e in [2*pi*k/6+.3 for k in range(6)]]; [A.ring(r+.012, .02, t, h, c, 'z', 20, 4, 'grey') for c in (-1.9, -.6, .8, 2.0)]
                    A.lathe([(0, -3.6), (.07, -3.58), (.1, -3.52), (.1, -2.6), (.07, -2.54), (0, -2.52)], t, h+.45, 0, 'z', 12, 'grey')
                q = s; A.box(.5, .05, .5, q*1.42, .95, -.2, .015, 'dark'); A.box(.5, .5, .06, q*1.42, 1.2, -.48, .02, 'dark'); A.tube([(q*1.3, .42, -.2), (q*1.42, .92, -.2)], .05, 7, 'grey'); A.handwheel(.2, q*1.42, 1.15, .35, ax='z', mat='dark', knob=False); A.lathe([(.1, .4), (.08, 1.0), (.14, 1.02), (.14, 1.16), (0, 1.18)], q*1.42, 0, .5, 'y', 12, 'grey')
        # the spares on their rails inboard, the boat stowed in the opening between
        z = sum(BT)/2; A.whaleboat(s*7.85, U(7.8, z)+.95, z, L=4.9, B=1.55, H=.85, yaw=0, cover=False); [A.beam((s*7.3, U(7.3, z+e)+.42, z+e), (s*8.4, U(8.3, z+e)+.42, z+e), .14, .8, 'wood') for e in (-1.3, 1.3)]


# ---- her forecastle ------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); seams(F, ZF+.6, 78.0, 29)
    for sg in (1, -1):
        zh, xh, zc, xc = 92.2, sg*1.4, 84.0, sg*1.45; n = 18; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+.95, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.12, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.46, zc+.52)], .076)
        F.lathe([(.58, 0), (.58, .14), (.42, .26), (.3, .26), (.3, .02), (0, .02)], xh, U(xh, zh), zh+.05, 'y', 24, 'grey')
        for t in (.3, .62): x, z = f(t); F.box(.48, .28, .9, x, U(x, z)+.17, z, .04, 'grey'); F.beam((x, U(x, z)+.28, z), (x, U(x, z)+.62, z-.36), .07, .07, 'dark')
        x, z = xc, zc; v = U(x, z); F.lathe([(.92, -.04), (.92, .08), (.76, .14), (.66, .2), (.52, .34), (.46, .5), (.46, .9), (.54, 1.06), (.7, 1.18), (.74, 1.24), (.74, 1.4), (.6, 1.5), (0, 1.54)], x, v, z, 'y', 36, 'grey'); [F.beam((x+.47*math.cos(a), v+.44, z+.47*math.sin(a)), (x+.55*math.cos(a), v+1.08, z+.55*math.sin(a)), .08, .07, 'grey') for a in [2*pi*i/10 for i in range(10)]]; [F.cube(.1, .06, .1, x+.62*math.cos(a), v+1.5, z+.62*math.sin(a), 'dark') for a in [2*pi*i/8 for i in range(8)]]
        F.lathe([(.11, 0), (.09, .74), (0, .75)], x+sg*1.2, U(x, z-1), z-1.2, 'y', 10, 'grey'); F.handwheel(.24, x+sg*1.2, U(x, z-1)+.8, z-1.2, ax='y', mat='dark', knob=False); F.lathe([(.46, 0), (.46, .1), (.3, .18), (.26, .66), (.38, .78), (.38, .88), (0, .94)], sg*3.1, U(3.1, 81.0), 80.8, 'y', 22, 'grey')
        for z, w, r, hh in ((94.2, 2.0, .24, .72), (88.0, 3.0, .28, .82), (82.0, 4.7, .3, .88), (73.4, 5.6, .32, .95), (70.6, 4.4, .3, .86), (64.6, 6.6, .32, .95), (56.4, 6.9, .3, .9), (54.4, 7.7, .34, 1.0), (45.2, 5.4, .32, .95), (43.0, 4.2, .3, .9), (39.2, 6.8, .3, .9), (31.0, 6.4, .32, .95), (27.4, 5.7, .3, .9), (96.6, 1.0, .2, .62), (78.8, 1.6, .28, .8)): mushroom(F, sg*w, U(w, z), z, r, hh)
        cowl(F, sg*3.6, U(3.6, 45.6), 45.0, 0, .3, 1.5); cowl(F, sg*5.2, U(5.2, 71.6), 71.4, 0, .28, 1.4); cowl(F, sg*4.4, U(4.4, 26.8), 26.6, 0, .3, 1.5); hosereel(F, sg*5.3, U(5.3, 47.0), 46.8, sg*pi/2, .4, .62); hosereel(F, sg*3.6, U(3.6, 79.0), 78.6, sg*.4, .36, .56); hosereel(F, sg*6.7, U(6.7, 24.2), 24.0, sg*pi/2, .4, .62)
        for x, z, w, l in ((2.5, 88.6, .85, 1.15), (3.6, 73.2, .85, 1.2), (6.9, 60.4, .85, 1.2), (6.4, 49.4, .85, 1.2), (4.6, 43.0, .85, 1.2), (7.1, 33.4, .85, 1.2), (6.7, 21.6, .85, 1.2)): hatch(F, sg*x, U(x, z), z, w, l)
        for x, z, l in ((4.7, 59.4, 1.5), (5.6, 41.4, 1.3), (5.7, 30.2, 1.3)): F.locker(sg*x, U(x, z)-.01, z, l, .8, .6, sg*pi/2, 'grey')
        valve(F, sg*2.3, U(2.3, 74.6)+.6, 74.6, 0, .12, .1, .6); valve(F, sg*4.4, U(4.4, 57.0)+.6, 57.0, 0, .12, .1, .6)
        q = [(0, 78.2), (2.8, 77.2), (4.9, 76.4) if False else (4.2, 76.7), (5.55, 76.2) if False else (5.5, 76.2)]; w = side(q, sg); hh = lambda a: 1.05-.05*abs(a)      # the breakwater: a V of plate across her deck, stayed from behind
        F.wall(w, lambda a, b: U(a, b)-.04, lambda a, b: U(a, b)+hh(a), .05); F.tube([(a, U(a, b)+hh(a), b) for a, b in w], .04, 6, 'grey')
        for x in (1.0, 2.3, 3.6, 4.8): zb_ = 78.2-.36*x; F.side([(zb_-.03, U(x, zb_)-.03), (zb_-.03, U(x, zb_)+.9-.05*x), (zb_-.85, U(x, zb_)-.03)], .04, sg*x, mat='grey')
        for z in (94.6, 85.6, 74.6, 55.0, 39.6, 24.6): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(F, sg*(e-.22), U(e-.2, z), z, -sg*a, .95, .38)
        for z in (92.4, 82.6, 66.4, 48.4, 36.4, 22.4): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(F, sg*(e-.85), U(e-.8, z), z, -sg*a, .15, .54, .78)
        us.paravane(F, sg*6.4, U(6.4, 53.6)+.44, 52.4, 0); [F.box(.12, .9, .1, sg*(ME(z)-1.1), U(6, z)+.45, z, .02, 'grey') for z in (62.4, 63.6)]; raft(F, sg*(ME(36)-.62), U(7.6, 38)+.02, 38.4, sg*pi/2, 2.0, 1.3) if False else None
        # the accommodation ladder on its side, the spare plates' stowage by No.2
        F.box(.5, .2, 5.6, sg*(ME(46.4)-.55), U(7.6, 46.4)+.2, 34.0 if False else 56.8+.0 if False else 32.6, .02, 'grey') if False else None
    hatch(F, 0, U(0, 90.2), 90.2, .8, 1.1); hatch(F, 0, U(0, 80.4), 80.4, .9, 1.3); hatch(F, 0, U(0, 95.8), 95.6, .65, .85); hatch(F, 0, U(0, 74.4) if False else U(0, 86.4), 86.4, .8, 1.1)
    K_.lines(F, fr(99.4), fr(ZF+.4), 1.6, h=1.0)
    z = 100.1; v = SH_(z)+.02; s_ = 1.15                                                 # the bull ring in the head of her stem, her jackstaff over it
    q = lambda w, zz, yy, h: [(w*s_*math.cos(t)*(1 if math.sin(t) > 0 else .9), yy+h*s_*math.sin(t), zz) for t in [2*pi*k/18 for k in range(18)]]; rings_(F, [q(.2, z+.66, v-.02, .12), q(.34, z+.52, v-.06, .2), q(.46, z+.12, v-.07, .24), q(.54, z-.5, v-.1, .22), q(.58, z-1.4, v-.14, .16)]); F.add(q(.2, z+.66, v-.02, .12), [tuple(range(18))[::-1]], 'grey')
    F.tube([(-.48*math.cos(a), v+.08+.6*math.sin(a)**.8, z+.24) for a in [pi*k/18 for k in range(19)]], .15, 11, 'grey'); [F.tube([(e*.48, v+.36, z+.2), (e*.5, v+.28, z-.22), (e*.54, v+.02, z-.95)], .12, 9, 'grey') for e in (-1, 1)]
    F.tube([(.3, v+.02, z-.6), (.3, v+3.6, z-.45), (.3, v+5.6, z-.2)], .045, 8, 'grey'); F.lathe([(.09, 0), (.09, .06), (0, .14)], .3, v+5.6, z-.2, 'y', 10, 'grey'); [F.rod((.3+e*.5, U(.4, z-1.9), z-1.9), (.3, v+3.2, z-.47), .03, 6, 'grey') for e in (-1, 1)]
    # the crest on her stem: sixteen petals round a boss
    zs = F0-L.stem((T0+6.6)/FT)
    with F.at(T(0, 6.75, zs+.1) @ RX(-.32)):
        F.lathe([(.56, -.5), (.56, .0), (.5, .05), (0, .05)], 0, 0, 0, 'z', 32, 'brass'); F.lathe([(.12, .05), (.12, .11), (.06, .14), (0, .14)], 0, 0, 0, 'z', 16, 'brass')
        for k in range(16): a = 2*pi*k/16; F.lathe([(0, 0), (.055, .06), (.085, .3), (.05, .38), (0, .4)], .13*math.cos(a), .13*math.sin(a), .055, 'y', 8, 'brass') if False else F.beam((.14*math.cos(a), .14*math.sin(a), .07), (.48*math.cos(a), .48*math.sin(a), .07), .13, .05, 'brass')


def barbettes(out):
    F = P('Barbettes'); out.append(F)
    for i, (z, y1) in enumerate(TT):
        r = 2.86 if i != 1 else 2.95; y0 = U(0, z)
        if i != 1: F.lathe([(r+.12, y0-.5), (r+.12, y1-.1), (r-.02, y1-.02), (r-.1, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey'); F.ring(r+.14, .035, 0, y0+.03, z, 'y', 72, 5, 'grey'); F.bolts(40, r+.05, 0, y1-.04, z, r=.03); continue
        F.lathe([(r, y0-.6), (r, y1-.5), (r+.12, y1-.4), (r+.12, y1-.12), (r-.1, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey'); F.ring(r+.02, .045, 0, y0+.04, z, 'y', 72, 5, 'grey'); [F.ring(r+.015, .035, 0, v, z, 'y', 72, 5, 'grey') for v in (6.6, 7.9)]
        [F.beam(((r+.004)*math.sin(a), y0, z+(r+.004)*math.cos(a)), ((r+.004)*math.sin(a), y1-.52, z+(r+.004)*math.cos(a)), .16, .02, 'grey') for a in [2*pi*(k+.5)/10 for k in range(10)]]
        for a in (1.9, -1.9):
            with F.at(T(0, 0, z) @ RY(a)): F.rungs(0, y0+.3, y1-.5, r+.0, 'z+', .42, .34, .11)
        for a in (1.2, -1.2, 2.5, -2.5):
            with F.at(T(0, y0, z) @ RY(a)): F.box(.62, .5, .3, 0, 1.3, r+.12, .03, 'grey'); F.tube([(.55, .05, r+.08), (.55, 3.2, r+.08)], .045, 7, 'grey')


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); seams(F, -93.6, ZA-.4, 17)
    [F.beam((e, U(e, -63.8)+.05, -63.8), (e, U(e, -86)+.05, -85.6), .09, .1, 'dark') for e in (-1.02, -.34, .34, 1.02)]                      # the rails on from the ramp's foot, the turntables let into them
    for z in (-67.4, -76.6): v = U(0, z); F.lathe([(1.5, -.06), (1.5, .07), (1.42, .1), (0, .1)], 0, v, z, 'y', 48, 'grey'); F.lathe([(1.34, .135), (0, .135)], 0, v, z, 'y', 40, 'lino'); F.bolts(20, 1.38, 0, v+.1, z, r=.024); [F.beam((e, v+.13, z-1.45), (e, v+.13, z+1.45), .09, .08, 'dark') for e in (-.34, .34)]
    for sg in (1, -1):
        for z, w, r, hh in ((-58.8, 4.4, .32, .95), (-66.2, 6.0, .32, .95), (-68.6, 3.6, .3, .9), (-74.8, 3.4, .3, .9), (-75.2, 5.2, .28, .85), (-83.4, 3.0, .28, .85), (-86.0, 2.2, .26, .8), (-91.0, 2.0, .24, .75), (-94.6, 1.7, .22, .7)): mushroom(F, sg*w, U(w, z), z, r, hh)
        cowl(F, sg*3.4, U(3.4, -65.4), -65.6, pi, .28, 1.4); cowl(F, sg*2.9, U(2.9, -81.6), -81.8, pi, .24, 1.25); hosereel(F, sg*5.6, U(5.6, -67.2), -67.2, sg*pi/2, .4, .62); hosereel(F, sg*3.9, U(3.9, -83.6), -83.8, sg*pi/2, .34, .54)
        for x, z, w, l in ((4.3, -57.6, .85, 1.2), (3.2, -72.6, .85, 1.2), (2.5, -79.0, .8, 1.1), (2.6, -85.0 if False else -89.6, .8, 1.1)): hatch(F, sg*x, U(x, z), z, w, l)
        for x, z, a in ((5.7, -62.6, 1), (4.95, -71.0, 1), (4.1, -79.4, 1)):              # a low ring for each of her triples, its ready lockers
            v = U(x, z); F.lathe([(1.32, -.05), (1.32, .05), (1.22, .08), (1.0, .08)], sg*x, v-.03, z, 'y', 36, 'grey'); [ready_box(F, sg*(x-1.75), v-.01, z+e, .8, .6, .45, sg*pi/2) for e in (-.6, .6)]
        for z in (-57.8, -69.0, -82.0, -92.6): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(F, sg*(e-.22), U(e-.2, z), z, -sg*a, .95, .38)
        for z in (-60.0, -76.0, -85.2, -94.0): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(F, sg*(e-.8), U(e-.8, z), z, -sg*a, .15, .54, .78)
        charge_rack(F, sg*1.4, U(1.4, -94.4)-.01, -93.0, 4, pi/2); F.locker(sg*2.2, U(2.2, -88.2), -87.8, 1.2, .7, .5, sg*pi/2, 'grey') if False else None; [F.lathe([(0, 0), (.24, .01), (.26, .05), (.26, 1.05), (.2, 1.16), (.08, 1.2), (.08, 1.3), (0, 1.31)], sg*.5, U(0, -98.2), -98.2, 'y', 20, 'grey')]
        F.beam((sg*6.0, U(6.0, -65.2)+.2, -64.8), (sg*5.7, U(5.7, -69)+.2, -68.6), .3, .3, 'wood') if False else None
    for z, w, l in ((-90.8, .9, 1.3), (-87.2, .8, 1.1)): hatch(F, 0, U(0, z), z, w, l)
    z = -88.9; v = U(0, z); F.lathe([(.7, -.04), (.7, .07), (.56, .12), (.42, .24), (.33, .36), (.31, .74), (.37, .92), (.5, 1.0), (.5, 1.12), (.38, 1.2), (0, 1.24)], 0, v, z, 'y', 28, 'grey')
    K_.lines(F, fr(ZA-.3), fr(-95.6), 1.6, h=1.0); o = [(ME(z_)-.14, z_) for z_ in (-95.6, -97.2, -98.6)]+[(1.4, -99.7), (.5, -100.3)]; lines_on(F, whole(o), lambda x, z: U(x, z)-.01, h=1.0, every=1.3)
    z = -100.1; v = U(0, z); F.tube([(.28, v, z), (.28, v+5.4, z-1.4)], .045, 8, 'grey'); F.lathe([(.09, 0), (.09, .06), (0, .14)], .28, v+5.4, z-1.4, 'y', 10, 'grey'); [F.rod((.28+q*.5, v, z+.8), (.28, v+2.2, z-.57), .026, 6, 'grey') for q in (-1, 1)]


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------
OA = [(3.6, 11.2), (4.3, 11.8), (4.3, 20.8), (3.7, 23.0), (2.7, 24.1), (1.5, 24.5)]                      # the house at its foot, from her upper deck to the platform over it
PB = [(4.7, 17.2), (4.95, 18.0), (4.95, 21.2), (4.3, 23.6), (3.2, 24.9), (1.7, 25.5)]                    # the platform her light guns stand on
OC = [(2.7, 11.6), (3.1, 12.1), (3.1, 18.6), (2.6, 20.6), (1.6, 21.9), (.7, 22.3)]                       # the tower
PC = [(3.9, 11.6), (4.6, 12.2), (4.75, 14.4), (4.5, 16.8), (3.5, 18.2), (3.1, 18.7)]                      # the lookouts' galleries on either side of it
OD = [(2.9, 12.3), (3.2, 12.8), (3.2, 18.6), (2.7, 20.6), (1.7, 21.9), (.7, 22.3)]
OE = [(3.2, 15.4), (3.75, 15.9), (3.75, 20.0), (3.2, 21.7), (2.0, 22.9), (.8, 23.2)]                     # her compass bridge
PE = [(2.6, 11.3), (3.9, 11.6), (4.6, 12.4), (4.6, 14.6), (3.75, 15.9)]                                  # its open wings
RF = [(2.4, 11.0), (3.9, 11.4), (4.5, 12.2), (4.5, 18.8), (4.0, 21.3), (2.7, 23.2), (1.1, 23.8)]         # its roof, an open deck for lookouts and light sights


def bridge(out):
    B = P('Bridge'); out.append(B); rng = random.Random(9); y0 = U(4.3, 16)
    tier(B, OA, lambda a, b: U(a, b)-.05, B1-.05, rng, sc=((6.35, 1.75), (9.7, 1.75)), busy={(1, 6.35): (0, 2, 4), (1, 9.7): (0, 4)}, dr={1: (.06, .5, .92), 2: (.5,)}, bands=(.36, .5, .8))
    deck_plate(B, lip(mirror(OA)), B1-.03, .07, 'lino'); o = PB; deck_plate(B, mirror([(4.25, 17.0)]+PB), B1, .1, 'lino'); f = whole(PB); shield(B, f, B1-.1, B1+1.0, every=1.1); plated(B, f, B1-.05, B1+.94, 1.4); scoop(B, PB[2:], B1-.1, 1.05, 1.5, lambda x, z: (x*.84, 18+(z-18)*.86))
    B.loft([[(x*.985, B1-.11, 19+(z-19)*.985) for x, z in mirror(PB)], [(x*.87, B1-.85, 19+(z-19)*.84) for x, z in mirror(PB)]], 'grey', caps=False)
    with B.at(T(0, U(0, 24.5)+.1, 24.5)): B.door(0, 0, 0, 'z+', .7, 1.6); [B.port(q*.95, h, 0, 'z+', .15) for q in (-1, 1) for h in (1.95, 3.9)]; B.box(1.5, .05, .4, 0, 1.95, .2, .02, 'grey'); [B.tube([(q*1.35, .1, .05), (q*1.35, 6.2, .05)], .05, 7, 'grey') for q in (-1, 1)]
    for s in (1, -1):
        x, v, z, _ = A3[0]; B.lathe([(1.12, 0), (1.12, .05), (1.02, .08)], s*x, B1-.01, z, 'y', 36, 'grey'); ready_box(B, s*4.35, B1, 21.4, .8, .6, .45, s*pi/2); ready_box(B, s*.45, B1, 24.7, .7, .55, .42, 0) if s > 0 else None; glasses(B, s*4.4, B1, 19.4, s*1.4); B.locker(s*4.5, B1, 18.4, .9, .6, .4, s*pi/2, 'grey')
        [B.beam((s*x_, U(3.9, z_), z_), (s*(x_+.45), B1-.12, z_+.05), .11, .16, 'grey') for x_, z_ in ((4.32, 18.0), (4.32, 20.4))]
        raft(B, s*4.34, y0+.35, 18.9, s*pi/2, 2.1, 1.5); hosecoil(B, s*4.33, y0+1.5, 14.0, s*pi/2); [B.tube([(s*(4.33+.05), y0, z_), (s*(4.33+.05), B1-.2, z_)], .055, 7, 'grey') for z_ in (12.6, 15.4, 20.5)]
        for k in range(4): B.tube([(s*4.35, y0+2.5, 13.4+.14*k), (s*4.35, B1-.35-.1*k, 13.4+.14*k), (s*4.35, B1-.28-.1*k, 17.2)], .034, 6, 'grey')
        B.rungs(s*4.32, SD+.3, B1-.1, 16.6, 'x+' if s > 0 else 'x-', .42, .34, .11); ladderway(B, s*5.35, 13.4, SD, 15.7, B1 if False else B1-1.4, .6) if False else None
        for z_, w, h in ((14.4, 1.5, 1.5), (18.2, 1.2, 1.3)):                              # louvres let into its side over her shelter deck
            with B.at(T(s*4.31, 8.6, z_) @ RY(s*pi/2)): B.box(w, h, .07, 0, 0, 0, .02, 'grey'); [B.cube(w-.2, .05, .05, 0, -h/2+.12+.15*k, .05, 'dark') for k in range(int((h-.1)/.15))]
    # the tower: two storeys, the galleries round them for her lookouts and her light guns' sights
    tier(B, OC, B1-.02, B2-.05, rng, sc=((12.95, 1.6),), busy={(1, 12.95): (1, 3)}, dr={1: (.3, .8)}, bands=(.33, .66), gear=(1, 2)); deck_plate(B, lip(mirror(OC)), B2-.03, .06, 'lino')
    tier(B, OD, B2-.02, B3-.05, rng, sc=((15.75, 1.5),), busy={(1, 15.75): (0,)}, dr={1: (.15, .75)}, bands=(.33, .66), gear=(1, 2))
    for s in (1, -1):
        q = side(PC, s); c = q+[(s*3.0, 18.4), (s*2.7, 11.6)]; deck_plate(B, c if s > 0 else c[::-1], B2, .1, 'lino'); shield(B, q, B2-.1, B2+1.05, every=1.1); plated(B, q, B2-.05, B2+.99, 1.3); [bracket(B, (s*3.08, z), (s*x, z), B2-.1, 1.35, .06) for x, z in ((4.55, 12.4), (4.65, 14.4), (4.5, 16.4))]
        lines_on(B, side([(2.8, 11.6), (3.85, 11.6)], s), B2, h=1.0, every=1.0)
        for x, z, a in ((4.2, 13.2, 1.7), (4.35, 14.8, 1.57), (3.95, 16.9, 1.1)): glasses(B, s*x, B2, z, s*a)
        sight95(B, s*3.85, B2, 15.9, s*1.2) if False else None; voicepipes(B, s*3.35, B2, 14.0, s*pi/2, 3, 1.1); B.locker(s*3.45, B2, 12.6, .9, .6, .4, s*pi/2, 'grey')
        for i in range(2):                                                               # her flag lockers, a pigeonhole to a flag
            z = 13.4+1.35*i; B.box(.42, 1.0, 1.25, s*3.34, B1+.55, z, .03, 'grey'); [B.cube(.02, .17, .16, s*3.56, B1+.25+.21*j, z-.45+.18*k, 'dark') for j in range(4) for k in range(6)]
        for k in range(3): B.tube([(s*3.13, B1+.05, 17.6+.13*k), (s*3.13, B2-.2, 17.6+.13*k)], .032, 6, 'grey')
        B.rungs(s*3.12, B1+.3, B2, 18.2 if False else 16.6, 'x+' if s > 0 else 'x-', .4, .33, .1) if False else None
    # the round tub hung out before the tower on two struts, its screen drawn in under it
    x, z, R = 0, 23.05, 1.35; v = B2+.55; B.lathe([(0, v-1.0), (.45, v-.96), (.95, v-.62), (1.24, v-.2), (R, v), (R, v+.05)], 0, 0, z, 'y', 40, 'grey'); B.lathe([(R-.03, 0), (0, 0)], 0, v+.06, z, 'y', 36, 'lino'); f = ring_of(0, z, R-.01, .95, 2*pi-.95, 30); shield(B, f, v-.02, v+1.2, every=.9); [B.ring(R+.012, .024, 0, v+h, z, 'y', 40, 5, 'grey') for h in (.02, .62)]; B.box(1.7, .1, 1.5, 0, v, 22.2, .02, 'grey')
    B.lathe([(R+.03, v+1.16), (R+.07, v+1.2), (R+.07, v+1.42), (R+.03, v+1.46)], 0, 0, z, 'y', 40, 'grey', -.35, pi+.35) if False else None
    for s in (1, -1): B.beam((s*1.0, B1+1.2, 21.8), (s*.95, v-.5, 23.4), .1, .14, 'grey'); B.beam((s*.75, B1+.1, 24.6), (s*.8, v-.55, 23.6), .1, .12, 'grey'); B.beam((s*.77, B1+1.6, 24.35), (s*1.1, B1+1.0, 21.8), .07, .1, 'grey'); glasses(B, s*.62, v+.06, 23.4, s*.4)
    B.box(1.0, .7, .5, 0, v+.42, 22.55, .04, 'grey')
    # the open knees under her compass bridge
    B.loft([[(x*.985, B3-.12, 18+(z-18)*.985) for x, z in mirror(OE)], [(x*.86, B3-1.0, 18+(z-18)*.84) for x, z in mirror(OE)]], 'grey', caps=False)


def bridge_wings(out):
    """What stands either side of the tower's foot: the drums of her high-angle rangefinders, the great cowls that feed her fore boiler rooms, the lamps."""
    B = P('Bridge_Wings'); out.append(B)
    for s in (1, -1):
        x, z, R = s*6.05, 11.9, 1.5; b = SD; B.lathe([(1.0, b-.02), (1.0, b+.08), (.82, b+.18), (.82, 9.6), (.95, 9.85), (R, 10.5), (R, 12.7), (R+.06, 12.74), (R+.06, 12.86), (0, 12.86)], x, 0, z, 'y', 44, 'grey'); [B.ring(R+.015, .024, x, v, z, 'y', 44, 5, 'grey') for v in (10.55, 11.6)]; [B.beam((x+(R+.003)*math.sin(a), 10.5, z+(R+.003)*math.cos(a)), (x+(R+.003)*math.sin(a), 12.7, z+(R+.003)*math.cos(a)), .1, .015, 'grey') for a in [2*pi*k/8 for k in range(8)]]
        f = ring_of(x, z, R, 0, 2*pi, 28)[:-1]; shield(B, f, 12.78, 13.75, closed=True, every=1.0); arm_rf(B, x, 14.1, z, 4.6, .2, s*.9); B.lathe([(.5, 0), (.5, .08), (.3, .16), (.24, .95), (0, .95)], x, 12.86, z, 'y', 20, 'grey'); B.beam((s*4.1, 10.6, z+.4), (x-s*1.2, 10.6, z+.4), 1.1, .12, 'grey'); [B.beam((s*4.2, 9.4, z+.4+e), (x-s*.8, 10.3, z+.4+e), .09, .12, 'grey') for e in (-.5, .5)]
        for a in (s*.9, s*2.2, -s*.4):
            with B.at(T(x, 0, z) @ RY(a)): B.port(0, 12.1, R, 'z+', .14)
        with B.at(T(x, b+.14, z) @ RY(s*pi/2)): B.door(0, 0, .81, 'z+', .56, 1.5)
        with B.at(T(x, 0, z) @ RY(pi)): B.rungs(0, b+.3, 9.6, .82, 'z+', .38, .34, .1); B.rungs(0, 10.6, 12.8, R, 'z+', .38, .34, .1)
        for cx, cz, yaw, r in ((6.25, 18.0, 0, .66), (5.3, 14.9, 0, .56), (7.45, 18.2, 0, .5)):                                   # her cowls
            if cx == 5.3 or cx == 7.45: continue
            big(B, s*cx, SD, cz, r, s*.25)
        x, z, R = s*4.95, 7.7, 1.18; B.lathe([(.7, SD-.02), (.7, SD+.08), (.56, SD+.16), (.56, 9.9), (R-.06, 10.7), (R, 10.8), (R, 10.92), (0, 10.92)], x, 0, z, 'y', 36, 'grey') if False else None
        lamp60(B, s*4.45, B1, 17.7, s*1.8) if False else None
        # the steep ladders up from her shelter deck
        ladderway(B, s*5.2, 21.6 if False else 8.4, SD, 10.5, HT, .6)
        q = side([(3.6, 10.4), (5.6, 10.4), (5.6, 11.0) if False else (5.6, 10.9), (4.35, 12.2)], s)


def big(p, x, y, z, r, yaw=0.0):
    """One of the great cowls abreast her bridge: a trunk that swells into a ball, its mouth ahead."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(r*1.12, 0), (r*1.12, .08), (r*.8, .14), (r*.74, .3), (r*.74, 1.5)], 0, 0, 0, 'y', 28, 'grey'); p.ring(r*.75, .025, 0, 1.0, 0, 'y', 28, 5, 'grey'); c = Vector((0, 1.5+r*.75, .06)); n, m = 11, 28; G = []
        for i in range(n+1):
            t = i/n; a = lerp(0, pi/2, t); R = lerp(r*.74, r*1.12, math.sin(a)**1.15); o = Vector((0, 1.5+r*1.05*math.sin(a), r*.95*(1-math.cos(a)))); u, w = Vector((1, 0, 0)), Vector((0, math.sin(a), -math.cos(a))); G.append([tuple(o+u*R*math.cos(q)+w*R*math.sin(q)) for q in [2*pi*k/m for k in range(m)]])
        fwd = Vector((0, 0, 1)); o = Vector((0, 1.5+r*1.05, r*.95)); G += [[tuple(o+fwd*d+Vector((R*math.cos(q), R*math.sin(q), 0))) for q in [2*pi*k/m for k in range(m)]] for d, R in ((r*.3, r*1.16), (r*.34, r*1.2), (r*.38, r*1.16), (r*.3, r*1.08), (-r*.1, r*.9))]
        p.add([v for g in G for v in g], [(j*m+i, (j+1)*m+i, (j+1)*m+(i+1) % m, j*m+(i+1) % m) for j in range(len(G)-1) for i in range(m)], 'grey'); p.lathe([(r*.95, -r*.08), (0, -r*.1)], *o, 'z', m, 'black'); p.tube([(-r*.74, 1.2, 0), (-r*.9, 1.3, 0), (-r*.9, 1.5, 0)], .03, 6, 'dark')


def compass_bridge(out):
    """Her compass bridge: a faceted front of plate, the row of windows over it right under the roof, its wings open abaft on their knees; its roof a deck for her lookouts, screened all round."""
    B = P('Compass_Bridge'); out.append(B); o = mirror(OE); B.prism(o, B3-.02, B4-.16, 'grey', top=False, bottom=False); deck_plate(B, mirror(PE[:-1]+[(3.6, 15.9)]+[(x+.06, z+.05) for x, z in OE[2:]]), B3, .1, 'lino'); f = whole(OE[1:])
    windows(B, f, B3+2.12, .7, .57, .78, .14); [B.tube([(x*1.004, v, 19+(z-19)*1.004) for x, z in f], r, 5, 'grey') for v, r in ((B3+1.6, .045), (B3+.06, .045), (B3+.85, .022))]; plated(B, f, B3+.1, B3+1.55, 1.3)
    with B.at(T(0, B3+.05, 15.4) @ RY(pi)): [B.door(q*1.6, 0, 0, 'z+', .72, 1.75) for q in (-1, 1)]; [B.port(q*.45, 1.75, 0, 'z+', .16) for q in (-1, 1)]; B.box(.6, .9, .22, 0, .75, .1, .03, 'grey')
    # the wind deflector under the windows, the shelf before them
    q = whole([(x*1.05, 19+(z-19)*1.05) for x, z in OE[2:]]); B.tube([(x, B3+1.52, z) for x, z in q], .03, 5, 'grey'); [B.beam((x/1.05, B3+1.36, 19+(z-19)/1.05), (x, B3+1.52, z), .4, .03, 'grey') for x, z in q]
    k_ = lambda k, y: [(x*k, y, 17.4+(z-17.4)*k) for x, z in mirror(RF)]; rings_(B, [k_(*q)[::-1] for q in ((.97, B4-.28), (.99, B4-.22), (1, B4-.12), (1, B4-.02))]); B.prism([(x, z) for x, _, z in k_(.97, 0)], B4-.3, B4-.275, 'grey', top=False); B.prism([(x, z) for x, _, z in k_(.985, 0)], B4+.02, B4+.03, 'lino', bottom=False)
    f = whole(RF[1:]); shield(B, f, B4-.12, B4+1.05, every=1.1); plated(B, f, B4-.06, B4+.99, 1.3); q = whole([(x*1.05, 17.4+(z-17.4)*1.05) for x, z in RF[3:]]); [B.beam((a[0]/1.05, B4+1.02, 17.4+(a[1]-17.4)/1.05), (a[0]*1.01, B4+1.3, a[1]), .5, .03, 'grey') for a in q]; B.tube([(x*1.008, B4+1.3, z) for x, z in q], .025, 5, 'grey')
    lines_on(B, [(3.85, 11.42), (2.4, 11.06), (-2.4, 11.06), (-3.85, 11.42)], B4+.02, h=1.0, every=1.1)
    for s in (1, -1):
        w = side(PE, s); shield(B, w, B3-.1, B3+1.1, every=1.1); plated(B, w, B3-.05, B3+1.04, 1.3); [bracket(B, (s*3.18, z), (s*4.5, z), B3-.1, 1.0, .05) for z in (13.0, 14.4)]; lines_on(B, side([(1.0, 11.3), (2.5, 11.3)], s), B3, h=1.0, every=.9)
        for x, z in ((4.3, 12.8), (4.3, 14.6)): B.tube([(s*x, B3, z), (s*x, B4-.24, z)], .055, 8, 'grey')
        glasses(B, s*4.15, B3, 13.7, s*1.5, .09); glasses(B, s*3.9, B3, 12.3, s*2.1, .09); lamp60(B, s*3.2, B3, 12.1, s*2.2); voicepipes(B, s*2.9, B3, 15.0, s*pi/2, 3, 1.1); B.locker(s*2.6, B3, 14.4, .9, .6, .4, 0, 'grey')
        B.lathe([(.17, 0), (.2, .05), (.2, .38), (.13, .46), (0, .48)], s*4.05, B3+.55, 17.2, 'y', 16, 'grey'); B.lathe([(.206, .09), (.206, .33)], s*4.05, B3+.55, 17.2, 'y', 16, 'glass'); B.beam((s*3.7, B3+.51, 17.2), (s*4.3, B3+.51, 17.2), .5, .05, 'grey'); B.cube(.03, .5, 1.1, s*3.8, B3+.8, 17.7, 'black')     # her side lamps in their screens
        # on the roof: the lookouts' glasses all along its screen, the sights for her light guns, the small rangefinders
        for x, z, a in ((4.1, 12.7, 1.8), (4.15, 14.2, 1.57), (4.15, 17.9, 1.5), (3.8, 20.4, 1.0), (2.9, 22.1, .6), (1.4, 23.1, .2)): glasses(B, s*x, B4+.03, z, s*a, .09)
        sight95(B, s*3.6, B4+.03, 16.0, s*1.4); rf15(B, s*1.9, B4+.03, 21.5, s*.4, 1.6); voicepipes(B, s*.6, B4+.03, 22.9, 0, 3, 1.05); B.locker(s*3.4, B4+.03, 12.5, .9, .6, .4, s*2.4, 'grey'); lamp60(B, s*2.5, B4+.03, 12.0, s*2.6)
        B.tube([(s*4.3, B4, 19.6), (s*4.35, B4+3.4, 19.7)], .03, 6, 'grey'); B.tube([(s*2.6, B4, 23.0), (s*2.6, B4+3.0, 23.2)], .028, 6, 'grey')
    compass_stand(B, 0, B4+.03, 22.0); B.tube([(-.05, B4+.03, 11.4), (-.05, B4+4.6, 11.4)], .05, 8, 'grey'); [B.tube([(-.05+.42*math.sin(a)*c_, B4+5.0+.42*math.cos(a), 11.4+.42*math.sin(a)*q_) for a in [2*pi*k/28 for k in range(28)]], .04, 7, 'dark', closed=True) for c_, q_ in ((0, 1), (1, 0))]; [B.rod((e*.7, B4, 11.9+.5*abs(e)), (-.05, B4+3.4, 11.4), .025, 5, 'rail') for e in (-1, 1)]; B.rod((0, B4, 12.5), (-.05, B4+3.4, 11.4), .025, 5, 'rail')


DZ = 16.6                                                                                # where her main director stands


def tower_top(out):
    """The drum on her roof that carries her main director, its shuttered ports, the platform round its head; the director on it: a round house with a long hood falling away before it, its glasses, the
    arms of its rangefinder."""
    B = P('Tower_Top'); out.append(B); R = 2.12; z = DZ
    B.lathe([(R+.1, B4), (R+.1, B4+.08), (R, B4+.14), (R, 21.9), (R+.08, 21.95), (R+.55, 22.35), (R+.62, 22.4), (R+.62, 22.5), (0, 22.5)], 0, 0, z, 'y', 60, 'grey'); [B.ring(R+.014, .026, 0, v, z, 'y', 60, 5, 'grey') for v in (B4+.2, 21.0, 21.85)]; [B.beam(((R+.003)*math.sin(a), B4+.1, z+(R+.003)*math.cos(a)), ((R+.003)*math.sin(a), 21.9, z+(R+.003)*math.cos(a)), .1, .016, 'grey') for a in [2*pi*(k+.5)/14 for k in range(14)]]
    for a in (0, .42, -.42, .84, -.84, 1.5, -1.5, 2.2, -2.2):
        with B.at(T(0, 21.42, z) @ RY(a)): B.box(.62, .46, .1, 0, 0, R+.01, .02, 'grey'); B.cube(.46, .28, .02, 0, 0, R+.07, 'glass'); B.cube(.72, .04, .2, 0, .27, R+.06, 'grey'); [B.cube(.03, .28, .03, e, 0, R+.08, 'grey') for e in (-.08, .08)]
    with B.at(T(0, B4+.1, z) @ RY(pi)): B.door(0, 0, R, 'z+', .64, 1.55); B.rungs(.85, .2, 2.6, R-.18, 'z+', .38, .33, .11)
    for s in (1, -1):
        with B.at(T(0, B4+.75, z) @ RY(s*1.1)): B.box(.5, .7, .24, 0, 0, R+.1, .03, 'grey')
        with B.at(T(0, B4+.75, z) @ RY(s*1.85)): B.box(.42, .5, .2, 0, 0, R+.1, .03, 'grey'); B.tube([(.5, -.6, R+.05), (.5, 1.4, R+.05)], .035, 6, 'grey')
    f = ring_of(0, z, R+.56, .5, 2*pi-.5, 40); lines_on(B, f, 22.5, h=.9, every=1.1)
    # the director: a round house, its hood falling away ahead of it, both canvas-smooth
    r = 1.52; N = 44; v0 = 22.56; B.lathe([(r+.16, 22.5), (r+.16, 22.62), (r, 22.7)], 0, 0, z, 'y', N, 'grey'); G = []
    for v, k, zk, dz in ((22.68, 1, 1.0, 0), (23.3, 1, 1.0, 0), (24.1, 1, 1.0, 0), (24.35, 1, .98, -.02), (24.62, .97, .9, -.12), (24.85, .9, .78, -.24), (25.0, .78, .62, -.32), (25.08, .6, .46, -.36), (25.12, .34, .26, -.38)): G.append([(r*k*math.sin(a), v, z+dz+(r*zk*math.cos(a) if math.cos(a) > 0 else r*k*math.cos(a))) for a in [2*pi*i/N for i in range(N)]])
    B.loft(G, 'grey', caps=False); B.add(G[-1], [tuple(range(N))], 'grey'); [B.tube([(x*1.008, y, z+(q-z)*1.008) for x, y, q in G[i]], .024, 5, 'grey', closed=True) for i in (1, 2)]; [B.tube([(G[j][i][0]*1.004, G[j][i][1]+.004, z+(G[j][i][2]-z)*1.004) for j in range(2, 9)], .018, 4, 'grey') for i in range(0, N, 4)]
    for a in (0, .5, -.5):                                                               # its windows
        with B.at(T(0, 23.62, z) @ RY(a)): B.box(.52, .62, .12, 0, 0, r, .03, 'grey'); B.cube(.38, .46, .02, 0, 0, r+.065, 'glass'); B.cube(.6, .04, .22, 0, .34, r+.05, 'grey')
    for s in (1, -1):
        B.lathe([(.3, r-.12), (.3, r+.12), (.24, r+.16), (.24, r+.95), (.29, r+.98), (.29, r+1.3), (.2, r+1.36), (0, r+1.36)], 0, 23.5, z-.1, 'x', 22, 'grey') if s > 0 else B.lathe([(0, -r-1.36), (.2, -r-1.36), (.29, -r-1.3), (.29, -r-.98), (.24, -r-.95), (.24, -r-.16), (.3, -r-.12), (.3, -r+.12)], 0, 23.5, z-.1, 'x', 22, 'grey')
        with B.at(T(s*(r+1.12), 23.5, z+.2)): B.cube(.26, .24, .03, 0, 0, 0, 'glass'); B.cube(.32, .3, .02, 0, 0, -.02, 'dark')
        with B.at(T(0, 22.72, z) @ RY(s*2.4)): B.door(0, 0, r, 'z+', .55, 1.2)
        with B.at(T(0, 23.4, z) @ RY(s*1.95)): B.box(.4, .5, .16, 0, 0, r+.04, .03, 'grey')
        B.lathe([(.14, 0), (.14, .3), (.2, .34), (.2, .5), (0, .54)], s*.55, 24.98, z-.6, 'y', 14, 'grey')
    with B.at(T(0, 0, z) @ RY(pi)): B.rungs(0, 22.7, 24.3, r, 'z+', .38, .33, .1)
    B.tube([(.0, 25.05, z-.9), (.0, 26.1, z-.9)], .035, 7, 'grey'); B.lathe([(.05, 0), (.09, .04), (.09, .14), (0, .18)], 0, 26.08, z-.9, 'y', 10, 'dark')


# ---- her foremast ----------------------------------------------------------------------------------------------------------------------------------
FZ = 7.9


def foremast(out):
    """Her foremast of three legs abaft her tower: a stout one up straight, two spread before it; plated in at its waist for her wireless room, latticed over that; the disc of the air search aerial at its
    head, the horns of the surface set, the two long arms that slant up and out to carry her flags and aerials."""
    M_ = P('Foremast'); out.append(M_); Y1 = 26.4; a0, a1 = Vector((0, HT-.05, FZ)), Vector((0, Y1, FZ+.75)); fr_ = lambda v: a0+(a1-a0)*((v-a0.y)/(a1.y-a0.y)); b0 = lambda s: Vector((s*2.35, HT-.02, 11.1 if False else 10.75)); b1 = lambda s: Vector((s*.42, Y1-.2, FZ+1.75)); lg = lambda s, v: b0(s)+(b1(s)-b0(s))*((v-b0(s).y)/(b1(s).y-b0(s).y))
    M_.tube([a0, a1], .23, 18, 'grey'); M_.lathe([(.5, 0), (.5, .08), (.3, .24)], *a0, 'y', 20, 'grey')
    for s in (1, -1): M_.tube([b0(s), b1(s)], .2, 16, 'grey'); M_.lathe([(.42, 0), (.42, .08), (.28, .24)], *b0(s), 'y', 20, 'grey')
    A = [lambda v: lg(1, v), lambda v: lg(-1, v), fr_]; o = lambda v, k=1.0: [(q.x*k, v, q.z) for q in [lg(1, v)+Vector((.02, 0, .12)), lg(-1, v)+Vector((-.02, 0, .12)), fr_(v)+Vector((-.26, 0, -.14)), fr_(v)+Vector((.26, 0, -.14))]]
    lv = (12.9, 14.4); lw = (17.4, 19.2, 20.9, 22.5, 24.2, 25.7)
    for zz in (lv, lw):
        for v0, v1 in zip(zz, zz[1:]):
            for i, j in ((0, 1), (1, 2), (2, 0)): M_.rod(A[i](v0), A[j](v1), .042, 6, 'grey'); M_.rod(A[j](v0), A[i](v1), .042, 6, 'grey'); M_.rod(A[i](v1), A[j](v1), .06, 6, 'grey')
    y0, y1 = 14.4, 17.4; vs = [lerp(y0, y1, i/2) for i in range(3)]; rings_(M_, [o(v) for v in vs]); M_.add(o(y0), [(0, 1, 2, 3)[::-1]], 'grey'); [M_.tube(o(v, 1.01), .028, 5, 'grey', closed=True) for v in vs]        # the wireless room
    for s in (1, -1):
        p, q = lg(s, 15.9)+Vector((s*.02, 0, .12)), fr_(15.9)+Vector((s*.26, 0, -.14)); d = q-p; ang = math.atan2(s*abs(d.z), -abs(d.x)*0-0 if False else -d.x*s*0+.0) if False else math.atan2(abs(d.z)*s, -abs(d.x)); n = Vector((math.sin(ang), 0, math.cos(ang)))
        for u, v, w, h in ((.3, 16.5, .6, .5), (.72, 16.4, .5, .45), (.5, 15.2, .55, .5)): c = p+(q-p)*u; M_.push(T(c.x+n.x*.03, v, c.z+n.z*.03) @ RY(ang)); M_.box(w, h, .08, 0, 0, 0, .06, 'grey'); M_.box(w*.74, h*.66, .04, 0, 0, .05, .03, 'dark'); M_.pop()
        [M_.lathe([(.23, -.1), (.25, -.08), (.25, .08), (.23, .1)], *lg(s, v), 'y', 16, 'grey') for v in (12.4, 20.9)]
    with M_.at(T(0, 0, lg(1, 15.9).z+.13)): [M_.port(e, 16.5, 0, 'z+', .14) for e in (-.8, 0, .8)]; M_.box(.5, .45, .12, -.4, 15.3, 0, .03, 'grey'); M_.box(.5, .45, .12, .55, 15.3, 0, .03, 'grey')
    # its stages: round the wireless room's roof, the signalmen's, the surface set's
    for y, w, l0, l1 in ((17.45, 1.95, FZ-1.0, 11.1), (22.55, 1.35, FZ-.9, 11.3), (24.25, 1.05, FZ+.6, 12.1)):
        q = [(w*.7, l0), (w, l0+.4), (w, l1-.5), (w*.65, l1)]; deck_plate(M_, mirror(q), y, .09, 'grey'); [lines_on(M_, side(q, s), y, h=.9, wires=2, every=1.0) for s in (1, -1)]; [M_.beam((s*w*.85, y-.06, zz), (s*.5, y-1.1, FZ+1.2), .07, .11, 'grey') for s in (1, -1) for zz in (l0+.8, l1-.6)]
    horns22(M_, 0, 24.25, 11.45); [glasses(M_, s*1.05, 22.55, 10.6, s*1.2) for s in (1, -1)]; [glasses(M_, s*1.5, 17.45, 7.6, s*2.4) for s in (1, -1)]; lamp60(M_, 0, 17.45, 7.3 if False else 10.6, 0); lamp60(M_, 0, 22.55, 7.45, pi)
    z = FZ+1.15; M_.lathe([(.4, 25.9), (.5, 26.0), (1.45, 26.52), (1.6, 26.6), (1.6, 26.7), (0, 26.7)], 0, 0, z, 'y', 44, 'grey'); [M_.ring(1.61, .025, 0, v, z, 'y', 44, 5, 'grey') for v in (26.6, 26.7)]; M_.lathe([(.55, 0), (.55, .1), (.28, .2), (.22, .8), (.36, .86), (.36, .96), (0, .96)], 0, 26.7, z, 'y', 24, 'grey'); radar21(M_, 0, 27.4, z+.6, 3.3, 1.9); f = ring_of(0, z, 1.54, 1.0, 2*pi-1.0, 22); lines_on(M_, f, 26.7, h=.7, wires=1, every=1.0)
    for s in (1, -1):                                                                    # the slanting arms
        a, b = Vector((s*.4, 22.9, FZ+.7)), Vector((s*7.4, 26.9, FZ-.9)); at = lambda t: a+(b-a)*t; M_.tube([a, b], .1, 10, 'grey', r1=.06) if False else M_.tube([a, at(.5), b], .085, 9, 'grey'); M_.rod((s*.3, 25.9, FZ+.8), tuple(at(.52)), .05, 7, 'grey'); [M_.lathe([(.02, 0), (.06, -.06), (.06, -.2), (0, -.25)], *(at(t)-Vector((0, .07, 0))), 'y', 8, 'dark') for t in (.3, .45, .6, .75, .88, .98)]
        us.yard_on(M_, 21.2, FZ-.1, 4.2, .08, (.4, .65, .9)) if s > 0 else None; M_.rod((s*3.8, 21.2, FZ-.1), (0, 23.6, FZ+.3), .014, 4, 'rail'); M_.beam((s*7.38, 26.8, FZ-.9), (s*7.38, 27.5, FZ-.9), .04, .04, 'grey'); M_.lathe([(0, 0), (.08, .02), (.08, .08), (0, .11)], s*7.38, 27.5, FZ-.9, 'y', 8, 'dark')
    M_.tube([(0, 26.7, FZ+.05), (0, 32.2, FZ-.25)], .06, 9, 'grey'); M_.rod((0, 29.6, FZ-.1), (0, 26.75, FZ-.3+.9), .02, 5, 'rail'); us.yard_on(M_, 30.4, FZ-.18, 1.5, .035, (.5, .9)); v = HT+.6
    while v < 26: p = fr_(v); M_.tube([(-.17, v, p.z-.12), (-.17, v, p.z-.38), (.17, v, p.z-.38), (.17, v, p.z-.12)], .013, 4, 'rail'); v += .36


# ---- her funnel and the house under it ---------------------------------------------------------------------------------------------------------
HH = [(4.4, -30.7), (4.8, -30.2), (4.8, 10.9), (4.4, 11.4)]
FAFT, FFWD = table([(HT, -5.7), (12, -6.3), (14.5, -7.3), (17.6, -8.4), (20.4, -9.1)]), table([(HT, 3.4), (12, 2.5), (14, 1.15), (15.6, .25), (17.6, -.35), (20.4, -.9)])
FW, YT, SL, BL = 2.42, 17.7, 2.45, 2.0


def funnel_house(out):
    """The long house on her shelter deck that takes her uptakes' feet, her galleys and her aeroplanes' workshops; the clutter on its roof."""
    A = P('Funnel_House'); out.append(A); o = mirror(HH); A.prism(o, SD-.05, HT-.05, 'grey', top=False, bottom=False); deck_plate(A, lip(o), HT, .1, 'lino'); A.tube([(x*1.002, SD+.05, z) for x, z in o], .045, 5, 'grey', closed=True); rng = random.Random(4); a, b = HH[1], HH[2]
    dr = (.03, .11, .2, .33, .45, .56, .68, .8, .93); doors(A, a, b, SD+.1, dr, .66, 1.6); lit(A, a, b, 9.05, 1.7, .15, skip=(0, 1, 3, 5, 8, 10, 13, 14, 16, 19, 22)); wall_gear(A, a, b, SD+.1, HT-.12, [(t, .02) for t in dr], rng, rich=1.4); [A.tube([(s*4.815, 9.72-.12*k, z) for z in (-29.6, 10.4)], .034, 6, 'grey') for s in (1, -1) for k in range(3)]
    with A.at(T(0, SD+.1, HH[0][1]) @ RY(pi)): [A.door(q*2.6, 0, 0, 'z+', .66, 1.6) for q in (-1, 1)]; [A.port(q*e, 1.85, 0, 'z+', .15) for q in (-1, 1) for e in (1.2, 3.6)]
    for i in range(16): z = -29.0+2.6*i; [A.beam((s*4.805, SD, z), (s*4.805, HT-.1, z), .09, .02, 'grey') for s in (1, -1)]
    for s in (1, -1):
        for z, w, h_ in ((4.6, 2.4, 1.3), (-3.6, 2.4, 1.3), (-9.0, 2.0, 1.3)):              # the screened intakes of her boiler rooms
            with A.at(T(s*4.82, 8.1, z) @ RY(s*pi/2)): A.box(w, h_, .06, 0, 0, 0, .02, 'grey'); [A.cube(w-.2, .04, .05, 0, -h_/2+.15+.14*k, .04, 'dark') for k in range(int(h_/.14)-1)]; [A.cube(.035, h_-.14, .07, -w/2+.2+.3*k, 0, .05, 'dark') for k in range(int(w/.3))]
        for z0, z1 in ((-30.0, -27.4), (-21.6, -15.4), (-1.6, 3.6)): n = max(1, round((z1-z0)/2.4)); lines_on(A, side([(4.72, lerp(z0, z1, i/n)) for i in range(n+1)], s), HT, h=.95, every=1.4)
        for x, z, a_, k in ((3.65, -9.0, 1.57, 1.1), (3.65, 1.0, 1.57, 1.1), (3.4, -16.6, 1.57, 1.1), (1.6, 7.0 if False else -10.4, pi, 1.0)): blower(A, s*x, HT, z, s*a_ if a_ != pi else pi, 1.0*k, 1.1*k, 1.1*k)
        for x, z, r, h in ((4.1, -21.2, .3, .95), (2.0, -28.2, .3, .9), (3.9, -14.4, .28, .85), (1.5, 9.6, .26, .8), (4.2, 3.0, .28, .85)): mushroom(A, s*x, HT, z, r, h)
        A.locker(s*3.4, HT, -27.0, 1.2, .7, .45, 0, 'grey'); hatch(A, s*2.4, HT, -26.3, .85, 1.2); A.rungs(s*4.81, SD+.3, HT, -12.6, 'x+' if s > 0 else 'x-', .42, .34, .11); A.rungs(s*4.81, SD+.3, HT, -25.4, 'x+' if s > 0 else 'x-', .42, .34, .11); raft(A, s*4.84, SD+.35, -20.0, s*pi/2, 2.0, 1.5); raft(A, s*4.84, SD+.35, 1.6, s*pi/2, 2.0, 1.5); hosecoil(A, s*4.83, SD+1.5, -6.4, s*pi/2)


def funnel(out):
    """Her one great funnel: the uptakes of all her boilers drawn together in one long trunk that climbs aft over her house and sweeps up into it, its head cut on a slope under a black cap; the steam
    pipes that follow the sweep of it."""
    A = P('Funnel'); out.append(A); N = 64; base = oval(1, 1, N, .3); yt, sl, bl = YT, SL, BL; s_ = lambda y: sl*max(0, min(1, (y-12.6)/(yt-bl-12.6))) if y < yt-bl else sl
    def ring(y, k=1.0, e=0.0):
        a, b = FAFT(y), FFWD(y); c, l = (a+b)/2, (b-a)/2; return [(x*(FW*k+e), y+s_(y)*(q+1)/2, c+q*(l*k+e)-.05*s_(y)*(q+1)/2) for x, q in base]
    ys = [HT+.15, 11, 12, 12.9, 13.8, 14.7, yt-bl]; A.loft([ring(HT-.03, 1.03), ring(HT+.08, 1.03)]+[ring(y) for y in ys], 'grey', caps=False); A.loft([ring(yt-bl), ring(yt-bl, 1, .035), ring(yt-.16, 1, .035), ring(yt-.1, 1, .12), ring(yt, 1, .12), ring(yt+.02, 1, 0), ring(yt-.12, .965), ring(yt-1.5, .95)], 'black', caps=False); A.loft([ring(yt-1.56, .955), ring(yt-1.5, .955)], 'black')
    A.tube(ring(yt-bl, 1, .045), .035, 5, 'grey', closed=True); [A.tube(ring(v, 1, .012), .024, 5, 'grey', closed=True) for v in (11.0, 12.4, 13.8, 14.8)]; [A.tube(ring(v, 1, .05), .02, 4, 'black', closed=True) for v in (yt-1.35, yt-.7)]
    for i in range(0, N, 5): p = [ring(v, 1, .006)[i] for v in ys]; [A.beam(a, b, .07, .014, 'grey') for a, b in zip(p, p[1:])]
    c, l = (FAFT(yt)+FFWD(yt))/2, (FFWD(yt)-FAFT(yt))/2; hy = lambda q: yt+sl*(q+1)/2; cz = lambda q: c+q*l-.05*sl*(q+1)/2
    for e in [lerp(-.9, .9, i/13) for i in range(14)]: x = FW*max(0, 1-abs(e)**2.6)**(1/2.6)*.95; A.beam((-x, hy(e)-.22, cz(e)), (x, hy(e)-.22, cz(e)), .05, .15, 'black')
    for u in (-.5, 0, .5): x = max(0, 1-abs(u)**2.6)**(1/2.6)*.94; A.beam((u*FW, hy(-x)-.22, cz(-x)), (u*FW, hy(x)-.22, cz(x)), .05, .15, 'black')
    [A.tube([(FW*u, hy(q_)+.12+.75*(1-q_*q_*1.1), cz(q_*.94)) for q_ in [lerp(-.94, .94, i/14) for i in range(15)]], .03, 5, 'black') for u in (-.4, .4)]; [A.tube([(FW*.96*math.cos(t), hy(q_)+.1+.62*math.sin(t), cz(q_)) for t in [pi*i/12 for i in range(13)]], .03, 5, 'black') for q_ in (-.6, -.2, .2, .6)]            # the hoops over her head
    for t, rr, tp in ((.2, .1, 17.6), (2.75, .13, 17.4), (-2.75, .13, 17.4), (1.3, .1, 15.4), (-1.3, .1, 15.4), (2.0, .1, 14.6), (-2.0, .1, 14.6)):       # pipes up its after end and its sides
        i = min(range(N), key=lambda i: abs((math.atan2(base[i][0], base[i][1])-t+pi) % (2*pi)-pi)); nx, nz = math.sin(t), math.cos(t); y0 = 16.0 if abs(t) < 1 else HT+.02
        def g(v): u = (v-y0)/(tp-y0); w = lerp(y0, min(tp, yt-.1), u); p = ring(w)[i]; return (p[0]+nx*(rr+.12), p[1] if u < 1 else p[1]+.5, p[2]+nz*(rr+.12))
        q = [g(lerp(y0, tp, k/9)) for k in range(10)]; A.tube(q, rr, 10, 'grey'); A.ring(rr+.015, .026, *q[-1], 'y', 12, 4, 'grey'); [(A.beam(q[k], (q[k][0]-nx*(rr+.14), q[k][1], q[k][2]-nz*(rr+.14)), .08, .08, 'grey'), A.ring(rr+.015, .024, *q[k], 'y', 12, 4, 'grey')) for k in (2, 5, 7)]
    for y in (11.7, yt-bl-.7): [A.tube([(x, yy, z) for x, yy, z in ring(y, 1, .16)[i:i+8]], .018, 4, 'rail') for i in range(3, N-6, 11)]
    k = min(range(N), key=lambda i: abs(base[i][0]-.35)+(9 if base[i][1] > 0 else 0)); v = HT+.4
    while v < yt-.2: p = ring(v)[k]; A.tube([(p[0]-.17, p[1], p[2]+.02), (p[0]-.17, p[1], p[2]-.16), (p[0]+.17, p[1], p[2]-.16), (p[0]+.17, p[1], p[2]+.02)], .014, 4, 'rail'); v += .35
    # the trunk: out of the house before it, aft in one long back, up into its front
    from hullform import spline
    W = 2.28; M = 44; C = [(10.0, 11.12, 1.05), (9.0, 11.13, 1.17), (7.4, 11.24, 1.26), (5.6, 11.5, 1.33), (4.0, 11.98, 1.4), (2.7, 12.8, 1.46), (1.6, 13.95, 1.46), (.6, 15.15, 1.34), (-.5, 16.2, 1.12), (-1.7, 17.0, .8)]; d_ = [0.0]
    for p, q in zip(C, C[1:]): d_.append(d_[-1]+math.dist(p[:2], q[:2]))
    fz, fy, fh = (spline(d_, [p[k] for p in C]) for k in range(3)); G = []; e_ = .68
    def sec(u, k=1.0):
        a, b_ = Vector((0, fy(u-.02), fz(u-.02))), Vector((0, fy(u+.02), fz(u+.02))); g = (b_-a).normalized(); up = Vector((0, -g.z, g.y)); c0 = Vector((0, fy(u), fz(u))); h = fh(u); return [tuple(c0+Vector((W*k*(abs(math.cos(t))**e_)*math.copysign(1, math.cos(t)), 0, 0))+up*(h*k*(abs(math.sin(t))**e_)*math.copysign(1, math.sin(t)))) for t in [2*pi*i/M for i in range(M)]]
    G = [sec(.02, .93)]+[sec(lerp(.1, d_[-1]-.02, i/34)) for i in range(35)]; V = [p for g in G for p in g]; A.add(V, [(j*M+i, (j+1)*M+i, (j+1)*M+(i+1) % M, j*M+(i+1) % M)[::-1] for j in range(len(G)-1) for i in range(M)], 'grey'); A.add([(x, y, z+.02) for x, y, z in G[0]], [tuple(range(M))], 'grey'); [A.tube(sec(u, 1.006), .028, 5, 'grey', closed=True) for u in [lerp(.5, d_[-1]-2.4, i/7) for i in range(8)]]; top = table(sorted((g[M//4][2], g[M//4][1]) for g in G))
    for s in (1, -1):
        for d, rr, z1, v1 in ((.0, .15, .1, 17.0), (.42, .1, 1.6, 15.2)):                    # the steam pipes along its flank, up with the sweep of it
            q = [(s*(W+.14+rr), HT+.3 if False else 10.4, 9.4), (s*(W+.14+rr), 10.9-d, 8.4), (s*(W+.14+rr), 11.5-d, 6.0), (s*(W+.14+rr), 12.3-d, 4.0), (s*(W+.14+rr), 13.6-d, 2.4), (s*(W+.12+rr), v1-1.0, z1+.9), (s*(W+.1+rr), v1, z1+.2), (s*(W+.08+rr), v1+1.1, z1-.1)]; A.tube(q, rr, 11, 'grey'); A.ring(rr+.015, .026, *q[-1], 'y', 12, 4, 'grey'); [A.beam(p, (p[0]-s*(rr+.16), p[1], p[2]), .08, .08, 'grey') for p in q[1:7]]
        for k in range(12): z = 9.4-.62*k; y = top(z)+.02; A.tube([(s*1.0-.18, y, z), (s*1.0-.18, y+.14, z+.04), (s*1.0+.18, y+.14, z+.04), (s*1.0+.18, y, z)], .015, 4, 'rail')
        A.tube([(s*1.6, top(z)+.62, z) for z in [lerp(9.4, 2.4, i/10) for i in range(11)]], .02, 5, 'rail'); [A.rod((s*1.6, top(z)-.05, z), (s*1.6, top(z)+.62, z), .018, 4, 'rail') for z in [lerp(9.4, 2.4, i/5) for i in range(6)]]
        with A.at(T(s*(W-.02), 11.2, 7.4) @ RY(s*pi/2)): A.box(1.3, .8, .06, 0, 0, 0, .02, 'grey'); [A.lathe([(.03, 0), (.02, .03), (0, .035)], e*.55, f_*.32, .03, 'z', 6, 'grey') for e in (-1, 0, 1) for f_ in (-1, 1)]


# ---- lamps, directors and light guns about her funnel -----------------------------------------------------------------------------------------------
def pan(A, x, z, v, b, R, r=.62, rungs=True):
    """A round pan on a stout pedestal: her lamps', her directors'."""
    A.lathe([(r+.2, b-.02), (r+.2, b+.07), (r, b+.16), (r, v-.95), (R-.06, v-.16), (R, v-.1), (R, v), (0, v)], x, 0, z, 'y', 42, 'grey'); [A.ring(r+.014, .024, x, q, z, 'y', 32, 5, 'grey') for q in (b+.8, v-.98)]
    if rungs:
        with A.at(T(x, 0, z) @ RY(pi)): A.rungs(0, b+.3, v-.3, r+.02, 'z+', .36, .34, .1)
    f = ring_of(x, z, R-.03, .5, 2*pi-.5, 32); shield(A, f, v-.05, v+1.05, every=1.0); plated(A, f, v, v+.99, 1.2)


def lamps(out):
    A = P('Searchlight_Towers'); out.append(A)
    for s in (1, -1): x, z = s*3.35, -12.9; pan(A, x, z, LP, HT, 1.42); A.lathe([(.62, 0), (.62, .06), (.5, .1), (.42, .5), (.52, .56), (.52, .66), (0, .66)], x, LP-.01, z, 'y', 28, 'grey'); LAMPS.append(('sl_jpn110', x, LP+.66, z, s))
    pan(A, 0, -19.2, LP+.5, HT, 1.5, .8); A.lathe([(.62, 0), (.62, .06), (.5, .1), (.42, .5), (.52, .56), (.52, .66), (0, .66)], 0, LP+.49, -19.2, 'y', 28, 'grey'); LAMPS.append(('sl_jpn110', 0, LP+1.16, -19.2, -1))
    with A.at(T(0, HT+.1, -19.2) @ RY(0)): A.door(0, 0, .79, 'z+', .56, 1.35)
    # the drum abaft her funnel: the stand her light guns were controlled from
    A.lathe([(1.25, HT-.02), (1.25, 11.9), (1.32, 11.95), (1.32, 12.05), (0, 12.05)], 0, 0, -14.6, 'y', 44, 'grey'); [A.ring(1.262, .024, 0, v, -14.6, 'y', 44, 5, 'grey') for v in (HT+.08, 11.1)]; f = ring_of(0, -14.6, 1.28, .5, 2*pi-.5, 30); shield(A, f, 12.0, 12.95, every=1.0); [sight95(A, s*.55, 12.05, -14.4, s*1.3) for s in (1, -1)]
    with A.at(T(0, HT+.1, -14.6) @ RY(pi)): A.door(-.0, 0, 1.24, 'z+', .56, 1.45)
    for s in (1, -1):                                                                    # her high-angle directors, abreast her funnel
        x, z = s*5.2, -1.6 if False else 1.2; pan(A, x, z, HD, HT, 1.62, .78); ha_director(A, x, HD, z, s*pi/2) if False else director94(A, x, HD, z, s*.35)


KD = [(2.55, 2.4), (3.9, 2.35), (4.9, 1.9), (5.35, .9), (5.35, -.9), (4.9, -1.9), (3.9, -2.35), (2.55, -2.4)]


def gun_platforms(out):
    A = P('Gun_Platforms'); out.append(A)
    for s in (1, -1):
        for x, v, zc, _ in A2:
            o = side([(q, zc+z) for q, z in KD], s); deck_plate(A, o, PA, .1, 'lino'); f = o[1:-1]; shield(A, f, PA-.1, PA+.95, every=1.0); plated(A, f, PA-.05, PA+.89, 1.2); A.lathe([(.74, 0), (.74, .05), (.66, .07)], s*x, PA-.01, zc, 'y', 28, 'grey')
            for e in (-1.7, 0, 1.7): A.beam((s*2.6, PA-.18, zc+e), (s*5.2, PA-.18, zc+e), .08, .18, 'grey'); A.beam((s*4.7, HT+.1, zc+e), (s*5.2, PA-.14, zc+e), .09, .11, 'grey')
            [A.tube([(s*2.8, HT-.02, zc+e), (s*2.8, PA-.1, zc+e)], .08, 9, 'grey') for e in (-2.0, 2.0)]; [ready_box(A, s*3.2, PA, zc+e, .7, .55, .42, 0) for e in (-1.8, 1.8)]; [A.locker(s*4.75, PA, zc+e*1.5, .7, .6, .36, s*(pi/2-e*.5), 'grey') for e in (-1, 1)]; A.rungs(s*3.6, HT, PA, zc-2.4, 'z-', .38, .34, .1)
        x, v, z, _ = A3[2]; R = 1.75; b = HT; A.lathe([(R-.08, v-.18), (R, v-.1), (R, v), (0, v)], s*x, 0, z, 'y', 44, 'grey'); A.lathe([(R-.05, .035), (0, .035)], s*x, v, z, 'y', 40, 'lino'); f = ring_of(s*x, z, R-.03, .5, 2*pi-.5, 34); shield(A, f, v-.05, v+1.0, every=1.0); plated(A, f, v, v+.94, 1.2); A.lathe([(1.12, 0), (1.12, .05), (1.02, .08)], s*x, v-.01, z, 'y', 34, 'grey')
        q = [(s*x+e*.95, z+f_*.95) for e in (-1, 1) for f_ in (-1, 1)]; [A.beam((a, b-.02, c), (a, v-.12, c), .12, .12, 'grey') for a, c in q]; [A.rod((q[i][0], b+.1, q[i][1]), (q[j][0], v-.25, q[j][1]), .035, 6, 'grey') for i, j in ((0, 1), (1, 0), (2, 3), (3, 2), (0, 2), (2, 0), (1, 3), (3, 1))]; A.rungs(s*x, b+.2, v, z-R+.02, 'z-', .38, .34, .1)
        x, v, z, _ = A3[1]; f = ring_of(s*x, z, 1.7, *((.25, pi-.25) if s > 0 else (pi+.25, 2*pi-.25)), 24); shield(A, f, SD-.02, SD+.95, every=1.0); A.lathe([(1.12, 0), (1.12, .05), (1.02, .08)], s*x, SD-.01, z, 'y', 34, 'grey'); [ready_box(A, s*(x-1.1), SD, z+e, .8, .6, .45, 0) for e in (-1.9, 1.9)]


# ---- her boats, her deck gear amidships ---------------------------------------------------------------------------------------------------------------
def boats(out):
    """Two launches on chocks along her shelter deck, a cutter over each on skid beams out from the house; the cutters at their davits abreast her foremast."""
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        z = -22.6 if False else -23.6; us.launch(A, s*7.05, SD+1.35, z, 10.6, 2.7, 1.45, cover=True); [A.beam((s*6.1, SD+.45, z+e), (s*8.0, SD+.45, z+e), .2, .85, 'wood') for e in (-3.0, 0, 3.0)]
        for e in (-3.3, 0, 3.3): zz = z+e; A.beam((s*4.7, HT-.12, zz), (s*8.35, HT-.12, zz), .16, .22, 'grey'); A.tube([(s*8.3, SD, zz), (s*8.3, HT-.2, zz)], .09, 10, 'grey'); A.lathe([(.22, 0), (.22, .05), (.13, .12)], s*8.3, SD, zz, 'y', 14, 'grey'); A.beam((s*4.85, HT-1.2, zz), (s*6.0, HT-.2, zz), .08, .1, 'grey')
        A.beam((s*8.3, HT-.12, z-3.4), (s*8.3, HT-.12, z+3.4), .14, .2, 'grey'); A.whaleboat(s*6.9, HT+.75, z, L=9.0, B=2.4, H=1.15, yaw=0, cover=True); [A.beam((s*6.1, HT+.22, z+e), (s*7.7, HT+.22, z+e), .14, .5, 'wood') for e in (-2.6, 2.6)]
        z = 8.9 if False else -6.9; None
        z, l = 11.2, 8.2; xb = s*(ME(z)-.15); v = SD+1.35; A.whaleboat(xb, v, z, L=l, B=2.2, H=1.05, yaw=0, cover=s < 0, gripes=(-2.0, 2.0))
        for e in (-l*.36, l*.36):
            a = s*(ME(z)-1.45); t = SD; q = [(a, t, z+e), (a, t+2.7, z+e), (a+s*.05, t+3.5, z+e), (a+s*.3, t+4.05, z+e), (a+s*.75, t+4.3, z+e), (xb+s*.05, t+4.28, z+e)]; A.tube(q, .1, 10, 'grey'); A.lathe([(.27, 0), (.27, .08), (.17, .24), (.16, .95), (0, .95)], a, t, z+e, 'y', 16, 'grey'); A.lathe([(.06, 0), (.12, -.06), (.12, -.26), (0, -.31)], xb, t+4.23, z+e, 'y', 10, 'dark')
            [A.rod((xb+k, t+3.94, z+e), (xb+k, v+1.05, z+e*.96), .013, 4, 'rail') for k in (-.06, .06)]; A.box(.15, .26, .14, xb, v+1.15, z+e*.96, .02, 'dark'); A.beam((a, v+.35, z+e*.7), (xb+s*.1, v+.2, z+e*.7), .12, .14, 'wood'); A.beam((a, t, z+e*.7), (a, v+.4, z+e*.7), .1, .1, 'grey')
        A.rod((s*(ME(z)-1.45), SD+3.5, z-l*.36), (s*(ME(z)-1.45), SD+3.5, z+l*.36), .014, 4, 'rail')


def waist(out):
    A = P('Waist'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((5.6, 6.4, .32, .95), (6.0, -4.0, .3, .9), (6.2, -6.8, .32, .95), (5.5, -16.6, .3, .9), (7.6, -31.4 if False else -17.2, .28, .85), (5.6, 4.0, .28, .85)): mushroom(A, s*x, SD, z, r, h)
        for x, z, w, l in ((6.0, -15.0 if False else -5.4, .85, 1.2), (7.4, 6.0, .85, 1.2), (6.3, -18.2, .85, 1.2)): hatch(A, s*x, SD, z, w, l)
        hosereel(A, s*7.7, SD, -3.6, s*pi/2, .4, .62); valve(A, s*5.3, SD+.6, 5.2, 0, .12, .1, .6); A.locker(s*5.4, SD, -7.9, 1.2, .7, .5, s*pi/2, 'grey'); reload_locker(A, s*5.6, SD-.02, 8.0 if False else -26.0, 1, s) if False else None
        for z in (-14.2 if False else -19.6, 4.6): bitt(A, s*(ME(z)-.8), SD, z, 0, .14, .5, .72)


def aircraft_deck(out):
    """The deck for her aeroplanes: the rails and turntables that took them to either catapult, the columns those stand on out over her side, lockers and petrol gear along the edges."""
    A = P('Aircraft_Deck'); out.append(A)
    for x in (-5.4, -3.6, -1.8, 0, 1.8, 3.6, 5.4): A.tube([(x, SD+.005, -31.6), (x, SD+.005, ZA+.6)], .012, 4, 'brass')
    for z in (-37.4, -50.2): A.lathe([(1.5, .0), (1.5, .05), (1.42, .08), (0, .08)], 0, SD, z, 'y', 48, 'grey'); A.lathe([(1.34, .115), (0, .115)], 0, SD, z, 'y', 40, 'lino'); A.bolts(20, 1.38, 0, SD+.08, z, r=.024); [A.beam((e, SD+.11, z-1.45), (e, SD+.11, z+1.45), .09, .08, 'dark') for e in (-.34, .34)]
    for z0, z1 in ((-31.8, -35.9), (-38.9, -48.7), (-51.7, ZA+.05)): [A.beam((e, SD+.05, z0), (e, SD+.05, z1), .09, .09, 'dark') for e in (-.34, .34)]
    for s in (1, -1):
        for z in (-37.4, -50.2):
            z1 = z-.6 if z > -40 else z+4.0; [A.beam((s*1.5, SD+.05, z+e), (s*5.7, SD+.05, z1+e), .09, .09, 'dark') for e in (-.34, .34)]
        # the catapult's column on its bracket out from her side
        x, z = s*CX, CZ; b = SD; A.lathe([(1.55, b-.05), (1.55, b+.1), (1.35, b+.2), (1.25, CY-.35), (1.45, CY-.2), (1.45, CY), (0, CY)], x, 0, z, 'y', 44, 'grey'); A.bolts(24, 1.48, x, b+.1, z, r=.026); e_ = ME(z); N = 24; R = 1.9
        rim = [(CX+R*math.cos(a), z+R*math.sin(a)) for a in [lerp(-1.25, 1.25, i/N) for i in range(N+1)]]; G = []
        for t in [i/8 for i in range(9)]:
            v = lerp(SD-.12, 4.6, t); G.append([(s*max(hs(z+(rz-z)*(1-t)**.8, v)-.05, lerp(rx, hs(z+(rz-z)*(1-t)**.8, v)-.05, t**.9)), v, z+(rz-z)*(1-t)**.8) for rx, rz in rim])
        V = [p for g in G for p in g]; m = N+1; f = [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(8) for i in range(N)]; A.add(V, f if s > 0 else [q[::-1] for q in f], 'grey'); c = [(s*rx, rz) for rx, rz in rim]+[(s*(e_-.4), rim[-1][1]), (s*(e_-.4), rim[0][1])]; deck_plate(A, c if s > 0 else c[::-1], SD+.012, .12, 'grey'); [A.tube([(p[0]+s*.012, p[1], p[2]) for p in (G[j][i] for j in range(9))], .02, 4, 'grey') for i in (5, 9, 12, 15, 19)]
        for z in (-33.0, -46.6, -53.8): A.locker(s*(ME(z)-1.1), SD, z if z != -46.6 else -48.6, 1.5, .8, .6, s*pi/2, 'grey')
        for x, z, r, h in ((6.9, -51.4, .3, .9), (4.6, -54.6, .28, .85), (6.0, -33.6, .3, .85)): mushroom(A, s*x, SD, z, r, h)
        hatch(A, s*3.2, SD, -44.4, .95, 1.3); hatch(A, s*4.6, SD, -33.4, .9, 1.2); hosereel(A, s*6.6, SD, -54.6, s*pi/2, .4, .62); A.lathe([(.28, 0), (.28, .9), (.2, 1.0), (.08, 1.04), (.08, 1.12), (0, 1.12)], s*7.4, SD, -52.8, 'y', 18, 'grey')
        lines_on(A, side([(3.1, ZA+.1), (5.6, ZA+.1), (ME(ZA)-.1, ZA+.1)], s), SD, h=.95, every=1.4)
    # her spare floats and wings on their racks before the mast
    for s in (1, -1): A.lathe([(0, -3.1), (.12, -2.9), (.3, -2.0), (.36, -.6), (.36, .8), (.28, 2.2), (.1, 3.0), (0, 3.1)], s*3.3, SD+.75, -44.0 if False else -53.6, 'x' if False else 'z', 18, 'grey') if False else None


# ---- her mainmast and her crane -------------------------------------------------------------------------------------------------------------------------
MZ = -28.7


def mainmast(out):
    """Her mainmast: a post up straight with two legs spread before it, latticed; its stages, the yard with its drooping arms, the pole over it with the two that slant up; abaft it the king post of the
    crane, its bent jib reaching aft over her aeroplanes."""
    M_ = P('Mainmast'); out.append(M_); b = HT; J = 24.6; a0, a1 = Vector((0, b-.05, MZ)), Vector((0, 26.2, MZ-.35)); fr_ = lambda v: a0+(a1-a0)*((v-a0.y)/(a1.y-a0.y)); lg = lambda s, v: Vector((s*lerp(2.05, .38, (v-b)/(J-b)), v, lerp(-25.3 if False else -26.0, MZ+.75, (v-b)/(J-b)))); M_.tube([a0, a1], .27, 18, 'grey'); M_.lathe([(.56, 0), (.56, .08), (.36, .26)], *a0, 'y', 20, 'grey')
    for s in (1, -1): M_.tube([lg(s, b-.02), lg(s, J)], .2, 14, 'grey'); M_.lathe([(.4, 0), (.4, .08), (.26, .22)], *lg(s, b), 'y', 18, 'grey')
    A = [lambda v: lg(1, v), lambda v: lg(-1, v), fr_]; lv = (10.6, 13.0, 15.2, 17.3, 19.3, 21.2, 23.0, 24.5)
    for v0, v1 in zip(lv, lv[1:]):
        for i, j in ((0, 1), (1, 2), (2, 0)): M_.rod(A[i](v0), A[j](v1), .04, 6, 'grey'); M_.rod(A[j](v0), A[i](v1), .04, 6, 'grey'); M_.rod(A[i](v1), A[j](v1), .06, 6, 'grey')
    # the plated box at its waist, its stages
    o = lambda v: [(q.x, v, q.z) for q in [lg(1, v)+Vector((0, 0, .06)), lg(-1, v)+Vector((0, 0, .06)), fr_(v)+Vector((-.3, 0, -.12)), fr_(v)+Vector((.3, 0, -.12))]]; rings_(M_, [o(17.3), o(18.3), o(19.3)]); M_.add(o(17.3), [(3, 2, 1, 0)], 'grey'); [M_.tube(o(v), .026, 5, 'grey', closed=True) for v in (17.3, 18.3, 19.3)]
    for y, w, l0, l1 in ((15.25, 1.75, MZ-.9, -25.7), (19.35, 1.6, MZ-1.1, -26.0), (J+.1, 1.35, MZ-1.2, MZ+1.8)):
        q = [(w*.65, l0), (w, l0+.45), (w, l1-.45), (w*.65, l1)]; deck_plate(M_, mirror(q), y, .08, 'grey'); [lines_on(M_, side(q, s), y, h=.9, wires=2, every=1.0) for s in (1, -1)]; [M_.beam((s*w*.85, y-.06, (l0+l1)/2+e), (s*.5, y-1.1, MZ+.7+e*.4), .07, .1, 'grey') for s in (1, -1) for e in (-.6, .7)]
    [glasses(M_, s*1.3, 19.35, -27.0, s*1.8) for s in (1, -1)]; lamp60(M_, 0, 15.25, -26.3, 0); lamp60(M_, 0, J+.1, MZ+1.2, 0); ladder13(M_, 0, 21.0, fr_(22.5).z-.4, 3.4, .85, pi)
    y = 25.4; z = MZ+.35                                                                  # the yard: plate arms that droop a little to their ends
    for s in (1, -1):
        V = [(s*.25, y-.75, z-.1), (s*4.3, y-.42, z-.05), (s*4.3, y-.28, z-.05), (s*.25, y-.05, z-.1), (s*.25, y-.75, z+.1), (s*4.3, y-.42, z+.05), (s*4.3, y-.28, z+.05), (s*.25, y-.05, z+.1)]; f = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)]; M_.add(V, f if s < 0 else [q[::-1] for q in f], 'grey'); [M_.lathe([(.02, 0), (.055, -.06), (.055, -.18), (0, -.23)], s*4.3*t, y-.75+.33*t-.01, z, 'y', 8, 'dark') for t in (.35, .5, .65, .8, .97)]
    pz = lambda v: MZ-.1-(v-24)*.03; us.pole(M_, (0, 24.0, pz(24.0)), (0, 36.6, pz(36.6)), table([(24, .16), (30, .11), (36.6, .05)]), 14); [M_.beam((0, v, pz(v)), (0, v, fr_(v).z), .2, .3, 'grey') for v in (24.4, 25.9)]
    for s in (1, -1):
        a, c = Vector((s*.08, 30.4, pz(30.4))), Vector((s*3.5, 33.6, pz(33)-.3)); M_.tube([a, (a+c)/2, c], .055, 8, 'grey'); M_.rod((s*.06, 28.6, pz(28.6)), tuple(a+(c-a)*.45), .03, 6, 'grey'); [M_.lathe([(.02, 0), (.05, -.06), (.05, -.17), (0, -.21)], *(a+(c-a)*t-Vector((0, .05, 0))), 'y', 8, 'dark') for t in (.4, .7, .97)]; M_.rod(tuple(c), (0, 35.4, pz(35.4)), .013, 4, 'rail')
    v = b+.6
    while v < 25.6: p = fr_(v); M_.tube([(-.17, v, p.z-.18), (-.17, v, p.z-.42), (.17, v, p.z-.42), (.17, v, p.z-.18)], .014, 4, 'rail'); v += .36
    while v < 35.5: M_.tube([(-.15, v, pz(v)-.05), (-.15, v, pz(v)-.26), (.15, v, pz(v)-.26), (.15, v, pz(v)-.05)], .012, 4, 'rail'); v += .38
    M_.lathe([(.06, 0), (.06, .08), (0, .14)], 0, 36.58, pz(36.6), 'y', 10, 'grey'); [(M_.lathe([(.1, 0), (.13, .05), (.13, .26), (.07, .32), (0, .34)], 0, y, pz(y)-.62, 'y', 14, 'brass'), M_.beam((0, y-.03, pz(y)), (0, y-.03, pz(y)-.75), .18, .05, 'grey')) for y in (27.6, 29.4)]
    # the king post and the crane
    kz = -31.0; H = 16.4; M_.lathe([(.95, SD-.02), (.95, SD+.12), (.72, SD+.3), (.62, 9.0), (.5, H-.6), (.58, H-.5), (.58, H-.05), (0, H)], 0, 0, kz, 'y', 34, 'grey'); [M_.ring(.64-.012*k, .03, 0, 8.6+1.4*k, kz, 'y', 30, 5, 'grey') for k in range(6)]; M_.box(1.2, .3, 1.0, 0, H-.2, kz-.2, .04, 'grey'); M_.beam((0, H-.5, kz), (0, H+.3, MZ-.0), .24, .3, 'grey')
    k0, k1, k2 = Vector((0, SD+2.1, kz-.8)), Vector((0, 16.2, -45.6)), Vector((0, 17.3, -53.6)); sd = Vector((1, 0, 0)); R_ = []; N1, N2 = 15, 8
    for i in range(N1+N2+1):
        c = k0+(k1-k0)*(i/N1) if i <= N1 else k1+(k2-k1)*((i-N1)/N2); u = ((k1-k0).normalized() if i < N1 else (k2-k1).normalized() if i > N1 else ((k1-k0).normalized()+(k2-k1).normalized()).normalized()); up = sd.cross(u); w = table([(0, .16), (5, .46), (N1, .5), (N1+N2, .2)])(i); R_.append([tuple(c+sd*(p*w*.9)+up*(q*w)) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    for k in range(4): M_.tube([r[k] for r in R_], .065, 7, 'grey')
    for i in range(len(R_)-1):
        for k in range(4): M_.rod(R_[i][k if (i+k) % 2 else (k+1) % 4], R_[i+1][(k+1) % 4 if (i+k) % 2 else k], .03, 5, 'grey'); M_.rod(R_[i][k], R_[i][(k+1) % 4], .03, 5, 'grey')
    M_.box(1.0, .8, .9, *(k0+Vector((0, -.1, .15))), .06, 'grey'); e = k2; [M_.lathe([(.32, -.03), (.32, .03), (0, .03)], q*.14, e.y+.05, e.z-.1, 'x', 18, 'dark') for q in (-1, 1)]; [M_.rod((q*.3, H-.1, kz-.6), (q*.25, k1.y+.5, k1.z), .02, 5, 'rail') for q in (-1, 1)]; [M_.rod((q*.25, k1.y+.5, k1.z), (q*.12, e.y+.2, e.z), .018, 4, 'rail') for q in (-1, 1)]; [M_.rod((q*.1, e.y, e.z), (q*.1, e.y-2.4, e.z), .014, 4, 'rail') for q in (-1, 1)]; M_.lathe([(0, 0), (.14, -.05), (.2, -.3), (.14, -.55), (.05, -.62), (.05, -.8), (0, -.8)], e.x, e.y-2.35, e.z, 'y', 14, 'dark')
    M_.box(1.3, .9, .9, 1.7, SD+.5, -32.0, .05, 'grey'); M_.cyl(.28, 1.1, 1.7, SD+1.05, -32.0, 'x', 18, .02, 'dark'); M_.box(.9, 1.0, .8, -1.6, SD+.5, -32.0, .05, 'grey'); M_.handwheel(.24, -1.6, SD+1.2, -32.45, ax='z', mat='dark', knob=False)


def rigging(out):
    w = P('Rigging'); out.append(w); mz = lambda v: MZ-.1-(v-24)*.03
    def aerial(A, B, sag=.8, n=14, ins=(.04, .96)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .012, 4, 'rail')
        for t in ins:
            for d in (-.009, 0, .009): c = pt(t+d); w.lathe([(0, -.07), (.055, -.045), (.055, .045), (0, .07)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*7.3, 26.85, FZ-.88), (s*3.45, 33.55, mz(33)-.3)); aerial((s*5.2, 25.65, FZ-.4), (s*2.4, 32.55, mz(32.6)-.2))
        for t in (.35, .5, .65, .8, .95): p = Vector((s*(.4+7*t), 22.9+4*t-.3, FZ+.7-1.6*t)); w.rod(tuple(p), (s*(3.3+1.2*t), B2+1.02, 12.6+2.4*t), .01, 3, 'rail')
        w.rod((s*.1, 28.4, mz(28.4)), (s*4.4, HT+.02, -30.2), .014, 4, 'rail'); w.rod((s*.1, 28.6, mz(28.6)), (s*8.6, SD+.02, -16.4), .014, 4, 'rail'); w.rod((s*.3, 25.6, FZ+.6), (s*8.8, SD+.02, 5.0), .014, 4, 'rail')
        hy = 12.9; w.rod((s*FW*.98, 16.6, -4.6), (s*4.7, HT+.02, -10.6), .012, 4, 'rail'); w.rod((s*FW*.98, 16.8, -3.6), (s*4.7, HT+.02, -1.4), .012, 4, 'rail')
    a, b = (0, 32.1, FZ-.25), (.3, SH_(100.1)+5.6, 99.9); w.tube([(.3*t, lerp(a[1], b[1], t)-3.6*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .012, 4, 'rail'); aerial((0, 31.9, FZ-.25), (0, 36.5, mz(36.6)), 1.0); a, b = (0, 36.4, mz(36.5)-.02), (.28, U(0, -100.1)+5.4, -101.5); w.tube([(.28*t, lerp(a[1], b[1], t)-3.4*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .012, 4, 'rail')


PARTS = [underwater, on_side, shelter, tubes, forecastle, barbettes, bridge, bridge_wings, compass_bridge, tower_top, foremast, funnel_house, funnel, lamps, gun_platforms, boats, waist, aircraft_deck, mainmast, quarterdeck, rigging]
