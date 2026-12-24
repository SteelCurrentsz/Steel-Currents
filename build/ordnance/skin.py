"""The paint. Each island of a round's skin is painted flat, in metres, with what is really on
it: bands, seams and their screws, hatches, stencils, scorching and wear. Three things are kept
of every place: its colour, how high it stands, how rough and how metal it is."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
A = np.array
hx = lambda h: A([(h >> 16) & 255, (h >> 8) & 255, h & 255])/255.
FONT = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'

def cloud(shape, beta, seed, stretch=1.):
    """Noise that joins up with itself round every edge, 0..1. stretch: drawn out along the round."""
    h, w = shape; r = np.random.default_rng(seed); fy = np.fft.fftfreq(h)[:, None]*max(h, w); fx = np.fft.rfftfreq(w)[None]*max(h, w)*stretch; f = np.hypot(fx, fy); f[0, 0] = 1
    n = np.fft.irfft2(np.fft.rfft2(r.standard_normal((h, w)))*f**(-beta/2)*(f > .5), (h, w)); return np.clip(.5+n/(n.std()+1e-9)*.19, 0, 1)

class Canvas:
    def __init__(s, isl, ppm, seed=0):
        s.i, s.k = isl, ppm; s.h, s.w = max(3, int(round(isl.h*ppm))), max(3, int(round(isl.w*ppm))); s.seed = seed
        x = (np.arange(s.w)+.5)/s.w*isl.w; y = (np.arange(s.h)+.5)/s.h*isl.h; s.X, s.Y = x[None, :], y[:, None]
        s.col = np.zeros((s.h, s.w, 3))+.5; s.hgt = np.zeros((s.h, s.w)); s.rough = np.zeros((s.h, s.w))+.55; s.metal = np.zeros((s.h, s.w)); s.edge = np.zeros((s.h, s.w)); s.dark = np.zeros((s.h, s.w)); s.on = np.ones((1, s.w))
        if isl.kind == 'lathe':
            s.S = np.interp(x, isl.t, isl.P[:, 0])[None]; s.R = np.interp(x, isl.t, isl.P[:, 1])[None]; s.T = y[:, None]/isl.h*360; s.on = ((x >= isl.out[0]-1e-6) & (x <= isl.out[1]+1e-6))[None]*1.
        elif isl.kind == 'fin': s.S = x[None]+isl.s0; s.O = isl.o0+np.where(s.Y > isl.H, s.Y-isl.H, s.Y); s.T = s.Y*0
        else: s.S = x[None]+getattr(isl, 's0', 0); s.T = s.Y*0
        if isl.kind != 'lathe': s.R = np.full((1, s.w), max(isl.h, .05))
        s.px = 1/ppm
    def full(s, m): return np.broadcast_to(m, (s.h, s.w))
    def soft(s, d, w=None): return np.clip(.5-d/(w or s.px*1.2), 0, 1)       # inside where d < 0
    def tint(s, m, col, rough=None, metal=None):
        m = s.full(m); s.col += m[..., None]*(A(col)-s.col)
        if rough is not None: s.rough += m*(rough-s.rough)
        if metal is not None: s.metal += m*(metal-s.metal)
    def base(s, col, rough=.55, metal=0., inside=0x191817):
        s.tint(1, col, rough, metal)
        if s.i.kind == 'lathe': s.tint(1-s.on, hx(inside), .8, .3)
    def around(s, a): return (s.T-a+180) % 360-180
    def zone(s, a, b, col, rough=None, metal=None, t=None, on=None, w=None):
        """From a to b along it; t: (angle, half width in degrees)."""
        m = s.soft(np.maximum(a-s.S, s.S-b), w)*(s.on if on is None else on)
        if t: m = m*s.soft((np.abs(s.around(t[0]))-t[1])/360*s.i.h)
        s.tint(m, col, rough, metal); return m
    def groove(s, d, k=1., w=None, on=1.):
        """A joint: a line where d is nought, sunk and dirty."""
        w = max(w or .0022, s.px*.8); m = np.clip(1.25-np.abs(d)/w, 0, 1)*on; s.hgt = s.hgt-m*.6*k; s.dark = np.maximum(s.dark, m*.75*k); s.edge = np.maximum(s.edge, np.exp(-(np.abs(d)/.006)**2)*on*k)
    def ring(s, *at, k=1., w=None):
        for a in at: s.groove(s.S-a, k, w, s.on)
    def dots(s, x, y, r=.0045, k=1.):
        """Screw heads at (x, y) in the island's metres."""
        for a, b in zip(np.atleast_1d(x), np.atleast_1d(y)):
            i0, i1 = int((a-3*r)*s.w/s.i.w), int((a+3*r)*s.w/s.i.w)+2; j0, j1 = int((b-3*r)*s.h/s.i.h), int((b+3*r)*s.h/s.i.h)+2; I = np.arange(max(0, i0), min(s.w, i1)); J = np.arange(j0, j1) % s.h
            if not len(I): continue
            d = np.hypot(s.X[0, I][None]-a, ((np.arange(j0, j1)+.5)/s.h*s.i.h-b)[:, None]); m = np.clip(1.3-d/max(r, s.px*.75), 0, 1); g = np.ix_(J, I); rim = np.exp(-((d-r*1.25)/(r*.45+s.px*.3))**2); s.dark[g] = np.maximum(s.dark[g], rim*.55*k); s.hgt[g] += m*.18*k-rim*.25*k; s.edge[g] = np.maximum(s.edge[g], m*.5*k)
    def x_of(s, z): return float(np.interp(z, s.i.P[:s.i_end(), 0], s.i.t[:s.i_end()])) if s.i.kind == 'lathe' else z-s.i.s0
    def i_end(s): return int(np.searchsorted(s.i.t, s.i.out[1]-1e-9))+1
    def screws(s, z, n, r=.0045, a0=0.):
        s.dots(np.full(n, s.x_of(z)), (np.arange(n)/n+a0/360) % 1*s.i.h, r)
    def joint(s, z, n=0, off=.012, r=.004):
        s.ring(z)
        if n: s.screws(z+off, n, r)
    def hatch(s, z0, z1, ang, wide, n=0, col=None, round_=.01):
        """A panel `wide` metres round it at `ang`, with its screws."""
        b = s.around(ang)/360*s.i.h if s.i.kind == 'lathe' else s.Y-ang; k = np.ones((1, s.w)); a = np.abs(b)-wide/2; c = np.maximum(z0-s.S, s.S-z1); q = np.minimum(round_, min(wide, z1-z0)/2); d = np.hypot(np.maximum(a+q, 0), np.maximum(c+q, 0))+np.minimum(np.maximum(a+q, c+q), 0)-q
        if col is not None: s.tint(s.soft(d)*s.on, col)
        s.groove(d, .9, on=s.on)
        if n:
            nx = max(2, int((z1-z0)/n)); ny = max(2, int(wide/n)); y0 = ang/360*s.i.h if s.i.kind == 'lathe' else ang; e = .009
            for z in np.linspace(z0+e, z1-e, nx+1):
                for w in (-1, 1): s.dots(s.x_of(z), (y0+w*(wide/2-e)) % s.i.h, .003)
            for w in np.linspace(-wide/2+e, wide/2-e, ny+1)[1:-1]:
                for z in (z0+e, z1-e): s.dots(s.x_of(z), (y0+w) % s.i.h, .003)
    def text(s, t, z, ang, high, col=0x202224, turn=0, font=FONT, k=.92, left=False):
        """Stencilled, its middle at z and ang. turn 0 reads with the nose to the left (her +x side), 180 to the right."""
        hp = max(4, int(round(high*s.k*4))); f = ImageFont.truetype(font, int(hp*1.38)); L = t.split('\n'); W = max(f.getbbox(l)[2] for l in L); lh = int(hp*1.5); im = Image.new('L', (W+8, lh*len(L)+8)); d = ImageDraw.Draw(im)
        for i, l in enumerate(L): d.text((4 if left else (W-f.getbbox(l)[2])//2+4, i*lh-int(hp*.22)), l, fill=255, font=f)
        im = im.resize((max(1, int(im.width*.8)//4), max(1, im.height//4)), Image.LANCZOS); im = im.rotate(turn, expand=True); m = np.asarray(im)/255.*k; cx = int(round(s.x_of(z)*s.k)); cy = int(round((ang/360*s.i.h if s.i.kind == 'lathe' else ang)*s.k)); x0, y0 = cx-m.shape[1]//2, cy-m.shape[0]//2
        I = np.arange(m.shape[1])+x0; ok = (I >= 0) & (I < s.w); J = (np.arange(m.shape[0])+y0) % s.h; g = np.ix_(J, I[ok]); m = m[:, ok]; s.col[g] += m[..., None]*(hx(col)-s.col[g]); s.rough[g] += m*.1
    def both(s, t, z, high, col=0x202224, dy=0, **k):
        s.text(t, z, 90+dy, high, col, 0, **k); s.text(t, z, 270-dy, high, col, 180, **k)
    def mark(s, z, ang, r, col=0xc8a018, turn=0):
        """A round spot: a centre of gravity, a hoisting point."""
        b = s.around(ang)/360*s.i.h; d = np.hypot(b, s.S-z); s.tint((s.soft(d-r)-s.soft(d-r*.72))*s.on, hx(col)); s.tint((s.soft(np.maximum(np.abs(b), np.abs(s.S-z)-r)-.0*r-s.px*.2)+s.soft(np.maximum(np.abs(s.S-z), np.abs(b)-r)-s.px*.2)).clip(0, 1)*s.on*.9, hx(col))
    def scorch(s, a, b, k=.8, col=0x17130f):
        """Burnt, from b (worst) to nothing at a."""
        u = np.clip((s.S-a)/(b-a), 0, 1)*s.on; n = cloud((s.h, s.w), 2.2, s.seed+91, .25); s.tint(np.clip(u**1.4*k*(.5+n), 0, .95), hx(col), .85)
    def rib(s, d, w, h=.4): m = np.exp(-(d/w)**2); s.hgt = s.hgt+m*h
    def done(s, wear=.5, dirt=.5, ao=None, bare=0x8d9092, streaks=.5):
        big = cloud((s.h, s.w), 2.6, s.seed+1); fine = cloud((s.h, s.w), 1.1, s.seed+2); run = cloud((s.h, s.w), 1.9, s.seed+3, .10); c = s.col; g = 1+(big-.5)*.16*(.4+dirt)+(fine-.5)*.055+(run-.5)*.14*streaks; c = c*g[..., None]
        # rubbed through to the metal along edges and joints, and here and there where it was handled
        q = .55*fine+.45*cloud((s.h, s.w), 1.7, s.seed+4); a = np.clip((q+np.clip(s.edge, 0, 1)*.16*wear-(.90-.055*wear))*20, 0, 1)*np.clip(wear*1.6, 0, 1)*(1-.8*s.metal); c = c+(a*.8)[..., None]*(hx(bare)-c); s.metal = np.maximum(s.metal, a*.75); s.rough = s.rough+a*(.38-s.rough); s.hgt = s.hgt-a*.12
        # grime lying in the joints and in the hollows
        d = np.clip(s.dark, 0, 1); c = c*(1-.62*d)[..., None]
        m = np.clip((big-.45)*2.2, 0, 1)*.28*dirt; c = c*(1-m[..., None])+A([.17, .15, .12])*m[..., None]*.75+c*m[..., None]*.25
        s.rough = np.clip(s.rough+(fine-.5)*.16+(big-.5)*.12, .12, .97)
        if ao is not None: a = np.clip(ao, 0, 1)**1.15; c = c*(.34+.66*a)[..., None]
        s.hgt = s.hgt+(fine-.5)*.012; return np.clip(c, 0, 1), np.clip(np.stack([.5+s.hgt*.42, s.rough, s.metal], -1), 0, 1)
