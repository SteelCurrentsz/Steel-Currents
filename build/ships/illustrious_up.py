"""Steel Currents: Naval Battles. HMS Illustrious, her island and what stands along her deck's edge, traced off the owner's
photographs of her (five of them, their cameras solved together): metres, x to port, y over her waterline, z forward."""
from common import *
from kriegsmarine import barrel
import math, illustrious as il

XC = -13.4; D0 = 12.34; D1, D2, D3, D4 = 14.76, 16.7, 19.24, 21.45                     # her island's middle line; her flight deck, then deck by deck
def M(half): return [(XC+w, z) for w, z in half]+[(XC-w, z) for w, z in half[::-1] if abs(w) > 1e-6]      # aft to fore down her port side, back down her starboard
def arc(w, z, r, a, b, n=16): return [(w+r*math.sin(t), z+r*math.cos(t)) for t in [math.radians(lerp(a, b, i/n)) for i in range(n+1)]]
def smooth(q, n=5):
    out = []
    for i in range(len(q)-1):
        p0, p1, p2, p3 = q[max(i-1, 0)], q[i], q[i+1], q[min(i+2, len(q)-1)]
        out += [tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a, b, c, d in zip(p0, p1, p2, p3)) for t in [k/n for k in range(n)]]
    return out+[q[-1]]
def bul(p, q, y0, y1, closed=False, lip=.045, th=.06):
    p.wall(q, y0, y1, th, 'grey', closed=closed); p.tube([(x, y1, z) for x, z in q], lip, 6, 'grey', closed=closed)
def house(p, o, y0, y1, dk='deck'): p.prism(o, y0, y1, 'grey', bottom=False, top=False); p.prism(o, y1, y1+.006, dk, bottom=False)
def yaw_(a, b): return math.atan2(-(b[1]-a[1]), b[0]-a[0])
def win(p, a, b, y0, y1, n, out=.02, w=.56):
    """square windows in a wall from a to b (seen from outside, left to right)"""
    for i in range(n):
        t = (i+.5)/n
        with p.at(T(lerp(a[0], b[0], t), (y0+y1)/2, lerp(a[1], b[1], t)) @ RY(yaw_(a, b))): p.box(w+.12, y1-y0+.12, .05, 0, 0, out, .015, 'grey'); p.cube(w, y1-y0, .05, 0, 0, out+.02, 'glass')
def tub(p, x, z, r, y0, y1, floor=None):
    f = y1-1.0 if floor is None else floor; p.lathe([(r, y0), (r, y1), (r-.05, y1+.03), (r-.07, y1), (r-.07, f), (0, f)], x, 0, z, 'y', 32, 'grey'); p.tube([(x+(r+.05)*math.cos(t), y1, z+(r+.05)*math.sin(t)) for t in [2*pi*i/32 for i in range(32)]], .05, 6, 'grey', closed=True)
def rails(p, q, y, **k): lines_on(p, q, y, h=1.05, every=1.5, **k)

AFT = smooth([(-.5, -5.05), (.45, -3.4), (1.1, -1.4), (1.9, .6), (2.5, 3), (3.0, 6), (3.38, 10), (3.6, 13.5)], 4)     # her port side runs in aft in one long curve; her starboard side is straight
def body(front, y=0, aft=AFT): return [(XC+w, z) for w, z in aft]+front+[(XC-3.6, -3.6), (XC-3.2, -4.7), (XC-2.4, -5.05)]
NOSE = smooth([(3.62, 24), (4.15, 26), (4.45, 28.4), (4.0, 30.5), (2.6, 32.0), (0, 32.5)], 5); DR_ = 3.0; ZD = 29.5              # her bridge's foot; the drum of her bridge
WING = smooth([(3.62, 24.35), (4.5, 24.7), (5.0, 25.4), (5.15, 27), (5.15, 29.4), (4.8, 31.2), (3.7, 32.8), (2.0, 33.7), (0, 33.95)], 5)
OER = [(0, 31.15, 1.02, 22.66), (-.0, 28.95, 1.12, 23.45), (1.75, 24.35, 1.2, 24.72), (.35, 3.3, 1.12, 20.4), (0, 5.5, 1.05, 22.85)]        # twin Oerlikons: across, along, tub, its rim
POM = [(13.6, 19.0, 10.46), (13.6, -1.1, 10.46), (-14.1, 49.3, D0+.65), (XC, 37.4, D0+.6), (XC-.1, -2.9, D2+.06), (-13.1, -12.0, D0+.35)]
SIDE_OER = [(15.1, 31.2), (-16.2, 40.6)]


