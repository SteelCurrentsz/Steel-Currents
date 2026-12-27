"""Steel Currents: Naval Battles. The Higgins boat: an LCVP, thirty-six feet of oak and mahogany ply
with a steel ramp for a bow, two .30-calibre Brownings in the cockpits aft.

*Measured* off a model of the type, set to her builders' figures, 36 ft 3 in over all by 10 ft 10 in:
her plan and sections, her well, her engine box, the helm to port of it, her two gun cockpits, her
hatches. *Off photographs of the type*: the bolted plates along her well and the brackets that stay
them, her ramp's sheaves and cables, the coxswain's gauges. *Worked out*: the underside of her stern
with its tunnel for the screw, the make of her rudder's gear. Metres: z from her middle with the ramp
up, y from her waterline. Her ramp is drawn lying level in the frame of its hinge, each gun in the
frame of its pintle (see build/prepare-landing-craft.mjs)."""
import sys
from common import *
from fine import bend
from pt import surf, window

# ---- her lines ---------------------------------------------------------------------------------------------------
ZA, ZF = -5.06, 4.8; VEE = .39                                                                     # her transom's corners, the foot of her ramp; how far her transom stands out aft along her middle
E_ = table([(-5.06, 1.3), (-4.2, 1.45), (-3.2, 1.52), (-2.2, 1.565), (-1.2, 1.6), (0, 1.62), (1, 1.61), (2, 1.58), (3, 1.5), (3.8, 1.4), (4.4, 1.29), (4.8, 1.22), (5.1, 1.17)])          # her half-breadth at the wale
S_ = table([(-5.06, .92), (-3, .965), (-1, 1.02), (1, 1.1), (3, 1.19), (5.1, 1.3)])                         # and its height
C_ = table([(-5.06, 1.0), (-4.2, 1.1), (-3, 1.18), (-1, 1.24), (1, 1.27), (2, 1.25), (2.8, 1.2), (3.6, 1.12), (4.3, 1.03), (4.8, .97)])                                                                  # her chine
CY = table([(-5.06, -.24), (-4, -.35), (-2.5, -.41), (0, -.43), (1.5, -.41), (2.4, -.34), (3.2, -.22), (4, -.06), (4.8, .13)])
K = table([(-5.45, -.2), (-4.6, -.3), (-3.6, -.5), (-2, -.57), (0, -.6), (1.4, -.6), (2.4, -.53), (3.2, -.37), (4, -.13), (4.5, .05), (4.8, .13)])
FL = .1; ZW = -.7; HW = table([(-3.0, 1.22), (0, 1.23), (1.6, 1.22), (2.8, 1.14), (3.8, 1.02), (4.8, .93)])                      # the floor of her well, where it ends aft, its half-breadth
XP = 1.235; PT_ = table([(-3.0, 1.32), (5.05, 1.79)])                                                                       # the plates that stand along it and how high
HY, HZ = .15, 4.853; LEAN = 1.2185                                                                                         # the hinge of her ramp, how her bow frames lean
D_ = lambda a: a*pi/180
TUBS = [(.98, -3.35), (-.98, -3.35)]


def dk(x, z): return S_(z)+.03*(1-min(1, abs(x)/max(.1, E_(z))))


def half(z, y): return lerp(C_(z), E_(z), (y-CY(z))/(S_(z)-CY(z)))


def fore(y): return HZ+max(0, y-HY)/math.tan(LEAN)                                                          # the forward edge of her bow frames


VIEWS = {'bow': ((5, 3.6, 10.5), (0, .5, 2), 40), 'quarter': ((-5.4, 4.4, -9), (0, .5, -1.6), 40), 'side': ((15, 2, 0), (0, .7, 0), 42), 'top': ((0, 15, 0), (0, 0, .01), 44), 'helm': ((-.6, 3.0, -3.0), (.75, 1.1, -1.0), 46), 'aft': ((0, 3.6, -7.6), (0, 1.0, -3.8), 40),
         'well': ((0, 3.0, -1.9), (0, .4, 3), 56), 'horn': ((3.4, 2.6, 6.6), (1.2, 1.4, 4.4), 36), 'under': ((4, -2.4, -8), (0, -.3, -3.4), 40), 'gun': ((2.6, 2.4, -1.8), (.98, 1.55, -3.3), 32)}
SEATS, KINDS, SHEET = [], {}, {}


def build(posed='--look' in sys.argv):
    out = []; hull(out); well(out); plates(out); engine(out); helm(out); cockpits(out); stern(out); under(out); ramp(out, posed)
    for i, (x, z) in enumerate(TUBS): browning(out, i, x, 1.42, z, (.52, -1.05)[i] if posed else None)
    return out, {}


