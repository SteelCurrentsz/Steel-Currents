"""Steel Currents: Naval Battles. The gunhouses the American Navy drew for its big ships after the war: the quadruple
16-inch, the twin 5-inch/54 in its round-shouldered box with a bubble over each layer's head, the twin 3-inch/50 under
its dome, and the plated towers they are steered from. z forward, x to port, y up."""
from usn_std import *


def notched(b, half, ys, lv, hw, zn, mat='grey'):
    """A shell of rings let up through the heights `lv`, open down its front and over its top between x = hw either side, back to z = zn, from the height ys up. half(y): its outline there, from its front (x = hw) round its port side to its middle aft."""
    R = []
    for y in lv:
        h = half(y); f = h[0][1]; inner = [(hw, zn)] if y > ys else [(hw, f-.002)]; q = inner+h+[(-x, z) for x, z in reversed(h) if x > .001]+[(-x, z) for x, z in inner]; R.append([(x, y, z) for x, z in q])
    n = len(R[0]); V = [p for r in R for p in r]; b.add(V, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j)[::-1] for i in range(len(R)-1) for j in range(n)], mat); b.add(R[-1], [tuple(range(n))[::-1]], mat); return R


def cupola(b, x, y, z, r=.5, h=.62, flaps=True):
    """A layer's bubble: its coaming, the clear dome in its frame, the blast flaps before it."""
    b.lathe([(r+.1, -.5), (r+.09, 0), (r+.02, h*.8), (r+.05, h*.84), (r+.05, h), (r, h+.02)], x, y, z, 'y', 26, 'grey'); b.lathe([(r, h), (r*.97, h+r*.3), (r*.84, h+r*.6), (r*.55, h+r*.86), (0, h+r)], x, y, z, 'y', 22, 'grey')
    b.cube(r*.9, r*.34, .05, x, y+h+r*.32, z+r*.9, 'glass'); [b.tube([(x+q*r*.5, y+h, z+r*.9), (x+q*r*.42, y+h+r*.62, z+r*.72), (x, y+h+r*1.04, z)], .018, 4, 'grey') for q in (-1, 1)]
    if flaps:
        for q in (-1, 1): b.push(T(x+q*r*.56, y+h*.78, z+r+.1) @ RY(q*.3) @ RX(-.35)); b.box(r*.8, .05, .52, 0, 0, .18, .01, 'grey'); b.box(.05, .3, .5, q*r*.4, -.13, .18, .01, 'grey'); b.pop()


def turret16v(b, g):
    """The quadruple 16-inch/50: the class's flat-plated house drawn out to four guns, its rear one long curve, the rangefinder's ends standing far out of its flanks, a ladder up its face between every two guns."""
    h = House(b, [(-7.25, 5.42), (.35, 6.45), (5.05, 5.45)], 5.05, 3.0, 2.95, under=1.6, point=1.35, bow=True); ringplate(b, 6.05); H = h.H
    h.dress(straps=(-4.4, -1.4, 1.9), rungs=(-5.0, 2.8), floats=(), sights=((1.2, 1.95), (.1, 1.1)), doors=(-6.4,), hatches=((2.9, -3.4), (4.3, -6.0)), vents=((3.6, -5.0), (1.2, -7.4)), scopes=((1.35, 1.7), (4.1, 1.6), (5.2, -.6)), joints=(1.0, -1.8, -4.6, -6.7), arms=(-5.9, 2.0, 1.85))
    GX = (-4.05, -1.35, 1.35, 4.05); h.ports(g, GX, 1.42, 17.7, 1.17)
    v1 = (H-.3)/math.cos(h.lean)
    for x in (-5.05, -2.7, 0, 2.7, 5.05):
        [b.tube([h.front(x+e, .06, .1), h.front(x+e, v1, .1)], .02, 5, 'rail') for e in (-.17, .17)]; [b.rod(h.front(x-.17, .25+.31*k, .1), h.front(x+.17, .25+.31*k, .1), .013, 4, 'rail') for k in range(int((v1-.3)/.31))]
    # the captain's cupola, her men's floats lashed on her roof, the nets' baskets on her rear
    b.box(1.1, .36, 1.0, 0, H+.22, -1.0, .06, 'grey'); b.cube(.6, .13, .02, 0, H+.28, -.49, 'glass'); [us.raft_flat(b, q*x, H+.26, -5.3, 1.35, 2.3, .17) for q in (1, -1) for x in (1.0, 2.65)]
    for q in (1, -1): b.push(T(q*2.7, 1.5, -8.32) @ RY(pi-q*.24)); b.box(2.1, .8, .34, 0, 0, .12, .04, 'grey'); b.box(1.9, .2, .3, 0, .46, .12, .06, 'canvas'); [b.cube(.04, .78, .05, e, 0, .3, 'grey') for e in (-.7, 0, .7)]; b.pop()
    return 1.42, 0.0