def island(out):
    A = P('Island'); A.crease = 30; out.append(A); fr = M(NOSE); px = XC+3.6
    f0 = [(px, 36.6)]+[(XC+w, z) for w, z in smooth([(3.6, 36.6), (2.9, 38.3), (1.5, 39.9), (-.3, 40.7)], 5)[1:]]+[(XC-2.2, 40.7), (XC-3.6, 39.2)]
    o0 = body([(px, 24)]+f0)
    # the long low house she stands on, its white deck before the bridge, the pom-pom's pen in its fore end
    cut = 34.3; low = body([(px, 24), (px, cut), (XC-3.6, cut)]); house(A, low, D0-.05, D1, 'grey'); pen = [(px, cut)]+f0+[(XC-3.6, cut)]; bul(A, pen, D0-.05, D1, th=.08); A.prism([(XC+(x-XC)*.985, 37.4+(z-37.4)*.985) for x, z in pen], D0, D0+.5, 'deck', bottom=False)
    pass
    l1 = body(fr); A.prism(l1, D1, D2, 'grey', bottom=False, top=False); A.prism(l1, D2, D2+.006, 'deck', bottom=False)
    A2 = [(w, z) for w, z in AFT if z > .9]; up = [(XC+1.55, .5), (XC+2.05, .9)]+[(XC+w, z) for w, z in A2]
    l2 = up+[(px, 27.6), (XC-3.6, 27.6), (XC-3.6, .5)]; A.prism(l2, D2, D3, 'grey', bottom=False, top=False); A.prism(l2, D3, D3+.006, 'deck', bottom=False)
    # forward of her funnel her upper house to the bridge's roof; the casing her funnel stands on, narrower, with its one step
    u0 = [(px, 17.0), (px, 27.6), (XC-3.6, 27.6), (XC-3.6, 17.0)]; A.prism(u0, D3, D4, 'grey', bottom=False, top=False); A.prism(u0, D4, D4+.006, 'deck', bottom=False)
    bul(A, [(px, 16.9), (px, 24.0)], D4-.05, 22.45); bul(A, [(XC-3.6, 24.0), (XC-3.6, 16.9)], D4-.05, 22.45)
    ca = M(smooth([(0, 6.45), (1.6, 6.75), (2.7, 7.9), (3.3, 10.4)], 4)+[(3.45, 17.05)]); A.prism(ca, D3, D4, 'grey', bottom=False, top=False); A.prism(ca, D4, D4+.006, 'deck', bottom=False)
    for s in (1, -1):
        w = lambda q: [(XC+s*a, z) for a, z in q]
        ga = w([(4.05, 19.4), (4.05, 15.9)]); A.prism((lambda o: o if s > 0 else o[::-1])(w([(3.5, 19.4), (4.05, 19.4), (4.05, 15.6), (3.5, 15.6)])), 21.25, D4, 'grey'); bul(A, [(XC+s*3.6, 19.4)]+ga, 21.3, 22.42)
        lx, lz = XC+s*3.95, 14.9; A.lathe([(.5, 20.84), (.98, 20.86), (.98, 21.95), (.92, 21.97), (.92, 21.0), (0, 21.0)], lx, 0, lz, 'y', 32, 'grey'); il.lamp18(A, lx, 21.05, lz, s*1.4)
        A.lathe([(.5, 20.72), (.9, 20.76), (.9, 21.8), (.84, 21.82), (.84, 20.9), (0, 20.9)], XC+s*4.5, 0, 25.0, 'y', 32, 'grey'); il.lamp18(A, XC+s*4.5, 20.95, 25.0, s*1.3)     # her great signal lamp abaft the bridge, each side
        e = w([(3.45, 13.6), (3.3, 10.4), (2.7, 7.9), (1.6, 6.75)]); rails(A, e, D4)
        A.rungs(XC+s*2.9, D3, D4+.9, 7.5, 'z-', .42, .33, .1)
    # the side deck abreast her funnel, its rail and lip with five small lockers under it, her after rails
    q = [(px+.12, 16.9), (px+.12, 13.5), (XC+3.5, 10), (XC+3.12, 6.0), (XC+2.6, 3.0), (XC+2.1, .9), (XC+1.5, .45)]; rails(A, q, D3); rails(A, [(XC+1.4, .45), (XC-3.5, .45), (XC-3.5, 16.9)], D3)
    A.tube([(x+.1, D3-.02, z) for x, z in q[:-1]], .09, 8, 'grey')
    for z in (13.3, 12.1, 10.9, 9.7, 8.5, 7.3): w_ = il.lerp(3.12, 3.6, min(1, (z-6)/7.5)); A.box(.34, .26, .5, XC+w_+.17, D3-.3, z, .03, 'grey')
    # scuttles where the photographs have them
    for z, y in ((22.54, 20.74), (20.42, 20.74), (18.11, 20.74), (22.4, 18.35), (20.2, 18.35), (18.0, 18.35), (24.2, 15.95), (22.3, 15.95), (20.1, 15.95), (17.9, 15.95), (26.33, 14.0), (23.6, 14.0), (20.4, 13.75), (18.26, 14.0)):
        for s in (1, -1): A.port(XC+s*3.6, y, z, 'x+' if s > 0 else 'x-', .17)
    for z, y in ((5.61, 16.14), (3.2, 16.14), (.95, 16.14), (-.3, 16.14), (4.6, 13.9), (2.16, 13.9)):
        w0 = next(lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(AFT, AFT[1:]) if a[1] <= z <= b[1]); w1 = next(lerp(a[0], b[0], (z+.5-a[1])/(b[1]-a[1])) for a, b in zip(AFT, AFT[1:]) if a[1] <= z+.5 <= b[1]); A.push(T(XC+w0, y, z) @ RY(pi/2+math.atan2(w1-w0, .5))); A.port(0, 0, 0, 'z+', .17); A.pop(); A.port(XC-3.6, y, z, 'x-', .17)
    for s, sd in ((1, 'x+'), (-1, 'x-')):
        [A.door(XC+s*3.62, D0+.14, z, sd, .8, 1.75) for z in (21.5, 17.0)]; A.box(.16, .75, .5, XC+s*3.68, D0+1.0, 23.1, .04, 'grey'); A.box(.16, .75, .5, XC+s*3.68, D0+1.0, 17.9, .04, 'grey'); A.rungs(XC+s*3.62, D0+.1, D1, 32.9, sd, .5, .34, .1); A.door(XC+s*3.62, D0+.14, 31.0, sd, .8, 1.75)
    # a long spar stowed along her port side
    A.tube([(px+.2, 16.72, 24.0), (px+.2, 16.72, 12.6)], .05, 8, 'rail')
    # the pom-pom's round stage at her after end, standing out to port over her side: its floor, its bulwark, its boat-shaped foot
    o = smooth([(3.0, .35), (3.75, -.7), (4.0, -2.3), (3.7, -4.0), (2.3, -5.25), (0, -5.9), (-2.2, -5.9), (-3.7, -4.9), (-4.0, -3.0), (-3.6, -.2)], 5); q = [(XC+w, z) for w, z in o][::-1]
    k = lambda f, y: [(XC-.1+(x-XC+.1)*f, y, -2.6+(z+2.6)*f) for x, z in q]; A.loft([k(.55, 15.95), k(.83, 16.2), k(1, D2-.05)], 'grey', caps=True); A.prism(q, D2, D2+.006, 'deck', bottom=False); bul(A, q, D2-.1, 17.98)
    A.door(XC+.2, D2+.1, .5-.03, 'z-', .8, 1.8)


