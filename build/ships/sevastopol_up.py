"""Steel Currents: Naval Battles. Sevastopol's upperworks, traced off the owner's five pictures of her (2 Jan 2027): a camera was solved for each of the five together off where her funnels, masts,
directors, turrets and waterline stand, and every place and height below was read through them. Plain plate all through: the conning tower with its two long screens running aft to the tower; the
tower's rounded foot, its signal stages, the bulging gallery with its shuttered recesses, the drawn-in shaft, the broad screened ring and the slitted drum under her main director; the lattice mast
braced off its back; two funnels with their collars, galleries and caged caps; her boats and the boom over them; the mainmast through its big box, the after control and the stands for her guns.
z from her middle, y from her waterline."""
from mathutils import Matrix
from takao_up import *
from takao_up import mir, slab, rails, block, ngon, scope, glass_, lamp_
from doria_up import rail_, both_, cap_, walls, drum, oval_raft
from vanguard_up import fin
from kurfurst_up import eye
from kgv_up import motorboat, pulling

MD = None                                                                                      # her deck, lent by sevastopol.py
DL, D1, D2, DA = 7.55, 9.95, 8.1, 7.6                                                          # the low deck before her conning tower; the long deck; the boats' deck beside it; the step abaft
FB, TB_, FA, TA, CTT = 11.85, 12.95, 14.05, 15.1, 14.2                                         # the two screens, floor and head; the conning tower's roof
SF, SA, GB, GF_, GR, RB, RT, DD = 16.4, 17.0, 19.6, 22.45, 23.4, 26.75, 28.3, 29.5            # her signal stages; the gallery's foot, floor and rim; the ring; the deck under her director
FZ, AZ, MZ = 8.3, -29.25, -23.1
Q37 = [(5.7, 10.3, 8.4, 1.75), (6.5, 8.55, -34.1, 1.9)]; C100 = [(11.3, -53.0), (9.6, -58.7)]; MG = (4.35, SA+.02, 20.3)
LAMPS = [('sl_eu120', s*4.0, 17.66, 11.4, s) for s in S_]+[('sl_eu120', s*2.9, 16.36, -27.0, s) for s in S_]

def wall_(p, q, y0, y1, th=.05, mat='grey', closed=False): p.wall(q, y0, y1, th, mat, closed=closed); p.tube([(x, y1, z) for x, z in q], .045, 6, 'grey', closed=closed)
def circ(x, z, r, n=36): return [(x+r*math.sin(2*pi*i/n), z+r*math.cos(2*pi*i/n)) for i in range(n)]
def soft(q, n=3):
    "a run of corners rounded over"
    for _ in range(n-1): q = [q[0]]+[v for a, b in zip(q, q[1:]) for v in ((lerp(a[0], b[0], .25), lerp(a[1], b[1], .25)), (lerp(a[0], b[0], .75), lerp(a[1], b[1], .75)))]+[q[-1]]
    return q
def at_(q, y): return [(x, y, z) for x, z in q]
def slits(p, q, y, ts, w=.5, h=.1):
    "sighting slits along an outline, at shares of its length"
    L_ = [0.0]; [L_.append(L_[-1]+math.dist(a, b)) for a, b in zip(q, q[1:])]
    for t in ts:
        d = t*L_[-1]; i = max(k for k in range(len(q)-1) if L_[k] <= d+1e-9); a, b = q[i], q[i+1]; u = (d-L_[i])/max(1e-6, L_[i+1]-L_[i]); x, z = lerp(a[0], b[0], u), lerp(a[1], b[1], u); n = math.atan2((a[1]-b[1]), (b[0]-a[0]))
        if math.sin(n)*x+math.cos(n)*(z-sum(c for _, c in q)/len(q)) < 0: n += pi
        p.box(w, h, .05, x, y, z, .01, 'black', RY(n))
def stack(p, x, y, z, a, n=3, l=2.5, w=1.25):
    "her rafts, lashed one on another"
    for i in range(n): oval_raft_(p, x, y+.2+.42*i, z, a, l, w)
def oval_raft_(p, x, y, z, a, l, w):
    with p.at(T(x, y, z) @ RY(a)): p.tube([(a_*(w/2-.2), 0, b_*(l/2-.2)) for a_, b_ in ((-1, -.72), (-.6, -1), (.6, -1), (1, -.72), (1, .72), (.6, 1), (-.6, 1), (-1, .72))], .2, 8, 'canvas', closed=True); p.box(w-.4, .05, l-.4, 0, -.05, 0, .01, 'dark')
def louv(p, s, x, y, z, w, h): p.push(T(s*x, y, z) @ RY(s*pi/2)); [p.cube(.07, h, .05, -w/2+w*(i+.5)/int(w/.2), 0, .02, 'dark') for i in range(int(w/.2))]; p.pop()
def dish_dir(p, x, y, z, a, pan=True):
    "a director for her heavy flak: its railed pan, the pedestal, the slab-sided box with its arms, the dish on its fore end"
    c = circ(x, z, 1.6, 40)
    if pan: drum(p, x, z, [(.95, y-.45), (1.58, y-.14), (1.6, y-.1), (1.6, y-.02), (0, y-.02)], 44); cap_(p, c, y); rail_(p, c+c[:1], y, h=1.0, every=1.2)
    drum(p, x, z, [(.5, y), (.42, y+.7), (.3, y+1.0), (.3, y+1.5), (0, y+1.5)], 24)
    with p.at(T(x, y+2.15, z) @ RY(a)):
        o = lambda w, h, e: [(-w, -h, e), (-w, h*.75, e), (-w*.8, h, e), (w*.8, h, e), (w, h*.75, e), (w, -h, e)]; p.loft([o(.72, .6, -1.35), o(.78, .64, -1.1), o(.78, .64, .55), o(.6, .5, .75)], 'grey', caps=True)
        for s in S_: p.box(.5, .8, .75, s*1.0, 0, -.1, .06, 'grey'); p.box(.34, .5, .5, s*1.3, -.1, -.75, .05, 'grey'); p.cyl(.1, .3, s*1.05, .1, .4, 'z', 12, .02, 'dark')
        p.box(.9, .6, .5, 0, .02, -1.55, .05, 'grey'); p.lathe([(0, .74), (.5, .8), (1.0, 1.0), (1.36, 1.28), (1.4, 1.28), (1.03, .95), (.5, .72), (0, .66)], 0, .1, 0, 'z', 40, 'grey'); [p.rod((.85*math.sin(t), .1+.85*math.cos(t), .95), (0, .1, 1.95), .025, 5, 'grey') for t in (0, 2*pi/3, 4*pi/3)]; p.cyl(.12, .2, 0, .1, 1.98, 'z', 12, .02, 'grey')
def ball_dir(p, x, y, z, a=0.0):
    "a small director under its ball: eight-sided house, a canvas cone, the ball between its cheeks"
    q = ngon(x, z, .98); walls(p, q, y, y+1.35); p.prism(q, y+1.33, y+1.38, 'grey'); p.tube(at_(q, y+1.38), .05, 6, 'grey', closed=True); p.lathe([(.9, y+1.38), (.62, y+1.72), (.55, y+1.8), (0, y+1.8)], x, 0, z, 'y', 28, 'canvas')
    with p.at(T(x, y+2.5, z) @ RY(a)): p.lathe([(0, -.72), (.36, -.63), (.62, -.36), (.72, 0), (.62, .36), (.36, .63), (0, .72)], 0, 0, 0, 'y', 28, 'grey'); [p.cyl(.2, .5, s*.85, -.1, 0, 'x', 14, .03, 'grey') for s in S_]; p.box(.9, .22, 1.5, 0, -.68, -.1, .05, 'grey')
