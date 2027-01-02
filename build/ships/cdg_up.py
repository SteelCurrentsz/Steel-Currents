"""Steel Currents: Naval Battles. The Charles de Gaulle's island, traced off the owner's four pictures of her (2 Jan 2027): every corner below was read off two, three or four of them at once through the cameras solved for them. Flat clean plate in the pictures'
own steps, and nothing hung on it that they do not show. `C` is the island's middle line; outlines run from aft up her port side, over her bow and back down to starboard. Metres."""
from guangzhou_up import *
from cdg_lines import L, FD
from fine import bend

C, CT = -17.9, -18.1                                                                     # the middle of her island's house; of the tower on it
U0, U1 = 24.45, 33.45                                                                    # the foot and the head of her upper block
LOWER = [(-19.2, 15.25), (-12.65, 25.3), (-12.8, 47.6), (-22.5, 47.6), (-22.5, 22.5)]
BOX_ = [(-15.15, 47.4), (-15.15, 57.15), (-22.1, 57.15), (-22.1, 47.4)]; BOXT = [(-15.0, 47.4), (-15.0, 57.2), (-22.45, 57.2), (-22.45, 47.4)]
UP0 = [(-11.38, 24.6), (-11.45, 47.7), (-12.7, 49.45), (-22.6, 49.55), (-23.6, 47.9), (-23.6, 24.8)]
UP1 = [(-10.45, 24.4), (-10.5, 48.15), (-12.75, 50.2), (-23.35, 50.05), (-25.3, 48.3), (-25.3, 24.4)]
TERR = [(-15.3, 18.2), (-14.5, 19.9), (-12.15, 21.5), (-9.95, 23.4), (-9.95, 48.9), (-11.75, 50.9), (-15.0, 51.0), (-15.5, 53.4), (-17.0, 54.7), (-18.4, 54.5), (-19.6, 51.3), (-24.0, 51.05), (-25.7, 48.7), (-25.7, 23.7), (-24.0, 21.9), (-21.9, 19.9), (-20.3, 18.2)]


def wallpt(a0, a1, b0, b1, t, v): x0, z0 = lerp(a0[0], a1[0], t), lerp(a0[1], a1[1], t); x1, z1 = lerp(b0[0], b1[0], t), lerp(b0[1], b1[1], t); return Vector((lerp(x0, x1, v), lerp(U0, U1, v), lerp(z0, z1, v)))
class Face:
    "one leaning wall of her upper block: places on it by how far along, and by their height"
    def __init__(s, i): j = (i+1) % len(UP0); s.q = (UP0[i], UP0[j], UP1[i], UP1[j]); s.len = math.dist(UP1[i], UP1[j]); a, b, c = s.at(0, 30), s.at(1, 30), s.at(0, 32); s.n = (b-a).cross(c-a).normalized(); s.n = s.n if s.n.dot(Vector((s.at(.5, 30).x-C, 0, s.at(.5, 30).z-36))) > 0 else -s.n
    def at(s, t, y, o=0.0): p = wallpt(*s.q, t, (y-U0)/(U1-U0)); return p+s.n*o if o else p
    def t(s, z): a, b = s.at(0, 29).z, s.at(1, 29).z; return (z-a)/(b-a)
    def tx(s, x): a, b = s.at(0, 29).x, s.at(1, 29).x; return (x-a)/(b-a)
    def plate(s, p, t0, t1, y0, y1, mat, o=.02, th=.03):
        V = [s.at(t0, y0, o), s.at(t1, y0, o), s.at(t1, y1, o), s.at(t0, y1, o)]; W = [v-s.n*(o+th) for v in V]; solid(p, [tuple(v) for v in V+W], BOX, mat)
    def windows(s, p, t0, t1, y0, y1, groups, panes=3):
        "panes three by three in their frames, a lip of steel over each three"
        w = (t1-t0)/groups
        for g in range(groups):
            a, b = t0+w*(g+.06), t0+w*(g+.94); s.plate(p, a, b, y0, y1, 'black', .012, .02); k = (b-a)/panes; e = .07/s.len
            for i in range(panes+1): t = a+k*i; p.beam(tuple(s.at(t, y0, .03)), tuple(s.at(t, y1, .03)), .09 if 0 < i < panes else .12, .07, 'grey')
            for y in (y0, y1): p.beam(tuple(s.at(a-e, y, .035)), tuple(s.at(b+e, y, .035)), .09, .09, 'grey')


