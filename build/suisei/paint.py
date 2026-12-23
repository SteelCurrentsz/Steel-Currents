"""Her skin: one 2048 picture, every texel painted by where it lies on her.

Charts are laid flat in metres (S pixels to one), the point and the way the
skin looks are worked out for each texel, and the paint is a function of those:
so a panel line, a hinomaru or the edge of her green runs straight across from
one chart to the next. Small fittings take a swatch, shaded by how shut in each
corner of them is; the big charts are shaded the same way, by Cycles."""
from shape import *
from PIL import Image, ImageDraw, ImageFont
SIZE = 2048
hx = lambda h: np.array([(h >> 16) & 255, (h >> 8) & 255, h & 255])/255.
GREEN, GREY, RED, WHITE, YEL = hx(0x33492f), hx(0xa4a796), hx(0xa5242a), hx(0xe2dfd3), hx(0xd39a22)
BLADE, METAL, RUBBER, PRIMER, SOOT, ALU = hx(0x4b2d22), hx(0x2f3135), hx(0x1f1f1f), hx(0x6f7848), hx(0x15140f), hx(0x9a9d9c)
SW = dict(green=GREEN, grey=GREY, metal=METAL, exhaust=hx(0x4a2c1e), duct=hx(0x7d8072), leg=hx(0x8d918a), chrome=hx(0xb9bdbf), tyre=RUBBER, hub=hx(0x6d716c), bomb=hx(0x46493f), red=hx(0xb3161b), blue=hx(0x1c4fa0), clear=hx(0xc9d3d6))

# chart -> (metres across, metres down, pixels a metre)
S0 = 212
CH = dict(fus=(9.44, 2.17, S0), wingU=(5.41, 3.26, S0), wingL=(5.41, 3.26, S0), fin=(1.90, 1.50, S0), finM=(1.90, 1.50, S0), stabU=(2.56, 1.70, S0), stabL=(2.56, 1.70, S0),
          door=(.68, 1.64, S0), doorM=(.68, 1.64, S0), glass=(4.10, .80, S0), spinner=(.92, 1.30, 150), blade=(1.40, .34, S0), bladeB=(1.40, .34, S0), brake=(2.64, .30, S0), well=(1.80, .72, S0), rad=(.42, 1.0, S0), pipe=(1.46, .32, S0))
G = 7
def layout():
    """Biggest first, each into the free corner it leaves least over in."""
    free = [(0, 0, SIZE, SIZE-40)]; at = {}
    for k in sorted(CH, key=lambda k: -CH[k][0]*CH[k][1]):
        w, h = (int(math.ceil(v*CH[k][2]))+2*G for v in CH[k][:2]); best = None
        for (x, y, W, H) in free:
            for rot in (0, 1):
                a, b = (h, w) if rot else (w, h)
                if a <= W and b <= H and (best is None or min(W-a, H-b) < best[0]): best = (min(W-a, H-b), x, y, a, b, rot)
        assert best, ('no room for', k, S0); _, x, y, a, b, rot = best; at[k] = (x+G, y+G, rot); nf = []
        for (X, Y, W, H) in free:
            if x >= X+W or x+a <= X or y >= Y+H or y+b <= Y: nf.append((X, Y, W, H)); continue
            if x > X: nf.append((X, Y, x-X, H))
            if x+a < X+W: nf.append((x+a, Y, X+W-x-a, H))
            if y > Y: nf.append((X, Y, W, y-Y))
            if y+b < Y+H: nf.append((X, y+b, W, Y+H-y-b))
        free = [r for i, r in enumerate(nf) if not any(i != j and r[0] >= q[0] and r[1] >= q[1] and r[0]+r[2] <= q[0]+q[2] and r[1]+r[3] <= q[1]+q[3] and (r != q or i > j) for j, q in enumerate(nf))]
    return at
AT = layout()
SWN = list(SW)
def swatch(k, ao):
    """A fitting's colour: its strip along the foot of the picture, dark to light."""
    i = SWN.index(k); w = SIZE//len(SWN); return np.stack([np.full_like(ao, (i+.5)*w), SIZE-34+28*np.clip(ao, 0, 1)], -1)

