"""What the big enclosed turrets share: an armoured house cut from flat plates with its edges chamfered, the gun ports let into its face, the
canvas over them, the guns themselves as plain turned solids, ladders, hoods, rangefinder boxes, hatches. The outside only."""
from mountkit import *
import mountkit as U
from bofors import bolt, bolts, cub, X, Y, Z
from vls8 import hexb
from gunhouse127 import grab
from mathutils.geometry import tessellate_polygon
import random
def F_(p, n, up): return frame(p, n, up)
def stad(w, h0, h1, k):
    """A tall oval: half width w, its two round ends centred h0 and h1 up."""
    return [(w*math.cos(a), (h1 if math.sin(a) >= 0 else h0)+w*math.sin(a)) for a in [2*pi*(i+.5)/k for i in range(k)]]
def house(h, VS, FS, chamfer=.035, ports=(), ang=24, depth=.34, mat='paint', segs=1):
    """A shut body of flat faces (loops into VS), chamfered where two meet at more than `ang`. ports: (face no., frame, outline) cut through that face."""
    bm = bmesh.new(); bv = [bm.verts.new(V(v)) for v in VS]; bf = [bm.faces.new([bv[i] for i in f]) for f in FS]; bm.faces.ensure_lookup_table(); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update(); N = {i: bm.faces[i].normal.copy() for i, _, _ in ports}
    if not U.LOD: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if math.degrees(e.calc_face_angle(0)) > ang], offset=chamfer, segments=segs, profile=.5, affect='EDGES', clamp_overlap=True)
    bm.normal_update(); bm.verts.index_update(); P = [v.co.copy() for v in bm.verts]; out = []; faces = list(bm.faces); take = {}
    for i in N: take[max((f for f in faces if f.normal.dot(N[i]) > .9999), key=lambda f: f.calc_area())] = i
    for f in faces:
        q = [v.index for v in f.verts]
        if f not in take: out.append(q); continue
        i = take[f]; n = N[i]; loops = [[P[k] for k in q]]; ix = list(q)
        for j, M, o in ports:
            if j != i: continue
            L = [M @ V((x, y, 0)) for x, y in o]; a = len(P); P += L; b = len(P); P += [p-n*depth for p in L]; m = len(L); loops.append(L); ix += range(a, a+m); out += [(a+k, a+(k+1) % m, b+(k+1) % m, b+k) for k in range(m)]
        al = [p for l in loops for p in l]
        for a, b, c in tessellate_polygon(loops): out.append((ix[a], ix[b], ix[c]) if (al[b]-al[a]).cross(al[c]-al[a]).dot(n) > 0 else (ix[c], ix[b], ix[a]))
    bm.free(); h.add(P, out, mat)
def seam(h, a, b, n, w=.014, mat='dark'):
    """The joint between two plates: a dark line a hair proud of them."""
    a, b = V(a), V(b); n = V(n).normalized(); h.bar([a-n*.004, b-n*.004], n, w, .007, mat)
def ladder(h, a, b, n, w=.40, step=.30, off=.115, mat='dark', top=None, feet=3):
    """Two flat stringers on brackets, round rungs between; top: how far its heads turn over the edge, along that vector."""
    a, b, n = V(a), V(b), V(n).normalized(); t = (b-a).normalized(); s = t.cross(n); L = (b-a).length; hi = not U.LOD
    for q in (-1, 1):
        P = [a+s*q*w/2+n*off, b+s*q*w/2+n*off]
        if top: P += [b+s*q*w/2+n*off*.9+t*.10+V(top)*.06, b+s*q*w/2+t*.06+V(top)*.20]
        h.bar(P, s, .055, .014, mat)
        for k in range(feet if hi else 2): p = a+t*lerp(.14*L, .88*L, k/max(1, (feet if hi else 2)-1))+s*q*w/2; h.bar([p-n*.004, p+n*off], t, .045, .012, mat)
    m = round(L/step)
    for k in range(m): p = a+t*(L*(k+.5)/m)+n*(off+.002); h.tube([p-s*w/2, p+s*w/2], .0125, 6 if hi else 3, mat, cap=False)
