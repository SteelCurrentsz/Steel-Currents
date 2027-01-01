"""The Sovetsky Soyuz's works abaft her bridge, traced as soyuz_bridge.py is: her two funnels and the trunk between them and the tower, the after tower that
hangs over its walk before the second funnel, the four legs of her mainmast, the cranes. Every corner was taken off three pictures of a model of her at once."""
from soyuz_bridge import *
import soyuz_bridge as sb_

FZ, AZ = -10.8, -41.0                                                                     # the middles of her funnels
AW, TD, HR, GY = 13.9, 20.05, 21.9, 17.8                                                  # the walk round her after tower, its top deck, the roof of the house on it, the wings
BD, MD, TK = 10.6, 12.3, 15.02                                                            # her boat deck, the higher deck abaft it, the head of the trunk
MAST = [((1.58, -29.55), (.23, -31.65)), ((5.39, -36.64), (1.24, -33.76))]                # where her mast's legs stand at 12 m, and at 26
SC = lambda k: Matrix.Scale(k, 4)
leg = lambda k, y: tuple(lerp(a, b, (y-12)/14) for a, b in zip(*MAST[k]))
def edge(A, o, y, r=.09, closed=False, mat='white'): A.tube([(x, y, z) for x, z in o], r, 8, mat, closed=closed)
def deck_(A, o, y, th=.14, mat='lino', rim=.09, skirt=None): A.prism(o, y-th, y, 'grey', top=False); A.prism(o, y-.01, y, mat, bottom=False); edge(A, o, y-th/2, rim, True, skirt or 'white')


# ---- a funnel -----------------------------------------------------------------------------------------------------------------------------------
class Stack:
    """Round, leaning a little aft: a smooth grey body, a dark band under its cap, the cap a black roll flaring out and in again, the mouth wide open in it."""
    def __init__(k, A, r, c0, c1, y0, yw, out, n=72):
        k.A, k.r, k.c0, k.c1, k.y0, k.yw = A, r, c0, c1, y0, yw; R = k.ring; f = lambda v: lerp(0, out, v)
        A.loft([R(y0, r+.05), R(y0+.06, r)]+[R(lerp(y0+.06, yw-1.15, i/6), r) for i in range(1, 7)], 'grey', caps=False); A.loft([R(yw-1.15, r), R(yw-.55, r)], 'dark', caps=False)
        A.loft([R(yw-.6, r), R(yw-.58, r+f(.22)), R(yw-.5, r+f(.36)), R(yw-.38, r+f(.42)), R(yw-.3, r+f(.62)), R(yw-.12, r+f(.94)), R(yw, r+f(1)), R(yw+.1, r+f(.95)), R(yw+.3, r+f(.5)), R(yw+.46, r+f(.12)), R(yw+.56, r-.06), R(yw+.57, r-.14), R(yw+.5, r-.2), R(yw+.3, r-.24), R(yw-.9, r-.3), R(yw-.9, .05)], 'black', caps=False)
        A.tube(R(yw+.24, r-.24), .035, 5, 'black', closed=True); N = 16
        for i in range(N): A.rod(R(yw-.3, r+f(.64), 64)[i*4], (R(yw-.3, r+f(.64)+.02, 64)[i*4][0], yw-.42, R(yw-.3, r+f(.64)+.02, 64)[i*4][2]), .02, 4, 'dark')      # the short stiffeners under the roll
        e = R(yw+.3, r-.24, 48); t = (0, yw+.5, k.c(yw)); [A.tube([e[i], tuple(lerp(u, v, .5)+(.07 if j == 1 else 0) for j, (u, v) in enumerate(zip(e[i], t))), t], .02, 4, 'dark') for i in range(0, 48, 6)]
        q = R(yw+.6, r+f(.35), 48); A.tube(q, .022, 5, 'black', closed=True); [A.rod(R(yw+.2, r+f(.62), 48)[i], q[i], .018, 4, 'black') for i in range(0, 48, 3)]                       # a rail of wire standing on the cap
    def c(k, y): return lerp(k.c0, k.c1, (y-k.y0)/(k.yw-k.y0))
    def at(k, a, y, d=0): return ((k.r+d)*math.sin(a), y, k.c(y)+(k.r+d)*math.cos(a))
    def ring(k, y, R, n=72): return [(R*math.sin(a), y, k.c(y)+R*math.cos(a)) for a in [2*pi*i/n for i in range(n)]]
    def on(k, a, y): return T(*k.at(a, y)) @ RY(a)
    def grab(k, a, b, y, d=.13):
        """A length of handrail held off her plate."""
        m = max(2, round(abs(b-a)*k.r/.5)); k.A.tube([k.at(a, y, -.01)]+[k.at(lerp(a, b, i/m), y, d) for i in range(m+1)]+[k.at(b, y, -.01)], .026, 5, 'rail'); [k.A.rod(k.at(lerp(a, b, i/m), y, -.01), k.at(lerp(a, b, i/m), y, d), .018, 4, 'rail') for i in range(2, m, 3)]
    def rungs(k, a, y0, y1, w=.4, step=.38):
        h = w/2/k.r
        for i in range(int((y1-y0)/step)+1): y = y0+step*i; k.A.tube([k.at(a-h, y, -.01), k.at(a-h, y, .12), k.at(a+h, y, .12), k.at(a+h, y, -.01)], .017, 4, 'rail')
    def ladder(k, a, y0, y1, w=.4):
        h = w/2/k.r; [k.A.tube([k.at(a+s*h, y, .1) for y in (y0, y1)], .02, 4, 'grey') for s in SX]; [k.A.rod(k.at(a-h, y0+.33*i, .1), k.at(a+h, y0+.33*i, .1), .014, 4, 'grey') for i in range(int((y1-y0)/.33)+1)]; [k.A.rod(k.at(a+s*h, y, -.01), k.at(a+s*h, y, .1), .016, 4, 'grey') for s in SX for y in (y0+.2, (y0+y1)/2, y1-.2)]
    def pipe(k, pts, R, mat='grey'): k.A.tube([k.at(a, y, d) for a, y, d in pts], R, 10, mat)
    def clip(k, a, y, R):
        k.A.push(k.on(a, y)); k.A.box(R*2+.24, .07, .05, 0, 0, .03, .01, 'brass'); k.A.tube([(-R-.05, 0, .03), (-R-.03, 0, R*1.6+.05), (0, 0, R*2.3+.06), (R+.03, 0, R*1.6+.05), (R+.05, 0, .03)], .022, 5, 'brass'); k.A.pop()


