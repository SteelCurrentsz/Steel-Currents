"""Street furniture and vehicles of a wartime town, modelled in Blender.

    python3 build/town/props.py <out.json> [names,...]

Everything is built in the game's own frame: x to the right, y up, z ahead, metres,
its foot at the origin. Colours are linear and go on the corners with the light that
reaches each corner baked into them; white takes the colour an instance is given.
`node build/town/pack-props.mjs <out.json>` writes client/js/render/townProps.data.js.
"""
import bpy, bmesh, sys, json, math
from mathutils import Vector

IRON = (.018, .022, .02); STEEL = (.10, .10, .095); BLACK = (.012, .012, .012); TYRE = (.016, .016, .015)
GLASS = (.012, .016, .019); CHROME = (.34, .34, .32); WOOD = (.17, .10, .055); OAK = (.24, .16, .09)
STONE = (.44, .41, .35); RED = (.30, .022, .016); WHITE = (.62, .60, .54); PAINT = (.95, .95, .95)
SOOT = (.03, .03, .028); CANVAS = (.115, .12, .075); BRONZE = (.055, .085, .06); LAMP = (.60, .56, .44); RUST = (.12, .055, .03)


LOW = 0   # the same thing for far off: 0 whole, else nothing drawn smaller than this


class M:
    """One thing being built: faces with a colour each, smooth or flat."""
    def __init__(s):
        s.bm = bmesh.new(); s.col = s.bm.loops.layers.float_color.new('c')

    def face(s, pts, c, smooth=False, out=None):
        if out:
            a, b, d = (Vector(p) for p in pts[:3])
            if (b - a).cross(d - a).dot(Vector(out)) < 0: pts = pts[::-1]
        vs = [s.bm.verts.new((p[0], -p[2], p[1])) for p in pts]
        return s.faces([vs], c, smooth)

    def faces(s, lists, c, smooth=False):
        for vs in lists:
            try: f = s.bm.faces.new(vs)
            except ValueError: continue
            f.smooth = smooth
            for l in f.loops: l[s.col] = (*c, 1)

    def v(s, x, y, z): return s.bm.verts.new((x, -z, y))

    def box(s, x0, x1, y0, y1, z0, z1, c, b=.02, tx=0, tz=0):
        """A box with its edges taken off by `b`; its top drawn in by `tx`, `tz`."""
        if x0 > x1: x0, x1 = x1, x0
        if z0 > z1: z0, z1 = z1, z0
        if max(x1 - x0, y1 - y0, z1 - z0) < LOW: return
        if LOW: b = 0
        b = min(b, (x1 - x0) * .4, (y1 - y0) * .4, (z1 - z0) * .4)
        rings = []
        for y, i, t in ((y0, b, 0), (y0 + b, 0, b / (y1 - y0)), (y1 - b, 0, 1 - b / (y1 - y0)), (y1, b, 1)) if b > .004 else ((y0, 0, 0), (y1, 0, 1)):
            X0, X1, Z0, Z1 = x0 + i + tx * t, x1 - i - tx * t, z0 + i + tz * t, z1 - i - tz * t
            rings.append([s.v(X0, y, Z0), s.v(X1, y, Z0), s.v(X1, y, Z1), s.v(X0, y, Z1)])
        s.skin(rings, c, False, True)

    def skin(s, rings, c, smooth=True, caps=True, closed=True):
        n = len(rings[0]); out = []
        for a, b in zip(rings, rings[1:]):
            for i in range(n if closed else n - 1):
                j = (i + 1) % n; out.append([a[i], a[j], b[j], b[i]])
        s.faces(out, c, smooth)
        if caps: s.faces([list(reversed(rings[0])), rings[-1]], c, False)

    def lathe(s, prof, c, at=(0, 0, 0), n=12, axis='y', caps=True, smooth=True, squash=1):
        """Turned: `prof` is (radius, along)."""
        if LOW:
            if max(max(r for r, _ in prof) * 2, abs(prof[-1][1] - prof[0][1])) < LOW: return
            n = max(5, n // 2) if n != 8 or smooth else n
            if len(prof) > 5: prof = [q for i, q in enumerate(prof) if i in (0, len(prof) - 1) or i % 2 == 0]
        rings = []
        for r, t in prof:
            ring = []
            for k in range(n):
                a = k / n * math.tau; u, w = math.cos(a) * max(r, .002), math.sin(a) * max(r, .002) * squash
                p = (u, t, w) if axis == 'y' else (t, u, w) if axis == 'x' else (u, w, t)
                ring.append(s.v(at[0] + p[0], at[1] + p[1], at[2] + p[2]))
            rings.append(ring)
        s.skin(rings if caps or axis == 'z' else rings[::-1], c, smooth, caps)

    def rod(s, a, b, r, c, n=6, r2=None):
        A, B = Vector(a), Vector(b); d = (B - A).normalized()
        if LOW:
            if (B - A).length < LOW * 1.4 or r < .012: return
            n = 3
        u = d.cross(Vector((0, 1, 0)) if abs(d.y) < .9 else Vector((1, 0, 0))).normalized(); w = d.cross(u)
        rings = [[s.v(*(P + (u * math.cos(k / n * math.tau) + w * math.sin(k / n * math.tau)) * R)) for k in range(n)] for P, R in ((A, r), (B, r if r2 is None else r2))]
        s.skin(rings, c, n > 4, True)

    def pipe(s, pts, r, c, n=6):
        for a, b in zip(pts, pts[1:]): s.rod(a, b, r, c, n)

    def loft(s, secs, c, seg=3, smooth=True, caps=True):
        """A body drawn through sections along z: (z, half breadth, foot, top, corner radius, how far the top draws in)."""
        if LOW: seg = 1
        rings = []
        for z, hw, y0, y1, r, tum in secs:
            pts = []
            r = min(r, hw * .95, (y1 - y0) * .48)
            for cx, cy, a0 in ((hw - r, y0 + r * .3, -90), (hw - tum - r, y1 - r, 0), (-(hw - tum - r), y1 - r, 90), (-(hw - r), y0 + r * .3, 180)):
                low = cy < (y0 + y1) / 2
                for k in range(seg + 1):
                    a = math.radians(a0 + 90 * k / seg)
                    pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r * (.3 if low else 1), z))
            rings.append([s.v(*p) for p in pts])
        s.skin(rings, c, smooth, caps)

    def wheel(s, x, z, r, w, hub=STEEL, n=14, spokes=False):
        d = 1 if x > 0 else -1
        if LOW: s.lathe([(r, -w / 2), (r, w / 2)], TYRE, (x, r, z), 16, 'x'); return
        s.lathe([(r * .62, -w / 2), (r * .93, -w / 2), (r, -w * .28), (r, w * .28), (r * .93, w / 2), (r * .62, w / 2)], TYRE, (x, r, z), n, 'x', True)
        s.lathe([(r * .60, w * .30 * d), (r * .60, w * .52 * d), (r * .50, w * .44 * d), (r * .24, w * .40 * d), (r * .20, w * .62 * d), (r * .02, w * .66 * d)][::1 if d > 0 else -1], hub, (x, r, z), 10, 'x', True)

    def wing(s, x0, x1, z, r, a0, a1, c, y=None, t=.035, n=8, tail=None):
        """A mudguard: an arc over a wheel, crowned across."""
        if LOW: n = 4
        y = r if y is None else y; rings = []
        for k in range(n + 1):
            a = math.radians(a0 + (a1 - a0) * k / n); ca, sa = math.cos(a), math.sin(a)
            P = lambda x, R: s.v(x, max(.12, y + sa * R), z + ca * R)
            xm = (x0 + x1) / 2
            rings.append([P(x0, r - t), P(x0, r + .02), P(xm, r + .07), P(x1, r + .02), P(x1, r - .06), P(x1, r - .06 - t), P(xm, r + .02)])
        s.skin(rings, c, True, True)

    def lampy(s, x, y, z, r, c=CHROME):
        s.lathe([(r * .2, -r * 1.5), (r * .75, -r * .9), (r, 0), (r * 1.02, r * .12), (r * .9, r * .16)], c, (x, y, z), 10, 'z')
        s.lathe([(r * .86, r * .17), (r * .5, r * .3), (.01, r * .34)], LAMP, (x, y, z), 10, 'z')


