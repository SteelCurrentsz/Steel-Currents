"""Steel Currents: Naval Battles. What stands over the Graf Zeppelin's flight deck and along its edge: her island with its conning
house, ball directors, tower and funnel, the walk under her deck's edge with its gun bays, her masts, boats, screens and crane, the
frame before her deck's fore end. Every place was measured in the owner's five pictures (see grafzeppelin.py)."""
import grafzeppelin as G
from grafzeppelin import *
from hipper_up import launch_
from panzer_up import barge_top

CXF, HW = -11.5, 2.02                                                                  # the middle of her funnel, half its breadth
smooth = lambda t: (lambda q: q*q*(3-2*q))(max(0, min(1, t)))
def skin(p, rows, mat='grey', both=True, closed=False):
    """Plating through rows of points; seen from either side if `both`."""
    m = len(rows[0]); V = [q for r in rows for q in r]; K = [(i*m+j, i*m+(j+1) % m, (i+1)*m+(j+1) % m, (i+1)*m+j) for i in range(len(rows)-1) for j in range(m if closed else m-1)]
    p.add(V, K, mat); p.add(V, [k[::-1] for k in K], mat) if both else None
def rails(p, pts, y, **k): lines_on(p, pts, y, **{'every': 1.5, 'h': .95, **k})
def lattice(p, a, b, h, r=.045, n=8, up=(0, -1, 0)):
    """A yard made of two bars and the rungs between them, its second bar `h` below (or along `up`)."""
    A, B, U = Vector(a), Vector(b), Vector(up)*h; p.rod(a, b, r*1.5, 8, 'grey'); p.rod(tuple(A+U), tuple(B+U), r, 7, 'grey')
    for i in range(n+1): q = A+(B-A)*(i/n); p.rod(tuple(q), tuple(q+U), r*.8, 6, 'grey')
def jar(p, x, y, z, r=.42, h=1.75): p.lathe([(r*.86, 0), (r, .08), (r, h-.1), (r*.86, h), (0, h+.02)], x, y, z, 'y', 22, 'grey'); p.ring(r+.005, .025, x, y+h*.5, z, 'y', 22, 4, 'grey')
def stanch_post(p, a, b, r=.08): p.rod(a, b, r, 8, 'grey')


# ---- the long base her island stands on -------------------------------------------------------------------------------------------------------------
BULW = table([(ISF-31, 16.0), (39.9, 16.0), (40.0, 18.0), (43.2, 18.0), (46.4, 17.05), (52, 17.15), (59.4, 17.65)])   # the head of the wall to her deck
FLARE = lambda z: .85*smooth((z-44)/15)
FA_, FF_ = 14.45, 28.0                                                                  # her funnel's two ends
def base(out):
    A = P('Island'); A.crease = 28; out.append(A); v = FD-.02
    # the shelf to starboard that carries her 10.5 cm and her island out over her side
    zz = run_(85.6, -20.2, 1.7); xo = lambda z: lerp(E(z)-.02, 16.35, smooth(min((85.6-z)/6.4, (z+20.2)/2.4)))
    for a, b in zip(zz, zz[1:]): A.prism([(-E(a)+.05, a), (-xo(a), a), (-xo(b), b), (-E(b)+.05, b)], FD-.02, FD+.03, 'deck')
    f = lambda z: W(max(PA, min(PF, z)), 11.2); V = [(-(xo(z) if j == 0 else f(z)), FD+.03 if j == 0 else 11.2, z) for z in zz for j in (0, 1)]; V += [(-xo(z), FD-.55, z) for z in zz]; n = len(zz)
    A.add(V, [q for i in range(n-1) for q in ((2*i, 2*i+2, 2*n+i+1, 2*n+i), (2*n+i, 2*n+i+1, 2*i+3, 2*i+1))], 'grey')
    for d, r in ((0, .06), (.55, .04)): A.tube([(-xo(z)-.02, FD-d, z) for z in zz], r, 6, 'grey')
    for z in run_(82, -17, 3.3): A.front([(-f(z)+.02, 11.2), (-xo(z)+.05, FD-.55), (-xo(z)+.05, FD-.2), (-f(z)+.02, FD-.2)][::-1], .06, z, mat='grey')
    rails(A, [(-xo(z)+.08, z) for z in run_(83.4, 60.6, 2.2)], FD+.03); rails(A, [(-xo(z)+.08, z) for z in (-13.6, -16, -18.2, -19.8)], FD+.03)
    # the wall to her deck, leaning out as it runs forward; round her fore end and down her outer side
    def top(z): return max(D1, BULW(z))
    zs = run_(31.3, ISF, .8); R_ = []
    for k in range(7): t = k/6; R_.append([(XI+FLARE(z)*t**1.3, lerp(v, top(z), t), z) for z in zs])
    c0 = [(XI, ISF), (XI-1.1, ISF+.16), (-13.2, ISF+.34), (-15.5, ISF+.2), (-16.1, ISF-.5), (-16.25, ISF-2.4)]; F_ = []
    for k in range(7): t = k/6; e = .85*t**1.3; F_.append([(x+(e if i == 0 else 0 if i < 4 else -.25*t), lerp(v, top(ISF) if i < 5 else 17.5, t), z+(e*.85 if i < 5 else e*.3)) for i, (x, z) in enumerate(c0)])
    for a_, b_ in zip(F_, R_): a_[0] = b_[-1]
    for rows in (R_, F_):
        m = len(rows[0]); K = [(i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1) for i in range(6) for j in range(m-1)]
        if rows is R_: K = [k[::-1] for k in K]
        A.add([q for r in rows for q in r], K, 'grey'); A.add([(x-.07 if rows is R_ else x, y, z if rows is R_ else z-.07) for r in rows for x, y, z in r], [k[::-1] for k in K], 'grey'); A.tube(rows[-1], .07, 7, 'grey')
    zo = run_(ISF-2.4, ISA, 2.2); ho = lambda z: 17.5 if z > 46 else lerp(D1, 17.5, smooth((z-43.5)/2.5)) if z > ISA+13.9 else D2 if z > -6.9 else D3
    A.wall([(-16.25, z) for z in zo], lambda x, z: v, lambda x, z: ho(z), .07, 'grey'); A.tube([(-16.25, ho(z), z) for z in zo], .05, 6, 'grey')
    for z in run_(ISF-2, 41, 1.5): A.beam((XI+FLARE(z)-.3, D1, z), (XI+FLARE(z)-.1, top(z)-.06, z), .05, .16, 'grey')
    # three blocks: forward, under her funnel, aft; the two ways through between them; her decks laid over
    A.front([(XI, v), (XI, D1), (-16.2, D1), (-16.2, v)][::-1], .07, 31.3, mat='grey')
    for z0, z1, y in ((1.0, 12.9, D1), (-6.9, 1.0, D2), (-13.1, -6.9, D3)):
        A.wall([(XI, z0), (XI, z1)], v, y, .07, 'grey'); A.front([(XI, v), (XI, y), (-16.2, y), (-16.2, v)], .07, z0, mat='grey')
    A.front([(XI, v), (XI, D1), (-16.2, D1), (-16.2, v)][::-1], .07, 12.9, mat='grey')
    A.prism([(XI+.02, 1.0), (XI+.02, 30.9), (XI+.02, ISF-.1), (-13.2, ISF+.25), (-16.1, ISF-.6), (-16.2, 1.0)], D1-.1, D1, 'grey', top=False); A.prism([(XI, 1.0), (XI, ISF-.1), (-13.2, ISF+.2), (-16.1, ISF-.6), (-16.2, 1.0)], D1-.01, D1+.002, 'wood', bottom=False)
    for z0, z1, y in ((-6.9, 1.0, D2), (-13.1, -6.9, D3)): A.prism([(XI, z0), (XI, z1), (-16.2, z1), (-16.2, z0)], y-.01, y+.002, 'wood', bottom=False); A.tube([(XI+.02, y, z1), (XI+.02, y, z0), (-16.2, y, z0)], .05, 6, 'grey')
    A.tube([(XI+.02, D1-.02, 40.0), (XI+.02, D1-.02, 1.0)], .055, 6, 'grey'); A.beam((XI+.03, D1-.16, 31.3), (XI+.03, D1-.16, 12.9), .09, .3, 'grey')
    # her funnel's foot: its plate runs down to the deck and spreads at either end
    for sg, x in ((1, XI+.06), (-1, -16.1)):
        q = [(29.15, v), (27.35, D1-.3), (FA_+.4, D1-.3), (12.6+.6, v)]; V = [(x+(.28 if v_ < 14 else 0)*sg, v_, z) for z, v_ in q]; A.add(V, [(0, 1, 2, 3) if sg < 0 else (3, 2, 1, 0)], 'grey')
    for z0, z1 in ((29.15, 27.35), (13.2, FA_+.4)): d = 1 if z0 > 20 else -1; V = [(XI+.34, v, z0), (-16.38, v, z0), (-16.1, D1-.3, z1), (XI+.06, D1-.3, z1)]; A.add(V, [(0, 1, 2, 3) if d < 0 else (3, 2, 1, 0)], 'grey')
    A.stairs((-12.2, FD+.03, 29.5), (-12.2, D1, 30.9), .75); A.stairs((-14.6, FD+.03, 29.5), (-14.6, D1, 30.9), .7)
    # on the wall to her deck: lights, doors, ladders, reels, pipes
    X = lambda z, y: XI+FLARE(z)*max(0, (y-v)/(top(z)-v))**1.3 if z > 31 else XI
    for z in (52.3, 45.9, 43.0, 41.3, 40.3, 36.2, 33.3, 9.9, 2.3, -3.4, -5.0): A.port(X(z, 14.55)+.01, 14.55, z, 'x+', .17)
    for z in (49.6, 39.2, 37.5, 8.3, -1.6): A.push(T(X(z, 14)+.0, v+.1, z) @ RY(pi/2)); A.door(0, .05, .03, 'z+', .78, 1.75); A.pop()
    for z, y in ((40.9, D1), (30.0, D1), (-2.2, D2), (-9.9, D3)): A.rungs(XI, FD+.2, y, z, 'x+', .42, .33, .14)
    for z in (35.2, 6.1): A.push(T(XI+.22, FD+.75, z) @ RY(pi/2)); A.lathe([(.55, -.16), (.55, -.1), (.34, -.08), (.34, .08), (.55, .1), (.55, .16)], 0, 0, 0, 'z', 26, 'brass'); A.cube(.9, .07, .3, 0, -.6, 0, 'grey'); A.pop()
    for z in (55.6, 32.6, 3.6, -6.2): A.loft([[(XI+.02+a*k, FD+h, z+b*k) for a, b in ((0, -.3), (.34, -.22), (.34, .22), (0, .3))] for h, k in ((.25, 1), (.95, 1), (1.15, .6))], 'grey')
    for z in (44.2, 8.2): A.tube([(XI+.1+FLARE(z)*.3, FD+.05, z), (XI+.1+FLARE(z)*.6, 15.7, z)], .05, 6, 'grey')
    for z in (ISF+.15,): [A.lathe([(.34, 0), (.34, 1.5), (.25, 1.7), (0, 1.72)], x, FD+.1, z+.75, 'y', 18, 'grey') for x in (-9.5, -10.4)]
    # its rails
    rails(A, [(XI-.05, z) for z in run_(39.6, 29.4, 2.0)], D1); rails(A, [(XI-.05, 13.2), (XI-.05, 7.8)], D1); rails(A, [(-16.15, z) for z in run_(43.0, 1.2, 2.2)], D1)
    rails(A, [(XI-.05, .7), (XI-.05, -1.2)], D2); rails(A, [(XI-.05, -3.1), (XI-.05, -6.7), (-16.1, -6.7), (-16.1, .8)], D2); rails(A, [(XI-.05, -7.2), (XI-.05, -12.9), (-16.1, -12.9), (-16.1, -7.2)], D3)
    for x, z, y in ((XI-.75, -6.2, D2), (-15.6, -6.2, D2), (XI-.75, -7.6, D3), (XI-.75, -12.3, D3), (-15.6, -12.3, D3)): jar(A, x, y, z)
    jar(A, XI+.35, FD, -13.6, .45, 2.0)
    for x, z, y in ((-13, -2.7, D2), (-13, -9.8, D3), (-13, -16.4, FD+.01), (-13, 78.0, FD+.01), (-13, 69.6, FD+.01), (-13, 62.3, A3-.01)): A.lathe([(2.0, 0), (2.0, .05), (1.9, .08), (0, .08)], x, y-.06, z, 'y', 48, 'grey'); A.bolts(28, 1.95, x, y, z, r=.024)
    # the stand before her: cut off at the corners, a jar at each
    o = [(-9.9, 59.6), (-9.9, 65.2), (-10.9, 66.3), (-15.3, 66.3), (-16.2, 65.2), (-16.2, 59.6)]; A.prism(o, v, A3-.02, 'grey', bottom=False, top=False); A.prism(o, A3-.03, A3-.018, 'wood', bottom=False); A.tube([(x, A3-.02, z) for x, z in o], .05, 6, 'grey', closed=True); footband(A, o, FD)
    rails(A, [(-9.95, 59.8), (-9.95, 65.1), (-10.95, 66.2), (-15.2, 66.2), (-16.15, 65.1), (-16.15, 59.8)], A3-.02); [jar(A, x, FD, z, .46, 1.9) for x, z in ((-9.75, 66.3), (-10.5, 67.0), (-16.0, 66.4))]; A.rungs(-9.9, FD+.1, A3, 61.0, 'x+', .42, .33, .14)
    for x, z in ((-15.7, 73.8), (-15.7, 82.2)): ready_box(A, x, FD+.02, z, 1.1, .9, .5, pi/2)


