"""Steel Currents: Naval Battles. Mogami's upperworks, traced off the owner's five pictures of her (2 Jan 2027): a camera was solved for each of the five together off where her masts, turrets,
funnel, ends and waterline stand, and every place and height below was read through them. Plain plate all through: the long low house with its round front; the gun platform with its two lobes
and hooded look-outs; the tower, narrow at its foot and swelling to the faceted band of windows, the open wings abaft it, the flat roof rounded off aft, the eight-sided house of the
rangefinder and the domed director on it; the three-legged foremast with its arched webs and its hut; the great trunk swept up aft out of the intakes' house into an upright one, two caged
mouths over it; lamps in canvas tubs, the flat gun platforms on their posts, the after house with its two sights, her boats in their stacks, the deck for her aeroplanes, the mainmast of a
post and one raking leg with its crane. z from her middle, y from her waterline."""
from takao_up import *
from takao_up import mir, slab, rails, block, ngon, scope, port_, glass_, lamp_, cage, ped
from doria_up import scr_, rail_

MD = None                                                                                      # her deck, lent by mogami.py
SD, LH, P0, D1, W0, W1, W2, RF, H0, H1 = 7.2, 9.55, 11.95, 13.4, 16.05, 17.1, 18.1, 18.35, 19.27, 20.72     # shelter deck; the low house's roof; the gun platform; the walk round the tower; the windows' foot, sill, head; the roof; the rangefinder's house
GY = 10.62                                                                                     # the light guns' platforms by her after uptake
G1, G2, FP_, CU = (3.5, GY, 1.6), (3.25, GY, -5.9), (1.62, P0, 30.35), (5.5, P0, 21.75)        # her light guns' places
HF, HA = (7.0, 22.1), (5.95, 15.65)                                                            # the high-angle directors' posts
LAMPS = [('sl_jpn110', s*5.3, 12.5, 10.3, s) for s in S_]+[('sl_jpn110', 0, 12.65, -6.0, 1)]


# ---- the long house and the tower -----------------------------------------------------------------------------------------------------------------
LOW0 = [(0, 30.6), (1.05, 30.5), (2.05, 30.1), (3.1, 29.1), (5.35, 25.8), (5.95, 24.3), (6.15, 22.8), (6.1, 14.4), (4.9, 12.6)]
LOW1 = [(0, 30.4), (.8, 30.3), (1.5, 29.95), (2.4, 29.1), (4.95, 25.35), (5.8, 23.9), (6.1, 22.7), (6.05, 14.4), (4.85, 12.65)]
def rnd(h): return h
def lower(out):
    B = P('Bridge_House'); B.crease = 20; out.append(B); q0, q1 = both_(rnd(LOW0)[1:]), both_(rnd(LOW1)[1:]); f = lambda q, y: [(x, y if y else MD(x, z)-.06, z) for x, z in q]
    B.loft([f(q0, SD-.05), f(q1, LH-.03)], 'grey', caps=False); cap_(B, q1, LH); B.tube([(x, LH-.03, z) for x, z in q1], .04, 6, 'grey', closed=True); B.tube([(x, SD+.03, z) for x, z in q0], .05, 6, 'grey', closed=True)
    R = rnd(LOW1)
    for s in S_:
        for x, z, a in ((1.95, 29.95, .75), (2.95, 28.95, .85), (.85, 30.45, .25), (4.95, 26.1, 1.0), (6.1, 20.9, pi/2), (6.08, 17.2, pi/2)): eye(B, s*(x+.03), 8.45, z, s*a, .17)
        B.push(T(s*5.62, SD+.08, 24.95) @ RY(s*1.12)); B.door(0, 0, 0, 'z+', .8, 1.7); B.pop(); B.push(T(s*6.0, 0, 24.0) @ RY(s*1.3)); B.rungs(0, SD+.1, LH+.8, .08, 'z+', .42, .33, .12); B.pop()
        rails(B, mir(s, [(3.4, 27.55), (3.85, 26.85), (4.95, 25.25), (5.8, 23.85), (6.02, 22.7), (6.02, 21.0)]), LH); rails(B, mir(s, [(5.98, 19.6), (5.98, 14.5), (4.85, 12.75), (3.3, 12.7)]), LH)
        # lockers on its roof, a long one on deck before it, mushrooms, the stair down aft
        for x, z, w in ((4.55, 24.0, .9), (5.0, 22.9, .9)): B.push(T(s*x, LH+.34, z) @ RY(s*.5)); B.box(.62, .68, w, 0, 0, 0, .03, 'grey'); B.pop()
        B.stairs((s*5.5, SD, 11.3), (s*5.2, LH, 13.1), .7)
    B.push(T(3.15, SD+.22, 31.1) @ RY(.75)); B.box(2.6, .4, .5, 0, 0, 0, .03, 'grey'); B.pop()
    for x, z in ((4.7, 28.6), (5.35, 27.7), (4.6, 31.6), (-4.6, 31.6), (-4.9, 28.4), (4.2, 33.6), (2.6, 36.4), (-2.6, 36.4)): mush(B, x, SD, z)
    # the great ventilator before her bridge: a leaning body of plate, a rolled flange round its back
    V = [[(x, y, z) for x, z in [(w*math.copysign(abs(math.sin(t))**.75, math.sin(t)), zc+d*math.copysign(abs(math.cos(t))**.8, math.cos(t))) for t in [2*pi*i/40 for i in range(40)]]] for y, w, zc, d in ((SD-.03, 1.5, 34.15, 1.3), (8.3, 1.46, 34.0, 1.22), (9.2, 1.34, 33.8, 1.06), (9.85, 1.1, 33.6, .8), (10.2, .7, 33.45, .46), (10.28, .2, 33.4, .15))]; B.loft(V, 'grey', caps=True)
    fl = [(1.72, 7.35), (1.72, 8.9), (1.5, 9.75), (1.05, 10.25), (.5, 10.42)]; fl = catm(fl, 4); B.loft([[(x, y, z) for x, y in [(1.72, SD), *fl, (-.5, 10.42)]+[(-x, y) for x, y in fl[::-1]]+[(-1.72, SD)]] for z in (32.75, 33.2)], 'grey', caps=True)
    B.tube([(0, SD+.05, 34.15)]*0 or [(1.56*math.sin(t), SD+.04, 34.15+1.36*math.cos(t)) for t in [2*pi*i/32 for i in range(32)]], .05, 6, 'grey', closed=True)
def mush(p, x, y, z): p.lathe([(.2, 0), (.2, .42), (.36, .5), (.4, .56), (.4, .78), (.34, .84), (0, .86)], x, y, z, 'y', 20, 'grey')
# the tower's port side at each height: the edge of its flat face, then round its flank to its back
ROWS = [(9.5, [(.95, 30.0), (1.65, 29.5), (2.5, 28.2), (3.3, 26.5), (3.9, 24.6), (4.2, 20.6)]), (11.2, [(.9, 29.55), (1.4, 28.75), (1.5, 27.6), (1.9, 26.1), (2.5, 24.6), (2.6, 20.9)]),
        (12.3, [(.9, 29.45), (1.45, 28.5), (1.55, 27.4), (1.9, 26.0), (2.4, 24.5), (2.4, 21.3)]), (13.6, [(1.06, 29.45), (1.78, 28.35), (1.95, 27.2), (2.2, 25.9), (2.55, 24.3), (2.45, 21.35)]),
        (14.8, [(1.25, 29.44), (2.25, 28.1), (2.52, 26.95), (2.8, 25.6), (3.05, 23.8), (2.65, 21.5)]), (16.05, [(1.46, 29.42), (2.72, 27.86), (3.05, 26.7), (3.5, 25.2), (3.66, 23.5), (2.9, 21.8)])]
def flank(y):
    j = next((i for i in range(len(ROWS)-1) if y <= ROWS[i+1][0]), len(ROWS)-2); (a, p), (b, q) = ROWS[j], ROWS[j+1]; k = (y-a)/(b-a); return [(lerp(u[0], v[0], k), lerp(u[1], v[1], k)) for u, v in zip(p, q)]
def on_(p, s, y, i, r=.16, slit=False):
    q = flank(y); k = int(i); a, b = (-q[0][0]*s*s, q[0][1]) if i < 0 else q[k], q[0] if i < 0 else q[k+1]; t = i+1 if i < 0 else i-k; x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); p.push(T(s*x, y, z) @ RY(s*math.atan2(a[1]-b[1], b[0]-a[0])))
    if slit: p.box(.62, .22, .1, 0, 0, .01, .03, 'grey'); p.cube(.46, .1, .04, 0, 0, .05, 'glass')
    else: p.port(0, 0, .02, 'z+', r)
    p.pop()
