"""Shapes for the bridge kit, in the ship's own frame: x to port, y up, z to the bow, metres.
Everything is a Blender bmesh, bevelled where a hand would find an edge."""
import bpy, bmesh, math, numpy as np
from mathutils import Vector, Matrix
PI = math.pi
SLOTS = ['paint', 'brass', 'steel', 'black', 'wood', 'red', 'leather', 'cream', 'glass', 'trim', 'glow', 'rubber', 'mirror', 'canvas', 'green']
V = Vector
class Part:
    """One rigid piece: triangles, each with a slot, and which way each corner looks."""
    def __init__(s, name): s.name = name; s.P = []; s.N = []; s.S = []; s.at = (0, 0, 0)
    def add(s, bm, slot, m=None, smooth=38):
        if m is not None: bm.transform(m)
        bm.normal_update(); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.normal_update()
        lim = math.cos(math.radians(smooth)); k = SLOTS.index(slot)
        for f in bm.faces:
            if f.calc_area() < 1e-9: continue
            for l in f.loops:
                n = V((0, 0, 0))
                for g in l.vert.link_faces:
                    if g.normal.dot(f.normal) > lim: n += g.normal*g.calc_area()
                s.P.append(tuple(l.vert.co)); s.N.append(tuple(n.normalized() if n.length > 1e-12 else f.normal))
            s.S.append(k)
        bm.free(); return s
    # ---- the shapes ----
    def box(s, slot, c, d, bev=.006, rot=None, seg=2):
        """Middle of its foot at c, d across, up and along; rot is turned about c."""
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bm.transform(Matrix.Diagonal((d[0], d[1], d[2], 1)))
        b = min(bev, min(d)*.45)
        if b > .0008: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=seg if b > .004 else 1, profile=.5, affect='EDGES')
        return s.add(bm, slot, Matrix.Translation((c[0], c[1], c[2])) @ (eul(rot) if rot else Matrix()) @ Matrix.Translation((0, d[1]/2, 0)))
    def lathe(s, slot, prof, at=(0, 0, 0), axis='y', seg=28, arc=2*PI, a0=0, m=None, smooth=38):
        """prof is (radius, along the axis), turned round it. Runs with the axis: outside looks out."""
        bm = bmesh.new(); n = seg; full = arc > 2*PI-1e-6; rows = []
        for r, h in prof:
            if r < 1e-6: rows.append([bm.verts.new((0, h, 0))]*(n+1)); continue
            ring = [bm.verts.new((r*math.sin(a0+arc*i/n), h, r*math.cos(a0+arc*i/n))) for i in range(n+(0 if full else 1))]
            rows.append(ring+[ring[0]] if full else ring)
        for a, b in zip(rows, rows[1:]):
            for i in range(n):
                q = []
                for v in (a[i], a[i+1], b[i+1], b[i]):
                    if v not in q: q.append(v)
                if len(q) > 2:
                    try: bm.faces.new(q)
                    except ValueError: pass
        M = {'y': Matrix(), 'z': Matrix.Rotation(PI/2, 4, 'X'), 'x': Matrix.Rotation(-PI/2, 4, 'Z')}[axis] if isinstance(axis, str) else V((0, 1, 0)).rotation_difference(V(axis)).to_matrix().to_4x4()
        return s.add(bm, slot, (m if m is not None else Matrix()) @ Matrix.Translation(at) @ M, smooth)
    def cyl(s, slot, a, b, r, r2=None, seg=16, bev=.004):
        a, b = V(a), V(b); d = b-a; L = d.length; r2 = r if r2 is None else r2; e = min(bev, L*.4, r*.4, r2*.4)
        return s.lathe(slot, [(0, 0), (r-e, 0), (r, e), (r2, L-e), (r2-e, L), (0, L)], a, d.normalized(), seg, smooth=50)
    def tube(s, slot, pts, r, seg=8, close=False):
        """A pipe or a rail along points, its corners rounded by the points given."""
        p = [V(q) for q in pts]; n = len(p); bm = bmesh.new(); rows = []; up = None
        for i in range(n):
            a = p[i-1] if i or close else p[i]; b = p[(i+1) % n] if i < n-1 or close else p[i]; t = (b-a).normalized()
            if up is None: up = t.orthogonal().normalized()
            else: up = (up-t*up.dot(t)).normalized()
            w = t.cross(up); rows.append([bm.verts.new(p[i]+(up*math.cos(2*PI*k/seg)+w*math.sin(2*PI*k/seg))*r) for k in range(seg)])
        R = rows+[rows[0]] if close else rows
        for a, b in zip(R, R[1:]):
            for k in range(seg): bm.faces.new((a[k], a[(k+1) % seg], b[(k+1) % seg], b[k]))
        if not close: bm.faces.new(rows[0][::-1]); bm.faces.new(rows[-1])
        return s.add(bm, slot, smooth=60)
    def torus(s, slot, c, R, r, axis='y', seg=32, ring=8, arc=2*PI, a0=0):
        prof = [(R+r*math.cos(-2*PI*k/ring), r*math.sin(2*PI*k/ring)*-1) for k in range(ring+1)][::-1]
        return s.lathe(slot, prof, c, axis, seg, arc, a0, smooth=70)
    def ball(s, slot, c, r, seg=20, rows=10, lo=-PI/2, hi=PI/2, axis='y', sc=1):
        return s.lathe(slot, [(max(0, r*math.cos(lo+(hi-lo)*i/rows)) if 0 < i < rows or abs(abs(lo if i == 0 else hi)-PI/2) > 1e-3 else 0, r*sc*math.sin(lo+(hi-lo)*i/rows)) for i in range(rows+1)], c, axis, seg, smooth=60)
    def plate(s, slot, poly, y0, y1, bev=.004, m=None):
        """A flat outline (x, z) given thickness."""
        bm = bmesh.new(); a = [bm.verts.new((x, y0, z)) for x, z in poly]; f = bm.faces.new(a); r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, y1-y0, 0), verts=[e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=1, affect='EDGES')
        return s.add(bm, slot, m)
    def prism(s, slot, side, x0, x1, bev=.006):
        """A side view (z, y) carried across from x0 to x1: consoles and desks."""
        bm = bmesh.new(); a = [bm.verts.new((x0, y, z)) for z, y in side]; f = bm.faces.new(a); r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(x1-x0, 0, 0), verts=[e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=2, profile=.5, affect='EDGES')
        return s.add(bm, slot)
    def bolts(s, slot, c, R, n, r=.007, h=.006, axis='y', a0=0):
        ax = {'x': V((1, 0, 0)), 'y': V((0, 1, 0)), 'z': V((0, 0, 1))}[axis] if isinstance(axis, str) else V(axis); u = ax.orthogonal().normalized(); w = ax.cross(u)
        for i in range(n): t = a0+2*PI*i/n; p = V(c)+(u*math.cos(t)+w*math.sin(t))*R; s.lathe(slot, [(r, 0), (r*.9, h), (0, h)], p, ax, 6, smooth=20)
        return s
def eul(r): return Matrix.Rotation(r[1], 4, 'Y') @ Matrix.Rotation(r[0], 4, 'X') @ Matrix.Rotation(r[2], 4, 'Z')
class Piece:
    """A fitting: its parts (the first stands still), and the faces drawn on it from the atlas."""
    def __init__(s, name): s.name = name; s.parts = {}; s.faces = []; s.size = None
    def part(s, n, at=(0, 0, 0)):
        if n not in s.parts: s.parts[n] = Part(n); s.parts[n].at = at
        return s.parts[n]
    def dial(s, pic, c, n, r, part='body', up=(0, 1, 0)): s.faces.append(dict(k=pic, c=list(c), n=list(n), u=list(up), r=r, p=part)); return s
    def pic(s, pic, c, n, w, h, part='body', up=(0, 1, 0)): s.faces.append(dict(k=pic, c=list(c), n=list(n), u=list(up), w=w, h=h, p=part)); return s
