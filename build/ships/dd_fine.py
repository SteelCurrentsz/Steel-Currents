"""Parts the Navy's big destroyers of 1942 to 1944 have in common, drawn once: the closed bridge that spreads as it rises, the
tripod foremast with its stages and its sets, the bow-tie platforms for their 25 mm, the cradles their cutters stand in. Off
pictures of detailed models of the Yūgumo and the Shimakaze and the photographs of their sisters. Metres: x to port, z ahead, y
over the waterline."""
import mutsu_bridge as mb
from mutsu_bridge import *
import fine as fn
import aki_bridge as ak
from aki_bridge import Shaft, soft, ring3, mixo, ports_, doors_
from kongo_bridge import seamed
from ijn import director94, rf15, sight95, horn22, horns22


def canvas(B, a, b, y, h=1.0, out=.05, lap=.13):
    """A canvas dodger laced over a stretch of rail or screen from a to b (x, z): its folds, its rolled hem, its lacing."""
    a, b = Vector((a[0], 0, a[1])), Vector((b[0], 0, b[1])); d = b-a; l = d.length; d.normalize(); n = Vector((d.z, 0, -d.x)); m = max(10, round(l/.09)); V = []
    for i in range(m+1):
        t = l*i/m; w = .022*math.sin(i*1.05)+.016*math.sin(i*2.3+1); f = .03*math.sin(i*.6); g = .05*abs(math.sin(i*pi/8))
        for v, e in ((g-.02, .02), (g+.1, out+w*.6), (h*.35, out+.03+w), (h*.62+f, out+.04-w), (h*.85+f, out+.02+w*.8), (h+f*.6, .02), (h+lap*.5+f, -.05), (h-.02+f, -.1)): p = a+d*t+n*e; V.append((p.x, y+v, p.z))
    F = [(i*8+j, i*8+j+1, (i+1)*8+j+1, (i+1)*8+j) for i in range(m) for j in range(7)]; B.add(V, F, 'canvas'); B.add([v for v in V], [f[::-1] for f in F], 'canvas')
    for i in range(1, round(l/.4)): p = a+d*(.4*i)+n*(out*.5); B.tube([(p.x, y+.05, p.z), (p.x-n.x*.03, y-.1, p.z-n.z*.03)], .008, 4, 'rail')


