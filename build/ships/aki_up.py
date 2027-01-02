"""Steel Currents: Naval Battles. The Aki's upperworks between her turrets, traced (1 Jan 2027) off the owner's two pictures of her: a camera was solved for
each, and every height and place below read through both. Her funnel, mainmast, after rangefinder and the head of her tower are of the Musashi's class and are
drawn by musashi_bridge.py, stood where the pictures have them; the tower, the decks of guns either side of her funnel, the directors, boats and cranes are
her own. Metres: x to port, z ahead of her middle, y over her waterline."""
import inspect, types
import musashi_bridge as mu
from musashi_bridge import *
import yumihari_bridge as yb
from fine import tread

LAMPS = []
D1, D2, GD = 17.05, 19.75, 12.35                                                        # the roofs of her long house and of the one on it; her gun deck
TZ = -7.5                                                                              # her tower's middle
T100 = [(12.8, GD+.2, -12.3), (12.9, GD+.2, -23.2), (12.4, GD+.2, -34.0)]               # the shut 10 cm twins
OPEN = [(8.1, 15.5, -17.3), (8.1, 15.5, -29.4)]                                         # the open 12.7 cm twins, behind mats
P25 = [(7.45, 17.95, -9.9), (8.2, 15.0, -6.0), (5.9, 15.5, -2.35), (11.3, 10.85, -4.8), (15.2, 10.65, -7.2), (18.3, 10.5, -17.1), (18.3, 10.4, -29.3), (2.35, 20.6, -49.5)]   # her hooded triples' rims
DECK25 = [(8.3, 7.0), (9.9, 15.6)]                                                     # open triples on her deck behind low screens
CRANE = (11.5, -39.7)


def moved(fn_, dy, dz, out, keep=None):
    """A piece of the Musashi's upperworks, drawn there and stood here."""
    B = []; fn_(B); f = lambda x, y, z: (x, y+dy, z+dz)
    def back(q):
        if isinstance(q, (tuple, list)): return f(*q) if len(q) == 3 and all(isinstance(v, (int, float)) for v in q) else type(q)(back(v) for v in q)
        return q
    for p in B: p.V = [f(*v) for v in p.V]; p.rec = [(r[0], *map(back, r[1:])) for r in p.rec]
    out += B; return B
def redrawn(name, *subs):
    s = inspect.getsource(getattr(mu, name))
    for a, b in subs: assert s.count(a) == 1, (name, s.count(a), a[:60]); s = s.replace(a, b)
    g = dict(mu.__dict__); exec(compile(s, 'musashi_bridge.py', 'exec'), g); return g[name]


# ---- the houses and the decks of guns ----------------------------------------------------------------------------------------------------------------------
HA = [(0, -39.9), (5.5, -39.8), (6.0, -39.3), (6.05, -38.0), (6.05, -14.0), (6.0, -11.5), (0, -11.4)]
HB = [(0, -45.2), (3.6, -45.1), (4.6, -44.0), (4.75, -38.0), (4.95, -36.6), (4.95, -20.0), (4.95, -13.0), (0, -12.9)]
HF = [(0, -18.2), (5.7, -18.1), (6.1, -17.8), (7.0, -13.6), (7.3, -10.6), (6.6, -9.0), (0, -8.9)]                            # the block abaft her tower
EDGE = [(6.0, -35.2), (15.4, -35.2), (15.15, -32.9), (15.0, -31.7), (16.5, -21.2), (15.05, -20.6), (15.0, -19.6), (16.5, -10.3), (13.6, -9.5), (8.3, -7.3), (6.0, -7.3)]
BOAT = [(.02, -49.3), (14.4, -49.3), (15.6, -47.9), (17.9, -46.4), (17.9, -36.9), (15.9, -35.1), (.02, -35.1)]
def drum(A, x, y, z, r, b, foot=None, seg=56, lip=.06):
    """A round stand from b up to y, a rolled rim at its head."""
    A.lathe([((foot or r)+.1, b-.1), ((foot or r)+.1, b+.12), (foot or r, b+.16), (foot or r, y-.9) if not foot else (lerp(foot, r, .1), lerp(b, y, .45)), (r, y-.5), (r, y-.22), (r+lip, y-.18), (r+lip, y-.04), (r, y), (0, y)], x, 0, z, 'y', seg, 'grey'); A.ring(r+.005, .018, x, lerp(b, y, .6), z, 'y', seg, 5, 'grey') if not foot else None
def mats(B, o, y, h=1.0, r=.15):
    """Rolled hammocks laced along a screen: three long cream rolls one over another in lengths, a dark seam between."""
    L_ = Line(o); n = max(2, round(L_.L/1.9))
    for k in range(3):
        v = y+.06+(k+.5)*(h-.1)/3; a_ = (h-.1)/6-.012
        for i in range(n):
            a, b = L_.L*(i+.015)/n, L_.L*(i+.985)/n; m = 6; B.loft([[tuple(L_.frame(lerp(a, b, t/m), v, .05) @ Vector((0, a_*math.sin(w), r*.8*math.cos(w)))) for w in [2*pi*j/10 for j in range(10)]] for t in range(m+1)], 'canvas', caps=True)
            if k == 0: [B.beam(tuple(L_.frame(c, y, .1+r*.5) @ Vector((0, 0, 0))), tuple(L_.frame(c, y+h, .1+r*.5) @ Vector((0, 0, 0))), .05, .05, 'grey') for c in (a,)]