def sight(h, F, w=.72, ht=.62, d=.44, q=1):
    """A pointer's or trainer's sight: a deep box with all its corners round, on a bolted oval foot, its window at the forward end."""
    hi = not U.LOD; k = 5 if hi else 2; e = 1 if (F.to_3x3() @ X).y > 0 else -1
    def rr(a, b, r): return [(cx+r*math.cos(t), cy+r*math.sin(t)) for cx, cy, t0 in ((a-r, b-r, 0), (-a+r, b-r, pi/2), (-a+r, -b+r, pi), (a-r, -b+r, 1.5*pi)) for t in [t0+pi/2*i/k for i in range(k+1)]]
    n = F.to_3x3() @ Z; foot = [F @ V((x, y, .045)) for x, y in rr(w*.66, ht*.66, .16)]; h.plate(foot, n, .05); R = []; m = 4*(k+1)
    for i, z in ((0, .03), (0, d-.13), (.012, d-.075), (.040, d-.032), (.078, d-.008), (.125, d)) if hi else ((0, .03), (0, d-.05), (.07, d)): R.append([F @ V((x, y, z)) for x, y in rr(w/2-i, ht/2-i, .12)])
    h.add([p for r in R for p in r], [(a*m+i, a*m+(i+1) % m, a*m+m+(i+1) % m, a*m+m+i) for a in range(len(R)-1) for i in range(m)]+[tuple((len(R)-1)*m+i for i in range(m)), tuple(range(m))[::-1]])
    if hi:
        L = [F @ V((x, y, .045)) for x, y in rr(w*.60, ht*.60, .14)]; Q = resample(L, n=14, closed=True); [hexb(h, p, n, .017, .016, False) for p in Q]
    M = F_(F @ V((e*(w/2-.002), 0, d*.55)), F.to_3x3() @ X*e, F.to_3x3() @ Z); h.box((ht*.50, d*.52, .014), M, c=.004 if hi else 0); h.box((ht*.38, d*.40, .006), M @ Matrix.Translation(V((0, 0, .013))), 'glass')
def rangebox(h, q, x0, y0, y1, zt, zb, reach, xs=None):
    """One end of the rangefinder standing out of the side: flat above, rounded below, cut off on a slant, its window looking ahead."""
    hi = not U.LOD; r = .30; k = 5 if hi else 2; H = zt-zb
    def sec(x, i=0, c0=0.0): return [V((q*x, y0+i, zt-i)), V((q*x, y0+i, zb+r)), *[V((q*x, y0+r-(r-i)*math.cos(t), zb+r-(r-i)*math.sin(t))) for t in [pi/2*j/k for j in range(1, k+1)]], *[V((q*x, y1-r+(r-i)*math.sin(t), zb+r-(r-i)*math.cos(t))) for t in [pi/2*j/k for j in range(k)]], V((q*x, y1-i, zb+r)), V((q*x, y1-i, zt-i))]
    a, e = sec(x0-.75), sec(x0+reach); c = sec(x0+reach+.03, .05); cut = lambda p: p-V((q*.42*max(0, (zt-p.z)/H)**1.4, 0, 0)) ; e = [cut(p) for p in e]; c = [cut(p) for p in c]; m = len(a); vs = a+e+c; h.add(vs, [(j*m+i, j*m+(i+1) % m, j*m+m+(i+1) % m, j*m+m+i) for j in (0, 1) for i in range(m)]+[tuple(range(m))[::-1]])
    mid = sum(c, V())/m; h.add(c+[mid], [(i, (i+1) % m, m) for i in range(m)])                                  # its slanted end, which is a little hollow
    fx = xs or (lambda y: x0); o = [p+V((0, p.y-(y0+y1)/2, p.z-(zt+zb)/2)).normalized()*.10 for p in sec(x0)]; o = [V((q*(fx(p.y)+.040), p.y, min(p.z, zt))) for p in o]; n = (o[-1]-o[0]).cross(Z); n = (n if n.x*q > 0 else -n).normalized(); h.plate(o, n, .07)                     # the flange it is bolted on by
    if hi: [hexb(h, p-(p-V((p.x, (y0+y1)/2, (zt+zb)/2))).normalized()*.05, n, .019, .018, False) for p in resample(o, .24)]
    w = F_((q*(x0+reach*.56), y1+.001, zt-H*.40), Y, Z); h.box((.78, .44, .022), w, c=.006 if hi else 0); h.box((.64, .30, .008), w @ Matrix.Translation(V((0, 0, .019))), 'glass'); hi and [hexb(h, w @ V((a*.35, b*.18, .022)), Y, .011, .010, False) for a in (-1, -.33, .33, 1) for b in (-1, 1)]; h.box((.86, .05, .11), w @ Matrix.Translation(V((0, .245, 0))), c=.006 if hi else 0)
    hi and [grab(h, F_(V((q*(x0+d), (y0+y1)/2, zt)), Z, Y), .28, .07, .010) for d in (.5, 1.3)]
