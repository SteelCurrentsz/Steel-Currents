"""(Remodeled) Steel Currents: Naval Battles. USS Iowa (BB-61) as in 1945: everything over her main deck, traced off the owner's pictures of her, their cameras solved together and her plan and side read on a
metre grid: metres, x to port, y over her waterline, z forward of midships. Plain plate, as the pictures have it. What she shares with the Missouri of 1991 comes from missouri_up.py."""
from common import *
import math, fine, usn_cruiser as us, usn_battleship as bb
from usn_cruiser import *
from usn_battleship import *
from usn_fine import mk37f
from fine import put, wire
from decks import *
from missouri_up import M, sd, arc, box, bul, rail, oval_, holes, slot, louvre, can, glasses, pane, lamp, main_director, funnel

S1, S2, FB, WK, PH = 7.56, 9.85, 12.1, 14.1, 16.75                                # first and second superstructure decks, flag deck, the glazed bridge's floor, the open bridge over it
TB, TW, QF, QM = 23.8, 31.2, 13.3, 15.3                                            # her tower's base roof and upper walk, the quads' floors amidships
W0 = lambda z: 12.1+(z+36.9)*.525                                                  # her after end's side, one flush wall
H1_ = [(W0(-53.95), -53.95), (W0(-37.3), -37.3), (12.1, 15.2), (13.0, 18.5), (13.0, 30.9), (7.9, 39.3)]
H2_ = [(W0(-53.95), -53.95), (W0(-39.3), -39.3), (8.45, -39.3), (8.45, 3.0), (8.9, 3.6), (9.6, 5.2), (9.6, 13.9), (7.45, 18.8), (4.3, 23.4)]
QUADS = [(4.25, None, 87.3, .5), (11.8, S1, 21.1, 1.2), (4.85, 16.95, 10.0, 1.2), (6.0, QF, -15.35, pi/2), (5.5, QM, -20.7, pi/2), (6.0, QF, -26.25, pi/2), (5.3, S2, -43.8, pi/2), (13.35, None, -48.1, pi/2), (4.55, None, -129.9, 2.9)]
OER = [(1.95, None, 133.4, .2), (3.95, None, 96.2, .5), (13.45, None, 36.3, 1.1), (11.45, None, 39.8, 1.0), (9.45, None, 43.3, .9), (15.0, S1, 13.5, pi/2), (15.0, S1, 11.25, pi/2), (15.0, S1, 9.0, pi/2)]+[(13.35, S1, z, pi/2) for z in (-6.2, -9.25, -12.25, -15.35, -18.35)]+[
      (10.0, S2, -15.75, pi/2), (10.0, S2, -19.1, pi/2), (8.0, FB, 1.3, pi/2), (8.0, FB, -2.2, pi/2), (4.55, S2, -48.6, 2.2), (13.4, None, -63.2, pi/2), (13.4, None, -66.25, pi/2), (7.1, None, -80.7, 1.9), (4.85, None, -82.7, 2.0), (4.95, None, -89.25, 2.2), (1.55, None, -88.9, pi)]


def mushroom(p, x, y, z, r=.26, h=.75):
    """A vent as hers are: a plain can, its cap a little wider."""
    r *= .94; p.lathe([(r*1.08, 0), (r*1.08, .06), (r*.88, .08), (r*.88, h*.58), (r, h*.62), (r, h*.96), (r*.9, h), (0, h+.02)], x, y, z, 'y', 24, 'grey')
def mesh_(p, x, y, z, w, h, n, m, bow=.0):
    """An aerial's wire sheet in its frame."""
    f = lambda a: z-bow*(1-(2*a)**2); [p.tube([(x+w*(i/8-.5), y+h*k/m, f(i/8-.5)) for i in range(9)], .035 if k in (0, m) else .016, 4 if k in (0, m) else 3, 'grey') for k in range(m+1)]; [p.rod((x+w*(i/n-.5), y, f(i/n-.5)), (x+w*(i/n-.5), y+h, f(i/n-.5)), .035 if i in (0, n) else .016, 4 if i in (0, n) else 3, 'grey') for i in range(n+1)]
def inset(o, d):
    """An outline drawn in by `d` all round, so a deck's edge stands inside the screen round it."""
    n = len(o); g = 1 if area(o) > 0 else -1; q = []
    for i in range(n):
        (a, b), (c, e), (f, h) = o[i-1], o[i], o[(i+1) % n]; l, m = math.hypot(c-a, e-b) or 1, math.hypot(f-c, h-e) or 1; n1, n2 = (-(e-b)/l*g, (c-a)/l*g), (-(h-e)/m*g, (f-c)/m*g); k = max(.35, 1+n1[0]*n2[0]+n1[1]*n2[1]); q.append((c+d*(n1[0]+n2[0])/k, e+d*(n1[1]+n2[1])/k))
    return q
def plate(p, o, y, th=.14, dk='deck'): q = inset(o, .05); p.prism(q, y-th, y, 'grey', top=False); p.prism(q, y, y+.006, dk, bottom=False)


def gallery(p, hw, zf, za, y, d=.42, n=44, drop=.85):
    """The walk round a funnel's hood on its close webs, each a plate with two faces."""
    o = oval_(0, hw-.03, za+.03, zf-.03, n, 2.35); q = oval_(0, hw+d, za-d, zf+d, n, 2.35); p.loft([[(x, y-.08, z) for x, z in o], [(x, y-.08, z) for x, z in q], [(x, y, z) for x, z in q], [(x, y, z) for x, z in o]], 'grey', caps=False)
    for i in range(0, n, 2): (a, b), (c, e) = o[i], q[i]; pane(p, [(a, y-.07, b), (c, y-.07, e), (c, y-.2, e), (a, y-drop, b)], .05, 'grey')
    lines_on(p, [(x*.99, z) for x, z in q]+[(q[0][0]*.99, q[0][1])], y, h=1.0, every=1.1)


def houses(out, MD):
    """Her two lower superstructure decks, the handling houses her 5-inch stand on, the flag deck's house: portholes, doors, ladders, rails."""
    A = P('Main_House'); A.crease = 34; out.append(A); h = M(H1_); A.prism(h, MD(8, 30)-.35, S1, 'grey', bottom=False, top=False); A.prism(h, S1, S1+.006, 'deck', bottom=False); A.tube([(x, S1, z) for x, z in h], .04, 5, 'grey', closed=True)
    B = P('First_House'); B.crease = 34; out.append(B); h = M(H2_); box(B, h, S1, S2)
    for s in (1, -1):                                                             # handling houses: three below, two above
        for p, x0, x1, za, zb, c, v0, v1 in ((A, 11.9, 14.85, 2.9, -2.5, .55, MD(13, 0)-.3, S1), (A, 11.9, 14.85, -21.9, -27.3, .55, MD(13, -25)-.3, S1), (B, 9.0, 10.75, 12.4, 6.9, .5, S1, S2), (B, 8.3, 10.75, -5.7, -11.2, .5, S1, S2), (B, 8.3, 10.75, -31.1, -36.6, .5, S1, S2)):
            o = [(x0, zb), (x1-c, zb), (x1, zb+c), (x1, za-c), (x1-c, za), (x0, za)]; box(p, sd(o, s), v0, v1)
        for z in (29.0, 24.6, 18.6, 10.5, 4.6, -5.4, -8.6, -13.2, -20.5, -31.5, -35.0): x = 13.0 if z > 18.5 else 12.1; A.port(s*x, 6.65, z, 'x+' if s > 0 else 'x-', .17)
        for z in (-42.0, -44.4, -47.2, -53.6): put(A, T(s*W0(z), 6.75, z) @ RY(s*(pi/2+math.atan(.525))), P.port, 0, 0, 0, 'z+', .17); put(A, T(s*W0(z), 9.15, z) @ RY(s*(pi/2+math.atan(.525))), P.port, 0, 0, 0, 'z+', .17) if z > -46 else None
        put(A, T(s*W0(-50.6), 6.05, -50.6) @ RY(s*(pi/2+math.atan(.525))), P.door, 0, 0, 0, 'z+', .8, 1.7); put(A, T(s*W0(-37.6), 6.05, -37.6) @ RY(s*(pi/2+math.atan(.525))), louvre, 1.6, 1.5, 9); put(A, T(s*W0(-53.3), 8.6, -53.3) @ RY(s*(pi/2+math.atan(.525))), louvre, 1.3, 1.5, 9)
        A.door(s*12.1, 5.95, -34.0, 'x+' if s > 0 else 'x-', .8, 1.7); A.door(s*12.1, 5.95, 5.2, 'x+' if s > 0 else 'x-', .8, 1.7); A.tube([(s*(W0(z)+.06), 7.35, z) for z in (-41.2, -47.6)], .05, 5, 'grey'); A.tube([(s*(W0(z)+.06), 6.95, z) for z in (-41.2, -47.6)], .05, 5, 'grey')
        for z in (21.4, 20.0, 15.6, 13.0): t = H2x(z); B.port(s*t, 8.95, z, 'x+' if s > 0 else 'x-', .17) if z < 14 else put(B, T(s*t, 8.95, z) @ RY(s*(pi/2-.43)), P.port, 0, 0, 0, 'z+', .17)
        for z in (-14.2, -17.0, -19.5, -22.5, -29.4): B.port(s*8.45, 8.95, z, 'x+' if s > 0 else 'x-', .17)
        B.door(s*8.45, S1+.1, -30.6, 'x+' if s > 0 else 'x-', .8, 1.7); [B.cube(.08, .1, .1, s*10.78, 9.3, 8.4-.32*k, 'dark') for k in range(4)]; [B.cube(.08, .1, .1, s*10.78, 9.3, -35.4+.32*k, 'dark') for k in range(4)]
        # ladders between her decks
        for p, a, b in ((A, (12.9, 5.95, 16.2), (11.8, S1, 14.9)), (A, (12.75, 5.95, -28.9), (12.75, S1, -30.6)), (B, (10.0, S1, 15.6), (9.2, S2, 13.9)), (B, (9.1, S1, -29.0), (9.1, S2, -30.7)), (B, (9.1, S1, -5.3), (9.1, S2, -3.6))): p.stairs((s*a[0], a[1], a[2]), (s*b[0], b[1], b[2]), .7)
        rail(A, sd([(12.05, -31.0), (12.05, -37.3), (W0(-39.0), -39.0)], s), S1); rail(A, sd([(12.95, 23.9), (12.95, 30.9), (7.9, 39.2)], s), S1); rail(A, sd([(12.1, 3.4), (12.1, 6.8)], s), S1); rail(A, sd([(12.05, -20.1), (12.05, -22.4)], s), S1)
        rail(B, sd([(8.45, -38.6), (8.45, -39.2), (W0(-39.4), -39.4), (W0(-42.0), -42.0)], s), S2); rail(B, sd([(7.6, 18.4), (9.55, 14.0), (9.55, 12.6)], s), S2); rail(B, sd([(8.4, -5.0), (8.4, -6.0)], s), S2); rail(B, sd([(9.55, 5.9), (8.9, 3.6), (8.4, 3.0), (8.4, -4.0)], s), S2)
    # a deckhouse's bulwark along her after end
    for s in (1, -1): bul(B, sd([(W0(-53.9), -53.9), (W0(-47.0), -47.0)], s), S2, S2+1.05, th=.06)
def H2x(z): return lerp(7.45, 4.3, (z-18.8)/4.6) if z > 18.8 else lerp(9.6, 7.45, (z-13.9)/4.9) if z > 13.9 else 9.6


OV = lambda hw, zf, za, n=44: oval_(0, hw, za, zf, n, 2.15)


