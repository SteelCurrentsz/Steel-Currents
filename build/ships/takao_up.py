"""Steel Currents: Naval Battles. Takao's upperworks, traced off the owner's five pictures of her (2 Jan 2027): a camera was solved for each of the five together off where her masts, guns,
ends and waterline stand, and every place and height below was read through them. Plain plate all through: the great tower with its raked flat face drawn in to a neck under the windows, the
fins of the wind baffle, the hooded look-outs at its shoulders, the open bridge inside its faceted bulwark, the glazed bay under a winged roof, the plain director drum and the sloped tower of
the rangefinder; the boxed pylon of her foremast; the fore funnel swept up out of two uptakes under two humped cages, the upright one abaft it; the flat railed platforms of her 25 mm; her
after director on its skirted tower; the boats' well, the deck for her aeroplanes with its crossed rails; her mainmast and its crane. z from her middle, y from her waterline."""
from doria_up import *
from doria_up import scr_, rail_
from fine import bend, open_boat, motor_boat, davit, fall, hook, grid, web, radar13, horns
from usn_cruiser import yard_on, pole

MD = None                                                                                     # her deck, lent by takao.py
S_ = (1, -1)
SD, D1, D2, D3, D4, RF, HT = 6.42, 12.4, 14.48, 16.9, 18.05, 20.02, 20.95                      # shelter deck; the decks round her tower; the open bridge, its bulwark's head, the roof, the house's top
TUB, FP, AP, LH, CU = (5.95, 11.5, 29.25), (3.95, 9.6, 9.75), (4.95, 9.7, -5.2), 7.72, (3.95, 9.15, -12.85)     # her light guns' places
LZ, CZ = -12.85, -24.7
LAMPS = [('sl_jpn110', s*x, y, z, s) for x, y, z in ((7.55, 9.75, 2.15), (3.35, 11.3, -8.9)) for s in S_]
def mir(s, q): return [(s*x, z) for x, z in q][::s]
def slab(p, q, y, t=.12, mat='deck', lip=.045): p.prism(q, y-t, y-.03, 'grey'); cap_(p, q, y, mat); p.tube([(x, y-t/2, z) for x, z in q], lip, 6, 'grey', closed=True)
def rails(p, q, y, **k): rail_(p, q, y, **{'h': .95, 'every': 1.25, **k})
def block(p, q, y0, y1, mat='deck'): walls(p, q, y0, y1-.03); cap_(p, q, y1, mat); p.tube([(x, y1-.03, z) for x, z in q], .035, 6, 'grey', closed=True)
def ngon(x, z, r, n=8, a0=.5): return [(x+r*math.sin(2*pi*(i+a0)/n), z+r*math.cos(2*pi*(i+a0)/n)) for i in range(n)]
def scope(p, x, y, z, a=0.0):
    "a pair of glasses on its post"
    p.lathe([(.17, 0), (.17, .05), (.11, .1), (.11, 1.3), (.15, 1.34), (.15, 1.42), (0, 1.44)], x, y, z, 'y', 14, 'grey'); p.push(T(x, y+1.52, z) @ RY(a)); p.box(.4, .17, .36, 0, 0, 0, .05, 'grey'); [p.cyl(.06, .06, e, 0, .2, 'z', 10, .01, 'dark') for e in (-.11, .11)]; p.pop()
def port_(p, m, r=.15): p.push(m); p.port(0, 0, 0, 'z+', r); p.pop()


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------------
# the tower's port side: at each height the edge of its flat face, then points round the flank to where it runs fore and aft
ROWS = [(3.8, [(3.15, 34.15), (4.6, 32.5), (5.4, 31.35), (6.3, 30.0), (6.42, 28.6), (6.42, 26.2)]), (5.9, [(3.68, 33.45), (4.72, 32.15), (5.45, 31.05), (6.18, 29.85), (6.34, 28.5), (6.34, 26.2)]),
        (7.9, [(4.02, 32.8), (4.72, 31.95), (5.4, 30.85), (5.98, 29.65), (6.15, 28.4), (6.15, 26.2)]), (9.4, [(3.86, 32.42), (4.42, 31.74), (5.06, 30.76), (5.6, 29.55), (5.78, 28.3), (5.8, 26.2)]),
        (10.6, [(3.4, 32.12), (3.95, 31.5), (4.55, 30.6), (5.0, 29.5), (5.25, 28.2), (5.3, 26.2)]), (11.6, [(2.55, 31.88), (3.15, 31.32), (3.85, 30.4), (4.3, 29.3), (4.6, 28.0), (4.7, 26.2)]),
        (12.5, [(1.72, 31.64), (2.45, 31.02), (3.2, 30.05), (3.62, 29.0), (3.82, 27.7), (3.85, 26.2)]), (13.3, [(1.5, 31.46), (2.28, 30.72), (3.05, 29.75), (3.42, 28.7), (3.52, 27.5), (3.52, 26.2)]),
        (14.3, [(1.5, 31.34), (2.3, 30.5), (3.08, 29.5), (3.38, 28.4), (3.46, 27.4), (3.5, 26.2)]), (15.72, [(1.5, 31.26), (2.36, 30.32), (3.2, 29.28), (3.38, 28.2), (3.46, 27.3), (3.5, 26.2)])]
def flank(y):
    j = max(0, min(len(ROWS)-2, next((i for i in range(len(ROWS)-1) if y <= ROWS[i+1][0]), 99))); (a, p), (b, q) = ROWS[j], ROWS[j+1]; k = (y-a)/(b-a); return [(lerp(u[0], v[0], k), lerp(u[1], v[1], k)) for u, v in zip(p, q)]
def fine_(q): return [q[0]]+catm(q, 4)[1:]
def on(p, s, y, i, r=.16):
    "a scuttle on the flank, i along its points"
    q = flank(y); k = int(i); a, b = q[k], q[min(k+1, len(q)-1)]; x, z = lerp(a[0], b[0], i-k), lerp(a[1], b[1], i-k); w = math.atan2(a[1]-b[1], b[0]-a[0]); u, d = flank(y+.2), flank(y-.2); f = lambda q: lerp(q[k][0], q[min(k+1, len(q)-1)][0], i-k)
    p.push(T(s*x, y, z) @ RY(s*w) @ RX(-math.atan2(f(u)-f(d), .4)*(-1 if f(u) > f(d) else -1))); p.port(0, 0, .02, 'z+', r); p.pop()
