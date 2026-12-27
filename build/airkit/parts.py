"""The parts of an aeroplane. A kind (kinds/<kind>.py) makes a Plane and calls for what she has.

A face carries a tag (0 painted skin, 2 glass, 3 exhaust, 4 airscrew, 6 rubber, 7 metal,
12 weapon, 20 primer, 21 alloy, 22 black, 24 seat), the piece it belongs to, and either the
chart of her picture it is painted on ('fus', 'wingU'...), a swatch ('misc:grey') or 'none'.
Moving parts are told to `move`, which make.py hands to the game."""
from geom import *

class Plane:
    clear = False
    def __init__(s, lod=False): s.lod, s.hi = lod, not lod; s.H, s.W = Soup(), Soup(); s.moves = {}; s.meta = {}; s.wells_ = []; s.meet = False; s.late = []; s.seatTag = 21
    def put(s, S, T, tag, seg, mode, a=38, U=None):
        if len(T): S.add(T, soup_normals(T, a), 1 if tag >= 20 and mode != 'none' else tag, seg, mode, U)       # 20 and over are drawn without her picture
    def h(s, T, sw, seg='body', a=38, tag=0): s.put(s.H, T, tag, seg, 'none' if sw is None else 'misc:'+sw, a)
    def w(s, T, sw, seg='body', a=38, tag=0): s.put(s.W, T, tag, seg, 'none' if sw is None else 'misc:'+sw, a)
    def move(s, name, **k): s.moves[name] = k
    # ---- fuselage ----
    def fuselage(s, B, zs=None, tail=None, cuts=(), doors=(), chart='fus', seg='body', gap=.27, nq=26, cap=True, nose=None, crease=60):
        """cuts: (z0, z1, half width, 'top'|'low') openings; doors: (z0, z1, half width, piece) that come away as doors."""
        z0, z1 = B.lo, B.hi; base = sorted(set([z0, z1]+[z for z in B.z]+([tail] if tail else []))); st = [base[0]]; g = gap if s.hi else 1.1
        for z in base[1:]:
            if not s.hi and z-st[-1] < .16 and z != tail and z != base[-1]: continue
            k = max(1, math.ceil((z-st[-1])/g)); st += list(np.linspace(st[-1], z, k+1)[1:])
        zs = A(st if zs is None or not s.hi else sorted(zs))[::-1]; m = nq//2 if s.hi else 5; qs = B.qs(nq if s.hi else 10) if hasattr(B, 'qs') else np.concatenate([lin(0, 1, m), lin(1, 2, m)[1:]]); Z, Q = np.meshgrid(zs, qs, indexing='ij')
        if nose: Z = np.where(Z > nose[0], nose[0]+(Z-nose[0])*(nose[1](Q)-nose[0])/(z1-nose[0]), Z)
        G = B.at(Z, Q); T = sheet(G); ar = B.arc(Z, Q); uv = np.stack([-Z, ar], -1); a, b, c, d = uv[:-1, :-1], uv[:-1, 1:], uv[1:, 1:], uv[1:, :-1]; U = np.stack([np.stack([a, b, c], -2), np.stack([a, c, d], -2)], 2).reshape(-1, 3, 2)
        ctr = lambda mm: np.stack([mm[:, 0], mm[:, 1]-B.f(mm[:, 2])[:, 3], 0*mm[:, 0]], -1)
        if np.sum(fnorm(T)*ctr(T.mean(1))) < 0: T, U = T[:, ::-1], U[:, ::-1]
        N = soup_normals(T, crease); soft = (T[..., 1] > B.f(T[..., 2])[..., 3]) | (B.f(T[..., 2])[..., 5] > 1.45); N[(np.abs(T[..., 0]) < 1e-6) & soft, 0] = 0; N = unit(N+1e-12); P = T       # a V bottom keeps its keel
        for ax, at in ([(2, tail)] if tail else [])+([q for c in list(cuts)+list(doors) for q in ((2, c[0]), (2, c[1]), (0, c[2]))] if s.hi else []): P, N, U, _ = clip(P, N, U, ax, at)
        c = P.mean(1); mid = B.f(c[:, 2])[:, 3]; sg = np.full(len(P), seg, object)
        if tail: sg[c[:, 2] < tail] = 'tail'
        keep = np.ones(len(P), bool)
        if s.hi:
            for z0_, z1_, x, w in cuts: keep &= ~((c[:, 2] > z0_) & (c[:, 2] < z1_) & (np.abs(c[:, 0]) < x) & ((c[:, 1] > mid) if w == 'top' else (c[:, 1] < mid)))
            for z0_, z1_, x, name in doors:
                f = (c[:, 2] > z0_) & (c[:, 2] < z1_) & (np.abs(c[:, 0]) < x) & (c[:, 1] < mid); sg[f] = name; inn = P[f]-N[f]*.014; s.H.add(inn[:, ::-1], -N[f][:, ::-1], 20, name, 'none')
        s.H.add(P[keep], N[keep], 0, sg[keep], chart, U[keep])
        if tail and s.hi:
            C = B.at(np.full(len(qs), tail), qs); o = A([0, float(B.f(tail)[3]), tail]); C = o+(C-o)*.95
            for dz, sgn, pc in ((.006, -1, seg), (-.006, 1, 'tail')): s.h(facing(fan(o, C), (0, 0, sgn))+[0, 0, dz], None, 'plug' if s.clear else pc, tag=22)
        if cap:
            for z, sgn in ((z1, 1),): C = B.at(np.full(len(qs), z), qs); o = A([0, float(B.f(z)[3]), z]); s.h(facing(fan(o, C), (0, 0, sgn)), None, seg, tag=22)
        return B
    def cowl(s, B, lip=.86, deep=.42, gills=None, engine=None, chart='cowl', seg='body', face=None, nq=28, thick=.035):
        """A cowling: its skin, the lip rolled into it, the duct, and the engine in its mouth. engine: dict(z, r, n, rows, hub, y)."""
        s.fuselage(B, chart=chart, seg=seg, gap=.2, nq=nq, cap=False); m = nq//2 if s.hi else 5; qs = np.concatenate([lin(0, 1, m), lin(1, 2, m)[1:]]); zf = B.hi; R = B.at(np.full(len(qs), zf), qs); o = A([0, float(B.f(zf)[3]), zf]) if face is None else A(face, float)
        f = lambda k, dz: o+(R-o)*[k, k, 1]+[0, 0, dz]; k1 = 1-(1-lip)*.45
        G = A([R, f(1-(1-k1)*.45, .012), f(k1, .014), f(1-(1-k1)*1.7, .004), f(lip, -.035), f(lip, -.10), f(lip*1.02, -deep)]) if s.hi else A([R, f(k1, .01), f(lip, -.04), f(lip, -deep)]); T = sheet(G)
        c = T.mean(1); T = facing(T[c[:, 2] < zf-.03], lambda m_: -(m_-o)*[1, 1, 0]); L = facing(sheet(G)[c[:, 2] >= zf-.03], (0, 0, 1)); s.h(L, 'cowl', seg, 70); s.h(T, 'duct', seg, 70)
        s.h(facing(fan(o-[0, 0, deep], G[-1]), (0, 0, 1)), None, seg, tag=22)
        if gills and s.hi:
            n, L_, fl, q0, q1 = gills; za = B.lo; e = np.linspace(q0, q1, n+1)
            for a_, b_ in zip(e, e[1:]):
                q = np.linspace(a_+.004, b_-.004, 4); r0 = B.at(np.full(4, za), q); r1 = B.at(np.full(4, za), q); cc = A([0, float(B.f(za)[3]), 0]); d = unit((r1-cc)*[1, 1, 0]); r1 = r1+d*fl-[0, 0, L_]
                T = facing(sheet(A([r0+d*.002, r1])), lambda m_: (m_-cc)*[1, 1, 0]); ar = B.arc(np.full(4, za), q); uv = A([np.stack([np.full(4, -za), ar], -1), np.stack([np.full(4, -za+L_), ar], -1)]); a, b, c_, d_ = uv[:-1, :-1], uv[:-1, 1:], uv[1:, 1:], uv[1:, :-1]; U = np.stack([np.stack([a, b, c_], -2), np.stack([a, c_, d_], -2)], 2).reshape(-1, 3, 2)
                if np.sum(fnorm(sheet(A([r0+d*.002, r1])))*((sheet(A([r0, r1])).mean(1)-cc)*[1, 1, 0])) < 0: U = U[:, ::-1]
                s.put(s.H, T, 0, seg, chart, 38, U); s.h(T[:, ::-1]-A([*d.mean(0)[:2], 0])*.010, None, seg, tag=22)
                s.h(facing(sheet(A([r1, r1-d*.010])), (0, 0, -1)), 'cowl', seg)
        if engine: s.radial(**engine, seg=seg)
    def radial(s, z, r, n=9, rows=1, hub=.26, y=0., seg='body', case='engine', fins=(5, 3)):
        """A radial: crankcase, and finned cylinders with their push rods and heads, r to the heads."""
        o = A([0, y, z])
        s.w(lathe([(0, .30), (.10*hub/.26, .30), (.15*hub/.26, .22), (hub*.86, .14), (hub, .02), (hub, -.16), (0, -.16)], o, 'z', 24 if s.hi else 8), case, seg, 50, 21)
        if s.lod: return
        for row in range(rows):
            zz = z-row*.24
            for i in range(n):
                a = 2*PI*(i+.5*row)/n; M = A([[math.cos(a), math.sin(a), 0], [-math.sin(a), math.cos(a), 0], [0, 0, 1]]).T; c = A([0, y, zz]); q = lambda T: T @ M.T+c; b = r-hub; w = min(.082, PI*r*.62/n)
                prof = [(w*.72, hub-.03), (w*.72, hub+b*.10)]
                for k in range(fins[1] if row else fins[0]): t = hub+b*(.14+.55/fins[0]*k); prof += [(w, t), (w, t+b*.045), (w*.80, t+b*.05), (w*.80, t+b*.095)]
                prof += [(w*1.08, hub+b*.74), (w*1.08, r-.03), (w*.7, r), (0, r)]; s.w(q(lathe(prof, (0, 0, 0), 'y', 8 if row or fins[0] < 5 else 10)), 'cyl', seg, 30, 21)
                if row == 0:
                    for sx in (-1, 1): s.w(q(tube([(sx*.030, hub*.9, .10), (sx*w*.62, r-.05, w*.85)], .010, 5, False)), 'metal', seg, 60, 7); s.w(q(box((sx*w*.62, r-.035, w*.55), (.045, .06, .11))), 'cyl', seg, tag=21)
    def beside(s, x, draw):
        """What `draw` makes on her centreline, made instead x out to each side of her: an engine and its cowl."""
        H, W = s.H, s.W; s.H, s.W = Soup(), Soup(); draw(); a, b = s.H, s.W; s.H, s.W = H, W; o = A([x, 0, 0]); f = A([-1, 1, 1])
        if a.P: a.done(); H.add(a.P+o, a.N, a.G, a.S, a.M, a.U); H.add(a.P[:, ::-1]*f+o, a.N[:, ::-1]*f, a.G, a.S, a.M, a.U[:, ::-1])
        if b.P: b.done(); H.add(b.P+o, b.N, b.G, b.S, b.M, b.U)
    # ---- wings ----
    def wing(s, W, charts=('wingU', 'wingL'), segs=('body', 'wingInR', 'wingOutR'), body=None, fillet=None, caps=True, n=None):
        """segs: what is inboard of the root cut, between the cuts, and beyond the clip. With `body` she is joined to it by a fillet."""
        n = n or (15 if s.hi else 6); xs = W.stations(s.hi); G = A([W.loop(x, n) for x in xs]); G[-1, :, 1] = G[-1, :, 1].mean(); T = sheet(G); up = np.tile(np.repeat(np.arange(2*n) < n, 2), len(xs)-1); T = facing(T, lambda m: A([0, 1, 0])*np.where(up, 1, -1)[:, None]); N = soup_normals(T, 75); mx = (xs[1:]+xs[:-1])/2; pc = np.array([segs[2] if W.clip and x > W.clip else segs[1] for x in mx], object); s.H.add(T, N, 0, np.repeat(pc, 4*n), np.where(up, *charts), np.stack([T[..., 0], -T[..., 2]], -1))
        if s.hi and caps:
            for x, sg in ((W.root, (segs[0], segs[1])),)+(((W.clip, (segs[1], segs[2])),) if W.clip else ()):
                L = W.loop(x, n); L = (L-L.mean(0))*.95+L.mean(0); T = sheet(A([L[:n+1], L[n:][::-1]]))
                for s_, dx, d in zip(sg, (-.006, .006), (1, -1)): s.h(facing(T, (d, 0, 0))+[dx, 0, 0], None, s_, tag=22)
        if body:
            f = dict(fore=.06, aft=.40, up=.125, dn=.075, bulge=.30); f.update(fillet or {}); L = W.loop(W.root, n); L[:, 0] = W.root; cc = (L[0, 2]-L[:, 2])/(L[0, 2]-L[n, 2]); sgn = np.where(np.arange(2*n+1) <= n, 1, -1); zl, zt = L[n, 2]+f['fore'], L[0, 2]-f['aft']
            zb = zl+(L[:, 2]-L[n, 2])*(zl-zt)/(L[n, 2]-L[0, 2]); h = np.where(sgn > 0, f['up'], f['dn'])*np.sin(np.clip(cc, 0, 1)*PI)**.6; yb = L[:, 1]+sgn*h+f.get('rise', .02)*(1-cc)
            lo, hi_ = body.low(zb)+.01, body.top(zb)-.01; yb = np.clip(yb, lo, hi_); B = np.stack([np.maximum(body.side(zb, yb)-.006, 0), yb, zb], -1); C = np.stack([B[:, 0]+f['bulge']*(W.root-B[:, 0]), L[:, 1], L[:, 2]*.75+zb*.25], -1); t = np.linspace(0, 1, 8 if s.hi else 4)[:, None, None]; G = (1-t)**2*L+2*t*(1-t)*C+t*t*B; T = sheet(G); up = np.tile(np.repeat(np.arange(2*n) < n, 2), len(t)-1); T = facing(T, lambda m: A([0, 1, 0])*np.where(up, 1, -1)[:, None]); s.H.add(T, soup_normals(T, 75), 0, segs[0], np.where(up, *charts), np.stack([T[..., 0], -T[..., 2]], -1))
        return W
    def flap(s, W, name, x0, x1, hinge, seg, open=-1.05, chart='flap', back=.012, lip=.004, thick=.011, m=None, ribs=5, side=-1, holes=False):
        """An air brake: a panel lying against her underside from its hinge (z along x) aft to her trailing edge, swung down about the hinge.
        `back` is how far short of the trailing edge it stops, or a function giving its after edge."""
        hz = table(hinge); m = m or (max(3, int((x1-x0)/.30)) if s.hi else 1); X = np.linspace(x0, x1, m+1); end = back if callable(back) else (lambda x: W.te(x)+back); R = []
        ks = (0, .5, 1) if s.hi else (0, 1)
        P = lambda off0, off1: A([[(x, float(W.at(x, hz(x)+(end(x)-hz(x))*k, side))+side*(off0+(off1-off0)*k), hz(x)+(end(x)-hz(x))*k) for x in X] for k in ks], float)
        lo, up = P(lip+thick, lip+thick*.45), P(lip, lip); To, Tu = sheet(lo), sheet(up)
        if holes and s.hi:       # (rows, radius): bored through with round holes, as a Dauntless's are
            nr, rr = holes; nc = max(1, int(round((x1-x0)/(float(hz((x0+x1)/2)-end((x0+x1)/2))/nr)))); an = np.arange(13)*PI/6+PI/12; sq = np.stack([np.cos(an), np.sin(an)], -1); sq = sq/np.abs(sq).max(1, keepdims=True); To, Tu, In = [], [], []
            for i in range(nc):
                for j in range(nr):
                    xc, kc = x0+(i+.5)*(x1-x0)/nc, .04+(j+.5)*.96/nr; L = float(hz(xc)-end(xc)); X_ = lambda R, off0, off1, f=1: A([[(x, float(W.at(x, hz(x)+(end(x)-hz(x))*k, side))+side*(off0+(off1-off0)*k), hz(x)+(end(x)-hz(x))*k) for x, k in ((xc+q[0], kc+q[1]) for q in R)]])[0]
                    outq = sq*[(x1-x0)/nc/2, .48/nr]; inq = np.stack([np.cos(an)*rr, np.sin(an)*rr/L], -1)
                    if j == 0: outq = np.where(outq[:, 1:] < -.47/nr, outq-[0, .04], outq)
                    a0, a1, b0, b1 = X_(outq, lip+thick, lip+thick*.45), X_(inq, lip+thick, lip+thick*.45), X_(outq, lip, lip), X_(inq, lip, lip); To.append(sheet(A([a0, a1]))); Tu.append(sheet(A([b0, b1]))); In.append(facing(sheet(A([a1, b1])), lambda m, c=a1.mean(0): (c-m)*[1, 0, 1]))
            To, Tu = np.concatenate(To), np.concatenate(Tu); s.h(np.concatenate(In), 'flapedge', name)
        To = facing(To, (0, side, 0)); Tu = facing(Tu, (0, -side, 0)); uv = lambda T: np.stack([T[..., 0], -T[..., 2]], -1)
        s.H.add(To, soup_normals(To, 38), 0, name, chart+'O', uv(To)); s.H.add(Tu, soup_normals(Tu, 38), 0, name, chart+'I', uv(Tu))
        ring = lambda G: np.concatenate([G[0], G[1:, -1], G[-1, ::-1][1:], G[1:-1, 0][::-1], G[:1, 0]]); rl, ru = ring(lo), ring(up); T = sheet(A([rl, ru])); c = lo.mean((0, 1)); s.h(each(T, lambda mm: (mm-c)*[1, 0, 1]), 'flapedge', name)
        if s.hi:
            for x in np.linspace(x0+.08, x1-.08, ribs):       # ribs on its hidden face, and the jacks that push it
                a, b = W.pt(x, hz(x)-.02, side, side*lip*.5), W.pt(x, float(hz(x)+(end(x)-hz(x))*.86), side, side*lip*.5); s.h(beam(a, b, (0, -side, 0), .016, .003), 'flapin', name)
        p0, p1 = W.pt(x0, float(hz(x0)), side, side*lip), W.pt(x1, float(hz(x1)), side, side*lip); d = unit(p1-p0); s.move(name, pair=True, kind='brake', at=((p0+p1)/2).tolist(), axis=d.tolist(), open=open, seg=seg, body=True)
    def slat(s, W, name, x0, x1, z, drop, chord, seg, open=-1.45, brackets=(.12, .5, .88), slots=1, thick=.022):
        """A dive brake that is a bar slung under her wing on brackets: flat to the air shut, square to it open."""
        P = lambda x: W.pt(x, z, -1, -drop); a, b = P(x0), P(x1); d = unit(b-a); n = 2 if slots else 1; w = chord/n*(.86 if slots else 1)
        for i in range(n):
            o = (i-(n-1)/2)*chord/n; s.h(beam(a+[0, 0, o], b+[0, 0, o], unit(np.cross(d, (0, 0, 1))*[1, 1, 1]), w, thick), 'slat', name)
        if s.hi:
            for t in np.linspace(.04, .96, 6): q = a+(b-a)*t; s.h(box(q, (.030, thick*1.5, chord)), 'slat', name)
            for t in brackets:
                q = a+(b-a)*t; T = W.pt(q[0], z, -1, .02); s.h(beam(q+[0, .012, 0], T, (1, 0, 0), .075, .018), 'slat', seg); s.h(tube([q-d*.035, q+d*.035], .022, 8), 'metal', seg, tag=7)
        s.move(name, pair=True, kind='brake', at=((a+b)/2).tolist(), axis=d.tolist(), open=open, seg=seg, body=True)
    def hinges(s, W, xs, hinge, segf, sw, side=-1, r=.030, long=.24):
        """The fairings over her flaps' and ailerons' hinges."""
        if s.lod: return
        hz = table(hinge)
        for x in xs:
            z = float(hz(x)); y = float(W.at(x, z, side)); a = np.linspace(-PI/2, PI/2, 7); G = [np.stack([x+.72*r*k*np.sin(a), y-side*.004+side*r*k*np.cos(a), np.full(7, z+dz*long)], -1) for k, dz in ((.02, .54), (.7, .33), (1, 0), (.8, -.42), (.4, -.80), (.02, -1))]; s.h(facing(sheet(G), (0, side, 0)), sw, segf(x), 60)
    def lights(s, W, x, out=.0, seg=('wingOutR', 'wingOutL'), r=.027):
        if s.lod: return
        for sx, col, sg in ((1, 'red', seg[0]), (-1, 'blue', seg[1])): z = float(W.le(x))-.004; y = float(W.at(x, z-.02, 1))-.012+out; s.w(turned(lathe([(0, .045), (r*.67, .035), (r, .010), (r, -.03), (0, -.05)], (x, y, z), 'z', 10)*[sx, 1, 1]), col, sg, 60, 2)
    def pitot(s, W, x, seg='wingOutR', out=.38, sw='metal', side=1):
        if s.lod: return
        z = float(W.le(x)); y = float(W.at(x, z-.01, 1))-.02; s.w(tube([(x, y, z-.06), (x, y, z+out*.42), (x, y, z+out*.45), (x, y, z+out)], [.016, .014, .009, .007], 8)*[side, 1, 1], sw, seg, tag=7)
    def guns(s, W, xs, segf, out=.14, r=.018, sw='metal', dz=-.02, dy=0.):
        """Wing guns: barrels out of her leading edge, in +x; mirrored."""
        g = s.meta.setdefault('guns', [])
        for x in xs:
            z = float(W.le(x)); y = float(W.at(x, z-.004, 1))-.008+dy
            if out > 0: s.h(tube([(x, y, z-.10), (x, y, z+out-.03), (x, y, z+out-.03), (x, y, z+out)], [r, r, r*1.25, r*1.25], 10 if s.hi else 5), sw, segf(x), tag=7); s.h(facing(fan(A([x, y, z+out+.0005]), [(x+r*.62*math.cos(t), y+r*.62*math.sin(t), z+out+.0005) for t in np.linspace(0, 2*PI, 9)]), (0, 0, 1)), None, segf(x), tag=22) if s.hi else 0
            else: s.h(lathe([(0, .012), (r, .012), (r*1.5, .004), (r*1.7, -.03)], (x, y, z), 'z', 10), None, segf(x), tag=22) if s.hi else 0
            g += [[sg*x, y, z+max(out, 0)+.02] for sg in (1, -1)]
    # ---- tail ----
    def fin(s, F, chart='fin', seg='tail', dorsal=None, B=None, sw='upper', both=False):
        n = getattr(s, "finn", 11) if s.hi else 5; c = cosp(n); S = F.s; top = F.hi; ys = [y for y in S.stations(s.hi)]; G = []
        for y in ys: ch = float(S.ch(y)); yt = foil(c, S.t(y), 0, .3)[1]; G.append(np.stack([F.x0+yt*ch, np.full(n+1, y), float(S.le(y))-c*ch], -1))
        G = A(G); G[-1, :, 0] = F.x0; T = facing(sheet(G), (1, 0, 0)); N = soup_normals(T, 70); e = (np.abs(T[..., 0]-F.x0) < 1e-7) & (T[..., 2] > F.te(T[..., 1])+.12)
        if not both: N[e, 0] = 0
        U = np.stack([-T[..., 2], -T[..., 1]], -1); s.H.add(T, unit(N+1e-12), 0, seg, chart, U)
        if both: T2 = (T*[-1, 1, 1]+[2*F.x0, 0, 0])[:, ::-1]; s.H.add(T2, soup_normals(T2, 70), 0, seg, chart+'I', U[:, ::-1])
        if dorsal and s.hi:
            za, zb, hh, w = dorsal[:4]; ex = dorsal[4] if len(dorsal) > 4 else 1.8; G = []
            for i, z in enumerate(np.linspace(za, zb, 8)): k = i/7; y0 = float(B.top(z)); hk = .003+hh*k**ex; G.append([(u*(.010+w*k), y0-.02*(u > .5)+hk*(1-u)**1.5, z) for u in np.linspace(0, 1, 5)])
            T = facing(sheet(G), (1, .6, 0)); N = soup_normals(T, 70); N[np.abs(T[..., 0]) < 1e-7, 0] = 0; s.H.add(T, unit(N+1e-9), 0, seg, 'dorsal', np.stack([-T[..., 2], -T[..., 1]], -1))
    def stab(s, W, charts=('stabU', 'stabL'), seg='tail'):
        s.wing(W, charts, (seg, seg, seg), caps=False, n=11 if s.hi else 5)
    # ---- glass ----
    def canopy(s, H, z0, z1, frames=(), rails=(), screen=None, aft='cap', sw='upper', n=2.35, yc=.0, skirt=True, rear=None, seg='body', stiff=.0):
        """Glass over her crew. H rows: (z, top, sill, half breadth). frames: (z, width). screen: (foot, head, a): the flat
        pane's lower and upper corner on her +x side, and how far up the first hoop its head joins."""
        f = pchip(H)
        def at(z, a, lift=0.):
            z, a = np.broadcast_arrays(np.asarray(z, float), np.asarray(a, float)); t, sl, w = np.moveaxis(f(z), -1, 0); k = np.clip(a, 0, 1)*PI/2; x = w*np.cos(k)**(2/n); y = sl+(t-sl)*np.sin(k)**(2/n); r = unit(np.stack([x, (y-sl)*.8], -1)+1e-9); return np.stack([np.where(a >= 1, 0, x+r[..., 0]*lift), y+r[..., 1]*lift, z], -1)
        s.hood = at; s.hoodc = yc; gu = lambda P: np.stack([-P[..., 2], -np.arctan2(np.maximum(P[..., 1]-yc, 0), np.abs(P[..., 0])+1e-6)*.46], -1)
        out = lambda m: np.stack([m[:, 0], (m[:, 1]-yc), 0*m[:, 0]], -1); k = max(4, int(abs(z0-z1)/.17)) if s.hi else 3; zz = np.linspace(z0, z1, k+1); aa = np.linspace(0, 1, 11 if s.hi else 5); Z, Q = np.meshgrid(zz, aa, indexing='ij'); G = at(Z, Q); T = facing(sheet(G), out); N = soup_normals(T, 70); N[np.abs(T[..., 0]) < 1e-7, 0] = 0; s.H.add(T, unit(N), 2, seg, 'glass', gu(T))
        glass = lambda S, T, a=38: s.put(S, T, 2, seg, 'glass', a, gu(T))
        if skirt: sk = A([G[:, 0]+[-.006, .030, 0], G[:, 0]+[.010, .030, 0], G[:, 0]+[.016, .024, 0], G[:, 0]+[.020, -.03, 0], G[:, 0]+[.030, -.12, 0]]); s.h(facing(sheet(sk), (1, 0, 0)), sw, seg, 50)
        def hoop(z, w, a0=-.04, a1=1.):
            a = np.linspace(a0, a1, 12); g = A([at(z+dz, a, l) for dz, l in ((w/2, -.004), (w/2, .009), (w/2-.005, .013), (-w/2+.005, .013), (-w/2, .009), (-w/2, -.004))]); s.h(facing(sheet(g), out), sw, seg)
        if s.hi:
            for z, w in frames: hoop(z, w)
            for r in rails: a, w = r[:2]; za, zb = r[2:] if len(r) > 2 else (z0, z1); g = A([[at(z, a+da, l) for z in np.linspace(za, zb, 13)] for da, l in ((-w, -.003), (-w, .009), (w, .009), (w, -.003))]); s.h(facing(sheet(g), out), sw, seg)
        if screen:
            A0, A1, a1 = A(screen[0], float), A(screen[1], float), screen[2]; arch = [at(z0, a) for a in np.linspace(0, a1, 7)]; topa = [at(z0, a) for a in np.linspace(a1, 1, 4)]; m2 = A([-1, 1, 1])
            glass(s.W, facing(tris([A0, A0*m2, A1*m2, A1], [(0, 1, 2, 3)]), (0, .4, 1))); glass(s.H, each(A([[A0, A1, arch[-1]]]+[[A0, arch[i+1], arch[i]] for i in range(6)]), (1, 0, 0)), 50); fx = [A1*[1-i/3, 1, 1]+[0, .004*i, 0] for i in range(4)]; glass(s.H, each(sheet(A([fx, topa])), (0, 1, 0)), 50)
            if s.hi:
                nf = unit(np.cross(A0*m2-A0, A1-A0)); nf = nf*np.sign(nf[2]); ns = np.cross(A1-A0, arch[0]-A0); ns = unit(ns*np.sign(ns[0])); s.h(beam(A0-(A1-A0)*.06, A1+(A1-A0)*.02, unit(nf+ns), .040, .014), sw, seg); s.w(beam(A1, A1*m2, nf+[0, .2, 0], .036, .013), sw, seg); s.w(beam(A0+[0, .015, -.015], A0*m2+[0, .015, -.015], nf, .045, .012), sw, seg)
                s.h(ribbon([A0+(arch[0]-A0)*k+[.002, .004, 0] for k in np.linspace(0, 1, 6)], ns+[0, .5, 0], .046, .014), sw, seg); g = A([[A0+(arch[0]-A0)*k+[dx, dy, 0] for k in np.linspace(0, 1, 6)] for dx, dy in ((.004, .004), (.018, -.05), (.024, -.15))]); s.h(facing(sheet(g), (1, .2, 0)), sw, seg, 60); s.h(beam(A1, arch[-1]+[0, .004, 0], (.5, 1, 0), .030, .012), sw, seg)
        if aft == 'cap':
            C = [at(z1+.01, a)*[.985, 1, 1]-[0, .006, 0] for a in np.linspace(0, 1, 9)]; o = A([0, C[0][1]-.06, z1+.01]); s.h(each(fan(o, C), (0, 0, -1)), None, seg, tag=22)
        return at
    def mast(s, foot, head, w=.040, t=.017, sw='upper', seg='body'):
        a, b = A(foot, float), A(head, float); V = []; k = 8 if s.hi else 4
        for u, q in ((0, 1.), (.5, .76), (1, .5)): p = a+(b-a)*u; V += [(p[0]+t*q*math.sin(2*PI*j/k), p[1], p[2]+w*q*math.cos(2*PI*j/k)) for j in range(k)]
        s.w(turned(tris(V, [(r*k+j, r*k+(j+1) % k, (r+1)*k+(j+1) % k, (r+1)*k+j) for r in range(2) for j in range(k)]+[tuple(range(2*k, 3*k)), tuple(range(k))[::-1]])), sw, seg, 60)
    def wire(s, a, b, r=.004, seg='body', half=False, sw='metal', sag=0.):
        if s.meet: s.late.append(('wire', a, b, half, dict(r=r, seg=seg, half=half, sw=sw, sag=sag))); return
        if s.lod: return
        a, b = A(a, float), A(b, float); P = [a+(b-a)*t-[0, sag*4*t*(1-t), 0] for t in ((0, .25, .5, .75, 1) if sag else (0, 1))]; (s.h if half else s.w)(tube(P, r, 4, False), sw, seg, 80, 7)
    def strut(s, a, b, w, t, sw='lower', seg='body', half=True, k=10, up=(0, 0, 1)):
        """A streamlined strut from a to b: w along her way, t across."""
        if s.meet: s.late.append(('strut', a, b, half, dict(w=w, t=t, sw=sw, seg=seg, half=half, k=k, up=up))); return
        a, b = A(a, float), A(b, float); d = unit(b-a); f = unit(A(up, float)-d*(A(up, float) @ d)); q = np.cross(d, f); k = k if s.hi else 6; an = np.arange(k)*2*PI/k; pr = np.stack([.5*w*np.cos(an)-.06*w*(1-np.cos(an))*.5, .5*t*np.sin(an)*(1+.25*np.cos(an))], -1); V = np.concatenate([p+pr[:, :1]*f+pr[:, 1:]*q for p in (a, b)]); T = turned(tris(V, [(j, (j+1) % k, k+(j+1) % k, k+j) for j in range(k)]+[tuple(range(k))[::-1], tuple(range(k, 2*k))])); (s.h if half else s.w)(T, sw, seg, 60)
    # ---- lofted fairings, scoops, spats ----
    def loft(s, secs, sw, seg='body', half=True, n=None, mouth=None, exit=None, a=60, k=2.4, chart=None, tag=0):
        """Sections (z, x, y, half breadth, half height[, power]) joined into a closed fairing; mouth/exit: how thick a lip round an open end, or None shut."""
        n = n or (18 if s.hi else 8); an = np.arange(n+1)*2*PI/n; G = []
        for q in secs: z, x, y, hw, hh = q[:5]; p = q[5] if len(q) > 5 else k; c, sn = np.cos(an), np.sin(an); G.append(np.stack([x+hw*np.sign(c)*np.abs(c)**(2/p), y+hh*np.sign(sn)*np.abs(sn)**(2/p), np.full(n+1, float(z))], -1))
        G = A(G); cl = lambda m: m-A([np.interp(m[:, 2], *zip(*sorted((q[0], q[1]) for q in secs))), np.interp(m[:, 2], *zip(*sorted((q[0], q[2]) for q in secs))), m[:, 2]]).T; f = s.h if half else s.w; T = facing(sheet(G), cl)
        if chart: s.put(s.H if half else s.W, T, 0, seg, chart, a, np.stack([-T[..., 2], np.where(np.cumsum(np.ones(len(T)))[:, None] > 0, -T[..., 1], 0)], -1))
        else: f(T, sw, seg, a, tag)
        for i, op, d in ((0, mouth, 1), (-1, exit, -1)):
            q = secs[i]; o = A([q[1], q[2], q[0]], float); d *= 1 if secs[0][0] > secs[-1][0] else -1
            if op is None:
                if min(q[3], q[4]) > .004: f(facing(fan(o, G[i]), (0, 0, d)), sw, seg, 30, tag)
            else:
                r = min(q[3], q[4]); g = lambda e, dz: o+(G[i]-o)*[1-e/q[3], 1-e/q[4], 1]+[0, 0, d*dz]; L = A([G[i], g(op*.35, op*.5), g(op, .3*op), g(op*1.05, -op*2), g(op*1.05, -min(.35, r*2))]); f(facing(sheet(L[:4]), (0, 0, d)), sw, seg, 60, tag); f(facing(sheet(L[3:]), lambda m: -(m-o)*[1, 1, 0]), 'duct', seg, 60, tag); f(facing(fan(o-[0, 0, d*min(.35, r*2)], L[-1]), (0, 0, d)), None, seg, tag=22)
        return G
    def stubs(s, B, zs, y, w=.040, h=.034, long=.15, seg='body', out=0.):
        """Exhaust stubs down her side: y a function of z."""
        for z in zs:
            z1 = z-long; ya, yb = y(z), y(z1); xa, xb = float(B.side(z, ya))+out, float(B.side(z1, yb))+out; r = lambda x, y_, z_, w_, h_: [(x-.03, y_-h_, z_), (x+w_-.010, y_-h_, z_), (x+w_, y_-h_+.012, z_), (x+w_, y_+h_-.012, z_), (x+w_-.010, y_+h_, z_), (x-.03, y_+h_, z_)]; V = r(xa, ya, z, w*.45, h*.86)+r(xb, yb, z1, w, h); s.h(turned(tris(V, [(j, (j+1) % 6, 6+(j+1) % 6, 6+j) for j in range(6)]+[tuple(range(6))[::-1], tuple(range(6, 12))])), 'exhaust', seg, tag=3)
            if s.hi: s.h(facing(tris([(xb+.004, yb-h+.008, z1-.001), (xb+w-.008, yb-h+.008, z1-.001), (xb+w-.008, yb+h-.008, z1-.001), (xb+.004, yb+h-.008, z1-.001)], [(0, 1, 2, 3)]), (0, 0, -1)), None, seg, tag=22)
    def pipe(s, pts, r=.06, seg='body', half=True, sw='exhaust'):
        """An exhaust pipe, open at its end."""
        P = A(pts, float); f = s.h if half else s.w; f(tube(P, r, 12 if s.hi else 6), sw, seg, 60, 3); d = unit(P[-1]-P[-2])
        if s.hi: u = unit(np.cross(d, (0, 1, .1))); v = np.cross(d, u); an = np.linspace(0, 2*PI, 13); f(facing(fan(P[-1]+d*.0015, P[-1]+d*.0015+.8*r*(np.cos(an)[:, None]*u+np.sin(an)[:, None]*v)), d), None, seg, tag=22)
    # ---- airscrew ----
    def prop(s, at, R, n=3, spin=None, chord=.22, pitch=2.7, root=.24, name='prop', dirn=1, hub='hub', half=False, tip=.55, cuff=True, square=False):
        """n blades to R on a hub at `at`, stopped as low as they go (none straight up), to clear a hangar's deckhead. spin: a spinner's profile, (radius, ahead of the blades), after end first; or None for a bare hub.
        dirn 1 turns clockwise seen from her tail. Blades are drawn on the charts 'blade' (their front) and 'bladeB'."""
        c0 = A(at, float); S = s.H if half else s.W; f = s.h if half else s.w
        if spin:
            P = [(r, z) for r, z in spin]; T = lathe([(0, P[0][1])]+P, c0, 'z', 32 if s.hi else 12); an = np.arctan2(np.abs(T[..., 0]-c0[0]), T[..., 1]-c0[1]); ap = np.hypot(T[..., 0]-c0[0], T[..., 1]-c0[1]) < 1e-4; am = np.where(ap.any(1), an.sum(1)/np.maximum(1, (~ap).sum(1)), 0)[:, None]; s.put(S, T, 0, name, 'spinner', 45, np.stack([-(T[..., 2]-c0[2]), np.where(ap, am, an)*max(r for r, _ in P)], -1))
        else:
            f(lathe([(0, -.16), (.075, -.16), (.085, -.06), (.085, .06), (.060, .10), (.060, .20), (.045, .235), (0, .24)], c0, 'z', 18 if s.hi else 8), hub, name, 45, 7)
        k = np.linspace(0, 1, 13) if s.hi else A([0, .3, .6, .85, 1]); k = 1-(1-k)**1.35; rs = root+(R-.002-root)*k; u = (rs-root)/(R-root); shape = lerp([(0, .40), (.06, .48), (.16, .70), (.32, .96), (.50, 1.), (.68, .94), (.82, .80), (.91, .62 if not square else .74), (.96, .44 if not square else .62), (.985, .27 if not square else .50), (1, .07 if not square else .34)]); ch = chord*shape(u); tk = lerp([(0, .95), (.06, .60), (.16, .28), (.4, .13), (.7, .085), (1, .07)])(u)
        cc = cosp(7 if s.hi else 3); cl = np.concatenate([cc[::-1], cc[1:-1]]); sd = np.concatenate([np.ones(len(cc)), -np.ones(len(cc)-2)]); G = []; Ug = []
        for r, c_, t_ in zip(rs, ch, tk):
            be = math.atan2(pitch, 2*PI*max(r, .3)); uu = (.42-cl)*c_; v = sd*np.sqrt(np.clip(cl*(1-cl), 0, 1))*t_*c_+.02*c_*np.sin(cl*PI); G.append(np.stack([-dirn*(uu*math.cos(be)+v*math.sin(be)), np.full_like(uu, r), uu*math.sin(be)-v*math.cos(be)], -1)); Ug.append(np.stack([np.full_like(uu, r), uu], -1))
        G, Ug = A(G), A(Ug); wrap = lambda q: np.concatenate([q, q[:, :1]], 1); T = sheet(wrap(G)); ax_ = lambda m: (m*[1, 0, 1]); Uw = wrap(Ug); a, b, c, d = Uw[:-1, :-1], Uw[:-1, 1:], Uw[1:, 1:], Uw[1:, :-1]; U = np.stack([np.stack([a, b, c], -2), np.stack([a, c, d], -2)], 2).reshape(-1, 3, 2)
        if turned(T.copy())[0, 0].tolist() != T[0, 0].tolist(): T, U = T[:, ::-1], U[:, ::-1]
        e = facing(fan(G[-1].mean(0), wrap(G)[-1]), (0, 1, 0)); T = np.concatenate([T, e]); U = np.concatenate([U, np.stack([e[..., 1], 0*e[..., 1]], -1)]); front = fnorm(T)[:, 2] > 0
        for i in range(n):
            an = (i+.5)*2*PI/n; M = A([[math.cos(an), -math.sin(an), 0], [math.sin(an), math.cos(an), 0], [0, 0, 1]]); S.add(T @ M.T+c0, soup_normals(T, 50) @ M.T, 4, name, np.where(front, 'blade', 'bladeB'), U)
            if s.hi and cuff: f(lathe([(0, root*.3), (.062, root*.3), (.066, root), (.055, root+.10), (0, root+.10)], (0, 0, 0), 'y', 14) @ M.T+c0, hub, name, 45, 7)
        s.move(name, kind='prop', at=c0.tolist(), R=R, level=True, pair=half)
    # ---- undercarriage ----
    def wheel(s, c, r, tw, seg, half=True, hub='wheel', axis='x', spokes=0, rim=None):
        f = s.h if half else s.w; rm = rim or r*.50; prof = [(rm, tw*.70), (rm*1.22, tw*.92), (r*.78, tw), (r*.90, tw*.88), (r*.97, tw*.54), (r, tw*.18), (r, -tw*.18), (r*.97, -tw*.54), (r*.90, -tw*.88), (r*.78, -tw), (rm*1.22, -tw*.92), (rm, -tw*.70)] if s.hi else [(rm, tw*.8), (r*.86, tw), (r, tw*.2), (r, -tw*.2), (r*.86, -tw), (rm, -tw*.8)]
        k = 28 if s.hi else 12; a = np.arange(k+1)*2*PI/k; G = A([np.stack([np.full_like(a, c[0]+t), c[1]+q*np.cos(a), c[2]+q*np.sin(a)], -1) for q, t in prof]); T = sheet(G); mid = lambda m: np.stack([m[:, 0]-c[0], *(((m[:, 1:]-A(c[1:]))*(1-r*.72/np.maximum(np.hypot(m[:, 1]-c[1], m[:, 2]-c[2]), 1e-6))[:, None]).T)], -1); f(facing(T, mid), 'tyre', seg, 60, 6)
        f(lathe([(0, -tw*.86), (rm*.30, -tw*.86), (rm*.34, -tw*.55), (rm*.68, -tw*.38), (rm*.90, -tw*.62), (rm*1.03, -tw*.75), (rm*1.03, tw*.75), (rm*.90, tw*.62), (rm*.68, tw*.38), (rm*.34, tw*.55), (rm*.30, tw*.86), (0, tw*.86)], c, 'x', 20 if s.hi else 8), hub, seg)
        if s.hi:
            for i in range(6):
                for sx in (-1, 1): an = i*PI/3; f(facing(fan(A([c[0]+sx*tw*.47, c[1]+rm*.62*math.cos(an), c[2]+rm*.62*math.sin(an)]), [(c[0]+sx*tw*.47, c[1]+rm*.62*math.cos(an)+rm*.13*math.cos(t), c[2]+rm*.62*math.sin(an)+rm*.13*math.sin(t)) for t in np.linspace(0, 2*PI, 9)]), (sx, 0, 0)), None, seg, tag=22)
    def leg(s, hip, wheel, r, tw, up, axis, door=None, seg='gearR', wing=None, inboard=True, rk=.054, slide=.60, lx=None, link=-1, braces=(), sw='leg', well=None, stow=False, hub='wheel', name='gear', fork=False, wellseg='wingInR', doorsw='lower', wellx=None):
        """A main leg: hip and the middle of its wheel, how far it swings (`up`, radians) about `axis` through the hip.
        door: dict(x offset, w half width, R round the wheel, top, cut) - the plate that closes over it.
        well: where on her underside the bay it leaves open is drawn; made by swinging the leg up."""
        hip, wh = A(hip, float), A(wheel, float); sx = 1 if wh[0] > hip[0]+.02 else -1 if wh[0] < hip[0]-.02 else 0; ax = A([hip[0] if lx is None else lx, wh[1], wh[2]]); at = lambda t: hip+(ax-hip)*t; g = lambda T, m=sw, tag=0, a=38: s.h(T, m, seg, a, tag); k = 12 if s.hi else 6; d = unit(ax-hip)
        g(tube([at(-.02), at(.04), at(slide-.04), at(slide-.035), at(slide)], [rk*.93, rk, rk, rk*1.15, rk*1.15], k)); g(tube([at(slide), at(.965 if not fork else .97-r*1.12/np.linalg.norm(ax-hip))], rk*.70, k), 'chrome', 7)
        if fork:
            y = 1-r*1.12/np.linalg.norm(ax-hip); g(box(at(y), (2*tw+.09, .06, .09)))
            for q in (-1, 1): g(beam(at(y)+[q*(tw+.03), 0, 0], wh+[q*(tw+.03), 0, 0], (q, 0, 0), .075, .022))
            g(tube([wh-[tw+.06, 0, 0], wh+[tw+.06, 0, 0]], .020, 8), 'metal', 7)
        else: g(tube([ax-[sx*.03, 0, 0], ax+[sx*.05, 0, 0], wh-[sx*tw*.55, 0, 0]] if sx else [wh-[tw, 0, 0], wh, wh+[tw, 0, 0]], [rk*.84, rk*.88, rk*.74], k))
        s.wheel(wh, r, tw, seg, hub=hub)
        if s.hi:
            fw = A([0, 0, float(link)]); p, q0, r_ = at(slide)+fw*rk, at((slide+.97)/2)+fw*rk*3.1, at(.93)+fw*rk*.8; g(beam(p, q0, (0, 1, link), .050, .014)); g(beam(q0, r_, (0, -1, link), .042, .014)); g(tube([q0-[.035, 0, 0], q0+[.035, 0, 0]], .012, 8), 'metal', 7)
            g(tube([at(.08)-fw*rk*1.15, at(slide*.85)-fw*rk*1.2, at(slide+.04)-fw*rk*1.9, at(.80)-fw*rk*1.6, at(.94)-fw*rk*.7], .007, 6), 'tyre', 6)
        if door:
            dx = hip[0]+door['x']; R_ = door.get('R', 0); hw = door.get('w', .11); xc = lambda y: hip[2]+(wh[2]-hip[2])*(y-hip[1])/(wh[1]-hip[1]); ty = door['top']; cut = door.get('cut', -.6)
            if R_:
                yn = wh[1]+math.sqrt(max(R_**2-(hw+.02)**2, 1e-4)); a0, a1 = math.atan2(yn-wh[1], -(hw+.02)), math.atan2(R_*cut, -R_*math.sqrt(1-cut**2)); a1 += 2*PI if a1 < a0 else 0; L = [(xc(ty)-hw, ty), (xc((ty+yn)/2)-hw, (ty+yn)/2), (xc(yn)-hw, yn+.05)]+[(wh[2]+R_*math.cos(t), wh[1]+R_*math.sin(t)) for t in np.linspace(a0, a1, 11 if s.hi else 4)]; Rr = [(xc(ty)+hw, ty), (xc((ty+yn)/2)+hw, (ty+yn)/2), (xc(yn)+hw, yn+.05)]+[(2*wh[2]-z, y) for z, y in L[3:]]
            else: ye = door['foot']; L = [(xc(y)-hw*k_, y) for y, k_ in ((ty, 1), ((ty+ye)/2, 1), (ye+.06, 1), (ye, .75))]; Rr = [(xc(y)+hw*k_, y) for y, k_ in ((ty, 1), ((ty+ye)/2, 1), (ye+.06, 1), (ye, .75))]
            m = 6 if s.hi else 2; o = door.get('side', 1 if door['x'] > 0 else -1); F = A([[(dx-o*door.get('bend', .03)*min(1, ((j/m-.5)*2)**2), lz[1]+(rz[1]-lz[1])*j/m, lz[0]+(rz[0]-lz[0])*j/m) for j in range(m+1)] for lz, rz in zip(L, Rr)]); To = facing(sheet(F+[o*.012, 0, 0]), (o, 0, 0)); Ti = facing(sheet(F), (-o, 0, 0)); s.put(s.H, To, 0, seg, 'door', 40, np.stack([-To[..., 2], -To[..., 1]], -1)); g(Ti, 'doorin')
            ring = np.concatenate([F[:, 0], F[-1, 1:], F[::-1, -1][1:], F[0, ::-1][1:]]); T = sheet(A([ring, ring+[o*.012, 0, 0]])); c = ring.mean(0); g(each(T, lambda mm: (mm-c)*[0, 1, 1]), doorsw)
            if s.hi:
                for t in (.22, .50, .90): g(tube([at(t), (dx, at(t)[1], at(t)[2])], .012, 6))
        axis = unit(A(axis, float)); s.move(name+'R', pair='gear', kind='gear', at=hip.tolist(), axis=axis.tolist(), up=up, stow=stow)
        for b, nm in zip(braces, ('S', 'U')):       # a stay on a hinge of its own in the wing: stiff with the leg, its head came up through the top of her
            top, foot = A(b[0], float), at(b[1]); v = foot-top; k_ = next((t for t in np.linspace(0, PI, 181) if (rot(axis, math.copysign(t, up)) @ v)[1] > -.04), PI/2); q = name+nm+'R'
            if s.hi: s.h(tube([top, foot], b[2] if len(b) > 2 else .022, 8), sw, q, 38)
            s.move(q, pair='gear', kind='gear', at=top.tolist(), axis=axis.tolist(), up=math.copysign(k_, up), stow=stow, stay=True)
        if well and s.hi:
            M = rot(axis, up); f = lambda p: hip+M @ (A(p, float)-hip); c = f(wh); print(name, 'wheel goes to', c.round(2), 'ahead of it', round(float(wing.le(c[0]))-c[2]-r, 2), 'to the leading edge') if wing else 0; rr = r+.03; hz = f(at(.02)); surf = well.get('surf', wing); side = -1; v = A([c[0]-hz[0], c[2]-hz[2]]); L = np.linalg.norm(v); v = v/L; q = A([-v[1], v[0]]); hw = well.get('w', .115); a0 = math.asin(min(1, hw/rr)); an = np.linspace(PI+a0, -PI+PI*2-a0+PI, 24)
            ring = [A([c[0], c[2]])+rr*(math.cos(t)*v+math.sin(t)*q) for t in np.linspace(PI-a0, -PI+a0, 24)]; h0 = A([hz[0], hz[2]])-v*.06; poly = [tuple(h0+q*hw)]+[tuple(p) for p in ring]+[tuple(h0-q*hw)]
            s.well(poly, surf, wellseg, well.get('trim', 'lower'), well.get('off', .006))
    def well(s, poly, W, seg, trim='lower', off=.006, name='wellR'):
        from mathutils.geometry import delaunay_2d_cdt
        from mathutils import Vector
        P = A(poly); lo, hi = P.min(0), P.max(0); pts = [Vector(p) for p in poly]; inner = [Vector((x, z)) for x in np.arange(lo[0]+.05, hi[0], .10) for z in np.arange(lo[1]+.04, hi[1], .08)]
        v, _, f, *_ = delaunay_2d_cdt(pts+inner, [], [list(range(len(pts)))], 1, 1e-6); T = each(tris([W.pt(p.x, p.y, -1, -off) for p in v], f), (0, -1, 0)); s.wells_.append(poly); pp = list(poly)+[poly[0]]; cut = getattr(W, 'clip', None); out = name[:-1]+'X'+name[-1]
        if cut and T[..., 0].max() > cut+.02 and T[..., 0].min() < cut-.02:       # a bay that runs across her fold is two pieces
            T = clip(T, T, T[..., :2], 0, cut)[0]; far = T.mean(1)[:, 0] > cut; s.move(out, kind='well', pair=True, seg='wingOut'+seg[-1], body=True)
        else: far = np.zeros(len(T), bool); cut = None
        for f_, nm in ((~far, name), (far, out)): s.put(s.H, T[f_], 0, nm, 'well', 60, np.stack([T[f_][..., 0], -T[f_][..., 2]], -1))
        for (xa, za), (xb, zb) in zip(pp, pp[1:]):
            q = [((xa, za), (xb, zb))]
            if cut and (xa-cut)*(xb-cut) < 0: zc = za+(zb-za)*(cut-xa)/(xb-xa); q = [((xa, za), (cut, zc)), ((cut, zc), (xb, zb))]
            for (x0, z0), (x1, z1) in q: s.h(beam(W.pt(x0, z0, -1, -.004), W.pt(x1, z1, -1, -.004), (0, -1, 0), .018, .012), trim, out if cut and (x0+x1)/2 > cut else name)
        s.move(name, kind='well', pair=True, seg=seg, body=True)
    def tailwheel(s, hinge, wheel, r, up=-1.5, tw=None, sw='leg', solid=False, name='gearT', fixed=False, door=None, doorsw='lower'):
        hz, c = A(hinge, float), A(wheel, float); seg = 'tail' if fixed else name; tw = tw or r*.32; q = c-hz; el = hz+A([0, q[1]*.45, q[2]*.35]); s.w(tube([hz+[0, .06, 0], el, el+[0, -.015, 0]], [.030, .026, .034], 10 if s.hi else 6), sw, seg)
        for x in (-1, 1): s.w(beam((x*(tw+.012), el[1]-.005, el[2]), (x*(tw+.012), c[1], c[2]), (x, 0, 0), .040, .010), sw, seg)
        if s.hi: s.w(box((0, el[1]-.008, el[2]), (2*tw+.045, .022, .045)), sw, seg); s.w(tube([(-tw-.028, c[1], c[2]), (tw+.028, c[1], c[2])], .012, 8), 'metal', seg, tag=7)
        s.w(lathe([(r*.5, tw*.76), (r*.82, tw), (r, tw*.41), (r, -tw*.41), (r*.82, -tw), (r*.5, -tw*.76)], c, 'x', 18 if s.hi else 8), 'tyre', seg, 60, 6); s.w(lathe([(0, -tw*.76), (r*.5, -tw*.76), (r*.5, tw*.76), (0, tw*.76)], c, 'x', 12 if s.hi else 6), 'wheel', seg)
        if not fixed: s.move(name, kind='gear', at=hz.tolist(), axis=[1, 0, 0], up=up, body=False)
        else: s.meta['twheel'] = None
        s.tw = (c, r)
    def hook(s, a, b, seg='tail', r=.016, y=False):
        """An arrester hook lying along her belly from a to b."""
        if s.lod: return
        a, b = A(a, float), A(b, float); d = unit(b-a); s.w(tube([a, a+(b-a)*.5, b], r, 8), 'metal', seg, tag=7); s.w(tube([b, b+d*.05+[0, -.012, 0], b+d*.085+[0, -.045, 0], b+d*.06+[0, -.075, 0], b+d*.02+[0, -.070, 0]], [r, r*1.2, r*1.2, r, r*.6], 8), 'metal', seg, tag=7); s.w(box(a+[0, .008, 0], (.075, .035, .09)), 'metal', seg, tag=7)
    # ---- crew places ----
    def pit(s, B, z0, z1, x, floor, seg='body', seat=None, panel=True, rim='upper', sill=.030, stick=True, inside=20, back=None):
        """An open cockpit: call fuselage with cuts=[(z0, z1, x, 'top')] and this for what is in it."""
        if s.lod: return
        zz = np.linspace(z1, z0, 8); top = A([(x, float(B.top(z, x)), z) for z in zz]); s.h(facing(sheet(A([top, top*[1, 0, 1]+[0, floor, 0]])), (-1, 0, 0)), None, seg, tag=inside)
        for z, d in ((z1, -1), (z0, 1)): C = A([(xx, float(B.top(z, xx)), z) for xx in np.linspace(0, x, 6)]); s.h(facing(sheet(A([C, C*[1, 0, 1]+[0, floor, 0]])), (0, 0, d)), None, seg, tag=inside)
        s.h(facing(tris([(0, floor, z1), (x, floor, z1), (x, floor, z0), (0, floor, z0)], [(0, 1, 2, 3)]), (0, 1, 0)), None, seg, tag=22); s.h(ribbon(top-[.004, .001, 0], (.25, 1, 0), sill, .014), rim, seg)
        for z in (z0, z1): s.h(ribbon([(xx, float(B.top(z, xx)), z) for xx in np.linspace(0, x, 5)], (0, 1, 0), sill, .014), rim, seg)
        if seat is not None: z, y = seat; s.w(box((0, y, z), (.36, .05, .32)), None, seg, tag=s.seatTag); s.w(box((0, y+.03, z), (.32, .05, .28)), None, seg, tag=24); s.w(box((0, y+.24, z-.18), (.36, .44, .04)), None, seg, tag=s.seatTag)
        if panel:
            y = float(B.top(z1, 0)); s.w(box((0, y-.20, z1-.035), (1.75*x, .26, .02)), None, seg, tag=22)
            for dx, dy, r in ((-.13, -.14, .045), (0, -.13, .050), (.13, -.14, .045), (-.07, -.25, .038), (.07, -.25, .038)): s.w(lathe([(r, 0), (r, -.012), (r*.82, -.014)], (dx*x/.26, y+dy, z1-.045), 'z', 12), 'dial', seg, tag=21); s.w(facing(fan(A([dx*x/.26, y+dy, z1-.0585]), [(dx*x/.26+r*.8*math.cos(t), y+dy+r*.8*math.sin(t), z1-.0585) for t in np.linspace(0, 2*PI, 11)]), (0, 0, -1)), 'dial', seg, tag=21)
        if stick: s.w(tube([(0, floor, (z0+z1)/2+.12), (0, floor+.30, (z0+z1)/2+.06), (0, floor+.36, (z0+z1)/2+.06)], [.012, .012, .018], 8), 'metal', seg, tag=7)
    def screen(s, z, y, w, h, rake=.22, sw='upper', seg='body', deep=.16):
        """A little three-paned windscreen before an open cockpit."""
        if s.lod: return
        a0, a1 = A([w*.42, y, z]), A([w*.36, y+h, z-rake]); b0, b1 = A([w, y-.04, z-deep]), A([w*.80, y+h*.86, z-deep-rake*.85]); m = A([-1, 1, 1]); gl = lambda S, T: s.put(S, T, 2, seg, 'misc:pane', 38); gl(s.W, facing(tris([a0, a0*m, a1*m, a1], [(0, 1, 2, 3)]), (0, 0, 1))); gl(s.H, facing(tris([a0, b0, b1, a1], [(0, 1, 2, 3)]), (1, 0, .5))); gl(s.W, facing(tris([a0, a0*m, a1*m, a1], [(0, 1, 2, 3)]), (0, 0, -1))-[0, 0, .006]); gl(s.H, facing(tris([a0, b0, b1, a1], [(0, 1, 2, 3)]), (-1, 0, -.5))-[.006, 0, 0])
        for p, q in ((a0, a1), (a1, b1), (a0, b0), (b0, b1)): s.h(tube([p, q], .010, 6), sw, seg)
        s.w(tube([a1, a1*m], .010, 6), sw, seg); s.w(tube([a0, a0*m], .012, 6), sw, seg)
    def man(s, at, look=1, seg='crew', h=1., cap='leather'):
        """One of her crew, to the waist: drawn in the air, not on the deck. `at` the middle of his head."""
        if s.lod: return
        o = A(at, float); d = look; s.w(lathe([(0, .135), (.05, .125), (.088, .085), (.104, .02), (.100, -.05), (.080, -.10), (.055, -.13)], o, 'y', 14), cap, seg, 60, 24); s.w(lathe([(0, .02), (.055, .012), (.066, -.02), (.05, -.05)], (0, 0, 0), 'z', 10)*[1, 1.15, d]+o+[0, -.03, d*.066], 'skin', seg, 60, 24)
        for x in (-.032, .032): s.w(lathe([(0, .012), (.026, .008), (.030, -.012)], (0, 0, 0), 'z', 10)*[1, 1, d]+o+[x, .008, d*.098], 'dial', seg, 60, 21)
        s.w(turned(np.concatenate([tube([o+[0, -.10, -.01*d], o+[0, -.17, -.02*d], o+[0, -.26, -.02*d], o+[0, -.50, -.0*d]], [.06, .115, .155, .150], 14, True, 1.42)])), 'suit', seg, 60, 24)
        for x in (-1, 1): s.w(tube([o+[x*.19, -.22, -.02*d], o+[x*.23, -.40, .05*d], o+[x*.12, -.47, .22*d]], [.058, .052, .040], 8), 'suit', seg, 60, 24)
    def rear_gun(s, at, muzzle=.87, twin=False, pan=True, ring=.205, ringy=-.20, seg='body', drum='metal'):
        """A gunner's gun on its ring, laid aft about `at`."""
        g = A(at, float); f = lambda T, a=38, sw='metal': s.w(T+g, sw, 'gun', a, 7)
        for dx in ((-.055, .055) if twin else (0,)):
            f(box((dx, 0, -.06), (.050, .075, .40))); L = muzzle; f(tube([(dx, .008, -.26), (dx, .008, -.26-.6*(L-.26)), (dx, .008, -.262-.6*(L-.26)), (dx, .008, -L+.04), (dx, .008, -L+.035), (dx, .008, -L)], [.024, .024, .012, .011, .017, .017], 10 if s.hi else 5))
            if s.hi:
                if pan: f(lathe([(0, .042), (.10, .042), (.108, .050), (.108, .066), (.100, .074), (.05, .082), (0, .082)], (dx, 0, -.08), 'y', 20))
                f(box((dx, -.03, .16), (.03, .10, .05))); f(box((dx, .062, -.60), (.008, .035, .012))); f(box((dx, .10, .08), (.008, .04, .012)))
        if s.hi:
            f(tube([(-.075, -.02, .17), (.075, -.02, .17)], .010, 6)); f(tube([(0, -.04, -.03), (0, ringy, .0)], .015, 8))
            if ring: s.w(tube([(ring*math.sin(t), g[1]+ringy, g[2]+ring*math.cos(t)) for t in np.linspace(0, 2*PI, 25)], .011, 6, False), 'metal', seg, 60, 7)
        s.move('gun', kind='gun', at=g.tolist(), level=True, muzzle=[0, .008, -muzzle])
    # ---- what she drops ----
    def torpedo(s, at, long, r, name='store', load=None, loads=None, sw='fish', head='warhead', headl=.95, box_tail=0., fins=.30, incl=0., red=False):
        """A torpedo at `at` (its middle): warhead, air vessel, afterbody, fins and two airscrews; box_tail: the wooden tail the Navy of Japan hung on hers."""
        c = A(at, float); L = long/2; M = rot((1, 0, 0), incl); k = 18 if s.hi else 8; f = lambda T, w_, a=60, tag=12: s.w(T @ M.T+c, w_, name, a, tag); nose = [(0, L), (r*.40, L-.03), (r*.72, L-.11), (r*.93, L-.24), (r, L-.42)]; f(lathe(nose+[(r, L-headl), (0, L-headl)], (0, 0, 0), 'z', k), head); f(lathe([(0, L-headl-.002), (r, L-headl-.002), (r, -L+1.15), (r*.94, -L+.80), (r*.72, -L+.45), (r*.42, -L+.18), (r*.30, -L+.10), (0, -L+.10)], (0, 0, 0), 'z', k), sw)
        for z in (L-headl-.02, L-headl-1.9 if long > 4.5 else 0, -L+1.18):
            if s.hi: f(lathe([(r*1.0, .02), (r*1.018, .012), (r*1.018, -.012), (r*1.0, -.02)], (0, 0, z), 'z', k), 'metal', 40)
        for i in range(4):
            a = i*PI/2; q = A([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]]); T = tris([(-.004, r*.35, -L+.62), (-.004, r*1.12, -L+.42), (-.004, r*1.12, -L+.22), (-.004, r*.26, -L+.17), (.004, r*.35, -L+.62), (.004, r*1.12, -L+.42), (.004, r*1.12, -L+.22), (.004, r*.26, -L+.17)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)]); f(turned(T) @ q.T, sw, 30)
        if s.hi:
            for z, d in ((-L+.10, 1), (-L+.03, -1)):
                for i in range(4): a = i*PI/2+.4*d; q = A([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]]); f(turned(tris([(-.05, r*.25, z+.02*d), (.05, r*.25, z-.02*d), (.045, r*.86, z-.012*d), (-.045, r*.86, z+.012*d), (-.05, r*.25, z+.02*d-.006), (.05, r*.25, z-.02*d-.006), (.045, r*.86, z-.012*d-.006), (-.045, r*.86, z+.012*d-.006)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])) @ q.T, 'brass', 30)
            f(lathe([(0, .10), (r*.28, .10), (r*.24, -.04), (0, -.05)], (0, 0, -L), 'z', 10), 'brass')
        if box_tail:
            z0, z1, h = -L+.55, -L-box_tail, r*1.5
            for sx in (-1, 1): f(box((sx*h, 0, (z0+z1)/2), (.022, 2*h*.72, z0-z1)), 'wood', 38)
            for sy in (-1, 1): f(box((0, sy*h*.78, (z0+z1)/2-.03), (2*h, .022, (z0-z1)*.72)), 'wood', 38)
        s.move(name, kind='store', at=c.tolist(), level=True, len=long, r=r, load=load, loads=loads, tilt=incl)
    def bomb(s, at, long, r, name='store', load=None, loads=None, pair=False, incl=0., wing=False, seg=None, swing=None):
        """A bomb: a stand-in the game's own of her navy (bombModel.js) is fitted to, its fat end the finned one."""
        c = A(at, float); L = long/2; S = s.H if pair else s.W; k = 12; s.put(S, lathe([(0, L), (r*.16, L), (r*.42, L*.81), (r*.79, L*.49), (r, L*.11), (r, -L*.49), (r*.79, -L*.78), (r*.42, -L*.94), (0, -L)], c, 'z', k), 12, name+('R' if pair else ''), 'misc:bomb', 60)
        s.move(name+('R' if pair else ''), kind='store', bomb=True, at=c.tolist(), level=True, len=long, r=r, load=load, loads=loads, pair=pair, wing=wing or None, seg=seg)
        if swing: s.moves[name].update(at=list(swing[0]), axis=[1., 0, 0], open=swing[1])
    def trapeze(s, hinge, at, r, open=-.7, name='trapeze'):
        """The yoke that throws a bomb clear of her airscrew: two arms from `hinge` to the bomb's trunnions. Give the bomb `swing=(hinge, open)`."""
        h, c = A(hinge, float), A(at, float); s.w(tube([h-[r*.75, 0, 0], h+[r*.75, 0, 0]], .020, 10 if s.hi else 5), 'metal', name, tag=7)
        for x in (-1, 1): s.w(tube([h+[x*r*.75, 0, 0], h*.75+c*.25+[x*(r+.035), 0, 0], c+[x*(r+.035), 0, 0], c+[x*r*.94, 0, 0]], .017, 8 if s.hi else 4), 'metal', name, tag=7)
        s.move(name, kind='door', at=h.tolist(), axis=[1., 0, 0], open=open)
    def rack(s, at, w=.10, h=.10, long=.55, arms=(.16, -.16), r=.19, seg='body', half=False, sw='metal'):
        """The crutch a store hangs from: at its top, the store's back `h` below."""
        c = A(at, float); f = s.h if half else s.w; f(box(c+[0, -h*.25, 0], (w, h*.5, long)), sw, seg, tag=7)
        if s.hi:
            for z in arms:
                for x in (-1, 1): f(tube([c+[x*w*.4, -h*.3, z], c+[x*r*.62, -h*.62, z], c+[x*r*.70, -h-r*.22, z]], .012, 6), sw, seg, tag=7)
    def bay(s, B, z0, z1, x, roof, name='bayR', open=1.35, tag=20):
        """A bay behind two doors (fuselage's `doors`): its walls, roof and frames, and the doors' hinges."""
        s.door_move(name, (x, float(B.low((z0+z1)/2, x)), (z0+z1)/2), open)
        if s.lod: return
        zz = np.linspace(z0, z1, 9); lo = A([(x, float(B.low(z, x)), z) for z in zz]); s.h(facing(sheet(A([lo, lo*[1, 0, 1]+[0, roof, 0]])), (-1, 0, 0)), None, 'body', tag=tag); s.h(facing(sheet(A([[(0, roof, z) for z in zz], [(x, roof, z) for z in zz]])), (0, -1, 0)), None, 'body', tag=tag)
        for z, d in ((z0, 1), (z1, -1)): C = A([(q, float(B.low(z, q)), z) for q in np.linspace(0, x, 6)]); s.h(facing(sheet(A([C, C*[1, 0, 1]+[0, roof, 0]])), (0, 0, d)), None, 'body', tag=tag)
        for z in np.arange(z0+.3, z1-.1, .42): y = float(B.low(z, x)); s.h(beam((x-.001, y+.02, z), (x-.001, roof, z), (-1, 0, 0), .035, .022), None, 'body', tag=21); s.h(beam((0, roof-.001, z), (x, roof-.001, z), (0, -1, 0), .035, .022), None, 'body', tag=21)
    def ball(s, at, r, gun=(0, .02), long=1.05, ring=True, seg='body', collar='upper'):
        """A power turret: a glazed ball with its frames, that turns with the gun in it."""
        c = A(at, float); k = 16 if s.hi else 8; a = np.linspace(-.42*PI, PI/2, 11 if s.hi else 6); prof = [(max(r*math.cos(t), 0), r*math.sin(t)) for t in a]; T = lathe(prof, c, 'y', 2*k); s.put(s.W, T, 2, 'gun', 'glass', 80, np.stack([-T[..., 2], -np.arctan2(np.maximum(T[..., 1]-s.hoodc, 0), np.abs(T[..., 0])+1e-6)*.46], -1))
        if s.hi:
            e = r+.006
            for y0 in (-.02, r*.52): q = math.sqrt(e*e-y0*y0); s.w(tube([c+[q*math.sin(t), y0, q*math.cos(t)] for t in np.linspace(0, 2*PI, 37)], .011, 6, False), collar, 'gun', 70)
            for ph in (0, PI/3, 2*PI/3): s.w(tube([c+[e*math.cos(t)*math.sin(ph), e*math.sin(t), e*math.cos(t)*math.cos(ph)] for t in np.linspace(-.1, PI+.1, 25)], .009, 6, False), collar, 'gun', 70)
            s.w(lathe([(r*1.02, -.10), (r*1.10, -.10), (r*1.11, -.03), (r*1.03, .0), (r*1.015, -.01)], c+[0, -r*.18, 0], 'y', 32), collar, seg, 60); s.w(facing(fan(c+[0, -r*.80, 0], [c+[r*.6*math.sin(t), -r*.80, r*.6*math.cos(t)] for t in np.linspace(0, 2*PI, 17)]), (0, 1, 0)), None, 'gun', tag=22)
        g = c+[gun[0], gun[1], 0]; b = A([0, 0, -1.]); s.w(tube([g+b*r*.88, g+b*(r+.30), g+b*(r+.30), g+b*long], [.032, .030, .019, .017], 10 if s.hi else 5), 'metal', 'gun', tag=7); s.w(tube([g+b*(long-.05), g+b*(long+.012)], .023, 10 if s.hi else 5), 'metal', 'gun', tag=7)
        s.w(box(g+b*r*.86, (.10, .13, .10)), 'metal', 'gun', tag=7); s.move('gun', kind='gun', at=c.tolist(), level=True, muzzle=[gun[0], gun[1], -long-.02])
    # ---- on the water ----
    def pontoon(s, B, x=0., chart='float', seg='body', rudder=None, cleats=(), sw='lower', gap=.30, nq=18, rail=None):
        """A float, about its own middle line, x out on each side (0: one, on her centreline). B's rows as a fuselage's,
        with n below 1 for a V bottom and its step two rows a centimetre apart. rudder: (z of its stock, top, foot, chord)."""
        def draw():
            s.fuselage(B, chart=chart, seg=seg, gap=gap, nq=nq, cap=False, crease=42)
            if not s.hi: return
            for z in cleats: y = float(B.top(z)); s.w(box((0, y+.030, z), (.10, .022, .030)), 'metal', seg, tag=7); s.w(tube([(0, y-.02, z), (0, y+.03, z)], .013, 8), 'metal', seg, tag=7)
            z, r = B.hi, .05; y = float(B.f(z)[3]); s.w(lathe([(0, .035), (r*.7, .025), (r, -.01), (r*1.15, -.07), (r*.9, -.10)], (0, y, z), 'z', 14), 'tyre', seg, 60, 6)       # the rubber on its nose
            if rail: za, zb, hx_ = rail; s.h(tube([(hx_, float(B.top(za, hx_))-.02, za), (hx_, float(B.top(za, hx_))+.05, za-.04), (hx_, float(B.top(zb, hx_))+.05, zb+.04), (hx_, float(B.top(zb, hx_))-.02, zb)], .011, 6), 'metal', seg, tag=7)
        def fin():
            z, t, b, c = rudder; T = sheet(A([[(0, y, z+.02), (.022, y, z-.03), (.016, y, z-c*.5), (0, y, z-c*k)] for y, k in ((t, .82), (t-(t-b)*.3, 1), (b+(t-b)*.15, .95), (b, .60))])); s.h(facing(T, (1, 0, 0)), sw, seg, 50); s.h(facing(tris([(0, b, z+.02), (.022, b, z-.03), (.016, b, z-c*.5), (0, b, z-c*.6)], [(0, 1, 2, 3)]), (0, -1, 0)), sw, seg)
            s.w(tube([(0, t-.05, z), (0, t+.10, z)], .020, 8), 'metal', seg, tag=7)
        both = lambda: (draw(), fin() if rudder and s.hi else 0)
        s.beside(x, both) if x else both()
    def tipfloat(s, B, x, seg='wingOutR', chart='tipfloat', cleats=()): s.pontoon(B, x, chart, seg, cleats=cleats, gap=.28, nq=14)
    def door_move(s, name, at, open): s.move(name, kind='door', pair=True, at=list(at), axis=[0, 0, 1], open=open, level=True)
    def seat(s):
        """With `meet` set, struts and wires are drawn last, each run on until its ends are in what they meet, if that is within a hand."""
        from mathutils.bvhtree import BVHTree
        from mathutils import Vector as V
        L, s.late, s.meet = s.late, [], False; h = np.concatenate([A(q).reshape(-1, 3, 3) for q in s.H.P]); w = np.concatenate([A(q).reshape(-1, 3, 3) for q in s.W.P]); T = np.concatenate([h, h[:, ::-1]*[-1, 1, 1], w]); t = BVHTree.FromPolygons(T.reshape(-1, 3).tolist(), [(3*i, 3*i+1, 3*i+2) for i in range(len(T))]); q = [(A(a, float), A(b, float)) for _, a, b, *_ in L]
        def off(p, a, b): d = b-a; u = np.clip((p-a) @ d/(d @ d), 0, 1); return np.linalg.norm(a+d*u-p)
        for i, (kind, _, _, _, k) in enumerate(L):
            ends = []
            for e, o in (q[i], q[i][::-1]):
                c, n, _, d = t.find_nearest(V(e.tolist())); u = unit(e-o); free = (e-A(c)) @ A(n) > 0 and d > .004
                if free and min((off(e, *x) for j, x in enumerate(q) if j != i), default=9) > .035:
                    hit = t.ray_cast(V(e.tolist()), V(u.tolist()), min(.30, 3*d))[0]; into = .02 if kind == 'strut' else .005
                    if hit is not None: e = A(hit)+u*into
                    elif d < .16: e = A(c)-A(n)*into
                    else: print('  loose end', kind, e.round(2), 'by', round(d, 3))
                ends.append(e)
            getattr(s, kind)(*ends, **k)
    def done(s):
        if s.meet: s.seat()
        return s.H.done(), s.W.done()
