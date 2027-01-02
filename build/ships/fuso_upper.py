"""Steel Currents: Naval Battles. What stands abaft the Fusō's pagoda: the stepped searchlight tower and the round black-topped
funnel on their low house, the square after tower with its pair of hanging drums and its two directors' wings, the pole that
stands in the notch down its face, the mast stepped on that, and the boats about them. Drawn, as her pagoda is
(fuso_bridge.py), over two pictures of the class whose cameras were worked out. `U(x, z)` is her deck there.
Metres: x to port, z ahead of her middle (as the pictures have her), y over her waterline."""
import fuso_bridge as fb
from fuso_bridge import *
import kongo as kg

FZ, RX_, RZ_, FT, FB = -9.75, 2.4, 2.72, 24.15, 21.6                                      # her funnel: its middle, its half breadth and length, its rim, where the black begins
PF, S1, S2, S3 = 9.05, 12.4, 14.95, 15.6                                                  # the deck of the low house; her searchlights' three platforms
SLS = [(1.3, S1, -1.2), (1.2, S2, -5.0), (1.25, S3, -14.0)]
TUBF, TUBA, TUBM = (5.6, -.9), (8.3, -13.9), (3.95, 14.25, -9.2)                             # the light guns' tubs round it
PA, UB, UT = 16.9, 20.45, 22.9
AF = (4.1, -44.4)


def ell(k=1.0, e=0.0, n=60): return [((RX_*k+e)*math.sin(a), FZ+(RZ_*k+e)*math.cos(a)) for a in [2*pi*i/n for i in range(n)]]
def at_(a, e=0.0): x, z = (RX_+e)*math.sin(a), FZ+(RZ_+e)*math.cos(a); return x, z, math.atan2(math.sin(a)/RX_, math.cos(a)/RZ_)


HB = [(2.9, -14.2), (3.6, -13.4), (3.6, -7.0), (3.2, -4.5), (3.2, .5), (0, .7)]                 # the house her uptakes come up through
DP = [(3.2, -14.4), (6.2, -13.6), (6.3, -9.4), (5.2, -6.4), (4.3, -3.4), (3.9, .7), (0, .9)]    # its deck, over it on stanchions


