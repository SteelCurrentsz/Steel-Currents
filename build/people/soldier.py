"""An American rifleman of 1943 and 1944: M1 helmet with its net, M1941 field jacket, wool trousers, dismounted leggings, service shoes, M1923 cartridge
belt, M1928 haversack with its shovel and bayonet, canteen and first-aid pouch. Sizes off the Quartermaster's published ones and photographs."""
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '../batteries/source')]
import bpy
from dress import *; from skin import *; from tailor import *
from mathutils import Matrix
MATS = dict(
    flesh=dict(painted=True, dirt=0), eye=dict(painted=True, dirt=0), hair=dict(painted=True, dirt=0, rough=.6),
    jacket=dict(hexc=0x6f6748, rough=.88, weave=0, soft=.35, dirt=.22, wear=.35), wool=dict(hexc=0x4f4a31, rough=.95, weave=0, soft=.35, dirt=.30, relief=120), shirt=dict(hexc=0x5b5539, rough=.95, weave=0, soft=.35, dirt=.1),
    web=dict(hexc=0x857d57, rough=.92, weave=0, soft=.35, dirt=.25, wear=.4), webd=dict(hexc=0x6e6847, rough=.92, weave=0, soft=.35, dirt=.25, wear=.4), legging=dict(hexc=0x877f5c, rough=.92, weave=0, soft=.35, dirt=.42, wear=.4),
    helmet=dict(painted=True, dirt=.10), leather=dict(hexc=0x4a2c1a, rough=.55, dirt=.40, wear=.5, relief=260), sole=dict(hexc=0x1d1813, rough=.8, dirt=.6), strapl=dict(hexc=0x4d3421, rough=.6, wear=.4),
    metal=dict(hexc=0x3d3f37, rough=.5, metal=.5, wear=.6, dirt=.1), brass=dict(hexc=0x4e4a36, rough=.5, metal=.6, wear=.6, dirt=.05), wood=dict(hexc=0x6b4a2c, rough=.6, dirt=.15), dark=dict(hexc=0x17160f, rough=.8, dirt=0), blanket=dict(hexc=0x54502f, rough=.95, weave=0, soft=.35, dirt=.25, relief=300))
def fists(b, right=(35, 55, 45), left=(28, 48, 40), thumb=(18, 22), index=None):
    """Fingers closed as far as asked, joint by joint, about each hand's own knuckles."""
    T = {}
    for s, D in (('r', right), ('l', left)):
        i, p = b.bones['index_01_'+s][0], b.bones['pinky_01_'+s][0]; w = b.bones['hand_'+s][0]; across = (i-p).normalized(); along = ((i+p)/2-w).normalized(); n = across.cross(along)
        th = b.bones['thumb_01_'+s][0]; sg = 1 if n.dot(th-(i+p)/2) > 0 else -1; ax = across*sg
        for f, k in (('index', .85), ('middle', 1), ('ring', 1.05), ('pinky', 1.05)):
            tot = 0
            for j, d in enumerate(index if index and f == 'index' and s == 'r' else D): R = Matrix.Rotation(math.radians(-d*k), 3, ax); q = b.bones[f'{f}_0{j+1}_{s}']; T[f'{f}_0{j+1}_{s}'] = R
        # which way closes them: the tips must come nearer the thumb's side of the palm
        d = b.bones['middle_01_'+s]; v = (d[1]-d[0]); t = Matrix.Rotation(math.radians(-30), 3, ax) @ v
        if (t-v).dot(n*sg) < 0:
            for f in ('index', 'middle', 'ring', 'pinky'):
                for j in range(3): T[f'{f}_0{j+1}_{s}'] = T[f'{f}_0{j+1}_{s}'].transposed()
        for j, d in enumerate(thumb): T[f'thumb_0{j+2}_{s}'] = Matrix.Rotation(math.radians(d), 3, (n*sg).cross(along)*0+along.cross(across)*0+across*0+along*(1 if s == 'l' else -1))
    return b.pose(T)
