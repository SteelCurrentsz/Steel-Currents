"""Steel Currents: Naval Battles. The light carrier Hōshō as she was at the end of 1944: the first ship in the world finished as a carrier, a
small cruiser's hull with a flight deck a hundred and eighty metres long laid over it, carried out over her bow on a forest of posts and
over her stern on a lattice; a narrow hangar between her guns with her boats and her three funnels lying along it, a broad one abaft;
no island, her bridge a band of windows under the deck's fore end with a wing out either side; four 14 cm singles, six twin 25 mm.

Drawn for the game off photographs of her at Kure in October 1945 and on her trials in 1922, and pictures of a detailed model of her
from all sides. Her hull is kuma_lines.py's form filled out to her own breadths; her flight deck's plate, girders, edges and nets are
made as the Ryūjō's are (ryujo.py), her guns as the Kitakami's (old_cruiser.py). The game lays her planking, her lifts and her hangar's
insides itself. Metres: x to port, z ahead of the middle of her flight deck, y over her waterline."""
import os, re, random
from ryujo import *
import ryujo as rj
from old_cruiser import single140, tall_funnel, davits, Dress, steam, knee, big_glasses, screen, tread, plated as plated_, framed, Line, louvre, walled, S_, raft, voicepipes as vp_, stand_box as sbox_, ladderway, hosereel as reel_, lines_on, ring3
import old_cruiser as oc, fine as fn, kuma_lines as KL, special as sp

P.port_seg = 12; P.door_seg = 2
F0 = 85.3; LOA = 164.7; T0 = 6.17; ZBK = 22.7; f_ = lambda z: F0-z
_sd = [(73, 3.74), (68, 4.5), (62, 5.15), (55, 5.88), (46, 6.67), (34, 7.64), (24, 8.2)]; _wl = [(73, 1.27), (68, 1.93), (62, 2.71), (55, 3.65), (46, 4.82), (34, 6.39), (24, 7.52), (17, 8.1), (12, 8.43), (4, 8.68), (-4, 8.83), (-12, 8.82), (-20, 8.74), (-28, 8.6), (-36, 8.35), (-42, 8.1), (-48, 7.65), (-56, 6.6), (-63, 5.2), (-70, 3.5), (-74.5, 2.1), (-77.6, .6)]
L, STATIONS, STERN = KL.lines(LOA, 17.7, T0, F0-ZBK, .93, [(0, 14.05), (6, 13.85), (14, 13.72), (F0-ZBK, 13.7), (LOA, 13.7)], [(0, 9.4), (F0-ZBK, 9.6), (120, 9.7), (LOA, 9.8)] and [(0, 13.68), (142, 13.68), (145, 13.5), (152, 12.0), (155.6, 11.36), (LOA, 11.3)], f0=F0, rows=dict(
    wl=[(3.6, 0), (6, .3), (9, .75)]+[(f_(z), w) for z, w in _wl], fore=[(0, .16), (1, .8), (3, 1.55), (6, 2.4), (9.5, 3.2)]+[(f_(z), w) for z, w in _sd]+[(170, 8.6)],
    side=[(50, 8.2), (f_(17), 8.55), (f_(8), 8.85), (f_(-4), 9.0), (f_(-20), 9.0), (f_(-28), 8.92), (f_(-36), 8.65), (f_(-48), 8.2), (f_(-56), 7.5), (f_(-63), 6.6), (f_(-70), 5.45), (f_(-74.5), 4.3), (f_(-77.6), 2.9), (f_(-79), 1.7), (LOA, .55)],
    keel=[(7, 1.55), (7.9, .8), (9.3, .32), (11.7, .05), (14, 0), (144.5, 0), (148, .6), (152, 1.95), (156, 3.55), (159, 4.75), (161, 5.27)]))
K_ = Deck(L, None); ME = K_.ME; fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb; MY = L.main_y; FY = L.upper_y
def UPY(z): return FY(z) if z >= ZB else MY(z)
def U_(x, z): return K_.MD(x, z)

# ---- her flight deck, as the ryujo's makers ask for it --------------------------------------------------------------------------------------
FD = 11.85; FDY = table([(-90.4, 9.55), (-90, 9.67), (-79, 11.4), (-74, 11.68), (-70, FD), (90.4, FD)]); ZA, ZF = -90.2, 90.2
ES = EP = table([(-90.4, 7.4), (-72, 9.6), (-66, 10.2), (46, 10.2), (55.5, 6.95), (90.4, 4.85)])
def E(sg, z): return ES(z)
LIFTS = [(4.45, 25.2, 34.8), (7.2, -49.6, -38.4)]; KN = [-79, -74, -72, -70, -66, 46, 55.5]; U = lambda z: FDY(z)-.45
HF, HB = 57.0, -71.0                                                                     # her hangars' ends
G2 = -13.2; G3 = -26.6                                                                # the bay her after guns stand in
XA = table([(-71, 5.0), (-64, 6.35), (-56, 7.3), (-48, 7.95), (-40, 8.35), (-26, 8.4)])
def XW(z, v=9): return XA(z) if z < G3 else 4.89
GAL = lambda z: 9.65
TUB = {1: [38.6, -53.5, -68.0], -1: [40.4, -53.5, -68.0]}; TY = 10.2; TR = 1.5
def tubx(z): return ES(z)+1.45
G1, GA = (3.68, 60.9), (7.05, -19.9)
KINDS = {**oc.KINDS, 'aa25d': jn.KINDS['aa25d']}; SEATS = []; LAMPS = []; NIGHT = table([(0, 0)]) if False else None
for sg, s in ((-1, 'S'), (1, 'P')): SEATS += [('g140s', f'Gun_{s}1', sg*G1[0], U_(G1[0], G1[1])+.02, G1[1], sg*.55), ('g140s', f'Gun_{s}2', sg*GA[0], U_(GA[0], GA[1])+.02, GA[1], sg*pi/2)]
for sg, s in ((1, 'P'), (-1, 'S')): SEATS += [('aa25d', f'Twin25_{s}{i+1}', sg*tubx(z), TY+.03, z, sg*pi/2) for i, z in enumerate(TUB[sg])]
SHEET = {'main': ['g140s'], 'piece': 'main', 'names': ['S1', 'S2', 'P1', 'P2'], 'aa': [('aa25d', '25 mm Type 96 twin', 25, .25, 3000, 'aa25d', (-.175, 1.396), ['Her six Type 96 25 mm twins, in their tubs at the edges of her flight deck: a pair', 'abreast her forward lift, and two pairs aft.'])]}
FIT = dict(seed=94, dense=1.2, bridges=('Bridge',))
VIEWS = {'port': ((205, 13, 0), (0, 5, 0), 47), 'stbd': ((-205, 13, 0), (0, 5, 0), 47), 'bow': ((-46, 22, 132), (0, 5, 44), 34), 'bowp': ((22, 9, 112), (0, 8, 72), 44), 'quarter': ((56, 20, -132), (0, 5, -44), 32), 'stern': ((15, 9, -112), (0, 7, -78), 44), 'bridge': ((17, 11, 82), (2, 9.6, 58), 40), 'bridges': ((-25, 13, 64), (-6, 9.5, 48), 46), 'wing': ((24, 12, 54), (6, 9.5, 42), 48), 'funnels': ((-26, 14, 30), (-6, 9, 14), 50), 'funnela': ((-24, 9.5, -2), (-6, 9, 12), 46), 'boats': ((26, 12, 26), (6, 8.6, 10), 50), 'gun2': ((22, 11, -6), (6, 9, -20), 46), 'walls': ((-26, 11, -24), (-8, 9, -44), 48), 'tubs': ((25, 13, -44), (9, 9.5, -60), 44), 'edge': ((-24, 17, 58), (-8, 11, 36), 46), 'under': ((26, -9, -104), (0, -2, -66), 34), 'top': ((0, 210, 0), (0, 0, .01), 48)}