def tower(out, U, z0, S):
    """Her bridge. S: `foot` and `head`, its half outline at her deck and where the glazed part begins; `glass`, the glazed part's; `wing`, the open wings' from abreast the glass aft; FL, the
    floor of it; RF, its roof; SILL, where the glass starts; `roof`, the roof's outline; DZ and DY, where her director stands and how high; `ds`, the platform before it for a gun or None."""
    FL, RF, SILL = S['FL'], S['RF'], S['SILL']; B = P('Bridge'); B.crease = 32; out.append(B); B.push(T(0, 0, z0)); yb = min(U(x, z0+z) for x, z in S['foot'])-.05; s0 = Shaft(S['foot'], S['head'], yb, FL-.02); s0.draw(B, (yb+.25, lerp(yb, FL, .5), FL-.55), 1.0); L0 = Line(s0.at(yb+1)).L; y1 = U(1.5, z0)+.02
    B.tube(ring3(s0.at(yb+.12, .02), U(1.5, z0)+.05), .045, 6, 'grey', closed=True)
    ts = [t/L0 for t in run_(1.6, L0-.5, .95)]; ports_(B, s0, y1+1.55, [t for i, t in enumerate(ts) if i % 4 != 1], .15); ports_(B, s0, y1+3.05, [t for i, t in enumerate(ts) if i % 5 != 2], .14); doors_(B, s0, y1, (1.6/L0+.95/L0,), h=1.55)
    for s in (1, -1):
        L_ = Line(S_(s0.at(y1+1.5), s)); g = lambda t: t if s > 0 else L_.L-t; at = lambda t, y, o=.1: tuple(Line(S_(s0.at(y), s)).frame(g(t), y, o) @ Vector((0, 0, 0)))
        for t, r in ((.9, .06), (1.12, .045), (4.7, .05)): steam(B, [at(t, y) for y in (y1, lerp(y1, FL, .5), FL-.12)], r, .1, 1.1)
        for y in run_(y1+.3, FL-.1, .33): m = Line(S_(s0.at(y), s)).frame(g(.45), y, 0); B.tube([tuple(m @ Vector(v)) for v in ((-.18, 0, 0), (-.18, 0, .12), (.18, 0, .12), (.18, 0, 0))], .014, 4, 'rail')
        for t, y, w, h in ((3.6, y1+1.0, .3, .4), (4.2, y1+2.3, .34, .28), (5.6, y1+1.1, .26, .36)):
            with B.at(Line(S_(s0.at(y), s)).frame(g(t), y, .06)): B.box(w, h, .13, 0, 0, 0, .02, 'grey'); B.tube([(0, h/2, 0), (0, h/2+.5, -.02)], .018, 5, 'grey')
        with B.at(Line(S_(s0.at(y1+1.1), s)).frame(g(3.0), y1+1.1, .02)): louvre(B, .6, .5)
    # the floor of the glazed part and its wings, one plate, the wings on pierced webs
    o = S['glass']; w = S['wing']; fl = [(0, w[0][1])]+[(1.0, w[0][1])]+w+[p for p in o if p[1] > w[-1][1]]; f = mirror(fl); B.prism(f, FL-.09, FL-.002, 'grey', top=False); B.prism(f, FL-.002, FL, 'deck', bottom=False); tread(B, f, FL, .55); q = whole([p for p in o]); L_ = Line(q); top = RF-.09
    B.loft([ring3(soft(S['head']), FL-.5), ring3(mixo(soft(S['head']), soft(S['head']), 0), FL-.32), [(x*1.03, FL-.1, z*1.02) for x, _, z in ring3(soft(S['head']), 0)]], 'grey', caps=False)
    B.wall(q, FL-.06, SILL, .05); B.wall(q, SILL+S['h'], top, .05); framed(B, L_, SILL, S['h'], .56, mull=.07, visor=.15, wipe=2, deep=.045); plated(B, outset(q, .012), FL, SILL-.05, .9); [B.tube([(x, v, z) for x, z in outset(q, .02)], .026, 5, 'grey') for v in (SILL-.03, SILL+S['h']+.03, FL-.04)]
    if S.get('comb'):                                                                    # the wind trap under her windows: a shelf standing out on a comb of hollow vanes
        c = [(x, z) for x, z in o if z > S['comb']]; c = whole([(o[1][0]*.98, S['comb'])]+c); C_ = Line(c); y = SILL-.1; e = outset(c, .42); grid(B, [[(x, y, z) for x, z in c], [(x, y+.03, z) for x, z in e]], 'grey'); grid(B, [[(x, y-.04, z) for x, z in c], [(x, y-.01, z) for x, z in e]], 'grey', flip=True); B.tube([(x, y+.01, z) for x, z in e], .03, 5, 'grey'); n = 15; vane = [(0, -.95), (0, -.03), (.42, -.03), (.36, -.16), (.2, -.38), (.09, -.66)]
        for i in range(n+1):
            with B.at(C_.frame(C_.L*(i+.02)/(n+.04), y, 0)): fn.web(B, [(q[0], q[1]) for q in vane], .03) if False else B.add([(.0, v, d) for d, v in vane], [tuple(range(6)), tuple(range(6))[::-1]], 'grey')
        e = outset(c, .03); grid(B, [[(x, y-.95, z) for x, z in c], [(x, y-.9, z) for x, z in e]], 'grey')
    for s in (1, -1):
        u = S_(w, s); e = S_([(o[0][0], o[0][1]-.02)] if False else w, s); screen(B, e, FL-.07, FL+1.08, .8); r = [p for p in w if abs(p[0]) > 2]; hx = lambda z: max(1.2, min(x for x, zz in S['head'] if x > 1.0))
        for z in run_(w[0][1]+.35, w[-1][1]-.15, .85): xw = max(x for (x, a), (x2, b) in zip(w, w[1:]) if min(a, b)-.01 <= z <= max(a, b)+.01) if any(min(a, b)-.01 <= z <= max(a, b)+.01 for (x, a), (x2, b) in zip(w, w[1:])) else w[1][0]; inside = z > S['head'][0][1]+.2; knee(B, (s*(1.85 if inside else .25), z), (s*(xw-.05), z), FL-.09, .75 if inside else .5, .045, True, .1)
        # the bulkhead across the after end of the glass, a door out on to the wing
        a = o[0]; B.wall([(s*a[0], a[1]), (s*.75, a[1])][::s], FL, top, .05)
        with B.at(T(s*(a[0]-.55), FL+.05, a[1]-.03) @ RY(pi)): B.door(0, 0, 0, 'z+', .62, 1.6)
        with B.at(T(s*1.0, FL+1.45, a[1]-.03) @ RY(pi)): B.port(0, 0, 0, 'z+', .14) if a[0] > 1.9 else None
        z = w[-1][1]-.7; xw = w[-2][0]-.35; big_glasses(B, s*xw, FL, z, s*1.5, .12); big_glasses(B, s*(xw-.05), FL, z-1.5, s*1.7, .12); voicepipes(B, s*(xw-.15), FL, z-.75, s*1.5, 2, .95); B.locker(s*(w[1][0]-.55), FL, w[1][1]+1.0, .8, .6, .36, s*pi/2, 'grey')
        lb = Vector((w[1][0]+.06, 0, w[1][1]+2.6)); B.push(T(s*lb.x, FL+.55, lb.z) @ RY(s*pi/2)); B.tube([(.36*math.cos(a_), .36*math.sin(a_), .06) for a_ in [2*pi*k/28 for k in range(28)]], .085, 8, 'canvas', closed=True); [B.tube([((.36+.09*math.cos(b))*math.cos(a_), (.36+.09*math.cos(b))*math.sin(a_), .06+.09*math.sin(b)) for b in [2*pi*k/8 for k in range(8)]], .014, 4, 'dark', closed=True) for a_ in (.8, 2.35, 3.9, 5.5)]; B.pop()
        z = o[0][1]+.55; x = max(p[0] for p in o)+.02; B.cube(.03, .42, .9, s*(x+.03), FL+.42, z+.1, 'black'); B.box(.28, .035, .9, s*(x+.16), FL+.2, z+.1, .01, 'grey'); B.lathe([(.08, 0), (.1, .03), (.1, .2), (.05, .26), (0, .27)], s*(x+.16), FL+.22, z-.2, 'y', 12, 'grey'); B.lathe([(.104, .05), (.104, .17)], s*(x+.16), FL+.22, z-.2, 'y', 12, 'glass')
        a_, b_ = (w[1][0], w[1][1]+.3), (w[1][0], w[1][1]+2.0); canvas(B, *(((s*b_[0], b_[1]), (s*a_[0], a_[1])) if s > 0 else ((s*a_[0], a_[1]), (s*b_[0], b_[1]))), FL-.02, 1.1)
        v_ = S.get('cz', 2.4)-2.4; big_glasses(B, s*1.4, FL, 1.9+v_, s*.9, .12); stand_box(B, s*1.5, FL, .9+v_, s*.8, 1); voicepipes(B, s*.45, FL, 3.0+v_, 0, 2, 1.0)
        ladderway(B, s*1.15, w[0][1]-1.15, U(1.1, z0+w[0][1]-1.2), w[0][1]+.25, FL-.02, .5) if s > 0 and S.get('stair') else None
    lines_on(B, [(-1.0, w[0][1]+.02), (1.0, w[0][1]+.02)], FL, h=1.05, every=.8); tb.compass_stand_(B, 0, FL, S.get('cz', 2.4))
    # her roof: its rolled edge, a drip, a rail round it, the sights, the signalmen's lamps, aerials
    r = S['roof']; m = mirror(r); k_ = lambda k, y: [(x*k, y, .4+(z-.4)*k) for x, z in m]; B.loft([k_(1.0, RF-.12), k_(1.035, RF-.1), k_(1.035, RF-.03), k_(1.015, RF)], 'grey', caps=False); B.prism([(x*1.03, .4+(z-.4)*1.03) for x, z in m], RF-.115, RF-.1, 'grey', top=False); B.prism([(x*1.015, .4+(z-.4)*1.015) for x, z in m], RF-.01, RF+.002, 'deck', bottom=False); lines_on(B, [(x*.95, .4+(z-.4)*.95) for x, z in whole([p for p in r if p[1] > -1.2])], RF, h=.85, wires=2, every=.85)
    for s in (1, -1):
        for x, z, a in ((1.5, .4, 1.55), (1.35, 1.9, .9)): big_glasses(B, s*x, RF, z, s*a, .15)
        LAMPS.append(('sl_jpn60', s*1.45, RF+.42, z0-.75, s)); B.lathe([(.3, 0), (.3, .05), (.2, .1), (.18, .34), (.28, .38), (.28, .42), (0, .42)], s*1.45, RF, -.75, 'y', 22, 'grey')
        x, z = 1.75, 1.1; B.tube([(s*x, RF, z), (s*(x+.9), RF+1.5, z+.4)], .022, 6, 'grey'); B.box(.24, .3, .18, s*.8, RF+.16, 1.0, .02, 'grey')
    sight95(B, 0, RF, 2.7, 0); B.lathe([(.12, 0), (.12, .5), (.2, .56), (.2, .72), (0, .76)], .75, RF, 2.75, 'y', 14, 'grey')
    # the tower of her director, a cone out of the after end of the roof, its look-out, the director on it
    z, y = S['DZ'], S['DY']; B.lathe([(1.42, FL), (1.32, RF-.1), (1.28, RF+.4), (1.12, y-.35), (1.12, y-.25), (1.24, y-.15), (1.24, y), (0, y)], 0, 0, z, 'y', 44, 'grey'); [B.ring(q, .02, 0, v, z, 'y', 44, 5, 'grey') for q, v in ((1.33, RF+.05), (1.13, y-.36), (1.25, y-.08))]; [B.beam((1.3*math.sin(a), RF+.1, z+1.3*math.cos(a)), (1.14*math.sin(a), y-.4, z+1.14*math.cos(a)), .07, .012, 'grey') for a in [2*pi*(i+.5)/10 for i in range(10)]] if y-RF > .7 else None; (S.get('dir') or director94)(B, 0, y, z, 0)
    with B.at(T(0, FL+.05, z) @ RY(pi) @ RX(.05)): B.door(0, 0, 1.42, 'z+', .6, 1.5)
    [B.tube([(-.17, v, z-1.42+.1*(v-FL)/3), (-.17, v, z-1.56+.1*(v-FL)/3), (.17, v, z-1.56+.1*(v-FL)/3), (.17, v, z-1.42+.1*(v-FL)/3)], .013, 4, 'rail') for v in run_(FL+1.8, y, .33)]
    B.pop()


