"""Steel Currents: Naval Battles. The B-65's upperworks between her turrets, traced (1 Jan 2027) off the owner's two pictures of her: a camera was solved for
each, and every height and place below read through both. A tall flat-sided tower drawn in as it goes up, its bridge in one band of windows under slatted wind
plates, lookouts' hoods hung round it; a slim raked funnel under a slanted lid; a deck of seaplanes, her catapult on a drum; boats and a lying crane; a round
after tower with the tripod mainmast before it. Metres: x to port, z ahead of her middle, y over her waterline."""
import types
import aki_up as au, musashi_bridge as mu, yumihari_bridge as yb
from aki_up import *
from fine import tread

LAMPS = []
S1, S2, PD = 9.0, 11.95, 9.9                                                          # the deck her tower stands on, the walk from it to the funnel, the deck of seaplanes
TOPF = 23.95                                                                            # the floor of her top
DOME = [(5.6, 9.1, 29.5), (5.55, 9.35, 12.4), (5.5, 9.35, 2.8)]                          # her hooded triples, hung out of the side of her long house
TUBS = [(4.5, 11.25, 5.2), (5.0, 12.5, -33.7), (5.75, 12.5, -42.2)]                         # the floors of her open triples' round stands
PROW = [(1.3, 15.4, 27.5)]
SINGLE = [(10.3, -28.4), (10.35, -32.0), (10.3, -35.6), (10.0, -39.4)]
STERN = [(7.3, -66.9), (7.6, -78.9), (6.0, -99.1), (3.3, -114.3)]
AFTER = [(7.3, -84.4), (6.1, -89.3), (4.1, -106.3)]                                       # singles on her quarterdeck, each in its own bend of pale screen
CAT = (0, 10.2, -21.9)


def can(B, x, y0, y1, r, root, rim=True, seg=44, web=True):
    """A plain drum of plate hung on a wall: flat underneath, its foot turned in a hand, the plate that carries it run back to `root`."""
    B.lathe([(0, y0), (r-.16, y0), (r-.04, y0+.06), (r, y0+.18), (r, y1-.1), (r+.045, y1-.08), (r+.045, y1-.01), (r, y1), (0, y1)], x[0], 0, x[1], 'y', seg, 'grey'); B.ring(r+.003, .016, x[0], lerp(y0, y1, .55), x[1], 'y', seg, 5, 'grey')
    if web:
        a, b = Vector((root[0], 0, root[1])), Vector((x[0], 0, x[1])); d = (b-a).normalized(); n = Vector((d.z, 0, -d.x)); w = r*.86; B.loft([[tuple(c+n*w*q+Vector((0, v, 0))) for q, v in ((-1, y1-.02), (1, y1-.02), (1, y), (-1, y))] for c, y in ((a, y0+.1), (b, y0+.02))], 'grey', caps=True)


def cab(B, x, y, z, yaw, r=1.5):
    """Her directors' cabs: ten flat sides of plate on a flanged foot, three slots across the face, each with its white shutter slid aside, a roof drawn in over a knuckle, a hooded box on it, a finder's tubes out on either hand."""
    with B.at(T(x, y, z) @ RY(yaw)):
        N = 10; o = [(r*math.sin(a), r*.94*math.cos(a)) for a in [2*pi*(i+.5)/N for i in range(N)]]; B.lathe([(r*.96, 0), (r*.96, .1), (r*.9, .14)], ax='y', seg=44, mat='grey'); B.bolts(28, r*.93, 0, .1, 0, r=.022); B.loft([[(a*k, v, b*k) for a, b in o] for k, v in ((.93, .1), (.93, .95), (.96, .98), (.96, 1.04), (.8, 1.2), (.78, 1.21))], 'grey', caps=True); [B.tube([(a*k, v, b*k) for a, b in o], .02, 5, 'grey', closed=True) for v, k in ((.3, .935), (1.01, .965))]; f = r*.94*math.cos(pi/N)
        for k in range(N): a, b = o[k]; B.tube([(a*.935, .12, b*.935), (a*.935, .95, b*.935)], .018, 4, 'grey')
        for q in (-1, 0, 1):
            B.push(RY(q*2*pi/N)); w = .36*r/1.5; B.cube(w, .5, .03, 0, .6, f*.94+.0, 'black'); B.cube(w*.55, .5, .03, w*.72, .6, f*.94+.02, 'white'); [B.cube(w*1.9, .04, .07, .05, v, f*.94+.02, 'grey') for v in (.32, .88)]; B.cube(.04, .6, .07, -w*.55, .6, f*.94+.02, 'grey'); B.pop()
        B.box(.55, .34, .75, .25, 1.36, .1, .06, 'grey'); B.cube(.4, .2, .03, .25, 1.38, .48, 'black'); B.lathe([(.26, 0), (.26, .1), (.2, .15), (0, .16)], -.45, 1.2, -.3, 'y', 22, 'grey')
        for q in (-1, 1): B.lathe([(.4, r*.7), (.4, r*.98), (.3, r), (.2, r+.03), (.18, r+.42), (.25, r+.45), (.25, r+.78), (.2, r+.8), (0, r+.8)], 0, .58, -.1, 'x' if q > 0 else '-x', 26, 'grey'); B.lathe([(.17, 0), (.17, .02), (0, .02)], q*(r+.8), .58, -.1, 'x' if q > 0 else '-x', 18, 'black')
        B.rungs(0, .2, .9, -f*.94, 'z-', .36, .28, .1)
def lidded(B, x, y, z, yaw, r=1.0, hb=1.35, hf=.45):
    """A lookout's hood: a drum of plate cut clean off on a slant, a flanged lid bolted on the cut with two openings down it, each half shut by a slide, a rib between them."""
    with B.at(T(x, y, z) @ RY(yaw)):
        C_ = [2*pi*i/56 for i in range(56)]; tp = lambda q: hf+(hb-hf)*(1-q)/2; ring = lambda k, up, e=0.0: [(k*r*math.sin(a), tp(math.cos(a)*k)+up, k*r*math.cos(a)) for a in C_]; flat_ = lambda k, v: [(k*r*math.sin(a), v, k*r*math.cos(a)) for a in C_]
        B.loft([flat_(1.05, 0), flat_(1.05, .08), flat_(1.0, .085), ring(1.0, -.07)], 'grey', caps=False); B.loft([ring(1.0, -.07), ring(1.035, -.07), ring(1.035, .0), ring(1.01, .025), ring(.02, .025)], 'grey', caps=True); B.tube(flat_(1.005, hf*.5), .014, 5, 'grey', closed=True); a_ = math.atan2(hb-hf, 2*r); L = 1.22*r
        with B.at(T(0, tp(.08)+.03, .08*r) @ RX(a_)):
            for q in (-1, 1):
                B.cube(.42*r, .016, L, q*.4*r, .004, 0, 'black'); B.cube(.4*r, .03, L*.42, q*.4*r, .02, -q*.1*L-.16*L, 'grey')
                for e in (-.23, .23): B.cube(.045, .06, L+.08, q*.4*r+e*r, .03, 0, 'grey')
                for e in (-.5, .5): B.cube(.5*r, .06, .05, q*.4*r, .03, e*L, 'grey')
            B.cube(.16*r, .045, L*.9, 0, .03, 0, 'white')
        for a in C_[::4]: B.cyl(.022, .05, 1.0*r*math.sin(a), tp(math.cos(a))+.03, 1.0*r*math.cos(a), 'y', 6, .004, 'grey')
        B.push(RY(pi)); B.door(0, .1, r-.01, 'z+', .48, min(1.0, hb-.3)); B.pop()
def perch(B, x, y, z, yaw, k=1.0):
    """A lookout's finder on a short post: a tipped box, a tube through it, a hood over."""
    with B.at(T(x, y, z) @ RY(yaw)):
        B.lathe([(.3*k, 0), (.3*k, .06*k), (.19*k, .1*k), (.17*k, .42*k), (.27*k, .46*k), (.27*k, .52*k), (0, .52*k)], ax='y', seg=24, mat='grey'); B.push(T(0, .8*k, 0) @ RX(-.25)); B.box(.42*k, .58*k, .5*k, 0, 0, 0, .05*k, 'grey'); B.cyl(.12*k, .74*k, 0, .05*k, .06*k, 'x', 18, .01, 'dark'); B.cube(.24*k, .22*k, .03, 0, .1*k, .26*k, 'black'); B.box(.3*k, .2*k, .34*k, 0, .36*k, -.03*k, .03*k, 'grey'); B.pop()