def tower(out):
    B = P('Bridge'); B.crease = 26; out.append(B); ys = []
    for (a, _), (b, _) in zip(ROWS, ROWS[1:]): ys += [lerp(a, b, k/3) for k in range(3)]
    ys.append(ROWS[-1][0]); cols = [[f(y)[j] for y in ys] for f in (flank,) for j in range(6)]
    R = catm([(y, 0) for y in ys], 1)
    for s in S_: grid(B, [[(s*x, y, z) for x, z in fine_(flank(y))] for y in ys], 'grey', flip=s < 0)
    K = P('Bridge_Face'); out.append(K); grid(K, [[(x, y, flank(y)[0][1]) for x in (-flank(y)[0][0], flank(y)[0][0])] for y in ys], 'grey', flip=False)        # a piece of its own, so its edge stays hard
    # the house that carries on abaft it: its decks, the bulkhead at its end
    q = lambda x, z0, z1: both_([(x, z0), (x, z1)])
    for y0, y1, x0, x1, z0, z1 in ((SD-.05, 11.5, 5.9, 5.5, 28.2, 24.3), (SD-.05, D1, 5.9, 5.48, 24.3, 16.95)):
        B.loft([[(x, y0, z) for x, z in q(x0, z0, z1)], [(x, y1-.03, z) for x, z in q(x1, z0, z1)]], 'grey', caps=False); cap_(B, q(x1, z0, z1), y1)
    B.wall(q(5.49, 24.32, 24.3)[:1]+[(-5.49, 24.32)], 11.45, D1, .04); walls(B, both_([(3.5, 26.25), (3.55, 23.4), (3.3, 20.2), (2.6, 18.7), (1.4, 18.2)]), 11.45, D2-.1)
    for s in S_:
        rails(B, mir(s, [(5.4, 22.1), (5.4, 17.05), (2.4, 17.05)]), D1)
        # the sloped locker that stands out of her side, the lower house out to the shelter deck's side
        a, b, c, d = (s*6.5, 29.5), (s*7.25, 25.95), (s*5.7, 25.95), 0; B.loft([[(s*5.7, 6.2, a[1]+.15), (a[0], 6.2, a[1]), (b[0], 6.1, b[1]), (c[0], 6.1, c[1])], [(s*5.7, 7.95, a[1]+.15), (a[0], 7.85, a[1]), (b[0], 7.82, b[1]), (c[0], 7.9, c[1])]], 'grey', caps=True)
        o = mir(s, [(5.0, 26.3), (7.3, 26.3), (7.5, 21.85), (5.0, 21.85)]); B.wall(o, lambda x, z: MD(x, z)-.1, SD-.04, .05); cap_(B, o, SD); rails(B, mir(s, [(7.25, 26.1), (7.45, 21.95)]), SD)
        for z in (24.9, 22.8): eye(B, s*7.42, 5.5, z, s*pi/2, .14)
        # the scuttles of her flank, three rows; the breakwater cans hung on it
        for y, i in ((11.6, 1.0), (9.4, 1.0), (9.4, 1.95), (13.6, 2.9), (7.0, 2.2), (7.0, 3.4)): on(B, s, y, i)
        for z in (25.9, 24.2, 22.0): eye(B, s*3.53 if z > 23.4 else s*3.42, 13.55, z, s*pi/2, .15)
        for z, y in ((23.5, 8.9), (20.6, 9.0), (18.3, 9.0)): eye(B, s*5.72, y, z, s*pi/2, .15)
        for z in (22.4, 19.9): B.push(T(s*5.95, 9.9, z)); B.cyl(.24, 1.5, 0, 0, 0, 'z', 16, .03, 'grey'); B.pop()
        B.door(s*6.42, MD(6.4, 27.4)+.08, 27.4, 'x+' if s > 0 else 'x-', .72, 1.6); B.rungs(s*3.5, 11.5, 14.9, 28.6, 'x+' if s > 0 else 'x-', .38, .33, .12)
        # the hooded look-out on its bracket at the shoulder of her face
        x, z = s*3.0, 31.15; B.prism(ngon(x, z, 1.02, 8), 13.06, 14.16, 'grey'); cap_(B, ngon(x, z, 1.02, 8), 14.18, 'grey'); B.prism(mir(s, [(1.4, 31.1), (2.4, 31.9), (2.6, 30.3), (2.2, 30.1)]), 13.06, 14.14, 'grey'); B.prism(ngon(x, z, .7, 12), 14.1, 15.3, 'grey'); B.lathe([(.74, 15.3), (.74, 15.36), (0, 15.4)], x, 0, z, 'y', 12, 'grey')
        for e in (.8, -.55): B.push(T(x, 14.72, z) @ RY(s*(.9+e))); B.lathe([(.3, .5), (.3, .8), (.25, .84), (.22, .74), (0, .74)], 0, 0, 0, 'z', 20, 'grey'); B.pop()
        # the octagonal cup on her shoulder for a 25 mm, its knees; the light director's tub behind it
        x, y, z = TUB; o = [(4.15, 30.95), (5.45, 30.95), (6.55, 29.9), (6.6, 28.45), (5.75, 27.45), (4.3, 27.45)]; f = mir(s, o); slab(B, f+[(s*3.4, 27.45), (s*3.0, 30.4)][::s] if s > 0 else [(s*3.0, 30.4), (s*3.4, 27.45)]+f, y, .1); scr_(B, f, y-.12, y+.62)
        B.loft([[(s*a, v, b) for a, b in q_] for q_, v in (([(4.0, 30.2), (4.9, 30.1), (5.5, 29.5), (5.6, 28.7), (5.0, 27.8), (4.0, 27.8)], y-.95), ([(4.1, 30.9), (5.4, 30.9), (6.5, 29.88), (6.55, 28.47), (5.72, 27.5), (4.1, 27.5)], y-.1))], 'grey', caps=True)
        B.lathe([(.66, 11.45), (.66, 12.85), (.61, 12.85), (.61, 11.6)], s*4.35, 0, 26.0, 'y', 26, 'grey'); scope(B, s*4.35, 11.6, 26.0, s*1.2); B.box(.9, .4, .5, s*4.5, 11.7, 27.0, .04, 'grey')
        # her high-angle directors: the lower on its cone out from her side, the box abaft it, the upper on the after corner
        hadir(B, s*6.4, 10.85, 23.55, 1.42, s); B.lathe([(.12, 9.35), (.62, 10.5), (.72, 10.86), (0, 10.86)], s*6.4, 0, 23.55, 'y', 24, 'grey')
        o = mir(s, [(5.4, 23.0), (6.9, 22.6), (7.72, 21.85), (7.68, 19.05), (6.2, 18.3), (5.4, 18.3)]); B.loft([[(x, 9.35 if abs(x) < 6.3 else 9.62, z) for x, z in o], [(x, 11.62, z) for x, z in o]], 'grey', caps=True); cap_(B, o, 11.66); rails(B, mir(s, [(6.95, 22.5), (7.65, 21.8), (7.6, 19.1)]), 11.66)
        B.lathe([(.5, 11.0), (.85, 11.4), (.85, 12.1), (.8, 12.1), (.8, 11.66), (0, 11.66)], s*7.55, 0, 18.15, 'y', 10, 'grey'); lamp_(B, s*7.55, 11.66, 18.15, s*.9)
        hadir(B, s*6.15, 12.45, 16.75, 1.52, s); B.lathe([(.14, 10.5), (.75, 12.0), (.85, 12.46), (0, 12.46)], s*6.15, 0, 16.75, 'y', 24, 'grey'); slab(B, mir(s, [(4.0, 18.2), (6.0, 18.2), (6.2, 15.3), (2.0, 15.0), (2.0, 17.0), (4.0, 17.0)]), D1, .12); fin(B, [(s*3.6, 12.3, 16.6), (s*6.0, 12.3, 16.6), (s*4.4, 10.6, 16.9)], th=.08)
    # her face: its two rows of scuttles, the step irons, the fins of the baffle with their two hoods
    fz = lambda y: flank(y)[0][1]
    for x in (-1.35, -.67, 0, .7, 1.4): port_(B, T(x, 11.82, fz(11.82)+.02) @ RX(-.28), .15)
    for x in (-1.65, -1.0, -.35, .9, 1.75): port_(B, T(x, 9.45, fz(9.45)+.02) @ RX(-.28), .15)
    for x in (-.45, .45): port_(B, T(x, 13.05, fz(13.05)+.02) @ RX(-.1), .17)
    for k in range(13): y = 4.5+.37*k; B.tube([(-2.35, y, fz(y)), (-2.35, y+.02, fz(y)+.13), (-1.95, y+.02, fz(y)+.13), (-1.95, y, fz(y))], .018, 4, 'rail')
    for x in (-2.1, 1.95): B.lathe([(.16, 0), (.16, .35), (.1, .4), (0, .4)], x, 10.0, fz(10)+.0, 'z', 14, 'grey')
    for i in range(6):
        x = lerp(-1.47, 1.47, i/5); z0 = fz(14.2); B.loft([[(x+e, 13.55, fz(13.55)+.0), (x+e, 13.95, z0+.16), (x+e, 14.45, z0+.2), (x+e, 14.9, z0+.42), (x+e, 15.28, z0+.78), (x+e, 15.28, z0+.05)] for e in (-.035, .035)], 'grey', caps=True)
    for y, z0, d in ((15.34, .12, .86), (15.72, -.02, .78)): z = fz(14.2); B.loft([[(x, y+.06, z+z0), (x, y-.1, z+z0+d), (x, y-.17, z+z0+d), (x, y, z+z0)] for x in (-1.62, 1.62)], 'grey', caps=True)
def lamp_(p, x, y, z, a):
    "a signal lamp on its post"
    p.lathe([(.2, 0), (.2, .06), (.14, .1), (.14, .55), (0, .55)], x, y, z, 'y', 16, 'grey'); p.push(T(x, y+.95, z) @ RY(a)); p.lathe([(0, -.34), (.28, -.28), (.34, -.1), (.34, .32), (.3, .34), (.28, .3)], 0, 0, 0, 'z', 24, 'grey'); p.lathe([(.29, .3), (0, .3)], 0, 0, 0, 'z', 20, 'glass'); p.box(.2, .16, .3, 0, .38, 0, .03, 'grey'); p.pop()
