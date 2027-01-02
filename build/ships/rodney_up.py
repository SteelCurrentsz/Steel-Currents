"""Steel Currents: Naval Battles. HMS Rodney's upperworks, traced off the owner's five pictures (2 Jan 2027; they show her sister, and by the owner's word
the ship drawn from them is the Rodney): one lens and a camera each were solved for them together off where her guns, masts, funnel and ends stand, and every
place and height below was read through them. Her one tall tower, blunt-nosed and broad behind, with its two rows of windows; the open bridge wrapped round
its head; the main director, a round high-angle director either side of it, the tall shaft and its boat-shaped top; the single broad funnel; her dark tripod.
Plain plate all through. Outlines run up her port side from forward. Metres: z from her middle, y from her waterline."""
from common import *
from kriegsmarine import barrel
import guns as small_, faceout
from kit import turn_out
from usn_battleship import side
from usn_cruiser import pole, yard_on
from scharnhorst_up import at_, body, deck_, rail_, sweep, oval_, stack, hoop, ladder, steps, solid, boom
from kurfurst_up import eye, along, arc, box_, louvre
from hood_up import plate_, S_, light, float_, post, lamp_, oval3, launch_
from warspite_up import _port, vent_
on = None; ME = None                                                                       # her deck and its edge, lent by rodney.py

SD, CT, HD = 10.45, 12.5, 12.3                                                             # shelter deck; the conning tower's platform; the house deck before her funnel
LW, UW, BT, TF = 21.85, 24.27, 25.05, 33.0                                                 # sills of her two rows of windows, her open bridge's deck, the floor of the top
FZ, FT1 = -47.0, 24.25                                                                     # her funnel
MM, MST = -68.6, 31.0                                                                      # her mainmast, its star


def mir(q): return q+[(-x, z) for x, z in q[::-1] if abs(x) > 1e-3]
def fil(q, rs, n=7):
    "an open run with its corners rolled: one radius for all, or {corner: radius}"
    o = [q[0]]
    for i in range(1, len(q)-1):
        r = rs.get(i, 0) if isinstance(rs, dict) else rs; a, b, c = map(Vector, (q[i-1], q[i], q[i+1])); u, v = (a-b), (c-b); k = min(r, u.length*.48, v.length*.48)
        if k < .02: o.append(q[i]); continue
        s, e = b+u.normalized()*k, b+v.normalized()*k; o += [tuple(s*(1-t)**2+b*2*t*(1-t)+e*t*t) for t in [j/n for j in range(n+1)]]
    return o+[q[-1]]
def out_(q, d, c=None):
    "an open run (port side, from forward) moved d out"
    N = []; r = []
    for a, b in zip(q, q[1:]): l = math.dist(a, b) or 1; N.append((-(b[1]-a[1])/l, (b[0]-a[0])/l))
    for i, (x, z) in enumerate(q):
        a, b = N[max(0, i-1)], N[min(len(N)-1, i)]; k = 1+a[0]*b[0]+a[1]*b[1]; r.append((x+d*(a[0]+b[0])/max(k, .5), z+d*(a[1]+b[1])/max(k, .5)))
    return r
def walls(p, rows, mat='grey', back=True):
    "one skin up through runs of the same number of corners, [(run, y)...], both sides of her, joined across her bow and her back"
    R = [[(x, y, z) for x, z in mir(q)] for q, y in rows]; p.loft(R, mat, caps=False)
def face_at(s, a, b, t, y, off=0.0):
    dx, dz = b[0]-a[0], b[1]-a[1]; return T(s*lerp(a[0], b[0], t), y, lerp(a[1], b[1], t)) @ RY(s*math.atan2(-dz, dx)) @ T(0, 0, off)
def glaze(p, a, b, y0, y1, n, mirr=True, lip=.07):
    "a row of her windows: the glass set back in plate, a stout sill and head, square posts between"
    w = math.dist(a, b)
    for s in (S_ if mirr else (1,)):
        with p.at(face_at(s, a, b, .5, y0) if mirr else T((a[0]+b[0])/2, y0, (a[1]+b[1])/2)):
            h = y1-y0; p.cube(w, h, .03, 0, h/2, -.05, 'glass'); p.box(w+.06, .09, .16, 0, .02, .0, .02, 'grey'); p.box(w+.06, .09, .16, 0, h-.02, .0, .02, 'grey')
            for i in range(n+1): p.box(.085, h, .13, lerp(-w/2, w/2, i/n), h/2, .0, .02, 'grey')
def hole(p, m, r=.17):
    "a scuttle: a plain steel rim, dark glass"
    with p.at(m): p.lathe([(r+.05, 0), (r+.05, .05), (r, .06), (r, .02)], ax='z', seg=18, mat='grey'); p.disc(r+.005, 0, .025, 0, 'z', 18, 'black') if hasattr(p, 'disc') else p.cyl(r+.005, .02, 0, .02, 0, 'z', 18, .0, 'black')
def crest(p, x, y, z): p.lathe([(.2, 0), (.2, .05), (.14, .08), (0, .08)], x, y, z, 'z', 24, 'brass'); p.cube(.2, .24, .03, x, y+.02, z+.09, 'red'); p.cube(.14, .1, .03, x, y+.26, z+.05, 'brass')
def tub(p, q, y0, y1, lo, k=.8, th=.07, floor='deck'):
    "a light gun's balcony: its floor, a screen round it, the plate under it drawn in"
    o = q; plate_(p, o, y0-.02, y1, th=th); p.tube(at_(o, y1), .045, 6, 'grey'); p.prism(o, y0-.06, y0, floor); c = ((o[0][0]+o[-1][0])/2, (o[0][1]+o[-1][1])/2); i = [(lerp(c[0], x, k), lerp(c[1], z, k)) for x, z in o]
    R = lambda t: [(lerp(c[0], x, lerp(k, 1, math.sin(t))), lo+(y0+.1-lo)*(1-math.cos(t)), lerp(c[1], z, lerp(k, 1, math.sin(t)))) for x, z in o]; p.loft([R(pi/2*j/5) for j in range(6)], 'grey', caps=True)
def sidep(q, s): return [(s*x, z) for x, z in q]
def roll_(p, m, l, n=2, r=.2):
    "canvas rolled and lashed"
    with p.at(m): [p.cyl(r, l, 0, r+i*.3*0, i*2*r, 'x', 14, .05, 'canvas') for i in range(n)]; [p.ring(r+.02, .025, e*l, r, i*2*r, 'x', 14, 4, 'wood') for i in range(n) for e in (-.33, 0, .33)]
def raft_(p, m, w, h):
    "a Carley float against a wall: a fat lashed ring round a slatted floor, w long and h high"
    with p.at(m):
        w, h = w*1.1, h*1.12; r = .24; a, b = max(w, h)/2-r, min(w, h)/2-r; o = [(e*(a-b)+b*math.cos(t), b*math.sin(t)) for e, g in ((1, -pi/2), (-1, pi/2)) for t in [g+pi*i/9 for i in range(10)]]; o = o if w > h else [(-y, x) for x, y in o]
        p.tube([(x, y, r+.02) for x, y in o], r, 12, 'grey', closed=True)
        for i in range(1, 20, 2): t, u = Vector((*o[i], 0)), Vector((*o[(i+1)%20], 0))-Vector((*o[i-1], 0)); p.push(T(t.x, t.y, r+.02) @ RZ(math.atan2(u.y, u.x))); p.ring(r+.012, .02, 0, 0, 0, 'x', 12, 4, 'dark'); p.pop()
        aw, ah = (w-.9, h-.9); p.box(aw, ah, .06, 0, 0, .16, .02, 'wood'); k = int(aw/.18); [p.cube(.03, ah, .03, lerp(-aw/2, aw/2, (i+.5)/k), 0, .21, 'dark') for i in range(k)]; k = int(ah/.22); [p.cube(aw, .03, .03, 0, lerp(-ah/2, ah/2, (i+.5)/k), .21, 'dark') for i in range(k)]
def scuts(p, a, b, y, ts, r=.16):
    for t in ts:
        for s in S_:
            hole(p, face_at(s, a, b, t, y), r)


# ---- her tower -----------------------------------------------------------------------------------------------------------------------------------------
F0 = [(.95, -18.1), (2.9, -21.75), (4.05, -22.95), (5.4, -25.6), (5.35, -29.2), (2.9, -31.55)]
def tower(out):
    B = P('Tower'); out.append(B); B.crease = 26
    lo = fil(F0, {1: .8, 2: .5, 3: .7, 4: 1.6}); fr = lambda q: [(0, q[0][1])]+q
    lo = fil([(0, -18.1)]+F0, {1: .55, 2: .8, 3: .5, 4: .7, 5: 1.6})[1:]; i0 = next(i for i, (x, z) in enumerate(lo) if z < -22.9)
    B.prism(mir(lo), SD-.02, 20.45, 'grey', bottom=False, top=True)                           # the body of it, one plain wall
    # the lower bridge: glazed forward, abaft that an open gallery behind breast-high plate
    g = F0; nose = [(x, z) for x, z in lo if z > -22.9]; (x0_, z0_), (x1_, z1_) = lo[i0-1], lo[i0]; cut_ = (lerp(x0_, x1_, (z0_+22.9)/(z0_-z1_)), -22.9); nose = nose + [cut_]; B.prism(mir(nose), 20.4, LW, 'grey', bottom=False, top=False); B.prism(mir([(x*.93, z-.1) for x, z in nose]), LW-.02, 22.35, 'black', bottom=False, top=False)
    for s in S_:
        q = sidep([cut_]+lo[i0:], s); plate_(B, q, 20.4, 21.75, th=.08); B.tube(at_(q, 21.75), .05, 6, 'grey')
        for t in (.25, .5, .75, .98): k = lo[i0:]; x, z = k[int(t*(len(k)-1))]; B.rod((s*(x-.1), 21.4, z), (s*(x-.1), 22.4, z), .045, 7, 'grey')
    B.tube([(-2.9, 21.45, -31.55), (2.9, 21.45, -31.55)], .04, 6, 'grey'); [B.rod((x, 20.45, -31.5), (x, 22.4, -31.5), .045, 7, 'grey') for x in (-2.8, -1, 1, 2.8)]
    glaze(B, (-.95, -18.1), (.95, -18.1), LW, 22.42, 4, False); glaze(B, (1.0, -18.15), (2.9, -21.7), LW, 22.42, 4)
    for s in S_: plate_(B, [(s*2.25, -22.85), (s*(nose[-1][0]-.04), min(-22.85, nose[-1][1]+.02))], 20.42, 22.4, th=.07)                     # the after wall of her lower bridge
    core = [(0, -22.4), (2.3, -22.9), (3.4, -24.6), (3.4, -29.0), (1.9, -30.2)]; B.prism(mir(core[1:]), 20.4, BT, 'grey', bottom=False, top=False)
    for y in (20.5, 23.0): [B.door(s*1.1, y, -30.2, 'z-', .68, 1.55) for s in S_]; [hole(B, T(s*3.4, y+1.15, z) @ RY(s*pi/2), .16) for s in S_ for z in (-25.6, -28.0)]
    # the strake between the two rows, standing proud of both, rolled under at its foot
    def ring(d, y, back=0.0): q = out_([(0, -18.1)]+F0, d); q = fil(q, {1: .3, 2: .9, 3: .5, 4: .6, 5: 1.5})[1:]; return q, y
    walls(B, [ring(-.05, 22.38), ring(.1, 22.46), ring(.2, 22.7), ring(.2, UW-.05), ring(.14, UW), ring(.0, UW)]); B.prism(mir(ring(-.02, 0)[0]), 22.4, 22.5, 'grey', bottom=True, top=False); B.prism(mir(ring(-.02, 0)[0]), 22.95, 23.0, 'deck', bottom=False)
    crest(B, .55, 23.3, -17.9)
    # the upper bridge: glazed forward and again along the broad part, open behind
    n2 = [(x, z) for x, z in ring(.05, 0)[0] if z > -22.6]; B.prism(mir([(x*.95, z-.12) for x, z in n2]), UW-.3, BT, 'black', bottom=False, top=False)
    P1 = out_([(0, -18.1)]+F0, .12)[1:]
    glaze(B, (-P1[0][0], P1[0][1]), P1[0], UW, 24.82, 4, False); glaze(B, P1[0], P1[1], UW, 24.82, 6); glaze(B, P1[2], P1[3], UW, 24.82, 4); glaze(B, P1[3], (P1[4][0], -28.9), UW, 24.82, 5)
    for s in S_: plate_(B, sidep([P1[1], P1[2]], s), UW-.02, 24.95); [B.rod((s*x, UW, z), (s*x, BT, z), .05, 7, 'grey') for x, z in ((5.0, -29.9), (3.9, -30.9), (2.8, -31.5), (1.0, -31.5))]
    bridge(B); balconies(B)
    # scuttles row by row as the pictures have them, rungs up her nose's shoulder
    for y, k in ((19.35, 1), (17.35, .5), (15.4, 1)): [hole(B, T(s*.5, y, -18.1), .19) for s in S_ if k == 1 or s > 0]; scuts(B, F0[0], F0[1], y-.02, (.3, .72) if k == 1 else (.42, .86), .19)
    scuts(B, F0[3], F0[4], 19.3, (.3, .75), .19); scuts(B, F0[3], F0[4], 16.6, (.18, .7), .19); scuts(B, F0[3], F0[4], 14.4, (.45,), .19); scuts(B, F0[4], F0[5], 18.0, (.62,), .19)
    for s in S_:
        with B.at(face_at(s, F0[1], F0[2], .25, 0)): B.rungs(0, 14.2, 21.6, 0, 'z+', .4, .32, .13)
    for y in (18.4, 15.9): [B.tube([(s*x*1.002, y, z) for x, z in lo[:i0-2]], .02, 4, 'grey') for s in S_]
    B.door(0, SD+.1, -31.55, 'z-', .7, 1.6); [hole(B, T(x, y, -31.55) @ RY(pi), .18) for x in (-1.5, 1.5) for y in (14.6, 17.0, 19.2)]
    # up her back: the ladder's landing with its flared rail, the long ladder under it
    o = [(1.5, -31.5), (1.5, -32.7), (1.1, -33.4), (-1.1, -33.4), (-1.5, -32.7), (-1.5, -31.5)]; deck_(B, o, 23.0, .1); rail_(B, o, 23.0, h=1.05, every=.8); B.stairs((.9, 20.0, -33.6), (.9, 23.0, -32.5), .6) if False else None
    at = lambda t, e: (1.62-.05*t, lerp(23.1, 16.2, t), lerp(-32.1, -33.5, t)-e)
    for e in (0, .5): B.tube([at(0, e), at(1, e)], .035, 6, 'grey')
    [B.rod(at(i/21, 0), at(i/21, .5), .02, 5, 'grey') for i in range(22)]
    B.stairs((-.5, 23.0, -33.0), (-.5, BT, -31.3), .62)
    for s in S_: solid(B, [(s*.9, 22.9, -31.55), (s*.9, 22.9, -33.2), (s*.9, 22.0, -31.55), (s*.98, 22.9, -31.55), (s*.98, 22.9, -33.2), (s*.98, 22.0, -31.55)], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 5, 3)])


