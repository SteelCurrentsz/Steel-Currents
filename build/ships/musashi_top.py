# Musashi (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The Musashi's upperworks drawn afresh over the owner's five sharp pictures (2 Jan 2027, owner's asking): every
height and corner below was read off two or three of them at once through a solved camera for each. Clean plate: no seams, no weather.
Small pieces that were right already (her sights, lookouts' glasses, hoods) are musashi_bridge.py's. Metres: x to port, z ahead of her middle, y over her waterline."""
import musashi_bridge as m0
from musashi_bridge import *
from musashi_bridge import S_, pod

HD1, HD2, CT = 13.4, 16.0, 18.98                                                      # the roofs of her two houses, her conning tower's head
HAG = [(7.45, 13.75, -12.95), (6.85, 15.6, -24.0), (6.85, 13.6, -32.45)]                 # her 12.7 cm galleries
P25 = [(5.3, 14.1, 1.85), (7.3, 13.5, -1.3), (4.45, 17.85, -34.8), (2.5, 18.55, -42.9)]       # her shielded triples' tubs
SL = [(5.1, 16.95, -17.4), (4.9, 19.5, -21.2), (4.9, 19.5, -26.1), (4.9, 17.1, -30.6)]     # her searchlights
YARD = ((3.9, 34.0, -6.8), (10.1, 34.6, -11.3))
MAST = dict(foot=(0, 15.9, -29.6), node=(0, 22.95, -32.1), stage=(0, 25.2, -33.9), tip=(0, 42.44, -38.1), leg=(7.2, 38.73, -44.8))
FL, LIP, D1, D2 = 33.95, 35.13, HD1, HD2; AZ = -40.0; ZH = -3.1
LAMPS = []
from implacable import rnd


def sk(B, rows, r=0.0, n=4, cap=True, foot=False, mat='grey'):
    """Plate between half outlines of as many corners (right aft round to right ahead), one over another; r rolls the upright corners."""
    R = []
    for y, o in rows:
        q = rnd(o, r, n) if r else o; R.append([(x, y(x, z) if callable(y) else y, z) for x, z in mirror(q)])
    B.loft(R, mat, caps=False)
    if cap: B.prism([(p[0], p[2]) for p in R[-1]], lambda x, z: R[-1][0][1]-.06, lambda x, z: min(R[-1], key=lambda p: abs(p[2]-z)+abs(p[0]-x))[1], mat, bottom=False)
    return R
def deck_(B, o, y, r=0.0, mat='grey'): B.prism(mirror(rnd(o, r, 4) if r else o), y-.06, y, mat, bottom=False)
def grow(o, e): return [(x+e*(x > .05), z+e*(1 if z > o[0][1]*.5+o[-1][1]*.5+.6 else -1 if z < o[0][1]*.5+o[-1][1]*.5-.6 else 0)) for x, z in o]
def side_(B, o, s, y0, y1, r=.0, top=None, k0=1.0, c=None, mat='grey'):
    """A block on one side of her: its outline (any way round), straight up, its shoulder turned in a little."""
    q = S_(rnd(o+[o[0]], r, 4)[:-1] if r else o, s); cx, cz = c or (sum(a for a, _ in q)/len(q), sum(b for _, b in q)/len(q)); w = lambda y, k: [(cx+(a-cx)*k, y(a, b) if callable(y) else y, cz+(b-cz)*k) for a, b in q]
    y_ = lambda d: (lambda a, b: (y1(abs(a), b) if callable(y1) else y1)-d); B.loft([w(y0, k0), w(y_(.07), 1), w(y_(0), .975)], mat, caps=True); return q
def tray(B, o, s, y, d, root, h=0.0, k=.35, lip=.06, r=.3, flat=.25):
    """A balcony on one side: its deck, the rounded keel of plate under it run in to the tower, and where h is given a screen round its edge."""
    q = S_(rnd(o, r, 4), s); cx, cz = s*root[0], root[1]; w = lambda v, t: [(lerp(a, cx, t), v, lerp(b, cz, t*.8)) for a, b in q]
    B.loft([w(y-d, 1-k), w(y-d*.95, .7*(1-k)), w(y-d*.82, .4*(1-k)), w(y-d*.62, .17*(1-k)), w(y-d*.38, .05*(1-k)), w(y-d*.12, 0), w(y, 0)]+([w(y+h-.05, 0), w(y+h, -.015)] if h else []), 'grey', caps=False); B.add(w(y-d, 1-k), [tuple(range(len(q)))[::-1], tuple(range(len(q)))], 'grey')
    B.prism([(lerp(a, cx, .012), lerp(b, cz, .012)) for a, b in q], y-.05, y-.01, 'grey')
    if h: B.loft([w(y+h, -.015), w(y+h-.03, .02), w(y, .02)], 'grey', caps=False); B.tube([(a, y+h, b) for a, b in [(p[0], p[2]) for p in w(0, .0)]], .045, 6, 'grey')
    return q
def port_(B, m, r=.16): B.push(m); B.lathe([(r, -.03), (r, .07), (r*.72, .09), (r*.7, .05)], 0, 0, 0, 'z', 16, 'grey'); B.lathe([(r*.7, .05), (0, .05)], 0, 0, 0, 'z', 16, 'dark'); B.pop()
def rail(B, pts, y, h=.9, w=2, e=1.15): lines_on(B, pts, y, h=h, wires=w, every=e)


# ---- the houses ----------------------------------------------------------------------------------------------------------------------------------------------------
H1 = [(0, -33.6), (5.75, -33.6), (5.75, -32.9), (5.7, -28.0), (5.62, -14.0), (5.55, -5.0), (0, -5.0)]
H2 = [(0, -30.0), (4.0, -30.0), (4.45, -29.3), (4.1, -17.0), (3.9, -15.2), (4.6, -13.0), (5.35, -10.5), (5.35, -5.0), (0, -5.0)]
HL = [(0, -45.0), (2.2, -45.0), (4.2, -44.4), (5.5, -43.0), (6.15, -41.0), (6.25, -38.5), (6.25, -32.5), (0, -32.5)]
HU = [(0, -45.0), (2.1, -45.0), (3.7, -44.1), (4.75, -42.2), (5.0, -40.2), (4.95, -38.6), (4.6, -38.3), (0, -38.3)]
HB = [(0, -51.3), (3.6, -51.3), (5.0, -50.6), (5.35, -49.2), (5.35, -46.9), (4.3, -45.75), (0, -45.6)]
def houses(out, U, S15):
    A = P('Deckhouses'); A.crease = 34; out.append(A); g = lambda x, z: U(x, z)-.06; k_ = lambda e: lambda o: grow(o, -e)
    def roofed(o, y0, y1, R, r=.5):
        """A house with a rolled shoulder."""
        q = rnd(o, r, 4); Z = (o[0][1]+o[-1][1])/2; h = lambda e: [(max(0, x-e*(x > .05)), z+e*(1 if z < min(p[1] for p in o)+2.6 else 0)*(1 if x > .0 else 1)) for x, z in q]; A.loft([[(x, y(x, z) if callable(y) else y, z) for x, z in mirror(w)] for y, w in [(y0, h(0)), (y1-R, h(0))]+[(y1-R+R*math.sin(t), h(R*(1-math.cos(t)))) for t in (.4, .8, 1.2, pi/2)]], 'grey', caps=False); A.prism(mirror(h(R*.98)), y1-.05, y1+.004, 'grey', bottom=False); return q
    roofed(H1, g, HD1, .1, .25); roofed(H2, HD1-.05, HD2, .12, .6); roofed(HL, g, 10.74, .1, .7); roofed(HU, 10.7, 13.37, .62, .7); roofed(HB, g, 11.33, .5, .9)
    for s in (1, -1):
        A.push(T(s*5.62, 12.05, -18.8) @ RY(s*pi/2)); grille(A, Matrix.Identity(4), 5.0, 1.9, 8, 2); A.pop(); A.push(T(s*5.66, 11.9, -27.6) @ RY(s*pi/2)); grille(A, Matrix.Identity(4), 1.6, 1.7, 3, 3); A.pop()
        rail(A, S_([(5.45, -16.2), (5.5, -21.4)], s), HD1, .85, 2, 1.3); rail(A, S_([(4.2, -29.6), (4.0, -21.0)], s), HD2, .85, 2, 1.3); rail(A, S_([(3.95, -44.0), (4.75, -42.2), (5.0, -40.4), (4.9, -38.8)], s), 13.3, .85, 2, 1.1); rail(A, S_([(3.0, -44.75), (4.2, -44.25), (5.4, -42.9), (6.05, -41.0), (6.15, -38.8)], s), 10.74, .85, 2, 1.2)
        for z in (-12.3, -16.0, -27.2): port_(A, T(s*5.66, 9.9, z) @ RY(s*pi/2), .15)
        for z in (-36.4, -38.0, -39.6): port_(A, T(s*6.25, 9.8, z) @ RY(s*pi/2), .15)
        A.rungs(s*5.64, 9.0, HD1, -28.3, 'x+' if s > 0 else 'x-', .42, .33, .1); A.rungs(s*4.35, HD1+.1, HD2, -28.0, 'x+' if s > 0 else 'x-', .42, .33, .12); A.rungs(s*6.27, 8.9, 10.7, -37.2, 'x+' if s > 0 else 'x-', .42, .33, .1)
        # the low square house the after 12.7 cm stands over, its outer corner cut off
        side_(A, [(5.9, -28.95), (8.3, -28.95), (8.75, -29.2), (8.75, -31.9), (7.6, -33.7), (5.9, -33.7)], s, 8.55, 10.85); A.push(T(s*8.76, 9.9, -30.2) @ RY(s*pi/2)); A.lathe([(.2, -.02), (.2, .06), (.12, .12), (0, .13)], 0, 0, 0, 'z', 16, 'grey'); A.pop()
        # a bent cowl over her after house
        A.tube(fn.bend([(s*3.6, 13.2, -42.9), (s*3.6, 13.95, -42.9), (s*4.3, 14.05, -42.7)], .3, 5), .22, 16, 'grey')
        # the air trunks by the forward 15.5 cm: slabs of plate with a broad roll down their outer shoulder
        y1 = 13.75; R = 1.05; pr = [(3.9, 8.6), (3.9, y1), (6.0-R, y1)]+[(6.0-R+R*math.sin(t), y1-R+R*math.cos(t)) for t in [pi/2*k/9 for k in range(1, 10)]]+[(6.05, 8.6)]; Z = [(8.0, .6), (8.05, .33), (8.2, .12), (8.5, 0), (12.9, 0), (13.25, .12), (13.45, .33), (13.5, .6)]
        A.loft([[(s*lerp(x, 4.9, e*.35), v-e*(v > 9) if v > 9 else v, z) for x, v in pr] for z, e in Z], 'grey', caps=True); A.push(T(s*6.06, 9.9, 11.6) @ RY(s*pi/2)); A.ring(.33, .07, 0, 0, .1, 'z', 20, 6, 'canvas'); A.pop()
        # the wire reels on the deck beside the after 15.5 cm
        for z in (-46.6, -49.6):
            x = 7.0; y = U(x, z)+.72; A.cyl(.44, 1.7, s*x, y, z, 'z', 28, .02, 'dark'); [A.lathe([(.5, 0), (.5, .06), (0, .06)], s*x, y, z+e, 'z', 28, 'grey') for e in (-.92, .86)]; [A.tube([(s*x-.42, y-.74, z+e), (s*x, y, z+e), (s*x+.42, y-.74, z+e)], .04, 6, 'grey') for e in (-1.0, 1.0)]
        A.push(T(s*5.36, 10.2, -47.8) @ RY(s*pi/2)); A.ring(.34, .075, 0, 0, .1, 'z', 22, 7, 'canvas'); A.pop(); rail(A, S_([(4.3, -46.2), (4.9, -47.0), (4.9, -49.3), (4.4, -50.4)], s), 11.33, .85, 2, 1.1); A.push(T(s*1.9, 9.9, -51.3) @ RY(pi)); grille(A, Matrix.Identity(4), 2.4, 1.9, 3, 3); A.pop(); A.push(T(s*1.5, 11.8, -45.02) @ RY(pi)); grille(A, Matrix.Identity(4), 2.3, 1.5, 3, 2); A.pop()
    for i, (x, v, z, a) in enumerate(S15):
        if i > 1: A.lathe([(3.05, U(x, z)-.2), (3.05, v-.25), (2.9, v-.09), (0, v-.09)], x, 0, z, 'y', 60, 'grey'); continue
        b = 8.6 if i == 0 else 11.0; v -= .6; r0 = 2.55; A.lathe([(r0, b), (r0, v-1.95), (r0+.12, v-1.75), (2.95, v-.85), (3.3, v-.6), (3.42, v-.45), (3.42, v-.2), (3.3, v+.02), (2.3, v+.04), (0, v+.04)], x, 0, z, 'y', 64, 'grey')
        [(A.push(T(x, v-1.35, z) @ RY(2*pi*k/22)), A.lathe([(.12, 0), (.09, .03), (0, .03)], 0, 0, 2.74, 'z', 10, 'dark'), A.pop()) for k in range(22)]


def egg_(B, x, y, z, yaw, r=1.0):
    """A shut night glass: a round dome of plate, two slots cut slanting down its face, a flat hood over the middle."""
    B.push(T(x, y, z) @ RY(yaw)); F_ = lambda a, v: (r*math.cos(v)**.8*math.sin(a), 0.86*r*math.sin(v)+.12, r*math.cos(v)**.8*math.cos(a)); B.lathe([(r+.05, -.06), (r+.06, .02), (r+.02, .1), (r, .12)]+[(r*math.cos(v)**.8, 0.86*r*math.sin(v)+.12) for v in [pi/2*k/9 for k in range(1, 9)]]+[(0, 0.86*r+.12)], ax='y', seg=44, mat='grey')
    for s_ in (1, -1): fn.grid(B, [[tuple(Vector(F_(s_*a if s_ > 0 else -a_, v))*1.012) for a, a_ in ((.2, .62), (.34, .48), (.48, .34), (.62, .2))] for v in [lerp(.28, 1.05, k/6) for k in range(7)]], 'dark'); q = [tuple(Vector(F_(s_*a, v))*1.015) for a, v in ((.16, .22), (.68, .22), (.68, .65), (.68, 1.1), (.16, 1.1), (.16, .65))]; B.tube(q, .035, 5, 'grey', closed=True)
    B.pop()
def cone(B, s, x, y, z, r, d, foot, seg=52, prof=((.0, 1.0), (.2, 1.0), (.42, .93), (.68, .72), (.88, .5), (1.0, .36)), lip=.34):
    """A gun's tub: a rolled lip and the bowl under it, drawn in and back to `foot` on her side."""
    fx, fz = foot; ring = lambda rr, v, t: [(s*(lerp(x, fx, t)+rr*math.sin(a)), v, lerp(z, fz, t)+rr*math.cos(a)) for a in [2*pi*i/seg for i in range(seg)]]
    R = [ring(r*k, y-lip-d*u, max(0, u-.25)/.75) for u, k in prof[::-1]]+[ring(r+.04, y-lip*.8, 0), ring(r+.07, y-lip*.45, 0), ring(r+.04, y-.06, 0), ring(r-.02, y, 0), ring(r*.5, y+.005, 0)]
    R = R if s > 0 else [q[::-1] for q in R]; B.loft(R, 'grey', caps=True)


def stands(out, U, deck25):
    """The tubs her light and high-angle guns stand in, the pillars of her searchlights and directors."""
    A = P('Gun_Stands'); A.crease = 34; out.append(A); LAMPS.clear()
    for s in (1, -1):
        for i, (x, y, z) in enumerate(HAG):
            # a deep gallery flat underneath, an arch of plate cut up into its outer face, a broad column tapering to the deck
            N = 64; C_ = [2*pi*k/N for k in range(N)]; f = lambda a: max(0, math.cos(a-pi/2))**3                           # 1 straight outboard
            w = lambda r, v, e=0.0: [(s*(x+r*math.sin(a)-e*f(a)), v, z+r*math.cos(a)) for a in C_]; R = [w(1.9, y-1.95), w(2.5, y-1.8), w(2.95, y-1.4, .28), w(3.12, y-.9, .2), w(3.17, y-.4, .04), w(3.19, y-.06), w(3.1, y), w(1.5, y+.004)]; A.loft(R if s > 0 else [q[::-1] for q in R], 'grey', caps=True)
            b = (8.5, 13.3, 10.7)[i]; cx = (6.7, 5.6, 7.1)[i]; q = lambda a, c, v, t: [(s*(lerp(x-.1, cx, t)+a*math.copysign(abs(math.sin(u))**.7, math.sin(u))), v, z+c*math.copysign(abs(math.cos(u))**.7, math.cos(u))) for u in C_[::2]]; R = [q(1.35, 1.35, b, 1), q(1.45, 1.5, lerp(b, y-1.9, .55), .7), q(1.75, 1.85, y-1.9, 0)]; A.loft(R if s > 0 else [e[::-1] for e in R], 'grey', caps=True)
            # the bent pipe that stands up by it
            crank(A, [(s*(x-.2), y-.6, z+3.15), (s*(x-.2), y+1.5, z+3.2), (s*(x-1.9), y+2.75, z+.9), (s*(x-2.6), y+2.75, z-.2)] if i != 1 else [(s*(x+.1), y-.4, z+3.2), (s*(x+.1), y+1.55, z+3.2), (s*(x-1.0), y+2.75, z+2.2), (s*(x-1.6), y+3.3, z+.9)], .06)
            if i == 1: crank(A, [(s*(x+.1), y-.4, z-3.2), (s*(x+.1), y+1.55, z-3.2), (s*(x-1.0), y+2.75, z-2.2), (s*(x-1.6), y+3.3, z-.9)], .06)
        for k, (x, y, z) in enumerate(P25):
            if k == 0: cone(A, s, x, y, z, 1.93, .95, (x-.9, z-.1), prof=((.0, .95), (.3, .9), (.6, .74), (.85, .5), (1.0, .3)), lip=.5)
            elif k == 1: cone(A, s, x, y, z, 1.93, 1.55, (x-.5, z), prof=((.0, .95), (.3, .82), (.6, .55), (.85, .3), (1.0, .2)), lip=.55); A.lathe([(.38, y-2.0), (.3, y-3.1), (0, y-3.2)], s*(x-.5), 0, z, 'y', 24, 'grey'); A.beam((s*(x-.5), y-2.0, z), (s*(x-2.3), y-2.4, z), .5, .5, 'grey')
            elif k == 2:
                cone(A, s, x, y, z, 2.0, .45, (x-.2, z), prof=((.0, .95), (.5, .85), (1.0, .7)), lip=.55)
                side_(A, [(.9, -32.9), (x+1.1, -32.9), (x+1.55, -33.7), (x+1.55, -35.6), (x+.9, -36.7), (.9, -36.7)], s, 10.6, 17.1, .5); side_(A, [(x-.9, -35.9), (x+.75, -35.9), (x+1.0, -36.3), (x+.9, -37.35), (x+.2, -37.75), (x-.9, -37.7)], s, 10.6, 17.9, .3); [A.cube(.34, .26, .04, s*(x+.25+.0*q), 17.1, -37.74, 'dark') for q in (0,)]; A.push(T(s*(x+1.0), 16.9, -36.85) @ RY(s*pi/2)); A.cube(.7, .28, .05, 0, 0, .0, 'dark'); A.pop()
            else: cone(A, s, x, y, z, 1.95, .5, (x-.3, z+.2), prof=((.0, .95), (.5, .8), (1.0, .55)), lip=.5); side_(A, [(.3, z+2.2), (x+.5, z+2.2), (x+.95, z+1.2), (x+.95, z-.4), (x+.3, z-1.1), (.3, z-1.1)], s, 15.4, 17.9, .4)
        for x, z in deck25: y = U(x, z); A.lathe([(1.2, y-.1), (1.2, y+.06), (1.1, y+.1), (0, y+.1)], s*x, 0, z, 'y', 44, 'grey')
        for k, (x, y, z) in enumerate(SL):
            # a light's pan: a broad bowed tray with a pointed middle rib under it, its edge turned up ahead and astern
            n = 20; e = [(x-1.25, z+1.85)]+[(x-.55+1.5*math.sin(pi*i/n), z+1.85*math.cos(pi*i/n)) for i in range(n+1)]+[(x-1.25, z-1.85)]; f = S_(e, s); hu = lambda b: .3*max(0, abs(b-z)-1.25)/.6; q = lambda t, v: [(lerp(a, s*(x-1.3), t), y-v+hu(b)*(v < .1), lerp(b, z, t*.55)) for a, b in f]; R = [q(.6, .98), q(.33, .82), q(.1, .5), q(0, .12), q(0, 0)]; A.loft(R, 'grey', caps=False); A.add([(a, y-.12, b) for a, b in f], [tuple(range(len(f))), tuple(range(len(f)))[::-1]], 'grey'); A.add(q(.6, .98), [tuple(range(len(f))), tuple(range(len(f)))[::-1]], 'grey')
            b, w = ((HD1-.1, 4.3), (HD2-.1, 3.9), (HD2-.1, 3.9), (HD1-.1, 4.3))[k]; A.lathe([(1.25, b), (1.15, b+.3), (1.1, y-.95)], s*w, 0, z, 'y', 32, 'grey'); LAMPS.append(('sl_jpn110', s*x, y-.1, z, s))
        # her two high-angle directors a side: one on the deep cone by the tower, one on a drum abaft it
        x, y, z = 7.6, 17.05, -4.95; cone(A, s, x, y, z, 1.64, 4.6, (6.75, z), prof=((.0, 1.0), (.12, .98), (.3, .84), (.55, .58), (.8, .32), (1.0, .1)), lip=.6); A.push(T(0, (y-.02)*.16, 0) @ Matrix.Diagonal((1, .84, 1, 1))); cupola(A, s*x, y-.02, z, s*1.57, seed=3); A.pop(); A.beam((s*(x-.3), y-1.1, z), (s*5.0, y-1.5, z), 1.6, 1.4, 'grey')
        x, y, z = 4.85, 18.0, -13.1; A.lathe([(1.68, 15.85), (1.62, 16.4), (1.6, y-.95), (1.5, y-.8), (1.62, y-.5), (1.68, y-.15), (1.62, y), (0, y)], s*x, 0, z, 'y', 48, 'grey'); A.push(T(0, (y-.02)*.16, 0) @ Matrix.Diagonal((1, .84, 1, 1))); cupola(A, s*x, y-.02, z, s*1.57, seed=5); A.pop()
        # the shut sight on a tall drum beside her funnel
        x, y, z = 3.6, 21.15, -23.75; A.lathe([(.3, 17.6), (.75, 17.95), (1.0, 18.6), (1.08, 19.6), (1.04, y-.1), (1.0, y), (0, y)], s*x, 0, z, 'y', 40, 'grey'); A.beam((s*(x-.3), 19.5, z), (s*2.2, 19.5, z), 1.5, 2.4, 'grey'); mg.hood(A, s*x, y, z, s*1.45, .95, 1.55)


# ---- her tower ------------------------------------------------------------------------------------------------------------------------------------------------------------
CTO = [(0, 1.0), (2.5, 1.0), (2.58, 2.6), (2.4, 4.3), (1.75, 5.5), (.9, 6.0), (0, 6.14)]
def TW(y):
    """Her lower tower: ten corners, from the broad skirt on her weather deck up to the round drum under the bridge."""
    K = [(8.45, [(0, -9.3), (4.0, -9.3), (7.9, -9.3), (8.2, -6.5), (8.25, -3.0), (8.15, .3), (7.6, 2.9), (6.5, 4.8), (5.0, 5.75), (2.4, 5.85), (2.3, 3.0), (0, 3.0)]),
         (13.35, [(0, -8.2), (3.2, -8.1), (5.5, -7.9), (6.15, -6.0), (6.33, -3.0), (6.15, .0), (5.9, 2.6), (5.35, 4.5), (4.7, 5.35), (2.4, 5.5), (2.3, 3.0), (0, 3.0)]),
         (13.6, [(0, -8.1), (3.1, -8.0), (5.4, -7.7), (6.05, -5.9), (6.23, -3.0), (5.98, -.2), (5.5, 2.3), (5.05, 4.2), (4.45, 5.05), (2.4, 5.2), (2.3, 3.0), (0, 3.0)]),
         (13.8, [(0, -8.1), (3.0, -7.9), (5.3, -7.6), (5.98, -5.8), (6.15, -3.0), (5.8, -.4), (4.9, 1.0), (3.7, 1.6), (3.0, 1.75), (2.4, 1.8), (2.3, 1.7), (0, 1.7)]),
         (16.0, [(0, -7.7), (2.8, -7.3), (4.6, -6.5), (5.25, -5.0), (5.3, -3.0), (4.95, -.9), (4.2, .5), (3.4, 1.3), (2.9, 1.55), (2.4, 1.65), (2.3, 1.6), (0, 1.6)]),
         (18.5, [(0, -7.3), (2.7, -6.8), (4.15, -5.7), (4.75, -4.3), (4.8, -2.8), (4.5, -1.1), (3.9, .2), (3.2, 1.0), (2.75, 1.35), (2.3, 1.5), (2.2, 1.5), (0, 1.5)]),
         (22.0, [(0, -7.23), (2.6, -6.7), (4.0, -5.6), (4.6, -4.2), (4.65, -2.8), (4.35, -1.1), (3.8, .1), (3.1, .9), (2.6, 1.25), (2.2, 1.4), (2.1, 1.4), (0, 1.4)])]
    i = next((i for i in range(len(K)-1) if y <= K[i+1][0]), len(K)-2); t = (y-K[i][0])/(K[i+1][0]-K[i][0]); return [(lerp(a, c, t), lerp(b, d, t)) for (a, b), (c, d) in zip(K[i][1], K[i+1][1])]
def cr_(o, n=6, c=()):
    """A half outline eased through its corners (but those in c), so a rolled wall is round."""
    q = [o[0]]
    for i in range(len(o)-1):
        a, b, d, e = o[max(0, i-1)], o[i], o[i+1], o[min(len(o)-1, i+2)]; a = b if i in c or i == 0 else a; e = d if i+1 in c or i+1 == len(o)-1 else e
        for k in range(1, n+1): t = k/n; q.append(tuple(.5*((2*b[j])+(d[j]-a[j])*t+(2*a[j]-5*b[j]+4*d[j]-e[j])*t*t+(3*b[j]-a[j]-3*d[j]+e[j])*t**3) for j in (0, 1)))
    return [(max(0, x), z) for x, z in q]
def frame_(o, y, z, s=1, e=.01, up=True):
    """Where a thing stands on a wall drawn as a half outline, at a place along her."""
    q = [(a, b) for a, b in zip(o, o[1:]) if min(a[1], b[1]) <= z <= max(a[1], b[1]) and abs(a[1]-b[1]) > 1e-6 and max(a[0], b[0]) > 1.2]; a, b = max(q, key=lambda v: v[0][0]+v[1][0]); t = (z-a[1])/(b[1]-a[1]); w = math.atan2(b[1]-a[1], -(b[0]-a[0])); m = T(lerp(a[0], b[0], t)+e*math.sin(w), y, z+e*math.cos(w)) @ RY(w); return flip(m, s)
TWO = lambda y: cr_(TW(y), 5, (2, 9, 10))
def tower_foot(out):
    B = P('Tower_Foot'); B.crease = 34; out.append(B); Y = [8.45, 9.6, 10.8, 12.0, 13.1, 13.35, 13.6, 13.8, 14.5, 15.2, 16.0, 17.0, 18.5, 20.2, 22.0]; sk(B, [(y, TWO(y)) for y in Y], cap=False)
    B.note('prism', [(x, 8.45, z) for x, z in mirror(TWO(8.45))[::-1]]+[(x, 13.35, z) for x, z in mirror(TWO(13.35))[::-1]], len(mirror(TWO(8.45))), 'grey', False, False, None)
    c = cr_(CTO, 6, (1,)); e = lambda d: [(max(0, x-d*(x > .05)), z-d*(z > 1.1)) for x, z in c]; sk(B, [(8.45, e(-.03)), (CT-.28, e(0)), (CT-.2, e(-.05)), (CT-.06, e(-.03)), (CT, e(.06))]); rail(B, mirror(e(.15)[6:]), CT, .8, 1, 1.25)
    for s in (1, -1):
        # the block abaft it her breadth is carried up into
        b_ = [(3.0, -9.37), (5.38, -9.37), (5.42, -4.4), (4.9, -2.9), (3.0, -2.9)]; q = S_(b_, s); lo = S_([(3.0, -9.62), (8.3, -9.62), (8.3, -5.5), (7.7, -2.4), (3.0, -2.4)], s); B.loft([[(x, 8.45, z) for x, z in lo], [(x, 13.3, z) for x, z in S_([(3.0, -9.42), (6.4, -9.42), (6.4, -5.0), (5.8, -2.6), (3.0, -2.6)], s)], [(x, 15.9, z) for x, z in q], [(x*.99, 16.0, z*.995) for x, z in q]], 'grey', caps=True)
        B.push(T(s*5.92, 14.5, -8.0) @ RY(s*pi/2) @ RX(-.36)); grille(B, Matrix.Identity(4), 1.55, 2.0, 4, 3); B.pop(); rail(B, S_([(5.2, -7.0), (5.2, -9.2)], s), HD2, .85, 2, 1.1)
        grille(B, frame_(TWO(17.9), 17.35, .55, s, .03), 1.15, 1.7, 3, 2); B.push(flip(T(3.55, 11.7, 5.62) @ RY(.06) @ RX(-.07), s)); grille(B, Matrix.Identity(4), 1.75, 2.6, 4, 3); B.pop()
        for z, w in ((.1, .62), (-.75, .62), (-1.62, .62), (-2.45, .6), (-3.75, .6), (-4.45, .5), (-5.1, .5), (-5.75, .5)): B.push(frame_(TWO(20.0), 20.0, z, s, .0)); B.box(w, .44, .05, 0, 0, .0, .02, 'dark'); B.pop()
        for x, z, v in ((.55, 6.1, 17.55), (1.62, 5.66, 17.55), (2.42, 4.3, 17.5)): B.push(flip(T(x, v, z) @ RY(math.atan2(x*.9, 2.2)*(1.0 if x < 2 else 1.5)), s)); B.box(.62, .2, .06, 0, 0, -.02, .02, 'dark'); B.pop()
        port_(B, frame_(TWO(17.4), 17.4, -3.0, s, .0), .18); port_(B, frame_(TWO(18.4), 18.4, -1.2, s, .0), .1)
        [(B.push(frame_(TWO(v), v, -.2, s, .0)), B.tube([(-.2, 0, -.02), (-.2, 0, .12), (.2, 0, .12), (.2, 0, -.02)], .015, 4, 'rail'), B.pop()) for v in [13.9+.33*k for k in range(17)]]
        B.push(frame_(TWO(10.6), 10.6, 4.75, s)); inlet(B, .95, 1.1, .7); B.lathe([(.26, -1.4), (.26, -.55)], 0, 0, .3, 'y', 18, 'grey'); B.pop()
        B.push(frame_(TWO(9.95), 9.95, -2.6, s, .05)); [B.cyl(.07, 2.4, 0, .17*k-.3, .1+.06*(k % 2), 'x', 10, .01, 'dark') for k in range(4)]; B.pop()
        [(B.push(T(s*8.5, 9.15, -10.4-.62*k)), B.cyl(.28, .9, 0, 0, 0, 'x', 18, .03, 'red'), B.pop()) for k in range(2)]


def SHF(y):
    """Her shaft: a flat face, its sides standing out aft to a hard edge, a rounded back."""
    K = [(22.0, [(0, -7.23), (1.5, -7.0), (2.7, -6.3), (3.35, -5.3), (3.5, -4.65), (3.62, -4.55), (3.5, -2.6), (3.0, -.3), (1.95, 2.0), (0, 2.05)]), (28.0, [(0, -7.0), (1.5, -6.8), (2.65, -6.1), (3.25, -5.2), (3.38, -4.65), (3.5, -4.55), (3.45, -2.6), (3.0, -.3), (1.85, 1.92), (0, 1.98)]), (33.7, [(0, -6.95), (1.55, -6.75), (2.75, -6.05), (3.35, -5.1), (3.5, -4.6), (3.6, -4.5), (3.6, -2.6), (3.1, -.25), (1.82, 2.02), (0, 2.08)])]
    i = 0 if y < 28 else 1; t = (y-K[i][0])/(K[i+1][0]-K[i][0]); return [(lerp(a, c, t), lerp(b, d, t)) for (a, b), (c, d) in zip(K[i][1], K[i+1][1])]
SHO = lambda y: cr_(SHF(y), 4, (4, 5, 8))
def tower(out):
    B = P('Tower'); B.crease = 32; out.append(B); sk(B, [(y, SHO(y)) for y in (22.0, 24.0, 26.0, 28.0, 30.0, 32.0, 33.7)], cap=False)
    for s in (1, -1):
        for x, y in ((.55, 30.95), (1.35, 30.95), (.45, 28.5), (1.3, 28.35)): port_(B, T(s*x, y, lerp(2.05, 1.95, x/1.9)+.0), .17)
        for z, y in ((1.1, 30.5), (.2, 28.4), (-.6, 30.3)): port_(B, frame_(SHO(y), y, z, s, .0), .15)
        # the box of plate on her shoulder with its glasses, the long balcony run aft from it
        o = [(1.5, 1.5), (3.1, 1.62), (3.65, 1.3), (3.9, .7), (3.95, -.35), (3.9, -1.2), (2.5, -1.2)]; side_(B, o, s, 24.85, 27.0, .25); rail(B, S_([(1.75, 1.45), (3.05, 1.5), (3.55, 1.2), (3.78, .6), (3.8, -.6)], s), 27.0, .55, 1, .6)
        y = 27.0; B.lathe([(.3, y), (.3, y+.06), (.2, y+.12), (.2, y+.3), (.3, y+.36), (.3, y+.75), (.22, y+.85), (.13, y+.9), (.13, y+1.05), (0, y+1.1)], s*3.3, 0, .75, 'y', 18, 'grey'); [B.lathe([(.09, .2), (.09, .42), (.07, .43), (0, .4)], s*3.3+q, y+v, .75, 'z', 12, 'dark') for q in (-.13, .13) for v in (.3, .6)]; B.lathe([(.2, -.1), (.2, .16), (.12, .22), (0, .23)], s*3.95, 26.3, -1.0, 'x' if s > 0 else '-x', 14, 'white')
        o = [(3.2, -.35), (3.85, -.32), (4.1, -.7), (4.2, -1.2), (4.55, -4.4), (4.5, -4.75), (3.3, -4.75)]; w = lambda v, e: [(a+s*e*(abs(a) > 3.5), v, b) for a, b in S_(o, s)]; B.loft([w(24.9, -.25), w(25.0, -.12), w(26.15, 0), w(26.3, .06), w(26.3, .0), w(25.4, -.08)], 'grey', caps=True); [glasses(B, s*x, 26.3, z, s*a) for x, z, a in ((4.05, -2.1, 1.4), (4.25, -3.9, 1.6))]
        # the two hooded night sights on her quarter, the after one a step higher, on one deep bowl
        o = [(3.0, -3.9), (4.0, -4.05), (4.75, -4.55), (4.95, -5.3), (4.7, -6.1), (4.1, -6.9), (3.2, -7.35), (2.2, -7.35)]; tray(B, o, s, 27.1, 1.95, (3.0, -5.4), 0, .2, r=.5); mg.hood(B, s*4.05, 27.1, -5.1, s*1.35, .78, 1.5); B.lathe([(.9, 26.9), (.88, 27.8), (.85, 27.86), (0, 27.86)], s*3.05, 0, -6.45, 'y', 40, 'grey'); mg.hood(B, s*3.05, 27.86, -6.45, s*1.45, .82, 1.5)
        # the flat trunk let into her side under the upper balcony, the little stages her ladders land on
        o = [(3.0, -3.0), (3.68, -3.05), (3.78, -3.2), (3.82, -4.55), (3.0, -4.6)]; side_(B, o, s, 29.45, 31.6); B.push(T(s*3.77, 30.75, -3.75) @ RY(s*pi/2)); B.cube(.42, .36, .04, 0, 0, .05, 'dark'); B.pop()
        B.prism(S_([(2.0, -6.6), (3.3, -6.2), (4.3, -8.2), (3.4, -8.6)], s), 31.3, 31.37, 'grey'); rail(B, S_([(3.35, -6.35), (4.25, -8.15), (3.45, -8.5), (2.3, -6.9)], s), 31.37, .8, 2, .8)
    z = -7.0; landing(B, -.2, 2.3, -8.1, -6.9, 29.2); landing(B, -2.3, .2, -8.1, -6.9, 25.8)
    for a, b in (((1.4, 29.2, -7.6), (.9, 33.6, -7.2)), ((-1.3, 25.8, -7.7), (.5, 29.2, -7.7)), ((-.2, 22.3, -7.9), (-1.7, 25.8, -7.7))): flight(B, a, b, .5)
    # before her shaft: the shut sight on its column, a tilted night glass in an egg of plate either side of it
    zc = 2.75; B.loft([[(.72*k*math.sin(a), y, zc+.72*k*math.cos(a)) for a in [2*pi*i/40 for i in range(40)]] for y, k in ((23.9, 1.05), (24.6, .96), (26.4, .92), (27.0, .98), (27.25, 1.0), (27.28, .9))], 'grey', caps=True); B.beam((0, 25.6, zc-.2), (0, 25.6, 1.9), 1.3, 3.2, 'grey'); B.lathe([(.7, 27.25), (.72, 27.35), (.72, 28.2), (.66, 28.38), (.4, 28.48), (0, 28.5)], 0, 0, zc, 'y', 36, 'grey'); B.ring(.73, .03, 0, 28.18, zc, 'y', 36, 5, 'grey')
    for a in (1.0, -1.0): B.push(T(0, 27.75, zc) @ RY(a)); B.lathe([(.2, .6), (.2, .84), (.13, .95), (0, .97)], 0, 0, 0, 'z', 18, 'grey'); B.pop(); B.push(T(0, 27.8, zc) @ RY(a*.35)); B.cube(.3, .26, .04, 0, 0, .72, 'dark'); B.pop()
    for s in (1, -1): cone(B, s, 1.78, 25.72, 2.85, 1.0, 1.15, (1.75, 2.45), 44, ((.0, .97), (.25, .93), (.5, .74), (.75, .48), (1.0, .2)), .55); egg_(B, s*1.78, 25.72, 2.85, s*.2)


# ---- the compass bridge ---------------------------------------------------------------------------------------------------------------------------------------------------------
WN = [(0, -2.2), (3.0, -2.2), (3.45, -.1), (1.62, 3.9), (0, 3.98)]                            # the sill of her windows: a flat face, hard corners, sides running aft and out
def compass(out):
    B = P('Compass_Bridge'); B.crease = 28; out.append(B); SL_ = 23.72; HW = .42; at = lambda e, f=0.0: [(0, -2.2), (3.0+f, -2.2), (3.45+e*.9, -.1), (1.62+e*.75, 3.9+e), (0, 3.98+e)]
    nk = lambda x, z: [(0, -2.2), (2.6, -2.2), (2.75, -.1), (x, z), (0, z+.08)]; sk(B, [(18.5, nk(1.36, 3.0)), (20.6, nk(1.42, 3.2)), (21.5, nk(1.5, 3.48)), (22.2, at(-.12)), (22.35, at(.0)), (SL_, at(-.02)), (SL_+.03, at(.05)), (SL_+.08, at(.05)), (SL_+.08, at(-.1))], cap=False); deck_(B, at(-.11), SL_+.06, mat='dark')
    # her windows right round her face and sides, a roof sloping back from them to the shaft
    q = at(-.1); top = SL_+.06+HW; sk(B, [(top, at(-.16)), (top, at(.02)), (top+.07, at(.02)), (top+.1, at(-.05)), (top+.75, [(0, -2.2), (3.2, -2.2), (3.1, -.35), (1.85, 2.0), (0, 2.05)])], cap=True); None
    for s in (1, -1):
        for (a, b), (c, d), n in ((q[4], q[3], 4), (q[3], q[2], 9)):
            for k in range(n): u0, u1 = (k+.06)/n, (k+.94)/n; B.beam((s*lerp(a, c, u0), SL_+.07+HW/2, lerp(b, d, u0)), (s*lerp(a, c, u1), SL_+.07+HW/2, lerp(b, d, u1)), .04, HW-.02, 'glass'); B.rod((s*lerp(a, c, k/n), SL_+.05, lerp(b, d, k/n)+.02), (s*lerp(a, c, k/n), top+.01, lerp(b, d, k/n)+.02), .035, 5, 'grey')
        port_(B, T(s*.62, 21.1, 3.42), .2); port_(B, flip(T(1.8, 21.1, 2.5) @ RY(1.25), s), .2)
        # the wing of plate that runs aft from the windows' end over the lower balcony
        B.loft([[(s*x, y, z) for x, y, z in r_] for r_ in ([(3.3, 23.75, .1), (3.3, 24.3, .0), (2.9, 24.9, -.1)], [(3.95, 23.1, -1.35), (3.9, 24.25, -1.35), (3.2, 24.9, -1.35)], [(3.95, 23.0, -1.5), (3.9, 24.2, -1.5), (3.2, 24.9, -1.5)])][:3], 'grey', caps=True)
        # the lower balcony: one long round-bellied platform, hooded sights at its fore end and middle, two tall cabinets, screens between, the flag platform round her back
        fy = 21.85; o = [(2.0, 1.7), (3.4, 1.78), (4.5, 1.6), (4.95, 1.1), (5.05, .5), (5.05, -4.3), (5.05, -5.6), (4.85, -6.6), (4.2, -7.7), (3.2, -8.55), (2.0, -9.0), (0, -9.1)]; tray(B, o, s, fy, 1.5, (3.0, -2.8), 0, .5, r=.35, flat=.22); B.beam((s*3.0, 21.3, 1.0), (s*3.0, 21.3, -6.5), 3.0, 1.0, 'grey')
        for z in (.84, -3.55): B.lathe([(.86, fy-.35), (.86, fy+.18), (.82, fy+.22), (0, fy+.22)], s*4.25, 0, z, 'y', 40, 'grey'); mg.hood(B, s*4.25, fy+.2, z, s*1.57, .78, 1.58)
        rolled(B, T(s*2.95, fy, -1.9) @ RY(s*pi/2), 1.65, 2.5, 1.25, .18); rolled(B, T(s*2.95, fy, -5.75) @ RY(s*pi/2), 1.75, 2.62, 1.45, .2); [(B.lathe([(.1, 0), (.1, .1), (.16, .14), (.16, .3), (0, .34)], s*(3.7), fy+h, z+e, 'y', 14, 'dark')) for z, h in ((-1.9, 2.48), (-5.75, 2.6)) for e in (-.45, .45)]; [B.cube(.04, .36, .55, s*x, fy+h, z, 'dark') for x, h, z in ((4.21, 1.9, -1.9), (4.41, 2.0, -5.75))]
        w_ = lambda o, lo, hi, e=.12: B.loft([[(a, v, b) for a, b in S_(away(o, d, (3.2, -2.8)), s)] for v, d in ((lo, -.1), (lo+.15, 0), (hi-.22, .0), (hi-.03, e), (hi, e), (hi, e-.05), (hi-.24, -.05), (lo, -.14))], 'grey', caps=True)
        w_([(3.9, -.35), (4.55, -.25), (4.95, -.45), (5.05, -.9), (5.08, -2.5), (5.02, -2.75)], fy-.3, 22.85); w_([(4.5, -4.5), (5.0, -4.6), (5.12, -5.0), (5.12, -5.75), (5.0, -6.0)], fy-.4, 22.7)
        w_([(4.75, -6.75), (4.4, -7.45), (3.5, -8.35), (2.4, -8.95), (1.2, -9.2), (0, -9.22)], fy-.5, 22.85); [glasses(B, s*x, 22.8, z, s*a) for x, z, a in ((4.55, -4.9, 1.6), (3.9, -7.4, 2.2))]; flagbag(B, s*3.2, fy+.1, -7.7, 1.3); lamp60(B, s*4.35, 22.5, -8.2, s*2.2)
    flight(B, (-1.9, 22.0, -9.0), (-3.0, 16.2, -11.6), .55, rail_=.8); landing(B, -2.9, -1.6, -10.6, -9.7, 20.2)


# ---- the fighting bridge and her top ------------------------------------------------------------------------------------------------------------------------------------------
LP = [(0, -3.0), (3.1, -3.0), (3.15, -.45), (1.98, 2.72), (0, 2.82)]                                   # the lip of its brow
def fighting(out):
    B = P('Fighting_Bridge'); B.crease = 28; out.append(B); sh = SHF(32.5); g = lambda e: [(0, -3.0), (3.1+e, -3.0), (3.15+e, -.45+e*.3), (1.98+e*.7, 2.72+e), (0, 2.82+e)]
    # the brow: a slab with a rolled edge, a comb of knife-edged knees under it; over it the narrow windows, set back behind a second thin lip
    sk(B, [(32.3, g(-.35)), (32.42, g(0)), (32.5, g(.07)), (32.72, g(.05)), (32.8, g(-.02)), (32.8, g(-.25))]); sk(B, [(32.83, g(-.3)), (32.95, g(-.06)), (33.03, g(-.02)), (33.05, g(-.3))]); w = g(-.42)
    for s in (1, -1):
        for (a, b), (c, d), n in ((w[4], w[3], 5), (w[3], w[2], 7)):
            for k in range(n): u0, u1 = (k+.05)/n, (k+.95)/n; B.beam((s*lerp(a, c, u0), 33.35, lerp(b, d, u0)), (s*lerp(a, c, u1), 33.35, lerp(b, d, u1)), .04, .56, 'glass'); B.rod((s*lerp(a, c, k/n), 33.03, lerp(b, d, k/n)+.03), (s*lerp(a, c, k/n), 33.7, lerp(b, d, k/n)+.03), .03, 5, 'grey')
            for k in range(n+1): t = k/n; B.beam((s*lerp(a, c, t), 33.0, lerp(b, d, t)), (s*(lerp(a, c, t)+.3*(n > 5)), 32.9, lerp(b, d, t)+(.36 if n < 6 else .1)), .035, .08, 'grey')
        nx = math.atan2(s*3.17, 1.17)
        for k in range(4): x = .24+.52*k; B.push(T(s*x, 32.4, 2.02)); B.side([(-.1, 0), (.72, 0), (.66, -.12), (.03, -1.35), (-.1, -1.35)], .09, 0, mat='grey'); B.pop()
        for k in range(6): t = (k+.45)/6; x, z = lerp(1.84, 3.1, t), lerp(2.02, -.25, t); B.push(T(s*(x-.06), 32.4, z) @ RY(s*1.06)); B.side([(-.1, 0), (lerp(.66, .3, t), 0), (lerp(.6, .26, t), -.12), (.03, lerp(-1.3, -1.0, t)), (-.1, lerp(-1.3, -1.0, t))], .09, 0, mat='grey'); B.pop()
        # the round balcony on either beam
        o = [(2.9, -.15), (3.55, -.3), (4.15, -.75), (4.55, -1.5), (4.68, -2.5), (4.5, -3.5), (3.95, -4.2), (3.3, -4.45)]; tray(B, o, s, 31.75, 1.15, (3.2, -2.4), .95, .28, r=.5, flat=.3); [big_glasses(B, s*x, 31.8, z, s*a, .14) for x, z, a in ((4.1, -2.9, 1.7), (4.1, -1.5, 1.4))]; lamp60(B, s*4.75, 32.4, -2.9, s*1.7)
        [B.rod((s*x, 33.0, z), (s*x, 33.75, z), .035, 6, 'grey') for x, z in ((3.35, -1.2), (3.55, -2.4), (3.6, -3.6), (3.3, -5.0), (2.5, -6.0))]
    sk(B, [(33.0, [(0, -6.4), (1.6, -6.2), (2.8, -5.3), (3.1, -4.0), (3.1, -2.6), (2.75, -.6), (1.55, 1.6), (0, 1.7)]), (33.75, [(0, -6.4), (1.6, -6.2), (2.8, -5.3), (3.1, -4.0), (3.1, -2.6), (2.75, -.6), (1.55, 1.6), (0, 1.7)])], cap=False)
    # the top: a tall screen right round; ahead a second plate stands before it, flared at head and foot, to throw the wind up
    tp = [(0, -6.55), (1.5, -6.4), (2.9, -5.7), (3.75, -4.5), (4.1, -3.1), (4.0, -1.5), (3.3, -.05), (3.05, .2), (1.88, 2.38), (0, 2.5)]; t_ = lambda e: cr_(grow(tp, e), 4, (7, 8)); y0 = 33.68; sk(B, [(y0-.02, t_(-.5)), (y0, t_(-.03)), (y0+.05, t_(0)), (LIP-.04, t_(.03)), (LIP, t_(.03)), (LIP, t_(-.05)), (FL, t_(-.08))], cap=False); deck_(B, t_(-.07), FL); B.prism(mirror(t_(-.06)), y0, y0+.02, 'grey', top=False); B.tube([(x, LIP, z) for x, z in mirror(t_(-.01))], .04, 6, 'grey', closed=True)
    o_ = [(-3.14, .1), (-1.95, 2.52), (1.95, 2.52), (3.14, .1)]; ux = [(-.83, .55), (-.45, .9), (.45, .9), (.83, .55)]; pf = [(33.66, .16), (33.72, .18), (33.95, .07), (34.4, .03), (34.85, .07), (35.12, .16), (35.17, .16), (35.17, .1), (34.4, -.04), (33.66, .08)]; B.loft([[(x+u[0]*e, v, z+u[1]*e) for v, e in pf] for (x, z), u in zip(o_, ux)], 'grey', caps=True)
    for s in (1, -1):
        W_ = [(.4, 2.1), (1.6, 2.0), (2.75, -.1), (3.6, -1.6), (3.7, -3.1), (3.3, -4.7)]; M_ = Line(W_); [(lambda q, w: (B.lathe([(.15, FL), (.11, FL+.14), (.09, FL+.95), (0, FL+.95)], s*q[0], 0, q[1], 'y', 12, 'grey'), glasses(B, s*q[0], LIP+.05, q[1], s*w)))(M_.at(M_.L*(k+.3)/8.6), .2+.2*k) for k in range(8)]
        # the signal yard off her shoulder: a railed walk run aft along the screen, and from its end the spar tapering out to its tip
        a, b = Vector((s*3.75, 33.98, -6.6)), Vector((s*YARD[1][0], YARD[1][1], YARD[1][2])); B.loft([[(s*(x-w2), 33.55+d, z), (s*(x+w2), 33.55+d, z), (s*(x+w2), 34.0, z), (s*(x-w2), 34.0, z)][::s] for z, x, w2, d in ((-7.9, 4.15, .3, .12), (-7.5, 4.1, .46, .02), (-4.4, 3.9, .46, 0), (-3.6, 3.8, .3, .1))], 'grey', caps=True); rail(B, [(s*3.7, -7.7), (s*4.5, -7.6), (s*4.4, -4.4)], 34.0, .85, 2, .9); B.lathe([(.0, -.1), (.26, -.08), (.32, 0), (.32, .1), (.0, .14)], s*4.0, 34.45, -5.2, 'x', 20, 'dark')
        l = (b-a).length; B.push(T(*a) @ RY(math.atan2((b-a).x, (b-a).z)) @ RX(-math.asin((b-a).y/l))); B.loft([[(-w2, -h2, z), (w2, -h2, z), (w2, .0, z), (-w2, .0, z)] for z, w2, h2 in ((0, .3, .42), (1.5, .2, .34), (4.0, .15, .24), (l, .07, .1))], 'grey', caps=True); B.tube([(0, .75, 1.4), (0, .5, l*.95)], .012, 4, 'rail'); [B.tube([(0, 0, l*t), (0, .68-.2*t, l*t)], .013, 4, 'rail') for t in (.3, .45, .6, .75, .9)]; B.lathe([(.14, 0), (.16, .5), (.1, .72), (0, .76)], 0, 0, 2.2, 'y', 14, 'grey')
        for t, v in ((.86, 1.0), (.99, .9)): B.lathe([(.06, 0), (.04, v), (0, v)], 0, 0, l*t, 'y', 8, 'grey'); [(B.rod((0, v+.06, l*t), (.24*math.sin(q), v+.06, l*t+.24*math.cos(q)), .011, 4, 'dark'), B.lathe([(0, -.06), (.06, 0), (0, .06)], .24*math.sin(q), v+.06, l*t+.24*math.cos(q), 'y', 8, 'dark')) for q in (0, 2.1, 4.2)]
        B.pop()


def head(out):
    """What turns over her top: the fifteen-metre rangefinder's round house and arms, the domed director on its roof, her loop and the bent mast behind."""
    A = P('Tower_Head'); A.crease = 30; out.append(A); A.push(T(0, 0, ZH)); g, t1 = 36.72, 38.15; RD = 2.8
    A.lathe([(2.08, FL-.02), (2.08, 35.45), (2.2, 35.6), (2.2, 35.95), (2.25, 36.0), (2.25, 36.12), (2.1, 36.2), (2.15, 36.45), (2.75, g-.02), (3.12, g-.02), (3.16, g+.02), (3.12, g+.06), (0, g+.06)], 0, 0, 0, 'y', 72, 'grey')
    A.lathe([(RD-.12, g), (RD-.02, g+.2), (RD+.03, g+.42), (RD+.03, t1-.16), (RD-.02, t1-.06), (RD-.2, t1+.02), (0, t1+.06)], 0, 0, 0, 'y', 80, 'grey')
    def bay(a0, a1, y0, y1, off, mat, th=.04, n=8):
        R_ = RD+off; A.loft([[(q*math.sin(a), y, q*math.cos(a)) for q, y in ((R_, y0), (R_+th, y0), (R_+th, y1), (R_, y1))] for a in [lerp(a0, a1, k/n) for k in range(n+1)]], mat, caps=True)
    for a0, a1 in ((-.28, .2), (-.82, -.5)):
        bay(a0, a1, g+.5, g+1.18, .0, 'black', .05); [bay(a0-.03, a1+.03, y-.03, y+.03, .0, 'grey', .11) for y in (g+.47, g+1.21)]; [bay(a-.02, a+.02, g+.46, g+1.22, .0, 'grey', .11, 2) for a in (a0, a1)]; A.push(RY((a0+a1)/2)); [A.lathe([(.05, 0), (.05, .3), (.1, .34), (.1, .5), (0, .52)], e, g+.5, RD+.02, 'y', 12, 'canvas') for e in (-.3, .3)]; A.pop()
    bay(.23, .82, g+.46, g+1.22, .0, 'grey', .12); [bay(-.88, .95, y-.025, y+.025, .0, 'grey', .15, 20) for y in (g+.42, g+1.26)]
    yr, zr = 37.42, -.35
    for s in (1, -1):
        X = 'x' if s > 0 else '-x'; A.lathe([(.9, 1.5), (.86, 2.9), (.7, 3.35), (.55, 3.6), (.53, 6.95), (.62, 7.0), (.64, 7.15), (.64, 7.6), (.6, 7.95), (.44, 8.2), (.2, 8.33), (0, 8.36)], 0, yr, zr, X, 36, 'grey'); A.box(.66, .86, .5, s*7.5, yr, zr+.42, .06, 'grey'); A.cube(.44, .6, .03, s*7.5, yr, zr+.685, 'canvas'); [A.lathe([(.1, 0), (.1, .05), (0, .05)], s*7.5+a, yr+b, zr+.69, 'z', 12, 'dark') for a in (-.1, .1) for b in (-.14, .14)]
        A.loft([[(s*x, y, q) for y, q in ((g-.07, b), (g-.07, a), (g, a), (g, b))] for x, a, b in ((1.2, 2.9, .4), (2.6, 1.5, -.3), (4.0, .75, -.2), (6.8, .6, -.1), (7.9, .85, .2), (8.4, .5, .2))], 'grey', caps=True); c = [(s*x, z) for x, z in ((2.75, 1.4), (4.0, .7), (6.8, .56))]; rail(A, c, g, .8, 2, .95)
        # the wireless set's mattress over either arm
        u0, u1, r0, r1, rz = 2.8, 7.55, yr+.9, yr+2.3, zr+.2; A.cube(u1-u0, r1-r0, .03, s*(u0+u1)/2, (r0+r1)/2, rz-.12, 'grey'); [A.rod((s*u0, v, rz), (s*u1, v, rz), .035, 5, 'grey') for v in (r0, (r0+r1)/2, r1)]; [A.rod((s*lerp(u0, u1, k/10), r0, rz), (s*lerp(u0, u1, k/10), r1, rz), .025, 5, 'grey') for k in range(11)]; [A.rod((s*u, v, rz-.12), (s*u, v, rz+.0), .02, 4, 'grey') for u in (u0, u1) for v in (r0, r1)]; A.cube(u1-u0+.1, .05, .3, s*(u0+u1)/2, r1+.02, rz-.05, 'grey')
        [A.tube(fn.bend([(s*(4.2+.6*k), yr+.5, rz-.1), (s*(4.2+.6*k), yr+.95, rz-.1)], .1, 2), .06, 8, 'dark') for k in range(6)]; [A.box(.2, .22, .2, s*(4.2+.6*k), yr+.72, rz+.02, .03, 'dark') for k in range(6)]
    c = [(2.62*math.sin(a), 2.62*math.cos(a)) for a in [2*pi*k/24 for k in range(25)]]; rail(A, c, t1, .78, 2, 1.0)
    # the domed director
    d = t1+.04; A.lathe([(1.5, d), (1.6, d+.18), (1.7, d+.5), (1.75, d+.95), (1.75, d+1.72), (1.68, d+1.9), (1.45, d+2.12), (1.0, d+2.32), (.5, d+2.42), (0, d+2.45)], 0, 0, 0, 'y', 64, 'grey')
    for a in (.72, -.72, 1.95, -1.95, 2.9): A.push(T(0, d+1.35, 0) @ RY(a)); A.loft([[(x, y, w) for x, y in ((-.42, -.2), (.42, -.2), (.42, .24), (-.42, .24))] for w in (1.45, 2.05)], 'grey', caps=True); A.cube(.66, .3, .03, 0, .02, 2.06, 'canvas' if abs(a) < 1 else 'black'); A.cube(1.0, .04, .7, 0, -.24, 1.95, 'grey'); A.pop()
    for a in (1.45, -1.45): A.push(T(0, d+1.35, 0) @ RY(a)); A.cube(.95, .22, .04, 0, 0, 1.75, 'black'); A.pop()
    c = [(1.62*math.sin(a), 1.62*math.cos(a)) for a in [2*pi*k/20 for k in range(21)]]; rail(A, c, d+1.95, .78, 2, .8); A.lathe([(.5, d+2.3), (.5, d+2.45), (.36, d+2.5), (.34, d+2.95), (.26, d+3.05), (.12, d+3.1), (.12, d+3.25), (0, d+3.3)], 0, 0, 0, 'y', 20, 'grey'); [A.lathe([(.09, .2), (.09, .42), (0, .42)], q, d+v, 0, 'z', 12, 'dark') for q in (-.15, .15) for v in (2.65, 2.9)]
    A.pop(); z = -4.45; A.rod((0, d+2.2, z), (0, 43.0, z), .05, 8, 'grey'); A.ring(.56, .035, 0, 42.3, z, 'x', 28, 6, 'grey'); A.ring(.56, .035, 0, 42.3, z, 'z', 28, 6, 'grey'); [A.rod((0, 41.2, z), (x, d+2.1, z+e), .025, 5, 'grey') for x, e in ((.9, .6), (-.9, .6), (0, -.9))]
    M_ = [(38.1, -5.0), (39.2, -5.3), (40.2, -5.85), (41.2, -6.3), (42.3, -6.5), (43.9, -6.5)]; q = spl(M_, 5); [A.tube([(s*lerp(.32, .07, i/(len(q)-1)), y, w+e*lerp(.16, .06, i/(len(q)-1))) for i, (y, w) in enumerate(q)], .035, 6, 'grey') for s, e in ((1, 0), (-1, 0), (0, -1.6))]; [A.rod((lerp(.32, .07, i/(len(q)-1))*(1 if i % 2 else -1), *q[i]), (lerp(.32, .07, (i+1)/(len(q)-1))*(-1 if i % 2 else 1), *q[i+1]), .018, 4, 'grey') for i in range(len(q)-1)]; A.rod((0, 43.7, -6.5), (0, 44.62, -6.6), .025, 5, 'grey'); [A.rod((s*.05, 43.5, -6.5), (s*.9, d+2.3, -3.4), .016, 4, 'rail') for s in (1, -1)]
def spl(P_, n):
    """A curve through points, eased."""
    q = []
    for i in range(len(P_)-1):
        a, b, c, d = P_[max(0, i-1)], P_[i], P_[i+1], P_[min(len(P_)-1, i+2)]; q += [tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in range(len(b))) for t in [k/n for k in range(n)]]
    return q+[P_[-1]]


