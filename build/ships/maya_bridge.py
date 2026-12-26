"""Steel Currents: Naval Battles. The castle of the Maya. Her bridge was never cut down as the Takao's was: she
kept the one she was built with, broader and stepped back tier over tier, to the end. Where each tier stands is
off photographs of her in 1938 from ahead and from her side; what 1944 added to it (the terraces of light guns
where her third turret had been, the plates that throw the wind up, the closed sights) off pictures of her in
May 1944 and of detailed models of her. Her lower tower is the Takao's own (takao_bridge.py); from the head of
it up it is hers. Metres: x to port, z ahead of her middle, y over her waterline."""
import importlib.util, os
_q = importlib.util.spec_from_file_location('takao_bridge_for_maya', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'takao_bridge.py')); K_ = importlib.util.module_from_spec(_q); _q.loader.exec_module(K_)
globals().update({k: v for k, v in K_.__dict__.items() if not k.startswith('__')})
import fine as fn

W4, W4T, D4 = 16.0, 17.05, 17.5                                                         # the windows at the head of her face, and the open deck over them
W3, W3T, E3 = 18.4, 19.2, 19.34                                                         # the compass bridge's windows, the eaves over them
D2, W2, W2T, E2 = 19.5, 20.1, 20.95, 21.08                                              # the upper bridge
DR, DT = 21.5, 22.85                                                                    # the lookouts' trench round her head, the deck her directors stand on
ZR, ZD, ZS = 17.95, 20.95, 24.15                                                        # her rangefinder's tower, her main director, the small one ahead of it
LG, L2, L1, L0 = 10.95, 10.35, 9.45, 7.75                                               # the light guns' floors: on her shoulders, the two terraces ahead of her face, the lined tub at their foot
PL, CK = 15.15, 13.25                                                                   # the lookouts' wings, the cheeks either side of her face
H4 = [(3.75, 24.0), (3.75, 28.3), (1.85, 31.2)]
H3 = [(3.5, 22.4), (3.5, 26.25), (1.6, 28.3)]
H2 = [(3.1, 21.6), (3.1, 24.5), (1.3, 26.25)]
def pu(p, m): p.push(m)
def shrink(o, d): return outset(o, -d)


def panes(B, o, y0, y1, w, th=.05, visor=.16, wipe=2, ends=True):
    """A band of framed windows round the flats of a front (its port side aft to fore, both sides drawn)."""
    f = full(o); L = Line(f); framed(B, L, y0, y1-y0, w, .02, L.L-.02, visor=visor, wipe=wipe); return f, L


# ---- the platforms on her lower tower ------------------------------------------------------------------------------------------------------------------
def shoulder(B, s):
    """A triple's platform on the shoulder of her flank: seven flats of plate on a bent bracket."""
    v = LG; o = [(4.6, 25.4), (6.3, 25.3), (7.35, 26.1), (7.55, 27.4), (7.1, 28.7), (5.9, 29.5), (4.3, 29.55)]; f = S_(o, s); fl = S_(o+[(3.6, 30.4), (4.6, 28.4), (5.0, 26.0)], s)
    B.prism(fl, v-.1, v-.002, 'grey', top=False); B.prism(fl, v-.002, v, 'deck', bottom=False); tread(B, fl, v, .42); screen(B, f, v-.1, v+.82, .55, plates=True); B.lathe([(1.12, 0), (1.12, .04), (1.0, .045)], s*5.95, v, 27.4, 'y', 34, 'grey')
    for a, b, d in (((4.9, 26.2), (6.8, 26.2), 1.5), ((4.8, 27.4), (7.3, 27.4), 2.3), ((4.4, 28.6), (6.7, 28.7), 1.6)): knee(B, (s*a[0], a[1]), (s*b[0], b[1]), v-.1, d, .06, True, .14)
    q = [(s*4.85, 8.7, 27.0), (s*4.85, 8.7, 27.9), (s*6.9, v-.1, 27.9), (s*6.9, v-.1, 27.0)]; B.add(q+[(x-s*.1, y+.16 if i < 2 else y, z) for i, (x, y, z) in enumerate(q)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (3, 2, 6, 7), (0, 3, 7, 4), (1, 5, 6, 2)] if s > 0 else [(3, 2, 1, 0), (4, 5, 6, 7), (1, 5, 4, 0), (7, 6, 2, 3), (4, 7, 3, 0), (2, 6, 5, 1)], 'grey')
    for x, z, a in ((6.75, 28.55, -.7), (4.95, 29.0, 0), (4.95, 25.85, 0)): ready_box(B, s*x, v, z, .62, .56, .42, a*s)
    ladderway(B, s*4.55, 28.9, v, 27.6, P1, .5) if False else None


