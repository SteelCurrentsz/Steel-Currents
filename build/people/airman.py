"""An airman of the war, no one air force's in particular: leather flying helmet with its earphones and goggles, sheepskin jacket, yellow life waistcoat,
parachute harness, wool trousers, lined boots and gauntlets."""
from soldier import *
MATS = dict(MATS, jacket=dict(hexc=0x3f2716, rough=.48, dirt=.08, wear=.55, relief=190), fleece=dict(hexc=0xb09a74, rough=1., dirt=.12, relief=230, var=.2), wool=dict(hexc=0x3e4654, rough=.95, weave=300, dirt=.08, relief=500), cap=dict(hexc=0x3b2415, rough=.45, wear=.5, relief=240, dirt=0),
    vest=dict(hexc=0xa8812a, rough=.75, weave=420, dirt=.14, wear=.25), harness=dict(hexc=0x9a927a, rough=.9, weave=520, dirt=.10, wear=.3), metal=dict(hexc=0x77797a, rough=.35, metal=.8, wear=.4, dirt=.05), glove=dict(hexc=0x4a2e1b, rough=.55, wear=.5, relief=240, dirt=.05),
    boot=dict(hexc=0x2a1d14, rough=.55, wear=.5, relief=200, dirt=.12), glass=dict(hexc=0x1c2a2c, rough=.08, dirt=0), rubber=dict(hexc=0x191a1b, rough=.7, dirt=0), sole=dict(hexc=0x181512, rough=.8, dirt=.3), shirt=dict(hexc=0x6b7480, rough=.9, weave=380, dirt=0))