def lamp():
    m = M()
    m.lathe([(.24, 0), (.24, .10), (.19, .16), (.17, .55), (.20, .60), (.20, .68), (.12, .78), (.10, .95), (.075, 1.05), (.06, 2.6), (.085, 2.64), (.085, 2.70), (.055, 2.76), (.045, 4.35), (.07, 4.38), (.03, 4.5)], IRON, n=10)
    for k in range(8):
        a = k / 8 * math.tau; m.box(math.cos(a) * .18 - .018, math.cos(a) * .18 + .018, .18, .54, math.sin(a) * .18 - .018, math.sin(a) * .18 + .018, IRON, .005)
    m.rod((-.32, 3.55, 0), (.32, 3.55, 0), .018, IRON)
    m.pipe([(0, 4.05, .04), (0, 4.38, .10), (0, 4.52, .28), (0, 4.50, .46), (0, 4.36, .55)], .024, IRON)
    m.pipe([(0, 3.72, .05), (0, 3.80, .22), (0, 4.0, .28), (0, 4.14, .20)], .012, IRON, 4)
    m.lathe([(.02, 4.40), (.09, 4.34), (.13, 4.24), (.30, 4.10), (.31, 4.04), (.24, 4.02)], IRON, (0, 0, .55), 10)
    return m

def lampglass():
    m = M(); m.lathe([(.03, 3.60), (.13, 3.66), (.20, 3.82), (.22, 4.0), (.10, 4.06)], (1, 1, 1), (0, 0, .55), 10); return m

def bench():
    m = M()
    for k in range(4): m.box(-.92, .92, .43, .465, -.22 + k * .115, -.13 + k * .115, OAK, .008)
    for k in range(3): m.box(-.92, .92, .56 + k * .125, .655 + k * .125, -.27 - k * .025, -.235 - k * .025, OAK, .008)
    for x in (-.8, 0, .8):
        m.pipe([(x, 0, .2), (x, .2, .15), (x, .43, .19), (x, .43, -.2), (x, .2, -.19), (x, 0, -.3)], .02, IRON, 5)
        m.pipe([(x, .43, -.2), (x, .70, -.27), (x, .95, -.33)], .018, IRON, 5)
    for x in (-.8, .8): m.pipe([(x, .43, .19), (x, .66, .17), (x, .66, -.24)], .018, IRON, 5)
    return m

def car():
    """A saloon of about 1937: narrow bonnet, separate wings, running boards, spare on her tail."""
    m = M()
    m.loft([(2.02, .30, .50, 1.00, .10, .03), (1.95, .33, .46, 1.08, .12, .04), (1.55, .37, .44, 1.12, .14, .05), (.72, .50, .42, 1.14, .14, .05), (.66, .66, .42, 1.16, .12, .05)], PAINT, 3)
    m.loft([(.70, .66, .40, 1.12, .10, .05), (.45, .70, .40, 1.17, .10, .05), (-.6, .72, .40, 1.17, .10, .05), (-1.45, .68, .42, 1.12, .16, .06), (-1.95, .52, .48, .92, .18, .08), (-2.05, .40, .54, .78, .12, .08)], PAINT, 3)
    # The glasshouse, and its roof.
    m.loft([(.62, .60, 1.06, 1.18, .05, .04), (.36, .62, 1.06, 1.56, .10, .09), (.1, .64, 1.06, 1.64, .16, .10), (-.7, .64, 1.06, 1.65, .18, .10), (-1.15, .61, 1.04, 1.56, .20, .11), (-1.55, .52, 1.00, 1.22, .14, .10)], PAINT, 3)
    for d in (1, -1):
        for z0, z1 in ((-.02, .34), (-.70, -.10), (-1.08, -.78)):
            m.face([(d * .655, 1.17, z0), (d * .655, 1.17, z1), (d * .592, 1.48, z1 - .06 * (z1 > .2)), (d * .592, 1.48, z0 + .06 * (z0 < -.9))], GLASS, out=(d, 0, 0))
        m.face([(d * .04, 1.20, .635), (d * .52, 1.20, .625), (d * .47, 1.49, .425), (d * .04, 1.50, .43)], GLASS, out=(0, 0, 1))
        for z in (-.06, -.74): m.box(d * .70, d * .735, .52, 1.12, z - .006, z + .006, BLACK, 0)
        m.box(d * .72, d * .76, .98, 1.0, -.22, -.12, CHROME, .004); m.box(d * .72, d * .76, .98, 1.0, .02, .12, CHROME, .004)
        m.wing(d * .52, d * .82, 1.38, .40, 8, 176, PAINT, .33); m.wing(d * .54, d * .82, -1.32, .40, 4, 186, PAINT, .33)
        m.box(d * .60, d * .84, .28, .33, -.92, .98, BLACK, .012)
        m.wheel(d * .68, 1.38, .33, .16); m.wheel(d * .68, -1.32, .33, .16)
        m.lampy(d * .47, .92, 1.75, .115)
        for z in range(6): m.box(d * .40, d * .47, .62, .92, .86 + z * .09, .89 + z * .09, BLACK, 0)
        m.box(d * .5, d * .62, .62, .67, -2.12, -2.06, RED, .01)
    m.face([(-.30, 1.24, -1.43), (-.27, 1.46, -1.24), (.27, 1.46, -1.24), (.30, 1.24, -1.43)], GLASS, out=(0, 0, -1))
    # The radiator: a shell of bright metal, dark behind its slats.
    m.box(-.29, .29, .48, 1.05, 2.0, 2.05, CHROME, .03, .04); m.box(-.24, .24, .53, .98, 2.045, 2.06, BLACK, 0, .03)
    for k in range(-3, 4): m.box(k * .065 - .008, k * .065 + .008, .54, .97, 2.055, 2.075, CHROME, 0)
    m.lathe([(.02, 0), (.03, .03), (.012, .08)], CHROME, (0, 1.05, 2.0), 6)
    for z, y in ((2.24, .40), (-2.22, .42)):
        m.pipe([(-.78, y, z - .07 * (1 if z > 0 else -1)), (-.5, y, z), (.5, y, z), (.78, y, z - .07 * (1 if z > 0 else -1))], .028, CHROME, 6)
        for x in (-.35, .35): m.rod((x, y, z), (x, y, z - .3 * (1 if z > 0 else -1)), .02, BLACK, 4)
    m.lathe([(.10, -.09), (.31, -.09), (.32, 0), (.31, .06), (.10, .06)], TYRE, (0, .82, -2.10), 14, 'z')
    m.box(-.2, .2, .40, .50, -2.24, -2.22, SOOT, .005)
    m.box(-.45, .45, .30, .42, -1.9, 1.9, SOOT, .01)
    return m

def chassis(m, z0, z1, hw=.42, y=.62):
    for d in (1, -1): m.box(d * hw, d * (hw + .08), y - .1, y + .1, z0, z1, SOOT, .01)
    for z in (z0 + .1, (z0 + z1) / 2, z1 - .1): m.box(-hw, hw, y - .06, y + .06, z - .05, z + .05, SOOT, 0)

