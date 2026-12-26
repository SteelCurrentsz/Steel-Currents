"""Steel Currents: Naval Battles. The destroyer Fubuki, name ship of the Special Type, as she was when she was lost off Cape
Esperance in October 1942: three 12.7 cm twins in the first gunhouses any destroyer had, nine 61 cm tubes in three shielded banks,
two twin 13 mm on the head of her after boiler room's ventilator.

Her hull is her own (fubuki_lines.py); what is fitted along her decks comes from the Yukikaze's drawings (yukikaze.py), a
descendant of hers; her gunhouses, her tubes, her two raked funnels with their wire domes, her cranked ventilators and gallows are
the Special Type's (special.py); her bridge, a drum of plate with a broad glazed compass house spread over it, lamp sponsons on
its sides and an open director station on its roof, is drawn for her off pictures of a detailed model and wartime photographs of
her sisters. Metres: x to port, z ahead of her middle, y over her waterline."""
import os, types

import special as sp
from special import *
from ise import run_
from matsu import raft

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yukikaze.py'); _y = open(_p).read()
def _r(a, b, n=1):
    global _y; assert _y.count(a) == n, (_y.count(a), a); _y = _y.replace(a, b)
ZT1, ZT2, ZT3 = 42.6, -31.5, -42.5; TZ = (10.9, -9.8, -20.8); H1, HR = 5.5, 5.2                         # her guns and her tubes along her; the roofs of the houses under her fore bank and under No.2
_r("from yukikaze_lines import", "from fubuki_lines import"); _r("Z1, Z3, T1, T2 = 41.4, -35.0, 7.5, -10.7", f"Z1, Z3, T1, T2, T3 = {ZT1}, {ZT3}, 60, {TZ[1]}, {TZ[2]}"); _r("for z in (T1, T2): v = U(0, z)", "for z in (T2, T3): v = U(0, z)")
_r("for x, z, _ in AG1[:3]:", "for x, z, _ in ():"); _r("for x, z, _ in AG1[5:]:", "for x, z, _ in ():"); _r("x, z, _ = AG1[3]; A.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(A, s*(x-.95), U(x-1, z)-.01, z-1.0, .7, .55, .4, s*pi/2)", "pass")
_r("(44.6, 2.5, .26, .78), ", "(46.4, 2.0, .24, .75), "); _r("(39.2, 3.4, .22, .7)", "(39.4, 3.7, .22, .7)"); _r("(26.4, 4.2, .24, .75), ", ""); _r("hosereel(F, sg*2.2, U(2.2, 43.9)+.0, 45.6-1.0, sg*.3, .3, .46) if sg < 0 else None; ", ""); _r("U(1.3, 34.2), 38.0-.4", "U(1.3, 38.4), 38.4")
_r("q = [(ME(z)-.14, z) for z in (24.2, 25.6, 27.0)]; ", "q = [(ME(z)-.14, z) for z in (33.6, 35.0, 36.4)]; "); _r("K_.lines(F, fr(58.2), fr(27.2), 1.35, h=.95); K_.lines(F, fr(24.0), fr(ZB+.1), 1.2, h=.95)", "K_.lines(F, fr(58.2), fr(36.6), 1.35, h=.95); K_.lines(F, fr(33.4), fr(ZB+.1), 1.2, h=.95)"); _r("(30.6, 39, 47, 15,", "(30.6, 39, 47, 14.6,")
_r("-3.62, -50.6), (-2.7, -50.2)", "-3.2, -50.6), (-2.5, -50.2)"); _r("(-3.62, -53.6)", "(-3.2, -53.6)"); _r("-2.95+.3*(z/20)**2", "-2.5+.28*(z/20)**2"); _r("1.9, -26.0, -2.0, 2.3, -47.6, -2.55", "1.9, -26.0, -1.75, 2.3, -47.6, -2.3")
_r("(4.0, 11.0, .24, .75), (3.2, .4, .24, .75), (2.6, -.9, .26, .8), (3.9, -4.4, .22, .7), (3.3, -7.0, .24, .75), (4.4, 6.2, .2, .65), (2.9, -14.9, .22, .7)", "(4.3, 6.6, .24, .75), (3.0, -1.4, .24, .75), (3.9, -5.6, .22, .7), (3.3, -13.6, .24, .75), (3.9, -17.6, .22, .7)")
_r("(3.3, 9.6, .75, 1.0), (3.1, -3.0, .75, 1.0), (3.5, -12.6, .72, .95), (3.4, 6.4, .7, .9)", "(3.6, 8.4, .75, 1.0), (3.4, 1.0, .75, 1.0), (3.6, -11.4, .72, .95), (3.4, -22.6, .7, .9)"); _r("hosereel(A, s*2.0, U(2, -3.8), -3.6, s*pi/2, .32, .5); hosereel(A, s*4.45, U(4.4, 10.2), 10.2, s*pi/2, .3, .46); A.locker(s*2.05, U(2, 1), .6, 1.1, .6, .42, s*pi/2, 'grey'); A.locker(s*4.5, U(4.5, 1), 1.0, 1.0, .5, .4, s*pi/2, 'grey'); valve(A, s*2.3, U(2.3, 1.9)+.5, 1.9, 0, .1, .08, .5)", "hosereel(A, s*2.2, U(2.2, -24.2), -24.0, s*pi/2, .3, .46)")
_r("((16.2, 7.5, True), (-4.2, 7.0, False))", "((15.4, 7.4, True),)"); _r("charge_rack(F, s*2.0, U(2.0, -45.2)-.01, -45.2, 5, pi/2); ", "")
_r("v = MY(z)+2.15", "v = MY(z)+1.8"); _r("y_gun(F, 0, U(0, -45.2)-.01, -45.2)", "pass"); _i = _y.index("        F.tube([(s*1.4, U(1.4, -43.6), -43.4)"); _j = _y.index("\n", _i); _y = _y[:_i]+_y[_j+1:]; _r("us.paravane(F, s*3.0, U(3, -43.4)+.32, -42.6, pi)", "us.paravane(F, s*2.6, U(2.6, -49.6)+.32, -49.4, pi)")
_r("(2.6, -39.0, .24, .75), (1.4, -41.4, .22, .7), (3.6, -37.0, .22, .7), (2.2, -50.6, .2, .65)", "(3.3, -38.6, .22, .7)"); _r("hosereel(F, s*2.3, U(2.3, -40.6), -40.5, s*pi/2, .3, .46)", "hosereel(F, s*1.1, U(1.1, -46.8), -46.8, 0, .3, .46)"); _r("(-39.6, .75, 1.0), (-42.6, .75, 1.0), (-49.4, .72, .95)", "(-48.6, .72, .95)")
_r("K_.lines(F, fr(-31.0), fr(-56.0), 1.35, h=.95)", "K_.lines(F, fr(-31.0), fr(-56.0), 1.35, h=.95)")
Y = types.ModuleType('yukikaze_for_fubuki'); Y.__file__ = _p; exec(compile(_y, _p, 'exec'), Y.__dict__)
U, ME, MY, FC, L, K_, ZB, fr, STATIONS, STERN = Y.U, Y.ME, Y.MY, Y.FC, Y.L, Y.K_, Y.ZB, Y.fr, Y.STATIONS, Y.STERN
from ijn import main_director
from mutsu_bridge import table
KINDS = sp.KINDS
ZT, FL, RF = 28.0, 9.5, 11.75                                                             # the middle of her bridge, its floor, its roof