def _r(*fns, **new):
    """makers of the Ryūjō's file, on this ship's lines and numbers"""
    t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ryujo.py')).read()
    for f in fns:
        s = re.search(r'^def '+f+r'\(.*?(?=^\S|\Z)', t, re.S | re.M).group(0)
        for a, b in new.get(f, ()): assert a in s, (f, a); s = s.replace(a, b)
        exec(compile(s, 'ryujo.py for hosho: '+f, 'exec'), globals())


def leg_at(sg, z, r=0): return -28 < z < G2 or -14 < z < HF                             # her posts and girders amidships are drawn apart
_r('flight_deck', 'deck_edges', deck_edges=[("run_(ZA+2, 53, 2.6)", "run_(ZA+2, 86, 2.6)"), ("(-78, -71, -64.8, -56.6, -44, -36, -29.6, -21.2, 47.6)", "(-60.5, -46.8, -34, -9.8, 1.6, 13, 24.6, 47.6, 58)"), ("f0, f1 = -88.4, -70.4", "f0, f1 = -87.6, -73.0"), ("z = -84.2; x = E(sg, z); w = 4.0", "z = -76.6; x = E(sg, z); w = 4.0"), ("(sg*(8.0), 11.2, -82.4)", "(sg*5.2, 8.6, -72.6)"), ("((ZF, 1, .5), (ZA, -1, .7))", "((ZF, 1, .3), (ZA, -1, .4))")])
_r('duct', 'smooth')


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K)
    K_.screws(K, [(3.6/FT, fr(-42.0), hf(-3.3), 3.36/FT, fr(-71.3), hf(-2.65), [(fr(-69.6), 1.2/FT, 3.4/FT), (fr(-58.0), 2.2/FT, 4.2/FT)], 6.4)])
    rudder(K, [(-4.6, -70.2), (-3.2, -69.4), (-1.6, -68.9), (-.5, -69.0)], [(-4.6, -74.4), (-2.6, -74.9), (-.5, -74.8)], .5); K.lathe([(.34, -1.6), (.34, .3)], 0, 0, -71.4, 'y', 20, 'hull'); bilge_keel(K, L, -30, 30, y=lambda z: -5.0+.6*(z/30)**2, d=.7)