def front(out):
    """Her bridge: the conning tower up through it on its raked foot, the flag deck's glazed wings, the long glazed bridge with its bulwark, the open bridge over it."""
    A = P('Bridge_House'); A.crease = 34; out.append(A)
    k = [(7.4, -4.2), (7.4, 3.0), (5.6, 5.6), (5.1, 8.5), (5.6, 11.4), (7.45, 14.3), (7.45, 18.7), (4.1, 23.4)]; wall = [(2.5, -4.3), (7.35, -4.3), (7.35, 2.6), (5.2, 5.6), (4.7, 8.5), (5.2, 11.4), (5.2, 13.2), (3.0, 13.2), (3.0, 20.5), (2.6, 23.2)]
    A.prism(M(wall), S2, FB, 'grey', bottom=False, top=False); fl = M([(2.5, -4.3)]+k); plate(A, fl, FB, .12)
    low = [(7.35, 14.35), (7.35, 18.7), (4.1, 23.3)]                                   # the flush front of the house under the flag deck
    o = M([(2.0, 14.35)]+low); A.prism(o, S2, FB, 'grey', bottom=False, top=False)
    for s in (1, -1):
        d = 'x+' if s > 0 else 'x-'; [A.port(s*7.35, 11.35, z, d, .17) for z in (16.9, 15.2, 1.6, -.6, -2.8)]; A.port(s*5.2, 11.3, 12.3, d, .17); [put(A, T(s*lerp(7.35, 4.1, t), 11.35, lerp(18.7, 23.3, t)) @ RY(s*(pi/2-.615)), P.port, 0, 0, 0, 'z+', .17) for t in (.28, .62)]
        # the lockers' box that hangs on her shoulder, open on top
        q = [(3.0, 24.5), (3.95, 24.75), (4.85, 23.4), (4.0, 23.2)]; A.prism(sd(q, s)[::-1], S2+.15, S2+.25, 'grey'); A.wall(sd(q, s), S2+.2, FB+.02, .07, 'grey', closed=True); A.tube([(x, FB+.02, z) for x, z in sd(q, s)], .05, 5, 'grey', closed=True)
        # her flag deck's bulwark and the windows over its fore part, a little roof
        w = [(3.0, 24.4), (4.15, 23.35), (7.4, 18.7), (7.4, 14.35)]; bul(A, sd(w, s), FB, 13.35, th=.07); bul(A, sd([(7.4, 14.35), (6.2, 13.4)], s), FB, 13.35, th=.07)
        for i in range(8): t = i/7; x, z = lerp(4.15, 6.5, t), lerp(23.35, 20.0, t); A.rod((s*x, 13.35, z), (s*x, WK-.05, z), .035, 5, 'grey')
        rail(A, sd([(5.55, 11.5), (5.05, 8.5), (5.55, 5.6), (7.35, 3.0)], s), FB); A.stairs((s*5.0, S2, 14.6), (s*6.3, FB, 13.4), .6) if False else None
        us.raft_rack if False else None
        A.stairs((s*4.1, FB, 13.6), (s*4.1, WK, 15.2), .6); basket(A, [(4.2, FB+.25, 23.9), (5.6, FB+.25, 21.9)], s) if False else None
        put(A, T(s*6.1, S2+.55, 21.2) @ RY(s*.955), netbox, 3.0, .7, .55)
        signal12(A, s*6.9, 13.3, 15.9, s*1.2); signal12(A, s*6.9, 13.3, 19.6, s*.9, .8)
    # her conning tower: an oval trunk, its foot raked forward to the deck
    C = P('Conning'); C.crease = 36; out.append(C); ring = lambda y, hw, zf, za: [(x, y, z) for x, z in OV(hw, zf, za)]
    C.loft([ring(S1-.05, 2.55, 28.9, 21.0), ring(12.0, 2.4, 26.5, 21.5)], 'grey', caps=False); C.loft([ring(11.9, 2.72, 26.75, 22.1), ring(18.42, 2.72, 26.75, 22.1)], 'grey', caps=False); C.prism(OV(2.72, 26.75, 22.1), 18.42, 18.43, 'deck', bottom=False); C.add([q for q in ring(11.9, 2.72, 26.75, 22.1)], [tuple(range(44))], 'grey'); C.tube(ring(18.42, 2.72, 26.75, 22.1), .05, 5, 'grey', closed=True); C.ring(0, 0, 0, 0, 0) if False else None
    for a in (-2.3, -1.35, -.45, .45, 1.35, 2.3): x, z = 2.72*math.sin(a), 24.42+2.33*math.cos(a); put(C, T(x, 17.9, z) @ RY(math.atan2(x/2.72**2, (z-24.42)/2.33**2)), P.cube, .85, .13, .06, 0, 0, 0, 'dark')
    C.lathe([(.95, 0), (.95, .16), (.72, .26), (.72, .42), (.5, .52), (0, .55)], 0, 18.42, 25.15, 'y', 30, 'grey'); C.lathe([(.14, 0), (.14, 1.05), (0, 1.1)], -.1, 18.9, 25.5, 'y', 12, 'grey')
    for x, z in ((1.35, 25.0), (-1.35, 25.0), (1.35, 24.2), (-1.35, 24.2)): C.lathe([(.12, 0), (.12, .55), (0, .58)], x, 18.42, z, 'y', 10, 'grey')
    C.box(.8, .5, .6, .25, 18.67, 23.5, .05, 'grey'); put(C, T(.25, 19.35, 23.5) @ RY(.5) @ RX(-.25), P.lathe, [(0, 0), (.25, .05), (.46, .17), (.44, .17), (0, .05)], seg=20, mat='grey'); C.rod((.25, 18.9, 23.5), (.25, 19.35, 23.45), .05, 6, 'grey')
    # the long bridge: its floor, the bulwark, posts of its windows, the deck over them
    B = P('Navigating_Bridge'); B.crease = 32; out.append(B); ol = [(1.6, 9.75), (6.25, 9.75), (6.25, 11.9), (5.95, 12.25), (5.95, 15.5), (5.45, 19.4), (3.6, 25.45), (2.2, 27.85)]; o = M([(1.6, 8.7)]+ol); plate(B, o, WK, .14); bul(B, M(ol), WK-.14, 15.42, th=.07)
    pw = M([(2.3, 15.6), (2.5, 20.2), (2.5, 22.6)]); B.prism(pw, WK, PH-.1, 'grey', bottom=False, top=False)                                     # the chart house abaft the conning tower
    B.prism(M([(2.3, 9.0), (2.3, 15.6)]), FB, PH-.1, 'grey', bottom=False, top=False)
    e = [(3.35, 9.2), (3.35, 18.1), (5.2, 18.1), (5.45, 19.4), (3.6, 25.45), (2.2, 27.85)]; U = M(e); B.prism(U, 16.5, PH, 'grey', top=False); B.prism(U, PH, PH+.006, 'deck', bottom=False)
    run = [(5.55, 19.1), (3.6, 25.45), (2.2, 27.85)]; line = sd(run, 1)+sd(run, -1)[0:]; line = [(5.5, 19.3), (3.6, 25.45), (2.2, 27.85), (-2.2, 27.85), (-3.6, 25.45), (-5.5, 19.3)]
    for (a, b), (c, d) in zip(line, line[1:]):                                   # posts, the fascia, the leaning panels over it
        n = max(1, round(math.hypot(c-a, d-b)/.78)); nx, nz = (b-d), (c-a); l = math.hypot(nx, nz); nx, nz = (nx/l, nz/l) if nx*a+nz*(b-15) > 0 else (-nx/l, -nz/l)
        for i in range(n+1): x, z = lerp(a, c, i/n), lerp(b, d, i/n); B.rod((x, 15.4, z), (x, 16.55, z), .035 if i % n else .06, 6, 'grey')
        pane(B, [(a, 16.5, b), (a, 17.02, b), (c, 17.02, d), (c, 16.5, d)] if nx*((17.02-16.5)*(d-b))+nz*(-(17.02-16.5)*(c-a)) > 0 else [(c, 16.5, d), (c, 17.02, d), (a, 17.02, b), (a, 16.5, b)], .07, 'grey')
        u = .16; q = [(a, 16.98, b), (a+nx*u, 18.3, b+nz*u), (c+nx*u, 18.3, d+nz*u), (c, 16.98, d)]; v = [Vector(t) for t in q]; f = (v[1]-v[0]).cross(v[2]-v[0]); pane(B, q if f.x*nx+f.z*nz > 0 else q[::-1], .05, 'grey')
        for i in range(n+1): x, z = lerp(a, c, i/n), lerp(b, d, i/n); B.beam((x+nx*.03, 16.98, z+nz*.03), (x+nx*(u+.06), 18.34, z+nz*(u+.06)), .04, .12, 'grey')
        B.tube([(a+nx*u, 18.3, b+nz*u), (c+nx*u, 18.3, d+nz*u)], .035, 5, 'grey')
    for s in (1, -1):
        x, z = s*4.5, 19.0; B.lathe([(.88, 16.5), (.88, 18.25), (.82, 18.25), (.82, 16.8), (0, 16.8)], x, 0, z, 'y', 32, 'grey'); B.ring(.87, .04, x, 18.25, z, 'y', 32, 5, 'grey'); mk51(B, x, 17.1, z, s*.8); B.lathe([(.3, 16.75), (.3, 17.12), (0, 17.12)], x, 0, z, 'y', 14, 'grey')
        rail(B, sd([(3.65, 18.15), (3.3, 18.0), (3.3, 15.8)], s), PH); rail(B, sd([(3.3, 14.2), (3.3, 12.4)], s), PH); B.stairs((s*3.0, WK, 13.3), (s*3.0, PH, 15.0), .6) if False else B.stairs((s*3.75, WK, 13.3), (s*3.75, PH, 15.0), .6)
        # braces and round posts under the long wings
        for x, z in ((5.6, 15.0), (5.9, 12.0), (5.9, 10.2)): B.rod((s*x, S2 if z < 14 else FB, z), (s*x, WK-.1, z), .11, 10, 'grey')
        big_glasses(B, s*3.9, PH, 21.9, s*.9) if False else glasses(B, s*3.75, PH, 21.9, s*.8); pelorus(B, s*2.2, PH, 26.6) if False else None
        # the quad's round stage beside her tower, on posts
        x, z = s*4.85, 10.0; R = 2.72; B.lathe([(0, 16.72), (R-.25, 16.72), (R, 16.95), (R, 18.5), (R-.07, 18.5), (R-.07, 17.0), (0, 17.0)], x, 0, z, 'y', 52, 'grey'); B.lathe([(R-.08, 17.0), (0, 17.006)], x, 0, z, 'y', 52, 'deck'); B.ring(R-.02, .045, x, 18.5, z, 'y', 52, 5, 'grey'); clips(B, x, 17.0, z, R, s*(pi/2+2.0), 2.6, 1.2)
        for a, b in ((6.4, 11.3), (6.4, 8.9), (3.9, 7.9), (3.9, 12.0)): B.rod((s*a, WK if b > 9.75 else FB, b), (s*a, 16.8, b), .09, 8, 'grey')
        B.box(1.1, .95, .9, s*3.6, 16.9, 13.1, .1, 'grey')
        for z in (26.2,): B.rod((s*1.6, PH, z), (s*1.6, PH+.9, z), .03, 5, 'grey')
    for x, z, t in ((1.9, 21.9, 25.9), (-1.9, 21.9, 25.9)): B.lathe([(.12, 0), (.12, .35), (.05, .45), (.03, t-PH), (0, t-PH)], x, PH, z, 'y', 10, 'grey')
    # the director before her tower, the box abaft it
    D = P('Director_Forward'); D.crease = 36; out.append(D); drum(D, 0, PH, 17.75, 19.5); mk37f(D, 0, 19.5, 17.75, 12, 1); box(D, M([(1.35, 8.0), (1.35, 13.3)]), PH, 19.0)