def funnels(out):
    A = P('Funnels'); out.append(A); A.crease = 34; S = Stack(A, 3.85, FZ+.25, FZ-.05, TK, 22.58, .76)
    for s in SX:
        # two exhausts up her fore quarter, bent in under the cap; the inner one jogs across the corner of the trunk and goes on down to the deck below
        S.pipe([(s*.7, 21.55, -.1), (s*.68, 21.3, .09), (s*.68, 20.7, .12), (s*.72, 17.8, .12), (s*.755, 16.35, .12)], .115); S.pipe([(s*.83, 21.55, -.1), (s*.81, 21.3, .09), (s*.81, 20.7, .12), (s*.85, 17.8, .12), (s*.89, 15.3, .12)], .115)
        a = S.at(s*.755, 16.35, .12); A.tube([a, (s*2.62, 15.85, -7.75), (s*2.52, 15.35, -7.0), (s*2.7, 15.12, -6.3), (s*2.95, 14.9, -6.02), (s*3.0, 12.6, -5.98), (s*3.2, 12.3, -5.6), (s*4.9, 12.28, -3.55), (s*5.1, 12.1, -3.45), (s*5.3, 8.8, -3.05)], .115, 10, 'grey')
        b = S.at(s*.89, 15.3, .12); A.tube([b, (s*3.7, 15.14, -7.6), (s*4.52, 15.1, -6.62), (s*4.64, 14.85, -6.5), (s*4.72, BD, -6.56)], .115, 10, 'grey')
        for y in (20.4, 16.35): S.clip(s*(.68+.01*(21-y)), y, .115); S.clip(s*(.81+.011*(21-y)), y, .115)
        S.grab(s*.02, s*.84, 21.77); S.grab(s*1.24, s*1.9, 21.79); S.grab(s*.0+.01*s, s*.6, 20.58); S.grab(s*2.2, s*2.9, 21.77)
        S.ladder(s*1.09, 15.15, 20.4, .36)
        # the lookout's perch on her side: a plate with its corners cut, a rail, a shaded lamp
        o = [S.at(s*1.24, 20, -.02)[::2], (s*4.67, -9.5), (s*4.88, -10.55), (s*4.72, -11.85), S.at(s*1.86, 20, -.02)[::2]]; y = 20.15; A.prism(o, y-.1, y, 'grey'); rail_(A, o[1:4], y, .95, 2, 1.0); A.tube([(x, y-.05, z) for x, z in o[1:4]], .05, 6, 'grey')
        A.push(S.on(s*1.52, 0)); A.side([(0, y-.1), (.75, y-.1), (0, y-.62)], .07, -.25, mat='grey'); A.side([(0, y-.1), (.75, y-.1), (0, y-.62)], .07, .3, mat='grey'); A.pop()
        x, z = s*4.25, -10.0; A.lathe([(.05, 0), (.05, .4), (.13, .42), (.13, .5), (.2, .55), (.2, 1.25), (.17, 1.27), (0, 1.27)], x, y, z, 'y', 16, 'grey')
        S.pipe([(s*1.56, 20.04, .06), (s*1.58, 19.0, .06), (s*1.66, TK, .06)], .045, 'white'); S.clip(s*1.58, 19.0, .05)
        S.pipe([(s*1.57, 19.3, .06), (s*1.6, 18.0, .06)], .08)
    S.rungs(-.1, 15.6, 22.0, .42, .74)
    # the dark waste pipe up her starboard side, its head bent in under the cap
    S.pipe([(-1.02, 21.95, -.1), (-1.0, 21.75, .22), (-.98, 21.2, .3), (-.98, 16.3, .3), (-.98, 15.9, .2), (-.98, 15.7, -.1)], .15, 'dark'); S.clip(-.98, 17.0, .15)
    # the trunk: upright plates, her after part as broad as the funnel, a narrower neck running forward from it to the tower
    K = [(0, -6.05), (1.98, -6.05), (4.46, -6.3), (4.52, -7.8), (4.84, -11.9), (5.0, -14.15), (4.2, -14.9), (0, -14.9)]; N = [(1.7, 1.2), (1.72, -6.2)]
    A.prism(mirror(K[1:-1]), BD-.4, TK, 'grey', bottom=False); A.prism(mirror(N), BD-.2, TK, 'grey', bottom=False)
    for s in SX:
        A.tube([(s*x, TK-.02, z) for x, z in K[1:-1]], .035, 5, 'grey')
        put(A, at_(K[2:5], 4.55, 11.95, -6.95, s), lambda: buoy(A, .36)); A.push(at_(K[2:5], 4.6, 0, -8.05, s)); A.rungs(0, BD+.2, TK-.1, 0, 'z+', .36, .34, .12); A.pop()
        a, b = (s*4.84, 11.75, -8.6), (s*4.98, 11.75, -10.9); A.tube([a, b], .018, 4, 'rail'); [A.rod((s*(lerp(4.62, 4.76, t)), 11.75, lerp(-8.6, -10.9, t)), tuple(lerp(u, v, t) for u, v in zip(a, b)), .018, 4, 'rail') for t in (0, .33, .67, 1)]
        # the low house beside the neck, the step from her boat deck up to it
        o = [(s*1.7, .9), (s*5.25, .9), (s*5.1, -2.0), (s*4.82, -4.1), (s*4.6, -6.15), (s*1.7, -6.1)]; A.prism(o, U(5, -3)-.3, 12.2, 'grey', bottom=False); A.tube([(x, 12.2, z) for x, z in o[1:5]], .035, 5, 'grey')
        A.push(at_([(4.82, -4.1), (4.6, -6.15)], 4.75, 0, -5.55, s)); A.rungs(0, BD+.35, 12.1, 0, 'z+', .34, .4, .12); A.pop(); [A.tube([(s*(4.2+.02*i), 12.2, -5.2-.45*i), (s*(4.2+.02*i), 12.32, -5.2-.45*i), (s*(4.5+.02*i), 12.32, -5.2-.45*i), (s*(4.5+.02*i), 12.2, -5.2-.45*i)], .03, 5, 'dark') for i in (0, 1)]
    B = Stack(A, 2.6, AZ+.3, AZ+.25, AW-.1, 22.55, .5)
    for s in SX:
        B.grab(s*.5, s*1.3, 21.77); B.grab(s*1.45, s*2.2, 21.77); B.grab(s*1.5, s*2.6, 20.75); B.ladder(s*2.45, AW+.2, 20.9, .34)
        B.pipe([(s*2.02, 21.5, -.1), (s*2.0, 21.25, .09), (s*2.0, AW, .09)], .1); [B.clip(s*2.0, y, .1) for y in (20.6, 17.2)]; B.pipe([(s*2.72, 21.5, -.1), (s*2.7, 21.25, .09), (s*2.7, AW, .09)], .12, 'dark'); [B.clip(s*2.7, y, .12) for y in (20.2, 16.6)]