def station(B, x, y, z, yaw):
    """Her director station, open, on her bridge's roof: an oval stage with a screen round it, her director forward in it, a three-metre rangefinder abaft."""
    o = [(0, z-2.0), (1.1, z-1.9), (1.75, z-1.2), (2.0, z), (2.0, z+1.3), (1.6, z+2.3), (.75, z+2.8), (0, z+2.9)]; o = [(0, z-2.0)]+[p for p in soft(o[1:-1], 2)]+[(0, z+2.9)] if False else o; f = mirror(o); B.prism(f, y-.1, y-.002, 'grey', top=False); B.prism(f, y-.002, y, 'deck', bottom=False); tread(B, f, y, .5); B.tube([(a, y-.05, b) for a, b in f], .045, 6, 'grey', closed=True); screen(B, f, y-.06, y+1.05, .62, closed=True); B.tube([(a*1.01, y+.45, b) for a, b in f], .018, 5, 'grey', closed=True)
    for a in [2*pi*(i+.5)/12 for i in range(12)]: B.rod((1.15*math.sin(a), RF+.05, z+1.15*math.cos(a)), (1.85*math.sin(a), y-.1, z+(1.85+.6*(math.cos(a) > 0))*math.cos(a)), .04, 6, 'grey')
    main_director(B, 0, y, z+1.5, 0); rf15(B, 0, y+.35, z-.95, 0, 3.0); B.lathe([(.75, 0), (.75, .35), (0, .35)], 0, y, z-.95, 'y', 26, 'grey')
    for s in (1, -1): big_glasses(B, s*1.55, y, z+.45, s*1.35, .15); voicepipes(B, s*1.2, y, z+2.1, s*.4, 2, .95); stand_box(B, s*1.35, y, z-.35, s*1.5, 0); B.locker(s*1.0, y, z-1.65, .6, .5, .34, 0, 'grey')


