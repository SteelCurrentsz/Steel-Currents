"""Steel Currents: Naval Battles. USS Hornet (CV-8), the last of the Yorktowns, as she sailed for Santa Cruz in October
1942: eight open 5-inch/38 at the corners of her flight deck, five quadruple 1.1-inch, thirty-two Oerlikons, the two
heavy directors she was the first carrier built with, and the big air search set out of the California over her tripod.

Her hull without a blister, her decks, her hangar and her uptakes are her class's, off the Navy's plans (see
enterprise.py, which draws them). What was hers is here: the wide square-cornered bridge she was finished with, its
pilothouse glazed right round, the open bridge over it, the shallow six-sided top on her tripod, her masts. Off
photographs of her at Norfolk, San Francisco and Pearl Harbor in 1941 and 1942. Positions as in enterprise.py."""
import importlib.util, os, sys
import hornet_lines, enterprise_lines as own_
import usn_fine as uf

sys.modules['enterprise_lines'] = hornet_lines
_s = importlib.util.spec_from_file_location('hornet_class', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'enterprise.py')); Y_ = importlib.util.module_from_spec(_s); _s.loader.exec_module(Y_); sys.modules['enterprise_lines'] = own_
globals().update({k: v for k, v in vars(Y_).items() if not k.startswith('__')})
from fine import framed, Line, knee
from usn_std import *
from usn_cv import cxam
from enterprise import side as side
P.port_seg = 12; P.door_seg = 2

KINDS = {'dp38o': (dp38, 1), 'aa11': (uf.quad11f, 4), 'oer1': (uf.oerlikonf, 1)}
ROWS = [(1, (40.6, 43.6, 46.6, 49.6), 1.1), (1, (95.2, 98.3, 101.4), 1.5), (1, (116.1, 119.2, 122.2, 125.2, 128.3), 1.6), (-1, (39.9, 42.9, 45.9, 48.8, 51.8), 1.2), (-1, (119.5, 121.7, 123.9, 126.0, 128.2), 1.6)]
QUADS = QUADS[:5]
Y_.ROWS, Y_.TWINS, Y_.STERNERS = ROWS, [], []
SEATS = []
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, a) in enumerate(FIVE): SEATS.append(('dp38o', f'Five_{s}{i+1}', sg*w*FT, G5+.02, Z(f), sg*a))
for i, (w, f, v, a, _) in enumerate(QUADS): SEATS.append(('aa11', f'Quad_{i+1}', w*FT, v+PED+.05, Z(f), a))
for j, (sg, fs, a) in enumerate(ROWS):
    for i, f in enumerate(fs): SEATS.append(('oer1', f'Oerlikon_{"PS"[sg < 0]}{j}{i}', sg*OW(sg, f)*FT, GAL+.04, Z(f), sg*a))