def terraces(B):
    """What was built where her third turret had been: a long house with a rounded nose carried forward from the foot of her face, two terraces of light guns stepping down on it, the canvas lined tub at its foot."""
    f0 = 5.0; o = [(2.75, 32.6), (2.75, 40.2), (2.35, 41.0), (1.5, 41.4)]; w = full(o); B.wall(w, f0, L1-.06, .05); L = Line(w); seams(B, L, f0+.1, L1-.12, 1.1, laps=(6.6, 8.1))
    B.wall(full([(2.75, 32.6), (2.75, 37.2)]), L1-.1, L2-.06, .05)
    for s in (1, -1):
        for y, z in ((8.6, 39.2), (8.6, 36.6), (8.6, 35.5), (8.6, 34.4), (6.9, 38.0), (6.9, 35.0)): B.push(T(s*2.78, y, z) @ RY(s*pi/2)); B.port(0, 0, 0, 'z+', .16); B.pop()
        for z in (36.8, 33.7): B.push(T(s*2.78, 5.45, z) @ RY(s*pi/2)); B.door(0, 0, 0, 'z+', .72, 1.6); B.pop()
        B.push(T(s*2.78, 7.7, 38.6) @ RY(s*pi/2)); louvre(B, .9, .8); B.pop(); B.rungs(s*2.77, 5.6, L1, 40.0, 'x+' if s > 0 else 'x-', .4, .33, .12)
        for z, w_, h in ((37.6, .42, .56), (34.2, .5, .6)): B.push(T(s*2.78, 7.3, z) @ RY(s*pi/2)); B.box(w_, h, .16, 0, 0, .07, .02, 'grey'); [B.cube(w_*.7, .02, .02, 0, h*k, .155, 'dark') for k in (-.25, 0, .25)]; B.tube([(0, h/2, .06), (0, h/2+.8, .05)], .02, 5, 'dark'); B.pop()
        steam(B, [(s*2.9, 5.2, 35.95), (s*2.9, L2-.3, 35.95)], .06, .2, 1.1, sec=8); fn.raft(B, s*2.95, 6.1, 39.3, s*pi/2, 1.5, .9) if hasattr(fn, 'raft') else None
    # the lower terrace: a triple on her middle line
    t1 = [(3.5, 37.3), (3.75, 38.2), (3.75, 39.9), (2.9, 41.15), (1.6, 41.75)]; q = full([(3.5, 36.9)]+t1[1:]); B.prism(q, L1-.1, L1-.002, 'grey', top=False); B.prism(q, L1-.002, L1, 'deck', bottom=False); tread(B, q, L1, .46); screen(B, full(t1), L1-.1, L1+.9, .55, plates=True); B.lathe([(1.12, 0), (1.12, .04), (1.0, .045)], 0, L1, 39.35, 'y', 34, 'grey')
    # the upper one, broader, wrapped about the foot of her face: a pair side by side
    t2 = [(4.0, 31.45), (4.55, 32.6), (4.55, 35.7), (3.6, 37.15), (2.2, 37.35)]; q = full([(2.9, 31.6)]+t2); B.prism(q, L2-.1, L2-.002, 'grey', top=False); B.prism(q, L2-.002, L2, 'deck', bottom=False); tread(B, q, L2, .46); screen(B, full(t2), L2-.1, L2+.9, .55, plates=True)
    for s in (1, -1):
        B.lathe([(1.12, 0), (1.12, .04), (1.0, .045)], s*2.35, L2, 35.1, 'y', 34, 'grey')
        for a, b, d in (((2.8, 33.4), (4.4, 33.4), 1.4), ((2.8, 35.2), (4.4, 35.2), 1.4), ((2.8, 36.6), (3.9, 36.5), 1.0)): knee(B, (s*a[0], a[1]), (s*b[0], b[1]), L2-.1, d, .05, True, .12)
        for a, b, d in (((2.8, 38.2), (3.65, 38.2), .8), ((2.8, 39.7), (3.65, 39.7), .8)): knee(B, (s*a[0], a[1]), (s*b[0], b[1]), L1-.1, d, .05, True, .09)
        for x, z in ((1.9, 33.15), (2.7, 33.15), (3.5, 33.0), (.75, 33.55)): ready_box(B, s*x, L2, z, .7, .6, .5, 0)
        ready_box(B, s*3.15, L1, 37.75, .7, .6, .5, 0); ready_box(B, s*2.5, L1, 40.9, .6, .5, .4, s*.6); B.tube([(s*3.65, L1, 37.2), (s*3.65, L2-.1, 37.2)], .05, 6, 'grey')
        k0, k1 = (s*4.3, 5.4, 31.9), (s*4.3, L2-.1, 32.9); B.beam(k0, k1, .3, .16, 'grey')
        ladderway(B, s*1.0 if s > 0 else -1.0, 38.0, L1, 37.3, L2, .5) if s > 0 else None
    # the lined tub: canvas laced over its rail, a small stand in the middle of it
    t0 = [(2.4, 41.3), (2.9, 42.2), (2.9, 43.9), (1.9, 45.05)]; q = full([(2.0, 41.2)]+t0); B.prism(q, L0-.1, L0-.002, 'grey', top=False); B.prism(q, L0-.002, L0, 'deck', bottom=False); f = full(t0); L = Line(f); B.wall(outset(f, .02), L0-.05, L0+1.0, .07, 'canvas' if 'canvas' in getattr(fn, 'MATS', ()) else 'grey')
    for y in (L0+.02, L0+.5, L0+1.0): B.tube([(x, y, z) for x, z in outset(f, .07)], .035, 6, 'grey')
    for t in run_(.15, L.L-.15, .42): B.push(L.frame(t, .075)); B.tube([(0, L0+.95, 0), (.03, L0+.5, .02), (0, L0+.05, 0)], .012, 4, 'rail'); B.pop()
    B.wall(full([(1.55, 41.3), (1.55, 43.0), (.9, 43.9)]), f0-.2, L0-.08, .05); [knee(B, (s*1.5, z), (s*2.8, z), L0-.1, 1.1, .05, True, .12) for s in (1, -1) for z in (42.0, 43.0)]; knee(B, (0, 43.8), (0, 44.9), L0-.1, 1.0, .05, True, .1); B.lathe([(.3, 0), (.3, .06), (.14, .12), (.12, .7), (.2, .76), (.2, .86), (0, .88)], 0, L0, 43.4, 'y', 18, 'grey')
    for s in (1, -1): B.push(T(s*1.58, 5.35, 42.1) @ RY(s*pi/2)); B.door(0, 0, 0, 'z+', .62, 1.5); B.pop()