def stage(out, U, z, y, back, R=(2.0, 1.75), stem=(.42, .5)):
    """The platform for a gun before her bridge: many-sided, on a stem of box plate and on webs, a screen round it; `back`, how far aft it runs to meet the bridge."""
    A = P('Gun_Stage'); A.crease = 32; out.append(A); w, l = R; o = [(w, z-back), (w, z+l*.45), (w*.62, z+l), (0, z+l)]; f = mirror([(0, z-back)]+o); A.prism(f, y-.1, y-.002, 'grey', top=False); A.prism(f, y-.002, y, 'deck', bottom=False); tread(A, f, y, .55); A.tube([(a, y-.05, b) for a, b in f], .05, 6, 'grey', closed=True); e = whole(o); screen(A, e, y-.08, y+.82, .7)
    a, b = stem; q = [(a, z-b), (a, z+b*.6), (a*.5, z+b)]; A.prism(mirror(q), lambda p, r: U(p, r)-.05, y-.1, 'grey', top=False, bottom=False); A.tube([(x*1.01, U(x, c)+.04, c) for x, c in mirror(q)], .03, 5, 'grey', closed=True)
    for s in (1, -1):
        for c in (-.6, .0, .55): knee(A, (s*a, z+c*b*1.3), (s*(w-.08), z+c*l), y-.1, .95, .045, True, .12)
        with A.at(T(s*(a+.01), U(a, z)+.06, z-.02) @ RY(s*pi/2)): A.door(0, 0, 0, 'z+', .56, 1.35) if s > 0 else (A.box(.5, .4, .08, 0, 1.0, 0, .02, 'grey'))
        ready_box(A, s*(w-.42), y, z-back+.55, .62, .5, .38, s*pi/2); A.locker(s*(w-.4), y, z+l*.3, .6, .5, .34, s*pi/2, 'grey') if w > 1.8 else None; A.rungs(s*(w+.01), U(w, z)+.3, y+.6, z-back+.9, 'x+' if s > 0 else 'x-', .36, .32, .12)
    knee(A, (0, z+b), (0, z+l-.06), y-.1, .9, .045, True, .12); A.lathe([(.98, 0), (.98, .05), (.88, .07)], 0, y, z, 'y', 32, 'grey')
    return A