# ---- her funnel ---------------------------------------------------------------------------------------------------------------------------------------------------------------
FA, FFWD, FAFT = table([(15.9, 2.75), (20, 2.72), (23, 2.66), (26, 2.58), (29.4, 2.45)]), table([(15.9, -17.2), (19, -17.6), (21, -18.1), (23, -18.65), (26, -19.45), (29.4, -20.4)]), table([(15.9, -27.3), (19.7, -27.45), (22.8, -27.8), (26.6, -28.3), (29.4, -28.65)])
def fo(y, e=0.0, N=72, n=2.35):
    a, f, b = FA(y), FFWD(y), FAFT(y); q = lambda v: math.copysign(abs(v)**(2/n), v); return [((a+e)*q(math.sin(t)), (f+b)/2+((f-b)/2+e)*q(math.cos(t))) for t in [2*pi*i/N for i in range(N)]]
TLT = lambda z: .14*(z+24.5)
def funnel(out):
    A = P('Funnel'); A.crease = 34; out.append(A); fr = lambda y, e=0.0, t=1.0: [(x, y+TLT(z)*t, z) for x, z in fo(y, e)]
    A.loft([fr(y, 0, 0) for y in (15.9, 17.5, 19, 20.5, 22, 23)]+[fr(24.5, 0, .5), fr(26.0), fr(27.25)], 'grey', caps=False); A.loft([fr(27.25), fr(28.3), fr(29.0), fr(29.04, .07), fr(29.16, .1), fr(29.28, .07), fr(29.32, 0), fr(29.42, -.02), fr(29.46, -.12), fr(29.3, -.2), fr(28.0, -.25)], 'gun', caps=False); A.prism([(x, z) for x, z in fo(28.0, -.24)], lambda x, z: 29.1+TLT(z), lambda x, z: 29.16+TLT(z), 'gun')
    # the hoops over her mouth, the two raised covers standing across it
    yc = lambda x, z: 29.42+TLT(z)+.42*max(0, 1-(abs(x)/2.3)**2.2)**.5
    for z in [-20.9-.68*k for k in range(11)]: a = [x for x, q in fo(29.4, -.08) if abs(q-z) < .5 and x > 0]; w = sum(a)/len(a) if a else 1.0; A.tube([(x, yc(x, z)-(.42 if abs(x) > w-.05 else 0)*0, z) for x in [w*(k/7-1) for k in range(15)]], .022, 5, 'gun')
    for x in (-1.5, -.75, 0, .75, 1.5): A.tube([(x, yc(x, z), z) for z in [lerp(-20.8, -28.1, k/10) for k in range(11)]], .018, 5, 'gun')
    for z in (-23.3, -25.6): A.loft([[(x, 29.3+TLT(z)+h*(1-.25*(abs(x)/2.3)**3), z+d) for h, d in ((0, -.35), (.3, .1), (.5, .28), (.55, .2), (.35, -.05), (.0, -.5))] for x in [2.35*(k/6-1) for k in range(13)]], 'gun', caps=True)
    # the collar round it aslant: a thick rolled ledge, low ahead and high aft, and the pipe rail hung under its edge on struts
    sl = lambda z: 22.95-.278*(z+23.3); C = range(72); E = lambda e, dy, k=1.0: [(lambda x, z: (x, sl(z)+dy, z))(*fo(max(21.5, min(25, sl(fo(23, 0)[i][1]))), e)[i]) for i in C]
    A.loft([E(-.05, 1.05), E(.12, .98), E(.45, .84), E(.75, .62), E(.93, .38), E(.97, .2), E(.9, .08), E(.6, .02), E(-.05, .0)], 'grey', caps=False); A.tube(E(.78, -.45), .075, 8, 'grey', closed=True); u, l = E(.72, .05), E(.78, -.45); [A.rod(l[i], u[i], .035, 5, 'grey') for i in range(0, 72, 3)]; w = E(0, -.45); [A.rod(l[i], w[i], .03, 5, 'grey') for i in range(0, 72, 6)]
    A.add(E(.77, -.45)+E(0, -.45), [(i, (i+1) % 72, 72+(i+1) % 72, 72+i) for i in C]+[(72+i, 72+(i+1) % 72, (i+1) % 72, i) for i in C], 'grey')
    def on_(y, z, s, e):
        q = fo(y, e)[:37]; a, b = next(((a, b) for a, b in zip(q, q[1:]) if a[1] >= z >= b[1]), (q[0], q[1])); t = (z-a[1])/((b[1]-a[1]) or 1); return (s*lerp(a[0], b[0], t), y, z)
    # her steam pipes, each side: where they bend as the picture has them
    for s in (1, -1):
        for r, hd, pts in ((.2, 1, [(28.1, -20.55), (23.2, -19.35)]), (.21, 2, [(28.15, -22.1), (26.35, -21.6), (25.05, -20.55), (23.0, -20.1)]), (.21, 2, [(27.6, -23.2), (25.9, -22.75), (24.5, -21.4), (23.3, -21.1)]), (.25, 1, [(27.1, -24.35), (24.0, -23.55)]), (.2, 1, [(26.9, -26.35), (24.6, -25.7)]), (.2, 2, [(26.8, -27.75), (25.2, -27.35)])):
            body = fn.bend([on_(y, z, s, r+.12) for y, z in pts], .4, 5); A.tube(body, r, 16, 'grey'); d = Vector(body[-1]); A.lathe([(r+.03, -.5), (r+.08, -.3), (r+.08, .05), (r+.03, .3), (r, .35)], *d, 'y', 18, 'grey')
            for t in (.02, .5, .97): i = min(len(body)-2, int(t*(len(body)-1))); a, b = Vector(body[i]), Vector(body[i+1]); v = (b-a).normalized(); c = a.lerp(b, .5) if len(body) > 2 else a.lerp(b, t); A.tube([tuple(c-v*.05), tuple(c+v*.05)], r+.05, 16, 'grey')
            h = Vector(body[0]); o = Vector((s*.35, 0, -.25)) if pts[0][1] > -27 else Vector((s*.15, 0, -.4))
            for q in ((0,) if hd == 1 else (-1, 1)): w = Vector((0, 0, q*.28)); m = fn.bend([tuple(h-Vector((0, .05, 0))), tuple(h+w*.5+Vector((0, .35, 0))), tuple(h+w+Vector((0, .6, 0))+o*.5), tuple(h+w+Vector((0, .95, 0))+o)], .25, 5); [A.tube(m[i:i+2], lerp(r, r*.55, (i/len(m))**2), 14, 'gun') for i in range(len(m)-1)]
        q = on_(25.9, -20.9, s, .5); A.prism([(q[0]-s*.45, q[2]-.55), (q[0]+s*.2, q[2]-.55), (q[0]+s*.2, q[2]+.55), (q[0]-s*.45, q[2]+.55)], 25.84, 25.9, 'grey'); rail(A, [(q[0]-s*.2, q[2]-.5), (q[0]+s*.18, q[2]-.5), (q[0]+s*.18, q[2]+.5), (q[0]-s*.2, q[2]+.5)], 25.9, .9, 2, .6)
    fz = lambda y: FFWD(y)+.14; flight(A, (-.5, 23.7, fz(23.7)), (-.5, 29.3, fz(29.3)+.0), .5, 'grey')
    # the swelling that runs forward and down off her foot, the railed walk round it, the broad slope under that
    hp = lambda y, e=0.0, n=40: (lambda t, a, f, b: [((a+e)*math.sin(q), (f+b)/2+((f-b)/2+e)*math.cos(q)) for q in [2*pi*i/n for i in range(n)]])(0, table([(16, 4.2), (17.2, 3.9), (17.9, 3.5), (18.6, 3.15), (19.6, 2.85), (20.6, 2.55), (21.4, 2.1), (21.9, 1.2)])(y), table([(16, -10.9), (17.0, -12.4), (17.9, -14.2), (18.6, -15.0), (19.6, -16.1), (20.6, -17.1), (21.4, -17.9), (21.9, -18.5)])(y), -24.0)
    A.loft([[(x, y, z) for x, z in hp(y)] for y in (15.95, 16.5, 17.2, 17.9, 18.25, 18.6, 19.1, 19.6, 20.1, 20.6, 21.0, 21.4, 21.7, 21.9)], 'grey', caps=True); w = hp(18.1, .42); W_ = [p for p in w if p[1] > -20.8]; W_ = sorted(W_, key=lambda p: math.atan2(p[0], p[1]+20)); A.prism(W_, 17.92, 18.05, 'grey'); A.tube([(x, 17.98, z) for x, z in W_], .09, 8, 'grey'); rail(A, W_, 18.05, .9, 2, 1.1)
    # the sloped casing abaft it, a ladder up either side
    A.loft([[(x, y, z) for x, z in ((-2.0, a), (2.0, a), (1.75, b), (-1.75, b))] for y, a, b in ((15.9, -26.5, -29.6), (17.6, -26.5, -28.95), (20.3, -26.6, -28.05), (20.5, -26.7, -27.9))], 'grey', caps=True); [flight(A, (s*1.2, 16.0, -29.62), (s*1.2, 20.2, -28.15), .42) for s in (1, -1)]