def hooded(p, x, y0, y, top, z, r, a):
    "a hooded look-out: a round bucket, a drum in it cut off on a slope, its shutter drawn back on two rails"
    drum(p, x, z, [(r*.55, y0-.02), (r*.96, y0), (r, y0+.06), (r, y), (r+.05, y+.02), (r+.05, y+.1), (0, y+.1)], 32); R = r*.88; n = 32
    with p.at(T(x, 0, z) @ RY(a)):
        c = [(R*math.sin(t), R*math.cos(t)) for t in [2*pi*i/n for i in range(n)]]; sl = lambda d: min(top, top-(d+.1)*1.15) if d > -.1 else top
        p.loft([[(u, y+.08, v) for u, v in c], [(u, sl(v), v) for u, v in c]], 'grey', caps=True)
        for e in (-.34, 0, .34): p.tube([(e*r, sl(v)+.03, v) for v in (-.08*r, R*.5, R*.9)], .03, 5, 'rail'); 
        p.beam((-.17*r, sl(.1)+.02, .1), (-.17*r, sl(R*.8)+.02, R*.8), .22*r, .03, 'canvas'); p.port(R*.94, lerp(y, top, .55), 0, 'x+', .12); p.port(-R*.94, lerp(y, top, .55), 0, 'x-', .12)
def tower(out):
    B = P('Bridge'); B.crease = 24; out.append(B); ys = []
    for (a, _), (b, _) in zip(ROWS, ROWS[1:]): ys += [lerp(a, b, k/3) for k in range(3)]
    ys.append(W0)
    for s in S_: grid(B, [[(s*x, y, z) for x, z in flank(y)] for y in ys], 'grey', flip=s < 0)
    K = P('Bridge_Face'); out.append(K); grid(K, [[(x, y, flank(y)[0][1]) for x in (-flank(y)[0][0], flank(y)[0][0])] for y in ys], 'grey', flip=False); grid(K, [[(x, y, flank(y)[-1][1]) for x in (flank(y)[-1][0], -flank(y)[-1][0])] for y in ys], 'grey', flip=False)
    # the gun platform round its front, its two lobes, its underside drawn in, the knees under it
    o = [(.45, 30.95), (.95, 31.35), (1.65, 31.5), (2.35, 31.25), (2.85, 30.6), (3.3, 29.6), (3.7, 28.6), (3.85, 27.2), (3.6, 25.5), (2.9, 23.6)]; o = [(0, 30.85)]+catm(o, 3); f = both_(o[1:]); u = [(x*.86, z-.35*(z > 28)) for x, z in f]
    B.loft([[(x, 11.1, z) for x, z in u], [(x, 11.35, z) for x, z in f], [(x, P0-.03, z) for x, z in f]], 'grey', caps=True); cap_(B, f, P0); B.tube([(x, P0-.03, z) for x, z in f], .045, 6, 'grey', closed=True)
    for s in S_:
        for x, z, b in ((.85, 31.1, 29.6), (2.5, 30.3, 28.6)): fin(B, [(s*x, 11.12, z), (s*x*.8, 11.12, b), (s*x*.72, 9.75, b+.25)], th=.07)
        rails(B, mir(s, [(3.5, 28.2), (3.78, 27.2), (3.55, 25.5), (2.95, 23.7)]), P0) if s < 0 else rails(B, mir(s, [(3.72, 26.6), (3.55, 25.5), (2.95, 23.7)]), P0)
        hooded(B, s*3.75, 10.75, P0, 13.35, 29.5, .64, s*.75)
        # the sight in its tall drum behind it, a pipe bent out of its head, lockers
        drum(B, s*3.05, 27.95, [(.66, P0), (.66, 12.9), (.7, 12.92), (.7, 13.0), (.64, 13.02), (.62, 14.05), (.56, 14.1), (0, 14.12)], 32); B.tube(bend([(s*3.05, 14.1, 27.95), (s*3.05, 14.85, 27.95), (s*2.35, 15.15, 28.35)], .3, 5), .055, 8, 'grey'); hp(B, .64, s*3.05, 13.6, 27.95, .02)
        for a in (.1, 1.5): B.push(T(s*3.05, 13.1, 27.95) @ RY(s*(.75+a))); B.lathe([(.2, .55), (.2, .85), (.15, .88), (.14, .8), (0, .8)], 0, 0, 0, 'z', 16, 'grey'); B.pop()
        B.box(.6, .55, .8, s*1.95, P0+.28, 29.1, .03, 'grey')
        # its scuttles and its slits
        for y, i in ((15.25, .5), (15.25, 2.6)): on_(B, s, y, i, .17)
        on_(B, s, 13.15, .35, slit=True)
        # the walk round its back, a deck up: from one hooded look-out past another to the lamp's round
        w = mir(s, [(2.6, 25.6), (3.1, 24.3), (3.95, 22.7), (4.55, 21.5), (4.95, 20.7), (5.05, 19.95), (4.7, 19.25), (4.05, 18.98), (3.4, 19.2), (2.9, 20.2), (2.4, 21.6)]); slab(B, w, D1, .22, 'grey'); rails(B, mir(s, [(3.55, 23.35), (3.95, 22.6), (4.5, 21.45), (4.88, 20.68), (4.97, 19.95), (4.65, 19.32), (4.05, 19.06), (3.45, 19.27)]), D1)
        hooded(B, s*3.25, 13.05, 13.72, 15.35, 24.95, .68, s*1.0); hooded(B, s*3.05, 13.3, 13.9, 15.75, 21.7, .8, s*1.5); lamp_(B, s*4.1, D1, 20.0, s*1.5)
        # the cup of a light gun lower down, its bulwark swept out of the tower's side, the post under it
        k = mir(s, [(2.7, 24.0), (4.1, 23.55), (5.5, 22.85), (6.2, 22.4), (6.45, 21.8), (6.25, 21.15), (5.6, 20.75), (4.6, 20.8), (2.9, 20.9)]); slab(B, k, P0, .25, 'grey'); scr_(B, k[1:-1] if True else k, P0-.25, 12.9); B.rod((s*5.5, LH, 21.5), (s*5.5, P0-.2, 21.5), .1, 10, 'grey'); B.stairs((s*3.6, P0, 19.3), (s*3.4, D1, 20.3), .5) if False else None
        # the stair up from the low house's roof, the breather's cone at the tower's foot
        B.stairs((s*4.9, LH, 24.3), (s*3.3, P0, 25.9), .55)
        B.door(s*2.75, P0+.05, 24.6, 'x+' if s > 0 else 'x-', .7, 1.6)
    for x in (-.55, .55): port_(B, T(x, 15.25, flank(15.25)[0][1]+.02), .17)
    B.push(T(0, 13.15, flank(13.15)[0][1]+.01)); B.box(.62, .22, .1, 0, 0, 0, .03, 'grey'); B.cube(.46, .1, .04, 0, 0, .045, 'glass'); B.pop()


