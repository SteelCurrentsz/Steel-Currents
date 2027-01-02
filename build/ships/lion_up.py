"""Steel Currents: Naval Battles. HMS Lion's upperworks, traced off the owner's five pictures of her (2 Jan 2027): a camera was solved for each of them together off where her guns, funnels,
masts and ends stand, and every place and height below was read through two of them or more. Plain flat plate all through: a tall tower with a flat front and a hard corner down either side
of it, the lamp deck's screen carrying its side up, the lower bridge's walk hung out round the wheelhouse, the fluted compass platform standing out over that, her armoured director, and abaft
it the pierced trunk her two high-angle directors stand on. Outlines run up her port side. Metres: z from her middle, y from her waterline."""
from kgv_up import *
from kgv_up import _port
import vanguard_up as V_
from vanguard_up import fin, rack, ports_, win, duct, floats, pipe, lampy, crib, water, lines_

MD = ME = None                                                                              # her deck and its edge, lent by lion.py
S, N1, SL, LW, UB, CP, BD = 9.1, 11.57, 17.0, 19.25, 21.7, 22.4, 11.42                        # her wings; her low house; the lamp deck; the lower bridge's walk; the upper one's; the compass platform; her after house
P1, P2, AB, PA_ = 12.2, 15.1, 16.35, 13.95                                                     # the stands of her pom-poms; the block abaft her mainmast
T_F, T_S, T_A = (2.05, 23.3), (4.85, 17.37), (5.1, 8.4)                                        # her tower: the corner of its flat front, the corner of its side, its after end
LOW = [(8.3, 8.6), (8.45, 13.0), (8.13, 19.4), (4.1, 22.95)]
V_.STROKES.update(L=[((0, 1), (0, 0)), ((0, 0), (.8, 0))], I=[((.5, 0), (.5, 1))], O=[((.2, 0), (.8, 0)), ((.8, 0), (1, .2)), ((1, .2), (1, .8)), ((1, .8), (.8, 1)), ((.8, 1), (.2, 1)), ((.2, 1), (0, .8)), ((0, .8), (0, .2)), ((0, .2), (.2, 0))])


def low(x, z): return MD(x, z)-.06
def block(p, q, y0, y1, dk='deck', lip=True):
    o = both(q) if q[0][0] > 0 and not callable(q) else q; p.prism(o, y0, y1-.04, 'grey', bottom=False, top=False); (deck_(p, o, y1, .09, dk) if lip else p.prism(o, y1-.05, y1, dk, bottom=False))
def at_(a, b, t): return tuple(lerp(u, v, t) for u, v in zip(a, b))
def tub_(p, x, y0, y1, z, r=1.25, w=pi/2):
    "a look-outs' round tub: plain plate with a turned-out lip, two pairs of glasses on a stand in it"
    p.lathe([(0, y0), (r*.9, y0), (r*.97, y0+.05), (r, y0+.14), (r, y1-.12), (r+.1, y1-.05), (r+.1, y1), (r-.05, y1), (r-.05, y0+.75), (0, y0+.75)], x, 0, z, 'y', 48, 'grey')
    with p.at(T(x, y1, z) @ RY(w)):
        for e in (-.42, .42): p.rod((e, -.8, .1), (e, .02, .15), .05, 8, 'grey'); p.box(.34, .22, .5, e, .14, .2, .05, 'dark'); p.cube(.36, .2, .04, e, .16, .47, 'black')
        p.beam((-.42, -.35, .1), (.42, -.35, .1), .06, .06, 'grey'); p.box(.5, .3, .3, 0, -.45, -.25, .05, 'grey')
def sl_(p, x, y, z, yaw, el=.25):
    "one of her big searchlights: drum, ribbed glass, its fork and its hand wheels"
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.55, 0), (.55, .1), (.38, .16), (.34, .42), (0, .42)], ax='y', seg=30, mat='grey')
        for s in S_: p.side([(-.16, .36), (.16, .36), (.11, 1.45), (-.11, 1.45)], .09, s*.9, mat='grey'); p.cyl(.16, .2, s*.93, 1.38, 0, 'x', 18, .02, 'grey')
        p.beam((-.92, .4, 0), (.92, .4, 0), .34, .1, 'grey'); p.ring(.24, .025, 1.12, 1.15, 0, 'x', 20, 5, 'grey')
        p.push(T(0, 1.4, 0) @ RX(-el)); p.lathe([(0, -.55), (.55, -.5), (.72, -.38), (.76, -.2), (.76, .4), (.8, .42), (.8, .52), (.72, .52), (.72, .44)], ax='z', seg=40, mat='grey'); p.lathe([(.73, .4), (0, .43)], ax='z', seg=36, mat='glass')
        for i in range(4): p.push(RZ(pi*i/4)); p.cube(1.44, .035, .05, 0, 0, .47, 'grey'); p.pop()
        p.box(.3, .22, .42, 0, .84, 0, .04, 'dark'); p.pop()
def light1(p, x, y, z, yaw):
    "one of the small guns beside her tower, its barrel laid level on a cone"
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(.34, 0), (.34, .05), (.2, .12), (.13, .95), (.13, 1.05), (0, 1.05)], ax='y', seg=18, mat='grey'); p.rod((0, 1.15, -.55), (0, 1.15, .55), .055, 9, 'dark'); p.rod((0, 1.15, .5), (0, 1.15, 1.45), .025, 8, 'dark'); p.cyl(.16, .1, .14, 1.2, 0, 'x', 16, .01, 'dark'); [p.ring(.11, .018, s*.16, .95, -.6, 'x', 12, 4, 'dark') for s in S_]