def cheek(B, s):
    """The round-ended platform on the cheek of her face, the shut sight for her torpedoes on it, and hung over it from the head of the tower a round bay all windows."""
    v = CK; o = [(3.2, 25.3), (4.7, 25.4)]+[(4.35+1.15*math.cos(a), 27.9+1.75*math.sin(a)) for a in [lerp(-.95, 1.25, i/14) for i in range(15)]]+[(3.7, 30.15), (2.4, 30.75)]; q = S_(o+[(2.2, 30.4), (2.8, 28.6), (3.1, 26.0)], s)
    B.prism(q, v-.1, v-.002, 'grey', top=False); B.prism(q, v-.002, v, 'deck', bottom=False); f = S_(o[1:], s); screen(B, f, v-.1, v+.95, .55, plates=False); B.loft([[(s*x, v-.1, z) for x, z in o], [(s*lerp(x, 3.4, .35), v-.55, lerp(z, 28.0, .25)) for x, z in o], [(s*lerp(x, 3.1, .85), v-.95, lerp(z, 28.0, .5)) for x, z in o]], 'grey', caps=False)
    x, z = 4.35, 27.7; B.lathe([(.5, 0), (.5, .1), (.62, .2), (.72, .5), (.78, 1.0), (.76, 1.45), (.62, 1.75), (.35, 1.92), (0, 1.96)], s*x, v, z, 'y', 32, 'grey')
    B.push(T(s*x, v+1.12, z) @ RY(s*.75))
    for e in (-1, 1): B.lathe([(0, -.1), (.36, -.1), (.4, 0), (.4, .34), (.3, .44), (.2, .46), (.2, .5), (0, .5)], e*.55, .02, .15, 'z', 22, 'grey'); B.lathe([(.18, .505), (0, .51)], e*.55, .02, .15, 'z', 16, 'glass'); B.bolts(8, .33, e*.55, .02, .15+.42, ax='z', r=.014)
    B.box(.5, .3, .12, 0, .1, .74, .02, 'grey'); B.cube(.36, .16, .02, 0, .1, .81, 'glass'); B.cube(.56, .03, .16, 0, .29, .8, 'grey'); B.push(RY(pi)); B.door(0, -1.0, .72, 'z+', .5, 1.2); B.pop(); B.pop()
    # the bay
    xb, zb, R = 3.62, 26.6, .88; c = [(xb+R*math.sin(a), zb-R*math.cos(a)) for a in [lerp(.12, pi-.12, i/16) for i in range(17)]]; L = Line(S_(c, s)); B.wall(S_(c, s), PL-.35, W4+.02, .05); framed(B, L, W4, W4T-W4, .24, .02, L.L-.02, visor=0, wipe=9) if False else None
    for y in (W4+.02, (W4+W4T)/2, W4T): B.tube([(s*x_, y, z_) for x_, z_ in c], .035, 5, 'grey')
    for i in range(0, 17, 2): B.beam((s*c[i][0], W4, c[i][1]), (s*c[i][0], W4T, c[i][1]), .05, .05, 'grey')
    grid(B, [[(s*(xb+(x_-xb)*.97), y, zb+(z_-zb)*.97) for x_, z_ in c] for y in (W4, W4T)], 'glass', flip=s < 0); B.loft([[(s*(xb+(x_-xb)*k), y, zb+(z_-zb)*k) for x_, z_ in c] for k, y in ((1, PL-.35), (.7, PL-.75), (.1, PL-1.0))], 'grey', caps=False); B.wall(S_(c, s), W4T, D4-.05, .05)


def ha_drum(B, s):
    """The shut drum of a high-angle director on a bent arm off her flank: fluted about its foot, the hoods of its sights over its roof, the ends of its rangefinder out either side."""
    x, z, y0 = 6.15, 22.35, 11.35; a = [(5.1, 9.6), (5.1, 8.6), (5.55, 8.7), (6.35, 10.2), (6.55, y0+.05), (5.3, y0+.05)]; B.push(T(0, 0, z)); [B.add([(s*x_, y_, e) for x_, y_ in a], [tuple(range(6)) if (e > 0) == (s > 0) else tuple(range(6))[::-1]], 'grey') for e in (.42, -.42)]; m = len(a); B.add([(s*x_, y_, e) for e in (-.42, .42) for x_, y_ in a], [(i, (i+1) % m, m+(i+1) % m, m+i) if s > 0 else (m+i, m+(i+1) % m, (i+1) % m, i) for i in range(m)], 'grey'); B.pop()
    B.lathe([(0, y0-.25), (.9, y0-.2), (1.2, y0), (1.3, y0+.2), (1.3, y0+1.0), (1.36, y0+1.04), (1.36, y0+1.12), (1.24, y0+1.18), (1.22, y0+2.0), (1.12, y0+2.2), (.5, y0+2.36), (0, y0+2.4)], s*x, 0, z, 'y', 44, 'grey'); B.bolts(24, 1.33, s*x, y0+1.12, z, r=.018)
    for k in range(12): B.push(T(s*x, 0, z) @ RY(2*pi*k/12)); strap(B, .07, .9, 0, y0+.6, 1.285, .03); B.pop()
    B.push(T(s*x, y0+1.2, z) @ RY(s*.95)); B.box(.62, .5, 1.5, 0, .98, .1, .12, 'grey'); B.box(.5, .42, .6, .62, .86, .35, .1, 'grey'); B.box(.5, .42, .6, -.62, .86, .35, .1, 'grey'); [(B.box(.34, .28, .06, e, .55, 1.21, .015, 'grey'), B.cube(.24, .18, .02, e, .55, 1.25, 'glass'), B.cube(.4, .03, .14, e, .73, 1.24, 'grey')) for e in (-.42, 0, .42)]
    for e in (-1, 1): B.lathe([(.26, 0), (.26, .3), (.2, .36), (.2, .7), (.25, .74), (.25, .95), (0, .97)], e*1.12, .5, 0, 'x+' if False else 'x', 16, 'grey') if e > 0 else B.lathe([(0, -.97), (.25, -.95), (.25, -.74), (.2, -.7), (.2, -.36), (.26, -.3), (.26, 0)], -1.12, .5, 0, 'x', 16, 'grey')
    B.push(RY(pi)); B.door(0, -.95, 1.28, 'z+', .5, 1.1); B.pop(); B.pop()
    for w in (-.42, .5): B.tube([(s*(x+1.33*math.cos(t)), y0+.5+w*.6, z+1.33*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]], .025, 5, 'rail', closed=True)
    B.beam((s*5.2, P1-.05, 23.6), (s*5.9, P1-.05, 23.3), .6, .06, 'grey')


def flag_bay(B, s):
    """The signalmen's lockers in her side abaft the shoulder platform: a frame of forty pigeonholes, their platform and its rail over them."""
    B.push(T(s*5.36, 11.25, 24.35) @ RY(s*pi/2)); B.box(1.9, 1.7, .22, 0, 0, .06, .02, 'grey')
    for i in range(8):
        for j in range(6): B.box(.17, .2, .04, -.8+.229*i, -.68+.27*j, .175, .0, 'black')
    [B.cube(1.94, .035, .06, 0, -.81+.27*j, .19, 'grey') for j in range(7)]; [B.cube(.035, 1.66, .06, -.915+.229*i, 0, .19, 'grey') for i in range(9)]; B.pop()


def after_drum(B, s):
    """At the after corner of her tower a round trunk off her shelter deck with a lamp's dish of plate on its head, the plate leg over it that carries the platform above."""
    x, z = 5.75, 16.55; B.lathe([(1.18, SD-.05), (1.18, 10.35), (1.02, 10.5), (.85, 10.9), (1.0, 11.1), (1.36, 11.35), (1.42, 11.45), (1.42, 11.95), (1.36, 11.95), (1.36, 11.5), (0, 11.5)], s*x, 0, z, 'y', 44, 'grey'); [B.ring(1.19, .022, s*x, y, z, 'y', 44, 5, 'grey') for y in (8.2, 9.3, 10.3)]; [(pu(B, T(s*x, 0, z) @ RY(2*pi*k/12)), strap(B, .07, 3.0, 0, 8.7, 1.17, .02), B.pop()) for k in range(12)]; B.push(T(s*x, 0, z) @ RY(s*pi*.62)); B.door(0, SD+.1, 1.16, 'z+', .58, 1.5); B.pop()
    fn.lamp60(B, s*x, 11.5, z, s*2.0) if hasattr(fn, 'lamp60') else lamp60(B, s*x, 11.5, z, s*2.0)


