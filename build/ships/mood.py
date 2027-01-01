"""Steel Currents: Naval Battles. A darker light to look at a ship by, and her paint as it wears: MOOD=1 with run.py --look.

Only for looking: nothing here goes into the .glb (the game lays its own weathering, satsumaLook.js). Everything is
worked out on the card from where a point stands, so there are no pictures to load and no seams to match.
  light()  a raking warm key, a cool fill, a rim from astern, against near-black
  worn()   panel to panel tone, grime in corners, rust and water runs, a little bump, edges that catch the light
  soot()   a funnel's black, fading down from its mouth
  planks() teak, plank by plank, with dark caulking"""
import bpy, math, os
from math import radians as D

STEEL = ('grey', 'smooth', 'hull', 'dark', 'deck', 'canvas', 'white', 'gun', 'rail')


WEAR = float(os.environ.get('WEAR', 1))                                                # how worn her paint is shown: 0 fresh from the yard


def light(key=(40, 56), strength=1.0):
    """key: bearing off her bow to port, and height, in degrees."""
    sc = bpy.context.scene; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type == 'LIGHT']
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .5; sc.cycles.max_bounces = 5
    w = sc.world.node_tree.nodes['Background']; w.inputs[0].default_value = (.13, .145, .175, 1); w.inputs[1].default_value = .3
    # the camera sees a plain dark ground whatever lights her
    n = sc.world.node_tree; lp = n.nodes.new('ShaderNodeLightPath'); bg = n.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = (.019, .019, .0205, 1); mx = n.nodes.new('ShaderNodeMixShader'); o = n.nodes['World Output']
    n.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); n.links.new(w.outputs[0], mx.inputs[1]); n.links.new(bg.outputs[0], mx.inputs[2]); n.links.new(mx.outputs[0], o.inputs[0])
    for name, az, el, e, c, soft in (('key', *key, 5.0, (1, .965, .93), .18), ('fill', key[0]+70, 14, .55, (.74, .8, 1), .9), ('rim', key[0]+165, 34, 2.9, (.86, .88, 1), .25), ('bounce', key[0]-20, -50, .5, (1, .72, .46), 1.2)):
        l = bpy.data.lights.new(name, 'SUN'); l.energy = e*strength; l.color = c; l.angle = soft; ob = bpy.data.objects.new(name, l); sc.collection.objects.link(ob)
        from kit import G2B; from mathutils import Vector
        a, h = D(az), D(el); d = G2B @ Vector((math.sin(a)*math.cos(h), math.sin(h), math.cos(a)*math.cos(h))); ob.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()


class Net:
    """A material's nodes, wired by name."""
    def __init__(s, m): s.t = m.node_tree; s.b = s.t.nodes['Principled BSDF']; s.pos = s.add('NewGeometry').outputs['Position']
    def add(s, kind, **k):
        n = s.t.nodes.new('ShaderNode'+kind)
        for a, v in k.items(): setattr(n, a, v)
        return n
    def link(s, a, b): s.t.links.new(a, b); return b
    def val(s, i, v): (s.link(v, i) if hasattr(v, 'links') or hasattr(v, 'is_linked') else setattr(i, 'default_value', v))
    def math(s, op, a, b=0.0, clamp=False): n = s.add('Math', operation=op, use_clamp=clamp); s.val(n.inputs[0], a); s.val(n.inputs[1], b); return n.outputs[0]
    def step(s, v, lo, hi): n = s.add('MapRange', interpolation_type='SMOOTHSTEP'); s.val(n.inputs[0], v); n.inputs[1].default_value, n.inputs[2].default_value = lo, hi; return n.outputs[0]
    def noise(s, scale, stretch=(1, 1, 1), detail=4): m = s.add('Mapping'); s.link(s.pos, m.inputs[0]); m.inputs['Scale'].default_value = stretch; n = s.add('TexNoise'); s.link(m.outputs[0], n.inputs['Vector']); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail; return n.outputs[0]
    def mix(s, a, b, f, how='MIX'): n = s.add('Mix', data_type='RGBA', blend_type=how); s.val(n.inputs[0], f); s.val(n.inputs[6], a); s.val(n.inputs[7], b); return n.outputs[2]
    def xyz(s): n = s.add('SeparateXYZ'); s.link(s.pos, n.inputs[0]); return n.outputs