# ---- abaft it ----------------------------------------------------------------------------------------------------------------------------------------------------------------
def after_tower(out):
    A = P('After_Tower'); A.crease = 34; out.append(A); z0 = AZ; el = lambda a, f, b, y, n=48: [(a*math.sin(t), y, (f+b)/2+(f-b)/2*math.cos(t)) for t in [2*pi*i/n for i in range(n)]]
    A.loft([el(3.1, -37.6, -42.4, 13.3), el(2.75, -37.7, -41.9, 13.9), el(2.45, -37.8, -41.5, 15.0), el(2.25, -37.9, -41.35, 17.0), el(2.15, -37.95, -41.3, 20.9)], 'grey', caps=True)
    # the stage under her rangefinder: round ahead and abaft, its bowls drawn down to the column either side
    st = [(0, -42.1), (1.5, -41.95), (2.8, -41.5), (3.9, -40.8), (4.35, -39.8), (4.4, -38.6), (4.1, -37.4), (3.4, -36.55), (2.4, -36.15), (0, -36.0)]; o = lambda e, k=0.0: [(x*(1-k), lerp(z, -39.3, k)) for x, z in cr_(grow(st, e), 4)]; sk(A, [(18.5, o(0, .25)), (18.55, o(0, .08)), (18.75, o(0, .0)), (20.72, o(0)), (20.8, o(-.06))]); A.prism(mirror(o(0, .25)), 18.48, 18.52, 'grey')
    for s in (1, -1): A.loft([[(s*(lerp(2.6, 1.6, t)+r*math.sin(a)), y, -39.0+r*1.05*math.cos(a)) for a in [2*pi*i/36 for i in range(36)]][::s] for y, r, t in ((15.5, .2, 1), (16.3, .6, .75), (17.3, 1.1, .4), (18.0, 1.45, .15), (18.55, 1.6, 0))], 'grey', caps=True); rail(A, [(s*x, z) for x, z in o(-.15)[6:-4]], 20.8, .8, 2, 1.1); glasses(A, s*3.7, 21.7, -38.4, s*1.5); A.lathe([(.24, 20.8), (.2, 21.5), (0, 21.5)], s*3.7, 0, -38.4, 'y', 14, 'grey')
    A.push(T(0, 0, z0)); a, b = 20.98, 23.15; A.lathe([(2.0, a-.25), (2.0, a), (2.3, a+.06), (2.5, a+.4), (2.55, a+.8), (2.55, b-.2), (2.45, b-.05), (2.25, b), (0, b+.04)], 0, 0, 0, 'y', 72, 'grey'); rail(A, [(2.38*math.sin(t), 2.38*math.cos(t)) for t in [2*pi*i/22 for i in range(23)]], b, .8, 2, 1.0)
    for w in (.35, -.35, 2.6): A.push(T(0, a+1.3, 0) @ RY(w)); A.box(.72, .6, .16, 0, 0, 2.5, .04, 'grey'); A.cube(.56, .44, .03, 0, 0, 2.59, 'black'); A.pop()
    yr = 22.1
    for s in (1, -1): X = 'x' if s > 0 else '-x'; A.lathe([(.86, 1.6), (.84, 2.75), (.6, 3.05), (.55, 3.2), (.52, 4.5), (.6, 4.55), (.6, 5.3), (.5, 5.62), (0, 5.66)], 0, yr, .25, X, 32, 'grey'); A.box(.6, .74, .4, s*4.95, yr, .62, .04, 'grey'); A.cube(.42, .54, .03, s*4.95, yr, .835, 'canvas'); A.loft([[(s*x, y, q) for y, q in ((a-.02, p), (a-.02, w), (a+.05, w), (a+.05, p))] for x, w, p in ((2.0, 1.6, -.2), (3.2, 1.15, .3), (5.2, 1.15, .6), (5.8, 1.0, .7))], 'grey', caps=True); flight(A, (s*2.45, a+.1, -1.0), (s*2.45, b+.1, -1.0), .42)
    A.lathe([(1.5, b), (1.62, b+.2), (1.72, b+.6), (1.75, b+1.0), (1.74, b+1.4), (1.62, b+1.65), (1.3, b+1.86), (.7, b+2.0), (0, b+2.05)], 0, 0, 0, 'y', 56, 'grey')
    for w in (1.5, -1.5, 3.3, -.55, .55): A.push(T(0, b+1.05, 0) @ RY(w)); A.loft([[(x, y, e) for x, y in ((-.44, -.2), (.44, -.2), (.44, .24), (-.44, .24))] for e in (1.45, 1.98)], 'grey', caps=True); A.cube(.72, .32, .03, 0, .02, 1.99, 'black'); A.cube(1.0, .04, .6, 0, -.24, 1.9, 'grey'); A.pop()
    A.lathe([(.44, b+1.9), (.44, b+2.1), (.32, b+2.15), (.3, b+2.55), (.2, b+2.68), (.12, b+2.85), (0, b+2.9)], 0, 0, 0, 'y', 20, 'grey'); rail(A, [(1.56*math.sin(t), 1.56*math.cos(t)) for t in [2*pi*i/18 for i in range(19)]], b+1.65, .85, 2, .8); A.pop()


