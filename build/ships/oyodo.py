"""Steel Currents: Naval Battles. The light cruiser Ōyodo, built to lead the submarine fleet, as she was in 1943
with the radar she was given after: six 15.5 cm in two triples before her bridge, eight 10 cm high-angle in four
twins, six triple 25 mm, a hangar over the whole of her after part and one great catapult along her quarterdeck.

Where things stand along her, and how high, is taken off the photograph of her at Kure in June 1943, square off her
side; the shape of her bridge's face off the one of her officers before her turrets in 1944; how her deck falls and
her bow flares off the US Navy's of her in 1944 and of her sunk at Kure in 1945. What no photograph shows is the
game's. The tripods of her masts, the head of her tower and the gear along her decks are the Tone's (tone.py), of her
navy and her years, stood where hers were. Metres: x to port, z ahead of her middle, y over her waterline. Her
catapult's girder and her searchlights are the game's own (seaplaneFits.js, lampSeats.js)."""
import os, sys, types

from mathutils import Matrix

import oyodo_lines as Y

_d = os.path.dirname(os.path.abspath(__file__)); _tone = open(os.path.join(_d, 'tone.py')).read()


def _set(s, *rows):
    for a, b in rows: assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
    return s


def _load(name, text, dz=0.0, dy=0.0):
    """tone.py's makers, as `text` has them, on her hull; what they make is moved dz ahead and dy up."""
    n = f'oyodo_lines_{name}'; sys.modules[n] = Y.at(dz); text = text.replace('import tone_lines\n', f'import {n}\n').replace("'from tone_lines import", f"'from {n} import")
    m = types.ModuleType('oyodo_'+name); m.__file__ = os.path.join(_d, 'tone.py'); exec(compile(text, 'tone.py for '+name, 'exec'), m.__dict__)
    if dz or dy:
        P0 = m.P
        class P1(P0):
            def __init__(s, *a, **k): super().__init__(*a, **k); s.stack = [m.T(0, dy, dz) @ s.stack[0]]
        m.P = P1
    return m


# the decks of her upperworks
DT, FT_, HG, RH = 7.8, 7.6, 11.7, 12.7                                                   # the house before her bridge, the one under her funnel, her hangar's roof, the round-fronted house's
B1, B2, B3, B4 = 10.6, 13.0, 17.4, 21.0                                                  # her bridge: the light guns' tubs, the signal deck, the compass bridge, its roof
FORE, UP = 5.1, 1.2                                                                     # how far from the Tone's place her foremast stands
MA, DOWN = -5.1, -2.6                                                                   # and her mainmast
TOPZ, TOPY = 4.0, 1.25                                                                  # and the head of her tower

M0 = _load('own', _set(_tone, ("ZC = 18.0'", "ZC = 23.0'")))
globals().update({k: v for k, v in M0.__dict__.items() if not k.startswith('__') and k not in ('B1', 'B2', 'B3', 'B4')})
L, STATIONS, STERN, F0, T0 = Y.L, Y.STATIONS, Y.STERN, Y.F0, Y.T0
MT = _load('tower', _tone, TOPZ, TOPY)
MF = _load('foremast', _set(_tone, ("def foremast(out):\n", "def foremast(out):\n    HT = 6.4\n"), ("lv = (12.9, 14.4); lw", "lv = (7.0, 9.0, 11.0, 12.9, 14.4); lw")) .replace('"""Her foremast of three legs', '"""Her foremast of three legs'), FORE, UP)
_i = _tone.index("    # the king post and the crane\n"); _j = _tone.index("def rigging(out):")
MM = _load('mainmast', _set(_tone[:_i]+"\n\n"+_tone[_j:], ("b = HT; J = 24.6;", "b = 16.6; J = 24.6;"), ("lv = (10.6, 13.0, 15.2, 17.3, 19.3, 21.2, 23.0, 24.5)\n    for v0", "lv = (17.3, 19.3, 21.2, 23.0, 24.5)\n    for v0"), ("((15.25, 1.75, MZ-.9, -25.7), (19.35", "((19.35"),
    (" lamp60(M_, 0, 15.25, -26.3, 0);", ""), ("(0, 36.6, pz(36.6)), table([(24, .16), (30, .11), (36.6, .05)])", "(0, 31.6, pz(31.6)), table([(24, .16), (28, .11), (31.6, .05)])"), ("a, c = Vector((s*.08, 30.4, pz(30.4))), Vector((s*3.5, 33.6, pz(33)-.3))", "a, c = Vector((s*.08, 27.6, pz(27.6))), Vector((s*3.5, 30.4, pz(30)-.3))"),
    ("(s*.06, 28.6, pz(28.6))", "(s*.06, 26.6, pz(26.6))"), ("(0, 35.4, pz(35.4)), .013", "(0, 31.2, pz(31.2)), .013"), ("while v < 35.5", "while v < 30.8"), ("0, 36.58, pz(36.6), 'y'", "0, 31.58, pz(31.6), 'y'"), ("for y in (27.6, 29.4)]", "for y in (26.0, 29.2)]")), MA, DOWN)

TT = [(54.2, U(0, 54.2)+.25), (44.6, 8.15)]
SX, SZ, SR, SF = 5.9, (13.0, -9.4), 3.66, 5.75                                          # her high-angle twins and the round shelves they stand on
CP = (0, 6.75, -72.0)                                                                   # the head of her catapult's column
KINDS = jn.KINDS
SEATS = [('t155p', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t155m', 'Turret_2', 0, TT[1][1], TT[1][0], 0)]
A3 = [(6.3, B1, 26.0, 1.2), (3.75, RH, -14.9, 1.57), (4.5, HG, -40.5, 2.2)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(SZ): SEATS.append(('t100s', f'High_{s}{i+1}', sg*SX, SF+.03, z, sg*pi/2))
    for i, (x, v, z, a) in enumerate(A3): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, v+.03, z, sg*a))
SHEET = {'main': ['t155p', 't155m'], 'sec': ['t100s'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her six triple 25 mm: a tub at either side of her bridge, a pair on the round-fronted house', 'and a pair at the after end of her hangar.'])]}
FIT = dict(seed=101, dense=1.3, bridges=('Bridge', 'Compass_Bridge', 'Tower_Top', 'Bridge_Wings'))
VIEWS = {'bow': ((-62, 25, 142), (0, 7, 26), 32), 'quarter': ((62, 26, -146), (0, 6, -22), 32), 'port': ((255, 14, 0), (0, 10, 0), 44), 'stbd': ((-255, 14, 0), (0, 10, 0), 44), 'top': ((0, 264, 0), (0, 0, .01), 43), 'at43': ((-150, 7, 6), (0, 12, 6), 32), 'bridge': ((-24, 20, 58), (0, 15, 23), 40), 'front': ((3, 9, 60), (0, 15, 24), 34),
         'bridgeaft': ((24, 28, -2), (0, 15.5, 18), 44), 'guns': ((-5, 20, 34), (0, 5, 54), 56), 'fcsl': ((20, 17, 100), (0, 6, 66), 42), 'funnel': ((-30, 18, 16), (0, 11, 4), 46), 'waist': ((-28, 20, -22), (0, 8, -2), 48), 'hangar': ((-34, 24, -70), (0, 8, -34), 42), 'hangarp': ((32, 22, -4), (0, 9, -28), 46), 'mast': ((22, 22, -52), (0, 16, -32), 44),
         'stern': ((-20, 14, -116), (0, 3, -80), 42), 'under': ((-34, -12, -112), (0, -3.6, -74), 34), 'sponson': ((-24, 6, 26), (-7, 6, 13), 40), 'after': ((0, 14, -72), (0, 8, -40), 46), 'house': ((-26, 24, 2), (0, 11, -16), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'lino' if -89 < z < 73.6 else 'grey'); H.crease = 40; out.append(H); LAMPS.clear()
    for f in PARTS: f(out)
    for p in out: p.stack = [Matrix.Identity(4)]                                             # what is fitted to them after this is in her own places
    return out, stand(out, SEATS, KINDS, crease_by={'t155p': 34, 't155m': 34, 't100s': 34})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(4.2, -42.2, -4.2, 5.15, -67.9, -4.1, ((-66.2, 2.8, 4.9), (-55.6, 3.7, 5.5)), 5.6), q(2.0, -56.2, -4.2, 2.25, -78.9, -3.9, ((-77.2, .7, 2.9),), 7.2)])
    rudder(K, [(-5.5, -82.9), (-3.6, -82.4), (-2.0, -82.2), (-1.0, -82.3)], [(-5.5, -88.7), (-3.2, -89.3), (-1.0, -89.2)], .52); K.lathe([(.35, -1.6), (.35, -.3)], 0, 0, -84.4, 'y', 20, 'hull')
    bilge_keel(K, L, -32, 29, y=lambda z: -4.5+.5*((z-1)/32)**2, d=.75)


# ---- on her side ----------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = SH_
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in [lerp(2.6, 14.0, i/26) for i in range(27)]]], .066, 8, 'hull')
    gun = lambda z: any(abs(z-q) < 3.9 for q in SZ)
    for sg in (1, -1):
        for z0, z1 in ((-94.8, SZ[1]-3.3), (SZ[1]+3.3, SZ[0]-3.3), (SZ[0]+3.3, 95.6)): n = max(12, round((z1-z0)*1.6)); F.tube([(sg*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], .05, 6, 'grey')
        strake(F, sg, -91, 93.4, lambda z: sh(z)-.95, .045, 120); strake(F, sg, -82, 89, lambda z: .98+max(0, z-40)*.014, .028, 96); strake(F, sg, -55, 73, lambda z: 2.6+.012*max(0, z-20), .028, 84); strake(F, sg, 62, 93, lambda z: sh(z)-2.5, .03, 34)
        for i in range(46):
            z = -87.4+3.95*i; t = sh(z); F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(.14, t-.05, k/7) for k in range(8)]], .018, 5, 'grey')
        for i in range(63):
            z = -72+2.6*i
            if i % 7 != 5 and not gun(z) and not 81.4 < z < 88.8: scuttle(F, sg, z, sh(z)-1.3)
        for i in range(58):
            z = -67+2.35*i
            if i % 6 != 4 and not gun(z) and not -24 < z < 22: scuttle(F, sg, z, sh(z)-3.2+.1*(z > 62))
        for z in (80, 72.4, 64.8, 55.6, 46.4, 37.6, 24.2, 7.2, 1.4, -4.2, -17.4, -28.6, -39.6, -50, -60.4, -69.8, -77.4):               # her scuppers' pipes
            t = sh(z); F.tube([(sg*(L.half(z, t-.6)-.05), t-.6, z)]+[(sg*(L.half(z, v)+.055), v, z) for v in [lerp(t-.7, 1.0, k/7) for k in range(8)]], .048, 6, 'grey')
        for z in (67.8, 37.0, 20.4, -21.6, -54.0):
            v = 1.0; h1 = sh(z)-.35
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.13), v, z-.2), (sg*(x+.13), v, z+.2), (sg*(x-.02), v, z+.2)], .015, 4, 'rail'); v += .36
        one_anchor(F, sg, 85.2, 5.75, .95)
        for e in (0, .075, .15): strake(F, sg, -79, 77.4, lambda z, e=e: sh(z)-.42-e, .024, 130, .03)                       # the coils that hide her from mines, in their clips
        for i in range(39): z = -77+3.95*i; x = L.half(z, sh(z)-.5); F.box(.05, .3, .1, sg*(x+.05), sh(z)-.5, z, .01, 'grey')
        zg = -67.2; o = lambda a: (sg*(L.half(zg+3.5*math.cos(a), .9)+1.35*max(0, math.sin(a))**.8), .9, zg+3.5*math.cos(a)); F.tube([o(lerp(.02, pi-.02, i/18)) for i in range(19)], .08, 8, 'grey')      # the guard over her screws
        for a in (.45, .95, 1.57, 2.2, 2.7): x, v, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.05), v, lerp(z, zg, .2)), .05, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+1.2)-.05), v+1.2, lerp(z, zg, .2)), .04, 6, 'grey')
        # the boat booms folded back along her side, the steps of her accommodation ladder hung under her rail
        F.tube([(sg*(ME(z)+.2), sh(z)-.75, z) for z in [lerp(38.6, 50.8, i/8) for i in range(9)]], .11, 9, 'grey'); [F.box(.26, .1, .14, sg*(ME(z)+.1), sh(z)-.75, z, .01, 'grey') for z in (39.4, 44.6, 50.0)]
        q = [(sg*(ME(z)+.32), sh(z)-.3-.02*i, z) for i, z in enumerate([lerp(-27.6, -19.4, i/8) for i in range(9)])]; [F.beam((x, v+e, z), (x1, v1+e, z1), .05, .16, 'grey') for (x, v, z), (x1, v1, z1) in zip(q, q[1:]) for e in (0, -.5)]; [F.beam((q[0][0], sh(z)-.32, z), (q[0][0], sh(z)-.84, z+.12), .5, .03, 'wood') for z in [lerp(-27.3, -19.7, i/18) for i in range(19)]]; [F.box(.36, .5, .08, sg*(ME(z)+.16), sh(z)-.55, z, .01, 'grey') for z in (-27.0, -23.4, -20.0)]
    for q in (-1.3, 0, 1.3):
        z = F0-L.stern((2.6+T0)/FT)
        if q: z = min((z+.02*k for k in range(1, 300)), key=lambda c: abs(L.half(c, 2.6)-abs(q))); a = math.atan2(L.half(z+.15, 2.6)-L.half(z-.15, 2.6), .3)
        with F.at(T(q, 2.6, z) @ RY(pi if not q else (pi/2+a if q > 0 else -pi/2-a))): F.port(0, 0, 0, 'z+', .14)


