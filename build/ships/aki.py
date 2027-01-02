# Aki (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The Aki, a hybrid battleship of the game's own: the hull and the machinery of a Yamato, two
triple 46 cm and a triple 15.5 cm forward of a closed tower (aki_up.py), and over her quarter, where the third turret would
have stood, a hangar under a flight deck a hundred paces long, a catapult at either side of its fore end. Six twin 10 cm in
closed houses, four open twin 12.7 cm, twenty triple and eight twin 25 mm. No such ship was ever laid down.

Her hull is read out of musashi42.py; what stands on it between her turrets is aki_up.py, traced off the owner's two pictures of her (1 Jan 2027); how her hangar, its
galleries, her flight deck, its lift and its rails are put together is the Hyuga's (hyuga.py), stood on this hull. Metres:
x to port, z ahead of her middle, y over her waterline."""
import os, types, inspect
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'musashi42.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r("TT = [(53.2, 8.0), (30.5, 11.95), (-63.5, 9.4)]", "TT = [(53.2, 8.0), (30.5, 11.95)]")
_r("S15 = [(0, 15.9, 14.6, 0), (0, 12.7, -47.0, pi), (12.0, 9.4, -19.5, 0), (-12.0, 9.4, -19.5, 0)]", "S15 = [(0, 15.4, 11.0, 0)]"); _r("HAG = [(7.4, 13.1, -8.6), (6.7, 15.95, -19.5), (7.4, 13.1, -30.4)]", "HAG = au.OPEN"); _r("('h127s', f'Flak_", "('h127t', f'Flak_")
_i, _j = _s.index("A3 = [("), _s.index("\n", _s.index("A3 = [(")); _s = _s[:_i]+"A3 = [('aa25ts', x, y, z, a) for (x, y, z), a in zip(au.P25, (1.7, 1.45, 1.1, 1.3, 1.4, 1.57, 1.7, 2.6))]+[('aa25t', x, None, z, 1.3) for x, z in au.DECK25]"+_s[_j:]; _r("(.3 if v is None else .03)", "(.16 if v is None else .03)")
_r("houses_, waist, tower_foot, tower, compass_bridge, tower_head, funnel, lamps, after_tower, mainmast, boats, aircraft_deck, fantail, rigging)", "houses, stands, au.tower, au.funnel, au.after_tower, au.mainmast, boats, quarter, fantail, rigging)")
_r("import ijn as jn", "import ijn as jn; import ijn_fine as jf; import aki_up as au; import musashi_guns as mg"); _r("KINDS = jn.KINDS", "KINDS = {**jn.KINDS, **jf.KINDS, 't155': (mg.turret155s, 3), 't46': (mg.turret46, 3), 'aa25ts': (mg.shield25, 3)}"); _r("LAMPS.clear()", "LAMPS.clear()")
_r("barbette(A, 2, FC(-63.5)); ", ''); _r("(13.4, -38.8, .4, 1.1), (12.8, -46.4, .42, 1.1), (9.0, -47.8, .36, 1.0), (13.0, -52.0, .36, 1.0), (12.4, -60.0, .4, 1.05), (11.8, -70.0, .36, 1.0), (9.2, -75.4, .42, 1.1), (4.0, -77.2, .36, 1.0)", "(13.4, -38.8, .4, 1.1), (9.0, -48.6, .36, 1.0)"); _r("cowl(A, sg*10.2, U(10, -72.6), -72.8, pi, .34, 1.8)", 'pass')
_r("(12.8, -42.6, 1.0, 1.5), (12.0, -56.0, .95, 1.4), (7.6, -76.0, .95, 1.4)", "(10.2, -42.6, 1.0, 1.5), (9.0, -52.4, .95, 1.4)"); _r("(14.8, -40.6), (13.6, -63.0)", "(15.6, -40.6)"); _r("(15.6, -44.2), (13.8, -66.8)", "(16.4, -42.4)"); _r("raft_flat(A, sg*14.0, U(14, -49.6)+.24, -56.6, 1.6, 3.0, .18)", 'pass'); _r("cowl(A, sg*11.8, U(11.8, -49), -49.2, pi, .36, 1.9)", "cowl(A, sg*8.4, U(8.4, -50), -50.4, pi, .36, 1.9)"); _r("(12.6, -29.4, .4, 1.1), ", ''); _r("(12.4, -8.4, .95, 1.4), (12.2, -36.0, .95, 1.4)", "(12.4, -4.0, .95, 1.4), (11.8, -36.0, .95, 1.4)")
_r("K_.davit_boat(A, s, fr(-55.0), True, 9.0, -.35)", "K_.davit_boat(A, s, fr(22.0), True, 9.0, -.35)")
_r("us.lattice_crane(F, 0, y(0, -126.2)-.02, -126.2, 0, 11.5, 13.0) if False else crane(F, 0, y(0, -125.8), -125.8)", 'pass'); _r("zz = -130.2; v = y(0, zz); F.tube([(0, v, zz), (0, v+7.0, zz-1.6)], .06, 8, 'grey'); F.lathe([(.1, 0), (.1, .1), (0, .14)], 0, v+7.0, zz-1.6, 'y', 10, 'grey'); [F.rod((e*.6, v, zz+.9), (0, v+2.6, zz-.6), .03, 5, 'grey') for e in (-1, 1)]", 'pass')
_M = types.ModuleType('musashi_for_aki'); _M.__file__ = _p; exec(compile(_s, _p, 'exec'), _M.__dict__)
globals().update({k: v for k, v in _M.__dict__.items() if not k.startswith('__')})
import hyuga as hy
from mutsu_bridge import S_, screen
from ise import run_, seabee
import fine as fn


import aki_up as au
au.U_[0] = U
def houses(out): au.houses(out, U)
def stands(out): au.stands(out, U); LAMPS.extend(au.LAMPS)
def boats(out): au.boats(out, U)

# ---- the Hyuga's quarter on this hull: everything of it is drawn DY lower and DZ further forward than it stands --------------------------------------
DY, DZ = 3.55, -15.7
FDK = hy.FD+DY                                                                         # her flight deck over the water
hy.MD = lambda x, z: _M.MD(x, max(z+DZ, -121.9))-DY; hy.ME = lambda z: _M.ME(max(z+DZ, -121.9))
hy.FO = [(0, -115.4), (6.0, -115.4), (7.6, -114.2), (9.6, -111.0), (12.4, -103.0), (14.8, -92.0), (16.6, -78.0), (18.0, -62.0), (18.6, -50.0), (18.6, -44.4), (14.0, -41.2), (10.5, -36.4), (8.7, -33.5), (0, -33.5)]
hy.HA0 = -97.6; hy.G4 = [(20.2, -50.4), (19.8, -60.4), (18.7, -72.2), (17.5, -82.2)]; hy.SG = []; hy.CP2 = (17.2, 13.05, -33.9)
def _fn(name, *subs):
    s = inspect.getsource(getattr(hy, name))
    for a, b in subs: assert s.count(a) == 1, (name, s.count(a), a); s = s.replace(a, b)
    exec(compile(s, 'hyuga.py', 'exec'), hy.__dict__)
_i = inspect.getsource(hy.hangar); _t0 = _i.index('    t_ = [('); _t1 = _i.index('    A.push(T(0, 0, HA0) @ RY(pi))')
_fn('hangar', (_i[_t0:_t1], ''), ("((-94.4, 4.9), (-99.2, 4.0))", "((-101.8, 5.6),)"), ("x, z = 2.2, -105.2; b = MD(x, z)", "x, z = 3.4, -105.0; b = MD(x, z)"), ("q = [(WX(-88.9)-.3, -88.9), (E(-88.9)-.5, -88.9), (E(-81.6)-.7, -81.6), (WX(-81.6)-.3, -81.6)]", "q = [(WX(-96.4)-.3, -96.4), (E(-96.4)-.5, -96.4), (E(-88.6)-.7, -88.6), (WX(-88.6)-.3, -88.6)]"), ("(-88.3, -85.4, -82.3)", "(-95.8, -92.4, -89.2)"), ("for x in (-8.0, 8.0)", "for x in (-10.6, 10.6)"), ("(-12.4, -10.2, -5.8, 5.8, 10.2, 12.4)", "(-15.0, -13.0, -8.2, -6.0, 6.0, 8.2, 13.0, 15.0)"), ("run_(-14.0, 14.0, 1.75)", "run_(-16.0, 16.0, 1.78)"))
_fn('flight_deck', ("run_(-106.5, -42.6, 2.6)", "run_(-112.6, -42.6, 2.6)"), ("if not -89.5 < z < -81]", "if not -97.0 < z < -88]"), ("(x*.55 if abs(x) > 3 else x, FD-.5, -107.0)", "(x*.8, FD-.5, -112.6)"), ("run_(-14.4, 14.4, 2.4)", "run_(-16.8, 16.8, 2.4)"), ("rail_(A, (0, -105.0), (0, -50.6))", "rail_(A, (0, -111.0), (0, -50.6))"), ("(s*13.2, -41.5)", "(s*13.9, -41.5)"), ("(s*10.8, -60.0)", "(s*12.4, -60.0)"),
    ("run_(-102.0, -45.0, 3.8)", "run_(-110.0, -45.0, 3.8)"), ("if z > -103] ; r = [(E(-101.2)-.12, -101.2)]+[p for p in r if p[1] > -101]", "if z > -103.5]; r = [(E(-104.0)-.12, -104.0)]+r"), ("[(3.05, -109.5), (3.75, -107.4), (6.3, -104.6)]", "[(5.8, -115.2), (7.4, -114.1), (9.4, -111.0), (11.9, -104.2)]"), ("(13.6, -44.2, 1.5), (12.6, -61.6, 1.5), (10.4, -83.6, 1.5), (6.3, -98.0, 1.5)", "(16.6, -46.2, 1.5), (16.2, -66.0, 1.5), (14.0, -86.0, 1.5), (10.4, -104.0, 1.5)"), ("(-53.0, -66.6, -76.0, -87.0)", "(-55.4, -66.6, -77.0, -92.0)"),
    ("A.lathe([(1.1, 0), (1.1, .05), (1.0, .06), (0, .06)], s*4.2, FD-.02, -104.3, 'y', 32, 'grey'); [A.box(.8, .62, .45, s*5.7, FD+.31, z, .04, 'grey', RY(pi/2)) for z in (-103.4, -102.3)]", 'pass'), ("(s*11.6, -41.35), (s*14.8, -41.35), (s*14.4, -39.4), (s*12.0, -39.4)", "(s*12.3, -41.35), (s*15.5, -41.35), (s*15.1, -39.4), (s*12.7, -39.4)"), ("for x in (12.2, 14.2)", "for x in (12.9, 14.9)"), ("Vector((8.6, FD+.55, -91.0)), Vector((12.6, FD+.55, -66.4))", "Vector((11.6, FD+.55, -95.0)), Vector((15.4, FD+.55, -70.4))"), ("RY(pi/2)) for z in", "RY(pi/2)) for z in") if False else ("FO[1:-1]; f = mirror(FO)", "FO[1:-1]; f = mirror(FO)") if False else ("o = whole(FO[1:-1]); ", ''))
_fn('galleries', ("((-81.0, -47.0),)", "((-85.0, -47.0),)"), ("for z in (-62.8, -67.4):", "for z in (-55.4, -66.3, -77.2):"), ("GY-min(3.6, (x-x0)*1.15)", "GY-min(3.2, (x-x0)*1.05)"))

for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, y, z) in enumerate(au.T100): SEATS.append(('t100', f'Ten_{s}{i+1}', sg*x, y, z, sg*1.57))
    for i, (x, z) in enumerate(hy.G4): SEATS.append(('aa25d', f'Gallery25_{s}{i+1}', sg*x, hy.GY+DY+.04, z+DZ, sg*1.57))
SHEET = {'main': ['t46'], 'sec': ['t155'], 'aa': [
    ('h127t', '12.7 cm Type 89 twin', 127, 4.0, 6200, 'ha', (-.14, 1.57), ['Four 12.7 cm/40 Type 89 twins in open shields, two a side abreast her funnel behind rolled mats.'], 'dp'),
    ('t100', '10 cm/65 Type 98 twin', 100, 3.0, 7000, 'ha100', (-.17, 1.57), ['Her six twin 10 cm Type 98 in closed gunhouses, three a side on the deck outside them.'], 'dp'),
    ('aa25ts', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Sixteen triple 25 mm Type 96 in round shields: six hung out from her tower, eight along her sides', 'and two over the fore end of her flight deck.']),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa25', (-.175, 1.396), ['Four open triples on her deck before her tower, behind low screens.']),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['And eight twins, four a side on the galleries of her hangar.'])]}
FIT = dict(seed=71, dense=1.25, bridges=('Tower', 'Compass_Bridge', 'Fighting_Bridge', 'Upper_Bridge', 'Tower_Top', 'After_Tower'))
VIEWS.update({'deck': ((52, 56, -156), (0, 13, -96), 44), 'gallery': ((56, 9, -112), (14, 12, -84), 46), 'cat': ((46, 30, -22), (8, 13, -54), 48), 'decktop': ((0, 116, -90), (0, 12, -89.9), 48), 'hside': ((104, 14, -88), (0, 10, -88), 42), 'sternup': ((34, 8, -164), (0, 9, -118), 40), 'mid': ((58, 26, 22), (0, 14, -12), 50)})


def quarter(out):
    B = []; hy.hangar(B); hy.flight_deck(B); hy.galleries(B); hy.catapults(B)
    def back(q):
        if isinstance(q, (tuple, list)): return (q[0], q[1]+DY, q[2]+DZ) if len(q) == 3 and all(isinstance(v, (int, float)) for v in q) else type(q)(back(v) for v in q)
        return q
    for p in B: p.V = [(x, y+DY, z+DZ) for x, y, z in p.V]; p.rec = [(r[0], *map(back, r[1:])) for r in p.rec]
    out += B
    # the deck's end over her fantail stands on two more pairs of posts, braced
    A = P('Deck_Posts'); A.crease = 34; out.append(A); y = lambda x, z: L.deck(x, z, True)
    for s in (1, -1):
        for x, z in ((5.0, -124.6), (4.2, -128.6)): b = y(x, z); hy._m.lattice(A, s*x-.42, s*x+.42, z-.42, z+.42, b, FDK-.75, r=.055, n=6); A.box(1.2, .1, 1.2, s*x, b+.05, z, .02, 'grey')
        A.rod((s*5.0, y(5, -124.6)+.4, -124.6), (s*4.4, FDK-1.0, -128.4), .06, 7, 'grey'); A.rod((s*5.0, FDK-1.0, -124.8), (s*4.4, y(4.2, -128.6)+.4, -128.4), .06, 7, 'grey')
    for z in (-124.6, -128.6): A.rod((-4.6, y(4, z)+.5, z), (4.6, FDK-1.0, z), .05, 7, 'grey'); A.rod((4.6, y(4, z)+.5, z), (-4.6, FDK-1.0, z), .05, 7, 'grey')
    z = -130.8; A.tube([(0, FDK, z), (0, FDK+6.0, z-1.9)], .055, 8, 'grey'); A.lathe([(.1, 0), (.1, .09), (0, .13)], 0, FDK+6.0, z-1.9, 'y', 10, 'grey'); [A.rod((q*.7, FDK, z+.9), (0, FDK+2.4, z-.75), .028, 5, 'grey') for q in (-1, 1)]


def rigging(out):
    """Her aerials, line for line off the pictures: thin, dark, hung slack."""
    w = P('Rigging'); out.append(w); (r0, r1) = au.YT; dy, dz = au.DF; G, T_ = au.mu.MAST['leg'], au.mu.MAST['tip']; leg, tip = (G[0], G[1]+dy, G[2]+dz), (0, T_[1]+dy, T_[2]+dz)
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .014, 4, 'dark')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        return pt
    line = lambda a, b, r=.011: w.tube([tuple(Vector(a).lerp(Vector(b), k/4)) for k in range(5)], r, 4, 'dark')
    for s in (1, -1):
        L_ = (s*leg[0], leg[1]-.1, leg[2]); Y = (s*r1[0], r1[1], r1[2]); a = aerial(Y, L_, .9, 16); b = aerial((s*4.1, 37.75, -9.8), (s*.3, tip[1]-3.0, tip[2]+.7), 1.1, 18); c = aerial((s*3.7, 36.0, -10.6), (s*.3, tip[1]-7.2, tip[2]+1.7), .9, 18); [line(b(t), (s*(2.4+.5*t), au.D2+.02, -22-12*t), .009) for t in (.35, .5, .65)]; [line(a(t), (s*4.6, au.D2+.02, -20.5-16*t), .009) for t in (.2, .45)]
        for k in range(8): t = .22+.1*k; p = Vector(r0).lerp(Vector(r1), t); line((s*p.x, p.y-.3*(1-t)-.05, p.z), (s*(3.4+.42*k), 19.55, -11.4-.75*k), .009)                     # halyards: a fan from her yard to the flag lockers on the block abaft her tower
        line((s*leg[0]*.97, leg[1]-.4, leg[2]+.2), (s*7.6, FDK+.02, -58.5)); line((s*leg[0]*.7, leg[1]-3.6, leg[2]+2.0), (s*6.9, FDK+.02, -55.6)); line((s*.2, tip[1]-2, tip[2]+.4), (s*3.6, au.D2+.02, -35.0))
        f = aerial((s*2.1, 37.7, -2.0), (s*.5, U(0, 124)+1.4, 124), 3.0, 22); g = aerial((s*3.2, 34.6, -4.3), (s*.5, U(0, 122)+1.2, 120), 2.4, 22); [w.tube([f(t), g(t)], .009, 3, 'dark') for t in (.14, .3)]
        aerial(L_, (s*3.4, FDK+.06, -100.0), 2.0, 16)


for k in ('houses', 'stands', 'boats', 'quarter', 'rigging'): _M.__dict__[k] = globals()[k]
_st = _M.stand
_M.stand = lambda out, S, K, crease_by=None: _st(out, S, K, crease_by={**(crease_by or {}), 't100': 34, 'aa25d': 34})
build = _M.build