def snout(m, c, z0, z1, hw, y0, y1, fr=RED):
    """Bonnet, radiator, lamps and front wings of a lorry of the thirties."""
    m.loft([(z1, hw * .72, y0, y1 - .06, .10, .04), (z1 - .08, hw * .76, y0, y1, .12, .05), (z0, hw, y0, y1 + .06, .12, .05)], c, 3)
    m.box(-hw * .62, hw * .62, y0 + .02, y1 - .10, z1, z1 + .05, CHROME if c == PAINT else SOOT, .025, .02)
    for k in range(-3, 4): m.box(k * hw * .16 - .012, k * hw * .16 + .012, y0 + .08, y1 - .16, z1 + .04, z1 + .07, SOOT if c == PAINT else STEEL, 0)
    for d in (1, -1):
        m.lampy(d * hw * 1.05, y1 - .28, z1 - .05, .13)
        for k in range(5): m.box(d * hw * .86, d * hw * .985, y0 + .22, y1 - .14, z0 + .14 + k * .11, z0 + .17 + k * .11, SOOT, 0)

def lorry():
    m = M()
    chassis(m, -3.5, 4.0)
    snout(m, PAINT, 2.75, 4.05, .52, .78, 1.52)
    m.loft([(2.95, .84, .82, 1.62, .10, .02), (2.72, .92, .82, 2.30, .16, .06), (2.4, .94, .82, 2.38, .18, .07), (1.55, .94, .82, 2.38, .16, .07)], PAINT, 3)
    for d in (1, -1):
        m.face([(d * .05, 1.66, 2.965), (d * .76, 1.66, 2.945), (d * .72, 2.16, 2.79), (d * .05, 2.16, 2.80)], GLASS, out=(0, 0, 1))
        m.face([(d * .952, 1.60, 1.78), (d * .952, 1.60, 2.55), (d * .915, 2.12, 2.48), (d * .915, 2.12, 1.78)], GLASS, out=(d, 0, 0))
        m.box(d * .93, d * .965, .9, 2.2, 1.68, 1.70, BLACK, 0); m.box(d * .94, d * .985, 1.42, 1.45, 1.80, 1.94, STEEL, .004)
        m.box(d * .75, d * 1.02, .50, .55, 1.7, 2.75, SOOT, .01)
        m.wing(d * .72, d * 1.06, 3.35, .56, 5, 178, SOOT, .46)
        m.wheel(d * .88, 3.35, .46, .20); m.wheel(d * .84, -2.05, .46, .36)
        m.wing(d * .62, d * 1.06, -2.05, .60, 25, 155, SOOT, .46)
    # A planked body with its sides pinned up, and a load under canvas on three hoops.
    m.box(-1.08, 1.08, .92, 1.04, -3.7, 1.40, WOOD, .015)
    for z in range(6): m.box(-1.0, 1.0, .82, .92, -3.5 + z * .92, -3.40 + z * .92, WOOD, 0)
    for d in (1, -1):
        for k in range(3): m.box(d * 1.03, d * 1.09, 1.05 + k * .19, 1.23 + k * .19, -3.7, 1.40, PAINT, .008)
        for z in (-3.6, -1.95, -.3, 1.3): m.box(d * 1.09, d * 1.12, .95, 1.66, z - .04, z + .04, SOOT, 0)
    for z in (-3.7, 1.36):
        for k in range(3): m.box(-1.03, 1.03, 1.05 + k * .19, 1.23 + k * .19, z, z + .05, PAINT, .008)
    secs = []
    for z, dy in ((-3.62, -.05), (-3.55, 0), (-2.8, -.07), (-2.0, 0), (-1.2, -.08), (-.4, 0), (.4, -.07), (1.2, 0), (1.3, -.05)): secs.append((z, 1.02 + dy * .3, 1.52, 2.52 + dy, .42, .06))
    m.loft(secs, CANVAS, 4)
    for z in (-2.8, -1.2, .4):
        for d in (1, -1): m.rod((d * 1.03, 1.9, z), (d * 1.11, 1.36, z), .01, OAK, 4)
    m.box(-1.0, 1.0, .58, .70, 4.12, 4.20, SOOT, .02); m.box(-.5, -.42, .56, .68, 3.9, 4.16, SOOT, .01); m.box(.42, .5, .56, .68, 3.9, 4.16, SOOT, .01); m.box(-.95, .95, .55, .62, -3.8, -3.74, SOOT, .01)
    m.box(.52, .80, .55, .85, .5, 1.2, SOOT, .04)
    return m

def bus():
    """A double-decker of the thirties: half cab, open stair platform at her tail."""
    m = M(); R = RED; CR = (.52, .45, .30)
    m.box(-1.14, 1.14, .42, .62, -4.45, 3.3, SOOT, .02)
    m.loft([(3.32, 1.14, .55, 2.45, .06, .01), (3.2, 1.18, .50, 2.45, .06, .01), (-3.4, 1.18, .50, 2.45, .06, .01), (-3.5, 1.18, .50, 2.45, .06, .01)], R, 2, False)
    m.box(-1.18, 1.18, .42, .52, -4.6, -3.45, SOOT, .02)
    m.box(-1.18, -1.12, .52, 2.45, -4.6, -3.45, R, .01); m.box(-1.18, .55, .52, 2.45, -4.62, -4.55, R, .01)
    for (a, b, c, d) in ((-.9, .6, -4.3, .2), (-.9, 1.1, -4.1, .2), (-.8, 1.6, -3.9, .2), (-.6, 2.1, -3.7, .2)): m.box(a, a + .8, b, b + .06, c, c + .3, STEEL, 0)
    m.rod((1.1, .52, -4.5), (1.1, 2.5, -4.5), .02, WHITE)
    m.loft([(3.62, 1.02, 2.42, 4.02, .14, .06), (3.45, 1.16, 2.40, 4.22, .22, .08), (3.0, 1.19, 2.40, 4.32, .26, .09), (-4.0, 1.19, 2.40, 4.32, .26, .09), (-4.5, 1.16, 2.40, 4.22, .24, .09), (-4.66, 1.04, 2.42, 4.02, .14, .06)], R, 3)
    for y in (2.40, 2.84): m.box(-1.205, 1.205, y, y + .07, -4.5, 3.4, CR, .01)
    m.loft([(3.3, 1.0, 4.27, 4.34, .03, .05), (-4.3, 1.0, 4.27, 4.34, .03, .05)], WHITE, 1, False)
    for d in (1, -1):
        for k in range(5):
            z = -3.25 + k * 1.28
            if z + 1.1 < 3.3: m.box(d * 1.17, d * 1.19, 1.42, 2.16, z, z + 1.14, GLASS, 0)
        for k in range(6): m.box(d * 1.155, d * 1.196, 3.06, 3.68, -4.2 + k * 1.26, -4.2 + k * 1.26 + 1.12, GLASS, 0)
        m.box(d * .06, d * .92, 3.02, 3.64, 3.575, 3.60, GLASS, 0); m.box(d * .1, d * .8, 3.05, 3.62, -4.63, -4.60, GLASS, 0)
        m.wheel(d * 1.0, -2.5, .50, .38, R); m.wheel(d * 1.02, 3.05, .50, .24, R)
        m.wing(d * .80, d * 1.16, 3.05, .60, 8, 172, SOOT, .5)
    # The driver's cab to one side of the engine.
    m.loft([(4.30, .50, .60, 1.34, .10, .02), (3.32, .56, .60, 1.40, .10, .02)], R, 3)
    m.box(.14, 1.12, .70, 1.45, 3.3, 4.12, R, .03); m.box(.14, 1.12, 1.45, 2.42, 3.3, 3.95, R, .03)
    m.box(.22, 1.05, 1.52, 2.10, 3.94, 3.965, GLASS, 0); m.box(1.10, 1.135, 1.5, 2.1, 3.45, 3.85, GLASS, 0)
    m.box(-.98, .04, 1.50, 2.14, 3.31, 3.335, GLASS, 0)
    m.box(-.36, .36, .62, 1.40, 4.28, 4.35, CHROME, .03); m.box(-.30, .30, .68, 1.32, 4.34, 4.36, BLACK, 0)
    for x in (-.62, .62): m.lampy(x, .98, 4.18, .13)
    m.box(-.6, .6, 2.50, 2.80, 3.60, 3.63, BLACK, 0); m.box(-.5, .5, 2.55, 2.75, 3.625, 3.635, WHITE, 0)
    m.box(-1.0, 1.0, .5, .58, 4.36, 4.42, SOOT, .015)
    for x in (-.4, .4): m.box(x - .05, x + .05, .46, .60, 3.2, 4.40, SOOT, .01)
    return m

