"""Paint for the tanks: worn, sprayed, muddied paint with its markings, and a third thing baked beside colour and shine: how
high each spot stands (cast skin, weld spatter, mud), which the game lights as relief. OUT is where it all goes."""
import bpy, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'batteries', 'source'))
import finish as F
from finish import srgb, G2B, Vector, Matrix
import kit
OUT = F.OUT

def paint(name, col, rough=.62, metal=0., wear=.45, dirt=.55, rust=.2, var=.09, bare=0x6f6d68, primer=0x5a2f22, camo=None, mud=(.15, 1.05, .75), mudcol=0x5e503a, dust=0x8a7c62,
          cast=0., grain=.25, streak=.35, bevel=.014, marks=(), ao=.35):
    """camo: [(colour, seed, scale, share 0..1, softness)]; mud: (all below this height, none above that, how much);
    marks: [(picture, middle, right, up, width, height)] in the game frame, laid on what faces them within 12 cm."""
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; N.clear()
    def nd(t, **k):
        n = N.new(t); [setattr(n, a, b) for a, b in k.items()]; return n
    def put(s, v):
        if hasattr(v, 'is_output'): L.new(v, s)
        else: s.default_value = v
    def mix(f, a, b, mode='MIX'):
        n = nd('ShaderNodeMix', data_type='RGBA', blend_type=mode); [put(n.inputs[i], v) for i, v in ((0, f), (6, a), (7, b))]; return n.outputs[2]
    def ma(op, a, b=0., clamp=True):
        n = nd('ShaderNodeMath', operation=op, use_clamp=clamp); put(n.inputs[0], a); put(n.inputs[1], b); return n.outputs[0]
    def ramp(f, a, b, c=0., d=1.):
        n = nd('ShaderNodeMapRange', clamp=True, interpolation_type='SMOOTHSTEP'); [put(n.inputs[i], v) for i, v in enumerate((f, a, b, c, d))]; return n.outputs[0]
    geo = nd('ShaderNodeNewGeometry'); pos = geo.outputs['Position']; nor = geo.outputs['Normal']
    def noise(sc, det=5, stretch=None, rg=.6, seed=0, dist=0.):
        n = nd('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = rg; n.inputs['Distortion'].default_value = dist
        mp = nd('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch or (1, 1, 1); mp.inputs['Location'].default_value = (seed*3.7, seed*1.9, seed*5.3); L.new(pos, mp.inputs[0]); L.new(mp.outputs[0], n.inputs['Vector']); return n.outputs[0]
    def sc_(h, k): return [min(1, x*k) for x in srgb(h)[:3]]+[1]
    base = srgb(col)
    for h, seed, scale, share, soft in (camo or ()):
        f = noise(scale, 1.2 if soft > .02 else .6, (1, .8, 1.2), .45, seed, .25); lo = .5+(.5-share)*.42; base = mix(ramp(f, lo-soft/2, lo+soft/2), base, srgb(h))
    # markings go on over the paint, and wear with it
    inkr = 0.
    for i, (img, mid, right, up, w, h) in enumerate(marks):
        R, U = (G2B.to_3x3() @ Vector(right)).normalized(), (G2B.to_3x3() @ Vector(up)).normalized(); W = R.cross(U); C = G2B @ Vector(mid)
        def dot(v):
            n = nd('ShaderNodeVectorMath', operation='DOT_PRODUCT'); n.inputs[1].default_value = v; return n
        sb = nd('ShaderNodeVectorMath', operation='SUBTRACT'); L.new(pos, sb.inputs[0]); sb.inputs[1].default_value = C; q = []
        for v in (R/w, U/h, W): d_ = dot(v); L.new(sb.outputs[0], d_.inputs[0]); q.append(d_.outputs['Value'])
        cv = nd('ShaderNodeCombineXYZ'); L.new(ma('ADD', q[0], .5, False), cv.inputs[0]); L.new(ma('ADD', q[1], .5, False), cv.inputs[1])
        t = nd('ShaderNodeTexImage', extension='CLIP'); t.image = bpy.data.images.load(img, check_existing=True); L.new(cv.outputs[0], t.inputs[0])
        fc = dot(W); L.new(nor, fc.inputs[0]); near = ma('LESS_THAN', ma('ABSOLUTE', q[2], clamp=False), .12); k = ma('MULTIPLY', ma('MULTIPLY', t.outputs['Alpha'], near), ramp(fc.outputs['Value'], .3, .6))
        k = ma('MULTIPLY', k, ramp(noise(19, 7, seed=i), .30, .42)); base = mix(k, base, t.outputs['Color'])
    k = mix(1., base, mix(ramp(noise(.8, 4, seed=3), .3, .7), [1-var]*3+[1], [1+var]*3+[1]), 'MULTIPLY')
    k = mix(ma('MULTIPLY', ramp(noise(6, 7, seed=8), .42, .75), .30), k, [.72, .70, .66, 1], 'MULTIPLY')            # rubbed darker with oil and hands
    k = mix(ma('MULTIPLY', ramp(noise(2.2, 6, seed=5), .5, .8), .22), k, mix(.35, base, [.75, .72, .62, 1]))                  # and bleached by the sun
    bv = nd('ShaderNodeBevel', samples=6); bv.inputs[0].default_value = bevel; dt = nd('ShaderNodeVectorMath', operation='DOT_PRODUCT'); L.new(bv.outputs[0], dt.inputs[0]); L.new(nor, dt.inputs[1])
    edge = ramp(ma('SUBTRACT', 1., dt.outputs['Value']), .006, .06); chipn = noise(21, 8, rg=.66)
    chip = ma('MULTIPLY', edge, ramp(chipn, .585-.24*wear, .63-.22*wear)); chip = ma('MAXIMUM', chip, ma('MULTIPLY', ramp(noise(13, 9, rg=.7, seed=11), .665, .685), .8*wear))
    red = ma('SUBTRACT', ma('MULTIPLY', edge, ramp(chipn, .53-.24*wear, .58-.22*wear)), chip)
    A = nd('ShaderNodeAmbientOcclusion', samples=8, inside=False, only_local=True); A.inputs['Distance'].default_value = ao; occ = ma('SUBTRACT', 1., A.outputs['AO'])
    sp = nd('ShaderNodeSeparateXYZ'); L.new(nor, sp.inputs[0]); hz = nd('ShaderNodeSeparateXYZ'); L.new(pos, hz.inputs[0])
    grim = ma('MULTIPLY', ramp(ma('MULTIPLY', occ, ma('ADD', noise(5, 6), .45)), .07, .46), dirt)
    run = ma('MULTIPLY', ramp(noise(9, 5, (1, 1, .07), seed=2), .50, .68), ma('MULTIPLY', ma('SUBTRACT', 1., ma('ABSOLUTE', sp.outputs[2])), streak))
    rs = ma('MULTIPLY', ramp(ma('ADD', noise(4.1, 9, seed=6), ma('MULTIPLY', occ, .25)), .62, .84), rust)
    ds = ma('MULTIPLY', ramp(sp.outputs[2], .35, 1.), ma('MULTIPLY', ramp(noise(2.6, 7, seed=4), .32, .72), 0.62*dirt))
    low = ramp(ma('ADD', hz.outputs[2], ma('MULTIPLY', ma('SUBTRACT', noise(2.6, 8, seed=7), .5, False), .7, False), False), mud[0], mud[1], 1., 0.)
    md = ma('MULTIPLY', low, ma('MULTIPLY', ramp(ma('ADD', noise(7, 9, rg=.68, seed=9), ma('MULTIPLY', occ, .28)), .40, .66), mud[2])); film = ma('MULTIPLY', low, .45*mud[2])
    k = mix(rs, k, mix(noise(23, 6), srgb(0x4a2816), srgb(0x7a4526))); k = mix(ma('MULTIPLY', run, .62), k, srgb(0x2e281f)); k = mix(grim, k, srgb(0x2b251c)); k = mix(ds, k, srgb(dust))
    k = mix(ma('MULTIPLY', edge, .45*wear), k, mix(.5, base, [.62, .60, .55, 1])); k = mix(ma('MULTIPLY', red, .7), k, srgb(primer)); k = mix(chip, k, srgb(bare)); k = mix(film, k, srgb(dust)); k = mix(md, k, mix(noise(13, 8), sc_(mudcol, .72), sc_(mudcol, 1.18)))
    sh = ma('ADD', ma('MULTIPLY', A.outputs['AO'], .52), .48); sc = nd('ShaderNodeCombineColor'); [L.new(sh, sc.inputs[i]) for i in range(3)]; k = mix(1., k, sc.outputs[0], 'MULTIPLY')
    r = ma('ADD', rough, ma('MULTIPLY', ma('SUBTRACT', noise(9, 7), .5, False), .30, False)); r = ma('ADD', r, ma('MULTIPLY', ma('ADD', grim, rs), .22)); r = ma('SUBTRACT', r, ma('MULTIPLY', chip, .22)); r = ma('SUBTRACT', r, ma('MULTIPLY', run, .12))
    r = mix(ma('MAXIMUM', md, ma('MULTIPLY', film, .8)), r, [.95]*3+[1]); rr = nd('ShaderNodeSeparateColor'); L.new(r, rr.inputs[0]); r = rr.outputs[0]
    mt = ma('MULTIPLY', ma('ADD', metal, ma('MULTIPLY', chip, .85)), ma('SUBTRACT', 1., md))
    # relief: .5 is the plate itself
    h = .5
    if cast: h = ma('ADD', h, ma('MULTIPLY', ma('SUBTRACT', noise(34, 5, rg=.55, seed=12), .5, False), cast, False), False); h = ma('ADD', h, ma('MULTIPLY', ma('SUBTRACT', noise(9, 3, seed=13), .5, False), cast*.6, False), False)
    h = ma('ADD', h, ma('MULTIPLY', ma('SUBTRACT', noise(95, 3, seed=14), .5, False), grain, False), False); h = ma('SUBTRACT', h, ma('MULTIPLY', chip, .10)); h = ma('ADD', h, ma('MULTIPLY', md, ma('MULTIPLY', noise(38, 8, rg=.7, seed=15), .75)))
    orm = nd('ShaderNodeCombineColor'); put(orm.inputs[0], h); put(orm.inputs[1], r); put(orm.inputs[2], mt)
    e = nd('ShaderNodeEmission', name='BAKE'); o = nd('ShaderNodeOutputMaterial'); L.new(e.outputs[0], o.inputs[0]); F.ref[name] = (m, k, orm.outputs[0], e); return m

def usual(col, **k):
    """What every tank is made of besides her armour: `paint` as given, and the rest."""
    base = dict(k); base.pop('marks', None); base.pop('camo', None); base.pop('cast', None); wheel = dict(base); wheel.update(mud=(.1, .95, .42), wear=.55)
    return {
        'paint': paint('paint', col, **k), 'cast': paint('cast', col, **{**k, 'cast': .85}), 'plain': paint('plain', col, **base), 'wheel': paint('wheel', col, **{**wheel, 'cast': .4}),
        'steel': paint('steel', 0x4b4a48, .48, .75, .3, .5, .35, mud=(.1, .9, .5)), 'gun': paint('gun', 0x25272a, .38, .75, .5, .3, .05, mud=(0, .1, 0), bare=0x8b8d90),
        'track': paint('track', 0x4a4540, .5, .7, .55, .6, .6, mud=(.3, .9, .42), bare=0x9a9896, cast=.5), 'rubber': paint('rubber', 0x232222, .85, 0, .0, .6, 0, mud=(.1, .9, .40), grain=.5, cast=.3, streak=0),
        'wood': paint('wood', 0x7a5a38, .75, 0, .2, .5, 0, var=.25, mud=(0, .1, 0), bare=0xa88a60, primer=0x8a6a44, grain=.8), 'canvas': paint('canvas', 0x6a6248, .95, 0, 0, .6, 0, var=.2, mud=(0, .1, 0), grain=1., cast=.4),
        'leather': paint('leather', 0x3a2a1c, .7, 0, .2, .4, 0, mud=(0, .1, 0)), 'rope': paint('rope', 0x3c3935, .55, .6, .1, .6, .5, mud=(0, .8, .2)), 'glass': paint('glass', 0x2a3336, .12, .2, 0, .15, 0, var=.02, mud=(0, .1, 0), grain=0),
        'dark': paint('dark', 0x0b0a09, .95, 0, 0, 0, 0, mud=(0, .1, 0)), 'bore': paint('bore', 0x100f0e, .9, .2, 0, 0, 0, mud=(0, .1, 0)), 'red': paint('red', 0x6e1411, .25, 0, .1, .2, 0, mud=(0, .1, 0)),
        'burnt': paint('burnt', 0x3b2a21, .9, .3, .2, .6, .8, mud=(0, .1, 0)), 'white': paint('white', 0xcfcabb, .7, 0, .2, .4, 0, mud=(0, .1, 0)),
    }
def bake(obs, tag, size=4096, samples=6): return F.bake(obs, size, samples, 8, tag)