# ---- hull -----------------------------------------------------------------------------------------------------------------
def hull(out):
    H = P('Hull'); H.crease = 30; out.append(H); ts = [i/44 for i in range(45)]; B, S = [], []
    for t in ts:
        z = lerp(ZA, ZF, t); c, cy, k = C_(z), CY(z), K(z); tun = max(0, 1-abs(z+4.6)/1.5)                             # her bottom: a shallow vee, hollowed for her screw aft
        B.append([(c*u, lerp(k, cy, u)+tun*.16*max(0, 1-(u*c/.42)**2), z-(VEE*(1-u) if t == 0 else 0)-(VEE*(1-u)*max(0, 1-t*22) if t else 0)) for u in (0, .08, .17, .27, .4, .6, .8, 1)])
        S.append([(lerp(c, E_(lerp(z, fore(S_(z)), 1) if t == 1 else z), v)+.05*math.sin(pi*v)*min(1, (1-t)*6+.2), lerp(cy, S_(z), v), z if t < 1 else fore(lerp(cy, S_(z), v))) for v in (0, .12, .3, .5, .7, .88, 1)])
    for sg in (1, -1):
        m = lambda G: [[(sg*x, y, z) for x, y, z in r] for r in G]; surf(H, m(B), 'hull', (0, -1, 0)); surf(H, m(S), 'hull', (sg, 0, 0))
        for G, j, w, h0, h1, mat in ((S, 0, .035, -.03, .045, 'hull'), (S, 6, .05, -.12, .02, 'grey')):                 # the chine batten and her wale
            R = []
            for i, r in enumerate(G): q, a, b = r[j], G[max(0, i-1)][j], G[min(len(G)-1, i+1)][j]; n = Vector((b[2]-a[2], 0, a[0]-b[0])).normalized(); R.append([(sg*(q[0]-.02), q[1]+h0, q[2]), (sg*(q[0]+n.x*w), q[1]+h0+.015, q[2]+n.z*w), (sg*(q[0]+n.x*w), q[1]+h1-.012, q[2]+n.z*w), (sg*(q[0]-.02), q[1]+h1, q[2])])
            surf(H, R, mat, (sg, .3, 0)); [H.add(R[k], [(0, 1, 2, 3)], mat) for k in (0, -1)]
        e = [[(sg*E_(z), S_(z), z), (sg*(XP-.02 if z < 3.4 else min(XP-.02, E_(z)-.02)), dk(XP, z), z)] for z in [lerp(-2.95, fore(1.25), i/24) for i in range(25)]]; surf(H, e, 'deck', (0, 1, 0))            # her side decks
        q = [r for r in S[-1]]; surf(H, [q and [(sg*x, y, z) for x, y, z in q], [(sg*(HW(4.8) if y < 1.2 else XP-.03), max(y, .13), fore(max(y, .13))) for x, y, z in q]], 'grey', (0, 0, 1))                                  # the face of her bow frames
    T0 = [(x, y, z) for x, y, z in B[0]][::-1]; W = [(x, y, z) for x, y, z in S[0]]
    top = lambda x: (x, dk(x, ZA), ZA-VEE*(1-x/1.3)); n = 9; ln = lambda f, x1: [f(x1*i/(n-1)) for i in range(n)]                                                         # her transom, a shallow arrow in plan
    A = lambda y: next((a+(b-a)*(y-ya)/(yb-ya) for (a, ya, _), (b, yb, _) in zip(W, W[1:]) if ya <= y <= yb), W[0][0])
    G = []
    for v in (0, .2, .4, .6, .8, 1):
        r = []
        for i in range(n): f = i/(n-1); a = Vector(B[0][0]).lerp(Vector(B[0][-1]), f); b = Vector(top(1.3*f)); p = a.lerp(b, v); x1 = A(lerp(CY(ZA), S_(ZA), v)); r.append((x1*f, p.y, ZA-VEE*(1-f)))
        G.append(r)
    lo = {round(x, 3): y for x, y, z in B[0]}
    for i in range(n): x = G[0][i][0]; G[0][i] = (x, next((ya+(yb-ya)*(x-xa)/(xb-xa) for (xa, ya, _), (xb, yb, _) in zip(B[0], B[0][1:]) if xa <= x+1e-6 <= xb+1e-5), CY(ZA)), G[0][i][2])
    for sg in (1, -1): surf(H, [[(sg*x, y, z) for x, y, z in r] for r in G], 'hull', (0, 0, -1)); q = [(sg*x, y, z) for x, y, z in G[-1]]; H.beam(tuple(Vector(q[0])+Vector((0, -.05, -.02))), tuple(Vector(q[-1])+Vector((0, -.05, -.02))), .05, .14, 'grey')
    # her after deck, round to where her cockpits stand
    zs = [ZA, -4.6, -4.2, -3.8, -3.4, -2.95]; q = (-1, -.75, -.5, -.25, 0, .25, .5, .75, 1); surf(H, [[(a*E_(ZA), dk(a*E_(ZA), ZA), ZA-VEE*(1-abs(a))) for a in q]]+[[(a*E_(z), dk(a*E_(z), z), z) for a in q] for z in zs[1:]], 'deck', (0, 1, 0))
    for sg in (1, -1):                                                                                                             # skin fittings, her exhaust
        H.lathe([(.05, 0), (.075, 0), (.075, .05), (.05, .06), (.05, -.04), (0, -.04)], sg*(half(-4.2, .52)+.045), .52, -4.2, 'x' if sg > 0 else '-x', 16, 'dark'); H.lathe([(.03, 0), (.045, 0), (.045, .02), (.03, .025), (0, .01)], sg*(half(-1.6, .4)+.045), .4, -1.6, 'x' if sg > 0 else '-x', 12, 'dark')
        for z in (-4.35, -.3, 2.55): cleat(H, sg*(lerp(XP, E_(z), .52)), z, .3)


def cleat(p, x, z, l=.28, a=0.0):
    y = dk(x, z); p.push(T(x, y, z) @ RY(a)); p.box(.08, .016, l*.62, 0, .008, 0, .005, 'dark'); [p.lathe([(.026, 0), (.018, .03), (.02, .065)], 0, .01, s*l*.17, 'y', 10, 'dark') for s in (-1, 1)]; p.tube([(0, .06, -l*.5), (0, .08, -l*.3), (0, .08, l*.3), (0, .06, l*.5)], .017, 8, 'dark'); [p.bolt(s*.025, .016, e*l*.27, r=.008) for s in (-1, 1) for e in (-1, 1)]; p.pop()


