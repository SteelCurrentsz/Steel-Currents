"""Steel Currents: Naval Battles. The carrier Akagi as Nagumo flew his flag in her, from Pearl Harbor to
Midway: a battlecruiser's hull carried up two hangars high to one long flight deck that dips toward her
stern, her island out over her port side in its padding of rolled hammocks and rope, her great funnel
turned out and down over the water to starboard with a small upright one behind it, six 20 cm in
casemates on her quarters, six 12 cm twins on broad sponsons, fourteen 25 mm twins at her deck's edge.

Off the photographs taken of her: from the air to starboard and from abeam to port in 1939, where her
decks, her pillars, her funnel and her sponsons can be measured against her length; from ahead in the
Indian Ocean in April 1942, her whole flight deck and its edges; her island from ahead and from her
deck, with men by it to go by; and her port guns from their own platform. Her sizes, her lifts and what
guns she had are as published. Her lines are in akagi_lines.py. Metres: x to port, z ahead of her
middle, y over her waterline. The game lays her flight deck's planking, her lifts and her hangar's
insides itself."""
import os, random, re
from ijn import *
from hullform import FT
from akagi_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import ijn as jn
from marine import windows
from usn_battleship import side
from usn_cruiser import raft_flat
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; UPY = L.upper_y; ZB = L.zb


def _lift(name, *fns):
    """The small makers another ship's file already has, on these lines."""
    t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name+'.py')).read()
    for f in fns: m = re.search(r'^def '+f+r'\(.*?(?=^\S|\Z)', t, re.S | re.M); exec(compile(m.group(0), name+'.py: '+f, 'exec'), globals())


# ---- her flight deck: how high it runs, how broad to port and to starboard; her sides under it ------------------------------------------------
FD = 21.0
FDY = table([(-127, 18.66), (-118, 19.15), (-100, 20.05), (-85, 20.6), (-60, 20.9), (-10, FD), (125, FD)])
ES = table([(-126.5, 12.9), (-98, 13.6), (50, 13.75), (73, 12.4), (95, 11.3), (115, 10.3), (124, 9.8)]); EP = table([(-126.5, 13.0), (-98, 14.9), (-50, 16.6), (50, 16.7), (63, 15.6), (83, 13.4), (96, 11.6), (113, 10.2), (124, 9.8)])
def E(sg, z): return (EP if sg > 0 else ES)(z)
ZA, ZF = -126.5, 124.0
LIFTS = [(8.0, 52.7, 64.5), (6.5, -1.9, 9.9), (4.9, -72.9, -60.1)]                       # half-breadth, from and to
KN = [-118, -100, -98, -85, -60, -50, -10, 50, 63, 73, 83, 95, 96, 113, 115]                # where an edge or her sheer turns
U = lambda z: FDY(z)-.45                                                            # the underside of her deck's plating
GAL = lambda z: FDY(z)-1.95                                                       # the walk along her deck
HF, HB = 109.4, -98.0                                                                # her hangars' fore and after walls
INS = table([(84, .02), (89, 1.0), (98, 1.35), (110, 1.35)]); XT = table([(-98, 11.0), (-88, 11.8), (-75, 12.6), (-60, 13.05), (20, 13.1), (50, 12.9), (70, 12.2), (84, 11.2), (95, 10.2), (110, 8.7)])
def XF(z): return L.half(z, UPY(z))-INS(z)
def XW(z, v):
    """Her hangar's side: flush with her hull at its foot, leaning out to where it carries her deck."""
    u = UPY(z); t = max(0, min(1, (v-u)/(17.0-u))); return lerp(XF(z), XT(z), t*t*(3-2*t)*.4+t*.6)
XH = lambda z, v: L.half(z, v) if v <= UPY(z) else XW(z, v)                          # her hull, and the side over it

HAG = {1: [(17.5, 73.5), (18.6, 32.0), (18.6, 2.0)], -1: [(15.6, 76.0), (16.2, 62.0), (16.35, 49.0)]}; HY, HR = 14.2, 3.7
A25 = {1: [57.0, 50.5, 44.0, -49.0, -57.5, -68.0, -77.0], -1: [19.0, 12.5, 6.0, -49.0, -57.5, -68.0, -77.0]}; TR = 1.5
C20 = [-74.0, -82.0, -90.0]; CY = 5.22
SIGHT = {1: [63.4, -40.5], -1: [-1.2, -40.5]}                                             # the light guns' sights in tubs of their own
LAMPED = [(1, -11.5), (-1, 87.5)]                                                    # the searchlights in the edge of her deck
MASTS = {1: [-32.0, -84.6], -1: [-26.0, -84.6]}
def CX(z): return L.half(z, 6.6)+.16                                                # where her 20 cm stand, clear of her side
def tubx(sg, z): return E(sg, z)+1.42
def GO(sg, z):
    """How far out the walk goes: narrow where the 12 cm must swing under it and where the small funnel comes up."""
    d = min([abs(z-b) for _, b in HAG[sg]]+([max(0, abs(z-26.0)-.9)] if sg < 0 else [max(0, abs(z-21)-1.6)])); return E(sg, z)+lerp(.5, 1.3, max(0, min(1, (d-4.0)/1.0)))
KINDS = jn.KINDS; SEATS = []; LAMPS = []
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(C20): SEATS.append(('c20', f'Casemate_{s}{i+1}', sg*CX(z), CY, z, sg*pi/2))
    for i, (x, z) in enumerate(HAG[sg]): SEATS.append(('h120t', f'High_{s}{i+1}', sg*x, HY+.05, z, sg*pi/2))
    for i, z in enumerate(A25[sg]): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*tubx(sg, z), GAL(z)+.13, z, sg*1.57))
SHEET = {'main': ['c20'], 'piece': 'main', 'sec': ['h120t'], 'names': ['CP1', 'CP2', 'CP3', 'CS1', 'CS2', 'CS3'], 'aa': [
    ('aa25d', '25 mm Type 96 twin', 25, .24, 3000, 'aa25d', (-.17, 1.4), ['Her fourteen Type 96 25 mm twins: four a side along the edge of her flight deck aft, three', 'to port ahead of her island and three to starboard abaft her funnel.'])]}
FIT = dict(seed=61, dense=1.25, bridges=('Island', 'Compass_Bridge', 'Island_Top'))
XI = 14.85; BR = FD+.034                                                             # the middle line of her island; its deck
VIEWS = {'bow': ((-72, 34, 178), (0, 9, 62), 32), 'bowp': ((82, 34, 172), (0, 9, 60), 32), 'quarter': ((-88, 34, -190), (0, 8, -62), 32), 'quarterp': ((88, 34, -190), (0, 8, -62), 32), 'port': ((300, 18, 0), (0, 10, 0), 46), 'stbd': ((-300, 18, 0), (0, 10, 0), 46), 'top': ((0, 318, 0), (0, 0, .01), 44),
         'island': ((-6, 30, 46), (XI, 25, 20), 38), 'islandp': ((40, 28, 42), (XI, 24, 21), 38), 'islanda': ((2, 32, 0), (XI, 25, 20), 38), 'bridge': ((6, 30, 38), (XI, 27, 23), 34), 'islandtop': ((6, 40, 32), (XI, 30, 21), 34), 'funnel': ((-46, 22, 62), (-15, 14, 34), 40), 'funnela': ((-44, 14, 6), (-15, 14, 32), 40),
         'guns': ((-40, 24, 92), (-14, 15, 62), 40), 'gunsp': ((46, 22, 50), (15, 15, 30), 40), 'side': ((52, 14, -6), (13, 12, -26), 44), 'sides': ((-52, 14, -6), (-13, 12, -26), 44), 'case': ((-40, 10, -104), (-11, 7, -80), 40), 'fcsl': ((22, 17, 146), (0, 10, 112), 42), 'fcsla': ((0, 13, 152), (0, 12, 110), 40),
         'stern': ((34, 17, -166), (0, 9, -108), 38), 'sterns': ((-42, 12, -146), (0, 10, -108), 38), 'under': ((40, -16, -146), (0, -4, -100), 34), 'ahead': ((0, 34, 230), (0, 14, 40), 22), 'edge': ((-40, 32, -40), (-13, 19, -62), 40)}
_lift('bearn', 'on', 'sc', 'dr', 'run_', 'strake', 'arch', 'ladder', 'fuze_box', 'plating'); _lift('nagato', 'one_anchor')


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=32); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    LAMPS.clear()
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'h120t': 34})


# ---- below her waterline -----------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(7.2, -76.0, -5.3, 7.7, -104.0, -5.0, ((-102.0, 4.2, 7.6), (-91.0, 5.6, 7.8)), 6.5), q(3.9, -86.0, -6.4, 3.9, -111.5, -6.0, ((-109.5, 1.6, 4.2), (-99.0, 2.6, 4.6)), 7.0)])
    for sg in (1, -1):                                                              # her two rudders, side by side under the run of her stern
        with K.at(T(sg*1.75, 0, 0)): rudder(K, [(-7.9, -115.0), (-5.4, -114.7), (-3.0, -114.6), (-1.2, -114.7)], [(-7.9, -120.4), (-4.6, -121.4), (-1.2, -121.5)], .62); K.lathe([(.44, -2.4), (.44, .4)], 0, 0, -116.6, 'y', 20, 'hull')
    bilge_keel(K, L, -48, 46, y=lambda z: -7.35+.8*(z/48)**2, d=.95)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------