def funnel(out, U):
    A = P('Funnel'); A.crease = 32; out.append(A); y0 = 7.0; f = mirror(HB); A.prism(f, y0-.1, PF-.1, 'grey', top=False, bottom=False); A.tube([(x*1.004, y0+.25, z) for x, z in f], .04, 5, 'grey', closed=True); seamed(A, HB, y0+.1, PF-.15, 1.5)
    d = mirror(DP); A.prism(d, PF-.14, PF-.11, 'grey', top=False); A.prism(d, PF-.03, PF, 'deck', bottom=False); tread(A, d, PF, .7); A.tube([(x, PF-.07, z) for x, z in d], .07, 6, 'grey', closed=True)
    for s in (1, -1):
        L_ = Line(S_(HB, s)); g = lambda t: t if s > 0 else L_.L-t
        for t in (2.6, 5.2, 7.0, 11.4): A.push(L_.frame(g(t), y0+1.25, .015)); A.port(0, 0, 0, 'z+', .17); A.pop()
        for t in (3.9, 9.6, 14.6): A.push(L_.frame(g(t), y0+.12, .01)); A.door(0, 0, 0, 'z+', .66, 1.55); A.pop()
        for x, z in ((4.2, -3.6), (4.1, -1.2)): A.tube([(s*x, U(x, z)-.05, z), (s*x, PF-.1, z)], .08, 10, 'grey'); A.lathe([(.2, 0), (.2, .05), (.1, .1)], s*x, U(x, z), z, 'y', 12, 'grey'); knee(A, (s*3.4, z), (s*(x-.05), z), PF-.12, .4, .04, True, .1)
        # the low deckhouse that runs out aslant from under it to the after tub, scuttled along its face
        h = [(3.4, -4.3), (5.7, -5.7), (9.75, -11.6), (9.3, -13.2), (6.2, -14.9), (3.4, -14.2)]; q = S_(h, s); A.prism(q, y0, 8.62, 'grey', bottom=False); A.tube([(x, 8.63, z) for x, z in q], .06, 6, 'grey', closed=True); A.tube([(x, y0+.3, z) for x, z in q], .04, 5, 'grey', closed=True); L_ = Line(S_(h[1:3], s)); [(A.push(L_.frame(L_.L*t, 7.95, .015)), A.port(0, 0, 0, 'z+', .17), A.pop()) for t in (.12, .32, .52, .72, .9)]; A.beam((s*8.2, 8.9, -10.2), (s*6.3, 8.9, -7.3), .5, .5, 'grey')
        # the round tubs of her light guns: one on a post either side of the lamps, one at the after corner
        for (x, z), R, open_ in ((TUBF, 1.75, (-1.0, 3.6)), (TUBA, 1.95, (-.6, 4.0))):
            A.lathe([(R*.55, PF-.55), (R, PF-.12), (R, PF)], s*x, 0, z, 'y', 44, 'grey'); A.lathe([(R*.55, PF-.55), (0, PF-.55)], s*x, 0, z, 'y', 30, 'grey'); A.lathe([(R, PF), (0, PF)], s*x, 0, z, 'y', 44, 'deck'); c = ring_of(s*x, z, R, *(open_ if s > 0 else (-open_[1], -open_[0])), 34); screen(A, c, PF-.12, PF+.92, .9, plates=True)
            A.tube([(s*x, U(x, z)-.05, z), (s*x, PF-.5, z)], .3 if z > -5 else .9, 16 if z > -5 else 30, 'grey'); A.lathe([(.45, 0), (.45, .06), (.3, .14)], s*x, U(x, z), z, 'y', 18, 'grey'); A.lathe([(.86, 0), (.86, .05), (.76, .06), (0, .06)], s*x, PF-.0, z, 'y', 30, 'grey')
            for k in range(4): a = s*(1.57+(k-1.5)*.42); A.push(T(s*x, PF, z) @ RY(a)); A.box(.62, .5, .3, 0, .27, R-.26, .03, 'grey'); A.pop()
        A.prism(S_([(6.0, -13.4), (6.6, -13.4), (6.6, -14.6), (3.2, -14.4)], s), PF-.13, PF-.0, 'deck')
        for a, b in (((6.0, U(6, -1)+.1, .5), (6.4, PF-.3, -2.2)), ((6.0, U(6, -1)+.1, -2.2), (6.4, PF-.3, .5))): A.rod((s*a[0], a[1], a[2]), (s*b[0], b[1], b[2]), .035, 6, 'grey')
        lines_on(A, S_([(5.0, -6.2), (4.3, -3.6), (4.2, -2.6)], s), PF, every=1.1); lines_on(A, S_([(6.2, -9.5), (6.1, -12.2)], s), PF, every=1.2); A.rungs(s*3.95, U(4, .8)+.3, PF+.1, .0, 'x+' if s > 0 else 'x-', .42, .33, .12)
        for x, z, w, h, l in ((4.6, -8.2, 1.0, .75, .9), (5.3, -11.6, 1.1, .7, 1.0), (3.6, -12.8, .8, .9, .8), (4.0, -5.8, .7, .6, 1.2)): A.box(w, h, l, s*x, PF+h/2, z, .05, 'grey'); A.box(w+.08, .05, l+.08, s*x, PF+h, z, .015, 'grey')
        mushroom(A, s*4.9, PF, -10.2, .3, .7); hosecoil(A, s*3.64, y0+1.3, -11.2, s*1.57)
    # the shaft: laps, straps, the jacket and its rolled foot, black from its last hoop up
    k = lambda e, y: [(x, y, z) for x, z in ell(1, e)]
    A.loft([k(.32, PF-.02), k(.3, PF+.25), k(.05, PF+.8), k(0, PF+1.0), k(0, FB)], 'grey', caps=False); A.loft([k(0, FB), k(.015, FB+.02), k(.015, FT-.35), k(.09, FT-.28), k(.1, FT-.05), k(.05, FT), k(-.08, FT), k(-.12, FT-.4)], 'black', caps=False)
    for y in (11.3, 12.3, 13.4, 14.5, 15.7, 16.9, 18.0, 19.2, 20.3, 21.4): A.tube(k(.012, y), .026, 5, 'grey', closed=True)
    for y in (22.2, 22.9): A.tube(k(.02, y), .03, 5, 'black', closed=True)
    for i in range(22): x, z, n = at_(2*pi*(i+.5)/22); A.push(T(x, 0, z) @ RY(n)); strap(A, .1, 10.6, 0, 16.0, .0, .016); A.pop()
    # its mouth: a shallow dome of bars and plate, the hood's long box laid across it
    A.loft([k(-.1, FT-.12), [(x, FT+.1, z) for x, z in ell(.62)], [(x, FT+.17, z) for x, z in ell(.2)]], 'black', caps=False); A.prism(ell(.2), FT+.16, FT+.175, 'black')
    for i in range(12): a = 2*pi*i/12; A.tube([(RX_*.95*math.sin(a), FT-.05, FZ+RZ_*.95*math.cos(a)), (RX_*.6*math.sin(a), FT+.13, FZ+RZ_*.6*math.cos(a)), (RX_*.2*math.sin(a), FT+.2, FZ+RZ_*.2*math.cos(a))], .035, 6, 'black')
    A.tube([(x, FT+.13, z) for x, z in ell(.62)], .035, 6, 'black', closed=True)
    A.push(T(0, FT+.3, FZ-1.0) @ RY(.12)); A.box(4.3, .55, .55, 0, .0, 0, .04, 'black'); A.box(4.5, .07, .75, 0, .3, 0, .02, 'black'); [A.cube(.05, .6, .6, q, 0, 0, 'black') for q in (-1.4, 0, 1.4)]; A.pop()
    # pipes up it: one stout one on either bow, a bank of five abaft either beam, whistle posts fore and aft
    for s in (1, -1):
        def pipe(a, r, y1, black=True, y=PF): x, z, n = at_(s*a, r+.09); steam(A, [(x, y, z), (x, (y+FB)/2, z), (x, min(y1, FB), z)], r, .3, 2.2); A.tube([(x, FB, z), (x, y1, z)], r, 12, 'black') if y1 > FB else None; return x, z
        x, z = pipe(.92, .13, FT+.35); A.lathe([(.13, 0), (.22, .08), (.22, .2), (.1, .3), (0, .31)], x, FT+.35, z, 'y', 16, 'black'); [pipe(a, r, y) for a, r, y in ((1.75, .1, FT-.2), (1.93, .14, FT-.5), (2.12, .1, FT-.35), (2.32, .14, FT-.6), (2.52, .1, FT-.3))]
        x, z, n = at_(s*1.5); A.push(T(x, 0, z) @ RY(n)); [A.tube([(q, y0_, .16), (q, y1_, .16)], .022, 5, 'grey') for q in (-.2, .2) for y0_, y1_ in ((PF, FT+.4),)]; [A.rod((-.2, y, .16), (.2, y, .16), .014, 4, 'grey') for y in run_(PF+.4, FT+.3, .34)]; [A.rod((q, y, .0), (q, y, .16), .014, 4, 'grey') for q in (-.2, .2) for y in run_(PF+1.5, FT, 2.1)]; A.pop()
        # the plate that shields its flank from the guns below, the crossed ties under that
        g = [at_(s*a, .16) for a in [lerp(.95, 1.62, i/8) for i in range(9)]]; G = [[(x, y, z) for x, z, _ in g] for y in (12.6, 17.3)]; grid(A, G, 'grey'); grid(A, G, 'grey', flip=True); [A.tube(q, .03, 5, 'grey') for q in G]; [A.tube([(g[i][0], 12.6, g[i][1]), (g[i][0], 17.3, g[i][1])], .026, 5, 'grey') for i in (0, 4, 8)]
        for a, b in ((.55, 1.05), (1.05, .55)): p, q = at_(s*a, .1), at_(s*b, .1); A.tube([(p[0], 10.2, p[1]), (*(lambda m: (m[0], 11.3, m[1]))(at_(s*.8, .12)),), (q[0], 12.4, q[1])], .035, 6, 'grey')
        g = [at_(s*a, .3) for a in [lerp(.18, .72, i/6) for i in range(7)]]; G = [[(x, y, z) for x, z, _ in g] for y in (16.2, 18.7)]; grid(A, G, 'grey'); grid(A, G, 'grey', flip=True); [A.tube(q, .03, 5, 'grey') for q in G]; [A.rod((x, y, z), (x*.9, y, FZ+(z-FZ)*.9), .025, 5, 'grey') for x, z, _ in g[::3] for y in (16.5, 18.4)]
        # the small sponson halfway up it, a pair of light guns in it, the walk round to it
        x, y, z = TUBM; R = 1.3; A.lathe([(.5, y-1.0), (R, y-.12), (R, y)], s*x, 0, z, 'y', 36, 'grey'); A.lathe([(.5, y-1.0), (0, y-1.0)], s*x, 0, z, 'y', 24, 'grey'); A.lathe([(R, y), (0, y)], s*x, 0, z, 'y', 36, 'deck'); screen(A, ring_of(s*x, z, R, *((-.6, 3.7) if s > 0 else (-3.7, .6)), 26), y-.12, y+.85, .8, plates=True); A.beam((s*2.3, y-.9, z), (s*3.8, y-.55, z), .2, .34, 'grey')
        A.lathe([(.7, 0), (.7, .04), (.6, .05), (0, .05)], s*x, y, z, 'y', 26, 'grey'); g = [at_(s*a, .06)[:2] for a in [lerp(1.75, 2.75, i/8) for i in range(9)]]; h = [at_(s*a, .85)[:2] for a in [lerp(1.75, 2.75, i/8) for i in range(9)]]; A.prism(g+h[::-1], y-.1, y, 'deck'); lines_on(A, h if s > 0 else h[::-1], y, every=.9)
        # her sirens and lamps on three-cornered brackets ahead of it
        for y, r in ((21.0, 1.5), (19.7, 1.4)): A.push(T(s*.75, y, FZ+RZ_-.1) @ RY(s*.25)); A.side([(0, 0), (r, .28), (0, -.45)], .05, 0, mat='grey'); A.beam((0, .06, 0), (0, .3, r), .24, .05, 'grey'); A.lathe([(.1, 0), (.1, .3), (.17, .5), (.17, .58), (0, .58)], 0, .3, r-.15, 'y', 12, 'brass' if y > 20 else 'grey'); A.pop()
    for a, y in ((.0, FT+.75), (pi, FT+.55)): x, z, n = at_(a, .14); A.tube([(x, 17.5, z), (x, y, z)], .055, 8, 'black'); A.lathe([(.05, 0), (.05, .1), (.12, .14), (.12, .3), (0, .3)], x, y, z, 'y', 12, 'black'); A.tube([(x-.38, y+.22, z), (x+.38, y+.22, z)], .075, 10, 'black')