B54 = [(0, .9), (.225, .9), (.225, 1.75), (.2, 1.84), (.182, 3.0), (.165, 3.1), (.128, 5.7), (.142, 5.82), (.142, 5.98), (.13, 6.02), (.068, 6.02), (.064, 5.98), (.0635, 5.1), (0, 5.1)]


def five54d(b, g):
    """The twin 5-inch/54 in its enclosed mount: a box with every corner and shoulder rounded, a deep slot down its front where the guns rise about one drum, a bubble on either shoulder."""
    ty, tz, H = 1.78, .55, 3.12; W, F, B_, rc, hw, zn, R = 2.07, 2.12, -2.2, .85, .86, -.28, 1.05
    b.lathe([(0, 0), (2.12, 0), (2.12, .08), (1.86, .12), (1.86, .52), (0, .52)], ax='y', seg=48, mat='grey'); b.bolts(32, 2.03, 0, .08, 0, r=.026)
    def half(y):
        o = R-math.sqrt(max(0, R*R-max(0, y-(H-R))**2)) if y < H else R; o += .12*max(0, (.62-y)/.22); r = max(.2, rc-o*.4); w, f, a = W-o, F-o, B_+o; q = [(hw, f)]
        q += [(w-r+r*math.sin(t), f-r+r*math.cos(t)) for t in [pi/2*i/6 for i in range(7)]]+[(w-r+r*math.cos(t), a+r-r*math.sin(t)) for t in [pi/2*i/6 for i in range(7)]]
        return q+[((w-r)*u, a-.1*(1-u*u)) for u in (.66, .33, .001)]
    lv = [.4, .62, .92, .925, 1.5, H-R]+[H-R+R*math.sin(pi/2*t) for t in (.18, .36, .53, .69, .83, .93)]+[H-.004]; S = notched(b, half, .92, lv, hw, zn)
    b.tube([(x*1.004, .64, z*1.004) for x, z in half(.64)+[(-x, z) for x, z in reversed(half(.64)) if x > .01]], .03, 5, 'grey', closed=True)
    for q in (-1, 1):                                                                   # the rolled bar round the slot's edge, the bolts beside it
        e = [(q*(hw+.03), r[1][1]+0, r[1][2]+.02) for r in S[3:]]+[(q*(hw+.03), H+.02, zn)]; b.tube(e, .032, 6, 'grey')
        for k in range(9): r = S[3+k]; b.push(T(q*(hw+.14), r[1][1], r[1][2]+.004)); stud(b, 0, 0, 0, .02, .014); b.pop()
        with b.at(T(q*W, .75, -.55) @ RY(q*pi/2)): b.door(0, 0, 0, 'z+', .66, 1.32)
        for z, y, w_, h_ in ((1.02, 1.35, .5, .42), (-1.45, 1.75, .44, .5)):
            with b.at(T(q*W, y, z) @ RY(q*pi/2)): uf.lid(b, w_, h_, .04, ((q, .1), (q, -.1)), -q)
        for k in range(6): b.tube([(q*(W-.02), .75+.32*k, .24), (q*(W+.12), .75+.32*k, .24), (q*(W+.12), .75+.32*k, .58), (q*(W-.02), .75+.32*k, .58)], .014, 4, 'rail')
        for a0, y in ((.62, 1.0), (.62, 1.95)): b.tube([(q*.35, y, B_-.0), (q*.35, y, B_-.16), (q*1.25, y, B_-.13), (q*1.25, y, B_+.02)], .015, 5, 'rail')
        with b.at(T(q*.72, 1.42, B_-.06) @ RY(pi)): uf.lid(b, .72, .92, .045, ((q, .26), (q, -.26)), -q)
        cupola(b, q*1.42, H-.42, .38); b.tube([(q*.95, H-.02, -1.35), (q*.95, H+.2, -1.3), (q*1.5, H-.1, -1.3), (q*1.5, H-.36, -1.3)], .016, 5, 'rail')
        b.box(.3, .24, .34, q*(W+.1), 2.02, 1.2, .04, 'grey'); b.cube(.16, .12, .02, q*(W+.1), 2.04, 1.38, 'glass')
        with b.at(T(q*(hw+.55), 1.15, F) @ RX(0)): b.box(.44, .5, .12, 0, 0, .04, .03, 'grey'); b.cube(.3, .06, .02, 0, .08, .11, 'dark')
    b.lathe([(.36, 0), (.35, .1), (.24, .26), (0, .33)], 0, H-.02, -.85, 'y', 20, 'grey'); b.lathe([(.13, 0), (.13, .2), (.22, .22), (.22, .32), (0, .36)], .3, H-.03, -1.02+.2 if 0 else -.45, 'y', 12, 'grey') if 0 else None
    b.push(T(0, 1.0, B_-.12) @ RY(pi)); louvre(b, .5, .5, 5); b.pop()
    # the drum the pair rise on, its slides, the hydraulic gear under them
    g.lathe([(0, -hw+.02), (.98, -hw+.02), (1.0, -hw+.05), (1.0, hw-.05), (.98, hw-.02), (0, hw-.02)], 0, ty, tz-.35, 'x', 40, 'grey'); [g.tube([(e, ty+1.005*math.cos(a), tz-.35+1.005*math.sin(a)) for a in [2*pi*k/28 for k in range(28)]], .018, 4, 'grey', closed=True) for e in (-.62, 0, .62)]; b.cube(1.68, .04, .9, 0, .96, 1.45, 'dark')
    for x in (-.42, .42):
        g.box(.46, .5, .95, x, ty+.02, tz+.8, .05, 'grey'); [g.cyl(.07, .9, x+e, ty+.3, tz+.85, 'z', 10, .014, 'grey') for e in (-.12, .12)]; g.box(.2, .2, .6, x, ty-.36, tz+.75, .03, 'grey'); g.lathe(B54, x, ty, tz, 'z', 20, 'gun')
    g.box(.3, .16, .5, 0, ty+.62, tz+.55, .03, 'grey')
    return ty, tz


