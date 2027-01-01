"""Steel Currents: Naval Battles. The Agano's bridge, tier by tier: the foot on her fore house, its face rounded, a broad
platform out before it for two triple 25 mm; the signal deck, its bulwark drawn out from her face in a chevron on pierced webs,
lamps and flag lockers behind it; a rounded storey corbelled out at its head; the compass bridge, a faceted box glazed from cheek
to cheek, a wind plate standing out over the glass, its wings open abaft behind their own screens; the lookouts' platform on its
roof, its screen leaning out; and abaft all that the round trunk that climbs through, spreads into a drum and carries the
many-sided director tower with the six-metre rangefinder through it, the mattress of her surface set on its face, the pan of her
main director over that. Off pictures of detailed models of her and the photographs of her at Sasebo in October 1942. Metres: x
to port, z ahead of a point 22 m ahead of her middle, y over her waterline. Outlines run up her port side, aft forward."""
import mutsu_bridge as mb
from mutsu_bridge import *
import fine as fn
from kongo_bridge import seamed
import aki_bridge as ak
from aki_bridge import Shaft, soft, ring3, mixo, ports_, doors_, slit, pod
from ijn import horn22, director94, rf15, sight95

FT_, GP, SD, CB, L1, DR, TH, PN = 7.2, 9.0, 11.4, 13.65, 16.3, 17.75, 20.0, 21.35       # her fore house's roof, the guns' platform, the signal deck, the compass bridge, its roof, the drum's head, the tower's head, the pan her director stands in
ZT = -1.15                                                                                 # the middle of the trunk
S0 = [(2.3, -3.6), (2.95, -2.9), (3.1, -.4), (3.05, 2.4), (2.5, 3.9), (1.2, 4.45), (0, 4.5)]
S1 = [(1.9, -3.0), (2.6, -2.4), (2.75, 0), (2.75, 2.3), (2.3, 3.7), (1.1, 4.3), (0, 4.4)]
S2 = [(1.9, -2.9), (2.7, -2.3), (2.85, 0), (2.85, 2.4), (2.4, 3.8), (1.2, 4.4), (0, 4.5)]
C = [(2.95, .3), (2.95, 2.85), (1.6, 4.62)]
WG = [(1.6, -2.7), (2.7, -2.6), (3.45, -1.9), (3.5, -.4), (3.35, .55), (2.97, .95)]
GO = [(3.0, 4.3), (4.4, 4.5), (4.75, 5.3), (4.7, 7.6), (3.9, 8.8), (2.4, 9.3), (0, 9.35)]
SO = [(0, -5.1), (2.6, -5.1), (4.2, -4.4), (4.55, -2.8), (4.5, 1.2), (3.6, 3.4), (1.7, 5.0), (0, 5.15)]
LO = [(0, -.2), (1.7, -.6), (3.1, .1), (3.25, 2.95), (1.85, 4.85)]


def foot(out):
    B = P('Tower_Foot'); B.crease = 32; out.append(B); S = Shaft(S0, S0, FT_-.05, SD-.05); S.draw(B, (FT_+.08, 8.6, 10.1), 1.2); L0 = Line(S.at(9)).L
    ports_(B, S, 8.55, [t/L0 for t in (1.6, 4.4, 6.9)]); ports_(B, S, 10.5, [t/L0 for t in (1.2, 2.4, 5.8, 7.2, 8.3)], .15); doors_(B, S, FT_, (2.9/L0,)); doors_(B, S, GP, (6.6/L0,), h=1.55)
    for m, sg in S.let(8.7, (5.7/L0,), None): B.push(m); louvre(B, .8, .7); B.pop()
    with B.at(T(0, FT_+.06, -3.62) @ RY(pi)): B.door(0, 0, 0, 'z+', .7, 1.6)
    for s in (1, -1):
        L_ = Line(S_(S.at(9), s)); g = lambda t: t if s > 0 else L_.L-t
        for t, r in ((3.7, .07), (3.95, .05), (7.7, .06)): steam(B, [tuple(L_.frame(g(t), y, .12) @ Vector((0, 0, 0))) for y in (FT_+.02, 9.2, SD-.2)], r, .1, 1.2)
        for y in run_(FT_+.3, SD-.2, .34): q = [tuple(L_.frame(g(1.95), y, 0) @ Vector(v)) for v in ((-.2, 0, 0), (-.2, 0, .13), (.2, 0, .13), (.2, 0, 0))]; B.tube(q, .015, 4, 'rail')