def bridge(out):
    B = P('Bridge'); B.crease = 30; out.append(B)
    drum = arc(0, ZD, DR_, 90, 0, 14); hs = [(3.0, 27.5)]+drum; o = M(hs); B.prism(o, D2, 22.45, 'grey', bottom=False, top=False); B.prism(o, D4, D4+.02, 'deck', bottom=False)
    # the broad walk round her lower bridge, its bulwark, the wind screen carried out before it on knees
    w_ = M(WING); deck = w_; B.prism(deck, D2-.12, D2, 'grey'); B.prism(deck, D2, D2+.02, 'deck', bottom=False); bul(B, w_, D2-.1, 18.16, lip=.06)
    fr = [(w, z) for w, z in WING if z > 31.0]; sc = [(w*(1+.36/max(3.9, math.hypot(w, z-29.2))), 29.2+(z-29.2)*(1+.36/math.hypot(w, z-29.2))) for w, z in fr]; q = M(sc)
    bul(B, q, 17.42, 18.1, lip=.03, th=.04); B.tube([(x, 17.42, z) for x, z in q], .03, 5, 'grey')
    L = [0]; [L.append(L[-1]+math.dist(a, b)) for a, b in zip(q, q[1:])]
    from vanguard_up import fin
    for i in range(1, 12):
        d = L[-1]*i/12; j = next(j for j in range(len(q)-1) if L[j+1] >= d); t = (d-L[j])/(L[j+1]-L[j]); x, z = lerp(q[j][0], q[j+1][0], t), lerp(q[j][1], q[j+1][1], t); r = math.hypot(x-XC, z-29.2); ux, uz = (x-XC)/r, (z-29.2)/r
        fin(B, [(x, 17.44, z), (x-ux*.36, 17.44, z-uz*.36), (x-ux*.36, 16.95, z-uz*.36)], th=.05); fin(B, [(x, 18.1, z), (x-ux*.34, 18.1, z-uz*.34), (x-ux*.34, 18.02, z-uz*.34), (x, 17.5, z)], th=.04)
    # her lower bridge's ports and her compass platform's: nine to a row round the drum, two more each side abaft them
    for y0, y1, rows in ((18.02, 18.72, 5), (20.42, 21.08, 4)):
        for i in range(-4, 5):
            t = math.radians(i*20.5); x, z = XC-DR_*math.sin(t), ZD+DR_*math.cos(t)
            with B.at(T(x, (y0+y1)/2, z) @ RY(-t)): B.box(.62, y1-y0+.1, .05, 0, 0, 0, .015, 'grey'); B.cube(.54, y1-y0, .06, 0, 0, .012, 'glass'); B.lathe([(.2, .045), (.23, .045), (.23, .06), (.2, .06)], 0, 0, 0, 'z', 20, 'brass') if i in (-2, 2) else None
        for s in (1, -1):
            for z in (28.55,): B.box(.05, y1-y0+.1, .66, XC+s*DR_, (y0+y1)/2, z, .015, 'grey'); B.cube(.06, y1-y0, .54, XC+s*(DR_+.012), (y0+y1)/2, z, 'glass')
    B.tube([(x, 19.24, z) for x, z in M([(3.02, 27.6)]+arc(0, ZD, 3.02, 90, 0, 14))], .03, 5, 'grey'); B.tube([(x, 21.42, z) for x, z in M([(3.02, 27.6)]+arc(0, ZD, 3.02, 90, 0, 14))], .03, 5, 'grey')
    bul(B, M([(3.0, 27.5)]+arc(0, ZD, 3.0, 90, 0, 14)), 22.4, 22.6)
    lobe = smooth([(3.6, 25.25), (4.35, 25.4), (4.75, 26.4), (4.75, 27.9), (4.15, 29.2), (3.0, 29.75), (2.2, 29.9)], 5); top = smooth([(3.6, 26.0), (3.95, 26.4), (4.35, 27.4), (4.35, 28.7), (3.75, 29.7), (2.9, 30.25)], 5)
    for s in (1, -1):
        fl = lambda q: [(XC+s*w, z) for w, z in q]; od = lambda q: q if s > 0 else q[::-1]
        l = fl(lobe); c = od(l+[(XC+s*2.0, 29.0), (XC+s*2.0, 25.25)]); B.prism(c, 19.05, 19.26, 'grey'); B.prism(c, 19.25, 19.29, 'deck', bottom=False); bul(B, l, 19.08, 20.36)
        t_ = fl(top); c = od(t_+[(XC+s*2.0, 30.0), (XC+s*2.0, 26.1)]); B.prism(c, 21.36, 21.5, 'grey'); B.prism(c, 21.49, 21.53, 'deck', bottom=False); bul(B, t_, 21.38, 22.5)
        for w, z in ((4.15, 28.5), (4.45, 27.6), (4.35, 26.7)): B.rod((XC+s*w, 20.3, z), (XC+s*w, 21.4, z), .04, 6, 'grey')
        for w, z in ((4.5, 26.6), (4.5, 25.8)): B.box(.24, 2.35, .16, XC+s*w, D2+1.18, z, .03, 'grey')              # the two posts that carry her wing
        B.door(XC+s*3.02, D2+.1, 26.3, 'x+' if s > 0 else 'x-', .75, 1.8) if False else None; B.door(XC+s*3.62, D2+.1, 25.1, 'x+' if s > 0 else 'x-', .75, 1.8)
        B.port(XC+s*3.62, 20.85, 24.9, 'x+' if s > 0 else 'x-', .17)
    # the stepped top of her bridge: three rising decks, a gun's tub at the fore end of each of the lower two, her rangefinder, her director on its stalk
    a = M([(1.9, 24.0), (1.9, 28.2)]+arc(0, 28.95, 1.16, 90, 0, 10)); B.prism(a, D4, 23.0, 'grey', bottom=False, top=False); B.prism(a, 22.95, 23.0, 'deck', bottom=False); bul(B, M([(1.9, 27.3), (1.9, 28.2)]+arc(0, 28.95, 1.16, 90, 0, 10)), 22.95, 23.42)
    w = M([(1.9, 24.0), (1.9, 27.2)]); rails(B, [p for p in w[:2]], 23.0); rails(B, [p for p in w[2:]], 23.0)
    for x, z, r, y in OER: tub(B, XC+x, z, r, {22.66: D4, 23.45: 22.9, 24.72: D4, 20.4: D3, 22.85: 21.3}[y], y)
    B.lathe([(1.02, 22.9), (1.02, 24.6), (.95, 24.63), (.95, 23.9), (0, 23.9)], XC, 0, 26.95, 'y', 32, 'grey'); B.lathe([(.26, 23.9), (.26, 24.75), (.5, 24.85), (.5, 25.15), (0, 25.3)], XC, 0, 26.95, 'y', 20, 'grey')
    with B.at(T(XC, 25.15, 26.95) @ RY(.5)): B.cyl(.17, 2.3, 0, 0, 0, 'x', 16, .02, 'grey'); [B.cyl(.24, .34, s*1.2, 0, 0, 'x', 16, .03, 'grey') for s in (1, -1)]; B.box(.9, .5, .6, 0, 0, 0, .05, 'grey')
    director(B, XC-.05, 24.55)
    # the tub abaft her funnel stands out over her deck on a web, its ready box on its back
    B.box(1.9, 1.7, .16, XC, 22.2, 4.42, .03, 'grey'); [B.cube(1.6, .05, .04, XC, 21.55+.18*i, 4.32, 'dark') for i in range(8)]; [fin(B, [(XC+s*.6, 21.4, 4.5), (XC+s*.6, 21.4, 6.5), (XC+s*.6, 20.2, 6.5)]) for s in (1, -1)]


