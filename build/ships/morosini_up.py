"""Steel Currents: Naval Battles. Francesco Morosini's upperworks, traced off the owner's five pictures of her (2 Jan 2027): a camera was solved for each of the five together off where her
masts, girders, guns and ends stand, and every place and height below was read through them. Plain plate all through: the low angular bridge with its row of square windows and the round
director on a column over it; the tall tapering tower, round before and flat-sided abaft; two swept screens round its foot; the two dark galleries with their flat faces to the sides and aft;
the railed ring, the drum and the radar over them; the gangway to her foremast; two tall flat-sided funnels under slanted hoods, a round-ended gun platform on struts abaft each; the
high-angle directors on tall columns down her sides; the after control on its drum; the long low house and the white hangar on her quarterdeck. z from her middle, y from her waterline."""
from doria_up import *
from doria_up import scr_, rail_
from roma_up import cutter as cutter_

A_, B_, C_, D2, D3, D4 = 6.4, 7.9, 9.5, 11.25, 13.0, 14.65                                     # her decks over the forecastle, one over another
TZ = 23.4; FMZ, TMZ, MMZ = 17.6, 16.9, -4.85                                                       # her tower's middle; her foremast, its topmast; her mainmast
HA = [(8.0, 12.0, 4.5, 12.75), (6.9, -4.9, B_, 14.95)]                                             # the columns of her high-angle directors: where, foot, head
F1, F2 = 10.42, -8.52
from fine import open_boat as ob_
def open_(p, x, y, z, L, B, cover=False): ob_(p, x, y, z, L, B, .95, 0, mat='grey', oars=not cover, cover=cover)
LAMPS = [('sl_eu120', s*x, y, z, s) for x, y, z in ((1.95, 18.07, 18.5), (3.05, 13.57, 10.3), (3.2, 10.37, -9.1)) for s in (1, -1)]
MD = None
def deck_(p, q, y, t=.1, rail=None, h=.95): p.prism(q, y-t, y-.03, 'grey'); cap_(p, q, y)
def house(p, half, y0, y1, lip=.12):
    "a plain walled house off its port outline from her middle line forward to her middle line aft"
    q = both_(half); walls(p, q, y0, y1-.04); p.prism(q, y1-.06, y1-.03, 'grey'); cap_(p, q, y1); p.tube([(x, y1-.04, z) for x, z in q], .045, 6, 'grey', closed=True)
def rails(p, half, y, **k):
    for s in S_: rail_(p, [(s*x, z) for x, z in half], y, **{'h': .95, 'every': 1.5, **k})


# ---- the platform of her 90 mm, the long houses on it --------------------------------------------------------------------------------------
OA = [(0, 37.5), (5.0, 37.6), (7.6, 36.7), (8.5, 30.7), (7.1, 27.3), (6.9, 23.6), (8.8, 21.4), (11.3, 20.4), (11.5, 4.5), (10.0, 2.6), (7.0, .2), (7.0, -2.8), (10.4, -5.9), (11.5, -7.5), (11.4, -22.0), (10.1, -24.2), (8.6, -28.4), (5.9, -33.6), (0, -33.8)]
OB = [(0, 34.5), (4.0, 34.3), (4.75, 30.0), (5.05, 25.9), (5.7, 23.2), (7.4, 20.8), (7.5, -16.3), (5.5, -18.5), (4.65, -20.2), (2.6, -24.9), (2.6, -26.5), (3.6, -26.6), (4.1, -30.2), (4.9, -33.4), (0, -33.5)]
OC = [(0, 29.4), (1.3, 29.3), (2.8, 27.8), (3.1, 25.8), (3.95, 23.1), (4.3, 18.4), (4.3, 7.2), (2.5, 5.6), (0, 5.6)]
def houses(out):
    H = P('Houses'); H.crease = 30; out.append(H); q = both_(OA)
    for (a, b), (c, d) in zip(q, q[1:]+q[:1]): n = max(1, int(math.dist((a, b), (c, d))/2)); H.add([(lerp(a, c, i/n), y(lerp(a, c, i/n), lerp(b, d, i/n)), lerp(b, d, i/n)) for i in range(n+1) for y in (lambda x, z: MD(x, z)-.25, lambda x, z: A_-.03)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n)], 'grey')
    cap_(H, q, A_); H.tube([(x, A_-.05, z) for x, z in q], .05, 6, 'grey', closed=True); house(H, OB, A_-.1, B_); house(H, OC, B_-.1, C_)
    rails(H, [(7.4, 20.6), (7.42, -16.2), (5.45, -18.5), (4.6, -20.2), (2.55, -24.9), (2.55, -26.4)], B_); rails(H, [(2.75, 27.7), (3.05, 25.8), (3.9, 23.1), (4.2, 18.6)], C_); rails(H, [(7.5, 36.5), (8.4, 30.7), (7.05, 27.3), (6.85, 23.6), (8.3, 21.8)], A_); rails(H, [(9.95, -24.3), (8.5, -28.4), (6.2, -32.9)], A_)
    for s in S_:
        sd = 'x+' if s > 0 else 'x-'
        for z in (25.0, 21.4): eye(H, s*lerp(3.1, 4.1, (25.8-z)/7), 8.8, z, s*1.3, .17)
        for z in (29.5, 24.6): eye(H, s*(4.82 if z > 27 else 5.4), 7.3, z, s*1.35, .15)
        for z in (15.4, 13.0, 3.9, 1.7, -9.4, -11.9, -14.3):                                         # the louvred lockers let into her house along the guns
            H.box(.07, 1.25, 1.5, s*7.5, 7.05, z, .02, 'grey'); [H.cube(.05, .07, 1.1, s*7.54, 7.25+.13*k, z, 'dark') for k in range(3)]
        for z in (19.4, 8.4, -1.6, -5.9): H.door(s*7.5, A_+.06, z, sd, .66, 1.25)
        for z in (17.0, -7.4): H.rungs(s*7.5, A_, B_, z, sd, .4, .33, .1)
        H.stairs((s*3.9, B_, 25.6), (s*3.5, C_, 23.5), .6); H.stairs((s*6.2, A_, 23.6), (s*5.4, B_, 25.2), .55)
        # the trays of cowls that reach out to her columns
        for o, v in (([(4.25, 18.2), (5.15, 18.2), (8.0, 13.0), (8.0, 11.2), (4.25, 11.2)], ((5.0, 17.5), (5.5, 16.6), (6.05, 15.7), (6.6, 14.8), (5.0, 14.9), (6.5, 13.0))), ([(4.25, 11.2), (7.8, 11.2), (6.2, 7.2), (4.25, 7.2)], ((6.0, 9.6), (5.6, 8.2)))):
            o = [(s*x, z) for x, z in o]; H.prism(o, 9.35, 10.62, 'grey'); H.tube([(x, 10.62, z) for x, z in o], .035, 6, 'grey', closed=True); [(H.lathe([(.4, 0), (.4, .14), (.36, .18), (.4, .22), (.4, .34), (.34, .4), (.3, .42)], s*x, 10.62, z, 'y', 24, 'grey'), cowl_(H, s*x, 11.02, z, s)) for x, z in v]
