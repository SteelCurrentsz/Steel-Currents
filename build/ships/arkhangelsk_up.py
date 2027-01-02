"""Steel Currents: Naval Battles. Arkhangelsk's upperworks, traced off the owner's five pictures of HMS Royal Sovereign, the ship she was (2 Jan 2027): a camera was solved for each of the five
together off where her masts, turrets, funnel, ends and waterline stand, and every place and height below was read through them. Plain plate all through: the conning tower with its hood trained off
to port and the long radar frame on it; the bridge on its hollowed web, its glazed wheelhouse stepped out amidships under a sloped roof, the open compass platform over it, the stages for her
directors and light guns down its sides; the tripod with its plated brackets, the glazed top and the director with its frame; the tall funnel and its raked black cap; the lamps' stage, the boats on
their beams, the derrick; the mainmast with its star, its glazed lantern and its hut; the after control. z from her middle, y from her waterline."""
from takao_up import *
from takao_up import mir, slab, rails, block, ngon, scope, glass_, lamp_
from doria_up import scr_, rail_, whole_, both_, cap_, walls, drum, oval_raft
from vanguard_up import fin
from kurfurst_up import eye
from kgv_up import motorboat, pulling, picket

MD = None                                                                                      # her deck, lent by arkhangelsk.py
SD, L1, B1, B2, B3, WS, WH, CP, CT_ = 8.9, 12.0, 14.85, 17.0, 21.1, 22.85, 23.55, 23.52, 24.9  # shelter deck; the house's roof; the next; the block under the web; the wheelhouse's floor, sill and heads; the compass platform, its bulwark
T0_, TS, TH, TR = 33.3, 34.3, 35.0, 35.35                                                      # the top: its floor, sill, heads, roof
MF, MZ, FZ, LD = 15.1, -20.6, 4.75, 15.3                                                       # foremast, mainmast, funnel; the deck round the funnel
H4 = [(10.2, 8.0, 1.3), (10.2, -10.3, 1.75)]; PP = (6.55, 11.25, 1.6)
LAMPS = [('sl_gb44', s*4.35, 16.27, 4.0, s) for s in S_]+[('sl_gb44', s*3.65, 17.57, .7, s) for s in S_]
OE = [(4.9, 11.3+.03, 22.6), (5.5, L1+.03, 18.4), (11.9, None, 16.3), (4.75, LD+.03, 9.6), (10.0, 8.33, -17.7), (11.75, None, -21.9), (10.2, None, -25.2)]           # her Oerlikons: on the tower's flank, the house, the deck, by her funnel, abaft

def wall_(p, q, y0, y1, th=.05, mat='grey'): p.wall(q, y0, y1, th, mat); p.tube([(x, y1, z) for x, z in q], .04, 6, 'grey')
def tub(p, x, y0, y1, z, r, foot=None, gap=0.0):
    "a round screen with its floor; `foot` the height its flared underside starts from"
    if foot is not None: p.lathe([(r*.45, foot), (r*.96, y0-.08), (r, y0), (r, y0+.02)], x, 0, z, 'y', 40, 'grey')
    drum(p, x, z, [(r, y0-.02), (r, y0+.03), (0, y0+.03)], 40); n = 40; a0 = gap; q = [(x+r*math.sin(t), z+r*math.cos(t)) for t in [a0+(2*pi-(.9 if gap else 0))*i/n for i in range(n+1)]]; p.wall(q, y0, y1, .05, 'grey'); p.tube([(a, y1, b) for a, b in q], .045, 6, 'grey')
def cone(p, q, y, c, r, y0): n = len(q); p.loft([[(c[0]+r*math.sin(math.atan2(x-c[0], z-c[1])), y0, c[1]+r*math.cos(math.atan2(x-c[0], z-c[1]))) for x, z in q], [(x, y, z) for x, z in q]], 'grey', caps=False)
def crate(p, x, y, z, w, h, d, a=0.0): p.box(w, h, d, x, y+h/2, z, .03, 'grey', RY(a))
def logs(p, x, y, z, l, yaw=0.0, rows=(3, 2)):                                                                    # her rafts of bamboo, lashed in bundles
    with p.at(T(x, y, z) @ RY(yaw)):
        for j, n in enumerate(rows): [p.cyl(.13, l, (i-(n-1)/2)*.27, .14+j*.23, 0, 'z', 8, .02, 'canvas') for i in range(n)]