def bowtie(out, U, z, y, x, name, R=1.95, neck=(1.35, .95), sides=8, legs='box', turn=0.5):
    """A platform across her deck for a pair of guns, wide round each and drawn in between, a screen all the way round, on a splayed leg under either gun."""
    A = P(name); A.crease = 32; out.append(A); n = sides if sides > 4 else 8; a0, a1 = neck; C = [(x+R*math.cos(t), z+R*math.sin(t)) for t in [2*pi*(i+turn)/n for i in range(n)]]; C = sorted([p for p in C if p[0] > a0], key=lambda p: math.atan2(p[1]-z, p[0]-x)); o = [(0, z-a1), (a0*.7, z-a1)]+C+[(a0*.7, z+a1), (0, z+a1)]
    f = mirror(o); A.prism(f, y-.1, y-.002, 'grey', top=False); A.prism(f, y-.002, y, 'deck', bottom=False); tread(A, f, y, .55); A.tube([(a, y-.05, b) for a, b in f], .05, 6, 'grey', closed=True); screen(A, f, y-.08, y+.85, .8, closed=True)
    for e in (-.55, .55): A.beam((-(x+R*.6), y-.2, z+e*a1*1.2), (x+R*.6, y-.2, z+e*a1*1.2), .08, .22, 'grey')
    for s in (1, -1):
        v = U(x, z)
        if legs == 'box':                                                                # a box leg that spreads at its foot and at its head
            G = [[(s*x+e*w, h, z+g*d) for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))][::1] for h, w, d in ((v-.05, .5, .85), (v+.35, .34, .5), (v+.7, .27, .36), (y-.9, .27, .36), (y-.45, .4, .6), (y-.1, .8, 1.1))]; rings_(A, [g[::-1] for g in G]); [A.tube([g[k] for g in G], .02, 5, 'grey') for k in range(4)]; A.tube([(p, v+.03, q) for p, _, q in G[0]], .03, 5, 'grey', closed=True)
            [A.beam((s*x+e*.28, h, z-.3), (s*x+e*.28, h, z+.3), .02, .05, 'grey') for e in (-1, 1) for h in (v+1.2, v+1.9)]
        else:
            for e in (-.8, .8): A.tube([(s*(x+.4), v-.02, z+e), (s*(x+.4), y-.1, z+e)], .08, 10, 'grey'); A.lathe([(.18, 0), (.18, .04), (.1, .12)], s*(x+.4), v, z+e, 'y', 12, 'grey')
            A.rod((s*(x+.4), v+.2, z-.8), (s*(x+.4), y-.3, z+.8), .028, 6, 'grey'); A.rod((s*(x+.4), v+.2, z+.8), (s*(x+.4), y-.3, z-.8), .028, 6, 'grey')
        A.rungs(s*(x-.3), v+.25, y+.6, z+R+.02, 'z+', .36, .32, .1); A.lathe([(.98, 0), (.98, .05), (.88, .07)], s*x, y, z, 'y', 32, 'grey'); ready_box(A, s*(x+R-.42), y, z, .6, .5, .36, s*pi/2); ready_box(A, s*(a0*.6), y, z+a1-.34, .7, .5, .38, 0); A.locker(s*(a0*.55), y, z-a1+.3, .7, .5, .34, pi, 'grey')
    return A


