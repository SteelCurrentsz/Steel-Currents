"""Steel Currents: Naval Battles. The cruiser Aoba as she came back to sea in 1944: six 20.3 cm in three
twins, four 12 cm high-angle singles, two quadruple banks of 61 cm tubes under her aircraft deck,
ten twin and fifteen single 25 mm, her Type 21 and Type 22 sets on a foremast of three legs.

Laid down as the Furutaka's sister, she shares her hull, her guns, her fore funnel and the head of her
bridge (furutaka.py, read here with her own numbers put in). What is hers alone is off the US Navy's
photographs of her lying at Kure in October 1945 -- her bridge from her side and from below, her after
part seen from her own foremast, square off her side from the harbour -- with a wartime picture of
her under way for how far apart her masts and funnels stand, and the US Navy's plate of her of
December 1942 for her guns' places. Metres: x to port, z ahead of her middle, y over her waterline.
Her catapult's girder and her searchlights are the game's own."""
import os, types

import furutaka_lines, aoba_lines

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'furutaka.py'); _s = open(_p).read()
def _r(a, b):
    global _s; assert _s.count(a) == 1, (_s.count(a), a); _s = _s.replace(a, b)
_r('from furutaka_lines import L, STATIONS, STERN, F0, T0', 'from aoba_lines import L, STATIONS, STERN, F0, T0')
_r("TT = [(57.0, 0), (48.4, 10.35), (-54.7, 5.5)]; TT[0] = (57.0, U(0, 57.0)+.95)", "TT = [(56.7, 0), (48.3, 10.35), (-54.2, 5.5)]; TT[0] = (56.7, U(0, 56.7)+.95)")
_r("SX, SZ = 6.35, (15.2, -5.0); TX, TZ = 6.35, -23.2; SY = 5.5", "SX, SZ = 6.6, (6.7, -7.3); TX, TZ = 6.35, -24.7; SY = 5.55")
_r("z0, z1 = -6.35, -7.4; yt = 16.35; sl = .75; bl = 1.75; W, Lh = 1.36, 1.72", "z0, z1 = -5.6, -7.0; yt = 16.4; sl = 1.15; bl = 1.8; W, Lh = 1.62, 2.55")
_r("base = oval(1, 1, N, .06); z0", "base = oval(1, 1, N, .2); z0"); _r("((5.3, 9.0, 0), (25.4, 8.4, 1))", "((15.4, 8.4, 0), (25.4, 8.4, 1), (-.3, 6.0, 0))")
_r("A.whaleboat(-3.6, HB_+.55, -40.2, L=6.6, B=1.7, H=.95, yaw=0, cover=True); [A.beam((-4.3, HB_+.2, z), (-2.9, HB_+.2, z), .14, .4, 'wood') for z in (-42.0, -38.4)]", "None")
_r("reload_locker(A, s*5.7, U(5.7, -12.4)-.02, -12.4, 8.9, s)", "reload_locker(A, s*6.0, U(6.0, -14.9)-.02, -14.9, 8.7, s)"); _r("U(6, -18.9)-.02, 7.6, -18.0, 8.8)", "U(6, -19.9)-.02, 7.6, -19.75, 8.45)")
_r("    big_cowl(A, 0, U(0, -19.4), -18.6, .8)\n", ""); _r("        A.beam((s*.62, U(.6, -34)+.05, -34.0), (s*.62, U(.6, -18)+.05, -17.4), .1, .1, 'dark')\n", ""); _r("CP = (0, 7.9, -27.5)", "CP = (0, 8.5, -39.0)")
_r("((11.8, -1.8), (-8.2, -18.6), (-28.4, -47.2))" if False else "((28.0, 18.4), (11.8, -1.8), (-8.2, -18.6), (-28.4, -47.2))", "((28.0, 9.9), (3.5, -4.2), (-10.5, -20.0), (-29.6, -47.2))")
F_ = types.ModuleType('furutaka_for_aoba'); F_.__file__ = _p; exec(compile(_s, _p, 'exec'), F_.__dict__)
globals().update({k: v for k, v in F_.__dict__.items() if not k.startswith('__')})

D1, D2 = 8.6, 13.1; PA, LP, AC, MZ = 9.3, 10.3, 8.9, -19.6
F_.D2 = D2; F_.D1 = D1; F_.PA = PA
KINDS = jn.KINDS
SEATS = [('t203er' if i == 1 else 't203e', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
A25 = [(2.35, D2, 34.6, .3), (3.85, PA, 2.6, 1.5), (3.85, PA, -8.4, 1.7), (3.95, PA, -13.2, 1.9), (7.85, AC, -21.3, 1.7)]
A1 = [(7.1, 38.7, 1.0), (6.95, 33.6, 1.4), (4.95, 71.5, .7), (7.4, -35.4, 1.7), (7.35, -40.8, 1.7), (4.35, -72.3, 2.3), (3.1, -80.9, 2.6)]
SEATS.append(('aa25s', 'Single25_0', 0, U(0, -73.3)+.02, -73.3, pi))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(SZ): SEATS.append(('s120', f'Twelve_{s}{i+1}', sg*SX, SY+.02, z, sg*pi/2))
    SEATS.append(('tt4j', f'Tubes_{s}', sg*TX, U(TX, TZ)+.1, TZ, pi))
    for i, (x, v, z, a) in enumerate(A25): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, (x, z, a) in enumerate(A1): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, U(x, z)+.02, z, sg*a))