def lookouts(B, s):
    """The long wing at the level of her chart house: a solid bulwark, the lookouts' glasses standing behind it, on brackets off her upper wall."""
    v = PL; o = [(3.4, 19.6), (4.35, 19.6), (4.35, 24.6), (4.05, 25.4), (3.4, 25.6)]; q = S_(o, s); B.prism(q, v-.1, v-.002, 'grey', top=False); B.prism(q, v-.002, v, 'deck', bottom=False); screen(B, S_([(4.35, 21.0), (4.35, 24.6), (4.05, 25.4), (3.5, 25.6)], s), v-.1, v+1.05, .6, plates=False); lines_on(B, S_([(3.5, 19.66), (4.28, 19.66), (4.28, 20.95)], s), v, h=1.0, every=.7)
    for z in (20.2, 21.6, 23.0, 24.4): knee(B, (s*3.45, z), (s*4.3, z), v-.1, .62, .045, True, .08)
    for z, a in ((21.6, 1.75), (22.7, 1.6), (23.8, 1.45), (24.8, 1.1)): big_glasses(B, s*3.95, v, z, s*a, .12)
    voicepipes(B, s*3.6, v, 22.2, s*pi/2, 2, 1.1)


def fore_terraces(out): B = P('Fore_Terraces'); B.crease = 32; out.append(B); terraces(B)
def platforms(B):
    for s in (1, -1):
        v = P1; q = S_([(3.3, 22.6), (5.3, 22.6), (5.3, 26.9), (4.6, 28.65), (3.45, 30.35), (FW[4], FZ[4]), (2.2, 31.6), (2.9, 28.6), (3.3, 26.0)], s); B.prism(q, v-.09, v-.002, 'grey', top=False); B.prism(q, v-.002, v, 'deck', bottom=False); tread(B, q, v, .46); lines_on(B, S_([(5.24, 22.7), (5.24, 26.85), (4.6, 28.5), (3.6, 30.0)], s), v, h=1.0, every=1.1)
        B.add([(s*3.4, v, 22.6), (s*5.3, v, 22.6), (s*5.3, P2-.08, 22.6), (s*3.4, P2-.08, 22.6)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], 'grey'); B.push(T(s*4.72, v+.95, 22.6)); B.box(.86, .7, .06, 0, 0, 0, .02, 'grey'); B.cube(.68, .52, .02, 0, 0, .035, 'glass'); B.cube(.03, .52, .03, 0, 0, .04, 'grey'); B.pop(); B.push(T(s*3.86, v+.08, 22.6)); B.door(0, 0, 0, 'z+', .56, 1.5); B.pop()
        shoulder(B, s); cheek(B, s); ha_drum(B, s); flag_bay(B, s); after_drum(B, s); lookouts(B, s)
        # the after platform over the arch
        v = P2; q = S_([(3.3, ZAFT-.2), (5.42, ZAFT-.2), (5.42, 22.75), (3.3, 22.75)], s); B.prism(q, v-.1, v-.002, 'grey', top=False); B.prism(q, v-.002, v, 'deck', bottom=False); tread(B, q, v, .46); B.tube([(s*5.42, v-.05, z) for z in (ZAFT-.2, 22.75)], .055, 6, 'grey'); lines_on(B, S_([(5.34, ZAFT-.1), (5.34, 22.7), (4.5, 22.7)], s), v, h=1.0, every=1.2)
        ladderway(B, s*4.75, 24.35, P1, 22.95, P2, .5); B.locker(s*4.9, v, 18.0, 1.2, .7, .5, s*pi/2, 'grey'); lamp60(B, s*4.75, v, 20.4, s*2.0); hatch(B, s*4.4, v, 16.3, .8, 1.1)
    upper_walls(B)


UP = Skin([(P1, [(3.45, 22.4), (3.45, 26.0), (2.98, 28.7), (FW[4], FZ[4])]), (P2, [(3.45, 22.4), (3.45, 26.0), (2.9, 28.6), (FW[5], FZ[5])]), (W4, [(3.45, 22.4), (3.45, 26.0), (2.95, 28.6), (1.72, 31.05)])])
UA = [(2.35, 15.95), (3.45, 16.5), (3.45, 22.4)]
def upper_walls(B):
    for s in (1, -1):
        UP.draw(B, s); UP.seams(B, s, (.3, .55, .78), (P2, 15.2)); A = Skin([(P2-.02, UA), (W4, UA)]); A.draw(B, s); A.seams(B, s, (.42, .6, .85), (15.2,))
        for y, t in ((13.6, .08), (15.1, .8), (15.1, .93), (14.9, .62)): B.push(UP.frame(y, t, s, .015)); B.port(0, 0, 0, 'z+', .16); B.pop()
        for y in run_(P1+1.3, W4-.2, .34): B.push(UP.frame(y, .7, s)); B.tube([(-.17, 0, 0), (-.17, 0, .13), (.17, 0, .13), (.17, 0, 0)], .014, 4, 'rail'); B.pop()
        for z in (17.6, 20.9): B.push(T(s*3.45, P2+.06, z) @ RY(s*pi/2)); B.door(0, 0, 0, 'z+', .64, 1.36); B.pop()
        for z in (18.6, 19.7, 22.0): B.push(T(s*3.45, 15.55 if z < 19 else 14.8, z) @ RY(s*pi/2)); B.port(0, 0, 0, 'z+', .14); B.pop()
        extinguisher(B, s*3.47, P2+.5, 21.5, s*pi/2)
    B.wall([(-2.35, 15.95), (2.35, 15.95)], P2-.02, W4, .05)
    with B.at(T(0, 0, 15.95) @ RY(pi)): B.door(1.0, P2+.06, 0, 'z+', .66, 1.36); [B.port(q*1.7, 15.5, 0, 'z+', .15) for q in (-1, 1)]
    q = full([(3.3, ZAFT-.2), (3.3, 16.2)]); B.prism(q, P2-.1, P2-.002, 'grey', top=False); B.prism(q, P2-.002, P2, 'deck', bottom=False); lines_on(B, [(5.3, ZAFT-.12), (-5.3, ZAFT-.12)], P2, h=1.0, every=1.2)