def director(B, x, z):
    "her high angle director: a stalk, an open round house with a rangefinder's arms, a radar's lattice trough over it"
    B.lathe([(.66, D4), (.66, 22.9), (.55, 23.0), (.55, 26.36), (0, 26.36)], x, 0, z, 'y', 28, 'grey'); B.rungs(x, 23.1, 25.9, z-.56, 'z-', .34, .3, .08)
    with B.at(T(x, 0, z) @ RY(.1)):
        B.lathe([(0, 26.35), (.95, 26.35), (1.2, 26.55), (1.25, 26.75), (1.25, 27.85), (1.32, 27.9), (1.2, 27.95), (1.2, 27.1), (0, 27.1)], 0, 0, 0, 'y', 40, 'grey')
        B.box(1.0, 1.55, .9, 0, 26.7, 1.05, .05, 'grey'); [B.cube(.26, .26, .05, q*.24, 27.1, 1.52, 'glass') for q in (1, -1)]
        for s in (1, -1): B.cyl(.3, .5, s*1.35, 27.0, .1, 'x', 20, .04, 'grey'); B.cyl(.2, .7, s*1.75, 27.0, .1, 'x', 20, .03, 'grey'); B.box(.5, .5, .6, s*.9, 26.2, -.5, .04, 'grey')
        B.box(.7, .5, .8, 0, 27.5, 0, .05, 'dark')
        for s in (1, -1): [B.rod((s*.7, 27.9, q), (s*.85, 28.35, q*.4), .03, 5, 'grey') for q in (.5, -.5)]
        for i in range(8): u = -1.45+2.9*i/7; B.tube([(u, 28.45+.5*math.sin(t), .15+.85*math.cos(t)) for t in [pi*.15+pi*.95*k/6 for k in range(7)]], .035, 4, 'grey')
        for k in range(7): t = pi*.15+pi*.95*k/6; B.rod((-1.45, 28.45+.5*math.sin(t), .15+.85*math.cos(t)), (1.45, 28.45+.5*math.sin(t), .15+.85*math.cos(t)), .03, 4, 'grey')