def tripod(out, U, z, head, legs, base, pole, stages, yards, aft=.03, dy=None):
    """Her foremast: a stout post and two legs before it, tied with cross girders; the pole over them; `stages` (height, half width); `yards` (height, half length)."""
    M = P('Foremast'); M.crease = 34; out.append(M); H, top = head, pole; f = Vector((0, base, z)); on = lambda y: Vector((0, y, z-(y-base)*aft)); rr = table([(base, .16), (H, .14), (H+.6, .11), (top, .05)]); us.pole(M, tuple(f), tuple(on(top)), rr, 16); M.lathe([(.34, 0), (.34, .06), (.2, .22)], 0, base, z, 'y', 18, 'grey'); L_ = {s: (Vector((s*legs[0], (dy or U(legs[0], z+legs[1])), z+legs[1])), on(H-.1)) for s in (1, -1)}
    for s, (a, b) in L_.items():
        M.tube([tuple(a), tuple(b)], .115, 12, 'grey'); M.lathe([(.28, 0), (.28, .05), (.15, .16)], a.x, a.y, a.z, 'y', 14, 'grey')
        for t in (.28, .5, .72): M.rod(tuple(a.lerp(b, t)), tuple(on(a.lerp(b, t).y)), .04, 7, 'grey'); 
        for t, u in ((.02, .28), (.28, .5), (.5, .72)): M.rod(tuple(a.lerp(b, t)), tuple(on(a.lerp(b, u).y)), .028, 6, 'grey')
        for t in run_(.03, .95, .032): c = a.lerp(b, t); M.tube([(c.x+s*.1, c.y, c.z-.14), (c.x+s*.21, c.y, c.z-.14), (c.x+s*.21, c.y, c.z+.14), (c.x+s*.1, c.y, c.z+.14)], .011, 4, 'rail')
    for t in (.28, .5, .72): M.rod(tuple(L_[1][0].lerp(L_[1][1], t)), tuple(L_[-1][0].lerp(L_[-1][1], t)), .04, 7, 'grey')
    for i, (y, w) in enumerate(stages):
        c = on(y).z; q = [(0, c-w*.8), (w*.65, c-w*.72), (w, c), (w*.8, c+w*.9), (0, c+w*1.05)]; mb.deckp(M, q, y, .08, .45); lines_on(M, [(x*.94, b) for x, b in mirror(q)]+[(0, q[0][1])], y, h=.85, wires=2, every=.6); [M.rod((s*w*.7, y-.08, c+w*.4), (s*.1, y-1.3, on(y-1.3).z), .032, 6, 'grey') for s in (1, -1)]
        if i == 0: horns22(M, 0, y, c+w*.5)
        else: big_glasses(M, .3*w, y, c+w*.45, .4, .1)
    v = H+.3
    while v < top-.6: c = on(v).z; g = rr(v); M.tube([(-.13, v, c-g*.8), (-.13, v, c-g-.13), (.13, v, c-g-.13), (.13, v, c-g*.8)], .011, 4, 'rail'); v += .33
    for y, h in yards: us.yard_on(M, y, on(y).z, h, .055, (.35, .6, .85)); [M.rod((q*h*.62, y, on(y).z), (0, y+1.3, on(y+1.3).z), .011, 4, 'rail') for q in (-1, 1)]; [M.lathe([(.02, 0), (.05, -.05), (.05, -.16), (0, -.2)], q*h*t, y-.05, on(y).z, 'y', 8, 'dark') for q in (-1, 1) for t in (.4, .55, .7, .96)]
    y = top-2.4; fn.radar13(M, 0, y-1.0, on(y).z+.34, 3.2, 0) if False else ladder13(M, 0, H+1.4, on(H+2.5).z-.5, 3.4, .8, pi); [M.beam((0, v, on(v).z), (0, v, on(H+2.5).z-.45), .07, .07, 'grey') for v in (H+1.9, H+4.0)]
    M.lathe([(.05, 0), (.05, .1), (.11, .16), (.1, .3), (0, .3)], 0, top-.02, on(top).z, 'y', 10, 'grey'); y = yards[0][0]-.5; M.lathe([p_ for k in range(4) for p_ in ((.15, .02+.12*k), (.12, .06+.12*k), (.12, .1+.12*k))]+[(0, .5)], 0, y, on(y).z+.4, 'y', 14, 'brass'); M.beam((0, y-.02, on(y).z), (0, y-.02, on(y).z+.52), .24, .035, 'grey')
    return on


