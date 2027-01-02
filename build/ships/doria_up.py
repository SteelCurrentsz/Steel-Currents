"""Steel Currents: Naval Battles. Andrea Doria's upperworks, traced off the owner's five pictures of her (2 Jan 2027): a camera was solved for each of four of them together off where her
guns, funnels, masts and ends stand, and every place and height below was read through them. Plain plate all through: the round foot, the low screen swept round its fore side and the flat
block abaft it; the bridge with its round front and flat sides, two rows of windows, canvas along its wings; the open collar with the great lamp before it; the neck; the rangefinders' ring
drawn out aft in two smooth ears; the tall plain drum of the director. Two slim banded funnels cut aslant, the round high-angle directors between them, the after tower with its flared head
and the tall box on it, her boats. Outlines run up her port side. Metres: z from her middle, y from her waterline."""
from kgv_up import *
from kgv_up import _port
from vanguard_up import fin
import inspect, roma_up
_src = inspect.getsource(roma_up.barge).replace("def barge", "def barge_").replace("y1, 'grey', top=False)", "y1, 'white', top=False)").replace("math.cos(a*1.4), 'grey'", "math.cos(a*1.4), 'white'").replace("H+.66, 'grey'", "H+.66, 'white'")
_ns = dict(vars(roma_up)); exec(_src, _ns); barge_ = _ns['barge_']                            # the Littorio's barge with its cabin painted white
from scharnhorst_up import plate_ as scr_

MD = None                                                                                     # her deck, lent by doria.py
HC, AH = 9.5, 6.72                                                                             # the roof of her long house, and of the low one abaft the break
TZ, BZ = 14.62, 16.1                                                                           # the middle of her tower's drums, and of her bridge's round front
P1, B0, WG, WT, CO, CT = 14.55, 15.8, 18.3, 19.6, 20.25, 21.3                                    # the screen's head; her bridge's foot; the wings' canvas; the collar's
PF = 12.6                                                                                      # the platform under the battery's directors
MZ, AZ = 7.95, -34.75
DIR, HA = (6.1, 6.9), (5.3, -9.55)
LAMPS = [('sl_eu120', 2.1, CO+.75, 17.1, 1), ('sl_eu120', -2.1, CO+.75, 17.1, -1), ('sl_eu120', 1.95, 17.35, -35.0, 1), ('sl_eu120', -1.95, 17.35, -35.0, -1), ('sl_eu120', 0, 22.35, -31.3, 1)]


def U_(x, z): return MD(x, z)-.06
def cir(r, z, n=64, x=0.0): return [(x+r*math.sin(2*pi*i/n), z+r*math.cos(2*pi*i/n)) for i in range(n)]
def drum(p, x, z, prof, n=64, mat='grey'): p.lathe(prof, x, 0, z, 'y', n, mat)
def hp(p, r, x, y, z, t=.035): p.ring(r, t, x, y, z, 'y', 64, 6, 'grey')
def walls(p, q, y0, y1, mat='grey'): p.prism(q, y0, y1, mat, top=False, bottom=False)
def cap_(p, q, y, mat='deck'): p.prism(q, y-.05, y, mat)
def canvas(p, q, y0, y1, closed=False, every=1.0):
    "a screen of canvas laced along its rails: its plate, the rail over it, the posts showing through"
    scr_(p, q, y0, y1, closed, .05) if False else p.wall(q, y0, y1, .05, 'canvas', closed=closed)
    for y in (y0, y1): p.tube([(x, y, z) for x, z in q], .035, 6, 'grey', closed=closed)
    d = 0
    for a, b in zip(q, q[1:]):
        d += math.dist(a, b)
        if d > every: p.rod((b[0], y0-.05, b[1]), (b[0], y1+.02, b[1]), .032, 6, 'grey'); d = 0
def smooth_(q, n=5): return catm(q, n)
def oval_raft(p, x, y, z, w, l=2.6, h=1.85): p.push(T(x, y, z) @ RY(w)); float_(p, T(0, 0, -.05), l, h); p.pop()
def buoy(p, x, y, z, w): p.push(T(x, y, z) @ RY(w)); p.ring(.34, .075, 0, 0, .05, 'z', 24, 8, 'red'); [p.box(.15, .17, .17, .34*math.cos(a), .34*math.sin(a), .05, .02, 'white') for a in [pi/4+pi/2*k for k in range(4)]]; p.pop()


# ---- the foot of her tower, the screen round it, the directors of her 135 mm --------------------------------------------------------------
FR = smooth_([(0, 19.75), (1.9, 19.4), (3.7, 18.6), (4.6, 17.6), (4.85, 16.5), (4.72, 15.5), (4.25, 14.95), (3.3, 14.85)], 6)
def foot(out):
    B = P('Tower_Foot'); B.crease = 32; out.append(B); R = 2.85; y0 = 6.3; cz = 14.75
    drum(B, 0, cz, [(R, y0), (R, B0+.1)]); hp(B, R+.01, 0, 10.9, cz, .03); walls(B, both_([(R, 9.6), (R, cz)]), HC-.05, 13.1); walls(B, both_([(2.75, 10.9), (2.8, cz)]), 13.0, B0+.05)
    for s in S_:
        for a, y in ((.5, 11.9), (1.1, 8.3)): eye(B, s*R*math.sin(a), y, cz+R*math.cos(a), s*a, .17)
        B.door(s*R, HC+.08, 12.6, 'x+' if s > 0 else 'x-', .72, 1.65)
        a = 1.25; oval_raft(B, s*(R+.15)*math.sin(a), 11.75, cz+(R+.15)*math.cos(a), s*a, 2.9, 1.9)
    # the screen swept round her front on its flared underside, its head rolled, its floor inside
    q = whole_(FR); sh = lambda e: [(x*e, cz+(z-cz)*e) for x, z in q]
    B.loft([[(x, 12.55, z) for x, z in sh(.8)], [(x, 12.85, z) for x, z in sh(.97)], [(x, 13.1, z) for x, z in q], [(x, P1, z) for x, z in q]], 'grey', caps=False); B.prism(sh(.8), 12.53, 12.6, 'grey')
    B.prism(sh(.985), 13.2, 13.26, 'deck'); scr_(B, sh(.985), 13.26, P1); B.tube([(x, P1, z) for x, z in q], .07, 8, 'grey')
    for s in S_:
        # the lower wall abaft it: in close to the trunk, then out round the after look-out
        w = smooth_([(s*x, z) for x, z in ((3.15, 14.9), (3.1, 13.2))], 1)+smooth_([(s*x, z) for x, z in ((3.15, 13.1), (3.7, 12.9), (3.95, 12.2), (3.8, 11.5), (3.3, 11.05))], 5); f = w+[(s*1.5, 11.05), (s*1.5, 14.9)]
        B.prism(f, 13.0, 13.1, 'grey'); cap_(B, f, 13.14); scr_(B, w, 13.1, P1); B.tube([(x, P1, z) for x, z in w], .05, 7, 'grey')
        for x, z in ((3.6, 12.2), (4.0, 16.9), (2.2, 18.5)): B.lathe([(.09, 0), (.09, .75), (.2, .8), (.2, 1.0), (0, 1.02)], s*x, 13.2, z, 'y', 14, 'grey')
        B.box(.9, .35, .45, s*4.0, 14.5, 16.9, .05, 'dark'); B.rod((s*3.5, 14.75, 17.2), (s*4.5, 14.75, 16.6), .09, 10, 'dark')