def netbox(p, l, w, h):
    """An open wire basket for her floater nets, a frame round dark netting."""
    p.cube(l-.06, h-.08, w-.06, 0, 0, 0, 'dark')
    for y in (-h/2, h/2): p.tube([(-l/2, y, -w/2), (l/2, y, -w/2), (l/2, y, w/2), (-l/2, y, w/2)], .035, 4, 'grey', closed=True)
    for x in (-l/2, -l/6, l/6, l/2): [p.rod((x, -h/2, q*w/2), (x, h/2, q*w/2), .03, 4, 'grey') for q in (1, -1)]
def nets(p, s, x, y, z, l, a=pi/2, w=.62, h=.55): put(p, T(s*x, y, z) @ RY(s*a), netbox, l, w, h)
def clips(p, x, v, z, R, a, half, h=1.0, n=None):
    """Ready clips racked round the inside of a quad's tub, three shelves deep: short boxes between their shelves."""
    n = n or max(3, int(2*half*R/.5)); r = R-.16
    for i in range(n): t = a-half+(i+.5)*2*half/n; put(p, T(x+r*math.sin(t), v+h*.55, z+r*math.cos(t)) @ RY(t), P.cube, .42, h*.8, .12, 0, 0, 0, 'dark'); [put(p, T(x+r*math.sin(t), v+h*.55, z+r*math.cos(t)) @ RY(t), P.cube, .48, .05, .18, 0, e*h, 0, 'grey') for e in (-.42, -.14, .14, .42)]
def drum(p, x, y0, z, y1, r=1.33):
    p.lathe([(r, y0), (r, y1)], x, 0, z, 'y', 40, 'grey'); [p.ring(r+.015, .03, x, lerp(y0, y1, e), z, 'y', 40, 5, 'grey') for e in (.3, .66, .97)]; p.lathe([(r, y1), (0, y1)], x, 0, z, 'y', 40, 'grey')
def qtub(p, x, v, z, top, R=2.72, v0=None, skirt=True):
    """A quad's tub: its bulwark round a floor, a lip."""
    p.lathe([(R, v0 if v0 is not None else v-.15), (R, top), (R-.07, top), (R-.07, v+.02), (0, v+.02)], x, 0, z, 'y', 52, 'grey'); p.lathe([(R-.08, v+.026), (0, v+.03)], x, 0, z, 'y', 52, 'deck'); p.ring(R-.02, .045, x, top, z, 'y', 52, 5, 'grey')


def tower(out):
    """Her tower: the long flat-sided base that runs aft into the forward funnel, the shaft over it with its after edge raked, the round head, the two walks, the little stage before her, the signal yards."""
    A = P('Tower'); A.crease = 32; out.append(A); nose = lambda hw, zf, zs, n=12: [(hw*math.cos(t), zs+(zf-zs)*math.sin(t)) for t in [pi/2*i/n for i in range(n+1)]]
    bow = lambda hw, z, f: [(hw, z), (hw-.18, z+.2)]+[((hw-.18)*math.cos(t), z+.2+f*math.sin(t)) for t in [pi/2*i/8 for i in range(1, 9)]]                   # flat sides, a hard corner, a front bowed a little
    b = M([(2.3, -6.9), (2.46, -6.1)]+bow(2.46, 8.85, .3)); box(A, b, FB, TB); [A.tube([(x*1.004, y, z) for x, z in b], .02, 4, 'grey', closed=True) for y in (18.0, 20.9)]
    holes(A, 2.46, 22.5, (-1.0,)); holes(A, 2.46, 20.1, (-1.0,)); holes(A, 2.46, 17.8, (-1.2,)); holes(A, 2.46, 15.0, (-.2,))
    for s in (1, -1): [A.door(s*2.46, FB+.1, z, 'x+' if s > 0 else 'x-', .8, 1.7) for z in (4.8,)]; A.rungs(s*2.48, PH, TB+.5, -2.9, 'x+' if s > 0 else 'x-', .42, .33, .1); put(A, T(s*2.48, 13.6, -2.3) @ RY(s*pi/2), louvre, 1.1, 1.7, 9); A.rod((s*2.5, 15, 1.2), (s*2.5, 23.6, 1.6), .04, 5, 'grey')
    sh = lambda y: (lambda za, hw: M([(hw*.55, za), (hw*.93, za+.5), (hw, za+1.2)]+bow(hw, 8.6, .35)))(lerp(2.05, 3.55, (y-TB)/6.3), lerp(2.24, 2.08, (y-TB)/7.4)); A.loft([[(x, y, z) for x, z in sh(y)] for y in (TB, 26.0, 28.2, 30.3, TW)], 'grey'); A.tube([(x*1.005, 26.2, z) for x, z in sh(26.2)], .025, 4, 'grey', closed=True)
    for s in (1, -1):
        for z in (6.9, 5.3): slot(A, s*2.17, 28.0, z, s*pi/2)
        for x, t in ((1.5, .22), (.5, .06)): slot(A, s*x, 28.0, 9.2-.13*x*x, s*t)
    A.rungs(0, TB+.2, TW, 2.2, 'z-', .42, .33, .1) if False else [A.cube(.5, .05, .12, 0, TB+.3+.33*k, lerp(2.05, 3.55, (.3+.33*k)/6.3)-.06, 'grey') for k in range(20)]
    # the walk round her base's roof, blunt forward, dying into the casing's side aft; its stays
    w = [(2.5, 2.2), (2.95, 3.4), (3.05, 5.0), (3.05, 7.6), (2.5, 9.9), (1.3, 12.1)]; o = M(w); plate(A, o, TB, .24); bul(A, o, TB-.24, 25.0, th=.07)
    ribs(A, [(3.05, 7.6), (2.5, 9.9), (1.3, 12.1), (-1.3, 12.1), (-2.5, 9.9), (-3.05, 7.6)], TB-.2, 24.95); A.box(1.5, .95, .9, 0, 24.2, 10.0, .06, 'grey') if False else None; A.rod((0, TB-.2, 11.4), (0, 21.3, 9.0), .09, 8, 'grey'); A.rod((0, 22.7, 10.3), (0, TB-.2, 9.6), .06, 6, 'grey')
    for s in (1, -1): glasses(A, s*1.5, TB, 10.8, s*.4); A.lathe([(.25, 0), (.25, .7), (.32, .75), (.32, 1.0), (0, 1.1)], s*1.35, TB, 9.3, 'y', 16, 'grey'); A.door(s*2.24, TB+.1, 2.6, 'x+' if s > 0 else 'x-', .7, 1.6)
    # the small stage before her, its cross aerial
    o = M([(.9, 8.5), (.95, 10.5), (.55, 12.4)]); plate(A, o, 29.0, .12); rail(A, [(.95, 8.9), (.95, 10.5), (.55, 12.35), (-.55, 12.35), (-.95, 10.5), (-.95, 8.9)], 29.0, h=1.05, every=.9); [A.rod((s*.7, 28.9, 12.0), (s*.5, 27.3, 8.8), .06, 6, 'grey') for s in (1, -1)]; A.rod((0, 28.9, 11.0), (0, 28.2, 11.0), .04, 5, 'grey'); [A.rod((.5*math.cos(a), 28.0+.5*math.sin(a), 11.0), (-.5*math.cos(a), 28.0-.5*math.sin(a), 11.0), .025, 4, 'grey') for a in (0, pi/4, pi/2, 3*pi/4)]
    # the upper walk, cut square forward, a dish and boxes along its rail
    w = [(1.2, 2.7), (2.5, 3.2), (2.75, 5.0), (2.75, 7.9), (2.45, 9.6), (1.7, 11.2)]; o = M(w); plate(A, o, TW, .2); bul(A, o, TW-.2, 32.4, th=.07); [glasses(A, s*x, TW, z, s*a) for s in (1, -1) for x, z, a in ((1.5, 10.0, .4), (2.3, 8.2, 1.0))]; [A.box(.45, .6, .4, s*2.3, 32.0, 5.6, .05, 'grey') for s in (1, -1)]
    # a lower gallery round her after edge
    h = [(1.3, 2.1), (3.0, 2.2), (4.0, 2.7), (4.3, 3.6), (4.0, 4.5), (2.1, 5.1)]; plate(A, M(h), 29.1, .1); [A.rod((s*3.8, 29.0, 3.5), (s*2.1, 27.6, 3.9), .06, 6, 'grey') for s in (1, -1)]; rail(A, h[::-1]+[(-x, z) for x, z in h], 29.1, h=.95, every=1)
    z = 2.75
    for s in (1, -1): A.beam((s*2.2, 31.6, z+.5), (s*9.1, 32.3, z), .2, .2, 'grey'); A.beam((s*2.6, 30.2, z+.6), (s*5.4, 31.85, z+.2), .09, .09, 'grey'); [A.rod((s*lerp(3, 9, t), 31.65+.65*t, z+.1), (s*lerp(3, 9, t), 32.6+.6*t, z+.1), .025, 4, 'grey') for t in (.1, .3, .5, .7, .9)]; A.rod((s*3.6, 32.66, z+.1), (s*8.4, 33.14, z+.1), .018, 4, 'rail'); [A.lathe([(.06, 0), (.06, .9), (0, .95)], s*x, 32.2, z, 'y', 8, 'grey') for x in (5.6, 8.9)]; A.lathe([(.14, 0), (.14, .4), (0, .46)], s*9.0, 32.35, z, 'y', 12, 'grey')
    for s in (1, -1): [wire(A, (s*x, 31.95, z), (s*(x-1.0+.14*k), FB+1.0, 4.3+.12*k), .05, .012) for k, x in enumerate((3.9, 4.5, 5.1, 5.7, 6.3, 6.9, 7.5, 8.1))]; wire(A, (s*9.0, 32.2, z), (s*6.4, 17.6, -5.0), .2, .012); wire(A, (s*1.3, 31.1, 11.2), (s*2.6, 18.4, 15.5), .1, .012); wire(A, (s*.9, 31.1, 11.2), (s*2.2, 18.4, 18.8), .1, .012)
    A.lathe([(.55, 0), (.62, .15), (.62, .55), (.5, .85), (.25, 1.02), (0, 1.06)], 1.25, TW+1.35, 3.9, 'y', 24, 'grey'); A.rod((1.25, TW, 3.9), (1.25, TW+1.4, 3.9), .12, 10, 'grey'); A.rod((1.25, TW+2.4, 3.9), (1.25, TW+3.9, 3.9), .03, 5, 'grey'); [A.rod((1.25+.5*math.cos(a), TW+2.7, 3.9+.5*math.sin(a)), (1.25-.5*math.cos(a), TW+2.7, 3.9-.5*math.sin(a)), .02, 4, 'grey') for a in (0, pi/3, 2*pi/3)]
    C = P('Tower_Head'); C.crease = 32; out.append(C); r = lambda y: lerp(1.95, 1.6, (y-31.2)/3.4); c = lambda y: lerp(6.95, 7.35, (y-31.2)/3.4)
    C.loft([[(r(y)*math.cos(t), y, c(y)+r(y)*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]] for y in (TW, 33.0, 34.5)], 'grey', caps=False); [C.ring(r(y)+.03, .035, 0, y, c(y), 'y', 40, 5, 'grey') for y in (32.5, 33.6)]; main_director(C, 0, 34.4, 7.4, 1)