# ---- her well ----------------------------------------------------------------------------------------------------------------
def well(out):
    W = P('Well'); W.crease = 30; out.append(W); zs = [lerp(ZW, 4.8, i/16) for i in range(17)]
    surf(W, [[(-HW(z), FL, z), (0, FL, z), (HW(z), FL, z)] for z in zs], 'deck', (0, 1, 0))
    for z in [ZW+.2+.36*i for i in range(15)]: W.box(2*HW(z)-.06, .014, .035, 0, FL+.006, z, .003, 'dark')                                      # treads across her floor
    for sg in (1, -1):
        surf(W, [[(sg*HW(z), FL, z), (sg*lerp(HW(z), XP-.03, .55), .6, z), (sg*(XP-.03), S_(z)-.02, z)] for z in zs], 'grey', (-sg, 0, 0)); surf(W, [[(sg*(XP-.03), S_(z)-.02, z), (sg*(XP-.03), dk(XP, z)+.01, z)] for z in zs+[fore(1.25)-.02]], 'grey', (-sg, 0, 0))
        for z in (-.35, .35, 1.05, 1.75, 2.4, 3.0, 3.6, 4.15, 4.3):                                                                                                                                       # her frames
            a, b, c = Vector((sg*(HW(z)-.02), FL, z)), Vector((sg*(lerp(HW(z), XP-.03, .55)-.02), .6, z)), Vector((sg*(XP-.05), S_(z)-.02, z)); W.beam(tuple(a), tuple(b), .07, .06, 'grey'); W.beam(tuple(b), tuple(c), .07, .06, 'grey'); W.box(.1, .06, .08, a.x-sg*.02, FL+.03, z, .008, 'grey')
        W.beam((sg*(XP-.05), S_(ZW)-.04, ZW), (sg*(XP-.05), S_(4.8)-.02, 4.85), .06, .1, 'grey')                                                          # the beam shelf along their heads
        W.beam((sg*(HW(ZW)-.07), .62, ZW+.3), (sg*(HW(2.6)-.05), .66, 2.6), .03, .16, 'wood'); [W.box(.05, .12, .03, sg*(HW(z)-.045), .64, z, .005, 'dark') for z in (-.1, 1.2, 2.4)]                      # the long rail the men hold
        # her ramp's hauling block low on the frames forward
        z = 3.25; x = sg*(lerp(HW(z), XP-.03, .8)-.1); W.box(.06, .2, .16, x+sg*.03, .84, z, .012, 'dark'); W.lathe([(0, -.03), (.075, -.03), (.085, -.022), (.065, -.008), (.065, .008), (.085, .022), (.075, .03), (0, .03)], x-sg*.03, .82, z, 'x', 20, 'grey'); W.cyl(.018, .1, x-sg*.03, .82, z, 'x', 10, .004, 'dark')
        for z in (.6, 2.1): W.lathe([(.05, -.012), (.065, -.012), (.065, .012), (.05, .012), (.05, -.012)], sg*(HW(z)-.09), .36, z, 'x', 14, 'dark'); W.box(.03, .05, .05, sg*(HW(z)-.04), .42, z, .006, 'dark')     # lashing rings
        for k in range(4): W.box(.26, .16, .13, sg*(HW(-.4)-.2), FL+.09, -.55+.17*k, .03, 'canvas') if sg < 0 else None                                                        # life jackets stowed by the bulkhead
    # the bulkhead at its after end, its step and the two gangways either side of her engine
    surf(W, [[(x, FL, ZW), (x, 1.0, ZW)] for x in (-HW(ZW), -.52)], 'grey', (0, 0, 1)); surf(W, [[(x, FL, ZW), (x, .62, ZW)] for x in (.52, HW(ZW))], 'grey', (0, 0, 1)); W.beam((-HW(ZW), 1.0, ZW), (-.52, 1.0, ZW), .07, .05, 'wood'); W.beam((.52, .63, ZW), (HW(ZW), .63, ZW), .07, .05, 'wood')
    surf(W, [[(-HW(ZW), 1.0, ZW), (-HW(ZW), .28, ZW-.03)], [(-.5, 1.0, ZW), (-.5, .28, ZW-.03)]], 'grey', (0, 0, -1))
    for x0, x1 in ((-1.22, -.5), (.5, 1.22)): surf(W, [[(x0, .28, z), (x1, .28, z)] for z in (ZW, -2.86)], 'deck', (0, 1, 0)); [W.box(x1-x0-.05, .012, .03, (x0+x1)/2, .285, z, .003, 'wood') for z in [-.85-.16*k for k in range(12)]]
    surf(W, [[(-.5, .28, -2.6), (.5, .28, -2.6)], [(-.5, .28, -2.86), (.5, .28, -2.86)]], 'deck', (0, 1, 0))
    for sg in (1, -1): surf(W, [[(sg*1.22, .28, z), (sg*1.22, dk(XP, z)+.01, z)] for z in (-2.86, ZW)], 'grey', (-sg, 0, 0)); [W.beam((sg*1.2, .28, z), (sg*1.2, .97, z), .06, .05, 'grey') for z in (-1.3, -2.0, -2.6)]
    for k in range(3): W.box(.42, .035, .15, -.86, FL+.16+.17*k, ZW+.33-.11*k, .008, 'wood'); W.box(.03, .5, .4, -.86+(-.22), FL+.2, ZW+.2, .006, 'grey') if k == 0 else None; W.box(.03, .5, .4, -.64, FL+.2, ZW+.2, .006, 'grey') if k == 0 else None      # the steps up out of it
    surf(W, [[(-1.24, .28, -2.86), (-1.24, 1.32, -2.86)], [(1.24, .28, -2.86), (1.24, 1.32, -2.86)]], 'grey', (0, 0, 1)); surf(W, [[(-1.24, .9, -2.9), (-1.24, 1.32, -2.9)], [(1.24, .9, -2.9), (1.24, 1.32, -2.9)]], 'grey', (0, 0, -1)); W.beam((-1.25, 1.325, -2.88), (1.25, 1.325, -2.88), .06, .03, 'grey')
    # what is stowed abaft her engine: water, fire, the pump's handle
    W.lathe([(0, 0), (.075, 0), (.08, .01), (.08, .36), (.05, .42), (.03, .45), (0, .46)], -.95, .28, -2.7, 'y', 16, 'red'); W.box(.18, .34, .3, .95, .46, -2.66, .03, 'dark'); [W.beam((.95+s*.05, .635, -2.74), (.95+s*.05, .635, -2.58), .02, .03, 'dark') for s in (-1, 0, 1)]


