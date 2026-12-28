"""Steel Currents: Naval Battles. KMS Admiral Scheer in the last winter of the war: her sister's six 28 cm,
eight 15 cm, six 10.5 cm, eight 3.7 cm and eight tubes, and the flak she was given since: four single 4 cm,
eight fourfold 2 cm and six single.

She is built on her sister (panzer.py: the same hull aft of her bow, houses and turrets) with what her refit of
1940 made of her drawn anew: the raked bow, the slender tubular mast with its five stages in place of the plated
tower, the raked cap on her funnel. Off the American navy's recognition drawing of her of September 1942 (ONI 204,
public domain, with its scale in feet) and photographs of her in Norway; the walls of her stages are worked out."""
import panzer as pz
from panzer import *
import panzer_lines as pl
import royalnavy as rn

L = pl.clipper(); K_ = pz.Decks(L, .018); MD, ME = K_.MD, K_.ME
pz.L, pz.K_, pz.MD, pz.ME, pz.SH = L, K_, MD, ME, L.sheer_at; pz.UP = lambda x, z: L.deck(x, z, True); bk.on = pz.on
pz.FU, pz.RAKE = 21.9, 1.35


def flak40(b, g):
    """The 4 cm Flak 28, the army's Bofors on a ship's pedestal."""
    r = rn.bof1(b, g); slate(b, g); return r


KINDS = pz.KINDS = {**km.KINDS, 'aa40': (flak40, 1)}
S2 = pz.S2 = [(3.35, 7.3, FL, .9), (4.05, 1.7, FL, pi/2), (1.7, -83.6, None, 2.8)]
S2Q = [(7.95, 32.9, .7), (6.95, 37.0, .55), (7.45, -27.6, 2.2), (7.2, -35.6, 2.35)]
S40 = [(3.3, -62.4, 2.6)]; ROOF40 = {'Flak40_Anton': (TT[0], 'Anton', 1), 'Flak40_Bruno': (TT[1], 'Bruno', -1)}
pz.BUSY = [(x, z, 2.25) for x, z, _ in S2Q]+[(x, z, 2.3) for x, z, _ in S40]
SEATS = pz.seats()
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S2Q): SEATS.append(('aa20q', f'Vierling_{s}{i+1}', sg*x, on(x, z)+.06, z, sg*a))
    for i, (x, z, a) in enumerate(S40): SEATS.append(('aa40', f'Flak40_{s}{i+1}', sg*x, on(x, z)+.05, z, sg*a))
