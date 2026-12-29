"""Steel Currents: Naval Battles. What stands abaft and about the Nagato's pagoda, as in 1944: the house under it with the
fore 12.7 cm guns' deck and their directors' columns; her one trunked funnel; the light guns' platform round its fore side and
the searchlights' wings over it; the after tower; the mainmast. Off the same photographs as nagato_bridge.py. Every wall is
flat plate, folded where hers was folded and rolled only where hers was rolled (the funnel, the drums, the masts)."""
from ijn import *
from decks import *
from fine import *
from bearn import run_
import takao_bridge as tb
import fine as fn
import nagato_bridge as nb, mutsu_bridge as mb
import kitship as kit_
from nagato_bridge import rnd, wall, shut_aft, knees, girder, bowl, hatchway, stair, deckp, on, ray, S_, HA, HR
from nagato_lines import L as L_
from usn_cruiser import pole
from usn_cruiser import raft_flat

FC = lambda z: L_.upper_y(z)
AM, D2, LP, SLY, A1, A2 = 8.2, 9.0, 14.3, 18.6, 14.4, 18.7
FZ, FW, FL, FT_ = 2.6, 2.45, 3.3, 26.0


def vent(B, o, s, t, y, w=.9, h=.8): B.push(on(o, s, t, y, .01)); louvre(B, w, h); B.pop()


# ---- the house under the tower -------------------------------------------------------------------------------------------------------------------
S1 = [(5.2, 15.4), (6.3, 16.5), (6.3, 21.2), (7.3, 23.0), (7.3, 35.0), (5.2, 38.0), (2.95, 38.6)]       # flush with the deck over it forward, her stem standing out ahead of it
HD = [(5.3, 15.1), (6.62, 16.35), (6.62, 21.4), (8.9, 22.6), (11.3, 24.4), (12.0, 26.0), (12.0, 28.8), (11.3, 30.6), (9.0, 33.0), (7.36, 33.9)]
S2 = rnd([(3.4, 23.6), (5.5, 23.9), (6.05, 25.2), (5.95, 27.3), (6.2, 29.2), (7.0, 30.9), (7.3, 32.4)], 1)+[(7.3, 35.0), (5.2, 38.0), (2.95, 38.6)]     # drawn in round the 12.7 cm guns


def teak(B, o, y, th=.1):
    """A planked deck on its plate, the waterway bar round it."""
    f = mirror(o); B.prism(f, y-th, y-.002, 'grey', top=False); B.prism(f, y-.002, y, 'wood', bottom=False); q = [(x, y-th*.5, z) for x, z in f]; B.tube(q, th*.55, 6, 'grey', closed=True)
    B.tube([(x, y+.01, z) for x, z in outset(f, -.14, True)], 1, mat='grey', sq=(.09, .03), closed=True) if False else None


def tank(B, x, y, z, L=1.7, r=.42, yaw=0.0):
    """A fresh water tank lying on its two cradles: dished ends, straps, a filler, a cock."""
    with B.at(T(x, y, z) @ RY(yaw)):
        B.lathe([(0, -L/2-.12), (r*.6, -L/2-.08), (r*.94, -L/2), (r, -L/2+.06), (r, L/2-.06), (r*.94, L/2), (r*.6, L/2+.08), (0, L/2+.12)], 0, r+.22, 0, 'x', 26, 'grey')
        for q in (-.52, .52): B.ring(r+.008, .018, q, r+.22, 0, 'x', 26, 5, 'grey'); B.front([(-.42, 0), (.42, 0), (.42, .1), (.34, .34), (.2, .24), (-.2, .24), (-.34, .34), (-.42, .1)], .09, 0, mat='grey') if False else B.side([(-r, 0), (r, 0), (r*.95, .36), (r*.6, .25), (-r*.6, .25), (-r*.95, .36)], .1, q, mat='grey')
        B.lathe([(.09, 0), (.09, .1), (.13, .12), (.13, .17), (0, .18)], 0, 2*r+.2, 0, 'y', 14, 'grey'); B.tube([(L/2-.3, .24, r*.6), (L/2-.3, .24, r+.14), (L/2-.3, .12, r+.14)], .025, 6, 'brass')


def ringbuoy(A, x, y, z, yaw):
    """A lifebuoy on its hook: canvas, four red bands, the line round it."""
    with A.at(T(x, y, z) @ RY(yaw)):
        [A.tube([(.3*math.cos(a), .3*math.sin(a), .08) for a in [lerp(q*pi/2+.12, q*pi/2+pi/2-.12, i/5) for i in range(6)]], .066, 8, 'canvas') for q in range(4)]; [A.tube([(.3*math.cos(a), .3*math.sin(a), .08) for a in (q*pi/2-.13, q*pi/2, q*pi/2+.13)], .07, 8, 'red') for q in range(4)]; A.box(.06, .1, .1, 0, .3, .03, .01, 'grey')


