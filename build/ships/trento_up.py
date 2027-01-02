"""The Trento's upperworks as the owner's photographs of her show them (January 2027): the many-sided
bridge with its hipped roof and the low director over it, the great screened stage carried on her tripod's
legs, the signal house and the two gun cups, the girder between her two round director houses, the main
director on its flared neck; the raked and caged funnels on their broad skirts; the tripod mainmast with its
searchlight stage and boats' boom; the after director on its lattice stand. Measured off the pictures
with their cameras solved. Metres: x to port, y over her waterline, z ahead of her middle."""
from takao_up import *
from takao_up import mir, slab, rails, block, ngon, scope, glass_, lamp_
from doria_up import rail_, both_, cap_, walls, drum, oval_raft
from vanguard_up import fin
from kurfurst_up import eye
from kgv_up import hull_
from fine import open_boat as ob_
from trento_lines import L

FZ, AZ, MZ, DZ = 15.35, -21.35, -13.8, 27.4                                           # her funnels, her mainmast, the line of her main director
RF = 14.0                                                                            # the floor of her great stage
def MD(x, z): return L.sheer(z)+.03*max(0, 1-(x/max(.5, L.edge(z)))**2)
def roof(z): return 8.35 if z > 38 else lerp(8.02, 8.35, (z-5)/33) if z > 5 else lerp(7.58, 8.02, (z+46)/51)
HOUSE = [(3.1, -46.6), (4.62, -46.1), (5.35, -38.0), (5.75, -30.0), (6.0, -22.0), (6.05, -15.6), (5.75, -14.2), (5.0, -13.2), (4.0, -12.7), (3.5, -12.5), (3.5, 29.2), (4.6, 29.3), (4.6, 39.6), (4.3, 40.7), (3.6, 41.5), (2.4, 42.2)]
def wall_(p, q, y0, y1, th=.05, mat='grey', closed=False): p.wall(q, y0, y1, th, mat, closed=closed); p.tube([(x, y1, z) for x, z in q], .045, 6, 'grey', closed=closed)
def circ(x, z, r, n=40, a0=0, a1=2*pi): k = n if a1-a0 > 6.28 else n; return [(x+r*math.sin(lerp(a0, a1, i/k)), z+r*math.cos(lerp(a0, a1, i/k))) for i in range(n if a1-a0 > 6.28 else n+1)]
def line_(p, a, b, r=.04, mat='grey'): p.tube([a, b], r, 6, mat)
def scopes(p, x, y, z, h=.62): p.lathe([(.2, y-.02), (.2, y+.12), (.13, y+.16), (.13, y+h*.6), (.2, y+h*.66), (.2, y+h), (.1, y+h+.1), (0, y+h+.12)], x, 0, z, 'y', 16, 'grey')


# ---- the long house, what stands along it ------------------------------------------------------------------------------------------------
def house(out):
    A = P('Deckhouse'); A.crease = 30; out.append(A); q = both_(HOUSE)
    A.prism(q, lambda x, z: MD(x, z)-.08, lambda x, z: roof(z), 'grey', top=False, bottom=False); A.prism(q, lambda x, z: roof(z)-.05, lambda x, z: roof(z), 'deck', bottom=False)
    A.tube([(x, roof(z), z) for x, z in q], .045, 6, 'grey')
    for s in S_:
        for z in (-43.0, -38.6, -34.8, -28.0, -24.6, -18.6, -16.4): x = lerp(4.62, 6.0, min(1, (z+46)/24)); eye(A, s*(x+.02), 6.5, z, s*pi/2, .15)
        for z in (-9.0, -5.4, -1.8, 2.0, 6.0, 9.6, 20.0, 26.0): eye(A, s*3.51, 6.95, z, s*pi/2, .15)
        for z in (38.6, 36.0, 33.4, 31.0): eye(A, s*4.61, 7.1, z, s*pi/2, .15)
        for z in (-11.0, 4.0, 15.5): A.door(s*3.5, MD(3.5, z)+.08, z, 'x+' if s > 0 else 'x-', .7, 1.55)
        f = lambda r: [(x*.985, roof(z), z) for x, z in r]
        for r in ([(3.5, -11.6), (3.5, 22.0)], [(4.58, -46.0), (5.0, -41.5), (5.25, -36.5)]): rail_(A, mir(s, r), 0, h=1.0, every=1.6) if False else rl(A, s, r)
        # the broad lockers under their tilted lids, the raft on its four legs between two of them
        for x, z in ((6.3, 18.0), (6.35, 12.8)) + (((6.6, -16.0), (6.75, -24.5)) if s else ()):
            y = MD(x, z); A.box(1.5, .5, 2.05, s*x, y+.22, z, .04, 'grey'); A.box(1.34, 1.25, 1.85, s*x, y+1.0, z, .03, 'grey'); A.box(1.8, .2, 2.35, s*x, y+1.72, z, .06, 'dark'); A.push(T(s*x, y+1.82, z-.1) @ RX(.0)); A.side([(-.62, 0), (.55, 0), (-.25, .82)], .07, .5, mat='grey') if False else None; A.pop()
            A.prism([(s*x-.55, z+.45), (s*x+.55, z+.45), (s*x+.55, z-.5), (s*x-.55, z-.5)], y+1.8, lambda a, b, y=y, z=z: y+1.84+.78*(z+.45-b)/.95, 'black')
        y = MD(6, 15.4); oval_raft_(A, s*6.0, y+2.95, 15.4); [A.rod((s*(6.0+a), y, 15.4+b), (s*(6.0+a*.9), y+2.35, 15.4+b), .06, 8, 'grey') for a in (-.7, .7) for b in (-1.1, 1.1)]; A.box(1.7, .08, 2.6, s*6.0, y+2.34, 15.4, .02, 'grey')
        reel(A, s*5.9, MD(6, 15.4), 15.4, .62, 1.5)
        for zc in (-8.1, -11.5): y = MD(6.4, zc); oval_raft_(A, s*6.7, y+2.95, zc, 1.75 if zc < -9 else 2.0); [A.rod((s*(6.7+a), y, zc+b), (s*(6.7+a*.9), y+2.35, zc+b), .06, 8, 'grey') for a in (-.7, .7) for b in (-1.1, 1.1)]; A.box(1.7, .08, 2.6, s*6.7, y+2.34, zc, .02, 'grey')
        for z, w, h, l in ((-28.0, 1.4, .95, 2.0), (-36.9, 1.1, .8, 1.7), (-41.0, 1.1, .8, 2.3)): A.box(w, h, l, s*(6.3 if z > -36 else 6.0), MD(6, z)+h/2, z, .03, 'grey'); A.box(w+.1, .08, l+.1, s*(6.3 if z > -36 else 6.0), MD(6, z)+h+.02, z, .02, 'dark' if z > -36 else 'grey')
        y = MD(6, -39.5); A.box(1.0, 2.2, 1.0, s*6.5, y+1.1, -39.2, .04, 'grey'); A.box(1.25, .22, 1.3, s*6.5, y+2.3, -39.2, .04, 'grey')
        A.box(1.5, .35, 1.1, s*7.6, MD(7.6, -36.6)+.17, -36.9, .03, 'grey')
        A.stairs((s*5.85, MD(6, -37)+.05, -37.0), (s*5.45, roof(-34.5), -34.5), .7)
        reel(A, s*5.6, MD(6, -46.0), -46.2, .55, 1.2); reel(A, s*5.5, MD(5.5, 36.0), 35.4, .6, 1.3)
    # the roof: skylights, lockers, mushroom vents
    for x, z, w, l in ((1.05, -30.0, 1.5, 2.7), (-1.05, -30.0, 1.5, 2.7), (2.5, -36.6, 1.3, 2.4), (-2.5, -36.6, 1.3, 2.4), (0, -36.9, 1.2, 2.2), (3.1, -43.3, 1.2, 1.6)): y = roof(z); A.box(w, .32, l, x, y+.16, z, .05, 'grey'); [eye_up(A, x+e*.28*w, y+.325, z+(k-.5)*l/3*1.0) for e in (-.0,) for k in (-.5, .5, 1.5)]
    for s in S_: y = roof(-42); A.box(1.5, 1.65, 2.2, s*1.45, y+.83, -41.6, .04, 'grey')
    A.box(1.35, 1.75, 1.6, 2.45, roof(-33)+.87, -32.3, .03, 'grey'); A.box(1.45, .08, 1.7, 2.45, roof(-33)+1.78, -32.3, .02, 'grey')
    for x, z in ((3.9, -26.6), (-3.9, -26.6), (1.2, -26.0), (4.3, -44.6), (-4.3, -44.6), (2.9, -28.2)): y = roof(z); A.lathe([(.2, y), (.2, y+.35), (.34, y+.4), (.34, y+.55), (0, y+.6)], x, 0, z, 'y', 18, 'grey')