def mat_tub(A, s, x, y, z, r, b, a0, a1, h=1.0, n=14):
    """A round platform with rolled mats lashed up round its weather side."""
    c = [(s*(x+r*math.sin(t)), z+r*math.cos(t)) for t in [lerp(a0, a1, k/n) for k in range(n+1)]]; A.lathe([(0, y-.02), (r+.02, y-.02), (r+.05, y-.05), (r+.05, y-.2), (r, y-.24)], s*x, 0, z, 'y', 64, 'grey'); A.wall(c, y, y+h*.96, .03, 'grey'); mats(A, fn.outset(c, .03) if math.dist(fn.outset(c, .03)[n//2], (s*x, z)) > r else fn.outset(c, -.03), y+.02, h, .13)
    [A.rod((q[0], y, q[1]), (q[0], y+h+.06, q[1]), .03, 6, 'grey') for q in c[::2]]; A.tube([(q[0], y+h+.05, q[1]) for q in c], .03, 6, 'grey')
def houses(out, U):
    A = P('Deckhouses'); A.crease = 40; out.append(A); g = lambda x, z: U(x, z)-.06
    q = slab(A, HA, g, D1, laps=(lambda x, z: U(x, z)+.12, 13.0), R=.28); w = slab(A, HB, 12.5, D2, laps=(D1+.12,), R=.3); b = slab(A, HF, D1-3, 19.5, laps=(17.4,), R=.16)
    for s in (1, -1):
        for o, y, nm in ((EDGE, GD, 'gun'), (BOAT, 12.6, 'boat')):
            f = S_(o, s); A.prism(f, g, y-.24, 'grey', top=False, bottom=False); A.prism(f, y-.05, y, 'deck' if nm == 'gun' else 'grey', bottom=False); e = o[1:-1]; L_ = S_(e, s); oe = fn.outset(L_, .09); oe = oe if max(abs(a) for a, _ in oe) > max(abs(a) for a, _ in e) else fn.outset(L_, -.09)
            A.loft([[(a, v, c) for (a, c) in (L_ if k == 0 else oe)] for v, k in ((y-.26, 0), (y-.22, 1), (y-.02, 1), (y, 0))], 'grey', caps=False, closed=False); A.tube([(a, U(a, c)+.08, c) for a, c in L_], .035, 5, 'grey'); A.tube([(a*1.001, lerp(U(a, c), y, .55), c) for a, c in L_], .018, 4, 'grey')
            R_ = e if nm == 'gun' else e[1:4]; lines_on(A, S_(R_, s), y, h=.9, every=1.35)
            ln = Line(L_); F_ = lambda t, v: ln.frame(ln.L*(t if s > 0 else 1-t), v, .02)
            for t in ((.1, .22, .34, .46, .58, .72, .84) if nm == 'gun' else (.32, .48, .64)): A.push(F_(t, 10.9)); A.port(0, 0, 0, 'z+', .16); A.pop()
            for t in ((.16, .5, .9) if nm == 'gun' else (.4,)): x_, z_ = ln.at(ln.L*(t if s > 0 else 1-t)); A.push(F_(t, U(x_, z_)+.1)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop()
            tread(A, f if s > 0 else f[::-1], y, .7)
        # the grilles of her boiler rooms' trunks, doors and ladders in the long house's side
        for z, v, gw, gh, nx, ny in ((-24.6, 14.9, 3.0, 2.3, 7, 4), (-13.4, 15.4, 1.5, 1.7, 3, 4)): grille(A, on(q, where(q, lambda a, c: c >= z), v, s), gw, gh, nx, ny)
        for z in (-20.9, -33.6): A.push(on(q, where(q, lambda a, c: c >= z), GD+.08, s)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop()
        for z in (-16.0, -26.6, -34.4): A.push(on(w, where(w, lambda a, c: c >= z), D1+.1, s)); A.door(0, 0, 0, 'z+', .66, 1.55); A.pop()
        for z in (-19.4, -29.6, -31.4): A.push(on(w, where(w, lambda a, c: c >= z), D1+1.5, s)); A.port(0, 0, 0, 'z+', .15); A.pop()
        A.rungs(s*6.09, GD+.1, D1, -22.2, 'x+' if s > 0 else 'x-', .42, .33, .12); A.rungs(s*4.99, D1+.1, D2-.1, -24.4, 'x+' if s > 0 else 'x-', .42, .33, .12); A.rungs(s*7.1, 14.6, 19.3, -12.6, 'x+' if s > 0 else 'x-', .42, .33, .2)
        lines_on(A, S_([(5.0, -39.7), (5.85, -39.2), (5.85, -36.0)], s), D1, every=1.4); lines_on(A, S_([(5.6, -17.9), (6.0, -17.7), (6.9, -13.6), (7.1, -11.4)], s), 19.5, every=1.3); lines_on(A, S_([(4.6, -37.4), (4.8, -36.6), (4.8, -33.8)], s), D2, every=1.3)
        # bins and vents on her gun deck, the bent pipes that keep her guns off her mats, the lockers of ready rounds
        for x, z, a in ((9.9, -25.9, 0), (9.6, -12.0, 0), (9.9, -33.9, 0)): A.locker(s*x, GD, z, 1.2, .9, .6, a, 'grey')
        for x, z in ((14.3, -16.6), (14.2, -28.1)): A.lathe([(.26, 0), (.24, .5), (.42, .62), (.42, .8), (.2, .94), (0, .96)], s*x, GD, z, 'y', 20, 'grey')
        for x, z in ((11.2, -17.4), (11.2, -29.0)):
            for e in (-1.1, 1.1): A.tube(fn.bend([(s*(x+1.5), GD, z+e), (s*(x+1.3), GD+1.9, z+e), (s*(x-.1), GD+2.9, z+e*.8), (s*(x-.9), GD+2.9, z+e*.6)], .7, 6), .05, 8, 'grey')
            A.rod((s*(x+1.33), GD+1.6, z-1.1), (s*(x+1.33), GD+1.6, z+1.1), .035, 6, 'grey')
        for z in (-20.9, -33.0): A.push(T(s*(16.62 if z > -30 else 15.3), 10.0, z-.1) @ RY(s*pi/2)); A.pop()
        y = 9.6; [A.cyl(.08, 1.9, s*16.66, y+.19*k, -12.6, 'z', 10, .01, 'dark') for k in range(4)]; [A.box(.2, .9, .06, s*16.62, y+.28, -12.6+e, .01, 'grey') for e in (-.8, 0, .8)]                      # spare barrels racked on the wall
        for z, v in ((-15.2, 10.2), (-27.0, 10.2), (-40.0, 10.3)): x_ = {-15.2: 15.85, -27.0: 15.75, -40.0: 17.9}[z]; A.push(T(s*(x_+.04), v, z) @ RY(s*pi/2)); A.ring(.3, .07, 0, 0, .1, 'z', 22, 7, 'canvas'); A.pop()
        # trunks and cowls before her tower, beside the barbette; a low intake house forward of them
        pr = [(3.5, -4.95), (6.2, -4.95)]; R = .9; y1 = 15.9; p_ = [(3.4, 8.5), (3.4, y1), (6.1-R, y1)]+[(6.1-R+R*math.sin(t), y1-R+R*math.cos(t)) for t in [pi/2*k/8 for k in range(1, 9)]]+[(6.1, 8.5)]
        A.loft([[(s*lerp(x, 4.7, e), v-e*1.2*(v > 9), z) for x, v in p_] for z, e in ((3.0, .16), (3.05, .07), (3.2, .0), (7.0, .0), (7.15, .07), (7.2, .16))], 'grey', caps=True); [A.tube([(s*x*1.003, v+.004, z) for x, v in p_[1:]], .02, 5, 'grey') for z in (4.4, 5.8)]; grille(A, T(s*4.75, 11.8, 7.21), 1.7, 2.8, 3, 5); A.push(T(s*6.12, 9.4, 5.1) @ RY(s*pi/2)); [A.cyl(.06, 2.4, 0, .25*k, .1, 'x', 8, .01, 'dark') for k in range(3)]; A.pop()
        y = U(3.8, 16.3); o = [(2.6, 15.2), (5.1, 15.2), (5.1, 17.6), (2.6, 17.6)]; mu.rolled(A, flip(T(3.85, y-.05, 17.6) @ RY(0) @ T(0, 0, -2.4), s), 2.5, 2.1, 2.4, .35); grille(A, T(s*3.85, y+1.0, 15.18) @ RY(pi), 1.9, 1.4, 4, 2)
        for x, z in ((7.5, .8), (7.5, 1.7), (6.9, 3.4)): A.locker(s*x, U(x, z), z, .8, .8, .5, s*1.3, 'grey')
        # drums of depth-proof gear, hose reels and lifebuoys in the waterway
        for x, z in ((17.0, -12.4), (17.0, -24.6)): A.lathe([(.27, 0), (.3, .06), (.3, .9), (.2, 1.06), (.09, 1.1), (.09, 1.2), (0, 1.22)], s*x, U(x, z), z, 'y', 18, 'canvas')
    # the barbette of her 15.5 cm
    x, v, z = 0, 15.4, 11.0; A.lathe([(3.0, U(0, 11)-.2), (3.0, U(0, 11)+.15), (2.72, U(0, 11)+.3), (2.72, v-2.3), (2.82, v-2.0), (3.2, v-1.1), (3.42, v-.5), (3.44, v-.2), (3.3, v-.09), (0, v-.09)], x, 0, z, 'y', 72, 'grey'); [A.ring(2.74, .022, x, k, z, 'y', 72, 5, 'grey') for k in (10.4, 12.0)]; A.ring(3.45, .03, x, v-.4, z, 'y', 72, 6, 'grey')
    A.push(T(0, U(0, 8)+.1, 11-2.74) @ RY(pi)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop()


def stands(out, U):
    """What her light guns, directors and searchlights stand on."""
    A = P('Gun_Stands'); A.crease = 40; out.append(A); LAMPS.clear(); R25 = 1.95
    for s in (1, -1):
        for x, y, z in T100: A.lathe([(2.62, GD-.02), (2.62, GD+.1), (2.5, y), (0, y)], s*x, 0, z, 'y', 60, 'grey'); A.bolts(36, 2.56, s*x, GD+.1, z, r=.022)
        for x, y, z in OPEN:
            r = 4.05; fl = 14.05; A.lathe([(3.3, GD-.05), (3.3, GD+.1), (3.05, GD+.16), (3.05, fl-.75), (3.5, fl-.3), (r, fl-.2)], s*x, 0, z, 'y', 64, 'grey'); mat_tub(A, s, x, fl, z, r, fl-.2, -.45, pi+.45, 1.15, 20); A.lathe([(2.1, fl-.02), (2.1, fl+.14), (1.8, fl+.2), (1.8, y), (0, y)], s*x, 0, z, 'y', 52, 'grey'); A.bolts(30, 2.0, s*x, fl+.14, z, r=.022)
            tread(A, [(s*x+2.9*math.sin(t), z+2.9*math.cos(t)) for t in [2*pi*i/30 for i in range(30)]], fl, .6)
            for e in (-2.5, 2.5): A.locker(s*(x-1.0), fl, z+e*1.15, 1.1, .8, .5, 0, 'grey')
        for k, (x, y, z) in enumerate(P25):
            c = s*x
            if k in (3, 4): drum(A, c, y, z, 1.97, U(x, z), seg=60)
            elif k in (5, 6):                                                                # out over her side: a drum, its foot cut away to her plating
                b = U(min(x, 17.6), z); A.lathe([(1.2, b-.75), (1.75, b-.35), (1.97, b+.05), (1.97, y-.3), (2.05, y-.26), (2.05, y-.06), (1.97, y), (0, y)], c, 0, z, 'y', 60, 'grey'); A.lathe([(0, b-.75), (1.2, b-.75)], c, 0, z, 'y', 60, 'grey'); [A.side([(z+e, b-.7), (z+e+.06, b-.7), (z+e+.06, b-1.9), (z+e, b-1.9)], .05, s*(x-.3), mat='grey') for e in ()]; A.ring(1.98, .02, c, lerp(b, y, .4), z, 'y', 60, 5, 'grey')
                lad = T(s*(x-1.98), b+.0, z) ; A.rungs(s*(x-1.99), b+.15, y, z, 'x-' if s > 0 else 'x+', .4, .33, .05)
            elif k == 7: bowl(A, c, y, z, 1.97, 1.3, .55, 60, .0, (s*1.9, z+1.2), FAT); A.loft([[(s*(1.9+.9*rx*math.sin(a)), v, zz+rx*math.cos(a)) for a in [2*pi*i/32 for i in range(32)]] for rx, v, zz in ((1.1, y-1.1, z+1.0), (.72, y-2.2, z+1.7), (.55, 12.5, z+2.5))], 'grey', caps=True)
            else: bowl(A, c, y, z, 1.97, (1.9, 1.5, 1.5)[k], .7, 60, .0, ((s*5.9, -9.6), (s*6.6, -6.2), (s*4.6, -2.9))[k], FAT)
            q = [(c+1.9*math.sin(t), z+1.9*math.cos(t)) for t in [2*pi*i/22 for i in range(23)]]; A.tube([(a, y+.3, b) for a, b in q], .014, 4, 'rail'); [A.rod((a, y, b), (a, y+.3, b), .013, 4, 'rail') for a, b in q[::2]]
        for i, (x, z) in enumerate(DECK25):
            y = U(x, z); A.lathe([(1.25, y-.1), (1.25, y+.12), (1.15, y+.16), (0, y+.16)], s*x, 0, z, 'y', 44, 'grey'); c = [(s*(x+1.9*math.sin(t)), z+1.9*math.cos(t)) for t in [lerp(-.5, pi+.5, k/5) for k in range(6)]]; A.wall(c, y-.06, y+.95, .05, 'grey'); o = fn.outset(c, .05); o = o if math.dist(o[2], (s*x, z)) > 1.9 else fn.outset(c, -.05); mats(A, o, y+.0, .95, .11); [A.beam((a, y+.9, b), (lerp(a, s*x, .25), y, lerp(b, z, .25)), .05, .05, 'grey') for a, b in c]
        # sights for her light guns behind mats, a hooded one on a column between them
        for x, y, z in ((4.15, 20.4, -26.6), (4.15, 20.4, -32.0)):
            bowl(A, s*x, y, z, 1.62, .75, 1.0, 48, .0, None, FAT[:-2]+[(.8, .95)]); drum(A, s*x, y-.5, z, 1.1, D2-.05); mat_tub(A, s, x, y, z, 1.66, y-.2, -.7, pi+.7, .85, 14); yb.cut_hood(A, s*x, y+.02, z, s*1.35, 1.12, 2.3, 1.1, .32)
        x, y, z = 3.6, 23.3, -29.5; A.lathe([(.95, D2-.05), (.95, D2+.12), (.82, D2+.2), (.82, y-.5), (1.04, y-.16), (1.06, y), (0, y)], s*x, 0, z, 'y', 40, 'grey'); [A.ring(.84, .02, s*x, v, z, 'y', 40, 5, 'grey') for v in (21.2, 22.3)]; yb.cut_hood(A, s*x, y, z, s*1.35, .98, 1.7, .8, .32); A.rungs(s*(x+.84), D2+.2, y-.5, z+.0, 'x+' if s > 0 else 'x-', .36, .33, .1)
        A.lathe([(.8, GD), (.66, GD+.3), (.6, 16.6), (.9, 17.2), (1.02, 17.4), (1.02, 17.5), (0, 17.5)], s*7.05, 0, -38.5, 'y', 36, 'grey'); yb.cut_hood(A, s*7.05, 17.5, -38.5, s*1.5, .98, 1.8, .85, .32)
        # her high-angle directors on their tall drums, the dish of a radar over each
        for x, y, z, b in ((4.85, 20.9, -21.7, D1), (4.75, 21.5, -36.2, D2)):
            A.lathe([(1.95, b-.1), (1.95, b+.12), (1.78, b+.2), (1.78, y-.42), (1.94, y-.26), (1.96, y-.04), (1.9, y), (0, y)], s*x, 0, z, 'y', 60, 'grey'); [A.ring(1.79, .02, s*x, v, z, 'y', 60, 5, 'grey') for v in (lerp(b, y, .35), lerp(b, y, .7))]; fn.cupola(A, s*x, y-.02, z, s*1.35, seed=int(-z)); A.rungs(s*x, b+.2, y-.4, z-1.8, 'z-', .38, .33, .05)
            m = (s*x-s*.35, y+2.3, z-.2); A.rod((m[0], y+1.6, m[2]), (m[0], y+3.0, m[2]), .07, 8, 'grey'); A.box(.5, .7, .45, m[0], y+2.75, m[2], .05, 'dark'); dish(A, m[0], y+3.25, m[2], s*1.35, .8)
        # her big lights: one a side by the mast's foot behind a cornered screen, one on the block abaft her tower
        o = [(3.0, -44.8), (6.4, -45.0), (6.5, -44.2), (4.9, -39.6), (3.0, -39.4)]; y = 20.2; A.prism(S_(o, s), y-.1, y, 'grey'); c = S_(o[1:4], s); fn.screen(A, c, y-.08, y+.95, 1.1, plates=False); A.lathe([(1.5, D1-.05), (1.4, D1+.3), (1.35, y-.6), (1.8, y-.1)], s*4.6, 0, -42.3, 'y', 44, 'grey'); [knee(A, (s*4.6, z), (s*6.1, z), y-.08, 1.0, .05, True) for z in (-44.1, -42.6)]; LAMPS.append(('sl_jpn110', s*4.6, y+.02, -42.0, s))
        x, y, z = 5.0, 21.0, -15.6; A.lathe([(.9, 19.45), (.85, 19.6), (.7, 19.9), (.7, y-.5), (1.25, y-.12), (1.3, y), (0, y)], s*x, 0, z, 'y', 36, 'grey'); ring = [(s*x+1.25*math.sin(t), z+1.25*math.cos(t)) for t in [2*pi*i/16 for i in range(17)]]; lines_on(A, ring, y, h=.7, every=.8); LAMPS.append(('sl_jpn110', s*x, y+.02, z, s))
def dish(B, x, y, z, yaw, r=.8, el=0.0):
    """A bowl of wire: its rim, its hoops, its ribs, the horn on its stalk."""
    B.push(T(x, y, z) @ RY(yaw) @ RX(-el)); d = lambda q: .34*q*q*r; [B.tube([(q*r*math.sin(a), q*r*math.cos(a), .15+d(q)) for a in [2*pi*i/32 for i in range(32)]], .03 if q == 1 else .012, 5, 'grey', closed=True) for q in (.25, .5, .75, 1)]
    [B.tube([(q*r*math.sin(a), q*r*math.cos(a), .15+d(q)) for q in (0.02, .35, .7, 1)], .016, 4, 'grey') for a in [2*pi*i/16 for i in range(16)]]; B.box(.3, .3, .3, 0, 0, .02, .03, 'dark'); B.rod((0, 0, .1), (0, 0, .15+.62*r), .025, 6, 'dark'); B.lathe([(.07, .5*r), (.09, .62*r), (0, .68*r)], 0, 0, .12, 'z', 10, 'dark'); B.pop()


# ---- her tower ------------------------------------------------------------------------------------------------------------------------------------------------
T0 = [(0, -13.6), (6.4, -13.4), (7.9, -12.6), (8.3, -11.0), (8.25, -8.2), (7.6, -5.4), (6.3, -2.9), (4.2, -.5), (2.4, .7), (0, 1.0)]                 # her skirt at the deck
T1 = [(0, -13.2), (5.6, -13.1), (6.7, -12.3), (7.0, -10.6), (6.9, -8.0), (6.4, -5.2), (5.3, -2.8), (3.6, -.7), (2.1, .4), (0, .7)]                   # its shoulder
T2 = [(0, -12.9), (4.6, -12.8), (5.4, -12.2), (5.6, -11.0), (5.45, -8.0), (5.1, -5.0), (4.4, -3.5), (3.2, -2.6), (1.6, -2.3), (0, -2.2)]           # the tower over it
T3 = [(0, -12.6), (4.2, -12.5), (4.9, -11.9), (5.1, -10.6), (5.0, -8.0), (4.7, -5.2), (4.1, -3.4), (2.9, -2.5), (1.5, -2.2), (0, -2.1)]
SKR = Out([(8.5, T0, 0), (9.6, T0, -.16), (11.6, T0, -.62), (13.9, T1, 0), (14.25, T1, -.04), (14.42, T1, -.2), (14.5, T1, -.5)], (0, -6.5), 120, 1); LOW = Out([(14.4, T2, 0), (19.0, T3, .06), (22.4, T3, 0)], (0, -7.2), 110, 1)
DR = Form([(8.5, 3.95, 3.9, 3.9, -1.9), (12.5, 3.84, 3.84, 3.84, -1.9), (18.2, 3.78, 3.78, 3.78, -1.9), (18.5, 3.9, 3.86, 3.95, -1.9), (19.0, 4.06, 3.95, 4.12, -1.9), (20.4, 4.08, 3.95, 4.14, -1.9), (21.1, 4.02, 3.95, 4.08, -1.9), (21.3, 3.92, 3.9, 3.98, -1.9), (21.4, 3.78, 3.8, 3.84, -1.9)], 2.05, 84)
# the lower bridge: a narrow flat front between hard corners, its sides running out aft; the apron under its windows drawn in below
k_r = lambda o: [(x+.05*(x > .05), z+.06*(1 if z > -7 else -1)) for x, z in o]
LBW = [(0, -10.6), (4.0, -10.5), (4.65, -9.4), (4.75, -7.6), (4.3, -4.9), (3.35, -2.5), (2.15, -.1), (1.95, .05), (0, .05)]
LBA = [(0, -10.6), (4.0, -10.5), (4.6, -9.4), (4.65, -7.6), (4.15, -5.0), (3.2, -2.9), (2.0, -.85), (1.8, -.72), (0, -.72)]
LBR = k_r(LBW)
def SF(y, e=0.0):
    """The shaft: a flat face, flat sides standing out aft to a hard corner, rounded behind."""
    a = table([(26.9, 3.75), (31, 3.85), (37, 3.95)])(y)+e; f = table([(26.9, -2.95), (30, -2.75), (34, -2.5), (37, -2.4)])(y)+e; c = 1.65+e*.6
    return [((3.4+e)*math.sin(t), -8.5-(3.1+e)*math.cos(t)**.9) for t in [pi/2*k/8 for k in range(8)]]+[(3.4+e, -8.6), (3.42+e, -8.25), (a, -8.0)]+[(lerp(a, c, k/6), lerp(-8.0, f, k/6)) for k in range(1, 6)]+[(c, f), (c*.5, f), (0, f)]
UBW = [(0, -11.7), (2.4, -11.4), (3.6, -10.3), (4.0, -8.8), (3.95, -7.4), (3.6, -5.2), (2.1, -2.5), (1.95, -2.4), (0, -2.4)]
UBS = [(0, -11.7), (2.4, -11.4), (3.6, -10.3), (4.0, -8.8), (4.1, -7.2), (3.8, -4.9), (2.25, -1.75), (2.05, -1.6), (0, -1.6)]
TPS = [(0, -12.0), (2.5, -11.7), (3.9, -10.6), (4.35, -9.0), (4.3, -7.2), (3.75, -4.1), (2.2, -2.0), (2.0, -1.88), (0, -1.88)]
k_ = lambda o, e: [(x+e*(x > .05)*(.9 if x > 1 else .5), z+e*(1 if z > -7 else -1)) for x, z in o]


def windows_(B, o, y, h, n0=0, step=.62, zmin=-7.0):
    """A band of bridge windows let in between a sill and a brow, round a half outline."""
    f = [p for p in o if p[1] >= zmin and p[0] >= 0]; F = mirror(f)
    F = [(x, z) for x, z in F]; L = Line(F); B.wall(fn.outset(F, .0), y-.02, y+h+.02, .04, 'glass'); n = round(L.L/step)
    for k in range(n+1): a = L.at(L.L*min(.9995, max(.0005, k/n))); m = L.frame(L.L*min(.999, max(.001, k/n)), y+h/2, .03); B.push(m); B.box(.09, h+.04, .09, 0, 0, 0, .01, 'grey'); B.pop()
    for v, r in ((y-.02, .05), (y+h+.02, .05)): B.tube([(a, v, b) for a, b in F], r, 6, 'grey')


def tower(out):
    B = P('Tower'); B.crease = 38; out.append(B)
    SKR.draw(B, (9.9, 11.6, 13.6), 19, 8.5, 14.5, .55); B.prism(SKR.o(14.5, .02), 14.46, 14.5, 'grey', bottom=False); LOW.draw(B, (16.4, 18.6, 20.6), 15, 14.4, 22.4, .8); B.prism(LOW.o(22.4, .02), 22.36, 22.4, 'grey', bottom=False)
    DR.draw(B, (12.8, 18.35), 12, None, None, .35); B.prism(DR.o(21.4, .01), 21.35, 21.4, 'grey', bottom=False); lines_on(B, [p for p in fn.outset(DR.o(21.4), -.1) if p[1] > -1.6 or abs(p[0]) > 3.0], 21.4, h=.85, wires=2, every=1.2); tread(B, [(x*.94, -1.9+(z+1.9)*.94) for x, z in DR.o(21.4)], 21.4, .6, inside=lambda x, z: z > -2.0)
    for s in (1, -1):
        grille(B, LOW.frame(18.3, -4.9, s), 1.35, 1.5, 4, 2); grille(B, SKR.frame(12.3, -1.2, s, .05), 1.9, 2.1, 4, 2); B.push(SKR.frame(10.2, -3.3, s)); inlet(B, 1.1, 1.3, .85); B.pop(); SKR.door(B, 8.7, -7.4, (s,), .72, 1.6); SKR.rungs(B, -2.3, 9.3, 14.2, (s,)); LOW.rungs(B, -7.4, 14.7, 22.0, (s,)); LOW.ports(B, 16.9, (-6.4, -11.4), .15); LOW.ports(B, 20.4, (-6.0, -8.8), .15); LOW.door(B, 14.55, -11.0, (s,), .66, 1.55)
        DR.rungs(B, .4, 9.2, 21.2, (s,)); [DR.ports(B, 19.8, (z,), .14) for z in (-.9, 1.2)]; [(B.push(DR.frame(17.0, z, s)), B.box(.24, .3, .2, 0, 0, .08, .03, 'grey'), B.pop()) for z in (-.4, .9)]; q = [p for p in T1 if p[0] > .5 and -6 < p[1] < 0]; lines_on(B, S_([(x-.12, z-.05) for x, z in q], s), 14.45, h=.6, wires=1, every=1.1)
        [B.lathe([(.14, 0), (.14, .2), (.2, .24), (.2, .4), (0, .46)], s*x, 21.4, z, 'y', 14, 'grey') for x, z in ((2.6, .2), (1.2, 1.3))]; B.box(1.1, .34, .7, s*6.9, U_[0](6.9, -.6)+.17, -.6, .05, 'grey')
    C = P('Compass_Bridge'); C.crease = 32; out.append(C)
    # a dark-slotted step under the lower bridge, then her lower bridge: wall, apron, windows, roof
    st = [(22.35, [(x*1.0, z) for x, z in LBA]), (22.45, k_(LBA, .12)), (22.95, k_(LBA, .14)), (23.05, k_(LBA, .0))]; hard(C, st); ST = [p for p in k_(LBA, .16) if p[1] > -9]; L_ = Line(mirror(ST)); [(C.push(L_.frame(L_.L*t, 22.72, .0)), C.cube(.62, .2, .03, 0, 0, .0, 'black'), C.pop()) for t in [(k+.5)/22 for k in range(22) if k < 7 or k > 14]]
    hard(C, [(23.0, LBA), (25.0, LBA), (25.15, k_(LBA, .05)), (25.95, LBW), (25.98, k_(LBW, .07)), (26.08, k_(LBW, .07)), (26.1, k_(LBW, -.06))]); windows_(C, k_(LBW, -.05), 26.14, .42); hard(C, [(26.58, k_(LBW, -.06)), (26.6, LBR), (26.68, k_(LBR, .05)), (26.72, LBR), (27.0, LBR), (27.06, k_(LBR, -.05))]); C.prism(mirror(k_(LBR, -.05)), 27.0, 27.06, 'grey', bottom=False); C.prism(mirror(LBR), 26.58, 26.61, 'grey', top=False); hard(C, [(26.08, k_(LBW, -.5)), (26.6, k_(LBW, -.5))], 'dark'); hard(C, [(26.06, k_(LBW, -.11)), (26.62, k_(LBW, -.11))])
    C.tube([(x, 25.12, z) for x, z in mirror(k_(LBA, .05))], .025, 5, 'grey', closed=True); lines_on(C, mirror([(x-.1*(x > .1), z-.1) for x, z in LBR if z > -2.6]), 27.06, h=.85, wires=2, every=.95); C.rod((.3, 21.5, .12), (.3, 27.0, .36), .03, 6, 'grey'); [C.rod((.3, v, lerp(.12, .36, (v-21.5)/6)), (.72, v, lerp(.12, .36, (v-21.5)/6)), .018, 5, 'grey') for v in [21.6+.33*k for k in range(18)]]; C.rod((.72, 21.5, .12), (.72, 27.0, .36), .03, 6, 'grey')
    for s in (1, -1):
        # the walk down her flank: a shallow bay behind mats, lookouts' glasses along it, hooded sights under it
        o = [(3.6, -11.6), (4.9, -11.4), (5.15, -10.6), (5.1, -7.2), (4.7, -6.2), (3.7, -4.6), (3.0, -4.2)]; y = 26.7; c = S_(rnd(o, 1), s); mu.pod(C, c, y-.1, 1.0, (s*3.9, -8.3), .5); C.prism(c, y-.1, y, 'grey'); e = [p for p in rnd(o, 1) if p[0] > 3.6]; C.wall(S_(e, s), y-.02, y+1.05, .04, 'grey'); m_ = S_([p for p in e if p[1] > -11.2], s); oo = fn.outset(m_, .06); oo = oo if max(abs(a) for a, _ in oo) > max(abs(a) for a, _ in m_) else fn.outset(m_, -.06); mats(C, oo, y+.0, 1.0, .14); [glasses(C, s*x, y+1.25, z, s*a) for x, z, a in ((4.75, -10.0, 1.7), (4.75, -8.4, 1.57), (4.5, -6.9, 1.3))]; lines_on(C, S_([(3.7, -11.55), (4.85, -11.35)], s), y+.1, h=1.0, every=.9)
        C.lathe([(.5, 22.9), (.95, 23.3), (1.15, 23.9), (1.15, 26.65), (0, 26.65)], s*3.9, 0, -6.3, 'y', 40, 'grey'); C.push(T(s*5.0, 24.6, -6.0) @ RY(s*1.3)); C.port(0, 0, .0, 'z+', .17); C.pop()
        # the big slotted ball, the hood abaft it, the lamp over the block's corner
        x, y, z = 6.1, 24.6, -3.7; bowl(C, s*x, y, z, 1.2, 1.3, .35, 48, .0, (s*5.0, z-.1), FAT); ball(C, s*x, y, z, s*.95, 1.17); C.beam((s*3.0, y-.6, z-.3), (s*5.6, y-.6, z), 1.0, .9, 'grey')
        x, y, z = 5.75, 24.0, -8.1; bowl(C, s*x, y, z, .95, .8, .4, 40, .0, (s*4.9, z), FAT); hood(C, s*x, y, z, s*1.2, .9, 2.0)
        x, y, z = 6.2, 20.6, -11.8; C.box(1.9, 1.3, 1.7, s*5.9, 20.1, -11.7, .05, 'grey'); [C.box(.3, .5, .24, s*(6.4+.0*k), 21.0, -11.2-.5*k, .04, 'dark') for k in range(2)]; lines_on(C, S_([(5.0, -12.5), (6.8, -12.5), (6.8, -10.9)], s), 20.75, h=.8, every=.8); C.lathe([(.35, -.3), (.42, -.1), (.42, .25), (.36, .28), (0, .2)], s*6.3, 22.5, -11.0, 'x' if s > 0 else '-x', 22, 'dark'); C.rod((s*6.2, 20.75, -11.0), (s*6.2, 22.2, -11.0), .06, 8, 'grey')
        # on the lower bridge's roof: a big cut drum to either bow, a post between, a smaller one abaft
        x, y, z = 2.75, 27.7, -1.6; C.lathe([(1.0, y-.75), (1.22, y-.5), (1.28, y-.1), (1.28, y+.3), (0, y+.3)], s*x, 0, z, 'y', 44, 'grey'); C.push(T(s*x, y+.35, z) @ Matrix.Diagonal((1.2, 1.15, 1.2, 1))); mu.tilted(C, 0, 0, 0, s*.5); C.pop()
        o = [(2.6, -5.9), (4.0, -5.7), (4.45, -5.0), (4.4, -4.1), (3.7, -3.0), (2.0, -2.4)]; y = 28.5; c = S_(rnd(o, 1), s); C.prism(c, 27.0, y-.02, 'grey', top=False); C.prism(c, y-.05, y-.02, 'grey', bottom=False); C.tube([(a, y, b) for a, b in c], .045, 6, 'grey', closed=True); C.tube([(a*1.002, 27.5, b) for a, b in c], .03, 5, 'grey', closed=True); lines_on(C, S_([(3.9, -5.6), (4.35, -5.0), (4.3, -4.1), (3.6, -3.05)], s), y, h=.8, wires=1, every=1.0)
        C.lathe([(.3, 0), (.24, .3), (.2, 1.0), (.28, 1.05), (.28, 1.3), (0, 1.35)], s*3.9, y, -4.5, 'y', 16, 'grey'); [C.rod((s*(3.9+a), y+.2, -4.5), (s*(3.9+a), y+1.6, -4.5+a*.5), .03, 5, 'grey') for a in (-.3, .3)]; C.rod((s*3.9, y+1.3, -4.5), (s*3.9, y+2.0, -4.5), .025, 5, 'grey')
    x, y, z = 0, 27.05, -1.95; C.lathe([(.95, y), (.8, y+.15), (.78, y+1.9), (.95, y+2.1), (.95, y+2.6), (.7, y+3.0), (.3, y+3.15), (.3, y+3.35), (0, y+3.4)], x, 0, z, 'y', 36, 'grey'); [C.cube(.42, .22, .03, .8*math.sin(a), y+2.35, z+.96*math.cos(a), 'black', RY(a)) for a in (0,)]
    shaft(out); upper(out); top(out); head(out)


def ball(B, x, y, z, yaw, r=1.1):
    """A rolled ball of plate with three tall slots glazed down its face."""
    B.push(T(x, y, z) @ RY(yaw)); pr = [(1.0, 0), (1.02, .25), (1.0, .7), (.94, 1.15), (.8, 1.5), (.55, 1.75), (.25, 1.85), (0, 1.87)]; f = table([(v, q*r) for q, v in pr]); B.lathe([(q*r, v) for q, v in pr], ax='y', seg=48, mat='grey')
    F_ = lambda a, v, e: (( f(v)+e)*math.sin(a), v+e*.4*(v/1.8), (f(v)+e)*math.cos(a)); V = [.35+.12*k for k in range(11)]
    for c in (-.55, 0, .55): fn.grid(B, [[F_(c+u, v, .012) for u in (-.17, -.08, 0, .08, .17)] for v in V], 'glass' if c else 'black'); B.tube([F_(c-.19, v, .02) for v in V]+[F_(c+.19, v, .02) for v in V[::-1]], .03, 5, 'grey', closed=True)
    B.ring(r*1.02, .03, 0, .1, 0, 'y', 48, 5, 'grey'); B.pop()


def shaft(out):
    F = P('Fighting_Bridge'); F.crease = 32; out.append(F); Y = [26.95, 28.6, 30, 31.4, 32.8, 33.8, 34.6]; hard(F, [(y, SF(y)) for y in Y]); [F.tube([(x, v, z) for x, z in mirror(SF(v, .01))], .02, 5, 'grey', closed=True) for v in (29.3, 31.8, 33.9)]; F.note('prism', [(x, 26.95, z) for x, z in mirror(SF(26.95))[::-1]]+[(x, 34.6, z) for x, z in mirror(SF(34.6))[::-1]], len(mirror(SF(30))), 'grey', False, False, None)
    for s in (1, -1):
        fr = lambda y, z, e=.0: flip(T(*(lambda q: (q[0]+e, y, z))(mu.side_at(SF(y), z))) @ RY(math.atan2(1, .46)), s)
        for y, z in ((30.6, -5.4), (33.0, -6.6), (33.2, -4.0), (30.4, -7.0)): F.push(fr(y, z, .02)); F.port(0, 0, 0, 'z+', .17); F.pop()
        F.push(fr(33.4, -5.5, .03)); F.box(.9, .7, .06, 0, 0, 0, .01, 'grey'); F.pop()
        # the two hooded bins on her quarter, standing over one another in a bulge of plate
        for x, y, z, a in ((4.35, 29.5, -10.6, 1.75), (4.85, 28.55, -8.75, 1.35)): bowl(F, s*x, y, z, 1.06, 1.2, .5, 40, .0, (s*(x-.9), z+.1), FAT); hood(F, s*x, y, z, s*a, 1.0, 2.3)
        for y, x1, z0, z1 in ((34.6, 5.2, -11.9, -10.0), (36.0, 5.6, -12.1, -10.0)): F.prism(S_([(3.0, z0), (x1, z0), (x1, z1), (3.6, z1+.5)], s), y-.08, y, 'grey'); lines_on(F, S_([(3.1, z0+.05), (x1-.05, z0+.05), (x1-.05, z1-.05), (4.2, z1+.3)], s), y, h=.85, wires=2, every=.75); [knee(F, (s*3.3, z), (s*(x1-.2), z), y-.06, .8, .04, True) for z in (z0+.3, z1-.2)]; glasses(F, s*(x1-.4), y+1.0, (z0+z1)/2, s*1.57)
        for y in (32.2, 33.4): F.push(fr(y, -7.2, .1)); [F.lathe([(.05, 0), (.07, .3), (.12, .45), (.2, .55), (.2, .58), (0, .4)], e, 0, .0, 'z', 14, 'grey') for e in (-.25, .25)] if y > 33 else F.box(.4, .5, .3, 0, 0, .1, .04, 'grey'); F.pop()
        # the lookouts' bay on her flank: a bulge of plate, an open gallery over it lined with canvas, loud hailers under its after end
        o = [(3.2, -9.6), (4.2, -9.3), (4.65, -8.3), (4.6, -6.9), (4.1, -5.8), (3.1, -5.1)]; c = S_(rnd(o, 2), s); mu.pod(F, c, 33.9, 1.2, (s*3.3, -7.3), .55); F.prism(c, 33.3, 34.55, 'grey', top=False); F.prism(c, 34.5, 34.56, 'grey', bottom=False); F.tube([(a, 34.56, b) for a, b in c], .04, 6, 'grey', closed=True); lines_on(F, c[1:-1], 34.56, h=.6, wires=1, every=1.0)
        for y, z in ((33.5, -10.2), (32.6, -9.7)): F.push(T(s*4.35, y, z) @ RY(s*.9)); F.lathe([(.07, -.3), (.08, .1), (.14, .3), (.26, .5), (.3, .52), (.24, .44), (0, .2)], 0, 0, .25, 'z', 20, 'white'); F.rod((0, 0, 0), (-s*.75, 0, -.55), .05, 6, 'grey'); F.pop()
    zb = lambda y: -8.5-3.1
    flight(F, (.0, 27.1, zb(0)-.14), (.0, 35.0, zb(0)-.14), .44, 'grey'); flight(F, (-3.0, 19.5, -14.3), (-1.2, 25.4, -12.2), .5, 'grey', .7)
    F.prism([(2.2, -12.9), (-2.2, -12.9), (-2.2, -10.8), (2.2, -10.8)], 25.25, 25.35, 'grey'); lines_on(F, [(2.15, -11.5), (2.15, -12.85), (-2.15, -12.85), (-2.15, -11.5)], 25.35, h=.9, every=.9)


YT = ((3.4, 36.75, -8.9), (10.2, 37.4, -16.4))                                         # her yard, root and tip, port side
def upper(out):
    """Her upper bridge: a plate that throws the wind up, the windows over it, the deep screen of the top standing out above them."""
    F = P('Upper_Bridge'); F.crease = 30; out.append(F); hard(F, [(33.5, SF(33.5, .0)), (34.3, k_(UBW, -.1)), (34.8, UBW), (35.1, UBW), (35.12, k_(UBW, .05)), (35.2, k_(UBW, .05)), (35.22, k_(UBW, -.05))]); windows_(F, k_(UBW, -.04), 35.26, .44, zmin=-6.7); hard(F, [(35.18, k_(UBW, -.45)), (35.8, k_(UBW, -.45))], 'dark'); hard(F, [(35.18, k_(UBW, -.12)), (35.8, k_(UBW, -.12))]); hard(F, [(35.74, k_(UBW, -.06)), (35.76, k_(UBW, .08)), (35.9, k_(UBW, .08)), (35.92, k_(UBW, .0)), (36.3, k_(UBW, .0))])
    for s in (1, -1):                                                                     # the gallery abaft her windows: canvas dodgers between posts
        f = [(3.98, -9.9), (4.06, -8.8), (4.02, -7.5)]; F.wall(S_([(3.7, -10.5)]+f, s), 35.2, 35.8, .05, 'dark'); [F.cube(.03, .56, .62, s*4.06, 35.5, z, 'canvas') for z in (-8.5, -7.85)]; F.cube(.03, .56, .6, s*3.98, 35.5, -7.15, 'canvas')
    for y0, y1, e in ((34.35, 35.1, .0), (35.86, 36.26, .0)):                              # her wind deflectors, one under her windows, one under the top: a plate flared out of the wall, its slatted upper side
        n = sum(1 for p in UBS if p[1] > -6.0); F_ = mirror(UBS[-n:]); W_ = mirror(k_(UBW, -.04)[-n:]); F.loft([[(W_[i][0], y0, W_[i][1]), (F_[i][0], y1, F_[i][1]), (F_[i][0], y1+.05, F_[i][1]), (W_[i][0], y1+.0, W_[i][1])] for i in range(len(F_))], 'grey', caps=True); F.tube([(x, y1+.03, z) for x, z in F_], .035, 6, 'grey')
        L1, L2 = Line(F_), Line(W_); [F.beam((L2.at(L2.L*t)[0], y1+.06, L2.at(L2.L*t)[1]), (L1.at(L1.L*t)[0], y1+.06, L1.at(L1.L*t)[1]), .05, .05, 'grey') for t in [(k+.5)/24 for k in range(24)]]; c = [tuple((p+q)/2 for p, q in zip(a, b)) for a, b in zip(F_, W_)]; F.tube([(x, y1+.06, z) for x, z in c], .03, 5, 'grey')
    (a, b, c), (d_, e, f_) = YT
    for s in (1, -1):
        p, q = Vector((s*a, b, c)), Vector((s*d_, e, f_)); u = (q-p).normalized(); w = Vector((-u.z, 0, u.x)).normalized(); F.loft([[tuple(p.lerp(q, t)+w*hx*sx+Vector((0, hy*sy, 0))) for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1))] for t, hx, hy in ((-.1, .62, .5), (.2, .48, .4), (.45, .3, .27), (.75, .17, .16), (1, .08, .08))], 'grey', caps=True)
        r_ = [tuple(p.lerp(q, t)+Vector((0, 1.0, 0))) for t in (.1, .35, .6, .85)]; F.tube(r_, .018, 5, 'rail'); [F.rod(tuple(p.lerp(q, t)), tuple(p.lerp(q, t)+Vector((0, 1.0, 0))), .02, 5, 'rail') for t in (.1, .35, .6, .85)]
        F.rod(tuple(q), tuple(q+Vector((0, 1.7, 0))), .03, 6, 'grey'); [F.rod(tuple(q+Vector((0, v, 0))-w*.3), tuple(q+Vector((0, v, 0))+w*.3), .016, 4, 'grey') for v in (1.2, 1.5)]; F.tube([tuple(q+Vector((0, .75, 0))+w*.22*math.sin(t)+Vector((0, .3*math.cos(t), 0))) for t in [2*pi*i/14 for i in range(14)]], .02, 5, 'grey', closed=True); F.lathe([(.14, .1), (.17, .2), (.17, .75), (.1, .9), (0, .92)], *tuple(p.lerp(q, .32)), 'y', 14, 'grey')


FLR = 36.6
def top(out):
    G = P('Top'); G.crease = 30; out.append(G); hard(G, [(36.0, k_(UBW, -.02)), (36.05, k_(TPS, -.14)), (36.2, k_(TPS, -.1)), (37.72, TPS), (37.75, k_(TPS, -.03)), (37.72, k_(TPS, -.07)), (FLR, k_(TPS, -.12))]); G.prism(mirror(k_(TPS, -.1)), FLR-.05, FLR, 'grey', bottom=False); G.prism(mirror(k_(TPS, -.13)), 36.03, 36.07, 'grey', top=False); G.tube([(x, 37.74, z) for x, z in mirror(TPS)], .045, 6, 'grey', closed=True); tread(G, mirror(k_(TPS, -.25)), FLR, .6)
    f = mirror([p for p in TPS if p[1] > -5.0]); g_ = mirror([p for p in k_(TPS, -.62) if p[1] > -5.6]); La, Lb = Line(f), Line(g_); G.tube([(a, 37.62, b) for a, b in g_], .03, 5, 'grey'); [G.add([(a[0], 37.74, a[1]), (b[0], 37.74, b[1]), (d[0], 37.6, d[1]), (c[0], 37.6, c[1])], [(0, 1, 2, 3), (3, 2, 1, 0)], 'dark') or G.rod((a[0], 37.76, a[1]), (c[0], 37.62, c[1]), .03, 5, 'grey') for a, b, c, d in [(La.at(La.L*min(.9999, k/22)), La.at(La.L*min(.9999, (k+1)/22)), Lb.at(Lb.L*min(.9999, k/22)), Lb.at(Lb.L*min(.9999, (k+1)/22))) for k in range(22)]]
    i_ = mirror(k_(TPS, -.14)); L_ = Line(i_+i_[:1]); [G.beam((L_.at(t)[0], FLR, L_.at(t)[1]), (L_.at(t)[0]*1.01, 37.68, L_.at(t)[1]), .04, .12, 'grey') for t in run__(.3, L_.L, .85)]
    f = k_(TPS, -.75); g_ = Line(mirror([p for p in f if p[1] > -9.5])); [(lambda q, t: (glasses(G, q[0], FLR+1.1, q[1], math.atan2(q[0], q[1]+7.5)) if k % 3 else G.box(.3, .5, .3, q[0], FLR+.9, q[1], .05, 'canvas')))(g_.at(t), t) for k, t in enumerate(run__(.5, g_.L-.3, 1.25))]
    for s in (1, -1): G.box(.9, .7, .8, s*1.6, FLR+.35, -3.6, .05, 'grey')
def run__(a, b, d): n = max(1, round((b-a)/d)); return [lerp(a, b, i/n) for i in range(n+1)]


def panels(A, s, yr, zr):
    """The mattress aerials of her search radar over either arm: a flat box frame, its face of ribs, struts behind."""
    u0, u1, r0, r1, z = 3.3, 8.0, yr+.95, yr+2.35, zr+.15; A.box(u1-u0, r1-r0, .16, s*(u0+u1)/2, (r0+r1)/2, z, .02, 'grey'); [A.box(.07, r1-r0+.06, .1, s*lerp(u0, u1, k/8), (r0+r1)/2, z+.1, .01, 'grey') for k in range(9)]; [A.box(u1-u0+.06, .07, .1, s*(u0+u1)/2, v, z+.1, .01, 'grey') for v in (r0, (r0+r1)/2, r1)]
    for k in range(8):
        for v in (.25, .75): A.cube(.42, .5, .02, s*lerp(u0, u1, (k+.5)/8), lerp(r0, r1, v), z+.09, 'dark')
    [(A.rod((s*lerp(u0, u1, (k+.5)/5), yr+.45, z-.3), (s*lerp(u0, u1, (k+.5)/5), r1-.3, z-.08), .05, 6, 'grey'), A.side([(z-.75, r0-.1), (z-.06, r0-.1), (z-.06, r0+.5)], .05, s*lerp(u0, u1, (k+.5)/5), mat='grey')) for k in range(5)]
def head(out):
    s_ = inspect.getsource(mu.head); i = s_.index("        for zq in (rz+.05, rz-.42):"); j = s_.index("        [A.tube(fn.bend([(s*(4.9+.62*k)"); s_ = s_[:i]+"        panels(A, s, yr, zr)\n"+s_[j:]; i = s_.index("    A.loft([[(q*math.sin(a+.35)") if "    A.loft([[(q*math.sin(a+.35)" in s_ else None; l = s_.split('\n'); l = [q for q in l if not q.startswith("    fa = [lerp(-1.25")]; s_ = '\n'.join(l).replace("P('Tower_Head')", "P('Tower_Top')")
    
    for a, b in (("v = t1; DR = 1.88; A.lathe([(1.98, 0), (1.98, .08)", "v = t1+.28; DR = 1.88; A.lathe([(1.98, -.28), (1.98, .08)"), ("z-1.0", "z+1.45")): assert a in s_, a; s_ = s_.replace(a, b)
    g = dict(mu.__dict__); g['panels'] = panels; g['FL'] = FLR-2.2-.1; exec(compile(s_, 'musashi_bridge.py', 'exec'), g); moved(g['head'], 2.2, TZ+1.7, out)
    # the two dishes of a gunnery radar one over the other on their pedestal, turned with it
    A = P('Radar'); A.crease = 34; out.append(A); y = 42.3; z = -8.1; x = .45; [A.rod((x+.55*math.sin(a), y-.1, z+.55*math.cos(a)), (x+.25*math.sin(a), y+2.0, z+.25*math.cos(a)), .05, 7, 'grey') for a in (0, 2.1, 4.2)]; A.lathe([(.7, 1.9), (.75, 2.0), (.7, 2.15), (.3, 2.2), (.28, 2.6), (0, 2.6)], x, y, z, 'y', 24, 'grey'); [A.beam((x+e, y+2.3, z), (x+e, y+6.2, z), .09, .14, 'grey') for e in (-.3, .3)]; A.box(1.0, 1.25, .8, x, y+3.3, z-.5, .05, 'grey'); A.box(.7, .5, .9, x, y+2.75, z-.4, .05, 'dark'); [A.rod((x+e, y+4.1, z-.6), (x+e*.8, y+6.0, z), .03, 5, 'grey') for e in (-.3, .3)]; dish(A, x, y+3.5, z+.1, .25, 1.02); dish(A, x, y+5.9, z+.1, .25, 1.02, .12)


# ---- abaft it -------------------------------------------------------------------------------------------------------------------------------------------------
DF = (2.72, -6.55)                                                                     # how far the Musashi's funnel and mast are carried up and aft
def funnel(out):
    """Her funnel: the class's casing and pipes; over its mouth an open grille of crossed plates with four slanted fins, and the skirt a plain lip over an open gap."""
    s_ = inspect.getsource(mu.funnel); l = s_.split('\n'); i = next(k for k, q in enumerate(l) if q.startswith('    dome = ')); j = next(k for k, q in enumerate(l) if q.startswith('    # the collar round it aslant')); l[i:j] = ['    grid_(A, FU, top, m, tq, half)']; s_ = '\n'.join(l); a = s_.index("    for k in range(0, 72, 2): A.rod(l_[k], u_[k]"); b = s_.index('\n', a); s_ = s_[:a]+"    [A.beam(l_[k], u_[k], .05, .2, 'grey') for k in range(0, 72, 6)]"+s_[b:]
    s_ = s_.replace("A.tube(l_, .045, 6, 'grey', closed=True); A.loft([cr(.74, -.6), cr(.74, -.65), cr(.0, -.95)], 'grey', caps=False)", "A.loft([cr(.5, -.62), cr(.5, -.68), cr(.0, -1.1)], 'grey', caps=False); l_ = cr(.5, -.62)"); H0 = s_.index("    H_ = Form("); H1 = s_.index("\n", H0); s_ = s_[:H0]+"    H_ = Form([(16.95, 4.0, 7.0, 6.9, -20.4), (17.3, 3.7, 6.8, 6.6, -20.4), (18.2, 3.4, 6.5, 6.3, -20.5), (19.4, 3.05, 6.1, 6.1, -20.7), (20.6, 2.85, 5.7, 5.9, -21.0)], 2.4, 72); H_.draw(A, (17.6, 19.2), 11, None, None, .3, False)"+s_[H1:]
    g = dict(mu.__dict__); g['grid_'] = grid_; exec(compile(s_, 'musashi_bridge.py', 'exec'), g); moved(g['funnel'], *DF, out)
def grid_(A, FU, top, m, tq, half):
    for z in [-26.6+.62*k for k in range(11)]: w = half(z); A.loft([[tq(x, z+e, h) for e, h in ((-.03, -.45), (.03, -.45), (.03, .02), (-.03, .02))] for x in (-w, w)], 'gun', caps=True)
    for x in (-1.3, -.45, .45, 1.3): e_ = [q for a, q in m if abs(abs(a)-abs(x)) < .25]; a, b = min(e_), max(e_); A.loft([[tq(x+e, z, h) for e, h in ((-.03, -.45), (.03, -.45), (.03, .03), (-.03, .03))] for z in (a, b)], 'gun', caps=True)
    for z in (-25.7, -24.3, -22.9, -21.5):                                                    # the fins: plates standing up forward, each bent back over the one abaft
        w = half(z)-.1; pr = [(z-.3, .05), (z-.05, .22), (z+.15, .36), (z+.32, .4), (z+.37, .35), (z+.17, .29), (z-.02, .15), (z-.26, .0)]; A.loft([[tq(x, a, h*(1-.25*(abs(x)/w)**3)) for a, h in pr] for x in [w*(k/6-1) for k in range(13)]], 'gun', caps=True)


def mainmast(out):
    s_ = inspect.getsource(mu.mainmast); g = dict(mu.__dict__); g['D1'] = 14.3; exec(compile(s_, 'musashi_bridge.py', 'exec'), g); B = moved(g['mainmast'], *DF, out); A = B[0]; z = -37.6
    # the lattice aerial hanging ahead of the pole from its own spar
    A.rod((0, 32.5, -39.9), (0, 32.5, z+.5), .09, 8, 'dark'); [A.rod((e, 27.2, z), (e, 32.5, z), .04, 6, 'dark') for e in (-.3, .3)]; [A.rod((-.3, 27.3+.35*k, z), (.3, 27.3+.35*k+(.35 if k % 2 else 0), z), .022, 4, 'dark') for k in range(15)]; [A.rod((-.75, 27.9+.9*k, z+.12), (.75, 27.9+.9*k, z+.12), .02, 4, 'dark') for k in range(6)]; A.rod((0, 27.6, z), (0, 27.6, -38.6), .05, 6, 'dark')


AT = -46.0
def after_tower(out):
    """Her after tower: a round house with a band of openings and the rangefinder across it, a director on its roof, trays for lookouts either side, a broad foot."""
    A = P('After_Tower'); A.crease = 38; out.append(A); AC_ = Form([(12.5, 3.0, 2.5, 3.4, AT+.3), (17.0, 2.8, 2.4, 3.1, AT+.3), (20.9, 2.5, 2.3, 2.6, AT+.2)], 2.3, 64); AC_.draw(A, (14.6, 17.4, 19.8), 9, None, None, .4); AC_.door(A, 12.62, AT-.9); AC_.rungs(A, AT-1.6, 12.8, 20.8)
    R = 2.55; M = Form([(20.8, 2.45, 2.45, 2.45, AT), (21.0, R+.1, R+.1, R+.1, AT), (21.2, R+.1, R+.1, R+.1, AT), (21.25, R, R, R, AT), (25.5, R, R, R, AT)], 2.05, 80); M.draw(A, (22.9,), 9, None, None, .5); A.prism(M.o(25.5, .12), 25.42, 25.52, 'grey'); A.ring(R+.12, .035, 0, 25.47, AT, 'y', 72, 5, 'grey'); lines_on(A, [(x, z) for x, z in M.o(25.5, -.02)]+M.o(25.5, -.02)[:1], 25.52, h=.85, wires=2, every=1.05)
    for a in [2*pi*k/12 for k in range(12)]: A.push(T(0, 24.35, AT) @ RY(a)); A.box(.95, .62, .08, 0, 0, R, .02, 'grey'); A.cube(.74, .42, .03, 0, 0, R+.045, 'black'); A.box(1.0, .04, .22, 0, .33, R+.1, .01, 'grey'); A.pop()
    for s in (1, -1):
        X = 'x' if s > 0 else '-x'; yr, zr = 24.9, AT+.9; oc = lambda x, h, c: [(s*x, yr-.5+p_, zr+q_) for p_, q_ in ((-h, h-c), (-h+c, h), (h-c, h), (h, h-c), (h, -h+c), (h-c, -h), (-h+c, -h), (-h, -h+c))]
        A.loft([oc(2.2, .72, .25), oc(3.5, .66, .25), oc(3.56, .6, .25)], 'grey', caps=True); A.lathe([(.47, 3.5), (.49, 3.6), (.44, 4.6), (.48, 4.64), (.48, 4.8), (0, 4.8)], 0, yr-.5, zr, X, 32, 'grey'); A.loft([oc(4.75, .52, .14), oc(5.5, .52, .14), oc(5.55, .48, .14)], 'grey', caps=True); A.cube(.5, .7, .03, s*5.1, yr-.5, zr+.535, 'white'); [A.lathe([(.11, 0), (.11, .05), (0, .05)], s*5.1, yr-.5+b, zr+.54, 'z', 12, 'black') for b in (-.16, .16)]
        o = [(2.4, AT-1.6), (3.9, AT-1.2), (4.7, AT+.2), (4.6, AT+2.0), (3.6, AT+2.9), (2.2, AT+2.4)]; c = S_(rnd(o, 1), s); mu.pod(A, c, 22.4, 1.5, (s*2.4, AT+.6), .25); A.prism(c, 22.4, 22.5, 'grey'); e = S_([p for p in rnd(o, 1) if p[0] > 2.8], s); A.wall(e, 22.45, 23.2, .05, 'grey'); A.tube([(a, 23.2, b) for a, b in e], .035, 5, 'grey'); [glasses(A, s*x, 23.5, z, s*q) for x, z, q in ((4.1, AT+.2, 1.6), (3.8, AT+1.9, 1.1))]
        o = [(2.2, AT-3.1), (3.6, AT-2.5), (3.8, AT-1.0), (2.6, AT-.4)]; A.prism(S_(o, s), 20.72, 20.82, 'grey'); lines_on(A, S_(o[:3], s), 20.82, h=.85, every=.9); [knee(A, (s*2.4, z), (s*3.5, z), 20.72, .8, .05, True) for z in (AT-2.1, AT-1.0)]
    # the director on its roof
    b = 25.5; A.lathe([(1.98, b), (1.98, b+.15), (1.84, b+.22), (1.84, b+2.3), (1.88, b+2.33), (1.88, b+2.42), (1.78, b+2.5), (1.2, b+2.66), (0, b+2.75)], 0, 0, AT, 'y', 64, 'grey'); A.ring(1.85, .018, 0, b+1.25, AT, 'y', 64, 5, 'grey'); lines_on(A, [(1.66*math.sin(t), AT+1.66*math.cos(t)) for t in [2*pi*i/16 for i in range(17)]], b+2.5, h=.9, wires=2, every=.8)
    for t, w in ((1.45, 1.1), (-1.45, 1.1), (pi, 1.0), (.2, .9)): A.push(T(0, b+1.5, AT) @ RY(t)); A.loft([[(x*k, y*k, q) for x, y in ((-w/2, -.33), (w/2, -.33), (w/2, .33), (-w/2, .33))] for q, k in ((1.5, 1), (2.06, 1), (2.1, .9))], 'grey', caps=True); A.cube(w*.8, .46, .03, 0, 0, 2.11, 'black'); A.pop()
    y = b+2.7; A.lathe([(.5, 0), (.5, .12), (.36, .2), (.34, .45), (0, .45)], 0, y, AT, 'y', 24, 'grey'); A.push(T(0, y+.45, AT) @ RY(.5)); A.loft([[(x, v, q) for v, q in ((0, .4), (.45, .34), (.75, .05), (.6, -.3), (0, -.35))] for x in (-.34, .34)], 'grey', caps=True); A.box(.2, .8, .22, .0, .6, -.1, .03, 'dark'); A.pop()


def boats(out, U):
    """Her boats lying slantwise on the houses abreast her after tower, and the crane that works them either side."""
    A = P('Boats'); A.crease = 34; out.append(A); R_ = 12.6; w = math.atan2(12.6, 9.0)
    for s in (1, -1):
        fn.chocks(A, s*12.2, R_, -41.7, 13.6, 3.1, 1.6, s*w, .6); fn.motor_boat(A, s*12.2, R_+.65, -41.7, s*w, 13.6, 3.1, 1.6)
        for x, z, L in ((12.3, -44.9, 10.6), (11.6, -47.0, 9.4)): fn.chocks(A, s*x, R_, z, L, 2.4, .95, s*w, .5); fn.open_boat(A, s*x, R_+.55, z, L, 2.4, .95, s*w)
        # the post: a tapering box column on a foot, guys at its head; the jib a lattice hinged at its waist and topped up aft
        x, z = CRANE; h = 23.3; A.lathe([(.85, R_), (.85, R_+.3), (.7, R_+.5), (.7, R_+1.5), (0, R_+1.5)], s*x, 0, z, 'y', 28, 'grey'); A.loft([[(s*x+a*k, y, z+b*k) for a, b in ((-.36, -.36), (.36, -.36), (.36, .36), (-.36, .36))] for y, k in ((R_+1.4, 1), (h-.5, .62), (h, .62))], 'grey', caps=True); A.rungs(s*(x+.34), R_+1.8, h-.6, z, 'x+' if s > 0 else 'x-', .34, .33, .02)
        a, b = Vector((s*(x-.1), R_+4.6, z-.45)), Vector((s*8.5, 27.0, -51.2)); us.lattice(A, tuple(a), tuple(b), .62, .3, 15, .05, .028) if False else fn.lattice(A, tuple(a), tuple(b), .6, .3, 15, .045, .026, 4, False); A.box(.7, .5, .5, a.x, a.y, a.z+.2, .05, 'grey'); hd = Vector((s*x, h-.1, z)); [A.tube([tuple(hd+Vector((e, 0, 0))), tuple(b+Vector((e*.6, .2, .2)))], .016, 4, 'dark') for e in (-.12, .12)]; A.cyl(.2, .14, b.x, b.y, b.z, 'x', 16, .02, 'dark'); A.rod(tuple(b), tuple(b-Vector((0, 3.0, 0))), .014, 4, 'dark'); fn.hook(A, b.x, b.y-3.3, b.z)
U_ = [lambda x, z: 8.6]