def lamps(out, U, L):
    """The two-stepped tower of her searchlights before the funnel, and the lattice abaft it."""
    A = P('Searchlight_Towers'); A.crease = 32; out.append(A); (x1, _, z1), (x2, _, z2), (x3, _, z3) = SLS
    q1 = [(3.3, -3.4), (3.3, -1.6), (2.5, .5), (0, .95)]; q2 = [(2.35, -6.9), (2.5, -5.0), (2.1, -3.5), (0, -3.1)]
    # the lower stage stands on four broad legs with great openings between them
    for s in (1, -1):
        A.side([(-3.4, PF), (-3.4, S1-.1), (.35, S1-.1), (.95, PF), (.45, PF), (.0, 11.1), (-2.5, 11.1), (-2.5, PF)], .12, s*2.6, mat='grey'); A.tube([(s*2.67, PF, .95), (s*2.67, S1-.1, .35)], .06, 7, 'grey'); A.beam((s*2.6, S1-.5, .3), (0, S1-.5, .55), .1, .8, 'grey'); A.tube([(s*2.2, PF+.02, -3.2), (s*2.2, S1, -3.2)], .16, 14, 'grey')
        A.side([(-6.8, PF), (-6.8, 11.2), (-3.4, 11.2), (-3.4, PF+.0)][:0] or [(-6.9, 10.9), (-6.9, S1), (-3.4, S1), (-3.4, 10.9)], .1, s*2.4, mat='grey'); A.beam((s*2.4, PF, -6.7), (s*2.4, 10.9, -6.7), .22, .3, 'grey')
        A.stairs((s*3.5, PF, -6.6), (s*2.9, S1+.0, -4.4), .5) if s < 0 else A.rungs(2.52, PF+.2, S2+.1, -6.2, 'x+', .42, .33, .12)
        A.lathe([(.12, 0), (.12, .8), (.3, .9), (.3, 1.1), (0, 1.15)], s*1.9, PF, -.4, 'y', 16, 'grey'); A.box(.9, .7, .6, s*1.2, PF+.35, -2.2, .04, 'grey')
        for x, y, z in SLS: A.lathe([(.8, 0), (.8, .06), (.62, .1), (.62, .24), (0, .24)], s*x, y, z, 'y', 28, 'grey'); L.append(('sl_jpn110', s*x, y+.24, z+DZ, s))
    A.wall([(-2.5, -6.85), (2.5, -6.85)], 10.9, S1, .08)
    for o, y in ((q1, S1), (q2, S2)):
        f = mirror(o); A.prism(f, y-.14, y-.11, 'grey', top=False); A.prism(f, y-.03, y, 'grey', bottom=False); tread(A, f, y, .6); A.tube([(x, y-.06, z) for x, z in f], .08, 7, 'grey', closed=True); lines_on(A, whole(o[:-1]) if y == S1 else [(-2.4, -5.0), (-2.0, -3.6), (0, -3.2), (2.0, -3.6), (2.4, -5.0)][::-1], y, every=1.0)
    # the upper stage: a solid block, its face raked back
    r = [(2.0, -6.8), (2.0, -3.75), (1.1, -3.55), (0, -3.55)]; t = [(2.0, -6.8), (2.05, -4.2), (1.1, -4.0), (0, -4.0)]; A.loft([[(x, S1-.05, z) for x, z in mirror(r)], [(x, S2-.12, z) for x, z in mirror(t)]], 'grey', caps=False); seamed(A, t[:2], S1+.1, S2-.2, 1.2)
    for s in (1, -1): A.push(T(s*2.04, S1+.05, -5.9) @ RY(s*pi/2)); A.door(0, 0, .0, 'z+', .6, 1.5); A.port(1.0, 1.5, .02, 'z+', .16); A.pop(); A.push(T(s*1.0, S1+.6, -3.62)); A.box(.55, .8, .2, 0, .2, 0, .03, 'grey'); A.pop(); knee(A, (s*1.9, -6.0), (s*2.35, -6.0), S2-.12, .4, .04, False, .08)
    # the lattice abaft the funnel, its round-ended platform, carried back to the funnel by two ties
    for x in (-1.5, 1.5):
        for z in (-13.3, -14.35): A.tube([(x*1.25, PF, z), (x, S3-.12, z)], .07, 9, 'grey')
        for i in range(5):
            y0, y1 = lerp(PF, S3-.15, i/5), lerp(PF, S3-.15, (i+1)/5); u, v = x*lerp(1.25, 1, i/5), x*lerp(1.25, 1, (i+1)/5); A.rod((u, y0, -13.3), (v, y1, -14.35), .028, 5, 'grey'); A.rod((u, y0, -14.35), (v, y1, -13.3), .028, 5, 'grey'); A.rod((v, y1, -13.3), (v, y1, -14.35), .03, 5, 'grey')
    for i in range(3):
        y0, y1 = lerp(PF, S3-.15, i/3), lerp(PF, S3-.15, (i+1)/3)
        for z in (-13.3, -14.35): u, v = 1.5*lerp(1.25, 1, i/3), 1.5*lerp(1.25, 1, (i+1)/3); A.rod((-u, y0, z), (v, y1, z), .028, 5, 'grey'); A.rod((u, y0, z), (-v, y1, z), .028, 5, 'grey'); A.rod((-v, y1, z), (v, y1, z), .03, 5, 'grey')
    f = mirror([(1.2, -15.0), (2.1, -14.8), (2.45, -14.0), (2.1, -13.2), (1.2, -13.0)]); A.prism(f, S3-.12, S3-.09, 'grey', top=False); A.prism(f, S3-.03, S3, 'grey', bottom=False); A.tube([(x, S3-.05, z) for x, z in f], .07, 7, 'grey', closed=True); lines_on(A, f+[f[0]], S3, h=.8, every=1.0); [A.rod((s*1.4, S3-.2, -13.2), (s*1.3, S3-.2, -12.1), .05, 7, 'grey') for s in (1, -1)]


