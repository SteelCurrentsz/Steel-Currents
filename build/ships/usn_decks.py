"""Steel Currents: Naval Battles. What the American big ships of the war carried on their sides, their
forecastles and their quarterdecks alike, laid on any hull written in metres (metre_lines.py):
`Ship(L, f, camber)` holds her lines and puts her ground tackle, lifelines, hatches, floats and
the light guns' screens where she had them. z from the middle of her length, x to port."""
from usn_walls import *
from hullform import number
from parts import anchor, bilge_keel, rudder
import usn_fine as uf

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
M = mirror


def scoop(c, r, x, n=9):
    """The cut a wall at `x` takes round a mounting at c, aft to forward."""
    A = math.acos((x-c[0])/-r); return [(c[0]-r*math.cos(t), c[1]+r*math.sin(t)) for t in [lerp(-A, A, i/n) for i in range(n+1)]]


def nose(w, z0, z1, n=12): return [(w*math.cos(t), z0+(z1-z0)*math.sin(t)) for t in [pi/2*i/n for i in range(n)]]+[(0, z1)]


def around(c, r, a0, a1, n=14):
    """An arc round c, from its after side outboard: bearings from aft."""
    return [(c[0]+r*math.sin(t), c[1]-r*math.cos(t)) for t in [lerp(a0, a1, i/n) for i in range(n+1)]]


def voice(p, x, y, z):
    for k in (0, 1): p.tube([(x+.13*k, y, z), (x+.13*k, y+1.05, z), (x+.13*k, y+1.2, z+.13)], .03, 6, 'brass'); p.lathe([(.03, 0), (.075, .12)], x+.13*k, y+1.2, z+.13, 'z', 8, 'brass')


def boat_covered(p, x, y, z, L=6.0, B=1.9, H=.8): chocks(p, x, y, z, L, B, H, 0, .35); open_boat(p, x, y+.35, z, L, B, H, 0, cover=True, inside=False, oars=False)


