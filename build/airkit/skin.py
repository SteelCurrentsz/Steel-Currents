"""Her skin: one picture, every texel painted by where it lies on her, as the Suisei's was
(build/suisei/paint.py). Charts are laid flat in metres and packed as finely as they will
go; what a kind's own scheme is, its `Paint` says, by overriding what is here."""
from geom import *
from PIL import Image, ImageDraw, ImageFont
hx = lambda h: A([(h >> 16) & 255, (h >> 8) & 255, h & 255])/255.
WHITE, SOOT, ALU, PRIMER = hx(0xe2dfd3), hx(0x15140f), hx(0x9a9d9c), hx(0x6f7848)
SWATCH = dict(metal=hx(0x2f3135), exhaust=hx(0x3b322b), duct=hx(0x3f423e), leg=hx(0x8d918a), chrome=hx(0xb9bdbf), tyre=hx(0x1f1f1f), wheel=hx(0x6d716c), bomb=hx(0x46493f), red=hx(0xb3161b), blue=hx(0x1c4fa0), clear=hx(0xc9d3d6), pane=hx(0x55696f),
              engine=hx(0x5c6063), cyl=hx(0x34363a), hub=hx(0x6b6e70), cowl=hx(0x1b1c1e), upper=hx(0x33492f), lower=hx(0xa4a796), flapin=hx(0x6f7848), flapedge=hx(0x8b8f80), doorin=hx(0x8b8f80), dial=hx(0xa9aca6), leather=hx(0x4a3222), skin=hx(0xb98a68), suit=hx(0x5d5238), fish=hx(0x7f8685), warhead=hx(0x2c2f31), brass=hx(0x8d7a45), wood=hx(0x8a6b45), wing2=hx(0x33492f),
              nozzle=hx(0x4b4742), seal=hx(0x2b2927), burner=hx(0x8a8076), turbine=hx(0x3a3430), rotor=hx(0x33363a), rotortip=hx(0xc9a227), lamp=hx(0xe4e8ea), lens=hx(0x18222c), white=hx(0xdcdedc), vest=hx(0xa8862c), gunmetal=hx(0x2a2c2e), black=hx(0x1b1c1e), radome=hx(0x8b9094), slat=hx(0x8b9094), spat=hx(0x8b9094))
G = 7

def noise(p, f, seed=0):
    q = p*f+A([31.7, 17.3, 53.1])*(seed+1); i = np.floor(q).astype(np.int64); r = (q-i); r = r*r*(3-2*r); out = 0
    for k in range(8):
        o = A([k & 1, k >> 1 & 1, k >> 2]); j = i+o; h = (j[:, 0]*73856093 ^ j[:, 1]*19349663 ^ j[:, 2]*83492791 ^ (seed*2654435)) & 0xffffff; h = ((h*1103515245+12345) >> 8 & 0xffff)/65535.; out = out+np.where(o, r, 1-r).prod(1)*h
    return out
def fbm(p, f, seed, n=3): return sum(noise(p, f*2**k, seed+k)*.5**k for k in range(n))/sum(.5**k for k in range(n))
FONT = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def text_mask(s, h=200, font=FONT, squeeze=1.):
    f = ImageFont.truetype(font, h); b = f.getbbox(s); im = Image.new('L', (b[2]-b[0], b[3]-b[1])); ImageDraw.Draw(im).text((-b[0], -b[1]), s, fill=255, font=f); im = im.resize((max(1, int(im.width*squeeze)), im.height)); return np.asarray(im)/255.
def stamp(m, u, v, height, cx, cy):
    k = m.shape[0]/height; X = (u-cx)*k+m.shape[1]/2; Y = (cy-v)*k+m.shape[0]/2; ok = (X >= 0) & (Y >= 0) & (X < m.shape[1]-1) & (Y < m.shape[0]-1); o = np.zeros(len(u)); o[ok] = m[Y[ok].astype(int), X[ok].astype(int)]; return o