# ---- the house her shelter deck lies on, its decks forward and abeam ---------------------------------------------------------------------------------------
HS = [(3.6, -31.4), (5.1, -30.2), (5.5, -24.6), (7.4, -21.6), (7.7, -18.0), (7.7, -4.0), (7.7, 11.4), (6.8, 15.6), (5.9, 20.4), (5.1, 26.6), (4.75, 31.6), (3.7, 32.6)]
DS = [(3.75, -31.6), (5.25, -30.35), (5.65, -24.8), (8.0, -20.9), (9.6, -19.7), (10.9, -18.6), (11.35, -14.9), (11.75, -11.6), (11.75, 11.9), (11.0, 12.9), (8.1, 13.9), (7.0, 16.0), (6.1, 20.6), (5.3, 26.7), (4.9, 31.7), (3.8, 32.7)]
def shelter(out):
    A = P('Shelter_House'); A.crease = 24; out.append(A); q = both_(HS); A.loft([[(x, MD(x, z)-.05, z) for x, z in q], [(x, SD-.1, z) for x, z in q]], 'grey', caps=False); slab(A, both_(DS), SD, .14)
    W = P('Shelter_Rails'); out.append(W)
    for s in S_:
        f = lambda *v: mir(s, list(v)); wall_(A, f((5.3, 26.7), (4.9, 31.7), (3.8, 32.7), (2.2, 32.9)), SD, SD+.85); wall_(A, f((6.95, 15.9), (6.05, 20.6), (5.3, 26.7)), SD-.1, SD+.28)
        # the screen along her waist: broken for the boat in its davits, run down to the light gun's tub abaft
        A.beam((s*11.3, SD-.2, 11.4), (s*11.3, SD-.2, -14.0), .1, .26, 'grey'); wall_(A, f((11.02, 12.88), (11.74, 11.88), (11.74, 1.9)), SD-.14, SD+1.35); wall_(A, f((8.6, 13.7), (11.0, 12.9)), SD-.14, SD+1.35)
        fin(A, [(s*11.72, SD-.14, -5.9), (s*11.72, SD+1.35, -5.9), (s*11.72, SD+1.35, -11.6), (s*11.72, SD-.14, -11.6)]); fin(A, [(s*11.72, SD-.14, -11.6), (s*11.72, SD+1.35, -11.6), (s*11.0, SD+.6, -16.2), (s*11.0, SD-.14, -16.2)]); rails(W, f((11.65, 1.8), (11.65, -5.8)), SD)
        fin(A, [(s*11.3, MD(11, -14)-.05, -12.6), (s*11.3, SD-.1, -12.6), (s*11.0, SD-.1, -16.2), (s*11.0, MD(11, -16)-.05, -16.2)]); fin(A, [(s*7.7, MD(8, -16)-.05, -16.2), (s*7.7, SD-.1, -16.2), (s*11.0, SD-.1, -16.2), (s*11.0, MD(11, -16)-.05, -16.2)])
        for z in (10.6, 5.6, 1.6, -2.1, -5.9, -9.4, -12.5): y = MD(11.6, z); A.beam((s*11.55, y, z), (s*11.55, SD-.1, z), .16, .12, 'grey'); A.side([(-.28, 0), (.28, 0), (.07, .45), (-.07, .45)], .05, 0, mat='grey') if 0 else A.box(.34, .05, .5, s*11.55, y+.03, z, .01, 'grey')
        for z in (9.4, 6.4, 3.9, -10.2): oval_raft(A, s*11.95, SD+.35, z, s*pi/2, 2.6, 1.55)
        tub(A, s*10.0, 8.3, 9.55, -17.7, 1.5, None); drum(A, s*10.0, -17.7, [(1.5, MD(10, -17.7)+1.0), (1.5, 8.3)], 40); A.lathe([(.9, MD(10, -17.7)-.05), (1.5, MD(10, -17.7)+1.0)], s*10.0, 0, -17.7, 'y', 40, 'grey'); rails(W, f((8.3, -20.6), (5.6, -24.8), (5.2, -30.2), (3.75, -31.5), (.02, -31.5)), SD)
        for x, z in ((7.7, 13.0), (7.71, 7.0), (7.71, 2.0), (7.71, -3.4), (7.71, -9.6), (7.7, -17.4)): eye(A, s*x, 8.05, z, s*pi/2, .17)
        for x, z in ((6.2, 18.6), (5.75, 21.7), (5.45, 24.2), (5.1, 27.0), (4.95, 29.4)): eye(A, s*(x+.1), 7.95, z, s*1.4, .17)
        for z in (9.6, -7.2, -14.6): A.door(s*7.7, MD(7.8, z)+.08, z, 'x+' if s > 0 else 'x-', .75, 1.65)
        A.stairs((s*9.6, MD(9.6, -24.2), -24.0), (s*8.4, SD, -20.6), .75); A.stairs((s*9.2, MD(9.2, 17.4), 17.2), (s*9.2, SD, 13.6), .75); logs(A, s*6.3, 7.7, 20.4, 3.0, s*.13, (2, 2))
        for x, z in ((4.3, 29.2), (5.2, 24.8), (9.4, -6.2), (8.8, -14.6), (4.3, -28.9)): A.lathe([(.22, 0), (.22, .42), (.38, .48), (.42, .56), (.42, .74), (.32, .84), (0, .86)], s*x, SD, z, 'y', 22, 'grey')
        for x, z, a in ((8.9, -7.8, 0), (8.9, -12.8, 0), (8.9, 3.9, 0), (8.0, -18.6, .3)): crate(A, s*x, SD, z, .8, 1.7, 1.3, s*a)
        # the screened box at the break of the deck, the boom stowed up to it
        crate(A, s*9.3, SD, 12.1, 1.0, 2.9, 1.4); A.tube([(s*5.9, L1+.3, 20.6), (s*9.75, SD+1.55, 11.4)], .16, 10, 'wood'); A.tube([(s*7.4, SD+.28, 22.6), (s*5.35, MD(5.3, 36)+.3, 36.6)], .24, 12, 'wood'); [A.ring(.25, .03, *Vector((s*7.4, SD+.28, 22.6)).lerp(Vector((s*5.35, MD(5.3, 36)+.3, 36.6)), t), 'z', 14, 5, 'grey') for t in (.1, .4, .75)]
        # the light guns' tubs on her deck
        for (x, y, z), h in ((OE[2], 1.55), (OE[6], 1.9)): v = MD(x, z); tub(A, s*x, v, v+h, z, 1.45); A.rungs(s*(x-1.5), v+.1, v+h, z, 'x-' if s > 0 else 'x+', .4, .33, .1)
        x, _, z = OE[5]; v = MD(x, z)-.05; o = [(s*a, b) for a, b in ((x-1.3, z-3.0), (x+1.1, z-3.0), (x+1.1, z+1.4), (x-1.3, z+1.4))][::s]; A.prism(o, v, v+.07, 'grey', bottom=False); wall_(A, o+o[:1], v, v+1.95)
    G = P('Gun_Seats'); out.append(G)
    for s in S_:
        for x, z, _ in H4: G.lathe([(1.6, MD(x, z)-.05), (1.6, SD-.1)], s*x, 0, z, 'y', 40, 'grey'); G.lathe([(1.95, SD-.02), (1.95, SD+.07), (1.85, SD+.11), (0, SD+.13)], s*x, 0, z, 'y', 46, 'grey')
        x, y, z = PP; drum(G, s*x, z, [(1.9, SD), (1.9, 10.1), (2.85, y-.16), (2.95, y-.1), (2.95, y), (0, y)], 56); n = 56; q = [(s*x+2.95*math.sin(t), z+2.95*math.cos(t)) for t in [2*pi*i/n for i in range(n+1)]]; G.wall(q, y-.1, y+1.05, .05, 'grey'); G.tube([(a, y+1.05, b) for a, b in q], .06, 6, 'grey'); G.door(s*(x+1.88), SD+.08, z, 'x+' if s > 0 else 'x-', .7, 1.0)


# ---- her conning tower, its hood, the house behind it --------------------------------------------------------------------------------------------------------
CT = [(0, 28.45), (1.2, 28.3), (2.5, 27.3), (3.1, 25.6), (3.1, 23.6), (2.55, 21.9), (1.3, 20.9)]
def conning_tower(out):
    A = P('Conning_Tower'); A.crease = 24; out.append(A); y1 = 14.5; f = both_(CT[1:]); e = lambda k, y: [(x*k, y, 24.6+(z-24.6)*k) for x, z in f]; A.loft([e(1, L1-.1), e(1, y1-.1), e(.97, y1)], 'grey', caps=False); A.prism([(x, z) for x, _, z in e(.97, 0)], y1-.03, y1, 'grey')
    A.tube([v for v in e(1.0, y1-.1)], .035, 5, 'grey', closed=True); q = [(1.2, 28.3), (2.5, 27.3), (3.1, 25.6), (3.1, 23.6), (2.55, 21.9)]
    for s in S_:
        for (a, b), (c, d) in zip(q, q[1:]): A.push(T(s*(a+c)/2, y1-.72, (b+d)/2) @ RY(s*math.atan2(b-d, c-a))); A.cube(math.dist((a, b), (c, d))*.72, .1, .04, 0, 0, .02, 'black'); A.pop()
    # the hood: a low drum, slab sides drawn in to a narrow roof, the rangefinder through it, slewed off to starboard as she was pictured; the radar's long frame on its four legs
    drum(A, 0, 23.6, [(1.75, y1-.02), (1.75, y1+.75), (1.62, y1+.82), (0, y1+.82)], 56); [A.cube(.9, .09, .04, 1.76*math.sin(t), y1+.42, 23.6+1.76*math.cos(t), 'black', RY(t)) for t in (-1.5, -.75, 0, .75)]
    with A.at(T(0, y1+.82, 23.6) @ RY(.95)):
        o = lambda w, a, b, v: [(w*x, v, lerp(a, b, t)) for x, t in ((-.75, 0), (-1, .25), (-1, .8), (-.7, 1), (.7, 1), (1, .8), (1, .25), (.75, 0))]; A.loft([o(1.6, -1.55, 1.6, 0), o(1.45, -1.5, 1.25, 1.1), o(1.2, -1.35, .7, 2.2), o(1.0, -1.1, .35, 2.45)], 'grey', caps=True)
        A.cyl(.44, 5.6, 0, 1.95, -.55, 'x', 20, .06, 'grey'); [A.cyl(.36, .06, s*2.8, 1.95, -.55, 'x', 20, .01, 'black') for s in S_]; [A.cube(.16, .42, .04, x, 1.35, 1.14, 'black', RX(-.45)) for x in (-.35, .35)]
        for s in S_: A.beam((s*1.45, 2.2, -.55), (s*1.45, 3.35, -.2), .1, .1, 'grey'); A.beam((s*1.45, 2.2, .1), (s*1.45, 3.35, -.2), .08, .08, 'grey')
        for y, z in ((3.1, -.25), (3.8, .05)): A.beam((-2.6, y, z), (2.6, y, z), .06, .06, 'grey'); A.beam((-2.6, y-.1, z+.55), (2.6, y-.1, z+.55), .05, .05, 'grey')
        for i in range(25): x = -2.6+5.2*i/24; A.tube([(x, 3.0, .3), (x, 3.1, -.25), (x, 3.8, .05), (x, 3.7, .6)], .022, 4, 'grey')
        A.beam((-2.6, 3.45, -.1), (2.6, 3.45, -.1), .04, .5, 'grey')
    H = [(0, 28.9), (1.5, 28.7), (2.9, 27.7), (3.75, 25.9), (4.1, 23.2), (5.1, 20.2), (6.4, 16.8), (7.75, 14.1), (7.7, 12.9), (3.2, 12.9)]; B = P('Bridge_House'); B.crease = 24; out.append(B); q = both_(H[1:]); walls(B, q, SD-.05, L1-.03); cap_(B, q, L1); B.tube([(x, L1-.04, z) for x, z in q], .05, 6, 'grey', closed=True)
    for s in S_:
        rails(B, mir(s, [(4.05, 20.9+1.9), (5.0, 20.2), (6.3, 16.8), (7.65, 14.1), (7.65, 12.95)]), L1)
        for x, z in ((3.95, 24.4), (4.65, 21.6), (5.45, 19.3), (6.1, 17.6), (6.8, 16.0), (7.35, 14.9)): eye(B, s*(x+.02), 10.75, z, s*1.2, .17)
        x, _, z = OE[0]; tub(B, s*x, 11.3, 12.55, z, 1.3, 10.3); x, _, z = OE[1]; drum(B, s*x, z, [(.95, L1), (.95, L1+.03), (0, L1+.03)], 30)
        B.door(s*4.75, SD+.08, 21.3, 'x+' if s > 0 else 'x-', .75, 1.65); logs(B, s*3.45, 10.4, 27.3, 2.9, s*-.6, (2, 1)); [crate(B, s*a, L1, c, .95, .7, .7, s*.35) for a, c in ((4.4, 20.6), (4.6, 17.0))]; B.tube([(s*3.35, SD, 28.0), (s*3.35, L1+2.1, 28.0)], .13, 10, 'grey')


