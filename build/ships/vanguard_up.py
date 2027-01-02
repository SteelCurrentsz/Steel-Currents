"""Steel Currents: Naval Battles. HMS Vanguard's upperworks, traced off the owner's six pictures of her (2 Jan 2027): a camera was solved for each of them together off where her guns,
funnels, masts and ends stand, and every place and height below was read through two of them or more. Plain flat plate all through: one tall slab of a tower, its front flat with a hard
corner down either side; the bridge hung out round its head with flat faces; the armoured director, the radar frame on it, the high-angle director on its tapered trunk; two smooth funnels
cut aslant; flat round stands for her sextuples. Outlines run up her port side. Metres: z from her middle, y from her waterline."""
from kgv_up import *
from kgv_up import _port

MD = ME = None                                                                              # her deck and its edge, lent by vanguard.py
D1, D2, D3, GA, BR, OB, RM = 11.85, 14.65, 17.15, 19.9, 21.35, 22.1, 23.1                      # her low house, the lower stands' deck, the upper stands', the tower's gallery, her bridge, the deck abaft it, its screen's head
LD, QH, AB, UH, AT = 11.6, 13.05, 15.2, 17.45, 18.6                                           # her launch's deck, the after house, the block before it, the house over X's stand, the top one
SIX = [(6.86, 15.27, D2+.13), (7.96, 5.6, 18.2), (8.24, -16.6, 14.9), (4.52, -28.67, AB+.05)]
FACE = [(3.65, 33.95), (5.0, 31.5), (5.15, 30.3)]                                             # the front of her tower: half of its flat face, the corner's own flat, her side


def fin(p, pts, mat='grey', th=.06):
    "a flat bracket or web, a real plate with two faces"
    q = [Vector(v) for v in pts]; n = (q[1]-q[0]).cross(q[2]-q[0]).normalized()*th/2; p.loft([[tuple(v+n*e) for v in q] for e in (-1, 1)], mat, caps=True)
def low(x, z): return MD(x, z)-.06
def block(p, q, y0, y1, dk='deck', lip=True, shut=True):
    "a house of plain plate, its deck flush on it"
    o = both(q) if q[0][0] > 0 and not callable(q) else q; p.prism(o, y0, y1-.04, 'grey', bottom=False, top=False); (deck_(p, o, y1, .09, dk) if lip else p.prism(o, y1-.05, y1, dk, bottom=False))
def rack(p, s, a, b, y, t, w=.62, h=.2, n=3):
    "a vent in a wall: a few dark slots one over the other"
    p.push(wallm(s, a, b, t, y)); [p.cube(w, .045, .02, 0, (i-(n-1)/2)*.12, 0, 'dark') for i in range(n)]; p.pop()
def ports_(p, a, b, y, ts, r=.19):
    for s in S_:
        for t in ts: p.push(wallm(s, a, b, t, y, 0)); p.port(0, 0, 0, 'z+', r); p.pop()
def win(p, s, a, b, y, t, w, h, rnd=False):
    p.push(wallm(s, a, b, t, y)); light(p, w, h)
    if rnd: p.ring(min(w, h)*.4, .03, 0, 0, .03, 'z', 24, 6, 'grey')
    p.pop()
def duct(p, s, a, b, t, y0, y1, w=1.0, d=.55):
    "a trunk up a wall with a sloped hood"
    p.push(wallm(s, a, b, t, 0)); p.loft([[(-w/2, y0, 0), (w/2, y0, 0), (w/2, y0, .02), (-w/2, y0, .02)], [(-w/2, y0+.9, 0), (w/2, y0+.9, 0), (w/2, y0+.9, d), (-w/2, y0+.9, d)], [(-w/2, y1-.3, 0), (w/2, y1-.3, 0), (w/2, y1-.3, d), (-w/2, y1-.3, d)], [(-w/2, y1, 0), (w/2, y1, 0), (w/2, y1-.1, d*.9), (-w/2, y1-.1, d*.9)]], 'grey', caps=True); p.pop()
def floats(p, m, n=3, w=2.5, h=1.5):
    for k in range(n): float_(p, m @ T(0, 0, .42*k), w, h)
def pipe(p, x, z, w, y0, y1):
    "a goose-necked pipe standing against a wall"
    p.push(T(x, 0, z) @ RY(w)); p.tube([(0, y0, .12), (0, y1, .12), (.05, y1+.12, .16), (.18, y1+.12, .3), (.22, y1, .34)], .06, 8, 'grey'); p.pop()


def stand(p, x, y, z, out, r=3.2, R=4.72, half=1.42):
    "one of the flat round stands her sextuples have: a thin round floor, a walk of grating hung out round its seaward side"
    p.lathe([(0, y-.2), (r-.1, y-.2), (r, y-.14), (r, y-.02), (r-.05, y)], x, 0, z, 'y', 64, 'grey'); p.lathe([(r-.04, .0), (0, .0)], x, y+.004, z, 'y', 64, 'deck')
    if not half: return
    A = [out+lerp(-half, half, i/48) for i in range(49)]; rr = lambda i: lerp(r+.02, R, min(1, math.sin(pi*i/48)**.34)); P_ = lambda a, q, v: (x+q*math.sin(a), v, z+q*math.cos(a))
    p.tube([P_(a, rr(i), y-.06) for i, a in enumerate(A)], .05, 6, 'grey'); [p.beam(P_(a, r-.05, y-.06), P_(a, rr(i), y-.06), .035, .05, 'rail') for i, a in enumerate(A) if 0 < i < 48]
    for k in (r+.38, r+.76, r+1.14): p.tube([P_(a, k, y-.075) for i, a in enumerate(A) if rr(i) > k], .018, 4, 'rail')
    for i in (10, 24, 38): a = A[i]; p.tube([P_(a, rr(i)-.1, y-.1), P_(a, r-.5, y-1.25)], .05, 7, 'grey')
def tub(p, x, y, z, w, r=1.16, h=1.6):
    "a barrage director's round tub: plain plate, its white-painted lip higher behind, its sights and dish in it"
    with p.at(T(x, y, z) @ RY(w)):
        n = 40; hh = lambda t: h+.34*max(0, -math.cos(t))**.7; C = [2*pi*i/n for i in range(n)]; ring = lambda q, f: [(q*math.sin(t), f(t), q*math.cos(t)) for t in C]
        p.loft([ring(r*1.02, lambda t: 0), ring(r*1.02, lambda t: .06), ring(r, lambda t: .08), ring(r, lambda t: h-.25), ring(r*1.03, lambda t: h-.22), ring(r*1.03, lambda t: hh(t)-.06), ring(r*.99, hh), ring(r*.9, lambda t: hh(t)-.04), ring(r*.9, lambda t: .5)], 'grey', caps=False); p.lathe([(r*.91, .5), (0, .5)], ax='y', seg=n, mat='deck')
        p.tube(ring(r*.97, lambda t: hh(t)-.01), .055, 7, 'white', closed=True); p.box(.5, .9, .5, 0, .95, -.1, .05, 'grey'); p.box(.42, .5, .4, .5, 1.2, .1, .05, 'grey'); p.box(.4, .45, .4, -.48, 1.15, .15, .05, 'grey'); p.rod((0, 1.3, 0), (.1, h+.62, -.75), .035, 6, 'dark')
        p.lathe([(.34, 0), (.4, .1), (.42, .2), (.36, .2), (.18, .1), (0, .08)], 0, h-.12, r-.16, 'z', 26, 'grey'); p.box(.95, .5, .2, 0, h-.52, r+.03, .04, 'grey'); p.cube(.7, .55, .03, 0, h-.98, r+.0, 'grey')


# ---- her directors -----------------------------------------------------------------------------------------------------------------------
def dct_(p, y, z, fd=1):
    "her armoured director: a slab-fronted house with two tall slits and a roof that climbs back, the round cab behind it, the finder's fat arms, and over all the long box of her radar in its open frame"
    with p.at(T(0, y, z) @ RY(0 if fd > 0 else pi)):
        a, b = 2.25, 1.53; h = [(1.95, -.3), (b, .2), (b, a)]; p.loft([[(x, v, c) for x, c in both(h)] for v in (.02, 1.5)], 'grey', caps=True)
        p.loft([[(x, v, c) for v, c in ((1.48, a), (1.8, a), (2.28, .55), (2.28, -.2), (1.48, -.2))] for x in (-b, b)], 'grey', caps=True); p.tube([(-b, 1.8, a), (b, 1.8, a)], .03, 5, 'grey')
        for x in (-.52, .28): p.cube(.17, 1.0, .05, x, 1.2, a+.0, 'black'); p.tube([(x-.12, .68, a+.02), (x+.12, .68, a+.02), (x+.12, 1.73, a+.02), (x-.12, 1.73, a+.02)], .02, 5, 'grey', closed=True)
        p.lathe([(1.22, .0), (1.22, 3.05), (1.16, 3.12), (0, 3.12)], 0, 0, -.12, 'y', 56, 'grey')                                                        # the cab
        f = [(-1.15, 2.2), (1.15, 2.2), (1.15, 3.25), (-1.15, 3.25)]; p.loft([[(x, v, c) for x, v in f] for c in (-.9, .95)], 'grey', caps=True); p.cube(.34, .42, .03, -.15, 3.02, .96, 'black'); [eye(p, e, 2.62, .95, 0, .14) for e in (-.62, .3)]
        for s in S_:
            p.loft([[(s*x, v, c) for v, c in ((.05, -.95), (.05, .55), (.92, .55), (.92, -.95))] for x in (1.4, 2.35)]+[[(s*2.75, v, c) for v, c in ((.15, -.6), (.15, .3), (.85, .3), (.85, -.6))]], 'grey', caps=True)
            p.lathe([(.38, 0), (.38, 1.75), (.34, 1.78), (.34, 1.84), (.4, 1.87), (.4, 2.15), (.3, 2.3), (0, 2.34)], s*2.45, .42, -.15, 'x' if s > 0 else '-x', 34, 'grey'); p.push(T(s*4.45, .42, .25)); p.cube(.22, .3, .02, 0, 0, .02, 'black'); p.pop()
            # the frame either side, leaning forward as it climbs
            p.loft([[(s*x, v, c) for x, c in ((1.42, c0), (1.5, c0), (1.5, c1), (1.42, c1))] for v, c0, c1 in ((1.95, -.05, .35), (2.9, -.05, .42), (4.7, .2, .62))], 'grey', caps=True); p.beam((s*1.72, 2.6, .25), (s*1.72, 4.0, .6), .32, .12, 'grey'); p.rungs(s*1.56, .3, 2.0, .9, 'x+' if s > 0 else 'x-', .4, .3, .07)
        bx = [(3.92, .98), (4.85, .72), (4.85, .12), (3.92, .3)]; p.loft([[(x, v, c) for v, c in bx] for x in (-2.02, 2.02)], 'grey', caps=True); p.tube([(-2.02, 4.36, .87), (2.02, 4.36, .87)], .02, 5, 'grey'); p.prism([(.75, .1), (.75, .6), (-.35, .6), (-.35, .1)], 4.8, 5.05, 'grey')
        p.cube(3.0, 1.0, .05, .1, 3.45, .1, 'dark'); p.rod((-1.9, 3.1, .5), (1.9, 3.1, .5), .05, 7, 'grey'); [p.tube([(e, 3.1, .35), (e*1.1, 3.95, .55)], .035, 6, 'grey') for e in (-1.7, -1.35, 1.3, 1.65)]
        q = [(-1.75, 2.3), (-1.75, 4.2)]; [p.tube([(s*1.5, v, .1-.05*v), (s*1.5, v, -1.3), (s*.2, v, -1.3)], .03, 5, 'grey') for s in S_ for v in (3.05, 3.55, 4.05)]; [p.rod((e, 3.0, -1.3), (e, 4.1, -1.3), .03, 5, 'grey') for e in (-1.5, -.2, .2, 1.5)]; p.rungs(0, .3, 3.0, -1.36, 'z-', .42, .33, .1); p.prism([(1.5, -1.35), (1.5, -.5), (-1.5, -.5), (-1.5, -1.35)], 2.94, 3.0, 'grey')