def hadir(p, x, y, z, r, s):
    "a high-angle director: a plain round house, its roof dished, two hatches and the slot its glasses look out of, the arms of its rangefinder"
    p.push(T(x, y, z) @ RY(s*pi/2)); drum(p, 0, 0, [(r-.14, 0), (r, .1), (r, .62), (r+.03, .64), (r+.03, .7), (r, .72), (r, 2.36), (r-.05, 2.44), (r-.22, 2.47), (0, 2.58)], 52)
    for e in (-.52, .52): p.box(.5, .5, .5, e*r/1.2, 2.3, r-.24, .03, 'grey'); p.cube(.4, .95, .05, e*r/1.2, 1.72, math.sqrt(r*r-(e*r/1.2)**2)+.0, 'black')
    for e, k in ((-.5, -.25), (.45, -.5)): p.push(T(e, 2.56, k) @ RY(.5)); p.box(.62, .09, .95, 0, 0, 0, .03, 'grey'); p.pop()
    for e in (-1, 1): p.lathe([(.3, r-.1), (.3, r+.16), (.21, r+.2), (.21, r+.78), (.24, r+.8), (.24, r+1.0), (0, r+1.0)], 0, 1.5, -.1, 'x', 20, 'grey') if e > 0 else (p.push(RY(pi)), p.lathe([(.3, r-.1), (.3, r+.16), (.21, r+.2), (.21, r+.78), (.24, r+.8), (.24, r+1.0), (0, r+1.0)], 0, 1.5, .1, 'x', 20, 'grey'), p.pop())
    p.pop()

OPEN_ = [(1.55, 31.3), (3.42, 29.3), (3.54, 27.3), (2.95, 26.1)]                                 # the open bridge's bulwark, its port half
def glass_(p, q, y0, y1, n, post=.05):
    "a run of windows: its panes, its posts, a bar along head and sill"
    p.wall(q, y0, y1, .03, 'glass'); [p.tube([(x, y, z) for x, z in q], .05, 6, 'grey') for y in (y0, y1)]; L = [math.dist(a, b) for a, b in zip(q, q[1:])]; t = sum(L)
    for i in range(n+1):
        d = t*i/n
        for a, b, l in zip(q, q[1:], L):
            if d <= l+1e-6: p.rod((lerp(a[0], b[0], d/l), y0, lerp(a[1], b[1], d/l)), (lerp(a[0], b[0], d/l), y1, lerp(a[1], b[1], d/l)), post, 6, 'grey'); break
            d -= l
def bridge(out):
    B = P('Compass_Bridge'); B.crease = 32; out.append(B); w = [(1.5, 31.22), (2.36, 30.3), (3.2, 29.26), (3.4, 28.1), (3.46, 27.3)]
    f = both_([(1.4, 31.15), (3.0, 29.2), (3.3, 27.3), (3.78, 26.15), (3.82, 23.45), (4.6, 22.9), (5.15, 20.3), (4.25, 18.3), (2.75, 17.55)]); slab(B, f, D2, .12)        # the closed bridge's floor, one deck with the walk round the tower's back
    glass_(B, [(-1.5, 31.22), (1.5, 31.22)], 15.72, D3-.1, 11, .06); [glass_(B, mir(s, w), 15.72, D3-.1, 8) for s in S_]
    # the house behind the windows, one round-ended tower from here to the roof
    h = lambda a, zf, za: [(a*math.copysign(abs(math.sin(t))**.72, math.sin(t)), (zf+za)/2+(zf-za)/2*math.copysign(abs(math.cos(t))**.72, math.cos(t))) for t in [2*pi*i/56 for i in range(56)]]
    lv = [(D2-.03, 2.85, 26.9, 18.6), (D3-.02, 2.55, 26.5, 19.1), (18.6, 2.4, 25.6, 19.3), (RF+.02, 2.2, 24.5, 19.45), (HT-.03, 2.12, 24.05, 19.58)]; B.loft([[(x, y, z) for x, z in h(a, f_, b)] for y, a, f_, b in lv], 'grey', caps=False); cap_(B, h(*lv[-1][1:]), HT, 'grey'); B.tube([(x, HT-.02, z) for x, z in h(*lv[-1][1:])], .035, 6, 'grey', closed=True)
    for s in S_:
        for y, z in ((15.4, 22.5), (17.9, 23.2), (17.9, 21.4), (19.2, 22.2)): eye(B, s*lerp(2.84, 2.28, (y-14.5)/5.5), y, z, s*pi/2, .15)
        # the plain bulwark that runs on aft of the windows, the walk inside it, the deck carried out round the tower's back
        b = mir(s, [(3.48, 27.25), (3.8, 26.2), (3.82, 23.45)]); scr_(B, b, D2-.35, 15.75); 
        rails(B, mir(s, [(3.85, 23.4), (4.55, 22.85), (5.08, 20.3), (4.2, 18.35), (2.72, 17.62), (.2, 17.6)]), D2); [fin(B, [(s*2.6, D2-.1, z), (s*x, D2-.1, z), (s*3.3, D2-1.0, z)], th=.06) for x, z in ((4.5, 22.4), (4.9, 20.2))]
        for x, z, a in ((4.2, 22.6, 1.2), (4.7, 20.4, 1.6), (3.8, 18.6, 2.4)): scope(B, s*x, D2, z, s*a)
        # the walk one higher round the back of it, eight pairs of glasses along its rail
        rails(B, mir(s, [(2.2, 23.8), (2.95, 23.3), (3.27, 21.6), (3.05, 19.98), (2.46, 18.92), (1.58, 18.43), (.1, 18.33)]), D3, every=.95)
        for x, z, a in ((2.85, 22.6, 1.3), (2.95, 20.9, 1.6), (2.45, 19.4, 2.2), (.8, 18.6, 3.0)): scope(B, s*x, D3, z, s*a)
        # the screen that sweeps back beside the bay
        v = smooth_(mir(s, [(1.35, 27.5), (1.75, 27.35), (2.2, 26.95), (2.4, 26.2), (2.36, 25.7)]), 4); B.wall(v, D3, 18.35, .06); B.tube([(x, 18.35, z) for x, z in v], .045, 7, 'grey')
        B.wall(mir(s, [(3.46, 27.3), (3.5, 26.35), (3.1, 25.7), (2.5, 25.2)]), D2, D3-.1, .05); B.wall(mir(s, [(1.25, 25.3), (2.3, 25.0)]), D3, RF-.18, .05)
        # the horns of the set that searched for ships, on their bracket
        B.prism(mir(s, [(2.0, 20.1), (2.95, 20.0), (2.95, 19.4), (2.0, 19.3)]), 20.55, 20.65, 'grey'); B.push(T(s*2.75, 20.66, 19.7) @ RY(s*.5) @ Matrix.Scale(.72, 4)); horns(B, 0, 0, 0, 0); B.pop()
    # the open bridge: its floor, its faceted bulwark, the glasses round it, the loop on its three legs
    q = both_(OPEN_); g = [(x, z) for x, z in q]; slab(B, both_([(1.5, 31.25), (3.38, 29.25), (3.5, 27.3), (2.9, 26.05), (2.3, 24.0), (3.0, 23.35), (3.32, 21.6), (3.1, 19.95), (2.5, 18.85), (1.6, 18.35)]), D3, .12); top = lambda x, z: D4+(.22 if z > 31 else .0); scr_(B, [(-x, z) for x, z in OPEN_[::-1]]+OPEN_, D3-.12, D4+.06)
    for x, z, a in ((-.95, 30.5, 0), (.95, 30.5, 0), (2.1, 29.6, .7), (-2.1, 29.6, -.7), (2.85, 28.1, 1.5), (-2.85, 28.1, -1.5)): scope(B, x, D3, z, a)
    for a in (.5, 2.6, 4.7): B.rod((.55*math.sin(a), D3, 30.6+.55*math.cos(a)), (0, 19.0, 30.6), .03, 6, 'grey')
    B.rod((0, 18.9, 30.6), (0, 19.95, 30.6), .045, 8, 'grey'); B.ring(.42, .045, 0, 20.36, 30.6, 'x', 26, 7, 'grey'); B.ring(.42, .045, 0, 20.36, 30.6, 'z', 26, 7, 'grey')
    # the glazed bay: a round front on a round foot
    c = lambda r, z0=26.95, n=18: [(r*math.sin(a), z0+r*math.cos(a)) for a in [lerp(-pi/2, pi/2, i/n) for i in range(n+1)]]; o = [(-1.25, 25.0)]+c(1.25)+[(1.25, 25.0)]; B.wall(o, D3, 18.5, .05); glass_(B, o, 18.5, RF-.16, 12, .04); B.prism([(-1.2, 25.0)]+c(1.2)+[(1.2, 25.0)], 18.4, 18.46, 'grey')
    # the roof with its two wings; the director's drum, the rangefinder's sloped tower
    r = [(-1.5, 26.6)]+[(1.5*math.sin(a), 26.95+1.5*math.cos(a)) for a in [lerp(-pi/2, pi/2, i/18) for i in range(19)]]+[(1.5, 26.6), (3.05, 26.6), (2.85, 23.0), (2.1, 23.25)]; r = [(-3.05, 26.6)]+r+[(-2.1, 23.25), (-2.85, 23.0)]; B.prism(r, RF-.2, RF, 'grey'); [B.rod((s*2.8, D3, 26.3), (s*2.9, RF-.18, 26.4), .035, 6, 'grey') for s in S_]; B.lathe([(.16, 0), (.16, .12), (0, .14)], .5, RF, 27.5, 'y', 12, 'dark')
    z = 24.15; drum(B, 0, z, [(1.1, RF-.02), (1.1, 20.5), (1.17, 20.52), (1.17, 22.1), (1.1, 22.3), (.9, 22.4), (0, 22.44)], 56); hp(B, 1.17, 0, 20.95, z, .025); B.rod((0, 22.4, z-.1), (0, 23.1, z-.1), .03, 6, 'grey')
    for a in (0, .95, -.95): B.push(T(0, 21.45, z) @ RY(a)); B.box(.5, .72, .1, 0, 0, 1.14, .02, 'grey'); B.cube(.38, .6, .03, 0, 0, 1.2, 'black'); B.pop()
    k = lambda q, y: [(x, y, z) for x, z in both_(q)]; B.loft([k([(.75, 22.5), (1.3, 22.2), (1.85, 21.2), (1.68, 20.0), (.9, 19.58)], HT-.03), k([(.38, 21.05), (.6, 20.95), (.84, 20.35), (.66, 19.75), (.35, 19.5)], 22.7)], 'grey', caps=True); z = 20.25
    drum(B, 0, z, [(.78, 22.68), (.92, 22.74), (.92, 23.5), (.85, 23.6), (0, 23.64)], 40); B.box(.4, .1, .3, 0, 23.66, z, .03, 'dark')
    for s in S_: B.push(T(0, 23.05, z) @ RY(0 if s > 0 else pi)); B.lathe([(.44, .6), (.44, 1.2), (.38, 1.28), (.3, 1.3), (.3, 3.1), (.33, 3.14), (.33, 3.5), (0, 3.5)], 0, 0, 0, 'x', 26, 'grey'); B.cube(.2, .3, .05, 3.3, 0, .31, 'black'); B.pop(); B.cube(.3, .2, .04, s*.35, 23.2, z+.9, 'black')
