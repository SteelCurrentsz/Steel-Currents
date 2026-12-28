"""Clothes: cut off the body's own outline, let out to the size they were worn, and dropped on him by Blender's cloth solver until they hang. The folds
are what the cloth did; none is drawn."""
import bpy, bmesh, math
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def pts(o):
    a = np.empty(len(o.data.vertices)*3, np.float32); o.data.vertices.foreach_get('co', a); return a.reshape(-1, 3).astype(float)
def setpts(o, P): o.data.vertices.foreach_set('co', np.asarray(P, np.float32).ravel()); o.data.update()
def norms(o):
    a = np.empty(len(o.data.vertices)*3, np.float32); o.data.vertex_normals.foreach_get('vector', a); return a.reshape(-1, 3).astype(float)
def apply(o):
    """The object as its modifiers leave it, made plain."""
    d = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(d), depsgraph=d)
    o.modifiers.clear(); old = o.data
    if o.data.shape_keys: o.shape_key_clear()
    o.data = me; bpy.data.meshes.remove(old); return o
def fine(o, n=1, simple=False):
    m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = n; m.subdivision_type = 'SIMPLE' if simple else 'CATMULL_CLARK'; m.boundary_smooth = 'ALL'; return apply(o)
def relax(o, n=5, k=.5, keep=None):
    """Smooth it, open edges only along themselves."""
    P = pts(o); E = np.empty(len(o.data.edges)*2, np.int32); o.data.edges.foreach_get('vertices', E); E = E.reshape(-1, 2)
    b = bmesh.new(); b.from_mesh(o.data); rim = np.array([v.is_boundary for v in b.verts]); re = np.array([e.is_boundary for e in b.edges]); b.free()
    use = np.where(rim[E[:, 0]] | rim[E[:, 1]], re, True); L = E[use]; r2 = rim
    for _ in range(n):
        S = np.zeros_like(P); C = np.zeros(len(P))
        for a, c in ((0, 1), (1, 0)):
            ok = ~r2[L[:, a]] | r2[L[:, c]]; np.add.at(S, L[ok, a], P[L[ok, c]]); np.add.at(C, L[ok, a], 1)
        ok = C > 0; Q = P.copy(); Q[ok] += (S[ok]/C[ok, None]-P[ok])*k; P = Q if keep is None else np.where(keep[:, None], P, Q)
        # rim neighbours of inner points
    setpts(o, P); return o

def hang(o, body, rest=None, pin=None, frames=45, quality=6, mass=.35, stiff=12, bend=.6, thick=.0035, gravity=1, sew=0, also=(), hold=1.0, selfc=True, friction=8, shrink=None, press=0):
    """Drop `o` on `body`. `rest`: the points of the cloth as cut (bigger than he is, so it folds); `pin`: how fast each point is held, 0 to 1."""
    for b in (body, *also):
        if 'col' not in b.modifiers: b.modifiers.new('col', 'COLLISION')
        b.collision.thickness_outer = thick; b.collision.cloth_friction = friction; b.collision.damping = .5
    if rest is not None:
        o.shape_key_add(name='Basis'); k = o.shape_key_add(name='rest', from_mix=False); k.data.foreach_set('co', np.asarray(rest, np.float32).ravel()); k.value = 0
    m = o.modifiers.new('cloth', 'CLOTH'); s = m.settings; s.quality = quality; s.mass = mass; s.air_damping = 2.5
    s.tension_stiffness = s.compression_stiffness = stiff; s.shear_stiffness = stiff*.35; s.bending_stiffness = bend; s.tension_damping = s.compression_damping = 8; s.shear_damping = 6; s.bending_damping = .6
    s.effector_weights.gravity = gravity
    if rest is not None: s.rest_shape_key = o.data.shape_keys.key_blocks['rest']
    if press: s.use_pressure = True; s.uniform_pressure_force = press
    if pin is not None:
        g = o.vertex_groups.new(name='pin')
        for i, w in enumerate(pin):
            if w > .004: g.add([i], float(min(1, w)), 'REPLACE')
        s.vertex_group_mass = 'pin'; s.pin_stiffness = hold
    c = m.collision_settings; c.use_collision = True; c.distance_min = thick; c.collision_quality = 3; c.use_self_collision = selfc; c.self_distance_min = thick*.8; c.self_friction = 5
    sc = bpy.context.scene; sc.frame_start = 1; sc.frame_end = frames; m.point_cache.frame_start = 1; m.point_cache.frame_end = frames
    for f in range(1, frames+1): sc.frame_set(f)
    apply(o); o.vertex_groups.clear(); sc.frame_set(1)
    return o

class Skin:
    """Asks a surface where it is: nearest point, and along a line."""
    def __init__(s, o):
        d = bpy.context.evaluated_depsgraph_get(); s.t = BVHTree.FromObject(o, d)
    def near(s, p): return s.t.find_nearest(Vector(p))
    def cast(s, p, d, far=1.): return s.t.ray_cast(Vector(p), Vector(d).normalized(), far)
def clear(o, body, gap=.003):
    """No point of the cloth inside him."""
    S = Skin(body); P = pts(o)
    for i, p in enumerate(P):
        q, n, _, d = S.near(p)
        if q is not None:
            h = (Vector(p)-q).dot(n)
            if h < gap and d < .05: P[i] = q+n*gap
    setpts(o, P); return o
def step(x, a, b):
    t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def join(name, objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join(); objs[0].name = name; return objs[0]