def dish(p, x, y, z, r=.61):
    "one of the two great headlamps of her high-angle directors' radar"
    p.lathe([(0, -1.2), (r*.5, -1.14), (r*.8, -.98), (r*.9, -.9), (r*.93, -.05), (r, 0), (r, .1), (r*.94, .13), (r*.9, .05)], x, y, z, 'z', 44, 'grey'); p.lathe([(r*.91, .05), (r*.5, -.06), (0, -.1)], x, y, z, 'z', 40, 'black')
def ha_(p, x, y, z, yaw=0.0):
    "her high-angle director: a flat-sided house, its front laid back over two ports, a hooded well at one hand, the finder's arms, and two dishes in their yokes"
    with p.at(T(x, y, z) @ RY(yaw)):
        w, a, b = 1.36, 1.55, -1.4; S0 = [(-.0, a-.1), (.06, a), (.85, a+.05), (1.95, a-.95), (1.97, b+.1), (1.9, b), (.0, b)]
        c = [(w, a), (w, -.9), (w-.75, b)]; p.prism(both(c[::-1]), 0, .9, 'grey', bottom=True); p.loft([[(e, v, d) for v, d in ((.88, a), (1.95, a-.95), (1.95, -.9), (.88, -.9))] for e in (-w, w)], 'grey', caps=True); p.prism(both([(w-.75, b), (w, -.9)]), .88, 1.95, 'grey', bottom=False); p.lathe([(w-.1, -.14), (w+.02, -.1), (w+.02, .0)], 0, 0, 0, 'y', 40, 'grey')
        p.tube([(e, v, d) for e, v, d in ((-w, .06, a+.01), (w, .06, a+.01))], .035, 6, 'grey'); p.tube([(-w, .9, a+.01), (w, .9, a+.01)], .03, 6, 'grey')
        t = -math.atan2(.95, 1.07)
        for e, v, k in ((-.95, .22, 0), (-.42, .22, 0), (-.72, .7, 1)):
            p.push(T(e, .9+1.07*v, a-.95*v) @ RX(t)); (light(p, .42, .32) if k else p.port(0, 0, 0, 'z+', .16)); p.pop()
        p.lathe([(.5, 0), (.5, .95), (.46, .95)], .82, .95, .95, 'y', 30, 'grey'); p.lathe([(.5, 0), (.5, .1), (.4, .2)], .82, .8, .95, 'y', 30, 'grey')
        H_ = [(.43*math.cos(u), .5*math.sin(u)) for u in [pi*i/12 for i in range(13)]]; p.loft([[(.72+e, v+h*.9, d) for e, h in H_] for v, d in ((1.9, 1.05), (2.25, .6), (2.3, .1), (2.05, -.2))], 'white', caps=True)
        for s in S_:
            p.lathe([(.18, 0), (.18, .36), (.13, .4), (.13, .62), (.2, .64), (.2, .92), (0, .94)], s*(w-.05), 1.45, .15, 'x' if s > 0 else '-x', 20, 'grey'); p.box(.14, 1.3, .34, s*(w+.02), 1.25, -.1, .05, 'grey')
            for q in (.45,): p.tube([(s*q-.3, .55, a+.03), (s*q-.3, .5, a+.22), (s*q-.3, -.42, a+.22), (s*q-.3, -.5, a+.05)], .025, 5, 'grey'); p.tube([(s*q+.3, .55, a+.03), (s*q+.3, .5, a+.22), (s*q+.3, -.42, a+.22), (s*q+.3, -.5, a+.05)], .025, 5, 'grey'); p.rod((s*q-.3, -.42, a+.22), (s*q+.3, -.42, a+.22), .025, 5, 'grey'); p.rod((s*q-.3, .0, a+.22), (s*q+.3, .0, a+.22), .025, 5, 'grey')
            p.tube([(s*(.82+.72*math.cos(u)), 3.42+.72*math.sin(u), .15) for u in [lerp(-pi/2-.5 if s < 0 else -pi/2-.5, .15, i/12) for i in range(13)]] if s > 0 else [(-.82-.72*math.cos(u), 3.42+.72*math.sin(u), .15) for u in [lerp(-pi/2-.5, .15, i/12) for i in range(13)]], .075, 9, 'grey'); dish(p, s*.8, 3.42, .55); p.cyl(.12, .3, s*1.55, 3.42, .15, 'x', 16, .02, 'grey')
        p.loft([[(e*k, v, d) for e, d in ((-.2, -.25), (.2, -.25), (.2, .35), (-.2, .35))] for v, k in ((1.95, 1.5), (2.6, 1), (4.1, .8))], 'grey', caps=True); p.cyl(.16, 1.7, 0, 4.24, .0, 'x', 22, .03, 'grey') if 0 else p.lathe([(0, -.95), (.15, -.93), (.17, -.9), (.17, .9), (.15, .93), (0, .95)], 0, 4.2, -.1, 'x', 22, 'grey')
        p.tube([(.1, 2.0, .4), (.1, 2.5, .55), (-.1, 3.2, .5)], .05, 8, 'grey'); q = [(-w+.05, -.9), (-w+.7, b+.05), (w-.7, b+.05), (w-.05, -.9)]; rail_(p, q, 1.95, .95, 1.0)
def lampy(p, x, y, z, w, r=.5):
    "one of her signal lamps on its stand"
    with p.at(T(x, y, z) @ RY(w)): p.lathe([(.16, 0), (.16, .06), (.07, .12), (.07, .3), (0, .3)], ax='y', seg=14, mat='dark'); p.tube([(-r-.05, r+.3, 0), (-r-.05, .3, 0), (r+.05, .3, 0), (r+.05, r+.3, 0)], .035, 6, 'dark'); p.lathe([(0, -r*.9), (r*.55, -r*.85), (r*.8, -r*.5), (r*.86, .1), (r, .14), (r, r*.5), (r*.9, r*.5), (r*.9, r*.42)], 0, r+.3, 0, 'z', 28, 'dark'); p.lathe([(r*.9, r*.44), (0, r*.5)], 0, r+.3, 0, 'z', 24, 'glass'); p.box(.2, .18, .3, 0, 2*r+.32, -.05, .03, 'dark')