_f = [(1.1, -3.9), (1.95, -3.3), (2.5, -2.1), (2.7, 0), (2.68, 1.4), (2.3, 2.6), (1.3, 3.4), (0, 3.65)]
SPEC = dict(foot=_f, head=[(x*1.01, z*1.01) for x, z in _f], glass=[(2.95, .15), (3.08, 1.5), (2.82, 2.75), (2.05, 3.65), (.95, 4.15)], FL=FL, RF=RF, SILL=10.62, h=.78, wing=[(1.35, -5.9), (2.0, -5.6), (3.05, -3.0), (3.2, -.5), (3.0, .1)],
            roof=[(0, -3.2), (1.5, -3.0), (2.55, -1.9), (3.0, -.2), (3.16, 1.5), (2.9, 2.85), (2.12, 3.78), (.95, 4.28), (0, 4.38)], DZ=-1.7, DY=12.75, stair=True, dir=station)
SEATS = [('t127a', 'Turret_1', 0, U(0, ZT1)+.26, ZT1, 0), ('t127a', 'Turret_2', 0, HR+.32, ZT2, pi), ('t127a', 'Turret_3', 0, U(0, ZT3)+.3, ZT3, pi), ('tt3j', 'Tubes_1', 0, H1+.2, TZ[0], 0), ('tt3j', 'Tubes_2', 0, U(0, TZ[1])+.24, TZ[1], pi), ('tt3j', 'Tubes_3', 0, U(0, TZ[2])+.24, TZ[2], 0)]
AP = (5.05, 7.25)                                                                        # the stage on her after boiler room's ventilator: along her, how high
for sg, s in ((1, 'P'), (-1, 'S')): SEATS.append(('aa13d', f'Twin13_{s}', sg*1.0, AP[1]+.03, AP[0], sg*1.3))
SHEET = {'main': ['t127a'], 'names': ['No.1', 'No.2', 'No.3'], 'aa': [('aa13d', '13.2 mm Type 93 twin', 13.2, .12, 1500, 'aa13d', (-.17, 1.45), ['Two twin 13 mm, side by side on the stage ahead of her after funnel.'])]}
FIT = dict(seed=81, dense=1.25, bridges=('Bridge',))
VIEWS = {**Y.VIEWS, 'bridge': ((-15, 16, 48), (0, 9.4, 28), 38), 'bridgeaft': ((13, 16, 11), (0, 9.8, 25), 46), 'front': ((3, 9.5, 58), (0, 9.4, 28), 26), 'waistp': ((22, 15, 14), (0, 5.5, 5), 48), 'mid': ((-22, 14, -8), (0, 5, -13), 50), 'ahouse': ((17, 12, -48), (0, 5, -33), 44), 'stern': ((-13, 13, -70), (0, 3, -49), 44), 'side': ((30, 8, 28), (0, 6, 24), 34), 'fun': ((-15, 17, 2), (0, 8, 13), 52), 'gun': ((8, 11, 52), (0, 6.8, 42.6), 30), 'gunaft': ((-6, 11, 34), (0, 6.8, 42.6), 36)}
LAMPS = []


def bridge_(out):
    dd.LAMPS.clear(); tower(out, U, ZT, SPEC); LAMPS.extend(dd.LAMPS); B = P('Bridge_Sides'); B.crease = 32; out.append(B); y0, y1 = FL-.35, RF-.06
    for s in (1, -1):                                                                    # the lamp cabins either side of the glass, on struts, windows round their heads
        o = [(2.9, ZT+.05), (3.35, ZT+.05), (3.62, ZT+.32), (3.62, ZT+1.1), (3.35, ZT+1.45), (3.0, ZT+1.55)]; u = S_(o, s); B.prism(u, y0, y0+.05, 'grey'); B.wall(u, y0, 10.62, .04); B.wall(u, 11.4, y1, .04); framed(B, Line(u), 10.62, .78, .5, mull=.06, visor=.1, wipe=0, deep=.04); q = S_([(2.9, ZT-.02), (3.4, ZT-.02), (3.7, ZT+.3), (3.7, ZT+1.13), (3.39, ZT+1.53), (3.0, ZT+1.63)], s); B.prism(q, y1, y1+.06, 'grey'); [B.tube([(x, v, z) for x, z in outset(u, .015)], .022, 5, 'grey') for v in (y0+.04, 10.58, 11.42)]
        [B.rod((s*3.5, y0, z), (s*2.68, y0-1.15, z-.1), .05, 7, 'grey') for z in (ZT+.35, ZT+1.1)]; [B.lathe([(.12, 0), (.12, .04), (.06, .08)], s*2.7, y0-1.15, z-.1, 'x' if s > 0 else 'x', 10, 'grey') for z in (ZT+.35, ZT+1.1)]
        B.tube([(s*2.9, RF, ZT-1.2), (s*4.0, RF+1.7, ZT-.7)], .022, 6, 'grey')
        us.reel_(B) if False else hosereel(B, s*1.2, U(1.2, 33.6), 33.4, 0, .42, 1.0); hosereel(B, s*1.0, U(1, 36.0), 35.6, 0, .32, .7); B.locker(s*2.5, U(2.5, 34.4), 34.3, .8, .55, .9, 0, 'grey'); B.locker(s*3.0, U(3, 23.6), 23.4, .75, .55, .85, s*pi/2, 'grey'); mushroom(B, s*2.5, U(2.5, 25.0), 24.4, .24, .7)