def whole_(q): return [(-x, z) for x, z in q[:0:-1]]+q                                          # a run from her middle line aft up her port side, as one from starboard to port
def both_(q): return q+[(-x, z) for x, z in q[::-1]]


PL = smooth_([(5.0, 8.35), (6.4, 8.45), (7.7, 8.0), (8.7, 7.0), (8.95, 5.9), (8.6, 4.8)], 4)+[(7.2, 3.1), (6.2, 2.55), (4.5, 1.6)]
def platforms(out):
    A = P('Gun_Platforms'); A.crease = 32; out.append(A)
    for s in S_:
        # the tall house the battery's director stands on, standing out past her long house on its pillars
        q = [(s*4.4, 8.35)]+[(s*x, z) for x, z in PL]+[(s*4.4, 1.6)]; A.prism(q, HC, PF-.02, 'grey'); cap_(A, q, PF, 'grey'); A.tube([(x, PF-.01, z) for x, z in q], .035, 6, 'grey', closed=True); A.tube([(x, HC+.02, z) for x, z in q], .035, 6, 'grey', closed=True)
        A.door(s*4.38, HC+.05, 5.0, 'x-' if s > 0 else 'x+', .7, 1.7) if False else None
        for x, z, r in ((8.3, 4.6, .42), (8.5, 6.9, .09), (6.2, 8.1, .09)): post(A, s*x, z, U_(x, z), HC, r)
        x, z = DIR; drum(A, s*x, z, [(1.05, PF), (1.05, PF+.35), (1.22, PF+.4), (1.3, PF+.62), (1.22, PF+.8), (1.12, PF+.85), (1.12, PF+1.1)], 48)
        # the director: a round house cut off aslant on its face, two slots and a port in the slope, an ear at each side
        with A.at(T(s*x, PF+1.1, z) @ RY(s*.95)):
            N = 48; lo = [(1.12*math.sin(2*pi*k/N), 1.12*math.cos(2*pi*k/N)) for k in range(N)]; top = [(a*.98, min(c, .25)) for a, c in lo]; A.loft([[(a, 0, c) for a, c in lo], [(a, .45, c) for a, c in lo], [(a, 1.5 if c < .2 else 1.5-.0*c, d) for (a, c), (_, d) in zip(lo, top)], [(a*.9, 1.62, d*.9) for (a, c), (_, d) in zip(lo, top)]], 'grey', caps=True)
            A.push(T(0, .98, .78) @ RX(-.66)); [A.cube(.15, .7, .03, e, 0, .04, 'black') for e in (-.55, .55)]; A.lathe([(.17, 0), (.17, .05), (0, .05)], 0, 0, .0, 'z', 18, 'black'); A.pop()
            for e in (-1, 1): A.lathe([(.16, 0), (.16, .25), (.33, .27), (.33, .6), (.25, .68), (0, .7)], e*1.05, .75, -.1, 'x' if e > 0 else '-x', 22, 'grey')
        A.lathe([(.42, PF), (.38, PF+.2), (.22, PF+.36), (0, PF+.42)], s*7.6, 0, 6.5, 'y', 26, 'wood'); A.lathe([(.45, PF), (.45, PF+.12), (0, PF+.12)], s*7.1, 0, 4.4, 'y', 28, 'grey'); [A.rod((s*7.1+e, PF+.1, 4.4), (s*7.1+e, PF+.55, 4.4), .1, 10, 'grey') for e in (-.17, .17)]
        # the tray along its side with five cowled ventilators in a row
        o = [(7.9, 6.05), (9.05, 5.75), (9.5, 5.2), (9.45, 4.3), (7.75, -.45), (6.7, -.3), (6.9, 2.2)]; t = [(s*x, z) for x, z in o]; A.loft([[(s*x, 10.35+.55*min(1, max(0, (5-z)/4)), z) for x, z in o], [(x, 11.45, z) for x, z in t]], 'grey', caps=True); A.tube([(x, 11.45, z) for x, z in t], .035, 6, 'grey', closed=True)
        for k in range(5):
            x, z = lerp(8.85, 7.25, k/4), lerp(4.75, .15, k/4); A.lathe([(.5, 11.45), (.5, 11.62), (.62, 11.68), (.62, 11.92), (.42, 12.1), (.4, 12.16)], s*x, 0, z, 'y', 26, 'grey'); A.push(T(s*x, 12.4, z) @ RY(s*pi/2)); A.box(.74, .56, .66, 0, 0, 0, .1, 'grey'); A.cube(.42, .3, .03, 0, 0, .33, 'dark'); A.pop()
        for x, z in ((9.3, 4.9), (7.55, -.2)): post(A, s*x, z, U_(x, z), 10.7, .1)
        # a little round gun stand hung on the edge of her long house
        for z in (-2.9, -17.4): A.lathe([(.9, HC-.45), (1.45, HC-.2), (1.45, HC-.02)], s*6.3, 0, z, 'y', 40, 'grey') if False else None
        # the high-angle director: a broad drum on a bare column, a sighting arm with its box out fore and aft, a round capped roof
        x, z = HA; drum(A, s*x, z, [(.87, U_(x, z)), (.87, 13.1), (1.0, 13.25), (1.62, 13.42), (1.76, 13.62), (1.8, 13.7), (1.84, 15.9), (1.84, 16.05), (1.72, 16.12), (1.55, 16.3), (0, 16.34)], 64); hp(A, 1.83, s*x, 15.95, z, .03); hp(A, 1.79, s*x, 13.7, z, .03)
        A.lathe([(.42, 16.3), (.42, 16.42), (.2, 16.45), (.17, 17.0), (0, 17.02)], s*x, 0, z, 'y', 24, 'dark')
        for e, c in ((0, 1.1), (0, -1.1), (.85, .2)): A.lathe([(.18, 16.28), (.18, 16.42), (.1, 16.45), (.1, 16.72), (0, 16.74)], s*(x+e), 0, z+c, 'y', 16, 'dark')
        for e in (-1, 1): A.box(.75, .5, 1.1, s*x, 15.1, z+e*2.15, .03, 'grey'); A.box(.85, .8, .8, s*x, 15.1, z+e*2.75, .03, 'grey'); A.cube(.03, .34, .34, s*(x+.43), 15.1, z+e*2.75, 'black')
        A.push(T(s*(x+1.84), 14.95, z) @ RY(s*pi/2)); A.lathe([(.2, 0), (.2, .05), (0, .05)], -.25, 0, -.06, 'z', 20, 'black'); A.lathe([(.2, 0), (.2, .06), (0, .06)], .25, 0, -.06, 'z', 20, 'grey'); A.pop()
        # the walk from it aft to her long house behind a curved bulwark
        w = smooth_([(s*a, c) for a, c in ((6.1, -8.9), (6.35, -9.9), (6.2, -11.2), (5.6, -12.3), (4.9, -12.7))], 4); f = w+[(s*4.2, -12.7), (s*4.2, -8.9)]; A.prism(f, 11.1, 11.25, 'grey'); A.loft([[(a, 10.55+.45*k/(len(w)-1), c) for k, (a, c) in enumerate(w)], [(a, 12.3, c) for a, c in w]], 'grey', caps=False) if False else scr_(A, w, 11.1, 12.3); A.tube([(a, 12.3, c) for a, c in w], .035, 6, 'grey'); post(A, s*5.6, -12.2, HC, 11.1, .09)
        ladder(A, s*x, 7.2, 13.0, z+.9, 'z+')