class Skin:
    """One chart's texels as they are painted. x is without its sign, sg says which side."""
    def __init__(s, p, n, uv, ao, chart, right):
        s.p, s.n, s.u, s.v, s.ao, s.chart, s.right = p, n, uv[:, 0], uv[:, 1], ao, chart, right; s.x, s.y, s.z = np.abs(p[:, 0]), p[:, 1], p[:, 2]; s.c = np.tile(WHITE, (len(p), 1)); s.lines = np.zeros(len(p)); s.riv = np.zeros(len(p)); s.streak = np.zeros(len(p)); s.chips = np.full(len(p), .24); s.gloss = 0
        s.t = -s.z if not right else s.z       # to the right as one looks at that side of her
    def mix(s, col, a): a = np.clip(a, 0, 1)[:, None]; s.c = s.c*(1-a)+np.asarray(col)*a
    def edge(s, d, w=.0045): return np.clip(.5-d/w, 0, 1)
    def line(s, d, on=True, w=.0046, k=1.): s.lines = np.maximum(s.lines, np.where(on, np.clip(1.35-np.abs(d)/w, 0, 1), 0)*k)
    def rivets(s, d, t, on=True, pitch=.045, off=.017):
        for o in ((off, -off) if off else (0,)): r = np.hypot(d-o, (t/pitch-np.round(t/pitch))*pitch); s.riv = np.maximum(s.riv, np.where(on, np.clip(1.3-r/.0046, 0, 1), 0))
    def seam(s, d, t, on=True, k=1.): s.line(d, on, k=k); s.rivets(d, t, on)
    def box(s, u, v, u0, u1, v0, v1, screws=True, w=.0046, on=True):
        d = np.maximum(np.maximum(u0-u, u-u1), np.maximum(v0-v, v-v1)); s.line(d, on, w=w)
        if screws: i = on & (np.abs(d) < .02); s.rivets(np.minimum(np.abs(u-u0), np.abs(u-u1))-.012, v, i & (v > v0) & (v < v1), .05, 0); s.rivets(np.minimum(np.abs(v-v0), np.abs(v-v1))-.012, u, i & (u > u0) & (u < u1), .05, 0)
    def ribs(s, d_of, xs, on, depth=.13, w=.012): r = sum(np.exp(-((d_of-x)/w)**2) for x in xs); s.c = s.c*(1+np.where(on, r*depth-.03, 0))[:, None]
    def hole(s, d, r, on=True, k=1.): s.mix(SOOT, np.where(on, s.edge(d-r), 0)*k); s.line(d-r-.006, on)
    def done(s, wear=1.):
        p = s.p; big = fbm(p, 1.3, 3); mid = fbm(p, 6., 11); fine = noise(p, 55., 23); g = 1+(big-.5)*.18+(mid-.5)*.13+(fine-.5)*.05; c = s.c*g[:, None]; lum = c.mean(1, keepdims=True); f = np.clip((big-.42)*1.2, 0, .35)[:, None]*wear; c = c*(1-f)+(c*.6+lum*.55+.02)*f
        st = np.clip(s.streak, 0, 2.)[:, None]; c = c*(1-.30*st)+SOOT*.30*st; near = np.clip(s.lines*1.2, 0, 1); k = .62*fbm(p, 95., 41, 2)+.38*fbm(p, 17., 47, 2); a = np.clip((k+s.chips*.26*wear-.855)*26, 0, 1)[:, None]*.85; c = c*(1-a)+(ALU*.92+(fine-.5)[:, None]*.12)*a
        c = c*(1-.46*near[:, None])*(1-.34*s.riv[:, None]); a = np.clip(s.ao, 0, 1); return np.clip(c*(.40+.60*a**.9)[:, None], 0, 1)

# ---- national markings: u to the right, v up, about the middle ----
RED = hx(0xa5242a)
def hinomaru(s, u, v, r, ring=0, on=None):
    d = np.hypot(u, v); on = np.ones(len(u)) if on is None else on
    if ring: s.mix(WHITE, s.edge(d-r-ring)*on)
    s.mix(RED, s.edge(d-r)*on)
def rings(s, u, v, rr, on=None):
    """[(radius, colour)] from the outside in."""
    d = np.hypot(u, v); on = np.ones(len(u)) if on is None else on
    for r, c in rr: s.mix(c, s.edge(d-r)*on)