def mast_(out): tripod(out, U, 22.7, 16.6, (2.6, -1.9), U(0, 22.7)-.02, 22.8, ((13.6, 1.2), (16.8, .8)), ((15.6, 3.8), (20.6, 1.7)), .045)


def fore_house(out):
    """The house under her fore tubes, from the foot of her fore funnel aft: a neck, then the drum the bank stands on; the cranked ventilators either side."""
    A = P('Fore_House'); A.crease = 32; out.append(A); a, z = TZ[0], 13.4; o = [(0, a-2.55)]+[(2.55*math.sin(t), a-2.55*math.cos(t)) for t in [pi*k/14 for k in range(1, 11)]]+[(1.62, 13.0), (1.62, 19.0), (1.45, 19.6), (0, 19.75)]
    walled(A, o, U, H1, ((4.55, (1.4, 2.8, 4.4, 5.6, 9.4)),), (3.6, 8.2), louv=((6.9, 3.85, .8, .6), (11.2, 3.75, .7, .6))); A.lathe([(1.62, H1-.02), (1.62, H1+.13), (1.55, H1+.2), (0, H1+.2)], 0, 0, a, 'y', 48, 'grey')
    ring, C = funnel2(A, 18.15, H1-2.55, 16.6, 12.75, 1.75, 1.27, 2.3, 3, ((.5, .09, 10.8, 'grey'), (-.5, .09, 10.8, 'grey'), (1.95, .11, 11.4, 'black'), (-1.95, .11, 11.4, 'black'), (2.6, .07, 9.2, 'grey')))
    for s in (1, -1):
        goose(A, s*2.15, U(2.1, 15.4)-.02, 15.55, s*2.55, .56, 4.7, 1.0, .9); lines_on(A, S_([(2.45, a-.6), (2.45, a+.6), (1.9, a+1.75), (1.55, 13.2)], s), H1, h=.9, every=1.0) if False else None; A.locker(s*2.6, U(2.6, 13.0)-.01, 13.0, 1.2, .5, .5, s*pi/2, 'grey'); A.locker(s*2.75, U(2.7, 8.0)-.01, 7.6, 1.1, .5, .45, s*2.6, 'grey')
        raft(A, s*1.68, H1+.72, 17.6, s*pi/2, 1.5, 1.1) if False else None; A.rungs(s*1.66, U(1.6, 18.4)+.2, H1, 18.6, 'x+' if s > 0 else 'x-', .38, .32, .1); steam(A, [(s*1.72, 3.2, 13.2), (s*1.72, 3.2, 18.9)], .06, .1, 1.1); steam(A, [(s*1.72, 3.4, 13.2), (s*1.72, 3.4, 18.9)], .045, .1, 1.1)
    # the pipe that comes up from her side to her funnel, and the two silencers on its head
    F_ = lambda v, e: (-(1.27+e), v, C(v)+.4); A.tube([(-1.9, FC(21)-.05, 21.6), (-1.95, 7.2, 21.4), (-1.85, 7.45, 20.9), F_(7.6, .3), F_(8.4, .2), F_(11.9, .2)], .13, 12, 'grey'); q = F_(11.9, .2); A.tube([(q[0], q[1], q[2]-.55), (q[0], q[1], q[2]+.55)], .12, 12, 'grey'); [A.lathe([(.16, -.4), (.18, -.38), (.18, .4), (.14, .4), (.14, .25), (0, .25)], q[0], q[1]+.08, q[2]+e*.6, 'y', 16, 'grey') for e in (-1, 1)]; [A.box(.4, .05, .3, *F_(v, .08), .01, 'grey') for v in (9.2, 10.8)]


