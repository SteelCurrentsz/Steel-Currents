"""Steel Currents: Naval Battles. What the Imperial Navy's ships carry: her gunhouses, the light
guns, the tubes, the directors, the wireless sets, the bridge's gear. Off photographs of the time,
the US Navy's recognition plates of 1942 and published sizes. The same rules as usn_cruiser.py:
foot at the origin, laid along +Z, what trains in `b`, what elevates about (0, ty, tz) in `g`.
Outer shapes for a game: nothing inside them is drawn."""
from common import *
from kriegsmarine import seabee, boot, bag, plates_, slate, plated, joists, windscreen, voicepipes, stand_box, duckboard, jbox, grille, cradle, valve, extinguisher, hosecoil, phone, lamp_, speaker, scuttle_lid, cowl, tower_gear, wall_gear
from marine import rivets_
import usn_cruiser as us


def side_(o, sg): return o if sg > 0 else [(-x, z) for x, z in reversed(o)]


def rungs_(b, x, z, y0, y1, w=.34, out=(0, 0, -.13), step=.33, r=.014):
    """Rungs up a plate: x, z its face there."""
    v = y0
    while v < y1: b.tube([(x-w/2, v, z), (x-w/2+out[0], v, z+out[2]), (x+w/2+out[0], v, z+out[2]), (x+w/2, v, z)], r, 4, 'rail'); v += step


# ---- the 41 cm twin as rebuilt in 1936: the Nagato's and the Mutsu's --------------------------------------------------------------
# What the 41 cm house is: its foot's and its head's half outlines from her face aft, where its fittings stand, its barrel.
H41 = dict(ty=1.45, tz=2.3, H=2.95, gx=1.65, port=.82, roller=4.95, foot=[(3.35, 5.55), (5.35, 1.7), (5.5, -1.2), (4.55, -6.3), (4.2, -6.95)], head=[(2.95, 3.3), (4.45, 1.0), (4.6, -1.5), (3.95, -6.3), (3.7, -6.85)],
           straps=((0, (.32, .72)), (1, (.5,)), (2, (.2, .4, .6, .8))), sight=(0, .5), cap=(1, .5), slit=(2, .3), rungs=(2, .52), grab=2, door=2.55, hood=(2.65, 1.55), vents=((-1.1, 3.55, .3), (-3.2, 3.2, .26), (.6, 1.2, .22)), lid=-2.0,
           rail=[(4.3, .3), (4.42, -1.6), (4.1, -3.7), (3.75, -6.4)], butts=((.3, 3.9), (-3.0, 3.5), (-4.5, 3.5)), mid=1.3, aa=(-4.35, -.95, 3.85), rf=(-5.6, .78, 5.4), cap2=-5.3,
           gun=[(0, 1.6), (.62, 1.6), (.62, 3.3), (.575, 3.4), (.575, 5.6), (.5, 5.75), (.495, 7.7), (.43, 7.85), (.355, 11.2), (.305, 13.6), (.305, 13.75), (.35, 14.0), (.35, 14.2), (.33, 14.26), (.215, 14.26), (.205, 14.0), (.205, 13.0), (0, 13.0)],
           hoops=((3.36, .6), (5.68, .52), (7.78, .52)))
# The 36 cm twin of the Fusō class: smaller, rounder in the flanks, its rangefinder slung out behind it.
H36 = dict(ty=1.4, tz=1.75, H=2.65, gx=1.42, port=.72, roller=4.55, foot=[(2.75, 4.4), (4.45, 1.7), (4.95, -.2), (4.9, -2.2), (4.2, -4.1), (3.6, -4.7)], head=[(2.45, 2.85), (3.85, 1.05), (4.3, -.5), (4.25, -2.3), (3.7, -4.05), (3.2, -4.6)],
           straps=((0, (.35, .75)), (1, (.4,)), (2, (.3, .7)), (3, (.5,))), sight=(0, .52), cap=(1, .72), slit=(2, .5), rungs=(3, .25), grab=3, door=1.9, hood=(2.3, 1.15), vents=((-.6, 3.3, .28), (-2.6, 3.1, .25), (.45, .95, .2)), lid=-1.6,
           rail=[(3.7, .6), (4.12, -.8), (4.05, -2.4), (3.45, -4.0)], butts=((.2, 3.6), (-2.6, 3.7)), mid=1.0, aa=(-4.1, -.75, 3.6), rf=(-5.35, .32, 4.75), cap2=-3.6,
           gun=[(0, 1.3), (.56, 1.3), (.56, 2.7), (.52, 2.8), (.52, 4.8), (.455, 4.95), (.45, 6.6), (.4, 6.75), (.33, 10.2), (.275, 12.4), (.275, 12.55), (.315, 12.8), (.315, 13.0), (.295, 13.06), (.186, 13.06), (.178, 12.8), (.178, 12.0), (0, 12.0)],
           hoops=((2.76, .54), (4.88, .475), (6.68, .47)))

# The 46 cm triple of the Yamato class: the broadest house ever put to sea, its face laid far back, its flanks leaning in, the fifteen-metre rangefinder's ears out of its rear.
H46 = dict(ty=1.95, tz=3.2, H=4.05, gx=3.05, guns=(-3.05, 0, 3.05), port=.92, roller=6.75, foot=[(4.75, 7.05), (6.55, 3.2), (6.7, -1.6), (6.2, -7.2), (4.3, -10.4)], head=[(4.15, 4.9), (5.35, 2.4), (5.45, -1.8), (5.1, -7.0), (3.75, -10.1)],
           straps=((0, (.3, .72)), (1, (.33, .67)), (2, (.2, .4, .6, .8)), (3, (.5,))), sight=(1, .16), cap=(1, .5), slit=(2, .16), rungs=(2, .52), grab=2, door=2.6, hood=(4.35, 1.2), vents=((-2.4, 4.3, .34), (-5.4, 4.1, .34), (.3, 1.55, .26)), lid=-3.6,
           rail=[(5.1, 1.6), (5.2, -2.2), (4.95, -6.6), (3.6, -9.6)], butts=((1.6, 5.1), (-1.6, 5.2), (-4.8, 5.0), (-7.6, 4.6)), mid=2.2, aa=(-4.35, -.95, 3.85), rf=(-9.5, -.98, 7.85), cap2=-7.0,
           gun=[(0, 2.6), (.8, 2.6), (.8, 4.4), (.74, 4.55), (.74, 7.4), (.66, 7.6), (.65, 10.4), (.57, 10.6), (.48, 15.0), (.42, 18.0), (.42, 18.2), (.47, 18.45), (.47, 18.72), (.445, 18.8), (.24, 18.8), (.231, 18.5), (.231, 17.2), (0, 17.2)],
           hoops=((4.48, .78), (7.5, .71), (10.5, .63), (13.0, .535)))


def carve(p, V, F, cuts, mat='grey', inner='dark'):
    """A solid with openings cut right through its plate: V, F the solid, `cuts` the solids taken out of it. What it is cut to inside is `inner`."""
    import bpy
    def ob(n, V, F, k):
        me = bpy.data.meshes.new(n); me.from_pydata([tuple(v) for v in V], [], [tuple(f) for f in F]); [me.materials.append(m_) for m_ in ms]; me.polygons.foreach_set('material_index', [k]*len(F)); o = bpy.data.objects.new(n, me); bpy.context.scene.collection.objects.link(o); return o
    ms = [bpy.data.materials.new('carve0'), bpy.data.materials.new('carve1')]; A = ob('carve', V, F, 0); C = []
    import bmesh
    def out(o): bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    out(A)
    for v, f in cuts: c = ob('cut', v, f, 1); out(c); C.append(c); m = A.modifiers.new('c', 'BOOLEAN'); m.operation = 'DIFFERENCE'; m.solver = 'EXACT'; m.object = c
    me = bpy.data.meshes.new_from_object(A.evaluated_get(bpy.context.evaluated_depsgraph_get())); V_ = [tuple(v.co) for v in me.vertices]; fs = {0: [], 1: []}; [fs[q.material_index].append(tuple(q.vertices)) for q in me.polygons]
    bpy.data.meshes.remove(me); [bpy.data.objects.remove(o) for o in (A, *C)]; [bpy.data.materials.remove(m_) for m_ in ms]
    for k, mt in ((0, mat), (1, inner)): used = sorted({i for f in fs[k] for i in f}); at = {i: j for j, i in enumerate(used)}; p.add([V_[i] for i in used], [tuple(at[i] for i in f) for f in fs[k]], mt) if used else None


