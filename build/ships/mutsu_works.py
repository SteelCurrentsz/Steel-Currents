"""Steel Currents: Naval Battles. What stands abaft the Mutsu's funnels, and the canvas she is dressed in: the narrow
after tower folded out of flat plate with its two walled platforms and its faceted hut, the thick raking mast black from
the height of her funnels up, its two legs, the star of plates at its head and the long topmast, and the pale canvas
laced over her bulwarks and roofs. Laid out off a picture of a detailed model of her; every plate of it is drawn here.
Metres: x to port, y over her waterline, z on the Nagato's own scale (mutsu.py sets the ship back)."""
from ijn import *
from decks import *
from fine import *
from bearn import run_
import fine as fn, takao_bridge as tb, mutsu_bridge as mb
pu, S_ = mb.pu, mb.S_
CLOTH = 'awning'


def full(o):
    """Both sides of an outline that runs from aft forward up her port side, each point once."""
    q = [(x, z) for x, z in o]; return [(-x, z) for x, z in q if x > 1e-6]+[(x, z) for x, z in reversed(q)]


def dodger(B, line, y0, y1, out=.05, every=1.0, closed=False):
    """Canvas laced along the outside of a bulwark and turned in over its coping: the cloth, its hem, a lashing at every stanchion."""
    q = outset(line, out, closed); p = outset(line, -.06, closed); e = (lambda r: r+[r[0]]) if closed else (lambda r: r); a, b, c = e(q), e(p), Line(e(q))
    grid(B, [[(x, y0, z) for x, z in a], [(x, y1+.03, z) for x, z in a], [(x, y1+.055, z) for x, z in [((u[0]+v[0])/2, (u[1]+v[1])/2) for u, v in zip(a, b)]], [(x, y1+.03, z) for x, z in b], [(x, y1-.16, z) for x, z in b]], CLOTH)
    grid(B, [[(x, y0, z) for x, z in e(outset(line, out-.02, closed))], [(x, y1, z) for x, z in e(outset(line, out-.02, closed))]], CLOTH, flip=True)
    for y in (y0, y1-.02): B.tube([(x, y, z) for x, z in outset(e(q) if not closed else q, .008, closed)], .022, 5, CLOTH, closed=closed)
    n = max(1, round(c.L/every))
    for i in range(n):
        with B.at(c.frame(c.L*(i+.5)/n, 0, .012)): B.tube([(0, y0, 0), (0, (y0+y1)/2, .012), (0, y1+.03, .0)], .013, 4, 'rail')


def floor_(B, o, y, mat='lino', k=.95, mid=32.0):
    """Brown linoleum or planking laid inside a platform's bulwark."""
    f = mirror([(x*k, mid+(z-mid)*k) for x, z in o]); B.prism(f, y+.004, y+.022, mat, bottom=False)


def valance(B, ring, y, deep=.17, step=.55):
    """The scalloped edge of an awning hung round a roof (`ring` closed)."""
    L = Line(ring+[ring[0]]); n = max(8, round(L.L/step)); T_ = [L.L*i/(n*4) for i in range(n*4+1)]; d = lambda i: y-.05-deep*abs(math.sin(pi*(i % (n*4))/4))**.7
    P_ = [L.at(min(t, L.L-1e-6)) for t in T_]; g = [[(x, y, z) for x, z in P_], [(x, d(i), z) for i, (x, z) in enumerate(P_)]]; grid(B, g, CLOTH); grid(B, g, CLOTH, flip=True); B.tube([(x, y, z) for x, z in P_[:-1]], .04, 6, CLOTH, closed=True)