def stairs_(out):
    B = P('Bridge_Ladders'); out.append(B)
    for s in S_: B.stairs((s*4.6, D1, 18.9), (s*4.3, D2, 20.3), .5); B.stairs((s*3.6, D2, 18.8), (s*2.95, D3, 20.2), .5); B.stairs((s*8.35, MD(8.3, 23.7), 23.9), (s*8.35, SD, 21.9), .6); B.stairs((s*4.95, SD, 15.6), (s*4.95, 9.9, 17.6), .5) if False else None


# ---- her foremast ---------------------------------------------------------------------------------------------------------------------------------
def foremast(out):
    M = P('Foremast'); M.crease = 30; out.append(M); f = lambda a, z0, z1: [(a, z1), (a, z0), (-a, z0), (-a, z1)]; at3 = lambda a, y, z0, z1: [(x, y, z) for x, z in f(a, z0, z1)]
    M.loft([at3(1.95, SD, 13.3, 17.1), at3(1.78, 12.4, 13.6, 17.05), at3(.9, 18.3, 14.15, 16.35)], 'grey', caps=True); M.loft([at3(1.0, 18.2, 14.15, 16.55), at3(.84, 20.25, 14.2, 16.5)], 'grey', caps=True)
    slab(M, [(-1.5, 17.3), (1.0, 17.3), (1.0, 16.4), (-1.5, 16.4)], 18.2, .08, 'grey', .03)
    for s in S_:
        M.tube([(s*.5, 20.2, 15.8), (s*.2, 24.7, 15.1)], .2, 16, 'grey'); M.tube([(s*1.7, 13.0, 13.9), (s*3.1, SD, 13.3)], .2, 14, 'grey'); M.rod((s*2.4, 9.5, 13.6), (s*1.7, 9.0, 15.2), .08, 8, 'grey')
        a, b = Vector((s*.35, 24.45, 14.95)), Vector((s*7.1, 26.69, 15.05)); M.tube([a, a+(b-a)*.5, b], .085, 9, 'grey'); M.rod((s*.3, 23.4, 14.95), tuple(a+(b-a)*.2), .04, 6, 'grey'); [M.lathe([(.07, 0), (.07, .2), (0, .25)], *(a+(b-a)*t), 'y', 10, 'grey') for t in (.35, .62, .99)]
    M.tube([(0, 24.7, 14.85), (0, 13.5, 12.75)], .2, 16, 'grey'); M.lathe([(1.0, 24.42), (1.0, 24.5), (.42, 24.55), (.42, 25.2), (.5, 25.22), (.5, 25.3), (0, 25.3)], 0, 0, 15.05, 'y', 30, 'grey'); M.box(.55, 2.0, .5, 0, 26.2, 15.1, .03, 'grey')
    y0, y1, z, w = 25.55, 27.25, 15.62, 1.12                                                      # the mattress that searched the sky
    for i in range(10): x = lerp(-w, w, i/9); M.rod((x, y0, z), (x, y1, z), .022, 5, 'grey')
    for i in range(7): y = lerp(y0, y1, i/6); M.rod((-w, y, z), (w, y, z), .022, 5, 'grey')
    M.tube([(-w, y0, z), (w, y0, z), (w, y1, z), (-w, y1, z)], .05, 6, 'grey', closed=True); M.prism([(-w, z-.1), (w, z-.1), (w, z-.06), (-w, z-.06)], y0, y1, 'grey'); [M.rod((s*.7, y, z-.08), (s*.2, y, 15.2), .05, 6, 'grey') for s in S_ for y in (y0+.3, y1-.3)]
    radar13(M, 0, 19.45, 13.25, 4.5, pi); [M.beam((0, y, 13.3), (0, y, z_), .08, .1, 'grey') for y, z_ in ((19.5, 14.2), (23.7, 14.6))]; M.rungs(-.6, 12.6, 18.0, 13.55, 'z-', .4, .34, .14) if False else None


# ---- her funnels and the houses under them --------------------------------------------------------------------------------------------------------
def cage(A, f, n, k=2, h=.55, mat='grey'):
    "a hooped cage over a mouth: f(u, v) a point of the mouth, u across -1..1, v along 0..1"
    for i in range(1, n): v = i/n; w = math.sqrt(max(0, 1-(2*v-1)**2))**.55; A.tube([(lambda p: (p[0], p[1]+h*w*math.sqrt(max(0, 1-u*u)), p[2]))(f(u*w, v)) for u in [lerp(-1, 1, j/12) for j in range(13)]], .05, 6, mat)
    for u in [lerp(-.55, .55, i/k) for i in range(k+1)]: A.tube([(lambda p, w: (p[0], p[1]+h*w*math.sqrt(1-u*u), p[2]))(f(u*(math.sqrt(max(0, 1-(2*v-1)**2))**.55), v), math.sqrt(max(0, 1-(2*v-1)**2))**.55) for v in [j/18 for j in range(19)]], .04, 6, mat)