def rl(A, s, r):
    "a rail that keeps to the roof's own fall"
    n = max(2, int(math.dist(r[0], r[-1])/1.7)); L_ = [0]; [L_.append(L_[-1]+math.dist(a, b)) for a, b in zip(r, r[1:])]; pt = []
    for i in range(n+1):
        d = L_[-1]*i/n; k = max(j for j in range(len(r)-1) if L_[j] <= d+1e-9); u = (d-L_[k])/max(1e-6, L_[k+1]-L_[k]); pt.append((s*(lerp(r[k][0], r[k+1][0], u)-.05), lerp(r[k][1], r[k+1][1], u)))
    for x, z in pt: A.rod((x, roof(z), z), (x, roof(z)+1.0, z), .025, 5, 'rail')
    for h in (.35, .68, 1.0): A.tube([(x, roof(z)+h, z) for x, z in pt], .018, 4, 'rail')
def eye_up(p, x, y, z, r=.16): p.lathe([(r+.04, y-.01), (r+.04, y+.03), (r, y+.03), (r, y+.012), (0, y+.012)], x, 0, z, 'y', 14, 'dark')
def oval_raft_(p, x, y, z, l=2.05, w=1.12, r=.3):
    "one of her great oval rafts, lying flat: two lashed rings one on the other, the slatted floor in them"
    for dy in (-.3, .2):
        q = [(x+(w-r)*math.copysign(abs(math.sin(t))**.7, math.sin(t)), y+dy, z+(l-r)*math.copysign(abs(math.cos(t))**.7, math.cos(t))) for t in [2*pi*i/48 for i in range(48)]]; p.tube(q, r, 12, 'canvas', closed=True)
        for i in range(2, 48, 6): a, b = q[i], q[(i+1) % 48]; d = (Vector(b)-Vector(a)).normalized(); c = Vector(a); p.tube([tuple(c-d*.05), tuple(c+d*.05)], r+.015, 12, 'wood')
    for k in range(-2, 3): p.box(.16, .05, 2*(l-r)*(1-.04*k*k), x+k*.3, y-.3, z, .01, 'wood')
    for k in range(-3, 4): p.box(2*(w-r), .05, .14, x, y-.24, z+k*.45, .01, 'wood')
def reel(p, x, y, z, r, w):
    "a cable on its drum, in its two cheeks"
    p.cyl(r, w, x, y+r+.22, z, 'z', 26, .03, 'wood'); [p.cyl(r+.16, .07, x, y+r+.22, z+e*(w/2+.05), 'z', 26, .02, 'grey') for e in (-1, 1)]; [p.beam((x+a, y, z+e*(w/2+.05)), (x, y+r+.22, z+e*(w/2+.12)), .09, .06, 'grey') for e in (-1, 1) for a in (-.5, .5)]


# ---- the foot of her bridge, her bridge -------------------------------------------------------------------------------------------------------
BR = [(4.1, 32.9), (4.0, 35.5), (1.5, 37.95)]                                        # her wheelhouse, its port half from aft
SY, HY, RY_ = 12.88, 13.5, 13.62                                                     # the sill and the head of her windows, the eaves
def bridge(out):
    B = P('Bridge'); B.crease = 25; out.append(B); q = both_([(3.45, 32.9)]+BR)
    B.loft([[(x*(1.03 if z > 33 else 1), y, z) for x, z in q] for y in (roof(38)-.1, SY-.35)], 'grey', caps=False); B.loft([[(x*(1.03 if z > 33 else 1), SY-.35, z) for x, z in q], [(x*1.04 if z > 33 else x, SY-.05, z+(.07 if z > 37 else 0)) for x, z in q]], 'grey', caps=False)
    w = both_(BR); G = P('Bridge_Windows'); G.crease = 25; out.append(G)
    for a, b, n in ((w[0], w[1], 4), (w[1], w[2], 6), (w[2], w[3], 4), (w[3], w[4], 6), (w[4], w[5], 4)):
        u = Vector((b[0]-a[0], 0, b[1]-a[1])); G.wall([a, b], SY, HY, .03, 'glass')
        for i in range(n+1): x, z = lerp(a[0], b[0], i/n), lerp(a[1], b[1], i/n); G.push(T(x, (SY+HY)/2, z) @ RY(math.atan2(u.x, u.z))); G.box(.07, HY-SY+.02, .1, 0, 0, 0, .01, 'grey'); G.pop()
    for y0, y1, e in ((SY-.07, SY, 1.035), (HY, RY_, 1.045)): B.prism([(x*e, z+(.08 if z > 37 else 0)) for x, z in w], y0, y1, 'grey')
    # the hipped roof: eaves, its ridge running aft
    R = P('Bridge_Roof'); R.crease = 12; out.append(R); ev = [(x*1.05, RY_, z+(.1 if z > 37 else 0)) for x, z in w]; rg = [(2.2, 14.3, 32.9), (2.2, 14.3, 34.4), (.95, 14.3, 35.9), (-.95, 14.3, 35.9), (-2.2, 14.3, 34.4), (-2.2, 14.3, 32.9)]; R.loft([ev, rg], 'deck', caps=False); R.prism([(x, z) for x, _, z in rg], 14.2, 14.3, 'deck')
    B.wall([(4.1, 32.9), (-4.1, 32.9)], SY-.1, 14.28, .05)
    # the lower storey carried on aft under her stage, its roof railed, a storey lower at the back of it
    lo = both_([(3.05, 24.4), (3.45, 26.0), (3.45, 32.9)]); B.prism(lo, roof(28)-.1, 10.05, 'grey', top=False, bottom=False); cap_(B, lo, 10.05); up = both_([(3.3, 28.3), (3.45, 28.5), (3.45, 32.9)]); B.prism(up, 10.0, 12.05, 'grey', top=False, bottom=False); cap_(B, up, 12.05)
    rail_(B, both_([(3.0, 24.45), (3.4, 26.05), (3.4, 28.2)]), 10.05, h=1.0, every=1.2)
    for s in S_:
        # two rows of scuttles down her sides, the signal lamp's red box
        for y in (9.35, 11.1):
            for t in (.3, .78): x, z = lerp(4.12, 1.54, t), lerp(35.5, 37.95, t); eye(B, s*(x+.02), y, z+.02, s*math.atan2(2.45, 2.58), .15)
            for z in (34.4, 32.0, 30.0): eye(B, s*(4.17 if z > 33 else 3.47), y, z, s*pi/2, .15)
        B.box(.32, .55, .95, s*4.28, 11.55, 34.0, .03, 'red'); B.cyl(.17, .5, s*4.45, 11.62, 33.6, 'y', 16, .02, 'dark')
        # the wing: the closed upper bay, its floor's swept lower one under a long visor
        bay = mir(s, [(3.3, 28.5), (3.75, 28.5), (3.95, 28.75), (3.95, 32.1), (3.7, 32.45), (3.3, 32.5)]); B.prism(bay, 11.85, 13.9, 'grey', top=False, bottom=True); B.prism(bay, 12.02, 12.06, 'deck'); B.prism(mir(s, [(3.3, 30.9), (3.95, 30.9), (3.95, 32.1), (3.7, 32.45), (3.3, 32.5)]), 13.3, 13.38, 'grey')
        B.lathe([(.28, 13.38), (.28, 13.45), (.16, 13.5), (0, 13.5)], s*3.6, 0, 31.6, 'y', 16, 'grey')
        low = mir(s, [(3.4, 29.2), (4.15, 29.25), (4.45, 29.7), (4.45, 31.9), (4.15, 32.3), (3.4, 32.35)]); B.prism(low, 9.95, 11.25, 'grey', top=True, bottom=True); B.prism([(x+s*.05, z) for x, z in low], 10.95, 11.03, 'grey'); B.loft([[(x, 11.25, z) for x, z in low], [(s*3.4 if abs(x) < 3.5 else x-s*.15, 11.75, z) for x, z in low]], 'grey', caps=True)
        line_(B, (s*4.0, 12.6, 30.8), (s*4.45, 12.62, 30.8), .05); B.box(.5, .06, 1.1, s*4.2, 12.6, 30.5, .02, 'grey')
        # the sloping screens of the ladders up to her wings, abaft
        fin(B, mir3(s, [(3.42, 10.05, 25.9), (3.42, 10.95, 25.9), (3.42, 13.0, 28.5), (3.42, 12.05, 28.5)]), th=.06); B.stairs((s*3.0, 10.05, 25.7), (s*3.0, 12.05, 28.2), .7)
        B.ring(.36, .085, s*3.1, 10.6, 24.5, 'z', 24, 8, 'red')
        for z, h in ((28.1, 1.5), (27.3, 1.5)): B.lathe([(.36, MD(4, z)-.05), (.36, MD(4, z)+h+.3), (.3, MD(4, z)+h+.36), (0, MD(4, z)+h+.36)], s*4.05, 0, z, 'y', 22, 'grey')
        for z in (27.9,): B.stairs((s*3.9, MD(4, 24)+.0, 21.9), (s*3.9, roof(24), 24.1), .7)
    for k in range(9): B.tube([(1.0, 8.9+.42*k, 37.98), (1.0, 8.9+.42*k, 38.1), (1.4, 8.9+.42*k, 38.1), (1.4, 8.9+.42*k, 37.98)], .018, 4, 'rail')
    # the compass platform on her roof: the lookout's box ahead, the screen swept back round the low director
    C = P('Low_Director'); C.crease = 30; out.append(C); sc = both_([(1.2, 31.95), (2.1, 32.6), (2.5, 34.1), (2.3, 35.5), (1.35, 36.6), (1.0, 38.0)])
    C.loft([[(x*.8, 13.95, z*.98+.68) for x, z in sc], [(x, 14.4, z) for x, z in sc]], 'grey', caps=True); cap_(C, sc, 14.42); wall_(C, sc[2:-2], 14.35, 15.38); rail_(C, both_([(2.45, 34.0), (2.05, 32.65), (1.2, 32.0)])[::-1][:3], 14.42, h=.95, every=1.0); rail_(C, both_([(2.45, 34.0), (2.05, 32.65), (1.2, 32.0)])[:3], 14.42, h=.95, every=1.0); C.prism([(1.0, 38.0), (.95, 38.95), (-.95, 38.95), (-1.0, 38.0)], 14.35, 15.38, 'grey'); C.prism([(.8, 38.95), (.8, 39.35), (-.8, 39.35), (-.8, 38.95)], 14.0, 15.0, 'grey'); C.lathe([(.34, 15.38), (.34, 15.46), (.2, 15.5), (0, 15.5)], .35, 0, 38.3, 'y', 18, 'grey')
    C.rod((.23, 15.35, 38.5), (.23, 16.85, 38.5), .035, 6, 'grey'); C.push(T(.23, 17.35, 38.5) @ RY(.5)); C.ring(.48, .035, 0, 0, 0, 'z', 30, 6, 'grey'); C.pop()
    director(C, 0, 14.42, 34.25, 1.55, 16.75, 14.42, -2.35, (1.0, -.2)); rail_(C, both_([(2.45, 34.0), (2.0, 32.95)]), 14.42, h=.95, every=1.0) if False else None