def ribs(p, q, y0, y1, step=.55):
    """The close stiffeners up the outside of a bulwark."""
    for (a, b), (c, d) in zip(q, q[1:]):
        l = math.hypot(c-a, d-b); n = round(l/step); nx, nz = (b-d)/l, (c-a)/l; nx, nz = (nx, nz) if nx*(a+c)+nz*((b+d)/2-5)*2 > 0 else (-nx, -nz)
        for i in range(n+1): x, z = lerp(a, c, i/n)+nx*.07, lerp(b, d, i/n)+nz*.07; p.beam((x, y0, z), (x, y1, z), .05, .1, 'grey')


def dome(p, x, y, z, r, h): p.lathe([(r*.8, 0), (r, .12), (r, h-r*.75)]+[(r*math.cos(t), h-r*.75+r*.75*math.sin(t)) for t in [pi/2*i/8 for i in range(1, 9)]], x, y, z, 'y', 26, 'grey')


def funnels(out):
    A = P('Funnel_Forward'); A.crease = 34; out.append(A); A.push(T(0, 0, .95)); hw, zf, za = 2.1, -.3, -7.9
    A.prism(oval_(0, hw+.2, za-.15, zf+.2, 44, 2.35), TB, 24.45, 'grey', bottom=False, top=False); gallery(A, hw+.05, zf, za, 24.5, .36); funnel(A, hw, zf-.3, za, 24.3, 24.9, 28.2, 26.0, -1.6, -5.9); [A.lathe([(.2, 0), (.2, .8), (0, .8)], s*.45, 25.6, -6.9+.3*s, 'y', 12, 'dark') for s in (1, -1)]
    A.tube([(s*hw*.95, 26.7, z) for s, z in ((1, -1.2), (1, -3.4))], .03, 4, 'grey'); A.rod((0, 24.5, -7.9), (0, 24.6, -10.0), .07, 6, 'grey'); [A.rod((s*.7, 24.5, -8.1), (0, 24.6, -10.0), .05, 5, 'grey') for s in (1, -1)]; wire(A, (0, 24.55, -10.0), (0, 16.6, -9.2), .05, .012)
    S = P('Stages_Forward'); S.crease = 34; out.append(S); S.push(T(0, 0, .5))
    b = M([(2.3, -8.1), (2.6, -6.6), (2.6, 2.6)]); S.prism(oval_(0, 2.5, -8.4, 2, 40, 3), FB, PH-.1, 'grey', bottom=False, top=False) if False else None
    for s in (1, -1):
        # the flag deck's stage for two Oerlikons, its screen; the flag bags forward of it
        q = [(7.3, 2.6), (8.4, 2.7), (9.05, -3.2), (7.4, -3.3)]; plate(S, sd(q, s), FB+.02, .14); bul(S, sd([(7.5, 2.65), (8.4, 2.7), (9.05, -3.2), (7.5, -3.3)], s), FB-.5, FB+1.05, th=.06); [S.beam((s*lerp(8.45, 9.1, t), FB-.5, lerp(2.6, -3.1, t)), (s*lerp(8.45, 9.1, t), FB+1.0, lerp(2.6, -3.1, t)), .1, .05, 'grey') for t in (.02, .18, .34, .5, .66, .82, .98)]
        put(S, T(s*5.6, FB, 4.6) @ RY(0 if s > 0 else 0), flagbag, 0, 0, 0, 3.0) if False else bags(S, s*5.5, FB, 4.7, 3.1)
        # a closed arch of a house that carries the director's drum, its lattice legs
        box(S, sd([(4.6, -4.2), (7.2, -4.2), (7.2, -.2), (4.6, -.2)], s), FB, 14.45); [put(S, T(s*7.22, 13.35, z) @ RY(s*pi/2), arch, .8, 1.5) for z in (-1.15, -3.0)]; S.rungs(s*6.0, FB+.2, 16.4, -4.25, 'z-', .42, .33, .1)
        drum(S, s*5.5, 14.4, -2.1, 19.4); mk37f_(S, s*5.5, 19.4, -2.1, s)
        for a, b in ((6.9, -.5), (6.9, -3.9), (4.4, -.5), (4.4, -3.9)): S.rod((s*a, 14.4, b), (s*a, 16.45, b), .07, 7, 'grey')
        for (a, b), (c, d) in (((6.9, -.5), (6.9, -3.9)), ((6.9, -3.9), (6.9, -.5))): S.rod((s*a, 14.5, b), (s*c, 16.4, d), .05, 6, 'grey')
        # the long stage at the director's foot between its two round tubs
        o = [(2.4, -6.5), (5.6, -6.4), (7.0, -4.8), (7.2, 0), (6.9, 1.6), (5.6, 2.6), (2.4, 2.7)]; plate(S, sd(o, s), 16.55, .16)
        for z, a0, a1, t in ((.75, -35, 215, s*1.3), (-5.2, -30, 208, s*1.6)): R = 1.62; q = [(6.0+R*math.sin(D(a+0)), z+R*math.cos(D(a))) for a in [lerp(a0, a1, i/22) for i in range(23)]]; plate(S, sd([(6.0+R*math.cos(2*pi*i/32), z-R*math.sin(2*pi*i/32)) for i in range(32)][::-1], s), 16.57, .2); bul(S, sd(q, s), 16.37, 17.55, th=.06)
        oerl_stand(S, s*6.0, 16.57, .75, s); S.rod((s*6.6, 16.4, 1.4), (s*3.2, 14.6, .6), .07, 7, 'grey'); S.rod((s*6.6, 16.4, -5.8), (s*3.2, 14.4, -5.0), .07, 7, 'grey')
        rail(S, sd([(2.5, 8.9), (3.1, 8.0), (3.1, 3.0), (5.3, 2.75)], s), PH-.1, every=1.3); plate(S, sd([(2.4, 2.7), (3.15, 2.7), (3.15, 9.2), (2.4, 9.2)], s), PH-.1, .12)
        # the walks that run aft between her funnels, two levels of them, a ladder
        plate(S, sd([(1.0, -12.9), (2.75, -12.9), (2.75, -4.3), (1.0, -4.3)], s), FB, .12); rail(S, sd([(2.7, -12.9), (2.7, -4.4)], s), FB); S.stairs((s*2.3, FB, -9.6), (s*2.3, 14.3, -7.9), .6); S.cable if False else None
    S.prism(oval_(0, 2.44, -7.55, 0, 40, 3.2), FB-.1, TB-.2, 'grey', bottom=False, top=False)
    o = oval_(0, 3.0, -10.4, 0, 40, 2.2); q = [p_ for p_ in o if p_[1] < -5.5]; q = sorted(q, key=lambda p_: math.atan2(p_[0], -(p_[1]+5.0))); q = [(3.0, -5.5)]+q[::-1]+[(-3.0, -5.5)]
    for v in (14.35, 16.5): plate(S, q[::-1] if area(q) < 0 else q, v, .12); rail(S, q, v, every=1.1)
    S.prism(M([(2.55, -42.2), (2.55, -8.0)]), S2, FB-.1, 'grey', bottom=False, top=False); [S.door(s*2.55, S2+.05, z, 'x+' if s > 0 else 'x-', .8, 1.7) for s in (1, -1) for z in (-9.5, -11.9)]
    lamp_mast(S, 0, 16.5, -9.6)
    # her after funnel
    C = P('Funnel_After'); C.crease = 34; out.append(C); C.push(T(0, 0, .55)); h2, z1, z0 = 2.5, -25.1, -34.0; C.prism(oval_(0, h2, z0, z1, 48, 2.5), FB-.05, 23.3, 'grey', bottom=False, top=False); C.prism(oval_(0, h2+.25, z0-.2, z1+.2, 48, 2.5), 23.15, 23.32, 'grey'); [C.tube([(x*1.005, y, -29.55+(z+29.55)*1.003) for x, z in oval_(0, h2, z0, z1, 48, 2.5)], .025, 4, 'grey', closed=True) for y in (20.9, 18.6, 16.6)]
    h3, f3, a3 = 2.25, -25.5, -33.7; funnel(C, h3, f3-.75, a3, 23.2, 24.0, 27.35, 25.1, -27.2, -31.4); gallery(C, h3, f3, a3, 23.85, .42); [C.lathe([(.2, 0), (.2, .8), (0, .8)], s*.5, 24.6, -32.6, 'y', 12, 'dark') for s in (1, -1)]
    for s in (1, -1):
        C.beam((s*1.5, 22.7, -26.8), (s*4.6, 23.0, -26.8), .16, .9, 'grey') if False else None
        C.lathe([(.55, 22.0), (.75, 22.15), (1.25, 23.35), (1.2, 23.35), (.72, 22.3), (0, 22.3)], s*3.75, 0, -26.8, 'y', 32, 'grey'); C.ring(1.23, .04, s*3.75, 23.35, -26.8, 'y', 32, 5, 'grey'); C.beam((s*2.2, 22.2, -26.8), (s*3.6, 22.2, -26.8), .9, .35, 'grey'); C.box(1.1, .9, 1.0, s*2.75, 21.3, -26.8, .05, 'grey'); rail(C, sd([(2.5, -26.2), (3.3, -26.2), (3.3, -27.4), (2.5, -27.4)], s), 20.6, h=.9, every=.8)
        # two small tubs on her quarter, a walk round her after side
        for z, R, y0, y1 in ((-29.25, 1.35, 16.75, 18.1), (-32.2, 1.1, 16.75, 18.4)): x = s*(3.55 if z > -30 else 2.9); C.lathe([(R, y0), (R, y1), (R-.06, y1), (R-.06, y0+.1), (0, y0+.1)], x, 0, z, 'y', 34, 'grey'); C.lathe([(0, y0-.02), (R-.3, y0-.25) if False else (R, y0)], x, 0, z, 'y', 34, 'grey'); C.ring(R-.02, .04, x, y1, z, 'y', 34, 5, 'grey'); C.lathe([(.28, y0+.1), (.28, y0+.95), (0, y0+.95)], x, 0, z, 'y', 14, 'grey'); mk51(C, x, y0+.6, z, s*1.6)
        C.rungs(s*2.6, FB+.3, 23.0, -30.75, 'x+' if s > 0 else 'x-', .42, .33, .12); [put(C, T(s*x, 13.4, z) @ RY(s*a), arch, .9, 1.7) for x, z, a in ((2.42, -27.0, 1.3), (2.25, -33.0, 2.25))]; nets(C, s, 3.55, FB+.05, -31.4, 2.9, pi/2+.35, .7, .8); nets(C, s, 3.0, FB+.05, -36.7, 3.1, pi/2, .7, .8)
    q = [(2.6, -32.6), (2.7, -33.9), (1.6, -35.0), (-1.6, -35.0), (-2.7, -33.9), (-2.6, -32.6)]; plate(C, M([(1.6, -35.0), (2.7, -33.9), (2.6, -32.6)]), 16.8, .14); rail(C, q, 16.8, every=1.0)
def area(q): return sum(a*d-b*c for (a, b), (c, d) in zip(q, q[1:]+q[:1]))
def mk37f_(p, x, y, z, s):
    with p.at(T(x, y, z) @ RY(s*pi/2)): mk37f(p, 0, 0, 0, 12, -s)