K_.platforms = platforms
def _block(B, s, f=K_.block_): f(B, s)
def tower(out): K_.tower(out)


# ---- the tier at the head of her face, the open deck over it -----------------------------------------------------------------------------------------------
OD = [(4.0, 17.2), (4.0, 18.0)]
def lower_bridge(out):
    """A band of windows right across the head of her face and round to its bays; over it the open deck, its splinter plates and the slanted ones before them that throw the wind up."""
    B = P('Lower_Bridge'); B.crease = 32; out.append(B); o = full([(2.35, 15.95), (3.52, 16.5), (3.52, 24.0)]+H4); B.prism(full([(3.4, 23.6)]+H4), W4-.32, W4-.2, 'grey'); f, L = panes(B, H4, W4, W4T, .5, visor=.2)
    B.wall(outset(f, .01), W4-.34, W4+.02, .05); B.wall(outset(f, .01), W4T-.02, D4-.06, .05); B.tube([(x, W4+.01, z) for x, z in outset(f, .03)], .04, 6, 'grey'); B.tube([(x, W4-.32, z) for x, z in outset(f, .03)], .05, 6, 'grey')
    for s in (1, -1):
        B.wall(S_([(2.35, 15.95), (3.45, 16.5), (3.45, 24.0)], s), W4-.05, D4-.06, .05); B.tube([(s*x, W4-.04, z) for x, z in ((0, 15.93), (2.36, 15.93), (3.47, 16.49), (3.47, 24.0))], .045, 6, 'grey'); w = S_([(3.45, 24.0), (3.75, 24.0)], s); B.wall(w, W4-.34, D4-.06, .05)
        for z in (17.4, 18.5, 19.6, 21.3, 22.4): B.push(T(s*3.48, 16.55, z) @ RY(s*pi/2)); B.box(.56, .5, .06, 0, 0, 0, .02, 'grey'); B.cube(.42, .36, .02, 0, 0, .035, 'glass'); B.cube(.62, .03, .14, 0, .29, .06, 'grey'); B.pop()
        for k in (.15, .5, .85): a, b = lerp(3.75, 1.85, k), lerp(28.3, 31.2, k); knee(B, (s*(a-.55), b-.42), (s*(a-.03), b-.03), W4-.32, .72, .045, True, .08)
        for z in (24.6, 25.5, 28.0): knee(B, (s*3.35, z), (s*3.72, z), W4-.32, .5, .045, True, .07)
    B.wall([(-2.35, 15.95), (2.35, 15.95)], W4-.05, D4-.06, .05); 
    # the slats under its front: a slanted bank the breadth of her face on seven knees
    q = full([(3.45, 28.85), (1.88, 31.22)]); w = outset(q, .62); G = lambda k, yy: [(lerp(a[0], b[0], k), yy, lerp(a[1], b[1], k)) for a, b in zip(q, w)]
    for y, h in ((15.0, .85),): grid(B, [G(.3, y), G(.78, y+h*.45), G(1.0, y+h)], 'grey'); grid(B, [G(.27, y+.02), G(.75, y+h*.45), G(.96, y+h)], 'grey', flip=True); B.tube(G(1.0, y+h), .03, 5, 'grey'); B.tube(G(.3, y), .03, 5, 'grey')
    M = Line(q)
    for t in run_(.15, M.L-.15, .6): B.push(M.frame(t, 0)); B.side([(-.1, 15.02), (.2, 15.02), (.48, 15.4), (.6, 15.82), (-.1, 15.82)], .03, 0, [[(.18+.1*math.cos(a), 15.5+.13*math.sin(a)) for a in [2*pi*i/9 for i in range(9)]]], mat='grey'); B.pop()
    open_deck(B)


def open_deck(B):
    v = D4; fore = [(3.86, 22.4), (3.86, 28.35), (1.95, 31.35)]; o = full([(2.5, 16.0), (3.6, 16.4), (3.6, 17.3), (4.35, 17.9), (4.55, 18.8), (4.35, 19.9), (3.86, 20.6)]+fore); B.prism(o, v-.12, v-.002, 'grey', top=False); B.prism(o, v-.002, v, 'deck', bottom=False); B.tube([(x, v-.06, z) for x, z in o], .05, 6, 'grey', closed=True); lin = full([(3.75, 24.6), (3.75, 28.3), (1.9, 31.2)]); B.prism(lin, v+.001, v+.02, 'lino', bottom=False)
    f = full([(3.86, 25.0), (3.86, 28.35), (1.95, 31.35)]); L = Line(f); screen(B, f, v-.1, v+1.1, .55, plates=False)
    for t in run_(.35, L.L-.35, .72): B.push(L.frame(t, 0)); web(B, [(.02, v+.1), (.16, v+.8), (.18, v+1.05), (.02, v+1.05)], .03); B.pop()
    # the wind's plates: broad ones leaning out before its three fore flats, framed and stayed
    q = full([(3.9, 26.6), (3.9, 28.4), (1.97, 31.4)]); a, b = outset(q, .12), outset(q, .62); y0, y1 = v+.05, v+1.62; grid(B, [[(x, y0, z) for x, z in a], [(x, y1, z) for x, z in b]], 'grey'); grid(B, [[(x, y0, z) for x, z in outset(q, .08)], [(x, y1, z) for x, z in outset(q, .58)]], 'grey', flip=True); B.tube([(x, y1, z) for x, z in outset(q, .6)], .04, 6, 'grey'); B.tube([(x, y0, z) for x, z in a], .035, 6, 'grey'); B.tube([(x, (y0+y1)/2, z) for x, z in outset(q, .4)], .022, 5, 'grey'); M = Line(q)
    for t in run_(.1, M.L-.1, .62): B.push(M.frame(t, 0)); B.beam((0, y0, .14), (0, y1, .64), .05, .05, 'grey'); B.beam((0, y1-.25, .5), (0, v+1.05, .02), .04, .05, 'grey'); [stud(B, e, lerp(y0, y1, k), .14+.5*k+.01, .013, .013) for k in (.12, .3, .7, .88) for e in (-.06, .06)]; B.pop()
    for s in (1, -1):
        lines_on(B, S_([(2.5, 16.08), (3.52, 16.45), (3.52, 17.32), (4.27, 17.95), (4.47, 18.8), (4.27, 19.85), (3.79, 20.55), (3.79, 24.9)], s), v, h=1.0, every=.9)
        for x, z, a in ((3.3, 25.9, 1.6), (3.3, 27.2, 1.4), (2.9, 28.7, 1.0), (1.9, 30.2, .5)): big_glasses(B, s*x, v, z, s*a, .16)
        lamp_sight(B, s*3.95, v, 18.8, s*1.7); big_glasses(B, s*3.4, v, 20.6, s*1.8, .1); big_glasses(B, s*3.1, v, 17.2, s*2.3, .1); voicepipes(B, s*.9, v, 30.9, 0, 2, 1.05)
        [knee(B, (s*3.45, z), (s*(4.3 if 17.8 < z < 20 else 3.8), z), v-.12, .8, .045, True, .1) for z in (18.2, 19.4, 21.6, 23.2)]
        # side lamps in their screens
        B.push(T(s*3.9, v+.55, 23.6) @ RY(s*pi/2)); B.box(1.0, .06, .42, 0, -.3, .2, .01, 'grey'); B.cube(1.0, .56, .02, 0, 0, .012, 'black'); B.side([(0, -.3), (.42, -.3), (.42, .3), (0, .36)], .03, -s*.5, mat='grey'); B.lathe([(.14, 0), (.16, .04), (.16, .2), (.1, .24), (.1, .3), (0, .31)], s*.1, -.27, .22, 'y', 14, 'grey'); B.lathe([(.165, .05), (.165, .17)], s*.1, -.27, .22, 'y', 14, 'red' if s > 0 else 'blue'); B.pop()
        # the chart table under its hood, a duckboard's run before the glasses
        duckboard(B, s*1.2, v+.02, 29.9, 1.6, .9)
    compass_stand_(B, 0, v, 30.15); fn.locker_ if False else None; B.box(1.3, .95, .8, 0, v+.48, 28.95, .04, 'grey')