def mir3(s, q): return [(s*x, y, z) for x, y, z in q]
def director(p, x, y0, z, r, y1, yn, arm, sc, rn=None):
    "a round director: its drum, the flat roof with a raised lip, two periscopes, the slots its glasses look out of, the two boxes of its rangefinder, the gun layers' hoods"
    rn = rn or r*.82; drum(p, x, z, [(rn, y0), (rn, y0+.55), (r-.05, y0+.62), (r, y0+.7), (r, y1-.06), (r-.06, y1), (0, y1+.05)], 56)
    m = lerp(y0+.6, y1, .66)
    for s in S_:
        p.push(T(x, 0, z) @ RY(arm*s) if s > 0 else T(x, 0, z) @ RY(-arm)); p.box(.62, .7, 1.75, 0, m, r+.35, .04, 'grey'); p.box(.5, .3, .06, 0, m, r+1.24, .01, 'black'); p.pop()
        p.push(T(x, 0, z) @ RY(s*.42)); p.cube(.2, .85, .05, 0, lerp(y0+.6, y1, .5), r-.005, 'black'); p.tube([(-.12, y1-.35, r), (-.12, y0+.9, r)], .03, 5, 'grey'); p.pop()
        line_(p, (x+s*.7, y0+.95, z+r*.8), (x+s*.78, y0+1.0, z+r+1.0), .07)
    scopes(p, x+.26, y1, z+r*.72); scopes(p, x+.26, y1, z-r*.78); c = circ(x, z, r-.05, 36); p.tube([(a, y1+.28, b) for a, b in c], .022, 5, 'rail', closed=True); [p.rod((a, y1-.02, b), (a, y1+.28, b), .022, 5, 'rail') for a, b in c[::4]]