def gun_deck(out):
    """The platform out before her foot for a pair of triple 25 mm: rounded at its corners, on a plated stem and webs, the ready lockers between the guns, a sighting stand behind each."""
    B = P('Gun_Platform'); B.crease = 32; out.append(B); o = rnd(GO, 2); y = GP; deckp(B, o, y, .1, .6); w = whole(o); screen(B, w, y-.08, y+1.05, .85); L_ = Line(w)
    st = [(2.55, 3.4), (2.6, 6.1), (2.1, 7.5), (1.0, 8.2), (0, 8.3)]; b = soft(st); B.loft([ring3(b, v) for v in (FT_-.05, 8.2, 8.7, y-.09)], 'grey', caps=False); seamed(B, [(x, z) for x, z in b], FT_, y-.1, .95, laps=(8.1,)); [B.tube(ring3(b, v, 1.004, 4.0), .024, 5, 'grey') for v in (FT_+.06,)]
    under(B, o, y, .56, 5.6, .95, .85, (.8,))
    for s in (1, -1):
        M = Line(S_(b, s)); g = lambda t: t if s > 0 else M.L-t
        with B.at(M.frame(g(1.5), FT_+.06, .02)): B.door(0, 0, 0, 'z+', .66, 1.5)
        for t in (2.9, 4.2, 5.4):
            with B.at(M.frame(g(t), 8.3, .02)): B.port(0, 0, 0, 'z+', .15)
        B.lathe([(1.15, 0), (1.15, .05), (1.0, .08)], s*3.05, y, 7.05, 'y', 36, 'grey')
        ready_box(B, s*.55, y, 8.75, .8, .55, .5, 0); ready_box(B, s*4.15, y, 5.0, .75, .6, .42, s*pi/2); sight95(B, s*1.0, y, 5.35, s*.3); B.locker(s*1.95, y, 4.75, .8, .8, .42, 0, 'grey'); voicepipes(B, s*.25, y, 5.0, 0, 2, 1.05)
    # the ready-use house between the guns, its lids and its louvre
    q = [(.75, 5.9), (.95, 6.15), (.95, 7.75), (.75, 8.0)]; B.prism(mirror(q), y-.01, y+1.25, 'grey', bottom=False); B.tube([(x, y+1.25, z) for x, z in mirror(q)], .03, 5, 'grey', closed=True); [(B.box(.62, .07, .7, s*.42, y+1.29, z, .02, 'grey'), B.box(.3, .05, .06, s*.42, y+1.34, z+.2, .01, 'dark')) for s in (1, -1) for z in (6.5, 7.35)]
    for s in (1, -1):
        with B.at(T(s*.96, y+.7, 6.95) @ RY(s*pi/2)): louvre(B, .7, .5)