def ambulance():
    m = M(); C = (.46, .43, .34); chassis(m, -2.4, 2.7, .38, .52)
    snout(m, C, 1.55, 2.72, .45, .60, 1.30)
    m.loft([(1.75, .80, .60, 1.38, .08, .02), (1.60, .86, .58, 1.95, .14, .05), (1.35, .92, .56, 2.12, .16, .05), (.7, .94, .56, 2.14, .16, .05)], C, 3)
    m.loft([(.72, .98, .56, 2.36, .12, .03), (.6, 1.0, .56, 2.42, .16, .04), (-2.5, 1.0, .56, 2.42, .16, .04), (-2.62, .97, .56, 2.36, .12, .03)], C, 3)
    for d in (1, -1):
        m.face([(d * .05, 1.42, 1.765), (d * .72, 1.42, 1.75), (d * .68, 1.84, 1.63), (d * .05, 1.84, 1.64)], GLASS, out=(0, 0, 1))
        m.box(d * .925, d * .945, 1.36, 1.88, .82, 1.42, GLASS, 0)
        # The cross on her side.
        m.box(d * 1.0, d * 1.006, 1.20, 2.10, -1.35, -.45, WHITE, 0); m.box(d * 1.006, d * 1.012, 1.52, 1.78, -1.28, -.52, RED, 0); m.box(d * 1.006, d * 1.012, 1.27, 2.03, -1.03, -.77, RED, 0)
        m.wheel(d * .82, 2.10, .38, .17); m.wheel(d * .84, -1.70, .38, .24)
        m.wing(d * .66, d * .96, 2.10, .47, 6, 176, BLACK, .38); m.wing(d * .68, d * 1.03, -1.70, .47, 12, 168, BLACK, .38)
        m.box(d * .1, d * .8, 1.45, 2.05, -2.64, -2.625, GLASS, 0); m.box(d * .72, d * .98, .40, .45, .3, 1.6, BLACK, .01)
    m.box(-.01, .01, .6, 2.3, -2.64, -2.63, BLACK, 0)
    m.box(-.8, .8, .42, .52, 2.85, 2.92, SOOT, .015)
    for x in (-.42, .42): m.box(x - .04, x + .04, .43, .53, 2.6, 2.88, SOOT, .01)
    m.lathe([(.05, 0), (.11, .02), (.09, .10), (.03, .15)], CHROME, (.0, 2.14, 1.3), 8)
    return m

def engine():
    m = M(); chassis(m, -3.5, 3.2, .42, .6)
    snout(m, RED, 2.1, 3.35, .50, .72, 1.45)
    m.loft([(2.32, .86, .74, 1.55, .08, .02), (2.14, .92, .72, 2.18, .14, .05), (1.9, .94, .72, 2.28, .16, .06), (.65, .94, .72, 2.28, .14, .06)], RED, 3)
    m.box(-.98, .98, .74, 1.62, -3.45, .66, RED, .04)
    for d in (1, -1):
        m.face([(d * .05, 1.60, 2.335), (d * .78, 1.60, 2.32), (d * .74, 2.04, 2.18), (d * .05, 2.04, 2.19)], GLASS, out=(0, 0, 1))
        m.box(d * .925, d * .95, 1.52, 2.02, .82, 1.95, GLASS, 0)
        for k in range(4): m.box(d * .98, d * .99, .88, 1.48, -3.3 + k * .98, -2.42 + k * .98, (.22, .016, .012), 0); m.box(d * .99, d * 1.01, 1.16, 1.20, -2.95 + k * .98, -2.8 + k * .98, CHROME, 0)
        m.wheel(d * .90, 2.72, .47, .20, RED); m.wheel(d * .88, -2.3, .47, .34, RED)
        m.wing(d * .72, d * 1.06, 2.72, .57, 6, 176, RED, .47); m.wing(d * .74, d * 1.06, -2.3, .57, 18, 162, RED, .47)
        m.box(d * .75, d * 1.02, .46, .52, -.9, 2.1, STEEL, .01)
        m.rod((d * .62, 1.66, .3), (d * .62, 1.66, -3.3), .05, WHITE)       # hose
        # The escape: a pair of trussed ladder strings on its gallows.
        m.box(d * .36, d * .42, 2.38, 2.52, -4.3, 2.4, OAK, .01); m.box(d * .26, d * .31, 2.54, 2.66, -3.9, 2.2, OAK, .01)
        m.rod((d * .5, 1.6, -2.9), (d * .5, 2.4, -2.9), .035, CHROME); m.rod((d * .5, 1.6, .2), (d * .5, 2.4, .2), .035, CHROME)
        m.lathe([(.30, -.04), (.36, -.03), (.36, .03), (.30, .04)], RED, (d * .48, 2.35, -4.2), 12, 'x')
    for k in range(17): m.rod((-.38, 2.45, -4.2 + k * .40), (.38, 2.45, -4.2 + k * .40), .016, OAK, 4)
    m.lathe([(.03, .16), (.06, .15), (.10, .06), (.15, 0)], (.42, .28, .08), (.55, 2.34, 1.9), 10)
    m.box(-1.0, 1.0, .50, .60, 3.45, 3.53, CHROME, .02)
    m.lathe([(.20, -.05), (.22, 0), (.20, .05)], CHROME, (0, 1.1, -3.5), 12, 'z')
    return m

def phone():
    m = M()
    m.box(-.50, .50, 0, .14, -.50, .50, SOOT, .02)
    for x in (-1, 1):
        for z in (-1, 1): m.box(x * .38, x * .48, .14, 2.22, z * .38, z * .48, RED, .015)
    m.box(-.48, .48, 2.10, 2.40, -.48, .48, RED, .02)
    for a, b in (((-.38, .38), 1), ((-.38, .38), -1)): m.box(a[0], a[1], 2.18, 2.32, b * .485, b * .495, WHITE, 0)
    m.box(-.44, .44, 2.40, 2.60, -.44, .44, RED, .07, .12, .12)
    for ax in range(4):
        ca, sa = [(1, 0), (0, 1), (-1, 0), (0, -1)][ax]
        def Q(u0, u1, y0, y1, d0, d1, c):
            p = [(ca * d - sa * u, sa * d + ca * u) for u in (u0, u1) for d in (d0, d1)]
            m.box(min(q[0] for q in p), max(q[0] for q in p), y0, y1, min(q[1] for q in p), max(q[1] for q in p), c, 0)
        Q(-.38, .38, .14, .42, .43, .46, RED); Q(-.38, .38, .42, 2.10, .425, .432, GLASS)
        for k in range(9): Q(-.38, .38, .42 + k * .21 - .012, .42 + k * .21 + .012, .43, .455, RED)
        for u in (-.24, .24): Q(u - .012, u + .012, .42, 2.10, .43, .455, RED)
    return m

