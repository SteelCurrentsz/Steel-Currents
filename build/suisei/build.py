"""Every piece of the Suisei, off shape.py. `build(lod)` gives (half, whole):
what is drawn on her +x side and again across her middle line, and what is not."""
from shape import *

def lin(a, b, n): return np.linspace(a, b, n+1)
def cosp(n): return (1-np.cos(np.linspace(0, PI, n+1)))/2

def build(lod=False):
    H, W = Soup(), Soup(); hi = not lod
    def put(S, T, tag, seg, mode, angle=38): S.add(T, soup_normals(T, angle), tag, seg, mode)
    def green(S, T, seg='body', a=38): put(S, T, 0, seg, 'misc:green', a)
    def grey(S, T, seg='body', a=38): put(S, T, 0, seg, 'misc:grey', a)
    def metal(S, T, seg='body', a=38): put(S, T, 7, seg, 'misc:metal', a)
    side = lambda s: s     # the half's pieces are named for +x: R, Stbd

    # ---- fuselage ----
    zs = np.array([3.45, 3.36, 3.24, 3.10, 2.94, 2.74, 2.50, 2.25, 2.00, 1.75, 1.55, 1.40, 1.30, 1.20, 1.05, .88, .70, .45, .2, -.1, -.4, -.7, -.95, -1.2, -1.42, -1.6, -1.8, -2.02, -2.25, -2.5, -2.8, -3.1, -3.4, -3.7, -4.0, -4.3, -4.6, -4.85, -5.05, -5.22, -5.38, -5.52, -5.64, -5.74, -5.82, -5.87, -5.90, -5.92])
    if lod: zs = np.array([3.45, 3.1, 2.7, 2.0, 1.40, .8, 0, -1.42, -2.02, -2.8, -4.0, -5.0, -5.5, -5.78, -5.90, -5.92])
    qs = np.concatenate([lin(0, 1, 13), lin(1, 2, 14)[1:]]) if hi else lin(0, 2, 10)
    Z, Q = np.meshgrid(zs, qs, indexing='ij'); Zl = np.where(Z > 2.0, 2.0+(Z-2.0)*(lip(Q)-2.0)/1.45, Z)
    G = body(Zl, Q)
    # arc round her from her widest line, for the picture
    fine = np.linspace(0, 2, 241); arc = np.zeros_like(Zl)
    for i in range(len(zs)):
        for j in range(len(qs)):
            C = body(np.full(241, Zl[i, j]), fine); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]); arc[i, j] = np.interp(qs[j], fine, L)-L[120]
    T, N = grid(G); 
    if (T[len(T)//2].mean(0)[0] > 0) and np.cross(T[len(T)//2][1]-T[len(T)//2][0], T[len(T)//2][2]-T[len(T)//2][0])[0] < 0: T, N = grid(G, True); fl = True
    else: fl = False
    uv = np.stack([3.5-Zl, arc+.96], -1)
    a, b, c, d = uv[:-1, :-1], uv[:-1, 1:], uv[1:, 1:], uv[1:, :-1]; UV = np.stack([np.stack([a, b, c], -2), np.stack([a, c, d], -2)], 2).reshape(-1, 3, 2)
    if fl: UV = UV[:, ::-1]
    N[np.abs(T[..., 0]) < 1e-6, 0] = 0; N = unit(N)
    P, U = T, UV
    for ax, at in ((2, TAIL), (2, BAY[1]), (2, BAY[2]), (0, BAY[0]), (2, WELL[1]), (2, WELL[2]), (0, WELL[0])):
        if lod and (ax, at) != (2, TAIL): continue
        P, N, U, _ = clip(P, N, U, ax, at)
    c = P.mean(1); seg = np.full(len(P), 'body', object); seg[c[:, 2] < TAIL] = 'tail'
    if hi:
        bay = (c[:, 0] < BAY[0]) & (c[:, 1] < -.5) & (c[:, 2] > BAY[1]) & (c[:, 2] < BAY[2]); seg[bay] = 'bayStbd'
        hole = (c[:, 0] < WELL[0]) & (c[:, 1] > .2) & (c[:, 2] > WELL[1]) & (c[:, 2] < WELL[2]); k = ~hole
        H.add(P[k], N[k], 0, seg[k], 'fus', U[k])
        inn = P[bay]-N[bay]*.014; H.add(inn[:, ::-1], -N[bay][:, ::-1], 20, 'bayStbd', 'none')
    else: H.add(P, N, 0, seg, 'fus', U)

    # ---- the scoop under her nose ----
    q = np.linspace(1.10, 2, 15 if hi else 7); L0 = body(lip(q), q); mid = np.array([0, -.40, 0]); d2 = L0*[1, 1, 0]-mid; u2 = unit(d2); f = smooth((q-1.10)/.25)[:, None]
    Lm = L0-u2*.012*f+[0, 0, .016]*f; L1 = L0-u2*.030*f; L2 = body(np.full_like(q, 2.62), q); L2 = L2-unit(L2*[1, 1, 0]-mid)*.05
    T, _ = grid(np.array([L0, Lm, L1, L1*.3+L2*.7, L2]), True); put(H, T, 0, 'body', 'misc:duct', 70)
    qa = np.linspace(.85, 2, 12 if hi else 6); th = qa*PI/2; rz = [3.44, 3.1, 2.61]; R = [.398, .392, .37]
    UC = np.array([np.stack([r*np.sin(th), THRUST+r*np.cos(th), np.full_like(th, z)], -1) for z, r in zip(rz, R)]); UC[..., -1, 0] = 0
    T, _ = grid(UC); put(H, T, 0, 'body', 'misc:green', 70)
    # the faces of her radiator and oil cooler
    a_ = np.linspace(1.0, 2, len(q)); inn = np.stack([.37*np.sin(a_*PI/2), THRUST+.37*np.cos(a_*PI/2), np.full_like(a_, 2.63)], -1); inn[-1, 0] = 0
    T, _ = grid(np.array([inn, L2+[0, 0, .01]])); T = np.array([t if np.cross(t[1]-t[0], t[2]-t[0])[2] > 0 else t[::-1] for t in T]); put(H, T, 0, 'body', 'rad')
    if hi:
        x = np.linspace(0, .335, 7); y = -.505+.085*(x/.335)**2; top = np.stack([x, y, np.full_like(x, 2.87)], -1); nose = top+[0, -.008, .016]; bot = top+[0, -.016, 0]; bk = lambda p: p*[1, 1, 0]+[0, 0, 2.63]
        T, _ = grid(np.array([bk(top), top, nose, bot, bk(bot)])); T = T if np.cross(T[0][1]-T[0][0], T[0][2]-T[0][0])[1] > 0 else T[:, ::-1]; put(H, T, 0, 'body', 'misc:duct')
        for x in (.12, .24): grey(H, box((x, -.33, 2.74), (.012, .30, .22)))
        # the door she lets the hot air out of
        y0 = -.60; gx = lambda z, y: float(side_x(z, y)); pts = [(gx(z, y)+l, y, z) for z, l in ((2.30, .004), (1.98, .05)) for y in (-.72, -.52)]
        V = [pts[0], pts[1], pts[3], pts[2]]; V += [tuple(np.array(p)-[.012, 0, 0]) for p in V]; grey(H, turned(tris(V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])))
        put(H, tris([(gx(2.0, -.72)+.003, -.72, 2.02), (gx(2.0, -.52)+.003, -.52, 2.02), (gx(1.95, -.52)+.046, -.52, 1.99), (gx(1.95, -.72)+.046, -.72, 1.99)], [(0, 1, 2, 3)])[:, ::-1], 22, 'body', 'none')
        # a small scoop low on her chin, one each side
        grey(H, lathe([(0, .16), (.030, .10), (.040, 0), (.036, -.02)], (.17, -.80, 2.42), 'z', 10))

    # ---- exhausts ----
    ey = lambda z: .035+.055*(z-2.5)
    ez = np.linspace(2.965, 2.105, 6)
    if hi:
        for z in ez:
            z1 = z-.166; ya, yb = ey(z), ey(z1); xa, xb = float(side_x(z, ya)), float(side_x(z1, yb)); h = .042
            r = lambda x, y, z, w, h: [(x-.03, y-h, z), (x+w-.010, y-h, z), (x+w, y-h+.012, z), (x+w, y+h-.012, z), (x+w-.010, y+h, z), (x-.03, y+h, z)]
            V = r(xa, ya, z, .024, h-.006)+r(xb, yb, z1, .058, h+.002); F = [(j, (j+1) % 6, 6+(j+1) % 6, 6+j) for j in range(6)]+[tuple(range(6))[::-1]]
            T = turned(tris(V, F+[tuple(range(6, 12))])); put(H, T, 3, 'body', 'misc:exhaust')
            V = [(xb+.004, yb-h+.008, z1-.001), (xb+.050, yb-h+.008, z1-.001), (xb+.050, yb+h-.008, z1-.001), (xb+.004, yb+h-.008, z1-.001)]; put(H, tris(V, [(0, 1, 2, 3)])[:, ::-1], 22, 'body', 'none')
        n = 9; G = []
        for t in np.linspace(0, 1, n):
            z = 3.30-.35*t; y = ey(z); r = np.sqrt(max(0, 1-(1-t)**2)); a = np.linspace(-PI/2, PI/2, 9); xs = side_x(z, y+.050*r*np.sin(a)); G.append(np.stack([xs-.004+.040*r*np.cos(a), y+.050*r*np.sin(a), np.full(9, z)], -1))
        T, _ = grid(np.array(G)); T = T if np.cross(T[40][1]-T[40][0], T[40][2]-T[40][0])[0] > 0 else T[:, ::-1]; green(H, T, a=60)
        P0 = [(float(side_x(z, ey(z)+.066))+.004, ey(z)+.062, z) for z in np.linspace(3.02, 1.90, 8)]
        green(H, ribbon(P0, (1, .25, 0), .016, .012))
    else:
        put(H, box((.452, .02, 2.45), (.075, .085, 1.02)), 3, 'body', 'misc:exhaust')
    # her supercharger's intake, on the port side alone
    n = 12 if hi else 5; na = 14 if hi else 8; G = []
    for t in np.linspace(0, 1, n):
        z = 2.62-1.42*t; y = .245-.055*t; r = (1 if t < .55 else math.sqrt(max(0, 1-((t-.55)/.45)**2.2))); a = np.linspace(-PI/2, PI/2, na); xs = side_x(z, y+.092*r*np.sin(a)); G.append(np.stack([xs-.006+.088*r*np.cos(a)**.8, y+.092*r*np.sin(a), np.full(na, z)], -1))
    G = np.array(G); T, _ = grid(G); k = len(T)//3; T = T if np.cross(T[k][1]-T[k][0], T[k][2]-T[k][0])[0] > 0 else T[:, ::-1]; put(W, T, 0, 'body', 'pipe', 60)
    rim = G[0]; cm = rim.mean(0); T, _ = grid(np.array([rim, rim+(cm-rim)*.12+[0, 0, .012], rim+(cm-rim)*.20])); T = np.array([t if np.cross(t[1]-t[0], t[2]-t[0])[2] > 0 else t[::-1] for t in T]); green(W, T, a=70)
    e = rim+(cm-rim)*.20; T = np.array([[cm, e[i], e[i+1]] for i in range(na-1)]); T = np.array([t if np.cross(t[1]-t[0], t[2]-t[0])[2] > 0 else t[::-1] for t in T]); put(W, T+[0, 0, -.004], 22, 'body', 'none')

    # ---- wing ----
    n = 15 if hi else 8
    xs = np.array([ROOT, 1.0, 1.4, 1.8, 2.2, 2.6, 3.0, CLIP, 3.8, 4.2, 4.5, 4.75, 4.95, 5.12, 5.27, 5.40, 5.51, 5.60, 5.67, 5.715, 5.742]) if hi else np.array([ROOT, 2.0, CLIP, 4.5, 5.1, 5.45, 5.65, 5.742])
    G = np.array([wing_loop(x, n) for x in xs]); G[-1] = G[-1]*[1, 0, 1]+[0, G[-1][:, 1].mean(), 0]
    T, _ = grid(G); k = 2*(n//2); T = T if np.cross(T[k][1]-T[k][0], T[k][2]-T[k][0])[1] > 0 else T[:, ::-1]
    N = soup_normals(T, 75); up = np.tile(np.repeat(np.arange(2*n) < n, 2), len(xs)-1); outb = np.repeat(np.arange(len(xs)-1) >= list(xs).index(CLIP), 4*n)
    U = np.stack([T[..., 0]-.36, 1.85-T[..., 2]], -1)
    H.add(T, N, 0, np.where(outb, 'wingOutR', 'wingInR'), np.where(up, 'wingU', 'wingL'), U)
    for x, segs in ((ROOT, ('body', 'wingInR')), (CLIP, ('wingInR', 'wingOutR'))):
        if lod: break
        L = wing_loop(x, n); m = len(L); L = (L-L.mean(0))*.95+L.mean(0); up_, lo_ = L[:n+1], L[n:][::-1]; T, _ = grid(np.array([up_, lo_]))
        for s_, dx in zip(segs, (-.006, .006)): put(H, T*[0, 1, 1]+[x+dx, 0, 0], 22, s_, 'none')       # dark: a light one shows as specks along the joint
    # the fillet at its root
    L = wing_loop(ROOT, n); cc = (L[0, 2]-L[:, 2])/(L[0, 2]-L[n, 2]); fore = cc; sgn = np.where(np.arange(2*n+1) <= n, 1, -1)
    zb = 1.835+(L[:, 2]-L[n, 2])*(1.835+1.36)/(L[n, 2]-L[0, 2]); h = np.where(sgn > 0, .125, .075)*np.sin(np.clip(fore, 0, 1)*PI)**.6*np.where(sgn > 0, 1, .9); yb = L[:, 1]+sgn*h; yb += .02*(1-fore)
    B = np.stack([side_x(zb, yb)-.006, yb, zb], -1); C = np.stack([B[:, 0]+.30*(ROOT-B[:, 0]), L[:, 1]-sgn*.0, L[:, 2]*.75+zb*.25], -1)
    t = np.linspace(0, 1, 8 if hi else 5)[:, None, None]; G = (1-t)**2*L+2*t*(1-t)*C+t*t*B
    T, _ = grid(G); T = T[:, ::-1] if np.cross(T[k][1]-T[k][0], T[k][2]-T[k][0])[1] < 0 else T
    N = soup_normals(T, 75); up = np.tile(np.repeat(np.arange(2*n) < n, 2), len(t)-1); wn = {}
    H.add(T, N, 0, 'body', np.where(up, 'wingU', 'wingL'), np.stack([T[..., 0]-.36, 1.85-T[..., 2]], -1))
    if hi:
        for x in (.92, 1.75, 2.58, 3.30):       # her flaps' hinges, faired
            z = hinge_z(x)-.02; y = wing_at(x, z, -1); a = np.linspace(-PI/2, PI/2, 7); G = [np.stack([x+.022*r*np.sin(a), y+.004-.030*r*np.cos(a), np.full(7, z+dz)], -1) for r, dz in ((.02, .13), (.7, .08), (1, 0), (.8, -.10), (.4, -.19), (.02, -.24))]
            T, _ = grid(np.array(G)); T = T if np.cross(T[18][1]-T[18][0], T[18][2]-T[18][0])[1] < 0 else T[:, ::-1]; grey(H, T, 'wingInR', 60)
        # dive brakes, shut up against the wing ahead of the flaps
        for x0, x1 in ((.76, 1.58), (1.64, 2.46), (2.52, 3.34)):
            V = []
            m = 5; X = np.linspace(x0, x1, m); fr = []
            for dz, l in ((.20, .003), (.20, .013), (.02, .013), (.02, .003)): fr.append([(x, wing_at(x, hinge_z(x)+dz, -1)-l, hinge_z(x)+dz) for x in X])
            T, _ = grid(np.array(fr+[fr[0]])); T = T if (np.cross(T[2*m-2][1]-T[2*m-2][0], T[2*m-2][2]-T[2*m-2][0]))[1] < 0 else T[:, ::-1]
            for j, sg in ((0, -1), (m-1, 1)): E_ = np.array([[fr[0][j], fr[a][j], fr[a+1][j]] for a in (1, 2)]); T = np.concatenate([T, E_ if np.cross(E_[0][1]-E_[0][0], E_[0][2]-E_[0][0])[0]*sg > 0 else E_[:, ::-1]])
            n_ = unit(np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0])); H.add(T, soup_normals(T), 0, 'brakeR', np.where(n_[:, 1] < -.7, 'brake', 'misc:grey'))
            for x in np.linspace(x0+.06, x1-.06, 5): grey(H, beam((x, wing_at(x, hinge_z(x)+.185, -1)-.012, hinge_z(x)+.185), (x, wing_at(x, hinge_z(x)+.035, -1)-.012, hinge_z(x)+.035), (0, -1, 0), .022, .012), 'brakeR')
        # an aileron's balance and the tie-down ring
        metal(H, tube([(4.05, wing_at(4.05, .85, -1)+.005, .87), (4.05, wing_at(4.05, .85, -1)-.03, .85), (4.05, wing_at(4.05, .83, -1)+.005, .83)], .006, 6), 'wingOutR')
        # pressure head, port wing only (+x)
        y = wing_at(4.62, wing_le(4.62)-.01, 1)-.02; metal(W, tube([(4.62, y, wing_le(4.62)-.06), (4.62, y, wing_le(4.62)+.16), (4.62, y, wing_le(4.62)+.17), (4.62, y, wing_le(4.62)+.38)], [.016, .014, .009, .007], 8), 'wingOutR')
        for sx, col, sg in ((1, 'red', 'wingOutR'), (-1, 'blue', 'wingOutL')):
            x = 5.33; z = wing_le(x); y = wing_at(x, z-.02, 1)-.012; T = lathe([(0, .045), (.018, .035), (.027, .010), (.027, -.03), (0, -.05)], (x, y, z-.005), 'z', 10)*[sx, 1, 1]; put(W, turned(T), 2, sg, 'misc:'+col, 60)

    # ---- tail ----
    n = 11 if hi else 5; c = cosp(n); ys = np.array([.18, .40, .65, .90, 1.12, 1.27, 1.39, 1.48, 1.545, 1.585, 1.607]) if hi else np.array([.18, .9, 1.3, 1.5, 1.6])
    G = []
    for y in ys: L, T_ = float(fin_le(y)), float(fin_te(y)); _, yt = foil(c, .088, 0, .3); G.append(np.stack([yt*(L-T_), np.full(n+1, y), L-c*(L-T_)], -1))
    G = np.array(G); G[-1, :, 0] = 0; T, _ = grid(G); T = T if np.cross(T[8][1]-T[8][0], T[8][2]-T[8][0])[0] > 0 else T[:, ::-1]
    N = soup_normals(T, 70); e = (np.abs(T[..., 0]) < 1e-7) & (T[..., 2] > fin_te(T[..., 1])+.2); N[e, 0] = 0; H.add(T, unit(N), 0, 'tail', 'fin', np.stack([-3.95-T[..., 2], 1.66-T[..., 1]], -1))
    # a fairing where her fin meets her spine
    zf = np.linspace(-3.45, -4.25, 7); G = []
    for i, z in enumerate(zf): s = i/6; y0 = float(BODY(z)[0]); hh = .003+.135*s**1.8; G.append([(w*(.010+.055*s), y0-.02*(w > .5)+hh*(1-w)**1.5, z) for w in np.linspace(0, 1, 5)])
    T, _ = grid(np.array(G)); T = T if np.cross(T[20][1]-T[20][0], T[20][2]-T[20][0])[0] > 0 else T[:, ::-1]
    if hi: N = soup_normals(T, 70); N[np.abs(T[..., 0]) < 1e-7, 0] = 0; H.add(T, unit(N+1e-9), 0, 'tail', 'misc:green')
    xs = np.array([.10, .30, .6, 1.0, 1.4, 1.75, 1.95, 2.12, 2.26, 2.38, 2.47, 2.54, 2.58, 2.605]) if hi else np.array([.10, 1.0, 1.95, 2.35, 2.55, 2.605])
    cl = np.concatenate([c[::-1], c[1:]]); sd = np.concatenate([np.ones(n+1), -np.ones(n)]); G = []
    for x in xs: L, T_ = float(stab_le(x)), float(stab_te(x)); _, yt = foil(cl, .085, 0, .3); G.append(np.stack([np.full(2*n+1, x), .195+sd*yt*(L-T_), L-cl*(L-T_)], -1))
    G = np.array(G); G[-1, :, 1] = .195; T, _ = grid(G); k = 2*(n//2); T = T if np.cross(T[k][1]-T[k][0], T[k][2]-T[k][0])[1] > 0 else T[:, ::-1]
    up = np.tile(np.repeat(np.arange(2*n) < n, 2), len(xs)-1); H.add(T, soup_normals(T, 70), 0, 'tail', np.where(up, 'stabU', 'stabL'), np.stack([T[..., 0]-.06, -3.98-T[..., 2]], -1))
    if hi:
        C = body(np.full(len(qs), TAIL), qs)*[.95, .95, 1]; T = np.array([[(0, 0, TAIL), C[i], C[i+1]] for i in range(len(C)-1)]); put(H, T+[0, 0, .006], 22, 'body', 'none'); put(H, T-[0, 0, .006], 22, 'tail', 'none')

    # ---- hood ----
    zz = np.linspace(.84, -1.42, 13 if hi else 4); aa = np.linspace(0, 1, 11 if hi else 5); Zg, Ag = np.meshgrid(zz, aa, indexing='ij'); G = hood(Zg, Ag)
    T, _ = grid(G); o = lambda T, k=0: T if (np.cross(T[k][1]-T[k][0], T[k][2]-T[k][0]) @ (T[k].mean(0)-[0, .55, T[k].mean(0)[2]])) > 0 else T[:, ::-1]
    T = o(T); N = soup_normals(T, 70); N[np.abs(T[..., 0]) < 1e-7, 0] = 0; H.add(T, unit(N), 2, 'body', 'glass')
    sk = np.array([G[:, 0]+[-.006, .030, 0], G[:, 0]+[.010, .030, 0], G[:, 0]+[.016, .024, 0], G[:, 0]+[.020, -.03, 0], G[:, 0]+[.030, -.14, 0]]); T, _ = grid(sk); k = len(T)-4; T = T if np.cross(T[k][1]-T[k][0], T[k][2]-T[k][0])[0] > 0 else T[:, ::-1]; green(H, T, a=50)
    A0, A1 = np.array([.135, .700, 1.37]), np.array([.128, 1.030, .985]); a1 = .80; arch = [hood(.84, a) for a in np.linspace(0, a1, 7)]; topa = [hood(.84, a) for a in np.linspace(a1, 1, 4)]
    fr = tris([A0, A0*[-1, 1, 1], A1*[-1, 1, 1], A1], [(0, 1, 2, 3)]); put(W, fr if np.cross(fr[0][1]-fr[0][0], fr[0][2]-fr[0][0])[2] > 0 else fr[:, ::-1], 2, 'body', 'glass')
    T = np.array([[A0, A1, arch[-1]]]+[[A0, arch[i+1], arch[i]] for i in range(6)]); T = np.array([t if np.cross(t[1]-t[0], t[2]-t[0])[0] > 0 else t[::-1] for t in T]); put(H, T, 2, 'body', 'glass', 50)
    fx = [A1*[1-i/3, 1, 1]+[0, .004*i, 0] for i in range(4)]; T, _ = grid(np.array([fx, topa])); T = np.array([t if np.cross(t[1]-t[0], t[2]-t[0])[1] > 0 else t[::-1] for t in T]); put(H, T, 2, 'body', 'glass', 50)
    def hoop(z, w, m=12):
        a = np.linspace(-.04, 1, m); G = np.array([hood(z+dz, a, l) for dz, l in ((w/2, -.004), (w/2, .009), (w/2-.005, .013), (-w/2+.005, .013), (-w/2, .009), (-w/2, -.004))]); T, _ = grid(G); T = o(T, 4*(m-1)+6); green(H, T)
    if hi:
        for z, w in ((.84, .060), (.44, .024), (.03, .060), (-.32, .024), (-.66, .064), (-1.04, .024), (-1.40, .055)): hoop(z, w)
        for a in (.36,):
            G = np.array([[hood(z, a+da, l) for z in np.linspace(.84, -1.40, 13)] for da, l in ((-.030, -.003), (-.030, .009), (.030, .009), (.030, -.003))]); T, _ = grid(G); green(H, o(T, 26))
        nf = np.cross(A0*[-1, 1, 1]-A0, A1-A0); nf = nf*np.sign(nf[2]); ns = np.cross(A1-A0, arch[0]-A0); ns = ns*np.sign(ns[0]); m2 = lambda v: v*[-1, 1, 1]
        green(H, beam(A0-(A1-A0)*.06, A1+(A1-A0)*.02, unit(unit(nf)+unit(ns)), .040, .014))
        green(W, beam(A1, m2(A1), nf+np.array([0, 40, 0])*0+[0, .2, 0], .036, .013)); green(W, beam(A0+[0, .020, -.022], m2(A0)+[0, .020, -.022], nf, .045, .012))
        e = lambda s: np.array([A0[0]+(arch[0][0]-A0[0])*s, 0, A0[2]+(arch[0][2]-A0[2])*s])
        pt = []
        for s in np.linspace(0, 1, 6):
            p = e(s); t_, b_, w_, m_, nu, nl = BODY(p[2]); ys = m_+(t_-m_)*(1-(p[0]/w_)**nu)**(1/nu); p[1] = max(ys, A0[1]+(arch[0][1]-A0[1])*s); pt.append(p+[.004, .004, 0])
        green(H, ribbon(pt, ns*.8/np.linalg.norm(ns)+[0, .5, 0], .046, .014)); T, _ = grid(np.array([pt, [q+np.array([.022, -.05, 0]) for q in pt], [q+np.array([.030, -.16, 0]) for q in pt]])); green(H, T if np.cross(T[0][1]-T[0][0], T[0][2]-T[0][0])[0] > 0 else T[:, ::-1], a=60)
        # a quarter-light's bar, from the sill to her windscreen's side
        green(H, beam(A1*.0+arch[-1]*.0+np.array([.128, 1.03, .985]), arch[-1]+[0, .004, 0], (.5, 1, 0), .030, .012))
        # a bulkhead inside her hood's after end, the gunner's headrest on it
        C = [hood(-1.41, a)*[.985, 1, 1]-[0, .006, 0] for a in np.linspace(0, 1, 9)]; T = np.array([[(0, .40, -1.41), C[i], C[i+1]] for i in range(8)]+[[(0, .40, -1.41), (C[0][0], .40, -1.41), C[0]]]); T = np.array([t if np.cross(t[1]-t[0], t[2]-t[0])[2] < 0 else t[::-1] for t in T]); put(H, T, 22, 'body', 'none')
        metal(W, box((0, .56, -1.43), (.30, .13, .03)))

    # ---- the gunner's place ----
    if hi:
        x, z0, z1 = WELL; zz = np.linspace(z1, z0, 7); top = [(x, float(body_y(z, x)), z) for z in zz]
        wall = np.array([top, [(x, -.18, z) for z in zz]]); T, _ = grid(wall); put(H, T if np.cross(T[0][1]-T[0][0], T[0][2]-T[0][0])[0] < 0 else T[:, ::-1], 20, 'body', 'none')
        for z, sg in ((z1, -1), (z0, 1)):
            C = [(xx, float(body_y(z, xx)), z) for xx in np.linspace(0, x, 5)]; T, _ = grid(np.array([C, [(xx, -.18, z) for xx in np.linspace(0, x, 5)]])); put(H, np.array([t if np.cross(t[1]-t[0], t[2]-t[0])[2]*sg > 0 else t[::-1] for t in T]), 20, 'body', 'none')
        put(H, tris([(0, -.18, z1), (x, -.18, z1), (x, -.18, z0), (0, -.18, z0)], [(0, 1, 2, 3)]), 22, 'body', 'none')
        green(H, ribbon(np.array(top)-[.004, .001, 0], (.25, 1, 0), .030, .012))
        C = [(xx, float(body_y(z0, xx)), z0) for xx in np.linspace(0, x, 4)]
        green(H, ribbon(C, (.2, 1, 0), .030, .012))
        for z in (-1.55, -1.72, -1.89): put(H, box((x-.012, .12, z), (.02, .56, .018)), 21, 'body', 'none')
        put(W, box((0, .02, -1.62), (.36, .05, .30)), 21, 'body', 'none'); put(W, box((0, .05, -1.62), (.32, .04, .27)), 24, 'body', 'none')
        for y in (.02, .20): metal(H, lathe([(0, -.03), (.085, -.03), (.092, -.02), (.092, .02), (.085, .03), (0, .03)], (.19, y, -1.90), 'x', 16))
        a = np.linspace(0, 2*PI, 25); R = [(.205*math.sin(t), GUN[1]-.20, GUN[2]+.205*math.cos(t)) for t in a]; metal(W, tube(R, .011, 6, False), a=60)
        for sx, sz in ((.14, .14), (.14, -.14)): metal(H, tube([(sx, GUN[1]-.20, GUN[2]+sz), (sx+.05, .36, GUN[2]+sz)], .010, 6))
        # the glazed decking behind him
        sec = lambda s, a: np.array([.232*(1-s)**.62*math.cos(a*PI/2)**.9, (.40-.02*s)+(.285-.165*s)*math.sin(a*PI/2)**.9, -2.05-.60*s]); S_ = np.linspace(0, 1, 7); A_ = np.linspace(0, 1, 8)
        G = np.array([[sec(s, a) for a in A_] for s in S_]); G[:, -1, 0] = 0; T, _ = grid(G); T = o(T); N = soup_normals(T, 70); N[np.abs(T[..., 0]) < 1e-7, 0] = 0; H.add(T, unit(N+1e-9), 2, 'body', 'glass')
        def rib(pts, w, up_):
            green(H, ribbon(pts, [np.array(p)-[0, .3, p[2]] for p in pts] if up_ is None else up_, w, .011))
        rib([sec(0, a)+[0, 0, -.012] for a in np.linspace(0, 1, 9)], .036, None); rib([sec(.42, a) for a in np.linspace(0, 1, 8)], .020, None); rib([sec(s, .42) for s in np.linspace(0, .9, 6)], .020, (1, .8, 0)); rib([sec(s, 1)*[0, 1, 1] for s in S_], .026, (0, 1, 0))
        C = G[0]; T = np.array([[(0, .40, -2.052), C[i], C[i+1]] for i in range(7)]); put(H, np.array([t if np.cross(t[1]-t[0], t[2]-t[0])[2] > 0 else t[::-1] for t in T]), 22, 'body', 'none')

    # ---- what stands on her ----
    m = [(0, .93, -.655, .040, .017), (0, 1.25, -.70, .031, .013), (0, 1.56, -.745, .021, .009)]; V = []; k = 8 if hi else 4
    for x, y, z, lz, lx in m: V += [(lx*math.sin(2*PI*j/k), y, z+lz*math.cos(2*PI*j/k)) for j in range(k)]
    F = [(r*k+j, r*k+(j+1) % k, (r+1)*k+(j+1) % k, (r+1)*k+j) for r in range(2) for j in range(k)]+[tuple(range(2*k, 3*k))]; green(W, turned(tris(V, F+[tuple(range(k))[::-1]])), a=60)
    k = 14 if hi else 6
    metal(W, tube([(0, .872, 1.12), (0, .882, 1.70), (0, .884, 1.705), (0, .885, 1.76), (0, .886, 1.88), (0, .887, 1.90), (0, .888, 1.985), (0, .888, 1.99)], [.024, .024, .029, .037, .037, .043, .043, .036], k))
    if hi:
        put(W, lathe([(0, 0), (.034, 0)], (0, .888, 1.993), 'z', 14), 2, 'body', 'misc:clear')
        for z, y1 in ((1.50, .865), (1.86, .855)):
            y0 = float(BODY(z)[0])-.02; metal(W, tube([(0, y0, z), (0, y1, z)], .010, 6)); metal(W, box((0, y0+.028, z), (.07, .022, .10)))
        metal(W, box((0, .925, 1.60), (.014, .035, .05)))
        # hook, and the bumper her tail stands on
        by = lambda z: float(BODY(z)[1]); P = [(0, by(z)-.020, z) for z in np.linspace(-3.55, -4.55, 5)]; metal(W, tube(P, .014, 8), 'tail')
        metal(W, tube([(0, by(-4.55)-.020, -4.55), (0, by(-4.62)-.030, -4.63), (0, by(-4.66)-.065, -4.665), (0, by(-4.64)-.088, -4.63), (0, by(-4.60)-.080, -4.60)], [.014, .017, .017, .014, .008], 8), 'tail'); metal(W, box((0, by(-3.52)-.012, -3.52), (.075, .035, .09)), 'tail')
        put(W, lathe([(0, .03), (.014, .02), (.018, 0), (.012, -.02), (0, -.03)], (0, -.06, -5.925), 'z', 8), 2, 'tail', 'misc:clear', 60)
        # a step and hand-holds up her port side
        for z in (.35, -.62): put(W, tube([(float(side_x(z, -.02))-.01, -.02, z-.07), (float(side_x(z, -.02))+.022, -.02, z-.06), (float(side_x(z, -.02))+.022, -.02, z+.06), (float(side_x(z, -.02))-.01, -.02, z+.07)], .007, 6), 7, 'body', 'misc:metal')

    # ---- bomb bay ----
    x, z0, z1 = BAY
    if hi:
        roof = -.525; zz = np.linspace(z1, z0, 10); q_ = [(x, float(low_y(z, x)), z) for z in zz]; T, _ = grid(np.array([q_, [(x, roof, z) for z in zz]])); put(H, T if np.cross(T[0][1]-T[0][0], T[0][2]-T[0][0])[0] < 0 else T[:, ::-1], 20, 'body', 'none')
        for z, sg in ((z1, -1), (z0, 1)):
            C = [(xx, float(low_y(z, xx)), z) for xx in np.linspace(0, x, 6)]; T, _ = grid(np.array([C, [(xx, roof, z) for xx in np.linspace(0, x, 6)]])); put(H, np.array([t if np.cross(t[1]-t[0], t[2]-t[0])[2]*sg > 0 else t[::-1] for t in T]), 20, 'body', 'none')
        T = tris([(0, roof, z1), (x, roof, z1), (x, roof, z0), (0, roof, z0)], [(0, 1, 2, 3)]); put(H, T if np.cross(T[0][1]-T[0][0], T[0][2]-T[0][0])[1] < 0 else T[:, ::-1], 20, 'body', 'none')
        for z in np.linspace(z1-.2, z0+.2, 6): lo = float(low_y(z, x))+.03; put(H, box((x-.012, (lo-.525)/2, z), (.022, -.525-lo, .022)), 21, 'body', 'none'); put(H, box((x/2, roof-.012, z), (x, .022, .022)), 21, 'body', 'none')
        # the crutch
        put(W, box((0, roof-.012, STORE[2]), (.10, .03, .55)), 22, 'body', 'none')
        for z in (.10, .42): put(H, tube([(.03, roof-.01, z), (.17, roof-.02, z), (.185, roof-.07, z)], .010, 6), 22, 'body', 'none')
        for i, z in enumerate(np.linspace(z1-.12, z0+.12, 7)):     # a door's stiffeners
            C = [(xx, float(low_y(z, xx))+.016, z) for xx in np.linspace(.03, x-.02, 5)]
            put(H, ribbon(C, (0, 1, 0), .02, .014), 21, 'bayStbd', 'none')
        L_, R_ = 1.85, .19; put(W, lathe([(0, .925), (.08, .87), (.15, .72), (.19, .45), (.19, -.1), (.15, -.45), (.08, -.75), (.03, -.925), (0, -.925)], STORE, 'z', 16), 12, 'store', 'misc:bomb', 60)
        for a in range(4): put(W, box((.13*math.cos(a*PI/2+PI/4)+0, STORE[1]+.13*math.sin(a*PI/2+PI/4), STORE[2]-.77), (.13, .13, .30)), 12, 'store', 'misc:bomb')

    # ---- airscrew ----
    c0 = np.array(PROP); prof = []
    for t in np.sin(np.linspace(0, PI/2, 16 if hi else 9)): prof.append((.400*(1-t**1.95)**.60 if t < 1 else 0, 3.462+.858*t))
    T = lathe([(0, 3.44), (.385, 3.44), (.395, 3.448)]+prof, (0, THRUST, 0), 'z', 32 if hi else 12); put(W, T, 0, 'prop', 'spinner', 45)
    rs = np.array([.26, .36, .46, .60, .78, .96, 1.12, 1.27, 1.39, 1.48, 1.545, 1.583, 1.598]) if hi else np.array([.3, .6, 1.0, 1.4, 1.598])
    ch = np.interp(rs, [.26, .36, .46, .60, .78, .96, 1.12, 1.27, 1.39, 1.48, 1.545, 1.583, 1.6], [.085, .10, .135, .178, .212, .220, .212, .190, .160, .128, .092, .055, .02]); tk = np.interp(rs, [.26, .36, .5, .8, 1.2, 1.6], [.95, .62, .26, .13, .085, .07])
    cc = cosp(7 if hi else 3); cl = np.concatenate([cc[::-1], cc[1:-1]]); sd = np.concatenate([np.ones(len(cc)), -np.ones(len(cc)-2)]); G = []
    for r, c_, t_ in zip(rs, ch, tk):
        be = math.atan2(2.75, 2*PI*r)*(1 if r > .4 else 1); u = np.where(np.ones_like(cl) > 0, (.42-cl)*c_, 0); v = sd*np.sqrt(np.clip(cl*(1-cl), 0, 1))*2*t_*c_*.5+.02*c_*np.sin(cl*PI)
        G.append(np.stack([-u*math.cos(be)-v*math.sin(be), np.full_like(u, r), u*math.sin(be)-v*math.cos(be)], -1))
    G = np.array(G); G = np.concatenate([G, G[:, :1]], 1); T0, _ = grid(G); end = G[-1][:-1]; T0 = np.concatenate([T0, tris(end, [tuple(range(len(end)))])]); T0 = turned(T0)
    cuff = lathe([(.0, .23), (.062, .23), (.062, .34), (.055, .40), (.050, .40)], (0, 0, 0), 'y', 14)
    for i in range(3):
        a = i*2*PI/3; M = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
        W.add(T0 @ M.T+c0, soup_normals(T0, 50) @ M.T, 4, 'prop', 'blade')
        if hi: put(W, cuff @ M.T+c0, 22, 'prop', 'none')

    # ---- the gunner's Type 92 ----
    g = np.array(GUN); mg = lambda T, a=38: metal(W, T+g, 'gun', a)
    mg(box((0, .0, -.06), (.050, .075, .40))); mg(tube([(0, .008, -.26), (0, .008, -.62), (0, .008, -.625), (0, .008, -.83), (0, .008, -.835), (0, .008, -.87)], [.024, .024, .012, .011, .017, .017], 10 if hi else 5))
    if hi:
        mg(lathe([(0, .042), (.10, .042), (.108, .050), (.108, .066), (.100, .074), (.05, .082), (0, .082)], (0, 0, -.08), 'y', 20)); mg(box((0, -.03, .16), (.03, .10, .05))); mg(tube([(-.055, -.02, .17), (.055, -.02, .17)], .010, 6)); mg(tube([(0, -.04, -.03), (0, -.20, .0)], .015, 8)); mg(box((0, .062, -.60), (.008, .035, .012))); mg(box((0, .10, .08), (.008, .04, .012)))

    # ---- main legs ----
    lx, ly, lz = LEG; wx, wy, wz, wr = WHEEL; hip = np.array(LEG); ax = np.array([lx, wy, wz]); d = unit(ax-hip); at = lambda t: hip+(ax-hip)*t; leg = lambda T, m_='misc:leg', tag=0, a=38: put(H, T, tag, 'gearR', m_, a); k = 12 if hi else 6
    leg(tube([at(-.02), at(.04), at(.56), at(.565), at(.60)], [.050, .054, .054, .062, .062], k)); leg(tube([at(.60), at(.965)], .038, k), 'misc:chrome', 7)
    leg(tube([(lx+.03, wy, wz), (lx-.05, wy, wz), (wx+.055, wy, wz)], [.045, .048, .040], k)); 
    tw = .088; prof = [(.150, .062), (.185, .080), (.235, tw), (.272, .078), (.296, .048), (wr, .016), (wr, -.016), (.296, -.048), (.272, -.078), (.235, -tw), (.185, -.080), (.150, -.062)]
    if lod: prof = [(.15, .07), (.26, .088), (wr, .02), (wr, -.02), (.26, -.088), (.15, -.07)]
    a = np.arange((28 if hi else 12)+1)*2*PI/(28 if hi else 12); G = np.array([np.stack([np.full_like(a, wx+t), wy+r*np.cos(a), wz+r*np.sin(a)], -1) for r, t in prof]); T, _ = grid(G); T = turned(T); put(H, T, 6, 'gearR', 'misc:tyre', 60)
    leg(lathe([(0, -.075), (.045, -.075), (.05, -.05), (.10, -.035), (.135, -.055), (.155, -.066), (.155, .066), (.135, .055), (.10, .035), (.05, .05), (0, .05)], (wx, wy, wz), 'x', 20 if hi else 8), 'misc:hub')
    if hi:
        fw = np.array([0, 0, 1.]); p, q0, r = at(.60)+fw*-.055, at(.78)+fw*-.17, at(.95)+fw*-.045      # the scissors behind it
        leg(beam(p, q0, (0, 1, -1), .050, .014)); leg(beam(q0, r, (0, -1, -1), .042, .014)); leg(tube([q0-[.035, 0, 0], q0+[.035, 0, 0]], .012, 8), 'misc:metal', 7)
        leg(tube([(lx-.21, ly-.06, lz+.0), at(.46)-[.03, 0, 0]], .024, 8)); leg(tube([(lx-.14, ly-.06, lz+.05), at(.40)-[.03, 0, -.04]], .014, 8), 'misc:chrome', 7)
        leg(tube([at(.08)+[0, 0, .062], at(.5)+[0, 0, .066], at(.62)+[-.03, 0, .10], at(.80)+[-.04, 0, .085], at(.95)+[-.05, 0, .04]], .007, 6), 'misc:tyre', 6)
    # its door: a strip down the leg, spreading to a plate over the wheel
    dx = lx+.052; xc = lambda y: lz+(wz-lz)*(y-ly)/(wy-ly); out = []; R_ = .322; hw = .112; yn = wy+math.sqrt(R_**2-(hw+.02)**2)
    top_y = wing_at(dx, lz, -1)-.02; out += [(xc(top_y)-hw, top_y), (xc(-.9)-hw, -.9), (xc(yn)-hw, yn+.05)]
    a0, a1_ = math.atan2(yn-wy, -(hw+.02)), math.atan2(-.215, -math.sqrt(R_**2-.215**2)); a1_ += 2*PI if a1_ < a0 else 0
    out += [(wz+R_*math.cos(t), wy+R_*math.sin(t)) for t in np.linspace(a0, a1_, 11 if hi else 4)]; out += [(wz-z_+wz, y) for z_, y in [(p_[0], p_[1]) for p_ in out[3:]]][::-1]
    out += [(xc(yn)+hw, yn+.05), (xc(-.9)+hw, -.9), (xc(top_y)+hw, top_y)]; T = slab(out, dx, .012)
    b = lambda P: P+np.stack([.030*np.clip(1-((P[..., 2]-xc(P[..., 1]))/.32)**2, -1, 1)-.030, 0*P[..., 0], 0*P[..., 0]], -1); T = strips(out, dx, .012) if hi else T; T = b(T); n_ = np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]); H.add(T, soup_normals(T, 40), 0, 'gearR', np.where(unit(n_)[:, 0] > .5, 'door', 'misc:grey'))
    if hi:
        for t in (.22, .50, .93): leg(tube([at(t), (dx+.0, at(t)[1], at(t)[2])], .012, 6))
        # the well it folds into, seen while it is down; and the wheel's own door
        ring = [(1.095+.325*math.cos(t), 1.31+.325*math.sin(t)) for t in np.linspace(.37, 2*PI-.27, 21)]; poly = [(2.50, 1.47)]+ring+[(2.50, 1.24)]
        put(H, skinplate(poly, .006), 0, 'wellR', 'well', 60)
        E_ = []; pp = poly+[poly[0]]
        for (xa, za), (xb, zb_) in zip(pp, pp[1:]): grey(H, beam((xa, wing_at(xa, za, -1)-.004, za), (xb, wing_at(xb, zb_, -1)-.004, zb_), (0, -1, 0), .018, .012), 'wellR')
        yy = wing_at(.84, 1.3, -1); D = [(1.62, yy+.02)]+[(1.31+.33*math.cos(t), yy-.03+.36*math.sin(t)) for t in np.linspace(-.12, -PI+.12, 17)]+[(1.00, yy+.02)]; grey(H, slab(D, .80, .012), 'wellR')

    # ---- tail wheel ----
    tx, ty, tz, tr = TWHEEL; hz = np.array(THINGE); m = 'misc:leg'; put(W, tube([hz+[0, .06, .01], hz+[0, -.10, -.045], hz+[0, -.115, -.05]], [.030, .026, .034], 10 if hi else 6), 0, 'gearT', m)
    for s in (-1, 1): put(W, beam((s*.040, hz[1]-.105, hz[2]-.05), (s*.040, ty, tz), (s, 0, 0), .040, .010), 0, 'gearT', m)
    if hi: put(W, box((0, hz[1]-.110, hz[2]-.05), (.10, .022, .045)), 0, 'gearT', m); put(W, tube([(-.056, ty, tz), (.056, ty, tz)], .012, 8), 7, 'gearT', 'misc:metal')
    put(W, lathe([(.045, .022), (.075, .029), (tr, .012), (tr, -.012), (.075, -.029), (.045, -.022)], (0, ty, tz), 'x', 18 if hi else 8), 6, 'gearT', 'misc:tyre', 60); put(W, lathe([(0, -.022), (.046, -.022), (.046, .022), (0, .022)], (0, ty, tz), 'x', 12 if hi else 6), 0, 'gearT', 'misc:hub')
    if hi: put(H, slab([(-5.06, hz[1]+.03), (-5.40, hz[1]+.05), (-5.38, hz[1]-.05), (-5.30, hz[1]-.095), (-5.16, hz[1]-.105), (-5.08, hz[1]-.07)], .068, .007), 0, 'gearT', 'misc:grey')
    return H.done(), W.done()