# ---- the plates along it -------------------------------------------------------------------------------------------------------
def plates(out):
    A = P('Plates'); A.crease = 30; out.append(A)
    for sg in (1, -1):
        zf = fore(1.8); q = [(-2.93, dk(XP, -2.9)-.03), (-2.93, PT_(-2.9)), (zf-.42, PT_(zf-.42)), (fore(2.14)-.36, 2.14), (fore(2.14), 2.14), (fore(1.2), 1.2)]; A.side(q, .02, sg*XP, mat='grey')
        A.beam((sg*XP, PT_(-2.9), -2.93), (sg*XP, PT_(zf-.42), zf-.42), .035, .02, 'grey')
        for z in (-2.45, -1.0, .75, 2.35, 3.3):                                                                                       # the brackets that stay them, a pair of straps to a foot bolted on her deck
            y = dk(1.4, z); h = PT_(z)-.05; A.box(.16, .016, .12, sg*(XP+.09), y+.008, z, .004, 'grey'); A.box(.016, h-y, .13, sg*(XP+.018), (h+y)/2, z, .004, 'grey')
            A.push(T(0, 0, z)); A.add([(sg*(XP+.02), y+.01, -.008), (sg*(XP+.16), y+.01, -.008), (sg*(XP+.03), h-.03, -.008), (sg*(XP+.02), y+.01, .008), (sg*(XP+.16), y+.01, .008), (sg*(XP+.03), h-.03, .008)], [(2, 1, 0), (3, 4, 5), (1, 4, 5, 2), (0, 1, 4, 3)], 'grey'); A.pop(); [A.bolt(sg*(XP+.026), h-.06, z+e*.04, r=.011, ax='x' if sg > 0 else '-x') for e in (-1, 1)]; [A.bolt(sg*(XP+.13), y+.016, z+e*.04, r=.01) for e in (-1, 1)]
        for i in range(26): z = -2.75+i*.29; A.lathe([(.018, 0), (.018, .006), (0, .012)], sg*(XP+.01), dk(XP, z)+.16, z, 'x' if sg > 0 else '-x', 8, 'grey')
        for z in (-2.2, -.95, .35, 1.6, 2.8, 3.9): h = PT_(z); A.box(.03, .2, .1, sg*(XP-.022), h-.08, z, .008, 'grey'); A.tube(bend([(sg*(XP-.03), h-.13, z), (sg*(XP-.075), h-.13, z), (sg*(XP-.075), h-.06, z)], .02, 2), .009, 6, 'grey')     # the hooks for her canvas
        # the sheaves the ramp's cable runs over: one in the head of her bow frame, one on the plate, the winch's lead abaft
        def sheave(x, y, z, r, yaw=0): A.push(T(x, y, z) @ RY(yaw)); A.lathe([(0, -.03), (r, -.03), (r*1.08, -.022), (r*.82, -.008), (r*.82, .008), (r*1.08, .022), (r, .03), (0, .03)], ax='x', seg=22, mat='grey'); A.cyl(.02, .1, 0, 0, 0, 'x', 10, .004, 'dark'); [A.side([(-r*.5, r*.95), (r*.5, r*.95), (r*.3, -r*1.15), (-r*.3, -r*1.15)], .012, s*.042, mat='dark') for s in (-1, 1)]; A.pop()
        a = Vector((sg*(XP+.06), 2.0, fore(2.14)-.2)); b = Vector((sg*(XP+.07), 1.52, 3.62)); c = Vector((sg*(XP+.06), 1.1, 3.5)); sheave(*a, .105); sheave(*b, .095); A.rod(tuple(a+Vector((0, .09, -.03))), tuple(b+Vector((0, .085, .02))), .009, 6, 'dark'); A.rod(tuple(b+Vector((0, -.05, -.07))), tuple(c), .009, 6, 'dark'); A.rod(tuple(a+Vector((0, -.02, .09))), (sg*1.2, 2.156, 5.591), .009, 6, 'dark')
        A.lathe([(.03, 0), (.03, .03), (.018, .04)], sg*(XP+.06), dk(1.3, 3.5)-.01, 3.5, 'y', 10, 'dark')