# ---- her conning house, the big rangefinder on its after end, the mast before it -------------------------------------------------------------------------
CH = [(-11.15, 47.6), (-11.15, 56.4), (-11.8, 57.15), (-14.2, 57.15), (-14.85, 56.4), (-14.85, 47.6)]
RH = [(-10.95, 44.9), (-10.95, 48.3), (-15.0, 48.3), (-15.0, 40.6), (-12.75, 40.6), (-12.75, 44.9)]
def bridge(out):
    B = P('Conning_House'); B.crease = 24; out.append(B); y1 = 18.55
    def walls(o, y0, y, batter=.05): B.loft([[(x, y0-.01, z) for x, z in o], [(x, y-.16, z) for x, z in outset(o, -batter, True)]], 'grey', caps=False); B.tube([(x, y0+.05, z) for x, z in outset(o, .01, True)], .04, 5, 'grey', closed=True)
    walls(CH, D1, y1); r = outset(CH, .2, True); B.prism(r, y1-.2, y1-.06, 'grey', top=False); B.prism(outset(CH, .1, True), y1-.06, y1, 'slate', bottom=False); B.tube([(x, y1-.13, z) for x, z in r], .06, 6, 'grey', closed=True)
    # its slits, in pairs along either side and across its face, each with its frame
    def slit(a, b, t, y, w=.62, h=.17):
        x, z, q = wallspot(a, b, t)
        with B.at(T(x, y, z) @ RY(q)): B.box(w+.12, h+.12, .05, 0, 0, .0, .015, 'grey'); B.cube(w, h, .03, 0, 0, .03, 'glass'); B.cube(w+.16, .035, .13, 0, h*.5+.08, .06, 'grey')
    for t in (.06, .15, .28, .37, .46, .56, .65, .84, .93): slit(CH[0], CH[1], t, D1+1.62); slit(CH[4], CH[5], t, D1+1.62)
    for a, b, ts in ((CH[1], CH[2], (.5,)), (CH[2], CH[3], (.14, .38, .62, .86)), (CH[3], CH[4], (.5,))): [slit(a, b, t, D1+1.62, .56) for t in ts]
    for a, b, s in ((CH[0], CH[1], 1), (CH[4], CH[5], -1)):
        for t in ((.2, .74) if s > 0 else (.26, .8)): x, z, q = wallspot(a, b, t); B.push(T(x, D1+.08, z) @ RY(q)); B.door(0, .05, .03, 'z+', .72, 1.7); B.pop()
        for t in (.32, .5, .88): x, z, q = wallspot(a, b, t); B.push(T(x, D1+1.0, z) @ RY(q)); B.box(.34, .3, .2, 0, 0, .1, .03, 'grey'); B.lathe([(.12, 0), (.15, .1), (0, .12)], 0, .02, .2, 'z', 12, 'glass'); B.pop()
    B.rungs(-11.15, D1+.2, y1, 51.4, 'x+', .42, .33, .13); rails(B, [(-11.3, 48.6), (-11.3, 56.2), (-12.0, 56.9), (-14.0, 56.9), (-14.7, 56.2), (-14.7, 48.6)], y1); hatch(B, -13.6, y1, 50.0, .8, .9); mushroom(B, -12.0, y1, 49.6, .2, .5)
    for x, z in ((-12.1, 54.2), (-13.9, 54.2)): target_post(B, x, y1, z, 0)
    pelorus(B, -13, y1, 55.8)
    # the rangefinder's house, its skylights, the instrument itself: a long tube turning on its drum
    y2 = 19.05; walls(RH, D1, y2); B.prism(outset(RH, .1, True), y2-.17, y2-.05, 'grey', top=False); B.prism(outset(RH, .06, True), y2-.05, y2, 'slate', bottom=False); B.tube([(x, y2-.1, z) for x, z in outset(RH, .1, True)], .05, 6, 'grey', closed=True)
    for t in (.3, .7): slit(RH[0], RH[1], t, D1+2.2); slit(RH[2], RH[3], t, D1+2.2)
    for z, h in ((43.6, .8), (41.7, .65)): B.box(1.7, h, 1.1, -13.9, y2+h/2, z, .06, 'grey'); B.cube(1.2, .05, .7, -13.9, y2+h+.02, z, 'slate')
    for z in (43.3, 41.6): B.push(T(-12.75, D1+.08, z) @ RY(pi/2)); B.door(0, .05, .03, 'z+', .7, 1.7) if z > 43 else B.box(.9, .5, .12, 0, 1.6, .05, .03, 'grey'); B.pop()
    x, z = -12.7, 47.0
    B.lathe([(.98, 0), (.98, .1), (.78, .16), (.72, .46), (.82, .52), (.82, .6), (0, .6)], x, y2, z, 'y', 40, 'grey'); B.bolts(18, .9, x, y2+.1, z, r=.025)
    with B.at(T(x, y2+1.0, z) @ RY(.02)):
        for q in (-1, 1): B.lathe([(.42, 0), (.42, 1.0), (.34, 1.05), (.34, 2.75), (.43, 2.8), (.43, 3.4), (.36, 3.46), (0, 3.46)], 0, 0, 0, 'x' if q > 0 else '-x', 28, 'grey'); B.box(.3, .34, .1, q*3.1, 0, .41, .03, 'grey'); B.cube(.2, .22, .02, q*3.1, 0, .47, 'glass'); [B.ring(.345, .03, q*e, 0, 0, 'x', 28, 5, 'grey') for e in (1.5, 2.2)]
        B.box(1.1, .5, .9, 0, -.1, -.1, .08, 'grey'); [B.lathe([(.13, 0), (.13, .22), (.09, .3), (0, .3)], q*.3, .36, 0, 'y', 14, 'grey') for q in (-1, 1)]
    # the gun on her island stands in the head of the wall here; her boxes beside it
    B.lathe([(1.25, 0), (1.25, .05), (0, .05)], -11.55, D1, 43.3, 'y', 32, 'grey'); ready_box(B, -12.3, D1, 41.2, .8, .7, .4, pi/2)
    for x, z in ((-10.5, 54.4), (-10.5, 51.2), (-15.5, 54.0), (-15.5, 50.0)): lookout(B, x, D1, z, pi/2 if x > -12 else -pi/2)
    for x, z in ((-10.2, 57.9), (-15.2, 57.9), (-12.4, 58.3)): target_post(B, x, D1, z, 0)
    duckboard(B, -13.3, D1, 58.0, 3.4, .7); lamp_(B, -15.5, D1+.05, 56.6, -1.2)
    # the mast
    M_ = P('Foremast'); out.append(M_); x, z = -12.3, 57.75
    M_.lathe([(.42, 0), (.42, .12), (.33, .2), (.3, 12), (.25, 20.6), (.33, 20.7), (.33, 21.2), (0, 21.25)], x, D1, z, 'y', 22, 'grey'); M_.lathe([(.075, 0), (.05, 3.3), (.1, 3.34), (.1, 3.42), (0, 3.44)], x+.1, 36.7, z-.25, 'y', 9, 'grey'); M_.beam((x, 36.8, z), (x+.1, 36.8, z-.25), .1, .1, 'grey')
    M_.rungs(x, D1+.3, 36.6, z-.28, 'z-', .36, .36, .12); [M_.tube([(x+e, D1+.3, z-.42), (x+e, 36.4, z-.42)], .02, 4, 'rail') for e in (-.2, .2)]
    lattice(M_, (-8.9, 33.5, z+.25), (-21.2, 33.5, z+.25), .75, .05, 9); [M_.rod((x, v, z+.1), (e, 33.1, z+.25), .045, 6, 'grey') for e, v in ((-9.9, 30.6), (-15.6, 30.6))]; [M_.rod((x, 36.6, z), (e, 33.5, z+.25), .015, 4, 'rail') for e in (-9.0, -21.0)]; M_.box(.4, .9, .35, x+.05, 34.5, z+.45, .06, 'grey')
    lattice(M_, (x, 33.4, z+.2), (x, 33.4, z+3.0), .5, .035, 4)
    for v, e, r, h in ((25.7, 3.0, 1.15, .95), (23.95, 2.35, .8, .85)):                         # two stages before it, their rails
        o = [(x+.34, z-.2), (x+r*.8, z+e-r), *[(x+r*math.cos(t), z+e-.4+r*math.sin(t)) for t in [pi*i/12 for i in range(13)]], (x-r*.8, z+e-r), (x-.34, z-.2)]; B_ = [(q, v-.1-.32*max(0, 1-(w-z)/e), w) for q, w in o]
        M_.loft([B_, [(q, v, w) for q, w in o]], 'grey'); M_.tube([(q, v, w) for q, w in o], .05, 6, 'grey', closed=True); rails(M_, o[1:-1], v, h=h, every=1.0)
    M_.rod((x, 22.6, z), (x, 23.8, z+1.9), .07, 7, 'grey'); M_.lathe([(.09, 0), (.1, 1.0), (.2, 1.35), (.38, 1.75), (.35, 1.77), (0, 1.3)], x, 23.15, z+.7, 'z', 20, 'grey'); M_.beam((x, 23.2, z), (x, 23.2, z+.9), .1, .12, 'grey')    # her siren
    M_.lathe([(.3, 0), (.3, .3), (.17, .5), (.13, 3.0), (.09, 7.3), (0, 7.35)], x-.35, 25.7, z+2.5, 'y', 16, 'grey')
    for v, w, h in ((28.2, 4.5, 2.1), (30.95, 4.3, 2.2)): mattress(M_, x-.35, v, z+2.75, w, h, .45)
    for v in (19.5, 21.4): M_.beam((x, v, z), (x+.5, v, z+.2), .07, .07, 'grey'); M_.lathe([(.13, 0), (.13, .3), (0, .34)], x+.5, v, z+.2, 'y', 12, 'glass')