# ---- her bridge ------------------------------------------------------------------------------------------------------------------------------------------------
BP = [(0, 21.85), (.95, 21.7), (1.6, 20.95), (1.68, 20.05), (2.25, 19.75), (2.75, 17.7), (2.95, 15.8), (2.85, 13.6), (2.2, 12.7)]
CPQ = [(0, 18.95), (.75, 18.8), (1.55, 18.15), (2.1, 17.0), (2.35, 14.6), (2.25, 12.75)]
def bridge(out):
    B = P('Bridge'); B.crease = 24; out.append(B)
    # two houses one on the other before the web, the lookout's post on them; a broad one each side with her rafts on it
    q = both_([(1.35, 20.3), (1.75, 19.6), (2.34, 17.8), (2.34, 12.9)]); block(B, q, L1, B1); q = both_([(1.1, 19.75), (1.45, 19.3), (2.3, 17.7), (2.3, 13.0)]); block(B, q, B1, B2); [B.cube(.42, .1, .04, x, B2-.55, 19.77, 'black') for x in (-.5, .5)]
    drum(B, 0, 18.7, [(.45, B2), (.3, B2+.12), (.3, B2+.75), (.55, B2+.85), (.55, B2+1.05), (0, B2+1.05)], 24); B.box(.9, .4, .45, 0, B2+1.28, 18.75, .05, 'grey')
    for s in S_:
        o = [(s*2.4, 16.5), (s*2.4, 12.95), (s*5.3, 12.95), (s*5.3, 16.5)][::s]; block(B, o, L1, 14.3); [logs(B, s*3.9, 14.3, 14.1+1.25*i, 2.9, pi/2, (5, 4, 3)) for i in (0, 1)]; B.door(s*5.3, L1+.08, 15.2, 'x+' if s > 0 else 'x-', .75, 1.65); crate(B, s*5.75, L1, 13.5, .7, 1.9, .9)
        logs(B, s*.75, B1, 19.0, 2.2, pi/2, (3, 2)) if s > 0 else None; logs(B, s*3.0, L1, 18.6, 2.6, s*.1, (4, 3)) if 0 else None
    # the web: two plates, the curved face between them hollowed out under the wheelhouse
    C = catm([(20.35, 20.95), (19.95, 20.6), (19.3, 19.95), (18.6, 19.05), (18.1, 18.0), (17.85, 16.95)], 5); W = 2.45
    def wd(z): return min(W-.02, next((lerp(a[0], b[0], (a[1]-z)/(a[1]-b[1])) for a, b in zip(BP, BP[1:]) if b[1] <= z <= a[1]), W)*.97-.06)
    R_ = C+[(17.85, 14.5), (17.85, L1)]; B.add([(e*wd(z), y, z) for z, y in R_ for e in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] for i in range(len(R_)-1)], 'grey')
    for s in S_:
        n = len(C); B.add([(s*wd(z), y, z) for z, y in C]+[(s*wd(z), B3-.1, z) for z, y in C], [(i, n+i, n+i+1, i+1)[::-s] for i in range(n-1)], 'grey'); B.add([(s*wd(17.85), L1, 17.85), (s*wd(17.85), B3-.1, 17.85), (s*(W-.02), B3-.1, 12.8), (s*(W-.02), L1, 12.8)], [(0, 1, 2, 3)[::-s]], 'grey')
        B.tube([(s*(wd(z)+.01), y, z) for z, y in C], .05, 6, 'grey')
    B.wall([(-W, 12.82), (W, 12.82)], L1, WS, .06, 'grey')
    # the wheelhouse: bulwark, a broad lip under its lights, the lights round the front, a roof sloped up to the compass platform
    q = both_(BP[1:]); f = [(x, y, z) for x, z in q for y in (0,)]; bot = [(x*.97, z-.35 if z > 20.5 else z) for x, z in q]; B.loft([[(x, B3-.15, z) for x, z in bot], [(x, B3+.25, z) for x, z in q], [(x, WS-.12, z) for x, z in q]], 'grey', caps=False); B.prism(bot, B3-.16, B3-.1, 'grey')
    k = lambda e: [(x+e*(1 if x > 0 else -1), z+e*(1 if z > 15 else -.2)) for x, z in q]; B.loft([[(x, WS-.22, z) for x, z in k(.0)], [(x, WS-.06, z) for x, z in k(.11)], [(x, WS+.02, z) for x, z in k(.11)], [(x, WS+.04, z) for x, z in k(-.04)]], 'grey', caps=False)
    w = [(x*.965, z-.06) for x, z in BP if z > 16.9]; n = (1, 2, 1, 1, 3); ww = [(0, 21.75)]+w[1:]
    run = lambda s: [(s*x, z) for x, z in w[1:]]
    glass_(B, [(-w[1][0], w[1][1]), (w[1][0], w[1][1])], WS+.04, WH, 2)
    for s in S_:
        for a, b, m in zip(w[1:], w[2:], (1, 1, 1, 2)): glass_(B, mir(s, [a, b])[::1], WS+.04, WH, m)
        B.wall(mir(s, [w[-1], (2.8, 15.8), (2.72, 13.6), (2.1, 12.75)]), WS+.02, WS+.35, .05, 'grey') if 0 else None
    hd = [(x+.1*(1 if x > 0 else -1), z+.1) for x, z in both_(w[1:])]; c = (0, 16.6); up_ = [(x*.66, 16.9+(z-16.9)*.62) for x, z in hd]; B.loft([[(x, WH-.02, z) for x, z in hd], [(x, WH+.07, z) for x, z in hd], [(x, 24.1, z) for x, z in up_]], 'grey', caps=False); B.prism(up_, 24.06, 24.1, 'grey')
    B.add([(-2.76, WS-.1, 16.95), (2.76, WS-.1, 16.95), (2.76, WH+.06, 16.95), (1.84, 24.08, 16.95), (-1.84, 24.08, 16.95), (-2.76, WH+.06, 16.95)], [(5, 4, 3, 2, 1, 0)], 'grey'); B.prism([(x, z) for x, z in [(2.85, 17.0), (2.95, 15.8), (2.85, 13.6), (2.2, 12.7), (-2.2, 12.7), (-2.85, 13.6), (-2.95, 15.8), (-2.85, 17.0)]][::-1], WS-.06, WS+.0, 'grey')
    [B.tube([(s*hd[i][0], WH+.08, hd[i][1]), (s*up_[i][0], 24.11, up_[i][1])], .035, 5, 'grey') for s in S_ for i in range(len(w)-1)]
    for s in S_:
        rails(B, mir(s, [(2.72, 16.9), (2.85, 15.8), (2.75, 13.7)]), WS+.03, h=.75); eye(B, s*1.72, 20.2, 20.0, s*.9, .16); [fin(B, [(s*2.5, B3-.1, z), (s*2.45, B3-1.3, z), (s*2.78, B3-.1, z)]) for z in (16.9, 15.2, 13.6)]
        # the outrigger frame on her bows, whips, horns
        [B.tube([(s*(.5+e), v, 21.7), (s*(.8+e), v, 22.9), (s*(.8+e), v+.9, 22.9), (s*(.5+e), v+.9, 21.75)], .03, 5, 'grey') for e, v in ((0, 21.6), (.55, 21.6))]; B.rod((s*.8, 22.5, 22.9), (s*1.35, 22.5, 22.9), .03, 5, 'grey'); B.rod((s*.8, 21.6, 22.9), (s*1.35, 21.6, 22.9), .03, 5, 'grey'); B.rod((s*1.5, 23.8, 19.4), (s*1.75, 25.6, 19.9), .025, 5, 'grey')
    # the open compass platform: a tall bulwark, ribbed round the front, her pelorus, glasses and look-outs' seats
    q = both_(CPQ[1:]); B.loft([[(x*.93, WS-.05, 15.6+(z-15.6)*.95) for x, z in q], [(x, CP+.1, z) for x, z in q], [(x*1.03, CT_, 15.6+(z-15.6)*1.03) for x, z in q]], 'grey', caps=False); B.prism([(x*.995, 15.6+(z-15.6)*.995) for x, z in q], CP-.02, CP+.04, 'wood'); i_ = [(x*.975, 15.6+(z-15.6)*.975) for x, z in q]; B.loft([[(x, CP, z) for x, z in i_], [(x*1.03, CT_, 15.6+(z-15.6)*1.03) for x, z in i_]][::-1], 'grey', caps=False)
    B.tube([(x*1.02, CT_, 15.6+(z-15.6)*1.02) for x, z in q], .07, 7, 'grey', closed=True); fr_ = [v for v in catm(mir(1, CPQ[1:4]), 3)]
    for s in S_:
        for x, z in fr_: fin(B, [(s*x*1.005, CP+.2, 15.6+(z-15.6)*1.005), (s*x*1.03, CT_-.05, 15.6+(z-15.6)*1.03), (s*x*1.07, CT_-.05, 15.6+(z-15.6)*1.07), (s*x*1.05, CP+.3, 15.6+(z-15.6)*1.05)], th=.03)
        for x, z, a in ((1.1, 17.6, .5), (1.65, 16.2, 1.2), (1.75, 14.3, 1.6)): scope(B, s*x, CP+.04, z, s*a)
        B.box(.55, .1, .55, s*1.35, CP+.5, 15.2, .04, 'canvas'); B.rod((s*1.35, CP, 15.2), (s*1.35, CP+.5, 15.2), .06, 8, 'grey')
    drum(B, 0, 17.4, [(.3, CP), (.22, CP+.1), (.22, CP+1.0), (.34, CP+1.1), (.34, CP+1.25), (0, CP+1.25)], 24); B.box(1.5, .95, .45, 0, CP+.5, 18.15, .04, 'grey')
    # the sea cabin abaft it, its little wings; the gallery and the trunk behind the bridge, stairs down
    block(B, both_([(1.5, 12.75), (1.5, 10.95)]), 22.85, 25.1); [B.wall(mir(s, [(1.5, 11.9), (2.45, 11.9), (2.45, 10.35), (1.3, 10.35)]), 22.85, 24.65, .05, 'grey') for s in S_]; slab(B, both_([(2.45, 11.95), (2.45, 10.3)]), 22.85, .1); drum(B, 0, 11.7, [(.5, 25.1), (.5, 25.5), (.35, 25.62), (0, 25.62)], 24)
    slab(B, both_([(2.4, 12.9), (2.4, 8.75)]), 20.55, .1); rails(B, [(2.35, 12.8), (2.35, 8.8), (-2.35, 8.8), (-2.35, 12.8)], 20.55); slab(B, both_([(2.3, 12.9), (2.3, 10.7)]), 18.95, .1)
    for s in S_:
        o = lambda e, a, b, v: [(s*(e-.75), v, a), (s*(e+.75), v, a), (s*(e+.75), v, b), (s*(e-.75), v, b)][::s]; B.loft([o(1.9, 9.2, 9.75, LD), o(1.9, 9.15, 9.9, 16.4), o(1.9, 8.75, 10.5, 18.2), o(1.9, 8.7, 10.75, 19.9), o(1.9, 8.7, 10.75, 20.3)], 'grey', caps=True)
        B.beam((s*2.35, LD, 12.6), (s*2.35, 20.5, 12.6), .12, .12, 'grey'); B.beam((s*2.35, 18.9, 10.8), (s*2.35, 22.8, 10.8), .1, .1, 'grey')
    B.stairs((2.9, LD, 10.2), (2.9, 18.95, 12.7), .65); B.stairs((-2.9, LD, 10.2), (-2.9, 18.95, 12.7), .65); B.rungs(0, 18.95, 22.9, 12.75, 'z-', .4, .33, .12)
    # down each flank: a curved stage, the high-angle director's square one over it, the round tub before the funnel on its post
    for s in S_:
        g = [(s*x, z) for x, z in [(2.4, 16.3)]+[(2.35+1.75*math.sin(a), 14.2+2.1*math.cos(a)) for a in [pi*i/16 for i in range(1, 16)]]+[(2.4, 12.1)]]; B.prism([*g][::s], 17.95, 18.05, 'grey'); cap_(B, g[::s], 18.1, 'wood'); wall_(B, g, 18.05, 19.3); B.loft([[(lerp(s*2.4, x, .25), 17.0, lerp(14.2, z, .6)) for x, z in g], [(x, 17.97, z) for x, z in g]], 'grey', caps=False)
        o = [(s*2.45, 16.6), (s*3.15, 16.6), (s*4.15, 16.2), (s*4.15, 11.5), (s*2.45, 11.5)]; B.prism(o[::s], 19.72, 19.8, 'grey'); cap_(B, o[::s], 19.84); wall_(B, o, 19.74, 21.3); B.tube([(x, 19.76, z) for x, z in o], .05, 6, 'grey')
        drum(B, s*3.3, 14.2, [(.72, 19.84), (.72, 21.2), (.84, 21.25), (.84, 21.35)], 32); q = [(s*3.3+.84*math.sin(t), 14.2+.84*math.cos(t)) for t in [s*(1.9+4.5*i/24) for i in range(25)]]; B.wall(q, 21.3, 22.35, .04, 'grey'); drum(B, s*3.3, 14.2, [(.9, 22.33), (.9, 22.4), (.5, 22.55), (0, 22.58)], 32); B.box(.5, .4, .5, s*3.35, 21.6, 14.2, .05, 'dark'); [scope(B, s*3.6, 19.84, z, s*1.5) for z in (15.7, 12.3)]
        x, z = 4.75, 13.3; drum(B, s*x, z, [(.45, L1), (.45, 15.3), (1.0, 16.4), (1.0, 17.1), (1.45, 17.35), (1.5, 17.4), (1.5, 17.45), (0, 17.45)], 40); n = 40; q = [(s*x+1.5*math.sin(t), z+1.5*math.cos(t)) for t in [2*pi*i/n for i in range(n+1)]]; B.wall(q, 17.4, 18.3, .05, 'grey'); B.tube([(a, 18.3, b) for a, b in q], .07, 6, 'grey')
        [fin(B, [(s*x+1.5*math.sin(t), 17.4, z+1.5*math.cos(t)), (s*x+1.05*math.sin(t), 17.0, z+1.05*math.cos(t)), (s*x+1.5*math.sin(t), 17.18, z+1.5*math.cos(t))], th=.04) for t in [2*pi*i/16 for i in range(16)]]; drum(B, s*x, z, [(.3, 17.45), (.3, 18.2), (.6, 18.3), (.6, 18.45), (0, 18.5)], 24); B.box(1.3, .18, .2, s*x, 18.66, z, .04, 'grey', RY(.4)); B.box(.35, .3, .5, s*x, 18.72, z, .04, 'grey')
        lamp_(B, s*3.2, 18.1, 15.2, s*.8); B.box(.14, .9, .5, s*(W+.07), 20.4, 15.6, .03, 'grey') if 0 else None