# ---- the bridge: its windows, its wings, its roof and what stands on it --------------------------------------------------------------------------
WN = [(1.46, 29.46), (2.74, 27.88), (2.72, 25.85)]
def bridge(out):
    B = P('Compass_Bridge'); B.crease = 30; out.append(B); WG = [(2.74, 25.9), (3.38, 26.2), (3.66, 25.2), (4.0, 23.8), (3.85, 22.7), (3.3, 21.75)]
    f = both_([*WN[:2], (2.74, 26.0), *WG[1:], (1.6, 21.3)]); B.prism(f, W0-.12, W0-.03, 'grey'); cap_(B, f, W0)
    face = [(-x, z) for x, z in WN[:2]][::-1]+WN[:2]; e = .05
    for a, b, n in (((-1.46, 29.46), (1.46, 29.46), 5), *[q for s in S_ for q in [(mir(s, WN[:2])[0], mir(s, WN[:2])[1], 4), (mir(s, WN[1:])[0], mir(s, WN[1:])[1], 4)]]): B.wall([a, b], W0-.12, W1, .06); glass_(B, [a, b], W1, W2, n, .045); B.wall([a, b], W2, RF-.1, .06)
    B.tube([(x, W0-.1, z) for x, z in [(-x, z) for x, z in WN[::-1]]+WN], .045, 6, 'grey'); B.wall([(-2.72, 25.85), (-2.1, 25.5), (2.1, 25.5), (2.72, 25.85)][::-1], W0, RF-.1, .05)
    for s in S_:
        g = mir(s, WG); scr_(B, g, W0-.14, W1-.1); rails(B, mir(s, [(3.25, 21.75), (1.7, 21.4), (.1, 21.35)]), W0)
        B.push(T(s*3.75, W0+.45, 24.85) @ RY(s*1.32)); B.cube(.72, .42, .05, 0, 0, .04, 'red' if s > 0 else 'blue'); B.cube(.22, .3, .2, -s*.42, 0, .12, 'grey'); B.pop()        # her side light in its box
        for x, z, a in ((3.15, 25.3, 1.3), (3.5, 23.9, 1.5), (3.1, 22.6, 2.1)): scope(B, s*x, W0, z, s*a)
        B.push(T(s*3.0, D1+.02, 20.9) @ RY(s*.3)); B.loft([[(a, 0, b) for a, b in ((-.3, -.85), (.3, -.85), (.3, .85), (-.3, .85))], [(a, .85, b) for a, b in ((-.3, -.85), (.02, -.85), (.02, .85), (-.3, .85))]] if s > 0 else [[(a, 0, b) for a, b in ((-.3, -.85), (.3, -.85), (.3, .85), (-.3, .85))], [(a, .85, b) for a, b in ((-.02, -.85), (.3, -.85), (.3, .85), (-.02, .85))]], 'grey', caps=True)
        for i in range(6):
            for k in range(3): y = .17+.25*k; B.cube(.05, .16, .2, s*(.3-.28*y/.85+.005), y, -.7+.28*i, ('red', 'white', 'blue', 'brass')[(i*2+k) % 4])
        B.pop()
        # the flag deck: lockers of flags along its after rails
        B.box(.5, .95, 1.9, s*2.2, D1+.5, 20.3, .03, 'wood') if False else None
    # the trunk that carries the roof abaft the windows, tapering up
    h = lambda a, zf, za, n=40: [(a*math.copysign(abs(math.sin(t))**.7, math.sin(t)), (zf+za)/2+(zf-za)/2*math.copysign(abs(math.cos(t))**.7, math.cos(t))) for t in [2*pi*i/n for i in range(n)]]; B.loft([[(x, y, z) for x, z in h(a, zf, za)] for y, a, zf, za in ((W0-.05, 1.75, 25.6, 21.7), (RF-.1, 1.45, 25.6, 22.7))], 'grey', caps=True)
    # the roof: a flat plate faceted before, rounded off aft, its rolled lip; the railed step at its front
    r = [(1.55, 29.68), (3.18, 28.1), (3.4, 26.9), (3.4, 25.7)]+catm([(3.4, 25.7), (3.05, 24.0), (2.6, 22.95), (1.75, 22.33), (.5, 22.05)], 5)[1:]; q = both_(r); B.loft([[(x*.985, RF-.2, (z-25.8)*.985+25.8) for x, z in q], [(x, RF-.14, z) for x, z in q], [(x, RF-.02, z) for x, z in q]], 'grey', caps=True); cap_(B, q, RF, 'grey'); B.tube([(x, RF-.06, z) for x, z in q], .06, 8, 'grey', closed=True)
    i_ = [(x*.93, (z-25.8)*.94+25.8) for x, z in r]
    for s in S_: rails(B, mir(s, i_[2:]), RF); rails(B, mir(s, [(.75, 29.35), (1.45, 29.3), (1.6, 28.3)]), RF)
    rails(B, [(-.75, 29.35), (.75, 29.35)], RF); B.box(.35, .16, .5, .9, RF+.08, 28.6, .03, 'grey')
    # the rangefinder's house on its round foot, eight-sided, its arms; the door, the ladder, the two windows before
    drum(B, 0, 24.85, [(1.55, RF-.02), (1.55, H0-.04), (1.45, H0), (0, H0)], 48); o = both_([(.9, 27.12), (1.42, 26.0), (1.46, 24.2), (1.36, 23.3), (.8, 22.98)]); walls(B, o, H0, H1-.05); B.prism(o, H0-.03, H0+.02, 'grey'); cap_(B, o, H1, 'grey'); B.tube([(x, H1-.03, z) for x, z in o], .035, 6, 'grey', closed=True)
    for s in S_:
        B.push(T(0, 20.3, 23.95) @ RY(0 if s > 0 else pi)); B.lathe([(.44, 1.38), (.44, 1.52), (.36, 1.6), (.3, 1.62), (.3, 3.0), (.33, 3.04), (.33, 3.3), (.28, 3.34), (0, 3.34)], 0, 0, 0, 'x', 28, 'grey'); B.cube(.2, .26, .05, 3.1, .03, .31*s, 'black'); B.pop()
        B.push(T(s*1.17, 0, 26.55) @ RY(s*1.12)); B.door(0, H0+.06, .0, 'z+', .62, 1.15) if s > 0 else None; B.pop(); B.rungs(s*1.47, H0, H1+.1, 24.95, 'x+' if s > 0 else 'x-', .4, .26, .1)
        B.box(.34, .4, .1, s*.42, 20.2, 27.13, .02, 'canvas'); B.cube(.24, .3, .04, s*.42, 20.2, 27.2, 'black')
    for s in S_: B.box(.22, .12, .22, s*.6, H1+.06, 26.7, .02, 'grey')
    # the director: a tall drum rounded off over its front, four hoops, its open ports with their shutters
    z = 24.92; R = 1.3; n = 56; c = lambda k: [(R*k*math.sin(t), z+R*k*math.cos(t)) for t in [2*pi*i/n for i in range(n)]]; B.lathe([(1.22, H1-.02), (1.22, 21.02), (R+.05, 21.06), (R+.05, 21.3), (R, 21.34)], 0, 0, z, 'y', n, 'grey')
    dome = lambda k: [(a, 22.66-.55*max(0, (b-z)/R-.35)**2/.42-(0 if k > .97 else 0), b) for a, b in c(k)]; B.loft([[(a, 21.3, b) for a, b in c(1)], [(a, y-.12, b) for a, y, b in dome(1)], [(a, y-.02, b) for a, y, b in dome(.95)], [(a, y+.03, b) for a, y, b in dome(.8)], [(a, 22.72, b) for a, b in c(.3)]], 'grey', caps=True); hp(B, R+.01, 0, 21.55, z, .025)
    for a, w, h_, y in ((-.42, .5, .78, 21.98), (.42, .5, .78, 21.98), (1.25, .34, .52, 21.95), (-1.25, .34, .52, 21.95)):
        B.push(T(0, y, z) @ RY(a)); B.box(w+.12, h_+.12, .12, 0, 0, R-.02, .03, 'grey'); B.cube(w, h_, .04, 0, 0, R+.045, 'black'); B.box(.05, h_, .32, math.copysign(w/2+.06, a), 0, R+.14, .015, 'canvas'); B.cyl(.09, .2, 0, .12, R+.04, 'z', 12, .02, 'dark'); B.pop()
    for e in (-.42, .42): B.tube([(e+.3, 22.5, z+1.02), (e+.3, 22.68, z+.7), (e+.3, 22.76, z+.2)], .05, 6, 'grey')
    B.box(.62, .1, .5, .35, 22.77, z-.45, .03, 'grey'); B.box(.3, .1, .42, -.45, 22.77, z-.35, .03, 'grey')