def bridge_house(out, HAG):
    B = P('Bridge_House'); B.crease = 34; out.append(B); gx, _, gz = HAG[0]; MID = 30.0; V = (10.45, 12.05)
    wall(B, S1, D2-.05, HA-.05, ports_=[(t, v) for v in V for t in (2.8, 4.8, 9.6, 11.8, 13.7, 15.6, 17.4, 21.4, 23.0, 25.2)], doors_=(3.8, 10.7, 19.3), laps=(D2+.75, 11.2), every=1.35); shut_aft(B, S1, D2-.05, HA-.05, (-4.2, 4.2), 0.0)
    for s in (1, -1): vent(B, S1, s, 7.3, 10.6, .8, .7)
    # the 12.7 cm guns' deck, planked; right aft it is the roof of the house; their overhang plated in under it on webs
    teak(B, HD, HA); inn = mirror(S1)
    for s in (1, -1):
        q = S_(HD[2:], s); bowl(B, q, HA, inn, 1.75, 27.6, ribs=1.3); knees(B, S_(HD[:3], s), HA, inn, .9, .3, MID); screen(B, S_(HD[3:], s), HA-.1, HA+1.0, .95, deflect=False)
        lines_on(B, S_([(x-.08, z) for x, z in HD[:4]], s), HA, every=1.4)
        B.lathe([(2.35, 0), (2.35, .02), (0, .02)], s*gx, HA-.012, gz, 'y', 56, 'deck'); B.lathe([(1.8, 0), (1.8, .06), (1.62, .1), (0, .1)], s*gx, HA-.06, gz, 'y', 48, 'grey'); B.bolts(28, 1.7, s*gx, HA+.0, gz, r=.02)
        for x, z, a in ((6.4, 24.35, 1.3), (7.55, 31.0, 1.4)): B.locker(s*x, HA, z, .95, .85, .5, s*a, 'grey')
        for x, z, a in ((9.6, 31.4, 2.6), (9.9, 23.95, .6), (11.3, 29.6, 4.5), (11.3, 25.0, 5.2)): B.locker(s*x, HA, z, .85, .8, .5, s*a, 'grey')
        # the directors' columns: riveted drums at her side abaft the guns, a bridge across to each from the deck
        x, z = 9.75, 20.0; B.lathe([(1.12, 0), (1.12, .1), (.98, .18), (.98, 3.5)], s*x, D2-.02, z, 'y', 44, 'grey'); [B.ring(.99, .022, s*x, v, z, 'y', 44, 5, 'grey') for v in (D2+1.5, D2+2.8)]; cupola(B, s*x, 13.75, z, s*pi/2, True, 1.5, 3 if s > 0 else 4)
        B.lathe([(.98, 12.2), (1.3, 12.3), (1.3, 12.36)], s*x, 0, z, 'y', 44, 'grey')
        for k in range(10): B.push(T(s*x, 0, z) @ RY(2*pi*(k+.5)/10)); strap(B, .09, 2.9, 0, D2+1.75, .972, .022); B.pop()
        B.push(T(s*x, D2+.12, z) @ RY(s*2.4)); B.door(0, 0, .97, 'z+', .62, 1.55); B.pop(); B.prism(S_([(6.55, 20.6), (6.55, 19.4), (8.85, 19.6), (8.85, 20.4)], s), HA-.09, HA-.03, 'grey')
        # what stands on the planking abaft: water tanks in pairs on their racks, chests, a hatch, ventilators
        for v in (0, .98): tank(B, s*4.7, HA+v, 17.6, 1.7, .42, .0)
        for a, b in ((-.92, -.44), (.92, -.44), (-.92, .44), (.92, .44)): B.beam((s*4.7+a, HA, 17.6+b), (s*4.7+a, HA+1.32, 17.6+b), .06, .06, 'grey')
        for a in (-.92, .92): B.beam((s*4.7+a, HA+.96, 17.16), (s*4.7+a, HA+.96, 18.04), .06, .07, 'grey')
        for e in (-.44, .44): B.beam((s*4.7-.92, HA+.96, 17.6+e), (s*4.7+.92, HA+.96, 17.6+e), .06, .07, 'grey')
        B.box(1.5, 1.1, 1.2, s*4.7, HA+.57, 19.7, .05, 'grey'); B.box(1.6, .06, 1.3, s*4.7, HA+1.14, 19.7, .02, 'grey'); [B.cube(.05, .9, .03, s*4.7+e, HA+.55, 20.32, 'grey') for e in (-.5, 0, .5)]; B.locker(s*1.7, HA, 16.0, 1.5, .7, .6, pi, 'wood'); mushroom(B, s*1.8, HA, 18.4, .42, 1.0); cowl(B, s*3.0, HA, 19.0, pi, .32, 1.7); hosereel(B, s*3.0, HA, 20.6, 0, .36, .55)
        phone(B, s*5.98, HA+1.2, 26.4, s*pi/2); extinguisher(B, s*6.0, HA+.8, 27.9, s*pi/2)
    lines_on(B, [(-5.2, 15.16), (-3.9, 15.16)], HA, every=1.3); lines_on(B, [(-3.0, 15.16), (3.0, 15.16)], HA, every=1.5); lines_on(B, [(3.9, 15.16), (5.2, 15.16)], HA, every=1.3)
    # the shelter deck's house: its side runs flush up from the house below into one bulwark that bends in round the guns and out again, planked inside
    wall(B, S2, HA-.06, HR-.1, ports_=[(t, HA+1.15) for t in (.9, 6.9, 11.4, 13.0, 14.6, 16.1, 18.4)], doors_=(4.8,), laps=(HA+.6,), every=1.25); shut_aft(B, S2, HA-.06, HR-.1, (-2.7, 2.7), 0.0)
    o = [(x+.05, z+(.05 if z > 38 else -.05 if z < 24 else 0)) for x, z in S2]; teak(B, o, HR)
    for s in (1, -1):
        w = S_([(x+.03, z) for x, z in S2 if z > 23.8], s); screen(B, w, HR-.1, HR+1.0, .85); lines_on(B, S_([(3.36, 23.62), (5.3, 23.92)], s), HR, every=1.0)
        windscreen(B, S_([(x+.03, z) for x, z in S2 if z > 34.9], s), HR+1.0, .16, .26, .8)
        ladderway(B, s*3.45, 14.05, 10.95, 15.35, HA, .6); ladderway(B, s*2.35, 22.1, HA, 23.65, HR, .6)
        x, _, z = SHG; B.lathe([(.92, 0), (.92, .04), (.66, .055), (0, .055)], s*x, HR-.015, z, 'y', 30, 'grey'); rf15(B, s*5.0, HR, 37.4, s*.6); glasses(B, s*3.6, HR, 37.9, s*.3); B.locker(s*6.55, HR, 32.6, .9, .8, .45, s*pi/2, 'grey'); B.locker(s*5.3, HR, 27.4, .9, .8, .45, s*pi/2, 'grey'); B.locker(s*4.7, HR, 24.5, .8, .7, .42, 0, 'grey'); mushroom(B, s*5.4, HR, 29.6, .32, .8); voicepipes(B, s*6.3, HR, 34.2, s*1.2, 3, 1.1)
    lines_on(B, [(-1.9, 23.62), (1.9, 23.62)], HR, every=1.2)


SHG = (5.35, HR, 35.0)                                                                  # the pair of 25 mm on it each side


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------------------
N = 48
def fov(k, v, e=0.0): return [(x*k+e*x/FW, v, FZ+q*k+e*q/FL) for x, q in oval(FW, FL, N, .34)]