def mainmast(out):
    """Her mainmast: a tripod of short stout legs to a swelling knot, a stem raked aft over it with a lamp's stage, then a dark pole, and two long legs raking out and aft, laced to each other."""
    A = P('Mainmast'); A.crease = 40; out.append(A); N, S, TP_ = (Vector(MAST[k]) for k in ('node', 'stage', 'tip')); G = {s: Vector((s*MAST['leg'][0], *MAST['leg'][1:])) for s in (1, -1)}
    for s in (1, -1): a, b = Vector((s*1.75, HD2-.05, -29.3)), N+Vector((s*.1, -.2, .05)); c = a.lerp(b, .22); A.tube([tuple(a), tuple(c)], .24, 18, 'grey'); A.lathe([(.25, -.4), (.34, -.15), (.34, .15), (.25, .4)], *c, 'y', 20, 'grey'); A.tube([tuple(c), tuple(b)], .29, 20, 'grey')
    A.tube([(0, HD2-.05, -32.6), tuple(N-Vector((0, .2, 0)))], .22, 18, 'grey'); A.lathe([(.34, -.95), (.44, -.6), (.48, 0), (.44, .5), (.34, .85)], *N, 'y', 26, 'grey'); A.tube([tuple(N), tuple(S.lerp(N, -.25))], .3, 20, 'grey')
    A.prism([(.9, S.z-1.9), (.9, S.z+.2), (-.9, S.z+.2), (-.9, S.z-1.9)], S.y-.1, S.y, 'grey'); rail(A, [(-.85, S.z+.15), (-.85, S.z-1.85), (.85, S.z-1.85), (.85, S.z+.15)], S.y, .85, 2, .9); A.lathe([(.12, 0), (.12, .4), (.3, .5), (.36, .75), (.28, 1.0), (0, 1.1)], .35, S.y, S.z-1.3, 'y', 18, 'grey')
    us.pole(A, tuple(S), tuple(TP_), table([(S.y, .24), (34, .19), (42.5, .12)]), 18, 'dark') if 0 else [A.tube([tuple(S.lerp(TP_, k/8)), tuple(S.lerp(TP_, (k+1)/8))], lerp(.24, .12, k/8), 16, 'dark') for k in range(8)]; on = lambda y: tuple(S.lerp(TP_, (y-S.y)/(TP_.y-S.y))); base = N+Vector((0, .5, -.15))
    P_ = lambda s, t: tuple((base+Vector((s*.25, 0, 0))).lerp(G[s], t))
    for s in (1, -1):
        [A.tube([P_(s, k/7), P_(s, (k+1)/7)], lerp(.22, .11, k/7), 14, 'grey' if k < 1 else 'dark') for k in range(7)]; A.lathe([(.12, 0), (.16, .1), (.16, .35), (.06, .4), (0, .42)], *G[s], 'y', 12, 'dark')
        [A.rod(on(v), P_(s, u), .07, 8, 'dark') for u, v in ((.35, 31.8), (.6, 31.8))]
    mid = lambda t: tuple((Vector(P_(1, t))+Vector(P_(-1, t)))/2); [A.rod(P_(1, t), P_(-1, t), .075, 9, 'dark') for t in (.35, .6)]; A.rod(mid(.6), P_(1, .35), .05, 7, 'dark'); A.rod(mid(.6), P_(-1, .35), .05, 7, 'dark'); A.lathe([(.14, 0), (.16, .1), (.16, .35), (0, .42)], *TP_, 'y', 12, 'dark')
    [A.tube([(on(v)[0]-.18, v, on(v)[2]+.1), (on(v)[0]-.18, v, on(v)[2]+.32), (.18, v, on(v)[2]+.32), (.18, v, on(v)[2]+.1)], .013, 4, 'rail') for v in [25.4+.38*k for k in range(40)]]
