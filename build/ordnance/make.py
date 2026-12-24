"""python build/ordnance/make.py <work dir> [group ...]        (Blender as a module: pip install bpy pillow)

Packs a group's skins into one picture, bakes the shading of every round in it with Cycles,
paints them, and writes client/js/render/ordnance<Group>.data.js."""
import sys, os, json, base64, math, zlib
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from skin import Canvas
PAD = 3

def groups():
    import shells, bombs, missiles
    ww2, jets = bombs.build(); ms = missiles.build()
    return dict(shell=(shells.build(), (2048, 2048)), ww2=(ww2, (2048, 2048)), us=(ms['us']+jets['us'], (2048, 2048)), fr=(ms['fr'], (2048, 1024)), ru=(ms['ru']+jets['ru'], (2048, 2048)))

def pack(ms, size):
    """Every island its place in the picture, as finely as they will all go."""
    W, H = size; items = [(m, i) for m in ms for i in m.isl.values()]
    def lay(K):
        R = []
        for m, i in items:
            k = K*m.fine*i.fine*(m.L/3)**-.45; R.append([m, i, k, max(3, round(i.w*k)), max(3, round(i.h*k))])
        R.sort(key=lambda r: (-r[4], -r[3])); sky = [(0, 0, W)]; out = []
        for r in R:
            w, h = r[3]+2*PAD, r[4]+2*PAD; best = None
            if w > W: return None
            for a in range(len(sky)):           # along the skyline, wherever it lies lowest
                x = sky[a][0]; y = 0; n = a; left = w
                if x+w > W: break
                while left > 0: y = max(y, sky[n][1]); left -= sky[n][2]-(0 if n > a else 0); n += 1
                if best is None or y < best[0]: best = (y, x, a)
            if best is None or best[0]+h > H: return None
            y, x, a = best; out.append((r, x+PAD, y+PAD)); new = []
            for sx, sy, sw in sky:
                if sx+sw <= x or sx >= x+w: new.append((sx, sy, sw)); continue
                if sx < x: new.append((sx, sy, x-sx))
                if sx+sw > x+w: new.append((x+w, sy, sx+sw-x-w))
            new.append((x, y+h, w)); new.sort(); sky = [new[0]]
            for s in new[1:]:
                if s[1] == sky[-1][1]: sky[-1] = (sky[-1][0], s[1], sky[-1][2]+s[2])
                else: sky.append(s)
        return out
    lo, hi = 20., 4000.
    for _ in range(22):
        k = (lo*hi)**.5
        if lay(k): lo = k
        else: hi = k
    out = lay(lo); print(f'  {lo:.0f} pixels a metre on a round 3 m long, {sum(r[3]*r[4] for r, *_ in out)/W/H*100:.0f}% full'); return {(r[0].id, r[1].name): (r[1], r[2], x, y, r[3], r[4]) for r, x, y in out}

def gather(m, part, q, at, size):
    """One part of a round at one cut: points, normals, places in the picture, faces."""
    P, N, U, F, one = [], [], [], [], []; b = 0
    for p, n, u, f, isl, first in m.parts[part][q]:
        i, k, x, y, w, h = at[(m.id, isl)]; uv = np.stack([(x+np.clip(u[:, 0]/i.w, 0, 1)*w)/size[0], (y+np.clip(u[:, 1]/i.h, 0, 1)*h)/size[1]], 1); P.append(p); N.append(n); U.append(uv); F.append(f+b); one.append(np.full(len(f), first)); b += len(p)
    return [np.concatenate(z) for z in (P, N, U, F, one)] if P else None