def bag(c, M, w, h0, h1, out=.55, lean=.18, seed=0, k=None, mat='bloomer'):
    """The canvas over one gun port: a loose fat oval laced down round its edge. M: x across, y up the face, z out of it."""
    hi = not U.LOD; k = k or (56 if hi else 18); T = (0, .02, .07, .16, .30, .48, .68, .86, 1) if hi else (0, .08, .35, .7, 1); rnd = random.Random(seed); ph = [rnd.uniform(0, 2*pi) for _ in range(6)]; O = stad(w, h0, h1, k); cm = ((0), (h0+h1)/2); vs, fs = [], []; n = M.to_3x3() @ Z
    for t in T:
        s = 1-t; rise = out*(1-s**3.2)**.62 if t else 0
        for i, (x, y) in enumerate(O):
            a = math.atan2(y-cm[1], x); u = (y-cm[1])/((h1-h0)/2+w); e = math.sin(pi*min(1, t*1.25))**1.0 if t < .8 else .12
            f = (.050*math.sin(9*a+ph[0]+2.1*t)+.034*math.sin(14*a+ph[1]-3*t)+.028*math.sin(23*a+ph[2]+5*t))*e; sag = -lean*u*rise
            bul = 1+.10*math.sin(pi*min(1, t*3.2)) if t < .32 else 1
            vs.append(M @ V((x*s*bul, cm[1]+(y-cm[1])*s*bul+f*.5*math.sin(a), rise+f+sag)))
    m = len(T)
    for j in range(m-2): fs += [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for i in range(k)]
    a = (m-2)*k; top = (m-1)*k; fs += [(a+i, a+(i+1) % k, top) for i in range(k)]; vs = vs[:top]+[M @ V((0, cm[1], out*.99))]; fs.append(tuple(range(k))[::-1]); c.add(vs, fs, mat)
    L = [M @ V((x*1.035, cm[1]+(y-cm[1])*1.035, .004)) for x, y in O]; c.tube([p+n*.012 for p in L], .020, 5 if hi else 3, 'dark', closed=True)                # the iron that holds it down, with its toggles
    if hi:
        for p in resample([M @ V((x*1.06, cm[1]+(y-cm[1])*1.06, 0)) for x, y in O], .24, closed=True): hexb(c, p, n, .015, .022, False)
def sock(g, o, s0, r0, s1, r1, seed=0, mat='bloomer'):
    """The neck of the canvas, which lifts with the gun: from the iron collar back into the fat of it, drawn into folds."""
    hi = not U.LOD; k = 48 if hi else 16; T = [i/9 for i in range(10)] if hi else (0, .3, .65, 1); rnd = random.Random(seed+50); ph = [rnd.uniform(0, 2*pi) for _ in range(4)]; vs = []
    for t in T:
        r = lerp(r0, r1, t**1.25)+.045*math.sin(pi*t); y = lerp(s0, s1, t)
        for i in range(k): a = 2*pi*i/k; f = (.030*math.sin(8*a+ph[0]+1.8*t)+.020*math.sin(13*a+ph[1]-2*t)+.014*math.sin(21*a+ph[2]+3*t))*math.sin(pi*min(1, .12+t*.9)); d = -.07*t*max(0, -math.sin(a)); vs.append(o+V(((r+f)*math.cos(a), y+f*.6, (r+f)*math.sin(a)+d)))
    m = len(T); g.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m-1) for i in range(k)]+[tuple(range(k))[::-1], tuple((m-1)*k+i for i in range(k))], mat)