# ---- her bridge: a round front, flat sides, two rows of windows, the wings in canvas, the open collar over it ------------------------------------
RB = 3.2
COL = smooth_([(.25, 19.75), (1.2, 19.4), (2.3, 19.0), (3.25, 18.2), (3.5, 17.2), (3.15, 16.0), (2.75, 14.7), (2.5, 13.3), (2.2, 12.1), (1.9, 11.2)], 5)
WNG = smooth_([(3.22, 16.0), (3.6, 15.0), (3.6, 13.6), (3.15, 12.1), (2.2, 10.7), (1.3, 9.4), (1.0, 8.7)], 5)
def ushape(r, aft, n=48): return [(2.2, aft), (2.85, aft+1.4), (r-.06, 13.6)]+[(r*math.sin(a), BZ+r*math.cos(a)) for a in [lerp(pi/2, 0, i/(n//2)) for i in range(n//2+1)]]
def front(p, r, y, h, a0, a1, n, gap):
    "a run of windows let into the round front between two bearings, close set, square to the plate"
    d = (a1-a0)/n
    for i in range(n):
        a = a0+d*(i+.5); w = 2*r*math.sin(d/2)-gap; p.push(T(r*math.cos(d/2)*math.sin(a), y, BZ+r*math.cos(d/2)*math.cos(a)) @ RY(a)); p.cube(w, h, .05, 0, 0, .02, 'black'); p.pop()
def bridge(out):
    B = P('Bridge'); B.crease = 32; out.append(B); k = lambda r, y: [(x, y, z) for x, z in both_(ushape(r, 10.9))]
    B.loft([k(2.9, B0-.25), k(3.12, B0), k(RB, B0+.15), k(RB, CO)], 'grey', caps=True); B.tube(k(RB+.01, 17.28)[3:-3], .03, 6, 'grey'); B.tube(k(RB+.01, 18.95)[3:-3], .022, 5, 'grey'); B.tube(k(RB+.01, 18.6)[3:-3], .018, 5, 'grey')
    front(B, RB+.01, 17.69, .74, -pi/2, pi/2, 9, .2); front(B, RB+.01, 19.95, .42, -pi/2, pi/2, 13, .24)
    B.push(T(RB*math.sin(.18), 17.69, BZ+RB*math.cos(.18)) @ RY(.18)); [B.cube(.05, .84, .05, e, 0, .07, 'grey') for e in (-.42, .42)]; B.cube(.86, .05, .05, 0, .2, .07, 'grey'); B.ring(.24, .035, 0, -.1, .09, 'z', 24, 6, 'grey'); B.pop()
    for s in S_:
        S = 'x+' if s > 0 else 'x-'
        B.push(T(s*3.14, 0, 14.3) @ RY(s*pi/2)); [B.cube(.55, .11, .04, e, y, .03, 'black') for e, y in ((.3, 18.0), (-1.9, 18.0), (.9, 19.95))]; B.pop(); eye(B, s*3.18, 17.45, 13.9, s*pi/2, .2)
        # the walk at her side behind plain plate, her side light let into it
        q = [(s*x, z) for x, z in [(3.2, 16.02)]+smooth_([(4.0, 15.65), (4.25, 14.7), (4.2, 13.6), (3.7, 12.4), (2.75, 11.2)], 4)]; f = q+[(s*2.0, 11.2), (s*2.6, 16.02)]
        B.prism(f, B0-.12, B0, 'grey'); cap_(B, f, B0+.05); scr_(B, q, B0-.1, 17.05); B.tube([(x, 17.05, z) for x, z in q], .035, 6, 'grey'); B.tube([(x, B0-.1, z) for x, z in q], .03, 6, 'grey')
        B.box(.34, .52, .2, s*4.28, 16.35, 13.05, .03, 'grey'); B.box(.3, .5, 1.15, s*4.25, 16.35, 13.95, .03, 'red' if s > 0 else 'dark')
        B.push(T(s*3.55, 17.05, 15.95) @ RY(s*.55)); B.box(.75, .42, .3, 0, .0, 0, .05, 'grey'); B.pop(); B.lathe([(.07, B0), (.07, 17.25), (.32, 17.32), (.32, 17.4), (.2, 17.45), (0, 17.46)], s*3.75, 0, 15.1, 'y', 20, 'grey')
        B.lathe([(.06, B0), (.06, 17.2), (0, 17.2)], s*3.3, 0, 12.3, 'y', 12, 'grey'); B.lathe([(.28, 0), (.3, .3), (.3, .55), (0, .56)], s*3.3, 17.45, 12.1, 'z', 20, 'grey')
        # the wing over it, closed in canvas all the way aft
        q = [(s*x, z) for x, z in WNG]; B.prism(q+[(s*.0, 8.7), (s*.0, 15.9)], WG-.1, WG, 'grey'); canvas(B, q, WG, WT, every=2.6); buoy(B, s*3.2, 19.05, 12.0, s*(pi/2+.4)); post(B, s*1.0, 9.1, 13.1, WG, .05)
    canvas(B, [(-1.0, 8.7), (1.0, 8.7)], WG, WT); B.lathe([(.16, 19.6), (.34, 19.7), (.22, 20.1), (.08, 20.3), (0, 20.32)], 0, 0, 9.0, 'y', 20, 'brass')
    # the open bridge: canvas that swells round a great lamp at each side, a gap in it ahead for the compass's stand
    w = COL+[(-x, z) for x, z in COL[::-1]]; B.prism(w, CO-.14, CO, 'grey', top=False); B.prism(w, CO-.02, CO, 'deck', bottom=False)
    for s in S_:
        q = [(s*x, z) for x, z in COL]; canvas(B, q, CO, CT, every=2.4); B.tube([(x, CO-.07, z) for x, z in q], .06, 7, 'grey')
        B.lathe([(.5, 0), (.5, .1), (.3, .2), (.3, .75), (0, .75)], s*2.1, CO, 17.1, 'y', 28, 'grey')
        q = [(s*1.9, 11.2), (s*1.9, 10.0), (s*.9, 9.9)]; canvas(B, q, CO, CT, every=2); B.prism([(s*.3, 11.4), (s*1.9, 11.4), (s*1.9, 10.0), (s*.3, 10.0)], CO-.14, CO, 'grey')
    B.box(.5, .75, .35, 0, CO+.35, 19.75, .04, 'grey'); [B.rod((e, CO+.1, 19.8), (0, CO+.3, 21.35), .05, 8, 'grey') for e in (-.3, .3)]; B.ring(.3, .025, -.5, CT+.25, 19.4, 'x', 24, 6, 'grey')
    B.lathe([(.22, CO), (.2, CT-.3), (.3, CT-.25), (.28, CT+.15), (0, CT+.2)], 0, 0, 18.4, 'y', 20, 'grey'); B.tube([(-.35, CT-.05, 18.4), (.9, CT+.1, 18.1)], .06, 8, 'grey'); [B.lathe([(.06, CO), (.06, CT+.1), (.13, CT+.12), (.13, CT+.35), (0, CT+.36)], e, 0, 18.3, 'y', 12, 'grey') for e in (-.9, 1.1)]
    # the platform at the foremast's foot, its canvas bellied out to each side
    q = smooth_([(1.0, 10.2), (2.4, 10.0), (3.6, 9.4), (4.25, 8.4), (4.3, 7.2), (3.9, 6.0), (2.6, 5.1), (0, 4.75)], 5); f = q+[(-x, z) for x, z in q[-2::-1]]
    B.prism(f, 15.55, 15.72, 'grey'); cap_(B, f, 15.74); canvas(B, f, 15.72, 17.2, every=2.6); [buoy(B, s*x, 16.5, z, s*w_) for s in S_ for x, z, w_ in ((3.75, 9.25, .75), (4.2, 6.5, 1.85))]
    for s in S_: [post(B, s*x, z, 13.0 if z > 9 else HC, 15.6, .1) for x, z in ((3.3, 5.9), (3.2, 9.2))]
    walls(B, both_([(1.9, 5.6), (1.9, 9.8)]), HC, 15.6)
    for s in S_: B.beam((s*2.4, 13.15, 9.6), (s*2.2, 15.8, 10.9), .5, .06, 'grey')


# ---- her tower: the neck, the ring with the ears, the director's drum ---------------------------------------------------------------------
def tower(out):
    B = P('Tower'); B.crease = 32; out.append(B)
    drum(B, 0, TZ, [(2.44, CO-.02), (2.2, 22.45), (2.2, 22.9)]); hp(B, 2.21, 0, 22.5, TZ, .03); hp(B, 2.06, 0, 22.95, TZ, .09)
    R = 2.67; h = [(0, 10.45), (2.5, 10.6), (3.25, 12.4)]+[(R*math.sin(a), TZ+R*math.cos(a)) for a in [lerp(1.66, 0, i/26) for i in range(27)]]
    o = h[1:]+[(-x, z) for x, z in h[-2:0:-1]]; k = lambda e, y: [(x*(1-e/2.6), y, TZ+(z-TZ)*(1-e/3.6)) for x, z in o]
    B.loft([k(.12, 23.12), k(0, 23.25), k(0, 25.6), k(.05, 25.7), k(.9, 25.84)], 'grey', caps=True); B.tube(k(-.01, 25.6), .035, 6, 'grey', closed=True); B.tube(k(-.005, 23.27), .03, 6, 'grey', closed=True)
    for s in S_:
        a, b = (2.66, 14.38), (3.25, 12.4); B.push(T(s*(a[0]+b[0])/2, 0, (a[1]+b[1])/2) @ RY(s*math.atan2(a[1]-b[1], b[0]-a[0])) if False else T(s*(a[0]+b[0])/2, 0, (a[1]+b[1])/2) @ RY(s*(pi/2-math.atan2(b[0]-a[0], a[1]-b[1])))); [B.cube(.48, .78, .04, 0, y, .02, 'black') for y in (24.98, 23.98)]; B.pop()
        for p_ in (a, b): B.rod((s*(p_[0]+.02), 23.2, p_[1]), (s*(p_[0]+.02), 25.62, p_[1]), .035, 6, 'grey')
        for an in (.1, .5): B.push(T(R*math.sin(s*an), 24.75, TZ+R*math.cos(an)) @ RY(s*an)); B.cube(.14, .36, .03, 0, 0, .0, 'black'); B.pop()
        eye(B, s*R*math.sin(.95), 24.85, TZ+R*math.cos(.95), s*.95, .14); eye(B, s*2.95, 24.9, 11.45, s*1.9, .14)
        q = [(s*3.2, 12.2), (s*2.5, 10.65)]; lines_on(B, q, 25.75, h=.5, wires=1, every=.8)
    B.box(.35, .5, .35, -1.1, 24.9, TZ+2.55, .03, 'grey')
    # the director's drum, held clear of the ring's roof on its narrow foot, with a splash of brackets under it
    drum(B, 0, TZ, [(1.55, 25.7), (1.45, 26.0), (1.75, 26.2)], mat='grey'); [B.push(T(0, 0, TZ) @ RY(2*pi*i/16)) or fin(B, [(0, 25.78, 1.5), (0, 26.2, 1.48), (0, 26.2, 1.95)]) or B.pop() for i in range(16)] if False else None
    drum(B, 0, TZ, [(1.5, 26.14), (1.98, 26.15), (2.0, 26.22), (2.02, 27.5), (2.07, 30.3), (2.05, 30.4), (1.9, 30.44), (0, 30.72)], 80); [hp(B, r, 0, y, TZ, .022) for r, y in ((2.03, 27.25), (2.06, 29.05), (2.085, 30.34))]
    q = [(2.0*math.sin(2*pi*i/24), TZ+2.0*math.cos(2*pi*i/24)) for i in range(25)]; lines_on(B, q, 30.4, h=.42, wires=1, every=1.0)
    for a, y, w, hh in ((.62, 27.95, .85, .28), (-.62, 27.95, .85, .28), (1.85, 27.95, .5, .28), (-1.85, 27.95, .5, .28), (.42, 29.95, .5, .15), (1.2, 29.95, .5, .15), (2.0, 29.95, .45, .15), (-.42, 29.95, .5, .15), (-1.2, 29.95, .5, .15), (-2.0, 29.95, .45, .15)): B.push(T(2.055*math.sin(a), y, TZ+2.055*math.cos(a)) @ RY(a)); B.cube(w, hh, .05, 0, 0, -.02, 'black'); B.pop()
    B.lathe([(.55, 30.55), (.5, 30.85), (.32, 30.9), (.3, 31.0), (0, 31.0)], 0, 0, TZ, 'y', 24, 'grey'); B.loft([[(x*w, y, TZ+z) for x, z in ((-.3, -.35), (.3, -.35), (.3, .3+e), (-.3, .3+e))] for y, w, e in ((31.0, .9, .0), (31.45, 1.25, .35), (31.55, 1.25, .4))], 'wood', caps=True)
    # the pole on its after edge with a lantern at its head, another on a bracket
    lan = lambda y, z: [B.lathe([(.1, 0), (.1, .1), (.26, .12), (.26, .18), (.16, .2), (.16, .42), (.26, .44), (.26, .5), (.16, .52), (.16, .74), (.22, .76), (.1, .86), (0, .88)], 0, y, z, 'y', 16, 'grey')]
    pole(B, (0, 28.3, 12.32), (0, 35.5, 12.4), lambda y: .15 if y < 32.6 else .12); lan(35.45, 12.4); lan(32.85, 13.45); B.prism([(-.3, 13.8), (.3, 13.8), (.08, 12.4), (-.08, 12.4)], 32.78, 32.85, 'grey'); fin(B, [(0, 32.8, 13.6), (0, 32.8, 12.4), (0, 31.8, 12.4)]); [B.box(.3, .16, .5, 0, y, 12.45, .03, 'grey') for y in (28.6, 30.1)]
    with B.at(T(0, 0, TZ) @ RY(pi*.8)): B.rungs(0, 26.4, 30.3, 2.12, 'z+', .42, .33, .12)


# ---- her foremast ----------------------------------------------------------------------------------------------------------------------------
def foremast(out):
    M = P('Foremast'); M.crease = 32; out.append(M); tz = lambda y: lerp(7.2, 7.35, (y-24)/17.4)
    pole(M, (0, 15.6, MZ), (0, 30.9, MZ+.05), lambda y: .47 if y < 21 else (.42 if y < 26.5 else .36)); pole(M, (0, 24.0, tz(24)), (0, 41.3, tz(41.4)), lambda y: .18 if y < 31 else lerp(.16, .07, (y-31)/10.3)); M.lathe([(.05, 23.5), (.17, 23.8), (.17, 24.1), (0, 24.1)], 0, 0, tz(24), 'y', 12, 'grey'); [M.box(.5, .3, 1.0, 0, y, MZ-.35, .03, 'grey') for y in (24.35, 26.9, 29.6)]
    # the sloped casing at its foot
    M.loft([[(x*w, y, MZ+z) for x, z in ((-.85, -1.5), (.85, -1.5), (.85, .5+e), (-.85, .5+e))] for y, w, e in ((15.7, 1.25, .8), (17.4, 1.05, .35), (18.05, .75, -.1), (18.1, .6, -.2))], 'grey', caps=True)
    # the lookout's box: round ahead and flat abaft, a strip of glass under a shallow cap, a splayed sill
    c = lambda r, a=7.55: [(x, z) for x, z in [(r, a)]+[(r*math.sin(t), 8.3+r*math.cos(t)) for t in [lerp(pi/2, -pi/2, i/20) for i in range(21)]]+[(-r, a)]]; L = lambda r, y: [(x, y, z) for x, z in c(r)]
    M.loft([L(.5, 28.95), L(.95, 29.2), L(1.03, 29.25), L(1.03, 30.15), L(1.14, 30.2), L(1.14, 30.28), L(1.02, 30.4)], 'grey', caps=True); M.prism(c(.98), 30.38, 30.72, 'black'); M.prism(c(1.06), 30.7, 30.95, 'grey')
    for i in range(7): t = lerp(-1.35, 1.35, i/6); M.rod((.99*math.sin(t), 30.38, 8.3+.99*math.cos(t)), (.99*math.sin(t), 30.72, 8.3+.99*math.cos(t)), .035, 6, 'grey')
    # the gangway from the director's drum, railed both sides, round the mast
    y = 26.2; g = [(.95, 12.9), (.95, 6.9), (.6, 6.35)]; M.prism(both_(g), y-.08, y, 'grey'); [lines_on(M, [(s*x, z) for x, z in g], y, h=1.12, wires=4, every=1.05) for s in S_]; lines_on(M, [(-.6, 6.35), (.6, 6.35)], y, h=1.12, wires=4, every=1.05); q = [(s_*2.3*math.sin(a), TZ+2.3*math.cos(a)) for s_ in (1,) for a in [lerp(2.7, 1.2, i/12) for i in range(13)]]
    for s in S_: w = [(s*x, z) for x, z in q]; lines_on(M, w, 25.95, h=1.1, wires=2, every=1.0)
    # the signal yards: a lattice arm each side, out and aft to a point
    for s in S_:
        t = (s*2.75, 25.95, 5.0); a = [(s*.35, 26.1, 8.9), (s*.35, 26.1, 6.9), (s*.3, 25.1, 7.7)]; [M.beam(p, t, .11, .11, 'grey') for p in a]
        for e in (.2, .42, .64): P3 = [tuple(lerp(p[i], t[i], e) for i in range(3)) for p in a]; [M.beam(P3[i], P3[(i+1) % 3], .07, .07, 'grey') for i in range(3)]; M.beam(P3[0], tuple(lerp(a[1][i], t[i], e-.2) for i in range(3)), .06, .06, 'grey')
        M.beam((s*.35, 26.1, 6.9), (s*.35, 26.1, 12.5), .1, .14, 'grey'); M.beam((s*.3, 25.2, 8.2), (s*.5, 26.05, 11.8), .08, .08, 'grey')
    yard_on(M, 35.45, tz(35), 4.1, .085); yard_on(M, 38.7, tz(38.7), 2.9, .065); M.ring(.62, .06, 0, 21.15, MZ, 'y', 28, 6, 'grey'); [M.beam((s*.45, 21.1, MZ+.3), (s*.7, 21.05, 11.2), .07, .07, 'grey') for s in S_]
    for y in (33.6, 36.9, 31.9): M.box(.3, .05, .45, 0, y, tz(y)+.3, .01, 'grey'); M.lathe([(.11, 0), (.11, .1), (.08, .12), (.1, .35), (0, .42)], 0, y+.03, tz(y)+.36, 'y', 12, 'white')
    M.rungs(0, 16.2, 25.9, MZ-.47, 'z-', .36, .34, .1); M.rungs(0, 27.4, 38.9, tz(32)-.19, 'z-', .34, .36, .09)


# ---- her funnels -----------------------------------------------------------------------------------------------------------------------------
def funnel(A, zc, b, rim, ca, cf, a=1.78, raft=True):
    "a slim oval of plate with a few raised bands on a square splayed foot, a flat black brim standing out round its head, the black hood that climbs to its fore end, the steam pipes' slot abaft"
    N = 72; O = lambda y, aa, bb, n=2.25: [(math.copysign(abs(math.sin(t))**(2/n), math.sin(t))*aa, y, zc+math.copysign(abs(math.cos(t))**(2/n), math.cos(t))*bb) for t in [2*pi*i/N for i in range(N)]]
    q = lambda y, aa, bb: [(x*aa, y, zc+z*bb) for x, z in ((1, -.72), (1, .72), (.66, 1), (-.66, 1), (-1, .72), (-1, -.72), (-.66, -1), (.66, -1))]
    A.loft([q(HC-.03, a+.95, b+.85), q(11.0, a+.2, b+.16), q(11.05, a*.9, b*.9)], 'grey', caps=False); y0 = 10.6
    A.loft([O(y0, a, b), O(rim-.02, a, b)], 'grey', caps=False); n = 6; [A.tube(O(lerp(11.3, rim-.55, i/n)+e, a+.008, b+.008), .03, 6, 'grey', closed=True) for i in range(n+1) for e in ((0, .5) if i < n else (0,))]
    A.loft([O(rim-.02, a*.9, b*.9), O(rim-.02, a+.24, b+.24), O(rim+.07, a+.27, b+.27), O(rim+.1, a+.2, b+.2), O(rim+.1, a*.85, b*.85)], 'black', caps=False)
    for s in S_:
        pts = [(s*(x+.02 if x > 0 else 0), z-.02) for x, _, z in O(0, a, b) if x > .02 and z < zc+.25]; pts.sort(key=lambda p: -p[1])
        A.add([(x, y, z) for x, z in pts for y in (rim-.5 if z < zc-.1 else rim-.35, rim-.02)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(pts)-1)], 'black'); A.add([(x*1.004, y, z) for x, z in pts for y in (rim-.5 if z < zc-.1 else rim-.35, rim-.02)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(len(pts)-1)], 'black')
        [A.lathe([(.17, 0), (.17, .12), (.1, .14), (0, .06)], s*a*k, rim-.27, z, 'x' if s > 0 else '-x', 16, 'dark') for z, k in ((zc-b*.35, 1.0), (zc-b*.72, .84))]
    h = lambda z: lerp(ca, cf, min(1, max(0, (z-zc+b*.86)/(b*1.72)))); H = lambda k, e, y=None: [(x, (h(z)-e) if y is None else y, z) for x, _, z in O(0, a*k, b*k)]
    A.loft([H(.88, 0, rim+.08), H(.86, 0), H(.82, 0), H(.82, 0, rim+.12)], 'black', caps=False); A.prism([(x, z) for x, _, z in O(0, a*.83, b*.83)], rim+.1, rim+.15, 'black'); A.tube(H(.84, -.01), .035, 7, 'black', closed=True)
    A.tube([(x, y+.3, z) for x, y, z in H(.78, 0)], .03, 6, 'black', closed=True); [A.rod((x, y-.05, z), (x*.93, y+.3, zc+(z-zc)*.93), .025, 5, 'black') for x, y, z in H(.84, 0)[::9]]
    for e in (-.45, .15, .7): A.tube([(x, h(zc+b*e)+.28, zc+b*e) for x in (-a*.68, 0, a*.68)], .03, 5, 'black')
    for s in S_: A.lathe([(.16, rim-.4), (.16, rim+.9), (.24, rim+.92), (.24, rim+1.25), (.16, rim+1.26), (0, rim+1.2)], s*a*.42, 0, zc-b*.97, 'y', 18, 'black')
    for s in S_:
        if raft:
            for z, k in ((zc-.1, 0), (zc+b*.84, .95)): A.push(T(s*(a+.05)*(1 if not k else .66), 13.9, z) @ RY(s*(pi/2-k)) @ RZ(pi/2)); float_(A, Matrix.Identity(4), 3.0, 1.55); A.pop()
        [A.box(.06, 1.35, 1.3, s*(a+.56), 10.2, zc+e, .03, 'grey') for e in (-.7, .7)]
    A.rungs(0, 11.0, rim-.2, zc-b*1.0, 'z-', .4, .34, .12)
    A.box(1.5, .1, .8, 0, rim-1.75, zc+b+.4, .02, 'grey'); lines_on(A, [(-.72, zc+b+.1), (-.72, zc+b+.78), (.72, zc+b+.78), (.72, zc+b+.1)], rim-1.7, h=.95, wires=2, every=.7); [A.beam((s*.5, rim-2.9, zc+b), (s*.5, rim-1.8, zc+b+.75), .06, .06, 'grey') for s in S_]
def funnels(out):
    A = P('Funnels'); A.crease = 32; out.append(A); funnel(A, -4.2, 2.86, 18.45, 18.85, 20.75); funnel(A, -14.45, 2.83, 17.2, 17.75, 19.5, raft=False)


# ---- her after tower, her mainmast, the booms of her boats -----------------------------------------------------------------------------------
def after(out):
    B = P('After_Tower'); B.crease = 32; out.append(B); z0 = AZ
    o = smooth_([(1.0, -38.3), (2.5, -37.6), (2.7, -36.0), (2.7, -33.6), (2.3, -32.2), (1.2, -31.5)], 3); b = both_(o); walls(B, b, AH-.1, 8.95); cap_(B, b, 8.97); B.tube([(x, 8.93, z) for x, z in b], .05, 7, 'grey', closed=True); [eye(B, s*2.7, 7.9, z, s*pi/2, .15) for s in S_ for z in (-35.6, -34.2)]; [B.door(s*2.3, AH+.05, -32.15, s*.9, .66, 1.55) if False else None for s in S_]
    k = lambda y, w, f, a, n=2.5: [(math.copysign(abs(math.sin(t))**(2/n), math.sin(t))*w, y, (f+a)/2+math.copysign(abs(math.cos(t))**(2/n), math.cos(t))*(f-a)/2) for t in [2*pi*i/56 for i in range(56)]]
    sh = lambda y: k(y, 1.98, -33.0, -36.9, 2.5); B.loft([sh(8.9), sh(14.5)], 'grey', caps=False); [B.tube(k(y, 1.985, -32.99, -36.91, 2.5), .026, 5, 'grey', closed=True) for y in (10.9, 12.8)]
    B.loft([sh(14.5), k(16.2, 2.3, -32.0, -36.95, 2.5), k(16.25, 2.38, -31.95, -37.9, 2.8), k(18.25, 2.42, -31.9, -38.0, 2.8), k(18.35, 2.47, -31.85, -38.05, 2.8), k(18.6, 2.47, -31.85, -38.05, 2.8), k(18.65, 2.37, -31.95, -37.95, 2.8), k(18.65, 2.32, -32.0, -37.9, 2.8), k(17.5, 2.32, -32.0, -37.9, 2.8)], 'grey', caps=False); B.prism([(x, z) for x, _, z in k(0, 2.34, -31.98, -37.92, 2.8)], 17.42, 17.5, 'deck')
    B.prism([(x, z) for x, _, z in k(0, 2.36, -31.96, -37.9, 2.8)], 16.22, 16.27, 'grey'); B.tube(k(16.27, 2.39, -31.94, -37.91, 2.8), .035, 6, 'grey', closed=True)
    for s in S_:
        for z in (-33.0, -35.2, -37.0): eye(B, s*2.4 if z > -37 else s*2.36, 17.2, z, s*pi/2, .14)
        eye(B, s*2.02, 15.0, -35.2, s*pi/2, .14); eye(B, s*1.0, 13.4, -33.35, s*.55, .14)
        oval_raft(B, s*1.72, 10.75, -34.9, s*pi/2, 0, 0) if False else None; B.push(T(s*1.98, 10.9, -34.75) @ RY(s*pi/2) @ RZ(pi/2)); float_(B, Matrix.Identity(4), 2.5, 1.5); B.pop()
        B.lathe([(.5, 17.5), (.5, 17.95), (0, 17.95)], s*1.95 if False else s*1.75, 0, -34.9, 'y', 26, 'grey')
    # the tall box on its after side
    B.box(2.3, 3.5, 2.6, 0, 17.75, -37.7, .05, 'grey'); B.box(2.42, .12, 2.72, 0, 19.52, -37.7, .03, 'grey'); [B.cube(.03, .14, .4, s*1.16, 19.0, -38.1, 'black') for s in S_]; B.cube(.5, .14, .03, 0, 19.0, -39.01, 'black'); [B.cube(.03, 2.6, .05, s*1.16, 17.7, -37.2, 'grey') for s in S_]
    # the mast, its cap, the lamp's bracket before it, the gaff
    m = -33.75; pole(B, (0, 17.4, m), (0, 25.1, m-.1), lambda y: lerp(.52, .42, (y-17.4)/7.8)); B.loft([[(x*w, y, z) for x, z in ((-1, m+.45), (1, m+.45), (.8, m-1.75), (-.8, m-1.75))] for y, w in ((24.85, .42), (25.3, .55))], 'grey', caps=True); pole(B, (0, 25.1, m+.1), (0, 34.9, m+.35), lambda y: lerp(.19, .06, (y-25.1)/9.8)); yard_on(B, 29.9, m+.25, 2.97, .06)
    B.box(1.2, .1, 1.4, 0, 22.3, -31.55, .03, 'grey'); [B.tube([(s*.3, 22.25, -31.2), (s*.25, 22.25, m+.3)], .07, 8, 'grey') for s in S_]; [B.tube([(s*.3, 22.2, -31.2), (s*.2, 23.5, m+.3)], .05, 7, 'grey') for s in S_]; B.box(.9, .9, .7, 0, 22.9, m+.3, .05, 'grey')
    B.tube([(0, 20.9, m-.4), (0, 25.6, m-3.9)], .065, 8, 'grey'); B.rod((0, 25.3, m-.3), (0, 25.4, m-3.7), .016, 4, 'rail'); B.rungs(0, 17.6, 23.9, m-.44, 'z-', .36, .34, .1); rail_(B, [(x, z) for x, _, z in k(0, 2.3, -32.0, -37.9)][-17:]+[(x, z) for x, _, z in k(0, 2.3, -32.0, -37.9)][:18], 18.6, .55, 1.0)
    for s in S_: B.lathe([(.22, 0), (.22, .5), (0, .5)], s*.9, 11.95, -32.95, 'y', 14, 'grey'); B.tube([(s*.9, 12.2, -32.9), (s*3.0, 12.6, -24.5), (s*5.0, 12.95, -16.4)], .15, 12, 'grey'); B.rod((s*4.9, 13.0, -16.8), (s*.4, 22.0, m+.3), .018, 4, 'rail'); B.rod((s*2.9, 12.7, -24.5), (s*.4, 22.0, m+.3), .018, 4, 'rail')


# ---- her boats --------------------------------------------------------------------------------------------------------------------------------
def bigboat(A, x, y, z):
    "one of her great launches: a grey hull, a low engine house, an open waist with a dinghy stowed in it"
    with A.at(T(x, y, z)): R, hw, hy = hull_(A, 0, 0, 0, 12.8, 3.3, 1.5, 0.0); n = len(R); A.add([(s*c[-1][0]*.98, c[-1][1]-.05, c[-1][2]) for c in R for s in S_], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)], 'wood'); [A.tube([(s*(c[-1][0]+.02), c[-1][1], c[-1][2]) for c in R], .06, 6, 'wood') for s in S_]
    with A.at(T(x, y+1.42, z)):
        A.box(1.7, .62, 1.9, 0, .32, -2.3, .05, 'grey'); A.box(1.9, .08, 2.1, 0, .66, -2.3, .03, 'wood'); [A.cube(.03, .2, .3, s*.86, .36, -2.3+e, 'black') for s in S_ for e in (-.6, 0, .6)]; A.box(.5, .35, .5, .3, .85, -1.9, .05, 'red')
        for e in (-4.6, -3.8, 4.6): A.box(2.0 if e < 0 else 1.1, .1, .3, 0, .12, e, .02, 'wood')
    pulling(A, x, y+1.5, z+2.0, 0.0, 5.4, 1.75, .72)
def boats(out):
    A = P('Boats'); A.crease = 35; out.append(A)
    for s in S_:
        x = s*3.25; bigboat(A, x, 10.9, -25.1)
        for z in (-20.6, -23.4, -26.6, -29.4): A.beam((x-1.5, 10.8, z), (x+1.5, 10.8, z), .18, .22, 'grey'); [A.beam((x+e*1.3, HC, z), (x+e*1.3, 10.8, z), .14, .14, 'grey') for e in (-1, 1)]; [A.beam((x+e*1.35, 10.8, z), (x+e*1.5, 11.5, z), .16, .12, 'grey') for e in (-1, 1)]
        for e in (-1, 1): A.beam((x+e*1.3, 10.7, -19.8), (x+e*1.3, 10.7, -30.2), .12, .14, 'grey')
        x = s*10.9; barge_(A, x, 7.35, -32.4, 12.2, 3.0, 1.4, pi); picket(A, s*7.55, AH+.55, -31.2, pi, 8.4, 2.1, 1.0); [A.beam((s*6.7, AH+.28, z), (s*8.2 if z > -30 else s*7.9, AH+.28, z), .2, .5, 'grey') for z in (-29.2, -33.0)]
        for z in (-27.6, -30.8, -34.0, -37.2): A.beam((x-1.7, 7.2, z), (x+1.7, 7.2, z), .16, .2, 'grey'); [A.beam((x+e*1.6, MD(x+e*1.6, z)-.05, z), (x+e*1.6, 7.2, z), .15, .15, 'grey') for e in (-1, 1)]; [A.beam((x+e*.7, 7.2, z), (x+e*1.25, 8.0, z), .14, .1, 'grey') for e in (-1, 1)]
        for e in (-1, 1): A.beam((x+e*1.6, 7.12, -27.0), (x+e*1.6, 7.12, -37.8), .12, .16, 'grey')


def rigging(out):
    R = P('Rigging'); out.append(R); w = lambda a, b, r=.016: R.rod(a, b, r, 4, 'rail'); m = -33.4
    for s in S_: w((s*4.0, 35.45, 7.3), (s*2.6, 29.9, m)); w((s*2.8, 38.7, 7.33), (s*1.4, 29.9, m)); w((s*3.9, 35.4, 7.3), (s*3.9, 15.8, 6.3)); w((s*2.4, 35.4, 7.3), (s*3.0, 15.8, 5.4)); w((s*2.8, 29.9, m), (s*4.4, AH, -42.4)); w((s*.1, 37.5, 7.1), (s*4.9, HC, -1.2)); w((s*.1, 30.5, m), (s*2.0, 18.65, -37.4)); w((s*2.7, 25.95, 5.05), (s*3.6, 16.0, 5.9))
    w((0, 40.3, 7.34), (0, 34.0, m))


# ---- the two turrets with light guns on their roofs --------------------------------------------------------------------------------------------
def stands(b):
    "a round tub over either end of her rangefinder, as in the pictures, in place of one long stand"
    for s in S_:
        x, z = s*3.35, -5.8; b.lathe([(1.2, 1.2), (1.25, 2.55), (1.62, 2.8), (1.72, 2.86), (1.74, 3.75), (1.82, 3.79), (1.82, 3.86), (1.68, 3.86), (1.66, 2.96), (0, 2.96)], x, 0, z, 'y', 48, 'grey'); b.lathe([(1.64, 2.965), (0, 2.965)], x, 0, z, 'y', 40, 'deck')
        b.box(1.15, 1.25, 1.5, s*4.6, 1.85, z, .06, 'grey'); b.cube(.72, .5, .03, s*4.65, 1.95, z+.77, 'black'); b.cube(.03, .5, .7, s*5.19, 1.95, z, 'dark')