def figures(p, F, t, y, h, w, back=False):
    "R91 in flat strokes on a leaning wall, read from abeam"
    S = {'R': [[(0, 0), (0, 1), (.8, 1), (1, .86), (1, .62), (.8, .48), (0, .48)], [(.45, .48), (1, 0)]], '9': [[(0, 0), (.8, 0), (1, .14), (1, .86), (.8, 1), (.2, 1), (0, .86), (0, .62), (.2, .46), (1, .46)]], '1': [[(.5, 0), (.5, 1)]]}
    a = t
    for c in 'R91':
        for q in S[c]:
            V = [F.at(a-u*h*(.68 if c != '1' else .3)/F.len, y+v*h, .012) for u, v in q]
            for m, n in zip(V, V[1:]): d = (n-m).normalized()*w*.5; p.beam(tuple(m-d), tuple(n+d), w, .03, 'black')
        a -= h*(.93 if c == 'R' else .8)/F.len


def island(out):
    A = P('Island'); A.crease = 24; out.append(A); S_ = Face
    # the lower house, the box ahead of it with its little deck
    block(A, LOWER, FD-.05, U0, 'deck', False); loft(A, BOX_, FD-.05, BOXT, 24.35, 'grey', 'deck', False)
    loft(A, UP0, U0-.02, UP1, U1, 'grey', None, False, floor=True)
    for y in (19.9, 22.0):                                                               # the seams of her strakes
        for o in (LOWER, BOX_): q = [(x+(x-C)*.0015, y, z) for x, z in o]; A.tube([q[-1]]+q[:2+1] if o is LOWER else q, .025, 4, 'grey'); A.tube(q[-2:] if o is LOWER else [], .025, 4, 'grey') if o is LOWER else None
    F_ = [S_(i) for i in range(6)]; pt, pc, fr, sc, sb, af = F_                           # port, port chamfer, front, starboard chamfer, starboard, aft
    for f in F_:
        for y in (26.65, 28.6, 31.3): A.tube([tuple(f.at(t, y, .004)) for t in (0, 1)], .028, 4, 'grey')
    # her windows
    for z in (47.5, 45.3, 43.1, 40.85, 38.6, 36.4, 33.8, 31.6): pt.windows(A, pt.t(z), pt.t(z-1.9), 27.78, 28.66, 1, 4)
    for z in (47.5, 45.28, 43.05, 40.7, 38.5, 36.3, 34.1, 31.85, 29.35, 27.15): pt.windows(A, pt.t(z), pt.t(z-1.9), 25.13, 26.0, 1, 4)
    for a, b, k in ((-13.35, -14.02, 2), (-14.3, -15.95, 4), (-16.2, -17.97, 4), (-18.25, -19.98, 4), (-20.25, -22.02, 4), (-22.3, -23.05, 2)): fr.windows(A, fr.tx(a), fr.tx(b), 27.78, 28.64, 1, k)
    for f, q in ((pc, ((.18, .5), (.6, .93))), (sc, ((.13, .5), (.62, .95)))):
        for a, b in q: f.windows(A, a, b, 27.8, 28.64, 1, 1); f.windows(A, a, b, 25.28, 26.1, 1, 1)
    for a, b in ((40.65, 42.6), (42.95, 44.9)): sb.windows(A, sb.t(a), sb.t(b), 27.55, 28.52, 1, 4)
    for f, zs in ((pt, ((43.9, 30.2), (34.3, 29.85))), (sb, ((28.65, 29.95),))):
        for z, y in zs: t = f.t(z); f.plate(A, t-.5/f.len, t+.5/f.len, y-.42, y+.42, 'black'); [A.beam(tuple(f.at(t+e/f.len, y-.46, .03)), tuple(f.at(t+e/f.len, y+.46, .03)), .08, .08, 'grey') for e in (-.5, 0, .5)]; [A.beam(tuple(f.at(t-.52/f.len, v, .03)), tuple(f.at(t+.52/f.len, v, .03)), .08, .08, 'grey') for v in (y-.44, y+.44)]
    figures(A, pt, pt.t(40.95), 29.55, 1.85, .29); figures(A, sb, sb.t(30.3), 29.62, 1.85, .29)
    for x in (-13.23, -22.71): t = af.tx(x); af.plate(A, t-.07, t+.07, 32.35, 32.85, 'black', .03); A.tube([tuple(af.at(u, y, .05)) for u, y in ((t-.075, 32.3), (t+.075, 32.3), (t+.075, 32.9), (t-.075, 32.9))], .045, 5, 'grey', closed=True)
    solid(A, [(-12.35, 30.05, 22.35), (-23.0, 30.05, 22.45), (-23.0, 31.25, 22.45), (-12.35, 31.25, 22.35), (-12.35, 30.05, 24.6), (-23.0, 30.05, 24.6), (-23.0, 31.25, 24.6), (-12.35, 31.25, 24.6)], BOX, 'grey')                  # the long box across her after wall
    for x in (-14.9, -21.3): A.box(1.2, .9, 1.0, x, 31.65, 23.9, .03, 'smooth')
    fr.plate(A, fr.tx(-16.85), fr.tx(-15.75), 24.5, 26.2, 'grey', .05); fr.plate(A, fr.tx(-20.95), fr.tx(-19.85), 24.5, 26.2, 'grey', .05)
    for x in (-16.3, -20.4): A.tube([tuple(fr.at(fr.tx(x+.25*math.cos(a)), 25.5+.38*math.sin(a), .08)) for a in [2*pi*i/20 for i in range(20)]], .035, 5, 'dark', closed=True)
    # small lids in the lower walls
    for m, w in ((T(-15.1, 23.24, 55.45) @ RY(pi/2), .8), (T(-12.6, 20.94, 43.1) @ RY(pi/2), .9), (T(-22.5, 20.9, 42.3) @ RY(-pi/2), .8), (T(-22.5, 23.24, 27.46) @ RY(-pi/2), .8), (T(-22.5, 23.25, 53.2) @ RY(-pi/2), .8)):
        with A.at(m): A.box(w, .8, .05, 0, 0, .01, .02, 'grey'); A.tube([(-w/2, -.4, .03), (w/2, -.4, .03), (w/2, .4, .03), (-w/2, .4, .03)], .02, 4, 'grey', closed=True)
    # her uptake up the starboard side: upright from the deck, a step, then leaning out with the wall and over the terrace's edge onto the roof
    for o, y0, y1, e in (((-22.3, -23.05, 35.75, 37.9), FD-.05, 23.9, 0), ((-22.3, -24.0, 36.2, 38.5), 23.4, 23.95, 0)): a, b, z0, z1 = o; solid(A, [(a, y0, z0), (b, y0, z0), (b, y0, z1), (a, y0, z1), (a, y1, z0), (b, y1, z0), (b, y1, z1), (a, y1, z1)], BOX, 'dark')
    R = [[(-23.0, 23.4, z0), (-24.0, 23.4, z0), (-24.0, 23.4, z1), (-23.0, 23.4, z1)] for z0, z1 in ((36.2, 38.5),)]+[[(-24.6, y, 36.1), (x, y, 36.1), (x, y, 38.45), (-24.6, y, 38.45)] for x, y in ((-25.95, 34.4),)]; solid(A, R[0]+R[1], BOX, 'dark')
    solid(A, [(-25.95, 34.4, 36.1), (-25.95, 34.4, 38.45), (-22.9, 34.4, 38.45), (-22.9, 34.4, 36.1), (-25.95, 33.5, 36.1), (-25.95, 33.5, 38.45), (-22.9, 33.5, 38.45), (-22.9, 33.5, 36.1)], BOX, 'dark')
    # the terrace, its rail, what holds it up before and behind
    slab(A, TERR, U1+.05, .28, False); rail(A, [(x+(C-x)*.012, z) for x, z in TERR]+[(TERR[0][0], TERR[0][1])], U1+.05, h=1.05, every=.9, wires=3)
    for z0, z1, x0, x1 in ((53.6, 50.1, -15.9, -19.0), (18.5, 24.4, -15.6, -20.2)): solid(A, [(x0, U1-.2, z0), (x1, U1-.2, z0), (x1, U1-.2, z1), (x0, U1-.2, z1), (x0, U1-.35, z0), (x1, U1-.35, z0), (x1, U1-1.1, z1), (x0, U1-1.1, z1)], BOX, 'grey')
    # the rails of the decks on her lower house
    rail(A, [(-15.1, 49.6), (-15.1, 57.05), (-22.35, 57.05), (-22.35, 49.6)], 24.35, h=.95, every=.75); rail(A, [(-22.4, 24.6), (-22.4, 22.6), (-19.2, 15.45), (-13.3, 24.4)], U0, h=.95, every=.75)
    for x, z, r, h in ((-18.19, 53.13, .95, 1.5),): A.lathe([(r*1.12, 0), (r*1.12, .1), (r*.9, .14), (r*.9, .5), (r, .55), (r, .8)]+[(r*math.cos(a), .8+r*.85*math.sin(a)) for a in [pi/2*i/8 for i in range(1, 8)]]+[(0, .8+r*.85)], x, 24.35, z, 'y', 36, 'smooth'); A.ring(r*1.15, .03, x, 24.35+.75, z, 'y', 30, 5, 'rail'); [A.rod((x+r*1.15*math.sin(a), 24.4, z+r*1.15*math.cos(a)), (x+r*1.15*math.sin(a), 25.1, z+r*1.15*math.cos(a)), .025, 5, 'rail') for a in [2*pi*i/12 for i in range(12)]]
    def pole(x, y0, z, yc, r): A.lathe([(.14, 0), (.14, .06), (.075, .08), (.075, yc-y0-.5*r)], x, y0, z, 'y', 12, 'grey'); A.lathe([(0, -.55*r), (r*.5, -.55*r), (r*.95, -.5*r), (r, -.3*r), (r, .1*r)]+[(r*math.cos(a), .1*r+r*math.sin(a)) for a in [pi/2*i/8 for i in range(1, 8)]]+[(0, 1.1*r), (0, 1.1*r)][:1], x, yc, z, 'y', 30, 'smooth')
    pole(-15.99, 24.35, 50.9, 26.3, .72); pole(-18.15, U0, 21.4, 27.1, .9)
    # the glass boxes her deck is watched from, one to port aft, one to starboard forward: under each its brackets, over it the drum and trunk of its windscreens' machinery
    for s, z0, z1, xw, xo in ((1, 25.6, 28.9, -11.2, -9.6), (-1, 44.4, 47.3, -23.6, -26.15)):
        y0, y1, y2 = 27.25, 28.35, 30.25; g = lambda x0, x1, a, b, za, zb, m: A.add([(x0, a, za), (x1, a, za), (x1, a, zb), (x0, a, zb), (x0, b, za), (x1, b, za), (x1, b, zb), (x0, b, zb)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m) if 0 else solid(A, [(x0, a, za), (x1, a, za), (x1, a, zb), (x0, a, zb), (x0, b, za), (x1, b, za), (x1, b, zb), (x0, b, zb)], BOX, m)
        k = (xo-xw); xc = xw+.45*k; g(xw, xo, y0-.12, y0, z0, z1, 'grey'); g(xw, xo, y2, y2+.18, z0-.1, z1+.1, 'grey'); g(xw-.3*s, xc, y0, y2, z0, z1, 'grey')
        q = [(xc, z0), (xo-.06*s, z0+.08), (xo-.06*s, z1-.08), (xc, z1)]
        for (a, b), (c, d) in zip(q, q[1:]):
            n = max(1, round(math.dist((a, b), (c, d))/1.4)); two(A, [(a, y0, b), (c, y0, d), (c, y1, d), (a, y1, b)], [(0, 1, 2, 3)], 'grey', .05); two(A, [(a, y1, b), (c, y1, d), (c, y2, d), (a, y2, b)], [(0, 1, 2, 3)], 'glass', .02)
            for i in range(n+1): x, z = lerp(a, c, i/n), lerp(b, d, i/n); A.beam((x, y0, z), (x, y2, z), .11, .11, 'grey')
            for y in (y1, y2-.05): A.beam((a, y, b), (c, y, d), .1, .1, 'grey')
        for z in (z0+.5, z1-.5): solid(A, [(xw-.2*s, y0-.1, z-.06), (xo-.3*s, y0-.1, z-.06), (xw-.2*s, y0-1.0, z-.06), (xw-.2*s, y0-.1, z+.06), (xo-.3*s, y0-.1, z+.06), (xw-.2*s, y0-1.0, z+.06)], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], 'grey')
        zm, xm = (z0+z1)/2, lerp(xw, xo, .55); A.lathe([(.62, y2+.18), (.62, y2+.9), (.67, y2+.95), (.67, y2+1.25), (.58, y2+1.3), (.58, 32.95), (0, 32.95)], xm, 0, zm, 'y', 30, 'grey'); g(xw-.6*s, xm+.75*s, 32.95, 33.17, zm-1.15, zm+1.0, 'grey'); A.tube(bend([(xm-.1*s, y2+.35, zm-.95), (xm-.1*s, 31.2, zm-.95), (xm-.1*s, 32.95, zm-.95)], .2, 4), .17, 10, 'grey')
    # its wheelhouse on the terrace's fore end: hollow, two rows of panes round it, the upper row leaning back under the roof
    WH = P('Wheelhouse'); WH.crease = 24; out.append(WH); y0, y1, y2, y3, y4 = U1+.05, 34.75, 35.5, 35.68, 36.35
    o = [(40.6, 6.4), (45.75, 6.4), (47.75, 3.75)]; W = [(C+a, z) for z, a in o]+[(C-a, z) for z, a in reversed(o)]; t_ = lambda k: [(C+(x-C)*k, 43+(z-43)*k if z > 41 else z) for x, z in W]
    loft(WH, W, y0, W, y1, 'grey', None, False); n = len(W)
    def panes(a, b, ya, yb, m):
        for i in range(n-1):
            p0, p1, q0, q1 = a[i], a[i+1], b[i], b[i+1]; d = math.dist(p0, p1); k = m[i]
            two(WH, [(p0[0], ya, p0[1]), (p1[0], ya, p1[1]), (q1[0], yb, q1[1]), (q0[0], yb, q0[1])], [(0, 1, 2, 3)], 'black', .03)
            for j in range(k+1): u = j/k; WH.beam((lerp(p0[0], p1[0], u), ya, lerp(p0[1], p1[1], u)), (lerp(q0[0], q1[0], u), yb, lerp(q0[1], q1[1], u)), .16, .1, 'grey')
    M_ = (5, 3, 6, 3, 5); panes(W, W, y1, y2, M_); q = t_(.925); panes(t_(.995), q, y3, y4, M_)
    for o_, y, h, w in ((t_(1.004), y1, .12, .1), (t_(1.004), (y2+y3)/2, .2, .1), (q, y4, .12, .12)): [WH.beam((a[0], y, a[1]), (b[0], y, b[1]), w, h, 'grey') for a, b in zip(o_, o_[1:])]
    WH.prism(q, y4, y4+.1, 'grey'); WH.add([(W[0][0], y0, W[0][1]), (W[-1][0], y0, W[-1][1]), (q[-1][0], y4, q[-1][1]), (q[0][0], y4, q[0][1])], [(0, 1, 2, 3)], 'grey')
    pl = [(C+5.45, 43.4), (C+5.45, 45.1), (C+4.2, 46.3), (C-4.2, 46.3), (C-5.45, 45.1), (C-5.45, 43.4)]; block(WH, pl, y4+.05, 37.3, 'grey', False)
    for s in S2: r = .95; WH.lathe([(.75, 0), (.75, .12), (.62, .16), (.62, .34)]+[(r*math.cos(a), .98+r*math.sin(a)) for a in [-.75+(pi/2+.75)*i/14 for i in range(14)]]+[(0, .98+r)], C+s*3.55, 37.25, 45.05, 'y', 36, 'smooth')
    # the cone before it all, square at its foot and round at its head, its railed stand and the black scanner turning on it
    K = P('Fore_Scanner'); K.crease = 20; out.append(K); n = 32; zc = 44.75; lo = [(C+s*1.75, zc+q*1.75) for s, q in ((1, -1), (1, 1), (-1, 1), (-1, -1))]; tp = [(C+1.38*math.cos(-pi/4+2*pi*i/n), zc+1.38*math.sin(-pi/4+2*pi*i/n)) for i in range(n)]
    V = [(x, 37.2, z) for x, z in lo]+[(x, 41.3, z) for x, z in tp]; G = []
    for c in range(4):
        for i in range(n//4): a = (c*n//4+i-n//8) % n; G.append((c, 4+(a+1) % n, 4+a))
        a = (c*n//4+n//8) % n; G.append((c, (c+1) % 4, 4+a))
    solid(K, V, G, 'grey'); ring_ = lambda p, x, y, z, r, h=.95, th=.16: (p.lathe([(r*.6, y-th-.1), (r, y-th), (r, y), (0, y)], x, 0, z, 'y', 36, 'deck'), rail(p, [(x+r*.97*math.sin(2*pi*i/16), z+r*.97*math.cos(2*pi*i/16)) for i in range(17)], y, h=h, every=.5)); ring_(K, C, 41.45, zc, 1.62)
    K.lathe([(.3, 41.4), (.3, 41.6), (.14, 41.7), (.14, 42.75), (.24, 42.8), (.24, 43.1), (0, 43.1)], C, 0, zc, 'y', 16, 'grey')
    with K.at(T(-17.85, 44.4, 46.33) @ RY(-1.51)):
        pr = [(u, 1.1*(1 if abs(u) < 2.65 else 1-.62*(abs(u)-2.65)/.65), 1.15*(u/3.3)**2) for u in [-3.3+6.6*i/24 for i in range(25)]]; n = 6; V = [(u, h*(2*j/n-1), b+.28*(2*j/n-1)**2-.35) for u, h, b in pr for j in range(n+1)]; two(K, V, [(i*(n+1)+j, (i+1)*(n+1)+j, (i+1)*(n+1)+j+1, i*(n+1)+j+1) for i in range(24) for j in range(n)], 'black', .07)
        for j in (0, n): K.tube([V[i*(n+1)+j] for i in range(25)], .05, 5, 'dark')
        K.beam((-1.55, -1.3, -.2), (-1.55, .5, -.12), .26, .26, 'grey'); K.tube([(-1.5, -1.05, -.15), (-.3, -1.1, 1.6), (.35, -1.0, 2.4), (.5, -.35, 2.5)], .08, 7, 'grey'); K.lathe([(.14, 0), (.24, .3), (0, .3)], .5, -.2, 2.5, '-z', 14, 'grey')
    # the house her tower stands on, its sides leaning in; the uptake's leaning trunk on its starboard side
    N_ = P('Tower'); N_.crease = 22; out.append(N_); loft(N_, [(-12.5, 31.4), (-12.5, 40.2), (-23.45, 40.2), (-23.45, 31.4)], U1, [(-13.98, 32.1), (-13.98, 43.1), (-21.85, 43.1), (-21.85, 32.1)], 38.78, 'grey', 'deck', False)
    solid(N_, [(-24.0, 33.5, 36.1), (-23.0, 33.5, 36.1), (-23.0, 33.5, 38.45), (-24.0, 33.5, 38.45), (-22.35, 38.95, 36.1), (-21.3, 38.95, 36.1), (-21.3, 38.95, 38.45), (-22.35, 38.95, 38.45)], BOX, 'grey')
    # the tower: a square shaft with a dark slot up each side, a wedge swelling out of each under the head
    x0, x1, z0, z1 = CT+1.05, CT-1.05, 33.85, 39.45; block(N_, [(x0, z0), (x0, z1), (x1, z1), (x1, z0)], 38.7, 49.2, None, False)
    for s in S2:
        x = CT+s*1.05; solid(N_, [(x-.05*s, 38.8, 35.3), (x+.03*s, 38.8, 35.3), (x+.03*s, 38.8, 36.75), (x-.05*s, 38.8, 36.75), (x-.05*s, 45.6, 35.3), (x+.03*s, 45.6, 35.3), (x+.03*s, 45.6, 36.75), (x-.05*s, 45.6, 36.75)], BOX, 'dark')
        for z in (35.25, 36.8): N_.beam((x+.05*s, 38.8, z), (x+.05*s, 45.4, z), .1, .1, 'grey')
        W_ = lambda e, o: [(x-.1*s, 45.35, e), (x+.12*s, 45.35, e), (x+.42*s, 46.3, e), (x+1.25*s, 49.17, e), (x-.1*s, 49.17, e)]; a, b = W_(33.85, 0), W_(38.7, 0); solid(N_, a+b, [(0, 1, 2, 3, 4), (5, 6, 7, 8, 9)]+[(i, (i+1) % 5, 5+(i+1) % 5, 5+i) for i in range(5)], 'grey')
    lx = CT+1.05; lad = [(lx+.16, 38.9), (lx+.16, 45.3), (lx+.4, 45.6), (lx+.58, 46.4), (lx+1.4, 49.1)]; lz = 34.5
    for e in (-.24, .24): N_.tube([(x, y, lz+e) for x, y in lad], .028, 5, 'grey')
    for (xa, ya), (xb, yb) in zip(lad, lad[1:]): n = max(1, round((yb-ya)/.3)); [N_.rod((lerp(xa, xb, i/n), lerp(ya, yb, i/n), lz-.24), (lerp(xa, xb, i/n), lerp(ya, yb, i/n), lz+.24), .018, 4, 'grey') for i in range(n)]
    # the head on it, the lip before it, the long platform with its truss running aft
    hx0, hx1 = -15.27, -20.97; H_ = [(hx0, 32.7), (hx0, 43.4), (hx1, 43.4), (hx1, 32.7)]; block(N_, H_, 49.15, 51.95, 'grey', False); N_.add([(x, 49.15, z) for x, z in H_], [(3, 2, 1, 0)], 'grey')
    solid(N_, [(hx0-.05, 50.95, 43.3), (hx1+.05, 50.95, 43.3), (hx1+.05, 50.95, 45.4), (hx0-.05, 50.95, 45.4), (hx0-.05, 51.95, 43.3), (hx1+.05, 51.95, 43.3), (hx1+.05, 51.95, 45.4), (hx0-.05, 51.95, 45.4)], BOX, 'grey'); N_.cube(5.2, 1.1, .05, (hx0+hx1)/2, 49.85, 43.42, 'dark')
    lx = hx0+.14; [N_.rod((lx, 49.15, 34.4+e), (lx, 52.0, 34.4+e), .028, 5, 'grey') for e in (-.24, .24)]; [N_.rod((lx, 49.3+.3*i, 34.16), (lx, 49.3+.3*i, 34.64), .018, 4, 'grey') for i in range(9)]
    PF_ = [(-16.2, 20.9), (-16.2, 32.6), (-14.95, 39.6), (-14.85, 46.3), (-15.7, 47.35), (-20.5, 47.35), (-21.4, 46.3), (-21.3, 39.6), (-20.05, 32.6), (-20.05, 20.9)]
    slab(N_, PF_, 52.1, .2, False); rail(N_, [(x+(CT-x)*.02, z) for x, z in PF_]+[(CT+(PF_[0][0]-CT)*.98, 20.98)], 52.1, h=1.0, every=.72, wires=3)
    for s in S2:
        rail(N_, [(CT+s*.75, 26.2), (CT+s*.75, 32.6)], 52.1, h=.95, every=.72); x = CT+s*1.8; top = [(x, 51.85, z) for z in (20.95, 24.2, 27.8, 32.7)]; bot = [(x, y, z) for y, z in ((50.85, 20.95), (50.75, 24.2), (50.2, 27.8), (49.3, 32.7))]
        N_.tube(top, .07, 6, 'grey'); N_.tube(bot, .08, 6, 'grey'); [N_.rod(a, b, .06, 6, 'grey') for a, b in zip(top, bot)]; [N_.rod(a, b, .05, 6, 'grey') for a, b in zip(top[:3], bot[1:])]
    for y, z in ((50.85, 20.95), (50.75, 24.2), (50.2, 27.8)): N_.rod((CT-1.8, y, z), (CT+1.8, y, z), .06, 6, 'grey'); N_.rod((CT-1.8, 51.85, z), (CT+1.8, y, z), .045, 5, 'grey')
    r = 2.46; N_.lathe([(1.95, 52.05), (1.95, 52.5)]+[(lerp(1.95, r, math.sin(pi/2*i/8)), lerp(52.5, 54.75, i/8)) for i in range(1, 9)]+[(r*math.cos(a), 54.75+2.3*math.sin(a)) for a in [pi/2*i/14 for i in range(1, 14)]]+[(0, 57.05)], CT, 0, 42.4, 'y', 44, 'smooth')
    # the after scanner on its own little platform: a trough of an aerial, broad at its ends
    N_.lathe([(.22, 52.1), (.22, 55.15), (.34, 55.2), (.34, 55.45), (0, 55.45)], CT, 0, 23.4, 'y', 16, 'grey'); q = [(CT+1.45, 21.95), (CT+1.45, 24.85), (CT-1.45, 24.85), (CT-1.45, 21.95)]; slab(N_, q, 53.65, .16, False); rail(N_, q+q[:1], 53.65, h=.9, every=.7); N_.box(1.5, .85, 1.7, CT, 52.5, 26.0, .05, 'grey')
    with N_.at(T(CT, 56.55, 23.5) @ RY(2.38)):
        for y0_, y1_, d0, d1, m in ((-.85, .0, .15, .75, 'grey'), (0, 1.1, .75, .45, 'smooth')): solid(N_, [(-2.75, y0_, -d0), (2.75, y0_, -d0), (2.75, y0_, d0), (-2.75, y0_, d0), (-2.75, y1_, -d1), (2.75, y1_, -d1), (2.75, y1_, d1), (-2.75, y1_, d1)], BOX, m)
        for s in S2: o = [(0, -1.15), (-.62, -.05), (-.42, 1.35), (.42, 1.35), (.62, -.05)]; xb, xt = s*3.0, s*2.68; e = lambda y: s*(3.3 if abs(y+.05) < .1 else 2.85); a = [(e(y)-.12*s, y, z) for z, y in o]; b = [(e(y)+.12*s, y, z) for z, y in o]; c = [(s*2.7, y, z) for z, y in o]; solid(N_, c+b, [(0, 1, 2, 3, 4), (5, 6, 7, 8, 9)]+[(i, (i+1) % 5, 5+(i+1) % 5, 5+i) for i in range(5)], 'smooth')
        N_.box(1.7, .5, .9, 0, -.95, 0, .05, 'grey')
    # the pole mast: two platforms, a disc, three bars of aerials turned up at their ends
    M = P('Pole_Mast'); M.crease = 30; out.append(M); zm = 33.5; M.lathe([(.6, 52.05), (.6, 52.2), (.44, 52.3), (.42, 63.6), (.2, 63.75), (.19, 70.6), (.12, 70.7), (.42, 71.15), (.1, 71.65), (0, 71.7)], CT, 0, zm, 'y', 20, 'grey'); M.lathe([(.43, 61.0), (.76, 61.06), (.76, 61.16), (.43, 61.22)], CT, 0, zm, 'y', 28, 'dark')
    q = [(CT+2.1, zm-2.6), (CT+2.1, zm+2.6), (CT-2.1, zm+2.6), (CT-2.1, zm-2.6)]; slab(M, q, 63.75, .2, False); rail(M, q+q[:1], 63.75, h=.95, every=.65, wires=3); [M.rod((CT+a*.4, 62.7, zm), (CT+a*1.7, 63.6, zm+b*1.9), .05, 6, 'grey') for a in S2 for b in S2]; ring_(M, CT, 68.5, zm, 1.5)
    for y in (66.4, 59.9, 57.6):
        for s in S2: M.tube([(CT, y, zm), (CT+s*2.12, y, zm), (CT+s*2.12, y+.5, zm)], .055, 6, 'grey'); M.lathe([(0, 0), (.14, .12), (.17, .26), (0, .5)], CT+s*2.12, y+.42, zm, 'y', 12, 'grey')
    # the great radome aft, on a house whose corners are cut away to carry it round
    D_ = P('After_Radome'); D_.crease = 18; out.append(D_); a0, a1, b0, b1 = -14.35, -21.6, 24.1, 30.35; loft(D_, [(a0, b0), (a0, b1), (a1, b1), (a1, b0)], U1, [(-14.8, 24.4), (-14.8, 29.95), (-21.05, 29.95), (-21.05, 24.4)], 37.72, 'grey', None, False)
    lo = [(-14.8, 24.4), (-14.8, 29.95), (-21.05, 29.95), (-21.05, 24.4)]; cx, cz, r = -17.95, 27.2, 2.72; oc = [(cx+r*math.cos(a), cz+r*math.sin(a)) for a in [-3*pi/8+pi/4*i for i in range(8)]]; V = [(x, 37.72, z) for x, z in lo]+[(x, 39.72, z) for x, z in oc]
    solid(D_, V, [(i, 4+2*i, 4+(2*i+7) % 8) for i in range(4)]+[(i, (i+1) % 4, 4+(2*i+1) % 8, 4+2*i) for i in range(4)]+[tuple(range(4, 12))], 'grey')
    r = 2.97; D_.lathe([(2.33, 39.68), (2.33, 39.9)]+[(lerp(2.33, r, math.sin(pi/2*i/8)), lerp(39.9, 42.15, i/8)) for i in range(1, 9)]+[(r*math.cos(a), 42.15+2.6*math.sin(a)) for a in [pi/2*i/16 for i in range(1, 16)]]+[(0, 44.75)], cx, 0, cz, 'y', 48, 'smooth')
    for x, z, tx, ty, tz in ((-17.55, 54.0, -17.1, 39.6, 55.5), (-16.6, 53.4, -15.7, 39.6, 54.4), (-20.6, 50.5, -18.3, 39.65, 51.2)): A.tube([(x, U1, z), (tx, ty, tz)], .025, 4, 'rail'); A.lathe([(.07, 0), (.07, .3), (0, .32)], x, U1, z, 'y', 8, 'grey')
    crane(out)


def crane(out):
    "the crane at her island's after corner: a broad post with a railed walk round it, a flat cranked jib laid forward along her side, its hook"
    K = P('Crane'); K.crease = 26; out.append(K); x, z = -22.0, 13.75; K.lathe([(1.78, FD-.05), (1.78, 25.0), (0, 25.0)], x, 0, z, 'y', 44, 'grey'); [K.ring(1.79, .03, x, y, z, 'y', 44, 5, 'grey') for y in (19.8, 20.9, 21.9)]
    K.lathe([(1.7, 22.5), (2.62, 22.7), (2.62, 22.88), (1.7, 22.88)], x, 0, z, 'y', 44, 'deck'); rail(K, [(x+2.55*math.sin(2*pi*i/22), z+2.55*math.cos(2*pi*i/22)) for i in range(23)], 22.88, h=.95, every=.6)
    # the jib's plan at its head, its crank and its tip; each with a proud band along its edges
    J = [((-22.5, 11.0), (-20.0, 11.9), 25.0, 26.25), ((-24.0, 13.6), (-20.0, 15.2), 25.0, 26.4), ((-25.1, 16.9), (-22.0, 17.6), 25.35, 26.6), ((-27.4, 26.0), (-26.3, 26.3), 25.55, 26.6)]
    R = [[(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1])] for a, b, y0, y1 in J]
    for a, b in zip(R, R[1:]): solid(K, a+b, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'grey')
    for i, o in ((0, 1), (1, 1), (2, -1), (3, -1)):
        for a, b in zip(R, R[1:]): K.beam((a[i][0], a[i][1]+o*.05, a[i][2]), (b[i][0], b[i][1]+o*.05, b[i][2]), .12, .2, 'dark')
    K.box(.9, .9, .9, -26.9, 25.35, 26.0, .05, 'dark'); K.tube([(-26.95, 25.0, 26.0), (-26.95, 22.6, 26.0)], .05, 6, 'dark'); K.lathe([(.1, 0), (.2, -.3), (.2, -.7), (.06, -.95), (0, -.95)], -26.95, 22.9, 26.0, 'y', 14, 'dark'); K.tube([(-26.95, 22.0, 26), (-26.95, 21.4, 26.0), (-26.95, 21.2, 25.75), (-26.95, 21.3, 25.45), (-26.95, 21.6, 25.4)], .08, 7, 'dark')