def signal_deck(out):
    B = P('Signal_Deck'); B.crease = 32; out.append(B); o = rnd(SO, 1); y = SD; deckp(B, o, y, .1, .6); under(B, o, y, .62, -.2, .95, .8, (.84,)); a = [p for p in SO if p[1] > -1.0]; w = whole([(4.52, -.6)]+[p for p in SO if p[1] > 1])
    # its bulwark: a chevron of plate from her sides to a blunt point under her windows, leaning out, straps and knees at every butt
    hi = [(x*1.045, y+1.12, z*1.045) for x, z in w]; lo_ = [(x, y-.12, z) for x, z in w]; grid(B, [lo_, hi], 'grey'); grid(B, [[(x*.99, v, z*.99) for x, v, z in r] for r in (lo_, hi)], 'grey', flip=True); B.tube(hi, .045, 6, 'grey'); L_ = Line(w); n = round(L_.L/.9)
    for i in range(n):
        with B.at(L_.frame(L_.L*(i+.5)/n, y, 0)): B.add([(0, -.05, .03), (0, 1.08, .17), (0, 0, -.42)], [(0, 1, 2), (2, 1, 0)], 'grey'); B.box(.1, 1.05, .02, 0, .5, .1, .005, 'grey', RX(.13)); [B.lathe([(.02, 0), (.016, .018), (0, .02)], 0, v, .06+.12*v, 'z', 5, 'grey') for v in (.1, .4, .7, .95)]
    for s in (1, -1):
        lines_on(B, S_([(0, -5.0), (2.55, -5.0), (4.1, -4.3), (4.45, -2.8), (4.45, -.7)], s), y, every=.85)
        LAMPS.append(('sl_jpn60', s*3.7, y+.72, -3.4, s)); B.lathe([(.5, 0), (.5, .06), (.3, .12), (.27, .6), (.42, .66), (.42, .72), (0, .72)], s*3.7, y, -3.4, 'y', 30, 'grey')
        big_glasses(B, s*4.05, y, .1, s*1.5, .12); big_glasses(B, s*3.9, y, 1.5, s*1.3, .12); big_glasses(B, s*4.05, y, -1.5, s*1.6, .12); voicepipes(B, s*3.2, y, 2.7, s*.8, 2, 1.0); lamp60(B, s*2.2, y, -4.4, s*2.7) if False else B.locker(s*2.1, y, -4.5, .9, .8, .42, pi, 'grey')
        # flag lockers against the house, a pigeonhole to a flag
        for i in range(2):
            z = -1.7+1.25*i; B.box(.4, .95, 1.12, s*3.0, y+.55, z, .025, 'grey'); [B.cube(.02, .16, .15, s*3.205, y+.24+.2*j, z-.42+.17*k, 'dark') for j in range(4) for k in range(6)]
        B.tube([(s*4.4, y, -2.0), (s*4.55, y+3.6, -2.1)], .03, 6, 'grey')
        ladderway(B, s*3.6, -6.6 if False else -5.9, GP-.9 if False else FT_, -4.6, y, .58) if s > 0 else B.stairs((-3.3, FT_, -7.2), (-3.3, y-.05, -4.9), .58)
    B.box(1.5, .06, .9, 0, y+.02, 4.72, .01, 'grey')
    S = Shaft(S1, S2, y-.02, CB-.42); S.draw(B, (y+.08, 12.7), 1.1); L0 = Line(S.at(12.4)).L; ports_(B, S, 12.65, [t/L0 for t in (1.1, 4.3, 5.4, 6.6, 7.6, 8.3)], .15); doors_(B, S, y, (3.3/L0,), h=1.55)
    B.loft([ring3(soft(S2), CB-.44), ring3([(x*1.05, z*1.015) for x, z in soft(S2)], CB-.2), ring3([(x*1.1, z*1.03) for x, z in soft(S2)], CB-.06)], 'grey', caps=False)
    for s in (1, -1):
        M = Line(S_(S.at(12.4), s)); g = lambda t: t if s > 0 else M.L-t; m = [tuple(M.frame(g(t), v, .1) @ Vector((0, 0, 0))) for t, v in ((5.95, y+.02), (5.95, 12.9), (6.25, 13.15), (7.0, 13.15))]; B.tube(m, .06, 9, 'grey'); [B.tube([tuple(M.frame(g(4.85+e), v, .06) @ Vector((0, 0, 0))) for v in (y+.02, CB-.45)], .03, 6, 'grey') for e in (0, .12)]