# ---- the after tower -----------------------------------------------------------------------------------------------------------------------------
TW = [(0, -42.7), (2.4, -42.6), (3.05, -41.8), (3.05, -37.4), (1.05, -37.2), (1.05, -38.9), (0, -38.9)]
WGA = [(0, -47.6), (3.0, -47.5), (4.9, -46.9), (5.7, -45.6), (5.7, -43.0), (4.25, -40.4), (4.1, -36.75), (1.1, -38.2), (1.1, -38.95), (0, -38.95)]
UBO = [(0, -47.0), (1.7, -46.9), (2.4, -44.4), (2.45, -40.2), (1.4, -39.9), (0, -39.9)]


def after_tower(out, U):
    A = P('After_Tower'); A.crease = 32; out.append(A); y0 = 6.8; shell(A, TW, y0, PA-.6, (11.6, 14.6), 1.25)
    for s in (1, -1):
        L_ = Line(S_(TW[2:5], s)); g = lambda t: t if s > 0 else L_.L-t
        for t, y in ((1.4, 9.1), (3.4, 9.1), (1.4, 12.0), (3.4, 12.6), (2.4, 14.6), (5.4, 10.8), (5.6, 13.0)): A.push(L_.frame(g(t), y, .015)); A.port(0, 0, 0, 'z+', .17); A.pop()
        A.push(L_.frame(g(2.4), U(3, -40)+.12, .01)); A.door(0, 0, 0, 'z+', .68, 1.6); A.pop(); A.push(L_.frame(g(4.3), 0, .02)); A.rungs(0, y0+.6, PA-.8, 0, 'z+', .42, .33, .13); A.pop()
        # the low house at its foot, stepped up on its outboard side
        q = S_([(1.05, -39.0), (3.9, -39.0), (3.9, -36.6), (3.3, -36.0), (1.2, -36.0)], s); A.prism(q, y0, 9.35, 'grey', bottom=False); A.tube([(x, 9.36, z) for x, z in q], .045, 6, 'grey', closed=True); A.box(1.7, .3, .4, s*2.4, 9.55, -36.4, .03, 'grey'); A.box(1.2, 1.1, .8, s*2.2, 9.9, -37.0, .04, 'grey')
        q = S_([(3.0, -42.2), (4.1, -42.0), (4.1, -39.0), (3.0, -39.0)], s); A.prism(q, y0, 11.0, 'grey', bottom=False); A.tube([(x, 11.0, z) for x, z in q], .045, 6, 'grey', closed=True); A.push(T(s*4.12, 0, -40.6) @ RY(s*pi/2)); A.door(.5, U(4, -40)+.12, 0, 'z+', .66, 1.55); A.port(-.6, 9.4, .01, 'z+', .16); A.pop()
        # what carries the wings and the gun platform: deep plates, a raked box abaft
        for z, x in ((-37.6, 3.9), (-39.4, 4.0), (-41.2, 4.6)): knee(A, (s*3.0, z), (s*x, z), PA-.6, 1.3, .06, True, .14)
        A.rod((s*3.0, 12.6, -37.5), (s*3.8, PA-.7, -37.0), .05, 7, 'grey'); A.side([(-42.4, PA-.6), (-46.9, PA-.6), (-46.4, 14.9), (-42.4, 12.2)], .1, s*2.3, mat='grey'); knee(A, (s*2.4, -44.4), (s*5.5, -44.4), PA-.6, 1.5, .06, True, .14); knee(A, (s*2.4, -46.3), (s*4.7, -46.3), PA-.6, 1.1, .06, True, .12)
        # the wing's sheer side box; her two after directors, small round houses with their glasses poked out fore and aft
        x, z = 2.85, -38.55; A.lathe([(1.2, 0), (1.2, .1), (1.0, .2), (1.0, .95)], s*x, PA, z, 'y', 36, 'grey'); A.lathe([(1.0, .95), (1.06, 1.0), (1.06, 1.1), (1.0, 1.15), (1.0, 2.15), (.92, 2.35), (.7, 2.42), (0, 2.45)], s*x, PA, z, 'y', 40, 'grey')
        A.push(T(s*x, PA+1.75, z) @ RY(s*.5)); [A.lathe([(.24, .85), (.24, 1.2), (.17, 1.28), (.17, 1.55), (.22, 1.58), (.22, 1.75), (0, 1.75)], 0, 0, 0, e, 18, 'grey') for e in ('x', '-x', 'z')]; A.box(.5, .4, .3, .45, .05, .95, .03, 'dark'); A.pop(); lines_on(A, S_([(1.2, -38.1), (4.0, -36.85), (4.15, -40.2)], s), PA+1.45, h=.5, wires=2, every=.9)
        # the hanging drums
        x, z = 1.95, -39.35; A.lathe([(0, 19.55), (.28, 19.6), (.3, 19.75), (.98, 20.5), (1.03, 20.6), (1.03, 23.35), (1.06, 23.4), (1.06, 23.5), (1.03, 23.55), (1.03, 24.2), (.95, 24.32), (0, 24.36)], s*x, 0, z, 'y', 44, 'grey'); A.ring(1.04, .022, s*x, 21.3, z, 'y', 44, 5, 'grey'); A.tube([(s*x, PA, z), (s*x, 19.65, z)], .26, 16, 'grey')
        for y in (20.9, 23.0): A.beam((s*.2, y, -39.6), (s*1.1, y, -39.5), .14, .2, 'grey')
        x, z = AF; A.lathe([(1.75, 0), (1.75, .05), (1.6, .07), (0, .07)], s*x, PA-.02, z, 'y', 46, 'grey'); A.locker(s*4.6, PA, -41.9, .8, .7, .45, s*(pi/2-.4), 'grey'); A.lathe([(.42, 0), (.42, .5), (.42, 1.1), (0, 1.12)], s*3.2, PA+.6, -41.6, 'x' if s > 0 else '-x', 22, 'grey'); A.box(.7, 1.1, .6, s*3.35, PA+.55, -41.0, .04, 'grey')
        # the canvas-topped store and ventilators at its foot
        A.box(1.3, 1.5, 1.6, s*4.0, U(4, -44)+.75, -43.6, .05, 'grey'); A.box(1.5, .1, 1.8, s*4.0, U(4, -44)+1.52, -43.6, .03, 'dark'); A.box(.9, 1.9, .8, s*3.5, U(4, -43)+.95, -42.5, .05, 'grey')
    # the platform: one deep plate all round, two wings forward with the pole between them
    f = mirror(WGA); A.prism(f, PA-.6, PA-.57, 'grey', top=False); A.prism(f, PA-.03, PA, 'deck', bottom=False); tread(A, f, PA, .7); f = [q for i, q in enumerate(f) if q != f[i-1]]; screen(A, f, PA-.6, PA+1.42, 1.05, closed=True, plates=True)
    shell(A, [(0, -46.3), (1.8, -46.2), (2.15, -45.4), (2.15, -40.2), (0, -40.1)], PA, UB, (18.6,), 1.3)
    for s in (1, -1): A.push(T(s*2.17, PA+.05, -42.6) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .64, 1.55); [A.port(q, 1.55, .01, 'z+', .16) for q in (-1.2, 1.2, 2.2)]; A.port(-1.2, 2.9, .01, 'z+', .16); A.pop()
    # the room over it, slit-eyed, its floor drawn in under it, a roof with a breastwork aft
    o = [(x, z) for x, z in mirror(UBO)]; r = lambda k_, y: [(x*k_, y, -43.4+(z+43.4)*k_) for x, z in o]; A.loft([r(.9, UB-.3), r(1, UB+.25), r(1, UT-.05), r(1.02, UT)], 'grey', caps=False); A.prism([(x*.9, -43.4+(z+43.4)*.9) for x, z in o], UB-.31, UB-.28, 'grey'); A.prism(o, UT-.05, UT-.01, 'deck'); seamed(A, UBO, UB+.3, UT-.1, 1.2); screen(A, [(-2.42, -43.8), (-2.4, -44.4), (-1.7, -46.9), (1.7, -46.9), (2.4, -44.4), (2.42, -43.8)], UT-.05, UT+.75, .9, plates=False)
    for s in (1, -1):
        for x, z, a in ((2.46, -42.4, pi/2), (2.14, -45.5, pi/2+.27)): A.push(T(s*x, 21.65, z) @ RY(s*a)); A.cube(.85, .3, .03, 0, 0, .012, 'black'); A.box(1.05, .06, .2, 0, .2, .06, .015, 'grey'); A.box(.95, .05, .1, 0, -.19, .03, .01, 'grey'); A.cube(.05, .3, .05, 0, 0, .02, 'grey'); A.pop()
        big_glasses(A, s*1.9, UT, -45.2, s*2.1, .1); A.box(.7, .5, .5, s*1.8, UT+.25, -41.4, .03, 'grey')
    # the after main director on the roof: a tall round house, its ladder
    z = -43.55; A.lathe([(1.28, UT), (1.28, UT+.12), (1.16, UT+.2), (1.16, 24.85), (1.22, 24.9), (1.22, 25.0), (1.1, 25.08), (0, 25.14)], 0, 0, z, 'y', 44, 'grey'); [A.ring(1.17, .02, 0, y, z, 'y', 44, 5, 'grey') for y in (23.6, 24.3)]; [A.rungs(s*1.17, UT+.2, 24.9, z+.3, 'x+' if s > 0 else 'x-', .36, .3, .1) for s in (1, -1)]; A.push(T(0, 24.35, z) @ RY(pi)); A.box(1.3, .5, .4, 0, 0, 1.1, .04, 'grey'); A.cube(.95, .24, .03, 0, 0, 1.31, 'glass'); A.pop()
    [A.lathe([(.22, 1.1), (.22, 1.7), (.16, 1.75), (0, 1.75)], 0, 24.3, z, e, 18, 'grey') for e in ('x', '-x')]; A.tube([(1.0, UT+.4, -46.6), (1.5, UT+.6, -48.6)], .04, 6, 'grey')