# ---- her engine box and helm --------------------------------------------------------------------------------------------------------------
def engine(out):
    E = P('Engine_Box'); E.crease = 32; out.append(E); z0, z1 = -2.62, ZW; h = 1.33
    E.box(1.0, h-FL-.03, z1-z0, 0, (h+FL)/2-.015, (z0+z1)/2, .025, 'grey'); E.box(1.05, .035, .98, 0, h+.005, z1-.49, .012, 'grey'); E.box(1.05, .035, .9, 0, h+.005, z0+.44, .012, 'grey')
    for s in (-1, 1): [E.box(.09, .02, .14, s*.28, h+.03, z, .005, 'dark') for z in (z1-1.0,)]; E.cyl(.016, .16, s*.28, h+.034, z1-1.0, 'x', 8, .003, 'dark'); E.tube(bend([(s*.3-.06, h+.02, z1-.1), (s*.3-.06, h+.06, z1-.1), (s*.3+.06, h+.06, z1-.1), (s*.3+.06, h+.02, z1-.1)], .02, 2), .009, 6, 'dark'); [E.box(.012, .3, .5, s*.505, .82, z, .02, 'grey') for z in (-1.2, -2.1)]; [E.box(.02, .018, .42, s*.512, .74+.05*k, -2.1, .003, 'dark') for k in range(5)]
    E.box(.34, .05, .34, -.16, h+.035, z0+.4, .02, 'dark'); [E.box(.3, .012, .025, -.16, h+.064, z0+.28+.06*k, .003, 'grey') for k in range(5)]
    E.beam((-.5, .56, z1+.012), (.5, .56, z1+.012), .03, .05, 'wood'); [E.box(.05, .7, .025, s*.4, .62, z1+.012, .005, 'grey') for s in (-1, 1)]; E.box(.3, .22, .02, 0, .95, z1+.01, .02, 'grey'); [E.bolt(s*.13, .95+t*.09, z1+.02, r=.009, ax='z') for s in (-1, 1) for t in (-1, 1)]
    E.tube(bend([(.5, .55, -2.3), (.62, .55, -2.3), (.62, .4, -2.3), (.62, .4, -2.86)], .06, 4), .035, 12, 'dark')


def helm(out):
    H = P('Helm'); H.crease = 32; out.append(H); x, z = .88, -.86
    H.box(.6, .72, .3, x, .64, z-.02, .02, 'grey'); H.push(T(x, 1.03, z-.05) @ RX(-.35)); H.box(.6, .07, .34, 0, 0, 0, .02, 'grey'); H.pop()
    H.push(T(x, .88, z-.172)); H.box(.52, .16, .02, 0, 0, 0, .01, 'black')                                               # his gauges, on the face toward him
    for a, r in ((-.17, .042), (0, .055), (.17, .042)): H.lathe([(r*.85, 0), (r, 0), (r, -.016), (r*.85, -.016), (r*.85, 0)], a, 0, -.01, 'z', 16, 'brass'); H.lathe([(0, 0), (r*.85, 0)][::-1], a, 0, -.014, '-z', 14, 'white'); H.beam((a, 0, -.018), (a+r*.55*math.sin(a*9+1), r*.55*math.cos(a*9+1), -.018), .006, .003, 'black')
    [H.lathe([(0, 0), (.014, 0), (.011, .018), (0, .02)], a, -.055, -.01, '-z', 8, 'red' if a > .15 else 'brass') for a in (-.09, .09, .2)]; H.pop()
    # her wheel lying on its column, throttle and clutch on the engine's side, the compass
    H.tube([(x-.05, 1.05, z-.05), (x-.05, 1.33, z-.12)], .026, 10, 'dark'); H.push(T(x-.05, 1.35, z-.125) @ RX(-pi/2-.22)); H.lathe([(.17, -.014), (.2, -.014), (.2, .014), (.17, .014), (.17, -.014)], ax='z', seg=30, mat='dark'); H.cyl(.04, .05, 0, 0, 0, 'z', 14, .008, 'dark'); [H.rod((.03*math.cos(t), .03*math.sin(t), 0), (.178*math.cos(t), .178*math.sin(t), 0), .011, 8, 'dark') for t in (pi/2, pi/2+2*pi/3, pi/2+4*pi/3)]; H.pop()
    H.box(.05, .1, .26, .535, 1.2, -1.3, .012, 'dark'); [(H.rod((.56, 1.24, -1.22-.14*k), (.62, 1.5, -1.17-.14*k), .01, 7, 'grey'), H.lathe([(0, -.024), (.024, -.01), (.024, .012), (0, .024)], .625, 1.515, -1.165-.14*k, 'y', 10, 'red' if k else 'black')) for k in (0, 1)]
    H.lathe([(.075, 0), (.075, .02), (.05, .03), (.05, .06), (.08, .07), (.08, .12)], x+.18, 1.06, z+.02, 'y', 18, 'dark'); H.lathe([(.08, .12), (.082, .14), (.06, .165), (0, .175)], x+.18, 1.06, z+.02, 'y', 18, 'glass')
    H.box(.4, .05, .3, x, .72, -1.62, .02, 'canvas'); [H.rod((x+s*.15, .28, -1.62+e*.11), (x+s*.15, .7, -1.62+e*.1), .014, 7, 'grey') for s in (-1, 1) for e in (-1, 1)]; H.tube([(x-.15, .45, -1.62), (x+.15, .45, -1.62)], .011, 7, 'grey')
    H.box(.05, .26, .2, 1.18, .8, -2.2, .015, 'grey'); H.lathe([(.035, 0), (.035, .1), (.055, .12), (.06, .2), (0, .2)], 1.13, .72, -2.45, 'y', 12, 'brass')