def after_funnel(out):
    """The house round her after funnel, its sides sloped to a knuckle and panelled for the plates that lift out over the boilers; ahead of it the great trunk with her 13 mm on its head."""
    A = P('After_Funnel'); A.crease = 32; out.append(A); T_ = 5.55; z0, z1 = -3.0, 4.5; pr = lambda y: 1.75 if y < 4.9 else lerp(1.75, 1.35, (y-4.9)/(T_-4.9)); e = lambda k, y: [(pr(y)*x, z) for x, z in ((-.62, z1), (-1, z1-.6), (-1, z0+.6), (-.62, z0), (.62, z0), (1, z0+.6), (1, z1-.6), (.62, z1))]
    ys = (U(1.7, 0)-.05, 4.9, T_-.15, T_); rings_(A, [[(x, y, z) for x, z in e(0, y)] for y in ys], cap=False); A.prism(e(0, T_), T_-.02, T_, 'grey', bottom=False); [A.tube([(x*1.003, y, z) for x, z in e(0, y)], .03, 5, 'grey', closed=True) for y in (U(1.7, 0)+.03, 4.9, T_)]
    funnel2(A, 2.0, T_-1.0, .55, 12.15, 1.72, 1.25, 2.1, 4, ((.45, .09, 10.2, 'grey'), (-.45, .09, 10.2, 'grey'), (2.0, .11, 10.8, 'black'), (-2.0, .11, 10.8, 'black')))
    for s in (1, -1):
        with A.at(T(s*1.76, 0, 0) @ RY(s*pi/2)):
            u = lambda z: -s*z
            for i in range(6): z = z0+1.1+.98*i; A.box(.94, .62, .035, u(z), 4.4, .01, .01, 'grey'); A.box(.94, .55, .035, u(z), 3.72, .01, .01, 'grey') if i not in (1, 4) else None; [A.lathe([(.022, .03), (.016, .05), (0, .052)], u(z)+a, 4.4+b, 0, 'z', 6, 'grey') for a in (-.42, .42) for b in (-.26, 0, .26)]
            [A.door(u(z), U(1.7, z)+.06, 0, 'z+', .6, 1.12) for z in (z0+2.2, z0+5.1)]
        A.locker(s*2.2, U(2.2, 2)-.01, 2.4, .7, .5, .95, s*pi/2, 'grey'); A.locker(s*2.2, U(2.2, 0)-.01, .9, .7, .5, .95, s*pi/2, 'grey'); valve(A, s*1.85, 3.9, 1.65, s*pi/2, .12, .5, .8)
        mushroom(A, s*.7, T_, -2.2, .22, .6); gallows(A, s, 8.2, 3.9, 2.2, U, 3.15); gallows(A, s, 3.4, 3.9, 1.3, U, 3.3, inner=T_-.05); p = s*3.35; v = U(3.9, 6)+3.14; A.beam((p, v, 3.3), (p, v, 8.3), .14, .2, 'grey')
    # the trunk: broad as the house, cranked aft over the space before the funnel, a louvred mouth; the stage on its head
    D = P('Fan_Trunk'); D.crease = 32; out.append(D); z, y = AP; w = 1.3; pf = [(z+1.15, U(0, z)-.05), (z+1.15, 5.4), (z+1.0, 6.1), (z+.55, 6.65), (z-.2, 6.85), (z-.8, 6.72), (z-1.2, 6.45)]; pb = [(z-.35, U(0, z)-.05), (z-.35, 4.5), (z-.42, 4.75), (z-.6, 4.95), (z-.8, 5.05), (z-1.05, 5.02), (z-1.35, 4.95)]
    G = [[(-w, a[1], a[0]), (w, a[1], a[0]), (w, b[1], b[0]), (-w, b[1], b[0])] for a, b in zip(pf, pb)]; rings_(D, G, cap=False); [D.tube([g[k] for g in G], .03, 5, 'grey') for k in range(4)]; D.tube(G[-1], .05, 6, 'grey', closed=True); D.add(G[-2], [(0, 1, 2, 3), (3, 2, 1, 0)], 'black'); [D.tube(g, .018, 4, 'grey', closed=True) for g in G[1:-1]]
    for i in range(6): t = (i+.5)/6; D.beam((-w, lerp(4.95, 6.3, t), lerp(z-1.32, z-1.18, t)), (w, lerp(4.95, 6.3, t), lerp(z-1.32, z-1.18, t)), .02, .16, 'grey')
    for s in (1, -1): [D.beam((s*(w+.005), U(1, z)+.05, z+q), (s*(w+.005), 5.6, z+q), .05, .012, 'grey') for q in (0, .7)]; D.handwheel(.14, s*w, 4.6, z+.4, ax='x', mat='dark', knob=False)
    o = [(1.05, z-1.35), (1.75, z-1.0), (2.0, z-.2), (2.0, z+.6), (1.5, z+1.0), (.6, z+1.12)]; f = mirror(o); D.prism(f, y-.09, y-.002, 'grey', top=False); D.prism(f, y-.002, y, 'deck', bottom=False); tread(D, f, y, .5); D.tube([(a, y-.045, b) for a, b in f], .045, 6, 'grey', closed=True); lines_on(D, f, y, h=.95, wires=3, every=.7, closed=True) if False else lines_on(D, f+[f[0]], y, h=.95, wires=3, every=.75)
    for s in (1, -1):
        knee(D, (s*1.28, z-.7), (s*1.85, z-.7), y-.09, .5, .045, True, .1); knee(D, (s*1.28, z+.5), (s*1.92, z+.5), y-.09, .5, .045, True, .1); ready_box(D, s*1.55, y, z-.75, .55, .6, .4, s*2.4); ready_box(D, s*.6, y, z-1.05, .7, .7, .4, 0); D.lathe([(.55, 0), (.55, .03), (.45, .05)], s*1.0, y, z, 'y', 24, 'grey')
    v = U(1.4, z)+.25
    while v < y+.9: D.tube([(1.35, v, z+1.2), (1.35, v, z+1.34), (1.68, v, z+1.34), (1.68, v, z+1.2)], .013, 4, 'rail'); v += .33