for nm, ((z, y), _, q) in ROOF40.items(): SEATS.append(('aa40', nm, 0, y+3.42, z-q*3.1, 0 if q > 0 else pi))
pz.SEATS = SEATS
SHEET = {**pz.SHEET, 'on': {n: t for n, (_, t, _) in ROOF40.items()}, 'aa': pz.SHEET['aa'][:2]+[
    ('aa40', '4 cm Flak 28', 40, .5, 3500, 'bofors', (-.1, 1.571), ['Four single 4 cm: one on the roof of each turret, which carries it round, and a pair on her quarterdeck.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .1, 2000, 'aa20q', (-.17, 1.571), ['Eight fourfold 2 cm along her upper deck, four abreast her bridge and four abreast her after house.']),
    ('aa20', '2 cm C/38', 20, .12, 1900, 'aa1', (-.192, 1.571), ['Six single 2 cm: four on her funnel\'s platform, two on her quarterdeck.'])]}
VIEWS = {**pz.VIEWS, 'towr': ((13, 22, 54), (0, 19, 22), 34), 'towr3': ((22, 30, 34), (0, 23, 22), 36)}
RF2 = 26.9
# her stages: (height, height of the screen, its outline from her bow round to her stern, how far down its foot tapers)
Z0 = 22.4
ST = {'nav': (D3, 1.35, [(1.7, 26.5), (3.5, 25.7), (5.0, 24.2), (5.6, 23.0), (5.6, 20.4), (5.0, 19.2), (3.2, 18.4)], .0),
      'flag': (15.75, 1.4, [(1.7, 25.3), (3.3, 24.9), (4.35, 24.0), (4.75, 23.0), (4.75, 21.6), (4.3, 20.7), (3.2, 20.1), (1.6, 19.9)], .0),
      'lamp': (18.75, 1.5, [(1.0, 26.7), (1.9, 26.35), (2.5, 25.5), (2.7, 24.4), (2.7, 22.2), (2.3, 21.3), (1.3, 20.8)], 1.5),
      'top': (22.1, 1.6, [(1.0, 24.95), (1.85, 24.6), (2.4, 23.9), (2.6, 23.0), (2.6, 21.8), (2.3, 20.9), (1.7, 20.35), (.9, 20.1)], .95)}


def stage_(B, key, screen=True):
    y, h, o, dn = ST[key]; m = mirror(o); deck_plate(B, m, y, .1)
    if screen:                                                                # a horseshoe of plate, open aft of her mast but for a rail
        q = [(x, z) for x, z in o if z > 20.6]; f = q[::-1]+[(-x, z) for x, z in q]; shield(B, f, y-.12, y+h, every=.95); windscreen(B, [p_ for p_ in f if p_[1] > 23.5], y+h, .15, .28); lines_on(B, [q[-1]]+[p_ for p_ in o if p_[1] <= 20.6]+[(-x, z) for x, z in o[::-1] if z <= 20.6]+[(-q[-1][0], q[-1][1])], y, h=.98, every=.9)
    if dn: r = lambda k, v: [(x*k, v, Z0+(z-Z0)*k) for x, z in m]; B.loft([r(.5, y-dn), r(.78, y-dn*.42), r(.985, y-.1)], 'grey', caps=False); B.tube(r(.99, y-.1), .035, 5, 'grey', closed=True)
    return y, h, o


def tower_s(out):
    B = P('Tower'); out.append(B); B.crease = 24; rng = random.Random(44)
    # the block at her foot, flat plated, up to the flag deck
    f0 = [(1.35, 25.7), (2.5, 24.7), (2.75, 23.4), (2.75, 20.4), (2.2, 18.9)]; f1 = [(1.2, 25.3), (2.2, 24.4), (2.4, 23.2), (2.4, 20.6), (1.9, 19.2)]; r = lambda t, v, k=0.0: [(lerp(a, c, t)+k*(1 if a > 0 else -1), v, lerp(b, d, t)) for (a, b), (c, d) in zip(mirror(f0), mirror(f1))]
    B.loft([r(0, D1-.02), r(1, 15.7)], 'grey', caps=False); B.tube(r(0, D1+.05, .01), .045, 5, 'dark', closed=True); footband(B, mirror(f0), D1); at_ = lambda y: [(lerp(a, c, (y-D1)/(15.7-D1)), lerp(b, d, (y-D1)/(15.7-D1))) for (a, b), (c, d) in zip(f0, f1)]
    for v in (10.4, 11.9, 14.4): B.tube(r((v-D1)/(15.7-D1), v, .006), .02, 4, 'grey', closed=True)
    deck_plate(B, mirror(f1), 15.72, .06); aft = [(x, z) for x, z in at_(9.8)][::-1]; fit(B, aft, D1, 10.9, [(1, .25, 's'), (1, .6, 'd'), (2, .5, 's'), (3, .5, 'g')]); fit(B, at_(12)[::-1], D2-.1, D3-.1, [(1, .3, 'g'), (1, .7, 's'), (2, .5, 's'), (3, .5, 's')])
    B.push(T(0, D1+.14, at_(9.4)[-1][1]-.02) @ RY(pi)); B.door(0, 0, 0, 'z+', .7, 1.62); B.pop(); [B.tube([(q*e, D1+.1, at_(D1+.1)[-1][1]-.08), (q*e, 15.5, at_(15.5)[-1][1]-.08)], w, 7, 'grey') for q in (-1, 1) for e, w in ((1.2, .07), (1.45, .045), (.75, .05))]
    # ---- the navigating bridge: a wheelhouse with windows round its front, open wings out to either side
    y, h, o = stage_(B, 'nav', False); lo = 14.42; hi = 14.98; hs = [(1.55, 26.35), (3.0, 25.7), (3.55, 24.9), (3.55, 22.6)]
    f = hs[::-1]+[(-x, z) for x, z in hs]; B.wall(f, y-.02, lo, .05); B.wall(f, hi, 15.5, .05); deck_plate(B, mirror([(1.7, 26.6), (3.15, 25.9), (3.78, 24.95), (3.78, 22.4)]), 15.56, .08); plated(B, f, y, lo-.05, .9)
    for (a, b), n in zip(zip(f, f[1:]), (3, 2, 2, 5, 2, 2, 3)):
        wd = math.dist(a, b)/n; w = math.atan2(b[1]-a[1], -(b[0]-a[0])); mx, mz = (a[0]+b[0])/2, (a[1]+b[1])/2-22.5; w = w if mx*math.sin(w)+mz*math.cos(w) > 0 else w+pi
        for i in range(n):
            x, z = lerp(a[0], b[0], (i+.5)/n), lerp(a[1], b[1], (i+.5)/n)
            with B.at(T(x, (lo+hi)/2, z) @ RY(w)): B.cube(wd+.02, hi-lo+.02, .015, 0, 0, 0, 'glass'); B.tube([(-wd/2+.06, lo-.02-(lo+hi)/2, .03), (wd/2-.06, lo-.02-(lo+hi)/2, .03), (wd/2-.06, (hi-lo)/2+.02, .03), (-wd/2+.06, (hi-lo)/2+.02, .03)], .03, 5, 'grey', closed=True); B.rod((0, .26, .04), (.1, -.12, .04), .01, 4, 'dark')
            X, Z = lerp(a[0], b[0], i/n), lerp(a[1], b[1], i/n); B.beam((X, lo-.05, Z), (X, hi+.05, Z), .1, .08, 'grey')
    for sg in (1, -1):
        W = lambda q: side(q, sg); sc = [(3.6, 25.55), (4.35, 24.95), (5.0, 24.2), (5.42, 23.55), (5.58, 22.9), (5.58, 20.5), (5.4, 19.85), (5.0, 19.3), (3.2, 18.5)]; shield(B, W(sc), y-.3, y+h, every=.95); windscreen(B, W(sc[:6]), y+h, .15, .28); B.tube([(x, y-.3, z) for x, z in W(sc)], .035, 5, 'grey'); B.wall([(sg*3.55, 22.6), (sg*2.5, 22.4)], y, 15.5, .05); B.push(T(sg*3.05, y+.1, 22.5) @ RY(pi)); B.door(0, 0, .02, 'z+', .62, 1.6); B.pop()
        for z in (24.4, 22.9, 21.3, 19.8): bracket(B, (sg*2.6, z), (sg*5.4, z), y-.1, 1.45, .06)
        for z in (25.2,): bracket(B, (sg*1.4, z), (sg*3.0, z+.6), y-.1, 1.1, .06)
        target_post(B, sg*4.8, y, 22.6, sg*1.2); target_post(B, sg*4.8, y, 20.2, sg*1.9); lookout(B, sg*4.2, y, 19.4, sg*2.3); voicepipes(B, sg*5.25, y, 21.4, sg*-pi/2, 3); pelorus(B, sg*4.6, y, 23.8); duckboard(B, sg*4.6, y, 21.4, 1.0, 2.2); phone(B, sg*5.5, y+.62, 22.1, sg*-pi/2); stand_box(B, sg*3.9, y, 24.6, pi-sg*.6, 1); B.push(T(sg*5.64, y+.75, 22.4) @ RY(sg*pi/2)); B.box(.6, .42, .26, 0, 0, .1, .03, 'dark'); B.cube(.3, .26, .02, 0, 0, .24, 'glass'); B.pop()
        B.stairs((sg*3.6, D1, 14.9), (sg*3.6, 11.3, 16.7), .62) if False else None; B.rungs(sg*2.72, D1+.3, D3-.2, 21.0, X_(sg), .4, .33, .12); B.rungs(sg*2.5, D3+.2, 15.6, 20.9, X_(sg), .4, .33, .1)
    # ---- the mast itself: a wide tube, a lift's trunk up its after side
    R = lambda v: lerp(1.5, 1.2, (v-15.7)/(RF2-15.7)); B.lathe([(1.5, 15.6), (1.2, RF2-1.9)], 0, 0, Z0, 'y', 48, 'grey'); [B.tube([((R(v)+.006)*math.cos(t), v, Z0+(R(v)+.006)*math.sin(t)) for t in [2*pi*k/44 for k in range(44)]], .02, 4, 'grey', closed=True) for v in (17.4, 18.3, 20.5, 21.6)]
    B.loft([[(x, v, z) for x, z in ((-.62, Z0-R(v)-.55), (.62, Z0-R(v)-.55), (.62, Z0-R(v)+.35), (-.62, Z0-R(v)+.35))] for v in (15.8, 21.4)], 'grey'); [B.tube([(-.63, v, Z0-R(v)-.56), (.63, v, Z0-R(v)-.56)], .018, 4, 'grey') for v in (16.6, 17.6, 18.6, 19.6, 20.6)]
    for a, v0, v1 in ((1.2, 17.3, 18.6), (-1.2, 17.3, 18.6), (1.2, 20.4, 22.0), (-1.2, 20.4, 22.0)): B.push(T(0, 0, Z0) @ RY(a)); B.rungs(0, v0, v1, R(v0)-.02, 'z+', .4, .33, .13); B.pop()
    for a in (2.3, 2.55, -2.3, -2.55): B.tube([(math.sin(a)*(R(v)+.08), v, Z0+math.cos(a)*(R(v)+.08)) for v in (15.8, 18.6, 21.9)], .05, 7, 'grey')
    # ---- the flag deck, the lamp's deck and the fore top on it
    y, h, o = stage_(B, 'flag')
    for sg in (1, -1):
        [bracket(B, (sg*2.2, z), (sg*4.5, z), y-.1, 1.0, .06) for z in (23.4, 21.6)]; target_post(B, sg*3.9, y, 23.2, sg*1.0); target_post(B, sg*3.7, y, 21.0, sg*1.9); voicepipes(B, sg*2.4, y, 24.6, pi-sg*.3, 2); stand_box(B, sg*4.4, y, 22.2, sg*-pi/2, 0); signal12(B, sg*2.6, y, 20.5, sg*2.5, 1.25); lookout(B, sg*1.1, y, 24.6, sg*.3); duckboard(B, sg*3.3, y, 22.3, .8, 1.9)
        B.push(T(sg*4.8, y+.8, 22.3) @ RY(sg*pi/2)); B.box(1.0, .42, .3, 0, 0, .1, .03, 'dark'); B.cube(.28, .24, .02, sg*.24, 0, .26, 'glass'); B.pop()
    B.push(T(0, y+.1, Z0+R(y))); B.door(0, 0, -.02, 'z+', .62, 1.55); B.pop()
    y, h, o = stage_(B, 'lamp'); B.lathe([(.62, 0), (.62, .1), (.44, .2), (.4, .85), (.6, .95), (.6, 1.05), (0, 1.05)], 0, y, 25.2, 'y', 32, 'grey'); LAMPS.append((0, y+1.07, 25.2, 0))
    for sg in (1, -1):
        for v, zz in ((y, 23.0), (y, 21.4)): pass
        target_post(B, sg*2.15, y, 23.7, sg*1.2); phone(B, sg*2.65, y+.7, 22.9, sg*-pi/2); ready_box(B, sg*1.9, y, 21.3, .6, .55, .34, sg*2.2); speaker(B, sg*2.5, y+1.2, 25.0, sg*.8)
        [B.beam((sg*1.0, y-1.25, Z0+e*.5), (sg*2.4, y-.2, Z0+e*1.2), .08, .12, 'grey') for e in (-1, 1)]
    # the fore top: a closed house with a row of windows round its front
    y, h, o = stage_(B, 'top', False); m = mirror(o); q = [(x*.93, Z0+(z-Z0)*.93) for x, z in m]; B.prism(q, y, y+2.05, 'grey', bottom=False, top=False); deck_plate(B, [(x*.99, Z0+(z-Z0)*.99) for x, z in m], y+2.12, .09); plated(B, q+q[:1], y, y+.95, .8); footband(B, q, y, .16)
    oo = [(x*.93, Z0+(z-Z0)*.93) for x, z in o]
    for i, n in ((0, 1), (1, 1), (2, 1), (3, 1)):
        a, b = oo[i], oo[i+1]
        for k in range(n):
            x, z, w = wallspot(a, b, (k+.5)/n)
            for sg in (1, -1):
                with B.at(T(sg*x, y+1.35, z) @ RY(sg*w)): window(B, min(.7, math.dist(a, b)/n-.16), .42, flap=False)
    for x in (-.46, .46):
        with B.at(T(x, y+1.35, oo[0][1])): window(B, .7, .42, flap=False)
    [scuttle_lid(B, *(lambda s_: (sg*s_[0], y+1.3, s_[1], sg*s_[2]))(wallspot(oo[5], oo[6], .5)), .18) for sg in (1, -1)]; lines_on(B, [(x*.97, Z0+(z-Z0)*.97) for x, z in m[2:-2]], y, h=.9, wires=2, every=1.0) if False else None
    # the gallery that runs out aft from her fore top, closing to its after end, for the look-outs over her beam and quarters
    g = [(1.85, 21.3), (3.7, 20.6), (3.9, 19.7), (1.6, 16.6), (0, 16.4)]; gm = mirror(g); gi = [(1.3, 20.4), (2.75, 19.7), (1.0, 17.5), (0, 17.45)]; Yg = y+.95; o_, n_ = g+[(-a, b) for a, b in g[:-1][::-1]], gi+[(-a, b) for a, b in gi[:-1][::-1]]
    def strip(a, b, k, v): return [(a[i][0]*(1-k)+b[min(i, len(b)-1)][0]*k, v, a[i][1]*(1-k)+b[min(i, len(b)-1)][1]*k) for i in range(len(a))]
    P_ = [(1.75, 21.2), (3.7, 20.6), (3.9, 19.7), (1.6, 16.6), (0, 16.4)]; Q_ = [(1.5, 20.6), (2.55, 20.3), (2.75, 19.6), (.95, 17.55), (0, 17.45)]; po, qo = P_+[(-a, b) for a, b in P_[:-1][::-1]], Q_+[(-a, b) for a, b in Q_[:-1][::-1]]; n = len(po)
    for v, mt, fl in ((Yg, 'deck', 0), (Yg-.1, 'grey', 1)): V = [(a, v, b) for a, b in po]+[(a, v, b) for a, b in qo]; F_ = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; B.add(V, [f_[::-1] for f_ in F_] if fl else F_, mt); B.add(V, F_ if fl else [f_[::-1] for f_ in F_], mt)
    shield(B, po[1:-1], Yg-.12, Yg+1.15, every=.95); shield(B, [(a, b) for a, b in qo], Yg-.1, Yg+.95, every=1.1); B.tube([(a, Yg-.12, b) for a, b in po], .035, 5, 'grey')
    for sg in (1, -1):
        for a, b in (((.8, 21.0), (3.6, 20.2)), ((.5, 20.9), (1.9, 17.4))): B.tube([(sg*a[0], Yg-1.9, a[1]), (sg*b[0], Yg-.12, b[1])], .075, 8, 'grey')
        target_post(B, sg*3.2, Yg, 19.9, sg*1.7); target_post(B, sg*1.5, Yg, 17.4, sg*2.7)
    # the drum over it with her second radar's cabin either side, the 10 m hood, her radar's mattress before it and one behind
    v = y+2.16; B.lathe([(1.95, v), (1.95, v+1.35), (1.7, v+1.6), (1.45, v+1.7), (1.45, RF2), (0, RF2)], 0, 0, Z0, 'y', 48, 'grey'); [B.tube([(1.956*math.cos(t), u, Z0+1.956*math.sin(t)) for t in [2*pi*k/44 for k in range(44)]], .02, 4, 'grey', closed=True) for u in (v+.12, v+1.3)]
    for a in (0, .55, -.55, 1.1, -1.1):
        B.push(T(0, v+.85, Z0) @ RY(a) @ T(0, 0, 1.95)); B.box(.5, .26, .1, 0, 0, .0, .02, 'grey'); B.cube(.38, .13, .02, 0, 0, .06, 'black'); B.pop()
    hood_(B, 0, RF2, Z0, 5.0, 1.2, 2.1); yy = RF2+1.15; mattress(B, 0, yy+.2, Z0+1.72, 4.0, 2.0); [B.beam((q*1.0, yy+u, Z0+.6), (q*1.0, yy+u, Z0+1.7), .08, .1, 'grey') for q in (-1, 1) for u in (-.4, .8)]; mattress(B, 0, yy+.15, Z0-1.6, 2.2, 1.2, pi); [B.beam((q*.6, yy+.1, Z0-.9), (q*.6, yy+.1, Z0-1.55), .07, .09, 'grey') for q in (-1, 1)]
    t = RF2+2.25; B.lathe([(.5, 0), (.5, .08), (.2, .14), (.12, .3), (.1, 1.3), (.32, 1.35), (.32, 1.4), (.05, 1.42), (.05, 2.5), (0, 2.55)], 0, t, Z0, 'y', 18, 'grey'); [B.tube([(.34*math.cos(a), t+1.4, Z0+.34*math.sin(a)), (.5*math.cos(a), t+1.75, Z0+.5*math.sin(a))], .025, 5, 'grey') for a in [2*pi*k/6 for k in range(6)]]; B.ring(.5, .02, 0, t+1.76, Z0, 'y', 24, 4, 'grey')
    # her signal yards out of the fore top, the halyards' lead down to the lockers
    for sg in (1, -1):
        for u, z, x0, x1 in ((22.0, 21.0, 2.4, 6.2), (25.4, 22.4, 1.9, 4.6)): B.tube([(sg*x0, u, z), (sg*lerp(x0, x1, .5), u+.02, z), (sg*x1, u+.06, z)], .065, 8, 'grey'); B.rod((sg*lerp(x0, x1, .72), u, z), (sg*(x0-.7), u-1.0, z), .035, 6, 'grey'); [B.box(.05, .12, .05, sg*lerp(x0, x1, k), u-.12, z, .01, 'dark') for k in (.3, .45, .6, .75, .95)]; B.lathe([(.07, 0), (.07, .05), (.055, .06), (.055, .22), (.07, .23), (0, .29)], sg*(x1-.08), u+.09, z, 'y', 9, 'glass')
    # the low house abaft her foot, its signal deck and flag lockers
    S_ = 11.3; o = mirror([(1.9, 12.2), (3.5, 12.9), (3.9, 14.0), (3.9, 17.0), (3.2, 18.4)]); deck_plate(B, o, S_, .09); h_ = mirror([(1.6, 12.9), (2.2, 13.5), (2.2, 18.8)]); B.prism(h_, D1-.01, S_-.05, 'grey', bottom=False, top=False); footband(B, h_, D1); knees(B, [(2.2, 18.2), (2.2, 13.8)], S_-.08, 1.5, 1.3, .7); fit(B, [(2.2, 18.6), (2.2, 13.5)], D1, S_-.1, [(0, .2, 's'), (0, .5, 'd'), (0, .82, 's')]); q = [(1.95, 12.25), (3.45, 12.95), (3.85, 14.0), (3.85, 16.9)]; lines_on(B, q[::-1]+[(-a, b) for a, b in q], S_, every=1.2)
    for q in (-1, 1): flagbag(B, q*2.8, S_, 14.8, 1.6); signal12(B, q*3.3, S_, 16.6, q*pi/2, 1.25); B.locker(q*1.2, S_, 13.2, .9, .7, .42, 0, 'grey'); B.stairs((q*3.0, D1, 11.2), (q*3.0, S_, 13.1), .62)


def cranes_s(out):
    """Her sister's pair abreast the funnel, and the lighter pair at the corners of her mast's foot."""
    pz.cranes_(out)
    for sg, nm in ((1, 'Crane_FP'), (-1, 'Crane_FS')): C = P(nm); out.append(C); C.push(T(sg*4.75, 0, 18.3) @ RY(pi+sg*.05)); crane(C, 0, D1+.02, 0, 9.4, 4.6, -sg); C.pop()


def flakdeck(out):
    """The rounds of splinter plate her later flak stands in, on her upper deck and her quarterdeck, ready boxes inside each."""
    A = P('Flak_Stands'); out.append(A)
    for sg in (1, -1):
        for x, z, a in S2Q+S40:
            y = on(x, z); R = 1.75; A.lathe([(.98, -.04), (.98, .06), (0, .06)], sg*x, y, z, 'y', 36, 'grey'); ang_ = [sg*lerp(-1.0, 4.0, k/22) for k in range(23)]; q = [(sg*x+R*math.sin(t), z+R*math.cos(t)) for t in ang_]; q = [(X, Z) for X, Z in q]; shield(A, q, y-.06, y+1.0, every=1.0)
            for t in (.5, 1.2, 2.0): A.push(T(sg*x+(R-.22)*math.sin(sg*t), y, z+(R-.22)*math.cos(sg*t)) @ RY(sg*t+pi)); A.box(.5, .42, .24, 0, .28, 0, .02, 'grey'); A.cube(.44, .03, .02, 0, .4, .125, 'dark'); A.pop()


def rigging_s(out):
    w = P('Rigging'); out.append(w); za = -1.25
    for q in (-1, 1):
        for a, b in ((6.0, 5.2), (4.0, 3.6)): span(w, (q*a, 22.1, 21.0), (q*b, 25.75, za), .6)
        span(w, (q*4.4, 25.5, 22.4), (q*1.6, 31.75, za), .5); span(w, (q*1.6, 31.7, za), (q*.8, 24.2, -21.4), .5); w.rod((q*.2, 25.2, za), (q*5.2, D1+.05, -9.4), .018, 4, 'rail'); w.rod((q*.12, 30.6, za), (q*4.6, FL+.05, -.6), .015, 4, 'rail')
        for t in (.45, .6, .75, .9): w.rod((q*6.2*t, 21.95, 21.0), (q*(2.4+1.4*(t-.45)), 12.2, 14.4+t), .008, 3, 'rail')
        for t in (.5, .75, .95): w.rod((q*5.6*t, 25.6, za), (q*(3.3+1.2*(t-.5)), FL+1.0, -1.6), .008, 3, 'rail')
    span(w, (0, RF2+4.4, Z0), (0, 33.2, za), .4); span(w, (0, RF2+4.4, Z0), (0, on(0, 88)+4.6, 90.5), 1.2); span(w, (0, 24.4, -21.4), (0, 33.2, za), .4); span(w, (0, 24.4, -21.4), (0, on(0, -91)+5.4, -93.2), 1.0)


pz.PARTS = [{'tower_': tower_s, 'cranes_': cranes_s, 'rigging': rigging_s}.get(f.__name__, f) for f in pz.PARTS]+[flakdeck]