def shoe(b, s, top=.17, swell=.008, sole=.024, heel=.012, mat='leather', smat='sole', cap=True):
    """A boot built up on his own foot: the foot let out, its toes closed into one, and a welt, sole and heel under it."""
    sg = 1 if s == 'l' else -1; o = b.mesh('shoe_'+s, ('body',), keep=lambda m, f: m[2] < top and m[0]*sg > 0); g = bmesh.new(); g.from_mesh(o.data); bmesh.ops.holes_fill(g, edges=[e for e in g.edges if e.is_boundary], sides=0); bmesh.ops.triangulate(g, faces=[f for f in g.faces if len(f.verts) > 4]); g.to_mesh(o.data); g.free(); fine(o, 1)
    P = pts(o); N = norms(o); setpts(o, P+N*(swell*(1-step(P[:, 2], top-.05, top)*.4))[:, None]); r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = .0075; apply(o); relax(o, 8); r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = .0032; apply(o); relax(o, 7)
    P = pts(o); f = P[:, 2] < .05; toe = b.bones['ball_'+s][1]; a = np.array(b.bones['calf_'+s][1]); d = np.array(toe)-a; d[2] = 0; d /= np.linalg.norm(d); side = np.array([-d[1], d[0], 0]); al = (P-a) @ d; ac = (P-a) @ side
    lo = P[:, 2].min(); L0, L1 = al[f].min(), al[f].max()
    # toe box: rounder and higher than toes are
    k = step(al, L1-.075, L1-.03)*(1-step(al, L1-.02, L1+.01)*.4); P[:, 2] += np.where(P[:, 2] > .02, .010*k, 0); P[:, 2] = np.maximum(P[:, 2], lo+.004); setpts(o, P); relax(o, 2); o['mat'] = mat; o['bone'] = 'foot_'+s; crisp(o, 180); out = [o]
    P = pts(o); q = (P[:, 2] < lo+.030); al, ac = (P-a) @ d, (P-a) @ side; n = 44; ang = np.arctan2(ac[q]-np.interp(al[q], [L0, L1], [0, 0]), al[q]-(L0+L1)/2); c = (L0+L1)/2; ring = []
    for i in range(n):
        t = 2*math.pi*i/n-math.pi; w = np.abs((ang-t+math.pi) % (2*math.pi)-math.pi) < .12; r_ = np.hypot(al[q][w]-c, ac[q][w]).max() if w.any() else np.nan; ring.append(r_)
    ring = np.array(ring); bad = np.isnan(ring); ring[bad] = np.interp(np.flatnonzero(bad), np.flatnonzero(~bad), ring[~bad], period=n)
    for _ in range(3): ring = (np.roll(ring, 1)+2*ring+np.roll(ring, -1))/4
    def slab_(z0, z1, off, keep=None, name='sole'):
        V = []; pr = [(z0, off-.002), (z0+.002, off), (z1-.002, off), (z1, off-.002)]
        for z, e in pr:
            for i in range(n):
                t = 2*math.pi*i/n-math.pi; rr = ring[i]+e; x, y = c+rr*math.cos(t), rr*math.sin(t)
                if keep is not None: x = min(x, keep) if keep < c else x
                waist = 1-.16*math.exp(-((x-(L0+(L1-L0)*.42))/.035)**2); V.append(a*[1, 1, 0]+d*x+side*y*waist+[0, 0, z])
        F = [[k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i] for k in range(3) for i in range(n)]+[list(range(n))[::-1], [3*n+i for i in range(n)]]; m = make(f'{name}_{s}', V, F, smat, 'foot_'+s); return crisp(m)
    out.append(slab_(lo-.010+.002, lo+.008, .006, name='welt')); out.append(slab_(lo-sole, lo-.0055, .004)); out.append(slab_(lo-sole-heel, lo-sole+.002, .003, keep=L0+.075, name='heel')); return out, lo-sole-heel, (a, d, side, L0, L1)
