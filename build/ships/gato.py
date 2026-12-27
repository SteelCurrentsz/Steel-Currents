"""Steel Currents: Naval Battles. USS Gato (SS-212), the name boat of the fleet submarines the United States went to
war with, as she was in 1944: her fairwater cut down to an open bridge between two gun platforms, the plating
stripped from round her periscopes so that their ribs stand bare ("the covered wagon", her crews said), her
lookouts' platforms among them, the short wet 5-inch on her casing abaft it all and an Oerlikon at either end.

Her hull and her casing are off the Navy's booklet of plans of the class that followed hers with the same lines (see
balao.py, which draws them); her bridge is off photographs of her and her sisters at Mare Island and Pearl Harbor.
Positions are frames, feet of half-breadth and feet over her base line."""
import importlib.util, os, sys
import usn_fine as uf

_s = importlib.util.spec_from_file_location('gato_class', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'balao.py')); C_ = importlib.util.module_from_spec(_s); _s.loader.exec_module(C_)
globals().update({k: v for k, v in vars(C_).items() if not k.startswith('__')})

C_.GF = GF = 73.5                                                                     # her deck gun, abaft her fairwater
KINDS = {'s25w': (C_.wet5, 1), 'oer1': (lambda b, g: uf.oerlikonf(b, g, False), 1)}
SEATS = [('s25w', 'Deck_Gun', 0, dk(GF)+.05, Z(GF), pi), ('oer1', 'Oerlikon_Forward', 0, BD+.06, Z(OF), 0), ('oer1', 'Oerlikon_After', 0, BD+.06, Z(OA), pi)]
SHEET = {'sec': ['s25w'], 'aa': [('oer1', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), [])]}
FIT = dict(seed=212, dense=1.0, bridges=())
LAMP = (0.0, y(36.6), Z(51.2))


def limber(f):
    """Her flooding holes: one long row of half-moons under her deck, a short second row at her bow, as her builders at Groton cut them."""
    if not 24 <= f < 104 or f in (62, 63, 86, 96): return []
    return [(2, 1.3, .5)]+([(0, 1.3, .5)] if f < 40 and f % 2 == 0 else [])


C_.limber = limber
BT = y(35.0)                                                                          # the head of her bridge's plating
RIB = [Z(f) for f in (52.25, 52.85, 53.45, 54.05, 54.65, 55.2)]                               # her ribs


def hoop(z, off=0.0, n=9):
    """One of her ribs: up from her bridge's side, in to the shelf her lookouts stand on, over in a flat arch between her periscopes' tubes."""
    t = (RIB[0]-z)/(RIB[0]-RIB[-1]); w0, w1, h = 1.19-off, lerp(.98, .8, t)-off, y(42.0)-.55*t-off; r = .34; q = [(w0, CT-.05), (lerp(w0, w1, .55), lerp(CT, h, .6)), (w1, h-r)]+[(w1-r+r*math.cos(a), h-r+r*math.sin(a)) for a in [pi/2*k/n for k in range(1, n+1)]]; return q+[(-x, v) for x, v in reversed(q)]


def ribs(p):
    for i, z in enumerate(RIB):
        a = hoop(z); p.tube([(x, v, z) for x, v in a], 1, mat='grey', sq=(.085, .035)); p.tube([(x, v, z) for x, v in hoop(z, .05)], 1, mat='grey', sq=(.012, .11))      # a tee bar bent round
        for sg in (1, -1): p.lathe([(.07, 0), (.07, .02), (0, .02)], sg*1.19, CT-.02, z, 'y', 10, 'grey')
    for k in (1, 2, 5, 10):                                                              # stringers through them, the ridge
        for sg in (1, -1): q = [(sg*hoop(z)[k][0], hoop(z)[k][1], z) for z in (RIB[0]+.05, *RIB[1:-1], RIB[-1]-.05)]; p.tube(q, .022, 6, 'grey')
    # what was left of her plating: a skirt at their foot, a hood over the fore pair
    for sg in (1, -1):
        r = lambda z, s, o=.03: (lerp(hoop(z)[0][0], hoop(z)[1][0], s)+o, lerp(hoop(z)[0][1], hoop(z)[1][1], s)); zz = [lerp(RIB[0], RIB[3], i/6) for i in range(7)]
        V = [(sg*r(z, s, o)[0], r(z, s, o)[1], z) for o in (.045, .02) for z in zz for s in (0, .22, .45)]; n = 21; F_ = []
        for i in range(6):
            for j in range(2): a = i*3+j; F_ += [(a, a+1, a+4, a+3), (n+a, n+a+3, n+a+4, n+a+1)]
        edge = [0, 1, 2]+[3*i+2 for i in range(1, 7)]+[19, 18]+[3*i for i in range(5, 0, -1)]; F_ += [(a, b, n+b, n+a) for a, b in zip(edge, edge[1:]+edge[:1])]; p.add(V, F_ if sg > 0 else [f[::-1] for f in F_], 'grey'); p.tube([(sg*r(z, .45, .033)[0], r(z, .45)[1], z) for z in zz], .02, 6, 'grey')
        for z in RIB[:4]: [p.bolt(sg*(r(z, s)[0]+.012), r(z, s)[1], z, .016, .012, 'x' if sg > 0 else '-x', 'grey', 6) for s in (.08, .2, .32, .42)]
    c = [hoop(z, -.02) for z in (RIB[0]+.12, RIB[1])]; m = [(6, 14)]
    for a, b in m: V = [(x, v, z) for q, z in zip(c, (RIB[0]+.12, RIB[1]-.05)) for x, v in q[a-3:b+3]]; k = b+3-(a-3); p.add(V+[(x*.985, v-.03, z) for x, v, z in V], [(i, i+1, k+i+1, k+i) for i in range(k-1)]+[(2*k+i, 3*k+i, 3*k+i+1, 2*k+i+1) for i in range(k-1)]+[(i, 2*k+i, 2*k+i+1, i+1) for i in range(k-1)]+[(k+i, k+i+1, 3*k+i+1, 3*k+i) for i in range(k-1)], 'grey')