def compass(out):
    """The compass bridge: five flats of plate, glass over them right round, a drip rail and the wind plate over the glass; open wings abaft behind their own screens, stairs down from each."""
    B = P('Compass_Bridge'); B.crease = 30; out.append(B); y, y1, h, top = CB, CB+1.18, .92, L1-.1; o = C; fw = whole(o); f = mirror(o); fl = mirror([(1.6, -2.75)]+[(2.95, -2.5), (2.95, .3)]+o[1:]); B.prism(fl, y-.08, y-.002, 'grey', top=False); B.prism(fl, y-.002, y, 'deck', bottom=False); tread(B, fl, y, .6); L_ = Line(fw)
    B.wall(fw, y-.05, y1, .05); B.wall(fw, y1+h, top, .05); framed(B, L_, y1, h, .6, mull=.08, visor=.16, wipe=2, deep=.05); plated(B, outset(fw, .012), y, y1-.05, .92); [B.tube([(x, v, z) for x, z in outset(fw, .02)], .028, 5, 'grey') for v in (y1-.03, y1+h+.04, y+.04)]
    B.tube([(x, y-.07, z) for x, z in outset(fw, -.01)], .055, 7, 'grey')
    for i, (x, z) in enumerate(fw): B.tube([(x*1.004, v, z*1.004) for v in (y-.04, y1)], .03, 6, 'grey')                       # the corner angles
    # the wind plate: a leaf standing out over the glass on a comb of knees
    e = outset(fw[1:-1] if False else fw, .52); v = top-.02; grid(B, [[(x, v, z) for x, z in fw], [(x, v+.12, z) for x, z in e]], 'grey'); grid(B, [[(x, v-.03, z) for x, z in fw], [(x, v+.09, z) for x, z in e]], 'grey', flip=True); B.tube([(x, v+.11, z) for x, z in e], .03, 5, 'grey'); E_ = Line(e); n = 21
    for i in range(n): t = (i+.5)/n; p, q = L_.at(L_.L*t), E_.at(E_.L*t); B.add([(p[0], v-.02, p[1]), (q[0], v+.1, q[1]), (p[0], v-.32, p[1])], [(0, 1, 2), (2, 1, 0)], 'grey')
    for s in (1, -1):
        w = rnd([(0, -2.7)]+WG, 1)[1:] if False else WG; u = [(2.9, -2.55)]+w[1:]+[(2.9, .9)]; u = S_(u, s); B.prism(u, y-.08, y, 'grey'); q = S_(w[1:], s); screen(B, q, y-.08, y+1.08, .7); [knee(B, (s*2.6, z), (s*x, z), y-.08, .8, .045, True, .1) for x, z in ((3.3, -1.7), (3.45, -.7), (3.35, .3))]
        # the bulkhead at the after end of the glazed part: a door on to the wing, a window either side
        M = Line([(s*2.95, .3), (s*1.0, .3)][::s] if False else ([(s*2.95, .3), (s*.95, .3)] if s < 0 else [(.95, .3), (2.95, .3)][::-1])); B.wall([(s*2.95, .3), (s*1.0, .3)][::s], y, top, .05)
        with B.at(T(s*2.3, y+.06, .27) @ RY(pi)): B.door(0, 0, 0, 'z+', .68, 1.7)
        with B.at(T(s*1.45, y+1.55, .27) @ RY(pi)): B.port(0, 0, 0, 'z+', .16)
        big_glasses(B, s*2.95, y, -.9, s*1.5, .12); B.tube([(s*2.9, y, -2.4), (s*2.9, L1-.1, -1.9)], .05, 8, 'grey'); B.tube([(s*3.3, y+1.0, .4), (s*3.0, L1-.15, .55)], .035, 7, 'grey'); voicepipes(B, s*3.15, y, -1.7, s*1.5, 2, .95)
        # a side lamp in its long screen on each cheek
        B.cube(.04, .5, 1.1, s*3.02, y+.75, 1.75, 'black'); B.box(.34, .04, 1.1, s*3.17, y+.5, 1.75, .01, 'grey'); B.lathe([(.1, .0), (.12, .04), (.12, .26), (.07, .32), (0, .33)], s*3.17, y+.52, 1.35, 'y', 14, 'grey'); B.lathe([(.125, .07), (.125, .22)], s*3.17, y+.52, 1.35, 'y', 14, 'glass')
        big_glasses(B, s*2.2, y, 2.7, s*1.0, .12); big_glasses(B, s*1.3, y, 3.9, s*.4, .12); stand_box(B, s*2.3, y, 1.2, s*.7, 1)
        ladderway(B, s*1.95, -4.5, SD, -3.0, y, .52)
    lines_on(B, [(-1.6, -2.7), (1.6, -2.7)], y, every=.8); tb.compass_stand_(B, 0, y, 3.4); voicepipes(B, 0, y, 4.3, 0, 4, 1.0); B.box(1.3, .85, .7, 0, y+.43, 1.3, .03, 'wood')