def mesh(p, c, w, h, a, tip, bow=.9, roll=0.0):
    "a radar's mesh dish: a frame bowed back in the middle, its bars, the lattice arm that carries the horn before it"
    with p.at(T(*c) @ RY(a) @ RX(tip) @ Matrix.Rotation(roll, 4, 'Z')):
        n = 10; X = [w*(2*i/n-1) for i in range(n+1)]; H = lambda x: h*math.sqrt(max(.1, 1-(x/w)**2*.86)); Z = lambda x, y: bow*((x/w)**2+.35*(y/h)**2)
        R = [[(x, e*H(x), Z(x, e*H(x))) for x in X] for e in (1, .5, 0, -.5, -1)]; [p.tube(r, .045 if k in (0, 4) else .028, 5, 'grey') for k, r in enumerate(R)]; [p.tube([(x, e*H(x), Z(x, e*H(x))) for e in (1, .5, 0, -.5, -1)], .045 if i in (0, n) else .028, 5, 'grey') for i, x in enumerate(X)]
        for e0, e1 in ((1, .5), (.5, 0), (0, -.5), (-.5, -1)):
            for m in range(1, 4): e = lerp(e0, e1, m/4); p.tube([(x, e*H(x), Z(x, e*H(x))) for x in X], .012, 4, 'grey')
        [p.rod((s*w*.45, -h*.5, Z(w*.45, h*.5)), (0, -h*.7, -.5), .035, 5, 'grey') for s in S_]; A, E = Vector((0, -h*.9, .0)), Vector((0, -h*.35, 2.75)); [p.tube([tuple(A+Vector((s*.28, 0, 0))), tuple(E)], .035, 5, 'grey') for s in S_]; p.tube([tuple(A+Vector((0, -.35, 0))), tuple(E)], .035, 5, 'grey'); [p.rod(tuple(A.lerp(E, t)+Vector((.28*(1-t), 0, 0))), tuple(A.lerp(E, t)-Vector((.28*(1-t), 0, 0))), .02, 4, 'grey') for t in (.2, .4, .6, .8)]; p.tube([tuple(E), tuple(E+Vector((0, .25, .25))), tuple(E+Vector((0, .7, .1)))], .09, 7, 'grey')
def truss(p, s, a, b, w, h, n=5):
    "a lattice yard out from her side: two rails and a lower one, laced"
    a, b = Vector((s*a[0], a[1], a[2])), Vector((s*b[0], b[1], b[2])); f = lambda t, i: a.lerp(b, t)+Vector(((0, 0, w/2), (0, 0, -w/2), (0, -h, 0))[i])*(1-.85*t); [p.tube([tuple(f(0, i)), tuple(f(1, i))], .06, 6, 'grey') for i in range(3)]
    for k in range(n): [p.rod(tuple(f(k/n, i)), tuple(f((k+1)/n, 2)), .032, 5, 'grey') for i in (0, 1)]; [p.rod(tuple(f((k+1)/n, 2)), tuple(f((k+1)/n, i)), .032, 5, 'grey') for i in (0, 1)]; p.rod(tuple(f(k/n, 0)), tuple(f(k/n, 1)), .03, 5, 'grey')
    e = a.lerp(b, .93); p.rod(tuple(e), (e.x, e.y+.75, e.z), .04, 5, 'grey'); [p.rod((e.x-.4*c, e.y+.4, e.z-.4*d), (e.x+.4*c, e.y+.4, e.z+.4*d), .03, 4, 'grey') for c, d in ((1, 0), (0, 1))]


# ---- her houses: the low one before her conning tower, the long deck from the tower to the after control, the boats' deck beside it ------------------------------
LO = [(3.7, 41.95), (4.55, 41.2), (4.75, 34.8), (4.86, 30.4), (5.3, 27.4), (5.3, 20.2), (3.95, 19.2), (3.95, 11.9)]
CTQ = [(0, 37.9), (1.5, 37.8), (3.0, 37.2), (4.05, 36.2), (4.66, 34.7)]                          # the front of her conning tower
L1Q = [(2.6, 37.9), (3.35, 37.7), (3.95, 37.1), (4.6, 35.9), (4.85, 34.0), (4.86, 30.4), (5.3, 27.4), (5.3, 20.2), (2.1, 17.9), (2.1, 15.0), (3.5, 12.0), (4.2, 11.25), (5.7, 11.05), (6.95, 10.2), (7.55, 8.7), (7.35, 7.0), (7.05, 4.3), (7.1, 2.7), (6.2, 1.5), (6.1, -4.9), (5.5, -5.9), (2.7, -10.6), (2.7, -14.5), (3.45, -18.0), (3.5, -22.4), (5.25, -24.6), (5.4, -30.0), (2.5, -32.4), (2.5, -38.2), (2.85, -43.0), (2.85, -45.2), (2.3, -45.3)]
D2Q = [(6.2, -.8), (6.7, -3.5), (8.25, -5.2), (8.45, -8.0), (8.45, -27.0), (8.7, -32.6), (8.55, -34.8), (8.0, -35.9), (7.2, -36.9), (6.9, -39.1), (5.4, -40.2), (4.1, -41.6), (4.1, -43.6), (5.7, -45.6), (5.3, -49.4), (4.75, -51.9)]
DAQ = [(5.0, -51.85), (4.9, -55.0), (4.5, -58.7), (3.0, -60.3)]
def houses(out):
    A = P('Deckhouse'); A.crease = 24; out.append(A); dk = lambda q, y, **k: (A.loft([[(x, MD(x, z)-.05, z) for x, z in q], at_(q, y-.1)], 'grey', caps=False), slab(A, q, y, .14))
    dk(both_(LO), DL); k = [v for v in L1Q if v[1] < 12.5]; A.loft([at_(both_(L1Q), DL-.05), at_(both_(L1Q), D1-.1)], 'grey', caps=False); A.loft([[(x, MD(x, z)-.05, z) for x, z in both_(k)], at_(both_(k), DL-.05)], 'grey', caps=False); q = both_([(4.8, 30.5)]+L1Q[6:]); slab(A, q, D1, .14)
    dk(both_([(5.9, -.8)]+D2Q), D2); dk(both_([(2.0, -51.85)]+DAQ), DA)
    W = P('Lifelines'); out.append(W)
    for s in S_:
        f = lambda *v: mir(s, list(v)); rails(W, f((.3, 41.9), (3.65, 41.85), (4.4, 41.15), (4.4, 35.0)), DL); rails(W, f((4.78, 30.3), (5.2, 27.35), (5.2, 20.25), (2.15, 18.0)), D1); rails(W, f((3.85, 19.0), (3.85, 12.0)), DL); rails(W, f((2.1, 14.9), (3.5, 12.05), (4.2, 11.35), (5.65, 11.15), (6.85, 10.25), (7.45, 8.7), (7.25, 7.0), (6.95, 4.4)), D1)
        rails(W, f((6.1, 1.4), (6.0, -4.85), (5.45, -5.8), (2.6, -10.6), (2.6, -14.5), (3.35, -18.0), (3.4, -22.4), (5.15, -24.6), (5.3, -29.95), (2.45, -32.3), (2.45, -37.0)), D1); rails(W, mir(s, [(a-.1, b) for a, b in D2Q]), D2); rails(W, f((4.9, -52.0), (4.8, -55.0), (4.4, -58.6)), DA)
        for z, w in ((32.6, 1.5), (35.5, 1.3)): louv(A, s, 4.84 if z < 34 else 4.74, 6.25, z, w, 1.7)
        louv(A, s, 4.84, 8.75, 32.4, 1.3, 1.7); louv(A, s, 3.97, 6.1, 15.6, 2.6, 1.8); louv(A, s, 8.48, 6.5, -7.4, 1.8, 1.9); louv(A, s, 3.49, 9.0, -19.9, 2.4, 1.4); louv(A, s, 4.9, 6.3, -56.0, 2.2, 1.7)
        for x, z, y in ((4.52, 39.6, 6.3), (4.5, 37.6, 6.3), (5.09, 29.0, 8.9), (5.32, 26.2, 8.9), (5.32, 24.0, 6.4), (5.32, 21.6, 8.9), (6.12, -.4, 8.9), (8.47, -11.0, 7.3), (8.47, -14.0, 7.3), (8.47, -17.2, 7.3), (8.47, -20.4, 7.3), (5.5, -47.5, 7.2)): eye(A, s*x, y, z, s*pi/2, .15)
        for x, z, y0 in ((5.3, 25.0, None), (4.5, 38.6, None), (6.12, -2.4, D2), (8.45, -16.0, None), (8.62, -30.6, None)): A.door(s*x, (MD(x, z) if y0 is None else y0)+.1, z, 'x+' if s > 0 else 'x-', .72, 1.55)
        A.rungs(s*3.3, DL+.1, D1, 12.35, 'x+' if s > 0 else 'x-', .4, .33, .25); A.stairs((s*4.9, MD(5, -50)+2.5, -36.3), (s*3.4, D1, -33.3), .7); A.stairs((s*4.9, MD(5, -60), -60.6), (s*4.6, DA, -57.6), .7); [A.tube([(s*5.36, 6.6+e, 23.6+e), (s*5.42, 7.0+e, 23.0), (s*5.42, 7.0+e, 20.8)], .07, 7, 'grey') for e in (0, .4)]
        stack(A, s*2.7, DL, 40.2, s*.5); stack(A, s*6.35, D1, -.2, s*.2) if 0 else stack(A, s*5.3, D1, .1, 0); stack(A, s*4.6, D1, -4.2, 0); stack(A, s*3.9, D1, -28.0, 0, 1) if 0 else None; stack(A, s*3.2, D2, -50.2, 0); [stack(A, s*1.35, D1, z, 0) for z in (-34.3, -36.9)]
        for z in (52.6, 49.6, 46.4): x = math.sqrt(max(0, 5.2**2-(z-49.3)**2)); oval_raft(A, s*(x+.2), 6.6, z, s*math.atan2(x, z-49.3), 2.2, 1.5)
        for x, y, z, a in ((4.9, None, -10.6, 0),): pass
    for z in (-33.6,): A.box(1.2, .5, .9, 0, D1+.25, z, .05, 'grey')