def rack(B, x, y, z, yaw, n=8, rows=2):
    """A flag locker as it is seen from outboard: open pigeon holes, a roll of coloured bunting in each."""
    with B.at(T(x, y, z) @ RY(yaw)):
        w, h, d = .235, .36, .42; W, H = n*w+.06, rows*h+.06; B.box(W, H, .05, 0, H/2, -d/2, .01, 'grey'); [B.box(W, .035, d, 0, .02+h*j, 0, .008, 'grey') for j in range(rows+1)]; [B.box(.03, H, d, -W/2+.015+w*i, H/2, 0, .006, 'grey') for i in range(n+1)]
        for i in range(n):
            for j in range(rows): c = ('yellow', 'blue', 'red', 'white', 'blue', 'yellow', 'dark', 'red')[(i*3+j*5) % 8]; B.box(w-.07, h-.08, .3, -W/2+.03+w*(i+.5)-.015, .035+h*j+(h-.08)/2, .02, .03, c); B.box(w-.07, .06, .305, -W/2+.03+w*(i+.5)-.015, .035+h*j+(h-.08)*.55, .02, .015, 'white' if c != 'white' else 'red')
        B.box(W+.08, .03, d+.1, 0, H+.02, 0, .01, 'grey')


# ---- the after tower ------------------------------------------------------------------------------------------------------------------------------
G1, G2, GR = 15.9, 19.5, 21.85                                                            # its two platforms, the roof of its hut
OP = [(2.3, -20.9), (3.3, -20.3), (3.62, -19.2), (3.62, -17.0), (2.7, -15.3), (1.05, -14.45)]
OQ = [(2.2, -21.0), (3.15, -20.1), (3.42, -19.0), (3.42, -17.1), (2.5, -15.5), (1.05, -14.85)]
ZM = -17.2
HX = [(1.35, -3.0), (2.45, -1.55), (2.45, 1.25), (1.2, 2.55)]                             # its plan at the deck, round its middle: a long hexagon's sides
MAST = lambda y: (0, y, lerp(-13.95, -16.1, (y-8.8)/23.6))                                 # the thick pole, raked aft
TOP = lambda y: (0, y, lerp(-14.75, -17.1, (y-28.4)/32.4))                                 # her topmast, on its fore side