# ---- her foremast and its top ------------------------------------------------------------------------------------------------------------------------------
TP = [(1.4, 19.85), (2.3, 18.5), (2.6, 16.6), (2.55, 14.2), (1.5, 12.75)]
def arm(p, a, b, w, h, y):
    "a plated bracket: a flat top drawn in to its tip, a deep web under it"
    a, b = Vector(a), Vector(b); d = (b-a).normalized(); n = Vector((d.z, 0, -d.x))*w/2; p.loft([[tuple(a+n), tuple(a-n), tuple(a-n*.3-Vector((0, h, 0))), tuple(a+n*.3-Vector((0, h, 0)))], [tuple(b+n*.12), tuple(b-n*.12), tuple(b-n*.12-Vector((0, .08, 0))), tuple(b+n*.12-Vector((0, .08, 0)))]], 'grey', caps=True)
def foretop(out):
    M = P('Foremast'); M.crease = 28; out.append(M); z = MF; drum(M, 0, z, [(.6, CP), (.6, T0_-.5)], 36)
    for s in S_: a, b = Vector((s*.34, 29.6, 14.2)), Vector((s*3.4, SD+6.4, 9.95)); q = a.lerp(Vector((s*1.05, 25.0, 13.2)), 1); M.tube([a, q], .38, 18, 'grey'); M.tube([q, q+(q-a)*.52], .38, 18, 'grey')
    M.rungs(0, CP+.3, 29.6, z+.6, 'z+', .4, .33, .12)
    # look-outs' perches half way up, one each side on a knee
    for s in S_: q = [(s*.5, 15.5), (s*.9, 15.6), (s*2.05, 15.3), (s*2.05, 14.3), (s*.9, 14.2), (s*.5, 14.5)][::s]; M.prism(q, 26.95, 27.05, 'grey'); rail_(M, [(s*.9, 15.6), (s*2.0, 15.3), (s*2.0, 14.3), (s*.9, 14.2)], 27.05, h=.95, every=.9); fin(M, [(s*.5, 26.95, 14.9), (s*2.0, 26.95, 14.8), (s*.5, 26.2, 14.9)]); M.rod((s*1.9, 27.05, 14.8), (s*1.9, 28.1, 14.8), .05, 6, 'grey')
    # the lower stage: a star of plate on deep webs, the range drum on its fore end
    y = 30.25; q = both_([(.9, 19.35), (1.9, 18.6), (2.35, 17.0), (2.3, 15.2), (1.6, 13.4), (.7, 12.5)]); slab(M, q, y, .1); cone(M, q, y-.1, (0, z), .58, 28.45)
    rail_(M, q+q[:1], y, h=.95, every=1.0); arm(M, (0, y-.06, 19.0), (0, y+.1, 20.9), .8, .5, 0); M.cyl(.07, .25, 0, y+.25, 20.8, 'y', 10, .01, 'white')
    for s in S_: arm(M, (s*1.8, y-.06, 16.4), (s*3.05, y-.05, 16.1), .9, .6, 0); M.cyl(.07, .25, s*2.95, y+.12, 16.1, 'y', 10, .01, 'white'); arm(M, (s*.4, y-.06, 12.8), (s*.55, y, 12.0), .5, .6, 0)
    drum(M, 0, 17.6, [(1.14, y), (1.14, y+1.22), (1.2, y+1.24), (1.2, y+1.3), (1.14, y+1.32), (1.14, y+1.86), (1.2, y+1.88), (1.2, y+1.95), (.9, y+2.05), (0, y+2.06)], 44); M.box(.9, .62, .1, -.55, y+1.55, 18.65, .02, 'canvas', RY(-.5)); M.box(1.15, .05, .35, -.6, y+1.18, 18.8, .01, 'grey', RY(-.5)); M.rungs(0, y, T0_-.4, z-.6, 'z-', .38, .33, .1)
    # the top: a deep cone, four brackets out to its yards, the bulwark, lights all round, a roof turned down at the edge
    B = P('Foretop'); B.crease = 24; out.append(B); q = both_(TP); cone(B, q, T0_-.06, (0, z+.2), .62, 31.95); B.prism(q, T0_-.08, T0_, 'grey')
    for s in S_:
        arm(B, (s*1.2, T0_+.04, 18.2), (s*2.7, T0_+.05, 21.6), 1.6, 1.0, 0); arm(B, (s*1.3, T0_+.02, 14.4), (s*3.1, T0_-.05, 9.9), 2.0, 1.1, 0); a, b = Vector((s*3.1, T0_-.05, 9.9)), Vector((s*3.75, T0_-.1, 8.3)); B.beam(a, b, .12, .12, 'grey'); B.beam((s*2.2, T0_+.0, 11.6), (s*1.6, T0_+.15, 7.7), .11, .11, 'grey'); B.beam((s*2.4, T0_-.1, 20.9), (s*4.6, T0_-.25, 16.4), .1, .1, 'grey'); B.cyl(.07, .3, b.x, b.y+.2, b.z, 'y', 10, .01, 'grey'); B.rod((s*2.6, T0_-.0, 13.6), (s*3.3, T0_-.1, 10.0), .05, 6, 'grey')
        B.rod((s*2.45, T0_, 19.0), (s*2.45, T0_-1.1, 19.0), .07, 6, 'grey')
    sm = [(x*1.02, 16.3+(z_-16.3)*1.02) for x, z_ in q]; walls(B, sm, T0_, TS); B.tube([(x, TS, z_) for x, z_ in [(x*1.06, 16.3+(z_-16.3)*1.05) for x, z_ in q]], .09, 6, 'grey', closed=True); B.tube([(x, T0_+.02, z_) for x, z_ in sm], .05, 6, 'grey', closed=True); B.prism(sm, TS-.02, TS+.02, 'grey')
    glass_(B, [(-TP[0][0], TP[0][1]), TP[0]], TS+.04, TH, 4); [glass_(B, mir(s, [a, b]), TS+.04, TH, n) for s in S_ for a, b, n in zip(TP, TP[1:], (3, 3, 4, 2))]; B.wall([TP[-1], (-TP[-1][0], TP[-1][1])], TS, TH, .05, 'grey'); hd = [(x*1.05, 16.3+(z_-16.3)*1.045) for x, z_ in q]; up_ = [(x*.72, 16.3+(z_-16.3)*.84) for x, z_ in q]
    B.loft([[(x, TH-.02, z_) for x, z_ in hd], [(x, TH+.05, z_) for x, z_ in hd], [(x, TR, z_) for x, z_ in up_]], 'grey', caps=False); B.prism(up_, TR-.04, TR, 'grey'); [B.tube([(a[0], TH+.06, a[1]), (b[0], TR+.01, b[1])], .035, 5, 'grey') for a, b in zip(hd, up_)]; crate(B, -.5, TR, 18.5, .7, .75, .6); [B.rod((-.5+e, TR+.7, 18.5), (-.5+e, TR+1.5, 18.5), .02, 4, 'grey') for e in (-.3, .3)]
    # her director on it: a faceted house, its overhung back, the sight's arms, a ridged canvas roof, the aerial's flat frame on raked legs
    c = 15.0; drum(B, 0, c, [(1.1, TR-.02), (1.1, TR+.25), (.95, TR+.3), (0, TR+.3)], 36)
    with B.at(T(0, TR+.3, c) @ RY(-.1)):
        o = lambda w, a, b, v: [(-w, v, a), (-w, v, b-.5), (-w*.55, v, b), (w*.55, v, b), (w, v, b-.5), (w, v, a)]; B.loft([o(1.0, -.85, 1.6, 0), o(1.05, -.9, 1.65, .55), o(1.15, -1.3, 1.7, .62), o(1.15, -1.3, 1.7, 1.62)], 'grey', caps=True); e_ = o(1.25, -1.4, 1.8, 1.64); rg = [(0, 2.25, -.5), (0, 2.25, .4)]; B.add(e_+rg, [(0, 1, 7, 6), (1, 2, 7), (2, 3, 7), (3, 4, 7), (4, 5, 6, 7), (5, 0, 6), (5, 4, 3, 2, 1, 0)], 'grey')
        for s in S_: B.cyl(.13, 1.5, s*1.75, 1.15, .5, 'x', 14, .02, 'grey'); B.cyl(.18, .25, s*2.45, 1.15, .5, 'x', 14, .03, 'grey'); B.box(.5, .3, .9, s*1.1, 1.1, .5, .05, 'grey'); B.cube(.4, .5, .03, s*.55, 1.0, 1.7, 'black') if 0 else B.door(s*1.16, .68, -.4, 'x+' if s > 0 else 'x-', .55, .9)
        g = [(x, 3.55+.1*math.cos(x*2.2), z_) for x in (-.9, -.45, 0, .45, .9) for z_ in (1.25, -1.35)]; [B.tube([g[2*i], g[2*i+1]], .03, 5, 'grey') for i in range(5)]; [B.tube([(-.9, 3.5, v), (0, 3.62, v), (.9, 3.5, v)], .022, 4, 'grey') for v in [1.25-2.6*i/14 for i in range(15)]]
        for s in S_: [B.rod((s*.9, 1.65, a), (s*.75, 3.5, b), .04, 5, 'grey') for a, b in ((1.7, .9), (.6, .9), (-.6, -.5), (-1.2, -.5), (.1, -.5))]
    # her topmast abaft the top: a caged perch, a gaff, crossed aerials up its head
    tm = lambda y: 12.2+.1*(y-31); M.tube([(0, 30.3, tm(30.3)), (0, 40.6, tm(40.6))], .22, 14, 'grey'); M.tube([(0, 40.0, tm(40)-.25), (0, 49.0, tm(49)-.2)], .1, 10, 'grey'); fore = tm(40)
    o = [(.5, fore+.1), (.65, fore-1.9), (-.65, fore-1.9), (-.5, fore+.1)]; M.prism(o[::-1], 39.75, 39.83, 'grey'); rail_(M, o, 39.83, h=1.05, every=.8); fin(M, [(0, 39.75, fore), (0, 39.75, fore-1.8), (0, 38.95, fore)]); M.box(.5, .9, .4, 0, 40.4, fore-.5, .05, 'grey'); M.tube([(0, 40.9, fore-1.9), (0, 40.4, fore-3.0), (0, 39.8, fore-1.9)], .03, 5, 'grey')
    for s in S_: M.tube([(s*.1, 38.6, fore), (s*1.1, 38.05, fore-2.3), (s*.1, 38.05, fore)], .035, 5, 'grey')
    for y, r in ((42.7, 1.5), (47.3, 1.5)): [M.rod((e*r*.7, y, tm(y)+r*.95), (-e*r*.7, y, tm(y)-r*.95-.4), .03, 5, 'grey') for e in S_]; M.beam((0, y+.05, tm(y)+.9), (0, y+.05, tm(y)-1.2), .05, .09, 'grey')
    M.rod((0, 45.0, tm(45)-.2), (0, 45.0, tm(45)+.6), .03, 5, 'grey'); [M.rod((x, 48.3, tm(48.6)+.3+abs(x)), (x, 49.9, tm(48.6)+.3+abs(x)), .025, 4, 'dark') for x in (-.25, 0, .25)]; M.rod((-.25, 49, tm(48.6)+.4), (.25, 49, tm(48.6)+.4), .02, 4, 'dark')