def bake(ms, at, size, res):
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True); P, U, F, G = [], [], [], []; b = 0; col = math.ceil(len(ms)**.5)
    for j, m in enumerate(ms):
        for part in m.parts:
            g = gather(m, part, 0, at, size)
            if g is None: continue
            p, n, u, f, one = g; hinge = getattr(m, 'hinge', None)
            if part.startswith('wing') and hinge is not None: p = p+A([0, 0, hinge])
            P.append(p+A([(j % col)*14., (j//col)*14., 0])); u = u.copy(); U.append(u); F.append(f+b); G.append(one); b += len(p)
    P, U, F, G = map(np.concatenate, (P, U, F, G)); me = bpy.data.meshes.new('all'); me.from_pydata(P.tolist(), [], F.tolist()); uv = me.uv_layers.new(name='uv'); L = U[F.ravel()].copy(); L[:, 1] = 1-L[:, 1]; L[~np.repeat(G, 3)] = [-3, -3]; uv.data.foreach_set('uv', L.astype(np.float32).ravel()); ob = bpy.data.objects.new('all', me); sc = bpy.context.scene; sc.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob; ob.select_set(True)
    im = bpy.data.images.new('ao', *res, float_buffer=True); mat = bpy.data.materials.new('m'); mat.use_nodes = True; t = mat.node_tree.nodes.new('ShaderNodeTexImage'); t.image = im; mat.node_tree.nodes.active = t; me.materials.append(mat)
    w = bpy.data.worlds.new('w'); sc.world = w; w.light_settings.distance = .22; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 48; sc.render.bake.margin = 5; bpy.ops.object.bake(type='AO'); px = np.empty(res[0]*res[1]*4, np.float32); im.pixels.foreach_get(px); return px.reshape(res[1], res[0], 4)[::-1, :, 0]

def main(work, want):
    os.makedirs(work, exist_ok=True); here = os.path.dirname(os.path.abspath(__file__))
    for name, (ms, size) in groups().items():
        if want and name not in want: continue
        print(name, len(ms), 'rounds'); at = pack(ms, size); res = (size[0]//2, size[1]//2); ao = bake(ms, at, size, res); W, H = size; aob = np.asarray(Image.fromarray(np.clip(ao, 0, 1)).resize(size, Image.BICUBIC)); C = np.zeros((H, W, 3))+.3; S = np.zeros((H, W, 3))+.5
        by = {m.id: m for m in ms}
        for (mid, isl), (i, k, x, y, w, h) in at.items():
            m = by[mid]; c = Canvas(i, w/i.w, zlib.crc32(f'{mid}{isl}'.encode()) % 99991); c.w, c.h = w, h
            if (c.col.shape[0], c.col.shape[1]) != (h, w): i2 = i; c = Canvas.__new__(Canvas); Canvas.__init__(c, i2, w/i.w, 1); c = resized(c, i2, w, h, zlib.crc32(f'{mid}{isl}'.encode()) % 99991)
            f = m.paint.get(isl)
            if f is None: raise SystemExit(f'{mid}: nothing says how {isl} is painted')
            f(c); wear, dirt = getattr(m, 'wear', {}).get(isl, (.4, .5)); a, s = c.done(wear, dirt, aob[y:y+h, x:x+w]); ys = np.arange(-PAD, h+PAD); ys = ys % h if i.kind == 'lathe' else np.clip(ys, 0, h-1); xs = np.clip(np.arange(-PAD, w+PAD), 0, w-1); g = np.ix_(np.arange(y-PAD, y+h+PAD), np.arange(x-PAD, x+w+PAD)); C[g] = a[np.ix_(ys, xs)]; S[g] = s[np.ix_(ys, xs)]
        Image.fromarray((C*255+.5).astype(np.uint8)).save(f'{work}/{name}-colour.jpg', quality=90, subsampling=0); Image.fromarray((S*255+.5).astype(np.uint8)).resize((W//2, H//2), Image.LANCZOS).save(f'{work}/{name}-surface.jpg', quality=88, subsampling=0)
        blob = bytearray(); table = {}
        for m in ms:
            T = table[m.id] = dict(len=m.L, parts={})
            if getattr(m, 'hinge', None) is not None: T['hinge'] = round(m.hinge, 4)
            if getattr(m, 'aft', None) is not None: T['aft'] = round(m.aft, 4)
            for part in m.parts:
                V, I, cuts, key = [], [], [], {}
                for q in range(CUTS):
                    g = gather(m, part, q, at, size); a0 = len(I)
                    if g is not None:
                        p, n, u, f, _ = g; ext = 0
                        rows = np.concatenate([np.round(p*1e5), np.round(n*127), np.round(u*65535)], 1).astype(np.int64)
                        for v in f.ravel():
                            r = tuple(rows[v]); k = key.get(r)
                            if k is None: k = key[r] = len(V); V.append(r)
                            I.append(k)
                    cuts.append([a0, len(I)-a0])
                V = A(V); assert len(V) < 65536, (m.id, part, len(V)); hi = max(float(np.abs(V[:, :3]).max())/1e5, 1e-3); o = len(blob); blob += np.round(V[:, :3]/1e5/hi*32767).astype('<i2').tobytes()
                if len(blob) % 4: blob += b'\0'*(4-len(blob) % 4)
                no = len(blob); blob += np.concatenate([V[:, 3:6], 0*V[:, :1]], 1).astype(np.int8).tobytes(); uo = len(blob); blob += V[:, 6:8].astype('<u2').tobytes(); io = len(blob); blob += A(I).astype('<u2').tobytes()
                if len(blob) % 4: blob += b'\0'*(4-len(blob) % 4)
                T['parts'][part] = [len(V), round(hi, 6), o, no, uo, io, cuts]
        j = lambda f: 'data:image/jpeg;base64,'+base64.b64encode(open(f, 'rb').read()).decode(); js = f'// Written by build/ordnance/make.py: made for the game in Blender (build/ordnance/README.md). Do not edit.\nexport const ROUNDS = {json.dumps(table, separators=(",", ":"))};\nexport const MESH = "x1:{base64.b64encode(bytes(blob)).decode()}";\nexport const COLOUR = "{j(f"{work}/{name}-colour.jpg")}";\nexport const SURFACE = "{j(f"{work}/{name}-surface.jpg")}";\n'
        out = os.path.join(here, '../../client/js/render', f'ordnance{name[0].upper()+name[1:]}.data.js'); open(out, 'w').write(js); print(f'  {len(blob)/1e6:.2f} MB of shapes, {len(js)/1e6:.2f} MB in all')

def resized(c, i, w, h, seed):
    """A canvas of exactly the pixels its island was given."""
    j = Canvas.__new__(Canvas); k = w/i.w
    class S: pass
    s = S(); s.__dict__.update(i.__dict__); real = i.h; j2 = Canvas(s, k, seed)
    if j2.col.shape[:2] == (h, w): return j2
    s.h = h/k; c = Canvas(s, k, seed); c.i = i
    if i.kind == 'lathe': c.T = (np.arange(c.h)+.5)[:, None]/c.h*360
    return c

if __name__ == '__main__': main(sys.argv[1], sys.argv[2:])