# ---- her conning tower, the two long screens from it to the tower ------------------------------------------------------------------------------------------
BB = [(0, 39.6), (1.7, 39.25), (2.95, 38.35), (3.97, 37.15), (4.62, 35.9), (4.87, 34.0), (4.88, 30.9), (5.3, 27.3), (5.32, 22.2)]; BT = [(5.3, 22.2), (6.3, 21.5), (6.9, 20.4), (6.7, 19.2), (5.7, 18.3), (3.4, 17.7), (0, 17.5)]
BA = [(4.8, 30.4), (4.7, 27.0), (4.6, 22.4), (4.45, 20.8), (3.6, 19.6), (2.0, 18.9), (0, 18.7)]
def conning_tower(out):
    A = P('Conning_Tower'); A.crease = 24; out.append(A); q = both_(CTQ[1:]+[(4.8, 30.4)]); walls(A, q, D1-.15, CTT-.02); walls(A, both_(L1Q[:6]), D1-.12, FB-.1); cap_(A, q, CTT); A.tube(at_(q, CTT-.02), .04, 6, 'grey', closed=True); f = CTQ[1:]+[(4.8, 30.5)]; slits(A, f, 13.55, (.08, .24, .40, .56))
    for s in S_: slits(A, mir(-1, f)[::-1] if s < 0 else f, 13.55, (.14, .30) if 0 else ()); slits(A, [(s*a, b) for a, b in f], 13.55, (.08, .24, .40, .56)) if s < 0 else None
    # the lower screen: its floor out over the low deck forward, flush down her sides, out to a round tub each side of the tower's back
    o = soft(BB[:4], 2)+BB[4:]; r = soft(BT, 2); hole = both_(CTQ[1:]+[(4.4, 30.45)])
    A.prism(both_([v for v in o if v[0] > .01]+[(4.38, 22.3), (4.38, 30.4)])[:0] or both_([(4.87, 30.35)]+BB[7:]+r[1:-1]), FB-.1, FB-.02, 'grey'); cap_(A, both_([(4.87, 30.35)]+BB[7:]+r[1:-1]), FB); nose = [v for v in o if v[1] >= 30.35]
    for s in S_:
        m = lambda v: mir(s, v); ring = nose+[(4.87, 30.35), (4.8, 30.35)]+[(a*1.004, b) for a, b in CTQ[::-1]]; A.prism(m([v for v in ring if v[0] > .001]+[(.001, 37.95), (.001, 39.5)]), FB-.1, FB-.02, 'grey'); cap_(A, m([v for v in ring if v[0] > .001]+[(.001, 37.95), (.001, 39.5)]), FB)
        wall_(A, m(o), FB-.1, TB_); wall_(A, m(r), FB-.1, TB_); [fin(A, [(s*a, FB, b), (s*a, TB_-.05, b), (s*c, FB, d)]) for a, b, c, d in ((2.75, 38.3, 2.55, 37.6), (3.85, 37.05, 3.6, 36.8), (6.8, 20.4, 6.3, 20.4), (5.1, 18.1, 4.9, 18.6))]; lamp_(A, s*5.9, FB, 20.0, s*pi/2)
    # the upper one: from the lockers on her roof round the back of the tower
    u = BA[:3]+soft(BA[2:], 2)[1:]; g = both_([(3.0, 30.4)]+[v for v in u if v[0] > .01]); A.prism(g, FA-.1, FA-.02, 'grey'); cap_(A, g, FA)
    for s in S_:
        m = lambda v: mir(s, v); wall_(A, m(u), FA-.1, TA); k = m([(2.9, 30.45), (2.9, 32.9), (3.5, 33.6), (4.72, 33.6), (4.79, 30.45)]); walls(A, k, CTT-.02, TA-.02); cap_(A, k, TA); A.tube(at_(k, TA), .04, 6, 'grey', closed=True); drum(A, s*3.6, 32.0, [(.42, TA), (.42, TA+.14), (.3, TA+.2), (.3, TA+.4), (.22, TA+.58), (0, TA+.66)], 24)
        fin(A, [(s*4.4, FA, 20.8), (s*4.4, TA-.05, 20.8), (s*3.9, FA, 20.8)]); A.box(.95, .1, .05, s*4.43, 13.85, 31.9, .01, 'red', RY(s*pi/2)) if 0 else None
        # the coved lockers before the tower, a lamp beside
        with A.at(T(s*2.75, FA, 28.9)): A.side([(-.95, 0), (-.95, 1.15), (-.75, 1.6), (-.3, 1.85), (.95, 1.85), (.95, 0)][::-1], .62, 0, mat='grey') if 0 else A.loft([[(e*.62, v, c) for c, v in ((-.95, 0), (-.95, 1.15), (-.75, 1.6), (-.3, 1.85), (.95, 1.85), (.95, 0))] for e in S_], 'grey', caps=True)
        lamp_(A, s*4.05, FA, 27.4, s*.9); A.tube([(s*4.2, TB_, 30.9), (s*4.25, 18.6, 30.9)], .03, 5, 'rail')
def director(out):
    "the director on the conning tower's roof"
    A = P('Fore_Director'); out.append(A); drum(A, 0, 33.8, [(1.95, CTT), (1.95, 15.25), (0, 15.28)], 52); c = circ(0, 33.8, 1.95, 44); cap_(A, c, 15.3); rail_(A, c+c[:1], 15.3, h=1.0, every=1.2)
    dish_dir(A, 0, 15.3, 33.8, 0, False)