def three50d(b, g):
    """The twin 3-inch/50 under its dome: a plated skirt drawn in to a round crown, open from its breast over its top, a cut-cornered blister with its blast flaps on either brow."""
    ty, tz, H = 1.74, .15, 2.86; hw, zn = .56, -.62; P_ = table([(.18, 2.02), (.3, 2.2), (.9, 2.17), (1.4, 2.06), (1.85, 1.86), (2.2, 1.6), (2.5, 1.28), (2.7, .98), (2.8, .8), (3.2, .5)]); n = 22
    b.lathe([(0, 0), (1.95, 0), (1.95, .08), (1.78, .12), (1.78, .3), (0, .3)], ax='y', seg=48, mat='grey'); b.bolts(30, 1.87, 0, .08, 0, r=.024)
    def half(y): r = P_(y); a0 = math.asin(hw/r); return [(r*math.sin(a), r*math.cos(a)) for a in [lerp(a0, pi, i/n) for i in range(n)]]+[(.001, -r)]
    lv = [.18, .3, .88, .885, 1.15, 1.4, 1.62, 1.85, 2.03, 2.2, 2.36, 2.5, 2.62, 2.72, H-.02]; S = notched(b, half, .88, lv, hw, zn)
    b.tube([(2.19*math.sin(a), .33, 2.19*math.cos(a)) for a in [2*pi*k/44 for k in range(44)]], .03, 5, 'grey', closed=True); b.tube([(P_(1.4)*1.004*math.sin(a), 1.4, P_(1.4)*1.004*math.cos(a)) for a in [lerp(.32, 2*pi-.32, k/40) for k in range(41)]], .014, 4, 'grey')
    for q in (-1, 1):
        b.tube([(q*(hw+.03), r[1][1], r[1][2]+.02) for r in S[3:]]+[(q*(hw+.03), H, zn)], .03, 6, 'grey'); [(b.push(T(q*(hw+.13), S[3+k][1][1], S[3+k][1][2]-.01)), stud(b, 0, 0, 0, .018, .014), b.pop()) for k in range(0, 9)]
        for a in (.75, 1.45, 2.15, 2.8):                                                        # the butts of her plates
            b.tube([((P_(y)+.004)*math.sin(q*a), y, (P_(y)+.004)*math.cos(q*a)) for y in lv[1:-1:2]], .016, 4, 'grey')
        with b.at(T(2.15*math.sin(q*1.8), .42, 2.15*math.cos(1.8)) @ RY(q*1.8) @ RX(-.06)): b.door(0, 0, 0, 'z+', .62, 1.3)
        for a in (.95, 1.25): b.push(T(2.19*math.sin(q*a), .72, 2.19*math.cos(a)) @ RY(q*a)); b.box(.22, .2, .14, 0, 0, .04, .02, 'grey'); b.pop()
        with b.at(T(2.0*math.sin(q*2.55), 1.35, 2.0*math.cos(2.55)) @ RY(q*2.55) @ RX(-.22)): b.rungs(0, -1.0, .8, .0, 'z+', .36, .3, .12)
        # the blister on her brow: six plates, its window, its flaps
        x, z = q*1.02, .5; o = [(-.42, -.62), (.42, -.62), (.5, .1), (.34, .52), (-.34, .52), (-.5, .1)]; r = lambda y, k, d=0.0: [(x+a*k, y, z+c*k+d) for a, c in o]; b.loft([r(1.7, 1.12, .1), r(2.45, 1.04, .02), r(2.86, .9, -.04), r(3.06, .52, -.1)], 'grey'); b.cube(.44, .22, .03, x, 2.62, z+.5, 'glass'); [b.cube(.03, .2, .3, x+e*.47, 2.62, z+.12, 'glass') for e in (-1, 1)]
        for e in (-1, 1): b.push(T(x+e*.36, 2.42, z+.62) @ RY(e*.35) @ RX(.3)); b.box(.42, .5, .05, 0, 0, .06, .01, 'grey'); [b.cyl(.022, .1, e*-.2, v, .1, 'y', 6, .004, 'dark') for v in (-.16, .16)]; b.pop()
    b.push(T(0, 1.25, -2.16) @ RY(pi) @ RX(-.08)); uf.lid(b, 1.0, .9, .045, ((1, .25), (1, -.25)), -1); b.pop(); b.push(T(0, 2.1, -1.74) @ RY(pi) @ RX(-.62)); louvre(b, .8, .36, 4); b.pop(); [b.lathe([(.13, 0), (.13, .12), (.2, .15), (.2, .24), (0, .3)], q*.42, H-.12, -.86, 'y', 12, 'grey') for q in (-1, 1)]
    b.cube(1.1, .03, 1.2, 0, .9, 1.4, 'dark'); b.box(1.06, 1.5, .1, 0, 1.7, zn+.02, .01, 'dark')
    g.cyl(.62, 1.04, 0, ty, tz-.15, 'x', 30, .03, 'grey')
    for x in (-.27, .27): g.box(.3, .4, 1.1, x, ty, tz+.45, .04, 'grey'); g.cyl(.065, .9, x, ty+.24, tz+.6, 'z', 10, .012, 'grey'); g.lathe([(0, .8), (.15, .8), (.15, 1.5), (.12, 1.56), (.105, 1.9), (.125, 1.92), (.125, 2.1), (.095, 2.14), (.072, 3.5), (.092, 3.56), (.092, 3.72), (.078, 3.75), (.04, 3.75), (.038, 3.3), (0, 3.3)], x, ty, tz, 'z', 18, 'gun')
    return ty, tz