def funnel(out):
    A = P('Funnel'); A.crease = 36; out.append(A); ring = lambda hw, z0, z1, v: [(x, v, (z0+z1)/2+q) for x, q in oval(hw, (z1-z0)/2, N, .3)]; base = oval(FW, FL, N, .34)
    # the casing over her uptakes: a long low trunk that climbs forward into the funnel's foot, its strakes, its louvres
    C = ((3.35, -7.4, 7.3, AM-.02), (3.35, -7.3, 7.3, AM+.5), (3.2, -6.4, 7.2, 9.5), (2.9, -3.2, 6.6, 11.3), (2.55, -.95, 6.0, 12.7)); A.loft([ring(*c) for c in C]+[fov(1.0, 13.2), fov(1.0, 21.6)], 'grey', caps=False)
    for a, b in zip(C[1:], C[2:]): [A.tube([ring(*a)[i], ring(*b)[i]], .022, 4, 'grey') for i in range(1, N, 4)]
    for hw, a, b, v in ((3.37, -7.42, 7.32, AM+.1), (3.22, -6.42, 7.22, 9.5), (2.92, -3.22, 6.62, 11.3), (2.57, -.97, 6.02, 12.7)): A.tube(ring(hw, a, b, v), .035, 5, 'grey', closed=True)
    # the pipe: its strakes' laps, two bands, the doubling at its foot, its black head with the rolled lip, the grid and the plates down its mouth
    for v in (14.6, 16.2, 17.8, 19.4, 21.0): A.tube(fov(1.0, v, .006), .02, 4, 'grey', closed=True)
    for v in (13.3, 21.6): A.loft([fov(1.0, v-.13, .0), fov(1.0, v-.12, .04), fov(1.0, v+.12, .04), fov(1.0, v+.13, .0)], 'grey' if v < 20 else 'black', caps=False)
    A.loft([fov(1.0, 21.7), fov(1.0, 21.72, .03), fov(1.0, FT_-.55, .03), fov(1.0, FT_-.5, .07), fov(1.0, FT_-.28, .07), fov(1.0, FT_-.2, .13), fov(1.0, FT_, .13), fov(1.0, FT_, -.05), fov(1.0, FT_-.12, -.09), fov(1.0, 20.9, -.13)], 'black', caps=False); A.prism([(p[0], p[2]) for p in fov(1.0, 0, -.1)], 20.9, 20.95, 'black')
    for v in (22.9, 24.3): A.tube(fov(1.0, v, .04), .024, 5, 'black', closed=True)
    n_ = lambda i: Vector((base[i][0]/FW**1.6, 0, base[i][1]/FL**1.6)).normalized()
    for i in range(0, N, 3): x, q = base[i]; d = n_(i); A.push(T(x, 0, FZ+q) @ RY(math.atan2(d.x, d.z))); strap(A, .1, 7.9, 0, 17.35, -.004, .02); [stud(A, e*.032, 13.6+.36*k, .014, .013, .012) for k in range(22) for e in (-1, 1)]; A.pop()
    w = lambda e, a, b: a*max(0, 1-(abs(e)/b)**2.4)**(1/2.4)*.95
    for e in run_(-2.7, 2.7, .68): A.beam((-w(e, FW, FL), FT_-.45, FZ+e), (w(e, FW, FL), FT_-.45, FZ+e), .035, .2, 'black')
    for x in (-1.65, -.83, 0, .83, 1.65): A.beam((x, FT_-.45, FZ-w(x, FL, FW)), (x, FT_-.45, FZ+w(x, FL, FW)), .035, .2, 'black')
    A.prism([(x*.94, z) for x, z in ((-FW, FZ-.03), (FW, FZ-.03), (FW, FZ+.03), (-FW, FZ+.03))], 20.95, FT_-.7, 'black')
    for t in (0, .55, 1.1, 2.04, 2.59, pi, -.55, -1.1, -2.04, -2.59): i = min(range(N), key=lambda i: abs((math.atan2(base[i][0]/FW, base[i][1]/FL)-t+pi) % (2*pi)-pi)); x, q = base[i]; A.tube([(x*lerp(1.03, 0, k)*1.0, FT_-.02+.62*math.sin(pi/2*k)**.7, FZ+q*lerp(1.03, 0, k)) for k in (0, .06, .18, .36, .62, 1)], .028, 5, 'black')
    A.tube([(x*.62, FT_+.44, FZ+q*.62) for x, q in base], .022, 4, 'black', closed=True)
    # steam pipes up its sides, lagged and flanged; the tall one that stands clear abaft it
    for t, rr, tp in ((.42, .15, 27.0), (-.42, .15, 27.0), (1.22, .1, 21.0), (-1.22, .1, 21.0), (1.62, .16, 22.6), (-1.62, .16, 22.6), (2.05, .11, 20.9), (-2.05, .11, 20.9), (2.62, .14, 26.6), (-2.62, .14, 26.6)):
        i = min(range(N), key=lambda i: abs((math.atan2(base[i][0]/FW, base[i][1]/FL)-t+pi) % (2*pi)-pi)); x, q = base[i]; d = n_(i); X, Z = x+d.x*(rr+.15), FZ+q+d.z*(rr+.15); y0 = 12.5 if abs(t) < 2.3 else 11.2; m = min(tp, 21.4)
        steam(A, [(X, y0, Z), (X, (y0+m)/2, Z), (X, m, Z)], rr, .3, 1.9, sec=10); (A.tube([(X, m, Z), (X, tp, Z)], rr, 12, 'black'), A.ring(rr+.015, .022, X, tp, Z, 'y', 12, 4, 'black')) if tp > m else A.ring(rr+.01, .02, X, tp, Z, 'y', 12, 4, 'grey'); [A.beam((x, v, FZ+q), (X, v, Z), .1, .05, 'grey') for v in run_(y0+1.2, m-.4, 2.6)]
    X, Z = 0, FZ-FL-.62; steam(A, [(X, 11.0, Z), (X, 16, Z), (X, 21.4, Z)], .24, .3, 2.2, sec=14); fn.spar(A, (X, 21.4, Z), (X, 28.4, Z), .23, .2, 14, 3, 'black'); A.lathe([(.2, 0), (.3, .06), (.3, .42), (.22, .46), (0, .46)], X, 28.3, Z, 'y', 18, 'black'); [A.beam((0, v, Z), (0, v, FZ-FL+.02), .14, .06, 'grey' if v < 21 else 'black') for v in (13.6, 16.4, 19.2, 23.0, 25.2)]
    # the walk round it on pierced knees, the caged ladder up to it and on to the lip, the sirens' shelf ahead
    v = 20.4; O = [(p[0], p[2]) for p in fov(1.0, 0, .74)]; I = [(p[0], p[2]) for p in fov(1.0, 0, .02)]; fl = [[(x, v, z) for x, z in I], [(x, v, z) for x, z in O], [(x, v-.05, z) for x, z in O], [(x, v-.05, z) for x, z in I]]; A.loft(fl, 'grey', caps=False); A.tube([(x, v-.03, z) for x, z in O], .035, 5, 'grey', closed=True); lines_on(A, [(x*.985, FZ+(z-FZ)*.985) for x, z in O]+[(O[0][0]*.985, FZ+(O[0][1]-FZ)*.985)], v, h=.95, wires=3, every=1.3)
    for i in range(1, N, 3): a, b = I[i], O[i]; knee(A, a, (lerp(a[0], b[0], .96), lerp(a[1], b[1], .96)), v-.05, .55, .035, False)
    for s in (1, -1):
        fn.cage(A, T(s*(FW-.01), 0, FZ-.75) @ RY(s*pi/2), 13.6, 20.3, .42, .16, True); fn.cage(A, T(s*(FW+.02), 0, FZ+.7) @ RY(s*pi/2), 20.6, FT_-.3, .4, .15, False)
        A.lathe([(.13, 0), (.13, .32), (.2, .58), (.21, .68), (.17, .68), (.05, .3)], s*.5, 17.6, FZ+FL+.42, 'y', 16, 'brass'); A.tube(bend([(s*.5, 16.2, FZ+FL-.05), (s*.5, 16.9, FZ+FL+.42), (s*.5, 17.6, FZ+FL+.42)], .2, 4), .045, 8, 'grey'); knee(A, (s*.5, FZ+FL-.05), (s*.5, FZ+FL+.65), 17.5, .5, .035, False)
        for z in (-4.4, -2.2, 0, 2.2, 4.4):                                                 # intakes, each laid on the casing's own curve
            c, d = ring(3.33, -7.15, 7.27, AM+.72), ring(3.245, -6.65, 7.215, AM+1.12); i = min((i for i in range(N) if s*c[i][0] > 0), key=lambda i: abs(c[i][2]-z)); j = (i+1) % N; e = (Vector(c[j])-Vector(c[i-1])).normalized(); up = (Vector(d[i])-Vector(c[i])).normalized(); n = e.cross(up).normalized(); n = -n if n.x*s < 0 else n; X = Vector((e.x, 0, e.z)).normalized(); X = -X if X.cross(n).y > 0 else X; up = n.cross(X); n = X.cross(up); o = (Vector(c[i])+Vector(d[i]))/2+n*.015
            A.push(Matrix(((X.x, up.x, n.x, o.x), (X.y, up.y, n.y, o.y), (X.z, up.z, n.z, o.z), (0, 0, 0, 1)))); louvre(A, 1.15, .7); A.pop()
        cowl(A, s*4.75, AM, -12.85, pi, .34, 2.0); mushroom(A, s*4.3, AM, 7.5, .4, 1.3)


# ---- the platforms round it ------------------------------------------------------------------------------------------------------------------------
LPO = [(2.62, -.9), (4.4, -.5), (6.4, 1.6), (9.4, 3.5), (10.5, 4.7), (10.5, 7.1), (9.4, 8.3), (6.6, 9.4), (6.4, 11.8), (5.2, 13.0), (1.8, 13.5)]