RIM = [(1.25, -17.75), (3.15, -21.3), (4.3, -22.75), (5.65, -25.5), (5.62, -28.3)]; LOB = (5.5, -29.75, 1.32)
def bridge(B):
    "the open bridge: a deep plain screen round it, its head turned out forward to throw the wind up, a round wing at the back of either side"
    a0 = math.atan2(5.62-LOB[0], 1.32); L_ = [(LOB[0]+LOB[2]*math.sin(t), LOB[1]+LOB[2]*math.cos(t)) for t in [lerp(.35, 4.6, i/22) for i in range(23)]]
    f = fil([(0, -17.75)]+RIM+[L_[0]], {1: .25, 2: .6, 3: .5, 4: .7, 5: .3})[1:-1]; deck_(B, mir(fil([(0, -17.75)]+RIM, {1: .2, 2: .6, 3: .5, 4: .7})[1:]+[(5.3, -30.9), (3.0, -31.5)]), BT, .2, 'wood')
    for s in S_:
        q = sidep(f+L_, s); plate_(B, q, BT-.2, 26.1, th=.08); B.tube(at_(q, 26.1), .05, 7, 'grey'); B.prism(sidep(L_, s), BT-.14, BT-.01, 'wood')
        k = [(x, z) for x, z in f if z > -23.2]; w = out_(k, .26); B.add([(s*x, 26.12, z) for x, z in k]+[(s*x, 25.72, z) for x, z in w]+[(s*x, 25.4, z) for x, z in k], [fc if s > 0 else fc[::-1] for i in range(len(k)-1) for fc in ((i, len(k)+i, len(k)+i+1, i+1), (len(k)+i, 2*len(k)+i, 2*len(k)+i+1, len(k)+i+1))], 'grey'); B.tube([(s*x, 25.74, z) for x, z in w], .035, 6, 'grey')
    plate_(B, [(-f[0][0], f[0][1]), f[0]], BT-.2, 26.1); z = f[0][1]; x = f[0][0]; B.add([(-x, 26.12, z), (x, 26.12, z), (-x-.06, 25.72, z+.26), (x+.06, 25.72, z+.26), (-x, 25.4, z), (x, 25.4, z)], [(0, 2, 3, 1), (2, 4, 5, 3)], 'grey'); B.tube([(-x-.06, 25.74, z+.26), (x+.06, 25.74, z+.26)], .035, 6, 'grey')
    # what stands on it: the compass and the chart table forward, sights and voice pipes along the screen, two lamps, the flag deck's rails aft
    B.lathe([(.26, 0), (.26, .06), (.15, .12), (.15, .85), (.24, .95), (.24, 1.12), (.1, 1.28), (0, 1.3)], 0, BT, -19.0, 'y', 22, 'brass'); B.box(1.1, .95, .7, .1, BT+.48, -20.3, .03, 'grey'); B.box(1.2, .05, .8, .1, BT+.98, -20.3, .02, 'wood')
    for s in S_:
        for x, z in ((.85, -18.5), (1.75, -19.7), (2.6, -21.2), (3.95, -23.1), (4.5, -24.2)): B.lathe([(.05, 0), (.05, .85), (.12, 1.05), (.14, 1.1), (0, 1.02)], s*x, BT, z, 'y', 14, 'brass')
        for x, z, a in ((1.9, -20.6, .7), (4.75, -25.2, 1.2)): B.lathe([(.2, 0), (.2, .06), (.07, .12), (.07, 1.05), (0, 1.05)], s*x, BT, z, 'y', 16, 'grey'); B.push(T(s*x, BT+1.15, z) @ RY(s*a)); [B.cyl(.075, .5, e, 0, .05, 'z', 12, .01, 'dark') for e in (-.1, .1)]; B.pop()
        lamp_(B, s*3.35, BT-.15, -22.3, s*.9, .3); lamp_(B, s*5.0, BT-.15, -24.9, s*1.5, .3); B.box(.6, .8, .5, s*2.9, BT+.4, -30.8, .04, 'grey'); rail_(B, [(s*4.1, -30.9), (s*3.0, -31.45), (s*1.0, -31.45)], BT)
        # the yards out of her nose's shoulders, raked forward, for the halyards
        t = (s*6.3, 25.75, -17.5); [B.tube([a, t], .05, 8, 'grey') for a in ((s*1.35, 25.4, -17.9), (s*2.9, 25.2, -20.9), (s*2.0, 24.95, -19.2))]; B.tube([(s*1.9, 25.6, -17.85), (s*2.4, 25.3, -20.0)], .03, 6, 'grey')
        for z in (-21.0, -26.4): pass
        a = s*2.86; B.rod((a, 24.2, -20.95), (a, 26.3, -20.95), .07, 9, 'grey'); B.tube([(s*1.9, 24.62, -18.9), (s*3.05, 24.75, -21.0), (s*3.9, 25.1, -22.9)], .05, 8, 'grey'); [B.rod((a, v, -20.95), (s*1.95, 24.65, -19.0) if k else (s*3.8, 25.06, -22.7), .022, 5, 'grey') for k in (0, 1) for v in (26.1,)]
    # the signal lantern in its cage before her face
    for x in (-.75, -.1): B.beam((x, 24.72, -17.9), (x, 24.72, -16.4), .05, .05, 'grey')
    [B.tube([(x, 24.72, z), (x, 25.85, z)], .025, 5, 'rail') for x in (-.75, -.1) for z in (-16.4, -17.0)]; [B.tube([(-.75, y, -16.4), (-.1, y, -16.4), (-.1, y, -17.0), (-.75, y, -17.0)], .025, 5, 'rail', closed=True) for y in (24.75, 25.85)]; B.lathe([(.16, 0), (.16, .08), (.1, .12), (.1, .34), (0, .36)], -.42, 24.75, -16.7, 'y', 16, 'white')


def balconies(B):
    "what hangs on her tower's sides: the box under the lower windows, the one abaft it, three balconies of light guns"
    for s in S_:
        with B.at(face_at(s, F0[0], F0[1], .42, 0)):                                           # a square-cornered pocket, its foot drawn in
            w, d = 1.5, .75; f_ = lambda w, d, y: [(-w, y, 0), (-w, y, d*.6), (-w+.25, y, d), (w-.25, y, d), (w, y, d*.6), (w, y, 0)]; B.loft([f_(.72, .3, 20.15), f_(1.45, d, 20.95), f_(w, d, 21.1), f_(w, d, 21.8)], 'grey', caps=True); B.tube([v for v in f_(w, d, 21.8)], .035, 6, 'grey')
        q = fil([(4.2, -23.2), (5.3, -23.2), (6.0, -24.6), (5.95, -25.4), (5.2, -25.7)], {1: .35, 2: .35, 3: .35}); o = sidep(q, s); c = (4.9, -24.9)
        B.loft([[(s*lerp(c[0], x, .8), 20.05, lerp(c[1], z, .8)) for x, z in q], [(s*lerp(c[0], x, .97), 20.3, lerp(c[1], z, .97)) for x, z in q], [(x, 20.5, z) for x, z in o], [(x, 21.45, z) for x, z in o]], 'grey', caps=False); B.add([(s*lerp(c[0], x, .8), 20.05, lerp(c[1], z, .8)) for x, z in q], [tuple(range(len(q)))], 'grey'); B.tube(at_(o, 21.45), .04, 6, 'grey')
        # the middle one, its round nose, the red locker of flags on its side; the low one, a long curl of plate; the after one on lattice brackets with a screen behind it
        q = fil([(3.5, -22.2), (4.35, -21.3), (5.4, -21.4), (6.7, -22.3), (7.05, -23.2), (6.95, -24.3), (5.3, -25.9)], {1: .6, 2: .6, 3: .4, 4: .2}); tub(B, sidep(q, s), 18.5, 19.45, 17.75, .6)
        B.box(.5, .95, 1.35, s*7.25, 18.9, -23.75, .03, 'red'); [B.cube(.06, .9, .05, s*7.66, 18.95, z, 'white') for z in ()]; [B.box(.53, .05, 1.38, s*7.25, y, -23.75, .01, 'red') for y in (18.65, 19.0)]
        for z in (-22.6, -24.2): solid(B, [(s*5.0, 17.9, z), (s*6.6, 18.0, z), (s*4.6, 16.9, z), (s*5.0, 17.9, z+.08), (s*6.6, 18.0, z+.08), (s*4.6, 16.9, z+.08)], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 5, 3)])
        q = fil([(1.9, -19.8), (2.9, -19.6), (5.2, -21.1), (6.4, -22.6), (6.45, -24.2), (5.2, -25.3)], {1: .6, 2: 1.0, 3: 1.1, 4: .7}); tub(B, sidep(q, s), 15.05, 16.1, 14.15, .6)
        q = fil([(5.2, -27.6), (6.65, -28.1), (6.95, -29.6), (6.65, -31.2), (5.2, -31.95), (3.0, -31.9), (2.9, -31.5)], {1: .4, 2: .6, 3: .9, 4: .5}); o = sidep(q, s); B.prism(o, 17.85, 17.95, 'deck'); plate_(B, o, 17.15, 18.7); B.tube(at_(o, 18.7), .05, 6, 'grey')
        sc = [(s*x, z) for x, z in q if z < -30.9]; B.wall(sc, lambda x, z: 18.65, lambda x, z: 20.0, .07)
        for k in range(1, 9): i = int(k*(len(q)-1)/9); x, z = q[i]; B.beam((s*x*1.008, 17.2, z), (s*x*1.008, 18.65, z), .05, .05, 'grey')
        for a, b in (((6.6, 17.15, -28.2), (5.35, 14.0, -27.6)), ((6.8, 17.15, -30.2), (5.3, 13.6, -29.0)), ((6.3, 17.15, -31.2), (5.0, 14.0, -30.0)), ((6.8, 17.15, -30.0), (5.35, 14.0, -27.8)), ((6.6, 17.15, -28.4), (5.3, 15.5, -29.0)), ((4.4, 17.15, -31.8), (3.6, 14.3, -31.1)), ((6.3, 17.15, -31.1), (3.7, 15.6, -31.1))): B.beam((s*a[0], a[1], a[2]), (s*b[0], b[1], b[2]), .1, .1, 'grey')
        for z, x in ((-28.9, 5.7), (-31.0, 5.2)): box_(B, s*(x-.1), 17.95, z-1.0, .9, .8, .5)
    for s in S_: B.lathe([(.95, SD), (.95, 13.55), (1.05, 13.6), (1.05, 13.72), (.8, 14.2), (.3, 14.45), (0, 14.45)], s*4.9, 0, -23.0, 'y', 30, 'grey')


# ---- the directors over her bridge, the shaft and the top on it ---------------------------------------------------------------------------------------------
def dct_(B, z, s=1, y=0.0):
    "the big director: a hood of flat plate, its face laid back, the rangefinder's fat barrel across its foot, a smaller box behind"
    with B.at(T(0, y, z) @ RY(0 if s > 0 else pi)):
        o = lambda w, a, b, v, c=.45: [(-w, v, -b+.35), (w, v, -b+.35), (w, v, a-c), (w-c, v, a), (-w+c, v, a), (-w, v, a-c)]
        B.loft([o(1.72, 1.95, 1.75, 0), o(1.78, 2.05, 1.8, .12), o(1.78, 2.05, 1.8, .95), o(1.7, 1.55, 1.8, 1.35), o(1.55, .95, 1.8, 2.02, .35), o(1.5, .9, 1.75, 2.06, .35)], 'grey')
        B.cyl(.44, 3.7, 0, .52, 1.75, 'x', 30, .06, 'grey')
        for q in S_: B.box(.62, .72, .8, q*2.1, .52, 1.78, .1, 'grey'); B.cube(.4, .42, .04, q*2.1, .52, 2.19, 'dark'); B.lathe([(.3, 0), (.3, .12), (0, .14)], q*2.38, .52, 1.75, 'x' if q > 0 else '-x', 20, 'grey')
        for q in (-.45, .12):                                                                # two tall slits laid in the sloping face
            a, b = Vector((q, 1.28, 1.63)), Vector((q, 1.95, 1.04)); B.beam(tuple(a), tuple(b), .2, .06, 'black'); [B.beam(tuple(a+Vector((e, .02, .03))), tuple(b+Vector((e, .02, .03))), .05, .1, 'grey') for e in (-.14, .14)]
        B.loft([o(1.35, -.2, 1.95, 1.9, .2), o(1.35, -.2, 1.95, 2.5, .2)], 'grey'); [B.cube(.34, .2, .04, q, 2.28, -.18, 'dark') for q in (-.8, -.25, .3, .85)]; B.box(.7, .5, .6, -.5, 2.6, -1.2, .05, 'grey')
        B.rungs(1.78, .2, 1.8, -.6, 'x+', .4, .3, .1)
def troughs(B, z, y, w=3.3, s=1):
    "two long wire troughs on a frame over the hood: her gunnery set"
    for v, d in ((0, 0), (.52, -.12)):
        B.tube([(-w/2, y+v, z+d), (w/2, y+v, z+d)], .05, 7, 'rail'); [B.tube([(x, y+v+.2, z+d+s*.3), (x, y+v, z+d), (x, y+v-.2, z+d+s*.3)], .022, 4, 'rail') for x in [lerp(-w/2, w/2, i/16) for i in range(17)]]; [B.tube([(-w/2, y+v+e, z+d+s*.3), (w/2, y+v+e, z+d+s*.3)], .025, 4, 'rail') for e in (-.2, .2)]
    for x in (-w*.28, w*.28): B.beam((x, y-.75, z-s*.2), (x, y+.55, z-s*.1), .07, .07, 'grey')