def funnel(out):
    F = P('Funnel'); F.crease = 34; out.append(F); zc = 11.9; hl, hw = 5.13, 2.05
    def ov(d, y, n=56): return [(XC+(hw+d)*math.copysign(abs(math.sin(t))**.95, math.sin(t)), y, zc+(hl+d)*math.copysign(abs(math.cos(t))**1.0, math.cos(t))) for t in [2*pi*i/n for i in range(n)]]
    F.loft([ov(0, D4-.3), ov(0, 26.95), ov(.05, 27.0)], 'grey', caps=False); F.loft([ov(.05, 27.0), ov(.2, 27.1), ov(.22, 27.3), ov(.05, 27.42), ov(-.12, 27.36), ov(-.14, 26.2)], 'black', caps=False)
    F.add(ov(-.13, 26.25), [tuple(range(56))], 'black'); F.add(ov(-.13, 26.25), [tuple(range(56))[::-1]], 'black'); F.tube(ov(.012, 24.55), .022, 5, 'grey', closed=True); F.tube(ov(.03, D4+.08), .06, 6, 'grey', closed=True)
    top = ov(-.05, 27.4); n = len(top)
    for z in [zc+hl*k for k in (-.78, -.52, -.26, 0, .26, .52, .78)]:                                          # the cage over its mouth
        w = hw*math.sqrt(max(0, 1-((z-zc)/hl)**2))**.9; c = .62*math.sqrt(1-((z-zc)/hl)**2*.9); F.tube([(XC+w*math.cos(t), 27.4+c*math.sin(t), z) for t in [pi*i/10 for i in range(11)]], .045, 5, 'black')
    for u in (-.5, 0, .5): F.tube([(XC+hw*u*math.sqrt(max(0, 1-k*k)), 27.4+.62*math.sqrt(max(0, 1-k*k*.9-u*u*.8)), zc+hl*k) for k in [-.95+1.9*i/16 for i in range(17)]], .04, 5, 'black')
    F.lathe([(.26, 26.5), (.26, 28.5), (.34, 28.52), (.34, 28.62), (.2, 28.62), (.2, 27.5)], XC+.2, 0, zc+2.2, 'y', 20, 'black')
    for i in range(0, 56, 4): x, y, z = ov(.03, 26.5)[i]; F.box(.16, .2, .16, x, y, z, .03, 'grey')
    sf = lambda z: hw*abs(math.sin(math.acos(max(-1, min(1, math.copysign(abs((z-zc)/hl)**1.0, z-zc))))))**.95
    for s in (1, -1): F.rungs(XC+s*sf(15.0), D4+.2, 26.5, 15.0, 'x+' if s > 0 else 'x-', .46, .36, .14)
    # a small railed gallery round its fore side with a whistle over it; two lamp brackets on its after side
    g = ov(.72, 24.55); g = [(x, z) for x, y, z in g if z > zc+hl-.75]; g.sort(key=lambda p: -p[0]); b = [(x, z) for x, y, z in ov(-.05, 0) if z > zc+hl-1.4]; b.sort(key=lambda p: p[0]); F.prism((g+b), 24.5, 24.56, 'grey'); rails(F, g, 24.56)
    F.beam((XC+.9, 25.75, zc+hl-.25), (XC+.9, 25.75, zc+hl+.5), .1, .06, 'grey'); F.lathe([(.07, 0), (.1, .3), (.17, .42), (0, .42)], XC+.9, 25.78, zc+hl+.3, 'y', 12, 'brass')
    for y in (24.9, 26.6): F.beam((XC, y, zc-hl+.05), (XC, y+.18, zc-hl-.55), .08, .07, 'grey'); F.beam((XC, y-.4, zc-hl+.05), (XC, y+.1, zc-hl-.5), .05, .05, 'grey'); F.cyl(.09, .2, XC, y+.28, zc-hl-.5, 'y', 12, .02, 'grey')