def cowl_(p, x, y, z, s):
    p.lathe([(.3, 0), (.31, .16), (.25, .34), (.13, .44), (0, .46)], x, y, z, 'y', 20, 'grey'); p.push(T(x, y+.2, z) @ RY(s*pi/2)); p.ring(.19, .035, 0, .02, .26, 'z', 20, 6, 'grey'); p.lathe([(.17, .27), (0, .27)], 0, 0.02, 0, 'z', 18, 'dark'); p.pop()


# ---- her bridge: a low angular house with a row of square windows, an open deck over it, the director on its column ------------------------
def panes(p, a, b, y0, y1, n, edge=.06):
    "n square windows in a row along a wall from a to b, seen from outside with a at the left, in light frames"
    L = math.dist(a, b); yaw = math.atan2(-(b[1]-a[1]), b[0]-a[0]); p.push(T((a[0]+b[0])/2, (y0+y1)/2, (a[1]+b[1])/2) @ RY(yaw)); w = L/n
    p.cube(L, y1-y0, .03, 0, 0, .012, 'black'); [p.cube(.055, y1-y0, .05, -L/2+w*i, 0, .03, 'grey') for i in range(n+1)]; [p.cube(L+.05, .055, .05, 0, e*(y1-y0)/2, .03, 'grey') for e in (-1, 1)]; p.pop()
BR = [(1.4, 30.75), (3.5, 27.6)]
def bridge(out):
    B = P('Bridge'); B.crease = 28; out.append(B); y0, y1, yd, yt = 11.1, 13.55, 13.2, 14.05
    f = [(0, 30.75)]+BR+[(3.5, 27.45), (1.9, 26.6), (1.9, 24), (0, 24)]; q = both_(f); walls(B, q, y0, yd); B.prism(q, y0, y0+.05, 'grey'); cap_(B, q, yd)
    # the dark recess under it, widening to its foot on the house below
    B.loft([[(x, C_-.03, z) for x, z in both_([(1.0, 28.4), (2.5, 27.0), (2.6, 24.0)])], [(x, y0+.02, z) for x, z in both_([(1.25, 30.1), (3.1, 27.5), (3.1, 24.0)])]], 'grey', caps=False)
    # the bulwark round its open deck, flared a little, a pale lip along its head
    bw = whole_([(0, 30.75)]+BR+[(3.45, 27.15)]); up = lambda k: [(x*(1+.03*k), z+.1*k*(1 if z > 30 else .6)) for x, z in bw]
    scr_(B, up(.6), yd-.25, yt); B.tube([(x, yt, z) for x, z in up(.6)], .055, 7, 'grey')
    n = 6; panes(B, (-1.36, 30.76), (1.36, 30.76), 12.12, 13.0, 5)
    for s in S_:
        a, b = [(s*x, z) for x, z in BR]; e = lambda t: (lerp(a[0], b[0], t), lerp(a[1], b[1], t)); panes(B, *((e(.04), e(.96)) if s > 0 else (e(.96), e(.04))), 12.12, 13.0, 8)
        # the wing abaft it: a low solid screen on its own floor, a corner cut off, out to the side
        w = [(s*x, z) for x, z in ((3.5, 27.5), (4.15, 26.9), (4.05, 25.9), (2.7, 25.0))]; B.prism(w+[(s*1.9, 25.0), (s*1.9, 27.3)], y0, y0+.12, 'grey'); cap_(B, w+[(s*1.9, 25.0), (s*1.9, 27.3)], y0+.15); scr_(B, w, y0, 12.1); B.tube([(x, 12.1, z) for x, z in w], .045, 6, 'grey')
        B.lathe([(.07, 0), (.07, .9), (.2, .95), (.2, 1.12), (0, 1.15)], s*3.7, y0+.1, 26.4, 'y', 14, 'grey'); B.door(s*1.9, y0+.15, 25.9, 'x+' if s > 0 else 'x-', .62, 1.5)
        for x, z in ((1.2, 30.2), (2.3, 28.7), (2.9, 27.7)): B.box(.3, .55, .3, s*x, yd+.28, z, .04, 'grey'); B.lathe([(.05, .55), (.05, .75), (.13, .8), (0, .82)], s*x, yd, z, 'y', 10, 'grey')
    director_(B, 28.3, yd, 14.65, 15.1, 16.85, 1.45, 1.74, .72)
def director_(B, z, y0, yp, yd, yt, r, rp, rc):
    "a round director: its column, a railed platform, the drum with a rangefinder's short square arms"
    drum(B, 0, z, [(rc+.12, y0), (rc, y0+.15), (rc, yp-.35), (rp, yp-.06), (rp, yp), (0, yp)], 48); B.lathe([(rp-.03, yp+.01), (0, yp+.01)], 0, 0, z, 'y', 40, 'deck'); c = [(x, z_) for x, z_ in cir(rp-.06, z, 28)]; rail_(B, c+c[:1], yp, h=.7, every=.95)
    drum(B, 0, z, [(r*.75, yp), (r*.75, yd-.1), (r, yd), (r, yt-.06), (r-.07, yt), (0, yt+.08)], 56)
    for s in S_: B.box(.95, .85, 1.0, s*(r+.28), lerp(yd, yt, .5), z+.1, .03, 'grey'); B.cube(.04, .36, .34, s*(r+.77), lerp(yd, yt, .52), z+.15, 'black'); B.cube(.3, .36, .04, s*(r+.45), lerp(yd, yt, .52), z+.62, 'black')
    drum(B, 0, z, [(.42, yt), (.42, yt+.16), (.36, yt+.2), (0, yt+.2)], 24)
    for a in (.5, 1.5, 2.7, 4.0, 5.3): B.lathe([(.12, 0), (.12, .2), (0, .22)], r*.7*math.sin(a), yt+.02, z+r*.7*math.cos(a), 'y', 12, 'grey')