def cutter(out, A, s, x, z, L, U, h, cover=False, power=False):
    """A cutter in its raised cradle: two splayed trestles from her deck, the keel blocks, the boat griped down, its davit arms folded over."""
    for e in (-.33, .33):
        zz = z+e*L; v = U(x, zz); H = v+h
        for q, w in ((-1, .55), (1, .5)):
            for d in (-.28, .28): A.rod((s*(x+q*.62), v-.02, zz+d*1.6), (s*(x+q*.3), H, zz+d*.5), .045, 7, 'grey')
        for t in (.4, .75): A.rod((s*(x-.62*(1-t)-.3*t), v+h*t, zz), (s*(x+.62*(1-t)+.3*t), v+h*t, zz), .03, 6, 'grey')
        A.beam((s*(x-.62), H, zz), (s*(x+.62), H, zz), .16, .1, 'grey'); A.box(.9, .14, .14, s*x, H+.1, zz, .03, 'wood')
        a = x+.95; A.tube([(s*(x+.62), v, zz+.2), (s*(x+.95), v+h+.3, zz+.2), (s*(x+.98), v+h+1.15, zz+.2), (s*(x+.7), v+h+1.75, zz+.2), (s*(x+.1), v+h+1.95, zz+.2)], .075, 9, 'grey'); A.lathe([(.2, 0), (.2, .05), (.12, .16)], s*(x+.62), v, zz+.2, 'y', 14, 'grey'); [A.rod((s*(x+.1)+k, v+h+1.93, zz+.2), (s*(x+.1)+k, v+h+1.0, zz), .01, 4, 'rail') for k in (-.04, .04)]; fn.block(A, s*(x+.1), v+h+1.1, zz, .09)
    fn.open_boat(A, s*x, U(x, z)+h+.16, z, L, 1.95, .82, 0, power, cover=cover) if not power else fn.motor_boat(A, s*x, U(x, z)+h+.16, z, 0, L, 2.0, 1.1)