# ---- her fore superstructure --------------------------------------------------------------------------------------------------------------
def fore(out):
    B = P('Superstructure_Fore'); out.append(B); B.crease = 24; L1 = [(7.55, 18.4), (7.1, 26.6), (5.0, 31.5), (3.65, 33.95)]
    B.prism(both(L1), low, D1-.04, 'grey', bottom=False); deck_(B, both([(7.55, 18.4), (7.1, 26.6), (5.3, 30.8)]), D1, .09); block(B, [(7.3, 4.5), (7.3, 18.45)], low, D2); block(B, [(3.7, 2.4), (3.7, 4.6)], low, D3); block(B, [(7.3, 4.5), (7.3, 12.15)], D2-.04, D3); block(B, [(4.3, 7.35), (4.3, 10.7)], D3-.04, 20.1)
    # the tower: from the deck to her bridge one plain slab, its after end cut back over a small deck
    B.prism(both([(5.05, 16.3), (5.15, 30.3), (5.0, 31.5), (3.65, 33.95)]), D1-.04, 16.3, 'grey', bottom=False); deck_(B, both([(5.05, 20.9), (5.1, 24.2)]), 16.35, .08)
    TF = [(4.5, 23.75), (5.15, 25.2), (5.15, 30.3), (5.0, 31.5), (3.65, 33.95)]; B.prism(both(TF), 16.3, GA-.5, 'grey', bottom=False)
    core = catm([(2.1, 10.0), (2.1, 17.2), (2.12, 20.1), (2.55, 22.6), (3.3, 25.2), (3.62, 26.6)], 5)+[(3.7, 32.1), (4.15, 32.75), (3.65, 33.95)]; B.prism(both([(2.1, 10.0), (2.1, 23.9)]), 16.2, GA-.5, 'grey', bottom=False); B.prism(both(core), GA-.5, BR, 'grey', bottom=False)
    # the gallery's screen: low at the corner, a step up, then level to three panes of glass at its after end
    scr(B, [(4.18, 33.0, 19.4, GA), (5.0, 31.5, 19.4, GA), (5.15, 30.3, 19.4, GA), (5.15, 29.5, 19.4, 20.22), (5.15, 25.2, 19.4, 20.22), (4.5, 23.75, 19.4, 20.22), (2.9, 23.4, 19.4, 20.22)], .06, .035)
    for s in S_:
        for a, b, n in (((5.13, 26.0), (5.13, 25.2), 1), ((5.13, 25.2), (4.5, 23.75), 2)):
            for i in range(n): B.push(wallm(s, a, b, (i+.5)/n, 20.53, -.02)); light(B, .76, .56); B.pop()
        fin(B, [(s*3.6, 20.95, 28.3), (s*3.6, 20.95, 26.9), (s*5.1, 20.2, 26.9), (s*5.1, 20.2, 28.3)]); B.box(.08, .55, .8, s*3.66, 20.35, 29.9, .03, 'white')
        ports_(B, (3.62, 28.4), (3.62, 26.0), 20.95, (.3, .72)) if s > 0 else None; door_(B, s*3.66, GA-.6, 31.4, s*pi/2, .8, 1.6)
        steps(B, (s*3.0, 19.2, 22.2), (s*2.75, OB, 24.6), .62); steps(B, (s*4.2, 16.35, 20.9), (s*3.6, 19.0, 23.5), .62); B.box(1.1, .6, 1.0, s*3.7, 18.95, 22.9, .05, 'grey'); rail_(B, [(s*5.0, 20.9), (s*5.05, 24.0)], 16.35, 1.0, 1.2)
        # the windows: eight slits over the lower row right across her front, round her corners and down her sides
        for t in (.28, .68): win(B, s, FACE[0], FACE[1], 20.72, t, .82, .26)
        for z in (31.0, 30.05): B.push(wallm(s, (3.7, 31.8), (3.7, 29.4), (31.8-z)/2.4, 20.85)); light(B, .78, .26); B.pop()
        win(B, s, FACE[0], FACE[1], 18.42, .48, .72, .62, True); win(B, s, FACE[0], FACE[1], 18.42, .84, .72, .62); win(B, s, FACE[1], FACE[2], 18.48, .5, .7, .62); win(B, s, TF[1], TF[2], 18.55, .03, .78, .6); win(B, s, TF[1], TF[0], 18.58, .5, .72, .6, True); win(B, s, TF[0], (2.2, 23.3), 18.58, .25, .6, .6)
    for x in [lerp(-3.2, 3.2, i/7) for i in range(8)]: B.push(T(x, 20.66, 33.95)); light(B, .66, .24); B.pop()
    for i in range(7): B.push(T(lerp(-3.15, 3.15, i/6), 18.38, 33.95)); light(B, .5, .6); (B.ring(.2, .028, 0, 0, .03, 'z', 22, 6, 'grey') if i == 3 else None); B.pop()
    with B.at(T(0, 19.62, 33.97)):                                                                  # her ship's badge
        B.lathe([(.38, 0), (.38, .06), (.3, .09), (.29, .05), (0, .05)], ax='z', seg=30, mat='brass'); B.box(.34, .26, .08, 0, .46, .04, .05, 'brass')
    # scuttles and vents, no more than she shows
    SA, SB = (5.15, 25.2), (5.15, 30.3); ports_(B, SA, SB, 18.5, (.82,), .2); ports_(B, FACE[0], FACE[1], 16.1, (.55,), .2); ports_(B, FACE[0], FACE[1], 13.8, (.5,), .2); ports_(B, FACE[0], FACE[1], 10.0, (.5,), .2)
    for z in (29.4, 21.1): ports_(B, (5.15, 30.3), (5.05, 16.3), 16.05 if z > 25 else 15.9, ((30.3-z)/14,), .2)
    ports_(B, (5.15, 30.3), (5.05, 16.3), 13.82, (.086, .257), .2); ports_(B, (7.1, 26.6), (7.55, 18.4), 10.65, (.45, .68), .2); ports_(B, (7.3, 18.3), (7.3, 4.5), 11.2, (.16, .55, .68, .85, .97), .2); ports_(B, (7.3, 18.3), (7.3, 4.5), 8.5, (.12, .32, .62), .2); ports_(B, (7.3, 12), (7.3, 4.5), 15.4, (.25, .8), .2)
    ports_(B, (2.1, 18.0), (2.1, 14.6), 20.95, (.0, .78), .2); ports_(B, (2.1, 18.0), (2.1, 9.5), 18.6, (.1, .7), .2)
    for s in S_:
        for z, y in ((17.2, 19.9), (13.2, 19.2), (12.6, 18.2)): rack(B, s, (2.1, z+1), (2.1, z-1), y, .5)
        for t, y in ((.1, 11.0), (.3, 11.1), (.55, 10.9), (.8, 11.1)): rack(B, s, (7.1, 26.6), (7.55, 18.4), y, t)
        for t in (.25, .75): rack(B, s, (5.0, 31.5), (7.1, 26.6), 11.1, t)
        # what stands on her low house's deck: trunks up the tower's side, lockers, her side lamp in its red screen, cordage
        for t, w, h in ((.06, .3, 2.0), (.14, .8, 2.1), (.52, .28, 2.5), (.58, .7, 2.7), (.9, .9, 2.0)): B.push(wallm(s, SB, (5.05, 21.5), t, D1)); B.box(w, h, .5, 0, h/2, .25, .05, 'grey'); B.pop()
        rail_(B, [(s*5.1, 31.5), (s*6.1, 29.1)], D1, 1.0, 1.2); rail_(B, [(s*7.15, 26.0), (s*7.5, 19.0)], D1, 1.0, 1.4)
        for z, l in ((29.0, 1.1), (28.2, .9)): B.box(.8, .7, l, s*5.9, D1+.36, z, .05, 'grey')
        B.push(T(s*7.1, D1+.75, 27.0) @ RY(twist(s, 1.2))); B.box(1.5, 1.25, .1, 0, 0, 0, .03, 'red' if s > 0 else 'slate'); B.box(.1, 1.25, .55, -.7, 0, .26, .03, 'red' if s > 0 else 'slate'); B.pop(); B.lathe([(.6, 0), (.6, .9), (.35, 1.25), (0, 1.3)], s*6.7, D1, 25.9, 'y', 24, 'grey')
        for k in (0, 1): B.cyl(.17, 3.3, s*(7.05+.02*k), D1+.2+.28*k, 23.2, 'z', 14, .03, 'grey'); B.box(.75, 1.3, 1.1, s*7.0, D1+.65, 19.3, .18, 'grey')
        steps(B, (s*6.6, D1, 21.8), (s*6.2, D2, 18.6), .65)
        # her side from the deck up: the spar on its crutches, floats, pipes, the ladder at her corner, a light strake under the stand
        B.cyl(.13, 1, 0, 0, 0, 'z', 4, .01, 'grey') if 0 else None; B.tube([(s*7.42, 14.1, 16.0), (s*7.5, 7.75, 25.0)], .13, 12, 'wood'); [B.beam((s*7.2, v, z), (s*7.68, v, z), .1, .14, 'grey') for v, z in ((12.9, 17.7), (10.9, 20.5), (8.9, 23.4))]
        float_(B, wallm(s, (7.3, 18.3), (7.3, 12.3), .5, 10.15, .0), 3.3, 1.5); float_(B, wallm(s, (7.3, 10.0), (7.3, 6.0), .5, 10.0, .0), 3.3, 1.5); B.push(wallm(s, (7.3, 18.3), (7.3, 12.3), .5, 13.3, 0)); B.box(4.6, 1.3, .3, 0, 0, .1, .04, 'grey'); B.pop()
        ladder(B, 0, 0, 1, 0, 'z+') if 0 else None; B.push(wallm(s, FACE[0], FACE[1], .16, 0, 0)); B.rungs(0, MD(4, 33)+.1, 13.6, 0, 'z+', .44, .33, .12); B.pop(); B.rungs(s*7.52, 9.9, D1-.1, 19.6, 'x+' if s > 0 else 'x-', .5, .33, .12)
        for z, h in ((27.3, 9.0), (26.9, 9.5), (24.4, 9.4)): pipe(B, s*lerp(7.1, 6.9, 0 if z < 26.6 else .6), z, s*pi/2, MD(7, z), h)
        for z in (18.8, 17.9, 17.5): pipe(B, s*7.52 if z > 18.4 else s*7.3, z, s*pi/2, MD(7, z), 9.3)
        for z in (8.9, 5.6): duct(B, s, (7.3, z+1), (7.3, z-1), .5, 6.9 if z > 7 else 9.6, 11.0, 1.1, .5)
        for z in (23.0, 20.4): B.push(wallm(s, (7.1, 26.6), (7.55, 18.4), (26.6-z)/8.2, 7.3)); B.box(1.0, .75, .4, 0, 0, .22, .06, 'grey'); B.pop()
    # the platform her rafts are stacked on, out over a netted bay with a fat rolled sill
    for s in S_:
        q = [(2.1, 15.6), (4.95, 17.2), (4.95, 21.4), (2.1, 22.7)]; deck_(B, side(q, s), 18.85, .16); B.prism(side([(2.0, 16.6), (4.2, 16.9), (4.2, 20.9), (2.0, 20.9)], s), D2-.1, 18.72, 'grey', bottom=False); B.prism(side([(4.0, 16.3), (5.05, 16.3), (5.05, 21.0), (4.0, 21.0)], s), D2-.1, 16.35, 'grey', bottom=False)
        B.loft([[(s*x, y, z) for x, y in ((5.1, 16.3), (5.15, 16.5), (4.9, 16.72), (4.2, 16.9), (4.2, 16.3))] for z in (16.3, 21.0)], 'grey', caps=True); B.cube(.04, 1.55, 2.5, s*4.23, 17.8, 18.9, 'dark')
        for k in range(12): u = k/11; [B.rod((s*4.28, 17.05+1.6*a, lerp(17.7, 20.1, max(0, min(1, u+d)))), (s*4.28, 17.05+1.6*c, lerp(17.7, 20.1, max(0, min(1, u-d)))), .012, 4, 'rail') for a, c, d in ((0, 1, .18), (1, 0, .18))]
        for z in (16.95, 20.95): B.beam((s*4.45, 16.8, z), (s*4.75, 18.7, z), .12, .5, 'grey')
        B.lathe([(.0, 16.2), (.55, 16.3), (.72, 16.8), (.55, 17.3), (0, 17.5)], s*3.9, 0, 16.3, 'y', 28, 'grey'); B.cyl(.27, 4.7, s*4.92, 16.58, 18.65, 'z', 20, .05, 'grey')
        rail_(B, [(s*a, c) for a, c in ((2.6, 15.9), (4.85, 17.25), (4.85, 21.35), (2.6, 22.5))], 18.85, 1.0, 1.1)
        for x, y in ((4.3, 19.1), (3.85, 19.1), (3.4, 19.1), (4.1, 19.5), (3.6, 19.5)):
            for zz in (18.1, 20.4): B.cyl(.22, 2.15, s*x, y, zz, 'z', 14, .05, 'canvas'); [B.ring(.225, .02, s*x, y, zz+e, 'z', 14, 4, 'dark') for e in (-.7, 0, .7)]
        for zz in (17.6, 18.5, 19.4, 20.3, 21.2): B.box(.35, .55, .75, s*2.6, 19.15, zz, .05, 'grey')
    # the stands of her forward sextuples, her two barrage directors on their boxes
    for s in S_:
        stand(B, s*SIX[0][0], SIX[0][2], SIX[0][1], s*pi/2); B.lathe([(2.95, D3-.05), (2.95, SIX[1][2]-.15)], s*SIX[1][0], 0, SIX[1][1], 'y', 56, 'grey') if 0 else None; B.prism(side([(3.6, 2.5), (7.3, 2.9), (7.3, 8.9), (3.6, 8.9)], s), D3-.05, SIX[1][2]-.15, 'grey', bottom=False); stand(B, s*SIX[1][0], SIX[1][2], SIX[1][1], s*pi/2)
        tub(B, s*6.28, D3, 10.9, s*pi/2); tub(B, s*3.12, 20.1, 9.1, s*pi/2); steps(B, (s*5.6, D3, 8.9), (s*5.3, 18.2, 7.9), .6); rail_(B, [(s*3.9, 2.9), (s*7.2, 3.0)], 18.2, 1.0, 1.2) if 0 else None
        for z in (13.1, 17.6): B.box(.75, 1.05, .9, s*3.9 if z < 14 else s*4.2, D2+.65, z, .05, 'grey') if z < 14 else None