def helmet(b, net=True):
    """The M1 shell off its own measure (some 280 by 240 mm, 175 deep), its rim, and a net drawn tight over it."""
    e = b.eye; k = 1.0; c = Vector((0, e[1]+.088, e[2]+.020)); nu, nv = 240, 110; V, C, F = [], [], []; tilt = Matrix.Rotation(math.radians(4), 3, 'X')
    def pt(u, v, off=0):
        a = 2*math.pi*u; s, q = math.sin(a), math.cos(a); th = v*math.pi/2; fr = max(0, q); bk = max(0, -q)
        rx, ry, h = .121, .141+.002*bk, .152; r = math.sin(th)**.94; z = h*math.cos(th)**.90 if v < 1 else 0; drop = -.012*fr**4-.030*bk**2-.034*abs(s)**3+.010*fr**2; low = v**6
        x, y, z = rx*r*s, -ry*r*q, z+drop*low; fl = max(0, v-.90)/.10; x += .010*fl**2*s; y -= (.018*fr**3+.009)*fl**2*q; z -= .004*fl**2*fr; n = Vector((x/rx**2, y/ry**2, max(z, 0)/h**2)).normalized(); return Vector((x, y, z))+n*off, n
    base_, dark_ = lin(0x4a4a34), lin(0x26261c); cord = lin(0x6d6643)
    for j in range(nv+1):
        for i in range(nu):
            v = max(j/nv, .002); p, n = pt(i/nu, v); off = 0; col = base_
            if net:
                # diamonds of about 18 mm, laid out flat from the crown so they stay even
                R = v*.215; a = 2*math.pi*i/nu; X, Y = R*math.sin(a), R*math.cos(a); g = .0165; w1 = X*.7071+Y*.7071+.0012*math.sin(Y*90); w2 = X*.7071-Y*.7071+.0012*math.sin(X*80+1); d = min(abs((w1/g) % 1-.5), abs((w2/g) % 1-.5))*g; kk = max(0, 1-(d/.0017)**2); off = .0019*kk**.5 if kk else 0; col = base_*(1-min(1, kk*1.6))+cord*min(1, kk*1.6)
            V.append(c+tilt @ (p+n*off)); C.append(col)
    F = [[j*nu+i, j*nu+(i+1) % nu, (j+1)*nu+(i+1) % nu, (j+1)*nu+i] for j in range(nv) for i in range(nu)]
    m = len(V)                                               # the rim's bead and the liner inside
    for v, dz, off in ((1., -.0014, .0012), (1., -.0020, -.0012), (1., -.0005, -.0032), (.93, 0, -.006), (.75, 0, -.010), (.5, 0, -.012)):
        for i in range(nu): p, n = pt(i/nu, v); q = Vector((n.x, n.y, 0)).normalized() if v == 1 else n; V.append(c+tilt @ (p+q*off+Vector((0, 0, dz)))); C.append(base_*.9 if v == 1 else dark_)
    F += [[m-nu+i, m-nu+(i+1) % nu, m+(i+1) % nu, m+i] for i in range(nu)]+[[m+k_*nu+i, m+k_*nu+(i+1) % nu, m+(k_+1)*nu+(i+1) % nu, m+(k_+1)*nu+i] for k_ in range(5) for i in range(nu)]
    o = make('helmet', V, F, 'helmet', 'head'); C = np.array(C); C *= (1+fbm(pts(o), 60, 3, 2)*.25)[:, None]; paintpts(o, C, np.full(len(C), .82)); return [o]
def ground(objs, z):
    """Stand him on his soles."""
    for o in objs: P = pts(o); P[:, 2] -= z; setpts(o, P)
def shut(o, name, k=.004):
    """A cut edge turned in: a hem has a thickness."""
    m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = k; m.offset = -1; m.use_rim = True; m.use_rim_only = True; return apply(o)
def give(o, mat, bone=''): o['mat'] = mat; o['bone'] = bone; return o
def collar(U, b, name, mat, h=.055, lift=.004, open_=.55, fall=.030, z=None, r=.066, th=.003, stand=.030, flare=.010, even=0):
    """A turned-down collar round his neck, open in front."""
    c = b.bones['neck_01'][0]; t = b.bones['neck_01'][1]; n = 60; G = []; NN = []
    prof = [(0, 0, 0), (.4, .003, .5), (.8, .005, .95), (1., .010, 1.0), (1.05, .016, .85), (1.0, .021, .45), (1., .027, -.05), (1, .033, -.45)]
    for u, out, up in prof:
        row, nr = [], []; out0 = out
        for i in range(n):
            out = out0*(.12+.88*min(1, min(i, n-1-i)/9)**.7)                    # its two points lie flat
            a = -math.pi+2*math.pi*0+(open_+(2*math.pi-2*open_)*i/(n-1)); d = Vector((math.sin(a), math.cos(a), 0)); d = Vector((math.sin(a+math.pi)*-1, math.cos(a), 0)) if False else Vector((-math.sin(a), math.cos(a), 0)); front = max(0, -d.y)
            o = Vector((0, c.y+.012-.030*front, (z or c.z+.012)-.055*front**2)); hh, _ = U.cast(o+d*.25, -d, .3); rr = (hh-o).length if hh is not None else r; rr = min(max(rr, .052), .070+.012*abs(d.x)+.012*max(0, d.y)); p = o+d*(rr+lift+out+flare*max(0, -up)*.6)+Vector((0, 0, stand*max(up, 0)*(1-.35*front)+min(up, 0)*fall*(1+.5*front))); 
            if up < .1 and u >= 1:                              # the fall lies on his chest and shoulders
                hh, nn, _, dd = U.near(p)
                if hh is not None and dd < .035: p = hh+nn*(lift+.003)
            row.append(p); nr.append(d)
        G.append(row); NN.append(nr)
    for _ in range(even):                                       # the fall hangs of a piece, not in and out over every edge under it
        for j in range(4, len(G)):
            R = G[j]; G[j] = [R[0]]+[R[i]*.4+(R[i-1]+R[i+1])*.3 for i in range(1, n-1)]+[R[-1]]
            for i in range(n):
                hh, nn, _, dd = U.near(G[j][i])
                if hh is not None and dd < .02 and (G[j][i]-hh).dot(nn) < lift: G[j][i] = G[j][i]+nn*((lift-(G[j][i]-hh).dot(nn))*.7)
    return slab(name, G, NN, th, mat, 'torso')