def strips_(f):
    """An end plate given as one many-sided face, its corners down one side and back up the other, as plates across her."""
    k = f.index(min(f)); f = list(f[k:])+list(f[:k]); n = len(f); up = f[1] == f[0]+1; f = f if up else [f[0]]+f[1:][::-1]
    q = [(f[i], f[i+1], f[n-2-i], f[n-1-i]) for i in range(n//2-1)]; return q if up else [e[::-1] for e in q]


def collar_(g, gun, z, x, ty, tz, out=.01, half=.06, seg=34):
    """A hoop shrunk on where one tube of a gun ends on the next, solid down to the tube."""
    at_ = lambda u: next(lerp(a[0], c[0], (u-a[1])/((c[1]-a[1]) or 1)) for a, c in zip(gun[1:], gun[2:]) if a[1] <= u <= c[1]+1e-6); r0, r1 = at_(z-half), at_(z+half); R0 = max(r0, r1)+out; h = half
    g.lathe([(r0-.01, z-h), (R0-out*.45, z-h*.89), (R0, z-h*.73), (R0, z+h*.73), (R0-out*.45, z+h*.89), (r1-.01, z+h)], x, ty, tz, 'z', seg, 'grey')


def bag_(g, x, ty, tz, z0, z1, r0, r1, N=34, deep=.035, seg=34):
    """A blast bag on a barrel, from r0 wide in the port to r1 where it is lashed: canvas in pleats, two lashings at its collar."""
    pr = [(lerp(r0, r1, (i/N)**.8)-(deep if i % 4 in (1, 2) and 1 < i < N-2 else 0), lerp(z0, z1, i/N)) for i in range(N+1)]; g.lathe([(0, z0)]+pr+[(r1-.06, z1+.03)], x, ty, tz, 'z', seg, 'canvas')
    for d in (.06, .2): g.ring(r1+.01*(d < .1), .22*r1**.0*deep/.35, x, ty, tz+z1-d*(z1-z0)/1.6, 'z', seg, 5, 'dark')


def notch(S, e=43.0, gap=.1):
    """How far back over her roof a gun port runs, for the barrel to stand clear of the edge at its highest."""
    ty, tz, H, zh = S['ty'], S['tz'], S['H'], S['head'][0][1]; r = max(q[0] for q in S['gun'])+gap; a = math.radians(e); y = H-.055*max(0, zh+1.5); return min(zh-.12, tz+(y-ty-r/math.cos(a))/math.tan(a))


def gunhouse(b, g, S, rf=False, aa=False):
    """A broad house of flat plates leaning inward, widest over her roller path, drawn in to her face and to her rear, the face laid
    well back, the roof falling a little forward; `rf`: the ten-metre rangefinder's armoured arm across her rear."""
    from fine import bend
    ty, tz, H, foot, head = (S[k] for k in ('ty', 'tz', 'H', 'foot', 'head')); GX = S.get('guns') or (-S['gx'], S['gx']); Zf, Zh = foot[0][1], head[0][1]; Xf = foot[0][0]; R_ = S['roller']
    top = lambda z: H-.055*max(0, z+1.5)
    def ring(t, o=0.0, roof=False):
        q = [(lerp(a[0], c[0], t)-o, lerp(a[1], c[1], t)-(o if a[1] > 0 else -o)) for a, c in zip(foot, head)]
        return [(x, top(z)*t if not roof else top(z)+roof, z) for x, z in q+[(-x, z) for x, z in reversed(q)]]
    w_ = S['port']; zn = notch(S, S.get('high', 43.0)); h_ = P('house'); h_.loft([ring(.03, .1), ring(.03), ring(.5), ring(.97), ring(1, .07, .02), ring(1, .9, .05)], 'grey')
    nr = 2*len(foot); h_.F = [q for f in h_.F for q in ([f] if len(f) < nr else strips_(f))]; h_.M = [h_.M[0]]*len(h_.F)            # foot and roof in strips across her, each flat
    s = math.atan2(Zf-Zh, top(Zh)); LF = top(Zh)/math.cos(s); yl = .35*math.cos(s); zi = tz+.1; cut_ = [(Zf+1, yl), (Zf+1, H+1), (zn, H+1), (zn, top(zn)-.16), (zi, top(zn)-.16), (zi, yl)]; n_ = len(cut_)
    carve(b, h_.V, h_.F, [([(x+e*w_, y, z) for e in (-1, 1) for z, y in cut_], [tuple(range(n_)), tuple(range(2*n_-1, n_-1, -1))]+[(i, n_+i, n_+(i+1) % n_, (i+1) % n_) for i in range(n_)]) for x in GX])      # her ports, cut through her face and the edge of her roof
    b.lathe([(0, -.08), (R_, -.08), (R_, .06), (R_-.15, .12), (0, .12)], ax='y', seg=72, mat='grey'); b.ring(R_+.02, .03, 0, 0, 0, 'y', 72, 5, 'grey')
    b.tube([(x*1.002, y+.05, z) for x, y, z in ring(.03)], .035, 5, 'grey', closed=True); b.tube(ring(.985, -.01), .032, 5, 'grey')
    for q in (-1, 1):                                                                                          # the angles down her corners
        for a, c in zip(foot, head): b.tube([(q*lerp(a[0], c[0], t)*1.002, top(c[1])*t, lerp(a[1], c[1], t)) for t in (.03, .97)], .03, 5, 'grey')
    # her face: w along it, v metres up it
    F = lambda x, v, o=0.0: (x, v*math.cos(s)+o*math.sin(s), Zf-v*math.sin(s)+o*math.cos(s))
    up = lambda x, t, o=0.0: F(x, .35+t*(LF-.35), o) if t <= 1 else (x, lerp(top(Zh), top(zn), t-1)+o, lerp(Zh, zn, t-1)+o*.3*(2-t))                                                                     # up a port and back over the roof
    edges_ = [-(foot[0][0]-.42)]+[e for x in GX for e in (x-w_-.04, x+w_+.04)]+[foot[0][0]-.42]
    for u, v in zip(edges_[::2], edges_[1::2]):
        if v-u > .25: b.tube([F(u, LF*.985, .01), F(v, LF*.985, .01)], .032, 5, 'grey'); b.beam(F(u+.02, LF-.2, .03), F(v-.02, LF-.2, .03), .06, .12, 'grey')
    for x in GX:
        w = w_; wf = w+.045; fr = [(x-wf, top(zn)+.025, zn), up(x-wf, 1, .035), F(x-wf, .35, .03), F(x+wf, .35, .03), up(x+wf, 1, .035), (x+wf, top(zn)+.025, zn)]; b.tube(bend(fr, .05, 2), .05, 7, 'grey', closed=True)
        n, m = 22, 16; rows = []                                                                               # the canvas in the port, laced to its frame: it hangs a little in, in shallow folds, and runs back over the notch in the roof
        for j_ in range(n+1):
            t = 2*j_/n; rows.append([up(x+(w-.015)*k, t, -.035-.05*(1-k*k)*(1+.55*math.cos(17*t+1.2*k))*min(1, 6*t, 6*(2-t))) for k in [2*i_/m-1 for i_ in range(m+1)]])
        b.add([p for r_ in rows for p in r_], [(j_*(m+1)+i_, j_*(m+1)+i_+1, (j_+1)*(m+1)+i_+1, (j_+1)*(m+1)+i_) for j_ in range(n) for i_ in range(m)], 'canvas')
        for k in range(9): [b.cube(.05, .06, .04, *up(x+q*wf, .06+.92*k/8, .075), 'dark', RX(-s)) for q in (-1, 1)]                                                                       # the clips of its lacing
        # the blast bag on the barrel, that goes up with it: pleated, strapped at its collar
        rb = max(q_[0] for q_ in S['gun']); z1 = S['hoops'][0][0]-.42; bag_(g, x, ty, tz, z1-min(1.9, z1*.62), z1, w*.965, rb+.05)
    for q in (-1, 1):                                                                                          # rungs up her face outboard of the guns, an eyebrow over the ports
        free = head[0][0]-GX[-1]-w_; xr = q*(head[0][0]+GX[-1]+w_)/2 if free > .5 else q*(GX[-1]+GX[-2])/2 if len(GX) > 2 else 0        # beside her guns where there is room, else between them
        for k in range(8): v = .3+.36*k; (b.tube([F(xr-.16, v, 0), F(xr-.16, v, .13), F(xr+.16, v, .13), F(xr+.16, v, 0)], .016, 4, 'rail') if v < LF-.1 and (xr or q > 0) else 0)
    [rivets_(b, F(-Xf+.35, v, .012), F(Xf-.35, v, .012), 26, 'z', .022) for v in (.14,)]
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'
        # a place on her side: along it from corner i to i+1, t up it
        def on(i, u, t, o=0.0):
            P_ = lambda R, u: [lerp(R[i][k], R[i+1][k], u) for k in (0, 1)]; a, c = P_(foot, u), P_(head, u)
            e = [lerp(foot[i+1][k]-foot[i][k], head[i+1][k]-head[i][k], t) for k in (0, 1)]; l = math.hypot(*e); n = (-e[1]/l, e[0]/l); d = (a[0]-c[0])*n[0]+(a[1]-c[1])*n[1]
            return T(q*lerp(a[0], c[0], t), top(c[1])*t, lerp(a[1], c[1], t)) @ RY(q*math.atan2(n[0], n[1])) @ RX(-math.atan2(d, top(c[1])))
        for i, us_ in S['straps']:                                       # straps over the butts of her plates, their rivets
            for u in us_:
                with b.at(on(i, u, .5)): b.cube(.22, H*.86, .035, 0, 0, .004, 'grey'); [b.lathe([(.022, .018), (.018, .034), (0, .038)], e, -H*.4+H*.8*k/9, 0, 'z', 5, 'grey') for k in range(10) for e in (-.07, .07)]
        with b.at(on(*S['sight'], .62)): b.box(.72, .5, .2, 0, 0, .06, .04, 'grey'); b.cube(.46, .22, .03, 0, .02, .17, 'black'); b.cube(.82, .05, .26, 0, .3, .1, 'grey')              # the layer's port under its brow
        with b.at(on(*S['cap'], .52)): b.lathe([(.3, 0), (.3, .12), (.24, .18), (0, .19)], ax='z', seg=22, mat='grey'); b.lathe([(.15, .191), (0, .192)], ax='z', seg=16, mat='glass'); [b.lathe([(.024, .12), (0, .14)], .27*math.cos(a), .27*math.sin(a), 0, 'z', 5, 'grey') for a in [2*pi*k/8 for k in range(8)]]
        with b.at(on(*S['slit'], .66)): b.box(.5, .36, .14, 0, 0, .05, .03, 'grey'); b.cube(.3, .15, .03, 0, 0, .125, 'black'); b.cube(.58, .04, .2, 0, .22, .08, 'grey')
        with b.at(on(*S['rungs'], .5)):
            for k in range(8): v = -H*.42+.35*k; b.tube([(-.18, v, 0), (-.18, v, .15), (.18, v, .15), (.18, v, 0)], .017, 4, 'rail')
        for t in (.3, .74):
            P_ = [on(S['grab'], u, t) @ Vector((0, 0, o)) for u, o in ((.06, 0), (.08, .12), (.44, .12), (.46, 0))]; b.tube([tuple(p) for p in P_], .018, 5, 'rail'); P_ = [on(S['grab'], u, t) @ Vector((0, 0, o)) for u, o in ((.6, 0), (.62, .12), (.94, .12), (.96, 0))]; b.tube([tuple(p) for p in P_], .018, 5, 'rail')
        yb_ = H+S['rf'][1]-.7 if rf and S['rf'][1] < .6 else 99                                            # behind: her doors, and louvres between them, under her rangefinder's arm where it lies low
        zb = foot[-1][1]+.03; b.push(T(q*S['door'], .32, zb) @ RY(pi)); b.door(0, 0, 0, 'z+', .72, 1.5); b.pop(); b.push(T(q*.95, min(H*.525, yb_-.48), zb) @ RY(pi)); b.box(1.1, .8, .16, 0, 0, .05, .03, 'grey'); [b.cube(.96, .035, .05, 0, -.3+.1*k, .14, 'dark') for k in range(7)]; b.pop()
        if S['door']-1.86 > .3:                                                                              # behind her too: straps on the butts, a cable's run, the lamp over the door
            x_ = q*(1.14+S['door'])/2; b.push(T(x_, H*.48, zb-.02) @ RY(pi)); b.cube(.2, H*.84, .035, 0, 0, .012, 'grey'); [b.lathe([(.022, .026), (.018, .042), (0, .046)], e, -H*.39+H*.78*k/9, 0, 'z', 5, 'grey') for k in range(10) for e in (-.06, .06)]; b.pop()
        b.push(T(q*S['door'], 0, zb) @ RY(pi)); (b.tube(bend([(-.52, .1, .05), (-.52, 1.98, .05), (-.2, 2.16, .05), (0, 2.16, .05)], .08, 3), .018, 6, 'grey'), b.lathe([(.075, 0), (.075, .05), (.06, .08), (.06, .15), (.04, .18), (0, .19)], 0, 2.16, .03, 'z', 14, 'grey')) if yb_ > 2.3 else b.tube([(-.52, .1, .05), (-.52, yb_+.1, .05)], .018, 6, 'grey'); [b.cube(.07, .03, .05, -.52, v, .04, 'dark') for v in (.4, .95, 1.5)]; b.pop()
        for a, c in zip(head, head[1:]):                                                                      # the rivets round the edge of her roof, the eyes she is lifted by
            L_ = math.hypot(c[0]-a[0], c[1]-a[1]); k_ = lambda e: (q*(e[0]-.17), top(e[1])+.03, e[1]-(.16 if e is head[0] else -.16 if e is head[-1] else 0)); rivets_(b, k_(a), k_(c), max(3, int(L_/.24)), 'y', .02)
        for x, z in ((head[1][0]-.55, head[1][1]-.1), (head[-2][0]-.6, head[-2][1]+.5)): b.box(.3, .03, .2, q*x, top(z)+.03, z, .008, 'grey'); b.tube([(q*x-.08*math.cos(a_)*1.0, top(z)+.04+.13*math.sin(a_), z) for a_ in [pi*k/8 for k in range(9)]], .024, 6, 'grey')
        # on her roof: the sighting hood over each gun, ventilators, hatches, a handrail along her edge
        x, z = q*S['hood'][0], S['hood'][1]; b.box(.95, .5, 1.15, x, top(z)+.2, z, .07, 'grey'); b.cube(.62, .18, .03, x, top(z)+.27, z+.59, 'glass'); b.cube(.78, .05, .2, x, top(z)+.42, z+.62, 'grey'); b.cube(.03, .16, .5, x+q*.485, top(z)+.27, z+.1, 'glass')
        for z, x, r in S['vents'][2 if aa else 0:]: b.lathe([(r*.78, 0), (r*.78, .3), (r, .34), (r, .5), (r*.72, .6), (0, .62)], q*x, top(z)+.02, z, 'y', 18, 'grey')
        z = S['lid'] if not aa else .1; b.box(1.1, .1, 1.1, q*1.7, top(z)+.03, z, .03, 'grey'); b.box(.95, .13, .95, q*1.7, top(z)+.11, z, .04, 'grey'); [b.box(.07, .05, .16, q*1.7+u*.5, top(z)+.12, z+v*.3, .012, 'dark') for u in (-1, 1) for v in (-1, 1)]; b.cyl(.03, .66, q*1.7, top(z)+.17, z-.5, 'x', 8, .005, 'dark'); b.handwheel(.15, q*1.7, top(z)+.22, z, ax='y', mat='dark', knob=False)
        b.rail([(q*x, top(z), z) for x, z in S['rail'][:3 if rf else None]], .8, 2, 1.5)
    for z, w in S['butts']: b.box(2*w, .04, .3, 0, top(z)+.05, z, .01, 'grey', RX(.05)); [rivets_(b, (-w+.2, top(z+e)+.07, z+e), (w-.2, top(z+e)+.07, z+e), 18, 'y', .022) for e in (-.1, .1)]
    b.box(.8, .42, .9, 0, top(S['mid'])+.18, S['mid'], .06, 'grey'); b.cube(.5, .16, .03, 0, top(S['mid'])+.24, S['mid']+.46, 'glass'); b.cube(.66, .05, .18, 0, top(S['mid'])+.37, S['mid']+.49, 'grey')
    b.push(T(0, 0, foot[-1][1]+.03) @ RY(pi)); [b.tube([(-.2, v, -.02), (-.2, v, .15), (.2, v, .15), (.2, v, -.02)], .017, 5, 'rail') for v in [.4+.34*k for k in range(int((min(H, H+S['rf'][1]-.4 if rf and S['rf'][1] < .6 else H)-.75)/.34)+1)]]; b.pop()                       # rungs up her back
    if aa:                                                                                                    # the light guns' stand over her roof: a plate on low beams, its screen
        a0, a1, aw = S['aa']; o = [(aw-.55, a0), (aw, a0+.45), (aw, a1-.55), (aw-.55, a1)]; full = mirror(o); y = H+.42; b.prism(full, y-.05, y, 'dark'); [b.beam((-aw+.45, H+.2, z), (aw-.45, H+.2, z), .16, .36, 'grey') for z in (a0+.45, (a0+a1)/2, a1-.45)]
        for q in (-1, 1): w = side_(o, q); shield(b, w, y-.05, y+.62, every=.9)
        shield(b, [(aw-.55, a1), (.55-aw, a1)], y-.05, y+.62, every=.9)
    if rf:                                                                                                    # the long armoured box of her rangefinder, its hoods at the ends, the shutters before the glasses
        z, y, lr = S['rf']; low = y < .6; y += H; b.box(2*lr-1.1, 1.36, 1.72, 0, y, z, .1, 'grey'); (b.box(5.6, .5, .9, 0, H-.34, foot[-1][1]-.1, .05, 'grey') if low else b.box(3.2, .3, 2.1, 0, H+.12, z, .05, 'grey'))
        for q in (-1, 1):
            b.box(1.3, 1.62, 1.98, q*(lr-.55), y, z, .09, 'grey'); b.box(.9, .72, .1, q*(lr-.55), y+.05, z+1.0, .03, 'grey'); b.cube(.68, .5, .03, q*(lr-.55), y+.05, z+1.06, 'glass'); b.cube(1.0, .06, .3, q*(lr-.55), y+.46, z+1.1, 'grey'); b.push(T(q*(lr+.1), y, z) @ RY(q*pi/2))
            b.box(1.6, 1.24, .06, 0, 0, .02, .02, 'grey'); [b.lathe([(.026, .05), (.022, .068), (0, .072)], u, v, 0, 'z', 6, 'grey') for u, v in [(-.72+.24*k, e) for k in range(7) for e in (-.55, .55)]+[(e, -.33+.22*k) for k in range(4) for e in (-.72, .72)]]; b.lathe([(.3, .05), (.3, .1), (.27, .12), (.1, .12), (.08, .15), (0, .15)], 0, -.02, 0, 'z', 24, 'grey')                # its end cover, bolted on, the glass's cap in it
            [b.tube(bend([(u-.12, v, .05), (u-.12, v, .15), (u+.12, v, .15), (u+.12, v, .05)], .03, 2), .014, 5, 'rail') for u in (-.5, .5) for v in (.32, -.36)]; b.pop()
            b.cyl(.035, .84, q*(lr-.55), y+.47, z+1.02, 'x', 10, .005, 'dark'); [b.box(.07, .5, .05, q*(lr-.55)+e*.4, y+.05, z+1.05, .012, 'grey') for e in (-1, 1)]                           # the shutter's hinge and guides
            b.push(T(q*(lr-.55), y, z-1.0) @ RY(pi)); b.box(.7, .95, .05, 0, -.05, .015, .015, 'grey'); [b.lathe([(.022, .04), (.018, .056), (0, .06)], u*.29, -.05+v*.42, 0, 'z', 6, 'grey') for u in (-1, 0, 1) for v in (-1, 1)]; b.cube(.05, .2, .05, .2, -.05, .06, 'rail'); b.pop()
            for x in [2.25]+([(3.07+lr-1.2)/2] if lr-4.27 > .7 else []): b.push(T(q*x, y, z-.87) @ RY(pi)); b.box(.62, .5, .04, 0, -.1, .01, .012, 'grey'); [b.lathe([(.02, .03), (.016, .044), (0, .047)], u*.26, -.1+v*.2, 0, 'z', 6, 'grey') for u in (-1, 1) for v in (-1, 1)]; b.pop()
            for v in (-.55, .55): rivets_(b, (q*.3, y+v, z-.875), (q*(lr-1.3), y+v, z-.875), 22, '-z', .02)
            for x in (1.5, 3.0): b.box(.14, 1.42, 1.8, q*x, y, z, .03, 'grey')
            b.side([(foot[-1][1]+.1, H-1.5), (foot[-1][1]+.1, y-.6), (z-.62, y-.6)] if low else [(z-.8, H), (z+.8, H), (z+.62, y-.6), (z-.62, y-.6)], .16, q*(2.6 if low else 3.4), mat='grey'); b.tube([(q*.6, y+.68, z-.6), (q*.6, y+.86, z-.6), (q*(lr-1.3), y+.86, z-.6), (q*(lr-1.3), y+.68, z-.6)], .02, 5, 'rail')
            rivets_(b, (q*1.62, y+.5, z+.862), (q*(lr-1.3), y+.5, z+.862), 14, 'z', .02); rivets_(b, (q*1.62, y-.5, z+.862), (q*(lr-1.3), y-.5, z+.862), 14, 'z', .02)
        b.box(1.0, .5, .7, 0, y+.9, z, .05, 'grey'); b.cube(.7, .2, .03, 0, y+.95, z+.36, 'glass')
    else:
        zc = S['cap2']; b.box(1.5, .5, 1.5, 0, H+.24, zc, .06, 'grey'); b.cube(1.1, .2, .03, 0, H+.3, zc+.76, 'glass'); b.lathe([(.36, 0), (.36, .25), (.28, .33), (0, .35)], 0, H+.48, zc-.1, 'y', 20, 'grey')
    for x in GX:                                                                                             # her barrels: the jacket, the chase, the hoop at the muzzle
        g.lathe(S['gun'], x, ty, tz, 'z', 34, 'grey')
        for z, r in S['hoops']:                                                                              # a hoop shrunk on where one tube ends on the next: solid down to the tube
            collar_(g, S['gun'], z, x, ty, tz)
    return ty, tz


def turret41(b, g, rf=False, aa=False): return gunhouse(b, g, H41, rf, aa)
def turret46(b, g): return gunhouse(b, g, H46, True)
def turret41r(b, g): return turret41(b, g, True)
def turret41a(b, g): return turret41(b, g, True, True)
def turret36(b, g): return gunhouse(b, g, H36)
def turret36r(b, g): return gunhouse(b, g, H36, True)
def turret36a(b, g): return gunhouse(b, g, H36, True, True)


# ---- the 14 cm single in her casemates ---------------------------------------------------------------------------------------------
def case14(b, g, R=1.24, H=2.72, ty=1.42, y0=.62, y1=2.36, w=.33, gun=None, hoops=((1.38, .19), (2.23, .19))):
    """The gun's drum that turns in its opening in her side: a half-round of plate, its slot, the canvas in it, the long slim gun."""
    tz = .35
    d_ = P('drum'); d_.lathe([(0, .02), (R-.06, .02), (R-.06, .1), (R, .12), (R, H-.1), (R-.05, H-.04), (0, H-.04)], ax='y', seg=44, mat='grey')
    c_ = [(y0, .55), (y0, R+1), (y1, R+1), (y1, .55)]; carve(b, d_.V, d_.F, [([(e*w, y, z) for e in (-1, 1) for y, z in c_], [(0, 1, 2, 3), (7, 6, 5, 4)]+[(i, 4+i, 4+(i+1) % 4, (i+1) % 4) for i in range(4)])])                      # its slot, cut right in
    for y in (.2, H-.18): b.ring(R+.012, .035, 0, y, 0, 'y', 44, 5, 'grey')
    for a in (-1.35, -.72, .72, 1.35): b.push(RY(a)); b.box(.16, H-.44, .03, 0, H/2, R+.004, .008, 'grey'); [b.lathe([(.018, 0), (0, .016)], e, .36+.25*k, R+.018, 'z', 5, 'grey') for k in range(min(9, int((H-.6)/.25)+1)) for e in (-.045, .045)]; b.pop()
    f = lambda x: math.sqrt(R*R-x*x)
    for q in (-1, 1): b.box(.07, y1-y0+.12, .13, q*(w+.03), (y0+y1)/2, f(w)+.02, .015, 'grey')
    b.box(2*w+.2, .07, .16, 0, y1+.05, R-.01, .015, 'grey'); b.box(2*w+.2, .07, .16, 0, y0-.05, R-.01, .015, 'grey')
    rows = []; n, m = 14, 12
    for j in range(n+1):
        t = j/n; rows.append([((w-.005)*k, lerp(y0+.01, y1-.01, t), f(w)-.03-.03*(1-k*k)*(1+.6*math.cos(15*t+k))) for k in [2*i/m-1 for i in range(m+1)]])
    b.add([p for r in rows for p in r], [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(n) for i in range(m)], 'canvas')
    for q in (-1, 1): b.push(RY(q*.44)); b.box(.26, .2, .06, 0, ty+.3, R+.01, .015, 'grey'); b.cube(.16, .08, .02, 0, ty+.3, R+.045, 'black'); b.cube(.3, .03, .1, 0, ty+.43, R+.04, 'grey'); b.pop()              # the layer's and the trainer's slits
    gun = gun or [(0, .7), (.2, .7), (.2, 1.35), (.18, 1.4), (.18, 2.2), (.155, 2.26), (.14, 3.6), (.112, 5.2), (.112, 5.3), (.135, 5.42), (.135, 5.56), (.125, 5.6), (.073, 5.6), (.07, 5.4), (.07, 4.8), (0, 4.8)]; g.lathe(gun, 0, ty, tz, 'z', 24, 'grey'); rb = max(q[0] for q in gun)
    for z, r in hoops: collar_(g, gun, z, 0, ty, tz, .014, .05, 24)
    zb = R-tz; bag_(g, 0, ty, tz, zb-.32, min(zb+.42, hoops[0][0]-.08), min(w*.93, rb+.12), rb+.02, 22, .014, 24)
    return ty, tz


def case15(b, g):
    """The old 15.2 cm of the Fusōs, in a drum the like of it, taller, the gun half a metre longer."""
    return case14(b, g, 1.34, 2.86, 1.5, .64, 2.5, .36, [(0, .8), (.225, .8), (.225, 1.45), (.2, 1.5), (.2, 2.5), (.172, 2.56), (.155, 4.0), (.122, 5.7), (.122, 5.8), (.147, 5.93), (.147, 6.08), (.136, 6.12), (.079, 6.12), (.076, 5.9), (.076, 5.2), (0, 5.2)])


def case20(b, g):
    """The 20 cm of the Akagi's quarters: a drum broader than any other casemate's, a thick jacketed gun."""
    r = case14(b, g, 1.78, 2.72, 1.42, .52, 2.42, .46, [(0, .9), (.4, .9), (.4, 2.05), (.365, 2.12), (.365, 3.2), (.32, 3.3), (.3, 5.0), (.235, 6.75), (.235, 6.9), (.27, 7.06), (.27, 7.3), (.25, 7.36), (.112, 7.36), (.106, 7.1), (.106, 6.4), (0, 6.4)], ((2.08, .385), (3.25, .345), (5.0, .305)))
    for q in (-1, 1): b.push(RY(q*1.02)); [b.tube([(-.17, v, 1.79), (-.17, v, 1.91), (.17, v, 1.91), (.17, v, 1.79)], .015, 4, 'rail') for v in (.5, .86, 1.22, 1.58, 1.94)]; b.pop()
    b.box(1.5, .1, .34, 0, 2.6, 1.78, .02, 'grey'); return r


# ---- the 12.7 cm Type 89 twin -----------------------------------------------------------------------------------------------------------
def hood_(b, W, prof, slots, i0, i1, back=.32, bev=.14, edge=.03):
    """A shield bent from plate round its guns: `prof` its outline from the side as (z, y), from the foot of its face over the top and down its back; it stands from
    x = -W to W, its corners eased by `bev`; slots [(x, half width)] are open up its face from outline point i0 to i1, dark `back` behind it."""
    n = len(prof); cz, cy = sum(z for z, y in prof)/n, sum(y for z, y in prof)/n
    def inn(d):
        o = []
        for i, (z, y) in enumerate(prof):
            a, c = prof[max(0, i-1)], prof[min(n-1, i+1)]; dz, dy = c[0]-a[0], c[1]-a[1]; l = math.hypot(dz, dy) or 1; o.append((z-dy/l*d, max(min(prof[0][1], prof[-1][1]), y+dz/l*d)))
        return o
    S1, R = inn(bev), inn(back); xs = [-W+bev]; cuts = sorted(slots)
    def strip(x0, p0, x1, p1, idx, mat='grey', flip=False):
        V = [(x0, y, z) for z, y in p0]+[(x1, y, z) for z, y in p1]; F = [(i, i+1, n+i+1, n+i) for i in idx]; b.add(V, [f[::-1] if flip else f for f in F], mat)
    al = range(n-1); seg = [i for i in al if not i0 <= i < i1]; x = -W+bev
    for c, h in cuts:
        strip(x, prof, c-h, prof, al, flip=True); strip(c-h, prof, c+h, prof, seg, flip=True); strip(c-h, R, c+h, R, range(i0, i1), 'black', True)
        for e, q in ((c-h, 1), (c+h, -1)): V = [(e, y, z) for z, y in prof[i0:i1+1]]+[(e, y, z) for z, y in R[i0:i1+1]]; m = i1-i0+1; b.add(V, [(i, i+1, m+i+1, m+i) if q < 0 else (i, m+i, m+i+1, i+1) for i in range(m-1)], 'grey'); b.tube([(e, y, z) for z, y in prof[i0:i1+1]], edge, 5, 'grey')
        for i in (i0, i1): b.tube([(c-h, prof[i][1], prof[i][0]), (c+h, prof[i][1], prof[i][0])], edge, 5, 'grey'); b.add([(c-h, prof[i][1], prof[i][0]), (c+h, prof[i][1], prof[i][0]), (c+h, R[i][1], R[i][0]), (c-h, R[i][1], R[i][0])], [(0, 1, 2, 3) if i == i0 else (3, 2, 1, 0)], 'grey')
        x = c+h
    strip(x, prof, W-bev, prof, al, flip=True)
    for q in (-1, 1): strip(q*(W-bev), prof, q*W, S1, al, flip=q > 0); V = [(q*W, y, z) for z, y in S1]; b.add(V, [tuple(range(n)) if q < 0 else tuple(range(n))[::-1]], 'grey'); b.tube([(q*(W-bev*.3), y, z) for z, y in inn(bev*.3)], .02, 5, 'grey')
    return S1


def arc_(z, y, r, a0, a1, n): return [(z+r*math.cos(lerp(a0, a1, i/n)), y+r*math.sin(lerp(a0, a1, i/n))) for i in range(n+1)]


def apron(g, x, h, ty, tz, r, a0, a1, n=12, mat='grey'):
    """The round plate a gun carries in its slot."""
    A_ = [lerp(a0, a1, i/n) for i in range(n+1)]; g.add([(x+e*h, ty+r*math.sin(a), tz+r*math.cos(a)) for a in A_ for e in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], mat)
    for e in (-1, 1): g.add([(x+e*h, ty, tz)]+[(x+e*h, ty+r*math.sin(a), tz+r*math.cos(a)) for a in A_], [((0, i+1, i+2) if e < 0 else (0, i+2, i+1)) for i in range(n)], mat)


def twin127s(b, g):
    """The 12.7 cm twin in the round blast shield it had on the Yamato class: a drum lying across the mounting, flat in the sides, two slots up its face, its back shut with doors."""
    ty, tz = 1.95, 0.0; W, ft = 1.95, .3
    b.lathe([(0, 0), (1.75, 0), (1.75, .08), (1.62, .13), (1.62, .26), (0, .26)], ax='y', seg=48, mat='grey'); b.bolts(30, 1.69, 0, .08, 0, r=.022)
    pr = [(1.55, ft), (1.86, .95)]+arc_(0, ty-.25, 2.02, -.32, 2.25, 20)+[(-1.95, 2.3), (-2.05, ft)]; b.prism([(-W, -2.03), (-W, 1.52), (W, 1.52), (W, -2.03)], ft-.07, ft, 'dark')
    S1 = hood_(b, W, pr, [(-.5, .26), (.5, .26)], 3, 15, .3, .16); [b.tube([(q*W*.995, y, z) for z, y in S1], .018, 5, 'grey') for q in (-1, 1)]
    for i in (5, 10, 14, 18): z, y = pr[i]; b.tube([(-W+.17, y, z), (-.8, y, z)], .012, 4, 'grey'); b.tube([(W-.17, y, z), (.8, y, z)], .012, 4, 'grey')
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'; b.push(T(q*W, 0, 0) @ RY(q*pi/2)); b.box(.62, .5, .08, 0, 2.35, .02, .02, 'grey'); b.cube(.44, .26, .02, 0, 2.35, .07, 'black'); b.cube(.72, .04, .2, 0, 2.66, .1, 'grey'); b.door(q*.95, ft+.06, .0, 'z+', .66, 1.5)
        b.box(.5, .36, .06, -q*.95, 1.15, .02, .015, 'grey'); [b.cube(.42, .025, .03, -q*.95, 1.02+.09*k, .055, 'dark') for k in range(4)]; b.pop()
        rivets_(b, (q*(W+.004), .5, -1.75), (q*(W+.004), .5, -1.3), 4, X, .018); rivets_(b, (q*(W+.004), ft+.12, .1), (q*(W+.004), ft+.12, 1.35), 9, X, .018); rivets_(b, (q*(W+.004), 1.95, -1.7), (q*(W+.004), 3.0, -1.2), 9, X, .018)
        for k in range(8): a = .2+.2*k; y, z = ty-.25+2.03*math.sin(a), 2.03*math.cos(a); y2, z2 = ty-.25+2.16*math.sin(a), 2.16*math.cos(a); b.tube([(q*1.38-.17, y, z), (q*1.38-.17, y2, z2), (q*1.38+.17, y2, z2), (q*1.38+.17, y, z)], .015, 4, 'rail')
        b.push(T(q*.85, ft+.05, -2.02) @ RY(pi)); b.door(0, 0, 0, 'z+', .72, 1.5); b.pop(); b.tube([(q*1.5, 2.2, -2.0), (q*1.5, 2.2, -2.14), (q*.3, 2.2, -2.14), (q*.3, 2.2, -2.0)], .018, 5, 'rail')
        b.lathe([(.2, 0), (.2, .22), (.28, .26), (.28, .4), (.18, .46), (0, .47)], q*1.2, ty-.25+1.86, -.75, 'y', 16, 'grey')
    b.box(.7, .22, .7, 0, ty+1.8, -.1, .05, 'grey'); b.cube(.46, .1, .02, 0, ty+1.82, .26, 'glass')
    for x in (-.5, .5):
        apron(g, x, .235, ty, tz, 1.83, -.55, 1.15); g.box(.4, .4, .3, x, ty, tz+1.72, .06, 'grey')
        g.lathe([(0, 1.7), (.2, 1.7), (.2, 1.95), (.155, 2.0), (.15, 2.4), (.128, 2.46), (.115, 3.4), (.096, 4.45), (.108, 4.52), (.108, 4.68), (.098, 4.72), (.0655, 4.72), (.0635, 4.5), (.0635, 3.9), (0, 3.9)], x, ty, tz, 'z', 20, 'gun')
    return ty, tz


def triple25s(b, g):
    """The 25 mm triple in its own round blast shield, open behind, the layer's hood on its shoulder."""
    ty, tz = 1.42, .05; W, ft = 1.42, .3
    b.lathe([(0, 0), (1.1, 0), (1.1, .06), (1.0, .1), (1.0, .24), (0, .24)], ax='y', seg=36, mat='grey'); b.bolts(20, 1.05, 0, .06, 0, r=.018); b.prism([(-W, -1.35), (-W, 1.2), (W, 1.2), (W, -1.35)], ft-.06, ft, 'dark')
    pr = [(1.2, ft), (1.42, .85)]+arc_(0, ty-.2, 1.48, -.22, 2.3, 16)+[(-1.32, 1.7), (-1.38, ft)]
    S1 = hood_(b, W, pr, [(-.27, .1), (0, .1), (.27, .1)], 3, 13, .24, .12, .018); [b.tube([(q*W*.995, y, z) for z, y in S1], .014, 5, 'grey') for q in (-1, 1)]
    for i in (5, 9, 13, 16): z, y = pr[i]; b.tube([(-W+.13, y, z), (-.42, y, z)], .01, 4, 'grey'); b.tube([(W-.13, y, z), (.42, y, z)], .01, 4, 'grey')
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'; b.push(T(q*W, 0, 0) @ RY(q*pi/2)); b.box(.4, .32, .06, 0, 1.75, .015, .015, 'grey'); b.cube(.28, .17, .02, 0, 1.75, .05, 'black'); b.cube(.48, .03, .14, 0, 1.95, .07, 'grey'); b.door(q*.5, ft+.05, 0, 'z+', .55, 1.15); b.pop(); rivets_(b, (q*(W+.004), ft+.1, .2), (q*(W+.004), ft+.1, 1.05), 7, X, .016)
        z, y = .45, ty+1.0; b.box(.46, .34, .56, q*.98, y+.16, z, .06, 'grey'); b.cube(.32, .14, .02, q*.98, y+.22, z+.29, 'glass'); b.tube([(q*.9, 1.5, -1.36), (q*.9, 1.5, -1.48), (-q*.0, 1.5, -1.48)], .015, 5, 'rail')
        for k in range(5): a = .1+.24*k; y, z = ty-.2+1.49*math.sin(a), 1.49*math.cos(a); y2, z2 = ty-.2+1.6*math.sin(a), 1.6*math.cos(a); b.tube([(q*1.1-.14, y, z), (q*1.1-.14, y2, z2), (q*1.1+.14, y2, z2), (q*1.1+.14, y, z)], .012, 4, 'rail')
    b.push(T(0, ft+.05, -1.38) @ RY(pi)); b.door(0, 0, 0, 'z+', .7, 1.2); b.pop()
    for x in (-.27, 0, .27):
        apron(g, x, .088, ty, tz, 1.26, -.45, 1.3, 10, 'dark'); g.lathe([(0, 1.1), (.05, 1.1)]+[(r, 1.2+.06*k+d) for k in range(5) for r, d in ((.05, 0), (.05, .026), (.032, .03), (.032, .056))]+[(.03, 1.5), (.026, 1.7), (.03, 1.72), (.05, 1.9), (.044, 1.9), (.0125, 1.78), (0, 1.78)], x, ty, tz, 'z', 10, 'gun')
    return ty, tz


def turret155(b, g, rf=True):
    """The 15.5 cm triple, once the Mogami's: a house with its face bent round the guns, plumb sides, ladders between the slots, and the eight-metre rangefinder boxed across its roof."""
    ty, tz = 1.75, .95; W, H = 3.3, 3.25
    b.lathe([(0, -.08), (2.95, -.08), (2.95, .08), (2.8, .14), (0, .14)], ax='y', seg=60, mat='grey'); b.ring(2.97, .028, 0, 0, 0, 'y', 60, 5, 'grey')
    pr = [(3.0, .14), (3.52, .75)]+arc_(tz, ty-.35, 2.62, -.2, 1.35, 16)+[(1.0, H+.42), (-3.4, H+.36), (-5.0, H-.1), (-5.35, H-.5), (-5.35, .5), (-4.9, .14)]
    S1 = hood_(b, W, pr, [(-1.62, .36), (0, .36), (1.62, .36)], 3, 16, .42, .1, .035); b.prism([(-W+.1, -4.9), (-W+.1, 3.0), (W-.1, 3.0), (W-.1, -4.9)], .1, .15, 'grey')
    [b.tube([(q*W*.998, y, z) for z, y in S1], .025, 5, 'grey') for q in (-1, 1)]
    for x in (-2.45, -.81, .81, 2.45):                                                   # rungs up her face between the guns, a joint of the plates each side of them
        for k in range(10): a = -.12+.145*k; r0, r1 = 2.62, 2.76; b.tube([(x+e*.17, ty-.35+r*math.sin(a), tz+r*math.cos(a)) for e, r in ((-1, r0), (-1, r1), (1, r1), (1, r0))], .015, 4, 'rail')
    for i in (4, 9, 14): z, y = pr[i]; [b.tube([(x0, y, z), (x1, y, z)], .012, 4, 'grey') for x0, x1 in ((-W+.12, -2.05), (-1.2, -.42), (.42, 1.2), (2.05, W-.12))]
    for z, y in ((-1.4, H+.395), (-3.4, H+.37)): b.box(2*W-.3, .035, .26, 0, y+.02, z, .01, 'grey'); [rivets_(b, (-W+.3, y+.04, z+e), (W-.3, y+.04, z+e), 18, 'y', .02) for e in (-.08, .08)]
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'; b.push(T(q*W, 0, 0) @ RY(q*pi/2))                    # her side: along it q*(-z), its door, the layer's hood, joints and rivets, louvres
        b.door(q*2.6, .3, 0, 'z+', .72, 1.6); b.box(.7, .5, .3, -q*2.05, 2.1, .1, .05, 'grey'); b.cube(.46, .2, .02, -q*2.05, 2.14, .26, 'black'); b.cube(.82, .05, .3, -q*2.05, 2.4, .16, 'grey'); b.box(.95, .7, .1, q*4.1, 1.6, .03, .02, 'grey'); [b.cube(.82, .03, .04, q*4.1, 1.33+.09*k, .1, 'dark') for k in range(7)]
        for u in (-.9, 1.5, 3.4): b.cube(.18, 2.75, .03, q*u, 1.75, .004, 'grey'); [b.lathe([(.02, .015), (.014, .03), (0, .034)], q*u+e, .45+.28*k, 0, 'z', 5, 'grey') for k in range(10) for e in (-.055, .055)]
        for k in range(9): v = .4+.33*k; b.tube([(q*.3-.17, v, 0), (q*.3-.17, v, .13), (q*.3+.17, v, .13), (q*.3+.17, v, 0)], .016, 4, 'rail')
        b.pop(); b.tube([(q*(W+.01), 1.35, -3.9), (q*(W+.12), 1.35, -3.9), (q*(W+.12), 1.35, -2.95), (q*(W+.01), 1.35, -2.95)], .016, 5, 'rail')
        b.push(T(q*1.7, .55, -5.36) @ RY(pi)); b.door(0, 0, 0, 'z+', .72, 1.55); b.pop(); b.rail([(q*3.05, H+.37, -2.6), (q*3.05, H+.32, -3.6), (q*2.9, H-.05, -4.9)], .8, 2, 1.3)
        b.lathe([(.24, 0), (.24, .28), (.33, .32), (.33, .48), (.22, .56), (0, .58)], q*2.5, H+.36, -4.0+.3, 'y', 18, 'grey')
    b.rail([(-2.9, H-.05, -4.9), (2.9, H-.05, -4.9)], .8, 2, 1.3); b.box(1.0, .14, 1.0, -.2, H+.45, .1, .04, 'grey'); b.handwheel(.14, -.2, H+.56, .1, ax='y', mat='dark', knob=False)
    # the rangefinder over all: a long flat box on a saddle, its ears hollow at the ends
    if rf:
        y, z, lr = H+1.18, -1.5, 4.55; b.box(6.4, 1.5, 1.95, 0, y, z, .09, 'grey'); b.box(5.4, .5, 2.3, 0, H+.5, z, .05, 'grey')
        for q in (-1, 1):
            x = q*(lr-.72); b.box(1.44, 1.62, 1.75, x, y, z, .06, 'grey'); b.box(1.1, 1.18, .1, x, y, z+.86, .03, 'grey'); b.cube(.88, .94, .02, x, y, z+.92, 'black'); b.cube(.5, .4, .02, x, y, z+.94, 'glass'); b.cube(1.3, .06, .34, x, y+.72, z+1.0, 'grey'); b.cube(.02, 1.3, 1.4, q*(lr+.005), y, z, 'dark')
            for u in (.9, 2.2): b.box(.14, 1.56, 2.02, q*u, y, z, .03, 'grey')
            rivets_(b, (q*1.05, y+.6, z+.98), (q*2.9, y+.6, z+.98), 10, 'z', .02); rivets_(b, (q*1.05, y-.6, z+.98), (q*2.9, y-.6, z+.98), 10, 'z', .02); b.tube([(q*.3, y+.75, z), (q*.3, y+.92, z), (q*2.9, y+.92, z), (q*2.9, y+.75, z)], .02, 5, 'rail'); b.side([(z-2.0, H+.4), (z-.9, H+.4), (z-.9, y+.2)], .12, q*2.2, mat='grey')
        b.box(.9, .45, .8, 0, y+.92, z, .05, 'grey'); b.cube(.62, .18, .02, 0, y+.96, z+.41, 'glass')
    else:                                                                                # without it: the trainer's hoods, the plates' laps, a mushroom
        for q in (-1, 1): b.box(.8, .42, .9, q*1.9, H+.6, .1, .05, 'grey'); b.cube(.56, .18, .02, q*1.9, H+.62, .56, 'glass'); b.box(.75, .1, .75, q*1.7, H+.44, -2.6, .03, 'grey'); b.lathe([(.05, 0), (.05, .1), (0, .1)], q*1.7, H+.48, -2.6, 'y', 10, 'dark')
        b.lathe([(.42, 0), (.42, .1), (.34, .14), (.34, .5), (.46, .56), (.46, .72), (.3, .82), (0, .84)], 0, H+.38, -1.5, 'y', 26, 'grey')
    for x in (-1.62, 0, 1.62):                                                           # her barrels, each with the round plate that shuts its slot and a canvas collar
        apron(g, x, .285, ty, tz, 1.84, -.62, .95, 14, 'grey'); g.lathe([(.25, 1.9), (.27, 2.1), (.33, 2.22), (.36, 2.36), (.33, 2.52), (.27, 2.66), (.25, 2.7), (0, 2.7)], x, ty, tz, 'z', 20, 'canvas')
        g.lathe([(0, 1.82), (.22, 1.82), (.22, 3.5), (.19, 3.56), (.175, 5.0), (.13, 7.1), (.13, 7.16), (.15, 7.26), (.15, 7.42), (.138, 7.46), (.0925, 7.46), (.09, 7.2), (.09, 6.6), (0, 6.6)], x, ty, tz, 'z', 22, 'grey'); g.ring(.205, .02, x, ty, tz+3.53, 'z', 22, 4, 'grey')
    return ty, tz


def turret155p(b, g): return turret155(b, g, False)


def roof_stay(b, H):
    """The stay of three poles on a high turret's roof that carried her aerials and trained with it."""
    top = (.0, 9.6, .55)
    for p in ((-1.35, H+.4, 1.1), (1.35, H+.4, 1.1), (0, H+.4, -.3)): b.tube([p, tuple(lerp(p[k], top[k], .97) for k in range(3))], .05, 8, 'grey'); b.lathe([(.13, 0), (.13, .04), (.07, .1)], *p, 'y', 12, 'grey')
    at = lambda q, v: (q*1.35*(1-(v-H-.4)/5.95), v, lerp(1.1, .55, (v-H-.4)/5.95)); ab = lambda v: (0, v, lerp(-.3, .55, (v-H-.4)/5.95))
    for v in (5.0, 6.6): b.rod(at(-1, v), at(1, v), .03, 6, 'grey'); [b.rod(at(q, v), ab(v), .03, 6, 'grey') for q in (-1, 1)]
    [b.rod(at(q, 5.0), at(-q, 6.6), .024, 5, 'grey') for q in (-1, 1)]; b.tube([(0, 9.3, .55), (0, 11.0, .55)], .035, 7, 'grey'); b.lathe([(.05, 0), (.08, .04), (.08, .12), (0, .16)], 0, 10.98, .55, 'y', 10, 'dark')


def turret155m(b, g): r = turret155(b, g); roof_stay(b, 3.25); return r


def twin127(b, g):
    """Two guns in one cradle behind a shield that wraps round the front of them: flat plates under a rounded shoulder, a wide slot up
    the middle, its back and most of its roof open over the loaders."""
    ty, tz = 1.95, -.05; W = 1.62; w = .74; ft = .32
    b.lathe([(0, 0), (1.62, 0), (1.62, .08), (1.5, .13), (1.5, .24), (0, .24)], ax='y', seg=48, mat='grey'); b.bolts(30, 1.56, 0, .08, 0, r=.022); b.lathe([(.85, .22), (.72, .7), (.6, 1.4), (0, 1.4)], ax='y', seg=26, mat='grey')
    b.prism(mirror([(1.05, -2.15), (W-.05, -1.7), (W-.05, 1.3), (1.2, 1.72)]), ft-.06, ft, 'dark'); b.tube([(x, ft-.03, z) for x, z in mirror([(1.05, -2.15), (W-.05, -1.7), (W-.05, 1.3), (1.2, 1.72)])], .03, 5, 'grey', closed=True)
    # her shield's half profile from the open rear round to the slot, at three heights and over the shoulder
    P0 = [(W, -1.0), (W, .95), (1.42, 1.45), (1.12, 1.72), (w, 1.78)]
    lv = [(ft, 1.0, 0), (1.5, 1.0, 0), (2.25, .985, -.08), (2.62, .93, -.32), (2.82, .82, -.75)]
    for q in (-1, 1):
        G = [[(q*(w+(x-w)*k), y, z+dz*(1 if z > 0 else .0)) for x, z in P0] for y, k, dz in lv]; V = [p for r in G for p in r]; n = len(P0); Fc = [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(len(G)-1) for i in range(n-1)]; Fc = Fc if q < 0 else [f[::-1] for f in Fc]
        b.add(V, Fc, 'grey'); I = [(x-q*.035, y-(.02 if y > 2.5 else 0), z-.035) for x, y, z in V]; b.add(I, [f[::-1] for f in Fc], 'grey')
        for r in ([r[0] for r in G], [r[-1] for r in G], G[-1], G[0]): b.tube(r, .024, 5, 'grey')
        for i in (1, 2, 3): b.tube([r[i] for r in G], .014, 4, 'grey')
        b.tube(G[1], .014, 4, 'grey'); X = 'x' if q > 0 else '-x'
        rivets_(b, (q*(W+.01), ft+.1, -.9), (q*(W+.01), ft+.1, .85), 12, X, .018); rivets_(b, (q*(W+.008), 2.0, -.9), (q*(W+.008), 2.0, .85), 10, X, .018); rivets_(b, (q*(W+.01), .5, -.92), (q*(W+.01), 2.1, -.92), 9, X, .018)
        b.push(T(q*(W+.0), 1.72, .42) @ RY(q*pi/2)); b.box(.5, .36, .07, 0, 0, .02, .015, 'grey'); b.cube(.34, .18, .02, 0, 0, .06, 'black'); b.cube(.58, .035, .16, 0, .22, .07, 'grey'); b.pop()                # the sight's window each side
        b.push(T(q*1.27, 1.72, 1.585) @ RY(q*.78)); b.box(.34, .3, .06, 0, 0, .02, .012, 'grey'); b.cube(.2, .13, .02, 0, 0, .055, 'black'); b.pop()
        for k in range(6): v = .55+.32*k; b.tube([(q*(W-.01), v, -.42), (q*(W+.13), v, -.42), (q*(W+.13), v, -.76), (q*(W-.01), v, -.76)], .014, 4, 'rail')
        # layer and trainer behind it: gear case, wheel, seat; the fuze setter; the loaders' rail
        b.box(.34, .6, .42, q*1.18, 1.08, .35, .03, 'grey'); b.handwheel(.2, q*1.18, 1.18, .08, ax='z', mat='dark', knob=True); b.rod((q*1.18, 1.18, .3), (q*1.18, 1.18, .08), .02, 6, 'dark'); b.rod((q*1.18, ft, -.35), (q*1.18, .84, -.35), .04, 8, 'grey'); b.lathe([(0, 0), (.16, 0), (.2, .04), (0, .05)], q*1.18, .84, -.35, 'y', 14, 'dark'); b.box(.32, .24, .04, q*1.18, 1.14, -.55, .012, 'canvas')
        b.cyl(.05, .55, q*1.18, 1.66, .55, 'z', 12, .008, 'dark'); b.box(.42, .8, .5, q*1.12, ft+.4, -1.25, .03, 'grey'); [b.lathe([(.085, 0), (.085, .06), (.06, .07), (0, .07)], q*(1.02+.21*k), ft+.8, -1.25, 'y', 12, 'brass') for k in (0, 1)]
        b.tube([(q*(W-.05), ft, -1.68), (q*(W-.05), 1.3, -1.68), (q*1.05, 1.3, -2.12), (q*1.05, ft, -2.12)], .02, 5, 'rail'); b.tube([(q*(W-.05), .82, -1.68), (q*1.05, .82, -2.12)], .016, 4, 'rail')
        b.side([(-.5, .95), (.55, .95), (.28, ty+.16), (-.24, ty+.16)], .09, q*.68, mat='grey'); b.tube([(q*.68, y, z) for z, y in ((-.5, .95), (-.24, ty+.16), (.28, ty+.16), (.55, .95))], .022, 5, 'grey'); b.cyl(.17, .12, q*.74, ty, tz, 'x', 18, .015, 'grey')
    b.box(2*w, .4, .05, 0, ft+.2, 1.76, .012, 'grey'); b.beam((-.82*W*.95, 2.82, -.98), (.82*W*.95, 2.82, -.98), .06, .08, 'grey')
    # what elevates: the cradle, the recuperators over it, the round apron that fills the slot, the pair of barrels
    g.box(1.18, .46, 1.7, 0, ty, tz-.1, .05, 'grey'); g.box(1.1, .4, .34, 0, ty, tz-1.1, .04, 'dark')
    for x in (-.36, .36): g.box(.3, .36, .5, x, ty, tz-1.28, .03, 'grey'); g.lathe([(.085, 0), (.085, .03), (0, .03)], x, ty, tz-1.53, '-z', 12, 'brass'); g.cyl(.095, 1.8, x, ty+.33, tz+.2, 'z', 16, .02, 'grey'); g.cyl(.065, .12, x, ty+.33, tz+1.14, 'z', 12, .01, 'dark')
    A_ = [lerp(-.7, 1.15, i/12) for i in range(13)]; r = 1.3; V = [(e*.68, ty+r*math.sin(a), tz+r*math.cos(a)) for a in A_ for e in (-1, 1)]; g.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(12)], 'grey')
    for e in (-1, 1): g.add([(e*.68, ty, tz)]+[(e*.68, ty+r*math.sin(a), tz+r*math.cos(a)) for a in A_], [((0, i+1, i+2) if e < 0 else (0, i+2, i+1)) for i in range(12)], 'grey'); g.tube([(e*.68, ty+r*math.sin(a), tz+r*math.cos(a)) for a in A_], .018, 5, 'grey')
    for x in (-.36, .36):
        g.lathe([(0, 1.0), (.17, 1.0), (.17, 1.62), (.15, 1.68), (.15, 2.4), (.128, 2.46), (.115, 3.4), (.096, 4.35), (.108, 4.42), (.108, 4.58), (.098, 4.62), (.0655, 4.62), (.0635, 4.5), (.0635, 3.9), (0, 3.9)], x, ty, tz, 'z', 20, 'gun'); g.ring(.158, .014, x, ty, tz+1.65, 'z', 20, 4, 'gun')
    return ty, tz