def bridge(out):
    "her bridge: flat faces all round, a shelf under the middle one, wings either side with the compass platform standing between them"
    B = P('Bridge'); out.append(B); B.crease = 12; F0, W, V = (1.95, 34.85), (4.72, 33.85), (4.6, 27.5)
    # the box of it: its floor, the long screens with their step up abaft the chart house, its shut after end
    Bx = [(3.2, 26.0), V, (4.68, 30.0), W, F0]; B.prism(both(Bx), BR-.12, BR+.05, 'grey'); scr(B, [(4.72, 33.85, BR-.1, 22.4), (4.68, 30.0, BR-.1, 22.4), (4.66, 29.3, BR-.1, 22.66), (4.6, 27.5, BR-.1, 22.66), (3.3, 27.0, BR-.1, 22.66)], .07, .04)
    B.loft([[(x, BR-.1, 34.82) for x in (-1.95, 1.95)]+[(x, BR-.1, 33.9) for x in (2.2, -2.2)], [(x, BR-.22, 35.0) for x in (-2.1, 2.1)]+[(x, BR-.22, 33.9) for x in (2.3, -2.3)], [(x, BR-.3, 35.0) for x in (-2.1, 2.1)]+[(x, BR-.55, 33.9) for x in (2.3, -2.3)]], 'grey', caps=True); [B.push(T(e, 0, 0)) or B.side([(33.9, BR-.3), (34.8, BR-.3), (33.9, BR-.95)], .05, 0, mat='grey') or B.pop() for e in (-1.5, 0, 1.5)]
    # the compass platform: its front one with the box's, its sides set in, ports and windows, a broad capping, glass over its fore side
    C_ = [(3.35, 25.9), (3.45, 30.4), (3.5, 32.5), (4.62, 32.95), (4.62, 33.886), F0]; B.prism(both(C_), BR+.05, 23.24, 'grey', bottom=False, top=False); o = [(3.3, 30.3), (3.35, 32.55), (4.0, 32.9), (4.0, 33.95), (1.92, 34.72)]
    B.loft([[(x*k, v, 31+(z-31)*k) for x, z in both(C_[1:])] for v, k in ((23.2, 1.0), (23.26, 1.008), (23.34, 1.006), (23.38, .99), (23.3, .88), (22.9, .88))], 'grey', caps=False); deck_(B, both([(x*.9, 31+(z-31)*.9) for x, z in C_[1:]]), 22.5, .1)
    for s in S_:
        win(B, s, F0, C_[4], 22.72, .6, .5, .62, True); win(B, s, F0, C_[4], 22.84, .83, .5, .6); B.push(T(s*4.62, 22.88, 33.42) @ RY(s*pi/2)); light(B, .72, .56); B.pop()
        for x, z in ((3.5, 32.1), (3.5, 31.35), (3.47, 30.75)): eye(B, s*x, 22.95, z, s*pi/2, .2)
        # the chart house: a small box with its corner panes
        B.prism(side([(2.9, 28.6), (3.95, 28.6), (3.95, 29.4), (3.55, 30.3), (2.9, 30.3)], s), BR, 23.62, 'grey', bottom=False); B.prism(side([(2.8, 28.5), (4.05, 28.5), (4.05, 29.45), (3.6, 30.4), (2.8, 30.4)], s), 23.6, 23.68, 'grey'); win(B, s, (3.55, 30.3), (3.95, 29.4), 23.2, .5, .78, .62); win(B, s, (3.95, 29.4), (3.95, 28.6), 23.2, .5, .66, .62)
        for z in (32.6, 30.6, 27.9): B.rod((s*4.45, BR, z), (s*4.45, 22.35, z), .07, 8, 'grey'); B.cyl(.09, .75, s*4.45, 22.6, z, 'z' if z < 30 else 'x', 12, .02, 'dark'); B.box(.14, .3, .2, s*4.45, 22.36, z, .03, 'white')
        B.tube([(s*4.75, 21.5, 33.95), (s*4.75, 22.95, 33.95), (s*3.9, 22.95, 34.3), (s*3.9, 21.5, 34.3)], .035, 6, 'grey') if 0 else None
        # the glass: three panes across, three down either hand
        for x, z in ((3.3, 31.6), (1.9, 33.6)): B.lathe([(.2, 0), (.2, .9), (.28, .95), (.28, 1.05), (0, 1.1)], s*x, 22.5, z, 'y', 16, 'grey')
        B.tube([(s*4.4, 23.35, 33.8), (s*4.4, 24.45, 33.8), (s*2.1, 24.5, 34.65), (s*2.1, 23.35, 34.65)], .035, 6, 'grey'); B.tube([(s*4.4, 24.45, 33.8), (s*4.35, 24.45, 32.9), (s*4.35, 23.35, 32.9)], .035, 6, 'grey')
    for i in range(3): B.push(T(-.2, 23.7, 30.5+(i-1)*.68) @ RY(pi/2)); B.cube(.64, .58, .04, 0, 0, 0, 'glass'); [B.cube(.66, .035, .07, 0, e, 0, 'grey') for e in (-.3, .3)]; [B.cube(.035, .62, .07, e, 0, 0, 'grey') for e in (-.325, .325)]; B.pop()
    B.box(.5, .95, 2.1, -.2, 22.95, 30.5, .04, 'grey')
    for i in range(4): B.push(T(lerp(-1.4, 1.4, i/3), 23.68, 34.7)); light(B, .86, .56, 'glass'); B.cube(.84, .54, .03, 0, 0, -.03, 'glass'); B.pop()
    for s in S_: win(B, s, (.0, 34.85), (1.95, 34.85), 22.9, .5, .01, .01) if 0 else None
    B.rod((0, 23.2, 34.3), (0, 26.0, 34.3), .035, 6, 'grey'); B.box(1.1, 1.1, .8, 0, 23.0, 32.6, .06, 'grey'); B.lathe([(.28, 22.5), (.28, 23.5), (.36, 23.55), (.36, 23.75), (0, 23.85)], 0, 0, 33.7, 'y', 22, 'brass')
    # her after screens: tall plain plate round the director's foot, a cranked step in it, level on to her fore funnel
    U = [(3.68, 26.6), (3.3, 25.2), (3.25, 24.0), (2.4, 22.6), (2.32, 20.5), (2.12, 20.2), (2.1, 10.05)]; scr(B, [(x, z, BR-.1 if z > 23 else OB-.3, RM) for x, z in U], .05, .045); B.prism(both([(2.05, 10.0), (2.1, 20.3), (3.2, 25.2), (3.4, 30.0)]), BR-.1, OB, 'grey', bottom=False); deck_(B, both([(2.04, 10.05), (2.06, 20.3), (3.1, 25.2), (3.3, 30.0)]), OB, .05)
    plate_(B, [(2.1, 10.02), (-2.1, 10.02)], OB-.1, RM); plate_(B, [(3.35, 28.55), (1.6, 27.9)], OB, 24.0); plate_(B, [(-3.35, 28.55), (-1.6, 27.9)], OB, 24.0)
    for s in S_:
        lampy(B, s*2.75, OB+.85, 23.7, s*1.2, .46); lampy(B, s*2.35, OB+.85, 21.4, s*1.1, .4); lampy(B, s*1.75, OB+.75, 12.9, s*1.3, .3)
        for z in (23.7, 21.4, 11.3, 12.9): B.cyl(.12, .9, s*(2.7 if z == 23.7 else 2.3 if z == 21.4 else 1.72), OB+.42, z, 'y', 12, .01, 'grey')
        B.box(.3, .28, 3.2, s*2.0, RM+.16, 15.2, .04, 'grey'); [B.box(.16, .5, .16, s*2.2, RM-.2, z, .03, 'grey') for z in (14.0, 16.3)]; [B.box(.16, .4, .16, s*2.2, 21.6, z, .03, 'grey') for z in (19.7, 18.4)]; B.prism(side([(.9, 20.4), (2.2, 20.4), (2.2, 22.6), (.9, 22.6)], s), OB, 23.95, 'grey', bottom=False); B.box(.8, .9, .9, s*1.5, OB+.5, 13.9, .05, 'grey')


# ---- her directors forward and her foremast ----------------------------------------------------------------------------------------------
def tops(out):
    B = P('Directors'); out.append(B); B.crease = 28; z = 25.65; B.lathe([(1.8, OB-.05), (1.8, 24.28), (1.85, 24.32), (1.85, 24.38), (0, 24.38)], 0, 0, z, 'y', 60, 'grey'); dct_(B, 24.38, z); ladder(B, 1.0, OB+.2, 24.3, z+1.72, 'z+') if 0 else None; B.push(T(0, 0, z) @ RY(1.0)); B.rungs(0, OB+.2, 24.3, 1.81, 'z+', .42, .33, .1); B.pop()
    # the high-angle one on a tall four-sided trunk, drawn in as it climbs
    T_ = lambda v: [(s*x, v, c) for s, x, c in ((1, lerp(2.05, 1.32, (v-OB)/4.55), lerp(16.9, 17.4, (v-OB)/4.55)), (1, lerp(2.05, 1.32, (v-OB)/4.55), lerp(20.25, 20.25, (v-OB)/4.55)), (-1, lerp(2.05, 1.32, (v-OB)/4.55), lerp(20.25, 20.25, (v-OB)/4.55)), (-1, lerp(2.05, 1.32, (v-OB)/4.55), lerp(16.9, 17.4, (v-OB)/4.55)))]
    B.loft([T_(OB-.05), T_(23.88), T_(26.55), [(x*.94, 26.64, 19+(c-19)*.94) for x, _, c in T_(26.64)]], 'grey', caps=True); [B.tube([(s*1.76, 23.9, 20.27), (s*1.76, 23.9, 17.1)], .03, 5, 'grey') for s in S_]
    B.lathe([(1.3, 26.6), (1.3, 28.02), (1.36, 28.08), (0, 28.08)], 0, 0, 18.75, 'y', 56, 'grey'); ha_(B, 0, 28.14, 18.6); B.rungs(0, OB+.2, 26.5, 17.1, 'z-', .42, .33, .12); deck_(B, [(1.0, 15.9), (1.0, 17.3), (-1.0, 17.3), (-1.0, 15.9)], 27.9, .07); rail_(B, [(1.0, 17.1), (1.0, 15.9), (-1.0, 15.9), (-1.0, 17.1)], 27.9, .95, 1.0); [B.rod((s*.8, 27.85, 16.0), (s*.8, 26.7, 17.2), .04, 6, 'grey') for s in S_]
def lines_(p, a, b, n, r=.02, mat='rail'): [p.rod([lerp(a[0][k], a[1][k], i/n) for k in range(3)], [lerp(b[0][k], b[1][k], i/n) for k in range(3)], r, 4, mat) for i in range(n+1)]
def dipole_arms(p, y, z, L_, k, drop):
    "the cross of latticed arms at a masthead, an upright rod at the end of each"
    for a in k:
        u = (math.sin(a), math.cos(a)); A, C = (.35*u[0], y, z+.35*u[1]), (L_*u[0], y+drop, z+L_*u[1]); m = [lerp(A[i], C[i], .72) for i in range(3)]; p.beam(A, m, .12, .16, 'grey'); p.rod(m, C, .03, 5, 'grey'); p.rod((C[0], C[1]-.85, C[2]), (C[0], C[1]+.85, C[2]), .028, 5, 'grey'); p.beam((0, y-.75, z), (A[0]+1.1*u[0], y-.05, A[2]+1.1*u[1]), .08, .12, 'grey')