def limbframe(b, bone, k):
    h, t = b.bones[bone][:2]; return h.lerp(t, k), (t-h).normalized()
def past(a, d, sg, back=.012):
    """What of him lies beyond `a` down his forearm: his hand, thumb and all."""
    return lambda m, *_: m[0]*sg > .24 and sum((m[i]-a[i])*d[i] for i in range(3)) > -back
def cuff(U, b, bone, k, w, th, mat, name, out='forearm', n=36, lift=.001, r=.12, flare=0, rows=4):
    """A band square across a limb."""
    c, ax = limbframe(b, bone, k); e1 = ax.cross(Vector((0, 1, 0))).normalized(); e2 = ax.cross(e1); P = []; D = [e1*math.cos(2*math.pi*i/n)+e2*math.sin(2*math.pi*i/n) for i in range(n)]
    for q in range(rows):
        o = c+ax*w*(q/(rows-1)-.5); R = []
        for d in D: h, _ = U.cast(o+d*r, -d, r); R.append((h-o).length if h is not None else np.nan)
        R = np.array(R); bad = np.isnan(R); R[bad] = np.nanmean(R) if not bad.all() else .04
        for _ in range(5): R = np.maximum(R, (np.roll(R, 1)+np.roll(R, -1))/2)
        P.append((o, R))
    M = np.max([R for _, R in P], 0); G = [[o+d*(M[i]*.6+R[i]*.4+lift+flare*q/(rows-1)) for i, d in enumerate(D)] for q, (o, R) in enumerate(P)]
    return slab(name, G, [D]*rows, th, mat, out, wrap=True)