# ---- her foremast ------------------------------------------------------------------------------------------------------------------------------------
def foremast(out):
    M = P('Foremast'); M.crease = 28; out.append(M); H, yb = 24.0, 11.2; lg = lambda k, y: Vector(((0, .5, -.5)[k]*1+(0, 1.4, -1.4)[k]*(H-y)/(H-yb), y, (18.55, 17.35, 17.35)[k]+(1.0, -1.55, -1.55)[k]*(H-y)/(H-yb)))
    for k in range(3): M.tube([lg(k, LH-.05), lg(k, 24.4)], .2, 16, 'grey')
    M.rungs(0, 11.2, 23.9, 18.85, 'z+', .42, .34, .3) if False else [M.rod((-.22, y, lg(0, y).z+.34), (.22, y, lg(0, y).z+.34), .018, 5, 'rail') for y in [11.0+.35*i for i in range(37)]]; [M.tube([(e, 10.9, lg(0, 10.9).z+.34), (e, 24.0, lg(0, 24).z+.34)], .03, 6, 'rail') for e in (-.22, .22)]
    def arch(y1, h, i, j, d=.16):
        "the plate between two legs, cut out beneath in an arch"
        a, b = lg(i, y1), lg(j, y1); c, e = lg(i, y1-h), lg(j, y1-h); w = (b-a).normalized().cross(Vector((0, 1, 0)))*d/2; n = 12; o = [a, b]+[e+(c-e)*t+Vector((0, h*.62*math.sin(pi*t)**.7, 0)) for t in [k/n for k in range(n+1)]]
        for s in S_: M.add([tuple(p+w*s) for p in o], [tuple(range(len(o)))[::-s]], 'grey')
        M.add([tuple(p+w*s) for p in o for s in (1, -1)], [(2*k, 2*((k+1) % len(o)), 2*((k+1) % len(o))+1, 2*k+1) for k in range(len(o))], 'grey')
    for i, j in ((0, 1), (1, 2), (2, 0)): arch(24.35, 1.7, i, j); arch(21.25, .75, i, j); arch(17.1, .95, i, j, .2)
    M.prism([(-.95, 16.75), (.95, 16.75), (.42, 19.0), (-.42, 19.0)][::-1] if False else [(.3, 16.75), (.8, 17.3), (.3, 18.95), (-.3, 18.95), (-.8, 17.3), (-.3, 16.75)][::-1], 24.3, 24.46, 'grey'); [port_(M, T(s*.55, 23.7+.45*e, 17.95) @ RY(s*1.1), .1) for s in S_ for e in (0, 1)]
    # the hut half way up, the small box on it, the platform under it
    M.loft([[(s, y, z) for s, z in [(-w, 17.0), (w, 17.0), (w, 18.45), (-w, 18.45)]] for y, w in ((17.05, .78), (19.55, .62))][::-1] if False else [[(x, y, z) for x, z in [(w, 16.95), (-w, 16.95), (-w, 18.4), (w, 18.4)]] for y, w in ((17.05, .8), (19.55, .62))], 'grey', caps=True); M.box(.75, .6, .7, 0, 19.85, 17.8, .04, 'grey')
    for s in S_: port_(M, T(s*.74, 18.75, 17.8) @ RY(s*pi/2), .17)
    port_(M, T(0, 18.75, 16.93) @ RY(pi), .17); o = [(1.0, 16.5), (1.15, 18.6), (.5, 19.75), (-.5, 19.75), (-1.15, 18.6), (-1.0, 16.5)]; slab(M, o[::-1], 17.05, .1, 'grey'); rails(M, [(1.1, 18.65), (.47, 19.68), (-.47, 19.68), (-1.1, 18.65)], 17.05, every=.8)
    # the lattice of its foot
    for i, j in ((0, 1), (1, 2), (2, 0)): a, b = lg(i, 16.2), lg(j, 16.2); c, e = lg(i, 12.2), lg(j, 12.2); M.rod(tuple(a), tuple(e), .07, 7, 'grey'); M.rod(tuple(b), tuple(c), .07, 7, 'grey'); M.beam(tuple(c), tuple(e), .14, .16, 'grey')
    f = [tuple(lg(k, 14.1)) for k in range(3)]; M.add([(x, 14.1, z) for x, y, z in f]+[(x, 14.02, z) for x, y, z in f], [(0, 1, 2), (2, 1, 0)[::1], (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], 'grey')
    # the yards, cocked up and out; the topmast; the loop on its frame
    for s in S_:
        a, b = Vector((s*.3, 24.42, 17.35)), Vector((s*6.3, 26.02, 17.95)); M.tube([a, a+(b-a)*.5, b], .075, 8, 'grey'); M.rod((s*.35, 23.0, 17.35), tuple(a+(b-a)*.3), .04, 6, 'grey')
        for t in (.3, .45, .6, .75, .9): p = a+(b-a)*t; M.rod(tuple(p), (p.x, p.y-.35, p.z), .03, 5, 'grey'); M.lathe([(.07, 0), (.07, .12), (0, .16)], p.x, p.y-.5, p.z, 'y', 8, 'grey')
        p = a+(b-a)*.72; M.rod(tuple(p), (p.x, p.y+.45, p.z), .05, 6, 'grey'); M.rod((p.x-.3, p.y+.45, p.z), (p.x+.3, p.y+.45, p.z), .03, 6, 'grey'); [M.lathe([(.1, -.05), (.1, .08), (0, .12)], p.x+e, p.y+.5, p.z, 'y', 10, 'white') for e in (-.3, .3)]
        M.rod((s*.35, 24.45, 18.5), (0, 26.3, 18.55), .035, 6, 'grey')
    M.tube([(0, 23.6, 16.9), (0, 29.2, 16.9)], .09, 10, 'grey'); M.lathe([(.09, 0), (.09, .06), (0, .14)], 0, 29.2, 16.9, 'y', 10, 'grey'); M.rod((0, 24.4, 18.4), (0, 26.1, 16.95), .04, 6, 'grey'); M.ring(.38, .045, 0, 26.6, 18.55, 'x', 26, 7, 'grey'); M.ring(.38, .045, 0, 26.6, 18.55, 'z', 26, 7, 'grey')


# ---- the intakes' house, the trunk, the funnel ----------------------------------------------------------------------------------------------------------
def grille(p, m, w, h, r=.28):
    "a round-cornered opening in its rolled frame, its wire netting"
    c = [(x, y) for sx, sy, a0 in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3)) for x, y in [(sx*(w/2-r)+r*math.cos(pi/2*(a0+k/4)), sy*(h/2-r)+r*math.sin(pi/2*(a0+k/4))) for k in range(5)]]; p.push(m); p.add([(x, y, .012) for x, y in c], [tuple(range(len(c)))], 'dark'); p.tube([(x, y, .03) for x, y in c], .07, 7, 'grey', closed=True)
    for i in range(1, int(w/.22)): x = -w/2+i*.22; p.rod((x, -h/2+.05, .035), (x, h/2-.05, .035), .009, 3, 'grey')
    for i in range(1, int(h/.22)): y = -h/2+i*.22; p.rod((-w/2+.05, y, .035), (w/2-.05, y, .035), .009, 3, 'grey')
    p.pop()
def uptakes(out):
    A = P('Funnel_Houses'); A.crease = 30; out.append(A); a = [(3.2, 21.0), (4.95, 19.8), (3.75, 14.7), (1.2, 14.0)]; o = both_(a); tp = lambda z: lerp(10.85, 11.6, (z-14.0)/7)
    A.loft([[(x*1.02, LH-.04, z) for x, z in o], [(x, tp(z)-.1, z) for x, z in o], [(x*.97, tp(z), (z-17.4)*.97+17.4) for x, z in o]], 'grey', caps=True)
    w = math.atan2(1.2, 5.1)
    for s in S_:
        grille(A, T(s*4.4, 10.3, 17.25) @ RY(s*(pi/2+w)) @ RX(0), 4.3, 1.25); rails(A, mir(s, [(3.3, 20.8), (4.8, 19.7), (3.65, 14.8)]), 11.35, h=.9) if False else None
        rail_(A, mir(s, [(4.75, 19.5), (4.25, 17.2), (3.7, 14.95)]), 11.25, h=.95, every=1.2)
    # the house under the trunk further aft, its grilles, the plate that fairs it into the trunk; the curved ducts up from the deck before it
    b = both_([(3.0, 7.9), (3.3, 7.4), (3.3, 4.0), (2.8, 3.4)]); walls(A, b, SD-.03, 9.9); A.loft([[(x, 9.9, z) for x, z in b], [(x*.6, 11.0, 6.6+(z-5.6)*.6) for x, z in b]], 'grey', caps=True)
    for s in S_:
        grille(A, T(s*3.32, 8.7, 5.7) @ RY(s*pi/2), 2.9, 1.6); A.tube(bend([(s*2.0, SD-.05, 12.0), (s*2.0, 8.9, 12.0), (s*1.7, 10.4, 9.6)], 1.2, 6), .5, 18, 'grey'); A.door(s*1.2, SD+.06, 3.38, 'z-', .7, 1.6)