def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; zm = 11.2; yt = 26.85; k = lambda v: (lerp(1.72, 1.36, (v-OB)/4.75) if v < yt else lerp(1.36, .3, (v-yt)/6.7), lerp(13.7, 13.2, (v-OB)/4.75) if v < yt else lerp(13.2, 11.8, (v-yt)/6.7))
    for s in S_: a, b, c = k(OB), k(yt), k(33.4); M_.beam((s*a[0], OB-.05, a[1]), (s*b[0], yt, b[1]), .62, .95, 'grey'); M_.beam((s*b[0], yt, b[1]), (s*c[0], 33.4, c[1]), .52, .9, 'dark'); M_.beam((s*b[0], yt, b[1]), (s*.3, yt, zm), .22, .3, 'grey'); M_.beam((s*a[0]*1.0, OB+.02, a[1]), (s*a[0], OB+.1, a[1]), .95, .95, 'grey')
    M_.beam((-k(yt)[0]-.3, yt, 13.2), (k(yt)[0]+.3, yt, 13.2), .34, .3, 'grey'); M_.beam((0, OB-.05, zm), (0, yt+.1, zm), .6, .6, 'grey'); M_.tube([(0, yt, zm), (0, 39.0, zm)], .31, 24, 'dark'); M_.prism([(1.3, 11.9), (1.3, 13.3), (.2, 13.3), (.2, 11.9)], yt+.1, yt+.35, 'grey')
    M_.rungs(.0, OB+.3, 33.4, zm-.31, 'z-', .5, .36, .14)
    # a plated bay between her legs, a bracket abaft it, the lookouts' floor and the star over them
    M_.loft([[(s*(x+.05), v, c) for s, x, c in ((1, k(v)[0], k(v)[1]), (1, .3, zm-.1), (-1, .3, zm-.1), (-1, k(v)[0], k(v)[1]))] for v in (29.95, 31.0)], 'dark', caps=True); fin(M_, [(0, v, c) for v, c in ((29.95, zm), (30.95, zm-2.2), (31.05, zm-2.2), (31.05, zm))], 'dark', .1); deck_(M_, [(.7, 9.0), (.7, 11.2), (-.7, 11.2), (-.7, 9.0)], 31.1, .07, 'dark')
    for s in S_: M_.tube([(s*.55, 31.1, 9.3), (s*1.2, 33.6, 9.0)], .1, 8, 'dark'); M_.box(.7, .8, .7, s*.1, 32.0, 12.7, .05, 'grey') if s > 0 else None
    o = both([(.9, 9.2), (3.1, 9.6), (3.1, 12.9), (1.5, 15.6)]); deck_(M_, o, 33.75, .1, 'dark'); rail_(M_, o, 33.75, 1.0, 1.1, closed=True)
    for a in [2*pi*i/8+.39 for i in range(8)]: M_.push(T(0, 33.66, 11.9) @ RY(a)); M_.side([(.2, 0), (2.9, 0), (2.9, -.1), (.2, -1.35)], .08, 0, mat='dark'); M_.pop()
    M_.lathe([(.85, 33.75), (.85, 35.4), (0, 35.4)], 0, 0, 13.3, 'y', 30, 'dark'); M_.box(1.0, 1.4, 1.0, 0, 36.0, 13.3, .05, 'grey'); M_.box(.5, 1.0, .5, 0, 37.0, 13.3, .05, 'grey'); M_.ring(.75, .07, 0, 38.1, 13.5, 'x', 26, 7, 'grey'); [M_.rod((0, 37.35, 13.5), (0, 38.85, 13.5), .03, 5, 'grey'), M_.rod((0, 38.1, 12.75), (0, 38.1, 14.25), .03, 5, 'grey')]; M_.tube([(0, 37.4, 13.4), (-.2, 38.9, 12.9), (-.2, 39.6, 12.9)], .05, 7, 'grey'); [M_.rod((-.2+e, 39.4, 12.9), (-.2+e, 40.2, 12.9), .025, 4, 'grey') for e in (-.5, -.25, .25, .5)]; M_.rod((-.75, 39.8, 12.9), (.35, 39.8, 12.9), .03, 5, 'grey')
    M_.lathe([(.35, 0), (.35, .8), (.28, .9), (.28, 1.1), (0, 1.1)], -1.9, 33.75, 14.0, 'y', 18, 'grey'); M_.box(1.25, .45, .5, -1.9, 35.15, 14.1, .05, 'grey'); [M_.lathe([(.22, 0), (.22, .55), (.15, .7), (0, .72)], s*x, 33.75, z, 'y', 16, 'white') for s, x, z in ((1, 2.5, 12.6), (-1, 2.6, 12.4), (1, .7, 15.0))]; lampy(M_, 2.0, 33.75, 10.4, 1.3, .42)
    # her pole: a cage round its foot, two yards, a sleeve, the crossed arms and the turning lattice at its head
    pole(M_, (0, 38.9, zm), (0, 46.0, zm), table([(38.9, .3), (43, .27), (46, .22)])); M_.box(1.1, 1.2, 1.0, 0, 40.0, zm, .06, 'grey'); M_.box(.9, 1.1, .7, -.25, 42.9, zm, .06, 'grey')
    for s in S_: M_.rod((s*.95, 39.2, zm), (s*.95, 42.0, zm), .07, 8, 'grey'); M_.rod((0, 39.2, zm+s*.95), (0, 42.0, zm+s*.95), .07, 8, 'grey')
    for v in (39.6, 40.6, 41.6): M_.rod((-.95, v, zm), (.95, v, zm), .035, 5, 'grey'); M_.rod((0, v, zm-.95), (0, v, zm+.95), .035, 5, 'grey')
    M_.rod((0, 40.9, zm), (2.4, 40.9, zm-.6), .05, 6, 'grey')
    for v in (38.95, 42.5):
        M_.rod((-5.2, v, zm+.15), (5.2, v, zm+.15), .09, 10, 'grey')
        for s in S_: [M_.rod((s*x, v-.55, zm+.15), (s*x, v+.55, zm+.15), .07, 8, 'grey') for x in (2.6,)]; M_.box(.14, .55, .14, s*4.9, v+.3, zm+.15, .03, 'white')
    M_.loft([[(r*math.sin(2*pi*i/8+pi/8), v, zm+r*math.cos(2*pi*i/8+pi/8)) for i in range(8)] for v, r in ((44.0, .24), (45.5, 1.15), (45.65, 1.15))], 'grey', caps=True); dipole_arms(M_, 45.6, zm, 4.5, (pi/4, 3*pi/4, 5*pi/4, 7*pi/4), .55)
    for i in range(8): a = 2*pi*i/8; M_.rod((.85*math.sin(a), 45.6, zm+.85*math.cos(a)), (.85*math.sin(a), 46.3, zm+.85*math.cos(a)), .03, 5, 'grey')
    M_.ring(.85, .035, 0, 46.3, zm, 'y', 24, 5, 'grey'); M_.rod((0, 45.6, zm), (0, 46.7, zm), .09, 9, 'grey')
    with M_.at(T(0, 46.75, zm) @ RY(.35)): [M_.beam((-1.6, v, e), (1.6, v, e), .05, .05, 'grey') for v in (-.14, .2) for e in (-.14, .14)]; [M_.beam((lerp(-1.6, 1.6, i/8), -.14, .14), (lerp(-1.6, 1.6, i/8), .2, .14), .05, .04, 'grey') for i in range(9)]


# ---- her funnels: plain ovals, their heads cut aslant ----------------------------------------------------------------------------------------
FZ = [(6.9, 1), (-16.95, 0)]
def funnels(out, LAMPS):
    B = P('Funnels'); out.append(B); B.crease = 32; n = 72; W, Lh = 2.28, 2.96
    for z, fore_ in FZ:
        O = lambda w, l, zc: oval3(w, l, zc, 0)
        def rim(w, l, zc, f=None): return [(w*math.cos(t), (f(zc+l*math.sin(t)) if f else 0), zc+l*math.sin(t)) for t in [2*pi*i/n for i in range(n)]]
        top = lambda e, d: (lambda c: 27.7+(c-(z-2.96))*(30.12-27.7)/(1.72+2.96)+d)                            # the slant: from her after edge up to a peak near her front
        lv = lambda w, l, v: [(x, v, c) for x, _, c in rim(w, l, z)]; R0 = lv(W, Lh, 27.72)
        rings = [lv(W, Lh, 14.5 if not fore_ else D3-.05), lv(W, Lh, 20.9), lv(W+.03, Lh+.03, 20.93), lv(W+.03, Lh+.03, 21.0), lv(W, Lh, 21.03), lv(W, Lh, 24.5), R0]
        t1, t2, t3, t4 = (rim(w, l, z-.62+d, top(0, e)) for w, l, d, e in ((1.98, 2.34, 0, 0), (1.9, 2.26, 0, .02), (1.8, 2.16, 0, -.1), (1.8, 2.16, 0, -1.1))); B.loft(rings+[t1, t2, t3, t4], 'grey', caps=False); c = t4; B.add(c, [tuple(range(n))], 'black'); B.add(c, [tuple(range(n))[::-1]], 'black')
        B.tube(t2, .035, 6, 'dark', closed=True)
        q = lambda u, v: (1.78*u*math.sqrt(max(0, 1-v*v)), top(0, -.35)(z-.62+2.1*v), z-.62+2.1*v)
        for v in (-.6, -.2, .2, .6): B.tube([q(-1, v), q(1, v)], .05, 6, 'dark')
        for u in (-.45, 0, .45): B.tube([(1.78*u, q(0, -.85)[1], q(0, -.85)[2]), (1.78*u, q(0, .85)[1], q(0, .85)[2])], .05, 6, 'dark')
        B.loft([lv(W+.16, Lh+.16, D3 if fore_ else AB-.4), lv(W+.16, Lh+.16, (D3 if fore_ else AB)+.5), lv(W, Lh, (D3 if fore_ else AB)+.62)], 'grey', caps=False)
        for s in S_:
            zz = z-1.55; x = W*math.sqrt(1-(1.55/Lh)**2); B.push(T(s*x, 0, zz) @ RY(s*(pi/2+.42))); B.rungs(0, AB if not fore_ else 18.5, 25.4, 0, 'z+', .5, .36, .16); B.pop()
            zz = z-1.0; x = W*math.sqrt(1-(1/Lh)**2); B.push(T(s*x, 0, zz) @ RY(s*(pi/2+.28))); B.tube([(-.45, 15.5 if not fore_ else 18.2, .14), (-.45, 26.1, .14)], .05, 7, 'grey')
            for v in (26.3, 26.75): B.box(1.0, .09, .3, 0, v, .12, .03, 'grey')
            B.prism([(-.9, 0), (.35, 0), (.35, .55), (-.9, .55)], 24.1, 24.16, 'grey'); [B.tube([(-.9, v, .02), (-.9, v, .55), (.35, v, .55), (.35, v, .02)], .025, 5, 'grey') for v in (24.6, 25.1)]; [B.rod((e, 24.1, .55), (e, 25.1, .55), .025, 5, 'grey') for e in (-.9, .35)]; B.pop()
            zz = z+1.55; B.push(T(s*W*math.sqrt(1-(1.55/Lh)**2), 0, zz) @ RY(s*(pi/2-.42))); B.tube([(-.1, 26.0, .02), (-.1, 26.05, .25), (.75, 26.1, .2)], .04, 6, 'grey') if fore_ else None; B.pop()
        if fore_:                                                                               # a little cage before her, two pipes up her back
            a = z+Lh; B.prism([(.75*math.sin(t), a+.75-.75*math.cos(t)) for t in [2*pi*i/16 for i in range(16)]], 24.0, 24.06, 'grey'); [B.ring(.75, .025, 0, v, a+.75, 'y', 22, 5, 'grey') for v in (24.5, 25.0)]; [B.rod((.75*math.sin(t), 24.0, a+.75-.75*math.cos(t)), (.75*math.sin(t), 25.0, a+.75-.75*math.cos(t)), .025, 5, 'grey') for t in [2*pi*i/8 for i in range(8)]]; B.rod((0, 24.0, a+1.1), (0, 22.9, a-.02), .05, 6, 'grey'); lampy(B, 0, 24.06, a+.7, 0, .24); B.rungs(0, 22.3, 24.0, a, 'z+', .42, .33, .12)
            [eye(B, s*.9, 26.9, z-2.78, pi-s*.3, .24) for s in S_]
        else:
            a = z+Lh                                                                                    # brackets, her two hoops of wire aerial, and abaft her a lamp in its box
            for v, l in ((26.45, 1.5), (24.65, 1.35)): B.prism([(.75, a-.1), (.3, a+l), (-.3, a+l), (-.75, a-.1)], v-.05, v+.05, 'grey'); [fin(B, [(s*.35, v-.05, a-.05), (s*.35, v-.05, a+l), (s*.35, v-.95, a-.05)]) for s in S_]
            for v in (29.2, 27.55): B.rod((0, v, z+2.4), (0, v, a+1.1), .04, 6, 'grey'); [B.tube([(.38*math.sin(t)*e, v+.52*(1-math.cos(t)*0)*s*abs(math.cos(t)) if 0 else v+s*(.06+.5*(1-abs(math.sin(t)))), a+1.1+.38*math.cos(t)*e) for t in [2*pi*i/16 for i in range(17)]], .018, 4, 'rail') for s in S_ for e in (1.0,)]; [B.rod((0, v, a+1.1), (.38*math.sin(t), v+s*.5*0+s*.06, a+1.1+.38*math.cos(t)), .015, 4, 'rail') for s in S_ for t in (0, 1.57, 3.14, 4.71)]
            B.tube([(0, 29.25, a+.3), (0, 27.5, a+.3)], .04, 6, 'grey'); b = z-Lh
            [B.prism([(.7, b-.95), (.7, b+.1), (-.7, b+.1), (-.7, b-.95)], v-.04, v+.04, 'grey') for v in (25.95, 27.3)]; B.box(1.4, 1.5, .08, 0, 26.62, b-1.0, .03, 'grey'); lampy(B, 0, 25.98, b-.5, pi/2, .42)
            # the hooded bay before her: a rounded tub with a square box behind it, on a plated bracket
            o = [(1.25*math.sin(t), -11.95+1.05*math.cos(t)) for t in [lerp(-pi/2, pi/2, i/18) for i in range(19)]]; q = o+[(1.25, -13.2), (-1.25, -13.2)]; B.prism(q[::-1], 21.45, 21.6, 'grey'); plate_(B, [(1.25, -13.2)]+o[::-1]+[(-1.25, -13.2)], 21.5, 23.1, th=.07); B.tube([(x*1.05, 23.12, -11.95+(c+11.95)*1.05) for x, c in o], .06, 7, 'grey')
            B.prism([(1.75, -15.0), (1.75, -13.1), (-1.75, -13.1), (-1.75, -15.0)], 21.5, 23.1, 'grey') ; B.loft([[(x, v, c) for x, c in ((1.1, a0), (1.1, -14.1), (-1.1, -14.1), (-1.1, a0))] for v, a0 in ((20.3, -13.9), (21.5, -11.5))], 'grey', caps=True); B.lathe([(.3, 21.6), (.3, 23.2), (0, 23.5)], .2, 0, -12.0, 'y', 18, 'white')