FA = [((9.98, 17.72), (3.32, 15.86), 1.9), ((10.22, 17.0), (3.52, 15.2), 1.9), ((10.46, 16.42), (3.72, 14.42), 1.92), ((11.1, 15.5), (3.98, 13.6), 1.95), ((12.1, 14.4), (4.32, 12.6), 2.0), ((13.3, 13.25), (4.72, 11.4), 2.05), ((14.5, 12.2), (5.1, 10.2), 2.15), ((15.2, 11.2), (5.35, 9.0), 2.25), ((15.4, 9.4), (5.5, 7.6), 2.3), ((15.4, SD-.05), (5.5, SD-.05), 2.3)]
def funnels(out):
    A = P('Funnels'); A.crease = 34; out.append(A); N = 64
    def O(f, a, w, e=0.0, m=2.7): (z1, y1), (z0, y0) = f, a; L = math.hypot(z1-z0, y1-y0); return [(lambda c, s_: ((w+e)*s_, lerp(y0, y1, .5+c/2*(1+2*e/L)), lerp(z0, z1, .5+c/2*(1+2*e/L))))(math.copysign(abs(math.cos(t))**(2/m), math.cos(t)), math.copysign(abs(math.sin(t))**(2/2.3), math.sin(t))) for t in [2*pi*i/N for i in range(N)]]
    def fine2(k): i = min(int(k), len(FA)-2); t = k-i; g = lambda a, b: tuple(lerp(u, v, t) for u, v in zip(a, b)); return g(FA[i][0], FA[i+1][0]), g(FA[i][1], FA[i+1][1]), lerp(FA[i][2], FA[i+1][2], t)
    rows = [catm([p[j] for p in FA], 3) for j in (0, 1)]; W = [w for w, in catm([(p[2],) for p in FA], 3)] if False else None
    F_, A_ = rows; n = len(F_); wd = [lerp(FA[min(int(i/(n-1)*(len(FA)-1)), len(FA)-2)][2], FA[min(int(i/(n-1)*(len(FA)-1))+1, len(FA)-1)][2], (i/(n-1)*(len(FA)-1)) % 1) for i in range(n)]; cut = n*2//(len(FA)-1)
    R = [O(F_[i], A_[i], wd[i]) for i in range(n)]; A.loft(R[:cut+1][::-1], 'black', caps=False); A.loft(R[cut:][::-1], 'grey', caps=False); A.tube(R[cut], .035, 6, 'grey', closed=True)
    A.loft([O(*FA[0][:2], 1.9, e) for e in (0, .1)], 'black', caps=False); A.tube(O(*FA[0][:2], 1.95, .05), .075, 7, 'black', closed=True); A.loft([O(FA[0][0], FA[0][1], 1.8), O((10.0, 17.1), (3.45, 15.25), 1.8)], 'black', caps=False); A.prism([(x, z) for x, y, z in O((9.9, 0), (3.5, 0), 1.8)], 15.1, 15.15, 'black')
    zz = lambda t: lerp(FA[0][1][0], FA[0][0][0], t); yy = lambda t: lerp(FA[0][1][1], FA[0][0][1], t)
    for t0, t1 in ((.54, .985), (.015, .5)): cage(A, lambda u, v: (1.72*u, yy(lerp(t0, t1, v))+.05, zz(lerp(t0, t1, v))), 5)
    A.prism([(-1.75, zz(.51)), (1.75, zz(.51)), (1.75, zz(.53)), (-1.75, zz(.53))], 15.4, yy(.52)+.12, 'black')
    for s in S_:                                                                                                     # the steam pipes that lie up its side, the walk round its fore side
        w = lambda y, z: 2.02
        for d in (0, .75): A.tube(bend([(s*2.1, 15.3-d*.25, 5.9-d*.85+.9), (s*2.12, 13.2, 6.9-d+.6), (s*2.22, 11.3, 9.6-d), (s*2.3, 10.2, 12.0-d)], .8, 5), .085, 9, 'grey'); A.lathe([(.11, 0), (.11, .3), (0, .32)], s*2.1, 15.2-d*.25, 5.9-d*.85+.9, 'y', 10, 'grey')
        A.tube([(s*2.05, 15.9, 8.0), (s*2.08, 13.6, 9.2), (s*2.2, 11.5, 11.9)], .06, 8, 'grey')
    g = [(1.95, 9.0), (2.25, 9.4), (2.2, 10.9), (1.5, 11.75), (0, 12.05)]; o = [(x, z) for x, z in g]; o = o+[(-x, z) for x, z in o[:-1][::-1]]; B = P('Funnel_Platforms'); B.crease = 32; out.append(B); k = [(x*.8, z-.55) for x, z in o]; B.prism(o+k[::-1], 14.86, 14.94, 'grey') if False else None
    for a, b in zip(o, o[1:]): B.prism([a, b, (b[0]*.72, b[1]-.5), (a[0]*.72, a[1]-.1)], 14.86, 14.94, 'grey')
    B.tube([(x, 14.9, z) for x, z in o], .04, 6, 'grey'); rails(B, o, 14.94, every=.9)
    A.rungs(-.5, 8.2, 13.2, 5.0, 'z-', .4, .33, .14) if False else None; [A.tube([(x, y_, z_) for z_, y_ in ((5.3, 9.6), (4.72, 11.4), (4.0, 13.8), (3.62, 15.0))], .035, 6, 'rail') for x in (-.22, .22)]
    for i in range(15): t = i/14; A.rod((-.22, lerp(9.8, 14.9, t), lerp(5.24, 3.66, t)-.12), (.22, lerp(9.8, 14.9, t), lerp(5.24, 3.66, t)-.12), .018, 5, 'rail')
    # the after funnel: upright, a flat-sided oval, its cap flared, a pipe swept round it
    zc, a, b, top = -4.6, 1.92, 2.84, 17.12; E = lambda y, da=0.0, m=2.5: [(math.copysign(abs(math.sin(t))**(2/m), math.sin(t))*(a+da), y, zc+math.copysign(abs(math.cos(t))**(2/2.2), math.cos(t))*(b+da)) for t in [2*pi*i/N for i in range(N)]]
    A.loft([E(SD), E(14.95)], 'grey', caps=False); A.loft([E(14.95), E(top-.2, .02), E(top, .1), E(top, -.08), E(top-1.0, -.1)], 'black', caps=False); A.prism([(x, z) for x, y, z in E(0, -.1)], top-1.05, top-1.0, 'black'); A.tube(E(top, .03), .07, 7, 'black', closed=True); A.tube(E(16.05, .05), .025, 5, 'grey', closed=True); A.tube(E(14.95, .005), .03, 5, 'grey', closed=True)
    cage(A, lambda u, v: (1.8*u, top, zc+2.72*(2*v-1)), 6); r = lambda e: [(x, lerp(14.35, 13.2, (z-zc+b)/(2*b)), z) for x, _, z in E(0, e)]; A.tube(r(.02), .16, 10, 'grey', closed=True)
    for s in S_: [A.lathe([(.1, 10), (.1, 15.5), (.14, 15.55), (.14, 15.8), (0, 15.8)], s*(.55+.36*k), 0, zc-b-.2+.14*k, 'y', 12, 'grey') for k in (0, 1, 2)]
