"""Steel Currents: Naval Battles. The tower bridge of the Yumihari, traced off the owner's two pictures of her (one from her
port bow, one from her port quarter; every height and breadth read through the pictures' own cameras): one closed slab-sided
tower rising straight out of her deck. From below: the long foot whose walls break like a ship's bow into a hard upright edge
and a flat nose; the lobed platform of a triple 25 mm on each flank, its bottom bowed; the lobe over it with an open-topped
director; the prow bridge thrust out over the nose, glazed across its face and three great panes down each side, two little
rangefinders on its roof; the long wing walks running aft to the lobes of her fire directors; the deck of the tilted night
hoods; the band of glass right round her compass bridge; the deck of hooded lookouts, its lobe aft with the twin 25 mm; the
ring of glasses behind a deep plain screen; the smooth shaft with the great rangefinder before it and the long yard abaft;
the spotting top with its slanting brow of glass, the white drum of the main director and the eight-sided one behind it.
Metres: x to port, z ahead of her middle, y over her waterline. Half outlines run up her port side, aft forward."""
import tosa_bridge as tb_
from tosa_bridge import *
import musashi_bridge as mu, kongo_bridge as kg, aki_bridge as akb, fuso_bridge as fu
hard, glaze = mu.hard, fu.glaze
LAMPS = []
MID_ = 28.0
Y0 = 6.5
# ---- outlines, by level -----------------------------------------------------------------------------------------------------------------------------------------
FOOT = [(0, 19.4), (6.6, 19.4), (9.2, 21.6), (9.35, 25.1), (9.0, 29.4), (7.2, 32.1), (4.85, 35.5), (3.5, 36.9), (1.9, 38.5), (0, 38.5)]
WALL = [(0, 20.0), (6.2, 20.0), (7.6, 21.6), (7.6, 25.4), (6.4, 27.4), (5.5, 31.4), (4.85, 35.5), (3.5, 36.9), (1.9, 38.5), (0, 38.5)]
PROW = [(0, 20.6), (5.4, 20.6), (6.3, 22.6), (6.0, 26.6), (4.9, 32.0), (4.15, 37.4), (2.2, 40.2), (0, 40.2)]
NECK = [(0, 20.4), (2.6, 20.5), (4.65, 22.9), (4.9, 25.6), (4.75, 28.9), (3.1, 31.4), (0, 31.45)]
BAND = [(0, 20.3), (2.6, 20.4), (4.8, 22.9), (5.0, 29.2), (3.25, 31.8), (0, 31.8)]
LOOK = [(0, 17.9), (4.4, 17.9), (5.8, 18.7), (6.3, 20.2), (6.0, 22.0), (5.9, 23.6), (5.9, 29.0), (5.3, 31.2), (3.0, 32.9), (0, 33.2)]
UPR = [(0, 21.6), (3.1, 21.6), (3.5, 23.4), (3.5, 28.2), (2.2, 30.9), (0, 30.9)]
RING = [(0, 23.0), (4.7, 23.0), (5.6, 23.7), (5.75, 26.2), (5.6, 28.9), (4.9, 30.9), (3.5, 32.3), (1.8, 32.95), (0, 33.05)]
TOPO = [(0, 26.2), (3.55, 26.2), (3.4, 30.0), (2.5, 31.5), (1.1, 31.95), (0, 32.0)]
AFTP = [(0, 22.1), (3.2, 22.1), (3.5, 22.8), (3.56, 26.3)]
RFY, YDY = 33.3, 31.4


def sc_(o, k, m=MID_, kz=None): kz = k if kz is None else kz; return [(x*k, m+(z-m)*kz) for x, z in o]
def storey(B, o, y0, y1, every=1.5, laps=(), roof=None, r=.1, top=None):
    """A storey of plate: its corners turned crisp, its butts strapped; `top`: another outline its head comes in or out to."""
    a = bev(o, r); b = bev(top or o, r); hard(B, [(y0, a), (y1, b)]); seamed(B, [p for p in (o if not top else o)][1:-1], y0+.06, y1-.06, every, laps) if not top else None
    if roof: B.prism(mirror(b), y1-.06, y1+.004, roof); B.tube([(x, y1-.03, z) for x, z in mirror(b)], .05, 6, 'grey', closed=True)
def band(B, o, y, lip, bot, k=.95, r=.3, n=3, floor=True, th=.07):
    """A deck with one deep plain plate all round it, standing out a little as it goes up; the flat under it, a rolled lip."""
    a = bev(o, r, n+3); f = mirror(a); g = mirror(sc_(a, k)); m = mirror(sc_(a, 1-th/5)); h = lambda q, v: [(x, v, z) for x, z in q]
    B.loft([h(g, bot), h(f, lip-.03), h(f, lip), h(m, lip), h(m, y)], 'grey', caps=False); B.prism(g, bot-.004, bot+.02, 'grey'); B.tube(h(f, lip), .038, 6, 'grey', closed=True); B.tube(h(g, bot+.02), .03, 5, 'grey', closed=True)
    if floor: B.prism(m, y-.05, y, 'deck', bottom=False); tread(B, m, y, .6)