# ---- the compass bridge, stepped back ------------------------------------------------------------------------------------------------------------------------
def eave(B, o, y0, y1, inn, y2, gut=None):
    """A roof like hers: a lip that stands out over the windows, a slope of plates up from it to the foot of the next tier."""
    f = full(o); e = outset(f, .26); B.loft([[(x, y0, z) for x, z in outset(f, -.03)], [(x, y0, z) for x, z in e], [(x, y0+.1, z) for x, z in outset(f, .3)], [(x, y1, z) for x, z in outset(f, .24)]]+[[(x, y2, z) for x, z in full(inn)]], 'grey', caps=False); B.tube([(x, y0+.06, z) for x, z in outset(f, .3)], .04, 6, 'grey')
    for p, q in zip(outset(f, .24), full(inn)): B.tube([(p[0], y1+.008, p[1]), (q[0], y2+.008, q[1])], .022, 4, 'grey')
    L0, L1_ = Line(outset(f, .24)), Line(full(inn))
    for t in run_(.06, .94, .055): a, b = L0.at(L0.L*t), L1_.at(L1_.L*t); [stud(B.push(T(lerp(a[0], b[0], k), lerp(y1, y2, k)+.004, lerp(a[1], b[1], k)) @ RX(-pi/2)) or B, 0, 0, 0, .013, .013) or B.pop() for k in (.1, .35, .6, .85)]


def compass_bridge(out):
    B = P('Compass_Bridge'); B.crease = 32; out.append(B); v = D4; f, L = panes(B, H3, W3, W3T, .48, visor=.0, wipe=3); B.wall(outset(f, .01), v-.02, W3+.02, .05); seams(B, L, v+.05, W3-.08, .95, laps=(v+.45,)); B.tube([(x, W3+.01, z) for x, z in outset(f, .025)], .04, 6, 'grey'); B.wall(outset(f, .01), W3T-.02, E3+.03, .05)
    eave(B, H3, E3, E3+.12, [(3.12, 22.4), (3.12, 24.55), (1.32, 26.3)], 19.98)
    # the gutter raised round the foot of the tier above
    g = full([(3.3, 23.6), (3.3, 24.75), (1.42, 26.75)]); B.wall(g, 19.75, 20.12, .06); B.tube([(x, 20.12, z) for x, z in g], .045, 6, 'grey')
    for x, z in ((1.6, 27.55), (-1.6, 27.55), (0, 27.75)): B.push(T(x, E3+.18, z)); B.lathe([(.16, 0), (.16, .16), (.22, .19), (.22, .28), (0, .33)], ax='y', seg=16, mat='grey'); B.pop()
    B.box(.4, .3, .3, 0, 19.78, 27.0, .03, 'grey'); B.lathe([(.12, .15), (.14, .17), (.14, .24), (0, .25)], 0, 19.78, 27.0, 'z', 16, 'glass')
    for s in (1, -1):
        # the walls abaft it: the chart house, its doors; the plate that sweeps up to the tier over it
        A = Skin([(v-.02, [(2.0, 16.6), (2.55, 17.2), (2.55, 21.2), (3.5, 22.4)]), (E3+.04, [(2.0, 16.6), (2.55, 17.2), (2.55, 21.2), (3.5, 22.4)]), (E3+.05, [(2.0, 16.6), (2.55, 17.2), (2.55, 21.0), (3.1, 21.7)]), (21.0, [(2.0, 16.6), (2.55, 17.2), (2.55, 21.0), (3.1, 21.7)])]); A.draw(B, s); A.seams(B, s, (.25, .4, .55, .75), (18.4, 19.4))
        for z in (18.0, 20.3): B.push(T(s*2.55, v+.08, z) @ RY(s*pi/2)); B.door(0, 0, 0, 'z+', .64, 1.56); B.pop()
        for y, z in ((18.7, 19.1), (18.7, 21.0)): B.push(T(s*2.56, y, z) @ RY(s*pi/2)); B.port(0, 0, 0, 'z+', .15); B.pop()
        for y, z, w, h in ((18.6, 18.7, .4, .5), (18.3, 19.6, .36, .6)): B.push(T(s*2.56, y, z) @ RY(s*pi/2)); B.box(w, h, .16, 0, 0, .07, .02, 'grey'); [B.cube(w*.7, .02, .02, 0, h*k, .155, 'dark') for k in (-.25, 0, .25)]; B.tube([(0, h/2, .06), (0, h/2+.7, .05)], .02, 5, 'dark'); B.pop()
        for z, r in ((19.95, .05), (19.75, .03)): B.tube([(s*2.63, y, z) for y in (v+.02, D2-.12)], r, 7, 'grey' if r > .04 else 'dark')
        # the wing's bulwark at the level over it, cut down aft in a slope, its lookouts
        w = [(3.55, 17.6), (3.72, 18.1), (3.72, 22.6), (3.5, 23.3)]; d = S_([(2.5, 17.2)]+w+[(3.0, 23.3), (2.5, 21.2)], s); B.prism(d, D2-.1, D2-.002, 'grey', top=False); B.prism(d, D2-.002, D2, 'deck', bottom=False); L = Line(S_(w, s)); h = lambda z: D2+(1.05 if z > 21.0 else lerp(.62, 1.05, max(0, (z-20.2)/.8)) if z > 20.2 else .62)
        zz = [17.6, 18.1, 19.2, 20.2, 21.0, 22.6, 23.3]; xx = [3.55, 3.72, 3.72, 3.72, 3.72, 3.72, 3.5]; grid(B, [[(s*x, D2-.1, z) for x, z in zip(xx, zz)], [(s*x, h(z), z) for x, z in zip(xx, zz)]], 'grey', flip=s > 0); grid(B, [[(s*(x-.05), D2-.1, z) for x, z in zip(xx, zz)], [(s*(x-.05), h(z), z) for x, z in zip(xx, zz)]], 'grey', flip=s < 0); [B.tube([(s*(x-.025), y(z), z) for x, z in zip(xx, zz)], .045, 6, 'grey') for y in (h, lambda z: D2-.09)]; B.wall(S_([(2.6, 17.25), (3.55, 17.6)], s), D2-.1, D2+.62, .05)
        for z in (18.4, 20.0, 21.6): knee(B, (s*2.55, z), (s*3.68, z), D2-.1, .8, .045, True, .1)
        for z, a in ((18.6, 1.9), (19.7, 1.75), (20.8, 1.6), (22.0, 1.45)): big_glasses(B, s*3.25, D2, z, s*a, .1)
        ladderway(B, s*3.0, 18.0 if False else 24.2, D4, 22.6, D2, .5) if False else None
    B.wall([(-2.0, 16.6), (2.0, 16.6)], v-.02, 21.0, .05)
    with B.at(T(0, 0, 16.6) @ RY(pi)): B.door(-1.1, v+.08, 0, 'z+', .64, 1.56); B.rungs(1.2, D4+.3, DR, 0, 'z+', .4, .33, .12); [B.port(x, y, 0, 'z+', .15) for x, y in ((0, 18.9), (0, 20.4), (-1.2, 20.4))]; [B.tube([(x, D4, .06), (x, 20.9, .06)], .03, 6, 'dark') for x in (.5, .6)]