# ---- her low house, her tower ---------------------------------------------------------------------------------------------------------------
def fore(out):
    B = P('Superstructure_Fore'); out.append(B); B.crease = 20; q = [(8.3, -5.9)]+LOW; B.prism(both(q), low, N1-.04, 'grey', bottom=False, top=False); deck_(B, both(q), N1, .09)
    for s in S_:
        rail_(B, [(s*a, c) for a, c in ((8.05, 9.0), (8.38, 13.0), (8.05, 19.3), (4.05, 22.8), (2.5, 22.95))], N1, 1.0, 1.9)
        A_, C_, D_ = LOW[3], LOW[2], LOW[1]
        # the slant of her low house: a float under a rolled spar, a door, pipes and a fan at its foot
        float_(B, wallm(s, A_, C_, .5, 9.36, 0), 2.9, 1.55); B.push(wallm(s, A_, C_, .5, 10.84, 0)); B.cyl(.17, 2.5, 0, 0, .3, 'x', 18, .05, 'canvas'); [B.beam((e, -.3, 0), (e, -.05, .32), .05, .08, 'grey') for e in (-1.0, -.35, .35, 1.0)]; B.pop()
        ports_(B, A_, C_, 10.84, (.88,), .17) if s > 0 else None
        for z, l in ((17.6, 2.7), (14.25, 2.7)): x = lerp(C_[0], D_[0], (19.4-z)/6.4); B.cyl(.17, l, s*(x+.3), 9.9, z, 'z', 18, .05, 'canvas'); [B.beam((s*x, 9.6, z+e), (s*(x+.32), 9.78, z+e), .05, .08, 'grey') for e in (-1.0, 0, 1.0)]
        float_(B, wallm(s, D_, LOW[0], .46, 9.49, 0), 2.9, 1.6)
        for t, y in ((.22, 10.7), (.41, 10.7), (.8, 10.7)): ports_(B, C_, D_, y, (t,), .17) if s > 0 else None
        ports_(B, C_, D_, 7.75, (.17,), .17) if s > 0 else None; ports_(B, D_, LOW[0], 10.75, (.3, .72), .17) if s > 0 else None
        # the tower's side: round scuttles two and two, slits, the door at its foot
        ports_(B, T_S, T_A, 15.7, (.14, .35, .56, .73), .17) if s > 0 else None; ports_(B, T_S, T_A, 13.4, (.18, .45), .17) if s > 0 else None
        for y in (16.08, 13.76): B.port(s*1.06, y, T_F[1], 'z+', .17)
        win(B, s, T_F, T_S, 16.42, .24, 1.35, .42); win(B, s, T_F, T_S, 16.42, .62, .72, .42); m = wallm(s, T_F, T_S, .9, 0); B.push(m); B.door(0, N1+.05, 0, 'z+', .8, 1.75); B.pop()
        door_(B, s*5.0, N1, 11.0, s*pi/2, .75, 1.7)
        # the cab at the corner, one window looking aft
        k = [(4.0, 19.0, 14.75), (5.22, 18.2, 14.1), (4.78, 17.25, 14.5), (4.3, 17.25, 14.6)]; B.loft([[(s*x, v if i else b, z) for x, z, b in k] for i, v in enumerate((0, 16.72))], 'grey', caps=True); win(B, s, (5.22, 18.2), (4.78, 17.25), 16.1, .5, .62, .5)
        # the broad opening in the after end of its side
        B.cube(.04, 2.5, 1.75, s*5.09, 15.15, 9.35, 'black'); [B.box(.14, .1, 2.0, s*5.1, v, 9.35, .02, 'grey') for v in (13.85, 16.45)]; [B.box(.14, 2.6, .1, s*5.1, 15.15, z, .02, 'grey') for z in (8.45, 10.25)]
        # her big searchlight on its pedestal before the tower's slant
        x, z = s*4.6, 21.3; B.lathe([(.95, N1-.02), (.95, 12.25), (1.35, 12.68), (1.35, 12.7), (0, 12.7)], x, 0, z, 'y', 40, 'grey'); o = [(x+1.55*math.sin(2*pi*(i+.5)/8), z+1.55*math.cos(2*pi*(i+.5)/8)) for i in range(8)]; deck_(B, o, 12.82, .12); rail_(B, o, 12.82, .95, 1.1, closed=True); B.lathe([(.8, 12.82), (.8, 13.12), (0, 13.12)], x, 0, z, 'y', 36, 'grey'); sl_(B, x, 13.12, z, s*1.25, .05); B.rungs(x-s*1.05, N1+.1, 12.7, z-1.0, 'z-', .4, .33, .1)
        for zz, a in ((12.6, .5), (9.7, .4)): light1(B, s*6.9, N1, zz, s*(pi/2-a))
        box_(B, s*6.4, N1, 15.4, .8, .8, 1.3); steps(B, (s*8.9, MD(9, 8), 5.6), (s*8.1, N1, 8.8), .7)
        b = MD(5, 24); B.push(T(s*3.4, b, 24.3)); B.box(1.5, .8, 1.0, 0, .42, 0, .06, 'grey'); [B.cyl(.3, .36, e, .8, 0, 'x', 20, .03, 'grey') for e in (-.55, .55)]; B.cyl(.13, 1.9, 0, .8, 0, 'x', 14, .02, 'dark'); B.pop()
        for zz, yy in ((21.9, 10.2), (20.2, 9.6)): x = lerp(A_[0], C_[0], (A_[1]-zz)/(A_[1]-C_[1])); pipe(B, s*(x+.05), zz+.05, s*.85, MD(6, zz), yy)
    B.door(0, MD(0, 23)+.1, LOW[3][1], 'z+', .85, 1.8); [B.port(x, 10.84, LOW[3][1], 'z+', .17) for x in (-2.3, 2.3)]; [rack(B, 1, (4.1, 22.95), (-4.1, 22.95), 9.4, t) for t in ()]
    # the tower, its front going right up behind the lower bridge's walk
    t = [T_A, T_S, T_F]; B.prism(both(t), N1-.04, SL, 'grey', bottom=False); deck_(B, both([(x-.06, z-(.06 if z > 20 else -.06)) for x, z in t]), SL+.02, .04)
    f = [(1.2, 16.0), (2.35, 20.7), at_(T_F, T_S, .36), T_F]; B.prism(both(f), SL, LW-.1, 'grey', bottom=False, top=False)
    for i in range(5): B.push(T(lerp(-1.72, 1.72, i/4), 18.55, T_F[1])); B.cube(.5, .1, .03, 0, 0, .0, 'black'); B.pop()
    for s in S_:
        for u in (.1, .26): B.push(wallm(s, T_F, T_S, u, 18.55, 0)); B.cube(.72, .1, .03, 0, 0, 0, 'black'); B.pop()
    # the lamp deck's screen carries the tower's side up; abaft it bends in to her funnel
    c = at_(T_F, T_S, .36); scr(B, [(c[0]+.01, c[1], SL-.02, 18.14), (T_S[0]+.02, T_S[1], SL-.02, 18.08), (T_A[0]+.02, T_A[1], SL-.02, 18.3), (4.3, 6.0, SL-.02, 18.3), (1.6, 4.9, SL-.02, 18.3)], .06, .05); deck_(B, both([(1.55, 5.0), (4.25, 6.1), (5.05, 8.5)]), SL+.02, .12)
    o = [(1.55, 5.05), (4.2, 6.15), (5.05, 8.4)]; B.prism(both(o), 16.3, SL-.1, 'grey', top=False); B.prism(both([(1.6, 5.2), (3.6, 6.3), (3.6, 8.5)]), N1-.02, 16.35, 'grey', bottom=False, top=False)
    for s in S_:
        B.push(T(s*3.02, 18.62, 20.72) @ RY(s*1.15)); B.box(.8, 1.0, .07, 0, -.05, 0, .03, 'white'); B.cube(.4, .09, .03, .05, .08, .045, 'red'); B.pop()
        tub_(B, s*4.72, 16.5, 18.58, 15.98, 1.2)
        lampy(B, s*3.5, 17.62, 19.1, s*1.1, .46); lampy(B, s*4.75, 17.62, 8.85, s*1.5, .46); [B.rod((s*4.55, SL, z), (s*4.55, 18.45, z), .05, 8, 'grey') or B.box(.3, .3, .34, s*4.55, 18.58, z, .05, 'grey') for z in (17.0, 13.6, 11.6)]