# the trunk's sections: the top of it (z, y), the underside (z, y), half its breadth
TR = [((6.5, 17.72), (1.9, 17.38), 2.0), ((6.62, 17.3), (2.2, 16.6), 2.0), ((7.0, 16.63), (2.62, 15.4), 2.0), ((7.87, 15.47), (3.2, 14.2), 2.02), ((9.31, 14.31), (4.2, 12.9), 2.06), ((11.2, 13.45), (6.2, 11.2), 2.1), ((13.07, 12.72), (8.73, 10.0), 2.14), ((14.95, 11.95), (11.6, 9.3), 2.15), ((16.6, 11.1), (13.9, 8.7), 2.15)]
CF = [((6.43, 19.87), (1.84, 18.5)), ((6.5, 17.74), (1.9, 17.4))]; CA = [((1.78, 18.48), (-2.05, 17.42)), ((1.9, 17.4), (-1.95, 16.95))]
def funnel(out):
    A = P('Funnel'); A.crease = 34; out.append(A); N = 64
    def O(f, a, w, e=0.0, m=2.6): (z1, y1), (z0, y0) = f, a; L = math.hypot(z1-z0, y1-y0); g = lambda t, q: math.copysign(abs(t)**(2/q), t); return [((w+e)*g(math.sin(t), 2.3), lerp(y0, y1, .5+g(math.cos(t), m)/2*(1+2*e/L)), lerp(z0, z1, .5+g(math.cos(t), m)/2*(1+2*e/L))) for t in [2*pi*i/N for i in range(N)]]
    R = list(zip(catm([(*p[0], p[2]) for p in TR], 4), catm([(*p[1], 0) for p in TR], 4))); A.loft([O(f[:2], a[:2], f[2]) for f, a in R][::-1], 'grey', caps=False)
    # the upright one abaft it, its foot in a round house with a flared skirt; the arched plate that joins the two
    E = lambda y, e=0.0, dz=0.0: [(1.95*1.0*k[0]+e*k[0], y, .55+(2.22+e)*k[1]+dz) for k in [(math.copysign(abs(math.sin(t))**.87, math.sin(t)), math.copysign(abs(math.cos(t))**.8, math.cos(t))) for t in [2*pi*i/N for i in range(N)]]]
    A.loft([E(10.3), E(15.6), [(x, y, z-.1*(z < .5)) for x, y, z in E(16.6)], O(*CA[1], 2.0)], 'grey', caps=False)
    A.loft([E(SD-.03, .3), E(10.35, .3)], 'grey', caps=True); A.loft([E(10.35, .25), E(11.55, .32), E(11.55, .2), E(10.8, .1)], 'grey', caps=False); A.tube(E(11.55, .27), .05, 6, 'grey', closed=True)
    def pl(w, z0, z1, c, y): return [(a, y, b) for a, b in both_([(w-c, z1), (w, z1-c), (w, z0+c), (w-c, z0)])]
    A.loft([pl(1.95, .6, 4.5, .2, 16.9), pl(1.95, .6, 4.3, .2, 15.1), pl(1.86, .8, 3.9, .25, 14.75), pl(1.5, 1.0, 3.5, .3, 14.35)], 'grey', caps=True)
    # the two black caps, rolled lips, black inside, hooped cages over them
    for (f1, a1), (f0, a0) in (CF, CA):
        A.loft([O(f0, a0, 2.02), O(f1, a1, 2.0)], 'black', caps=False); A.tube(O(f1, a1, 2.0, .02), .075, 8, 'black', closed=True); d = lambda q, k: (q[0], q[1]-k); A.loft([O(f1, a1, 1.95), O(d(f1, .9), d(a1, .9), 1.9)][::-1], 'black', caps=False); q = O(d(f1, .88), d(a1, .88), 1.95); A.add(q, [tuple(range(N)), tuple(range(N))[::-1]], 'black')
        cage(A, lambda u, v: (1.85*u, lerp(a1[1], f1[1], lerp(.03, .97, v))+.04, lerp(a1[0], f1[0], lerp(.03, .97, v))), 5, 2, .42, 'black')
    hoop = lambda f, a, e, r, m='grey', mm=2.6: A.tube(O(f, a, 2.0, e, mm), r, 7, m, closed=True)
    hoop((6.5, 17.72), (-1.95, 16.93), .03, .05); hoop((6.7, 17.2), (-2.0, 16.35), .2, .045); [A.rod((s*(2.0), y, z), (s*2.2, y, z), .03, 5, 'grey') for s in S_ for z, y in ((5.2, 17.05), (2.9, 16.8), (.4, 16.6))]; hoop((6.5, 18.7), (1.8, 18.05), .05, .035, 'black') if False else None
    # the walk at the trunk's shoulder, its rungs; the three steam pipes up each side, the two up the after one
    B = P('Funnel_Gear'); out.append(B); slab(B, [(-.9, 6.7), (.9, 6.7), (.9, 7.7), (-.9, 7.7)][::-1], 16.3, .08, 'grey', .03); rails(B, [(-.85, 6.9), (-.85, 7.65), (.85, 7.65), (.85, 6.9)], 16.3, every=.8)
    for s in S_:
        for q in ([(5.5, 16.75), (5.6, 15.7), (6.4, 14.35), (8.1, 13.25), (10.5, 12.2), (13.6, 10.9)], [(4.8, 16.75), (4.95, 15.3), (6.0, 13.75), (8.1, 12.6), (10.8, 11.5), (13.2, 10.5)], [(4.1, 16.75), (4.3, 14.9), (5.5, 13.1), (8.1, 11.85), (11.0, 10.8), (12.9, 10.1)]): B.tube([(s*(2.1+.05*(z > 7)), y, z) for z, y in catm(q, 5)], .09, 9, 'grey'); B.lathe([(.11, 0), (.11, .2), (.07, .2), (0, .1)], s*2.1, 16.75, q[0][0], 'y', 10, 'dark')
        for z, y0, y1 in ((.9, 11.6, 16.0), (-.75, 11.6, 16.3)): x = s*(2.0 if z > 0 else 1.9); B.tube([(x, y0, z), (x, y1, z)], .075, 8, 'grey'); B.lathe([(.1, 0), (.1, .15), (0, .1)], x, y1, z, 'y', 10, 'dark')
        B.door(s*2.24, SD+.06, .6, 'x+' if s > 0 else 'x-', .7, 1.6)


# ---- the directors on their posts, the lamps, the light guns' platforms -------------------------------------------------------------------------------------
def hdir(p, x, y, z, r, s, arms):
    "a high-angle director: a round house on its flared seat, its roof in two halves with pale hatches folded back, the ends of its rangefinder"
    drum(p, x, z, [(r*.55, y-.95), (r*.96, y-.9), (r, y-.84), (r, y-.02), (r+.05, y), (r+.05, y+.1), (r*.93, y+.12), (r*.93, y+1.0), (r*.9, y+1.06), (0, y+1.1)], 48)
    with p.at(T(x, y, z) @ RY(s*pi/2)):
        R = r*.93; p.cube(.62, .62, .08, 0, .7, R-.02, 'black'); p.cube(.34, .5, .06, R*.66, .66, R*.72, 'black')
        for e in (-.52, .52): p.push(T(e*r, 1.1, -.05) @ RZ(-e*.5)); p.box(.42*r, .05, 1.15*r, 0, .02, 0, .015, 'white'); p.pop()
        p.tube(bend([(0, 1.08, 0), (0, 1.5, 0), (.5, 1.6, -.1), (.95, 1.3, -.2), (.95, .2, -.2)], .2, 4), .035, 6, 'rail') if arms else None
        if arms:
            for e in S_:
                with p.at(RY(0 if e > 0 else pi)): p.lathe([(.36, R-.12), (.36, R+.1), (.28, R+.14), (.28, R+.85), (.31, R+.87), (.31, R+1.15), (.26, R+1.18), (0, R+1.18)], 0, .58, 0, 'x', 24, 'grey'); p.cube(.2, .24, .05, R+1.0, .58, .3*e, 'black')
                p.push(T(e*R*.72, .55, R*.62)); p.box(.3, .8, .08, 0, 0, .04, .02, 'white'); p.pop()
        else: p.box(.5, .4, .4, 0, .75, R*.8, .04, 'canvas'); p.box(.08, .5, .5, -.45, 1.0, R*.8, .02, 'canvas')