TRUNKS = [(31, .5, 2.2), (24, 1.2, 2.4), (15, .45, 2.0), (7, .9, 2.3), (-6, .45, 1.9), (-15, 1.4, 2.6), (-27, .5, 2.2), (-38, 1.6, 2.5), (-47, .5, 2.1), (52, .45, 2.0)]
def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F); HL = L.half
    F.tube([(0, h-T0, F0-L.stem(h/FT)+.02) for h in (5.7, 7.2, 8.7, 10.2, 11.8, 13.4, 15.0, 16.4, 17.3)], .1, 8, 'hull')
    zc = F0-L.stem((7.35+T0)/FT)+.1; F.lathe([(.62, 0), (.62, .05), (.5, .09), (.2, .12), (0, .13)], 0, 7.35, zc, 'z', 32, 'brass'); [F.beam((.24*math.cos(a), 7.35+.24*math.sin(a), zc+.11), (.56*math.cos(a), 7.35+.56*math.sin(a), zc+.07), .09, .03, 'brass') for a in [2*pi*i/16 for i in range(16)]]                          # the crest on her stem
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), UPY(z)+.012, z) for z in run_(129.8, HB, 1.6)], .06, 6, 'grey'); F.tube([(sg*(ME(z)+.012), UPY(z)+.012, z) for z in run_(HB, ZB, 1.2)], .06, 6, 'grey'); F.tube([(sg*(HL(z, 5.4)+.012), 5.412, z) for z in run_(ZB, -126.8, .8)], .06, 6, 'grey')
        S = lambda z0, z1, v, r, st=3, o=.0: strake(F, sg, z0, z1, v, r, st, o, 'grey', HL)
        S(118, -118, lambda z: 2.35, .035); S(121, -119, lambda z: 5.4, .026); S(124, -120, lambda z: UPY(z)-1.1, .02); S(76, -60, lambda z: 3.7, .045, 3, .02)                       # the laps of her plating, the head of her blister
        for z in run_(116, -118, 4.6): F.tube([(sg*HL(z, v), v, z) for v in run_(2.6, UPY(z)-.1, 1.0)], .018, 4, 'grey')
        for i in range(96):                                                      # two rows of scuttles down her hull
            z = 119-2.5*i
            if i % 9 != 6 and all(abs(z-c) > 3.0 for c in C20) and z > -120: sc(F, sg, z, UPY(z)-1.75, .16, HL)
            if i % 7 != 3 and z > -119 and not -99.5 < z-1.1 < -64.5: sc(F, sg, z-1.1, 4.25, .15, HL)
        for z, w, h in TRUNKS:                                                     # the discharges of her pumps and condensers: flat trunks up her side, dark round their mouths
            v0, v1 = .2, h; X = lambda e, v: HL(z+e, v); R = [[(sg*(X(e, v)+o), v, z+e) for e in (-w/2, 0, w/2)] for v, o in ((v0, .02), (v0+.35, .085), (v1-.1, .085), (v1, .02))]
            F.add([p for r in R for p in r], [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3)[::-1 if sg > 0 else 1] for i in range(3) for j in range(2)], 'dark'); F.tube([R[0][0], R[1][0], R[2][0], R[2][2], R[1][2], R[0][2]], .035, 5, 'grey')
        for z in (100.6, 41.2, -20.4, -56.0, -106.0): [F.tube([(sg*(HL(z, a)-.02), a, z-.2), (sg*(HL(z, a)+.12), a, z-.2), (sg*(HL(z, a)+.12), a, z+.2), (sg*(HL(z, a)-.02), a, z+.2)], .016, 4, 'rail') for a in run_(1.4, UPY(z)-.3, .38)]
        for z in (92, 72, 56, 36, 10, -12, -34, -52, -62.6, -101): F.tube([(sg*(HL(z, 7.6)-.05), 7.6, z), (sg*(HL(z, 7.5)+.1), 7.5, z), (sg*(HL(z, 5)+.1), 5.0, z), (sg*(HL(z, 2.9)+.1), 2.9, z)], .055, 6, 'grey')
        for z in (104, 78, 46, 18, -10, -36, -62, -110): F.push(on(sg, z, 5.0, HL)); F.box(.26, .5, .16, 0, 0, .03, .04, 'grey'); F.cube(.13, .15, .06, -.05, 0, .11, 'dark'); F.pop()                  # mooring staples
        one_anchor(F, sg, 113.6, 6.1, 1.35)
        q_ = [(sg*(HL(z, 7.3)+.26), 7.3, z) for z in run_(64, 47, 1.7)]; F.tube(q_, .13, 10, 'wood'); [F.box(.5, .12, .2, q_[k][0]-sg*.14, 7.13, q_[k][2], .02, 'grey') for k in (1, len(q_)//2, -2)]; [F.lathe([(.17, -.1), (.17, .1), (0, .1)], *q_[k], 'z', 12, 'grey') for k in (0, -1)]          # a boat boom along her side
        for z0, z1 in ((-44.4, -35.8), (30.8, 39.4) if sg > 0 else (4.0, 12.6)):                                   # her accommodation ladders, triced up
            x = sg*(HL(z0, 6)+.55); F.stairs((x, 6.0, z0), (x, 6.7, z1), .84); [F.beam((sg*(HL(z0, 6)-.1), 5.88, e), (x+sg*.46, 5.98, e), .09, .12, 'grey') for e in (z0+.6, (z0+z1)/2, z1-.6)]; F.box(1.05, .08, 1.4, x, 6.86, z1+.9, .02, 'grey')
        for z, v in ((-104.6, 3.4), (-112.0, 3.6)): F.push(on(sg, z, v, HL)); F.box(.8, .5, .3, 0, 0, .1, .04, 'grey'); F.cube(.6, .3, .02, 0, 0, .26, 'black'); F.pop()
        for z in (-106.4, -109.6): F.tube([(sg*(HL(z+e, 1.7)+o), 1.7, z+e) for e, o in ((-1.0, 0), (-.9, .5), (.9, .5), (1.0, 0))], .07, 7, 'grey')                                # guards over her screws
    z = F0-.25; F.lathe([(.36, 0), (.36, .5), (.2, .56), (.2, 0)], 0, 8.75, z-.1, 'z', 18, 'grey')


# ---- the casemates on her quarters ---------------------------------------------------------------------------------------------------------------
CZ0, CZ1 = -98.6, -65.4                                                               # the long sponson they stand in, from end to end
def shelf(z):
    """How far it stands out from her side."""
    a = max(0, min(1, (z-CZ0)/4.6)); b = max(0, min(1, (CZ1-z)/4.6)); k = min(a, b); return 1.74*k*k*(3-2*k)


def casemates(out):
    A = P('Casemates'); A.crease = 40; out.append(A); B = P('Casemate_Gear'); out.append(B); YT = CY+2.8; zs = run_(CZ0, CZ1, 1.05); HL = L.half; Xo = lambda z: HL(z, 6.6)+shelf(z)
    def X(z, y, k):
        """From her side at that height (k 0) out to the shelf's edge (k 1); at its ends it lies in her side."""
        w = XH(z, y); e = shelf(z)/1.74; return w-.03*(1-e)+e*k*(HL(z, 6.6)+1.74-w)
    rnd = lambda t: math.sin(t*pi/2)
    for sg in (1, -1):
        # the shelf under them: its floor, its lip, her side faired out to it like a blister; and the roof, carried back up into her hangar's wall
        def sheet(prof, mat='grey', flip=False):
            """Plates between lines along her: each of `prof` gives (x, y) at a place."""
            n = len(prof); V = [(sg*x, y, z) for z in zs for x, y in [f(z) for f in prof]]; F = [(i*n+k, i*n+k+1, (i+1)*n+k+1, (i+1)*n+k) for i in range(len(zs)-1) for k in range(n-1)]; A.add(V, [q[::-1] if (sg > 0) == flip else q for q in F], mat)
        low = [(lambda z, t=t: (X(z, lerp(3.3, CY-.34, t), rnd(t)**1.15), lerp(3.3, CY-.34, t))) for t in [i/7 for i in range(8)]]
        sheet(low+[lambda z: (X(z, CY-.3, 1.03), CY-.3), lambda z: (X(z, CY-.06, 1.03), CY-.06), lambda z: (X(z, CY, 1), CY)]); sheet([lambda z: (X(z, CY, 1), CY), lambda z: (HL(z, CY)-.06, CY)], 'deck')
        sheet([lambda z: (HL(z, YT)-.06, YT), lambda z: (X(z, YT, 1), YT)]); top = [(lambda z, t=t: (X(z, lerp(10.6, YT+.34, t), rnd(t)**1.6), lerp(10.6, YT+.34, t))) for t in [1-i/7 for i in range(8)]]
        sheet([lambda z: (X(z, YT, 1), YT), lambda z: (X(z, YT+.06, 1.03), YT+.06), lambda z: (X(z, YT+.3, 1.03), YT+.3)]+top)
        for y in (CY-.18, YT+.18): A.tube([(sg*(X(z, y, 1.03)), y, z) for z in zs[2:-2]], .035, 5, 'grey')
        for z in run_(CZ0+3, CZ1-3, 2.9): A.tube([(sg*(f(z)[0]+.006), f(z)[1], z) for f in low], .018, 4, 'grey'); A.tube([(sg*(f(z)[0]+.006), f(z)[1], z) for f in top], .018, 4, 'grey')
        for z in C20:
            x = CX(z); A.lathe([(2.02, -.02), (2.02, .02), (1.9, .05), (0, .05)], sg*x, CY, z, 'y', 44, 'grey'); A.bolts(30, 1.96, sg*x, CY+.03, z, r=.022)                 # the roller path it turns on, the ring over it
            A.lathe([(1.86, 0), (1.86, -.1), (1.7, -.12), (0, -.12)][::-1], sg*x, YT, z, 'y', 44, 'grey') if False else A.lathe([(0, -.07), (1.84, -.07), (1.9, -.02), (1.9, .02)], sg*x, YT, z, 'y', 44, 'grey')
            for d in (-1, 1): dr(B, sg, z+d*2.75, CY+.1, HL, .72, 1.6)
            B.push(on(sg, z+3.55, CY, HL)); B.locker(0, 0, .28, .9, 1.2, .45, 0, 'grey'); B.pop(); lamp_(B, sg*HL(z-2.75, 7.4), 7.45, z-2.75, sg*pi/2)
            zz = [z+d for d in (-3.2, -2.1)]; [lines_on(B, side([(Xo(e)-.1, e) for e in run_(z+a, z+b, 1.0)], sg), CY, h=.95, every=.6) for a, b in ((-3.0, -2.15), (2.15, 3.0))]
        for z in (-78.0, -86.0):                                                      # the splinter screens between them, a voice pipe and a hose on each
            w0, w1 = HL(z, 6.6)-.05, HL(z, 6.6)+1.05; A.front([(sg*w0, CY-.02), (sg*(w1+.5), CY-.02), (sg*w1, YT+.02), (sg*w0, YT+.02)][::sg], .08, z, mat='grey'); [A.tube([(sg*(w1+.5), CY, z+e), (sg*w1, YT, z+e)], .04, 5, 'grey') for e in (0,)]; hosecoil(B, sg*(w0+.5), 6.4, z+.05, 0); voicepipes(B, sg*(w0+.45), CY, z-.3, pi, 2, 1.2)


# ---- the walls of her hangars ------------------------------------------------------------------------------------------------------------------------
LV = [lambda z: UPY(z)-.04, lambda z: 9.9, lambda z: 11.7, lambda z: 13.5, lambda z: 15.3, lambda z: 17.0, GAL, lambda z: U(z)+.03]
# openings in them: (aft end, fore end, from which level, to which, how deep)
OPEN = {1: [(-29.0, -13.0, 0, 2, 3.0), (-93.0, -89.6, 3, 4, 1.6), (-96.6, -95.0, 3, 4, 1.2), (82.0, 95.0, 1, 2, 1.5)], -1: [(-30.0, -14.0, 0, 2, 3.0), (-93.0, -89.6, 3, 4, 1.6), (-96.6, -95.0, 3, 4, 1.2), (84.0, 95.0, 1, 2, 1.5), (-52.0, -38.0, 1, 2, 1.7)]}
def hangar_walls(out):
    A = P('Hangar_Walls'); A.crease = 40; out.append(A)
    for sg in (1, -1):
        zs = sorted(set(run_(HB, HF, 3.0))|{e for a, b, *_ in OPEN[sg] for e in (a, b)}|{84, 89}); zs = [z for i, z in enumerate(zs) if not i or z-zs[i-1] > .05 or any(z in o[:2] for o in OPEN[sg])]; V = []; n = len(LV)
        for z in zs: V += [(sg*XW(z, f(z)), f(z), z) for f in LV]
        G = []
        for i in range(len(zs)-1):
            c = (zs[i]+zs[i+1])/2
            for j in range(n-1):
                if any(a < c < b and l0 <= j < l1 for a, b, l0, l1, _ in OPEN[sg]): continue
                q = (i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j); G.append(q if sg > 0 else q[::-1])
        A.add(V, G, 'grey')
        for a, b, l0, l1, d in OPEN[sg]:                                             # each with its floor, its head, its ends and its back
            m = (a+b)/2; y0, y1 = LV[l0](m), LV[l1](m); y0 += .04 if not l0 else 0; xo = min(XW(z, y) for z in (a, m, b) for y in (y0, y1)); xi = xo-d; s_ = lambda x0, x1, *r, **k: A.slab(*sorted((sg*x0, sg*x1)), *r, **k)
            q = run_(a, b, 2.0); fl = [(xi, a)]+[(XW(z, y0)-.0, z) for z in q]+[(xi, b)]; hd = [(xi, a)]+[(XW(z, y1)-.0, z) for z in q]+[(xi, b)]
            A.prism(side(fl, sg), y0-.06, y0, 'deck' if d > 2 else 'dark', bottom=False); A.prism(side(hd, sg), y1, y1+.06, 'grey', top=False); s_(xi-.06, xi, y0-.05, y1+.05, a, b, 'grey')
            for z, e in ((a, -.06), (b, .06)): A.front([(sg*xi, y0-.05), (sg*XW(z, y0), y0-.05), (sg*XW(z, y1), y1+.05), (sg*xi, y1+.05)][::sg], .06, z+e/2, mat='grey')
            A.tube([(sg*(XW(z, y)+.01), y, z) for z, y in [(z, y0) for z in q]+[(z, y1) for z in q[::-1]]], .055, 6, 'grey', closed=True)
        # the ends of the walls round the corners
        for h, r in ((GAL, .05),): A.tube([(sg*(XW(z, h(z))+.012), h(z)+.05, z) for z in run_(HB, HF, 3.0)], r, 5, 'grey')
    # her fore wall over her forecastle, her after one over her boats
    for z, d in ((HF, 1), (HB, -1)):
        ys = [f(z) for f in LV]; o = [(XW(z, y), y) for y in ys]; A.front((o+[(-x, y) for x, y in o[::-1]])[::1], .06, z-d*.03, mat='grey')


def busy(sg, z, v, r=.9):
    """Whether something of hers stands on her side there."""
    m = [q for _, b in HAG[sg] for q in ((b-HR-.1, b+HR+.1, HY-2.6, HY+2.8), (b-2.7, b+2.7, HY-6.1, HY-2.6))]+[(a-.4, b+.4, LV[l0](a)-.3, LV[l1](a)+.3) for a, b, l0, l1, _ in OPEN[sg]]+([(15.3, 26.8, 8.6, 21)] if sg > 0 else [(30.0, 43.6, 8.3, 18.6), (23.2, 28.8, 9.6, 21)])+[(CZ0-.2, CZ1+.2, 7.6, 10.7)]; return any(a-r < z < b+r and c-r*.5 < v < d+r*.5 for a, b, c, d in m)


def wall_fittings(out):
    B = P('Wall_Fittings'); B.port_seg = 8; out.append(B); C = P('Vent_Trunks'); out.append(C); rng = random.Random(8)
    def pl(sg, z, v): return on(sg, z, v, XW)
    for sg in (1, -1):
        def lap(v, r, a=HB+.1, b=HF-.1):                                                   # a line along her side, broken where something stands
            run = []
            for z in run_(a, b, 1.5)+[None]:
                y = v(z) if z is not None and callable(v) else v
                if z is None or busy(sg, z, y, .0):
                    if len(run) > 1: B.tube(run, r, 5, 'grey')
                    run = []
                else: run.append((sg*(XW(z, y)+.008), y, z))
        for v, r in ((9.9, .028), (11.7, .045), (13.5, .024), (15.3, .045), (17.0, .03)): lap(v, r)
        lap(lambda z: UPY(z)+.03, .05); lap(12.55, .03); lap(16.1, .035)
        for k, z in enumerate(run_(HB+2.2, HF-2.2, 4.4)):                               # the butts of its plates
            for a, b in ((8.3, 11.6), (11.8, 15.2), (15.4, 18.0)):
                if not any(busy(sg, z, v, .1) for v in (a, (a+b)/2, b)) and b < GAL(z)-.2: B.tube([(sg*XW(z, v), v, z) for v in run_(a, b, 1.1)], .016, 4, 'grey')
        TR_ = [(-86.6, 1.2, 11.0, 15.0), (-70.5, 1.0, 11.0, 16.8), (-62, 1.4, 11.9, 17.6), (-54.5, .9, 8.4, 15.0), (-34.6, 1.3, 8.4, 17.6), (-8.6, 1.1, 8.4, 17.4), (-5.4, .8, 8.4, 14.8), (12.6, 1.2, 8.4, 17.4), (37.6 if sg > 0 else -10.6, 1.0, 8.4, 16.8), (40.6 if sg > 0 else 14.6, .8, 11.9, 17.4), (55.6 if sg > 0 else 55.4, 1.1, 8.4, 17.0), (68.8, 1.0, 8.4, 17.2), (82.6 if sg < 0 else 80.2, .9, 12.0, 17.4), (97.6, 1.1, 10.2, 17.2), (102.8, .9, 9.2, 15.0)]
        for z, w, v0, v1 in TR_:                                                        # the trunks of her hangars' ventilators, up her side, their louvred mouths at the head
            if any(busy(sg, z, v, .2) for v in run_(v0, v1, 1.0)): continue
            d = .34; q = run_(v0, v1, 1.6)
            for e0, e1, o0, o1 in ((-w/2, w/2, d, d), (w/2, w/2, 0, d), (-w/2, -w/2, d, 0)):
                V = [p for v in q for p in ((sg*(XW(z, v)+o0-.02), v, z+e0), (sg*(XW(z, v)+o1-.02), v, z+e1))]; f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(q)-1)]
                C.add(V, [k[::-1] if (sg > 0) == (True) else k for k in f] if (e0, e1) != (-w/2, -w/2) and (e0, e1) != (w/2, w/2) else [k if (sg > 0) == (e0 > 0) else k[::-1] for k in f], 'grey') if False else None
            C.add([(sg*(XW(z, v)+o-.02), v, z+e) for v in q for e, o in ((-w/2, 0), (-w/2, d), (w/2, d), (w/2, 0))], [(4*i+j, 4*i+j+1, 4*i+j+5, 4*i+j+4)[::1 if sg < 0 else -1] for i in range(len(q)-1) for j in range(3)], 'grey')
            for v, t in ((v0, 0), (v1, 1)): V = [(sg*(XW(z, v)+o-.02), v+(.0 if o else (.3 if t else -.3))*0, z+e) for e, o in ((-w/2, 0), (-w/2, d), (w/2, d), (w/2, 0))]; C.add(V, [(0, 1, 2, 3)[::1 if (sg < 0) != (not t) else -1]], 'grey')
            C.push(pl(sg, z, v1-.7)); C.box(w-.16, .9, .06, 0, 0, d, .02, 'grey'); [C.cube(w-.3, .05, .05, 0, -.34+.115*k, d+.05, 'dark') for k in range(7)]; C.pop()
            for v in (lerp(v0, v1, .3), lerp(v0, v1, .62)): C.push(pl(sg, z, v)); C.box(w+.08, .1, .05, 0, 0, d, .012, 'grey'); C.pop()
        n = 0; TK = [(z, w/2+.3, v0, v1) for z, w, v0, v1 in TR_]+[(z+.14, .45, 8, 18) for z in (-60.4, -36.8, 10.4, 45.8 if sg > 0 else -3.4, 99.6)]
        for i, z in enumerate(run_(HB+3.1, HF-2.4, 3.7)):                                      # doors with a grating before them, reels, lockers, rungs, floats lashed on
            for v, h in ((8.25, 1), (11.85, 2), (15.45, 3)):
                k = (i*5+h*3) % 8
                if busy(sg, z, v+.8, 1.0) or any(abs(z-t) < 1.6 for t, *_ in TR_): continue
                if h == 1 and z > 82: continue
                if k not in (1, 7): TK.append((z, 1.35 if k == 2 else .75, v-.1, v+(3.4 if k == 3 else 1.9)))
                if k == 0: dr(B, sg, z, v+.1, XW, .72, 1.6); B.push(pl(sg, z, v)); B.box(1.3, .06, .7, 0, 0, .36, .015, 'dark'); [B.beam((e, -.03, .62), (e, -.6, .02), .05, .06, 'grey') for e in (-.55, .55)]; B.tube([(-.62, 0, .68), (-.62, 1.0, .68), (.62, 1.0, .68), (.62, 0, .68)], .018, 5, 'rail'); B.pop()
                elif k == 2: B.push(pl(sg, z, v+.9)); B.push(RX(pi/2)); raft_flat(B, 0, .16, 0, 1.25, 1.25, .15) if False else raft_flat(B, 0, .18, 0, 2.3, 1.2, .16); B.pop(); [B.beam((e, -.72, 0), (e, -.72, .42), .06, .08, 'grey') for e in (-.7, .7)]; B.pop()
                elif k == 3: [B.tube([(sg*(XW(z, a)-.02), a, z-.2), (sg*(XW(z, a)+.13), a, z-.2), (sg*(XW(z, a)+.13), a, z+.2), (sg*(XW(z, a)-.02), a, z+.2)], .016, 4, 'rail') for a in run_(v+.2, min(v+3.3, GAL(z)-.2), .36)]
                elif k == 4: B.push(pl(sg, z, v+.8)); B.box(1.0, .7, .3, 0, 0, .14, .03, 'grey'); B.cube(.8, .05, .04, 0, .1, .3, 'dark'); [B.lathe([(.05, 0), (0, .05)], e, -.2, .29, 'z', 8, 'dark') for e in (-.3, .3)]; B.pop()
                elif k == 5: B.push(pl(sg, z, v+.95)); jbox(B, 0, 0, 0, 0, .34, .42, .8); B.pop()
                elif k == 6: B.push(pl(sg, z, v+1.0)); valve(B, 0, 0, 0, 0, .15, .6, .9); B.pop()
        rows = ((9.3, 2.6, .16, .4), (10.9, 3.4, .15, 1.7), (12.95, 2.45, .17, .9), (14.6, 2.9, .16, 0.2), (16.45, 2.45, .17, 1.4))
        for v, st, r, o in rows:                                                         # scuttles, by decks, in their broken rows
            for i, z in enumerate(run_(HB+1.5+o, HF-1.6, st)):
                if (i*7+int(v*3)) % 9 < 6 and not busy(sg, z, v, .5) and not any(abs(z-a) < w and v0-.2 < v < v1+.2 for a, w, v0, v1 in TK): sc(B, sg, z, v, r, XW)
        for z in (-60.4, -36.8, 10.4, 45.8 if sg > 0 else -3.4, 99.6):                        # pipes down it
            q = [v for v in run_(8.4, 18.0, .8)]
            if any(busy(sg, z, v, .0) for v in q) or z < -70: continue
            for e in (0, .28): B.tube([(sg*(XW(z, v)+.09), v, z+e) for v in q], .055, 6, 'grey')
            for v in (9.4, 12.2, 15.0, 17.4): B.push(pl(sg, z+.14, v)); B.cube(.56, .07, .16, 0, 0, .06, 'grey'); B.pop()