# ---- her after tower ------------------------------------------------------------------------------------------------------------------------------
TW = [(0, -31.98), (1.5, -31.98), (2.18, -33.05), (2.75, -33.8), (3.31, -34.54), (3.8, -35.4), (4.25, -36.75), (4.32, -37.4), (4.15, -37.95), (3.6, -38.4), (2.0, -39.0)]
HS = [(0, -33.1), (1.15, -33.1), (1.2, -36.4), (1.2, -39.2)]
WK = [(0, -31.45), (.3, -31.5), (.95, -32.35), (1.5, -33.25), (2.5, -35.0), (3.5, -36.75), (4.55, -38.55), (5.55, -40.35), (6.0, -41.3), (5.85, -42.45), (5.3, -43.2), (4.0, -44.6), (0, -44.6)]
WG_ = [(1.5, -32.2), (2.8, -32.2), (5.1, -32.15), (5.5, -32.35), (5.66, -32.9), (5.6, -33.7), (5.35, -34.5), (4.9, -35.3), (4.4, -35.85), (3.9, -35.9), (3.0, -34.3), (2.0, -32.9)]
def after_tower(out, ends):
    """`ends` draws what stands abaft the second funnel; the tower is drawn here."""
    ends(out); A = P('After_Tower'); out.append(A); A.crease = 30; o = mirror(TW[1:]); ft = 15.8
    # the walk and the walls under it
    w = [(.9, -32.9), (2.0, -35.0), (4.0, -38.6), (4.6, -40.4), (4.5, -44.6)]; A.prism(mirror(w), BD-.1, AW-.1, 'grey', top=False, bottom=False); deck_(A, mirror(WK[1:-1]), AW, .2, rim=.13)
    for s in SX:
        q = [(s*x, z) for x, z in WK[1:4]]; g = [(s*x, z) for x, z in WK[5:12]]; rail_(A, q, AW, .95, 2, .8); rail_(A, [(s*1.95, -34.05)]+g, AW, .95, 2, 1.25); A.tube([(s*1.5, AW+.95, -33.25), (s*1.66, AW+.93, -33.45), (s*1.72, AW+.75, -33.4), (s*1.75, AW-.1, -33.3)], .022, 5, 'rail'); A.tube([(s*1.95, AW+.95, -34.05), (s*2.05, AW+.93, -34.0), (s*2.12, AW+.75, -33.95), (s*2.15, AW-.1, -33.85)], .022, 5, 'rail')
        A.stairs((s*2.42, MD, -33.1), (s*1.84, AW, -33.72), .58)
    # the block that hangs out over the walk before her funnel: flat plates, sharp corners
    A.prism(o, ft, TD-.1, 'grey', top=False); deck_(A, o, TD, .14, rim=.075, skirt='grey')
    for s in SX:
        r = [(s*x, z) for x, z in TW[1:10]]; rail_(A, r, TD, .95, 2, 1.1)
        put(A, at_(TW, 2.38, 17.14, -33.24, s), lambda: scut(A, .2)); put(A, at_(TW, 2.48, GY+.02, -33.38, s), lambda: door_(A, .64, 1.62)); put(A, at_(TW, 2.82, 18.67, -33.85, s), lambda: A.front([(-.45, -.3), (.45, -.3), (.45, .3), (-.45, .3)], .03, .015, mat='grey'))
        # a wing each side for her signal lamps, two thirds of the way up (the lamps are the game's own: build/bridges/seatfix.txt)
        f = [(s*x, z) for x, z in WG_]; deck_(A, f, GY, .16, rim=.085, skirt='grey'); rail_(A, f[1:9], GY, .95, 2, 1.1)
        A.tube([(s*4.3, AW, -38.2), (s*4.42, 19.0, -38.4), (s*4.44, 22.7, -38.5)], .08, 8, 'dark')
    # the small house on top of it, round whose walls her mast's legs come down
    h = mirror(HS[1:]); A.prism(h, TD-.02, HR-.06, 'grey', top=False, bottom=False); deck_(A, h, HR, .12, rim=.05, skirt='grey'); rail_(A, [(1.1, -34.8), (1.1, -38.6)], HR, .9, 2, 1.0); rail_(A, [(-1.1, -34.8), (-1.1, -38.6)], HR, .9, 2, 1.0)
    for s in SX: put(A, at_(HS, 1.18, 21.45, -35.0, s), lambda: scut(A, .2)); put(A, at_(HS, 1.15, TD+.08, -34.0, s), lambda: (A.front(rrect(-.3, 0, .3, 1.5, .1, 4), .05, .025, mat='grey'), A.box(.1, .7, .06, 0, .85, .06, .01, 'grey')))
    A.lathe([(.36, 0), (.36, .06), (.31, .1), (.27, 1.0), (.3, 1.02), (.3, 1.12), (.33, 1.14), (.33, 1.5), (.28, 1.56), (0, 1.58)], .15, HR, -33.55, 'y', 20, 'grey'); A.lathe([(.335, 1.16), (.335, 1.48)], .15, HR, -33.55, 'y', 20, 'dark'); [A.box(.09, .16, .09, .15+q*.25, HR+1.63, -33.55, .02, 'grey') for q in SX]
    # her mainmast: four legs, a box of plates where they meet, a long top lying fore and aft on it, the pole above
    M = P('Mainmast'); out.append(M); M.crease = 30; hy = 27.2; f = {0: MD, 1: MD}
    for s in SX:
        for k, r in ((0, .3), (1, .31)): a, b = leg(k, f[k]), leg(k, hy+.2); M.tube([(s*a[0], f[k], a[1]), (s*b[0], hy+.2, b[1])], r, 20, 'grey'); M.lathe([(.58, 0), (.58, .1), (.42, .14), (.36, .3)], s*a[0], f[k], a[1], 'y', 22, 'grey')
    q = [(.42, -31.35), (.55, -31.5), (1.5, -33.5), (1.5, -34.0), (1.25, -34.15)]; M.prism(mirror(q), hy, 27.78, 'grey'); e = [(.3, -30.45), (.55, -30.75), (.8, -32.0), (.9, -33.6), (.72, -35.6), (.4, -36.45), (.2, -36.6)]; M.loft([[(x*.8, 27.72, -33.5+(z+33.5)*.86) for x, z in mirror(e)], [(x, 27.9, z) for x, z in mirror(e)], [(x, 28.0, z) for x, z in mirror(e)]], 'grey'); M.prism(mirror([(x*.94, -33.5+(z+33.5)*.97) for x, z in e]), 28.0, 28.02, 'lino')
    for s in SX: rail_(M, [(s*x, z) for x, z in e], 28.0, .85, 3, .9)
    rail_(M, [(-.3, -30.45), (.3, -30.45)], 28.0, .85, 3, .9); rail_(M, [(-.2, -36.6), (.2, -36.6)], 28.0, .85, 3, .9)
    z = lambda y: lerp(-33.0, -33.22, (y-26)/10); M.tube([(0, 27.7, z(27.7)), (0, 29.55, z(29.55))], .26, 16, 'grey'); M.lathe([(.27, -.12), (.33, -.06), (.33, .2), (.27, .28)], 0, 29.55, z(29.5), 'y', 20, 'grey'); pole_(M, 29.6, 43.3, z)
    M.rod((0, 29.8, z(29.8)-.2), (0, 31.95, -37.5), .055, 8, 'grey'); M.box(.16, .3, .5, 0, 31.95, -37.55, .03, 'dark'); M.rod((0, 31.9, -37.6), (0, 28.3, -36.5), .012, 4, 'rail'); M.box(.22, .5, .2, .0, 32.6, z(32.6)-.3, .03, 'dark')
    # her lower yard: a round spar with a second bar hung close under it on short rods
    for s in SX:
        M.tube([(s*.4, 27.72, -33.2), (s*4.5, 27.77, -33.2)], .085, 10, 'grey'); lo = lambda x: lerp(27.12, 27.48, (x-1.2)/3.15); M.tube([(s*x, lo(x), -33.2) for x in (1.2, 4.35)], .045, 6, 'grey'); [M.rod((s*x, 27.74, -33.2), (s*x, lo(x), -33.2), .045, 6, 'grey') for x in (1.75, 2.21, 2.53, 2.91, 3.29, 3.7, 4.05, 4.35)]
        for x in (2.21, 2.53, 2.91, 3.29): M.rod((s*x, lo(x), -33.2), (s*2.72, 18.7, -32.5), .02, 4, 'rail')
    y = 37.1; M.tube([(-4.1, y, z(y)+.2), (4.1, y, z(y)+.2)], .075, 8, 'grey'); M.box(.3, .22, .3, 0, y, z(y)+.1, .03, 'grey')