# ---- the pole in its notch, the mast on that -----------------------------------------------------------------------------------------------------
MP, MZT = 26.15, -39.3
def mainmast(out, U):
    M_ = P('Mainmast'); M_.crease = 32; out.append(M_); a, b = (0, 7.0, -37.35), (0, MP, -38.75); p = lambda y: lerp(a[2], b[2], (y-a[1])/(b[1]-a[1])); M_.tube([a, b], .36, 22, 'grey')
    for y in run_(8.4, MP-.6, 1.75): M_.tube([(0, y-.07, p(y-.07)), (0, y+.07, p(y+.07))], .385, 22, 'grey')
    for y in run_(9.0, MP-.4, .36): M_.tube([(-.2, y, p(y)+.34), (-.2, y, p(y)+.52), (.2, y, p(y)+.52), (.2, y, p(y)+.34)], .014, 4, 'rail')
    [M_.beam((s*.3, y, p(y)), (s*1.1, y, p(y)-.5), .12, .16, 'grey') for s in (1, -1) for y in (11.0, 14.2)]; [M_.box(.5, .5, .4, .0, y, p(y)+.45, .04, 'grey') for y in (18.4, 21.6)]
    # the head of the pole: a thin plate with its yard, the mast stepped a little abaft
    f = mirror([(.6, -40.3), (1.5, -39.9), (1.5, -38.6), (.6, -38.1)]); M_.prism(f, MP-.1, MP, 'grey'); lines_on(M_, f+[f[0]], MP, h=.8, every=1.0)
    for s in (1, -1):
        M_.side([(-39.9, MP-.1), (-38.3, MP-.1), (-39.0, MP-.75)], .05, s*.45, mat='grey'); M_.lathe([(.11, 0), (.1, 2.5), (.06, 4.4), (0, 4.42)], 0, MP-.05, -38.9, 'x' if s > 0 else '-x', 12, 'grey'); M_.front([(s*.4, MP-.1), (s*3.6, MP-.12), (s*.4, MP-.6)][::s], .05, -38.95, mat='grey')
        for x in (1.9, 2.7, 3.4, 4.1): M_.lathe([(.03, 0), (.06, -.05), (.06, -.14), (0, -.19)], s*x, MP-.14, -38.9, 'y', 8, 'dark')
        M_.lathe([(.12, 0), (.12, .3), (.24, .36), (.24, .85), (.1, 1.0), (.03, 1.05), (.03, 1.4), (0, 1.4)], s*2.2, MP, -38.9, 'y', 16, 'dark')
        for y, r in ((38.15, 3.3), (34.0, 4.25)):
            M_.lathe([(.075, 0), (.065, r*.55), (.035, r), (0, r)], 0, y, MZT+.18, 'x' if s > 0 else '-x', 10, 'grey'); [M_.lathe([(.025, 0), (.05, -.04), (.05, -.12), (0, -.16)], s*r*t, y-.05, MZT+.18, 'y', 8, 'dark') for t in (.35, .55, .75, .95)]; M_.rod((s*r*.95, y+.05, MZT+.18), (0, y+1.5, MZT), .01, 4, 'rail'); M_.lathe([(.07, 0), (.07, .16), (0, .2)], s*r*.98, y+.04, MZT+.18, 'y', 8, 'dark')
        # her shrouds: from the upper yard to the lower, on down to the wings; the main stays
        w = lambda a_, b_, r=.0105: M_.rod(a_, b_, r, 4, 'rail')
        w((s*3.2, 38.1, MZT+.18), (s*4.1, 34.05, MZT+.18)); w((s*3.2, 38.1, MZT+.18), (s*2.2, 34.05, MZT+.18)); w((s*4.1, 33.95, MZT+.18), (s*4.1, MP, -38.9)); w((s*3.0, 33.95, MZT+.18), (s*3.6, MP, -38.9)); w((s*1.9, 33.95, MZT+.18), (s*3.1, MP, -38.9))
        for z, t in ((-41.6, 35.6), (-40.4, 35.7), (-37.6, 35.7)): w((s*.12, t, MZT), (s*(4.0 if z > -40 else 5.2), PA+1.4, z-(1.0 if z < -40 else 0)), .013)
    M_.tube([(0, MP, MZT), (0, 29.0, MZT)], .16, 16, 'grey'); M_.lathe([(.16, 28.9), (.26, 29.0), (.26, 31.6), (.28, 31.65), (.28, 31.75), (.255, 31.8), (.235, 36.3), (.25, 36.35), (.25, 36.5), (.1, 36.55)], 0, 0, MZT, 'y', 22, 'grey'); us.pole(M_, (0, 34.6, MZT+.22), (0, 42.7, MZT+.22), table([(34, .14), (39, .1), (42.7, .05)]), 14)
    [M_.box(.3, .12, .6, 0, y, MZT+.12, .02, 'grey') for y in (34.9, 36.4)]; M_.lathe([(.05, 0), (.05, .1), (.13, .16), (.13, .7), (.06, .8), (.04, .85), (.04, 1.2), (0, 1.2)], 0, 40.6, MZT+.4, 'y', 12, 'dark'); M_.lathe([(.12, 0), (.12, .08), (0, .3)], 0, 42.7, MZT+.22, 'y', 10, 'dark'); M_.tube([(0, 35.0, MZT-.2), (0, 36.0, MZT-2.6)], .04, 7, 'grey')
    for y in run_(29.4, 36.0, .4): M_.tube([(-.16, y, MZT-.22), (-.16, y, MZT-.4), (.16, y, MZT-.4), (.16, y, MZT-.22)], .012, 4, 'rail')