def shelves(out):
    """The round shelf each of her high-angle twins stands on, half of it out over her side: a drum up from her deck, a bowl drawn in to her plating under the part of it that overhangs, its screen all round."""
    F = P('Gun_Shelves'); out.append(F); R = SR; x = SX; y = SF
    for sg in (1, -1):
        for z in SZ:
            b = SH_(z)+.02; N = 34; a1 = math.acos(max(-1, min(1, (hs(z, b)-.3-x)/R))); A_ = [lerp(-a1, a1, i/N) for i in range(N+1)]; rim = [(x+R*math.cos(a), z+R*math.sin(a)) for a in A_]; G = []; n = 12
            for t in [i/n for i in range(n+1)]:
                v = lerp(b, 3.1, t); row = []
                for rx, rz in rim: qz = z+(rz-z)*math.sqrt(max(0, 1-t**1.9)); hx = hs(qz, v)-.05; row.append((sg*max(hx, hx+(rx-hx)*math.sqrt(max(0, 1-t**1.7))), v, qz))
                G.append(row)
            V = [p for g in G for p in g]; M_ = N+1; f = [(j*M_+i, j*M_+i+1, (j+1)*M_+i+1, (j+1)*M_+i) for j in range(n) for i in range(N)]; F.add(V, f if sg > 0 else [q[::-1] for q in f], 'grey'); [F.tube(g[2:-2], .022, 4, 'grey') for g in G[3:11:3]]
            [F.tube([(p[0]+sg*.012, p[1], p[2]) for p in (G[j][i] for j in range(n+1))], .02, 4, 'grey') for i in range(4, N-2, 5)]
            F.lathe([(R, b-.12), (R, y-.03), (R-.06, y), (0, y)], sg*x, 0, z, 'y', 72, 'grey'); F.lathe([(R-.12, y+.012), (0, y+.012)], sg*x, 0, z, 'y', 60, 'lino'); [F.ring(R+.012, .026, sg*x, v, z, 'y', 72, 5, 'grey') for v in (b+.02, y-.04)]
            [F.beam((sg*x+(R+.004)*math.sin(a), b, z+(R+.004)*math.cos(a)), (sg*x+(R+.004)*math.sin(a), y+.9, z+(R+.004)*math.cos(a)), .1, .02, 'grey') for a in [2*pi*(k+.5)/16 for k in range(16)]]
            f = ring_of(sg*x, z, R-.02, 0, 2*pi, 44)[:-1]; shield(F, f, y-.05, y+.98, closed=True, every=1.1); F.lathe([(1.7, 0), (1.7, .06), (1.6, .1)], sg*x, y, z, 'y', 48, 'grey')
            for a in (.7, 2.44):                                                          # the steps up to it from her deck
                with F.at(T(sg*x, 0, z) @ RY(-sg*a)): F.rungs(0, b+.2, y+.9, R, 'z+', .42, .33, .11)
            [ready_box(F, sg*x+3.2*math.sin(a), y+.01, z+3.2*math.cos(a), .75, .55, .38, a) for a in (-sg*.62, -sg*2.52)]


# ---- her forecastle ------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); seams(F, 48.4, 73.2, 13)
    for sg in (1, -1):
        zh, xh, zc, xc = 87.4, sg*1.3, 79.4, sg*1.35; n = 18; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+.95, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.12, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.46, zc+.52)], .072)
        F.lathe([(.55, 0), (.55, .14), (.4, .26), (.28, .26), (.28, .02), (0, .02)], xh, U(xh, zh), zh+.05, 'y', 24, 'grey')
        for t in (.3, .62): x, z = f(t); F.box(.46, .28, .85, x, U(x, z)+.17, z, .04, 'grey'); F.beam((x, U(x, z)+.28, z), (x, U(x, z)+.62, z-.36), .07, .07, 'dark')
        x, z = xc, zc; v = U(x, z); F.lathe([(.88, -.04), (.88, .08), (.73, .14), (.63, .2), (.5, .34), (.44, .5), (.44, .88), (.52, 1.03), (.67, 1.14), (.71, 1.2), (.71, 1.35), (.58, 1.45), (0, 1.49)], x, v, z, 'y', 36, 'grey'); [F.beam((x+.45*math.cos(a), v+.44, z+.45*math.sin(a)), (x+.53*math.cos(a), v+1.05, z+.53*math.sin(a)), .08, .07, 'grey') for a in [2*pi*i/10 for i in range(10)]]; [F.cube(.1, .06, .1, x+.6*math.cos(a), v+1.45, z+.6*math.sin(a), 'dark') for a in [2*pi*i/8 for i in range(8)]]
        F.lathe([(.11, 0), (.09, .74), (0, .75)], x+sg*1.15, U(x, z-1), z-1.2, 'y', 10, 'grey'); F.handwheel(.24, x+sg*1.15, U(x, z-1)+.8, z-1.2, ax='y', mat='dark', knob=False); F.lathe([(.44, 0), (.44, .1), (.29, .18), (.25, .64), (.36, .76), (.36, .86), (0, .92)], sg*2.9, U(2.9, 76.2), 76.2, 'y', 22, 'grey')
        for z, w, r, hh in ((89.4, 1.9, .23, .7), (83.2, 2.8, .27, .8), (77.0, 4.2, .3, .88), (68.8, 4.9, .31, .92), (66.2, 3.9, .3, .86), (61.4, 5.6, .31, .92), (62.6, 2.2, .3, .9), (51.0, 6.0, .31, .92), (48.8, 5.1, .28, .85), (91.6, 1.0, .2, .62), (74.2, 1.5, .27, .8)): mushroom(F, sg*w, U(w, z), z, r, hh)
        cowl(F, sg*4.4, U(4.4, 67.0), 66.8, 0, .28, 1.4); cowl(F, sg*5.6, U(5.6, 49.6), 49.4, 0, .28, 1.4); hosereel(F, sg*3.3, U(3.3, 74.2), 73.8, sg*.4, .35, .55); hosereel(F, sg*6.0, U(6.0, 57.6), 57.4, sg*pi/2, .38, .6)
        for x, z, w, l in ((2.3, 83.8, .82, 1.1), (3.3, 68.6, .85, 1.2), (4.6, 62.4, .85, 1.2), (6.2, 47.2, .82, 1.15)): hatch(F, sg*x, U(x, z), z, w, l)
        F.locker(sg*3.2, U(3.2, 63.2)-.01, 63.6, 1.5, .8, .6, sg*pi/2, 'grey'); valve(F, sg*2.1, U(2.1, 70.0)+.6, 70.0, 0, .12, .1, .6)
        q = [(0, 73.4), (2.6, 72.5), (4.0, 72.0), (5.05, 71.6)]; w = side(q, sg); hh = lambda a: 1.02-.05*abs(a)      # the breakwater: a V of plate across her deck, stayed from behind
        F.wall(w, lambda a, b: U(a, b)-.04, lambda a, b: U(a, b)+hh(a), .05); F.tube([(a, U(a, b)+hh(a), b) for a, b in w], .04, 6, 'grey')
        for x in (1.0, 2.2, 3.4, 4.5): zb_ = 73.4-.355*x; F.side([(zb_-.03, U(x, zb_)-.03), (zb_-.03, U(x, zb_)+.88-.05*x), (zb_-.85, U(x, zb_)-.03)], .04, sg*x, mat='grey')
        for z in (89.8, 80.8, 69.8, 57.0, 39.2, 21.2): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(F, sg*(e-.22), U(e-.2, z), z, -sg*a, .92, .37)
        for z in (87.6, 77.6, 65.0, 60.0, 38.0, 22.6): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(F, sg*(e-.8), U(e-.8, z), z, -sg*a, .145, .52, .76)
        us.paravane(F, sg*5.0, U(5.0, 58.8)+.44, 60.8, 0); [F.box(.12, .9, .1, sg*(ME(z)-1.1), U(5.6, z)+.45, z, .02, 'grey') for z in (53.4, 54.6)]
    hatch(F, 0, U(0, 85.6), 85.6, .8, 1.1); hatch(F, 0, U(0, 75.6), 75.6, .9, 1.3); hatch(F, 0, U(0, 91.0), 90.8, .62, .82); hatch(F, 0, U(0, 82.0), 82.0, .8, 1.1); hatch(F, 0, U(0, 65.4), 65.4, .9, 1.3)
    K_.lines(F, fr(94.6), fr(17.2), 1.6, h=1.0)
    z = 95.3; v = SH_(z)+.02; s_ = 1.1                                                  # the bull ring in the head of her stem, her jackstaff over it
    q = lambda w, zz, yy, h: [(w*s_*math.cos(t)*(1 if math.sin(t) > 0 else .9), yy+h*s_*math.sin(t), zz) for t in [2*pi*k/18 for k in range(18)]]; rings_(F, [q(.2, z+.66, v-.02, .12), q(.34, z+.52, v-.06, .2), q(.46, z+.12, v-.07, .24), q(.54, z-.5, v-.1, .22), q(.58, z-1.4, v-.14, .16)]); F.add(q(.2, z+.66, v-.02, .12), [tuple(range(18))[::-1]], 'grey')
    F.tube([(-.46*math.cos(a), v+.08+.58*math.sin(a)**.8, z+.24) for a in [pi*k/18 for k in range(19)]], .145, 11, 'grey'); [F.tube([(e*.46, v+.35, z+.2), (e*.48, v+.27, z-.22), (e*.52, v+.02, z-.95)], .115, 9, 'grey') for e in (-1, 1)]
    F.tube([(.3, v+.02, z-.6), (.3, v+3.6, z-.45), (.3, v+5.6, z-.2)], .045, 8, 'grey'); F.lathe([(.09, 0), (.09, .06), (0, .14)], .3, v+5.6, z-.2, 'y', 10, 'grey'); [F.rod((.3+e*.5, U(.4, z-1.9), z-1.9), (.3, v+3.2, z-.47), .03, 6, 'grey') for e in (-1, 1)]
    zs = F0-L.stem((T0+6.4)/FT)                                                          # the crest on her stem: sixteen petals round a boss
    with F.at(T(0, 6.55, zs+.1) @ RX(-.32)):
        F.lathe([(.54, -.5), (.54, .0), (.48, .05), (0, .05)], 0, 0, 0, 'z', 32, 'brass'); F.lathe([(.12, .05), (.12, .11), (.06, .14), (0, .14)], 0, 0, 0, 'z', 16, 'brass'); [F.beam((.14*math.cos(a), .14*math.sin(a), .07), (.46*math.cos(a), .46*math.sin(a), .07), .125, .05, 'brass') for a in [2*pi*k/16 for k in range(16)]]