# ---- her two gun cockpits --------------------------------------------------------------------------------------------------------------------
def cockpits(out):
    C = P('Cockpits'); C.crease = 32; out.append(C); R = .43
    for x, z in TUBS:
        sg = 1 if x > 0 else -1; C.lathe([(R-.03, .3), (R-.03, 1.34), (R-.01, 1.37), (R+.015, 1.37), (R+.022, 1.35), (R+.022, 1.27), (R, 1.255), (R, dk(x, z)-.05)][::-1], x, 0, z, 'y', 36, 'grey'); C.lathe([(0, .34), (R-.03, .34)][::-1], x, 0, z, 'y', 30, 'deck'); C.lathe([(R+.0, 0), (R+.035, 0), (R+.035, .03), (R, .035)], x, dk(x, z)-.01, z, 'y', 36, 'grey')
        [C.bolt(x+(R+.02)*math.sin(t), dk(x, z)+.022, z+(R+.02)*math.cos(t), r=.008) for t in [2*pi*i/16 for i in range(16)]]
        # the track her gun runs round on, its rollers' plate, a bracket for the belts, the hook of its cover
        C.lathe([(R-.075, 1.36), (R-.0, 1.375), (R-.0, 1.395), (R-.075, 1.395), (R-.075, 1.36)], x, 0, z, 'y', 36, 'dark'); [C.box(.05, .1, .03, x+(R-.045)*math.sin(t), 1.33, z+(R-.045)*math.cos(t), .006, 'dark') for t in (0, pi/2, pi, 1.5*pi)]
        for t in (pi-.6, pi+.6): C.push(T(x, .34, z) @ RY(t)); C.box(.24, .16, .11, 0, .3, R-.1, .012, 'dark'); C.box(.18, .015, .07, 0, .385, R-.1, .004, 'brass'); C.pop()
        C.box(.3, .22, .02, x, .75, z+R-.05, .02, 'canvas')
        q = [(sg*(XP+.0), -2.93), (sg*(XP+.1), -3.02), (sg*(XP+.15), -3.3)]; G = [[(a, dk(1.3, b)-.03, b), (a, h, b)] for (a, b), h in zip(q, (1.3, 1.24, 1.12))]; surf(C, G, 'grey', (sg, 0, 0)); surf(C, [[(a-sg*.02, y, b) for a, y, b in r] for r in G], 'grey', (-sg, 0, 0)); C.tube([(a-sg*.01, h, b) for (a, b), h in zip(q, (1.3, 1.24, 1.12))], .014, 6, 'grey')
        # the shield abaft them, swept back to her middle
        a, b = (sg*1.03, -3.82), (0, -4.02); h0, h1 = 1.24, 1.38; C.add([(a[0], dk(1, a[1])-.02, a[1]), (b[0], dk(0, b[1])-.02, b[1]), (b[0], h1, b[1]), (a[0], h0, a[1])]+[(a[0], dk(1, a[1])-.02, a[1]+.03), (b[0], dk(0, b[1])-.02, b[1]+.03), (b[0], h1, b[1]+.03), (a[0], h0, a[1]+.03)], [(3, 2, 1, 0), (4, 5, 6, 7)], 'grey'); C.beam((a[0], h0, a[1]+.015), (b[0], h1, b[1]+.015), .045, .025, 'grey')
        for t in (.2, .62): w = Vector((a[0], 0, a[1])).lerp(Vector((b[0], 0, b[1])), t); C.beam((w.x, dk(.6, w.z), w.z+.05), (w.x, lerp(h0, h1, t)-.03, w.z+.05), .035, .04, 'grey'); C.beam((w.x, dk(.6, w.z)+.02, w.z+.22), (w.x, lerp(h0, h1, t)-.12, w.z+.05), .03, .02, 'grey')
        C.beam((sg*1.05, dk(1, -3.8), -3.81), (sg*1.05, 1.24, -3.81), .04, .04, 'grey')


# ---- the deck over her stern --------------------------------------------------------------------------------------------------------------------
def stern(out):
    S = P('Stern'); S.crease = 32; out.append(S)
    for sg in (1, -1):
        x, z = sg*.68, -4.58; w, l = .74, .9; y = dk(.7, z); S.box(w+.06, .035, l+.06, x, y+.012, z, .008, 'grey'); S.box(w, .03, l, x, y+.04, z, .01, 'grey'); S.box(.16, .008, .07, x-sg*.18, y+.057, z+.18, .015, 'dark'); S.tube(bend([(x-sg*.18-.05, y+.057, z+.18), (x-sg*.18-.05, y+.075, z+.18), (x-sg*.18+.05, y+.075, z+.18), (x-sg*.18+.05, y+.057, z+.18)], .01, 2), .007, 6, 'grey')
        for e in (-1, 1): S.box(.09, .02, .07, x+e*.24, y+.055, z-l/2-.01, .005, 'dark'); S.cyl(.013, .1, x+e*.24, y+.06, z-l/2-.03, 'x', 8, .003, 'dark')
        S.lathe([(.03, 0), (.034, .02), (.034, .05), (.02, .06), (0, .062)], sg*1.12, dk(1.1, -4.0), -4.0, 'y', 10, 'dark'); S.box(.05, .16, .1, sg*1.02, .62, -5.28+.05, .01, 'grey'); S.lathe([(.045, 0), (.06, 0), (.06, -.02), (.045, -.03), (0, -.02)], sg*.62, .35, ZA-VEE*(1-.62/1.25)-.0, 'z', 14, 'dark')
    y = dk(0, -5.1); S.lathe([(.18, 0), (.18, .014), (.15, .02), (.135, .05), (.09, .1), (0, .115)], 0, y, -4.62, 'y', 24, 'grey'); S.bolts(10, .165, 0, y+.014, -4.62, r=.009); S.lathe([(.13, 0), (.13, .014), (.1, .02), (0, .02)], 0, y, -5.1, 'y', 22, 'grey'); [S.bolt(s*.05, y+.02, -5.1, r=.01) for s in (-1, 1)]
    # her ensign staff in its step on the shield
    S.box(.1, .36, .09, 0, y+.17, -4.1, .012, 'grey'); S.tube([(0, y+.05, -4.11), (0, 2.45, -4.19)], .02, 9, 'wood'); S.lathe([(0, 0), (.03, .012), (.03, .035), (0, .05)], 0, 2.45, -4.19, 'y', 10, 'brass'); S.box(.12, .03, .11, 0, y+.33, -4.1, .008, 'dark'); S.tube([(.02, 2.4, -4.19), (.02, 1.45, -4.17)], .004, 5, 'canvas')
    S.tube(bend([(-.45, dk(.5, -3.95), -3.98), (-.45, 1.25, -3.98), (-.45, 1.32, -4.08)], .05, 3), .018, 8, 'grey')
    for k, q in enumerate(((.06, .09, .12, .15), (.075, .105, .135))): [S.lathe([(r, 0), (r+.026, 0), (r+.026, .026), (r, .026), (r, 0)], 1.12, dk(1.1, -4.7)+.025*k, -4.72, 'y', 20, 'canvas') for r in q]