SHEET = {'main': ['t203e', 't203er'], 'sec': ['s120'], 'aa': [
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.17, 1.4), ['Her ten twin 25 mm: two before her bridge, six on the platforms abreast her funnels, two', 'at the corners of her aircraft deck.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 2500, 'aa25s', (-.175, 1.396), ['And her fifteen singles along her weather decks.'])]}
FIT = dict(seed=81, dense=1.3, bridges=('Bridge', 'Compass_Bridge', 'Upper_Bridge', 'Tower_Top', 'After_Director'))
VIEWS = {**F_.VIEWS, 'kure': ((-105, 16, 66), (0, 12, 14), 31), 'below': ((26, 6, 3), (0, 17, 20), 60), 'fromtop': ((.8, 31, 19), (1.5, 0, -24), 62), 'acdeck': ((26, 19, -44), (0, 8, -26), 48), 'mastb': ((-24, 24, 4), (0, 18, 19), 46), 'front': ((-20, 14, 62), (0, 11, 30), 40)}
LAMPS = []; F_.LAMPS = LAMPS


def shifted(fn, dz):
    """A piece of her sister's, stood dz further along her."""
    def f(out):
        o = []; fn(o)
        for p in o: p.V = [(x, y, z+dz) for x, y, z in p.V]
        out += o
    return f


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'lino' if -60.5 < z < 64.4 else 'grey'); H.crease = 40; out.append(H); LAMPS.clear()
    for f in (F_.underwater, F_.on_side, F_.forecastle, F_.barbettes, bridge, bridge_wings, F_.compass_bridge, F_.upper_bridge, F_.tower_top, foremast, F_.funnel_house, F_.fore_funnel, F_.after_funnel, lamps, gun_platforms, shifted(F_.after_director, -1.75), F_.waist, F_.boats, aircraft_deck, mainmast, F_.quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203e': 34, 't203er': 34, 's120': 34, 'tt4j': 34})


# ---- her bridge ------------------------------------------------------------------------------------------------------------------------------
OA = [(3.3, 18.6), (3.6, 19.0), (3.6, 32.4), (3.1, 34.2), (1.6, 35.4)]                       # the narrow house at its foot
OB = [(4.45, 18.8), (4.75, 19.2), (4.75, 33.6), (4.35, 35.9), (3.2, 37.8), (1.6, 38.9)]     # the great round-fronted block that hangs out over it
OW = [(4.9, 29.6), (5.35, 30.1), (5.35, 33.9), (4.9, 36.4), (3.6, 38.6), (1.8, 39.7)]       # the walk round its foot
OC = [(3.1, 19.4), (3.4, 19.8), (3.4, 28.8), (2.9, 31.0), (1.5, 32.3)]


def bridge(out):
    B = P('Bridge'); out.append(B); rng = random.Random(7); y0 = U(3.6, 24)
    F_.tier(B, OA, lambda a, b: U(a, b)-.05, D1-.05, rng, sc=((7.5, 1.75),), busy={(1, 7.5): (0, 4, 8)}, dr={1: (.04, .5, .93)})
    F_.tier(B, OB, D1+.02, D2-.05, rng, sc=((11.55, 1.7),), busy={(1, 11.55): (0, 7)}, dr={1: (.06, .5)}, bands=(.22, .62)); B.prism(mirror(OB), D1-.06, D1+.03, 'grey', top=False)
    f = whole(OW); deck_plate(B, mirror(OW), D1-.02, .09, 'grey'); lines_on(B, f, D1-.02, h=.95, every=1.2); [bracket(B, (s*3.55, z), (s*5.3, z), D1-.1, 1.3, .06) for s in (1, -1) for z in (30.4, 32.0)]; scoop(B, OW[2:], D1-.1, 1.25, 1.6, lambda x, z: (x*.68, 30+(z-30)*.72))
    B.lathe([(1.5, U(0, 36.6)-.05), (1.5, U(0, 36.6)+.06), (1.28, U(0, 36.6)+.16), (1.28, D1-.4), (1.7, D1-.08)], 0, 0, 36.6, 'y', 40, 'grey'); [B.ring(1.29, .025, 0, v, 36.6, 'y', 40, 5, 'grey') for v in (7.0, 7.9)]; B.push(T(0, U(0, 37.9)+.1, 36.6)); B.door(0, 0, 1.27, 'z+', .62, 1.5); B.pop()
    for s in (1, -1):
        B.beam((s*3.3, U(3.3, 36.2), 36.4), (s*3.7, D1-.1, 37.2), .16, .16, 'grey'); B.beam((s*3.3, U(3.3, 36.2)+.2, 36.4), (s*2.0, D1-.2, 38.4), .1, .12, 'grey')
        B.push(T(s*4.76, 10.75, 31.4) @ RY(s*pi/2)); B.box(1.7, 2.9, .07, 0, 0, 0, .02, 'grey'); [B.cube(1.5, .05, .05, 0, -1.3+.2*k, .05, 'dark') for k in range(14)]; [B.cube(.05, 2.8, .07, x, 0, .05, 'grey') for x in (-.8, 0, .8)]; B.pop()               # the tall shutter in its side
        for x, z in ((4.74, 20.8), (4.74, 29.0)): B.tube([(s*(x+.05), D1+.1, z), (s*(x+.05), D2-.2, z)], .06, 7, 'grey')
        raft(B, s*3.64, y0+.35, 26.0, s*pi/2, 2.1, 1.5); hosecoil(B, s*3.63, y0+1.5, 22.0, s*pi/2)
        # up to her from her deck: a landing abaft her block, the two steep ladders
        q = side([(3.3, 17.6), (5.3, 17.6), (5.3, 20.4), (4.78, 20.9)], s); deck_plate(B, q+[(s*3.3, 20.9)], D1, .08, 'grey') if s > 0 else deck_plate(B, (q+[(s*3.3, 20.9)])[::-1], D1, .08, 'grey'); lines_on(B, side([(5.2, 18.5), (5.2, 20.4)], s), D1, h=.95, every=1.0); bracket(B, (s*3.55, 20.2), (s*5.2, 20.2), D1-.08, 1.2, .05)
        ladderway(B, s*4.75, 15.6, U(4.75, 15.6)+.02, 17.75, D1, .6); ladderway(B, s*3.8, 15.2, D1 if False else HT+.02, 18.75, D2, .55) if False else None; B.rungs(s*4.77, D1+.2, D2, 20.2, 'x+' if s > 0 else 'x-', .42, .34, .11)
    B.push(T(0, D1, 38.9)); [B.port(q*.85, 2.95, 0, 'z+', .16) for q in (-1, 0, 1)]; [B.box(.5, .5, .05, q*.85, 1.6, .02, .015, 'grey') for q in (-1, 1)]; B.pop()
    # its roof: the light twins in low tubs, the sight between them; the next storey
    deck_plate(B, lip(mirror(OB)), D2, .1, 'lino'); lines_on(B, whole([(4.72, 23.6), (4.72, 33.6), (4.32, 35.85), (3.18, 37.72), (1.6, 38.82)]), D2, h=.95, every=1.4)
    for s in (1, -1):
        x, z = A25[0][0]*s, A25[0][2]; f = ring_of(x, z, 1.5, *((-.75, pi+.45) if s > 0 else (pi-.45, 2*pi+.75)), 22); shield(B, f, D2-.02, D2+.8, every=.9); B.lathe([(.74, 0), (.74, .05), (.66, .07)], x, D2-.01, z, 'y', 28, 'grey')
        ready_box(B, s*3.6, D2, 32.6, .8, .6, .45, s*pi/2); ready_box(B, s*.8, D2, 36.9, .8, .6, .45, 0); glasses(B, s*3.9, D2, 30.4, s*1.2); glasses(B, s*3.0, D2, 37.0, s*.5); B.locker(s*4.1, D2, 28.2, 1.0, .7, .45, s*pi/2, 'grey')
        for i in range(2): z = 24.4+1.35*i; B.box(.42, 1.0, 1.25, s*3.75, D2+.55, z, .03, 'grey'); [B.cube(.02, .17, .16, s*3.97, D2+.25+.21*j, z-.45+.18*k, 'dark') for j in range(4) for k in range(6)]              # her flag lockers
        lamp60(B, s*4.1, D2, 21.0, s*1.9)
    B.lathe([(1.2, D2-.02), (1.2, D2+.9), (1.25, D2+.95), (1.25, D2+1.05), (1.16, D2+1.05), (1.16, D2+.3), (0, D2+.3)], 0, 0, 34.3, 'y', 34, 'grey'); arm_rf(B, 0, D2+1.5, 34.3, 3.0, .17); B.lathe([(.4, 0), (.4, .06), (.2, .14), (.18, 1.1), (0, 1.1)], 0, D2+.3, 34.3, 'y', 18, 'grey')
    F_.tier(B, OC, D2-.02, D4-.05, rng, sc=((15.3, 1.6),), dr={1: (.12, .8)}, bands=(.4,), gear=(1,)); deck_plate(B, lip(mirror(OC)), D4-.03, .07, 'grey'); [bracket(B, (s*3.38, z), (s*4.05, z), D4-.1, 1.0, .05) for s in (1, -1) for z in (20.6, 22.4, 24.0)]


def bridge_wings(out):
    """The tubs of her high-angle rangefinders and of the sights for her light guns, on bowls out from her block on either side."""
    B = P('Bridge_Wings'); out.append(B)
    for s in (1, -1):
        x, z, R = s*5.85, 23.0, 1.52; B.lathe([(0, 8.05), (.55, 8.1), (1.0, 8.32), (1.32, 8.68), (1.48, 9.15), (R, 9.6), (R, 13.1), (R+.06, 13.15), (R+.06, 13.28), (0, 13.28)], x, 0, z, 'y', 42, 'grey'); [B.ring(R+.015, .024, x, v, z, 'y', 42, 5, 'grey') for v in (9.65, 11.0, 12.3)]; [B.beam((x+(R+.003)*math.sin(a), 9.6, z+(R+.003)*math.cos(a)), (x+(R+.003)*math.sin(a), 13.1, z+(R+.003)*math.cos(a)), .1, .015, 'grey') for a in [2*pi*k/8 for k in range(8)]]
        f = ring_of(x, z, R, 0, 2*pi, 28)[:-1]; shield(B, f, 13.2, 14.15, closed=True, every=1.0); arm_rf(B, x, 14.55, z, 4.6, .2, s*.9); B.lathe([(.5, 0), (.5, .08), (.3, .16), (.24, .95), (0, .95)], x, 13.28, z, 'y', 20, 'grey'); [B.beam((s*4.7, 9.0, z+e), (x-s*.6, 9.3, z+e*.8), .12, .5, 'grey') for e in (-.8, .8)]; B.beam((s*4.7, 12.9, z), (x-s*1.2, 12.9, z), 1.6, .1, 'grey')
        for a in (s*.9, s*2.3): B.push(T(x, 0, z) @ RY(a)); B.port(0, 11.7, R, 'z+', .15); B.pop()
        B.push(T(x, 0, z) @ RY(-s*2.75)); B.rungs(0, D1+.4, 13.2, R, 'z+', .4, .34, .11); B.pop()
        x, z, R = s*5.75, 27.4, 1.24; B.lathe([(0, 8.6), (.5, 8.65), (.92, 8.88), (1.18, 9.3), (R, 9.7), (R, 12.0), (R+.05, 12.04), (R+.05, 12.14), (0, 12.14)], x, 0, z, 'y', 36, 'grey'); [B.ring(R+.015, .022, x, v, z, 'y', 36, 5, 'grey') for v in (9.75, 10.9)]
        f = ring_of(x, z, R-.02, 0, 2*pi, 24)[:-1]; shield(B, f, 12.08, 12.95, closed=True, every=1.0); sight95(B, x, 12.14, z, s*.9); [B.beam((s*4.7, 9.4, z+e), (x-s*.4, 9.5, z+e*.8), .1, .4, 'grey') for e in (-.6, .6)]


def foremast(out):
    """Her foremast of three legs: the pole abaft her tower and two that come down either side of the trunk to her deck, plated in between them for her wireless men, latticed over that; her air search
    aerial on the disc at its head, the two horns of her surface set on the stage under it."""
    M_ = P('Foremast'); out.append(M_); Y1 = 28.5; a0, a1 = Vector((0, D2-.05, 20.4)), Vector((0, Y1, 19.2)); fr_ = lambda v: a0+(a1-a0)*((v-a0.y)/(a1.y-a0.y)); b0 = lambda s: Vector((s*3.42, U(3.42, 14.0)-.02, 14.0)); b1 = lambda s: Vector((s*.42, Y1-.2, 17.9)); lg = lambda s, v: b0(s)+(b1(s)-b0(s))*((v-b0(s).y)/(b1(s).y-b0(s).y))
    M_.tube([a0, a1], .2, 16, 'grey'); M_.lathe([(.4, 0), (.4, .08), (.26, .2)], *a0, 'y', 18, 'grey')
    for s in (1, -1): M_.tube([b0(s), b1(s)], .2, 16, 'grey'); M_.lathe([(.42, 0), (.42, .08), (.28, .24)], *b0(s), 'y', 20, 'grey'); [M_.lathe([(.23, -.1), (.25, -.08), (.25, .08), (.23, .1)], *lg(s, v), 'y', 16, 'grey') for v in (9.0, 12.6)]
    o = lambda v, k=1.0: [(q.x*k, v, q.z) for q in [lg(1, v)+Vector((-.05, 0, -.12)), fr_(v)+Vector((.34, 0, .22)), fr_(v)+Vector((-.34, 0, .22)), lg(-1, v)+Vector((.05, 0, -.12))]]
    y0, y1 = 13.6, 20.6; vs = [lerp(y0, y1, i/4) for i in range(5)]; rings_(M_, [o(v)[::-1] for v in vs]); M_.add(o(y0), [(0, 1, 2, 3)], 'grey'); [M_.tube(o(v, 1.012), .026, 5, 'grey', closed=True) for v in vs]
    for s in (1, -1):                                                                    # what is on its flanks: hatches, scuttles, pipes
        P0 = lambda u, v: (lg(s, v)+Vector((-s*.05, 0, -.12)))*(1-u)+(fr_(v)+Vector((s*.34, 0, .22)))*u; d = P0(1, 16)-P0(0, 16); yaw = math.atan2(d.z, -d.x) if s > 0 else math.atan2(d.z, -d.x)
        n = Vector((s*abs(d.z), 0, abs(d.x))).normalized(); ang = math.atan2(n.x, n.z)
        for u, v, w, h in ((.3, 18.4, .62, .5), (.68, 18.9, .5, .45), (.35, 16.6, .62, .5), (.72, 17.0, .55, .5)): p = P0(u, v)+n*.02; M_.push(T(*p) @ RY(ang)); M_.box(w, h, .08, 0, 0, 0, .1, 'grey'); M_.box(w*.74, h*.66, .04, 0, 0, .05, .03, 'dark'); M_.box(w*.9, .05, .12, 0, h*.55, .05, .012, 'grey'); M_.pop()
        for u, v in ((.12, 14.2), (.35, 14.3), (.6, 14.45), (.85, 14.6), (.5, 20.1)): p = P0(u, v)+n*.01; M_.push(T(*p) @ RY(ang)); M_.port(0, 0, 0, 'z+', .13); M_.pop()
        M_.tube([P0(.16, 15.0)+n*.14, P0(.16, 17.6)+n*.14, P0(.2, 18.2)+n*.14], .09, 9, 'grey'); M_.tube([P0(.9, 14.0)+n*.1, P0(.9, 20.4)+n*.1], .05, 6, 'grey')
    lv = (20.7, 22.3, 23.9, 25.4, 27.2)
    for v0, v1 in zip(lv, lv[1:]):
        A = [lambda v: lg(1, v), lambda v: lg(-1, v), fr_]
        for i, j in ((0, 1), (1, 2), (2, 0)): M_.rod(A[i](v0), A[j](v1), .04, 6, 'grey'); M_.rod(A[j](v0), A[i](v1), .04, 6, 'grey'); M_.rod(A[i](v1), A[j](v1), .055, 6, 'grey')
    # stages: the yards' at 24.4, the surface set's before it at 26, the disc at its head
    for y, q in ((24.6, [(.8, 17.2), (1.25, 17.9), (1.25, 20.0), (.8, 20.7)]), (26.4, [(.7, 18.2), (1.0, 18.9), (1.0, 21.0), (.6, 21.7)])): deck_plate(M_, mirror(q), y, .08, 'grey'); lines_on(M_, [(-q[0][0], q[0][1]), (-q[1][0], q[1][1]), (-q[2][0], q[2][1]), (-q[3][0], q[3][1])], y, h=.8, wires=2, every=.9); lines_on(M_, q, y, h=.8, wires=2, every=.9); [M_.beam((s*q[1][0]*.8, y-.06, q[2][1]), (s*.15, y-1.0, 19.5), .06, .1, 'grey') for s in (1, -1)]
    horns22(M_, 0, 26.4, 20.75); [glasses(M_, s*1.0, 24.6, 18.3, s*2.2) for s in (1, -1)]
    z = 18.75; M_.lathe([(.3, 27.7), (.42, 27.9), (1.3, 28.36), (1.42, 28.42), (1.42, 28.5), (0, 28.5)], 0, 0, z, 'y', 40, 'grey'); [M_.ring(1.43, .025, 0, v, z, 'y', 40, 5, 'grey') for v in (28.42, 28.5)]; M_.lathe([(.5, 0), (.5, .1), (.24, .2), (.2, .75), (.32, .8), (.32, .9), (0, .9)], 0, 28.5, z, 'y', 24, 'grey'); radar21(M_, 0, 29.1, z+.55, 3.3, 1.9); f = ring_of(0, z, 1.36, 1.0, 2*pi-1.0, 20); lines_on(M_, f, 28.5, h=.6, wires=1, every=1.0)
    y, z = 27.9, 18.3
    for s in (1, -1): M_.tube([(s*.4, y, z), (s*3.4, y+.15, z-.5)], .075, 8, 'grey'); M_.rod((s*.4, y-2.2, z), (s*2.6, y+.06, z-.4), .05, 7, 'grey'); [M_.lathe([(.02, 0), (.055, -.06), (.055, -.18), (0, -.23)], s*x, y+.12*(x-.4)/3, z-.5*(x-.4)/3, 'y', 8, 'dark') for x in (1.5, 2.2, 2.8, 3.3)]; M_.rod((s*3.2, y+.15, z-.47), (s*3.2, y+.8, z-.47), .025, 5, 'grey'); M_.lathe([(0, 0), (.09, .02), (.09, .08), (0, .11)], s*3.2, y+.8, z-.47, 'y', 8, 'dark')
    us.yard_on(M_, 24.5, 17.55, 5.6, .09, (.4, .65, .9)); [M_.rod((q*4.8, 24.5, 17.55), (0, 27.2, 17.9), .014, 4, 'rail') for q in (-1, 1)]; [M_.lathe([(.02, 0), (.06, -.06), (.06, -.2), (0, -.25)], q*5.6*t, 24.43, 17.55, 'y', 8, 'dark') for q in (-1, 1) for t in (.35, .5, .65, .8, .97)]
    M_.tube([(0, 28.5, 17.6), (0, 33.6, 17.2)], .06, 9, 'grey'); M_.rod((0, 31.4, 17.4), (0, 28.6, 18.0), .02, 5, 'rail'); us.yard_on(M_, 31.6, 17.28, 1.6, .035, (.5, .9)); v = D2+.6
    while v < 28: p = fr_(v); M_.tube([(-.17, v, p.z+.1), (-.17, v, p.z+.34), (.17, v, p.z+.34), (.17, v, p.z+.1)], .013, 4, 'rail'); v += .36


# ---- her waist: lamps, light guns, the aircraft deck ----------------------------------------------------------------------------------------------
LX, LZ = 4.45, -2.0


def lamps(out):
    A = P('Searchlight_Towers'); out.append(A); R = 1.42
    for s in (1, -1):
        x, z = s*LX, LZ; b = U(LX, LZ); A.lathe([(.95, b-.05), (.95, b+.05), (.78, b+.14), (.78, LP-1.0), (R-.06, LP-.16), (R, LP-.1), (R, LP), (0, LP)], x, 0, z, 'y', 42, 'grey'); [A.ring(.79, .024, x, v, z, 'y', 36, 5, 'grey') for v in (6.6, 8.0, LP-1.05)]; f = ring_of(x, z, R-.03, 0, 2*pi, 32)[:-1]; shield(A, f, LP-.05, LP+1.15, closed=True, every=1.0); A.push(T(x, b+.12, z) @ RY(s*pi/2)); A.door(0, 0, .77, 'z+', .56, 1.45); A.pop()
        A.push(T(x, 0, z) @ RY(pi)); A.rungs(0, b+.3, LP-.3, .8, 'z+', .36, .34, .1); A.pop(); A.beam((s*2.85, HT-.1, z), (x-s*.7, HT+.7, z), .1, .14, 'grey'); A.lathe([(.62, 0), (.62, .06), (.5, .1), (.42, .5), (.52, .56), (.52, .66), (0, .66)], x, LP-.01, z, 'y', 28, 'grey'); LAMPS.append(('sl_jpn110', x, LP+.66, z, s))
    # between her funnels, the control stand for her light guns; the uptakes' fans about its foot
    A.lathe([(1.05, HT-.02), (1.05, 10.3), (1.7, 10.85), (1.78, 10.9), (1.78, 11.0), (0, 11.0)], 0, 0, -1.4, 'y', 40, 'grey'); [A.ring(1.06, .024, 0, v, -1.4, 'y', 40, 5, 'grey') for v in (HT+.06, 9.6)]; f = ring_of(0, -1.4, 1.74, .35, 2*pi-.35, 32); shield(A, f, 10.95, 11.9, every=1.0); A.push(T(0, 0, -1.4) @ RY(pi)); A.rungs(0, HT+.2, 11.0, 1.1, 'z+', .38, .34, .1); A.pop(); A.push(T(0, HT+.05, -1.4) @ RY(pi/2)); A.door(0, 0, 1.03, 'z+', .56, 1.45); A.pop()
    [sight95(A, s*.85, 11.0, -1.3, s*1.2) for s in (1, -1)]; [blower(A, s*2.0, HT, .4, s*pi/2, 1.0, 1.0, 1.0) for s in (1, -1)]


KD = [(2.3, 2.55), (3.9, 2.5), (4.55, 1.9), (4.8, .9), (4.8, -.9), (4.55, -1.9), (3.9, -2.5), (2.3, -2.55)]                                                  # one of the platforms abreast her funnels, about its gun


def gun_platforms(out):
    A = P('Gun_Platforms'); out.append(A)
    for s in (1, -1):
        for zc in (A25[1][2], A25[2][2]):
            o = side([(x, zc+z) for x, z in KD], s); deck_plate(A, o, PA, .1, 'lino'); f = o[1:-1]; shield(A, f, PA-.1, PA+.95, every=1.0); plated(A, f, PA-.05, PA+.89, 1.2); A.lathe([(.74, 0), (.74, .05), (.66, .07)], s*A25[1][0], PA-.01, zc, 'y', 28, 'grey')
            for e in (-1.7, 0, 1.7): bracket(A, (s*2.95, zc+e), (s*4.6, zc+e), PA-.1, 1.15, .055); A.beam((s*2.3, PA-.18, zc+e), (s*4.6, PA-.18, zc+e), .08, .18, 'grey')
            [A.tube([(s*2.62, HT-.02, zc+e), (s*2.62, PA-.1, zc+e)], .08, 9, 'grey') for e in (-2.0, 2.0)]; [ready_box(A, s*2.75, PA, zc+e, .7, .55, .42, 0) for e in (-1.9, 1.9)]; [A.locker(s*4.25, PA, zc+e*1.75, .7, .6, .36, s*(pi/2-e*.5), 'grey') for e in (-1, 1)]; A.rungs(s*3.2, HT-.9, PA, zc+2.56, 'z+', .38, .34, .1)
        x, _, z, _ = A25[3]; x *= s; R = 1.42; b = U(3.95, z); o = [(x+R*math.sin(pi/8+k*pi/4), z+R*math.cos(pi/8+k*pi/4)) for k in range(8)]; deck_plate(A, o[::-1], PA, .1, 'lino'); shield(A, o, PA-.1, PA+.95, closed=True, every=1.1); A.lathe([(.74, 0), (.74, .05), (.66, .07)], x, PA-.01, z, 'y', 28, 'grey')
        q = [(x+e*.85, z+f_*.85) for e in (-1, 1) for f_ in (-1, 1)]; [A.beam((a, b-.02, c), (a, PA-.1, c), .12, .12, 'grey') for a, c in q]; [A.rod((q[i][0], b+.2, q[i][1]), (q[j][0], PA-.3, q[j][1]), .035, 6, 'grey') for i, j in ((0, 1), (1, 0), (2, 3), (3, 2), (0, 2), (2, 0), (1, 3), (3, 1))]; A.rungs(x, b+.3, PA, z+1.36, 'z+', .38, .34, .1)


AD_ = [(2.1, -20.3), (6.9, -20.3), (7.7, -21.0), (7.85, -21.8), (7.85, -31.0), (7.2, -32.2), (5.4, -32.6)]


def holes_(A, xs, y, z, t):
    """Lightening holes along a web of plate square across her, on both its faces."""
    for x in xs:
        for q in (0, pi):
            with A.at(T(x, y, z) @ RY(q)): A.ring(.19, .03, 0, 0, t, 'z', 18, 5, 'grey'); A.lathe([(.18, t-.002), (0, t-.002)], 0, 0, 0, 'z', 16, 'black')


def aircraft_deck(out):
    """The deck her aeroplanes stood on, carried over her tubes on frames of pierced plate: planked, its turntables and rails, a gun's tub hung out at each fore corner; the workshop under its middle."""
    A = P('Aircraft_Deck'); out.append(A); o = mirror(AD_); deck_plate(A, o, AC, .14, 'lino'); n = 9
    for x in [lerp(-6.8, 6.8, i/8) for i in range(9)]: A.tube([(x, AC+.004, -20.5 if abs(x) > 2.1 else -20.5), (x, AC+.004, -32.2 if abs(x) < 6 else -31.6)], .012, 4, 'brass')
    for z in [lerp(-21.4, -31.4, i/6) for i in range(7)]: A.tube([(-7.6, AC+.004, z), (7.6, AC+.004, z)], .012, 4, 'brass')
    H = [(1.2, -31.6), (1.45, -31.2), (1.45, -21.2), (1.2, -20.8)]; A.prism(mirror(H), lambda a, b: U(a, b)-.05, AC-.12, 'grey', top=False, bottom=False); doors(A, H[1], H[2], U(1.4, -26)+.1, (.15, .8), .66, 1.6); ports(A, H[1], H[2], 7.3, (.35, .5, .65), .15); wall_gear(A, H[1], H[2], U(1.4, -26)+.1, AC-.3, [(.15, .1), (.8, .1)], random.Random(4))
    for z in (-21.0, -23.5, -26.0, -28.5, -31.0): A.beam((-7.6, AC-.26, z), (7.6, AC-.26, z), .1, .24, 'grey')
    for x in (3.2, 5.6, 7.5): [A.beam((s*x, AC-.22, -20.5), (s*x, AC-.22, -31.6), .08, .16, 'grey') for s in (1, -1)]
    for s in (1, -1):
        for z in (-31.9,):                                                                # the frames at either end of the tubes' well: two posts and a web between them, lightened by round holes
            b = U(7, z); [A.beam((s*x, b-.02, z), (s*x, AC-.12, z), .2, .2, 'grey') for x in (2.6, 7.1)]; A.beam((s*2.6, AC-.42, z), (s*7.1, AC-.42, z), .06, .62, 'grey'); holes_(A, [s*(3.2+.75*k) for k in range(6)], AC-.42, z, .036); A.rod((s*2.6, b+.2, z), (s*7.1, AC-.8, z), .05, 6, 'grey'); A.rod((s*7.1, b+.2, z), (s*2.6, AC-.8, z), .05, 6, 'grey')
        z = -20.1; b = U(7, z)
        for x in (2.7, 7.55): A.beam((s*x, b-.02, -19.75), (s*x, AC-.1, -20.4), .18, .2, 'grey')
        A.beam((s*2.7, AC-.42, -20.36), (s*7.55, AC-.42, -20.36), .06, .6, 'grey'); holes_(A, [s*(3.3+.78*k) for k in range(6)], AC-.42, -20.36, .036)
        for x, z in ((4.3, -25.4), (5.0, -29.3)): A.lathe([(1.12, .0), (1.12, .05), (1.04, .07), (0, .07)], s*x, AC-.005, z, 'y', 40, 'grey'); A.lathe([(.98, .105), (0, .105)], s*x, AC-.005, z, 'y', 36, 'lino'); A.bolts(16, 1.0, s*x, AC+.06, z, r=.022); [A.beam((s*x+e, AC+.09, z-1.05), (s*x+e, AC+.09, z+1.05), .09, .08, 'dark') for e in (-.34, .34)]
        for e in (-.34, .34): A.beam((s*4.3+e, AC+.05, -24.3), (s*4.3+e, AC+.05, -20.6), .09, .09, 'dark'); A.beam((s*4.45+e, AC+.05, -26.5), (s*4.9+e, AC+.05, -28.2), .09, .09, 'dark'); A.beam((s*4.8+e, AC+.05, -30.4), (s*3.4+e, AC+.05, -32.3), .09, .09, 'dark')
        # the gun's tub at its corner
        x, z, R = s*A25[4][0], A25[4][2], 1.5; A.lathe([(.6, AC-1.15), (R-.08, AC-.18), (R, AC-.1), (R, AC+.02), (0, AC+.02)], x, 0, z, 'y', 42, 'grey'); A.lathe([(R-.05, .024), (0, .024)], x, AC, z, 'y', 36, 'lino'); f = ring_of(x, z, R-.02, *((-pi*.62, pi*.72) if s > 0 else (pi-pi*.72, pi+pi*.62)), 28); shield(A, f, AC-.05, AC+.95, every=1.0); A.lathe([(.74, 0), (.74, .05), (.66, .07)], x, AC+.02, z, 'y', 28, 'grey'); [A.beam((s*7.0, AC-1.5, z+e), (x+s*.3, AC-.5, z+e*1.3), .1, .14, 'grey') for e in (-.5, .5)]; ready_box(A, s*6.2, AC, -21.2, .7, .55, .42, s*pi/2)
        lines_on(A, side([(7.75, -23.1), (7.75, -30.95)], s), AC, h=.95, every=1.4); lines_on(A, side([(2.2, -20.38), (6.2, -20.38)], s), AC, h=.95, every=1.4); A.rungs(s*2.0, U(2, -20.6)+.2, AC, -20.84+.55, 'z+', .42, .34, .11)
        mushroom(A, s*2.6, AC, -27.3, .28, .8); A.locker(s*6.9, AC, -27.6, 1.3, .7, .5, s*pi/2, 'grey')


# ---- her mainmast ------------------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    """Her mainmast: a post stepped on her deck abaft her funnels, two stout legs spread before it, its stages; the topmast, the long crane that swings from its foot, stowed up and aft."""
    M_ = P('Mainmast'); out.append(M_); z = MZ; b = U(0, z); H = 23.4; J = 17.6; M_.lathe([(.66, b-.05), (.66, b+.08), (.5, b+.2), (.44, 12), (.4, J), (.36, H-.4), (.44, H-.3), (.44, H-.02), (0, H)], 0, 0, z, 'y', 30, 'grey'); [M_.ring(.47-.004*k, .03, 0, 7+2.4*k, z, 'y', 28, 5, 'grey') for k in range(7)]
    at = lambda s, v: Vector((s*lerp(2.35, .42, (v-HT)/(J-HT)), v, lerp(-15.4, MZ+.4, (v-HT)/(J-HT))))
    for s in (1, -1):
        M_.tube([at(s, HT-.02), at(s, J)], .23, 16, 'grey'); M_.lathe([(.44, 0), (.44, .08), (.28, .24)], *at(s, HT), 'y', 18, 'grey')
        for v in (11.0, 13.4, 15.6): M_.rod(at(s, v), (0, v, z+.3), .08, 8, 'grey'); M_.lathe([(.26, -.1), (.28, -.08), (.28, .08), (.26, .1)], *at(s, v), 'y', 16, 'grey')
        for v0, v1 in ((11.0, 13.4), (13.4, 15.6)): M_.rod(at(s, v0), (0, v1, z+.3), .04, 6, 'grey')
    [M_.rod(at(1, v), at(-1, v), .08, 8, 'grey') for v in (11.0, 13.4, 15.6)]
    for y, w, l0, l1, hy in ((J, 1.5, z-1.3, z+1.5, 4.6), (H, 1.0, z-1.0, z+1.0, 3.1)):     # its stages, each with a yard of plate either side of it
        o = mirror([(w*.6, l0), (w, l0+.4), (w, l1-.4), (w*.6, l1)]); deck_plate(M_, o, y, .08, 'grey'); lines_on(M_, [(w*.6, l1), (w, l1-.4), (w, l0+.4), (w*.6, l0), (-w*.6, l0), (-w, l0+.4), (-w, l1-.4), (-w*.6, l1)], y, h=.85, wires=2, every=.9)
        for s in (1, -1):
            V = [(s*.3, y-.75, z-.12), (s*hy, y-.12, z-.05), (s*hy, y+.0, z-.05), (s*.3, y-.02, z-.12), (s*.3, y-.75, z+.12), (s*hy, y-.12, z+.05), (s*hy, y+.0, z+.05), (s*.3, y-.02, z+.12)]; f = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)]; M_.add(V, f if s < 0 else [q[::-1] for q in f], 'grey'); [M_.lathe([(.02, 0), (.055, -.06), (.055, -.18), (0, -.23)], s*hy*t, y-.75+.63*(t*hy-.3)/(hy-.3)-.02, z, 'y', 8, 'dark') for t in (.45, .65, .82, .97)]
    ladder13(M_, 0, 18.4, z-.55, 3.4, .85, pi); [glasses(M_, s*1.0, J, z-.8, s*2.6) for s in (1, -1)]; lamp60(M_, 0, H, z+.2, pi)
    pz = lambda v: z-.42-(v-20)*.02; us.pole(M_, (0, 20.2, pz(20.2)), (0, 35.4, pz(35.4)), table([(20, .16), (28, .1), (35.4, .05)]), 14); [M_.beam((0, v, z), (0, v, pz(v)), .16, .26, 'grey') for v in (20.8, 23.0)]; us.yard_on(M_, 31.8, pz(31.8)-.1, 2.2, .05, (.4, .7, .95)); [M_.rod((q*2.0, 31.8, pz(31.8)-.1), (0, 33.6, pz(33.6)), .012, 4, 'rail') for q in (-1, 1)]; M_.lathe([(.06, 0), (.06, .08), (0, .14)], 0, 35.38, pz(35.4), 'y', 10, 'grey')
    v = b+.6
    while v < H-.4: M_.tube([(.2, v, z+.34), (.2, v, z+.56), (-.2, v, z+.56), (-.2, v, z+.34)], .014, 4, 'rail'); v += .35
    # the crane: its heel on a bracket abaft the post, over her aircraft deck; a lattice jib topped up to the mast's stage
    a, e = Vector((0, AC+1.5, z-.95)), Vector((0, 24.6, -30.6)); n = 15; u = (e-a).normalized(); sd = Vector((1, 0, 0)); up = u.cross(sd)*-1; w = lambda t: lerp(.16, .46, t/.4) if t < .4 else lerp(.46, .16, (t-.4)/.6); R_ = [[tuple(a+(e-a)*(i/n)+sd*(p*w(i/n))+up*(q*w(i/n))) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]
    for k in range(4): M_.tube([r[k] for r in R_], .06, 7, 'grey')
    for i in range(n):
        for k in range(4): M_.rod(R_[i][k if (i+k) % 2 else (k+1) % 4], R_[i+1][(k+1) % 4 if (i+k) % 2 else k], .028, 5, 'grey'); M_.rod(R_[i][k], R_[i][(k+1) % 4], .028, 5, 'grey')
    M_.box(.9, .7, .9, 0, AC+1.35, z-.72, .06, 'grey'); [M_.lathe([(.32, -.03), (.32, .03), (0, .03)], e.x+q*.14, e.y+.1, e.z-.1, 'x', 18, 'dark') for q in (-1, 1)]; [M_.rod((q*.25, J+.1, z-.9), tuple(e+Vector((q*.12, .2, 0))), .018, 4, 'rail') for q in (-1, 1)]; M_.rod((0, J+.1, z-.9), tuple(a+(e-a)*.55+up*.4), .016, 4, 'rail'); [M_.rod((e.x+q*.1, e.y, e.z), (e.x+q*.1, e.y-1.9, e.z), .014, 4, 'rail') for q in (-1, 1)]; M_.lathe([(0, 0), (.14, -.05), (.2, -.3), (.14, -.55), (.05, -.62), (.05, -.8), (0, -.8)], e.x, e.y-1.85, e.z, 'y', 14, 'dark')
    M_.box(1.3, .9, 1.1, 0, AC+.5, z-1.0+.0, .05, 'grey') if False else M_.box(1.2, .8, .8, 1.5, AC+.45, -21.4, .05, 'grey'); M_.cyl(.26, 1.0, 1.5, AC+.95, -21.4, 'x', 18, .02, 'dark')


def rigging(out):
    w = P('Rigging'); out.append(w); mz = lambda v: MZ-.42-(v-20)*.02
    def aerial(A, B, sag=.8, n=14, ins=(.04, .96)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .012, 4, 'rail')
        for t in ins:
            for d in (-.009, 0, .009): c = pt(t+d); w.lathe([(0, -.07), (.055, -.045), (.055, .045), (0, .07)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        for a, b in ((5.3, 2.1), (3.7, 1.4)): aerial((s*a, 24.45, 17.55), (s*b, 31.75, mz(31.8)-.1))
        for t in (.35, .5, .65, .8, .95): x = s*5.6*t; w.rod((x, 24.4, 17.55), (s*(3.4+1.2*t), D2+.03, 21.6-.3*t), .01, 3, 'rail')
        w.rod((s*.1, 27, 17.9), (s*6.7, U(6.7, 11.4)+.02, 11.2), .014, 4, 'rail'); w.rod((s*.3, H_-.2, MZ), (s*7.5, AC+.02, -29.0), .014, 4, 'rail'); w.rod((s*2.4, 15.0, 5.4), (s*6.9, U(6.9, 1.4)+.02, 3.6 if False else 1.6), .013, 4, 'rail'); w.rod((s*1.6, 14.2, -7.0), (s*4.7, PA+.95, -6.9), .012, 4, 'rail')
    a, b = (0, 33.5, 17.2), (.3, SH_(91.9)+5.6, 91.7); w.tube([(.3*t, lerp(a[1], b[1], t)-3.4*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .012, 4, 'rail'); aerial((0, 33.3, 17.2), (0, 35.3, mz(35.4)), 1.0); a, b = (0, 35.3, mz(35.4)-.02), (.28, U(0, -91.9)+5.4, -93.3); w.tube([(.28*t, lerp(a[1], b[1], t)-3.4*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .012, 4, 'rail')


H_ = 23.4