# ---- amidships: her boats and the cranes that lift them ------------------------------------------------------------------------------------------
def crib(B, x, y, z, l, b, h, yw):
    with B.at(T(x, 0, z) @ RY(yw)):
        for e in (-.3, .02, .3): B.box(b*.8, .3, .2, 0, y+.15, l*e, .02, 'grey'); [B.beam((s*b*.36, y+.05, l*e), (s*b*.47, y+h*.7, l*e), .12, .12, 'grey') for s in S_]
def midships(out):
    B = P('Boat_Deck'); out.append(B); B.crease = 28; q = [(9.5, -12.4), (9.5, -.6), (9.2, .9), (8.4, 1.9), (6.9, 2.35)]; block(B, [(6.9, -12.4)]+[(9.5, -12.4)]+catm(q[1:], 4), low, LD) if 0 else block(B, [(9.5, -12.4)]+catm(q[1:], 4), low, LD); block(B, [(4.2, -12.0), (4.2, 2.6)], LD-.04, 14.4)
    for s in S_:
        b = [(9.3, -17.2), (14.2, -17.2), (14.2, -.35), (9.3, -.35)]; o = side(b, s); B.prism(o, low, 8.9, 'grey', bottom=False, top=False); deck_(B, o, 8.95, .09); rail_(B, [(s*14.1, -.5), (s*14.1, -17.0)], 8.95, 1.0, 1.5); rail_(B, [(s*9.35, -12.2), (s*9.4, -.6), (s*8.4, 1.8), (s*6.9, 2.2)], LD, 1.0, 1.5)
        ports_(B, (14.2, -.4), (14.2, -17.2), 8.3, (.13, .32, .45, .53, .72, .86, .95), .18) if s > 0 else None; ports_(B, (9.5, -1), (9.5, -12), 10.1, (.12, .3, .5, .7, .88), .19) if s > 0 else None
        for e in (-1, 1): B.tube([(s*14.28, 7.7, -5.6+e*.25), (s*14.28, 7.95, -5.6+e*.6), (s*14.28, 8.1, -5.6+e*3.0)], .05, 6, 'grey'); B.tube([(s*14.28, 7.2, -5.6+e*.25), (s*14.28, 7.45, -5.6+e*.6), (s*14.28, 7.6, -5.6+e*3.0)], .05, 6, 'grey')
        motorboat(B, s*1.72, 14.72, -4.85, pi-s*.02, 13.9, 3.1, 1.75); crib(B, s*1.72, 14.4, -4.85, 13.9, 3.1, 1.75, pi)
        pulling(B, s*7.35, LD+.4, -4.4, -s*.03, 14.3, 3.6, 1.75); crib(B, s*7.35, LD, -4.4, 14.3, 3.6, 1.75, 0); pulling(B, s*7.2, LD+1.9, -3.9, 0, 9.4, 2.2, .9); pulling(B, s*7.1, LD+2.55, -3.6, 0, 5.2, 1.6, .7)
        # her cutter under its davits, a small motor boat and bollards on the same deck
        pulling(B, s*12.9, 11.2, -4.5, 0, 9.3, 2.5, 1.15, 'grey'); picket(B, s*11.2, 9.25, -13.3, .0, 5.6, 1.8, .95); crib(B, s*11.2, 8.95, -13.3, 5.6, 1.8, .9, 0)
        for z in (-.85, -8.1): B.tube([(s*14.42, 6.6, z), (s*14.42, 11.8, z), (s*14.35, 13.1, z), (s*14.0, 13.9, z), (s*13.4, 14.25, z), (s*12.8, 14.2, z)], .15, 12, 'grey'); [B.box(.5, .25, .55, s*14.3, v, z, .04, 'grey') for v in (8.6, 7.0)]; B.rod((s*12.85, 14.15, z), (s*12.85, 12.3, z), .025, 5, 'rail'); B.box(.2, .4, .18, s*12.85, 13.4, z, .04, 'grey'); B.beam((s*14.3, 9.0, z), (s*12.4, 10.9, z), .1, .1, 'white')
        B.cyl(.07, 8.6, s*14.3, 10.9, -4.5, 'z', 10, .01, 'wood'); B.tube([(s*12.85, 14.2, -.85), (s*12.85, 14.0, -4.5), (s*12.85, 14.2, -8.1)], .015, 4, 'rail')
        for z in (-9.5, -11.2): B.lathe([(.36, 0), (.36, .6), (.5, .64), (.5, .82), (.4, .88), (0, .9)], s*13.3, 9.05, z, 'y', 24, 'grey')
        B.box(1.1, .12, 2.9, s*13.3, 9.0, -10.35, .03, 'grey'); B.box(.8, .9, 2.0, s*13.5, 9.4, -16.0, .05, 'grey')
        steps(B, (s*12.6, MD(12, 1.6), 2.4), (s*12.6, 8.95, -.5), .75)
        for w, z, v, h in ((9.5, .7, 10.6, .0),): floats(B, T(s*8.0, 9.6, 2.5) @ RY(s*.5), 1, 2.6, 1.4) if 0 else None
def cranes(out):
    "her two boat cranes: open lattices, heeled by her fore funnel, climbing aft to an elbow and reaching on over her boats"
    for s, nm in ((1, 'Port'), (-1, 'Starboard')):
        C = P(f'Crane_{nm}'); out.append(C); C.crease = 28; A, E, H = (6.3, 14.9, -.6), (5.85, 20.2, -6.0), (6.0, 21.9, -10.9); hz = A[2]; C.lathe([(.95, LD), (.95, 14.1), (1.1, 14.2), (1.1, 14.5), (0, 14.5)], s*A[0], 0, hz, 'y', 36, 'grey'); C.box(1.5, .7, 1.5, s*A[0], 14.8, hz, .06, 'grey')
        c4 = lambda p_, w, u, d: [(s*p_[0]+e*w, p_[1]+v*u[0], p_[2]+v*u[1]) for e, v in ((-1, d[0]), (1, d[0]), (1, d[1]), (-1, d[1]))]
        st = [c4(A, .55, (1, 0), (-.35, .5)), c4(E, .5, (.85, -.5), (-1.55, .55)), c4(H, .3, (.9, -.4), (-.25, .25))]
        for a, b, n in ((st[0], st[1], 5), (st[1], st[2], 4)):
            for j in range(4): C.tube([a[j], b[j]], .1, 8, 'grey')
            pt = lambda j, t: tuple(lerp(a[j][k], b[j][k], t) for k in range(3))
            for i in range(n):
                for j, k in ((0, 3), (1, 2), (0, 1), (3, 2)): C.rod(pt(j, i/n), pt(k, (i+1)/n), .05, 6, 'grey'); C.rod(pt(j, (i+1)/n), pt(k, (i+1)/n), .05, 6, 'grey')
        C.loft([[(x+(e), y, z) for x, y, z in [st[1][j]]][0] and [(p_[0]+e*.06, p_[1], p_[2]) for p_ in (st[1][0], st[1][3])] for e in (-1, 1)], 'grey', caps=False) if 0 else None
        for j, k in ((0, 3), (1, 2)): C.beam(st[1][j], st[1][k], .14, .55, 'grey')
        C.lathe([(.3, -.06), (.34, -.03), (.34, .03), (.3, .06), (0, .06)], s*H[0], H[1], H[2]-.1, 'x', 22, 'grey'); C.lathe([(0, -.06), (.3, -.06)], s*H[0], H[1], H[2]-.1, 'x', 22, 'grey'); C.rod((s*H[0], H[1]-.3, H[2]-.35), (s*H[0], H[1]-2.0, H[2]-.35), .025, 5, 'rail'); C.box(.26, .45, .22, s*H[0], H[1]-2.1, H[2]-.35, .05, 'dark')
        for e in (-.3, 0, .3): C.rod((s*A[0]+e, 15.4, hz), (s*E[0]+e*.8, E[1]+.75, E[2]-.3), .018, 5, 'rail'); C.rod((s*E[0]+e*.8, E[1]+.75, E[2]-.3), (s*H[0]+e*.5, H[1]+.3, H[2]), .018, 5, 'rail')