def worn(m, base=None, rough=.36):
    n = Net(m); b = n.b; c = b.inputs['Base Color']; base = c.links[0].from_socket if c.is_linked else (base or tuple(c.default_value))
    plates = n.add('TexVoronoi', distance='CHEBYCHEV'); mp = n.add('Mapping'); n.link(n.pos, mp.inputs[0]); mp.inputs['Scale'].default_value = (.32, .2, .55); n.link(mp.outputs[0], plates.inputs['Vector']); plates.inputs['Scale'].default_value = 1
    tone = n.math('MULTIPLY_ADD', n.add('RGBToBW').outputs[0], .3*WEAR); bw = tone.node.inputs[0].links[0].from_node; n.link(plates.outputs['Color'], bw.inputs[0]); tone.node.inputs[2].default_value = .97-.15*WEAR
    k = n.add('CombineColor'); [n.link(tone, k.inputs[i]) for i in range(3)]; col = n.mix(base, k.outputs[0], 1.0, 'MULTIPLY')
    col = n.mix(col, (.115, .085, .062, 1), n.math('MULTIPLY', n.step(n.noise(.9), .52, .74), .4*WEAR))                  # salt and dirt in blots
    runs = n.math('MULTIPLY', n.step(n.noise(3.2, (1, 1, .07)), .56, .78), n.step(n.noise(.5), .42, .62)); col = n.mix(col, (.13, .085, .06, 1), n.math('MULTIPLY', runs, .38*WEAR))   # what the rain brings down
    ao = n.add('AmbientOcclusion', samples=5); ao.inputs['Distance'].default_value = 1.1; dirt = n.step(ao.outputs['AO'], .85, .25); col = n.mix(col, (.045, .034, .026, 1), n.math('MULTIPLY', dirt, .72*WEAR))
    n.link(col, c); r = n.math('MULTIPLY_ADD', n.noise(2.5), .3); r.node.inputs[2].default_value = rough-.15; n.link(r, b.inputs['Roughness']); b.inputs['Metallic'].default_value = .32
    bv = n.add('Bevel', samples=3); bv.inputs['Radius'].default_value = .022; bp = n.add('Bump'); bp.inputs['Strength'].default_value = .1; bp.inputs['Distance'].default_value = .04; n.link(n.noise(1.4), bp.inputs['Height']); n.link(bv.outputs[0], bp.inputs['Normal']); n.link(bp.outputs[0], b.inputs['Normal'])
    return n


def soot(n, at, top, slope, down=2.6, r=6.0):
    """The black of a funnel whose mouth's middle is `at` (x, y in Blender's axes) at height `top`, leaning `slope` a metre aft."""
    q = n.xyz(); dx, dy = n.math('SUBTRACT', q[0], at[0]), n.math('SUBTRACT', q[1], at[1]); near = n.math('LESS_THAN', n.math('ADD', n.math('POWER', dx, 2), n.math('POWER', dy, 2)), r*r); lip = n.math('ADD', q[2], n.math('MULTIPLY', dy, slope))
    f = n.math('MULTIPLY', n.math('MULTIPLY', n.step(n.math('ADD', lip, n.math('MULTIPLY', n.noise(1.2), .8)), top-down+.4, top-.1), near), .78); c = n.b.inputs['Base Color']; n.link(n.mix(c.links[0].from_socket, (.03, .027, .024, 1), f), c)


