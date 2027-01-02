"""Steel Currents: Naval Battles. The Charles de Gaulle's flight deck as it is painted, and her two lifts, for client/js/render/supercarrier.js.

  python3 build/ships/cdg_deck.py [picture.png]

Her outline and her lift wells are cdg.py's own. What is painted where was read off the owner's four pictures of her, each laid flat on the plane of her deck (2 Jan 2027). Nothing stands on it. Writes client/js/render/cdgDeck.data.js."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from superdeck import *
import cdg as N

CL = lambda z: 11.2+.1147*z; D = Deck(N.B, -134.0, 268.0, -35.5, 76.0, 91, CL); X = lambda u, z: (CL(z)+u, z-u*.1147); OR = (186, 112, 58)
CATS = [((6.1, 54), (-.8, 126)), ((23.4, -18), (21.2, 57))]
D.ground(CATS, [[(-16, 12), (-4, 30), (6, 48)], [(-16, -60), (6, -40), (22, -24)], [(-9, 10), (-10, 54), (-13, 84)]])
# two coats: a dark one on her landing strip and down her starboard side, a bluer, paler one round them
def tint(q, mul, add, blur=2.0): m = D.mask(lambda d: D.poly(d, q), blur); a = m.a[..., None]; I = D.img[m.box]; D.img[m.box] = I*(1-a)+(I*mul+np.array(add, np.float32))*a
D.img[:] = D.img*.9+np.array([14, 21, 28], np.float32)
tint([X(13.1, -131), X(13.1, 59), X(-13, 59), X(-13, -131)], .72, (4, 5, 7)); tint([X(10.8, -12), X(10.8, 59), X(-10.5, 59), X(-10.5, -12)], .86, (0, 0, 1))
tint([(-36, -131), X(-13, -131), X(-13, 46), (-2, 48), (-6, 127), (-36, 127)], .84, (2, 3, 4)); tint([(4.4, 46), (1.3, 48), (-4.0, 127), (-2.2, 127)], 1.08, (6, 7, 9), 6)
for x, z in ((x, z) for x in np.arange(-32, 36, 2.9) for z in np.arange(-129, 131, 4.35)): m = D.mask(lambda d: D.disc(d, x+(z % 2)*.6, z, .5), 5); D.add(D.img, m, -7.0)
# her strip: a pair of lines down each side with blocks between them, the line up its middle, a line across either end and one at her lifts, the hatched ground before it
L = lambda q, w, c=WH, a=.95: D.paint(lambda d: D.line(d, q, w), c, a)
for u in (13.1, 10.8, -10.5, -13.0): L([X(u, -129.6), X(u, 60)], .5)
L([X(0, -129.6), X(0, 60)], .85)
for u, zs in ((11.95, (-111.5, -87.5, -62, -38, 9.8, 35.6)), (-11.75, (-109.5, -84.8, -59.5, -35.3, 13.4, 39.4))): [D.paint(lambda d: D.poly(d, [X(u+a*1.5, z+b*2.75) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]), WH, .92) for z in zs]
for u, z in ((11.8, -15.2), (-12.1, -12.0)): D.paint(lambda d: D.poly(d, [X(u+a*2.0, z+b*2.9) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]), WH, .95)
L([(20.4, -16.0), (-2.9, -12.9)], 1.2); L([X(13.6, 60), X(-13.4, 60)], 1.1); L([(9.6, -130.2), (-17.2, -128.9)], .8)
P0, P1, P2 = (18.2, -15.4), (-.2, -12.6), (11.9, 9.6); mid = (9.5, -14.3); L([P0, P2], .5); L([P1, P2], .5)
for A_, s in ((P0, 1), (P1, -1)):
    for i in range(1, 26):                                                                  # a herring-bone, each bar from the middle line back to the edge
        t = i/26; a = (lerp(mid[0], P2[0], t), lerp(mid[1], P2[1], t)); k = max(0, t-.16)/1.0; b = (lerp(A_[0], P2[0], k), lerp(A_[1], P2[1], k)); L([a, b], .3, WH, .8)
# her lifts, and the ground round them, in yellow and black; two small squares the same
def stripes(q, w, lean, clip):
    "slanting bars over what clip draws"
    m = Image.new('L', (D.w, D.h)); clip(ImageDraw.Draw(m)); b = Image.new('L', (D.w, D.h)); d = ImageDraw.Draw(b); x0, z0, x1, z1 = q; h = x1-x0
    for z in np.arange(z0-abs(lean)*h, z1+abs(lean)*h, 2*w): D.poly(d, [(x0, z), (x0, z+w), (x1, z+w+lean*h), (x1, z+lean*h)])
    from PIL import ImageChops; D.lay(D.spot(m, .7), (36, 37, 38), .9); D.lay(D.spot(ImageChops.multiply(m, b), .7)*D.wear, (150, 134, 66), .95)
for cx, lz, hw, hd in N.LFT:
    xi = cx+hw; stripes((-34, lz-hd-2, xi+2.3, lz+hd+2), .8, -1.0, lambda d: D.poly(d, [(-34, lz-hd-1.9), (xi+2.1, lz-hd-1.9), (xi+2.1, lz+hd+1.9), (-34, lz+hd+1.9)])); stripes((-34, lz-hd, xi, lz+hd), .5, 1.0, lambda d: D.poly(d, [(-34, lz-hd), (xi, lz-hd), (xi, lz+hd), (-34, lz+hd)]))
    e = D.mask(lambda d: (D.line(d, [(xi, lz-hd), (xi, lz+hd)], .18), *[D.line(d, [(xi, lz+q*hd), (-36, lz+q*hd)], .18) for q in (-1, 1)]), .2); D.lay(e, (20, 20, 21), .95); D.add(D.hgt, e, -.06)
for x0, z0, x1, z1 in ((-19.2, 71.0, -14.1, 78.8), (-18.6, -35.6, -13.8, -28.6)): stripes((x0, z0, x1, z1), .75, 1.0, lambda d: (D.poly(d, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]), D.poly(d, [(x0+.95, z0+.95), (x1-.95, z0+.95), (x1-.95, z1-.95), (x0+.95, z1-.95)], 0)))
# the lines nobody stands over, red and white by turns; the box that joins them; where her jets' wheels stop, on the one to her bow
def foul(q, w): D.paint(lambda d: D.dashes(d, q, w, 1.45, 1.45), RE); D.paint(lambda d: D.dashes(d, q, w, 1.45, 1.45, -1.45), WH)
foul([(-19.9, -116), (-13.0, -59), (-5.6, 0), (.5, 43), (3.2, 61), (9.5, 100), (13.0, 123)], .6); foul([(-4.0, 42), (12.1, 43.4), (12.4, 48.6), (-4.2, 46.9)], .48); foul([(-4.1, 46.9), (-4.5, 54), (-9.9, 129.3)], .5)
for z, x in ((66, -2.7), (86.8, -5.6), (103, -4.9), (121.6, -7.2)): L([(x, z), (x-4.7, z)], .42); L([(x-4.7, z-.75), (x-4.7, z+.75)], .42)
for x, z in ((14.9, 56.2), (16.2, 25.8), (3.6, -36.6), (2.4, -53), (8.0, -48.6), (5.2, -70.2), (-.3, -119.6), (-2.4, -97)): L([(x+1.9, z-.22), (x-1.9, z+.22)], .34, WH, .6)
D.paint(lambda d: D.dashes(d, [(4.8, -52), (6.1, -17), (7.6, 2), (11.0, 35), (13.4, 60), (15.7, 84)], .44, 1.5, 1.75), OR); D.paint(lambda d: D.dashes(d, [(-7.7, 8), (-9.4, 40), (-10.5, 54), (-12.8, 80), (-15.4, 109)], .32, 1.3, 1.9), OR, .85)
# her catapults: the slot and its plates, a pale mark where the shuttle stops, the shield behind in its own recess
for (a, b), sh in zip(CATS, (13.5, 13.0)):
    l = math.atan2(b[0]-a[0], b[1]-a[1]); n = math.dist(a, b); F = D.frame(a, l); R = lambda d, u0, u1, v0, v1: D.poly(d, [F(u0, v0), F(u1, v0), F(u1, v1), F(u0, v1)])
    m = D.mask(lambda d: R(d, -.8, .8, -2, n)); D.lay(m, (72, 76, 82), .75); D.add(D.hgt, m, .02); e = D.mask(lambda d: [R(d, q-.04, q+.04, -2, n) for q in (-.8, .8)]+[R(d, -.8, .8, v, v+.05) for v in np.arange(-2, n, 1.05)], .2); D.add(D.img, e, -26); D.add(D.hgt, e, -.03); m = D.mask(lambda d: R(d, -.09, .09, 0, n-.4), .2); D.lay(m, (18, 18, 20), .97); D.add(D.hgt, m, -.12)
    m = D.mask(lambda d: R(d, -1.7, 1.7, n-4.6, n+1.0), 1); D.lay(m, (54, 58, 64), .75); D.add(D.hgt, m, .02); D.paint(lambda d: D.poly(d, [F(0, n-.2), F(.36, n-1.1), F(0, n-2.0), F(-.36, n-1.1)]), WH, .8)
    hw = 4.6; m = D.mask(lambda d: [R(d, -hw+i*2*hw/5+.06, -hw+(i+1)*2*hw/5-.06, -sh-2.1, -sh+2.1) for i in range(5)]); D.lay(m, (74, 78, 83), .85); D.add(D.hgt, m, .05); e = D.mask(lambda d: [R(d, -hw+i*2*hw/5+.2, -hw+(i+1)*2*hw/5-.2, v, v+.09) for i in range(5) for v in np.arange(-sh-1.8, -sh+1.9, .5)], .2); D.add(D.hgt, e, -.03); D.add(D.img, e, -14)
D.write('cdgDeck.data.js', "the Charles de Gaulle's", 'cdg_deck.py', sys.argv[1] if len(sys.argv) > 1 else None)
