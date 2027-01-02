# Owari (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The Owari, a battleship of the game's own: a ship on the Ise's lines, heavier and faster, with
twelve 41 cm in six twins, sixteen 14 cm in casemates, eight twin 12.7 cm, twenty-four triple and six twin 25 mm; the
Yumihari's tall funnel on a plain railed house. No such ship was ever laid down.

What she shares with the Ise is read out of ise.py; her pagoda, her after control and her mainmast are the Ise's own, taken whole
out of the Ise's finished model (BORROW), which is newer than ise_bridge.py; her funnel
(yumihari_funnel.py), her light guns' stands and where her turrets stand are her own. Metres: x to port, z ahead of her middle, y over
her waterline."""
import os, types
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ise.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r("TT = [(60.6, 8.05), (47.8, 11.1), (-10.2, 9.1), (-22.7, 6.05), (-53.4, 8.85), (-65.9, 6.05)]", "TT = [(61.8, 8.05), (48.4, 11.3), (-8.9, 9.3), (-21.4, 6.05), (-55.6, 9.3), (-68.6, 6.05)]"); _r("\"('t36'\")", "\"('t41r'\")"); _r("('(z, y1), r = TT[i], 4.62' if False else", '') if False else None; _r('"(z, y1), r = TT[i], 4.7"', '"(z, y1), r = TT[i], 5.05"')
_r('MD(0, -65.9)', 'MD(0, -68.6)'); _r('barbette(F, 0, FC(60.6)); barbette(F, 1, FC(47.8))', 'barbette(F, 0, FC(61.8)); barbette(F, 1, FC(48.4))'); _r('barbette(A, 2, L.main_y(-10)); barbette(A, 3, MD(0, -22.7))', 'barbette(A, 2, L.main_y(-10)); barbette(A, 3, MD(0, -21.4)); barbette(A, 4, MD(0, -55.6))'); _r('barbette(A, 4, MD(0, -53.4)); f = mirror(B0)', 'f = mirror(B0)')
_r('HAG = [(5.0, 12.95, 31.2), (10.95, 7.95, 22.7)]', 'HAG = [(5.1, 11.85, 31.5), (10.95, 8.34, 22.7), (9.3, 7.85, .2), (10.6, 5.65, -43.4)]'); _r("way((-106.5, -107.9), (-100, -101.6), (-55, -55.4))", "way((-106.5, -107.9), (-100, -101.6), (-71, -76.4), (-55, -57.4))")
i = _s.index('A2 = [(kb.G1[0]'); j = _s.index('FIT = dict('); _s = _s[:i]+_s[j:]
_r('sponsons, funnel, after_house, after_control, mainmast, boats, catapult', 'sponsons, gun_floors, funnel, after_part, mainmast, crane, catapult'); _r("{'t36': 32,", "{'t41r': 32,"); _r('MZ = -42.7', 'MZ = -44.9')
_r("raft_flat(A, s*10.6, U(10.6, 45)+.24, 45.0, 1.4, 2.6, .18); us.paravane(A, s*7.6, U(7.6, 41)+.5, 41.8, pi)", 'us.paravane(A, s*7.4, U(7.4, 41)+.5, 40.4, pi)'); _r('(10.8, 6.6, .36, 1.0), (9.6, .4, .4, 1.1), ', ''); _r('(13.0, -38.6, .36, .95), (8.6, -40.8, .4, 1.1), (10.6, -48.8, .36, 1.0), (7.4, -51.6, .36, .95)', '(12.6, -37.6, .36, .95), (8.0, -38.4, .4, 1.1), (7.4, -47.4, .36, 1.0), (7.4, -60.6, .36, .95)'); _r('(11.8, -43.6)):', '(8.6, -61.8)):'); _r('(12.2, -46.6)):', '(9.0, -36.4)):'); _r("cowl(A, s*8.8, U(8.8, -46), -46.4, pi, .34, 1.8); ", ''); _r('(9.4, 36.6, .36, 1.0), (8.0, 21.6, .4, 1.1), (11.6, 15.0, .34, .95), ', '(10.0, 38.0, .36, 1.0), '); _r("cowl(A, s*8.8, U(8.8, 18), 18.0, 0, .36, 2.0); ", ''); _r('for z0 in (-29.0, -46.6):', 'for z0 in (-31.0,):')
_r("fn.open_boat(A, s*x, MD(x, z)+.5, z, 9.0, 2.35, .95, s*.06, power=s > 0)", "(fn.motor_boat(A, s*x, MD(x, z)+.5, z, 0, 10.6, 2.6, 1.4) if s > 0 else seabee(A, s*x, MD(x, z)+.5, z, 10.6, 2.6, 1.4))"); _r("x = 10.4; z = -24.4; fn.chocks(A, s*x, MD(x, z), z, 9.0, 2.35, .95, s*.06, .5)", "x = 9.6; z = -23.4; fn.chocks(A, s*x, MD(x, z), z, 10.6, 2.6, 1.4, 0, .5)")
_M = types.ModuleType('ise_for_owari'); _M.__file__ = _p; exec(compile(_s, _p, 'exec'), _M.__dict__)
globals().update({k: v for k, v in _M.__dict__.items() if not k.startswith('__')})
from ijn import radar21, horn22
import yumihari as yu
plinth = yu.plinth

DZA = -2.2                                                                             # how far abaft the Ise's her after control stands
FZ, FTP = 10.85, 23.76; GL = 16.2                                                              # her stack's middle, its lip
T3 = [(11.5, None, 5.6), (11.6, None, 10.2), (11.3, None, 15.0), (4.9, None, 80.4), (8.5, None, 5.0), (8.0, None, 14.0), (8.0, None, 18.2), (8.9, None, 32.6), (9.3, None, 43.8), (11.2, None, -49.0), (10.9, None, -53.4), (10.5, None, -57.8)]
A2 = [(3.35, 20.05, 32.95, .9), (3.75, 25.8, 24.95, 2.2), (3.75, 16.9, -38.9+DZA, 1.2)]                # in the Ise's pagoda, on her after control
BORROW = ('IJN-Ise-blender.glb', {**dict.fromkeys(('Bridge_House', 'Bridge_Wings', 'Compass_Bridge', 'Fore_Tower', 'Gun_Platform', 'Lamp_Deck', 'Lookout_Deck', 'Fighting_Bridge', 'Yard_Deck', 'Foretop', 'Gun_Platforms'), 0.0), 'After_Control': DZA, 'Mainmast': DZA})
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A2): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.04, z, sg*a))
    for i, (x, v, z) in enumerate(T3): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.04, z, sg*(.6 if z > 40 else 2.0 if z < -40 else 1.57)))
SHEET = {'main': ['t41r'], 'sec': ['c14'], 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6200, 'ha', (-.14, 1.57), ['Her eight twin 12.7 cm Type 89, four a side: on the house at the foot of her pagoda, on sponsons', 'abaft it, abreast her funnel and abreast her after control.'], 'dp'),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her twenty-four triple 25 mm Type 96, twelve a side: six abreast her funnel in two rows,', 'two forward of them and one on her forecastle, and three abreast No.5.']),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['And six twins: two pairs in her pagoda and a pair on her after control.'])]}
FIT = dict(FIT, seed=29, dense=.75)
VIEWS = {**VIEWS, 'house': ((30, 26, 34), (0, 11, 12), 48), 'fcslg': ((20, 18, 104), (3, 7, 76), 44)}


def rail3(A, x, z, s, a0=-.6, a1=pi+.6, r=2.0): v = U(x, z); A.lathe([(1.1, 0), (1.1, .06), (1.0, .07), (0, .07)], s*x, v-.03, z, 'y', 34, 'grey'); shield(A, ring_of(s*x, z, r, *((a0, a1) if s > 0 else (pi-a1, pi-a0)), 22), v-.05, v+1.0, every=.9)


def gun_floors(out):
    """The stands of the guns the Ise had not: low drums for two more pairs of 12.7 cm a side, floors and screens for the triples on her decks."""
    A = P('Gun_Floors'); A.crease = 34; out.append(A)
    for s in (1, -1):
        for x, v, z in HAG[2:]: b = U(x, z)-.1; A.lathe([(2.15, b), (2.15, v-.12), (2.25, v-.06), (2.25, v), (0, v)], s*x, 0, z, 'y', 48, 'grey'); A.lathe([(1.75, 0), (1.75, .04), (1.6, .05)], s*x, v, z, 'y', 44, 'grey'); screen(A, ring_of(s*x, z, 2.7, *((-.2, pi-.2) if s > 0 else (pi+.2, 2*pi+.2)), 22), b, b+1.25, .85, plates=True); [A.locker(s*(x-2.8), b+.1, z+e, 1.1, .85, .5, s*pi/2, 'grey') for e in (-1.4, 1.4)]
        for i in (0, 1, 2): x, _, z = T3[i]; v = U(x, z); A.lathe([(1.1, 0), (1.1, .06), (1.0, .07), (0, .07)], s*x, v-.03, z, 'y', 34, 'grey'); [A.locker(s*(x-1.75), v, z+e, .85, .75, .45, s*pi/2, 'grey') for e in (-.7, .7)]
        for i, a in ((3, (-1.2, 2.6)), (4, (.2, pi+.2)), (5, (-.2, pi-.2)), (6, (-.2, pi-.2)), (7, (-.6, pi+.6)), (8, (-.7, 2.9)), (9, (.2, pi+.7)), (10, (.2, pi+.8)), (11, (.2, pi+.9))): x, _, z = T3[i]; rail3(A, x, z, s, *a); A.locker(s*(x-1.6), U(x, z), z-1.3, .85, .75, .45, s*pi/2, 'grey') if x > 6 else None


FORE = 14.6                                                                            # where her fore slope meets the roof, short of the pagoda's after house
AT = 4.2                                                                               # how far ahead of the Yumihari's her funnel stands
def funnel(out):
    """The Yumihari's funnel, its fore slope a little shorter to stand clear of her pagoda, on a plain railed house; the open frames of her great searchlights either side."""
    import yumihari_funnel as yf
    A = P('Funnel'); A.crease = 32; out.append(A); yf.stack(A, AT, fore=FORE); H_ = P('Uptake_House'); H_.crease = 32; out.append(H_); y0 = FC(10); yf.house(H_, AT, y0, z0=-4.75, z1=FORE-.1)
    for s in (1, -1):
        lines_on(H_, S_([(4.6, -4.3+AT), (5.05, 8+AT), (5.35, FORE-.4+AT)], s), 9.8, every=1.1); [H_.door(s*x, y0+.1, z+AT, 'x+' if s > 0 else 'x-', .72, 1.65) for x, z in ((5.34, 12.9), (4.84, .9))]; [H_.port(s*(4.72+.045*(z+7)), 8.9, z+AT, 'x+' if s > 0 else 'x-', .17) for z in (11.6, 7.9, 4.4, -2.0)]
    lines_on(H_, [(4.5, -4.68+AT), (-4.5, -4.68+AT)], 9.8, every=1.1)
    A = P('Lamp_Towers'); A.crease = 34; out.append(A); [yf.lamp_tower(A, s, AT, y0, lamps=LAMPS) for s in (1, -1)]