def lamp_tower(out):
    """Abaft her after funnel: a ventilator bent over to look aft with her searchlight's stage on its shoulders, the flared stage of the direction finder's hut behind it."""
    A = P('Lamp_Tower'); A.crease = 32; out.append(A); z = -4.35; b = U(0, z)
    q = [(.85, z-.8), (1.15, z-.35), (1.15, z+.9), (.95, z+1.25)]; walled(A, q, U, 5.3, ((4.3, (.95,)),), (1.5,), every=.6); e = [(1.0, z-2.1), (1.75, z-1.5), (1.75, z+.9), (1.3, z+1.45)]; G = [[(lerp(a[0], c[0], t), y, lerp(a[1], c[1], t)) for a, c in zip(mirror(q), mirror(e))] for y, t in ((4.5, 0), (4.85, .22), (5.2, .97), (5.26, 1), (5.36, 1))]; rings_(A, G, cap=False); f = [(p[0], p[2]) for p in G[-1]]; A.prism(f, 5.34, 5.362, 'deck', bottom=False); A.tube(G[-1], .035, 5, 'grey', closed=True); lines_on(A, whole([p for p in f if p[0] >= 0 and p[1] < z+.2]) if False else f+[f[0]], 5.36, h=.9, every=.9)
    goose(A, 0, 5.33, z+.45, pi, .62, 2.35, 1.0, .75, 1.15); y = 7.75; A.lathe([(.5, y-1.05), (.62, y-.6), (1.25, y-.1), (1.32, y-.08), (1.32, y), (0, y)], 0, 0, z+.35, 'y', 36, 'grey'); [A.ring(r, .02, 0, v, z+.35, 'y', 36, 5, 'grey') for r, v in ((.63, y-.6), (1.33, y-.04))]
    for a in [2*pi*k/8 for k in range(8)]:
        with A.at(T(0, 0, z+.35) @ RY(a)): A.beam((0, y-.95, .52), (0, y-.12, 1.2), .03, .12, 'grey')
    f = [(1.24*math.sin(a), z+.35+1.24*math.cos(a)) for a in [2*pi*k/16 for k in range(17)]]; lines_on(A, f, y, h=.95, wires=3, every=.5); LAMPS.append(('sl_jpn110', 0, y+.08, z+.35, 1)); A.lathe([(.55, 0), (.55, .06), (.45, .08), (0, .08)], 0, y, z+.35, 'y', 26, 'grey')
    for v in run_(5.6, y+.8, .33): A.tube([(-.17, v, z+1.62), (-.17, v, z+1.74), (.17, v, z+1.74), (.17, v, z+1.62)], .013, 4, 'rail')
    [A.tube([(q_, 5.4, z+1.68), (q_, y+.9, z+1.68)], .018, 5, 'rail') for q_ in (-.17, .17)]
    A.box(1.35, 2.0, .9, 0, 6.36, z-1.35, .03, 'grey'); [A.box(1.45, .06, 1.0, 0, v, z-1.35, .01, 'grey') for v in (5.42, 7.36)]
    with A.at(T(0, 5.42, z-1.81) @ RY(pi)): A.door(0, 0, 0, 'z+', .58, 1.5)
    for s in (1, -1):
        with A.at(T(s*.68, 6.6, z-1.35) @ RY(s*pi/2)): fn.louvre(A, .5, .5)
    A.tube([(0, 7.38, z-1.35), (0, 8.9, z-1.35)], .04, 7, 'grey'); [A.tube([(.34*math.sin(a)*c, 9.24+.34*math.cos(a), z-1.35+.34*math.sin(a)*s_) for a in [2*pi*k/28 for k in range(28)]], .03, 6, 'dark', closed=True) for c, s_ in ((1, 0), (0, 1))]
    for s in (1, -1): gallows(A, s, -5.4, 3.95, 1.1, U, 3.25, inner=5.2); gallows(A, s, -13.6, 3.9, 2.4, U, 3.2) if False else None