def build(light=False):
    b = body('soldier'); fists(b); b.o = b.mesh('skin', ('body',)); O = []
    nz = b.bones['neck_01'][0].z; zc = nz-.05
    O.append(flesh(b, 'head', lambda m, f: m[2] > zc-.02*(m[1] < -.05) and abs(m[0]) < .13, level=1 if light else 3, beard=.6, grime=.5, hair=0x2c2119)); O.append(eyes(b))
    for s in 'lr': a, d = limbframe(b, 'lowerarm_'+s, .86); O.append(give(flesh(b, 'hand_'+s, past(a, d, 1 if s == 'l' else -1), level=2, grime=.6), 'flesh', ''))
    lo = 0
    for s in 'lr': q, lo, fr = shoe(b, s); O += q
    tr = give(relax(legs(b, fine(get('soldier', 'trousers', b), 1)), 7, .5), 'wool'); U = Under(tr); jk = give(ease(b, fine(get('soldier', 'jacket', b), 1)), 'jacket'); clear(jk, b.o, .004)
    # the jacket over the trousers
    P, N = pts(jk), norms(jk); z = P[:, 2]
    for i in np.flatnonzero((z < 1.10) & (np.abs(P[:, 0]) < .24)):
        h, n, _, d = U.near(P[i])
        if h is not None and d < .05 and (Vector(P[i])-h).dot(n) < .006: P[i] = h+n*.006
    setpts(jk, P); relax(jk, 1, .3); O += [tr, jk]; trunk = lambda c: c.z > 1.32 or abs(c.x) < .215; A = Under(); [A.add(q_, trunk) for q_ in (tr, jk)]; AR = Under(jk)
    hem = pts(jk)[:, 2].min()+.012
    # M1941: hem band, collar, fly with its buttons, slant pockets with flaps, tabs, epaulettes, cuffs
    O.append(belt(A, 'hem', hem+.010, .026, .0014, 'jacket', '', cy=.0, taut=2)); O.append(collar(A, b, 'shirtcollar', 'shirt', lift=.001, open_=.26, fall=.020, stand=.026, th=.002)); A.add(O[-1]); O.append(collar(A, b, 'collar', 'jacket', open_=.50, fall=.040, lift=.004, flare=.012, stand=.026, th=.0024)); A.add(O[-1])
    O.append(A.add(pad(A, 'fly', (-.012, -.4, hem+.015), (.036, 0, 0), (0, 0, nz-.10-hem), (0, 1, 0), 6, 60, .0028, 'jacket', taut=6)))
    for i in range(5): O.append(button(A, f'b{i}', (.004, -.3, hem+.035+i*(nz-.13-hem)/4.4), (0, 1, 0), .0095, 'brass'))
    for s in (1, -1):
        O.append(A.add(pad(A, f'pocket{s}', (s*.050, -.4, 1.115), (s*.074, 0, .070), (s*.020, 0, -.021), (0, 1, 0), 14, 7, .0026, 'jacket', taut=5, puff=.002))); O.append(button(A, f'pb{s}', (s*.095, -.3, 1.122), (0, 1, 0), .0075, 'brass'))
        t = 'l' if s > 0 else 'r'; sh = b.bones['upperarm_'+t][0]; O.append(strap(AR, f'epaulette{s}', [(s*(abs(sh.x)-.012), sh.y+.008, sh.z+.075), (s*.13, sh.y+.010, nz+.02), (s*.088, sh.y+.004, nz+.03)], .040, .0026, 'jacket', '', n=18, taut=4))
        O.append(cuff(AR, b, 'lowerarm_'+t, .90, .050, .0026, 'jacket', f'cuff{s}', '', flare=-.002, lift=.0015))
        # trousers' side pocket and seam
        # leggings: canvas to below the calf, laced up the outside, a strap under the shoe
        W = Under(b.o, *[o for o in O if o.name.startswith(('shoe', 'welt'))]); G, NN = [], []; n = 48; h, a = b.bones['calf_'+t][1], b.bones['foot_'+t][0]
        for zz in [.045, .06, .075, .09, .11, .135, .165, .20, .235, .27, .30, .325, .340]:
            c, _ = limbframe(b, 'calf_'+t, min(1, (b.bones['calf_'+t][0].z-zz)/(b.bones['calf_'+t][0].z-h.z))); c = c.copy(); c.z = zz; R = []
            if zz < .10: c.y -= (.10-zz)*.55
            for i in range(n):
                q = 2*math.pi*i/n; d = Vector((math.sin(q), -math.cos(q), 0)); hh, _ = W.cast(c+d*.2, -d, .2); R.append((hh-c).length if hh is not None else .05)
            R = np.minimum(R, .115)
            for _ in range(10): R = np.maximum(R, (np.roll(R, 1)+np.roll(R, -1))/2)*.7+(np.roll(R, 1)+np.roll(R, -1))/2*.3
            G.append((c, R))
        RR = np.array([r for _, r in G]); RR[1:-1] = (RR[:-2]+2*RR[1:-1]+RR[2:])/4; wr = [.0016*math.sin(k_*2.6+1) for k_ in range(len(G))]; D = [Vector((math.sin(2*math.pi*i/n), -math.cos(2*math.pi*i/n), 0)) for i in range(n)]
        g = [[c+d*(RR[k_][i]+.008+wr[k_]*math.sin(i*.8+k_)) for i, d in enumerate(D)] for k_, (c, _) in enumerate(G)]; lg = slab(f'legging{s}', g, [D]*len(G), .0028, 'legging', '', wrap=True); fine(lg, 1); O.append(give(lg, 'legging')); W.add(lg)
        TP = pts(tr); ii = np.flatnonzero((TP[:, 0]*s > 0) & (TP[:, 2] < .40)); zs_ = np.array([c.z for c, _ in G]); cx = np.array([[c.x, c.y] for c, _ in G])
        for j_ in ii:
            zz = TP[j_, 2]; cc = np.array([np.interp(zz, zs_, cx[:, q_]) for q_ in (0, 1)]); v_ = TP[j_, :2]-cc; w_ = np.linalg.norm(v_); an = int(round(math.atan2(v_[0], -v_[1])/(2*math.pi)*n)) % n; lim = np.interp(zz, zs_, RR[:, an])+.005; k__ = 1-float(step(np.array(zz), .335, .385))
            if w_ > lim: TP[j_, :2] = cc+v_/w_*(w_+(lim-w_)*k__)
        setpts(tr, TP)
        O.append(W.add(pad(W, f'lflap{s}', (s*.4, a.y-.012, .055), (0, .022, 0), (0, 0, .272), (-s, 0, 0), 5, 40, .0024, 'legging', taut=6)))
        for i in range(9): O.append(button(W, f'eye{s}{i}', (s*.4, a.y-.006, .072+i*.029), (-s, 0, 0), .0052, 'brass', th=.002))
        for i in range(8): O.append(strap(W, f'lace{s}{i}', [(s*.3, a.y-.006, .072+i*.029), (s*.3, a.y-.013, .086+i*.029), (s*.3, a.y-.006, .101+i*.029)], .0032, .002, 'web', '', n=6, taut=1, lift=.0015))
        ft = [o for o in O if o.name == 'shoe_'+t][0]; O.append(strap(W, f'under{s}', [(h.x+.054*s, a.y-.030, .085), (h.x+.050*s, a.y-.032, .045), (h.x+.044*s, a.y-.034, lo+.010)], .018, .0024, 'strapl', '', n=10, taut=2, lift=.0015))
        # laces of the shoe itself, over the instep
        a_, d_, sd, L0, L1 = shoe.fr[t] if hasattr(shoe, 'fr') else (np.array(h), None, None, 0, 0)
    # belt, its ten pockets, suspenders' straps, what hangs on it
    wz = 1.045; bl = belt(A, 'belt', wz, .057, .0036, 'web', '', taut=16); O.append(A.add(bl)); BV = pts(bl); Bc = np.array([0, 0.])
    def onbelt(ang, z=wz):
        d = Vector((math.sin(ang), -math.cos(ang), 0)); h, _ = A.cast(Vector((0, 0, z))+d*.35, -d, .35); return h, d
    O.append(pad(A, 'buckle', (-.034, -.4, wz-.026), (.068, 0, 0), (0, 0, .052), (0, 1, 0), 8, 6, .004, 'brass', taut=8))
    for s in (1, -1):
        for i in range(5):
            ang = s*(.36+i*.335); h, d = onbelt(ang, wz-.012); u = Vector((-d.y, d.x, 0)); w = .054; o = h-u*w/2+Vector((0, 0, -.058))+d*.1
            O.append(A.add(pad(A, f'pouch{s}{i}', o, u*w, (0, 0, .092), -d, 9, 11, .015, 'web', taut=30, puff=.010))); O.append(A.add(pad(A, f'pflap{s}{i}', o+u*.0015+Vector((0, 0, .050))+d*.05, u*(w-.003), (0, 0, .046), -d, 9, 8, .0026, 'webd', taut=10, shape=lambda a, c: (a, 1-(1-c)*(1-.30*abs(2*a-1)**1.6))))); O.append(button(A, f'pbt{s}{i}', h+Vector((0, 0, .006))+d*.12, -d, .0058, 'brass', th=.003))
    h, d = onbelt(1.02, wz-.09); u = Vector((-d.y, d.x, 0)); O.append(A.add(pad(A, 'firstaid', h-u*.052+Vector((0, 0, -.040))+d*.1, u*.104, (0, 0, .062), -d, 12, 9, .024, 'web', taut=30, puff=.010))); O.append(A.add(pad(A, 'fflap', h-u*.050+Vector((0, 0, -.018))+d*.12, u*.100, (0, 0, .043), -d, 10, 7, .0026, 'webd', taut=12, shape=lambda a, c: (a, 1-(1-c)*(1-.45*abs(2*a-1)**1.5))))); O.append(button(A, 'fb', h+Vector((0, 0, -.006))+d*.2, -d, .006, 'brass'))
    # canteen in its cover, right hip
    h, d = onbelt(-2.05, wz-.13); u = Vector((-d.y, d.x, 0)); q = h+d*.042+Vector((0, 0, .0)); V = []; ns, nt = 13, 28
    for j in range(ns):
        t = j/(ns-1); zz = -.098+t*.19; k_ = min(1, (math.sin(math.pi*min(max(t*.93+.05, 0), 1)))**.32); taper = 1-.18*step(np.array(t), .62, 1.)
        for i in range(nt): a = 2*math.pi*i/nt; V.append(q+u*(.067*k_*taper*math.copysign(abs(math.cos(a))**.7, math.cos(a)))+d*(.036*k_*math.copysign(abs(math.sin(a))**.8, math.sin(a))-.004)+Vector((0, 0, zz)))
    F = [[j*nt+i, j*nt+(i+1) % nt, (j+1)*nt+(i+1) % nt, (j+1)*nt+i] for j in range(ns-1) for i in range(nt)]+[list(range(nt))[::-1], [(ns-1)*nt+i for i in range(nt)]]; cn = make('canteen', V, F, 'web', 'torso'); fine(cn, 1); give(cn, 'web', 'torso'); A.add(cn); O.append(cn)
    from kit import Part, RX, RY, RZ, T as Tr
    p = Part('cap'); p.lathe([(0, -.01), (.0155, -.01), (.0155, .010), (.0145, .013), (0, .013)], 0, 0, 0, 'y', 20, 'dark')
    for i in range(14): a = 2*math.pi*i/14; p.cube(.002, .018, .002, .0158*math.cos(a), .001, .0158*math.sin(a), 'dark', RY(-a))
    for o in body_of(p, {}, 'torso'): P = pts(o); setpts(o, P+np.array(q)+[0, 0, .103]); O.append(crisp(o))
    for k_ in (-1, 1): O.append(A.add(pad(A, f'cflap{k_}', q+u*(.004*k_)+Vector((0, 0, .012))+d*.1, u*.056*k_, (0, 0, .072), -d, 8, 9, .0024, 'webd', taut=8))); O.append(button(A, f'cb{k_}', q+u*.034*k_+Vector((0, 0, .026))+d*.15, -d, .0058, 'brass'))
    # haversack on his back, blanket roll, shovel, bayonet
    bk = max(pts(jk)[(np.abs(pts(jk)[:, 0]) < .1) & (pts(jk)[:, 2] > 1.2) & (pts(jk)[:, 2] < 1.4), 1]); 
    def bag(name, x, y, z, w, dpt, hh, mat, sq=.32, seed=0, lump=.004):
        V = []; ns, nt = 16, 40
        for j in range(ns):
            t = j/(ns-1); k_ = min(1, math.sin(math.pi*(.02+.96*t))**.22)
            for i in range(nt):
                a = 2*math.pi*i/nt; cx, sy = math.cos(a), math.sin(a); V.append((x+w/2*k_*math.copysign(abs(cx)**sq, cx), y+dpt/2*k_*math.copysign(abs(sy)**(sq+.15), sy), z+(t-.5)*hh))
        o = make(name, V, [[j*nt+i, j*nt+(i+1) % nt, (j+1)*nt+(i+1) % nt, (j+1)*nt+i] for j in range(ns-1) for i in range(nt)]+[list(range(nt))[::-1], [(ns-1)*nt+i for i in range(nt)]], mat, 'torso'); fine(o, 1); P = pts(o); P += norms(o)*(fbm(P, 16, 3, seed)*lump*2.2+np.sin(P[:, 2]*150+P[:, 0]*40+fbm(P, 12, 2, seed+3)*9)*lump*.28)[:, None]; setpts(o, P); return give(o, mat, 'torso')
    py = bk+.058; O.append(A.add(bag('pack', 0, py, 1.265, .235, .115, .30, 'web', seed=4, lump=.006))); O.append(A.add(bag('meat', 0, py+.062, 1.335, .165, .050, .150, 'web', seed=7, lump=.004))); O.append(A.add(pad(A, 'mflap', (-.084, .6, 1.33), (.168, 0, 0), (0, 0, .092), (0, -1, 0), 14, 10, .0028, 'webd', taut=8, shape=lambda a, c: (a, 1-(1-c)*(1-.35*abs(2*a-1)**1.6)))))
    # the tail roll hanging under it
    r = make('roll', [(x_, py-.004+.052*math.cos(2*math.pi*i/28), 1.085+.052*math.sin(2*math.pi*i/28)) for x_ in np.linspace(-.155, .155, 26) for i in range(28)], [[j*28+i, j*28+(i+1) % 28, (j+1)*28+(i+1) % 28, (j+1)*28+i] for j in range(25) for i in range(28)]+[list(range(28))[::-1], [25*28+i for i in range(28)]], 'blanket', 'torso'); fine(r, 1); P = pts(r); c_ = np.exp(-((np.abs(P[:, 0])-.085)/.012)**2); ax = np.array([0, py-.004, 1.085]); Q = P-ax; Q[:, 0] = 0; P -= Q*(c_*.14)[:, None]; P += norms(r)*(fbm(P, 20, 3, 9)*.010)[:, None]; setpts(r, P); O.append(A.add(give(r, 'blanket', 'torso')))
    for s in (1, -1):
        O.append(strap(A, f'rollstrap{s}', [(s*.085, .5, 1.36), (s*.085, .5, 1.20), (s*.085, .5, 1.10), (s*.085, .5, 1.05)], .020, .0022, 'webd', 'torso', n=26, taut=3, along=(0, -1, 0))); O.append(strap(A, f'packst{s}', [(s*.10, .5, 1.395), (s*.10, .5, 1.29), (s*.10, .5, 1.16)], .020, .0022, 'webd', 'torso', n=22, taut=3, along=(0, -1, 0)))
        # suspender: from the belt up the chest, over the shoulder to the pack
        c1 = [(s*.092, -.30, wz+.022), (s*.100, -.30, 1.16), (s*.110, -.30, 1.30), (s*.112, -.14, 1.42), (s*.106, -.05, 1.52), (s*.100, .04, 1.52), (s*.095, .16, 1.43), (s*.092, .20, 1.39)]; O.append(A.add(strap(A, f'susp{s}', c1, .044 if False else .040, .0032, 'web', 'torso', n=64, taut=10, cols=5, along='round'))); O.append(pad(A, f'sbk{s}', (s*.100-.024, -.4, 1.20), (.048, 0, 0), (0, 0, .020), (0, 1, 0), 6, 4, .003, 'brass', taut=6))
    # M1910 shovel on the pack's back, blade up in its cover; M1 bayonet at the left
    p = Part('shovel'); p.mat = 'webd'; y0 = -(py+.098); p.plate([(-.075, 1.205), (-.062, 1.17), (0, 1.145), (.062, 1.17), (.075, 1.205), (.078, 1.33), (-.078, 1.33)], .010, m=Tr(0, 0, y0), mat='webd') if False else None
    p.front([(-.072, 1.200), (-.045, 1.165), (0, 1.150), (.045, 1.165), (.072, 1.200), (.076, 1.318), (-.076, 1.318)], .012, y0-.004, mat='webd', c=.003); p.cyl(.0145, .330, 0, 1.02, y0, 'y', 14, .002, 'wood'); p.cyl(.0150, .115, 0, .845, y0, 'x', 14, .003, 'wood'); p.lathe([(.0145, 0), (.0178, .004), (.0170, .05), (.0145, .055)], 0, .855, y0, 'y', 16, 'metal')
    p.push(Tr(.142, 1.23, -(py+.004)) @ RZ(.06)); p.box(.030, .270, .014, 0, -.02, 0, .005, 'webd'); p.box(.034, .020, .018, 0, .110, 0, .003, 'metal'); p.box(.092*.6, .008, .012, 0, .124, 0, .002, 'metal'); p.box(.026, .100, .022, 0, .178, 0, .006, 'dark'); p.box(.028, .014, .024, 0, .233, 0, .004, 'metal'); p.pop()
    for o in body_of(p, {}, 'torso'): O.append(crisp(o))
    O += helmet(b); H = Under(*[o for o in O if o.name in ('head', 'helmet')])
    e = b.eye
    for s in (1, -1): O.append(strap(H, f'chin{s}', [(s*.120, e[1]+.075, e[2]+.004), (s*.095, e[1]+.066, e[2]-.045), (s*.066, e[1]+.052, e[2]-.090), (s*.030, e[1]+.036, e[2]-.118), (0, e[1]+.030, e[2]-.121)], .015, .0022, 'strapl', 'head', n=26, taut=3))
    O = [o for o in O if o is not None]; ground(O, lo); b.shift = -lo
    for n, q in b.bones.items(): q[0].z -= lo; q[1].z -= lo
    return b, O
