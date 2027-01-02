"""(Remodeled) Steel Currents: Naval Battles. USS Missouri (BB-63) as she was in 1991: her nine 16-inch guns, six of her ten 5-inch twins, four Phalanx, eight armoured boxes of Tomahawks, sixteen Harpoons.

Her hull and what is under water are the Iowa's (iowa.py, off the Navy's booklet of general plans for the Missouri herself). All that stands on her main deck is missouri_up.py, traced off the owner's pictures of her."""
import iowa as I
from iowa import *
from usn_modern import *
from usn_modern import phalanx, abl
import usn_modern as um, superbb as sb
from usn_walls import Wall
from fine import framed, screen, louvre, grating, steam, cage, big_glasses
from usn_late import Line
from usn_decks import nose as nose2
import usn_decks as uv
from usn_fine import mk37f, mk38f

none = lambda *a, **k: None
import missouri_up as up
from keels import keels
globals().pop('FIT', None)                                                                              # clean plate: nothing hung on her but what the pictures have
S1, S2, S3, S5 = up.S1, up.S2, up.S3, up.S5; PX, BOX = up.PX, up.BOX
UPP_ = [(9.35, 8.5, 0)]; LOW_ = [(13.35, .35, 0), (13.4, -23.6, pi)]                              # her 5-inch: across, along, the bearing each is stowed on
TT = [(55.5, y(55.5)), (74.0, y(64.1)), (160.8, y(58.9))]
SEATS = [('t406c3', 'Turret_1', 0, TT[0][1], Z(TT[0][0]), 0), ('t406c3', 'Turret_2', 0, TT[1][1], Z(TT[1][0]), 0), ('t406c3m', 'Turret_3', 0, TT[2][1], Z(TT[2][0]), pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(UPP_): SEATS.append(('s38t', f'Five_{s}1', sg*x, S2+.02, z, sg*a))
    for i, (x, z, a) in enumerate(LOW_): SEATS.append(('s38t', f'Five_{s}{i+2}', sg*x, S1+.02, z, a))
    for i, (x, v, z) in enumerate(PX): SEATS.append(('cwp', f'Phalanx_{s}{i+1}', sg*x, v, z, sg*pi/2))
    for i, (x, v, z, a) in enumerate(BOX): SEATS.append(('abl', f'Box_{s}{i+1}', sg*x, v, z, sg*a))
KINDS = {**{k: us.KINDS[k] for k in ('t406c3', 's38t')}, 't406c3m': us.KINDS['t406c3'], 'cwp': um.KINDS['cwp'], 'abl': um.KINDS['abl']}
SHEET = {'more': {'cwp': 'ciws: true'}, 'main': ['t406c3', 't406c3m'], 'sec': ['s38t'], 'names': ['A', 'B', 'Y'], 'aa': [('cwp', 'Phalanx CIWS', 20, .02, 1800, 'ciws', (-.44, 1.4), ['Her four Phalanx.'])]}
VIEWS = {**I.VIEWS, 'missiles': ((40, 30, -8), (0, 14, -24), 36), 'missiles2': ((-34, 32, -62), (0, 13, -34), 40), 'front': ((0, 26, 82), (0, 19, 20), 34), 'topmast': ((40, 42, 34), (0, 36, 0), 34), 'aftmast': ((-36, 36, -64), (0, 28, -34), 40),
         'quarter2': ((-34, 26, -146), (0, 6, -112), 46), 'bow3': ((-24, 18, 144), (0, 7, 106), 40), 'wing': ((30, 24, 32), (3, 15, 12), 40), 'wing2': ((26, 26, -22), (3, 16, 0), 40), 'low': ((36, 14, 30), (6, 9, 4), 44), 'low2': ((38, 15, -48), (6, 9, -30), 46)}
LAMPS = []; HARPOONS = up.HARPOONS


def less(fn, *a, skip=(), noop=(), **sub):
    """Draw one of the Iowa's own pieces without what the yard took out of her: `noop` names what is not drawn, `skip` which stairs, walls and brackets, `sub` puts another shape in a name's place."""
    keep = {k: getattr(I, k) for k in (*noop, *sub, 'rails', 'bracket')}; S, W = P.stairs, P.wall; gone = lambda h: h[2] < .8 or 2.6 < h[2] < 2.85 or 2.9 < h[2] < 5 and False or h[2] > 5
    try:
        for k in noop: setattr(I, k, none)
        for k, v in sub.items(): setattr(I, k, v)
        I.rails = lambda p, pts, v, holes=(), **k: rails(p, pts, v, holes=[h for h in holes if gone(h)], **k)
        I.bracket = lambda p, a_, b_, *r, **k: None if 'bracket' in skip and skip['bracket'](a_, b_) else bracket(p, a_, b_, *r, **k)
        if 'stairs' in skip: P.stairs = lambda s, a_, b_, *r, **k: None if skip['stairs'](a_, b_) else S(s, a_, b_, *r, **k)
        if 'wall' in skip: P.wall = lambda s, pts, *r, **k: None if skip['wall'](pts) else W(s, pts, *r, **k)
        return fn(*a)
    finally:
        P.stairs, P.wall = S, W
        for k, v in keep.items(): setattr(I, k, v)


WAR = ('raft_rack', 'oerlikon_seat', 'light_shield', 'mk51', 'mk22', 'seat4', 'lockers', 'five_drill')


def bare(b, g):
    """Her triple turret with the war's floats taken off its flanks."""
    keep = bb.raft_flat; bb.raft_flat = none
    try: return us.KINDS['t406c3'][0](b, g)
    finally: bb.raft_flat = keep


def geared(s, F, chocks=(), bitts=(), vents=(), nets=(), rafts=()): return GEAR(s, F, chocks, bitts, vents)
GEAR = Deck.gear


def build():
    Deck.gear = geared; KINDS['t406c3'] = KINDS['t406c3m'] = (bare, 3)
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'wood' if -39.7 < z < 102.0 else 'deck'); H.crease = 40; out.append(H)
    less(I.underwater, out, bilge_keel=lambda p, L_, *a, **k: keels(p, L_, 20.6, -55.0, -10.9, -4.0, 1.05)); less(side, out); eyes(out)
    B = P('Barbettes'); out.append(B); I.K_.barbette(B, 74.0, TT[1][1], 5.95, 5.72); I.K_.barbette(B, 160.8, TT[2][1], 5.72)
    up.houses(out, MD); up.front(out); up.stages(out); up.tower(out); up.funnels(out); up.foremast(out); up.mainmast(out); up.missiles(out); up.after(out); up.along(out, MD); quarterdeck(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t406c3': 30, 't406c3m': 30, 's38t': 30, 'cwp': 34, 'abl': 30})


# ---- her forecastle -----------------------------------------------------------------------------------------------------------------------------------------------------------
def side(out):
    """Her side as the pictures have it: draught marks' bar at her stem and her waterway bar, and nothing else hung on it."""
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y(h), L.z(L.stem(h))+.02) for h in (3, 7, 12, 18, 24, 30, 35, 41, 45, 50, 55.4, 60, 64, 68)], .09, 8, 'hull')
    for sg in (1, -1): F.tube([(sg*(ME(z)+.014), L.sheer(z)+.014, z) for z in [lerp(Z(215.6), Z(-4.2), i/110) for i in range(111)]], .06, 6, 'grey')