# ---- under her -------------------------------------------------------------------------------------------------------------------------------------
def under(out):
    U = P('Under'); U.crease = 40; out.append(U)
    U.loft([[(w, y0, z), (w*1.5, y1, z), (-w*1.5, y1, z), (-w, y0, z)] for z, y0, y1, w in ((-3.95, -.86, -.8, .02), (-3.8, -.88, -.7, .035), (-3.3, -.88, -.5, .04), (-2.2, -.82, -.52, .042), (-.6, -.7, -.55, .042), (1.0, -.63, -.56, .035), (1.8, -.58, -.54, .02))], 'hull')                       # her skeg
    U.loft([[(w, y, z), (-w, y, z), (-w, y-.05, z), (w, y-.05, z)] for z, y, w in ((-3.4, -.83, .05), (-4.6, -.85, .045), (-5.4, -.84, .04))], 'hull')                                                                                                                                          # the shoe under her screw and rudder
    U.tube([(0, -.47, -2.9), (0, -.55, -4.86)], .032, 12, 'bronze'); U.tube([(0, -.53, -4.0), (0, -.537, -4.25)], .06, 14, 'hull'); foil(U, Vector((0, -.535, -4.12)), Vector((0, -.2, -4.1)), .2, .03)
    r = lambda y, k: [(w*k*.06, y, lerp(-5.12, -5.45, t)) for t, w in ((0, 0), (.08, .6), (.25, 1), (.6, .7), (1, .1))]+[(-w*k*.06, y, lerp(-5.12, -5.45, t)) for t, w in ((1, .1), (.6, .7), (.25, 1), (.08, .6))]; U.loft([r(-.8, .8), r(-.5, 1), r(-.27, 1), r(-.24, .8)], 'hull'); U.cyl(.028, .3, 0, -.18, -5.2, 'y', 12, .004, 'hull')
    for sg in (1, -1): U.loft([[(sg*(.62-w), y, z), (sg*(.62+w), y, z), (sg*(.62+w), y+.09, z), (sg*(.62-w), y+.09, z)] for z, y, w in ((-2.4, -.52, .02), (0, -.56, .03), (1.8, -.52, .02))], 'hull')                                                                                                             # the rubbing strips she takes the ground on


# ---- her ramp ----------------------------------------------------------------------------------------------------------------------------------------
def ramp(out, posed):
    R = P('Ramp'); R.crease = 30; out.append(R); L = 2.25
    if posed: R.push(T(0, HY, HZ) @ RX(-LEAN))
    wd = table([(0, .9), (.25, .96), (1.0, 1.1), (1.5, 1.18), (1.95, 1.18), (L, 1.0)]); zs = (0.05, .25, .6, 1.0, 1.5, 1.95, L)                                       # level, its lip ahead; the face the men run over is its upper one
    o = [(wd(z), z) for z in zs]; R.prism(fix(o+[(-x, z) for x, z in o[::-1]]), -.05, .0, 'grey')
    rim = [(x, z) for x, z in o]; [R.beam((s*a[0], -.03, a[1]), (s*b[0], -.03, b[1]), .05, .07, 'grey') for s in (1, -1) for a, b in zip(rim, rim[1:])]; R.beam((-rim[-1][0], -.03, L), (rim[-1][0], -.03, L), .07, .05, 'grey')
    for s in (1, -1): R.beam((s*.74, .03, .14), (s*.74, .03, L-.16), .05, .07, 'grey'); R.beam((s*.74, -.075, .1), (s*.74, -.075, L-.1), .07, .06, 'grey')
    for k in range(9): z = .22+.22*k; R.beam((-.72, .02, z), (.72, .02, z), .045, .045, 'grey'); [R.bolt(x, .044, z, r=.008) for x in (-.6, 0, .6)]
    for z in (.5, 1.1, 1.7): R.beam((-wd(z)+.03, -.075, z), (wd(z)-.03, -.075, z), .07, .06, 'grey')
    for s in (1, -1): R.plate([(s*.74, .2), (s*.74, .75), (s*.1, .2)][::s], .012, m=T(0, -.06, 0), c=0, mat='grey') if False else R.beam((s*.7, -.08, .5), (s*.05, -.08, 1.68), .04, .04, 'grey'); R.lathe([(.035, -.012), (.055, -.012), (.055, .012), (.035, .012), (.035, -.012)], s*1.06, .05, L-.22, 'x', 14, 'dark'); R.box(.07, .05, .09, s*1.06, .01, L-.22, .008, 'dark'); [R.box(.13, .012, .05, s*.92, .006, z, .004, 'dark') for z in (.5, .75, 1.0, 1.25, 1.5, 1.75)]
    for i in range(9):                                                                                                                                                                                    # the knuckles of its hinge
        x = -.8+.2*i; R.cyl(.036, .1, x, 0, 0, 'x', 12, .005, 'grey'); R.box(.1, .03, .1, x, -.02, .05, .005, 'grey')
    R.cyl(.018, 1.82, 0, 0, 0, 'x', 10, .003, 'dark')
    if posed: R.pop()
    S = P('Sill'); S.crease = 30; out.append(S); S.beam((-.92, HY-.045, 4.83), (.92, HY-.045, 4.83), .1, .12, 'grey'); [S.box(.09, .07, .06, -.7+.2*i, HY-.02, HZ-.035, .008, 'grey') for i in range(8)]