def lamps(out, LAMPS, seats):
    """The light guns' platform with its arms out to either side, the searchlights' wings over it, the control tower ahead."""
    A = P('Searchlight_Platforms'); A.crease = 34; out.append(A); f = whole(LPO); deckp(A, LPO, LP); screen(A, f, LP-.1, LP+1.08, .85)
    core = mirror([(1.6, -.9), (3.0, .4), (3.0, 9.0), (2.0, 12.0)])
    for s in (1, -1):
        knees(A, S_(LPO[1:4], s), LP, core, 1.0, .7, 4.0); knees(A, S_(LPO[6:], s), LP, core, 1.0, .7, 6.0)
        # the arms' bents: legs in pairs on their shoes, braced across, gussets at their heads, two deep girders over them
        for x, z, y0 in ((9.6, 4.4, AM), (9.6, 7.6, AM), (5.4, 12.2, 10.95), (2.4, 13.0, 10.95), (4.95, 9.0, D2), (3.62, .1, AM)):
            A.beam((s*x, y0, z), (s*x, LP-.12, z), .16, .06, 'grey'); [A.beam((s*x+e*.08, y0, z), (s*x+e*.08, LP-.12, z), .025, .18, 'grey') for e in (-1, 1)]; A.box(.44, .05, .44, s*x, y0+.025, z, .01, 'grey'); [A.bolt(s*x+a*.16, y0+.05, z+b*.16, .022) for a in (-1, 1) for b in (-1, 1)]
            for e in (-1, 1): A.side([(z+e*.09, LP-.13), (z+e*.72, LP-.13), (z+e*.09, LP-.88)] if e > 0 else [(z-.09, LP-.88), (z-.72, LP-.13), (z-.09, LP-.13)], .03, s*x, mat='grey')
        A.rod((s*9.6, AM+.3, 4.4), (s*9.6, LP-.4, 7.6), .035, 6, 'grey'); A.rod((s*9.6, AM+.3, 7.6), (s*9.6, LP-.4, 4.4), .035, 6, 'grey'); A.beam((s*9.6, 11.2, 4.4), (s*9.6, 11.2, 7.6), .08, .1, 'grey')
        for z, x0, x1 in ((4.4, 2.6, 10.3), (7.6, 2.4, 9.9), (11.6, .2, 6.3)): A.beam((s*x0, LP-.32, z), (s*x1, LP-.24, z), .04, .4, 'grey'); A.beam((s*x0, LP-.52, z), (s*x1, LP-.42, z), .16, .03, 'grey')
        for x, z in seats: A.lathe([(1.08 if x > 6 else .86, 0), (1.08 if x > 6 else .86, .04), (.8 if x > 6 else .6, .055), (0, .055)], s*x, LP-.015, z, 'y', 32, 'grey')
        for x, z, a in ((9.9, 7.2, 1.0), (7.0, 8.8, .3), (5.7, 11.7, .8), (6.7, 2.5, 2.4)): A.locker(s*x, LP, z, .85, .72, .42, s*a, 'grey')
        # the searchlights' platform: one plate each side shaped like a dog's bone, a lamp on the round of either end, drawn in between them; it stands on trussed legs off the deck below
        o = rnd([(2.62, -1.05), (4.2, -1.45), (5.3, -1.1), (5.95, -.1), (5.6, 1.0), (4.75, 1.75), (4.6, 2.7), (4.75, 3.65), (5.6, 4.4), (5.95, 5.5), (5.3, 6.5), (4.2, 6.85), (2.62, 6.45)], 2); q = S_(o, s); A.prism(q, SLY-.1, SLY-.002, 'grey', top=False); A.prism(q, SLY-.002, SLY, 'deck', bottom=False); A.tube([(a, SLY-.05, b) for a, b in q], .055, 6, 'grey'); screen(A, q, SLY-.1, SLY+.5, .7, deflect=False); lines_on(A, [(a-s*.03, b) for a, b in q], SLY+.42, h=.55, wires=2, every=.8)
        for z in (.1, 5.3): x = 4.35; A.lathe([(.8, 0), (.8, .05), (.62, .1), (0, .1)], s*x, SLY-.08, z, 'y', 34, 'grey'); LAMPS.append(('sl_jpn110', s*x, SLY+.02, z, s))
        G_ = [(4.55, .1), (4.55, 5.3), (4.2, 2.7)]; f_ = [(5.0, .5), (5.0, 4.9), (4.4, 2.7)]
        for (x, z), (u, w) in zip(G_, f_): A.beam((s*u, LP, w), (s*x, SLY-.1, z), .14, .14, 'grey'); A.box(.4, .05, .4, s*u, LP+.025, w, .01, 'grey')
        for i, j in ((0, 2), (2, 1)):
            (x0, z0), (x1, z1), (u0, w0), (u1, w1) = G_[i], G_[j], f_[i], f_[j]; pt = lambda k, t: (s*lerp((u0, u1)[k], (x0, x1)[k], t), lerp(LP, SLY-.1, t), lerp((w0, w1)[k], (z0, z1)[k], t))
            for a, b in ((.03, .5), (.5, .97)): A.rod(pt(0, a), pt(1, b), .03, 6, 'grey'); A.rod(pt(1, a), pt(0, b), .03, 6, 'grey'); A.beam(pt(0, b), pt(1, b), .07, .07, 'grey')
        for z in (-.6, .9, 2.7, 4.5, 6.0): x = 2.35*max(0, 1-(abs(z-FZ)/3.35)**2.4)**(1/2.4); knee(A, (s*(x+.02), z), (s*(4.5 if z == 2.7 else 5.3), z), SLY-.1, 1.0, .05, True, .1)
        A.locker(s*3.3, SLY, 2.7, .7, .55, .36, s*pi/2, 'grey'); A.push(T(s*2.62, 0, 3.4) @ RY(s*pi/2)); fn.cage(A, T(0, 0, 0), LP+.1, SLY+.1, .4, .16, False); A.pop()
        A.rungs(s*4.95, D2+.2, LP-.1, 8.9, 'z-', .42, .33, .12); stand_box(A, s*4.0, LP, 12.7, s*.3, 1); voicepipes(A, s*3.2, LP, 12.9, 0, 2, 1.1)
    # the control tower ahead of it: a rolled drum, its deck with the sights for the light guns
    z = 10.4; A.lathe([(1.5, 10.9), (1.5, 11.0), (1.35, 11.06), (1.35, 17.3)], 0, 0, z, 'y', 44, 'grey'); [A.ring(1.362, .022, 0, v, z, 'y', 44, 5, 'grey') for v in (12.4, 13.7, 15.0, 16.2)]; A.push(T(0, LP+.08, z) @ RY(pi*.75)); A.door(0, 0, 1.34, 'z+', .64, 1.6); A.pop()
    for i in range(10): A.push(T(0, 0, z) @ RY(2*pi*(i+.5)/10)); [strap(A, .08, 2.4, 0, v, 1.342, .02) for v in (12.8, 15.7)]; A.pop()
    for a in (-.63, 0, .63, 1.88, -1.88): A.push(T(0, 16.65, z) @ RY(a)); A.port(0, 0, 1.36, 'z+', .16); A.pop()
    o = [(1.0, z-2.0), (2.7, z-1.6), (3.0, z), (2.4, z+1.9), (1.0, z+2.6)]; deckp(A, o, 17.4); r = mirror([(.7, z-1.17), (1.35, z), (.7, z+1.17)]); knees(A, whole(o), 17.4, r, .85, .6, z); screen(A, whole(o), 17.3, 18.4, .75); lines_on(A, [(-1.0, z-1.96), (1.0, z-1.96)], 17.4, every=.9)
    for s in (1, -1): sight95(A, s*2.0, 17.4, z+.4, s*.9); big_glasses(A, s*1.0, 17.4, z+1.9, s*.2, .12); big_glasses(A, s*1.7, 17.4, z-1.1, s*2.0, .12)
    lamp60(A, 0, 17.4, z, 0); A.push(T(-1.35, 0, z)); A.rungs(0, LP+.3, 17.5, 0, 'x-', .4, .33, .12); A.pop()


# ---- her after tower -------------------------------------------------------------------------------------------------------------------------------
AZ = -19.6
T1 = [(2.3, -24.2), (3.5, -22.9), (3.5, -17.6), (2.6, -15.7), (1.2, -15.2)]             # its foot, on her forecastle deck
T2 = [(1.7, -22.9), (2.55, -21.9), (2.55, -17.9), (1.8, -16.7), (.9, -16.4)]            # its upper house
P1 = [(1.8, -25.2), (3.9, -24.7), (5.5, -22.8), (5.6, -19.2), (4.5, -16.5), (2.9, -14.8), (1.3, -14.4)]
P2 = [(1.7, -25.6), (3.6, -25.2), (5.2, -23.2), (5.2, -19.2), (4.0, -17.0), (2.4, -15.9), (1.2, -15.6)]