def arch(p, w, h):
    """A round-headed grille in its frame."""
    o = [(-w/2, -h/2), (w/2, -h/2), (w/2, h/2-w/2)]+[(w/2*math.cos(t), h/2-w/2+w/2*math.sin(t)) for t in [pi*i/10 for i in range(1, 10)]]+[(-w/2, h/2-w/2)]; n = len(o); p.add([(x, y, .02) for x, y in o], [tuple(range(n))], 'dark'); p.tube([(x, y, .03) for x, y in o], .05, 5, 'grey', closed=True); [p.rod((x, -h/2, .035), (x, h/2-.15, .035), .014, 3, 'grey') for x in [lerp(-w/2, w/2, k/5) for k in range(1, 5)]]
def bags(p, x, y, z, w):
    """A signalmen's flag locker: a sloped case of pigeonholes, flags in them."""
    zz = lambda v, d: z+.35-.62*v-d; q = [(zz(0, 0), 0), (zz(0, .5), 0), (zz(1.75, .42), 1.75), (zz(1.75, 0), 1.75)]; p.loft([[(x+e*w/2, y+v, c) for c, v in q] for e in (-1, 1)], 'grey')
    with p.at(T(x, y+.9, zz(.9, 0)) @ RX(-math.atan(.62))):
        for k in range(3): p.cube(w-.14, .42, .03, 0, -.56+.56*k, .01, 'dark'); [p.cube(.2, .24, .04, -w/2+.28+.27*i, -.56+.56*k, .03, ('white', 'blue', 'red', 'canvas')[(i*7+k*3) % 4]) for i in range(int((w-.3)/.27))]
def oerl_stand(p, x, y, z, s): mk51(p, x, y+.4, z, s*1.3); p.lathe([(.3, 0), (.3, .42), (0, .42)], x, y, z, 'y', 14, 'grey')
def lamp_mast(p, x, y, z): p.lathe([(.06, 0), (.06, 1.15), (.22, 1.2), (.22, 1.75), (0, 1.9)], x, y, z, 'y', 14, 'grey')


def masts(out):
    A = P('Foremast'); A.crease = 34; out.append(A); A.push(T(0, 0, .9)); z = 1.45; A.lathe([(.34, 28.5), (.34, 33.0), (.3, 38.1), (0, 38.1)], 0, 0, z, 'y', 18, 'grey'); A.lathe([(.05, 28.3), (.34, 28.5)], 0, 0, z, 'y', 18, 'grey')
    [A.beam((s*1.0, v, 3.0), (s*.2, v, z), .2, .2, 'grey') for s in (1, -1) for v in (28.9, 31.05)]
    # its platform, drawn out aft, the set's drum and lattice sheet forward, the domes behind
    o = M([(.45, -2.3), (.55, -.6), (.95, .6), (1.15, 1.8), (1.05, 3.2), (.6, 3.9)]); plate(A, o, 38.2, .16); rail(A, [(.45, -2.25), (.95, .6), (1.15, 1.8)], 38.2, h=.9, every=.9); rail(A, [(-1.15, 1.8), (-.95, .6), (-.45, -2.25)], 38.2, h=.9, every=.9); [A.rod((s*.5, 38.05, 3.4), (0, 35.9, 1.6), .06, 6, 'grey') for s in (1, -1)]; A.rod((0, 38.05, -1.9), (0, 35.9, 1.3), .07, 6, 'grey')
    A.lathe([(.62, 38.2), (.62, 39.2), (.5, 39.3), (.5, 39.9), (0, 39.95)], 0, 0, 2.6, 'y', 26, 'grey'); radar_sk(A, 0, 39.7, 2.75, 4.9); mesh_(A, 0, 39.9, 3.45, 4.5, 4.5, 15, 15, .25); A.lathe([(.12, 38.2), (.1, 45.2), (0, 45.2)], 0, 0, -.8, 'y', 12, 'grey'); dome(A, 0, 45.1, -.8, .34, 1.15); dome(A, 0, 38.25, -1.9, .42, 1.7); [A.rod((s*.4, 38.2, .1), (0, 42.5, -.77), .035, 5, 'grey') for s in (1, -1)]; A.lathe([(.42, 42.55), (.42, 42.65), (0, 42.65)], 0, 0, -.8, 'y', 18, 'grey')
    for s in (1, -1): A.beam((0, 36.6, z), (s*3.1, 36.9, z), .12, .12, 'grey'); A.lathe([(.03, 0), (.03, 1.3), (0, 1.3)], s*3.0, 36.3, z, 'y', 6, 'grey'); A.lathe([(.16, 0), (.16, .25), (0, .3)], s*3.0, 37.0, z, 'y', 10, 'grey')
    A.rod((0, 30.2, z-.3), (0, 32.2, -1.3), .07, 7, 'grey'); A.rod((0, 28.7, z-.2), (0, 32.2, -1.3), .07, 7, 'grey'); A.rod((0, 31.0, z-.3), (0, 32.2, -1.3), .03, 4, 'rail')
    C = P('Mainmast'); C.crease = 34; out.append(C); C.push(T(0, 0, .6)); z = -34.75; C.lathe([(.05, 22.3), (.3, 22.6), (.3, 30.0), (.24, 35.8), (0, 35.8)], 0, 0, z, 'y', 18, 'grey'); [C.beam((0, v, -33.9), (0, v, z), .5, .3, 'grey') for v in (23.15,)]; C.rod((0, 21.3, -33.95), (0, 22.9, z), .12, 8, 'grey')
    for s in (1, -1): C.rod((s*1.9, 23.0, -31.3), (s*.18, 32.3, z+.12), .085, 8, 'grey'); C.rod((s*1.5, 24.2, -32.6), (s*.16, 29.5, z+.1), .06, 7, 'grey'); [C.rod((s*lerp(1.9, .18, t), lerp(23, 32.3, t), lerp(-31.3, z, t)), (0, lerp(23, 32.3, t)+.3, z), .035, 5, 'grey') for t in (.35, .55, .75)]
    o = M([(.5, -37.5), (.75, -36.4), (1.0, -34.9), (.9, -33.6), (.45, -33.0)]); plate(C, o, 35.9, .16); rail(C, [(.45, -33.05), (.9, -33.6), (1.0, -34.9), (.75, -36.4), (.5, -37.45), (-.5, -37.45), (-.75, -36.4), (-1.0, -34.9), (-.9, -33.6), (-.45, -33.05)], 35.9, h=.9, every=.9); C.rod((0, 35.75, -37.0), (0, 33.8, z), .07, 7, 'grey'); C.lathe([(.3, 35.9), (.3, 36.5), (.12, 36.6), (.12, 37.4), (0, 37.4)], 0, 0, -33.9, 'y', 16, 'grey'); mesh_(C, 0, 36.3, -33.45, 3.6, 1.9, 12, 7, .2); [C.rod((x, 37.2, -33.55), (0, 37.0, -33.9), .05, 5, 'grey') for x in (-1.2, 1.2)]; dome(C, 0, 40.2, -37.15, .26, .6); C.lathe([(.1, 35.9), (.07, 40.6), (0, 40.6)], 0, 0, -37.15, 'y', 10, 'grey'); C.lathe([(.3, 38.6), (.3, 38.7), (0, 38.7)], 0, 0, -37.15, 'y', 16, 'grey'); [C.rod((-.45*math.cos(a), 40.3, -37.15-.45*math.sin(a)), (.45*math.cos(a), 40.3, -37.15+.45*math.sin(a)), .02, 4, 'grey') for a in (0, pi/2)]
    for s in (1, -1): C.beam((0, 32.5, z-.2), (s*4.7, 32.7, -36.1), .14, .14, 'grey'); C.beam((0, 31.5, z-.1), (s*2.4, 32.5, -35.4), .06, .06, 'grey'); C.lathe([(.13, 0), (.13, .35), (0, .4)], s*4.6, 32.8, -36.1, 'y', 10, 'grey'); [wire(C, (s*x, 32.5, lerp(z, -36.1, x/4.7)), (s*(1.5+.25*k), FB+.9, -37.6-.5*k), .08, .012) for k, x in enumerate((1.6, 2.4, 3.2, 4.0))]
    C.rod((0, 23.0, z-.2), (0, 25.2, -38.3), .05, 6, 'grey'); C.rod((0, 24.3, z), (0, 24.3, -36.6), .04, 5, 'grey')
    [wire(C, (x, 32.35, 1.1), (x*.5, 32.35, z+.25), .35, .012, 10) for x in (-.9, -.45, 0, .45, .9)]; [wire(C, (x, 32.1, d), (x*1.6, 16.5, d-.3), .02, .011, 2) for x, d in ((.7, -12.8), (-.7, -12.8), (.5, -16.2), (-.5, -16.2), (.45, -19.5), (-.45, -19.5))]; wire(C, (0, 33.8, z-.3), (0, 21.0, -43.6), .2, .012)