def shaggy(o, amp, seed=0): P = pts(o); setpts(o, P+norms(o)*((fbm(P, 90, 3, seed)*1.8+fbm(P, 260, 2, seed+1)*1.2)*amp)[:, None]); return o
def build(light=False):
    b = body('airman'); fists(b, right=(30, 45, 35), left=(30, 45, 35)); b.o = b.mesh('skin', ('body',)); O = []; nz = b.bones['neck_01'][0].z; e = b.eye; k = e[0]/.032
    O.append(flesh(b, 'head', lambda m, f: m[2] > nz-.05 and abs(m[0]) < .13, level=3, beard=.25, grime=.10, tone=0xc4967a, brow=0x3a2a1c)); O.append(eyes(b)); lo = 0
    for s in 'lr':
        q, lo, fr = shoe(b, s, swell=.013, sole=.018, heel=.012, mat='boot'); O += q; sg = 1 if s == 'l' else -1; a, d = limbframe(b, 'lowerarm_'+s, .80)
        g = b.mesh('glove_'+s, ('body',), keep=past(a, d, sg, .01)); fine(g, 2); relax(g, 4); P = pts(g); c, _ = limb(b, P, 'lowerarm_'+s); setpts(g, P+norms(g)*(.0032+.010*(1-step(c, .80, 1.0)))[:, None]); O.append(give(g, 'glove')); G = Under(g)
        h = b.bones['hand_'+s][0]; O.append(cuff(G, b, 'lowerarm_'+s, .985, .014, .0022, 'strapl', 'gstrap'+s, '', r=.10))
    tr = give(legs(b, fine(get('airman', 'trousers', b), 1), seed=4), 'wool'); U = Under(tr); jk = give(ease(b, fine(get('airman', 'jacket', b), 1), amp=.0050, seed=3), 'jacket'); clear(jk, b.o, .006); P, N = pts(jk), norms(jk); z = P[:, 2]
    for i in np.flatnonzero((z < 1.12) & (np.abs(P[:, 0]) < .24)):
        h, n, _, d = U.near(P[i])
        if h is not None and d < .05 and (Vector(P[i])-h).dot(n) < .008: P[i] = h+n*.008
    setpts(jk, P); relax(jk, 1, .3); O += [tr, jk]; trunk = lambda c: c.z > 1.32 or abs(c.x) < .23; A = Under(); [A.add(q, trunk) for q in (tr, jk)]; AR = Under(jk); hem = pts(jk)[:, 2].min()+.01
    O.append(A.add(shaggy(fine(belt(A, 'hemfur', hem+.010, .036, .010, 'fleece', '', taut=4, n=110, rows=6), 1), .0016))); 
    O.append(collar(A, b, 'shirtc', 'shirt', lift=.002, open_=.40, fall=.018, stand=.024, th=.002)); A.add(O[-1]); fc = collar(A, b, 'furcollar', 'fleece', open_=.52, fall=.075, lift=.006, flare=.020, stand=.034, th=.013); O.append(A.add(shaggy(fine(fc, 2), .0022, 5)))
    # zip and its flap
    O.append(A.add(pad(A, 'zipflap', (-.022, -.5, hem+.02), (.044, 0, 0), (0, 0, nz-.115-hem), (0, 1, 0), 7, 60, .003, 'jacket', taut=8))); O.append(pad(A, 'zip', (-.005, -.5, hem+.03), (.010, 0, 0), (0, 0, nz-.13-hem), (0, 1, 0), 4, 60, .002, 'metal', taut=8))
    for s in (1, -1):
        t = 'l' if s > 0 else 'r'; O.append(shaggy(fine(cuff(AR, b, 'lowerarm_'+t, .87, .040, .009, 'fleece', f'cuff{s}', '', n=50), 1), .0016))
        O.append(A.add(pad(A, f'pocket{s}', (s*.060, -.5, 1.035), (s*.085, 0, .02), (0, 0, .10), (0, 1, 0), 12, 12, .003, 'jacket', taut=8, puff=.004)))
        # boots: shafts, a fleece top, a strap
        W = Under(b.o, *[o for o in O if o.name in ('shoe_'+t, 'welt_'+t)]); h, a = b.bones['calf_'+t][1], b.bones['foot_'+t][0]; n = 48; zs = [.055, .075, .095, .12, .15, .19, .23, .27, .31, .345]; G = []; D = [Vector((math.sin(2*math.pi*i/n), -math.cos(2*math.pi*i/n), 0)) for i in range(n)]
        for zz in zs:
            c = limbframe(b, 'calf_'+t, min(1, (b.bones['calf_'+t][0].z-zz)/(b.bones['calf_'+t][0].z-h.z)))[0].copy(); c.z = zz; R = []
            if zz < .11: c.y -= (.11-zz)*.5
            for d in D: hh, _ = W.cast(c+d*.2, -d, .2); R.append((hh-c).length if hh is not None else .05)
            R = np.minimum(R, .105)
            for _ in range(12): R = np.maximum(R, (np.roll(R, 1)+np.roll(R, -1))/2)*.7+(np.roll(R, 1)+np.roll(R, -1))/2*.3
            G.append((c, R+.014+.004*math.sin(zz*85)*(zz < .2)))
        RR = np.array([r for _, r in G]); RR[1:-1] = (RR[:-2]+2*RR[1:-1]+RR[2:])/4; bt = slab(f'shaft{s}', [[c+d*RR[i][j] for j, d in enumerate(D)] for i, (c, _) in enumerate(G)], [D]*len(G), .004, 'boot', '', wrap=True); O.append(give(fine(bt, 1), 'boot')); W.add(bt)
        ft = slab(f'bootfur{s}', [[G[-1][0]+d*(RR[-1][j]+.001+.004*math.sin(math.pi*i/4))+Vector((0, 0, -.012+.011*i)) for j, d in enumerate(D)] for i in range(5)], [D]*5, .007, 'fleece', '', wrap=True); O.append(shaggy(fine(ft, 1), .0016))
        TP = pts(tr); cz = np.array([c.z for c, _ in G]); cx = np.array([[c.x, c.y] for c, _ in G])
        for j in np.flatnonzero((TP[:, 0]*s > 0) & (TP[:, 2] < .42)):
            zz = TP[j, 2]; cc = np.array([np.interp(zz, cz, cx[:, q]) for q in (0, 1)]); v = TP[j, :2]-cc; w = np.linalg.norm(v); an = int(round(math.atan2(v[0], -v[1])/(2*math.pi)*n)) % n; lim = np.interp(zz, cz, RR[:, an])-.004; kk = 1-float(step(np.array(zz), .36, .41))
            if w > lim: TP[j, :2] = cc+v/w*(w+(lim-w)*kk)
        setpts(tr, TP)
    # life waistcoat: two lobes down his chest joined behind the neck
    for s in (1, -1):
        path = [(s*.075, -.4, 1.115), (s*.082, -.4, 1.20), (s*.088, -.4, 1.30), (s*.096, -.25, 1.40), (s*.098, -.10, 1.47), (s*.090, .03, 1.50), (s*.060, .10, 1.485), (0, .12, 1.475)]
        o = strap(A, f'vest{s}', path, .105, .010, 'vest', 'torso', n=54, taut=10, cols=9, lift=.002, along='round'); P = pts(o); q, m = 9*54, len(P)
        # filled with air: thick down its middle
        n_ = norms(o); nr = 13; rows = np.minimum(np.arange(m)//54, 12); f = np.zeros(m); mid = np.clip((rows-2)/8, 0, 1); f = np.sin(np.pi*np.clip(mid, 0, 1))**.6; al = np.minimum((np.arange(m) % 54)/3, (53-np.arange(m) % 54)/3 if s else 1).clip(0, 1)**.5; out_ = (rows > 1) & (rows < 11)
        setpts(o, P+np.where(out_, f*al, 0)[:, None]*n_*.026); fine(o, 1); O.append(A.add(give(o, 'vest', 'torso')))
    O.append(A.add(belt(A, 'vestbelt', 1.135, .028, .003, 'vest', 'torso', taut=14))); 
    for s in (1, -1):
        c1 = [(s*.120, -.4, 1.00), (s*.122, -.4, 1.12), (s*.126, -.35, 1.28), (s*.130, -.15, 1.42), (s*.126, -.02, 1.50), (s*.105, .10, 1.46), (s*.070, .30, 1.36), (s*.02, .30, 1.24), (-s*.06, .30, 1.10), (-s*.11, .30, 1.01)]; O.append(A.add(strap(A, f'harn{s}', c1, .044, .0032, 'harness', 'torso', n=80, taut=12, cols=5, along='round')))
        O.append(A.add(pad(A, f'hbk{s}', (s*.123-.028, -.45, 1.245), (.056, 0, 0), (0, 0, .032), (0, 1, 0), 8, 6, .005, 'metal', taut=8))); O.append(pad(A, f'hbi{s}', (s*.123-.018, -.45, 1.252), (.036, 0, 0), (0, 0, .018), (0, 1, 0), 6, 5, .0025, 'harness', taut=8))
    cs = [(-.13, -.4, 1.245), (-.05, -.4, 1.245), (.05, -.4, 1.245), (.13, -.4, 1.245)]; O.append(A.add(strap(A, 'cheststrap', cs, .040, .003, 'harness', 'torso', n=40, taut=30, cols=5))); 
    from kit import Part, RY, RX, T as Tr
    h, _ = A.cast((0, -.6, 1.245), (0, 1, 0), 1.); p = Part('qrb'); p.lathe([(0, .017), (.022, .017), (.030, .0155), (.0345, .012), (.0365, .006), (.0365, -.010), (0, -.010)], 0, 1.245, -h.y+.004, 'z', 36, 'metal'); p.lathe([(.024, .0165), (.0245, .0185), (.027, .0185), (.0275, .0155)], 0, 1.245, -h.y+.004, 'z', 30, 'metal'); O += [crisp(q) for q in body_of(p, {}, 'torso')]
    O.append(A.add(belt(A, 'waistweb', 1.005, .044, .0032, 'harness', '', taut=14)))
    # helmet: leather over the head, its edge drawn round the face, earphones, goggles pushed up
    o = b.mesh('cap', ('body',), keep=lambda m, f: m[2] > nz+.012); relax(o, 5); fine(o, 3); P = pts(o); N = norms(o); y, z = (P[:, 1]-e[1])/k, (P[:, 2]-e[2])/k; x = np.abs(P[:, 0])/k
    face = np.maximum(np.hypot(x/.058, (z+.030)/.080)-1, (y-.052)/.05); face = np.where(y < .06, face*.05, .05); neck = (P[:, 2]-(nz+.045+.5*np.clip(e[1]+.08-P[:, 1], 0, .1)*0-.018*step(y, .08, .16)))
    sd = np.minimum(face, neck); t = -.0025+.0075*step(sd, 0, .005); seam = np.minimum(np.abs(x-.030), 9)*(z > .02); t += .0012*np.exp(-(seam/.0016)**2)-.0006*np.exp(-(np.abs(seam-.004)/.001)**2); setpts(o, P+N*t[:, None]); g = bmesh.new(); g.from_mesh(o.data); g.verts.ensure_lookup_table(); bmesh.ops.delete(g, geom=[g.verts[i] for i in np.flatnonzero(sd < -.004)], context='VERTS'); g.to_mesh(o.data); g.free(); O.append(give(o, 'cap', 'head')); H = Under(o)
    from kit import Part, RY, RX, T as Tr
    ear = b.V[b.body]; ez, ey = e[2]-.018*k, e[1]+.088*k
    for s in (1, -1):
        h, _ = H.cast((s*.2, ey, ez), (-s, 0, 0), .3); X = abs(h.x) if h else .085; p = Part('phone'); p.lathe([(0, .030), (.018, .030), (.024, .027), (.0255, .020), (.034, .017), (.040, .010), (.043, -.002), (.043, -.02), (0, -.02)], s*(X-.012), ez, -ey, 'x' if s > 0 else '-x', 28, 'cap'); p.lathe([(0, .0325), (.012, .0325), (.0145, .030), (0, .029)], s*(X-.012), ez, -ey, 'x' if s > 0 else '-x', 20, 'rubber'); p.tube([(s*(X+.012), ez-.026, -ey), (s*(X+.012), ez-.05, -ey+.004), (s*(X-.006), ez-.085, -ey+.004), (s*.05, ez-.135, -ey+.03)], .003, 8, 'rubber'); O += [crisp(q) for q in body_of(p, {}, 'head')]
    O.append(strap(H, 'chinst', [(.078, e[1]+.070, e[2]-.050), (.055, e[1]+.050, e[2]-.095), (0, e[1]+.030, e[2]-.119), (-.055, e[1]+.050, e[2]-.095), (-.078, e[1]+.070, e[2]-.050)], .017, .0026, 'strapl', 'head', n=40, taut=2)) if False else None
    # goggles on the brow
    gz = e[2]+.066*k; gc = Vector((0, e[1]+.080, gz)); G2 = Under(o); gs = belt(G2, 'gstrap', lambda a: gz+.012*math.cos(a)-.006, .022, .003, 'rubber', 'head', cy=e[1]+.082, r=.2, taut=8); O.append(gs); G2.add(gs)
    for s in (1, -1):
        h, n = G2.cast((s*.033, -.6, gz+.006), (0, 1, 0), 1.); d = Vector((s*.30, -.90, .28)).normalized(); c = h+d*.004; q = d.to_track_quat('Z', 'Y').to_matrix(); m = 32
        def oval(r, zz): return [c+q @ Vector((r*1.12*math.cos(2*math.pi*i/m), r*.94*math.sin(2*math.pi*i/m), zz)) for i in range(m)]
        for name, pr, mt in (('gcup', [(.033, -.016), (.0325, .004), (.030, .012), (.0265, .0125), (.0265, .008)], 'rubber'), ('grim', [(.0305, .0105), (.0310, .0150), (.0285, .0170), (.0255, .0155), (.0255, .011)], 'metal'), ('glens', [(.0262, .0125), (.018, .0142), (.008, .0150), (.0005, .0152)], 'glass')):
            V = [v for r, zz in pr for v in oval(r, zz)]; F = [[a*m+i, a*m+(i+1) % m, (a+1)*m+(i+1) % m, (a+1)*m+i] for a in range(len(pr)-1) for i in range(m)]; O.append(crisp(make(f'{name}{s}', V, F, mt, 'head'), 40))
    p = Part('bridge'); p.box(.018, .010, .008, 0, gz+.008, -(G2.cast((0, -.6, gz+.008), (0, 1, 0), 1.)[0].y-.010), .002, 'metal'); O += [crisp(q) for q in body_of(p, {}, 'head')]
    O = [o for o in O if o is not None]; ground(O, lo); b.shift = -lo
    for n, q in b.bones.items(): q[0].z -= lo; q[1].z -= lo
    return b, O
if __name__ == '__main__': look_at('airman', build, MATS)