# ---- her bridge: the walk round it, the wheelhouse, the compass platform --------------------------------------------------------------------------
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 10; HS = [(1.9, 7.4), (2.3, 11.5), (2.35, 20.6)]
    # the house behind the lamp deck, doors and scuttles down its side
    B.prism(both(HS), SL, LW-.1, 'grey', bottom=False, top=False)
    for s in S_:
        for z in (17.6, 14.2, 11.9): door_(B, s*2.34, SL, z, s*pi/2, .72, 1.7)
        ports_(B, (2.35, 20.0), (2.3, 11.5), 18.5, (.12, .48, .84), .17) if s > 0 else None
    # the walk: a flat front, a flat slant to a tightly rounded corner, a step in, then straight aft
    cr = [(3.24, 20.95), (3.38, 20.62), (3.5, 20.25), (3.5, 19.95)]; W_ = [(2.3, 7.2), (3.5, 9.3), (3.78, 11.5), (3.6, 19.75)]+cr[::-1]+[(1.98, 23.85)]
    B.prism(both(W_), LW-.12, LW+.04, 'grey'); scr(B, [(1.98, 23.85, LW-.1, 20.78), (3.24, 20.95, LW-.1, 20.76), (3.38, 20.62, LW-.1, 20.75), (3.5, 20.25, LW-.1, 20.74), (3.5, 19.95, LW-.1, 20.74), (3.58, 19.55, LW-.1, 20.58), (3.78, 11.5, LW-.1, 20.6), (3.5, 9.3, LW-.1, 20.6), (2.3, 7.2, LW-.1, 20.6)], .06, .045)
    B.beam((-1.98, LW-.1, 23.85), (1.98, LW-.1, 23.85), .06, .06, 'grey'); B.cube(3.98, 1.5, .06, 0, LW+.66, 23.82, 'grey'); B.tube([(-1.98, 20.78, 23.82), (1.98, 20.78, 23.82)], .045, 6, 'grey')
    for s in S_:
        for z in [19.4-.95*i for i in range(9)]: fin(B, [(s*2.34, LW-.12, z), (s*(3.55), LW-.12, z), (s*2.34, LW-.62, z)], th=.05)
        for z in (22.6, 21.6): x = lerp(1.98, 3.24, (23.85-z)/2.9); xx = lerp(2.05, 3.0, (23.3-z)/2.1); fin(B, [(s*(xx-.1), LW-.12, z-.1), (s*(x-.08), LW-.12, z), (s*(xx-.1), LW-.45, z-.1)], th=.05)
        tub_(B, s*4.3, 19.16, 21.06, 10.38, 1.2); B.tube([(s*4.55, SL, 10.4), (s*4.55, 19.2, 10.4)], .09, 12, 'grey')
        B.cyl(.05, 2.1, s*3.15, 21.12, 21.6, 'z', 12, .01, 'white') if 0 else None; B.push(T(s*2.85, 21.02, 21.9) @ RY(s*.41)); B.rod((0, 0, -1.1), (0, 0, 1.1), .055, 10, 'white'); B.rod((0, -.95, 0), (0, -.05, 0), .05, 8, 'grey'); B.box(.2, .18, .4, 0, -.06, 0, .03, 'dark'); B.pop()
    # the wheelhouse: five panes right across its flat front, a pane round either corner, then the long house with scuttles
    H_ = [(1.95, 7.3), (2.0, 19.3), (1.7, 20.6), (1.68, 23.35)]; B.prism(both(H_), LW, UB+.05, 'grey', bottom=False, top=False)
    for i in range(5): B.push(T(lerp(-1.33, 1.33, i/4), 20.98, H_[3][1])); light(B, .54, .6); B.pop()
    for s in S_:
        B.push(T(s*1.68, 20.98, 22.95) @ RY(s*pi/2)); light(B, .6, .6); B.pop(); ports_(B, H_[3], H_[2], 21.0, (.55,), .2) if s > 0 else None; ports_(B, H_[1], H_[0], 20.95, (.22, .42, .6, .78), .18) if s > 0 else None; None
        for z in [18.4-1.05*i for i in range(11)]: fin(B, [(s*1.97, UB-.1, z), (s*2.85, UB-.1, z), (s*1.97, UB-.55, z)], th=.05)
    # the compass platform: a belly leaning out to the foot of its fluted band, that band laid in folds under a plain broad capping
    F_, A_ = (2.05, 24.72), (1.88, 19.66); u = [A_, F_]; B.loft([[(x, v, z) for x, z in both(q)] for v, q in ((21.66, [(1.5, 19.9), (1.62, 23.3)]), (CP+.02, u))], 'grey', caps=True)
    B.loft([[(x*k, v, z+d) for x, z, d in [(x, z, (e if z > 22 else -e)) for x, z in both(u)]] for v, k, e in ((CP, 1, 0), (23.55, 1.0, 0), (23.58, 1.02, .04), (23.9, 1.02, .04), (23.94, 1.0, 0), (23.94, .955, -.1), (22.75, .955, -.1))], 'grey', caps=False); deck_(B, both([(x*.95, z-.1 if z > 22 else z+.1) for x, z in u]), 22.78, .1)
    def flutes(M, l, n):
        B.push(M)
        for i in range(n):
            x0 = -l/2+l*(i+.06)/n; x1 = -l/2+l*(i+.94)/n; m = (x0+x1)/2; B.loft([[(x0, 22.45, .0), (x0+.05, 22.45, .02), (x1-.05, 22.45, .02), (x1, 22.45, .0)], [(x0, 23.1, .0), (x0+.05, 23.1, .07), (x1-.05, 23.1, .07), (x1, 23.1, .0)], [(x0, 23.54, .0), (x0+.05, 23.54, .17), (x1-.05, 23.54, .17), (x1, 23.54, .0)]], 'grey', caps=True)
        B.pop()
    flutes(T(0, 0, F_[1]), 4.06, 8); [flutes(wallm(s, F_, A_, .5, 0, 0), 5.02, 10) for s in S_]
    # what stands on it: voice pipes, a chart table under its hood, the binnacle, two sights
    B.lathe([(.28, 0), (.28, .08), (.2, .14), (.2, .9), (.27, .95), (.27, 1.2), (.12, 1.36), (0, 1.4)], 0, 22.8, 23.3, 'y', 24, 'brass'); B.box(1.3, .8, .7, 0, 23.15, 21.4, .05, 'grey')
    for s in S_:
        for z in (23.7, 23.3, 22.9): B.rod((s*1.5, 22.8, z), (s*1.5, 23.85, z), .035, 7, 'dark'); B.lathe([(.03, 0), (.08, .1)], s*1.5, 23.85, z, 'y', 10, 'dark')
        B.box(.5, .7, .6, s*1.35, 23.1, 21.3, .05, 'grey'); B.box(.45, .75, .5, s*1.4, 23.15, 20.4, .05, 'grey')
    # the upper walk abaft it: out on a slant, straight aft, a bay hung on its side
    U_ = [(1.63, 19.78), (2.9, 18.42), (2.94, 11.04), (2.72, 7.73)]; B.prism(both(U_[::-1]), UB-.06, UB+.08, 'grey'); deck_(B, both([(x-.08, z) for x, z in U_[::-1]]), UB+.1, .03); scr(B, [(x, z, UB-.05, 23.27) for x, z in U_]+[(1.2, 7.3, UB-.05, 23.27)], .06, .045); B.prism(both([(1.5, 19.7), (1.6, 19.9)]), UB, 23.0, 'grey') if 0 else None
    for s in S_:
        q = [(2.9, 15.4), (3.5, 14.55), (3.5, 11.6), (2.93, 11.0)]; B.prism([(s*x, z) for x, z in q], UB-.03, UB+.05, 'grey'); [B.beam((s*a[0], UB+.55, a[1]), (s*b[0], UB+.55, b[1]), .05, 1.16, 'grey') for a, b in zip(q, q[1:])]; B.tube([(s*x, 22.87, z) for x, z in q], .05, 7, 'grey')
        for z in (14.3, 13.1, 11.9): fin(B, [(s*2.9, UB-.05, z), (s*3.4, UB-.05, z), (s*2.9, UB-.5, z)], th=.05)
        for z in (17.4, 16.6, 10.4, 9.2): B.box(.34, .42, .5, s*2.62, UB+.75, z, .05, 'grey'); B.ring(.13, .03, s*2.42, UB+.8, z, 'x', 16, 5, 'dark')
        for z in (14.0, 12.6): B.rod((s*3.2, UB, z), (s*3.2, 22.95, z), .05, 8, 'grey'); B.box(.3, .2, .44, s*3.2, 23.05, z, .04, 'dark')
        steps(B, (s*1.6, LW+.0, 9.2), (s*1.3, UB+.1, 7.6), .6) if 0 else None