def single127(b, g):
    """The escort destroyers' single 12.7 cm on her forecastle: one gun up the middle of a tall narrow shield, bent over the top of it and open behind; its cradle, its springs and
    the fuze setter's box stand out ahead."""
    ty, tz = 1.98, -.25; W = 1.36; w = .46; ft = .2
    b.lathe([(0, 0), (1.72, 0), (1.72, .07), (1.6, .12), (1.6, .2), (0, .2)], ax='y', seg=52, mat='grey'); b.bolts(30, 1.66, 0, .07, 0, r=.022); b.lathe([(.7, .2), (.6, .7), (.5, 1.2), (0, 1.2)], ax='y', seg=26, mat='grey')
    P_ = [(.98, ft), (1.0, 1.3)]+arc_(.1, 2.12, .9, .08, 1.45, 12)+[(-.7, 3.06), (-2.18, 3.0)]                        # from the foot of its face over the top to the lip of its roof
    SD = P_+[(-1.5, ft)]; n = len(P_); m = len(SD); cut = (0, n-2)
    for q in (-1, 1):
        for d in (0, .04):                                                                                               # its cheek, plumb, and the face and roof bent in from it
            V = [(q*(W-d), y, z) for z, y in SD]; b.add(V, [tuple(range(m))[::1 if (q < 0) == (not d) else -1]], 'grey')
        bev = .16; O = [(W, 0), (W-bev*.3, 0), (W-bev, 0)]
        for (x0, x1, idx) in ((W, w, range(n-1)), (w, 0, range(n-2, n-1))):
            for d in (0, 1):
                S = [(z-(.04 if i < 8 else .01)*d, y-(.035 if i > 5 else 0)*d) for i, (z, y) in enumerate(P_)]; V = [(q*x0, y, z) for z, y in S]+[(q*x1, y, z) for z, y in S]; F = [(i, i+1, n+i+1, n+i) for i in idx]; b.add(V, [f if (q > 0) == (not d) else f[::-1] for f in F], 'grey')
        b.tube([(q*W, y, z) for z, y in P_], .035, 6, 'grey'); b.tube([(q*w, y, z) for z, y in P_[:-1]], .03, 5, 'grey'); b.tube([(q*W, 3.0, -2.18), (q*W, ft, -1.5)], .03, 5, 'grey'); X = 'x' if q > 0 else '-x'
        for z in (-.98, -.22, .5): b.beam((q*(W+.02), ft+.02, z*.86-.08), (q*(W+.02), 2.98 if z < .3 else 2.6, z-.1), .05, .05, 'grey')
        rivets_(b, (q*(W+.004), ft+.1, -1.35), (q*(W+.004), ft+.1, .85), 15, X, .016); rivets_(b, (q*(W+.004), 2.85, -1.95), (q*(W+.004), 2.93, .1), 13, X, .016); rivets_(b, (q*(W+.004), .5, .9), (q*(W+.004), 2.1, .92), 11, X, .016)
        b.push(T(q*W, 1.95, .56) @ RY(q*pi/2)); b.box(.4, .32, .07, 0, 0, .02, .015, 'grey'); b.cube(.27, .17, .02, 0, 0, .06, 'black'); b.cube(.48, .035, .15, 0, .21, .07, 'grey'); b.pop()                # the sight's port in its cheek
        b.push(T(q*.92, 2.05, .985)); b.box(.36, .3, .06, 0, 0, .02, .012, 'grey'); b.cube(.23, .16, .02, 0, 0, .056, 'black'); b.cube(.42, .03, .13, 0, .19, .06, 'grey'); b.pop()
        for k in range(8): v = .42+.31*k; b.tube([(q*(W-.01), v, -1.02), (q*(W+.13), v, -1.02), (q*(W+.13), v, -1.36), (q*(W-.01), v, -1.36)], .014, 4, 'rail')
        b.tube([(q*(W+.01), 1.5, -1.62), (q*(W+.12), 1.5, -1.6), (q*(W+.12), 2.1, -1.74), (q*(W+.01), 2.1, -1.78)], .02, 5, 'rail'); b.box(.1, .42, .34, q*(W+.05), 1.1, -.62, .02, 'grey'); b.lathe([(.12, 0), (.12, .04), (.1, .06), (0, .06)], q*W, 2.62, -.62, 'x' if q > 0 else '-x', 14, 'grey')
        b.tube([(q*.95, 3.06, -.55), (q*.95, 3.22, -.55), (q*.95, 3.2, -1.7), (q*.95, 3.03, -1.7)], .015, 4, 'rail')
        # layer and trainer: gear case, wheel, seat; their stand; what they stand at
        b.box(.3, .55, .4, q*.98, 1.05, .32, .03, 'grey'); b.handwheel(.19, q*.98, 1.16, .02, ax='z', mat='dark', knob=True); b.rod((q*.98, 1.16, .25), (q*.98, 1.16, .02), .02, 6, 'dark'); b.rod((q*.98, ft, -.42), (q*.98, .8, -.42), .04, 8, 'grey'); b.lathe([(0, 0), (.16, 0), (.2, .04), (0, .05)], q*.98, .8, -.42, 'y', 14, 'dark'); b.box(.3, .22, .04, q*.98, 1.1, -.62, .012, 'canvas'); b.cyl(.05, .5, q*.98, 1.9, .5, 'z', 12, .008, 'dark')
        b.side([(-.62, .9), (.42, .9), (.1, ty+.18), (-.5, ty+.18)], .08, q*.42, mat='grey'); b.tube([(q*.42, y, z) for z, y in ((-.62, .9), (-.5, ty+.18), (.1, ty+.18), (.42, .9))], .022, 5, 'grey'); b.cyl(.16, .1, q*.48, ty, tz, 'x', 18, .015, 'grey')
    b.box(2*w+.1, .5, .05, 0, ft+.25, 1.0, .012, 'grey'); b.tube([(-W, 3.0, -2.18), (W, 3.0, -2.18)], .03, 5, 'grey'); b.box(.5, .1, .62, -.6, 3.08, -.35, .03, 'grey'); b.lathe([(.2, 0), (.2, .07), (.17, .1), (0, .11)], .55, 3.04, -.5, 'y', 18, 'grey')
    # the step its loaders work from, out ahead of it: the fuze setter, the ready rounds
    b.prism(mirror([(1.05, .9), (1.05, 2.0), (.8, 2.2)]), .06, .14, 'grey'); [b.beam((q*.95, .1, .9), (q*.95, .1, 2.0), .06, .1, 'grey') for q in (-1, 1)]; b.box(.52, .92, .62, .72, .62, 1.72, .05, 'grey'); b.box(.4, .1, .5, .72, 1.13, 1.72, .03, 'grey'); b.handwheel(.13, .72, .8, 2.09, ax='z', mat='dark', knob=False); b.tube([(-.95, .14, 1.0), (-.95, .95, 1.0), (-.95, .95, 2.0), (-.95, .14, 2.0)], .018, 5, 'rail'); b.tube([(-.95, .55, 1.0), (-.95, .55, 2.0)], .014, 4, 'rail')
    b.box(.34, .5, .5, -.68, .4, 1.6, .03, 'grey'); [b.lathe([(.075, 0), (.075, .06), (.05, .08), (0, .08)], -.68, .65, 1.45+.22*k, 'y', 12, 'brass') for k in (0, 1)]
    # what elevates: cradle, recuperator over it, the spring cases under, the apron in the slot, the barrel
    g.box(.6, .46, 1.7, 0, ty, tz-.1, .05, 'grey'); g.box(.5, .4, .34, 0, ty, tz-1.1, .04, 'dark'); g.box(.32, .38, .5, 0, ty, tz-1.28, .03, 'grey'); g.lathe([(.085, 0), (.085, .03), (0, .03)], 0, ty, tz-1.53, '-z', 12, 'brass'); g.cyl(.115, 2.3, 0, ty+.35, tz+.6, 'z', 18, .02, 'grey'); g.cyl(.075, .16, 0, ty+.35, tz+1.8, 'z', 12, .01, 'dark'); [g.cyl(.075, 1.7, q*.2, ty-.27, tz+.75, 'z', 14, .015, 'grey') for q in (-1, 1)]; [g.box(.56, .74, .07, 0, ty+.04, tz+e, .02, 'grey') for e in (.9, 1.5)]
    apron(g, 0, .43, ty, tz, 1.02, -.72, 1.2); g.tube([(e*.43, ty+1.02*math.sin(a), tz+1.02*math.cos(a)) for e in (-1,) for a in [lerp(-.72, 1.2, i/12) for i in range(13)]], .018, 5, 'grey'); g.tube([(.43, ty+1.02*math.sin(a), tz+1.02*math.cos(a)) for a in [lerp(-.72, 1.2, i/12) for i in range(13)]], .018, 5, 'grey')
    g.lathe([(0, .9), (.17, .9), (.17, 1.62), (.15, 1.68), (.15, 2.4), (.128, 2.46), (.115, 3.4), (.096, 4.35), (.108, 4.42), (.108, 4.58), (.098, 4.62), (.0655, 4.62), (.0635, 4.5), (.0635, 3.9), (0, 3.9)], 0, ty, tz, 'z', 20, 'gun'); g.ring(.158, .014, 0, ty, tz+1.65, 'z', 20, 4, 'gun')
    return ty, tz