def pillar():
    m = M(); m.lathe([(.30, 0), (.30, .16), (.26, .20), (.25, 1.26), (.28, 1.29), (.31, 1.34), (.31, 1.40), (.24, 1.50), (.10, 1.57), (.02, 1.58)], RED, n=16)
    m.lathe([(.305, 0), (.305, .15)], SOOT, n=16); m.box(-.12, .12, 1.12, 1.16, .20, .262, BLACK, 0); m.box(-.09, .09, .82, 1.02, .20, .258, WHITE, .004); m.box(-.16, .16, .30, .78, .19, .256, RED, .01); return m

def hydrant():
    m = M(); c = (.26, .03, .02); m.lathe([(.17, 0), (.17, .05), (.11, .08), (.11, .50), (.14, .52), (.14, .57), (.12, .60), (.09, .70), (.03, .75), (.03, .80)], c, n=12)
    for d in (1, -1): m.lathe([(.055, 0), (.055, .14), (.075, .14), (.075, .20), (.03, .22)][::d], c, (0, .42, 0), 8, 'x') if d > 0 else m.lathe([(.03, -.22), (.075, -.20), (.075, -.14), (.055, -.14), (.055, 0)], c, (0, .42, 0), 8, 'x')
    m.lathe([(.07, 0), (.07, .13), (.09, .13), (.09, .19), (.03, .21)], c, (0, .40, 0), 8, 'z'); return m