# ---- her directors ----------------------------------------------------------------------------------------------------------------------------
def ldct_(p, y, z, fd=1, radar=True):
    "her armoured director: a deep slab-sided house with its slits in a flat front, a lower roof behind, a slant-topped well down either side, the long comb of her radar over all"
    with p.at(T(0, y, z) @ RY(0 if fd > 0 else pi)):
        q = [(1.25, -1.75), (1.47, -1.2), (1.47, 2.1)]; p.loft([[(x*k, v, c) for x, c in both(q)] for v, k in ((0, .98), (.06, 1), (1.72, 1))]+[[(x*.96, 1.8, c if c < 1 else c-.1) for x, c in both(q)]], 'grey', caps=True)
        r = [(1.1, -1.85), (1.25, -1.3), (1.25, .75), (1.1, .95)]; p.loft([[(x*k, v, c*k) for x, c in both(r)] for v, k in ((1.72, 1), (2.72, 1), (2.84, .95))], 'grey', caps=True)
        for x in (-.75, .25): p.cube(.17, .62, .04, x, 1.15, 2.1, 'black'); p.box(.1, .72, .12, x+.2, 1.15, 2.12, .02, 'grey'); p.tube([(x-.13, .8, 2.12), (x+.13, .8, 2.12), (x+.13, 1.5, 2.12), (x-.13, 1.5, 2.12)], .022, 5, 'grey', closed=True)
        for s in S_:
            # the well: open above, its fore side laid back as it climbs
            p.loft([[(s*x, v, c) for x, c in ((1.46, -1.45), (2.28, -1.45), (2.28, .05), (1.46, .5))] for v in (.0, .08)], 'grey', caps=True); fin(p, [(s*2.26, .05, -1.45), (s*2.26, .05, .05), (s*2.26, 1.0, -.45), (s*2.26, 1.0, -1.45)], th=.05); fin(p, [(s*1.47, .05, .5), (s*2.26, .05, .05), (s*2.26, 1.0, -.45), (s*1.47, 1.0, -.15)], th=.05); fin(p, [(s*1.47, .05, -1.45), (s*2.26, .05, -1.45), (s*2.26, 1.0, -1.45), (s*1.47, 1.0, -1.45)], th=.05)
            p.rungs(s*1.47, .1, 2.6, .55, 'x+' if s > 0 else 'x-', .4, .33, .09); p.cyl(.24, .5, s*1.45, 2.2, -.45, 'x', 24, .03, 'grey'); p.cyl(.16, .5, s*1.8, 2.2, -.45, 'x', 20, .02, 'dark')
            p.tube([(s*1.2, 2.84, -1.5), (s*1.2, 3.1, -1.5), (s*1.2, 3.1, .5), (s*1.2, 2.84, .5)], .025, 5, 'grey')
        p.lathe([(.4, 2.8), (.4, 3.02), (.34, 3.08), (0, 3.08)], -.5, 0, -.9, 'y', 24, 'grey'); p.box(.7, .3, .5, .5, 2.95, .1, .05, 'grey')
        if radar:
            for e in (-.55, .55): p.beam((e, 2.8, -.3), (e, 3.3, .3), .12, .2, 'grey')
            for v, c in ((3.3, .25), (3.95, .05)): p.rod((-2.45, v, c), (2.45, v, c), .045, 7, 'dark')
            n = 23; [p.beam((e, 3.3, .25), (e, 3.95, .05), .03, .16, 'dark') for e in [lerp(-2.45, 2.45, i/(n-1)) for i in range(n)]]; p.loft([[(e, v, c) for v, c in ((3.34, .12), (3.9, -.06), (3.92, -.02), (3.36, .16))] for e in (-2.42, 2.42)], 'dark', caps=True)
def lha_(p, x, y, z, yaw=0.0):
    "her high-angle director: a round house with a boxed front, the finder's arms standing out of it, hoops over its top"
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.62, -1.2), (.62, -.35), (1.2, -.05), (1.3, 0), (0, 0)], ax='y', seg=40, mat='grey'); p.lathe([(1.32, 0), (1.4, .06), (1.4, 1.5), (1.34, 1.62), (1.25, 1.62), (1.25, 1.2), (0, 1.2)], ax='y', seg=48, mat='grey')
        b = [(1.05, .6), (1.05, 1.75)]; p.loft([[(e*k, v, d-(f if d > 1 else 0)) for e, d in both(b)] for v, k, f in ((-.1, .96, .05), (0, 1, 0), (1.45, 1, 0), (1.6, .94, .2))], 'grey', caps=True); [p.cube(.34, .24, .03, e, 1.1, 1.76, 'black') for e in (-.5, .5)]; p.tube([(-1.05, .75, 1.77), (1.05, .75, 1.77)], .025, 5, 'grey')
        for s in S_: p.lathe([(.34, 0), (.34, .3), (.2, .4), (.2, .95), (.27, 1.0), (.27, 1.3), (.2, 1.36), (0, 1.36)], s*1.3, 1.0, .15, 'x' if s > 0 else '-x', 26, 'grey'); p.push(T(s*2.5, 1.0, .42)); p.cube(.2, .24, .02, 0, 0, 0, 'black'); p.pop()
        for e in (-.7, .0, .7): p.tube([(e, 1.5+.75*math.sin(t)**.8, .1-1.15*math.cos(t)) for t in [pi*i/12 for i in range(13)]], .035, 6, 'grey')
        p.rod((-1.2, 2.3, .55), (1.2, 2.3, .55), .05, 7, 'dark'); [p.rod((e, 1.6, .2), (e, 2.3, .55), .045, 7, 'grey') for e in (-.8, .8)]
        for e in (-.96, -.32, .32, .96): p.lathe([(0, 0), (.17, .02), (.2, .1), (.2, .42), (0, .44)], e, 2.38, .5, 'z', 18, 'dark'); p.rod((e, 2.38, -.9), (e, 2.38, .5), .022, 5, 'grey')
def tops(out):
    B = P('Directors'); out.append(B); B.crease = 24; zc = 16.0
    B.lathe([(1.42, UB+.05), (1.42, 24.55), (1.5, 24.6), (1.5, 24.82), (0, 24.82)], 0, 0, zc+.15, 'y', 56, 'grey'); ldct_(B, 24.84, zc); B.rungs(1.0, UB+.2, 24.5, zc-.95, 'x+', .4, .33, .1) if 0 else None
    for s in S_: B.box(.45, .5, .05, s*1.28, 23.0, zc+.85, .02, 'grey')
    # the trunk abaft it: flat fore face pierced by a tall oval, its head flared out either hand under the directors
    Y0, Y1 = UB+.05, 27.12; hz, hh = .74, 1.3; yc = 25.35
    hx = lambda v: hz*math.sqrt(max(0, 1-((v-yc)/hh)**2)); Ys = [Y0]+[yc-hh*math.cos(pi*i/24) for i in range(25)]+[Y1]; zf, zr, W = 10.23, 8.2, 2.04
    w = lambda v: 1.55+2.3*max(0, (v-24.6)/2.45)**1.9 if v > 24.6 else 1.55
    for s in S_:
        q = [[(s*hx(v), v, zf), (s*W, v, zf), (s*W, v, zf-.5), (s*hx(v), v, zf-.5)] for v in Ys]; B.loft(q if s > 0 else [r[::-1] for r in q], 'grey', caps=True)
        q = [[(s*hx(v), v, zf-.52), (s*max(hx(v)+.1, w(v)), v, zf-.52), (s*max(hx(v)+.1, w(v)), v, zr+.25), (s*(max(hx(v)+.1, w(v))-.25), v, zr), (s*hx(v), v, zr)] for v in [Y0, 23]+[lerp(24.05, 27.05, i/30) for i in range(31)]+[Y1]]; B.loft(q if s > 0 else [r[::-1] for r in q], 'grey', caps=True)
        with B.at(T(s*3.1, 28.05, 9.2) @ RY(s*.2) @ Matrix.Diagonal((.9, .95, .9, 1))): lha_(B, 0, 0, 0)
        rail_(B, [(s*.3, 10.1), (s*1.9, 10.1)], Y1, .95, .9); rail_(B, [(s*.3, 8.3), (s*1.9, 8.3)], Y1, .95, .9)
        p_ = [(1.5, 8.2), (3.3, 8.2), (3.95, 8.7), (3.95, 9.75), (3.5, 10.2), (1.5, 10.2)]; B.prism(side(p_, s), 26.72, Y1+.02, 'grey')
    B.tube([(hx(v)*s, v, zf+.01) for s, v in [(1, yc-hh*math.cos(pi*i/24)) for i in range(25)]+[(-1, yc+hh*math.cos(pi*i/24)) for i in range(25)]], .045, 7, 'grey', closed=True); ladder(B, 0, UB+.3, Y1, zr, 'z-')
    B.prism([(-1.0, 10.27), (1.0, 10.27), (1.0, 11.4), (-1.0, 11.4)][::-1], UB+.1, 24.0, 'grey'); B.cube(.45, .5, .03, .45, 23.45, 11.42, 'black'); B.cube(.45, .5, .03, -.45, 23.45, 11.42, 'black'); B.cube(.03, .5, .45, 1.02, 23.45, 10.85, 'black'); rail_(B, [(-1.9, 13.0), (-1.9, 11.6)], 23.1, .9, 1.0) if 0 else None