def mast(out):
    W = P('Mast'); W.crease = 30; out.append(W); x, z = XC+.3, 20.95
    W.tube([(x, D4, z), (x, 30.0, z)], .29, 24, 'grey'); [W.tube([(x+s*2.5, D4, 17.5), (x+s*.25, 29.2, 20.45)], .2, 18, 'grey') for s in (1, -1)]; W.rungs(x, D4+.2, 28.2, z-.29, 'z-', .38, .32, .16)
    o = [(x+1.15, z-1.7), (x+1.15, z+.6), (x+.6, z+1.2), (x-.6, z+1.2), (x-1.15, z+.6), (x-1.15, z-1.7)]; W.prism(o, 28.2, 28.3, 'grey'); rails(W, o+o[:1], 28.3); W.lathe([(.3, 27.4), (.75, 28.2)], x, 0, z, 'y', 20, 'grey')
    W.lathe([(.3, 29.98), (1.68, 30.0), (1.68, 32.55), (1.62, 32.6), (.28, 33.2), (.22, 33.3)], x, 0, z-.05, 'y', 48, 'grey'); [W.tube([(x+1.69*math.cos(t), y, z-.05+1.69*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]], .03, 5, 'grey', closed=True) for y in (30.08, 32.5)]
    [W.beam((x+.25*a, 29.3, z+.25*b), (x+1.1*a, 29.98, z-.05+1.1*b), .09, .09, 'grey') for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    W.rungs(x, 28.3, 32.5, z-1.75, 'z-', .36, .32, .08); W.tube([(x-3.95, 29.95, z+.2), (x+3.95, 29.95, z+.2)], .09, 10, 'grey')
    W.lathe([(.24, 33.2), (.2, 36.0), (.17, 39.3), (0, 39.3)], x, 0, z, 'y', 18, 'grey')
    for r in (1.39, 1.15):                                                                                  # two square loops of an aerial, on their points, crossing
        for m in (Matrix.Identity(4), RY(pi/2)):
            with W.at(T(x, 35.48, z) @ m): W.tube([(0, r*.87, 0), (r, 0, 0), (0, -r*.87, 0), (-r, 0, 0)], .035, 5, 'grey', closed=True)
        if r < 1.2: break
    for s in (1, -1): W.beam((x+s*.12, 37.9, z), (x+s*.05, 38.5, z-2.85), .07, .07, 'grey'); W.beam((x+s*.12, 38.5, z), (x+s*.05, 38.52, z-2.85), .06, .06, 'grey'); [W.rod((x+s*.1, 38.05+.13*i, z-.7*i), (x+s*.1, 38.5, z-.7*i-.35), .025, 4, 'grey') for i in range(4)]
    z1 = z-.5; W.lathe([(.14, 38.2), (.17, 39.2), (.1, 39.9), (.06, 40.1), (.045, 44.3), (0, 44.3)], x, 0, z1, 'y', 14, 'grey')
    def cage(x, z, y0, y1, r, mid=True):
        for y in (y0, y1)+(((y0+y1)/2,) if mid else ()): [W.rod((x-r*c, y, z-r*s), (x+r*c, y, z+r*s), .025, 5, 'grey') for c, s in ((1, 0), (0, 1))]
        [W.rod((x+r*c, y0, z+r*s), (x+r*c, y1, z+r*s), .012, 4, 'rail') for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1))]
    cage(x, z1, 40.76, 44.23, .9)
    # the pole mast at her after port quarter: it stands on the flight deck against her side; a top, a topmast with a cage aerial
    px, pz = -11.3, -.55; W.tube([(px, D0, pz), (px-.25, 22.5, pz-.1)], .19, 18, 'grey'); W.lathe([(.2, 20.75), (.95, 21.1), (.95, 21.17), (0, 21.17)], px-.2, 0, pz-.45, 'y', 28, 'grey')
    W.beam((px-.2, 21.5, pz), (px-.2, 21.5, pz-.6), .07, .07, 'grey'); W.beam((px-.2, 22.3, pz), (px-.2, 22.3, pz-.6), .07, .07, 'grey'); W.tube([(px-.2, 21.4, pz-.55), (px-.3, 24.2, pz-.5)], .08, 12, 'grey'); W.tube([(px-.3, 24.2, pz-.5), (px-.4, 27.65, pz-.45)], .05, 10, 'grey'); cage(px-.36, pz-.47, 24.28, 27.6, .9)
    W.rod((px-.35, 26.0, pz-.5), (px-.4, 27.5, pz-1.3), .022, 4, 'grey')