def boot(b, x, w, P, n=18, m=14, bulge=.5, nose=.4, at=.5):
    """A canvas boot over a gun's slot: P(t, o) -> (y, z) goes up the slot's face, o proud of it; the cloth swells out and gathers on to the barrel at `at`."""
    rows = []
    for j in range(n+1):
        t = j/n; h = math.sin(pi*t)**.55
        r = []
        for i in range(m+1):
            k = 2*i/m-1; o = .03+bulge*h*(1-abs(k)**2.6)**.8*(1+.05*math.cos(11*pi*t+2*k))+nose*math.exp(-((t-at)/.2)**2)*(1-k*k)**1.2; y, z = P(t, o); r.append((x+w*k, y, z))
        rows.append(r)
    b.add([p for r in rows for p in r], [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(n) for i in range(m)], 'canvas')
    e = [r[0] for r in rows]+rows[-1][1:]+[r[-1] for r in rows[::-1]][1:]+rows[0][::-1][1:-1]; b.tube(e, .028, 5, 'canvas', closed=True)


def turret203(b, g, rf=False):
    """The 20.3 cm twin of the rebuilt Furutakas and of the Aobas: a long flat house with plumb flanks and an overhanging rear, its face bent back over the guns in one sweep, a second skin of thin
    plate stood off its roof and sides against the sun; `rf`: the six-metre rangefinder boxed across its rear."""
    ty, tz = 1.42, 1.0; W, H = 2.82, 2.74; GX = (-.96, .96)
    b.lathe([(0, -.1), (2.72, -.1), (2.72, .04), (2.6, .1), (0, .1)], ax='y', seg=64, mat='grey'); b.ring(2.74, .026, 0, -.03, 0, 'y', 64, 5, 'grey')
    pr = [(3.42, .1), (3.62, .42)]+[(3.5, .85), (3.24, 1.3), (2.86, 1.74), (2.38, 2.14), (1.82, 2.45), (1.2, 2.65), (.55, H)]+[(-2.0, H), (-5.6, H), (-6.05, 2.5), (-6.05, .3), (-5.8, .1)]
    S1 = hood_(b, W, pr, [(x, .52) for x in GX], 1, 8, .34, .16, .035); b.prism([(-W+.12, -5.8), (-W+.12, 3.4), (W-.12, 3.4), (W-.12, -5.8)], .07, .12, 'grey')
    [b.tube([(q*W*.998, y, z) for z, y in S1], .024, 5, 'grey') for q in (-1, 1)]; arc = pr[1:9]; ln = [0]
    for a, c in zip(arc, arc[1:]): ln.append(ln[-1]+math.dist(a, c))
    def P_(t, o):
        s = t*ln[-1]; i = next((i for i in range(len(arc)-1) if s <= ln[i+1]+1e-9), len(arc)-2); a, c = arc[i], arc[i+1]; u = (s-ln[i])/(ln[i+1]-ln[i]); d = math.dist(a, c); n = ((c[1]-a[1])/d, -(c[0]-a[0])/d); return lerp(a[1], c[1], u)+n[1]*o, lerp(a[0], c[0], u)+n[0]*o
    for x in GX: boot(b, x, .5, lambda t, o: P_(.02+.965*t, o), bulge=.4, nose=.5, at=.42)
    for x in (-2.3, 0, 2.3):                                                             # rungs up her face between the guns, the eyebrows over the layers' ports beside them
        for k in range(8): t = .1+.105*k; a, c = P_(t, 0), P_(t, .13); b.tube([(x-.17, *a), (x-.17, *c), (x+.17, *c), (x+.17, *a)], .015, 4, 'rail')
    for q in (-1, 1): y, z = P_(.52, .05); b.push(T(q*1.84, y, z) @ RX(-.86)); b.box(.4, .34, .1, 0, 0, 0, .025, 'grey'); b.cube(.26, .17, .02, 0, 0, .06, 'black'); b.cube(.46, .04, .16, 0, .19, .07, 'grey'); b.pop()
    # the skin of thin plate over her roof, in panels on their studs
    zs = [.35, -1.05, -2.45, -3.85, -5.35]; xs = [-W+.2, -.95, .95, W-.2]
    for z0, z1 in zip(zs, zs[1:]):
        for x0, x1 in zip(xs, xs[1:]): b.box(x1-x0-.05, .035, z0-z1-.05, (x0+x1)/2, H+.085, (z0+z1)/2, .012, 'grey'); [b.lathe([(.02, 0), (.016, .016), (0, .02)], x, H+.1, z, 'y', 6, 'grey') for x in (x0+.12, (x0+x1)/2, x1-.12) for z in (z0-.12, z1+.12)]
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'; b.push(T(q*W, 0, 0) @ RY(q*pi/2))                    # her side, along it -q*z
        for u0, u1 in ((-1.7, -.05), (.05, 1.7), (1.8, 3.4), (3.5, 5.1)): c = q*(u0+u1)/2; b.box(u1-u0, 2.1, .03, c, 1.42, .05, .012, 'grey'); [b.lathe([(.02, 0), (.016, .016), (0, .02)], c+e*(u1-u0-.2)/2, .5+.46*k, .065, 'z', 6, 'grey') for k in range(5) for e in (-1, 0, 1)]
        b.box(.74, .52, .34, -q*2.25, 1.62, .1, .05, 'grey'); b.cube(.48, .2, .02, -q*2.25, 1.66, .28, 'black'); b.cube(.86, .05, .34, -q*2.25, 1.93, .16, 'grey'); b.box(.4, .34, .12, -q*1.1, 1.75, .1, .025, 'grey'); b.cube(.24, .15, .02, -q*1.1, 1.75, .165, 'black')
        b.push(T(q*4.3, .22, .07)); b.door(0, 0, 0, 'z+', .66, 1.55); b.pop()
        for k in range(7): v = .4+.32*k; b.tube([(q*2.6-.17, v, .05), (q*2.6-.17, v, .19), (q*2.6+.17, v, .19), (q*2.6+.17, v, .05)], .015, 4, 'rail')
        b.box(.8, .5, .1, q*1.1, 2.0, .1, .02, 'grey'); [b.cube(.68, .026, .03, q*1.1, 1.83+.07*k, .155, 'dark') for k in range(6)]; b.pop(); b.tube([(q*(W+.07), 1.0, .9), (q*(W+.17), 1.0, .9), (q*(W+.17), 1.0, -.7), (q*(W+.07), 1.0, -.7)], .016, 5, 'rail')
        b.push(T(q*1.5, .28, -6.06) @ RY(pi)); b.door(0, 0, 0, 'z+', .66, 1.5); b.pop(); b.push(T(q*.5, 1.5, -6.06) @ RY(pi)); b.box(.72, .7, .1, 0, 0, .03, .02, 'grey'); [b.cube(.6, .03, .04, 0, -.27+.09*k, .09, 'dark') for k in range(7)]; b.pop()
        b.lathe([(.22, 0), (.22, .26), (.31, .3), (.31, .44), (.2, .52), (0, .54)], q*2.15, H+.08, -1.7, 'y', 18, 'grey'); b.lathe([(.2, 0), (.2, .2), (.28, .24), (.28, .36), (.18, .42), (0, .44)], q*2.15, H+.08, -3.3, 'y', 18, 'grey')
        b.rail([(q*(W-.12), H+.06, z) for z in ((-.3, -2.0, -3.6) if rf else (-.3, -2.0, -3.8, -5.5))], .72, 2, 1.4)
    b.rail([(-W+.12, H+.06, -5.5), (W-.12, H+.06, -5.5)], .72, 2, 1.4) if not rf else None
    # over her roof: the sighting hood between the guns, a hatch, lifting eyes
    b.box(1.0, .46, 1.1, 0, H+.26, .55 if not rf else -.1, .07, 'grey'); b.cube(.66, .17, .03, 0, H+.33, 1.11 if not rf else .46, 'glass'); b.cube(.82, .05, .2, 0, H+.47, 1.14 if not rf else .5, 'grey'); b.lathe([(.26, 0), (.26, .18), (.2, .26), (0, .28)], 0, H+.48, .4 if not rf else -.25, 'y', 18, 'grey')
    b.box(.85, .13, .85, -1.35, H+.16, -2.9, .04, 'grey'); b.handwheel(.14, -1.35, H+.28, -2.9, ax='y', mat='dark', knob=False); b.cyl(.026, .6, -1.35, H+.23, -3.36, 'x', 8, .005, 'dark'); [b.tube([(x, H+.09, z-.1), (x, H+.24, z), (x, H+.09, z+.1)], .022, 6, 'dark') for x in (-1.9, 1.9) for z in (0, -4.6)]
    if rf:                                                                               # the rangefinder's box across her rear, its duct run forward to the sights
        y, z, lr = H+.28, -5.3, 3.3; b.box(2*lr-1.5, 1.12, 1.36, 0, y, z, .08, 'grey'); b.box(1.5, .4, 4.2, 0, H+.3, -2.6, .05, 'grey'); [b.box(1.56, .44, .08, 0, H+.3, q, .02, 'grey') for q in (-1.4, -2.9, -4.2)]
        for q in (-1, 1):
            x = q*(lr-.42); b.box(.98, 1.3, 1.5, x, y, z, .07, 'grey'); b.box(.7, .62, .1, x, y+.02, z+.76, .025, 'grey'); b.cube(.5, .42, .02, x, y+.02, z+.82, 'glass'); b.cube(.8, .05, .26, x, y+.38, z+.85, 'grey'); b.cube(.02, 1.04, 1.24, q*(lr+.075), y, z, 'dark')
            [b.box(.1, 1.18, 1.42, q*u, y, z, .02, 'grey') for u in (1.0, 2.1)]; b.side([(-4.62, 1.5), (-4.62, 2.3), (-5.9, 2.3), (-5.9, 1.9)], .1, q*(W+.05), mat='grey'); b.tube([(q*.4, y+.56, z), (q*.4, y+.74, z), (q*2.2, y+.74, z), (q*2.2, y+.56, z)], .018, 5, 'rail'); rivets_(b, (q*1.1, y+.45, z+.69), (q*2.35, y+.45, z+.69), 7, 'z', .018); rivets_(b, (q*1.1, y-.45, z+.69), (q*2.35, y-.45, z+.69), 7, 'z', .018)
    for x in GX:
        g.lathe([(0, 1.6), (.29, 1.6), (.29, 3.3), (.262, 3.38), (.245, 4.6), (.2, 7.0), (.165, 8.5), (.165, 8.62), (.192, 8.74), (.192, 8.92), (.176, 8.98), (.108, 8.98), (.104, 8.75), (.104, 8.1), (0, 8.1)], x, ty, tz, 'z', 26, 'grey'); [g.ring(r, .02, x, ty, tz+z, 'z', 26, 4, 'grey') for z, r in ((3.34, .28), (4.62, .25), (6.4, .216))]
    return ty, tz


def turret203r(b, g): return turret203(b, g, True)


def turret203m(b, g): r = turret203(b, g, True); roof_stay(b, 2.26); return r