def fix(q): a = sum(x0*z1-x1*z0 for (x0, z0), (x1, z1) in zip(q, q[1:]+q[:1])); return q if a > 0 else q[::-1]


# ---- her Brownings ---------------------------------------------------------------------------------------------------------------------------------------
TY = .19; MUZ = (0, .02, .7)


def browning(out, i, x, y, z, yaw):
    """An M1919 on its pintle: the roller carriage on the cockpit's rail and the fork; the gun with its drilled jacket, the grip, the belt out of its box, the shield in two leaves."""
    b, g = P(f'Gun{i}_House'), P(f'Gun{i}_Gun'); out += [b, g]; b.crease = g.crease = 32
    if yaw is not None: b.push(T(x, y, z) @ RY(yaw)); g.push(T(x, y+TY, z) @ RY(yaw))
    b.box(.84, .035, .1, 0, -.005, 0, .012, 'dark'); [(b.box(.1, .06, .13, s*.385, -.005, 0, .012, 'grey'), b.cyl(.028, .05, s*.385, -.03, .0, 'x', 10, .006, 'dark')) for s in (-1, 1)]; b.lathe([(.07, .012), (.07, .03), (.04, .045), (.032, .1), (.04, .11), (.04, .125), (0, .125)], ax='y', seg=16, mat='grey')
    for s in (-1, 1): b.side([(-.035, .115), (.035, .115), (.028, TY+.03), (-.028, TY+.03)], .012, s*.052, mat='grey'); b.cyl(.018, .03, s*.065, TY, 0, 'x', 10, .004, 'dark')
    b.box(.116, .014, .07, 0, .12, 0, .003, 'grey')
    g.box(.078, .15, .34, 0, .005, -.1, .008, 'gun'); g.box(.07, .025, .22, 0, .09, -.06, .006, 'gun'); g.box(.045, .03, .06, 0, .09, -.23, .006, 'gun'); g.box(.05, .035, .1, 0, -.085, .02, .006, 'gun'); g.beam((.045, .03, -.2), (.045, .03, -.02), .012, .025, 'dark'); g.cyl(.009, .05, .062, .03, -.09, 'x', 8, .002, 'dark')
    g.lathe([(0, .07), (.032, .07), (.034, .09), (.027, .1), (.027, .6), (.032, .605), (.034, .63), (.024, .65), (.012, .655), (.012, .7), (.006, .7), (.006, .67), (0, .67)], 0, .02, 0, 'z', 16, 'gun'); [g.cyl(.0085, .058, 0, .02, .13+.045*k, ax, 6, .001, 'black') for k in range(11) for ax in 'xy']
    g.tube(bend([(0, -.02, -.27), (0, -.02, -.32), (0, -.13, -.33), (0, -.14, -.27)], .025, 3), .013, 8, 'dark'); g.box(.03, .1, .045, 0, -.06, -.3, .01, 'dark')
    g.box(.1, .17, .26, -.13, -.03, -.05, .012, 'grey'); g.box(.104, .015, .264, -.13, .06, -.05, .004, 'dark'); g.box(.05, .012, .08, -.065, .055, -.03, .003, 'brass'); [g.lathe([(0, -.03), (.006, -.03), (.006, .02), (0, .035)], -.1+.018*k, .067-.004*k, -.03, 'z', 6, 'brass') for k in range(4)]; g.tube(bend([(-.13-.03, .067, -.08), (-.13-.03, .1, -.08), (-.13-.03, .1, .0), (-.13-.03, .067, .0)], .015, 2), .006, 6, 'dark')
    for s in (-1, 1): g.plate([(s*.05, -.17), (s*.33, -.17), (s*.36, -.05), (s*.36, .27), (s*.3, .33), (s*.05, .33)][::s], .01, m=T(0, 0, .12) @ RX(-.06), c=0, mat='grey'); g.beam((s*.05, .12, .1), (s*.33, .12, .1), .025, .02, 'grey'); g.beam((s*.045, -.05, .05), (s*.2, -.05, .1), .02, .02, 'grey'); [g.bolt(s*a, h, .128, r=.007, ax='z') for a in (.09, .3) for h in (-.12, .22)]
    g.beam((0, .1, .55+.05), (0, .035, .6), .008, .01, 'dark'); g.box(.03, .08, .008, 0, .14, -.18, .003, 'dark')
    if yaw is not None: b.pop(); g.pop()