# ---- her after superstructure ----------------------------------------------------------------------------------------------------------------
def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 24; Q1 = [(2.6, -48.7), (4.6, -47.9), (6.6, -45.7), (6.6, -31.4)]
    block(B, [(7.2, -21.8)]+catm([(7.25, -17.6), (7.2, -14.4), (6.4, -12.2), (4.6, -11.3)], 5), low, 14.75); block(B, [(6.85, -31.55), (6.85, -21.6)], low, AB); block(B, Q1, low, QH)
    block(B, [(1.6, -41.9), (2.7, -40.6), (2.7, -31.3)], QH-.04, UH); block(B, [(2.9, -31.4), (2.9, -19.3)], AB-.5, AT); block(B, [(1.75, -36.2), (1.75, -31.2)], UH-.04, AT)
    wl = [(6.6, -31.4), (6.6, -44.9)]; ports_(B, *wl, 11.4, (.18, .5, .75), .2); ports_(B, *wl, 8.6, (.2, .66), .2); ports_(B, (6.85, -21.6), (6.85, -31.5), 14.2, (.18, .5, .72, .92), .2); ports_(B, (6.85, -21.6), (6.85, -31.5), 11.6, (.18, .5, .7, .96), .2); ports_(B, (7.25, -15), (7.2, -21.6), 13.3, (.3, .9), .2); ports_(B, (7.25, -15), (7.2, -21.6), 10.9, (.25, .8), .2); ports_(B, (2.7, -31.4), (2.7, -37.3), 15.2, (.25, .6), .2); ports_(B, (6.6, -45.7), (4.6, -47.9), 11.0, (.5,), .2); ports_(B, (6.6, -45.7), (4.6, -47.9), 8.6, (.7,), .2)
    for s in S_:
        # the great ducts up her side, their hoods under the decks' edges
        duct(B, s, (6.85, -23), (6.85, -25), .5, 9.0, 14.9, 1.3, .75); duct(B, s, (6.6, -32.5), (6.6, -34.5), .5, 8.2, 12.9, 1.5, .8); duct(B, s, (6.6, -36.3), (6.6, -38.3), .5, 11.1, 12.9, .9, .4); duct(B, s, (7.25, -17), (7.25, -19), .5, 9.4, 13.9, .9, .5) if 0 else None
        for t, y in ((.3, 11.6), (.42, 11.55)): rack(B, s, (6.85, -21.6), (6.85, -31.5), y, t, .6) ; rack(B, s, *wl, 11.5, .4, .55); rack(B, s, *wl, 11.45, .62, .55)
        # her name, a spar slung across under it, floats, a pipe down the corner, boats' booms along the foot
        B.push(wallm(s, *wl, .81, 10.68, .03)); B.box(4.0, .62, .06, 0, 0, .0, .01, 'dark'); name(B, 'VANGUARD', .33, .42); B.pop()
        B.tube([(s*6.95, 12.4, -33.2), (s*6.95, 7.9, -44.4)], .13, 12, 'wood'); [B.beam((s*6.55, lerp(12.4, 7.9, t), lerp(-33.2, -44.4, t)), (s*7.12, lerp(12.4, 7.9, t), lerp(-33.2, -44.4, t)), .1, .14, 'grey') for t in (.1, .62)]
        for v in (9.75, 9.4): B.cyl(.11, 9.5, s*7.06, v, -27.0, 'z', 10, .01, 'wood'); [B.beam((s*6.8, v, z), (s*7.2, v, z), .07, .1, 'grey') for z in (-30.5, -26.5, -23.0)]
        for z in (-37.4, -40.8): float_(B, T(s*6.62, 7.55, z) @ RY(s*pi/2), 3.3, 1.5)
        for z in (-34.1, -42.9): B.box(.55, .8, .9, s*6.9, 7.1, z, .06, 'grey') if z > -40 else B.box(.55, .7, 1.0, s*6.9, 7.1, z, .06, 'grey')
        B.box(.32, 7.2, .5, s*5.95, 10.0, -46.5, .05, 'grey'); B.box(.9, .75, .9, s*5.95, 13.9, -46.5, .05, 'grey'); B.rungs(s*6.6, 10.7, QH-.1, -43.4, 'x+' if s > 0 else 'x-', .5, .33, .12); B.box(.3, 2.0, .3, s*6.2, 13.9, -44.9, .04, 'grey'); pipe(B, s*6.62, -33.7, s*pi/2, 7.3, 9.6)
        rail_(B, [(s*6.5, -31.8), (s*6.5, -45.6), (s*4.55, -47.75), (s*2.55, -48.55), (s*.1, -48.55)], QH, 1.0, 1.4)
        for x, z, w, l in ((5.6, -37.0, .7, .8), (5.8, -38.6, .8, .9), (5.7, -41.6, .7, .7), (6.0, -43.2, .7, .8), (5.2, -45.0, .8, .9), (4.0, -43.4, .8, .8), (3.6, -38.3, .7, .9)): B.box(w, .95, l, s*x, QH+.5, z, .05, 'grey')
        B.lathe([(.5, 0), (.5, .7), (.35, 1.0), (0, 1.05)], s*5.9, QH, -40.0, 'y', 22, 'grey'); B.loft([[(s*(5.6+x), QH+v, -41.0+c) for x, c in ((-.5*k, -.8*k), (.5*k, -.8*k), (.5*k, .8*k), (-.5*k, .8*k))] for v, k in ((0, 1), (.35, 1), (.55, .7))], 'grey', caps=True) if 0 else None
        for x, z in ((6.0, -36.0), (5.2, -37.9)): B.lathe([(.4, 0), (.4, .7), (.28, .8), (.28, 1.0), (0, 1.05)], s*x, QH, z, 'y', 22, 'grey') if 0 else None
        # the blocks and boxes round her after funnel
        B.prism(side([(3.3, -21.75), (5.75, -21.75), (5.75, -18.6), (3.3, -18.6)], s), 14.7, D3-.03, 'grey', bottom=False, top=False); deck_(B, side([(3.3, -21.75), (5.75, -21.75), (5.75, -18.6), (3.3, -18.6)], s), D3, .08); tub(B, s*4.55, D3, -20.25, s*pi/2)
        deck_(B, side([(1.5, -24.6), (4.3, -24.6), (4.3, -21.4), (1.5, -21.4)], s), AT, .1); [fin(B, [(s*2.85, AT-.1, z), (s*4.2, AT-.1, z), (s*2.85, AT-1.2, z)]) for z in (-21.5, -23.0, -24.5)]; tub(B, s*2.85, AT, -23.0, s*pi/2)
        for z, y0 in ((-25.6, AB),): steps(B, (s*3.9, AB, -26.6), (s*3.4, AT, -25.2), .6)
        for x, z, l in ((6.2, -22.9, 1.2), (6.2, -24.4, 1.2), (5.0, -22.3, .9), (5.0, -24.0, 1.2), (6.3, -11.0, .0), (6.2, -20.9, .9)): B.box(.9, .9, l, s*x, (AB if z < -21.6 else 14.75)+.48, z, .05, 'grey') if l else None
        for x, z, l in ((2.0, -32.3, 1.0), (2.15, -33.9, 1.3), (2.15, -35.4, 1.0)): B.box(.75, .9, l, s*(x+.05), UH+.48, z, .05, 'grey')
        rail_(B, [(s*2.6, -37.2), (s*2.65, -31.5)], UH, 1.0, 1.2); rail_(B, [(s*6.7, -22.0), (s*6.75, -25.6)], AB, 1.0, 1.2); rail_(B, [(s*5.65, -18.8), (s*3.5, -18.8)], D3, 1.0, 1.1)
        B.lathe([(.62, AB), (.62, 20.45), (.68, 20.5), (.56, 20.5), (.56, 19.9)], s*1.45, 0, -20.75, 'y', 28, 'grey'); B.lathe([(.57, 19.95), (0, 19.95)], s*1.45, 0, -20.75, 'y', 24, 'black')
        stand(B, s*SIX[2][0], SIX[2][2], SIX[2][1], s*pi/2); stand(B, s*SIX[3][0], SIX[3][2], SIX[3][1], s*(pi/2+.12))
        # the high-angle pair on their posts
        x, z = 7.1, -12.55; B.lathe([(1.02, LD-.05), (1.02, 16.9), (1.12, 17.2), (1.5, 18.1), (1.5, 18.95), (0, 18.95)], s*x, 0, z, 'y', 48, 'grey'); ha_(B, s*x, 19.05, z, s*pi/2)
    # the house the mainmast stands by, the little skylight, the third high-angle director on its drum, the open screen behind it
    block(B, [(1.75, -24.7), (1.75, -22.6)], AT-.04, 21.1); block(B, [(1.75, -28.2), (1.75, -26.5)], AT-.04, 21.1); B.loft([[(x, v, z) for v, z in ((21.45, -24.6), (21.55, -24.6), (21.55, -26.1), (21.1, -26.6), (21.0, -26.6), (21.42, -26.05))] for x in (-1.5, 1.5)], 'deck', caps=True); [B.beam((s*1.45, 21.0, -24.65), (s*1.45, 21.5, -24.65), .1, .1, 'grey') for s in S_]; B.lathe([(1.5, AT-.05), (1.5, 20.6), (1.56, 20.66), (0, 20.66)], 0, 0, -29.15, 'y', 52, 'grey'); ha_(B, 0, 20.75, -29.15, pi); pass
    o = [(1.5, -30.4), (1.75, -31.0), (1.75, -32.5), (1.25, -33.3)]; plate_(B, o+[(-x, z) for x, z in o[::-1]], AT, 19.95, th=.07); B.tube([(x, 19.96, z) for x, z in both(o[::-1])], .05, 6, 'grey'); [B.box(.5, .6, .5, e, AT+.9, -31.9, .05, 'grey') for e in (-.8, .7)]; tub(B, 0, AT, -34.75, pi)
    stand(B, 0, 17.5, -39.77, pi, 3.3, 4.75, 2.1); [B.box(.8, .9, .7, s*1.2, QH+.5, -42.2, .05, 'grey') for s in S_]
    # her after director on its drum, a little slit-windowed post either side of its foot
    z = -45.95; B.lathe([(2.1, QH-.05), (2.1, 15.2), (1.85, 15.35), (1.85, 15.98), (1.9, 16.02), (0, 16.02)], 0, 0, z, 'y', 60, 'grey'); dct_(B, 16.02, z, -1)
    for s in S_:
        B.prism(side([(1.5, -46.6), (2.3, -46.6), (3.1, -46.0), (3.1, -44.7), (2.7, -43.9), (1.5, -43.9)], s), QH-.05, 15.05, 'grey', bottom=False)
        for a, b, t in (((2.7, -43.9), (3.1, -44.7), .5), ((3.1, -44.7), (3.1, -46.0), .28), ((3.1, -44.7), (3.1, -46.0), .74), ((3.1, -46.0), (2.3, -46.6), .5)): B.push(wallm(s, a, b, t, 14.5)); light(B, .42, .17); B.pop()
STROKES = {'V': [((0, 1), (.5, 0)), ((.5, 0), (1, 1))], 'A': [((0, 0), (.5, 1)), ((.5, 1), (1, 0)), ((.2, .4), (.8, .4))], 'N': [((0, 0), (0, 1)), ((0, 1), (1, 0)), ((1, 0), (1, 1))], 'G': [((1, .85), (.7, 1)), ((.7, 1), (.2, 1)), ((.2, 1), (0, .75)), ((0, .75), (0, .2)), ((0, .2), (.25, 0)), ((.25, 0), (1, 0)), ((1, 0), (1, .45)), ((1, .45), (.55, .45))],
           'U': [((0, 1), (0, .2)), ((0, .2), (.25, 0)), ((.25, 0), (.75, 0)), ((.75, 0), (1, .2)), ((1, .2), (1, 1))], 'R': [((0, 0), (0, 1)), ((0, 1), (.8, 1)), ((.8, 1), (1, .78)), ((1, .78), (.8, .5)), ((.8, .5), (0, .5)), ((.45, .5), (1, 0))], 'D': [((0, 0), (0, 1)), ((0, 1), (.7, 1)), ((.7, 1), (1, .7)), ((1, .7), (1, .3)), ((1, .3), (.7, 0)), ((.7, 0), (0, 0))]}
def name(p, word, h, step):
    "raised brass letters, middled where the frame stands"
    for i, c in enumerate(word):
        x = (i-(len(word)-1)/2)*step-.13
        for (a, b), (c_, d) in STROKES[c]: p.beam((x+a*.26, -h/2+b*h, .05), (x+c_*.26, -h/2+d*h, .05), .035, .02, 'brass')