def collar(g, o, s, r):
    """The bolted iron ring at the gun's own end of the canvas."""
    g.lathe([(r-.060, -.05), (r+.055, -.05), (r+.055, .020), (r+.030, .030), (r+.030, .080), (r+.010, .095), (r-.060, .095), (r-.060, -.05)], o+Y*s, Y, U.sg(44)); U.LOD or bolts(g, o+Y*(s+.030), Y, r+.042, 20, .012, .014)
def gun(name, o, prof, bore, hoops=(), band=None, lip=.03):
    """One barrel: its turned outline [(radius, along)] from behind the canvas to the muzzle, the mouth hollow and black."""
    b = Part(name, o); r1, L = prof[-1]; sg = U.sg
    b.lathe([(0, prof[0][1]), prof[0]]+list(prof[1:-1])+[(r1, L-lip), (r1-lip*.7, L), (bore+.012, L), (bore, L-.012), (bore, L-bore*.5)], o, Y, sg(44)); b.lathe([(bore, L-bore*.5), (bore*.985, L-bore*4.2), (0, L-bore*4.2)], o, Y, sg(30), 'bore')
    for s, r, w, hgt in hoops: b.lathe([(r-.004, s-w/2-hgt), (r+hgt, s-w/2), (r+hgt, s+w/2), (r-.004, s+w/2+hgt)], o, Y, sg(44))
    if band: s0, s1, r = band; b.lathe([(r-.004, s0), (r+.003, s0+.003), (r+.003, s1-.003), (r-.004, s1)], o, Y, sg(44), 'gun')
    return b
def cowl(h, p, r=.26, ht=.34):
    """A mushroom ventilator."""
    h.lathe([(r, -.02), (r, ht*.55), (r*1.5, ht*.62), (r*1.55, ht*.92), (r*1.2, ht*1.12), (0, ht*1.2)], p, Z, U.sg(28)); U.LOD or bolts(h, V(p)+Z*.001, Z, r*1.16, 10, .012, .012)
def periscope(h, p, r=.17, ht=.42, look=(0, 1, 0)):
    """A trainable periscope's head: collar, post, domed hood with its window."""
    p = V(p); d = V(look).normalized(); h.lathe([(r*1.55, -.01), (r*1.55, .045), (r*1.1, .060), (r*1.05, ht*.45), (r*1.25, ht*.50), (r*1.25, ht*.86), (r*.95, ht), (0, ht*1.06)], p, Z, U.sg(26)); h.box((r*1.3, ht*.27, .03), F_(p+d*r*1.20+Z*ht*.68, d, Z), c=.008 if not U.LOD else 0); h.box((r*1.05, ht*.18, .006), F_(p+d*(r*1.20+.029)+Z*ht*.68, d, Z), 'glass'); U.LOD or bolts(h, p+Z*.045, Z, r*1.34, 8, .012, .012)
def hatch(h, p, w=.86, l=.86, n=(0, 0, 1), up=(0, 1, 0)):
    """A flush armoured hatch: raised lid on a low coaming, hinges, a wheel's boss, its grab."""
    hi = not U.LOD; F = F_(p, n, up); n = V(n).normalized(); h.box((w+.12, l+.12, .035), F, c=.012 if hi else 0); h.box((w, l, .060), F @ Matrix.Translation(V((0, 0, .034))), c=.016 if hi else 0)
    for q in (-1, 1): h.lathe([(0, -.10), (.034, -.10), (.034, .10), (0, .10)], F @ V((q*w*.30, -l/2-.02, .060)), F.to_3x3() @ X, 10 if hi else 5); hi and h.box((.10, .22, .022), F @ Matrix.Translation(V((q*w*.30, -l/2+.08, .092))), c=.005)
    if hi: grab(h, F @ Matrix.Translation(V((0, l*.28, .092))), .26, .065, .011); [hexb(h, F @ V((a*(w/2+.032), b*(l/2+.032)*.86, .034)), n, .014, .012, False) for a in (-1, 1) for b in (-1, -.33, .33, 1)]