# ---- the long house, its bulwarks, the walk over it ----------------------------------------------------------------------------------------------------------
HO = [(0, -18.3), (3.0, -18.2), (4.9, -12.6), (4.95, -.9), (5.2, 8.0), (5.45, 15.0), (5.45, 27.6), (4.1, 30.8), (4.05, 46.6), (3.3, 49.2), (1.6, 50.7), (0, 50.9)]
def houses(out, U):
    A = P('Long_House'); A.crease = 38; out.append(A); g = lambda x, z: U(x, z)-.06; f = mirror(HO); A.prism(f, g, S1-.04, 'grey', top=False, bottom=False); A.prism(f, S1-.05, S1, 'deck', bottom=False); A.tube([(x*1.002, U(x, z)+.08, z) for x, z in f], .035, 5, 'grey', closed=True); A.tube([(x*1.001, S1-.3, z) for x, z in f], .018, 4, 'grey', closed=True); tread(A, f, S1, .75)
    # the raised deck of her seaplanes on its after end
    q = [(0, -18.45), (3.05, -18.35), (5.0, -12.7), (5.05, -.75), (0, -.75)]; h = mirror(q); A.prism(h, S1-.05, PD-.12, 'grey', top=False, bottom=False); A.prism(h, PD-.05, PD, 'grey', bottom=False); A.loft([[(a, v, c) for a, c in o] for v, o in ((PD-.14, h), (PD-.12, k_(q, .07) if 0 else [(a*1.014, c*1.003) for a, c in h]), (PD-.01, [(a*1.014, c*1.003) for a, c in h]), (PD, h))], 'grey', caps=False); tread(A, h, PD, .75)
    # a lower step of plate before the first hooded gun
    for s in (1, -1):
        L_ = [(4.0, 30.6), (6.7, 31.2), (6.9, 32.4), (6.2, 38.0), (4.0, 39.6)]; c = S_(L_, s); A.prism(c, lambda x, z: U(abs(x), z)-.06, 8.2, 'grey', bottom=False); A.tube([(a, 8.2, b) for a, b in c], .03, 5, 'grey', closed=True); lines_on(A, S_(L_[1:4], s), 8.2, h=.8, every=1.5); A.box(.9, .7, .6, s*4.7, 8.55, 34.6, .04, 'grey'); A.rungs(s*4.09, 8.3, S1, 36.4, 'x+' if s > 0 else 'x-', .42, .3, .1)
        lines_on(A, S_([(4.0, 31.4), (3.95, 38.0), (3.95, 46.4), (3.2, 49.0), (1.6, 50.5)], s), S1, h=.9, every=1.5)
        # her bulwark: a pale strip of mats along its head, stepped in round each gun; a gap at the ladder
        W = [(5.45, 17.0), (5.45, 27.5), (4.9, 28.5), (3.9, 29.0), (3.5, 30.0), (3.6, 31.3), (4.02, 31.9)]; V = [(5.2, 7.6), (5.3, 10.4)]
        for o in (W, [(5.45, 14.35), (5.45, 15.7)], V):
            c = S_(o, s); A.wall(c, S1-.03, S1+1.0, .05, 'grey'); oo = fn.outset(c, .04); oo = oo if sum(abs(a) for a, _ in oo) > sum(abs(a) for a, _ in c) else fn.outset(c, -.04); A.wall(oo, S1+.12, S1+.96, .035, 'canvas'); A.tube([(a, S1+1.0, b) for a, b in c], .03, 5, 'grey'); ln = Line(c); [A.beam((ln.at(t)[0], S1+.05, ln.at(t)[1]), (ln.at(t)[0], S1+.98, ln.at(t)[1]), .06, .07, 'grey') for t in run__(.05, ln.L-.05, 1.3)]
        # the ladder down to her weather deck, its stage and rails
        A.prism(S_([(5.4, 14.4), (6.5, 14.4), (6.5, 15.9), (5.4, 15.9)], s), S1-.07, S1, 'grey'); A.stairs((s*6.05, U(6.0, 17.2), 17.1), (s*6.05, S1, 15.9), .75); lines_on(A, S_([(5.6, 14.45), (6.45, 14.45), (6.45, 15.8)], s), S1, h=.95, every=.75)
        X = lambda z: next(lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(HO[1:-2], HO[2:-1]) if a[1] <= z <= b[1] and b[1] > a[1]); face = lambda z, y: T(s*(X(z)+.02), y, z) @ RY(s*pi/2)
        for z in (25.2, 21.6, 7.0, -3.4, -6.6, -9.8): A.push(face(z, 8.35)); A.port(0, 0, 0, 'z+', .15); A.pop()
        for z in (17.0, 6.0, -11.0): A.push(face(z, U(5, z)+.06)); A.door(0, 0, 0, 'z+', .68, 1.5); A.pop()
        # spare barrels racked along the wall, lockers, a fire-main's tools
        for z in (20.6, 9.2, -2.6): A.push(face(z, 8.0)); [A.cyl(.055, 2.6, 0, .2*k, .12, 'x', 10, .01, 'dark') for k in range(3)]; [A.box(.07, .62, .2, e, .2, .08, .01, 'grey') for e in (-1.0, -.1, .9)]; A.pop()
        for z, m in ((1.2, 'canvas'), (-7.6, 'canvas')): A.push(face(z, 8.5)); A.ring(.3, .065, 0, 0, .1, 'z', 22, 7, m); A.pop()
        for z in (.2, -5.2): A.locker(s*(X(z)+.42), U(5.5, z), z, 1.1, .75, .5, s*pi/2, 'grey')
        A.rungs(s*5.0, U(5, -12)+.3, PD, -11.8, 'x+' if s > 0 else 'x-', .42, .3, .1)
        # grilles of her boiler rooms' air either side of the funnel
        A.box(1.5, 2.1, 2.5, s*3.2, S1+1.05, 7.2, .06, 'grey'); grille(A, T(s*3.96, S1+1.08, 7.2) @ RY(s*pi/2), 2.1, 1.7, 5, 4); grille(A, T(s*3.2, S1+1.08, 8.46), 1.1, 1.7, 3, 4); A.box(1.3, 1.5, 3.4, s*3.5, PD+.75, -3.2, .06, 'grey'); grille(A, T(s*4.16, PD+.78, -3.2) @ RY(s*pi/2), 2.9, 1.15, 6, 3)
        # the walk from her tower to her funnel, on posts
        o = [(.0, 6.6), (3.1, 6.6), (3.15, 15.6), (0, 15.6)]; c = [(s*3.1, 15.2), (s*3.1, 6.6)][::s]; A.prism(S_(o, s), S2-.1, S2, 'grey'); A.wall(c, S2-.12, S2+1.05, .05, 'grey'); oo = [(x+s*.045, z) for x, z in c]; A.wall(oo, S2+.1, S2+1.0, .035, 'canvas'); A.tube([(a, S2+1.05, b) for a, b in c], .03, 5, 'grey'); [A.tube([(s*2.9, S1, z), (s*2.9, S2-.1, z)], .07, 10, 'grey') for z in (7.0, 9.6, 12.2, 14.8)]; [A.beam((0, S2-.2, z), (s*3.05, S2-.2, z), .09, .22, 'grey') for z in (7.0, 9.6, 12.2, 14.8)]
        A.stairs((s*3.75, S1, 12.8), (s*3.75, S2, 10.0), .7); A.prism(S_([(3.1, 9.2), (4.15, 9.2), (4.15, 10.1), (3.1, 10.1)], s), S2-.07, S2, 'grey'); lines_on(A, S_([(3.2, 9.25), (4.1, 9.25), (4.1, 10.0)], s), S2, h=.95, every=.8)
        for x, z, r, h in ((2.9, 33.6, .34, .9), (3.0, 39.0, .34, .9), (4.4, 18.6, .3, .8), (2.4, -15.2, .3, .7)): mushroom(A, s*x, S1 if z > 0 else PD, z, r, h)
        A.locker(s*2.9, S1, 31.0, .9, .9, .8, 0, 'grey'); cowl(A, s*3.2, S1, 36.2, 0, .3, 1.5); hosereel(A, s*4.5, S1, 20.6, s*pi/2, .4, .62)
        # rails her seaplanes' trolleys ran on
        for e in (-.5, .5): A.tube([(s*2.1+e, PD+.05, z) for z in (-17.6, -9, -1.0)], .045, 4, 'dark')
        for z in run_(-16.8, -1.4, 1.5): A.cube(1.25, .05, .12, s*2.1, PD+.02, z, 'grey')
        lines_on(A, S_([(2.95, -18.1), (4.85, -12.5), (4.9, -1.2)], s), PD, h=.35, wires=1, every=2.2)
    A.lathe([(1.35, 0), (1.35, .05), (1.2, .08), (0, .08)], 0, PD, -9.0, 'y', 44, 'grey')


# ---- her tower ------------------------------------------------------------------------------------------------------------------------------------------------
# half outlines of as many corners each: aft middle, aft corner, the turn into her side, the turn into her bow facet, the corner of her face, its middle
TW = [(8.95, [(0, 12.2), (2.2, 12.8), (4.5, 15.2), (4.35, 22.4), (2.5, 25.3), (0, 25.5)]), (14.0, [(0, 13.3), (1.8, 13.9), (3.95, 15.7), (3.65, 22.3), (2.15, 24.95), (0, 25.1)]), (18.0, [(0, 14.0), (1.4, 14.5), (3.45, 16.0), (3.15, 22.1), (1.9, 24.55), (0, 24.65)]),
      (22.0, [(0, 14.35), (1.15, 14.85), (2.95, 16.2), (2.85, 21.75), (1.55, 24.3), (0, 24.38)]), (23.38, [(0, 14.4), (1.1, 14.9), (2.8, 16.2), (2.76, 21.5), (1.5, 24.0), (0, 24.06)])]
RIM = [(0, 14.3), (1.1, 14.85), (2.78, 16.1), (2.78, 21.45), (1.62, 24.15), (0, 24.22)]
def TO(y, e=0.0):
    k = next((i for i in range(len(TW)-1) if y <= TW[i+1][0]), len(TW)-2); (a, p), (b, q) = TW[k], TW[k+1]; t = (y-a)/(b-a); o = [(lerp(u[0], v[0], t), lerp(u[1], v[1], t)) for u, v in zip(p, q)]; return k_(o, e) if e else o
def wall_at(y, z, s, e=.02):
    """Where a thing stands on her tower's side at a place along her: +z out of the plate."""
    o = TO(y)[1:5]; L = Line(o); t = L.where(lambda x, q: q >= z); return flip(L.frame(t, y, e), s)