def pole_(M, y0, y1, z):
    n = 10; R = lambda t: lerp(.25, .07, t); M.loft([[(R(i/n)*math.sin(a), lerp(y0, y1, i/n), z(lerp(y0, y1, i/n))+R(i/n)*math.cos(a)) for a in [2*pi*j/16 for j in range(16)]] for i in range(n+1)], 'grey')


# ---- her cranes -----------------------------------------------------------------------------------------------------------------------------------
TIP = (5.4, 17.46, -17.35)
def crane(out, s, U):
    """Four legs and a cross in each bay, level frames between, on a round house; the jib laid down forward over the boats, the falls led to its end."""
    C = P('Crane_'+('P' if s > 0 else 'S')); out.append(C); x, z = 6.4, -30.7; y0, y1 = 12.75, 20.6; C.lathe([(1.42, 0), (1.42, y0-MD-.06), (1.36, y0-MD), (0, y0-MD)], s*x, MD, z, 'y', 40, 'grey')
    h = lambda y: lerp(.86, .34, (y-y0)/(y1-y0)); K = ((1, 1), (1, -1), (-1, -1), (-1, 1)); p = lambda k, y: (s*x+K[k % 4][0]*h(y), y, z+K[k % 4][1]*h(y)); Y = (y0, 14.5, 16.4, 18.1, y1)
    for k in range(4): C.rod(p(k, y0), p(k, y1), .075, 8, 'grey'); C.box(.3, .12, .3, p(k, y0)[0], y0+.06, p(k, y0)[2], .02, 'grey')
    for a, b in zip(Y, Y[1:]):
        if b < y1: [C.rod(p(k, b), p(k+1, b), .05, 6, 'grey') for k in range(4)]
        for k in range(4): C.rod(p(k, a), p(k+1, b), .032, 5, 'grey'); C.rod(p(k+1, a), p(k, b), .032, 5, 'grey')
    C.box(.95, .2, .95, s*x, y1+.08, z, .03, 'grey'); [C.beam((s*x+q*.36, y1+.1, z), (s*x+q*.36, y1+.62, z), .07, .42, 'grey') for q in SX]; [C.lathe([(.33, -.06), (.33, .06), (0, .07)], s*x+q*.17, y1+.48, z, 'x', 20, 'dark') for q in SX]; C.lathe([(.3, -.42), (.3, .42), (0, .42)], s*x, y0+.5, z-.2, 'x', 18, 'white'); [C.box(.09, .62, .46, s*x+q*.46, y0+.3, z-.2, .02, 'grey') for q in SX]
    a, b = Vector((s*x, y0+.55, z+.75)), Vector((s*TIP[0], TIP[1], TIP[2])); d = b-a; n = d.normalized(); u = Vector((1, 0, 0)); u = (u-n*u.dot(n)).normalized(); v = n.cross(u); v = v if v.y > 0 else -v; N = 12; wd = lambda t: lerp(.42, .2, t); G = [[a+d*(i/N)+u*(q*wd(i/N)*.8)+v*(r*wd(i/N)) for q, r in ((1, 1), (1, -1), (-1, -1), (-1, 1))] for i in range(N+1)]
    for k in range(4): C.tube([tuple(g[k]) for g in G], .05, 6, 'grey')
    for i in range(N+1):
        [C.rod(tuple(G[i][k]), tuple(G[i][(k+1) % 4]), .03, 5, 'grey') for k in range(4)]
        if i < N: [C.rod(tuple(G[i][k]), tuple(G[i+1][(k+1) % 4 if k % 2 else k-1]), .03, 5, 'grey') for k in range(4)]
    [C.beam(tuple(b+u*(q*.17)-n*.1), tuple(b+u*(q*.17)+n*.42), .06, .36, 'grey') for q in SX]; C.lathe([(.36, -.1), (.36, .1), (0, .11)], *(b+n*.3), 'x', 24, 'white'); e = b+n*.62; C.rod(tuple(e), (e.x, e.y-2.0, e.z), .02, 4, 'rail'); C.lathe([(.1, .1), (.2, -.02), (.2, -.24), (.08, -.36), (0, -.38)], e.x, e.y-2.0, e.z, 'y', 14, 'white')
    for q in SX: C.rod((s*x+q*.17, y1+.5, z), tuple(b+u*(q*.1)+n*.3+v*.36), .025, 5, 'rail'); C.rod((s*x+q*.17, y1-.1, z), tuple(b+u*(q*.1)+n*.05+v*.2), .025, 5, 'rail')


