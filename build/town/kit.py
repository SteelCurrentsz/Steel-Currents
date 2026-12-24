"""What every surface of the town is made with: a scene looked at square on, one
bay of wall 3.2 m across and a storey 3.2 m high, modelled in full (each brick,
sash bar and slate is a solid of its own) and photographed four ways:

    albedo   its own colours, no light on it, darkened in its corners (AO)
    normal   the way each point faces (r right, g up) and how deep it lies (b)
    mask     r takes the building's paint, g glass, b roughness

Everything repeats every P metres across and up, so bays tile and storeys stack.
World: x across, z up, the wall's face at y = 0, out of the wall is -y.
"""
import math, os, random
import bpy, bmesh
import numpy as np

P = 3.2
DEEP = (-0.12, 0.42)          # y at depth 0 and at depth 1


def lin(h):
    if isinstance(h, str):
        h = h.lstrip('#')
        c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    else:
        c = list(h)
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]


class Tile:
    def __init__(self, name, seed=1):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.name = name
        self.rng = random.Random(seed)
        self.seed = seed
        self.mats = {}
        self.rects = []
        self.sc = bpy.context.scene

    # ---- materials
    def mat(self, name, colour, rough=0.9, tint=1.0, glass=0.0, var=0.18, grime=0.35, bump=0.25, scale=1.0, streak=0.0, own=False):
        if name in self.mats:
            return self.mats[name]
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        nt = m.node_tree
        N, L = nt.nodes, nt.links
        N.clear()
        out = N.new('ShaderNodeOutputMaterial')
        geo = N.new('ShaderNodeNewGeometry')
        sep = N.new('ShaderNodeSeparateXYZ')
        L.new(geo.outputs['Position'], sep.inputs[0])

        def math_(op, a, b=None, c=None):
            n = N.new('ShaderNodeMath')
            n.operation = op
            for i, v in enumerate((a, b, c)):
                if v is None:
                    continue
                if isinstance(v, (int, float)):
                    n.inputs[i].default_value = v
                else:
                    L.new(v, n.inputs[i])
            return n.outputs[0]

        # Round a torus, so that it meets itself at every edge of the tile.
        def torus(r, rz=None):
            k = 2 * math.pi / P
            ax, az = math_('MULTIPLY', sep.outputs[0], k), math_('MULTIPLY', sep.outputs[2], k)
            R = P / (2 * math.pi)
            v = N.new('ShaderNodeCombineXYZ')
            L.new(math_('MULTIPLY', math_('COSINE', ax), R * r), v.inputs[0])
            L.new(math_('MULTIPLY', math_('SINE', ax), R * r), v.inputs[1])
            rz = r if rz is None else rz
            a = math_('MULTIPLY', math_('COSINE', az), R * rz)
            L.new(math_('ADD', a, math_('MULTIPLY', sep.outputs[1], r)), v.inputs[2])
            return v.outputs[0], math_('MULTIPLY', math_('SINE', az), R * rz)

        def noise(sc, detail=5, rough_=0.6, rz=None, off=0.0):
            v, w = torus(sc, rz)
            n = N.new('ShaderNodeTexNoise')
            n.noise_dimensions = '4D'
            n.inputs['Scale'].default_value = 1
            n.inputs['Detail'].default_value = detail
            n.inputs['Roughness'].default_value = rough_
            add = N.new('ShaderNodeVectorMath')
            add.inputs[1].default_value = (self.seed * 3.7 + off, off * 2, 0)
            L.new(v, add.inputs[0])
            L.new(add.outputs[0], n.inputs['Vector'])
            L.new(w, n.inputs['W'])
            return n.outputs['Fac'] if 'Fac' in n.outputs else n.outputs[0]

        def ramp(f, a, b):
            r = N.new('ShaderNodeMapRange')
            r.inputs[1].default_value, r.inputs[2].default_value = a, b
            r.clamp = True
            L.new(f, r.inputs[0])
            return r.outputs[0]

        def mix(f, a, b, how='MIX'):
            x = N.new('ShaderNodeMix')
            x.data_type = 'RGBA'
            x.blend_type = how
            for sock, v in ((x.inputs[0], f), (x.inputs[6], a), (x.inputs[7], b)):
                if isinstance(v, (int, float)):
                    sock.default_value = v
                elif isinstance(v, (tuple, list)):
                    sock.default_value = (*v[:3], 1)
                else:
                    L.new(v, sock)
            return x.outputs[2]

        # Each solid its own shade, then patches, fine grain and the dirt of years.
        col = N.new('ShaderNodeVertexColor')
        col.layer_name = 'Col'
        c = mix(1.0, lin(colour), col.outputs[0], 'MULTIPLY')
        big = noise(1.7 * scale)
        fine = noise(22 * scale, 4, 0.65, off=3)
        c = mix(1.0, c, mix(big, (1 - var,) * 3, (1 + var * 0.6,) * 3), 'MULTIPLY')
        c = mix(1.0, c, mix(fine, (1 - var,) * 3, (1 + var,) * 3), 'MULTIPLY')
        if grime:
            g = ramp(noise(3.1 * scale, 6, 0.7, off=7), 0.48, 0.78)
            c = mix(math_('MULTIPLY', g, grime), c, mix(1.0, c, lin('#6f675a'), 'MULTIPLY'))
        if streak:
            s = ramp(noise(9, 4, 0.6, rz=0.35, off=11), 0.5, 0.75)
            c = mix(math_('MULTIPLY', s, streak), c, mix(1.0, c, lin('#5d564b'), 'MULTIPLY'))
        em = {}

        def emit(k, sock):
            e = N.new('ShaderNodeEmission')
            if isinstance(sock, tuple):
                e.inputs[0].default_value = (*sock, 1)
            else:
                L.new(sock, e.inputs[0])
            em[k] = e.outputs[0]
        emit('albedo', c)
        b = N.new('ShaderNodeBump')
        b.inputs['Strength'].default_value = min(1, bump)
        b.inputs['Distance'].default_value = 0.012
        L.new(math_('ADD', noise(26 * scale, 5, 0.7, off=5), math_('MULTIPLY', big, 0.8)), b.inputs['Height'])
        ns = N.new('ShaderNodeSeparateXYZ')
        L.new(b.outputs[0] if bump else geo.outputs['Normal'], ns.inputs[0])
        nc = N.new('ShaderNodeCombineXYZ')
        half = lambda s: math_('ADD', math_('MULTIPLY', s, 0.5), 0.5)
        L.new(half(ns.outputs[0]), nc.inputs[0])
        L.new(half(ns.outputs[2]), nc.inputs[1])
        d = ramp(sep.outputs[1], *DEEP)
        L.new(d, nc.inputs[2])
        emit('normal', nc.outputs[0])
        emit('mask', (float(tint), float(glass), float(rough)))
        ao = N.new('ShaderNodeAmbientOcclusion')
        ao.samples = 8
        ao.inputs['Distance'].default_value = 0.4
        emit('ao', ao.outputs[0])
        m['_'] = 1
        self.mats[name] = m
        self._em = getattr(self, '_em', {})
        self._em[name] = (nt, out, em)
        return m

    # ---- solids
    def mesh(self, verts, faces, mat, cols=None, smooth=False, wrap=True):
        """Laid at every place the tile shows it: once, and again a tile away to each side."""
        me = bpy.data.meshes.new('m')
        me.from_pydata([tuple(v) for v in verts], [], [tuple(f) for f in faces])
        a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
        c = np.ones((len(verts), 4), np.float32)
        if cols is not None:
            c[:, :3] = cols
        a.data.foreach_set('color', c.ravel())
        me.materials.append(mat)
        if smooth:
            for p in me.polygons:
                p.use_smooth = True
        v = np.asarray(verts)
        for i in (-1, 0, 1):
            for k in (-1, 0, 1):
                lo, hi = v.min(0) + (i * P, 0, k * P), v.max(0) + (i * P, 0, k * P)
                if (i or k) and (not wrap or hi[0] < -0.4 or lo[0] > P + 0.4 or hi[2] < -0.4 or lo[2] > P + 0.4):
                    continue
                o = bpy.data.objects.new('o', me)
                o.location = (i * P, 0, k * P)
                self.sc.collection.objects.link(o)

    def box(self, x0, x1, z0, z1, y0, y1, mat, bevel=0.012, shade=1.0, tilt=0.0):
        """y0 the face of it (toward us), y1 its back."""
        v, f = beveled(x1 - x0, y1 - y0, z1 - z0, bevel)
        # Two flush with each other would be black where they cross (AO).
        self._n = getattr(self, '_n', 0) + 1
        y0 -= (self._n % 7) * 0.0006
        v = v + np.array([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
        if tilt:
            c, s = math.cos(tilt), math.sin(tilt)
            q = v - v.mean(0)
            v = np.stack([q[:, 0] * c - q[:, 2] * s, q[:, 1], q[:, 0] * s + q[:, 2] * c], 1) + v.mean(0)
        self.mesh(v, f, mat, np.full((len(v), 3), shade))

    def boxes(self, L, mat, bevel=0.006):
        """Many at once: [(x0, x1, z0, z1, y0, y1, shade[, tilt])]."""
        V, F, C, n = [], [], [], 0
        for b in L:
            x0, x1, z0, z1, y0, y1, s = b[:7]
            v, f = beveled(x1 - x0, y1 - y0, z1 - z0, min(bevel, (x1 - x0) * 0.3, (z1 - z0) * 0.3))
            if len(b) > 7:
                rx, ry, rz = b[7]
                v = v @ rot(rx, ry, rz).T
            v = v + np.array([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
            V.append(v)
            F += [tuple(i + n for i in q) for q in f]
            C.append(np.tile(np.atleast_1d(s) * np.ones(3), (len(v), 1)))
            n += len(v)
        if V:
            self.mesh(np.concatenate(V), F, mat, np.concatenate(C))

    def plane(self, y, mat, x0=-0.5, x1=P + 0.5, z0=-0.5, z1=P + 0.5):
        self.mesh([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [(0, 1, 2, 3)], mat, wrap=False)

    def slab(self, holes, y, mat, back=0.5):
        """A wall's face with openings in it: strips round them, and their reveals."""
        xs = sorted({-0.5, P + 0.5, *[h[0] for h in holes], *[h[1] for h in holes]})
        zs = sorted({-0.5, P + 0.5, *[h[2] for h in holes], *[h[3] for h in holes]})
        V, F = [], []

        def q(*p):
            n = len(V)
            V.extend(p)
            F.append((n, n + 1, n + 2, n + 3))
        for i in range(len(xs) - 1):
            for j in range(len(zs) - 1):
                cx, cz = (xs[i] + xs[i + 1]) / 2, (zs[j] + zs[j + 1]) / 2
                if any(h[0] < cx < h[1] and h[2] < cz < h[3] for h in holes):
                    continue
                q((xs[i], y, zs[j]), (xs[i + 1], y, zs[j]), (xs[i + 1], y, zs[j + 1]), (xs[i], y, zs[j + 1]))
        for x0, x1, z0, z1 in [h[:4] for h in holes]:
            q((x0, y, z0), (x0, y, z1), (x0, back, z1), (x0, back, z0))
            q((x1, y, z1), (x1, y, z0), (x1, back, z0), (x1, back, z1))
            q((x0, y, z0), (x0, back, z0), (x1, back, z0), (x1, y, z0))
            q((x0, y, z1), (x1, y, z1), (x1, back, z1), (x0, back, z1))
        self.mesh(V, F, mat, wrap=False)

    def brickwork(self, holes, mat, joint, course=0.0762, length=0.2286, gap=0.011, proud=0.0, y=0.0, bond='flemish', var=0.16, hue=0.07, back=0.12, missing=0.0):
        rows = round(P / course)
        h = P / rows
        R = self.rng
        L = []
        self.slab(holes, y + 0.009, joint)
        for r in range(rows):
            x, k = (0.0 if r % 2 == 0 else (length * 0.75 if bond == 'flemish' else length / 2)), 0
            seq = [length, length / 2] if bond == 'flemish' else [length]
            per = sum(seq)
            n = round(P / per)
            kx = P / (n * per)
            end = x + P
            while x < end - 1e-6:
                w = seq[k % len(seq)] * kx
                x0, x1, z0, z1 = x + gap / 2, x + w - gap / 2, r * h + gap / 2, (r + 1) * h - gap / 2
                x += w
                k += 1
                shade = 1 + R.gauss(0, var)
                if R.random() < 0.06:
                    shade *= 0.62
                c = np.clip(np.array([shade * (1 + R.gauss(0, hue)), shade, shade * (1 - R.gauss(0, hue))]), 0.25, 1.5)
                if R.random() < missing:
                    continue
                for off in (0, -P):
                    a0, a1 = x0 + off, x1 + off
                    if a1 < 0 or a0 > P:
                        continue
                    cut = [(a0, a1)]
                    for hx0, hx1, hz0, hz1 in [q[:4] for q in holes]:
                        if z1 <= hz0 + 0.02 or z0 >= hz1 - 0.02:
                            continue
                        nxt = []
                        for s0, s1 in cut:
                            if s1 <= hx0 or s0 >= hx1:
                                nxt.append((s0, s1))
                                continue
                            if s0 < hx0 - 0.02:
                                nxt.append((s0, hx0))
                            if s1 > hx1 + 0.02:
                                nxt.append((hx1, s1))
                        cut = nxt
                    for s0, s1 in cut:
                        j = R.uniform(-0.003, 0.003)
                        L.append((s0, s1, z0, z1, y - 0.0 + j, y + back, c, (R.gauss(0, 0.006), 0, R.gauss(0, 0.012))))
        # Those over the tile's edge are drawn from both sides already.
        self._raw(L, mat)

    def _raw(self, L, mat):
        keep = self.mesh
        self.mesh = lambda v, f, m, c=None, smooth=False, wrap=True: keep(v, f, m, c, smooth, False)
        self.boxes(L, mat, 0.005)
        self.mesh = keep

    def opening(self, x0, x1, z0, z1, d=0.0):
        """Where a window or a door is, for the game: it burns out there, and is seen through."""
        self.rects.append([round(v / P, 4) for v in (x0, x1, z0, z1)])
        return (x0, x1, z0, z1)

    # ---- photographing it
    def shoot(self, out, size=512):
        sc = self.sc
        cam = bpy.data.cameras.new('c')
        cam.type = 'ORTHO'
        cam.ortho_scale = P
        o = bpy.data.objects.new('c', cam)
        o.location = (P / 2, -6, P / 2)
        o.rotation_euler = (math.pi / 2, 0, 0)
        sc.collection.objects.link(o)
        sc.camera = o
        r = sc.render
        r.engine = 'CYCLES'
        r.resolution_x = r.resolution_y = size
        r.resolution_percentage = 100
        r.film_transparent = True
        sc.cycles.max_bounces = 0
        sc.cycles.use_denoising = False
        sc.cycles.pixel_filter_type = 'BLACKMAN_HARRIS'
        sc.cycles.filter_width = 1.2
        r.use_persistent_data = True
        r.image_settings.file_format = 'PNG'
        r.image_settings.color_mode = 'RGBA'
        for p in ('albedo', 'normal', 'mask', 'ao'):
            for nt, node, em in self._em.values():
                nt.links.new(em[p], node.inputs['Surface'])
            sc.view_settings.view_transform = 'Standard' if p == 'albedo' else 'Raw'
            sc.cycles.samples = 40 if p == 'ao' else 24
            r.filepath = os.path.join(out, f'{self.name}.{p}.png')
            bpy.ops.render.render(write_still=True)


def rot(rx, ry, rz):
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    # rx leans it back, ry turns it in the wall's own plane, rz swings an end out.
    X = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Y = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Z = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Z @ X @ Y


_BEV = {}


def beveled(w, d, h, b):
    """A box with its edges taken off, about the origin."""
    b = min(b, w * 0.45, d * 0.45, h * 0.45)
    if not _BEV:
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=2)
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=0.2, segments=1, affect='EDGES', profile=0.5)
        bm.verts.index_update()
        _BEV['v'] = np.array([v.co[:] for v in bm.verts])
        _BEV['f'] = [tuple(v.index for v in f.verts) for f in bm.faces]
        bm.free()
    v = _BEV['v']
    s = np.sign(v)
    inn = np.abs(v) < 0.95
    half = np.array([w, d, h]) / 2
    return s * (half - np.where(inn, b, 0)), _BEV['f']