def tower(out):
    B = P('Tower'); B.crease = 30; out.append(B); n = 16; Y = [lerp(8.95, 23.38, i/n) for i in range(n+1)]; hard(B, [(y, TO(y)) for y in Y]); lo, hi = mirror(TO(8.95)), mirror(TO(22)); B.note('prism', [(x, 9, z) for x, z in lo[::-1]]+[(x, 22, z) for x, z in hi[::-1]], len(lo), 'grey', False, False, None)
    for v in (10.9, 12.9, 16.6, 18.8, 20.9): B.tube([(x, v, z) for x, z in mirror(TO(v, .008))], .02, 5, 'grey', closed=True)
    for i in range(1, 5):                                                              # every fold in her plates has its angle bar; her sides' butts between
        for s in (1, -1): B.tube([(s*TO(y)[i][0], y, TO(y)[i][1]) for y in Y], .03, 6, 'grey')
    for s in (1, -1):
        for z in (17.4, 19.6): B.tube([tuple(wall_at(y, z, s, .006) @ Vector((0, 0, 0))) for y in Y[:-1]], .014, 4, 'grey')
        # the low swelling about its foot on either bow, its head rolled over, two bands round it
        o = [(0.5, 20.4), (5.0, 20.4), (5.6, 20.8), (5.65, 22.3), (5.1, 24.0), (3.4, 26.2), (2.4, 26.5), (.5, 26.5)]; R = .13; rows = [(8.95, 0), (11.45-R, 0)]+[(11.45-R+R*math.sin(t), R*(1-math.cos(t))) for t in (.4, .8, 1.2, pi/2)]; c = rnd(o, 1)
        inn = lambda e: [(s*(x-(e if x > 1 else 0)*(x-3.0)/3 if x > 3 else s*0+x), z-e*max(0, (z-22)/4) if z > 22 else z+e*max(0, (22-z)/2)) for x, z in c]; B.loft([[(x, y, z) for x, z in inn(e)] for y, e in rows], 'grey', caps=True)
        for k in (.34, .62): L_ = Line([(s*x, z) for x, z in c]); m = L_.at(L_.L*k); B.tube([(m[0]*1.004, 9.05, m[1]), (m[0]*1.004, 11.25, m[1]), (m[0]*.97, 11.46, lerp(m[1], 22.5, .04)), (m[0]*.8, 11.49, lerp(m[1], 22.5, .2))], .04, 7, 'grey')
        B.rungs(s*5.2, 9.2, 12.0, 24.5, 'z+', .42, .3, .1) if False else None
        for y in run_(9.3, 21.8, .31): x, z = TO(y)[4]; w = TO(y)[3]; a = math.atan2(z-w[1], w[0]-x); m = T(s*lerp(x, w[0], .16), y, lerp(z, w[1], .16)) @ RY(s*(pi/2-a)) ; B.push(m); B.tube([(-.2, 0, -.02), (-.2, 0, .13), (.2, 0, .13), (.2, 0, -.02)], .015, 4, 'rail'); B.pop()
        for y in run_(15.1, 21.6, .31): B.push(wall_at(y, 19.3, s, 0)); B.tube([(-.2, 0, -.02), (-.2, 0, .13), (.2, 0, .13), (.2, 0, -.02)], .015, 4, 'rail'); B.pop()
        for y, z in ((19.4, 22.9), (21.1, 23.4), (16.9, 20.4), (12.9, 17.6), (18.2, 17.0), (20.2, 20.3)): B.push(wall_at(y, z, s)); B.port(0, 0, 0, 'z+', .15); B.pop()
        for y, z in ((21.5, 23.2), (21.0, 23.9), (16.3, 23.6)): B.push(wall_at(y, z, s)); B.box(.24, .3, .2, 0, 0, .08, .03, 'grey'); B.pop()
        for y, z in ((20.15, 21.2), (20.3, 23.3)): B.push(wall_at(y, z, s) @ Matrix.Rotation(.6, 4, 'Z')); [B.lathe([(.0, -.2), (.16, -.16), (.17, 0), (.16, .16), (0, .2)], e, 0, .16, 'x', 14, 'canvas') for e in (-.24, .24)]; B.box(1.0, .05, .2, 0, -.19, .1, .01, 'grey'); B.pop()          # floats on their racks
        B.push(wall_at(9.05, 17.6, s)); B.door(0, 0, 0, 'z+', .7, 1.6); B.pop(); B.push(wall_at(14.0, 18.6, s)); B.door(0, 0, 0, 'z+', .66, 1.5); B.pop()
    B.rungs(0, 9.2, 13.6, 13.0, 'z-', .42, .31, .9) if False else None
    flight(B, (0, 14.0, 13.15), (0, 23.9, 14.18), .46, 'grey', 0)
    for s in (1, -1):                                                                 # the splayed plates that carry her mast's step, holed for lightness
        pr = [(s*.75, 23.9, 12.3), (s*1.2, 23.9, 14.8), (s*1.75, 22.6, 15.0), (s*2.0, 19.0, 14.95), (s*1.3, 21.0, 13.7)]; m = [Vector(q) for q in pr]; n_ = (m[1]-m[0]).cross(m[3]-m[0]).normalized()*.035; B.loft([[tuple(q+n_) for q in m], [tuple(q-n_) for q in m]], 'grey', caps=True)
        for u, v in (((s*1.33, 22.7, 14.1), .26), ((s*1.62, 21.2, 14.45), .22)): c = Vector(u); d = (m[3]-m[1]).normalized(); w = n_.normalized().cross(d); [B.tube([tuple(c+n_*q*1.3+d*v*1.7*math.cos(t)+w*v*math.sin(t)) for t in [2*pi*i/14 for i in range(14)]], .035, 5, 'dark', closed=True) for q in (1, -1)]
    prow(out); deck3(out); hoods(out); bridge(out); top(out); foremast(out)