def look_at(name, build, MATS, V=None):
    bpy.ops.wm.read_factory_settings(use_empty=True); import time; t = time.time(); b, O = build(); bpy.data.objects.remove(b.o); print('BUILT', time.time()-t, len(O), sum(len(o.data.polygons) for o in O))
    from paint import material; from look import shots; M = {}
    for o in O:
        k = o['mat']; M.setdefault(k, material(k, **MATS[k])); o.data.materials.clear(); o.data.materials.append(M[k])
    Z = .92; V = [((0, -5.4, Z+.1), (0, 0, Z), 88), ((3.8, -3.8, Z+.4), (0, 0, Z), 88), ((-3.2, 4.2, Z+.4), (0, 0, Z), 88), ((.8, -1.7, 1.6), (0, 0, 1.45), 70)]
    shots(os.environ['OUT']+'/'+name+'_v', [V[int(i)] for i in (sys.argv[1] if len(sys.argv) > 1 else '013')], w=640, h=1000, samples=12); print('T', time.time()-t)
def arms():
    """What he sees of himself over his rifle: his two hands and the sleeves of his field jacket back to above the elbow, far finer than on the man."""
    b = body('soldier'); fists(b, (42, 62, 45), (30, 50, 38), (14, 24), (20, 38, 26)); b.o = b.mesh('skin', ('body',)); O = []; b.shift = getattr(b, 'shift', 0)
    for s in 'lr': a, d = limbframe(b, 'lowerarm_'+s, .80); O.append(give(flesh(b, 'hand_'+s, past(a, d, 1 if s == 'l' else -1), level=3, grime=.75), 'flesh', ''))
    jk = give(ease(b, fine(get('soldier', 'jacket', b), 1)), 'jacket'); clear(jk, b.o, .004); AR = Under(jk)
    for s, t in ((1, 'l'), (-1, 'r')): O.append(cuff(AR, b, 'lowerarm_'+t, .90, .050, .0026, 'jacket', f'cuff{s}', '', flare=-.002, lift=.0022)); w, _ = limbframe(b, 'lowerarm_'+t, .915); O.append(button(AR, f'cb{s}', w+Vector((s*.0, -.2, .0)), (0, 1, 0), .0085, 'brass'))
    e = abs(limbframe(b, 'upperarm_l', .55)[0].x); g = bmesh.new(); g.from_mesh(jk.data); bmesh.ops.delete(g, geom=[v for v in g.verts if abs(v.co.x) < e], context='VERTS'); g.to_mesh(jk.data); g.free(); jk.name = 'sleeves'; return b, O+[jk]

if __name__ == '__main__': look_at('soldier', build, MATS)