for i, f in enumerate(ISL): SEATS.append(('oer1', f'Oerlikon_I{i}', OUT*FT, SD+.04, Z(f), -(1.3+.05*i)))
for i, (w, f, v, a, _) in enumerate(HIGH[1:]): SEATS.append(('oer1', f'Oerlikon_H{i}', XI+w*FT, v+.04, Z(f), a))
SHEET = {'main': ['dp38o'], 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'train': 2.4, 'aa': [
    ('aa11', '1.1"/75 quad', 28, .4, 2700, 'quad', (-.26, 1.57), ['Five quadruple 1.1-inch: one on her stem, a pair before her island and a pair abaft it.']),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Thirty-two single Oerlikons, in their rows along her galleries and outboard of her', 'island, and a pair abaft it.'])]}
FIT = dict(seed=8, dense=1.25, bridges=('Island', 'Bridge', 'Fire_Control', 'After_Island'), no=())
LAMPS = []


def quarter_none(out): pass


def galleries(out):
    """Her class's, without the quad on her starboard quarter that came after her."""
    q = Y_.QUADS; hold = Y_.wing_quad; n = len(out); Y_.wing_quad = lambda *a, **k: None; tube0 = Y_.P.tube; Y_.galleries(out); Y_.wing_quad = hold


# ---- her bridge: wide, square-cornered, her pilothouse glazed round ------------------------------------------------------------------------------------
NB = [(HW, 85.4), (10.0, 85.4), (11.5, 83.4), (11.5, 72.6), (9.0, 68.4), (0.01, 67.4)]                         # her navigating bridge
PH = [(HW, 80.2), (8.0, 79.6), (8.0, 73.6), (5.6, 70.9), (0.01, 70.2)]                                      # her pilothouse
OB = [(HW+.4, 85.2), (9.2, 84.6), (9.2, 73.2), (6.4, 69.8), (0.01, 69.0)]                                    # the open bridge over it


def bridge(out):
    B = P('Bridge'); out.append(B); I_ = lambda h: IP(h)+[(2*XI-x, z) for x, z in IP(h)[::-1]]; o = I_(NB); deck_plate(B, o, L3, .13)
    s = [(XI+11.5*FT, Z(79.4))]+I_(NB[3:])+[(XI-11.5*FT, Z(72.6)), (XI-11.5*FT, Z(83.4)), (XI-10.0*FT, Z(85.4))]; s = dd(s); screen(B, s, L3-.13, L3+1.25, every=.85, deflect=True)
    for sg in (1, -1):
        for f in (84.4, 82.0, 79.6, 77.2, 74.8, 72.6): knee(B, (XI+sg*HW*FT, Z(f)), (XI+sg*11.3*FT, Z(f)), L3-.13, 1.7, .07, True)
        for w in (1.6, 4.8): knee(B, (XI+sg*w*FT, Z(IF0)), (XI+sg*w*FT, Z(67.7)), L3-.13, 1.5, .06, True)
    # her pilothouse: a sill, deep square windows round its front and sides, its roof the open bridge
    p = I_(PH); full = dd(p); ln = Line(full); B.wall(full, L3-.02, L3+.98, .05); framed(B, ln, L3+1.0, .86, .66, mull=.11, visor=.2, wipe=3); B.wall(full, L3+1.9, L4-.1, .05); q = [(XI+(x-XI)*.95, z-.12) for x, z in full]; B.prism(q, L3+.03, L4-.12, 'black', bottom=False, top=False); [B.tube([(XI+(x-XI)*1.006, v, z+.01) for x, z in full], .03, 5, 'grey') for v in (L3+.06, L3+.98, L4-.16)]
    a = [(HW, IF1), (HW, 80.0)]; o = [(XI+w*FT, Z(f)) for w, f in [(2.4, 108.7)]+a]+[(XI-w*FT, Z(f)) for w, f in (a[::-1]+[(2.4, 108.7)])]; B.prism(o, L3-.02, L4-.02, 'grey', top=False, bottom=False); [B.tube([(XI+(x-XI)*1.004, v, z) for x, z in o], .03, 5, 'grey', closed=True) for v in (L3+.06, L4-.05)]
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; [B.door(XI+sg*HW*FT, L3+.16, Z(f), X, .74, 1.65) for f in ((87.4, 94.0, 102.0) if sg > 0 else (82.4, 87.4, 94.0, 102.0))]; [wallport(B, HW, f, L3+1.6, sg) for f in ((89.4, 91.4, 96.4, 98.8) if sg > 0 else (84.4, 89.4, 91.4, 96.4, 98.8))]
        g = IS([(HW, 109.0), (10.4, 107.8), (10.4, 85.4), (HW, 85.4)], sg); deck_plate(B, g, L3-.004, .1); lines_on(B, IS([(10.3, 102.8), (10.3, 85.8)], sg), L3, every=1.5); [bracket(B, (XI+sg*HW*FT, Z(f)), (XI+sg*10.2*FT, Z(f)), L3-.1, .9, .05) for f in (106.6, 104.0, 101.2, 98.4, 95.6, 92.8, 90.0, 87.4)]
        lookout(B, XI+sg*10.4*FT, L3, Z(76.4), sg*pi/2); lookout(B, XI+sg*10.4*FT, L3, Z(73.8), sg*pi/2); lookout(B, XI+sg*8.6*FT, L3, Z(69.6), sg*.7); pelorus(B, XI+sg*9.9*FT, L3, Z(71.6)); signal12(B, XI+sg*5.0*FT, L3, Z(68.8), sg*.3, 1.3); B.locker(XI+sg*7.4*FT+sg*.4, L3, Z(90.2), 1.4, .95, .5, sg*pi/2, 'grey')
        v = L3+1.75; Y_.us_louvre(B, XI+sg*HW*FT, v, Z(100.4), X, 1.4, .8)
    signal12(B, XI-10.3*FT, L3, Z(79.2), -pi/2, 1.25); flagbag(B, XI-9.4*FT, L3, Z(83.4), 1.7); flagbag(B, XI-9.0*FT, L3, Z(87.6), 1.5)
    # primary fly control: a glazed box out over her deck
    a, b, w1 = 79.0, 85.0, 11.5; bx = IP([(HW, b), (w1, b), (w1, a), (HW, a)]); v0 = y(100.0); v1 = L4; B.prism(bx, v0, L3+.9, 'grey', top=False); B.wall(bx, L3+.88, L3+.95, .05); fl = Line(bx); framed(B, fl, L3+.95, 1.0, .74, mull=.1, visor=.16, wipe=3); B.wall(bx, L3+2.0, v1-.08, .05); B.prism([(x-.12 if x > XI+HW*FT+.3 else x, lerp(z, Z(82), .05)) for x, z in bx], L3+.1, v1-.1, 'black', top=False, bottom=False); deck_plate(B, IP([(HW-.2, b+.12), (w1+.3, b+.12), (w1+.3, a-.12), (HW-.2, a-.12)]), v1, .1)
    [B.tube([(x, v, z) for x, z in bx], .035, 5, 'grey', closed=True) for v in (v0+.04, L3+.9)]; [knee(B, (XI+HW*FT, Z(f)), (XI+(w1-.3)*FT, Z(f)), v0, 1.7, .07, True) for f in (84.4, 82.0, 79.6)]; lines_on(B, IP([(HW+2.6, b), (w1, b), (w1, a), (HW+2.8, a)]), v1, every=1.1); signal12(B, XI+10.4*FT, v1, Z(80.0), pi/2, 1.2); B.lathe([(.12, 0), (.12, .4), (.3, .7), (.3, .78), (0, .78)], XI+w1*FT+.16, y(103.4), Z(84.6), 'y', 14, 'grey')
    # the open bridge: its screen, the wind's glass over it, what her watch had there
    ob = I_(OB); deck_plate(B, dd(IP([(2.4, 108.9), (HW+.4, 106.3)])+ob+IP([(-HW-.4, 106.3), (-2.4, 108.9)])), L4, .12); s = dd(ob); screen(B, s, L4-.12, L4+1.3, every=.85, deflect=False); f = [q for q in s if q[1] > Z(74)]; ln = Line(f); n = int(ln.L/.9); B.tube([(x, L4+1.84, z) for x, z in f], .028, 5, 'grey')
    for i in range(n+1):
        x, z = ln.at(ln.L*i/n); B.beam((x, L4+1.28, z), (x, L4+1.84, z), .045, .045, 'grey')
        if i < n: c, d = ln.at(ln.L*(i+1)/n); B.push(T((x+c)/2, L4+1.57, (z+d)/2) @ RY(ln.yaw(ln.L*(i+.5)/n))); B.cube(math.dist((x, z), (c, d))-.09, .46, .02, 0, 0, 0, 'glass'); B.pop()
    for sg in (1, -1):
        for a_, zz in ((7.9, 80.6), (7.9, 77.6), (6.4, 72.4)): lookout(B, XI+sg*a_*FT, L4, Z(zz), sg*(pi/2 if zz > 75 else .8))
        pelorus(B, XI+sg*3.4*FT, L4, Z(70.6)); lines_on(B, IS([(HW+.3, 88.0), (HW+.3, 85.4)], sg), L4, every=1.3); B.lathe([(.05, 0), (.05, 1.0), (.1, 1.12), (.07, 1.14), (0, 1.05)], XI+sg*1.4*FT, L4, Z(69.9), "y", 10, "brass")
    B.box(1.1, 1.0, .5, XI, L4+.5, Z(70.0), .04, 'grey')
    # her conning station's tube, its slits, the forward heavy anti-aircraft director on it
    zd = Z(75.8); DF = y(114.6); r = 1.66; B.lathe([(r, 0), (r, DF-L4-.3), (r+.14, DF-L4-.16), (r+.14, DF-L4), (0, DF-L4)], XI, L4, zd, 'y', 46, 'grey'); [B.tube([(XI+(r+.012)*math.sin(t), v, zd+(r+.012)*math.cos(t)) for t in [2*pi*k/40 for k in range(40)]], .025, 4, 'grey', closed=True) for v in (L4+.06, L4+1.1)]
    for a_ in (.0, .62, -.62, 1.24, -1.24, 1.9, -1.9): B.push(T(XI, L4+.86, zd) @ RY(a_)); B.box(.62, .2, .1, 0, 0, r, .03, 'grey'); B.box(.5, .1, .06, 0, 0, r+.05, .02, 'black'); B.pop()
    uf.mk37f(B, XI, DF, zd, 4, 0)
    # the after control: a glazed bay each side that looks down her deck
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; g = IS([(HW, 108.0), (12.6, 107.2), (12.6, 103.6), (10.2, 102.6), (HW, 102.4)], sg); deck_plate(B, g, L3+.008, .13); screen(B, IS([(HW+.1, 108.0), (12.6, 107.2), (12.6, 103.6), (10.2, 102.6)], sg), L3-.12, L3+1.15, every=.9); [knee(B, (XI+sg*HW*FT, Z(f)), (XI+sg*12.4*FT, Z(f)), L3-.12, 1.4, .06, True) for f in (106.6, 105.2, 103.8)]; signal12(B, XI+sg*11.4*FT, L3, Z(104.2), sg*pi/2, 1.25); lookout(B, XI+sg*10.6*FT, L3, Z(106.0), sg*2.2)


# ---- her tripod, the shallow top on it, the big set -------------------------------------------------------------------------------------------------------
def tripod(out):
    B = P('Fire_Control'); out.append(B); zm = Z(80.3); top = TP-1.1
    pole(B, (XI, L4, zm), (XI, top-.2, zm), lambda v: .4, 22); [B.tube([(XI+.41*math.sin(t), v, zm+.41*math.cos(t)) for t in [2*pi*k/24 for k in range(24)]], .03, 4, 'grey', closed=True) for v in (L4+.06, L4+2.6, L4+5.2)]
    for sg in (1, -1): pole(B, (XI+sg*5.3*FT, L4, Z(85.2)), (XI+sg*2.2*FT, top-.2, Z(82.2)), lambda v: .35, 20); B.lathe([(.62, 0), (.62, .06), (.42, .3)], XI+sg*5.3*FT, L4, Z(85.2), 'y', 20, 'grey'); B.rod((XI+sg*.3, L4+3.4, zm-.2), (XI+sg*4.2*FT, L4+3.1, Z(84.1)), .07, 7, 'grey')
    a, b = Vector((XI-.9, L4, Z(83.6))), Vector((XI-.9, top-.2, Z(82.0))); [B.tube([a+Vector((e, 0, 0)), b+Vector((e, 0, 0))], .035, 5, 'grey') for e in (-.24, .24)]; [B.rod(a+(b-a)*(i/20)+Vector((-.24, 0, 0)), a+(b-a)*(i/20)+Vector((.24, 0, 0)), .016, 4, 'rail') for i in range(1, 20)]
    # its top: a broad six-sided floor on deep knees, a spotting house with its windows on the fore end, a screen round the rest
    f = [(4.6, 88.0), (9.0, 85.4), (9.0, 77.6), (4.4, 74.8)]; o = I(f); deck_plate(B, o, top, .13)
    for sg in (1, -1): [knee(B, (XI+sg*.36, Z(fr)), (XI+sg*w*FT, Z(fr)), top-.13, d, .07, True) for fr, w, d in ((80.3, 8.8, 1.7), (84.0, 8.8, 1.3), (77.8, 8.6, 1.1))]
    knee(B, (XI, zm+.36), (XI, Z(75.0)), top-.13, 1.6, .07, True); knee(B, (XI, Z(82.6)), (XI, Z(87.8)), top-.13, 1.4, .07, True); s = [o[i] for i in (7, 0, 1)] if 0 else None
    r = [(XI+w*FT, Z(q)) for w, q in ((9.0, 79.6), (9.0, 85.4), (4.6, 88.0), (-4.6, 88.0), (-9.0, 85.4), (-9.0, 79.6))]; screen(B, r[::-1], top-.13, top+1.35, every=.8)
    h = [(6.8, 80.6), (6.8, 77.6), (3.4, 75.6)]; w_ = IP(h)+[(2*XI-x, z) for x, z in IP(h)[::-1]]; tr = top+2.45; B.prism(w_, top-.02, top+1.05, 'grey', top=False, bottom=False); framed(B, Line(w_), top+1.05, .82, .66, mull=.1, visor=.18, wipe=3); B.wall(w_, top+1.9, tr-.08, .05, closed=True); B.prism([(XI+(x-XI)*.93, lerp(z, Z(78.6), .08)) for x, z in w_], top+.05, tr-.1, 'black', top=False, bottom=False); back = [w_[-1], w_[0]]; B.wall(back, top, tr-.08, .05); B.door(XI+.7, top+.12, Z(80.6)-.03, 'z-', .66, 1.6); roof = I([(7.5, 81.2), (7.5, 77.3), (3.8, 74.9)]); deck_plate(B, roof, tr, .1); rails(B, roof, tr, every=1.2)
    for sg in (1, -1): lookout(B, XI+sg*7.6*FT, top, Z(82.4), sg*pi/2); lookout(B, XI+sg*7.6*FT, top, Z(84.6), sg*pi/2); lookout(B, XI+sg*3.4*FT, top, Z(86.8), sg*2.7); B.box(.6, .9, .5, XI+sg*4.8*FT, top+.45, Z(81.4), .04, 'grey'); whip9(B, XI+sg*6.4*FT, tr, Z(80.6), 4.6)
    # her yard across the after side of the house, its halyards, the lamps at its arms
    zy = Z(81.6); v = tr+.5; hy = 8.6; B.tube([(XI-hy, v+.2, zy), (XI-hy*.5, v+.05, zy), (XI, v, zy), (XI+hy*.5, v+.05, zy), (XI+hy, v+.2, zy)], .085, 9, 'grey')
    for q in (-1, 1):
        B.rod((XI+q*2.0*FT, tr+2.2, Z(81.4)), (XI+q*hy*.62, v+.1, zy), .04, 6, 'grey'); [B.lathe([(.08, 0), (.08, .05), (.06, .06), (.06, .24), (.08, .25), (0, .33)], XI+q*hy*t, v+.24, zy, 'y', 12, 'glass') for t in (.98, .8)]
        for t in (.46, .56, .66, .76, .86, .95): B.box(.06, .14, .06, XI+q*hy*t, v-.02, zy, .01, 'dark'); B.rod((XI+q*hy*t, v-.08, zy), (XI+q*(3.4+1.0*t), L3+1.2 if q < 0 else L4+.9, Z(83.8)), .009, 3, 'rail')
    cxam(B, XI, tr, Z(77.6)); yt = tr+10.2; zt = Z(81.0); pole(B, (XI, tr, zt), (XI, yt, zt), table([(tr, .15), (yt, .08)]), 14); [B.rod((XI+a_*.05, tr+5.0, zt), (XI+a_*1.6, tr+.05, zt-.6), .02, 5, 'rail') for a_ in (-1, 1)]; [B.tube([(XI-.15, v_, zt-.08), (XI-.15, v_, zt-.24), (XI+.15, v_, zt-.24), (XI+.15, v_, zt-.08)], .012, 4, 'rail') for v_ in [tr+.4+.38*k for k in range(24)]]; Y_.radar_ye(B, XI, yt, zt); B.lathe([(.5, 0), (.5, .05), (.12, .3)], XI, yt-1.6, zt, 'y', 16, 'grey')


def uptakes(out):
    """Her class's casing; her lamps' platforms on it."""
    Y_.uptakes(out); LAMPS[:] = Y_.LAMPS


def rigging(out):
    w = P('Rigging'); out.append(w); zt, zm = Z(81.0), Z(104.4)-.42; hi = TP-1.1+2.45+10.2
    for q in (-1, 1):
        A, B = Vector((XI+q*1.4, hi-2.2, zt)), Vector((XI+q*.9, y(157), zm)); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.7*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail'); w.rod((XI+q*4.0*FT, TP-1.2, Z(75.6)), (XI+q*6.6*FT, L4+1.3, Z(72.0)), .018, 4, 'rail'); w.rod((XI+q*4.0*FT, TP-1.2, Z(87.4)), (XI+q*4.0*FT, UT+.1, Z(88.4)), .018, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*.7*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    underwater(out); sides(out); flight_deck(out); forecastle(out); hangar(out); guns5(out); galleries(out); bays(out); fantail(out)
    beside(out); island(out); bridge(out); tripod(out); uptakes(out); after_island(out); crane_(out); rigging(out)
    return out, stand(out, SEATS, KINDS)