# ---- her foremast -----------------------------------------------------------------------------------------------------------------------------
def fm(y): return lerp(4.1, 3.75, (y-14)/12.9) if y < 26.9 else lerp(3.75, 2.72, (y-26.9)/12.3)
def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, N1, fm(11.6)), (0, 26.9, fm(26.9))], .46, 28, 'grey'); M_.tube([(0, 26.8, fm(26.8)), (0, 45.9, fm(46.1))], .34, 24, 'grey')
    M_.loft([[(x, v, fm(v)+d) for x, d in ((-w_, -.62), (w_, -.62), (w_, .55), (-w_, .55))] for v, w_ in ((25.9, .5), (26.9, .56), (28.3, .92), (28.4, .92))], 'grey', caps=True); rail_(M_, [(-.9, 4.25), (.9, 4.25), (.9, 3.1), (-.9, 3.1)], 28.4, .95, .9, closed=True)
    for s in S_: M_.tube([(s*2.42, N1, -.12), (s*2.38, 14.9, .04), (s*.42, 26.9, 3.72)], .3, 22, 'grey')
    # the star its office stands on
    ys = 31.95; zc = fm(ys); o = [(r*math.sin(2*pi*(i+.5)/8), zc+r*math.cos(2*pi*(i+.5)/8)) for i in range(8) for r in (3.2,)]; deck_(M_, o, ys, .1); M_.tube([(x, ys+.25, z) for x, z in o], .03, 5, 'grey', closed=True); [M_.rod((x, ys, z), (x, ys+.25, z), .03, 5, 'grey') for x, z in o]
    for i in range(8): a = 2*pi*(i+.5)/8; M_.push(T(0, ys-.1, zc) @ RY(a)); M_.side([(.25, 0), (3.1, 0), (3.1, -.12), (.3, -1.25)], .09, 0, mat='grey'); M_.pop()
    M_.lathe([(.36, 30.1), (.5, 30.2), (.5, 30.45), (.36, 30.6)], 0, 0, zc, 'y', 24, 'grey')
    for v, h in ((39.17, 8.07), (44.3, 3.9)): yard_on(M_, v, fm(v)+.35, h, .11 if h > 5 else .08); M_.rod((-h*.95, v-.55, fm(v)+.3), (h*.95, v-.55, fm(v)+.3), .025, 5, 'rail') if h > 5 else None
    [M_.tube([(s*.25, 41.6, fm(41)), (s*3.2, 39.25, fm(39)+.35)], .03, 5, 'rail') for s in S_]; [M_.box(.16, .3, .16, s*7.9, 39.5, fm(39)+.35, .03, 'white') for s in S_]
    for v, r in ((36.6, .9), (42.4, .8)): M_.rod((0, v, fm(v)), (0, v+.1, fm(v)+r+.3), .06, 8, 'grey'); M_.cyl(.16, .35, 0, v+.2, fm(v)+r+.3, 'y', 12, .02, 'grey')
    zt = fm(46)+.45; M_.box(.3, .5, .9, 0, 45.2, zt-.2, .05, 'grey'); pole(M_, (0, 44.6, zt), (0, 51.5, zt), table([(44.6, .09), (48, .07), (51.5, .035)])); ladder(M_, .38, 28.5, 44.8, fm(36), 'x+') if 0 else None
    for v in (48.0, 51.3): [M_.rod((-.85, v, zt+d), (.85, v, zt+d), .025, 4, 'grey') for d in (-.3, .3)]; M_.rod((0, v, zt-.4), (0, v, zt+.4), .03, 5, 'grey')


# ---- her funnels -------------------------------------------------------------------------------------------------------------------------------
FF, FA = -2.1, -26.0
def funnel(F, zc, s0, top, foot, L_=3.15, W_=2.0, dz=1):
    "a flat-sided round-ended stack: plain plate flared at its foot, a fat rolled lip, a slatted cage in its mouth, hoops, steam pipes up its ends"
    K = lambda k, v, d=0: [(x, v, z+d) for x, z in caps(W_*k, L_*k if k < 1 else L_+W_*(k-1), zc, None)] if 0 else [(x, v, z+d) for x, z in cap_(W_+k, L_+k, zc)]
    F.loft([K(k, v) for v, k in ((s0, .55), (s0+.5, .32), (s0+1.1, .1), (s0+1.7, .0), (top-.62, .0))], 'grey', caps=False); F.loft([K(k, v) for v, k in ((top-.64, .0), (top-.56, .1), (top-.34, .17), (top-.1, .15), (top, .06), (top, -.1), (top-.5, -.16), (top-1.9, -.18))], 'dark', caps=False); F.prism([(x, z) for x, _, z in K(-.17, 0)], top-1.95, top-1.85, 'black')
    for v in (21.6, 18.25, 15.45):
        if v < top-1: F.tube(K(.03, v), .045, 6, 'grey', closed=True)
    for e in [lerp(-L_+.5, L_-.5, i/8) for i in range(9)]: w = W_*.9 if abs(e) < L_-W_ else max(.3, math.sqrt(max(0, W_**2-(abs(e)-(L_-W_))**2))*.9); F.tube([(w*math.cos(t), top-.1+.42*math.sin(t), zc+e) for t in [pi*i/10 for i in range(11)]], .035, 5, 'dark')
    F.tube([(0, top-.05, zc-L_+.3), (0, top+.35, zc-L_*.6), (0, top+.35, zc+L_*.6), (0, top-.05, zc+L_-.3)], .035, 5, 'dark')
    for x, y in ((0, top+1.15),): F.tube([(x, top-1.8, zc), (x, y, zc)], .18, 16, 'dark')
    for s in S_:
        F.push(T(s*(W_-.0), top-1.35, zc) @ RY(s*pi/2)); F.lathe([(.2, 0), (.27, .02), (.27, .06), (.2, .06), (.2, .02), (0, .02)], ax='z', seg=24, mat='dark'); F.pop(); F.rungs(s*W_, s0+1.9, top-.7, zc-.9, 'x+' if s > 0 else 'x-', .42, .36, .1)