# ---- her four ball directors, two with their dishes; the houses between -------------------------------------------------------------------------------------
BALLS = ((39.85, 21.35, 0, 1), (34.75, 22.8, 0, 0), (10.35, 20.65, pi, 0), (4.85, 19.45, pi, 1))
def ball(A, x, c, z, yaw, dish, R=2.05):
    with A.at(T(x, 0, z) @ RY(yaw)):
        h = c-D1; A.lathe([(1.62, 0), (1.62, .12), (1.5, .2), (1.44, h-2.6), (1.5, h-2.1), (1.72, h-1.62), (1.78, h-1.35), (1.78, h-1.1)], 0, D1, 0, 'y', 48, 'grey'); A.ring(1.47, .02, 0, D1+1.6, 0, 'y', 48, 4, 'grey')
        A.lathe([(R*math.cos(a), R*math.sin(a)) for a in [lerp(-.62, pi/2, i/26) for i in range(27)]], 0, c, 0, 'y', 56, 'grey'); b = -.62; A.lathe([(R*math.cos(b)+.07, R*math.sin(b)-.07), (R*math.cos(b)+.1, R*math.sin(b)+.05), (R*math.cos(b)-.02, R*math.sin(b)+.12)], 0, c, 0, 'y', 56, 'grey')
        for a in (.5, 1.75, 2.9, -.5, -1.75, -2.9): A.tube([((R+.004)*math.cos(t)*math.sin(a), c+(R+.004)*math.sin(t), (R+.004)*math.cos(t)*math.cos(a)) for t in [lerp(-.5, .55, i/8) for i in range(9)]], .013, 4, 'grey')
        A.tube([((R+.004)*math.cos(.55)*math.sin(a), c+(R+.004)*math.sin(.55), (R+.004)*math.cos(.55)*math.cos(a)) for a in [2*pi*i/40 for i in range(40)]], .012, 4, 'grey', closed=True)
        for q in (-1, 1):                                                                      # the rangefinder's two ends stand out of it, high on its shoulders
            p_ = Vector((q*1.42, c+1.05, .85)); d = Vector((q*.96, .1, .25)).normalized(); A.tube([tuple(p_), tuple(p_+d*.72)], .25, 18, 'grey'); A.tube([tuple(p_+d*.66), tuple(p_+d*.8)], .29, 18, 'grey'); A.tube([tuple(p_+d*.79), tuple(p_+d*.82)], .2, 14, 'glass')
        for x_, z_, r, h_ in ((.3, .35, .16, .55), (-.55, -.3, .26, .22), (.5, -.75, .2, .2)): y = math.sqrt(R*R-x_*x_-z_*z_); A.lathe([(r*1.2, -.1), (r*1.2, .05), (r, .1), (r*.9, h_), (0, h_+.04)], x_, c+y, z_, 'y', 14, 'grey')
        V = [((R+.02)*math.cos(t)*math.sin(a), c+(R+.02)*math.sin(t), (R+.02)*math.cos(t)*math.cos(a)) for t in (.12, .4, .7, .95) for a in (-.16, 0, .16)]; A.add(V, [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3) for i in range(3) for j in range(2)], 'dark')
        for a in (.16, -.16): A.tube([((R+.03)*math.cos(t)*math.sin(a), c+(R+.03)*math.sin(t), (R+.03)*math.cos(t)*math.cos(a)) for t in (.1, .4, .7, .97)], .035, 5, 'grey')
        if dish:
            for q in (-.34, .34): A.beam((q, c+.15, 1.75), (q, c+.3, 2.75), .16, .34, 'grey')
            A.box(.95, .8, .5, 0, c+.3, 2.15, .08, 'grey'); A.lathe([(.16, 0), (.2, .25), (.2, .7)], 0, c+.35, 2.35, 'z', 16, 'grey'); [A.lathe([(.16, -.3), (.16, .3)], q*.5, c+.0, 2.4, 'x', 14, 'grey') for q in (-1, 1)]
            f = [(1.55*t, 3.05+.62*t*t) for t in [i/9 for i in range(10)]]; A.lathe([(r, d) for r, d in f]+[(1.57, 3.7), (1.52, 3.7)]+[(r*.97, d+.05) for r, d in reversed(f)], 0, c+.38, 0, 'z', 44, 'grey'); A.rod((0, c+.38, 3.1), (0, c+.38, 3.95), .05, 8, 'grey'); A.lathe([(.11, 0), (.11, .14), (0, .16)], 0, c+.38, 3.9, 'z', 12, 'grey')
            for a in (.79, 2.36, -.79, -2.36): A.rod((.18*math.sin(a), c+.38+.18*math.cos(a), 2.6), (1.05*math.sin(a), c+.38+1.05*math.cos(a), 3.3), .035, 6, 'grey')


def directors(out):
    A = P('Directors'); A.crease = 32; out.append(A); X = -11.1
    for z, c, yaw, dish in BALLS: ball(A, X, c, z, yaw, dish)
    for o, y, k in (([(-9.85, 35.9), (-9.85, 38.6), (-13.2, 38.6), (-13.2, 35.9)], 18.55, .5), ([(-10.6, 31.9), (-10.6, 33.2), (-14.4, 33.2), (-14.4, 31.9)], 17.9, .35), ([(-10.4, 1.15), (-10.4, 3.4), (-15.2, 3.4), (-15.2, 1.15)], 18.5, .5)):
        A.loft([[(x, D1-.01, z) for x, z in o], [(x, y-.08, z) for x, z in o], [(x, y, z) for x, z in outset(o, -.08, True)]], 'grey'); footband(A, o, D1); A.tube([(x, y-.3, z) for x, z in outset(o, .012, True)], .022, 4, 'grey', closed=True); A.port(o[0][0]+.005, D1+1.45, lerp(o[0][1], o[1][1], .5), 'x+', .17)
    A.lathe([(.95, 0), (.95, 2.1), (.85, 2.35), (0, 2.4)], -10.55, D1, 2.5, 'y', 32, 'grey')
    A.wall([(XI+.0, 1.0), (XI+.0, 7.5)], D1-.05, 17.1, .06, 'grey'); A.front([(XI, D1), (XI, 17.1), (-10.4, 18.4), (-10.4, D1)][::-1], .06, 1.03, mat='grey'); A.tube([(XI, 17.1, 1.0), (XI, 17.1, 7.5), (XI, D1, 7.5)], .045, 6, 'grey')      # the high wall by the after one
    A.loft([[(x*k-11.0, D1+v, 7.75+z*k) for x, z in ring_of(0, 0, .58, n=24)] for v, k in ((0, 1.15), (.12, 1.1), (1.8, .78), (1.9, .78))], 'grey')                                                                  # a vent between the after two
    for x, z in ((-14.3, 40.0), (-14.3, 35.2), (-14.3, 11.0), (-14.3, 6.2)): A.locker(x, D1, z, 1.5, 1.0, .7, pi/2, 'grey')
    for x, z in ((-15.5, 37.4), (-15.5, 8.4)): cowl(A, x, D1, z, -pi/2, .28, 1.5)
    for k in range(3): raft(A, -15.1, D1+.05+.42*k, 24.6, 1.5, 2.1); raft(A, -15.1, D1+.05+.42*k, 19.6, 1.5, 2.1)