def plated_tower(p, z, lv, sg=(1, -1), laps=(), n=5):
    """A tower of flat plates on a rounded plan, its corners' radius and its breadths falling from height to height: lv (y, half breadth, z aft, z forward, corner radius)."""
    def ring(q):
        y, w, a, f, r = q; h = [(w-r+r*math.sin(t), a+r-r*math.cos(t)) for t in [pi/2*i/n for i in range(n+1)]]+[(w-r+r*math.cos(t), f-r+r*math.sin(t)) for t in [pi/2*i/n for i in range(n+1)]]; return [(x, y, z+c) for x, c in h]+[(-x, y, z+c) for x, c in reversed(h)]
    at = lambda y: next(tuple(lerp(u, v, (y-a[0])/(b[0]-a[0])) for u, v in zip(a, b)) for a, b in zip(lv, lv[1:]) if y <= b[0]+1e-6 or b is lv[-1]); p.loft([ring(q)[::-1] for q in lv], 'grey'); [p.tube([(x*1.004, y, z+(c-z)*1.004) for x, y, c in ring(at(y))], .022, 4, 'grey', closed=True) for y in laps]
    for y0, y1 in zip([q[0] for q in lv], [q[0] for q in lv][1:]):
        a, b = at(y0+.02), at(y1-.02)
        for s in sg:
            for u in (.24, .5, .76): p.beam((s*(a[1]+.004), y0+.05, z+lerp(a[2]+a[4], a[3]-a[4], u)), (s*(b[1]+.004), y1-.05, z+lerp(b[2]+b[4], b[3]-b[4], u)), .014, .1, 'grey')
        for f, k in ((3, 1), (2, -1)): p.beam((0, y0+.05, z+a[f]+k*.004), (0, y1-.05, z+b[f]+k*.004), .1, .014, 'grey') if a[1] > 1 else None
    return at


KINDS = {'t406v4': (turret16v, 4), 's54d': (five54d, 2), 'dp76d': (three50d, 2)}