def crane():
    """A travelling quay crane of about 1930, all angle iron and rivets: portal, house, latticed jib."""
    m = M(); P = (.085, .095, .085); D = (.055, .06, .055)
    def lat(a, b, w, h, n, r, c=P, w2=None, h2=None):
        """A latticed girder from a to b, w broad and h deep, tapering to w2, h2."""
        A, B = Vector(a), Vector(b); d = (B - A).normalized(); u = Vector((1, 0, 0)) if abs(d.x) < .9 else Vector((0, 0, 1)); v = d.cross(u).normalized()
        w2 = w if w2 is None else w2; h2 = h if h2 is None else h2
        P4 = lambda t: [A + (B - A) * t + u * (sx * (w + (w2 - w) * t) / 2) + v * (sy * (h + (h2 - h) * t) / 2) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for k in range(4): m.rod(P4(0)[k], P4(1)[k], r, c, 4)
        for k in range(n):
            p, q = P4(k / n), P4((k + 1) / n)
            for i in range(4):
                j = (i + 1) % 4
                m.rod(p[i] if k % 2 else p[j], q[j] if k % 2 else q[i], r * .55, c, 4)
                m.rod(q[i], q[j], r * .55, c, 4)
    for x in (-1, 1):
        for z in (-1, 1):
            lat((x * 4.2, .9, z * 4.2), (x * 3.4, 10.6, z * 3.6), .75, .75, 8, .085, P, .95, .95)
            m.box(x * 4.2 - .32, x * 4.2 + .32, .25, .95, z * 4.2 - .95, z * 4.2 + .95, D, .05)
            for q in (-.5, .5): m.lathe([(.12, -.2), (.34, -.2), (.34, -.1), (.28, -.09), (.28, .09), (.34, .1), (.34, .2), (.12, .2)], STEEL, (x * 4.2, .34, z * 4.2 + q), 12, 'x')
        m.box(x * 3.4 - .35, x * 3.4 + .35, 10.4, 11.5, -4.4, 4.4, P, .03); m.box(x * 3.4 - .5, x * 3.4 + .5, 11.42, 11.5, -4.5, 4.5, D, 0)
        lat((x * 4.1, 1.6, -4.0), (x * 4.1, 1.6, 4.0), .4, .5, 10, .05)
        for q in range(9): m.box(x * 3.4 + x * .35, x * 3.4 + x * .42, 10.5, 11.4, -4.0 + q - .04, -4.0 + q + .04, P, 0)
    for z in (-3.9, 3.9): m.box(-3.6, 3.6, 10.5, 11.4, z - .3, z + .3, P, .03)
    m.box(-4.3, 4.3, 11.5, 11.62, -4.6, 4.6, WOOD, .02)
    for x in (-4.25, 4.25):
        for q in range(8): m.rod((x, 11.6, -4.5 + q * 1.285), (x, 12.65, -4.5 + q * 1.285), .025, P, 4)
        for y in (12.15, 12.65): m.rod((x, y, -4.5), (x, y, 4.5), .022, P, 4)
    for z in (-4.55,):
        for y in (12.15, 12.65): m.rod((-4.25, y, z), (4.25, y, z), .022, P, 4)
    m.lathe([(2.3, 11.62), (2.4, 11.7), (2.4, 12.0), (2.1, 12.05), (2.1, 12.35)], D, n=20)
    # The machinery house, in sheet and glass, a driver's cab at its fore end.
    H = (.17, .18, .155); m.box(-2.3, 2.3, 12.35, 12.6, -4.4, 2.8, D, .03); m.box(-2.1, 2.1, 12.6, 15.7, -4.2, 1.2, H, .04)
    for q in range(12):
        for x in (-1, 1): m.box(x * 2.1, x * 2.14, 12.7, 15.6, -4.1 + q * .46, -4.06 + q * .46, H, 0)
    for x in (-1, 1): m.face([(x * 2.35, 15.6, -4.45), (x * 2.35, 15.6, 1.4), (0, 16.7, 1.4), (0, 16.7, -4.45)], D, out=(0, 1, 0)); m.face([(x * 2.35, 15.6, -4.45), (x * 2.35, 15.6, 1.4), (0, 16.7, 1.4), (0, 16.7, -4.45)], D, out=(0, -1, 0))
    for z, s in ((-4.2, -1), (1.2, 1)): m.face([(-2.1, 15.7, z), (2.1, 15.7, z), (0, 16.65, z)], H, out=(0, 0, s))
    for x in (-1, 1):
        for q in range(3): m.box(x * 2.1, x * 2.15, 13.9, 15.0, -3.6 + q * 1.6, -2.5 + q * 1.6, GLASS, 0)
    m.box(.7, 2.2, 12.6, 14.9, 1.2, 2.9, H, .03); m.box(.8, 2.1, 13.5, 14.7, 2.89, 2.93, GLASS, 0); m.box(2.19, 2.23, 13.5, 14.7, 1.5, 2.7, GLASS, 0); m.box(.55, 2.35, 14.9, 15.0, 1.1, 3.1, D, .02)
    m.box(-1.9, 1.9, 12.7, 14.6, -5.3, -4.4, D, .06)
    # The jib, its strut and ties, the ropes and the hook.
    head = (0, 30.2, 30.2); foot = (0, 13.0, 2.8)
    lat(foot, head, 1.7, 1.3, 18, .075, P, .6, .5)
    apex = (0, 21.5, -1.6)
    for x in (-1, 1):
        m.rod((x * 1.5, 12.7, 1.0), (x * .35, 21.5, -1.6), .10, P, 4); m.rod((x * 1.5, 12.7, -4.0), (x * .35, 21.5, -1.6), .10, P, 4)
        m.rod((x * .35, 21.5, -1.6), (x * .25, 30.2, 30.0), .028, SOOT, 4); m.rod((x * .12, 21.5, -1.6), (x * .12, 30.4, 30.3), .018, SOOT, 4)
        m.rod((x * .12, 30.3, 30.5), (x * .12, 7.2, 30.5), .018, SOOT, 4)
    m.rod((-.6, 17.0, -.3), (.6, 17.0, -.3), .05, P, 4)
    m.lathe([(.12, -.4), (.45, -.38), (.45, -.3), (.38, -.28), (.38, .28), (.45, .3), (.45, .38), (.12, .4)], STEEL, (0, 30.35, 30.2), 14, 'x')
    m.lathe([(.25, -.2), (.34, -.18), (.34, .18), (.25, .2)], STEEL, (0, 21.6, -1.6), 12, 'x')
    m.box(-.24, .24, 6.4, 7.2, 30.3, 30.7, (.30, .20, .05), .06); m.pipe([(0, 6.4, 30.5), (0, 6.1, 30.5), (0, 5.85, 30.62), (0, 5.62, 30.5), (0, 5.72, 30.3)], .06, STEEL, 6)
    for q in range(26): m.rod((-4.25, 1.2 + q * .4, 3.35), (-4.25, 1.2 + q * .4, 3.75), .016, P, 4)
    for z in (3.35, 3.75): m.rod((-4.25, .9, z), (-4.25, 11.6, z), .025, P, 4)
    return m

def bollard():
    m = M(); m.lathe([(.42, 0), (.42, .06), (.30, .10), (.24, .22), (.22, .45), (.26, .56), (.40, .62), (.42, .70), (.34, .80), (.12, .86), (.02, .86)], IRON, n=14); return m

def kiosk():
    m = M(); G = (.035, .075, .05); n = 8; R = 1.35
    m.lathe([(R + .1, 0), (R + .1, .14), (R, .15)], STONE, n=n, smooth=False)
    for k in range(n):
        a = (k + .5) / n * math.tau; m.lathe([(.075, .14), (.06, .3), (.05, 2.3), (.08, 2.42)], G, (math.cos(a) * 0 + math.cos(k / n * math.tau) * R, 0, math.sin(k / n * math.tau) * R), 6)
    m.lathe([(R - .06, .14), (R - .06, .95), (R + .05, .97), (R + .05, 1.02), (R - .1, 1.03)], G, n=n, smooth=False)
    m.lathe([(R - .12, 1.0), (R - .12, 2.2)], GLASS, n=n, smooth=False); m.lathe([(R + .02, 2.15), (R + .02, 2.42)], G, n=n, smooth=False)
    for k in range(n):
        a = (k + .5) / n * math.tau; c = math.cos(math.pi / n) * (R - .09); u = (-math.sin(a), math.cos(a))
        for q in (-.22, .22):
            x, z = math.cos(a) * c + u[0] * q, math.sin(a) * c + u[1] * q
            col = [(.42, .38, .28), (.30, .10, .06), (.10, .14, .20), (.44, .33, .12)][(k * 2 + (q > 0)) % 4]
            m.box(x - .13 * abs(u[0]) - .015, x + .13 * abs(u[0]) + .015, 1.12, 1.5, z - .13 * abs(u[1]) - .015, z + .13 * abs(u[1]) + .015, col, 0)
    m.lathe([(R + .35, 2.40), (R + .38, 2.46), (R + .1, 2.62), (.75, 2.95), (.40, 3.05), (.42, 3.12), (.22, 3.32), (.05, 3.40), (.05, 3.55), (.01, 3.75)], (.045, .095, .07), n=n, smooth=False); return m

def fountain():
    m = M(); W = (.05, .075, .075)
    m.lathe([(5.8, 0), (5.8, .18), (5.5, .20), (5.4, .55), (5.65, .62), (5.65, .78), (5.55, .82), (5.15, .82), (5.05, .76), (5.05, .5), (.1, .5)], STONE, n=28, caps=False)
    m.lathe([(5.08, .60), (.02, .60)], W, n=28, caps=False)
    m.lathe([(1.0, .4), (1.0, .75), (.75, .85), (.42, 1.1), (.36, 1.5), (.50, 1.8), (.55, 1.95), (1.2, 2.12), (1.95, 2.42), (2.02, 2.52), (1.90, 2.54), (1.2, 2.36), (.3, 2.34), (.24, 2.6), (.30, 2.9), (.9, 3.1), (.95, 3.17), (.86, 3.18), (.2, 3.08), (.12, 3.5), (.2, 3.62), (.05, 3.85)], STONE, n=18)
    m.lathe([(1.88, 2.46), (.3, 2.46)], W, n=18, caps=False)
    for k in range(4):
        a = k / 4 * math.tau + .4; x, z = math.cos(a), math.sin(a); m.lathe([(.34, .5), (.30, .9), (.22, 1.1), (.24, 1.3), (.1, 1.5), (.02, 1.55)], STONE, (x * 3.3, 0, z * 3.3), 8)
    return m

def statue():
    """An officer of the last century on his plinth, a cloak over his shoulders and one hand on his sword."""
    m = M()
    for a, y0, y1 in ((2.1, 0, .22), (1.75, .22, .44), (1.4, .44, .66)): m.box(-a, a, y0, y1, -a, a, STONE, .03)
    m.box(-1.0, 1.0, .66, 1.0, -1.0, 1.0, STONE, .08); m.box(-.82, .82, 1.0, 3.0, -.82, .82, STONE, .02, .04, .04); m.box(-1.0, 1.0, 3.0, 3.35, -1.0, 1.0, STONE, .09)
    m.box(-.5, .5, 1.6, 2.2, .78, .83, BRONZE, .02)
    B = BRONZE; o = (0, 3.35, 0); m.box(-.42, .42, 3.35, 3.45, -.4, .4, B, .02)
    for x, z in ((-.14, .10), (.15, -.06)):
        m.lathe([(.115, 0), (.10, .10), (.09, .35), (.125, .62), (.105, .72), (.145, 1.05), (.16, 1.25)], B, (x, 3.45, z), 8); m.box(x - .08, x + .08, 3.45, 3.56, z - .1, z + .24, B, .03)
    m.lathe([(.27, 1.10), (.30, 1.25), (.235, 1.50), (.29, 1.80), (.33, 2.02), (.25, 2.14), (.11, 2.20), (.10, 2.30)], B, (0, 3.45, 0), 12, squash=.68)
    m.lathe([(.10, 2.24), (.135, 2.36), (.145, 2.48), (.12, 2.60), (.05, 2.66)], B, (0, 3.45, .02), 10); m.box(-.05, .05, 5.86, 5.93, .13, .20, B, .015)
    m.pipe([(.33, 5.42, 0), (.45, 5.05, .02), (.36, 4.78, .24)], .075, B, 7); m.pipe([(-.33, 5.42, 0), (-.46, 5.06, -.04), (-.40, 4.72, .16)], .075, B, 7)
    m.rod((.40, 4.90, .10), (.46, 3.55, -.42), .022, B); m.rod((.32, 4.80, .26), (.46, 4.80, .20), .02, B)
    rings = []
    for y, w, d in ((5.52, .30, .16), (5.30, .42, .27), (4.7, .47, .34), (4.0, .52, .42), (3.72, .55, .46)):
        rings.append([m.v(math.sin(a) * w, y + .03 * math.sin(a * 9), -.02 - math.cos(a) * d * (1 + .08 * math.sin(a * 11))) for a in [math.radians(-105 + 210 * k / 14) for k in range(15)]])
    m.skin(rings, B, True, False, False); m.skin([[m.bm.verts.new(v.co) for v in r] for r in rings[::-1]], B, True, False, False)
    return m

def bandstand():
    m = M(); W = (.42, .41, .35); n = 8; R = 4.6
    m.lathe([(5.1, 0), (5.1, .12), (4.95, .15), (4.95, .85), (5.12, .90), (5.12, 1.02), (.1, 1.04)], STONE, n=n, smooth=False)
    for k in range(n):
        a = k / n * math.tau; b = (k + 1) / n * math.tau; A = (math.cos(a) * R, math.sin(a) * R); C = (math.cos(b) * R, math.sin(b) * R)
        m.lathe([(.13, 1.03), (.13, 1.2), (.075, 1.3), (.06, 2.6), (.05, 3.9), (.10, 4.05), (.14, 4.15)], W, (A[0], 0, A[1]), 8)
        if k != 2:
            for y in (1.25, 1.95): m.rod((A[0], y, A[1]), (C[0], y, C[1]), .03, W, 5)
            for q in range(1, 12): t = q / 12; m.rod((A[0] + (C[0] - A[0]) * t, 1.25, A[1] + (C[1] - A[1]) * t), (A[0] + (C[0] - A[0]) * t, 1.95, A[1] + (C[1] - A[1]) * t), .012, W, 4)
        for P, Q in ((A, C), (C, A)):
            d = Vector((Q[0] - P[0], Q[1] - P[1])).normalized(); m.pipe([(P[0], 3.3, P[1]), (P[0] + d.x * .35, 3.8, P[1] + d.y * .35), (P[0] + d.x * .9, 4.1, P[1] + d.y * .9)], .022, W, 4)
    G = (.075, .11, .09)
    m.lathe([(5.0, 4.02), (5.35, 4.10), (5.35, 4.22), (4.6, 4.5), (3.2, 5.0), (1.7, 5.75), (.75, 6.15), (.55, 6.2), (.55, 6.6), (.7, 6.65), (.3, 7.05), (.06, 7.2), (.05, 7.5), (.01, 7.9)], G, n=n, smooth=False)
    for k in range(4): m.box(-1.0, 1.0, 0, .85 - k * .21, 4.9 + k * .3, 5.2 + k * .3, STONE, .02)
    return m

def busstop():
    m = M(); G = (.04, .07, .05)
    for x in (-1.55, 0, 1.55): m.box(x - .045, x + .045, 0, 2.3, -.74, -.65, G, .01)
    for x in (-1.55, 1.55): m.box(x - .04, x + .04, 0, 2.2, .28, .36, G, .01); m.box(x - .02, x + .02, .9, 2.05, -.64, .28, GLASS, 0); m.box(x - .025, x + .025, .2, .9, -.64, .28, G, .01)
    m.box(-1.5, 1.5, .2, .95, -.72, -.68, G, .01); m.box(-1.5, 1.5, .98, 2.1, -.71, -.69, GLASS, 0)
    m.loft([(-.95, 1.8, 2.26, 2.34, .03, .0), (.55, 1.8, 2.36, 2.44, .03, .0)], G, 1, False)
    for k in range(3): m.box(-1.35, 1.35, .45, .485, -.62 + k * .13, -.52 + k * .13, OAK, .006)
    for x in (-1.1, 0, 1.1): m.box(x - .02, x + .02, 0, .45, -.6, -.25, G, 0)
    m.lathe([(.10, 0), (.10, .05), (.035, .1), (.035, 2.75), (.05, 2.78), (.01, 2.84)], G, (2.25, 0, .3), 8); m.box(2.30, 2.72, 2.25, 2.7, .285, .315, RED, .008); m.box(2.33, 2.69, 2.42, 2.53, .28, .32, WHITE, 0); m.box(2.14, 2.36, 1.3, 1.65, .335, .36, WHITE, .005)
    return m

def hoarding():
    m = M()
    for x in (-2.9, -.95, .95, 2.9): m.box(x - .07, x + .07, 0, 4.4, -.18, -.06, WOOD, .01); m.rod((x, 3.0, -.12), (x, 0, -1.5), .05, WOOD, 4)
    for k in range(9): m.box(-3.15, 3.15, 1.15 + k * .36, 1.49 + k * .36, -.06, -.02, WOOD, .008)
    m.box(-3.25, 3.25, 4.38, 4.5, -.12, .10, OAK, .02); m.box(-3.25, 3.25, 1.05, 1.15, -.10, .08, OAK, .02)
    for x in (-3.2, 3.2): m.box(x - .06, x + .06, 1.1, 4.4, -.1, .08, OAK, .015)
    # Two bills pasted side by side: a sheet of colour, a band of lettering, a figure.
    for x0, x1, a in ((-3.0, -.08, PAINT), (.08, 3.0, WHITE)):
        m.box(x0, x1, 1.28, 4.26, -.02, -.008, a, 0)
        cx = (x0 + x1) / 2; ink = (.06, .05, .045) if a == PAINT else (.24, .03, .02)
        m.box(x0 + .2, x1 - .2, 3.70, 4.05, -.008, -.003, ink, 0); m.box(x0 + .35, x1 - .35, 1.5, 1.72, -.008, -.003, ink, 0)
        for k in range(8): m.box(x0 + .28 + k * .30, x0 + .44 + k * .30, 3.76, 3.99, -.003, 0, a, 0)
        m.lathe([(.01, -.007), (.52, -.006), (.01, -.002)], (.40, .33, .20) if a == PAINT else (.08, .10, .13), (cx, 2.75, 0), 20, 'z')
        m.box(cx - .75, cx + .75, 1.85, 2.4, -.006, -.002, ink, 0, .3)
    return m

def stall():
    m = M()
    for k in range(5): m.box(-1.45, 1.45, .88, .92, -.75 + k * .30, -.47 + k * .30, OAK, .008)
    for x in (-1.2, 1.2):
        for z in (-.6, .6): m.rod((x, 0, z * 1.05), (x, .88, z * .7), .035, WOOD, 4)
        m.rod((x, .35, -.6), (x, .35, .6), .025, WOOD, 4)
    for x in (-1.42, 1.42): m.rod((x, 0, -.72), (x, 2.42, -.72), .035, WOOD, 5); m.rod((x, 0, .74), (x, 2.05, .74), .035, WOOD, 5)
    F = [(.30, .10, .02), (.09, .15, .03), (.33, .04, .02), (.36, .26, .06), (.16, .10, .05)]
    for k in range(5):
        x = -1.38 + k * .56; m.box(x, x + .52, .92, 1.0, -.10, .70, OAK, .01)
        for i in range(4):
            for j in range(4): m.lathe([(.01, 0), (.058, .03), (.062, .07), (.03, .11), (.01, .12)], F[k], (x + .08 + i * .12, .97 + (.03 if (i + j) % 2 else 0), 0 + j * .19), 6)
    for k in range(8):
        x0, x1 = -1.6 + k * .4, -1.2 + k * .4; c = PAINT if k % 2 else WHITE
        rows = [(2.48, -.95), (2.34, -.1), (2.10, .98), (1.90, 1.0)]; sag = [0, .05, .02, 0]
        for (a, sa), (b, sb) in zip(zip(rows, sag), zip(rows[1:], sag[1:])):
            q = [(x0, a[0] - sa, a[1]), (x0, b[0] - sb, b[1]), (x1, b[0] - sb, b[1]), (x1, a[0] - sa, a[1])]; m.face(q, c); m.face(q[::-1], tuple(v * .6 for v in c))
    m.box(-1.3, -.7, 0, .42, -.3, .3, OAK, .015); m.box(.1, .7, 0, .36, .1, .6, OAK, .015); m.lathe([(.18, 0), (.22, .15), (.24, .4), (.2, .42)], CANVAS, (1.0, 0, 0), 8)
    return m

def goal():
    m = M()
    for x in (-3.66, 3.66): m.rod((x, 0, 0), (x, 2.5, 0), .06, WHITE, 8); m.rod((x, 0, -1.8), (x, 2.44, -.7), .025, STEEL, 5); m.rod((x, 2.44, -.7), (x, 2.44, 0), .025, STEEL, 5)
    m.rod((-3.72, 2.5, 0), (3.72, 2.5, 0), .06, WHITE, 8)
    N = (.36, .35, .31)
    for k in range(19): x = -3.6 + k * .4; m.pipe([(x, 2.45, 0), (x, 2.40, -.7), (x, .0, -1.8)], .006, N, 3)
    for k in range(8): t = k / 8; m.rod((-3.66, 2.4 * (1 - t), -.7 - 1.1 * t), (3.66, 2.4 * (1 - t), -.7 - 1.1 * t), .006, N, 3)
    return m

def flag():
    m = M(); m.rod((0, 0, 0), (0, 1.55, 0), .02, WHITE, 6)
    c = (.42, .30, .03); P = lambda t, y: (.03 * math.sin(t * 6), y - .03 * t, t * .5)
    for k in range(5):
        a, b = k / 5, (k + 1) / 5; q = [P(a, 1.15), P(b, 1.15), P(b, 1.5), P(a, 1.5)]; m.face(q, c, True); m.face(q[::-1], c, True)
    return m

def crates():
    m = M()
    def crate(x, y, z, w, h, d, c):
        m.box(x - w / 2 + .03, x + w / 2 - .03, y, y + h - .02, z - d / 2 + .03, z + d / 2 - .03, tuple(v * .75 for v in c), 0)
        n = max(3, round(h / .2))
        for k in range(n):
            a, b = y + k * h / n + .012, y + (k + 1) * h / n - .012
            for s in (1, -1): m.box(x - w / 2, x + w / 2, a, b, z + s * (d / 2 - .03), z + s * d / 2, c, .006); m.box(x + s * (w / 2 - .03), x + s * w / 2, a, b, z - d / 2 + .03, z + d / 2 - .03, c, .006)
        for s in (1, -1):
            for q in (1, -1): m.box(x + s * (w / 2 - .12), x + s * (w / 2), y, y + h, z + q * d / 2, z + q * (d / 2 + .025), c, .006)
        k = 5
        for i in range(k): m.box(x - w / 2, x + w / 2, y + h - .02, y + h + .015, z - d / 2 + i * d / k + .01, z - d / 2 + (i + 1) * d / k - .01, c, .006)
    crate(0, 0, 0, 1.6, 1.2, 1.2, OAK); crate(1.42, 0, .05, 1.1, .95, 1.0, (.20, .14, .085)); crate(-.05, 1.22, 0, 1.0, .82, .9, (.27, .19, .11)); crate(1.35, .97, .1, .7, .5, .6, (.10, .11, .06))
    for x, z, c in ((-1.35, .25, (.05, .06, .045)), (-1.25, -.5, RUST)):
        m.lathe([(.27, 0), (.29, 0), (.29, .03), (.275, .05), (.275, .28), (.29, .30), (.275, .32), (.275, .57), (.29, .59), (.275, .61), (.275, .84), (.29, .86), (.29, .89), (.27, .89), (.26, .86), (.02, .86)], c, (x, 0, z), 14)
    return m

def clock():
    m = M(); m.lathe([(.30, 0), (.30, .12), (.22, .18), (.18, .7), (.22, .74), (.22, .80), (.11, .9), (.075, 1.2), (.06, 3.2), (.13, 3.3), (.13, 3.36), (.06, 3.42)], IRON, n=10)
    m.lathe([(.36, -.16), (.50, -.15), (.52, -.10), (.52, .10), (.50, .15), (.36, .16)], IRON, (0, 3.92, 0), 20, 'z'); m.lathe([(.05, 4.42), (.09, 4.48), (.02, 4.62)], IRON, n=8)
    for s in (1, -1):
        m.lathe([(.44, .163 * s), (.01, .165 * s)][::s], WHITE, (0, 3.92, 0), 20, 'z', False)
        z = .172 * s
        for h in range(12):
            a = h / 12 * math.tau; m.box(math.sin(a) * .36 - .014, math.sin(a) * .36 + .014, 3.92 + math.cos(a) * .36 - .014, 3.92 + math.cos(a) * .36 + .014, z - .006, z + .006, BLACK, 0)
        m.rod((0, 3.92, z), (.19 * s, 4.05, z), .014, BLACK, 4); m.rod((0, 3.92, z), (-.10 * s, 4.23, z), .010, BLACK, 4)
    return m

ALL = [lamp, lampglass, bench, car, lorry, bus, ambulance, engine, phone, pillar, hydrant, crane, bollard, kiosk, fountain, statue, bandstand, busstop, hoarding, stall, goal, flag, crates, clock]

def finish(m, name, low=False):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 48; sc.cycles.device = 'CPU'
    w = bpy.data.worlds.new('w'); sc.world = w; w.light_settings.distance = 4 if name != 'crane' else 8
    # Whatever is shut all round is turned to face out; open sheets stand as they were wound.
    m.bm.faces.ensure_lookup_table(); seen = set(); shut = []
    for f0 in m.bm.faces:
        if f0 in seen: continue
        run = [f0]; seen.add(f0)
        for f in run:
            for e in f.edges:
                for g in e.link_faces:
                    if g not in seen: seen.add(g); run.append(g)
        if all(len(e.link_faces) == 2 for f in run for e in f.edges): shut.append(run)
    for run in shut: bmesh.ops.recalc_face_normals(m.bm, faces=run)
    me = bpy.data.meshes.new(name); m.bm.to_mesh(me); ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    # Edges sharper than this stay sharp.
    me.set_sharp_from_angle(angle=math.radians(38))
    ao = me.color_attributes.new('ao', 'FLOAT_COLOR', 'CORNER'); me.color_attributes.active_color = ao; me.color_attributes.render_color_index = me.color_attributes.find('ao')
    mat = bpy.data.materials.new('m'); mat.use_nodes = True; me.materials.append(mat)
    g = bpy.data.meshes.new('g'); g.from_pydata([(-60, -60, -.01), (60, -60, -.01), (60, 60, -.01), (-60, 60, -.01)], [], [(0, 1, 2, 3)]); sc.collection.objects.link(bpy.data.objects.new('g', g))
    for o in sc.objects: o.select_set(False)
    ob.select_set(True); bpy.context.view_layer.objects.active = ob
    if name != 'lampglass': bpy.ops.object.bake(type='AO', target='VERTEX_COLORS')
    me.calc_loop_triangles(); cn = me.corner_normals; C = me.color_attributes['c'].data; A = me.color_attributes['ao'].data
    idx = {}; P, N, K, F = [], [], [], []
    for t in me.loop_triangles:
        for l in t.loops:
            v = me.vertices[me.loops[l].vertex_index].co; n = cn[l].vector; c = C[l].color; a = 1 if name == 'lampglass' else .30 + .70 * A[l].color[0]
            key = (round(v.x * 500), round(v.z * 500), round(-v.y * 500), round(n.x * 127), round(n.z * 127), round(-n.y * 127), *[max(0, min(255, round(255 * math.sqrt(max(0, c[i] * a))))) for i in range(3)])
            if key not in idx:
                idx[key] = len(idx); P += key[:3]; N += key[3:6]; K += key[6:9]
            F.append(idx[key])
    return dict(p=P, n=N, c=K, f=F)

if __name__ == '__main__':
    out = sys.argv[1]; want = sys.argv[2].split(',') if len(sys.argv) > 2 else None; R = {}
    try: R = json.load(open(out)) if want else {}
    except FileNotFoundError: pass
    for fn in ALL:
        if want and fn.__name__ not in want: continue
        LOW = 0; R[fn.__name__] = finish(fn(), fn.__name__)
        LOW = {'crane': 1.3, 'lamp': .3, 'fountain': .5, 'bandstand': .5, 'crates': .5, 'stall': .35}.get(fn.__name__, .25)
        far = finish(fn(), fn.__name__)
        if len(far['f']) < .7 * len(R[fn.__name__]['f']): R[fn.__name__ + '_far'] = far
        print('  far', len(far['f']) // 3); print('PROP', fn.__name__, len(R[fn.__name__]['f']) // 3, len(R[fn.__name__]['p']) // 3, flush=True)
    json.dump(R, open(out, 'w'))