# ---- the tripod, the great stage, the tower on it ----------------------------------------------------------------------------------------------
LF = ((3.77, 8.0, 31.6), (1.3, 21.9, 28.5)); LA = ((5.2, None, 20.95), (1.4, 21.0, 25.6))
def tower(out):
    A = P('Great_Stage'); A.crease = 30; out.append(A); q = both_([(3.3, 21.75), (4.25, 22.1), (4.55, 24.0), (4.8, 29.0), (4.8, 32.75)]); cap_(A, q, RF); A.prism(q, RF-.14, RF-.05, 'grey'); A.wall(both_([(3.3, 21.75), (3.95, 21.85), (4.22, 22.2), (4.55, 24.0), (4.8, 29.0), (4.8, 32.75), (2.65, 32.75)])[:7], 13.62, 15.2, .06); A.wall([(-x, z) for x, z in [(3.3, 21.75), (3.95, 21.85), (4.22, 22.2), (4.55, 24.0), (4.8, 29.0), (4.8, 32.75), (2.65, 32.75)]][::-1], 13.62, 15.2, .06)
    for s in S_:
        e = mir3(s, [(3.3, 15.2, 21.75), (3.95, 15.2, 21.85), (4.22, 15.2, 22.2), (4.55, 15.2, 24.0), (4.8, 15.2, 29.0), (4.8, 15.2, 32.75), (2.65, 15.2, 32.75)]); A.tube(e, .05, 6, 'grey')
        # the long visor along the head of its forward face
        A.loft([[(s*2.65, 15.15, 32.78), (s*4.85, 15.15, 32.78)], [(s*2.65, 14.95, 33.2), (s*4.95, 14.95, 33.2)], [(s*2.65, 14.55, 33.25), (s*4.95, 14.55, 33.25)], [(s*2.65, 14.45, 32.78), (s*4.85, 14.45, 32.78)]], 'grey', caps=True) if False else A.prism(mir(s, [(2.7, 32.78), (4.8, 32.78), (4.8, 33.05), (2.7, 33.05)]), 14.5, 14.95, 'grey')
        f, g = LF; A.tube([(s*a, b, c) for a, b, c in (f, g)], .33, 24, 'grey'); f, g = LA; y = MD(5.2, 20.95); A.tube([(s*f[0], y-.05, f[2]), (s*g[0], g[1], g[2])], .36, 24, 'grey'); A.lathe([(.62, y-.03), (.62, y+.12), (.4, y+.2)], s*f[0], 0, f[2], 'y', 24, 'grey')
        for z in (30.5, 27.0, 23.6): fin(A, mir3(s, [(3.4, 13.9, z), (4.7, 13.9, z), (3.4, 12.6 if z > 28 else 13.2, z)]), th=.05)
    # the lattice girder from leg to leg across the back of it
    z = 21.72; [A.tube([(-3.9, y, z), (3.9, y, z)], .1, 8, 'grey') for y in (13.2, 14.45)]
    for i in range(12): a, b = lerp(-3.7, 3.7, i/12), lerp(-3.7, 3.7, (i+1)/12); [A.beam((a, y0, z+e), (b, y1, z+e), .07, .05, 'grey') for y0, y1, e in ((13.2, 14.45, .05), (14.45, 13.2, -.05))]
    # on it: the signal house in her middle, the small one before it, the trunk and the pipes up the middle of the mast
    for s in S_:
        b = mir(s, [(.5, 27.0), (2.4, 27.0), (2.4, 22.95), (.5, 22.95)]); A.prism(b, RF, 15.9, 'grey', top=False, bottom=False); A.prism([(x+(.06 if abs(x) > 1 else -.06)*s, z+(.07 if z > 25 else -.07)) for x, z in b], 15.84, 15.96, 'deck'); [eye(A, s*2.42, 15.2, z, s*pi/2, .15) for z in (24.0, 25.9)]; A.door(s*1.45, RF+.05, 27.0, 'z+', .66, 1.6); A.box(.07, .32, .4, s*2.44, 15.1, 24.9, .01, 'white')
    drum(A, 0, 28.0, [(.62, RF), (.62, 17.0)], 30)
    for x, z in ((.95, 27.6), (.95, 28.2), (-.95, 27.6), (-.95, 28.2)): A.tube([(x, RF, z), (x, 17.0, z)], .16, 14, 'grey'); A.lathe([(.22, RF), (.22, RF+.35), (.16, RF+.4)], x, 0, z, 'y', 16, 'grey')
    for s in S_: lamp_(A, s*4.0, RF, 31.9, s*.9); A.box(.5, .5, .5, s*2.9, RF+.25, 29.9, .04, 'grey')
    # the signal house and its platforms
    H = P('Signal_House'); H.crease = 30; out.append(H); w = [(1.6, 30.0), (2.45, 27.0), (2.45, 25.2), (-2.45, 25.2), (-2.45, 27.0), (-1.6, 30.0)]; H.prism(w, 17.0, 19.2, 'grey', top=False, bottom=True); H.prism([(x*1.03, z+(.07 if z > 29 else -.06 if z < 26 else 0)) for x, z in w], 19.14, 19.28, 'grey'); H.prism(w, 19.28, 19.3, 'deck')
    for s in S_:
        for t in (.12, .36, .6, .85): x, z = lerp(1.6, 2.45, t), lerp(30.0, 27.0, t); win(H, s*(x+.02), 18.55, z, s*(pi/2-.25))
        H.box(.07, .35, .35, s*2.5, 18.4, 26.2, .01, 'white'); H.door(s*2.45, 17.1, 25.8, 'x+' if s > 0 else 'x-', .65, 1.5)
        # the walk along its side, screened, its after end squared
        o = mir(s, [(2.0, 29.0), (2.95, 28.2), (3.35, 26.9), (3.35, 24.3), (1.7, 24.3)]); H.prism(o, 16.95, 17.08, 'grey'); wall_(H, o[1:], 17.02, 18.1); [fin(H, mir3(s, [(2.6, 16.95, z), (3.3, 16.95, z), (2.6, 16.2, z)]), th=.04) for z in (27.0, 24.8)]
        # her two cups for the light guns, the port one broader
        x, z, r = CUP[s]; cup(H, x, 17.1, z, r, 18.1); [line_(H, (x+r*.6*math.sin(a), 17.0, z+r*.6*math.cos(a)), (s*1.9, 16.1, 29.4), .05) for a in (-.9, 0, .9)]
    for x in (-1.05, -.35, .35, 1.05): win(H, x, 18.55, 30.02, 0)
    H.prism([(1.9, 30.1), (1.7, 30.9), (-1.7, 30.9), (-1.9, 30.1)], 16.95, 17.08, 'grey')
    # the box of plate the legs run up through to the director houses
    M = P('Mast_Trunk'); M.crease = 30; out.append(M); M.prism(both_([(1.55, 28.6), (2.0, 26.5), (2.0, 24.5)]), 19.28, 23.2, 'grey', top=True, bottom=False); M.loft([[(x, 20.25, z) for x, z in both_([(1.3, 24.62), (1.3, 24.48)])], [(x, 20.9, z) for x, z in both_([(3.6, 24.62), (3.6, 24.48)])], [(x, 23.1, z) for x, z in both_([(3.6, 24.62), (3.6, 24.48)])]], 'grey', caps=True)
    for s in S_:
        x, z = 3.7, 26.8; drum(M, s*x, z, [(.66, 19.25), (.7, 19.3), (.7, 21.3), (1.86, 21.75), (1.86, 22.28), (1.9, 22.32), (1.86, 22.36), (1.86, 23.52), (1.8, 23.62), (0, 23.68)], 60)
        M.prism(mir(s, [(1.8, 27.8), (3.6, 28.4), (3.6, 24.6), (1.8, 24.6)]), 21.7, 23.0, 'grey')
        for a, u, h in ((.55, 1.25, .42), (-.65, 1.3, .38), (1.7, 1.1, .5), (-1.9, 1.15, .45)): cx, cz = s*x+u*math.sin(s*a), z+u*math.cos(a); M.lathe([(.3, 23.55), (.3, 23.62+h), (.25, 23.66+h), (0, 23.66+h)], cx, 0, cz, 'y', 18, 'grey')
        for a, u in ((.15, .55), (1.1, .5), (-.5, .35)): M.push(T(s*x+u*math.sin(s*a), 23.85, z+.3+u*math.cos(a)) @ RY(s*a)); M.box(.5, .5, .42, 0, 0, 0, .03, 'grey'); M.lathe([(.14, .212), (0, .214)], 0, 0, 0, 'z', 14, 'dark'); M.pop()
        M.lathe([(.16, 23.6), (.16, 24.1), (.26, 24.14), (.26, 24.22), (.16, 24.26), (.16, 24.34), (.26, 24.38), (.26, 24.46), (.16, 24.5), (.2, 24.62), (0, 24.66)], s*3.9, 0, 25.5, 'y', 18, 'grey')
        for a, h in ((.1, 22.75), (1.15, 22.75), (2.05, 22.7)): M.push(T(s*x, h, z) @ RY(s*a)); M.lathe([(.24, 1.75), (.24, 2.3), (.19, 2.33), (.18, 2.22), (0, 2.22)], 0, 0, 0, 'z', 18, 'grey') if a != 2.05 else None; M.cube(.3, .2, .05, .75, .1, 1.72, 'black') if a < .2 else None; M.pop()
        M.tube([(s*3.0, 23.6, 26.0), (s*2.0, 23.9, 26.2), (s*1.9, 24.6, 26.3)], .05, 6, 'grey')
        # the lattice arm of her signal yard
        a, e = Vector((s*3.4, 22.2, 24.9)), Vector((s*9.15, 22.0, 25.1)); k = .5; M.tube([tuple(a), tuple(e)], .09, 7, 'grey'); M.tube([tuple(a+Vector((0, -k, 0))), tuple(e)], .06, 6, 'grey'); [M.rod(tuple(a.lerp(e, t)), tuple((a+Vector((0, -k, 0))).lerp(e, t+.07)), .035, 5, 'grey') for t in [i/9 for i in range(9)]]
    # the girder that faces it, plate over its lattice
    f = [(-3.0, 28.45), (-1.2, 28.95), (1.2, 28.95), (3.0, 28.45)]; M.wall(f, 22.0, 23.05, .06); M.tube([(x, 23.05, z) for x, z in f], .04, 6, 'grey')
    for (a, b), (c, d) in zip(f, f[1:]):
        n = 3; M.tube([(a, 20.55, b), (c, 20.55, d)], .07, 6, 'grey')
        for i in range(n): u = lambda t: (lerp(a, c, t), lerp(b, d, t)); p0, p1 = u(i/n), u((i+1)/n); M.beam((p0[0], 20.55, p0[1]), (p1[0], 22.0, p1[1]), .09, .05, 'grey'); M.beam((p0[0], 22.0, p0[1]), (p1[0], 20.55, p1[1]), .09, .05, 'grey'); M.beam((p0[0], 20.55, p0[1]), (p0[0], 22.0, p0[1]), .09, .05, 'grey')
    M.tube([(1.2, 23.0, 28.9), (1.5, 26.0, 28.3)], .02, 4, 'rail') if False else None
    # the neck that spreads under the main director, its railed stage, the director
    N = P('Main_Director'); N.crease = 30; out.append(N); N.loft([[(x, y, z+c) for x, z in circ(0, 0, r, 40)] for y, r, c in ((22.9, 1.3, 26.9), (23.6, 1.16, 27.0), (24.5, 1.1, 27.15), (25.0, 1.22, 27.25), (25.55, 1.5, 27.4))], 'grey', caps=False)
    for s in S_: N.tube([(s*1.4, 21.0, 25.6), (s*.95, 25.1, 26.6)], .34, 20, 'grey'); N.tube([(s*1.3, 21.9, 28.5), (s*.85, 24.3, 28.0), (s*.8, 24.6, 27.8)], .3, 20, 'grey')
    drum(N, 0, DZ, [(1.5, 25.5), (1.6, 25.95), (2.33, 25.98), (2.33, 26.1), (0, 26.1)], 52); cap_(N, circ(0, DZ, 2.3, 52), 26.12); c = circ(0, DZ, 2.3, 44); rail_(N, c+c[:1], 26.12, h=1.05, every=1.1); [fin(N, [(1.4*math.sin(a), 25.5, DZ+1.4*math.cos(a)), (2.25*math.sin(a), 25.97, DZ+2.25*math.cos(a)), (1.5*math.sin(a), 25.97, DZ+1.5*math.cos(a))], th=.05) for a in [2*pi*(k+.5)/8 for k in range(8)]]
    director(N, 0, 26.05, DZ, 1.6, 28.85, 26.12, -2.2, None, 1.28); N.tube([(.3, 28.9, 25.76), (.29, 33.6, 25.74)], .035, 6, 'rail')
    N.tube([(.24, 22.9, 24.3), (.26, 31.2, 24.05)], .055, 7, 'grey'); N.lathe([(.5, 31.2), (.56, 31.24), (.5, 31.28), (.12, 31.3), (0, 31.3)], .26, 0, 24.05, 'y', 26, 'grey'); N.beam((.24, 26.0, 24.15), (0, 26.0, 25.4), .1, .08, 'grey')