def after_tower(out, FC, gun, lamps, U):
    A = P('After_Tower'); A.crease = 32; out.append(A); f0 = FC(0)-.05
    k = lambda y: lerp(1.0, .83, (y-f0)/(G2-f0)); o = lambda y, d=0.0: [(x*k(y)+(d if x > 0 else 0), ZM+z*k(y)) for x, z in HX]; ov = lambda y, d=1.0: [(x*d, y, ZM+(z-ZM)*d) for x, z in mirror(o(y))]
    A.loft([ov(f0), ov(11.6), ov(G1), ov(G2)], 'grey', caps=False)
    for y in (f0+.1, 9.4, 11.6, 13.8, G1+.06, G1+2.4): A.tube(ov(y, 1.004), .03, 5, 'grey', closed=True)
    # butts and rivets down every face, its doors, scuttles, louvres and the runs of pipe
    def on(i, t, y, off=0.0, s=1):
        q = mirror(o(y)) if s > 0 else [(-x, z) for x, z in mirror(o(y))]; a, b = q[i % len(q)], q[(i+1) % len(q)]; x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); n = (b[1]-a[1], a[0]-b[0]); n = n if n[0]*x+n[1]*(z-ZM) > 0 else (-n[0], -n[1]); return T(x, y, z) @ RY(math.atan2(*n)) @ RX(-.03) @ T(0, 0, off)
    for s in (1, -1):
        for i, ts in ((0, (.5,)), (1, (.18, .5, .82)), (2, (.5,))):
            for t in ts:
                for y0, y1 in ((f0+.2, 11.5), (11.7, G1-.15), (G1+.15, G2-.15)):
                    with A.at(on(i, t, (y0+y1)/2, -.006, s)): strap(A, .09, y1-y0, 0, 0, 0, .02); [stud(A, e, (y0-y1)/2+.14+.26*j, .008, .011, .011) for j in range(int((y1-y0-.2)/.26)) for e in (-.03, .03)]
        for i, t, y in ((1, .34, 9.9), (1, .66, 9.9), (1, .34, 12.9), (1, .66, 12.9), (0, .28, 12.7), (2, .72, 12.7), (1, .3, 17.9), (1, .7, 17.9)): A.push(on(i, t, y, .01, s)); A.port(0, 0, 0, 'z+', .16); A.pop()
        for i, t, y in ((2, .3, f0+.14), (0, .5, G1+.1)): A.push(on(i, t, y, -.02, s)); A.door(0, 0, 0, 'z+', .64, 1.6); A.pop()
        A.push(on(1, .34, 14.6, .01, s)); louvre(A, .7, .6); A.pop(); A.push(on(1, .66, 14.7, .01, s)); jbox(A, 0, 0, 0, 0, .3, .4, .8); A.pop()
        A.tube([tuple(on(1, .06, y, .1, s) @ Vector((0, 0, 0))) for y in run_(f0+.1, G1-.2, 1.0)], .055, 7, 'grey'); A.tube([tuple(on(1, .1, y, .07, s) @ Vector((0, 0, 0))) for y in run_(f0+.1, G1-.2, 1.0)], .025, 5, 'dark')
    for y in (10.2, 13.0): A.push(on(3, .5, y, .01, 1)); A.port(0, 0, 0, 'z+', .16); A.pop()
    # its two platforms, walled round in sharp-cornered plate, pale canvas laced over the plate; the hut on the upper one
    for O, y, q in ((OP, G1, 1.05), (OQ, G2, 1.0)):
        mb.deckp(A, O, y); mb.under(A, O, y, .52, ZM, 1.05, .55, ()); floor_(A, O, y, 'lino', .94, ZM); w = full(O)[::-1]; screen(A, w, y-.1, y+1.12, .85, plates=True); dodger(A, w, y+.12, y+1.12, .055, .95)
        aft = [(-O[0][0], O[0][1]), (O[0][0], O[0][1])]; screen(A, aft, y-.1, y+1.12, .85, plates=True); dodger(A, aft, y+.12, y+1.12, .055, .95)
    h = [(.95, -20.85), (1.95, -19.8), (2.05, -17.6), (1.05, -16.3)]; e = [(1.05, -21.05), (2.12, -19.9), (2.22, -17.5), (1.12, -16.05)]; q = mirror(h); E_ = mirror(e)
    A.wall(q, G2, G2+1.25, .05, closed=True); A.wall(q, G2+1.72, GR-.12, .05, closed=True); framed(A, Line(q+[q[0]]), G2+1.25, .47, .6, visor=.13, wipe=3); [A.tube([(x, y, z) for x, z in q], .032, 5, 'grey', closed=True) for y in (G2+.06, G2+1.22)]; plated(A, q, G2+.05, G2+1.2, .8, closed=True)
    A.loft([[(x, GR-.13, z) for x, z in E_], [(x, GR-.05, z) for x, z in E_], [(x*.7, GR+.1, -18.5+(z+18.5)*.7) for x, z in E_]], 'grey'); A.tube([(x, GR-.09, z) for x, z in E_], .045, 6, 'grey', closed=True); [A.beam((-1.5, GR+.09, z), (1.5, GR+.09, z), .06, .03, 'grey') for z in (-19.6, -18.0)]
    A.lathe([(.16, 0), (.16, .3), (.3, .36), (.3, .62), (0, .7)], .7, GR+.08, -19.4, 'y', 16, 'grey'); A.lathe([(.1, 0), (.1, .5), (.17, .55), (.17, .8), (0, .86)], -.7, GR+.08, -18.4, 'y', 14, 'grey')
    A.push(T(2.02, 0, -18.9) @ RY(pi/2-.05)); A.door(0, G2+.06, -.03, 'z+', .56, 1.18); A.pop()
    for s in (1, -1):
        x, z = 2.72, -16.75; A.lathe([(.66, G2), (.66, G2+.1), (.5, G2+.16), (.5, G2+.62), (.66, G2+.7), (.66, G2+.78), (0, G2+.78)], s*x, 0, z, 'y', 28, 'grey'); lamps.append(('sl_jpn110', s*x, G2+.78, z, s))
        for x, z, a in ((2.95, -19.4, 1.7), (2.6, -20.2, 2.5)): big_glasses(A, s*x, G2+.02, z, s*a, .12)
        for x, z, a in ((3.05, -19.6, 1.9), (3.1, -17.6, 1.4), (2.3, -15.75, .7)): big_glasses(A, s*x, G1+.02, z, s*a, .12)
        stand_box(A, s*2.75, G1, -18.6, s*pi/2, 1); voicepipes(A, s*2.3, G1, -16.0, s*.5, 2, 1.1); A.locker(s*2.6, G1, -20.35, .8, .7, .4, s*2.7, 'grey')
        # the gun's round tub beside it: plumb plate from the deck up, corbelled out over a ring of holes
        x, v, z = gun; R = 3.12; b = f0+.02; A.lathe([(2.62, b), (2.62, v-.75), (R-.03, v-.32), (R, v-.28), (R, v), (0, v)], s*x, 0, z, 'y', 52, 'grey'); A.lathe([(R-.05, v+.005), (0, v+.005)], s*x, 0, z, 'y', 48, 'deck'); A.lathe([(1.75, v), (1.75, v+.04), (1.6, v+.05)], s*x, 0, z, 'y', 40, 'grey'); [A.ring(2.635, .028, s*x, y, z, 'y', 52, 5, 'grey') for y in (b+.1, v-.78)]
        screen(A, ring_of(s*x, z, R, *((-.7, pi+.9) if s > 0 else (pi-.9, 2*pi+.7)), 30), v-.05, v+1.0, .8, plates=True)
        for j in range(11):
            a = .15+s*pi/2+(j-5)*.36*s; A.push(T(s*x, 0, z) @ RY(a)); strap(A, .1, v-.9-b, 0, (v-.8+b)/2, 2.6, .022); web(A, [(2.6, v-1.35), (R-.12, v-.3), (2.62, v-.3)], .04); A.pop()
        for a in (1.05, 2.2): A.push(T(s*x, 0, z) @ RY(s*a)); A.door(0, b+.12, 2.6, 'z+', .68, 1.6) if b+1.75 < v-.8 else A.port(0, (b+v)/2, 2.62, 'z+', .16); A.pop()
        for a in (.45, 1.6, 2.75): A.push(T(s*x, 0, z) @ RY(s*a)); A.port(0, (b+v-.7)/2, 2.62, 'z+', .16); A.pop()
        A.push(T(s*x, 0, z) @ RY(s*.78)); A.rungs(0, b+.2, v+.1, 2.66, 'z+', .4, .33, .13); A.pop()
        for a in (.6, 1.2, 1.8, 2.4): A.locker(s*x+s*(R-.24)*math.sin(a), v, z-(R-.24)*math.cos(a), .8, .8, .34, s*(pi-a), 'grey')
    # ladders: deck to the lower platform, that to the upper, that to the hut's roof
    aft = lambda y: ZM-3.0*k(y); [A.tube([(e, y, aft(y)-.16) for y in (f0+.2, G1-.1)], .02, 5, 'rail') for e in (-.21, .21)]; [A.tube([(-.21, y, aft(y)-.16), (.21, y, aft(y)-.16)], .013, 4, 'rail') for y in run_(f0+.4, G1-.2, .33)]; [A.tube([(e, y, aft(y)-.16), (e, y, aft(y)+.03)], .014, 4, 'rail') for e in (-.21, .21) for y in run_(f0+.6, G1-.5, 2.0)]
    ladderway(A, -2.75, -19.7, G1, -17.5, G2, .56); A.rungs(0, G2+.2, GR+.1, -20.85, 'z-', .42, .33, .1)