def platforms(out):
    A = P('Platforms'); A.crease = 30; out.append(A)
    for s in S_:
        x, z = s*HF[0], HF[1]; A.lathe([(.62, SD), (.55, 9.4)], x, 0, z, 'y', 28, 'grey'); hdir(A, x, 10.25, z, 1.25, s, False); slab(A, mir(s, [(5.9, 23.3), (7.0, 23.5), (7.0, 20.7), (5.9, 20.5)]), 9.62, .14, 'grey')
        x, z = s*HA[0], HA[1]; A.lathe([(1.0, SD), (.78, 10.3)], x, 0, z, 'y', 32, 'grey'); hdir(A, x, 11.2, z, 1.22, s, True); slab(A, mir(s, [(4.6, 17.0), (7.1, 16.8), (7.1, 14.5), (4.6, 14.3)]), 9.58, .12, 'grey'); rails(A, mir(s, [(5.9, 16.95), (7.05, 16.75), (7.05, 14.55), (5.9, 14.4)]), 9.58, every=1.2)
        # a great lamp in its tub of canvas on a lattice of four splayed legs, arched at its waist
        x, z = s*LAMPS[0][1], LAMPS[0][3]; y = 11.75; tubc(A, x, y, z, 1.52, 1.05); 
        for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            t, m, f = Vector((x+a*.55, y-.05, z+b*.55)), Vector((x+a*.82, 9.5, z+b*.82)), Vector((x+a*1.35, SD, z+b*1.35)); A.beam(tuple(t), tuple(m), .15, .15, 'grey'); A.beam(tuple(m), tuple(f), .17, .17, 'grey'); A.box(.42, .08, .42, *(f+Vector((0, .04, 0))), .02, 'grey')
        for a, b, c, d in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)):
            p = lambda u, v, y_, k: (x+u*k, y_, z+v*k); A.tube([p(a, b, 8.9, 1.0), p(lerp(a, c, .25), lerp(b, d, .25), 9.42, .85), p(lerp(a, c, .75), lerp(b, d, .75), 9.42, .85), p(c, d, 8.9, 1.0)], .09, 7, 'grey'); A.rod(p(a, b, 11.6, .57), p(c, d, 9.5, .82), .03, 5, 'grey'); A.rod(p(c, d, 11.6, .57), p(a, b, 9.5, .82), .03, 5, 'grey')
        # the light guns' two flat platforms, each half a round on a thick post; the sight on its stalk between
        gx, gz = G1[0], G1[2]; o = [(2.0, gz+2.35), (gx, gz+2.1)]+[(gx+2.05*math.sin(t), gz+2.05*math.cos(t)) for t in [lerp(.25, pi-.25, i/14) for i in range(15)]]+[(gx, gz-2.1), (1.9, gz-2.9)]; o = mir(s, o); slab(A, o, GY, .14, 'grey'); scr_(A, o, GY-.14, GY+.5); rail_(A, o, GY+.5, h=.5, every=1.3); A.lathe([(.52, SD), (.46, GY-.1)], s*4.5, 0, 1.5, 'y', 28, 'grey')
        gx, gz = G2[0], G2[2]; o = [(1.0, gz+2.5), (2.4, gz+2.45)]+[(gx+2.3*math.sin(t), gz+2.3*math.cos(t)) for t in [lerp(.1, pi-.1, i/16) for i in range(17)]]+[(1.0, gz-2.5)]; o = mir(s, o); slab(A, o, GY, .14, 'grey'); scr_(A, o, GY-.14, GY+.5); rail_(A, o[:12] if s > 0 else o[8:], GY+.5, h=.5, every=1.3)
        x, z = s*3.98, -2.3; A.lathe([(.42, SD), (.38, 10.2)], x, 0, z, 'y', 24, 'grey'); hooded(A, x, 10.15, 11.35, 12.5, z, .92, s*1.57); A.box(.7, .6, .55, s*2.5, GY+.31, -1.6, .03, 'grey')
        A.box(.55, 1.3, .9, s*2.9, SD+.66, 10.0, .03, 'grey'); A.lathe([(.32, 0), (.32, .6), (.26, .68), (0, .7)], s*7.2, SD, 11.9, 'y', 18, 'grey')
        A.box(3.1, .22, 1.9, s*7.9, SD+.1, .55, .04, 'grey'); [A.beam((s*7.9+e, SD+.22, .0), (s*7.9+e, SD+.22, 1.1), .1, .1, 'wood') for e in (-.9, .9)]; mush(A, s*3.6, SD, -11.6); mush(A, s*6.6, SD, 25.7)
    # the eight-sided house under the after pair, its grilles, the third lamp on posts over it
    o = both_([(2.2, -2.9), (4.1, -3.5), (4.6, -5.0), (4.55, -7.4), (3.3, -9.3), (1.5, -9.9)]); walls(A, o, SD-.03, 9.6); cap_(A, o, 9.62, 'grey'); A.loft([[(x, 9.6, z) for x, z in both_([(1.0, -3.6), (2.2, -4.4), (2.2, -7.6), (1.0, -8.3)])], [(x, GY-.1, z) for x, z in both_([(1.0, -3.6), (2.2, -4.4), (2.2, -7.6), (1.0, -8.3)])]], 'grey', caps=True)
    w = math.atan2(1.25, 1.9)
    for s in S_: A.door(s*4.6, SD+.06, -5.9, 'x+' if s > 0 else 'x-', .72, 1.65); grille(A, T(s*3.95, 8.45, -8.35) @ RY(s*(pi/2+w)), 1.75, 1.6, .22)
    tubc(A, 0, 11.9, -6.0, 1.48, 1.0); [A.beam((a*1.1, GY, -6.0+b*1.1), (a*.6, 11.85, -6.0+b*.6), .13, .13, 'grey') for a in S_ for b in S_]; A.prism(both_([(1.05, -3.4), (1.05, -8.4)]), GY-.12, GY, 'grey')
def tubc(p, x, y, z, r, h):
    "a lamp's round stand, a screen of canvas laced round its rail"
    c = [(x+r*math.sin(t), z+r*math.cos(t)) for t in [2*pi*i/40 for i in range(40)]]; p.prism(c, y-.1, y, 'grey'); p.wall(c, y, y+h, .04, 'canvas', closed=True); [p.tube([(a, v, b) for a, b in c], .045, 6, 'wood' if v > y+.5 else 'grey', closed=True) for v in (y, y+h)]; [p.rod((a*1+0, y, b), (a, y+h, b), .03, 5, 'canvas') for a, b in [(x+(r+.03)*math.sin(t), z+(r+.03)*math.cos(t)) for t in [2*pi*i/12 for i in range(12)]]]
    p.lathe([(.55, 0), (.55, .2), (.48, .24), (.48, .7), (0, .7)], x, y, z, 'y', 28, 'grey')


# ---- the after house ------------------------------------------------------------------------------------------------------------------------------------------
def after_house(out):
    A = P('After_Director'); A.crease = 30; out.append(A); D, U_ = 11.25, 13.05
    o = both_([(1.65, -13.95), (1.7, -19.6), (1.5, -21.6), (.9, -22.3)]); walls(A, o, SD-.03, D); cap_(A, o, D, 'grey'); A.tube([(x, D-.03, z) for x, z in o], .05, 6, 'grey', closed=True); q = both_([(1.45, -14.0), (1.45, -18.2), (1.1, -18.9)]); walls(A, q, D-.05, U_); cap_(A, q, U_, 'grey')
    for s in S_:
        for i in range(5): A.box(.06, .46, .58, s*1.46, 12.25, -14.55-.72*i, .02, 'grey'); A.cube(.03, .36, .46, s*1.495, 12.25, -14.55-.72*i, 'glass')
        rails(A, mir(s, [(1.62, -18.3), (1.62, -19.6), (1.42, -21.5), (.85, -22.2), (.05, -22.25)]), D); rails(A, mir(s, [(1.4, -16.4), (1.4, -14.05), (.1, -14.05)]), U_, every=1.1)
        A.door(s*1.68, SD+.06, -15.4, 'x+' if s > 0 else 'x-', .7, 1.6); grille(A, T(s*1.63, 9.4, -20.6) @ RY(s*(pi/2+.1)), 1.7, 2.0, .25); eye(A, s*1.7, 9.6, -17.4, s*pi/2, .16)
        A.stairs((s*2.3, SD, -13.0), (s*1.9, D-1.6, -15.0), .5) if False else None
    for i in range(3): A.box(.46, .46, .06, lerp(-.8, .8, i/2), 12.25, -13.99, .02, 'grey'); A.cube(.36, .36, .03, lerp(-.8, .8, i/2), 12.25, -13.955, 'glass')
    # its director: a plain drum with a round hood aft; the small sight abaft that; the glasses before it
    z = -17.6; n = 48; R = 1.12; c = lambda k: [(R*k*math.sin(t), z+R*k*math.cos(t)) for t in [2*pi*i/n for i in range(n)]]; top = lambda b: 14.5-.5*max(0, (z-b)/R-.1)**2; A.loft([[(a, D, b) for a, b in c(1.04)], [(a, 12.95, b) for a, b in c(1.04)], [(a, 13.0, b) for a, b in c(1.12)], [(a, 13.14, b) for a, b in c(1.12)], [(a, 13.16, b) for a, b in c(1)], [(a, top(b)-.08, b) for a, b in c(1)], [(a, top(b), b) for a, b in c(.93)], [(a, 14.56, b) for a, b in c(.3)]], 'grey', caps=True)
    for a in (pi, pi-.85, pi+.85): A.push(T(0, 13.75, z) @ RY(a)); A.box(.42, .5, .1, 0, 0, R, .02, 'grey'); A.cube(.32, .38, .04, 0, 0, R+.05, 'black'); A.pop()
    hooded(A, 0, D+.02, D+.9, 13.1, -20.45, .72, pi); scope(A, .0, U_, -15.3, 0); A.tube([(.9, D, -21.3), (1.1, 13.6, -21.6)], .03, 6, 'rail')