# ---- her flight deck: its plate (the game takes it up and lays its own over the outline), what carries its ends -----------------------------------
FPIL = [(120.7, 121.8, 3.1, 5.2), (117.3, 116.5, 4.1, 6.0), (113.5, 114.4, 4.9, 6.4)]                    # her bow's pillars: foot, head (z), foot, head (x)
APIL = [(-105.2, 1.9), (-113.8, 1.9), (-119.4, 2.3)]                                               # and her stern's: where, how broad
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); Q = P('Deck_Girders'); out.append(Q)
    def plate(p, y_, mat, inset, grow, upw):
        fs = {ZA, ZF, *KN}
        for _, a, b in LIFTS: fs |= {a-grow, b+grow}
        fs = sorted(fs|set(run_(ZA, ZF, 4.0)))
        for a, b in zip(fs, fs[1:]):
            if b-a < 1e-6: continue
            c = (a+b)/2; hole = next((h for h, u, v in LIFTS if u-grow < c < v+grow), None)
            for lo, hi in ((-1, 1),) if hole is None else ((-1, 'a'), ('b', 1)):
                X = lambda k, z: k*(E(k, z)-inset) if k in (-1, 1) else -(hole+grow) if k == 'a' else hole+grow
                V = [(X(lo, a), y_(a), a), (X(hi, a), y_(a), a), (X(hi, b), y_(b), b), (X(lo, b), y_(b), b)]; p.add(V, [(0, 3, 2, 1)[::-1] if not upw else (0, 3, 2, 1)], mat)
    plate(D_, FDY, 'deck', 0, 0, True); plate(Q, U, 'dark', .25, .7, False)
    # the beams and plate girders one sees from under her, forward and aft
    deep = [a for _, a, *_ in FPIL]+[a for a, _ in APIL]
    for z in sorted(run_(HF+1.2, ZF-.5, 1.75)+run_(ZA+.6, HB-1.4, 1.75)):
        u = U(z); d = .55; a, b = -E(-1, z)+.3, E(1, z)-.3; Q.slab(a, b, u-d, u+.02, z-.03, z+.03, 'grey'); Q.slab(a, b, u-d-.05, u-d, z-.13, z+.13, 'grey')
    for z in deep:
        u = U(z); d = 1.25; a, b = -E(-1, z)+.35, E(1, z)-.35; o = [(a, u), (b, u), (b, u-.45), (lerp(b, 0, .3), u-d), (lerp(a, 0, .3), u-d), (a, u-.45)]; Q.front(o[::-1], .07, z, mat='grey'); Q.tube([(x, y, z) for x, y in o[2:]], .09, 6, 'grey'); [Q.beam((x, u-.05, z), (x, u-d+.05 if abs(x) < 7 else u-.6, z), .05, .3, 'grey') for x in run_(a+1.2, b-1.2, 1.9)]
    for x in (-9.0, -6.0, -3.0, 0, 3.0, 6.0, 9.0):
        for f0, f1 in ((HF, ZF-.4), (ZA+.5, HB)): q_ = run_(f0, f1, 2.0); [Q.beam((x, U(a)-.24, a), (x, U(b)-.24, b), .06, .46, 'grey') for a, b in zip(q_, q_[1:])]
    # knees out from her hangar's sides to her deck's edge
    for sg in (1, -1):
        for z in run_(HB+.8, HF-.6, 2.35):
            if (sg > 0 and 15.6 < z < 26.2) or (sg < 0 and 23.0 < z < 29.0): continue
            w, e, u = XW(z, 18), E(sg, z)-.12, U(z)
            if e-w > .35: Q.front([(sg*(w-.05), u), (sg*e, u), (sg*e, u-.28), (sg*lerp(e, w, .55), u-.28-min(1.0, (e-w)*.3)), (sg*(w-.05), u-.35-min(1.3, (e-w)*.62))][::sg], .07, z, mat='grey')


def deck_edges(out):
    F = P('Deck_Edges'); out.append(F); N = P('Nets'); out.append(N)
    for sg in (1, -1):
        zs = sorted({ZA, ZF, *KN}|set(run_(ZA, ZF, 3.0))); o = [(sg*E(sg, z), z) for z in zs][::-1]; q = o[::-1] if sg > 0 else o
        F.wall(q, lambda x, z: U(z)-.1, lambda x, z: FDY(z)-.004, .06, 'grey'); F.tube([(x+sg*.05, FDY(z)-.09, z) for x, z in o], .075, 6, 'grey'); F.tube([(x+sg*.03, U(z)-.05, z) for x, z in o], .05, 5, 'grey')
        clear = lambda z: not (sg > 0 and 15.4 < z < 28.8) and not (sg < 0 and 22.6 < z < 29.4)
        for z in run_(ZA+2, ZF-2, 2.9):                                                # scuppers, the lamps along her edge
            if clear(z): x = sg*E(sg, z); F.cube(.08, .14, .4, x+sg*.03, FDY(z)-.3, z, 'dark'); F.box(.12, .12, .2, x+sg*.1, FDY(z)-.19, z-1.3, .02, 'grey')
        for z in (-108, -99.4, -92, -84, -73.2, -64.6, -53.4, -45.4, -34.4, -22, 72.4 if sg > 0 else 70.6): x = sg*E(sg, z); F.box(.5, .34, .8, x+sg*.24, U(z)-.06, z, .03, 'grey'); F.lathe([(.26, -.06), (.26, .06), (0, .06)], x+sg*.5, U(z)-.06, z, 'x' if sg > 0 else '-x', 14, 'dark')          # the sheaves of her wires and barriers
        for f0, f1 in ((92.6, 122.6), (-124.6, -100.4)):                                  # the nets at her edge forward and aft, triced out on their stanchions
            q_ = run_(f0, f1, 2.4); A = [(sg*(E(sg, z)+.06), FDY(z)-.3, z) for z in q_]; B = [(sg*(E(sg, z)+1.15), FDY(z)-.1, z) for z in q_]; [N.rod(a, b, .028, 5, 'grey') for a, b in zip(A, B)]; N.tube(B, .022, 5, 'rail'); [N.tube([tuple(lerp(u, w, t) for u, w in zip(a, b)) for a, b in zip(A, B)], .012, 4, 'rail') for t in (.3, .53, .76)]
            for i in range(len(q_)-1): [N.rod(tuple(lerp(u, w, k/5) for u, w in zip(A[i], A[i+1])), tuple(lerp(u, w, k/5) for u, w in zip(B[i], B[i+1])), .007, 3, 'rail') for k in range(1, 5)]
        z = -97.6; x = E(sg, z)                                                         # the frame of lamps an aeroplane is brought down the slope by
        for e, h, m in ((0, 0, 'red'), (-9.0, .0, 'glass')): F.beam((sg*(x-.1), FDY(z+e)-.5, z+e), (sg*(x+3.6), FDY(z+e)-.42, z+e), .09, .12, 'grey'); F.rod((sg*(x+3.2), FDY(z+e)-.46, z+e), (sg*(XW(HB+.2, 16)+.2 if e == 0 else x-.3), FDY(z+e)-2.4, z+e), .04, 6, 'grey'); [F.lathe([(.15, 0), (.15, .2), (.09, .26), (0, .27)], sg*(x+1.4+.7*k), FDY(z+e)-.4, z+e-.16, '-z', 12, 'dark') for k in range(4)]; [F.lathe([(.12, .0), (0, .012)], sg*(x+1.4+.7*k), FDY(z+e)-.4, z+e-.166, '-z', 12, m) for k in range(4)]
    # her ends: a rounded lip across them, the after one turned well down
    for z, d, R_ in ((ZF, 1, .6), (ZA, -1, 1.0)):
        y0 = FDY(z); a, b = -E(-1, z), E(1, z); R = [(y0-R_*(1-math.cos(t)), z+d*R_*.85*math.sin(t)) for t in [pi/2*i/7 for i in range(8)]]; V = [(x, y, q) for y, q in R for x in (a, b)]; n = len(R); FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)]; F.add(V, FF[::1] if d < 0 else [k[::-1] for k in FF], 'grey') if False else F.add(V, [k[::-1] for k in FF] if d < 0 else FF, 'grey')
        F.add([(x, y-.05, q-d*.05) for x, y, q in V], FF if d < 0 else [k[::-1] for k in FF], 'dark'); F.tube([(a, R[-1][0], R[-1][1]), (b, R[-1][0], R[-1][1])], .06, 6, 'grey'); [F.side([(z, y0-.44), (z+d*R_*.72, y0-R_*.7), (z, y0-1.05)], .06, lerp(a+.2, b-.2, i/9), mat='grey') for i in range(10)]
        for x in (a, b): F.tube([(x, y, q) for y, q in R], .04, 5, 'grey'); F.side([(z, y0-1.05)]+[(q, y) for y, q in R[::-1]], .05, x*(1-.03/abs(x)), mat='grey')


# ---- her forecastle, open under the fore end of her flight deck -----------------------------------------------------------------------------------------
def column(p, a, b, w, d, head=1.7, n=10):
    """A plated pillar from a (foot) to b (head), w athwart and d fore and aft, its foot spread, its head swept out into arches fore and aft and athwart."""
    A, B = Vector(a), Vector(b); R = []
    for t, k in ((0, 1.25), (.03, 1.22), (.07, 1.0), (.5, 1.0), (.8, 1.0)): c = A.lerp(B, t); R.append([(c.x+w/2*k*math.copysign(abs(math.cos(q))**.55, math.cos(q)), c.y, c.z+d/2*k*math.copysign(abs(math.sin(q))**.55, math.sin(q))) for q in [2*pi*(i+.5)/20 for i in range(20)]])
    for i in range(1, 7): t = i/6; c = A.lerp(B, lerp(.8, 1, t)); k = 1-math.cos(t*pi/2); R.append([(c.x+(w/2+head*.45*k)*math.copysign(abs(math.cos(q))**.55, math.cos(q)), c.y, c.z+(d/2+head*.62*k)*math.copysign(abs(math.sin(q))**.55, math.sin(q))) for q in [2*pi*(i_+.5)/20 for i_ in range(20)]])
    p.loft([r[::-1] for r in R], 'grey', caps=True); [p.tube(R[i], .045, 5, 'grey', closed=True) for i in (2, 4)]