# ---- her boats ------------------------------------------------------------------------------------------------------------------------------------
def hull_(p, B, H, L, full, sheer, mats, th=.05, n=26, m=8, tuck=.14, rake=.9):
    """A boat's skin, inside and out, keel at 0: `mats` her side, her bottom and her inside. Answers her gunwale, bow last."""
    def at(t, u):
        k = max(0, t); a = B/2*(1-.985*k**full)*(1-tuck*max(0, -t)**2); sh = H*(1+sheer*k*k); f = lerp(.5, 1.1, k); return max(.02, a*math.sin(pi/2*min(1, 1.08*u))**f if u else .03), lerp(.34*k**5, sh, u**1.2), t*L/2-rake*(1-u)**1.4*k**4
    T_ = [-1+2*i/n for i in range(n+1)]; w = m+1; R = [[at(t, j/m) for j in range(w)] for t in T_]
    for inn in (0, 1):
        for q in SX:
            V = [(q*max(.012, a-(th if inn else 0)), b+(th if inn and j < 2 else 0), c+(.05 if inn and i == 0 else 0)) for i, r in enumerate(R) for j, (a, b, c) in enumerate(r)]; F = [(j, [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j)[::1 if (q > 0) == (inn > 0) else -1] for i in range(n)]) for j in range(m)]
            for lo in (0, 1): g = [f for j, fs in F if (j < 3) == (lo == 1) for f in fs]; p.add(V, g, mats[2] if inn else mats[1] if lo else mats[0])
        V = [(q*max(.012, a-(th if inn else 0)), b, c+(.05 if inn else 0)) for q in SX for a, b, c in R[0]]; F = [(j, j+1, w+j+1, w+j) for j in range(m)]; p.add(V, F if inn else [f[::-1] for f in F], mats[2] if inn else mats[0])
    return at, T_