def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F); HL = L.half; F.tube([(0, h-T0, F0-L.stem(h/FT)+.02) for h in (4.6, 5.8, 7.1, 8.4, 9.8, 11.2, 12.4, 13.4, 14.0)], .07, 8, 'hull'); zc = F0-L.stem((6.3+T0)/FT)+.1; F.lathe([(.5, 0), (.5, .05), (.4, .09), (.16, .12), (0, .13)], 0, 6.3, zc, 'z', 32, 'brass'); [F.beam((.2*math.cos(a), 6.3+.2*math.sin(a), zc+.11), (.45*math.cos(a), 6.3+.45*math.sin(a), zc+.07), .075, .03, 'brass') for a in [2*pi*i/16 for i in range(16)]]
    low = table([(-79, 4.1), (-73, 4.2), (-68, 5.2), (-62, 6.4), (-56, 6.75), (80, 6.75), (85, 6.6)])
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), UPY(z)+.012, z) for z in run_(84.6, ZB+.05, 1.4)], .055, 6, 'grey'); F.tube([(sg*(HL(z, MY(z))+.012), MY(z)+.012, z) for z in run_(ZB-.02, -76.4, 1.2)+[-77.4, -78.4, -79.1]], .055, 6, 'grey')
        strake(F, sg, 84, -78, low, .07, 1.6, 0, 'grey', HL); strake(F, sg, 80, -74, lambda z: 1.3, .024, 2.6, 0, 'grey', HL); strake(F, sg, 80, -75, lambda z: 2.9, .02, 2.6, 0, 'grey', HL); strake(F, sg, 82, -76, lambda z: min(4.5, low(z)-.6), .02, 2.6, 0, 'grey', HL)
        for z in run_(79, -76, 4.1): F.tube([(sg*HL(z, v), v, z) for v in run_(1.4, UPY(z)-.1, .8)], .015, 4, 'grey')
        for i in range(70):
            z = 78-2.2*i
            if i % 9 != 6 and z > -76: sc(F, sg, z, low(z)-1.0, .15, HL)
            if i % 7 not in (2, 5) and z > -70: sc(F, sg, z-1.0, 2.2, .15, HL)
        for z, w, h in ((40, .45, 1.9), (30, .9, 2.0), (16.6, .5, 1.7), (3.2, .9, 2.0), (-9, .45, 1.8), (-24, 1.1, 2.0), (-38, .5, 1.8)):
            v0, v1 = .2, h; X = lambda e, v: HL(z+e, v); R = [[(sg*(X(e, v)+o), v, z+e) for e in (-w/2, 0, w/2)] for v, o in ((v0, .02), (v0+.35, .08), (v1-.1, .08), (v1, .02))]; F.add([p for r in R for p in r], [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3)[::-1 if sg > 0 else 1] for i in range(3) for j in range(2)], 'dark'); F.tube([R[0][0], R[1][0], R[2][0], R[2][2], R[1][2], R[0][2]], .03, 5, 'grey')
        for z in (66, 36.6, 8.4, -30, -62): [F.tube([(sg*(HL(z, a)-.02), a, z-.19), (sg*(HL(z, a)+.12), a, z-.19), (sg*(HL(z, a)+.12), a, z+.19), (sg*(HL(z, a)-.02), a, z+.19)], .016, 4, 'rail') for a in run_(1.0, UPY(z)-.3, .36)]
        for z in (52.0, 27.4, 10.6, -5, -16, -33.5, -44, -57): F.tube([(sg*(HL(z, 5.6)-.05), 5.9, z), (sg*(HL(z, 5)+.09), 5.6, z), (sg*(HL(z, 2)+.09), 2.0, z), (sg*(HL(z, 1.2)+.09), 1.2, z)], .05, 6, 'grey')
        q_ = [(sg*(HL(z, 4.4)+.24), 4.4, z) for z in run_(48, 35, 1.7)]; F.tube(q_, .11, 10, 'wood'); [F.box(.46, .12, .2, q_[k][0]-sg*.13, 4.25, q_[k][2], .02, 'grey') for k in (1, len(q_)//2, -2)]
        z0, z1 = -21.4, -13.6; x = sg*(HL(z0, 6)+.55); F.stairs((x, 6.0, z0), (x, 6.5, z1), .8); [F.beam((sg*(HL(z0, 6)-.1), 5.9, e), (x+sg*.44, 5.98, e), .09, .12, 'grey') for e in (z0+.6, (z0+z1)/2, z1-.6)]; F.box(1.0, .08, 1.3, x, 6.6, z1+.85, .02, 'grey')
        # her paravanes hung on her side abreast her forward opening; the guards over her screws; a stern anchor
        with F.at(T(sg*(HL(39.5, 5.6)+.55), 5.7, 39.5)): F.lathe([(0, -1.75), (.1, -1.7), (.26, -1.2), (.33, -.4), (.33, .5), (.25, 1.2), (.1, 1.7), (0, 1.78)], 0, 0, 0, 'z', 20, 'grey'); F.box(.06, 1.7, .5, sg*.1, 0, .6, .02, 'grey'); [F.lathe([(0, -.24), (.1, -.2), (.1, .2), (0, .24)], sg*.1, q*.88, .6, 'z', 10, 'grey') for q in (-1, 1)]; F.box(.6, .05, .4, 0, 0, -1.35, .015, 'grey'); [F.box(.5, .1, .1, -sg*.3, .1, z, .02, 'grey') for z in (-.7, 1.0)]
        for z in (-70.2, -72.6): F.tube([(sg*(HL(z+e, .9)+o), .9, z+e) for e, o in ((-.95, 0), (-.85, .4), (.85, .4), (.95, 0))], .06, 7, 'grey')
        F.push(on(sg, -75.4, 4.6, HL)); F.cube(.12, 1.3, .14, 0, .1, .16, 'dark'); F.beam((-.55, -.3, .18), (0, -.62, .18), .16, .12, 'dark'); F.beam((.55, -.3, .18), (0, -.62, .18), .16, .12, 'dark'); [F.beam((e*.55, -.32, .18), (e*.62, -.05, .2), .2, .06, 'dark') for e in (-1, 1)]; F.ring(.14, .03, 0, .86, .16, 'z', 12, 5, 'dark'); F.pop()


# ---- the walls under her flight deck -----------------------------------------------------------------------------------------------------------
def wall_(B, o, y0, y1, **k): walled(B, o, y0, y1, lip_=False, top='grey', **k)


def houses(out):
    A = P('Hangar_Walls'); A.crease = 32; out.append(A); top = lambda z: U(z)+.02
    def side_(o, y0, y1, scut=(), drs=(), louv=(), every=1.3, laps=()):                    # both sides of a wall, plated, with what stands on it
        for s in (1, -1):
            q = [(s*x, z) for x, z in o]; q = q if s > 0 else q[::-1]; A.wall(q, y0, y1, .05, 'grey'); L_ = Line(q); lo = (lambda t: y0(*L_.at(t))) if callable(y0) else (lambda t: y0); hi = (lambda t: y1(*L_.at(t))) if callable(y1) else (lambda t: y1); g = lambda t: t if s > 0 else L_.L-t
            for t in run_(.6, L_.L-.3, every): x, z = L_.at(g(t)); m = L_.frame(g(t), 0, .02); A.tube([tuple(m @ Vector((0, v, 0))) for v in (lo(g(t))+.02, hi(g(t))-.05)], .014, 4, 'grey')
            for v in laps: A.tube([tuple(L_.frame(g(t), v, .02) @ Vector((0, 0, 0))) for t in run_(.05, L_.L-.05, 1.2)], .02, 4, 'grey')
            for v, ts in scut:
                for t in ts: A.push(L_.frame(g(t), v, .03)); A.port(0, 0, 0, 'z+', .15); A.pop()
            for t in drs: A.push(L_.frame(g(t), lo(g(t))+.08, .03)); A.door(0, 0, 0, 'z+', .7, 1.55); A.pop()
            for t, v, w, h in louv: A.push(L_.frame(g(t), v, .04)); louvre(A, w, h); A.pop()
    side_([(4.89, G3), (4.89, 14), (4.89, HF)], lambda x, z: U_(abs(x), z)-.04, lambda x, z: top(z), ((8.95, run_(16.4, 81, 2.7)), (10.45, run_(17.6, 80, 3.9))), (15.2, 27.4, 39.0, 52.6, 60.4, 76.8), ((22.0, 9.4, .9, .6), (33.6, 9.4, .9, .6), (46.0, 9.4, .9, .6), (57.0, 9.4, .9, .6)), 1.5, (9.6,))
    a = [(XA(z), z) for z in (-71, -67.5, -64, -60, -56, -52, -48, -44, -40, -35, -30, G3)]; side_(a, lambda x, z: U_(abs(x), z)-.04, lambda x, z: top(z), ((8.6, [t for t in run_(1.2, 44, 2.3) if t > 14]), (10.4, run_(2.2, 44, 3.1))), (13.0, 24.4, 35.2), ((18.8, 9.4, .9, .6), (30.2, 9.4, .9, .6), (40.6, 9.4, .9, .6)), 1.45, (9.55, 8.1))
    for z, w, d in ((G3, XA(G3), 1), (HB, XA(HB), -1)): V = [(-w, U_(w, z)-.04, z), (w, U_(w, z)-.04, z), (w, top(z), z), (-w, top(z), z)]; A.add(V, [(0, 1, 2, 3)[::d]], 'grey'); A.add([(x, y, q-d*.06) for x, y, q in V], [(0, 1, 2, 3)[::-d]], 'grey')
    z = HB-.02
    for s in (1, -1):
        for x, k in ((1.4, 0), (3.6, 1)): A.push(T(s*x, U_(x, z)+.06, z) @ RY(pi)); (A.door(0, 0, 0, 'z+', .72, 1.6) if k else louvre(A, .1, .1)) if k else None; A.pop(); A.push(T(s*x, U_(x, z)+3.6, z) @ RY(pi)); A.port(0, 0, 0, 'z+', .17); A.pop()
        for x in (.9, 2.5, 4.2): A.tube([(s*x, U_(x, z), z-.02), (s*x, top(z), z-.02)], .02, 4, 'grey')
        A.rungs(s*4.75, U_(4.7, z)+.2, top(z)-.1, z, 'z-', .4, .33, .1); raft(A, s*2.5, 7.9, z-.1, pi, 1.3, 1.1); reel_(A, s*4.2, U_(4.2, z-1.0), z-.7, 0, .32, .5)
        with A.at(T(s*6.7, U_(6.7, G3)+.06, G3+.02)): A.door(0, 0, 0, 'z+', .7, 1.55)
        with A.at(T(s*5.5, 9.4, G3+.02)): louvre(A, .7, .5)
    A.box(3.4, 1.4, .2, 0, 8.8, z-.05, .04, 'grey'); [A.cube(3.1, .06, .08, 0, 8.25+.14*k, z-.17, 'dark') for k in range(9)]                                     # the after hangar's air trunk
    # deck posts and girders amidships: the plate webs that carry her deck's overhang, a post at every fourth on her side
    C = P('Deck_Posts'); C.crease = 34; out.append(C)
    for s in (1, -1):
        for i, z in enumerate(run_(G2-.1, HF-1.0, 3.2)):
            e = ES(z)-.15; u = U(z); C.front([(s*4.85, u), (s*e, u), (s*e, u-.26), (s*(lerp(4.9, e, .45)), u-.42), (s*4.85, u-1.05)][::s], .06, z, mat='grey')
        for z in (45.2, 33.0, 21.4, 10.4, .4, -10.6): x = L.half(z, 7.4)-.32; C.beam((s*x, U_(x, z)-.02, z), (s*x, U(z), z), .26, .26, 'grey'); C.box(.5, .06, .5, s*x, U_(x, z)+.03, z, .01, 'grey'); C.front([(s*(x-.1), U(z)), (s*(x-1.0), U(z)), (s*(x-.1), U(z)-.9)][::-s], .05, z, mat='grey')
        for z in (-15.0, -24.6): C.front([(s*4.85, U(z)), (s*(ES(z)-.15), U(z)), (s*(ES(z)-.15), U(z)-.26), (s*7.0, U(z)-.5), (s*4.85, U(z)-1.2)][::s], .06, z, mat='grey')


def trusses(out):
    """What carries her deck past her hangars: posts and raking struts in pairs over her forecastle with cross girders, two great struts from her stem; the lattice over her stern."""
    A = P('Trusses'); A.crease = 34; out.append(A); Z = (78.4, 74.3, 70.2, 66.2); u = U(70)
    for z in run_(HF+1.2, ZF-.5, 1.65): e = ES(z)-.2; A.slab(-e, e, u-.42, u+.02, z-.03, z+.03, 'grey'); A.slab(-e, e, u-.47, u-.42, z-.11, z+.11, 'grey')
    for x in (-4.2, -1.5, 1.5, 4.2): q_ = run_(HF, ZF-.6, 2.0); [A.beam((x, u-.2, a), (x, u-.2, b), .06, .4, 'grey') for a, b in zip(q_, q_[1:])]
    for s in (1, -1):
        for i, z in enumerate(Z):
            x = min(ES(z)-.5, L.half(z, 7.4)-.55); v = U_(x, z); A.lathe([(.36, 0), (.36, .05), (.2, .1), (.17, .16), (.17, u-.45-v)], s*x, v, z, 'y', 16, 'grey'); A.box(.6, .1, .6, s*x, u-.5, z, .02, 'grey'); A.front([(s*(x-.12), u-.45), (s*(x-1.3), u-.45), (s*(x-.12), u-1.5)][::-s], .05, z, mat='grey')
            zn = Z[i+1] if i < 3 else 62.6; xn = min(ES(zn)-.5, L.half(zn, 7.4)-.55); A.beam((s*xn, U_(xn, zn)+.1, zn+.3) if i < 3 else (s*xn, U_(xn, zn)+.05, zn+1.2), (s*x, u-.5, z-.3), .16, .2, 'grey')
        x = .55; A.beam((s*.3, FY(83.6)+.1, 84.0), (s*2.6, u-.3, 89.2), .24, .26, 'grey'); A.beam((s*1.7, U_(1.7, 81.4)+.05, 81.4), (s*2.9, u-.35, 85.8), .2, .22, 'grey'); xx = 2.0; A.lathe([(.32, 0), (.32, .05), (.17, .12), (.17, u-.45-FY(81))], s*xx, U_(xx, 80.9), 80.9, 'y', 16, 'grey')
    for z in Z: x = min(ES(z)-.5, L.half(z, 7.4)-.55); A.beam((-x, u-.62, z), (x, u-.62, z), .16, .3, 'grey')
    # over her stern
    zs = (-77.4, -78.6); w = 3.3
    for s in (1, -1):
        a, b = (s*w, U_(w, -77.2), -77.2), (s*w, U(-86.6)-.1, -86.6); A.beam(a, b, .26, .28, 'grey'); p1 = (s*w, U_(w, -76.8), -76.8); A.beam(p1, (s*w, U(-76.8), -76.8), .24, .26, 'grey'); q = lambda t: tuple(Vector(a).lerp(Vector(b), t)); A.beam((s*w, U(-81.4)-.1, -81.4), q(.45), .15, .15, 'grey'); A.beam(p1[:1]+(U(-76.8)-.4, -76.8), q(.45), .13, .13, 'grey'); A.beam((s*w, U(-84)-.1, -84.2), q(.45), .12, .12, 'grey')
        x = 4.7; A.beam((s*x, U_(x, -73.6), -73.6), (s*x, U(-73.6), -73.6), .24, .24, 'grey'); A.beam((s*x, U_(x, -73.6)+.1, -73.9), (s*(w+.2), U(-76.8)-.2, -76.6), .12, .12, 'grey')
    for t, r in ((.0, .13), (.45, .15), (.98, .16)): a = Vector((w, U_(w, -77.2)+.4, -77.4)).lerp(Vector((w, U(-86.6)-.2, -86.5)), t); A.beam((-a.x, a.y, a.z), tuple(a), r, r, 'grey')
    a = [Vector((s*w, U_(w, -77.2), -77.2)).lerp(Vector((s*w, U(-86.6), -86.6)), t) for s, t in ((1, .02), (-1, .46), (1, .95))]; [A.beam(tuple(p), tuple(q), .1, .1, 'grey') for p, q in zip(a, a[1:])]; [A.beam((-p.x, p.y, p.z), (-q.x, q.y, q.z), .1, .1, 'grey') for p, q in zip(a, a[1:])]
    A.beam((-4.7, U(-73.6)-.55, -73.6), (4.7, U(-73.6)-.55, -73.6), .14, .3, 'grey')
    # the wire cage under her deck's after lip that an aeroplane's hook was tried against
    for z in run_(HB-1.0, ZA+3.2, -1.5) if False else (): pass


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------------
WY = 9.5; WX = table([(33.4, 8.9), (35, 9.15), (44, 9.0), (50, 8.35), (56.5, 7.2), (58.6, 6.6)])
def bridge(out):
    """Her bridge under the fore end of her deck: the front of her forward house, her wheelhouse's band of windows across it; wings out either side from its corners, glazed at their heads, that run aft as open galleries on brackets to her fore 25 mm."""
    B = P('Bridge'); B.crease = 32; out.append(B); top = U(57)+.02; z = HF
    # the front wall, and the bow of the wheelhouse out of it
    fr_ = [(4.89, z), (0, z)]; w = whole(fr_); B.wall(w, lambda x, q: U_(abs(x), q)-.04, WY-.1, .05); f = [(4.89, 55.2), (4.89, 57.6), (3.9, 58.5), (1.6, 58.95)]; o = whole(f); fl = mirror([(6.4, 55.4), (6.55, 58.2), (4.3, 59.35), (1.7, 59.8)]) if False else mirror(f); B.prism(fl, WY-.12, WY, 'grey'); L_ = Line(o); SILL, h = 10.22, .82
    B.wall(o, WY-.1, SILL, .05); B.wall(o, SILL+h, top, .05); framed(B, L_, SILL, h, .56, mull=.075, visor=.16, wipe=2, deep=.05); plated_(B, outset(o, .012), WY-.08, SILL-.05, .9); [B.tube([(x, v, q) for x, q in outset(o, .02)], .026, 5, 'grey') for v in (SILL-.03, SILL+h+.03, WY-.08)]
    [knee(B, (s*x, z), (s*x, z+(1.4 if x < 2.5 else 1.0)), WY-.12, .6, .045, True, .1) for s in (1, -1) for x in (.8, 2.4, 4.0)] if False else [B.side([(z, WY-.12), (z+(1.7 if x < 2 else 1.3), WY-.12), (z+(1.7 if x < 2 else 1.3), WY-.26), (z, WY-.95)], .05, s*x, mat='grey') for s in (1, -1) for x in (.7, 2.2, 3.8)]
    for s in (1, -1):
        with B.at(T(s*1.15, U_(1.1, z)+.06, z+.03)): B.door(0, 0, 0, 'z+', .72, 1.55)
        for x in (2.3, 3.5): B.port(s*x, 8.75, z+.03, 'z+', .16)
        with B.at(T(s*4.25, 8.7, z+.04)): louvre(B, .7, .5)
        B.locker(s*3.0, U_(3, z), z+.35, 1.1, .5, .6, 0, 'grey')
        # her wing: a floor on brackets, a flared skirt of plate from her side up to it where it is boarded in, the wheelhouse's side glass, a screen round, instruments
        Zs = run_(33.6, 58.2, 1.6); e = [(s*WX(q), q) for q in Zs]; i_ = [(s*4.86, q) for q in Zs]; V = [(x, WY, q) for x, q in i_+e]; n = len(Zs); Q = [(k, k+1, n+k+1, n+k) for k in range(n-1)]; B.add(V, [q_[::1 if s > 0 else -1] for q_ in Q], 'deck'); B.add([(x, y-.09, q) for x, y, q in V], [q_[::-1 if s > 0 else 1] for q_ in Q], 'grey')
        a = [(4.9, 58.2)]+[(WX(q), q) for q in Zs[::-1]]; a = [(s*x, q) for x, q in a]; a = a if s < 0 else a[::-1]; screen(B, a, WY-.09, WY+1.05, .85); B.tube([(x, WY-.05, q) for x, q in a], .04, 6, 'grey')
        G = []
        for q in run_(44.0, 57.0, 1.3): lo = ME(q)-.04; G.append([(s*lo, FY(q)-.03, q), (s*(lerp(lo, WX(q), .82)), WY-.55, q), (s*(WX(q)-.02), WY-.1, q)])
        m = len(G); V = [p for g in G for p in g]; FF = [(3*k+j, 3*k+j+1, 3*k+j+4, 3*k+j+3) for k in range(m-1) for j in (0, 1)]; B.add(V, [q_[::-1 if s > 0 else 1] for q_ in FF], 'grey'); B.add([(x-s*.05, y, q) for x, y, q in V], [q_[::1 if s > 0 else -1] for q_ in FF], 'grey'); [B.tube([(x+s*.01, y, q) for x, y, q in g], .02, 4, 'grey') for g in G]; [B.tube([(g[j][0]+s*.01, g[j][1], g[j][2]) for g in G], .026, 4, 'grey') for j in (0, 1)]
        for q, d in ((57.0, 1), (44.0, -1)): g = G[-1] if d > 0 else G[0]; V = [(s*4.86, U_(4.86, q)-.04, q), g[0], g[1], g[2], (s*4.86, WY-.1, q)]; B.add(V, [(0, 1, 2, 3, 4)[::d*s]], 'grey'); B.add([(x, y, z_-d*.05) for x, y, z_ in V], [(0, 1, 2, 3, 4)[::-d*s]], 'grey')
        with B.at(T(s*5.45, U_(5.4, 57)+.07, 57.03)): B.door(0, 0, 0, 'z+', .7, 1.45)
        with B.at(T(s*5.9, U_(5.9, 44)+.07, 43.97) @ RY(pi)): B.door(0, 0, 0, 'z+', .7, 1.45)
        for q in run_(45.4, 56, 2.2): x, xx = lerp(ME(q), WX(q), .45), 0; B.push(T(s*x, 8.35, q) @ RY(s*pi/2) @ RX(-.0)); B.port(0, 0, .16, 'z+', .15); B.pop()
        for q in run_(34.4, 43.4, 1.8): knee(B, (s*4.86, q), (s*(WX(q)-.05), q), WY-.09, .95, .05, True, .13)
        for q, r in ((56.6, .9), (54.4, 1.5), (52.6, 1.6), (47.8, 1.6), (42.4, 1.6)): big_glasses(B, s*(WX(q)-.5), WY, q, s*r, .12)
        voicepipes(B, s*(WX(55.4)-.35), WY, 55.4, s*pi/2, 3, 1.05); pelorus(B, s*(WX(51)-.9), WY, 51.0); B.locker(s*5.2, WY, 50.2, 1.4, .55, .5, s*pi/2, 'grey'); B.locker(s*5.2, WY, 47.4, 1.0, .55, .5, s*pi/2, 'grey'); flagbag(B, s*5.35, WY, 53.2, 1.2); lamp60(B, s*(WX(49.2)-.7), WY, 49.4, s*1.2) if False else None; q = 45.4 if s > 0 else 46.2; B.lathe([(.55, 0), (.55, .06), (.42, .1), (.4, .5), (.5, .55), (.5, .6), (0, .6)], s*(WX(q)-.8), WY, q, 'y', 26, 'grey'); LAMPS.append(('sl_jpn60', s*(WX(q)-.8), WY+.6, q, s)); rf15(B, s*(WX(40.6 if s < 0 else 42)-1.0), WY+.0, 36.4, s*1.57, 1.5)
        raft(B, s*(WX(44)+.12), WY+.5, 44.4, s*pi/2, 1.1, 1.0); B.box(.08, .34, .6, s*(WX(57)+.1), WY+.66, 56.6, .02, 'grey'); B.lathe([(.13, 0), (.13, .05), (0, .06)], s*(WX(57)+.14), WY+.66, 56.6, 'x' if s > 0 else '-x', 12, 'red' if s > 0 else 'dark')
        for q in (51.6, 38.2): ladder(B, (s*5.5, WY, q-.9), (s*5.5, U(q)-.02, q+.2), .54); 
        for q in (56.0, 50.0, 44.6, 36.0): B.push(T(s*4.92, WY+.05, q) @ RY(s*pi/2)); B.door(0, 0, 0, 'z+', .66, 1.45); B.pop()
        [B.port(s*4.92, WY+1.1, q, 'x+' if s > 0 else 'x-', .16) for q in (54.2, 52.8, 48.4, 46.4, 41.6, 39.4)]


def galleries(out):
    """The tubs of her 25 mm under her deck's edge, each on a cone, a strut from her side under the after ones; the gallery along her after hangar and its brackets, its ladders."""
    A = P('Galleries'); A.crease = 34; out.append(A); X = lambda s: 'x+' if s > 0 else 'x-'
    for s in (1, -1):
        for z in TUB[s]:
            x = tubx(z); v = TY; w = XW(z) if z < 0 else 4.9; cup(A, s, x, v, z, TR, 1.25, max(w, x-3.4)); gap = .62; q = [(s*(x+TR*math.cos(a)), z+TR*math.sin(a)) for a in [lerp(-pi+gap, pi-gap, i/24) for i in range(25)]]; q = q if s > 0 else q[::-1]; screen(A, q, v-.05, v+1.02, .9)
            for a in (-1.9, 1.9): A.locker(s*(x+(TR-.2)*math.cos(a)), v+.04, z+(TR-.2)*math.sin(a), .6, .5, .26, math.atan2(-s*math.cos(a), -math.sin(a)), 'grey')
            g = [(s*(x-TR+.12), z-1.1), (s*(w+.02), z-1.3), (s*(w+.02), z+1.3), (s*(x-TR+.12), z+1.1)]; A.prism(g if s > 0 else g[::-1], v-.12, v, 'grey'); lines_on(A, [(s*(w+.1), z-1.25), (s*(x-TR+.2), z-1.08)][::s], v, h=.95, every=1.0); lines_on(A, [(s*(w+.1), z+1.25), (s*(x-TR+.2), z+1.08)][::s], v, h=.95, every=1.0)
            [A.front([(s*(w), v-.12), (s*(x-.4), v-.12), (s*(x-.4), v-.3), (s*w, v-1.5)][::s], .06, z+e, mat='grey') for e in (-1.05, 1.05)]
            if z < 0: a, b = Vector((s*(L.half(z, 5.4)-.05), 5.2, z)), Vector((s*(x+.1), v-1.1, z)); A.beam(tuple(a), tuple(b), .34, .42, 'grey'); A.box(.12, .9, .9, a.x, a.y, a.z, .03, 'grey')
            ladder(A, (s*(x-TR-.35), v, z-1.6) if False else (s*(w+.5), v, z-1.0), (s*(w+.5), U(z)-.02, z-.3), .5) if w < ES(z)-.9 else A.rungs(s*(w+.01), v+.2, U(z), z-.4, X(s), .4, .33, .1)
        z0, z1 = -45.6, -29.4; Zs = run_(z0, z1, 1.6); Y = 9.6; xo = ES(-40)+.55; e = [(xo-.7*max(0, (z0+1.6-z)/1.6)-.7*max(0, (z-z1+1.6)/1.6), z) for z in Zs]; n = len(Zs); V = [(s*(XA(z)-.03), Y, z) for z in Zs]+[(s*x, Y, z) for x, z in e]; Q = [(k, k+1, n+k+1, n+k) for k in range(n-1)]; A.add(V, [q[::1 if s > 0 else -1] for q in Q], 'deck'); A.add([(x, y-.09, z) for x, y, z in V], [q[::-1 if s > 0 else 1] for q in Q], 'grey')
        o = [(XA(z0), z0)]+e+[(XA(z1), z1)]; o = [(s*x, z) for x, z in o]; o = o if s > 0 else o[::-1]; screen(A, o, Y-.5, Y+1.05, .85); [A.tube([(x, Y+v, z) for x, z in outset(o, .02)], .03, 5, 'grey') for v in (-.5, 0)]
        for z in Zs[1:-1]: knee(A, (s*(XA(z)-.02), z), (s*(xo-.2), z), Y-.09, .8, .05, True, .12)
        for z in (-43.4, -36.6, -31.4): big_glasses(A, s*(xo-.45), Y, z, s*1.57, .12)
        for z in (-41.2, -33.6): sight95(A, s*(xo-.75), Y, z, s*pi/2); voicepipes(A, s*(xo-.3), Y, z+1.1, s*pi/2, 2, 1.05)
        for z in (-38.8, -30.6): ladder(A, (s*(XA(z)+.45), Y, z-.9), (s*(XA(z)+.45), U(z)-.02, z+.1), .5)
        q = -44.4; A.lathe([(.55, 0), (.55, .06), (.42, .1), (.4, .3), (.5, .35), (.5, .4), (0, .4)], s*(xo-.7), Y, q, 'y', 26, 'grey') if s < 0 else None
        # the lamps' and sheaves' boxes slung at her deck's edge amidships
        for z in (46.6, 28.4, 17.6, 6.2, -4.4, -11.6): x = ES(z); A.box(.9, .62, 1.1, s*(x+.45), U(z)-.12, z, .05, 'grey'); A.beam((s*(x-.8), U(z)-.3, z), (s*(x+.1), U(z)-.3, z), .1, .14, 'grey'); A.lathe([(.07, .18), (.07, .5), (.26, .52), (.26, .62), (0, .64)], s*(x+.45), U(z), z, 'y', 14, 'grey'); A.cube(.7, .1, .16, s*(x+.45), U(z)+.68-.1, z, 'dark')


def funnels(out):
    """Her three funnels, to starboard, let down flat: each a trunk up out of the deck by her hangar's wall, a bend, the pipe lying aft along her side with its cage over the mouth, on a cradle; lockers under."""
    for i, z0 in enumerate((36.4, 25.4, 14.4)):
        A = P(f'Funnel_{i+1}'); A.crease = 40; out.append(A); s = -1; x = 7.15; v = U_(x, z0); y = 10.0; a = 1.28
        path = smooth([(s*6.5, v+.3, z0, 1.0), (s*6.55, 8.5, z0-.05, 1.0), (s*6.75, 9.55, z0-.7, 1.0), (s*7.0, y, z0-2.1, 1.0), (s*x, y, z0-4.4, 1.0), (s*(x+.05), y, z0-7.0, 1.0), (s*(x+.1), y, z0-8.4, 1.0)], 4); R = duct2(path, a, a); n = len(R[0]); A.loft(R, 'grey', caps=False)
        for k in range(2, len(R)-2, 3): c = Vector(path[k][:3]); A.tube([tuple(Vector(q)+(Vector(q)-c).normalized()*.02) for q in R[k]], .035, 5, 'grey', closed=True)
        for j in range(0, n, 5): A.tube([tuple(Vector(R[k][j])+(Vector(R[k][j])-Vector(path[k][:3])).normalized()*.01) for k in range(1, len(R)-2)], .015, 4, 'grey')
        # the arched casing its foot stands in, the wall trunk behind
        q = [(4.9, v-.02), (8.05, v-.02), (8.05, 9.0)]+[(6.6+1.45*math.cos(t), 9.0+1.35*math.sin(t)) for t in [pi*k/12 for k in range(1, 7)]]+[(4.9, 10.35)]; A.front([(s*p, h) for p, h in q][::s], 2.5, z0+1.1, mat='grey'); [A.tube([(s*p, h, z0+1.1+d) for p, h in q[1:]], .03, 5, 'grey') for d in (-1.26, 0, 1.26)]; X = 'x-'
        A.door(s*8.07, v+.08, z0+.6, X, .7, 1.5); [A.rungs(s*8.07, v+.3, 9.0, z0+1.75, X, .36, .33, .1)]; A.push(T(s*6.5, 8.6, z0+2.37)); louvre(A, 1.4, .8); A.pop()
        # the mouth: a lip, a cage of bars standing off it
        zc = z0-8.4; rg = lambda z, k: [(s*(x+.1)+a*k*math.cos(t), y+a*k*math.sin(t), z) for t in [2*pi*j/36 for j in range(36)]]; A.loft([rg(zc+.7, 1.0), rg(zc+.62, 1.08), rg(zc-.02, 1.09), rg(zc-.1, 1.03), rg(zc-.1, .95), rg(zc+.9, .93)][::-1], 'black', caps=False); A.add(rg(zc+.9, .93), [tuple(range(36)), tuple(range(36))[::-1]], 'black'); cg = lambda k, d: [(s*(x+.1)+a*k*math.cos(t), y+a*k*math.sin(t), zc-d) for t in [2*pi*j/36 for j in range(36)]]
        for k, d in ((1.12, .5), (1.12, 1.0), (.98, 1.25)): A.tube(cg(k, d), .035, 5, 'grey', closed=True)
        for j in range(0, 36, 3): A.tube([cg(1.09, .0)[j], cg(1.12, .5)[j], cg(1.12, 1.0)[j], cg(.98, 1.25)[j]], .028, 5, 'grey')
        for t in (-.55, 0, .55): h = (1-t*t)**.5*a*.98; A.rod((s*(x+.1)+t*a, y-h, zc-1.25), (s*(x+.1)+t*a, y+h, zc-1.25), .028, 5, 'grey')
        for z in (z0-3.4, z0-6.6):                                                       # its cradles
            A.front([(s*(x-1.0), U_(6, z)-.02), (s*(x+1.0), U_(8, z)-.02), (s*(x+1.2), y-.6)]+[(s*(x+.03)+a*1.0*math.cos(t), y+a*1.0*math.sin(t)) for t in [-pi/2+s*-1*0+u for u in (.95, .6, .3, 0, -.3, -.6, -.95)]][::1]+[(s*(x-1.2), y-.6)], .1, z, mat='grey') if False else [A.beam((s*(x+e*1.0), U_(x+e, z)-.02, z), (s*(x+e*1.08), y-.7, z), .16, .18, 'grey') for e in (-1, 1)]; A.beam((s*(x-1.0), 8.35, z), (s*(x+1.0), 8.35, z), .12, .16, 'grey'); A.tube([(s*x+a*1.03*math.cos(t), y+a*1.03*math.sin(t), z) for t in [pi+pi*k/14 for k in range(15)]], .07, 6, 'grey')
        A.locker(s*6.9, U_(6.9, z0-5), z0-5.0, 1.5, 1.0, .8, s*pi/2, 'grey'); A.locker(s*7.1, U_(7, z0-2.2), z0-2.3, 1.1, .85, .8, s*pi/2, 'grey'); reel_(A, s*7.9, U_(7.9, z0-8.0), z0-7.9, 0, .32, .5); steam(A, [(s*5.35, v+.1, z0-1.2), (s*5.35, 9.9, z0-1.2), (s*5.35, 10.3, z0-1.8), (s*5.35, 10.3, z0-6.4)], .1, .1, 1.4); [A.rod((s*x, y+a, z0-6.0), (s*(ES(20)-.3), U(20), z0-6.0+d), .02, 5, 'grey') for d in (-1, 1)]


def duct2(path, a, b, n=36):
    """Rings of a round pipe along a path that starts straight up."""
    Pt = [Vector(q[:3]) for q in path]; m = len(Pt); R = []; ref = Vector((1, 0, 0))
    for i in range(m): t = (Pt[min(m-1, i+1)]-Pt[max(0, i-1)]).normalized(); s = (ref-t*ref.dot(t)).normalized(); u = t.cross(s); R.append([tuple(Pt[i]+s*a*math.cos(q)+u*b*math.sin(q)) for q in [2*pi*j/n for j in range(n)]])
    return R


def boats(out):
    B = P('Boats'); out.append(B); A = P('Boat_Gear'); out.append(A)
    for s, z, l, m in ((1, 27.6, 8.6, 0), (1, 18.0, 8.6, 0), (1, 6.6, 11.2, 1), (1, -5.6, 11.4, 1), (-1, -6.2, 11.4, 1)):
        x = 6.75; v = U_(x, z)+.62; (fn.motor_boat(B, s*x, v, z, 0, l, 2.7, 1.4) if m else fn.open_boat(B, s*x, v, z, l, 2.2, .9, 0)); xb = L.half(z, 7.3)-.3
        for e in (-.27, .27): A.beam((s*(x-1.1), v-.1, z+e*l), (s*(x+1.1), v-.1, z+e*l), .18, .5, 'wood'); [A.box(.12, .5, .3, s*(x+q*.75), v+.15, z+e*l, .02, 'wood') for q in (-1, 1)]
        for e in (-.42, .42):                                                       # swan-necked davits, their falls, the griping spar and straps
            zz = z+e*l; a = [(s*xb, U_(xb, zz), zz), (s*xb, 9.3, zz), (s*(xb-.1), 10.0, zz-e*.5), (s*(xb-.6), 10.55, zz-e*1.2), (s*(xb-1.3), 10.75, zz-e*2.0)]; A.tube(a, .085, 10, 'grey'); A.lathe([(.22, 0), (.22, .3), (.13, .42)], s*xb, U_(xb, zz), zz, 'y', 14, 'grey'); p = a[-1]; [A.rod((p[0]+q, p[1]-.05, p[2]), (p[0]+q, v+1.35, zz-e*1.2), .012, 4, 'rail') for q in (-.05, .05)]; fn.block(A, p[0], p[1]-.25, p[2], .1); fn.block(A, p[0], v+1.5, zz-e*1.2, .09)
        A.tube([(s*(xb-.05), 9.35, z-.42*l), (s*(xb-.05), 9.35, z+.42*l)], .06, 8, 'wood') if not m else None
        for d in (-1, 1): A.tube([(s*xb, 9.6, z-d*.42*l), (s*(x+1.15), v+.8, z), (s*(x+.6), v+.1, z+d*1.2)], .025, 5, 'canvas')
    for s in (1, -1):                                                              # aft, cutters slung under her deck's edge abreast her hangar's end
        z = -60.8; x = 8.35; v = 8.35; fn.open_boat(B, s*x, v, z, 8.0, 2.0, .85, 0); [A.tube([(s*(XA(z+e)-.05), 9.6, z+e), (s*(x-.1), 10.6, z+e), (s*(x+.05), 10.5, z+e)], .08, 9, 'grey') for e in (-2.7, 2.7)]; [A.rod((s*(x+q), 10.5, z+e), (s*(x+q), v+.95, z+e), .014, 4, 'rail') for e in (-2.7, 2.7) for q in (-.05, .05)]; [A.beam((s*(XA(z+e)-.05), v-.05, z+e), (s*(x+.5), v-.05, z+e), .12, .16, 'grey') for e in (-2.2, 2.2)]; [A.rod((s*(XA(z+e)-.03), v-1.0, z+e), (s*(x+.3), v-.1, z+e), .05, 7, 'grey') for e in (-2.2, 2.2)]


def decks(out):
    """Her weather decks: cables, capstans and bitts over her forecastle; rails, reels and lockers along her waist and the walks beside her after hangar; the winches and lamps of her quarterdeck."""
    F = P('Weather_Deck_Gear'); out.append(F); D_ = Dress(L, ZB, 84.4, -78.6)
    H = D_.head(out, 77.2, 4.8, 71.8, size=.74)
    for s in (1, -1):
        o = [(ME(z)-.12, z) for z in run_(57.6, 83.8, 1.6)]; lines_on(F, side(o, s), lambda x, z: U_(abs(x), z)-.01, h=1.0, every=1.6)
        o = [(L.half(z, 7.4)-.12, z) for z in run_(-56, 43.6, 1.9)]; lines_on(F, side(o, s), lambda x, z: U_(abs(x), z)-.01, h=1.0, every=1.8); o = [(L.half(z, MY(z))-.12, z) for z in [-78.6, -77.6, -76, -74, -71.5, -69, -66.5, -64, -61.5, -59, -56]]; lines_on(F, side(o, s), lambda x, z: U_(abs(x), z)-.01, h=1.0, every=1.4)
        for z in (76.0, 63.6, 43.0, -12.4, -27.8, -52.0, -72.4): bitt(F, s*(L.half(z, UPY(z)-.1)-.55), U_(L.half(z, UPY(z)-.1)-.55, z), z, 0, .12, .46, .66)
        for z in (80.4, 58.4, 42.0, -14.0, -57.0, -74.8): chock(F, s*(L.half(z, UPY(z)-.1)-.16), UPY(z), z, 0, .8) if False else None
        for x, z, r, hh in ((3.4, 70.8, .26, .8), (1.2, 66.4, .26, .8), (3.2, 64.4, .24, .75), (6.6, -15.0, .26, .8), (5.9, -24.0, .26, .8), (6.0, 40.8, .24, .75), (2.6, -73.4, .24, .75)): mushroom(F, s*x, U_(x, z), z, r, hh)
        reel_(F, s*2.4, U_(2.4, 65.0), 65.0, 0, .34, .54); reel_(F, s*5.8, U_(5.8, -16.4), -16.4, s*pi/2, .32, .5); F.locker(s*5.35, U_(5.3, -21.8), -21.8, 1.4, .7, .8, s*pi/2, 'grey'); F.locker(s*5.35, U_(5.3, -18.4), -18.4, 1.2, .7, .7, s*pi/2, 'grey'); F.locker(s*2.0, U_(2, 58.2), 60.4, 1.0, .6, .7, pi/2, 'grey'); F.locker(s*5.35, U_(5.3, 41.6), 41.8, 1.2, .7, .7, s*pi/2, 'grey')
        for x, z in (G1, GA): v = U_(x, z); F.lathe([(1.5, v-.15), (1.5, v), (1.42, v+.02), (0, v+.02)], s*x, 0, z, 'y', 44, 'grey')
        # floats lashed in a rack outside her rail abreast her after guns
        z = -9.6 if False else -16.6; 
        for k in range(10): zz = -24.6+k*.34; x = L.half(zz, 6.9)+.32; F.box(.5, .9, .1, s*x, 6.75, zz, .03, 'wood')
        [F.beam((s*(L.half(zz, 6.3)-.03), 6.25, zz), (s*(L.half(zz, 6.3)+.65), 6.25, zz), .07, .1, 'grey') for zz in (-24.8, -23.0, -21.3)]
        F.tube([(s*4.1, U_(4.1, -75.2), -75.2), (s*4.1, U_(4.1, -75.2)+2.2, -75.2), (s*4.35, U_(4, -75.2)+2.8, -75.2), (s*5.0, U_(4, -75.2)+3.0, -75.2)], .08, 9, 'grey'); fn.block(F, s*4.95, U_(4, -75.2)+2.75, -75.2, .1)
    z = -74.8; v = U_(0, z); F.lathe([(.62, -.03), (.62, .06), (.48, .11), (.35, .24), (.31, .6), (.36, .8), (.48, .9), (.48, 1.0), (0, 1.08)], 0, v, z, 'y', 28, 'grey'); hatch(F, 0, U_(0, -72.6), -72.6, .9, 1.2); hatch(F, 0, U_(0, 66.0), 66.0, .9, 1.2); hatch(F, 0, U_(0, 61.6), 61.4, .85, 1.1)
    b = U_(0, 84.0); [mushroom(F, s*1.6, U_(1.6, -76.4), -76.4, .22, .7) for s in (1, -1)]


def wireless(out):
    """Her wireless masts, two a side, let down level out over the water from trunnions at her deck's edge, as they lay while she flew."""
    M = P('Wireless_Masts'); out.append(M)
    for s in (1, -1):
        for z in (52.0 if s > 0 else 49.0, -8.6):
            x0 = ES(z)+.15; y = U(z)-.55; w = 11.4; M.box(.9, .5, .9, s*(x0-.1), y+.05, z, .04, 'grey'); M.lathe([(.2, -.55), (.2, .55), (0, .55)], s*x0, y, z, 'z', 14, 'grey'); N = 9; q = lambda t: (s*(x0+w*t), y+.05*w*t*.6, z)
            for d in (-.24, .24): M.tube([(p[0], p[1], p[2]+d*(1-.6*t)) for t in (0, 1) for p in (q(t),)], .05, 7, 'grey')
            M.tube([(p[0], p[1]+.42*(1-.6*t), p[2]) for t in (0, 1) for p in (q(t),)], .05, 7, 'grey')
            for i in range(N):
                a, b = i/N, (i+1)/N; k = lambda t: 1-.6*t; A_, B_ = q(a), q(b); [M.rod((A_[0], A_[1], A_[2]+d*k(a)), (B_[0], B_[1]+.42*k(b), B_[2]), .016, 4, 'grey') for d in (-.24, .24)]; M.rod((A_[0], A_[1], A_[2]-.24*k(a)), (B_[0], B_[1], B_[2]+.24*k(b)), .016, 4, 'grey')
            e = q(1); M.tube([e, (e[0]+s*2.6, e[1]+.12, e[2])], .035, 6, 'grey'); [M.rod(q(.7), (s*(ES(z)+.05), FDY(z)-.2, z+d), .014, 4, 'rail') for d in (-3.2, 3.2)]; M.beam((e[0], e[1], e[2]-1.6), (e[0], e[1], e[2]+1.6), .06, .06, 'grey')
        M.tube([(s*(ES(52)+11.0), U(52)-.1, 50.6), (s*(ES(20)+11.2), U(20)-1.0, 21.0), (s*(ES(-8)+11.0), U(-8)-.1, -8.4)], .011, 4, 'rail')


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck'); LAMPS.clear()
    for f in (underwater, on_side, houses, trusses, flight_deck, deck_edges, bridge, galleries, funnels, boats, decks, wireless): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'g140s': 34})
