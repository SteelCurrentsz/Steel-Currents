"""Steel Currents: Naval Battles. HMS Hood's upperworks, traced off the owner's four pictures of her (2 Jan 2027): one lens and a camera each were solved for them together off where
her guns, masts, funnels and ends stand, and every place and height below was read through them. Her stepped conning tower; the prow-fronted bridge tower behind it, flat plate with a
hard line down each side of its front, hanging out over the storey below; the open bridge; the dark tripod and its star; two oval funnels; the open gallery under her shelter deck.
Plain plate all through. Outlines run up her port side. Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from usn_cruiser import pole, yard_on
from royalnavy import quad05
from scharnhorst_up import at_, body, deck_, plate_, rail_, sweep, oval_, stack, hoop, ladder, steps, solid, boom
from kurfurst_up import eye, along, arc, box_, louvre
P.port_mat = 'grey'
MD = None; LAMPS = []
_plate = plate_
def plate_(p, q, *a, **k): _plate(p, [v for i, v in enumerate(q) if i == 0 or math.dist(v, q[i-1]) > 1e-4], *a, **k)

D1 = 9.9                                                                                  # her shelter deck
D2, HF, DM, D3 = 12.45, 14.3, 15.05, 17.55                                                # up her bridge: lower platform, the house before it, the middle one, her upper platform
CL, SL, D4, RF, CP = 20.5, 23.2, 24.0, 25.3, 25.68                                        # the overhang's underside, the window walk's sill, her open bridge's deck, its hut's roof, its screen's top
ST, TL = 33.05, 29.45                                                                      # the star, the lookouts' platform
CT1, AC, AL, PF, FT1 = 17.5, 18.3, 14.9, 13.35, 24.35
ZM = 34.2                                                                                 # her foremast
both = lambda q: q+[(-x, z) for x, z in q[::-1] if abs(x) > 1e-6]
S_ = (1, -1)


def sweep_(q, g=.75):
    o = []
    for a, b in zip(q, q[1:]): n = max(1, round(math.dist(a, b)/g)); o += [(lerp(a[0], b[0], i/n), lerp(a[1], b[1], i/n)) for i in range(n)]
    return o+[q[-1]]
def light(p, w, h, mat='black', rim=.035):
    "a window as the pictures have them: a dark pane let into plain plate, a thin bright rim"
    p.cube(w, h, .03, 0, 0, .012, mat); p.tube([(-w/2, -h/2, .03), (w/2, -h/2, .03), (w/2, h/2, .03), (-w/2, h/2, .03)], rim, 5, 'grey', closed=True)
def panes(p, a, b, y, ts, w, h, mat='black', mir=True, rim=.035):
    dx, dz = b[0]-a[0], b[1]-a[1]; yw = math.atan2(-dz, dx)+pi; c = ((a[0]+b[0])/2, (a[1]+b[1])/2)
    n = (-dz, dx); n = n if n[0]*c[0]+n[1]*(c[1]-35.5) > 0 else (dz, -dx); yw = math.atan2(n[0], n[1])
    for t in ts:
        for s in (S_ if mir else (1,)): p.push(T(s*lerp(a[0], b[0], t), y, lerp(a[1], b[1], t)) @ RY(s*yw)); light(p, w, h, mat, rim); p.pop()
def slit(p, hw, hl, z, y, a, w, h):
    "a sighting slit cut in an oval wall, bent to it"
    n = max(2, int(w/.25)); r = 2*hw*hl/(hw+hl); A_ = [a+(w/r)*(i/n-.5) for i in range(n+1)]; o = [(hw*1.004*math.sin(t), z+hl*1.004*math.cos(t)) for t in A_]
    V = [(x, y-h/2, c) for x, c in o]+[(x, y+h/2, c) for x, c in o]; p.add(V, [(i, i+1, n+2+i, n+1+i) for i in range(n)], 'black'); p.tube([(x, y+h/2, c) for x, c in o]+[(x, y-h/2, c) for x, c in o[::-1]], .028, 5, 'grey', closed=True)
def float_(p, m, w=3.1, h=1.45):
    "a Carley float hung on a wall, its slatted floor"
    with p.at(m):
        r = h/2-.18; o = [(s*(w/2-h/2)+r*math.cos(t), r*math.sin(t), .24) for s, t in [(1, lerp(-pi/2, pi/2, i/9)) for i in range(10)]+[(-1, lerp(pi/2, 3*pi/2, i/9)) for i in range(10)]]
        p.tube(o, .2, 10, 'dark', closed=True); p.box(w-h*.62, h*.42, .07, 0, 0, .2, .03, 'wood'); [p.box(.14, .34, .3, e, h/2+.06, .12, .02, 'grey') for e in (-.55, .55)]
def post(p, x, z, y0, y1, r=.1): p.rod((x, y0, z), (x, y1, z), r, 12, 'grey')


# ---- her shelter deck, its walls, the open gallery under its edge -------------------------------------------------------------------------------
DG = [(0, -63.5), (3.45, -63.5), (3.75, -63.2), (8.2, -53.6), (14.05, -43.4)]
RG = [(0, -65.2)]+[(4.5*math.sin(t), -60.9-4.3*math.cos(t)) for t in [lerp(.12, pi/2, i/10) for i in range(1, 11)]]+[(4.75, -60.2), (5.7, -58.4), (8.2, -53.6), (14.05, -43.4)]
BAY = [(12.45+3.45*math.cos(t), 13.8+3.45*math.sin(t)) for t in [lerp(-1.22, 1.22, i/16) for i in range(17)]]
TU = [(12.75+2.0*math.cos(t), -16.2+2.0*math.sin(t)) for t in [lerp(-1.45, 1.45, i/14) for i in range(15)]]
SDK = RG+[(14.35, -42.0), (14.45, -29.0), (13.9, -26.2), (12.75, -22.4), (12.75, -18.3)]+TU+[(12.9, -13.4), (12.9, -7.6), (14.4, -6.2), (14.75, -4.4), (14.75, -.9), (13.4, 1.2), (13.4, 9.9)]+BAY+[(14.3, 20.3), (13.65, 23.6), (11.2, 26.5), (11.15, 28.9), (10.2, 36.6), (6.45, 40.6)]
WA = DG+[(14.05, -41.9), (14.25, -30.6), (8.7, -30.6), (8.7, 9.9), (14.45, 9.9), (14.35, 16.0), (14.1, 21.0), (13.5, 23.6), (11.1, 26.5), (10.9, 28.9), (9.95, 36.6), (6.4, 40.5)]


def shelter(out, ZB, lines, MAIN):
    A = P('Shelter_Deck'); out.append(A); A.crease = 30; full = lambda q: q[1:]+[(0, q[-1][1])]+[(-x, z) for x, z in q[1:][::-1]]+[q[0]]
    W, O = full(WA), full(SDK); A.prism(W, lambda x, z: lines(x, z, z < ZB+.2)-.06, D1-.06, 'grey', bottom=False, top=False); deck_(A, O, D1, .13, 'wood')
    for sg in S_:                                                                          # plain steel forward and round her guns
        A.prism(side([(0, -8.2), (12.8, -8.2), (14.3, -6.3), (14.65, -4.4), (14.65, -.9), (13.3, 1.2), (13.3, 9.9)]+[(x-.08, z) for x, z in BAY]+[(14.2, 20.3), (13.55, 23.5), (11.1, 26.5), (11.05, 28.9), (10.1, 36.5), (6.4, 40.5), (0, 40.5)], sg), D1+.004, D1+.014, 'deck', bottom=False)
        A.prism(side([(8.3, -32.2), (14.35, -32.2), (14.35, -29.0), (13.8, -26.2), (12.65, -22.4), (8.3, -22.4)], sg), D1+.004, D1+.014, 'deck', bottom=False)
        # the gallery: stanchions up to her deck's edge, a stout drum under each gun that overhangs it
        for z in (7.9, 4.6, -8.6, -12.6, -19.2, -23.0): x = next(lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(SDK, SDK[1:]) if a[1] <= z <= b[1] and b[1]-a[1] > .5)-.3; post(A, sg*x, z, MD(x, z)-.05, D1-.1)
        for x, z, r in ((12.1, -2.8, 1.25), (12.2, -25.6, .9), (12.7, -16.2, .8)): A.cyl(r, D1-MD(x, z)+.1, sg*x, (D1+MD(x, z))/2, z, 'y', 36, .02, 'grey')
        for z in (4, -6, -20): A.door(sg*8.7, MD(8, z)+.08, z, 'x+' if sg > 0 else 'x-', .72, 1.7)
        # bulwarks: about the forward guns, the rocket mountings, the pom-poms in their bays, the after pair
        plate_(A, side([(11.5, -7.9), (12.95, -7.6), (14.4, -6.2), (14.7, -4.4), (14.7, -.9), (13.35, 1.2), (11.4, 1.4)], sg), D1-.5, D1+.95)
        plate_(A, side(TU, sg), D1-.3, D1+1.15); plate_(A, side([TU[-1], (11.9, -14.0), (10.95, -14.9), (10.7, -16.2), (10.95, -17.5), (11.9, -18.4), TU[0]], sg), D1, D1+1.15)
        plate_(A, side([(12.7, -22.6), (13.9, -26.2), (14.4, -28.8), (14.3, -31.6)], sg), D1-.35, D1+.95); box_(A, sg*13.6, D1, -31.9, 1.2, 1.75, .6); box_(A, sg*12.3, D1, -31.9, 1.2, 1.75, .6)
        plate_(A, side([(10.5, 8.5), (12.6, 9.4)]+BAY+[(14.25, 18.0), (14.3, 20.2)], sg), D1-.4, D1+1.0); A.lathe([(1.9, -.02), (1.9, .27), (1.78, .3), (0, .3)], sg*12.45, D1, 13.8, 'y', 44, 'grey'); A.lathe([(3.4, 0), (3.1, -.7), (2.2, -1.2), (.6, -1.5)], sg*12.45, D1-.1, 13.8, 'y', 44, 'grey')
        u = [(12.4, 24.9), (10.9, 24.9), (9.5, 24.4), (8.6, 23.2), (8.7, 21.6), (9.7, 20.5), (11.2, 20.2), (14.2, 20.3)]; plate_(A, side(u, sg), D1, D1+1.1); plate_(A, side([(14.25, 20.3), (13.6, 23.6), (12.3, 24.9)], sg), D1-.1, D1+.95)
        plate_(A, side([(7.3, -55.5), (9.6, -51.0), (14.0, -43.6), (14.25, -41.0)], sg), D1-.3, D1+1.0)
        for x, z, r in ((12.1, -2.8, 1.5), (10.35, -26.4, 1.5), (9.05, -44.2, 1.5), (10.85, 22.5, 1.25), (12.75, -16.2, 1.25)): A.lathe([(r, -.02), (r, .04), (0, .04)], sg*x, D1, z, 'y', 40, 'grey')
        rail_(A, side([(6.5, 40.3), (10.1, 36.5), (11.05, 28.9), (11.1, 26.6), (12.3, 25.0)], sg), D1); rail_(A, side([(13.3, 9.7), (13.3, 1.5)], sg), D1); rail_(A, side([(12.8, -8.0), (12.8, -13.2)], sg), D1); rail_(A, side([(12.65, -18.6), (12.65, -22.3)], sg), D1); rail_(A, side([(14.2, -33.0), (14.2, -40.6)], sg), D1)
        # lockers as they stand about her deck, in pairs and threes
        for x, z, a in ((9.1, 32.0, 0), (9.1, 30.6, 0), (9.0, 27.6, 0), (8.9, -3.2, 1), (8.9, -4.6, 1), (11.1, -10.6, 1), (11.1, -12.0, 1), (11.1, -9.2, 1), (9.6, -8.4, 0), (10.3, -33.6, 0), (5.4, -38.2, 1), (5.5, -41.6, 1), (6.9, -47.4, 0)): box_(A, sg*x, D1, z, (1.25, .8)[a], 1.2, (.8, 1.25)[a]); A.cube((1.35, .9)[a], .05, (.9, 1.35)[a], sg*x, D1+1.23, z, 'grey')
        for x, z, r, h in ((8.6, 18.2, .32, 1.0), (7.4, -7.0, .42, 1.0), (10.4, -47.8, .36, .9), (7.4, -51.4, .3, .8), (10.2, 6.9, .42, 1.1)): A.lathe([(r*.8, 0), (r*.8, h*.55), (r, h*.6), (r, h), (0, h)], sg*x, D1, z, 'y', 24, 'grey')
        A.lathe([(1.35, D1), (1.5, D1+.8), (1.65, D1+1.15), (1.6, D1+1.17), (0, D1+.95)], sg*9.3, 0, 17.6, 'y', 36, 'grey')
        # her wall's scuttles, the ladder down it, spars stowed on it
        for z in (38.6, 33.6, 31.0, 27.6): a = next((lerp(p[0], q[0], (z-p[1])/(q[1]-p[1])) for p, q in zip(WA[-5:], WA[-4:]) if p[1] <= z <= q[1]), 9.95); eye(A, sg*a, 8.55, z, sg*(pi/2-.1), .2)
        for z in (19.0, 13.0): eye(A, sg*14.25, 8.5, z, sg*pi/2, .2)
        for z in (-34, -36.5, -39.5): eye(A, sg*14.18, 7.2, z, sg*pi/2, .18)
        steps(A, (sg*11.9, MD(11, 33), 34.2), (sg*10.75, D1, 31.2), .75); None
        a = WA[3]; b = WA[4]
        for t in (.1, .19, .28, .44, .78, .88): eye(A, sg*lerp(a[0], b[0], t), 6.0, lerp(a[1], b[1], t), sg*(pi-math.atan2(10.2, 5.85)) if False else sg*(pi/2+math.atan2(5.85, 10.2)), .18)
        for t in (.08, .18, .29, .4, .51): A.push(T(sg*lerp(a[0], b[0], t), 8.4, lerp(a[1], b[1], t)) @ RY(sg*(pi/2+math.atan2(5.85, 10.2)))); light(A, .5, .5, 'dark'); A.pop()
        for t, w in ((.64, .95), (.84, 2.4)):                                              # the ways through her wall, a ladder from each to her quarterdeck
            A.push(T(sg*lerp(a[0], b[0], t), 0, lerp(a[1], b[1], t)) @ RY(sg*(pi/2+math.atan2(5.85, 10.2)))); A.cube(w, 1.95, .05, 0, 8.3, .0, 'dark'); A.tube([(-w/2, 7.3, .03), (w/2, 7.3, .03), (w/2, 9.3, .03), (-w/2, 9.3, .03)], .05, 6, 'grey', closed=True); A.box(w+.3, .1, .9, 0, 7.25, .45, .02, 'grey'); A.pop()
            x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); steps(A, (sg*(x+.7), MD(x+.7, z-3.4), z-3.4), (sg*(x+.7), 7.3, z-1.0), .75)
    g = RG[:-2]+[(6.1, -57.6)]; plate_(A, g[::-1]+[(-x, z) for x, z in g[1:]], D1-.55, D1+1.0); [rail_(A, side([(6.2, -57.3), (7.6, -54.6)], sg), D1) for sg in S_]
    A.loft([[(x*k, v, -60.9+(z+60.9)*k) for x, z in RG[:-4]+[(3.7, -60.9)]+[(-3.7, -60.9)]+[(-x, z) for x, z in RG[1:-4][::-1]]] for k, v in ((.8, D1-1.0), (1, D1-.5))], 'grey', caps=False)


# ---- her conning tower and the house about its foot ----------------------------------------------------------------------------------------------------
ZC = 47.75
def conning(out):
    B = P('Conning_Tower'); out.append(B); B.crease = 30; on = lambda x, z: MD(x, z+.75); B.push(T(0, 0, .75))
    top = lambda x, z: table([(40.6, 14.35), (44.4, 14.2), (48.4, 13.75)])(z)
    h = both([(6.5, 40.6), (6.35, 41.9), (3.95, 48.35)]); B.prism(h, lambda x, z: on(x, z)-.06, top, 'grey', bottom=False); B.tube(at_(h, top), .05, 6, 'grey', closed=True)
    for s in S_:                                                                           # the narrow leaning front edge, the step at its head, the ledge down its side
        solid(B, [(s*4.5, on(4.4, 48.5)-.05, 48.55), (s*3.9, on(4, 48.5)-.05, 48.85), (s*3.55, 13.35, 48.5), (s*3.95, 13.35, 48.2), (s*4.3, on(4.3, 47.8)-.05, 47.9), (s*3.75, 13.35, 47.8)], [(0, 1, 2, 3), (1, 0, 4), (2, 5, 3), (0, 3, 5, 4), (1, 4, 5, 2)])
        for y, e in ((13.5, .0), (13.2, .1)): B.push(T(s*3.95, y, 48.25) @ RY(s*.55)); B.box(1.15-e, .13, .7-e, 0, 0, .1, .02, 'grey'); B.pop()
        M_ = lambda t, y: T(s*lerp(6.35, 3.95, t), y, lerp(41.9, 48.35, t)) @ RY(s*(pi/2-math.atan2(2.4, 6.45)))
        with B.at(M_(.58, 13.05)): B.box(3.4, .06, .5, 0, 0, .22, .01, 'grey'); [B.beam((e, -.02, .42), (e, -.3, .03), .05, .05, 'grey') for e in (-1.2, -.4, .4, 1.2)]
        for t in (.5, .68): 
            with B.at(M_(t, 13.55)): light(B, .8, .22, 'dark')
        float_(B, M_(.55, 10.5)); float_(B, M_(.12, 10.75))
        for t, y in ((.62, 12.1), (.35, 12.1), (.42, 8.7)):
            with B.at(M_(t, y)): B.port(0, 0, 0, 'z+', .22)
        with B.at(M_(.42, 7.9)):                                                           # her paravane, stowed on two arms
            B.loft([[(x, r*math.sin(a), .5+r*math.cos(a)) for a in [2*pi*i/16 for i in range(16)]] for x, r in ((-1.6, .02), (-1.35, .2), (-.9, .29), (.3, .29), (.9, .17), (1.5, .1), (1.9, .03))], 'grey'); B.box(.5, .07, 1.3, .7, .1, .5, .02, 'grey'); B.box(.09, .8, .3, 1.0, .35, .5, .02, 'grey'); [B.beam((e, 0, 0), (e, 0, .4), .1, .12, 'grey') for e in (-.7, .5)]
        B.push(M_(-.02, 7.0)); B.box(.85, 1.75, .05, .35, 1.0, .02, .15, 'grey'); [B.cube(.16, .05, .05, .35+q, v, .06, 'dark') for q in (-.38, .38) for v in (.5, 1.0, 1.5)]; B.pop()
    # the tower: plain to its waist, its heavy upper body stood out over that, slits round it at two heights
    b = on(0, 48)-.2; stack(B, [(b, 2.55, 3.85, 0), (10.9, 2.62, 3.9, 0), (11.0, 2.72, 4.0, 0), (11.35, 2.74, 4.02, 0), (11.45, 2.7, 3.98, 0), (13.15, 2.74, 4.0, 0), (13.4, 3.04, 4.1, 0), (CT1-.08, 3.04, 4.1, 0), (CT1, 2.98, 4.04, 0)], ZC, sq=.08)
    for s in S_:
        for a, w in ((.0, .5), (.42, 1.5), (1.05, .6), (1.5, .6), (2.0, .7)): slit(B, 3.05, 4.12, ZC, 16.75, s*a, w, .16) if a or s > 0 else None
        for a, w in ((.3, .6), (.72, 1.3), (1.35, 1.5)): slit(B, 3.05, 4.12, ZC, 13.75, s*a, w, .2)
        for a in (.3, .8, 1.3, 1.9): B.box(.18, .1, .18, s*2.8*math.sin(a), CT1+.05, ZC+3.85*math.cos(a), .02, 'dark')
        for z in (51.3, 50.0):                                                             # two square trunks with turned-over heads, hard against its foot
            x = 3.0 if z < 51 else 2.15; B.push(T(s*x, 0, z) @ RY(s*(1.15 if z < 51 else .7))); v = on(0, z)-.05; B.box(.85, 2.7, .55, 0, v+1.35, .22, .03, 'grey'); R = [[(e, v+2.6+.38*math.sin(t)*q, .5-.0+.55*(1-math.cos(t))*q-.55+.2) for q in (1, .12)] for e in (-.42, .42) for t in (0,)]; B.lathe([(.42, -.43), (.42, .43), (0, .43)], .0, v+2.62, .28, 'x', 24, 'grey'); B.box(.85, .5, .5, 0, v+2.4, .48, .04, 'grey'); B.pop()
        B.lathe([(.28, 0), (.28, .3), (.5, .34), (.5, 1.25), (0, 1.25)], s*4.9, on(5, 49.4), 49.6, 'y', 26, 'grey')
    Z2 = 47.0; stack(B, [(CT1-.05, 2.1, 2.5, 0), (18.8, 2.1, 2.5, 0), (18.88, 2.02, 2.42, 0)], Z2); hoop(B, 2.11, 2.51, Z2, 18.82, .04)
    for s in S_:
        for a in (.35, .75, 1.15): slit(B, 2.11, 2.51, Z2, 18.5, s*a, .62, .3)
        slit(B, 2.11, 2.51, Z2, 17.85, s*1.5, 1.7, .16)
    stack(B, [(18.8, 1.5, 1.6, 0), (19.6, 1.5, 1.6, 0)], 46.75, caps=False); slit(B, 1.5, 1.6, 46.75, 19.15, .5, .5, .2); slit(B, 1.5, 1.6, 46.75, 19.15, -.5, .5, .2)
    # the revolving hood, smooth as an egg, its rangefinder's arms out through the back of it
    stack(B, [(19.5, 1.62, 1.66, 0), (19.6, 1.72, 1.76, 0), (20.0, 1.7, 1.75, 0), (20.5, 1.5, 1.56, -.05), (21.0, 1.24, 1.32, -.14), (21.4, 1.04, 1.12, -.22), (21.65, .78, .86, -.28), (21.74, .1, .1, -.3)], 46.65)
    for s in S_:
        B.lathe([(.44, 0), (.44, 2.0), (.36, 2.1), (.34, 2.2), (.34, 3.7)], s*.2, 21.15, 46.25, 'x' if s > 0 else '-x', 26, 'grey'); B.box(.85, .58, .62, s*3.95, 21.15, 46.3, .05, 'grey'); B.cube(.3, .26, .04, s*4.0, 21.15, 46.63, 'glass'); B.box(.5, .5, .42, s*.9, 21.5, 47.0, .05, 'grey')
        B.push(T(s*.36, 20.35, 48.12) @ RX(-.3)); B.cube(.34, .36, .1, 0, 0, .0, 'black'); B.pop()
    # the railed platform abaft it, a bowl under the machine guns hung off its side
    q = [(5.55, 41.0), (5.1, 43.1), (3.95, 44.5), (1.2, 45.2)]; deck_(B, both(q), HF+.06, .16)
    for s in S_:
        rail_(B, side(q, s), HF+.06, every=1.1); B.lathe([(1.2, 0), (1.15, -.25), (.95, -.6), (.6, -.85), (.1, -.95)], s*4.75, HF+.0, 43.4, 'y', 32, 'grey'); B.lathe([(1.2, 0), (1.2, .07), (0, .07)], s*4.75, HF, 43.4, 'y', 32, 'deck'); quad05(B, s*4.75, HF+.06, 43.4, s*.9); box_(B, s*2.9, HF+.06, 43.5, .9, 1.0, .5)
        steps(B, (s*3.3, D2, 38.4), (s*3.3, HF+.06, 40.8), .7)


# ---- her bridge ----------------------------------------------------------------------------------------------------------------------------------------------
TW = [(4.05, 32.3), (4.05, 35.8), (4.02, 36.1), (3.9, 36.45), (3.65, 36.9), (2.35, 38.37), (1.0, 39.75), (0, 39.75)]                    # the tower over the overhang: narrow front, long flat cheeks, a turned corner, flat sides
T2 = [(2.35, 33.3), (2.35, 38.37), (1.0, 39.75), (0, 39.75)]                                                              # the storey tucked in under it, her bridge windows round its front
WG = [(3.25, 36.3), (3.25, 38.2), (1.2, 40.15), (0, 40.15)]                                                             # the screen about that
DK3 = [(4.95, 27.4), (4.85, 32.9), (4.5, 34.1), (3.8, 34.7), (3.25, 36.3)]
MP = [(4.55, 33.5), (3.45, 36.4), (2.15, 39.8), (1.1, 42.6), (.9, 44.3)]                                                     # the middle platform, a prow to her conning tower
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 27; B.push(T(0, 0, .7)); X = lambda s: 'x+' if s > 0 else 'x-'
    # from her shelter deck up: one flush wall a side, carried on as the lower platform's screen
    o = both([(6.0, 26.5), (6.0, 40.7)]); B.prism(o, D1-.02, D2-.02, 'grey', bottom=False); deck_(B, both([(6.0, 26.4), (6.0, 40.7)]), D2, .1)
    for s in S_:
        plate_(B, side([(6.02, 26.5), (6.02, 28.9)], s), D2-.1, D2+.8); plate_(B, side([(6.02, 30.5), (6.02, 40.6)], s), D2-.1, D2+.8); B.tube([(s*6.05, 11.6, 27.0), (s*6.05, 11.6, 40.4)], .06, 6, 'grey')
        for y in (10.75, 11.25): B.lathe([(.05, -3.6), (.11, -3.3), (.11, 3.3), (.05, 3.6), (0, 3.6)], s*6.25, y, 34.6, 'z', 12, 'grey'); [B.box(.3, .1, .14, s*6.12, y-.1, z, .02, 'grey') for z in (32.6, 36.6)]
        for z, y in ((39.6, 10.9), (36.4, 11.95), (33.2, 11.95), (29.0, 11.0)): eye(B, s*6.0, y, z, s*pi/2, .2)
        # her director on a slim post that bellies out of the screen
        x, z = 6.4, 29.7; B.lathe([(.2, 11.0), (.62, 11.15), (.86, 11.5), (.9, 12.0), (.9, D2+.78), (.84, D2+.8), (.84, D2), (0, D2)], s*x, 0, z, 'y', 40, 'grey'); B.lathe([(.46, D2), (.46, 14.3), (.52, 14.5), (0, 14.5)], s*x, 0, z, 'y', 32, 'grey'); director_ha(B, s*x, 14.5, z, 0 if s > 0 else 0)
        # the tall capped post, its short rangefinder clipped across the back
        x, z = 5.05, 37.75; B.lathe([(.68, D2), (.68, 15.85), (.72, 15.9), (.72, 16.55), (.66, 16.62), (0, 16.62)], s*x, 0, z, 'y', 40, 'grey'); B.lathe([(.12, -2.1), (.14, -2.05), (.14, 2.05), (.12, 2.1), (0, 2.1)], s*(x+.5), 15.6, z+.2, 'z', 16, 'grey')
        # the covered boat under the platform, the locker and the lamp abreast her director
        B.loft([[(s*(4.5+w*math.cos(a)), D2+y+.22*max(0, math.sin(a)), 35.8+l*1.2) for a in [2*pi*i/20 for i in range(20)]] for l, w, y in ((-1.7, .05, 1.0), (-1.45, .5, 1.0), (-.7, .8, 1.0), (.7, .8, 1.0), (1.45, .5, 1.0), (1.7, .05, 1.0))], 'grey'); B.box(1.15, .8, 2.6, s*4.5, D2+.42, 35.8, .1, 'grey')
        box_(B, s*4.6, D2, 31.6, .9, 1.3, 1.1); B.cube(1.0, .05, 1.2, s*4.6, D2+1.33, 31.6, 'grey'); lamp_(B, s*6.2, D2, 27.7, s*.9)
    # below the middle platform: a narrow house; abaft it the round-shouldered one that carries her upper deck
    body(B, both([(1.25, 34.6), (1.25, 39.0)]), D2, DM-.1); [B.door(s*1.25, D2+.1, 37.9, X(s), .75, 1.75) for s in S_]
    sh = [(4.75, 27.4), (4.75, 33.0)]+[(3.75+1.0*math.sin(t), 33.2+1.05*math.cos(t)) for t in [lerp(pi/2, .0, i/8) for i in range(1, 9)]]+[(1.5, 34.3)]
    B.prism(both(sh), D2, D3-.14, 'grey', bottom=False)
    for s in S_:
        eye(B, s*4.75, 16.3, 31.2, s*pi/2, .2); eye(B, s*4.75, 16.3, 28.7, s*pi/2, .2); B.tube([(s*3.0, 17.1, 34.4), (s*4.0, 17.1, 34.35), (s*4.78, 16.9, 33.2), (s*4.8, 15.9, 31.9), (s*4.8, 15.75, 29.2)], .05, 6, 'grey'); B.door(s*4.75, D2+.1, 29.8, X(s), .75, 1.75)
    deck_(B, both(MP), DM, .14)
    for s in S_: plate_(B, side(MP[:-1]+[(1.0, 43.6)], s), DM-.16, DM+.92); B.door(s*2.2, D2+.1, 34.3, 'z+', .8, 1.75)
    lw = [(1.5, 35.4), (1.5, 39.2), (.85, 40.0), (0, 40.0)]; body(B, both(lw), DM, D3-.1)
    for s in S_:
        eye(B, s*1.5, 16.75, 38.2, s*pi/2, .2); eye(B, s*1.5, 16.9, 36.0, s*pi/2, .2); B.box(.06, .62, .55, s*1.52, 16.35, 37.3, .02, 'grey'); B.box(.06, .8, .5, s*1.52, 16.3, 36.6, .02, 'grey'); eye(B, s*1.2, 16.75, 39.57, s*.7, .2)
        steps(B, (s*.95, DM, 34.55), (s*2.6, D3, 34.55) if False else (s*.95, D3-.1, 34.55+.01), .6) if False else ladder(B, s*2.2, DM, D3-.1, 34.36, 'z+')
    # her upper platform: its deck runs aft past the tripod's feet to her funnel; a plain screen round the front
    d3 = DK3+WG[1:]; deck_(B, both(d3), D3, .36)
    plate_(B, both(WG), D3-.1, D3+1.1)
    for s in S_: rail_(B, side([(3.2, 36.2), (3.75, 34.65), (4.4, 34.05), (4.75, 32.9), (4.85, 27.5)], s), D3, every=1.15)
    rail_(B, [(-4.85, 27.5), (4.85, 27.5)], D3)
    # the storey under the overhang: her windows all round its front
    body(B, both(T2), D3, CL, foot=False)
    yw = 19.1
    for s in S_:
        for x in ((0, .62) if s > 0 else (.62,)): B.push(T(s*x, yw, 39.76)); light(B, .3, .38, rim=.02); B.pop()
        eye(B, s*2.35, 19.6, 34.9, s*pi/2, .24); B.door(s*2.35, D3+.05, 33.9, X(s), .75, 1.8)
    panes(B, (2.35, 38.37), (1.0, 39.75), yw, (.9, .64, .36, .08), .3, .38, rim=.02); panes(B, (2.35, 33.3), (2.35, 38.37), yw, (.9, .76, .62, .4), .36, .4, 'glass', rim=.02)
    # the tower: over the overhang it stands full out to either side, flat plate, and comes right down at the front of her windows
    tw = both(TW); B.prism(tw, CL, SL-.05, 'grey'); B.prism(both([(4.05, 32.3), (4.05, 35.25)]), SL-.06, D4-.06, 'grey', bottom=False); [B.tube(at_(side([(4.05, 32.3), (4.05, 35.25)], s), D4-.05), .07, 7, 'grey') or B.tube(at_(side([(4.05, 35.25)]+TW[1:5], s), SL-.04), .045, 6, 'grey') or B.tube(at_(side([(2.4, 38.35)]+TW[1:5][::-1]+[(4.05, 32.3)], s), CL), .045, 6, 'grey') for s in S_]; B.prism(both([(3.3, 34.0), (3.3, 36.0), (2.6, 37.3), (.85, 39.0), (0, 39.0)]), SL-.06, D4-.06, 'grey', bottom=False)
    for s in S_:
        # the pipe run under the overhang, the square opening abaft in the side and the step in its upper edge
        B.tube([(s*2.42, D3+.3, 38.3), (s*2.42, 20.0, 38.3), (s*2.45, 20.3, 38.2), (s*2.55, 20.38, 37.9), (s*3.4, 20.38, 37.0), (s*3.7, 20.38, 33.4)], .05, 7, 'grey'); B.tube([(s*2.9, 20.35, 37.8), (s*3.0, 20.0, 37.5), (s*3.55, 20.0, 36.9), (s*3.55, 20.35, 34.9)], .05, 7, 'dark')
        B.push(T(s*4.05, 22.3, 33.85) @ RY(s*pi/2)); light(B, 2.3, .95, 'dark', .05); B.cube(.08, .95, .06, s*.0, 0, .02, 'grey'); B.pop()
        solid(B, [(s*4.06, 21.75, 32.3), (s*4.06, D4, 32.3), (s*3.3, D4, 31.6), (s*3.3, 21.75, 31.6), (s*3.0, 21.75, 32.3), (s*3.0, D4, 32.3)], [(0, 1, 2, 3), (0, 3, 4), (1, 5, 2), (0, 4, 5, 1), (2, 5, 4, 3)])
        # the little canopy on her cheek, under the walk
        n = .74; cx, cz = lerp(2.35, 1.0, .5), lerp(38.37, 39.75, .5)
        with B.at(T(s*cx, 22.3, cz) @ RY(s*math.atan2(2.35, 2.35))):
            solid(B, [(-.78, .42, 0), (.78, .42, 0), (.78, 0, .6), (-.78, 0, .6), (-.78, .1, 0), (.78, .1, 0)], [(0, 3, 2, 1), (0, 4, 3), (1, 2, 5), (3, 4, 5, 2)]); [B.beam((e, 0, .55), (e*.9, -.55, .02), .04, .05, 'grey') for e in (-.72, .72)]
    # the walk round its head, glazed all along, a slat of a sill; her open bridge's floor is its roof
    wk = [(3.35, 37.95), (1.05, 40.25), (0, 40.25)]; B.prism(both(wk)+[(-2.6, 37.6), (2.6, 37.6)], SL-.1, SL, 'grey'); ik = both([(2.9, 38.0), (.95, 39.75), (0, 39.75)])
    B.wall(both(wk), SL, SL+.2, .05); [post(B, s*lerp(3.3, 1.05, t), lerp(37.95, 40.2, t), SL, D4-.05, .045) for s in S_ for t in (0, .3, .6, 1.0)]; post(B, 0, 40.25, SL, D4-.05, .045)
    B.add([(x, y, z) for y in (SL+.2, D4-.16) for x, z in both([(3.25, 37.95), (1.03, 40.2), (0, 40.2)])], [(i, i+1, i+6, i+5) for i in range(4)], 'black')
    for s in S_:
        for t in (.1, .5, .9): B.push(T(s*lerp(3.35, 1.0, t), 0, lerp(37.4, 39.75, t)) @ RY(s*.82)); B.side([(0, SL-.1), (.42, SL-.1), (0, SL-.75)], .05, 0, mat='grey'); B.pop()
        # the round-shouldered cabin at its after end, a flat slab over all
        B.lathe([(.85, SL-.05), (.85, D4-.1), (0, D4-.1)], s*3.1, 0, 36.0, 'y', 36, 'grey'); B.prism(side([(3.95, 35.2), (3.95, 36.0), (3.1, 36.85), (2.2, 36.85), (2.2, 34.9)], s), SL-.05, D4-.1, 'grey')
    sl = [(4.1, 32.2), (4.1, 34.8), (4.05, 36.2), (3.35, 37.9), (1.1, 40.32), (0, 40.32)]; deck_(B, both(sl), D4, .12)
    # her open bridge: a tall plain screen, square across the front, its corners barely turned
    cp = [(2.0, 36.3), (2.0, 39.5), (1.9, 39.8), (1.65, 39.98), (0, 40.0)]; plate_(B, both(cp), D4-.06, CP)
    B.prism(both([(1.95, 36.3), (1.95, 39.5), (1.6, 39.9), (0, 39.92)]), D4, D4+.35, 'deck')
    for s in S_:
        B.lathe([(.4, D4+.85), (.4, CP-.03), (.34, CP), (0, CP)], s*2.0, 0, 38.7, 'y', 28, 'grey'); B.lathe([(.4, D4+.85), (.25, D4+.65), (0, D4+.6)], s*1.98, 0, 38.7, 'y', 28, 'grey')
        for x, z, h in ((1.3, 39.3, 1.0), (.75, 39.5, .9), (1.45, 37.6, 1.05)): B.lathe([(.14, 0), (.14, h*.8), (.24, h*.85), (.24, h), (0, h+.06)], s*x, D4+.35, z, 'y', 18, 'grey'); B.cyl(.07, .42, s*x, D4+.35+h+.1, z+.05, 'z', 12, .01, 'dark')
    B.box(1.1, 1.1, .5, 0, D4+.9, 38.9, .05, 'grey'); B.lathe([(.28, 0), (.28, .95), (.2, 1.05), (.2, 1.3), (0, 1.35)], 0, D4+.35, 37.9, 'y', 22, 'grey')
    # abaft it the hut with its squared windows, and the curved screen on its roof about the mast
    ht = [(2.7, 32.2), (2.95, 35.1), (2.1, 36.25), (0, 36.4)]; B.prism(both(ht), D4, RF-.06, 'grey', bottom=False); deck_(B, both([(x*1.02, z+.03) for x, z in ht]), RF, .08)
    for s in S_:
        panes(B, (2.7, 32.2), (2.95, 35.1), D4+.62, (.86,), .5, .52); panes(B, (2.7, 32.2), (2.95, 35.1), D4+.7, (.22, .4), .42, .42, 'glass'); panes(B, (2.7, 32.2), (2.95, 35.1), D4+.5, (.62,), .6, .8, 'grey')
        for z in (33.2, 34.6): post(B, s*3.6, z, D4, D4+.75, .05); B.box(.14, .14, .4, s*3.65, D4+.82, z, .02, 'dark')
    sc = [(2.6, 32.3), (2.75, 34.0)]+[(1.35+1.4*math.sin(t), 34.0+.8*math.cos(t)) for t in [lerp(pi/2, 0, i/6) for i in range(1, 7)]]+[(.85, 34.75)]
    for s in S_: plate_(B, side(sc, s), RF-.02, RF+.82)
    rail_(B, [(2.3, 32.4), (-2.3, 32.4)], RF)
    # the round platforms abaft her tower, hung off the legs of her tripod
    for s in S_:
        x, z = 3.7, 31.0; B.lathe([(0, 19.55), (1.1, 19.6), (1.22, 19.75), (1.22, 20.95), (1.16, 20.98), (1.16, 19.95), (0, 19.95)], s*x, 0, z, 'y', 44, 'grey'); [B.cyl(.11, .9, s*x+e, 20.95, z+.1, 'z', 14, .01, 'grey') for e in (-.3, .3)]; B.box(.7, .5, .5, s*x, 20.5, z, .05, 'grey'); B.box(.5, .7, .6, s*(x+.2), 20.35, 32.4, .03, 'grey')
        body(B, side([(1.9, 28.1), (4.0, 28.1), (4.0, 30.6), (1.9, 31.9)], s), D3, 19.7); eye(B, s*4.0, 19.0, 29.0, s*pi/2, .2); lamp_(B, s*4.35, D3, 27.9+.3, s*1.0, .42)
def lamp_(p, x, y, z, yaw, r=.42):
    "a signalling lamp on its stalk"
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(.2, 0), (.2, .08), (.1, .2), (.1, 1.25), (0, 1.25)], ax='y', seg=16, mat='grey'); p.lathe([(0, -.3), (r*.8, -.24), (r, .0), (r, .3), (r-.05, .32)], 0, 1.25+r, 0, 'z', 26, 'dark'); p.lathe([(r-.05, .29), (0, .31)], 0, 1.25+r, 0, 'z', 26, 'glass')
def director_ha(p, x, y, z, yaw):
    "the high-angle director as the pictures have it: a faceted tub, a canvas hood of soft folds over it, a rangefinder's arms out either side"
    with p.at(T(x, y, z) @ RY(yaw)):
        o = lambda w, l, c, v: [(a, v, b) for a, b in ((-w+c, -l), (w-c, -l), (w, -l+c), (w, l-c), (w-c, l), (-w+c, l), (-w, l-c), (-w, -l+c))]
        p.box(1.5, .5, 2.3, 0, -.05, 0, .05, 'grey'); p.loft([o(1.1, 1.2, .4, .05), o(1.32, 1.45, .5, .35), o(1.32, 1.45, .5, 1.3)], 'grey')
        p.loft([[(a*k, v, b*k2+d) for a, b in oval_(1.36, 1.5, 0, .35, 36)] for v, k, k2, d in ((1.22, 1.0, 1.0, 0), (1.5, 1.03, 1.03, 0), (1.85, 1.0, 1.0, 0), (2.25, .86, .86, -.05), (2.52, .6, .6, -.1), (2.62, .2, .2, -.1))], 'grey')
        for d in (-1.1, -.7, -.3, .1, .5, .9): p.tube([(1.44*math.sqrt(max(.0, 1-(d/1.62)**2))*math.cos(t), 1.5+1.13*math.sin(t)*math.sqrt(max(0, 1-(d/1.75)**2)), d) for t in [lerp(0, pi, i/14) for i in range(15)]], .085, 8, 'grey')
        for s in S_: p.lathe([(.26, 0), (.26, .5), (.12, .58), (.12, 1.5), (.2, 1.52), (.2, 1.85), (0, 1.85)], s*1.1, .85, .3, 'x' if s > 0 else '-x', 20, 'grey')
        p.cube(.5, .4, .05, .3, .85, 1.31, 'glass')


# ---- her foremast ---------------------------------------------------------------------------------------------------------------------------------------------------
def strut(q, v): t = (v-D1)/(ST-D1); return (q*lerp(3.6, .55, t), v, lerp(30.3, 33.35, t))
def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, D1, ZM), (0, 25.2, ZM)], .7, 30, 'grey'); M_.tube([(0, 25.2, ZM), (0, ST+.1, ZM)], .7, 30, 'dark')
    for q in S_:
        M_.tube([strut(q, D1), strut(q, 24.2)], .54, 24, 'grey'); M_.tube([strut(q, 24.2), strut(q, ST)], .54, 24, 'dark')
        a = strut(q, 21.0); b = strut(q, 26.3); d = (Vector(b)-Vector(a)).normalized(); M_.tube([a, b], .62, 24, 'grey')
        M_.tube([(q*.35, 25.5, ZM+.62), (q*.35, ST-1.6, ZM+.62), (q*.75, ST-.9, ZM+.3), (q*.9, ST-.15, ZM-.2)], .06, 7, 'grey')
    v = 25.6
    while v < ST-1.2: M_.tube([(-.22, v, ZM+.64), (-.22, v, ZM+.84), (.22, v, ZM+.84), (.22, v, ZM+.64)], .016, 4, 'rail'); v += .35
    # the lookouts' platform: a tongue aft, its ribs run down to the mast, small steps to either hand for a man and a glass
    o = both([(.9, 29.6), (1.5, 31.2), (1.5, 33.6), (1.1, 34.9), (0, 35.1)]); deck_(M_, o, TL, .12, 'dark'); rail_(M_, [(1.45, 33.4), (1.45, 31.2), (.85, 29.7), (-.85, 29.7), (-1.45, 31.2), (-1.45, 33.4)], TL, every=.9)
    M_.side([(ZM-.4, TL-.1), (30.0, TL-.1), (30.6, TL-.35), (ZM-.4, TL-1.7)], .1, 0, mat='dark')
    for q in S_: M_.box(1.3, .1, 1.1, q*1.35, TL-.15, ZM+.6, .02, 'dark'); solid(M_, [(q*.3, TL-.2, ZM+.5), (q*1.95, TL-.2, ZM+.6), (q*.3, TL-1.8, ZM+.5), (q*.35, TL-.2, ZM+.65), (q*1.95, TL-.2, ZM+.7), (q*.35, TL-1.8, ZM+.65)], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (0, 2, 5, 3)], 'dark'); M_.lathe([(.28, 0), (.28, .3), (.12, .4), (.12, .9), (0, .9)], q*1.5, TL-.1, ZM+.7, 'y', 18, 'grey'); M_.box(.2, .25, .5, q*1.5, TL+.95, ZM+.75, .03, 'dark')
    yard_on(M_, TL-.02, 31.0, 10.3, .085)
    for q in S_:                                                                            # the signal halyards' drops under the yard
        M_.tube([(q*lerp(2.0, 10.2, i/12), TL-.1-.9*math.sin(pi*i/12)**.8-.25*math.sin(pi*i/6)**2, 31.0) for i in range(13)], .03, 5, 'rail')
    # the star: thin dark wings drawn to points, deep ribs under it running down into the mast
    s_ = [(2.6, 29.0), (4.05, 31.8), (4.35, 35.4), (3.55, 40.9), (0, 40.2)]; o = both(s_); deck_(M_, o, ST, .1, 'deck'); M_.prism(o, ST-.16, ST-.1, 'dark')
    for q in S_:
        for (x, z), d in (((2.5, 29.1), 1.55), ((4.2, 33.4), 1.5), ((3.5, 40.8), 1.75)):
            r = math.dist((x, z), (0, ZM)); M_.push(T(0, ST-.12, ZM) @ RY(math.atan2(q*x, z-ZM))); M_.side([(.3, 0), (r, 0), (r, -.1), (.3, -d-.35)], .09, 0, mat='dark'); M_.pop()
        a = [(0, ST-.14, 40.3), (q*3.5, ST-.14, 40.9), (q*4.3, ST-.14, 35.2), (q*4.0, ST-.14, 31.8), (q*2.55, ST-.14, 29.1), (0, ST-.14, 29.1)]; b_ = [(q*.7*math.sin(t), ST-1.9, ZM+.1+.75*math.cos(t)) for t in (0, .5, 1.2, 1.8, 2.6, pi)]
        M_.add(a+b_, [((i, i+1, 7+i), (i, 7+i, 6+i))[k] if q > 0 else ((i, 7+i, i+1), (i, 6+i, 7+i))[k] for i in range(5) for k in (0, 1)], 'dark'); M_.add([v for v in a+b_], [((i, 7+i, i+1), (i, 6+i, 7+i))[k] if q > 0 else ((i, i+1, 7+i), (i, 7+i, 6+i))[k] for i in range(5) for k in (0, 1)], 'dark')
    rail_(M_, [(3.1, 31.2), (2.4, 29.2), (-2.4, 29.2), (-3.1, 31.2)], ST)
    # the control top on it: a tall flat-faced front half under a deep band, the after half a step lower behind open rails
    f = [(2.95, 36.2), (2.95, 37.1), (2.6, 38.2), (1.3, 39.45), (0, 39.5)]; h = [(2.1, 31.2), (2.75, 31.9), (2.95, 33.4), (2.95, 36.2)]; T1 = 35.2; T0 = 34.35
    B_ = both(f)+[(-2.0, 36.2), (2.0, 36.2)]; M_.prism(B_, ST, T1, 'grey', bottom=False); M_.tube(at_(both(f), T1), .07, 7, 'grey'); M_.tube(at_(both(f), T1-.48), .03, 5, 'grey')
    M_.prism(both(h), ST, T0, 'grey', bottom=False); M_.wall(both(h[::-1])[::-1] if False else h[::-1]+[(-x, z) for x, z in h], T0-.42, T0+.02, .06); M_.tube(at_(h[::-1]+[(-x, z) for x, z in h], T0), .05, 6, 'grey')
    [(M_.tube(at_(q, v+.5), .05, 6, 'grey'), [M_.rod((x, v, z), (x, v+.5, z), .025, 5, 'grey') for x, z in sweep_(q)]) for q, v in ((both([(x*1.06, z*1.003) for x, z in f]), T1), (h[::-1]+[(-x, z) for x, z in h], T0))]
    for q in S_: M_.box(.34, .45, .3, q*3.0, ST+.55, 32.6, .03, 'grey'); M_.cube(.05, .2, .18, q*3.18, ST+.6, 32.6, 'glass'); M_.box(.3, .45, .3, q*1.5, ST+.45, 39.6, .03, 'grey')
    # the director: a round trunk, the smooth hood humped over it, the square back with her rangefinder's arms
    zc = 34.1; M_.lathe([(1.6, T0-.1), (1.6, 35.75), (0, 35.75)], 0, 0, zc, 'y', 48, 'grey')
    stack(M_, [(35.75, 1.68, 1.75, 0), (35.85, 1.75, 1.82, 0), (36.6, 1.75, 1.8, 0), (37.0, 1.7, 1.62, -.12), (37.45, 1.58, 1.28, -.4), (37.85, 1.38, .9, -.72), (37.98, 1.2, .78, -.78)], zc, sq=.35)
    M_.box(2.4, 1.75, 1.1, 0, 37.25, zc-1.55, .1, 'grey')
    for q in S_: M_.beam((q*.5, 37.0, zc+1.55), (q*.5, 37.95, zc+.35), .06, .08, 'grey')
    def trough(y, z, h, d, half, n):                                                        # an aerial in its trough: ribs across an open face, round-nosed ends
        M_.prism([(-half, z-d), (half, z-d), (half+.3, z-d*.6), (half+.3, z+d*.1), (half, z+d*.4), (-half, z+d*.4), (-half-.3, z+d*.1), (-half-.3, z-d*.6)], y, y+h, 'grey'); M_.cube(2*half-.1, h-.22, .05, 0, y+h/2, z+d*.4+.01, 'dark'); [M_.cube(.05, h, .16, lerp(-half, half, i/n), y+h/2, z+d*.4+.06, 'grey') for i in range(n+1)]; [M_.tube([(-half, y+h*v, z+d*.4+.12), (half, y+h*v, z+d*.4+.12)], .03, 5, 'grey') for v in (.0, .45, 1.0)]
    trough(38.25, 34.7, .75, .6, 2.75, 26); trough(36.2, 37.1, .7, .6, 1.75, 16); M_.box(1.0, .2, 1.4, 0, 36.0, 36.0, .03, 'grey')
    for x in (-2.0, -1.0, 0, 1.0, 2.0): M_.rod((x*.6, 37.85, zc-.2), (x, 38.3, 34.4), .055, 7, 'grey'); M_.rod((x*.6, 37.8, zc-1.0), (x, 38.3, 34.3), .05, 7, 'grey')
    M_.rod((2.3, T1, 38.2), (2.3, T1+1.5, 38.2), .05, 7, 'grey'); [M_.lathe([(0, -.1), (.13, 0), (0, .1)], 2.3+.34*math.cos(a), T1+1.5, 38.2+.34*math.sin(a), 'y', 10, 'dark') for a in (0, 2.1, 4.2)]; [M_.rod((2.3, T1+1.5, 38.2), (2.3+.34*math.cos(a), T1+1.5, 38.2+.34*math.sin(a)), .02, 4, 'grey') for a in (0, 2.1, 4.2)]
    # the after yard on its pole, a bent lamp-bracket at each wing
    yard_on(M_, T1+.1, 29.3, 6.6, .07); M_.rod((0, ST, 29.3), (0, T1+.3, 29.3), .09, 10, 'grey')
    for q in S_: M_.rod((q*6.4, T1+.05, 29.3), (q*2.4, ST, 28.6), .035, 5, 'grey'); M_.tube([(q*3.1, ST+1.0, 28.5), (q*2.75, ST+.8, 28.9), (q*2.7, ST, 29.0), (q*2.75, ST-.8, 28.9), (q*3.1, ST-1.0, 28.5)], .045, 7, 'dark')


# ---- her funnels --------------------------------------------------------------------------------------------------------------------------------------------------------
FU = [(22.65, 3.1, 4.3, 12.5, (5.85, 17.4, 25.1)), (3.0, 3.3, 4.1, 12.3, (5.35, -3.0, 8.0))]
def funnels(out):
    B = P('Funnels'); out.append(B); B.crease = 30
    for k, (z, w, l, y0, (hx, za, zf)) in enumerate(FU):
        o = lambda g, v: [(x, v, c) for x, c in oval_(w*g, l*g, z, .22, 64)]; r_ = .55
        bb = [(hx-r_+r_*math.sin(t), (zf-r_+r_*math.cos(t))) for t in [lerp(0, pi/2, i/5) for i in range(6)]]; bb = bb+[(x, za+zf-c) for x, c in bb[::-1]]; bb = bb[::-1]; bb = both(bb)
        B.prism(bb, D1-.02, y0-.1, 'grey', bottom=False); deck_(B, [(x*1.03, (za+zf)/2+(c-(za+zf)/2)*1.02) for x, c in bb], y0, .16, 'grey')
        for s in S_:                                                                        # a band of wire mesh all along the casing's side, its frames
            B.cube(.05, .8, zf-za-2.0, s*(hx+.005), y0-.75, (za+zf)/2, 'dark'); [B.beam((s*(hx+.05), y0-1.2, c), (s*(hx+.05), y0-.3, c), .1, .07, 'grey') for c in [lerp(za+1, zf-1, i/6) for i in range(7)]]; B.tube([(s*(hx+.05), y0-1.18, za+1), (s*(hx+.05), y0-1.18, zf-1)], .045, 5, 'grey'); B.door(s*(hx), D1+.1, za+.7, 'x+' if s > 0 else 'x-', .7, 1.5) if k == 0 else None
        B.loft([o(1.24, y0), o(1.22, y0+.2), o(1.08, y0+.42), o(.975, y0+.7), o(.93, y0+1.3)], 'grey', caps=False)
        B.loft([o(.93, y0+1.3), o(.93, 21.6)], 'grey', caps=False); B.loft([o(.93, 21.6), o(.93, FT1-.95), o(1.0, FT1-.3), o(1.005, FT1-.24), o(.97, FT1), o(.9, FT1-.1), o(.9, FT1-2.6)], 'black', caps=False); c = o(.9, FT1-2.6); B.add(c, [tuple(range(len(c)))[::-1], tuple(range(len(c)))], 'black')
        for v in (17.3, 21.75): B.tube(o(.945, v), .055, 7, 'grey', closed=True)
        for i in range(3, 64, 9): B.box(.14, .2, .14, *o(.955, 23.0)[i], .02, 'grey')
        # the cage over the mouth
        for i in range(0, 64, 8): a, b = o(.98, FT1)[i], o(.45, FT1+.62)[i]; B.tube([tuple(lerp(a[j], b[j], t)+(.3*math.sin(pi*t) if j == 1 else 0) for j in range(3)) for t in (0, .25, .5, .75, 1)], .035, 5, 'rail')
        for g, v in ((.45, .62), (.78, .5)): B.tube(o(g, FT1+v), .03, 5, 'rail', closed=True)
        # four fat steam pipes, bent out at their heads
        for s in S_:
            for e, bent in ((.9, 0), (.99, 0), (-.72, 1)) if k == 0 else ((.62, 0), (-.78, 1)):
                x = s*(w*.93*math.sqrt(1-e*e)+.2+(.1 if e > .95 else 0)); c = z+l*.93*e+(.16 if e > .95 else 0); h = 0 if bent else -1.0; B.tube([(x, y0+.3, c), (x, 20.9+h, c), (x+s*.12, 21.3+h, c), (x+s*.4, 21.55+h, c)], .24, 16, 'grey'); [B.ring(.27, .045, x, v, c, 'y', 18, 6, 'grey') for v in (14.6, 17.3, 20.4+h)]; B.lathe([(.25, 0), (.27, .03), (.27, .12), (.2, .12), (.18, .02), (0, .02)], x+s*.4, 21.55+h, c, 'x' if s > 0 else '-x', 16, 'grey')


# ---- between her funnels and abaft them --------------------------------------------------------------------------------------------------------------------------------------
def midships(out):
    A = P('Midships'); out.append(A); A.crease = 28
    a = both([(4.3, 8.2), (4.3, 14.5)]); A.prism(a, D1-.02, 13.55, 'grey', bottom=False); deck_(A, [(x*1.02, 11.35+(z-11.35)*1.03) for x, z in a], 13.62, .12, 'grey')
    c = [(.6, 9.4), (.6, 13.8), (-1.8, 13.8), (-1.8, 9.4)]; A.prism(c, 13.6, 17.2, 'grey', bottom=False); deck_(A, [(.68, 9.3), (.68, 13.9), (-1.88, 13.9), (-1.88, 9.3)], 17.26, .1, 'grey')
    x, z = -.85, 12.0; A.lathe([(.85, 17.2), (.85, 19.45), (.8, 19.55), (.3, 19.6), (.2, 20.1), (.12, 20.3), (0, 20.3)], x, 0, z, 'y', 36, 'grey'); ladder(A, .6, 13.8, 17.2, 13.0, 'x+')
    [A.beam((.66, 16.6, 12.4-e), (.95, 15.6, 10.9-e*.3), .05, .05, 'grey') for e in (0, 1.6)]; A.tube([(-.5, 18.6, 12.8), (-.1, 18.7, 13.3), (.1, 21.5, 13.4)], .03, 5, 'rail')
    for s in S_:
        float_(A, T(s*3.1, 13.66, 10.5) @ RY(pi/2) @ RX(-pi/2), 2.9, 1.35); float_(A, T(s*3.1, 14.02, 10.5) @ RY(pi/2) @ RX(-pi/2), 2.9, 1.35)
        A.lathe([(.32, 0), (.32, .7), (.38, .72), (.38, .9), (0, .9)], s*3.2, 11.9, 14.5, 'z', 22, 'grey'); A.lathe([(.32, 0), (.32, .7), (.38, .72), (.38, .9), (0, .9)], s*1.6, 11.9, 14.5, 'z', 22, 'grey'); A.lathe([(.36, 0), (.36, .8), (.48, 1.2), (.46, 1.22), (.3, .9)], s*1.3, 14.9, 8.6, 'x' if s > 0 else '-x', 20, 'grey')
        A.door(s*4.3, D1+.1, 12.9, 'x+' if s > 0 else 'x-', .75, 1.7); [eye(A, s*4.3, 11.8, z, s*pi/2, .2) for z in (9.4, 11.2)]
        launch_(A, s*5.15, 11.75, 11.2, 5.6, 1.5, .85, cabin=False); [A.beam((s*4.3, 11.7, z), (s*5.8, 11.7, z), .14, .1, 'grey') for z in (9.8, 12.6)]
        # the derrick at its shoulder: a stout post, the boom topped up over her deck
        x, z = 5.3, 6.3; A.lathe([(.4, D1), (.4, 10.3), (.34, 10.5), (.34, 17.3), (.42, 17.35), (.42, 17.55), (0, 17.55)], s*x, 0, z, 'y', 24, 'grey'); A.rungs(s*(x+.34), 10.8, 17.2, z, 'x+' if s > 0 else 'x-', .36, .33, .1)
        p0, p1 = Vector((s*5.2, 11.1, 5.7)), Vector((s*3.5, 15.9, -5.6)); A.tube([p0+(p1-p0)*t for t in (0, .5, 1)], .17, 14, 'grey'); A.rod((s*x, 17.4, z), tuple(p1), .025, 5, 'rail'); A.rod(tuple(p1), (s*3.5, 14.0, -5.6), .025, 5, 'rail'); A.box(.3, .5, .25, s*3.5, 13.8, -5.6, .04, 'dark')
        A.cyl(.42, .9, s*6.2, D1+.75, 7.0, 'x', 22, .03, 'grey'); A.box(1.2, .5, .9, s*6.2, D1+.25, 7.0, .04, 'grey')
        for z in (4.4, 2.6): box_(A, s*7.1, D1, z, .9, .6, 1.5)
        # her searchlights abreast the after funnel
        lampstand(A, s*6.0, -3.7, 13.35, 1.0, 1.95); LAMPS.append((6.0, 13.35, -3.7, s)) if s > 0 else None
    # the raft store and the low houses between her boats
    for q, y in (([(2.1, -8.6), (2.1, -4.9)], 14.95), ([(1.9, -23.4), (1.9, -18.6)], 12.1), ([(1.5, -12.2), (1.5, -9.4)], 11.9)):
        b = both(q); A.prism(b, D1-.01, y, 'grey', bottom=False); deck_(A, [(x*1.06, sum(c for _, c in q)/2+(z-sum(c for _, c in q)/2)*1.07) for x, z in b], y+.05, .1, 'grey'); [A.push(T(s*q[0][0], y-.6, lerp(q[0][1], q[1][1], t)) @ RY(s*pi/2)) or light(A, .62, .5) or A.pop() for s in S_ for t in (.2, .5, .8)]
    for s in S_:
        for j in range(2): A.ring(.75, .24, -1.0, 15.25+.46*j, -6.7+s*.95, 'y', 30, 10, 'red')
def lampstand(A, x, z, v, r, R):
    A.lathe([(r, D1), (r, v-.95), (r+.2, v-.7), (R-.1, v-.5), (R, v-.4), (R, v+.38), (R-.06, v+.4), (R-.06, v), (0, v)], x, 0, z, 'y', 44, 'grey')


# ---- her boats ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def launch_(p, x, y, z, L_, W_, H_, yaw=0.0, cabin=True, canvas=True):
    "a boat of hers: white strakes, planked decks; a picket boat has her glazed cuddy and the long canvas hood abaft"
    n, m = 22, 7
    def at(t, u): k = max(0, t); j = max(0, -t); return W_/2*(1-.97*k**2.5)*(1-.26*j**3)*(math.sin(pi/2*min(1, 1.08*u))**.6 if u else .05), lerp(.5*k**4*H_, H_*(1+.22*k*k), u), t*L_/2-.05*L_*(1-u)*k**3
    with p.at(T(x, y, z) @ RY(yaw)):
        R = [[at(-1+2*i/n, j/m) for j in range(m+1)] for i in range(n+1)]; w = m+1
        for s in S_: p.add([(s*a, b, c) for r in R for a, b, c in r], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if s > 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(m)], 'white'); p.tube([(s*r[-1][0], r[-1][1], r[-1][2]) for r in R], .06, 6, 'wood'); p.tube([(s*(r[-3][0]+.01), r[-3][1], r[-3][2]) for r in R], .03, 5, 'grey')
        p.add(list(R[0])+[(-a, b, c) for a, b, c in R[0]], [(j+1, j, w+j, w+j+1) for j in range(m)], 'white')
        d = H_*(.72 if not cabin else .97); p.add([(s*r[-1][0]*.98, d if not cabin else r[-1][1]-.03, r[-1][2]) for r in R for s in S_], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'wood')
        hw = lambda t: at(t, 1)[0]
        if cabin:
            o = [(hw(.3)*.62, .3*L_/2), (hw(.0)*.72, .0), (-hw(.0)*.72, 0), (-hw(.3)*.62, .3*L_/2)]; p.loft([[(a, H_*.95, b) for a, b in o], [(a*.9, H_+.72, b-.1*(b > .1)) for a, b in o], [(a*.8, H_+.8, b-.2*(b > .1)) for a, b in o]], 'white')
            for e in (-.45, 0, .45): p.cube(.36, .32, .04, e*W_*.28, H_+.5, .3*L_/2-.02, 'glass')
            for s in S_: p.push(T(s*hw(.12)*.66, H_+.48, .15*L_/2) @ RY(s*pi/2)); p.cube(.5, .3, .05, 0, 0, .02, 'glass'); p.pop()
            a, b = -.06*L_/2, -.66*L_/2; p.loft([[(hw(-.3)*.74*math.cos(t), H_*.9+.82*math.sin(t)**.7 if 0 < t < pi else H_*.9, c) for t in [pi*i/12 for i in range(13)]] for c in [lerp(a, b, i/5) for i in range(6)]], 'white'); [p.tube([(hw(-.3)*.75*math.cos(t), H_*.9+.84*max(0, math.sin(t))**.7, c) for t in [pi*i/12 for i in range(13)]], .03, 5, 'white') for c in [lerp(a, b, i/3) for i in range(4)]]
            p.box(W_*.5, .1, L_*.12, 0, H_+.0, -.84*L_/2, .02, 'wood')
        else:
            for t in (-.7, -.4, -.1, .2, .5): p.box(2*hw(t)*.95, .06, .26, 0, H_*.86, t*L_/2, .01, 'wood')
            for s in S_: p.tube([(s*hw(t)*.84, H_*.84, t*L_/2) for t in (-.9, -.5, 0, .5, .75)], .05, 5, 'wood')
def boats(out):
    B = P('Boats'); out.append(B); D = D1; B.crease = 32
    for x, z, l, b, h, yw, cab in ((7.6, 11.0, 7.9, 2.2, 1.1, .05, 1), (11.6, 5.6, 7.7, 2.2, 1.1, 0, 1), (-7.6, 11.0, 7.9, 2.2, 1.1, -.05, 1), (-11.6, 5.6, 7.7, 2.2, 1.1, 0, 1),
        (6.9, -14.4, 11.4, 2.7, 1.45, .0, 1), (-6.9, -14.4, 11.4, 2.7, 1.45, 0, 1), (3.7, -12.6, 12.6, 3.0, 1.6, 0, 0), (-3.7, -12.6, 12.6, 3.0, 1.6, 0, 0), (3.6, -11.6, 9.0, 2.3, 1.1, 0, 2), (-3.6, -11.6, 9.0, 2.3, 1.1, 0, 2), (5.3, -26.6, 10.4, 2.5, 1.3, -.05, 1), (-5.3, -26.6, 10.4, 2.5, 1.3, .05, 0), (-7.9, -26.4, 9.6, 2.4, 1.2, .05, 0)):
        v = D+.5+(1.0 if cab == 2 else .35 if z < 0 else 0); launch_(B, x, v, z, l, b, h, yw, cabin=cab > 0)
        if cab < 2:
            with B.at(T(x, 0, z) @ RY(yw)):
                for e in (-.3, .3): B.box(b*.7, .5, .22, 0, D+.24, l*e, .03, 'grey'); [B.beam((s*b*.3, D+.1, l*e), (s*b*.5, D+1.0, l*e), .1, .12, 'grey') for s in S_]; B.tube([(b*.53*math.cos(t), D+.55+h*(1-math.sin(t))*0+h*.25+(h*.85)*math.sin(t), l*e) for t in [lerp(0, pi, i/8) for i in range(9)]], .03, 4, 'white') if False else None
    for s in S_:                                                                            # her sea boats, slung from a pair of tall bent davits
        x, z, v = s*12.7, -35.9, D+1.9; launch_(B, x, v, z, 7.8, 2.1, 1.0, cabin=False)
        for e in (-3.3, 3.3):
            a = s*13.9; B.lathe([(.3, 0), (.3, .1), (.19, .35), (.18, 1.2), (0, 1.2)], a, D, z+e, 'y', 16, 'grey'); B.tube([(a, D+.2, z+e), (a, v+1.4, z+e), (a-s*.05, v+2.0, z+e), (a-s*.25, v+2.55, z+e), (a-s*.6, v+2.9, z+e), (a-s*.95, v+2.9, z+e), (a-s*1.2, v+2.65, z+e)], .13, 12, 'grey'); B.rod((a-s*1.15, v+2.6, z+e), (a-s*1.15, v+1.1, z+e*.85), .03, 5, 'rail'); B.box(.2, .32, .2, a-s*1.15, v+2.35, z+e, .03, 'dark')
        B.beam((s*13.8, v+.55, z-3.5), (s*13.8, v+.55, z+3.5), .18, .18, 'wood'); [B.beam((x+q, D, z+e), (x+q*.6, v+.3, z+e), .12, .12, 'grey') for e in (-2, 2) for q in (-.7, .7)]


# ---- her after control, its lamps, the pom-pom's platform -----------------------------------------------------------------------------------------------------------------------------
AO = [(3.05, -35.3), (3.05, -37.6), (2.05, -42.2), (1.5, -43.9), (.8, -44.7), (0, -44.8)]
def control(out, PC):
    B = P('After_Control'); out.append(B); B.crease = 28; o = both(AO); B.prism(o, D1-.02, AC-.05, 'grey', bottom=False, top=False)
    g = lambda k: both([(x*k+(.1 if x > .1 else 0), -39.6+(z+39.6)*k) for x, z in AO]); deck_(B, g(1.06), AC, .1); ring_ = lambda k, v: [(x, v, z) for x, z in g(k)]
    B.loft([ring_(1.0, AC-.6), ring_(1.07, AC-.35), ring_(1.1, AC-.25)], 'grey', caps=False); plate_(B, g(1.1), AC-.26, AC+.85, closed=True); [B.tube(ring_(1.005, v), .04, 6, 'grey', closed=True) for v in (AC-.62, AC-1.0)]
    B.lathe([(.85, AC), (.85, AC+1.5), (.95, AC+1.7), (0, AC+1.7)], 0, 0, -39.7, 'y', 36, 'grey'); director_ha(B, 0, AC+1.75, -39.7, pi)
    [B.tube([(-.9+.5*i, AC, -36.4), (-.9+.5*i, AC+2.6, -36.4), (-.6+.5*i, AC+3.1, -36.7), (-.3+.5*i, AC+2.9, -37.2)], .05, 7, 'grey') for i in range(2)]
    # the square block at its back, lockers and flag boxes round its foot
    b = both([(1.9, -43.0), (2.1, -46.2)]); B.prism(b, D1-.01, 15.9, 'grey', bottom=False); deck_(B, [(x*1.05, -44.6+(z+44.6)*1.06) for x, z in b], 15.95, .1, 'grey'); eye(B, 1.2, 14.0, -46.2, pi, .22); B.door(-.9, D1+.1, -46.2, 'z-', .75, 1.75)
    for s in S_:
        B.box(1.0, 2.9, 2.4, s*3.0, D1+1.45, -41.0, .05, 'grey'); eye(B, s*2.72, 15.6, -39.2, s*(pi/2+.2), .2); eye(B, s*2.5, 13.2, -40.4, s*(pi/2+.2), .2)
        # lamps: one forward on a full-height drum, one up beside the roof
        lampstand(B, s*4.75, -35.1, AL, .72, 1.6); B.lathe([(.5, AC-2.2), (.9, AC-1.9), (1.4, AC-1.3), (1.4, AC-.3), (1.34, AC-.28), (1.34, AC-.8), (0, AC-.8)], s*2.75, 0, -36.6, 'y', 40, 'grey'); LAMPS.extend([(2.75, AC-.8, -36.6, s), (4.75, AL, -35.1, s)]) if s > 0 else None
        # the machine guns on their stalks, a shallow railed pan about each
        x, z = 6.1, -38.9; B.lathe([(.6, D1), (.6, 12.3), (.95, 12.65), (1.55, 12.85), (1.55, 12.95), (0, 12.95)], s*x, 0, z, 'y', 36, 'grey'); rail_(B, [(s*x+1.5*math.sin(a), z+1.5*math.cos(a)) for a in [2*pi*i/20 for i in range(20)]], 12.95, .85, 1.1, closed=True); quad05(B, s*x, 12.97, z, s*1.9); ladder(B, s*(x+.6), D1+.2, 12.3, z, 'x+' if s > 0 else 'x-')
        for a in (.9, 2.3): box_(B, s*x+.95*math.sin(a), D1, z+.95*math.cos(a), .75, 1.9, .75)
    # the round stand of her after pom-pom, its drum smaller beneath, a flat bay squared off forward
    x, z = PC; B.lathe([(1.95, D1), (1.95, PF-1.0), (2.3, PF-.45), (2.3, PF-.3)], x, 0, z, 'y', 56, 'grey'); q = [(x+3.65, z+3.6)]+[(x+3.65*math.cos(t), z-3.65*math.sin(t)) for t in [pi*i/28 for i in range(29)]]+[(x-3.65, z+3.6)]; deck_(B, q, PF, .35, 'grey'); plate_(B, q, PF-.35, PF+.75, closed=True); B.lathe([(1.8, 0), (1.8, .06), (0, .06)], x, PF, z, 'y', 40, 'grey')
    for a in (.7, 2.3, 3.9, 5.5): B.push(T(x, 0, z) @ RY(a)); B.box(1.2, 1.8, .6, 0, D1+.9, 2.15, .04, 'grey'); B.pop()
    steps(B, (x-2.2, D1, z+6.2), (x-2.2, PF, z+3.6), .75); B.prism([(x+3.3, z+3.3), (x+3.3, z+5.1), (x+1.3, z+5.1), (x+1.3, z+3.3)], D1, D1+2.2, 'grey', bottom=False); B.box(2.3, .1, 2.1, x+2.3, D1+2.25, z+4.2, .02, 'grey'); [B.cube(.03, .5, .45, x+3.32, D1+1.6, z+4.2+e, 'black') for e in (-.55, 0, .55)]; B.lathe([(.3, 0), (.3, .8), (.45, .85), (.45, 1.15), (0, 1.15)], x+4.4, D1, z+2, 'y', 20, 'grey')


# ---- her mainmast ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
MT, MS, MZ = 25.4, 29.3, -29.6
def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; M_.tube([(0, D1, MZ), (0, 23.6, MZ)], .58, 28, 'grey'); M_.tube([(0, 23.5, MZ), (0, MS+.3, MZ)], .56, 28, 'dark')
    st_ = lambda q, v: (q*lerp(3.1, .35, (v-D1)/(24.6-D1)), v, lerp(-34.6, -30.2, (v-D1)/(24.6-D1)))
    for q in S_: M_.tube([st_(q, D1), st_(q, 24.4)], .44, 24, 'grey'); ladder(M_, q*.58, D1+.6, 23.0, MZ, 'x+' if q > 0 else 'x-')
    M_.loft([oval3(1.0, 1.05, MZ-.25, 23.5), oval3(.85, .95, MZ-.2, 24.6), oval3(.75, .8, MZ-.15, MT-.1)], 'dark'); M_.loft([oval3(1.02, 1.07, MZ-.25, 23.0), oval3(1.02, 1.07, MZ-.25, 23.5)], 'grey')
    o = both([(1.1, MZ-1.9), (1.6, MZ-.4), (1.2, MZ+1.4)]); deck_(M_, o, MT, .1, 'dark'); None
    # its star: two long wings athwart, ribs under them, a round-cornered rail above
    o = both([(1.3, MZ-4.2), (2.2, MZ-3.0), (4.9, MZ-.9), (4.9, MZ-.5), (2.5, MZ+1.7), (1.1, MZ+3.1)]); deck_(M_, o, MS, .1, 'dark'); M_.prism(o, MS-.15, MS-.1, 'dark'); M_.tube([(x, MS+.95, z) for x, z in both([(1.2, MZ-3.3), (2.1, MZ-2.2), (2.4, MZ-.5), (2.0, MZ+1.3), (1.0, MZ+2.4)])], .02, 5, 'rail', closed=True); [M_.rod((x, MS+.2, z), (x, MS+.95, z), .018, 4, 'rail') for x, z in both([(1.2, MZ-3.3), (2.1, MZ-2.2), (2.4, MZ-.5), (2.0, MZ+1.3), (1.0, MZ+2.4)])]
    M_.prism(both([(1.3, MZ-3.5), (2.25, MZ-2.3), (2.55, MZ-.5), (2.15, MZ+1.4), (1.1, MZ+2.6)]), MS, MS+.25, 'dark')
    for a, r, d in ((.35, 3.1, 1.3), (pi/2+.12, 4.9, 1.25), (2.75, 4.2, 1.2)):
        for q in S_: M_.push(T(0, MS-.1, MZ) @ RY(q*a)); M_.side([(.3, 0), (r, 0), (r, -.08), (.3, -d-.3)], .09, 0, mat='dark'); M_.pop()
    for q in S_: M_.tube([(q*4.9, MS, MZ-.7), (q*6.9, MS+.05, MZ-.7)], .07, 8, 'dark')
    zt = MZ-1.35; r = table([(MT, .3), (36, .22), (48.2, .08)]); pole(M_, (0, MT-.3, zt), (0, 48.2, zt), r); [M_.box(.9, .4, 1.9, 0, v, MZ-.65, .06, 'dark') for v in (MT+.3, MS-.4)]
    v = MS+1.3
    while v < 46: M_.tube([(-.2, v, zt+r(v)), (-.2, v, zt+r(v)+.2), (.2, v, zt+r(v)+.2), (.2, v, zt+r(v))], .018, 4, 'rail'); v += .42
    yard_on(M_, 42.2, zt, 5.0, .07); yard_on(M_, 45.6, zt+.2, 2.2, .05); M_.tube([(0, MT+.4, MZ-1.9), (0, 32.4, -38.0)], .12, 12, 'grey'); M_.box(.5, 1.0, .6, 0, 43.2, zt, .05, 'dark'); M_.tube([(0, 42.0, zt), (0, 44.6, zt-3.0)], .06, 8, 'grey')
    for q in S_:
        for a, b in (((0, 32.3, -37.9), (q*.3, 36.4, zt)), ((0, 32.3, -37.9), (q*3.2, D1+1, -46)), ((q*4.8, MS, MZ-.7), (q*.2, 41, zt)), ((q*4.8, MS, MZ-.7), (q*.5, 23.4, MZ)), ((q*4.7, MS, MZ-.7), (q*9.6, D1, -20.4)), ((q*4.7, MS, MZ-.7), (q*8.6, D1, -41.8)), ((q*3.6, 42.2, zt), (q*3.0, AC+.8, -42))): M_.rod(a, b, .02, 4, 'rail')
    # the main derrick, laid forward along her middle
    a, b = Vector((0, 13.2, MZ+.7)), Vector((1.6, 14.4, -9.0)); M_.box(.9, .9, .9, 0, 13.1, MZ+.75, .08, 'grey'); M_.tube([a+(b-a)*t for t in (0, .5, 1)], lambda t=0: .24, 14, 'grey') if False else M_.tube([a+(b-a)*t for t in (0, .5, 1)], .24, 16, 'grey')
    for q, v in ((-.3, 23.0), (0, 21.4), (.3, 19.8), (.1, 18.6)): M_.box(.5, .9, .5, q*.6, v, MZ+.75, .05, 'grey'); M_.rod((q, v, MZ+.9), tuple(b+Vector((q*.5, .2, 0))), .025, 5, 'rail')
    for q in S_: M_.beam((1.5+q*.7, D1, -9.6), (1.55+q*.2, 14.2, -9.6), .14, .16, 'grey')
    for q in S_: M_.box(1.5, 1.1, 1.3, q*2.1, D1+.55, MZ+2.2, .06, 'grey'); M_.cyl(.5, 1.3, q*2.1, D1+1.2, MZ+2.2, 'x', 24, .03, 'grey')
def oval3(a, b, z, y): return [(x, y, c) for x, c in oval_(a, b, z, 0, 36)]