def forecastle(out):
    F = P('Forecastle'); out.append(F); Q = P('Bow_Pillars'); Q.crease = 40; out.append(Q); u = lambda x, z: MD(x, z); u.__name__ = 'u'
    for sg in (1, -1):
        for z0, z1, x0, x1 in FPIL: column(Q, (sg*x0, u(x0, z0)-.03, z0), (sg*x1, U(z1)-1.2, z1), .78, 1.0, 1.7)
        (a, b, c, d) = FPIL[1]; (e, f, g, h) = FPIL[2]; Q.rod((sg*lerp(c, d, .45), lerp(8.8, 19, .45), lerp(a, b, .45)), (sg*lerp(g, h, .45), lerp(8.8, 19, .45), lerp(e, f, .45)), .1, 10, 'grey'); [Q.rungs(sg*(lerp(c, d, .5)), 9.4, 17.4, lerp(a, b, .5)+.5, 'z+', .4, .34, .1) for _ in (0,)]
        zh, xh, zc, xc = 119.6, sg*1.35, 111.8, sg*1.9; n = 16; f_ = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.0, t)); F.cable([(f_(i/n)[0], u(*f_(i/n))+.12, f_(i/n)[1]) for i in range(n+1)]+[(xc, u(xc, zc)+.5, zc+.6)], .085); F.lathe([(.58, 0), (.58, .17), (.42, .3), (.28, .3), (.28, .02), (0, .02)], xh, u(xh, zh), zh+.1, 'y', 24, 'grey')
        for t in (.3, .62): x, z = f_(t); F.box(.5, .32, 1.0, x, u(x, z)+.18, z, .04, 'grey'); F.beam((x, u(x, z)+.3, z), (x, u(x, z)+.64, z-.4), .08, .08, 'dark')
        x, z = xc, zc; v = u(x, z); F.lathe([(1.02, -.03), (1.02, .08), (.84, .14), (.68, .26), (.5, .4), (.46, .8), (.52, 1.06), (.72, 1.2), (.72, 1.34), (.58, 1.46), (0, 1.48)], x, v, z, 'y', 34, 'grey')
        for i in range(8): a = 2*pi*i/8; F.beam((x+.49*math.cos(a), v+.35, z+.49*math.sin(a)), (x+.55*math.cos(a), v+1.04, z+.55*math.sin(a)), .08, .08, 'grey')
        F.lathe([(.13, 0), (.1, .8), (0, .82)], x+sg*1.3, u(x, z), z-1.0, 'y', 12, 'grey'); F.handwheel(.28, x+sg*1.3, u(x, z)+.88, z-1.0, ax='y', mat='dark', knob=False)
        for z, w, r, hh in ((122.6, 1.9, .28, .85), (115.4, 2.7, .34, .95), (110.6, 4.6, .36, 1.0)): mushroom(F, sg*w, u(w, z), z, r, hh)
        hosereel(F, sg*3.4, u(3.4, 110.4), 110.7, 0, .42, .66); us.paravane(F, sg*3.6, u(3.6, 116)+.45, 115.6, pi) if False else None
        lines_on(F, side([(ME(z)-.12, z) for z in run_(HF, 128.6, 1.7)], sg), lambda x, z: MD(x, z)-.01, every=1.8); lines_on(F, side([(ME(z)-.12, z) for z in run_(84.6, HF, 2.6)], sg), lambda x, z: MD(x, z)-.01, every=2.0)
        for z in (90.4, 97.0, 104.4): x = XF(z)+.45; F.locker(sg*x, UPY(z)+.02, z, 1.2, .8, .5, sg*pi/2, 'grey')
        for z in (94.0, 101.4): bitt(F, sg*(ME(z)-.45), UPY(z), z, 0, .13, .5, .7)
    K_.gear(F, tuple(fr(z) for z in (126.6, 119.0, 111.4)), tuple(fr(z) for z in (123.4, 116.2)), (), nets=(), rafts=()); hatch(F, 0, u(0, 116.4), 116.4, .95, 1.3); hatch(F, 0, u(0, 122.2), 122.2, .9, 1.1); F.lathe([(.78, -.03), (.78, .07), (.6, .13), (.44, .3), (.38, .7), (.44, .92), (.6, 1.04), (.6, 1.14), (.48, 1.22), (0, 1.24)], 0, u(0, 125.0), 125.0, 'y', 28, 'grey')          # her warping capstan
    b = u(0, 128.4); F.tube([(.3, b, 128.4), (.3, b+4.2, 128.9)], .05, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], .3, b+4.2, 128.9, 'y', 10, 'grey'); [F.rod((.3+q*.6, b, 127.6), (.3, b+1.9, 128.6), .028, 5, 'grey') for q in (-1, 1)]
    # her hangars' fore wall: doors, scuttles, louvres, a walk across it at half height with its ladders
    z = HF+.01; v = UPY(z)
    for q in (-1, 1):
        F.door(q*2.2, v+.14, z, 'z+', .78, 1.7); F.door(q*4.0, 13.62, z, 'z+', .72, 1.6); [F.port(q*x, y, z, 'z+', .18) for x, y in ((3.4, 10.4), (4.6, 10.4), (1.0, 12.3), (3.0, 12.3), (1.4, 14.9), (5.4, 14.9), (1.6, 17.2), (3.4, 17.2), (5.2, 17.2), (6.8, 17.2))]; F.push(T(q*.0+q*5.2, 12.1, z)); F.box(1.3, .9, .12, 0, 0, .04, .03, 'grey'); [F.cube(1.12, .05, .05, 0, -.34+.115*k, .115, 'dark') for k in range(7)]; F.pop()
        F.rungs(q*6.3, 9.0, 13.4, z, 'z+', .42, .33, .12); F.stairs((q*3.2, 13.52, z+.75), (q*5.4, 17.0, z+.75), .6) if False else F.rungs(q*6.9, 13.7, 18.8, z, 'z+', .42, .33, .12); F.tube([(q*.4, 8.9, z+.06), (q*.4, 18.9, z+.06)], .06, 6, 'grey'); fuze_box(F, q*1.4, v, z+.4) if False else F.locker(q*3.7, v+.0, z+.34, 1.2, .9, .5, 0, 'grey')
        F.beam((q*1.9, 13.4, z+.1), (q*1.9, 12.6, z+.02), .06, .1, 'grey')
    w = XW(HF, 13.5)-.3; deck_plate(F, [(w, z), (w, z+1.1), (-w, z+1.1), (-w, z)], 13.5, .08, 'dark'); lines_on(F, [(w-.05, z+1.05), (-w+.05, z+1.05)], 13.5, every=1.6); [F.beam((x, 13.42, z+1.0), (x, 12.5, z+.02), .07, .1, 'grey') for x in run_(-w+.3, w-.3, 1.9)]
    for y in (9.9, 11.7, 15.3, 17.0, 18.9): x = XW(HF, y); F.tube([(-x, y, z), (x, y, z)], .035, 5, 'grey')
    for x in run_(-6, 6, 2.0): F.tube([(x, 15.4, z), (x, 18.8, z)], .018, 4, 'grey')


# ---- the walk along her flight deck -----------------------------------------------------------------------------------------------------------------------
def gallery(out):
    A = P('Galleries'); out.append(A)
    for sg in (1, -1):
        z0, z1 = HB+.4, 104.0; gone = (lambda z: 15.6 < z < 26.3) if sg > 0 else (lambda z: 23.2 < z < 28.8); seg = [(z0, 15.6), (26.3, z1)] if sg > 0 else [(z0, 23.2), (28.8, z1)]
        for a0, b0 in seg:
            q = sorted(set(run_(a0, b0, 1.6))|{b+d for _, b in HAG[sg] for d in (-5, -4, 4, 5) if a0 < b+d < b0}); wn = lambda z: XW(z, 18)-.04
            for a, b in zip(q, q[1:]):
                va, vb = GAL(a), GAL(b); V = [(sg*x, y+d, z) for d in (0, -.09) for x, y, z in ((wn(a), va, a), (GO(sg, a), va, a), (GO(sg, b), vb, b), (wn(b), vb, b))]; A.add(V, [(0, 1, 2, 3)[::-1 if sg > 0 else 1]], 'dark'); A.add(V, [(4, 5, 6, 7)[::1 if sg > 0 else -1]], 'grey')
            A.tube([(sg*GO(sg, z), GAL(z)-.05, z) for z in q], .06, 6, 'grey')
            tb = sorted([z for z in A25[sg]+SIGHT[sg]]+[z for s, z in LAMPED if s == sg]); at = a0
            for c in tb+[b0+TR+.1]:                                                       # its rail, broken at the tubs
                if c < a0: continue
                e = min(b0, c-TR-.1)
                if e-at > .6: zz = [z for z in q if at < z < e]; r_ = [(GO(sg, z)-.07, z) for z in [at]+zz+[e]]; lines_on(A, side(r_, sg), lambda x, z: GAL(z), every=1.7)
                at = c+TR+.1
                if c > b0: break
            for z in run_(a0+.5, b0-.4, 2.35):                                                # the brackets under it, cut with holes
                w, g_ = wn(z), GO(sg, z)-.06; y = GAL(z)-.09
                if g_-w > .5 and not busy(sg, z, y-.8, .0): d = min(1.7, .5+(g_-w)*.42); A.front([(sg*w, y), (sg*g_, y), (sg*g_, y-.2), (sg*lerp(g_, w, .5), y-.25-d*.35), (sg*w, y-d)][::sg], .06, z, mat='grey')
            for i, z in enumerate(run_(a0+2, b0-2, 3.3)):                                       # what is stowed along it, the ladders to her flight deck
                if any(abs(z-t) < TR+1.4 for t in tb) or GO(sg, z)-E(sg, z) < 1.25: continue
                k = i % 5; g_ = GO(sg, z); y = GAL(z)
                if k == 0: A.push(T(sg*(g_+.2), y+.6, z) @ RZ(-sg*pi/2)); raft_flat(A, 0, 0, 0, 1.2, 2.3, .16); A.pop()
                elif k == 1: netbasket(A, sg*(g_+.36), y-.1, z, 2.2, .6, .7, 0)
                elif k == 2: A.locker(sg*(g_-.45), y, z, 1.2, .85, .42, sg*pi/2, 'grey')
                elif k == 3: ladder(A, (sg*(g_-.5), y, z-1.0), (sg*(g_-.5), FDY(z)-.12, z+.45), .56)
                else: hosereel(A, sg*(g_-.45), y, z, sg*pi/2, .3, .42)
            for i, z in enumerate(run_(a0+1.2, b0-1.2, 2.6)):                                    # and on the wall behind it
                w = lambda a, v: XW(a, 18)+.004; v = GAL(z)
                if i % 4 == 0: dr(A, sg, z, v+.12, w, .66, 1.3)
                elif i % 4 == 2: sc(A, sg, z, v+.95, .15, w)
                elif i % 4 == 3 and XW(z, 18) < E(sg, z)-.9: A.push(T(sg*(XW(z, 18)+.18), v, z) @ RY(sg*pi/2)); A.box(.9, .8, .34, 0, .45, 0, .03, 'grey'); A.cube(.7, .05, .03, 0, .6, .18, 'dark'); A.pop()


def cup(p, sg, x, v, z, R, depth, wall, r0=.35, n=30):
    """The underside of a round tub at her deck's edge: a cone drawn in toward her side, a rib under it."""
    p.lathe([(r0, -depth), (r0+.1, -depth+.12), (R-.12, -.34), (R, -.26), (R, 0), (R-.05, 0), (R-.05, -.02)], sg*x, v, z, 'y', n, 'grey'); p.lathe([(R-.05, -.03), (R-.05, .006), (0, .006)], sg*x, v, z, 'y', n, 'deck')          # its floor, inside the rim
    for e in (-.55, .55): p.side([(0, 0)], .01, 0) if False else p.front([(sg*(wall-.05), v-.3), (sg*(x+R*.35), v-.3), (sg*(x+R*.35), v-.5), (sg*x, v-depth*.75), (sg*(wall-.05), v-depth-1.0)][::sg], .07, z+e, mat='grey')


def tubs(out):
    C = P('Gun_Tubs'); out.append(C)
    for sg in (1, -1):
        for z, k in [(z, 0) for z in A25[sg]]+[(z, 1) for z in SIGHT[sg]]:
            x = tubx(sg, z); R = TR if not k else 1.15; v = GAL(z)+.1; w = XW(z, 17); cup(C, sg, x+(0 if not k else -.2), v, z, R, 1.25, w); x -= .2*k; gap = .62; a0, a1 = -pi+gap+.0, pi-gap
            q = [(sg*(x+R*math.cos(a)), z+R*math.sin(a)) for a in [lerp(-pi+gap, pi-gap, i/24) for i in range(25)]]; q = q if sg > 0 else q[::-1]; shield(C, q, v-.05, v+(1.02 if not k else 1.2), every=.95)
            for a in (-1.9, 1.9, -1.2, 1.2) if not k else (-1.7,): C.locker(sg*(x+(R-.2)*math.cos(a)), v+.04, z+(R-.2)*math.sin(a), .6, .5, .26, math.atan2(-sg*math.cos(a), -math.sin(a)), 'grey')
            if k: sight95(C, sg*x, v, z, sg*pi/2)
            else: C.lathe([(.95, 0), (.95, .024), (0, .024)], sg*x, v, z, 'y', 28, 'grey')
        for s, z in LAMPED:                                                          # her searchlights at her deck's edge, sunk in their wells
            if s != sg: continue
            x = E(sg, z)+1.5; v = FDY(z)-2.55; cup(C, sg, x, v, z, 1.7, 1.5, XW(z, 16)); q = ring_of(sg*x, z, 1.7, *((-2.2, 2.2) if False else (0, 2*pi)), 28)
            lines_on(C, [(sg*(x+1.62*math.cos(a)), z+1.62*math.sin(a)) for a in [lerp(-2.1, 2.1, i/14) for i in range(15)]][::sg], v, every=.9); LAMPS.append((sg*x, v+.02, z, sg))


# ---- the sponsons of her 12 cm ----------------------------------------------------------------------------------------------------------------------------------
def sponsons(out):
    A = P('Sponsons'); A.crease = 40; out.append(A); B = P('Sponson_Gear'); out.append(B); D = P('Upper_Director'); out.append(D)
    for sg in (1, -1):
        for x, z in HAG[sg]:
            v = HY; w = min(XW(z-HR, v), XW(z, v), XW(z+HR, v)); o = [(x+HR*math.cos(a), z+HR*math.sin(a)) for a in [lerp(-pi/2, pi/2, i/20) for i in range(21)]]; o = [(XW(z-HR, v)-.04, z-HR), (lerp(w, x, .5), z-HR)]+o+[(lerp(w, x, .5), z+HR), (XW(z+HR, v)-.04, z+HR)]
            base = lambda b: XW(b, v); R = []
            for t, d in [(0, 0), (0, .5)]+[(i/9, .5+5.6*(i/9)**.85) for i in range(1, 10)]:                       # her side swept out under it like the bowl of a spoon
                k, m = (1-t**1.7), 1-.5*t**1.25; R.append([(sg*(XW(z+(b-z)*m, v-d)-.05+max(0, a-XW(b, v)+.05)*k), v-d, z+(b-z)*m) for a, b in o])
            n = len(o); V = [q for r in R for q in r]; A.add(V, [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j)[::-1 if sg > 0 else 1][::-1] for i in range(len(R)-1) for j in range(n-1)], 'grey'); s = side(o, sg); A.prism(s, v-.06, v, 'deck', bottom=False)
            A.tube([(a+sg*.02, b, c) for a, b, c in R[0]], .06, 6, 'grey'); A.tube([(a+sg*.01, b, c) for a, b, c in R[1]], .04, 5, 'grey')
            for j in (4, 8, 12, 16, 20): A.tube([(R[i][j][0]+sg*.01, R[i][j][1], R[i][j][2]) for i in range(1, len(R))], .022, 4, 'grey')
            A.tube([(a+sg*.01, b, c) for a, b, c in R[6]], .022, 4, 'grey')
            r_ = [(a-.08 if a > w+.6 else a, z+(b-z)*.98) for a, b in o[1:-1]]; lines_on(B, side(r_, sg), v, every=1.2)
            B.lathe([(1.95, 0), (1.95, .03), (1.7, .05), (0, .05)], sg*x, v, z, 'y', 44, 'grey'); B.tube([(sg*x+2.55*math.cos(a), v+.006, z+2.55*math.sin(a)) for a in [2*pi*i/40 for i in range(40)]], .012, 3, 'white', closed=True) if False else None
            for d in (-1, 1): dr(B, sg, z+d*2.5, v+.1, XW, .74, 1.6); B.push(on(sg, z+d*1.1, v, XW)); B.locker(0, 0, .3, 1.5, 1.2, .55, 0, 'grey'); B.pop(); hosereel(B, sg*(w+.6), v, z+d*3.25, 0, .3, .4); B.locker(sg*(x-.2), v, z+d*3.2, 1.3, .7, .5, 0 if d < 0 else pi, 'grey'); fuze_box(B, sg*(x+1.7), v, z+d*2.75)
            B.push(on(sg, z, v+2.6, XW)); lamp_(B, 0, 0, 0, 0); B.pop(); phone(B, sg*(XW(z+1.8, v+1.3)), v+1.3, z+1.8, sg*pi/2)
            y1 = GAL(z)-.1; B.rungs(sg*(XW(z+3.4, v)), v+.3, y1, z+3.45, 'x+' if sg > 0 else 'x-', .42, .33, .1)
    # her starboard high-angle director, on a bracket under her deck's edge ahead of her guns
    z = 95.0; x = XW(z, 17)+2.0; v = 17.0; cup(D, -1, x, v, z, 1.95, 1.9, XW(z, 15.5)); ha_director(D, -x, v+.05, z, -pi/2); lines_on(D, [(-(x+1.85*math.cos(a)), z+1.85*math.sin(a)) for a in [lerp(-1.9, 1.9, i/14) for i in range(15)]][::-1], v, every=1.0)