def deckhouses(out):
    "the houses her uptakes stand in, the walk over them from one funnel to the other, the intakes on their legs, the gun platforms out on struts, the lamps"
    A = P('Funnel_Houses'); A.crease = 32; out.append(A); W = AP[1]
    block(A, both_([(2.3, 15.4), (2.85, 13.0), (2.9, -6.6), (2.3, -8.4)]), SD-.03, 9.4, 'grey'); q = both_([(2.05, 6.0), (2.5, 5.6), (2.6, -6.9), (2.0, -8.0)]); slab(A, q, W, .12)
    A.loft([[(x, y, z) for x, z in both_([(1.1, 2.1), (2.45, .5), (2.5, -1.75)])] for y in (W-.05, 11.45)], 'grey', caps=True); A.loft([[(x, 11.44, z) for x, z in both_([(1.16, 2.16), (2.52, .52), (2.56, -1.8)])], [(x, 11.5+.3*(1-abs(x)/2.6), z) for x, z in both_([(1.16, 2.16), (2.52, .52), (2.56, -1.8)])]], 'grey', caps=True)
    A.door(2.48, W+.06, -.6, 'x+', .7, 1.4); A.door(-2.48, W+.06, -.6, 'x-', .7, 1.4)
    for s in S_:
        sd = 'x+' if s > 0 else 'x-'
        for z in (11.2, 3.6, .6, -3.4): A.door(s*2.89, SD+.06, z, sd, .7, 1.6)
        # an intake: a flat-browed head on four legs
        x, z = s*3.75, 2.25; o = [(x+a*1.0, z+c*1.0) for a, c in ((-.45, -1), (.45, -1), (1, -.5), (1, .5), (.45, 1), (-.45, 1), (-1, .5), (-1, -.5))]; h = lambda a, c: 12.45-.42*max(0, (s*(a-x))+.1)-.0
        A.loft([[(a, 10.85, c) for a, c in o], [(a, h(a, c)-.3, c) for a, c in o], [(x+(a-x)*.86, h(a, c), z+(c-z)*.86) for a, c in o]], 'grey', caps=True)
        for a, c in ((-.6, -.6), (.6, -.6), (.6, .6), (-.6, .6)): A.beam((x+a*1.15, SD-.02, z+c*1.15), (x+a, 10.9, z+c), .16, .2, 'grey')
        [A.beam((x-.66, y, z+c), (x+.66, y, z+c), .1, .16, 'grey') for y in (8.4, 9.7) for c in (-.64, .64)]; A.beam((s*2.4, 10.95, z), (x-s*.9, 10.95, z), .9, .5, 'grey')
        # the fore gun platform: a hexagon on two raked struts, a walk up to it, a walk aft from it
        o = mir(s, [(2.3, 8.5), (2.5, 11.0), (3.5, 11.9), (4.9, 11.5), (5.75, 9.6), (5.45, 7.9), (4.0, 7.2), (2.6, 7.3)]); slab(A, o, FP[1], .14); rails(A, mir(s, [(2.55, 11.0), (3.5, 11.82), (4.85, 11.42), (5.67, 9.6), (5.38, 7.95), (4.0, 7.28)]), FP[1])
        A.beam((s*2.9, SD, 9.0), (s*4.3, 9.5, 9.4), .5, .7, 'grey'); A.beam((s*6.0, SD, 7.6), (s*4.7, 9.5, 8.6), .16, .5, 'grey'); A.beam((s*3.0, 9.45, 10.8), (s*3.6, 9.45, 8.0), .1, .18, 'grey')
        a, b = Vector((s*4.6, D1-.05, 15.3)), Vector((s*3.6, FP[1]+.02, 11.6)); A.stairs(tuple(b), tuple(a), .75)
        p = mir(s, [(2.5, 7.3), (3.9, 7.25), (4.75, 6.6), (2.55, 1.6)]); slab(A, p, W-.02, .12); scr_(A, mir(s, [(3.95, 6.3), (2.7, 2.2)]), W, W+.9); rails(A, mir(s, [(3.9, 7.2), (4.7, 6.65)]), W)
        A.box(.75, 1.5, .55, s*2.75, 9.2, 5.2, .03, 'grey'); A.rod((s*4.6, SD, 6.6), (s*4.6, W-.1, 6.6), .07, 8, 'grey')
        # a lamp's drum out at the edge of the deck, the long low house abaft it with a gun on its roof
        x, z = s*7.6, 2.15; drum(A, x, z, [(1.42, SD-.03), (1.42, 9.2), (1.5, 9.24), (1.5, 9.3), (0, 9.3)], 12); A.lathe([(1.4, 9.31), (0, 9.31)], x, 0, z, 'y', 12, 'deck'); c = [(x+1.42*math.sin(t), z+1.42*math.cos(t)) for t in [2*pi*i/12 for i in range(13)]]; rails(A, c, 9.3, every=.74); ped(A, x, 9.3, z)
        block(A, mir(s, [(4.6, 1.4), (8.15, 1.4), (8.15, -6.02), (4.6, -6.02)]), SD-.03, LH); A.lathe([(1.15, 0), (1.15, .03), (1.05, .035)], s*6.6, LH, -3.35, 'y', 30, 'grey')
        for z in (-1.2, -3.9): A.box(.5, .75, .95, s*8.35, SD+.4, z, .03, 'grey')
        for z in (-.3, -4.9): A.box(.9, .62, .6, s*5.3, LH+.34, z, .03, 'grey')
        # the after gun platform, the lower lamp beside it, the higher between
        o = mir(s, [(2.5, -2.2), (3.8, -2.9), (4.9, -3.6), (6.1, -4.5), (6.05, -6.5), (4.8, -7.7), (2.5, -7.9)]); slab(A, o, W, .14); rails(A, mir(s, [(2.6, -2.25), (3.8, -2.95), (4.88, -3.65), (6.03, -4.52), (5.98, -6.48), (4.75, -7.62)]), W)
        A.beam((s*3.0, SD, -5.0), (s*4.6, W-.1, -5.1), .5, .6, 'grey'); A.beam((s*5.5, LH, -6.0), (s*5.0, W-.1, -6.4), .16, .4, 'grey'); A.beam((s*5.5, LH, -4.2), (s*5.0, W-.1, -4.2), .16, .4, 'grey')
        x, z = s*3.35, -8.9; o = ngon(x, z, 1.45, 10); slab(A, o, 10.85, .14, 'deck'); rails(A, o+o[:1], 10.85, every=.9); ped(A, x, 10.85, z); [A.beam((x+a*1.2, SD, z+c*1.2), (x+a*.7, 10.75, z+c*.7), .16, .2, 'grey') for a in (-.6, .6) for c in (-.6, .6)]
        for z in (-2.9, -3.7): A.box(.75, 1.05, .6, s*2.45, W+.55, z+.3, .03, 'grey')
    A.prism(both_([(2.0, -8.3), (2.0, -9.5)]), 10.75, 10.85, 'grey')
def ped(p, x, y, z): p.lathe([(.5, 0), (.5, .07), (.42, .1), (.38, .4), (.48, .45), (0, .45)], x, y, z, 'y', 24, 'grey')


# ---- her after director ---------------------------------------------------------------------------------------------------------------------------
def after_director(out):
    A = P('After_Director'); A.crease = 32; out.append(A); z = LZ; drum(A, 0, z, [(1.92, SD-.03), (1.8, 12.1), (2.0, 12.16)], 52); drum(A, 0, z, [(1.7, 12.05), (2.38, 12.18), (2.38, 12.26), (0, 12.28)], 12); A.lathe([(2.34, 12.285), (0, 12.285)], 0, 0, z, 'y', 12, 'deck')
    drum(A, 0, z, [(1.08, 12.28), (1.08, 12.6), (1.16, 12.62), (1.16, 13.75), (1.08, 13.95), (.9, 14.05), (0, 14.1)], 52); [(A.push(T(0, 13.3, z) @ RY(pi+a)), A.box(.45, .6, .1, 0, 0, 1.13, .02, 'grey'), A.cube(.34, .48, .03, 0, 0, 1.19, 'black'), A.pop()) for a in (0, .9, -.9)]; A.door(0, SD+.06, z-1.9, 'z-', .7, 1.6)
    for s in S_:
        x, y, _ = CU; o = ngon(s*x, z, 1.75, 8); slab(A, o, y, .14); scr_(A, o, y-.15, y+.62, True); A.beam((s*1.6, y-.05, z), (s*x, y-.05, z), 1.3, .12, 'grey'); A.beam((s*x, MD(4, z) if False else SD, z), (s*x, y-.1, z), .34, .5, 'grey')
        for y, a in ((8.6, .9), (10.9, 1.2), (10.9, 2.2)): eye(A, s*1.84*math.sin(a), y, z+1.84*math.cos(a), s*a, .15)
        A.box(.5, .8, .9, s*2.5, SD+.42, z-1.2, .03, 'grey')


# ---- her boats, the deck for her aeroplanes ---------------------------------------------------------------------------------------------------------
AC = [(5.85, -23.0), (9.2, -22.2), (9.95, -25.0), (9.95, -37.1), (6.9, -43.0), (4.65, -46.5), (2.95, -49.95), (1.6, -51.0)]; NOTCH = [(0, -28.1), (1.5, -28.1), (4.3, -26.2), (5.85, -23.0)]
def boats(out):
    A = P('Boats'); out.append(A)
    for s in S_:
        x, z, y = s*9.15, 18.3, SD+.5; open_boat(A, x, y, z, 7.0, 2.0, .85, 0, mat='dark'); [A.beam((x-.8, SD+.25, z+e), (x+.8, SD+.25, z+e), .14, .5, 'grey') for e in (-1.9, 1.9)]
        for e in (-2.95, 2.95): davit(A, s, s*9.55, SD, z+e, .9, 3.0, None, 0.0)
        a = MD(4.3, -21); covered(A, s*5.0, a+.5, -19.2, 9.6, 2.5); covered(A, s*2.35, a+.5, -23.1, 8.4, 2.2) if s > 0 else covered(A, s*2.35, a+.5, -22.4, 10.2, 2.5, False)
    open_boat(A, 1.0, MD(1, -17)+.45, -17.3, 6.0, 1.8, .75, .25, mat='dark'); [A.beam((1.0-.8, MD(1, -17)+.2, -17.3+e), (1.8, MD(1, -17)+.2, -17.3+e), .14, .4, 'grey') for e in (-1.5, 1.5)]