def floats(p, x, y, z, yaw=0.0, n=2, w=1.6, l=3.0):
    """Carley floats stacked flat on a deck, lashed down."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for k in range(n): raft_flat(p, 0, .25+.42*k, 0, w, l, .2)
        [p.tube([(-w/2-.06, .02, e), (-w/2-.02, .45*n, e), (w/2+.02, .45*n, e), (w/2+.06, .02, e)], .014, 4, 'canvas') for e in (-l*.24, l*.24)]


def cone_house(p, x, y0, y1, z, r0, r1, n=32, mat='grey'):
    """A drum that spreads from r0 at its foot to a tub of r1 at its head."""
    p.lathe([(r0, 0), (r0, (y1-y0)*.55), (r1-.06, y1-y0-.12)], x, y0, z, 'y', n, mat)


class Ship:
    def __init__(s, L, f, cam=.018): s.L, s.f, s.cam, s.K = L, f, cam, Deck(L, cam); s.MD, s.ME = s.K.MD, s.K.ME; s.F = lambda *z: tuple(f(q) for q in z)

    # ---- on her side
    def on_side(s, F, sg, z, v, fn):
        """Something set flat on her plating."""
        L = s.L; x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.12)-L.half(z, v-.12)
        with F.at(T(sg*x, v, z) @ RY(sg*(pi/2+math.atan2(dz, .4))) @ RX(math.atan2(dy, .24))): fn()
    def side(s, F, z0, z1, ports=(), steps=(), guard=(), stem=(), cable=None, scuppers=11, strakes=()):
        """Her stem bar, the strake at her deck's edge, scuttles [(from, to, step, how far under her deck)], step irons, guard spars, her degaussing cable (y, z0, z1), scuppers."""
        L = s.L
        if stem: F.tube([(0, v, L.z(L.stem((v-L.base)/FT))+.02) for v in [lerp(stem[0], stem[-1], i/44) for i in range(45)]], .085, 8, 'hull')
        for sg in (1, -1):
            n = int((z1-z0)/1.7); F.tube([(sg*(s.ME(z)+.014), L.sheer(z)+.014, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], .06, 6, 'grey')
            for a, b, d, u in ports:
                z = a
                while z <= b: s.on_side(F, sg, z, L.sheer(z)-u, lambda: F.port(0, 0, .004, 0, .16)); z += d
            for z in steps:
                v = 1.4; h1 = L.sheer(z)-.35
                while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
            z = z0+6
            while z < z1-6: h = L.sheer(z); F.tube([(sg*(L.half(z, h-.5)-.05), h-.5, z), (sg*(L.half(z, h-.5)+.1), h-.56, z), (sg*(L.half(z, h-1.35)+.09), h-1.35, z)], .06, 6, 'grey'); z += scuppers
            for a, b in guard: v = lambda z: L.sheer(z)-.85; q_ = [(sg*(L.half(z, v(z))+.2), v(z), z) for z in [lerp(a, b, i/6) for i in range(7)]]; F.tube(q_, .14, 10, 'wood'); [F.cube(.4, .12, .16, q_[k][0]-sg*.12, q_[k][1]-.16, q_[k][2], 'grey') for k in (0, 3, 6)]
            if cable: v, a, b = cable; n = int((b-a)/1.6); F.tube([(sg*(L.half(z, v)+.012), v, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], 1, mat='grey', sq=(.17, .05))
            for v, a, b in strakes: n = int((b-a)/1.6); F.tube([(sg*(L.half(z, v)+.004), v, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], .022, 4, 'grey')
    def numbers(s, out, text, *at):
        N = P('Hull_Number'); N.solid = True; out.append(N); [number(N, s.L, text, z, y, h, lift=.03) for z, y, h in at]

    # ---- her ground tackle
    def tackle(s, F, hawse, windlass, stops, small=None, x0=1.2, x1=1.4, r=.082, k=1.0):
        """Her two chains from her deck's hawse pipes to their windlasses, the stoppers on them, the steel they lie on, the capstans; `small`: (x, z) of a warping capstan each side."""
        MD = s.MD
        for sg in (1, -1):
            h, w = (sg*x0, hawse), (sg*x1, windlass+1.7); n = max(12, int((hawse-windlass)/.75)); F.cable([(lerp(h[0], w[0], i/n), MD(1, lerp(h[1], w[1], i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*(x1+.01), MD(0, windlass+.5)+.5, windlass+.6)], r)
            F.lathe([(.55*k, 0), (.55*k, .16), (.38*k, .28), (.25*k, .28), (.25*k, .02), (0, .02)], h[0], MD(1, hawse+.2), hawse+.2, 'y', 22, 'grey')
            for z in stops: x = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.46, .32, .95, x, MD(1, z)+.18, z, .04, 'grey'); F.beam((x, MD(1, z)+.3, z), (x, MD(1, z)+.62, z-.38), .08, .08, 'dark'); F.handwheel(.16, x+sg*.34, MD(1, z)+.36, z, ax='x', mat='dark', knob=False)
            for x, z, k_ in [(sg*(x1+.1), windlass, 1.2*k)]+([(sg*small[0], small[1], .7*k)] if small else []):
                v = MD(x, z); F.lathe([(a*k_, b*(.55+.45*k_)) for a, b in ((.86, -.03), (.86, .07), (.7, .12), (.58, .22), (.42, .34), (.38, .68), (.44, .92), (.62, 1.04), (.62, 1.16), (.5, 1.26), (0, 1.28))], x, v, z, 'y', 32, 'grey')
                for i in range(8): a = 2*pi*i/8; F.beam((x+.41*k_*math.cos(a), v+.3*k_, z+.41*k_*math.sin(a)), (x+.46*k_*math.cos(a), v+.9*k_, z+.46*k_*math.sin(a)), .07, .07, 'grey')
            n = 30; q_ = [(lerp(h[0], w[0], t), lerp(h[1]+.6, w[1]-1.2, t)) for t in [i/n for i in range(n+1)]]; F.add([(x+e, MD(x+e, z)+.016, z) for x, z in q_ for e in (-.6, .6)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'dark'); [F.tube([(x+e, MD(x+e, z)+.016, z) for x, z in q_], .025, 4, 'grey') for e in (-.6, .6)]
            for x, z in ((.7, windlass-2.2), (2.6, windlass-1.4)): F.lathe([(.13, 0), (.1, .78), (0, .8)], sg*x, MD(x, z), z, 'y', 12, 'grey'); F.handwheel(.28, sg*x, MD(x, z)+.9, z, ax='y', mat='dark', knob=False)
    def staffs(s, F, zj, zs, hj=6.0, hs=5.4, rake=1.3):
        """Her jack staff and her ensign staff."""
        MD = s.MD
        if zj is not None: b = MD(0, zj); F.tube([(0, b, zj), (0, b+hj, zj+.3)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, b+hj, zj+.3, 'y', 10, 'grey'); [F.rod((q*.8, b, zj-1.5), (0, b+hj*.43, zj+.1), .04, 6, 'grey') for q in (1, -1)]
        if zs is not None: b = MD(0, zs); F.tube([(0, b, zs), (0, b+hs, zs-rake)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, b+hs, zs-rake, 'y', 10, 'grey')
    def breakwater(s, F, z, w, d, h=.95, e=.85): low_screen(F, [(w*math.cos(t), z+d*math.sin(t)**e) for t in [pi*i/22 for i in range(23)]], s.MD, h, 1.2, .7)

    # ---- what stands about her decks, both sides alike: every list is of places on her port side
    def put(s, F, vents=(), hatches=(), mid=(), hoses=(), reels=(), geese=(), rafts=(), boxes=(), lockers=(), guns=(), vanes=()):
        """vents (x, z, r, h); hatches (x, z, w, l); mid (z, w, l) on her centreline; hoses, reels (x, z); geese (x, z); rafts (x, z, yaw, how many); boxes (x, z, yaw or None for outboard); lockers (x, z, l); guns (x, z)."""
        MD = s.MD
        for sg in (1, -1):
            for x, z, r, h in vents: mushroom(F, sg*x, MD(x, z), z, r, h)
            for x, z, w, l in hatches: hatch(F, sg*x, MD(x, z), z, w, l)
            for x, z in hoses: hosereel(F, sg*x, MD(x, z), z, sg*pi/2, .44, .7)
            for x, z in reels: wire_reel(F, sg*x, MD(x, z), z, sg*.2)
            for x, z in geese: vent_goose(F, sg*x, MD(x, z), z, 1.0, .13, 0)
            for x, z, a, n in rafts: floats(F, sg*x, MD(x, z), z, sg*a, n)
            for x, z, a in boxes: ready_box(F, sg*x, MD(x, z), z, 1.2, .85, .5, sg*pi/2 if a is None else sg*a)
            for x, z, l in lockers: F.locker(sg*x, MD(x, z), z, l, .95, .6, sg*pi/2, 'grey')
            for x, z in guns: oerlikon_seat(F, sg*x, MD(x, z), z)
            for x, z in vanes: paravane(F, sg*x, MD(x, z)+.5, z, pi)
        for z, w, l in mid: hatch(F, 0, MD(0, z), z, w, l)
    def screens(s, F, *lines_):
        for o in lines_: [low_screen(F, side(o, sg), s.MD) for sg in (1, -1)]
    def rails(s, F, *spans, step=1.7): [s.K.lines(F, s.f(a), s.f(b), step) for a, b in spans]
    def gear(s, F, chocks=(), bitts=(), nets=(), rafts=()): s.K.gear(F, s.F(*chocks), s.F(*bitts), (), nets=s.F(*nets), rafts=s.F(*rafts))
    def barbette(s, F, z, y, r, r1=None): s.K.barbette(F, s.f(z), y, r, r1)
    def pit(s, F, x, z, yaw=0.0, up=.3): [pit(F, sg*x, s.MD(x, z)+up, z, sg*yaw, 1.0, 1.1, 0, up) for sg in (1, -1)]
    def deck_quad(s, F, sg, x, z, r=2.72, gap=(-pi/2, D(40)), n=9, h=1.3, up=.06):
        """A quad's tub on her deck, its outer stays."""
        v = s.MD(x, z)+up; quad_pit(F, sg*x, z, v, r, gap, base=v-.6, h=h, n=n)
        for a in (-1.4, -.8, -.2, .4, 1.0, 1.6): F.push(T(sg*x, v, z) @ RY(sg*pi/2+a)); web(F, [(r+.3, -.1), (r+.1, 1.05), (r+.02, 1.05), (r+.02, -.1)], .05); F.pop()
    def hung_quad(s, F, sg, x, z, r=2.72, gap=(-pi/2+.5, D(44)), n=8, deep=3.1, stern=True):
        """A quad's tub that stands out over her side, her plating carried up under it."""
        L = s.L; v = s.MD(x, z)+.06; quad_pit(F, sg*x, z, v, r, gap, n=n); e_ = lambda a: x+r*math.sin(a)-L.half(z-r*math.cos(a), v-.12); on = [a for a in [pi*i/200 for i in range(201)] if L.z(L.stern((v-.1-L.base)/FT)) < z-r*math.cos(a) and e_(a) > 0]
        if len(on) < 4: return
        a0, a1 = on[0], on[-1]; rows = []
        for h, k in ((0.0, 1.0), (.16, .93), (.355, .78), (.58, .55), (.8, .28), (1, .0)):
            h *= deep; row = []
            for i in range(19): a = lerp(a0, a1, i/18); zm = z-r*(math.cos(a0)+math.cos(a1))/2; zz = zm+(z-r*math.cos(a)-zm)*(.42+.58*k); row.append((sg*(L.half(zz, v-.12-h)-.05+(max(0, e_(a))+.03)*k), v-.12-h, zz))
            rows.append(row)
        sheet(F, rows, 'grey', sg > 0)
    def turntable(s, F, x, z, r=1.75): [(F.lathe([(r, -.1), (r, .1), (r-.15, .14), (r-.15, .2), (0, .2)], sg*x, s.MD(x, z), z, 'y', 44, 'grey'), F.bolts(28, r-.07, sg*x, s.MD(x, z)+.1, z, r=.03)) for sg in (1, -1)]


# ---- funnels, turrets' roofs, masts -------------------------------------------------------------------------------------------------
def round_funnel(p, zc, hw, hl, y0, y1, sq=.3, lip=(.55, 1.6), plat=1.05, pipes_=((pi-.4, .14, 1.4), (pi+.05, .1, .7), (pi+.45, .15, 1.6)), ladder='z+', whips=True, every=1.5):
    """A funnel standing by itself: a tall oval pipe, its plates' laps and butts, the ring platform near its head, the hood over its mouth low aft and high forward, its bars, its steam pipes."""
    n = 44; O_ = oval(hw, hl, n, sq); R = lambda k, v: [(x*k, v, zc+q*k) for x, q in O_]; m = max(3, int((y1-y0)/2.6)); lv = [lerp(y0-.3, y1, i/m) for i in range(m+1)]; p.loft([R(1, v) for v in lv]+[R(1.02, y1+.3)], 'grey', caps=False)
    [p.tube(R(1.004, v), .024, 5, 'grey', closed=True) for v in lv[1:-1]]; ln = Line([(x, z) for x, _, z in R(1, 0)][::-1]+[(R(1, 0)[-1][0], R(1, 0)[-1][2])]); k = max(6, int(ln.L/every))
    for i in range(k):
        with p.at(ln.frame(ln.L*(i+.5)/k, 0)): strap(p, .1, y1-y0-.1, 0, (y0+y1)/2, -.012, .02)
    top = lambda q: y1+.3+lerp(lip[0], lip[1], (q/hl+1)/2); c0 = R(1.02, y1+.3); L_ = lambda s, d: [(x*s, top(q)+d, zc+q*s) for x, q in O_]; dn = [(x*.95, y1+.2, zc+q*.95) for x, q in O_]; p.loft([c0, L_(1.02, 0), L_(1.09, 0), L_(1.09, .12), L_(.97, .12)], 'grey', caps=False); p.loft([L_(.97, .12), dn], 'dark', caps=False); p.add(dn, [tuple(range(n))[::-1]], 'black')
    for t in (-.72, -.36, 0, .36, .72): x = hw*math.sqrt(1-t*t)*.96; p.beam((-x, top(hl*t)-.04, zc+hl*t), (x, top(hl*t)-.04, zc+hl*t), .05, .18, 'dark')
    for u in (-.45, 0, .45): p.beam((hw*u, top(-hl*.88)-.04, zc-hl*.88), (hw*u, top(hl*.88)-.04, zc+hl*.88), .05, .16, 'dark')
    if plat:
        g = [(x*(hw+plat)/hw, zc+q*(hl+plat)/hl) for x, q in O_]; deck_plate(p, g[::-1], y1-.2, .08, 'dark'); lines_on(p, [(a*.98, zc+(b-zc)*.98) for a, b in g+[g[0]]], y1-.2, h=1.0, every=1.3)
        for i in range(0, n, 4): x, q = O_[i]; w = math.atan2(x, q); p.push(T(x, y1-.28, zc+q) @ RY(w)); web(p, [(0, 0), (plat*.92, 0), (plat*.92, -.06), (0, -.9)][::-1], .04); p.pop()
    for t, r_, tp in pipes_:
        i = min(range(n), key=lambda j: abs(math.remainder(math.atan2(O_[j][0]/hw, O_[j][1]/hl)-t, 2*pi))); x, q = O_[i]; k = 1+(r_+.05)/math.hypot(x, q); steam(p, [(x*k, y0+.2, zc+q*k), (x*k, y1+tp*.7, zc+q*k), (x*k*.98, y1+tp+.2, zc+q*k*.98+.14)], r_, .2, 1.9, sec=9)
    if ladder: p.rungs(0, y0+.4, y1-.1, zc+(hl if ladder == 'z+' else -hl), ladder, .42, .34, .13)
    [(p.box(.8, .06, .6, s*.7, y1-2.2, zc+hl*.95+.2, .015, 'grey'), p.lathe([(.09, 0), (.09, .3), (.16, .5), (.16, .55), (0, .55)], s*.7, y1-2.17, zc+hl*.95+.25, 'y', 14, 'brass')) for s in (1, -1)]
    if whips and plat: [whip9(p, s*(hw+plat-.1), y1-.15, zc+e, 6.4) for s, e in ((1, .5), (-1, .5))]
    return O_, top


def pole_mast(p, y0, z, y1, r0, r1, foot=True, rungs='z-'):
    pole(p, (0, y0, z), (0, y1, z), table([(y0, r0), (y1, r1)]))
    if foot: p.lathe([(r0+.32, 0), (r0+.32, .06), (r0+.12, .12), (r0+.12, .24), (0, .24)], 0, y0, z, 'y', 22, 'grey')
    if rungs: p.rungs(0, y0+.5, y1-.3, z-(r0+r1)/2 if rungs == 'z-' else z+(r0+r1)/2, rungs, .4, .34, .1)


def crosstree(p, y, z, a, b, w=1.1, deep=3.0, th=.08):
    """A mast's platform from z+a aft to z+b forward, on two beams and its struts, railed."""
    o = [(w*.5, z+a), (w, z+a+.7), (w, z+b-1.2), (w*.72, z+b), (-w*.72, z+b), (-w, z+b-1.2), (-w, z+a+.7), (-w*.5, z+a)]; deck_plate(p, o, y+.06, th, 'dark'); lines_on(p, [(x*.95, z+(q-z)*.97) for x, q in o+[o[0]]], y+.06, h=.9, wires=2, every=1.2)
    for q in (-1, 1): p.beam((q*w*.45, y-.06, z+a+.1), (q*w*.55, y-.06, z+b-.1), .07, .16, 'grey'); [p.rod((0, y-min(deep, abs(e)*.9+.4), z), (q*w*.5, y-.1, z+e*.86), .06, 7, 'grey') for e in (a, b) if abs(e) > .8]


def yard(p, y, z, hy, r=.09, lamps=True):
    yard_on(p, y, z, hy, r); [p.rod((q*hy*.6, y, z), (q*.18, y-hy*.33, z+.1), .05, 6, 'grey') for q in (-1, 1)]
    if lamps: [p.lathe([(.05, 0), (.05, .5), (.09, .52), (.09, .7), (0, .74)], s*hy*k, y+.06, z, 'y', 10, 'dark') for s in (1, -1) for k in (.6, .9)]


def horn_mast(p, z0, y0, z1, y1, w0, w1, th=.09):
    """A pair of pierced plates raked up and away from a funnel, braced across: (z0, y0) their foot on it, (z1, y1) their head; w0 how deep they are at the foot, w1 at the head."""
    d = 1 if z1 > z0 else -1; u = Vector((0, y1-y0, z1-z0)); l = u.length; u /= l; H = []
    for t in (.22, .42, .6, .76): c = Vector((0, y0, z0+d*0))+u*l*t; r = lerp(w0, w1, t)*.24; H.append([(c.z+r*math.cos(a), c.y-lerp(w0, w1, t)*.1+r*math.sin(a)) for a in [2*pi*i/12 for i in range(12)]])
    o = [(z0, y0-w0*.6), (z0, y0+w0*.6), (z1-d*w1*.5, y1), (z1+d*w1*.5, y1), (z1+d*w1*.5, y1-.5)]
    for q in (-1, 1): p.side(o, th, q*.62, H, mat='grey'); [p.tube([(q*.62, a[1], a[0]), (q*.62, b[1], b[0])], .05, 5, 'grey') for a, b in ((o[1], o[2]), (o[4], o[0]))]
    for t in (.3, .5, .7, .88): c = Vector((0, y0, z0))+u*l*t; p.beam((-.62, c.y, c.z), (.62, c.y, c.z), .09, .09, 'grey')


def shear(k, y0):
    """Leans what stands on y0 aft by k to the metre: a raked funnel, a raked mast."""
    return Matrix(((1, 0, 0, 0), (0, 1, 0, 0), (0, -k, 1, k*y0), (0, 0, 0, 1)))


def raft_stand(A, MD, x, z, sg, v=8.45, n=1):
    """A big Carley float flat on its frame over the deck."""
    for e in (-.95, .95):
        for q in (-.75, .75): A.rod((sg*x+q, MD(x, z)-.05, z+e), (sg*x+q, v, z+e), .035, 5, 'grey')
        A.rod((sg*x-.75, MD(x, z)+.1, z+e), (sg*x+.75, v-.1, z+e), .02, 4, 'grey'); A.beam((sg*x-.85, v, z+e), (sg*x+.85, v, z+e), .07, .07, 'grey')
    for q in (-.75, .75): A.rod((sg*x+q, MD(x, z)+.1, z-.95), (sg*x+q, v-.1, z+.95), .02, 4, 'grey')
    floats(A, sg*x, v+.03, z, 0, n, 1.7, 2.9)


def oer_pit(p, x, y, z, sg, a0=-1.1, a1=pi+1.1, r=1.5, h=1.12):
    """A light gun's round pit: a0, a1 the bearings its screen runs between, from aft, outboard; `x` to port."""
    tub(p, sg*x, y+.01, z, r, h, *((a0, a1) if sg > 0 else (-a1, -a0)), 26, .12); oerlikon_seat(p, sg*x, y+.01, z)


def lattice(p, a, b, y0, y1, n=4, r=.06, z=0.0):
    """A four-legged lattice tower about z: (half breadth, half length) at its foot, at its head; n bays."""
    P_ = lambda t, i: Vector((lerp(a[0], b[0], t)*(1, 1, -1, -1)[i], lerp(y0, y1, t), z+lerp(a[1], b[1], t)*(-1, 1, 1, -1)[i]))
    for i in range(4):
        p.rod(tuple(P_(0, i)), tuple(P_(1, i)), r, 7, 'grey'); j = (i+1) % 4
        for k in range(n):
            t0, t1 = k/n, (k+1)/n; p.rod(tuple(P_(t0, i)), tuple(P_(t1, j)), r*.55, 5, 'grey'); p.rod(tuple(P_(t0, j)), tuple(P_(t1, i)), r*.55, 5, 'grey'); p.rod(tuple(P_(t1, i)), tuple(P_(t1, j)), r*.7, 5, 'grey')