def single120(b, g):
    """The 12 cm high-angle single in the shield her sponsons carried: a narrow box open behind, its face laid back, the gun in a tall slot up it; the platform its crew ride on, the loading tray."""
    ty, tz = 1.62, -.15; W = 1.22; w = .4; ft = .24
    b.lathe([(0, 0), (1.42, 0), (1.42, .07), (1.32, .12), (1.32, .2), (0, .2)], ax='y', seg=44, mat='grey'); b.bolts(26, 1.37, 0, .07, 0, r=.02); b.lathe([(.7, .18), (.6, .6), (.48, 1.05), (0, 1.05)], ax='y', seg=24, mat='grey'); b.prism(mirror([(.9, -1.95), (W-.03, -1.7), (W-.03, 1.05)]), ft-.05, ft, 'dark')
    P_ = [(1.12, ft), (1.2, .7), (1.02, 1.5), (.66, 2.2), (.3, 2.52), (-.1, 2.66), (-1.35, 2.6)]; SD = P_+[(-1.35, 1.35), (-.95, ft)]; n = len(P_)
    for q in (-1, 1):
        for d in (0, .035): V = [(q*(W-d), y, z) for z, y in SD]; b.add(V, [tuple(range(len(SD)))[::1 if (q < 0) == (not d) else -1]], 'grey')
        for d in (0, 1):
            S = [(z-.035*d*(i < 4), y-.03*d*(i > 2)) for i, (z, y) in enumerate(P_)]; V = [(q*W, y, z) for z, y in S]+[(q*w, y, z) for z, y in S]; F = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; b.add(V, [f if (q > 0) == (not d) else f[::-1] for f in F], 'grey')
        b.tube([(q*W, y, z) for z, y in SD], .026, 5, 'grey', closed=True); b.tube([(q*w, y, z) for z, y in P_], .024, 5, 'grey'); X = 'x' if q > 0 else '-x'
        [b.beam((q*(W+.015), .3, z), (q*(W+.015), 2.4, z*.8-.12), .045, .04, 'grey') for z in (-.5, .3)]; rivets_(b, (q*(W+.004), .4, .95), (q*(W+.004), 1.4, .86), 8, X, .015); rivets_(b, (q*(W+.004), 2.5, -1.2), (q*(W+.004), 2.54, -.1), 8, X, .015)
        b.push(T(q*W, 1.7, .3) @ RY(q*pi/2)); b.box(.36, .28, .07, 0, 0, .02, .014, 'grey'); b.cube(.23, .14, .02, 0, 0, .06, 'black'); b.cube(.42, .03, .14, 0, .18, .07, 'grey'); b.pop(); b.push(T(q*.81, 1.62, .97) @ RX(-.46)); b.box(.32, .28, .06, 0, 0, .02, .012, 'grey'); b.cube(.2, .14, .02, 0, 0, .056, 'black'); b.cube(.38, .03, .12, 0, .18, .06, 'grey'); b.pop()
        for k in range(6): v = .45+.31*k; b.tube([(q*(W-.01), v, -.62), (q*(W+.12), v, -.62), (q*(W+.12), v, -.92), (q*(W-.01), v, -.92)], .013, 4, 'rail')
        b.box(.26, .46, .34, q*.86, .92, .3, .025, 'grey'); b.handwheel(.17, q*.86, 1.02, .02, ax='z', mat='dark', knob=True); b.rod((q*.86, 1.02, .2), (q*.86, 1.02, .02), .018, 6, 'dark'); b.rod((q*.86, ft, -.4), (q*.86, .72, -.4), .035, 8, 'grey'); b.lathe([(0, 0), (.15, 0), (.18, .035), (0, .045)], q*.86, .72, -.4, 'y', 12, 'dark'); b.box(.28, .2, .035, q*.86, 1.0, -.58, .01, 'canvas')
        b.side([(-.42, .8), (.36, .8), (.12, ty+.16), (-.38, ty+.16)], .07, q*.33, mat='grey'); b.cyl(.14, .1, q*.38, ty, tz, 'x', 16, .012, 'grey'); b.tube([(q*1.1, ft, -1.62), (q*1.1, 1.15, -1.62), (q*.8, 1.15, -1.86), (q*.8, ft, -1.86)], .018, 5, 'rail')
    b.box(2*w+.04, .4, .045, 0, ft+.2, 1.15, .01, 'grey'); b.tube([(-W, 2.6, -1.35), (W, 2.6, -1.35)], .026, 5, 'grey'); b.box(.5, .12, .5, -.72, 2.68, -.7, .02, 'grey')
    g.box(.46, .4, 1.3, 0, ty, tz-.1, .04, 'grey'); g.box(.4, .36, .34, 0, ty, tz-.92, .03, 'dark'); g.lathe([(.075, 0), (.075, .03), (0, .03)], 0, ty, tz-1.09, '-z', 12, 'brass'); [g.cyl(.075, 1.5, q*.12, ty+.29, tz+.35, 'z', 14, .015, 'grey') for q in (-1, 1)]; g.box(.4, .06, .8, .0, ty-.24, tz-1.1, .015, 'grey'); apron(g, 0, .37, ty, tz, 1.16, -.6, 1.15); g.box(.44, .62, .06, 0, ty+.06, tz+1.1, .015, 'grey')
    g.lathe([(0, .7), (.155, .7), (.155, 1.5), (.138, 1.56), (.128, 2.3), (.108, 3.0), (.09, 3.66), (.09, 3.72), (.104, 3.8), (.104, 3.92), (.094, 3.96), (.062, 3.96), (.06, 3.8), (.06, 3.3), (0, 3.3)], 0, ty, tz, 'z', 20, 'gun'); g.ring(.146, .012, 0, ty, tz+1.52, 'z', 18, 4, 'gun')
    return ty, tz


def twin120(b, g):
    """The 12 cm high-angle twin of the Akagi's sponsons: two long guns in one low cradle, a broad shield laid back before them, cut down at the sides and open behind, the
    platform its men ride on, a tray and a rammer behind each breech, the layers' seats outboard."""
    ty, tz = 1.68, -.2; W = 1.62; w = .27; X_ = .46; ft = .26
    b.lathe([(0, 0), (1.62, 0), (1.62, .08), (1.5, .13), (1.5, .22), (0, .22)], ax='y', seg=48, mat='grey'); b.bolts(30, 1.56, 0, .08, 0, r=.022); b.lathe([(.95, .2), (.8, .62), (.66, 1.0), (0, 1.0)], ax='y', seg=28, mat='grey')
    b.prism(mirror([(1.05, -2.15), (W-.04, -1.75), (W-.04, 1.12)]), ft-.05, ft, 'dark')
    P_ = [(1.2, ft), (1.3, .72), (1.16, 1.42), (.84, 2.02), (.48, 2.36), (.02, 2.52), (-.82, 2.5)]; SD = P_+[(-.98, 2.2), (-.9, 1.5), (-1.2, .95), (-1.2, ft)]; n = len(P_); cuts = [(-W, -X_-w), (-X_+w, X_-w), (X_+w, W)]
    for d in (0, 1):
        S = [(z-.035*d*(i < 4), y-.03*d*(i > 2)) for i, (z, y) in enumerate(P_)]
        for x0, x1 in cuts: V = [(x0, y, z) for z, y in S]+[(x1, y, z) for z, y in S]; F = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; b.add(V, [f if d else f[::-1] for f in F], 'grey')
    for x in (-X_-w, -X_+w, X_-w, X_+w): b.tube([(x, y, z) for z, y in P_], .026, 5, 'grey')
    for x in (-X_, X_): b.box(2*w+.05, .42, .05, x, ft+.2, 1.24, .012, 'grey'); b.beam((x-w, 2.5, -.82), (x+w, 2.5, -.82), .05, .05, 'grey')
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'
        for d in (0, .035): V = [(q*(W-d), y, z) for z, y in SD]; b.add(V, [tuple(range(len(SD)))[::1 if (q < 0) == (not d) else -1]], 'grey')
        b.tube([(q*W, y, z) for z, y in SD], .028, 5, 'grey', closed=True); b.beam((q*(W+.015), .32, .4), (q*(W+.015), 2.3, .14), .05, .045, 'grey'); b.beam((q*(W+.015), .32, -.55), (q*(W+.015), 2.35, -.5), .05, .045, 'grey')
        rivets_(b, (q*(W+.004), .42, 1.08), (q*(W+.004), 1.35, 1.0), 8, X, .015); rivets_(b, (q*(W+.004), 2.4, -.7), (q*(W+.004), 2.42, .0), 6, X, .015); rivets_(b, (q*(W+.004), .36, -1.05), (q*(W+.004), .36, .95), 14, X, .015)
        b.push(T(q*W, 1.62, -.06) @ RY(q*pi/2)); b.box(.4, .3, .07, 0, 0, .02, .014, 'grey'); b.cube(.26, .15, .02, 0, 0, .06, 'black'); b.cube(.46, .03, .15, 0, .19, .07, 'grey'); b.pop()
        b.push(T(q*1.18, 1.66, 1.06) @ RX(-.44)); b.box(.42, .32, .06, 0, 0, .02, .012, 'grey'); b.cube(.28, .17, .02, 0, 0, .056, 'black'); b.cube(.5, .03, .14, 0, .21, .06, 'grey'); b.pop()
        for k in range(6): v = .46+.31*k; b.tube([(q*(W-.01), v, -.62), (q*(W+.12), v, -.62), (q*(W+.12), v, -.9), (q*(W-.01), v, -.9)], .013, 4, 'rail') if False else None
        b.box(.3, .5, .4, q*1.18, .95, .42, .025, 'grey'); b.handwheel(.19, q*1.18, 1.06, .1, ax='z', mat='dark', knob=True); b.rod((q*1.18, 1.06, .3), (q*1.18, 1.06, .1), .018, 6, 'dark'); b.rod((q*1.18, ft, -.42), (q*1.18, .74, -.42), .035, 8, 'grey'); b.lathe([(0, 0), (.16, 0), (.19, .035), (0, .045)], q*1.18, .74, -.42, 'y', 12, 'dark'); b.box(.3, .22, .035, q*1.18, 1.04, -.62, .01, 'canvas')
        b.side([(-.5, .7), (.42, .7), (.14, ty+.18), (-.46, ty+.18)], .08, q*.84, mat='grey'); b.cyl(.16, .1, q*.9, ty, tz, 'x', 18, .012, 'grey')
        b.tube([(q*1.5, ft, -1.72), (q*1.5, 1.2, -1.72), (q*1.0, 1.2, -2.08), (q*1.0, ft, -2.08)], .018, 5, 'rail'); b.tube([(q*1.0, 1.2, -2.08), (q*.15, 1.2, -2.08), (q*.15, ft, -2.08)], .018, 5, 'rail'); b.box(.34, .5, .3, q*1.3, ft+.27, -1.4, .02, 'grey')
        x = q*X_; g.box(.42, .42, 1.4, x, ty, tz-.1, .04, 'grey'); g.box(.38, .38, .36, x, ty, tz-.98, .03, 'dark'); g.lathe([(.075, 0), (.075, .03), (0, .03)], x, ty, tz-1.16, '-z', 12, 'brass'); g.cyl(.085, 1.7, x, ty+.31, tz+.35, 'z', 14, .015, 'grey'); g.cyl(.07, 1.4, x, ty-.29, tz+.3, 'z', 12, .015, 'grey'); g.box(.34, .06, .9, x, ty-.25, tz-1.2, .015, 'grey'); g.tube([(x+q*.2, ty-.2, tz-1.5), (x+q*.2, ty+.2, tz-1.2)], .02, 5, 'grey')
        apron(g, x, w-.02, ty, tz, 1.24, -.55, 1.2); g.box(.36, .56, .06, x, ty+.05, tz+1.2, .015, 'grey')
        g.lathe([(0, .7), (.16, .7), (.16, 1.7), (.142, 1.77), (.132, 2.6), (.112, 3.5), (.092, 4.36), (.092, 4.44), (.107, 4.53), (.107, 4.68), (.096, 4.73), (.062, 4.73), (.06, 4.5), (.06, 4.0), (0, 4.0)], x, ty, tz, 'z', 20, 'gun'); g.ring(.15, .012, x, ty, tz+1.73, 'z', 18, 4, 'gun')
    g.box(.56, .34, .7, 0, ty, tz-.05, .04, 'grey'); g.cyl(.12, 1.7, 0, ty, tz, 'x', 18, .015, 'grey')
    return ty, tz


def twin13j(b, g):
    """The light twin before her bridge: a low pedestal, two slim guns with their box magazines, shoulder bars, the ring sight."""
    ty, tz = 1.3, 0.0
    b.lathe([(0, 0), (.44, 0), (.44, .05), (.36, .08), (.18, .3), (.13, .8), (.13, .98), (.2, 1.01), (.2, 1.08), (0, 1.08)], ax='y', seg=22, mat='grey'); b.bolts(8, .4, 0, .05, 0, r=.017); [b.side([(-.13, 1.05), (.13, 1.05), (.07, ty+.06), (-.07, ty+.06)], .03, q*.2, mat='grey') for q in (-1, 1)]; b.beam((-.2, 1.07, 0), (.2, 1.07, 0), .14, .04, 'grey')
    g.cyl(.03, .46, 0, ty, tz, 'x', 10, .005, 'grey')
    for x in (-.11, .11): g.box(.09, .13, .62, x, ty, tz-.05, .012, 'dark'); g.lathe([(0, .25), (.036, .25), (.036, .5), (.022, .54), (.019, 1.3), (.03, 1.33), (.03, 1.42), (.012, 1.42), (0, 1.38)], x, ty, tz, 'z', 10, 'gun'); g.box(.05, .26, .16, x, ty+.18, tz-.06, .012, 'dark')
    g.tube([(-.2, ty-.05, tz-.3), (-.28, ty-.1, tz-.72), (-.28, ty+.12, tz-.84), (.28, ty+.12, tz-.84), (.28, ty-.1, tz-.72), (.2, ty-.05, tz-.3)], .02, 6, 'dark'); g.rod((0, ty+.05, tz+.2), (0, ty+.36, tz+.2), .01, 5, 'grey'); [g.ring(r, .006, 0, ty+.44, tz+.2, 'z', 14, 3, 'dark') for r in (.1, .055)]
    return ty, tz


# ---- the 25 mm Type 96 ---------------------------------------------------------------------------------------------------------------------
def gun25(g, x, ty, tz):
    """One of them: a square breech with its box of rounds standing in it, a ribbed barrel, the cone at its muzzle."""
    g.box(.115, .16, .74, x, ty, tz-.12, .014, 'gun'); g.box(.085, .34, .2, x, ty+.23, tz-.08, .014, 'dark'); g.cyl(.025, .16, x, ty, tz-.56, 'z', 8, .004, 'dark'); g.cyl(.028, .62, x, ty-.07, tz+.42, 'z', 8, .006, 'gun')
    g.lathe([(0, .2), (.05, .2)]+[(r, .24+.06*k+d) for k in range(9) for r, d in ((.05, 0), (.05, .026), (.032, .03), (.032, .056))]+[(.03, .8), (.024, 1.36), (.028, 1.38), (.05, 1.56), (.044, 1.56), (.0125, 1.42), (0, 1.42)], x, ty, tz, 'z', 10, 'gun')


def seat25(b, x, z, y=.0, face=1):
    """A layer's seat on its arm: pan, back, foot rests."""
    b.tube([(x*.6, .5, z*.4), (x, .42, z), (x, .6, z)], .025, 6, 'grey'); b.lathe([(0, 0), (.15, 0), (.19, .04), (.17, .055), (0, .03)], x, .62, z, 'y', 14, 'dark'); b.box(.28, .22, .035, x, .88, z-.2, .012, 'canvas'); b.tube([(x, .62, z-.1), (x, .72, z-.2), (x, .88, z-.21)], .014, 5, 'grey')


def triple25(b, g):
    """Three abreast in a box of a cradle on a turning table, a layer and a trainer seated either side, the ring sight on its long arm."""
    ty, tz = 1.42, .05
    b.lathe([(0, 0), (.82, 0), (.82, .06), (.72, .1), (.72, .2), (.8, .22), (.8, .3), (0, .3)], ax='y', seg=36, mat='grey'); b.bolts(18, .76, 0, .06, 0, r=.02); b.prism(mirror([(.55, -1.0), (.92, -.5), (.92, .3), (.6, .62)]), .3, .335, 'dark')
    for q in (-1, 1):
        o = [(-.42, .32), (.42, .32), (.2, ty+.14), (-.16, ty+.14)]; b.side(o, .05, q*.52, mat='grey', holes=[[(-.16, .5), (.16, .5), (.08, 1.0), (-.06, 1.0)]]) if False else b.side(o, .05, q*.52, mat='grey'); b.tube([(q*.52, y, z) for z, y in o], .018, 5, 'grey', closed=True); b.cyl(.1, .1, q*.57, ty, tz, 'x', 16, .012, 'grey')
        b.box(.2, .3, .3, q*.68, 1.0, .18, .025, 'grey'); b.rod((q*.68, 1.02, .05), (q*.68, 1.02, -.14), .016, 6, 'dark'); b.handwheel(.16, q*.68, 1.02, -.14, ax='z', mat='dark', knob=True); seat25(b, q*.76, -.52)
        b.tube([(q*.72, .34, .3), (q*.72, .5, .42)], .018, 5, 'grey'); b.box(.26, .025, .22, q*.72, .5, .46, .006, 'dark')
        b.tube([(q*.92, .335, -.5), (q*.92, .95, -.55), (q*.55, .95, -1.0), (q*.55, .335, -1.0)], .016, 5, 'rail')
    b.box(.7, .34, .22, 0, .52, -.62, .025, 'grey'); b.tube([(-.52, 1.5, -.05), (-.62, 1.86, -.2), (.62, 1.86, -.2), (.52, 1.5, -.05)], .02, 6, 'grey')
    for x in (-.62, .62): [b.ring(r, .007, x, 1.99, -.2, 'z', 14, 3, 'dark') for r in (.13, .07)]; b.rod((x, 1.86, -.2), (x, 2.12, -.2), .006, 4, 'dark'); b.rod((x-.13, 1.99, -.2), (x+.13, 1.99, -.2), .006, 4, 'dark')
    g.cyl(.06, 1.02, 0, ty, tz, 'x', 14, .008, 'grey'); g.box(.8, .1, .62, 0, ty-.13, tz-.08, .02, 'grey'); g.box(.82, .2, .06, 0, ty, tz+.2, .012, 'grey'); [g.box(.03, .26, .6, x, ty-.02, tz-.08, .008, 'grey') for x in (-.4, .4)]
    for x in (-.27, 0, .27): gun25(g, x, ty, tz)
    return ty, tz


def twin25(b, g):
    """The twin: the same guns in pairs on a slimmer stand."""
    ty, tz = 1.38, .05
    b.lathe([(0, 0), (.62, 0), (.62, .05), (.54, .09), (.4, .26), (.32, .5), (.42, .56), (.42, .66), (0, .66)], ax='y', seg=30, mat='grey'); b.bolts(14, .57, 0, .05, 0, r=.02)
    for q in (-1, 1):
        o = [(-.32, .64), (.32, .64), (.16, ty+.12), (-.13, ty+.12)]; b.side(o, .045, q*.36, mat='grey'); b.tube([(q*.36, y, z) for z, y in o], .016, 5, 'grey', closed=True); b.cyl(.085, .09, q*.41, ty, tz, 'x', 16, .012, 'grey')
        b.box(.17, .26, .26, q*.5, .98, .14, .025, 'grey'); b.rod((q*.5, 1.0, .04), (q*.5, 1.0, -.16), .016, 6, 'dark'); b.handwheel(.15, q*.5, 1.0, -.16, ax='z', mat='dark', knob=True); seat25(b, q*.6, -.55); b.tube([(q*.4, .3, .2), (q*.58, .34, .42)], .018, 5, 'grey'); b.box(.24, .025, .2, q*.58, .34, .44, .006, 'dark')
    b.tube([(-.36, 1.48, -.05), (-.42, 1.8, -.16), (.42, 1.8, -.16), (.36, 1.48, -.05)], .018, 6, 'grey')
    for x in (-.42, .42): [b.ring(r, .007, x, 1.93, -.16, 'z', 14, 3, 'dark') for r in (.12, .065)]; b.rod((x, 1.8, -.16), (x, 2.05, -.16), .006, 4, 'dark'); b.rod((x-.12, 1.93, -.16), (x+.12, 1.93, -.16), .006, 4, 'dark')
    g.cyl(.05, .72, 0, ty, tz, 'x', 14, .008, 'grey'); g.box(.5, .1, .6, 0, ty-.13, tz-.08, .02, 'grey'); g.box(.5, .18, .05, 0, ty, tz+.2, .01, 'grey')
    for x in (-.14, .14): gun25(g, x, ty, tz)
    return ty, tz


def twin40(b, g):
    """The 40 mm Type 5 in pairs: a round base, two cheeks, the pair of slim barrels with their long cones, a man's seat either side, a low plate before them."""
    ty, tz = 1.5, .1
    b.lathe([(0, 0), (1.0, 0), (1.0, .07), (.92, .11), (.92, .22), (.7, .26), (.55, .46), (0, .46)], ax='y', seg=40, mat='grey'); b.bolts(22, .96, 0, .07, 0, r=.022); b.prism(mirror([(.4, -1.35), (1.05, -1.1), (1.12, .3), (.9, .75)]), .24, .28, 'dark'); b.tube([(x, .26, z) for x, z in mirror([(.4, -1.35), (1.05, -1.1), (1.12, .3), (.9, .75)])], .022, 5, 'grey', closed=True)
    for q in (-1, 1):
        o = [(-.5, .4), (.5, .4), (.3, ty+.16), (-.22, ty+.16)]; b.side(o, .06, q*.42, mat='grey'); b.tube([(q*.42, y, z) for z, y in o], .02, 5, 'grey', closed=True); b.cyl(.12, .1, q*.49, ty, tz, 'x', 18, .014, 'grey')
        b.box(.22, .34, .34, q*.62, 1.02, .22, .03, 'grey'); b.rod((q*.62, 1.04, .06), (q*.62, 1.04, -.2), .018, 6, 'dark'); b.handwheel(.17, q*.62, 1.04, -.2, ax='z', mat='dark', knob=True); seat25(b, q*.8, -.62)
        b.front([(q*.3, .75), (q*1.05, .75), (q*1.05, 1.62), (q*.72, 1.72), (q*.3, 1.72)][::q], .03, .82, mat='grey'); b.tube([(q*.3, .75, .835), (q*1.05, .75, .835), (q*1.05, 1.62, .835), (q*.72, 1.72, .835), (q*.3, 1.72, .835)], .016, 5, 'grey', closed=True); b.rod((q*.7, .85, .81), (q*.5, .55, .3), .022, 5, 'grey')
        b.tube([(q*.46, 1.62, -.1), (q*.5, 1.98, -.12)], .016, 5, 'grey'); [b.ring(r, .007, q*.5, 2.1, -.1, 'z', 14, 3, 'dark') for r in (.13, .07)]; b.box(.34, .2, .24, q*.72, .39, -.95, .02, 'dark')
    b.tube([(-.95, .28, -1.15), (-.95, 1.15, -1.25), (.95, 1.15, -1.25), (.95, .28, -1.15)], .02, 6, 'grey')
    g.cyl(.07, .84, 0, ty, tz, 'x', 16, .01, 'grey'); g.box(.62, .16, 1.0, 0, ty-.18, tz+.02, .03, 'grey'); g.box(.62, .3, .07, 0, ty, tz+.46, .014, 'grey')
    for x in (-.2, .2):
        g.box(.18, .26, .95, x, ty, tz-.15, .02, 'gun'); g.box(.12, .42, .34, x, ty+.32, tz-.2, .02, 'dark'); g.cyl(.045, .5, x, ty-.12, tz+.62, 'z', 10, .008, 'gun')
        g.lathe([(0, .3), (.075, .3), (.075, .75), (.056, .8), (.05, 1.5), (.036, 2.1), (.042, 2.12), (.082, 2.42), (.076, 2.42), (.02, 2.2), (0, 2.2)], x, ty, tz, 'z', 14, 'gun')
    return ty, tz