# ---- her funnel: tall, plain, a black cap raked down aft ---------------------------------------------------------------------------------------------------
def funnel(out):
    A = P('Funnel'); A.crease = 30; out.append(A); N = 72; a, b = 2.35, 3.58; z = FZ; ring = lambda y, k=0.0: [(x*(1+k/a), y, z+q*(1+k/b)) for x, q in oval(a, b, N, .35)]; yl, yc = 22.55, 23.0
    A.loft([ring(LD-.1), ring(yl)], 'grey', caps=False); [A.tube(ring(y, .01), .03, 5, 'grey', closed=True) for y in (17.6, 20.2)]; A.loft([ring(yl, .02), ring(yl+.08, .2), ring(yl+.28, .22), ring(yc, .03)], 'black', caps=False)
    top = lambda q: lerp(23.75, 26.15, max(0, min(1, (q-z+b)/(2*b)))); o = ring(yc, .0); rim = [(x*.985, top(q), z+(q-z)*.97+.1) for x, _, q in o]; A.loft([ring(yc, .03), rim], 'black', caps=False); inn = [[(x*.95, yc-1.2, z+(q-z)*.95) for x, _, q in o], [(x*.965, y, z+(q-z)*.965) for x, y, q in rim]]; A.loft(inn[::-1], 'black', caps=False); A.prism([(x*.95, z+(q-z)*.95) for x, _, q in o], yc-1.25, yc-1.2, 'black'); A.tube(rim, .06, 6, 'black', closed=True)
    A.tube([(x*1.0, y+.32, q) for x, y, q in rim], .022, 4, 'black', closed=True); [A.rod(rim[i], (rim[i][0], rim[i][1]+.32, rim[i][2]), .02, 4, 'black') for i in range(0, N, 6)]
    for q in (-2.3, -1.15, 0, 1.15, 2.3): w = a*math.sqrt(max(0, 1-(q/b)**2)); A.tube([(-w*.95, top(z+q)-.06, z+q), (w*.95, top(z+q)-.06, z+q)], .04, 5, 'black')
    A.cyl(.17, .7, 0, 26.15, z+b-1.7, 'y', 14, .02, 'black'); A.rod((0, 23.2, z+b-1.7), (0, 26.3, z+b-1.7), .15, 10, 'black')
    for s in S_:
        for q in (1.95, .25, -1.7): w = a*math.sqrt(max(0, 1-(q/b)**2)); [A.rod((s*(w+.1), LD+.3, z+q+e), (s*(w+.1), yl-.1, z+q+e), .035, 5, 'grey') for e in (-.12, .12)]
        # her steam pipes before and abaft it, the siren on its bracket
        A.tube([(s*.55, LD, z+b+.35), (s*.55, 20.9, z+b+.35), (s*.55, 21.6, z+b+.55)], .17, 12, 'grey'); A.tube([(s*.5, LD, z-b-.32), (s*.5, 21.4, z-b-.32), (s*.5, 21.8, z-b-.5)], .15, 12, 'grey'); [A.box(.4, .08, .4, s*.55, v, z+b+.2, .01, 'grey') for v in (17.0, 19.4)]; A.lathe([(.06, 0), (.08, .25), (.2, .55), (.22, .6), (0, .5)], s*1.25, 21.2, z+b-.1, 'z', 16, 'brass')