def cap_(w, l, zc, n=14): return [(w*math.cos(t), zc+(l-w)+w*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]+[(w*math.cos(t), zc-(l-w)+w*math.sin(t)) for t in [pi+pi*i/n for i in range(n+1)]]
def funnels(out, LAMPS):
    F = P('Funnel_Fore'); out.append(F); F.crease = 30; funnel(F, FF+.12, 11.5, 24.85, 0, 3.15, 2.05)
    G = P('Funnel_After'); out.append(G); G.crease = 30; funnel(G, FA, 11.35, 24.95, 0, 3.1)
    # the lamp platforms: a screened gallery round either side of the fore one's after end, and across the after one's fore end
    for p, zc, L_, q, y0, y1 in ((F, FF, 3.15, [(1.95, -2.9), (2.9, -3.0), (3.75, -3.6), (4.1, -4.4), (4.05, -5.4), (3.3, -6.1), (1.2, -6.35)], 18.45, 19.15), (G, FA, 3.35, [(1.95, -25.9), (2.9, -25.8), (3.35, -25.3), (4.1, -24.0), (4.05, -22.9), (3.3, -22.15), (1.2, -21.95)], 19.25, 20.05)):
        p.prism(both(q if q[0][1] < q[-1][1] else q[::-1]), y0, y0+.1, 'grey'); 
        for s in S_:
            a = [(s*x, z) for x, z in q]; p.loft([[(x*k, v, zc+(z-zc)*k) for v, k in ((y0+.05, 1), (y1, 1), (y1, .985), (y0+.05, .985))] for x, z in a], 'grey', caps=True); p.tube([(x, y1, z) for x, z in a], .05, 7, 'grey')
            lz = -4.31 if p is F else -23.8; p.lathe([(.5, y0+.1), (.5, y0+.35), (0, y0+.35)], s*3.2, 0, lz, 'y', 28, 'grey'); LAMPS.append((s*3.2, y0+.35, lz, s))
            for z in ((-3.5, -5.3) if p is F else (-23.0, -25.2)): fin(p, [(s*1.7, y0, z), (s*3.5, y0, z), (s*1.7, y0-1.3, z)], th=.07)
            # the trunk that runs down under it
            z = -4.4 if p is F else -23.7; p.loft([[(s*x, v, z+e) for x, e in ((1.8, -k), (w1, -k), (w1, k), (1.8, k))] for v, w1, k in ((17.5, 2.15, .3), (18.0, 2.6, .42), (y0, 2.8, .42))], 'grey', caps=True); p.tube([(s*2.35, 17.7, z), (s*2.35, 16.8, z), (s*2.2, 16.0, z+(.5 if p is F else -.7)), (s*2.15, 14.0, z+(.5 if p is F else -.7))], .17, 14, 'grey'); rail_(p, [a[i] for i in range(1, len(a))], y1-.1, .7, 1.0)
        y = y0+.02; p.tube([(-1.2, y1, q[-1][1]), (1.2, y1, q[-1][1])], .05, 7, 'grey'); p.beam((-1.2, (y0+y1)/2+.03, q[-1][1]), (1.2, (y0+y1)/2+.03, q[-1][1]), .05, y1-y0, 'grey')
    # the siren's cages before the fore one
    for v in (20.4, 22.2): deck_(F, [(-1.0, .95), (1.0, .95), (1.0, 1.9), (-1.0, 1.9)], v, .07); rail_(F, [(-1.0, 1.0), (-1.0, 1.85), (1.0, 1.85), (1.0, 1.0)], v, .9, .9)
    for s in S_: F.lathe([(.08, 0), (.08, .5), (.2, .9), (.24, .95)], s*.45, 22.25, 1.45, 'y', 18, 'brass'); F.beam((s*.9, 20.35, .95), (s*.9, 19.6, .9), .06, .06, 'grey')


# ---- the stands of her fore pom-poms, her hangars, the wings of her upper 5.25-inch ------------------------------------------------------------------
WF = [(8.3, -5.0), (11.2, -5.0), (13.4, -4.6)]+[(12.96+2.85*math.sin(t), -1.94-2.85*math.cos(t)) for t in [lerp(.25, pi/2+.35, i/14) for i in range(15)]]+[(15.05, 1.1), (13.05, 3.9), (9.75, 3.8), (8.3, 3.2)]
WA = [(8.4, -36.3), (9.5, -36.3), (10.87, -34.8), (12.57, -29.95)]+[(12.74+2.85*math.sin(t), -26.33-2.85*math.cos(t)) for t in [lerp(.3, pi-.35, i/16) for i in range(17)]]+[(11.4, -22.9), (8.6, -22.9)]
def disc(p, s, x, y, z, r, a0, a1, g=1.05, dark=True):
    "a pom-pom's flat round stand with a walk of grating hung out round part of it"
    p.lathe([(0, y-.24), (r-.12, y-.24), (r, y-.16), (r, y-.02), (r-.05, y)], s*x, 0, z, 'y', 64, 'grey'); p.lathe([(r-.04, 0), (0, 0)], s*x, y+.004, z, 'y', 64, 'deck'); A = [lerp(a0, a1, i/36) for i in range(37)]; P_ = lambda a, q, v: (s*(x+q*math.sin(a)), v, z+q*math.cos(a))
    for k, w in ((r+g, .05), (r+g*.34, .018), (r+g*.67, .018)): p.tube([P_(a, k, y-.06) for a in A], w, 6, 'grey' if w > .03 else 'rail')
    [p.beam(P_(a, r-.05, y-.06), P_(a, r+g, y-.06), .035, .05, 'rail') for a in A]; [p.tube([P_(a, r+g-.1, y-.1), P_(a, r-.4, y-.95)], .05, 7, 'grey') for a in A[3::10]]
def midships(out):
    B = P('Hangars'); out.append(B); B.crease = 26; block(B, [(1.25, 2.3), (1.25, 5.0)], N1-.04, 13.2); H2 = [(2.9, -5.9), (8.3, -5.9), (8.3, -.2), (6.55, 1.95), (2.9, 1.95)]
    for s in S_:
        o = side(H2, s); B.prism(o, N1-.05, P2-.2, 'grey', bottom=False, top=False); deck_(B, o, P2-.12, .1)
        disc(B, s, 5.9, P1, 5.3, 3.25, .1, 2.7); B.lathe([(2.2, N1-.02), (2.2, P1-.2)], s*5.9, 0, 5.3, 'y', 44, 'grey'); disc(B, s, 7.35, P2, -2.1, 3.2, .05, 2.75, 1.0)
        rail_(B, [(s*3.0, 1.85), (s*6.5, 1.85)], P2-.1, 1.0, 1.1); rail_(B, [(s*3.0, -5.8), (s*6.4, -5.8)], P2-.1, 1.0, 1.1); door_(B, s*4.3, N1, 1.95, 0, .75, 1.75); door_(B, s*7.5, N1, .87, s*.85, .75, 1.75) if 0 else None
        # floats on her side, two of them on end; her red locker
        for z in (6.85, 4.75): float_(B, T(s*8.3, 10.1, z) @ RY(s*pi/2) @ RZ(pi/2), 2.6, 1.45)
        float_(B, T(s*8.3, 11.8, -.9) @ RY(s*pi/2), 3.0, 1.5); B.box(.35, .9, .95, s*8.45, 10.6, 9.15, .04, 'red'); ports_(B, (8.3, 2), (8.3, -5.9), 13.4, (.3, .78), .17) if s > 0 else None
        # the hangar's mouth, its shutter down; the louvres over it
        b = MD(5, -6); B.box(5.9, 6.2, .1, s*4.9, b+3.1, -5.93, .03, 'grey'); [B.beam((s*2.1, b+.15+.33*i, -5.99), (s*7.7, b+.15+.33*i, -5.99), .05, .05, 'grey') for i in range(18)]; [B.beam((s*x, b, -6.0), (s*x, b+6.25, -6.0), .1, .1, 'grey') for x in (2.0, 7.8)]; B.beam((s*1.9, b+6.25, -6.02), (s*7.9, b+6.25, -6.02), .16, .2, 'grey')
        for i in range(5): B.cube(4.6, .06, .03, s*5.2, 13.6+.2*i, -5.92, 'dark')
        # the jib's rest: a railed shelf off the hangar's corner
        B.loft([[(s*x, v, z) for x, v in ((8.3, 12.3), (9.7, 12.3), (9.7, 12.2), (8.3, 11.3))] for z in (-5.85, -4.3)], 'grey', caps=True); B.beam((s*9.3, 12.3, -4.9), (s*9.3, 13.5, -4.9), .3, .3, 'grey')
        steps(B, (s*3.4, N1, 4.6), (s*3.3, P2-.1, 1.9), .6)
    A = P('Shelter_Deck'); out.append(A); A.crease = 26
    for W, g in ((WF, (12.96, -1.94)), (WA, (12.74, -26.33))):
        for s in S_:
            A.prism(side(W, s), low, S-.1, 'grey', bottom=False, top=False); deck_(A, side(W, s), S, .12); A.lathe([(2.5, -.02), (2.5, .05), (0, .05)], s*g[0], S, g[1], 'y', 56, 'grey')
    for s in S_:
        for x, z in ((12.62, 7.67), (12.02, -39.28)): b = MD(x, z); A.lathe([(2.5, b-.2), (2.5, b+.1), (0, b+.1)], s*x, 0, z, 'y', 56, 'grey')
        rail_(A, [(s*15.0, 1.3), (s*13.05, 3.8), (s*9.8, 3.7)], S, 1.0, 1.3) if 0 else None; float_(A, T(s*10.6, S+.05, 2.2) @ RY(s*.1) @ RX(-pi/2), 3.0, 1.5); float_(A, T(s*10.6, S+.45, 2.2) @ RY(s*.1) @ RX(-pi/2), 3.0, 1.5)
        for k in (0, 1): float_(A, T(s*10.5, S+.05+.4*k, -32.0) @ RY(s*(pi/2-.3)) @ RX(-pi/2), 3.0, 1.5)
        steps(A, (s*11.9, MD(11, -20), -19.9), (s*11.2, S, -22.9), .75); steps(A, (s*11.0, MD(11, -8), -8.0), (s*10.6, S, -5.0), .75); ports_(A, (13.05, 3.9), (9.75, 3.8), 7.8, (.3, .7), .17) if 0 else None


# ---- her catapult: the track across her, a track either hand along her deck, turntables where they meet --------------------------------------------
def catapult(out, cat_track):
    K = P('Catapult_Track'); out.append(K); y = MD(0, -13.45)-.02; cat_track(K, y, -13.45, 15.2, .65)
    for s in S_:
        x = s*5.0
        for z0, z1 in ((-6.3, -12.2), (-14.7, -21.4)):
            for e in (-.62, .62): K.beam((x+e, y+.34, z0), (x+e, y+.34, z1), .16, .1, 'grey'); K.beam((x+e, y+.18, z0), (x+e, y+.18, z1), .05, .34, 'grey'); K.beam((x+e, y+.04, z0), (x+e, y+.04, z1), .3, .05, 'grey')
            n = 5; [K.beam((x-.62, y+.16, lerp(z0, z1, i/n)), (x+.62, y+.16, lerp(z0, z1, i/n)), .1, .14, 'grey') for i in range(n+1)]; K.cube(2.0, .03, abs(z1-z0), x, y+.02, (z0+z1)/2, 'deck')
        K.ring(1.15, .09, x, y+.36, -13.45, 'y', 40, 8, 'grey'); K.ring(.8, .06, x, y+.36, -13.45, 'y', 36, 7, 'grey'); [K.beam((x+.8*math.cos(a), y+.34, -13.45+.8*math.sin(a)), (x+1.15*math.cos(a), y+.34, -13.45+1.15*math.sin(a)), .08, .06, 'grey') for a in [pi*i/4+.2 for i in range(8)]]
        K.box(1.5, .5, .8, s*9.6, y+.3, -13.45, .2, 'grey') if 0 else None; b = MD(12, -17); K.loft([[(s*12.2+a*k, b+v, -17.4+c*k) for a, c in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))] for v, k in ((-.05, 1), (.2, 1), (.38, .6))], 'grey', caps=True)
    K.cube(30.0, .03, 2.0, 0, y+.02, -13.45, 'deck')