def lookouts(out):
    """The open deck on its roof: a screen that leans out all round it, the lookouts' glasses side by side, the sights for her light guns, a small rangefinder."""
    B = P('Lookout_Deck'); B.crease = 32; out.append(B); o = LO; y = L1; B.prism(mirror(o), y-.1, y-.002, 'grey', top=False); B.prism(mirror(o), y-.002, y, 'deck', bottom=False); tread(B, mirror(o), y, .6); w = whole(o[1:]); hi = [(x*1.07, y+1.02, 2.2+(z-2.2)*1.09) for x, z in w]; lo_ = [(x, y-.1, z) for x, z in w]; grid(B, [lo_, hi], 'grey'); grid(B, [[(x*.985, v, 2.2+(z-2.2)*.985) for x, v, z in r] for r in (lo_, hi)], 'grey', flip=True); B.tube(hi, .042, 6, 'grey'); B.tube(lo_, .035, 5, 'grey'); L_ = Line(w); n = round(L_.L/.75)
    for i in range(n):
        with B.at(L_.frame(L_.L*(i+.5)/n, y, 0)): B.add([(0, -.05, .02), (0, .98, .18), (0, 0, -.36)], [(0, 1, 2), (2, 1, 0)], 'grey'); B.box(.09, .98, .02, 0, .46, .1, .005, 'grey', RX(.17))
    windscreen(B, [(x, z) for x, _, z in hi if z > 1.5], y+1.02, .14, .22, .8)
    for s in (1, -1):
        for x, z, a in ((2.75, .7, 1.6), (2.8, 1.8, 1.5), (2.7, 2.9, 1.1), (2.0, 3.8, .8)): big_glasses(B, s*x, y, z, s*a, .15)
        sight95(B, s*1.7, y, .4, s*1.4); voicepipes(B, s*.5, y, 4.3, 0, 2, .9)
        # the little decks for the flankers, out from its after corners on struts
        q = [(2.9, -.2), (4.2, -.3), (4.35, .5), (4.2, 1.6), (3.2, 1.7)]; u = S_(q, s); B.prism(u, y-.55, y-.47, 'grey'); screen(B, S_(q[1:4], s), y-.55, y+.4, .7); lines_on(B, S_([(3.0, -.22), (4.15, -.28)], s), y-.47, every=.6, h=.9); [B.rod((s*4.1, y-.56, z), (s*2.95, y-1.7, z), .04, 7, 'grey') for z in (.0, 1.4)]; big_glasses(B, s*3.8, y-.47, .65, s*1.57, .13)
    rf15(B, 0, y, 3.3, 0, 1.6)