# ---- her boats --------------------------------------------------------------------------------------------------------------------------------------------------
def launch_(p, x, y, z, L, B, deck=True):
    "a launch in its chocks. deck: her motor launch, grey over red, planked over, a small wheelhouse amidships, her well under a roll of canvas; else a dark open one"
    n = 24; half = lambda t: B/2*(1-max(0, t)**2.4*.97)*(1-.2*max(0, -t)**2); sh = lambda t: (1.35 if deck else 1.15)*(1+.32*max(0, t)**1.6); TT_ = [-1+2*i/n for i in range(n+1)]
    R = [[(max(.03, half(t)*k), lerp(.5*max(0, t)**4, sh(t), h), t*L/2-.05*L*(1-h)*max(0, t)) for k, h in ((.1, 0), (.62, .16), (.86, .38), (.95, .6), (1, 1))] for t in TT_]
    with p.at(T(x, y, z)):
        for s in S_:
            lo_, hi = ('red', 'grey') if deck else ('dark', 'dark'); grid(p, [[(s*a, b, c) for a, b, c in r[:3]] for r in R], lo_, flip=s > 0); grid(p, [[(s*a, b, c) for a, b, c in r[2:]] for r in R], hi, flip=s > 0); p.tube([(s*r[-1][0], r[-1][1], r[-1][2]) for r in R], .05, 6, 'wood' if deck else 'grey')
        p.prism([(R[0][4][0], -L/2), (-R[0][4][0], -L/2), (-R[0][4][0], -L/2+.05), (R[0][4][0], -L/2+.05)][::-1], .1, sh(-1), 'grey' if deck else 'dark'); d = .04 if deck else .42
        grid(p, [[(-r[-1][0]*.97, r[-1][1]-d, r[-1][2]), (r[-1][0]*.97, r[-1][1]-d, r[-1][2])] for r in R], 'wood', flip=False)
        if deck:
            zc = .1; p.box(B*.5, .5, 2.0, 0, 1.6, 1.3, .05, 'grey'); p.loft([[(a, 1.35, b) for a, b in ((-.62, zc-.5), (.62, zc-.5), (.62, zc+.6), (-.62, zc+.6))], [(a*.85, 2.35, b) for a, b in ((-.62, zc-.5), (.62, zc-.5), (.62, zc+.35), (-.62, zc+.35))]][::-1], 'grey', caps=True); [p.cube(.34, .32, .04, e, 2.06, zc+.47, 'glass') for e in (-.24, .24)]; [p.cube(.04, .32, .55, s*.58, 2.06, zc, 'glass') for s in S_]; p.rod((0, 2.3, zc), (0, 4.1, zc-.1), .04, 6, 'grey')
            m = 12; C = lambda k, e=1.0: [(B*.42*e*math.cos(a), 1.3+.85*e*math.sin(a)**.7, k) for a in [pi*i/m for i in range(m+1)]]; K = [C(-L*.44, .75), C(-L*.43, .93)]+[C(lerp(-L*.41, zc-1.1, i/8), 1-.03*(i % 2)) for i in range(9)]+[C(zc-1.0, .9), C(zc-.95, .7)]; p.loft(K, 'canvas', caps=True); buoy(p, B*.36, 1.65, -L*.46, pi)
        else: [p.box(B*.9 if abs(t) < .5 else B*.7, .06, .3, 0, .98, t*L/2, .02, 'wood') for t in (-.7, -.45, -.2, .05, .3, .55)]; [p.cyl(.16, .7, s*(B/2+.1), .85, e, 'z', 12, .05, 'canvas') for s in S_ for e in (-2.6, .2, 3.0)]
def boats(out):
    A = P('Boats'); out.append(A)
    for s in S_:
        x = s*4.55; launch_(A, x, SD+.5, -15.4, 11.6, 2.5, False); launch_(A, s*4.35, SD+2.15, -15.5, 11.0, 2.6)
        for z in (-11.8, -15.3, -18.9): [A.beam((x+e*1.45, SD, z), (x+e*1.12, SD+2.9, z), .1, .34, 'grey') for e in S_]; A.beam((x-1.3, SD+.28, z), (x+1.3, SD+.28, z), .14, .5, 'grey'); A.beam((x-1.15, SD+2.05, z), (x+1.15, SD+2.05, z), .16, .3, 'grey')
        x = s*7.6; open_boat(A, x, SD+.55, -15.3, 8.6, 2.1, .85, 0); [A.beam((x-.8, SD+.28, -15.3+e), (x+.8, SD+.28, -15.3+e), .14, .55, 'grey') for e in (-2.4, 2.4)]
        # by her bridge: a cutter and a dinghy, each between its pair of round davits
        x = s*8.25; open_boat(A, x, SD+.85, 30.6, 9.0, 2.2, .9, 0); [A.beam((x-.8, SD+.4, 30.6+e), (x+.8, SD+.4, 30.6+e), .14, .9, 'grey') for e in (-2.6, 2.6)]; x = s*8.3; open_boat(A, x, SD+.3, 16.1, 6.2, 1.7, .68, 0, mat='white'); [A.beam((x-.6, SD+.15, 16.1+e), (x+.6, SD+.15, 16.1+e), .12, .3, 'grey') for e in (-1.7, 1.7)]
        for z, t in ((34.6, .5), (26.2, -.5), (20.5, .55), (12.4, -.55)):
            q = [(s*9.35, 5.9, z), (s*9.5, 9.6, z), (s*9.35, 10.55, z-t*.9), (s*8.9, 10.85, z-t*2.2), (s*8.6, 10.6, z-t*3.4)]; A.tube(catm(q, 5), .13, 10, 'grey'); A.lathe([(.2, 5.6), (.24, 5.9), (.2, 6.3)], s*9.35, 0, z, 'y', 12, 'grey'); A.rod((s*8.6, 10.55, z-t*3.4), (s*8.5, 8.3, z-t*3.5), .02, 5, 'rail'); A.lathe([(.12, -.3), (.12, 0), (0, .02)], s*8.6, 10.55, z-t*3.4, 'y', 10, 'grey')


# ---- the deck for her aeroplanes ------------------------------------------------------------------------------------------------------------------------------
TT3 = [(0, -28.6), (5.1, -24.9), (-5.1, -24.9), (4.9, -34.2), (-4.9, -34.2)]
def aircraft_deck(out):
    A = P('Aircraft_Deck'); A.crease = 32; out.append(A); y = SD
    def tr(a, b):
        d = Vector((b[0]-a[0], b[1]-a[1])); L = d.length; d.normalize()
        for e in ((-d.y*.62, d.x*.62), (d.y*.62, -d.x*.62)):
            A.beam((a[0]+e[0], y+.22, a[1]+e[1]), (b[0]+e[0], y+.22, b[1]+e[1]), .1, .1, 'rail'); [A.box(.16, .18, .16, lerp(a[0], b[0], t)+e[0], y+.09, lerp(a[1], b[1], t)+e[1], .02, 'grey') for t in [(k+.5)/max(1, int(L/1.1)) for k in range(max(1, int(L/1.1)))]]
    for x, z in TT3: A.lathe([(1.35, 0), (1.35, .14), (1.28, .18), (0, .18)], x, y, z, 'y', 8, 'grey')
    for s in S_:
        for i, j in ((0, 1), (0, 3), (1, 3)): a, b = [Vector((s*abs(TT3[k][0]), TT3[k][1])) for k in (i, j)]; u = (b-a).normalized(); tr(tuple(a+u*1.35), tuple(b-u*1.35))
        tr((s*4.9, -35.6), (s*4.4, -42.6)); tr((s*1.9, -33.0), (s*2.7, -43.6)); tr((s*6.2, -24.4), (s*7.1, -24.1))
        rails(A, mir(s, [(8.9, -38.2), (9.3, -35.2)]), y, every=1.5)
        A.box(1.35, 1.0, 1.9, s*3.2, y+.5, -24.2, .08, 'grey'); [A.cube(.03, .55, 1.4, s*3.2+e*.69, y+.55, -24.2, 'glass') for e in S_]; A.box(1.5, .7, 2.2, s*7.0, y+.35, -31.0, .1, 'grey'); [A.cube(.03, .3, 1.6, s*7.0+e*.76, y+.4, -31.0, 'glass') for e in S_]
        A.box(1.0, .8, 1.5, s*3.9, y+.4, -45.4, .04, 'grey')
        for x, z in ((5.6, -22.6), (2.7, -23.0), (5.6, -44.6), (4.9, -45.6)): mush(A, s*x, y, z)