# ---- the houses under her tower and abaft it, the swept screens, the tower itself ------------------------------------------------------------
def dee(r, aft, w, n=24): return [(w, aft)]+[(r*math.sin(a), TZ+r*math.cos(a)) for a in [lerp(pi/2, 0, i/n) for i in range(n+1)]]     # port half: flat side from aft, round before
def arc_(r, a0, a1, n=30, s=1): return [(s*r*math.sin(a), TZ+r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]
def tower(out):
    B = P('Tower'); B.crease = 30; out.append(B)
    o2 = [(0, 25.5), (2.4, 25.4), (3.6, 24.6), (4.5, 22.5), (4.6, 7.2), (3.1, 5.2), (0, 5.2)]; house(B, [(0, 25.4), (2.3, 25.3), (3.2, 24.4), (3.4, 20), (3.4, 7.4), (2.2, 5.9), (0, 5.9)], C_-.05, D2-.1); deck_(B, both_(o2), D2); rails(B, [(3.5, 24.5), (4.4, 22.5), (4.5, 7.3)], D2)
    house(B, [(0, 24.5), (1.7, 24.4), (2.3, 23.2), (2.3, 13.1), (0, 13.1)], D2-.05, D3); o3 = [(2.75, 21.4), (2.8, 13.0)]; deck_(B, both_([(2.3, 21.6)]+o3), D3+.02); rails(B, o3, D3+.02)
    hz = 16.1; h4 = [(1.35, 21.0), (1.35, 17.4)]; rd = [(1.55*math.sin(a), hz+1.55*math.cos(a)) for a in [lerp(.9, pi, i/14) for i in range(15)]]; house(B, [(0, 21.0)]+h4+rd, D3, D4); rails(B, [(1.3, 17.2)]+[(x*.96, hz+(z-hz)*.96) for x, z in rd], D4)
    for s in S_:
        [eye(B, s*2.31, 12.45, z, s*pi/2, .15) for z in (20.76, 19.85, 18.9, 18.0, 17.06, 15.2)]; [eye(B, s*3.41, 10.4, z, s*pi/2, .15) for z in (22.0, 19.6, 16.4)]; B.door(s*2.31, D2+.05, 14.2, 'x+' if s > 0 else 'x-', .64, 1.45); [eye(B, s*1.36, 13.95, z, s*pi/2, .13) for z in (20.0, 18.2)]
        for k, a in enumerate((1.15, 1.45, 1.75, 2.05, 2.35)): B.push(T(s*1.56*math.sin(a), 13.8, hz+1.56*math.cos(a)) @ RY(s*a)); B.cube(.42, 1.1, .04, 0, 0, 0, 'dark'); [B.cube(.06, 1.0, .05, -.15+.1*j, 0, .01, ('red', 'glass', 'canvas', 'blue')[(j+k) % 4]) for j in range(4)]; B.pop()
        # the lamp's drum beside her foremast, on legs, its lamp on top
        x, z = s*1.95, 18.5; drum(B, x, z, [(1.0, 16.0), (1.1, 16.1), (1.1, 18.0), (1.04, 18.05), (0, 18.05)], 44); B.lathe([(1.02, 18.06), (0, 18.06)], x, 0, z, 'y', 36, 'deck'); [B.beam((x+a, 16.05, z+b), (x+a*.4, D4, z+b*1.3), .1, .1, 'grey') for a in (-.7, .7) for b in (-.7, .7)]; [B.box(.4, .2, .05, x+1.1*s*math.sin(a), 17.3, z+1.1*math.cos(a), .02, 'dark', RY(s*a)) for a in (.35, 1.3, 2.2)]
        c = [(x+1.02*math.sin(a), z+1.02*math.cos(a)) for a in [2*pi*i/20 for i in range(21)]]; rail_(B, c, 18.05, h=.55, every=.8)
    # the tower: round before, flat-sided and narrowing abaft
    lo = both_(dee(2.66, 20.7, 1.5)); hi = both_(dee(2.05, 21.0, 1.25)); B.loft([[(x, D2-.05, z) for x, z in lo], [(x, 19.5, z) for x, z in hi]], 'grey', caps=False); B.tube([(x, 19.5, z) for x, z in hi], .045, 6, 'grey', closed=True); cap_(B, hi, 19.52)
    at_ = lambda y: lerp(2.66, 2.05, (y-D2)/(19.5-D2))
    for s in S_:
        for y in (18.6, 16.6): B.push(T(s*1.7, y, 21.7) @ RY(s*1.45)); B.box(.5, .2, .06, 0, 0, .13, .02, 'dark'); B.pop()
        r = at_(17.2); eye(B, s*r*math.sin(1.2), 16.9, TZ+r*math.cos(1.2), s*1.2, .17)
    # two screens swept round its foot, each on its own floor, rolled at the head
    for r, y0, y1, a1, ex in ((3.35, 13.85, 15.3, 2.05, None), (3.3, 12.2, 13.72, 2.0, (1.75, 26.3))):
        a0 = 0 if ex is None else .62; q = arc_(r, a0, a1); F = q if ex is None else [ex]+q
        if ex is None: o = arc_(r, a1, a0)[:-1]; w = [(-x, z) for x, z in F[:0:-1]]+F; fl = [(x*.985, TZ+(z-TZ)*.985) for x, z in w]; B.prism(fl, y0, y0+.08, 'grey'); cap_(B, fl, y0+.12); scr_(B, w, y0, y1); B.tube([(x, y1, z) for x, z in w], .07, 8, 'grey'); B.tube([(x, y0, z) for x, z in w], .04, 6, 'grey'); continue
        for s in S_: w = [(s*x, z) for x, z in F]; fl = w+[(s*1.6, 21.6), (s*1.6, 26.0)]; B.prism(fl, y0, y0+.08, 'grey'); cap_(B, fl, y0+.12); scr_(B, w, y0, y1); B.tube([(x, y1, z) for x, z in w], .06, 8, 'grey')
    for s in S_:
        for a in (.35, .8, 1.3, 1.75): x, z = s*3.0*math.sin(a), TZ+3.0*math.cos(a); B.box(.3, .5, .3, x, 14.25, z, .04, 'grey', RY(s*a)); B.lathe([(.05, .5), (.05, .72), (.12, .78), (0, .8)], x, 14.0, z, 'y', 10, 'grey')
        B.beam((s*2.3, 13.9, 22.0), (s*3.1, 13.9, 22.0), .1, .12, 'grey')
    # the small railed stage before it with the loop of her direction finder, two stays to its head
    o = [(.95, 25.0), (1.0, 27.0), (.75, 27.9), (0, 28.3)]; q = [(-x, z) for x, z in o]+o[::-1][1:]; deck_(B, q, 17.85, .12); rail_(B, q, 17.85, h=.85, every=.8); B.lathe([(.06, 0), (.06, .7)], 0, 17.85, 27.4, 'y', 10, 'grey'); B.push(T(0, 18.95, 27.4)); B.ring(.42, .045, 0, 0, 0, 'x', 26, 6, 'grey'); B.pop(); [B.rod((s*.85, 17.9, 27.0), (s*.8, 19.4, 25.3), .05, 7, 'grey') for s in S_]; B.box(.5, .1, .6, 0, 17.75, 28.6, .02, 'grey')
    # the two galleries: round before, pinched, then a flat square face to either side and a long one aft
    for y0, y1 in ((20.9, 22.4), (22.9, 24.8)):
        r = 2.0; h = [(0, 20.6), (1.0, 20.65), (3.0, 21.35), (3.07, 22.8), (1.97, 23.12)]+[(r*math.sin(a), TZ+r*math.cos(a)) for a in [lerp(1.5, 0, i/16) for i in range(17)]]
        q = both_(h[1:]); q = h[1:]+[(-x, z) for x, z in h[1:][::-1]]; low = [(x*.96, TZ+(z-TZ)*.97) for x, z in q]
        B.loft([[(x, y0, z) for x, z in low], [(x, y0+.14, z) for x, z in q], [(x, y1-.1, z) for x, z in q], [(x*.985, y1, TZ+(z-TZ)*.985) for x, z in q]], 'grey', caps=True); cap_(B, [(x*.97, TZ+(z-TZ)*.97) for x, z in q], y1+.02)
        ym = (y0+y1)/2
        for s in S_:
            sd = [(s*3.0, 21.35), (s*3.07, 22.8)]; B.tube([(s*x, y, z) for x, y, z in ((3.02, y0+.13, 21.35), (3.02, y1-.08, 21.35), (3.09, y1-.08, 22.8), (3.09, y0+.13, 22.8))], .04, 6, 'grey', closed=True)
            a, b = (s*1.97, 23.12), (s*3.07, 22.8); yaw = s*math.atan2(.32, 1.1); mx, mz = (a[0]+b[0])/2, (a[1]+b[1])/2
            for v in ((ym+.38, ym-.42) if y1-y0 > 1.6 else (ym,)): B.push(T(mx+s*.06, v, mz) @ RY(s*.283)); B.box(.5, .62 if y1-y0 > 1.6 else .95, .06, 0, 0, .0, .02, 'grey'); B.cube(.34, .46 if y1-y0 > 1.6 else .78, .05, 0, 0, .025, 'black'); B.pop()
            for a in (.28, .72, 1.12): B.push(T(s*r*math.sin(a), ym+.18, TZ+r*math.cos(a)) @ RY(s*a)); B.box(.26, .42, .1, 0, 0, .03, .03, 'grey'); B.cube(.14, .26, .04, 0, 0, .09, 'black'); B.pop()
            # the ladders and rails on its after faces
            B.push(T(s*2.0, 0, 21.0) @ RY(s*(pi-.34))); B.rungs(0, y0-.5, y1+.2, .0, 'z+', .4, .3, .14); [B.rod((e, y0+.1, .5), (e, y1-.2, .5), .022, 5, 'rail') for e in (-.9, .0, .9)]; [B.rod((-.9, v, .5), (.9, v, .5), .022, 5, 'rail') for v in (ym-.3, ym+.15, ym+.5)]; B.box(1.9, .05, .5, 0, y0+.1, .25, .01, 'grey'); B.pop()
        B.box(.5, .4, .3, .55, ym+.2, TZ+r+.08, .03, 'grey')
    drum(B, 0, TZ, [(1.14, 19.5), (1.14, 23.0)], 44); drum(B, 0, TZ, [(1.25, 24.7), (1.25, 25.3)], 44)
    # the ring over them, its parapet, the slitted drum inside it
    n = 44; rg = [(2.08*math.sin(a), TZ+.05+2.08*math.cos(a)) for a in [lerp(-2.45, 2.45, i/n) for i in range(n+1)]]+[(.95, 21.15), (-.95, 21.15)]
    B.loft([[(x*.95, 25.05, TZ+(z-TZ)*.95) for x, z in rg], [(x, 25.25, z) for x, z in rg]], 'grey', caps=True); cap_(B, rg, 25.32); rc = rg[:-2]; scr_(B, rc, 25.2, 26.25); B.tube([(x, 26.27, z) for x, z in rc], .07, 8, 'grey')
    drum(B, 0, TZ, [(1.5, 25.3), (1.5, 26.92), (1.44, 27.0), (0, 27.06)], 56)
    for a in (0, .55, -.55, 1.2, -1.2, 1.9, -1.9): B.push(T(1.5*math.sin(a), 26.62, TZ+1.5*math.cos(a)) @ RY(a)); B.box(.42, .17, .05, 0, 0, 0, .03, 'black'); B.pop()
    for a in (.3, .9, 1.5): [B.box(.28, .5, .28, s*1.8*math.sin(a), 25.6, TZ+1.8*math.cos(a), .04, 'grey') for s in S_]
    B.box(.5, .4, .4, 0, 27.25, TZ+.5, .04, 'grey'); B.lathe([(.5, 0), (.4, .08), (0, .08)], 0, 27.0, TZ+.4, 'y', 24, 'grey')
    for s in S_: B.box(.6, .08, .7, s*1.5, 25.1, 25.1, .02, 'grey', RY(s*.7)); B.lathe([(.14, 0), (.14, .3), (0, .32)], s*1.55, 25.14, 25.25, 'y', 12, 'grey')
    # her radar: a post, a round stage, the mattress turned aside, the pole mast
    z = 22.45; drum(B, 0, z, [(.26, 27.0), (.24, 27.75), (.95, 27.82), (.95, 27.92), (0, 27.92)], 30); B.beam((0, 27.3, z), (0, 27.85, z-1.2), .09, .09, 'grey'); B.box(.5, .5, .6, 0, 28.25, z, .04, 'grey'); B.box(.5, .1, 1.3, 0, 27.86, z-1.0, .02, 'grey')
    B.push(T(0, 28.9, 23.9) @ RY(.35))
    for v in (-.42, .42): B.cube(1.75, .78, .03, 0, v, -.38, 'dark'); [B.rod((e, v-.4, .38), (e, v+.4, .38), .014, 4, 'grey') for e in [-.87+.175*i for i in range(11)]]; [B.rod((-.87, v+k, .38), (.87, v+k, .38), .014, 4, 'grey') for k in (-.4, -.2, 0, .2, .4)]; [B.rod((e, v+k, -.38), (e, v+k, .38), .018, 4, 'grey') for e in (-.87, 0, .87) for k in (-.4, .4)]
    B.pop(); B.beam((0, 28.4, z), (0, 28.8, 23.5), .12, .12, 'grey')
    pole(B, (0, 27.9, 21.25), (0, 33.0, 21.25), lambda y: lerp(.085, .03, (y-27.9)/5.1)); [B.rod((-.16, 28.2+.28*i, 21.25), (.16, 28.2+.28*i, 21.25), .016, 4, 'grey') for i in range(12)]; B.rod((-.38, 32.1, 21.25), (.38, 32.1, 21.25), .03, 5, 'grey'); B.rod((0, 32.1, 20.9), (0, 32.1, 21.6), .03, 5, 'grey'); B.rod((0, 31.0, 21.25), (0, 31.2, 22.2), .03, 5, 'grey'); B.lathe([(.14, 0), (.14, .1), (0, .12)], 0, 31.2, 22.2, 'y', 12, 'grey')


# ---- her foremast: the gangway to her tower, the pierced arms, the stages between ------------------------------------------------------------
def arm(p, a, b, h0, h1, holes=5, w=.34):
    "a tapered plate arm pierced with round holes that grow less along it, an edge along its head and foot"
    a, b = Vector(a), Vector(b); d = b-a; L = math.hypot(d.x, d.z); yaw = math.atan2(d.x, d.z); p.push(T(*a) @ RY(yaw-pi/2)); up = d.y; n = 26; cs = [(L*(.16+.72*(i/holes)**.9), lerp(h0, h1, .16+.72*(i/holes)**.9)*.3) for i in range(holes)]
    top = lambda x: up*x/L; bot = lambda x: top(x)-lerp(h0, h1, (x/L)**.9)
    for e in (-1, 1):                                                                                    # its web, cut in strips round each hole
        xs = sorted({0.0, L, *[c+r*math.cos(t) for c, r in cs for t in [pi*k/8 for k in range(9)]]})
        for x0, x1 in zip(xs, xs[1:]):
            m = (x0+x1)/2; c = next(((c, r) for c, r in cs if c-r-1e-6 < m < c+r), None); g = lambda x: (lambda q: q if q > 0 else 0)(0 if not c else math.sqrt(max(0, c[1]**2-(x-c[0])**2)))
            mid = lambda x: (top(x)+bot(x))/2
            for lo, hi in ((((bot(x0), bot(x1)), (mid(x0)-g(x0), mid(x1)-g(x1))), ((mid(x0)+g(x0), mid(x1)+g(x1)), (top(x0), top(x1)))) if c else (((bot(x0), bot(x1)), (top(x0), top(x1))),)):
                v = [(x0, lo[0], e*.03), (x1, lo[1], e*.03), (x1, hi[1], e*.03), (x0, hi[0], e*.03)]; p.add(v, [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], 'grey')
    for f in (top, bot): p.beam((0, f(0), 0), (L, f(L), 0), w if f is top else w*.6, .05, 'grey')
    for c, r in cs: p.ring(r, .03, c, (top(c)+bot(c))/2, 0, 'z', 22, 5, 'grey')
    p.pop()
def mast_(M, zl, zt, y0, yl, yt0, yt1, yy, half, gaff):
    pole(M, (0, y0, zl), (0, yl, zl), lambda y: lerp(.46, .37, (y-y0)/(yl-y0))); pole(M, (0, yt0, zt), (0, yt1, zt), lambda y: lerp(.19, .05, (y-yt0)/(yt1-yt0))); yard_on(M, yy, zt, half, .06); a, b = (0, yy+.2, zt), gaff; M.tube([a, b], .055, 7, 'grey'); [M.cube(.24, .3, .3, 0, y, zt, 'grey') for y in (yy+.1, yy+3.0)]
    M.rungs(0, y0+.4, yl-.3, zl-.44, 'z-', .38, .34, .12); M.lathe([(.14, 0), (.14, .2), (0, .24)], 0, yy+3.2, zt+.3, 'y', 12, 'grey')
def foremast(out):
    M = P('Foremast'); M.crease = 30; out.append(M); mast_(M, FMZ, TMZ, D4, 25.4, 24.0, 35.45, 29.8, 3.75, (0, 32.3, 13.5)); g = 25.5
    o = [(.5, 21.3), (.45, 17.2), (.42, 16.1)]; q = both_(o); deck_(M, q, g+.45, .1); M.loft([[(x, y, z) for x, y, z in ((-.32, g+.36, 21.4), (.32, g+.36, 21.4), (.32, g+.36, 16.6), (-.32, g+.36, 16.6))], [(x, y, z) for x, y, z in ((-.22, g+.2, 21.3), (.22, g+.2, 21.3), (.22, g-.5, 17.0), (-.22, g-.5, 17.0))]], 'grey', caps=True); [rail_(M, [(s*.47, 21.2), (s*.4, 16.2)], g+.45, h=.9, every=1.1) for s in S_]
    M.loft([[(x, y, z) for x, z in ((-.5, 16.0), (.5, 16.0), (.5, 18.1), (-.5, 18.1))] for y in (g-.55, g+.1)], 'grey', caps=True)
    for s in S_: arm(M, (s*.35, g+.38, 16.5), (s*4.5, g+.62, 13.7), 1.0, .22); M.lathe([(.05, 0), (.05, .22), (.2, .25), (.16, .3), (.16, .4), (.22, .44), (0, .5)], s*3.3, g+.5, 14.5, 'y', 14, 'grey'); [M.rod((s*lerp(.5, 4.4, t), g+.3, lerp(16.4, 13.8, t)), (s*lerp(1.3, 2.5, t), D2+.9, lerp(15.0, 13.4, t)), .016, 4, 'rail') for t in (.35, .5, .65, .8, .95)]; M.rod((s*4.45, g+.6, 13.75), (s*3.7, 29.8, TMZ), .014, 4, 'rail')
    # the stages between her tower and the mast, one over another, with their rails and ladders
    for y, x, z0, z1 in ((19.52, 1.15, 21.1, 17.5), (17.6, 1.0, 21.0, 19.0), (16.1, 1.1, 21.0, 18.9)): o = both_([(x, z0), (x*.8, z1)]); deck_(M, o, y, .12); [rail_(M, [(s*x*.97, z0-.1), (s*x*.78, z1+.05)], y, h=.9, every=.9) for s in S_]
    for a, b in ((D4, 16.1), (16.1, 17.6), (17.6, 19.52)): M.stairs((-.55 if b > 17 else .55, a, 19.3), (-.55 if b > 17 else .55, b, 20.5), .5)
    for s in S_: M.beam((s*.9, 19.4, 18.4), (s*.5, 17.6, 20.9), .07, .07, 'grey')


# ---- her funnels and the gun platforms on struts abaft them -----------------------------------------------------------------------------------
def funnel_(A, zc, b, y0, rim, cf, ca, a=1.64):
    "a tall flat-sided oval, three raised bands, a dark flared collar, the hood over it cut aslant, higher before"
    N = 80; O = lambda y, da=0.0, n=3.0, k=1.0: [(math.copysign(abs(math.sin(t))**(2/n), math.sin(t))*(a*k+da), y, zc+math.copysign(abs(math.cos(t))**(2/2.3), math.cos(t))*(b*k+da)) for t in [2*pi*i/N for i in range(N)]]
    A.loft([O(y0, .3), O(y0+.6, .3), O(y0+.62, .02), O(y0+.62)], 'grey', caps=False); A.loft([O(y0+.6), O(rim+.05)], 'grey', caps=False); [A.tube(O(y, .01), .03, 6, 'grey', closed=True) for y in (rim-.42, rim-.72, rim-2.05)]
    A.loft([O(rim-.1, -.1), O(rim-.1, .2), O(rim, .34), O(rim+.16, .36), O(rim+.5, .1), O(rim+.56, -.1)], 'black', caps=False)
    h = lambda z: lerp(ca, cf, min(1, max(0, (z-zc+b)/(2*b)))); H = lambda da, e, y=None: [(x, (h(z)-e) if y is None else y, z) for x, _, z in O(0, da)]
    A.loft([H(-.02, 0, rim+.45), H(0, 0), H(-.07, 0), H(-.09, 0, rim+.6)], 'black', caps=False); A.prism([(x, z) for x, _, z in O(0, -.08)], rim+.55, rim+.62, 'black'); A.tube(H(-.02, 0), .045, 7, 'black', closed=True)
    R = H(-.06, 0); [A.rod(R[i], R[(N-i) % N], .03, 5, 'black') for i in (6, 14, 24, 33)]; [A.rod((x, h(zc+.95*b)+.18, zc+.9*b), (x, h(zc-.95*b)+.18, zc-.9*b), .03, 5, 'black') for x in (-.6, 0, .6)]; A.tube([(x*.9, y+.2, zc+(z-zc)*.93) for x, y, z in R], .028, 5, 'black', closed=True)
    for s in S_:
        x = s*(a+.14); A.lathe([(.17, y0+.3), (.17, rim-.95), (.12, rim-.9), (0, rim-.86)], x, 0, zc-.8, 'y', 18, 'grey')
        [A.lathe([(.09, rim-.45), (.09, rim+.75), (.13, rim+.78), (.13, rim+.95), (0, rim+.95)], s*(.5+.35*k), 0, zc-b-.28+.16*k, 'y', 12, 'black') for k in range(3)]
    A.rungs(-.35, y0+1, rim-.2, zc+b+.0, 'z+', .42, .33, .14); y = rim-1.75; A.box(1.5, .09, .9, 0, y, zc+b+.42, .02, 'grey'); rail_(A, [(-.72, zc+b+.05), (-.72, zc+b+.85), (.72, zc+b+.85), (.72, zc+b+.05)], y+.04, h=.9, every=.7); [A.beam((s*.5, y-.8, zc+b-.02), (s*.5, y, zc+b+.75), .06, .06, 'grey') for s in S_]
def gunstage(A, z0, z1, y, foot, legs, lands):
    "a deck out abaft a funnel with a round end and a solid parapet, on box struts, the stages and stairs under it"
    m = z1+2.9; o = [(2.95, z0), (3.05, m)]+[(3.05*math.sin(a), m-2.9*(-math.cos(a))) for a in [lerp(pi/2, pi, i/16) for i in range(1, 17)]]; q = o[:-1]+[(0, z1)]+[(-x, z) for x, z in o[:-1][::-1]]
    A.prism(q, y, y+.1, 'grey'); cap_(A, q, y+.14); scr_(A, q, y, y+1.05); [A.tube([(x, v, z) for x, z in q], .05, 7, 'grey') for v in (y, y+1.05)]
    for s in S_:
        scr_(A, [(s*2.95, z0), (s*1.7, z0+.1)][::s], y, y+1.05); A.beam((s*1.9, foot, legs), (s*1.9, y+.02, legs), .42, .5, 'grey'); [A.cube(.1, y-foot, .04, s*1.9, (y+foot)/2, legs+e*.25, 'grey') for e in (-1, 1)]
        A.box(.9, .5, .7, s*2.3, y+.4, z0-.5, .04, 'grey'); [A.beam((s*1.7, y-.05, z), (s*2.9, y-.05, z), .1, .14, 'grey') for z in (z0-.6, z0-2.0, legs)]
    for i, v in enumerate(lands):
        r = [(2.15, z0+.3), (2.15, legs-.35)]; f = both_(r); deck_(A, f, v, .1); [rail_(A, [(s*2.12, z0+.2), (s*2.12, legs-.3)], v, h=.9, every=1.2) for s in S_]; rail_(A, [(-2.1, legs-.3), (2.1, legs-.3)], v, h=.9, every=1.1)
        up = (lands+[y+.1])[i+1] if i+1 < len(lands)+1 else y; x = .9 if i % 2 else -.9; A.stairs((x, v, legs+(.1 if i % 2 else 1.7)), (x, up, legs+(1.7 if i % 2 else .1)), .55)
def funnels(out):
    A = P('Funnels'); A.crease = 30; out.append(A); funnel_(A, F1, 2.64, D2, 20.1, 22.25, 20.75); funnel_(A, F2, 2.5, C_-.05, 18.95, 21.45, 19.85)
    B = P('Gun_Stages'); B.crease = 30; out.append(B); gunstage(B, 9.3, 4.25+.9, 16.0, B_, 6.7, [D2, 12.55, 13.95]); gunstage(B, -9.4, -13.7, 16.0, C_, -12.2, [11.0, 12.6, 14.2])
    for s in S_:                                                                                                                 # the lamps' drums hard against the fore funnel, on posts
        x, z = s*3.05, 10.3; drum(B, x, z, [(1.1, 11.85), (1.13, 11.9), (1.13, 13.5), (1.07, 13.55), (0, 13.55)], 46); B.lathe([(1.05, 13.56), (0, 13.56)], x, 0, z, 'y', 36, 'deck'); [B.rod((x+a, 11.9, z+b), (x+a, D2, z+b), .06, 8, 'grey') for a, b in ((.6*s, .7), (.6*s, -.7))]; c = [(x+s*1.0*math.sin(a), z+1.0*math.cos(a)) for a in [lerp(-.3, pi+.3, i/16) for i in range(17)]]; rail_(B, c, 13.55, h=.7, every=.75)
        o = [(s*1.6, 11.3), (s*3.0, 11.3), (s*3.6, 10.3), (s*3.0, 9.2), (s*1.6, 9.2)]; B.prism(o, 11.78, 11.86, 'grey')


# ---- the columns of her high-angle directors, the gangway across between the after pair, her mainmast ---------------------------------------
def hadir(p, x, y, z, s):
    "a dark round house looking out over her side: a sloping windscreen over its front, an eyepiece like an ear at either shoulder, a pale hood"
    p.push(T(x, y, z) @ RY(s*pi/2)); drum(p, 0, 0, [(.72, -.35), (.95, -.3), (.55, -.02), (1.1, .1), (1.72, .12), (1.72, .2), (1.45, .22)], 44)
    n = 40; R = lambda r, y, k=0.0: [(r*math.sin(a), y(r*math.cos(a)) if callable(y) else y, r*math.cos(a)) for a in [2*pi*i/n for i in range(n)]]; top = lambda c: lerp(2.1, 1.45, max(0, min(1, (c+.15)/1.4))); p.loft([R(1.42, .2), R(1.45, .26), R(1.45, top), R(1.38, lambda c: top(c)+.05)], 'grey', caps=True)
    for e in (-.95, -.32, .32): p.push(T(e+.32, 1.86, .78) @ RX(.5)); p.box(.5, .05, .62, 0, 0, 0, .02, 'glass'); p.pop()
    for e in (-1, 1): p.push(T(e*1.05, .95, .85) @ RY(e*.7)); p.lathe([(.44, -.3), (.46, .34), (.4, .42), (.38, .36), (0, .34)], 0, 0, 0, 'z', 26, 'grey'); p.lathe([(.37, .345), (0, .345)], 0, 0, 0, 'z', 22, 'dark'); p.pop(); p.lathe([(.14, 0), (.16, .2), (.11, .24), (0, .2)], e*.38, .95, 1.4, 'z', 16, 'grey')
    p.box(.95, .5, .75, 0, 2.15, -.5, .1, 'grey'); [p.cube(.28, .3, .04, e*.22, 2.2, -.11, 'black') for e in (-1, 1)]; p.rungs(0, .2, 2.1, -1.45, 'z-', .4, .3, .1); p.ring(1.46, .03, 0, .95, 0, 'y', 44, 5, 'grey'); p.pop()
def columns(out):
    A = P('Director_Columns'); A.crease = 30; out.append(A)
    for s in S_:
        for i, (x, z, y0, y1) in enumerate(HA):
            r = 1.02; drum(A, s*x, z, [(r, y0), (r, y1-.5), (r+.28, y1-.15), (r+.28, y1-.02), (0, y1)], 50); hp(A, r+.29, s*x, y1-.1, z, .03); hadir(A, s*x, y1+.3, z, s); A.rungs(s*x, y0+1, y1-.5, z-r, 'z-', .38, .33, .1); A.box(.08, .36, .9, s*(x+r), 10.55, z, .02, 'red') if i == 0 else None
        x, z = s*6.9, -4.9; A.lathe([(.16, 0), (.16, .5), (0, .5)], x+s*.2, 9.2, z+1.1, 'y', 12, 'grey'); A.tube([(x, 9.35, z+1.15), (s*4.6, 10.4, 6.4)], .12, 12, 'grey'); A.box(.35, .5, .3, x, 9.3, z+1.15, .04, 'grey'); A.rod((s*4.7, 10.4, 6.2), (x, 14.0, z+1.0), .016, 4, 'rail')   # her boats' boom
    y = 14.5; q = both_([(6.0, -4.45), (6.0, -5.35)]); deck_(A, q, y, .16); [rail_(A, [(-5.9, -4.9+e), (5.9, -4.9+e)], y, h=.95, every=1.2) for e in (-.42, .42)]; [A.beam((s*2.9, y-.15, -4.9), (s*.4, 11.4, MMZ), .1, .1, 'grey') for s in S_]; [A.beam((-5.9, y-.2, -4.9+e), (5.9, y-.2, -4.9+e), .07, .16, 'grey') for e in (-.4, .4)]
def mainmast(out):
    M = P('Mainmast'); M.crease = 30; out.append(M); mast_(M, MMZ, -4.2, B_, 22.7, 20.6, 34.9, 29.1, 3.74, (0, 31.9, -7.9)); g = 22.35
    M.loft([[(x, y, z) for x, z in ((-.5, MMZ-.6), (.5, MMZ-.6), (.5, MMZ+.95), (-.5, MMZ+.95))] for y in (g-.55, g+.1)], 'grey', caps=True); M.box(1.2, .08, 1.6, 0, g+.45, MMZ+.1, .02, 'grey'); c = both_([(.58, MMZ+.85), (.58, MMZ-.65)]); rail_(M, c+c[:1], g+.48, h=.85, every=.8)
    for s in S_:
        for z in (-2.2, -8.05): arm(M, (s*.35, g+.35, MMZ+(.5 if z > -4 else -.4)), (s*(4.7 if z > -4 else 5.3), g+.2, z), .95, .2); M.rod((s*5.25, g+.2, z), (s*3.7, 29.1, -4.2), .014, 4, 'rail')
        M.rod((s*5.2, g+.1, -8.0), (s*4.5, 11.5, -10.5), .016, 4, 'rail')


# ---- abaft her after funnel: the houses, the tubs, her after control ------------------------------------------------------------------------
def after(out):
    B = P('After_Tower'); B.crease = 30; out.append(B); z0 = -18.5
    o = [(0, -5.6), (3.6, -5.6), (5.5, -7.2), (5.5, -16.6), (0, -16.6)]; house(B, o, B_-.05, C_); [(scr_(B, [(s*5.5, -10.4), (s*5.5, -16.6), (s*2.2, -16.6)][::s], C_-.04, 9.95), B.tube([(s*x, 9.95, z) for x, z in ((5.5, -10.4), (5.5, -16.6), (2.2, -16.6))], .05, 7, 'grey')) for s in S_]
    house(B, [(0, -10.2), (2.9, -10.2), (2.9, -17.6), (0, -17.6)], C_-.05, 11.0); rails(B, [(2.85, -10.4), (2.85, -17.0)], 11.0)
    for s in S_:
        sd = 'x+' if s > 0 else 'x-'; [eye(B, s*2.91, 10.4, z, s*pi/2, .15) for z in (-13.3, -14.8, -16.2)]; [eye(B, s*5.51, 8.75, z, s*pi/2, .15) for z in (-13.4, -15.4)]; B.door(s*5.5, B_+.05, -11.6, sd, .66, 1.4); B.stairs((s*3.9, B_, -19.2), (s*3.9, C_, -17.1), .6)
        x, z = s*5.0, -8.0; drum(B, x, z, [(1.2, 8.35), (1.42, 8.45), (1.42, 9.72), (1.36, 9.74), (1.36, 8.6), (0, 8.6)], 46); B.rod((x+s*1.1, B_, z), (x+s*1.1, 8.4, z), .06, 8, 'grey')
        x, z = s*3.2, -9.1; drum(B, x, z, [(1.1, 10.05), (1.18, 10.12), (1.18, 10.32), (0, 10.35)], 42); B.lathe([(.45, C_), (.45, 10.1)], x, 0, z, 'y', 20, 'grey')
    # the drum of her after control, its slits, the cowls round its shoulder, the railed platform and the director
    drum(B, 0, z0, [(2.1, B_-.05), (2.02, 10.2), (1.97, 12.3), (1.92, 12.36), (0, 12.4)], 60); hp(B, 2.04, 0, 10.0, z0, .025); hp(B, 1.98, 0, 12.25, z0, .035); drum(B, 0, z0, [(1.2, 12.3), (1.2, 13.2)], 40)
    for s in S_:
        for a, y in ((.5, 11.4), (1.45, 11.4), (2.4, 11.4)): B.push(T(s*2.0*math.sin(a), y, z0+2.0*math.cos(a)) @ RY(s*a)); B.box(.44, .17, .05, 0, 0, 0, .03, 'black'); B.pop()
        for a in (.6, 1.25, 1.9, 2.55): x, z = s*1.6*math.sin(a), z0+1.6*math.cos(a); B.lathe([(.32, 0), (.32, .2), (.28, .24)], x, 12.38, z, 'y', 20, 'grey'); cowl_(B, x, 12.6, z, s)
    director_(B, z0+.35, 12.4, 13.6, 14.05, 15.8, 1.4, 1.74, .95)


# ---- her boats between the funnels ------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); A.crease = 35; out.append(A)
    for s in S_:
        for x, z, L_, f in ((s*1.55, .9, 9.6, 0), (s*3.3, 1.7, 7.4, 0), (s*5.35, 2.0, 8.2, 1)):
            if f: barge_(A, x, B_+.45, z, L_, 2.1, 1.2, 0)
            else: open_(A, x, B_+.45, z, L_, 2.5 if L_ > 9 else 1.9)
            [A.beam((x-.8, B_+.25, z+e*L_), (x+.8, B_+.25, z+e*L_), .2, .5, 'grey') for e in (-.28, .28)]


# ---- her quarterdeck: the long low house, the hangar, the rails her catapult swings on -------------------------------------------------------
def quarter(out):
    A = P('Quarterdeck_House'); A.crease = 30; out.append(A); q = lambda o, y0, y1: (walls(A, o, y0, y1-.04), A.prism(o, y1-.08, y1-.03, 'grey'), cap_(A, o, y1), A.tube([(x, y1-.04, z) for x, z in o], .045, 6, 'grey', closed=True))
    q(both_([(ME_(-35.45)-.004, -35.37), (11.15, -39.6), (7.1, -41.3), (5.3, -47.8), (4.7, -53.0)]), 2.6, MD(5, -35)-.0); [rail_(A, [(s*x, z) for x, z in ((11.0, -39.5), (7.05, -41.3), (5.25, -47.8), (4.8, -52.0))], MD(5, -35), h=.95, every=1.5) for s in S_]
    q(both_([(2.95, -62.0), (2.95, -73.8)]), 2.7, 5.3); o = both_([(4.05, -73.7), (4.05, -80.1)]); q(o, 2.7, 6.1); [A.tube([(x, 6.06, z) for x, z in o], .07, 7, 'grey', closed=True)]
    for s in S_:
        sd = 'x+' if s > 0 else 'x-'
        for z in (-63.0, -64.3, -65.6, -67.2, -68.5, -69.8): A.box(.07, 1.8, 1.05, s*2.96, 4.1, z, .02, 'grey'); [A.cube(.05, .07, .75, s*3.0, 4.4+.14*k, z, 'dark') for k in range(3)]
        for z in (-77.0, -78.2, -79.4): A.box(.07, 2.2, .95, s*4.06, 4.3, z, .02, 'grey'); A.cube(.05, .85, .66, s*4.1, 4.75, z, 'dark')
        A.door(s*4.06, 3.1, -75.4, sd, .66, 1.7)
        for z in (-71.2, -72.4): A.lathe([(.42, 3.1), (.42, 4.3), (.3, 4.45), (0, 4.5)], s*3.7, 0, z, 'y', 20, 'canvas')
        open_(A, s*9.1, 3.55, -69.5, 8.2, 1.9); [A.beam((s*8.4, 3.35, z), (s*9.8, 3.35, z), .18, .5, 'grey') for z in (-67.4, -71.6)]
    for x in (-1.9, 1.9): A.box(3.5, 2.3, .07, x, 4.35, -80.13, .02, 'grey'); A.cube(.05, 2.3, .04, x, 4.35, -80.18, 'dark')
    c = [(x, z) for x, z in [(9.4*math.sin(a), -95.0+10.1*math.cos(a)) for a in [lerp(-1.0, 1.0, i/36) for i in range(37)]]]; A.tube([(x, MD(x, z)+.1, z) for x, z in c if abs(x) < L_H(z)-.4], .11, 8, 'grey')
L_H = ME_ = lambda z: 8.0


def rigging(out):
    R = P('Rigging'); out.append(R); w = lambda a, b, r=.016: R.rod(a, b, r, 4, 'rail')
    for s in S_: w((s*3.7, 29.8, TMZ), (s*3.7, 29.1, -4.2)); w((s*2.2, 29.8, TMZ), (s*2.2, 29.1, -4.2)); w((s*4.4, 26.0, 13.8), (s*5.2, 22.7, -1.8)); w((s*3.6, 29.8, TMZ), (s*1.0, 26.3, 21.6)); w((s*3.7, 29.1, -4.2), (s*2.0, 13.6, -17.0)); w((s*.1, 34.0, TMZ), (s*3.7, 29.8, TMZ)); w((s*.1, 33.5, -4.2), (s*3.7, 29.1, -4.2))
