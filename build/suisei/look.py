"""python look.py <out dir> [names]: a quick grey look, faces turned the wrong way in magenta."""
from model import *
OUT = sys.argv[1]; want = sys.argv[2].split(',') if len(sys.argv) > 2 else None; s = fresh()
H, W = build(os.environ.get('LOD') == '1'); M = mirror(H); print('tris', 2*len(H.P)+len(W.P), time.time()-t0)
from collections import Counter; c = Counter(H.S)+Counter(M.S)+Counter(W.S); print(dict(c))
col = {0: (.33, .35, .32), 2: (.05, .09, .14), 3: (.2, .1, .06), 4: (.15, .08, .05), 6: (.03, .03, .03), 7: (.12, .12, .13), 12: (.2, .2, .2), 20: (.3, .35, .15), 21: (.6, .6, .6), 22: (.02, .02, .02), 24: (.1, .08, .06)}
for S, nm in ((H, 'h'), (M, 'm'), (W, 'w')):
    for t in np.unique(S.G):
        k = S.G == t
        if os.environ.get('HIDE'): k &= ~np.isin(S.S.astype(str), os.environ['HIDE'].split(','))
        if not k.any(): continue
        o = mesh(f'{nm}{t}', S.P[k], S.N[k]); m = bpy.data.materials.new('m'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n['Principled BSDF']; b.inputs['Roughness'].default_value = .12 if t == 2 else .45
        x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = (*col[t], 1); x.inputs[7].default_value = (1, 0, 1, 1); g = n.new('ShaderNodeNewGeometry'); l.new(g.outputs['Backfacing'], x.inputs[0]); l.new(x.outputs[2], b.inputs['Base Color']); o.data.materials.append(m)
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .65, .75, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8
li = bpy.data.lights.new('s', 'SUN'); li.energy = 3; lo = bpy.data.objects.new('s', li); s.collection.objects.link(lo); lo.rotation_euler = (.7, .3, .6)
V = {'side': ((14, .2, -.8), (0, .1, -.8), 11.0), 'top': ((0, 14, -.8), (0, 0, -.8), 12.2), 'front': ((0, .1, 14), (0, .1, 0), 12), 'nose': ((3.2, .5, 5.4), (0, -.1, 2.6), 0), 'noseL': ((-3.4, -.6, 5.2), (0, -.2, 2.6), 0), 'hood': ((2.6, 2.1, 1.9), (0, .7, -.2), 0), 'gunner': ((1.7, 2.0, -3.6), (0, .5, -1.5), 0), 'under': ((3.0, -3.0, 3.6), (.6, -.6, .6), 0), 'tail': ((3.0, 1.4, -7.6), (0, .3, -4.6), 0), 'q': ((6.5, 2.6, 7.5), (0, -.2, -.4), 0), 'qa': ((-7, 3.2, -8.5), (0, 0, -.8), 0), 'leg': ((4.8, -.9, 3.6), (2.3, -1.1, 1.4), 0), 'root': ((3.0, 1.7, -2.6), (.5, -.2, .2), 0)}
from mathutils import Vector
for k in want or V:
    e, a, orth = V[k]; cam = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', cam); s.collection.objects.link(o); e, a = (Vector(B(np.array(v, float)).tolist()) for v in (e, a)); o.location = e; q = (a-e).to_track_quat('-Z', 'Y'); o.rotation_euler = q.to_euler(); cam.lens = 38
    if k == 'top': o.rotation_euler = (0, 0, 0)
    if orth: cam.type = 'ORTHO'; cam.ortho_scale = orth
    s.camera = o; s.render.resolution_x, s.render.resolution_y = (1300, 1300) if k == 'top' else (1300, 800); s.cycles.samples = 10; s.cycles.use_denoising = True; s.render.image_settings.file_format = 'JPEG'; s.render.filepath = f'{OUT}/k_{k}.jpg'; s.view_settings.view_transform = 'Standard'; bpy.ops.render.render(write_still=True)
print('TIME', time.time()-t0)