CUP = {1: (1.95, 29.9, 1.6), -1: (-2.44, 30.4, 1.25)}
def win(p, x, y, z, w, b=.42, h=.3): p.push(T(x, y, z) @ RY(w)); p.box(b+.1, h+.1, .05, 0, 0, 0, .01, 'grey'); p.cube(b, h, .04, 0, 0, .012, 'black'); p.pop()
def cup(p, x, y, z, r, yt, foot=.55):
    "a round screened stage for a light gun on its dished underside"
    drum(p, x, z, [(r*.45, y-foot), (r*.94, y-.1), (r, y-.02), (r, y+.02), (0, y+.02)], 44); c = circ(x, z, r, 44); p.wall(c, y-.02, yt, .05, 'grey', closed=True); p.tube([(a, yt, b) for a, b in c], .045, 6, 'grey', closed=True); cap_(p, circ(x, z, r-.04, 44), y+.05)


# ---- her funnels ----------------------------------------------------------------------------------------------------------------------------------------
def ring(a, b, z, y, sq=.25, n=72): return [(x, y, zz) for x, zz in oval(a, b, n, sq) for zz in (zz+z,)]
def funnel(A, K, zc, a, b, base, yf, yk, yc, mouth, yb=None):
    "the skirt spread over the house's roof, the plain upright casing banded with hoops, the black top and its broad rolled collar, the raked inner pipe under its cage"
    zf, zb, af = base; n = 72; o = ring(a, b, zc, 0); S = []
    for t in [i/9 for i in range(10)]:
        k = t**1.2; y = lerp(yf, yb, t); c = [(x, y, z) for x, _, z in ring(lerp(a, af, k), lerp(b, (zf-zb)/2, k), lerp(zc, (zf+zb)/2, k), 0, lerp(.25, .6, k))]; S.append(c)
    A.loft(S[::-1], 'grey', caps=False); A.loft([ring(a, b, zc, yf), ring(a, b, zc, yk)], 'grey', caps=False); K.loft([ring(a+.01, b+.01, zc, yk), ring(a+.01, b+.01, zc, yc-.35)], 'black', caps=False)
    for y in [lerp(yf, yk, t) for t in (.03, .3, .58, .84)]: A.tube(ring(a+.05, b+.05, zc, y), .028, 5, 'grey', closed=True)
    for k in (3, 6): A.tube([(p[0]*1.005, p[1], p[2]) for p in S[k]], .025, 5, 'grey', closed=True)
    K.loft([ring(a, b, zc, yc-.4), ring(a+.22, b+.22, zc, yc-.28), ring(a+.28, b+.28, zc, yc-.05), ring(a+.22, b+.22, zc, yc+.05), ring(a-.3, b-.3, zc, yc+.3)], 'dark', caps=False)
    y1, z1, y0, z0 = mouth; m = lambda z: lerp(y0, y1, (z-z0)/(z1-z0)); hw = (z1-z0)/2; cz = (z0+z1)/2; rim = [(x, m(z), z) for x, _, z in ring(a-.38, hw, cz, 0)]; K.loft([ring(a-.3, b-.38, zc, yc-.1), rim], 'black', caps=False); inn = [(x*.95, y-.0, cz+(z-cz)*.95) for x, y, z in rim]; K.loft([rim, inn], 'dark', caps=False); K.loft([inn, [(x*.94, yc-.3, zc+(z-cz)*.9) for x, _, z in rim]], 'black', caps=False); K.prism([(x*.93, zc+(z-cz)*.92) for x, _, z in rim], yc-.4, yc-.3, 'black')
    hub = (0, m(cz)+.14, cz); K.lathe([(.2, -.04), (.2, .05), (0, .08)], hub[0], hub[1], hub[2], 'y', 14, 'dark'); K.tube([(x, y+.06, z) for x, y, z in rim], .05, 6, 'grey', closed=True)
    for i in range(14): x, y, z = min(rim, key=lambda v: abs(math.remainder(math.atan2(v[0]/(a-.38), (v[2]-cz)/hw)-2*pi*(i+.5)/14, 2*pi))); K.rod((x, y+.05, z), hub, .035, 5, 'grey')
    K.tube([(x*1.02, lerp(yc+.3, m(z), .5), z+(z-cz)*.01) for x, _, z in rim[4:33]], .025, 5, 'dark')
def funnels(out):
    A = P('Funnels'); A.crease = 32; K = P('Funnel_Caps'); K.crease = 32; out.extend((A, K))
    funnel(A, K, FZ, 2.25, 3.72, (22.9, 7.5, 2.95), 12.0, 16.06, 17.16, (20.28, 18.15, 17.95, 11.95), roof(15)-.05); funnel(A, K, AZ, 1.8, 2.38, (-16.4, -26.0, 2.95), 12.2, 15.8, 16.62, (18.85, -19.95, 17.15, -23.6), roof(-21)-.05)
    for s in S_:
        for x, z, y0, y1 in ((.35, FZ+4.0, 12.3, 15.9), (.8, FZ+3.9, 12.1, 15.9), (.4, FZ-4.0, 12.2, 16.3), (.85, FZ-3.85, 12.2, 16.2), (.3, AZ-2.6, 12.0, 15.9), (.72, AZ-2.5, 11.8, 15.9)):
            A.tube([(s*x, y0, z), (s*x, y1, z)], .17, 14, 'grey'); [A.lathe([(.22, y), (.22, y+.12), (.17, y+.14)], s*x, 0, z, 'y', 14, 'grey') for y in (y0+.9, lerp(y0, y1, .6))]; A.lathe([(.17, y1), (.23, y1+.03), (.23, y1+.1), (0, y1+.12)], s*x, 0, z, 'y', 14, 'dark')
        # the searchlight hands' perch on her side, the ladder up it
        A.prism(mir(s, [(2.2, FZ+1.25), (3.0, FZ+1.1), (3.15, FZ+.3), (3.0, FZ-.5), (2.2, FZ-.65)]), 14.55, 14.63, 'dark'); fin(A, mir3(s, [(2.25, 14.55, FZ+.3), (3.05, 14.55, FZ+.3), (2.25, 13.9, FZ+.3)]), th=.04)
        p0 = lambda y, z, zc, a, b: a*math.sqrt(max(0, 1-((z-zc)/b)**2))
        ladder_(A, s, 2.3, 2.95, 12.0, roof(15), 15.9, FZ-2.0, 1.97 if False else 2.05); ladder_(A, s, 1.8, 2.95, 12.2, roof(-21), 15.7, AZ+.2, 1.84)
        # the life-saving locker, the hoods over its scuttles aft
    for x in (-.9, -.3, .3, .9): K.push(T(x, 15.9+.45, AZ-2.5)); K.cyl(.17, .2, 0, 0, 0, 'z', 14, .02, 'black'); K.pop()