# ---- round and abaft her funnel: the deck on its posts, the lamps' stage, her boats, the derrick and mainmast ------------------------------------------------
def waist(out):
    A = P('Lamp_Tower'); A.crease = 24; out.append(A); block(A, both_([(3.3, 12.9), (3.3, 4.6)]), SD-.03, LD); q = both_([(5.7, 12.9), (5.7, 4.9), (3.2, 4.9)]); slab(A, q, LD, .14, 'wood'); q = both_([(4.75, 12.6), (4.75, 5.0), (3.2, 5.0)]); slab(A, q, 12.3, .1, 'wood')
    for s in S_:
        A.wall(mir(s, [(3.3, 12.85), (5.66, 12.85), (5.66, 4.9), (4.2, 4.9)]), LD-.62, LD+.02, .05, 'grey'); rails(A, mir(s, [(4.7, 12.5), (4.7, 5.1)]), 12.3); rails(A, mir(s, [(5.6, 12.8), (5.6, 5.0)]), LD)
        for z in (11.7, 8.6, 5.7): A.beam((s*5.5, SD, z), (s*5.5, LD-.6, z), .17, .17, 'grey'); fin(A, [(s*5.5, LD-.6, z), (s*5.5, LD-1.5, z), (s*4.7, LD-.6, z)], th=.08); fin(A, [(s*5.5, LD-.6, z+.5), (s*5.5, LD-1.2, z), (s*5.5, LD-.6, z-.5)], th=.06)
        x, _, z = OE[3]; drum(A, s*x, z, [(.85, LD), (.85, LD+.03), (0, LD+.03)], 30); crate(A, s*4.9, LD, 7.4, .5, 1.0, 1.3); logs(A, s*8.9, SD+.02, 4.8, 3.2, 0, (2, 1)); logs(A, s*8.9, SD+.02, 9.9, 2.0, 0, (2, 1)) if 0 else None
        pulling(A, s*8.35, SD+.55, 9.0, 0, 7.6, 2.0, .85); [A.box(1.3, .5, .2, s*8.35, SD+.3, 9.0+e, .03, 'grey') for e in (-2.2, 2.2)]
        # the boat in her davits over the gap in the screen
        pulling(A, s*12.15, SD+.75, -2.0, 0, 8.4, 2.1, 1.0); A.tube([(s*13.35, SD+.9, 1.8), (s*13.35, SD+.9, -5.6)], .1, 8, 'wood')
        for z in (1.9, -5.7): x = 12.55; y = MD(x, z); A.tube([(s*x, y, z), (s*x, SD+3.1, z), (s*(x-.03), SD+3.8, z), (s*(x-.35), SD+4.3, z), (s*(x-.8), SD+4.45, z)], .12, 10, 'grey'); A.box(.5, .16, .5, s*x, SD-.05, z, .03, 'grey'); A.rod((s*(x-.75), SD+4.4, z), (s*12.15, SD+1.9, z), .02, 4, 'rail')
    # the tower round the funnel's after end, the lamps' stage on it with its two high tubs, a hooded post for the derrick's head
    block(A, both_([(3.9, 4.85), (4.2, 4.3), (4.2, -.35), (3.6, -.95)]), SD-.03, 16.1); q = both_([(3.2, 5.5), (4.6, 5.5), (5.35, 4.7), (5.35, -.4), (4.6, -1.0)]); walls(A, q, 15.0, 16.1); A.prism(q, 14.98, 15.03, 'grey'); cap_(A, q, 16.15); wall_(A, q+q[:1], 16.1, 17.25); A.tube([(x, 15.02, z) for x, z in q], .05, 6, 'grey', closed=True)
    for s in S_:
        drum(A, s*3.65, .7, [(1.5, 16.15), (1.5, 17.5), (0, 17.53)], 44); wall_(A, [(s*3.65+1.5*math.sin(t), .7+1.5*math.cos(t)) for t in [2*pi*i/40 for i in range(41)]], 17.5, 18.75); drum(A, s*4.35, 4.0, [(.62, 16.15), (.62, 16.24), (0, 16.25)], 30)
        drum(A, s*2.0, -1.6, [(.8, SD), (.8, 15.9), (.95, 16.0), (.95, 16.1), (0, 16.1)], 30); A.box(1.0, 1.3, 1.0, s*1.9, 18.2, -1.2, .1, 'grey'); A.rungs(s*4.22, SD+.2, 15.0, .9, 'x+' if s > 0 else 'x-', .4, .33, .12); A.door(s*4.2, SD+.06, 3.4, 'x+' if s > 0 else 'x-', .75, 1.65)
    A.box(.7, 1.9, .5, 0, 17.0, -1.25, .05, 'grey'); [fin(A, [(0, 15.9, -1.0), (0, 15.9, -2.6), (0, 14.7, -1.0)]), A.box(.6, .5, .5, 0, 16.9, -1.75, .05, 'grey')]
    # her boats: on two beams over the deck, the white picket boats side by side, a barge to port, her pulling boats to starboard
    B = P('Boats'); out.append(B)
    for z in (-5.6, -13.2): B.beam((-7.0, SD+1.15, z), (7.0, SD+1.15, z), .3, .24, 'grey'); [B.beam((x, SD, z), (x, SD+1.1, z), .2, .2, 'grey') for x in (-6.6, -3.3, 0, 3.3, 6.6)]
    for s in S_: motorboat(B, s*1.55, SD+1.32, -9.4, pi, 14.4, 2.85, 1.55)
    picket(B, 5.1, SD+1.32, -11.6, 0, 10.4, 2.7, 1.25); pulling(B, 5.2, SD+1.3, -4.1, 0, 4.2, 1.8, .9); pulling(B, -5.0, SD+1.32, -9.5, 0, 9.8, 2.6, 1.2); pulling(B, -5.0, SD+2.35, -9.3, 0, 8.4, 2.1, .9)
    M = P('Mainmast'); M.crease = 28; out.append(M); z = MZ; drum(M, 0, z, [(.9, SD), (.9, SD+.2), (.62, SD+.35), (.6, 30.3)], 36); M.rungs(0, SD+.5, 29.9, z-.6, 'z-', .42, .33, .13); [M.ring(.62, .03, 0, y, z, 'y', 32, 5, 'grey') for y in (14, 18, 22, 26.5)]
    for y in (20.6, 24.6, 26.3): M.box(.5, .5, .5, 0, y, z+.75, .05, 'grey'); M.cyl(.34, .3, 0, y, z+1.05, 'x', 18, .04, 'grey')
    a, e = Vector((0, SD+4.2, z+.9)), Vector((0, 17.55, -2.0)); M.box(.8, 1.0, .7, 0, a.y, z+.6, .06, 'grey'); M.tube([a, a.lerp(e, .06), a.lerp(e, .94)], .29, 18, 'grey'); M.tube([a.lerp(e, .93), e], .17, 14, 'grey'); [M.tube([a.lerp(e, t-.004), a.lerp(e, t+.004)], .35, 16, 'grey') for t in (.06, .35, .65, .93)]; M.cyl(.36, .2, 0, e.y+.15, e.z, 'x', 20, .03, 'grey')
    for q, y in ((-.14, 24.6), (.14, 26.3)): M.rod((q, y, z+1.3), (q, e.y+.35, e.z-.1), .022, 4, 'rail')
    for s in S_: drum(M, s*7.0, -20.9, [(1.6, MD(7, -21)-.05), (1.6, 10.45)], 40); cap_(M, [(s*7.0+1.58*math.sin(t), -20.9+1.58*math.cos(t)) for t in [2*pi*i/36 for i in range(36)]], 9.2); M.tube([(s*7.0+1.6*math.sin(t), 10.45, -20.9+1.6*math.cos(t)) for t in [2*pi*i/36 for i in range(36)]], .05, 6, 'grey', closed=True); [M.tube([(s*(.62), 27.0, z-.1), (s*x, SD, q)], .03, 5, 'rail') for x, q in ((6.0, -25.4), (5.6, -27.0), (5.2, -28.6))]; M.box(.9, 1.1, 1.0, s*5.9, SD+.55, -17.9, .06, 'grey'); M.cyl(.45, 1.1, s*5.9, SD+1.25, -17.9, 'x', 20, .04, 'grey')
    # its star, the hut on it, the glazed lantern over that, the topmast close abaft
    y = 30.3; q = both_([(1.0, z+2.5), (1.9, z+1.4), (1.9, z-1.3), (1.2, z-2.3)]); slab(M, q, y, .1); cone(M, q, y-.1, (0, z), .6, 28.6); [arm(M, (s*1.2, y-.04, z), (s*4.5, y-.02, z-.2), 1.5, 1.1, 0) for s in S_]; arm(M, (0, y-.04, z-1.6), (0, y+.02, z-5.2), 1.8, 1.4, 0); arm(M, (0, y-.04, z+1.6), (0, y+.05, z+3.3), .9, .8, 0)
    for x, q in ((0, z+3.4), (0, z-5.3), (4.6, z-.2), (-4.6, z-.2)): M.box(.45, .6, .45, x, y-.35, q, .04, 'dark')
    rail_(M, [(1.85, z+1.3), (1.85, z-1.3), (1.15, z-2.25), (-1.15, z-2.25), (-1.85, z-1.3), (-1.85, z+1.3)], y, h=.95, every=1.1); o = both_([(1.05, z+1.7), (1.05, z-.45)]); walls(M, o, y, 32.05); rim = [(1.75*math.sin(t), z+1.55+1.75*math.cos(t)) for t in [2*pi*i/12 for i in range(12)]]; slab(M, rim, 32.2, .12); cone(M, rim, 32.08, (0, z+.9), .9, 31.2); rail_(M, rim+rim[:1], 32.2, h=.95, every=1.0)
    L = (0, z+1.55); R = 1.36; drum(M, *L, [(R, 32.2), (R, 33.2), (R+.06, 33.24), (R+.06, 33.3), (0, 33.3)], 48); M.lathe([(R-.02, 33.28), (R-.02, 34.95)], 0, 0, L[1], 'y', 48, 'glass'); drum(M, *L, [(R+.06, 34.95), (R+.06, 35.03), (.25, 35.3), (0, 35.32)], 48); [M.rod((R*math.sin(t), 33.25, L[1]+R*math.cos(t)), (R*math.sin(t), 34.98, L[1]+R*math.cos(t)), .045, 5, 'grey') for t in [2*pi*i/14 for i in range(14)]]; [M.ring(R, .035, 0, v, L[1], 'y', 48, 5, 'grey') for v in (33.65, 34.6)]; M.tube([(0, 35.3, L[1]), (0, 35.5, L[1]), (.3, 35.5, L[1])], .07, 8, 'grey')
    t0 = z-1.0; M.tube([(0, 29.2, t0), (0, 39.0, t0-.25)], .27, 16, 'grey'); M.tube([(0, 38.0, t0-.75), (0, 45.5, t0-.8)], .1, 10, 'grey'); o = [(.6, t0-.3), (.6, t0-1.9), (-.6, t0-1.9), (-.6, t0-.3)]; M.prism(o[::-1], 37.0, 37.08, 'grey'); rail_(M, o, 37.08, h=1.1, every=.8); fin(M, [(0, 37.0, t0-.2), (0, 37.0, t0-1.85), (0, 36.2, t0-.2)]); [(M.beam((-1.7, v, t0-.8), (1.7, v, t0-.8), .05, .05, 'grey'), M.beam((0, v+.05, t0-2.1), (0, v+.05, t0+.5), .05, .05, 'grey')) for v in (41.4, 45.3)]
    M.tube([(0, 30.7, t0-.7), (0, 34.6, t0-5.0)], .06, 7, 'grey'); [M.cyl(.13, .4, .3*s, 35.0+1.6*i, t0-.3, 'y', 10, .03, 'grey') for i, s in enumerate((1, -1))]
    q = both_([(.5, z+.4), (.5, z+2.1)])[::-1]; M.prism([(-.6, z+2.3), (.6, z+2.3), (.6, z+.3), (-.6, z+.3)], 28.0, 28.1, 'grey'); [M.rod((s*.55, 28.1, z+2.2), (s*.55, y-.1, z+2.2), .05, 6, 'grey') for s in S_]; M.prism([(-.8, z-.4), (.8, z-.4), (.8, z-1.9), (-.8, z-1.9)], 27.9, 28.0, 'grey'); rail_(M, [(.78, z-.5), (.78, z-1.85), (-.78, z-1.85), (-.78, z-.5)], 28.0, h=.95, every=.9); fin(M, [(0, 27.9, z-.5), (0, 27.9, z-1.8), (0, 27.0, z-.5)])