# ---- her after superstructure ----------------------------------------------------------------------------------------------------------------
AH = [(3.3, -55.6), (7.72, -49.85), (7.95, -44.0), (8.25, -37.0), (8.65, -31.0), (8.9, -21.5)]
def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 22; block(B, AH, low, BD); B.prism(both([(1.8, -41.85), (1.8, -40.2)]), BD-.04, AB-.2, 'grey', bottom=False, top=False); deck_(B, both([(1.8, -41.8), (1.8, -40.2)]), AB-.16, .08); block(B, [(3.3, -48.9), (3.3, -41.8)], BD-.04, AB)
    rail_(B, [(3.2, -41.9), (3.2, -48.8), (-3.2, -48.8), (-3.2, -41.9)], AB, 1.0, 1.2); wl, sl = (AH[2], AH[3]), (AH[1], AH[0])
    for s in S_:
        # floats along her side and on the slant aft, her name, scuttles well apart
        for z in (-39.0, -44.66): x = 8.15 if z > -40 else 7.93; float_(B, T(s*(x-.02), 9.6, z) @ RY(s*(pi/2+.04)), 3.0, 1.5)
        for t in (.27, .72): float_(B, wallm(s, *sl, t, 9.7, 0), 2.7, 1.5)
        B.push(wallm(s, AH[2], AH[1], .72, 9.62, .03)); B.box(2.2, .66, .06, 0, 0, 0, .01, 'dark'); V_.name(B, 'LION', .42, .46); B.pop()
        ports_(B, AH[3], AH[4], 9.9, (.2, .6, .9), .17) if s > 0 else None; ports_(B, AH[2], AH[1], 10.75, (.16,), .17) if s > 0 else None; door_(B, s*3.3, BD, -45.5, s*pi/2, .75, 1.75); ports_(B, (3.3, -41.8), (3.3, -48.9), 14.9, (.2, .8), .17) if s > 0 else None
        float_(B, T(s*6.4, 9.6, -21.5), 2.9, 1.5); B.box(1.0, .9, .9, s*7.6, MD(7, -20.6)+.45, -20.7, .05, 'grey')
        rail_(B, [(s*a, c) for a, c in ((8.75, -25.0), (8.55, -31.0), (8.15, -37.0), (7.85, -44.0), (7.62, -49.8), (4.6, -53.8))], BD, 1.0, 1.9); rail_(B, [(s*1.0, -21.65), (s*8.8, -21.65), (s*8.8, -23.2)], BD, 1.0, 1.5)
        # the high-angle pair on their posts, the look-outs' tubs, a locker
        B.lathe([(.75, AB-.02), (.75, AB+.12), (.6, AB+.2), (.6, 17.9)], s*2.35, 0, -43.5, 'y', 32, 'grey'); lha_(B, s*2.35, 19.0, -43.5, s*pi/2); tub_(B, s*2.2, AB, AB+1.5, -47.55, 1.1); B.box(.8, .9, 2.2, s*.9, AB+.48, -45.6, .05, 'grey') if s < 0 else None
        # her after pom-poms: a drum, its flat disc
        B.lathe([(1.7, BD-.02), (1.7, PA_-.9), (2.6, PA_-.2)], s*3.05, 0, -53.6, 'y', 44, 'grey'); disc(B, s, 3.05, PA_, -53.6, 2.95, 0, 0.01, .02); rail_(B, [(s*(3.05+2.88*math.sin(a)), -53.6+2.88*math.cos(a)) for a in [lerp(.3, pi+.1, i/12) for i in range(13)]], PA_, 1.0, 1.1); [B.box(.5, .8, 1.0, s*6.6, BD+.42, z, .05, 'grey') for z in (-48.6,)]
        for x, z, l in ((6.9, -49.0, 1.6), (5.6, -47.0, 1.0)): B.box(.8, 1.0, l, s*x, BD+.52, z, .05, 'grey') if z > -48 else None
        b = MD(9, -50); B.box(.8, 1.3, .9, s*8.9, b+.65, -49.9, .06, 'grey'); [B.cyl(.26, .3, s*8.9+e, b+1.2, -49.9, 'x', 18, .02, 'grey') for e in (-.5, .5)]; B.lathe([(.16, 0), (.16, 1.0), (.3, 1.05), (.3, 1.25), (0, 1.3)], s*9.2, MD(9, -52.4), -52.4, 'y', 18, 'grey')
        # the white trays beside her funnel on their legs
        B.prism(side([(2.9, -28.4), (4.5, -28.4), (4.5, -25.4), (2.9, -25.4)], s), 14.0, 14.45, 'grey') if 0 else None; x0 = 4.15; B.prism(side([(x0, -28.0), (x0+1.35, -28.0), (x0+1.35, -26.3), (x0, -26.3)], s), 13.75, 14.2, 'grey', top=False); B.prism(side([(x0+.05, -27.95), (x0+1.3, -27.95), (x0+1.3, -26.35), (x0+.05, -26.35)], s), 13.8, 13.95, 'white'); [B.beam((s*x, BD, z), (s*x, 13.8, z), .09, .09, 'grey') for x in (x0+.12, x0+1.23) for z in (-27.9, -26.4)]
    door_(B, 0, MD(0, -55), -55.6, pi, .8, 1.75); [B.port(x, 10.3, -55.6, 'z-', .17) for x in (-1.8, 1.8)]; deck_(B, [(-3.1, -54.9), (3.1, -54.9), (3.1, -50.9), (-3.1, -50.9)], PA_-.04, .14)