def sight_tower(out):
    """Between her after banks: the small stage of her torpedo sight on four posts, two ventilators under its eaves, one looking to either beam."""
    A = P('Sight_Tower'); A.crease = 32; out.append(A); z, y = -15.35, 5.95
    for s in (1, -1):
        goose(A, s*.62, U(.6, z)-.02, z+s*.15, s*2.0, .46, 3.0, 1.0, .8)
        for e in (-.85, .85): A.beam((s*1.15, U(1.1, z)-.02, z+e), (s*1.15, y-.1, z+e), .12, .12, 'grey'); A.box(.3, .04, .3, s*1.15, U(1.1, z)+.03, z+e, .01, 'grey')
        A.rod((s*1.15, U(1, z)+.2, z-.85), (s*1.15, y-.3, z+.85), .025, 5, 'grey'); A.rungs(s*1.23, U(1.1, z)+.2, y+.8, z, 'x+' if s > 0 else 'x-', .36, .32, .1)
    f = mirror([(1.2, z-1.05), (1.4, z-.85), (1.4, z+.85), (1.2, z+1.05)]); A.prism(f, y-.1, y-.002, 'grey', top=False); A.prism(f, y-.002, y, 'deck', bottom=False); A.tube([(a, y-.05, b) for a, b in f], .045, 6, 'grey', closed=True); lines_on(A, f+[f[0]], y, h=.95, wires=3, every=.8); sight95(A, 0, y, z, 0); A.lathe([(.4, 0), (.4, .05), (.3, .08)], 0, y, z, 'y', 20, 'grey')
    for s in (1, -1): x, q = 3.9, z; b = U(x, q); A.lathe([(.2, 0), (.2, .06), (.15, .1), (.11, 1.35), (0, 1.35)], s*x, b, q, 'y', 14, 'grey'); A.tube([(s*x, b+1.3, q), (s*x, b+2.3, q), (s*(x-.1), b+2.75, q), (s*(x-.5), b+3.0, q), (s*(x-1.2), b+3.05, q)], .07, 9, 'grey'); fn.block(A, s*(x-1.15), b+2.7, q, .1)             # the davits that lift her fish


def after_house(out):
    """Her after house: No.2 on its roof, her mainmast at its fore end, its spare fish racked and gallows over its sides."""
    A = P('After_House'); A.crease = 32; out.append(A); z0, z1 = -36.6, -25.75; o = [(1.2, z0), (1.95, z0+.7), (2.1, z0+2.0), (2.1, z1-1.0), (1.5, z1-.2), (.8, z1)]
    walled(A, o, U, HR, ((4.35, (1.9, 3.1, 4.5, 6.6, 8.0, 9.4)),), (5.5, 10.3), louv=((7.3, 4.4, .5, .4),)); A.lathe([(1.86, HR-.02), (1.86, HR+.26), (1.8, HR+.32), (0, HR+.32)], 0, 0, ZT2, 'y', 60, 'grey'); A.ring(1.88, .03, 0, HR+.04, ZT2, 'y', 60, 5, 'grey')
    with A.at(T(0, U(0, z0)+.08, z0-.02) @ RY(pi)): A.door(0, 0, 0, 'z+', .64, 1.5); A.port(-.8, 1.4, 0, 'z+', .14); A.port(.8, 1.4, 0, 'z+', .14)
    for s in (1, -1):
        lines_on(A, S_([(2.02, ZT2+3.1), (2.02, z1-1.05), (1.45, z1-.28), (.75, z1-.08)], s), HR, h=.92, every=1.0); gallows(A, s, -27.0, 3.7, 1.8, U, 3.1, inner=HR-.1); gallows(A, s, -34.0, 3.5, 2.05, U, 3.0, inner=HR-.4) if False else None; raft(A, s*2.18, U(2.1, -34)+.62, -34.3, s*pi/2, 1.7, 1.2)
        for v in (3.62, 4.0):                                                            # spars and awning poles stowed along her side
            for x_, r in ((2.24, .055), (2.36, .045)): A.tube([(s*x_, v, -31.7), (s*x_, v+.0, -28.2)], r, 7, 'wood')
            [A.tube([(s*2.1, v-.1, q), (s*2.46, v-.1, q), (s*2.46, v+.12, q)], .025, 5, 'grey') for q in (-31.2, -30.0, -28.7)]
        for q in (-33.0, -28.0): A.locker(s*2.55, U(2.5, q)-.01, q, .75, .5, .9, s*pi/2, 'grey') if q < -30 else None
        mushroom(A, s*1.4, HR, -27.2, .22, .65); mushroom(A, s*3.3, U(3.3, -29.4), -29.4, .24, .75); hosereel(A, s*3.2, U(3.2, -37.4), -37.2, s*pi/2, .3, .46)
    M = P('Mainmast'); M.crease = 34; out.append(M); z = -26.3; at = lambda v: z-(v-HR)*.075; us.pole(M, (0, HR, z), (0, 17.6, at(17.6)), table([(HR, .17), (10, .14), (14, .1), (17.6, .05)]), 16); M.lathe([(.34, 0), (.34, .06), (.2, .22)], 0, HR, z, 'y', 18, 'grey'); us.yard_on(M, 14.6, at(14.6), 2.6, .05, (.35, .6, .85)); [M.rod((q*1.7, 14.6, at(14.6)), (0, 15.9, at(15.9)), .011, 4, 'rail') for q in (-1, 1)]
    for v in run_(HR+.5, 15.8, .34): M.tube([(-.14, v, at(v)+.1), (-.14, v, at(v)+.23), (.14, v, at(v)+.23), (.14, v, at(v)+.1)], .011, 4, 'rail')
    [M.rod((s*.08, 12.4, at(12.4)), (s*2.0, HR+.02, z+d), .02, 5, 'rail') for s in (1, -1) for d in (-1.6, .1)]; M.tube([(0, 11.2, at(11.2)), (0, 13.2, at(11.2)-3.4)], .035, 7, 'grey'); M.rod((0, 15.0, at(15)), (0, 13.2, at(11.2)-3.3), .01, 4, 'rail'); M.lathe([(.06, 0), (.06, .06), (0, .1)], 0, 17.6, at(17.6), 'y', 8, 'grey')