# ---- her great funnel, out of her starboard side and down over the water, the small upright one abaft it ------------------------------------------------------
def pipe(path, hl, hw, zc, sg=-1, n=48, sq=.42):
    """Rings of an oval duct along `path` [(x off her middle, y, scale)] in the plane across her: `hl` its half length fore and aft, `hw` its half depth."""
    R = []; m = len(path)
    for i, (x, y, k) in enumerate(path):
        a, b = path[max(0, i-1)], path[min(m-1, i+1)]; tx, ty = b[0]-a[0], b[1]-a[1]; l = math.hypot(tx, ty); nx, ny = -ty/l, tx/l
        R.append([(sg*(x+nx*hw*k*c), y+ny*hw*k*c, zc+hl*(.94+.06*k)*s) for c, s in [(math.copysign(abs(math.cos(t))**(1-sq*.0), math.cos(t)), math.copysign(abs(math.sin(t))**(1-sq), math.sin(t))) for t in [2*pi*(j+.5)/n for j in range(n)]]])
    return R


def funnel(out):
    A = P('Funnel'); A.crease = 40; out.append(A); zc, hl, hw = 36.8, 6.3, 1.95; w = XW(zc, 15)
    path = [(w-.5, 15.55, 1.0), (w+.6, 15.6, 1.0)]+[(w+.6+3.7*math.sin(t), 15.6-3.7*(1-math.cos(t)), 1.0) for t in [math.radians(62)*i/7 for i in range(1, 8)]]; x, y, _ = path[-1]; path += [(x+.47*k, y-.883*k, 1.0) for k in (1.3, 2.6, 3.9)]; R = pipe(path, hl, hw, zc)
    A.loft(R, 'grey', caps=False)
    e = path[-1]; path2 = [(e[0]+.47*k, e[1]-.883*k, q) for k, q in ((-.15, 1.09), (.3, 1.1), (.6, 1.03), (.61, .93), (-.2, .9), (-1.4, .88))]; M_ = pipe(path2, hl, hw, zc)
    A.loft(M_, 'black', caps=False); A.add(M_[-1], [tuple(range(48))[::-1]], 'black'); A.tube([tuple(q) for q in M_[2]], .07, 6, 'black', closed=True)
    m = lambda i, a: M_[i][int(a*48) % 48]
    for z in run_(zc-hl+.8, zc+hl-.8, 1.26): A.beam((-(e[0]+.2-1.55), e[1]-.36-.8, z), (-(e[0]+.2+1.55), e[1]-.36+.8, z), .06, .2, 'dark')                          # the grating over its mouth
    for q in (-.9, 0, .9): A.beam((-(e[0]+.2+q*.883), e[1]-.36+q*.47, zc-hl+.4), (-(e[0]+.2+q*.883), e[1]-.36+q*.47, zc+hl-.4), .05, .16, 'dark')
    for i in (2, 4, 6, 8, 10, 11):                                              # its hoops, the welts down it, the studs of its jackstays
        c = [tuple(Vector(q)+(Vector(q)-Vector((-path[i][0], path[i][1], q[2]))).normalized()*.02) for q in R[i]]; A.tube(c, .04 if i % 4 else .06, 5, 'grey', closed=True)
    for j in range(0, 48, 4): A.tube([tuple(Vector(R[i][j])+(Vector(R[i][j])-Vector((-path[i][0], path[i][1], R[i][j][2]))).normalized()*.01) for i in range(1, len(R))], .018, 4, 'grey')
    # where it leaves her side: a flared collar; the brackets it lies on; a grated walk over it, rungs down its back, the spray pipes round its throat
    q = [(w-.02, y_, z) for y_, z in [(15.6+2.25*math.cos(t), zc+6.62*math.copysign(abs(math.sin(t))**.58, math.sin(t))) for t in [2*pi*j/40 for j in range(40)]]]; A.tube([(-(XW(z, y_)+.05), y_, z) for x_, y_, z in q], .13, 8, 'grey', closed=True)
    for z in (zc-4.6, zc-1.6, zc+1.6, zc+4.6): A.front([(-(XW(z, 9)-.02), 8.4), (-(XW(z, 9)+.5), 8.6), (-(w+2.6), 10.7), (-(w+2.45), 11.6), (-(w+1.6), 13.2), (-(w-.02), 13.7)][::1], .1, z, mat='grey'); A.tube([(-(XW(z, 9)+.02), 8.4, z), (-(XW(z, 9)+.5), 8.55, z), (-(w+2.65), 10.65, z)], .08, 7, 'grey')
    v = 17.62; o = side([(w-.1, zc-5.4), (w+2.1, zc-5.4), (w+2.1, zc+5.4), (w-.1, zc+5.4)], -1); deck_plate(A, o, v, .07, 'dark'); lines_on(A, [(-(w+2.05), zc-5.35), (-(w+2.05), zc+5.35)], v, every=1.35); [lines_on(A, [(-(w+.1), zc+d*5.35), (-(w+2.05), zc+d*5.35)], v, every=1.0) for d in (-1, 1)]
    for z in (zc-3.4, zc+3.4): [A.tube([(-(path[i][0]+a), path[i][1]+b, z+d) for a, b, d in ((.3, 1.96, -.2), (.36, 2.1, -.2), (.36, 2.1, .2), (.3, 1.96, .2))], .016, 4, 'rail') for i in range(2, 8)]
    for z, r in ((zc-hl-.35, .13), (zc+hl+.35, .13), (zc-hl-.7, .09)): A.tube([(-(w-.02), 13.2, z), (-(w+.5), 13.2, z), (-(w+.6), 16.8, z), (-(w+1.0), 17.3, z), (-(w+3.0), 16.9, z), (-(w+4.7), 15.3, z), (-(w+6.4), 12.1, z)], r, 9, 'grey'); [A.beam((-(w+a), y_, z), (-(w+a), y_-.0, z-math.copysign(.5, z-zc)), .08, .08, 'grey') for a, y_ in ((.6, 15.0), (3.0, 16.9), (5.6, 13.6))]
    for k in range(6): z = zc-4.4+1.76*k; A.push(T(-(w+.32), 17.66, z)); A.lathe([(.16, 0), (.16, .22), (.24, .28), (.24, .42), (0, .5)], ax='y', seg=14, mat='grey') if k % 2 else A.box(.5, .32, .6, 0, .18, 0, .03, 'grey'); A.pop()


def small_funnel(out):
    A = P('Small_Funnel'); A.crease = 40; out.append(A); zc, hl, hw = 26.0, 2.45, .98; w = XW(zc, 14)
    path = [(w-.5, 13.35, 1.0), (w+.4, 13.4, 1.0)]+[(w+.4+1.95*math.sin(t), 13.4+1.95*(1-math.cos(t)), 1.0) for t in [math.radians(87)*i/7 for i in range(1, 8)]]; x, y, _ = path[-1]; path += [(x+.08, 17.2, 1.0), (x+.16, 19.4, 1.0), (x+.24, 20.7, 1.0)]; R = pipe(path, hl, hw, zc, n=36); A.loft(R, 'grey', caps=False); e = path[-1]
    M_ = pipe([(e[0], 20.6, 1.1), (e[0]+.02, 20.95, 1.12), (e[0]+.05, 21.75, 1.04), (e[0]+.05, 21.75, .92), (e[0], 20.4, .88), (e[0], 19.6, .86)], hl, hw, zc, n=36); A.loft(M_, 'black', caps=False); A.add(M_[-1], [tuple(range(36))], 'black'); A.tube([tuple(q) for q in M_[2]], .055, 6, 'black', closed=True)
    for z in run_(zc-hl+.6, zc+hl-.6, .85): A.beam((-(e[0]-.85), 21.6, z), (-(e[0]+.95), 21.6, z), .05, .16, 'dark')
    A.beam((-(e[0]+.05), 21.58, zc-hl+.25), (-(e[0]+.05), 21.58, zc+hl-.25), .05, .14, 'dark')
    for i in (2, 5, 8, 10): A.tube([tuple(Vector(q)+(Vector(q)-Vector((-path[i][0], path[i][1], q[2]))).normalized()*.02) for q in R[i]], .045, 5, 'grey', closed=True)
    for j in range(0, 36, 6): A.tube([tuple(Vector(R[i][j])+(Vector(R[i][j])-Vector((-path[i][0], path[i][1], R[i][j][2]))).normalized()*.01) for i in range(1, len(R))], .016, 4, 'grey')
    for z in (zc-1.7, zc+1.7): A.front([(-(XW(z, 9)-.02), 9.8), (-(w+2.1), 12.9), (-(w+1.2), 12.9), (-(w-.02), 12.6)], .08, z, mat='grey'); [A.rod((-(w-.05), y_, z), (-(x-.7), y_+.1, z), .06, 7, 'grey') for y_ in (16.4, 18.8)]
    A.rungs(-(x+hw+.12), 14.8, 21.0, zc, 'x-', .42, .33, .12); A.tube([(-(x+.4), 14.4, zc+hl+.25), (-(x+.5), 21.4, zc+hl+.25)], .09, 9, 'grey'); A.lathe([(.12, 0), (.12, .12), (.09, .14)], -(x+.5), 21.35, zc+hl+.25, 'y', 12, 'grey'); [A.beam((-(x+.45), v, zc+hl-.1), (-(x+.45), v, zc+hl+.3), .1, .07, 'grey') for v in (16, 18.4, 20.6)]
    for q in (-1, 1): A.lathe([(.09, 0), (.09, .4), (.17, .62), (.17, .72), (0, .72)], -(x-1.25), 19.1, zc+q*.5, 'y', 14, 'brass')


# ---- the casing that carries her island over her port side ------------------------------------------------------------------------------------------------------
IA, IF_ = 16.0, 26.0                                                                  # its after and fore ends
def casing(out):
    B = P('Island_Casing'); B.crease = 40; out.append(B); XO = 17.55; q = run_(IA, IF_, 2.0); lv = [(9.2, 0), (10.0, .25), (11.4, .62), (12.8, .9), (13.8, 1), (17.0, 1), (FD-.14, 1)]; X = lambda z, y, k: lerp(XW(z, y)-.02, XO, k); n = len(lv); f = lambda z: -.0
    V = [(X(z, y, k)-(0 if IA+.3 < z < IF_-.3 else 0), y, z) for z in q for y, k in lv]; B.add(V, [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(len(q)-1) for j in range(n-1)], 'grey')
    for z, d in ((IA, -1), (IF_, 1)): o = [(X(z, y, k), y) for y, k in lv]+[(XT(z)-.05, FD-.14), (XT(z)-.05, 12.0), (XW(z, 9.2)-.05, 9.2)]; B.front(o[::d], .06, z-d*.03, mat='grey')
    for y, k in lv[1:-1]: B.tube([(X(z, y, k)+.012, y, z) for z in q], .035 if y != 13.8 else .06, 5, 'grey')
    for z in run_(IA+1.6, IF_-1.6, 1.7): B.tube([(X(z, y, k)+.004, y, z) for y, k in lv], .018, 4, 'grey')
    for z, y in ((17.4, 15.4), (19.0, 15.4), (20.6, 15.4), (22.4, 15.4), (24.2, 15.4), (18.2, 18.2), (20.0, 18.2), (21.8, 18.2), (23.6, 18.2), (25.0, 18.2)): B.port(XO, y, z, 'x+', .18)
    for z in (17.8, 24.6): B.push(T(XO, 16.75, z) @ RY(pi/2)); B.box(1.3, .8, .12, 0, 0, .04, .03, 'grey'); [B.cube(1.12, .05, .05, 0, -.3+.12*k, .115, 'dark') for k in range(6)]; B.pop()
    B.rungs(XO, 13.6, FD-.2, 21.2, 'x+', .42, .33, .12); B.tube([(XO+.08, 13.9, 22.9), (XO+.08, 20.4, 22.9)], .06, 6, 'grey'); B.tube([(XO+.08, 13.9, 23.15), (XO+.08, 20.4, 23.15)], .045, 6, 'grey'); [jbox(B, XO, y, z, pi/2, .3, .38, .6) for z, y in ((19.4, 17.0), (22.0, 16.8))]; [lamp_(B, XO, 19.4, z, pi/2) for z in (17.0, 25.4)]
    # its head level with her flight deck: a planked shelf round her island, a coaming and rails at its outer edge
    # her deck runs on under the edge of the runway, so no slit shows between the two
    B.prism([(11.0, IA-3.7), (12.6, IA-3.7), (12.6, IF_+2.2), (11.0, IF_+2.2)], FD-.3, FD-.05, 'deck'); B.prism([(12.4, IA-3.7), (17.3, IA-3.7), (17.3, IA-2.6), (12.4, IA-2.6)], FD-.3, FD-.052, 'deck'); B.prism([(12.4, IF_+1.1), (17.3, IF_+1.1), (17.3, IF_+2.2), (12.4, IF_+2.2)], FD-.3, FD-.052, 'deck')
    o = [(11.9, IA-2.8), (17.5, IA-2.8), (17.75, IA), (17.75, IF_), (17.5, IF_+1.3), (11.9, IF_+1.3)]; B.prism(o, FD-.16, FD-.004, 'grey', top=False); B.prism(o, FD-.006, BR, 'deck', bottom=False); B.tube([(x, FD-.08, z) for x, z in o[1:-1]], .07, 6, 'grey')
    for z in (IA-2.2, IA-1.0): B.front([(XT(z), FD-.18), (17.4, FD-.18), (17.4, FD-.45), (XT(z), FD-2.2)], .07, z, mat='grey')
    lines_on(B, [(17.65, IA+.2), (17.65, IF_-3.0)], BR, every=1.45); lines_on(B, [(17.42, IA-1.6), (17.65, IA-.0)], BR, every=1.2)