# ---- her cranes, her boats, her mainmast -------------------------------------------------------------------------------------------------------
def cranes(out):
    "her two cranes, each turned forward: a cab on its pedestal, the jib a lattice climbing to a stubby head and bending down to its tip"
    for s, nm in ((1, 'Port'), (-1, 'Starboard')):
        C = P(f'Crane_{nm}'); out.append(C); C.crease = 28; x, z = s*6.9, -24.7
        C.lathe([(.85, BD-.02), (.85, 12.45), (1.15, 12.5), (1.15, 12.72), (0, 12.72)], x, 0, z, 'y', 40, 'grey'); C.box(2.1, .2, 2.5, x, 12.8, z, .04, 'grey')
        for e in (-.95, .95): C.side([(z-1.2, 12.85), (z+1.1, 12.85), (z+1.25, 13.7), (z+.3, 15.3), (z-.45, 15.75), (z-1.2, 15.3)], .1, x+e, mat='grey')
        C.box(1.8, 1.9, .9, x, 13.8, z-.75, .05, 'grey'); C.cyl(.42, 1.5, x, 15.25, z-.1, 'x', 24, .03, 'grey'); C.cyl(.4, 1.6, x, 13.7, z+.3, 'x', 24, .03, 'dark'); C.cube(.7, .6, .04, x, 14.2, z-1.22, 'black')
        A, E, H = (s*7.0, 13.2, -23.6), (s*8.75, 14.6, -12.9), (s*9.27, 13.75, -4.6); R = [(A, .78, .0, 1.0), (at_(A, E, .5), .74, .0, 1.15), (E, .55, -.1, 1.9), (at_(E, H, .45), .45, .0, .9), (H, .28, .0, .45)]
        c = lambda r: [(r[0][0]+e*r[1], r[0][1]+v, r[0][2]) for e, v in ((-1, r[2]), (1, r[2]), (1, r[3]), (-1, r[3]))]
        for a, b, n in zip(R, R[1:], (5, 5, 4, 4)):
            a, b = c(a), c(b); [C.tube([a[j], b[j]], .075, 8, 'grey') for j in range(4)]; pt = lambda j, t: at_(a[j], b[j], t)
            for i in range(n):
                for j, k in ((0, 3), (1, 2)): C.rod(pt(j if i % 2 else k, i/n), pt(k if i % 2 else j, (i+1)/n), .035, 5, 'grey'); C.rod(pt(j, (i+1)/n), pt(k, (i+1)/n), .035, 5, 'grey')
                for j, k in ((0, 1), (3, 2)): C.rod(pt(j, i/n), pt(k, (i+1)/n), .03, 5, 'grey'); C.rod(pt(j, (i+1)/n), pt(k, (i+1)/n), .035, 5, 'grey')
        for p_, r in (((E[0], E[1]+2.0, E[2]), .36), ((H[0], H[1]+.25, H[2]+.1), .38)): [C.lathe([(r, -.04), (r, .04), (0, .04)], p_[0]+e, p_[1], p_[2], 'x', 26, 'grey') or C.lathe([(0, -.04), (r, -.04)], p_[0]+e, p_[1], p_[2], 'x', 26, 'grey') for e in (-.16, .16)]
        for e in (-.2, .2): C.rod((x+e, 15.65, z-.1), (E[0]+e, E[1]+2.1, E[2]), .018, 5, 'rail'); C.rod((E[0]+e, E[1]+2.1, E[2]), (H[0]+e, H[1]+.62, H[2]), .018, 5, 'rail')
        C.box(.24, .42, .24, H[0], H[1]-.35, H[2]+.2, .05, 'dark')
def boats(out):
    B = P('Boats'); out.append(B); D = BD
    # the great open launch outermost and a cabin boat inboard of her, a boat's crib under each
    for s in S_: pulling(B, s*6.75, D+1.2, -34.4, s*.06, 12.4, 3.3, 1.75); crib(B, s*6.75, D, -34.4, 12.4, 3.3, 2.4, 0); motorboat(B, s*3.55, D+1.2, -34.9, s*.02, 12.2, 2.9, 1.5); crib(B, s*3.45, D, -34.9, 12.2, 2.9, 2.4, 0)
    # three more across her middle on a raised stand, higher than the rest
    B.prism([(-2.9, -37.6), (2.9, -37.6), (2.9, -32.4), (-2.9, -32.4)], 14.6, 14.85, 'grey') if 0 else None
    for x in (-2.15, 0, 2.15): picket(B, x, 15.15, -34.9, 0, 7.4, 2.05, 1.05)
    for z in (-32.6, -37.2): B.beam((-3.0, 14.95, z), (3.0, 14.95, z), .3, .3, 'grey'); [B.beam((x, D, z), (x, 14.9, z), .22, .22, 'grey') for x in (-1.0, 1.0)]
    for s in S_: pulling(B, s*6.3, D+.3, -45.2, s*.28, 5.0, 1.5, .65, 'dark'); pulling(B, s*4.55, D+.3, -44.6, 0, 4.4, 1.4, .6)
def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; z = -38.9; M_.tube([(0, BD, z), (0, 33.0, z)], .34, 24, 'grey'); M_.lathe([(.6, 0), (.6, .1), (.42, .2), (0, .2)], 0, BD, z, 'y', 24, 'grey'); pole(M_, (0, 30.6, z+.55), (0, 37.5, z+.55), table([(30.6, .2), (34, .15), (37.5, .07)])); [M_.box(.6, .34, 1.15, 0, v, z+.25, .05, 'grey') for v in (31.0, 32.7)]
    yard_on(M_, 31.2, z-.4, 3.75, .09); yard_on(M_, 33.3, z+.8, 3.65, .08); M_.lathe([(.1, 0), (.14, .1), (0, .24)], 0, 37.45, z+.55, 'y', 12, 'dark')
    for s in S_: M_.rod((s*3.6, 33.35, z+.8), (0, 37.3, z+.55), .014, 4, 'rail'); M_.rod((s*3.6, 31.2, z-.4), (0, 32.9, z), .014, 4, 'rail')
def cutter(out):
    "the cutter either hand of her low house, swung in under a pair of curved davits"
    B = P('Cutters'); out.append(B)
    for s in S_:
        z = 16.6; x = ME(z)-2.0; y = MD(x, z); pulling(B, s*x, y+.5, z, 0, 8.6, 2.2, .95); [B.box(1.5, .5, .2, s*x, y+.25, z+e, .03, 'grey') for e in (-2.2, 2.2)]
        for e in (-3.6, 3.6): X = ME(z+e)-.45; Y = MD(X, z+e); B.lathe([(.24, 0), (.24, .5), (.16, .6)], s*X, Y, z+e, 'y', 16, 'grey'); B.tube([(s*X, Y, z+e), (s*X, Y+2.0, z+e), (s*(X-.25), Y+2.9, z+e), (s*(X-.95), Y+3.35, z+e), (s*(X-1.6), Y+3.2, z+e)], .12, 12, 'grey'); B.rod((s*(X-1.6), Y+3.15, z+e), (s*(X-1.6), Y+1.6, z+e), .02, 5, 'rail')