def trunk(out):
    """The trunk her director tower stands on: a round shaft that draws in as it climbs out of the signal deck, spreads into a drum with a gallery of look-out ports, and carries the many-sided tower."""
    B = P('Tower'); B.crease = 32; out.append(B); z = ZT; B.lathe([(1.9, SD-.02), (1.78, CB), (1.42, 15.7), (1.36, 16.0), (1.5, 16.25), (1.72, 16.42), (1.72, DR-.12), (1.64, DR), (0, DR)], 0, 0, z, 'y', 60, 'grey'); [B.ring(r+.012, .024, 0, v, z, 'y', 60, 5, 'grey') for r, v in ((1.86, SD+.08), (1.785, CB+.05), (1.6, 14.7), (1.725, 16.5), (1.725, DR-.2))]
    for a in [2*pi*(i+.5)/14 for i in range(14)]: B.beam((1.735*math.sin(a), 16.5, z+1.735*math.cos(a)), (1.735*math.sin(a), DR-.2, z+1.735*math.cos(a)), .08, .014, 'grey')
    for a in (-2.6, -1.9, -1.2, 1.2, 1.9, 2.6):
        with B.at(T(0, 17.05, z) @ RY(a)): B.box(.46, .34, .08, 0, 0, 1.73, .03, 'grey'); B.cube(.32, .2, .02, 0, 0, 1.78, 'black'); B.box(.5, .035, .2, 0, .2, 1.8, .01, 'grey')
    for a, v in ((pi, SD), (pi, CB)):
        with B.at(T(0, v+.05, z) @ RY(a) @ RX(.055 if v == SD else .15)): B.door(0, 0, 1.92 if v == SD else 1.79, 'z+', .62, 1.5)
    for a in (2.2, -2.2): y0 = CB+.3; [B.tube([(r_*math.sin(a+e), y, z+r_*math.cos(a+e)) for e, r_ in ((-.1, r(y)), (-.1, r(y)+.13), (.1, r(y)+.13), (.1, r(y)))], .014, 4, 'rail') for r in [table([(CB, 1.78), (15.7, 1.42), (16.0, 1.36), (16.42, 1.72), (18, 1.72)])] for y in run_(y0, DR-.1, .34)]
    # the tower: eight flats, a flared skirt, doors aft, sight hoods in its face and cheeks, the rangefinder's arms through it
    o = [(1.25, -3.2), (2.35, -2.3), (2.45, .35), (1.45, 1.3), (0, 1.3)]; y0, y1 = DR+.02, TH-.35; H = lambda k, v: [(x*k, v, -1+(q+1)*k) for x, q in mirror(o)]; B.loft([H(.72, y0-.02), H(.97, y0+.22), H(1, y0+.3), H(1, y1-.12), H(.95, y1)], 'grey', caps=False); B.prism([(x*.95, -1+(q+1)*.95) for x, q in mirror(o)], y1-.03, y1, 'deck', bottom=False); [B.tube(H(1.004, v), .024, 5, 'grey', closed=True) for v in (y0+.3, y1-.13, (y0+y1)/2)]; [B.tube([(x*1.003, v, -1+(q+1)*1.003) for v in (y0+.3, y1-.12)], .026, 5, 'grey') for x, q in mirror(o)]; plated(B, outset(whole(o), .012), y0+.32, y1-.15, .8)
    yr = 18.75; arm_rf(B, 0, yr, -2.0, 6.7, .29)
    for s in (1, -1):
        B.lathe([(.62, 2.35), (.6, 2.55), (.42, 2.85), (.36, 2.95)], 0, yr, -2.0, 'x' if s > 0 else '-x', 28, 'grey'); [B.rod((s*2.35, yr+v, -2.0+e), (s*3.1, yr+v*.4, -2.0+e*.4), .035, 6, 'grey') for v in (.42, -.42) for e in (-.4, .4)]
        with B.at(T(s*2.46, 18.95, -.6) @ RY(s*pi/2)): B.box(.75, .6, .2, 0, 0, .05, .05, 'grey'); B.cube(.5, .3, .02, 0, 0, .16, 'black'); B.box(.85, .05, .34, 0, .34, .14, .015, 'grey'); [B.cube(.035, .3, .03, e, 0, .165, 'grey') for e in (-.1, .1)]
        with B.at(T(s*1.95, 18.9, .85) @ RY(s*.8)): B.box(.5, .5, .2, 0, 0, .04, .04, 'grey'); B.cube(.32, .28, .02, 0, 0, .15, 'black'); B.box(.58, .045, .3, 0, .29, .12, .015, 'grey')
        with B.at(T(s*.55, y0+.34, -3.22) @ RY(pi)): B.door(0, 0, 0, 'z+', .56, 1.25) if s > 0 else (B.box(.5, .5, .08, 0, .75, 0, .02, 'grey'), [B.cube(.4, .03, .04, 0, .58+.1*k, .05, 'dark') for k in range(4)])
        with B.at(T(s*.5, 18.85, 1.31)): B.box(.62, .66, .16, 0, 0, .03, .04, 'grey'); B.cube(.42, .4, .02, 0, 0, .12, 'black'); B.box(.72, .05, .32, 0, .38, .12, .015, 'grey')
        lines_on(B, S_([(.5, -3.0), (1.2, -3.0), (2.2, -2.2), (2.3, .3), (1.4, 1.2)], s), y1, h=.85, wires=2, every=.8)
        # the flanks' galleries: a leaf of grating outside each cheek, on knees
        grating(B, *sorted((s*2.48, s*3.05)), -1.6, .3, 17.95, .22, 'z', 'dark', .04); B.tube([(s*2.46, 17.95, -1.6), (s*3.05, 17.95, -1.6), (s*3.05, 17.95, .3), (s*2.46, 17.95, .3)], .03, 5, 'grey'); [B.rod((s*3.0, 17.93, q), (s*2.3, 17.5, q*.9), .03, 6, 'grey') for q in (-1.4, .1)]; lines_on(B, S_([(3.02, -1.58), (3.02, .28)], s), 17.97, h=.9, wires=2, every=.7)
    # the drum over it, the mattress of her air set on its face, the pan of her main director
    B.lathe([(1.3, y1-.02), (1.3, 20.6), (1.42, 20.75), (1.5, 20.78), (1.5, 20.9), (0, 20.9)], 0, 0, ZT+.1, 'y', 52, 'grey'); [pu(B, T(0, 20.15, ZT+.1) @ RY(a)) and (B.box(.36, .3, .06, 0, 0, 1.3, .02, 'grey'), B.cube(.24, .18, .02, 0, 0, 1.335, 'black'), B.pop()) for a in [2*pi*i/9 for i in range(9) if i]]
    [B.rod((s*x, v, .35), (s*x, v, 1.35), .05, 7, 'grey') for s in (1, -1) for x in (.8,) for v in (19.95, 20.85)]; [B.rod((s*.8, 19.7, .3), (s*1.7, 20.8, 1.35), .035, 6, 'grey') for s in (1, -1)]; radar21(B, 0, 19.75, 1.45, 4.0, 1.7)
    q = [(0, ZT-1.75), (1.3, ZT-1.5), (1.85, ZT-.4), (1.85, ZT+.9), (1.3, ZT+1.6), (0, ZT+1.75)]; o = rnd(q, 1); y = 20.92; deckp(B, o, y, .08, .5); screen(B, mirror(o), y-.06, y+.62, .7, closed=True); [knee(B, (x*.55, ZT+(q_-ZT)*.55), (x*.97, ZT+(q_-ZT)*.97), y-.08, .5, .04, False) for x, q_ in mirror([(1.3, ZT-1.4), (1.8, ZT+.2), (1.2, ZT+1.5)])]; main_director(B, 0, y+.02, ZT)
    # aft of it the pole of her direction-finding loop, stayed to the tower
    us.pole(B, (0, y1, -2.9), (0, 24.4, -3.2), table([(y1, .07), (24.4, .03)]), 10); [pu(B, T(0, 23.0, -3.12) @ RY(a)) and (B.tube([(.42*math.sin(t), .42*math.cos(t), 0) for t in [2*pi*i/24 for i in range(24)]], .028, 6, 'grey', closed=True), B.pop()) for a in (0, pi/2)]; [B.rod((s*1.0, y1, -2.4), (0, 21.6, -3.0), .022, 5, 'grey') for s in (1, -1)]
    for s in (1, -1): horn22(B, s*2.35, CB+2.65-.0, -2.4, s*2.6) if False else None