# ---- her island: a narrow tower, each level broader than the one under it, padded all round -----------------------------------------------------------------------
S1, S2, S3, S4 = BR+1.95, BR+3.95, BR+5.95, BR+8.35                                       # the plotting stage, the signal stage, the compass bridge, the open bridge on its roof
def isl(w, za, zf, c, b, n=6):
    """An outline of hers, rounded forward: port side aft, forward, across and down her starboard side."""
    h = [(w, za), (w, zf-c)]+[(b+(w-b)*math.cos(t), zf-c+c*math.sin(t)) for t in [pi/2*i/n for i in range(1, n+1)]]; return [(XI+x, z) for x, z in h]+[(XI-x, z) for x, z in h[::-1]]


def mantlet(p, o, v0, v1, r=.165, step=.35, ties=(.3, .72), seed=1):
    """Rolled hammocks hung on end along a screen as splinter padding, two lashings round them all."""
    q = outset(o, r+.03); L_ = [0]; rng = random.Random(seed)
    for a, b in zip(q, q[1:]): L_.append(L_[-1]+math.dist(a, b))
    def at(t): i = next((i for i in range(len(q)-1) if t <= L_[i+1]+1e-9), len(q)-2); k = (t-L_[i])/max(1e-9, L_[i+1]-L_[i]); return lerp(q[i][0], q[i+1][0], k), lerp(q[i][1], q[i+1][1], k)
    n = max(1, round(L_[-1]/step))
    for i in range(n):
        x, z = at(L_[-1]*(i+.5)/n); a, b = v0+rng.uniform(-.05, .04), v1+rng.uniform(-.05, .06); h = b-a; R = r*rng.uniform(.95, 1.06); pr = [(0, a), (R*.62, a+.03), (R*.96, a+.12)]
        for t in ties: y = a+h*t; pr += [(R, y-.13), (R*.86, y), (R, y+.13)]
        p.lathe([(r_, y-a) for r_, y in pr+[(R*.96, b-.12), (R*.62, b-.03), (0, b)]], x, a, z, 'y', 11, 'canvas')
    for t in ties: p.tube([(x, lerp(v0, v1, t), z) for x, z in outset(o, 2*r+.02)], .017, 4, 'wood')


