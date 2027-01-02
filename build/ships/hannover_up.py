"""Steel Currents: Naval Battles. KMS Hannover's upperworks (Remodeled), traced off the owner's five pictures of her: one camera each was solved for them together off
her guns, masts and directors, and the places and heights below were read through them. The great plain block behind Bruno with a row of square windows high in it, the
D of her conning tower on its roof, the oval tower in two tiers with the admiral's bridge across its front, the foretop swept aft to the pole mast, two oval funnels
with lamps in scoops, ball directors on stalks, the many-sided after house; her 12.8 cm in hollows along two decks. Plain plate all through. Outlines run up her port
side. Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from bismarck import ov
from scharnhorst_up import at_, body, deck_, plate_, rail_, sweep, oval_, stack, hoop, ladder, steps, ringbuoy, finder, solid, boom, launch
from kurfurst_up import grid, arc, eye, along, louvre, box_, director, scoop
from traced import glazed, body
P.port_mat = 'grey'

D1, D2, D3, R1, L2, RB = 8.2, 10.0, 12.1, 14.1, 19.7, 22.4           # her superstructure deck, the deck over it, the after house's, the bridge house's roof, the gallery up her tower, the bridge's roof
F1, F2, ZM = (3.2, 2.95, 4.1), (-20.65, 2.95, 4.1), -32.6            # each funnel's middle, half broad, half long; her mainmast
S2_ = (1, -1); LAMPS = []; MD = None; GUNS = {}                        # (hannover.py hands over her weather deck and her guns)
def both(q): return q+[(-x, z) for x, z in q[::-1] if abs(x) > 1e-6]                    # an open run from her port side round to her starboard
def X_(s): return 'x+' if s > 0 else 'x-'
def beads(p, q, ys, r=.024, closed=True):
    for v in ys: p.tube(at_(q, v), r, 4, 'grey', closed=closed)
def M_(q, s): return [(s*x, z) for x, z in q]
def base(p, x, y, z, r=2.3): p.lathe([(r, -.02), (r, .2), (r-.1, .28), (0, .28)], x, y, z, 'y', 56, 'grey'); p.bolts(28, r-.18, x, y+.28, z, r=.03)
def boxes(p, x, y, z, n=3):
    with p.at(T(x, y, z) @ Matrix.Diagonal((.82, .88, .8, 1))): boxes_(p, 0, 0, 0, n)
def boxes_(p, x, y, z, n):
    "a stack of white floats, square, open in the middle, lashed"
    for i in range(n): p.tube([(x+a*.72, y+.2+.33*i, z+b*.85) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .165, 10, 'canvas', closed=True)
    for b in (-.42, .42): p.tube([(x-.9, y, z+b), (x-.9, y+.33*n+.06, z+b), (x-.52, y+.33*n+.06, z+b)], .022, 4, 'wood'); p.tube([(x+.9, y, z+b), (x+.9, y+.33*n+.06, z+b), (x+.52, y+.33*n+.06, z+b)], .022, 4, 'wood')
def jalousie(p, a, b, t0, t1, y0, y1, s):
    "a pale louvred panel let into a wall that runs from a to b"
    x0, z0, w = wallspot(a, b, t0); x1, z1, _ = wallspot(a, b, t1); l = math.dist((x0, z0), (x1, z1)); p.push(T(s*(x0+x1)/2, (y0+y1)/2, (z0+z1)/2) @ RY(s*w)); h = y1-y0; n = max(3, int(h/.19))
    p.cube(l, h, .05, 0, 0, 0, 'dark'); [p.cube(l-.06, .1, .18, 0, -h/2+h*(i+.5)/n, .0, 'grey') for i in range(n)]; p.tube([(u*l/2, v*h/2, .03) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .035, 6, 'grey', closed=True); p.pop()
def reel(p, x, y, z, r=.9, w=.9, ax='z'):
    "a hose or wire drum on its stand, its canvas band, its dark cheeks"
    with p.at(T(x, y+r+.12, z) @ RY(0 if ax == 'z' else pi/2)):
        p.lathe([(r*.86, -w/2), (r*.86, w/2)], ax='z', seg=34, mat='canvas')
        for e in (-1, 1): p.ring(r*.94, .045, 0, 0, e*w/2, 'z', 32, 6, 'grey'); [p.beam((-r*.9*math.cos(t), -r*.9*math.sin(t), e*w/2), (r*.9*math.cos(t), r*.9*math.sin(t), e*w/2), .07, .05, 'grey') for t in (0, pi/3, 2*pi/3)]; p.lathe([(.14, 0), (.14, .1), (0, .1)], 0, 0, e*w/2, 'z' if e > 0 else '-z', 14, 'dark'); [p.beam((f, -r-.1, e*(w/2+.08)), (0, 0, e*(w/2+.08)), .06, .06, 'dark') for f in (-.55, .55)]
def chest(p, x, y, z, yaw=0.0, w=1.0, h=.65, d=.6): p.push(T(x, y, z) @ RY(yaw)); p.box(w, h, d, 0, h/2, 0, .05, 'grey'); p.box(w+.08, .1, d+.08, 0, h+.02, 0, .03, 'grey'); p.pop()
def pane(p, x, y, z, way, w, h, disc=False, mat='glass'):
    "a square window in a plain wall: its frame proud, the pane deep in it, on some the spinning disc"
    with p.at(T(x, y, z) @ RY(way)):
        p.tube([(a*w/2, b*h/2, .02) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .035, 6, 'grey', closed=True)
        if disc: p.ring(min(w, h)*.33, .035, 0, 0, -.01, 'z', 24, 6, 'grey'); p.lathe([(.07, -.02), (.07, .03), (0, .03)], 0, 0, 0, 'z', 10, 'grey'); p.beam((0, 0, 0), (w*.3, -h*.34, 0), .05, .04, 'grey')


# ---- her superstructure deck: two lengths of it, a gap between for the gangway under her catapult ---------------------------------------------
DF = [(13.3, -8.7), (13.3, -4.35), (15.0, -4.3), (14.85, .1), (14.4, .8), (13.2, 1.75), (12.1, 2.6), (11.5, 3.9), (11.2, 5.4), (11.25, 6.6), (11.7, 7.7), (12.6, 8.75), (13.7, 9.7), (13.65, 15.0), (12.45, 18.1), (10.8, 20.6), (8.3, 23.5), (6.9, 27.0), (6.3, 31.1)]
LO = [(6.2, 33.0), (6.3, 39.8), (5.3, 52.5)]                          # the low house before the block
DA = [(5.0, -61.0), (7.4, -56.6), (8.5, -51.4), (9.4, -44.3), (9.4, -42.2), (7.75, -40.8), (6.95, -38.6), (7.3, -36.9), (8.3, -35.9), (9.6, -35.3), (10.9, -34.5), (13.3, -30.9), (13.45, -29.4), (11.8, -27.4), (10.9, -26.1), (10.6, -24.6), (10.9, -23.2), (11.8, -21.8), (13.2, -20.9), (14.8, -19.8), (15.0, -9.0), (13.3, -8.7)]
def smooth(q, k=3, keep=40):
    "eases the soft corners of an outline, leaves its hard ones (their turn over `keep` degrees) and its long flats alone"
    for _ in range(k):
        o = [q[0]]
        for a, b, c in zip(q, q[1:], q[2:]):
            u, v = Vector((b[0]-a[0], b[1]-a[1])), Vector((c[0]-b[0], c[1]-b[1])); t = abs(math.degrees(u.angle(v))) if u.length > 1e-6 and v.length > 1e-6 else 0
            if t > keep or t < 2.5: o.append(b); continue
            e = min(.25, .9/u.length); f = min(.25, .9/v.length); o += [(b[0]-u.x*e, b[1]-u.y*e), (b[0]+v.x*f, b[1]+v.y*f)]
        q = o+[q[-1]]
    return q
def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); A.crease = 30; on = MD; foot = lambda x, z: on(x, z)-.06; f, a = smooth(DF), smooth(DA); w = a[:-1]+[(13.3, -8.7)]+f[1:]; W = mirror([(0, -61.0)]+w+[(0, 31.1)])
    A.prism(W, foot, D1-.1, 'grey', bottom=False, top=False); A.tube(at_(W, lambda x, z: on(x, z)+.05), .05, 6, 'grey', closed=True); lid = lambda q, mat: deck_(A, mirror([(0, q[0][1])]+q+[(0, q[-1][1])]), D1, .18, mat)
    # grey from her bridge to the catapult's track, planked abaft that; it drops a little at the after end
    i = next(k for k in range(len(w)) if w[k][1] > -12.9); lid(w[:i]+[(15.0, -12.9)], 'wood'); lid([(15.0, -12.9)]+w[i:], 'deck')
    L_ = mirror([(0, 30.0)]+LO+[(0, 52.5)]); y = 8.0; A.prism(L_, foot, y-.1, 'grey', bottom=False, top=False); deck_(A, L_, y, .16, 'wood'); A.tube(at_(L_, lambda x, z: on(x, z)+.05), .05, 6, 'grey', closed=True)
    for s in S2_:
        rail_(A, M_([(x-.12, z) for x, z in w if z < -9.2][1:], s), D1, 1.0, 1.7); rail_(A, M_([(x-.12, z) for x, z in w if -4.4 < z < 23][0:], s), D1, 1.0, 1.7); rail_(A, M_([(6.2, 33.4), (6.2, 39.8), (5.2, 52.3)], s), y, 1.0, 1.7)
        for x, z, v, _ in GUNS['dp128']: base(A, s*x, on(x, z)-.02 if v < 7 else D1, z)
        # her louvred panels and doors, the ladders and the boats' gear along her walls
        q0, q1, y0, y1 = (13.68, 9.7), (13.65, 15.0), 5.85, 7.75
        for t in (.28, .56): jalousie(A, q0, q1, t, t+.22, y0, y1, s)
        for t in (.06, .54): jalousie(A, (12.1, 2.6), (14.4, .8), t, t+.34, y0, y1, s) if t < .1 else jalousie(A, (15.0, -4.3), (14.85, .1), .06, .42, y0, y1, s)
        for a_, b_ in ((.24, .42), (.46, .64), (.97, .999)): jalousie(A, (15.0, -9.0), (14.8, -19.8), a_*.9, b_*.9, y0, y1, s) if a_ < .9 else None
        jalousie(A, (14.95, -11.0), (14.8, -19.8), .78, .96, y0, y1, s); jalousie(A, (13.45, -29.4), (13.3, -30.9), .05, .95, y0, y1, s); jalousie(A, (13.3, -30.9), (10.9, -34.5), .08, .55, y0, y1, s); jalousie(A, (9.4, -44.3), (9.25, -45.9), .05, .98, y0, y1, s); jalousie(A, (9.0, -47.9), (8.5, -51.4), .1, .36, 6.3, 7.3, s)
        for x, z in ((13.68, 15.9-.9), (14.85, -17.5), (9.35, -42.6), (8.35, -52.0), (6.0, 42.0)): ladder(A, s*x, on(x, z)+.1, D1-.15 if z < 40 else y-.15, z, X_(s))
        for x, z in ((14.92, -15.2), (13.66, 11.0-.9), (9.0, -46.9), (8.6, -50.5)): A.door(s*(x+.0), on(x, z)+.1, z, X_(s), .72, 1.7)
        ringbuoy(A, s*15.03, 6.6, -10.3, 'x'); ringbuoy(A, s*13.72, 6.5, 9.95, 'x'); ringbuoy(A, s*8.72, 6.6, -50.2, 'x'); eye(A, s*15.0, 6.3, -9.4, s*pi/2, .17)
        along(A, [(10.9, 20.5), (8.35, 23.4)], 7.0, (.3, .75)); along(A, [(12.5, 18.0), (10.9, 20.5)], 6.9, (.25, .6)); along(A, LO[1:], 6.9, (.2, .5, .8)); along(A, [(8.5, -51.4), (7.4, -56.6)], 6.9, (.3, .7))
        for x, z in ((13.2, 13.2), (11.7, 9.3), (12.2, -30.3), (10.0, -33.8), (6.9, -42.2), (4.5, -56.1), (7.0, -56.0), (4.0, 49.6)): boxes(A, s*x, D1 if z < 40 else y, z, 3)
        for x, z in ((12.3, 11.2), (12.0, -16.2), (7.2, -45.3)): A.box(1.5, .18, .9, s*x, D1+.12, z, .04, 'grey'); A.box(1.2, .06, .62, s*x, D1+.22, z, .02, 'grey')
        x, z, v, _ = GUNS['aa20z'][1]; A.lathe([(.62, 0), (.62, .06), (0, .06)], s*x, y, z, 'y', 28, 'grey'); plate_(A, M_(arc(x, z, 1.6, math.radians(-25), math.radians(205), 36), s), y, y+1.0, th=.08); A.lathe([(1.3, 6.9), (1.62, 7.6), (1.64, y-.02), (0, y)], s*x, 0, z, 'y', 44, 'grey')
        x, z, v, _ = GUNS['aa20z'][5]; A.lathe([(.62, 0), (.62, .06), (0, .06)], s*x, D1, z, 'y', 28, 'grey'); plate_(A, M_(arc(x, z, 1.85, math.radians(-120), math.radians(150), 40), s), D1, D1+.85, th=.08)
        # the accommodation ladders stowed in the hollows
        for x0, z0, x1, z1 in ((12.0, 2.95, 12.9, 1.1), (12.0, -21.9, 13.2, -20.4)): A.stairs((s*(x0-.3), on(12, z0)+.1, z0), (s*x1, D1-.2, z1), .6) if False else None


# ---- the block: her bridge house -----------------------------------------------------------------------------------------------------------
NOSE = [(7.95, 31.2), (8.1, 35.05), (2.0, 40.8), (0, 40.85)]
WAIST = [(1.5, 12.9), (3.7, 14.9), (7.5, 20.6)]
def house(out):
    B = P('Bridge'); out.append(B); B.crease = 24; on = MD; foot = lambda x, z: on(x, z)-.06
    lo = mirror([(0, 30.6), (6.3, 30.6), (7.95, 31.2)]+NOSE[1:]); ys, yh = 12.78, 13.56; B.prism(lo, foot, 12.1, 'grey', bottom=False, top=False); deck_(B, lo, 12.12, .1, 'dark'); B.tube(at_(lo, lambda x, z: max(on(x, z)+.05, 8.05 if z > 35 else 0)), .05, 6, 'grey', closed=True)
    glazed(B, both(NOSE[1:]), 12.1, ys, yh, R1, pitch=.7, inside=(0, 33), th=.12, mull=.17); [B.wall(M_(NOSE[:2] if s > 0 else NOSE[:2], s), 12.1, R1, .1) for s in S2_]; g_ = [(x-.1 if x > .01 else 0, z-.14) for x, z in NOSE[1:]]; B.wall(both(g_), ys-.05, yh+.05, .03, 'glass')
    a, b = NOSE[1], NOSE[2]; n = 12
    for s in S2_:
        for i in (3, 9): x, z, w = wallspot(a, b, (i+.5)/n); pane(B, s*x, (ys+yh)/2, z, s*w, .52, .76, True)
        x, z, w = wallspot(NOSE[0], NOSE[1], .5); [pane(B, s*(lerp(7.95, 8.1, (zz-31.2)/3.85)+.01), (ys+yh)/2, zz, s*w, .68, .74, False) for zz in (33.6, 34.5)]; [B.cube(.03, .7, .64, s*(lerp(7.95, 8.1, (zz-31.2)/3.85)+.012), (ys+yh)/2, zz, 'white') for zz in (33.6, 34.5)]
    for x in (-1.3, 1.3): pane(B, x, (ys+yh)/2, 40.84, 0, .5, .76, True)
    beads(B, [(x*1.002, z) for x, z in lo], (11.8, 10.8, 9.5), .028)
    along(B, NOSE[1:3], 11.3, (.3, .7)); along(B, NOSE[1:3], 9.1, (.18, .82)); [(B.push(T(s*wallspot(NOSE[1], NOSE[2], t)[0], 9.15, wallspot(NOSE[1], NOSE[2], t)[1]) @ RY(s*wallspot(NOSE[1], NOSE[2], t)[2])), B.cube(.34, .18, .05, 0, 0, .01, 'white'), B.pop()) for s in S2_ for t in (.34, .4, .46, .52)]; along(B, NOSE[2:], 9.0, (.6,), .2); along(B, NOSE[:2], 11.1, (.5,)); along(B, NOSE[:2], 9.4, (.45,)); along(B, NOSE[:2], 6.6, (.55,))
    # abaft it the house draws in to a waist by her foremost 12.8 cm, then out to the louvred side house, then away to her middle
    hi = mirror([(0, 12.9)]+WAIST+[(7.55, 24.35), (6.6, 25.6), (6.35, 28.4), (6.45, 31.3), (0, 31.3)]); B.prism(hi, D1-.06, R1-.1, 'grey', bottom=False, top=False); beads(B, hi, (9.9, 12.1)); B.tube(at_(hi, D1+.05), .05, 6, 'grey', closed=True)
    roof = mirror([(0, 12.9)]+WAIST+[(7.5, 24.4), (8.0, 31.0), (8.1, 35.05), (2.0, 40.8), (0, 40.85)]); deck_(B, roof, R1, .16, 'wood'); red = mirror([(0, 30.9), (7.8, 30.9), (7.95, 34.95), (1.95, 40.66), (0, 40.7)]); B.prism(red, R1-.005, R1+.012, 'lino', bottom=False)
    for i in range(1, 12): z = 30.9+.9*i; w = 7.9 if z < 35 else lerp(7.95, 1.95, (z-34.95)/5.71); B.cube(2*w-.1, .012, .03, 0, R1+.016, z, 'grey')
    for s in S2_:
        # the screen round the roof, stepping down aft in stands for the sights
        B.wall(M_([(7.95, 31.0), (8.1, 35.05), (2.0, 40.8), (0, 40.85)], s), R1-.14, lambda x, z: R1+1.0, .09); B.tube(at_(M_(NOSE, s), R1+1.0), .06, 7, 'dark')
        sc = [(8.0, 24.9+1.6), (8.35, 27.5), (8.3, 30.2), (7.95, 31.1)]; plate_(B, M_(sc, s), lambda x, z: R1-.75+.25*min(1, max(0, (30.2-z)/3)), lambda x, z: R1+1.0+.28*(z < 30.4), th=.09); q = M_([(7.4, 26.5)]+sc+[(7.4, 31.1)], s); B.prism(q, R1-.16, R1-.02, 'grey')
        for z in (27.3, 28.7, 30.0): B.box(.75, .5, .8, s*7.75, R1+1.05, z, .05, 'grey'); B.beam((s*7.75, R1, z), (s*7.75, R1+.85, z), .3, .3, 'grey'); B.box(.45, .26, .45, s*7.75, R1+1.4, z+.05, .05, 'grey'); B.lathe([(.1, 0), (.1, .3), (0, .3)], s*7.75, R1+1.45, z+.3, 'z', 12, 'dark')
        B.box(.5, .2, .24, s*8.45, R1+.55, 27.0, .03, 'red'); [B.box(.12, .9, .16, s*(lerp(8.0, 2.05, t)), R1+.45, lerp(35.05, 40.7, t)-.16, .02, 'grey') for t in [(k+.5)/9 for k in range(9)]]; [B.box(.12, .9, .12, s*7.95, R1+.45, z, .02, 'grey') for z in (32.0, 33.3, 34.5)]
        for x, z in ((7.45, 35.2), (4.95, 37.5), (2.5, 39.8)): B.lathe([(.13, 0), (.09, .1), (.08, .95), (.14, 1.0), (.14, 1.16), (0, 1.2)], s*x, R1, z, 'y', 14, 'grey'); B.box(.34, .2, .3, s*x, R1+1.24, z, .04, 'grey')
        B.box(1.9, .09, 1.1, s*5.5, R1+.04, 33.0, .03, 'grey'); B.box(1.55, .04, .8, s*5.5, R1+.1, 33.0, .01, 'white'); ladder(B, s*8.0, on(8, 31.5)+.2, R1-.3, 31.55, X_(s))
        rail_(B, M_([(1.6, 13.0), (3.65, 15.0), (7.4, 20.7), (7.4, 26.4)], s), R1, 1.0, 1.5)
        # her open wing: a bulkhead, a roofless gallery abaft it under a canvas band, its frame and brace, out to the louvred house
        V = M_([(7.8, 30.9), (9.1, 30.3)], s); B.wall(V, 10.15, 13.15, .1); [B.tube(at_(V, v), .035, 6, 'grey') for v in (10.15, 11.6, 12.5, 13.15)]; g = M_([(6.5, 30.9), (7.9, 30.9), (9.05, 30.3), (8.5, 24.3), (6.9, 24.3)], s); deck_(B, g, 10.25, .14, 'deck'); deck_(B, M_([(6.5, 30.9), (7.9, 30.9), (9.05, 30.3), (8.95, 29.2), (6.5, 29.2)], s), 13.15, .1, 'deck')
        B.prism(M_([(6.5, 29.2), (7.55, 29.2), (7.5, 24.4), (6.6, 24.4)], s), 13.0, 13.15, 'deck'); B.wall(M_([(9.05, 30.2), (8.5, 24.3)], s), 12.1, 13.0, .07, 'sail'); [B.tube(at_(M_([(9.06, 30.2), (8.51, 24.3)], s), v), .05, 6, 'grey') for v in (12.1, 13.02)]; [B.beam((s*9.0, v, 30.15), (s*8.48, v, 24.35), .1, .12, 'grey') for v in (10.25, 12.1, 13.05)]; B.beam((s*9.0, 10.3, 29.9), (s*8.65, 12.1, 25.9), .13, .13, 'grey'); [B.beam((s*lerp(9.03, 8.5, t), 10.25, lerp(30.2, 24.4, t)), (s*lerp(9.03, 8.5, t), 13.05, lerp(30.2, 24.4, t)), .08, .08, 'grey') for t in (.04, .34, .68)]
        sh = M_([(7.3, 20.8), (8.3, 20.8), (8.45, 24.35), (7.3, 24.35)], s); B.prism(sh, D1-.02, R1-.1, 'grey', bottom=False, top=True); deck_(B, sh, R1, .14, 'wood'); jalousie(B, (8.3, 20.8), (8.45, 24.35), .1, .62, 11.0, 12.75, s); jalousie(B, (8.3, 20.8), (8.45, 24.35), .68, .94, 11.0, 12.75, s); eye(B, s*8.38, 9.5, 22.6, s*pi/2, .19); B.box(1.5, 1.2, .1, s*7.6, 11.1, 24.42, .02, 'dark'); [B.cube(1.4, .07, .1, s*7.6, 10.65+.2*i, 24.46, 'grey') for i in range(5)]
        for v in (12.0, 9.6): along(B, WAIST[1:], v, (.35, .7)) if s > 0 else None
        ladder(B, s*2.6, D2+.3, R1-.1, 13.75, 'z-'); B.door(s*(6.47), D1+.1, 28.6, X_(s), .72, 1.75)
        x, z, v, _ = GUNS['aa37g'][0]; B.lathe([(1.62, 0), (1.62, .55), (1.66, .6), (1.66, .68), (1.5, .74), (0, .74)], s*x, R1, z, 'y', 48, 'grey')
    conning(B)
def conning(B):
    "her conning tower: a D with its bow forward, a second storey with a smaller bow, the director on its drum"
    zf = 38.75; r = 2.62; lo = mirror([(0, 30.95), (1.5, 31.0), (2.35, 31.5), (2.62, 32.6), (2.62, 35.6)]+[(2.62*math.cos(t), 35.6+3.15*math.sin(t)) for t in [pi/2*k/18 for k in range(1, 18)]]+[(0, zf)])
    Y1 = 15.85; B.prism(lo, R1-.02, Y1-.02, 'grey', bottom=False, top=False); k = lambda f, v: [(x*f, v, 34.5+(z-34.5)*f) for x, z in lo]; B.loft([k(1, Y1-.04), k(.985, Y1+.02), k(.5, Y1+.04)], 'deck', caps=True); B.tube(k(1, Y1-.05), .05, 7, 'grey', closed=True); B.tube(k(1, R1+.04), .05, 6, 'grey', closed=True)
    y = Y1; hi = mirror([(0, 30.96), (1.5, 31.02), (2.35, 31.52), (2.6, 32.6), (2.6, 33.4)]+[(2.6*math.cos(t)**.9, 33.4+3.6*math.sin(t)) for t in [pi/2*k/18 for k in range(1, 18)]]+[(0, 37.0)]); j = lambda f, v: [(x*f, v, 32.8+(z-32.8)*f) for x, z in hi]; B.loft([j(1, y-.05), j(.985, y+.9), j(.96, y+1.1), j(.5, y+1.13)], 'grey', caps=True); B.loft([j(.955, y+1.11), j(.5, y+1.15)], 'deck', caps=True)
    def slit(x, v, z, w): B.push(T(x, v, z) @ RY(w)); B.cube(.5, .1, .05, 0, 0, .0, 'black'); B.tube([(a*.27, b*.07, .02) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .02, 5, 'grey', closed=True); B.pop()
    for t in (-1.25, -.75, -.25, .25, .75, 1.25): slit(2.64*math.sin(t), Y1-.5, 35.6+3.17*math.cos(t), math.atan2(math.sin(t)/2.62, math.cos(t)/3.15)); slit(2.6*math.sin(t)*.99, y+.55, 33.4+3.58*math.cos(t), math.atan2(math.sin(t)/2.6, math.cos(t)/3.6))
    for s in S2_: slit(s*2.63, Y1-.5, 33.4, s*pi/2); ladder(B, s*.75, R1+.05, Y1-.05, 38.7, 'z+') if s > 0 else None; [B.lathe([(.42, 0), (.42, .05), (0, .05)], s*x, y+1.13, z, 'y', 22, 'grey') for x, z in ((.9, 35.9), (1.6, 34.7))]; [(B.lathe([(.12, 0), (.08, .1), (.08, .45)], s*x, y+1.13, z, 'y', 12, 'grey'), B.box(.42, .42, .3, s*x, y+1.75, z, .04, 'grey'), B.cube(.3, .28, .03, s*x, y+1.75, z+.16, 'black')) for x, z in ((1.15, 35.2),)]; [B.lathe([(.12, 0), (.12, .2), (.07, .24), (.07, .4), (0, .42)], s*x, y+.02, z, 'y', 12, 'grey') for x, z in ((1.0, 38.0), (.3, 38.3))]
    z = 32.85; y0 = y+1.05; B.lathe([(1.42, 0), (1.42, .6), (1.34, .65), (1.34, 1.3)], 0, y0, z, 'y', 52, 'grey'); y1 = 18.0; o = [(0, 31.3), (1.1, 31.35), (1.5, 31.95), (1.52, 33.2), (1.0, 34.35), (0, 34.47)]; h = lambda f, v: [(x*f, v, z+(c-z)*f) for x, c in mirror(o)]; B.loft([h(.96, y1), h(1, y1+.08), h(1, y1+1.5), h(.97, y1+1.6), h(.45, y1+1.95)], 'grey', caps=True); B.tube(h(1.003, y1+1.5), .03, 5, 'grey', closed=True)
    for s in S2_: B.lathe([(.55, 0), (.55, .12), (.42, .2), (.34, .25), (.34, 1.35), (.42, 1.4), (.42, 1.85), (.34, 1.92), (0, 1.92)], s*1.4, 18.85, 33.1, 'x' if s > 0 else '-x', 26, 'grey'); B.box(.3, .24, .3, s*3.0, 18.85, 33.5, .04, 'dark')
    B.lathe([(.2, 0), (.2, .32), (.3, .36), (.28, .58), (0, .68)], 0, y1+1.88, 32.9, 'y', 20, 'grey'); ladder(B, .4, y0+.1, y1+1.5, 31.3, 'z-')


# ---- her tower ----------------------------------------------------------------------------------------------------------------------------------
TL = [(0, 15.05), (1.5, 15.15), (2.35, 16.1), (2.95, 17.9), (3.25, 20.2), (3.2, 22.6), (2.75, 24.6), (1.9, 25.95), (1.6, 26.12), (0, 26.3)]
def egg(hw, za, zf, n=60, p=2.25):
    "a tall oval outline, round each end"
    c, l = (za+zf)/2, (zf-za)/2; f = lambda t: math.copysign(abs(t)**(2/p), t); return [(hw*f(math.cos(2*pi*i/n)), c+l*f(math.sin(2*pi*i/n))) for i in range(n)]
def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 26; t = mirror(smooth(TL, 3, 30)); B.prism(t, R1-.02, L2, 'grey', bottom=False, top=False); B.tube(at_(t, R1+.05), .05, 6, 'grey', closed=True); beads(B, [(x*1.002, z) for x, z in t], (15.6, 17.1, 18.4)); q = TL[1:-1]
    along(B, q, 18.6, (.3, .52)); along(B, q, 16.9, (.2, .46, .58)); along(B, q, 15.2, (.14, .3, .42, .7, .84)); [B.tube([(s*3.02, R1, 18.1), (s*3.02, L2-.2, 18.1)], .04, 6, 'grey') for s in S2_]; ladder(B, 1.72, R1+.1, L2, 26.06, 'z+'); [B.door(s*3.27, R1+.05, 21.0, X_(s), .74, 1.75) for s in S2_]
    # the gallery: planked, hung out round the tower, out to a round stand each side for a covered sight, and aft to the mast's shelf
    sx, sz, sr = 5.35, 18.35, 1.25; g = [(1.5, 13.3), (2.6, 15.3), (4.1, 17.3)]+arc(sx, sz, sr, math.radians(212), math.radians(-32), 26)+[(4.25, 20.2), (3.9, 22.2)]; m = [(0, 13.3)]+g+[(0, 22.2)]; deck_(B, mirror(m), L2+.14, .2, 'wood')
    for s in S2_:
        rail_(B, M_([(1.45, 13.4)]+g[1:3], s), L2+.14, 1.0, .9); rail_(B, M_(g[-3:], s), L2+.14, 1.0, .9); B.lathe([(0, L2-.1), (sr-.25, L2-.1), (sr, L2+.05), (sr, L2+1.0), (sr-.1, L2+1.06), (0, L2+1.06)], s*sx, 0, sz, 'y', 44, 'grey'); hood(B, s*sx, L2+1.0, sz, s*.5)
        for z, x in ((16.3, 2.5), (18.4, 3.0), (20.6, 3.25)): solid(B, [(s*x, L2, z-.04), (s*(x+1.15), L2, z-.04), (s*x, L2-.9, z-.04), (s*x, L2, z+.04), (s*(x+1.15), L2, z+.04), (s*x, L2-.9, z+.04)], [(0, 1, 2), (3, 5, 4), (0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 5, 3)])
    # the shelf the pole mast stands on, and the knee under it
    sh = mirror([(0, 12.3), (1.1, 12.35), (1.75, 12.9), (1.8, 14.4), (1.5, 15.4), (0, 15.4)]); deck_(B, sh, L2+.16, .22, 'deck'); rail_(B, M_([(1.5, 15.3), (1.7, 14.4), (1.65, 12.95), (1.05, 12.45), (-1.05, 12.45), (-1.65, 12.95), (-1.7, 14.4), (-1.5, 15.3)], 1), L2+.16, 1.0, .8); [B.side([(15.3, L2-.02), (12.5, L2-.02), (12.5, L2-.35), (13.6, L2-.9), (14.3, L2-2.2), (15.3, L2-2.4)], .1, s*.75, mat='grey') for s in S2_]
    bridge_(B)
    # the upper trunk
    u = egg(2.92, 16.45, 24.0); B.prism(u, L2, 28.1, 'grey', bottom=False, top=False); B.tube(at_(u, L2+.2), .05, 6, 'grey', closed=True); beads(B, [(x*1.002, z) for x, z in u], (21.2, 22.9, 26.0, 27.2))
    for s in S2_:
        for v, z in ((27.5, 22.9), (26.6, 19.4), (25.9, 22.2), (23.6, 21.2), (23.4, 18.0), (21.0, 17.6), (27.0, 17.6)): c, l = 20.2, 3.78; x = 2.92*(1-abs((z-c)/l)**2.25)**(1/2.25); B.push(T(s*(x+.01), v, z) @ RY(s*math.atan2(1, (z-c)*.35)) if False else T(s*(x+.0), v, z) @ RY(s*(pi/2-math.atan((z-c)*.28)))); B.port(0, 0, 0, 'z+', .17); B.pop()
        ladder(B, s*.55, L2+.3, 27.9, 16.45, 'z-') if s > 0 else None; [B.box(.3, 1.35, .5, s*2.95, 25.2, z, .04, 'grey') for z in (21.9, 20.6, 19.9)]; B.door(s*2.96, 24.5, 21.1, X_(s), .66, 1.5)
    # the round platform: the lamp's stage before, a lower round stand each side for a 2 cm twin, a walk aft about the trunk
    y = 24.4; x3, z3, _, _ = GUNS['aa20z'][2]; rim = [(0, 15.5), (1.6, 15.7), (3.0, 17.3), (3.7, 19.6), (4.5, 21.45)]+arc(x3, z3, 1.72, math.radians(150), math.radians(-12), 30); w = rim+[(2.9, 25.2), (0, 25.2)]; deck_(B, mirror(w), y, .16, 'deck'); k = lambda f, v: [(x*f, v, 20.4+(z-20.4)*f) for x, z in mirror(w)]; B.loft([k(.74, y-.75), k(.9, y-.42), k(.985, y-.14)], 'grey', caps=False)
    rail_(B, [(x*.985, z) for x, z in both(rim[1:])[::-1]] if False else M_(rim[1:], 1), y, 1.0, 1.0); rail_(B, M_(rim[1:], -1), y, 1.0, 1.0); [B.lathe([(.62, 0), (.62, .06), (0, .06)], s*x3, y, z3, 'y', 28, 'grey') for s in S2_]
    yl = 25.45; ls = [(2.2, 22.6), (2.3, 24.0)]+[(2.3*math.cos(t), 25.2+2.6*math.sin(t)) for t in [lerp(-.1, pi/2, i/18) for i in range(18)]]; f = mirror([(0, 22.6)]+ls+[(0, 27.8)]); deck_(B, f, yl, .14, 'deck'); k = lambda s_, v: [(x*s_, v, 23.0+(z-23.0)*s_) for x, z in f]; B.loft([k(.5, yl-1.0), k(.75, yl-.5), k(.97, yl-.12)], 'grey', caps=False); rail_(B, both(ls[1:]), yl, 1.0, .8); LAMPS.append((0, yl, 25.9, 0))
    # her foretop: a deep band, bowed before, drawn in at a shoulder, its horns run aft to the mast
    G = smooth([(.35, 14.05), (1.9, 15.6), (3.5, 17.2), (4.15, 18.7), (4.1, 20.4), (3.2, 21.7), (2.85, 22.9), (2.75, 24.0), (2.1, 25.2), (1.0, 25.75), (0, 25.85)], 3, 70); y0, y1 = 28.05, 29.45
    low = lambda x, z: y0+max(0, (17.6-z)*.28); fl = mirror([(0, 16.2), (2.55, 16.2)]+[a for a in G if a[1] > 16.3]); B.prism(fl, y0+.35, y0+.5, 'wood', bottom=True); B.loft([[(x*.8, y0-.3, 20.4+(z-20.4)*.84) for x, z in fl], [(x*.985, y0+.02, 20.4+(z-20.4)*.985) for x, z in fl], [(x*.99, y0+.36, 20.4+(z-20.4)*.99) for x, z in fl]], 'grey', caps=True)
    for s in S2_: q = M_(G, s); B.wall(q if s < 0 else q[::-1], low, lambda x, z: y1, .09); B.tube([(a, y1, b) for a, b in q], .06, 7, 'dark'); B.tube([(a, low(a, b), b) for a, b in q], .05, 6, 'grey'); [B.lathe([(.2, -.03), (.26, -.03), (.26, .03), (.2, .03)], s*x, 29.0, z, 'x', 20, 'grey') for x, z in ((1.2, 14.9), (1.85, 15.55))]; [B.beam((s*x, y0+.5, z), (s*x, y1-.05, z), .07, .09, 'grey') for x, z in ((3.98, 19.0), (3.98, 20.2), (3.25, 17.2))]
    h = mirror([(0, 18.3), (2.0, 18.3), (2.35, 18.6), (2.5, 19.6), (2.5, 22.2)]+[(2.5*math.cos(t), 22.2+1.5*math.sin(t)) for t in [pi/2*i/16 for i in range(1, 16)]]+[(0, 23.7)]); B.prism(h, y0+.5, 30.25, 'grey', bottom=False, top=False); B.loft([at_(h, 30.25), [(x*.985, 30.33, 21+(z-21)*.985) for x, z in h], [(x*.5, 30.36, 21+(z-21)*.5) for x, z in h]], 'deck', caps=True); B.tube(at_(h, 30.25), .05, 6, 'grey', closed=True); B.tube(at_(h, y0+.55), .04, 5, 'grey', closed=True)
    for s in S2_:
        for a, v in ((.35, 29.75), (1.0, 29.75)): B.push(T(s*2.5*math.sin(a), v, 22.2+1.51*math.cos(a)) @ RY(s*a)); B.cube(.5, .1, .05, 0, 0, 0, 'black'); B.pop()
        B.push(T(s*2.51, 29.75, 20.6) @ RY(s*pi/2)); B.cube(.5, .1, .05, 0, 0, 0, 'black'); B.pop(); ladder(B, s*1.3, y0+.6, 30.2, 18.3, 'z-')
        for x, z in ((1.9, 24.4), (3.2, 21.0), (3.6, 19.4), (2.9, 17.5)): box_(B, s*x, y0+.5, z, .5, .8, .45)
        B.lathe([(.26, 0), (.22, .4), (.3, .46), (.26, .66), (0, .7)], s*1.75, 30.34, 22.5, 'y', 16, 'grey'); box_(B, s*.9, 30.34, 23.0, .35, .45, .35); B.lathe([(.26, 0), (.22, .4), (.3, .46), (.26, .66), (0, .7)], s*1.9, 30.34, 19.2, 'y', 16, 'grey')
    finder_(B, 30.3, 20.5)
    # the pole mast abaft it, raked a hair aft
    at = lambda v: Vector((0, v, 13.45+.02*(v-20))); n = 12; rr = lambda v: lerp(.3, .13, (v-19.8)/18.7)
    B.loft([[tuple(at(v)+Vector((rr(v)*math.cos(t), 0, rr(v)*math.sin(t)))) for t in [-2*pi*j/18 for j in range(18)]] for v in [lerp(19.8, 38.5, i/n) for i in range(n+1)]], 'grey', caps=True); B.lathe([(.55, 0), (.55, .1), (.4, .3), (.34, .8), (0, .8)], 0, L2+.15, 13.45, 'y', 22, 'grey'); B.lathe([(.42, -.08), (.46, 0), (.42, .08)], 0, 29.1, at(29).z, 'y', 20, 'grey')
    for v, w, r in ((33.6, 4.75, .1), (35.8, 4.75, .085)):
        z = at(v).z+.2; B.tube([(-w, v, z), (-w*.5, v, z), (0, v, z), (w*.5, v, z), (w, v, z)], r, 10, 'grey'); [B.rod((s*w*.98, v, z), (s*w*.9, v-.8, z), .02, 5, 'rail') for s in S2_]; B.rod((-w*.9, v-.8, z), (w*.9, v-.8, z), .02, 5, 'rail'); B.box(.5, .24, .5, 0, v, z-.1, .04, 'grey'); [B.rod((s*w*t_, v, z), (s*w*t_, v-.8, z), .012, 4, 'rail') for s in S2_ for t_ in (.25, .5, .72)]
    for e in (-.17, .17): B.tube([tuple(at(v)+Vector((e, 0, -.42))) for v in (L2+.6, 37.6)], .022, 5, 'rail')
    for i in range(52): c = at(L2+.7+.33*i)+Vector((0, 0, -.42)); B.rod((c.x-.17, c.y, c.z), (c.x+.17, c.y, c.z), .018, 4, 'rail')
    for v in (25.3,): [B.rod((s*1.5, 24.4, 15.9), (0, v, at(v).z), .06, 7, 'grey') for s in S2_]
def hood(B, x, y, z, turn=0.0):
    "a covered sight: a flat-sided box with a rounded crown, three dark straps of openings over it, an eyepiece at each side"
    with B.at(T(x, y, z) @ RY(turn)):
        h = [(-.72, 0), (-.74, .55), (-.58, .9), (-.28, 1.05), (.3, 1.05), (.6, .9), (.76, .55), (.74, 0)]; B.side(h, 1.5, 0, mat='grey')
        for e in (-.42, 0, .42): B.side([(a*1.012, .03+b*1.008) for a, b in h], .1 if e else .04, e, mat='black' if e else 'grey')
        for s in S2_: B.lathe([(.2, 0), (.2, .22), (.14, .26), (.14, .44), (0, .44)], s*.74, .5, .1, 'x' if s > 0 else '-x', 16, 'grey')
def finder_(B, y, z):
    "her main director: a drum, a stout neck, the long body of the finder out both ways from it narrowing to its tubes; a flat plate over the neck with a square tower on it and the lookout's round head on that; the radar's two mattresses before"
    B.lathe([(1.22, 0), (1.22, .42), (1.14, .48), (.95, .48), (.95, 2.1)], 0, y, z, 'y', 56, 'grey'); B.tube([(1.22*math.sin(2*pi*i/56), y+.44, z+1.22*math.cos(2*pi*i/56)) for i in range(56)], .035, 6, 'grey', closed=True)
    for s in S2_:
        q = [(.3, .62, 1.96, .84), (1.3, .66, 1.94, .8), (3.55, .92, 1.8, .5), (3.68, .98, 1.74, .44)]; R = [[(s*x, y+a, z-w), (s*x, y+b-.34, z-w), (s*x, y+b, z-w*.5), (s*x, y+b, z+w*.5), (s*x, y+b-.34, z+w), (s*x, y+a, z+w)] for x, a, b, w in q]; body(B, R)
        B.lathe([(.34, 0), (.34, .12), (.2, .2), (.19, 1.75), (.27, 1.8), (.27, 2.25), (.2, 2.32), (0, 2.32)], s*3.64, y+1.38, z, 'x' if s > 0 else '-x', 26, 'grey'); [B.lathe([(.16, 0), (.16, .06), (.1, .07), (0, .07)], s*5.66, y+1.38, z+e*.24, 'z' if e > 0 else '-z', 16, 'dark') for e in S2_]
        for e in S2_:
            for x, v in ((1.55, .95), (2.0, .98), (2.75, 1.05), (1.7, 1.42), (2.35, 1.42), (2.95, 1.4)): w = lerp(.8, .5, (x-1.3)/2.25); eye(B, s*x, y+v, z+e*(w+.005), 0 if e > 0 else pi, .1)
        q = [(.9, 2.12), (3.5, 1.96), (5.9, 1.86), (5.98, 1.35), (5.9, .9), (3.5, .62)]; [B.tube([(s*a, y+b, z+e*.5) for a, b in q], .02, 5, 'rail') for e in S2_]; [B.rod((s*a, y+.62, z+e*.5), (s*a, y+1.95, z+e*.5), .02, 5, 'rail') for a in (3.9, 4.9) for e in S2_]; B.box(1.5, .06, 1.0, s*3.0, y+.6, z, .02, 'deck'); [B.rod((s*3.6, y+.62, z+e*.44), (s*3.5, y+.98, z+e*.4), .03, 6, 'grey') for e in S2_]
    yp = y+2.1; o = lambda k, v: [(a*k, v, z+b*k) for a, b in ((1.3, -1.15), (1.35, 1.0), (1.0, 1.4), (-1.0, 1.4), (-1.35, 1.0), (-1.3, -1.15))]; B.loft([o(.94, yp-.06), o(1, yp), o(1, yp+.08), o(.97, yp+.12)], 'grey', caps=True)
    b = [(-1.06, z-1.0), (1.06, z-1.0), (1.06, z+1.02), (-1.06, z+1.02)]; c = lambda k, v: [(a*k, v, z+(q-z)*k) for a, q in b]; B.loft([c(1, yp+.1), c(1, yp+1.78), c(.97, yp+1.84)], 'grey', caps=True); B.tube([(a, yp+1.8, q) for a, q in b], .035, 6, 'grey', closed=True); B.tube([(a, yp+.14, q) for a, q in b], .04, 6, 'grey', closed=True)
    B.lathe([(.58, 0), (.58, .66), (.66, .68), (.66, .76), (.58, .78), (.58, 1.24), (.5, 1.3), (0, 1.32)], 0, yp+1.82, z-.1, 'y', 40, 'grey'); [(B.push(T(.585*math.sin(t), yp+2.84, z-.1+.585*math.cos(t)) @ RY(t)), B.cube(.3, .17, .03, 0, 0, 0, 'black'), B.cube(.36, .03, .05, 0, .1, .01, 'grey'), B.pop()) for t in [2*pi*i/8 for i in range(8)]]; B.box(.3, .95, .3, -.62, yp+2.3, z+.2, .04, 'grey')
    grid(B, 0, yp+.98, z+1.5, 3.9, 1.75, 11, 7); grid(B, 0, yp-1.1, z+1.32, 3.3, 1.7, 10, 4); [B.beam((s*.8, v, z+1.0), (s*.8, v, z+1.48), .08, .1, 'grey') for s in S2_ for v in (yp+.4, yp+1.5)]; [B.beam((s*.7, v, z+.6), (s*.7, v, z+1.3), .08, .1, 'grey') for s in S2_ for v in (yp-.5, yp-1.45)]
    for s in S2_: grid(B, s*1.14, yp+1.0, z+.05, .95, .95, 3, 3, s*pi/2); B.rungs(s*.8, yp+.15, yp+1.75, z+1.03, 'z+', .3, .3, .07)
    grid(B, 0, yp+1.0, z-1.08, 1.0, 1.0, 3, 3, pi); B.rungs(.3, y+.5, yp, z+.93, 'z+', .3, .3, .09); B.rod((0, yp+3.1, z-.1), (0, yp+3.35, z-.1), .03, 6, 'grey'); [B.beam((-.33, yp+v, z-.1), (.33, yp+v, z-.1), .03, .03, 'dark') for v in (3.35, 3.55, 3.75, 3.98)]; [B.beam((e, yp+3.35, z-.1), (e, yp+3.98, z-.1), .03, .03, 'dark') for e in (-.33, -.11, .11, .33)]
def bridge_(B):
    "the admiral's bridge across the tower's front: a room of square windows, a walk outside each side of it in a deep plated skirt"
    yf = 20.0; roof = [(0, 21.5), (3.25, 21.5), (3.15, 24.1), (2.62, 27.35), (0, 27.7)]; room = [(3.15, 24.1), (2.62, 27.35), (0, 27.7)]; sk = [(3.9, 21.6), (4.72, 26.3), (2.7, 27.4), (0, 27.74)]; m = mirror([(0, 21.6)]+sk)
    k = lambda f, v: [(x*f, v, 24.5+(z-24.5)*f) for x, z in m]; B.loft([k(.8, L2-.35), k(.96, L2-.12), k(1, L2+.05), k(1, yf-.1)], 'grey', caps=False); deck_(B, m, yf, .14, 'deck'); B.add(k(.8, L2-.35), [tuple(range(len(m)))], 'grey')
    for s in S2_: q = M_(sk, s); B.wall(q if s < 0 else q[::-1], L2+.02, lambda x, z: 21.0 if abs(x) > .01 or 1 else 21.0, .09); B.tube(at_(q, 21.0), .055, 7, 'grey'); B.tube(at_(q, L2+.05), .04, 6, 'grey')
    y0, y1 = 21.28, 21.98; glazed(B, both(room), yf, y0, y1, RB-.05, pitch=.9, inside=(0, 24), th=.12, mull=.34); g_ = [(3.0, 24.1), (2.48, 27.2), (0, 27.54)]; B.wall(both(g_), y0-.05, y1+.05, .03, 'glass'); B.prism(mirror([(0, 23.95), (3.17, 23.95), (3.17, 24.1), (0, 24.1)]), yf, RB-.05, 'grey'); deck_(B, mirror(roof), RB, .14, 'deck')
    for s in S2_:
        a, b = room[0], room[1]; [pane(B, s*lerp(a[0], b[0], t), (y0+y1)/2, lerp(a[1], b[1], t), s*(pi/2-math.atan2(.53, 3.25)), .56, .7, d) for t, d in ((.125, 0), (.375, 1), (.625, 0), (.875, 1))]; rail_(B, M_([(3.1, 21.6), (3.05, 24.1), (2.55, 27.25)]+([(0, 27.6)]), s), RB, 1.0, .9)
        c = M_([(3.25, 19.5), (3.3, 21.0), (3.3, 23.95), (2.6, 23.95)], s); B.prism(M_([(0, 17.6), (2.6, 17.9), (3.3, 19.4), (3.3, 23.95), (0, 23.95)], s), L2+.1, RB-.05, 'grey', bottom=False, top=False); deck_(B, M_([(0, 17.5), (2.65, 17.8), (3.4, 19.35), (3.4, 23.95), (0, 23.95)], s), RB-.02, .12, 'deck'); rail_(B, M_([(2.6, 17.9), (3.3, 19.4), (3.3, 21.5)], s), RB-.02, 1.0, 1.0); eye(B, s*3.31, 21.3, 21.4, s*pi/2, .19); B.door(s*3.31, L2+.2, 22.9, X_(s), .7, 1.7); ladder(B, s*3.3, L2+.3, RB-.1, 19.9, X_(s))
        for x, z, l in ((1.1, 26.15, .95), (2.5, 24.3, .9)): solid(B, [(s*x-.05, L2-.2, z), (s*x-.05, L2-.2, z+l), (s*x-.05, L2-1.2, z), (s*x+.05, L2-.2, z), (s*x+.05, L2-.2, z+l), (s*x+.05, L2-1.2, z)], [(0, 1, 2), (3, 5, 4), (0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 5, 3)])
        B.lathe([(.12, 0), (.14, .5), (.34, .8), (.34, .84), (.1, .5)], s*3.2, 20.9, 27.3, 'z', 18, 'grey') if False else None
    for i in range(6): x = lerp(-2.25, 2.25, i/5); pane(B, x, (y0+y1)/2, 27.7-.1336*abs(x), -math.copysign(-.13, x), .54, .7, i in (1, 4))
    B.lathe([(0, 0), (1.15, 0), (1.15, .5), (1.2, .56), (1.2, .64), (1.05, .7), (0, .7)], 0, RB, 26.2, 'y', 44, 'grey'); hood(B, 0, RB+.7, 26.2)


# ---- ball directors, boats, cranes ------------------------------------------------------------------------------------------------------------
def ball(p, x, y0, yc, z, r=1.6, rs=.98):
    "a smooth ball on a plain stalk, a girdle under it; a finder's eye standing out of a notch each side, the spike on its crown"
    s = 1 if x > 0 else -1; p.lathe([(rs+.25, y0), (rs+.22, y0+.14), (rs, y0+.3), (rs, yc-1.75), (rs+.14, yc-1.65), (rs+.2, yc-1.42), (rs+.2, yc-1.1), (rs-.1, yc-1.1)], x, 0, z, 'y', 44, 'grey'); a0 = -math.acos((rs+.15)/r); p.lathe([(r*math.cos(a), yc+r*math.sin(a)) for a in [lerp(a0, pi/2-.001, i/30) for i in range(31)]], x, 0, z, 'y', 64, 'grey'); p.tube([(x+1.24*math.sin(2*pi*k/48), yc-1.06, z+1.24*math.cos(2*pi*k/48)) for k in range(48)], .045, 6, 'grey', closed=True)
    for e in S2_:
        p.lathe([(.3, 0), (.3, .5), (.24, .55), (.24, .8), (.18, .82), (0, .78)], x+e*(r-.42), yc+.45, z, 'x' if e > 0 else '-x', 24, 'grey')
        V = [(x+e*(r+.0), yc+.42, z+.0), (x+e*(r-.12), yc+.16, z+.85), (x+e*(r-.12), yc+.16, z-.85), (x+e*(r*.55), yc+.16, z)]; p.tube([V[2], (x+e*(r+.03), yc+.13, z-.4), (x+e*(r+.07), yc+.12, z), (x+e*(r+.03), yc+.13, z+.4), V[1]], .045, 6, 'grey')
    p.lathe([(.1, 0), (.09, .2), (.03, .3), (.02, .5), (0, .5)], x, yc+r-.03, z-.3, 'y', 10, 'grey'); p.rungs(x, y0+.3, yc-2.0, z-rs, 'z-', .4, .33, .12); p.box(.35, .5, .3, x+s*(rs+.1), yc-3.0, z+.3, .05, 'grey')
def boats(out):
    A = P('Boats'); out.append(A); A.crease = 32; on = MD
    for s in S2_:
        ball(A, s*4.95, D2-.06, 16.25, 12.0); ball(A, s*3.97, D2-.06, 16.34, -32.5)
        for z, zz, v in ((5.0, 9.3, 12.35), (-20.0, 7.6, 12.45)):
            for x, k, d in ((6.05, 1.0, 0), (4.35, .86, .5)):
                motorboat(A, s*x, v+(.25 if d else 0), z+d, zz*k, 2.3*k, 1.35*k)
                for f in (-.27, 0, .24): A.beam((s*(x-.8), v-.08+(.25 if d else 0), z+d+zz*f*k), (s*(x+.8), v-.08+(.25 if d else 0), z+d+zz*f*k), .16, .16, 'grey'); A.rod((s*(x+.72), v-1.5, z+d+zz*f*k), (s*(x+.72), v+.35, z+d+zz*f*k), .07, 8, 'grey'); A.rod((s*(x-.72), v-.75, z+d+zz*f*k), (s*(x-.72), v+.35, z+d+zz*f*k), .07, 8, 'grey')
        # her pulling boats along the deck's edge, either side of the gangway; the smoke floats and a hatch between
        for z in (-2.35, -16.5): x = 16.35; v = on(x, z); A.whaleboat(s*x, v+.72, z, 6.9, 1.75, .95, yaw=0, cover=False, gripes=(-2.0, 2.0), mat='white'); [A.side([(z+e-.09, v), (z+e+.09, v), (z+e+.07, v+.8), (z+e-.07, v+.8)], 1.35, s*x, mat='grey') for e in (-1.9, 1.9)]
        for z in (-7.3, -8.75): v = on(16.9, z); A.lathe([(.38, 0), (.38, .04), (.36, .08), (.36, .84), (.38, .88), (.38, .94), (0, .94)], s*16.9, v, z, 'y', 22, 'dark'); [A.ring(.37, .03, s*16.9, v+e, z, 'y', 22, 5, 'dark') for e in (.3, .6)]
        v = on(17, -10.6); A.box(.9, .22, 1.6, s*17.2, v+.1, -10.6, .04, 'grey'); [A.lathe([(.16, 0), (.16, .5), (.2, .54), (0, .6)], s*17.2, v+.1, -10.6+e, 'y', 14, 'grey') for e in (-.45, .45)]
def cranes(out):
    C = P('Cranes'); out.append(C); C.crease = 30
    for s in S2_:
        x, z = 9.1, 2.2; C.lathe([(.85, 0), (.85, .3), (.7, .4), (.7, .8), (0, .8)], s*x, D1, z, 'y', 36, 'grey'); [C.side([(z-1.3, D1+.8), (z+1.0, D1+.8), (z+1.2, D1+1.7), (z+.3, D1+2.2), (z-.9, D1+2.0)], .12, s*x+e, mat='grey') for e in (-.55, .55)]; C.cyl(.34, .95, s*x, D1+1.5, z-.5, 'x', 22, .03, 'dark'); [C.ring(.4, .05, s*x+e, D1+1.5, z-.5, 'x', 24, 6, 'grey') for e in (-.42, .42)]
        H, E = Vector((s*x, D1+1.7, z+.9)), Vector((s*7.6, 14.1, 19.6))
        for e in (-1, 1): a, b = H+Vector((e*.55, 0, 0)), E+Vector((e*.3, 0, 0)); c = a+(b-a)*.55; C.loft([[tuple(p_+Vector((e*w, v*h, 0))) for w, v in ((-.06, -1), (.06, -1), (.06, 1), (-.06, 1))] for p_, h in ((a, .2), (c, .3), (b, .16))], 'grey', caps=True)
        for t in (.12, .3, .5, .7, .9): p_ = H+(E-H)*t; C.beam((p_.x-.5, p_.y, p_.z), (p_.x+.5, p_.y, p_.z), .2, .2, 'grey')
        for t0, t1, k in ((.3, .5, 1), (.5, .7, -1)): a, b = H+(E-H)*t0, H+(E-H)*t1; C.beam((a.x-k*.45, a.y, a.z), (b.x+k*.42, b.y, b.z), .12, .12, 'grey')
        C.lathe([(.36, -.1), (.36, .1), (0, .1)], E.x, E.y, E.z, 'x', 22, 'grey'); C.lathe([(.36, .1), (.36, -.1), (0, -.1)], E.x, E.y, E.z, 'x', 22, 'grey'); [C.tube([(s*x+e, D1+4.3, z-1.3), (E.x+e*.7, E.y+.35, E.z-.2)], .03, 5, 'rail') for e in (-.2, .2)]; [C.beam((s*x+e, D1+1.9, z-.7), (s*x+e*.5, D1+4.3, z-1.3), .14, .16, 'grey') for e in (-.55, .55)]; C.lathe([(.3, -.35), (.3, .35)], s*x, D1+4.3, z-1.3, 'x', 20, 'grey'); [C.beam((s*x+e, D1+1.1, z-1.9), (s*x+e*.5, D1+4.2, z-1.3), .1, .1, 'grey') for e in (-.55, .55)]
        C.box(.3, .5, .3, E.x, E.y-.6, E.z, .05, 'dark'); C.rod((E.x, E.y-.35, E.z), (E.x, E.y, E.z), .03, 6, 'rail'); C.beam((s*7.75, R1-.1, 19.6), (s*7.4, R1-.5, 20.6), .2, .2, 'grey')


# ---- her two funnels and the houses under them --------------------------------------------------------------------------------------------------
def motorboat(p, x, y, z, L_, W_, H_, yaw=0.0, deck='lino', rail=True):
    """one of her motor boats, keel at y: a white hull over dark bottom paint, a long planked foredeck, a wheelhouse with its raked screen, an open cockpit
    with benches down both sides and a short deck over her transom"""
    n, m = 36, 9; h_ = L_/2; us = (0, .12, .26, .42, .43, .55, .7, .85, .94, 1.0)
    def at(t, u):
        k = max(0, (t+.1)/1.1); j = max(0, -t-.1); w = W_/2*(1-.985*k**2.7)*(1-.13*j**2); g = min(1, (u/.55))**.55 if u < .55 else 1+.05*(u-.55)
        g = lerp(g, u**.9, k**2); foot = H_*.55*k**5; return max(.015, w*(g if u else .02)), lerp(foot, H_*(1+.16*k*k+.04*j), u), t*h_-.085*L_*(1-u)**1.3*k**3
    T_ = [lerp(-1, 1, (i/n)) for i in range(n+1)]; edge = lambda t: at(t, 1)
    with p.at(T(x, y, z) @ RY(yaw)):
        for s in S2_:
            V = [(s*a, b, c) for t in T_ for a, b, c in (at(t, u) for u in us)]; w = m+1
            for lo, hi, mat in ((0, 3, 'dark'), (3, m, 'white')): p.add(V, [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if s > 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(lo, hi)], mat)
            p.tube([(s*(edge(t)[0]+.015), edge(t)[1]-.02, edge(t)[2]) for t in T_], .05, 7, deck); p.tube([(s*(at(t, .72)[0]+.01), at(t, .72)[1], at(t, .72)[2]) for t in T_], .028, 5, 'white')
            for t in (.66, .5, .34): a, b, c = at(t, .78); d = math.atan2(at(t-.05, .78)[0]-at(t+.05, .78)[0], .1*h_); p.push(T(s*(a+.012), b, c) @ RY(s*(pi/2-d))); p.lathe([(.13, -.03), (.13, .03), (.085, .035), (.08, .01), (0, .01)], ax='z', seg=18, mat='dark'); p.pop()
        q = [at(-1, u) for u in us]; p.add(q+[(-a, b, c) for a, b, c in q], [(j+1, j, m+1+j, m+2+j) for j in range(m)], 'white')
        # decks: cambered forward, a strip each side of the cockpit, the short one aft
        c0, c1, ins = -.06, -.82, .2; tt = [t for t in T_ if t > c0+.01]
        def plank(ts): p.loft([[(a*q, b+.06*(1-q*q), c) for q in (-1, -.5, 0, .5, 1)]+[(a, b-.04, c), (-a, b-.04, c)] for a, b, c in map(edge, ts)], deck, caps=True)
        plank([c0]+tt); plank([-1, -.94, -.88, c1]); mid = [lerp(c1, c0, i/10) for i in range(11)]
        fl = H_*.42
        for s in S2_:
            o = [edge(t) for t in mid]; I = [(a-ins, b, c) for a, b, c in o]
            for (a, b, c), (d, e, g), (a2, b2, c2), (d2, e2, g2) in zip(o, I, o[1:], I[1:]):
                V = [(s*a, b, c), (s*d, e, g), (s*d2, e2, g2), (s*a2, b2, c2), (s*d, fl, g), (s*d2, fl, g2)]; F = [(0, 3, 2, 1), (1, 2, 5, 4)]; p.add(V, F if s > 0 else [f[::-1] for f in F], deck); p.add([(a_-s*.02, b_, c_) for a_, b_, c_ in V[1:3]+V[4:]], [(0, 1, 3, 2) if s < 0 else (2, 3, 1, 0)], deck)
            p.tube([(s*(a-ins), b+.02, c) for a, b, c in o], .035, 6, deck); r = [(s*(a-ins), c) for a, b, c in o]; p.prism([(r[0][0], r[0][1]+.05), (r[-1][0], r[-1][1]-.05), (r[-1][0]-s*.42, r[-1][1]-.05), (r[0][0]-s*.42, r[0][1]+.05)], fl+.36, fl+.42, 'wood'); [p.cube(.05, .38, .1, s*(a-ins-.38), fl+.18, c, 'wood') for a, b, c in o[2:-1:3]]
        o = [edge(t) for t in mid]; p.add([(s*(a-ins), fl, c) for a, b, c in o for s in S2_], [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] for i in range(10)], 'wood'); p.add([(s*(a-ins), fl, c) for a, b, c in o for s in S2_], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(10)], 'wood')
        for t, d in ((c0, 1), (c1, -1)): a, b, c = edge(t); p.cube(2*(a-ins), b-fl, .05, 0, (b+fl)/2, c+d*.0, deck)
        for t in (-.3, -.55): a, b, c = edge(t); p.cube(2*(a-ins)-.1, .05, .26, 0, fl+.55, c, 'wood')
        # the wheelhouse: raked screen of three panes, a window a side, a cambered roof that runs aft over the well
        zf, za = .3*h_, -.1*h_; wf, wa = edge(.3)[0]*.68, edge(-.1)[0]-.26; y0 = H_*1.0; y1 = H_+.92; zt = zf-.34; sill, head = y0+.42, y1-.12
        for s in S2_:
            p.add([(s*wf, y0, zf), (s*wa, y0, za), (s*wa*.97, sill, za), (s*wf*.97, sill, lerp(zf, zt, .46))], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], deck); p.add([(s*wf*.97, sill, lerp(zf, zt, .46)), (s*wa*.97, sill, za), (s*wa*.94, head, za), (s*wf*.94, head, lerp(zf, zt, .87))], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], 'glass')
            for a, b in ((0, 1), (.5, .5), (1, 0)): p.tube([(s*lerp(wf, wa, a)*.975, sill, lerp(lerp(zf, zt, .46), za, a)), (s*lerp(wf, wa, a)*.945, head, lerp(lerp(zf, zt, .87), za, a))], .035, 6, deck)
            p.tube([(s*wf*.975, sill, lerp(zf, zt, .46)), (s*wa*.975, sill, za)], .03, 6, deck); p.cube(.06, y1-fl, .08, s*wa*.95, (y1+fl)/2, za, deck)
        fr = lambda k, v: [(-wf*k, v, lerp(zf, zt, (v-y0)/(y1-y0))), (wf*k, v, lerp(zf, zt, (v-y0)/(y1-y0)))]; a, b, c = fr(1, y0), fr(.97, sill), fr(.94, head); p.add([a[0], a[1], b[1], b[0]], [(0, 1, 2, 3)], deck); p.add([b[0], b[1], c[1], c[0]], [(0, 1, 2, 3)], 'glass'); [p.tube([(wf*.97*e, sill, b[0][2]+.01), (wf*.94*e, head, c[0][2]+.01)], .03, 6, deck) for e in (-1, -.34, .34, 1)]; p.tube([tuple(v) for v in b], .03, 6, deck)
        p.loft([[(lerp(wf, wa, t)*1.0*e, y1-.12+.16*(1-abs(e)**2.4), lerp(zt+.1, za-.25, t)) for e in (-1, -.8, -.5, 0, .5, .8, 1)]+[(lerp(wf, wa, t)*e, y1-.18, lerp(zt+.1, za-.25, t)) for e in (1, -1)] for t in (0, .5, 1)], deck, caps=True)
        # cleats, the ring of rail on the foredeck, lamp, flagstaff socket
        if rail: q = [(s*edge(t)[0]*k, edge(t)[1]+.34, edge(t)[2]) for s, t, k in ((1, .36, .72), (1, .55, .72), (1, .74, .66), (-1, .74, .66), (-1, .55, .72), (-1, .36, .72))]; p.tube(q, .022, 6, 'rail'); [p.rod((a, b-.32, c), (a, b, c), .018, 5, 'rail') for a, b, c in q]
        for s in S2_: [(p.cube(.07, .08, .3, s*edge(t)[0]*.8, edge(t)[1]+.08, edge(t)[2], 'rail')) for t in (.84, -.93)]
        p.lathe([(.11, 0), (.11, .16), (.06, .22), (0, .22)], 0, H_*1.06, .42*h_, 'y', 14, 'grey'); p.box(.5, .1, .5, 0, H_*1.08, .56*h_, .03, deck); p.cube(.05, H_*.9, .5, 0, H_*.42, -h_-.22, 'dark') if False else None
def smokes(A, F, foot, yl, yc0, yc1, cap, pipes=False):
    "an oval trunk through the rings of its foot; a pale lip that stands out a little with short round vents on it; the slanted cap inside that, open, its braces deep in it"
    z, a, b = F; n = 88; sq = .1; top = foot[-1][0]
    stack(A, foot+[(lerp(top, yl-.3, k/6), a, b, 0) for k in range(1, 7)], z, sq=sq, n=n, caps=False); [hoop(A, a+.01, b+.01, z, v, .028, sq) for v in (14.2, 15.6, 17.0, 19.0, 20.5) if v > top]
    stack(A, [(yl-.34, a, b, 0), (yl-.22, a+.16, b+.16, 0), (yl, a+.2, b+.2, 0), (yl+.05, a+.14, b+.14, 0), (yl+.07, a-.75, b-.85, 0)], z, 'white', sq=sq, n=n, caps=False)
    zc, ca, cb = cap; o = oval_(a-.12, b-.12, z, sq, 46)
    for i, (x, c) in enumerate(o):
        if i % 5 in (0, 3): h = .62 if i % 3 else .42; A.lathe([(.16, 0), (.16, h), (.13, h), (.13, h-.1), (0, h-.1)], x*.96, yl+.03, z+(c-z)*.96, 'y', 14, 'grey')
    tp = lambda c: lerp(yc1, yc0, min(1, max(0, (c-(zc-cb))/(2*cb)))); q = oval_(ca, cb, zc, .12, n); i_ = oval_(ca-.07, cb-.07, zc, .12, n)
    A.loft([at_(q, yl), [(x, tp(c), c) for x, c in q], [(x, tp(c), c) for x, c in i_], at_(i_, yl-1.6)], 'dark', caps=False); A.tube([(x, tp(c), c) for x, c in q], .05, 6, 'dark', closed=True); A.tube([(x*1.005, lerp(yl, tp(c), .45), c) for x, c in q], .025, 5, 'dark', closed=True); A.add(at_(i_, yl-1.5), [tuple(range(len(i_)))], 'black')
    lid = yl+.12 if pipes else None
    if pipes:
        A.prism([(x, c) for x, c in oval_(ca-.08, cb-.08, zc, .12, n)], lid-.06, lid, 'dark')
        for x, c in ((.95, zc+1.15), (-.95, zc+1.15), (.95, zc-1.35), (-.95, zc-1.35)): d = Vector((0, .88, -.47)); p0 = Vector((x, lid-.1, c)); A.tube([tuple(p0), tuple(p0+d*1.75)], .42, 26, 'dark', caps=False) if False else A.loft([[tuple(p0+d*h+Vector((r*math.cos(t), r*.47*math.sin(t)*1, r*.88*math.sin(t)))) for t in [-2*pi*j/26 for j in range(26)]] for h, r in ((0, .44), (1.7, .44), (1.7, .37), (.2, .37))], 'dark', caps=False); A.add([tuple(p0+d*.9+Vector((.38*math.cos(t), .38*.47*math.sin(t), .38*.88*math.sin(t)))) for t in [-2*pi*j/20 for j in range(20)]], [tuple(range(20))], 'black')
    else:
        v = yl+.15
        for c in (zc-cb*.45, zc, zc+cb*.45): w = ca*(1-abs((c-zc)/cb)**2.1)**.48-.05; A.beam((-w, v, c), (w, v, c), .07, .3, 'dark')
        h = cb-.1; A.beam((0, v, zc-h), (0, v, zc+h), .07, .3, 'dark')
def roofed(A, x, y0, ye, xr, yr, za, zf):
    "a house with a flat crown and white slopes to each side"
    o = mirror([(0, za), (x, za), (x, zf), (0, zf)]); A.prism(o, y0, ye, 'grey', bottom=False, top=False); A.tube(at_(o, y0+.05), .05, 6, 'grey', closed=True)
    R = [[(x, ye, z), (xr, yr, z), (-xr, yr, z), (-x, ye, z), (-x+.08, ye-.02, z), (x-.08, ye-.02, z)] for z in (za, zf)]; A.loft(R, 'grey', caps=True); [A.tube([(s*x, ye, za), (s*x, ye, zf)], .05, 6, 'grey') for s in S2_]
def stand2(A, x, z, y, s, r=1.72):
    A.lathe([(0, y-.75), (.9, y-.7), (1.4, y-.42), (r, y-.1), (r, y), (0, y)], s*x, 0, z, 'y', 44, 'grey'); A.lathe([(r-.05, y), (0, y+.01)], s*x, 0, z, 'y', 44, 'deck'); A.lathe([(.62, 0), (.62, .06), (0, .06)], s*x, y, z, 'y', 28, 'grey')
def funnels(out):
    A = P('Funnel_Fore'); out.append(A); A.crease = 34; z, a, b = F1
    # the deck between her bridge and the funnel, its house, the launches' white slopes
    m = mirror([(0, -1.2), (6.3, -1.2), (6.35, 9.0), (6.1, 13.0), (5.2, 17.5), (0, 17.5)]); A.prism(m, D1-.02, D2-.1, 'grey', bottom=False, top=False); deck_(A, m, D2, .16, 'wood'); A.tube(at_(m, D1+.05), .05, 6, 'grey', closed=True); roofed(A, 6.3, D2-.02, 10.95, 3.4, 12.1, -1.1, 9.3); A.prism(mirror([(0, -3.0), (4.7, -3.0), (4.7, -.6), (0, -.6)]), D1-.02, 12.5, 'grey', bottom=False, top=False); q = mirror([(0, -3.05), (4.75, -3.05), (4.75, -.6), (0, -.6)]); deck_(A, q, 12.6, .12, 'deck'); rail_(A, [(4.65, -.7), (4.65, -2.95), (-4.65, -2.95), (-4.65, -.7)], 12.6, 1.0, 1.2); [A.tube([(s*4.3, D1, -3.06), (s*4.3, 12.5, -3.06)], .04, 6, 'grey') for s in S2_]; A.door(1.2, D1+.1, -3.02, 'z-', .74, 1.75); ladder(A, 2.8, D1+.3, 12.5, -3.02, 'z-')
    # its foot swept forward in a long white skirt
    R = [(D2-.03, 3.85, 12.5), (10.9, 3.72, 12.1), (11.9, 3.55, 11.45), (12.35, 3.45, 11.1), (12.75, 3.3, 10.4), (13.3, 3.2, 9.5), (14.1, 3.12, 8.6), (15.0, 3.07, 7.95), (16.0, a, 7.55), (17.0, a, z+b)]; stack(A, [(y, w, (f-(z-b))/2, (f+(z-b))/2-z) for y, w, f in R], z, sq=.1, n=88, caps=False)
    smokes(A, F1, [(17.0, a, b, 0)], 22.0, 23.72, 22.45, (2.75, 2.35, 3.45))
    lg = mirror([(0, 8.9), (1.6, 8.9), (1.6, 11.9), (.9, 12.6), (0, 12.6)]); 
    for s in S2_: A.stairs((s*1.2, 12.75, 13.0), (s*1.2, 16.0, 9.2), .7) if s > 0 else None; A.door(s*1.71, D2+.05, 12.3, X_(s), .7, 1.7)
    A.prism(mirror([(0, 10.0), (1.7, 10.0), (1.7, 13.0), (0, 13.0)]), D2-.02, 12.65, 'grey', bottom=False, top=False); deck_(A, mirror([(0, 10.6), (1.75, 10.6), (1.75, 13.1), (0, 13.1)]), 12.72, .12, 'deck'); deck_(A, mirror([(0, 7.0), (1.7, 7.0), (1.7, 8.9), (1.0, 9.35), (0, 9.4)]), 16.1, .12, 'deck'); rail_(A, [(1.6, 7.6), (1.6, 8.9), (.95, 9.25)], 16.1, 1.0, .8); rail_(A, [(-1.6, 7.6), (-1.6, 8.9), (-.95, 9.25), (.6, 9.3)], 16.1, 1.0, .8)
    w = [(3.72*math.cos(t), 4.3+4.0*math.sin(t)) for t in [pi/2*i/24 for i in range(24)]]+[(0, 8.3)]; v = 17.45; A.prism(mirror([(0, 4.3)]+w), v-.1, v, 'deck'); A.wall(both(w), v-.1, v+1.0, .08, 'sail'); [A.tube(at_(both(w), c), .05, 6, 'grey') for c in (v-.08, v+1.0)]; up = egg(2.95, -.95, 7.38, 60); [A.tube([(s*1.4, 16.2, 7.1), (s*1.6, v-.05, 8.0)], .06, 7, 'grey') for s in S2_]
    furnish(A, F1, 1, 3.9, 17.6, 0); ladder(A, .55, 18.6, 21.7, z+b, 'z+')
    A = P('Funnel_After'); out.append(A); A.crease = 34; z, a, b = F2; roofed(A, 6.7, D1-.02, 11.04, 3.35, 12.75, -26.4, -16.6); smokes(A, F2, [(D1, a, b, 0), (13.0, a, b, 0)], 21.95, 23.45, 22.75, (-20.9, 2.5, 3.62), True)
    for s in S2_:
        for t in (.5, .82): jalousie(A, (6.72, -16.6), (6.72, -26.4), t, t+.12, 10.1, 10.7, s)
        ladder(A, s*6.7, D1+.2, 10.95, -24.6, X_(s)); eye(A, s*6.71, 9.5, -23.9, s*pi/2, .18); A.cowl = None; A.tube([(s*6.85, D1, -22.6), (s*6.85, 9.3, -22.6), (s*7.1, 9.5, -22.6), (s*7.15, 9.3, -22.6)], .09, 9, 'grey'); ladder(A, s*6.3, D1+.2, 10.9, -1.15, 'z-') if False else None
        louvre(A, s, 2.9, 13.6, 14.6, -19.6, -20.3); louvre(A, s, 2.75, 13.6, 14.6, -22.0, -23.3)
    # the plated stage before it on its truss, the boom housed under that; the box over it
    g = [(1.6, -16.9), (1.75, -14.2), (0, -14.1)]; v = 17.5; A.prism(mirror([(0, -17.2)]+g), v-.1, v, 'deck'); A.wall(both(g), v-.1, v+1.0, .08, 'sail'); [A.tube(at_(both(g), c), .05, 6, 'grey') for c in (v-.08, v+1.0)]; A.box(2.6, 1.0, 1.9, 0, 19.35, -15.5, .06, 'grey'); [A.beam((s*1.5, v-.1, -14.4), (s*1.5, 15.3, -14.4), .12, .12, 'grey') for s in S2_]; [A.beam((s*1.5, v-.1, -14.4), (s*1.5, 15.4, -16.6), .1, .1, 'grey') for s in S2_]; [A.beam((s*1.5, 15.4, -14.4), (s*1.5, v-.1, -16.6), .09, .09, 'grey') for s in S2_]; [A.beam((-1.5, h, -14.4), (1.5, h, -14.4), .1, .1, 'grey') for h in (15.35, 16.4, v-.15)]; A.beam((-1.5, 15.4, -14.4), (1.5, v-.1, -14.4), .07, .07, 'grey')
    for s in S2_: A.tube([(s*1.55, 15.3, -14.0), (s*3.45, 15.1, -18.0), (s*3.4, 15.0, -21.9)], .11, 10, 'grey'); A.beam((s*1.5, 15.3, -14.3), (s*1.5, 15.3, -17.0), .12, .12, 'grey'); A.lathe([(.35, 0), (.35, .18), (0, .18)], s*1.55, 15.1, -14.1, 'y', 20, 'white'); A.tube([(s*1.6, v-.1, -14.6), (s*3.0, 15.4, -18.0)], .07, 8, 'grey')
    furnish(A, F2, 0, -19.05, 17.9, 1)
def bowl(p, s, x, y, z, r):
    "a deep round scoop with its rim at y, half a shell over it that grows out of the funnel, open outboard"
    n = 14; d = 1.5*r; p.lathe([(0, y-d)]+[(r*math.sin(t)**.8, y-d*math.cos(t)) for t in [pi/2*(i+.5)/n for i in range(n)]]+[(r, y-.06), (r+.06, y), (r-.04, y+.03), (r-.1, y-.05), (r-.12, y-.72), (0, y-.72)], s*x, 0, z, 'y', 56, 'grey')
    h = r*1.0; q = [(h*math.sin(t), -1.35*h*math.cos(t)) for t in [pi/2*i/14 for i in range(1, 15)]]; p.push(T(s*(x-.3*r), y+.35, z)); p.lathe([(.01, -1.35*h)]+q+[(h+.07, .1), (h-.04, .12)]+[(a-.08 if a > .1 else .01, b+.04) for a, b in q[::-1]]+[(.01, -1.35*h+.08)], 0, 0, 0, 'x' if s > 0 else '-x', 52, 'grey'); p.pop()
def furnish(A, F, which, zl, y, deep):
    "the scoops with their lamps, the round stands aft for the 2 cm twins, the boxes and ladders on a funnel's sides"
    z, a, b = F; gx, gz, _, _ = GUNS['aa20z'][3+deep]; xs = 4.25 if which else 4.3
    for s in S2_:
        bowl(A, s, xs, 18.5, zl, 1.55); LAMPS.append((s*(xs+.1), 17.86, zl, s)); stand2(A, gx, gz, y, s); rail_(A, M_(arc(gx, gz, 1.62, math.radians(75), math.radians(215), 20), s), y, 1.0, 1.0); w = M_([(a-.1, zl-1.6), (a+.7, zl-1.9), (gx+1.5, gz+.9), (1.2, gz+1.4), (1.2, zl-1.6)], s); A.prism(w, y-.16, y, 'deck'); A.tube(at_(w, y-.08), .07, 7, 'grey', closed=True); rail_(A, M_([(a+.6, zl-2.0), (gx+1.45, gz+1.1)], s), y, 1.0, .9)
        [A.box(.34, 1.15, .55, s*(a-.02-.05*i), y+.75, zl-2.6-.72*i, .04, 'grey') for i in range(3)]; A.side([(gz-.9, y-.5), (gz+1.3, y-.5), (gz+1.4, y-2.0)], .09, s*(gx-.9), mat='grey')
        ladder(A, s*.5, 12.9 if deep else 13.0, y-.2, z-b, 'z-') if s > 0 else None; A.lathe([(.14, 0), (.14, 1.1), (.2, 1.15), (.2, 1.3), (0, 1.35)], s*(a*.72), 19.6, z+b*.72, 'y', 12, 'white')
    d = mirror([(0, z-b-2.1), (1.5, z-b-2.1), (2.0, z-b-1.0), (2.0, z-b+.7), (0, z-b+.7)]); vv = y+2.0; deck_(A, d, vv, .12, 'deck'); rail_(A, [(1.9, z-b+.2), (1.9, z-b-1.0), (1.45, z-b-2.0), (-1.45, z-b-2.0), (-1.9, z-b-1.0), (-1.9, z-b+.2)], vv, 1.0, .9); [A.side([(z-b+.3, vv-.1), (z-b-1.6, vv-.1), (z-b+.3, vv-1.4)], .08, s*.9, mat='grey') for s in S2_]


# ---- abaft the funnels ------------------------------------------------------------------------------------------------------------------------------
def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 26; x4, z4 = GUNS['dp128'][7][:2]
    m2 = [(0, -41.5), (4.1, -41.5), (5.4, -39.5), (6.3, -37.4), (7.1, -35.6), (7.15, -33.6)]+arc(x4, z4, 3.55, math.radians(218), math.radians(318), 18)+[(6.7, -26.3), (0, -26.3)]; o = mirror(smooth(m2, 2)); A.prism(o, D1-.02, D2-.1, 'grey', bottom=False, top=False); deck_(A, o, D2, .16, 'wood'); A.tube(at_(o, D1+.05), .05, 6, 'grey', closed=True)
    u = mirror([(0, -41.5), (4.0, -41.5), (4.6, -38.2), (4.75, -34.6), (4.75, -30.4), (4.4, -27.2), (4.0, -26.3), (0, -26.3)]); A.prism(u, D2-.02, D3-.1, 'grey', bottom=False, top=False); deck_(A, u, D3, .16, 'wood'); A.tube(at_(u, D2+.05), .05, 6, 'grey', closed=True)
    for s in S2_:
        rail_(A, M_([p for p in smooth(m2, 2)[3:-4]], s), D2, 1.0, 1.5); rail_(A, M_([(4.5, -38.3), (4.65, -34.9)], s), D3, 1.0, 1.1); rail_(A, M_([(4.65, -30.6), (4.3, -27.2)], s), D3, 1.0, 1.1); jalousie(A, (4.62, -29.4), (4.45, -27.3), .3, .95, 10.35, 11.85, s); steps(A, (s*5.9, D2, -36.2), (s*4.9, D3, -37.8), .7); ladder(A, s*5.5, D1+.2, D2-.1, -39.3, X_(s)); [jalousie(A, (6.75, -37.0), (6.9, -35.9), .1, .9, 8.5, 9.7, s) for _ in (0,)]; A.door(s*4.76, D2+.1, -33.9-.9, X_(s), .72, 1.7); eye(A, s*4.76, 11.3, -31.2, s*pi/2, .18)
        # the round drum bracketed from the tower's side, the covered 3.7 cm on it
        x, z, v, _ = GUNS['aa37g'][1]; A.lathe([(0, 8.3), (.35, 8.35), (.95, 9.1), (1.42, 9.74), (1.45, 11.9), (1.5, 11.96), (1.5, v-.03), (0, v)], s*x, 0, z, 'y', 48, 'grey'); A.prism(M_([(3.6, -40.6), (x, -40.6), (x, -38.2), (4.0, -38.2)], s), 9.9, v-.1, 'grey')
    # the walk boxed in plate between the after funnel and the mast, over a narrow house on slim posts
    q = mirror([(0, -31.2), (2.95, -31.2), (3.0, -25.2), (2.6, -24.0), (0, -24.0)]); A.prism(mirror([(0, -30.9), (2.35, -30.9), (2.35, -24.6), (0, -24.6)]), D3-.1, 14.0, 'grey', bottom=False, top=False); deck_(A, q, 14.05, .14, 'deck'); [plate_(A, M_([(2.6, -24.1), (3.0, -25.2), (2.95, -31.15)], s), 13.95, 15.1, th=.09) for s in S2_]; plate_(A, [(2.95, -31.15), (-2.95, -31.15)], 13.95, 15.1, th=.09); A.box(3.6, 1.8, 2.6, 0, 14.95, -25.9, .06, 'grey'); A.box(1.6, 1.2, 1.2, 0, 14.6, -29.0, .05, 'grey')
    for s in S2_: [A.rod((s*2.85, D3, z), (s*2.85, 13.95, z), .06, 8, 'grey') for z in (-25.4, -27.3, -29.2, -31.0)]; eye(A, s*2.36, 13.2, -26.4, s*pi/2, .17); eye(A, s*2.36, 13.2, -29.9, s*pi/2, .17); [A.box(.14, .5, .2, s*3.1, 14.8, z, .03, 'wood') for z in (-28.2, -28.6, -29.0, -29.4)]; eye(A, s*1.81, 15.3, -26.3, s*pi/2, .16)
    control(A)
def control(A):
    "her after control: a many-sided tower, a planked roof in a low screen with a row of boxes, the finder on its own drum, the pole rising through it"
    w = [(0, -50.5), (1.7, -50.5), (3.7, -48.5), (4.45, -46.3), (4.45, -43.2), (3.75, -41.2), (2.65, -40.4), (0, -40.4)]; m = mirror(w); A.prism(m, D1-.02, 13.85, 'grey', bottom=False, top=False); A.tube(at_(m, D1+.05), .05, 6, 'grey', closed=True); beads(A, [(x*1.002, -45.4+(z+45.4)*1.002) for x, z in m], (9.6, 10.9, 12.3), .028)
    r = [(0, -50.6), (1.73, -50.6), (3.77, -48.55), (4.53, -46.3), (4.53, -43.2), (3.82, -41.15), (2.7, -40.32), (0, -40.32)]; rm = mirror(r); deck_(A, rm, 13.95, .2, 'wood'); pl = r[1:5]; plate_(A, both(pl[::-1]), 13.7, 14.75, th=.09); rail_(A, [(4.45, -43.2), (3.74, -41.2), (2.65, -40.42), (-2.65, -40.42), (-3.74, -41.2), (-4.45, -43.2)], 13.95, 1.0, 1.1)
    q = w[1:-1]; along(A, q, 11.5, (.2, .55)); along(A, q, 12.9, (.42, .9)); along(A, q, 9.0, (.3, .62)); ladder(A, 1.0, D1+.2, 13.7, -50.5, 'z-')
    for s in S2_:
        for a, b in zip(pl, pl[1:]): [(A.box(.5, .95, .5, s*lerp(a[0], b[0], t)*.92, 14.36, -45.4+(lerp(a[1], b[1], t)+45.4)*.92, .05, 'grey'), A.box(.34, .14, .34, s*lerp(a[0], b[0], t)*.92, 14.9, -45.4+(lerp(a[1], b[1], t)+45.4)*.92, .03, 'grey')) for t in (.25, .75)]
        jalousie(A, (4.45, -46.3), (4.45, -43.2), .15, .45, 11.2, 12.0, s); jalousie(A, (4.45, -46.3), (4.45, -43.2), .6, .82, 12.5, 13.2, s); A.door(s*4.46, D1+.1, -45.6, X_(s), .74, 1.75); chest(A, s*3.2, 13.95, -42.2, 0, .9, .8, .6); chest(A, s*2.2, D1, -51.0, 0, 1.0, .6, .6)
    o = mirror([(0, -47.9), (1.2, -47.8), (1.95, -46.9), (1.95, -44.5), (1.35, -43.5), (0, -43.4)]); y = 16.05; A.prism(o, 13.93, y, 'grey', bottom=False, top=True); A.tube(at_(o, y), .05, 6, 'grey', closed=True); A.tube(at_(o, 14.0), .05, 6, 'grey', closed=True); ladder(A, .6, 14.1, y, -47.86, 'z-'); eye(A, 1.96, 15.2, -45.7, pi/2, .17); eye(A, -1.96, 15.2, -45.7, -pi/2, .17); [box_(A, s*1.3, y, -47.0, .3, .6, .3) for s in S2_]
    z = -44.85; A.lathe([(1.15, 0), (1.15, .3), (1.05, .35), (1.05, .5)], 0, y, z, 'y', 44, 'grey'); h = lambda k, v: [(x*k, v, z+c*k) for x, c in ((1.2, -1.0), (1.2, .9), (.85, 1.3), (-.85, 1.3), (-1.2, .9), (-1.2, -1.0), (-.9, -1.3), (.9, -1.3))]; A.loft([h(1, y+.42), h(1, y+1.8), h(.94, y+1.98)], 'grey', caps=True)
    for s in S2_: A.lathe([(.36, 0), (.36, .14), (.22, .2), (.22, 1.3), (.3, 1.35), (.3, 1.7), (0, 1.72)], s*1.15, y+1.1, z, 'x' if s > 0 else '-x', 22, 'grey'); A.beam((s*.7, y+1.1, z-1.2), (s*.7, y+1.1, z-1.9), .1, .1, 'grey')
    grid(A, 0, y+1.2, z-2.0, 3.0, 1.6, 9, 4, pi); [A.tube([(s*1.0, y+1.3, z-1.9), (s*1.6, y+1.9, z-2.6)], .035, 6, 'dark') for s in S2_]
    A.lathe([(.42, y+1.9), (.42, y+2.5), (.3, y+2.6), (.2, y+2.9), (.09, 23.6), (.16, 23.7), (.14, 23.9), (0, 23.95)], 0, 0, z+.1, 'y', 18, 'grey'); A.tube([(-1.75, 22.95, z+.25), (1.75, 22.95, z+.25)], .05, 8, 'grey'); [A.rod((s*1.7, 22.95, z+.25), (s*1.5, 22.2, z+.25), .018, 5, 'rail') for s in S2_]; A.rod((-1.5, 22.2, z+.25), (1.5, 22.2, z+.25), .018, 5, 'rail'); A.rungs(0, y+2.8, 22.7, z-.1, 'z-', .3, .33, .12)
def mainmast(out):
    N = P('Mainmast'); out.append(N); N.crease = 34; z = ZM
    N.lathe([(.75, D3-.1), (.75, D3+.1), (.58, D3+.3), (.52, 19.0), (.46, 27.0), (.34, 34.0), (.22, 38.5), (.1, 42.2), (0, 42.3)], 0, 0, z, 'y', 32, 'grey'); N.rungs(0, D3+.6, 36.0, z+.46, 'z+', .4, .34, .15)
    for s in S2_: N.tube([(s*.2, 23.1, z-.3), (s*2.5, D3, -35.8)], .24, 18, 'grey'); N.lathe([(.45, 0), (.45, .1), (.3, .2), (0, .2)], s*2.5, D3-.01, -35.8, 'y', 20, 'grey')
    # the lamp's round stage, the small stage over it with the mattress on its arm, the ring
    y = 18.85; o = mirror([(0, -31.1), (1.2, -31.2), (1.75, -32.3), (1.95, -33.4)]+[(1.95*math.cos(t), -34.5-1.9*math.sin(t)) for t in [lerp(0, pi/2, i/14) for i in range(14)]]+[(0, -36.4)]); deck_(N, o, y, .14, 'deck'); rail_(N, o, y, 1.0, .9, True); N.loft([[(x*f, v, -33.4+(c+33.4)*f) for x, c in o] for v, f in ((y-1.0, .4), (y-.12, .97))], 'grey', caps=True); LAMPS.append((0, y, -34.7, 0))
    y = 23.7; o = mirror([(0, -30.9), (.95, -31.1), (1.35, -32.2), (1.35, -33.4), (.8, -34.3), (0, -34.4)]); deck_(N, o, y, .12, 'deck'); rail_(N, o, y, 1.0, .8, True); N.beam((0, y-.15, -33.8), (0, y-.15, -35.8), .22, .2, 'grey'); N.rod((0, y-.9, z-.4), (0, y-.2, -35.5), .06, 7, 'grey'); N.rod((0, y-.1, -35.6), (0, y+1.0, -35.6), .1, 10, 'grey'); grid(N, 0, y+1.9, -35.6, 3.4, 1.5, 10, 4, pi); N.ring(.42, .05, 0, 22.0, z-.95, 'x', 26, 7, 'grey'); N.ring(.42, .04, 0, 22.0, z-.95, 'z', 26, 7, 'grey'); N.beam((0, 22.0, z), (0, 22.0, z-.6), .1, .1, 'grey')
    # the star under her great yard, the yard out abaft on its braces, the gaff
    V = [(-2.1, 30.9, z-1.1), (2.1, 30.9, z-1.1), (1.0, 30.9, z+1.1), (-1.0, 30.9, z+1.1), (-.35, 30.1, z-.4), (.35, 30.1, z-.4), (.35, 30.1, z+.35), (-.35, 30.1, z+.35)]; solid(N, V, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); rail_(N, [(1.0, z+1.05), (2.05, z-1.05), (-2.05, z-1.05), (-1.0, z+1.05)], 30.9, 1.0, .9, True)
    yy, yz = 30.0, -36.0; N.tube([(-5.55, yy, yz), (-2.8, yy, yz), (0, yy, yz), (2.8, yy, yz), (5.55, yy, yz)], .13, 12, 'grey')
    for s in S2_: N.tube([(s*.3, 30.6, z-.3), (s*3.0, yy, yz)], .08, 9, 'grey'); N.tube([(s*.3, yy-.1, z-.3), (s*.6, yy, yz)], .09, 9, 'grey'); N.rod((s*5.45, yy, yz), (s*5.1, yy-.9, yz), .02, 5, 'rail')
    N.rod((-5.1, yy-.9, yz), (5.1, yy-.9, yz), .02, 5, 'rail'); N.tube([(0, 26.8, z-.4), (0, 32.9, -40.8)], .1, 10, 'grey'); N.rod((0, 34.5, z-.3), (0, 32.8, -40.6), .02, 5, 'rail'); N.lathe([(.5, -.07), (.56, 0), (.5, .07)], 0, 26.9, z, 'y', 24, 'grey')
    for v, w, r in ((36.4, 4.7, .09), (41.5, 3.1, .06)): N.tube([(-w, v, z+.3), (0, v, z+.3), (w, v, z+.3)], r, 10, 'grey'); [(N.rod((s*w*.98, v, z+.3), (s*w*.92, v-.8, z+.3), .02, 5, 'rail'), N.lathe([(.08, 0), (.11, .18), (.07, .4), (0, .45)], s*w*.6, v+.05, z+.3, 'y', 10, 'grey')) for s in S2_]; N.rod((-w*.92, v-.8, z+.3), (w*.92, v-.8, z+.3), .02, 5, 'rail'); N.box(.5, .24, .5, 0, v, z+.15, .04, 'grey')
def track(out):
    "the long girder of her catapult across the grey deck between the funnels: a lattice bed a side, a low track between"
    C = P('Catapult'); out.append(C); z, g, X = -9.7, .78, 13.3; yt = 8.95; yb = D1+.12; C.box(10.4, .16, 1.3, 0, D1+.07, z, .03, 'grey'); [C.beam((-5.2, D1+.22, z+e), (5.2, D1+.22, z+e), .12, .16, 'grey') for e in (-.5, .5)]
    for s in S2_:
        xs = [lerp(5.1, X, i/12) for i in range(13)]
        for e in (-g, g):
            C.beam((s*5.1, yt, z+e), (s*X, yt, z+e), .12, .12, 'grey'); C.beam((s*5.1, yb, z+e), (s*X, yb, z+e), .12, .12, 'grey')
            for i, (a, b) in enumerate(zip(xs, xs[1:])): C.beam((s*a, yb, z+e), (s*a, yt, z+e), .07, .07, 'grey'); C.beam((s*a, yb if i % 2 else yt, z+e), (s*b, yt if i % 2 else yb, z+e), .07, .07, 'grey')
            C.beam((s*X, yb, z+e), (s*X, yt, z+e), .1, .1, 'grey')
        for i, a in enumerate(xs): C.beam((s*a, yt, z-g), (s*a, yt, z+g), .08, .07, 'grey'); C.beam((s*a, yt, z-g*(-1)**i), (s*xs[i+1], yt, z+g*(-1)**i), .06, .05, 'grey') if i < 12 else None
        C.beam((s*X, yb, z-g), (s*X, yb, z+g), .1, .1, 'grey'); [C.lathe([(.14, -.12), (.14, .12)], s*a, yb+.1, z+e, 'z', 14, 'dark') for a in (5.6, 12.8) for e in (-g, g)]