def eye(h, p, n, t, r=.075):
    """A lifting eye on its pad."""
    p, n, t = V(p), V(n).normalized(), V(t).normalized(); F = F_(p, n, t); h.box((.20, .12, .022), F, c=.006 if not U.LOD else 0); c = p+n*(.022+r*.7); h.tube([c+(t*math.cos(a)+n*math.sin(a))*r for a in [2*pi*i/(14 if not U.LOD else 8) for i in range(14 if not U.LOD else 8)]], .019, 6 if not U.LOD else 3, closed=True)
def jackstay(h, P, n, step=.9, off=.085, r=.011):
    """A rod on stubs along an edge, for lashings."""
    n = V(n).normalized(); Q = resample(P, step); h.tube([V(p)+n*off for p in P], r, 5 if not U.LOD else 3, 'rail'); [h.bar([p-n*.003, p+n*(off+.008)], (P[1]-P[0]) if isinstance(P[0], Vector_) else V(P[1])-V(P[0]), .035, .010) for p in Q]
Vector_ = V
def ring(base, r, z=.11):
    """The roller path's cover the house turns on."""
    base.lathe([(r-.5, 0), (r+.06, 0), (r+.06, .035), (r, .050), (r, z-.012), (r-.5, z-.012), (r-.5, 0)], (0, 0, 0), Z, U.sg(96))
def plan_at(plan, a):
    """How far out the foot of the walls is at angle a, and which way that wall faces. plan: (x, y) round the house."""
    d = V((math.cos(a), math.sin(a), 0)); best = (0, d)
    for p, q in zip(plan, plan[1:]+plan[:1]):
        e = V((q[0]-p[0], q[1]-p[1], 0)); den = d.x*e.y-d.y*e.x
        if abs(den) < 1e-9: continue
        t = (p[0]*e.y-p[1]*e.x)/den; u = (p[0]*d.y-p[1]*d.x)/den
        if t > 0 and -1e-6 <= u <= 1+1e-6 and t > best[0]: n = V((e.y, -e.x, 0)).normalized(); best = (t, n if n.dot(d) > 0 else -n)
    return best
def apron(h, plan, R, z, step=7.5, drop=.10, lo=.10, a0=-200, a1=200, webs=False):
    """The round shelf that stands out from under the walls: its plate, its lip, a row of bolts; webs: three-cornered brackets up to the wall, where a photograph shows them."""
    h.lathe([(R-1.25, z+.035), (R-.02, z-.012), (R, z-.022), (R, z-drop), (R-.05, z-drop), (R-1.25, z-drop+.02)], (0, 0, 0), Z, U.sg(112)); hi = not U.LOD
    for i in range(round(360/step)):
        a = math.radians(i*step+step/2); r, n = plan_at(plan, a); gap = R-r
        if gap < lo or gap > .9: continue
        d = V((math.cos(a), math.sin(a), 0)); t = V((-d.y, d.x, 0)); f = lambda q: z+.035-.047*(q-(R-1.25))/1.23; k = min(.17, gap*.75)
        hi and webs and h.plate([d*(r-.02)+t*.008+Z*(f(r)-.004), d*(R-.05)+t*.008+Z*(f(R-.05)-.002), d*(R-.05)+t*.008+Z*(f(R-.05)+.016), d*(r-.02)+t*.008+Z*(f(r)+k)], t, .016)
        if hi:
            for j in range(3): b = a+math.radians(step*(j-1)/3+step/6); r2, _ = plan_at(plan, b); R-r2 > lo+.04 and h.rivet(V((math.cos(b), math.sin(b), 0))*(r2+.05)+Z*f(r2+.05), Z, .020)
def lug(h, p, n, r=.055, l=.13):
    """A bent iron eye standing off a wall."""
    if U.LOD: return
    p, n = V(p), V(n).normalized(); c = p+n*(l+r*.6); h.tube([p-n*.005, p+n*l]+[c+(Z*math.cos(a)*1+n*math.sin(a))*r for a in [-pi/2+.5+1.55*pi*i/9 for i in range(10)]], .011, 5)