def edge(out):
    "what is along her deck's edge and her side: pom-pom stages, the domed directors, the small guns' tubs, her searchlights, her wireless masts swung out"
    E = P('Deck_Stations'); E.crease = 32; out.append(E); from vanguard_up import fin
    def dome(x, z, s, base, dn=0):
        E.push(T(0, dn, 0)); base = min(base-dn, 9.2)
        E.lathe(([(0, base), (.97, base), (.97, 10.15), (.55, 10.18)] if z > 0 else [(0, base), (.5, base), (.72, 9.6), (1.05, 11.2)])+[(.55 if z > 0 else 1.05, 11.95), (.75, 12.05), (1.1, 12.35), (1.28, 12.6), (1.28, 13.7), (1.42, 13.72), (1.42, 13.8)]+[(1.4*math.cos(t), 13.8+1.34*math.sin(t)) for t in [pi/2*i/10 for i in range(1, 11)]], x, 0, z, 'y', 44, 'grey')
        with E.at(T(x, 13.05, z) @ RY(s*.9)): [(E.cyl(.27, .45, q*1.4, 0, .1, 'x', 20, .03, 'grey'), E.cyl(.19, .6, q*1.75, 0, .1, 'x', 20, .03, 'grey')) for q in (1, -1)]; E.box(1.1, 1.3, .5, 0, -.2, 1.2, .05, 'grey'); [E.cube(.24, .3, .05, q*.3, .1, 1.47, 'glass') for q in (1, -1)]
        for m in (0, pi/2): E.tube([(x+1.43*math.cos(t)*math.cos(m+.5), 13.8+1.37*math.sin(t), z+1.43*math.cos(t)*math.sin(m+.5)) for t in [pi*i/20 for i in range(21)]], .025, 5, 'grey')
        E.pop()
    dome(14.8, 38.8, 1, 7.5); dome(14.75, -50.9, 1, 7.74, -1.0); dome(-14.75, -50.9, -1, 7.74)
    for gz in (19.0, -1.1):                                                                                  # her two stages to port: a deep curved pan, a low bulwark
        o = smooth([(11.0, gz-5.0), (13.9, gz-4.6), (15.9, gz-2.4), (16.0, gz+1.2), (14.9, gz+3.6), (12.9, gz+4.6), (11.0, gz+4.6)], 5); k = lambda f, y: [(10.9+(x-10.9)*f, y, gz+(z-gz)*(.35+.65*f)) for x, z in o]
        E.loft([k(.74, 9.2), k(.93, 9.75), k(1, 10.15), k(1, 10.4)], 'grey', caps=True); E.prism(o[::-1] if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(o, o[1:]+o[:1]))*1 < 0 else o, 10.36, 10.44, 'deck', bottom=False); bul(E, o, 10.3, 11.42)
        for d in (-3.2, 0, 3.2): fin(E, [(14.2, 9.5, gz+d), (14.2, 7.9, gz+d*.8), (15.1, 9.7, gz+d)])
    for x, z in SIDE_OER:
        if x > 0: E.lathe([(.12, 8.85), (.55, 10.4), (.98, 10.5), (.98, 11.92), (.92, 11.95), (.92, 10.95), (0, 10.95)], x, 0, z, 'y', 32, 'grey'); E.box(1.6, .5, .9, x-.9, 10.6, z, .03, 'grey')
        else: tub(E, x, z, 1.05, D0-.3, D0+1.0, D0+.02)
    # her foremost pom-pom's pen on the deck before her island: two curved screens, the after one the higher
    a = [(-11.6, 48.6), (-11.9, 50.6), (-13.0, 52.1), (-14.6, 52.8), (-16.4, 52.6)]; bul(E, smooth(a, 5), D0-.02, 14.1); bul(E, smooth([(-12.2, 45.9), (-11.5, 47.2), (-11.55, 48.6)], 5), D0-.02, 14.1); bul(E, smooth([(-16.6, 52.5), (-16.8, 49), (-16.6, 45.9)], 5), D0-.3, 13.5)
    E.lathe([(1.75, D0-.02), (1.75, D0+.64), (0, D0+.64)], -14.1, 0, 49.3, 'y', 40, 'grey'); bul(E, smooth([(-16.0, -10.2), (-16.5, -12), (-15.9, -14), (-14.4, -15.2)], 5), D0-.02, 13.5)
    for s in (1, -1):                                                                                        # searchlights: bow and quarter, each on a six-sided stage
        for x, z, y, w in ((9.9, 99.3, 10.0, 1.55), (14.3, -62.0, 9.98, 2.1)):
            o = [(x-1.6, z-w), (x+.55, z-w), (x+1.25, z-w*.45), (x+1.25, z+w*.45), (x+.55, z+w), (x-1.6, z+w)]; o = [(s*a, b) for a, b in o]; o = o if s < 0 else o[::-1]; E.prism(o, y-.14, y, 'grey'); E.prism(o, y-.02, y+.02, 'deck', bottom=False); q = [(s*a, b) for a, b in [(x-.2, z-w), (x+.55, z-w), (x+1.25, z-w*.45), (x+1.25, z+w*.45), (x+.55, z+w), (x-.2, z+w)]]; bul(E, q, y-.14, y+(.35 if z > 0 else .06), lip=.04); rails(E, q, y) if z < 0 else None
            E.lathe([(.75, y-1.3), (1.05, y-.14), (0, y-.14)], s*x, 0, z, 'y', 24, 'grey'); il.lamp44(E, s*x, y, z, s*1.3)
    B = P('Wireless_Booms'); out.append(B)
    for s in (1, -1):
        for bx, y, z in ((16.0, 10.6, 54.5), (16.05, 10.4, -8.46), (15.7, 10.3, -40.85), (15.2, 10.4, -68.35)):
            bx = bx if z < 50 else 14.9; x0 = bx-.5; B.box(1.3, 2.55, 1.15, s*(x0-.25), y-1.45, z, .05, 'grey'); B.box(1.9, .1, 1.5, s*(x0-.1), y-2.75, z, .02, 'grey'); B.box(1.6, .08, 1.4, s*(x0-.2), y-.15, z, .02, 'grey'); [fin(B, [(s*(x0+.3), y-.15, z+e), (s*(x0-.4), y-.15, z+e), (s*(x0-.4), y+.95, z+e), (s*(x0-.15), y+.95, z+e)], th=.07) for e in (.42, -.42)]
            H = lambda t: lerp(.42, .12, t); c = lambda t, i, j: (s*(x0+.2+12.4*t), y+.05-.35*t+i*H(t), z+j*H(t)); n = 14
            for i, j in ((1, 1), (1, -1), (-1, -1), (-1, 1)): B.beam(c(0, i, j), c(1, i, j), .06, .06, 'grey')
            for k in range(n):
                for (i, j), (p_, q_) in (((1, 1), (1, -1)), ((1, -1), (-1, -1)), ((-1, -1), (-1, 1)), ((-1, 1), (1, 1))): B.rod(c(k/n, i, j), c((k+1)/n, p_, q_), .018, 3, 'grey')
            tp = [(x0+12.5, y-.3), (x0+13.6, y-.36), (x0+14.6, y-.65), (x0+15.2, y-1.25), (x0+15.45, y-2.0)]; B.tube([(s*a, b, z) for a, b in tp], .05, 7, 'grey'); [B.rod((s*a, b, z-.24), (s*a, b, z+.24), .018, 4, 'grey') for a, b in tp[1:]]