def hadt_(B, x, y, z, s):
    "her round high-angle director: a fat drum drawn in above, the hood's sloping front with its slits, a cap, the finder's ends out of its sides"
    with B.at(T(x, y, z) @ RY(0)):
        B.lathe([(1.62, 0), (1.62, .25), (1.46, .3), (1.52, .7), (1.52, 1.25), (1.44, 1.6), (1.22, 1.95), (.8, 2.2), (0, 2.3)], 0, 0, 0, 'y', 52, 'grey')
        n = 44; R = lambda k, v, cut: [(k*math.sin(t), v, min(k*math.cos(t), cut)-.3) for t in [2*pi*i/n for i in range(n)]]; B.loft([R(1.18, 1.0, 9), R(1.18, 1.75, 1.18), R(1.14, 2.75, .28), R(1.08, 2.95, .1), R(.95, 3.0, .05)], 'grey')
        B.lathe([(.55, 2.98), (.55, 3.25), (.5, 3.3), (0, 3.3)], 0, 0, -.85, 'y', 26, 'grey'); B.cube(.5, .16, .04, 0, 3.12, -.3, 'dark')
        for q in (-.45, .15):                                                                # the slits lie in its sloping front
            a, b = Vector((q, 1.95, .82)), Vector((q, 2.72, .06)); B.beam(tuple(a), tuple(b), .2, .05, 'black'); [B.beam(tuple(a+Vector((e, .03, .03))), tuple(b+Vector((e, .03, .03))), .045, .1, 'grey') for e in (-.13, .13)]
        for q in S_: B.lathe([(.2, 0), (.2, .55), (.26, .58), (.26, .85), (0, .85)], q*1.35, 1.35, .1, 'x' if q > 0 else '-x', 20, 'grey')
        B.push(RY(s*1.75)); B.rungs(0, .3, 1.4, 1.53, 'z+', .38, .3, .1); B.pop()
def topdir(B, y, z, h, hi=0.0):
    "one of the two small directors of her top: a many-sided pot under a shallow tiled lid, a thin finder through it, its fishbone aerials over it on a frame"
    with B.at(T(0, y, z)):
        B.lathe([(.72, 0), (.72, h), (.95, h+.3), (0, h+.3)], ax='y', seg=36, mat='grey')
        o = lambda r, v: [(r*math.sin(t+pi/8), v, r*math.cos(t+pi/8)) for t in [k*pi/4 for k in range(8)]]; B.loft([o(.95, h+.25), o(1.22, h+.45), o(1.22, h+1.55)], 'grey'); B.loft([o(1.5, h+1.5), o(1.5, h+1.58), o(.85, h+2.05), o(.8, h+2.12)], 'grey'); B.box(.8, .25, .8, 0, h+2.2, 0, .06, 'grey')
        for q in S_: B.lathe([(.17, 0), (.17, 1.3), (.22, 1.32), (.22, 1.62), (0, 1.62)], q*1.1, h+.98, .35, 'x' if q > 0 else '-x', 18, 'grey')
        B.cyl(.3, .7, .55, h+.95, 1.1, 'z', 20, .05, 'grey'); B.cube(.5, .4, .04, -.4, h+1.0, 1.15, 'dark')
        v = h+2.62+hi; [B.beam((q*.95, h+1.6, e), (q*.95, v, e), .05, .05, 'grey') for q in S_ for e in (-.6, .6)]; [B.beam((q*.95, h+1.7, -.6), (q*.95, v, .6), .035, .035, 'grey') for q in S_] if hi else None
        B.beam((-1.4, v, .1), (1.4, v, .1), .09, .09, 'grey')
        for x in (-1.3, -.65, 0, .65, 1.3): B.tube([(x, v+.04, -.7), (x, v+.04, 1.5)], .03, 5, 'rail'); [B.rod((x-.2, v+.04, z_), (x+.2, v+.04, z_), .018, 4, 'rail') for z_ in (-.6, -.2, .25, .6, .95, 1.3)]