def star(s, u, v, r, blue=None, white=WHITE, bars=False, on=None, border=None):
    blue = hx(0x1d2b45) if blue is None else blue; on = np.ones(len(u)) if on is None else on; d = np.hypot(u, v)
    if bars:
        b = np.maximum(np.abs(u)-2*r, np.abs(v-0)-r/4)
        if border is not None: s.mix(border, np.maximum(s.edge(d-r*1.125), s.edge(b-r*.125))*on)
        else: s.mix(blue, np.maximum(s.edge(d-r*1.0), s.edge(b-r*.125))*on)
        s.mix(white, s.edge(b)*on)
    s.mix(blue, s.edge(d-r)*on); a = np.arctan2(u, v); k = 2*PI/5; a = np.abs((a+k/2) % k-k/2); q = r*math.cos(2*PI/5)/math.cos(PI/5)       # to the nearest arm of the star
    A0, B0 = A([0, r*.985]), A([q*math.sin(PI/5), q*math.cos(PI/5)]); X, Y = d*np.sin(a), d*np.cos(a); e = unit(B0-A0); s.mix(white, s.edge((X-A0[0])*e[1]*-1+(Y-A0[1])*e[0])*on)

class Paint:
    """The scheme of a kind. Override `look` for its colours, and the tables for its plating."""
    SW = {}; UP, LOW = SWATCH['upper'], SWATCH['lower']; BLADE, TIP, TIPW = hx(0x26262a), hx(0xd39a22), .10; SPIN = None; COWL = None
    frames, stringers, belts, boxes, vents = (), (), (), (), ()
    wear = 1.
    def __init__(s, K): s.K = K; s.sw = {**SWATCH, 'upper': s.UP, 'lower': s.LOW, **s.SW}
    def line_y(s, z): return np.full(np.shape(z), 0.)          # where her upper colour ends down her side
    def base(s, k):
        """Her two colours, before any marking."""
        c = k.chart
        if c in ('wingU', 'stabU', 'upwU', 'dorsal'): k.c[:] = s.UP
        elif c in ('wingL', 'stabL', 'upwL', 'flapO', 'door', 'float', 'tipfloat'): k.c[:] = s.LOW
        elif 'fin' in c: k.c[:] = s.UP
        else: k.c[:] = s.LOW; k.mix(s.UP, k.edge(s.line_y(k.z)-k.y, .012))
        if c == 'cowl' and s.COWL is not None: k.c[:] = s.COWL
    def marks(s, k): pass
    def fuselage(s, k):
        for z in s.frames: k.seam(k.z-z, k.v)
        for v, z0, z1 in s.stringers: k.seam(k.v-v, k.z, (k.z > z0) & (k.z < z1))
        for z in s.belts: k.rivets(k.z-z, k.v, off=0)
        for b in s.boxes: k.box(k.z, k.v, *b)
    def cowl(s, k): pass
    def camo(s, k, col, size=1.9, seed=5, edge=.035, share=.5):
        """The second colour of a two-coloured upper side, in the big waved patches a stencil gave."""
        q = k.p*[1/size, .55/size, 1/size]; q[:, 2] += .35*np.sin(k.p[:, 0]*1.3); n = fbm(q, 1., seed, 2); k.mix(col, np.clip((n-share)/edge+.5, 0, 1))
    def surf(s, k, W, up, spars=(.13, .37, .62), ribs=(), flap=None, ail=None, fabric=False, skip=None, tab=None, foot=()):
        """The plating of a wing: spars at shares of her chord, ribs at stations; flap and ail (x0, x1, hinge z along x)."""
        x, z = k.x, k.z; X = np.clip(x, W.root, W.tip-.006); L, T = W.le(X), W.te(X); ch = np.maximum(L-T, .05); cf = (L-z)/ch; on = x > W.root; end = W.rd[0] if W.rd else W.tip; hz = np.full(len(x), -99.)
        for q in (flap, ail):
            if q:
                for a, b, h in (q if isinstance(q[0], (tuple, list)) else (q,)):
                    h = table(h)(x); i = (x > a) & (x < b); hz = np.where(i, h, hz); k.line(z-h, i, .006); k.line(x-a, z < h, .006); k.line(x-b, z < h, .006)
        ahead = z > hz+.02
        if fabric: rr = np.arange(W.root+.15, W.tip-.1, .30 if fabric is True else fabric); k.ribs(x, rr, on & (cf > .10), .16, .014); k.line((cf-.10)*ch, on, k=.7); [k.rivets(x-r, z, on, .05, 0) for r in rr[::1]]
        else:
            for f in spars: k.seam((cf-f)*ch, x, on & (x < end) & ahead)
            for r in ribs: k.rivets(x-r, z, ahead & on, off=0)
            for r in ribs[::2]: k.line(x-r, ahead & on & (cf > .13))
        if ail:
            for a, b, h in (ail if isinstance(ail[0], (tuple, list)) else (ail,)): h = table(h)(x); k.ribs(x, np.arange(a+.12, b-.05, .19), (x > a) & (x < b) & (z < h))
        k.line(x-W.root, w=.005)
        if W.clip: k.seam(x-W.clip, z)
        k.chips = np.maximum(k.chips, .24+.32*k.lines+.55*np.clip(1-cf/.035, 0, 1)*on); k.streak += (.10 if up else .22)*fbm(k.p*[7, 1, .5], 3., 19)+np.where(z < hz, .25, 0)*fbm(k.p*[9, 1, .6], 3., 29)*(0 if up else 1)
    def stab(s, k, W, up, hinge, fabric=True, ribs=.40):
        x, z = k.x, k.z; h = table(hinge)(x); k.line(z-h, w=.006); on = z > h; k.seam(z-(h+(W.le(np.clip(x, W.root, W.tip-.01))-h)*.55), x, on)
        for r in np.arange(W.root+ribs, W.tip-.1, ribs): k.rivets(x-r, z, on, off=0)
        if fabric: k.ribs(x, np.arange(W.root+.15, W.tip, .17), ~on)
        k.chips = .22+.3*k.lines+.5*np.clip(1-(W.le(np.clip(x, W.root, W.tip-.01))-z)/.03, 0, 1); k.streak += .25*fbm(k.p*[5, 1, .6], 3., 9)
    def fin(s, k, F, hinge, fabric=True, ribs=.27, low=False):
        if low: k.mix(s.LOW, np.clip((s.line_y(k.z)-k.y)/.012+.5, 0, 1))
        y, z = k.y, k.z; h = table(hinge)(y); k.line(z-h, w=.006); on = z > h; k.seam(z-(h+(F.le(y)-h)*.55), y, on)
        for r in np.arange(F.lo+ribs, F.hi-.08, ribs): k.rivets(y-r, z, on, off=0)
        if fabric: k.ribs(y, np.arange(F.lo+.12, F.hi, .16), ~on)
        k.chips = .25+.3*k.lines+.5*np.clip(1-(F.le(y)-z)/.03, 0, 1); k.streak += .25*fbm(k.p*[1, 5, .6], 3., 9)
    def soot(s, k, z0, y0, wide=.05, long=1.5, drop=.02, spread=.05, on=True, amount=1., slope=0.):
        """The stain her exhausts leave down her side, from (z0, y0) aft."""
        q = np.clip(z0-k.z, 0, 9); k.streak += np.where(on & (k.z < z0+.05), np.exp(-((k.y-y0-slope*q+drop*q)/(wide+spread*q))**2)*np.clip(q/.10, 0, 1)*np.exp(-q/long), 0)*2.0*amount*(.62+.5*fbm(k.p*[1, 6, .5], 3., 7))
    def tread(s, k, x0, x1, z0, z1):
        """Paint walked off her wing root."""
        w = np.clip((k.x-x0)/.05, 0, 1)*np.clip((x1-k.x)/.14, 0, 1)*np.clip((k.z-z0)/.14, 0, 1)*np.clip((z1-k.z)/.25, 0, 1); k.c = k.c*(1-.10*w*(.7+.6*fbm(k.p, 30., 5, 2)))[:, None]; k.chips = k.chips+.30*w
    def hull(s, k, bulk, wet=None, chine=None, on=True):
        """The plating of a float or a hull: its bulkheads, hatches on its deck, and the weed and salt of its waterline (y = wet)."""
        up = k.n[:, 1] > .5
        for z in bulk: k.seam(k.z-z, np.where(up, k.x, k.y), on)
        for a, b in zip(bulk, bulk[1:]): z = (a+b)/2; d = np.maximum(np.abs(k.x)-.085, np.abs(k.z-z)-.075); k.line(np.where(up, d, 9.), on); k.rivets(k.z-z, np.where(up, k.x, k.y), on & ~up, off=0)
        for x in (.12, .24): k.rivets(k.x-x, k.z, on & (k.n[:, 1] < -.3), off=0)
        if wet is not None: q = wet+.02*fbm(k.p*[2, 0, 2], 2., 21); k.c = k.c*(1-.15*np.where(on, np.clip((q-k.y)/.05, 0, 1), 0))[:, None]; k.streak += np.where(on, np.exp(-((k.y-q)/.035)**2)*.55+.22*np.clip((q-k.y)/.2, 0, 1)*fbm(k.p*[4, 1, 1.5], 3., 33), 0)
        k.chips = np.maximum(k.chips, .26+.32*k.lines)
    # what every kind shares
    def flapI(s, k):
        """The hidden face of a brake, and what it bares."""
        k.c[:] = s.sw['flapin']; k.streak += .35*fbm(k.p, 9., 4)
        for r in np.arange(.2, 12, .30): k.mix(s.sw['flapin']*1.18, k.edge(np.abs(k.x-r)-.012)); k.mix(SOOT, k.edge(k.x-r-.026)*k.edge(r+.012-k.x)*.5)
    def bared(s, k, x0, x1, hinge, end=None, W=None):
        """Her underside behind a brake: bare structure, seen only while it is down."""
        x, z = k.x, k.z; h = table(hinge)(x); e = end(x) if callable(end) else -99.; i = (x > x0+.012) & (x < x1-.012) & (z < h-.012) & (z > e); keep = [a.copy() for a in (k.c, k.lines, k.riv, k.streak)]; k.c[:] = s.sw['flapin']*.62
        for r in np.arange(x0+.15, x1, .30): k.mix(s.sw['flapin']*1.1, k.edge(np.abs(x-r)-.013)); k.mix(SOOT, k.edge(x-r-.030)*k.edge(r+.013-x)*.6)
        for a in np.arange(x0+.30, x1, .30):
            for f in (.35,): k.mix(SOOT, k.edge(np.hypot(x-a, (z-(h-.17))*1.2)-.055)*.75)
        k.c = np.where(i[:, None], k.c, keep[0]); k.lines, k.riv, k.streak = (np.where(i, 0, a) for a in keep[1:])
    def glass(s, k):
        """Glass as it is seen by day: dark within, the sky in its upper half, and those aboard dimly through it."""
        y, z = k.y, k.z; yc = s.K.get('hoodc', 0); a = np.arctan2(np.maximum(y-yc, 0), k.x+1e-6)/(PI/2); up = smooth((a-.25)/.75)[:, None]; c = hx(0x16211f)*(1-up)+hx(0x5b707c)*up; ins = np.zeros(len(y))
        for z0, y0 in s.K.get('crew', ()):
            for dz, dy, rz, ry in ((0, 0, .115, .125), (0, -.22, .19, .16)): ins = np.maximum(ins, np.clip((1-np.hypot((z-z0-dz)/rz, (y-y0-dy)/ry))*7, 0, 1))
            ins = np.maximum(ins, np.clip(np.minimum(np.minimum(z-(z0-.27), (z0-.20)-z), y0+.06-y)/.012, 0, 1))
        c = c*(1-.62*ins[:, None]*(1-.55*up)); f = np.clip(1-np.abs((z+y*.55)-np.round((z+y*.55)/.92)*.92)/.10, 0, 1)*.10; c = c+f[:, None]*(.35+.65*up); return np.clip(c*(1+(fbm(k.p, 5., 3)-.5)*.16)[:, None], 0, 1)
    def spinner(s, k): k.c[:] = s.SPIN if s.SPIN is not None else s.UP; a = k.v; k.seam(k.u-s.K.get('spinline', 0), a); k.chips = .30+.3*k.lines; s.spin_marks(k)
    def spin_marks(s, k): pass
    def blade(s, k, back):
        r, w = k.u, k.v; R = s.K['R']; k.c[:] = s.BLADE*(.72 if back else 1)
        if s.TIP is not None: k.mix(s.TIP, k.edge((R-s.TIPW)-r))
        s.blade_marks(k, r, w, back, R); k.ao = np.maximum(k.ao, .55); k.chips = .16+.42*np.clip((np.abs(w)-.055)/.04, 0, 1)*np.clip((r-.5)/.8, 0, 1)
    def blade_marks(s, k, r, w, back, R): k.mix(hx(0xb9b6ac), k.edge(np.maximum(np.abs(r-R*.45)-.045, np.abs(w)-.020))*.75)
    def well(s, k):
        """What is seen looking up into a wheel's bay: its roof in shadow, ribs with their lightening holes, pipes."""
        x, z = k.x, k.z; col = s.sw.get('bay', PRIMER); k.c[:] = col*.62; d = np.full(len(x), 9.)
        for poly in s.K['wells']:
            P = A(poly); Q = np.roll(P, -1, 0)
            for a, b in zip(P, Q): e = b-a; t = np.clip(((x-a[0])*e[0]+(z-a[1])*e[1])/(e@e+1e-9), 0, 1); d = np.minimum(d, np.hypot(x-a[0]-t*e[0], z-a[1]-t*e[1]))
        edge = np.clip(d/.08, 0, 1)
        for a in np.arange(.1, 6, .22): k.mix(col*1.12, k.edge(np.abs(x-a)-.014)); k.mix(SOOT, k.edge(x-a-.030)*k.edge(a+.014-x)*.55)
        X, Z = x/.22, z/.19; k.mix(SOOT, k.edge(np.hypot((X-np.floor(X)-.5)*.22-.0, (Z-np.floor(Z)-.5)*.19)-.045)*.8)
        for b, w in ((.31, .008), (.29, .005), (.62, .006)): q = z-b; q = q-np.round(q/.8)*.8; k.mix(SOOT*1.3, k.edge(np.abs(q-.012*np.sin(x*9))-w)*.9)
        k.chips[:] = .1; k.ao = np.ones(len(x)); return k.done()*(.30+.70*edge**.7)[:, None]
    def door(s, k): k.rivets(k.y-np.round(k.y/.3)*.3, k.z, off=0); k.chips = .42+.3*k.lines; k.streak += .5*fbm(k.p*[1, 2, 6], 3., 9)
    def chart(s, name, p, n, uv, ao, right):
        cant = s.K.get('cant', {}).get(name[:-1] if name.endswith('I') else name)
        if cant:        # a fin that leans is painted as if it stood upright
            sg = np.where(p[:, 0] < 0, -1., 1.); x0, y0, a = cant; X, Y = np.abs(p[:, 0])-x0, p[:, 1]-y0; ca, sa = math.cos(a), math.sin(a); p = np.stack([X*ca-Y*sa, y0+X*sa+Y*ca, p[:, 2]], -1); p[:, 0] = np.where(sg < 0, -1, 1)*np.maximum(np.abs(p[:, 0]), 1e-6)
        k = Skin(p, n, uv, ao, name, right); s.base(k); c = name
        if c == 'glass': return s.glass(k)
        if c == 'well': return s.well(k)
        if c == 'flapI': s.flapI(k); return k.done(.6)
        if c == 'spinner': s.spinner(k); s.marks(k); return k.done(s.wear)
        if c in ('blade', 'bladeB'): s.blade(k, c == 'bladeB'); return k.done(s.wear)
        if c == 'door': s.door(k)
        getattr(s, 'on_'+c, lambda k: None)(k); s.marks(k); s.after(k); return k.done(s.wear)
    def after(s, k): pass