def boats(out, U):
    A = P('Boats'); A.crease = 34; out.append(A)
    # her two big launches under canvas either side abaft No.4, a pulling cutter and a motor boat a side by the funnel
    for s in (1, -1):
        x, z = 6.6, -31.0; y = U(x, z); us.launch(A, s*x, y+.45, z, 11.2, 2.8, 1.45, s*.05, cover=True); chocks(A, s*x, y, z, 10.4, 2.6, 1.35, 0, .45)
        x, z = 9.6, -5.4; y = U(x, z); open_boat(A, s*x, y+.35, z, 8.6, 2.2, .85, -s*.42, False, None, 'grey'); chocks(A, s*x, y, z, 8.4, 2.2, .85, -s*.42, .35)
        A.box(1.0, .5, .7, s*11.9, U(11.6, -1)+.26, -.4, .04, 'grey')
    # the derrick, hinged at the foot of the pole and lying forward along the deck
    a, b = Vector((2.0, 9.9, -35.9)), Vector((3.6, 8.7, -25.5)); A.tube([a, a.lerp(b, .5), b], .2, 14, 'grey'); [A.ring(.215, .03, *a.lerp(b, t), 'z', 14, 5, 'grey') for t in (.1, .35, .65, .92)]; A.lathe([(.4, 0), (.4, .3), (.25, .4), (.25, .8), (0, .8)], a.x, a.y-.55, a.z-.1, 'y', 16, 'grey'); A.beam((3.6, U(3.6, -26), -26.2), (3.6, 8.5, -26.2), .3, .3, 'grey'); A.box(.3, .55, .4, b.x, b.y, b.z+.2, .05, 'dark')


def upper(out, U, L):
    for f, a in ((funnel, (U,)), (lamps, (U, L)), (after_tower, (U,)), (mainmast, (U,)), (boats, (U,))):
        n = len(out); f(out, *a); [B.pop() for B in out[n:]]
