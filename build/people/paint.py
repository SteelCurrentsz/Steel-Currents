"""What each piece is made of. Colour, roughness and the fine relief (weave, grain) are worked out in the shader and baked."""
import bpy, math
from skin import lin
def material(name, hexc=0x808080, rough=.8, weave=0, var=.12, dirt=.25, wear=0, metal=0, painted=False, relief=0, hair=0, earth=0x6b5a40, scale=1., soft=1.):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; N, L = t.nodes, t.links; b = N['Principled BSDF']
    ge = N.new('ShaderNodeNewGeometry'); tc = N.new('ShaderNodeTexCoord')
    def noise(s, d=5, r=.6):
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = s*scale; n.inputs['Detail'].default_value = d; n.inputs['Roughness'].default_value = r; L.new(tc.outputs['Object'], n.inputs['Vector']); return n.outputs[0]
    def mr(f, a, b_, c=0., d=1.):
        n = N.new('ShaderNodeMapRange'); L.new(f, n.inputs[0])
        for i, v in enumerate((a, b_, c, d)): n.inputs[i+1].default_value = v
        return n.outputs[0]
    def math_(op, a, b_=0.):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, b_)):
            if hasattr(v, 'is_output'): L.new(v, n.inputs[i])
            else: n.inputs[i].default_value = v
        return n.outputs[0]
    def mx(f, a, b_, mode='MIX'):
        n = N.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = mode
        for i, v in ((0, f), (6, a), (7, b_)):
            if hasattr(v, 'is_output'): L.new(v, n.inputs[i])
            else: n.inputs[i].default_value = v
        return n.outputs[2]
    if painted: a = N.new('ShaderNodeAttribute'); a.attribute_name = 'col'; c = a.outputs['Color']; q = N.new('ShaderNodeAttribute'); q.attribute_name = 'rgh'; r = q.outputs['Fac']
    else:
        h = lin(hexc); c = N.new('ShaderNodeRGB'); c.outputs[0].default_value = (*h, 1); c = c.outputs[0]; r = None
        c = mx(mr(noise(9, 6), .3, .7), mx(1., c, (1-var,)*3+(1,), 'MULTIPLY'), mx(1., c, (1+var,)*3+(1,), 'MULTIPLY')); c = mx(1., c, mx(mr(noise(420, 3), .3, .7), (.88, .88, .88, 1), (1.10, 1.10, 1.10, 1)), 'MULTIPLY')
    pt = mr(ge.outputs['Pointiness'], .515, .60); cr = mr(ge.outputs['Pointiness'], .44, .495, 1, 0)
    if wear: c = mx(math_('MULTIPLY', pt, wear), c, mx(1., c, (1.75, 1.7, 1.6, 1), 'MULTIPLY'))
    if not painted: c = mx(math_('MULTIPLY', cr, .45), c, mx(1., c, (.45, .43, .40, 1), 'MULTIPLY'))
    if dirt:
        sp = N.new('ShaderNodeSeparateXYZ'); L.new(ge.outputs['Position'], sp.inputs[0]); lowd = mr(sp.outputs[2], .75, .02, 0, 1)
        d = math_('MULTIPLY', mr(noise(6, 8, .7), .42, .75), dirt); d = math_('ADD', d, math_('MULTIPLY', math_('MULTIPLY', lowd, mr(noise(11, 8, .7), .25, .6)), min(1, dirt*2.2))); d = math_('MINIMUM', d, .85); c = mx(d, c, (*lin(earth), 1))
    ao = N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = .16; ao.samples = 8; ac = mr(ao.outputs['AO'], .08, .95, .34, 1); c = mx(1., c, ac, 'MULTIPLY') if False else mx(1., c, ac, 'MULTIPLY')
    if r is None: r = mr(noise(40, 4), .3, .7, max(.05, rough-.09), min(1, rough+.09))
    L.new(c, b.inputs['Base Color']); L.new(r, b.inputs['Roughness']); b.inputs['Metallic'].default_value = metal; b.inputs['Specular IOR Level'].default_value = .35
    if weave or relief:
        H = None
        if weave:
            w = [N.new('ShaderNodeTexWave') for _ in range(2)]
            for q, d in zip(w, ('DIAGONAL', 'Z')): q.bands_direction = d; q.inputs['Scale'].default_value = weave; L.new(tc.outputs['Object'], q.inputs['Vector'])
            H = math_('ADD', w[0].outputs['Fac'], math_('MULTIPLY', noise(700, 2), .8))
        if relief: q = math_('MULTIPLY', noise(relief, 6, .65), 3.); H = math_('ADD', H, q) if H else q
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5*soft; bp.inputs['Distance'].default_value = .0008; L.new(H, bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    m['c'] = 1; N['Principled BSDF'].name = 'B'; m['roughin'] = 0; return m