def loop_(p, x, y, z, r, h, yaw=0.0):
    """A direction-finder's aerial: two hoops crossed on a post."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.16, 0), (.16, .08), (.07, .14), (.055, h), (0, h)], ax='y', seg=14, mat='grey'); p.lathe([(.11, h-.02), (.11, h+.14), (0, h+.16)], ax='y', seg=12, mat='dark')
        for a in (0, pi/2): p.push(RY(a)); p.tube([(r*math.sin(t), h+.1+r-r*math.cos(t), 0) for t in [2*pi*i/28 for i in range(28)]], .035, 6, 'grey', closed=True); p.pop()
        p.lathe([(.05, 0), (.05, .12), (0, .14)], 0, h+.06+2*r, 0, 'y', 10, 'grey')


def island(out):
    B = P('Island'); out.append(B); M_ = P('Mantlets'); out.append(M_); w = 1.95; za, zf = 17.6, 24.9; o = isl(w, za, zf, 1.5, 1.0)
    B.prism(o, BR, S3-.1, 'grey', bottom=False, top=False); B.tube([(x, BR+.05, z) for x, z in o], .04, 5, 'grey', closed=True)
    for v in (S1+.02, S2, S2-1.0): B.tube([(x, v, z) for x, z in outset(o, .012, True)], .025, 4, 'grey', closed=True)
    for sg, X in ((1, 'x+'), (-1, 'x-')):
        for z, v in ((18.8, BR), (22.6, BR), (19.4, S1), (18.6, S2)): B.door(XI+sg*w, v+.13, z, X, .7, 1.58)
        for z, v in ((20.0, BR+1.45), (21.2, BR+1.45), (20.8, S1+1.3), (22.0, S1+1.3), (20.2, S2+1.35), (21.4, S2+1.35)): B.port(XI+sg*w, v, z, X, .16)
        for z, v in ((20.6, BR), (22.2, S1)): B.push(T(XI+sg*w, v+.7, z) @ RY(sg*pi/2)); jbox(B, 0, 0, 0, 0, .3, .36, .5); B.pop()
        B.tube([(XI+sg*(w+.07), BR+.1, 19.6), (XI+sg*(w+.07), S3-.3, 19.6)], .05, 6, 'grey'); B.tube([(XI+sg*(w+.06), BR+.1, 19.76), (XI+sg*(w+.06), S3-.3, 19.76)], .035, 5, 'grey'); hosereel(B, XI+sg*(w+.35), BR, 21.7, sg*pi/2, .28, .4); extinguisher(B, XI+sg*(w+.02), BR+1.0, 23.5, sg*pi/2); phone(B, XI+sg*(w+.02), S1+1.25, 18.5, sg*pi/2); lamp_(B, XI+sg*w, BR+1.72, 18.2, sg*pi/2)
    for x, v in ((-.7, BR+1.4), (.7, BR+1.4)): B.port(XI+x, v, zf, 'z+', .17)
    B.push(T(XI, BR+.13, za) @ RY(pi)); B.door(-.8, 0, 0, 'z+', .7, 1.58); B.port(.9, 1.35, 0, 'z+', .17); B.door(.6, S1-BR, 0, 'z+', .7, 1.58); B.port(-1.0, S2-BR+1.2, 0, 'z+', .17); B.port(.9, S2-BR+1.2, 0, 'z+', .17); B.pop()
    B.box(1.5, 1.5, .9, XI-.9, BR+.75, zf+.35, .05, 'grey'); B.port(XI-.9, BR+1.0, zf+.8, 'z+', .16); [B.locker(XI+x, BR, zf+.75, 1.0, .9, .45, 0, 'grey') for x in (.5,)]
    # the plotting stage: a broad platform round the fore end of the tower, its bulwark, the tables and boxes behind it
    p1 = isl(2.62, 20.6, 26.3, 1.9, 1.2); flat(B, p1, S1, scr=1.0, every=1.0, skirt=0.0, plates=False) if False else None; B.prism(p1, S1-.08, S1-.001, 'grey', top=False); B.prism(p1, S1-.001, S1+.002, 'deck', bottom=False); shield(B, p1, S1-.08, S1+1.0, every=.95); B.tube([(x, S1-.05, z) for x, z in p1], .05, 5, 'grey'); plating(B, p1, S1, S1+.96, 1.35)
    for x, z in p1[1:-1:2]: f = (max(XI-w, min(XI+w, x)), min(zf, z-.2)); bracket(B, f, (lerp(f[0], x, .93), lerp(f[1], z, .93)), S1-.08, .7, .05)
    for sg in (1, -1): glasses(B, XI+sg*2.2, S1, 24.2, sg*.7); stand_box(B, XI+sg*1.0, S1, 25.5, 0, 0); voicepipes(B, XI+sg*2.3, S1, 22.8, sg*pi/2, 3, 1.05); B.box(.55, .9, .9, XI+sg*2.25, S1+.46, 21.4, .03, 'grey')
    lamp60(B, XI, S1+.02, 25.5, 0) if False else None
    # the low stage abaft the tower on its legs, padded; the ladders up her after side
    a0, a1 = 14.0, 17.5; q = [(XI+2.1, a1), (XI+2.1, a0), (XI-2.1, a0), (XI-2.1, a1)][::-1]; B.prism(q, S1-.08, S1-.001, 'grey', top=False); B.prism(q, S1-.001, S1+.002, 'deck', bottom=False); shield(B, q, S1-.08, S1+1.0, every=1.0); mantlet(M_, q, S1-.12, S1+1.16, seed=3)
    for x in (-1.9, 1.9):
        for z in (a0+.2, 15.8): pillar(B, XI+x, BR, S1-.08, z, .06)
        B.rod((XI+x, BR+.1, a0+.2), (XI+x, S1-.12, 15.8), .035, 6, 'grey')
    B.stairs((XI+1.3, BR, 15.2), (XI+1.3, S1, 17.0), .62) if False else None; B.stairs((XI+w+.42, BR, 17.0), (XI+w+.42, S1, 18.9), .6); B.slab(XI+w, XI+w+.8, S1-.06, S1, 18.9, 20.6, 'dark'); lines_on(B, [(XI+w+.76, 18.9), (XI+w+.76, 20.5)], S1, every=.8); B.stairs((XI+w+.42, S1, 18.8), (XI+w+.42, S2, 20.6), .6); B.slab(XI+w, XI+w+.8, S2-.06, S2, 20.6, 22.0, 'dark'); lines_on(B, [(XI+w+.76, 20.6), (XI+w+.76, 21.9)], S2, every=.7)
    lamp60(B, XI-1.4, S1+.02, 14.9, pi); B.locker(XI+1.3, S1, 14.45, 1.1, .8, .4, 0, 'grey'); stand_box(B, XI+.1, S1, 14.6, pi, 0)
    # the padding round the tower's head; the searchlight on its bracket to port
    mantlet(M_, isl(w+.05, 20.6, zf+.05, 1.5, 1.0), S2+.2, S3-.28, seed=5)
    x, z, v = XI+4.05, 23.6, S2-.35; B.prism(ring_of(x, z, 1.2, n=26), v-.09, v, 'grey', top=False); B.prism(ring_of(x, z, 1.2, n=26), v-.001, v+.002, 'deck', bottom=False); B.prism([(XI+w, z-.9), (XI+w, z+.8), (x-.4, z+1.0), (x-.4, z-1.0)][::-1], v-.08, v-.012, 'grey'); shield(B, ring_of(x, z, 1.2, -1.2+pi/2, 1.2+pi/2, 16) if False else [(x+1.2*math.cos(a), z+1.2*math.sin(a)) for a in [lerp(-1.9, 1.9, i/20) for i in range(21)]], v-.09, v+.62, every=.9)
    mantlet(M_, [(x+1.22*math.cos(a), z+1.22*math.sin(a)) for a in [lerp(-1.3, 1.3, i/16) for i in range(17)]], v-.1, v+.66, r=.14, step=.3, ties=(.5,), seed=7)
    for e in (-.55, .55): B.front([(XI+w-.02, v-.09), (x+.5, v-.09), (x+.4, v-.32), (XI+w-.02, v-1.75)], .06, z+e, mat='grey')
    LAMPS.append((x, v+.03, z, 1))
    # the drum before her on her deck's edge: a searchlight shut in its round shelter, slatted blinds over it
    x, z = XI+3.5, IF_+1.75; B.prism([(x-1.6, z-1.6), (x+1.45, z-1.6), (x+1.45, z+1.3), (x-1.6, z+1.3)], FD-.14, BR+.05, 'grey'); [B.front([(XT(z)-.02, FD-.16), (x+1.3, FD-.16), (x+1.3, FD-.4), (XT(z)-.02, FD-2.6)], .07, z+e, mat='grey') for e in (-1.2, .9)]
    B.push(T(x, BR+1.22, z)); B.lathe([(0, -1.35), (1.2, -1.35), (1.2, .9), (1.1, 1.0), (.98, 1.02), (.98, .88), (.52, .84), (.52, .98), (.44, 1.0), (.42, .9), (0, .9)], ax='z', seg=40, mat='grey'); B.lathe([(.41, .91), (0, .915)], ax='z', seg=26, mat='glass'); [B.ring(1.21, .03, 0, 0, e, 'z', 40, 5, 'grey') for e in (-1.2, -.3, .7)]
    for i in range(34): a = 2*pi*i/34; B.rod((.55*math.cos(a), .55*math.sin(a), .89), (.96*math.cos(a), .96*math.sin(a), .93), .026, 5, 'wood')
    B.cube(2.3, .5, 2.2, 0, -1.0, -.25, 'grey'); B.pop(); B.push(T(x, BR+.1, z-1.36) @ RY(pi)); B.door(0, 0, 0, 'z+', .62, 1.4); B.pop()
    # her direction-finders, folded up on their posts by it and before the tower
    loop_(B, x-2.5, BR, IF_+.7, .42, .9, .3); loop_(B, XI-1.9, S1-.1, 26.0, .4, .5, .8) if False else loop_(B, XI-2.3, BR, IF_+.55, .42, 1.0, .9)
    z = IF_+3.8; xe = E(1, z); B.beam((xe-.1, FD-.35, z), (xe+1.9, FD-.35, z), .16, .2, 'grey'); loop_(B, xe+1.7, FD-.25, z, .52, .7, .4); B.rod((xe+1.5, FD-.45, z), (XT(z), FD-2.2, z), .05, 6, 'grey')
    for z0, l in ((IF_+4.8, 7.4), (IF_+5.6, 6.2)): B.tube([(E(1, z0)+.1, FD-.55, z0), (E(1, z0)+l, FD-.35, z0+.6)], .05, 6, 'grey'); [B.rod((E(1, z0)+l*t, FD-.47, z0+.6*t-.0), (E(1, z0)+l*t, FD-.95, z0+.6*t), .012, 3, 'rail') for t in (.45, .65, .85)]; B.rod((E(1, z0)+l*.8, FD-.4, z0+.48), (E(1, z0)+.0, FD-2.3, z0), .03, 5, 'grey')                          # her signal yards swung out along her edge


def compass_bridge(out):
    B = P('Compass_Bridge'); out.append(B); M_ = P('Bridge_Mantlets'); out.append(M_); w = 2.66; zb = 19.4; zf = 25.7; o = isl(w, zb, zf, 1.8, 1.35); full = isl(w, 17.0, zf, 1.8, 1.35)
    B.prism(full, S3-.1, S3-.001, 'grey', top=False); B.prism(full, S3-.001, S3+.002, 'deck', bottom=False); B.tube([(x, S3-.06, z) for x, z in full], .05, 5, 'grey')
    # knees under it all round out from the tower
    for sg in (1, -1): [bracket(B, (XI+sg*1.95, z), (XI+sg*(w-.08), z), S3-.1, .62, .05) for z in (17.8, 19.2, 20.6, 22.0, 23.2)]
    [bracket(B, (XI+x, 24.9), (XI+x*1.15, zf-.1), S3-.1, .7, .05) for x in (-.9, 0, .9)]
    B.wall(o, S3-.1, S4-.08, .05); at, l = plating(B, o, S3+.02, S3+1.16, 1.4, (S3+.6,)); windows(B, o, S3+1.62, .7, .56, .6, .2); [B.tube([(x, v, z) for x, z in outset(o, .02)], .03, 5, 'grey') for v in (S3+1.22, S3+2.04)]
    mantlet(M_, o, S3-.22, S3+1.2, seed=11)
    B.wall([(XI-w, zb), (XI+w, zb)][::1], S3-.05, S4-.08, .05); B.push(T(XI, S3, zb) @ RY(pi))
    for q in (-1, 1): B.beam((q*(w-.03), -.08, -.03), (q*(w-.03), S4-S3-.09, -.03), .12, .12, 'grey'); B.door(q*1.7, .13, 0, 'z+', .7, 1.62); B.port(q*.75, 1.45, 0, 'z+', .17)
    B.pop()
    # the open wings abaft it, their canvas dodgers; lamps, glasses, the flag lockers
    for sg in (1, -1):
        q = [(XI+sg*w, 17.0), (XI+sg*w, zb)]; q = q if sg > 0 else q[::-1]; shield(B, q, S3-.1, S3+1.12, every=.85); windscreen(B, q, S3+1.12); glasses(B, XI+sg*2.2, S3, 18.5, sg*pi/2); voicepipes(B, XI+sg*2.4, S3, 19.0, sg*pi/2, 2, 1.1)
        B.box(.07, .32, .55, XI+sg*(w+.4), S3+.7, 18.0, .02, 'grey'); B.beam((XI+sg*w, S3+.62, 18.0), (XI+sg*(w+.4), S3+.62, 18.0), .08, .1, 'grey'); B.lathe([(.13, 0), (.13, .05), (0, .06)], XI+sg*(w+.44), S3+.7, 18.0, 'x' if sg > 0 else '-x', 12, 'red' if sg > 0 else 'dark')          # her sidelights
    q = [(XI-w, 17.0), (XI+w, 17.0)]; shield(B, q, S3-.1, S3+1.12, every=.9); flagbag(B, XI+1.1, S3, 17.45, 1.5); flagbag(B, XI-1.1, S3, 17.45, 1.5); duckboard(B, XI, S3, 18.4, 3.0, 1.0)
    x, z = XI+w+.95, 20.2; v = S3-.0; p = [(XI+w, z-1.0), (x+.35, z-1.0), (x+.75, z-.5), (x+.75, z+.5), (x+.35, z+1.0), (XI+w, z+1.0)]; B.prism(p, v-.08, v-.001, 'grey', top=False); B.prism(p, v-.001, v+.002, 'deck', bottom=False); lines_on(B, p, v, h=.95, every=.8); lamp60(B, x-.05, v+.01, z, pi/2); [bracket(B, (XI+1.95, z+e), (x+.2, z+e), v-.08, 1.1, .05) for e in (-.6, .6)]           # the signal lamp's own wing to port
    windscreen(B, p, v+.95) if False else None
    # its roof, the open bridge's floor, standing out over the windows
    r = isl(w+.28, zb-.35, zf+.3, 1.95, 1.4); B.prism(r, S4-.1, S4-.001, 'grey', top=False); B.prism(r, S4-.001, S4+.002, 'deck', bottom=False); B.tube([(x_, S4-.05, z_) for x_, z_ in r], .05, 5, 'grey', closed=True)
    pillar(B, XI-1.9, S3, S4-.1, 17.4, .06) if False else None; B.stairs((XI, S3, 17.4), (XI, S4, 19.2), .62) if False else B.stairs((XI-1.8, S3, 17.3), (XI-1.8, S4, 19.15), .58)


def island_top(out):
    B = P('Island_Top'); out.append(B); M_ = P('Top_Mantlets'); out.append(M_); w = 2.94; r = isl(w, 19.05, 26.0, 1.95, 1.4); s = [q for q in r]; shield(B, s, S4-.1, S4+1.12, every=.95); mantlet(M_, isl(w, 20.8, 26.0, 1.95, 1.4), S4-.16, S4+1.2, seed=17); windscreen(B, [s[0], (s[0][0], 20.7)], S4+1.12); windscreen(B, [(s[-1][0], 20.7), s[-1]], S4+1.12)
    B.wall([(XI-w, 19.05), (XI-2.3, 19.05)], S4-.1, S4+1.12, .04); B.wall([(XI-1.2, 19.05), (XI+w, 19.05)], S4-.1, S4+1.12, .04)
    # her high-angle director on its tower abaft the middle, the pole behind it
    zc = 21.05; v = S4+1.5; B.lathe([(1.18, -1.5), (1.18, -.3), (1.42, -.12), (1.42, 0), (0, 0)], XI, v, zc, 'y', 40, 'grey'); B.push(T(XI, S4+.1, zc)); B.door(0, 0, 1.16, 'z+', .56, 1.15); B.pop(); ha_director(B, XI, v, zc, 0); lines_on(B, ring_of(XI, zc, 1.36, pi+.7, 3*pi-.7, 20), v, h=.7, every=1.0, wires=2) if False else None
    for a in (1.2, -1.2, 2.2, -2.2):
        with B.at(T(XI, 0, zc) @ RY(a)): B.port(0, S4+.8, 1.18, 'z+', .13)
    rf15(B, XI+.0, S4, 25.0, 0, 1.9); sight95(B, XI+1.95, S4, 23.0, 1.1); sight95(B, XI-1.95, S4, 23.0, -1.1); [glasses(B, XI+q*1.45, S4, 24.4, q*.5) for q in (-1, 1)]; [glasses(B, XI+q*2.4, S4, 21.3, q*pi/2) for q in (-1, 1)]; pelorus(B, XI, S4, 23.5); voicepipes(B, XI-.8, S4, 25.2, 0, 3, 1.0); voicepipes(B, XI+.8, S4, 25.2, 0, 3, 1.0); stand_box(B, XI+2.3, S4, 19.6, pi/2, 0); duckboard(B, XI, S4, 23.9, 2.6, .8)
    loop_(B, XI+1.7, S4+1.1, 25.0, .36, 1.6, .2); B.lathe([(.22, 0), (.18, 1.1), (0, 1.1)], XI+1.7, S4, 25.0, 'y', 16, 'grey')
    # the pole mast on its after end: its yard, lamps, vane
    z = 18.95; H = BR+14.6; at = us.pole(B, (XI+.5, S4-.1, z), (XI+.5, H, z-.12), table([(S4, .2), (BR+11.5, .15), (H, .06)]), 16); B.box(.6, .5, .3, XI+.5, S4+.5, z+.14, .03, 'grey')
    v = BR+11.8; hy = 2.7; B.tube([(XI+.5-hy, v+.06, z+.18), (XI+.5, v, z+.18), (XI+.5+hy, v+.06, z+.18)], .06, 8, 'grey'); B.box(.34, .3, .36, XI+.5, v, z+.06, .03, 'grey')
    for q in (-1, 1): B.rod((XI+.5+q*hy*.8, v+.05, z+.18), (XI+.5, v+1.3, z), .013, 4, 'rail'); B.lathe([(.08, 0), (.1, .05), (.1, .3), (0, .36)], XI+.5+q*(hy-.1), v+.08, z+.18, 'y', 12, 'glass'); [B.cube(.06, .13, .06, XI+.5+q*hy*t, v-.05, z+.18, 'dark') for t in (.35, .55, .75, .92)]
    B.lathe([(.12, 0), (.15, .08), (.15, .34), (.08, .42), (0, .44)], XI+.5, H-.4, z-.12, 'y', 12, 'grey'); B.tube([(XI+.5-.28, H+.05, z-.12), (XI+.5+.28, H+.05, z-.12)], .018, 4, 'dark'); [B.lathe([(.16, 0), (.16, .24), (0, .28)], XI+.5, y, z+.14, 'y', 12, 'glass') for y in (BR+10.6, BR+12.8)]
    for y in run_(S4+1.4, BR+13.4, .36): B.tube([(XI+.32, y, z-.1), (XI+.32, y, z-.36), (XI+.68, y, z-.36), (XI+.68, y, z-.1)], .013, 4, 'rail')
    whip9(B, XI+w+.3, S4+.2, 24.0, 3.2) if False else None; B.tube([(XI+w-.05, S4+.5, 23.4), (XI+w+.55, S4+.5, 23.4), (XI+w+.55, S4+3.3, 23.4)], .03, 6, 'grey')
    # two signal yards folded out to port from her upper bridges
    for y, z0, l in ((S4-.25, 23.6, 3.4), (S3-.25, 22.0, 4.0)): B.tube([(XI+2.6, y, z0), (XI+2.6+l, y, z0+.2)], .04, 6, 'grey'); B.rod((XI+2.6, y+1.0, z0), (XI+2.6+l*.72, y+.03, z0+.15), .012, 4, 'rail'); [B.rod((XI+2.6+l*t, y, z0+.2*t), (XI+2.6+l*t, y-.3, z0+.2*t), .012, 3, 'rail') for t in (.4, .6, .8, .95)]


def signal_mast(out):
    M_ = P('Signal_Mast'); out.append(M_); x, z = 16.4, 13.4; H = BR+13.4; r = table([(BR, .17), (BR+7, .14), (H, .055)]); y0 = FD-1.7; us.pole(M_, (x, y0, z), (x, H, z), table([(y0, .17), (BR, .17), (BR+7, .14), (H, .055)]), 16); M_.lathe([(.34, 0), (.34, .06), (.2, .14), (.2, .3), (0, .3)], x, BR, z, 'y', 20, 'grey')
    # its raking leg and the struts between, the way down for the signalmen
    a, b = Vector((x, BR+.02, z-1.7)), Vector((x, BR+8.0, z-.12)); M_.tube([tuple(a), tuple(b)], .075, 9, 'grey'); [M_.rod((x, v, z), (x, v, lerp(a.z, b.z, (v-BR)/8.0)), .045, 6, 'grey') for v in (BR+1.5, BR+3.4, BR+5.2, BR+6.7)]; M_.lathe([(.2, 0), (.2, .05), (0, .1)], x, BR, z-1.7, 'y', 14, 'grey')
    M_.prism([(x-.6, z-2.1), (x+.6, z-2.1), (x+.6, z+.6), (x-.6, z+.6)], FD-.14, BR+.016, 'grey'); [M_.front([(XT(z+e)-.02, FD-.16), (x+.5, FD-.16), (x+.5, FD-.4), (XT(z+e)-.02, FD-2.4)], .06, z+e, mat='grey') for e in (-1.8, .3)]
    for v, h in ((BR+11.3, 3.2), (BR+8.2, 2.4)):
        M_.tube([(x-h, v+.05, z+.2), (x, v, z+.2), (x+h, v+.05, z+.2)], .06, 8, 'grey'); M_.box(.32, .28, .34, x, v, z+.08, .03, 'grey')
        for q in (-1, 1): M_.rod((x+q*h*.8, v+.05, z+.2), (x, v+1.2, z), .013, 4, 'rail'); [M_.cube(.06, .13, .06, x+q*h*t, v-.05, z+.2, 'dark') for t in (.3, .5, .7, .9)]
    for q in (-1, 1): [M_.rod((x+q*3.2*t, BR+11.28, z+.2), (x+q*(.5+1.2*t), BR+.9, z-.3), .009, 3, 'rail') for t in (.5, .7, .9)]
    M_.lathe([(.1, 0), (.13, .06), (.13, .3), (0, .4)], x, H-.05, z, 'y', 12, 'glass'); M_.box(.24, .26, .28, x, BR+9.6, z+.24, .03, 'grey')
    lines_on(M_, [(x+.55, z+.5), (x+.55, z-2.0)], BR, every=1.2) if False else None; M_.tube([(x-.7, BR+1.0, z-.6), (x+.7, BR+1.0, z-.6)], .035, 6, 'grey'); [M_.rod((x+q*.66, BR, z-.6), (x+q*.66, BR+1.0, z-.6), .03, 5, 'grey') for q in (-1, 1)]; [M_.beam((x+e, BR+.98, z-.6), (x+e, BR+1.16, z-.6), .03, .05, 'dark') for e in run_(-.55, .55, .22)]


# ---- her wireless masts, two a side, let down over the water for flying ------------------------------------------------------------------------------------------
def wireless_masts(out):
    M_ = P('Wireless_Masts'); out.append(M_)
    for sg in (1, -1):
        for z in MASTS[sg]:
            x0 = E(sg, z)+1.25; y0 = FDY(z)-1.15; l = 11.6; tip = Vector((sg*(x0+l), y0-.55, z)); g = [Vector((sg*x0, y0+a, z+b)) for a, b in ((.42, 0), (-.34, .46), (-.34, -.46))]; e = [tip+Vector((0, a, b)) for a, b in ((.09, 0), (-.07, .1), (-.07, -.1))]; n = 13
            for a, b in zip(g, e): M_.tube([tuple(a.lerp(b, t)) for t in (0, .5, 1)], .05, 6, 'grey')
            for i in range(n):
                s, t = i/n, (i+1)/n
                for k in range(3): m = (k+1) % 3; M_.rod(tuple(g[k].lerp(e[k], s)), tuple(g[m].lerp(e[m], t if i % 2 else s+0 if False else t)), .02, 4, 'grey'); M_.rod(tuple(g[k].lerp(e[k], t)), tuple(g[m].lerp(e[m], t)), .018, 4, 'grey')
            M_.tube([tuple(tip-Vector((sg*.2, 0, 0))), tuple(tip+Vector((sg*2.2, -.12, 0)))], .04, 6, 'grey')
            for t, h in ((.62, 1.0), (.9, 1.7)): c = g[0].lerp(e[0], t); M_.tube([(c.x, c.y-.1, z-h), (c.x, c.y-.05, z), (c.x, c.y-.1, z+h)], .035, 6, 'grey'); [M_.lathe([(.05, -.1), (.07, 0), (.05, .1)], c.x, c.y-.16, z+q*h*.92, 'y', 8, 'dark') for q in (-1, 1)]
            # the hinge it turns down on, its winch, the strut that holds it off
            w = XW(z, 17.5); y1 = GAL(z)-.1; M_.box(.9, .8, 1.5, sg*(x0-.1), y0-.05, z, .05, 'grey'); M_.cyl(.13, 1.7, sg*(x0+.2), y0, z, 'z', 14, .02, 'dark'); [M_.front([(sg*(w-.02), y0-.35), (sg*(x0+.25), y0-.35), (sg*(x0+.25), y0-.6), (sg*(w-.02), y0-3.4)][::sg], .08, z+q*.55, mat='grey') for q in (-1, 1)]
            c = g[1].lerp(e[1], .42); [M_.rod((sg*(w+.0), y0-3.6, z+q*.5), (c.x, c.y+.05, z+q*.25), .045, 6, 'grey') for q in (-1, 1)]; M_.rod((sg*(x0+.0), y0+.75, z), tuple(g[0].lerp(e[0], .55)), .012, 4, 'rail'); M_.cyl(.22, .5, sg*(x0-.2), GAL(z)+.55, z+1.4, 'z', 16, .02, 'dark'); M_.box(.5, .5, .7, sg*(x0-.2), GAL(z)+.25, z+1.4, .03, 'grey')


# ---- the recesses in her sides ------------------------------------------------------------------------------------------------------------------------------------
def recesses(out):
    B = P('Recesses'); out.append(B)
    for sg in (1, -1):
        for a, b, l0, l1, d in OPEN[sg]:
            m = (a+b)/2; y0, y1 = LV[l0](m)+(.04 if not l0 else 0), LV[l1](m); xo = min(XW(z, y) for z in (a, m, b) for y in (y0, y1)); xi = xo-d; X = 'x+' if sg > 0 else 'x-'
            if b-a > 3.5:
                lines_on(B, side([(XW(z, y0)-.14, z) for z in run_(a+.1, b-.1, 2.4)], sg), y0, every=1.9)
                for i, z in enumerate(run_(a+1.2, b-1.2, 2.0)): (B.door(sg*xi, y0+.12, z, X, .7, 1.55) if i % 3 == 1 else B.port(sg*xi, y0+1.25, z, X, .16))
                for y in ((y1-.35, y1-.55) if y1-y0 > 2.4 else (y1-.25,)): B.tube([(sg*(xi+.12), y, a+.1), (sg*(xi+.12), y, b-.1)], .05, 6, 'grey')
            if d == 3.0:                                                                # her boats abreast her hangars: a cutter on its chocks, its davits folded in, the gear of them
                zc = m-.4; x = xo-1.25; cradle(B, sg*x, y0, zc, 8.6, .5); B.whaleboat(sg*x, y0+1.1, zc, 9.0, 2.35, 1.1, yaw=0, cover=True, gripes=(-2.6, 2.6))
                for e in (-3.9, 3.9): xb = xo-.22; B.lathe([(.26, 0), (.26, .1), (.16, .3), (.13, 1.2), (0, 1.2)], sg*xb, y0, zc+e, 'y', 14, 'grey'); B.tube([(sg*xb, y0+.6, zc+e), (sg*xb, y0+2.5, zc+e), (sg*(xb-.12), y0+2.95, zc+e*.985), (sg*(xb-.6), y0+3.2, zc+e*.96), (sg*(xb-1.0), y0+3.15, zc+e*.94)], .1, 10, 'grey'); B.cube(.14, .26, .14, sg*(xb-1.0), y0+3.0, zc+e*.94, 'dark'); [B.rod((sg*(xb-1.0+q), y0+2.9, zc+e*.94), (sg*(xb-1.0+q), y0+1.9, zc+e*.94), .013, 4, 'rail') for q in (-.05, .05)]
                hosereel(B, sg*(xi+.45), y0, b-.9, sg*pi/2, .34, .5); B.locker(sg*(xi+.35), y0, a+1.3, 1.4, 1.0, .5, sg*pi/2, 'grey'); mushroom(B, sg*(xo-.6), y0, b-1.0, .3, .9)
            elif b-a > 3.5:
                for i, z in enumerate(run_(a+2.2, b-2.2, 3.0)): B.locker(sg*(xi+.3), y0, z, 1.1, .8, .45, sg*pi/2, 'grey') if i % 2 else valve(B, sg*(xi+.04), y0+.9, z, sg*pi/2)
            else: B.tube([(sg*(XW(m, y0)-.1), y0+.95, a+.05), (sg*(XW(m, y0)-.1), y0+.95, b-.05)], .02, 5, 'rail'); B.port(sg*xi, y0+1.1, m, X, .17)


# ---- her stern: her boats under the after end of her flight deck, the arches that carry it ----------------------------------------------------------------------------
def after_deck(out):
    F = P('After_Deck'); out.append(F); Q = P('Stern_Pillars'); Q.crease = 40; out.append(Q); u = lambda x, z: MD(x, z); z = HB-.01; v = 8.1
    for sg in (1, -1):
        for zz, d in APIL: x = ME(zz)-.75; column(Q, (sg*x, u(x, zz)-.03, zz), (sg*(x+.7), U(zz)-1.2, zz), .8, d, 2.3)
        for (a, _), (b, _) in zip(APIL, APIL[1:]): xa, xb = ME(a)-.3, ME(b)-.3; Q.beam((sg*xa, U(a)-1.0, a), (sg*xb, U(b)-1.0, b), .2, .9, 'grey')
        x = ME(-101)-.35; Q.beam((sg*x, U(-101)-1.0, HB), (sg*(ME(-105)-.3), U(-105)-1.0, -105.2), .2, .9, 'grey')
        # her after hangar wall: doors, scuttles, louvres, a gallery across it, ladders
        with F.at(T(0, 0, z) @ RY(pi)):
            for x_, y in ((2.6, v+.12), (6.6, v+.12), (3.4, 13.62), (7.2, 13.62)): F.door(sg*x_, y, 0, 'z+', .76, 1.68)
            for x_, y in ((3.8, 9.9), (5.2, 9.9), (1.0, 12.5), (2.6, 12.5), (4.4, 12.5), (6.2, 12.5), (1.6, 14.9), (4.8, 14.9), (5.9, 14.9), (8.6, 14.9), (1.2, 17.2), (3.0, 17.2), (4.8, 17.2), (6.6, 17.2), (8.4, 17.2)): F.port(sg*x_, y, 0, 'z+', .18)
            F.push(T(sg*7.9, 11.6, 0)); F.box(1.5, 1.0, .12, 0, 0, .04, .03, 'grey'); [F.cube(1.3, .05, .05, 0, -.4+.115*k, .115, 'dark') for k in range(8)]; F.pop(); F.rungs(sg*8.8, 8.5, 13.4, 0, 'z+', .42, .33, .12); F.rungs(sg*9.4, 13.7, 17.6, 0, 'z+', .42, .33, .12); F.tube([(sg*.5, 11.9, .07), (sg*.5, 18.4, .07)], .06, 6, 'grey')
        F.stairs((sg*4.4, v, z-.8), (sg*7.4, 13.5, z-.8), .62) if False else None
        lines_on(F, side([(ME(z_)-.12, z_) for z_ in run_(ZB+.3, HB, 2.2)], sg), lambda x, z: MD(x, z)-.01, every=1.8)
        for z_, w, r, hh in ((-100.2, 7.6, .36, 1.0), (-109.8, 6.9, .34, .95), (-117.0, 2.4, .32, .9)): mushroom(F, sg*w, u(w, z_), z_, r, hh)
        hatch(F, sg*1.6, u(1.6, -119.6), -119.4, .95, 1.4); hosereel(F, sg*5.0, u(5, -99.0), -99.0, 0, .42, .66); F.locker(sg*7.4, u(7, -98.6), -98.6, 1.4, 1.0, .5, pi, 'grey')
        # the platform hung under her deck where the crane's winch stands
        x = 5.6; y = U(-111.5)-3.3; F.slab(*sorted((sg*(x-1.4), sg*(x+1.4))), y-.08, y, -112.9, -110.2, 'dark'); [F.rod((sg*(x+a), y, z_), (sg*(x+a), U(z_)-.4, z_), .06, 6, 'grey') for a in (-1.3, 1.3) for z_ in (-112.8, -110.3)]; lines_on(F, [(sg*(x-1.35), -110.25), (sg*(x-1.35), -112.85), (sg*(x+1.35), -112.85), (sg*(x+1.35), -110.25)][::-sg], y, every=1.2); F.cyl(.36, 1.1, sg*x, y+.72, -111.5, 'x', 20, .03, 'dark'); [F.lathe([(.46, -.04), (.46, .04), (0, .04)], sg*x+q*.6, y+.72, -111.5, 'x', 20, 'grey') for q in (-1, 1)]; F.box(1.6, .3, 1.0, sg*x, y+.16, -111.5, .03, 'grey')
        # the crane's jib, folded along under her deck's edge
        z0, z1 = -101.5, -114.5; xe = E(sg, -108)+.75; a = [Vector((sg*(xe+q), FDY(z0)-1.35, z0)) for q in (-.3, .3)]; b = [Vector((sg*(xe+q), FDY(z1)-1.35, z1)) for q in (-.1, .1)]; n = 12
        for c, d in zip(a, b):
            for h0, h1 in ((0, 0), (-.7, -.24)): F.tube([tuple(c+Vector((0, h0, 0))), tuple(d+Vector((0, h1, 0)))], .05, 6, 'grey')
            for i in range(n): s, t = i/n, (i+1)/n; F.rod(tuple(c.lerp(d, s)+Vector((0, lerp(-.7, -.24, s) if i % 2 else 0, 0))), tuple(c.lerp(d, t)+Vector((0, 0 if i % 2 else lerp(-.7, -.24, t), 0))), .025, 4, 'grey')
        for i in range(n+1): t = i/n; F.rod(tuple(a[0].lerp(b[0], t)), tuple(a[1].lerp(b[1], t)), .02, 4, 'grey')
        F.lathe([(.5, -1.6), (.5, .3), (.42, .36), (0, .36)], sg*(xe-.05), FDY(z0)-1.5, z0+.7, 'y', 22, 'grey'); [F.beam((sg*(E(sg, z_)-.6), U(z_)-.3, z_), (sg*(xe+.35), U(z_)-.95-.0, z_), .1, .16, 'grey') for z_ in (z0-.5, -106.0, -110.0, z1+.5)]; F.front([(sg*(E(sg, z0)-1.0), U(z0)), (sg*(xe-.1), FDY(z0)-3.1), (sg*(xe-.1), FDY(z0)-1.4), (sg*(E(sg, z0)-1.0), U(z0))][:3][::sg], .1, z0+.7, mat='grey')
    with F.at(T(0, 0, z) @ RY(pi)):                                                      # the great roller door in its middle, over the boats
        F.box(3.4, 3.1, .1, 0, v+1.6, .03, .03, 'grey') if False else None; F.cube(1.0, 1.0, .02, 0, v+.0, -.4, 'grey') if False else None
        for x in (-1.45, 1.45): F.beam((x, v, .06), (x, v+3.0, .06), .16, .12, 'grey')
        F.beam((-1.5, v+3.05, .1), (1.5, v+3.05, .1), .34, .22, 'grey'); [F.cube(2.76, .2, .05, 0, v+.14+.235*k, .03, 'grey') for k in range(12)]
        for y in (11.7, 15.6, 17.8): F.tube([(-10.3, y, .02), (10.3, y, .02)], .035, 5, 'grey')
    w = 10.2; deck_plate(F, [(w, z), (w, z-1.2), (-w, z-1.2), (-w, z)][::-1], 13.5, .08, 'dark'); lines_on(F, [(-w+.05, z-1.15), (w-.05, z-1.15)], 13.5, every=1.7); [F.beam((x, 13.42, z-1.1), (x, 12.4, z-.02), .07, .1, 'grey') for x in run_(-w+.3, w-.3, 2.0)]


def boats(out):
    B = P('Boats'); out.append(B); y = 8.12
    for x, z, L_, W_, k in ((2.15, -106.4, 11.6, 2.9, 'bee'), (-2.15, -106.4, 11.6, 2.9, 'bee'), (5.6, -106.8, 10.4, 2.7, 'launch'), (-5.6, -106.8, 10.4, 2.7, 'launch')):
        v = y+.55; cradle(B, x, y, z, L_-.4, .55)
        if k == 'bee': seabee(B, x, v, z, L_, W_, 1.5)
        else: us.launch(B, x, v, z, L_, W_, 1.45, cover=x > 0)
        [B.tube([(x-W_/2-.05, y+.1, z+e), (x-W_/2+.1, v+1.4, z+e), (x+W_/2-.1, v+1.4, z+e), (x+W_/2+.05, y+.1, z+e)], .014, 4, 'rail') for e in (-L_*.3, L_*.3)] if k != 'bee' else None
    for x in (1.9, -1.9): cradle(B, x, y, -116.0, 6.4, .5); B.whaleboat(x, y+1.05, -116.0, 7.6, 2.1, 1.0, yaw=0, cover=x > 0, gripes=(-2.2, 2.2))


# ---- her quarterdeck, a deck lower at her very stern -------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); z = ZB; w = L.half(z, 6.8); y0, y1 = 5.38, UPY(z)
    q = [ME(z)*(1-k/5)-.01*(k < 1) for k in range(11)]; q[-1] = -q[0]; F.front([(-L.half(z, y0)+.01, y0), (L.half(z, y0)-.01, y0), (L.half(z, 6.8)-.01, 6.8)]+[(x, MD(x, z+.01)+.01) for x in q]+[(-L.half(z, 6.8)+.01, 6.8)], .05, z+.02, mat='grey')
    with F.at(T(0, 0, z-.01) @ RY(pi)):
        for q in (-1, 1): F.door(q*1.6, y0+.12, 0, 'z+', .72, 1.6); F.port(q*2.8, 6.9, 0, 'z+', .17); F.port(q*4.0, 6.9, 0, 'z+', .17); F.port(q*.6, 6.9, 0, 'z+', .17)
    v = lambda x, z: MD(x, z)
    for sg in (1, -1):
        lines_on(F, side([(ME(e)-.12, e) for e in (-129.7, -129.2, -128.4, -127.4, -126.2, -125.0, -123.6, -122.2)], sg), lambda x, z: v(x, z)-.01, every=1.5)
        F.stairs((sg*4.9, 5.42, -124.2), (sg*4.9, y1+.02, -121.9), .66); bitt(F, sg*3.6, v(3.6, -126.4), -126.4, sg*.4, .16, .55, .85); chock(F, sg*(ME(-127.6)-.24), v(3, -127.6), -127.6, sg*.75, 1.0, .42); mushroom(F, sg*2.4, v(2.4, -124.2), -124.2, .3, .85)
        z_ = -128.5; x = 1.7; F.push(T(sg*x, v(x, z_), z_) @ RY(-sg*.5)); F.lathe([(.36, -.55), (.38, -.5), (.38, .5), (.36, .55), (0, .56)], 0, .55, 0, 'z', 18, 'grey'); F.lathe([(0, -.56), (.36, -.55)], 0, .55, 0, 'z', 18, 'grey'); [F.beam((-.4, .1, k), (.4, .1, k), .08, .2, 'grey') for k in (-.35, .35)]; F.pop()                  # her smoke floats
    F.lathe([(.86, -.03), (.86, .07), (.68, .13), (.54, .24), (.42, .36), (.38, .72), (.44, .94), (.62, 1.08), (.62, 1.2), (.5, 1.3), (0, 1.32)], 0, v(0, -126.0), -126.0, 'y', 30, 'grey')
    z = -129.6; b = v(0, z); F.tube([(.35, b, z), (.35, b+3.9, z-1.5)], .05, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], .35, b+3.9, z-1.5, 'y', 10, 'grey'); [F.rod((.35+q*.6, b, z+.8), (.35, b+1.6, z-.6), .026, 5, 'grey') for q in (-1, 1)]
    F.lathe([(.18, 0), (.18, .3), (0, .36)], 0, 6.4, -130.2, '-z', 14, 'glass'); F.box(.4, .4, .3, 0, 6.4, -130.1, .03, 'grey') if False else None


PARTS = [underwater, on_side, casemates, hangar_walls, wall_fittings, flight_deck, deck_edges, forecastle, gallery, tubs, sponsons, funnel, small_funnel, casing, island, compass_bridge, island_top, signal_mast, wireless_masts, recesses, after_deck, boats, quarterdeck]