def planks(m):
    n = Net(m); q = n.xyz(); w = .16; row = n.math('FLOOR', n.math('DIVIDE', q[0], w)); off = n.math('MULTIPLY', n.math('FRACT', n.math('MULTIPLY', row, .377)), 7); butt = n.math('FLOOR', n.math('DIVIDE', n.math('ADD', q[1], off), 6.5)); cv = n.add('CombineXYZ'); n.link(row, cv.inputs[0]); n.link(butt, cv.inputs[1]); wn = n.add('TexWhiteNoise'); n.link(cv.outputs[0], wn.inputs[0])
    rp = n.add('ValToRGB'); e = rp.color_ramp.elements; e[0].color = (.27, .195, .115, 1); e[1].color = (.41, .32, .215, 1); n.link(wn.outputs[0], rp.inputs[0]); col = n.mix(rp.outputs[0], (.2, .145, .095, 1), n.math('MULTIPLY', n.step(n.noise(.6), .45, .75), .5))
    seam = n.math('LESS_THAN', n.math('ABSOLUTE', n.math('SUBTRACT', n.math('FRACT', n.math('DIVIDE', q[0], w)), .5)), .44); col = n.mix((.05, .04, .032, 1), col, seam); ao = n.add('AmbientOcclusion', samples=5); ao.inputs['Distance'].default_value = 1.6; n.link(n.mix(col, (.05, .038, .028, 1), n.math('MULTIPLY', n.step(ao.outputs['AO'], .85, .3), .7)), n.b.inputs['Base Color']); n.b.inputs['Roughness'].default_value = .68


def mood(funnel=None, key=(40, 56)):
    M = bpy.data.materials; light(key); lift = {'grey': (.235, .23, .29), 'smooth': (.235, .23, .29), 'hull': None, 'deck': (.17, .168, .205), 'dark': (.07, .075, .09), 'canvas': (.4, .37, .3), 'gun': (.09, .09, .1), 'rail': (.2, .2, .23)}
    for k in STEEL:
        if k in M: c = lift.get(k); n = worn(M[k], (*c, 1) if c else None); funnel and k in ('grey', 'dark') and soot(n, *funnel)
    if 'wood' in M: planks(M['wood'])
    if os.environ.get('MOOD') == '2': yard(M)
    if 'glass' in M and WEAR < 1: b = M['glass'].node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.03, .036, .045, 1); b.inputs['Roughness'].default_value = .5; b.inputs['Specular IOR Level'].default_value = .2
    if 'amber' in M: b = M['amber'].node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (1, .55, .12, 1); b.inputs['Emission Strength'].default_value = 2.6
    if 'lit' in M: b = M['lit'].node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (1, .74, .42, 1); b.inputs['Emission Strength'].default_value = .0 if os.environ.get('MOOD') == '2' else .22


def wrong():
    """FACE=1: every plate seen from behind in magenta, to find what was wound the wrong way."""
    for m in bpy.data.materials:
        n = Net(m); o = n.t.nodes['Material Output']; g = n.add('NewGeometry'); e = n.add('Emission'); e.inputs[0].default_value = (1, 0, .8, 1); x = n.add('MixShader'); n.link(g.outputs['Backfacing'], x.inputs[0]); n.link(n.b.outputs[0], x.inputs[1]); n.link(e.outputs[0], x.inputs[2]); n.link(x.outputs[0], o.inputs[0])


def yard(M):
    """MOOD=2: an even grey sky, a pale ground, her steel the grey-green of her building yard."""
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.data.energy *= {'key': .62, 'fill': 1.3, 'rim': .5, 'bounce': .5}.get(o.name.split('.')[0], 1); o.data.color = (1, .99, .96); o.data.angle = max(o.data.angle, .45)
    for n in bpy.context.scene.world.node_tree.nodes:
        if n.type == 'BACKGROUND': n.inputs[0].default_value = (.62, .63, .63, 1); n.inputs[1].default_value = .75 if n.name == 'Background' else 1.15
    tint = {'grey': (.7, .92, .84), 'smooth': (.7, .92, .84), 'hull': (.78, .95, .88), 'deck': (.75, .95, .88), 'wood': (.72, .74, .7), 'dark': (.8, .85, .82), 'canvas': (.8, .82, .74)}
    for k, c in tint.items():
        if k in M: n = Net(M[k]); i = n.b.inputs['Base Color']; i.is_linked and n.link(n.mix(i.links[0].from_socket, (*c, 1), 1.0, 'MULTIPLY'), i)