def after_gallery(out):
    """The landing abaft the trunk level with the compass bridge, its stairs, the horn of her surface set on a bracket either side of the drum."""
    B = P('After_Gallery'); B.crease = 32; out.append(B); y = CB; q = [(0, -5.4), (1.6, -5.4), (2.5, -4.7), (2.6, -3.3), (1.9, -2.7), (0, -2.7)]; o = rnd(q, 1); deckp(B, o, y, .09, .5); under(B, o, y, .5, -3.0, .9, .6, ()); [B.tube([(s*2.2, SD, -4.6), (s*2.2, y-.1, -4.6)], .07, 9, 'grey') for s in (1, -1)]
    lines_on(B, [(-2.55, -3.4), (-2.45, -4.65), (-1.55, -5.33), (1.55, -5.33), (2.45, -4.65), (2.55, -3.4)], y, every=.8); [big_glasses(B, s*2.0, y, -4.5, s*2.5, .12) for s in (1, -1)]
    for s in (1, -1): B.beam((s*1.3, 16.0, -2.1), (s*2.7, 16.0, -2.6), .16, .14, 'grey'); B.rod((s*1.35, 15.1, -2.0), (s*2.6, 15.95, -2.55), .05, 7, 'grey'); B.lathe([(.45, 16.05), (.45, 16.12), (0, 16.12)], s*2.75, 0, -2.6, 'y', 24, 'grey'); horn22(B, s*2.75, 16.12, -2.6, s*1.2)


def tower(out):
    for f in (foot, gun_deck, signal_deck, compass, lookouts, trunk, after_gallery): f(out)


KINDS, SEATS, SHEET, LAMPS, FIT = {}, [], {}, [], {}
VIEWS = {'all': ((-26, 24, 30), (0, 14.5, 1), 34), 'front': ((0, 17, 50), (0, 15, 0), 21), 'side': ((44, 16, 0), (0, 15, 0), 24), 'aft': ((22, 25, -24), (0, 15, -2), 34), 'close': ((13, 19, 20), (0, 15.5, 1), 38), 'top': ((9, 30, 13), (0, 19, 0), 36)}


def build():
    out = []; LAMPS.clear(); tower(out); return out, stand(out, SEATS, KINDS)