def boats_(out):
    A = P('Cutters'); out.append(A)
    for s in (1, -1): cutter(out, A, s, 4.05, 30.6, 6.8, U, 1.35)
def rigging_(out):
    w = P('Rigging'); out.append(w); fz = lambda v: 22.7-(v-U(0, 22.7))*.045; mz = lambda v: -26.3-(v-HR)*.075
    def aerial(A, B, sag=.5, n=12, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .009, 4, 'rail')
        for t in ins:
            for d in (-.012, 0, .012): c = pt(t+d); w.lathe([(0, -.05), (.04, -.03), (.04, .03), (0, .05)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*3.5, 15.6, fz(15.6)), (s*2.3, 14.6, mz(14.6))); aerial((s*1.5, 20.6, fz(20.6)), (s*1.1, 14.65, mz(14.6)), .7); [w.rod((s*3.8*t, 15.5, fz(15.6)), (s*(1.3+1.5*t), FL+1.08, 22.3+2.0*t), .008, 3, 'rail') for t in (.45, .6, .75, .9)]
        w.rod((s*.08, 19.4, fz(19.4)), (s*4.6, U(4.4, 14)+.05, 12.6), .011, 4, 'rail'); w.rod((s*.05, 16.2, mz(16)), (s*4.0, U(4.0, -33)+.02, -34.0), .011, 4, 'rail'); w.rod((s*.05, 16.2, mz(16)), (s*4.4, U(4.4, -20)+.02, -19.0), .011, 4, 'rail')
        for z0, y in ((16.9, 10.2), (1.0, 9.6)):
            for d in (3.6, -4.0): w.rod((s*1.2, y, z0+d*.25), (s*4.5, U(4.5, z0+d)+.02, z0+d), .011, 4, 'rail')
    g = lambda a, b, d: w.tube([(b[0]*t, lerp(a[1], b[1], t)-d*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail'); g((0, 22.6, fz(22.6)), (.24, FC(58)+4.0, 58.6), 2.0); aerial((0, 22.4, fz(22.4)), (0, 17.4, mz(17.4)), .6); g((0, 17.4, mz(17.4)), (.24, U(0, -58)+4.0, -59.6), 1.6)


PARTS = [Y.underwater, Y.on_side, Y.break_, Y.forecastle, bridge_, mast_, fore_house, after_funnel, lamp_tower, sight_tower, Y.waist, after_house, Y.boats, Y.quarterdeck, boats_, rigging_]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'lino' if ZB < z < 44.6 else 'grey', 12); dk(low, lambda z: 'lino' if -42.6 < z < ZB else 'grey'); LAMPS.clear()
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t127a': 34, 'tt3j': 34})