def prow(out):
    """The drum before her tower, the gun platform on its head behind mats, the round core over that which her two forward hoods hang on."""
    B = P('Tower_Prow'); B.crease = 24; out.append(B); F = [(0, 24.8), (2.3, 24.8), (2.32, 27.6), (2.0, 28.7), (1.2, 29.25), (0, 29.35)]; H = [(0, 24.8), (2.6, 24.8), (2.62, 27.8), (2.28, 28.95), (1.36, 29.55), (0, 29.65)]; mix = lambda t: [(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for a, b in zip(F, H)]
    rows = [(S1-.05, 0, 0), (10.5, 0, 0), (11.9, .05, 0), (12.7, .2, 0), (13.5, .52, 0), (14.15, .92, 0), (14.3, 1.0, 0), (14.5, 1, 0), (14.54, 1, .02), (14.58, 1, .1), (14.58, 1, .25)]; rd = lambda t, e: [q for q in rnd(k_(mix(t), -e) if e else mix(t), 2)]; B.loft([[(x, y, z) for x, z in mirror(rd(t, e))] for y, t, e in rows], 'grey', caps=True); B.note('prism', [(x, 9, z) for x, z in mirror(F)[::-1]]+[(x, 13.8, z) for x, z in mirror(F)[::-1]], len(mirror(F)), 'grey', False, False, None)
    for v in (10.3, 11.8): B.tube([(x*1.003, v, z) for x, z in mirror(rd(0 if v < 11 else .08, 0))], .02, 5, 'grey', closed=True)
    for s in (1, -1): B.rungs(s*2.33, 9.2, 12.0, 26.6, 'x+' if s > 0 else 'x-', .42, .31, .1); mushroom(B, s*2.1, 14.56, 28.3, .14, .22); B.push(T(s*2.34, 11.6, 25.6) @ RY(s*pi/2)); B.box(.3, .36, .2, 0, 0, .08, .03, 'grey'); B.pop()
    B.push(T(0, S1, 29.36)); B.port(0, 2.6, 0, 'z+', .15); B.pop()
    y = PROW[0][1]; o = [(0, 24.6), (2.55, 24.7), (2.78, 26.2), (2.82, 28.1), (2.1, 29.25), (0, 29.5)]; B.lathe([(1.7, 14.55), (1.6, 14.7), (1.6, y-.3), (2.1, y-.1)], 0, 0, 27.3, 'y', 48, 'grey'); f = mirror(o); B.prism(f, y-.12, y, 'grey'); [B.beam((-2.55, y-.2, z), (2.55, y-.2, z), .08, .2, 'grey') for z in (26.0, 27.3, 28.6)]; tread(B, f, y, .6)
    w = mirror(o[1:]); B.wall(w, y-.1, y+1.08, .045, 'grey'); oo = fn.outset(w, .05); oo = oo if max(b for _, b in oo) > 29.51 else fn.outset(w, -.05); mats(B, oo, y+.02, 1.06, .15); B.tube([(a, y+1.1, b) for a, b in w], .03, 6, 'grey'); ln = Line(w); [B.beam((ln.at(t)[0]*.99, y, lerp(ln.at(t)[1], 27, .01)), (ln.at(t)[0]*.99, y+1.05, lerp(ln.at(t)[1], 27, .01)), .05, .1, 'grey') for t in run__(.2, ln.L-.2, 1.2)]
    for s in (1, -1): B.locker(s*2.25, y, 25.3, .8, .8, .5, -s*pi/2, 'grey'); [B.lathe([(1.0, 0), (1.0, .05), (.9, .06), (0, .06)], s*x, y-.02, z, 'y', 32, 'grey') for x, _, z in PROW]
    C = Form([(y-.02, 1.95, 2.0, 1.7, 24.9), (18.0, 1.85, 1.9, 1.65, 24.9)], 2.2, 48); C.draw(B, (16.6,), 8, None, None, .8, False); B.push(T(0, y+.03, 26.62)); B.door(0, 0, 0, 'z+', .62, 1.45); B.pop()
    for s in (1, -1): can(B, (s*1.18, 26.15), 18.15, 19.05, 1.05, (s*.8, 24.3)); lidded(B, s*1.18, 19.05, 26.15, s*.35, .97, 1.25, .45)


def deck3(out):
    """The gallery round her tower at a third of its height: mats before, plain plate abaft, lookouts' glasses along it."""
    B = P('Tower_Gallery'); B.crease = 34; out.append(B); y = 13.85; E_ = [(3.4, 22.9), (4.45, 22.5), (4.7, 21.6), (4.75, 16.6), (4.3, 14.2), (2.6, 11.7), (1.5, 10.9), (0, 10.8)]; o = [(0, 10.8)]+E_[::-1][1:]+[(0, 22.9)]; f = mirror(o); B.prism(f, y-.14, y-.03, 'grey', top=False); B.prism(f, y-.04, y, 'grey', bottom=False); tread(B, f, y, .65)
    for s in (1, -1):
        m_ = S_([(3.5, 22.88), (4.45, 22.5), (4.7, 21.6), (4.75, 17.3)], s); B.wall(m_, y-.14, y+1.0, .045, 'grey'); oo = fn.outset(m_, .05); oo = oo if max(abs(a) for a, _ in oo) > 4.76 else fn.outset(m_, -.05); mats(B, oo, y, 1.0, .14); pl = S_([(4.75, 17.3), (4.75, 16.6), (4.3, 14.2), (2.6, 11.7), (1.6, 10.97)], s); B.wall(pl, y-.14, y+1.0, .045, 'grey'); [B.tube([(a, y+1.02, b) for a, b in q], .03, 6, 'grey') for q in (m_, pl)]; mats(B, fn.outset(S_([(2.55, 11.65), (1.6, 10.97)], s), -.05*s), y+.02, .96, .12)
        ln = Line(m_); [glasses(B, ln.at(t)[0]*.9, y+1.15, ln.at(t)[1]-.15*(t < 1), s*1.5) for t in (ln.L*.3, ln.L*.5, ln.L*.72)]; [knee(B, (s*3.6, z), (s*4.6, z), y-.12, .9, .05, True) for z in (21.6, 19.2, 16.8)]; lines_on(B, S_([(4.4, 21.4), (4.5, 19.6)], s), y, h=1.25, wires=2, every=.7); B.push(T(s*4.45, y+1.2, 16.9) @ RY(s*1.6)); B.pop(); lamp60(B, s*4.15, y, 15.0, s*2.0); B.locker(s*3.9, y, 16.1, .7, .6, .4, s*pi/2, 'grey')
        B.tube([(s*2.4, S1, 11.9), (s*2.4, y-.1, 11.9)], .09, 10, 'grey')
    B.wall([(1.6, 10.9), (.55, 10.85)], y-.1, y+1.0, .045, 'grey'); B.wall([(-.55, 10.85), (-1.6, 10.9)], y-.1, y+1.0, .045, 'grey'); B.stairs((0, S2, 8.9), (0, y, 10.8), .7)


def column(B, s):
    """Her big director's stand on either beam: a flat-sided pillar off the weather deck opening out into a round bowl, a web with an arch through it back to her tower."""
    x, z = 6.55, 19.4; U = U_[0]; b = U(x, z); q = lambda hx, hz, n=40: [(hx*abs(math.sin(t))**.8*math.copysign(1, math.sin(t)), hz*abs(math.cos(t))**.8*math.copysign(1, math.cos(t))) for t in [2*pi*i/n for i in range(n)]]
    rows = [(b-.1, .36, .58, .25), (11.0, .38, .6, .25), (11.5, .48, .7, .2), (12.0, .78, .95, .1), (12.6, 1.2, 1.28, .03), (13.05, 1.5, 1.52, 0), (13.2, 1.57, 1.57, 0), (14.25, 1.6, 1.6, 0), (14.28, 1.66, 1.66, 0), (14.4, 1.66, 1.66, 0), (14.42, 1.56, 1.56, 0)]; B.loft([[(s*(x+dx)+a, y, z+c) for a, c in q(hx, hz)] for y, hx, hz, dx in rows], 'grey', caps=True); [B.tube([(s*x+a*1.004, v, z+c*1.004) for a, c in q(1.575, 1.575)], .018, 5, 'grey', closed=True) for v in (13.3, 13.8)]; B.lathe([(.75, -.05), (.75, .06), (.6, .1)], s*(x+.25), b, z, 'y', 24, 'grey')
    w = [(3.7, 13.9), (4.1, 10.1), (4.45, 10.1)]; arch = [(lerp(4.6, 5.9, .5)+.62*math.cos(t), 11.2+.75*math.sin(t)) for t in [pi*k/10 for k in range(11)]]; o = [(3.6, 13.6), (3.9, 9.0), (4.5, 9.0)]+[(4.63, 9.0)]+arch[::-1]+[(5.87, 9.0), (6.2, 9.0), (6.2, 13.0), (5.2, 13.6)]; B.loft([[(s*a, v, z+e) for a, v in o] for e in (-.07, .07)], 'grey', caps=True); B.tube([(s*a, v, z) for a, v in [(4.63, 9.05)]+arch[::-1]+[(5.87, 9.05)]], .09, 7, 'grey')
    cab(B, s*x, 14.42, z, s*.75, 1.55); B.prism(S_([(4.2, 20.6), (5.6, 20.9), (5.0, 19.0), (4.2, 18.6)], s), 13.78, 13.85, 'grey')
    B.box(.6, .62, .6, s*(x+1.35), 13.35, z-1.0, .03, 'grey'); [B.lathe([(.16, 0), (.18, .03), (.18, .16), (.15, .2), (0, .2)], s*(x+1.72), v, z-1.0, 'y', 16, 'white') for v in (13.12, 13.4)]
    B.rungs(s*(x+.25), b+.3, 11.0, z+.6, 'z+', .38, .32, .1)
def hoods(out):
    """What hangs on her tower's sides: shut lids on the bow facets, round hoods over night glasses on the beams, the signal bay with its loud hailers, the big directors on their pillars."""
    B = P('Tower_Hoods'); B.crease = 34; out.append(B)
    for s in (1, -1):
        can(B, (s*3.5, 24.15), 18.2, 19.1, 1.0, (s*2.5, 23.2)); lidded(B, s*3.5, 19.1, 24.15, s*.75, .93, 1.25, .45)
        can(B, (s*3.95, 18.1), 19.15, 20.2, .78, (s*2.9, 18.1), seg=36); yb.round_sight(B, s*3.95, 20.2, 18.1, s*1.5)
        x, y, z = 4.45, 17.25, 16.9; can(B, (s*x, z), 15.45, y, .95, (s*3.3, z+.2)); hood(B, s*x, y, z, s*1.35, .88, 1.5)
        x, y, z = 3.3, 21.75, 15.6; can(B, (s*x, z), 20.85, y, .9, (s*2.3, z+.5)); hood(B, s*x, y, z, s*1.45, .86, 1.5)
        # the signal bay: a cornered box with a round fore end, its bottom run down to her side, a small finder on its roof, the hailers on a tray
        o = [(2.6, 16.9), (3.5, 17.0), (4.1, 17.6), (4.35, 18.8), (4.25, 19.9), (3.7, 20.65), (2.6, 20.9)]; c = S_(rnd(o, 2), s); B.prism(c, 22.2, 24.28, 'grey', top=False, bottom=False); B.prism(c, 24.22, 24.3, 'grey', bottom=False); B.tube([(a, 24.3, b) for a, b in c], .045, 6, 'grey', closed=True); B.loft([[(a, 22.22, b) for a, b in c], [(lerp(a, s*2.7, .75), 21.55, lerp(b, 18.9, .45)) for a, b in c]], 'grey', caps=True); B.tube([(a*1.003, 22.7, b) for a, b in c], .018, 5, 'grey', closed=True); perch(B, s*3.75, 24.3, 19.3, s*1.0, .95); lines_on(B, S_([(3.45, 17.1), (4.0, 17.65), (4.25, 18.7)], s), 24.3, h=.7, wires=1, every=.8); B.push(T(s*4.3, 23.4, 17.9) @ RY(s*1.9)); B.pop(); B.rungs(s*4.24, 22.4, 24.2, 18.3, 'x+' if s > 0 else 'x-', .34, .3, .1)
        B.prism(S_([(3.9, 19.6), (4.9, 19.4), (4.95, 18.3), (4.2, 18.1)], s), 22.3, 22.38, 'grey'); [(B.push(T(s*4.55, 22.95, z) @ RY(s*1.25)), B.lathe([(.06, -.45), (.08, 0), (.13, .25), (.26, .5), (.29, .52), (.23, .44), (0, .2)], 0, 0, .2, 'z', 20, 'canvas'), B.rod((0, -.55, .1), (0, 0, .1), .035, 6, 'grey'), B.pop()) for z in (19.35, 18.55)]; B.box(.5, .34, .8, s*4.5, 22.55, 18.95, .04, 'grey')
        column(B, s)


def bridge(out):
    """Her compass bridge near the tower's head: curved blades that throw the wind up, a slatted plate over them, the one band of windows, the deep lip of her top."""
    C = P('Compass_Bridge'); C.crease = 28; out.append(C); y0, h = 23.45, .6; W = k_(TO(23.38), -.03)
    hard(C, [(23.36, TO(23.38)), (23.42, k_(W, .05)), (23.46, k_(W, .05)), (23.47, k_(W, -.05))]); windows_(C, W, y0+.03, h-.02, step=.5, zmin=20.0); hard(C, [(23.4, k_(W, -.45)), (24.2, k_(W, -.45))], 'dark'); hard(C, [(23.4, k_(W, -.1)), (24.15, k_(W, -.1))])
    for s in (1, -1): a = S_([p for p in k_(W, .0) if p[0] > 0 and p[1] < 20.4 and p[1] > 14.6]+[(2.76, 20.0)], s); C.wall(a, y0-.02, y0+h+.1, .05, 'grey')
    LIP = k_(RIM, .06); hard(C, [(24.06, k_(W, -.04)), (24.08, k_(RIM, -.05)), (24.14, RIM), (24.84, LIP), (24.88, k_(LIP, .03)), (24.9, k_(LIP, -.02)), (24.86, k_(LIP, -.09)), (TOPF, k_(LIP, -.12))]); C.prism(mirror(k_(RIM, -.06)), 24.05, 24.09, 'grey', top=False); C.tube([(x, 24.9, z) for x, z in mirror(LIP)], .035, 6, 'grey', closed=True); C.tube([(x*1.002, 24.2, z*1.0005) for x, z in mirror(RIM)], .022, 5, 'grey', closed=True)
    fr = lambda o, e: mirror([p for p in k_(o, e) if p[1] > 21.3])                            # her face and its two bow facets
    def slats(ya, yb_, e0, e1, n):
        a, b = fr(TO(22.9), e0), fr(TO(22.9), e1); C.loft([[(a[i][0], ya, a[i][1]), (b[i][0], yb_, b[i][1]), (b[i][0], yb_+.05, b[i][1]), (a[i][0], ya+.05, a[i][1])] for i in range(len(a))], 'grey', caps=True); C.tube([(x, yb_+.03, z) for x, z in b], .035, 6, 'grey'); La, Lb = Line(a), Line(b); [C.beam((La.at(La.L*t)[0], ya+.06, La.at(La.L*t)[1]), (Lb.at(Lb.L*t)[0], yb_+.06, Lb.at(Lb.L*t)[1]), .05, .05, 'dark') for t in [(k+.5)/n for k in range(n)]]; c = [tuple((p+q)/2 for p, q in zip(u, v)) for u, v in zip(a, b)]; C.tube([(x, (ya+yb_)/2+.08, z) for x, z in c], .028, 5, 'grey')
    slats(23.16, 23.24, .0, .6, 34); slats(24.86, 24.94, .07, .36, 36)
    a = fr(TO(22.5), 0); L_ = Line(a)                                                        # the blades: each a plate curling up and out, standing square to her face
    for k in range(15):
        t = L_.L*(k+.5)/15; m = L_.frame(t, 21.75, 0); n_ = (m.to_3x3() @ Vector((0, 0, 1))); m = m if n_.x*m.translation.x+n_.z*(m.translation.z-19) > 0 else m @ RY(pi); pr = [(-.04, 0), (.05, .4), (.17, .8), (.36, 1.12), (.56, 1.36)]; C.push(m); C.loft([[(e, v, d) for d, v in pr]+[(e, v+.0, d*.1-.02) for d, v in pr[::-1]] for e in (-.02, .02)], 'grey', caps=True); C.pop()
def top(out):
    """Her top: lookouts' glasses round the screen, a big one in the middle, the round house of her rangefinder, her main director standing on it."""
    G = P('Top'); G.crease = 30; out.append(G); f = mirror(k_(RIM, -.05)); G.prism(f, TOPF-.05, TOPF, 'deck', bottom=False); tread(G, f, TOPF, .6); ln = Line(mirror([p for p in k_(RIM, -.5) if p[1] > 15.4])); [glasses(G, ln.at(t)[0], TOPF+1.05, ln.at(t)[1], math.atan2(ln.at(t)[0], ln.at(t)[1]-18)) if k % 4 != 2 else voicepipes(G, ln.at(t)[0], TOPF, ln.at(t)[1], 0, 2, .9) for k, t in enumerate(run__(.4, ln.L-.4, .95))]; yb.small_rf(G, 0, TOPF+.55, 22.3, 0, .42, .45); G.lathe([(.35, 0), (.2, .1), (.18, .55)], 0, TOPF, 22.3, 'y', 18, 'grey')
    i_ = Line(mirror(k_(RIM, -.04))); [G.beam((i_.at(t)[0], TOPF, i_.at(t)[1]), (i_.at(t)[0], 24.84, i_.at(t)[1]), .04, .09, 'grey') for t in run__(.3, i_.L-.2, .8)]
    director(out, 'Tower_Top', 18.25, TOPF, 25.05, 27.0, 2.28, 28.72, 1.76, 1.75, 26.1, 17.55, 4.45)


def director(out, name, z, b, y0, y1, R, y2, r, rb, yr, zr, tip):
    """A rangefinder's round house on a neck, the tube's arms square-cased where they leave it, and a director's drum with a domed roof over that; windows with lids to them, a walk with its rail round each."""
    A = P(name); A.crease = 32; out.append(A); A.lathe([(rb, b-.03), (rb, y0-.22), (R-.16, y0-.06)], 0, 0, z, 'y', 64, 'grey'); [A.cube(.06, y0-b-.1, .1, (rb+.04)*math.sin(a), (b+y0)/2, z+(rb+.04)*math.cos(a), 'grey', RY(a)) for a in [2*pi*k/20 for k in range(20)]]
    A.lathe([(R-.3, y0-.06), (R-.08, y0-.05), (R, y0+.06), (R, y1-.1), (R+.1, y1-.07), (R+.1, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey'); A.ring(R+.004, .018, 0, lerp(y0, y1, .5), z, 'y', 72, 5, 'grey'); [A.tube([((R+.006)*math.sin(a), y0+.08, z+(R+.006)*math.cos(a)), ((R+.006)*math.sin(a), y1-.1, z+(R+.006)*math.cos(a))], .014, 4, 'grey') for a in [.3+2*pi*k/9 for k in range(9)]]
    A.lathe([(r+.06, y1-.02), (r+.06, y1+.08), (r, y1+.12), (r, y2), (r+.05, y2+.02), (r+.05, y2+.08), (r-.05, y2+.13), (r*.8, y2+.28), (r*.45, y2+.42), (0, y2+.47)], 0, 0, z, 'y', 72, 'grey'); A.ring(r+.004, .018, 0, lerp(y1, y2, .5), z, 'y', 72, 5, 'grey'); ring = lambda q, n: [(q*math.sin(t), z+q*math.cos(t)) for t in [2*pi*i/n for i in range(n+1)]]; lines_on(A, ring(R-.02, 18), y1, h=.8, wires=2, every=.8); lines_on(A, ring(r-.08, 16), y2+.12, h=.78, wires=2, every=.8)
    def window(a, y, q, w=.92, h=.52, lid=False): A.push(T(0, y, z) @ RY(a)); A.loft([[(x*k, v*k, d) for x, v in ((-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2))] for d, k in ((q-.18, 1), (q+.14, 1), (q+.17, .93))], 'grey', caps=True); A.cube(w-.14, h-.14, .03, 0, 0, q+.17, 'grey' if lid else 'black'); A.cube(w+.08, .03, .2, 0, h/2+.03, q+.1, 'grey'); A.cube(w+.08, .03, .24, 0, -h/2-.03, q+.12, 'grey'); A.pop()
    for a, l in ((.62, 0), (-.62, 0), (1.9, 1), (-1.9, 1), (pi, 1)): window(a, lerp(y1, y2, .6), r, lid=bool(l))
    for a, l in ((.35, 0), (-.35, 1), (2.5, 1), (-2.5, 0)): window(a, lerp(y0, y1, .56), R, lid=bool(l))
    for s in (1, -1):
        X = 'x' if s > 0 else '-x'; k = R/2.28; oc = lambda x, h, c: [(s*x, yr+p_, zr+q_) for p_, q_ in ((-h, h-c), (-h+c, h), (h-c, h), (h, h-c), (h, -h+c), (h-c, -h), (-h+c, -h), (-h, -h+c))]; A.loft([oc(R*.6, .62, .24), oc(R+.55, .58, .24), oc(R+.6, .52, .24)], 'grey', caps=True); x0, x1 = R+.5, tip; A.lathe([(.43, x0), (.45, x0+.12), (.4, x0+.2), (.4, x1-.95), (.45, x1-.9)], 0, yr, zr, X, 36, 'grey'); [A.ring(.42, .025, s*v, yr, zr, 'x', 32, 5, 'grey') for v in (lerp(x0, x1, .35), lerp(x0, x1, .55))]; A.loft([oc(x1-.92, .47, .2), oc(x1-.04, .47, .2), oc(x1, .43, .2)], 'grey', caps=True); A.cube(.66, .66, .02, s*(x1-.47), yr, zr+.475, 'white'); [A.cube(.13, .13, .03, s*(x1-.47+u), yr+v, zr+.485, 'black') for u in (-.11, .11) for v in (-.11, .11)]
        A.prism(S_([(R*.8, zr-.5), (R+1.5, zr-.5), (R+1.5, zr+.45), (R*.8, zr+.9)], s), yr-.86, yr-.8, 'grey'); [knee(A, (s*(R-.05), q), (s*(R+1.3), q), yr-.86, .5, .04, False) for q in (zr-.3, zr+.3)]; A.push(T(0, 0, z) @ RY(s*1.25)); A.rungs(0, y0+.1, y1-.05, R, 'z+', .42, .3, .12); A.pop()
    A.push(T(0, 0, z) @ RY(2.7)); A.rungs(0, y1+.1, y2+.1, r, 'z+', .42, .3, .12); A.pop(); y = y2+.44; perch(A, 0, y-.06, z, .5, 1.05)


YT = ((1.3, 24.05, 12.9), (6.75, 24.05, 11.65))                                          # her yard, root and tip
def foremast(out):
    """A tripod of square spars on a step abaft her top, leaning on nothing but itself: a stage at its head and two dishes of wire one over the other on their frame."""
    A = P('Foremast'); A.crease = 32; out.append(A); y = 24.3; o = [(0, 10.9), (.6, 11.0), (1.35, 12.6), (1.25, 14.5), (0, 14.6)]; A.prism(mirror(o), y-.16, y, 'grey'); A.tube([(x, y-.08, z) for x, z in mirror(o)], .05, 6, 'grey', closed=True); h = Vector((0, 29.7, 13.15))
    for a, b, w in (((.42, y, 13.75), (.14, 29.7, 13.3), .2), ((-.42, y, 13.75), (-.14, 29.7, 13.3), .2), ((0, y, 11.25), (0, 29.5, 13.0), .2)): A.beam(a, b, w, w, 'grey'); A.box(.42, .12, .42, *(a[0], y+.05, a[2]), .02, 'grey')
    flight(A, (.0, y, 13.95), (.0, 29.9, 13.5), .34, 'grey', 0); A.loft([[(q*.3, v, 13.15+e*.34) for q, e in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for v in (28.9, 30.2)], 'grey', caps=True); c = [(.98*math.sin(t), 13.2+.98*math.cos(t)) for t in [2*pi*i/28 for i in range(28)]]; A.prism(c, 30.2, 30.3, 'grey'); A.tube([(a, 30.25, b) for a, b in c], .045, 6, 'grey', closed=True); lines_on(A, [(a*.95, 13.2+(b-13.2)*.95) for a, b in c[::2]+c[:1]], 30.3, h=.8, wires=2, every=.6); [A.beam((.25*math.sin(t), 29.5, 13.2+.25*math.cos(t)), (.85*math.sin(t), 30.2, 13.2+.85*math.cos(t)), .06, .08, 'grey') for t in [2*pi*k/6 for k in range(6)]]
    A.lathe([(.4, 30.3), (.4, 30.5), (.3, 30.6), (.28, 31.3), (.4, 31.35), (.4, 31.5), (0, 31.5)], 0, 0, 13.2, 'y', 24, 'grey'); [A.beam((e, 31.3, 13.3), (e, 34.0, 13.3), .09, .13, 'grey') for e in (-.24, .24)]; A.box(.62, .85, .6, .0, 32.1, 12.75, .05, 'grey'); A.box(.4, .5, .4, .0, 32.2, 12.3, .04, 'dark'); [A.rod((e, 32.3, 12.5), (e*.9, 33.9, 13.25), .03, 5, 'grey') for e in (-.24, .24)]; dish(A, 0, 32.15, 13.55, .1, .95); dish(A, 0, 33.72, 13.55, .1, .95, .06)
    (a, b, c), (d_, e, f_) = YT
    for s in (1, -1):
        p, q = Vector((s*a, b, c)), Vector((s*d_, e, f_)); u = (q-p).normalized(); w = Vector((-u.z, 0, u.x)).normalized(); A.loft([[tuple(p.lerp(q, t)+w*hx*sx+Vector((0, hy*sy-(.34-hy), 0))) for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1))] for t, hx, hy in ((-.12, .5, .34), (.15, .42, .26), (.4, .26, .17), (.75, .14, .1), (1, .07, .06))], 'grey', caps=True)
        r_ = [tuple(p.lerp(q, t)+Vector((0, .85, 0))) for t in (.1, .3, .5, .7, .9)]; A.tube(r_, .016, 5, 'rail'); [A.rod(tuple(p.lerp(q, t)), tuple(p.lerp(q, t)+Vector((0, .85, 0))), .018, 5, 'rail') for t in (.1, .3, .5, .7, .9)]; lamp60(A, *tuple(p.lerp(q, .16)+Vector((0, .05, 0))), s*1.2); A.lathe([(.13, .0), (.16, .08), (.16, .6), (.09, .75), (0, .78)], *tuple(p.lerp(q, .45)), 'y', 14, 'grey')
        A.rod(tuple(q), tuple(q+Vector((0, 1.9, 0))), .03, 6, 'grey'); A.tube([tuple(q+Vector((0, .95, 0))+w*.26*math.sin(t)+Vector((0, .34*math.cos(t), 0))) for t in [2*pi*i/16 for i in range(16)]], .022, 5, 'grey', closed=True); A.rod(tuple(q+Vector((0, 1.5, 0))-w*.3), tuple(q+Vector((0, 1.5, 0))+w*.3), .016, 4, 'grey')


# ---- her funnel -------------------------------------------------------------------------------------------------------------------------------------------------
FU = Form([(8.9, 2.3, 4.85, 4.85, 2.75), (9.6, 2.08, 4.6, 4.6, 2.65), (11.0, 1.98, 4.5, 4.5, 2.4), (15.0, 1.88, 4.4, 4.25, 1.65), (18.5, 1.78, 4.35, 4.1, 1.0), (22.5, 1.76, 4.35, 4.0, .25)], 2.1, 80)
lid = lambda z: 20.72+.222*(z-.25)
def funnel(out):
    """One slim uptake raked aft, black from its walk up, its mouth cut off on a slant under a flat lid with slits for the smoke and a cage over it; steam pipes up its sides, their heads cut aslant."""
    A = P('Funnel'); A.crease = 34; out.append(A); N = 80; Y = [lerp(8.9, 19.3, i/12) for i in range(13)]; A.loft([FU.ring(y) for y in Y], 'grey', caps=False); A.note('prism', [(x, 9, z) for x, z in FU.o(9)[::-1]]+[(x, 18.8, z) for x, z in FU.o(18.8)[::-1]], N, 'grey', False, False, None)
    for v in (11.0, 12.8, 14.6, 16.4, 18.0): A.tube(FU.ring(v, .012), .028, 6, 'grey', closed=True)
    for i in range(14): t = 2*pi*(i+.5)/14; A.tube([(lambda p: (p[0], y, p[1]))(FU.pt(y, t, .006)) for y in Y], .016, 4, 'grey')
    def cut(t, e=0.0, d=0.0):
        y = 20.7
        for _ in range(6): x, z = FU.pt(y, t, e); y = lid(z)+d
        return (x, y, z)
    AN = [2*pi*i/N for i in range(N)]; low = FU.ring(19.3); up = [cut(t, 0, -.12) for t in AN]; A.loft([low]+[[tuple(lerp(p, q, k) for p, q in zip(a, b)) for a, b in zip(low, up)] for k in (.33, .66, 1)], 'gun', caps=False); rows = [up, [cut(t, .1, -.06) for t in AN], [cut(t, .11, .03) for t in AN], [cut(t, .02, .08) for t in AN], [cut(t, -.3, .09) for t in AN]]; A.loft(rows, 'gun', caps=False); [A.tube([tuple(lerp(p, q, k) for p, q in zip(a, b)) for a, b in zip(low, up)], .022, 5, 'gun', closed=True) for k in (.5,)]
    # the lid: plate with four slits across it; the black of the uptake under them
    ed = Form([(0, 1.5, 4.09, 3.74, .25), (1, 1.5, 4.09, 3.74, .25)], 2.1, 80); half = lambda z: max(.05, ed.x(.5, z)); tq = lambda x, z, h: (x, lid(z)+h, z); zz = [-3.84, -2.9, -1.85, -1.05, -.55, .3, .85, 1.7, 2.3, 3.1, 3.99]; A.loft([cutp for cutp in ([tq(x, z, -.5) for x, z in ed.o(.5)], [tq(x*.02, .25+(z-.25)*.02, -.9) for x, z in ed.o(.5)])], 'black', caps=True); A.loft([[tq(x, z, -.5) for x, z in ed.o(.5)], [tq(x, z, .09) for x, z in ed.o(.5)]], 'gun', caps=False)
    for i in range(0, 10, 2):
        a, b = zz[i], zz[i+1]; r_ = [(half(z)*q, z) for q, zs in ((1, (a, (a+b)/2, b)), (-1, (b, (a+b)/2, a))) for z in zs]; A.loft([[tq(x, z, h) for x, z in r_] for h in (.02, .09)], 'gun', caps=True)
    for q in (-1, 1): A.loft([[tq(x, z, h) for x, z in [(q*half(z)*.995, z) for z in run__(-3.6, 3.75, .5)]+[(q*max(.05, half(z)-.34), z) for z in run__(-3.6, 3.75, .5)[::-1]]] for h in (.025, .1)], 'gun', caps=True)
    for x in (-1.0, -.34, .34, 1.0): L_ = [z for z in run__(-3.84, 3.99, .3) if half(z) > abs(x)+.05]; A.tube([tq(x, z, .1+.28*math.sin(pi*min(1, max(0, (z-L_[0])/(L_[-1]-L_[0]))))**.5) for z in L_], .03, 6, 'grey')
    for z in (-3.0, -1.45, .1, 1.6, 2.95): w = half(z); A.tube([tq(w*k/6, z, .1+.28*math.sqrt(max(0, 1-(k/6)**2))) for k in range(-6, 7)], .03, 6, 'grey')
    # the walk round it, a little stage ahead with a lamp
    R_ = FU.o(19.35, .42); I_ = FU.o(19.35, 0); A.loft([[(x, v, z) for x, z in o] for v, o in ((19.29, I_), (19.29, R_), (19.37, R_), (19.37, I_))], 'grey', caps=False); A.tube([(x, 19.33, z) for x, z in R_], .035, 6, 'grey', closed=True); lines_on(A, [(x, z) for x, z in FU.o(19.35, .38)][::3]+[FU.o(19.35, .38)[0]], 19.37, h=.8, wires=2, every=1.1)
    for i in range(20): t = 2*pi*(i+.5)/20; p, q = FU.pt(19.29, t, .4), FU.pt(18.45, t, .0); A.beam((p[0], 19.27, p[1]), (q[0], 18.35, q[1]), .035, .07, 'grey')
    c = [(-.8, 5.7), (.8, 5.7), (.75, 7.1), (-.75, 7.1)]; A.prism(c[::-1], 19.0, 19.08, 'grey'); lines_on(A, [(.75, 5.9), (.7, 7.05), (-.7, 7.05), (-.75, 5.9)], 19.08, h=.85, wires=2, every=.7); [A.beam((s*.6, 19.0, 7.0), (s*.5, 17.6, 6.0), .06, .08, 'grey') for s in (1, -1)]; A.lathe([(.12, 0), (.14, .05), (.14, .3), (.08, .4), (0, .42)], .3, 19.95, 6.9, 'y', 14, 'white')
    for y in run_(9.4, 20.4, .32): x, z = FU.pt(y, pi*.86, 0) ; m = FU.frame(y, z, 1); A.push(m); A.tube([(-.21, 0, -.02), (-.21, 0, .15), (.21, 0, .15), (.21, 0, -.02)], .016, 4, 'rail'); A.pop()
    for e in (-.21, .21): A.tube([tuple(FU.frame(y, FU.pt(y, pi*.86)[1], 1) @ Vector((e, 0, .15))) for y in run_(9.4, 20.5, .8)], .02, 5, 'rail')
    for s in (1, -1):
        for z1, y1, jog, r in ((2.6, 15.0, .2, .1), (-1.35, 18.3, .4, .13), (-2.0, 18.1, .4, .11), (-2.65, 17.7, .45, .13)):
            rk = lambda y: z1+(y1-y)*.184; path = [(y1, rk(y1)), (15.2, rk(15.2)), (14.4, rk(14.4)+jog), (10.6, rk(10.6)+jog), (9.05, rk(9.05)+jog)]; pts = []
            for y, z in path: pts.append((s*(FU.x(y, z)+r+.07), y, z))
            A.tube(fn.bend(pts, .5, 4), r, 16, 'grey'); hx, hy, hz = pts[0]; A.push(T(hx, hy, hz) @ RY(s*pi/2)); A.loft([[(r*math.cos(t), v+(r*math.cos(t)*0)+(k*(.2+.55*(1+math.sin(t))*r*1.6)), r*math.sin(t)) for t in [2*pi*i/18 for i in range(18)]] for v, k in ((-.05, 0), (.0, 1))], 'grey', caps=True); A.cyl(r*.8, .02, 0, .42, -.02, 'y', 16, .002, 'black') if False else None; A.pop()
            for t in (.2, .5, .85): c = Line([(q[2], q[1]) for q in pts]); k = min(len(pts)-2, int(t*(len(pts)-1))); m = [lerp(u, v, t*(len(pts)-1)-k) for u, v in zip(pts[k], pts[k+1])]; A.ring(r+.025, .03, *m, 'y', 18, 6, 'grey'); A.beam((m[0], m[1], m[2]), (m[0]-s*(r+.12), m[1], m[2]), .08, .06, 'grey')
    # the fat trunk down its fore side to the walk
    pts = [(1.8, 18.5, .1), (1.85, 17.0, .4), (1.9, 16.1, 1.6), (1.75, 15.5, 3.9), (1.15, 14.8, 5.55), (.75, 13.5, 6.5), (.75, 12.55, 7.5), (.75, 12.0, 8.7)]; [A.tube(fn.bend([(s*(x+.16), y, z) for x, y, z in pts], .8, 6), .2 if s > 0 else .14, 16, 'grey') for s in (1, -1)]; [A.ring(.23, .03, s*.91, 13.5, 6.5, 'y', 18, 6, 'grey') for s in (1,)]


# ---- what stands along her sides --------------------------------------------------------------------------------------------------------------------------------
def tub(A, s, x, y, z, r, b, full=True):
    """A round stand for an open triple: a pole, a flare of plate under the floor, mats rolled round its screen."""
    A.lathe([(.5, b-.05), (.5, b+.08), (.2, b+.14), (.18, y-1.3), (.34, y-1.05), (.62, y-.75), (1.2, y-.3), (r-.1, y-.16)], s*x, 0, z, 'y', 44, 'grey') if not full else A.lathe([(.75, b-.05), (.62, b+.3), (.6, y-1.4), (.9, y-1.0), (1.5, y-.45), (r-.05, y-.18)], s*x, 0, z, 'y', 48, 'grey'); a0, a1 = -.25, 2*pi-1.15; mat_tub(A, s, x, y, z, r, y-.2, a0, a1, .78, 24); [A.lathe([(1.05, 0), (1.05, .05), (.95, .06), (0, .06)], s*x, y-.02, z, 'y', 32, 'grey')]
def stands(out, U):
    A = P('Light_Gun_Stands'); A.crease = 38; out.append(A); LAMPS.clear()
    for s in (1, -1):
        for x, y, z in DOME:                                                               # the bowls her hooded triples sit in, half out over her weather deck
            bowl(A, s*x, y, z, 1.97, 1.5, 1.05, 60, .0, (s*(x-.7), z), FAT)
        x, y, z = TUBS[0]; tub(A, s, x, y, z, 1.45, S1); x, y, z = TUBS[1]; tub(A, s, x, y, z, 1.45, U(x, z), False); x, y, z = TUBS[2]; tub(A, s, x, y, z, 1.45, U(x, z), False)
        [A.side([(.0, 0), (.9, 0), (0, .9)], .05, 0, mat='grey') for _ in ()]; [A.beam((s*(TUBS[2][0]+.9*math.sin(t)), U(5.9, -42), TUBS[2][2]+.9*math.cos(t)), (s*TUBS[2][0]+s*.2*math.sin(t), U(5.9, -42)+1.0, TUBS[2][2]+.2*math.cos(t)), .06, .1, 'grey') for t in (.4, 2.5, 4.6)]
        # a sight for them on a tall drum beside her funnel, and her big light in a tray behind mats
        x, z = 4.05, 2.55; can(A, (s*x, z), S1, 13.6, 1.02, (s*x, z), web=False); lidded(A, s*x, 13.6, z, s*1.3, .97, 1.40, .6); A.rungs(s*(x-1.02), S1+.3, 13.4, z, 'x-' if s > 0 else 'x+', .38, .32, .1)
        x, y, z = 4.35, 11.1, -.5; A.lathe([(.8, PD-.9), (.7, PD), (.68, y-.8), (1.1, y-.45), (1.4, y-.2)], s*x, 0, z, 'y', 40, 'grey'); mat_tub(A, s, x, y, z, 1.5, y-.2, .1, pi+.3, .9, 14); A.lathe([(1.5, y), (1.5, y+.8), (1.47, y+.83), (1.44, y+.8), (1.44, y)], s*x, 0, z, 'y', 48, 'grey'); A.lathe([(.6, y-.02), (.55, y+.1), (.5, y+.5), (0, y+.5)], s*x, 0, z, 'y', 30, 'grey'); LAMPS.append(('sl_jpn110', s*x, y+.5, z, s))
        # singles on her quarter, each in the bend of a wave of pale screen
        pts = []
        for i, (x, z) in enumerate(SINGLE): pts += [(x+1.35*math.sin(t), z+1.35*math.cos(t)) for t in [lerp(-.55, pi-.15, k/12) for k in range(13)]]+([(x-.1, z-1.5)] if i < 3 else [])
        g = lambda a, b: U(abs(a), b)-.05; c = S_(pts, s); A.loft([[(a, g(a, b), b), (a, g(a, b)+1.02, b)] for a, b in c], 'canvas', caps=False, closed=False) if False else A.wall(c, lambda a, b: g(a, b), lambda a, b: g(a, b)+1.0, .09, 'canvas'); A.tube([(a, g(a, b)+1.0, b) for a, b in c], .045, 6, 'canvas')
        for x, z in SINGLE: A.locker(s*(x-1.3), U(x, z), z-1.1, .7, .5, .4, s*.6, 'grey')
        for x, z in STERN:
            if not x and s < 0: continue
            v = U(x, z); A.lathe([(1.15, -.02), (1.15, .05), (1.05, .07), (0, .07)], s*x, v, z, 'y', 36, 'grey'); R = 2.3; c = [(s*x+R*math.sin(pi/8+k*pi/4), z+R*math.cos(pi/8+k*pi/4)) for k in range(8)]; c.append(c[0])       # eight flat plates, knees inside their corners, lockers outside
            A.wall(c, v-.06, v+1.05, .045, 'grey'); A.tube([(a, v+1.05, b) for a, b in c], .03, 6, 'grey')
            for a, b in c[:8]: A.push(T(s*x, v+.02, z) @ RY(math.atan2(a-s*x, b-z))); A.side([(R-.05, 0), (R-.05, .8), (R-.13, .8), (R-.55, .05), (R-.55, 0)], .03, 0, mat='grey'); A.pop()
            for t in ((0, pi, s*pi/2) if z < -90 else (0, pi, -s*(pi/2-.4), -s*(pi/2+.4))): A.push(T(s*x, v, z) @ RY(t)); A.box(1.05, .5, .6, 0, .3, R*.924+.33, .03, 'grey'); A.box(1.1, .05, .65, 0, .57, R*.924+.33, .015, 'grey'); A.pop()
        for x, z in AFTER:
            v = U(x, z); c = [(s*x+s*r_*math.sin(t), z+r_*math.cos(t)) for t, r_ in [(lerp(.25, pi+.1, k/22), 1.45) for k in range(23)]]; A.wall(c, v-.08, v+1.05, .16, 'canvas'); A.tube([(a, v+1.05, b) for a, b in c], .085, 7, 'canvas'); A.locker(s*(x-1.0), v, z+1.0, .6, .45, .4, 0, 'grey')


# ---- abaft ---------------------------------------------------------------------------------------------------------------------------------------------------------
def catapult(out, U):
    """The drum her catapult turns on, between her boats."""
    A = P('Catapult_Drum'); A.crease = 34; out.append(A); x, h, z = CAT; b = U(x, z); A.lathe([(1.5, b-.05), (1.5, b+.1), (1.38, b+.14), (1.36, h-1.15), (1.5, h-.85), (1.74, h-.5), (1.78, h-.3), (1.78, h-.06), (1.7, h), (0, h)], x, 0, z, 'y', 60, 'grey'); A.bolts(34, 1.45, x, b+.1, z, r=.026); A.ring(1.38, .02, x, b+.9, z, 'y', 60, 5, 'grey'); A.rungs(x+1.37, b+.25, h-.2, z, 'x+', .36, .31, .1); [A.beam((1.38*math.sin(t), b+.8, z+1.38*math.cos(t)), (1.66*math.sin(t), b+.03, z+1.66*math.cos(t)), .05, .1, 'grey') for t in [2*pi*k/16 for k in range(16)]]


def crane(out, U):
    """Her aeroplane crane to port, its lattice jib laid down aft along the deck, a holed plate at its head, its falls and winch over the turntable."""
    A = P('Crane'); A.crease = 30; out.append(A); x, z = 5.95, -24.1; b = U(x, z); A.lathe([(.78, b-.04), (.78, b+.1), (.42, b+.16), (.34, b+.5), (.34, b+1.2), (.5, b+1.3), (0, b+1.3)], x, 0, z, 'y', 30, 'grey'); A.bolts(18, .68, x, b+.1, z, r=.026); [A.beam((x+.72*math.sin(t), b+.1, z+.72*math.cos(t)), (x+.3*math.sin(t), b+.8, z+.3*math.cos(t)), .05, .1, 'grey') for t in [2*pi*k/8 for k in range(8)]]
    p, q = Vector((6.1, b+1.75, -20.9)), Vector((6.4, b+1.05, -39.4)); d = (q-p).normalized(); w = Vector((d.z, 0, -d.x)).normalized(); u = w.cross(d)*-1; L = (q-p).length; sec = lambda t: (.52, .42) if t < .2 else (lerp(.5, .32, (t-.2)/.6), lerp(.42, .34, (t-.2)/.6)) if t < .8 else (lerp(.32, .1, (t-.8)/.2), lerp(.34, .2, (t-.8)/.2)); K_ = lambda t: [p.lerp(q, t)+w*sx*sec(t)[0]+u*sy*sec(t)[1] for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; n = 26; R = [K_(i/n) for i in range(n+1)]; [A.tube([tuple(r[k]) for r in R], .045, 6, 'grey') for k in range(4)]
    for i in range(n):
        for k in range(4): A.rod(tuple(R[i][k]), tuple(R[i+1][(k+1) % 4] if (i+k) % 2 else R[i+1][k]), .024, 4, 'grey'); A.rod(tuple(R[i][k]), tuple(R[i+1 if i % 2 else i][(k+1) % 4]), .024, 4, 'grey')
    for sx in (-1, 1): A.loft([[tuple(p.lerp(q, t)+w*(sx*sec(t)[0]+e)+u*sy*(sec(t)[1]+.05)) for t, sy in ((.8, 1), (1.0, 1), (1.0, -1), (.8, -1))] for e in (-.025, .025)], 'grey', caps=True); [A.ring(.11, .03, *tuple(p.lerp(q, t)+w*sx*(sec(t)[0]+.03)), 'x', 14, 5, 'dark') for t in (.84, .89, .94)]
    for t in (.03, .09): c = p.lerp(q, t); A.lathe([(.3, -.45), (.3, -.4), (.2, -.38), (.2, .38), (.3, .4), (.3, .45), (0, .45)], c.x, c.y+.6, c.z, 'x', 20, 'grey'); [A.beam((c.x+e, c.y, c.z), (c.x+e, c.y+.65, c.z), .06, .12, 'grey') for e in (-.48, .48)]
    A.box(.9, .5, 3.2, x, b+1.4, z+.4, .05, 'grey'); [A.rod(tuple(p.lerp(q, .08)+Vector((e, .8, 0))), tuple(p.lerp(q, .97)+Vector((e*.5, .28, 0))), .012, 4, 'rail') for e in (-.2, 0, .2)]; fn.hook(A, 6.4, b+.75, -39.2); A.box(.7, .7, .3, 6.35, b+.3, -37.6, .03, 'grey'); A.box(.7, .5, .3, 6.2, b+.3, -31.0, .03, 'grey')


AT = -40.6
def after_tower(out, U):
    """Her after tower: a fat round-sided house, a round one standing up out of it, the rangefinder and a director over all; side directors on its shoulders, shut hoods under them."""
    A = P('After_Control'); A.crease = 36; out.append(A); LO_ = [(0, -42.7), (1.8, -42.45), (3.1, -41.2), (3.95, -39.0), (4.05, -36.6), (3.6, -34.7), (2.4, -33.6), (0, -33.4)]; HI = [(0, -42.66), (1.76, -42.4), (2.9, -41.2), (3.0, -40.0), (2.6, -38.6), (1.7, -37.7), (0, -37.5)]
    q = slab(A, LO_, lambda x, z: U(x, z)-.06, 12.55, laps=(9.3, 11.0), R=.08); h = slab(A, HI, 12.4, 15.7, laps=(14.1,), R=.07); tread(A, mirror(k_(HI, -.2)), 15.7, .6); lines_on(A, mirror(k_(HI, -.1)[1:]), 15.7, h=.8, wires=2, every=.95)
    director(out, 'After_Rangefinder', -40.75, 15.66, 16.6, 18.42, 2.34, 20.25, 1.55, 1.9, 17.65, -39.6, 4.55)
    for s in (1, -1):
        for z, y in ((-36.0, 9.5), (-38.4, 9.0), (-40.9, 9.4)): A.push(on(q, where(q, lambda a, c: c >= z), y, s)); A.port(0, 0, 0, 'z+', .15); A.pop()
        for z in (-35.0, -40.2): A.push(on(q, where(q, lambda a, c: c >= z), U(4, z)+.08, s)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop()
        for z in (-34.2,): A.push(T(s*(1.1), U(1.1, -33)+1.15, -33.46)); louvre(A, .9, 1.7); A.pop()
        for y in run_(8.0, 12.4, .31): A.push(on(q, where(q, lambda a, c: c >= -41.2), y, s, 0)); A.tube([(-.2, 0, -.02), (-.2, 0, .13), (.2, 0, .13), (.2, 0, -.02)], .015, 4, 'rail'); A.pop()
        for y in run_(12.7, 15.6, .31): A.push(on(h, where(h, lambda a, c: c >= -39.6), y, s, 0)); A.tube([(-.2, 0, -.02), (-.2, 0, .13), (.2, 0, .13), (.2, 0, -.02)], .015, 4, 'rail'); A.pop()
        lines_on(A, S_([(1.9, -42.3), (3.05, -41.0), (3.8, -39.2)], s), 12.55, h=.85, every=1.0)
        # a director on a round shoulder forward, a shut hood low on her side with its flat wing of plate, webs with holes to the stands
        x, y, z = 4.55, 13.7, -36.5; A.lathe([(1.0, 12.1), (1.48, 12.5), (1.55, 12.56), (1.55, 12.8), (1.55, y-.06), (1.61, y-.04), (1.61, y+.06), (1.52, y+.1), (0, y+.1)], s*x, 0, z, 'y', 52, 'grey'); cab(A, s*x, y+.1, z, s*1.25, 1.5)
        x, y, z = 4.75, 11.9, -39.0; can(A, (s*x, z), 10.9, y, .92, (s*3.6, z)); lidded(A, s*x, y, z, s*1.5, .88, 1.30, .45); A.loft([[(s*a, v, c) for a, c in ((3.7, -39.0), (5.5, -39.6), (3.0, -41.4))] for v in (11.78, 11.86)], 'grey', caps=True)
        for (a, b), y, k in (((3.0, -41.2), 11.5, 1.5), ((3.4, -34.5), 11.6, 1.2)): x2, _, z2 = TUBS[2] if b < -40 else TUBS[1]; knee(A, (s*a, b), (s*x2, z2), y+.9, k, .06, True)
        A.lathe([(.45, 0), (.5, .1), (.5, .6), (.45, .7), (0, .7)], s*4.0, U(4, -43.6), -43.9, 'y', 22, 'wood'); hosereel(A, s*3.4, U(3.4, -44.2), -44.4, pi, .42, .66); winch_(A, s*6.3, U(6.3, -36), -36.2, s) 
def winch_(A, x, y, z, s):
    """A little electric winch: its bed, two cheeks, the barrel, its motor."""
    A.box(.9, .12, 1.6, x, y+.06, z, .02, 'grey'); [A.lathe([(.48, -.04), (.48, .04), (0, .04)], x+e, y+.62, z+.3, 'x', 26, 'grey') for e in (-.3, .3)]; A.cyl(.22, .6, x, y+.62, z+.3, 'x', 18, .01, 'dark'); A.cyl(.26, .62, x, y+.42, z-.45, 'z', 18, .03, 'grey'); [A.beam((x+e, y+.1, z+.3), (x+e, y+.6, z+.3), .08, .26, 'grey') for e in (-.3, .3)]


MZ = -34.8
def mainmast(out):
    """A tripod on her after house's fore end: a thick pole and two legs spread forward from it, a stage where they meet, the ladder aerial on brackets ahead, a topmast with a spreader and her yard."""
    A = P('Mainmast'); A.crease = 32; out.append(A); b = 12.5; hd = Vector((0, 22.2, MZ+.1)); A.tube([(0, b, MZ-.9), tuple(hd)], .3, 22, 'grey'); A.lathe([(.55, b), (.55, b+.1), (.34, b+.22)], 0, 0, MZ-.9, 'y', 22, 'grey')
    for s in (1, -1): a = Vector((s*1.75, b, MZ-1.9)); A.tube([tuple(a), tuple(hd+Vector((s*.22, -.3, 0)))], .22, 18, 'grey'); A.lathe([(.45, 0), (.45, .1), (.26, .22)], a.x, b, a.z, 'y', 20, 'grey')
    A.tube([(0, b, MZ+.95), (0, 22.0, MZ+.6)], .16, 14, 'grey'); [A.tube([(-.2, v, MZ+1.08-(v-b)*.037), (-.2, v, MZ+1.25-(v-b)*.037), (.2, v, MZ+1.25-(v-b)*.037), (.2, v, MZ+1.08-(v-b)*.037)], .015, 4, 'rail') for v in run_(b+.3, 21.8, .3)]; [A.beam((0, v, MZ+.8-(v-b)*.03), (0, v, MZ-.75+(v-b)*.07), .07, .12, 'grey') for v in (15.0, 17.6, 20.0)]
    # a lamp's stage half way, the stage at the head on holed brackets, its horns out on either beam
    y = 16.7; o = [(.25, MZ-2.1), (1.15, MZ-1.9), (1.15, MZ-.4), (.25, MZ-.2)]; A.prism(mirror(o), y-.08, y, 'grey'); lines_on(A, mirror([(x*.95, z) for x, z in o]), y, h=.8, wires=2, every=.8); A.box(.6, .5, .5, .65, y+.25, MZ-1.3, .04, 'grey'); A.box(.5, .4, .5, -.7, y+.2, MZ-1.1, .04, 'grey'); [knee(A, (s*.2, MZ-.9), (s*1.1, MZ-1.2), y-.08, .7, .04, False) for s in (1, -1)]
    y = 22.15; o = [(0, MZ-1.4), (.9, MZ-1.25), (1.7, MZ-1.1), (1.85, MZ-.75), (.9, MZ+.5), (.45, MZ+1.3), (0, MZ+1.3)]; A.prism(mirror(o), y-.1, y, 'grey'); A.tube([(x, y-.05, z) for x, z in mirror(o)], .04, 6, 'grey', closed=True); [A.side([(MZ-1.0, y-.1), (MZ+1.2, y-.1), (MZ+.5, y-.75), (MZ-.4, y-.75)], .05, s*.35, mat='grey') for s in (1, -1)]; [knee(A, (s*.3, MZ-.5), (s*1.7, MZ-.9), y-.1, .7, .05, True) for s in (1, -1)]; lines_on(A, mirror([(x*.93, z) for x, z in o[1:5]]), y, h=.75, wires=2, every=.8); [A.box(.5, .55, .5, s*.95, y+.28, MZ-.7, .04, 'grey') for s in (1, -1)]
    A.beam((0, 21.5, MZ+.45), (0, 25.0, MZ+.25), .34, .34, 'grey'); A.beam((0, y, MZ-.35), (0, 25.0, MZ-.1), .16, .2, 'grey'); A.box(.3, .6, 1.0, 0, 24.75, MZ+.0, .03, 'grey'); A.ring(.14, .03, .17, 24.75, MZ, 'x', 16, 5, 'dark'); us.pole(A, (0, 22.1, MZ-.45), (0, 32.0, MZ-.7), table([(22, .17), (27, .13), (32, .06)]), 14); A.lathe([(.08, 0), (.16, .05), (.16, .3), (.06, .45), (.03, .9), (0, .95)], 0, 31.9, MZ-.7, 'y', 14, 'grey'); [A.rod((e, 25.6, MZ-.72), (e*.7, 31.7, MZ-.9), .014, 4, 'rail') for e in (-.14, .14)]; [A.rod((-.13, v, MZ-.78), (.13, v, MZ-.78), .01, 4, 'rail') for v in run_(25.7, 31.6, .3)]
    y = 25.1; z = MZ-.45
    for s in (1, -1):                                                                    # her yard and the spreader over it, two raking arms
        a, e = Vector((0, y, z)), Vector((s*3.55, y-.03, z-1.6)); tz_spar(A, a, e, .1, .05); A.rod(tuple(a+Vector((0, -.7, 0))), tuple(a.lerp(e, .45)), .045, 7, 'grey'); A.rod(tuple(e), tuple(e+Vector((0, .5, 0))), .07, 8, 'grey'); A.rod((0, y+.95, z), tuple(a.lerp(e, .7)), .012, 4, 'rail'); k = a.lerp(e, .55); A.rod(tuple(k), tuple(k-Vector((0, .7, 0))), .012, 4, 'rail'); fn.block(A, k.x, k.y-.8, k.z, .1)
        a, e = Vector((0, 28.5, MZ-.55)), Vector((s*2.7, 29.9, MZ+.9)); tz_spar(A, a, e, .07, .035); A.rod(tuple(e), (0, 29.95, MZ-.6), .012, 4, 'rail'); A.rod(tuple(e), (0, 30.9, MZ-.65), .01, 4, 'rail')
    # the ladder of her search aerial hung ahead on two holed arms
    for v in (16.9, 22.6): A.side([(MZ+.7, v-.4), (MZ+2.55, v-.08), (MZ+2.55, v+.12), (MZ+.7, v+.3)], .06, 0, mat='grey'); [A.ring(w, .025, .035*q, v-.02, MZ+u, 'x', 14, 5, 'dark') for u, w in ((1.2, .15), (1.75, .1)) for q in (-1, 1)]
    z = MZ+2.55; [A.rod((e, 16.7, z), (e, 22.8, z), .045, 7, 'grey') for e in (-.26, .26)]; [A.rod((-.26, 16.85+.37*k, z), (.26, 16.85+.37*(k+(k % 2)), z), .022, 4, 'grey') for k in range(16)]; [(A.rod((-1.0, v, z+.1), (1.0, v, z+.1), .02, 5, 'grey'), [A.rod((u, v, z+.1), (u, v, z+.55), .016, 4, 'grey') for u in (-.9, -.45, .45, .9)]) for v in (17.4, 18.9, 20.4, 21.9)]; A.box(.5, .4, .35, 0, 16.7, z, .03, 'grey'); A.box(.5, .25, .35, 0, 22.75, z, .03, 'grey')
def tz_spar(A, a, e, r0, r1): A.tube([tuple(a), tuple(a.lerp(e, .5)), tuple(e)], (r0+r1)/2, 10, 'grey')


def boats(out, U):
    """Her launch to port and a long one to starboard of the catapult, a cutter nested in a pulling boat on the middle line, crates before them; cutters abreast the after tower and by the tower's foot."""
    A = P('Boats'); out.append(A); seat = lambda x, z, L, B_, H, yaw=0: fn.chocks(A, x, U(abs(x), z), z, L, B_, H, yaw, .5)
    x, z = 2.9, -18.9; x = 3.55; seat(x, -19.4, 10.6, 2.5, 1.35, pi); fn.motor_boat(A, x, U(x, -19.4)+.5, -19.4, pi+.1, 10.6, 2.5, 1.35)
    x, z = -3.4, -26.4; seat(x, z, 12.6, 2.8, 1.5); fn.open_boat(A, x, U(3.4, z)+.5, z, 12.6, 2.8, 1.5, .0, power=True, oars=False)
    x, z = 2.75, -28.6; seat(x, z, 11.0, 2.5, 1.3); fn.open_boat(A, x, U(x, z)+.5, z, 11.0, 2.5, 1.3, .0, power=True, oars=False); fn.open_boat(A, x-.1, U(x, z)+1.35, z+2.2, 6.6, 1.6, .65, .03, oars=False, mat='wood')
    for (x, z, w, h, l, m) in ((.1, -26.6, 1.3, .95, 1.9, 'wood'), (.2, -28.9, 1.2, .9, 1.5, 'canvas'), (.0, -31.2, 1.5, .8, 2.0, 'wood')): v = U(0, z); A.box(w, h, l, x, v+h/2, z, .02, m); [A.cube(w+.03, h+.03, .07, x, v+h/2, z+e*l, 'grey') for e in (-.3, .3)]; [A.cube(w+.02, .05, l+.02, x, v+h*k, z, 'grey') for k in (.08, .92)]
    for s in (1, -1):
        x, z = 4.0, -47.2; seat(s*x, z, 8.6, 2.1, .9); fn.open_boat(A, s*x, U(x, z)+.5, z, 8.6, 2.1, .9, s*.05)
        x, z = 8.35, 25.2; seat(s*x, z, 8.0, 2.0, .85, s*-.05); fn.open_boat(A, s*x, U(x, z)+.5, z, 8.0, 2.0, .85, s*-.05)
        winch_(A, s*7.6, U(7.6, 18.6), 19.0, s)


def rigging(out, U, F0):
    w = P('Rigging'); out.append(w)
    def aerial(A, B, sag=.6, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .012, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        return pt
    (a, b, c), (d, e, f) = YT
    for s in (1, -1):
        for k in (0, .5): p = aerial((s*(d-k), e+.1, f), (s*(2.7-k), 29.85-.1*k, MZ+.9), .5); w.rod(tuple(p(.45)), (s*2.7, 18.95, 4.0), .009, 3, 'rail') if not k else None
        for k in (0, .45): aerial((s*(2.7-k), 29.8, MZ+.9), (0, U(0, -119.8)+5.9-k*3, -119.85-.19*(5.9-k*3)), .5)
        for k in range(5): w.rod((s*lerp(a, d, .3+.16*k), 24.0, lerp(c, f, .3+.16*k)), (s*(3.0+.12*k), S2+1.05, 13.6-1.1*k), .009, 3, 'rail')
        for k in range(5): w.rod((s*(.9+.6*k), 25.05, MZ-.85-.27*k), (s*(1.9+.35*k), 15.75 if k < 2 else 12.6, -38.4-.5*k), .009, 3, 'rail')
        aerial((s*2.6, 24.4, 22.0), (s*.5, U(0, F0-4)+4.5, F0-4.0), .7); aerial((s*4.1, 24.4, 19.4), (s*.7, U(0, F0-4)+4.3, F0-4.0), .7)
        w.rod((s*2.6, 24.3, 22.0), (s*2.2, S1+.1, 33.0), .01, 3, 'rail')


U_ = au.U_