def after_tower(out, seat, HAG):
    """Its foot, a battered house folded out of flat plate; the light guns' deck; the upper house; the high-angle directors' deck with the after main director on its drum."""
    A = P('After_Tower'); A.crease = 34; out.append(A); f0 = FC(0)-.05; hB = 9.6; k = lambda o, e: [(x+e*(1 if x > 2 else .4), z+(e*.8 if z > -17 else -e*.8 if z < -22 else 0)) for x, z in o]
    lo, up = mirror(k(T1, .42)), mirror(T1); lo, up = kit_.breaks(lo, .07, True), kit_.breaks(up, .07, True); A.loft([[(x, f0, z) for x, z in lo], [(x, hB, z) for x, z in up]], 'grey', caps=False)      # drawn in from the deck to its first strake
    A.tube([(x, f0+.1, z) for x, z in lo], .045, 5, 'grey', closed=True); A.tube([(x, hB, z) for x, z in up], .03, 5, 'grey', closed=True)
    wall(A, T1, hB, A1-.1, ports_=[(t, v) for v in (10.6, 13.0) for t in (.85, 2.6, 4.2, 5.8, 7.8)], laps=(11.8,), every=1.2, foot=False); shut_aft(A, T1, hB, A1-.1, (-1.4, 0, 1.4)); A.wall([(-1.2, -15.2), (1.2, -15.2)], hB, A1-.1, .05)
    for s in (1, -1): [vent(A, T1, s, t, 11.8, .75, .7) for t in (3.4, 6.6)]; A.push(on(k(T1, .36), s, 4.4, f0+.17, .06) @ RX(-.17)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop()
    wall(A, T2, A1, A2-.1, ports_=[(2.6, A1+2.9), (4.4, A1+2.9), (6.0, A1+2.9), (2.0, A1+1.4)], doors_=(3.3, 5.4), laps=(A1+.95, A1+2.2)); shut_aft(A, T2, A1, A2-.1, (-.9, .9), 0.0); A.wall([(-.9, -16.4), (.9, -16.4)], A1, A2-.1, .05)
    for o, y, i, h in ((P1, A1, T1, 1.1), (P2, A2, T2, 1.1)): deckp(A, o, y); I = mirror(i); knees(A, whole(o), y, I, .95, .95, AZ); knees(A, [(-o[0][0], o[0][1]), (o[0][0], o[0][1])], y, I, .9, .8, AZ); girder(A, mirror(o), y, .62, I, AZ, .3); screen(A, mirror(o), y-.1, y+h, .8, closed=True)
    windscreen(A, [q for q in whole(P2) if q[1] > -20], A2+1.1, .18, .28, .8)
    for s in (1, -1):
        x, z = 3.3, -20.7; A.lathe([(1.5, 0), (1.5, .08), (1.32, .14)], s*x, A2, z, 'y', 44, 'grey'); cupola(A, s*x, A2+1.1, z, s*1.75, True, 1.08, 7 if s > 0 else 8)
        big_glasses(A, s*3.2, A2, -17.2, s*.9, .12); big_glasses(A, s*4.45, A2, -18.4, s*1.3, .12); big_glasses(A, s*3.0, A2, -24.8, s*2.6, .12); voicepipes(A, s*1.2, A2, -16.4, 0, 3, 1.1); A.locker(s*1.9, A2, -17.2, .7, .6, .4, pi, 'grey')
        x, _, z = seat; A.lathe([(.92, 0), (.92, .04), (.66, .055), (0, .055)], s*x, A1-.015, z, 'y', 30, 'grey'); A.locker(s*3.6, A1, -23.9, .85, .72, .42, s*2.4, 'grey'); A.locker(s*4.9, A1, -18.3, .8, .7, .42, s*1.2, 'grey'); big_glasses(A, s*2.4, A1, -24.2, s*2.7, .12); phone(A, s*2.58, A1+1.2, -20.5, s*pi/2); jbox(A, s*2.58, A1+.8, -18.6, s*pi/2)
        for x, z in ((4.7, -23.3), (4.4, -17.3)): A.tube([(s*x, A1, z), (s*x, A2-.1, z+(.2 if z < -20 else -.1))], .06, 9, 'grey'); A.lathe([(.13, 0), (.13, .03), (.07, .07)], s*x, A1, z, 'y', 12, 'grey')
        steam(A, [(s*2.63, A1+.1, -22.4), (s*2.63, A2-.2, -22.4)], .05, .1, 1.2, sec=8)
        # the 12.7 cm guns' stand each side: a drum, corbelled out on webs, its screen
        x, v, z = HAG[1]; R = 3.12; A.lathe([(2.02, f0-v), (2.02, f0-v+.1), (1.9, f0-v+.16), (1.9, -1.9), (R-.03, -.35), (R, -.3), (R, -.02), (0, -.02)], s*x, v, z, 'y', 52, 'grey'); A.lathe([(R-.05, 0), (0, 0)], s*x, v, z, 'y', 52, 'deck'); A.lathe([(1.8, .0), (1.8, .05), (1.62, .09), (0, .09)], s*x, v-.03, z, 'y', 44, 'grey'); [A.ring(1.915, .022, s*x, u, z, 'y', 48, 5, 'grey') for u in (v-1.92, v-2.7)]
        screen(A, ring_of(s*x, z, R, *((-.7, pi+.9) if s > 0 else (pi-.9, 2*pi+.7)), 30), v-.05, v+1.0, .8)
        for i in range(12): A.push(T(s*x, 0, z) @ RY(2*pi*(i+.5)/12)); web(A, [(1.88, v-1.9), (R-.1, v-.34), (1.9, v-.32)], .035); strap(A, .08, v-1.95-f0-.15, 0, (f0+.15+v-1.95)/2, 1.892, .02); A.pop()
        A.push(T(s*x, f0+.17, z) @ RY(s*1.83)); A.door(0, 0, 1.9, 'z+', .68, 1.5); A.pop(); A.push(T(s*x, 0, z) @ RY(s*.79)); A.rungs(0, f0+.25, v-1.8, 1.9, 'z+', .4, .33, .1); A.pop()
        for a in (.6, 1.2, 1.8, 2.4): A.locker(s*x+s*(R-.24)*math.sin(a), v, z-(R-.24)*math.cos(a), .8, .8, .34, s*(pi-a), 'grey')
        A.push(T(s*3.53, 0, -19.5) @ RY(s*pi/2)); fn.cage(A, T(0, 0, 0), 9.7, A1+.1, .4, .15, False); A.pop()
        # her shut sights on columns at the deck's fore corners, pierced webs in to the house; the same again low on the house's shoulders, on stands corbelled out
        x, z = 3.85, -17.0; A.lathe([(.5, 0), (.5, .05), (.36, .12), (.34, 1.05), (.8, 1.42), (.84, 1.46), (.84, 1.56), (0, 1.56)], s*x, A1, z, 'y', 30, 'grey'); mb.shut_sight(A, s*x, A1+1.56, z, s*.8, .78); [A.ring(.36, .02, s*x, A1+v, z, 'y', 26, 5, 'grey') for v in (.4, .8)]; A.push(T(s*x, A1, z) @ RY(s*.8+pi)); A.rungs(0, .25, 1.4, .33, 'z+', .3, .28, .1); A.pop()
        x, z, v = 4.55, -20.9, 11.7; A.lathe([(0, -1.0), (.4, -.97), (.98, -.2), (1.05, -.14), (1.05, .7), (1.0, .7), (1.0, .02), (0, .02)], s*x, v, z, 'y', 38, 'grey'); [A.ring(1.06, .022, s*x, v+q, z, 'y', 38, 5, 'grey') for q in (-.1, .68)]; mb.shut_sight(A, s*x, v+.02, z, s*1.6, .86)
        for e in (-.55, .55): A.push(T(s*3.5, v, z+e) @ RY(s*pi/2)); A.side([(-.05, -.12), (.62, -.12), (.3, -1.0), (-.05, -1.5)], .05, 0, [[(.2+.12*math.cos(a), -.5+.17*math.sin(a)) for a in [2*pi*i/12 for i in range(12)]]], mat='grey'); A.pop()
        # a sloped splinter screen before the house's side door, lifebuoys
        A.push(T(s*4.62, f0+.05, -18.4) @ RY(s*pi/2)); A.side([(-.02, 0), (.42, 0), (.1, 1.5), (-.02, 1.5)], .04, -1.0, mat='grey'); A.side([(-.02, 0), (.42, 0), (.1, 1.5), (-.02, 1.5)], .04, 1.0, mat='grey'); A.pop()
        for y, z, x in ((11.6, -18.9, 3.52), (A1+.8, -21.6, 2.57)): ringbuoy(A, s*x, y, z, s*pi/2)
    ladderway(A, -3.35, -22.6, A1, -24.5, A2, .56)
    # the after main director: its shut hut under it
    z = -23.75; A.lathe([(1.42, A2), (1.42, A2+.08), (1.28, A2+.14), (1.28, A2+1.55), (1.55, A2+1.68), (1.55, A2+1.76), (0, A2+1.76)], 0, 0, z, 'y', 44, 'grey'); [A.ring(1.292, .02, 0, A2+v, z, 'y', 44, 5, 'grey') for v in (.8, 1.45)]; A.push(T(0, A2+.1, z) @ RY(.45)); A.door(0, 0, 1.27, 'z+', .56, 1.3); A.pop(); A.push(T(0, A2+1.76, z) @ RY(pi) @ Matrix.Scale(.9, 4)); tb.director(A, 0, 0, 0); A.pop()


# ---- her mainmast ----------------------------------------------------------------------------------------------------------------------------------
MZ = -15.75
def mainmast(out):
    """A tripod to the star of light spars that spreads her aerials, a pole stepped abaft its head, the air search set's two ladders either side."""
    M = P('Mainmast'); M.crease = 36; out.append(M); H = 31.0; pole(M, (0, FC(0)-.1, MZ), (0, H, MZ), table([(6, .46), (18, .4), (H, .28)]), 24)
    for v in (9, 12, 20.6, 23.2, 25.8, 28.4): r = lerp(.45, .29, (v-8)/23); M.loft([[(q*math.cos(2*pi*j/24), y, MZ+q*math.sin(2*pi*j/24)) for j in range(24)] for q, y in ((r-.01, v-.12), (r+.03, v-.1), (r+.03, v+.1), (r-.01, v+.12))], 'grey', caps=False)
    leg = lambda s, t: Vector((s*lerp(2.35, .24, t), lerp(A2, H-1.0, t), lerp(-18.6, MZ-.33, t)))
    for s in (1, -1): fn.spar(M, leg(s, 0), leg(s, 1), .3, .21, 18, 5); M.lathe([(.52, 0), (.52, .05), (.38, .12), (.33, .3)], s*2.35, A2, -18.6, 'y', 22, 'grey'); M.bolts(10, .45, s*2.35, A2+.05, -18.6, r=.02); [M.tube([leg(s, t-.008), leg(s, t+.008)], lerp(.33, .24, t), 18, 'grey') for t in (.2, .48, .78)]
    for t in (.32, .64):
        a, b = leg(-1, t), leg(1, t); M.rod(a, b, .075, 10, 'grey'); [M.rod(leg(s, t), (0, a.y, MZ), .065, 10, 'grey') for s in (1, -1)]; [M.tube([leg(s, t-.012), leg(s, t+.012)], lerp(.34, .25, t), 18, 'grey') for s in (1, -1)]
    # the crow's nest under its head and the light platform below: knees, screen, rails
    y = H; M.lathe([(.3, -2.0), (.6, -1.0), (.74, -.42), (.74, .32), (.68, .32), (.68, -.3), (0, -.3)], 0, y, MZ-.2, 'y', 26, 'grey'); f = [(1.0, MZ-1.5), (1.35, MZ-.6), (1.35, MZ+.6), (.9, MZ+1.2)]; M.prism(mirror(f), 27.53, 27.6, 'grey'); [M.beam((0, 27.5, MZ), (x*.95, 27.5, MZ+(z-MZ)*.95), .04, .1, 'grey') for x, z in mirror(f)]; lines_on(M, whole(f)+[whole(f)[0]], 27.6, every=.9)
    for s in (1, -1):
        fn.spar(M, (0, y-.1, MZ), (s*9.2, y-.02, MZ), .13, .045, 12, 6); [M.tube([(s*x, y-.1, MZ), (s*(x+.08), y-.1, MZ)], .13-.0085*x, 12, 'grey') for x in (.9, 3.0, 5.6, 8.4)]
        for a, l in ((.75, 3.6), (2.4, 3.6), (1.15, 3.2)): e = (s*l*math.sin(a), y+1.5, MZ+l*math.cos(a)); fn.spar(M, (0, y, MZ-.1), e, .055, .022, 8, 3); M.lathe([(.075, -.1), (.075, .1), (0, .12)], *e, 'y', 10, 'dark'); M.rod(e, (0, y+3.2, MZ-1.1), .009, 4, 'rail')
        for x in (2.2, 4.4, 6.6): M.rod((s*x, y-.15, MZ), (0, y-1.6-.12*x, MZ), .022, 5, 'grey')
        for x in (3.2, 5.0, 6.8, 8.6): M.lathe([(.025, 0), (.055, -.05), (.055, -.14), (0, -.19)], s*x, y-.17, MZ, 'y', 10, 'dark')
        for v in (26.4, 22.3): M.beam((s*.2, v, MZ+.1), (s*1.95, v, MZ+.1), .06, .08, 'grey'); M.rod((s*.3, v-1.0, MZ+.05), (s*1.6, v-.05, MZ+.1), .03, 6, 'grey')
        fn.radar13(M, s*1.8, 22.35, MZ+.12, 4.1, 0)
    zt = lambda v: -17.15+.02*(v-28); pole(M, (0, 28.0, zt(28)), (0, 41.6, zt(41.6)), table([(28, .15), (34, .11), (41.6, .045)]), 16); [M.box(.36, .16, 1.3, 0, v, (MZ+zt(v))/2, .02, 'grey') for v in (28.4, 30.6)]
    for s in (1, -1): v = 36.6; fn.spar(M, (0, v, zt(v)), (s*4.4, v+.05, zt(v)), .07, .028, 10, 4); M.rod((s*4.2, v+.08, zt(v)), (0, v+2.2, zt(v)), .009, 4, 'rail'); [block(M, s*x, v-.12, zt(v), .05) for x in (1.5, 2.6, 3.7)]; [M.rod((s*x, v-.02, zt(v)), (s*x, v-.42, zt(v)-.05), .008, 3, 'rail') for x in (1.0, 2.1, 3.2, 4.2)]; M.tube([(s*.2, v-.15, zt(v)-.05), (s*1.0, v-.43, zt(v)-.05), (s*3.2, v-.43, zt(v)-.05), (s*4.3, v, zt(v))], .009, 4, 'rail')
    [M.lathe([(.12, 0), (.12, .2), (.05, .28), (0, .29)], 0, v, zt(v)+.16, 'y', 12, 'dark') for v in (33.6, 38.8)]
    for v in run_(A2+.4, H-1.5, .36): M.tube([(-.19, v, MZ+.28), (-.19, v, MZ+.52), (.19, v, MZ+.52), (.19, v, MZ+.28)], .013, 4, 'rail')
    fn.spar(M, (0, 24.4, MZ-.2), (0, 28.2, MZ-6.4), .08, .035, 10, 4); M.rod((0, 30.2, MZ-.3), (0, 28.2, MZ-6.3), .011, 4, 'rail')                             # her ensign's gaff
    # plate webs between the legs and the pole near its head, holes cut through them
    d = lambda t: math.hypot(lerp(2.35, .24, t), lerp(-18.6, MZ-.33, t)-MZ); h_ = lambda t: lerp(A2, H-1.0, t); W_ = math.atan2(2.35, -18.6-MZ)
    for s in (1, -1):
        for t0, t1, n in ((.36, .47, 1), (.7, .92, 3)):
            C_ = [(d(t)*.5+.03, h_(t)+.0) for t in [lerp(t0, t1, (i+.5)/n) for i in range(n)]]; k = lambda c, z: min(.3, d(t1)*.22 if n > 1 else .3)
            with M.at(T(0, 0, MZ) @ RY(s*W_)): M.side([(.3, h_(t0)), (d(t0)-.2, h_(t0)), (d(t1)-.16, h_(t1)), (.3, h_(t1))], .05, 0, [[(z+k(0, z)*math.cos(a), y+1.25*k(0, z)*math.sin(a)) for a in [2*pi*i/14 for i in range(14)]] for z, y in C_], mat='grey'); M.beam((0, h_(t0), .3), (0, h_(t0), d(t0)-.2), .14, .03, 'grey'); M.beam((0, h_(t1), .3), (0, h_(t1), d(t1)-.16), .14, .03, 'grey')
    # her main derrick, topped up ahead of the tower ready to hoist her boats out: its heel on a bracket off the tower's face, topping lifts to the mast, the purchase and its hook hanging
    a, b = Vector((0, 11.55, -13.95)), Vector((0, 27.6, -7.35)); fn.spar(M, a, b, .19, .11, 16, 7, bulge=.4); [M.tube([a.lerp(b, t-.005), a.lerp(b, t+.005)], (.262, .262, .19)[i], 16, 'grey') for i, t in enumerate((.22, .52, .82))]
    M.box(.9, .16, 1.5, 0, 11.2, -14.55, .03, 'grey'); [M.side([(-15.25, 10.2), (-15.25, 11.14), (-13.85, 11.14)], .05, q*.34, mat='grey') for q in (-1, 1)]; M.cyl(.17, .5, 0, 11.55, -13.95, 'x', 16, .02, 'grey'); [M.box(.08, .5, .42, q*.3, 11.45, -13.95, .02, 'grey') for q in (-1, 1)]
    c = Vector((0, 29.2, MZ+.35)); [fall(M, tuple(c+Vector((q*.3, 0, 0))), tuple(b+Vector((q*.16, .12, -.1))), 2, .011, .11) for q in (-1, 1)]
    for q in (-1, 1): M.rod(tuple(b+Vector((q*.1, -.1, 0))), (q*4.6, A1+1.1, -15.4), .009, 4, 'rail')                             # the guys that slew it
    e = b+Vector((0, -.35, .12)); g = Vector((0, 18.4, e.z)); fall(M, tuple(e), tuple(g), 3, .011, .15); M.rod(tuple(g+Vector((0, -.2, 0))), tuple(g+Vector((0, -.6, 0))), .03, 6, 'dark'); M.lathe([(0, -.16), (.13, -.1), (.16, 0), (.13, .1), (0, .16)], *(g+Vector((0, -.7, 0))), 'y', 14, 'dark'); M.tube([(0, g.y-.86, g.z), (0, g.y-1.02, g.z), (0, g.y-1.2, g.z+.12), (0, g.y-1.26, g.z-.03), (0, g.y-1.14, g.z-.17)], .03, 7, 'dark')


# ---- her boats -------------------------------------------------------------------------------------------------------------------------------------
def steam_launch(p, x, y, z, L=12.0, B=2.7, H=1.25, yaw=0.0):
    """Her steam pinnace: a planked hull decked over, the long cabin aft under its canvas roof, the boiler's round casing amidships with its tall funnel, the wheel and a little mast ahead of it."""
    at = open_boat(p, x, y, z, L, B, H, yaw, power=True, oars=False, inside=False, n=19, m=8)
    with p.at(T(x, y, z) @ RY(yaw)):
        ts = [lerp(-.985, .97, i/22) for i in range(23)]; V = []
        for t in ts: a, b, c = at(t, 1); V.append([((a-.03)*q, b-.05+.05*(1-q*q), c) for q in (-1, -.5, 0, .5, 1)])
        grid(p, V, 'wood', flip=True); h = lambda t: at(t, 1)[1]
        for sg in (1, -1):
            p.tube([(sg*(at(t, 1)[0]+.035), at(t, 1)[1]-.2, at(t, 1)[2]) for t in ts], .035, 6, 'canvas'); r = [(sg*(at(t, 1)[0]-.1), h(t)+.5, at(t, 1)[2]) for t in (.46, .6, .74, .86, .95)]; p.tube(r, .016, 5, 'rail'); [p.rod((q[0], q[1]-.52, q[2]), q, .013, 4, 'rail') for q in r]
            for t in (-.9, -.2, .52, .84): a, b, c = at(t, 1); p.box(.05, .06, .24, sg*(a-.14), b+.03, c, .012, 'dark')
        # the cabin, its row of windows, its roof
        z0, z1, w, y0, y1 = -.43*L, -.13*L, .82, H-.04, H+.92; p.prism(rrect(-w, z0, w, z1, .12, 3), y0, y1, 'grey'); p.prism(rrect(-w-.09, z0-.1, w+.09, z1+.1, .16, 3), y1, y1+.05, 'canvas'); p.tube([(a, y1+.02, b) for a, b in rrect(-w-.09, z0-.1, w+.09, z1+.1, .16, 3)], .028, 5, 'wood', closed=True)
        for sg in (1, -1):
            for i in range(5): c = lerp(z0+.36, z1-.36, i/4); p.box(.03, .42, .52, sg*(w+.005), H+.56, c, .01, 'wood'); p.cube(.02, .32, .42, sg*(w+.018), H+.56, c, 'glass')
            p.tube([(sg*(w-.12), y1+.16, z0+.1), (sg*(w-.12), y1+.16, z1-.1)], .015, 4, 'rail'); [p.rod((sg*(w-.12), y1+.04, c), (sg*(w-.12), y1+.16, c), .012, 4, 'rail') for c in (z0+.1, (z0+z1)/2, z1-.1)]
            p.cowl if False else p.lathe([(.07, 0), (.07, .3), (.1, .36), (0, .38)], sg*.62, H, .2*L, 'y', 12, 'grey')
        with p.at(T(0, 0, z1+.0)): p.box(.62, .8, .04, 0, H+.42, .01, .01, 'wood')
        # the boiler's casing, its bands, the funnel, dome, whistle
        a, b = -.09*L, .15*L; p.lathe([(0, a), (.5, a), (.66, a+.08), (.66, b-.08), (.5, b), (0, b)], 0, H+.14, 0, 'z', 26, 'grey'); [p.ring(.667, .018, 0, H+.14, c, 'z', 26, 5, 'grey') for c in run_(a+.2, b-.15, .55)]
        c = .09*L; p.lathe([(.24, 0), (.2, .06), (.185, .1), (.175, 1.35), (.2, 1.38), (.2, 1.44), (.15, 1.44), (.15, .9)], 0, H+.72, c, 'y', 20, 'grey'); p.lathe([(.183, 1.1), (.181, 1.36)], 0, H+.72, c, 'y', 20, 'black'); p.lathe([(.19, 0), (.19, .16), (.13, .28), (0, .32)], 0, H+.74, -.01*L, 'y', 18, 'brass'); p.rod((.0, H+1.0, -.01*L), (.0, H+1.35, -.01*L), .014, 5, 'brass'); [p.rod((0, H+2.0, c), (q*.95, H, c+e), .008, 3, 'rail') for q in (-1, 1) for e in (-.6, .6)]
        p.handwheel(.2, 0, H+.72, .185*L, ax='z', mat='wood'); p.box(.3, .6, .16, 0, H+.32, .195*L, .03, 'wood'); p.box(.7, .1, .8, 0, H+.03, .27*L, .02, 'wood'); p.box(.13, .22, .13, 0, h(.84)+.08, at(.84, 1)[2], .02, 'dark')
        p.rod((0, H+.1, .33*L), (0, H+2.1, .33*L), .028, 7, 'wood'); p.rod((0, h(-.97), -.485*L), (0, h(-.97)+1.0, -.52*L), .016, 5, 'wood'); p.lathe([(.02, 0), (.03, .14), (.055, .2)], .3, H+.9, .19*L, 'z', 10, 'brass')


def boats(out, FCD):
    """Where her boats lay. On the boat deck two abreast a side: her steam pinnace to starboard and a cabin motor boat to port outboard, open launches with cutters nested in them inboard; on the
    roof of the low house abaft the funnel a small motor boat and a gig under the derrick; and each side at her deck's edge a cutter in its cradle under its own trussed davit."""
    A = P('Boats'); A.crease = 36; out.append(A)
    for s in (1, -1):
        x, z = s*8.0, -2.0
        if s < 0: chocks(A, x, AM, z, 12.0, 2.7, 1.25, 0, .5); steam_launch(A, x, AM+.5, z, 12.0, 2.7, 1.25)
        else: chocks(A, x, AM, z, 11.8, 2.7, 1.5, 0, .5); motor_boat(A, x, AM+.5, z, 0, 11.8, 2.7, 1.5)
        x, z = s*5.2, -2.1; chocks(A, x, AM, z, 9.0, 2.2, 1.0, 0, .45); open_boat(A, x, AM+.45, z, 9.0, 2.2, 1.0, 0, power=s > 0, oars=s < 0, nested=(6.4, 1.6, .7) if s > 0 else None)
    # the house abaft the funnel: ports, a door each side, coaming, its roof the boats' stand
    B = P('Boat_House'); B.crease = 34; out.append(B); o = [(2.5, -13.55), (2.85, -13.2), (2.85, -8.2), (2.5, -7.75)]; wall(B, o, AM-.04, 10.4, ports_=[(t, 9.65) for t in (1.3, 2.4, 4.6)], doors_=(3.5,), laps=(9.1,), every=1.2); shut_aft(B, o, AM-.04, 10.4, (-1.5, 0, 1.5)); B.wall([(-2.5, -7.75), (2.5, -7.75)], AM-.04, 10.4, .05); q = [(x+.12, z+(.1 if z > -8 else -.1 if z < -13.3 else 0)) for x, z in o]; deckp(B, q, 10.5)
    chocks(A, -1.6, 10.5, -10.6, 7.4, 1.9, 1.1, 0, .4); motor_boat(A, -1.6, 10.9, -10.6, 0, 7.4, 1.9, 1.1); chocks(A, 1.6, 10.5, -10.6, 7.4, 1.8, .8, 0, .4); open_boat(A, 1.6, 10.9, -10.6, 7.4, 1.8, .8, 0, cover=True, inside=False, oars=False)
    for s in (1, -1):
        # the cutter at the deck's edge, its cradle, the trussed davit over it: a post stepped inboard, two struts splayed along her, the arm and its falls
        x, z = 12.78, 8.35; v = FCD(x, z)-.02; chocks(A, s*x, v, z, 7.4, 1.95, .85, 0, .4); open_boat(A, s*x, v+.4, z, 7.4, 1.95, .85, 0)
        h = v+5.0; f = 11.52; A.lathe([(.24, 0), (.24, .05), (.17, .14), (.15, .3)], s*f, v, z, 'y', 18, 'grey'); fn.spar(A, (s*f, v, z), (s*f, h+.25, z), .13, .1, 14, 4)
        for e in (-1, 1):
            t = (s*12.8, h-.35, z+e*2.2); A.tube([(s*f, h, z), t], .06, 9, 'grey'); A.tube([(s*f, v+3.1, z), t], .045, 8, 'grey'); A.rod((s*f, h+.2, z), t, .014, 4, 'rail'); A.tube([(s*f, h-.1, z), (s*f, v+.05, z+e*2.3)], .055, 8, 'grey'); A.lathe([(.16, 0), (.16, .04), (.08, .1)], s*f, v, z+e*2.3, 'y', 12, 'grey')
            for k in (.33, .66): p0 = Vector((s*f, h, z)).lerp(Vector(t), k); A.rod(tuple(p0), tuple(Vector((s*f, v+3.1, z)).lerp(Vector(t), k)), .025, 5, 'grey')
            fall(A, (t[0], t[1]-.14, t[2]), (s*x, v+1.75, z+e*2.2), 3, .011, .1); A.rod((s*x, v+1.6, z+e*2.2), (s*x, v+1.2, z+e*2.62), .02, 5, 'dark')
        A.beam((s*12.8, h-.35, z-2.2), (s*12.8, h-.35, z+2.2), .07, .09, 'grey'); A.cyl(.16, .34, s*f, v+1.15, z+.2, 'z', 14, .02, 'grey'); A.handwheel(.17, s*f, v+1.15, z+.42, ax='z', mat='dark', knob=True)
        wire_reel(A, s*8.9, AM, 5.8, s*1.57); [A.tube([(s*(7.75+.22*i), AM+.14, -12.4), (s*(7.75+.22*i), AM+.14, -9.7)], .07, 8, 'wood') for i in range(3)]
        # lifebuoys on the rails, buckets of sand, a rack of oars on the casing
        for x, y, z in ((10.2, AM+.62, -8.4), (10.2, AM+.62, 1.6), (6.02, HA+1.3, 25.3), (7.33, D2+2.3, 26.5)): ringbuoy(A, s*x, y, z, s*pi/2)


KINDS, SEATS, SHEET, LAMPS, FIT, CRISP = {}, [], {}, [], {}, .07
VIEWS = {'waists': ((-46, 34, -14), (-2, 13, 6), 48), 'boats': ((-30, 20, -10), (-6, 9, -2), 44), 'boatp': ((30, 20, 14), (6, 9, -2), 44), 'waist': ((40, 26, 40), (0, 15, 3), 34), 'house': ((30, 17, 52), (4, 12, 28), 38), 'housea': ((34, 22, 4), (4, 12, 24), 38), 'funnel': ((-24, 24, 18), (0, 19, 3), 44), 'mouth': ((9, 36, -8), (0, 25, 2.6), 40), 'after': ((-26, 24, -42), (0, 16, -20), 36), 'afters': ((30, 17, -14), (0, 15, -19.5), 38), 'afterf': ((17, 26, 4), (0, 18, -19), 40), 'aftc': ((24, 17, -10), (0, 14, -19.5), 44), 'mast': ((40, 32, -40), (0, 30, -16), 26)}


def build():
    out = []; H_ = [(9.35, HA, 27.3), (6.25, 9.85, -16.0)]; bridge_house(out, H_); funnel(out); lamps(out, [], [(8.5, 5.9), (4.6, 11.0)]); after_tower(out, (4.35, A1, -20.6), H_); mainmast(out); boats(out, lambda x, z: FC(z)+.156*max(0, 1-(x/13)**2)); return out, {}
