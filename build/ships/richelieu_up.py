"""Steel Currents: Naval Battles. The Richelieu's upperworks, traced off the owner's three pictures of her (1 Jan 2027): a camera was solved for
each, the three together, and every height and place below was read through two of them at least. Her round tower with its walks and its two
directors one over the other, the conning tower and the closed bridge before it, the mast and the funnel in one piece with the mouth
thrown over aft, the director and the tubs abaft it, the boats between. Outlines run from aft up her port side. Metres."""
from marine import *
import fine as fn
from fine import Line, screen, wire, stay
from usn_battleship import side
from decks import *
import usn_cruiser as us

SP = 8.68                                                                            # the deck her bridge stands on
U1, HF = 11.3, 12.8                                                                 # the deck her boats stand on; the roof of the house under her bridge
LAMPS = []
C = lambda x, z, r, n=44: ring_of(x, z, r, n=n)
two = lambda o, s: side(o, s)
def arc(x, z, r, a0, a1, n=14): return [(x+r*math.sin(a), z-r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]      # from aft (0) round by port (pi/2)
def flag_(): pass


# ---- what she has many of --------------------------------------------------------------------------------------------------------------------------------
def rafts(p, x, y, z, w, l, n=3, yaw=0.0):
    """Square floats stacked one on another, hollow in the middle, lashed down."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for k in range(n):
            h = .05+.36*k
            for q in (-1, 1): p.box(.42, .31, l, q*(w/2-.21), h+.16, 0, .05, 'canvas'); p.box(w-.84, .31, .42, 0, h+.16, q*(l/2-.21), .05, 'canvas')
        H = .36*n+.06
        for q in (-.3, .3): p.tube([(-w/2-.02, .02, q*l), (-w/2-.02, H, q*l), (w/2+.02, H, q*l), (w/2+.02, .02, q*l)], .016, 4, 'dark')
        for q in (-1, 1): p.beam((-w/2, .03, q*l*.33), (w/2, .03, q*l*.33), .1, .08, 'grey')


def nets(p, a, b, y, h=.85, d=.62, n=None):
    """A basket of floater nets hung on a rail: bars, its netting, what is stowed in it."""
    L_ = math.dist(a, b); n = n or max(2, round(L_/1.3))
    with p.at(T((a[0]+b[0])/2, y, (a[1]+b[1])/2) @ RY(math.atan2(-(b[1]-a[1]), b[0]-a[0]))):
        p.box(L_-.08, h-.1, d-.08, 0, h/2, 0, .04, 'dark')
        for s in (-1, 1):
            for v in (.0, h): p.beam((-L_/2, v, s*d/2), (L_/2, v, s*d/2), .05, .05, 'grey')
            for i in range(n+1): x = lerp(-L_/2, L_/2, i/n); p.beam((x, 0, s*d/2), (x, h, s*d/2), .05, .05, 'grey')
            m = round(L_/.2)
            for i in range(-2, m): x0, x1 = -L_/2+.2*i, -L_/2+.2*(i+2); p.rod((max(x0, -L_/2), .02+max(0, (-L_/2-x0)/.4*h), s*(d/2+.004)), (min(x1, L_/2), h-max(0, (x1-L_/2)/.4*h), s*(d/2+.004)), .011, 3, 'grey')
        for x in (-L_/2, L_/2): [p.beam((x, v, -d/2), (x, v, d/2), .05, .05, 'grey') for v in (0, h)]
        for i in range(n+1): x = lerp(-L_/2, L_/2, i/n); p.beam((x, h, -d/2), (x, h, d/2), .04, .04, 'grey')


def racks(p, x, y, z, r, a0, a1, h=.72):
    """Clips of forty-millimetre ready in their racks round the inside of a tub."""
    n = max(2, round((a1-a0)*r/.62))
    for i in range(n):
        a = lerp(a0, a1, (i+.5)/n); p.push(T(x+r*math.sin(a), y, z-r*math.cos(a)) @ RY(pi-a)); p.box(.54, h, .05, 0, h/2+.1, .05, .01, 'dark')
        for k in range(4): p.cube(.1, h*.82, .1, -.2+.133*k, h/2+.1, .1, 'brass')
        for v in (.12, h*.55, h+.08): p.cube(.57, .035, .17, 0, v, .09, 'grey')
        p.pop()


def bof_tub(p, x, y, z, r, h=1.35, foot=0.0, racks_=((.5, 1.5), (4.8, 5.8)), cone=.55, base=None):
    """A round tub for a quadruple forty: the floor, the splinter wall with its knees, clips round it."""
    o = C(x, z, r); p.prism(o, y-.1, y, 'grey', top=False); p.prism(o, y-.001, y+.002, 'deck', bottom=False); screen(p, o, y-.1, y+h, 1.0, True)
    if foot: p.lathe([(r*cone, -foot), (r*cone, -foot*.5), (r-.05, -.1)], x, y, z, 'y', 48, 'grey')
    for a, b in racks_: racks(p, x, y, z, r-.16, a, b)
    p.lathe([(1.5, .0), (1.5, .05), (1.4, .07), (0, .07)], x, y, z, 'y', 40, 'grey')


def light_wall(p, pts, y, h=1.05, closed=False): screen(p, pts, y, y+h, 1.05, closed, .2)


def hoods(p, m, w, n, h=.7, d=.5):
    """A row of arched hoods over a director's openings, each dark inside."""
    k = w/n
    with p.at(m):
        for i in range(n):
            x = -w/2+k*(i+.5); a = k*.4; q = [(-a, 0), (-a, h-a)]+[(-a*math.cos(t), h-a+a*math.sin(t)) for t in [pi*j/8 for j in range(1, 8)]]+[(a, h-a), (a, 0)]
            p.loft([[(x+u, v, -.1) for u, v in q], [(x+u, v, d*(1-.55*v/h)) for u, v in q]], 'grey', caps=False); p.loft([[(x+u*.84, v*.94+.02, -.09) for u, v in q], [(x+u*.84, v*.94+.02, d*(1-.55*v/h)-.03) for u, v in q]], 'black', caps=True); p.tube([(x+u, v, d*(1-.55*v/h)) for u, v in q], .022, 4, 'grey')


def rf_arm(p, x0, x1, y, z, r=.3, pale='white'):
    """One arm of a rangefinder, from a director's side out to its window."""
    s = 1 if x1 > 0 else -1; L_ = abs(x1-x0); p.lathe([(r*1.45, -.25), (r*1.45, .18), (r*1.05, .3), (r, .5), (r*.9, L_-1.0), (r*.98, L_-.95), (r*.98, L_-.12), (r*.85, L_), (0, L_)], x0, y, z, 'x' if s > 0 else '-x', 22, pale); p.cube(.42, r*1.1, .03, x1-s*.52, y, z+r*.95, 'glass'); [p.ring(r*.99, .02, x0+s*t*L_, y, z, 'x', 18, 4, 'grey') for t in (.3, .5, .7)]


def ladder_(p, x, y0, y1, z, yaw, w=.42):
    with p.at(T(x, 0, z) @ RY(yaw)): p.rungs(0, y0, y1, 0, 'z+', w, .3, .14)


def launch(p, x, y, z, L_=10.2, B=2.9, yaw=0.0): fn.motor_boat(p, x, y, z, yaw, L_, B, 1.5)


# ---- the house under her bridge --------------------------------------------------------------------------------------------------------------------------
HOUSE = [(5.6, -11.6), (8.6, -10.4), (9.4, -5.6), (8.05, -2.4), (5.95, 2.6), (4.45, 3.6)]
def house_(out):
    A = P('Bridge_House'); A.crease = 34; out.append(A); o = mirror(HOUSE); A.prism(o, SP-.3, HF, 'grey', top=False, bottom=False); deck_plate(A, outset(o, .07, True), HF+.02, .08)
    S_ = C(0, 1.95, 4.55, 64); S_ = [q for q in S_]; A.lathe([(4.62, SP-.25), (4.62, SP+.05), (4.55, SP+.1), (4.55, 16.5)], 0, 0, 1.95, 'y', 64, 'grey'); [A.ring(4.56, .02, 0, v, 1.95, 'y', 64, 4, 'grey') for v in (10.6, 13.0, 15.0)]     # the round foot of it, up to her bridge
    for a, v in ((2.5, 11.4), (2.2, 9.9), (2.9, 13.8), (3.4, 11.4), (4.1, 9.9), (3.75, 13.8), (2.05, 14.6), (4.25, 14.6)): A.push(T(0, v, 1.95) @ RY(pi-a)); A.port(0, 0, 4.55, 'z+', .2); A.pop()
    # the block the walks stand against, behind it
    b = [(3.4, -12.2), (5.2, -11.0), (5.5, -6), (5.3, -1.0), (4.3, 2.0)]; A.prism(mirror(b), HF, 17.6, 'grey', bottom=False); L1 = Line(b)
    for s in (1, -1):
        for i, (t, v) in enumerate(((.3, 14.6), (.42, 14.6), (.62, 14.6), (.8, 14.6), (.2, 16.6), (.45, 16.6), (.7, 16.6), (.9, 16.6))):
            (x, z), w = L1.at(L1.L*t), L1.yaw(L1.L*t); A.push((T(x, v, z) @ RY(w)) if s > 0 else Matrix.Diagonal((-1, 1, 1, 1)) @ T(x, v, z) @ RY(w)); A.port(0, 0, 0, 'z+', .17); A.pop()
        doors(A, b[1], b[2], HF+.15, (.5,), .68, 1.6, (s,)); doors(A, b[2], b[3], HF+.15, (.35,), .68, 1.6, (s,))
        # the walls below: plates' joints, doors, scuttles, a vent, a boat's falls stowed
        for a, c, ts in ((HOUSE[1], HOUSE[2], (.16, .36, .56, .76, .94)), (HOUSE[2], HOUSE[3], (.1, .5, .9)), (HOUSE[3], HOUSE[4], (.12, .32, .52, .72, .92)), (HOUSE[4], HOUSE[5], (.5,))):
            for t in ts: x, z, w = wallspot(a, c, t); A.push(T(s*x, 0, z) @ RY(s*w)); A.cube(.1, HF-SP-.1, .025, 0, (HF+SP)/2, .008, 'grey'); A.pop()
        doors(A, HOUSE[3], HOUSE[4], SP+.15, (.22,), .74, 1.75, (s,)); doors(A, HOUSE[1], HOUSE[2], SP+.15, (.28, .66), .7, 1.65, (s,)); ports(A, HOUSE[3], HOUSE[4], SP+2.5, (.42, .62, .82), .2, (s,)); ports(A, HOUSE[2], HOUSE[3], SP+2.3, (.5,), .18, (s,)); ports(A, HOUSE[4], HOUSE[5], SP+2.4, (.5,), .18, (s,)); ports(A, HOUSE[1], HOUSE[2], SP+2.6, (.12, .46, .84), .17, (s,))
        x, z, w = wallspot(HOUSE[3], HOUSE[4], .02); A.push(T(s*x, 0, z) @ RY(s*w)); A.rungs(0, SP+.2, HF+1.2, 0, 'z+', .46, .3, .16); A.pop()
        # the forty's tub, hung over the wall
        bof_tub(A, s*6.45, HF+.16, -2.35, 2.72, 1.38, 0, ((.2, 1.1), (2.0, 3.0)) if s > 0 else ((5.2, 6.1), (3.3, 4.3))); A.lathe([(2.0, -.75), (2.45, -.62), (2.66, -.3), (2.66, -.1)], s*6.45, HF+.16, -2.35, 'y', 48, 'grey')
        A.cyl(.62, 1.15, s*4.9, HF, 3.1-1.0, 'y', 30, .06, 'grey') if False else A.lathe([(.66, 0), (.66, 1.2), (.58, 1.3), (0, 1.34)], s*4.55, HF+.02, 1.55, 'y', 30, 'grey')
        # the small director abaft it: a pillar, its pan, the round house with four hoods on top; a tub for a lookout lower down on legs
        x, z = 8.3, -5.1; A.lathe([(1.02, SP-.1), (1.02, 14.9), (1.15, 15.1), (1.75, 15.9), (1.95, 16.55), (1.95, 16.75), (0, 16.75)], s*x, 0, z, 'y', 44, 'grey'); A.lathe([(2.35, 16.68), (2.35, 16.76), (0, 16.76)], s*x, 0, z, 'y', 44, 'deck'); A.lathe([(1.9, 16.5), (2.35, 16.66), (2.35, 16.76)], s*x, 0, z, 'y', 44, 'grey'); A.lathe([(1.25, 16.76), (1.25, 17.0), (1.32, 17.04), (1.32, 18.0), (1.2, 18.12), (0, 18.2)], s*x, 0, z, 'y', 40, 'grey')
        hoods(A, T(s*x, 17.62, z) @ RY(s*.5) @ T(0, 0, .86), 1.7, 4, .78, .5); [A.cyl(.13, .5, s*(x+q*1.35), 17.5, z, 'x', 12, .02, 'grey') for q in (-1, 1)]; lines_on(A, [(s*x+2.25*math.sin(a), z-2.25*math.cos(a)) for a in [lerp(.3, 5.9, i/16) for i in range(17)]], 16.76, every=1.5)
        x1, z1 = 9.75, -6.9; A.lathe([(.3, 10.2), (1.2, 10.35), (1.45, 10.6), (1.45, 10.7), (0, 10.7)], s*x1, 0, z1, 'y', 36, 'grey'); light_wall(A, C(s*x1, z1, 1.45, 30), 10.68, 1.2, True); target_post(A, s*x1, 10.7, z1, s*1.3); [A.rod((s*(x1+.9*math.sin(a)), SP, z1+.9*math.cos(a)), (s*(x1+.9*math.sin(a)), 10.4, z1+.9*math.cos(a)), .06, 7, 'grey') for a in (.6, 2.2, 3.9, 5.4)]; ladder_(A, s*(x1+1.5), SP+.1, 11.6, z1+.1, s*pi/2)
        x2, z2 = 8.3, -5.1; A.lathe([(1.0, 12.9), (1.6, 13.3), (1.6, 13.4), (1.0, 13.4)], s*x2, 0, z2, 'y', 36, 'grey'); light_wall(A, C(s*x2, z2, 1.6, 32), 13.38, 1.05, True)
        hosereel(A, s*8.3, SP, .6, s*1.2, .4, .6); ready_box(A, s*7.2, SP, 1.9, 1.3, .9, .6, s*1.15); ready_box(A, s*10.0, SP, -4.0, 1.2, .8, .5, s*pi/2); fn.wire_reel(A, s*10.3, SP, -9.2, s*pi/2)
        lines_on(A, two([(5.55, -11.5), (8.5, -10.3), (9.25, -7.4)], s), HF+.02, every=1.4); cowl(A, s*6.9, HF, -8.6, s*1.2, .28, 1.3); valve(A, s*7.6, HF, -9.4, 0)
    for x in (-2.2, 2.2): A.push(T(x, HF+1.6, -12.2) @ RY(pi)); A.port(0, 0, 0, 'z+', .17); A.pop()
    A.door(0, SP+.15, -11.6, 'z-', .8, 1.7); A.door(0, HF+.15, -12.2, 'z-', .8, 1.7)


# ---- her bridge, her conning tower, the walks round it -------------------------------------------------------------------------------------------
BR = [(3.15, 1.4), (2.98, 4.3), (2.72, 5.48), (1.48, 7.63)]
def bridge(out):
    B = P('Bridge'); B.crease = 32; out.append(B); o = mirror(BR); B.loft([[(x*.9, 16.2, z-.25) for x, z in o], [(x, 16.55, z) for x, z in o], [(x, 17.28, z) for x, z in o]], 'grey', caps=False); B.prism([(x*.9, z-.25) for x, z in o], 16.14, 16.2, 'grey'); B.prism(outset(o, -.06, True), 16.19, 16.25, 'deck')
    B.loft([[(x, 18.14, z) for x, z in o], [(x, 18.44, z) for x, z in o]], 'grey', caps=True); i_ = outset(o, -.3, True); B.prism(i_, 17.2, 18.2, 'black', bottom=False, top=False); q = [BR[0], BR[1], BR[2], BR[3]]
    for a, b_, n in ((BR[1], BR[2], 2), (BR[2], BR[3], 4)):
        for s in (1, -1): e = side([a, b_], s); fn.framed(B, Line(e), 17.28, .86, math.dist(a, b_)/n-.001, visor=.0, wipe=2)
    fn.framed(B, Line([BR[3], (-BR[3][0], BR[3][1])]), 17.28, .86, .49, visor=0, wipe=2); [B.prism(side([(BR[0][0]-.3, BR[0][1]), BR[0], BR[1], (BR[1][0]-.3, BR[1][1])], s), 17.2, 18.2, 'grey') for s in (1, -1)]
    r = outset(o, .1, True); deck_plate(B, r, 18.5, .09); seams_ = Line(o); fn.seams(B, Line(q), 16.6, 17.2, 1.2)
    # the roof: a house with the short rangefinder, rails, a searchlight for signals, the compass
    B.box(1.5, 1.05, 1.5, 0, 19.02, 5.7, .05, 'grey'); B.lathe([(0, -1.5), (.17, -1.5), (.2, -1.4), (.2, -1.1), (.14, -1.0), (.14, 1.0), (.2, 1.1), (.2, 1.4), (.17, 1.5), (0, 1.5)], 0, 19.9, 5.8, 'x', 18, 'white'); [B.beam((x, 19.5, 5.8), (x, 19.8, 5.8), .1, .12, 'grey') for x in (-.5, .5)]
    lines_on(B, [(x*.97, z-.05) for x, z in r if z > 4], 18.5, every=1.1); pelorus(B, 1.7, 18.5, 4.9); pelorus(B, -1.7, 18.5, 4.9); target_post(B, 2.1, 18.5, 4.1, .7); target_post(B, -2.1, 18.5, 4.1, -.7); B.cube(.5, .3, .03, 0, 19.15, 6.46, 'glass')
    # the conning tower: the thick round wall, its slits, the lower drum on its roof
    K = P('Conning_Tower'); K.crease = 34; out.append(K); z = 1.9; K.lathe([(3.3, 16.3), (3.3, 16.5), (3.22, 16.55), (3.22, 21), (3.16, 21.08), (0, 21.12)], 0, 0, z, 'y', 72, 'grey'); K.lathe([(3.15, 21.1), (3.15, 21.125), (0, 21.14)], 0, 0, z, 'y', 64, 'deck'); [K.ring(3.23, .022, 0, v, z, 'y', 72, 4, 'grey') for v in (18.6, 20.1)]
    for a in (-1.5, -1.0, -.5, 0, .5, 1.0, 1.5): K.push(T(0, 19.9, z) @ RY(a)); K.cube(.95, .15, .05, 0, 0, 3.2, 'black'); K.cube(1.05, .04, .1, 0, .1, 3.22, 'grey'); K.cube(1.05, .04, .1, 0, -.1, 3.22, 'grey'); K.pop()
    K.lathe([(2.35, 21.1), (2.35, 21.5), (2.28, 21.58), (0, 21.6)], 0, 0, .9, 'y', 56, 'grey'); K.lathe([(2.26, 21.6), (2.26, 21.615), (0, 21.62)], 0, 0, .9, 'y', 56, 'deck')
    for a, r_, c in ((.2, 2.6, 1.9), (.9, 2.6, 1.9), (-.5, 2.6, 1.9), (-1.2, 2.7, 1.9), (1.6, 2.7, 1.9)): x, zz = r_*math.sin(a), c+r_*math.cos(a); K.lathe([(.2, 0), (.2, .2), (.16, .24), (.16, .5), (0, .5)], x, 21.12, zz, 'y', 14, 'grey'); K.box(.3, .24, .3, x, 21.7, zz, .03, 'grey', RY(a)); K.cube(.2, .14, .03, x+.17*math.sin(a), 21.71, zz+.17*math.cos(a), 'glass', RY(a))
    for e in (.35, -.35):
        for f in (.35, -.35): K.rod((e+.1, 21.6, 1.5+f), (e*.6+.1, 22.8, 1.5+f*.6), .025, 5, 'grey')
    [K.tube([(.1+e*k, v, 1.5+f*k) for e, f in ((.35, .35), (-.35, .35), (-.35, -.35), (.35, -.35))], .016, 4, 'grey', closed=True) for v, k in ((22, .88), (22.4, .75), (22.8, .6))]
    K.lathe([(.36, 22.8), (.4, 22.9), (.4, 23.5), (.3, 23.75), (.15, 23.85), (0, 23.88)], .1, 0, 1.5, 'y', 26, 'grey'); K.plate([(.58*math.cos(t), .78*math.sin(t)) for t in [2*pi*k/20 for k in range(20)]], .05, m=T(-.5, 23.9, .2) @ RY(.4), c=0, mat='grey'); K.rod((-.5, 21.6, .1), (-.5, 23.5, .14), .06, 8, 'grey'); lines_on(K, arc(0, .9, 2.15, -.9, 1.7, 9), 21.62, every=1.0)
    # the walks, one over another: each a floor carried on brackets, its bulwark leant outboard on ribs
    W = P('Bridge_Walks'); W.crease = 34; out.append(W)
    def walk(edge, inner, y, h, lean=.14, flip=True):
        L_ = Line(edge)
        for s in (1, -1):
            e = two(edge, s); W.prism(e+(inner if s > 0 else [(-x, z) for x, z in inner][::-1])[::1], y-.09, y-.004, 'grey', top=False); W.prism(e+(inner if s > 0 else [(-x, z) for x, z in inner][::-1]), y-.005, y, 'deck', bottom=False); M = Matrix.Diagonal((s, 1, 1, 1)); W.push(M)
            n = max(3, round(L_.L/.5)); ts = [L_.L*i/n for i in range(n+1)]; F = [L_.frame(t, y) for t in ts]; g = lambda m, a, b: tuple(m @ Vector((0, a, b)))
            for o_, rev in ((0, 0), (-.04, 1)):
                V = [g(m, a, b+o_) for m in F for a, b in ((-.5, -.12), (0, 0), (h*.96, lean), (h, lean))]; W.add(V, [(4*i+j, 4*i+4+j, 4*i+5+j, 4*i+1+j)[::-1 if rev else 1] for i in range(n) for j in range(3)], 'grey')
            W.tube([g(m, h, lean-.02) for m in F], .04, 6, 'grey'); W.tube([g(m, .0, .02) for m in F], .035, 5, 'grey')
            k = max(2, round(L_.L/.62))
            for i in range(k+1):
                m = L_.frame(L_.L*min(.995, max(.005, i/k)), y)
                with W.at(m): W.loft([[(x_, a, b) for x_ in (-.02, .02) for a, b in ()] or [(x_, -.45, -.1), (x_, .02, .06), (x_, h*.9, lean+.05), (x_, h*.9, lean-.01), (x_, .0, .0)] for x_ in (-.02, .02)], 'grey', caps=True)
            for i in range(1, 2*k, 4): m = L_.frame(L_.L*i/2/k, y); W.beam(g(m, -.1, -.1), g(m, -.1, -1.2), .06, .16, 'grey')
            W.pop()
    sh_ = lambda a0, a1, r=4.5: arc(0, -6.2, r, a0, a1, 8)[::-1]
    walk([(6.0, -9.6), (7.3, -7.6), (7.9, -5.4), (5.5, .4), (3.3, 5.1)], [(2.9, 5.2), (3.1, 2.0), (4.3, -1), (4.5, -6), (4.2, -9.4)], 17.72, 1.05)
    walk([(4.6, -10.4), (5.7, -9.2), (5.75, -6.8), (4.8, -2.4), (3.4, 1.0)], [(3.0, 1.0), (3.9, -3.4), (4.4, -6.2), (3.9, -10.4)], 18.98, 1.0)
    walk([(4.3, -9.8), (5.3, -8.5), (5.45, -7.0), (5.0, -4.4), (4.1, -2.2)], [(3.6, -3.2), (4.4, -6.2), (4.0, -10.0)], 20.92, .98)
    for s in (1, -1):
        for x, z, v, a in ((5.9, -6.6, 17.72, 1.5), (6.3, -3.0, 17.72, 1.2), (5.0, 1.0, 17.72, .8), (5.4, -7.6, 18.98, 1.5), (5.0, -7.9, 20.92, 1.5)): target_post(W, s*min(x, 5.6), v, z, s*a)
        fn.big_glasses(W, s*6.3, 17.72, -6.6, s*1.6); fn.big_glasses(W, s*4.9, 18.98, -8.9, s*1.9); voicepipes(W, s*4.3, 17.72, 1.4, s*.9, 3, 1.1); W.stairs((s*5.0, 17.72, -9.0), (s*4.8, 18.98, -7.6), .6)
        W.lathe([(.16, 0), (.16, .7), (.3, .74), (.34, 1.0), (.3, 1.26), (0, 1.3)], s*4.8, 20.92, -8.8, 'y', 18, 'grey'); W.box(.5, .5, .6, s*4.55, 21.5, -9.5, .05, 'dark')


# ---- the tower over them, its platforms and its two directors --------------------------------------------------------------------------------
ZT, RT = -6.2, 4.55
SHK = 2.36                                                                          # where the round of her front gives way to the flat plates of her after side
SH_ = mirror([(3.25, ZT-3.45), (3.4, ZT-3.05)]+[(RT*math.sin(a), ZT-RT*math.cos(a)) for a in [lerp(pi-SHK+.08, pi-.0001, i/40) for i in range(41)]])
def on_shaft(a):
    """A frame on her trunk's plate, `a` round from ahead to port: on the round of it, or on the flat of her back."""
    q = (a+pi) % (2*pi)-pi; return T(0, 0, ZT) @ RY(a) if abs(q) < SHK-.1 else T(math.copysign(min(3.0, max(0, (pi-abs(q))*3.3)), q), 0, ZT-3.45+RT) @ RY(pi) @ T(0, 0, 2*RT-RT) if False else T(math.copysign(min(2.8, (pi-abs(q))*3.3), q), 0, ZT-3.45) @ RY(pi) @ T(0, 0, -RT)
def tower(out):
    B = P('Tower'); B.crease = 34; out.append(B); B.prism(SH_, 17.4, 28.6, 'grey', bottom=False)
    for v in (19.0, 21.2, 23.0, 26.4): B.tube([(x*1.001, v, ZT+(z-ZT)*1.001) for x, z in SH_], .02, 4, 'grey', closed=True)
    n = 14
    for i in range(n): a = 2*pi*(i+.5)/n; B.push(T(0, 0, 0) @ on_shaft(a)); B.cube(.12, 9.9, .03, 0, 22.45, RT, 'grey'); B.pop()
    for v, aa in ((22.4, (.25, .62, 1.0, 1.38, 1.75, 2.2, 2.7)), (21.0, (.05, .44, .82, 2.0, 2.5)), (26.6, (.3, .9, 1.5, 2.1))):
        for a in aa:
            for s in (1, -1): B.push(T(0, v, 0) @ on_shaft(s*a)); B.cube(.5, .36, .05, 0, 0, RT+.0, 'black'); B.tube([(-.27, -.2, RT+.03), (.27, -.2, RT+.03), (.27, .2, RT+.03), (-.27, .2, RT+.03)], .03, 4, 'grey', closed=True); B.cube(.62, .035, .2, 0, .24, RT+.08, 'grey'); B.pop()
    for a, y0, y1 in ((.35, 21.4, 24.6), (.95, 20.6, 24.6), (-.35, 21.4, 24.6), (1.25, 25.8, 28.9), (2.2, 18, 25), (-1.25, 25.8, 28.9)): ladder_(B, RT*math.sin(a), y0, y1, ZT+RT*math.cos(a), a)
    for s in (1, -1):                                                                # louvred openings in her after side
        for a in (2.25, 2.62): B.push(T(0, 19.9, 0) @ on_shaft(s*a) @ T(0, 0, RT-.02)); fn.louvre(B, 1.1, .95); B.pop()
        [(B.push(T(0, v, 0) @ on_shaft(s*a)), B.door(0, 0, RT-.02, 'z+', .66, 1.6), B.pop()) for a, v in ((1.5, 17.86), (1.35, 19.1), (1.55, 21.06), (1.9, 24.84))]
    # the lower platform: a ring round her with a gun's bay thrown out on each bow
    Y = 24.7; G = P('Tower_Gallery'); G.crease = 26; out.append(G); bay = [(1.3, -1.78), (1.9, -.75), (2.9, -.1), (4.1, .05), (5.3, -.35), (6.2, -1.25), (6.7, -2.5), (6.6, -3.8), (6.0, -5.1), (5.2, -6.2), (4.4, -7.1)]
    for s in (1, -1):                                                                # a gun's bay on each bow: one sweep of plate off her front and back into her side, highest where it meets her
        b = fn.bend([(x, 0, z) for x, z in bay], .5, 3) if False else [(x, 0, z) for x, z in bay]; e = side([(x, z) for x, _, z in b], s); inner = [(s*4.3, -7.3), (s*3.3, -6.0), (s*1.2, -2.6)]; f_ = e+(inner if s > 0 else [])
        o = [(s*x, z) for x, _, z in b]; fl = o+[(s*3.6, -6.9), (s*1.6, -3.2)]; fl = fl[::-1] if s > 0 else fl
        for m_, y0, y1 in (('grey', Y-.12, Y-.005), ('deck', Y-.006, Y)): G.prism(fl, y0, y1, m_, bottom=m_ == 'grey')
        n = len(o)-1; h = lambda k: 1.1+.62*abs(2*k/n-1)**2.6; top = [h(k) for k in range(n+1)]; dd = {(round(x, 3), round(z, 3)): top[k] for k, (x, z) in enumerate(o)}
        hh = lambda x, z: Y+min(((x-a)**2+(z-c)**2, v) for (a, c), v in dd.items())[1]
        G.wall(e, lambda x, z: Y-.12, hh, .05); G.tube([(x, hh(x, z), z) for x, z in e], .045, 6, 'grey')
        for k in range(1, n): x, z = o[k]; d = Vector((x-s*3.0, 0, z+4.2)).normalized(); G.beam((x-d.x*.07, Y, z-d.z*.07), (x-d.x*.07, Y+top[k]-.05, z-d.z*.07), .05, .07, 'grey')
        G.loft([[(s*3.0+(x-s*3.0)*k, v, -4.2+(z+4.2)*k) for x, z in (o if s < 0 else o[::-1])] for k, v in ((.62, Y-1.15), (.66, Y-.95), (.93, Y-.3), (.97, Y-.12))], 'grey', caps=True)
        big = (s*5.0, Y, -4.9); fn.big_glasses(G, *big, s*1.4); ready_box(G, s*3.2, Y, -1.05, .8, .6, .4, s*2.6); target_post(G, s*2.3, Y, -1.15, s*.3); G.lathe([(.09, 0), (.07, .5), (.07, 1.0), (.1, 1.05), (0, 1.1)], s*6.1, Y, -4.2, 'y', 10, 'grey')
        G.beam((s*5.9, Y+.75, -.75), (s*7.3, Y+1.15, .5), .07, .07, 'grey'); G.rod((s*7.3, Y+1.15, .5), (s*6.3, Y+.1, -1.3), .03, 5, 'grey')
    w = arc(0, ZT, RT+.62, pi-.33, pi+.33, 8); G.prism(w+[(x*.86, ZT+(z-ZT)*.86) for x, z in w[::-1]], Y-.1, Y, 'grey'); lines_on(G, w, Y, every=.7)          # between them only a railed ledge
    # the upper platform: a flat front between two long straight bows, flared plates at their ends, then the square house of her after side carried up through it
    T_ = P('Tower_Platform'); T_.crease = 12; out.append(T_); Y = 27.95; R_ = Y+1.55
    FW = [(4.55, -7.4), (4.85, -5.5), (3.75, -3.3), (2.35, -1.15), (1.0, .35)]; o = mirror(FW); q = lambda e, y: [(x*e, y, ZT-.6+(z-ZT+.6)*e) for x, z in o]
    fw = [(x, z) for x, _, z in q(.975, 0)]; lip = [(x, z) for x, _, z in q(1.0, 0)]; T_.prism(fw, Y-.14, Y-.02, 'grey'); T_.prism([(x, z) for x, _, z in q(.965, 0)], Y-.03, Y, 'deck', bottom=False)
    T_.wall(fw, lambda x, z: Y-.14, lambda x, z: R_-.26, .06); T_.wall(lip, lambda x, z: R_-.3, lambda x, z: R_, .09); T_.tube([(x, R_, z) for x, z in lip], .04, 6, 'grey'); T_.tube([(x*1.002, Y-.1, z) for x, z in fw], .035, 4, 'grey')
    for a, b_ in zip(fw, fw[1:]):                                                    # the row of lugs along her front, the joints of her plates
        m = max(1, round(math.dist(a, b_)/.55)); w = math.atan2(-(b_[1]-a[1]), b_[0]-a[0])+pi
        for j in range(m): T_.box(.1, .12, .1, lerp(a[0], b_[0], (j+.5)/m), R_-.48, lerp(a[1], b_[1], (j+.5)/m), .01, 'dark', RY(w))
    T_.lathe([(RT-.03, Y-.9), (RT+.35, Y-.12)], 0, 0, ZT, 'y', 64, 'grey')
    HA = [(4.5, -11.1), (4.62, -9.9), (4.55, -7.4)]; ho = [(4.45, -11.15), (4.62, -10.7), (4.62, -7.3), (-4.62, -7.3), (-4.62, -10.7), (-4.45, -11.15)]
    T_.prism(ho, 25.5, Y+.3, 'grey', bottom=True); T_.prism([(x*.985, z) for x, z in ho], Y+.28, Y+.32, 'deck', bottom=False)
    w = [(5.45, -6.5), (4.62, -7.45), (4.62, -10.7), (4.45, -11.15), (-4.45, -11.15), (-4.62, -10.7), (-4.62, -7.45), (-5.45, -6.5)][::-1]; T_.wall(w, lambda x, z: Y+.25, lambda x, z: R_+.22, .06); T_.tube([(x, R_+.22, z) for x, z in w], .05, 6, 'grey')
    for x in (-3.4, -1.1, 1.1, 3.4): T_.push(T(x, 26.95, -11.15) @ RY(pi)); T_.port(0, 0, 0, 'z+', .2); T_.pop(); T_.cube(.06, 2.7, .05, x+1.1, 26.9, -11.15, 'grey')
    T_.cube(9.0, .05, .07, 0, Y+.32, -11.16, 'grey'); T_.cube(8.9, .04, .05, 0, 25.9, -11.16, 'grey')
    for k in range(7): T_.beam((-2.1+.42*k, 25.35, ZT-3.5), (-2.25+.42*k, 24.2, ZT-3.5), .1, .07, 'grey'); T_.lathe([(.1, 0), (.1, .2), (0, .24)], -2.1+.42*k, 25.3, ZT-3.5, 'y', 8, 'grey')
    for s in (1, -1):
        # the flared plate where the two meet; the gun's tub on her quarter, hung on a deep web off the house
        T_.beam((s*4.7, R_-.05, -6.1), (s*5.5, R_+.1, -6.45), .5, .05, 'grey'); x, z, r, v = 6.05, -8.6, 1.5, 26.75; ring = side([(4.5, -10.25), (5.4, -10.05)]+[(x+r*math.cos(a), z+r*math.sin(a)) for a in [lerp(-1.25, 1.25, k/18) for k in range(19)]]+[(5.4, -7.15), (4.5, -6.95)], s)
        T_.prism(ring, v-.14, v-.01, 'grey'); T_.prism(ring, v-.012, v, 'deck', bottom=False); T_.wall(ring, lambda x, z: v-.14, lambda x, z: v+1.35, .05); T_.tube([(x, v+1.35, z) for x, z in ring], .045, 6, 'grey'); T_.tube([(x, v+.5, z) for x, z in ring], .02, 4, 'grey')
        for k in (-1.3, 1.3): T_.loft([[(s*4.55, v-.1, z+k-.07), (s*4.55, 25.6, z+k-.07), (s*7.0, v-.1, z+k*.7-.07)], [(s*4.55, v-.1, z+k+.07), (s*4.55, 25.6, z+k+.07), (s*7.0, v-.1, z+k*.7+.07)]], 'grey', caps=True)
        T_.loft([[(s*4.5, 25.55, z-1.25), (s*6.9, v-.14, z-.9), (s*4.5, v-.14, z-1.25)], [(s*4.5, 25.55, z+1.25), (s*6.9, v-.14, z+.9), (s*4.5, v-.14, z+1.25)]], 'grey', caps=True)
        T_.box(1.15, 1.05, .8, s*1.75, Y+.6, -1.05, .22, 'grey', RY(-s*.3)); fn.big_glasses(T_, s*3.35, Y, -3.9, s*.9); target_post(T_, s*2.6, Y, -2.6, s*.7); stand_box(T_, s*3.75, Y, -4.9, s*1.2); ready_box(T_, s*3.9, Y, -6.2, .9, .7, .4, s*pi/2); pelorus(T_, s*.5, Y, -.7)
        T_.lathe([(.05, 0), (.03, 1.9), (0, 1.9)], s*.9, R_-.1, .2, 'y', 6, 'rail'); fn.big_glasses(T_, s*3.3, Y+.32, -9.9, s*2.2); ready_box(T_, s*1.3, Y+.32, -10.6, 1.1, .7, .45, 0); ladder_(T_, s*2.9, Y-1.0, R_, -1.95, s*.7, .4)
        T_.rod((s*3.9, Y+.3, -10.4), (s*3.9, Y+3.0, -10.4), .07, 8, 'grey'); [T_.beam((s*3.9-.3, Y+v_, -10.4), (s*3.9+.3, Y+v_, -10.4), .05, .05, 'grey') for v_ in (1.9, 2.2, 2.5)]; T_.beam((s*3.9-.95, Y+3.0, -10.4), (s*3.9+.95, Y+3.0, -10.4), .1, .26, 'grey')
    T_.beam((5.2, 27.3, -9.7), (7.6, 27.5, -9.3), .5, .6, 'grey'); T_.loft([[(7.3, 27.2, -9.7), (7.3, 27.75, -9.7), (7.5, 27.75, -9.1), (7.5, 27.2, -9.1)], [(18.1, 29.0, -4.2), (18.1, 29.15, -4.2), (18.2, 29.15, -3.95), (18.2, 29.0, -3.95)]], 'grey', caps=True); stay(T_, (4.0, 33.6, -9.5), (17.6, 29.1, -4.2)); stay(T_, (18.0, 29.0, -4.1), (13.4, 9.9, -2.0))
    # the plain drum the directors stand on; the collar at its head on its row of knees
    T_.lathe([(3.22, Y), (3.22, 30.1), (3.24, 30.12), (3.24, 30.62), (3.62, 30.64), (3.62, 30.78), (3.05, 30.8), (3.05, 31.06), (0, 31.06)], 0, 0, ZT, 'y', 76, 'grey')
    for i in range(30):
        T_.push(T(0, 0, ZT) @ RY(2*pi*(i+.5)/30)); T_.loft([[(k, 30.08, 3.2), (k, 30.63, 3.2), (k, 30.63, 3.58)] for k in (-.03, .03)], 'grey', caps=True); T_.cube(.16, .09, .05, 0, 30.93, 3.05, 'dark'); T_.pop()
    for a in (.35, 1.0, 1.7, 2.4): [(T_.push(T(0, 29.35, ZT) @ RY(k*a)), T_.cube(.42, .1, .04, 0, 0, 3.22, 'black'), T_.cube(.5, .04, .12, 0, .1, 3.25, 'grey'), T_.pop()) for k in (1, -1)]
    ladder_(T_, 3.22*math.sin(1.1), Y, 30.7, ZT+3.22*math.cos(1.1), 1.1)


def brow(p, w, n, y0, y1, z, d, glass):
    """The brow of a director: curved ribs over its openings, from its face out and back to its roof, a shutter or a dark pane between each pair."""
    A_ = [pi/2*k/7 for k in range(8)]; pr_ = lambda e: [(y0+(y1-y0)*math.sin(a)*1.0, z+d*math.cos(a)**.8*e+.02) for a in A_[:-1]]+[(y1, z-.25)]; g = w/n
    q = pr_(.72); m = 'grey'
    p.add([(x, y, c) for y, c in q for x in (-w/2, w/2)], [(2*k, 2*k+1, 2*k+3, 2*k+2) for k in range(len(q)-1)], m); p.add([(-w/2, y0, z), (w/2, y0, z), (w/2, q[0][0], q[0][1]), (-w/2, q[0][0], q[0][1])], [(3, 2, 1, 0)], m)
    for i in range(n+1):
        x = -w/2+g*i; e = pr_(1.0); b_ = .09; r = [(y0, z-.05)]+e+[(y1, z-.3), (y0, z-.3)]; p.loft([[(x+k, y, c) for y, c in r] for k in (-b_, b_)], 'grey', caps=True)
    for i in range(n):
        x = -w/2+g*(i+.5); e = pr_(.78)[1:6 if glass else 4]
        if glass: p.add([(x+k*(g/2-.15), y, c) for y, c in e for k in (-1, 1)], [(2*k, 2*k+1, 2*k+3, 2*k+2) for k in range(len(e)-1)], 'black')
        else: y, c = e[1]; p.lathe([(.11, -.05), (.11, .05), (.07, .06), (0, .05)], x, y+.05, c, 'z', 12, 'dark'); p.cube(g-.3, .03, .03, x, e[0][0], e[0][1]+.01, 'grey')


def director_(p, B_, foot, y0, y1, r):
    """A director's house: flat plates and sharp edges, a chamfered plate each side of a flat face, its foot drawn in to the roller path."""
    o = mirror(B_); k = lambda e, y: [(x*e, y, ZT+(z-ZT)*e) for x, z in o]; p.loft([k(foot, y0-.32), k(1, y0)], 'grey', caps=True); p.prism(o, y0, y1, 'grey', bottom=False, top=True); p.prism([(x*1.012, ZT+(z-ZT)*1.012) for x, z in o], y1-.06, y1+.03, 'grey')
    for a, c in zip(o, o[1:]):                                                       # the laps at her corners, a joint up the middle of the long plates
        p.cube(.07, y1-y0, .07, a[0], (y0+y1)/2, a[1], 'grey')
        if math.dist(a, c) > 1.6: w = math.atan2(-(c[1]-a[1]), c[0]-a[0]); p.push(T((a[0]+c[0])/2, (y0+y1)/2, (a[1]+c[1])/2) @ RY(w)); p.cube(.05, y1-y0-.1, .035, 0, 0, 0, 'grey'); p.pop()


def tower_top(out):
    D_ = P('Tower_Top'); D_.crease = 8; out.append(D_)
    A1 = [(2.3, -10.35), (2.9, -9.3), (2.9, -5.5), (1.92, -4.2)]; director_(D_, A1, .93, 31.35, 33.68, 3.0); brow(D_, 3.6, 4, 32.84, 33.7, -4.2, .42, False)
    D_.box(6.3, .66, .42, 0, 31.88, -3.66, .015, 'white'); [D_.cube(.03, .68, .44, -3.15+6.3*i/6, 31.88, -3.66, 'grey') for i in range(7)]; [D_.beam((x, 31.88, -3.85), (x, 31.88, -4.25), .16, .16, 'grey') for x in (-1.4, 1.4)]                 # the long trough of her gunnery radar
    A2 = [(1.75, -9.85), (2.22, -8.9), (2.22, -6.0), (1.69, -4.6)]; director_(D_, A2, .86, 34.72, 36.98, 2.0); brow(D_, 3.2, 3, 36.08, 37.0, -4.6, .42, True)
    for s in (1, -1):
        # the square ears her rangefinders' arms come out of, a frame bolted under the lower pair
        D_.cube(1.15, 2.0, 1.5, s*3.35, 32.68, -9.05, 'grey'); D_.cube(1.19, .06, 1.54, s*3.35, 33.68, -9.05, 'grey'); D_.cube(.05, .8, .8, s*3.93, 32.65, -9.05, 'dark'); rf_arm(D_, s*3.9, s*7.65, 32.62, -9.05, .29)
        D_.tube([(s*4.02, 31.72, -9.75), (s*4.42, 31.72, -9.75), (s*4.42, 32.3, -9.75), (s*4.02, 32.3, -9.75)], .06, 4, 'grey', closed=True); D_.cube(.5, .07, .6, s*4.18, 31.7, -9.5, 'grey')
        D_.cube(.68, 1.5, 1.35, s*2.48, 36.22, -8.6, 'grey'); D_.cube(.72, .06, 1.39, s*2.48, 36.98, -8.6, 'grey'); D_.cube(.05, .62, .66, s*2.83, 36.2, -8.6, 'dark'); rf_arm(D_, s*2.8, s*5.15, 36.15, -8.6, .24)
        # on her sides: the door with its raised frame, a lamp under the roof's edge, the slanted rib off her brow, handrails
        for x, y, v, zz in ((2.9, 32.45, 33.25, -7.9), (2.22, 35.85, 36.6, -7.35)):
            D_.push(T(s*x, y, zz) @ RY(s*pi/2)); D_.box(.74, 1.9, .07, 0, 0, .02, .03, 'grey'); D_.box(.6, 1.74, .06, 0, 0, .06, .02, 'grey'); D_.port(0, .45, .08, 'z+', .13); D_.handwheel(.1, .2, -.1, .13, ax='z', mat='dark', knob=False); D_.pop()
            D_.lathe([(0, -.24), (.17, -.2), (.22, 0), (.17, .2), (0, .24)], s*(x+.14), v, zz+1.55, 'z', 14, 'white'); D_.beam((s*x, v-.02, zz+1.55), (s*(x+.14), v, zz+1.55), .07, .07, 'grey')
        for (a, c), y in (((A1[3], A1[2]), 32.86), ((A2[3], A2[2]), 36.1)): D_.beam((s*a[0], y, a[1]+.1), (s*c[0], y+.5, c[1]), .07, .2, 'grey')
        w = math.atan2(.53, -1.4); x, zz = s*2.05, -5.1; D_.beam((s*1.85, 36.05, -5.2), (x+s*.25, 36.05, -4.85), .1, .1, 'grey'); D_.lathe([(0, -.55), (.13, -.5), (.13, .1), (.17, .14), (.17, .5), (0, .55)], x+s*.3, 36.08, -4.75, 'x', 14, 'white')
        ladder_(D_, s*2.92, 31.2, 33.9, -6.3, s*pi/2, .36); ladder_(D_, s*2.24, 34.4, 37.1, -6.6, s*pi/2, .36)
    for x in (-1.1, 1.1): D_.push(T(x, 33.0, -10.35) @ RY(pi)); D_.port(0, 0, 0, 'z+', .17); D_.pop(); D_.push(T(x*.8, 36.3, -9.85) @ RY(pi)); D_.port(0, 0, 0, 'z+', .15); D_.pop()
    D_.cube(1.3, 1.5, .05, 0, 32.3, -10.37, 'grey'); D_.cube(1.1, 1.3, .05, 0, 35.9, -9.87, 'grey')
    # the lower one's flat roof with its rails out over the ears; the ring the upper one turns on
    w = mirror([(2.5, -10.45), (4.0, -9.85), (4.0, -8.2), (3.0, -7.6), (3.0, -5.5), (2.0, -4.35)]); D_.prism(w, 33.7, 33.76, 'deck'); lines_on(D_, w[:5], 33.76, every=.8); lines_on(D_, w[7:], 33.76, every=.8)
    D_.lathe([(2.35, 33.74), (2.35, 34.02), (2.1, 34.04), (2.1, 34.42), (0, 34.44)], 0, 0, ZT, 'y', 56, 'grey')
    for i in range(22): D_.push(T(0, 0, ZT) @ RY(2*pi*(i+.5)/22)); D_.loft([[(k, 34.0, 2.08), (k, 34.42, 2.08), (k, 34.0, 2.3)] for k in (-.025, .025)], 'grey', caps=True); D_.pop()
    lines_on(D_, [(1.65, -9.7), (2.05, -8.9), (2.05, -7.6)], 37.01, every=.8); lines_on(D_, [(-2.05, -7.6), (-2.05, -8.9), (-1.65, -9.7)], 37.01, every=.8)
    troughs(D_, 0, 37.65, -5.15, 3.5, 4, .46, 1, 37.0)


def troughs(p, x0, y, z, w, n, r, f, base):
    """A row of curved reflectors in one frame, open before (f 1) or abaft (f -1), each with its dipole, on a stand of light bars."""
    p.beam((x0-w/2, y-r-.05, z), (x0+w/2, y-r-.05, z), .09, .09, 'grey'); [p.beam((x0+k*w*.36, base, z), (x0+k*w*.36, y-r, z), .08, .08, 'grey') for k in (-1, 0, 1)]; c = [(y+r*math.sin(a), z-f*r*.7*math.cos(a)+f*.12) for a in [lerp(-pi/2, pi/2, k/10) for k in range(11)]]
    for e, m in ((0, 'grey'), (-.03, 'white')): p.add([(x0+k*w/2, y+(a-y)*(1+e), z+(b_-z)*(1+e)) for a, b_ in c for k in (-1, 1)], [((2*k, 2*k+1, 2*k+3, 2*k+2) if (f > 0) == (e < 0) else (2*k+1, 2*k, 2*k+2, 2*k+3)) for k in range(10)], m)
    for i in range(n+1):
        x = x0-w/2+w*i/n; p.loft([[(x+k, a, b_) for a, b_ in c] for k in (-.025, .025)], 'grey', caps=True); p.beam((x, y-r, z+f*.14), (x, y+r, z+f*.14), .05, .05, 'grey')
    for v in (-r, r): p.beam((x0-w/2, y+v, z+f*.14), (x0+w/2, y+v, z+f*.14), .06, .06, 'grey')
    for i in range(n): x = x0-w/2+w*(i+.5)/n; p.rod((x, y, z-f*r*.55), (x, y, z+f*.06), .025, 5, 'dark'); p.rod((x, y-.24, z+f*.06), (x, y+.24, z+f*.06), .025, 5, 'dark'); p.rod((x-.2, y, z+f*.06), (x+.2, y, z+f*.06), .018, 4, 'dark')


def foremast(out):
    M = P('Foremast'); M.crease = 40; out.append(M); z = -7.0; M.lathe([(.75, 36.9), (.75, 37.2), (.5, 37.5), (.42, 38.0), (.36, 41.0), (.3, 43.4), (.3, 44.9), (.42, 44.95), (.42, 45.25), (.2, 45.5), (.12, 45.6), (.08, 50.4), (0, 50.4)], 0, 0, z, 'y', 24, 'grey')
    ladder_(M, 0, 37.4, 44.0, z-.42, pi, .36)
    for v, r in ((39.0, .42), (40.2, .4), (42.0, .36)): M.lathe([(r, -.08), (r+.03, 0), (r, .08)], 0, v, z, 'y', 20, 'grey')
    # the surface radar's cabin on its bracket, before the pole; the small dipoles abaft it
    M.tube(fn.bend([(0, 40.2, z+.3), (0, 40.2, z+1.35), (0, 41.05, z+1.35)], .3), .13, 9, 'grey'); M.lathe([(.5, 41.0), (.5, 41.1), (0, 41.1)], 0, 0, z+1.35, 'y', 24, 'grey'); M.box(.5, .55, .5, -.0, 41.4, z+1.35, .06, 'grey'); M.loft([[(x, 41.75+y, z+1.5) for x, y in ((-.62, 0), (.62, 0), (.62, .45), (-.62, .45))], [(x, 41.75+y, z+1.95) for x, y in ((-.7, -.05), (.7, -.05), (.7, .5), (-.7, .5))]], 'grey', caps=True)
    M.beam((0, 42.3, z), (-.9, 42.9, z+.7), .1, .1, 'grey'); M.plate([(-.4, -.75), (.4, -.75), (.4, .75), (-.4, .75)], .06, m=T(-.95, 42.3, z+.9) @ RY(-.4) @ RX(.25), c=0, mat='grey')
    for v, l, k in ((39.3, 1.3, 5), (40.9, 1.5, 3)):
        M.rod((0, v, z-.3), (0, v, z-.3-l), .04, 6, 'grey'); [M.rod((-.45, v, z-.5-l*i/k), (.45, v, z-.5-l*i/k), .018, 4, 'grey') for i in range(k)]; [M.rod((0, v-.4, z-.5-l*i/k), (0, v+.4, z-.5-l*i/k), .018, 4, 'grey') for i in range(k)]
    M.beam((0, 38.5, z-.3), (0, 38.5, z-1.5), .5, .08, 'grey'); [M.beam((x, 38.5, z-1.4), (x, 41.6, z-1.4), .05, .05, 'grey') for x in (-.22, .22)]; [M.rod((-.22, 38.7+.3*i, z-1.4), (.22, 38.7+.3*i, z-1.4), .016, 4, 'grey') for i in range(10)]
    # the yard, its foot-ropes and the stubby aerials at its ends, the head with its little railed top
    Y = 43.15; M.lathe([(.05, -4.16), (.11, -1.5), (.13, 0), (.11, 1.5), (.05, 4.16)], 0, Y, z+.35, 'x', 12, 'grey'); [M.rod((s*1.6, Y, z+.35), (0, Y-1.1, z+.15), .045, 6, 'grey') for s in (1, -1)]; [M.rod((s*x, Y-.55, z+.35), (s*x, Y+.65, z+.35), .022, 5, 'grey') for s in (1, -1) for x in (4.1, 3.3, 2.4)]; [wire(M, (s*4.1, Y-.05, z+.35), (s*.4, Y-.05, z+.35), .45) for s in (1, -1)]
    [M.rod((s*4.1, Y+.1, z+.35), (s*4.1, Y+.1, z+1.0), .018, 4, 'grey') for s in (1, -1)]; o = C(0, z, .95, 20); deck_plate(M, o, 43.75, .06); M.rail([(x, 43.75, q) for x, q in o], 1.0, 3, .6, closed=True); [M.rod((.9*math.sin(a), 43.7, z+.9*math.cos(a)), (.3*math.sin(a), 42.9, z+.3*math.cos(a)), .03, 5, 'grey') for a in (.8, 2.3, 3.9, 5.4)]
    for s in (1, -1): M.beam((s*.3, 44.2, z), (s*1.9, 44.6, z-.2), .05, .06, 'grey'); M.ring(.2, .02, s*1.95, 44.85, z-.2, 'z', 14, 4, 'grey'); M.lathe([(.12, 0), (.12, .2), (0, .26)], s*1.35, 44.5, z-.15, 'y', 10, 'grey')
    for v, w in ((47.2, 1.75), (48.85, 1.85), (48.05, 1.1)):
        M.rod((-w, v, z), (w, v, z), .03, 6, 'grey'); [M.rod((x*w, v, z-.35), (x*w, v, z+.35), .014, 4, 'grey') for x in (-1, -.72, -.44, .44, .72, 1)]
    for s in (1, -1): M.rod((s*1.0, 47.2, z), (s*1.0, 48.85, z), .018, 4, 'grey')
    for x in (-.42, .42): M.rod((x, 49.7, z), (x, 50.35, z), .016, 4, 'grey')
    M.rod((-.45, 50.0, z), (.45, 50.0, z), .02, 5, 'grey'); [M.rod((-.1, 45.8+.35*i, z), (.1, 45.8+.35*i, z), .013, 4, 'grey') for i in range(5)]


# ---- mast and funnel in one -----------------------------------------------------------------------------------------------------------------------------
ZM = -29.5
def rr(hw, hl, r, n=7):
    """A rounded oblong, port half first from aft: (x, t) with t from -hl to hl."""
    q = [(hw-r+r*math.sin(a), -hl+r-r*math.cos(a)) for a in [pi/2*i/n for i in range(n+1)]]; q += [(x, -t) for x, t in q[::-1]]; return q+[(-x, t) for x, t in q[::-1]]


FS = [((11.2, -27.4), (11.2, -38.4), 4.9, 1.6), ((13.2, -27.6), (13.2, -38.2), 4.35, 1.5), ((15.6, -27.9), (15.4, -38.0), 3.6, 1.3), ((18.0, -28.4), (16.8, -38.1), 3.05, 1.1), ((20.3, -29.4), (17.9, -38.45), 2.8, 1.0), ((22.4, -31.2), (18.9, -39.1), 2.7, .95), ((23.9, -33.4), (19.9, -39.9), 2.64, .9), ((24.75, -35.5), (20.75, -40.6), 2.6, .88), ((24.95, -36.55), (21.15, -40.95), 2.56, .86)]
def fring(i, e=0.0, out=0.0):
    """Station i of the trunk as a ring: its fore edge, its after edge, its half breadth; `e` outward, `out` on along the trunk."""
    (ya, za), (yb, zb), w, r = FS[i]; a, b = Vector((0, ya, za)), Vector((0, yb, zb)); u = (a-b); hl = u.length/2; u.normalize(); c = (a+b)/2; nrm = Vector((1, 0, 0)).cross(u); nrm = nrm if nrm.y > 0 else -nrm; c += nrm*out; return [(x, c.y+u.y*t, c.z+u.z*t) for x, t in rr(w+e, hl+e, r)]


def mack(out):
    A = P('Funnel'); A.crease = 38; out.append(A); rings = [fring(i) for i in range(len(FS))]; A.loft(rings[:7], 'grey', caps=False); A.loft([fring(6, .02), fring(7, .02), fring(8, .02)], 'black', caps=False); A.tube(fring(6, .03), .07, 6, 'black', closed=True); A.tube(fring(8, .05), .1, 8, 'black', closed=True); A.loft([fring(8, -.08), fring(7, -.1)], 'black', caps=False); A.loft([fring(7, -.12), fring(7, -.12, -.05)], 'black', caps=True)
    for i in (1, 2, 3, 4, 5): A.tube(fring(i, .006), .022, 4, 'grey', closed=True)
    # the gratings over her mouth: bars both ways in squares, one frame within another, as the picture has them
    (ya, za), (yb, zb), w, r = FS[8]; a, b = Vector((0, ya, za)), Vector((0, yb, zb)); u = (a-b); hl = u.length/2; u.normalize(); c = (a+b)/2; N = Vector((1, 0, 0)).cross(u); N = N if N.y > 0 else -N; at = lambda x, t, o=.12: tuple(c+u*t+N*o+Vector((x, 0, 0)))
    for x in (-1.9, -1.15, -.4, .4, 1.15, 1.9): A.beam(at(x, -hl+.1), at(x, hl-.1), .11, .13, 'black')
    for i in range(7): t = lerp(-hl+.35, hl-.35, i/6); A.beam(at(-w+.1, t, .14), at(w-.1, t, .14), .11, .13, 'black')
    for q in (-.52, .52):                                                            # two sets of leaves, a pale frame laid on the middle of each
        for x0 in (-1.25, 0, 1.25): A.tube([at(x0+x*.5, hl*q+t*hl*.36, .22) for x, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .045, 4, 'dark', closed=True)
        A.tube([at(x*.34, hl*q+t*hl*.24, .3) for x, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .05, 4, 'grey', closed=True); A.beam(at(-.55, hl*q, .3), at(.55, hl*q, .3), .07, .07, 'grey')
    A.beam(at(-w+.1, 0, .2), at(w-.1, 0, .2), .24, .2, 'dark')
    for s in (1, -1): A.rail([at(s*(w+.3), t, 0) for t in (-hl, -hl/3, hl/3, hl)], .8, 2, 1.4); [A.beam(at(s*w, t, 0), at(s*(w+.34), t, 0), .06, .06, 'grey') for t in (-hl+.1, 0, hl-.1)]
    A.beam((-3.5, 20.85, -41.0), (3.5, 20.85, -41.0), .16, .14, 'grey')
    # under the overhang: the bracket, its open webs, the slatted intake below it
    for x in (-1.9, -.65, .65, 1.9): A.beam((x, 17.2, -38.3), (x, 20.6, -40.5), .14, .3, 'grey'); A.beam((x, 18.7, -39.2), (x, 19.2, -38.6), .08, .2, 'grey')
    A.push(T(0, 16.55, -38.12) @ RY(pi) @ RX(-.16)); fn.louvre(A, 3.8, 1.5, 6, d=.3); [A.cube(.1, 1.55, .34, x, 0, .14, 'grey') for x in (-.95, 0, .95)]; A.pop()
    A.lathe([(1.15, 17.6), (.85, 18.0), (.62, 18.8), (.62, 19.5), (1.0, 20.0), (1.25, 20.5)], 0, 0, -40.35, 'y', 30, 'grey')
    for s in (1, -1):                                                                # the long ducts up her side and over with it, their straps; ladders, doors, vents
        for o, r_ in ((.34, .17), (.58, .1), (.72, .07)):
            pts = []
            for i in range(0, 7): (ya, za), (yb, zb), w, _ = FS[i]; pts.append((s*(w+r_*.5), lerp(ya, yb, o), lerp(za, zb, o)))
            A.tube(fn.bend(pts, .5, 3), r_, 9, 'grey')
            for k in range(1, 6): (ya, za), (yb, zb), w, _ = FS[k]; A.box(.12, .12, r_*2+.16, s*(w+r_*.4), lerp(ya, yb, o), lerp(za, zb, o), .02, 'dark')
        A.door(s*4.9, 11.45, -33.5, 'x+' if s > 0 else 'x-', .7, 1.7); A.door(s*4.85, 11.45, -29.8, 'x+' if s > 0 else 'x-', .7, 1.7); A.box(1.4, 2.0, 1.6, s*4.6, 12.3, -26.6, .06, 'grey'); ladder_(A, s*3.9, 11.5, 15.2, -36.4, s*(pi/2+.1))
        A.locker(s*3.0, 11.35, -26.3, 1.2, 1.9, .7, 0, 'grey'); A.beam((s*2.9, 16.0, -30.6), (s*2.9, 16.5, -32.4), .1, .2, 'grey')
    # the round mast before it
    M = P('Mack'); M.crease = 36; out.append(M); M.lathe([(4.2, 11.2), (3.6, 12.6), (2.95, 14.6), (2.5, 16.8), (2.28, 19.2), (2.2, 20.6), (2.2, 24.35)], 0, 0, ZM, 'y', 60, 'grey'); [M.ring(r+.01, .02, 0, v, ZM, 'y', 56, 4, 'grey') for v, r in ((19.2, 2.28), (21.2, 2.2), (22.8, 2.2))]
    for v, a in ((22.2, .5), (22.2, -.5), (20.4, .15), (17.6, .0), (17.6, .8), (17.6, -.8), (23.6, 1.3), (23.6, -1.3)): M.push(T(0, v, ZM) @ RY(a)); M.port(0, 0, {17.6: 2.43}.get(v, 2.19), 'z+', .16); M.pop()
    M.push(T(0, 0, ZM) @ RY(.95)); M.door(0, 19.95, 2.2, 'z+', .66, 1.7); M.pop(); M.push(T(0, 0, ZM) @ RY(-.95)); M.door(0, 19.95, 2.2, 'z+', .66, 1.7); M.pop(); ladder_(M, .3, 19.9, 25.0, ZM+2.19, .1); ladder_(M, 0, 14.5, 19.7, ZM+2.55, 0)
    Y = 19.8; o = C(0, ZM+.15, 2.95, 48); deck_plate(M, o, Y, .1); lines_on(M, arc(0, ZM+.15, 2.85, pi-1.1, pi+1.1, 10), Y, every=.9)
    for s in (1, -1):                                                                # the lamps' pans on her bows, the lower pair on her quarters, each on its two struts
        for x, z, v, r in ((4.75, -27.3, Y, 1.75), (4.95, -31.2, 18.35, 1.62)):
            M.lathe([(r*.55, -.55), (r-.05, -.12), (r-.05, 0), (0, 0)], s*x, v, z, 'y', 40, 'grey'); M.lathe([(r-.06, 0), (0, .003)], s*x, v, z, 'y', 36, 'deck'); light_wall(M, C(s*x, z, r, 36), v-.06, 1.12, True); M.prism(side([(1.6, z-.8), (x-.5, z-r*.85), (x-.5, z+r*.85), (1.6, z+.8)], s), v-.12, v-.01, 'grey')
            for q in (-.65, .65): M.rod((s*(x+.3), v-.3, z+q), (s*2.3, v-3.4, lerp(z, ZM, .5)+q*.5), .1, 8, 'grey')
            M.rod((s*(x-.4), v-.3, z), (s*2.2, v-1.9, lerp(z, ZM, .4)), .07, 7, 'grey')
        LAMPS.append((s*4.75, Y+.03, -27.3, s)); target_post(M, s*4.95, 18.37, -31.2, s*1.3); M.beam((s*2.2, 24.0, ZM+.8), (s*4.4, 24.35, ZM+1.6), .3, .25, 'grey')
    # the gallery round her head, drawn out aft over the trunk
    Y = 25.5; H_ = P('Mack_Head'); H_.crease = 26; out.append(H_); o = mirror([(4.45, -34.7), (4.75, -33.6), (4.85, -31.6), (4.8, -30.2), (4.6, -29.0), (4.15, -28.0), (3.4, -27.2), (2.4, -26.65), (1.2, -26.4)]); H_.prism(o, Y-.16, Y-.02, 'grey'); H_.prism(o, Y-.03, Y, 'deck', bottom=False); e = o+[o[0]]
    H_.wall(e, lambda x, z: Y-.16, lambda x, z: Y+1.12, .06); H_.tube([(x, Y+1.12, z) for x, z in o], .045, 6, 'grey', closed=True); M.lathe([(2.2, 24.3), (2.2, 25.5)], 0, 0, ZM, 'y', 60, 'grey', caps=False) if False else M.lathe([(2.2, 24.3), (2.2, 25.45)], 0, 0, ZM, 'y', 60, 'grey')
    for a, b_ in zip(e, e[1:]):
        m = max(2, round(math.dist(a, b_)/1.1)); [H_.cube(.05, 1.2, .05, lerp(a[0], b_[0], j/m), Y+.48, lerp(a[1], b_[1], j/m), 'grey') for j in range(m)]
    # soot over her after plates, and the trunk's casing carried up to the gallery behind the mast
    H_.cube(8.95, 1.26, .03, 0, Y+.48, -34.75, 'black'); H_.prism([(2.3, -33.7), (2.3, -30.4), (-2.3, -30.4), (-2.3, -33.7)][::-1], 23.9, Y-.1, 'grey'); H_.cube(4.5, 1.3, .03, 0, 24.75, -33.72, 'black'); [H_.cube(.06, 1.24, .05, x, Y+.48, -34.76, 'dark') for x in (-3, -1, 1, 3)]
    for s in (1, -1): H_.add([(s*(4.47+k*.1), v, -34.7+k*.37) for k in (0, 3) for v in (Y-.15, Y+1.1)], [(0, 1, 3, 2) if s < 0 else (2, 3, 1, 0)], 'black')
    for a in (0, .8, -.8, 1.57, -1.57): H_.push(T(0, 0, ZM) @ RY(a)); H_.loft([[(k, Y-.15, 2.15)]+[(k, Y-.15-1.7*math.cos(t)**1.6*1.0, 2.15+(1.75 if abs(a) < 1 else 2.1)*(1-math.cos(t))+.1*math.sin(t)) for t in [pi/2*q/8 for q in range(1)]]+[(k, Y-.15-1.7*(1-math.sin(t)), 2.15+1.9*(1-math.cos(t))) for t in [pi/2*q/8 for q in range(9)]] for k in (-.05, .05)], 'grey', caps=True); H_.pop()            # the curved webs under her gallery
    for s in (1, -1): H_.beam((s*1.9, Y-.3, -31.2), (s*3.6, Y-.3, -34.2), .16, .28, 'grey'); target_post(M, s*3.5, Y, -28.6, s*.8); fn.big_glasses(M, s*3.7, Y, -31.0, s*1.6); ready_box(M, s*3.9, Y, -32.6, .9, .7, .4, s*pi/2); flagbag(M, s*1.6, Y, -34.0, 1.4); M.beam((s*4.7, Y+.5, -29.4), (s*6.3, Y+.8, -28.9), .1, .14, 'grey'); M.lathe([(.1, 0), (.14, .2), (.1, .35), (0, .4)], s*6.3, Y+.8, -28.9, 'y', 10, 'grey')
    # the after director: flat plates on a studded ring, the round of its radar's housing athwart its roof
    z = ZM; M.lathe([(1.75, Y), (1.75, Y+.95), (2.15, Y+1.0), (2.15, Y+1.16), (1.9, Y+1.2), (1.9, Y+1.5), (0, Y+1.5)], 0, 0, z, 'y', 48, 'grey')
    for i in range(24): M.push(T(0, 0, z) @ RY(2*pi*(i+.5)/24)); M.cube(.1, .14, .07, 0, Y+1.3, 1.92, 'dark'); M.pop()
    ob = mirror([(1.35, z-1.75), (1.95, z-.95), (1.95, z+.7), (1.25, z+1.7)]); H_.prism(ob, Y+1.5, 29.02, 'grey'); H_.prism([(x*1.02, z+(q-z)*1.02) for x, q in ob], 28.96, 29.05, 'grey'); [H_.cube(.06, 2.0, .06, x, 28.0, q, 'grey') for x, q in ob]
    H_.push(T(0, 0, 2*z) @ Matrix.Diagonal((1, 1, -1, 1))) if False else None; ys = (28.35, 29.0)
    for i in range(5): x = -1.0+.5*i; H_.loft([[(x+k, 28.3, z-1.7), (x+k, 28.38, z-2.05), (x+k, 28.75, z-2.0), (x+k, 29.02, z-1.72)] for k in (-.06, .06)], 'grey', caps=True); i < 4 and H_.cube(.36, .46, .04, x+.25, 28.62, z-1.83, 'black')
    for s in (1, -1):
        H_.cube(.45, .9, .9, s*2.1, 28.35, z+.1, 'grey'); rf_arm(M, s*2.3, s*3.35, 28.35, z+.1, .16); H_.push(T(s*1.62, 27.95, z+1.18) @ RY(s*.61)); H_.box(.62, 1.5, .06, 0, 0, .03, .02, 'grey'); H_.port(0, .4, .07, 'z+', .12); H_.pop()
        M.lathe([(0, -.5), (.13, -.46), (.13, .46), (0, .5)], s*1.55, 28.3, z+1.75, 'x', 12, 'white'); M.beam((s*1.3, 28.3, z+1.5), (s*1.4, 28.3, z+1.75), .08, .08, 'grey')
    M.lathe([(0, -1.5), (.42, -1.46), (.52, -1.3), (.52, 1.3), (.42, 1.46), (0, 1.5)], 0, 29.42, z-.1, 'x', 28, 'grey'); [M.ring(.53, .02, x, 29.42, z-.1, 'x', 28, 4, 'grey') for x in (-.9, 0, .9)]; lines_on(M, [(-1.7, z-.6), (-1.7, z+.7), (-1.1, z+1.5)], 29.05, every=.7)
    H_.prism(mirror([(.8, z-.75), (.95, z-.3), (.95, z+.5), (.6, z+.85)]), 29.95, 30.03, 'grey'); ladder_(M, 0, 27.0, 30.0, z+1.72, 0, .36); troughs(M, 0, 30.56, z-.8, 2.9, 4, .43, -1, 29.0)
    # the mast: a plain pole, four flat fins at its foot widest a third of the way up, a pointed head
    M.lathe([(.28, 29.9), (.28, 34.0), (.25, 36.5), (.16, 36.95), (0, 37.45)], 0, 0, z, 'y', 24, 'grey')
    for a in range(4): H_.push(T(0, 0, z) @ RY(a*pi/2+pi/4)); H_.side([(.2, 32.6), (.42, 32.4), (.74, 31.3), (.46, 30.0), (.2, 30.0)], .07, 0, mat='grey'); H_.pop()
    M.lathe([(.05, -3.96), (.1, -1.4), (.12, 0), (.1, 1.4), (.05, 3.96)], 0, 33.9, z+.34, 'x', 12, 'grey'); [M.rod((s*1.5, 33.9, z+.3), (0, 32.9, z+.15), .04, 6, 'grey') for s in (1, -1)]; [M.rod((s*x, 33.4, z+.3), (s*x, 34.3, z+.3), .02, 5, 'grey') for s in (1, -1) for x in (3.9, 2.0)]; [M.lathe([(.11, 0), (.11, .2), (0, .26)], s*3.9, 34.0, z+.34, 'y', 10, 'grey') for s in (1, -1)]; M.rod((-3.9, 33.9, z+.34), (-4.8, 33.9, z+.34), .025, 5, 'grey')
    M.tube([(0, 33.1, z+.25), (0, 33.1, z+.95), (0, 36.3, z+.95), (0, 36.3, z+.2)], .05, 6, 'grey'); [M.rod((-.5, v, z), (.5, v, z), .03, 5, 'grey') for v in (35.0, 35.75)]
    M.rod((0, 35.9, z-.2), (0, 37.3, z-2.5), .045, 6, 'grey'); M.rod((0, 34.4, z-.2), (0, 37.3, z-2.5), .035, 6, 'grey'); M.rod((-.6, 37.3, z-2.5), (.6, 37.3, z-2.5), .03, 6, 'grey')
    # the air search aerial's flat panel: a frame, its netting, four dipoles standing off it
    y = 38.2; w, h = 2.35, 1.45; M.lathe([(.16, 37.2), (.16, 37.55), (0, 37.6)], 0, 0, z, 'y', 14, 'grey'); q = [(-w/2+.2, -h/2), (w/2-.2, -h/2), (w/2, -h/2+.2), (w/2, h/2-.2), (w/2-.2, h/2), (-w/2+.2, h/2), (-w/2, h/2-.2), (-w/2, -h/2+.2)]; M.tube([(a, y+b_, z+.3) for a, b_ in q], .05, 6, 'white', closed=True); M.plate(q, .02, m=T(0, y, z+.27), c=0, mat='white')
    [M.rod((-w/2, y-h/2+h*i/5, z+.31), (w/2, y-h/2+h*i/5, z+.31), .016, 4, 'grey') for i in range(1, 5)]; [M.rod((-w/2+w*i/8, y-h/2, z+.31), (-w/2+w*i/8, y+h/2, z+.31), .016, 4, 'grey') for i in range(1, 8)]
    for a in (-.9, -.3, .3, .9): M.rod((a, y-.45, z+.5), (a, y+.45, z+.5), .03, 5, 'dark'); M.rod((a, y, z+.3), (a, y, z+.5), .02, 4, 'grey')
    M.beam((0, 37.5, z), (0, 38.7, z+.18), .1, .12, 'grey')


# ---- the deck her boats and her after turret stand on, what is abaft the funnel -----------------------------------------------------------
UP = [(4.4, -63.9), (7.0, -60.6), (7.2, -52.0), (7.2, -44.6), (8.6, -38.0), (9.6, -35.6), (9.6, -26.4), (10.3, -22.4), (8.4, -16.6), (6.6, -13.2), (6.2, -11.0)]
SF = [(4.3, -63.5), (6.75, -60.4), (6.9, -52.0), (6.9, -44.4), (7.6, -38.6), (7.6, -20), (7.0, -15.4), (6.0, -12.8), (5.6, -11.0)]
def upper_deck(out):
    A = P('Upper_Deck'); A.crease = 34; out.append(A); o = mirror(SF); A.prism(o, SP-.3, U1-.05, 'grey', top=False, bottom=False); deck_plate(A, mirror(UP), U1, .1)
    for s in (1, -1):
        doors(A, SF[1], SF[2], SP+.15, (.3, .8), .7, 1.65, (s,)); doors(A, SF[4], SF[5], SP+.15, (.16, .45, .86), .7, 1.65, (s,)); doors(A, SF[3], SF[4], SP+.15, (.4,), .7, 1.65, (s,)); ports(A, SF[1], SF[2], SP+1.75, (.12, .55, .66), .18, (s,)); ports(A, SF[4], SF[5], SP+1.8, (.08, .3, .58, .7), .18, (s,)); ports(A, SF[2], SF[3], SP+1.8, (.2, .42, .8), .18, (s,)); doors(A, SF[2], SF[3], SP+.15, (.6,), .7, 1.65, (s,)); ports(A, SF[0], SF[1], SP+1.75, (.5,), .18, (s,))
        lines_on(A, two([(4.5, -63.7), (6.88, -60.5), (7.08, -52.0), (7.08, -44.8)], s), U1, every=1.6); lines_on(A, two([(9.48, -26.8), (10.18, -22.4), (8.3, -16.6), (6.5, -13.2)], s), U1, every=1.5)
        for x, z in ((7.15, -54.4), (7.15, -49.2)): nets(A, (s*(x+.35), z+1.2), (s*(x+.35), z-1.2), U1+.05, .8, .55)
        for z in (-36.0, -32.6, -29.2, -25.8, -22.6): x = 9.5 if z < -26 else 9.8; bracket(A, (s*7.6, z), (s*x, z), U1-.1, 1.3, .05)
        A.stairs((s*8.3, SP, -40.6), (s*8.0, U1, -37.6) if False else (s*8.3, U1, -37.9), .7); A.stairs((s*9.0, SP, -24.0), (s*9.0, U1, -21.0), .7) if False else None
        ready_box(A, s*6.3, U1, -46.0, 1.3, 1.0, .6, s*pi/2); mushroom(A, s*5.6, U1, -58.6, .5, .55); mushroom(A, s*3.0, U1, -61.4, .42, .5); A.locker(s*4.2, U1, -62.3, 1.1, .6, .8, 0, 'grey')
        A.box(1.0, 1.5, .6, s*7.2, SP+1.3, -56.6, .04, 'grey'); A.box(.8, 1.2, .5, s*7.2, SP+1.4, -47.6, .04, 'grey'); cowl(A, s*8.2, SP, -42.6, s*1.5, .36, 1.5); mushroom(A, s*8.4, SP, -50.2, .5, .5); mushroom(A, s*8.3, SP, -53.0, .42, .45); A.locker(s*9.3, SP, -47.2, 1.7, 1.15, 1.0, s*pi/2, 'grey')
        # a tall ventilator and the houses her after guns' crews have, outboard of her funnel
        A.box(2.6, 1.65, 1.8, s*7.5, U1+.82, -26.9, .05, 'grey'); A.cube(.7, .2, .03, s*7.5, U1+1.0, -25.98, 'dark'); A.locker(s*6.2, U1, -32.8, 2.0, 1.5, 1.1, s*pi/2, 'grey'); fn.wire_reel(A, s*6.3, U1, -23.6, s*.5); A.cyl(.16, 1.0, s*8.9, U1+.5, -19.6, 'y', 12, .02, 'grey'); mushroom(A, s*7.1, U1, -19.4, .34, .9)
        # the forty's tub beside the funnel, on its round house
        x, z = 6.35, -36.3; A.lathe([(2.25, U1-.1), (2.25, 13.0)], s*x, 0, z, 'y', 48, 'grey'); bof_tub(A, s*x, 13.1, z, 2.62, 1.4, 0, ((.5, 1.5), (2.2, 3.0)) if s > 0 else ((4.8, 5.8), (3.3, 4.1))); A.push(T(s*x, 0, z) @ RY(s*1.9)); A.door(0, U1+.15, 2.24, 'z+', .68, 1.5); A.pop(); A.box(.9, 1.4, .9, s*(x+.9), 13.6, z+2.6, .12, 'grey'); A.push(T(s*x, 0, z) @ RY(s*1.1)); A.port(0, U1+1.1, 2.24, 'z+', .17); A.pop()
    for a, b_ in (((-4.0, -64.1), (-.2, -64.1)), ((.2, -64.1), (4.0, -64.1))): nets(A, a, b_, U1-.1, .95, .65)
    A.door(0, SP+.15, -63.5, 'z-', .75, 1.65); A.box(1.5, 1.4, .5, 2.2, SP+1.1, -63.75, .05, 'grey'); A.box(1.5, 1.4, .5, -2.2, SP+1.1, -63.75, .05, 'grey')
    A.lathe([(3.25, U1-.1), (3.25, U1+.42), (3.1, U1+.5), (0, U1+.5)], 0, 0, -51.5, 'y', 60, 'grey'); A.ring(3.27, .04, 0, U1+.2, -51.5, 'y', 60, 5, 'dark')
    # abaft the funnel: a round house, the after director on it looking aft, the tub for two light guns over that
    B = P('After_Control'); B.crease = 34; out.append(B); z = -42.6; B.lathe([(3.55, U1-.1), (3.55, 13.9), (3.7, 14.0), (3.7, 14.15), (0, 14.15)], 0, 0, z, 'y', 64, 'grey'); B.lathe([(3.69, 14.15), (3.69, 14.16), (0, 14.17)], 0, 0, z, 'y', 64, 'deck'); [B.ring(3.56, .02, 0, v, z, 'y', 64, 4, 'grey') for v in (11.7, 12.9)]
    for a in (.55, 1.0, 1.5, 2.0): [(B.push(T(0, 0, z) @ RY(pi-s*a)), (B.door(0, U1+.15, 3.54, 'z+', .7, 1.6) if a == 1.0 else B.port(0, U1+1.5, 3.55, 'z+', .2)), B.pop()) for s in (1, -1)]
    B.lathe([(2.95, 14.1), (2.95, 14.3), (2.75, 14.4), (2.75, 14.6)], 0, 0, z, 'y', 56, 'grey'); o = mirror([(2.2, z-2.85), (3.15, z-1.8), (3.15, z+1.6), (1.8, z+2.8)]); k = lambda e, y: [(x*e, y, z+(q-z)*e) for x, q in o]; B.loft([k(.94, 14.45), k(1, 14.75), k(1, 16.75), k(.95, 17.0)], 'grey', caps=True); [B.tube(k(1.003, v), .022, 4, 'grey', closed=True) for v in (14.75, 16.75)]
    hoods(B, T(0, 16.05, z-2.65) @ RY(pi), 3.9, 5, .8, .5); lines_on(B, arc(0, z, 3.6, 1.0, 2*pi-1.0, 22), 14.16, every=1.3)
    for s in (1, -1): rf_arm(B, s*3.15, s*4.8, 15.9, z+.2, .2); B.push(T(s*3.16, 15.6, z-.6) @ RY(s*pi/2)); B.port(0, .3, 0, 'z+', .17); B.pop(); ladder_(B, s*3.16, 14.4, 17.2, z+1.1, s*pi/2); B.locker(s*3.0, 14.16, z-2.6, .0+.5, .5, .4, s*.6, 'grey')
    B.lathe([(1.5, 16.95), (2.2, 17.05), (2.75, 17.3), (2.75, 17.42), (0, 17.42)], 0, 0, z, 'y', 56, 'grey'); B.lathe([(2.73, 17.42), (0, 17.43)], 0, 0, z, 'y', 56, 'deck'); light_wall(B, C(0, z, 2.75, 44), 17.35, 1.3, True); ready_box(B, 0, 17.43, z-1.5, 1.2, .7, .45)


def boats(out):
    """Two open pulling launches up on beams over the deck, two motor boats under them, a derrick a side to lift them."""
    K = P('Boat_Stands'); K.crease = 34; out.append(K); H = 14.55
    for z in (-15.2, -18.6, -22.8):
        K.beam((-5.2, H, z), (5.2, H, z), .24, .3, 'grey')
        for s in (1, -1): K.beam((s*5.1, U1, z), (s*5.1, H, z), .2, .2, 'grey'); K.beam((s*.0, U1, z), (0, H, z), .2, .2, 'grey') if s > 0 else None; K.rod((s*5.1, H-.9, z), (s*4.2, H-.1, z), .06, 6, 'grey')
    for s in (1, -1): K.beam((s*5.1, H, -24.0), (s*5.1, H, -14.2), .2, .24, 'grey')
    q = P('Boats'); q.crease = 34; out.append(q)
    for s in (1, -1):
        fn.open_boat(q, s*2.65, H+.42, -19.4, 11.6, 3.1, 1.25, 0 if s > 0 else 0, True, mat='white'); fn.chocks(q, s*2.65, H+.15, -19.4, 11.6, 3.1, 1.25, 0, .5); launch(q, s*2.75, U1+.55, -20.0, 10.4, 2.8); fn.chocks(q, s*2.75, U1, -20.0, 10.4, 2.8, 1.3, 0, .55)
        # the derrick: its post by the tower's foot, the box girder of its jib laid aft over the boats' side, the purchase
        D_ = K; D_.lathe([(.62, HF-1.5 if False else U1-.1), (.62, U1+.1), (.42, U1+.3), (.36, 14.0), (.5, 14.1), (.5, 14.5), (0, 14.55)], s*6.3, 0, -12.6, 'y', 26, 'grey'); a, b_ = Vector((s*6.3, 14.3, -12.9)), Vector((s*6.1, 15.9, -25.4)); u = (b_-a); W = lambda t: lerp(.62, .34, abs(2*t-.8)/1.2)
        D_.loft([[tuple(a+u*t+Vector((e*W(t)*.5, f*W(t)*.62, 0))) for e, f in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for t in (0, .08, .4, .9, 1)], 'grey', caps=True); [D_.cube(.66*W(t)/.62, .04, .06, *(a+u*t+Vector((0, W(t)*.62, 0))), 'grey') for t in (.12, .24, .36, .48, .6, .72, .84)]
        fn.fall(D_, tuple(b_-Vector((0, .3, 0))), (b_.x, 12.9, b_.z)); stay(D_, tuple(b_), (s*3.9, 23.6, -9.6)); stay(D_, tuple(a+u*.6+Vector((0, .3, 0))), (s*3.9, 23.6, -9.6)); D_.cyl(.3, .7, s*6.3, 12.2, -13.1, 'x', 16, .03, 'dark')


# ---- her hundreds' stands, the pens and tubs along her side --------------------------------------------------------------------------------------
H1 = [(10.9, -22.6), (15.0, -21.8), (16.1, -19.6), (16.15, -12.4), (15.0, -9.4), (11.0, -9.9), (10.2, -11.8), (10.2, -20.8)]
H2 = [(10.0, -33.4), (13.4, -33.4), (14.7, -32.0), (14.7, -28.6), (13.2, -26.8), (9.9, -26.8)]
GY = 10.05
HUNDRED = [(12.9, GY, -12.7, .36), (13.2, GY, -18.9, .42), (12.1, GY, -30.1, 2.65)]
BOF = [(12.9, None, 29.6, .5), (13.3, None, 3.7, 1.0), (6.45, HF+.16, -2.35, 1.1), (6.35, 13.1, -36.3, 2.1), (12.6, None, -43.4, 1.9)]
def gun_decks(out, U):
    G = P('Gun_Decks'); G.crease = 34; out.append(G)
    for s in (1, -1):
        for o_, feet in ((H1, ((12.9, -12.7, 1.75), (13.2, -18.9, 1.75))), (H2, ((12.1, -30.1, 1.75),))):
            o = two(o_, s); G.prism(o, GY-.14, GY-.02, 'grey', top=False); G.prism(o, GY-.03, GY, 'deck', bottom=False); screen(G, o, GY-.14, GY+1.0, 1.1, True)
            for x, z, r in feet: G.lathe([(r, SP-.2), (r, GY-.1)], s*x, 0, z, 'y', 44, 'grey'); G.push(T(s*x, 0, z) @ RY(s*2.0)); G.pop()
            for x, z in o_[:5]: G.rod((s*(x-.45), SP-.1, z+(.3 if z < -25 else 0)), (s*(x-.45), GY-.1, z+(.3 if z < -25 else 0)), .08, 8, 'grey')
        for x, z in ((10.9, -15.8), (14.9, -15.8), (11.1, -10.9), (14.6, -10.6)): ready_box(G, s*x, GY, z, 1.1, .85, .55, s*pi/2)
        G.box(1.5, 1.9, 1.5, s*10.4, SP+.95, -8.3, .06, 'grey'); G.box(1.4, 1.5, 1.3, s*9.6, GY+.9, -20.8, .05, 'grey') if False else None; G.box(1.5, 1.7, 1.5, s*16.0-s*1.1, SP+.8, -7.4, .06, 'grey') if False else None
        cowl(G, s*10.8, GY, -17.4, s*1.2, .3, 1.2); G.stairs((s*10.6, SP, -25.2), (s*10.6, GY, -22.7), .7); G.wall(two([(12.0, -40.9), (12.6, -33.4)], s), SP-.05, SP+1.25, .04, 'grey')
        ready_box(G, s*10.4, GY, -32.2, 1.1, .85, .5, s*pi/2); ready_box(G, s*10.4, GY, -28.2, 1.1, .85, .5, s*pi/2)
        x, z = 13.3, 3.7; bof_tub(G, s*x, U(x, z)+.1, z, 2.95, 1.42, 0, ((.4, 1.4), (1.9, 2.9)) if s > 0 else ((4.9, 5.9), (3.4, 4.4))); G.lathe([(2.92, -.5), (2.92, 0)], s*x, U(x, z)+.05, z, 'y', 48, 'grey'); G.lathe([(.66, 0), (.66, 1.5), (.58, 1.6), (0, 1.64)], s*(x-1.9), SP, z-2.9, 'y', 28, 'grey')
        x, z = 12.6, -43.4; bof_tub(G, s*x, U(x, z)+.1, z, 2.7, 1.4, 0, ((.4, 1.4), (1.9, 2.9)) if s > 0 else ((4.9, 5.9), (3.4, 4.4))); G.lathe([(2.68, -.5), (2.68, 0)], s*x, U(x, z)+.05, z, 'y', 48, 'grey'); light_wall(G, C(s*(x-3.6), z+.9, .95, 26), U(8, z), 1.5, True); G.lathe([(.94, 1.0), (0, 1.02)], s*(x-3.6), U(8, z), z+.9, 'y', 26, 'deck'); target_post(G, s*(x-3.6), U(8, z)+1.0, z+.9, s*1.5)
        x, z = 12.9, 29.6; bof_tub(G, s*x, U(x, z)+.12, z, 2.55, 1.35, 0, ((.4, 1.4), (1.9, 2.9)) if s > 0 else ((4.9, 5.9), (3.4, 4.4))); G.lathe([(2.53, -.5), (2.53, 0)], s*x, U(x, z)+.05, z, 'y', 48, 'grey'); G.lathe([(.7, 0), (.7, 1.9), (.95, 2.05), (.95, 2.1), (0, 2.1)], s*(x-3.3), U(x, z), z-.9, 'y', 26, 'grey'); light_wall(G, C(s*(x-3.3), z-.9, .95, 26), U(x, z)+2.05, .95, True); target_post(G, s*(x-3.3), U(x, z)+2.1, z-.9, s*.5)
        # the light guns' pens along her side: a bulwark, its knees, the lockers down the middle
        for o_, lk in (([(13.9, -7.9), (16.3, -7.9), (16.3, -.2), (13.9, .4)], [(15.1, -.9), (15.1, -7.2)]), ([(12.1, -56.6), (13.9, -56.6), (14.9, -49.2), (14.9, -47.6), (12.5, -47.6)], [(12.9, -52.0)])):
            light_wall(G, two(o_, s), lambda *a: 0, 1) if False else screen(G, two(o_, s), U(14, o_[0][1])-.03, U(14, o_[0][1])+.98, 1.1, True)
            for x, z in lk: G.locker(s*x, U(14, z), z, 1.5, .75, .7, s*(pi/2 if z < -20 else 0), 'grey')


SIDE20 = [(15.2, -2.0), (15.2, -4.0), (15.2, -6.0), (13.9, -49.4), (13.6, -51.4), (13.4, -53.4), (13.1, -55.3)]
OER_UP = [(5.5, 24.72, -2.5, 1.0), (6.0, 26.62, -8.9, 1.9)]


def rigging(out, U):
    R = P('Rigging'); R.solid = True; out.append(R); F_ = lambda s: (s*3.9, 33.85, -29.2)
    for s in (1, -1):
        for k, x in enumerate((1.2, 2.2, 3.1, 3.9)): stay(R, (s*x, 43.1, -6.65), (s*(1.6+.5*k), 25.5+.9*k, -11.6)) if False else wire(R, (s*x, 43.1, -6.65), (s*(2.4+.6*k), 26.4, -33.4+.5*k), .5)
        for k, x in enumerate((1.5, 2.6, 3.9)): wire(R, (s*x, 33.85, -29.2), (s*(2.8+.3*k), 26.5, -35.9+.4*k), .1); wire(R, (s*x, 33.9, -29.2), (s*(3.6+.4*k), 29.2, -11.2), .35)
        for k in range(3): stay(R, (s*(5.9+.5*k), 25.7, -1.0-.4*k), (s*(4.9+.9*k), U1+1.6, 1.0-1.1*k))
        stay(R, (s*.3, 44.6, -7.0), (s*12.6, 9.6, -24.6)); stay(R, (s*.25, 36.6, -29.6), (s*12.4, 9.5, -47.2)); stay(R, (s*.3, 40.6, -7.1), (s*3.3, 29.2, -11.2))
    wire(R, (0, 45.2, -7.2), (0, 37.3, -32.0), .9); wire(R, (0, 43.9, -7.2), (0, 36.9, -29.6), .7); wire(R, (.5, 37.3, -32.0), (.9, 26.5, -36.6), .1); wire(R, (-.5, 37.3, -32.0), (-.9, 26.5, -36.6), .1); wire(R, (0, 33.0, -29.9), (0, 18.7, -43.8), .3)