def ladder_(A, s, a, af, yf, y0, y1, z, xt):
    pt = [(xt+.12, y1), (xt+.12, yf), (lerp(xt, af, .38)+.1, lerp(yf, y0, .5)), (af+.06, y0)]
    for e in (-.22, .22): A.tube([(s*x, y, z+e) for x, y in pt], .03, 5, 'grey')
    L_ = [0]; [L_.append(L_[-1]+math.dist(p, q)) for p, q in zip(pt, pt[1:])]; n = int(L_[-1]/.36)
    for i in range(1, n): d = L_[-1]*i/n; k = max(j for j in range(3) if L_[j] <= d); u = (d-L_[k])/(L_[k+1]-L_[k]); x, y = lerp(pt[k][0], pt[k+1][0], u), lerp(pt[k][1], pt[k+1][1], u); A.rod((s*x, y, z-.22), (s*x, y, z+.22), .018, 4, 'grey')


# ---- her mainmast and the stage of it, the boats' boom -----------------------------------------------------------------------------------------------
MF = 13.7; MTUB = (2.5, -16.9, 1.42)
def mainmast(out):
    M = P('Mainmast'); M.crease = 32; out.append(M); y = roof(MZ); M.lathe([(.62, y-.03), (.62, y+.25), (.44, y+.35), (.41, 16.5)], 0, 0, MZ, 'y', 28, 'grey'); M.lathe([(.41, 16.5), (.38, 20.0), (.33, 25.15)], 0, 0, MZ, 'y', 28, 'black')
    for s in S_: M.tube([(s*5.0, MD(5, -19.1)-.05 if False else roof(-19)-.05, -19.0), (s*2.45, 15.3, -16.3)], .32, 22, 'grey'); M.tube([(s*2.45, 15.3, -16.3), (s*.3, 22.3, MZ-.35)], .32, 22, 'black')
    M.lathe([(.55, 21.7), (.55, 22.1), (.4, 22.16)], 0, 0, MZ-.15, 'y', 24, 'grey'); [M.tube([(e, roof(MZ)+.5, MZ+.5), (e, 24.9, MZ+.42)], .025, 5, 'rail') for e in (-.2, .2)]; [M.rod((-.2, 8.8+.42*k, MZ+.48), (.2, 8.8+.42*k, MZ+.48), .016, 4, 'rail') for k in range(39)]
    # the house at its foot
    M.prism([(1.85, -14.75), (1.85, -17.45), (-1.85, -17.45), (-1.85, -14.75)], roof(-16)-.05, 9.85, 'grey', top=False, bottom=False); cap_(M, [(1.9, -14.7), (1.9, -17.5), (-1.9, -17.5), (-1.9, -14.7)], 9.88); rail_(M, [(1.8, -14.8), (1.8, -17.4)], 9.88, h=1.0, every=1.3); rail_(M, [(-1.8, -17.4), (-1.8, -14.8)], 9.88, h=1.0, every=1.3); [eye(M, s*1.86, 9.0, -16.0, s*pi/2, .14) for s in S_]
    # the stage: square before, a round bay for a searchlight at each after corner
    hf = [(0, -14.1), (3.95, -14.1), (3.95, -16.2)]+[(4.35+1.5*math.sin(a), -17.5+1.5*math.cos(a)) for a in [lerp(.45, 2.9, i/12) for i in range(13)]]+[(3.3, -18.9), (2.75, -18.3)]; f = [(-x, z) for x, z in hf[::-1]]+hf[1:]; M.prism(f, MF-.14, MF-.05, 'grey'); cap_(M, f, MF); M.wall(f, MF-.1, 15.15, .06); M.tube([(x, 15.15, z) for x, z in f], .05, 6, 'grey')
    for s in S_:
        for a, b in (((s*3.7, MF-.12, -14.4), (s*.45, 11.9, MZ)), ((s*4.6, MF-.12, -18.6), (s*3.9, 12.2, -17.9)), ((s*5.3, MF-.12, -17.2), (s*3.7, 12.2, -17.6))): M.beam(a, b, .12, .1, 'grey')
        M.beam((s*3.8, MF-.14, -15.6), (-s*3.8, MF-.14, -15.6), .16, .14, 'grey') if s > 0 else None
        x, z, r = MTUB; cup(M, s*x, 16.2, z, r, 17.25, .5); drum(M, s*x, z, [(.3, MF), (.3, 15.8)], 20); [line_(M, (s*x+.9*math.sin(a), MF, z+.9*math.cos(a)), (s*x+.7*math.sin(a), 16.05, z+.7*math.cos(a)), .05) for a in (1.0, 2.4, 3.9, 5.4)]
        M.box(.6, .55, .5, s*3.2, MF+.28, -14.6, .04, 'grey'); M.box(.5, .5, .7, s*4.8, MF+.25, -16.4, .04, 'grey') if False else None
    # its top: the round railed stage, the yard across, the arms of the dipole's spreaders, the gaff, the topmast
    M.lathe([(.36, 24.75), (1.05, 25.1), (1.2, 25.12), (1.2, 25.2), (0, 25.2)], 0, 0, MZ, 'y', 32, 'grey'); c = circ(0, MZ, 1.17, 20); rail_(M, c+c[:1], 25.2, h=1.25, every=.9)
    for s in S_:
        a, e = Vector((s*.3, 25.1, MZ)), Vector((s*5.8, 25.15, MZ)); M.tube([tuple(a), tuple(e)], .09, 7, 'grey'); M.tube([(s*.3, 24.55, MZ), tuple(a.lerp(e, .8))], .05, 5, 'grey'); [M.rod(tuple(a.lerp(e, t)), (s*lerp(.3, 4.7, t+.1), lerp(24.55, 25.13, t+.1), MZ), .03, 4, 'grey') for t in (0, .17, .34, .51, .68)]
        for dz in (2.6, -3.5): M.tube([(s*.3, 25.0, MZ+(.3 if dz > 0 else -.3)), (s*2.1, 25.05, MZ+dz)], .055, 6, 'grey')
        M.lathe([(.12, 25.2), (.12, 25.5), (.2, 25.54), (.2, 25.8), (0, 25.86)], s*3.9, 0, MZ, 'y', 14, 'grey')
        for y, h, x in ((36.65, .06, 3.2), (40.7, .05, 1.55)): M.tube([(0, y, MZ-.45), (s*x, y+.02, MZ-.45)], h, 6, 'grey')
    for dz in (2.6, -3.5): M.tube([(-2.1, 25.05, MZ+dz), (2.1, 25.05, MZ+dz)], .03, 4, 'grey')
    M.tube([(0, 24.6, MZ-.5), (0, 32.5, MZ-.5), (0, 40.0, MZ-.55)], .2, 14, 'black'); M.tube([(0, 40.0, MZ-.55), (0, 44.7, MZ-.55)], .1, 10, 'black'); M.lathe([(.16, 44.7), (.16, 44.78), (0, 44.84)], 0, 0, MZ-.55, 'y', 12, 'grey'); M.tube([(0, 25.3, MZ-.8), (0, 28.6, -19.8)], .07, 7, 'grey')
    for y in (22.9, 23.7): M.push(T(0, y, MZ+.75)); M.cyl(.32, .2, 0, 0, 0, 'x', 20, .03, 'grey'); M.beam((0, 0, 0), (0, .2, -.5), .12, .1, 'grey'); M.pop()
    # the boom over her boats, its heel fitting, the purchase, the winches at its foot
    a, b = (0, 10.75, MZ+.75), (.9, 11.45, 2.7); M.tube([a, b], .17, 14, 'grey'); M.box(.5, .9, .6, 0, 10.7, MZ+.55, .05, 'grey'); M.push(T(*b)); M.box(.3, .9, .25, 0, 0, 0, .04, 'grey'); M.box(.45, .2, .3, 0, .55, 0, .03, 'grey'); M.pop(); [M.rod((b[0]+e, b[1]+.5, b[2]), (e*.5, 22.9, MZ+.8), .018, 4, 'rail') for e in (-.12, .12)]
    for s in S_: y = roof(-14); M.box(1.3, .2, 1.7, s*2.9, y+.1, -14.3, .03, 'grey'); M.cyl(.36, 1.0, s*2.9, y+.62, -14.3, 'x', 20, .03, 'grey'); [M.cyl(.52, .1, s*2.9+e*.55, y+.62, -14.3, 'x', 22, .02, 'grey') for e in (-1, 1)]; M.box(.5, .6, .5, s*2.9, y+.45, -13.5, .05, 'grey')