def waist(out):
    """The great block between her funnels: three quads a side in rounded tubs, the middle one raised on its drum, a house and the directors' small tubs."""
    A = P('Waist'); A.crease = 34; out.append(A); A.push(T(0, 0, .55)); R = 2.72
    lobe = lambda z, a, b, n: [(6.0+R*math.sin(D(t)), z+R*math.cos(D(t))) for t in [lerp(a, b, i/n) for i in range(n+1)]]
    o = [(2.5, -29.55), (6.0, -29.52)]+lobe(-26.8, 180, 62, 12)+[(8.15, -23.6), (8.15, -18.9)]+lobe(-15.9, 118, 0, 12)+[(2.5, -13.18)]; f = sd(o, 1)
    for s in (1, -1):
        q = sd(o, s); n = len(q); foot = [(min(abs(x), 8.45)*s*(1 if z > -28 else 1), z) for x, z in q]
        cut = lambda x, z, y: (x, y, z) if z > -27.6 or y > 12.6 else (x, y, lerp(max(z, -27.6-(8.72-abs(x))*.35), z, 0))           # her after corner is cut away below
        A.loft([[cut(x, z, y) for x, z in q] for y in (S2-.02, 12.58)]+[[(x, 12.62, z) for x, z in q], [(x, QF, z) for x, z in q]], 'grey', caps=False); A.add([(x, 12.6, z) for x, z in q], [tuple(range(n))] if area(q) > 0 else [tuple(range(n))[::-1]], 'grey'); A.prism(q, QF, QF+.006, 'deck', bottom=False); A.tube([(x*1.002, QF-.05, z) for x, z in q], .03, 4, 'grey', closed=True)
        for z, a, b, c in ((-15.9, -40, 128, 4.6), (-26.8, 52, 220, 4.6)): l = lobe(z, a, b, 22); bul(A, sd(l if z > -20 else l, s), QF, 14.6, th=.07); clips(A, s*6.0, QF, z, R, s*D((a+b)/2 - (62 if z > -20 else -62)), .42, 1.1)
        bul(A, sd([(8.4, -17.2), (8.25, -18.35)], s), QF, 14.6, th=.07); bul(A, sd([(8.25, -24.1), (8.4, -25.5)], s), QF, 14.6, th=.07); rail(A, sd([(8.1, -18.5), (8.1, -23.9)], s), QF, every=1.3); [A.beam((s*8.2, QF, z), (s*8.2, 14.6, z), .3, .12, 'grey') for z in (-18.4, -24.05)]
        # the raised one: a drum, its tub wider than it
        z = -21.25; A.lathe([(2.48, QF), (2.48, QM-.15), (R, QM-.1), (R, 16.35), (R-.07, 16.35), (R-.07, QM+.02), (0, QM+.02)], s*5.5, 0, z, 'y', 52, 'grey'); A.lathe([(R-.08, QM+.025), (0, QM+.03)], s*5.5, 0, z, 'y', 52, 'deck'); A.ring(R-.02, .045, s*5.5, 16.35, z, 'y', 52, 5, 'grey'); clips(A, s*5.5, QM, z, R, s*(pi/2+1.35), .45, .95); clips(A, s*5.5, QM, z, R, s*(pi/2-1.35), .45, .95)
        # her quads' directors in small tubs inboard, the larger with the dish
        for x, z, R1, y0, y1, k in ((3.15, -18.25, 1.0, 16.0, 17.8, 1), (2.9, -24.3, 1.25, 16.9, 18.1, 2)): A.lathe([(R1*.62 if k == 2 else R1, QF), (R1*.62 if k == 2 else R1, y0-.3 if k == 2 else y0), (R1, y0), (R1, y1), (R1-.06, y1), (R1-.06, y0+.15), (0, y0+.15)], s*x, 0, z, 'y', 34, 'grey'); A.ring(R1-.02, .04, s*x, y1, z, 'y', 34, 5, 'grey'); A.lathe([(.3, y0+.1), (.3, y0+1.0), (0, y0+1.0)], s*x, 0, z, 'y', 14, 'grey'); mk51(A, s*x, y0+.75, z, s*1.57); k == 2 and put(A, T(s*(x+.45), y0+2.05, z) @ RY(s*pi/2), P.lathe, [(0, 0), (.3, .06), (.42, .16), (.4, .16), (0, .05)], seg=18, mat='grey')
        d = 'x+' if s > 0 else 'x-'; A.rungs(s*8.47, S1+.3, 12.0, -19.7, d, .42, .33, .1); [A.tube([(s*(8.3+.28*math.sin(pi*t)), 11.9-.28*k, lerp(-18.8, -23.4, t)) for t in (0, .2, .4, .6, .8, 1)], .06, 6, 'dark') for k in range(3)]
        # the two Oerlikons on their gallery at the second deck
        q = [(8.3, -13.0), (10.95, -12.95), (11.0, -19.6), (9.4, -20.75), (8.3, -20.75)]; plate(A, sd(q[::-1], s), S2, .14); e = [(10.3, -12.95), (10.95, -12.95), (11.0, -19.6), (9.6, -20.6)]; bul(A, sd(e, s), S2-.1, S2+.95, th=.06); pane(A, [(s*11.0, S2+.9, -19.6), (s*11.0, S2+1.5, -19.7), (s*9.6, S2+1.5, -20.6), (s*9.6, S2+.9, -20.6)][::s], .05, 'grey'); [A.beam((s*11.03, S2-.1, z), (s*11.03, S2+.9, z), .1, .05, 'grey') for z in (-13.2, -14.8, -16.4, -18.0, -19.4)]; [A.rod((s*10.6, S1, z), (s*10.6, S2-.1, z), .1, 9, 'grey') for z in (-13.9, -18.9)]
    A.prism(M([(2.5, -29.5), (2.5, -13.2)]), FB-.1, QF, 'grey', bottom=False, top=False); A.prism(M([(2.5, -29.5), (2.5, -13.2)]), QF, QF+.006, 'deck', bottom=False); box(A, M([(1.35, -23.85), (1.35, -20.3)]), QF, 18.35); A.prism(M([(1.9, -24.5), (1.9, -19.6)]), QF, 16.4, 'grey', bottom=False); bul(A, M([(1.35, -23.85), (1.35, -20.3)]), 18.35, 19.2, closed=True, th=.06); rail(A, [(2.4, -13.25), (-2.4, -13.25)], QF, every=1.2)
    for x, z, h in ((.75, -13.7, 1.4), (-.75, -13.7, 1.4), (.85, -15.6, 1.4), (-.75, -15.6, 1.4)): mushroom(A, x, QF, z, .2, h)
    A.lathe([(.75, 0), (.75, .08), (.3, .2), (.3, .45), (0, .45)], 0, QF, -14.3, 'y', 26, 'grey'); hatch(A, 1.0, QF, -17.6, .9, 1.2)


def after(out):
    """Her after control: the long narrow house, the cone of her second tower with its director, the after Mk 37 on its round stage, two small tubs, the quads abreast."""
    A = P('After_House'); A.crease = 34; out.append(A); c = [(3.5*math.sin(t), -52.15-3.6*math.cos(t)) for t in [pi/2*i/12 for i in range(13)]]; o = M(c+[(3.45, -49.9), (3.0, -48.6), (2.62, -47.9), (2.62, -29.7)]); A.prism(o, S2, FB, 'grey', bottom=False, top=False); A.prism(o, FB, FB+.006, 'deck', bottom=False); w = M(c+[(3.45, -49.9), (3.0, -48.6), (2.62, -47.9), (2.62, -41.8)]); bul(A, w, FB+.01, 13.45, th=.07)
    for s in (1, -1):
        d = 'x+' if s > 0 else 'x-'; rail(A, sd([(2.58, -34.8), (2.58, -41.7)], s), FB); A.port(s*2.62, 11.3, -34.2, d, .17); put(A, T(s*2.64, 10.95, -38.0) @ RY(s*pi/2), louvre, 1.5, 1.7, 10); [A.door(s*2.62, S2+.05, z, d, .8, 1.75) for z in (-40.6, -47.0)]; nets(A, s, 2.95, 13.5, -45.9, 2.7, pi/2, .5, .5); A.rungs(s*3.5, S2+.2, 13.5, -51.9, d, .42, .33, .1)
        A.lathe([(.17, S2), (.17, 13.9), (.26, 13.95), (.26, 14.3), (0, 14.4)], s*3.3, 0, -36.9, 'y', 16, 'grey'); [hang(A, s, z) for z in (-47.6, -50.6)]; [nets(A, s, W0(z)+.3, v, z, 2.7, pi/2+.48) for z, v in ((-46.9, 9.0), (-50.3, 9.45), (-50.3, 8.6))]
        # her quad abreast the tower
        x, z = s*5.3, -43.8; A.lathe([(2.72, S2), (2.72, 11.3), (2.65, 11.3), (2.65, S2+.15), (0, S2+.15)], x, 0, z, 'y', 52, 'grey'); A.lathe([(2.64, S2+.155), (0, S2+.16)], x, 0, z, 'y', 52, 'deck'); A.ring(2.7, .045, x, 11.3, z, 'y', 52, 5, 'grey'); clips(A, x, S2+.1, z, 2.72, s*(pi/2+1.9), .6, 1.0); clips(A, x, S2+.1, z, 2.72, s*(pi/2-1.9), .6, 1.0)
        put(A, T(s*8.0, S2+.35, -40.4), carley, 1.3, 2.3); A.box(.9, .9, .6, s*2.1, FB+.5, -38.6, .04, 'grey')
        # the boats' spars and davits on the house between her masts
        x, z = s*3.6, -41.45; A.lathe([(1.12, 15.8), (1.12, 17.1), (1.06, 17.1), (1.06, 15.95), (0, 15.95)], x, 0, z, 'y', 34, 'grey'); A.lathe([(0, 15.78), (1.12, 15.8)], x, 0, z, 'y', 34, 'grey'); A.ring(1.1, .04, x, 17.1, z, 'y', 34, 5, 'grey'); A.lathe([(.28, 15.9), (.28, 16.85), (0, 16.85)], x, 0, z, 'y', 14, 'grey'); mk51(A, x, 16.5, z, s*2.2); A.rod((s*4.2, 15.8, z), (s*1.9, 14.1, -42.6), .07, 7, 'grey'); A.rod((s*3.2, 15.8, -40.6), (s*1.8, 14.1, -42.4), .07, 7, 'grey'); A.rungs(s*3.3, FB+.1, 15.9, -40.5, 'z+', .4, .33, .05)
        boatlike(A, s*.85, FB, -39.6)
    T_ = P('After_Control'); T_.crease = 32; out.append(T_); T_.push(T(0, 0, .6)); n = 40; f = lambda v, k=2/2.9: math.copysign(abs(v)**k, v); ring = lambda y: (lambda hw, zf, za: [(hw*f(math.cos(t)), y, (zf+za)/2+(zf-za)/2*f(math.sin(t))) for t in [2*pi*i/n for i in range(n)]])(lerp(2.25, 1.4, (y-FB)/7.4), lerp(-41.9, -42.75, (y-FB)/7.4), lerp(-47.6, -45.85, (y-FB)/7.4)); T_.loft([ring(y) for y in (FB-.05, 14, 16, 18, 19.5)], 'grey'); [T_.tube([(x*1.005, y, z) for x, y, z in ring(y)], .02, 4, 'grey', closed=True) for y in (18.2,)]
    for s in (1, -1): hw = lerp(2.25, 1.4, 5.1/7.4); slot(T_, s*(hw+.02), 17.2, -45.0, s*pi/2, .45, .2); T_.port(s*(hw+.03), 16.9, -43.8, 'x+' if s > 0 else 'x-', .2)
    [T_.cube(.5, .05, .14, 0, 13.6+.34*k, lerp(-47.6, -45.85, (1.5+.34*k)/7.4)-.07, 'grey') for k in range(17)]; main_director(T_, 0, 19.45, -44.3, -1)
    E = P('Director_After'); E.crease = 36; out.append(E); drum(E, 0, FB, -52.55, 14.55); put(E, T(0, 14.55, -52.55) @ RY(pi), mk37f, 0, 0, 0, 12, 1); [E.lathe([(.1, 0), (.1, 1.0), (.26, 1.1), (.26, 1.5), (0, 1.6)], x, FB, z, 'y', 14, 'grey') for x, z in ((2.9, -49.4), (-2.9, -49.4), (0, -55.3))]; [mk51(E, s*1.9, FB+.5, -54.0, pi-s*.6) for s in (1, -1)]; [E.lathe([(.25, FB), (.25, FB+.6), (0, FB+.6)], s*1.9, 0, -54.0, 'y', 12, 'grey') for s in (1, -1)]
def hang(p, s, z): return None
def carley(p, l, w):
    """A Carley float lying on deck, its net within."""
    o = lambda k: [(x*k, z*k) for x, z in []]; r = .2; n = 28; f = lambda v: math.copysign(abs(v)**.55, v); q = [((l/2-r)*f(math.cos(t)), 0, (w/2-r)*f(math.sin(t))) for t in [2*pi*i/n for i in range(n)]]; p.tube(q, r, 8, 'grey', closed=True); p.cube(l-.45, .05, w-.45, 0, -.06, 0, 'canvas'); [p.cube(.03, .06, w-.45, x, -.03, 0, 'grey') for x in [lerp(-l/2+.3, l/2-.3, i/4) for i in range(5)]]; [p.cube(l-.45, .06, .03, 0, -.03, z, 'grey') for z in [lerp(-w/2+.3, w/2-.3, i/5) for i in range(6)]]; [p.cube(.1, .2, w*.7, x, -.28, 0, 'grey') for x in (-l/3, l/3)]
def boatlike(p, x, y, z):
    """Stowed gear on the house: a cradle of spars."""
    for e in (-.9, .9): p.box(.7, .5, .12, x, y+.25, z+e, .02, 'grey')
    for k in (-.22, 0, .22): p.rod((x+k, y+.56, z-1.5), (x+k, y+.56, z+1.5), .09, 7, 'grey')