# ---- the picture ----
class Atlas:
    def __init__(s, soups, size=2048, most=235, fine=None):
        """soups: [(P, U, C)], C each face's chart. Every chart gets the room its own faces take."""
        s.size = size; s.sw = 40; s.box = {}; s.fine = fine or {}
        for P, U, C in soups:
            for k in set(C[C != '']):
                u = U[C == k]; lo, hi = u.min((0, 1)), u.max((0, 1))
                if k in s.box: lo, hi = np.minimum(lo, s.box[k][0]), np.maximum(hi, s.box[k][1])
                s.box[k] = (lo, hi)
        S = most
        while True:
            at = s.pack(S)
            if at: break
            S *= .985
        s.S0, s.at = S, at
    def scale(s, k, S): return S*s.fine.get(k, .62 if k.startswith('bulk') else 1.)
    def pack(s, S):
        free = [(0, 0, s.size, s.size-s.sw)]; at = {}; wh = {k: (hi-lo)*s.scale(k, S) for k, (lo, hi) in s.box.items()}
        for k in sorted(wh, key=lambda k: (-max(wh[k]), k)):
            w, h = (int(math.ceil(v))+2*G for v in wh[k]); best = None
            for x, y, W, H in free:
                for r in (0, 1):
                    a, b = (h, w) if r else (w, h)
                    if a <= W and b <= H and (best is None or min(W-a, H-b) < best[0]): best = (min(W-a, H-b), x, y, a, b, r)
            if not best: return None
            _, x, y, a, b, r = best; at[k] = (x+G, y+G, r); nf = []
            for X, Y, W, H in free:
                if x >= X+W or x+a <= X or y >= Y+H or y+b <= Y: nf.append((X, Y, W, H)); continue
                if x > X: nf.append((X, Y, x-X, H))
                if x+a < X+W: nf.append((x+a, Y, X+W-x-a, H))
                if y > Y: nf.append((X, Y, W, y-Y))
                if y+b < Y+H: nf.append((X, y+b, W, Y+H-y-b))
            free = [r for i, r in enumerate(nf) if not any(i != j and r[0] >= q[0] and r[1] >= q[1] and r[0]+r[2] <= q[0]+q[2] and r[1]+r[3] <= q[1]+q[3] and (r != q or i > j) for j, q in enumerate(nf))]
        return at
    def place(s, U, C, modes, ao, names):
        """A soup's picture coordinates, in pixels."""
        out = np.zeros((len(U), 3, 2))
        for k in s.box:
            f = C == k
            if not f.any(): continue
            lo, hi = s.box[k]; x, y, r = s.at[k]; q = s.scale(k, s.S0); m = (np.clip(U[f], lo, hi)-lo)*q; h = (hi[1]-lo[1])*q; out[f] = np.stack([x+h-m[..., 1], y+m[..., 0]], -1) if r else m+[x, y]
        w = s.size/len(names)
        for i, n in enumerate(names): f = modes == 'misc:'+n; out[f] = np.stack([np.full_like(ao[f], (i+.5)*w), s.size-34+28*np.clip(ao[f], 0, 1)], -1)
        bad = [m for m in set(modes) if m.startswith('misc:') and m[5:] not in names]; assert not bad, bad
        return out
    def raster(s, sets):
        Z = s.size; pos = np.zeros((Z, Z, 3), 'f4'); nrm = np.zeros((Z, Z, 3), 'f4'); cid = np.full((Z, Z), -1, 'i2'); best = np.full((Z, Z), -1e9, 'f4'); names = list(s.box)
        for P, N, UV, C in sets:
            for i in np.nonzero(C != '')[0]:
                t = UV[i]; x0, y0 = np.floor(t.min(0)-1).astype(int); x1, y1 = np.ceil(t.max(0)+1).astype(int); X, Y = np.meshgrid(np.arange(x0, x1+1)+.5, np.arange(y0, y1+1)+.5); d = (t[1, 1]-t[2, 1])*(t[0, 0]-t[2, 0])+(t[2, 0]-t[1, 0])*(t[0, 1]-t[2, 1])
                if abs(d) < 1e-9: continue
                a = ((t[1, 1]-t[2, 1])*(X-t[2, 0])+(t[2, 0]-t[1, 0])*(Y-t[2, 1]))/d; b = ((t[2, 1]-t[0, 1])*(X-t[2, 0])+(t[0, 0]-t[2, 0])*(Y-t[2, 1]))/d; c = 1-a-b; m = np.minimum(np.minimum(a, b), c); L = max(np.ptp(t[:, 0]), np.ptp(t[:, 1])); q = np.minimum(m*L, 0); yy, xx = Y.astype(int), X.astype(int); ok = (q > -1.6) & (xx >= 0) & (yy >= 0) & (xx < Z) & (yy < Z); yy, xx, q, a, b, c = (v[ok] for v in (yy, xx, q, a, b, c)); ok = q > best[yy, xx]; yy, xx = yy[ok], xx[ok]; w = np.stack([a[ok], b[ok], c[ok]], -1); best[yy, xx] = q[ok]; pos[yy, xx] = w @ P[i]; nrm[yy, xx] = w @ N[i]; cid[yy, xx] = names.index(C[i])
        s.pos, s.nrm, s.cid = pos, unit(nrm), cid; return cid
    def view(s, img, k):
        """The part of a picture chart k is on, turned the way the chart lies: rows down, columns across."""
        lo, hi = s.box[k]; q = s.scale(k, s.S0); w, h = (int(math.ceil(v)) for v in (hi-lo)*q); x, y, r = s.at[k]
        return img[y:y+w, x:x+h].swapaxes(0, 1)[::-1] if r else img[y:y+h, x:x+w]
    def paint(s, pt, ao, names):
        Z = s.size; img = np.zeros((Z, Z, 3), 'f4'); YY, XX = np.mgrid[0:Z, 0:Z]+.5
        for i, (k, (lo, hi)) in enumerate(s.box.items()):
            m = s.cid == i
            if not m.any(): continue
            x, y, r = s.at[k]; q = s.scale(k, s.S0); a, b = XX[m]-x, YY[m]-y; uv = np.stack([b, (hi[1]-lo[1])*q-a] if r else [a, b], -1)/q+lo; own = k.endswith('M'); img[m] = pt.chart(k[:-1] if own else k, s.pos[m].astype(float), s.nrm[m].astype(float), uv, ao[m].astype(float), own)
        have = s.cid >= 0
        for _ in range(G):
            for ax, d in ((0, 1), (0, -1), (1, 1), (1, -1)): r = np.roll(have, d, ax); j = r & ~have; img[j] = np.roll(img, d, ax)[j]; have |= j
        img[~have] = (pt.sw['upper']+pt.sw['lower'])/2*.8; w = Z/len(names)
        for i, n in enumerate(names): t = np.clip((np.arange(s.sw)-6)/28, 0, 1)[:, None, None]; img[Z-s.sw:, int(i*w):int((i+1)*w)] = pt.sw[n]*(.34+.66*t)
        return img