# ---- her mast --------------------------------------------------------------------------------------------------------------------------------------
BL = 21.4                                                                                  # black over this


def mainmast(out, U, hook):
    """The thick pole, its two legs stepped on the after tower, the collar and the star of flat plates at its head, the signal yards that stand out from it, the topmast with its rope ladder and its one yard."""
    A = P('Mainmast'); A.crease = 34; out.append(A); r = lambda y: lerp(.6, .47, (y-8.8)/20) if y < 28.8 else lerp(.47, .42, (y-28.8)/3.6); y0 = 7.0; H = 32.3; c = lambda y, k=1.0: [(r(y)*k*math.cos(t), y, MAST(y)[2]+r(y)*k*math.sin(t)) for t in [2*pi*i/26 for i in range(26)]]
    A.loft([c(y) for y in (y0, 12, 17, BL)], 'grey', caps=False); A.loft([c(y) for y in (BL, 26, 29, H-.55)], 'black', caps=False); A.loft([c(H-.55), c(H-.3, 1.5), c(H-.12, 1.6), c(H, 1.6), c(H+.02, 1.35)], 'black', caps=False); A.lathe([(r(H)*1.36, H+.02), (0, H+.1)], 0, 0, MAST(H)[2], 'y', 26, 'black')
    for y in run_(9.6, H-1.2, 2.15): A.tube(c(y, 1.03), .034, 6, 'black' if y > BL else 'grey', closed=True)
    for e in (.2, -.2): A.tube([(e, y, MAST(y)[2]-r(y)-.12) for y in (G1+.2, 27.6)], .02, 5, 'rail')
    for y in run_(G1+.4, 27.5, .33): A.tube([(-.2, y, MAST(y)[2]-r(y)-.12), (.2, y, MAST(y)[2]-r(y)-.12)], .013, 4, 'rail')
    for a, rr in ((1.2, .05), (1.4, .03), (-1.2, .06)): A.tube([((r(y)+.06)*math.sin(a), y, MAST(y)[2]+(r(y)+.06)*math.cos(a)) for y in run_(8.9, 28, 2.0)], rr, 6, 'dark')
    leg = lambda s, y: Vector((s*lerp(1.72, .42, (y-G2)/8.6), y, lerp(-16.0, MAST(28)[2]-.32, (y-G2)/8.6)))
    for s in (1, -1):
        A.lathe([(.55, 0), (.55, .06), (.42, .16), (.36, .34)], *leg(s, G2+.02), 'y', 20, 'grey'); A.tube([tuple(leg(s, y)) for y in (G2, BL)], .33, 18, 'grey'); A.tube([tuple(leg(s, y)) for y in (BL, 28.1)], .33, 18, 'black'); [A.tube([tuple(leg(s, y-.06)), tuple(leg(s, y+.06))], .36, 18, 'black' if y > BL else 'grey') for y in (G2+.9, 23.0, 25.2, 27.2)]
    for y in (23.6, 25.9): p, q = leg(1, y), leg(-1, y); A.tube([tuple(p), tuple(q)], .09, 9, 'black'); [A.tube([tuple(leg(s, y)), MAST(y)], .08, 8, 'black') for s in (1, -1)]
    # the star: flat plates standing out level, each on a web with holes through it
    y = 28.55; z = MAST(y)[2]; A.lathe([(.5, y-.34), (.95, y-.05), (.95, y+.07), (.5, y+.12)], 0, 0, z, 'y', 30, 'black')
    for s in (1, -1):
        for a, l in ((.5, 3.8), (1.5, 4.3), (2.45, 3.9)):
            with A.at(T(0, y, z) @ RY(s*a)):
                A.loft([[(-.46, -.03, .55), (.46, -.03, .55), (.46, .03, .55), (-.46, .03, .55)], [(-.07, .10, l), (.07, .10, l), (.07, .15, l), (-.07, .15, l)]], 'black'); A.side([(.5, -.78), (.5, -.02), (l*.93, .1), (l*.93, .02)], .04, 0, [[(lerp(.8, l*.62, j/2)+.11*(1-j*.22)*math.cos(t), lerp(-.3, -.06, j/2)+.11*(1-j*.22)*math.sin(t)) for t in [2*pi*i/10 for i in range(10)]] for j in range(3)], mat='black')
                A.lathe([(.04, -.02), (.08, -.08), (.08, -.2), (0, -.26)], 0, .08, l-.1, 'y', 9, 'dark')
        # the signal yard each side: a light lattice girder out over her quarter, its foot-rope, the blocks of its halyards
        a, b = Vector((s*.5, 28.3, z-.5)), Vector((s*7.1, 28.0, z-5.2)); d = (b-a).normalized(); l = (b-a).length; w = math.atan2(d.x, d.z)
        with A.at(T(*a) @ RY(w) @ RX(-math.asin(d.y))):
            h = lambda t: lerp(.24, .07, t); A.tube([(0, h(0), 0), (0, h(1), l)], .045, 7, 'black'); [A.tube([(e, -h(0), 0), (e*.4, -h(1), l)], .038, 6, 'black') for e in (-.16, .16)]; n = 13
            for i in range(n):
                t, u = i/n, (i+1)/n
                for e in (-1, 1): p = lambda t_: (e*.16*lerp(1, .4, t_), -h(t_), l*t_); q = lambda t_: (0, h(t_), l*t_); A.rod(p(t), q((t+u)/2), .016, 4, 'black'); A.rod(q((t+u)/2), p(u), .016, 4, 'black')
                A.rod((-.16*lerp(1, .4, t), -h(t), l*t), (.16*lerp(1, .4, t), -h(t), l*t), .014, 4, 'black')
            for t in (.42, .55, .68, .81, .97): A.lathe([(.03, 0), (.065, -.05), (.065, -.15), (0, -.2)], 0, -h(t)-.02, l*t, 'y', 9, 'dark')
        A.rod((s*.3, 31.6, MAST(31.6)[2]), tuple(a.lerp(b, .7)+Vector((0, .12, 0))), .015, 4, 'rail')
        for t in (.42, .55, .68, .81, .97): q = a.lerp(b, t); [A.rod((q.x+e, q.y-.3, q.z), (s*lerp(2.2, 3.3, t)+e, G2+1.1, lerp(-20.4, -20.1, t)), .008, 3, 'rail') for e in (-.05, .05)]
        # sirens and lamps on brackets off the pole
        for y_, e in ((26.2, .5), (24.6, .55)): A.beam((s*r(y_), y_, MAST(y_)[2]+.1), (s*(r(y_)+e), y_, MAST(y_)[2]+.35), .08, .1, 'black'); A.lathe([(.05, 0), (.12, .05), (.16, .32), (.05, .4), (0, .42)], s*(r(y_)+e), y_+.03, MAST(y_)[2]+.35, 'y', 14, 'black')
    # the topmast, its heel on the pole's fore side, the bands that hold it
    A.tube([TOP(27.9), TOP(40)], .22, 14, 'black'); A.tube([TOP(40), TOP(50)], .16, 12, 'black'); A.tube([TOP(50), TOP(60.6)], .09, 10, 'black'); [A.lathe([(.27, -.16), (.27, .16)], *TOP(y_), 'y', 16, 'black') for y_ in (28.6, 30.4, 32.1)]; [A.beam(MAST(y_), TOP(y_), .36, .16, 'black') for y_ in (28.9, 30.4, 32.1)]; [A.lathe([(.25-.05*i, -.1), (.25-.05*i, .1)], *TOP(y_), 'y', 14, 'black') for i, y_ in enumerate((40, 50))]
    A.lathe([(.05, 0), (.13, .05), (.13, .14), (0, .2)], *TOP(60.6), 'y', 12, 'black'); [A.rod((0, 58.9, TOP(58.9)[2]), (s*.9, 58.9, TOP(58.9)[2]), .03, 5, 'black') for s in (1, -1)]
    lad = lambda y: (y, TOP(y)[2]-.42); [A.tube([(e, *lad(32.5)), (e, *lad(48.6))], .013, 4, 'rail') for e in (-.17, .17)]; [A.tube([(-.17, *lad(y_)), (.17, *lad(y_))], .011, 3, 'rail') for y_ in run_(32.7, 48.4, .36)]; [A.tube([(e, *lad(y_)), (0, y_, TOP(y_)[2])], .012, 4, 'rail') for y_ in run_(33.4, 48, 2.9) for e in (-.17, .17)]
    # the pale box of the lamp near its head; the lattice yard
    y_ = 49.0; zt = TOP(y_)[2]; A.box(.8, 1.05, .8, 0, y_, zt+.62, .07, 'white'); [A.box(.9, .06, .9, 0, y_+e, zt+.62, .02, 'white') for e in (-.52, .52)]; [A.beam((0, y_+e, zt), (0, y_+e, zt+.4), .12, .08, 'black') for e in (-.35, .35)]; A.lathe([(.2, 0), (.2, .02)], 0, y_, zt+1.03, 'z', 16, 'glass')
    y_ = 40.9; zt = TOP(y_)[2]+.3; W = 6.4
    for e in (-.17, .17): A.tube([(-W, y_, zt+e*.45), (0, y_, zt+e), (W, y_, zt+e*.45)], .045, 7, 'black')
    for i in range(24): x, u = -W+2*W*i/24, -W+2*W*(i+1)/24; g = lambda x_: .17*lerp(1, .45, abs(x_)/W); A.rod((x, y_, zt-g(x)), (u, y_, zt+g(u)) if i % 2 else (u, y_, zt+g(u)), .016, 4, 'black'); A.rod((x, y_, zt-g(x)), (x, y_, zt+g(x)), .014, 4, 'black')
    for s in (1, -1):
        A.rod((s*W*.8, y_+.04, zt), (0, y_+2.3, TOP(y_+2.3)[2]), .014, 4, 'rail'); [A.lathe([(.03, 0), (.06, -.05), (.06, -.14), (0, -.19)], s*x, y_-.05, zt, 'y', 8, 'dark') for x in (2.6, 4.4, 6.25)]
    # her boats' boom, laid out forward over the waist from the pole's foot, its topping lift, its purchase
    a, b = Vector((.75, 11.3, MAST(11.3)[2]+.4)), Vector(hook); C = P('Boat_Boom'); C.crease = 34; out.append(C); C.box(.9, .8, .8, .35, 11.2, MAST(11.2)[2]+.35, .05, 'grey'); d = (b-a); q = lambda t, k: [tuple(a+d*t+Vector((k*math.cos(u), k*math.sin(u), 0))) for u in [2*pi*i/16 for i in range(16)]]
    C.loft([q(t, k) for t, k in ((0, .15), (.05, .19), (.35, .26), (.7, .25), (.97, .17), (1, .17))], 'grey'); [C.tube(q(t, .28), .022, 5, 'grey', closed=True) for t in (.15, .32, .5, .68, .85)]; blk = lambda p: C.lathe([(0, -.11), (.22, -.1), (.26, 0), (.22, .1), (0, .11)], *p, 'x', 16, 'dark')
    for t, y_ in ((.6, 25.2), (.96, 27.2)): p = a+d*t; blk((p.x, p.y+.42, p.z)); [C.rod((p.x+e, p.y+.5, p.z), (e, y_, MAST(y_)[2]+r(y_)), .014, 4, 'rail') for e in (-.08, .08)]
    p = a+d*.97; blk((p.x, p.y-.42, p.z)); w = U(p.x, p.z); [C.rod((p.x+e, p.y-.45, p.z), (p.x+e, w+1.5, p.z), .012, 4, 'rail') for e in (-.12, 0, .12)]; blk((p.x, w+1.4, p.z)); C.tube([(p.x, w+1.25, p.z), (p.x, w+1.05, p.z+.14), (p.x, w+.88, p.z), (p.x, w+.98, p.z-.16)], .04, 7, 'dark')
    c_ = a+d*.86; [C.beam((c_.x+e, U(c_.x, c_.z), c_.z), (c_.x+e*.3, c_.y-.28, c_.z), .1, .1, 'grey') for e in (-.8, .8)]; C.box(.8, .14, .3, c_.x, c_.y-.3, c_.z, .02, 'wood')