# ---- abaft her after funnel: the 37 mm in their long canvas-banded screens, the searchlights, the after director, the wheel stage ---------------------------------------------------
T37 = ((5.6, -21.7), (5.7, -29.7))
def after(out):
    A = P('After_Stand'); A.crease = 30; out.append(A)
    for s in S_:
        y = 7.92; r = 1.72; W = lambda a0, a1, z: [(s*(5.65+r*math.sin(a)), z+r*math.cos(a)) for a in [lerp(a0, a1, i/18) for i in range(19)]]
        q = W(-.3, 2.35, -21.7)+[(s*6.35, -23.6), (s*6.1, -27.2)]+W(.5, 2.35, -29.7)[0:]+[(s*6.0, -31.9), (s*5.35, -33.9)]
        flo = W(-.3, 2.35, -21.7)+[(s*6.35, -23.6), (s*6.1, -27.2)]+W(.5, 2.35, -29.7)+[(s*6.0, -31.9), (s*5.35, -33.9), (s*4.9, -33.9), (s*4.9, -20.2)]; A.prism(flo, y-.14, y+.02, 'grey'); cap_(A, flo, y+.03); A.wall(q, y-.1, 8.95, .06, 'grey'); A.tube([(x, 8.95, z) for x, z in q], .045, 6, 'grey'); A.tube([(x, y+.0, z) for x, z in q], .035, 6, 'grey')
        drum(A, s*5.35, -29.9, [(1.25, MD(5.4, -30)-.05), (1.16, MD(5.4, -30)+.1), (1.16, y-.1)], 40); drum(A, s*6.5, -21.9, [(.42, MD(6.4, -22)-.05), (.42, y-.1)], 24)
        # the searchlights' pair of stages joined by the walk round the funnel's back, on posts, the ladder up
        x, z, yy = 2.88, -25.0, 10.64; drum(A, s*x, z, [(1.32, yy-.14), (1.32, yy), (0, yy)], 40); cap_(A, circ(s*x, z, 1.28, 40), yy+.02); c = circ(s*x, z, 1.27, 30, *((.9, 5.3) if s < 0 else (1.0, 5.4))); rail_(A, c, yy+.02, h=1.0, every=1.0); [line_(A, (s*x+1.1*math.sin(a), yy-.1, z+1.1*math.cos(a)), (s*x+1.1*math.sin(a), roof(z)-.03, z+1.1*math.cos(a)), .055) for a in (.8, 2.4, 4.1, 5.6)]; drum(A, s*x, z, [(.32, yy), (.3, yy+.55)], 20)
        # the boat's davits
        for z in (-27.8, -35.6): x = L.edge(z)-.05; v = MD(x, z)-.3; c = [(x, v, z), (x+.06, v+1.5, z), (x-.05, v+3.0, z), (x-.7, v+4.1, z), (x-1.6, v+4.55, z)]; A.tube([(s*a, b, e) for a, b, e in catm3(c)], .13, 12, 'grey'); A.lathe([(.24, v-.1), (.24, v+.35), (.15, v+.4)], s*x, 0, z, 'y', 16, 'grey'); A.rod((s*(x-1.6), v+4.5, z), (s*(x-1.6), v+2.6, z), .025, 5, 'rail'); A.box(.2, .35, .2, s*(x-1.6), v+3.9, z, .04, 'grey')
    A.prism([(1.9, -25.9), (1.9, -24.9), (-1.9, -24.9), (-1.9, -25.9)], 10.5, 10.64, 'grey'); rail_(A, [(1.9, -25.85), (-1.9, -25.85)], 10.66, h=1.0, every=1.1); A.stairs((2.9, roof(-28)+.0, -28.4), (2.9, 10.62, -26.3), .65)
    # the kingpost with its two-pronged head
    y = roof(-28.4); drum(A, .65, -28.45, [(.4, y-.03), (.33, y+.15), (.24, 11.4), (.36, 11.55), (.36, 11.75), (0, 11.78)], 24); [A.rod((.65+e, 11.7, -28.45), (.65+e*1.1, 12.3, -28.45), .05, 6, 'grey') for e in (-.2, .2)]
    lattice(A, 0, -32.1, 1.05, 1.0, roof(-32)-.03, 12.0)
    drum(A, 0, -32.1, [(1.0, 11.9), (1.56, 12.02), (1.56, 12.1), (0, 12.1)], 44); c = circ(0, -32.1, 1.52, 30); rail_(A, c+c[:1], 12.1, h=1.0, every=1.0)
    drum(A, 0, -32.1, [(1.18, 12.1), (1.18, 12.95), (1.24, 13.0), (1.24, 13.08), (1.21, 13.12), (1.21, 14.42), (1.14, 14.5), (0, 14.62)], 48); [A.lathe([(.28, 14.5), (.28, 14.82), (0, 14.85)], x, 0, z, 'y', 18, 'grey') for x, z in ((.5, -32.6), (-.45, -31.6))]
    for a in (pi/2, -pi/2): A.push(T(0, 13.75, -32.1) @ RY(a)); A.lathe([(.3, 1.1), (.3, 1.72), (.24, 1.75), (.22, 1.66), (0, 1.66)], 0, 0, 0, 'z', 20, 'grey'); A.pop()
    for a in (.5, 2.6, -2.6): A.push(T(0, 13.75, -32.1) @ RY(a)); A.box(.5, .28, .05, 0, 0, 1.19, .01, 'black'); A.pop()
    # the look-out's cup abaft it, the stage with the hand wheel
    lattice(A, 0, -35.4, .95, .95, roof(-35)-.03, 10.0); cup(A, 0, 10.0, -35.0, 1.28, 11.3, .5); lattice(A, 0, -37.75, .85, .8, roof(-38)-.03, 9.85); drum(A, 0, -37.6, [(1.0, 9.8), (1.52, 9.86), (1.52, 9.98), (0, 9.98)], 40); c = circ(0, -37.6, 1.48, 30, .9, 5.4); rail_(A, c, 9.98, h=1.05, every=1.0); A.wall(c[2:-2], 10.1, 10.85, .05, 'canvas')
    A.lathe([(.16, 9.98), (.12, 10.9), (.2, 11.0), (.2, 11.2), (0, 11.25)], 0, 0, -38.1, 'y', 16, 'wood'); A.push(T(0, 10.95, -37.3)); A.ring(.52, .045, 0, 0, 0, 'x', 28, 6, 'wood'); [A.rod((0, .5*math.cos(t), .5*math.sin(t)), (0, -.5*math.cos(t), -.5*math.sin(t)), .02, 4, 'wood') for t in (0, pi/3, 2*pi/3)]; A.pop(); A.tube([(0, 9.98, -37.1), (0, 10.95, -37.25)], .09, 8, 'grey')