def after_part(out):
    B = []; _M.after_house(B)
    def back(q):
        if isinstance(q, (tuple, list)): return (q[0], q[1], q[2]+DZA) if len(q) == 3 and all(isinstance(v, (int, float)) for v in q) else type(q)(back(v) for v in q)
        return q
    for p in B: p.V = [(x, y, z+DZA) for x, y, z in p.V]; p.rec = [(r[0], *map(back, r[1:])) for r in p.rec]
    out += B


def crane(out):
    """Her boats' crane at the deck's edge to starboard."""
    A = P('Boat_Crane'); A.crease = 34; out.append(A); x = 12.6; ijn_crane(A, -x, U(x, -15.6)-.02, -15.6, -.02, 8.6, 11.8, .3)


for k in ('gun_floors', 'funnel', 'after_part', 'crane', 'FZ', 'FTP'): _M.__dict__[k] = globals()[k]
_M.P2 = GL
build = _M.build


def rigging(out):
    """Her aerials and stays, from the Ise's yard and mast heads to her own funnel and decks."""
    w = P('Rigging'); out.append(w); d = DZA
    def aerial(A, B, sag=1.0, n=14):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in (.05, .95): c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    for s in (1, -1):
        aerial((s*9.6, 32.3, 20.7), (s*5.6, 33.0, -39.8+d), .8); aerial((s*7.7, 32.3, 22.7), (s*2.3, 32.2, -36.5+d), .8); aerial((s*2.3, 33.0, -47.7+d), (0, 12.1, -107.7), 1.2)
        for a, b, e, z in ((6.6, 5.4, 31.2, 25.1), (6.9, 6.4, 31.2, 24.1), (7.3, 7.3, 31.2, 23.1), (7.6, 8.2, 31.2, 22.1), (8.0, 9.2, 31.2, 21.2)): w.rod((s*a, 15.7, 21.0), (s*b, e, z), .009, 3, 'rail')
        for a, b, rr in (((.3, 30.6, -42.1), (4.5, 17.9, -39.6), .016), ((9.4, 5.2, -48.0), (.3, 30.6, -42.1), .016), ((.1, 43.4, -42.3), (5.6, 33.0, -39.8), .012), ((.8, 17.9, -37.7), (2.3, 32.2, -36.5), .01), ((5.6, 33.0, -39.8), (1.5, 17.9, -37.7), .01), ((5.6, 32.2, -44.4), (4.4, 17.9, -42.0), .01), ((2.3, 33.0, -47.7), (1.9, 17.9, -47.0), .01)): w.rod((s*a[0], a[1], a[2]+d), (s*b[0], b[1], b[2]+d), rr, 4, 'rail')
    aerial((0, 43.6, -42.3+d), (0, 12.2, -107.7), 1.1); aerial((0, 42.5, 26.9), (0, 15.2, 106.4), 1.0)


_M.rigging = rigging; _M.mainmast = lambda out: None; _M.kb = types.SimpleNamespace(**{**kb.__dict__, 'tower': lambda out: None}); _sp = _M.sponsons
def _sponsons(out): n = len(out); _sp(out); out[n:] = [p for p in out[n:] if p.name != 'Gun_Platforms']
_M.sponsons = _sponsons