def eyes(out):
    less(I.forecastle, out, noop=WAR+('tub', 'ready_box'), skip={'wall': lambda p: len(p) == 2})
    # the flared bulwark round her stem, steps down either side of its open after end
    B = P('Bow_Bulwark'); B.crease = 40; out.append(B); ZE = 130.9; H_ = 1.5; d = lambda z: MD(0, z); n = 14; W = 2.7
    half = [(W*math.cos(t)**.62 if t < pi/2-.001 else 0, ZE+4.4*math.sin(t)) for t in [pi/2*i/n for i in range(n+1)]]; pl = half+[(-x, z) for x, z in half[-2::-1]]; N = len(pl)
    row = lambda k, o, h: [(x*k, d(z)+h, ZE+(z-ZE)*o) for x, z in pl]; hull = [(math.copysign(min(abs(x), ME(min(z, 135.0))), x)*.97, d(z)-.5, min(z, 135.1)-.05) for x, z in pl]
    rr = [hull, row(.95, .985, -.2), row(1.0, 1.0, .25), row(1.03, 1.012, H_), row(1.0, .998, H_), row(.97, .985, .03)]; B.add([q for r_ in rr for q in r_], [(k*N+i, k*N+i+1, (k+1)*N+i+1, (k+1)*N+i) for k in range(5) for i in range(N-1)], 'grey'); B.tube(row(1.03, 1.012, H_), .05, 6, 'grey'); B.prism([(x*.98, z) for x, z in pl][::-1] if False else [(x*.98, z-.02) for x, z in pl], d(ZE)+.02, d(ZE)+.05, 'deck', bottom=False) if False else None
    for s in (1, -1):
        a = [(s*(W-.1), d(ZE)-.3, ZE), (s*(W+.07), d(ZE)+H_, ZE), (s*(W+.03), d(ZE)+.7, ZE-.9), (s*(ME(ZE-1.8)-.02), d(ZE-1.8)-.02, ZE-1.8)]; up.pane(B, a if s < 0 else a[::-1], .06, 'grey'); B.beam((s*(W-.1), d(ZE), ZE), (s*(W+.16), d(ZE)+H_, ZE), .1, .1, 'grey'); B.box(.9, .75, .9, s*(W-.5), d(ZE)+1.05, ZE+.1, .05, 'grey')
    F = P('Bow_Aerial'); F.crease = 32; out.append(F); z = 111.0; top = MD(0, 111.0)+2.95
    # four bowed legs, a flat top on them, a drum, the splayed foot of the pole, the cage of wires about it
    for sx in (1, -1):
        for sz in (1, -1):
            x0, z0 = sx*2.2, z+sz*2.75; F.tube(fine.bend([(x0, MD(x0, z0)-.05, z0), (sx*2.15, top-.35, z+sz*2.6), (sx*1.6, top, z+sz*2.3)], 1.0, 6), .15, 10, 'grey')
        F.rod((sx*2.2, MD(2, z)+.3, z-2.75), (sx*2.15, top-.5, z+2.6), .085, 7, 'grey'); F.rod((sx*2.2, MD(2, z)+.3, z+2.75), (sx*2.15, top-.5, z-2.6), .085, 7, 'grey'); F.rod((sx*1.7, top, z-2.4), (sx*1.7, top, z+2.4), .12, 9, 'grey')
    for e in (-2.4, -.8, .8, 2.4): F.rod((-1.7, top, z+e), (1.7, top, z+e), .1, 8, 'grey')
    F.prism([(-1.5, z-2.3), (-1.5, z+2.3), (1.5, z+2.3), (1.5, z-2.3)], top+.04, top+.12, 'grey'); F.lathe([(1.05, top+.1), (1.05, top+.95), (.95, top+1.0), (.5, top+1.05), (.24, top+2.4), (.16, top+2.8), (.16, top+10.0), (.26, top+10.05), (.26, top+10.2), (0, top+10.25)], 0, 0, z, 'y', 24, 'grey')
    n = 8; yr = top+3.35; R = 2.8; pts = [(R*math.cos(2*pi*i/n), yr, z+R*math.sin(2*pi*i/n)) for i in range(n)]; [F.rod((0, yr+.25, z), q, .045, 5, 'grey') for q in pts]; [F.rod(q, (q[0]*.42, top+9.9, z+(q[2]-z)*.42), .03, 4, 'grey') for q in pts]; [F.rod((0, top+9.9, z), (q[0]*.42, top+9.9, z+(q[2]-z)*.42), .035, 5, 'grey') for q in pts]; F.tube(pts, .025, 4, 'grey', closed=True)


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    """What lies on her steel quarterdeck abaft Turret 3: vents, hatches, a canister, the two big round tubs that held her last quads, the two small ones on their legs before them, her side booms."""
    F = P('Quarterdeck'); F.crease = 32; out.append(F)
    def vent(x, z, r, h): v = MD(x, z); F.lathe([(r*.86, 0), (r*.86, h*.55), (r, h*.6), (r, h*.95), (r*.9, h), (0, h+.02)], x, v, z, 'y', 24, 'grey'); F.ring(r*.88, .03, x, v+h*.3, z, 'y', 24, 4, 'grey')
    for x, z, rr, h in ((3.8, -98.9, 1.0, 1.75), (-1.0, -94.0, .72, 1.05), (.4, -91.3, .55, 1.0), (-4.2, -76.7, .85, 1.5), (8.1, -54.9, .7, .95), (10.5, -59.5, .9, 1.15), (3.5, -73.7, .9, 1.9)): vent(x, z, rr, h)
    def scuttle(x, z, a=1.5, b=1.0): v = MD(x, z); F.box(a, .34, b, x, v+.17, z, .05, 'grey'); F.cube(a*.5, .1, b*.5, x, v+.38, z, 'dark')
    for x, z in ((-1.3, -84.8), (-1.2, -95.7), (2.3, -103.2), (4.4, -59.6)): scuttle(x, z)
    for x, z in ((2.8, -85.4), (-1.6, -74.6), (8.9, -64.9)):
        v = MD(x, z); o = [(x-1.15, z-.9), (x-1.15, z+.9), (x+1.15, z+.9), (x+1.15, z-.9)]; F.wall(o, v-.02, v+.55, .07, 'grey', closed=True); scuttle(x, z, 1.3, .9)
    with F.at(T(-1.75, MD(0, -100)+.62, -100.0) @ RY(pi/2+.1)): F.lathe([(0, -2.0), (.3, -1.95), (.52, -1.7), (.6, -1.35), (.6, 1.35), (.52, 1.7), (.3, 1.95), (0, 2.0)], ax='x', seg=22, mat='grey'); [F.box(.14, .5, 1.1, q, -.38, 0, .03, 'grey') for q in (-1.1, 0, 1.1)]
    for x, z, a in ((3.7, -76.2, .4), (9.6, -70.4, .2)): us.hosereel(F, x, MD(x, z), z, a, .65, 1.0)
    for sg in (1, -1):
        for x, z in ((13.5, -92.0), (14.0, -66.0)): bitt(F, sg*x, MD(x, z), z, 0, .2, .7, 1.1)
        bitt(F, sg*.95, MD(1, -124.0), -124.0, 0, .2, .7, 1.1)
        for z in (-60.5, -75.5, -87.0, -98.5, -110.5, -121.0): x = ME(z)-.35; F.tube(fine.bend([(sg*x, MD(x, z), z-.75), (sg*x, MD(x, z)+.62, z-.55), (sg*x, MD(x, z)+.62, z+.55), (sg*x, MD(x, z), z+.75)], .22, 4), .13, 8, 'grey')
        # a big tub: its floor level with her deck, its side carried out past hers, a row of empty clip racks inside
        x, z = sg*4.75, -131.4; R = 2.95; v = MD(x, z); n = 48; F.lathe([(R, v+.5), (R, v-1.25), (R-.5, v-1.75), (R-.9, v-1.8)], x, 0, z, 'y', n, 'grey'); F.lathe([(R, v+.5), (R-.07, v+.5)], x, 0, z, 'y', n, 'grey'); F.lathe([(R-.07, v+.5), (R-.07, v+.07), (0, v+.07)], x, 0, z, 'y', n, 'grey'); F.lathe([(R-.08, v+.075), (0, v+.08)], x, 0, z, 'y', n, 'deck'); F.ring(R-.02, .05, x, v+.5, z, 'y', n, 6, 'grey')
        za = z+1.0; xa = L.half(za, v-3.9)-.15; C = lambda r, cx, cy, cz: [(cx+r*math.cos(2*pi*i/24), cy, cz+r*math.sin(2*pi*i/24)) for i in range(24)]          # the bracket under it, running in to a point on her side
        rr = [C(R-.55, x, v-1.75, z), C((R-.55)*.5, (x+xa)/2, v-2.9, (z+za)/2), C(.12, xa, v-3.9, za)]; F.add([q for r_ in rr for q in r_], [(k*24+i, (k+1)*24+i, (k+1)*24+(i+1) % 24, k*24+(i+1) % 24) for k in range(2) for i in range(24)], 'grey')
        for i in range(30): a = 2*pi*i/30; put(F, T(x+(R-.2)*math.sin(a), v+.3, z+(R-.2)*math.cos(a)) @ RY(a), P.box, .4, .34, .2, 0, 0, 0, .03, 'grey')
        # a small one on four splayed legs, its ladder
        x, z = sg*3.95, -127.4; v = MD(x, z); u = v+1.35; F.lathe([(.85, u-.3), (1.14, u), (1.14, u+1.45), (1.08, u+1.45), (1.08, u+.06), (0, u+.06)], x, 0, z, 'y', 30, 'grey'); F.lathe([(0, u-.3), (.85, u-.3)], x, 0, z, 'y', 30, 'grey'); F.ring(1.12, .04, x, u+1.45, z, 'y', 30, 5, 'grey'); q = [(x+.95*math.cos(a), z+.95*math.sin(a)) for a in (pi/4, 3*pi/4, 5*pi/4, 7*pi/4)]
        for k, (a, b) in enumerate(q): c, e = q[(k+1) % 4]; F.rod((a, v-.02, b), (lerp(x, a, .75), u-.2, lerp(z, b, .75)), .06, 7, 'grey'); F.rod((a, v+.15, b), (c, v+.15, e), .04, 6, 'grey')
        F.rungs(x, v+.1, u+1.4, z-1.16, 'z-', .4, .33, .1)
        # a boom triced up along her side, two lengths of it on brackets
        h = lambda z: MD(ME(z), z)-.75; e = lambda z: L.half(z, h(z))+.28
        for za, zb in ((-91.5, -104.0), (-99.5, -117.0)): w = .0 if za > -95 else .42; F.tube([(sg*(e(z)+w), h(z)-w*.6, z) for z in [lerp(za, zb, i/8) for i in range(9)]], .17, 10, 'grey'); [F.beam((sg*(e(z)-.5), h(z)-w*.6, z), (sg*(e(z)+w), h(z)-w*.6, z), .14, .2, 'grey') for z in (lerp(za, zb, .12), lerp(za, zb, .85))]
    I.K_.lines(F, 209.0, 150.0, 1.8)
    o = [(ME(Z(f))-.12, Z(f)) for f in (214.9, 215.5, 216.0, 216.3)]; lines_on(F, o+[(0, Z(216.42))]+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.5)