# ---- the upper bridge, the lookouts' trench, her directors -----------------------------------------------------------------------------------------------------
RO = [(2.3, 16.35), (3.35, 17.0), (3.35, 21.6), (3.1, 24.5), (1.3, 26.25)]
def upper_bridge(out):
    B = P('Upper_Bridge'); B.crease = 32; out.append(B); f, L = panes(B, H2, W2, W2T, .42, visor=0, wipe=3); B.wall(outset(f, .01), D2-.1, W2+.02, .05); B.tube([(x, W2+.01, z) for x, z in outset(f, .025)], .035, 6, 'grey'); B.wall(outset(f, .01), W2T-.02, E2+.03, .05)
    # its roof: carried right aft over the wings, its fore part sloped
    r = full(RO); B.prism(r, E2, E2+.1, 'grey'); eave(B, [(3.35, 21.6)]+H2[1:], E2, E2+.12, [(2.35, 21.4), (2.35, 23.4), (1.1, 25.0)], DR+.06); e = outset(r, .03); B.tube([(x, E2+.05, z) for x, z in full([(2.3, 16.35), (3.35, 17.0), (3.35, 21.6)])], .05, 6, 'grey')
    for s in (1, -1):
        for z in (17.8, 19.4, 21.0): B.beam((s*2.55, E2-.08, z), (s*3.3, E2-.08, z), .06, .16, 'grey')
        for z in (17.3, 21.4): B.tube([(s*3.25, D2+.6, z), (s*3.25, E2, z)], .05, 8, 'grey')
    # the trench: a bulwark curved in plan either side of her head, the lookouts' eight glasses in it
    for s in (1, -1):
        w = [(1.75, 17.0), (3.05, 17.25), (3.3, 17.7), (3.3, 22.4), (2.95, 22.95), (2.2, 23.15)]; q = S_(w, s); fl = S_([(1.4, 17.0)]+w[1:]+[(1.4, 23.1)], s); B.prism(fl, E2+.1, DR-.14, 'grey'); B.prism(fl, DR-.14, DR-.13, 'deck', bottom=False); screen(B, q, DR-.32, DR+.62, .5, plates=False); B.tube([(x, DR-.32, z) for x, z in q], .05, 6, 'grey')
        for z in (18.4, 19.5, 20.6, 21.7): big_glasses(B, s*2.72, DR-.3, z, s*pi/2, .02)
        B.box(.62, .5, .62, s*2.75, DR+.05, 16.75, .05, 'grey'); B.lathe([(.18, .3), (.2, .32), (.2, .42), (0, .43)], s*2.75, DR+.05, 16.75, 'z', 16, 'glass') if False else None
    # her head: a block with ports down its sides, the deck on it
    o = [(1.35, 16.9), (1.75, 17.6), (1.75, 23.1), (1.45, 24.6), (.85, 25.35)]; g = full(o); B.wall(g, DR-.14, DT-.05, .05, closed=True); q = outset(g, .07, True); B.prism(q, DT-.1, DT-.002, 'grey', top=False); B.prism(q, DT-.002, DT, 'deck', bottom=False); B.tube([(x, DT-.05, z) for x, z in q], .045, 6, 'grey', closed=True); seams(B, Line(g), DR, DT-.12, .95, laps=(22.2,))
    for s in (1, -1):
        for z in (18.3, 19.7, 21.1, 22.5): B.push(T(s*1.78, 22.3, z) @ RY(s*pi/2)); B.port(0, 0, 0, 'z+', .19); B.pop()
        lines_on(B, S_([(1.72, 19.3), (1.72, 23.1), (1.44, 24.5)], s), DT, h=.95, every=.85)
    B.push(T(0, 22.15, 25.36)); B.box(.5, .34, .06, 0, 0, 0, .02, 'grey'); B.cube(.38, .22, .02, 0, 0, .035, 'glass'); B.cube(.56, .03, .16, 0, .21, .07, 'grey'); B.pop()
    # her small director ahead: the shut hood for the sights her guns were fired by when the great one was out
    z = ZS; B.lathe([(.86, 0), (.86, .1), (.72, .16), (.72, .5), (.8, .54), (.8, .62), (.74, .66), (.74, 1.15), (.66, 1.32), (.3, 1.42), (0, 1.44)], 0, DT, z, 'y', 34, 'grey'); B.bolts(16, .8, 0, DT+.1, z, r=.018); B.box(.5, .34, 1.0, 0, DT+1.36, z+.1, .1, 'grey'); [(B.box(.26, .24, .07, e, DT+.92, z+.7, .015, 'grey'), B.cube(.17, .15, .02, e, DT+.92, z+.745, 'glass')) for e in (-.3, .3)]; [B.box(.24, .3, .5, s*.76, DT+.9, z, .06, 'grey') for s in (1, -1)]; B.push(T(0, DT, z) @ RY(pi)); B.door(0, .56 if False else .18, .73, 'z+', .46, .9) if False else None; B.pop()
    # the main one: the closed drum with its sights cut in it
    B.lathe([(1.5, DT-.02), (1.5, DT+.1), (1.32, DT+.18), (1.32, DT+.26), (0, DT+.26)], 0, 0, ZD, 'y', 48, 'grey'); B.push(T(0, DT+.2, ZD) @ Matrix.Diagonal((.86, .96, .86, 1))); director(B, 0, 0, 0); B.pop()
    # the tapering tower of her rangefinder, the set on its head, its long arms
    B.lathe([(1.62, DR-.16), (1.62, DR+.35), (1.52, DR+.42), (1.4, DT), (1.06, 24.72), (1.12, 24.76), (1.12, 24.88), (0, 24.88)], 0, 0, ZR, 'y', 44, 'grey'); [B.ring(r_, .022, 0, y, ZR, 'y', 44, 5, 'grey') for r_, y in ((1.35, 23.15), (1.23, 23.8), (1.12, 24.4))]; [(pu(B, T(0, 0, ZR) @ RY(2*pi*(k+.5)/12)), B.beam((0, DT, 1.4), (0, 24.7, 1.06), .07, .02, 'grey'), B.pop()) for k in range(12)]; B.push(T(0, 0, ZR) @ RY(pi)); B.rungs(0, DR+.4, 24.6, 1.3, 'z+', .38, .33, .16) if False else [B.tube([(-.18, y, lerp(1.42, 1.08, (y-DT)/1.9)), (-.18, y, lerp(1.42, 1.08, (y-DT)/1.9)+.12), (.18, y, lerp(1.42, 1.08, (y-DT)/1.9)+.12), (.18, y, lerp(1.42, 1.08, (y-DT)/1.9))], .014, 4, 'rail') for y in run_(DT+.15, 24.6, .33)]; B.pop()
    B.push(T(0, 24.88, ZR)); B.lathe([(.98, 0), (.98, .12), (.86, .18), (.86, .95), (.78, 1.12), (.3, 1.24), (0, 1.26)], ax='y', seg=40, mat='grey'); B.bolts(18, .92, 0, .12, 0, r=.018)
    for e in (-1, 1):
        prof = [(.3, .7), (.3, 1.0), (.23, 1.06), (.23, 1.95), (.29, 1.98), (.29, 2.36), (.24, 2.42), (0, 2.43)]; B.push(RY(pi/2 if e > 0 else -pi/2)); B.lathe(prof, 0, .62, 0, 'z', 22, 'grey'); [B.ring(.24, .02, 0, .62, d, 'z', 22, 5, 'grey') for d in (1.3, 1.65)]; B.box(.3, .3, .1, .0, .62, 2.3, .02, 'grey') if False else None; B.pop(); B.push(T(e*2.18, .62, .28)); B.lathe([(.16, 0), (.16, .05), (0, .055)], ax='z', seg=16, mat='grey'); B.lathe([(.12, .056), (0, .058)], ax='z', seg=14, mat='glass'); B.pop()
    for a, w_, h_ in ((0, .4, .24), (.65, .28, .26), (-.65, .28, .26)): B.push(T(0, .72, 0) @ RY(a)); B.box(w_+.1, h_+.1, .07, 0, 0, .87, .015, 'grey'); B.cube(w_, h_, .02, 0, 0, .91, 'glass'); B.cube(w_+.14, .03, .15, 0, h_/2+.07, .94, 'grey'); B.pop()
    B.box(.5, .26, .8, 0, 1.24, .1, .08, 'grey'); B.pop()
    # signal gear on its shoulders: the horns that searched for ships, a pair a side on their brackets
    for s in (1, -1):
        x, v, z = 2.2, 23.35, 18.0; o = S_([(1.2, z-.55), (x-.1, z-.55), (x+.5, z-.2), (x+.5, z+.3), (x-.1, z+.62), (1.2, z+.62)], s); B.prism(o, v-.08, v, 'grey'); B.tube([(a, v-.04, b) for a, b in o], .035, 5, 'grey', closed=True); [knee(B, (s*1.25, z+e), (s*2.5, z+e*.6), v-.08, .8, .045, True, .09) for e in (-.4, .4)]; horns(B, s*x, v, z+.02, s*.45)
    B.lathe([(.05, 0), (.04, 1.9), (0, 1.92)], .9, DT, 22.8, 'y', 8, 'grey')