# ---- her after control, rafts and ventilators round it --------------------------------------------------------------------------------------------------------
def after_control(out):
    A = P('After_Control'); A.crease = 24; out.append(A); block(A, both_([(3.0, MZ+.1), (3.0, -25.0)]), SD-.03, 12.7)
    for s in S_:
        for x, z, h in ((1.9, -21.7, 2.7), (2.05, -23.6, 3.4)): crate(A, s*x, 12.7, z, 1.5, h, 1.25); A.box(1.62, .12, 1.37, s*x, 12.7+h-.02, z, .02, 'grey'); [A.cube(1.1, .05, .04, s*x, 12.7+h-.35-.16*k, z+.64, 'dark') for k in range(3)]
        oval_raft(A, s*3.6, SD+2.3, -24.6, s*pi/2, 2.5, 4.3); oval_raft(A, s*3.95, SD+1.6, -24.8, s*pi/2, 1.6, 2.6); A.tube([(s*2.4, 12.7, -29.0), (s*2.4, 13.9, -29.0), (s*2.45, 14.15, -29.2), (s*2.7, 14.25, -29.4)], .22, 12, 'grey')
        A.tube([(s*6.9, SD+.5-1.9, -24.2), (s*4.7, 12.4, -31.4)], .2, 12, 'wood')
    q = both_([(2.8, -25.0), (3.1, -26.6), (3.0, -29.0), (2.3, -30.6), (1.0, -31.1)]); block(A, q, SD-.03, 12.75); [A.door(s*3.06, SD+.06, -27.6, 'x+' if s > 0 else 'x-', .75, 1.65) for s in S_]; [eye(A, s*2.7, SD+2.3, -29.9, s*2.0, .17) for s in S_]; rails(A, q[1:-1], 12.75)
    c = -28.6; drum(A, 0, c, [(.72, 12.75), (.6, 12.95), (.6, 13.85), (1.1, 14.15), (0, 14.16)], 36); [A.side([(.55, 12.75), (1.2, 12.75), (.55, 13.9)], .07, 0, mat='grey') if 0 else fin(A, [(.58*math.sin(t), 12.77, c+.58*math.cos(t)), (1.25*math.sin(t), 12.77, c+1.25*math.cos(t)), (.58*math.sin(t), 13.85, c+.58*math.cos(t))], th=.06) for t in [pi/4+pi/2*i for i in range(4)]]
    with A.at(T(0, 14.05, c) @ RY(pi+.25)):
        o = lambda w, a, b, v: [(-w, v, a), (-w, v, b-.5), (-w*.6, v, b), (w*.6, v, b), (w, v, b-.5), (w, v, a)]; A.loft([o(1.05, -1.1, 1.3, 0), o(1.25, -1.75, 1.45, .2), o(1.25, -1.75, 1.45, 1.35), o(1.0, -1.2, 1.1, 1.65)], 'grey', caps=True)
        for s in S_: A.cyl(.16, 1.3, s*1.85, .85, .3, 'x', 14, .02, 'grey'); A.cyl(.22, .25, s*2.45, .85, .3, 'x', 14, .03, 'grey')
        [A.tube([(-.95, 1.7+.28*i, -.9+.55*i), (0, 1.85+.28*i, -.75+.55*i), (.95, 1.7+.28*i, -.9+.55*i)], .03, 5, 'grey') for i in range(5)]; [A.rod((s*.85, 1.6, .6-1.4*t), (s*.85, 2.75-.9*t, 1.2-1.9*t), .03, 5, 'grey') for s in S_ for t in (0, .5, 1)]


def rigging(out):
    W = P('Rigging'); out.append(W)
    for s in S_:
        for a, b in (((s*3.7, 33.2, 8.5), (s*4.4, 30.2, MZ)), ((s*2.6, 33.3, 21.4), (s*3.4, L1, 27.6)), ((s*1.1, 38.0, 9.6), (s*.9, 37.0, MZ-1.2))): A, B = Vector(a), Vector(b); n = 12; W.tube([A+(B-A)*(i/n)-Vector((0, 4*.35*(i/n)*(1-i/n), 0)) for i in range(n+1)], .014, 4, 'rail')
        for x, z in ((3.0, 10.2), (3.4, 9.2)): W.rod((s*x, 33.15, z), (s*(x+.5), LD+1, 8.6), .012, 4, 'rail')