def decks_(out, MD, ME, L, K_):
    """Along her main deck: the light guns' galleries and screens, tubs, boats, rafts, vents, hatches, bitts."""
    F = P('Galleries'); F.crease = 34; out.append(F)
    for s in (1, -1):
        for o, e, legs, zz in (([(12.9, 7.35), (15.7, 7.35), (16.25, 7.95), (16.25, 14.6), (15.7, 15.2), (12.9, 15.2)], ((7.35, 0), 0), (8.4, 11.2, 14.2), 0), ([(11.0, -19.75), (13.5, -19.75), (14.0, -19.25), (14.0, -5.1), (13.5, -4.55), (12.0, -4.55)], 0, (-7.0, -10.0, -13.8, -16.4, -18.7), 1)):
            plate(F, sd(o, s), S1, .16); q = o[:]; bul(F, sd(q if not zz else q, s), S1-.4, S1+.8, th=.06); X = o[2][0]+.03; zs = [lerp(o[2][1]+.3, o[3][1]-.3, i/(4 if not zz else 9)) for i in range(5 if not zz else 10)]; [F.beam((s*X, S1-.38, z), (s*X, S1+.77, z), .1, .05, 'grey') for z in zs]
            for (a, b), (c, d) in ((o[0], o[1]), (o[-2], o[-1])): v = [(s*a, S1+.75, b), (s*c, S1+.75, d), (s*c, S1+1.15, d), (s*a, S1+1.4, b)] if b == o[0][1] else [(s*a, S1+.75, b), (s*c, S1+.75, d), (s*c, S1+1.4, d), (s*a, S1+1.15, b)]; pane(F, v, .05, 'grey')
            for z in legs: x = X-.55; F.rod((s*x, MD(x, z), z), (s*x, S1-.1, z), .11, 9, 'grey'); F.lathe([(.22, 0), (.22, .05), (0, .05)], s*x, MD(x, z), z, 'y', 12, 'grey')
            for z in ((14.0, 11.3, 10.1) if not zz else (-6.9, -8.9, -13.3, -15.6, -17.7)): F.box(.28, .5, 1.6, s*(13.05 if not zz else 11.2), S1+.55, z, .04, 'grey')
        nets(F, s, 13.8, S1+.3, 16.8, 3.0); nets(F, s, 14.35, S1-.45, -6.3, 3.0); nets(F, s, 14.35, S1-.45, -17.1, 3.0); nets(F, s, 12.45, S1+.55, -34.2, 3.0)
        # her quad on the first deck forward, its director on a pedestal, boxes, floats
        qtub(F, s*11.8, S1+.1, 21.1, 8.95, 2.72, S1-1.1); clips(F, s*11.8, S1+.1, 21.1, 2.72, s*-.9, .8, 1.1); clips(F, s*11.8, S1+.1, 21.1, 2.72, s*(pi+.9), .5, 1.1); x, z = s*8.1, 21.1; F.lathe([(.85, S1), (.85, 9.2), (.79, 9.2), (.79, 8.7), (0, 8.7)], x, 0, z, 'y', 30, 'grey') if False else F.lathe([(.45, S1), (.45, 9.1), (.82, 9.2), (.82, 10.5), (.77, 10.5), (.77, 10.1), (0, 10.1)], x, 0, z, 'y', 30, 'grey'); mk51(F, x, 10.1, z, s*1.1)
        for a, b, r, h in ((8.7, 22.55, .72, 1.05), (7.0, 27.5, .78, .8), (8.05, 29.2, .0, 0)):
            if r: F.lathe([(r*.9, 0), (r*.9, h*.6), (r, h*.66), (r, h), (0, h+.02)], s*a, S1, b, 'y', 26, 'grey')
        put(F, T(s*11.3, S1+.45, 24.95), carley, 1.25, 2.35); put(F, T(s*11.35, S1+.45, 17.3) @ RY(-s*.3), carley, 1.25, 2.35)
        # the three beside Turret 2 behind their long screen on the main deck
        light_shield(F, sd([(12.8, 34.1), (14.6, 35.3), (14.55, 36.3), (10.1, 44.9), (8.9, 44.8), (7.25, 44.0)], s), MD, 1.15)
        for x, z, a in ((13.2, 38.4, -.55), (11.2, 42.0, -.55), (11.4, 37.3, -.55), (9.2, 40.9, -.55)): F.box(.28, .5, 1.5, 0, 0, 0, .04, 'grey') if False else put(F, T(s*x, MD(x, z)+.5, z) @ RY(-s*.5), P.box, .28, .5, 1.5, 0, 0, 0, .04, 'grey')
        # two forward, two abreast Turret 3
        light_shield(F, sd([(11.2, -61.9), (13.6, -61.65), (14.35, -62.1), (14.35, -67.4), (13.6, -67.9), (11.2, -67.9)], s), MD, 1.15); [F.box(.28, .5, 1.5, s*11.25, MD(11, z)+.5, z, .04, 'grey') for z in (-63.1, -64.9, -66.6)]
        x, z = s*3.95, 96.2; g = .85; q = [(x+1.55*math.sin(t), z+1.55*math.cos(t)) for t in [lerp(-pi/2*s+pi+s*g-pi, 0, 0)+a for a in [lerp(-s*(pi/2)+g, -s*(pi/2)+2*pi-g, i/24) for i in range(25)]]]; light_shield(F, q, MD, 1.15); [F.box(a, .5, b, s*c, MD(3, d)+.45, d, .04, 'grey') for a, b, c, d in ((.3, 1.5, 3.75, 98.0), (.3, 1.5, 3.95, 94.25), (1.4, .3, 2.0, 96.1))]
        # quads forward of Turret 1, abreast the after control, right aft
        for x, z, c0 in ((4.25, 87.3, -1), (13.35, -48.1, 1), (4.55, -129.9, 1)): v = MD(x, z); qtub(F, s*x, v+.25, z, v+1.45, 2.72, v-.1); clips(F, s*x, v+.25, z, 2.72, s*(pi/2+2.4), .5, 1.0); clips(F, s*x, v+.25, z, 2.72, s*(pi/2-2.4), .5, 1.0)
        x, z = s*4.55, -129.9; v = MD(4.55, z)                                     # right aft her quads' tubs stand out past her side, a cone under each running in to it
        R = 2.72; F.lathe([(R, v), (R, v-1.0), (R-.4, v-1.45)], x, 0, z, 'y', 48, 'grey'); za = z+.6; xa = s*(L.half(za, v-3.2)-.25); C = lambda r_, cx, cy, cz: [(cx+r_*math.cos(2*pi*i/24), cy, cz+r_*math.sin(2*pi*i/24)) for i in range(24)]; rr = [C(R-.4, x, v-1.45, z), C((R-.4)*.5, (x+xa)/2, v-2.3, (z+za)/2), C(.1, xa, v-3.2, za)]; F.add([q for r_ in rr for q in r_], [(k*24+i, (k+1)*24+i, (k+1)*24+(i+1) % 24, k*24+(i+1) % 24) for k in range(2) for i in range(24)], 'grey')
        # boats under her long gallery, their chocks; the great lamps of her deck by them
        x = 15.35; z = -13.4; v = MD(x, z)+.85; F.whaleboat(s*x, v, z, yaw=0, cover=False, gripes=(-2.4, 2.4)); [F.side([(z+e-.12, v-.85), (z+e+.12, v-.85), (z+e+.12, v+.18), (z+e-.12, v+.18)], 1.2, s*x, mat='wood') for e in (-2.0, 2.0)]
        for z in (21.2,): x = ME(z)-.75; v = MD(x, z); [F.rod((s*x+a, v, z+b), (s*x+a*.7, v+1.1, z+b*.7), .035, 5, 'grey') for a in (.3, -.3) for b in (.3, -.3)]; dome(F, s*x, v+1.05, z, .4, 1.25)
        for z, k in ((126.0, 0), (103.8, 0), (68.0, 0), (17.6, .0), (-34.8, 0), (-69.4, 0), (-93.0, 0)): x = ME(z)-.95; bitt(F, s*x, MD(x, z), z, math.atan2(s*(ME(z+2)-ME(z-2)), 4), .2, .7, 1.1)
        for z in (120.5, 109.0, 99.0, 74.0, 64.0, 49.5, 22.6, 2.0, -28.6, -39.9, -64.8, -74.7, -87.0, -98.2): x = ME(z)-.3; F.tube(fine.bend([(s*x, MD(x, z), z-.55), (s*x, MD(x, z)+.5, z-.4), (s*x, MD(x, z)+.5, z+.4), (s*x, MD(x, z), z+.55)], .18, 4), .11, 7, 'grey')
        # accommodation ladders lying along her deck edge
        for z0, z1 in ((42.9, 51.4), (-52.4, -60.6)):
            x0, x1 = ME(z0)-1.55, ME(z1)-1.55; x = lambda z: lerp(x0, x1, (z-z0)/(z1-z0)); [F.beam((s*(x(z0)+e), MD(x0, z0)+.4, z0), (s*(x(z1)+e), MD(x1, z1)+.4, z1), .08, .2, 'wood') for e in (-.45, .45)]; n = 22; [F.beam((s*(x(z)-.43), MD(13, z)+.4, z), (s*(x(z)+.43), MD(13, z)+.4, z), .16, .04, 'wood') for z in [lerp(z0, z1, (i+.5)/n) for i in range(n)]]; [F.box(.95, .6, .95, s*x(z), MD(13, z)+.3, z, .05, 'grey') for z in (z0, z1)]
        for x, z, r, h in ((7.4, 46.3, .8, .8), (10.7, -60.2, .85, 1.1), (9.05, -54.5, .6, .95), (5.5, -71.2, .5, .9)): mushroom(F, s*x, MD(x, z), z, r, h)
        put(F, T(s*11.1, MD(11, -71.3)+.02, -71.3) @ RY(0 if s > 0 else 0), winch)
        for x, z in ((8.5, -65.1),): tray(F, s*x, MD(x, z), z, 1.15, 1.35)
def winch(p): p.box(1.0, .5, 2.6, 0, .3, .3, .05, 'grey'); p.lathe([(0, -.9), (.45, -.9), (.45, -.7), (.28, -.66), (.28, .66), (.45, .7), (.45, .9), (0, .9)], 0, .62, -.7, 'x', 22, 'grey'); p.box(.8, .55, .9, 0, .75, .9, .05, 'grey')
def tray(p, x, v, z, a, b): o = [(x-a, z-b), (x-a, z+b), (x+a, z+b), (x+a, z-b)]; p.wall(o, v-.02, v+.55, .07, 'grey', closed=True); p.tube([(q, v+.55, w) for q, w in o], .05, 5, 'grey', closed=True); p.box(a*1.3, .36, b*1.1, x, v+.17, z, .05, 'grey')