def glass_uv(P): x, y, z = np.abs(P[..., 0]), P[..., 1], P[..., 2]; return np.stack([1.42-z, .78-np.arctan2(np.maximum(y-.46, 0), x+1e-6)*.46], -1)
def charts(S, mirrored=False, ao=None):
    """Picture coordinates, in pixels, for a soup; and which chart each face is on."""
    n = len(S.P); UV = np.zeros((n, 3, 2)); C = np.array([m.split(':')[0] if m.split(':')[0] in CH else ('' if m == 'none' else m) for m in S.M], object); P = S.P*([-1, 1, 1] if mirrored else [1, 1, 1])
    for k in np.unique(C.astype(str)):
        f = C == k
        if k == '': continue
        if k.startswith('misc:'): UV[f] = swatch(k[5:], ao[f]); C[f] = ''; continue
        p = P[f]; x, y, z = p[..., 0], p[..., 1], p[..., 2]; name = k
        if k in ('fus', 'wingU', 'wingL', 'stabU', 'stabL', 'fin'): m = S.U[f].copy()
        elif k == 'door': m = np.stack([z-1.17, -.35-y], -1)
        elif k == 'glass': m = glass_uv(p)
        elif k == 'spinner':
            a = np.arctan2(np.abs(x), y-THRUST); ap = np.abs(x)+np.abs(y-THRUST) < 1e-4; am = np.where(ap.any(1), a.sum(1)/2, 0)[:, None]; m = np.stack([4.34-z, np.where(ap, am, a)*.40], -1)
        elif k == 'blade':
            c = p.mean(1)-PROP; a = np.round(-np.arctan2(c[:, 0], c[:, 1])/(2*PI/3))*2*PI/3; q = p-np.array(PROP); r = -q[..., 0]*np.sin(a)[:, None]+q[..., 1]*np.cos(a)[:, None]; s = q[..., 0]*np.cos(a)[:, None]+q[..., 1]*np.sin(a)[:, None]
            be = np.arctan2(2.75, 2*PI*np.maximum(r, .2)); w = s*np.cos(be)-q[..., 2]*np.sin(be); m = np.stack([r-.23, w+.17], -1); nn = np.cross(p[:, 1]-p[:, 0], p[:, 2]-p[:, 0])[:, 2] < 0
            C[np.nonzero(f)[0][nn]] = 'bladeB'
        elif k == 'brake': m = np.stack([x-.73, .30-(z-hinge_z(x)+.02)], -1)
        elif k == 'well': m = np.stack([x-.74, 1.68-z], -1)
        elif k == 'rad': m = np.stack([x+.005, .17-y], -1)
        elif k == 'pipe': m = np.stack([2.64-z, .36-y], -1)
        if mirrored and k in ('fin', 'door'): C[f] = k+'M'
        UV[f] = m
    for k in CH:
        f = C == k
        if not f.any(): continue
        x, y, rot = AT[k]; w, h, s = CH[k]; m = UV[f]; assert m.min() > -.012 and (m.max((0, 1)) < [w+.012, h+.012]).all(), (k, m.min((0, 1)), m.max((0, 1))); m = m*s
        UV[f] = np.stack([x+h*s-m[..., 1], y+m[..., 0]], -1) if rot else m+[x, y]
    return UV, C