# ---- her mainmast and its crane ----------------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    M = P('Mainmast'); M.crease = 30; out.append(M); Z = -13.45; leg = lambda y: lerp(-10.5, -12.75, (y-SD)/(21-SD))
    M.tube([(0, SD-.05, Z), (0, 17.0, Z)], .3, 20, 'grey'); M.tube([(0, 17.0, Z), (0, 23.1, Z)], .29, 20, 'grey'); M.tube([(0, SD-.05, leg(SD)), (0, 16.6, leg(16.6))], .3, 20, 'grey'); M.tube([(0, 16.6, leg(16.6)), (0, 21.0, leg(21))], .3, 20, 'grey'); M.loft([[(x, 20.2, z) for x, z in both_([(.32, -12.3), (.32, -13.5)])], [(x, 23.0, z) for x, z in both_([(.34, -12.95), (.34, -13.7)])]], 'grey', caps=True); M.box(.95, .1, .95, 0, 23.1, -13.4, .02, 'grey')
    M.rungs(0, 13.4, 21.0, Z-.3, 'z-', .4, .36, .14)
    # the ring where the crane turns, its stay forward to the leg
    M.lathe([(.5, 14.9), (1.05, 15.2), (1.1, 15.24), (1.1, 15.4), (0, 15.42)], 0, 0, Z, 'y', 28, 'grey'); M.beam((0, 15.1, Z+.3), (0, 15.1, leg(15.1)-.2), .5, .12, 'grey'); hp(M, 1.15, 0, 15.75, Z, .035)
    # the top: a round stage with its rails, yards out before and behind, the topmast
    drum(M, 0, -13.3, [(1.15, 20.95), (1.15, 21.03), (0, 21.04)], 32); [hp(M, 1.15, 0, y, -13.3, .04) for y in (21.45, 21.9)]; [M.rod((1.15*math.sin(t), 21.0, -13.3+1.15*math.cos(t)), (1.15*math.sin(t), 21.9, -13.3+1.15*math.cos(t)), .025, 5, 'grey') for t in [2*pi*i/8 for i in range(8)]]
    for a in S_:
        for s in S_: M.tube([(0, 21.0, -13.3), (s*1.6, 21.05, -13.35+a*2.55)], .055, 7, 'grey'); M.rod((0, 19.9, -13.4), (s*1.0, 21.0, -13.35+a*1.6), .035, 6, 'grey')
        M.rod((-1.75, 21.05, -13.35+a*2.55), (1.75, 21.05, -13.35+a*2.55), .04, 6, 'grey')
    pole(M, (0, 20.6, -13.05), (0, 37.3, -13.2), lambda y: lerp(.2, .08, (y-20.6)/16.7)); M.lathe([(.12, 0), (.12, .1), (0, .22)], 0, 37.25, -13.2, 'y', 12, 'grey')
    for s in S_: M.tube([(0, 31.5, -13.1), (s*3.13, 31.8, -13.0)], .055, 7, 'grey'); M.rod((0, 30.7, -13.1), (s*1.1, 31.6, -13.05), .03, 5, 'grey'); M.lathe([(.09, 0), (.09, .2), (0, .25)], s*.45, 22.5, -12.85, 'y', 10, 'white')
    for i in range(5): M.box(.12, .32, .2, .33, 18.0+.55*i, -12.95, .02, 'dark')
    # the jib: forked at the post, then one boxed girder pierced all along, up to its head
    a, k, e = Vector((0, 15.55, Z-.9)), Vector((0, 16.45, -18.4)), Vector((0, 18.9, -34.0)); u = (e-k).normalized(); up = Vector((0, -u.z, u.y)); up = up if up.y > 0 else -up; sec = lambda p, w, h: [tuple(p+Vector((x*w, 0, 0))+up*(y*h)) for x, y in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
    M.loft([sec(k-u*.9, .42, .3), sec(k+u*.8, .36, .33), sec(e, .24, .24)], 'grey', caps=True)
    for s in S_: q = [Vector((s*.95, 15.5, Z-.2)), Vector((s*.9, 15.75, Z-2.4)), Vector((s*.3, 16.35, -18.0))]; [M.beam(tuple(b), tuple(c), .2, .5, 'grey') for b, c in zip(q, q[1:])]
    n = 19
    for i in range(n):
        p = k+(e-k)*((i+.7)/n); w = lerp(.37, .25, (i+.7)/n); h = lerp(.33, .24, (i+.7)/n); [M.lathe([(.1, 0), (0, .004)], 0, 0, 0, 'z', 12, 'dark') for _ in ()]
        for s in S_: M.push(T(s*(w+.006), p.y, p.z) @ RY(s*pi/2)); M.add([(.1*math.cos(t), .1*math.sin(t), 0) for t in [2*pi*j/12 for j in range(12)]], [tuple(range(12))], 'dark'); M.pop()
    for z_, t in ((-24.35, .382), (-33.0, .936)): p = k+(e-k)*t; fin(M, [(0, p.y-.15, p.z-.45), (0, p.y-.15, p.z+.45), (0, p.y-1.0, p.z)], th=.1); M.rod((0, p.y-.95, p.z), (0, p.y-1.3, p.z), .035, 5, 'grey'); hook(M, 0, p.y-1.4, p.z, .9)
    b = Vector((0, 18.6, -21.95)); M.lathe([(.28, -.1), (.28, .1), (0, .1)], 0, b.y, b.z, 'x', 18, 'grey'); [M.rod(tuple(b), q, .02, 5, 'rail') for q in ((0, 22.4, -13.8), tuple(e+up*.3), tuple(k+(e-k)*.42+up*.3), tuple(k+(e-k)*.06+up*.3))]
    M.tube([(.85, SD, -12.6), (.85, 14.9, -12.6)], .09, 8, 'grey') if False else None


def rigging(out):
    w = P('Rigging'); out.append(w); ln = lambda a, b, g=.3, n=10: w.tube([(lerp(a[0], b[0], t), lerp(a[1], b[1], t)-4*g*t*(1-t), lerp(a[2], b[2], t)) for t in [i/n for i in range(n+1)]], .012, 4, 'rail')
    for s in S_:
        ln((s*6.25, 26.0, 17.95), (s*3.1, 31.8, -13.0), .4); ln((s*.9, 14.72, 42.95), (s*6.25, 26.0, 17.95), .4); ln((s*3.1, 31.8, -13.0), (s*.9, 18.33, -50.0), .7); ln((s*.9, 18.33, -50.0), (s*.4, MD(0, -99)+2.6, -99.6), .8); ln((s*.9, 14.72, 42.95), (s*.3, MD(0, 99)+1.6, 99.2), .7, 14)
        [ln((s*(.3+6.0*t), 24.42+1.6*t-.5, 17.35+.6*t), (s*(2.3+1.5*t), D1+1.0, 20.4-.9*t), .04, 4) for t in (.3, .45, .6, .75, .9)]; ln((s*1.65, 21.05, -10.8), (s*.1, 30.6, -13.1), .02, 3); ln((s*1.65, 21.05, -15.9), (s*.1, 30.6, -13.1), .02, 3); ln((s*.2, 33.5, -13.1), (s*2.2, 10.6, 7.5), .3) if False else None
    ln((0, 29.1, 16.9), (0, 37.0, -13.2), .5); ln((0, 24.4, 16.8), (0, 31.5, -13.1), .5); ln((0, 24.0, 16.7), (0, 18.4, -2.0), .2) if False else None