def single25(b, g):
    """One gun on a tall cone, a man at its shoulder rests."""
    ty, tz = 1.42, .02
    b.lathe([(0, 0), (.44, 0), (.44, .05), (.36, .08), (.2, .34), (.12, .86), (.12, 1.05), (.19, 1.08), (.19, 1.16), (0, 1.16)], ax='y', seg=22, mat='grey'); b.bolts(8, .39, 0, .05, 0, r=.018)
    for a in range(4): b.push(RY(pi/2*a+pi/4)); b.side([(.16, .06), (.39, .06), (.14, .46)], .02, 0, mat='grey'); b.pop()
    for q in (-1, 1): o = [(-.15, 1.13), (.15, 1.13), (.08, ty+.07), (-.08, ty+.07)]; b.side(o, .035, q*.13, mat='grey'); b.cyl(.055, .05, q*.16, ty, tz, 'x', 12, .008, 'grey')
    gun25(g, 0, ty, tz); g.cyl(.032, .3, 0, ty, tz, 'x', 10, .005, 'grey')
    for q in (-1, 1): g.tube([(q*.05, ty-.02, tz-.42), (q*.2, ty-.05, tz-.62), (q*.2, ty-.14, tz-.86), (q*.2, ty+.1, tz-.95)], .02, 6, 'dark')
    g.tube([(-.05, ty+.05, tz+.1), (-.14, ty+.3, tz+.1)], .012, 5, 'grey'); [g.ring(r, .006, -.14, ty+.4, tz+.1, 'z', 14, 3, 'dark') for r in (.1, .055)]
    return ty, tz


def rack28(b, g):
    """The 12 cm rocket mounting: a rack of twenty-eight short tubes, four rows of seven, between two arms on a pedestal, a man's seat to one side behind a shield. Outer shapes only."""
    ty, tz = 1.5, .0
    b.lathe([(0, 0), (.85, 0), (.85, .06), (.76, .1), (.6, .16), (.46, .3), (.42, .62), (.56, .7), (.56, .8), (0, .8)], ax='y', seg=32, mat='grey'); b.bolts(18, .8, 0, .06, 0, r=.02); b.box(1.5, .12, .7, 0, .84, 0, .03, 'grey')
    for q in (-1, 1): o = [(-.34, .84), (.34, .84), (.16, ty+.16), (-.16, ty+.16)]; b.side(o, .06, q*.7, mat='grey'); b.tube([(q*.7, y, z) for z, y in o], .018, 5, 'grey', closed=True); b.cyl(.11, .1, q*.77, ty, tz, 'x', 16, .012, 'grey')
    b.front([(-1.5, .5), (-.8, .5), (-.8, 1.9), (-1.35, 1.9), (-1.5, 1.7)][::-1], .03, .42, mat='grey'); b.tube([(-1.5, .5, .43), (-.8, .5, .43), (-.8, 1.9, .43), (-1.35, 1.9, .43), (-1.5, 1.7, .43)], .018, 5, 'grey', closed=True); b.cube(.2, .08, .05, -1.12, 1.55, .42, 'dark'); b.beam((-.7, .84, .1), (-1.2, .55, .3), .08, .08, 'grey'); b.beam((-.7, .84, -.2), (-1.15, .5, -.3), .08, .08, 'grey'); b.box(.6, .03, .5, -1.15, .5, -.05, .008, 'dark')
    b.lathe([(0, 0), (.15, 0), (.19, .04), (.17, .055), (0, .03)], -1.15, .82, -.2, 'y', 14, 'dark'); b.rod((-1.15, .5, -.2), (-1.15, .84, -.2), .03, 6, 'grey'); b.box(.28, .22, .035, -1.15, 1.06, -.42, .012, 'canvas'); b.handwheel(.15, -1.0, 1.2, .16, ax='z', mat='dark', knob=True); b.box(.2, .3, .24, -.86, 1.15, .1, .02, 'grey')
    for z in (-.62, 0, .62): g.box(1.26, .8, .05, 0, ty, z, .01, 'grey')
    for q in (-1, 1): g.box(.05, .8, 1.3, q*.62, ty, 0, .01, 'grey')
    for i in range(7):
        for j in range(4): g.lathe([(0, -.8), (.07, -.8), (.07, .84), (.057, .845), (.05, .83), (0, .92)], -.51+.17*i, ty-.285+.19*j, 0, 'z', 10, 'dark')
    g.cyl(.07, 1.36, 0, ty, tz, 'x', 14, .008, 'grey'); return ty, tz


# ---- directors, rangefinders, wireless sets -------------------------------------------------------------------------------------------------
def slits(p, r, y, n, w, h, a0=-2.4, a1=2.4, z=0.0):
    """Shuttered openings round a drum, each under its brow."""
    for i in range(n): p.push(T(0, y, z) @ RY(lerp(a0, a1, i/max(1, n-1)))); p.box(w+.12, h+.1, .06, 0, 0, r+.005, .015, 'grey'); p.cube(w, h, .02, 0, 0, r+.04, 'glass'); p.cube(w+.18, .035, .15, 0, h/2+.08, r+.07, 'grey'); p.pop()


def main_director(p, x, y, z, yaw=0.0):
    """The Type 94 low-angle director: a stepped drum, its periscopes' hoods, slits all round, a rail on its roof."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.62, 0), (1.62, .1), (1.42, .18), (1.42, .3), (1.52, .34), (1.52, 1.35), (1.42, 1.42), (1.3, 1.46), (1.3, 2.1), (1.4, 2.14), (1.4, 2.22), (.8, 2.34), (0, 2.36)], ax='y', seg=44, mat='grey'); p.bolts(26, 1.53, 0, .1, 0, r=.024)
        for v in (.42, 1.28): p.ring(1.53, .022, 0, v, 0, 'y', 44, 5, 'grey')
        slits(p, 1.52, .98, 7, .34, .2); slits(p, 1.3, 1.82, 5, .42, .22, -1.2, 1.2)
        for a in (.5, 1.5, 2.6, -.5, -1.5, -2.6): p.push(RY(a+.25)); p.box(.12, .96, .03, 0, .85, 1.523, .008, 'grey'); p.pop()
        for q in (-1, 1): p.lathe([(.2, 0), (.2, .3), (.27, .34), (.27, .6), (.2, .68), (0, .7)], q*.62, 2.28, .35, 'y', 16, 'grey'); p.cube(.2, .13, .03, q*.62, 2.78, .62, 'glass')
        p.push(RY(pi)); p.door(0, .36, 1.5, 'z+', .52, .95); p.pop(); p.lathe([(.05, 0), (.05, .9), (0, .92)], 0, 2.34, -.6, 'y', 8, 'grey')


def ha_director(p, x, y, z, yaw=0.0):
    """The Type 94 high-angle director: a round shut house, the four and a half metre rangefinder out of either side of it, sighting ports cut up its face."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.5, 0), (1.5, .1), (1.34, .18), (1.34, .3), (1.46, .34), (1.46, 1.86), (1.38, 2.0), (1.1, 2.14), (0, 2.2)], ax='y', seg=44, mat='grey'); p.bolts(26, 1.42, 0, .1, 0, r=.024); p.ring(1.47, .022, 0, .42, 0, 'y', 44, 5, 'grey'); p.ring(1.47, .022, 0, 1.8, 0, 'y', 44, 5, 'grey')
        for q in (-1, 1):
            X = 'x' if q > 0 else '-x'; p.lathe([(.42, 1.2), (.42, 1.5), (.3, 1.56), (.25, 1.6), (.25, 2.02), (.31, 2.06), (.31, 2.36), (.24, 2.4), (0, 2.4)], 0, 1.32, .12, X, 22, 'grey'); p.cube(.24, .2, .03, q*2.2, 1.32, .435, 'glass'); p.cube(.34, .035, .15, q*2.2, 1.48, .48, 'grey')
            p.push(RY(q*.5)); p.box(.34, .95, .1, 0, 1.42, 1.44, .02, 'grey'); p.cube(.2, .74, .02, 0, 1.44, 1.5, 'glass'); p.pop(); p.push(RY(q*1.15)); p.box(.3, .26, .08, 0, 1.5, 1.45, .015, 'grey'); p.cube(.18, .13, .02, 0, 1.5, 1.5, 'glass'); p.pop()
            for a in (1.9, 2.5): p.push(RY(q*a)); p.box(.1, 1.36, .03, 0, 1.1, 1.463, .008, 'grey'); [p.lathe([(.016, 0), (0, .015)], 0, .56+.2*k, 1.478, 'z', 5, 'grey') for k in range(6)]; p.pop()
            p.lathe([(.16, 0), (.16, .16), (.22, .2), (.22, .3), (.15, .36), (0, .37)], q*.6, 2.1, -.3, 'y', 14, 'grey')
        p.box(.5, .1, .5, 0, 2.2, .35, .02, 'grey'); p.push(RY(pi)); p.door(0, .36, 1.44, 'z+', .54, 1.3); p.pop()
        for k in range(5): p.push(RY(pi-.55)); p.tube([(-.15, .5+.32*k, 1.45), (-.15, .5+.32*k, 1.57), (.15, .5+.32*k, 1.57), (.15, .5+.32*k, 1.45)], .013, 4, 'rail'); p.pop()


def sight95(p, x, y, z, yaw=0.0):
    """The light guns' Type 95 sight: two men on a turning stand behind a windshield, the course-and-speed sight between them."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.42, 0), (.42, .06), (.24, .16), (.2, .5), (.3, .56), (.3, .64), (0, .64)], ax='y', seg=22, mat='grey'); p.box(1.3, .06, .8, 0, .67, -.1, .015, 'dark')
        p.box(.46, .52, .4, 0, .96, .12, .03, 'grey'); p.lathe([(.17, 0), (.17, .1), (.1, .16), (0, .17)], 0, 1.22, .12, 'y', 14, 'dark'); p.cyl(.045, .62, 0, 1.44, .2, 'z', 10, .008, 'dark'); [p.ring(r, .008, 0, 1.44, .56, 'z', 14, 3, 'dark') for r in (.13, .07)]
        for q in (-1, 1): p.rod((q*.46, .7, -.3), (q*.46, .98, -.3), .03, 6, 'grey'); p.box(.3, .05, .28, q*.46, 1.0, -.3, .02, 'canvas'); p.box(.28, .26, .04, q*.46, 1.22, -.46, .012, 'canvas'); p.handwheel(.13, q*.4, 1.05, .02, ax='z', mat='dark', knob=True); p.cyl(.03, .34, q*.4, 1.4, .22, 'z', 8, .005, 'dark')
        V = [(.78*math.sin(a), v, .1+.62*math.cos(a)) for a in [lerp(-1.35, 1.35, i/8) for i in range(9)] for v in (.7, 1.28)]; F = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(8)]; p.add(V, F, 'grey'); p.add([(a*.97, b_, c*.97) for a, b_, c in V], [f[::-1] for f in F], 'grey'); p.tube([V[2*i+1] for i in range(9)], .018, 5, 'grey')


def arm_rf(p, x, y, z, L=10.4, r=.36, yaw=0.0):
    """A long rangefinder on its turning stand: a stepped tube, its end housings with their glasses, the operators' box in the middle."""
    with p.at(T(x, y, z) @ RY(yaw)):
        h = L/2; p.lathe([(0, -h), (r, -h), (r*1.14, -h+.1), (r*1.14, -h+.9), (r, -h+1.0), (r*.92, -h+1.1), (r*.92, h-1.1), (r, h-1.0), (r*1.14, h-.9), (r*1.14, h-.1), (r, h), (0, h)], 0, 0, 0, 'x', 26, 'grey')
        for x_ in [lerp(-h+1.6, h-1.6, i/6) for i in range(7)]: p.ring(r*.95, .025, x_, 0, 0, 'x', 24, 5, 'grey')
        for q in (-1, 1): p.box(.5, .4, .1, q*(h-.52), 0, r*1.1, .02, 'grey'); p.cube(.34, .26, .03, q*(h-.52), 0, r*1.1+.06, 'glass'); p.cube(.58, .045, .24, q*(h-.52), .24, r*1.1+.08, 'grey')
        p.box(1.9, r*2+.3, r*2+.42, 0, 0, 0, .06, 'grey'); p.box(.7, .3, .1, 0, .1, r+.23, .02, 'grey'); p.cube(.52, .16, .03, 0, .1, r+.29, 'glass')


def rf15(p, x, y, z, yaw=0.0, L=1.5):
    """A small rangefinder on a pillar."""
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(.26, 0), (.26, .05), (.1, .12), (.09, 1.02), (.16, 1.06), (.16, 1.14), (0, 1.14)], ax='y', seg=14, mat='grey'); p.box(.26, .22, .24, 0, 1.24, 0, .02, 'grey'); p.lathe([(0, -L/2), (.1, -L/2), (.1, -L/2+.3), (.08, -L/2+.34), (.08, L/2-.34), (.1, L/2-.3), (.1, L/2), (0, L/2)], 0, 1.34, 0, 'x', 14, 'grey'); [p.cube(.12, .1, .02, q*(L/2-.15), 1.34, .1, 'glass') for q in (-1, 1)]


def radar21(p, x, y, z, w=3.3, h=1.75, yaw=0.0):
    """The Type 21 air search aerial: a frame of bar, its rows of dipoles before a wire screen."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for v in (0, h/3, 2*h/3, h): p.rod((-w/2, v, 0), (w/2, v, 0), .035 if v in (0, h) else .022, 5, 'dark')
        for i in range(7): u = -w/2+w*i/6; p.rod((u, 0, 0), (u, h, 0), .035 if i in (0, 6) else .02, 5, 'dark')
        for j in range(3):
            v = h*(j+.5)/3; p.rod((-w/2, v, .26), (w/2, v, .26), .016, 4, 'dark')
            for i in range(6): u = -w/2+w*(i+.5)/6; p.rod((u, v, 0), (u, v, .28), .016, 4, 'dark'); p.rod((u, v-.2, .28), (u, v+.2, .28), .02, 5, 'dark')
        for i in range(1, 18): p.rod((-w/2, h*i/18, -.02), (w/2, h*i/18, -.02), .006, 3, 'rail')
        for q in (-1, 1): p.rod((q*w*.3, .1, 0), (q*w*.3, .3, -.75), .035, 6, 'grey'); p.rod((q*w*.3, h*.8, 0), (q*w*.3, .3, -.75), .025, 5, 'grey')


def ladderway(p, x, z0, y0, z1, y1, w=.62):
    """A steep ship's ladder between two of her open decks: two stringers, its treads, a rail either side, the coaming of the hatch it goes up through."""
    n = max(4, round((y1-y0)/.29))
    for q in (-1, 1):
        a, b = (x+q*w/2, y0, z0), (x+q*w/2, y1, z1); p.beam(a, b, .035, .16, 'grey'); u = lambda t, h=.86: (x+q*w/2, lerp(y0, y1, t)+h, lerp(z0, z1, t))
        p.tube([(a[0], y0+.05, z0-(.12 if z1 > z0 else -.12)), u(.04), u(.62)], .02, 5, 'rail'); [p.rod((x+q*w/2, lerp(y0, y1, t), lerp(z0, z1, t)), u(t), .016, 4, 'rail') for t in (.2, .5)]
    for i in range(1, n): t = i/n; p.box(w-.04, .03, .17, x, lerp(y0, y1, t), lerp(z0, z1, t), .008, 'dark')


def horn22(p, x, y, z, yaw=0.0):
    """The Type 22 surface search set: its cabinet with two round horns, one over the other."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.4, 0), (.4, .06), (.3, .14), (.3, .26), (0, .26)], ax='y', seg=20, mat='grey'); p.box(.66, 1.42, .6, 0, .98, -.1, .04, 'grey'); p.box(.5, .5, .06, 0, .7, -.42, .02, 'grey')
        for v in (.62, 1.34): p.lathe([(.09, 0), (.09, .16), (.14, .24), (.3, .74), (.33, .76), (.3, .765), (.13, .3), (0, .29)], 0, v, .2, 'z', 20, 'dark')


def ladder13(p, x, y, z, h=3.6, w=.85, yaw=0.0):
    """The Type 13 set's ladder of an aerial, hung on a mast."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for q in (-1, 1): p.rod((q*w*.18, 0, 0), (q*w*.18, h, 0), .028, 5, 'dark')
        for i in range(8): v = .15+(h-.3)*i/7; p.rod((-w/2, v, .06), (w/2, v, .06), .018, 4, 'dark'); p.rod((-w*.42, v, .34), (w*.42, v, .34), .016, 4, 'dark'); p.rod((0, v, 0), (0, v, .34), .014, 4, 'dark')


def glasses(p, x, y, z, yaw=0.0, r=.08):
    """The lookouts' big twelve-centimetre glasses on their pillar."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.22, 0), (.22, .05), (.085, .12), (.075, .98), (.13, 1.02), (.13, 1.1), (0, 1.1)], ax='y', seg=12, mat='grey'); p.box(.2, .16, .2, 0, 1.17, 0, .02, 'grey')
        for q in (-1, 1): p.lathe([(0, -.3), (.045, -.3), (.05, -.12), (r, .02), (r, .3), (r*1.12, .31), (r*1.12, .38), (r*.8, .38), (r*.7, .34), (0, .34)], q*.105, 1.33, 0, 'z', 10, 'dark')


def lamp60(p, x, y, z, yaw=0.0):
    """A signalling searchlight of sixty centimetres in its fork."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.32, 0), (.32, .06), (.14, .16), (.13, .5), (.2, .56), (.2, .64), (0, .64)], ax='y', seg=18, mat='grey'); p.tube([(-.4, 1.12, 0), (-.38, .74, 0), (0, .64, 0), (.38, .74, 0), (.4, 1.12, 0)], .035, 6, 'grey')
        p.lathe([(0, -.42), (.2, -.38), (.31, -.2), (.34, .04), (.34, .32), (.36, .33), (.36, .4), (.33, .4), (.32, .36), (0, .34)], 0, 1.12, 0, 'z', 20, 'grey'); [p.cube(.6 if abs(k) < 2 else .42, .02, .03, 0, 1.12+.13*k, .38, 'dark') for k in (-2, -1, 0, 1, 2)]; p.lathe([(.05, 0), (.05, .1), (.11, .12), (.11, .18), (0, .2)], 0, 1.45, 0, 'y', 10, 'grey')