def stairs_(out):
    B = P('Bridge_Ladders'); out.append(B)
    for s in (1, -1): ladderway(B, s*3.9, 18.95, P2, 20.0, PL, .5); ladderway(B, s*3.1, 25.0, D4, 23.35, D2, .5) if False else None
    ladderway(B, 4.0, 22.2 if False else 16.6, P2, 17.9, D4, .5) if False else None


PARTS = [tower, fore_terraces, lower_bridge, compass_bridge, upper_bridge, stairs_]
SEATS = []; KINDS = {}
VIEWS = {'front': ((-9, 13, 64), (0, 14.5, 26), 34), 'bow': ((-30, 22, 56), (0, 14.6, 25), 36), 'port': ((56, 16, 25), (0, 14.8, 25), 36), 'aft': ((24, 25, -8), (0, 16.5, 21), 38), 'high': ((-20, 36, 46), (0, 19, 24), 32), 'close': ((-10, 20.5, 40), (0, 18.6, 27), 34), 'photo': ((26, 25, 52), (0, 13.5, 27), 34), 'quarter': ((30, 27, 2), (0, 15.5, 22), 38), 'cheek': ((-18, 17, 38), (-4, 13.5, 27), 34), 'terrace': ((16, 17, 56), (0, 9, 38), 40)}


def build():
    out = []
    for f in PARTS: f(out)
    return out, {}