def launch(p, x, y, z, L=11.2, B=2.95, H=1.5):
    """A big open launch: a square stern, planked and ribbed inside, thwarts across her, a locker with its lid in the stern sheets."""
    with p.at(T(x, y, z)):
        at, T_ = hull_(p, B, H, L, 2.9, .2, ('dark', 'dark', 'wood'))
        for q in SX: p.tube([(q*(at(t, 1)[0]-.02), at(t, 1)[1]+.02, at(t, 1)[2]) for t in T_], 1, mat='wood', sq=(.09, .045))
        p.beam((-at(-1, 1)[0], H, -L/2+.04), (at(-1, 1)[0], H, -L/2+.04), .12, .12, 'wood')
        for i in range(25):
            t = -.94+1.76*i/24; p.tube([(q*(at(t, u)[0]-.07), at(t, u)[1]+(.05 if u < .2 else 0), at(t, u)[2]) for q, u in [(1, v) for v in (.96, .7, .45, .2, .06)]+[(-1, v) for v in (.06, .2, .45, .7, .96)]], .025, 4, 'wood')
        for t in (-.52, -.3, -.08, .14, .36, .56): a, b, c = at(t, .72); p.box(a*2-.08, .05, .26, 0, b, c, .01, 'wood')
        p.box(.3, .05, L*.66, 0, .2, -.2, .01, 'wood'); a, b, c = at(-.84, .66); p.box(a*2-.1, .05, 1.1, 0, b, c, .01, 'wood'); p.box(a*2-.1, .5, .05, 0, b-.25, c+.55, .01, 'wood'); [p.cube(.05, .04, L*.72, q*(at(-.1, .84)[0]-.07), at(0, .84)[1], -.5, 'wood') for q in SX]
        p.beam((0, .1, -L/2-.05), (0, H*.9, -L/2-.08), .05, .4, 'wood')


