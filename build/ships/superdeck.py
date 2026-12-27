"""Steel Currents: Naval Battles. How a big American carrier's flight deck is painted: the ground both the Nimitz's and the Gerald R. Ford's are drawn on, for client/js/render/supercarrier.js.

Her outline and her lifts are her own (supercv.Big); what is painted where is off photographs of the class from overhead: a dark rough coat scrubbed pale where wheels run, catapult tracks with their covers and grease, the
shields behind them, the slanted landing strip and its wires, the red and white line nobody stands over, her number great at the bow."""
import sys, os, io, json, base64, math, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run  # noqa: F401  (Blender's modules first)
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter, zoom

WH, YE, RE, GR = (204, 204, 198), (188, 150, 56), (150, 50, 42), (70, 71, 72)
lerp = lambda a, b, t: a+(b-a)*t; FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


class Spot:
    """A mask, and only the part of the picture it touches."""
    def __init__(s, a, box): s.a, s.box = a, box
    def __mul__(s, q): return Spot(s.a*(q[s.box] if isinstance(q, np.ndarray) else q), s.box)
    __rmul__ = __mul__


class Deck:
    def __init__(s, big, Z0, WL, X0, HL, seed, strip):
        """strip(z): how far to port the middle of her landing strip is there."""
        s.b, s.Z0, s.WL, s.X0, s.S = big, Z0, WL, X0, 2; s.W, s.H = 4096, round(4096*HL/WL/2)*2; s.k = s.W*s.S/WL; s.w, s.h = s.W*s.S, s.H*s.S; s.HL = s.h/s.k; s.rng = np.random.default_rng(seed); s.CL = strip; s.LEAN = strip(1)-strip(0); s.img = np.zeros((s.h, s.w, 3), np.float32); s.hgt = np.zeros((s.h, s.w), np.float32)
        s.zz = Z0+(np.arange(s.w)+.5)/s.k; s.xx = X0+(np.arange(s.h)+.5)/s.k; s.ZZ, s.XX = np.meshgrid(s.zz, s.xx)
    def at(s, x, z): return ((z-s.Z0)*s.k, (x-s.X0)*s.k)
    def soft(s, sx, sy, a): q = zoom(gaussian_filter(s.rng.standard_normal((s.h//8+2, s.w//8+2)), (sx*s.k/8, sy*s.k/8)), 8, order=1)[:s.h, :s.w]; return a*(q/np.abs(q).max())
    def spot(s, m, blur):
        b = m.getbbox() or (0, 0, 1, 1); g = int(blur*3)+2; b = (max(0, b[0]-g), max(0, b[1]-g), min(s.w, b[2]+g), min(s.h, b[3]+g)); q = m.crop(b); return Spot(np.asarray(q.filter(ImageFilter.GaussianBlur(blur)) if blur else q, np.float32)/255, (slice(b[1], b[3]), slice(b[0], b[2])))
    def mask(s, draw, blur=.35): m = Image.new('L', (s.w, s.h)); draw(ImageDraw.Draw(m)); return s.spot(m, blur*s.S)
    def add(s, to, m, by): to[m.box] += m.a*by if to.ndim == 2 else m.a[..., None]*by
    def lay(s, m, col, a=1.0): q = (m.a*a)[..., None]; s.img[m.box] = s.img[m.box]*(1-q)+np.array(col, np.float32)*q
    def paint(s, draw, col, a=1.0): s.lay(s.mask(draw)*s.wear, col, a)
    def line(s, d, pts, wd): d.line([s.at(*p) for p in pts], fill=255, width=max(1, round(wd*s.k)), joint='curve')
    def poly(s, d, pts, fill=255): d.polygon([s.at(*p) for p in pts], fill=fill)
    def rect(s, d, x, z, hx, hz, wd=None): d.rectangle([*s.at(x-hx, z-hz), *s.at(x+hx, z+hz)], **(dict(fill=255) if wd is None else dict(outline=255, width=max(1, round(wd*s.k)))))
    def ring(s, d, x, z, r, wd): c = s.at(x, z); d.ellipse([c[0]-r*s.k, c[1]-r*s.k, c[0]+r*s.k, c[1]+r*s.k], outline=255, width=round(wd*s.k))
    def disc(s, d, x, z, r): c = s.at(x, z); d.ellipse([c[0]-r*s.k, c[1]-r*s.k, c[0]+r*s.k, c[1]+r*s.k], fill=255)
    def dashes(s, d, pts, wd, on, off, start=0.0):
        t = -start
        for a, b in zip(pts, pts[1:]):
            L = math.hypot(b[0]-a[0], b[1]-a[1]); u = 0.0
            while u < L:
                q = t+u; f = q % (on+off); step = (on-f) if f < on else (on+off-f); e = min(L, u+step+1e-6)
                if f < on and q >= 0: s.line(d, [(lerp(a[0], b[0], u/L), lerp(a[1], b[1], u/L)), (lerp(a[0], b[0], e/L), lerp(a[1], b[1], e/L))], wd)
                u = e
            t += L
    def text(s, q, x, z, size, turn=0):
        """Figures `size` metres high; turn 0 is read from her port side, 90 from ahead of her, 270 from astern. The picture is seen from below, so they are drawn turned over."""
        f = ImageFont.truetype(FONT, round(size*s.k*1.35)); b = f.getbbox(q); t = Image.new('L', (b[2]-b[0]+8, b[3]-b[1]+8)); ImageDraw.Draw(t).text((4-b[0], 4-b[1]), q, 255, font=f); t = t.transpose(Image.FLIP_LEFT_RIGHT); t = t.rotate(turn, expand=True) if turn else t; m = Image.new('L', (s.w, s.h)); c = s.at(x, z); m.paste(t, (round(c[0]-t.width/2), round(c[1]-t.height/2))); return s.spot(m, 0)
    def frame(s, c, a):
        """Metres in a place's own frame: u to port across it, v ahead along it, its line leaning by a."""
        ca, sa = math.cos(a), math.sin(a); return lambda u, v: (c[0]+u*ca+v*sa, c[1]-u*sa+v*ca)

    def ground(s, cats, runs):
        """Her steel and its coat, and where wheels, steam and oil have marked it. runs: paths aircraft are taxied along."""
        ZZ, XX, rng = s.ZZ, s.XX, s.rng; s.img[:] = np.array([84, 84, 84], np.float32); tone = s.soft(5, 14, 7)+s.soft(1.2, 2.6, 6)+s.soft(.35, .5, 3)+s.soft(.5, 22, 5); PL, PW = 12.2, 2.44; ix = np.floor((XX-s.X0)/PW).astype(int); off = rng.uniform(0, 1, 90)[ix]; iz = np.floor((ZZ-s.Z0)/PL+off).astype(int); tone += (rng.standard_normal((90, 90))*1.2)[ix, iz]
        fz = ((ZZ-s.Z0)/PL+off) % 1*PL; fx = ((XX-s.X0)/PW) % 1*PW; dz = np.minimum(fz, PL-fz); dx = np.minimum(fx, PW-fx); weld = np.maximum(np.clip(1-dz/.07, 0, 1), np.clip(1-dx/.07, 0, 1)); s.hgt += weld*.02; tone -= weld*5; tz = (ZZ-1.2) % 2.44-1.22; tx = (XX-.6) % 2.44-1.22; r = np.hypot(tz, tx); a = np.arctan2(tx, tz); tie = np.clip((.17-r)/.05, 0, 1); s.hgt -= tie*.05; tone -= tie*20; tone += np.clip(1-np.abs(r-.21)/.05, 0, 1)*6
        st = np.abs(XX-s.CL(ZZ)) < 12.6; tone -= st*8.0*np.clip((60-ZZ)/70, 0, 1); wh = np.zeros((s.h, s.w), np.float32)
        for o in rng.normal(0, 2.6, 60): a = rng.uniform(-142, -96); b = a+rng.uniform(16, 74); q = s.mask(lambda d: s.line(d, [(s.CL(a)+o, a), (s.CL(b)+o*.8, b)], rng.uniform(.18, .42)), 2); s.add(wh, q*np.clip((b-ZZ)/(b-a), 0, 1), rng.uniform(.16, .4))
        for tr in runs:
            for _ in range(7): j = rng.normal(0, 1.1); [s.add(wh, s.mask(lambda d: s.line(d, [(x+j+o, z+j*.4) for x, z in tr], .3), 3), rng.uniform(.05, .12)) for o in (-1.6, 1.6)]
        tone -= np.clip(wh, 0, .8)*30; tr_ = np.zeros((s.h, s.w), np.float32)
        for (x0, z0), (x1, z1) in cats: s.add(tr_, s.mask(lambda d: s.line(d, [(x0, z0-4), (x1, z1)], 1.7), 14), .7); s.add(tr_, s.mask(lambda d: s.line(d, [(x0, z0-4), (x1, z1)], .7), 3), .5)      # the grease along her catapults
        tone -= np.clip(tr_, 0, 1)*26; sp = np.zeros((s.h, s.w), np.float32)
        for _ in range(90): s.add(sp, s.mask(lambda d: s.disc(d, rng.uniform(-28, 32), rng.uniform(-155, 120), rng.uniform(.08, .42)), 2), rng.uniform(.1, .5))
        tone -= np.clip(sp, 0, .6)*26; s.img += tone[..., None]; s.img += s.soft(3, 7, 4.0)[..., None]*np.array([1, .2, -.9], np.float32); s.wear = np.clip(.93+s.soft(.07, .1, .42)+s.soft(1.6, 5, .24)-np.clip(wh, 0, .6)*.55, .28, 1)

    def catapult(s, a, b, shield, n, panels=6):
        """One of her catapults from a to b: its slot, the cover plates, its painted borders and marks, the shield hinged in the deck `shield` metres abaft."""
        l = math.atan2(b[0]-a[0], b[1]-a[1]); L = math.dist(a, b); F = s.frame(a, l); R = lambda d, u0, u1, v0, v1: s.poly(d, [F(u0, v0), F(u1, v0), F(u1, v1), F(u0, v1)])
        m = s.mask(lambda d: R(d, -.72, .72, -2.0, L)); s.lay(m, (88, 89, 92), .8); s.add(s.hgt, m, .02); e = s.mask(lambda d: [R(d, -.72, .72, v, v+.05) for v in np.arange(-2, L, 1.05)], .2); s.add(s.img, e, -24); s.add(s.hgt, e, -.03); e = s.mask(lambda d: [R(d, q*.72-.04, q*.72+.04, -2.0, L) for q in (-1, 1)], .2); s.add(s.img, e, -30); s.add(s.hgt, e, -.03)
        bo = s.mask(lambda d: [s.disc(d, *F(q*.52, v), .05) for q in (-1, 1) for v in np.arange(-1.6, L, .52)], .2); s.add(s.img, bo, -20); m = s.mask(lambda d: R(d, -.09, .09, 0, L-.4), .2); s.lay(m, (18, 18, 19), .97); s.add(s.hgt, m, -.12)
        s.paint(lambda d: [s.dashes(d, [F(q*1.5, 1), F(q*1.5, L-1)], .16, 2.4, 1.2) for q in (-1, 1)], YE); s.paint(lambda d: [s.line(d, [F(q*8.6, 4), F(q*8.6, L-14)], .2) for q in (-1, 1)] if n < 3 else None, WH, .85); s.paint(lambda d: [R(d, q*1.0-.12, q*1.0+.12, v, v+1.0) for q in (-1, 1) for v in np.arange(L-9, L-.6, 2)], WH)
        m = s.mask(lambda d: R(d, -1.2, 1.2, -1.6, 1.4)); s.lay(m, (62, 62, 64), .8); s.add(s.hgt, m, .03); s.paint(lambda d: (s.line(d, [F(-3.4, 0), F(-1.3, 0)], .22), s.line(d, [F(1.3, 0), F(3.4, 0)], .22), s.line(d, [F(0, -9), F(0, -2.2)], .3)), YE); s.lay(s.text(str(n), *F(2.8, 3.6), 1.5, 270)*s.wear, WH)
        hw = 5.6; pw = 2*hw/panels; v0 = -shield; m = s.mask(lambda d: [R(d, -hw+i*pw+.06, -hw+(i+1)*pw-.06, v0-2.1, v0+2.1) for i in range(panels)]); s.lay(m, (78, 78, 80), .9); s.add(s.hgt, m, .05); e = s.mask(lambda d: [R(d, -hw+i*pw+.2, -hw+(i+1)*pw-.2, v, v+.09) for i in range(panels) for v in np.arange(v0-1.8, v0+1.9, .5)], .2); s.add(s.hgt, e, -.03); s.add(s.img, e, -14); s.add(s.img, s.mask(lambda d: R(d, -hw, hw, v0-14, v0-2.2), 22), -13)
        s.paint(lambda d: [R(d, -hw-.3+q*.8, -hw-.3+q*.8+.4, v, v+.34) for q in range(int((2*hw+.6)/.8)) for v in (v0-2.55, v0+2.2)], YE); s.paint(lambda d: [R(d, q*(hw+.12)-.08, q*(hw+.12)+.08, v0-2.5, v0+2.5) for q in (-1, 1)], RE)

    def strip(s, za, zb, hw, wires, foul, thr):
        """Her landing strip from za forward to zb: borders, middle line, wires across it, the line nobody stands over from foul[0] to foul[1], the threshold's stripes."""
        CL, LN = s.CL, s.LEAN; X = lambda u, z: (CL(z)+u, z-u*LN); s.paint(lambda d: [s.line(d, [X(q*hw, za), X(q*hw, zb)], .9) for q in (-1, 1)], WH); s.paint(lambda d: s.dashes(d, [(CL(z), z) for z in (za, zb+8)], .62, 3.6, 3.0), WH); s.paint(lambda d: [s.dashes(d, [X(q*1.0, za), X(q*1.0, zb)], .12, 1.2, 1.2) for q in (-1, 1)], YE, .8)
        s.paint(lambda d: s.line(d, [X(-hw-.4, za), X(hw+.4, za)], 1.2), WH); s.paint(lambda d: [s.line(d, [X(q, za+.4), X(q, za+thr)], .75) for q in (-9.4, -7.2, -5.0, 5.0, 7.2, 9.4)], WH)
        a, b = foul; u = -hw-1.7; s.paint(lambda d: s.dashes(d, [X(u, a), X(u, b)], .55, 3.0, 3.0), RE); s.paint(lambda d: s.dashes(d, [X(u, a), X(u, b)], .55, 3.0, 3.0, -3.0), WH)
        for i, z in enumerate(wires):
            q = [X(-hw-2.6, z), X(hw+1.4, z)]; m = s.mask(lambda d: s.line(d, q, .08), .2); s.lay(m, (32, 32, 33), .95); s.add(s.hgt, m, .09); s.add(s.img, s.mask(lambda d: s.line(d, [(x, v-.35) for x, v in q], .05), .2), -16)
            for x, v in q: m = s.mask(lambda d: s.rect(d, x, v, .95, .95)); s.lay(m, (58, 58, 60), .85); s.add(s.hgt, m, .035); s.paint(lambda d: s.rect(d, x, v, .95, .95, .12), YE)
            s.paint(lambda d: [s.line(d, [X(o, z-1.3), X(o, z-.5)], .16) for o in np.arange(-hw+1, hw, 2.4)], WH, .5); m = s.mask(lambda d: [s.rect(d, *X(o, z), .3, .5) for o in (-7.5, -4, 0, 4, 7.5)]); s.lay(m, (60, 60, 62), .7); s.add(s.hgt, m, .03)
        for z in np.arange(za+3, zb, 6.0): m = s.mask(lambda d: [s.disc(d, *X(o, z), .15) for o in (-hw+1.1, 0, hw-1.1)]); s.lay(m, (206, 196, 150)); s.add(s.hgt, m, .05)

    def heli(s, x, z, n, r=4.2):
        s.lay(s.mask(lambda d: s.disc(d, x, z, r-.2)), GR, .4); s.paint(lambda d: (s.ring(d, x, z, r, .3), s.line(d, [(x-.8, z), (x+.8, z)], .3), s.line(d, [(x, z-.8), (x, z+.8)], .3)), WH); s.lay(s.text(n, x+2.2, z-2.0, 1.3)*s.wear, WH)

    def lifts(s, borders=True):
        """A joint round each lift, red and yellow stripes along it, its number, the outline an aeroplane stands in."""
        for i, (cx, lz, hw, hd) in enumerate(s.b.LFT):
            sg = 1 if cx > 0 else -1; xi = sg*(abs(cx)-hw); e = s.mask(lambda d: (s.line(d, [(xi, lz-hd), (xi, lz+hd)], .16), *[s.line(d, [(xi, lz+q*hd), (sg*42, lz+q*hd)], .16) for q in (-1, 1)]), .2); s.lay(e, (24, 24, 25), .95); s.add(s.hgt, e, -.06)
            s.paint(lambda d: [s.poly(d, [(xi-sg*.25, z), (xi-sg*.25, z+.5), (xi-sg*.85, z+.9), (xi-sg*.85, z+.4)]) for z in np.arange(lz-hd, lz+hd-.5, 1.0)], RE); s.paint(lambda d: [s.poly(d, [(xi-sg*.25, z+.5), (xi-sg*.25, z+1), (xi-sg*.85, z+1.4), (xi-sg*.85, z+.9)]) for z in np.arange(lz-hd, lz+hd-1, 1.0)], WH)
            xo = sg*(s.b.out(sg, lz)-.7); s.paint(lambda d: (s.line(d, [(xi+sg*1.0, lz-hd+.6), (xo, lz-hd+.6), (xo, lz+hd-.6), (xi+sg*1.0, lz+hd-.6)], .22), s.line(d, [(xi+sg*1.4, lz-4.4), (xo-sg*2, lz-4.4)], .16), s.line(d, [(xi+sg*1.4, lz+4.4), (xo-sg*2, lz+4.4)], .16)), YE); s.lay(s.text(str(i+1), cx, lz+9.4, 2.4, 0)*s.wear, WH)
            e = s.mask(lambda d: [s.line(d, [(xi, lz+q), (sg*42, lz+q)], .06) for q in np.arange(-hd+3.4, hd-1, 3.4)], .2); s.add(s.img, e, -16); s.add(s.hgt, e, -.02)

    def fittings(s, keep, hatches, weapons):
        """Fuelling points and hoses let in along her edges, drains, hatches and her weapon lifts' lids. keep(x, z): whether one may lie there."""
        for z in np.arange(s.Z0+16, s.Z0+s.WL-12, 11.5):
            for sg in (1, -1):
                x = sg*(s.b.out(sg, z)-1.3)
                if s.b.lift(sg, z-1.5) or s.b.lift(sg, z+1.5) or not keep(x, z): continue
                m = s.mask(lambda d: s.rect(d, x, z, .42, .55)); s.lay(m, (62, 62, 63), .8); s.add(s.hgt, m, .04); s.paint(lambda d: s.rect(d, x, z, .5, .63, .1), RE if int(z) % 2 else YE, .9); m = s.mask(lambda d: [s.line(d, [(x+sg*.62, z+3+q*.18), (x+sg*.95, z+3+q*.18)], .07) for q in range(16)], .2); s.add(s.img, m, -26); s.add(s.hgt, m, -.03)
        for x, z in hatches: m = s.mask(lambda d: d.rounded_rectangle([*s.at(x-.5, z-.7), *s.at(x+.5, z+.7)], .2*s.k, fill=255)); s.lay(m, (66, 66, 67), .8); s.add(s.hgt, m, .04); s.add(s.img, s.mask(lambda d: d.rounded_rectangle([*s.at(x-.5, z-.7), *s.at(x+.5, z+.7)], .2*s.k, outline=255, width=round(.06*s.k)), .2), -24)
        for x, z, hx, hz in weapons: m = s.mask(lambda d: s.rect(d, x, z, hx, hz)); s.lay(m, (74, 74, 76), .85); s.add(s.hgt, m, .04); s.add(s.img, s.mask(lambda d: s.line(d, [(x, z-hz), (x, z+hz)], .07), .2), -26); s.paint(lambda d: [s.dashes(d, [(x-hx-.25, z-hz-.25), (x+hx+.25, z-hz-.25), (x+hx+.25, z+hz+.25), (x-hx-.25, z+hz+.25), (x-hx-.25, z-hz-.25)], .24, .7, .7, o) for o in (0,)], RE); s.paint(lambda d: s.dashes(d, [(x-hx-.25, z-hz-.25), (x+hx+.25, z-hz-.25), (x+hx+.25, z+hz+.25), (x-hx-.25, z+hz+.25), (x-hx-.25, z-hz-.25)], .24, .7, .7, -.7), YE)

    def write(s, name, who, file, show=None):
        """Her deck's faces and picture and her lifts' plates, into client/js/render/."""
        b = s.b; img = np.clip(s.img, 14, 236); hgt = gaussian_filter(s.hgt, .7); pic = Image.fromarray(img.astype(np.uint8)).resize((s.W, s.H), Image.LANCZOS); gx = np.gradient(hgt, 1/s.k, axis=0); gz = np.gradient(hgt, 1/s.k, axis=1); N = np.stack([-gx*.8, np.ones_like(gx), -gz], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); nrm = Image.fromarray((np.clip(N*.5+.5, 0, 1)*255+.5).astype(np.uint8)).resize((3072, round(3072*s.H/s.W)), Image.LANCZOS)
        if show: pic.save(show); nrm.save(show.replace('.png', '-nrm.png'))
        def uri(im, q): o = io.BytesIO(); im.save(o, 'JPEG', quality=q, subsampling=0, optimize=True); print(im.size, len(o.getvalue())); return 'data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
        b64 = lambda a, t: base64.b64encode(np.asarray(a).astype(t).tobytes()).decode(); zs = b.zlist(); pts = []; tri = []
        for z in zs: pts += [(round(b.X(1, z)*100), round(z*100)), (round(-b.X(-1, z)*100), round(z*100))]
        for i in range(len(zs)-1): a = 2*i; tri += [a, a+1, a+2, a+1, a+3, a+2]
        def up(p, t):
            o = []
            for i, j, l in zip(*[iter(t)]*3): n = (p[j][1]-p[i][1])*(p[l][0]-p[i][0])-(p[j][0]-p[i][0])*(p[l][1]-p[i][1]); o += [i, j, l] if n > 0 else [i, l, j]
            return o
        tri = up(pts, tri); lifts = []
        for cx, lz, hw, hd in b.LFT:
            sg = 1 if cx > 0 else -1; g = .06; xi = sg*(abs(cx)-hw+g); qs = [lz-hd+g+(2*hd-2*g)*i/8 for i in range(9)]; O = lambda z: sg*(b.out(sg, z)-.02); tp = []; tt = []
            for z in qs: tp += [(round((xi-cx)*100), round((z-lz)*100)), (round((O(z)-cx)*100), round((z-lz)*100))]
            for i in range(8): a = 2*i; tt += [a, a+1, a+2, a+1, a+3, a+2]
            o = [(xi-cx, z-lz) for z in qs]+[(O(z)-cx, z-lz) for z in qs[::-1]]; o = o if sg < 0 else o[::-1]; P, NN, C, T = [], [], [], []; steel, dark, yel = (107, 109, 115), (62, 64, 68), (150, 122, 50)
            def quad(q, col):
                a, b_, c = (np.array(v, float) for v in q[:3]); n = np.cross(b_-a, c-a); n /= np.linalg.norm(n) or 1; i = len(P); P.extend(q); NN.extend([n]*4); C.extend([col]*4); T.extend([i, i+1, i+2, i, i+2, i+3])
            for (xa, za), (xb, zb) in zip(o, o[1:]+o[:1]):
                for y0, y1, c in ((-.14, 0, yel), (-.7, -.14, steel), (-1.25, -.7, dark)): quad([(xa, y0, za), (xb, y0, zb), (xb, y1, zb), (xa, y1, za)], c)
            for i in range(8): q = [(xi-cx, -1.0, qs[i]-lz), (xi-cx, -1.0, qs[i+1]-lz), (O(qs[i+1])-cx, -1.0, qs[i+1]-lz), (O(qs[i])-cx, -1.0, qs[i]-lz)]; quad(q if sg < 0 else q[::-1], dark)
            n = len(P); buf = struct.pack('<II', n | 0xC0000000, len(T)//3)+np.round(np.array(P)*100).astype('<i2').tobytes()+np.round(np.array(NN)*127).astype('i1').tobytes()+np.array(C, 'u1').tobytes(); buf += b'\0'*(len(buf) % 2)+np.array(T, '<u2').tobytes(); lifts.append(dict(x=cx, z=lz, y=b.FD, hw=hw, hd=hd, piece=base64.b64encode(buf).decode(), top=dict(pts=b64(tp, '<i2'), tri=b64(up(tp, tt), '<u2'))))
        marks = dict(y=b.FD, x0=s.X0, z0=s.Z0, w=s.WL, h=round(s.HL, 4), pts=b64(pts, '<i2'), tri=b64(tri, '<u4'), pic=uri(pic, 90), nrm=uri(nrm, 86)); p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../client/js/render/', name)
        open(p, 'w').write(f"// Generated by build/ships/{file}: {who} flight deck, drawn for the game.\n// Do not hand-edit -- regenerate it.\n// Her flight deck's faces and its picture (see supercarrier.js).\nexport const DECK_MARKS = "+json.dumps(marks)+";\n// Her lifts, each about its own middle, top at y = 0.\nexport const LIFTS = "+json.dumps(lifts)+";\n"); print('wrote', os.path.getsize(p), len(pts), 'points')