def ijn_crane(p, x, y, z, yaw=0.0, H=10.5, L=13.0, elev=.72):
    """Her aeroplane crane at her side: a slim post, a lattice jib hinged a third of the way up it, its topping wires over the post's head."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.95, 0), (.95, .1), (.75, .18), (.7, .8), (.85, .86), (.85, 1.0), (0, 1.0)], ax='y', seg=30, mat='grey'); p.bolts(18, .87, 0, .1, 0, r=.024); p.lathe([(.36, 1.0), (.34, 3.6), (.27, H-.6), (.27, H), (.36, H+.04), (.36, H+.14), (0, H+.16)], ax='y', seg=20, mat='grey')
        for v in (2.0, 3.6, 5.6, 7.6): p.ring(.36 if v < 5 else .32, .03, 0, v, 0, 'y', 20, 5, 'grey')
        y0 = 3.5; c, s = math.cos(elev), math.sin(elev); J = lambda u, a, b: (a, y0+u*s+b*c, .4+u*c-b*s); wd = lambda u: lerp(.52, .22, abs(u/L-.35)/.65 if u/L > .35 else (.35-u/L)/.35*.6)
        n = 12; R_ = [[J(L*i/n, a*wd(L*i/n), b*wd(L*i/n)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]
        for k in range(4): p.tube([r[k] for r in R_], .05, 6, 'grey')
        for i in range(n):
            for k in range(4): a, b_ = R_[i][k], R_[i+1][(k+1) % 4]; p.rod(a if (i+k) % 2 else R_[i][(k+1) % 4], b_ if (i+k) % 2 else R_[i+1][k], .024, 4, 'grey'); p.rod(R_[i][k], R_[i][(k+1) % 4], .024, 4, 'grey')
        tip = J(L, 0, 0); p.box(.5, .5, .5, *tip, .05, 'grey', RX(-elev)); [p.lathe([(.26, -.03), (.26, .03), (0, .03)], tip[0]+q*.12, tip[1]+.12, tip[2]+.2, 'x', 16, 'dark') for q in (-1, 1)]; p.box(.9, .8, .7, 0, y0, .15, .05, 'grey')
        for q in (-1, 1): p.rod((q*.2, H+.05, 0), J(L*.96, q*.2, .2), .018, 4, 'rail'); p.rod((q*.1, H+.05, 0), J(L*.6, q*.3, .4), .014, 4, 'rail')
        p.rod((tip[0], tip[1]-.1, tip[2]+.35), (tip[0], tip[1]-2.6, tip[2]+.35), .02, 4, 'rail'); p.box(.2, .4, .26, tip[0], tip[1]-2.8, tip[2]+.35, .04, 'dark'); p.tube([(tip[0], tip[1]-3.0, tip[2]+.35), (tip[0], tip[1]-3.25, tip[2]+.45), (tip[0], tip[1]-3.38, tip[2]+.32), (tip[0], tip[1]-3.26, tip[2]+.2)], .035, 6, 'dark')
        p.box(1.0, .9, .9, 0, 1.4, -.75, .05, 'grey'); p.cyl(.28, .8, 0, 1.5, -.75, 'x', 18, .02, 'dark'); rungs_(p, 0, -.3, 1.4, H-.4, .34)


# ---- what her destroyers carry ----------------------------------------------------------------------------------------------------------
def rings_(b, G, mat='grey', cap=True):
    """Plates between outlines of one count, foot to head, the last shut over."""
    n = len(G[0]); V = [p for g in G for p in g]; F = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(G)-1) for i in range(n)]; b.add(V, [f[::-1] for f in F], mat)
    if cap: b.add(G[-1], [tuple(range(n))], mat)


def slotted_(b, G, gx, w, y0, z1):
    """The walls of a gunhouse of rings with two true slots cut up its front, over its slope and into its roof as far as z1: the plate about them whole, its edges turned in."""
    from mathutils.geometry import tessellate_polygon
    n = len(G[0]); E = [q[0] for q in G]                                                    # her front edge, ring by ring
    for j in range(len(G)-1): b.add([p for q in (G[j], G[j+1]) for p in q], [(i, n+i, n+i+1, i+1) for i in range(n-1)], 'grey')
    i = next(k for k in range(len(E)-1) if E[k][1] <= y0 < E[k+1][1]); t = (y0-E[i][1])/(E[i+1][1]-E[i][1]); cut = tuple(lerp(a, c, t) for a, c in zip(E[i], E[i+1])); L = E[:i+1]+[cut]
    for a, c in zip(L, L[1:]): b.add([(-a[0], a[1], a[2]), a, c, (-c[0], c[1], c[2])], [(0, 1, 2, 3)], 'grey')
    H = [cut]+E[i+1:]
    for a, c in zip(H, H[1:]):
        for x0, x1, x2, x3 in ((-a[0], -gx-w, -gx-w, -c[0]), (-gx+w, gx-w, gx-w, -gx+w), (gx+w, a[0], c[0], gx+w)): b.add([(x0, *a[1:]), (x1, *a[1:]), (x2, *c[1:]), (x3, *c[1:])], [(0, 1, 2, 3)], 'grey')
        if c is not H[1]: [b.tube([(x0, *a[1:]), (x1, *a[1:])], .024, 4, 'grey') for x0, x1 in ((-a[0], -gx-w), (-gx+w, gx-w), (gx+w, a[0]))]
    y, z = E[-1][1:]; cap = list(G[-1])+[(x, y, v) for x, v in ((-gx-w, z), (-gx-w, z1), (-gx+w, z1), (-gx+w, z), (gx-w, z), (gx-w, z1), (gx+w, z1), (gx+w, z))]
    tri = tessellate_polygon([[Vector((x, v, 0)) for x, _, v in cap]]); up = lambda f: f if (Vector(cap[f[1]])-Vector(cap[f[0]])).cross(Vector(cap[f[2]])-Vector(cap[f[0]])).y > 0 else f[::-1]; b.add(cap, [up(tuple(f)) for f in tri], 'grey')
    P_ = [p[1:] for p in H]+[(y, z1)]                                                       # the edges turned in, black: what is seen past the shutter is dark
    for x in (-gx, gx):
        for e in (-1, 1):
            V = [(x+e*w, *p) for p in P_]+[(x+e*w, p[0]-.34, p[1]-.22) for p in P_]; m = len(P_); b.add(V, [((k, k+1, m+k+1, m+k) if e > 0 else (k, m+k, m+k+1, k+1)) for k in range(m-1)], 'black')


def turret127(b, g, low=False):
    """The destroyers' 12.7 cm/50 twin in its light gunhouse: plumb sides, round corners at the front, a face and a roof that fall away together, its heel cut up clear of
    the deck; the barrels in sleeves of canvas where they leave their slots."""
    ty, tz = 1.5, .3; W = 2.06; gx = .74
    b.lathe([(0, 0), (1.72, 0), (1.72, .1), (1.6, .14), (1.6, .24), (0, .24)], ax='y', seg=48, mat='grey'); b.bolts(30, 1.66, 0, .1, 0, r=.022); b.ring(1.74, .025, 0, .03, 0, 'y', 48, 5, 'grey')
    fr_ = [(0, 0), (1.18, 0), (1.62, -.12), (1.92, -.42), (W, -.9)]                      # her front corners: how far off, how far back of the face
    def out(y, zf, zr, k=1.0): h = [(x*k, y, zf+d) for x, d in fr_[1:]]+[(W*k, y, -.6), (W*k, y, zr+.5), (W*.93*k, y, zr+.12), (W*.8*k, y, zr)]; return h+[(-x, v, z) for x, v, z in reversed(h)]
    G = [out(.22, 2.02, -1.75), out(.62, 2.05, -2.35), out(1.0, 2.0, -2.86), out(1.75, 1.72, -2.9), out(2.2, 1.5, -2.88, .995), out(2.42, 1.2, -2.8, .97), out(2.52, .7, -2.6, .9)]
    rings_(b, G); [b.tube(q, .016, 4, 'grey', closed=True) for q in (G[0], G[2], G[5])]; b.prism([(p[0], p[2]) for p in G[0]], .2, .22, 'grey', top=False)
    face = lambda y: next(lerp(a[0][2], c[0][2], (y-a[0][1])/(c[0][1]-a[0][1])) for a, c in zip(G, G[1:]) if a[0][1] <= y <= c[0][1]+1e-6)
    ys = [.85, 1.15, 1.45, 1.75, 2.0, 2.2, 2.34, 2.42, 2.47]; roof = lambda z: lerp(2.52, 2.62, (.7-z)/3.3) if z < .7 else lerp(2.52, 2.42, (z-.7)/.5)
    for x in (-gx, gx):                                                                    # the slots: black within, a coaming round each
        q = [(y, face(y)) for y in ys]+[(2.52, .62), (2.52, .1)]; w = .3; V = [(x+e*w, y+.012, z+.022) for y, z in q for e in (-1, 1)]; b.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(q)-1)], 'black')
        for e in (-1, 1): b.tube([(x+e*w, y+.02, z+.03) for y, z in q], .035, 5, 'grey')
        for y, z in (q[0], q[-1]): b.tube([(x-w, y+.02, z+.03), (x+w, y+.02, z+.03)], .035, 5, 'grey')
    # her roof: vents, hatches, the sights' hoods, a rail of grabs round it
    for x, z, r, h in ((0, .15, .2, .3), (-1.25, -1.15, .22, .3), (1.25, -1.15, .22, .3), (0, -2.05, .2, .28)): b.lathe([(r*.6, 0), (r*.6, h*.6), (r, h*.66), (r, h*.9), (r*.6, h), (0, h*1.03)], x, roof(z)-.06, z, 'y', 16, 'grey')
    for q in (-1, 1): b.box(.66, .09, .62, q*.62, roof(-1.35), -1.4, .02, 'grey'); b.handwheel(.1, q*.62, roof(-1.35)+.09, -1.4, ax='y', mat='dark', knob=False); [b.tube([(q*(1.35+e), 2.5, z), (q*(1.35+e), 2.68, z), (q*(1.35+e), 2.68, z-.42), (q*(1.35+e), 2.5, z-.42)], .014, 4, 'rail') for e, z in ((.35, -.3), (.35, -1.9))]
    b.tube([(-1.5, 2.55, -2.55), (-1.5, 2.7, -2.55), (1.5, 2.7, -2.55), (1.5, 2.55, -2.55)], .014, 4, 'rail')
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'; b.push(T(q*W, 0, 0) @ RY(q*pi/2))                    # her side: q*u ahead of the training axis is -u here
        b.door(q*1.2, .48, .0, 'z+', .62, 1.45); b.box(.42, .34, .16, -q*.35, 1.72, .05, .03, 'grey'); b.cube(.27, .15, .02, -q*.35, 1.74, .14, 'black'); b.cube(.5, .035, .22, -q*.35, 1.93, .1, 'grey')
        b.box(.46, .32, .06, q*2.15, 1.5, .02, .012, 'grey'); [b.cube(.38, .03, .05, q*2.15, 1.39+.075*k, .055, 'dark') for k in range(4)]
        for u in (-.62, .6, 1.8): b.cube(.1, 1.7, .025, q*u, 1.25, .004, 'grey'); [b.lathe([(.014, .012), (.01, .024), (0, .026)], q*u+e, .5+.17*k, 0, 'z', 5, 'grey') for k in range(10) for e in (-.03, .03)]
        for k in range(6): v = .5+.32*k; b.tube([(q*.32-.15, v, 0), (q*.32-.15, v, .11), (q*.32+.15, v, .11), (q*.32+.15, v, 0)], .014, 4, 'rail')
        b.tube([(q*1.6, 1.0, 0), (q*1.6, 1.0, .1), (q*2.4, 1.0, .1), (q*2.4, 1.0, 0)], .014, 4, 'rail'); b.pop()
        b.push(T(q*1.73, 1.55, face(1.55)-.25) @ RY(q*.72)); b.box(.4, .32, .12, 0, 0, .03, .03, 'grey'); b.cube(.26, .15, .02, 0, 0, .1, 'black'); b.cube(.48, .035, .2, 0, .19, .08, 'grey'); b.pop()          # layer's and trainer's ports either side of the guns
        b.push(T(q*.85, .95, -2.88) @ RY(pi)); b.door(0, .04, 0, 'z+', .6, 1.12); b.pop(); rivets_(b, (q*1.95, 2.18, -2.2), (q*2.0, 2.18, .4), 16, X, .016)
    b.box(.36, .28, .1, 0, 1.62, face(1.62), .02, 'grey'); b.cube(.22, .12, .02, 0, 1.62, face(1.62)+.06, 'black')
    for x in (-gx, gx):
        apron(g, x, .27, ty, tz, 1.3, -.2, 1.3, 12, 'grey')
        prof = [(.30, 1.15), (.31, 1.3), (.27, 1.42), (.285, 1.55), (.245, 1.68), (.255, 1.82), (.21, 1.96), (.215, 2.08), (.165, 2.2), (.165, 2.26), (.125, 2.27)]; g.lathe(prof+[(0, 2.27)], x, ty, tz, 'z', 20, 'canvas'); g.ring(.172, .014, x, ty, tz+2.23, 'z', 20, 5, 'dark')
        g.lathe([(0, .9), (.155, .9), (.155, 2.6), (.138, 2.68), (.132, 3.3), (.112, 4.6), (.1, 5.24), (.106, 5.26), (.106, 5.36), (.0655, 5.36), (.0635, 5.2), (.0635, 4.6), (0, 4.6)], x, ty, tz, 'z', 22, 'grey'); g.ring(.146, .016, x, ty, tz+2.62, 'z', 22, 5, 'grey'); g.lathe([(.062, 4.7), (0, 4.71)], x, ty, tz, 'z', 14, 'black')
    return ty, tz


def tubes61(b, g):
    """The quadruple 61 cm bank in its shield: a house over the middle of four tubes, its front falling away over them, sighting ports in the slope, the tubes' spoons out ahead and
    their doors out behind."""
    h, d, r = 1.02, .79, .36; W = 1.84
    b.lathe([(0, 0), (1.5, 0), (1.5, .1), (1.34, .16), (1.34, .3), (1.42, .34), (1.42, .46), (0, .46)], ax='y', seg=48, mat='grey'); b.bolts(30, 1.43, 0, .1, 0, r=.024)
    for q in (-1, 1): b.beam((q*1.25, .5, -3.7), (q*1.25, .5, 3.6), .14, .16, 'grey')
    for z in (-3.6, -2.95, 2.9, 3.5): b.front([(-1.62, h-.05), (-1.55, .5), (1.55, .5), (1.62, h-.05)], .12, z, mat='grey'); b.front([(-1.62, h+.12), (-1.62, h-.06), (1.62, h-.06), (1.62, h+.12)], .09, z, mat='grey')
    for i in range(4):
        x = (i-1.5)*d
        b.lathe([(0, -4.36), (.16, -4.35), (.28, -4.28), (.33, -4.16), (.385, -4.12), (.385, -3.96), (r, -3.94), (r, -3.0), (.375, -2.98), (.375, -2.88), (r, -2.86), (r, 2.86), (.375, 2.88), (.375, 2.98), (r, 3.0), (r-.004, 3.5), (.38, 3.52), (.38, 3.62), (.33, 3.62), (.328, 2.9), (0, 2.9)], x, h, 0, 'z', 20, 'grey'); b.lathe([(.322, 3.0), (0, 3.02)], x, h, 0, 'z', 16, 'black')
        n, m = 5, 9; V = []; w_ = lambda t: r*(1-.3*t*t)                                    # her spoon: the upper half of the tube run on, drawing in to its lip
        for k in range(n+1):
            t = k/n; z = 3.6+1.0*t; A = lerp(pi*.52, pi*.36, t)
            for e in (0, .02):
                for j in range(m+1): a = pi/2-A+2*A*j/m; V.append((x+(w_(t)-e)*math.cos(a), h+(r-e)*math.sin(a), z))
        M = 2*(m+1); F = []
        for k in range(n):
            for j in range(m): F += [(k*M+j, k*M+j+1, (k+1)*M+j+1, (k+1)*M+j), (k*M+m+1+j, (k+1)*M+m+1+j, (k+1)*M+m+2+j, k*M+m+2+j)]
            F += [(k*M, (k+1)*M, (k+1)*M+m+1, k*M+m+1), (k*M+m, k*M+2*m+1, (k+1)*M+2*m+1, (k+1)*M+m)]
        b.add(V, F+[(n*M+j, n*M+j+1, n*M+m+2+j, n*M+m+1+j) for j in range(m)], 'grey')
        b.handwheel(.16, x, h, -4.44, ax='z', mat='dark', knob=False); [b.cube(.06, .06, .12, x+.365*math.cos(a), h+.365*math.sin(a), -4.05, 'dark') for a in [2*pi*k/6+.3 for k in range(6)]]; b.box(.12, .16, .2, x, h+.4, -4.0, .015, 'dark')
        b.lathe([(0, -3.92), (.08, -3.9), (.11, -3.84), (.11, -3.1), (.08, -3.04), (0, -3.02)], x, h+.46, 0, 'z', 14, 'grey'); b.tube([(x, h+.46, -3.9), (x, h+.46, -4.02), (x, h+.36, -4.1)], .03, 6, 'dark')
    # her shield: foot, the knuckle over the tubes, the slope of the front, the roof
    def o(y, zf, zr, k, nose=.62): p = [(W*nose*k, y, zf), (W*k, y, zf-.85), (W*k, y, zr+.5), (W*.82*k, y, zr)]; return p+[(-x, v, z) for x, v, z in reversed(p)]
    G = [o(.46, 2.72, -2.8, 1), o(1.42, 2.78, -2.8, 1), o(1.62, 2.55, -2.8, 1), o(2.32, 1.3, -2.72, .965), o(2.42, 1.05, -2.6, .93)]; rings_(b, G)
    [b.tube(q, .018, 4, 'grey', closed=True) for q in (G[0], G[1], G[3])]; b.prism([(p[0], p[2]) for p in G[0]], .44, .46, 'grey', top=False)
    sl = math.atan2(2.55-1.3, 2.32-1.62)
    for x in (-.62, 0, .62): b.push(T(x, 1.99, 1.89) @ RX(-sl)); b.box(.4, .34, .06, 0, 0, .02, .015, 'grey'); b.cube(.27, .2, .02, 0, 0, .058, 'black'); b.cube(.46, .03, .1, 0, .2, .06, 'grey'); b.pop()          # the captain's, the trainer's and the gyro man's ports
    for x, z, rr in ((.0, .2, .3), (.9, -.35, .2), (-.9, -.35, .2), (.65, -1.7, .24), (-.65, -1.7, .24)): b.lathe([(rr, 0), (rr, .07), (rr*.85, .1), (0, .11)], x, 2.41, z, 'y', 18, 'grey')
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'; b.push(T(q*W, 0, 0) @ RY(q*pi/2)); b.door(q*.55, .52, 0, 'z+', .6, 1.42); [b.cube(.09, 1.6, .025, q*u, 1.28, .0, 'grey') for u in (-1.4, -.25, 1.45)]
        for k in range(6): v = .62+.31*k; b.tube([(q*2.0-.15, v, 0), (q*2.0-.15, v, .1), (q*2.0+.15, v, .1), (q*2.0+.15, v, 0)], .014, 4, 'rail')
        b.pop(); rivets_(b, (q*(W+.002), 1.36, -2.2), (q*(W+.002), 1.36, 1.7), 24, X, .016); b.tube([(q*(W+.01), 1.02, -1.75), (q*(W+.1), 1.02, -1.75), (q*(W+.1), 1.02, 1.5), (q*(W+.01), 1.02, 1.5)], .014, 4, 'rail')
        for z in (-2.4, -1.2, 0, 1.0): b.rod((q*W*.9, 2.4, z), (q*W*.9, 2.78, z), .014, 4, 'rail')
        b.tube([(q*W*.9, 2.76, z) for z in (-2.4, 1.0)], .012, 4, 'rail')
    b.tube([(-W*.9, 2.76, -2.4), (W*.9, 2.76, -2.4)], .012, 4, 'rail'); b.push(T(.0, .55, -2.81) @ RY(pi)); b.box(.7, .5, .05, 0, 1.1, 0, .012, 'grey'); b.pop()
    return h, 0.0


def y_gun(p, x, y, z):
    """The Type 94 thrower: two short barrels out of one foot, one over either side, a charge on the stalk in each."""
    with p.at(T(x, y, z)):
        p.lathe([(.46, 0), (.46, .06), (.3, .12), (.26, .42), (.2, .6), (0, .62)], ax='y', seg=20, mat='grey'); p.bolts(8, .4, 0, .06, 0, r=.02); p.box(.24, .3, .24, 0, .5, -.34, .03, 'dark')
        for q in (-1, 1):
            a = D(50); u = lambda t, e=0: (q*(t*math.cos(a)-e*math.sin(a)), .38+t*math.sin(a)+e*math.cos(a), 0); p.tube([u(0), u(.62), u(.63), u(.74)], .125, 14, 'grey'); p.tube([u(.6), u(.7)], .15, 14, 'grey'); p.tube([u(.74), u(1.02)], .055, 8, 'dark')
            c = u(1.27); p.lathe([(0, -.39), (.2, -.39), (.225, -.36), (.225, .36), (.2, .39), (0, .39)], *c, 'z', 18, 'dark'); [p.ring(.23, .012, c[0], c[1], c[2]+k, 'z', 18, 4, 'dark') for k in (-.2, .2)]
            for k in (-.24, .24): p.tube([(c[0]-q*.24*math.sin(a+s_), c[1]-.24*math.cos(a+s_)*1.0, k) for s_ in (-1.2, -.6, 0, .6, 1.2)], .018, 5, 'grey')


def charge_rack(p, x, y, z, n=5, yaw=0.0):
    """Type 95 charges stowed on end along a rail, a strap over them."""
    with p.at(T(x, y, z) @ RY(yaw)):
        L_ = .52*n
        for q in (-1, 1): p.beam((-L_/2, .05, q*.2), (L_/2, .05, q*.2), .05, .06, 'grey'); p.tube([(-L_/2-.05, 0, q*.27), (-L_/2-.05, .62, q*.27), (L_/2+.05, .62, q*.27), (L_/2+.05, 0, q*.27)], .018, 5, 'grey')
        for i in range(n): u = (i-(n-1)/2)*.52; p.lathe([(.2, .08), (.225, .11), (.225, .83), (.2, .86), (0, .86)], u, 0, 0, 'y', 16, 'dark'); p.lathe([(.07, .86), (.07, .92), (0, .92)], u, 0, 0, 'y', 8, 'grey'); [p.ring(.23, .012, u, v, 0, 'y', 16, 4, 'dark') for v in (.3, .64)]


def reload_locker(p, x, y, z, L=8.9, sg=1, doors_=5):
    """A torpedo's spare in its long low house on her deck: plated, a planked lid, small doors along its side."""
    w, h = 1.5, 1.12
    p.box(w, h, L, x, y+h/2, z, .03, 'grey'); p.box(w+.1, .07, L+.1, x, y+h+.03, z, .02, 'wood')
    for k in range(int(L/.9)): p.cube(w+.11, .012, .03, x, y+h+.072, z-L/2+.5+.9*k, 'dark')
    for q in (-1, 1): p.tube([(x+q*(w/2+.05), y+h+.07, z-L/2-.05), (x+q*(w/2+.05), y+h+.07, z+L/2+.05)], .025, 5, 'grey'); p.tube([(x+q*(w/2+.01), y+.06, z-L/2), (x+q*(w/2+.01), y+.06, z+L/2)], .035, 5, 'grey')
    p.push(T(x+sg*w/2, y, z) @ RY(sg*pi/2))
    for i in range(doors_):
        u = -L/2+L*(i+.5)/doors_; p.box(.72, .46, .05, u, .66, .015, .03, 'grey'); [p.box(.07, .1, .05, u+e*.24, .92, .05, .01, 'dark') for e in (-1, 1)]; p.tube([(u-.1, .5, .04), (u-.1, .5, .1), (u+.1, .5, .1), (u+.1, .5, .04)], .012, 4, 'dark')
        p.cube(.07, 1.0, .025, u-L/doors_/2, .56, .008, 'grey') if i else None
    p.pop(); [p.lathe([(.09, 0), (.09, .22), (.14, .25), (.14, .33), (0, .36)], x+q*.4, y+h+.06, z+k*L*.42, 'y', 12, 'grey') for q, k in ((-1, 1), (1, -1))]