def bow_cap(out, hb, yd):
    "the bull nose of her flight deck: white in the photograph's light, one round roll of plate from side to side, flat ended"
    C = P('Bow_Cap'); C.crease = 30; out.append(C); pr = [(108.45, yd), (109.2, yd-.1), (109.95, yd-.38), (110.5, yd-.8), (110.85, yd-1.3), (110.85, yd-1.65), (110.55, yd-1.92), (109.9, yd-2.0), (108.45, yd-1.95)]
    f = lambda x: 1-.16*max(0, (abs(x)-6.5)/(hb-6.5))**2; xs = [hb*k for k in (-1, -.97, -.9, -.8, -.6, -.3, 0, .3, .6, .8, .9, .97, 1)]
    C.loft([[(x, y, 108.45+(z-108.45)*f(x)) for z, y in pr] for x in xs], 'grey', caps=True)


def turret45(b, g):
    "her twin 4.5-inch as the photographs have it: a low round drum, a shoulder leaning in to a flat oval roof, one wide port with the cradle's hood in it"
    ty, tz, L = .74, .15, 5.06; n = 48; R, R1, h0, h1 = 2.13, 1.6, .9, 1.62; w = 1.0; hole = lambda t, y: abs(R*math.sin(t)) < w and math.cos(t) > 0
    b.lathe([(0, 0), (2.2, 0), (2.2, .05), (0, .05)], ax='y', seg=56, mat='grey'); rg = lambda r, y, dz=0: [(r*math.sin(t), y, r*math.cos(t)+dz) for t in [2*pi*(i+.5)/n for i in range(n)]]; A, B_, C = rg(R, .04), rg(R, h0), rg(R1, h1, -.12); V = A+B_+C
    sk = [i for i in range(n) if abs(R*math.sin(2*pi*(i+1)/n)) < w-.06 and math.cos(2*pi*(i+1)/n) > 0]; F = [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for k in (0, 1) for i in range(n) if i not in sk]
    b.add(V, F, 'grey'); fr = [i for i in range(n) if C[i][2] <= .55]; b.add([C[i] for i in range(n)]+[(x, h1, .55) for x in (-w, w)], [tuple(sorted(range(n), key=lambda i: (i-n//2) % n))] if False else [], 'grey')
    half = [c for c in C if c[0] > w*.93]; o = [(w, h1, half[0][2])]+half+[c for c in C if c[2] < 0 and abs(c[0]) <= w*.93]+[c for c in C if c[0] < -w*.93]+[(-w, h1, half[0][2]), (-w, h1, .45), (w, h1, .45)]; b.add(o, [tuple(range(len(o)))], 'grey')
    b.tube([(x, y, z) for i, (x, y, z) in enumerate(B_) if i not in sk][::1], .02, 5, 'grey') if False else None
    zf = math.sqrt(R*R-w*w); zr = math.sqrt(R1*R1-w*w)-.12
    for s in (1, -1): q = [(s*w, .05, zf), (s*w, h0, zf), (s*w, h1, zr), (s*w, h1, .45), (s*w, .05, .45)]; b.add(q, [tuple(range(5)) if s < 0 else tuple(range(5))[::-1]], 'grey')
    b.slab(-w, w, .05, h1, .40, .45, 'grey'); b.lathe([(w-.02, .0), (w-.02, .05)], 0, 0, 0, 'y', 8, 'grey') if False else None; b.prism([(w, zf), (w, .45), (-w, .45), (-w, zf)], .05, .09, 'grey', bottom=False)
    b.box(1.5, .07, .55, 0, h1+.03, -.75, .03, 'grey'); [b.box(.1, .2, .12, s*1.25, h0+.5, 1.02, .02, 'dark') for s in (1, -1)]
    # the hood that lifts with the guns, a barrel each side of it
    g.side([(ty and tz+1.15*math.cos(t), ty+.95*math.sin(t)) for t in [-.5+2.2*i/14 for i in range(15)]]+[(tz+.05, ty-.3)], .78, 0, mat='grey')
    for x in (-.64, .64): g.side([(tz+1.0*math.cos(t), ty+.85*math.sin(t)) for t in [-.5+2.1*i/12 for i in range(13)]]+[(tz+.05, ty-.3)], .3, x, mat='grey'); barrel(g, x*.8, ty, tz, [(.17, .9), (.165, 1.9), (.14, 1.96), (.125, 3.1), (.098, 3.2), (.082, L-.12), (.09, L-.05)], .0565, L, 24)
    return ty, tz