FBLUE, FRED = hx(0x2c4f8f), hx(0xb5302c)
def cockade(k, u, v, r, anchor=True):
    """France's roundel, with the Navy's black anchor on it."""
    rings(k, u, v, [(r, FRED), (r*.70, WHITE), (r*.36, FBLUE)])
    if anchor:
        s = r*.92; d = np.maximum(np.abs(u)-.030*s, np.abs(v-.02*s)-.60*s); d = np.minimum(d, np.maximum(np.abs(u)-.22*s, np.abs(v-.40*s)-.028*s)); d = np.minimum(d, np.abs(np.hypot(u, v-.70*s)-.075*s)-.024*s); a = np.abs(np.hypot(u, v+.16*s)-.42*s)-.036*s; d = np.minimum(d, np.maximum(a, v+.26*s)); k.mix(SOOT, k.edge(d))
def fasces(k, u, v, r, white=True):
    """Italy's: three fasces in a black ring."""
    d = np.hypot(u, v)
    if white: k.mix(WHITE, k.edge(d-r))
    k.mix(SOOT, k.edge(np.abs(d-r*.94)-r*.06))
    for x in (-.42, 0, .42): q = u-x*r; k.mix(SOOT, k.edge(np.maximum(np.abs(q)-r*.085, np.abs(v)-r*(.56 if x else .66)))); k.mix(SOOT, k.edge(np.maximum(np.maximum(q-r*.22, -q), np.abs(v-r*.34)-r*.10)))