def torpedo_gantry(p, sg, x0, x1, y0, y1, z, top=None):
    """The frame that hoists torpedoes: a tapered post of plate with holes cut in it, an arm run inboard from its head, the trolley on it."""
    w0, w1 = .62, .34; f = lambda e, t: sg*(x1+e*lerp(w0, w1, t)/2)
    p.front([(f(-1, 0), y0), (f(1, 0), y0), (f(1, 1), y1), (f(-1, 1), y1)][::sg], .05, z-.16, mat='grey'); p.front([(f(-1, 0), y0), (f(1, 0), y0), (f(1, 1), y1), (f(-1, 1), y1)][::sg], .05, z+.16, mat='grey')
    for e in (-1, 1): p.beam((f(e, 0), y0, z), (f(e, 1), y1, z), .05, .36, 'grey')
    for k in range(4): t = (k+.6)/4.4; [p.lathe([(.15, 0), (.15, .012), (0, .012)], sg*x1, lerp(y0, y1, t), z+q*.185, 'z' if q > 0 else '-z', 14, 'black') for q in (-1, 1)]; [p.ring(.155, .018, sg*x1, lerp(y0, y1, t), z+q*.19, 'z', 14, 4, 'grey') for q in (-1, 1)]
    a, b_ = (sg*(x1+.35), y1+.12, z), (sg*x0, (top or y1)+.12, z); p.beam(a, b_, .42, .06, 'grey'); p.beam((a[0], a[1]-.26, z), (b_[0], b_[1]-.26, z), .3, .05, 'grey'); p.beam((a[0], a[1]-.13, z), (b_[0], b_[1]-.13, z), .05, .24, 'grey')
    n = max(3, round(abs(x1-x0)/.55))
    for i in range(n): t = (i+.5)/n; c = [lerp(a[k], b_[k], t) for k in range(3)]; p.lathe([(.13, 0), (.13, .008), (0, .008)], c[0], c[1]+.03, c[2], 'y', 12, 'black'); p.ring(.135, .016, c[0], c[1]+.035, c[2], 'y', 14, 4, 'grey')
    c = [lerp(a[k], b_[k], .3) for k in range(3)]; p.box(.3, .26, .3, c[0], c[1]-.42, z, .03, 'dark'); p.rod((c[0], c[1]-.5, z), (c[0], c[1]-1.0, z), .014, 4, 'rail'); p.box(.14, .2, .1, c[0], c[1]-1.05, z, .02, 'dark'); p.cube(1.0, .04, .8, sg*x1, y0+.02, z, 'grey')


def director94(p, x, y, z, yaw=0.0):
    """The Type 94 director of her destroyers, its three-metre rangefinder in the same box: a many-sided house on a ring, doors and flaps all over it."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.25, 0), (1.25, .1), (1.1, .16), (1.1, .34), (0, .34)], ax='y', seg=36, mat='grey'); p.bolts(20, 1.18, 0, .1, 0, r=.022); o = [(.72, 1.42), (1.24, 1.02), (1.3, -.7), (.86, -1.3)]
        f = lambda k, y_: [(x_*k, y_, z_*k) for x_, z_ in mirror(o)]; rings_(p, [f(.93, .32), f(1, .5), f(1, 1.86), f(.95, 1.98)][::1]) if False else p.prism(mirror(o), .34, 1.9, 'grey'); [p.tube([(a, v, c) for a, c in mirror(o)], .022, 4, 'grey', closed=True) for v in (.36, 1.9)]; p.prism([(a*.93, c*.93) for a, c in mirror(o)], 1.9, 1.98, 'grey')
        for q in (-1, 1):                                                                  # the rangefinder's ears, boxed; the sights' ports; the doors in her sides
            p.box(.5, .56, .66, q*1.5, 1.42, .1, .04, 'grey'); p.box(.36, .4, .08, q*1.5, 1.42, .45, .02, 'grey'); p.cube(.24, .27, .02, q*1.5, 1.42, .5, 'glass'); p.cube(.44, .035, .2, q*1.5, 1.66, .5, 'grey')
            p.push(T(q*1.27, .34, -.2) @ RY(q*(pi/2+.02))); p.door(q*.18, .06, 0, 'z+', .56, 1.22); p.pop(); p.push(T(q*.98, 1.36, 1.22) @ RY(q*.92)); p.box(.36, .4, .08, 0, 0, .02, .02, 'grey'); p.cube(.24, .26, .02, 0, 0, .07, 'glass'); p.cube(.42, .035, .16, 0, .23, .08, 'grey'); p.pop()
            [p.tube([(q*1.31, v, -.62), (q*1.41, v, -.62), (q*1.41, v, -.9), (q*1.22, v, -.9)], .013, 4, 'rail') for v in (.6, .9, 1.2, 1.5)]
        for u in (-.34, .34): p.push(T(u, 1.36, 1.42)); p.box(.42, .52, .08, 0, 0, .02, .02, 'grey'); p.cube(.28, .36, .02, 0, 0, .07, 'glass'); p.cube(.5, .04, .2, 0, .3, .08, 'grey'); p.pop()
        p.push(T(0, .4, -1.3) @ RY(pi)); p.door(0, 0, 0, 'z+', .56, 1.25); p.pop(); p.box(.7, .1, .6, .3, 2.02, -.35, .03, 'grey'); p.lathe([(.18, 0), (.18, .24), (.26, .28), (.26, .4), (.16, .48), (0, .5)], -.55, 1.96, -.3, 'y', 16, 'grey')
        p.box(1.5, .3, .36, 0, 2.15, .62, .04, 'grey'); p.cyl(.13, 1.9, 0, 2.2, .62, 'x', 14, .02, 'grey')


def turret100(b, g):
    """The 10 cm/65 twin of her anti-aircraft destroyers in its light gunhouse: a blunt many-sided wall, a hipped roof of riveted plates that rises to a small flat, two
    slots up its front and over the slope so the barrels can point straight up."""
    ty, tz = 2.0, 1.05; gx = .47; w = .27
    b.lathe([(0, 0), (2.3, 0), (2.3, .1), (2.14, .16), (2.14, .4), (0, .4)], ax='y', seg=52, mat='grey'); b.bolts(34, 2.22, 0, .1, 0, r=.022); b.ring(2.32, .025, 0, .03, 0, 'y', 52, 5, 'grey')
    R = [[(1.42, .34, 3.12), (2.2, .34, 2.72), (2.68, .34, 1.62), (2.86, .34, .2), (2.8, .34, -1.2), (2.42, .34, -2.35), (1.75, .34, -2.95), (.9, .34, -3.12)],
         [(1.4, .58, 3.08), (2.18, .58, 2.68), (2.67, .58, 1.6), (2.86, .58, .2), (2.8, .58, -1.2), (2.42, .58, -2.36), (1.75, .58, -2.97), (.9, .58, -3.14)],
         [(1.3, 2.08, 2.78), (2.08, 2.08, 2.4), (2.6, 2.08, 1.45), (2.82, 2.08, .15), (2.78, 2.08, -1.2), (2.4, 2.08, -2.35), (1.74, 2.08, -2.95), (.9, 2.08, -3.12)],
         [(1.25, 2.18, 2.7), (2.02, 2.19, 2.32), (2.54, 2.2, 1.4), (2.76, 2.21, .13), (2.72, 2.21, -1.18), (2.34, 2.21, -2.28), (1.69, 2.21, -2.86), (.87, 2.21, -3.02)],
         [(.84, 3.16, .5), (1.02, 3.16, .36), (1.12, 3.16, .1), (1.14, 3.16, -.25), (1.12, 3.16, -.6), (1.0, 3.16, -.92), (.8, 3.16, -1.12), (.5, 3.16, -1.2)]]
    G = [q+[(-x, y, z) for x, y, z in reversed(q)] for q in R]; [b.tube(q, r, 4, 'grey', closed=True) for q, r in ((G[0], .018), (G[1], .016))]; [b.tube(q, r, 4, 'grey') for q, r in ((G[3], .024), (G[4], .02))]; b.prism([(p[0], p[2]) for p in G[0]], .32, .34, 'grey', top=False); slotted_(b, G, gx, w, 1.44, -.35)
    b.tube([(x*1.002, 1.62, lerp(z0, z1, .7)) for (x, _, z0), (_, _, z1) in zip(G[1], G[2])], .014, 4, 'grey')
    for i in range(16):                                                                    # her plates' seams, up the wall and up the hips of the roof, a row of rivets either side
        a, c = G[1][i], G[2][i]; b.tube([a, c], .016, 4, 'grey'); a, c = G[3][i], G[4][i]; b.tube([a, c], .02, 4, 'grey'); d = G[3][(i+1) % 16], G[4][(i+1) % 16]
        if i in (0, 15): continue
        for t in [k/12 for k in range(1, 12)]:
            for f in (.05, .95): p = [lerp(lerp(a[k], c[k], t), lerp(d[0][k], d[1][k], t), f) for k in range(3)]; b.lathe([(.016, .0), (.012, .014), (0, .018)], p[0], p[1]+.002, p[2], 'y', 5, 'grey')
    for i in range(1, 15):
        a, c = G[2][i], G[2][i+1]
        n = max(3, round(math.dist(a, c)/.16)); [b.lathe([(.014, 0), (.01, .014), (0, .016)], *[lerp(a[k], c[k], (j+.5)/n)*(1.001 if k != 1 else 1)-(.1 if k == 1 else 0) for k in range(3)], 'x' if a[0]+c[0] > 0 else '-x', 5, 'grey') for j in range(n)] if abs(a[0]+c[0]) > 3.8 else None
    fw = lambda y: lerp(3.08, 2.78, (y-.58)/1.5) if y <= 2.08 else lerp(2.7, .5, (y-2.18)/.98) if y > 2.18 else 2.74
    for x in (-gx, gx):
        q = [(y, fw(y)) for y in (1.44, 2.08, 2.18, 3.16)]+[(3.16, -.35)]
        for e in (-1, 1): b.tube([(x+e*w, y+.025, z+.03) for y, z in q], .038, 6, 'grey')
        for y, z in (q[0], q[-1]): b.tube([(x-w, y+.025, z+.03), (x+w, y+.025, z+.03)], .038, 6, 'grey')
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'
        for y, z, u in ((1.76, 1.75, 1.35), (1.8, -.15, 1.52), (1.8, -1.75, 1.75)):          # the round hooded ports down her side, their lids turned up
            x = next(lerp(a[0], c[0], (a[2]-z)/(a[2]-c[2])) for a, c in zip(R[1], R[1][1:]) if a[2] >= z >= c[2])-.02*(y-.58); b.push(T(q*x, y, z) @ RY(q*u)); b.lathe([(.2, -.05), (.2, .05), (.16, .07), (.16, .02), (0, .02)], ax='z', seg=18, mat='grey'); b.lathe([(.15, .03), (0, .03)], ax='z', seg=16, mat='black'); b.push(T(0, .17, .07) @ RX(-1.0)); b.lathe([(.19, 0), (.19, .03), (0, .04)], 0, .13, 0, 'z', 18, 'grey'); b.pop(); b.pop()
        b.push(T(q*1.86, 1.5, 2.72) @ RY(q*.48) @ RX(-.16)); b.box(.4, .36, .12, 0, 0, .03, .03, 'grey'); b.cube(.27, .19, .02, 0, 0, .1, 'black'); b.cube(.48, .035, .2, 0, .22, .08, 'grey'); b.pop()     # the layer's and the trainer's sights
        b.push(T(q*2.62, 0, -1.78) @ RY(q*1.88)); b.door(0, .42, .02, 'z+', .62, 1.5); b.pop(); b.box(.3, .34, .16, q*1.98, 1.84, -2.8, .03, 'grey', RY(q*2.42))
        for k in range(8): t = k/7; y = lerp(.6, 2.0, t); b.tube([(q*2.86, y, -.62), (q*2.96, y, -.62), (q*2.94, y, -.96), (q*2.84, y, -.96)], .013, 4, 'rail')
        for k in range(4): t = (k+.6)/4.4; y, x = lerp(2.21, 3.16, t), lerp(2.74, 1.13, t); b.tube([(q*x, y, -.5), (q*(x+.05), y+.1, -.5), (q*(x+.05), y+.1, -.86), (q*x, y, -.86)], .013, 4, 'rail')
        b.tube([(q*1.15, 3.16, .3), (q*1.15, 3.32, .3), (q*1.15, 3.32, -.75), (q*1.15, 3.16, -.75)], .013, 4, 'rail')
    b.push(T(0, .4, -3.13) @ RY(pi)); b.door(0, 0, .0, 'z+', .7, 1.55); b.pop()
    for x, z, r, h in ((0, -.85, .2, .26), (.68, -.7, .17, .24), (-.68, -.7, .17, .24)): b.lathe([(r*.6, 0), (r*.6, h*.6), (r, h*.66), (r, h*.9), (r*.6, h), (0, h*1.03)], x, 3.14, z, 'y', 16, 'grey')
    b.push(T(0, 2.83, 1.24) @ RX(.46)); b.box(.32, .1, .5, 0, .03, 0, .02, 'grey'); b.pop(); b.tube([(-2.3, .44, 2.72), (-2.42, .44, 2.95), (2.42, .44, 2.95), (2.3, .44, 2.72)], .016, 5, 'rail') if False else None
    for x in (-gx, gx):
        apron(g, x, w-.07, ty, tz, .77, -1.7, 2.6, 28, 'grey')
        prof = [(.235, 1.3), (.25, 1.45), (.215, 1.58), (.23, 1.7), (.19, 1.84), (.2, 1.96), (.155, 2.1), (.155, 2.16), (.115, 2.17)]; g.lathe(prof+[(0, 2.17)], x, ty, tz, 'z', 20, 'canvas'); g.ring(.162, .012, x, ty, tz+2.13, 'z', 20, 5, 'dark')
        g.lathe([(0, .75), (.14, .75), (.14, 2.5), (.122, 2.6), (.116, 3.3), (.098, 4.5), (.086, 5.52), (.092, 5.54), (.092, 5.65), (.053, 5.65), (.051, 5.4), (.051, 5.0), (0, 5.0)], x, ty, tz, 'z', 22, 'grey'); g.ring(.13, .014, x, ty, tz+2.55, 'z', 22, 5, 'grey'); g.lathe([(.05, 5.1), (0, 5.11)], x, ty, tz, 'z', 12, 'black')
    return ty, tz


def horns22(p, x, y, z):
    """The surface search set: its two horns, one a step over the other, on their turning head."""
    p.lathe([(.42, 0), (.42, .06), (.34, .1), (.34, .4), (.42, .44), (.42, .5), (0, .5)], x, y, z, 'y', 24, 'grey'); [p.cube(.07, .28, .03, x+.345*math.sin(a), y+.26, z+.345*math.cos(a), 'dark') for a in [2*pi*k/10 for k in range(10)]]; p.box(.46, 1.5, .4, x, y+1.24, z-.26, .04, 'grey')
    for u, v, l in ((.2, .84, 1.5), (-.16, 1.56, 1.3)):
        p.lathe([(.08, -.1), (.08, .12), (.12, .2), (.24, l*.75), (.33, l), (.34, l+.01), (.31, l), (.1, .24), (0, .22)], x+u, y+v, z+.05, 'z', 24, 'grey'); p.lathe([(.29, l-.06), (0, l*.4)], x+u, y+v, z+.05, 'z', 18, 'black'); p.tube([(x+u, y+v, z-.05), (x+u*.6, y+v-.2, z-.2)], .06, 7, 'grey')


KINDS = {'c20': (case20, 1), 'h120t': (twin120, 2), 't203e': (turret203, 2), 't203er': (turret203r, 2), 's120': (single120, 1), 'aa13d': (twin13j, 2), 's127': (single127, 1), 't100': (turret100, 2), 't127c': (turret127, 2), 'tt4j': (tubes61, 4), 't46': (turret46, 3), 't155': (turret155, 3), 't155m': (turret155m, 3), 't155p': (turret155p, 3), 't203em': (turret203m, 2), 't100s': (turret100, 2), 'm40t5': (twin40, 2), 'h127s': (twin127s, 2), 'aa25ts': (triple25s, 3), 't36a': (turret36a, 2), 't36': (turret36, 2), 't36r': (turret36r, 2), 't41a': (turret41a, 2), 't41': (turret41, 2), 't41r': (turret41r, 2), 'c14': (case14, 1), 'c15': (case15, 1), 'h127t': (twin127, 2), 'aa25t': (triple25, 3), 'aa25d': (twin25, 2), 'aa25s': (single25, 1), 'rk12': (rack28, 28)}


# ---- what her upperworks are put together with -------------------------------------------------------------------------------------------
def whole(o): return o+[(-x, z) for x, z in reversed(o)]


def skin(p, sg, lo, hi, mat='grey', n=1, th=.05):
    """Plating stretched between a foot and a head line, both (x to her side, y, z) running aft: its outside, and its back."""
    m = len(lo); V, F = [], []
    for d in (0, th):
        o = len(V); V += [(sg*(lerp(a[0], b[0], k/n)-d), lerp(a[1], b[1], k/n), lerp(a[2], b[2], k/n)) for k in range(n+1) for a, b in zip(lo, hi)]
        for k in range(n):
            for i in range(m-1): q = (o+k*m+i, o+k*m+i+1, o+(k+1)*m+i+1, o+(k+1)*m+i); F.append(q[::-1] if (sg > 0) == (not d) else q)
    p.add(V, F, mat)


def lit(p, a, b, v, step, r=.16, sg=(1, -1), off=.5, skip=()):
    """Scuttles spaced `step` along a wall from a to b."""
    n = max(1, round(math.dist(a, b)/step)); ports(p, a, b, v, [(i+off)/n for i in range(n) if i not in skip], r, sg)


def flat(p, o, y, scr=1.15, every=1.05, skirt=0.0, k=.72, mid=0.0, rail=False, wind=None, plates=True, mat='deck'):
    """A platform of her tower: its plate, its screen round it on both sides, the plating that flares up under it from the tower (`skirt` deep,
    drawn in to `k` of its size about z = mid), the deflector along its lip."""
    deck_plate(p, mirror(o), y, .1, mat); f = whole(o); shield(p, f, y-.1, y+scr, every=every)
    if skirt: p.loft([[(x*.985, y-.11, mid+(z-mid)*.985) for x, z in mirror(o)], [(x*k, y-skirt, mid+(z-mid)*k) for x, z in mirror(o)]], 'grey', caps=False)
    if rail: q = outset(f, -.03); p.tube([(x, y+scr+.42, z) for x, z in q], .022, 5, 'rail'); [p.rod((x, y+scr-.02, z), (x, y+scr+.42, z), .018, 4, 'rail') for x, z in q]
    if wind: q = [(x, z) for x, z in o if z >= wind]; windscreen(p, whole(q), y+scr)
    if plates: plated(p, f, y-.06, y+scr-.06, 1.5)
    if o[0][0] > .3: lines_on(p, [(-o[0][0], o[0][1]), (o[0][0], o[0][1])], y, every=1.1)


def props(p, pts, y0, y1, r=.09):
    """Tubes that prop a platform: (x0, z0) at y0 to (x1, z1) at y1, both sides."""
    for (a, b), (c, d) in pts:
        for s in (1, -1): p.rod((s*a, y0, b), (s*c, y1, d), r, 8, 'grey')


def scoop(p, o, y, drop, every, inner, th=.05):
    """Knees under a platform's rim, drawn in toward its tower: inner(x, z) the foot of each."""
    f = o; L_ = [0]
    for a, b in zip(f, f[1:]): L_.append(L_[-1]+math.dist(a, b))
    s = every/2
    while s < L_[-1]:
        i = max(j for j in range(len(f)-1) if L_[j] <= s); t = (s-L_[i])/(L_[i+1]-L_[i]); x, z = lerp(f[i][0], f[i+1][0], t), lerp(f[i][1], f[i+1][1], t); a = inner(x, z)
        for sg in (1, -1): bracket(p, (sg*a[0], a[1]), (sg*x*.985, z), y, drop, th)
        s += every