def lip(o, d=.05):

    return outset(o, d, True)


def walled(A, o, y0, y1, scut=(), drs=(), laps=(), every=1.1, louv=(), top='grey', lip_=True, back=()):
    """A house of plate: its wall strapped and riveted, scuttles, doors and louvres at lengths along it, its roof with its edge. `y0` may follow her deck."""
    f = mirror(o); lo = y0 if callable(y0) else (lambda x, z: y0); A.prism(f, lambda x, z: lo(x, z)-.06, y1-.05, 'grey', top=False, bottom=False); b0 = max(lo(x, z) for x, z in o); seamed(A, o, b0, y1-.08, every, laps); deck_plate(A, lip(f) if lip_ else f, y1, .09, top); A.tube([(x*1.002, lo(x, z)+.03, z) for x, z in f], .035, 5, 'grey', closed=True)
    def on(M, t, y, s, fn_, off=.02):
        with A.at(M.frame(t if s > 0 else M.L-t, y, off)): fn_()
    for s in (1, -1):
        M = Line(S_(o, s))
        for v, ts in scut: [on(M, t, v, s, lambda: A.port(0, 0, 0, 'z+', .14)) for t in ts]
        for t in drs: x, z = M.at(t if s > 0 else M.L-t); on(M, t, lo(abs(x), z)+.07, s, lambda: A.door(0, 0, 0, 'z+', .64, 1.5))
        for t, v, w, h in louv: on(M, t, v, s, lambda: fn.louvre(A, w, h))