def raster(sets):
    """Where each texel lies: position, normal, chart number."""
    pos = np.zeros((SIZE, SIZE, 3), 'f4'); nrm = np.zeros((SIZE, SIZE, 3), 'f4'); cid = np.full((SIZE, SIZE), -1, 'i2'); names = list(CH); best = np.full((SIZE, SIZE), -1e9, 'f4')
    for P, N, UV, C in sets:
        for i in np.nonzero(C != '')[0]:
            t = UV[i]; x0, y0 = np.floor(t.min(0)-1).astype(int); x1, y1 = np.ceil(t.max(0)+1).astype(int); X, Y = np.meshgrid(np.arange(x0, x1+1)+.5, np.arange(y0, y1+1)+.5)
            d = (t[1, 1]-t[2, 1])*(t[0, 0]-t[2, 0])+(t[2, 0]-t[1, 0])*(t[0, 1]-t[2, 1])
            if abs(d) < 1e-9: continue
            a = ((t[1, 1]-t[2, 1])*(X-t[2, 0])+(t[2, 0]-t[1, 0])*(Y-t[2, 1]))/d; b = ((t[2, 1]-t[0, 1])*(X-t[2, 0])+(t[0, 0]-t[2, 0])*(Y-t[2, 1]))/d; c = 1-a-b; m = np.minimum(np.minimum(a, b), c); L = max(np.ptp(t[:, 0]), np.ptp(t[:, 1])); s = np.minimum(m*L, 0)
            yy, xx = Y.astype(int), X.astype(int); ok = (s > -1.6) & (s > best[yy, xx]); yy, xx = yy[ok], xx[ok]; w = np.stack([a[ok], b[ok], c[ok]], -1)
            best[yy, xx] = s[ok]; pos[yy, xx] = w @ P[i]; nrm[yy, xx] = w @ N[i]; cid[yy, xx] = names.index(C[i])
    return pos, unit(nrm), cid

def noise(p, f, seed=0):
    q = p*f+np.array([31.7, 17.3, 53.1])*(seed+1); i = np.floor(q).astype(np.int64); r = (q-i); r = r*r*(3-2*r); out = 0
    for k in range(8):
        o = np.array([k & 1, k >> 1 & 1, k >> 2]); j = i+o; h = (j[:, 0]*73856093 ^ j[:, 1]*19349663 ^ j[:, 2]*83492791 ^ (seed*2654435)) & 0xffffff; h = ((h*1103515245+12345) >> 8 & 0xffff)/65535.; w = np.where(o, r, 1-r).prod(1); out = out+w*h
    return out
def fbm(p, f, seed, n=3): return sum(noise(p, f*2**k, seed+k)*.5**k for k in range(n))/sum(.5**k for k in range(n))