def barbettes(out):
    F = P('Barbettes'); out.append(F); r = 2.9
    z, y1 = TT[0]; y0 = U(0, z); F.lathe([(r+.12, y0-.5), (r+.12, y1-.1), (r-.02, y1-.02), (r-.1, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey'); F.ring(r+.14, .035, 0, y0+.03, z, 'y', 72, 5, 'grey'); F.bolts(40, r+.05, 0, y1-.04, z, r=.03)
    z, y1 = TT[1]; y0 = U(0, z); F.lathe([(r, y0-.5), (r, y1-.4), (r+.12, y1-.32), (r+.12, y1-.1), (r-.1, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey'); [F.ring(r+.015, .035, 0, v, z, 'y', 72, 5, 'grey') for v in (y0+.04, 6.4)]


# ---- the house before her bridge ------------------------------------------------------------------------------------------------------
DH = [(5.5, 17.2), (6.1, 17.8), (6.1, 38.0), (5.5, 43.2), (4.2, 45.9), (2.5, 47.2), (.8, 47.6)]


def fore_house(out):
    """The long house her second turret and her bridge stand on: her crew's washplaces and offices, their doors on to her deck, the ready racks and vents along its roof."""
    A = P('Fore_House'); out.append(A); rng = random.Random(12)
    tier(A, DH, lambda a, b: U(a, b)-.05, DT-.05, rng, sc=((6.9, 1.7),), busy={(1, 6.9): (0, 3, 6, 9)}, dr={1: (.03, .28, .53, .8, .96), 2: (.6,)}, bands=(.5,)); deck_plate(A, lip(mirror(DH)), DT, .1, 'lino')
    q = [(x*.985, z) for x, z in DH[1:]]
    for s in (1, -1):
        lines_on(A, side([(5.98, lerp(18.0, 24.2, i/3)) for i in range(4)], s), DT, h=.95, every=1.4); lines_on(A, side([(5.98, lerp(28.2, 37.8, i/5)) for i in range(6)]+[(5.4, 43.0), (4.1, 45.7), (3.3, 46.4)], s), DT, h=.95, every=1.4)
        for x, z, r, h in ((5.2, 36.6, .31, .92), (4.6, 34.0, .3, .9), (5.3, 29.6, .3, .9), (5.0, 18.6, .28, .85)): mushroom(A, s*x, DT, z, r, h)
        cowl(A, s*4.3, DT, 36.2, 0, .3, 1.5); big(A, s*4.75, DT, 31.4, .6, s*.2); hatch(A, s*5.0, DT, 33.0, .8, 1.1); A.locker(s*5.5, DT, 31.6, 1.4, .8, .6, s*pi/2, 'grey'); A.locker(s*4.4, DT, 29.8, 1.2, .7, .5, s*pi/2, 'grey') if False else None; hosereel(A, s*5.2, DT, 35.2, s*pi/2, .38, .6)
        for z in (20.6, 25.0, 38.6): A.rungs(s*(6.12 if z < 38 else 6.04), U(6.1, z)+.3, DT, z, 'x+' if s > 0 else 'x-', .42, .34, .11)
        raft(A, s*6.14, U(6, 23)+.3, 23.0, s*pi/2, 2.0, 1.45); raft(A, s*6.14, U(6, 36.4)+.3, 36.2, s*pi/2, 2.0, 1.45); hosecoil(A, s*6.13, U(6, 30)+1.4, 30.2, s*pi/2)
        for z in (19.4, 27.2, 33.2):                                                       # louvres of her fans
            with A.at(T(s*6.11, 6.55, z) @ RY(s*pi/2)): A.box(1.1, 1.2, .07, 0, 0, 0, .02, 'grey'); [A.cube(.92, .05, .05, 0, -.5+.15*k, .05, 'dark') for k in range(8)]
        for k in range(3): A.tube([(s*6.13, 7.5-.11*k, z) for z in (18.2, 37.6)], .032, 6, 'grey')
    for x, z, w, l in ((1.4, 33.6, .85, 1.2), (-1.4, 33.6, .85, 1.2)): hatch(A, x, DT, z, w, l)
    # the ready-use house between her second turret and her bridge
    o = [(1.7, 29.4), (2.0, 29.7), (2.0, 32.2), (1.7, 32.5)]; A.prism(mirror(o), DT-.02, 9.9, 'grey', top=False, bottom=False); deck_plate(A, lip(mirror(o)), 9.95, .08, 'grey'); doors(A, o[1], o[2], DT+.06, (.5,), .66, 1.5); [A.tube([(x*1.004, v, 31+(z-31)*1.004) for x, z in mirror(o)], .024, 5, 'grey', closed=True) for v in (DT+.05, 9.0)]; [mushroom(A, s*.9, 9.95, 31.6, .28, .7) for s in (1, -1)]
    with A.at(T(0, DT+.05, 32.5)): [A.port(q*.8, 1.3, 0, 'z+', .14) for q in (-1, 1)]; A.box(.6, .8, .2, 0, .8, .08, .03, 'grey')


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------
BA = [(3.2, 17.9), (3.6, 18.4), (3.6, 25.4), (3.1, 27.3), (1.9, 28.4)]                                    # the two storeys at its foot
BB = [(3.1, 19.2), (3.6, 19.8), (3.6, 25.4), (3.1, 27.3), (1.9, 28.4)]                                    # the two under her compass bridge
PB = [(3.3, 16.6), (4.9, 16.9), (5.3, 17.6), (5.3, 21.4), (6.6, 22.6), (6.7, 24.0), (5.7, 25.0), (3.55, 25.3)]         # the signal deck round it
OE = [(3.2, 21.7), (3.75, 22.2), (3.75, 26.2), (3.15, 28.3), (1.9, 29.3)]                                 # her compass bridge
PE = [(2.7, 17.5), (4.2, 17.8), (4.8, 18.6), (4.8, 21.1), (3.75, 22.2)]                                  # its open wings
RF = [(2.5, 17.5), (3.9, 17.9), (4.35, 18.7), (4.35, 25.9), (3.75, 28.5), (2.25, 29.8)]                   # its roof, an open deck for lookouts and light sights
HD_ = (5.75, 15.4, 23.5)                                                                  # her high-angle directors


def bridge(out):
    B = P('Bridge'); out.append(B); rng = random.Random(19)
    tier(B, BA, DT-.02, B2-.05, rng, sc=((9.6, 1.6), (12.0, 1.6)), busy={(1, 9.6): (0, 2), (1, 12.0): (1, 3)}, dr={1: (.08, .52)}, bands=(.33, .5, .8), gear=(1, 2, 3)); deck_plate(B, lip(mirror(BA)), B2-.03, .06, 'lino')
    tier(B, BB, B2-.02, B3-.05, rng, sc=((14.5, 1.5), (16.4, 1.5)), busy={(1, 14.5): (0, 2), (1, 16.4): (1,)}, dr={1: (.12, .7)}, bands=(.33, .5, .8), gear=(1, 2, 3)); deck_plate(B, lip(mirror(BB)), B3-.12, .05, 'grey')
    # her face: the flat of it with its scuttles, the plates' butts, the pipes down either edge, the shelf under the glass
    with B.at(T(0, 0, 28.4)):
        [B.port(q, h, 0, 'z+', .17) for h in (9.7, 12.0, 14.5, 16.4) for q in (-1.1, 0, 1.1) if (q, h) not in ((0, 14.5), (0, 9.7))]; [B.beam((q, DT+.05, .003), (q, B3-.1, .003), .1, .02, 'grey') for q in (-.55, .55)]; [B.beam((-1.88, v, .004), (1.88, v, .004), .02, .09, 'grey') for v in (B1, 13.04, 15.4)]; [B.beam((q*1.5, 12.35, .02), (q*.7, 12.35, .02), .3, .04, 'grey') for q in (-1, 1)]
        B.box(1.0, .55, .3, 0, 14.6, .12, .04, 'grey'); B.box(.7, .32, .06, 0, 14.6, .28, .03, 'dark'); [B.lathe([(.13, 0), (.13, .1), (.1, .13), (0, .14)], q*1.55, 15.7, 0, 'z', 14, 'grey') for q in (-1, 1)]; [B.tube([(q*1.82, DT+.1, .06), (q*1.82, B3-.5, .06)], .045, 7, 'grey') for q in (-1, 1)]; B.rungs(1.45, DT+.4, B3-.4, .0, 'z+', .38, .34, .1)
    # the signal deck: her flag lockers, her lamps, the glasses along its screen
    for s in (1, -1):
        q = side(PB, s); deck_plate(B, q, B2+.004, .1, 'lino') if s > 0 else deck_plate(B, q, B2+.004, .1, 'lino'); w = side(PB[1:], s); shield(B, w, B2-.1, B2+1.05, every=1.1); plated(B, w, B2-.05, B2+.99, 1.3); lines_on(B, side([(3.3, 16.62), (4.85, 16.9)], s), B2, h=1.0, every=.9)
        for z, x, d in ((17.6, 5.1, 1.3), (19.4, 5.2, 1.3), (21.2, 5.2, 1.3), (23.0, 6.5, 1.9), (24.6, 5.9, 1.7)): bracket(B, (s*3.58, max(z, 18.6)), (s*x, z), B2-.1, d, .06)
        for x, z in ((5.0, 18.2), (5.0, 21.0)): B.tube([(s*x, DT, z), (s*x, B2-.12, z)], .1, 10, 'grey'); B.lathe([(.25, 0), (.25, .05), (.14, .14)], s*x, DT, z, 'y', 14, 'grey')
        B.rod((s*5.0, DT+.3, 18.2), (s*5.0, B2-.4, 21.0), .036, 6, 'grey'); B.rod((s*5.0, DT+.3, 21.0), (s*5.0, B2-.4, 18.2), .036, 6, 'grey')
        for i in range(2):                                                               # her flag lockers, a pigeonhole to a flag
            z = 19.9+1.35*i; B.box(.42, 1.0, 1.25, s*3.84, B2+.6, z+.3, .03, 'grey'); [B.cube(.02, .17, .16, s*4.06, B2+.3+.21*j, z-.15+.18*k, 'dark') for j in range(4) for k in range(6)]
        lamp60(B, s*4.6, B2, 17.7, s*2.2); glasses(B, s*4.9, B2, 19.4, s*1.57); glasses(B, s*4.9, B2, 20.8, s*1.4); voicepipes(B, s*3.95, B2, 18.0, s*pi/2, 3, 1.1); B.locker(s*3.9, B2, 23.8, .9, .6, .4, s*pi/2, 'grey') if False else None
        for k in range(4): B.tube([(s*3.65, DT+.1, 22.6+.14*k), (s*3.65, B2-.35-.1*k, 22.6+.14*k), (s*3.65, B2-.28-.1*k, 19.4)], .034, 6, 'grey')
        for z_, w, h in ((20.0, 1.3, 1.3), (24.2, 1.1, 1.2)):                              # louvres let into her side
            with B.at(T(s*3.61, 9.2, z_) @ RY(s*pi/2)): B.box(w, h, .07, 0, 0, 0, .02, 'grey'); [B.cube(w-.2, .05, .05, 0, -h/2+.12+.15*k, .05, 'dark') for k in range(int((h-.1)/.15))]
        ladderway(B, s*4.3, 14.9, FT_ if False else DT, 17.3, B2-2.4 if False else B2, .6) if False else None; B.rungs(s*3.62, DT+.3, B2, 21.9, 'x+' if s > 0 else 'x-', .4, .34, .11); B.rungs(s*3.62, B2+.2, B3, 24.9, 'x+' if s > 0 else 'x-', .4, .34, .11)
    # the flare of plating out under her compass bridge
    B.loft([[(x*.985, B3-.12, 25+(z-25)*.985) for x, z in mirror(OE)], [(x*.94, B3-1.0, 25+(z-25)*.8) for x, z in mirror(OE)]], 'grey', caps=False)


def bridge_wings(out):
    """What stands either side of it: the tubs of her light guns out on their knees abreast its face, her high-angle directors over the signal deck."""
    B = P('Bridge_Wings'); out.append(B)
    for s in (1, -1):
        x, v, z, _ = A3[0]; R = 1.86; x = s*x; B.lathe([(0, 8.75), (.5, 8.8), (.95, 9.05), (1.35, 9.5), (1.7, 10.1), (R, B1-.12), (R, B1), (0, B1)], x, 0, z, 'y', 48, 'grey'); B.lathe([(R-.1, B1+.012), (0, B1+.012)], x, 0, z, 'y', 44, 'lino'); [B.ring(q+.012, .024, x, h, z, 'y', 48, 5, 'grey') for q, h in ((R, B1-.06), (1.37, 9.52))]
        f = ring_of(x, z, R-.02, *((1.1, 2*pi-.35) if s < 0 else (.35, 2*pi-1.1)), 38); shield(B, f, B1-.05, B1+1.05, every=1.0); plated(B, f, B1, B1+.99, 1.2); B.lathe([(1.12, 0), (1.12, .05), (1.02, .08)], x, B1+.01, z, 'y', 36, 'grey')
        q = [(s*3.5, 24.6), (x-s*1.3, 24.75), (x-s*1.3, 27.0), (s*3.15, 27.2)]; deck_plate(B, q if s > 0 else q[::-1], B1-.004, .1, 'lino') if False else B.prism(q if s < 0 else q[::-1], B1-.1, B1-.006, 'grey'); lines_on(B, [(s*3.62, 24.62), (x-s*1.2, 24.72)], B1, h=1.0, every=.8); lines_on(B, [(s*3.3, 27.16), (x-s*1.2, 27.02)], B1, h=1.0, every=.8)
        B.beam((s*5.1, DT+.02, 26.0), (x-s*.1, 9.0, 26.0), .34, .5, 'grey'); [B.beam((s*3.4, 8.7, z+e), (x-s*.9, B1-.75, z+e*.8), .1, .16, 'grey') for e in (-.8, .8)]; ready_box(B, x-s*1.45, B1, z+.95, .6, .5, .4, s*.6); B.rungs(s*5.05, DT+.2, B1, 24.72, 'z-', .38, .34, .1)
        with B.at(T(s*3.61, B1+.02, 25.0) @ RY(s*pi/2)): B.door(0, 0, 0, 'z+', .62, 1.5) if False else None
        # her high-angle director in its pan
        x, v, z = HD_; pan(B, s*x, z, v, B2, 1.62, .62, rungs=False); director94(B, s*x, v, z, s*.3); [B.beam((s*3.7, v-.3, z+e), (s*(x-1.45), v-.3, z+e*.6), .1, .16, 'grey') for e in (-.7, .7)]
        with B.at(T(s*x, 0, z) @ RY(s*2.4)): B.rungs(0, B2+.3, v, .64, 'z+', .36, .34, .1)
    # the trunk of the tower abaft her compass bridge, up to the drum under her director
    B.lathe([(1.95, B2-.02), (1.95, B4+.02)], 0, 0, 20.35, 'y', 46, 'grey'); [B.ring(1.965, .026, 0, h, 20.35, 'y', 46, 5, 'grey') for h in (B3+.06, 19.2)]
    with B.at(T(0, B3+.05, 20.35) @ RY(pi)): B.door(0, 0, 1.92, 'z+', .64, 1.6)
    for a in (2.3, -2.3):
        with B.at(T(0, 0, 20.35) @ RY(a)): B.port(0, 19.0, 1.95, 'z+', .15); B.box(.5, .7, .22, 0, 20.0, 1.98, .03, 'grey')


def compass_bridge(out):
    """Her compass bridge: a faceted front of plate, the row of windows over it right under the roof, its wings open abaft on their knees; its roof a deck for her lookouts, screened all round."""
    B = P('Compass_Bridge'); out.append(B); o = mirror(OE); B.prism(o, B3-.02, B4-.16, 'grey', top=False, bottom=False); deck_plate(B, mirror(PE[:-1]+[(3.7, 21.9)]+[(x+.06, z+.05) for x, z in OE[2:]]), B3, .1, 'lino'); f = whole(OE[1:])
    windows(B, f, B3+2.72, .72, .58, .86, .14); [B.tube([(x*1.004, v, 25+(z-25)*1.004) for x, z in f], r, 5, 'grey') for v, r in ((B3+2.2, .045), (B3+.06, .045), (B3+1.1, .022))]; plated(B, f, B3+.1, B3+2.14, 1.25)
    with B.at(T(0, B3+.05, 21.7) @ RY(pi)): [B.door(q*2.55, 0, 0, 'z+', .72, 1.75) for q in (-1, 1)]
    with B.at(T(0, 0, 29.3)): B.port(0, B3+1.5, 0, 'z+', .14); [B.box(.34, .3, .1, q*1.25, B3+1.5, .03, .02, 'grey') for q in (-1, 1)]
    q = whole([(x*1.05, 25+(z-25)*1.05) for x, z in OE[2:]]); B.tube([(x, B3+2.1, z) for x, z in q], .03, 5, 'grey'); [B.beam((x/1.05, B3+1.92, 25+(z-25)/1.05), (x, B3+2.1, z), .4, .03, 'grey') for x, z in q]                     # the wind deflector under the windows
    k_ = lambda k, y: [(x*k, y, 23.7+(z-23.7)*k) for x, z in mirror(RF)]; rings_(B, [k_(*q)[::-1] for q in ((.97, B4-.28), (.99, B4-.22), (1, B4-.12), (1, B4-.02))]); B.prism([(x, z) for x, _, z in k_(.97, 0)], B4-.3, B4-.275, 'grey', top=False); B.prism([(x, z) for x, _, z in k_(.985, 0)], B4+.02, B4+.03, 'lino', bottom=False)
    f = whole(RF[1:]); shield(B, f, B4-.12, B4+1.05, every=1.1); plated(B, f, B4-.06, B4+.99, 1.3); q = whole([(x*1.05, 23.7+(z-23.7)*1.05) for x, z in RF[3:]]); [B.beam((a[0]/1.05, B4+1.02, 23.7+(a[1]-23.7)/1.05), (a[0]*1.01, B4+1.3, a[1]), .5, .03, 'grey') for a in q]; B.tube([(x*1.008, B4+1.3, z) for x, z in q], .025, 5, 'grey')
    lines_on(B, [(3.85, 17.92), (2.5, 17.56), (-2.5, 17.56), (-3.85, 17.92)], B4+.02, h=1.0, every=1.1)
    for s in (1, -1):
        w = side(PE, s); shield(B, w, B3-.1, B3+1.1, every=1.1); plated(B, w, B3-.05, B3+1.04, 1.3); [bracket(B, (s*3.4 if z > 19.4 else s*3.1, max(z, 19.4)), (s*4.7, z), B3-.1, 1.1, .05) for z in (18.6, 19.8, 21.0)]; lines_on(B, side([(1.0, 17.5), (2.6, 17.5)], s), B3, h=1.0, every=.9)
        with B.at(T(0, 0, 0)): B.prism(side([(0, 17.5), (2.7, 17.5), (2.7, 19.4), (0, 19.4)], s), B3-.1, B3-.09, 'grey', top=False) if False else None
        for x, z in ((4.15, 18.4), (4.45, 21.0)): B.tube([(s*x, B3, z), (s*x, B4-.24, z)], .055, 8, 'grey')
        glasses(B, s*4.4, B3, 19.9, s*1.5, .09); glasses(B, s*4.0, B3, 18.5, s*2.1, .09); lamp60(B, s*3.3, B3, 18.3, s*2.3); voicepipes(B, s*2.9, B3, 21.3, 0, 2, 1.1); B.locker(s*2.5, B3, 20.9, .8, .6, .36, s*pi/2, 'grey') if False else None
        B.lathe([(.17, 0), (.2, .05), (.2, .38), (.13, .46), (0, .48)], s*4.05, B3+.55, 23.6, 'y', 16, 'grey'); B.lathe([(.206, .09), (.206, .33)], s*4.05, B3+.55, 23.6, 'y', 16, 'glass'); B.beam((s*3.7, B3+.51, 23.6), (s*4.3, B3+.51, 23.6), .5, .05, 'grey'); B.cube(.03, .5, 1.1, s*3.8, B3+.8, 24.1, 'black')     # her side lamps in their screens
        for x, z, a in ((4.0, 18.9, 1.8), (4.0, 24.1, 1.5), (3.75, 26.4, 1.2), (3.2, 28.2, .8), (1.6, 29.2, .2)): glasses(B, s*x, B4+.03, z, s*a, .09)       # on the roof: the lookouts' glasses all along its screen, the sights for her light guns, the small rangefinders
        sight95(B, s*3.4, B4+.03, 22.8, s*1.4); rf15(B, s*2.2, B4+.03, 27.3, s*.4, 1.6); voicepipes(B, s*.6, B4+.03, 29.0, 0, 3, 1.05); B.locker(s*3.4, B4+.03, 20.6, .9, .6, .4, s*pi/2, 'grey'); lamp60(B, s*3.0, B4+.03, 18.5, s*2.6)
        B.tube([(s*4.2, B4, 25.4), (s*4.25, B4+3.4, 25.5)], .03, 6, 'grey'); B.tube([(s*2.8, B4, 28.9), (s*2.8, B4+3.0, 29.1)], .028, 6, 'grey')
    compass_stand(B, 0, B4+.03, 27.9); B.tube([(-.05, B4+.03, 18.0), (-.05, B4+4.6, 18.0)], .05, 8, 'grey'); [B.tube([(-.05+.42*math.sin(a)*c_, B4+5.0+.42*math.cos(a), 18.0+.42*math.sin(a)*q_) for a in [2*pi*k/28 for k in range(28)]], .04, 7, 'dark', closed=True) for c_, q_ in ((0, 1), (1, 0))]; [B.rod((e*.7, B4, 18.1+.3*abs(e)), (-.05, B4+3.4, 18.0), .025, 5, 'rail') for e in (-1, 1)]


# ---- her funnel and the house under it ---------------------------------------------------------------------------------------------------------
HH = [(2.1, -11.7), (2.1, -6.9), (3.7, -6.0), (3.7, 9.6), (2.1, 10.5), (2.1, 14.6), (3.1, 15.8), (3.1, 17.8)]
FAFT, FFWD = table([(FT_, 1.8), (10, 1.55), (13, 1.1), (15.4, .55), (19, .1)]), table([(FT_, 7.0), (10, 6.95), (13, 6.95), (15.4, 7.1), (19, 7.2)])
FW, YT, SL, BL = 1.95, 17.35, 1.35, 1.9


def funnel_house(out):
    """The house that takes her uptakes' feet, her galleys and her fans, drawn in abreast her high-angle guns; the clutter on its roof; the galley's own black pipe."""
    A = P('Funnel_House'); out.append(A); o = mirror(HH); lo = lambda x, z: U(x, z)-.05; A.prism(o, lo, FT_-.05, 'grey', top=False, bottom=False); deck_plate(A, lip(o), FT_, .1, 'lino'); A.tube([(x*1.002, U(x, z)+.03, z) for x, z in o], .045, 5, 'grey', closed=True); rng = random.Random(4); a, b = HH[2], HH[3]; b0 = U(3.7, 2)
    dr = (.04, .3, .52, .74, .95); doors(A, a, b, b0+.1, dr, .66, 1.6); lit(A, a, b, 6.95, 1.6, .15, skip=(0, 3, 5, 7, 9)); wall_gear(A, a, b, b0+.1, FT_-.12, [(t, .03) for t in dr], rng, rich=1.4); [A.tube([(s*3.715, 7.3-.12*k, z) for z in (-5.8, 9.4)], .034, 6, 'grey') for s in (1, -1) for k in range(3)]
    for i in range(6): z = -5.0+2.6*i; [A.beam((s*3.705, b0, z), (s*3.705, FT_-.1, z), .09, .02, 'grey') for s in (1, -1)]
    doors(A, HH[4], HH[5], b0+.1, (.5,), .64, 1.55); doors(A, HH[0], HH[1], b0+.1, (.5,), .64, 1.55)
    for s in (1, -1):
        for z, w, h_ in ((3.6, 2.0, 1.1), (-2.0, 2.0, 1.1)):                              # the screened intakes of her boiler rooms
            with A.at(T(s*3.72, 6.0, z) @ RY(s*pi/2)): A.box(w, h_, .06, 0, 0, 0, .02, 'grey'); [A.cube(w-.2, .04, .05, 0, -h_/2+.15+.14*k, .04, 'dark') for k in range(int(h_/.14)-1)]; [A.cube(.035, h_-.14, .07, -w/2+.2+.3*k, 0, .05, 'dark') for k in range(int(w/.3))]
        lines_on(A, side([(3.6, lerp(-5.9, 9.4, i/6)) for i in range(7)], s), FT_, h=.95, every=1.4); lines_on(A, side([(2.0, lerp(10.6, 14.4, i/2)) for i in range(3)], s), FT_, h=.95, every=1.4)
        for x, z, a_, k in ((2.75, 1.2, 1.57, 1.0), (2.75, 4.4, 1.57, 1.0), (2.7, -4.6, 1.57, 1.0)): blower(A, s*x, FT_, z, s*a_, 1.0*k, 1.1*k, 1.1*k)
        for x, z, r, h in ((3.1, 7.6, .28, .85), (2.9, -2.6, .28, .85), (1.3, -10.6, .27, .85), (2.5, 16.8, .26, .8)): mushroom(A, s*x, FT_, z, r, h)
        big(A, s*2.95, FT_, 9.0, .42, s*.3); A.rungs(s*3.71, b0+.3, FT_, .3, 'x+' if s > 0 else 'x-', .42, .34, .11); hosecoil(A, s*3.73, b0+1.4, 6.2, s*pi/2)
    # the house abaft her funnel, black-topped with her galleys' smoke, and the tall black pipe before it
    o = [(1.5, -4.9), (1.75, -4.6), (1.75, -1.6), (1.5, -1.3)]; A.prism(mirror(o), FT_-.02, 9.5, 'grey', top=False, bottom=False); deck_plate(A, lip(mirror(o)), 9.55, .1, 'black'); doors(A, o[1], o[2], FT_+.05, (.5,), .62, 1.45); [A.tube([(x*1.004, v, -3.1+(z+3.1)*1.004) for x, z in mirror(o)], .024, 5, 'grey', closed=True) for v in (FT_+.05, 8.7)]; [A.lathe([(.3, 0), (.3, .7), (.4, .74), (.4, .84), (0, .86)], s*.8, 9.55, -2.4, 'y', 20, 'black') for s in (1, -1)]; blower(A, 0, 9.55, -4.0, pi, .9, .9, .8)
    x, z = 1.55, 12.6; A.lathe([(.66, FT_), (.66, FT_+.1), (.54, FT_+.2)], x, 0, z, 'y', 30, 'grey'); A.lathe([(.52, FT_+.1), (.52, 14.2), (.56, 14.24), (.56, 14.36), (.52, 14.4)], x, 0, z, 'y', 30, 'black'); A.lathe([(.78, 14.72), (.8, 14.78), (.5, 15.05), (0, 15.2)], x, 0, z, 'y', 30, 'black'); A.lathe([(.76, 14.73), (0, 14.74)][::-1], x, 0, z, 'y', 30, 'black'); [A.beam((x+.5*math.cos(a), 14.3, z+.5*math.sin(a)), (x+.62*math.cos(a), 14.78, z+.62*math.sin(a)), .06, .03, 'black') for a in [2*pi*k/6 for k in range(6)]]; [A.ring(.535, .022, x, v, z, 'y', 30, 5, 'black') for v in (9.6, 11.4, 13.0)]; [A.rod((x, 12.6, z), q, .018, 5, 'rail') for q in ((3.0, FT_, 9.7), (-.4, FT_, 10.9))]


def funnel(out):
    """Her one great funnel: the uptakes of her after boilers straight up, those of her fore ones out of the house before it and slanted aft over her deck into its face, a gap to see daylight through under them; its head cut on a slope under a black cap."""
    A = P('Funnel'); out.append(A); N = 64; base = oval(1, 1, N, .3); yt, sl, bl = YT, SL, BL; HT = FT_; s_ = lambda y: sl*max(0, min(1, (y-12.6)/(yt-bl-12.6))) if y < yt-bl else sl
    def ring(y, k=1.0, e=0.0):
        a, b = FAFT(y), FFWD(y); c, l = (a+b)/2, (b-a)/2; return [(x*(FW*k+e), y+s_(y)*(q+1)/2, c+q*(l*k+e)-.03*s_(y)*(q+1)/2) for x, q in base]
    ys = [HT+.15, 9, 10.5, 12, 12.9, 13.8, 14.7, yt-bl]; A.loft([ring(HT-.03, 1.03), ring(HT+.08, 1.03)]+[ring(y) for y in ys], 'grey', caps=False); A.loft([ring(yt-bl), ring(yt-bl, 1, .035), ring(yt-.16, 1, .035), ring(yt-.1, 1, .12), ring(yt, 1, .12), ring(yt+.02, 1, 0), ring(yt-.12, .965), ring(yt-1.5, .95)], 'black', caps=False); A.loft([ring(yt-1.56, .955), ring(yt-1.5, .955)], 'black')
    A.tube(ring(yt-bl, 1, .045), .035, 5, 'grey', closed=True); [A.tube(ring(v, 1, .012), .024, 5, 'grey', closed=True) for v in (8.8, 10.4, 12.0, 13.4, 14.7)]; [A.tube(ring(v, 1, .05), .02, 4, 'black', closed=True) for v in (yt-1.3, yt-.7)]
    for i in range(0, N, 5): p = [ring(v, 1, .006)[i] for v in ys]; [A.beam(a, b, .07, .014, 'grey') for a, b in zip(p, p[1:])]
    c, l = (FAFT(yt)+FFWD(yt))/2, (FFWD(yt)-FAFT(yt))/2; hy = lambda q: yt+sl*(q+1)/2; cz = lambda q: c+q*l-.03*sl*(q+1)/2
    for e in [lerp(-.9, .9, i/11) for i in range(12)]: x = FW*max(0, 1-abs(e)**2.6)**(1/2.6)*.95; A.beam((-x, hy(e)-.22, cz(e)), (x, hy(e)-.22, cz(e)), .05, .15, 'black')
    for u in (-.5, 0, .5): x = max(0, 1-abs(u)**2.6)**(1/2.6)*.94; A.beam((u*FW, hy(-x)-.22, cz(-x)), (u*FW, hy(x)-.22, cz(x)), .05, .15, 'black')
    [A.tube([(FW*u, hy(q_)+.12+.7*(1-q_*q_*1.1), cz(q_*.94)) for q_ in [lerp(-.94, .94, i/14) for i in range(15)]], .03, 5, 'black') for u in (-.4, .4)]; [A.tube([(FW*.96*math.cos(t), hy(q_)+.1+.58*math.sin(t), cz(q_)) for t in [pi*i/12 for i in range(13)]], .03, 5, 'black') for q_ in (-.6, -.2, .2, .6)]            # the hoops over her head
    for t, rr, tp in ((2.72, .14, 16.9), (-2.72, .14, 16.9), (pi, .1, 17.0), (1.75, .1, 14.8), (-1.75, .1, 14.8), (2.2, .1, 16.4), (-2.2, .1, 16.4)):       # the steam pipes up its after end and its sides
        i = min(range(N), key=lambda i: abs((math.atan2(base[i][0], base[i][1])-t+pi) % (2*pi)-pi)); nx, nz = math.sin(t), math.cos(t); y0 = HT+.02
        def g(v): u = (v-y0)/(tp-y0); p = ring(lerp(y0, min(tp, yt-.1), u))[i]; return (p[0]+nx*(rr+.12), p[1] if u < 1 else p[1]+.5, p[2]+nz*(rr+.12))
        q = [g(lerp(y0, tp, k/9)) for k in range(10)]; A.tube(q, rr, 10, 'grey'); A.ring(rr+.015, .026, *q[-1], 'y', 12, 4, 'grey'); [(A.beam(q[k], (q[k][0]-nx*(rr+.14), q[k][1], q[k][2]-nz*(rr+.14)), .08, .08, 'grey'), A.ring(rr+.015, .024, *q[k], 'y', 12, 4, 'grey')) for k in (2, 5, 7)]
    for y in (10.0, yt-bl-.7): [A.tube([(x, yy, z) for x, yy, z in ring(y, 1, .16)[i:i+8]], .018, 4, 'rail') for i in range(3, N-6, 11)]
    k = min(range(N), key=lambda i: abs(base[i][0]+.45)+(9 if base[i][1] > 0 else 0)); v = HT+.4
    while v < yt-.2: p = ring(v)[k]; A.tube([(p[0]-.17, p[1], p[2]+.02), (p[0]-.17, p[1], p[2]-.16), (p[0]+.17, p[1], p[2]-.16), (p[0]+.17, p[1], p[2]+.02)], .014, 4, 'rail'); v += .35
    # the trunk: up out of the house before it, aft at a slant, into its face
    from hullform import spline
    W = 1.7; M = 44; C = [(11.75, 7.3, 1.3), (11.35, 8.2, 1.36), (10.5, 9.35, 1.42), (9.4, 10.5, 1.45), (8.3, 11.6, 1.45), (7.2, 12.65, 1.4), (6.1, 13.65, 1.25), (5.1, 14.5, 1.0)]; d_ = [0.0]
    for p, q in zip(C, C[1:]): d_.append(d_[-1]+math.dist(p[:2], q[:2]))
    fz, fy, fh = (spline(d_, [p[k] for p in C]) for k in range(3)); e_ = .68
    def sec(u, k=1.0):
        a, b_ = Vector((0, fy(u-.02), fz(u-.02))), Vector((0, fy(u+.02), fz(u+.02))); g = (b_-a).normalized(); up = Vector((0, -g.z, g.y)); c0 = Vector((0, fy(u), fz(u))); h = fh(u); return [tuple(c0+Vector((W*k*(abs(math.cos(t))**e_)*math.copysign(1, math.cos(t)), 0, 0))+up*(h*k*(abs(math.sin(t))**e_)*math.copysign(1, math.sin(t)))) for t in [2*pi*i/M for i in range(M)]]
    G = [sec(lerp(.03, d_[-1]-.02, i/34)) for i in range(35)]; V = [p for g in G for p in g]; A.add(V, [(j*M+i, (j+1)*M+i, (j+1)*M+(i+1) % M, j*M+(i+1) % M)[::-1] for j in range(len(G)-1) for i in range(M)], 'grey'); [A.tube(sec(u, 1.006), .028, 5, 'grey', closed=True) for u in [lerp(.6, d_[-1]-2.6, i/5) for i in range(6)]]; A.prism([(x*1.12, 11.9+(z-11.9)*1.1) for x, z in [(1.75*math.copysign(abs(math.cos(t))**.7, math.cos(t)), 11.72+1.3*math.copysign(abs(math.sin(t))**.7, math.sin(t))) for t in [2*pi*i/40 for i in range(40)]]][::-1], FT_-.02, FT_+.14, 'grey', bottom=False)
    for s in (1, -1):
        for off, rr in ((.0, .13), (.5, .09)):                                            # the pipes along its flanks, up with the slant of it and on up her funnel
            q = [(s*(W+.12+rr), fy(u)+.55-off, fz(u)+.1) for u in [lerp(.35, d_[-1]-2.0, i/6) for i in range(7)]]+[(s*(FW+.1+rr), 13.6-off, 5.9), (s*(FW+.1+rr), 14.6-off, 5.6), (s*(FW+.1+rr), 16.4-off, 5.5)]; q = [(s*(W+.12+rr), FT_-.02, 11.7)]+q; A.tube(q, rr, 11, 'grey'); A.ring(rr+.015, .026, *q[-1], 'y', 12, 4, 'grey'); [A.beam(p, (p[0]-s*(rr+.16), p[1], p[2]), .08, .08, 'grey') for p in q[2:9:2]]
        for u in [lerp(.7, d_[-1]-2.4, i/13) for i in range(14)]: g = sec(u); p = min(g, key=lambda r: abs(r[0]-s*.8)+(9 if r[1] < fy(u) else 0)); A.tube([(p[0]-.18, p[1]-.02, p[2]), (p[0]-.18, p[1]+.1, p[2]+.1), (p[0]+.18, p[1]+.1, p[2]+.1), (p[0]+.18, p[1]-.02, p[2])], .015, 4, 'rail')
        with A.at(T(s*(W-.02), 9.9, 9.95) @ RY(s*pi/2) @ RZ(s*-.8)): A.box(1.1, .75, .06, 0, 0, 0, .02, 'grey'); [A.lathe([(.03, 0), (.02, .03), (0, .035)], e*.46, f_*.3, .03, 'z', 6, 'grey') for e in (-1, 0, 1) for f_ in (-1, 1)]


# ---- the round-fronted house and her hangar ------------------------------------------------------------------------------------------------------
RO = [(6.4, -22.0)]+[(6.4*math.cos(a)**.8, -17.8+6.0*math.sin(a)**.8) for a in [1.5*i/11 for i in range(12)]]
HA_ = [(6.4, -43.0), (6.4, -22.0)]


def round_house(out):
    """The round-fronted house before her hangar: her aeroplanes' workshops and the after end of her fire control; her searchlights in their pans and a pair of light guns on its roof."""
    A = P('Round_House'); out.append(A); rng = random.Random(8); lo = lambda x, z: U(x, z)-.05; o = mirror(RO); A.prism(o, lo, RH-.05, 'grey', top=False, bottom=False); deck_plate(A, lip(o), RH, .1, 'lino'); b0 = U(6, -18)
    for v in (b0+.05, 7.5, 7.6, 10.1): A.tube([(x*1.002, v, -17+(z+17)*1.002) for x, z in o], .026 if v > 5.5 else .045, 5, 'grey', closed=True)
    A.wall([(6.38, -22.0), (-6.38, -22.0)][::-1], HG, RH-.05, .05) if False else None
    doors(A, RO[0], RO[1], b0+.1, (.3, .82), .68, 1.6); [ports(A, RO[i], RO[i+1], v, (.5,), .16) for i in (1, 3, 4, 6, 7, 9, 10) for v in (6.9, 9.3, 11.6)]; [wall_gear(A, RO[i], RO[i+1], b0+.12, RH-.2, [(.3, .06), (.82, .06)] if not i else [], rng) for i in (0,)]
    with A.at(T(0, 0, -11.8)): A.door(0, FT_+.06, 0, 'z+', .68, 1.6); [A.port(q, 11.5, 0, 'z+', .15) for q in (-.55, .55)]; A.box(1.2, .05, .4, 0, 9.5, .2, .02, 'grey')
    for x, z in RO[1::2]: [A.beam((s*x*1.003, b0, -17+(z+17)*1.003), (s*x*1.003, RH-.1, -17+(z+17)*1.003), .1, .02, 'grey') for s in (1, -1)]
    for s in (1, -1):
        for z, w, h in ((-20.4, 1.7, 2.0), (-18.4, 1.0, 1.4)):
            with A.at(T(s*6.41, 9.1, z) @ RY(s*pi/2)): A.box(w, h, .07, 0, 0, 0, .02, 'grey'); [A.cube(w-.2, .05, .05, 0, -h/2+.14+.15*k, .05, 'dark') for k in range(int((h-.15)/.15))]
        # a light gun in its screen
        x, v, z, _ = A3[1]; f = ring_of(s*x, z, 1.72, *((.2, pi+.55) if s > 0 else (pi-.55, 2*pi-.2)), 26); f = [(a, b) for a, b in f]; shield(A, f, RH-.02, RH+1.0, every=1.0); A.lathe([(1.12, 0), (1.12, .05), (1.02, .08)], s*x, RH-.01, z, 'y', 34, 'grey'); ready_box(A, s*(x-1.75), RH, z-.4, .75, .55, .42, s*pi/2)
        # her searchlight
        x, z = s*3.3, -19.2; pan(A, x, z, 13.9, RH, 1.42); A.lathe([(.62, 0), (.62, .06), (.5, .1), (.42, .5), (.52, .56), (.52, .66), (0, .66)], x, 13.89, z, 'y', 28, 'grey'); LAMPS.append(('sl_jpn110', x, 14.56, z, s))
        lines_on(A, side([(6.28, -21.6), (6.28, -17.9), (6.05, -16.9)], s), RH, h=.95, every=1.4); mushroom(A, s*5.3, RH, -18.6, .28, .85); A.rungs(s*6.42, b0+.3, RH, -17.0 if False else -21.6, 'x+' if s > 0 else 'x-', .42, .34, .11); glasses(A, s*5.5, RH, -17.0, s*1.5)
        raft(A, s*6.44, b0+.35, -19.8, s*pi/2, 1.9, 1.4) if False else None; A.locker(s*1.5, RH, -20.6, 1.1, .7, .45, 0, 'grey'); A.tube([(s*5.9, RH, -20.9), (s*5.9, RH+4.2, -21.0)], .035, 7, 'grey')
    # the drum her light guns were controlled from, between them
    A.lathe([(1.2, RH-.02), (1.2, 14.1), (1.27, 14.15), (1.27, 14.25), (0, 14.25)], 0, 0, -15.0, 'y', 44, 'grey'); [A.ring(1.212, .024, 0, v, -15.0, 'y', 44, 5, 'grey') for v in (RH+.08, 13.5)]; f = ring_of(0, -15.0, 1.23, .5, 2*pi-.5, 30); shield(A, f, 14.2, 15.15, every=1.0); [sight95(A, s*.52, 14.25, -14.8, s*1.3) for s in (1, -1)]
    with A.at(T(0, RH+.05, -15.0) @ RY(pi)): A.door(0, 0, 1.19, 'z+', .54, 1.3)
    lines_on(A, whole([(2.0, -12.15), (1.0, -11.95)]), RH, h=.95, every=1.2); hatch(A, 0, RH, -18.0, .9, 1.2)


def hangar(out):
    """Her hangar, for the six big reconnaissance seaplanes she was built round: its side walls on their frames, the rolling doors in them, its after end open on to her catapult under a rolled shutter, its roof with a pair of light guns and the house her mainmast stands on."""
    A = P('Hangar'); out.append(A); rng = random.Random(6); lo = lambda x, z: U(x, z)-.05; a, b = HA_; b0 = U(6.3, -32); x0 = 6.4; W, TOP = 4.75, 10.4
    for s in (1, -1):
        w = [(s*x0, -43.0), (s*x0, -21.96)]; w = w if s > 0 else w[::-1]; A.wall(w, lo, HG-.05, .06); A.tube([(s*(x0+.01), U(x0, z)+.03, z) for z in (-43, -36, -29, -22)], .045, 5, 'grey'); [A.tube([(s*(x0+.012), v, z) for z in (-43, -22)], .026, 5, 'grey') for v in (7.4, 7.5, 9.7, HG-.12)]
        for i in range(10): z = -42.9+2.31*i; A.beam((s*(x0+.03), b0-.1, z), (s*(x0+.03), HG-.12, z), .13, .07, 'grey')      # its frames
        # the after end: a wall either side of the door, its frame
        q = [(s*W, -43.0), (s*x0, -43.0)]; A.wall(q if s < 0 else q[::-1], lo, HG-.05, .06) if False else A.prism(([(s*W, -43.0), (s*(x0-.05), -43.0), (s*(x0-.05), -42.9), (s*W, -42.9)] if s < 0 else [(s*W, -42.9), (s*(x0-.05), -42.9), (s*(x0-.05), -43.0), (s*W, -43.0)]), lo, HG-.05, 'grey')
        A.beam((s*W, b0-.2, -43.1), (s*W, TOP, -43.1), .24, .3, 'grey'); A.beam((s*(x0-.03), b0-.2, -43.0), (s*(x0-.03), HG-.06, -43.0), .2, .2, 'grey'); A.beam((s*(W-.02), b0-.2, -42.0), (s*(W-.02), TOP, -42.0), 1.9, .08, 'grey') if False else None
        with A.at(T(s*5.6, b0+.05, -43.0) @ RY(pi)): A.door(0, 0, 0, 'z+', .7, 1.65); A.port(0, 2.5, 0, 'z+', .15); A.port(0, 5.2, 0, 'z+', .15); A.box(.5, .7, .2, 0, 3.6, .1, .03, 'grey')
        in_ = [(s*(W+.0), -42.9), (s*(W+.0), -39.6)]; A.wall(in_ if s < 0 else in_[::-1], lo, TOP+.02, .05)                                      # inside the door: its side walls
        # the rolling doors in its side, the small doors between them, ports along its top
        for z in (-38.2, -31.3):
            with A.at(T(s*x0, 0, z) @ RY(s*pi/2)):
                A.box(3.7, 3.1, .1, 0, b0+1.62, .02, .02, 'grey'); [A.beam((-1.68, b0+.16+.2*k, .08), (1.68, b0+.16+.2*k, .08), .035, .05, 'dark') for k in range(15)]; [A.beam((e*1.8, b0, .1), (e*1.8, b0+3.3, .1), .12, .12, 'grey') for e in (-1, 1)]; A.lathe([(.24, -1.95), (.24, 1.95)], 0, b0+3.42, .12, 'x', 18, 'grey'); [A.lathe([(.27, -.04), (.27, .04), (0, .04)], e*1.98, b0+3.42, .12, 'x', 18, 'grey') for e in (-1, 1)]; A.beam((-2.0, b0+3.72, .22), (2.0, b0+3.72, .22), .5, .04, 'grey')
        doors(A, (x0+.03, -43), (x0+.03, -22), b0+.08, (.4, .66, .9), .7, 1.65, (s,)); lit(A, (x0, -42.6), (x0, -22.4), 10.6, 1.9, .16, sg=(s,)); lit(A, (x0, -29.0), (x0, -22.4), 8.6, 1.6, .16, sg=(s,))
        for z, w_, h in ((-26.4, 1.8, 2.6), (-34.8, 1.1, 1.6)):
            with A.at(T(s*(x0+.02), 8.3, z) @ RY(s*pi/2)): A.box(w_, h, .07, 0, 0, 0, .02, 'grey'); [A.cube(w_-.2, .05, .05, 0, -h/2+.14+.2*k, .05, 'dark') for k in range(int((h-.15)/.2))]
        A.rungs(s*(x0+.03), b0+.3, HG, -24.2, 'x+' if s > 0 else 'x-', .42, .34, .11); A.rungs(s*(x0+.03), b0+.3, HG, -41.2, 'x+' if s > 0 else 'x-', .42, .34, .11) if s > 0 else None
        for k in range(3): A.tube([(s*(x0+.08), 11.3-.12*k, z) for z in (-42.6, -22.4)], .034, 6, 'grey')
        lines_on(A, side([(6.28, lerp(-38.2, -22.4, i/7)) for i in range(8)], s), HG, h=.95, every=1.4)
        # the light gun at its after corner
        x, v, z, _ = A3[2]; f = ring_of(s*x, z, 1.75, *((-.9, pi+.2) if s > 0 else (pi-.2, 2*pi+.9)), 28); shield(A, f, HG-.02, HG+1.0, every=1.0); A.lathe([(1.12, 0), (1.12, .05), (1.02, .08)], s*x, HG-.01, z, 'y', 34, 'grey'); [ready_box(A, s*(x-1.9), HG, z+e, .75, .55, .42, s*pi/2) for e in (-.6, .6)]
        for x, z, r, h in ((5.2, -36.6, .32, .95), (3.9, -35.4, .3, .9), (5.4, -29.4, .32, .95), (4.2, -25.6, .3, .9), (5.3, -23.4, .28, .85)): mushroom(A, s*x, HG, z, r, h)
        A.box(1.6, .5, 2.4, s*3.8, HG+.25, -32.2, .04, 'grey'); [A.cube(1.3, .04, .5, s*3.8, HG+.52, -32.2+e, 'glass') for e in (-.75, 0, .75)]; A.box(1.6, .5, 2.4, s*3.8, HG+.25, -27.6, .04, 'grey'); [A.cube(1.3, .04, .5, s*3.8, HG+.52, -27.6+e, 'glass') for e in (-.75, 0, .75)]; hosereel(A, s*3.0, HG, -24.0, 0, .38, .6); A.locker(s*5.5, HG, -31.8, 1.4, .7, .5, s*pi/2, 'grey')
    deck_plate(A, lip(mirror([(x0, -43.0), (x0, -21.98)])), HG, .1, 'lino')
    A.prism([(W, -43.0), (W, -42.9), (-W, -42.9), (-W, -43.0)], TOP, HG-.05, 'grey'); A.prism([(W, -42.95), (W, -39.6), (-W, -39.6), (-W, -42.95)][::-1], TOP, TOP+.04, 'grey', top=False)                            # over the door, and its ceiling inside
    A.lathe([(.42, -W-.1), (.42, W+.1)], 0, TOP+.42, -43.3, 'x', 24, 'grey'); [A.lathe([(.48, -.05), (.48, .05), (0, .05)], e*(W+.12), TOP+.42, -43.3, 'x' if e > 0 else '-x', 24, 'grey') for e in (-1, 1)]; [A.beam((e, TOP+.75, -43.0), (e, TOP+.95, -43.75), .12, .06, 'grey') for e in [lerp(-W, W, i/6) for i in range(7)]]; A.beam((-W-.2, TOP+.97, -43.4), (W+.2, TOP+.97, -43.4), .8, .04, 'grey')
    A.prism([(W, -39.6), (W, -39.5), (-W, -39.5), (-W, -39.6)], lo, TOP+.04, 'grey'); [A.beam((-W+.1, v, -39.66), (W-.1, v, -39.66), .05, .06, 'dark') for v in [b0+.2+.26*k for k in range(20)]]; [A.beam((e, b0, -39.7), (e, TOP, -39.7), .12, .1, 'grey') for e in (-W+.1, -1.6, 1.6, W-.1)]                                   # the shutter inside it, let down behind her spare machine's stowage
    for k in range(5): z = -42.6+.75*k; A.beam((-W+.05, TOP-.14, z), (W-.05, TOP-.14, z), .1, .22, 'grey')
    # the house on its roof, her mainmast's feet on that
    o = [(2.3, -38.4), (2.6, -38.0), (2.6, -29.6), (2.3, -29.2)]; A.prism(mirror(o), HG-.02, 13.95, 'grey', top=False, bottom=False); deck_plate(A, lip(mirror(o)), 14.0, .1, 'grey'); doors(A, o[1], o[2], HG+.06, (.12, .55, .86), .66, 1.55); lit(A, o[1], o[2], 13.25, 1.5, .15, skip=(0, 3, 5)); wall_gear(A, o[1], o[2], HG+.1, 13.85, [(.12, .06), (.55, .06), (.86, .06)], rng); [A.tube([(x*1.003, v, -33.8+(z+33.8)*1.003) for x, z in mirror(o)], .026, 5, 'grey', closed=True) for v in (HG+.05, 12.9)]
    lines_on(A, [(x*.97, -33.8+(z+33.8)*.99) for x, z in mirror(o)]+[(o[0][0]*.97, -38.35)], 14.0, h=.95, every=1.4); [mushroom(A, s*1.9, 14.0, z, .27, .8) for s in (1, -1) for z in (-37.2, -30.6)]; lamp60(A, 0, 14.0, -37.4, pi); [glasses(A, s*2.1, 14.0, -35.8, s*1.7) for s in (1, -1)]


# ---- her crane, her boats, her deck gear amidships ---------------------------------------------------------------------------------------------------------------
def crane(out):
    """The crane at the after corner of her hangar to starboard, its long lattice jib stowed forward up along the hangar's side."""
    M_ = P('Crane'); out.append(M_); x, z = -6.75, -44.6; b = U(6.7, z); H = 12.4
    M_.lathe([(.78, b-.05), (.78, b+.12), (.6, b+.26), (.55, 8.0), (.44, H-.5), (.52, H-.42), (.52, H-.05), (0, H)], x, 0, z, 'y', 32, 'grey'); [M_.ring(.57-.014*k, .028, x, b+1.2+1.3*k, z, 'y', 28, 5, 'grey') for k in range(5)]; M_.beam((x+.2, 10.9, z+.2), (-6.0, 10.9, -42.98), .3, .3, 'grey'); M_.beam((x+.2, 7.6, z+.2), (-6.0, 7.6, -42.98), .3, .3, 'grey')
    k0, k1 = Vector((x-.18, b+2.0, z+.75)), Vector((-7.02, 12.35, -22.2)); d = (k1-k0).normalized(); sd = Vector((1, 0, 0)); up = d.cross(sd).normalized(); up = up if up.y > 0 else -up; N1 = 22; R_ = []
    for i in range(N1+1): c = k0+(k1-k0)*(i/N1); w = table([(0, .14), (4, .34), (16, .36), (N1, .14)])(i); R_.append([tuple(c+sd*(p*w*.82)+up*(q*w)) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    for k in range(4): M_.tube([r[k] for r in R_], .055, 7, 'grey')
    for i in range(N1):
        for k in range(4): M_.rod(R_[i][k if (i+k) % 2 else (k+1) % 4], R_[i+1][(k+1) % 4 if (i+k) % 2 else k], .026, 5, 'grey'); M_.rod(R_[i][k], R_[i][(k+1) % 4], .026, 5, 'grey')
    M_.box(.7, .7, .9, k0.x, k0.y-.05, k0.z-.15, .06, 'grey'); [M_.lathe([(.28, -.03), (.28, .03), (0, .03)], k1.x+q*.12, k1.y+.02, k1.z+.1, 'x', 18, 'dark') for q in (-1, 1)]; [M_.rod((x+q*.2, H-.1, z+.3), (k1.x+q*.12, k1.y+.25, k1.z), .018, 5, 'rail') for q in (-1, 1)]; [M_.rod((k1.x+q*.06, k1.y, k1.z+.3), (k1.x+q*.06, k1.y-1.6, k1.z+.3), .013, 4, 'rail') for q in (-1, 1)]; M_.lathe([(0, 0), (.13, -.05), (.18, -.28), (.13, -.5), (.05, -.56), (.05, -.72), (0, -.72)], k1.x, k1.y-1.55, k1.z+.3, 'y', 14, 'dark')
    M_.beam((-6.44, 9.2, -30.0), (-7.3, 9.2, -30.0), .3, .16, 'grey'); M_.beam((-6.44, 8.4, -30.0), (-7.2, 9.1, -30.0), .1, .1, 'grey')      # the crutch it lies in
    M_.box(1.1, .8, .9, -4.2, b+.45, -44.6, .05, 'grey') if False else None; M_.box(1.0, .85, .8, x+1.5, b+.42, z-.1, .05, 'grey'); M_.cyl(.26, .9, x+1.5, b+.95, z-.1, 'x', 18, .02, 'dark'); M_.handwheel(.22, x+1.5, b+.6, z-.55, ax='z', mat='dark', knob=False)


def boats(out):
    """A launch on chocks at either side of her funnel, a cutter turned in at its davits at either side of her bridge."""
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        z = .4; b = U(5.9, z); us.launch(A, s*5.95, b+1.35, z, 10.4, 2.6, 1.4, cover=True); [A.beam((s*5.05, b+.42, z+e), (s*6.85, b+.42, z+e), .2, .88, 'wood') for e in (-3.0, 0, 3.0)]
        for z, l, make in ((31.7, 9.0, True), (.4, 11.6, False)):
            xb = s*(ME(z)-.15) if make else s*6.3; v = U(7, z)+1.35; t0 = U(7, z)
            if make: A.whaleboat(xb, v, z, L=l, B=2.3, H=1.1, yaw=0, cover=s < 0, gripes=(-2.2, 2.2))
            for e in (-l*.38, l*.38) if make else (-5.7, 5.5):
                zz = z+e; a = s*(ME(zz)-(1.4 if make else .55)); t = U(abs(a), zz); r_ = .1 if make else .12; q = [(a, t, zz), (a, t+2.7, zz), (a+s*.05, t+3.5, zz), (a+s*.3, t+4.05, zz), (a+s*.75, t+4.3, zz), (xb+s*.05, t+4.28, zz)] if make else [(a, t-.1, zz), (a, t+2.2, zz), (a-s*.05, t+3.2, zz), (a-s*.25, t+4.0, zz), (a-s*.7, t+4.45, zz), (xb, t+4.5, zz)]; A.tube(q, r_, 10, 'grey'); A.lathe([(.27, 0), (.27, .08), (.17, .24), (.16, .95), (0, .95)], a, t, zz, 'y', 16, 'grey'); A.lathe([(.06, 0), (.12, -.06), (.12, -.26), (0, -.31)], q[-1][0], q[-1][1]-.05, zz, 'y', 10, 'dark')
                if make: [A.rod((xb+k, t+3.94, zz), (xb+k, v+1.05, z+e*.96), .013, 4, 'rail') for k in (-.06, .06)]; A.box(.15, .26, .14, xb, v+1.15, z+e*.96, .02, 'dark'); A.beam((a, v+.35, z+e*.7), (xb+s*.1, v+.2, z+e*.7), .12, .14, 'wood'); A.beam((a, U(abs(a), zz), z+e*.7), (a, v+.4, z+e*.7), .1, .1, 'grey')
                else: [A.rod((q[-1][0]+k, t+4.16, zz), (s*5.95+k, b+2.5, .4+e*.8), .013, 4, 'rail') for k in (-.05, .05)]
            A.rod((s*(ME(z)-1.4), t0+3.5, z-l*.38), (s*(ME(z)-1.4), t0+3.5, z+l*.38), .014, 4, 'rail') if make else A.rod((s*(ME(z)-.6), t0+3.2, z-5.7), (s*(ME(z)-.6), t0+3.2, z+5.5), .014, 4, 'rail')


def waist(out):
    A = P('Waist'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((4.9, 8.4, .3, .9), (4.4, -5.6 if False else 6.8, .28, .85), (7.2, 18.8, .28, .85), (7.2, -14.6, .3, .9)): mushroom(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((6.9, 8.2, .82, 1.1), (6.9, -15.8 if False else -5.3, .8, .9), (7.0, 41.0 if False else 24.4, .7, 1.1)): hatch(A, s*x, U(x, z), z, w, l)
        hosereel(A, s*7.3, U(7.3, 6.6), 6.4, s*pi/2, .38, .6); A.locker(s*4.5, U(4.5, 1), 1.4 if False else 9.8, 1.0, .7, .5, 0, 'grey') if False else None; A.locker(s*7.5, U(7.5, -21), -30.4, 1.4, .8, .6, s*pi/2, 'grey') if False else None
        for z in (-17.6, -34.6, 8.4): bitt(A, s*(ME(z)-.55), U(7, z), z, 0, .14, .48, .7)
        K_ if True else None
        lines_on(A, side([(ME(z)-.12, z) for z in [lerp(-5.6, 9.2, i/7) for i in range(8)]], s), lambda x, z: U(x, z)-.01, h=1.0, every=1.6); lines_on(A, side([(ME(z)-.12, z) for z in [lerp(-43.0, -13.2, i/14) for i in range(15)]], s), lambda x, z: U(x, z)-.01, h=1.0, every=1.6)


# ---- her quarterdeck and the catapult on it ----------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); x, y, z = CP; b = U(0, z); d = lambda a, zz: U(a, zz)
    for e in (-5.4, -3.6, -1.8, 0, 1.8, 3.6, 5.4): F.tube([(e, d(e, q)+.005, q) for q in [lerp(-43.2, -50 if abs(e) > 5 else -56 if abs(e) > 3 else -64, i/10) for i in range(11)]], .012, 4, 'brass')
    seams(F, -88.6, -44.0, 12)
    # the catapult's column, the roller path round it that carried the length of its girder
    F.lathe([(1.95, b-.1), (1.95, b+.12), (1.7, b+.24), (1.45, y-.45), (1.7, y-.25), (1.7, y), (0, y)], 0, 0, z, 'y', 56, 'grey'); F.bolts(30, 1.83, 0, b+.12, z, r=.028); [F.beam((1.62*math.sin(a), b+.2, z+1.62*math.cos(a)), (1.5*math.sin(a), y-.4, z+1.5*math.cos(a)), .1, .14, 'grey') for a in [2*pi*(k+.5)/12 for k in range(12)]]
    R = 3.9; f = [(R*math.sin(a), z+R*math.cos(a)) for a in [2*pi*k/72 for k in range(72)]]; g = lambda k, h: [(a*k, d(a*k, z+(c-z)*k)+h, z+(c-z)*k) for a, c in f]; rings_(F, [g(1.06, -.03)[::-1], g(1.06, .06)[::-1], g(1.02, .1)[::-1], g(1.02, .2)[::-1], g(.98, .2)[::-1], g(.98, .1)[::-1], g(.94, .06)[::-1], g(.94, -.03)[::-1]], cap=False); [F.box(.34, .1, .12, 1.0*p[0], p[1], p[2], .02, 'grey', RY(2*pi*i/24)) for i, p in enumerate(g(1.1, .04)[::3])]
    for zz in (-47.2,): v = d(0, zz); F.lathe([(1.5, -.06), (1.5, .07), (1.42, .1), (0, .1)], 0, v, zz, 'y', 48, 'grey'); F.lathe([(1.34, .115), (0, .115)], 0, v, zz, 'y', 40, 'lino'); F.bolts(20, 1.38, 0, v+.1, zz, r=.024); [F.beam((e, v+.13, zz-1.45), (e, v+.13, zz+1.45), .09, .08, 'dark') for e in (-.34, .34)]                         # the turntable outside her hangar's door, the rails to it and on
    [F.beam((e, d(e, a)+.05, a), (e, d(e, c)+.05, c), .09, .09, 'dark') for e in (-.34, .34) for a, c in ((-40.0, -45.7), (-48.7, -58), (-58, -67.6))]; [F.beam((s*1.5, d(1.5, -47.2+e)+.05, -47.2+e), (s*5.6, d(5.6, -48.4+e)+.05, -48.4+e), .09, .09, 'dark') for e in (-.34, .34) for s in (1, -1)]
    for sg in (1, -1):
        for zz, w, r, hh in ((-46.0, 5.0, .31, .92), (-55.0, 5.4, .3, .9), (-60.8, 3.6, .3, .9), (-64.6, 4.6, .28, .85), (-78.0, 2.9, .28, .85), (-81.8, 2.1, .25, .78), (-86.4, 1.9, .23, .72), (-89.8, 1.6, .22, .7)): mushroom(F, sg*w, U(w, zz), zz, r, hh)
        cowl(F, sg*4.3, U(4.3, -58.0), -58.2, pi, .26, 1.3); hosereel(F, sg*5.7, U(5.7, -53.0), -53.0, sg*pi/2, .38, .6); hosereel(F, sg*3.7, U(3.7, -79.6), -79.8, sg*pi/2, .32, .5)
        for x, zz, w, l in ((3.4, -52.0, .85, 1.2), (3.2, -56.4, .85, 1.2), (2.3, -84.6, .75, 1.05)): hatch(F, sg*x, U(x, zz), zz, w, l)
        for x, zz, l in ((6.0, -50.0, 1.5), (5.2, -61.4, 1.4)): F.locker(sg*x, U(x, zz)-.01, zz, l, .8, .6, sg*pi/2, 'grey')
        for zz in (-48.8, -63.0, -77.0, -87.8): e = ME(zz); a = math.atan2(ME(zz-.4)-ME(zz+.4), .8); chock(F, sg*(e-.22), U(e-.2, zz), zz, -sg*a, .92, .37)
        for zz in (-51.4, -66.6, -80.4, -89.2): e = ME(zz); a = math.atan2(ME(zz-.4)-ME(zz+.4), .8); bitt(F, sg*(e-.7), U(e-.7, zz), zz, -sg*a, .14, .5, .74)
        charge_rack(F, sg*1.25, U(1.25, -89.8)-.01, -88.6, 4, pi/2) if False else None; [F.lathe([(0, 0), (.24, .01), (.26, .05), (.26, 1.05), (.2, 1.16), (.08, 1.2), (.08, 1.3), (0, 1.31)], sg*.5, U(0, -93.4), -93.4, 'y', 20, 'grey')]
    for zz, w, l in ((-86.0, .85, 1.2), (-82.4, .8, 1.1)): hatch(F, 0, U(0, zz), zz, w, l)
    zz = -89.4; v = U(0, zz); F.lathe([(.66, -.04), (.66, .07), (.53, .12), (.4, .24), (.31, .36), (.29, .7), (.35, .87), (.47, .95), (.47, 1.06), (.36, 1.14), (0, 1.18)], 0, v, zz, 'y', 28, 'grey')
    K_.lines(F, fr(-45.6), fr(-90.8), 1.6, h=1.0); o = [(ME(z_)-.14, z_) for z_ in (-90.8, -92.4, -93.8)]+[(1.3, -94.9), (.5, -95.4)]; lines_on(F, whole(o), lambda x, z: U(x, z)-.01, h=1.0, every=1.3)
    z = -95.2; v = U(0, z); F.tube([(.28, v, z), (.28, v+4.2, z-2.6)], .045, 8, 'grey'); F.lathe([(.09, 0), (.09, .06), (0, .14)], .28, v+4.2, z-2.6, 'y', 10, 'grey'); [F.rod((.28+q*.5, v, z+.6), (.28, v+1.9, z-1.18), .026, 6, 'grey') for q in (-1, 1)]


def tower_top(out): MT.tower_top(out)


def foremast(out): MF.foremast(out)


def mainmast(out): MM.mainmast(out)


def rigging(out):
    w = P('Rigging'); out.append(w); fz_ = FZ+FORE; mz0 = MZ+MA; mz = lambda v: mz0-.1-(v-DOWN-24)*.03
    def aerial(A, B, sag=.8, n=14, ins=(.04, .96)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .012, 4, 'rail')
        for t in ins:
            for d in (-.009, 0, .009): c = pt(t+d); w.lathe([(0, -.07), (.055, -.045), (.055, .045), (0, .07)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*7.3, 26.85+UP, fz_-.88), (s*3.45, 30.35+DOWN, mz(30)-.3)); aerial((s*5.2, 25.65+UP, fz_-.4), (s*2.4, 29.45+DOWN, mz(29)-.2))
        for t in (.35, .5, .65, .8, .95): p = Vector((s*(.4+7*t), 22.9+UP+4*t-.3, fz_+.7-1.6*t)); w.rod(tuple(p), (s*(3.7+1.1*t), B2+1.02, 17.0), .01, 3, 'rail')
        w.rod((s*.1, 24.6, mz(24.6)), (s*6.2, HG+.02, -38.8), .014, 4, 'rail'); w.rod((s*.1, 24.8, mz(24.8)), (s*6.2, HG+.02, -24.0), .014, 4, 'rail'); w.rod((s*.3, 25.6+UP, fz_+.6), (s*7.9, U(7.9, 8.6)+.02, 8.8), .014, 4, 'rail') if False else None
        w.rod((s*FW*.98, 15.6, 2.2), (s*3.6, FT_+.02, -4.0), .012, 4, 'rail'); w.rod((s*FW*.98, 15.8, 6.0), (s*3.6, FT_+.02, 9.2), .012, 4, 'rail')
    a, b = (0, 32.1+UP, fz_-.25), (.3, SH_(95.3)+5.6, 95.1); w.tube([(.3*t, lerp(a[1], b[1], t)-3.6*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .012, 4, 'rail'); aerial((0, 31.9+UP, fz_-.25), (0, 31.5+DOWN, mz(29)), 1.0)      # none over her quarterdeck, where her scouts go off


PARTS = [underwater, on_side, shelves, forecastle, barbettes, fore_house, bridge, bridge_wings, compass_bridge, tower_top, foremast, funnel_house, funnel, round_house, hangar, mainmast, crane, boats, waist, quarterdeck, rigging]