def vent(A, x, y, z, yaw, w=.62, h=2.3, hood=1.0):
    """A square ventilator trunk with a hooded mouth, as stood round her boiler rooms: cranked over at its head."""
    with A.at(T(x, y, z) @ RY(yaw)):
        k = w/2; path = [(0, 0, 0), (h*.62, 0, 0), (h*.85, .1, .45), (h*.98, .38, .95), (h*.96, .8, 1.35), (h*.84, 1.12*hood, 1.6)]; G = []
        for y_, z_, a in path: c, s_ = math.cos(a), math.sin(a); G.append([(e*k*(1+.25*(a > 1.2)), y_+f*k*s_*(1+.3*(a > 1.2)), z_-f*k*c*(1+.3*(a > 1.2))) for e, f in ((-1, 1), (1, 1), (1, -1), (-1, -1))])
        rings_(A, G, cap=False); A.add(G[-1], [(0, 1, 2, 3), (3, 2, 1, 0)], 'black'); [A.tube([g[i] for g in G], .02, 4, 'grey') for i in range(4)]; A.tube(G[-1], .035, 5, 'grey', closed=True); [A.tube(G[i], .016, 4, 'grey', closed=True) for i in (1, 3)]; A.box(w+.14, .06, w+.14, 0, .03, 0, .01, 'grey')


def tubes5(b, g):
    """The one quintuple 61 cm bank the Navy built: the quadruple's shield drawn out over a fifth tube."""
    return _T5(b, g)


import inspect, ijn as _jn
_q = inspect.getsource(_jn.tubes61)
for a_, b_ in (("def tubes61", "def _T5"), ("W = 1.84", "W = 2.26"), ("range(4):\n        x = (i-1.5)*d", "range(5):\n        x = (i-2)*d"), ("q*1.25, .5", "q*1.6, .5"), ("(-1.62, h-.05), (-1.55, .5), (1.55, .5), (1.62, h-.05)", "(-2.02, h-.05), (-1.95, .5), (1.95, .5), (2.02, h-.05)"), ("(-1.62, h+.12), (-1.62, h-.06), (1.62, h-.06), (1.62, h+.12)", "(-2.02, h+.12), (-2.02, h-.06), (2.02, h-.06), (2.02, h+.12)"), ("q*2.0-.15", "q*2.0-.15")):
    assert a_ in _q, a_; _q = _q.replace(a_, b_)
_ns = dict(_jn.__dict__); exec(compile(_q, 'ijn.py for five tubes', 'exec'), _ns); _T5 = _ns['_T5']