def motor_boat(p, x, y, z, L, s):
    """Her captain's motor boat: red decks inside a white rubbing strake, a low cabin with scuttles, a wheelhouse, an after cabin and a railed well."""
    H = 1.72; o = lambda k, a, b, f=.55, g=.95: [(k*g, a), (k, a+.25), (k, b-.9), (k*f, b), (-k*f, b), (-k, b-.9), (-k, a+.25), (-k*g, a)]
    with p.at(T(x, y, z)):
        at, T_ = hull_(p, 2.85, H, L, 2.7, .22, ('grey', 'red', 'grey'), rake=.95, tuck=.1)
        V = [(q*(at(t, 1)[0]-.03), at(t, 1)[1]-.06, at(t, 1)[2]) for t in T_ for q in SX]; p.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] for i in range(len(T_)-1)], 'lino')
        for q in SX: p.tube([(q*at(t, 1)[0], at(t, 1)[1]-.02, at(t, 1)[2]) for t in T_], .05, 7, 'white')
        p.beam((-at(-1, 1)[0], H-.02, -L/2), (at(-1, 1)[0], H-.02, -L/2), .1, .1, 'white')
        p.prism(o(.98, -3.3, 3.5), H-.12, H+.62, 'grey', top=False, bottom=False); p.prism(o(1.05, -3.35, 3.62), H+.62, H+.72, 'red'); p.prism(o(.7, 1.45, 3.1, .5, 1), H+.72, H+.76, 'grey')
        p.prism(o(.86, -.9, 1.25, .6), H+.7, H+1.32, 'grey', top=False, bottom=False); p.prism(o(.95, -1.0, 1.4, .6), H+1.32, H+1.42, 'red')
        for q in SX:
            for v in (-2.6, -1.5, .9, 1.7, 2.35): p.port(q*.985, H+.3, v, 'x+' if q > 0 else 'x-', .11)
            for v in (3.3,): p.port(q*.3, H+.3, 3.4, 'z+', .1)
            [p.cube(.02, .3, .5, q*.865, H+1.05, v, 'glass') for v in (-.45, .15)]; [p.port(q*(at(t, .72)[0]), at(t, .74)[1], at(t, .72)[2], 'x+' if q > 0 else 'x-', .09) for t in (.52, .66)]
            p.lathe([(.07, 0), (.07, .35), (.2, .42), (.2, .5), (0, .54)], q*.45, H+1.42, .1, 'y', 12, 'white'); R_ = [(q*(at(t, 1)[0]-.14), at(t, 1)[1], at(t, 1)[2]) for t in (-.97, -.84, -.7, -.58)]; p.tube([(a, b+.72, c) for a, b, c in R_], .018, 5, 'brass'); [p.rod(v, (v[0], v[1]+.72, v[2]), .016, 4, 'brass') for v in R_]
            a = at(.72, 1); p.rod((q*.34, a[1], a[2]), (q*.3, a[1]+.62, a[2]), .025, 5, 'brass'); p.cube(.14, .05, .4, q*.5, at(.8, 1)[1], at(.8, 1)[2], 'brass')
        p.rod((-.36, at(.72, 1)[1]+.6, at(.72, 1)[2]), (.36, at(.72, 1)[1]+.6, at(.72, 1)[2]), .025, 5, 'brass'); p.cube(.8, .3, .02, 0, H+1.05, 1.24, 'glass'); p.lathe([(.13, 0), (.13, .2), (.22, .25), (.22, .55), (0, .6)], 0, H+1.42, .55, 'y', 14, 'white'); p.lathe([(.07, 0), (.06, .9), (.1, .92), (.1, 1.0), (0, 1.02)], 0, H+1.42, -.35, 'y', 10, 'white'); p.box(1.1, .3, 1.0, 0, H+.86, -1.9, .1, 'red'); p.box(.5, .2, .7, 0, H+.05, 4.4, .04, 'grey'); p.lathe([(.05, 0), (.05, .3), (.08, .34), (0, .4)], 0, H-.04, -L/2+.25, 'y', 10, 'brass'); e = at(-.97, 1); p.rod((-e[0]+.14, e[1]+.72, e[2]), (e[0]-.14, e[1]+.72, e[2]), .018, 5, 'brass')
        p.beam((0, .22, -L/2-.05), (0, H*.75, -L/2-.08), .05, .45, 'dark')