def covered(p, x, y, z, L, B, cover=True):
    "a launch in its chocks: dark hull, pale deck, a little wheelhouse before, its well under a white cover"
    n = 20; half = lambda t: B/2*(1-max(0, t)**2.4*.97)*(1-.14*max(0, -t)**2); sh = lambda t: 1.15*(1+.28*max(0, t)**1.6); T_ = [-1+2*i/n for i in range(n+1)]; R = [[(max(.03, half(t)*k), lerp(.0+.5*max(0, t)**4, sh(t), h), z_ := t*L/2-.05*L*(1-h)*max(0, t)) for k, h in ((.12, 0), (.66, .18), (.9, .5), (1, 1))] for t in T_]
    with p.at(T(x, y, z)):
        for s in S_: grid(p, [[(s*a, b, c) for a, b, c in r] for r in R], 'dark', flip=s > 0); p.tube([(s*r[-1][0], r[-1][1], r[-1][2]) for r in R], .045, 6, 'wood')
        p.loft([[(s*R[0][i][0], R[0][i][1], R[0][i][2]) for s, i in ((1, 0), (1, 1), (1, 2), (1, 3), (-1, 3), (-1, 2), (-1, 1), (-1, 0))] for _ in (0, 1)], 'dark', caps=True) if False else p.prism([(R[0][3][0], -L/2), (-R[0][3][0], -L/2), (-R[0][3][0], -L/2+.05), (R[0][3][0], -L/2+.05)], .0, 1.15, 'dark')
        grid(p, [[(-r[-1][0], r[-1][1]-.03, r[-1][2]), (r[-1][0], r[-1][1]-.03, r[-1][2])] for r in R], 'wood', flip=False); zc = L*.2
        p.box(B*.55, .85, 1.0, 0, 1.55, zc, .06, 'grey'); p.cube(B*.5, .38, .04, 0, 1.68, zc+.5, 'glass'); [p.cube(.04, .38, .7, s*B*.28, 1.68, zc, 'glass') for s in S_]
        if cover: m = 10; C = lambda k, e=1.0: [(B*.47*e*math.cos(a), 1.12+.62*e*math.sin(a)**.8, k) for a in [pi*i/m for i in range(m+1)]]; p.loft([C(-L*.47, .8), C(-L*.45), C(zc-.75), C(zc-.6, .8)], 'white', caps=True)
        else: p.box(B*.5, .5, L*.28, 0, 1.4, -L*.18, .06, 'wood'); p.box(B*.4, .06, L*.2, 0, 1.7, -L*.18, .02, 'grey')
    for e in (-L*.3, L*.22): p.beam((x-B*.4, y-.1, z+e), (x+B*.4, y-.1, z+e), .16, .55, 'grey')
TT3 = [(0, -30.8), (5.95, -26.4), (-5.95, -26.4), (6.75, -35.0), (-6.75, -35.0)]
def aircraft_deck(out):
    A = P('Aircraft_Deck'); A.crease = 32; out.append(A); y = 6.3; half = NOTCH+AC[1:]; q = half+[(-x, z) for x, z in half[1:][::-1]]; A.prism(q, y-.24, y-.03, 'grey'); cap_(A, q, y); A.tube([(x, y-.12, z) for x, z in q], .07, 6, 'grey', closed=True)
    lo = lambda x, z: MD(x, z)-.08
    for s in S_:
        # the girder along its edge, pierced with round holes; the pillars under it; its rails
        for a, b in zip(AC[1:4], AC[2:5]):
            A.wall(mir(s, [a, b]), y-.5, y-.1, .05); L = math.dist(a, b); w = math.atan2(-(b[1]-a[1]), b[0]-a[0])
            for i in range(1, int(L/.9)): t = i/int(L/.9); A.push(T(s*lerp(a[0], b[0], t), y-.32, lerp(a[1], b[1], t)) @ RY(s*w)); A.lathe([(.11, .035), (0, .035)], 0, 0, 0, 'z', 12, 'dark'); A.pop()
        A.wall(mir(s, [(6.2, -26.5), (8.6, -27.4), (8.75, -36.9), (6.75, -43.1)]), lo, y-.2, .05); A.door(s*8.72, lo(8.7, -32)+.1, -32.0, 'x+' if s > 0 else 'x-', .7, 1.5); [eye(A, s*8.68, 5.2, z, s*pi/2, .14) for z in (-29.0, -30.6, -34.0, -35.6)]
        rails(A, mir(s, [(9.85, -27.4), (9.85, -37.0), (6.85, -42.9)]), y, every=1.5); rails(A, mir(s, NOTCH[1:]), y, every=1.5)
        # the rails: from the middle turntable to all four, on past the after pair, and straight along from fore to after
        tr = lambda a, b: [A.beam((a[0]+e[0], y+.06, a[1]+e[1]), (b[0]+e[0], y+.06, b[1]+e[1]), .09, .12, 'dark') for d in [Vector((b[0]-a[0], b[1]-a[1])).normalized()] for e in ((-d.y*.62, d.x*.62), (d.y*.62, -d.x*.62))]
        for t in (1, 3): c = TT3[t]; e = (s*c[0], c[1]); d = Vector(e)-Vector(TT3[0]); u = d.normalized(); tr(tuple(Vector(TT3[0])+u*1.5), tuple(Vector(e)-u*1.5))
        tr((s*6.02, -27.9), (s*6.65, -33.5)); tr((s*6.9, -36.5), (s*6.4, -41.2)); tr((s*6.6, -25.0), (s*8.2, -23.4))
        A.box(2.35, .5, 1.35, s*4.35, y+.25, -30.5, .08, 'grey'); A.loft([[(s*4.35+a*k, y+h, -30.5+c*k2) for a, c in ((-1.35, -.85), (1.35, -.85), (1.35, .85), (-1.35, .85))] for k, k2, h in ((1, 1, .5), (1, 1, .68), (.86, .8, .84))], 'grey', caps=True); A.box(.9, .55, .6, s*5.6, y+.28, -32.5, .03, 'grey')
        for x, z in ((3.7, -36.6),): A.box(1.0, .5, .7, s*x, y+.25, z, .03, 'grey')
        # the reels by her fourth barbette
        for k in range(3): x, z = 3.9-.25*k, -45.0-1.25*k; A.cyl(.34, .95, s*x, y+.55, z, 'x', 18, .03, 'brass'); [A.lathe([(.42, -.03), (.42, .03), (0, .03)], s*x+e, y+.55, z, 'x', 18, 'grey') for e in (-.5, .5)]; [A.beam((s*x+e, y, z), (s*x+e, y+.55, z), .07, .1, 'grey') for e in (-.56, .56)]
        # the column of her catapult, standing out of her side on a boss
        x, r = s*9.55, 1.72; o = ngon(x, CZ, r, 8); A.loft([[(a, 3.75, b) for a, b in o], [(a, 6.0, b) for a, b in o], [(x+(a-x)*1.07, 6.35, CZ+(b-CZ)*1.07) for a, b in o], [(x+(a-x)*1.07, 6.5, CZ+(b-CZ)*1.07) for a, b in o]], 'grey', caps=True); A.loft([[(a, 3.77, b) for a, b in o], [(s*8.9+(a-s*8.9)*.3, 2.85, CZ+(b-CZ)*.35) for a, b in o]][::-1], 'grey', caps=True); A.door(x, 4.3, CZ-r*.93, 'z-', .6, 1.4)
        A.stairs((s*6.0, MD(6, -46.6), -46.6), (s*5.2, y, -44.6), .6)
    for x, z in TT3: A.lathe([(1.62, 0), (1.62, .05), (1.55, .07), (0, .07)], x, y, z, 'y', 10, 'grey')
    # the house her fourth barbette stands in, under the same deck
    A.wall(both_([(6.75, -43.2), (4.55, -46.5), (2.85, -49.9), (1.5, -50.9)]), lo, y-.2, .05); A.wall([(-6.6, -43.2), (6.6, -43.2)], lo, y-.25, .05)
    for s in S_: rails(A, mir(s, [(4.55, -46.4), (2.9, -49.7)]), y, every=1.3); w = math.atan2(3.4, 1.7); [(A.push(T(s*lerp(4.6, 2.9, t), lo(4, -48)+.15, lerp(-46.5, -49.9, t)) @ RY(s*(pi/2+.47))), A.door(0, 0, 0, 'z+', .7, 1.55), A.pop()) for t in (.25,)]; buoy(A, s*3.45, 5.3, -48.95, s*(pi/2+.47))
    A.wall(both_([(4.4, -26.3), (1.5, -28.15)]), lo, y-.1, .05)