def shears(out):
    S = P('Shears'); out.append(S); zf, za = Z(52.75), Z(53.9); top = y(46.2); r = table([(BD, .4), (y(38), .34), (y(42), .25), (y(46.2), .165)]); ribs(S)
    for z, hi in ((zf, top), (za, top-.35)):
        n = 14; S.lathe([(r(lerp(BD, hi, i/n)), lerp(BD, hi-.1, i/n)) for i in range(n+1)]+[(.195, hi-.1), (.2, hi-.02), (.185, hi), (.12, hi), (.115, hi-.06), (0, hi-.06)], 0, 0, z, 'y', 36, 'grey')
        for h in (36.4, 38.4, 40.4, 42.6, 44.4): S.lathe([(r(y(h))-.01, -.04), (r(y(h))+.016, -.03), (r(y(h))+.016, .03), (r(y(h))-.01, .04)], 0, y(h), z, 'y', 36, 'grey')
        S.lathe([(.46, 0), (.46, .03), (.38, .1)], 0, CT+.02, z, 'y', 32, 'grey'); S.bolts(14, .425, 0, CT+.05, z, r=.013)
    for h, w in ((37.6, .3), (41.0, .27), (43.8, .22)): S.cube(2*w, .035, zf-za, 0, y(h), (zf+za)/2, 'grey'); [S.cube(.03, .1, zf-za, q*w, y(h), (zf+za)/2, 'grey') for q in (-1, 1)]
    for k in range(10): v = CT+.25+.3*k; c = za-(r(v)-.01); S.tube([(-.13, v, c+.02), (-.13, v, c-.11), (.13, v, c-.11), (.13, v, c+.02)], .012, 5, 'grey')
    # her lookouts' shelf through her ribs: gratings either side, a hoop to lean on, a chain across
    v = y(37.8); z0, z1 = RIB[0]-.1, RIB[4]
    for sg in (1, -1):
        o = [(sg*.4, z1), (sg*1.36, z1+.1), (sg*1.5, z1+.45), (sg*1.5, z0-.45), (sg*1.36, z0-.08), (sg*.4, z0)]; S.prism(o, v-.035, v-.005, 'dark'); slats(S, o, v, (), .055, .085, 'grey'); S.tube([(x, v-.02, z) for x, z in o], .028, 6, 'grey', closed=True)
        for z in RIB[:5]: S.beam((sg*1.45, v-.05, z), (sg*1.08, v-.62, z), .045, .02, 'grey'); S.beam((sg*.45, v-.05, z), (sg*1.46, v-.05, z), .05, .03, 'grey')
        q = [(sg*1.02, z1+.02), (sg*1.38, z1+.1), (sg*1.52, z1+.45), (sg*1.52, z0-.45), (sg*1.38, z0-.08), (sg*1.02, z0)]
        for h, rr in ((.52, .016), (1.0, .022)): S.tube([(x*(1+.03*h), v+h, z) for x, z in q], rr, 7, 'grey')
        [S.tube([(x, v, z), (x*1.03, v+1.0, z)], .02, 6, 'grey') for x, z in q[1:5]+[(sg*1.52, (z0+z1)/2)]]
        S.tube([(sg*.3, CT+.1, za-.22), (sg*.24, y(40), za-.18), (sg*.15, top-.4, za-.1)], .02, 6, 'dark'); S.tube([(sg*.36, CT+.1, zf-.1), (sg*.28, y(40), zf-.08), (sg*.17, top-.3, zf-.05)], .016, 6, 'dark'); tbt(S, sg*1.2, v, (z0+z1)/2, sg*pi/2, .95)
    # the surface search set's mast, before her periscopes, and its dish
    zs = Z(51.95); S.tube([(0, BD+.1, zs), (0, y(44.6), zs)], .085, 16, 'grey')
    for h in (36.2, 39.4, 42.6): S.box(.26, .1, .24, 0, y(h), zs, .02, 'grey'); S.box(.12, .09, abs(zs-zf)-.2, 0, y(h), (zs+zf)/2+.03, .012, 'grey')
    with S.at(T(0, y(44.6), zs) @ RY(.5)):
        S.lathe([(.13, 0), (.14, .05), (.12, .16), (0, .17)], ax='y', seg=20, mat='grey'); S.box(.16, .3, .16, 0, .28, -.02, .02, 'grey'); W_, H_ = 13, 7; g = lambda i, j: (lerp(-1, 1, i/W_), lerp(-1, 1, j/H_)); V = []
        for t in (0, -.018): V += [(.42*a*(1-.1*b*b), .42+.24*b*(1-.12*a*a), .24*a*a+.1*b*b-.08+t) for j in range(H_+1) for i in range(W_+1) for a, b in (g(i, j),)]
        w = W_+1; N = w*(H_+1); Q = [(j*w+i, j*w+i+1, (j+1)*w+i+1, (j+1)*w+i) for j in range(H_) for i in range(W_)]; S.add(V, Q+[tuple(N+k for k in reversed(q)) for q in Q], 'grey'); rim = [i for i in range(w)]+[j*w+W_ for j in range(1, H_+1)]+[H_*w+i for i in range(W_-1, -1, -1)]+[j*w for j in range(H_-1, 0, -1)]; S.tube([V[i] for i in rim], .014, 5, 'grey', closed=True); S.tube([(0, .2, 0), (0, .26, .28), (0, .4, .3)], .02, 7, 'dark'); S.box(.09, .06, .06, 0, .42, .28, .01, 'dark')
    # her loop, on the after tube; the stand of her signal lamp on her bridge's roof
    S.ring(.2, .026, 0, y(43.0), za-.62, 'x', 28, 8, 'dark'); S.box(.09, .16, .09, 0, y(43.0)-.27, za-.62, .012, 'grey'); S.beam((0, y(43.0)-.33, za-.62), (0, y(41.4), za-.2), .05, .05, 'grey')
    x, v_, z = LAMP; S.lathe([(.14, -.05), (.14, 0), (0, 0)], x, v_, z, 'y', 18, 'grey'); S.rod((x, CT-.3, z), (x, v_-.04, z), .04, 8, 'grey')
    # her air search mast abaft her ribs, its steps, its aerial; the gaff
    zd = Z(57.6); rr = table([(BD, .22), (y(37), .17), (y(46), .1)]); n = 10; S.lathe([(rr(lerp(BD, y(46), i/n)), lerp(BD, y(46), i/n)) for i in range(n+1)]+[(.13, y(46)), (.13, y(46.3)), (.07, y(46.5)), (.06, y(51.6)), (0, y(51.7))], 0, 0, zd, 'y', 26, 'grey'); S.lathe([(.32, 0), (.32, .03), (.25, .08)], 0, BD+.02, zd, 'y', 28, 'grey'); S.bolts(12, .285, 0, BD+.05, zd, r=.012)
    for k in range(15): v = BD+.5+.3*k; c = zd-rr(v)+.01; S.tube([(-.12, v, c), (-.12, v, c-.1), (.12, v, c-.1), (.12, v, c)], .011, 5, 'grey')
    for q in (-1, 1): S.tube([(0, y(51.6), zd), (q*.62, y(51.6), zd)], .022, 7, 'grey'); S.tube([(0, y(51.6), zd-.12), (q*.62, y(51.6), zd-.12)], .016, 6, 'grey'); S.lathe([(0, -.04), (.035, 0), (0, .04)], q*.62, y(51.6), zd, 'x', 10, 'dark'); S.beam((q*.02, y(39.4), zd), (q*.1, y(39.4), RIB[-1]), .04, .06, 'grey')
    g0, g1 = Vector((0, y(42.4), zd-.12)), Vector((0, y(46.6), zd-1.2)); S.tube([g0, g1], .028, 8, 'grey'); S.lathe([(0, -.04), (.045, 0), (0, .05)], *g1, 'y', 12, 'grey'); S.rod(tuple(g1), (0, BD+.9, zd-.9), .007, 3, 'rail')
    for sg, h in ((1, 4.6), (-1, 5.4)): x, z = sg*4.9*FT, Z(58.3); S.box(.12, .1, .12, x, BD+.06, z, .012, 'grey'); S.lathe([(.05, .1), (.035, .16), (.055, .2), (.035, .24), (.055, .28), (.03, .34), (.02, .4), (.012, h), (0, h)], x, BD, z, 'y', 9, 'grey')


def build():
    out = []; H = P('Hull'); H.solid = True; out.append(H); C_.shell(H); H.crease = 38
    gear(out); lines(out); fairwater(out); bridge(out); shears(out); stern(out); ends(out)
    return out, stand(out, SEATS, KINDS)


VIEWS = {**VIEWS, 'gun': ((7.5, 6.6, -9), (0, 2.6, -2.5), 46), 'rib': ((5.4, 9.4, FZ+6), (0, 6.3, FZ-.6), 44)}