def splinter(k, col, lines):
    """Germany's: straight-edged patches, where so many ruled lines have been crossed. lines: (a, b, c), a x + b z + c = 0 on her plan, x signed."""
    s = np.ones(len(k.x)); near = np.full(len(k.x), 9.)
    for a, b, c in lines: d = (a*k.p[:, 0]+b*k.z+c+.35*(k.y-2.6))/math.hypot(a, b); s *= np.where(d > 0, 1, -1); near = np.minimum(near, np.abs(d))
    k.mix(col, np.clip(.5-s*near/.012, 0, 1))
def balken(k, u, v, r, edge=WHITE, core=None):
    """The straight-armed cross, r to the end of an arm: white angles, and black within them unless core is None."""
    a, b = np.abs(u), np.abs(v); lo, hi = np.minimum(a, b), np.maximum(a, b); arm = lambda w, l: np.maximum(lo-w, hi-l)
    k.mix(edge, k.edge(arm(r*.36, r))); k.mix(SOOT*1.2 if core is None else core, k.edge(arm(r*.235, r+.02)))
def redstar(k, u, v, r, col=RED, rim=.10, rimc=WHITE):
    """The Soviet star, no disc behind it."""
    th = np.arctan2(u, v); d = np.hypot(u, v); q = 2*PI/5; a = np.abs((th+q/2) % q-q/2); X, Y = d*np.sin(a), d*np.cos(a)
    def arm(R): t = R*math.cos(2*PI/5)/math.cos(PI/5); A0, B0 = A([0, R]), A([t*math.sin(PI/5), t*math.cos(PI/5)]); e = unit(B0-A0); return -((X-A0[0])*e[1]*-1+(Y-A0[1])*e[0])*-1
    if rim: k.mix(rimc, k.edge(arm(r*(1+rim*1.9))))
    k.mix(col, k.edge(arm(r)))
def triangle(k, u, v, r, col, rim=.10):
    """The Netherlands' of October 1939: orange, edged in black, point up."""
    d = np.maximum(-v-r*.5, np.maximum(u*.866+v*.5, -u*.866+v*.5)-r*.5); k.mix(SOOT, k.edge(d-r*rim)); k.mix(col, k.edge(d))