def fore(out, MD, ME, L, K_, anchor, y, Z):
    """Her forecastle: cables and their gear, the round bulwark in her eyes for two light guns, the breakwater, hatches and vents."""
    F = P('Forecastle'); F.crease = 34; out.append(F); anchor(F, L, Z(-1.9), y(60.4), 1.25)
    for s in (1, -1):
        h, w = (1.25, 128.3), (.8, 103.0); n = 24; F.cable([(s*lerp(h[0], w[0], i/n), MD(1, lerp(h[1], w[1], i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)], .085)
        F.loft([[(s*(a+c*k), MD(1, z)+e*q, z) for c, e in ((-.3, 0), (-.3, .16), (-.12, .3), (.12, .3), (.3, .16), (.3, 0))][::s] for a, z, k, q in ((1.9, 131.6, .7, .6), (1.6, 130.3, 1, 1), (1.25, 128.9, 1.05, 1), (1.15, 128.0, 1, .8))], 'grey')
        F.box(1.9, .07, 3.8, s*1.3, MD(1.3, 102.0)+.03, 102.0, .02, 'grey'); F.lathe([(.75, 0), (.75, .1), (.5, .2), (.42, .5), (.6, .9), (.6, 1.05), (0, 1.08)], s*1.3, MD(1.3, 101.3), 101.3, 'y', 30, 'grey'); F.box(.6, .5, .9, s*1.3, MD(1, 103.3)+.28, 103.3, .05, 'grey'); [F.box(.46, .32, .95, s*lerp(1.25, .8, (128.3-z)/25.3), MD(1, z)+.18, z, .04, 'grey') for z in (124.6, 119.5, 112.2)]
        F.lathe([(.58, 0), (.58, .12), (.4, .22), (.36, .7), (.5, .95), (.5, 1.1), (0, 1.12)], s*3.25, MD(3, 101.35), 101.35, 'y', 26, 'grey'); F.box(1.3, .05, 1.9, s*3.25, MD(3.2, 101.35)+.02, 101.35, .02, 'grey')
        x, z = s*1.75, 84.95; F.lathe([(.42, 0), (.42, .6), (.78, .68), (.78, 1.85), (.73, 1.85), (.73, 1.0), (0, 1.0)], x, MD(1.7, z), z, 'y', 28, 'grey'); mk51(F, x, MD(1.7, z)+1.0, z, s*.6); tray(F, s*3.3, MD(3.3, 81.9), 81.9, 1.25, 1.45)
        for x, z, r, h in ((3.8, 73.7, .55, 1.0), (.55, 97.1, .36, .8)): mushroom(F, s*x, MD(x, z), z, r, h)
        for x, z in ((4.65, 83.0), (2.0, 82.6)): F.box(.35, .55, 2.0, s*x, MD(3, z)+.45, z, .05, 'grey')
    q = [(7.45*math.cos(t), 73.0+3.4*math.sin(t)**.8) for t in [pi*i/24 for i in range(25)]]; F.wall(q, lambda a, b: MD(a, b)-.05, lambda a, b: MD(a, b)+1.05, .07); F.tube([(a, MD(a, b)+1.05, b) for a, b in q], .05, 6, 'grey')
    for a, b in q[1:-1:2]: F.push(T(a, MD(a, b), b-.05)); F.side([(0, 0), (0, .98), (-.12, .98), (-.85, .06), (-.85, 0)], .05, 0, mat='grey'); F.pop()
    for x, z, a, b in ((-.7, 96.2, 1.0, 1.0), (.7, 91.5, 1.0, 1.1)): hatch(F, x, MD(x, z), z, a, b)
    mushroom(F, .75, MD(.7, 93.4), 93.4, .55, .8); mushroom(F, -1.3, MD(1.3, 92.4), 92.4, .4, .8); hatch(F, 0, MD(0, 47.9), 48.4, 2.2, 2.6)
    # the bulwark in her eyes, round and flared a little, open aft
    B = P('Bow_Bulwark'); B.crease = 40; out.append(B); R, zc, n = 2.95, 132.75, 34; d = MD(0, 133.0); pl = [(R*math.cos(t), zc+R*math.sin(t)) for t in [lerp(-.32, pi+.32, i/n) for i in range(n+1)]]; N = len(pl); row = lambda k, h: [(x*k, d+h, zc+(z-zc)*k) for x, z in pl]; hull = [(math.copysign(min(abs(x)*.9, max(.02, L.half(min(z, 134.9), d-1.1)-.06)), x), d-1.1, min(z, 134.9)-.05) for x, z in pl]
    rr_ = [hull, row(.94, -.25), row(1, .1), row(1.0, 1.2), row(.977, 1.2), row(.96, .04)]; B.add([q for r in rr_ for q in r], [(k*N+i, k*N+i+1, (k+1)*N+i+1, (k+1)*N+i) for k in range(5) for i in range(N-1)], 'grey'); B.tube(row(.99, 1.2), .05, 6, 'grey'); B.prism([(x*.965, zc+(z-zc)*.965) for x, z in pl][::-1], d-.02, d+.045, 'deck', bottom=False) if area(pl) < 0 else B.prism([(x*.965, zc+(z-zc)*.965) for x, z in pl], d-.02, d+.045, 'deck', bottom=False)
    B.box(.7, .6, 1.1, 0, d+.35, 134.6, .05, 'grey'); [B.box(.3, .5, 1.5, s*2.45, MD(2.4, 131)+.45, 130.7, .04, 'grey') for s in (1, -1)]; [B.rod((s*2.95, d+.6, 133.4), (s*3.6, d+.6, 133.4), .06, 6, 'grey') for s in (1, -1)]; B.rod((0, d+.9, 135.6), (0, d+6.2, 135.9), .05, 7, 'grey')
    K_.lines(F, 69.0, 2.2, 1.8)


def quarterdeck(out, MD, ME, L, K_, Z):
    F = P('Quarterdeck'); F.crease = 34; out.append(F)
    # the screen of her after light guns, a long bay with a lobe either side forward
    half = [(7.0, -78.1), (8.2, -79.2), (8.8, -80.3), (8.75, -81.6), (7.0, -83.6), (6.85, -84.5), (6.85, -89.2), (6.5, -90.3), (5.6, -90.9), (4.2, -90.5)]; q = half+[(-x, z) for x, z in half[::-1]]; light_shield(F, q, MD, 1.15)
    for s in (1, -1):
        nets(F, s, 8.45, MD(8, -83)+.45, -83.0, 2.9, pi/2+.75); nets(F, s, 7.3, MD(7, -87)+.45, -87.1, 3.1)
        for x, z, a in ((6.1, -79.4, .75), (5.8, -80.2, .75)): put(F, T(s*x, MD(6, z)+.45, z) @ RY(s*a), P.box, .3, .5, 1.5, 0, 0, 0, .04, 'grey')
        for x, z in ((4.5, -76.9),) : pass
        x, z = s*9.0, -115.1; v = MD(9, z); F.lathe([(1.6, -.1), (1.6, .1), (1.45, .14), (1.45, .2), (0, .2)], x, v, z, 'y', 44, 'grey')
        x, z = s*3.75, -125.8; v = MD(4, z); F.lathe([(1.15, v), (1.15, v+1.05), (1.09, v+1.05), (1.09, v+.05), (0, v+.05)], x, 0, z, 'y', 32, 'grey'); F.ring(1.13, .04, x, v+1.05, z, 'y', 32, 5, 'grey'); mk51(F, x, v-.12, z, s*2.4); bitt(F, s*1.4, MD(1.4, -125.7), -125.7, pi/2, .18, .64, .92); bitt(F, s*2.5, MD(2.5, -131.5), -131.5, .6*s, .16, .6, .8)
        F.box(3.2, .5, 1.7, s*2.45, MD(2, -115.2)+.25, -115.2, .05, 'grey')
    for x, z, r, h in ((-4.9, -99.85, 1.0, 1.5), (4.2, -99.6, 1.0, 1.5), (-4.0, -77.9, .95, 1.4), (6.4, -76.4, .95, 1.4), (-.45, -94.7, .75, 1.0), (.8, -92.25, .55, .9), (-2.4, -123.4, .75, 1.0), (-5.5, -125.0, .5, .9), (5.9, -126.2, .0, 0)): r and mushroom(F, x, MD(x, z), z, r, h)
    for z in (-99.95, -101.95): x = -1.45; F.lathe([(.98, 0), (.98, .9), (.92, .9), (.92, .1), (0, .1)], x, MD(1.4, z), z, 'y', 34, 'grey'); F.ring(.95, .05, x, MD(1.4, z)+.9, z, 'y', 34, 5, 'grey')
    for x, z, a, b in ((-.7, -96.7, 1.0, 1.5), (2.9, -104.2, 1.2, 1.5), (-7.0, -109.2, .9, 1.0), (-.95, -77.5, 1.3, 2.6), (3.0, -123.0, 2.0, 2.6), (.85, -85.95, 1.0, 1.2)): hatch(F, x, MD(x, z), z, a, b)
    tray(F, 3.9, MD(4, -86.5), -86.5, 1.15, 1.35)
    stern_crane(F, 0, MD(0, -131.0)+.05, -131.0, 0.0, 6.7, 9.0); K_.lines(F, 209.0, 2.2, 1.8) if False else None
    o = [(ME(z)-.12, z) for z in (-132.6, -133.2, -133.6)]; F.tube([(0, MD(0, -133.6), -133.6), (0, MD(0, -133.6)+5.6, -134.6)], .055, 8, 'grey')


def turret2(b, g):
    """Her second turret: a screen across the after end of her roof, three light guns before it."""
    t = plain(b, g); H = 2.99; q = [(4.25, -9.35), (4.3, -7.9)]; b.wall([(-4.25, -7.7), (-4.25, -9.8), (4.25, -9.8), (4.25, -7.7)], H-.02, H+.95, .07, 'grey'); b.tube([(-4.25, H+.95, -7.7), (-4.25, H+.95, -9.8), (4.25, H+.95, -9.8), (4.25, H+.95, -7.7)], .045, 6, 'grey')
    [b.box(1.6, .4, .28, x, H+.35, -9.6, .04, 'grey') for x in (-3.0, -1.0, 1.0, 3.0)]; return t
def turret3(b, g):
    """Her after turret: a quad in its tub on the after end of her roof, a box for its director."""
    t = plain(b, g); H, z, R = 2.99, -7.45, 2.72; v = H+.42; q = [(R*math.cos(a), z+R*math.sin(a)) for a in [pi*i/16 for i in range(17)]]; o = [(2.72, -9.3)]+q+[(-2.72, -9.3), (-1.9, -10.1), (1.9, -10.1)]
    b.prism(o, H-.02, v, 'grey', bottom=False, top=False); b.prism(o, v, v+.004, 'deck', bottom=False); b.wall(o, H+.3, v+1.45, .06, 'grey', closed=True); b.tube([(x, v+1.45, w) for x, w in o], .045, 6, 'grey', closed=True); b.lathe([(1.2, 0), (1.2, .3), (1.12, .35), (0, .35)], 0, v, z, 'y', 32, 'grey')
    b.box(1.2, 1.25, 1.2, .75, H+.6, 1.1, .05, 'grey'); mk51(b, .75, H+1.25, 1.1); return t
def plain(b, g):
    """Her triple turret without the seams and straps of its roof, its flanks clear."""
    keep = bb.raft_flat; bb.raft_flat = lambda *a, **k: None
    try: return us.KINDS['t406c3'][0](b, g)
    finally: bb.raft_flat = keep


def forefoot(out, L):
    """Her forefoot brought down square to the keel, a little forward of her stem, as the pictures of her hull have it."""
    F = P('Forefoot'); F.crease = 50; out.append(F); R = []
    for y, zf, k in ((-10.97, 128.95, .45), (-10.8, 129.2, .8), (-10.2, 129.3, 1), (-8.5, 129.2, 1), (-6, 129.05, .95), (-3.5, 128.9, .8)):
        h = [(max(L.half(126.0, max(y, -10.4)), .3)*k-.03, 126.0), (max(.62, L.half(128.0, y)+.01)*k, 128.0), (.4*k, 128.6), (.1, zf)]; R.append([(x, y, z) for x, z in h]+[(-x, y, z) for x, z in h[::-1]])
    F.loft(R, 'hull')


def run_aft(L):
    """Her side under her deck drawn in toward her stern, as the pictures of her hull from aft and below have it."""
    from hullform import spline
    g = spline([120, 130, 140, 158, 172, 186, 200, 212, 217], [0, 0, 0, .061, .129, .184, .227, .257, .287]); b = type(L).b
    def half(f, t): u = min(1, max(0, (1-t)/.388)); return b(L, f, t)*(1-(max(0, g(f)) if f > 130 else 0)*u*u*(3-2*u))
    return half