def catm3(c, n=5):
    o = []
    for i in range(len(c)-1):
        p0, p1, p2, p3 = c[max(0, i-1)], c[i], c[i+1], c[min(len(c)-1, i+2)]
        for k in range(n): t = k/n; o.append(tuple(.5*(2*p1[j]+(p2[j]-p0[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(3*p1[j]-p0[j]-3*p2[j]+p3[j])*t**3) for j in range(3)))
    return o+[c[-1]]
def lattice(A, x, z, r0, r1, y0, y1):
    f = lambda k, t: (x+(1 if k in (0, 1) else -1)*lerp(r0, r1, t), lerp(y0, y1, t), z+(1 if k in (0, 3) else -1)*lerp(r0, r1, t))
    for k in range(4):
        A.beam(f(k, 0), f(k, 1), .13, .13, 'grey')
        for a, b in ((0, .5), (.5, 1)): A.beam(f(k, a), f((k+1) % 4, b), .07, .05, 'grey'); A.beam(f(k, b), f((k+1) % 4, a), .07, .05, 'grey')
        for t in (.5, .98): A.beam(f(k, t), f((k+1) % 4, t), .08, .06, 'grey')


# ---- her boats, the stands of her 100 mm --------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); B.crease = 32; out.append(B); cr = lambda x, z, y, w=1.6: (B.box(w, .16, .22, x, y-.12, z, .02, 'grey'), [B.beam((x+e*w*.42, y-.1, z), (x+e*w*.3, roof(z)-.02, z), .1, .1, 'grey') for e in (-1, 1)])
    for s in S_:
        launch_(B, s*5.15, 8.75, .7, 12.4, 3.0, 1.75)
        # the lattice frame that carries her over the deck, its posts
        for y in (8.05, 8.7): B.beam((s*5.9, y, 4.2), (s*5.9, y, -4.2), .11, .1, 'grey')
        for i in range(6): a, c = lerp(4.2, -4.2, i/6), lerp(4.2, -4.2, (i+1)/6); B.beam((s*5.9, 8.05 if i % 2 else 8.7, a), (s*5.9, 8.7 if i % 2 else 8.05, c), .08, .07, 'grey')
        for z in (4.2, 0, -4.2): B.beam((s*5.9, MD(5.9, z)-.03, z), (s*5.9, 8.1, z), .2, .2, 'grey'); B.beam((s*3.4, 8.0, z), (s*6.0, 8.0, z), .14, .14, 'grey'); [B.beam((s*(5.15+e), 8.05, z), (s*(5.15+e*.9), 9.3, z), .1, .14, 'grey') for e in (-1.0, 1.0)]
        # the turntable under her torpedo tubes
        x, z = 8.35, -5.0; y = MD(x, z); drum(B, s*x, z, [(1.35, y-.08), (1.35, y+.18), (1.2, y+.3), (0, y+.3)], 44)
    for x, z, l, y in ((1.75, 2.2, 10.6, 8.75), (-.55, 2.4, 10.6, 8.75)): ob_(B, x, y, z, l, 2.1, .95, 0, mat='grey', oars=False); [cr(x, z+e, y+.06, 1.2) for e in (-2.6, 2.6)]
    for s in S_: dinghy(B, s*2.2, 8.7, -7.6, 8.4, 2.1, 1.2); [cr(s*2.2, -7.6+e, 8.8, 1.2) for e in (-2.2, 2.2)]
    for s in S_: x, z = 8.15, -31.7; y = MD(x, z)+.75; ob_(B, s*x, y, z, 9.2, 2.2, .95, 0, mat='grey'); [B.beam((s*x+e*.7, y+.1, z+k), (s*x+e*.55, MD(x, z)-.03, z+k), .1, .1, 'grey') for e in (-1, 1) for k in (-2.4, 2.4)]
def launch_(B, x, y, z, l, w, h):
    "one of her two long cabin launches: a rounded hood forward with the helmsman's screen on it, the long white house with its five brass scuttles a side, the well aft"
    with B.at(T(x, y, z)):
        R, hw, hy = hull_(B, 0, 0, 0, l, w, h, 0, 'grey', full=1.0); n = len(R); B.add([(s*r[-1][0]*.98, r[-1][1]-.05, r[-1][2]) for r in R for s in S_], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)], 'wood')
        z0, z1, k = -.34*l, .17*l, .98; q = [(k, z0), (k, z1), (-k, z1), (-k, z0)]; B.box(2*k+.1, .35, z1-z0+1.2, 0, h+.1, (z0+z1)/2+.2, .04, 'wood'); B.box(2*k, 1.25, z1-z0, 0, h+.62, (z0+z1)/2, .06, 'white'); B.box(2*k+.12, .07, z1-z0+.12, 0, h+1.26, (z0+z1)/2, .03, 'white')
        for s in S_: [eye(B, s*(k+.01), h+.72, lerp(z0, z1, (i+.5)/5), s*pi/2, .2) for i in range(5)]; B.tube([(s*(k-.1), h+1.5, z0+.2), (s*(k-.1), h+1.5, z1-.2)], .02, 4, 'brass')
        f = lambda e, zz, t: [(e*math.cos(a), h-.1+t*math.sin(a), zz) for a in [pi*i/12 for i in range(13)]]; B.loft([f(.95, .215*l, .95), f(.9, .25*l, .9), f(.68, .29*l, .62), f(.2, .325*l, .15)], 'grey', caps=True); B.prism([(.55, .222*l), (.0, .245*l), (-.55, .222*l), (-.55, .212*l), (.55, .212*l)], h+.8, h+1.55, 'glass')
        for zz in (z0+1.2, z1-1.4): B.lathe([(.13, h+1.28), (.13, h+1.5), (.2, h+1.6), (0, h+1.66)], .35, 0, zz, 'y', 12, 'brass')
def dinghy(B, x, y, z, l, w, h):
    "a harbour launch with a brown cabin under an awning"
    with B.at(T(x, y, z)):
        R, hw, hy = hull_(B, 0, 0, 0, l, w, h, 0, 'grey', full=1.0); n = len(R); B.add([(s*r[-1][0]*.98, r[-1][1]-.05, r[-1][2]) for r in R for s in S_], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)], 'wood')
        B.box(1.5, .75, .42*l, 0, h+.3, .1*l, .05, 'wood'); [eye(B, s*.76, h+.35, (.1+e)*l, s*pi/2, .15) for s in S_ for e in (-.08, .08)]; B.prism([(.7, .32*l), (-.7, .32*l), (-.7, .305*l), (.7, .305*l)], h, h+1.1, 'glass'); B.box(1.5, .06, .36*l, 0, h+1.12, .06*l, .03, 'canvas'); [B.rod((s*.7, h, (.06+e)*l), (s*.7, h+1.1, (.06+e)*l), .025, 5, 'brass') for s in S_ for e in (-.17, .17)]
def stands(out):
    G = P('Gun_Seats'); G.crease = 30; out.append(G)
    for s in S_:
        # the forward pair on their drums, an eight-sided railed stage round each, the steps down aft
        x, z, y = 6.25, 25.3, 8.05; drum(G, s*5.95, z, [(1.35, MD(6, z)-.08), (1.35, MD(6, z)+.08), (1.22, MD(6, z)+.14), (1.22, y-.14)], 40); o = mir(s, [(3.45, 23.0), (3.45, 27.4), (4.7, 28.9), (5.6, 29.0), (7.5, 27.9), (8.3, 27.0), (8.3, 24.0), (7.2, 22.7), (5.0, 22.4)]); G.prism(o, y-.16, y-.04, 'grey'); cap_(G, o, y); rail_(G, mir(s, [(4.7, 28.85), (5.6, 28.95), (7.45, 27.85), (8.25, 26.95), (8.25, 24.05), (7.15, 22.75), (6.2, 22.55)]), y, h=1.0, every=1.3)
        G.stairs((s*5.5, MD(5.5, 20.4), 20.3), (s*5.5, y, 22.5), .75)
        # the two abaft stand at her deck's edge, a shallow sponson out over her side under each, its screen of lashed hammocks
        for zc in (9.0, -19.3):
            e = L.edge(zc); y = MD(8.8, zc); q = mir(s, [(e-1.0, zc+2.75), (e-.05, zc+2.75), (10.75, zc+1.55), (10.75, zc-1.55), (e-.05, zc-2.75), (e-1.0, zc-2.75)]); G.prism(q, y-.12, y+.03, 'grey'); G.prism(q, y+.03, y+.04, 'deck'); G.loft([[(a if abs(a) < e-.5 else s*(L.half(b, y-1.1)-.1 if abs(a) > 10 else L.half(b, y-.9)-.05), y-1.1 if abs(a) > 10 else y-.8, b) for a, b in q], [(a, y-.1, b) for a, b in q]], 'grey', caps=True)
            k = mir(s, [(e-.05, zc+2.7), (10.7, zc+1.5), (10.7, zc-1.5), (e-.05, zc-2.7)]); rail_(G, k, y+.04, h=1.0, every=1.3)
def rigging(out):
    R = P('Rigging'); out.append(R); w = lambda a, b, r=.016: R.rod(a, b, r, 4, 'rail')
    for s in S_:
        w((s*3.2, 36.65, MZ-.45), (s*9.0, 22.0, 25.1)); w((s*2.2, 36.65, MZ-.45), (s*7.6, 22.05, 25.05)); w((s*5.7, 25.1, MZ), (s*4.9, 15.2, 30.0)); w((s*5.8, 25.1, MZ), (s*4.6, 15.15, -14.6)); w((s*1.9, 40.7, MZ-.45) if False else (s*1.5, 40.7, MZ-.45), (s*5.7, 25.2, MZ))
        for x in (8.9, 8.3, 7.7, 7.1): w((s*x, 22.0, 25.1), (s*(4.3+.12*(x-7)), 12.65, 30.3))
        for dz in (2.6, -3.5): w((s*2.1, 25.05, MZ+dz), (0, 36.6, MZ-.45))
    w((0, 44.0, MZ-.55), (0, 28.9, DZ-1.0)); w((0, 28.6, -19.8), (0, 36.6, MZ-.5)); w((0, 28.6, -19.8), (2.1, 25.05, MZ-3.5)); w((0, 28.6, -19.8), (-2.1, 25.05, MZ-3.5)); w((0, 30, MZ-.5), (0, 7.5, 96.5)) if False else None