def body_y(z, x):
    """The height of her back at x out."""
    t, b, w, m, nu, nl = BODY(z); return m+(t-m)*(1-min(1, abs(x)/w)**nu)**(1/nu)
def low_y(z, x):
    t, b, w, m, nu, nl = BODY(z); return m+(b-m)*(1-min(1, abs(x)/w)**nl)**(1/nl)
def strips(out, x, t):
    """A door cut in level strips, so it can be bent across."""
    P = np.array(out); n = len(P)//2; L, R = P[:n], P[::-1][:n]; k = 6; V = []
    A = np.array([[l+(r-l)*j/k for j in range(k+1)] for l, r in zip(L, R)]); f = lambda xx: np.stack([np.full(A.shape[:2], xx), A[..., 1], A[..., 0]], -1); a, _ = grid(f(x+t)); b, _ = grid(f(x))
    a = np.array([q if np.cross(q[1]-q[0], q[2]-q[0])[0] > 0 else q[::-1] for q in a]); b = np.array([q if np.cross(q[1]-q[0], q[2]-q[0])[0] < 0 else q[::-1] for q in b])
    O = np.concatenate([f(x)[:, 0], f(x)[-1, 1:], f(x)[::-1, -1][1:], f(x)[0, ::-1][1:]]); e, _ = grid(np.array([O, O+[t, 0, 0]])); c = O.mean(0); e = np.array([q if np.cross(q[1]-q[0], q[2]-q[0]) @ (q.mean(0)-[x, q.mean(0)[1], P[:, 0].mean()]) > 0 else q[::-1] for q in e])
    return np.concatenate([a, b, e])
def skinplate(poly, off):
    """A flat outline (x, z) laid on the underside of her wing, `off` clear of it."""
    from mathutils.geometry import delaunay_2d_cdt
    from mathutils import Vector
    pts = [Vector(p) for p in poly]; n = len(pts); inner = [Vector((x, z)) for x in np.arange(.8, 2.5, .1) for z in np.arange(1.0, 1.7, .08)]
    v, _, f, *_ = delaunay_2d_cdt(pts+inner, [], [list(range(n))], 1, 1e-6); V = [(p.x, wing_at(p.x, p.y, -1)-off, p.y) for p in v]; T = tris(V, f)
    return np.array([t if np.cross(t[1]-t[0], t[2]-t[0])[1] < 0 else t[::-1] for t in T])