# ---- her mainmast and its crane --------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    M = P('Mainmast'); M.crease = 30; out.append(M); y0, F, H = 6.3, -40.1, 22.0; fz = lambda y: lerp(F, -40.55, (y-y0)/(H-y0)); lg = lambda s, y: Vector((s*lerp(2.3, .4, (y-y0)/(H-y0)), y, lerp(-42.85, -41.2, (y-y0)/(H-y0))))
    M.tube([(0, y0-.05, F), (0, H, fz(H))], .36, 20, 'grey'); M.rungs(.0, y0+4.8, H-.3, fz(16)+.36, 'z+', .42, .36, .14)
    for s in S_:
        M.tube([lg(s, y0-.05), lg(s, H)], .26, 16, 'grey')
        for a, b in ((6.5, 8.3), (8.3, 10.4)): M.beam((0, a, F), tuple(lg(s, b)), .1, .1, 'grey'); M.beam((0, b, F), tuple(lg(s, a)), .1, .1, 'grey'); M.beam((0, b, F), tuple(lg(s, b)), .2, .22, 'grey')
        M.beam((0, 6.5, F), tuple(lg(s, 6.5)), .2, .22, 'grey')
    for a, b in ((6.5, 8.3), (8.3, 10.4)): M.beam(tuple(lg(1, a)), tuple(lg(-1, b)), .1, .1, 'grey'); M.beam(tuple(lg(-1, a)), tuple(lg(1, b)), .1, .1, 'grey'); M.beam(tuple(lg(1, b)), tuple(lg(-1, b)), .2, .22, 'grey')
    M.prism([(-.5, F-.1), (.5, F-.1), (2.0, -42.75), (-2.0, -42.75)], 10.5, 10.62, 'grey'); [M.box(1.0, 1.1, .9, s*2.9, y0+.55, -43.0, .03, 'grey') for s in S_]
    # its stages, one over another
    for y, z0, z1, a in ((13.1, -40.6, -43.9, 1.05), (16.5, -40.7, -42.5, .75)):
        o = both_([(a*.9, z0), (a, z1+.7), (a*.55, z1)]); slab(M, o, y, .1, 'grey'); rails(M, both_([(a*.92, z1+1.0), (a*.9, z1+.7), (a*.5, z1+.08)]), y, every=.8, h=.9); [M.beam((s*a*.7, y-.25, z0), (s*a*.7, y-.25, z1+.6), .08, .3, 'grey') for s in S_]
    scope(M, 0, 13.1, -43.3, pi); lamp_(M, 0, 16.5, -42.0, pi) if False else None; M.rod((-1.1, 18.6, -41.3), (1.1, 18.6, -41.3), .05, 6, 'grey'); [M.lathe([(.1, 0), (.1, .25), (0, .3)], s*1.1, 18.6, -41.3, 'y', 10, 'brass') for s in S_]
    # the head: a star of stages, the tall box of the crane's sheaves, the topmast abaft it
    for a in (1.15, 2.15, 4.13, 5.13): M.prism([(.35*math.cos(a), -40.9-.35*math.sin(a)), (2.9*math.sin(a), -40.9+2.9*math.cos(a)*.75), (-.35*math.cos(a), -40.9+.35*math.sin(a))][::-1], H-.02, H+.08, 'grey')
    M.lathe([(.85, 0), (.85, .1), (0, .1)], 0, H, -40.9, 'y', 20, 'grey'); M.loft([[(x, y, z) for x, z in both_([(w, -40.35), (w, -41.45)])] for y, w in ((H+.05, .62), (25.75, .42))], 'grey', caps=True); M.loft([[(x, y, z) for x, z in both_([(w, -40.0), (w, -40.4)])] for y, w in ((H+.05, .45), (25.2, .32))], 'grey', caps=True)
    for y in (23.55, 24.8): M.box(.6, .62, .5, 0, y, -39.8, .03, 'grey'); [M.lathe([(.32, -.05), (.32, .05), (0, .05)], e, y, -39.5, 'x', 18, 'grey') for e in (-.15, .15)]
    z = -41.62; pole(M, (0, 22.0, -41.5), (0, 33.3, z-.05), lambda y: lerp(.24, .11, (y-22)/11.3)); M.rungs(0, 25.9, 32.8, z-.2, 'z-', .3, .34, .12); M.lathe([(.14, 0), (.14, .1), (0, .25)], 0, 33.25, z-.05, 'y', 12, 'grey')
    for s in S_:
        M.tube([(s*.1, 30.1, z), (s*1.1, 31.25, -39.5)], .07, 8, 'grey'); a, b = Vector((s*.2, 25.75, z)), Vector((s*3.6, 27.0, -44.45)); M.tube([a, b], .07, 8, 'grey'); M.rod((s*.15, 24.9, z), tuple(a+(b-a)*.25), .035, 6, 'grey'); M.lathe([(.07, 0), (.07, .2), (0, .25)], *b, 'y', 10, 'grey')
    M.tube([(0, 27.7, z), (0, 29.53, -44.1)], .075, 8, 'grey')
    # the jib: a boxed girder from the post's foot, then open lattice to its head
    M.lathe([(.4, 10.1), (1.05, 10.6), (1.3, 10.66), (1.3, 10.76), (0, 10.78)], 0, 0, F+.0, 'y', 10, 'grey'); k0, k1, k2 = Vector((0, 11.05, F+.7)), Vector((0, 13.0, -32.5)), Vector((0, 16.1, -21.2)); u = (k2-k0).normalized(); up = Vector((0, u.z, -u.y)); up = up if up.y > 0 else -up
    sec = lambda p, w, h: [tuple(p+Vector((a*w, 0, 0))+up*(b*h)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; D = (k2-k0).length
    for a in (-1, 1): M.loft([[tuple(Vector(p)+Vector((a*(.44+e), 0, 0))) for p in ((k0+up*-.12), (k0+up*.2), (k1+up*.36), (k1+up*-.36))] for e in ((0, .05) if a > 0 else (.05, 0))], 'grey', caps=True)
    for i in range(7): p = k0+(k1-k0)*((i+.6)/7); [M.lathe([(.09, .5), (0, .5)], p.x, p.y, p.z, 'x', 12, 'dark') for _ in (0,)]; M.beam(tuple(p+Vector((-.44, 0, 0))+up*.25), tuple(p+Vector((.44, 0, 0))+up*.25), .1, .08, 'grey')
    n = 17; R = [sec(k1+(k2-k1)*(i/n), lerp(.44, .2, i/n), lerp(.36, .17, i/n)) for i in range(n+1)]; [M.tube([r[k] for r in R], .055, 6, 'grey') for k in range(4)]
    for i in range(n):
        for k in range(4): M.rod(R[i][k], R[i][(k+1) % 4], .035, 5, 'grey'); M.rod(R[i][k if i % 2 else (k+1) % 4], R[i+1][(k+1) % 4 if i % 2 else k], .035, 5, 'grey')
    e = k2; M.box(.5, .3, .6, 0, e.y, e.z, .04, 'grey'); b = Vector((0, 18.3, -24.8)); [M.rod((x, y, -39.5), tuple(b+Vector((x*.3, 0, 0))), .022, 5, 'rail') for x, y in ((-.15, 24.9), (.15, 24.9), (0, 23.6))]; M.lathe([(.36, -.1), (.36, .1), (0, .1)], 0, b.y, b.z, 'x', 20, 'grey'); M.rod(tuple(b), tuple(e), .04, 6, 'grey'); [M.rod((x, e.y-.1, e.z+.1), (x, e.y-2.0, e.z+.1), .02, 5, 'rail') for x in (-.15, .15)]; M.lathe([(.28, -.08), (.28, .08), (0, .08)], 0, e.y-2.1, e.z+.1, 'x', 18, 'grey'); hook(M, 0, e.y-2.35, e.z+.1, 1.0)


def rigging(out):
    w = P('Rigging'); out.append(w); ln = lambda a, b, g=.3, n=10: w.tube([(lerp(a[0], b[0], t), lerp(a[1], b[1], t)-4*g*t*(1-t), lerp(a[2], b[2], t)) for t in [i/n for i in range(n+1)]], .012, 4, 'rail')
    for s in S_:
        ln((s*7.05, 26.7, 15.05), (s*1.1, 31.25, -39.5), .5); ln((s*4.4, 25.85, 15.0), (s*.3, 27.9, -41.6), .5); ln((s*3.6, 27.0, -44.45), (s*.35, MD(0, -99)+4.0, -99.5), 1.2); [ln((s*(.35+6.75*t), 24.45+2.24*t, 15.0), (s*(2.2+1.4*t), D2+.9, 18.2+.8*t), .05, 4) for t in (.35, .55, .75, .95)]
        ln((s*3.6, 27.0, -44.45), (s*.9, 13.9, -43.6), .1, 4); ln((s*7.05, 26.7, 15.05), (s*1.2, 9.2, 48.5), .8)
    ln((0, 25.2, 15.3), (.2, MD(0, 100)+2.4, 100.2), 1.6, 16); ln((0, 33.2, -41.7), (0, 29.5, -44.1), .05, 4); ln((0, 29.5, -44.1), (.3, MD(0, -99)+4.2, -100.3), 1.0, 14)
def stands(b): return []
