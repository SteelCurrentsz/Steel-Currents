"""Steel Currents: Naval Battles. The Kuznetsov's flight deck as it is painted, and her two lifts, for client/js/render/supercarrier.js.

  python3 build/ships/kuznetsov_deck.py [picture.png]

Her outline, her ramp and her lift wells are kuznetsov.py's own; the paint is laid out off photographs of her under way
(her two take-off tracks, the landing strip seven degrees off her line, its wires, her helicopters' circles), drawn here line by line.
Writes client/js/render/kuznetsovDeck.data.js."""
import sys, os, io, json, base64, math, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run  # noqa: F401  (Blender's modules first)
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter, zoom
import kuznetsov as K
from kuznetsov_lines import *  # noqa: F401,F403

FD = K.FD; yd = K.yd; Z0, WL = -151.5, 303.0; X0, HL = -35.5, 76.5; W, H, S = 4096, 1034, 2; k = W*S/WL; w, h = W*S, H*S; HL = h/k
rng = np.random.default_rng(63); lerp = lambda a, b, t: a+(b-a)*t; at = lambda x, z: ((z-Z0)*k, (x-X0)*k)
soft = lambda sx, sy, a: (lambda q: a*(q/np.abs(q).max()))(zoom(gaussian_filter(rng.standard_normal((h//8+2, w//8+2)), (sx*k/8, sy*k/8)), 8, order=1)[:h, :w])      # a cloudy tone, sx metres across her and sy along her
img = np.zeros((h, w, 3), np.float32); hgt = np.zeros((h, w), np.float32); zz = Z0+(np.arange(w)+.5)/k; xx = X0+(np.arange(h)+.5)/k; ZZ, XX = np.meshgrid(zz, xx)
CL = lambda z: lerp(5.0, 24.1, (z+150)/154.5); LEAN = (24.1-5.0)/154.5                                     # the middle line of her landing strip
LIFTS = [(x, z) for x, z in K.LFT]; onlift = np.zeros((h, w), bool)
for lx, lz in LIFTS: onlift |= (np.abs(ZZ-lz) < K.LD) & (XX < lx+K.LW)


class Spot:
    """A mask, and only the part of the picture it touches."""
    def __init__(s, a, box): s.a, s.box = a, box
    def __mul__(s, q): return Spot(s.a*(q[s.box] if isinstance(q, np.ndarray) else q), s.box)
    __rmul__ = __mul__


def spot(m, blur):
    b = m.getbbox() or (0, 0, 1, 1); g = int(blur*3)+2; b = (max(0, b[0]-g), max(0, b[1]-g), min(w, b[2]+g), min(h, b[3]+g)); q = m.crop(b)
    return Spot(np.asarray(q.filter(ImageFilter.GaussianBlur(blur)) if blur else q, np.float32)/255, (slice(b[1], b[3]), slice(b[0], b[2])))


def mask(draw, blur=.35): m = Image.new('L', (w, h)); draw(ImageDraw.Draw(m)); return spot(m, blur*S)
def add(to, m, by): to[m.box] += m.a*by if to.ndim == 2 else m.a[..., None]*by
def lay(m, col, a=1.0): q = (m.a*a)[..., None]; img[m.box] = img[m.box]*(1-q)+np.array(col, np.float32)*q
def line(d, pts, wd): d.line([at(*p) for p in pts], fill=255, width=max(1, round(wd*k)), joint='curve')


def dashes(d, pts, wd, on, off, start=0.0):
    """A broken line along points (x, z)."""
    s = -start; seg = []
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0]-a[0], b[1]-a[1]); n = max(1, int(L/.25))
        for i in range(n):
            q = s+L*(i+.5)/n
            if q % (on+off) < on and q > 0: seg.append(((lerp(a[0], b[0], i/n), lerp(a[1], b[1], i/n)), (lerp(a[0], b[0], (i+1.15)/n), lerp(a[1], b[1], (i+1.15)/n))))
        s += L
    for p in seg: line(d, p, wd)


def ring(d, x, z, r, wd): c = at(x, z); d.ellipse([c[0]-r*k, c[1]-r*k, c[0]+r*k, c[1]+r*k], outline=255, width=round(wd*k))
def disc(d, x, z, r): c = at(x, z); d.ellipse([c[0]-r*k, c[1]-r*k, c[0]+r*k, c[1]+r*k], fill=255)


FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(s, x, z, size, turn=0):
    """Figures `size` metres high, read from her port side (the picture is seen from below: so they are drawn turned over)."""
    f = ImageFont.truetype(FONT, round(size*k*1.35)); b = f.getbbox(s); t = Image.new('L', (b[2]-b[0]+8, b[3]-b[1]+8)); ImageDraw.Draw(t).text((4-b[0], 4-b[1]), s, 255, font=f)
    t = t.transpose(Image.FLIP_LEFT_RIGHT); t = t.rotate(turn, expand=True) if turn else t; m = Image.new('L', (w, h)); c = at(x, z); m.paste(t, (round(c[0]-t.width/2), round(c[1]-t.height/2))); return spot(m, 0)


# ---- her steel: plates, their welds, the tie-downs -----------------------------------------------------------------------------------------------------------------------
base = np.array([88, 87, 86], np.float32); img[:] = base; tone = soft(5, 14, 7)+soft(1.2, 2.6, 5)+soft(.35, .5, 3)+soft(.5, 22, 4)
PL, PW = 12.0, 3.0; ix = np.floor((XX-X0)/PW).astype(int); off = rng.uniform(0, 1, 80)[ix]; iz = np.floor((ZZ-Z0)/PL+off).astype(int); tone += (rng.standard_normal((80, 80))*1.1)[ix, iz]
fz = ((ZZ-Z0)/PL+off)%1*PL; fx = ((XX-X0)/PW)%1*PW; dz = np.minimum(fz, PL-fz); dx = np.minimum(fx, PW-fx); weld = np.maximum(np.clip(1-dz/.07, 0, 1), np.clip(1-dx/.07, 0, 1)); hgt += weld*.022; tone -= weld*6
tz = (ZZ-1.2)%3.0-1.5; tx = (XX-.6)%2.4-1.2; r = np.hypot(tz, tx); tie = np.clip((.17-r)/.05, 0, 1); hgt -= tie*.05; tone -= tie*22; tone += np.clip(1-np.abs(r-.21)/.05, 0, 1)*6                                  # the sunk cups she lashes her aircraft to
strip_ = np.abs(XX-CL(ZZ)) < 13.0; tone -= strip_*9.0*np.clip((30-ZZ)/40, 0, 1)                                             # her landing strip, darker, freshly coated
# where wheels have run: rubber down the strip, up both tracks, about her lifts
wh = np.zeros((h, w), np.float32)
for o in rng.normal(0, 2.6, 46): a = rng.uniform(-128, -88); b = a+rng.uniform(14, 62); q = mask(lambda d: line(d, [(CL(a)+o, a), (CL(b)+o*.8, b)], rng.uniform(.18, .42)), 2); add(wh, q*np.clip((b-ZZ)/(b-a), 0, 1), rng.uniform(.16, .4))
T1 = [(-.9, 147), (-1.5, 133.4), (-3.7, 118.6), (-6.0, 102.5), (-8.8, 78.2), (-11.3, 53.6), (-13.7, 34.1)]; T2 = [(.6, 147), (.3, 135.1), (1.7, 124.6), (3.9, 100.7), (7.2, 81.9), (9.5, 59.5), (11.4, 40.3), (15.5, -.7)]
for tr in (T1, T2):
    for o in (-2.1, 2.1, -.3, .3): add(wh, mask(lambda d: line(d, [(x+o, z) for x, z in tr], .4), 3), .16)
for lx, lz in LIFTS:
    for _ in range(9): a = rng.uniform(-6, 6); c = rng.uniform(-14, 14); add(wh, mask(lambda d: line(d, [(lx-4, lz+a), (lx+9, lz+a+c*.2), (lx+19, lz+a+c*.8), (lx+27, lz+a+c*1.6)], .32), 2), rng.uniform(.08, .2))
tone -= np.clip(wh, 0, .8)*34
# scorched aft of each blast shield, oil where aircraft stand
sp = np.zeros((h, w), np.float32)
for _ in range(70): add(sp, mask(lambda d: disc(d, rng.uniform(-17, 30), rng.uniform(-145, 60), rng.uniform(.08, .42)), 2), rng.uniform(.1, .5))
tone -= np.clip(sp, 0, .6)*26
img += tone[..., None]; img += soft(3, 7, 3.0)[..., None]*np.array([1, .25, -.8], np.float32)      # a little brown in it, as it weathers

# ---- her paint ------------------------------------------------------------------------------------------------------------------------------------------------------------
wear = np.clip(.93+soft(.07, .1, .42)+soft(1.6, 5, .24)-np.clip(wh, 0, .6)*.55, .28, 1)
WH, YE, RE, OR = (206, 206, 200), (190, 150, 52), (150, 52, 42), (196, 118, 44)
lay(mask(lambda d: d.polygon([at(-16, 145.9), at(16, 145.9), at(16, 152), at(-16, 152)], fill=255))*wear, WH)                                              # the white lip of her ramp
for tr in (T1, T2): lay(mask(lambda d: dashes(d, tr, .62, 3.0, 3.0, 1.4))*wear, YE)
lay(mask(lambda d: dashes(d, [(CL(z), z) for z in (-146.5, 46.0)], .62, 3.0, 2.7))*wear, WH)
for o, a, b in ((-12.2, -146.4, -48.0), (12.2, -146.4, -60.0)): lay(mask(lambda d: line(d, [(CL(a)+o, a), (CL(b)+o, b)], .95))*wear, WH)
lay(mask(lambda d: dashes(d, [(CL(z)+12.2, z) for z in (-58, -46)], .95, 3.6, 1.8))*wear, WH); lay(mask(lambda d: dashes(d, [(CL(z)-12.2, z) for z in (-46, 2)], .3, 1.5, 1.5))*wear, WH)
lay(mask(lambda d: line(d, [(CL(-147)-12.7, -147.3), (CL(-147)+12.7, -147.3)], 1.5))*wear, WH)                                                             # the threshold, at her stern
lay(mask(lambda d: [line(d, [(CL(-141)+q-.5*math.copysign(1, q)*0, -144.6), (CL(-134)+q, -137.6)], .8) for q in (-9.6, -7.4, -5.2, 5.2, 7.4, 9.6)])*wear, WH)
CI = [(7.1, 81.4, '2'), (9.1, 57.3, '3'), (28.6, 38.8, '4'), (27.6, 15.1, '5'), (25.8, -9.2, '6'), (24.6, -34.5, '7'), (28.0, -85.4, '8'), (12.3, -113.2, '9'), (10.8, -137.6, '10')]
for x, z, n in CI:
    lay(mask(lambda d: disc(d, x, z, 4.0)), (74, 74, 74), .55); lay(mask(lambda d: (ring(d, x, z, 4.05, .42), line(d, [(x+4, z), (x+5.2, z)], .3), line(d, [(x-4, z), (x-5.2, z)], .3)))*wear, WH); lay(text(n, x, z, 2.3)*wear, WH)
lay(mask(lambda d: disc(d, 10.7, -91.1, 3.9))*wear, WH, .94); lay(mask(lambda d: ring(d, 10.7, -91.1, 2.6, .18)), (96, 96, 96), .8)                              # the white disc her pilots aim for
lay(mask(lambda d: (ring(d, 5.2, -126.3, 6.5, .5), ring(d, 5.2, -126.3, 3.2, .3), line(d, [(5.2-1.6, -126.3), (5.2+1.6, -126.3)], .4), line(d, [(5.2, -127.9), (5.2, -124.7)], .4)))*wear, OR)
lay(mask(lambda d: (ring(d, -12.0, -126.0, 5.6, .42), ring(d, -12.0, -126.0, 2.4, .3)))*wear, WH); lay(text('1', -12.0, -126.0, 2.3)*wear, WH)
# the red line nobody stands over: from her forward lift round to abreast her island, then aft
R_ = [(-9.4, 31.4), (-8.2, 28.6), (-4.4, 16.0), (.2, -.5), (1.6, -8), (1.9, -20), (.6, -46), (-9.4, -140)]
lay(mask(lambda d: dashes(d, R_, .42, 4.6, 1.0))*wear, RE); lay(mask(lambda d: line(d, [(x-.7, z) for x, z in R_], .13))*wear, WH, .8)
lay(mask(lambda d: line(d, [(29.5, -44), (20.8, -60), (20.8, -60.1)], .3))*wear, OR); lay(mask(lambda d: line(d, [(23.3, -42.1), (24.6, -58.2)], .42))*wear, YE)
# her parking places abreast the island: a T for each aeroplane's nose wheel and the line in to it
for i in range(7):
    z = 4-i*10.2; lay(mask(lambda d: (line(d, [(-15.4, z), (-4.6, z+7.4)], .17), line(d, [(-15.9, z-1.1), (-14.9, z+1.1)], .17), line(d, [(-10.6, z+2.1), (-9.4, z+5.3)], .15)))*wear, YE, .92); lay(text(str(11+i), -17.0, z+2.2, .95)*wear, YE)
for i in range(2): z = -98-i*11.0; lay(mask(lambda d: (line(d, [(-24.6+i*1.4, z), (-14.2+i*.6, z+6.6)], .17), line(d, [(-25.0+i*1.4, z-1), (-24.0+i*1.4, z+1)], .17)))*wear, YE, .9)
# her take-off places: chocks that rise out of her deck, the shield behind each (three plates that hinge up), their yellow and black edges
SHIELDS = [((-12.0, 47.0), T1), ((10.7, 47.0), T2), ((15.6, -1.0), T2)]
for (cx, cz), tr in SHIELDS:
    a = math.atan2(tr[4][0]-tr[5][0], tr[4][1]-tr[5][1]); c, s = math.cos(a), math.sin(a); P_ = lambda u, v: (cx+u*c+v*s, cz-u*s+v*c)
    box = lambda d, u0, u1, v0, v1: d.polygon([at(*P_(u, v)) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))], fill=255)
    m = mask(lambda d: [box(d, -5.4+i*3.65, -5.4+i*3.65+3.5, -17.6, -13.2) for i in range(3)]); lay(m, (72, 71, 72), .85); add(hgt, m, .05); e = mask(lambda d: [box(d, -5.4+i*3.65+.2, -5.4+i*3.65+3.3, v, v+.12) for i in range(3) for v in np.arange(-17.2, -13.4, .55)], .2); add(hgt, e, -.03); add(img, e, -12)
    m = mask(lambda d: [box(d, -5.7+q*.76, -5.7+q*.76+.38, v, v+.42) for q in range(15) for v in (-18.2, -13.0)]); lay(m*wear, YE)
    m = mask(lambda d: [box(d, u-.42, u+.42, -.55, .55) for u in (-2.2, 2.2)]); lay(m, (54, 54, 55), .9); add(hgt, m, .04); lay(mask(lambda d: [box(d, u-.62, u+.62, v, v+.16) for u in (-2.2, 2.2) for v in (-.85, .7)])*wear, RE)
    lay(mask(lambda d: (line(d, [P_(-3.6, 0), P_(-1.0, 0)], .3), line(d, [P_(1.0, 0), P_(3.6, 0)], .3), line(d, [P_(0, -3), P_(0, 4)], .3)))*wear, WH)
# the lids over her anti-ship missiles, forward: their borders
for x, z in K.GRANIT: lay(mask(lambda d: d.rectangle([*at(x-1.35, z-2.05), *at(x+1.35, z+2.05)], outline=255, width=round(.13*k)))*wear, RE, .75)
# her four wires, across the strip at a right angle, and the plates their sheaves are in
for z in (-68.0, -79.4, -91.8, -104.6):
    a = [(CL(z)-13.4, z+13.4*LEAN), (CL(z)+13.4, z-13.4*LEAN)]; m = mask(lambda d: line(d, a, .075), .2); lay(m, (34, 34, 35), .95); add(hgt, m, .09); m = mask(lambda d: line(d, [(p, q-.35) for p, q in a], .05), .2); add(img, m, -16)
    for (x, q), o in zip(a, (-1, 1)): m = mask(lambda d: d.rectangle([*at(x-.9, q-.9), *at(x+.9, q+.9)], fill=255)); lay(m, (60, 60, 62), .8); add(hgt, m, .035); lay(mask(lambda d: d.rectangle([*at(x-.9, q-.9), *at(x+.9, q+.9)], outline=255, width=round(.12*k)))*wear, YE)
    lay(mask(lambda d: [line(d, [(CL(z)+u, z-u*LEAN-1.2), (CL(z)+u, z-u*LEAN-.5)], .16) for u in np.arange(-12, 12.1, 2.4)])*wear, WH, .5)
# lights let into her deck down the strip and up the tracks
for z in np.arange(-144, 44, 6.0): m = mask(lambda d: [disc(d, CL(z)+o, z, .15) for o in ((-11.4, 11.4) if z < -48 else (0,))]); lay(m, (206, 196, 150)); add(hgt, m, .05)
for tr in (T1, T2):
    for a, b in zip(tr, tr[1:]): m = mask(lambda d: [disc(d, lerp(a[0], b[0], t)+.75, lerp(a[1], b[1], t), .13) for t in (.2, .7)]); lay(m, (196, 186, 140)); add(hgt, m, .05)
# hoses and fuelling points let in along her edges, small hatches, gratings in the scuppers
for z in np.arange(-138, 140, 11.5):
    for x, s in ((K.PO(z)-1.3, 1), (-K.SO(z)+1.3, -1)):
        if s < 0 and -92 < z < 34 or abs(x) < 4: continue
        m = mask(lambda d: d.rectangle([*at(x-.42, z-.55), *at(x+.42, z+.55)], fill=255)); lay(m, (62, 62, 63), .8); add(hgt, m, .04); lay(mask(lambda d: d.rectangle([*at(x-.5, z-.63), *at(x+.5, z+.63)], outline=255, width=round(.1*k)))*wear, RE if int(z) % 2 else YE, .9)
        m = mask(lambda d: [line(d, [(x+s*.62, z+3+q*.18), (x+s*.95, z+3+q*.18)], .07) for q in range(16)], .2); add(img, m, -26); add(hgt, m, -.03)
for x, z in ((-12, 66), (13, 70), (-4, 30), (5, 24), (-9, -92), (-22, -104), (1, 60), (-12, 100), (11, 100), (30, -20), (31, -52), (17.5, 52)): m = mask(lambda d: d.rounded_rectangle([*at(x-.5, z-.7), *at(x+.5, z+.7)], .2*k, fill=255)); lay(m, (70, 70, 71), .8); add(hgt, m, .04); e = mask(lambda d: d.rounded_rectangle([*at(x-.5, z-.7), *at(x+.5, z+.7)], .2*k, outline=255, width=round(.06*k)), .2); add(img, e, -24)
# her lifts: a joint round each, stripes at the edge, its own plates and the outline an aeroplane stands in
for i, (lx, lz) in enumerate(LIFTS):
    xi = lx+K.LW; o = [(xi, lz-K.LD), (xi, lz+K.LD)]
    e = mask(lambda d: (line(d, o, .16), *[line(d, [(xi, lz+q*K.LD), (-36, lz+q*K.LD)], .16) for q in (-1, 1)]), .2); lay(e, (24, 24, 25), .95); add(hgt, e, -.06)
    m = mask(lambda d: [d.polygon([at(xi+.25, z), at(xi+.25, z+.5), at(xi+.85, z+.9), at(xi+.85, z+.4)], fill=255) for z in np.arange(lz-K.LD, lz+K.LD-.5, 1.0)]); lay(m*wear, YE); lay(mask(lambda d: [d.polygon([at(xi-.85, z), at(xi-.85, z+.5), at(xi-.25, z+.9), at(xi-.25, z+.4)], fill=255) for z in np.arange(lz-K.LD+.2, lz+K.LD-.8, 1.0)])*wear, RE)
    lay(mask(lambda d: (line(d, [(lx-6.4, lz), (lx+6.6, lz)], .22), line(d, [(lx, lz-8.4), (lx, lz+8.4)], .22), ring(d, lx, lz, 2.4, .26), line(d, [(-K.SO(lz)+.7, lz-K.LD+.5), (-K.SO(lz)+.7, lz+K.LD-.5)], .24)))*wear, YE); lay(text(str(i+1), lx+4.6, lz+5.4, 2.6)*wear, WH)

img = np.clip(img, 14, 236); hgt = gaussian_filter(hgt, .7)
pic = Image.fromarray(img.astype(np.uint8)).resize((W, H), Image.LANCZOS)
# the lie of her deck: welds, cups, wires and plates, and her ramp's own slope
gx = np.gradient(hgt, 1/k, axis=0); gz = np.gradient(hgt, 1/k, axis=1)+(2*.0022*np.clip(zz-100, 0, None))[None, :]; N = np.stack([-gx*.8, np.ones_like(gx), -gz], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)
nrm = Image.fromarray((np.clip(N*.5+.5, 0, 1)*255+.5).astype(np.uint8)).resize((3072, round(3072*H/W)), Image.LANCZOS)
if len(sys.argv) > 1: pic.save(sys.argv[1]); nrm.save(sys.argv[1].replace('.png', '-nrm.png'))
def uri(im, q): b = io.BytesIO(); im.save(b, 'JPEG', quality=q, subsampling=0, optimize=True); print(im.size, len(b.getvalue())); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
b64 = lambda a, t: base64.b64encode(np.asarray(a).astype(t).tobytes()).decode()

# ---- its faces, and her lifts --------------------------------------------------------------------------------------------------------------------------------------------
zs = K.zlist(); pts = []; dy = []; tri = []
for z in zs: pts += [(round(K.PO(z)*100), round(z*100)), (round(K.SX(z)*100), round(z*100))]; dy += [round((yd(z)-FD)*1000)]*2
for i in range(len(zs)-1): a = 2*i; tri += [a, a+1, a+2, a+1, a+3, a+2]
def up(p, t):
    """Every face looking up."""
    o = []
    for a, b, c in zip(*[iter(t)]*3): n = (p[b][1]-p[a][1])*(p[c][0]-p[a][0])-(p[b][0]-p[a][0])*(p[c][1]-p[a][1]); o += [a, b, c] if n > 0 else [a, c, b]
    return o
tri = up(pts, tri); lifts = []
for lx, lz in LIFTS:
    g = .06; xi = lx+K.LW-g; qs = [lz-K.LD+g+(2*K.LD-2*g)*i/8 for i in range(9)]; tp = []; tt = []
    for z in qs: tp += [(round((xi-lx)*100), round((z-lz)*100)), (round((-K.SO(z)-lx)*100), round((z-lz)*100))]
    for i in range(8): a = 2*i; tt += [a, a+1, a+2, a+1, a+3, a+2]
    o = [(xi-lx, z-lz) for z in qs]+[(-K.SO(z)-lx, z-lz) for z in qs[::-1]]                    # round its edge
    P, NN, C, T = [], [], [], []; steel, dark, yel = (107, 109, 115), (62, 64, 68), (150, 122, 50)
    def quad(q, col):
        a, b, c = (np.array(v, float) for v in q[:3]); n = np.cross(b-a, c-a); n /= np.linalg.norm(n) or 1; i = len(P); P.extend(q); NN.extend([n]*4); C.extend([col]*4); T.extend([i, i+1, i+2, i, i+2, i+3])
    D_ = -.95
    for (xa, za), (xb, zb) in zip(o, o[1:]+o[:1]):
        for y0, y1, c, p in ((-.16, 0, dark, 0), (-.62, -.16, steel, .03), (D_, -.62, dark, .0)): quad([(xa, y0, za), (xb, y0, zb), (xb, y1, zb), (xa, y1, za)], c)
    for i in range(8): z0, z1 = qs[i]-lz, qs[i+1]-lz; quad([(xi-lx, -.5, z0), (xi-lx, -.5, z1), (-K.SO(qs[i+1])-lx, -.5, z1), (-K.SO(qs[i])-lx, -.5, z0)], dark)
    n = len(P); buf = struct.pack('<II', n | 0xC0000000, len(T)//3)+np.round(np.array(P)*100).astype('<i2').tobytes()+np.round(np.array(NN)*127).astype('i1').tobytes()+np.array(C, 'u1').tobytes(); buf += b'\0'*(len(buf) % 2)+np.array(T, '<u2').tobytes()
    lifts.append(dict(x=lx, z=lz, y=FD, hw=K.LW, hd=K.LD, piece=base64.b64encode(buf).decode(), top=dict(pts=b64(tp, '<i2'), tri=b64(up(tp, tt), '<u2'))))
marks = dict(y=FD, x0=X0, z0=Z0, w=WL, h=round(HL, 4), pts=b64(pts, '<i2'), tri=b64(tri, '<u4'), dy=b64(dy, '<i2'), pic=uri(pic, 90), nrm=uri(nrm, 86))
cells = dict(granit=[[x, round(yd(z)+.03, 3), z] for x, z in K.GRANIT], kinzhal=[[round(x, 3), y, z] for x, y, z in K.KINZ])
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../client/js/render/kuznetsovDeck.data.js')
open(p, 'w').write("// Generated by build/ships/kuznetsov_deck.py: the Kuznetsov's flight deck, drawn for the game.\n// Do not hand-edit -- regenerate it.\n"
                   "// Her flight deck's faces and its picture (see supercarrier.js).\nexport const DECK_MARKS = "+json.dumps(marks)+";\n// Her two lifts, each about its own middle, top at y = 0.\nexport const LIFTS = "+json.dumps(lifts)+";\n"
                   "// The hatches of her missiles, [x, y, z].\nexport const CELLS = "+json.dumps(cells)+";\n"); print('wrote', os.path.getsize(p), len(pts), 'points')
