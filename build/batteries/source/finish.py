"""Paint, bake, export and photograph a gun built with kit.py."""
import bpy, math, os, sys, json
from mathutils import Vector, Matrix
import kit
from kit import G2B
OUT = os.environ.get('OUT', '/tmp/claude-0/s/960988937795/scratchpad/out'); os.makedirs(OUT, exist_ok=True)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    s.cycles.use_denoising = True
    s.render.threads_mode = 'AUTO'
    return s
def srgb(h):
    c = [((h >> k) & 255)/255 for k in (16, 8, 0)]
    return [(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4) for x in c]+[1]

def material(name, col, rough=.55, metal=0., wear=.5, dirt=.5, rust=.25, var=.12, bare=0x7d7f80, col2=None, camo=None, scale=1., grime=0x2b261f, streak=.35, bevel=.016):
    """Worn paint: chipped to bare steel on its edges, grime where nothing wipes it, rust run down from it."""
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; N.clear()
    def nd(t, **k):
        n = N.new(t)
        for a, b in k.items(): setattr(n, a, b)
        return n
    def mix(f, a, b, mode='MIX'):
        n = nd('ShaderNodeMix', data_type='RGBA', blend_type=mode)
        for i, v in ((0, f), (6, a), (7, b)):
            if hasattr(v, 'is_output'): L.new(v, n.inputs[i])
            else: n.inputs[i].default_value = v
        return n.outputs[2]
    def math_(op, a, b=0., clamp=True):
        n = nd('ShaderNodeMath', operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b)):
            if hasattr(v, 'is_output'): L.new(v, n.inputs[i])
            else: n.inputs[i].default_value = v
        return n.outputs[0]
    def ramp(f, a, b):
        n = nd('ShaderNodeMapRange', clamp=True, interpolation_type='SMOOTHSTEP'); L.new(f, n.inputs[0]); n.inputs[1].default_value = a; n.inputs[2].default_value = b; return n.outputs[0]
    geo = nd('ShaderNodeNewGeometry'); pos = geo.outputs['Position']
    def noise(sc, det=5, stretch=None, rg=.6):
        n = nd('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc*scale; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = rg
        if stretch:
            mp = nd('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; L.new(pos, mp.inputs[0]); L.new(mp.outputs[0], n.inputs['Vector'])
        else: L.new(pos, n.inputs['Vector'])
        return n.outputs[0]
    c = srgb(col); base = mix(ramp(noise(.9, 3), .35, .65), [x*(1-var) for x in c[:3]]+[1], [min(1, x*(1+var)) for x in c[:3]]+[1])
    if camo:
        for i, (h, lo, *how) in enumerate(camo):          # how: scale, stretch, softness (sprayed edges)
            sc_, st_, so_ = how if how else (.55+.13*i, (1+i*.07, 1.3, 1.1), .035)
            base = mix(ramp(noise(sc_, 1 if so_ < .1 else 3, st_), lo, lo+so_), base, srgb(h))
    base = mix(math_('MULTIPLY', ramp(noise(11, 6), .45, .75), .35), base, [x*.72 for x in c[:3]]+[1])
    # edges, by how far the rounded normal leaves the true one
    bv = nd('ShaderNodeBevel', samples=6); bv.inputs[0].default_value = bevel
    dt = nd('ShaderNodeVectorMath', operation='DOT_PRODUCT'); L.new(bv.outputs[0], dt.inputs[0]); L.new(geo.outputs['Normal'], dt.inputs[1])
    edge = ramp(math_('SUBTRACT', 1., dt.outputs['Value']), .008, .085)
    chip = math_('MULTIPLY', edge, ramp(noise(16, 7), .62-.24*wear, .74-.2*wear)); chip = math_('MULTIPLY', chip, min(1, wear*1.5))
    ao = nd('ShaderNodeAmbientOcclusion', samples=6, inside=False); ao.inputs['Distance'].default_value = .35
    occ = math_('SUBTRACT', 1., ao.outputs['AO'])
    grim = math_('MULTIPLY', ramp(math_('MULTIPLY', occ, math_('ADD', noise(5, 6), .45)), .18, .75), dirt)
    up = nd('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], up.inputs[0])
    run = math_('MULTIPLY', ramp(noise(7, 5, (1, 1, .09)), .56, .78), math_('MULTIPLY', math_('SUBTRACT', 1., math_('ABSOLUTE', up.outputs[2])), streak))
    rs = math_('MULTIPLY', ramp(math_('ADD', noise(3.1, 8), math_('MULTIPLY', occ, .22)), .60, .80), rust)
    dust = math_('MULTIPLY', ramp(up.outputs[2], .4, 1.), math_('MULTIPLY', ramp(noise(2.3, 6), .35, .75), .3*dirt))
    k = mix(rs, base, srgb(0x5d3620)); k = mix(math_('MULTIPLY', run, .6), k, srgb(grime)); k = mix(grim, k, srgb(grime)); k = mix(dust, k, srgb(0x857a66)); k = mix(math_('MULTIPLY', edge, .30*wear), k, [min(1, x*1.9+.03) for x in c[:3]]+[1]); k = mix(chip, k, srgb(bare))
    r = math_('ADD', rough, math_('MULTIPLY', math_('SUBTRACT', noise(8, 6), .5, False), .28, False)); r = math_('ADD', r, math_('MULTIPLY', math_('ADD', grim, rs), .25))
    r = math_('SUBTRACT', r, math_('MULTIPLY', chip, .18)); mt = math_('ADD', metal, math_('MULTIPLY', chip, .85))
    # ambient shade baked lightly, for a game with none of its own
    sh = math_('ADD', math_('MULTIPLY', ao.outputs['AO'], .45), .55); shc = nd('ShaderNodeCombineColor'); [L.new(sh, shc.inputs[i]) for i in range(3)]
    k = mix(1., k, shc.outputs[0], 'MULTIPLY')
    orm = nd('ShaderNodeCombineColor'); orm.inputs[0].default_value = 1; L.new(r, orm.inputs[1]); L.new(mt, orm.inputs[2])
    e = nd('ShaderNodeEmission', name='BAKE'); o = nd('ShaderNodeOutputMaterial'); L.new(e.outputs[0], o.inputs[0])
    m['_'] = 1; ref[name] = (m, k, orm.outputs[0], e); return m
ref = {}

def bake(obs, size=2048, samples=12, margin=6, tag='', alone=()):
    s = bpy.context.scene; s.cycles.samples = samples; s.cycles.use_denoising = False
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs.values(): o.select_set(True)
    bpy.context.view_layer.objects.active = list(obs.values())[0]
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.0, area_weight=0., correct_aspect=True, scale_to_bounds=False)
    bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale()
    bpy.ops.uv.pack_islands(rotate=True, margin_method='FRACTION', margin=4/size, shape_method='AABB')
    bpy.ops.object.mode_set(mode='OBJECT')
    out = {}
    for ch, i in (('col', 1), ('orm', 2)):
        im = bpy.data.images.new(ch, size, size, alpha=False); im.colorspace_settings.name = 'sRGB' if ch == 'col' else 'Non-Color'
        for nm, r in ref.items():
            m, e = r[0], r[3]; t = m.node_tree
            t.links.new(r[i], e.inputs[0]); n = t.nodes.get('IMG') or t.nodes.new('ShaderNodeTexImage'); n.name = 'IMG'; n.image = im; t.nodes.active = n
        bpy.ops.object.bake(type='EMIT', margin=margin, use_clear=(True))
        # what stays put while the gun trains is shaded by itself alone, or the shadow of the wheels stays behind on the rail
        if alone:
            aos = [n for r in ref.values() for n in r[0].node_tree.nodes if n.type == 'AMBIENT_OCCLUSION']
            for n in aos: n.only_local = True
            for k_, o in obs.items(): o.select_set(k_ in alone)
            bpy.context.view_layer.objects.active = obs[alone[0]]; bpy.ops.object.bake(type='EMIT', margin=margin, use_clear=False)
            for n in aos: n.only_local = False
            for o in obs.values(): o.select_set(True)
        p = f'{OUT}/{tag}_{ch}.png'; im.filepath_raw = p; im.file_format = 'PNG'; im.save(); out[ch] = im
    from mend import mend; mend(list(obs.values()), out['col'], out['orm'])
    m = bpy.data.materials.new(tag); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    c = t.nodes.new('ShaderNodeTexImage'); c.image = out['col']; o = t.nodes.new('ShaderNodeTexImage'); o.image = out['orm']; sp = t.nodes.new('ShaderNodeSeparateColor')
    t.links.new(c.outputs[0], b.inputs['Base Color']); t.links.new(o.outputs[0], sp.inputs[0]); t.links.new(sp.outputs[1], b.inputs['Roughness']); t.links.new(sp.outputs[2], b.inputs['Metallic'])
    for ob in obs.values():
        ob.data.materials.clear(); ob.data.materials.append(m); ob.data.polygons.foreach_set('material_index', [0]*len(ob.data.polygons))
    return m
def export(obs, tag):
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs.values(): o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'{OUT}/{tag}.glb', use_selection=True, export_apply=True, export_image_format='JPEG', export_jpeg_quality=88, export_yup=True)

def clay(obs):
    """Quick grey look for checking shape before any baking."""
    m = bpy.data.materials.new('clay'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .5; N = m.node_tree.nodes; x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = (.30, .31, .32, 1); x.inputs[7].default_value = (1, 0, 1, 1); g = N.new('ShaderNodeNewGeometry'); m.node_tree.links.new(g.outputs['Backfacing'], x.inputs[0]); m.node_tree.links.new(x.outputs[2], b.inputs['Base Color'])
    for ob in obs.values():
        ob.data.materials.clear(); ob.data.materials.append(m); ob.data.polygons.foreach_set('material_index', [0]*len(ob.data.polygons))
def stage(ground=0x7a7264, sun=(42, 35), strength=3.6, sky=.62, kind='earth'):
    s = bpy.context.scene
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links; bg = N['Background']
    tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sp.inputs[0]); cr = N.new('ShaderNodeValToRGB'); L.new(sp.outputs[2], cr.inputs[0])
    e = cr.color_ramp.elements; e[0].position = .0; e[0].color = (.40, .40, .38, 1); e[1].position = .8; e[1].color = (.16, .25, .40, 1); k = e.new(.03); k.color = (.72, .75, .77, 1); k = e.new(.25); k.color = (.45, .56, .68, 1)
    L.new(cr.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = sky*2
    li = bpy.data.lights.new('sun', 'SUN'); li.energy = strength; li.angle = math.radians(1.0); li.color = (1, .94, .85); lo = bpy.data.objects.new('sun', li); s.collection.objects.link(lo)
    lo['el'] = sun[0]; lo['az'] = sun[1]
    me = bpy.data.meshes.new('g'); R = 600; me.from_pydata([(-R, -R, 0), (R, -R, 0), (R, R, 0), (-R, R, 0)], [], [(0, 1, 2, 3)]); g = bpy.data.objects.new('ground', me); s.collection.objects.link(g)
    m = bpy.data.materials.new('gm'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .95; b.inputs['Specular IOR Level'].default_value = .2
    ge = N.new('ShaderNodeNewGeometry')
    def noise(sc, d, dist=0):
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = d; n.inputs['Roughness'].default_value = .68; n.inputs['Distortion'].default_value = dist; L.new(ge.outputs['Position'], n.inputs['Vector']); return n.outputs[0]
    def mr(f, a, b_, c=0., d=1.):
        n = N.new('ShaderNodeMapRange'); L.new(f, n.inputs[0]); [setattr(n.inputs[i+1], 'default_value', v) for i, v in enumerate((a, b_, c, d))]; return n.outputs[0]
    def mx(f, a, b_, mode='MIX'):
        n = N.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = mode
        for i, v in ((0, f), (6, a), (7, b_)):
            if hasattr(v, 'is_output'): L.new(v, n.inputs[i])
            else: n.inputs[i].default_value = v
        return n.outputs[2]
    c = srgb(ground); f = lambda k: [x*k for x in c[:3]]+[1]
    q = mx(mr(noise(.35, 8, .4), .35, .68), f(.74), f(1.12)); q = mx(mr(noise(5, 10), .3, .72), q, mx(1., q, (.62, .60, .58, 1), 'MULTIPLY'))
    vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 24 if kind == 'earth' else 60; L.new(ge.outputs['Position'], vo.inputs['Vector'])
    q = mx(mr(vo.outputs['Distance'], .10, .22, .5, 0) if kind == 'earth' else 0., q, f(1.6)); L.new(q, b.inputs['Base Color'])
    hgt = N.new('ShaderNodeMath'); hgt.operation = 'ADD'; L.new(noise(14, 12), hgt.inputs[0]); L.new(mr(vo.outputs['Distance'], .05, .3, .5 if kind == 'earth' else .05, 0), hgt.inputs[1])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .8 if kind == 'earth' else .25; bp.inputs['Distance'].default_value = .035; L.new(hgt.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    me.materials.append(m); s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .55
def shoot(path, eye, look, lens=50, w=1600, h=1000, spp=24, ortho=None):
    """eye, look in the game frame."""
    s = bpy.context.scene; cam = bpy.data.cameras.new('c'); cam.lens = lens; cam.clip_end = 1000
    if ortho: cam.type = 'ORTHO'; cam.ortho_scale = ortho
    o = bpy.data.objects.new('c', cam); s.collection.objects.link(o)
    a, b = G2B @ Vector(eye), G2B @ Vector(look); o.location = a; o.rotation_euler = (b-a).to_track_quat('-Z', 'Y').to_euler()
    lo = bpy.data.objects.get('sun')
    if lo:      # over the photographer's shoulder, to one side
        v = a-b; az = math.atan2(v.y, v.x)+math.radians(lo['az']); el = math.radians(lo['el'])
        d = Vector((math.cos(az)*math.cos(el), math.sin(az)*math.cos(el), math.sin(el))); lo.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    s.camera = o; s.render.resolution_x, s.render.resolution_y = w, h; s.cycles.samples = spp; s.cycles.use_denoising = True; s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 92
    s.render.filepath = path; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(o)