def text_mask(s, h, font='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
    f = ImageFont.truetype(font, h); b = f.getbbox(s); im = Image.new('L', (b[2]-b[0], b[3]-b[1])); ImageDraw.Draw(im).text((-b[0], -b[1]), s, fill=255, font=f); return np.asarray(im)/255.
def stamp(m, u, v, height, cx, cy):
    """How much of a text mask covers points (u right, v up)."""
    k = m.shape[0]/height; X = (u-cx)*k+m.shape[1]/2; Y = (cy-v)*k+m.shape[0]/2; ok = (X >= 0) & (Y >= 0) & (X < m.shape[1]-1) & (Y < m.shape[0]-1); o = np.zeros(len(u)); xi, yi = X[ok].astype(int), Y[ok].astype(int); o[ok] = m[yi, xi]; return o

class Skin:
    """One chart's texels as they are painted."""
    def __init__(s, p, n): s.p, s.n = p, n; s.x, s.y, s.z = np.abs(p[:, 0]), p[:, 1], p[:, 2]; s.c = np.tile(GREEN, (len(p), 1)); s.lines = np.zeros(len(p)); s.riv = np.zeros(len(p))
    def mix(s, col, a): a = np.clip(a, 0, 1)[:, None]; s.c = s.c*(1-a)+np.asarray(col)*a
    def edge(s, d, w=.0045): return np.clip(.5-d/w, 0, 1)          # inside where d < 0
    def line(s, d, on=True, w=.0042, k=1.): s.lines = np.maximum(s.lines, np.where(on, np.clip(1.35-np.abs(d)/w, 0, 1), 0)*k)
    def rivets(s, d, t, on=True, pitch=.045, off=.017):
        """Two rows of rivets along a joint: d across it, t along it."""
        for o in ((off, -off) if off else (0,)): r = np.hypot(d-o, (t/pitch-np.round(t/pitch))*pitch); s.riv = np.maximum(s.riv, np.where(on, np.clip(1.3-r/.0042, 0, 1), 0))
    def box(s, u, v, u0, u1, v0, v1, screws=True, w=.0042):
        d = np.maximum(np.maximum(u0-u, u-u1), np.maximum(v0-v, v-v1)); s.line(d, w=w)
        if screws: i = (d < .02); s.rivets(np.minimum(np.abs(u-u0), np.abs(u-u1))-.012, v, i & (d > -.02) & (v > v0) & (v < v1), .05, 0); s.rivets(np.minimum(np.abs(v-v0), np.abs(v-v1))-.012, u, i & (d > -.02) & (u > u0) & (u < u1), .05, 0)
    def finish(s, ao, dirt=1., chips=None, streak=None):
        p = s.p; big = fbm(p, 1.3, 3); mid = fbm(p, 6., 11); fine = noise(p, 55., 23); g = 1+(big-.5)*.20+(mid-.5)*.14+(fine-.5)*.05; c = s.c*g[:, None]
        lum = c.mean(1, keepdims=True); f = np.clip((big-.42)*1.2, 0, .35)[:, None]; c = c*(1-f)+(c*.6+lum*.55+.02)*f          # sun-bleached
        if streak is not None: c = c*(1-.30*streak[:, None])+SOOT*.30*streak[:, None]
        near = np.clip(s.lines*1.2, 0, 1)
        if chips is not None:
            k = .62*fbm(p, 95., 41, 2)+.38*fbm(p, 17., 47, 2); a = np.clip((k+chips*.26-.855)*26, 0, 1)[:, None]*.85; c = c*(1-a)+(ALU*.92+(fine-.5)[:, None]*.12)*a
        c = c*(1-.46*near[:, None])*(1-.34*s.riv[:, None]); a = np.clip(ao, 0, 1); return np.clip(c*(.40+.60*a**.9)[:, None], 0, 1)

def hinomaru(s, u, v, r, ring):
    d = np.hypot(u, v)
    if ring: s.mix(WHITE, s.edge(d-r*1.17))
    s.mix(RED, s.edge(d-r))

def green_line(z):
    """The height her green comes down to along her side: scalloped on her nose, as the Yushukan's, then up to her tail."""
    n = -.335+.105*np.clip((z-1.75)/1.45, 0, 1)+.026*np.cos(2*PI*(z-1.9)/.27); r = np.interp(z, [-5.95, -5.0, -4.2, -3.6, -2.6, -1.3, 1.3], [.07, .06, .03, -.04, -.20, -.34, -.38])+.022*np.cos(2*PI*z/.46); k = smooth((z-1.45)/.2); return n*k+r*(1-k)

def fuselage(p, n, uv, ao):
    s = Skin(p, n); x, y, z = s.x, s.y, s.z; v = uv[:, 1]-.96         # v: metres round her from her widest line, down
    s.c[:] = GREY; s.mix(GREEN, s.edge(green_line(z)-y, .008))
    hinomaru(s, z+2.45, y+.13, .40, True)
    top = y > .02
    for f in (2.86, 2.36, 1.86, 1.40, .42, -.50, -1.36, -2.06, -2.80, -3.42, -4.02, -4.60, -5.02): s.line(z-f); s.rivets(z-f, v)
    for f in (-.05, -.95, -1.70, -3.1, -3.72, -4.3): s.rivets(z-f, v, off=0)
    s.line(v+.36, z > 1.86); s.rivets(v+.36, z, z > 1.86); s.line(v-.42, (z > 1.40) & (z < 2.9)); s.rivets(v-.42, z, (z > 1.40) & (z < 2.9)); s.line(v+.02, z < 1.4); s.rivets(v+.02, z, z < 1.4); s.line(v-.30, z < -1.2); s.rivets(v-.30, z, z < -1.2); s.line(v+.27, (z < -2.06) & (z > -5.0)); s.rivets(v+.27, z, (z < -2.06) & (z > -5.0))
    low = y < -.3
    s.line(x-BAY[0], low & (z < BAY[2]) & (z > BAY[1]), .006); s.line(z-BAY[1], low & (x < BAY[0]), .006); s.line(z-BAY[2], low & (x < BAY[0]), .006); s.line(x, low & (z < BAY[2]) & (z > BAY[1]), .006); s.rivets(x-BAY[0]+.03, z, low & (z < BAY[2]) & (z > BAY[1]), off=0)
    s.box(z, v, 1.50, 1.80, -.16, .10); s.box(z, v, -2.02, -1.72, .08, .27); s.box(z, v, -3.98, -3.60, .02, .22); s.box(z, v, -4.96, -4.70, -.06, .12); s.box(z, v, 1.95, 2.28, .52, .74)
    s.line(z+5.30, y > -.5)
    for zz, yy, r in ((2.16, .39, .021), (1.33, .49, .021), (-.62, .30, .030)): d = np.hypot(z-zz, y-yy); s.line(d-r-.006);  s.mix(SOOT, s.edge(d-r)*(zz > 1))
    # her guns' troughs in the top of her nose
    t = np.clip((z-2.42)/.62, 0, 1); hw = .034*np.sqrt(np.clip(1-(2*t-1)**2, 0, 1)); d = np.abs(x-.185)-hw; o = top & (z > 2.42) & (z < 3.04); s.mix(SOOT*.7, np.where(o, s.edge(d, .006), 0)); s.mix(METAL, np.where(o & (z < 2.95) & (z > 2.62), s.edge(np.abs(x-.185)-.009), 0)); s.line(d, o)
    ey = .035+.055*(z-2.5); soot = np.where(z < 2.95, np.exp(-((y-ey+.02*(2.2-z))/(.050+.050*np.clip(2.4-z, 0, 5)))**2)*np.clip((2.95-z)/.6, 0, 1)*np.exp(-np.clip(1.9-z, 0, 9)/1.5), 0)*(.62+.5*fbm(p*[1, 6, .5], 3., 7))
    gs = np.where(top, np.exp(-((x-.185)/.05)**2)*np.clip((2.6-z)/.1, 0, 1)*np.exp(-np.clip(2.5-z, 0, 9)/.35), 0)*.5; grime = np.where(y < -.4, fbm(p*[4, 1, .4], 3., 17)*.45, 0)
    ch = .30+.30*s.lines+.62*np.exp(-((z-.1)/1.3)**2)*np.clip(1-np.abs(y-.42)/.22, 0, 1)+.35*np.clip((z-2.9)/.4, 0, 1); return s.finish(ao, streak=np.clip(soot*2.2+gs+grime, 0, 1.9), chips=ch)

def wing(p, n, upper, ao):
    s = Skin(p, n); x, z = s.x, s.z; L, T = wing_le(np.minimum(x, 5.74)), wing_te(np.minimum(x, 5.74)); cf = (L-z)/np.maximum(L-T, .05); h = hinge_z(x)
    s.c[:] = GREEN if upper else GREY
    if not upper: s.mix(GREEN, s.edge(L-.012-.006*np.cos(x*9)-z, .008)*(x > ROOT)); s.mix(GREEN, np.where(x < ROOT, s.edge(green_line(z)-s.y, .008), 0))
    hinomaru(s, x-3.93, z-.66, .565, upper)
    le = 1.775-.0493*x; s.mix(YEL, np.where((x > .74) & (x < 2.92+(le-z)*.35), s.edge((le-.235)-z), 0))
    on = x > ROOT
    for f in (.13, .37): s.line((cf-f)*(L-T), on & (x < 5.5)); s.rivets((cf-f)*(L-T), x, on & (x < 5.5))
    fl = (x > ROOT+.03) & (x < 3.48); al = (x > 3.50) & (x < 5.36); ah = np.interp(x, [3.5, 5.36], [.075, .405])
    s.line(z-h, fl, .006); s.line(z-ah, al, .006); s.line(x-3.49, z < np.where(x < 3.49, h, ah), .006); s.line(x-5.36, z < .405, .006); s.line(x-ROOT, w=.005); s.line(x-CLIP, z > .1); s.rivets(x-CLIP, z, z > .1)
    for r in (1.08, 1.50, 1.92, 2.34, 2.76, 3.10, 3.80, 4.20, 4.60, 4.98, 5.28): s.rivets(x-r, z, (z > np.where(x < 3.49, h, ah)+.02), off=0)
    for r in (1.50, 2.34, 4.20): s.line(x-r, (z > np.where(x < 3.49, h, ah)) & (cf > .13))
    for r in np.arange(.9, 3.4, .27): s.rivets(x-r, z, fl & (z < h), .05, 0)
    rib = np.zeros(len(x))         # fabric over her ailerons' ribs
    for r in np.arange(3.62, 5.3, .19): rib = np.maximum(rib, np.exp(-((x-r)/.012)**2))
    s.c *= (1+np.where(al & (z < ah), rib*.13-.03, 0))[:, None]; s.box(x, z, 4.10, 4.72, -.02, .09, False)
    if upper:
        red = RED*.95; d = np.abs(z-h-.035)-.006; s.mix(red, np.where((x > .78) & (x < 3.42), s.edge(d), 0)*.85)       # not to be stepped on
        walk = np.clip((x-.70)/.04, 0, 1)*np.clip((1.18-x)/.16, 0, 1)*np.clip((z+.38)/.12, 0, 1)*np.clip((1.40-z)/.25, 0, 1); s.c *= (1-.10*walk*(.7+.6*fbm(p, 30., 5, 2)))[:, None]
        for a, b in ((1.62, .78), (2.52, .72)): d = np.hypot(x-a, z-b); s.line(d-.055); s.mix(RED, s.edge(np.abs(d-.075)-.005)*.8)
        s.box(x, z, 1.62, 2.24, .16, .52); s.box(x, z, 2.55, 3.02, .22, .52)
        st = np.where(x < 1.5, np.exp(-((x-.62)/.30)**2)*np.clip((1.7-z)/.5, 0, 1), 0)*.55*(.5+fbm(p*[6, 1, .6], 3., 7)); ch = .26+.35*s.lines+.30*walk+.55*np.clip(1-cf/.035, 0, 1)
    else:
        st = np.where(x < 1.2, .5, .1)*fbm(p*[7, 1, .5], 3., 19)+np.where(z < h, .35, 0)*fbm(p*[9, 1, .6], 3., 29); ch = .24+.3*s.lines+.6*np.clip(1-cf/.03, 0, 1)
        s.box(x, z, 3.62, 3.96, .92, 1.22); s.box(x, z, 1.55, 2.0, .20, .52)
    return s.finish(ao, chips=ch, streak=np.clip(st, 0, 1.5))

def fin(p, n, right, ao):
    s = Skin(p, n); y, z = s.y, s.z; u = z if right else -z; hz = -5.17; s.line(z-hz, w=.006); s.line(y-.30, z > -5.6)
    for r in (.55, .82, 1.08, 1.30): s.rivets(y-r, z, z > hz, off=0)
    s.line(z-(-4.72-.18*(y-.3)), z > hz); s.rivets(z-(-4.72-.18*(y-.3)), y, z > hz); rib = sum(np.exp(-((y-r)/.012)**2) for r in np.arange(.42, 1.6, .16)); s.c *= (1+np.where(z < hz, rib*.13-.03, 0))[:, None]; s.box(z, y, -5.80, -5.69, .48, .98, False)
    s.mix(WHITE*.97, stamp(text_mask('601-21', 200), u, y, .20, (-4.985 if right else 4.985), .86))
    return s.finish(ao, chips=.25+.3*s.lines+.5*np.clip(1-(fin_le(np.clip(y, .2, 1.6))-z)/.03, 0, 1), streak=.25*fbm(p*[1, 5, .6], 3., 9))
def stab(p, n, upper, ao):
    s = Skin(p, n); x, z = s.x, s.z; s.c[:] = GREEN if upper else GREY; hz = -5.0
    if not upper: s.mix(GREEN, s.edge(stab_le(np.minimum(x, 2.6))-.010-z, .008))
    s.line(z-hz, w=.006); s.line(z+4.55, (z > hz) & (x > .2)); s.rivets(z+4.55, x, z > hz)
    for r in (.55, .95, 1.35, 1.75, 2.15): s.rivets(x-r, z, z > hz, off=0)
    rib = sum(np.exp(-((x-r)/.012)**2) for r in np.arange(.35, 2.5, .17)); s.c *= (1+np.where(z < hz, rib*.13-.03, 0))[:, None]; s.box(x, z, .62, 1.25, -5.47, -5.36, False)
    return s.finish(ao, chips=.22+.3*s.lines+.5*np.clip(1-(stab_le(np.minimum(x, 2.6))-z)/.03, 0, 1), streak=.25*fbm(p*[5, 1, .6], 3., 9))

def door(p, n, right, ao):
    s = Skin(p, n); y, z = s.y, s.z; s.c[:] = GREY; s.mix(YEL, s.edge(1.545-.10*(y+1.2)*-1*.9-z)); u = z if right else -z; s.mix(hx(0x1b1b1b), stamp(text_mask('21', 200), u, y, .135, 1.40 if right else -1.40, -1.62))
    s.line(y+.62); s.line(y+1.02); s.rivets(y+1.02, z)
    for a, b in ((1.42, -1.86), (1.60, -1.86), (1.51, -1.86)): s.line(np.hypot(z-a, y-b)-.022)
    return s.finish(ao, chips=.42+.3*s.lines, streak=np.clip(-(y+1.3), 0, 1)*fbm(p*[1, 2, 6], 3., 9)*1.4)
def glass(p, n, ao):
    """Her glass, seen as glass is by day: dark within, the sky in its upper half, and those aboard dimly through it."""
    s = Skin(p, n); y, z = s.y, s.z; a = np.arctan2(np.maximum(y-.46, 0), s.x+1e-6)/(PI/2); up = smooth((a-.25)/.75)[:, None]; c = hx(0x16211f)*(1-up)+hx(0x5b707c)*up
    ins = np.zeros(len(y))         # heads and seat backs, the wireless between
    for z0, y0, rz, ry in ((.55, .845, .115, .125), (.55, .62, .19, .16), (-.92, .79, .11, .115), (-.92, .58, .18, .14)): ins = np.maximum(ins, np.clip((1-np.hypot((z-z0)/rz, (y-y0)/ry))*7, 0, 1))
    for z0, z1, y1 in ((.30, .37, .90), (-.22, -.02, .73), (-1.18, -1.12, .82)): ins = np.maximum(ins, np.clip((np.minimum(np.minimum(z-z0, z1-z), y1-y))/.012, 0, 1))
    ins *= (z < .95)*(z > -1.4); c = c*(1-.62*ins[:, None]*(1-.55*up)); f = np.clip(1-np.abs((z*1.0+y*.55)-np.round((z+y*.55)/.92)*.92)/.10, 0, 1)*.10; c = c+f[:, None]*(.35+.65*up)
    return np.clip(c*(1+(fbm(p, 5., 3)-.5)*.16)[:, None], 0, 1)
def spinner(p, n, ao):
    s = Skin(p, n); z = s.z; s.line(z-3.49); s.line(z-3.76); s.rivets(z-3.76, np.arctan2(s.x, s.y-THRUST)*.4, pitch=.06); d = np.hypot(np.arctan2(s.x, s.y-THRUST)*.4-.42, z-3.60); s.line(d-.03); return s.finish(ao, chips=.30+.3*s.lines+.25*np.clip((z-3.9)/.4, 0, 1))
def blade(p, n, uv, back, ao):
    s = Skin(p, n); r = uv[:, 0]+.23; w = uv[:, 1]-.17; s.c[:] = BLADE*(.72 if back else 1); s.mix(YEL, s.edge(np.abs(r-1.475)-.030) if not back else s.edge(np.abs(r-1.475)-.030)); s.mix(hx(0xb9b6ac), s.edge(np.maximum(np.abs(r-.72)-.045, np.abs(w)-.020))*.75); lead = np.clip((np.abs(w)-.055)/.04, 0, 1); return s.finish(np.maximum(ao, .55), chips=.16+.42*lead*np.clip((r-.5)/.8, 0, 1))
def brake(p, n, ao):
    s = Skin(p, n); s.c[:] = GREY*.97; x, z = s.x, s.z; d = z-hinge_z(x)
    for r in np.arange(.8, 3.4, .082): s.mix(SOOT*1.6, s.edge(np.hypot(x-r, d-.11)-.013)*.85)
    s.line(d-.185); return s.finish(ao, chips=.42)
def well(p, n, ao):
    """What is seen looking up into the well: its roof in shadow, ribs with their lightening holes, pipes."""
    s = Skin(p, n); x, z = s.x, s.z; s.c[:] = PRIMER*.62; r = np.hypot(x-1.095, z-1.31); edge = np.clip(np.minimum(np.where(x > 1.40, np.minimum(1.47-z, z-1.24), 9), np.where(x < 1.40, .325-r, 9))/.07, 0, 1)
    for a in (.90, 1.10, 1.30, 1.62, 1.86, 2.10, 2.34): s.mix(PRIMER*1.12, s.edge(np.abs(x-a)-.014)); s.mix(SOOT, s.edge(x-a-.030)*s.edge(a+.014-x)*.55)
    for a in (1.74, 1.98, 2.22): s.mix(SOOT, s.edge(np.hypot(x-a, z-1.355)-.040)*.8)
    for a in (1.0, 1.2):
        for b in (1.14, 1.31, 1.48): s.mix(SOOT, s.edge(np.hypot(x-a, z-b)-.042)*.8)
    for b, k in ((1.285, .008), (1.265, .005), (1.44, .006)): s.mix(SOOT*1.3, s.edge(np.abs(z-b-.012*np.sin(x*9))-k)*.9)
    c = s.finish(np.ones(len(x)), chips=np.full(len(x), .1)); return c*(.34+.66*edge**.7)[:, None]
def rad(p, n, ao):
    x, y = np.abs(p[:, 0]), p[:, 1]; g = np.maximum(np.abs(((x/.016) % 1)-.5), np.abs(((y/.016) % 1)-.5)); c = np.where((g > .40)[:, None], hx(0x5e5a4c), hx(0x14130f)); return c*(.35+.65*ao)[:, None]
def pipe(p, n, ao):
    s = Skin(p, n); s.line(s.z-2.30); s.line(s.z-1.70); s.rivets(s.z-1.70, s.y); return s.finish(ao, chips=.34+.3*s.lines)

def paint(pos, nrm, cid, uvm, ao):
    """The whole picture. uvm: each texel's own place on its chart, in metres."""
    img = np.zeros((SIZE, SIZE, 3), 'f4'); F = dict(fus=lambda p, n, u, a: fuselage(p, n, u, a), wingU=lambda p, n, u, a: wing(p, n, True, a), wingL=lambda p, n, u, a: wing(p, n, False, a), fin=lambda p, n, u, a: fin(p, n, False, a), finM=lambda p, n, u, a: fin(p, n, True, a), stabU=lambda p, n, u, a: stab(p, n, True, a), stabL=lambda p, n, u, a: stab(p, n, False, a),
        door=lambda p, n, u, a: door(p, n, False, a), doorM=lambda p, n, u, a: door(p, n, True, a), glass=lambda p, n, u, a: glass(p, n, a), spinner=lambda p, n, u, a: spinner(p, n, a), blade=lambda p, n, u, a: blade(p, n, u, False, a), bladeB=lambda p, n, u, a: blade(p, n, u, True, a), brake=lambda p, n, u, a: brake(p, n, a), well=lambda p, n, u, a: well(p, n, a), rad=lambda p, n, u, a: rad(p, n, a), pipe=lambda p, n, u, a: pipe(p, n, a))
    for i, k in enumerate(CH):
        m = cid == i
        if m.any(): img[m] = F[k](pos[m].astype(float), nrm[m].astype(float), uvm[m], ao[m])
    have = cid >= 0         # run the paint out past every edge, for the small sizes of it
    for _ in range(G):
        for ax, d in ((0, 1), (0, -1), (1, 1), (1, -1)):
            r = np.roll(have, d, ax); k = r & ~have; img[k] = np.roll(img, d, ax)[k]; have |= k
    img[~have] = (GREEN+GREY)/2*.8; w = SIZE//len(SWN)
    for i, k in enumerate(SWN): t = np.clip((np.arange(40)-6)/28, 0, 1)[:, None, None]; img[SIZE-40:, i*w:(i+1)*w if i < len(SWN)-1 else SIZE] = SW[k]*(.34+.66*t)
    return img