# ---- her tower ------------------------------------------------------------------------------------------------------------------------------------------------
TF = [(1.29, 27.36), (2.48, 27.02), (3.22, 26.34), (3.63, 25.49), (3.85, 21.6), (3.3, 19.9), (2.1, 19.3)]
TM = [(1.23, 26.48), (2.29, 26.25), (2.95, 25.8), (3.37, 25.28), (3.65, 21.9), (3.1, 20.7), (1.9, 20.2)]
BG = [(0, 27.54), (1.28, 27.43), (2.55, 27.06), (3.57, 26.54), (4.12, 25.95), (4.63, 23.58), (4.58, 20.84), (3.78, 19.52), (2.27, 19.05), (0, 18.95)]
RM = [(0, 27.13), (1.25, 27.02), (2.46, 26.66), (3.38, 26.12), (4, 25.39), (4.44, 23.58), (4.35, 21.36), (3.65, 20.06), (2.22, 19.65), (0, 19.55)]
S0 = [(1.2, 25.91), (2.44, 25.57), (3.34, 24.98), (3.6, 22.2), (2.9, 21)]; S1_ = [(1.06, 25.47), (2.15, 25.2), (2.87, 24.66), (3.1, 22.3), (2.4, 21.2)]
RG = [(0, 27.94), (1.29, 27.77), (2.3, 27.15), (2.94, 26.19), (3.3, 24.88), (3.35, 22.33), (2.91, 20.78), (1.65, 20), (0, 19.91)]
SD_ = [(0, 27.55), (1.1, 27.35), (1.9, 26.7), (2.35, 25.6), (2.5, 24.0), (2.45, 22.2), (2.0, 21.0), (0, 20.7)]
def tower(out):
    A = P('Tower'); A.crease = 24; out.append(A); f = lambda q, y: at_(both_([v for v in q if v[0] > .01]), y); g = lambda q: both_([v for v in q if v[0] > .01])
    A.loft([f(TF, D1-.05), f(TF, SF)], 'grey', caps=False); A.loft([f(TM, SF), f(TM, GB+.02)], 'grey', caps=False); A.prism(g(TF), SF-.1, SF, 'grey')
    for s in S_:
        for z, y in ((25.0, 11.2), (23.0, 12.7) if 0 else (22.6, 11.2), (25.0, 13.4), (22.6, 13.4), (24.6, 15.5), (22.4, 15.5)): eye(A, s*3.87, y, z, s*pi/2, .15)
        A.door(s*3.85, D1+.1, 24.0, 'x+' if s > 0 else 'x-', .72, 1.6); A.door(s*3.85, FA+.05, 23.2, 'x+' if s > 0 else 'x-', .72, 1.6); A.rungs(s*3.87, FA+.1, SF, 24.9, 'x+' if s > 0 else 'x-', .42, .33, .12); [A.box(.5, .1, .05, s*3.67, 18.65, z, .01, 'black', RY(s*pi/2)) for z in (25.1, 23.0)]; slits(A, [(s*a, b) for a, b in TM[:4]], 18.65, (.2, .75))
        # the signal stages: one round her front, one a step higher out over each quarter
        q = mir(s, [(3.3, 20.0), (3.3, 23.3), (4.3, 23.3), (4.95, 22.6), (5.1, 21.2), (4.95, 19.6), (4.3, 18.6), (3.0, 18.1), (.01, 18.0), (.01, 20.0)])[::-1]; slab(A, q, SA, .12); rails(A, mir(s, [(3.75, 23.25), (4.3, 23.2), (4.85, 22.55), (5.0, 21.2), (4.85, 19.65), (4.25, 18.7), (2.95, 18.2), (.05, 18.1)]), SA); A.box(.95, 1.1, .8, s*4.25, SA+.55, 22.2, .05, 'grey')
        with A.at(T(s*3.9, SA, 19.3)): A.lathe([(.55, 0), (.55, .06), (.2, .12), (.16, 1.0), (.22, 1.05), (0, 1.1)], ax='y', seg=20, mat='grey'); A.box(.5, .4, .7, 0, 1.3, 0, .06, 'grey'); [A.cyl(.11, .3, e, 1.35, .45, 'z', 12, .02, 'dark') for e in (-.15, .15)]; A.box(.9, .12, .2, 0, 1.6, 0, .03, 'grey')
        lamp_(A, s*4.0, SF, 25.2, s*pi/2)
    q = both_([(1.2, 28.75), (2.4, 28.3), (3.5, 27.3), (4.5, 25.9), (4.6, 24.4), (3.8, 23.8)]); slab(A, q, SF+.02, .12); rails(A, q, SF+.02); A.lathe([(.28, 0), (.28, .9), (.2, .95), (.2, 1.1), (.27, 1.15), (.27, 1.4), (.1, 1.5), (0, 1.5)], 0, SF, 28.25, 'y', 18, 'brass'); A.lathe([(.3, 0), (.25, .5), (.25, .55), (0, .56)], -2.6, SF, 27.6, 'y', 16, 'grey')
    # the gallery: a deep rounded pan, the front carried up plain, a shuttered recess down each side, the rim over it
    G = P('Tower_Gallery'); G.crease = 30; out.append(G); k = lambda q, m, y: [(x*m, y, 23.6+(z-23.6)*m) for x, _, z in f(q, 0)]; yo, y1 = 20.9, 22.2
    G.loft([k(BG, m, y) for m, y in ((.74, GB), (.86, GB+.05), (.94, GB+.2), (.985, GB+.5), (1, GB+.85), (1, yo))], 'grey', caps=True); G.loft([k(RM, 1.0, y1), k(RM, 1.0, GR)], 'grey', caps=False); R = at_(g(RM), GR); G.tube(R, .06, 6, 'grey', closed=True); G.tube([(x, y+.02, z) for x, y, z in k(RM, .985, GR)], .04, 5, 'black', closed=True); n_ = k(RM, .975, GR); G.loft([n_, k(RM, .975, GF_)], 'grey', caps=False); G.prism(g(RM), y1-.06, y1, 'grey'); cap_(G, [(x, z) for x, _, z in k(RM, .98, 0)], GF_)
    G.prism(both_([(3.9, 26.3), (3.95, 23.6), (3.9, 20.9), (3.0, 20.6)])[:0] or both_([(3.0, 26.0), (3.8, 25.6), (3.8, 21.3), (3.0, 20.6)]), yo-.02, y1, 'grey', top=False, bottom=False)
    top = RM[:5]; lo = BG[:5]; fr_ = [(-x, z) for x, z in lo[:0:-1]]+lo; ft = [(-x, z) for x, z in top[:0:-1]]+top; G.loft([at_(fr_, yo), at_(ft, y1)], 'grey', caps=False, closed=False); af = BG[6:]; at2 = RM[6:]; G.loft([at_(af+[(-x, z) for x, z in af[-2::-1]], yo), at_(at2+[(-x, z) for x, z in at2[-2::-1]], y1)], 'grey', caps=False, closed=False)
    for s in S_:
        G.add([(s*BG[4][0], yo, BG[4][1]), (s*RM[4][0], y1, RM[4][1]), (s*3.78, y1, 25.6), (s*3.78, yo, 25.6)], [(0, 1, 2, 3)[::s]], 'grey'); G.add([(s*BG[6][0], yo, BG[6][1]), (s*RM[6][0], y1, RM[6][1]), (s*3.78, y1, 21.35), (s*3.78, yo, 21.3)], [(3, 2, 1, 0)[::s]], 'grey'); G.tube([(s*(x+.02), yo+.02, z) for x, z in BG[4:7]], .035, 5, 'black')
        [G.box(1.25, .85, .1, s*3.86, 21.6, z, .03, 'grey', RY(s*pi/2)) for z in (24.9, 23.3, 21.9) if z != 21.9]; [G.cube(1.0, .1, .04, s*3.93, 21.85, z, 'black', RY(s*pi/2)) for z in (24.9, 23.3)]
        G.box(1.0, 1.0, .9, s*4.1, 20.0, 20.0, .05, 'grey') if 0 else None
    slab(G, both_([(1.15, 26.9), (1.15, 29.5), (.6, 30.1)]), 21.75, .1); fin(G, [(0, 21.65, 27.2), (0, 21.65, 29.8), (0, 20.9, 27.3)]); rails(G, [(1.1, 28.3), (1.1, 29.45), (.55, 30.0), (-.55, 30.0), (-1.1, 29.45), (-1.1, 28.3)], 21.75)
    with G.at(T(0, 21.75, 29.3) @ RY(-.9)): G.lathe([(.42, 0), (.42, .08), (.22, .14), (.2, .85), (.3, .95), (.3, 1.2), (.1, 1.35), (0, 1.36)], ax='y', seg=20, mat='grey'); G.cyl(.26, 1.3, 0, 1.15, .1, 'x', 16, .05, 'grey'); [G.cyl(.36, .22, s*.72, 1.15, .1, 'x', 18, .04, 'grey') for s in S_]; G.beam((-1.5, 1.45, .1), (1.5, 1.45, .1), .07, .1, 'grey')
    # the shaft over it, its houses, the ring, the slitted drum
    A.loft([f(S0, GF_-.05), f(S1_, RB+.02)], 'grey', caps=False); e = lambda q0, q1, t: [(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for a, b in zip(q0, q1)]
    for y, ts in ((24.85, (.12, .42, .8)), (26.3, (.18, .6))): q = e(S0, S1_, (y-GF_)/(RB-GF_)); [slits(A, [(s*a, b) for a, b in q[:4]], y, ts) for s in S_]
    for s in S_: A.loft([[(s*a, y, b) for a, b in ((3.2, 24.6), (4.15, 24.6), (4.15, 21.6), (3.0, 21.3))] for y in (GF_-.03, 24.25)], 'grey', caps=True); A.box(.6, .1, .05, s*4.16, 23.7, 23.4, .01, 'black', RY(s*pi/2)); A.door(s*1.1, GF_+.05, 26.75, 'z+', .6, 1.3) if 0 else None; truss(A, s, (3.2, 27.15, 24.5), (9.2, 27.45, 24.3), 1.15, .8); [A.rod((s*4.6, 26.7, 24.5), (s*3.3, 26.0, 24.6), .05, 5, 'grey')]; A.box(.6, 1.1, .12, s*3.52, 27.55, 23.2, .03, 'grey', RY(s*pi/2)); [A.cyl(.09, .1, s*3.62, 27.15+.25*i, 23.05+.3*j, 'x', 10, .02, 'white') for i in range(4) for j in (0, 1)]
    H = P('Tower_Head'); H.crease = 30; out.append(H); H.loft([f(RG, RB), f(RG, RT)], 'grey', caps=False); H.prism(g(RG), RB-.02, RB+.04, 'grey'); H.tube(f(RG, RT), .06, 6, 'grey', closed=True); H.loft([k(RG, .975, RT), k(RG, .975, 27.3)], 'grey', caps=False); H.tube([(x, y+.03, z) for x, y, z in k(RG, .98, RT)], .045, 5, 'black', closed=True); cap_(H, [(x, z) for x, _, z in k(RG, .98, 0)], 27.3)
    H.loft([f(SD_, 27.25), f(SD_, DD-.04)], 'grey', caps=False); cap_(H, g(SD_), DD); H.tube(f(SD_, DD-.03), .045, 6, 'grey', closed=True); [slits(H, [(s*a, b) for a, b in SD_[:7]], 29.1, (.06, .2, .36, .52, .68, .84)) for s in S_]
    # her main director: the pedestal, the house wider than it is deep, two arms out each side, the hooded glasses on its roof
    c = 23.6; drum(H, 0, c, [(1.6, DD), (1.6, DD+.12), (1.35, DD+.2), (1.3, 30.5), (0, 30.5)], 48); H.ring(1.55, .05, 0, DD+.3, c, 'y', 44, 6, 'grey')
    with H.at(T(0, 30.4, c)):
        o = lambda w, a, b, v, m=.55: [(-w, v, -a+m), (-w, v, b-m), (-w+m, v, b), (w-m, v, b), (w, v, b-m), (w, v, -a+m), (w-m, v, -a), (-w+m, v, -a)]; H.loft([o(2.2, 2.0, 2.2, 0, .4), o(2.25, 2.1, 2.3, .55, .4), o(2.75, 2.35, 2.6, .6, .35), o(2.75, 2.35, 2.6, 1.85, .35), o(2.6, 2.15, 2.4, 2.05, .35), o(1.9, 1.5, 1.6, 2.2, .4), o(1.6, 1.25, 1.35, 2.5, .4), o(1.5, 1.15, 1.25, 2.56, .4)], 'grey', caps=True)
        for s in S_:
            for z, l in ((1.75, 4.75), (-1.6, 4.75)): H.cyl(.34, l-2.5, s*(2.5+(l-2.5)/2), 1.35, z, 'x', 24, .08, 'grey'); H.cyl(.43, .9, s*(l-.35), 1.35, z, 'x', 26, .12, 'grey'); H.cyl(.16, .06, s*(l-.35), 1.35, z+.43, 'z', 14, .01, 'dark'); H.cyl(.5, .5, s*2.85, 1.35, z, 'x', 26, .08, 'grey'); H.beam((s*3.0, .72, z), (s*(l-.2), .72, z), .5, .05, 'grey')
            H.push(T(s*.95, 2.5, .65) @ RX(-.5)); H.cyl(.3, .7, 0, .15, 0, 'z', 18, .05, 'grey'); H.cyl(.19, .04, 0, .15, .37, 'z', 14, .01, 'dark'); H.pop(); [H.cube(.42, .2, .05, s*x, 1.3, 2.61, 'black') for x in (.55, 1.5)]; H.rungs(s*2.0, .1, 2.0, 2.5, 'z+', .4, .33, .32)
        H.lathe([(.55, 2.8), (.6, 3.0), (.6, 3.35), (.45, 3.6), (.2, 3.7), (0, 3.72)], 0, 0, .0, 'y', 22, 'grey') if 0 else None; H.loft([[(a*w, v, b*w-.1) for a, b in ((-.5, .5), (.5, .5), (.6, -.3), (.35, -.65), (-.35, -.65), (-.6, -.3))] for w, v in ((1, 2.54), (1.05, 3.0), (1, 3.3), (.7, 3.45))][::-1], 'grey', caps=True); H.cube(.5, .3, .04, 0, 3.1, .46, 'black'); H.rod((0, 2.7, -1.15), (0, 6.35, -1.15), .035, 5, 'rail')


# ---- the lattice mast braced off the back of her tower -------------------------------------------------------------------------------------------------------
def radar_head(p, y, z, k=1.0):
    "the round pedestal, two mesh dishes back to back, the lamp over all"
    drum(p, 0, z, [(.62*k, y), (.58*k, y+.1), (.45*k, y+2.3*k), (.45*k, y+2.5*k), (.62*k, y+2.6*k), (.6*k, y+3.0*k), (.3*k, y+3.3*k), (0, y+3.35*k)], 28); mesh(p, (0, y+2.55*k, z+.75*k), 2.9*k, 1.25*k, .3, -.06, .9, .06); mesh(p, (0, y+2.75*k, z-.75*k), 3.2*k, 1.25*k, pi+.2, -.1, .9, .36); [p.rod((.12*c, y+3.3*k, z+.12*d), (.12*c, y+4.0*k, z+.12*d), .025, 4, 'grey') for c, d in ((1, 1), (1, -1), (-1, 1), (-1, -1))]; [p.box(.65, .04, .65, 0, y+v*k, z, .01, 'grey') for v in (3.75, 4.05)]; p.cyl(.14, .22, 0, y+3.9*k, z, 'y', 12, .02, 'glass')
def lattice_mast(out):
    M = P('Lattice_Mast'); M.crease = 28; out.append(M); y0, y1 = 27.2, 34.05; B = lambda t, a, b: (a*lerp(1.3, .85, t), lerp(y0, y1-.1, t), lerp(17.25, 16.8, t) if b > 0 else lerp(14.9, 15.3, t))
    q = both_([(1.7, 20.6), (1.65, 14.5), (1.2, 14.0)]); slab(M, q, y0, .16); rails(M, [(1.68, 19.6), (1.6, 14.55), (1.15, 14.08), (-1.15, 14.08), (-1.6, 14.55), (-1.68, 19.6)], y0); [fin(M, [(s*1.5, y0-.14, 20.9), (s*1.5, y0-.14, 14.4), (s*1.5, y0-.4, 14.4), (s*1.5, y0-.95, 20.9)]) for s in S_]
    for a in S_: [M.tube([B(0, a, b), B(1, a, b)], .13, 9, 'grey') for b in S_]
    T_ = (0, .2, .4, .62, .82, 1)
    for i, (t, u) in enumerate(zip(T_, T_[1:])):
        for (a, b), (c, d) in (((1, 1), (1, -1)), ((-1, 1), (-1, -1)), ((1, 1), (-1, 1)), ((1, -1), (-1, -1))): M.rod(B(u, a, b), B(u, c, d), .06, 6, 'grey'); M.rod(B(t, a, b) if i % 2 else B(t, c, d), B(u, c, d) if i % 2 else B(u, a, b), .055, 6, 'grey')
    M.rungs(0, y0+.1, y1-.1, 15.15, 'z-', .4, .33, .1); 
    for s in S_: M.tube([(s*1.45, y0-.1, 14.6), (s*1.2, 25.2, 17.2), (s*1.3, 22.55, 19.55)], .14, 9, 'grey'); M.tube([(s*1.5, y0-.8, 20.6), (s*1.3, 23.5, 18.95)], .1, 8, 'grey'); M.tube([(s*1.45, y0-.15, 17.3), (s*1.2, 25.2, 17.2)], .1, 8, 'grey')
    [M.rod((-1.2, y, z), (1.2, y, z), .08, 6, 'grey') for y, z in ((25.2, 17.2), (23.5, 18.95))]
    q = both_([(.8, 18.9), (1.25, 18.2), (1.3, 15.2), (.5, 12.4)]); slab(M, q, y1, .22); rails(M, q+q[:1], y1); M.loft([[(x*m, y, 16.1+(z-16.1)*m) for x, z in q] for m, y in ((.75, y1-.5), (.97, y1-.2))], 'grey', caps=True); M.box(1.3, .7, .5, 0, y1+.4, 18.5, .06, 'grey'); [M.rod((0, y1+.1, 12.9), (0, y1+2.6, 12.7), .05, 5, 'grey'), M.box(.3, .5, .3, 0, y1+2.7, 12.7, .05, 'grey')]; radar_head(M, y1, 16.05)


# ---- her funnels ------------------------------------------------------------------------------------------------------------------------------------------------
def stack_(p, z, a, b, y0, ys, yl, yd, rise):
    "base, rolled collar, plain shaft, flared lip, the trunk raked over it, the caged dome"
    N = 72; ring = lambda y, k=0.0, e=0.0: [(x*(1+k/a), y, z+e+q*(1+k/b)) for x, q in oval(a, b, N, .35)]; p.loft([ring(y0, .5), ring(ys-.5, .5), ring(ys-.38, .72), ring(ys-.12, .86), ring(ys+.14, .78), ring(ys+.34, .48), ring(ys+.4, .05)], 'grey', caps=False)
    p.loft([ring(ys, 0), ring(yl, 0)], 'grey', caps=False); [p.tube(ring(y, .01), .03, 5, 'grey', closed=True) for y in (lerp(ys, yl, .5), yl-.5, yl-1.5)]; p.loft([ring(yl, .02), ring(yl-.04, .5), ring(yl+.06, .56), ring(yl+.44, -.1)], 'dark', caps=False)
    top = lambda q: yl+lerp(.7, .7+rise, max(0, min(1, (q-z+b)/(2*b)))); o = ring(0, -.12); rim = [(x*.95, top(q), z+(q-z)*.97) for x, _, q in o]; p.loft([ring(yl+.42, -.1), rim], 'dark', caps=False); p.loft([[(x*.96, y-.02, z+(q-z)*.96) for x, y, q in rim], [(x*.93, yl-.3, z+(q-z)*.93) for x, _, q in o]], 'black', caps=False); p.prism([(x*.94, z+(q-z)*.94) for x, _, q in o], yl-.35, yl-.3, 'black'); p.tube(rim, .05, 6, 'dark', closed=True)
    [p.add([(s*.03, yl-.3, z+q), (s*a*.85, yl-.3, z+q), (s*a*.8, top(z+q)-.35, z+q), (s*.03, top(z+q)-.35, z+q)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'black') for s in S_ for q in (-b*.45, 0, b*.45)]
    for i in range(0, N, 6): x, y, q = rim[i]; p.tube([(x*math.cos(t), lerp(y, yd, math.sin(t)), z+(q-z)*math.cos(t)) for t in [pi/2*j/6 for j in range(7)]], .03, 4, 'dark')
    p.tube([(x*.6, lerp(y, yd, .8), z+(q-z)*.6) for x, y, q in rim], .025, 4, 'dark', closed=True); return lambda q: a*math.sqrt(max(0, 1-(q/b)**2))
def funnels(out):
    A = P('Fore_Funnel'); A.crease = 30; out.append(A); z, a, b = FZ, 2.75, 5.05; stack_(A, z, a, b, D1-.05, 12.55, 21.25, 23.6, 1.2)
    g = [(1.9, 14.1), (3.5, 13.1), (4.6, 11.9), (4.55, 10.8), (3.6, 9.8), (3.5, 6.8), (4.15, 5.5), (4.15, 4.1), (3.0, 2.7), (1.9, 1.4)]; slab(A, both_(soft(g, 2)), 17.62, .14); rails(A, both_(soft([(x-.08, lerp(q, z, .01)) for x, q in g], 2)), 17.62)
    for s in S_:
        for x, q in ((.45, z+b-.02), (.95, z+b-.12)): A.tube([(s*x, 12.7, q+.28), (s*x, 20.9, q+.28), (s*x, 21.3, q+.34)], .2, 12, 'grey'); [A.ring(.24, .05, s*x, y, q+.28, 'y', 16, 5, 'grey') for y in (15.2, 18.6)]; A.cyl(.15, .04, s*x, 21.32, q+.36, 'y', 12, .01, 'black')
        for x, q in ((.5, z-b-.28),): A.tube([(s*x, 12.7, q), (s*x, 20.7, q), (s*x, 21.1, q-.15), (s*x, 21.3, q-.5)], .22, 12, 'grey'); A.cyl(.17, .04, s*x, 21.34, q-.54, 'z', 12, .01, 'black'); A.ring(.27, .06, s*x, 19.0, q, 'y', 16, 5, 'grey')
        w = 2.72; A.rungs(s*w, 12.9, 18.0, 7.7, 'x+' if s > 0 else 'x-', .42, .33, .12); A.rungs(s*(w-.05), 17.8, 21.3, 5.9, 'x+' if s > 0 else 'x-', .42, .33, .12); A.tube([(s*2.72, 19.0, 9.3), (s*3.0, 19.0, 9.3)], .05, 6, 'grey'); [A.cyl(.1, .5, s*3.05, 19.25, 9.3+e, 'y', 10, .02, 'brass') for e in (-.55, .55)]; A.rod((s*3.05, 19.0, 8.7), (s*3.05, 19.0, 9.9), .05, 6, 'grey'); A.rod((s*3.05, 17.6, 9.3), (s*3.05, 19.0, 9.3), .05, 6, 'grey')
        for q, y in ((11.0, 20.95), (4.9, 20.98)): x = a*math.sqrt(1-((q-z)/b)**2)+.0; A.rod((s*x, y, q), (s*(x+.55), y, q), .05, 5, 'grey'); A.rod((s*(x+.5), y, q), (s*(x+.55), y+7.2, q), .035, 5, 'rail')
        scope(A, s*3.6, 17.62, 4.9, s*pi/2); A.rungs(s*3.45, D1+.1, 12.6, 7.0, 'x+' if s > 0 else 'x-', .42, .33, .14)
    scope(A, 0, 17.62, 2.0, pi)
    B = P('After_Funnel'); B.crease = 30; out.append(B); z, a, b = AZ, 2.15, 3.2; stack_(B, z, a, b, D1-.05, 13.35, 20.95, 22.75, 1.1)
    for s in S_:
        for x, q in ((.5, z-b-.26), (1.3, z-b+.55)): B.tube([(s*x, 13.5, q), (s*x, 20.8, q), (s*x, 21.1, q-.15), (s*x, 21.25, q-.45)], .2, 12, 'grey'); [B.ring(.25, .05, s*x, y, q, 'y', 16, 5, 'grey') for y in (15.6, 20.2)]; B.cyl(.15, .04, s*x, 21.28, q-.48, 'z', 12, .01, 'black')
        q = mir(s, [(1.5, -25.9), (3.5, -25.9), (3.7, -26.8), (3.5, -28.2), (1.9, -28.4)])[::-1]; slab(B, q, 16.32, .12); rails(B, mir(s, [(1.6, -25.95), (3.42, -25.95), (3.62, -26.8), (3.42, -28.15), (2.1, -28.35)]), 16.32); fin(B, [(s*1.9, 16.2, -27.2), (s*3.5, 16.2, -27.2), (s*1.9, 15.2, -27.2)]); B.rungs(s*2.85, D1+.1, 13.4, -30.2, 'x+' if s > 0 else 'x-', .42, .33, .14)
        for q, y in ((-28.0, 20.0), (-31.0, 20.0)): x = a*math.sqrt(max(0, 1-((q-z)/b)**2)); B.rod((s*x, y, q), (s*(x+.5), y, q), .05, 5, 'grey'); B.rod((s*(x+.45), y, q), (s*(x+.5), y+7.0, q), .035, 5, 'rail')
    block(B, both_([(1.7, -23.9), (2.5, -24.6), (2.5, -27.2)]), D1-.02, 12.4); rails(B, mir(1, [(2.4, -27.1), (2.4, -24.65), (1.65, -24.0), (-1.65, -24.0), (-2.4, -24.65), (-2.4, -27.1)]), 12.4)


# ---- her boats and directors in the waist, the stands for her guns -----------------------------------------------------------------------------------------------
def waist(out):
    A = P('Waist'); A.crease = 24; out.append(A); B = P('Boats'); out.append(B)
    for s in S_:
        drum(A, s*6.7, 2.95, [(1.0, MD(6.7, 2.9)-.05), (1.0, 13.9)], 40); dish_dir(A, s*6.7, 14.3, 2.95, s*.15); drum(A, s*6.05, -25.4, [(.95, D2-.03), (.95, 13.1)], 40); dish_dir(A, s*6.05, 13.5, -25.4, pi-s*.12); [A.tube([(s*6.7+1.02*math.sin(t), y, 2.95+1.02*math.cos(t)) for t in [2*pi*i/36 for i in range(36)]], .04, 5, 'grey', closed=True) for y in (D1+.05,)]
        motorboat(B, s*6.15, D2+.75, -13.7, 0, 12.2, 3.2, 1.6); [B.loft([[(s*6.15-1.1, D2, -13.7+e+f), (s*6.15+1.1, D2, -13.7+e+f), (s*6.15+.8, D2+.95, -13.7+e+f), (s*6.15-.8, D2+.95, -13.7+e+f)] for f in (-.07, .07)], 'grey', caps=True) for e in (-3.4, 2.6)]
        for x, y, z, r in ((5.4, D1, 2.0, .3), (7.6, D2, -21.6, .32), (7.5, D2, -29.0, .32)): A.lathe([(r*.6, 0), (r*.6, .55), (r, .62), (r, .85), (r*.8, .95), (0, .97)], s*x, y, z, 'y', 20, 'grey')
        A.box(1.2, .9, .8, s*9.6, MD(9.6, 30)+.45, 30.4, .05, 'grey'); A.box(1.2, .9, .8, s*9.6, MD(9.6, 30)+.45, 31.9, .05, 'grey'); [A.box(1.3, .55, 1.3, s*x, MD(x, z)+.27, z, .12, 'grey') for x, z in ((10.0, 12.0), (11.9, -8.4), (12.1, -18.0), (10.6, -47.6), (9.9, -33.6))]; [A.lathe([(.28, 0), (.28, .5), (.44, .58), (.44, .78), (.3, .9), (0, .92)], s*x, MD(x, z), z, 'y', 20, 'grey') for x, z in ((8.6, 26.2), (8.4, 21.6), (11.4, 7.4), (11.6, -16.4))]
    for x, z, l, w in ((1.7, -5.9, 8.0, 2.2), (.9, -15.3, 9.8, 2.7), (-1.7, -7.0, 8.4, 2.3)): pulling(B, x, D1+.55, z, 0, l, w, 1.05); [B.box(w*.62, .6, .14, x, D1+.3, z+e*l, .02, 'grey') for e in (-.27, .27)]
    b = (0, 13.55, 1.0); B.tube([(0, 13.5, -22.4), (0, 13.53, -11), b], .2, 12, 'grey'); B.cyl(.3, .5, 0, 13.55, .75, 'z', 14, .04, 'grey'); [B.tube([(.0, 13.4, -2.4), (s*.95, D1, -1.0)], .07, 7, 'grey') for s in S_]; B.tube([(0, 13.4, -2.4), (0, D1, -4.3)], .1, 8, 'grey'); [B.rod((e*.12, 14.0, .9), (e*.12, 26.6, -22.5), .022, 4, 'rail') for e in (-1, 1)]; B.box(.35, .5, .4, 0, 14.0, .95, .05, 'grey')
    G = P('Gun_Seats'); out.append(G)
    for s in S_:
        for (x, y, z, _), d in zip(Q37, (D1, D2)): drum(G, s*x, z, [(2.15, d), (2.15, d+.06), (1.75, y-.04), (0, y-.04)], 48)
        x, y, z = MG; G.lathe([(.42, y-.02), (.42, y), (0, y)], s*x, 0, z, 'y', 22, 'grey')
    for (y, z), d in zip(C100, (D2, None)):
        drum(G, 0, z, [(2.35, (d or MD(0, z))-.05), (2.35, y-.55), (2.8, y-.2), (2.85, y-.14), (2.85, y-.04), (0, y-.04)], 56); c = circ(0, z, 2.78, 48); rail_(G, [v for v in c] + c[:1], y-.04, h=.9, every=1.2); G.door(2.36, (d or DA)+.1, z, 'x+', .7, 1.5); G.rungs(0, (d or DA)+.2, y-.2, z-2.36, 'z-', .4, .33, .1)


# ---- her mainmast through its box ------------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    M = P('Mainmast'); M.crease = 28; out.append(M); z = MZ; drum(M, 0, z, [(.85, D1), (.85, D1+.1), (.66, D1+.25), (.62, 20.0), (.56, 27.2)], 32); M.rungs(0, 19.1, 27.0, z-.58, 'z-', .42, .33, .13)
    lo = both_([(3.4, -21.6), (4.9, -21.95), (4.1, -25.2), (3.2, -25.5)]); hi = both_([(3.6, -20.75), (5.2, -21.3), (4.2, -25.3), (3.3, -25.6)]); mi = [(lerp(a[0], b[0], .9), lerp(a[1], b[1], .9)) for a, b in zip(lo, hi)]; M.loft([at_(lo, 16.75), at_(mi, 17.6), at_(hi, 18.9)], 'grey', caps=False); M.prism(lo, 16.72, 16.77, 'grey'); cap_(M, hi, 18.92); M.tube(at_(hi, 18.9), .05, 6, 'grey', closed=True); rails(M, hi+hi[:1], 18.92); [eye(M, s*a, 18.3, b, w if s > 0 else -w, .15) for s in S_ for a, b, w in ((2.2, -20.95, 0), (4.72, -23.2, 1.85))]
    for s in S_: ball_dir(M, s*3.1, 18.92, -23.0, s*.5); M.tube([(s*1.2, 25.0, z-.5), (s*3.5, D2 if 0 else D1, -27.8)], .3, 14, 'grey')
    y = 24.7; q = both_([(1.0, -21.8), (2.15, -22.5), (2.15, -23.6), (.9, -26.0)]); slab(M, q, y, .14); rails(M, q+q[:1], y); M.loft([[(x*m, v, z-.4+(w-z+.4)*m) for x, w in q] for m, v in ((.4, y-.75), (.95, y-.12))], 'grey', caps=True)
    for s in S_: M.lathe([(.6, 0), (.6, .2), (.55, .25), (.55, .95), (.45, 1.2), (.2, 1.32), (0, 1.34)], s*1.5, y, -23.0, 'y', 26, 'grey'); truss(M, s, (.5, 26.6, z), (6.3, 28.0, z-.3), .9, .9, 6)
    M.cyl(.4, .25, 0, y+.9, -25.2, 'z', 20, .05, 'grey'); M.cyl(.2, .9, 0, y+.45, -25.2, 'y', 14, .03, 'grey'); M.beam((0, y+1.25, -24.6), (0, y+1.25, -26.3), .1, .1, 'grey')
    y = 27.25; q = both_([(.9, -21.6), (1.3, -22.3), (1.3, -24.0), (.55, -28.2)]); slab(M, q, y, .2); rails(M, q+q[:1], y); M.loft([[(x*m, v, z+(w-z)*m) for x, w in q] for m, v in ((.55, y-.6), (.96, y-.18))], 'grey', caps=True); radar_head(M, y, z, .92); M.lathe([(.38, 0), (.38, .7), (.3, .95), (0, 1.08)], .0, y, -27.1, 'y', 22, 'grey'); [M.cyl(.12, .14, .95, y+.35+.3*i, -22.6, 'z', 10, .02, 'white') for i in range(3)]
    # the lattice pole abaft it, its aerials
    L = lambda t, a, b: (a*lerp(.42, .17, min(1, t*2.2)), lerp(y, 32.6, t), lerp(-25.9, -26.6, min(1, t*2.2))+b*lerp(.42, .17, min(1, t*2.2))); [M.tube([L(t, a, b) for t in (0, .45, 1)], .05, 6, 'grey') for a in S_ for b in S_]
    for i in range(11): t, u = i/11, (i+1)/11; [(M.rod(L(u, *e), L(u, *f_), .025, 4, 'grey'), M.rod(L(t, *e), L(u, *f_), .025, 4, 'grey')) for e, f_ in (((1, 1), (1, -1)), ((1, -1), (-1, -1)), ((-1, -1), (-1, 1)), ((-1, 1), (1, 1)))]
    e = -26.6; M.rod((0, 32.5, e), (0, 33.8, e-.15), .05, 6, 'grey'); M.box(.4, .05, .4, 0, 33.5, e-.15, .01, 'grey'); M.lathe([(.08, 0), (.17, .2), (.08, .4), (.14, .6), (0, .85)], 0, 33.5, e-.15, 'y', 12, 'grey'); M.tube([(0, 32.5, e+1.5), (0, 32.5, e-1.4)], .05, 6, 'grey'); M.rod((0, 31.2, e+1.5), (0, 33.9, e+1.5), .04, 5, 'grey'); M.cyl(.14, .8, 0, 32.95, e-1.4, 'y', 10, .05, 'grey'); M.tube([(0, 30.0, e), (0, 30.3, e-1.7)], .05, 6, 'grey'); M.lathe([(.42, 0), (.16, 1.3), (.36, 1.35), (.36, 1.4), (0, 1.4)], 0, 30.3, e-1.7, 'y', 14, 'grey'); M.tube([(0, 28.1, e+.1), (0, 28.3, e-1.9)], .05, 6, 'grey'); M.ring(.6, .04, 0, 29.1, e-1.9, 'x', 24, 5, 'grey'); M.rod((0, 28.4, e-1.9), (0, 29.8, e-1.9), .03, 5, 'grey')


# ---- her after control -----------------------------------------------------------------------------------------------------------------------------------------
def after_control(out):
    A = P('After_Control'); A.crease = 24; out.append(A); low = both_([(1.2, -38.4), (2.05, -39.4), (2.25, -41.0), (2.25, -45.1)]); walls(A, low, D1-.03, 12.05); ps = [(0, -38.0), (1.4, -38.25), (2.35, -39.1), (2.7, -40.4), (2.7, -42.3), (3.15, -42.7), (3.3, -43.3), (3.15, -43.9), (2.7, -44.3), (2.55, -45.2), (2.4, -47.7)]; tail = both_([(2.55, -45.2), (2.4, -47.7)]); walls(A, tail, D2-.03, 12.0)
    q = both_(ps[1:]); walls(A, q, 11.95, 14.0); A.prism(q, 11.92, 11.97, 'grey'); cap_(A, q, 13.0); wi = [(x*.98, -43+(z+43)*.985) for x, z in q]; A.loft([at_(wi, 14.0), at_(wi, 13.0)], 'grey', caps=False); A.tube(at_(q, 14.0), .055, 6, 'grey', closed=True); A.tube([(x, 14.03, z) for x, z in wi], .04, 5, 'black', closed=True)
    up_ = [(1.2, -39.9), (1.85, -40.5), (1.95, -45.7)]; u = both_(up_); walls(A, u, 12.98, 15.17); cap_(A, u, 15.2); A.tube(at_(u, 15.17), .04, 6, 'grey', closed=True); rails(A, u+u[:1], 15.2)
    for s in S_:
        slits(A, [(s*a, b) for a, b in up_], 14.55, (.45, .68, .9)); slits(A, [(s*1.9, -45.72), (s*.1, -45.72)], 14.55, (.25, .7)); lamp_(A, s*2.35, 13.0, -42.9, s*pi/2); A.door(s*2.27, D1+.08, -43.2, 'x+' if s > 0 else 'x-', .72, 1.55); A.door(s*2.5, D2+.08, -46.6, 'x+' if s > 0 else 'x-', .72, 1.6); eye(A, s*2.46, 11.2, -47.2, s*pi/2, .15); [A.box(.3, .9, .7, s*2.98, 9.0 if 0 else D2+.9, z, .03, 'grey') for z in (-39.8, -41.0)]; scope(A, s*1.6, 13.0, -46.8, pi-s*.6); fin(A, [(s*2.45, 12.0, -46.5), (s*2.45, 13.95, -46.5), (s*2.2, 13.0, -46.5)])
    drum(A, 0, -41.35, [(.9, 15.18), (.88, 17.1)], 40); dish_dir(A, 0, 17.5, -41.35, pi+.1); ball_dir(A, 0, 15.2, -44.2, pi); A.rungs(0, 15.3, 17.5, -40.44, 'z+', .42, .33, .12); A.tube([(-1.75, 13.0, -46.8), (-1.8, 20.8, -46.8)], .06, 6, 'grey'); A.lathe([(.3, 0), (.2, .5), (0, .8)], -1.75, 13.0, -46.8, 'y', 14, 'grey')


def rigging(out):
    W = P('Rigging'); out.append(W)
    for s in S_:
        for a, b, d in (((s*1.2, 34.1, 12.7), (s*1.0, 27.3, -21.9), .7), ((s*1.6, 27.3, 14.2), (s*1.9, 27.0, -22.0), .4), ((s*4.2, 27.4, 24.4), (s*2.6, 27.7, -23.1), .5)): A, B = Vector(a), Vector(b); n = 14; W.tube([A+(B-A)*(i/n)-Vector((0, 4*d*(i/n)*(1-i/n), 0)) for i in range(n+1)], .014, 4, 'rail')
        for t in (.45, .6, .75, .9): W.rod((s*lerp(3.2, 9.2, t), 27.2, 24.4), (s*lerp(3.4, 4.9, t), SF+.9 if t < .5 else SA+1.0, lerp(23.0, 21.6, t)), .01, 4, 'rail')
        for t in (.5, .75): W.rod((s*lerp(.5, 6.3, t), 27.4, -23.3), (s*lerp(2.0, 4.6, t), 19.9, -22.6), .01, 4, 'rail')