# ---- her mainmast ------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; zm, yp = -23.1, 25.1; f = -21.35; lg = lambda v: (lerp(1.35, .95, (v-AT)/6.5) if v < yp else lerp(.95, .25, (v-yp)/11), lerp(f+.35, f-.5, (v-AT)/6.5) if v < yp else lerp(f-.5, zm+.3, (v-yp)/11))
    for s in S_: a, b, c = lg(AB), lg(yp), lg(36.0); M_.tube([(s*a[0], AB, a[1]), (s*b[0], yp, b[1])], .3, 22, 'grey'); M_.tube([(s*b[0], yp, b[1]), (s*c[0], 36.0, c[1])], .28, 20, 'dark'); M_.beam((s*b[0], yp+.05, b[1]), (s*.3, yp+.05, zm), .3, .22, 'grey')
    M_.beam((0, AT, zm), (0, yp+.1, zm), .62, .66, 'grey'); M_.beam((-1.2, yp+.05, lg(yp)[1]), (1.2, yp+.05, lg(yp)[1]), .3, .24, 'grey'); M_.tube([(0, yp, zm), (0, 40.5, zm)], .33, 24, 'dark'); M_.rungs(0, AT+.2, 40.0, zm-.33, 'z-', .46, .36, .14)
    # the long bracket abaft it with a height finder at its end, a lamp over it
    [fin(M_, [(e, v, c) for v, c in ((yp-.1, zm-.3), (yp-.1, zm-3.2), (yp-.3, zm-3.2), (yp-1.35, zm-.3))]) for e in (-.3, .3)]; M_.push(T(.31, yp-.5, zm-1.2)); M_.lathe([(.22, 0), (0, 0)], ax='x', seg=20, mat='dark'); M_.pop(); deck_(M_, [(.95, zm-3.3), (.95, zm-.2), (-.95, zm-.2), (-.95, zm-3.3)], yp, .09); rail_(M_, [(.9, zm-.4), (.9, zm-3.25), (-.9, zm-3.25), (-.9, zm-.4)], yp, .95, 1.0)
    M_.lathe([(.38, 0), (.38, .55), (.28, .6), (.28, 1.2), (0, 1.2)], 0, yp, zm-2.3, 'y', 22, 'grey'); M_.box(.7, .8, .6, 0, yp+1.1, zm-2.25, .06, 'grey'); M_.box(1.3, .5, .6, 0, yp+1.95, zm-2.3, .06, 'grey'); M_.ring(.36, .05, 0, yp+1.9, zm-2.9, 'x', 20, 6, 'grey')
    M_.prism([(.5, zm-1.2), (.5, zm-.2), (-.5, zm-.2), (-.5, zm-1.2)], 27.3, 27.38, 'dark'); M_.lathe([(0, -.2), (.35, -.15), (.42, 0), (.42, .12), (.34, .12), (0, .05)], 0, 27.95, zm-.95, '-z' if 0 else 'z', 24, 'grey')
    # higher: two small stands, her yards and the crossed arms
    o = both([(.9, zm-1.3), (1.4, zm-.6), (1.4, zm+.8), (.9, zm+1.5)]); deck_(M_, o, 36.2, .09, 'dark'); rail_(M_, o, 36.2, .95, 1.0, closed=True); M_.box(1.0, 1.3, .9, 0, 37.0, zm+.7, .06, 'dark'); [M_.rod((s*1.1, 36.1, zm+d), (s*.25, 34.8, zm), .05, 6, 'dark') for s in S_ for d in (-.9, .9)]
    o = both([(.9, zm-1.0), (.9, zm+1.0)]); deck_(M_, o, 39.9, .08, 'dark'); rail_(M_, o, 39.9, .9, .95, closed=True)
    pole(M_, (0, 40.3, zm), (0, 48.9, zm), table([(40.3, .32), (44, .26), (48.9, .12)])); M_.rod((-4.9, 43.0, zm+.2), (4.9, 43.0, zm+.2), .09, 10, 'grey'); [M_.rod((s*x, 42.5, zm+.2), (s*x, 43.5, zm+.2), .06, 7, 'grey') for s in S_ for x in (2.4, 4.7)]
    M_.loft([[(r*math.sin(2*pi*i/8+pi/8), v, zm+r*math.cos(2*pi*i/8+pi/8)) for i in range(8)] for v, r in ((42.9, .3), (44.3, 1.05), (44.45, 1.05))], 'grey', caps=True); dipole_arms(M_, 44.4, zm, 4.0, (pi/4, 3*pi/4, 5*pi/4, 7*pi/4), .45); M_.box(.9, 1.2, .9, 0, 45.1, zm, .08, 'grey'); M_.rod((-1.9, 46.6, zm), (1.9, 46.6, zm), .06, 7, 'grey'); M_.rod((-1.4, 48.0, zm), (1.4, 48.0, zm), .05, 7, 'grey'); [M_.rod((s*x, v-.45, zm), (s*x, v+.45, zm), .03, 5, 'grey') for s in S_ for x, v in ((1.85, 46.6), (1.35, 48.0))]


# ---- her quarterdeck -----------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q); Q.crease = 28; on = lambda x, z: MD(x, z)
    b = on(0, -96.5); Q.prism([(1.05, -97.5), (1.05, -95.6), (-1.05, -95.6), (-1.05, -97.5)], b-.05, b+2.2, 'grey', bottom=False); Q.prism([(1.12, -97.57), (1.12, -95.53), (-1.12, -95.53), (-1.12, -97.57)], b+2.2, b+2.27, 'deck'); door_(Q, 0, b, -97.5, pi); [Q.box(.4, 1.0, .7, s*1.28, b+.9, -96.4, .05, 'grey') for s in S_]; Q.rod((0, b+2.2, -96.4), (0, b+4.4, -96.4), .035, 6, 'grey')
    h = both([(1.35, -116.0), (1.35, -112.6)]); b = on(0, -114); Q.prism(h, b-.1, 10.12, 'grey', bottom=False); deck_(Q, h, 10.2, .1); tub(Q, 0, 10.2, -114.45, pi); rail_(Q, [(-1.3, -113.5), (-1.3, -112.65), (1.3, -112.65), (1.3, -113.5)], 10.2, 1.0, 1.0)
    for s in S_: [Q.box(.5, 1.8, .85, s*1.65, b+.92, z, .05, 'grey') for z in (-113.3, -114.2, -115.1)]; [Q.cyl(.19, 2.6, s*1.66, b+2.05+.34*k, -114.2, 'z', 14, .05, 'wood') for k in range(3)]
    steps(Q, (.9, b, -110.6), (.9, 10.2, -112.6), .6)
    b = on(0, -119.6); Q.lathe([(2.75, b-.1), (2.75, b+.5), (3.42, b+.52), (3.46, b+.56), (3.46, b+.64), (3.4, b+.68)], 0, 0, -119.6, 'y', 64, 'grey'); Q.lathe([(3.41, b+.68), (0, b+.68)], 0, 0, -119.6, 'y', 64, 'deck')
    for a in (-1.15, -.35, .6, 1.5, 2.6, 3.7, 4.5): Q.push(T(0, b, -119.6) @ RY(a)); Q.tube([(0, .55, 3.35), (0, .02, 3.05)], .035, 5, 'grey'); Q.pop()
    for s in S_: steps(Q, (s*3.9, b, -116.9), (s*2.9, b+.66, -117.8), .6)
    for s in S_:
        for x, z in ((3.0, -84.6), (4.6, -87.6), (5.0, -88.8), (8.9, -76.6), (9.4, -77.3), (4.4, -93.8), (6.9, -101.2), (5.2, -99.4)): [Q.box(.42, .6, .42, s*x, on(x, z)+.28, z, .03, 'grey'), Q.box(.66, .5, .66, s*x, on(x, z)+.8, z, .04, 'grey')]
        for x, z, w, l in ((8.6, -81.4, 1.1, 1.8), (6.4, -104.6, 1.3, 1.9), (5.0, -107.6, 1.0, 1.1), (10.2, -62.8, 1.0, 1.2), (9.4, -69.2, .9, 1.4)): v = on(x, z); Q.loft([[(s*x+a*k, v+y, z+c*k) for a, c in ((-w/2, -l/2), (w/2, -l/2), (w/2, l/2), (-w/2, l/2))] for y, k in ((-.05, 1), (.22, 1), (.4, .72))], 'grey', caps=True)
        for z in (-103.4, -105.0): Q.lathe([(.32, 0), (.32, .55), (.44, .58), (.44, .74), (0, .78)], s*(ME(z)-.9), on(5, z), z, 'y', 22, 'grey')
        Q.box(.9, .1, 2.6, s*(ME(-104.2)-.9), on(5, -104.2)+.05, -104.2, .03, 'grey'); Q.box(1.4, .9, .7, s*3.5, on(3.5, -106.2)+.45, -106.2, .06, 'grey')
        z = -117.0; Q.tube([(s*(ME(z)-.25), on(4, z)+.02, z-1.0), (s*(ME(z)-.25), on(4, z)+.4, z-.7), (s*(ME(z)-.25), on(4, z)+.4, z+.7), (s*(ME(z)-.25), on(4, z)+.02, z+1.0)], .13, 10, 'grey')
    Q.tube([(0, on(0, -123.6), -123.6), (0, on(0, -123.6)+8.7, -124.4)], .065, 10, 'wood'); Q.lathe([(0, 0), (.14, .08), (.14, .18), (0, .26)], 0, on(0, -123.6)+8.65, -124.4, 'y', 14, 'grey'); [Q.rod((s*1.3, on(1, -122.2), -122.2), (0, on(0, -123)+2.6, -123.85), .045, 7, 'grey') for s in S_]
    rail_(Q, [(3.2, -123.75), (-3.2, -123.75)], on(0, -123.7)-.01, 1.0, 1.5)


def water(p, q, s):
    "a breakwater: one plain plate whose head falls away toward her side, a few brackets behind it"
    a = [(s*x, MD(x, z)-.05, MD(x, z)+h, z) for x, z, h in q]; p.loft([[(x+e, v, z+d) for e, v, d in ((0, y0, -.04), (0, y1, -.04), (0, y1, .04), (0, y0, .04))] for x, y0, y1, z in a], 'grey', caps=True); p.tube([(x, y1, z) for x, y0, y1, z in a], .05, 6, 'grey')
    for (x0, a0, b0, z0), (x1, a1, b1, z1) in zip(a, a[1:]):
        n = max(1, int(math.dist((x0, z0), (x1, z1))/1.5))
        for i in range(n): t = (i+.5)/n; x, y, h, z = (lerp(m, k, t) for m, k in ((x0, x1), (a0, a1), (b0, b1), (z0, z1))); p.beam((x, h-.08, z), (x, y+.05, z-.75*(h-y)), .05, .08, 'grey')
def breakwaters(F):
    o = both([(3.1, 80.6), (3.1, 84.6), (1.6, 86.9)]); F.prism(o, lambda x, z: MD(x, z)-.05, lambda x, z: MD(x, z)+1.2, 'grey', bottom=False, top=False); F.prism([(x*1.01, 83+(z-83)*1.01) for x, z in o], lambda x, z: MD(x, z)+1.18, lambda x, z: MD(x, z)+1.26, 'deck')
    for s in S_:
        water(F, [(3.1, 82.6, 1.15), (6.2, 80.3, .95), (11.2, 76.2, .35)], s); water(F, [(1.2, 66.4, .95), (5.2, 63.2, .95), (11.4, 58.0, .35)], s); water(F, [(5.6, 46.2, .95), (9.0, 43.2, .85), (12.2, 41.0, .3)], s)
        for z in (82.2, 84.4): F.lathe([(.34, 0), (.34, .12), (.5, .2), (.46, .34), (0, .4)], s*2.2, MD(2, z)+1.24, z, 'y', 22, 'grey')