# ---- her tower: one tall tube, the head of steel tubs on it, the two aerials, the lights; her mainmast close abaft it -------------------------------------------
TX, TZ, MZ = -12.5, 30.05, 28.9
def tower(out):
    A = P('Tower'); A.crease = 30; out.append(A); H = P('Tower_Head'); H.crease = 34; out.append(H)
    A.lathe([(1.3, 0), (1.3, .14), (1.03, .24), (.97, 1.4), (.92, 19.3)], TX, D1, TZ, 'y', 48, 'grey'); [A.ring(.965-.0027*(v-16), .02, TX, v, TZ, 'y', 48, 4, 'grey') for v in run_(18.2, 34.4, 2.4)]
    for a, v in ((1.2, 20.9), (1.2, 23.3), (1.2, 27.6), (-1.2, 20.9), (-1.2, 25.4), (-1.2, 28.4)): A.push(T(TX, 0, TZ) @ RY(a)); A.port(0, v, .95, 'z+', .14); A.pop()
    A.push(T(TX, 0, TZ) @ RY(1.9)); A.door(0, D1+.2, .98, 'z+', .66, 1.65); A.pop()
    # the stage of her big light half way up
    x, z, v, r = -14.2, 32.75, 24.5, 1.55; d = Vector((x-TX, 0, z-TZ)).normalized(); e_ = Vector((d.z, 0, -d.x)); a0 = math.atan2(d.z, d.x)
    o = [(TX+e_.x*1.5-d.x*.2, TZ+e_.z*1.5-d.z*.2)]+[(x+r*math.cos(a0+t), z+r*math.sin(a0+t)) for t in [lerp(-pi/2, pi/2, i/20) for i in range(21)]]+[(TX-e_.x*1.5-d.x*.2, TZ-e_.z*1.5-d.z*.2)]; sh = lambda k, y: [(lerp(TX, q, k), y, lerp(TZ, w, k)) for q, w in o]
    A.loft([sh(.45, v-.85), sh(.97, v-.14), sh(1, v-.1), sh(1, v)], 'grey'); A.tube(sh(1, v), .06, 6, 'grey', closed=True); rails(A, [(lerp(x, q, .97), lerp(z, w, .97)) for q, w in o[:1]+o[1:-1:2]+o[-1:]], v, h=.95, every=1.05); LAMPS.append((x, v+.02, z, -1))
    # the throat: a trunk hung on the fore side of the tube, its foot run out forward as an arm; the block over it, broader, its face a shallow round
    def body(v, zb, zf, w, rf, n=14): t0 = math.asin(w/rf); return [(TX+w, v, zb), *[(TX+rf*math.sin(t), v, zf-rf+rf*math.cos(t)) for t in [lerp(t0, -t0, i/n) for i in range(n+1)]], (TX-w, v, zb)]
    H.loft([body(y, z0, z1, w, w*1.02) for y, z0, z1, w in ((30.95, 30.3, 33.0, .9), (31.2, 30.3, 33.2, .98), (32.0, 30.3, 33.45, 1.0), (33.0, 30.2, 33.3, 1.0))], 'grey')
    H.loft([body(32.85, 30.15, 33.55, 1.5, 2.0), body(35.1, 30.15, 33.65, 1.5, 2.0)], 'grey'); [H.tube(body(v, 30.15, 33.56, 1.505, 2.0), .03, 5, 'grey', closed=True) for v in (32.88,)]
    def arm(rows):
        "a trunk tapering to its end, rounded in section"
        H.loft([[(TX+w*c, (y0+y1)/2+(y1-y0)/2*q, z_) for c, q in [(math.copysign(abs(math.cos(t))**.6, math.cos(t)), math.copysign(abs(math.sin(t))**.6, math.sin(t))) for t in [2*pi*i/20 for i in range(20)]]] for z_, w, y0, y1 in rows], 'grey')
    arm(((32.3, .92, 30.95, 31.95), (33.6, .74, 31.15, 31.92), (35.0, .5, 31.38, 31.9), (36.7, .34, 31.5, 31.86))); arm(((29.9, .62, 33.05, 33.75), (28.2, .5, 33.2, 33.78), (26.9, .4, 33.38, 33.8), (25.8, .32, 33.5, 33.8)))
    # the screens on its head: a round tub forward, another aft over the tube, and between them two high curved walls that lean out to a lip, open to the fore one
    def round_tub(zc, r, y0, y1, a): H.lathe([(0, 0), (r, 0), (r+.04, y1-y0-.3), (r+.12, y1-y0-.14), (r+.32, y1-y0), (r+.26, y1-y0+.02), (r+.04, y1-y0-.12), (r-.05, y1-y0-.32), (r-.05, .5), (0, .5)], TX, y0, zc, 'y', 48, 'grey'); H.lathe([(r-.06, .51), (0, .51)], TX, y0, zc, 'y', 36, 'deck')
    round_tub(34.45, 1.28, 34.95, 36.68, 0); round_tub(29.72, .95, 35.15, 36.75, 0)
    f_ = lambda zz: 1.5+.28*math.sin(pi*max(0, min(1, (zz-30.3)/3.9)))                       # how far either wall stands from her middle line
    for q in (-1, 1):
        zz = [lerp(30.35, 33.95, i/14) for i in range(15)]; rows = [[(TX+q*((f_(z_)-(.55*smooth((z_-32.9)/1.1)))+o_), y, lerp(32.1, z_, k)) for z_ in zz] for y, o_, k in ((35.02, -.02, .96), (36.3, 0, 1), (36.85, .03, 1), (37.15, .14, 1.02), (37.38, .36, 1.05))]; m = len(zz)
        K = [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(4) for j in range(m-1)]; K = K if q < 0 else [k[::-1] for k in K]; V = [p for w_ in rows for p in w_]; H.add(V, K, 'grey'); H.add([(x_-q*.08, y, z_) for x_, y, z_ in V], [k[::-1] for k in K], 'grey'); H.tube(rows[-1], .04, 6, 'grey')
        for e in (0, -1): H.tube([w_[e] for w_ in rows], .05, 6, 'grey')
        H.box(.12, .95, .34, TX+q*1.79, 36.35, 31.95, .04, 'grey'); H.port(TX+q*1.72, 36.5, 30.95, 'x+' if q > 0 else 'x-', .1); H.port(TX+q*1.72, 35.8, 30.95, 'x+' if q > 0 else 'x-', .1); [H.beam((TX+q*(f_(z_)-.16), 35.2, z_), (TX+q*(f_(z_)-.02), 37.0, z_), .05, .1, 'grey') for z_ in zz[2:12:3]]
    o = [(TX+a*1.55, z_) for a, z_ in ((1, 30.2), (1, 33.7), (-1, 33.7), (-1, 30.2))]; H.prism(o, 35.02, 35.5, 'grey', top=False); H.prism(o, 35.5, 35.52, 'deck', bottom=False)
    for x_, z_, a_ in ((TX-.55, 34.9, -.4), (TX+.55, 34.9, .4)): target_post(H, x_, 35.46, z_, a_)
    for x_, z_, a_ in ((TX+.95, 32.4, 1.0), (TX-.95, 32.4, -1.0)): target_post(H, x_, 35.52, z_, a_)
    H.lathe([(.34, 0), (.3, .5), (.3, 1.0), (.4, 1.06), (.4, 1.35), (0, 1.4)], TX, 35.5, 33.3, 'y', 20, 'grey'); H.cyl(.16, 1.3, TX, 36.72, 33.3, 'x', 16, .02, 'dark'); target_post(H, TX, 35.66, 29.7, pi); lookout(H, TX+.6, 35.52, 31.1, 1.3); lookout(H, TX-.6, 35.52, 31.1, -1.3)
    H.rungs(TX+.62, 32.0, 33.0, 33.4, 'z+', .36, .33, .12)
    # the two aerials on the ends of its arms: a mattress on a drum, on its post
    for z_, v, yaw in ((36.34, 31.84, .3), (26.3, 33.78, 2.85)):
        H.lathe([(.34, 0), (.34, .12), (.22, .3), (.2, .75), (.3, .85), (.42, .98), (.42, 2.5), (.34, 2.68), (.13, 2.74), (.05, 3.32), (0, 3.34)], TX, v, z_, 'y', 24, 'grey')
        with H.at(T(TX, v+(1.98 if v < 33 else 2.02), z_) @ RY(yaw)):
            for d in (.5, .78): H.tube([(a_*1.45, b_*1.15, d) for a_, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .04, 6, 'grey', closed=True)
            [H.rod((e*1.45, b_*1.15, .5), (e*1.45, b_*1.15, .78), .03, 5, 'grey') for e in (-1, 1) for b_ in (-1, 0, 1)]; [H.beam((e, -1.15, .8), (e, 1.15, .8), .06, .02, 'grey') for e in run_(-1.24, 1.24, .31)]; [H.rod((-1.45, b_, .5), (1.45, b_, .5), .025, 5, 'grey') for b_ in (-.55, 0, .55)]; [H.beam((a_*.2, b_*.8, .1), (a_*.9, b_*.8, .5), .06, .08, 'grey') for a_ in (-1, 1) for b_ in (-1, 1)]
            H.add([(-1.42, -1.12, .77), (1.42, -1.12, .77), (1.42, 1.12, .77), (-1.42, 1.12, .77)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    rails(H, [(TX+.7, 33.7), (TX+.34, 36.0)], 31.9, every=.8); rails(H, [(TX-.7, 33.7), (TX-.34, 36.0)], 31.9, every=.8); rails(H, [(TX+.5, 28.4), (TX+.3, 26.5)], 33.82, every=.8); rails(H, [(TX-.5, 28.4), (TX-.3, 26.5)], 33.82, every=.8)
    # her mainmast
    M_ = P('Mainmast'); out.append(M_); x = TX-.1
    M_.lathe([(.5, 0), (.5, .14), (.38, .22), (.34, 14), (.27, 18.5), (.2, 25), (.17, 33.4), (.23, 33.45), (.23, 33.7), (.06, 33.75), (.04, 36.5), (.08, 36.55), (.08, 36.7), (0, 36.72)], x, D1, MZ, 'y', 22, 'grey'); M_.rungs(x, D1+.3, 47.8, MZ-.3, 'z-', .36, .36, .16); [M_.tube([(x+e, D1+.3, MZ-.48), (x+e, 47.8, MZ-.34)], .022, 4, 'rail') for e in (-.2, .2)]
    [M_.beam((x, v, MZ), (TX, v, TZ-.8), .14, .2, 'grey') for v in (19.5, 23.5, 27.5)]
    lattice(M_, (x, 33.1, MZ-.1), (TX-7.4, 33.1, MZ-.1), .62, .05, 8); M_.tube([(x, 33.1, MZ-.1), (TX+3.7, 33.1, MZ-.1)], .14, 9, 'grey'); M_.rod((TX+3.6, 33.0, MZ-.1), (x, 29.4, MZ), .06, 7, 'grey'); M_.rod((x, 32.6, MZ), (TX+1.9, 31.35, MZ-.05), .05, 7, 'grey'); M_.rod((x, 29.8, MZ), (TX-4.4, 32.5, MZ-.1), .06, 7, 'grey'); [M_.rod((x, 36.5, MZ), (TX+q, 33.1, MZ-.1), .014, 4, 'rail') for q in (3.5, -7.2)]
    M_.tube([(x-2.5, 48.4, MZ), (x+2.4, 48.4, MZ)], .07, 8, 'grey'); [M_.rod((x, 49.4, MZ), (x+q*2.2, 48.45, MZ), .014, 4, 'rail') for q in (-1, 1)]; [M_.lathe([(.14, 0), (.14, .28), (0, .32)], x+q*2.35, 48.45, MZ, 'y', 12, 'grey') for q in (-1, 1)]
    M_.lathe([(.62, 0), (.62, .06), (.1, .1), (.1, .5)], x, 41.3, MZ, 'y', 20, 'grey'); M_.box(.5, 1.0, .45, x, 42.0, MZ+.42, .06, 'grey'); [M_.lathe([(.14, 0), (.14, .3), (0, .34)], x+e, v, MZ+.3, 'y', 12, 'glass') for e, v in ((.0, 38.2), (.0, 39.6), (.0, 46.2))]
    for e in (-6.8, -5.6, -4.4, -3.2, 2.4, 3.4): M_.rod((TX+e, 32.5, MZ-.1), (TX+e*.45, D1+.9, 30.6 if e > 0 else 29.8), .009, 3, 'rail')
    M_.beam((-13.9, D1+.95, 29.9), (-10.6, D1+.95, 29.9), .07, .1, 'grey'); [M_.rod((e, D1, 29.9), (e, D1+.95, 29.9), .05, 6, 'grey') for e in (-13.8, -12.2, -10.7)]


# ---- the stage between her tower and her funnel, and her funnel --------------------------------------------------------------------------------------------
def body_ring(k, y, n=14):
    "her funnel's own section: flat sides, round ends"
    w = HW*k; e = (k-1)*HW; zf, za = FF_+e-w, FA_-e+w; st = [(w*math.cos(t), zf+w*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]+[(-w*math.cos(t), za-w*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]
    q = []
    for i, p in enumerate(st):
        q.append(p)
        if i in (n, 2*n+1): b = st[(i+1) % len(st)]; q += [(p[0], lerp(p[1], b[1], j/7)) for j in range(1, 7)]
    return [(CXF+x, y, z) for x, z in q]


CF = table([(25.2, 27.55), (26.5, 27.15), (27.8, 26.75), (29.2, 25.9), (30.7, 24.75), (31.6, 23.5), (32.2, 22.3), (32.6, 21.3)])        # the cap's fore edge by height
CA = table([(25.2, 15.05), (26.9, 14.95), (28.0, 15.45), (30.65, 18.15), (32.1, 20.1), (32.5, 20.9), (32.6, 21.2)])                                                    # its after one: the lip, then the mouth laid back
CW = table([(25.2, 1.9), (27, 1.85), (28.5, 1.74), (30, 1.5), (31, 1.25), (31.8, 1.1), (32.3, .7), (32.6, .25)])                                      # its half-breadth
def cap_row(y, n=16, m=10, inset=0.0):
    """One level of the cap, from the mouth's port edge round her fore side to its starboard one."""
    w, zf, za = CW(y)-inset, CF(y)-inset, CA(y); s = max(0, min(1, (y-26.9)/2.1)); xm = w*math.sqrt(max(0, 1-(1-s)**2)); d = 1.9*(1-s)**.8; ra = min(3.4*(w/1.9)**.7, zf-za-d-.02); q = []
    a0 = math.acos(max(0, min(1, xm/w))) if w > 0 else 0
    for i in range(6): t = a0*(1-i/6); q.append((w*math.cos(t), za+d*(1-math.sin(t)/max(1e-6, math.sin(a0)) if a0 > 1e-6 else 0)))
    for i in range(m): q.append((w, lerp(za+d, zf-ra, i/m)))
    for i in range(n+1): t = pi/2*i/n; q.append((w*math.cos(t)**.94 if i < n else 0, zf-ra+ra*math.sin(t)))
    return [(CXF+x, y, z) for x, z in q]+[(CXF-x, y, z) for x, z in q[-2::-1]]


def funnel(out):
    A = P('Funnel'); A.crease = 30; out.append(A); C = P('Funnel_Cap'); C.crease = 42; out.append(C)
    A.loft([body_ring(k, y) for k, y in ((1.0, D1-.35), (1.0, D1+.3), (1.0, 20), (1.0, 24.7))], 'grey', caps=False); R = body_ring(1.0, 20); N = len(R)
    for v in run_(D1+1.0, 24.0, 1.32): A.tube(body_ring(1.003, v), .022, 4, 'grey', closed=True)
    for i in range(0, N, 2): x, _, z = R[i]; A.beam((CXF+(x-CXF)*1.002, D1+.3, z), (CXF+(x-CXF)*1.002, 24.4, z), .05, .015, 'grey')
    # the sill the cap sits on, rolled at its edge; the cap
    C.loft([body_ring(1.0, 24.55), body_ring(1.1, 24.5), body_ring(1.14, 24.62), body_ring(1.14, 24.86), body_ring(1.09, 24.98), body_ring(.92, 25.02)], 'slate', caps=False); C.tube(body_ring(1.14, 24.74), .09, 8, 'slate', closed=True)
    ys = [25.0, 25.7, 26.4, 26.9, 27.1, 27.4, 27.8, 28.3, 28.9, 29.5, 30.1, 30.6, 31.05, 31.45, 31.8, 32.1, 32.35, 32.52, 32.6]; rows = [cap_row(y) for y in ys]; m = len(rows[0]); V = [q for r in rows for q in r]
    K = [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(len(rows)-1) for j in range(m-1)]; C.add(V, K, 'slate')
    inner = [cap_row(y, inset=.14) for y in ys[3:]]; Vi = [q for r in inner for q in r]; C.add(Vi, [k[::-1] for k in K if k[3] < len(Vi)], 'dark')
    port, stbd = [r[0] for r in rows[3:]], [r[-1] for r in rows[3:]]; lip = port+stbd[::-1]; C.tube(lip, .055, 8, 'slate', closed=True)
    # down in the mouth: the dark of it, its bars
    dn = lambda q, d: (CXF+(q[0]-CXF)*.96, q[1]-d*.62, q[2]+d*.78); a, b = [dn(q, .9) for q in port], [dn(q, .9) for q in stbd]; n = len(a); C.add(a+b, [(i, i+1, n+i+1, n+i) for i in range(n-1)], 'black'); C.add(a+b, [(i, i+1, n+i+1, n+i)[::-1] for i in range(n-1)], 'black')
    for i in range(2, n-1, 2): C.beam(port[i], stbd[i], .07, .2, 'dark')
    C.tube([(CXF, y, CA(y)) for y in ys[3:]], .05, 6, 'dark'); [C.tube([(CXF+e*min(1, CW(y)/abs(e)*.9) if CW(y) < abs(e)*1.1 else CXF+e, y, CA(y)) for y in ys[4:-3]], .04, 5, 'dark') for e in (-1.1, 1.1)]
    for v in (26.9, 29.0): C.tube([(CXF+(x-CXF)*1.004, y, z+.008) for x, y, z in cap_row(v)], .028, 4, 'slate')
    for s in (1, -1):                                                                          # steam valves' heads and the whistles on the sill, grabs up its fore edge
        for z in (24.9, 23.9, 22.9, 21.9, 26.2): C.lathe([(.12, 0), (.16, .08), (.12, .3), (.17, .36), (.17, .46), (0, .5)], CXF+s*2.13, 24.95, z, 'y', 12, 'grey')
    for y in run_(25.6, 31.6, .95): z = CF(y); C.tube([(CXF-.2, y, z-.05), (CXF-.2, y+.03, z+.16), (CXF+.2, y+.03, z+.16), (CXF+.2, y, z-.05)], .02, 5, 'grey')
    # pipes up its fore end, one with its open head over the sill; rungs; a lamp's stage
    C.lathe([(.42, 0), (.42, 2.0), (.46, 2.02), (.46, 2.12), (.34, 2.12), (.34, 1.6), (0, 1.6)], -10.9, 24.9, 27.5, 'y', 22, 'slate')
    for x, z, r, y1 in ((-10.0, 27.95, .13, 24.6), (-12.9, 28.05, .16, 24.6), (-13.5, 27.7, .1, 26.0), (-11.0, 13.95, .15, 24.6), (-12.6, 14.0, .12, 26.8)): A.tube([(x, D1+.1, z), (x, y1, z)], r, 9, 'grey'); [A.cube(r*2+.14, .07, .2, x, v, z-.06 if z > 20 else z+.06, 'grey') for v in run_(18, y1-1, 2.2)]
    for s in (1, -1): A.rungs(CXF+s*HW, D1+.3, 24.4, 25.3, 'x+' if s > 0 else 'x-', .42, .33, .12); A.rungs(CXF+s*HW, D1+.3, 24.4, 16.8, 'x+' if s > 0 else 'x-', .42, .33, .12) if s < 0 else None
    x, z, v = -9.85, 28.0, 21.3; o = [(-9.2, 26.6)]+[(x+1.0*math.cos(t), z+1.0*math.sin(t)) for t in [lerp(-.5, pi, i/14) for i in range(15)]]; deck_plate(A, o, v, .1, 'grey'); rails(A, o, v, h=.95, every=.9); A.loft([[(q, v-.1, w) for q, w in o], [(lerp(-10.3, q, .3), v-1.1, lerp(27.2, w, .3)) for q, w in o]], 'grey'); G.signal_(A, x+.2, v, z+.3, .7); A.lathe([(.3, -.2), (.3, .2), (0, .24)], x+.2, v+1.3, z+.3, 'z', 16, 'grey')
    # the stage at her funnel's fore foot, one corner on a post: rails, a boom, ladders up to it
    S = P('Signal_Stage'); S.crease = 30; out.append(S); v = 19.05; o = [(-9.0, 26.5), (-8.5, 31.6), (-10.9, 32.2), (-11.2, 31.7), (-11.2, 28.7), (-13.9, 28.7), (-13.9, 31.7), (-14.3, 32.2), (-15.0, 31.6), (-14.6, 26.5)]
    for q in ([(-9.0, 26.5), (-8.5, 31.6), (-10.9, 32.2), (-11.25, 31.6), (-11.25, 28.4), (-11.25, 26.5)], [(-11.25, 26.5), (-11.25, 28.35), (-13.8, 28.35), (-13.8, 26.5)], [(-13.8, 26.5), (-13.8, 31.6), (-14.2, 32.2), (-15.0, 31.6), (-14.6, 26.5)]): deck_plate(S, q, v, .22, 'grey')
    rails(S, [(-9.05, 26.6), (-8.55, 31.55), (-10.9, 32.1)], v, every=1.0, wires=3); rails(S, [(-14.25, 32.1), (-14.95, 31.55), (-14.6, 26.6)], v, every=1.0, wires=3)
    S.rod((-8.9, D1, 31.1), (-8.9, v-.2, 31.1), .11, 10, 'grey'); [S.rod((-8.9, D1+.6, 31.1), (x, v-.2, z), .05, 6, 'grey') for x, z in ((-9.1, 28.4), (-10.8, 31.6))]; [S.rod((-8.9+a, D1, 31.1+b), (-8.9, D1+1.0, 31.1), .05, 6, 'grey') for a, b in ((-.6, .3), (-.5, -.5))]; S.rod((-14.7, D1, 31.1), (-14.7, v-.2, 31.1), .1, 10, 'grey')
    S.tube([(-8.7, v-.02, 31.4), (-8.5, v+.15, 35.6)], .07, 7, 'grey'); S.stairs((-10.4, D1, 32.9), (-10.1, v, 31.9), .6); cable_drum(S, -9.9, v, 30.6, .6, .4, .7); G.signal_(S, -9.2, v, 29.8, pi/2); G.signal_(S, -14.5, v, 29.6, -pi/2); S.box(1.0, 1.0, .6, -10.3, v+.5, 27.95, .04, 'grey')
    # abaft it: a cabin on brackets, its walk; over it the stage of her after light, from which the raked mast goes up
    v = 19.35; o = [(-9.1, 14.9), (-9.1, 11.1), (-13.9, 11.1), (-13.9, 14.9)][::-1]; deck_plate(S, o, v, .12, 'grey'); rails(S, [(-9.15, 14.4), (-9.15, 11.15), (-13.85, 11.15), (-13.85, 14.4)], v, every=1.0); [S.rod((x, v-.15, 11.5), (x, D1+.4, 14.0), .09, 8, 'grey') for x in (-9.8, -13.2)]
    c = [(-9.9, 11.95), (-9.9, 14.4), (-12.9, 14.4), (-12.9, 11.95)]; S.loft([[(x, v, z) for x, z in c], [(x, 21.55, z) for x, z in c], [(x, 21.65, z) for x, z in outset(c, .1, True)], [(x, 21.72, z) for x, z in outset(c, .1, True)]], 'grey'); S.push(T(-9.9, v+.05, 13.3) @ RY(pi/2)); S.door(0, .05, .02, 'z+', .7, 1.7); S.pop(); S.port(-9.895, v+1.4, 12.5, 'x+', .15); S.port(-11.4, v+1.4, 11.94, 'z-', .15)
    v = 23.3; o = [(-9.2, 15.4), (-9.6, 11.4), (-10.6, 9.6), (-11.9, 8.9), (-13.2, 9.6), (-13.9, 11.4), (-13.9, 15.4)]; S.loft([[(x, v-.16-.55*max(0, (z-9)/6.4), z) for x, z in o], [(x, v, z) for x, z in o]], 'grey'); S.tube([(x, v, z) for x, z in o], .055, 6, 'grey'); rails(S, o, v, every=.95); LAMPS.append((-11.2, v+.02, 12.35, 1)); S.lathe([(.05, 0), (.05, .9), (.17, .95), (.17, 1.3), (0, 1.33)], -12.4, v, 9.7, 'y', 12, 'grey')
    a, b = Vector((-12.75, 20.6, 14.3)), Vector((-13.6, 37.1, .7)); S.tube([tuple(a+(b-a)*t) for t in (0, .33)], .24, 14, 'grey'); S.tube([tuple(a+(b-a)*t) for t in (.32, 1)], .17, 12, 'grey'); S.lathe([(.26, 0), (.26, .22)], *tuple(a+(b-a)*.325), 'y', 14, 'grey')
    for t in run_(.3, .95, .026): p_ = a+(b-a)*t; S.rod((p_.x-.18, p_.y-.1, p_.z-.24), (p_.x+.18, p_.y-.1, p_.z-.24), .014, 4, 'rail')
    for e in (-.18, .18): S.tube([tuple(a+(b-a)*t+Vector((e, -.1, -.24))) for t in (.3, .95)], .018, 4, 'rail')
    for t, hy, h in ((.905, 5.0, .95), (.65, 2.2, .85)): p_ = a+(b-a)*t; lattice(S, (p_.x+hy*.9, p_.y, p_.z-.1), (p_.x-hy*1.2, p_.y, p_.z-.1), h, .045, 8 if hy > 3 else 4); [S.rod(tuple(p_+(b-a)*.07), (p_.x+q*hy*.9, p_.y, p_.z-.1), .014, 4, 'rail') for q in (-1, 1)]


# ---- the walk all along under her deck's edge: stands for the 3.7 cm, bays like half a boat for the fourfold 2 cm, the big lights --------------------------------------------
WALK = {1: (77.0, -109.0), -1: (88.0, -109.0)}
LIT = {1: [54.0, 34.8], -1: []}
RT = 2.35
def bay(C, sg, z, x, l=3.85, v=TB, h=.78):
    """A bay hung on her side like half a boat: round ends, a plated bulwark leaning out, its bottom drawn in to her."""
    n = 28; w = x+1.45; f = lambda t: (math.copysign(abs(math.cos(t))**.35, math.cos(t)), abs(math.sin(t))**.55); T_ = [pi*i/n for i in range(n+1)]; ix = lambda zz: W(max(PA, min(PF, zz)), 11.5)-.05
    def ring(k, y, kz): return [(sg*lerp(ix(z+l*kz*f(t)[0]), lerp(x, w, k), f(t)[1]), y, z+l*kz*f(t)[0]) for t in T_]
    rows = [ring(1.06, v+h, 1.02), ring(1.0, v, 1.0), ring(.75, v-.42, .94), ring(.2, v-.85, .84), ring(-1.0, v-1.15, .7)]; skin(C, rows); C.tube(rows[0], .055, 6, 'grey'); C.tube(rows[1], .03, 5, 'grey')
    q = ring(.98, v+.002, .985); C.add(q, [tuple(range(len(q))) if sg < 0 else tuple(range(len(q)))[::-1]], 'wood'); C.lathe([(1.15, 0), (1.15, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey')
    for e in (-1, 1): C.box(1.5, .8, .75, sg*(x-.35), v+.42, z+e*(l-.95), .12, 'grey'); C.box(1.0, .12, .2, sg*(x-.3), v+.88, z+e*(l-.95), .03, 'grey')
def stage(C, sg, z, x, r, v=TB, mat='wood'):
    """A round stand on her side: its planks, a rolled edge, rails; a shallow cone under it."""
    n = 30; bx = W(max(PA, min(PF, z)), 11.5)-.05; o = [(bx, z-r-.15)]+[(x+r*math.cos(t), z+r*math.sin(t)) for t in [lerp(-pi/2, pi/2, i/n) for i in range(n+1)]]+[(bx, z+r+.15)]; q = side(o, sg)
    C.prism(q, v-.02, v+.002, mat, bottom=False); k = lambda f, y: [(lerp(sg*bx, a, f), y, lerp(z, b, lerp(1, f, .5))) for a, b in q]; skin(C, [k(1, v), k(1.01, v-.25), k(.86, v-.5), k(.4, v-.8), k(0, v-.95)]); C.tube([(a, v-.06, b) for a, b in q], .1, 8, 'grey'); rails(C, side(o[1:-1], sg), v, every=1.1, wires=3)
def gallery(out):
    A = P('Galleries'); out.append(A); C = P('Gun_Bays'); C.crease = 40; out.append(C)
    for sg in (1, -1):
        tubs = [(z, RT, 0) for z in S37[sg]]+[(z, 3.9, 1) for z in S20[sg]]+[(z, 1.95, 2) for z in LIT[sg]]; a0, a1 = WALK[sg]; ix = lambda z: W(max(PA, min(PF, z)), 11.9)-.05; q = run_(a0, a1, 2.0)
        for a, b in zip(q, q[1:]): o = side([(ix(b), b), (GX(b)-.25, b), (GX(a)-.25, a), (ix(a), a)], sg); A.prism(o, GV-.14, GV-.001, 'grey', top=False); A.prism(o, GV-.001, GV+.002, 'wood', bottom=False)
        A.tube([(sg*(GX(z)-.22), GV-.09, z) for z in q], .1, 8, 'grey'); at = a0
        for c, r in sorted([(t[0], t[1]) for t in tubs], reverse=True)+[(a1-1, 1.0)]:
            if at-(c+r+.1) > .6: rails(A, side([(GX(z)-.3, z) for z in run_(c+r+.1, at, 2.0)], sg), GV, every=1.55, wires=3)
            at = c-r-.1
        for z in run_(a0-.4, a1+.4, 2.4): x0 = ix(z); A.front([(sg*x0, GV-.14), (sg*(GX(z)-.3), GV-.14), (sg*(GX(z)-.3), GV-.3), (sg*x0, GV-1.05)][::sg], .05, z, mat='grey')
        for i, z in enumerate(run_(a0-2, a1+3, 6.1)):                                                # on the wall behind it: lights, ladders up to her deck, boxes, hoses
            if sg < 0 and -19 < z < 84 and i % 3 == 0: continue
            x = E(z)+.06; A.port(sg*x, GV+.55, z, 'x+' if sg > 0 else 'x-', .16)
            if i % 3 == 0 and not (sg < 0 and -19 < z < 84): A.rungs(sg*x, GV+.1, FD-.02, z-1.2, 'x+' if sg > 0 else 'x-', .42, .3, .13)
            elif i % 3 == 1: A.box(.3, .4, .55, sg*(x+.15), GV+.75, z+1.4, .08, 'white')
            else: hosecoil(A, sg*x, GV+.7, z+1.5, sg*pi/2)
        for z, r, k in tubs:
            x = GX(z)+(.25 if k == 0 else .1 if k == 1 else .35)
            if k == 0: stage(C, sg, z, x, r); C.lathe([(1.25, 0), (1.25, .06), (0, .06)], sg*x, TB, z, 'y', 32, 'grey'); [C.tube([(sg*(E(z)+.25), GV+.15, z-3.2-e), (sg*(E(z)+.45), GV+.75, z-1.9-e)], .13, 10, 'white') for e in (0, .45)]
            elif k == 1: bay(C, sg, z, x)
            else: stage(C, sg, z, x, r, 11.35, 'grey'); LAMPS.append((sg*x, 11.37, z, sg))
    # the two cabins by her after bays, the rounded stage that ends the walk over her quarterdeck
    for sg in (1, -1):
        z = -98.6; x = E(z)+1.0; A.box(1.7, 2.0, 3.0, sg*x, GV+.55, z, .12, 'grey'); [A.port(sg*(x+.86), GV+.8, z+e, 'x+' if sg > 0 else 'x-', .15) for e in (-.8, .8)]
        o = [(8.2, -109.6), (8.2, -116.0), (9.0, -116.9), (10.4, -117.0), (11.6, -116.2), (12.3, -114.4), (12.6, -109.6)][::-1]; o = side(o, sg) if sg > 0 else side(o, sg); v = 9.7; A.prism(o, v-.35, v-.02, 'grey', top=False); A.prism(o, v-.02, v, 'grey', bottom=False); A.tube([(a, v-.18, b) for a, b in o], .2, 8, 'grey', closed=True); rails(A, side([(12.5, -110.0), (12.2, -114.3), (11.5, -116.0), (10.4, -116.8), (9.0, -116.7)], sg), v)
        A.stairs((sg*11.2, v, -111.2), (sg*11.2, TB+.2, -109.2), .6)


# ---- along her deck's edge: folding screens, floats, the smoke floats on it forward, rollers aft, her crane ----------------------------------------------------------------------
SCRN = {1: [(-12.05, -16.2, -21.8, -25.9)], -1: [(-44.9, -51.0, -57.1), (-66.8, -73.2, -79.0, -85.0, -91.2)]}
ARMS = {1: [-44.3, -49.6, -57.6, -63.0, -68.3, -73.6, -79.0, -84.4, -90.0], -1: []}
RAFTZ = [lerp(-66.0, -89.6, i/11) for i in range(12)]
def edge_gear(out):
    A = P('Wind_Screens'); out.append(A); F = P('Floats'); out.append(F); D_ = P('Smoke_Floats'); out.append(D_)
    for sg in (1, -1):
        for zs in SCRN[sg]:
            lo, hi = (lambda z: (E(z)+.3, FD+.4)), (lambda z: (E(z)+.95, FD+2.55) if sg > 0 else (E(z)+2.7, FD+3.2))
            for z in zs: (a, b), (c, d) = lo(z), hi(z); A.tube([(sg*(a-.05), b-1.5, z), (sg*a, b, z), (sg*lerp(a, c, 1.05), lerp(b, d, 1.05), z)], .09, 9, 'grey'); [A.rod((sg*lerp(a, c, .8), lerp(b, d, .8), z), (sg*(E(z)+1.5), GV+.05, z+e), .055, 7, 'grey') for e in (-1.3, 1.3)]
            for a, b in zip(zs, zs[1:]): V = [(sg*lerp(lo(z)[0], hi(z)[0], t), lerp(lo(z)[1], hi(z)[1], t), z) for t in (0, .5, .97) for z in (a, b)]; A.add(V, [(0, 1, 3, 2), (2, 3, 5, 4)], 'slate'); A.add([(x+sg*.012, y-.006, z) for x, y, z in V], [(2, 3, 1, 0), (4, 5, 3, 2)], 'slate'); [A.tube([V[i], V[i+1]], .03, 5, 'grey') for i in (0, 2, 4)]
        for z in ARMS[sg]: a, b = Vector((sg*(E(z)+.15), GV+.1, z+.9)), Vector((sg*(E(z)+.6), FD+2.2, z-.95)); A.tube([tuple(a), tuple(b)], .085, 9, 'grey'); A.rod(tuple(a+(b-a)*.62), (sg*(E(z)+1.4), GV+.05, z-.9), .05, 7, 'grey'); A.rod(tuple(a+(b-a)*.62), (sg*(E(z)+1.3), GV+.05, z+.9), .05, 7, 'grey')
        for z in RAFTZ:                                                                          # twelve floats hung on her side under the walk
            x = GX(z)-.1; F.push(T(sg*x, 11.1, z) @ RZ(-sg*(pi/2-.1))); raft_flat(F, 0, 0, 0, 2.05, 2.08, .19); F.pop(); [F.tube([(sg*(x-.1), 12.1, z+e), (sg*(x+.28), 11.9, z+e*.6), (sg*(x+.25), 10.1, z+e)], .025, 5, 'brass') for e in (-.35, .35)]
        for z in (19.2, 7.35):                                                                   # two more lower, hung from her stands
            x = W(z, 7.5)+1.1; F.push(T(sg*x, 7.7, z) @ RZ(-sg*(pi/2-.16))); raft_flat(F, 0, 0, 0, 2.3, 2.5, .22); F.pop(); [F.tube([(sg*(x-.6), 10.9, z+e*.3), (sg*(x+.15), 8.9, z+e), (sg*(x+.3), 7.0, z+e)], .03, 5, 'brass') for e in (-.5, .5)]; F.beam((sg*(HB+.6), 6.1, z), (sg*(W(z, 10.9)-.3), 10.9, z), .5, .7, 'grey')
        q = [(sg*(H8(z)+.12), 5.55, z) for z in (-15.5, -29.5)]; F.tube(q, .1, 8, 'grey'); [F.box(.3, .14, .14, sg*(H8(z)+.02), 5.5, z, .02, 'grey') for z in run_(-16, -29, 3.2)]                                # a boom stowed on her side
        for z in DRUMS[sg]:                                                                       # smoke floats: a rounded square can each, on the strip outside her runway
            e0, e1 = EG[sg](z), E(z); x = (e0+e1)/2+.02; D_.prism(side([(e0+.005, z-.7), (e1-.02, z-.7), (e1-.02, z+.7), (e0+.005, z+.7)], sg), FD-.05, FD+.0, 'deck'); r = lambda k, v: [(sg*x+a*k, FD+v, z+b*k) for a, b in rrect(-.62, -.72, .62, .72, .2, 4)]; D_.loft([r(.94, .02), r(1, .1), r(1, 1.16), r(.96, 1.24), r(.86, 1.26)], 'canvas'); D_.tube(r(1.01, 1.12), .03, 5, 'canvas', closed=True); [D_.beam((sg*x-.5, FD+.02, z+e), (sg*x+.5, FD+.02, z+e), .1, .05, 'brass') for e in (-.45, .45)]
        z0, z1 = max(DRUMS[sg])+.95, min(DRUMS[sg])-.95; zz = run_(z0, z1, .7)
        for a, b in zip(zz, zz[1:]): D_.prism(side([(EG[sg](b), b), (E(b)-.02, b), (E(a)-.02, a), (EG[sg](a), a)], sg), FD-.06, FD-.002, 'deck')
        # aft: two bars outside her edge, four rollers on them that her nets and lines went over
        R_ = P('Edge_Rollers') if sg > 0 else R_; out.append(R_) if sg > 0 else None; q = run_(-111.5, -126.6, 2.5); Y = lambda z: FDY(z)-.75
        for d, r in ((.55, .09), (1.25, .1)): R_.tube([(sg*(E(z)+d), Y(z)-(.1 if d > 1 else 0), z) for z in q]+([(sg*(E(-127.4)+.1), Y(-127.4), -127.5)] if d > 1 else []), r, 9, 'grey')
        R_.tube([(sg*(E(-111.5)+.1), Y(-111.5)+.5, -110.5), (sg*(E(-111.5)+1.25), Y(-111.5)-.1, -111.5)], .09, 8, 'grey')
        for z in (-114.9, -118.2, -121.5, -124.7):
            for e in (-.75, .75): R_.tube([(sg*(E(z)+.1), Y(z)+.75, z+e), (sg*(E(z)+.5), Y(z)+.2, z+e), (sg*(E(z)+1.4), Y(z)-.15, z+e)], .065, 7, 'grey')
            R_.loft([[(sg*(E(z)+d), Y(z)+h+.14*abs(k)**2, z+k*w) for k in (-1, -.5, 0, .5, 1)]+[(sg*(E(z)+d), Y(z)+h-.12, z+k*w) for k in (1, 0, -1)] for d, h, w in ((.15, .58, .5), (.4, .42, .42), (.8, .16, .4), (1.15, .12, .42), (1.4, .0, .52))], 'grey')
    # her crane, laid down along the starboard edge: the slew ring, its winch under a guard, the heavy jib
    C = P('Crane'); C.crease = 32; out.append(C); x, z = -(E(-26)+.95), -25.2; C.lathe([(1.5, 10.9), (1.6, FD-.3), (1.75, FD-.15), (1.75, FD+.12), (0, FD+.12)], x, 0, z, 'y', 40, 'grey'); [C.front([(-W(z+e, 10)+.02, 10.0), (x-1.3, 12.6), (x-1.3, 13.1), (-W(z+e, 10)+.02, 13.1)][::-1], .08, z+e, mat='grey') for e in (-1.0, 1.0)]
    with C.at(T(x, FD+.12, z) @ RY(pi-.02)):
        C.loft([[(a*k, v, b*k+d) for a, b in rrect(-1.25, -1.7, 1.25, 1.5, .5, 4)] for v, k, d in ((0, 1, 0), (.55, 1, 0), (1.0, .86, .1), (1.15, .6, .2))], 'grey'); C.lathe([(.85, 0), (.85, 1.3), (.95, 1.35), (.95, 1.45), (0, 1.45)], .0, .9, 1.1, 'y', 30, 'grey')
        C.lathe([(.62, -.55), (.62, .55)], 0, 2.9, -.6, 'x', 28, 'dark'); [C.lathe([(.72, -.05), (.72, .05)], e, 2.9, -.6, 'x', 28, 'grey') for e in (-.58, .58)]
        for q in (-1, 1): C.tube([(q*.95, .7, -1.6), (q*.95, 2.9, -1.9), (q*.95, 2.9, -.6), (q*.95, 1.1, 1.6)], .08, 8, 'grey'); C.rod((q*.95, .9, -.3), (q*.95, 2.9, -.7), .07, 7, 'grey')
        C.rod((-.95, 2.9, -1.9), (.95, 2.9, -1.9), .08, 8, 'grey')
        for q in (-1, 1): C.tube([(q*.72, .75, 1.3), (q*.72, .7, 6.5), (q*.5, .55, 10.8), (q*.3, .5, 12.4)], .24, 14, 'grey')
        for i in range(8): t = 2.4+i*1.15; C.beam((-.7, .72, t), (.7, .72, t), .09, .12, 'grey'); C.beam((-.68, .72, t), (.68, .72, t+1.15), .06, .08, 'grey') if i < 7 else None
        C.lathe([(.42, -.35), (.42, .35)], 0, .85, 11.6, 'x', 24, 'dark'); [C.side([(11.0, .3), (12.9, .3), (12.6, 1.35), (11.3, 1.35)], .07, q*.42, mat='grey') for q in (-1, 1)]; [C.rod((e, 2.95, -.4), (e, 1.2, 11.5), .02, 4, 'dark') for e in (-.3, -.1, .1, .3)]; C.box(1.5, .3, 1.0, 0, .05, 12.2, .05, 'grey'); C.rungs(1.0, .9, 2.3, 1.9, 'z+', .36, .33, .1)


# ---- her boats in the bays of her side ------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); A.crease = 40; out.append(A)
    for sg in (1, -1):
        for z, l, b, k in ((36.9, 8.3, 2.5, 'w'), (24.8, 8.8, 2.7, 'c'), (13.35, 9.3, 2.8, 'b'), (1.0, 9.3, 2.8, 'b'), (-20.6, 11.3, 3.0, 'o'), (-34.1, 10.0, 2.9, 'o')):
            x = sg*(W(z, 7.5)-b/2+.15); y = UD+.72
            if k == 'w': A.whaleboat(x, y, z, l, b, 1.15, yaw=0, cover=False, gripes=(-l*.28, l*.28))
            elif k == 'b': launch_(A, x, y, z, l, b, 1.45, wells=[(3, 9)], top=barge_top)
            else: launch_(A, x, y, z, l, b, 1.45, hoops=False)
            for e in (-l*.3, 0, l*.27): A.side([(z+e-.1, UD-.02), (z+e+.1, UD-.02), (z+e+.08, y+.3), (z+e-.08, y+.3)], .1, x+b*.3, mat='grey'); A.side([(z+e-.1, UD-.02), (z+e+.1, UD-.02), (z+e+.08, y+.3), (z+e-.08, y+.3)], .1, x-b*.3, mat='grey'); A.beam((x-b*.36, UD+.06, z+e), (x+b*.36, UD+.06, z+e), .16, .12, 'grey')
            for e in (-l*.34, l*.34): A.beam((sg*(HB+.1), HD-.12, z+e), (sg*(W(z, 10.5)+.7), HD-.12, z+e), .16, .24, 'grey'); A.box(.36, .5, .3, x, HD-.45, z+e, .05, 'dark'); A.rod((x, HD-.6, z+e), (x, y+1.35, z+e), .018, 4, 'rail')


# ---- the hinged masts along her port side and their wires ------------------------------------------------------------------------------------------------------
AM = {1: [30.1, 3.95, -27.65, -52.4], -1: []}
def masts(out):
    A = P('Aerial_Masts'); out.append(A); w = P('Rigging'); out.append(w); X = 17.15
    for sg in (1, -1):
        for z in AM[sg]:
            A.lathe([(.44, 0), (.44, 3.7), (.48, 3.72), (.48, 3.85), (.3, 3.95), (.26, 7), (.2, 14.0), (.3, 14.05), (.3, 14.4), (0, 14.45)], sg*X, 10.95, z, 'y', 20, 'grey'); A.rungs(sg*X, 14.9, 24.6, z-.2, 'z-', .32, .36, .2); [A.tube([(sg*X+e, 14.9, z-.43), (sg*X+e, 24.8, z-.4)], .016, 4, 'rail') for e in (-.17, .17)]
            a = W(z, 10.9)-.05; A.box(.95, .8, 1.0, sg*X, 11.1, z, .1, 'grey'); [A.beam((sg*a, 11.5, z+e), (sg*(X+.1), 11.1, z+e*.5), .16, .3, 'grey') for e in (-.9, .9)]
            for e in (-1, 1): A.tube([(sg*(a+.3), 11.7, z+e*2.5), (sg*(a+1.9), 11.4, z+e*2.3), (sg*(X+1.9), 8.6, z+e*.35)], .14, 9, 'grey')
            A.box(.8, .16, 1.4, sg*(X+1.9), 8.55, z, .05, 'grey'); A.rod((sg*a, 9.0, z), (sg*(X+1.6), 8.7, z), .07, 7, 'grey')
        q = AM[sg]
        for a, b in zip(q, q[1:]): w.tube([(sg*X, 25.2-.9*4*t*(1-t), lerp(a, b, t)) for t in [i/10 for i in range(11)]], .014, 4, 'rail')
        for z in q: [w.rod((sg*X, 24.9, z), (sg*(E(z+e)+1.7), GV+.1, z+e), .012, 4, 'rail') for e in (-9, 9)] if sg > 0 else None
    for e in (-.5, 0, .5): w.tube([(-12.3+e*(1-t)+(-12.5+e+.2+12.3)*t, lerp(34.2, 33.9, t)-.8*4*t*(1-t), lerp(57.6, 37.0, t)) for t in [i/10 for i in range(11)]], .013, 4, 'rail')
    for x in (-9.2, -20.8): w.rod((x, 32.7, 58.0), (x*.35-12.5*.65, D1+2.6, 47.8), .009, 3, 'rail')
    for e in (-.4, .2, .7): w.rod((-12.4+e, 33.3, 44), (-11.9+e*.3, 21.5 if e < 0 else 19.2, 41.3 if e > 0 else 40.6), .009, 3, 'rail')
    w.tube([(-12.5-6.9*(1-t)-5.3*t, lerp(33.0, 35.5, t)-.5*4*t*(1-t), lerp(28.7, 1.9, t)) for t in [i/10 for i in range(11)]], .012, 4, 'rail'); w.tube([(-12.5+3.6*(1-t)+4.0*t, lerp(33.0, 35.5, t)-.5*4*t*(1-t), lerp(28.7, 1.9, t)) for t in [i/10 for i in range(11)]], .012, 4, 'rail')


# ---- before her flight deck: the braced frame under its fore end with its planks, a round head at each corner, two aerials, the plates her wire ran to -----------------------------------
def fore_end(out):
    A = P('Deck_Head'); A.crease = 32; out.append(A); z0, z1, y = ZF-.2, 117.4, FD-1.1
    with A.at(T(0, 0, 0)):
        for sg in (1, -1):
            # the round boss at her deck's corner, a catapult's head beside it, the arm forward from it
            x = sg*9.1; A.lathe([(.5, -1.3), (.62, -1.2), (.62, -.25), (.5, -.12), (0, -.12)], x, FD, ZF+.15, 'y', 28, 'grey'); A.loft([[(sg*7.55+a*k, v, ZF-.4+b) for a, b in rrect(-1.05, 0, 1.05, 1.35, .3, 4)] for v, k in ((FD-1.5, .8), (FD-.9, 1), (FD-.06, 1), (FD-.02, .96))], 'grey')
            A.loft([[(x+a, v, z) for a, v in ((-.3, y_-.34), (.3, y_-.34), (.3, y_+.28), (-.3, y_+.28))] for z, y_ in ((ZF-.2, FD-.75), (115.8, FD-.8), (z1, FD-.9))], 'grey'); A.tube([(x, FD-.5, ZF+.2), (x, FD-.85, z1)], .2, 10, 'grey')
            A.lathe([(.5, -.55), (.62, -.4), (.62, .4), (.5, .55), (0, .55)], x, FD-.95, z1, 'x', 24, 'grey'); A.lathe([(.34, 0), (.34, .5), (.45, .6), (.45, 1.1), (0, 1.15)], x, FD-2.0, z1, 'y', 18, 'grey'); A.rod((x, FD-1.3, z1-.4), (sg*5.9, FCY(112)+.1, 112.0), .13, 9, 'grey'); A.rod((x, FD-1.2, 115.6), (sg*5.9, FCY(112)+.1, 111.7), .1, 8, 'grey')
        lattice(A, (-9.1, FD-.95, z1), (9.1, FD-.95, z1), .5, .1, 22); A.tube([(-9.1, FD-.95, z1-.5), (9.1, FD-.95, z1-.5)], .09, 8, 'grey'); [A.rod((x, FD-.95, z1), (x, FD-.95, z1-.5), .05, 6, 'grey') for x in run_(-8.6, 8.6, .8)]
        for x in (-5.9, -4.6, 4.6, 5.9): A.rod((x, FD-1.2, z1-.3), (x, FD-1.15, z0), .08, 8, 'grey')
        for a, b in ((-8.9, -5.9), (8.9, 5.9), (-4.6, -5.9), (4.6, 5.9)): A.rod((a, FD-1.2, z1-.4), (b, FD-1.2, z0+.2), .06, 7, 'grey'); A.rod((a, FD-1.2, z0+.2), (b, FD-1.2, z1-.4), .06, 7, 'grey')
        for i in range(8): x = lerp(-3.75, 3.75, i/7); A.beam((x, FD-1.5, z1-.3), (x, FD-1.35, z0), .55, .22, 'grey'); A.beam((x-.2, FD-1.36, z1-.3), (x-.2, FD-1.21, z0), .08, .1, 'grey')
        A.add([(-5.6, FD-.35, ZF+.3), (5.6, FD-.35, ZF+.3), (5.2, FD-2.2, ZF-.7), (-5.2, FD-2.2, ZF-.7)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); [A.beam((x, FD-.4, ZF+.33), (x, FD-2.2, ZF-.67), .08, .05, 'grey') for x in run_(-5.2, 5.2, 1.15)]
        # her two aerials forward: one on her starboard corner, one on a sponson to port farther aft
        for sg in (1, -1):
            x, z, v = sg*12.15, 111.95, FD-1.5; A.lathe([(.36, 0), (.36, .12), (.22, .35), (.13, 1.5), (.1, 3.4), (0, 3.42)], x, v, z, 'y', 18, 'grey'); mattress(A, x, 14.83, z+.35, 2.9, 2.2, .6)
            o = side([(E(108)-.2, 107.6), (11.6, 109.6), (12.9, 111.0), (13.0, 112.4), (12.2, 113.3), (E(113)-.2, 113.9)], sg); A.loft([[(lerp(sg*9.2, x_, .5), v-.75, lerp(111.0, z_, .6)) for x_, z_ in o], [(x_, v-.12, z_) for x_, z_ in o], [(x_, v, z_) for x_, z_ in o]], 'grey'); rails(A, o[1:-1], v, h=.9, every=1.0)


PARTS = (gallery, base, bridge, directors, tower, funnel, edge_gear, boats, masts, fore_end)