def hoopr(h, P, ht=.30, r=.017, n=(0, 0, 1)):
    """A low pipe rail: legs down at its ends and every so often between, its corners round."""
    n = V(n); Q = [V(p) for p in P]; d0 = (Q[1]-Q[0]).normalized(); d1 = (Q[-1]-Q[-2]).normalized(); c = min(.09, ht*.4); L = [Q[0]-n*.005, Q[0]+n*(ht-c), Q[0]+n*(ht-c*.3)+d0*c*.3, Q[0]+n*ht+d0*c]+[q+n*ht for q in Q[1:-1]]+[Q[-1]+n*ht-d1*c, Q[-1]+n*(ht-c*.3)-d1*c*.3, Q[-1]+n*(ht-c), Q[-1]-n*.005]
    h.tube(L, r, 7 if not U.LOD else 3); R = resample(Q, 1.1); [h.tube([p-n*.004, p+n*(ht-r*.5)], r*.8, 6 if not U.LOD else 3, cap=False) for p in R[1:-1]]
def steps(h, a, b, n, w=.40, step=.29, off=.10, mat='dark'):
    """Rungs bent out of bar, each made fast to the plate by itself."""
    a, b, n = V(a), V(b), V(n).normalized(); t = (b-a).normalized(); s = t.cross(n); m = round((b-a).length/step)
    for k in range(m): p = a+(b-a)*(k+.5)/m; h.bar([p-s*w/2-n*.004, p-s*w/2+n*off, p+s*w/2+n*off, p+s*w/2-n*.004], t, .034, .012, mat, cap=False)
def rangebox2(h, q, y0, y1, zt, zb, reach, xs):
    """The rounder rangefinder box of the earlier ships: every edge rolled, its outer end a plate studded all round, its window in the forward side."""
    hi = not U.LOD; H = zt-zb; D = y1-y0; k = 5 if hi else 2; x0 = xs((y0+y1)/2)
    def sec(x, i=0.0, ins=0.0):
        rt, rb = .13, .44; o = []
        for cy, cz, r, a0 in ((y1-rt-ins, zt-rt-ins, rt, 0), (y0+rt+ins, zt-rt-ins, rt, pi/2), (y0+rb+ins, zb+rb+ins, rb, pi), (y1-rb-ins, zb+rb+ins, rb, 1.5*pi)): o += [V((q*(x-i*max(0, (cy+r*math.cos(t)-y0)/D)), cy+r*math.cos(t), cz+r*math.sin(t))) for t in [a0+pi/2*j/k for j in range(k+1)]]
        return o
    a, b, c, e = sec(x0-.75), sec(x0+reach-.07, .22), sec(x0+reach-.015, .22, .018), sec(x0+reach, .22, .07); m = len(a); vs = a+b+c+e
    h.add(vs, [(j*m+i, j*m+(i+1) % m, j*m+m+(i+1) % m, j*m+m+i) for j in range(3) for i in range(m)]+[tuple(range(m))[::-1], tuple(3*m+i for i in range(m))]); n = (e[m//4]-e[0]).cross(e[m//2]-e[0]); n = (n if n.x*q > 0 else -n).normalized()
    hi and h.rivets([p for p in sec(x0+reach+.001, .22, .125)], n, .13, .016, closed=True)
    o = [p+V((0, p.y-(y0+y1)/2, p.z-(zt+zb)/2)).normalized()*.10 for p in sec(x0)]; o = [V((q*(xs(p.y)+.045), p.y, min(p.z, zt+.06))) for p in o]; nn = (o[0]-o[m//2]).cross(Z); nn = (nn if nn.x*q > 0 else -nn).normalized(); h.plate(o, nn, .08)
    hi and [hexb(h, p-(p-V((p.x, (y0+y1)/2, (zt+zb)/2))).normalized()*.05, nn, .021, .020, False) for p in resample(o, .21, closed=True)]
    w = F_((q*(x0+reach*.60), y1-.004, zt-H*.44), Y, Z); h.box((.92, .62, .030), w, c=.008 if hi else 0); h.box((.74, .46, .008), w @ Matrix.Translation(V((0, 0, .027))), 'glass'); hi and [hexb(h, w @ V((a*.41, b*.26, .030)), Y, .012, .010, False) for a in (-1, -.33, .33, 1) for b in (-1, 1)]