def capsule_(w, a, b, z, n=18):
    "a round-ended outline w to either hand, its ends a before and b abaft z"
    return [(w*math.cos(t), z+a-w+w*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]+[(-w*math.cos(t), z-b+w-w*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]


SHZ = -29.3
def tops(out):
    B = P('Directors'); out.append(B); B.crease = 28; z = -23.9
    B.lathe([(1.84, BT-.02), (1.84, 27.95), (1.72, 28.0), (1.72, 28.08), (1.98, 28.14), (1.98, 28.72), (1.8, 28.9), (0, 28.9)], 0, 0, z, 'y', 60, 'grey'); B.lathe([(1.84, 27.0), (2.0, 27.0), (2.0, 27.07), (1.84, 27.07)], 0, 0, z, 'y', 52, 'grey'); deck_(B, [(2.3, z+.2), (2.3, z+1.5), (1.2, z+2.45), (-1.2, z+2.45), (-2.3, z+1.5), (-2.3, z+.2)], 27.1, .06); 
    for i in range(12): B.push(T(0, 0, z) @ RY(pi*i/6)); B.side([(1.8, 27.0), (2.0, 27.0), (1.8, 26.75)], .05, 0, mat='grey'); B.pop()
    for a in (.5, -.5, 2.6, -2.6): B.push(T(0, 0, z) @ RY(a)); hole(B, T(0, 26.2, 1.84), .16); B.pop()
    dct_(B, z, 1, 28.95); troughs(B, z+1.05, 31.55)
    for s in S_: hadt_(B, s*3.42, BT+.6, -26.35, s); B.lathe([(1.55, BT-.02), (1.55, BT+.61), (0, BT+.61)], s*3.42, 0, -26.35, 'y', 44, 'grey')
    # the house at the shaft's foot, the rounded trunk that climbs its back, the shaft
    B.prism(capsule_(1.9, 2.3, 2.45, SHZ), BT-.02, 27.3, 'grey', bottom=False); B.tube(at_(capsule_(1.9, 2.3, 2.45, SHZ), 27.3), .04, 6, 'grey', closed=True)
    tr = [(1.75, -31.75), (1.75, -30.2), (1.5, -29.6), (1.0, -29.3)]; B.prism(mir(tr), 27.28, 29.9, 'grey', bottom=False); B.tube(at_(mir(tr), 29.9), .035, 5, 'grey', closed=True)
    B.loft([[(x, y, c) for x, c in capsule_(1.28, 2.2, 2.62, SHZ)] for y in (27.28, 32.7)], 'grey', caps=False); B.tube(at_(capsule_(1.3, 2.22, 2.64, SHZ), 31.5), .025, 5, 'grey', closed=True)
    for s in S_: B.box(.5, .45, .5, s*1.3, 30.1, -31.4, .05, 'grey'); hole(B, T(s*1.9, 26.5, -28.6) @ RY(s*pi/2), .2); plate_(B, [(s*1.9, -31.6), (s*3.2, -31.5)], BT, 27.3); B.rod((s*1.29, 27.3, -28.2), (s*1.29, 32.6, -28.2), .05, 7, 'grey')
    # her top: the plan of a boat, a deep screen from its stem to half its length, open rails abaft; its bottom drawn in to the shaft
    T_ = fil([(0, -23.4), (.6, -23.5), (1.6, -24.9), (2.0, -26.6), (2.0, -30.2)], {1: .15, 2: .6, 3: .8}); I_ = [(x*.87, min(z*1.0-.35, 0) if z > -24.5 else z-.2*(z > -26)) for x, z in T_]; ab = [(1.7, -30.9), (1.5, -32.6), (1.2, -33.4)]; o = mir(I_+ab); w1 = T_
    B.prism(o, TF-.1, TF, 'wood'); B.prism([(x*.99, z) for x, z in o], TF-.18, TF-.1, 'grey')
    for s in S_:
        lo_, hi_ = [(s*x, TF-.18, z) for x, z in I_], [(s*x, 34.2, z) for x, z in T_]; k = len(T_); fc = [(i, i+1, k+i+1, k+i) for i in range(k-1)]
        B.add(lo_+hi_, [f if s > 0 else f[::-1] for f in fc], 'grey'); B.add([(x-s*.06, y, z) for x, y, z in lo_+hi_], [f[::-1] if s > 0 else f for f in fc], 'grey'); w = out_(T_, .12)
        B.add([(s*x, 34.24, z) for x, z in T_]+[(s*x, 34.1, z) for x, z in w]+[(s*x, 33.85, z) for x, z in T_], [fc_ if s > 0 else fc_[::-1] for i in range(k-1) for fc_ in ((i, k+i, k+i+1, i+1), (k+i, 2*k+i, 2*k+i+1, k+i+1))], 'grey'); B.tube([(s*(x-.03), 34.22, z) for x, z in T_], .035, 5, 'grey')
        rail_(B, sidep([(1.74, -30.25)]+ab, s), TF, every=.9); plate_(B, [(s*2.0, -30.2), (s*1.25, -30.3)], TF, 34.15)
    B.loft([[(x*k, y, lerp(-28.9, z, kk)) for x, z in o] for y, k, kk in ((TF-.62, .72, .74), (TF-.45, .88, .9), (TF-.16, .99, .995))], 'grey', caps=False)
    B.side([(-24.6, TF-.35), (-27.15, TF-.35), (-27.15, TF-2.3)], .1, 0, mat='grey')
    for s in S_: [B.box(.16, .14, .3, s*(w1[i][0]-.1), 34.35, w1[i][1]-.2, .02, 'brass') for i in range(3, len(w1)-2, 4)]; lamp_(B, s*1.55, TF-.3, -25.6, s*1.1, .22)
    topdir(B, TF, -27.9, 1.95); topdir(B, TF, -32.15, .75, 1.25)
    for s in S_: B.box(.5, .75, .6, s*1.6, TF+.4, -29.2, .04, 'grey')
    # her foremast, a pole up the back of it on two lattice brackets, the lookout's basket, the aerial of her air warning set
    zt = -34.75; r = table([(29.8, .26), (36, .22), (42.3, .17)]); pole(B, (0, 29.95, zt), (0, 42.3, zt), r); pole(B, (0, 42.0, zt-.25), (0, 48.3, zt-.25), lambda y: .065)
    for y, za, w in ((30.1, -35.3, .55), (32.85, -36.6, 1.1)):
        a = [(w*.9, y, -31.7), (w, y, za), (-w, y, za), (-w*.9, y, -31.7)]; B.tube(a, .055, 7, 'grey', closed=True); [B.beam((-w*.95, y, c), (w*.95, y, c), .06, .06, 'grey') for c in (-32.8, -33.9, zt-.4)]; [B.tube([(s*w*.9, y-1.1, -31.7), (s*w, y, za)], .05, 7, 'grey') for s in S_]; [B.tube([(s*w*.9, y-.55, -32.9), (s*w*.95, y, -33.6)], .04, 6, 'grey') for s in S_]
    o = mir([(.75, -33.4), (1.15, -33.9), (1.15, -36.6)]); deck_(B, o, 32.95, .07); rail_(B, [(1.1, -33.5), (1.1, -36.5), (-1.1, -36.5), (-1.1, -33.5)], 33.0, every=.9)
    o = mir([(.35, zt-.1), (.55, zt-.5), (.5, zt-1.25), (.25, zt-1.5)]); B.loft([[(x*.5, 39.55, zt-.3+(c-zt)*.45) for x, c in o], [(x, 40.1, c) for x, c in o]], 'grey'); [B.tube(at_(o, y), .022, 5, 'rail', closed=True) for y in (40.55, 41.0, 41.4)]; [B.rod((x, 40.1, c), (x, 41.4, c), .02, 4, 'rail') for x, c in o]; B.cyl(.18, .7, 0, 41.7, zt-.35, 'y', 16, .03, 'grey')
    B.tube([(0, 39.9, zt-.9), (0, 42.25, zt-3.55)], .06, 8, 'grey'); ladder(B, 0, 33.2, 41.8, zt+.2, 'z+')
    aerial_(B, zt-.25, 44.0, 47.75)
def aerial_(B, z, a, b):
    "two rows of crossed rods, one over the other, on a thin spindle"
    for y in (a, b):
        B.rod((-2.9, y, z), (2.9, y, z), .035, 6, 'rail'); B.rod((-2.9, y+.02, z+.55), (2.9, y+.02, z+.55), .022, 5, 'rail'); [B.rod((x, y, z-.5), (x, y, z+.9), .02, 4, 'rail') for x in (-2.4, -1.2, 0, 1.2, 2.4)]
    B.rod((-.5, (a+b)/2, z), (.5, (a+b)/2, z), .03, 5, 'rail'); y = a-1.2
    while y < b: B.rod((-.22, y, z), (.22, y, z), .022, 4, 'rail'); y += .42


# ---- her conning tower, before the tower's foot ------------------------------------------------------------------------------------------------------------
def conning(out):
    B = P('Conning_Tower'); out.append(B); B.crease = 28
    U = lambda w, zf, za, n=16: [(w*math.cos(t), (zf-w)+w*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]+[(-w, za), (w, za)]
    f = lambda q, y: [(x, y, z) for x, z in q]
    B.loft([f(U(2.95, -11.75, -18.1), on(0, -12)-.1), f(U(2.95, -11.75, -18.1), 11.55), f(U(3.15, -11.6, -18.1), 11.85), f(U(4.1, -11.0, -18.0), 12.35), f(U(4.35, -10.8, -18.0), 12.62)], 'grey', caps=False); B.prism(U(4.33, -10.82, -18.0), 12.56, 12.62, 'deck', bottom=False)
    q = [(x, z) for x, z in U(4.35, -10.8, -16.2, 28)]; q = [q[-1]]+q[:-1]; plate_(B, q, 12.5, 13.9, th=.08); B.tube(at_(q, 13.9), .06, 7, 'grey')
    e = U(2.55, -12.25, -18.1, 24); g = lambda k, d, y: [(x*k, y, z-d if z > -17 else z) for x, z in e]; B.loft([g(1, 0, 12.6), g(1, 0, 14.95), g(.97, .05, 15.15), g(.9, .2, 15.27)], 'grey'); B.tube([(x*1.004, 13.9, z+.01) for x, z in e[:-2]], .025, 5, 'grey'); [B.cyl(.07, .16, x, 15.33, z, 'y', 10, .02, 'grey') for x, z in ((1.9, -14.2), (-1.9, -14.2), (1.0, -13.1), (-1.0, -13.1), (2.0, -16.4), (-2.0, -16.4))]
    for s in S_: B.rungs(s*2.55, 12.8, 15.0, -16.8, 'x+' if s > 0 else 'x-', .4, .3, .1)
    # the hood on it: a riveted foot, a fat cone with a flat slanted forward and three hooded slits in that, a flat cap
    z = -15.9; B.lathe([(1.5, 15.2), (1.5, 15.55), (1.42, 15.6), (1.66, 15.72), (1.66, 15.84)], 0, 0, z, 'y', 48, 'grey'); [B.cyl(.045, .05, 1.67*math.sin(a), 15.78, z+1.67*math.cos(a), 'y', 8, .01, 'grey') for a in [2*pi*i/24 for i in range(24)]]
    n = 48; R = lambda r, v, c: [(r*math.sin(t), v, z+min(r*math.cos(t), c)) for t in [2*pi*i/n for i in range(n)]]; B.loft([R(1.62, 15.82, 9), R(1.56, 16.1, 1.5), R(1.34, 16.7, 1.08), R(1.05, 17.25, .62), R(.9, 17.42, .5), R(.78, 17.47, .42)], 'grey')
    for x in (-.55, 0, .55): a, b = Vector((x, 16.25, z+1.42)), Vector((x*.9, 16.95, z+.9)); B.beam(tuple(a), tuple(b), .2, .05, 'black'); [B.beam(tuple(a+Vector((q_, .02, .03))), tuple(b+Vector((q_, .02, .03))), .05, .1, 'grey') for q_ in (-.13, .13)]


# ---- her shelter deck: its walls, the gun bays, the house before her funnel -----------------------------------------------------------------------------------
W1 = [(3.2, -12.9), (4.5, -16.0), (5.6, -19.3), (6.55, -22.4)]                                   # her wall out from the conning tower's drum
W2 = [(6.55, -22.4), (10.2, -28.4), (10.2, -48.3), (9.6, -49.6), (7.6, -51.6), (7.25, -58.6), (6.3, -63.4), (5.35, -66.0), (5.2, -82.2), (4.2, -83.2)]
SC = [(4.3, -15.6), (4.75, -16.4), (5.75, -19.4), (6.6, -22.4), (6.75, -25.6), (6.1, -28.1), (4.5, -29.3)]   # the breast-high screen over it, rolled inboard before the gun
def shelter(out):
    A = P('Shelter_Deck'); out.append(A); A.crease = 28; o = mir(W1+W2[1:]); A.prism(o, lambda x, z: on(x, z)-.08, SD-.08, 'grey', bottom=False, top=False); deck_(A, o, SD, .1, 'wood')
    for s in S_:
        q = sidep(fil(SC, {2: 1.0, 3: 1.2, 4: 1.2, 5: .9}), s); A.wall(q, lambda x, z: SD-.1, lambda x, z: 13.0-.35*min(1, max(0, (-20-z)/9)), .07); A.tube([(x, 13.0-.35*min(1, max(0, (-20-z)/9)), z) for x, z in q], .045, 6, 'grey')
        # the forward gun's bay: a low wall along her side, a folded screen abaft it
        q = sidep([(6.6, -22.45), (10.2, -28.4), (10.2, -34.4)], s); plate_(A, q, SD-.1, 11.55); A.tube(at_(q, 11.55), .045, 6, 'grey')
        q = [(s*10.2, -34.4), (s*9.3, -35.5), (s*8.4, -35.3), (s*7.5, -36.2)]; A.wall(q, lambda x, z: SD-.05, lambda x, z: 11.55+1.1*min(1, max(0, (10.2-abs(x))/.9)), .07); A.tube([(x, 11.55+1.1*min(1, max(0, (10.2-abs(x))/.9)), z) for x, z in q], .035, 6, 'grey')
        # the after gun's
        q = sidep(fil([(8.0, -41.9), (10.2, -43.5), (10.2, -48.3), (9.6, -49.6), (6.5, -50.8)], {1: .5, 2: .7, 3: .5}), s); plate_(A, q, SD-.1, 11.75); A.tube(at_(q, 11.75), .045, 6, 'grey'); A.wall([(s*6.5, -50.8), (s*5.2, -49.6), (s*3.8, -48.6)], lambda x, z: SD, lambda x, z: 12.9, .07)
        # rafts on her walls, rolls of canvas along her screens, net floats by them, scuttles, a ladder
        for t, y in ((.27, 9.95), (.72, 9.9)): raft_(A, face_at(s, (6.55, -22.4), (10.2, -28.4), t, y+.35), 2.6, 1.35)
        raft_(A, T(s*10.2, 10.45, -30.3) @ RY(s*pi/2), 2.7, 1.35)
        for z in (-33.4, -44.6, -46.5): raft_(A, T(s*10.2, 10.35, z) @ RY(s*pi/2), 1.35, 2.6)
        for a, b, t, y in ((SC[0], SC[2], .05, 12.9), (SC[2], SC[3], .1, 12.55), (SC[3], SC[4], .2, 12.35)): roll_(A, face_at(s, a, b, t+.3, y-.35, .05), 2.2)
        roll_(A, T(s*10.24, 10.1, -39.6) @ RY(s*pi/2), 2.3)
        for z in (-31.2, -41.3): net_(A, s*10.85, on(10.8, z), z)
        for z in (-36.4, -42.4, -47.6): hole(A, T(s*10.2, 9.35, z) @ RY(s*pi/2), .17)
        for a, b, ts, y in ((W1[1], W1[3], (.2, .62), 9.5), (W1[1], W1[3], (.35, .85), 11.3), (W2[4], W2[5], (.2, .6), 9.3), (W2[7], W2[8], (.12, .5, .8), 9.4)): [hole(A, face_at(s, a, b, t, y), .18) for t in ts]
        A.door(s*5.2, on(5.2, -74)+.1, -75.2, 'x+' if s > 0 else 'x-', .7, 1.6)
        A.stairs((s*11.9, on(11.5, -37.5), -37.55), (s*10.2, SD, -37.55), .75); rail_(A, [(s*10.1, -34.6), (s*10.1, -37.0)], SD, every=1.2); rail_(A, [(s*10.1, -38.1), (s*10.1, -41.9), (s*8.1, -41.9)], SD, every=1.3); rail_(A, [(s*7.5, -51.8), (s*7.15, -58.6), (s*6.2, -63.4), (s*5.25, -66.0), (s*5.1, -69.6)], SD, every=1.5); rail_(A, [(s*5.1, -79.9), (s*5.1, -82.1), (s*4.1, -83.1), (0, -83.1)], SD, every=1.4)
        # a light gun's round tub between the bays, another stood out over her wall by the conning tower
        q = ring_(s*8.75, -40.0, 1.5); plate_(A, q, SD-.02, 11.6); A.tube(at_(q, 11.6), .04, 6, 'grey')
        q = ring_(s*4.3, -18.6, 1.15, 28); A.lathe([(.5, 11.3), (.95, 11.7), (1.15, 12.2), (1.15, 12.26), (0, 12.26)], s*4.3, 0, -18.6, 'y', 32, 'grey'); A.lathe([(.5, SD), (.5, 11.35)], s*4.3, 0, -18.6, 'y', 22, 'grey'); plate_(A, q, 12.2, 13.4); A.tube(at_(q, 13.4), .045, 6, 'grey')
        # lockers in the bays, three drums abreast on her deck's edge
        bigbox(A, s*7.75, SD, -26.3, 1.5, 1.95, 1.9, s*.0); [box_(A, s*x, SD, z, w, h, l) for x, z, w, h, l in ((7.0, -33.6, .9, 1.0, .9), (6.0, -32.4, .7, .8, 1.2), (7.2, -48.6, 1.0, .9, .8), (6.9, -43.6, .8, .9, 1.0))]; vent_(A, s*7.9, SD, -49.5, .3, .8); vent_(A, s*5.3, SD, -52.2, .36, .9)
        for z in (-37.4, -38.9): A.push(T(s*6.6, SD+.55, z)); A.cyl(.42, 1.2, 0, 0, 0, 'z', 22, .06, 'grey'); [A.box(.9, .5, .1, 0, -.3, e, .02, 'grey') for e in (-.4, .4)]; A.pop()
        for z in (-34.6, -42.0): A.push(T(s*11.3, on(11.2, z)+.5, z)); A.cyl(.42, 1.4, 0, 0, 0, 'z', 22, .1, 'grey'); [A.box(.9, .5, .1, 0, -.28, e, .02, 'grey') for e in (-.45, .45)]; A.pop()
        for z, k in ((-35.9, 0),): A.push(T(s*11.2, on(11.2, z)+.5, z)); A.cyl(.42, 1.1, 0, 0, 0, 'z', 22, .1, 'grey'); [A.box(.9, .5, .1, 0, -.28, e, .02, 'grey') for e in (-.35, .35)]; A.pop()
        A.push(T(s*10.24, 8.95, -45.4)); [A.cyl(.1, 2.6, s*.12, .24*i, 0, 'z', 12, .02, 'dark') for i in range(4)]; [A.box(.14, 1.0, .1, s*.04, .36, e, .02, 'grey') for e in (-.9, .9)]; A.pop()
    # the house between the tower and her funnel; the trunk that stands on it abaft the tower, on legs over stacked floats
    H_ = [(5.0, -28.0), (5.7, -34.4), (5.7, -40.2), (3.0, -43.6)]; o = mir(H_); A.prism(o, SD-.02, HD-.08, 'grey', bottom=False, top=False); deck_(A, o, HD, .09, 'wood'); [rail_(A, sidep([(5.0, -31.0), (5.62, -34.4), (5.62, -36.0)], s), HD, every=1.2) for s in S_]; [rail_(A, sidep([(5.62, -36.9), (5.62, -39.6)], s), HD, every=1.3) for s in S_]
    for s in S_: A.door(s*5.7, SD+.1, -38.6, 'x+' if s > 0 else 'x-', .7, 1.5) if False else None; A.rungs(s*5.7, SD+.2, HD, -36.45, 'x+' if s > 0 else 'x-', .45, .32, .12); hole(A, T(s*5.66, 11.5, -33.4) @ RY(s*1.47), .17)
    tr = lambda w, zf, za, y, c=.45: [(x, y, z) for x, z in [(w, za), (w, zf-c), (w-c*.3, zf-c*.3), (w-c, zf), (-w+c, zf), (-w+c*.3, zf-c*.3), (-w, zf-c), (-w, za)]]; A.loft([tr(1.75, -32.3, -36.1, 13.95), tr(1.75, -32.3, -36.1, 16.95), tr(1.75, -32.3, -36.0, 17.1), tr(1.62, -32.9, -35.75, 17.35), tr(1.55, -33.0, -35.5, 19.45), tr(1.35, -33.2, -35.3, 19.7)], 'grey')
    for x in (-1.5, 1.5):
        for z in (-32.7, -35.8): A.beam((x, HD, z), (x, 14.0, z), .14, .14, 'grey')
        A.beam((x, HD, -32.7), (x, 13.95, -34.2), .08, .08, 'grey'); A.beam((x, HD, -35.8), (x, 13.95, -34.2), .08, .08, 'grey')
    [A.box(2.5, .2, 1.1, 0, HD+.16+.28*i, z, .03, 'wood') for z in (-33.5, -35.0) for i in range(3)]; [A.cube(.1, .9, 1.14, x, HD+.5, z, 'grey') for x in (-.9, .9) for z in (-33.5, -35.0)]
    bigbox(A, 2.75, HD, -38.4, 1.45, 1.6, 3.3, 0); bigbox(A, -2.75, HD, -38.4, 1.45, 1.6, 3.3, 0)
    A.lathe([(1.5, HD-.02), (1.5, 15.4), (1.38, 15.8), (1.1, 15.98), (0, 16.02)], 0, 0, -42.3, 'y', 44, 'grey'); A.rungs(0, HD+.2, 15.3, -40.8, 'z+', .42, .32, .12)
    for s in S_: box_(A, s*4.3, HD, -30.5, .7, 1.0, 1.2); hosereel_(A, s*.9, HD, -39.9)
    A.rungs(0, SD+.1, 12.6, -12.0, 'z+', .42, .33, .12) if False else None
def ring_(x, z, r, n=40): return [(x+r*math.sin(2*pi*i/n), z+r*math.cos(2*pi*i/n)) for i in range(n+1)]
def bigbox(p, x, y, z, w, h, l, yw):
    "a steel ready-use locker as long as a man or two: its lid pitched, a dark gap under it"
    with p.at(T(x, y, z) @ RY(yw)):
        p.box(w, h*.72, l, 0, h*.36, 0, .05, 'grey'); p.box(w-.1, .12, l-.1, 0, h*.74, 0, .01, 'dark'); o = lambda k, v: [(-w/2-.04+k, v, -l/2-.05+k*.6), (w/2+.04-k, v, -l/2-.05+k*.6), (w/2+.04-k, v, l/2+.05-k*.6), (-w/2-.04+k, v, l/2+.05-k*.6)]; p.loft([o(0, h*.78)[::-1], o(0, h*.86)[::-1], o(.3, h)[::-1]], 'grey')
def net_(p, x, y, z):
    "a float net rolled in its basket"
    p.lathe([(.42, .1), (.5, .2), (.52, .9), (.5, 1.65), (.38, 1.82), (0, 1.86)], x, y, z, 'y', 26, 'rope' if False else 'canvas'); [p.ring(.53, .02, x, y+.25+.2*i, z, 'y', 24, 4, 'wood') for i in range(7)]; [p.tube([(x+.52*math.cos(a), y+.2, z+.52*math.sin(a)), (x+.52*math.cos(a+.5), y+1.65, z+.52*math.sin(a+.5))], .012, 3, 'wood') for a in [2*pi*i/12 for i in range(12)]]; p.tube([(x-.14, y+1.84, z), (x-.05, y+2.1, z), (x+.05, y+2.1, z), (x+.14, y+1.84, z)], .03, 5, 'rope' if False else 'canvas')
def hosereel_(p, x, y, z): p.cyl(.3, .5, x, y+.55, z, 'x', 20, .03, 'dark'); [p.lathe([(0, -.02), (.4, -.02), (.4, .02), (0, .02)], x+e, y+.55, z, 'x', 22, 'grey') for e in (-.28, .28)]; [p.beam((x+e, y, z+q), (x+e, y+.55, z), .05, .05, 'grey') for e in (-.34, .34) for q in (-.3, .3)]


# ---- her funnel, the tubs either hand of it -------------------------------------------------------------------------------------------------------------------
def funnels(out):
    B = P('Funnel'); out.append(B); B.crease = 30; O = lambda d, v: [(x, v, z) for x, z in capsule_(1.95+d, 3.15+d, 3.15+d, FZ, 22)]; n = len(O(0, 0))
    B.loft([O(.3, SD-.02), O(.3, 13.2), O(.02, 13.45)], 'grey', caps=False); B.loft([O(0, 13.3), O(0, FT1-.85), O(.05, FT1-.8), O(.05, FT1-.5)], 'grey', caps=False)
    for v, d in ((FT1-.42, .2), (FT1-.12, .18)): B.tube(O(d-.06, v), .17, 10, 'dark', closed=True)                 # the rolled lip of her cap
    B.loft([O(.06, FT1-.5), O(.06, FT1), O(-.14, FT1), O(-.14, FT1-.6), O(-.16, FT1-3.0)], 'dark', caps=False); B.add(O(-.15, FT1-2.9), [tuple(range(n))[::-1]], 'black')
    for e in (-1.3, 0, 1.3): B.box(.1, 2.3, 5.4 if e == 0 else 4.0, e*.9, FT1-1.75, FZ, .01, 'dark') if e else None
    for z in (-1.7, 0, 1.7): B.box(3.3, 2.3, .1, 0, FT1-1.75, FZ+z, .01, 'dark')
    for z in (-2.2, -1.1, 0, 1.1, 2.2): w = 1.95 if abs(z) < 1.2 else 1.6; B.tube([(w*math.cos(t), FT1+.06+.42*math.sin(t), FZ+z) for t in [pi*i/12 for i in range(13)]], .035, 6, 'dark')
    B.tube(O(-.02, FT1+.28), .03, 5, 'dark', closed=True); [B.rod(O(0, FT1)[i], O(-.02, FT1+.28)[i], .025, 5, 'dark') for i in range(0, n, 4)]
    for v in (22.9, 18.0, 15.6): B.tube(O(.01, v), .022, 5, 'grey', closed=True)
    [B.cyl(.06, .1, q[0], 23.0, q[2], 'y', 8, .01, 'grey') for q in O(.05, 0)[::5]]
    for s in S_:
        B.rungs(s*1.95, 13.6, FT1-.7, FZ+.6, 'x+' if s > 0 else 'x-', .42, .33, .13)
        for x, z, h in ((1.45, -50.6, 22.7), (.75, -50.75, 21.7), (1.5, -43.35, 21.2), (2.28, -46.0, 20.4)): x *= s; B.tube([(x, SD+.1, z), (x, h, z)], .12, 12, 'grey'); B.lathe([(.12, 0), (.2, .1), (.2, .42), (.15, .46), (0, .46)], x, h-.02, z, 'y', 16, 'grey'); [B.cube(.34, .07, .2, x*.97, v, z+(.1 if z < FZ else -.1), 'grey') for v in (14, 17, 20)]
        # the platform either hand for a great lamp: an oval of plate, a bowed screen, knees under it
        q = fil([(1.4, -46.2), (3.1, -46.5), (4.55, -47.6), (4.6, -49.4), (3.2, -50.9), (1.1, -51.1)], {1: .7, 2: .9, 3: .9, 4: .8}); o = sidep(q, s); B.prism(o+[(s*.9, -50.0), (s*1.3, -46.6)], 18.1, 18.2, 'deck'); plate_(B, o, 17.75, 19.0); B.tube(at_(o, 19.0), .05, 6, 'grey'); B.add([(s*x, 17.76, z) for x, z in q]+[(s*1.3, 17.76, -50.0), (s*1.6, 17.76, -46.8)], [tuple(range(len(q)+2))], 'grey')
        for z, x in ((-47.3, 4.2), (-48.6, 4.5), (-50.0, 3.7)): solid(B, [(s*1.8, 17.75, z), (s*x, 17.75, z), (s*1.8, 16.1, z), (s*1.8, 17.75, z+.07), (s*x, 17.75, z+.07), (s*1.8, 16.1, z+.07)], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 5, 3)])
        B.rod((s*3.1, SD, -50.2), (s*3.1, 17.8, -50.2), .07, 9, 'grey'); B.rod((s*2.5, SD, -50.6), (s*2.5, 17.8, -50.6), .05, 8, 'grey')
        bigbox(B, s*3.3, SD, -46.6, 1.2, 2.2, 2.6, 0); solid(B, [(s*2.1, 12.4, -45.0), (s*4.2, 12.9, -45.0), (s*4.2, 12.9, -47.9), (s*2.1, 12.4, -47.9), (s*2.1, 12.47, -45.0), (s*4.2, 12.97, -45.0), (s*4.2, 12.97, -47.9), (s*2.1, 12.47, -47.9)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
        hole(B, T(s*1.95, 22.1, -47.6) @ RY(s*pi/2), .17)
    o = [(1.2, -43.7), (1.2, -42.4), (-1.2, -42.4), (-1.2, -43.7)]; deck_(B, o, 20.6, .08); rail_(B, [(1.15, -43.7), (1.15, -42.45), (-1.15, -42.45), (-1.15, -43.7)], 20.6, every=.8); [B.tube([(s*1.1, 20.55, -42.5), (s*1.0, 19.5, -43.85)], .04, 6, 'grey') for s in S_]; B.lathe([(.08, 0), (.1, .4), (.26, .85), (.2, .85), (.04, .4)], 0, 21.6, -43.6, 'z', 18, 'brass'); B.rod((0, 20.6, -43.4), (0, 21.6, -43.4), .06, 8, 'grey')
    tubs(out)
TUB = (4.7, -42.5, 14.0)
def tubs(out):
    B = P('Pom_Pom_Tubs'); out.append(B); B.crease = 28; x0, z0, y0 = TUB
    for s in S_:
        x = s*x0; B.lathe([(1.5, SD-.02), (1.5, 12.35), (1.62, 12.6), (2.3, 13.1), (2.95, 13.75), (3.2, 14.4), (3.25, 15.0), (3.17, 15.0), (3.1, 14.4), (2.95, y0), (0, y0)], x, 0, z0, 'y', 64, 'grey'); B.lathe([(3.0, y0+.02), (2.1, y0+.03), (0, y0+.03)], x, 0, z0, 'y', 56, 'wood')
        # its rim is a fat roll of padding, lashed every metre
        q = [(x+3.22*math.sin(t), 15.02, z0+3.22*math.cos(t)) for t in [2*pi*i/60 for i in range(60)]]; B.tube(q, .17, 10, 'grey', closed=True); [B.push(T(x, 15.02, z0) @ RY(2*pi*i/20)) or B.ring(.185, .02, 0, 0, 3.22, 'x', 14, 4, 'dark') or B.pop() for i in ()]
        for i in range(20): B.push(T(x, 15.02, z0) @ RY(2*pi*i/20)); B.ring(.18, .018, 0, 0, 3.22, 'x', 12, 4, 'dark'); B.pop()
        for a in (1.2, 2.2, 3.1): B.push(T(x, 0, z0) @ RY(s*a)); B.box(.5, .8, .35, 0, 11.3, 1.6, .05, 'grey'); B.pop()
        # abaft her mainmast: a boat-bowed tub to either hand, its plate carried up at the bow, open at its after end to the platform there
        q = fil([(1.7, -71.4), (3.2, -70.2), (5.4, -70.8), (6.6, -72.7), (6.6, -75.0), (6.0, -76.6), (5.2, -77.5)], {1: .9, 2: 1.2, 3: 1.2, 4: 1.0, 5: .6}); o = sidep(q, s); c = (4.1, -74.0)
        L = lambda k, y: [(s*lerp(c[0], x_, k), y, lerp(c[1], z_, k)) for x_, z_ in q+[(3.4, -77.6), (1.7, -77.4)]]; B.loft([L(.62, 11.2), L(.8, 11.5), L(.94, 11.95), L(1.0, 12.5)], 'grey', caps=True); deck_(B, [(s*x_, z_) for x_, z_ in q+[(3.4, -77.6), (1.7, -77.4)]], 12.52, .05, 'wood'); B.lathe([(1.5, SD-.02), (1.5, 11.3)], s*4.2, 0, -74.0, 'y', 40, 'grey')
        top = lambda x_, z_: 13.35+.35*min(1, max(0, (-71.5-z_)*-1/1.2)); B.wall(o, lambda *_: 12.4, top, .07); B.tube([(a, top(a, b), b) for a, b in o], .05, 6, 'grey'); B.wall([(s*1.7, -71.4), (s*1.7, -73.4)], lambda *_: 12.4, lambda *_: 13.6, .07)


# ---- her boats --------------------------------------------------------------------------------------------------------------------------------------------------
def shallop(p, x, y, z, L_, W_, H_, yaw=0.0, kind='cutter'):
    "a boat of hers: grey strakes, a red-brown wale and thwarts; 'launch' has her white cuddies, 'canvas' is covered over hoops"
    n, m = 26, 8
    def at(t, u): k = max(0, t); j = max(0, -t); return W_/2*(1-.98*k**2.4)*(1-(.3 if kind != 'cutter' else .97)*j**(3 if kind != 'cutter' else 2.6))*(math.sin(pi/2*min(1, 1.08*u))**.6 if u else .04), lerp(.45*k**4*H_+(.3*j**4*H_ if kind == 'cutter' else 0), H_*(1+.24*k*k+(.16*j*j if kind == 'cutter' else .03*j)), u), t*L_/2-.05*L_*(1-u)*k**3
    with p.at(T(x, y, z) @ RY(yaw)):
        R = [[at(-1+2*i/n, j/m) for j in range(m+1)] for i in range(n+1)]; w = m+1; V = [q for r in R for q in r]
        for s in S_:
            v_, fs = [], []                                                                              # her planking's two skins, joined along the gunwale
            for e in S_: o_ = len(v_); v_ += [(s*(a-(.05 if e < 0 else 0)*(a > .1)), b+(.05 if e < 0 else 0), c) for a, b, c in V]; fs += [tuple(o_+t for t in ((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if s*e > 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1))) for i in range(n) for j in range(m)]
            o_ = len(V); fs += [((i*w+m, o_+i*w+m, o_+(i+1)*w+m, (i+1)*w+m) if s > 0 else (i*w+m, (i+1)*w+m, o_+(i+1)*w+m, o_+i*w+m)) for i in range(n)]; p.add(v_, fs, 'grey')
            p.tube([(s*r[-1][0], r[-1][1], r[-1][2]) for r in R], .07, 7, 'lino'); p.tube([(s*(r[-3][0]+.01), r[-3][1], r[-3][2]) for r in R], .025, 5, 'grey')
        if kind != 'cutter': p.add(list(R[0])+[(-a, b, c) for a, b, c in R[0]], [(j, j+1, w+j+1, w+j) for j in range(m)], 'grey')
        hw = lambda t, u=1: at(t, u)[0]; hh = lambda t: at(t, 1)[1]
        if kind == 'cutter':
            p.add([(s*hw(t, .55)*.96, H_*.42, t*L_/2) for t in [lerp(-.9, .88, i/20) for i in range(21)] for s in S_], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(20)], 'lino')
            for t in (-.62, -.38, -.14, .1, .34, .56): p.box(2*hw(t)*.97, .05, .26, 0, H_*.78, t*L_/2, .01, 'wood')
            for s in S_: p.tube([(s*hw(t)*.72, H_*.5, t*L_/2) for t in [lerp(-.55, .5, i/10) for i in range(11)]], .05, 6, 'lino'); [p.cyl(.03, .2, s*hw(t)*.99, hh(t)+.08, t*L_/2, 'y', 8, .0, 'grey') for t in (-.5, -.26, -.02, .22, .45)]
        else:
            p.add([(s*hw(t)*.97, hh(t)-.06, t*L_/2) for t in [lerp(-1, .985, i/24) for i in range(25)] for s in S_], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(24)], 'white' if kind == 'launch' else 'wood')
            if kind == 'canvas':
                for a, b, h in ((-.72, -.3, .85), (-.24, .3, .95), (.36, .62, .6)):
                    k = 7; rows = []
                    for i in range(k+1): t = lerp(a, b, i/k); f = h*(.55+.45*math.sin(pi*i/k))*(1+.05*math.sin(9.0*i)); q = hw(t)*.93; rows.append([(q*math.cos(g), hh(t)+f*math.sin(g)**.8, t*L_/2) for g in [pi*j/10 for j in range(11)]])
                    p.loft(rows, 'canvas')
                p.ring(.3, .08, 0, hh(.75)+.1, .76*L_/2, 'y', 18, 7, 'white')
            else:
                def cud(a, b, h, k=.74, sl=.16):
                    o = lambda q, y, d: [(hw(a)*q, y, a*L_/2+d*.2), (hw((a+b)/2)*q*1.0, y, (a+b)/4*L_), (hw(b)*q, y, b*L_/2-d), (-hw(b)*q, y, b*L_/2-d), (-hw((a+b)/2)*q, y, (a+b)/4*L_), (-hw(a)*q, y, a*L_/2+d*.2)]; y = hh(a)-.08; p.loft([o(k, y, 0), o(k*.94, y+h*.84, sl*L_*.3), o(k*.84, y+h, sl*L_*.42)], 'white'); return y
                for a, b, h in ((-.8, -.3, .85), (-.24, .42, 1.0), (.36, .74, .55)):
                    y = cud(a, b, h); c = (a+b)/2
                    for s in S_:
                        for e in (-.28, .0, .28): t = c+e*(b-a); xx = lerp(hw(t)*.74, hw(t)*.7, .5); p.box(.05, .26 if h > .8 else .16, .55, s*(hw(c)*.725), y+h*.52, t*L_/2, .01, 'glass')
                f = .36*L_/2; [p.box(.34, .34, .05, e, H_*1.02+.72, f-.62, .01, 'glass') for e in (-.5, 0, .5)]; p.box(2.0, .9, .5, 0, H_+1.0, .12*L_/2, .06, 'white'); [p.box(.5, .12, .8, e, H_+1.02, -.55*L_/2, .04, 'wood') for e in (-.4, .4)]
                for s in S_: p.tube([(s*hw(t)*.93, hh(t)+.45, t*L_/2) for t in [lerp(-.95, -.8, i/3) for i in range(4)]], .02, 5, 'brass'); p.tube([(s*hw(t)*.9, hh(t)+.3, t*L_/2) for t in [lerp(.62, .93, i/6) for i in range(7)]], .02, 5, 'brass')
                p.rod((0, H_+1.3, -.25*L_/2), (0, H_+2.9, -.27*L_/2), .035, 6, 'wood')
def chocks(p, x, z, yaw, L_, W_, y0, y1, H_):
    with p.at(T(x, 0, z) @ RY(yaw)):
        for e in (-.3, .28): p.box(W_*.9, .22, .2, 0, y1-.06, e*L_, .02, 'grey'); [p.beam((q*W_*.36, y0, e*L_), (q*W_*.42, y1, e*L_), .12, .14, 'grey') for q in S_]; [p.beam((q*W_*.44, y1-.1, e*L_), (q*W_*.53, y1+H_*.55, e*L_), .09, .13, 'grey') for q in S_]
def boats(out):
    B = P('Boats'); out.append(B); B.crease = 32
    for x, z, l, w, h, yw, kd, lift in ((.05, -59.6, 15.0, 3.2, 1.35, .0, 'launch', .45), (3.65, -55.5, 9.8, 2.4, 1.1, .05, 'canvas', .5), (6.2, -57.0, 10.0, 2.3, 1.0, .12, 'cutter', .5), (3.5, -64.3, 5.0, 1.7, .7, -.38, 'cutter', .3), (-3.75, -55.9, 9.8, 2.5, 1.1, -.05, 'launch', .5), (-6.2, -57.0, 10.0, 2.3, 1.0, -.12, 'cutter', .5)): shallop(B, x, SD+lift, z, l, w, h, yw, kd); chocks(B, x, z, yw, l, w, SD, SD+lift, h)
    # a whaler turned in on her deck to port, by the crane
    a, b = (6.1, -14.4), (9.6, -24.4); x, z = (a[0]+b[0])/2, (a[1]+b[1])/2; y = on(x, z); yw = math.atan2(a[0]-b[0], a[1]-b[1]); shallop(B, x, y+.42, z, 10.2, 2.2, .95, yw, 'cutter'); chocks(B, x, z, yw, 10.2, 2.2, y, y+.42, .95)
    shallop(B, -x, y+.42, z, 10.2, 2.2, .95, -yw, 'cutter'); chocks(B, -x, z, -yw, 10.2, 2.2, y, y+.42, .95)
    for s in S_: [vent_(B, s*x_, SD, z_, .3, .8) for x_, z_ in ((4.9, -62.2), (1.9, -52.2), (2.4, -66.6))]; B.lathe([(.34, 0), (.34, .5), (.5, .6), (.5, 1.1), (0, 1.15)], s*5.0, SD, -65.0, 'y', 22, 'grey')


# ---- her mainmast: black below, white-banded, a star of plate under the lantern, her topmast ------------------------------------------------------------------
def mainmast(out):
    M = P('Mainmast'); out.append(M); M.crease = 28; zf = -68.9; BL = 'dark'
    legs = [((0, SD, zf), (0, MST-.4, zf), .46)]+[((s*2.7, SD, -73.4), (s*.25, 28.6, -69.9), .36) for s in S_]
    for a, b, rr in legs:
        a, b = Vector(a), Vector(b); cut = lambda y: a+(b-a)*((y-a.y)/(b.y-a.y))
        for y0, y1, mt in ((SD, 23.1, BL), (23.1, 24.4, 'white'), (24.4, b.y, BL)): M.tube([tuple(cut(y0)), tuple(cut(y1))], rr, 24, mt)
        M.lathe([(rr+.3, 0), (rr+.3, .1), (rr+.05, .3)], a.x, SD, a.z, 'y', 24, 'grey')
    M.box(1.1, 2.5, 1.7, 0, 27.1, -69.35, .25, BL)                                            # the housing that ties the three
    for v in (17.0, 21.0, 25.0): M.ring(.49, .035, 0, v, zf, 'y', 26, 5, BL)
    M.rungs(.46, SD+.3, 30.4, zf+.1, 'x+', .4, .33, .12)
    # lead blocks up her face for the derrick's purchases, and the purchases
    for y, l in ((26.6, 1), (24.9, 1), (22.6, 1)): M.cyl(.3, .34, 0, y, zf+.95, 'x', 18, .04, BL); M.beam((0, y, zf+.3), (0, y, zf+.95), .2, .2, BL)
    # two round tubs for light guns forward of her legs, the big drum abaft the mast with a great lamp either hand of it
    for s in S_:
        x, z, v = s*2.45, -68.6, 20.35; M.lathe([(1.0, v-.55), (1.4, v-.2), (1.5, v), (1.5, v+1.15), (1.43, v+1.15), (1.43, v), (0, v)], x, 0, z, 'y', 40, BL); M.ring(1.47, .05, x, v+1.15, z, 'y', 38, 6, 'grey'); M.lathe([(1.42, v+.01), (0, v+.02)], x, 0, z, 'y', 32, 'wood'); M.beam((0, v-.3, zf), (x, v-.3, z), .5, .22, BL); M.beam((s*.3, v-2.2, zf), (x*.9, v-.5, z), .1, .14, BL)
        x, z, v = s*2.75, -72.2, 18.35; M.lathe([(1.2, v-.45), (1.62, v-.1), (1.66, v), (1.66, v+1.0), (1.59, v+1.0), (1.59, v), (0, v)], x, 0, z, 'y', 44, BL); M.ring(1.63, .05, x, v+1.0, z, 'y', 40, 6, 'grey'); M.lathe([(1.58, v+.01), (0, v+.02)], x, 0, z, 'y', 32, 'deck'); M.beam((0, v-.25, -71.7), (x, v-.25, z), .5, .22, BL)
        lamp_(M, s*1.15, 15.6, -69.0, s*1.4, .42); M.beam((0, 15.7, zf), (s*1.15, 15.7, -69.0), .25, .2, BL)
    M.lathe([(1.15, SD), (1.15, 15.7), (1.5, 15.95), (1.55, 16.1), (1.55, 19.1), (1.6, 19.12), (1.6, 19.25), (0, 19.3)], 0, 0, -71.6, 'y', 44, BL)
    # square trunks at its foot, their tops folded over
    for s in S_:
        for x, z, w, l, y in ((2.7, -69.8, 1.2, 2.6, 14.7), (1.45, -67.3, 1.15, 1.7, 14.7)): M.prism(sidep([(x-w/2, z-l/2), (x+w/2, z-l/2), (x+w/2, z+l/2), (x-w/2, z+l/2)][::s], s), SD-.02, y, 'grey', bottom=False); solid(M, [(s*(x+w/2), y, z-l/2), (s*(x+w/2), y, z+l/2), (s*(x+w/2), y+.55, z-l/2+.15), (s*(x+w/2), y+.35, z+l/2-.3), (s*(x+w/2-.07), y, z-l/2), (s*(x+w/2-.07), y, z+l/2), (s*(x+w/2-.07), y+.55, z-l/2+.15), (s*(x+w/2-.07), y+.35, z+l/2-.3)], [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]); [M.box(.04, .9, .8, s*(x+w/2+.01), SD+1.1, z, .01, 'dark') for _ in (0,) if l > 2]
        vent_(M, s*3.9, SD, -68.3, .34, .9)
    # the star: three long points of plate, thin at their ends, a walk round the lantern on it
    st = [(0, -73.6), (1.1, -71.0), (7.6, -70.4), (1.9, -69.2), (6.2, -67.9), (1.5, -66.6), (0, -65.6)]; st = [(x, z) for x, z in st]; k = mir(st[1:-1]); k = [(0, -73.6)]+st[1:-1]+[(0, -65.6)]+[(-x, z) for x, z in st[1:-1][::-1]]; M.prism(k, MST-.42, MST-.34, BL); M.loft([[(x*.16, MST-1.5, -69.3+(z+69.3)*.3) for x, z in k], [(x*.97, MST-.42, z) for x, z in k]], BL, caps=False)
    o = [(1.9, -72.4), (1.9, -66.4), (1.3, -65.9), (-1.3, -65.9), (-1.9, -66.4), (-1.9, -72.4)]; deck_(M, o, MST-.2, .14); rail_(M, o, MST-.2, every=1.1, closed=True)
    M.lathe([(1.25, MST-.2), (1.25, 32.5), (1.85, 32.6), (1.85, 32.7), (1.3, 32.72), (1.3, 32.8), (1.05, 32.82), (1.05, 34.75), (1.42, 34.78), (1.42, 34.95), (.3, 35.05), (0, 35.05)], 0, 0, -68.25, 'y', 44, 'grey')
    for i in range(14): a = 2*pi*i/14; M.beam((1.36*math.cos(a), 32.75, -68.25+1.36*math.sin(a)), (1.36*math.cos(a), 34.85, -68.25+1.36*math.sin(a)), .06, .06, 'grey')
    [M.ring(1.36, .025, 0, v, -68.25, 'y', 36, 4, 'grey') for v in (33.4, 34.1)]; [M.ring(1.84, .025, 0, v, -68.25, 'y', 36, 4, 'rail') for v in (33.2, 33.7)]; [M.rod((1.84*math.cos(a), 32.7, -68.25+1.84*math.sin(a)), (1.84*math.cos(a), 33.7, -68.25+1.84*math.sin(a)), .02, 4, 'rail') for a in [2*pi*i/12 for i in range(12)]]
    zt = -70.15; r = table([(MST, .3), (38, .25), (44, .17)]); pole(M, (0, MST-.3, zt), (0, 43.9, zt), r, 22); pole(M, (0, 42.9, zt-.3), (0, 49.9, zt-.3), lambda y: .07); [M.box(.3, .25, .7, 0, v, zt-.15, .04, 'grey') for v in (43.0, 43.7)]; ladder(M, 0, MST, 42.6, zt-.27, 'z-'); aerial_(M, zt-.3, 45.75, 49.5)
    for v, hy, rr in ((36.8, 6.1, .12), (39.95, 2.1, .09), (41.65, 4.3, .1)): yard_(M, v, zt+.38, hy, rr)
    yard_(M, 29.25, zf+.95, 7.7, .15, BL); M.beam((0, 35.75, zt), (0, 35.75, zt+1.9), .09, .09, 'grey'); M.lathe([(.09, 0), (.09, .5), (0, .55)], 0, 35.75, zt+1.9, 'y', 12, 'grey')
    M.tube([(0, 41.9, zt-.2), (0, 44.6, zt-3.4)], .07, 8, 'grey'); M.tube([(0, 29.5, zt-1.4), (0, 33.3, -74.6)], .06, 8, 'grey')
    o = mir([(.55, zt-.55), (.6, zt-1.9)]); M.loft([[(x*.4, 41.8, zt-.5+(c-zt+.5)*.3) for x, c in o], [(x, 42.5, c) for x, c in o]], 'grey'); [M.tube(at_(o, y), .022, 5, 'rail', closed=True) for y in (42.9, 43.3, 43.75)]; [M.rod((x, 42.5, c), (x, 43.75, c), .025, 5, 'rail') for x, c in mir([(.55, zt-.55), (.6, zt-1.2), (.6, zt-1.9), (.0, zt-1.9)])]
    M.beam((0, 42.05, zt), (0, 42.05, zt+1.45), .1, .1, 'grey'); [M.rod((x, 42.0, zt+1.4), (x, 43.6, zt+1.4), .035, 6, 'grey') for x in (-.2, 0, .2)]
    box_(M, 1.1, MST-.2, -71.9, .7, 1.5, .7); M.lathe([(.2, 0), (.2, 1.5), (.12, 1.7), (.12, 2.6), (0, 2.6)], -1.1, MST-.2, -71.9, 'y', 16, 'grey')
    # her derrick, hinged at the mast's foot, lying forward over the boats to her funnel's back
    a, b = Vector((0, 14.1, zf+1.25)), Vector((0, 17.35, -51.9)); u = (b-a).normalized(); L_ = (b-a).length; M.box(.8, .9, .9, 0, 13.9, zf+.8, .08, 'grey'); M.cyl(.22, 1.0, *tuple(a), 'x', 16, .02, 'grey'); M.loft([[tuple(a+u*(L_*t)+Vector((rr*math.cos(g), rr*math.sin(g), 0))) for g in [2*pi*i/18 for i in range(18)]] for t, rr in ((.02, .16), (.05, .22), (.4, .27), (.75, .23), (.98, .15), (1, .15))], 'grey'); [M.tube([tuple(a+u*(L_*t-.1)), tuple(a+u*(L_*t+.1))], .3, 16, 'grey') for t in (.06, .34, .66, .95)]
    for y in (26.6, 24.9, 22.6): [M.rod((e, y, zf+1.1), tuple(b+Vector((e, .2, -.2))), .016, 4, 'rail') for e in (-.14, .14)]
    M.rod(tuple(b), (0, 14.9, -51.9), .02, 5, 'rail'); M.box(.3, .5, .24, 0, 14.7, -51.9, .05, 'dark')
def yard_(p, y, z, h, r, mat='grey'):
    p.loft([[(x, y+rr*math.cos(t), z+rr*math.sin(t)) for t in [2*pi*i/14 for i in range(14)]] for x, rr in ((-h, r*.55), (-h*.5, r*.9), (0, r), (h*.5, r*.9), (h, r*.55))], mat); p.box(.34, .34, .5, 0, y, z-.2, .05, mat)
    for s in S_: p.tube([(s*h*t, y-.16-.1*math.sin(pi*9*t)**2, z) for t in [lerp(.12, .96, i/18) for i in range(19)]], .014, 4, 'rail'); [p.rod((s*h*t, y, z), (s*h*t, y-.18, z), .012, 4, 'rail') for t in (.12, .33, .55, .77, .96)]; p.rod((s*h*.97, y, z), (s*h*.97, y+.35, z), .05, 7, mat)


# ---- her after director, the screens on her quarterdeck, the crane -----------------------------------------------------------------------------------------------
ZA = -80.6
def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 28
    B.lathe([(1.72, SD-.02), (1.72, 12.9), (2.0, 13.15), (2.0, 13.5), (1.75, 13.75), (1.75, 14.0), (0, 14.0)], 0, 0, ZA, 'y', 52, 'grey'); dct_(B, ZA, -1, 14.02)
    for i in range(18): B.push(T(0, 0, ZA) @ RY(2*pi*i/18)); B.beam((0, SD, 1.72), (0, 12.9, 1.72), .07, .09, 'grey'); B.pop()
    o = [(1.75, -79.4), (1.75, -77.0), (-1.75, -77.0), (-1.75, -79.4)]; deck_(B, o, 12.5, .09); [B.rod((x, SD, z), (x, 12.45, z), .11, 12, 'grey') for x in (-1.5, 1.5) for z in (-79.0, -77.3)]
    B.prism([(1.45, -77.0), (1.45, -74.4), (-1.45, -74.4), (-1.45, -77.0)], SD-.02, 14.6, 'grey', bottom=False); B.box(3.1, .1, 2.8, 0, 14.62, -75.7, .03, 'grey'); [hole(B, T(s*1.45, 13.6, -75.9) @ RY(s*pi/2), .17) for s in S_]; B.door(.6, 12.55, -77.0, 'z-', .66, 1.6)
    for s in S_: box_(B, s*.9, 12.5, -78.6, .9, .9, .6) if False else None; [B.box(.12, .9, 1.0, s*x, 15.15, -75.7, .03, 'grey') for x in (.3, .8, 1.3)]; vent_(B, s*3.2, SD, -80.6, .34, .9); vent_(B, s*4.3, SD, -81.6, .3, .8); roll_(B, T(s*5.24, 10.0, -76.7) @ RY(s*pi/2), 2.3); B.wall([(s*5.2, -71.2), (s*5.2, -79.8)], lambda *_: SD-.1, lambda x, z: 11.0, .07); B.tube([(s*5.2, 11.0, -71.2), (s*5.2, 11.0, -79.8)], .04, 6, 'grey'); raft_(B, T(s*5.24, 9.6, -72.9) @ RY(s*pi/2), 2.4, 1.3)
def quarter(out):
    "the zigzag screen round her after pair of guns, the D of plate round the pom-pom on her quarterdeck, the chain about it"
    Q = P('Quarterdeck_Screens'); out.append(Q); Q.crease = 28
    half = [(2.3, -83.0), (5.0, -80.9), (6.3, -81.6), (6.5, -85.0), (5.4, -87.4), (3.9, -88.5), (2.2, -88.2), (1.0, -89.0), (0, -89.0)]; g = lambda x, z: on(x, z); tp = lambda x, z: g(x, z)+(1.45 if z > -86.5 else 1.25)
    for s in S_:
        q = sidep(half[1:], s); Q.wall(q, lambda x, z: g(x, z)-.05, tp, .07); Q.tube([(x, tp(x, z), z) for x, z in q], .045, 6, 'grey')
        for a, b in zip(q, q[1:]): [Q.beam((lerp(a[0], b[0], t), g(*a), lerp(a[1], b[1], t)), (lerp(a[0], b[0], t), g(*a)+1.1, lerp(a[1], b[1], t)), .07, .09, 'grey') for t in (.3, .75)] if math.dist(a, b) > 1.6 else None
        box_(Q, s*4.9, g(4.9, -83), -82.6, 1.0, .9, .7); box_(Q, s*1.2, g(1, -84), -84.2, .8, .9, .6)
    D_ = fil([(1.7, -95.6), (3.6, -95.9), (5.3, -97.6), (5.4, -100.2), (3.7, -102.5), (0, -103.1)], {1: .5, 2: .9, 3: 1.2, 4: 1.0})
    for s in S_:
        q = sidep(D_, s); Q.wall(q, lambda x, z: g(x, z)-.05, lambda x, z: g(x, z)+1.2, .07); Q.tube([(x, g(x, z)+1.2, z) for x, z in q], .045, 6, 'grey'); Q.cable([(s*(x+.0)*1.09, g(x, z)+.07, z-.15 if z < -101 else z) for x, z in D_[2:]], .06)
    b = g(0, -94.6); Q.box(3.6, 1.5, 1.8, 0, b+.74, -94.4, .05, 'grey'); Q.box(3.8, .08, 2.0, 0, b+1.53, -94.4, .02, 'grey'); [Q.door(e, b+.06, -93.5, 'z+', .62, 1.35) for e in (-.9, .9)]; [(Q.cyl(.21, 1.5, x, b+1.78+(.34 if k == 2 else 0), -94.4+e, 'x', 14, .05, 'canvas'), [Q.ring(.22, .022, x+c, b+1.78+(.34 if k == 2 else 0), -94.4+e, 'x', 12, 4, 'wood') for c in (-.45, .45)]) for x in (-.85, .85) for k, e in enumerate((-.25, .2, 0))]; solid(Q, [(-1.9, b+1.5, -95.35), (1.9, b+1.5, -95.35), (1.9, b, -96.3), (-1.9, b, -96.3), (-1.9, b, -95.35), (1.9, b, -95.35)], [(0, 1, 2, 3), (4, 3, 2, 5), (0, 3, 4), (1, 5, 2), (0, 4, 5, 1)]); Q.box(1.9, 1.1, .8, 0, b+.55, -91.6, .05, 'grey')
def crane(out):
    C = P('Crane'); out.append(C); C.crease = 28; x, z = 13.5, -25.0; b = on(x, z); hx, hz = 12.9, -2.9
    C.lathe([(1.5, -.1), (1.5, .14), (1.3, .25), (0, .25)], x, b, z, 'y', 40, 'grey'); d = Vector((hx-x, 0, hz-z)); yw = math.atan2(d.x, d.z); l = d.length
    with C.at(T(x, b+.22, z) @ RY(yw)):                                                        # the cabin: a tall curved back, open forward where the winches are
        sd = [(-2.0, 0), (.35, 0), (.35, 1.5), (-.15, 1.75), (-.35, 2.75), (-.75, 3.05), (-1.9, 2.75), (-2.0, 2.3)]
        for q in S_: C.side(sd, .1, q*1.1, mat='grey'); C.side([(.3, 0), (2.3, 0), (2.3, .9), (.8, 1.55), (.3, 1.55)], .1, q*1.1, mat='grey')
        C.box(2.2, 2.3, .1, 0, 1.15, -1.95, .02, 'grey'); C.box(2.2, .1, 2.6, 0, .05, -.6, .02, 'grey'); solid(C, [(-1.1, 2.3, -2.0), (1.1, 2.3, -2.0), (1.1, 2.75, -1.9), (-1.1, 2.75, -1.9), (1.1, 3.05, -.75), (-1.1, 3.05, -.75), (1.1, 2.75, -.35), (-1.1, 2.75, -.35)], [(0, 1, 2, 3), (3, 2, 4, 5), (5, 4, 6, 7)]); C.box(2.1, .9, .06, 0, 1.95, -.22, .02, 'glass'); C.box(2.2, 1.5, .08, 0, .75, .32, .02, 'grey')
        for zz, yy, rr in ((.95, .55, .42), (1.75, .5, .36)): C.cyl(rr, 1.7, 0, yy, zz, 'x', 24, .03, 'dark'); [C.lathe([(rr+.12, -.03), (rr+.12, .03), (0, .03)], e, yy, zz, 'x', 26, 'grey') for e in (-.85, .85)]
        C.door(-.5, .1, -2.0, 'z-', .6, 1.5); n = 22; p0 = Vector((0, .75, 2.1)); p1 = Vector((0, on(hx, hz)+.5-b-.22, l)); hh = lambda t: .1+.42*min(1, 6*(1-t))*min(1, .5+4*t); ww = lambda t: .2+.35*min(1, 3*(1-t)); K = lambda i, q, e: tuple(p0+(p1-p0)*(i/n)+Vector((q*ww(i/n), e*hh(i/n)+.25, 0)))
        for q in S_:
            for e in S_: C.tube([K(i, q, e) for i in range(n+1)], .06, 7, 'grey')
            for i in range(n): C.beam(K(i, q, -1), K(i, q, 1), .045, .045, 'grey'); C.beam(K(i, q, 1 if i % 2 else -1), K(i+1, q, -1 if i % 2 else 1), .04, .04, 'grey')
            C.rod((q*.2, 2.6, -.4), tuple(p1+Vector((q*.12, .5, -.3))), .016, 4, 'rail')
        for i in range(n+1): [C.beam(K(i, 1, e), K(i, -1, e), .04, .04, 'grey') for e in S_]
        for i in range(0, n-1, 2): C.beam(K(i, 1, 1), K(i+1, -1, 1), .035, .035, 'grey')
        C.cyl(.3, .24, p1.x, p1.y+.3, p1.z+.1, 'x', 20, .03, 'dark')
    C.box(1.0, .5, .3, hx, on(hx, -5)+.25, -5.0, .03, 'wood')


# ---- her guns as the pictures have them: floats and canvas on their roofs, the round shields of her 4.7-inch ---------------------------------------------------
def faced_(b, V, F, mat, c):
    "plates whose outsides look away from c, each turned the right way whatever the order of its corners"
    V = [Vector(v) for v in V]; c = Vector(c); G = []
    for f in F:
        m = sum((V[i] for i in f), Vector())/len(f); n = sum(((V[i]-m).cross(V[k]-m) for i, k in zip(f, f[1:]+f[:1])), Vector()); G.append(f if n.dot(m-c) > 0 else f[::-1])
    b.add([tuple(v) for v in V], G, mat)
def outside(f):
    "a mounting whose every plate is looked at from all round and turned to face out (faceout.py), as its house is made of lone flat plates"
    def h(b, g):
        t = f(b, g); turn_out(b); faceout.each([b], -.4, 5, -9, 7, 6, step=.14, passes=2, tilts=(.05, .5, 1.1), ways=12); b.sided = True; return t
    return h
def house16(b, g):
    """The 16-inch turret of pictures 1 and 2: a low house with round front corners, its face raked back and open in three slots up
    to the roof's edge, flat sides that widen to a third of her length, each in two flats, and the range-finder's arms."""
    ty, tz, L = 1.25, 2.95, 16.45; n_ = 7; mir_ = lambda q: q+[(-x, z) for x, z in q[::-1]]
    lo = [(3.2, 5.15)]+[(3.2+1.15*math.sin(pi/2*k/n_), 4.0+1.15*math.cos(pi/2*k/n_)) for k in range(1, n_)]+[(4.42, 3.75), (5.45, .3), (5.45, -5.5), (4.5, -7.6)]; hi = [(3.1, 4.08)]+[(3.1+.78*math.sin(pi/2*k/n_), 3.3+.78*math.cos(pi/2*k/n_)) for k in range(1, n_)]+[(3.92, 3.1), (5.3, .45), (5.3, -5.5), (4.4, -7.7)]
    H = lambda z: 2.56+(4.08-z)*.045 if z > -2 else 2.834; m = len(lo); w = .74; X = (-2.52, 0, 2.52)
    for s in S_:
        V = [(s*x, .0, z) for x, z in lo]+[(s*x, H(z), z) for x, z in hi]; F = []
        for k in range(m-1): F += [(k, k+1, m+k)[:], (k+1, m+k+1, m+k)] if k == m-4 else [(k, k+1, m+k+1, m+k)]
        faced_(b, V, F, 'grey', (0, 1.2, 0))
    faced_(b, [(-4.5, 0, -7.6), (4.5, 0, -7.6), (4.4, H(-8), -7.7), (-4.4, H(-8), -7.7)], [(0, 1, 2, 3)], 'grey', (0, 1, 0))
    r_ = mir_(hi); R = [(x, H(z), z) for x, z in r_]; zs = [(4.08, -2.0)]                                       # her roof: a plate falling a little to the face, a level one abaft it, its edge proud
    a_ = [i for i, (x, z) in enumerate(hi) if z > -2]; fr = [hi[i] for i in a_]+[(5.3, -2.0)]; af = [(5.3, -2.0)]+[q for i, q in enumerate(hi) if i not in a_]
    for q in (fr, af): o = mir_(q); b.add([(x, H(z)+.05, z) for x, z in o], [tuple(range(len(o)))], 'grey') if sum(o[i-1][0]*o[i][1]-o[i][0]*o[i-1][1] for i in range(len(o))) < 0 else b.add([(x, H(z)+.05, z) for x, z in o], [tuple(range(len(o)))[::-1]], 'grey')
    b.tube([(x, H(z)+.02, z) for x, z in r_], .05, 6, 'grey', closed=True)
    fz = lambda y: lerp(5.15, 4.08, y/2.56)                                                                  # her face: piers between the slots, the slots' cheeks, their floors and backs
    for x0, x1 in ((-3.2, X[0]-w), (X[0]+w, -w), (w, X[2]-w), (X[2]+w, 3.2)):
        q = [(x0, 0, 5.15), (x1, 0, 5.15), (min(x1, 3.1), 2.56, 4.08), (max(x0, -3.1), 2.56, 4.08)]; faced_(b, q, [(0, 1, 2, 3)], 'grey', (0, 1, 0))
        if x1-x0 > .6: c = (x0+x1)/2; b.beam((c, .1, fz(.1)+.02), (c, 2.5, fz(2.5)+.02), .34, .05, 'grey')
    for x in X:
        for e in S_: a = x+e*w; b.add([(a, .0, 5.15), (a, 2.56, 4.08), (a, 2.62, 2.2), (a, .0, 2.2)], [(0, 1, 2, 3) if e < 0 else (3, 2, 1, 0)], 'grey')
        faced_(b, [(x-w, 0, 2.2), (x+w, 0, 2.2), (x+w, 2.62, 2.2), (x-w, 2.62, 2.2)], [(0, 1, 2, 3)], 'dark', (x, 1, 0)); faced_(b, [(x-w, .28, 5.02), (x+w, .28, 5.02), (x+w, .28, 2.2), (x-w, .28, 2.2), (x-w, 0, 5.15), (x+w, 0, 5.15)], [(0, 1, 2, 3), (4, 5, 1, 0)], 'grey', (x, -.5, 3))
        faced_(b, [(x-w, 2.58, 4.06), (x+w, 2.58, 4.06), (x+w, 2.6, 2.2), (x-w, 2.6, 2.2)], [(0, 1, 2, 3)], 'dark', (x, 5, 3))
        g.cyl(.94, 2*w-.06, x, ty, tz, 'x', 40, .04, 'grey')
        barrel(g, x, ty, tz, [(.6, 4.1-tz), (.59, 8.3-tz), (.58, 8.4-tz), (.5, 8.55-tz), (.47, 12.0-tz), (.46, 12.1-tz), (.42, 12.2-tz), (.33, 15.4-tz), (.33, 15.7-tz), (.355, 15.95-tz)], .203, L-tz, 40, 'grey'); g.ring(.605, .016, x, ty, 8.3, 'z', 28, 4, 'grey')
    for z in (1.9, -2.0, -2.55): x = (5.3 if z < .45 else lerp(3.92, 5.3, (3.1-z)/2.65))-.1; b.box(2*x, .025, .12 if z > 0 else .2, 0, H(z)+.06, z, .008, 'grey')
    q = mir_(lo); faced_(b, [(x, .01, z) for x, z in q], [tuple(range(len(q)))], 'grey', (0, 5, 0))                     # the floor of her house, which stands out past her barbette
    b.lathe([(6.02, -.9), (6.02, -.05), (5.95, .0), (0, .0)], ax='y', seg=88, mat='grey')
    for q in S_:
        zc = -5.45; sec = lambda x, e, l_, h_, k=0: [(q*x, y, zc+z) for z, y in rrect(-e, l_, e+k, h_, .09, 3)]                     # the range-finder's arm: a box under the roof's edge, its window forward in a round-cheeked housing
        r = [sec(5.0, .85, 1.5, 2.72), sec(6.55, .85, 1.5, 2.72), sec(6.68, .72, 1.62, 2.6)]; b.loft(r if q > 0 else [k[::-1] for k in r], 'grey')
        b.box(1.0, .84, .34, q*6.1, 2.1, zc+.98, .1, 'grey'); b.box(.42, .46, .05, q*6.22, 2.1, zc+1.15, .03, 'black'); [b.box(.12, .7, .2, q*6.22+e*.34, 2.1, zc+1.16, .04, 'grey') for e in S_]; b.box(1.05, .06, .3, q*6.1, 2.52, zc+1.1, .02, 'grey')
        with b.at(T(q*5.47, 0, -1.9)): [b.beam((0, .05, e), (-q*.13, 2.75, e), .03, .2, 'grey') for e in (-.3, .3)]
        b.door(q*2.2, .2, -7.66, 'z-', .7, 1.5); b.rungs(q*3.4, .2, 2.8, -7.68, 'z-', .42, .32, .1)
        b.tube([(q*5.2, 2.86, 1.0), (q*5.2, 3.05, .95), (q*5.2, 3.05, .55), (q*5.2, 2.86, .5)], .02, 5, 'rail')
    return ty, tz
def house6(b, g, rolls):
    """The 6-inch turret of pictures 3 and 4: a round-fronted house cut off by a raked face with a sharp-cornered roof, a white canvas over
    each gun and a flap with two sights between them; square behind, every corner rolled."""
    ty, tz, L = 1.42, 1.12, 6.75; R = 2.6; ang = [math.radians(a) for a in (0, 12, 24, 36, 46)]; HT = 2.5
    half = [(R*math.sin(a), 2.62*math.cos(a)) for a in ang]+[(R*math.sin(a), 2.62*math.cos(a)) for a in [math.radians(v) for v in (58, 72, 90)]]+[(2.6, -2.9)]+[(1.7+.9*math.cos(a), -2.9-.95*math.sin(a)) for a in [pi/2*k/4 for k in range(1, 5)]]
    top = [(1.98*i/4, 1.55) for i in range(5)]+[(2.12, 1.05), (2.24, .5), (2.3, 0), (2.28, -2.75)]+[(1.45+.83*math.cos(a), -2.75-.85*math.sin(a)) for a in [pi/2*k/4 for k in range(1, 5)]]; n = len(half)
    sg_ = lambda q: q+[(-x, z) for x, z in q[:0:-1]]; A, B = sg_(half), sg_(top); N = len(A); rows = []
    for t, y, grow in ((0, .05, 0), (.2, .5, .1), (.6, 1.5, .07), (.94, HT-.12, 0), (1, HT, -.06)): rows += [(lerp(a[0], c[0], t)*(1+grow*.5), y, lerp(a[1], c[1], t)+(grow if a[1] > 0 else -grow*.5)) for a, c in zip(A, B)]
    F = [(k*N+i, k*N+(i+1) % N, (k+1)*N+(i+1) % N, (k+1)*N+i) for k in range(4) for i in range(N)]; faced_(b, rows, F, 'grey', (0, 1.2, -.4)); faced_(b, [(x*.974, HT, z-.06*(z > 0)+.05*(z < 0)) for x, z in B], [tuple(range(N))], 'grey', (0, 0, 0))
    b.tube([(x*.965, HT+.004, z*.965) for x, z in B], .022, 5, 'grey', closed=True); b.lathe([(2.5, -.25), (2.5, .07), (0, .07)], ax='y', seg=56, mat='grey')
    f0, f1 = Vector((0, .3, 2.62)), Vector((0, HT, 1.5)); up = (f1-f0).normalized(); nf = Vector((0, -up.z, up.y)); hh = (f1-f0).length; w = .3; tl = -math.atan2(nf.y, nf.z)
    fc = lambda x, h, o: tuple(f0+up*h+nf*(o-.05*abs(x))+Vector((x, 0, 0)))
    for x in (-1.04, 1.04):
        q = [fc(x+w*math.cos(a), .55-w*math.sin(a), .075) for a in [pi*k/8 for k in range(9)]]; e_ = [fc(x-w, hh-.05, .075), fc(x+w, hh-.05, .075)]; b.add(q+e_, [tuple(range(11))[::-1]], 'black'); b.tube(q+e_, .035, 6, 'grey', closed=True)
        P_ = [[fc(x+e*.24, h, .09+.1*math.cos(e*pi/2)) for e in (-1, -.5, 0, .5, 1)] for h in (1.2, 1.6, 2.0, hh+.02)]; V = [v for r in P_ for v in r]; faced_(b, V, [(k*5+i, k*5+i+1, (k+1)*5+i+1, (k+1)*5+i) for k in range(3) for i in range(4)], 'canvas', (0, 1, 0))      # the canvas laced over the slot above her gun
        g.cyl(.58, 2*w-.05, x, ty, tz, 'x', 30, .03, 'dark'); barrel(g, x, ty, tz, [(.25, .6), (.24, 3.3-tz), (.22, 3.36-tz), (.2, 4.2-tz), (.18, 4.28-tz), (.135, L-tz-.35), (.13, L-tz-.25), (.145, L-tz-.12)], .076, L-tz, 26, 'grey')
    with b.at(T(*fc(0, 1.28, .12)) @ RX(tl)): b.box(.95, .95, .12, 0, 0, 0, .05, 'grey'); [b.cube(.16, .26, .03, e, -.2, .065, 'black') for e in (-.2, .2)]; b.box(.95, .07, .12, 0, .45, .05, .02, 'grey'); b.cube(.02, .9, .02, .44, 0, .07, 'dark')
    for s in S_:
        b.lathe([(.05, 0), (.05, .3), (.1, .34), (.1, .44), (0, .46)], s*1.95, HT, .7, 'y', 12, 'grey'); b.rungs(s*1.15, .2, HT-.1, -3.86, 'z-', .4, .3, .09) if s > 0 else b.door(s*.9, .2, -3.8, 'z-', .66, 1.5)
    if rolls: [(b.cyl(.2, 1.3, x, HT+.2+(.34 if k == 2 else 0), z, 'x', 14, .05, 'canvas'), [b.ring(.212, .02, x+e, HT+.2+(.34 if k == 2 else 0), z, 'x', 14, 4, 'wood') for e in (-.38, .38)]) for x in (-.7, .7) for k, z in enumerate((-.7, -1.14, -.92))]
    else: [raft_(b, T(x, HT-.02, -1.25) @ RY(pi/2) @ RX(-pi/2), 2.7, 1.3) for x in (-1.08, 1.08)]
    return ty, tz
def guns(K):
    def plain(f):                                                                                            # all of a mounting in the ship's own grey, as the pictures have her
        def h(b, g):
            t = f(b, g)
            for p in (b, g):
                if 'slate' in p.mats: k, c = p.mats.index('slate'), p.mats.index('grey'); p.M[:] = [c if m == k else m for m in p.M]
            return t
        return h
    def four(b, g):
        t = K['ha47'][0](b, g)
        # her shield: two round-fronted cheeks with a slot between for the barrel, a crown over them, open behind
        pr = [(1.35, .46), (1.5, .9), (1.45, 1.5), (1.22, 2.1), (.8, 2.62), (.2, 2.98), (-.5, 3.1)]; w0, w1 = .42, 1.5
        for s in S_:
            rows = [[(s*w0, y, z) for z, y in pr], [(s*1.2, y, z) for z, y in pr], [(s*w1, y-.06*(i > 2), z-.22) for i, (z, y) in enumerate(pr)], [(s*(w1+.06), y-.12*(i > 2), min(z-.9, .2)) for i, (z, y) in enumerate(pr)], [(s*(w1+.06), y-.14*(i > 2), -.5) for i, (z, y) in enumerate(pr)]]; n = len(pr)
            fs = [(i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1) for i in range(4) for j in range(n-1)]; V = [v for r in rows for v in r]; c = Vector((0, 1.4, -.4)); V2 = [tuple(Vector(v)+(c-Vector(v)).normalized()*.06) for v in V]; b.add(V, [f if s < 0 else f[::-1] for f in fs], 'grey'); b.add(V2, [f[::-1] if s < 0 else f for f in fs], 'grey')
            b.tube([(s*w0, y, z) for z, y in pr], .04, 6, 'grey'); b.tube([v for v in rows[-1]], .04, 6, 'grey'); [b.beam((s*1.5, y, -.45), (s*.55, y-.5, -.2), .05, .05, 'grey') for y in (1.0, 2.2)]
        return t
    def side_raft(b, s, z): raft_(b, T(s*5.02, 1.42, -6.62) @ RY(s*2.0), 1.3, 2.15)
    def second(b, g):
        t = house16(b, g); y = 2.86; [side_raft(b, s, z) for s in S_ for z in (0,)]                      # B: a pom-pom on her roof, the tall box behind it, lockers
        b.lathe([(1.75, y-.1), (1.75, y+.12), (0, y+.12)], 0, 0, -3.3, 'y', 48, 'grey'); o = fil([(-2.5, -7.3), (2.3, -7.3), (2.3, -5.3), (1.7, -5.3), (-1.9, -5.3), (-2.5, -5.3)], {2: .4, 5: .4}); b.prism(o if sum(o[i-1][0]*o[i][1]-o[i][0]*o[i-1][1] for i in range(len(o))) < 0 else o[::-1], y-.05, y+1.75, 'grey', bottom=False); b.box(5.0, .08, 2.15, -.1, y+1.78, -6.3, .03, 'grey'); [b.cube(.9, .45, .05, x, y+1.15, -5.28, 'dark') for x in (-1.1, .5)]
        for x, z, l in ((4.0, -4.6, 1.7), (-3.9, -3.4, 1.5), (-3.6, -6.4, 1.6)): b.cyl(.4, l, x, y+.48, z, 'z', 22, .1, 'grey'); [b.box(.7, .2, .1, x, y+.1, z+e*l, .02, 'grey') for e in (-.3, .3)]
        b.box(1.5, .55, 1.0, -3.6, y+.28, -1.0, .1, 'grey'); return t
    def third(b, g):
        t = house16(b, g); y = 2.84                                                                     # X: a round tub forward, screens bowed round her roof's after end, canisters
        b.lathe([(1.55, y-.25), (1.55, y+.95), (1.6, y+.98), (1.48, y+1.0), (1.48, y+.03), (0, y+.03)], .8, 0, 2.3, 'y', 40, 'grey')
        for q, h in ((fil([(-3.4, -6.9), (-2.6, -7.5), (1.0, -7.62), (3.4, -7.5), (4.4, -6.5)], {1: .5, 2: .5, 3: .6}), 1.5), ([(4.85, -3.6), (4.8, -6.1)], .95), ([(-4.85, -2.6), (-4.8, -5.9)], .95)): plate_(b, q, y-.06, y+h); b.tube(at_(q, y+h), .035, 6, 'grey')
        for x, z in ((-2.1, -2.9), (.8, -3.5), (.5, -5.6), (3.9, -3.4), (4.1, -.1)): b.cyl(.38, 1.15, x, y+.46, z, 'x', 22, .1, 'grey'); [b.box(.1, .2, .66, x+e, y+.1, z, .02, 'grey') for e in (-.36, .36)]
        return t
    return {'bl16': (outside(house16), 3), 'bl16t': (outside(second), 3), 'bl16x': (outside(third), 3), 'bl6': (outside(lambda b, g: house6(b, g, False)), 2), 'bl6r': (outside(lambda b, g: house6(b, g, True)), 2), 'ha47': (outside(plain(four)), 1), 'pom8': (plain(K['pom8'][0]), 8), 'aa1': (plain(small_.KINDS["aa1"][0]), 1)}


# ---- her rigging -----------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.4, r=.014, n=8, ins=True):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in ((.05, .95) if ins else ()): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c)); w.lathe([(0, -.24), (.05, -.18), (.03, -.08), (.05, 0), (.03, .08), (.05, .18), (0, .24)], ax='z', seg=7, mat='dark'); w.pop()
    zt, zf = -70.15, -68.9
    for s in S_:
        for a in (.9, 2.3, 3.9): span((s*a, 41.55, zt+.38), (s*(.4+.15*a), TF+.1, -36.6), .8)                 # her aerials, fanned down to the walk abaft her top
        span((s*5.8, 36.7, zt+.38), (s*1.1, TF+1.0, -36.5), .5)
        for k, t in enumerate((.35, .5, .66, .82, .95)): span((s*6.1*t, 36.6, zt+.38), (s*(4.0+.3*k), SD+1.0, -77.9-.5*k), 0, .009, 2, False)
        for k, t in enumerate((.45, .6, .75, .9, .97)): span((s*7.7*t, 29.1, zf+.95), (s*(5.2+.3*k), SD+1.0, -62.9-1.0*k), 0, .009, 2, False)
        span((s*.2, 41.5, zt), (s*1.85, MST+.8, -72.3), 0, .014, 2, False); span((s*.15, 38.0, -34.75), (s*1.1, TF+.05, -36.4), 0, .014, 2, False); span((s*.15, 41.0, -34.75), (s*1.1, TF+.05, -33.5), 0, .012, 2, False)
        span((s*6.25, 25.72, -17.55), (s*4.3, 13.0, -14.7), 0, .009, 2, False); span((s*6.0, 25.72, -17.6), (s*.2, 30.9, -22.4), 0, .012, 2, False); span((s*3.9, 25.1, -22.9), (s*6.0, 13.0, -20.4), 0, .009, 2, False)
        for e in (1, -1): span((s*1.9, FT1-.9, FZ+e*1.7), (s*(5.6 if e > 0 else 7.2), (HD if e > 0 else SD)+.05, FZ+e*(7.3 if e > 0 else 7.0)), 0, .012, 2, False)
    span((0, 44.5, zt-3.35), (0, MST+2.3, -74.5), 0, .009, 2, False); span((0, 42.2, -38.2), (0, TF+1.0, -36.6), 0, .009, 2, False)
    b = on(0, -105.2); span((0, MST+2.2, -74.5), (.78, b+7.8, -105.65), .8)