def lobe_wing(B, s, path, back, y, lip, bot, bow=.0, lip0=None, every=1.1, k=.0):
    """A platform down one flank: `path` its outer edge, aft forward, `back` where it closes on the wall. Its screen is one plate with the deck; `bow`: how far the bottom is drawn in, in a curve, as a bowl; `lip0`: the screen's height at its fore end."""
    n = len(path); p = [(s*a, b) for a, b in path]; bk = [(s*a, b) for a, b in back]; top = lambda i: lip if lip0 is None else lerp(lip, lip0, max(0, (i/(n-1)-.72)/.28)**1.5); q = bk+p
    near = lambda a: min(bk+[((bk[i][0]*(1-t)+bk[i+1][0]*t), (bk[i][1]*(1-t)+bk[i+1][1]*t)) for i in range(len(bk)-1) for t in [j/12 for j in range(13)]], key=lambda b: math.dist(a, b))
    R_ = []
    for v, e in ((bot, bow), (lerp(bot, y, .22), bow*.5), (lerp(bot, y, .5), bow*.17), (lerp(bot, y, .8), bow*.03), (y, 0)): R_.append([(lerp(a[0], near(a)[0], e), v, lerp(a[1], near(a)[1], e)) for a in p])
    R_.append([(a[0], top(i), a[1]) for i, a in enumerate(p)]); inn = fn.outset(p, .07 if s < 0 else -.07); inn = inn if math.dist(inn[n//2], near(p[n//2])) < math.dist(p[n//2], near(p[n//2])) else fn.outset(p, -.07 if s < 0 else .07)
    R_ += [[(a[0], top(i), a[1]) for i, a in enumerate(inn)], [(a[0], y, a[1]) for a in inn]]
    grid(B, R_, 'grey', flip=s < 0); B.prism(q if s > 0 else q[::-1], y-.05, y, 'deck', bottom=False); tread(B, q if s > 0 else q[::-1], y, .6)
    u = bk+[(a[0], a[2]) for a in R_[0]]; B.prism(u if s > 0 else u[::-1], bot, bot+.03, 'grey', top=False)
    B.tube([(a[0], top(i)+.01, a[1]) for i, a in enumerate(p)], .04, 6, 'grey'); B.tube(R_[0], .028, 5, 'grey')
    L_ = Line(inn)
    for t in run_(.5, L_.L-.4, every): a = L_.at(t); c = near(a); d = math.dist(a, c) or 1; B.add(*fin(a, c, d, y, lip)) if False else B.beam((a[0], y+.02, a[1]), (a[0]+(c[0]-a[0])/d*.02, lip-.12, a[1]+(c[1]-a[1])/d*.02), .035, .1, 'grey')
def rtub(B, x, y, z, r, h, bot, a0=0, a1=0, foot=None):
    """A round stand for a sight: a little bowl with its screen."""
    B.lathe([(foot or r*.5, bot-y), (r*.8, lerp(bot-y, -.05, .35)), (r, -.05), (r, h), (r-.05, h+.02), (r-.07, h), (r-.07, 0), (0, 0)], x, y, z, 'y', 40, 'grey'); B.ring(r, .035, x, y+h, z, 'y', 40, 6, 'grey')


# ---- what stands on her decks ---------------------------------------------------------------------------------------------------------------------------------------
def cut_hood(B, x, y, z, yaw, r=1.0, hb=2.2, hf=1.1, sl=.3):
    """One of her hoods of plate: a round drum cut off aslant before its glasses, the slope a shut lid with two dark slots down it and a bar between, a rolled shoulder round it, bolts round its foot."""
    with B.at(T(x, y, z) @ RY(yaw)):
        N = 44; C_ = [2*pi*i/N for i in range(N)]; d = hb-hf; tp = lambda c, k: hf+d*(1-max(0, min(1, (c*k/1.0+.38)/1.38)))
        ring = lambda k, up: [(k*r*math.sin(a), tp(math.cos(a), k)+up, k*r*math.cos(a)) for a in C_]; flat_ = lambda k, v: [(k*r*math.sin(a), v, k*r*math.cos(a)) for a in C_]
        B.loft([flat_(1.06, 0), flat_(1.06, .09), flat_(1.0, .11), ring(1.0, -.14), ring(.985, -.06), ring(.93, 0), ring(.5, .01), ring(.02, .012)], 'grey', caps=True); B.tube(ring(1.004, -.15), .022, 5, 'grey', closed=True); B.tube(flat_(1.006, hf*.45), .016, 5, 'grey', closed=True); B.bolts(24, r*1.03, 0, .09, 0, r=.02); a_ = math.atan2(d, 1.38*r); L_ = .98*r/math.cos(a_)
        for q in (-1, 1): B.push(T(q*sl*r, tp(.27, 1)+.03, .27*r) @ RX(a_)); B.box(sl*1.15*r, .07, L_, 0, 0, 0, .02, 'grey'); B.cube(sl*.8*r, .03, L_*.86, 0, .035, 0, 'black'); B.pop()
        for q in (-1, 1): B.box(.1, .3, .22, q*r*.99, hf*.6, 0, .02, 'grey')
        B.push(RY(pi)); B.door(0, .14, r-.015, 'z+', .5*min(1, r), min(1.5, hb-.45)); B.pop()
def small_rf(B, x, y, z, yaw, r=1.5, h=1.25):
    """A little rangefinder director: a shallow drum under a flat seamed roof, the stub arms of its tube out of either side."""
    with B.at(T(x, y, z) @ RY(yaw)):
        B.lathe([(r*.72, 0), (r*.72, .12), (r*.94, .16), (r, .24), (r, h-.1), (r*.97, h-.03), (r*.9, h), (0, h+.05)], ax='y', seg=44, mat='grey'); [B.ring(r+.008, .018, 0, v, 0, 'y', 44, 5, 'grey') for v in (.32, h-.18)]; [strap(B, .07, h-.3, r*math.sin(a), h*.52, r*math.cos(a), .02) for a in ()]
        B.lathe([(0, -r-.62), (.26, -r-.62), (.28, -r-.56), (.28, -r-.2), (.22, -r-.16), (.22, r+.16), (.28, r+.2), (.28, r+.56), (.26, r+.62), (0, r+.62)], 0, h*.55, .35, 'x', 26, 'grey'); [B.lathe([(.36, -.05), (.36, .08), (.24, .1)], q*(r-.02), h*.55, .35, 'x', 26, 'grey') for q in (-1, 1)]; [B.cube(.02, .2, .2, q*(r+.63), h*.55, .35, 'glass') for q in (-1, 1)]
        B.cube(.03, .02, 2*r*.9, 0, h+.05, 0, 'grey'); B.cube(2*r*.9, .02, .03, 0, h+.05, 0, 'grey'); B.box(.5, .12, .5, -.5, h+.09, -.5, .03, 'grey'); B.push(RY(pi)); B.door(0, .2, r-.01, 'z+', .5, .85); B.pop()
def open_dir(B, x, y, z, yaw, r=1.05, h=1.2):
    """An open-topped director: a drum of plate cut away across its face and its crown, its sights and seats seen within, hand bolts round its foot."""
    with B.at(T(x, y, z) @ RY(yaw)):
        g = r*.5; a0 = math.asin(g/r); an = [lerp(a0, 2*pi-a0, i/40) for i in range(41)]; P_ = lambda a, k, v: (r*k*math.sin(a), v, r*k*math.cos(a)); pr = [(1.06, 0), (1.06, .08), (1, .12), (1, h*.72), (.93, h*.86), (.72, h*.98), (.5, h)]
        grid(B, [[P_(a, k, v) for a in an] for k, v in pr], 'grey', flip=True); grid(B, [[P_(a, k*.95, v*.97) for a in an] for k, v in pr], 'dark'); B.lathe([(r*.98, 0), (r*.98, .05), (0, .05)], ax='y', seg=36, mat='dark'); fa = [lerp(-a0, a0, i/6) for i in range(7)]; grid(B, [[P_(a, 1, .0) for a in fa], [P_(a, 1, h*.3) for a in fa]], 'grey', flip=False); B.tube([P_(a, 1.0, h*.3) for a in fa], .03, 5, 'grey')
        for q in (-1, 1): B.tube([(q*g, h*.3, math.sqrt(r*r-g*g))]+[(q*min(g, r*k*.98), v, math.sqrt(max(.0, (r*k)**2-min(g, r*k*.98)**2))) for k, v in pr[3:]], .035, 6, 'grey')
        B.bolts(26, r*1.03, 0, .08, 0, r=.02); B.box(.5, .5, .5, 0, .35, 0, .05, 'dark'); B.lathe([(0, -.55), (.1, -.5), (.1, .5), (.13, .62), (0, .62)], 0, h*.66, .1, 'z', 14, 'dark'); [B.box(.16, .24, .5, q*.26, h*.62, .25, .03, 'dark') for q in (-1, 1)]; B.cube(.06, .06, r*1.3, 0, h*.98, -.1, 'grey')
def fire_dir(B, x, y, z, yaw, r=1.35):
    """Her fire directors: a faceted drum on a round stand, its roof stepped, the rangefinder's arms out of it low on either side."""
    with B.at(T(x, y, z) @ RY(yaw)):
        o = [(r*math.sin(a), r*math.cos(a)) for a in [2*pi*(i+.5)/12 for i in range(12)]]; B.lathe([(r*.8, 0), (r*.8, .3), (r*.95, .36)], ax='y', seg=40, mat='grey'); B.loft([[(a*k, v, b*k) for a, b in o] for k, v in ((.94, .34), (1, .42), (1, 1.5), (.95, 1.62), (.6, 1.68))], 'grey', caps=True); B.lathe([(.5, 0), (.5, .16), (.4, .22), (0, .24)], .2, 1.66, -.2, 'y', 26, 'grey')
        B.tube([(a*1.005, .5, b*1.005) for a, b in o], .02, 5, 'grey', closed=True); B.tube([(a*1.005, 1.42, b*1.005) for a, b in o], .02, 5, 'grey', closed=True)
        for q in (-1, 1): B.lathe([(.34, .9), (.34, 1.25), (.2, 1.3), (.17, 1.34), (.15, 1.95), (.2, 1.98), (.2, 2.3), (0, 2.3)], 0, .95, .15, 'x' if q > 0 else '-x', 22, 'grey'); B.cube(.3, .3, .04, q*.5, 1.0, r*.97, 'black'); B.box(.4, .06, .14, q*.5, 1.2, r*.98, .02, 'grey')
        B.cube(.05, .5, .05, .6, 1.9, .2, 'rail'); B.bolts(24, r*.86, 0, .3, 0, r=.02)
def round_sight(B, x, y, z, yaw):
    """A round shut sight on a post: a ball-topped drum with cheeks and a pair of eyepieces."""
    with B.at(T(x, y, z) @ RY(yaw)):
        B.lathe([(.5, 0), (.5, .06), (.3, .16), (.26, .5), (.5, .58), (.78, .74), (.8, .84), (.8, 1.3), (.7, 1.52), (.45, 1.66), (0, 1.7)], ax='y', seg=36, mat='grey'); B.ring(.81, .03, 0, .84, 0, 'y', 36, 5, 'grey'); [B.box(.16, .8, .7, q*.84, 1.1, .05, .05, 'grey') for q in (-1, 1)]; [B.cube(.24, .26, .05, q*.3, 1.12, .78, 'black') for q in (-1, 1)]; B.cube(.2, .1, .2, 0, 1.74, 0, 'grey')
def horn(B, p, yaw, mat='brass', k=1.0):
    with B.at(T(*p) @ RY(yaw)): B.lathe([(0, 0), (.03*k, 0), (.035*k, .2*k), (.06*k, .32*k), (.13*k, .44*k), (.12*k, .44*k), (0, .3*k)], ax='z', seg=14, mat=mat)
def rail_(B, o, y, s=None, **k): lines_on(B, S_(o, s) if s else whole(o), y, **{'every': .95, **k})
def spot_lamp(B, x, y, z, yaw): lamp60(B, x, y, z, yaw)


# ---- the foot and the walls up to the prow ------------------------------------------------------------------------------------------------------------------------------
L1 = [(8.0, 23.3), (8.4, 24.0), (8.2, 24.9), (7.75, 25.6), (6.9, 27.5), (6.6, 28.9), (6.75, 29.9), (7.2, 30.8), (7.25, 32.0), (6.7, 33.0), (5.9, 33.7), (5.35, 34.3), (5.05, 35.35), (4.3, 36.25), (3.55, 36.95)]
L2 = [(7.75, 25.0), (6.75, 27.2), (6.3, 28.5), (6.75, 29.5), (7.3, 30.5), (7.35, 31.4), (6.9, 32.3), (6.0, 32.9), (5.4, 33.5), (5.2, 34.4), (5.02, 35.35), (4.3, 36.22), (3.55, 36.93)]
HA1 = (9.8, 9.35, 24.3)
def foot(out):
    B = P('Bridge_House'); B.crease = 30; out.append(B); YH = 9.75; fl = [p for p in FOOT if p[1] < 33]+[(4.85, 35.5)]
    storey(B, FOOT, Y0-.1, YH, 1.7, (8.15,)); hard(B, [(YH, bev(FOOT, .1)), (YH+.02, bev(FOOT, .1))]); B.prism(mirror(bev(FOOT, .1)), YH-.05, YH, 'deck'); storey(B, WALL, YH, 17.35, 1.7, (11.2, 13.4, 15.6))
    B.tube([(x*1.002, YH-.02, z) for x, z in mirror(FOOT)], .045, 6, 'grey', closed=True); B.tube([(x*1.003, Y0+.1, z) for x, z in mirror(FOOT)], .05, 5, 'grey', closed=True)
    for s in (1, -1):
        g = S_(FOOT, s); w = S_(WALL, s); fr_ = lambda o, a, b, t, y, e=.02: Line([(s*a[0], a[1]), (s*b[0], b[1])] if s > 0 else [(s*b[0], b[1]), (s*a[0], a[1])]).frame((t if s > 0 else 1-t)*math.dist(a, b), y, e)
        # the slats of the great louvre low on her flank, doors, scuttles where the picture shows them
        B.push(fr_(None, FOOT[4], FOOT[5], .32, 7.55)); B.box(2.5, 1.75, .1, 0, 0, .03, .03, 'grey'); [(B.push(T(0, -.66+.33*k, .12) @ RX(-.5)), B.box(2.3, .3, .05, 0, 0, 0, .012, 'grey'), B.pop()) for k in range(5)]; B.pop()
        for a, b, t, y in ((5, 6, .3, 8.9), (5, 6, .8, 8.5), (3, 4, .5, 8.9), (4, 5, .85, 9.0)): B.push(fr_(None, FOOT[a], FOOT[b], t, y)); B.port(0, 0, 0, 'z+', .17); B.pop()
        for a, b, t, y in ((5, 6, .25, 11.0), (5, 6, .55, 12.9), (5, 6, .3, 14.2), (4, 5, .35, 14.0), (4, 5, .7, 10.7), (5, 6, .7, 10.4), (3, 4, .3, 12.4), (2, 3, .5, 13.9), (2, 3, .4, 16.2), (3, 4, .6, 16.3), (5, 6, .62, 16.4), (4, 5, .2, 16.5)): B.push(fr_(None, WALL[a], WALL[b], t, y)); B.port(0, 0, 0, 'z+', .17); B.pop()
        for a, b, t, y, o in ((2, 3, .55, Y0+.1, FOOT), (5, 6, .5, Y0+.1, FOOT), (4, 5, .5, 11.45, WALL), (4, 5, .75, 15.05, WALL), (2, 3, .3, 12.0, WALL)): B.push(fr_(None, o[a], o[b], t, y)); B.door(0, 0, 0, 'z+', .72, 1.65); B.pop()
        B.push(fr_(None, WALL[6], WALL[7], .5, 0)); B.rungs(0, 7.0, 16.4, 0, 'z+', .4, .33, .12); B.pop(); B.push(fr_(None, WALL[4], WALL[5], .1, 0)); B.rungs(0, 11.5, 14.9, 0, 'z+', .4, .33, .12); B.pop()
        for a, b, t, y0, y1, r in ((5, 6, .12, Y0, 17.2, .055), (5, 6, .18, Y0, 14.9, .035), (2, 3, .1, 9.8, 17.0, .07), (2, 3, .9, 9.8, 17.0, .05)): m = fr_(None, WALL[a], WALL[b], t, 0, .09); p = m @ Vector((0, 0, 0)); steam(B, [(p[0], max(y0, 9.8) if r != .055 else 9.8, p[2]), (p[0], y1, p[2])], r, .1, 1.5)
        # the three sighting slits across the nose
        B.push(fr_(None, WALL[7], WALL[8], .55, 16.1)); B.box(.62, .32, .1, 0, 0, .03, .04, 'grey'); B.cube(.46, .15, .03, 0, 0, .09, 'black'); B.pop(); B.push(fr_(None, WALL[6], WALL[7], .6, 16.3)); B.box(.5, .32, .1, 0, 0, .03, .04, 'grey'); B.cube(.34, .15, .03, 0, 0, .09, 'black'); B.pop()
        # the 25 mm's platform, its bottom bowed out of the wall, its screen climbing as it meets the edge
        lobe_wing(B, s, rnd(L1, 2), [(7.55, 23.2), (7.6, 25.4), (6.4, 27.4), (5.5, 31.4), (4.85, 35.45), (3.5, 36.9)][::-1], 11.4, 12.4, 9.72, .3, 13.5)
        B.locker(s*6.3, 11.4, 29.6, .9, .7, .5, s*1.35, 'grey'); B.locker(s*5.5, 11.4, 33.4, .8, .6, .5, s*.9, 'grey'); B.lathe([(.9, 0), (.9, .05), (.8, .06)], s*5.9, 11.39, 31.9, 'y', 32, 'grey')
        B.lathe([(.5, 0), (.5, .08), (.3, .14), (.26, .5), (.42, .56), (.42, .62), (0, .62)], s*7.55, 11.4, 24.0, 'y', 28, 'grey'); LAMPS.append(('sl_jpn60', s*7.55, 12.02, 24.0, s))
        # the lobe of the open-topped director over it
        lobe_wing(B, s, rnd(L2, 2), [(7.6, 24.8), (7.6, 25.4), (6.4, 27.4), (5.5, 31.4), (4.85, 35.45), (3.5, 36.9)][::-1], 15.0, 16.05, 14.5, .42)
        open_dir(B, s*6.0, 15.35, 31.1, s*1.25, 1.12, 1.45); B.lathe([(1.0, 0), (1.0, .36)], s*6.0, 15.0, 31.1, 'y', 36, 'grey'); big_glasses(B, s*5.4, 15.0, 33.7-.5, s*.8, .12); voicepipes(B, s*5.95, 15.0, 28.5, s*1.4, 2, 1.0)
        # the high-angle gun's round tub beside her on its drum
        x, y, z = HA1; R = 3.0; B.lathe([(1.2, Y0-y-.05), (1.2, -.5), (R*.86, -.42), (R, -.3), (R, 1.05), (R-.04, 1.09), (R-.08, 1.05), (R-.08, 0), (0, 0)], s*x, y, z, 'y', 64, 'grey'); B.ring(R, .045, s*x, y+1.06, z, 'y', 64, 6, 'grey'); [B.ring(R+.006, .018, s*x, y+v, z, 'y', 64, 5, 'grey') for v in (-.28, .4)]; B.prism([(s*a, b) for a, b in ((9.0, 22.4), (9.6, 21.6), (9.6, 27.0), (8.9, 26.6))][::s], y-.35, y-.002, 'grey')
        B.lathe([(1.7, 0), (1.7, .04), (1.55, .05)], s*x, y, z, 'y', 44, 'grey'); [B.locker(s*x+2.35*math.sin(a), y, z+2.35*math.cos(a), .7, .6, .45, a, 'grey') for a in (2.5, 3.1, 3.7)]
        for x, z, a in ((9.9, 31.2, 1.1), (8.9, 32.4, .9), (7.4, 33.9, .9), (6.9, 34.7, .9), (5.6, 36.4, .8), (4.2, 37.9, .7)): B.box(1.0, .5, .55, s*x, Y0+.28, z, .04, 'grey', RY(s*a))
        mushroom(B, s*8.0, Y0, 33.6, .34, .9); mushroom(B, s*9.9, Y0, 30.2, .26, .7)


# ---- the prow bridge, the wing walks, the deck of hoods ------------------------------------------------------------------------------------------------------------------
WW = [(8.0, 22.3), (9.1, 22.2), (9.95, 22.7), (10.25, 23.6), (9.95, 24.5), (9.1, 25.1), (8.1, 26.3), (7.0, 28.8), (6.3, 30.9), (5.8, 33.6), (5.45, 36.3), (4.5, 36.9)]
HDK = [(3.0, 18.9), (5.0, 18.9), (6.6, 19.5), (7.3, 20.7), (7.35, 22.2), (7.05, 23.4), (7.1, 26.0), (7.35, 28.4), (7.3, 30.6), (7.2, 32.2), (6.6, 33.4), (5.6, 33.9), (4.5, 33.7), (3.5, 32.9)]
def prow(out):
    B = P('Lower_Bridge'); B.crease = 30; out.append(B); y0, sl, hd, rf = 17.3, 18.2, 19.32, 19.85; o = PROW; b = bev(o, .1); u = [(x*.95, z-.55 if z > 36 else z) for x, z in b]; F_ = [(4.15, 37.4), (2.2, 40.2), (0, 40.2)]; SD_ = [(4.9, 32.0), (4.15, 37.4)]
    B.loft([[(x, y0, z) for x, z in mirror(u)], [(x, sl, z) for x, z in mirror(b)]], 'grey', caps=True); glz = lambda q: q[1] > 32.6
    B.loft([[(x, hd, z) for x, z in mirror(b)], [(x, rf-.02, z) for x, z in mirror(b)], [(x*.985, rf+.03, MID_+(z-MID_)*.99) for x, z in mirror(b)]], 'grey', caps=True); hard(B, [(sl, [p for p in b if p[1] < 32.6 and p[0] > 0] ), (hd, [p for p in b if p[1] < 32.6 and p[0] > 0])]) if False else None
    q = [p for p in o if p[1] < 32.1]; [B.prism(S_([(0, 20.6)]+q[1:]+[(4.75, 33.1), (0, 33.1)], s), sl-.01, hd+.01, 'grey', top=False, bottom=False) for s in (1, -1)]
    f = [(4.75, 33.1), (4.15, 37.4), (2.2, 40.2)]; glaze(B, [(2.2, 40.2), (-2.2, 40.2)][::1] if False else [(-2.2, 40.2), (2.2, 40.2)], sl, hd, .88, .07, .12, 2)
    for s in (1, -1):
        d = (lambda a, b: [(s*a[0], a[1]), (s*b[0], b[1])] if s < 0 else [(s*b[0], b[1]), (s*a[0], a[1])]); glaze(B, d((4.15, 37.4), (2.2, 40.2)), sl, hd, .85, .07, .12, 2); glaze(B, d((4.62, 34.05), (4.15, 37.4)), sl, hd, 1.15, .07, .13, 3); B.prism(S_([(4.3, 33.0), (4.78, 33.0), (4.62, 34.1), (4.3, 34.1)], s), sl-.01, hd+.01, 'grey')
        B.prism([(s*a, b) for a, b in ((0, 33.2), (3.9, 33.2), (3.6, 36.8), (1.9, 39.3), (0, 39.3))][::s], sl+.02, sl+.04, 'dark')
    B.prism(mirror([(0, 33.3), (3.0, 33.3), (2.4, 37.6), (0, 37.6)]), sl+.02, hd, 'dark'); [B.tube([(x, y, z) for x, z in mirror(bev(o, .1))], r, 5, 'grey', closed=True) for y, r in ((sl-.02, .035), (hd+.05, .035), (rf, .045))]; seamed(B, o[1:-1], y0+.1, sl-.1, 1.3)
    tread(B, [(x*.94, MID_+(z-MID_)*.95) for x, z in mirror(o)], rf+.03, .9)
    for s in (1, -1):
        small_rf(B, s*3.0, rf+.03, 36.6, s*.35); B.lathe([(1.2, 0), (1.2, .05), (1.1, .06)], s*3.0, rf+.02, 36.6, 'y', 36, 'grey')
        # the walk down her side and the round end of it with her fire director
        lobe_wing(B, s, rnd(WW, 2), [(5.4, 21.9), (6.3, 22.6), (6.0, 26.6), (4.9, 32.0), (4.3, 36.6)][::-1], 17.7, 18.78, 17.1, .12)
        B.lathe([(1.15, 0), (1.15, .75), (1.3, .8), (1.3, .86), (0, .86)], s*9.15, 17.7, 23.6, 'y', 40, 'grey'); fire_dir(B, s*9.15, 18.45, 23.6, s*1.35)
        for z, x in ((34.6, 5.2), (32.6, 5.55), (30.4, 5.9), (27.8, 6.75)): glasses(B, s*x, 18.3, z, s*1.4)
        for z, x in ((33.6, 5.0), (29.2, 5.75)): horn(B, (s*x, 18.5, z), s*1.5)
        big_glasses(B, s*5.35, 17.7, 35.5, s*1.1, .12); B.push(T(s*6.13, 17.75, 24.9) @ RY(s*pi/2)); B.door(0, 0, .03, 'z+', .62, 1.6); B.pop()
        for z in (30.6, 28.6): x = lerp(5.2, 5.7, (32-z)/5); B.push(T(s*(x+.05), 18.8, z) @ RY(s*(pi/2+.2)) if False else T(s*(lerp(4.9, 6.0, (32-z)/5.4)), 18.9, z) @ RY(s*(pi/2-.2))); B.port(0, 0, .0, 'z+', .17); B.pop()


def hoods(out):
    B = P('Bridge_Hoods'); B.crease = 30; out.append(B); storey(B, NECK, 19.8, 22.55, 1.4, (21.3,))
    HB = [(2.6, 20.5), (4.65, 22.9), (4.9, 25.6), (4.75, 28.9), (3.2, 31.6)][::-1]
    for s in (1, -1):
        lobe_wing(B, s, rnd(HDK, 2), HB, 20.0, 20.3, 19.5, .16)
        cut_hood(B, s*5.9, 20.0, 32.1, s*.7, 1.2, 1.95, .75)
        o = [(6.0, 19.0), (7.1, 19.6), (7.45, 20.8), (7.3, 21.9), (6.9, 22.4)]; lobe_wing(B, s, rnd(o, 2), [(4.6, 22.6), (4.2, 19.6)], 20.0, 21.5, 19.5, .1)
        spot_lamp(B, s*6.55, 20.0, 29.6, s*1.3); round_sight(B, s*6.5, 20.1, 26.4, s*1.5); x, z = 6.0, 20.9; B.lathe([(.7, 0), (.7, .5), (.95, .6), (.98, .7), (.98, 1.25), (.86, 1.5), (.55, 1.68), (0, 1.74)], s*x, 20.0, z, 'y', 36, 'grey'); B.cube(.5, .3, .1, s*(x+.93), 21.0, z, 'black'); B.ring(.99, .025, s*x, 21.2, z, 'y', 36, 5, 'grey')
        for z, x in ((31.0, 6.9), (28.1, 6.9), (24.6, 6.7)): glasses(B, s*x, 20.75, z, s*1.4); horn(B, (s*(x-.25), 20.7, z-.55), s*1.5)
        B.push(T(s*4.82, 20.05, 24.7) @ RY(s*(pi/2+.09))); B.door(0, 0, .02, 'z+', .6, 1.6); B.pop(); [(B.push(T(s*x, 21.5, z) @ RY(s*a)), B.port(0, 0, .02, 'z+', .16), B.pop()) for x, z, a in ((4.3, 29.58, .98), (3.6, 30.64, .98), (4.87, 26.5, 1.52))]
        ladderway(B, s*6.5, 21.6, 20.0, 19.9, 20.0, .5) if False else None
        # the little stage of bars out abaft the walk
        mu.landing(B, s*7.1, s*8.5, 20.6, 21.8, 19.9) if s < 0 else mu.landing(B, 7.1, 8.5, 20.6, 21.8, 19.9)


# ---- the compass bridge in its band of glass ---------------------------------------------------------------------------------------------------------------------------------
def compass(out):
    B = P('Compass_Bridge'); B.crease = 30; out.append(B); y0, sl, hd, rf = 22.5, 23.65, 24.72, 25.32; o = BAND; b = bev(o, .12); u = [(x*.985, MID_+(z-MID_)*.985) for x, z in b]
    B.loft([[(x, y0, z) for x, z in mirror(u)], [(x, lerp(y0, sl, .55), z) for x, z in mirror(b)], [(x, sl, z) for x, z in mirror(b)]], 'grey', caps=True); B.loft([[(x, hd, z) for x, z in mirror(b)], [(x, rf, z) for x, z in mirror(b)]], 'grey', caps=True)
    gl = [(3.05, 20.85), (4.8, 22.9), (5.0, 29.2), (3.25, 31.8)]; B.prism(mirror([(0, 20.3), (2.6, 20.4), (3.05, 20.88), (2.9, 21.3), (0, 21.3)]), sl-.01, hd+.01, 'grey', top=False, bottom=False); B.prism(mirror([(0, 21.4), (2.9, 21.5), (4.0, 23.2), (4.1, 28.8), (2.7, 30.8), (0, 30.8)]), sl+.02, sl+.05, 'dark')
    full = whole(gl) if False else [(-x, z) for x, z in gl]+[(x, z) for x, z in gl[::-1]]
    for a, c in zip(full, full[1:]): glaze(B, [a, c], sl, hd, .66, .1, .13, 3)
    B.prism(mirror([(0, 22.4), (2.6, 22.4), (2.9, 24), (2.9, 27.2), (0, 27.2)]), sl, hd, 'dark'); [B.tube([(x, y, z) for x, z in mirror(b)], r, 5, 'grey', closed=True) for y, r in ((sl-.02, .035), (hd+.06, .035))]; seamed(B, o[1:-1], lerp(y0, sl, .55)+.05, sl-.08, 1.3)
    for s in (1, -1): [(B.push(T(s*x, 23.1, z) @ RY(s*a)), B.box(.34, .34, .05, 0, 0, .02, .02, 'grey'), B.pop()) for x, z, a in ((4.4, 30.2, 1.0), (5.0, 27.0, pi/2))]; horn(B, (s*4.2, 23.0, 30.6), s*.95); horn(B, (s*3.6, 22.9, 31.5), s*.95)


LK = [(0, 1.7, 31.95, .25, .74), (0, 5.35, 26.9, 1.4, .7), (0, 5.35, 24.0, 1.6, .7)]
T25 = (1.75, 25.4, 19.3)
def lookouts(out):
    B = P('Lookout_Deck'); B.crease = 30; out.append(B); y = 25.4; band(B, LOOK, y, 26.5, 25.05, .965, .35); storey(B, UPR, y, 28.45, 1.3, (27.0,)); B.prism(mirror([(0, 18.2), (4.2, 18.2), (4.6, 20.4), (0, 20.4)]), 24.7, 25.06, 'grey'); 
    for s in (1, -1):
        for _, x, z, a, r in LK: cut_hood(B, s*x, y, z, s*a, r+.05, 2.05, 1.55, .2); B.tube([(s*x-.25, y+2.15, z), (s*x-.25, y+2.45, z), (s*x+.5*s, y+2.45, z+.1)], .022, 5, 'grey')
        cut_hood(B, s*4.75, y-.05, 29.9, s*.95, 1.2, 2.0, .95)
        B.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*T25[0], y-.02, T25[2], 'y', 30, 'grey'); B.locker(s*3.7, y, 18.9, .8, .6, .45, s*.4, 'grey'); B.locker(s*.4, y, 20.9, .7, .6, .45, pi, 'grey') if s > 0 else None
        ladderway(B, s*4.3, 20.7, y, 23.2, 28.4, .5); B.push(T(s*3.52, y+.05, 25.4) @ RY(s*pi/2)); B.door(0, 0, .02, 'z+', .62, 1.6); B.pop(); B.push(T(s*3.52, y+1.8, 27.2) @ RY(s*pi/2)); B.port(0, 0, .01, 'z+', .16); B.pop()
        for z in (22.4, 28.3): glasses(B, s*5.4, y+.9, z, s*1.5)
        horn(B, (s*3.7, y+1.5, 24.3), s*1.5); B.box(.9, .42, .12, s*5.95, 25.9, 26.6, .03, 'dark', RY(pi/2)) if False else None
        for x, z in ((4.6, 21.6), (4.6, 30.9), (2.8, 31.9)): B.rod((s*x, y+.0, z), (s*x*.99, 28.4, min(z, 32.3)), .045, 7, 'grey')


# ---- the ring of glasses, the shaft, the great rangefinder, the yard -----------------------------------------------------------------------------------------------------
def shaft_o(y):
    t = (y-28.6)/(34.6-28.6); w = lerp(2.68, 2.15, t); f = lerp(30.8, 29.6, t); a = lerp(24.3, 24.6, t); return [(0, a), (w*.72, a), (w, a+.7), (w, f-1.3), (w*.62, f-.2), (0, f)]
def ring(out):
    B = P('Pagoda'); B.crease = 30; out.append(B); y = 28.72; band(B, RING, y, 30.05, 27.95, .94, .5, 5); mb.under(B, rnd(sc_(RING, .92), 1), 27.98, .55, MID_, 1.1, .32, (.7,))
    R_ = [[(x, v, z) for x, z in mirror(rnd(shaft_o(v), 2))] for v in run_(y-.1, 34.75, .9)]; B.loft(R_, 'grey', caps=False); [B.tube([(x*1.003, v, z) for x, z in mirror(rnd(shaft_o(v), 2))], .02, 5, 'grey', closed=True) for v in (30.2, 31.9, 33.6)]
    for s in (1, -1):
        for x, z, a in ((1.0, 32.4, .2), (2.7, 32.0, .5), (4.2, 30.9, .85), (4.95, 29.2, 1.2), (5.2, 27.3, 1.5), (5.2, 25.4, 1.6), (4.5, 23.7, 2.4)): glasses(B, s*x, y+.95, z, s*a) if False else glasses(B, s*x, y+.62, z, s*a); B.rod((s*x, y, z), (s*x, y+.3, z), .035, 7, 'dark'); horn(B, (s*(x-.35*math.sin(a))+.25*math.cos(a), y+.9, z-.3*math.cos(a)), s*a, 'brass', .8)
        B.push(T(s*2.62, y+.04, 27.4) @ RY(s*pi/2)); B.door(0, 0, .03, 'z+', .6, 1.6); B.pop(); B.push(T(s*2.4, 32.1, 27.0) @ RY(s*pi/2)); B.door(0, 0, .0, 'z+', .6, 1.5); B.pop()
        for v, z in ((30.9, 28.6), (33.8, 26.0), (33.6, 28.2)): B.push(T(s*(lerp(2.68, 2.15, (v-28.6)/6)), v, z) @ RY(s*pi/2)); B.port(0, 0, .0, 'z+', .15); B.pop()
        steam(B, [(s*2.62, y, 26.1), (s*2.28, 34.5, 26.1)], .05, .1, 1.3); steam(B, [(s*2.62, y, 25.8), (s*2.28, 34.5, 25.8)], .035, .1, 1.3)
    # the great rangefinder on its box before the shaft
    zc = 31.0; o = [(0, 29.3), (2.35, 29.3), (2.35, 31.2), (1.7, 31.95), (0, 31.95)]; f = mirror(bev(o, .12)); B.loft([[(x*.55, 30.9, 30.2+(z-30.2)*.5) for x, z in f], [(x, 31.35, z) for x, z in f], [(x, 32.45, z) for x, z in f]], 'grey', caps=True); [B.tube([(x, v, z) for x, z in f], .03, 5, 'grey', closed=True) for v in (31.36, 32.44)]
    B.lathe([(1.0, 32.4), (1.0, 32.6), (.8, 32.68), (.7, 32.9)], 0, 0, zc, 'y', 36, 'grey'); arm_rf(B, 0, RFY, zc, 10.6, .36); B.box(2.3, 1.0, 1.05, 0, RFY, zc, .08, 'grey'); [B.box(.3, .5, .3, q*.8, RFY+.7, zc, .04, 'grey') for q in (-1, 1)]; B.box(.5, .26, .7, 0, RFY+.6, zc, .04, 'grey')
    for s in (1, -1): B.lathe([(.15, 0), (.17, .2), (.1, .3), (0, .3)], s*2.6, 32.0, 31.6, 'y', 12, 'grey'); B.rod((s*2.2, 31.9, 31.5), (s*2.6, 32.0, 31.6), .04, 5, 'grey')
    # the railed walk round her, running out on the yard
    w = [(0, 23.7), (2.6, 23.7), (3.3, 24.2), (3.4, 28.6), (2.3, 30.2)]; q = mirror(w[:4]+[(3.0, 29.4), (0, 29.4)]); B.prism(q, 31.36, 31.44, 'deck'); B.tube([(x, 31.4, z) for x, z in q], .045, 5, 'grey', closed=True); [lines_on(B, S_([(3.35, 25.9), (3.38, 28.5), (2.5, 29.9)], s), 31.44, every=.8, h=1.0, wires=3) for s in (1, -1)]
    for s in (1, -1):
        a, e = (2.3, 25.0), (10.45, 20.4); d = lambda t, o: (lerp(a[0], e[0], t)+o*.49, lerp(a[1], e[1], t)+o*.87); p = [d(0, -.95), d(.55, -.42), d(1, -.25), d(1, .25), d(.55, .42), d(0, .95)]; B.prism([(s*x, z) for x, z in p][::-s], 31.3, 31.42, 'grey'); B.tube([(s*x, 31.36, z) for x, z in p], .05, 5, 'grey'); B.loft([[(s*x, v, z) for x, v, z in ((d(0, -.3)[0], 30.5, d(0, -.3)[1]), (d(0, .3)[0], 30.5, d(0, .3)[1]), (d(0, .3)[0], 31.3, d(0, .3)[1]), (d(0, -.3)[0], 31.3, d(0, -.3)[1]))][::s], [(s*x, v, z) for x, v, z in ((d(.97, -.08)[0], 31.18, d(.97, -.08)[1]), (d(.97, .08)[0], 31.18, d(.97, .08)[1]), (d(.97, .08)[0], 31.3, d(.97, .08)[1]), (d(.97, -.08)[0], 31.3, d(.97, -.08)[1]))][::s]], 'grey', caps=True)
        for q in (-1, 1): lines_on(B, [(s*x, z) for x, z in (d(.12, q*.82), d(.55, q*.4), d(1, q*.25))], 31.42, every=.75, h=.5, wires=1)
        x, z = d(.985, 0); B.lathe([(.05, 0), (.05, .5), (.2, .62), (.3, .95), (.22, 1.3), (.07, 1.42), (.05, 1.9), (.09, 1.95), (0, 2.1)], s*x, 31.42, z, 'y', 12, 'dark'); [B.ring(.3, .02, s*x, 31.42+.95, z, 'y', 16, 4, 'rail')]; x, z = d(.78, .1); B.lathe([(.12, 0), (.14, .5), (.1, .62), (0, .66)], s*x, 31.42, z, 'y', 14, 'white')
        for t in (.08, .2): x, z = d(t, .3); B.lathe([(.1, -.35), (.13, .2), (.24, .5), (.22, .5), (0, .2)], s*x, 32.3+t*2, z, 'x' if s > 0 else '-x', 16, 'grey'); B.rod((s*x, 31.4, z), (s*x, 32.3+t*2, z), .04, 6, 'grey')
        b = [d(.3, -.9), d(.48, -.9), d(.48, -.5)]; lines_on(B, [(s*x, z) for x, z in b], 31.6, every=.6, h=.95, wires=2)
    steam(B, [(1.5, 28.8, 24.5), (1.4, 34.6, 24.55)], .07, .1, 1.5); B.rungs(0, 28.9, 34.6, 24.35, 'z-', .42, .33, .12)


# ---- the spotting top, the two drums over it -----------------------------------------------------------------------------------------------------------------------------
def spotting(out):
    B = P('Foretop'); B.crease = 30; out.append(B); o = TOPO; b = bev(o, .1); c = lambda k, kz=None, m=28.2: [(x*k, m+(z-m)*(kz or k)) for x, z in b]; h = lambda q, y: [(x, y, z) for x, z in mirror(q)]; rf = 37.0
    B.loft([h(c(.74, .72), 34.62), h(c(.95, .93), 35.28), h(c(1.0), 35.34), h(c(1.0), 35.92), h(c(.985), 35.98)], 'grey', caps=True); B.loft([h(c(.99), 36.82), h(c(1.0), 36.86), h(c(1.0), rf), h(c(.97), rf+.05)], 'grey', caps=True); B.prism(mirror([(0, 26.3), (3.48, 26.3), (3.42, 28.5), (3.0, 28.5), (0, 28.5)]), 35.95, 36.84, 'grey', top=False, bottom=False); B.prism(mirror([(0, 28.4), (2.6, 28.4), (1.9, 30.6), (0, 30.6)]), 35.96, 36.84, 'dark')
    for v in (35.34, 35.92): B.tube(h(b, v), .028, 5, 'grey', closed=True)
    [B.tube([(x*.75, 34.66, 28.2+(z-28.2)*.73), (x*.95, 35.27, 28.2+(z-28.2)*.93)], .03, 4, 'grey') for x, z in mirror(o)[1:-1]+[(q*1.1, 31.95) for q in (-1, 1)]]
    fr_ = [(-3.43, 28.55), (-3.38, 30.0), (-2.5, 31.5), (-1.1, 31.95), (1.1, 31.95), (2.5, 31.5), (3.38, 30.0), (3.43, 28.55)]; [glaze(B, [a, d], 35.98, 36.84, st, .05, .09, 9) for a, d, st in zip(fr_, fr_[1:], (.75, .85, .6, .6, .6, .85, .75))]
    # its after platform with a low plate round it, the whips right aft
    p = AFTP; q = bev(p, .2); B.loft([h([(x*.9, max(z, 23.1)) for x, z in q], 34.72), h(q, 34.95), h(q, 35.05)], 'grey', caps=True); B.prism(mirror(q), 35.03, 35.06, 'deck'); [screen(B, S_([(3.5, 26.3), (3.45, 23.1)], s), 34.95, 35.75, .8, plates=True) for s in (1, -1)]; screen(B, [(-3.45, 23.1), (3.45, 23.1)], 34.95, 35.75, .9, plates=True)
    lines_on(B, [(3.3, 23.0), (3.2, 22.15), (-3.2, 22.15), (-3.3, 23.0)], 35.05, every=.8, h=.5, wires=1)
    for s in (1, -1):
        for x in (2.7, 1.7): B.lathe([(.09, 0), (.09, .25), (.035, .32), (.02, 2.6), (0, 2.6)], s*x, 35.05, 22.35, 'y', 8, 'dark')
        # the high yard, a little under the top
        B.tube([(s*1.5, 34.75, 24.6), (s*5.0, 34.8, 24.55), (s*7.5, 34.85, 24.5)], .07, 7, 'grey'); [B.rod((s*x, 34.8, 24.55), (s*x*.45, 34.2, 24.7), .022, 4, 'grey') for x in (4.0, 6.0)]; [B.lathe([(.03, 0), (.06, -.05), (.06, -.14), (0, -.19)], s*x, 34.75, 24.52, 'y', 8, 'dark') for x in (3.6, 5.0, 6.2, 7.3)]
        glasses(B, s*2.6, 36.0, 25.5, s*1.6); glasses(B, s*2.4, 36.0, 23.8, s*2.0); horn(B, (s*2.9, 35.9, 24.9), s*1.5)
        B.push(T(s*3.5, 35.6, 27.4) @ RY(s*pi/2) @ Matrix.Rotation(.5, 4, "Z")); [B.lathe([(.2, 0), (.2, .05), (.1, .09), (0, .1)], 0, e, .03, 'z', 16, 'brass') for e in (-.24, .24)]; B.pop()
    # the main director's white drum, its one dark opening; the eight-sided one abaft, the rod and the loop on it
    zc = 27.2; R = 1.95; B.lathe([(R*1.0, rf-.1), (R, rf+.22), (R, rf+1.5), (R*.97, rf+1.68), (R*.8, rf+1.76), (0, rf+1.8)], 0, 0, zc, 'y', 56, 'white'); B.lathe([(R+.06, rf), (R+.06, rf+.12), (R, rf+.14)], 0, 0, zc, 'y', 56, 'grey'); [B.ring(R+.005, .016, 0, v, zc, 'y', 56, 5, 'white') for v in (rf+.3, rf+1.42)]
    for s in (1, -1):
        for a0, a1 in ((.28, .78),): an = [s*lerp(a0, a1, i/8) for i in range(9)]; grid(B, [[((R+.012)*math.sin(a), v, zc+(R+.012)*math.cos(a)) for a in an] for v in (rf+.62, rf+1.36)], 'glass', flip=s < 0); B.tube([((R+.02)*math.sin(a), v, zc+(R+.02)*math.cos(a)) for v, a in [(rf+.62, a) for a in an]+[(rf+1.36, a) for a in an[::-1]]], .03, 5, 'white', closed=True)
        B.push(T(0, rf+.95, zc) @ RY(s*1.15) @ T(0, 0, R)); B.box(.6, .66, .05, 0, 0, .0, .02, 'white'); B.beam((-.26, -.28, .04), (.26, .28, .04), .05, .03, 'white'); B.beam((-.26, .28, .04), (.26, -.28, .04), .05, .03, 'white'); B.pop()
    zo = 24.35; o8 = [(1.95*math.sin(a), zo+1.5*math.cos(a)) for a in [2*pi*(i+.5)/8 for i in range(8)]]; B.prism(o8, 35.0, 36.95, 'grey', bottom=False); B.prism(o8, 36.95, 38.55, 'white', bottom=False); B.tube([(x, 36.95, z) for x, z in o8], .03, 5, 'grey', closed=True); B.tube([(x, 38.54, z) for x, z in o8], .03, 5, 'white', closed=True); [(B.push(T(s*1.84, 36.4, zo) @ RY(s*pi/2)), B.port(0, 0, 0, 'z+', .15), B.pop()) for s in (1, -1)]
    B.lathe([(.16, 0), (.16, .16), (.07, .22), (.06, 2.3), (.09, 2.32), (.09, 2.5), (0, 2.55)], 0, 38.55, 23.6, 'y', 14, 'white'); B.lathe([(.14, 0), (.14, .14), (.05, .2), (.045, 1.35)], .55, 38.55, 24.9, 'y', 12, 'white'); B.ring(.36, .03, .55, 38.55+1.72, 24.9, 'z', 28, 6, 'grey'); B.ring(.36, .025, .55, 38.55+1.72, 24.9, 'x', 28, 6, 'grey'); [B.rod((q*1.2, 38.55, 23.4), (0, 40.0, 23.6), .012, 4, 'rail') for q in (-1, 1)]
    for s in (1, -1): [B.tube([(s*q, 34.2, 25.1), (s*q*1.1, 35.0, 24.0)], .05, 6, 'grey') for q in (1.5, 2.4)]


def tower(out):
    LAMPS.clear()
    for f in (foot, prow, hoods, compass, lookouts, ring, spotting): f(out)
