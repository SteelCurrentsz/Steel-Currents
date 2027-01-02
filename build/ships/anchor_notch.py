"""The notch cut in a deck's edge a bow anchor lies in: a scoop taken out of her plating and her deck together, the anchor
on its slope with its shank up her deck. (KMS Frithjof.)"""
import bmesh, bpy, math
from common import *

pi = math.pi
def _seg(p, a, b):
    d = (b[0]-a[0], b[1]-a[1]); k = max(0, min(1, ((p[0]-a[0])*d[0]+(p[1]-a[1])*d[1])/(d[0]**2+d[1]**2+1e-9))); return math.hypot(p[0]-a[0]-k*d[0], p[1]-a[1]-k*d[1])
def _at(q, z):
    for (x0, z0), (x1, z1) in zip(q, q[1:]):
        if z1 <= z <= z0: return x1+(x0-x1)*(z-z1)/(z0-z1+1e-9)
    return q[0][0] if z > q[0][1] else q[-1][0]


class Notch:
    """inner: her notch's inboard edge (x, z), from her side forward to its after end; outer: its outboard edge from there forward to
    her side; r, deep: how far in its floor goes on falling, how far down it gets."""
    def __init__(s, L, on, inner, outer, r=1.45, deep=1.85):
        s.L, s.on, s.inner, s.outer, s.r, s.deep = L, on, inner, outer, r, deep; s.z1, s.z0, s.zs = inner[0][1], inner[-1][1], outer[-1][1]
    def drop(s, x, z):
        e = min(_seg((x, z), a, b) for q in (s.inner+[(9, s.z1)][:0], s.outer) for a, b in zip(q, q[1:]))
        e = min(e, abs(s.z1-z) if x > s.inner[0][0] else 9, math.hypot(x-s.inner[0][0], z-s.z1), abs(z-s.zs) if x > s.outer[-1][0] and z > s.zs else 9)
        k = min(1, e/s.r); t = min(1, max(0, (z-s.z0)/(s.zs-s.z0))); return .1+s.deep*math.sqrt(max(0, 1-(1-k)**2))*(.16+.84*t*t*(3-2*t))
    def floor(s, x, z): return s.L.sheer(z)-s.drop(x, z)
    def cut(s, H, mat='grey'):
        "the scoop taken out of her hull on both sides"
        V, F = [], []; n, m = 56, 30; Z = [s.z0+(s.zs-1e-3-s.z0)*i/(n//2) for i in range(n//2+1)]+[s.zs+1e-3+(s.z1-s.zs-1e-3)*i/(n//2) for i in range(n//2+1)]
        for g in (1, -1):
            o = len(V); w = m+1
            for z in Z:
                a = _at(s.inner, z); b = _at(s.outer[::-1], z) if z < s.zs else 7.5
                for j in range(w): u = (1-math.cos(pi*j/m))/2 if z < s.zs else (j/m)**1.5; x = a+(b-a)*u; V.append((g*x, s.floor(x, z), z))
            t = len(V)
            for z in Z:
                a = _at(s.inner, z); b = _at(s.outer[::-1], z) if z < s.zs else 7.5
                for j in range(w): u = (1-math.cos(pi*j/m))/2 if z < s.zs else (j/m)**1.5; V.append((g*(a+(b-a)*u), s.L.sheer(z)+2, z))
            N = len(Z); q = []
            for i in range(N-1):
                for j in range(m): a, b, c, d = i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1; q += [(o+a, o+d, o+c, o+b), (t+a, t+b, t+c, t+d)]
                for j, k in ((0, 1), (m, -1)): a, b = i*w+j, (i+1)*w+j; q.append((o+a, o+b, t+b, t+a)[::k])
            for i, k in ((0, -1), (N-1, 1)):
                for j in range(m): a, b = i*w+j, i*w+j+1; q.append((o+a, o+b, t+b, t+a)[::k])
            F += q if g > 0 else [f[::-1] for f in q]
        if mat not in H.mats: H.mats.append(mat)
        ob = []
        for nm, v, f, mi in (('h', H.V, H.F, H.M), ('c', V, F, [H.mats.index(mat)]*len(F))):
            me = bpy.data.meshes.new(nm); me.from_pydata([tuple(p) for p in v], [], f); [me.materials.append(bpy.data.materials.new('_notch')) for k in H.mats]; me.polygons.foreach_set('material_index', mi)
            bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces) if nm == 'c' else None; bm.to_mesh(me); bm.free()
            a = bpy.data.objects.new(nm, me); bpy.context.scene.collection.objects.link(a); ob.append(a)
        md = ob[0].modifiers.new('b', 'BOOLEAN'); md.operation = 'DIFFERENCE'; md.solver = 'EXACT'; md.use_hole_tolerant = True; md.material_mode = 'INDEX'; md.object = ob[1]
        bpy.context.view_layer.update(); me = ob[0].evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); k = len(H.F)
        H.V = [Vector(v.co) for v in me.vertices]; H.F = [tuple(p.vertices) for p in me.polygons]; H.M = [p.material_index for p in me.polygons]; print('notch', k, '->', len(H.F), 'faces')
        for a in ob: bpy.data.objects.remove(a)
        for a in [a for a in bpy.data.materials if a.name.startswith('_notch')]: bpy.data.materials.remove(a)
    def edge(s, F, w=.26):
        "the steel strip and the bar round its edge"
        L, on = s.L, s.on
        for g in (1, -1):
            for q, k in ((s.inner, -1), (s.outer[:-1]+[(s.outer[-1][0]-.02, s.zs)], 1)):
                P_ = []
                for i, (x, z) in enumerate(q):
                    a, b = q[max(0, i-1)], q[min(len(q)-1, i+1)]; d = (b[0]-a[0], b[1]-a[1]); l = math.hypot(*d); P_.append(((x, z), (x+k*0+(d[1]/l)*w, z-(d[0]/l)*w)))
                v = [(g*x, on(x, z)+.022, z) for p in P_ for x, z in p]; f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(P_)-1)]
                if (Vector(v[1])-Vector(v[0])).cross(Vector(v[3])-Vector(v[0])).y < 0: f = [a[::-1] for a in f]
                F.add(v, f, 'deck'); F.tube([(g*x, on(x, z)+.03, z) for x, z in q], .05, 6, 'grey')
    def anchor(s, F, x, z, z2, k=1.0):
        "a stockless anchor: its crown at z down in the scoop, its shank up the slope to its pipe at z2"
        oc = ((-1, -.7), (-.8, -1), (.8, -1), (1, -.7), (1, .7), (.8, 1), (-.8, 1), (-1, .7)); hy = s.on(x, z2)+.3; cy = s.L.sheer(z)-.3
        for g in (1, -1):
            l = math.hypot(z-z2, hy-cy)/k
            with F.at(T(g*x, cy, z) @ RY(pi) @ RX(-math.atan2(hy-cy, z-z2)) @ Matrix.Scale(k, 4)):
                F.loft([[(a*.2*w, b*.2*w, c) for a, b in oc] for c, w in ((-.4, 1.1), (1.0, 1), (l-.1, .8), (l, .6))], 'dark', caps=True); F.ring(.24, .07, 0, 0, l+.14, 'x', 22, 8, 'dark'); F.lathe([(.27, -.16), (.27, .16)], 0, 0, l*.55, 'z', 20, 'smooth')
                F.loft([[(a*w, b*h, c) for a, b in oc] for c, w, h in ((-.62, .5, .2), (-.5, .7, .36), (-.1, .7, .36), (.05, .5, .25))], 'dark', caps=True)
                for q in S2_: F.loft([[(q*x_+a*w, y_+b*h, c_) for a, b in oc] for x_, y_, c_, w, h in [(.5, 0, -.4, .2, .24), (.82, 0, .0, .17, .2), (.95, 0, .6, .13, .14), (.98, 0, 1.25, .03, .04)]], 'dark', caps=True)
            # the chain's stopper she hangs from
            b = s.on(x, z2); F.box(.62, .22, .6, g*x, b+.11, z2-.32, .03, 'grey'); [F.box(.1, .5, .6, g*x+e, b+.25, z2-.32, .02, 'grey') for e in (-.26, .26)]


S2_ = (1, -1)
