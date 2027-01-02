"""Steel Currents: Naval Battles. What the German navy's heavy ships carry, each piece in its
own frame: foot at the origin, laid level along +Z. A mounting's function draws what trains
into `b` and what elevates about (0, ty, tz) into `g`, and gives (ty, tz), as usn.py's do.

Off photographs of the time (Bismarck at Blohm & Voss, 1940), the plates of the American
navy's recognition book of 1942 and the guns' published sizes. Outer shapes for a game:
nothing inside them is drawn."""
from mathutils import Matrix
from common import *
from usn_cruiser import launch, pole


def house_(p, S, mat='grey', bead=.03):
    """A gunhouse of flat plates, section by section from its rear to its face: (z, foot, half-breadth,
    height of the knuckle, half-breadth of the roof, height of the roof). Rolled angles along its edges."""
    V = []
    for z, f, w, k, r, h in S: V += [(w, f, z), (w, k, z), (r, h, z), (-r, h, z), (-w, k, z), (-w, f, z)]
    n = len(S); F_ = [(i*6+j, (i+1)*6+j, (i+1)*6+(j+1) % 6, i*6+(j+1) % 6) for i in range(n-1) for j in range(6)]+[tuple(range(6)), tuple(range((n-1)*6, n*6))[::-1]]
    p.add(V, F_, mat)
    if not bead: return
    for q in (1, -1):
        p.tube([(q*w, k, z) for z, f, w, k, r, h in S], bead, 5, mat); p.tube([(q*r, h, z) for z, f, w, k, r, h in S], bead, 5, mat); p.tube([(q*w, f+.02, z) for z, f, w, k, r, h in S], bead*1.2, 5, mat)


def on_slope(S, z, t, q=1):
    """A place on a gunhouse's sloping upper plate: `t` of the way from its knuckle to its roof, and how that plate leans."""
    a = next((i for i in range(len(S)-1) if S[i][0] <= z <= S[i+1][0]), 0); u = (z-S[a][0])/(S[a+1][0]-S[a][0]); w, k, r, h = (lerp(S[a][i], S[a+1][i], u) for i in (2, 3, 4, 5)); return q*lerp(w, r, t), lerp(k, h, t), math.atan2(w-r, h-k)


def barrel(g, x, ty, tz, prof, bore, L, seg=28, mat='smooth'):
    """prof: [(radius, metres ahead of the trunnion)] to the muzzle at L, hollow at its mouth."""
    r = prof[-1][0]; g.lathe([(0, prof[0][1])]+prof+[(r*1.07, L-.32), (r*1.09, L-.24), (r*1.09, L-.06), (r*1.02, L), (bore*1.05, L), (bore, L-.12), (bore, L-1.2), (0, L-1.2)], x, ty, tz, 'z', seg, mat)


def bag(b, x, ty, z0, w, h, z1, r, n=28, lean=0.0, mat='canvas'):
    """The leather boot round a barrel: it fills the tall slot in the shield's face, stands out of it in a hump over the
    barrel, and is gathered down on to it in folds. w, h: half the slot's width and height; lean: how far the face lies back."""
    R = []; up = h*.34
    for t, e, f in ((0, 0, 0), (.1, .06, .03), (.22, .18, .12), (.34, .38, .32), (.45, .58, .55), (.56, .74, .74), (.68, .85, .86), (.8, .92, .93), (.92, .98, .98), (.97, 1.02, 1.02), (1, 1, 1)):
        q = []
        for i in range(n):
            a = 2*pi*i/n; c, s = math.cos(a), math.sin(a); u = 1/max((abs(c)**4+abs(s)**4)**.25, 1e-6); fold = 1+.035*math.sin(t*19+.6*math.sin(2*a))*min(1, 5*t)*(1 if t < .9 else 0)
            Y = s*u*h+(up if s > 0 else up*.25)*(1 if True else 0); q.append((x+lerp(c*u*w, c*r, e)*fold, ty+lerp(Y, s*r, f)*fold, lerp(z0-lean*Y, z1, t)))
        R.append(q)
    b.loft(R, mat, caps=False); b.tube(R[-2], .03 if w > .5 else .014, 5, 'dark', closed=True)


def slate(*ps):
    """A mounting's own dark slate grey, over every plate and barrel of it."""
    for p in ps:
        if 'slate' not in p.mats: p.mats.append('slate')
        k, g = p.mats.index('slate'), [p.mats.index(q) for q in ('grey', 'smooth', 'gun') if q in p.mats]; p.M[:] = [k if m in g else m for m in p.M]


def topcoat(p, y, keep=None, mat='deck'):
    """The dark grey laid on what the sky sees of a gunhouse: every grey face of `p` that lies above y."""
    if mat not in p.mats: p.mats.append(mat)
    k, g = p.mats.index(mat), [p.mats.index(q) for q in ('grey', 'smooth') if q in p.mats]
    for i, f in enumerate(p.F):
        if p.M[i] in g:
            c = [sum(p.V[j][a] for j in f)/len(f) for a in range(3)]
            if c[1] > y and not (keep and keep(*c)): p.M[i] = k


def boot(g, x, ty, z0, z1, r, S, mat='canvas', n=24, beads=(.2, .36, .52, .68)):
    """A leather boot as she wore it: tall and narrow where it leaves the port, humped up over the barrel, then falling in
    a hollow curve on to it. S: (share of its length, half-width, top above the bore, foot below it), from port to barrel."""
    R = []; m = 18
    def at_(t):
        i = next((i for i in range(len(S)-1) if S[i][0] <= t <= S[i+1][0]), len(S)-2); a, b_ = S[i], S[i+1]; u = (t-a[0])/(b_[0]-a[0]); u = u*u*(3-2*u); return [lerp(a[k], b_[k], u) for k in (1, 2, 3)]
    for j in range(m+1):
        t = j/m; w, up, dn = at_(t); e = lerp(3.4, 2.0, min(1, t*1.25)); fold = 1-.045*max([math.exp(-((t-c)/.028)**2) for c in beads]+[0]); q = []
        for i in range(n):
            a = 2*pi*i/n; c, d = math.cos(a), math.sin(a); u = 1/(abs(c)**e+abs(d)**e)**(1/e); sag = 1+.012*math.sin(5*a+9*t); mid, half = (up-dn)/2, (up+dn)/2
            q.append((x+c*u*w*fold*sag, ty+mid+d*u*half*fold*sag, lerp(z0, z1, t)-(.16*(z1-z0)*max(0, d)*(1-t)**2)))
        R.append(q)
    g.loft(R, mat, caps=False); g.tube(R[-2], .045*max(r, .3), 5, 'dark', closed=True)


def slot(b, x, w, prof, rail=.05, every=.2, bolt=.03, fill='dark'):
    """A gun port cut up her face and back over her roof: a stadium outline laid along `prof` (y, z, foot first), a flat bolted
    ring round it and the dark of the port within."""
    D_ = [0]
    for a, c in zip(prof, prof[1:]): D_.append(D_[-1]+math.hypot(c[0]-a[0], c[1]-a[1]))
    Lt = D_[-1]
    def on_(v, out=0.0):
        v = min(max(v, 0), Lt); i = next((i for i in range(len(D_)-1) if v <= D_[i+1]+1e-9), len(D_)-2); u = (v-D_[i])/(D_[i+1]-D_[i]); a, c = prof[i], prof[i+1]; dy, dz = (c[0]-a[0])/(D_[i+1]-D_[i]), (c[1]-a[1])/(D_[i+1]-D_[i]); return a[0]+(c[0]-a[0])*u-dz*out, a[1]+(c[1]-a[1])*u+dy*out
    def outl(k, out):
        P_ = [(k*math.cos(t), w+k*math.sin(t)) for t in [pi+pi*i/8 for i in range(9)]]; V = sorted(set([w+(Lt-2*w)*i/12 for i in range(13)]+[d for d in D_[1:-1] if w < d < Lt-w]))
        P_ += [(k, v) for v in V[1:-1]]+[(k*math.cos(t), Lt-w+k*math.sin(t)) for t in [pi*i/8 for i in range(9)]]+[(-k, v) for v in V[1:-1][::-1]]; return [(x+q, *on_(v, out)) for q, v in P_]
    o, i_, u_ = outl(w+rail, .0), outl(w+rail, .035), outl(w-rail*.2, .035); n = len(o); b.add(o+i_+u_, [(a+k, (a+1) % n+k, (a+1) % n+n+k, a+n+k) for k in (0, n) for a in range(n)], 'grey')
    vs = sorted(set([0, Lt]+[w*.3, w*.7, w]+D_[1:-1]+[Lt-w, Lt-w*.7, Lt-w*.3])); F = []; V = []
    for v in vs:
        k = w if w <= v <= Lt-w else math.sqrt(max(0, w*w-(w-min(v, Lt-v))**2)); k = max(k, .001); V += [(x-k, *on_(v, .012)), (x+k, *on_(v, .012))]
    b.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(vs)-1)], fill)
    acc = 0; P_ = outl(w+rail*.5, .035)
    for a, c in zip(P_, P_[1:]+P_[:1]):
        acc += math.dist(a, c)
        if acc >= every: acc = 0; b.cube(bolt*1.5, bolt*1.5, bolt*1.5, *c, 'grey')


# ---- the 38 cm twin, Drh LC/34 -----------------------------------------------------------------------------
T38 = [(-8.95, .5, 1.95, 2.0, 1.65, 3.16), (-7.65, .48, 4.15, 2.1, 2.95, 3.46), (-5.2, .3, 4.55, 2.14, 3.1, 3.52), (-1.2, .1, 4.62, 2.12, 3.12, 3.52), (2.1, .1, 4.5, 2.02, 2.98, 3.5), (3.7, .1, 4.22, 1.88, 2.84, 2.95), (4.95, .1, 3.85, 1.7, 2.62, 2.4), (5.6, .1, 3.68, .2, 3.6, .26)]


def turret38(b, g, rf=True, W=0.0, xs=(-2.1, 2.1), k=1.0, L=14.95, own=None):
    ty, tz, H, Q = 1.5, 3.35, 3.5, W*.9; S = [(z, y0, x0+W, y1, x1+W, y2) for z, y0, x0, y1, x1, y2 in T38] if W else own or T38; house_(b, S, bead=.022)
    b.lathe([(0, -.16), (5.12+Q, -.16), (5.12+Q, -.05), (5.0+Q, 0), (5.0+Q, .3), (4.9+Q, .42), (4.3, .6), (0, .6)], ax='y', seg=72, mat='grey'); b.bolts(60, 5.06+Q, 0, -.05, 0, r=.035)
    face = math.atan2(S[-1][0]-S[-2][0], S[-2][5]-S[-1][5]); fz = lambda y: S[-1][0]-(y-S[-1][5])*math.tan(face)
    for q in (1, -1):
        # rows of armour bolts along the knuckle and up the seams, the butt straps of her plates
        for i in range(26): z = lerp(-7.2, 4.4, i/25); x, y, a = on_slope(S, z, .1, q); b.push(T(x, y, z) @ RZ(-q*(pi/2-a))); b.lathe([(.05, 0), (.045, .035), (0, .04)], ax='y', seg=7, mat='grey'); b.pop()
        for z in (-3.3, .55):
            x0, y0, a = on_slope(S, z, 0, q); x1, y1, a = on_slope(S, z, 1, q); b.beam((x0+q*.006, .2, z), (x0+q*.006, y0, z), .02, .2, 'grey'); b.beam((x0+q*.004, y0+.004, z), (x1+q*.004, y1+.004, z), .02, .2, 'grey')
        for i in range(24):                                                     # the bolted skirt along her foot
            z = lerp(-4.6, 3.8, i/23); x, y, a = on_slope(S, z, 0, q); b.lathe([(.045, 0), (.04, .035), (0, .04)], x, .42, z, 'x' if q > 0 else '-x', 7, 'grey')
        [b.lathe([(.04, 0), (.035, .03), (0, .035)], q*(4.93+Q)*math.cos(t), .36, (4.93+Q)*math.sin(t), 'y', 7, 'grey') for t in [lerp(-.95, .95, i/30) for i in range(31)]]
        # the ladder up her side, its rungs on over the slope
        z = -3.75; x, y, a = on_slope(S, z, 0, q); X, Y, a = on_slope(S, z, 1, q)
        for e in (-.21, .21): b.tube([(x-q*.02, .4, z+e), (x+q*.17, .45, z+e), (x+q*.17, y+.05, z+e), (X+q*.1, Y+.14, z+e), (X-q*.2, Y, z+e)], .022, 5, 'rail')
        for i in range(6): b.rod((x+q*.17, .55+.28*i, z-.21), (x+q*.17, .55+.28*i, z+.21), .016, 5, 'rail')
        for i in range(6): t = (i+.5)/6; b.rod((lerp(x+q*.17, X+q*.1, t), lerp(y+.05, Y+.14, t), z-.21), (lerp(x+q*.17, X+q*.1, t), lerp(y+.05, Y+.14, t), z+.21), .016, 5, 'rail')
        for z0, z1, v in ((-7.0, -4.4, 1.72), (-2.8, .2, 1.72), (1.2, 3.6, 1.62)):
            x0, x1 = on_slope(S, z0, 0, q)[0], on_slope(S, z1, 0, q)[0]; b.tube([(x0, v, z0), (x0+q*.09, v, z0+.08), (x1+q*.09, v, z1-.08), (x1, v, z1)], .018, 5, 'rail'); xm = (x0+x1)/2+q*.02; b.rod((xm, v, (z0+z1)/2), (xm+q*.09, v, (z0+z1)/2), .014, 4, 'rail')
        # the hood of her rangefinder's arm out of the sloping plate; Anton's was landed, and his is plated over
        zc = -5.45
        if rf:
            R = []
            for x, e, h0, h1 in ((3.0, 1.12, 1.86, 3.34), (4.7, 1.12, 1.86, 3.34), (5.55, 1.11, 1.88, 3.32), (5.8, 1.03, 1.97, 3.25), (5.88, .86, 2.13, 3.08)): R.append([(q*(x+W), y, zc+z) for z, y in rrect(-e, h0, e, h1, .42 if x < 6 else .3, 5)])
            b.loft(R if q > 0 else [r[::-1] for r in R], 'grey'); b.tube([(q*(on_slope(S, zc, min(1, max(0, (y-2.14)/1.38)))[0]+.03), y, zc+z) for z, y in rrect(-1.15, 1.88, 1.15, 3.37, .42, 5)], .045, 6, 'grey', closed=True)
            b.push(T(q*(5.2+W), 2.6, zc+1.125)); b.box(.62, .74, .06, 0, 0, 0, .03, 'grey'); b.box(.4, .5, .05, 0, 0, .035, .02, 'glass'); [b.cube(.07, .1, .05, a_*.29, c*.2, .035, 'dark') for a_ in (-1, 1) for c in (-1, 0, 1)]; b.pop()
            for c in (-.45, 0, .45): b.beam((q*(5.5+W), 2.6+c, zc-1.08), (q*(5.5+W), 2.6+c, zc-1.15), .1, .04, 'dark')
        else:
            x, y, a = on_slope(S, zc, .55, q); b.push(T(x, y, zc) @ RY(q*pi/2) @ RX(-a)); b.plate(rrect(-1.05, -.82, 1.05, .82, .4, 5), .07, m=T(0, 0, .02), c=.015, mat='grey'); b.pop()
            for i in range(20): t = 2*pi*i/20; b.push(T(x, y, zc) @ RY(q*pi/2) @ RX(-a)); b.lathe([(.04, 0), (.035, .03), (0, .035)], .96*math.cos(t), .73*math.sin(t), .05, 'z', 7, 'grey'); b.pop()
        # periscopes standing out of the slope forward, each in its socket
        x, y, a = on_slope(S, .1, .5, q); b.push(T(x, y, .1) @ RY(q*pi/2) @ RX(-a)); b.plate([(.42*math.cos(t), .5*math.sin(t)) for t in [2*pi*i/20 for i in range(20)]], .06, m=T(0, 0, .02), c=.012, mat='grey'); b.pop(); b.lathe([(.25, -.3), (.25, .52), (.21, .56), (0, .56)], x, y, .1, 'y', 20, 'grey'); b.cube(.26, .14, .03, x, y+.4, .1+.245, 'glass')
        # her rear: two round-headed hoods over the shell doors, hand grips, her crew's hatch between
        w = 0; n_ = pi-q*(pi/2-math.atan2(1.45, 2.45)); cx, cz = q*(3.15+W), -8.27
        with b.at(T(cx, 0, cz) @ RY(math.atan2(q*1.45, -2.45))):
            prof = [(.5*math.sin(t), .42*math.cos(t)) for t in [lerp(-pi/2, pi/2, i/10) for i in range(11)]]; R = [[(s*k, v, z*k) for s, z in prof]+[(.5*k, v, -.2), (-.5*k, v, -.2)] for v, k in ((.55, 1), (2.3, 1), (2.55, .93), (2.68, .75), (2.74, .45))]; b.loft([r[::-1] for r in R], 'grey'); b.tube([(s*1.01, 1.55, z*1.01) for s, z in prof], .02, 5, 'grey')
            for v in (.8, 1.2, 1.9): [b.lathe([(.035, 0), (.03, .03), (0, .035)], s*.62, v, -.02, 'z', 7, 'grey') for s in (-1, 1)]
        b.push(T(q*1.25, 1.55, -8.93) @ RY(pi)); b.tube([(-.2, 0, -.02), (-.2, 0, .14), (.2, 0, .14), (.2, 0, -.02)], .022, 5, 'rail'); b.pop()
        # on her roof: escape hatches, the ventilators' low mushrooms, a rail along the edge
        b.push(T(q*(1.7+W*.8), H, -2.4)); b.box(.95, .1, .95, 0, .05, 0, .03, 'grey'); b.box(.8, .06, .8, 0, .12, 0, .02, 'grey'); [b.cyl(.035, .2, q*.44, .13, e, 'z', 8, .006, 'dark') for e in (-.25, .25)]; b.tube([(-.2, .14, .2), (-.2, .2, .2), (.2, .2, .2), (.2, .14, .2)], .015, 5, 'dark'); b.pop()
        for z in (-6.7, -.4): b.lathe([(.2, 0), (.2, .16), (.34, .2), (.34, .34), (.22, .42), (0, .44)], q*(2.5+W), H, z, 'y', 18, 'grey')
        b.rail([(q*(3.05+W), H, z) for z in (-7.0, -4.4)], .75, 2, 1.3); b.rail([(q*(3.05+W), H, z) for z in (-3.1, .9)], .75, 2, 1.35)
        # sight ports low in her face, outboard of the guns
    b.push(T(0, .72, -8.96) @ RY(pi)); b.door(0, 0, 0, 'z+', .7, 1.1); b.pop()
    for z in (-6.0, -4.2, -.7): x = on_slope(S, z, 1)[0]; b.box(2*x-.2, .03, .18, 0, H+.012, z, .008, 'grey')
    for i in range(9): b.lathe([(.045, 0), (.04, .035), (0, .04)], lerp(-2.6-W, 2.6+W, i/8), on_slope(S, 4.6, 1)[1]-.0, 4.6, 'y', 7, 'grey')
    b.lathe([(.3, 0), (.3, .3), (.25, .36), (0, .37)], 0, H, -6.4, 'y', 20, 'grey'); h = .2 if W or k < 1 or not rf else 1; b.lathe([(.14, 0), (.12, 1.9*h), (.03, 1.95*h), (.02, 3.2*h), (0, 3.2*h)], -.9, H, -7.2, 'y', 8, 'grey')
    # her gun ports: tall slots in the laid-back face with a thin bolted lip, a leather boot standing out of each
    for x in xs:
        slot(b, x, .66, [(.56, fz(.56)), (2.4, 4.95), (2.95, 3.7)], .1, .24, .034)
        boot(g, x, ty, fz(ty)-.62, 7.35, .47, [(t, a_*k, b_*k, c_*k) for t, a_, b_, c_ in [(0, .6, 1.08, .64), (.18, .62, 1.12, .7), (.34, .6, .98, .74), (.48, .57, .74, .72), (.62, .54, .59, .64), (.8, .505, .51, .53), (1, .485, .485, .485)]])
        barrel(g, x, ty, tz, [(r_*k, z_ if z_ < 6 else 5.66+(z_-5.66)*(L-5.66)/(14.95-5.66)) for r_, z_ in [(.47, 1.0), (.47, 5.6), (.455, 5.66), (.44, 7.4), (.41, 7.46), (.375, 10.4), (.36, 10.46), (.31, 13.6), (.3, 14.55)]], .19*k, L, 32)
        for v, r in ((5.63, .478), (7.43, .445), (10.43, .383)): g.ring(r*k, .012, x, ty, tz+(v if v < 6 else 5.66+(v-5.66)*(L-5.66)/(14.95-5.66)), 'z', 24, 4, 'grey')
    for q in (1, -1):                                                                     # two sight windows, one over the other, outboard of each gun
        for y in (.98, 1.74):
            b.push(T(q*(xs[-1]+1.17), y, fz(y)) @ RX(-face)); b.box(.5, .6, .1, 0, 0, .015, .02, 'grey'); b.cube(.34, .42, .02, 0, 0, .07, 'black'); b.cube(.56, .05, .16, 0, .32, .07, 'grey'); [b.cube(.05, .1, .05, e*.26, c*.18, .07, 'dark') for e in (-1, 1) for c in (-1, 1)]; b.pop()
    slate(b, g); return ty, tz


def turret38a(b, g): return turret38(b, g, False)


# ---- the 42 cm triple of the ships that were never built ---------------------------------------------------
# No drawing of one is known: the 38 cm turret's house (the 40.6 cm Drh LC/34 repeated it), made wide enough for three.
def turret42(b, g, rf=True): return turret38(b, g, rf, 1.62, (-2.72, 0, 2.72), 1.1, 16.6)
def turret42a(b, g): return turret42(b, g, False)


def turret508(b, g, rf=True):
    """The 50.8 cm twin of the last H studies. Only its calibre was ever settled: the 38 cm's house carried up a seventh."""
    k = 1.14; M_ = Matrix.Scale(k, 4)
    with b.at(M_), g.at(M_): ty, tz = turret38(b, g, rf, .4, (-2.35, 2.35), 1.176, 17.2)
    return ty*k, tz*k
def turret508a(b, g): return turret508(b, g, False)


def turret20(b, g, rf=True):
    """The heavy cruisers' 20.3 cm twin, Drh LC/34: the 38 cm's house at two thirds the size, as Krupp drew the pair of them."""
    k = .68; M_ = Matrix.Scale(k, 4)
    with b.at(M_), g.at(M_): ty, tz = turret38(b, g, rf, 0.0, (-1.6, 1.6), .8, 12.96)
    return ty*k, tz*k
def turret20a(b, g): return turret20(b, g, False)


# ---- the 15 cm twin, Drh LC/34 ---------------------------------------------------------------------------------
# From the turret of this pattern that still stands at Stevnsfort, and the yard photographs of 1940: upright slab sides, a
# roof that climbs from her face to a short ridge well aft and falls away behind it, deep ports cut over the roof's edge.
T15 = [(-3.1, .14, 2.12, 1.86, 1.55, 2.12), (-1.75, .1, 2.36, 1.94, 1.12, 2.86), (-1.05, .1, 2.4, 1.95, 1.12, 2.88), (2.36, .1, 2.34, 1.9, 1.78, 2.26), (2.86, .1, 2.3, .2, 2.26, .22)]


def turret15(b, g, rf=False):
    ty, tz, L = 1.5, 1.2, 6.5; S = T15; house_(b, S, bead=.014)
    b.lathe([(0, -.12), (2.12, -.12), (2.12, -.02), (2.04, .02), (2.04, .13), (0, .13)], ax='y', seg=48, mat='grey'); b.bolts(32, 2.08, 0, -.02, 0, r=.024)
    face = math.atan2(.5, 2.04); fz = lambda y: 2.86-(y-.22)*math.tan(face); top = lambda z: on_slope(S, z, 1)[1]
    for q in (1, -1):
        wx = lambda z: on_slope(S, z, 0, q)[0]
        # rivets: along the knuckle on both plates, down her corners, round her foot
        for i in range(22):
            z = lerp(-2.95, 2.2, i/21); x, y, a = on_slope(S, z, .07, q); b.push(T(x, y, z) @ RZ(-q*(pi/2-a))); b.lathe([(.024, 0), (.02, .018), (0, .02)], ax='y', seg=5, mat='grey'); b.pop()
            for v in (.24, 1.8): b.lathe([(.024, 0), (.02, .018), (0, .02)], wx(z), v, z, 'x' if q > 0 else '-x', 5, 'grey')
        for z in (-1.4, .75): x0, y0, a = on_slope(S, z, 0, q); x1, y1, a = on_slope(S, z, 1, q); b.beam((x0+q*.003, .14, z), (x0+q*.003, y0, z), .012, .13, 'grey'); b.beam((x0+q*.002, y0+.003, z), (x1+q*.002, y1+.003, z), .012, .13, 'grey')
        # the door in her side toward the rear, rungs before it, a grab rail, the skirt strip over the roller path
        b.push(T(wx(-2.2)-q*.012, .3, -2.2) @ RY(q*(pi/2-.17))); b.door(0, 0, 0, 'z+', .66, 1.18); b.pop()
        for i in range(5): v = .42+.29*i; b.tube([(wx(-.4)-q*.03, v, -.58), (wx(-.4)+q*.11, v, -.58), (wx(-.4)+q*.11, v, -.24), (wx(-.4)-q*.03, v, -.24)], .013, 4, 'rail')
        for z0, z1, v in ((-1.2, -.75, 1.62), (.1, 1.9, 1.5)): b.tube([(wx(z0), v, z0), (wx(z0)+q*.07, v, z0+.05), (wx(z1)+q*.07, v, z1-.05), (wx(z1), v, z1)], .013, 5, 'rail')
        b.box(.05, .16, 2.1, wx(.6)+q*.015, .24, .6, .012, 'grey')
        # the layer's and trainer's sight ports: a slot high at the corner of her face behind a sliding shutter on two rails
        M_ = T(q*1.86, 1.58, fz(1.58)) @ RX(-face)
        with b.at(M_):
            for v in (-.19, .19): b.beam((-.4, v, .03), (.4, v, .03), .055, .06, 'grey'); [b.cube(.07, .1, .09, e, v, .035, 'grey') for e in (-.38, 0, .38)]
            b.cube(.34, .28, .02, q*-.17, 0, .008, 'black'); b.box(.38, .3, .035, q*.2, 0, .03, .008, 'grey'); b.cube(.36, .02, .05, q*-.17, .15, .02, 'grey'); b.cube(.03, .3, .05, q*.0, 0, .02, 'grey')
            b.beam((q*-.12, -.24, .02), (q*-.12, -.62, .02), .035, .035, 'grey'); b.beam((q*-.3, -.24, .02), (q*-.3, -.62, .02), .035, .035, 'grey')
        # the roof: a hatch either side of the ridge, lifting eyes
        x_, y_ = .62, top(-.2); b.push(T(q*x_, y_-.01, -.2) @ RX(math.atan2(.62, 3.41))); b.box(.6, .06, .6, 0, .03, 0, .015, 'grey'); b.box(.5, .045, .5, 0, .075, 0, .012, 'grey'); [b.cyl(.022, .12, q*.28, .09, e, 'z', 8, .004, 'dark') for e in (-.15, .15)]; b.tube([(-.1, .09, .12), (-.1, .14, .12), (.1, .14, .12), (.1, .09, .12)], .01, 4, 'dark'); b.pop()
        for z in (-1.4, 1.9): b.ring(.05, .014, q*(on_slope(S, z, 1)[0]-.12), top(z)+.04, z, 'x', 10, 4, 'dark')
        if rf:                                                                  # the middle turret of each side carries a six and a half metre rangefinder
            zc = -1.95; R = []
            for x, e, h0, h1 in ((1.6, .56, 1.42, 2.3), (2.75, .56, 1.42, 2.3), (3.12, .55, 1.44, 2.28), (3.23, .48, 1.52, 2.2), (3.27, .36, 1.64, 2.08)): R.append([(q*x, y, zc+z) for z, y in rrect(-e, h0, e, h1, .2 if x < 3.2 else .14, 4)])
            b.loft(R if q > 0 else [r[::-1] for r in R], 'grey'); b.push(T(q*2.95, 1.88, zc+.555)); b.box(.36, .42, .05, 0, 0, 0, .02, 'grey'); b.box(.22, .28, .04, 0, 0, .03, .015, 'glass'); b.pop()
            for v in (1.5, 2.2): b.beam((q*2.34, v, zc-.58), (q*3.1, v, zc-.58), .03, .03, 'grey')
    # ventilator and periscope on the ridge, seams across the roof, the louvre and rungs on her rear
    y_ = top(-1.4); b.lathe([(.3, 0), (.3, .05), (.17, .07), (.17, .24), (.13, .29), (.13, .36), (0, .37)], -.32, y_-.01, -1.4, 'y', 18, 'grey'); b.lathe([(.2, 0), (.2, .1), (.16, .16), (0, .17)], .42, y_-.01, -1.35, 'y', 16, 'grey'); b.rod((.72, y_, -1.3), (.72, y_+.34, -1.3), .018, 5, 'dark')
    for z in (.95,): b.push(T(0, top(z)+.004, z) @ RX(math.atan2(.62, 3.41))); b.box(2*on_slope(S, z, 1)[0]-.1, .014, .12, 0, 0, 0, .004, 'grey'); b.pop()
    b.box(1.0, .62, .06, 0, 1.0, -3.11, .02, 'grey'); [b.cube(.88, .022, .035, 0, .78+.09*k, -3.15, 'dark') for k in range(6)]
    for i in range(9): b.lathe([(.024, 0), (.02, .018), (0, .02)], lerp(-1.9, 1.9, i/8), .24, -3.1, '-z', 5, 'grey')
    for k in range(5): b.tube([(1.2, .4+.28*k, -3.08), (1.2, .4+.28*k, -3.2), (1.54, .4+.28*k, -3.2), (1.54, .4+.28*k, -3.08)], .013, 4, 'rail')
    for i in range(13):
        x = lerp(-2.1, 2.1, i/12); b.lathe([(.024, 0), (.02, .018), (0, .02)], x, .34, fz(.34), 'z', 5, 'grey')
    for x in (-.875, .875):
        slot(b, x, .27, [(.92, fz(.92)), (2.26, 2.36), (top(1.55), 1.55)], .055, .15, .03, 'black')
        with b.at(T(x, 0, 0)):                                                  # the port's own thickness, in from its edge
            for q in (-1, 1): b.beam((q*.26, 1.2, fz(1.2)-.02), (q*.26, 2.2, 2.33), .035, .1, 'dark')
        # her weather curtain, slack from the port's edge to a band round the jacket
        boot(g, x, ty, fz(ty)-.14, 3.12, .195, [(0, .25, .5, .42), (.22, .255, .47, .45), (.5, .235, .33, .38), (.78, .215, .24, .26), (1, .2, .2, .2)], 'dark', 16, (.3, .55, .8))
        barrel(g, x, ty, tz, [(.182, .6), (.182, 3.0), (.19, 3.02), (.19, 3.12), (.165, 3.16), (.15, 4.4), (.132, 5.6), (.128, 6.1)], .0746, L, 24)
    slate(b, g); return ty, tz


def turret15r(b, g): return turret15(b, g, True)


# ---- the 10.5 cm twins ---------------------------------------------------------------------------------------------
# She was given two patterns: the Dop LC/31 forward, its guns lying over the roof of a low shield, and the LC/37 aft,
# whose shield climbs to a hood over the breeches (dimensions off the Kriegsmarine's own instruction plate of the C/37).
def plates_(b, W, S, bead=.018, d=.03):
    """A shield of flat plates, both sides alike. S: stations fore and aft, each a list of (x, y, z) from its inner roof
    edge out and down to its foot; every plate is given thickness, every seam and free edge an angle bar. W: seams to bead."""
    n = len(S[0])
    for q in (1, -1):
        G = [[(q*x, y, z) for x, y, z in r] for r in S]
        for i in range(len(S)-1):
            for j in range(n-1):
                P_ = [G[i][j], G[i][j+1], G[i+1][j+1], G[i+1][j]]
                u = [P_[2][k]-P_[0][k] for k in range(3)]; w = [P_[3][k]-P_[1][k] for k in range(3)]; N = [u[1]*w[2]-u[2]*w[1], u[2]*w[0]-u[0]*w[2], u[0]*w[1]-u[1]*w[0]]; l = math.hypot(*N)
                if l < 1e-6: continue
                m_ = [sum(p[k] for p in P_)/4 for k in range(3)]; sg = 1 if N[0]*m_[0]+N[1]*(m_[1]-1.0) > 0 else -1; N = [sg*v/l for v in N]
                Q = [tuple(p[k]-N[k]*d for k in range(3)) for p in P_]; F = [(0, 1, 2, 3), (7, 6, 5, 4)]; F = F if sg > 0 else [f_[::-1] for f_ in F]; b.add(P_+Q, F, 'grey')
        for j in W: b.tube([r[j] for r in G], bead, 5, 'grey')
        for r in (G[0], G[-1]): b.tube(r, bead*1.25, 5, 'grey')


def guns105(g, ty, tz, half, L, domes):
    """The pair in one cradle: barrels to their collared muzzles, the big round recuperator housings, the breech casings."""
    g.box(2*half+.5, .34, .5, 0, ty-.12, tz, .05, 'grey')
    for x in (-half, half):
        g.lathe([(0, -.98), (.2, -.98), (.25, -.93), (.285, -.72), (.3, -.35), (.285, .02), (.25, .2), (.19, .24), (0, .24)], x, ty+domes, tz, 'z', 26, 'grey')
        g.cyl(.075, .05, x, ty+domes+.05, tz+.26, 'z', 14, .01, 'dark'); [g.lathe([(.018, 0), (0, .02)], x+.14*math.cos(t), ty+domes+.14*math.sin(t), tz+.24, 'z', 5, 'dark') for t in [pi*k/4 for k in range(8)]]
        # the breech casing: a stepped box split down its middle, a round window each side of the split, the tray's hood over it
        h = half*.95
        g.box(2*h-.02, .5, .62, x, ty-.02, tz-1.22, .05, 'grey'); g.box(.24, .2, .5, x, ty+.27, tz-1.16, .03, 'grey'); g.cube(.12, .34, .02, x, ty-.02, tz-1.54, 'black'); g.cyl(.05, .3, x, ty+.36, tz-.98, 'z', 10, .008, 'dark')
        for q in (-1, 1): g.cyl(.075, .02, x+q*h*.55, ty+.02, tz-1.535, 'z', 14, .004, 'dark'); g.cube(.014, .11, .012, x+q*h*.55, ty+.02, tz-1.55, 'grey')
        g.rod((x-.12, ty+.372, tz-1.38), (x+.12, ty+.372, tz-1.38), .014, 4, 'dark')
        barrel(g, x, ty, tz, [(.118, .2), (.118, 1.9), (.13, 1.92), (.13, 2.04), (.1, 2.08), (.088, 3.2), (.077, L-.72), (.092, L-.68), (.092, L-.58), (.078, L-.54), (.078, L-.36)], .0525, L, 20)


def fuze_setter(b, q, x, y, z):
    """The time-fuze setter that hangs outside each wing plate: its gear case, two setting cups, dial and handwheel."""
    b.box(.24, .3, .42, q*(x+.16), y, z, .03, 'grey'); b.beam((q*x, y-.04, z-.12), (q*(x+.14), y-.04, z-.12), .05, .2, 'grey'); b.cyl(.085, .22, q*(x+.17), y+.04, z+.3, 'z', 14, .012, 'dark'); b.cyl(.075, .2, q*(x+.17), y+.02, z-.3, 'z', 14, .012, 'dark'); b.box(.14, .16, .2, q*(x+.16), y-.2, z+.02, .02, 'dark'); b.handwheel(.09, q*(x+.31), y, z+.02, ax='x', mat='dark', knob=False)


def crew105(b, floor, ztop, w):
    """What stands behind the shield: floor plates, layer's and trainer's seats and gear, cable runs, the pierced stay across her rear."""
    for q in (-1, 1):
        b.box(.34, .55, .5, q*(w-.3), floor+.45, .95, .04, 'grey'); b.box(.2, .3, .3, q*(w-.3), floor+.1, .95, .02, 'dark'); b.handwheel(.16, q*(w-.3), floor+.55, .62, ax='z', mat='dark', knob=False); b.rod((q*(w-.3), floor, .1), (q*(w-.3), floor+.42, .1), .035, 7, 'grey'); b.box(.34, .06, .32, q*(w-.3), floor+.45, .1, .015, 'canvas')
        b.box(.2, .7, .5, q*(w-.16), floor+.6, -.75, .03, 'dark'); b.cyl(.09, .5, q*(w-.14), floor+.35, -1.3, 'y', 10, .01, 'dark')
        b.side([(.55, floor), (.35, ztop-.35), (.12, ztop-.02), (-.25, ztop-.02), (-.45, ztop-.4), (-.6, floor)], .08, q*.76, mat='grey')


def flak105(b, g):
    """The Dop LC/31d: two 10.5 cm SK C/33 lying over a low, nearly shut shield, the periscope hoods at its front corners."""
    ty, tz, L = 1.98, -.28, 4.62; w, r, ft = 1.4, 1.12, .42
    b.lathe([(0, 0), (.72, 0), (.72, .07), (.6, .1), (.6, .2), (.66, .22), (.66, .34), (.56, .37), (.56, .44), (0, .44)], ax='y', seg=36, mat='grey'); b.bolts(20, .66, 0, .07, 0, r=.022); b.lathe([(.5, .4), (.42, .9), (.36, 1.5), (0, 1.5)], ax='y', seg=20, mat='dark')
    b.prism(mirror([(1.0, -1.82), (w-.03, -1.8), (w-.03, 1.9), (1.0, 2.05)]), ft, ft+.05, 'dark')
    ry = lambda z: 1.58+(1.55-z)*.121; C_ = .72
    st = lambda z, zf, i: [(i, ry(z), z), (r, ry(z), z), (w, ry(z)-.25, z+(zf-z)*.2), (w, ft, zf)]
    S = [st(1.55, 2.15, C_), st(.95, .95, C_), st(-.6, -.6, C_), st(-2.1, -1.86, C_)]; plates_(b, (0, 1, 2, 3), S)
    # the roof before her guns, and the front: two flat halves laid back either side of the round spine that rises between
    b.add([(-C_, ry(1.55), 1.55), (C_, ry(1.55), 1.55), (C_, ry(.95), .95), (-C_, ry(.95), .95), (-C_, ry(1.55)-.03, 1.55), (C_, ry(1.55)-.03, 1.55), (C_, ry(.95)-.03, .95), (-C_, ry(.95)-.03, .95)], [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7)], 'grey')
    fz = lambda y: 2.15-(y-ft)*(.6/(ry(1.55)-ft)); lay = math.atan2(.6, ry(1.55)-ft); kn = ry(1.55)-.25; kz = 1.55+.6*.2
    for d in (0, -.03): Q = [(-w, ft, 2.15+d), (w, ft, 2.15+d), (w, kn, kz+d), (r, ry(1.55), 1.55+d), (-r, ry(1.55), 1.55+d), (-w, kn, kz+d)]; b.add(Q, [(0, 1, 2, 3, 4, 5)] if d == 0 else [(5, 4, 3, 2, 1, 0)], 'grey')
    b.tube([(-w, ft, 2.15), (w, ft, 2.15)], .022, 5, 'grey'); b.tube([(-r, ry(1.55), 1.55), (r, ry(1.55), 1.55)], .018, 5, 'grey')
    R = []
    for y, z, h, dpt in ((ft, 2.15, .26, .2), (.8, fz(.8), .27, .24), (1.2, fz(1.2), .3, .25), (1.5, fz(1.5), .36, .22), (1.62, 1.48, .42, .13), (1.66, 1.2, .44, .07), (1.68, .97, .44, .05)):
        ny, nz = (math.sin(lay), math.cos(lay)) if y < 1.55 else (1, .15); R.append([(h*math.cos(t), y+ny*dpt*math.sin(t)-.01, z+nz*dpt*math.sin(t)-.02) for t in [pi*i/12 for i in range(13)]])
    b.loft([x[::-1] for x in R], 'grey', closed=False, caps=False)
    for q in (1, -1):
        b.tube([(x[0 if q > 0 else 12][0], x[0][1]+.012, x[0][2]+.02) for x in R], .014, 5, 'grey')
        # the periscope hood that stands at her front corner
        b.push(T(q*.92, ry(1.42)-.12, 1.4)); b.lathe([(.2, -.05), (.2, .1), (.185, .14), (.185, .36), (.165, .46), (.11, .53), (0, .555)], ax='y', seg=20, mat='grey'); b.box(.2, .16, .06, 0, .3, .165, .02, 'grey'); b.cube(.14, .1, .02, 0, .3, .2, 'glass'); b.pop()
        # on each half of her front: a lift-up flap, its hinges, the bolts of the seams
        with b.at(T(q*.86, .98, fz(.98)) @ RX(-lay)):
            b.box(.62, .5, .03, 0, 0, .012, .01, 'grey'); [b.cyl(.022, .12, e, .27, .03, 'x', 8, .004, 'dark') for e in (-.2, .2)]; b.cube(.12, .03, .04, 0, -.18, .04, 'dark'); b.lathe([(.05, 0), (.04, .04), (0, .045)], q*-.2, -.02, .025, 'z', 10, 'dark')
        for k in range(8): b.lathe([(.022, 0), (.018, .017), (0, .02)], q*lerp(.42, 1.3, k/7), ft+.09, fz(ft+.09), 'z', 5, 'grey')
        for k in range(5): v = lerp(.62, 1.3, k/4); b.lathe([(.022, 0), (.018, .017), (0, .02)], q*(w-.1), v, fz(v), 'z', 5, 'grey')
        # the side: her door, its hinges and catch, rivets, the grab on the sloping band
        b.push(T(q*w, .52, .55) @ RY(q*pi/2)); b.box(.56, .96, .025, 0, .48, .008, .01, 'grey'); [b.box(.05, .1, .035, q*.29, v, .012, .008, 'dark') for v in (.2, .76)]; b.tube([(q*-.2, .42, .01), (q*-.2, .42, .06), (q*-.2, .56, .06), (q*-.2, .56, .01)], .011, 4, 'rail'); b.pop()
        for k in range(15): z = lerp(1.8, -1.75, k/14); b.lathe([(.022, 0), (.018, .017), (0, .02)], q*w, ft+.09, z, 'x' if q > 0 else '-x', 5, 'grey')
        for k in range(13): z = lerp(1.2, -1.85, k/12); b.lathe([(.02, 0), (.016, .015), (0, .018)], q*w, ry(z)-.33, z, 'x' if q > 0 else '-x', 5, 'grey')
        for z in (-.6,): b.beam((q*(w+.004), ft+.03, z), (q*(w+.004), ry(z)-.25, z), .012, .1, 'grey')
        b.tube([(q*1.2, ry(-1.5)-.05, -1.32), (q*1.26, ry(-1.5)+.02, -1.32), (q*1.26, ry(-1.7)+.02, -1.68), (q*1.2, ry(-1.7)-.05, -1.68)], .012, 4, 'rail')
        fuze_setter(b, q, w, .86, -.95)
        b.box(.5, .03, .3, q*1.05, ft+.01, -1.98, .006, 'dark'); b.beam((q*1.3, ft-.12, -1.7), (q*1.3, ft+.0, -2.08), .04, .04, 'grey')
    crew105(b, ft+.05, 1.66, w); b.side([(-1.62, .47), (-1.56, .47), (-1.52, .98), (-1.58, .98)], 1.7, 0, mat='grey')
    guns105(g, ty, tz, .34, L, .1); slate(b, g); return ty, tz


def flak105b(b, g):
    """The Dopp LC/37: the same guns in a longer shield, low before the layers and climbing to a hood over the breeches."""
    ty, tz, L = 1.93, -.34, 4.75; ft = .16
    b.lathe([(0, 0), (.66, 0), (.66, .06), (.58, .09), (.58, .16), (0, .16)], ax='y', seg=36, mat='grey'); b.bolts(20, .62, 0, .06, 0, r=.02); b.lathe([(.5, .14), (.4, .7), (.34, 1.4), (0, 1.4)], ax='y', seg=20, mat='dark')
    b.prism(mirror([(1.05, -1.95), (1.36, -1.0), (1.36, 1.9), (1.1, 2.2)]), ft, ft+.05, 'dark')
    S = [[(.6, 1.22, 2.18), (.96, 1.22, 2.18), (1.1, 1.08, 2.2), (1.15, .95, 2.21), (1.15, ft, 2.3)], [(.6, 1.35, 1.88), (1.04, 1.35, 1.88), (1.3, 1.18, 1.88), (1.4, 1.02, 1.88), (1.4, ft, 1.95)], [(.6, 1.95, .5), (1.02, 1.95, .5), (1.27, 1.72, .5), (1.4, 1.5, .5), (1.4, ft, .5)],
         [(.62, 2.36, -.45), (.76, 2.36, -.45), (1.19, 1.96, -.45), (1.4, 1.62, -.45), (1.4, ft, -.45)], [(0.001, 2.62, -1.15), (.62, 2.62, -1.15), (1.15, 2.08, -1.15), (1.38, 1.66, -1.15), (1.38, ft, -1.15)], [(0.001, 2.78, -2.05), (.58, 2.78, -2.05), (1.0, 2.36, -2.05), (1.2, 1.7, -2.05), (1.2, .34, -1.95)]]
    plates_(b, (1, 2, 3, 4), S)
    for q in (1, -1): b.tube([(q*x, y, z) for x, y, z in [r[0] for r in S[:5]]], .024, 5, 'grey')
    for d in (0, -.03): Q = [(-1.15, ft, 2.3+d), (1.15, ft, 2.3+d), (1.15, .95, 2.21+d), (1.1, 1.08, 2.2+d), (.96, 1.22, 2.18+d), (-.96, 1.22, 2.18+d), (-1.1, 1.08, 2.2+d), (-1.15, .95, 2.21+d)]; b.add(Q, [tuple(range(8))] if d == 0 else [tuple(range(8))[::-1]], 'grey')
    b.tube([(-1.15, ft, 2.3), (1.15, ft, 2.3)], .02, 5, 'grey'); b.box(.5, .5, .05, 0, .66, 2.26, .015, 'grey'); [b.cyl(.02, .1, e, .92, 2.29, 'x', 8, .004, 'dark') for e in (-.16, .16)]
    for q in (1, -1):
        b.box(.34, .4, .04, q*.78, .72, 2.255, .012, 'grey'); b.cube(.2, .1, .02, q*.78, .8, 2.285, 'black')
        for k in range(8): b.lathe([(.022, 0), (.018, .017), (0, .02)], q*lerp(.1, 1.07, k/7), ft+.08, 2.293, 'z', 5, 'grey')
        # the layer's hatch stands open on the low roof; the side door; rivets; the seams' straps
        b.push(T(q*.8, 1.58, 1.35) @ RX(.41)); b.box(.4, .03, .46, 0, 0, 0, .008, 'black'); b.pop(); b.push(T(q*.8, 1.7, 1.08) @ RX(-1.1)); b.box(.42, .03, .46, 0, .0, .2, .01, 'grey'); b.pop()
        b.push(T(q*1.4, .28, 1.2) @ RY(q*pi/2)); b.box(.56, .84, .025, 0, .42, .008, .01, 'grey'); [b.box(.05, .1, .035, q*.29, v, .012, .008, 'dark') for v in (.18, .66)]; b.tube([(q*-.2, .36, .01), (q*-.2, .36, .06), (q*-.2, .5, .06), (q*-.2, .5, .01)], .011, 4, 'rail'); b.pop()
        for k in range(12): z = lerp(1.75, -1.0, k/11); b.lathe([(.022, 0), (.018, .017), (0, .02)], q*1.395, ft+.09, z, 'x' if q > 0 else '-x', 5, 'grey')
        for z, y in ((.5, 1.5), (-.45, 1.62)): b.beam((q*1.404, ft+.03, z), (q*1.404, y, z), .012, .1, 'grey')
        # the flange of her hood with its bolts, the curved leaf of the rear door folded back, the loaders' step folded up
        for k in range(6): t = k/5; b.lathe([(.022, 0), (.018, .017), (0, .02)], q*lerp(.62, .96, t), lerp(2.72, 2.38, t), -2.06, '-z', 5, 'grey')
        for k in range(6): b.lathe([(.022, 0), (.018, .017), (0, .02)], q*1.15, lerp(.55, 1.6, k/5), -2.03, '-z', 5, 'grey')
        b.push(T(q*1.22, .62, -2.03) @ RY(q*.5)); b.box(.03, 1.0, .34, 0, .5, -.17, .008, 'grey'); [b.cyl(.02, .1, 0, v, -.01, 'y', 8, .004, 'dark') for v in (.2, .8)]; b.pop()
        b.box(.4, .4, .03, q*1.03, .42, -2.01, .008, 'dark'); [b.rod((q*.82, v, -2.02), (q*1.14, v, -2.02), .008, 3, 'grey') for v in (.28, .38, .48)]
        b.tube([(q*.3, 2.76, -1.75), (q*.3, 2.86, -1.72), (q*.3, 2.81, -1.42), (q*.3, 2.7, -1.42)], .012, 4, 'rail')
        fuze_setter(b, q, 1.4, .72, -.78)
    crew105(b, ft+.05, 1.6, 1.38); guns105(g, ty, tz, .33, L, .06); slate(b, g); return ty, tz


# ---- the light flak ---------------------------------------------------------------------------------------------
def flak37(b, g):
    """Two 3.7 cm SK C/30 on the C/30 twin mounting: long single-shot guns side by side in an open yoke on a slim ribbed
    pedestal, a layer and a trainer in bucket seats slung either side, the setter's ring sights over them."""
    ty, tz, L = 1.62, .05, 3.1
    b.lathe([(0, 0), (.74, 0), (.74, .06), (.64, .09), (.42, .3), (.36, .62), (.4, .68), (.5, .7), (.5, .82), (.44, .86), (0, .86)], ax='y', seg=24, mat='grey'); b.bolts(18, .69, 0, .06, 0, r=.02); b.ring(.505, .018, 0, .76, 0, 'y', 24, 4, 'grey')
    for a in range(8): b.push(RY(pi/4*a)); b.side([(.36, .08), (.66, .08), (.38, .5)], .024, 0, mat='grey'); b.pop()
    # the turning yoke: two pierced cheeks on a round table, ties between them
    for q in (-1, 1):
        o = [(-.42, .84), (.4, .84), (.3, 1.12), (.15, ty+.08), (.06, ty+.16), (-.08, ty+.16), (-.16, ty+.05), (-.3, 1.15)]; b.side(o, .05, q*.4, mat='grey'); b.tube([(q*.4, y, z) for z, y in o], .022, 5, 'grey', closed=True)
        for z, y, r in ((0, 1.08, .1), (.0, 1.34, .065)): b.cyl(r, .062, q*.4, y, z, 'x', 12, 0, 'dark'); b.ring(r, .012, q*.43, y, z, 'x', 12, 4, 'grey')
        b.cyl(.1, .09, q*.45, ty, tz, 'x', 18, .012, 'grey'); b.cyl(.045, .13, q*.46, ty, tz, 'x', 12, .008, 'dark')
        # gear case, its two handwheels with their knobs, shaft and guard
        b.box(.2, .34, .32, q*.6, 1.12, .12, .035, 'grey'); b.cyl(.1, .08, q*.72, 1.14, .14, 'x', 16, .012, 'grey'); b.rod((q*.72, 1.14, .14), (q*.86, 1.14, .14), .018, 6, 'dark'); b.handwheel(.15, q*.86, 1.14, .14, ax='x', mat='dark', knob=False)
        b.rod((q*.6, 1.2, -.02), (q*.6, 1.2, -.2), .018, 6, 'dark'); b.handwheel(.16, q*.6, 1.2, -.2, ax='z', mat='dark', knob=False)
        # bucket seat on its bent arm, back rest, foot plate on two stays
        b.tube([(q*.44, .78, -.1), (q*.62, .66, -.3), (q*.74, .6, -.55), (q*.76, .72, -.66)], .03, 7, 'grey'); b.lathe([(0, 0), (.15, 0), (.19, .035), (.2, .075), (.17, .06), (0, .035)], q*.76, .74, -.68, 'y', 18, 'dark')
        b.tube([(q*.7, .76, -.84), (q*.7, .98, -.94), (q*.82, .98, -.94), (q*.82, .76, -.84)], .014, 5, 'dark'); b.box(.32, .18, .03, q*.76, 1.04, -.95, .012, 'canvas')
        for x in (.6, .86): b.tube([(q*.42, .8, .16), (q*x, .56, .28), (q*x, .4, .36)], .016, 4, 'rail')
        b.box(.36, .02, .22, q*.73, .39, .4, .006, 'dark'); [b.rod((q*.57, .404, .32+.05*k), (q*.89, .404, .32+.05*k), .007, 3, 'grey') for k in range(4)]
        # telescope on its bracket, and the ring sight
        b.tube([(q*.44, 1.5, .1), (q*.6, 1.6, .06), (q*.62, 1.86, .06)], .02, 6, 'grey'); b.lathe([(0, -.26), (.034, -.26), (.034, -.2), (.03, -.18), (.03, .14), (.046, .17), (.046, .26), (0, .24)], q*.62, 1.9, .08, 'z', 14, 'dark'); b.cyl(.04, .05, q*.62, 1.9, -.2, 'z', 12, .008, 'black')
        b.rod((q*.62, 1.92, .2), (q*.62, 2.06, .2), .008, 4, 'dark'); [b.ring(r, .005, q*.62, 2.14, .2, 'z', 12, 3, 'dark') for r in (.08, .04)]
        b.tube([(q*.5, .8, -.36), (q*.95, .62, -.5), (q*1.04, .95, -.62), (q*1.04, .95, .2), (q*.95, .62, .34), (q*.5, .8, .24)], .016, 4, 'rail')
    b.beam((-.4, .96, -.2), (.4, .96, -.2), .09, .06, 'grey'); b.beam((-.4, .96, .24), (.4, .96, .24), .09, .06, 'grey'); b.box(.5, .2, .3, 0, .98, .02, .03, 'grey')
    # what elevates: the cradle, and each gun with its slide, recuperator, breech ring, block, tray, and long stepped barrel
    g.cyl(.055, .74, 0, ty, tz, 'x', 14, .006, 'grey'); g.box(.5, .1, .7, 0, ty-.12, tz+.02, .025, 'grey'); g.side([(-.3, ty-.4), (0, ty-.44), (.28, ty-.36), (.32, ty-.1), (-.34, ty-.1)], .035, 0, mat='grey')
    for x in (-.155, .155):
        e_ = 1 if x > 0 else -1
        g.box(.135, .17, .92, x, ty, tz-.12, .025, 'grey'); g.box(.17, .24, .26, x, ty, tz-.66, .02, 'grey'); g.box(.11, .13, .05, x, ty+.01, tz-.805, .012, 'dark'); g.cyl(.034, .03, x, ty, tz-.83, 'z', 12, .004, 'brass')
        g.cyl(.032, .84, x, ty+.125, tz+.12, 'z', 12, .006, 'grey'); g.cyl(.04, .07, x, ty+.125, tz+.54, 'z', 12, .008, 'dark'); [g.ring(.036, .008, x, ty+.125, tz+v, 'z', 10, 4, 'dark') for v in (-.2, .4)]
        g.tube([(x+e_*.09, ty+.03, tz-.68), (x+e_*.17, ty+.07, tz-.72), (x+e_*.17, ty+.17, tz-.74)], .012, 5, 'dark')                         # the breech lever
        g.push(T(x, ty-.05, tz-.98)); g.side([(-.2, -.02), (.18, .0), (.18, -.03), (-.2, -.05)], .13, 0, mat='dark'); g.pop()   # the loading tray
        g.lathe([(0, .3), (.062, .3), (.062, .46), (.052, .5), (.052, .98), (.045, 1.02), (.043, 1.6), (.034, 2.5), (.031, 2.86), (.044, 2.88), (.05, 2.95), (.05, 3.06), (.042, L), (.021, L), (.0185, L-.1), (.0185, 2.6), (0, 2.6)], x, ty, tz, 'z', 12, 'gun'); g.ring(.055, .008, x, ty, tz+.74, 'z', 14, 5, 'gun')
    slate(b, g); return ty, tz


def gun20(g, x, ty, tz, side=1):
    """One 2 cm C/30: ribbed receiver, recoil spring, stepped barrel to its trumpet flash hider, sideways magazine, spade grip."""
    g.box(.075, .1, .62, x, ty, tz-.06, .012, 'gun'); g.box(.06, .075, .24, x, ty-.004, tz-.47, .012, 'gun'); g.cyl(.03, .05, x, ty, tz-.61, 'z', 12, .008, 'dark'); [g.box(.082, .105, .014, x, ty, tz+v, .003, 'dark') for v in (-.32, -.12, .08, .24)]
    g.lathe([(0, .24), (.042, .24), (.042, .3), (.034, .32), (.034, .56), (.04, .58), (.04, .62), (.026, .64), (.022, 1.0), (.018, 1.4), (.022, 1.42), (.024, 1.5), (.042, 1.64), (.037, 1.64), (.012, 1.5), (0, 1.5)], x, ty, tz, 'z', 10, 'gun')
    for k in range(4): g.ring(.036, .005, x, ty, tz+.35+.045*k, 'z', 7, 3, 'gun')
    g.box(.25, .05, .13, x+side*.165, ty+.02, tz+.0, .01, 'dark'); [g.box(.012, .056, .136, x+side*(.1+.07*k), ty+.02, tz, .002, 'gun') for k in range(3)]; g.cyl(.014, .5, x, ty-.072, tz+.28, 'z', 8, .003, 'gun'); g.tube([(x, ty-.05, tz-.3), (x, ty-.15, tz-.34), (x, ty-.17, tz-.4)], .013, 5, 'dark')


def flak20(b, g):
    """The 2 cm C/30 on its naval pedestal: a slim cone with a raising screw, a forked yoke, shoulder rests, ring sight."""
    ty, tz = 1.42, 0.0
    b.lathe([(0, 0), (.42, 0), (.42, .045), (.34, .075), (.19, .22), (.13, .6), (.12, .8), (.155, .82), (.155, .92), (.085, .94), (.075, 1.12), (.1, 1.13), (.1, 1.19), (0, 1.19)], ax='y', seg=24, mat='grey'); b.bolts(10, .38, 0, .045, 0, r=.02)
    for a in range(6): b.push(RY(pi/3*a+.3)); b.side([(.13, .07), (.38, .07), (.15, .36)], .016, 0, mat='grey'); b.pop()
    b.rod((.1, .87, 0), (.24, .87, 0), .014, 6, 'dark'); b.handwheel(.12, .25, .87, 0, ax='x', mat='dark', knob=False); b.tube([(-.1, .87, 0), (-.2, .87, .05), (-.24, .8, .08)], .013, 5, 'dark')
    for q in (-1, 1): b.side([(-.06, 1.16), (.06, 1.16), (.05, 1.3), (.055, ty+.05), (-.055, ty+.05), (-.05, 1.3)], .022, q*.09, mat='grey'); b.cyl(.04, .05, q*.11, ty, tz, 'x', 14, .008, 'grey')
    b.box(.2, .04, .13, 0, 1.18, 0, .01, 'grey')
    gun20(g, 0, ty, tz)
    for q in (-1, 1): g.tube([(q*.04, ty-.03, -.4), (q*.12, ty-.05, -.5), (q*.2, ty-.05, -.72), (q*.2, ty+.06, -.86), (q*.2, ty+.18, -.88)], .015, 6, 'dark'); g.tube([(q*.2, ty-.05, -.7), (q*.2, ty-.16, -.8), (q*.2, ty-.2, -.92)], .014, 6, 'dark'); g.box(.06, .2, .035, q*.2, ty+.1, -.875, .012, 'canvas'); g.cyl(.028, .06, q*.055, ty, 0, 'x', 12, .004, 'grey')
    g.rod((0, ty+.05, .2), (0, ty+.2, .2), .008, 4, 'dark'); [g.ring(r, .005, 0, ty+.29, .2, 'z', 14, 3, 'dark') for r in (.09, .05)]; g.rod((-.09, ty+.29, .2), (.09, ty+.29, .2), .004, 4, 'dark'); g.rod((0, ty+.2, .2), (0, ty+.38, .2), .004, 4, 'dark'); g.rod((0, ty+.04, -.36), (0, ty+.29, -.36), .008, 4, 'dark'); g.ring(.018, .005, 0, ty+.3, -.36, 'z', 10, 4, 'dark')
    slate(b, g); return ty, tz


def flak20q(b, g):
    """The four-barrelled 2 cm C/38: two and two at the sides of a low carriage, the gunner between them behind his shield."""
    ty, tz = .98, .05
    b.lathe([(0, 0), (.95, 0), (.95, .07), (.84, .11), (.84, .24), (0, .24)], ax='y', seg=24, mat='grey'); b.bolts(18, .9, 0, .07, 0, r=.02)
    o = mirror([(.5, -1.3), (.95, -.9), (1.0, .5), (.7, .8)]); b.prism(o, .24, .29, 'dark'); b.tube([(x, .27, z) for x, z in o], .022, 5, 'grey', closed=True)
    for q in (-1, 1):
        b.side([(-.45, .29), (.5, .29), (.3, .75), (.16, ty+.18), (-.12, ty+.18), (-.3, .8)], .06, q*.36, mat='grey'); b.cyl(.13, .1, q*.42, ty, tz, 'x', 16, .012, 'grey')
        sh = [(q*.13, .32), (q*1.02, .32), (q*1.14, .62), (q*1.14, 1.2), (q*.98, 1.5), (q*.42, 1.62), (q*.13, 1.42)]; wd = [(q*a, c) for a, c in ((.62, .62), (.82, .62), (.82, 1.34), (.62, 1.34))]; M_ = T(0, 0, .74) @ RX(-.16)
        with b.at(M_):
            b.plate(sh[::q], .014, holes=[wd[::q]], c=0, mat='grey'); b.tube([(x, y, .012) for x, y in sh], .016, 5, 'grey', closed=True); b.tube([(x, y, .016) for x, y in wd], .014, 5, 'grey', closed=True)
            for x, y in ((.24, .42), (.24, .9), (.24, 1.34), (.96, .42), (1.05, .7), (1.05, 1.15), (.7, 1.5)): b.lathe([(.022, 0), (.018, .016), (0, .02)], q*x, y, .012, 'z', 6, 'grey')
            b.beam((q*.42, .36, -.02), (q*.42, 1.56, -.02), .04, .03, 'grey')
        b.rod((q*.38, .6, .3), (q*.5, .62, .6), .018, 5, 'grey'); b.rod((q*.4, 1.1, .1), (q*.5, 1.6, .5), .016, 5, 'grey')
        b.handwheel(.13, q*.2, .82, -.42, ax='z', mat='dark', knob=False); b.box(.3, .4, .3, q*.62, .5, -.72, .025, 'grey')
    b.rod((0, .29, -.85), (0, .58, -.85), .04, 8, 'grey'); b.box(.4, .06, .36, 0, .61, -.85, .02, 'canvas'); b.box(.38, .34, .05, 0, .82, -1.05, .02, 'canvas'); b.beam((0, 1.2, .1), (0, 1.55, .1), .05, .05, 'grey'); b.box(.22, .16, .3, 0, 1.62, .1, .02, 'dark')
    g.cyl(.08, .92, 0, ty, tz, 'x', 14, .01, 'grey')
    for q in (-1, 1):
        g.box(.1, .56, .4, q*.52, ty, tz, .02, 'grey')
        for e in (-.19, .19): gun20(g, q*.72, ty+e, tz, q)
    slate(b, g); return ty, tz


def tubes533(b, g, n_=4, cab=True, dz=0.0):
    """A quadruple (or triple) bank of 53.3 cm tubes, as the light cruisers' and the Tirpitz's: four tubes side by side on a low
    carriage, spoons at their mouths, the training number's plated cab over their after half."""
    h, d, r = 1.12, .66, .3; X = [(i-(n_-1)/2)*d for i in range(n_)]; e = (4-n_)*d/2; k_ = X[-1]; Z0, Z1 = -2.62, 5.4
    b.lathe([(0, 0), (1.3, 0), (1.3, .08), (1.16, .12), (1.16, .3), (1.24, .34), (1.24, .46), (0, .46)], ax='y', seg=44, mat='grey'); b.bolts(28, 1.23, 0, .08, 0, r=.024)
    if dz: b.push(T(0, 0, dz))                                               # the tubes set further aft or ahead on their ring
    # her bed: two long girders, cross frames with a cradle under each tube
    for q in (-1, 1): b.beam((q*(.95-e), .58, -2.3), (q*(.95-e), .58, 3.0), .12, .24, 'grey'); b.beam((q*(.95-e), .58, 3.0), (q*(.95-e), .72, 3.7), .1, .14, 'grey')
    for z in (-2.0, -.75, .75, 2.1, 3.3): b.front([(-1.4+e, h-.06), (-1.34+e, .7), (-1.0+e, .52), (1.0-e, .52), (1.34-e, .7), (1.4-e, h-.06)], .1, z, mat='grey')
    for i, x in enumerate(X):
        b.lathe([(0, Z0-.16), (.16, Z0-.15), (.27, Z0-.07), (.33, Z0-.04), (.33, Z0+.1), (r, Z0+.12), (r, -1.42), (.325, -1.4), (.325, -1.3), (r, -1.28), (r, .7), (.325, .72), (.325, .82), (r, .84), (r, 2.05), (.325, 2.07), (.325, 2.17), (r, 2.19),
                 (r, 3.75), (.318, 3.77), (.318, 3.87), (.285, 3.87), (.28, 2.9), (0, 2.9)], x, h, 0, 'z', 20, 'grey'); b.lathe([(.27, 3.1), (0, 3.12)], x, h, 0, 'z', 16, 'black')
        # her spoon: the upper half of the tube run on, its lip drawn in
        n, m = 5, 10; V = []; F = []; M = 2*(m+1)
        for k in range(n+1):
            t = k/n; z = lerp(3.85, Z1, t); A = lerp(pi*.5, pi*.3, t*t)
            for q_ in (r, r-.02): V += [(x+q_*math.cos(pi/2-A+2*A*j/m), h+q_*math.sin(pi/2-A+2*A*j/m), z) for j in range(m+1)]
        for k in range(n):
            a, c = k*M, (k+1)*M
            for j in range(m): F += [(a+j, a+j+1, c+j+1, c+j), (a+m+1+j, c+m+1+j, c+m+2+j, a+m+2+j)]
            F += [(a, c, c+m+1, a+m+1), (a+m, a+2*m+1, c+2*m+1, c+m)]
        F += [(n*M+j, n*M+j+1, n*M+m+2+j, n*M+m+1+j) for j in range(m)]; b.add(V, F, 'grey')
        # breech door: its hinge, clips and wheel; the air flask on her back, the gyro box, stop and depth gear
        b.handwheel(.13, x, h, Z0-.24, ax='z', mat='dark', knob=False); b.box(.1, .14, .16, x, h+.33, Z0+.03, .015, 'dark')
        for k in range(8): a = 2*pi*k/8+.2; b.cube(.05, .05, .1, x+.315*math.cos(a), h+.315*math.sin(a), Z0+.03, 'dark')
        b.box(.2, .1, .34, x, h+.32, 1.4, .015, 'grey'); b.cyl(.05, .07, x, h+.36, 1.0, 'y', 10, .008, 'dark'); b.box(.14, .06, .3, x, h+.31, 2.7, .012, 'grey')
        b.lathe([(0, 2.35), (.06, 2.37), (.085, 2.42), (.085, 3.3), (.06, 3.36), (0, 3.38)], x+.0, h+.38, 0, 'z', 12, 'grey') if i in (0, n_-1) else None
    for z in (-1.35, .77, 2.12): b.tube([(X[0]-.34, h-.06, z)]+[(x+.335*math.cos(a), h+.335*math.sin(a), z) for x in X for a in (2.2, pi/2, .94)]+[(X[-1]+.34, h-.06, z)], .03, 5, 'grey')
    b.cyl(.035, 2.7-2*e, 0, h+.42, 1.4, 'x', 8, .005, 'dark')
    if dz: b.pop()
    if not cab: return h, 0.0
    # the cab: plated sides, a sloped face with its sight ports, open behind but for a rail
    t = h+.33; S = mirror([(1.18, -2.25), (1.18, -.55), (.8, -.05)]); b.prism(S, t-.02, t+.03, 'dark')
    for q in (-1, 1): [b.beam((q*x, h+.1, z), (q*x, t, z), .08, .08, 'grey') for x, z in ((1.0, -2.0), (1.0, -.7))]
    o = [(1.18, -1.9), (1.18, -.55), (.8, -.05), (-.8, -.05), (-1.18, -.55), (-1.18, -1.9)]; b.wall(o, t, t+1.42, .03); b.tube([(x, t+.03, z) for x, z in o], .025, 5, 'grey'); b.tube([(x, t+1.42, z) for x, z in o], .025, 5, 'grey')
    b.prism([(1.2, -1.95), (1.2, -.54), (.81, -.03), (-.81, -.03), (-1.2, -.54), (-1.2, -1.95)][::-1], t+1.42, t+1.46, 'grey'); b.tube([(q_*1.12, t+v, -2.2) for q_, v in ((-1, .03), (-1, .95), (1, .95), (1, .03))], .02, 5, 'rail')
    for x in (-.45, 0, .45): b.box(.3, .2, .06, x, t+1.12, -.04, .015, 'grey'); b.cube(.22, .12, .02, x, t+1.12, -.005, 'glass'); b.cube(.32, .025, .09, x, t+1.24, 0, 'grey')
    for q in (-1, 1):
        with b.at(T(q*.99, t+1.12, -.3) @ RY(q*.86)): b.box(.3, .2, .06, 0, 0, .02, .015, 'grey'); b.cube(.22, .12, .02, 0, 0, .055, 'glass')
        for v in (.12, 1.32): [b.lathe([(.02, 0), (.016, .015), (0, .018)], q*1.195, t+v, lerp(-1.85, -.6, k/6), 'x' if q > 0 else '-x', 5, 'grey') for k in range(7)]
        b.rod((q*.5, t, -1.3), (q*.5, t+.42, -1.3), .035, 8, 'grey'); b.box(.38, .06, .34, q*.5, t+.45, -1.3, .02, 'canvas'); b.box(.36, .28, .05, q*.5, t+.66, -1.48, .02, 'canvas')
        b.lathe([(.12, 0), (.1, .6), (.14, .64), (.14, .74), (0, .76)], q*.5, t, -.62, 'y', 12, 'grey'); b.handwheel(.18, q*.5, t+.66, -.8, ax='z', mat='dark', knob=False)
    b.lathe([(.2, 0), (.2, .16), (.26, .2), (.26, .26), (0, .32)], 0, t+1.46, -1.2, 'y', 16, 'grey'); b.box(.5, .1, .4, .55, t+1.5, -1.3, .02, 'grey')
    return h, 0.0


def tubes3(b, g): return tubes533(b, g, 3)
def tubes5(b, g): return tubes533(b, g, 5)


def tubes4h(b, g):
    """The Panzerschiffe's fourfold bank under its weather house (NH 80974): a plated shell with an arched roof over the
    whole mounting, open at its fore end where the four spoons stand out, doors behind, the sights' ports high in its face."""
    h, tz = tubes533(b, g, 4, False); W, z0, z1 = 1.72, -3.35, 2.75; H = h+1.42
    o = [(W, .42), (W, H-.55)]+[(W-.5+.5*math.cos(t), H-.55+.42*math.sin(t)) for t in [lerp(.15, pi/2, i/6) for i in range(7)]]+[(W*.35, H-.04), (0, H)]; m = o+[(-x, y) for x, y in o[:-1][::-1]]; n = len(m)
    for k, mat, fl in ((1, 'grey', False), (.985, 'dark', True)):
        V = [(x*k, y*(k if y > 1 else 1), z) for z in (z0, z1) for x, y in m]; F = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; b.add(V, F if fl else [f[::-1] for f in F], mat)
    b.add([(x, y, z0) for x, y in m], [tuple(range(n)), tuple(range(n))[::-1]], 'grey')
    for z in (z0, -1.8, -.3, 1.2, z1): b.tube([(x*1.004, y*1.002, z) for x, y in m], .028 if z not in (z0, z1) else .04, 5, 'grey')
    for q in (-1, 1):
        b.beam((q*W, .44, z0), (q*W, .44, z1), .08, .1, 'grey'); [b.lathe([(.022, 0), (.018, .016), (0, .02)], q*W, v, lerp(z0+.15, z1-.15, i/26), 'x' if q > 0 else '-x', 5, 'grey') for i in range(27) for v in (.62, H-.62)]
        b.push(T(q*W, .5, -2.55) @ RY(q*pi/2)); b.door(0, 0, 0, 'z+', .7, min(1.5, H-1.15)); b.pop(); b.tube([(q*W, H-.75, -1.6), (q*(W+.08), H-.75, -1.5), (q*(W+.08), H-.75, 1.9), (q*W, H-.75, 2.0)], .018, 5, 'rail')
        for v in [.7+.32*k for k in range(int((H-1.2)/.32))]: b.tube([(q*W, v, .3), (q*(W+.12), v, .3), (q*(W+.12), v, .7), (q*W, v, .7)], .014, 4, 'rail')
        b.push(T(q*.8, H-.1, -2.2)); b.box(.7, .08, .7, 0, .06, 0, .02, 'grey'); [b.cyl(.026, .16, q_*.33, .1, 0, 'z', 8, .004, 'dark') for q_ in (-1, 1)]; b.pop(); b.push(T(q*.75, .5, z0) @ RY(pi)); b.door(0, 0, 0, 'z+', .68, min(1.5, H-.9)); b.pop()
        b.lathe([(.15, 0), (.15, .12), (.24, .16), (.24, .26), (0, .3)], q*.9, H-.06, .6, 'y', 14, 'grey')
    # the lip over the spoons with the layers' three ports
    b.add([(x, max(y, h+.52), z1-.02) for x, y in m], [tuple(range(n)), tuple(range(n))[::-1]], 'grey')
    for x in (-.8, 0, .8): b.box(.36, .22, .07, x, H-.36, z1, .015, 'grey'); b.cube(.27, .13, .02, x, H-.36, z1+.04, 'glass'); b.cube(.4, .03, .12, x, H-.22, z1+.05, 'grey')
    return h, tz


# ---- the 28 cm triple, Drh LC/34 ---------------------------------------------------------------------------
# Off photographs of the Scharnhorst's and the Gneisenau's turrets (NH 101571, NH 97538: the flat bolted face with its
# three tall slots and the sight ports between, the roof's plates sloping to the sides, the rounded rear) and the
# published sizes of the gun.
T28 = [(-7.75, .3, 2.3, 1.92, 1.6, 2.62), (-7.35, .16, 4.0, 1.95, 2.85, 2.84), (-6.75, .1, 4.98, 1.96, 3.35, 2.98), (-5.8, .08, 5.15, 1.96, 3.3, 3.3), (-.8, .06, 5.15, 1.92, 3.25, 3.3), (2.9, .06, 4.62, 1.84, 2.95, 2.4), (3.96, .06, 4.3, 1.76, 2.75, 2.06), (4.67, .06, 4.1, .16, 4.03, .22)]


def turret28(b, g, rf=True, S=T28, L=11.35, H=3.3, bare=False):
    ty, tz = 1.36, 2.5; house_(b, S, bead=.02); zt, z0_, yt, y0_ = S[-2][0], S[-1][0], S[-2][5], S[-1][5]
    b.lathe([(0, -.3), (4.9, -.3), (4.9, -.05), (4.78, 0), (4.78, .28), (4.6, .4), (0, .4)], ax='y', seg=72, mat='grey'); b.bolts(56, 4.84, 0, -.05, 0, r=.032)
    face = math.atan2(z0_-zt, yt-y0_); fz = lambda y: z0_-(y-y0_)*math.tan(face)
    for q in (1, -1):
        for i in range(24): z = lerp(-6.4, 3.7, i/23); x, y, a = on_slope(S, z, .1, q); b.push(T(x, y, z) @ RZ(-q*(pi/2-a))); b.lathe([(.042, 0), (.038, .03), (0, .035)], ax='y', seg=7, mat='grey'); b.pop()
        for z in (-3.0, .2, 2.4):                                                 # her plates' butts, down the side and over the slope
            x0, y0, a = on_slope(S, z, 0, q); x1, y1, a = on_slope(S, z, 1, q); b.beam((x0+q*.005, .16, z), (x0+q*.005, y0, z), .018, .18, 'grey'); b.beam((x0+q*.004, y0+.004, z), (x1+q*.004, y1+.004, z), .018, .18, 'grey') if z < -.8 else None
            for v in [.3+.3*k for k in range(6)]: b.lathe([(.024, 0), (0, .024)], x0+q*.014, v, z, 'x' if q > 0 else '-x', 5, 'grey')
        for i in range(26): z = lerp(-6.2, 4.2, i/25); x, y, a = on_slope(S, z, 0, q); b.lathe([(.036, 0), (.032, .03), (0, .035)], x, .34, z, 'x' if q > 0 else '-x', 6, 'grey')
        b.box(.06, .2, 4.4, q*(on_slope(S, -1.0, 0, 1)[0]+.02), .3, -3.1, .015, 'grey')                                    # the bolted strip over her roller path's guard
        # the ladder up her side
        z = -2.1; x, y, a = on_slope(S, z, 0, q); X_, Y, a = on_slope(S, z, 1, q)
        for e in (-.21, .21): b.tube([(x-q*.02, .4, z+e), (x+q*.16, .45, z+e), (x+q*.16, y+.05, z+e), (X_+q*.1, Y+.14, z+e), (X_-q*.2, Y, z+e)], .021, 5, 'rail')
        for i in range(5): b.rod((x+q*.16, .6+.28*i, z-.21), (x+q*.16, .6+.28*i, z+.21), .015, 5, 'rail')
        for i in range(7): t = (i+.5)/7; b.rod((lerp(x+q*.16, X_+q*.1, t), lerp(y+.05, Y+.14, t), z-.21), (lerp(x+q*.16, X_+q*.1, t), lerp(y+.05, Y+.14, t), z+.21), .015, 5, 'rail')
        for z0, z1, v in ((-6.0, -3.4, 1.6), (-1.5, .1, 1.6), (.6, 2.3, 1.55)): x0, x1 = on_slope(S, z0, 0, q)[0], on_slope(S, z1, 0, q)[0]; b.tube([(x0, v, z0), (x0+q*.09, v, z0+.08), (x1+q*.09, v, z1-.08), (x1, v, z1)], .017, 5, 'rail')
        # the hood of her rangefinder's arm out of the slope; where it was landed the opening is plated over
        zc = -4.1
        if rf:
            R = []
            for x, e, h0, h1 in ((3.0, 1.06, 1.94, 3.14), (4.7, 1.06, 1.94, 3.14), (5.4, 1.05, 1.96, 3.12), (5.62, .97, 2.05, 3.04), (5.7, .8, 2.2, 2.9)): R.append([(q*x, y, zc+z) for z, y in rrect(-e, h0, e, h1, .3 if x < 5.6 else .22, 5)])
            b.loft(R if q > 0 else [r[::-1] for r in R], 'grey'); b.push(T(q*5.0, 2.52, zc+1.065)); b.box(.6, .7, .06, 0, 0, 0, .03, 'grey'); b.box(.38, .46, .05, 0, 0, .035, .02, 'glass'); [b.cube(.07, .1, .05, a_*.28, c*.2, .035, 'dark') for a_ in (-1, 1) for c in (-1, 0, 1)]; b.pop()
            for c in (-.35, 0, .35): b.beam((q*5.45, 2.52+c, zc-1.02), (q*5.45, 2.52+c, zc-1.09), .1, .04, 'dark')
        else:
            x, y, a = on_slope(S, zc, .52, q); b.push(T(x, y, zc) @ RY(q*pi/2) @ RX(-a)); b.plate(rrect(-1.0, -.72, 1.0, .72, .34, 5), .06, m=T(0, 0, .02), c=.015, mat='grey'); [b.lathe([(.036, 0), (.03, .028), (0, .033)], .9*math.cos(t), .62*math.sin(t), .05, 'z', 7, 'grey') for t in [2*pi*i/18 for i in range(18)]]; b.pop()
        # the periscope's post forward of it
        x, y, a = on_slope(S, .5, .62, q); b.push(T(x, y, .5) @ RY(q*pi/2) @ RX(-a)); b.plate([(.38*math.cos(t), .44*math.sin(t)) for t in [2*pi*i/20 for i in range(20)]], .06, m=T(0, 0, .02), c=.012, mat='grey'); b.pop(); b.lathe([(.23, -.3), (.23, .62), (.19, .66), (0, .66)], x, y, .5, 'y', 20, 'grey'); b.cube(.24, .13, .03, x, y+.48, .5+.225, 'glass')
        # her rear: the shell doors' hoods, a grip and a door
        b.push(T(q*3.2, 0, -7.56) @ RY(pi-q*.42))
        prof = [(.46*math.sin(t), .38*math.cos(t)) for t in [lerp(-pi/2, pi/2, i/10) for i in range(11)]]; R = [[(s*k, v, z*k) for s, z in prof]+[(.46*k, v, -.2), (-.46*k, v, -.2)] for v, k in ((.45, 1), (1.75, 1), (1.98, .93), (2.1, .75), (2.16, .45))]; b.loft([r[::-1] for r in R], 'grey'); b.tube([(s*1.01, 1.2, z*1.01) for s, z in prof], .02, 5, 'grey'); b.pop()
        # on her roof: hatches, ventilators, a rail along the edge
        b.push(T(q*1.75, H, -2.6)); b.box(.9, .1, .9, 0, .05, 0, .03, 'grey'); b.box(.76, .06, .76, 0, .12, 0, .02, 'grey'); [b.cyl(.033, .19, q*.42, .13, e, 'z', 8, .006, 'dark') for e in (-.24, .24)]; b.pop()
        for z in (-5.0, -1.3): b.lathe([(.19, 0), (.19, .15), (.32, .19), (.32, .32), (.2, .4), (0, .42)], q*2.75, H, z, 'y', 18, 'grey')
        b.rail([(q*3.1, H, z) for z in (-5.6, -3.4)], .75, 2, 1.1); b.rail([(q*3.1, H, z) for z in (-2.9, -.95)], .75, 2, 1.0)
    b.push(T(0, .6, -7.76) @ RY(pi)); b.door(0, 0, 0, 'z+', .7, 1.1); b.pop()
    for z in (-4.0, -1.6): x = on_slope(S, z, 1)[0]; b.box(2*x-.2, .03, .17, 0, H+.012, z, .008, 'grey')
    b.push(T(0, on_slope(S, 1.6, 1)[1]+.01, 1.6) @ RX(math.atan2(.9, 3.7))); b.box(5.6, .03, .17, 0, 0, 0, .008, 'grey'); b.pop()
    for i in range(11): b.lathe([(.04, 0), (.036, .03), (0, .035)], lerp(-2.6, 2.6, i/10), on_slope(S, 3.75, 1)[1], 3.75, 'y', 7, 'grey')
    b.lathe([(.28, 0), (.28, .28), (.23, .34), (0, .35)], 0, H, -5.0, 'y', 20, 'grey')
    # her three ports: tall slots in the face with a bolted lip, a leather boot standing out of each
    for x in (-2.75, 0, 2.75):
        slot(b, x, .54, [(.5, fz(.5)), (yt, zt), (2.55, 2.28) if S is T28 else (on_slope(S, zt-1.6, 1)[1], zt-1.6)], .09, .22, .03)
        if bare: g.lathe([(.47, 1.4), (.47, 2.9), (.44, 3.0), (.44, 4.6), (.4, 4.7), (.36, 4.72)], x, ty, tz-1.6, 'z', 30, 'grey'); g.ring(.455, .02, x, ty, tz+1.35, 'z', 30, 5, 'grey')
        else: boot(g, x, ty, fz(ty)-.5, 5.95, .36, [(0, .49, .95, .52), (.18, .5, .98, .58), (.34, .49, .84, .62), (.48, .46, .62, .58), (.62, .43, .48, .5), (.8, .395, .4, .42), (1, .375, .375, .375)])
        barrel(g, x, ty, tz, [(.36, .8), (.36, 4.0), (.35, 4.05), (.335, 5.6), (.31, 5.66), (.285, 7.6), (.272, 7.66), (.225, 10.2), (.215, 11.0)], .1415, L, 28)
        for v, r in ((4.02, .366), (5.63, .34), (7.63, .292)): g.ring(r, .011, x, ty, tz+v, 'z', 24, 4, 'grey')
    for x in (-1.375, 1.375):                                                             # the sight ports between the guns, wide and low, a shutter to each
        for y in (1.36,):
            b.push(T(x, y, fz(y)) @ RX(-face)); b.box(1.24, .5, .08, 0, 0, .01, .02, 'grey'); b.cube(.46, .34, .02, .32, 0, .055, 'black'); b.box(.5, .38, .04, -.3, 0, .06, .01, 'grey'); [b.beam((-.62, v, .06), (.62, v, .06), .045, .06, 'grey') for v in (-.24, .24)]; [b.cube(.05, .09, .05, e*.58, c*.17, .06, 'dark') for e in (-1, 1) for c in (-1, 1)]; b.pop()
    for q in (-1, 1):
        for i in range(8): x = q*lerp(3.42, 4.0, 0); b.lathe([(.03, 0), (0, .03)], x, .4+.2*i, fz(.4+.2*i), 'z', 6, 'grey')
        b.push(T(q*3.72, 1.3, fz(1.3)) @ RX(-face)); b.box(.4, .5, .08, 0, 0, .01, .02, 'grey'); b.cube(.26, .34, .02, 0, 0, .055, 'black'); b.cube(.46, .05, .14, 0, .28, .06, 'grey'); b.pop()
    slate(b, g); return ty, tz


def turret28a(b, g): return turret28(b, g, False)


# The Panzerschiffe's, Drh LC/28: lower and longer in the slope than the Scharnhorst's, a ridge athwart her roof that falls
# away to the guns and to her rear (NH 104024, NH 80897, NH 81737).
T28P = [(-8.15, .3, 1.7, 1.7, 1.25, 2.2), (-7.4, .16, 3.9, 1.8, 2.3, 2.6), (-6.3, .1, 4.92, 1.88, 2.75, 2.95), (-5.1, .08, 5.05, 1.9, 2.8, 3.32), (-1.0, .06, 5.0, 1.88, 2.72, 3.34), (2.5, .06, 4.42, 1.78, 2.6, 2.45), (3.72, .06, 4.18, 1.72, 2.55, 2.1), (4.5, .06, 4.0, .16, 3.93, .22)]


def turret28p(b, g): return turret28(b, g, True, T28P, 10.95, 3.33, True)


# ---- the 15 cm single in its shield, MPL C/35 -----------------------------------------------------------------
S15M = [(-1.75, .5, 1.02, 1.5, .8, 2.02), (-.3, .34, 1.2, 1.62, .95, 2.3), (.9, .3, 1.2, 1.56, .95, 2.24), (1.5, .28, 1.14, 1.4, .92, 1.98), (1.98, .26, 1.08, .36, 1.05, .42)]


def flak15(b, g):
    ty, tz, L = 1.42, .55, 7.25; S = S15M; house_(b, S, bead=.014)
    b.lathe([(0, 0), (1.18, 0), (1.18, .08), (1.04, .13), (.9, .3), (.86, .5), (0, .5)], ax='y', seg=40, mat='grey'); b.bolts(26, 1.1, 0, .08, 0, r=.024)
    face = math.atan2(1.98-1.5, 1.98-.42); fz = lambda y: 1.98-(y-.42)*math.tan(face)
    # her open rear: the dark of the shield, the crew's platform, the breech and the rammer's tray, the seats
    b.box(1.9, 1.2, .04, 0, 1.18, -1.76, .02, 'black'); b.tube([(x, y, -1.78) for x, y in ((-1.02, .5), (-1.02, 1.5), (-.8, 2.02), (.8, 2.02), (1.02, 1.5), (1.02, .5))], .035, 6, 'grey'); b.prism([(1.1, -2.7), (1.1, -1.7), (-1.1, -1.7), (-1.1, -2.7)][::-1], .4, .45, 'dark'); [b.beam((q*1.0, .42, -2.65), (q*1.0, .42, -1.6), .06, .1, 'grey') for q in (-1, 1)]
    g.box(.6, .62, .7, 0, ty, -1.95, .08, 'grey'); g.box(.36, .34, .12, 0, ty, -2.33, .04, 'dark'); g.beam((0, ty-.36, -2.9), (0, ty-.36, -1.7), .3, .07, 'grey'); g.lathe([(.16, -1.7), (.16, .2), (0, .2)], 0, ty+.42, 0, 'z', 14, 'grey')
    for q in (1, -1):
        b.rod((q*.72, .44, -2.2), (q*.72, .85, -2.2), .035, 8, 'grey'); b.box(.36, .06, .32, q*.72, .88, -2.2, .02, 'canvas'); b.handwheel(.2, q*.72, 1.3, -1.84, ax='z', mat='dark', knob=False)
        for i in range(12): z = lerp(-1.55, 1.3, i/11); x, y, a = on_slope(S, z, 0, q); [b.lathe([(.02, 0), (0, .02)], x, v, z, 'x' if q > 0 else '-x', 5, 'grey') for v in (.56, 1.36)]
        for z in (-.9, .45): x0, y0, a = on_slope(S, z, 0, q); x1, y1, a = on_slope(S, z, 1, q); b.beam((x0+q*.003, .42, z), (x0+q*.003, y0, z), .012, .12, 'grey'); b.beam((x0+q*.002, y0+.003, z), (x1+q*.002, y1+.003, z), .012, .12, 'grey')
        x = on_slope(S, -1.0, 0, q)[0]; b.tube([(x, 1.25, -1.4), (x+q*.07, 1.25, -1.35), (x+q*.07, 1.25, -.1), (x, 1.25, -.05)], .014, 5, 'rail'); b.push(T(on_slope(S, .1, 0, q)[0]-q*.01, .52, .1) @ RY(q*pi/2)); b.plate(rrect(-.3, 0, .3, .82, .1, 3), .035, m=T(0, 0, .015), c=.008, mat='grey'); [b.cube(.09, .05, .05, -.28, v, .04, 'dark') for v in (.16, .64)]; b.pop()
        b.push(T(q*.7, 1.36, fz(1.36)) @ RX(-face)); b.box(.38, .42, .06, 0, 0, .01, .015, 'grey'); b.cube(.24, .28, .02, 0, 0, .045, 'black'); b.cube(.42, .04, .12, 0, .23, .05, 'grey'); b.pop()
        b.push(T(q*.52, 2.3, -.1)); b.box(.5, .06, .55, 0, .02, 0, .015, 'grey'); [b.cube(.04, .05, .1, e, .06, .0, 'dark') for e in (-.18, .18)]; b.pop()
    b.lathe([(.16, 0), (.16, .1), (.24, .13), (.24, .22), (0, .27)], 0, on_slope(S, -.9, 1)[1]-.02, -.9, 'y', 16, 'grey')
    slot(b, 0, .27, [(.78, fz(.78)), (1.98, 1.5), (2.2, 1.0)], .05, .15, .024, 'black')
    boot(g, 0, ty, fz(ty)-.12, 2.6, .2, [(0, .24, .5, .42), (.22, .245, .47, .44), (.5, .23, .33, .37), (.78, .215, .24, .26), (1, .205, .205, .205)], 'dark', 16, (.3, .55, .8))
    barrel(g, 0, ty, tz, [(.182, .3), (.182, 2.6), (.19, 2.62), (.19, 2.72), (.165, 2.76), (.15, 4.4), (.132, 6.0), (.128, 6.85)], .0746, L, 24)
    slate(b, g); return ty, tz


# ---- the Schnellboote's ----------------------------------------------------------------------------------------
def flak20z(b, g):
    """Two 2 cm C/38 side by side on the light pedestal the Schnellboote had amidships: a cone bolted to the deck, a head
    that turns on it, the shield in two leaves, the gunner standing between his shoulder rests."""
    ty, tz = 1.33, .06
    b.lathe([(0, 0), (.4, 0), (.4, .05), (.33, .08), (.2, .3), (.15, .66), (.14, .84), (.18, .86), (.18, .95), (0, .95)], ax='y', seg=28, mat='grey'); b.bolts(10, .36, 0, .05, 0, r=.018)
    for a in range(4): b.push(RY(pi/4+a*pi/2)); b.side([(.14, .06), (.33, .06), (.16, .5), (.13, .5)], .018, 0, mat='grey'); b.pop()
    b.box(.5, .1, .34, 0, 1.0, .02, .02, 'grey')
    for q in (-1, 1): b.side([(-.17, 1.02), (.2, 1.02), (.13, ty+.1), (-.07, ty+.1)], .035, q*.25, mat='grey'); b.lathe([(.07, 0), (.07, .035), (.04, .05), (0, .05)], q*.268, ty, tz, 'x' if q > 0 else '-x', 14, 'grey'); b.handwheel(.11, q*.36, 1.1, -.12, ax='x', mat='dark', knob=False)
    with b.at(T(0, 0, .52) @ RX(-.14)):
        for q in (-1, 1):
            sh = [(q*.2, .72), (q*.6, .72), (q*.68, .9), (q*.68, 1.5), (q*.56, 1.72), (q*.2, 1.72)]; b.plate(sh[::q], .012, c=0, mat='grey'); b.tube([(x, y, .01) for x, y in sh], .014, 5, 'grey', closed=True); b.beam((q*.42, .74, -.02), (q*.42, 1.7, -.02), .035, .025, 'grey')
            for x, y in ((.27, .8), (.55, .8), (.62, 1.0), (.62, 1.4), (.27, 1.64), (.5, 1.64), (.27, 1.2)): b.lathe([(.018, 0), (.014, .013), (0, .016)], q*x, y, .012, 'z', 6, 'grey')
        b.beam((-.62, .76, -.03), (.62, .76, -.03), .035, .03, 'grey')
    for q in (-1, 1): b.rod((q*.24, 1.04, .15), (q*.42, .9, .38), .016, 5, 'grey'); b.rod((q*.25, 1.38, .1), (q*.42, 1.5, .3), .014, 5, 'grey')
    g.cyl(.045, .56, 0, ty, tz, 'x', 14, .008, 'grey'); g.box(.2, .12, .34, 0, ty, tz-.02, .02, 'grey')
    for q in (-1, 1):
        gun20(g, q*.15, ty, tz)
        g.tube([(q*.1, ty-.04, -.42), (q*.16, ty-.06, -.6), (q*.24, ty-.05, -.8), (q*.24, ty+.16, -.9)], .015, 6, 'dark'); g.box(.07, .2, .035, q*.24, ty+.12, -.9, .012, 'canvas')
    g.rod((0, ty+.06, .2), (0, ty+.26, .2), .008, 4, 'dark'); [g.ring(r, .005, 0, ty+.35, .2, 'z', 16, 3, 'dark') for r in (.1, .055)]; g.rod((-.1, ty+.35, .2), (.1, ty+.35, .2), .004, 4, 'dark'); g.rod((0, ty+.25, .2), (0, ty+.45, .2), .004, 4, 'dark'); g.rod((0, ty+.06, -.3), (0, ty+.35, -.3), .008, 4, 'dark'); g.ring(.02, .005, 0, ty+.36, -.3, 'z', 10, 4, 'dark')
    slate(b, g); return ty, tz


def flak37s(b, g):
    """The 3.7 cm Flak M42 on its single naval mounting: pedestal, a head with the layer's seat to port and the trainer's to
    starboard, a shield in two leaves with a sloping top, the eight-round clip tray on the gun's left, its long jacketless barrel."""
    ty, tz, L = 1.42, .04, 2.6
    b.lathe([(0, 0), (.6, 0), (.6, .06), (.52, .1), (.3, .3), (.24, .6), (.23, .8), (.3, .83), (.3, .95), (0, .95)], ax='y', seg=36, mat='grey'); b.bolts(14, .555, 0, .06, 0, r=.022)
    for a in range(6): b.push(RY(a*pi/3)); b.side([(.22, .08), (.5, .08), (.26, .5), (.22, .5)], .022, 0, mat='grey'); b.pop()
    b.box(.78, .13, .6, 0, 1.0, 0, .025, 'grey')
    for q in (-1, 1):
        b.side([(-.3, 1.05), (.3, 1.05), (.17, ty+.16), (-.1, ty+.16)], .05, q*.27, mat='grey'); b.lathe([(.11, 0), (.11, .05), (.07, .07), (0, .07)], q*.295, ty, tz, 'x' if q > 0 else '-x', 18, 'grey')
        b.box(.16, .28, .3, q*.44, 1.12, -.1, .03, 'grey'); b.handwheel(.15, q*.55, 1.14, -.28, ax='z', mat='dark'); b.rod((q*.44, 1.14, -.26), (q*.55, 1.14, -.27), .018, 6, 'dark')
        b.tube([(q*.36, .96, -.28), (q*.5, .7, -.62), (q*.52, .66, -.78)], .03, 7, 'grey'); b.box(.32, .045, .3, q*.52, .7, -.82, .018, 'canvas'); b.box(.3, .24, .04, q*.52, .88, -.98, .018, 'canvas'); b.rod((q*.52, .7, -.94), (q*.52, .9, -.99), .014, 5, 'dark'); b.beam((q*.38, .34, -.36), (q*.62, .34, -.36), .1, .025, 'dark'); b.rod((q*.46, .96, -.1), (q*.5, .35, -.36), .018, 5, 'grey')
        sh = [(q*.17, .42), (q*.86, .42), (q*1.0, .66), (q*1.0, 1.42), (q*.17, 1.42)]; M_ = T(0, 0, .62) @ RX(-.1)
        with b.at(M_):
            b.plate(sh[::q], .014, c=0, mat='grey'); b.tube([(x, y, .012) for x, y in sh], .016, 5, 'grey', closed=True); [b.beam((q*x, .44, -.02), (q*x, 1.4, -.02), .04, .03, 'grey') for x in (.36, .74)]
            for x, y in ((.25, .5), (.55, .5), (.82, .5), (.92, .72), (.92, 1.04), (.92, 1.34), (.55, 1.34), (.25, 1.34), (.25, .9)): b.lathe([(.02, 0), (.016, .015), (0, .018)], q*x, y, .012, 'z', 6, 'grey')
            with b.at(T(0, 1.42, 0) @ RX(-.62)): t_ = [(q*.17, 0), (q*1.0, 0), (q*.84, .42), (q*.17, .42)]; b.plate(t_[::q], .014, c=0, mat='grey'); b.tube([(x, y, .012) for x, y in t_], .015, 5, 'grey', closed=True); b.cube(.24, .1, .02, q*.56, .2, .012, 'black'); b.tube([(q*.42, .13, .016), (q*.7, .13, .016), (q*.7, .27, .016), (q*.42, .27, .016)], .01, 4, 'grey', closed=True)
        b.rod((q*.3, 1.0, .28), (q*.6, .8, .525), .02, 6, 'grey'); b.rod((q*.29, 1.5, .1), (q*.6, 1.4, .465), .018, 6, 'grey')
    b.rod((-.42, 1.26, -.1), (-.42, 1.86, -.1), .018, 6, 'grey'); b.box(.1, .12, .26, -.42, 1.88, -.08, .02, 'dark'); [b.ring(r, .006, -.42, 1.98, .22, 'z', 18, 4, 'dark') for r in (.13, .08, .035)]; b.rod((-.55, 1.98, .22), (-.29, 1.98, .22), .004, 4, 'dark'); b.rod((-.42, 1.85, .22), (-.42, 2.11, .22), .004, 4, 'dark'); b.rod((-.42, 1.88, .04), (-.42, 1.87, .22), .008, 4, 'dark')
    # the gun: receiver, clip tray, recoil cylinder, the smooth barrel and its slotted brake
    g.cyl(.09, .5, 0, ty, tz, 'x', 18, .012, 'grey'); g.box(.2, .26, 1.0, 0, ty, -.3, .03, 'gun'); g.box(.22, .1, .46, 0, ty+.13, -.2, .02, 'gun'); g.box(.16, .16, .16, 0, ty-.01, -.86, .03, 'dark'); g.lathe([(.05, .2), (.05, .92), (.04, .95), (0, .95)], 0, ty-.12, 0, 'z', 14, 'grey')
    g.beam((.1, ty+.06, -.22), (.42, ty+.08, -.22), .3, .035, 'grey'); [g.lathe([(.022, -.17), (.022, .06), (.016, .12), (0, .17)], .15+.05*i, ty+.12, -.24, 'z', 8, 'brass') for i in range(6)]; g.tube([(-.1, ty-.1, -.5), (-.16, ty-.24, -.6), (-.16, ty-.34, -.86)], .03, 6, 'dark')
    r = [(.075, .18), (.075, .62), (.062, .66), (.052, 1.3), (.044, 1.34), (.038, L-.42), (.038, L-.3), (.062, L-.29), (.062, L-.02), (.05, L), (.0185, L), (.0185, L-.4), (0, L-.4)]; g.lathe(r, 0, ty, tz, 'z', 20, 'gun'); [g.ring(.078, .008, 0, ty, tz+v, 'z', 18, 4, 'gun') for v in (.24, .56)]; [[g.cube(.022, .05, .05, .06*math.cos(a), ty+.06*math.sin(a), tz+L-.23+.1*i, 'black') for a in (0, pi)] for i in range(2)]
    slate(b, g); return ty, tz


# ---- the 30.5 cm quadruple of the large cruisers that never came ----------------------------------------------------------------
# Worked out from the Krupp houses of its day: the Scharnhorst's plan of plates carried out to four guns abreast, a rangefinder's
# hood out of either side abaft the slope, two fourfold 2 cm in tubs of plate on the flat of the roof.
T305 = [(-7.05, .3, 3.5, 2.0, 2.5, 2.9), (-6.4, .16, 5.0, 2.15, 3.7, 3.36), (-5.3, .1, 6.02, 2.22, 4.3, 3.6), (-1.0, .08, 6.3, 2.2, 4.42, 3.62), (.3, .06, 6.22, 2.12, 4.4, 3.52), (4.5, .06, 5.78, 1.92, 4.95, 2.46), (5.3, .06, 5.62, 1.84, 4.75, 2.14), (5.92, .06, 5.5, .16, 5.44, .22)]


def turret305(b, g):
    ty, tz, L, S = 1.36, 2.7, 13.28, T305; house_(b, S, bead=.022); zt, z0_, yt, y0_ = S[-2][0], S[-1][0], S[-2][5], S[-1][5]; top = lambda z: on_slope(S, z, 1)[1]; wx = lambda z: on_slope(S, z, 0)[0]
    b.lathe([(0, -.3), (5.7, -.3), (5.7, -.05), (5.58, 0), (5.58, .28), (5.4, .4), (0, .4)], ax='y', seg=84, mat='grey'); b.bolts(64, 5.64, 0, -.05, 0, r=.032); face = math.atan2(z0_-zt, yt-y0_); fz = lambda y: z0_-(y-y0_)*math.tan(face)
    for q in (1, -1):
        for i in range(26): z = lerp(-6.2, 4.9, i/25); x, y, a = on_slope(S, z, .1, q); b.push(T(x, y, z) @ RZ(-q*(pi/2-a))); b.lathe([(.042, 0), (.038, .03), (0, .035)], ax='y', seg=7, mat='grey'); b.pop()
        for i in range(28): z = lerp(-6.2, 5.0, i/27); b.lathe([(.036, 0), (.032, .03), (0, .035)], q*wx(z), .36, z, 'x' if q > 0 else '-x', 6, 'grey')
        for z in (-2.0, .5, 2.9):
            x0, y0, a = on_slope(S, z, 0, q); b.beam((x0+q*.005, .16, z), (x0+q*.005, y0, z), .018, .18, 'grey'); [b.lathe([(.024, 0), (0, .024)], x0+q*.014, .4+.3*k, z, 'x' if q > 0 else '-x', 5, 'grey') for k in range(6)]
        for z in (.5, 2.9): x0, y0, a = on_slope(S, z, 0, q); x1, y1, a = on_slope(S, z, 1, q); b.beam((x0+q*.004, y0+.004, z), (x1+q*.004, y1+.004, z), .018, .18, 'grey')
        # the shelf of angle along her side with the stowed bridle on it, the steps up to the roof, grips
        b.beam((q*(wx(-.6)+.1), 1.02, -.6), (q*(wx(3.8)+.1), .92, 3.8), .2, .05, 'grey'); b.tube([(q*(wx(-.4)+.16), 1.14, -.4), (q*(wx(3.6)+.16), 1.05, 3.6)], .09, 9, 'canvas'); [b.beam((q*(wx(z)+.02), .75, z), (q*(wx(z)+.18), .98, z), .05, .05, 'grey') for z in (-.2, 1.2, 2.6, 3.6)]
        z = -1.55; x, y, a = on_slope(S, z, 0, q); X_, Y, a = on_slope(S, z, 1, q)
        for e in (-.21, .21): b.tube([(x-q*.02, .4, z+e), (x+q*.16, .45, z+e), (x+q*.16, y+.05, z+e), (X_+q*.1, Y+.14, z+e), (X_-q*.2, Y, z+e)], .021, 5, 'rail')
        for i in range(6): b.rod((x+q*.16, .6+.28*i, z-.21), (x+q*.16, .6+.28*i, z+.21), .015, 5, 'rail')
        for i in range(7): t = (i+.5)/7; b.rod((lerp(x+q*.16, X_+q*.1, t), lerp(y+.05, Y+.14, t), z-.21), (lerp(x+q*.16, X_+q*.1, t), lerp(y+.05, Y+.14, t), z+.21), .015, 5, 'rail')
        for z0, z1 in ((.9, 2.6), (3.2, 4.6)): b.tube([(q*wx(z0), 1.6, z0), (q*(wx(z0)+.09), 1.6, z0+.08), (q*(wx(z1)+.09), 1.58, z1-.08), (q*wx(z1), 1.58, z1)], .017, 5, 'rail')
        # the rangefinder's hood, round-cornered, its window forward; under it the two framed loading doors
        zc = -4.0; R = []
        for x, e, h0, h1 in ((3.4, 1.32, 2.1, 3.44), (6.3, 1.32, 2.1, 3.44), (7.0, 1.3, 2.12, 3.42), (7.2, 1.2, 2.22, 3.34), (7.28, 1.02, 2.4, 3.18)): R.append([(q*x, y, zc+z) for z, y in rrect(-e, h0, e, h1, .34 if x < 7.1 else .26, 5)])
        b.loft(R if q > 0 else [r[::-1] for r in R], 'grey'); b.push(T(q*6.62, 2.78, zc+1.325)); b.box(.72, .76, .06, 0, 0, 0, .03, 'grey'); b.box(.48, .5, .05, 0, 0, .035, .02, 'glass'); [b.cube(.07, .1, .05, a_*.33, c*.22, .035, 'dark') for a_ in (-1, 1) for c in (-1, 0, 1)]; b.pop(); [b.beam((q*x, 3.45, zc-1.25), (q*x, 3.45, zc+1.25), .03, .06, 'grey') for x in (5.6, 6.7)]
        for z in (-5.05, -3.35):
            x = wx(z); b.push(T(q*(x-.03), 1.2, z) @ RY(q*pi/2)); b.box(1.3, 1.36, .12, 0, 0, .06, .05, 'grey'); b.box(.94, 1.0, .06, 0, 0, .13, .04, 'grey'); [b.beam((-.42*e, -.45, .17), (.42*e, .45, .17), .05, .04, 'grey') for e in (-1, 1)]; [b.cube(.09, .16, .08, -.6, v, .12, 'dark') for v in (-.42, .42)]; b.handwheel(.13, .22, 0, .24, ax='z', mat='dark', knob=False); b.pop()
        # the periscope's post out of the slope, hatches, ventilators, the roof's rail
        x, y, a = on_slope(S, 1.5, .6, q); b.push(T(x, y, 1.5) @ RY(q*pi/2) @ RX(-a)); b.plate([(.38*math.cos(t), .44*math.sin(t)) for t in [2*pi*i/20 for i in range(20)]], .06, m=T(0, 0, .02), c=.012, mat='grey'); b.pop(); b.lathe([(.23, -.3), (.23, .62), (.19, .66), (0, .66)], x, y, 1.5, 'y', 20, 'grey'); b.cube(.24, .13, .03, x, y+.48, 1.5+.225, 'glass')
        b.push(T(q*1.9, top(-.25), -.25)); b.box(.86, .1, .8, 0, .04, 0, .03, 'grey'); b.box(.72, .06, .66, 0, .11, 0, .02, 'grey'); [b.cyl(.033, .19, q*.4, .12, e, 'z', 8, .006, 'dark') for e in (-.2, .2)]; b.pop()
        for z, x in ((-5.4, 3.7), (-.3, 3.7)): b.lathe([(.19, 0), (.19, .15), (.32, .19), (.32, .32), (.2, .4), (0, .42)], q*x, top(z), z, 'y', 18, 'grey')
        b.push(T(q*3.4, 0, -6.9) @ RY(pi-q*.5)); prof = [(.42*math.sin(t), .34*math.cos(t)) for t in [lerp(-pi/2, pi/2, i/10) for i in range(11)]]; b.loft([r[::-1] for r in [[(s*k, v, z*k) for s, z in prof]+[(.42*k, v, -.2), (-.42*k, v, -.2)] for v, k in ((.45, 1), (1.65, 1), (1.88, .9), (2.0, .6))]], 'grey'); b.pop()
        # a tub on the roof, plated in staves, a fourfold 2 cm in it that rides round with her
        X, Z, r = q*2.14, -2.9, 1.98; H = 3.62; b.lathe([(r+.05, -.02), (r+.05, .1), (0, .1)], X, H, Z, 'y', 40, 'grey'); o = [(X+r*math.cos(t), Z+r*math.sin(t)) for t in [2*pi*i/20 for i in range(20)]]; b.wall(o+[o[0]], H+.08, H+1.12, .03, 'grey'); b.tube([(x_, H+1.12, z_) for x_, z_ in o], .032, 6, 'grey', closed=True); b.tube([(x_, H+.12, z_) for x_, z_ in o], .03, 5, 'grey', closed=True); [b.beam((x_*1+(x_-X)*.012, H+.1, z_+(z_-Z)*.012), (x_+(x_-X)*.012, H+1.1, z_+(z_-Z)*.012), .05, .04, 'grey') for x_, z_ in o[::2]]
        with b.at(T(X, H+.1, Z) @ RY(q*.12)): flak20q(b, b)
        for a_ in (-2.0, -1.2): b.push(T(X+(r+.24)*math.sin(q*a_*-1), H+.42, Z+(r+.24)*math.cos(a_)) @ RY(q*a_*-1)); b.box(.62, .56, .36, 0, .06, 0, .03, 'grey'); b.pop() if False else b.pop()
    b.push(T(0, .5, -7.06) @ RY(pi)); b.door(0, 0, 0, 'z+', .7, 1.2); b.pop(); b.push(T(0, top(1.0)+.01, 1.0) @ RX(math.atan2(1.06, 4.2))); b.box(8.6, .03, .17, 0, 0, 0, .008, 'grey'); b.pop(); b.push(T(0, top(3.0)+.01, 3.0) @ RX(math.atan2(1.06, 4.2))); b.box(9.2, .03, .17, 0, 0, 0, .008, 'grey'); b.pop()
    for i in range(19): b.lathe([(.04, 0), (.036, .03), (0, .035)], lerp(-4.6, 4.6, i/18), top(4.6)+.0, 4.6, 'y', 7, 'grey')
    b.lathe([(.28, 0), (.28, .28), (.23, .34), (0, .35)], 0, 3.6, -5.2, 'y', 20, 'grey')
    for x in (-4.2, -1.4, 1.4, 4.2):
        slot(b, x, .53, [(.5, fz(.5)), (yt, zt), (top(zt-1.5), zt-1.5)], .085, .22, .03)
        boot(g, x, ty, fz(ty)-.5, 7.5, .375, [(0, .5, .95, .52), (.18, .52, .98, .6), (.34, .51, .86, .64), (.48, .48, .64, .6), (.62, .45, .5, .52), (.8, .41, .42, .44), (1, .39, .39, .39)])
        barrel(g, x, ty, tz, [(.375, .8), (.375, 5.4), (.365, 5.45), (.35, 7.0), (.325, 7.06), (.3, 9.0), (.286, 9.06), (.238, 12.0), (.228, 12.9)], .1525, L, 28)
    slate(b, g); return ty, tz


def flak37m(b, g):
    """Two 3.7 cm Flak M42 on one mounting, Flakzwilling: the single's pedestal and shield drawn wider, a gun either side of the middle."""
    W = Matrix.Diagonal((1.28, 1.0, 1.0, 1.0)); z_ = type(b)('x')
    with b.at(W): ty, tz = flak37s(b, z_)
    for q in (-1, 1):
        with g.at(T(q*.2, 0, 0) @ Matrix.Diagonal((q*-1, 1, 1, 1))) if False else g.at(T(q*.2, 0, 0)): flak37s(z_, g)
    return ty, tz


# ---- the 12.8 cm twin, Drh LC/41, and the 5.5 cm twin, Geraet 58 ----------------------------------------------------
# Both were on the drawing board for the ships that never came. Off their published figures: L/45 and L/76.7, the first in a
# closed house that lays to 85 degrees, the second open behind a tall box of splinter plate.
T128 = [(-3.45, .12, 1.5, 1.7, 1.15, 2.3), (-2.5, .1, 2.15, 1.85, 1.65, 2.86), (-.6, .1, 2.3, 1.88, 1.75, 2.95), (1.3, .1, 2.26, 1.8, 1.72, 2.9), (2.45, .1, 2.1, 1.5, 1.75, 2.0), (2.95, .1, 1.95, .2, 1.9, .24)]


def turret128(b, g):
    ty, tz, L = 1.62, .35, 5.35; S = T128; house_(b, S, bead=.014)
    b.lathe([(0, -.12), (2.2, -.12), (2.2, -.02), (2.12, .02), (2.12, .13), (0, .13)], ax='y', seg=48, mat='grey'); b.bolts(32, 2.16, 0, -.02, 0, r=.024)
    face = math.atan2(.5, 1.76); fz = lambda y: 2.95-(y-.24)*math.tan(face); top = lambda z: on_slope(S, z, 1)[1]
    for q in (1, -1):
        wx = lambda z: on_slope(S, z, 0, q)[0]
        for i in range(24):
            z = lerp(-3.2, 2.2, i/23); x, y, a = on_slope(S, z, .07, q); b.push(T(x, y, z) @ RZ(-q*(pi/2-a))); b.lathe([(.024, 0), (.02, .018), (0, .02)], ax='y', seg=5, mat='grey'); b.pop(); b.lathe([(.024, 0), (.02, .018), (0, .02)], wx(z), .24, z, 'x' if q > 0 else '-x', 5, 'grey')
        for z in (-1.6, .6): x0, y0, a = on_slope(S, z, 0, q); x1, y1, a = on_slope(S, z, 1, q); b.beam((x0+q*.003, .14, z), (x0+q*.003, y0, z), .012, .13, 'grey'); b.beam((x0+q*.002, y0+.003, z), (x1+q*.002, y1+.003, z), .012, .13, 'grey')
        # the loaders' door in her side, its rungs, a louvre abaft it, grab rails, the shell chute's lid low down
        b.push(T(wx(-1.0)-q*.01, .28, -1.0) @ RY(q*pi/2)); b.door(0, 0, 0, 'z+', .7, 1.35); b.pop(); b.push(T(wx(-2.1), 1.15, -2.1) @ RY(q*(pi/2+.16))); b.box(.62, .5, .06, 0, 0, .02, .02, 'grey'); [b.cube(.52, .02, .04, 0, -.18+.09*k, .05, 'dark') for k in range(5)]; b.pop()
        for i in range(5): v = .4+.3*i; b.tube([(wx(.2)-q*.03, v, .02), (wx(.2)+q*.11, v, .02), (wx(.2)+q*.11, v, .38), (wx(.2)-q*.03, v, .38)], .013, 4, 'rail')
        b.tube([(wx(.8), 1.4, .8), (wx(.8)+q*.07, 1.4, .85), (wx(2.1)+q*.07, 1.35, 2.05), (wx(2.1), 1.35, 2.1)], .013, 5, 'rail')
        x, y, a = on_slope(S, .9, .55, q); b.push(T(x, y, .9) @ RY(q*pi/2) @ RX(-a)); b.box(.62, .4, .06, 0, 0, .01, .02, 'grey'); b.cube(.46, .18, .03, 0, .02, .05, 'black'); b.cube(.66, .03, .14, 0, .2, .06, 'grey'); b.pop()        # the layer's sight, out of the sloping plate
        M_ = T(q*1.48, 1.2, fz(1.2)) @ RX(-face)
        with b.at(M_): b.box(.42, .36, .06, 0, 0, .02, .02, 'grey'); b.cube(.28, .2, .02, 0, 0, .055, 'glass'); b.cube(.46, .03, .12, 0, .19, .06, 'grey')
        b.push(T(q*1.15, top(-1.6)-.01, -1.6)); b.box(.62, .06, .62, 0, .03, 0, .015, 'grey'); b.box(.52, .045, .52, 0, .075, 0, .012, 'grey'); [b.cyl(.022, .12, q*.29, .09, e, 'z', 8, .004, 'dark') for e in (-.15, .15)]; b.pop()
        for z in (-2.6, 1.2): b.ring(.05, .014, q*(on_slope(S, z, 1)[0]-.12), top(z)+.04, z, 'x', 10, 4, 'dark')
        b.rail([(q*1.6, top(z), z) for z in (-2.4, -.9)], .6, 2, .8)
    b.lathe([(.26, 0), (.26, .05), (.16, .07), (.16, .24), (.22, .28), (.22, .36), (0, .4)], 0, top(-2.1), -2.1, 'y', 18, 'grey'); b.lathe([(.16, 0), (.16, .3), (.12, .34), (0, .35)], 0, top(-1.2), -1.2, 'y', 16, 'grey'); b.cube(.2, .1, .03, 0, top(-1.2)+.25, -1.05, 'glass')
    b.box(1.5, .9, .06, 0, 1.0, -3.46, .02, 'grey'); [b.cube(1.3, .022, .035, 0, .66+.09*k, -3.5, 'dark') for k in range(9)]
    for i in range(11): b.lathe([(.024, 0), (.02, .018), (0, .02)], lerp(-1.7, 1.7, i/10), .3, fz(.3), 'z', 5, 'grey')
    for x in (-.72, .72):
        slot(b, x, .27, [(1.0, fz(1.0)), (2.0, 2.45), (2.9, 1.3), (top(-.05), -.05)], .055, .16, .03, 'black')
        boot(g, x, ty, fz(ty)-.2, 3.05, .17, [(0, .25, .42, .4), (.25, .25, .4, .38), (.55, .22, .3, .3), (.8, .19, .21, .22), (1, .18, .18, .18)], 'dark', 16, (.3, .55, .8))
        barrel(g, x, ty, tz, [(.16, .5), (.16, 2.9), (.172, 2.94), (.172, 3.08), (.145, 3.12), (.13, 4.0), (.112, 4.98)], .064, L, 24)
    slate(b, g); return ty, tz


def flak55(b, g):
    ty, tz, L = 1.72, .05, 3.95
    b.lathe([(0, 0), (1.18, 0), (1.18, .08), (1.06, .12), (1.0, .3), (1.0, .42), (0, .42)], ax='y', seg=36, mat='grey'); b.bolts(24, 1.12, 0, .08, 0, r=.022); o = mirror([(1.0, -1.7), (1.45, -1.2), (1.45, .7), (1.0, .95)]); b.prism(o, .42, .48, 'dark'); b.tube([(x, .45, z) for x, z in o], .025, 5, 'grey', closed=True)
    for q in (-1, 1):
        # her two trunnion cheeks and the box of her power drive outside each
        c = [(-.6, .48), (.55, .48), (.34, 1.2), (.2, ty+.2), (-.14, ty+.2), (-.4, 1.2)]; b.side(c, .08, q*.5, mat='grey'); b.tube([(q*.5, y, z) for z, y in c], .022, 5, 'grey', closed=True); b.cyl(.16, .12, q*.56, ty, tz, 'x', 18, .014, 'grey'); b.cyl(.07, .16, q*.58, ty, tz, 'x', 12, .01, 'dark')
        b.box(.42, .56, .72, q*.86, .76, .05, .04, 'grey'); b.cyl(.15, .1, q*1.1, .82, .1, 'x', 16, .014, 'grey'); b.box(.3, .22, .34, q*.86, 1.14, .1, .03, 'dark')
        # splinter plates: the front, folded round to the side, with a window for the layer
        P_ = [(q*.4, .5), (q*1.5, .5), (q*1.5, 1.9), (q*1.24, 2.25), (q*.4, 2.25)]; w = [(q*a, v) for a, v in ((.86, 1.5), (1.22, 1.5), (1.22, 1.84), (.86, 1.84))]; M_ = T(0, 0, 1.0) @ RX(-.14)
        with b.at(M_):
            b.plate(P_[::q], .02, holes=[w[::q]], c=0, mat='grey'); b.tube([(x, y, .016) for x, y in P_], .02, 5, 'grey', closed=True); b.tube([(x, y, .02) for x, y in w], .016, 5, 'grey', closed=True); b.beam((q*.62, .54, -.03), (q*.62, 2.2, -.03), .05, .04, 'grey')
            for x, y in ((.5, .6), (.5, 1.1), (.5, 1.6), (.5, 2.1), (.95, .6), (1.4, .6), (1.4, 1.1), (1.4, 1.8), (.9, 2.15)): b.lathe([(.024, 0), (.02, .018), (0, .02)], q*x, y, .016, 'z', 6, 'grey')
        s_ = [(-.95, .5), (.92, .5), (.72, 1.86), (-.2, 1.72), (-.95, 1.2)]; b.side(s_, .022, q*1.49, mat='grey'); b.tube([(q*1.49, y, z) for z, y in s_], .02, 5, 'grey', closed=True); b.beam((q*1.46, .5, -.1), (q*1.46, 1.7, -.1), .04, .05, 'grey')
        # the layer's seat, back rest, handwheels, sight over the shield
        b.rod((q*.95, .48, -.72), (q*.95, .82, -.72), .04, 8, 'grey'); b.box(.38, .06, .36, q*.95, .85, -.72, .02, 'canvas'); b.box(.36, .34, .05, q*.95, 1.1, -.94, .02, 'canvas'); b.handwheel(.15, q*.95, 1.16, -.34, ax='z', mat='dark', knob=False); b.rod((q*.95, 1.16, -.34), (q*.9, 1.12, -.05), .02, 5, 'dark')
        b.tube([(q*.6, ty+.1, 0), (q*.98, ty+.12, 0), (q*1.02, ty+.4, .1)], .024, 6, 'grey'); b.box(.2, .18, .34, q*1.02, ty+.44, .1, .025, 'dark'); b.cyl(.04, .04, q*1.02, ty+.46, .28, 'z', 10, .006, 'glass')
        b.box(.34, .4, .5, q*.7, .7, -1.2, .03, 'grey'); [b.cyl(.036, .36, q*(.6+.1*k), .96, -1.2, 'z', 8, .006, 'brass') for k in range(3)]
    b.beam((-.5, .72, .3), (.5, .72, .3), .1, .12, 'grey'); b.beam((-.5, .72, -.4), (.5, .72, -.4), .1, .12, 'grey'); b.tube([(-1.0, .48, -1.66), (-1.0, 1.3, -1.66), (1.0, 1.3, -1.66), (1.0, .48, -1.66)], .02, 5, 'rail')
    g.cyl(.075, .92, 0, ty, tz, 'x', 14, .008, 'grey'); g.box(.86, .12, 1.0, 0, ty-.2, tz+.1, .03, 'grey')
    for x in (-.25, .25):
        g.box(.24, .3, 1.3, x, ty, tz-.3, .035, 'grey'); g.box(.28, .34, .36, x, ty, tz-.95, .03, 'grey'); g.cyl(.05, .04, x, ty, tz-1.15, 'z', 12, .006, 'dark'); g.cyl(.055, 1.3, x, ty+.22, tz+.35, 'z', 14, .01, 'grey'); [g.ring(.06, .01, x, ty+.22, tz+v, 'z', 12, 4, 'dark') for v in (-.1, .8)]
        g.box(.1, .34, .3, x, ty+.3, tz-.62, .015, 'dark'); [g.cyl(.03, .32, x, ty+.5+.075*k, tz-.62, 'z', 8, .006, 'brass') for k in range(4)]; g.tube([(x-.07, ty+.4, tz-.62), (x-.07, ty+.82, tz-.62), (x+.07, ty+.82, tz-.62), (x+.07, ty+.4, tz-.62)], .012, 4, 'dark')          # a clip of rounds in her feed
        g.lathe([(0, .3), (.1, .3), (.1, .7), (.085, .74), (.085, 1.5), (.068, 1.56), (.06, 2.6), (.048, 3.4), (.075, 3.43), (.08, 3.5), (.08, 3.62), (.05, 3.64), (.05, 3.69), (.08, 3.71), (.08, L-.04), (.07, L), (.0275, L), (.0275, L-.3), (0, L-.3)], x, ty, tz, 'z', 16, 'gun'); [g.ring(.09, .01, x, ty, tz+1.0+.12*i, 'z', 14, 4, 'gun') for i in range(4)]
    slate(b, g); return ty, tz




def turret28f(b, g):
    """The 28 cm triple with a 5.5 cm twin in a tub of plate on her roof, which rides round with her."""
    ty, tz = turret28(b, g); Z, r, H = -3.6, 1.95, 3.3; b.lathe([(1.5, -.05), (1.5, .3), (r+.05, .62), (r+.05, .72), (0, .72)], 0, H, Z, 'y', 40, 'grey'); o = [(r*math.cos(t), Z+r*math.sin(t)) for t in [2*pi*i/20 for i in range(20)]]; b.wall(o+[o[0]], H+.7, H+1.7, .03, 'grey'); [b.tube([(x, H+v, z) for x, z in o], .03, 5, 'grey', closed=True) for v in (.74, 1.7)]; [b.beam((x*1.012, H+.72, Z+(z-Z)*1.012), (x*1.012, H+1.68, Z+(z-Z)*1.012), .05, .04, 'grey') for x, z in o[::2]]
    with b.at(T(0, H+.72, Z)): flak55(b, b)
    slate(b, g); return ty, tz


def turret38f(b, g):
    """The 38 cm twin with a 5.5 cm twin in a tub of plate on her roof, which rides round with her."""
    ty, tz = turret38(b, g); Z, r, H = -3.9, 1.95, 3.55; b.lathe([(1.5, -.1), (1.5, .3), (r+.05, .62), (r+.05, .72), (0, .72)], 0, H, Z, 'y', 40, 'grey'); o = [(r*math.cos(t), Z+r*math.sin(t)) for t in [2*pi*i/20 for i in range(20)]]; b.wall(o+[o[0]], H+.7, H+1.7, .03, 'grey'); [b.tube([(x, H+v, z) for x, z in o], .03, 5, 'grey', closed=True) for v in (.74, 1.7)]; [b.beam((x*1.012, H+.72, Z+(z-Z)*1.012), (x*1.012, H+1.68, Z+(z-Z)*1.012), .05, .04, 'grey') for x, z in o[::2]]
    with b.at(T(0, H+.72, Z)): flak55(b, b)
    slate(b, g); return ty, tz


def turret305t(b, g, roof=False):
    """The 30.5 cm triple of the large cruisers: the 28 cm's house drawn up to take the heavier gun, its roof bare or with the
    5.5 cm twin's tub."""
    k = 1.06; M_ = Matrix.Scale(k, 4)
    with b.at(M_), g.at(M_): ty, tz = (turret28f if roof else turret28)(b, g)
    return ty*k, tz*k
def turret305tf(b, g): return turret305t(b, g, True)


def flak30q(b, g):
    """The fourfold 3 cm Flak 103/38: the 2 cm Vierling's carriage and shield made to take the heavier gun."""
    k = 1.16; M_ = Matrix.Scale(k, 4)
    with b.at(M_), g.at(M_): ty, tz = flak20q(b, g)
    return ty*k, tz*k


KINDS = {'t38c34f': (turret38f, 2), 't305t': (turret305t, 3), 't305tf': (turret305tf, 3), 't28c34f': (turret28f, 3), 'aa30q': (flak30q, 4), 'tt5g': (tubes5, 5), 't305': (turret305, 4), 'aa37m': (flak37m, 2), 't20c34': (turret20, 2), 't20c34a': (turret20a, 2), 't38c34': (turret38, 2), 't38c34a': (turret38a, 2), 's15c28': (turret15, 2), 's15c28r': (turret15r, 2), 'dp105': (flak105, 2), 'dp105b': (flak105b, 2), 'aa37d': (flak37, 2), 'aa20': (flak20, 1), 'aa20q': (flak20q, 4), 'tt4g': (tubes533, 4), 'tt3g': (tubes3, 3), 't28c34': (turret28, 3), 't28c34a': (turret28a, 3), 't28c28': (turret28p, 3), 'tt4h': (tubes4h, 4), 's15m': (flak15, 1), 'aa20z': (flak20z, 2), 'm37s': (flak37s, 1),
         't42c34': (turret42, 3), 't42c34a': (turret42a, 3), 'dp128': (turret128, 2), 'aa55': (flak55, 2), 't508': (turret508, 2), 't508a': (turret508a, 2)}


# ---- directors ------------------------------------------------------------------------------------------------------
def mattress(p, x, y, z, w, h, yaw=0.0):
    """FuMO 23's aerial: a frame of bar with its rows of dipoles before a wire screen."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for a in (-1, 1): p.beam((a*w/2, -h/2, 0), (a*w/2, h/2, 0), .07, .07, 'grey'); p.beam((-w/2-.03, a*h/2, 0), (w/2+.03, a*h/2, 0), .07, .07, 'grey')
        n = max(4, round(w/.42)); m = max(3, round(h/.36))
        for i in range(1, n): p.rod((lerp(-w/2, w/2, i/n), -h/2, 0), (lerp(-w/2, w/2, i/n), h/2, 0), .014, 4, 'rail')
        for j in range(1, m): p.rod((-w/2, lerp(-h/2, h/2, j/m), 0), (w/2, lerp(-h/2, h/2, j/m), 0), .014, 4, 'rail')
        for v in (-h*.25, h*.25):
            p.beam((-w/2, v, .055), (w/2, v, .055), .035, .06, 'grey')
            for i in range(n*2): X = lerp(-w/2+.1, w/2-.1, i/(n*2-1)); p.rod((X, v-.17, .085), (X, v+.17, .085), .015, 4, 'dark')
        for a in (-1, 1): p.rod((a*w*.3, -h*.3, -.02), (a*w*.2, -h*.35, -.5), .035, 6, 'grey'); p.rod((a*w*.3, h*.3, -.02), (a*w*.2, h*.1, -.5), .035, 6, 'grey')


def cupola(p, x, y, z, half=5.25, radar=True, fd=1):
    """The armoured hood of a 10.5 m rangefinder (`half` of its base): a flat sided house of eight plates on its roller
    path, the arms out to either side, and on its face the mattress of her FuMO 23."""
    O_ = [(1.05, -1.95), (1.75, -1.25), (1.75, .95), (1.05, 1.6)]; m = lambda k, d=0.0: [(a*k, c*k+d) for a, c in mirror(O_)]
    with p.at(T(x, y, z) @ RY(0 if fd > 0 else pi)):
        p.lathe([(1.62, -.05), (1.62, .12), (1.45, .2), (1.45, .42), (0, .42)], ax='y', seg=48, mat='smooth'); p.bolts(28, 1.54, 0, .12, 0, r=.028)
        o = m(1); ring = lambda k, v, d=0.0: [(a, v, c) for a, c in m(k, d)]
        p.loft([ring(.86, .3), ring(1, .5), ring(1, 2.3), ring(.9, 2.52), ring(.55, 2.6)], 'smooth'); [p.tube(ring(1.004, v), .022, 4, 'grey', closed=True) for v in (.5, 1.42, 2.3)]
        e = o+o[:1]
        for a, b in zip(e, e[1:]):                                                                           # a strap at each corner, rivets down it
            W = math.atan2(b[1]-a[1], -(b[0]-a[0])); W = W if (a[0]+b[0])*math.sin(W)+(a[1]+b[1])*math.cos(W) > 0 else W+pi; l = math.dist(a, b)
            for t in (.09/l, 1-.09/l):
                X, Z = lerp(a[0], b[0], t), lerp(a[1], b[1], t)
                with p.at(T(X, 0, Z) @ RY(W)): p.cube(.15, 1.74, .03, 0, 1.4, .006, 'grey'); [p.lathe([(.024, .014), (.02, .032), (0, .036)], 0, .66+.21*k, 0, 'z', 6, 'grey') for k in range(8)]
        for q in (-1, 1):
            # the arm: a round boss on the flank, a square trunk, the end glass in its box
            p.lathe([(.72, 0), (.72, .1), (.58, .2), (.55, .42), (0, .42)], q*1.72, 1.38, -.15, 'x' if q > 0 else '-x', 28, 'smooth'); p.bolts(16, .64, 0, 0, 0, r=.02) if False else None
            p.loft([[(q*X, 1.38+h*b, -.15+w*a) for a, b in ((-1, -.6), (-.6, -1), (.6, -1), (1, -.6), (1, .6), (.6, 1), (-.6, 1), (-1, .6))] for X, w, h in ((2.0, .4, .4), (half-1.35, .32, .32), (half-1.3, .43, .42), (half-.05, .43, .42), (half, .36, .35))], 'smooth')
            p.box(.62, .4, .07, q*(half-.62), 1.38, .3, .02, 'grey'); p.cube(.48, .27, .02, q*(half-.62), 1.38, .345, 'glass'); p.cube(.74, .05, .26, q*(half-.62), 1.64, .4, 'grey')
            for X in (2.55, 3.2): p.box(.07, .76, .76, q*X, 1.38, -.15, .02, 'grey')
            p.tube([(q*1.7, 2.35, -.5), (q*2.3, 1.95, -.5), (q*(half-.3), 1.9, -.4)], .014, 4, 'rail'); [p.rod((q*X, 1.68, -.35), (q*X, 1.92, -.45), .012, 4, 'rail') for X in (2.6, 3.4, half-.4)]
            # rungs up the flank, a sight's hood on each shoulder, a hatch in the roof
            for k in range(6): p.tube([(q*1.74, .6+.3*k, -1.02), (q*1.87, .6+.3*k, -1.02), (q*1.87, .6+.3*k, -.66), (q*1.74, .6+.3*k, -.66)], .014, 4, 'rail')
            p.push(T(q*1.42, 1.95, 1.27) @ RY(q*.82)); p.box(.42, .32, .24, 0, 0, .06, .04, 'grey'); p.cube(.3, .18, .02, 0, 0, .185, 'glass'); p.cube(.5, .04, .32, 0, .2, .1, 'grey'); p.pop()
            p.push(T(q*.62, 2.58, -.7)); p.box(.62, .09, .62, 0, .03, 0, .02, 'grey'); [p.cube(.05, .06, .13, e_, .1, 0, 'dark') for e_ in (-.22, .22)]; p.pop()
            p.tube([(q*1.35, 2.52, -1.3), (q*1.35, 2.86, -1.3), (q*1.35, 2.86, .5), (q*1.35, 2.52, .6)], .016, 5, 'rail')
        p.push(T(0, .62, -1.95) @ RY(pi)); p.door(0, 0, .0, 'z+', .6, 1.25); p.pop(); p.box(.5, .34, .5, 0, 2.72, .5, .04, 'grey'); p.cube(.36, .2, .02, 0, 2.74, .76, 'glass')
        p.lathe([(.2, 0), (.2, .22), (.3, .26), (.3, .36), (0, .42)], 0, 2.58, -1.1, 'y', 16, 'smooth')
        if radar:
            mattress(p, 0, 1.75, 2.12, 4.0, 2.05); [p.beam((q*1.3, v, 1.35), (q*1.3, v, 2.1), .08, .1, 'grey') for q in (-1, 1) for v in (1.1, 2.2)]


def sphere(p, x, y, z, r=1.75, yaw=0.0, base=1.2, tall=1.6):
    """A flak director in its gimballed ball (SL-8): the drum it turns on, its girdle, the rangefinder's ends, the slot its sights look through."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(base+.18, 0), (base+.18, .1), (base+.1, .16), (base+.1, max(.3, tall-.7)), (base+.22, max(.4, tall-.5)), (base+.22, max(.5, tall-.4)), (0, max(.5, tall-.4))], ax='y', seg=36, mat='smooth'); c = tall+r*.62-.4
        p.lathe([(0, -r)]+[(r*math.cos(a), r*math.sin(a)) for a in [lerp(-pi/2, pi/2, i/18) for i in range(1, 18)]]+[(0, r)], 0, c, 0, 'y', 44, 'smooth'); p.lathe([(r+.0, -.16), (r+.07, -.12), (r+.07, .12), (r, .16)], 0, c, 0, 'y', 44, 'smooth')
        for q in (-1, 1): p.lathe([(.3, 0), (.3, .4), (.22, .46), (.22, .62), (0, .62)], q*(r-.15), c+.35, .1, 'x' if q > 0 else '-x', 18, 'smooth'); p.cube(.12, .14, .03, q*(r+.38), c+.35, .33, 'glass')
        for a in (0,): p.tube([(q_*.42, c+r*math.sin(t)*1.004, math.sqrt(max(0, r*r-.1764))*math.cos(t)*1.01) for q_ in (1,) for t in [lerp(.05, 1.15, i/8) for i in range(9)]]+[(-.42, c+r*math.sin(t)*1.004, math.sqrt(max(0, r*r-.1764))*math.cos(t)*1.01) for t in [lerp(1.15, .05, i/8) for i in range(9)]], .035, 6, 'grey', closed=True)
        V = [(e, c+math.sqrt(r*r*1.012-e*e)*math.sin(t), math.sqrt(r*r*1.012-e*e)*math.cos(t)) for t in [lerp(.07, 1.13, i/10) for i in range(11)] for e in (.4, .2, 0, -.2, -.4)]; p.add(V, [(5*i+j, 5*i+j+5, 5*i+j+6, 5*i+j+1) for i in range(10) for j in range(4)], 'black')
        for a in (.8, -.8, 2.4, -2.4): p.tube([(r*1.004*math.cos(t)*math.sin(a), c+r*1.004*math.sin(t), r*1.004*math.cos(t)*math.cos(a)) for t in [lerp(.12, 1.45, i/8) for i in range(9)]], .012, 4, 'grey')
        p.push(T(0, .3, -base) @ RY(pi)); p.plate(rrect(-.28, 0, .28, .8 if tall > 1.3 else .5, .08, 3), .05, m=T(0, 0, .01), c=.01, mat='grey'); p.pop()


def flakstand(p, x, y, z, yaw=0.0, r=1.75):
    """The open flak director her after stations had to make do with: a 4 m rangefinder on its cradle in a round screen."""
    shield(p, ring_of(x, z, r, n=36), y, y+1.2, closed=True, every=1.25)
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.72, 0), (.72, .08), (.52, .14), (.42, .5), (.5, .62), (0, .62)], ax='y', seg=28, mat='grey'); p.prism([(1.05*math.cos(t), 1.05*math.sin(t)) for t in [2*pi*i/24 for i in range(24)]], .3, .34, 'dark')
        for q in (-1, 1): p.side([(-.3, .6), (.3, .6), (.14, 1.5), (-.14, 1.5)], .07, q*.42, mat='grey'); p.lathe([(.19, 0), (.19, 1.0), (.17, 1.02), (.17, 1.62), (.22, 1.66), (.22, 1.95), (0, 1.97)], q*.05, 1.52, 0, 'x' if q > 0 else '-x', 20, 'grey'); p.cube(.14, .13, .03, q*1.82, 1.52, .22, 'glass'); p.box(.36, .06, .34, q*.55, .72, -.72, .02, 'canvas'); p.box(.34, .3, .05, q*.55, .9, -.9, .02, 'canvas'); p.handwheel(.15, q*.45, 1.05, -.36, ax='z', mat='dark', knob=False)
        p.box(.7, .5, .6, 0, 1.05, .1, .04, 'grey'); p.box(.5, .2, .24, 0, 1.78, .06, .03, 'dark'); p.cyl(.05, .5, .2, 1.62, .3, 'z', 10, .008, 'dark')


def target_post(p, x, y, z, yaw=0.0):
    """A night aiming post: big glasses on a pillar with its bearing ring."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.3, 0), (.3, .05), (.16, .1), (.12, .85), (.2, .92), (.2, 1.02), (0, 1.03)], ax='y', seg=18, mat='grey'); p.beam((0, 1.0, 0), (0, 1.28, 0), .1, .12, 'grey'); [p.cyl(.065, .46, q*.09, 1.36, .04, 'z', 12, .01, 'dark') for q in (-1, 1)]; [p.lathe([(.06, 0), (0, .004)], q*.09, 1.36, .271, 'z', 12, 'glass') for q in (-1, 1)]; [p.tube([(q*.1, 1.08, -.05), (q*.28, 1.05, -.14), (q*.3, 1.05, -.3)], .016, 5, 'dark') for q in (-1, 1)]


# ---- the crane, the catapult, the boats --------------------------------------------------------------------------------
def crane(p, x, y, z, reach, rise, sg):
    """Her boat and aircraft crane, its jib laid forward: a post in its pedestal, two plated legs with
    lightening holes meeting at the head, the hoists' sheaves and falls. `reach`, `rise`: the head from its heel."""
    with p.at(T(x, y, z)):
        p.lathe([(1.05, 0), (1.05, .12), (.86, .2), (.8, 1.05), (.92, 1.12), (.92, 1.3), (0, 1.3)], ax='y', seg=36, mat='grey'); p.bolts(20, .98, 0, .12, 0, r=.028); p.box(1.44, 1.0, 1.7, 0, 1.8, -.35, .06, 'grey'); p.box(1.0, .7, .9, 0, 1.7, -1.5, .05, 'grey')
        for q in (-1, 1): p.side([(-.9, 1.3), (.75, 1.3), (.62, 2.1), (.15, 2.55), (-.5, 2.3)], .1, q*.808, mat='grey'); p.cyl(.2, .14, q*.9, 2.1, .3, 'x', 18, .015, 'dark')
        p.cyl(.36, 1.0, 0, 2.2, -.9, 'x', 20, .02, 'dark'); [p.cyl(.44, .05, q*.5, 2.2, -.9, 'x', 20, .01, 'grey') for q in (-1, 0, 1)]
        A, B = Vector((0, 2.1, .3)), Vector((0, 2.1+rise, .3+reach)); u = (B-A).normalized(); n = Vector((0, u.z, -u.y)); l = (B-A).length; at = lambda t, v: A+u*(l*t)+n*v
        W = lambda t: lerp(1.4, .3, min(1, t/.93)); C_ = lambda q, t, v=0.0: (q*W(t), *tuple(at(t, v))[1:])
        p.beam((-1.6, 2.1, .3), (1.6, 2.1, .3), .3, .34, 'grey')
        for q in (-1, 1):
            dp = lambda t: .2+.13*math.sin(pi*min(1, t*1.05))
            for f in (.13, -.13):
                N = 14; V = [(q*W(i/N)+f, *tuple(at(i/N, e*dp(i/N)))[1:]) for i in range(N+1) for e in (-1, 1)]; p.add(V, [((2*i, 2*i+2, 2*i+3, 2*i+1) if f < 0 else (2*i, 2*i+1, 2*i+3, 2*i+2)) for i in range(N)], 'grey')
            for e in (-1, 1): p.tube([C_(q, i/14, e*dp(i/14)) for i in range(15)], 1, mat='grey', sq=(.34, .045))
            for i in range(10):
                t = .07+.088*i
                for f in (-1, 1):
                    c = C_(q, t); p.push(T(c[0]+f*.132, c[1], c[2]) @ RY(f*pi/2)); p.cube(.05, 2*dp(t)-.04, .02, 0, 0, 0, 'grey'); p.pop()
        for t in (.16, .38, .6, .8): p.beam(C_(-1, t), C_(1, t), .2, .26, 'grey')
        for t, u_ in ((.16, .38), (.38, .6), (.6, .8)): p.beam(C_(-1, t), C_(1, u_), .1, .12, 'grey')
        h = at(1.0, .05); p.box(.62, .7, .8, 0, h.y, h.z, .06, 'grey'); [p.lathe([(.36, -.035), (.36, .035), (.3, .03), (.3, -.03), (.36, -.035)], q*.16, h.y+.18, h.z+.38, 'x', 20, 'dark') for q in (-1, 1)]
        for q in (-1, 1): p.rod((q*.16, h.y+.18, h.z+.72), (q*.05, h.y-1.7, h.z+.72), .014, 4, 'rail'); p.rod((q*.18, 2.52, -.8), (q*.16, h.y+.52, h.z+.3), .016, 4, 'rail'); p.rod((q*.32, 2.52, -.95), (q*.22, h.y+.3, h.z-.1), .016, 4, 'rail')
        p.box(.24, .4, .2, 0, h.y-1.9, h.z+.72, .04, 'dark'); p.tube([(0, h.y-2.1, h.z+.72), (.09, h.y-2.24, h.z+.72), (0, h.y-2.36, h.z+.72), (-.1, h.y-2.26, h.z+.72)], .03, 6, 'dark')


def seabee(p, x, y, z, L=11.0, B=2.9, H=1.55, yaw=0.0):
    """An 11 m service boat on her chocks: a raked stem, a long cabin with its scuttles, the wheelhouse forward of a covered well."""
    n, m = 22, 8
    def at(t, u):
        k = max(0, t); a = B/2*(1-.985*k**2.5)*(1-.16*max(0, -t)**2); sh = H*(1+.28*k*k+.06*max(0, -t)); f = lerp(.6, 1.2, k); return max(.02, a*math.sin(pi/2*min(1, 1.12*u))**f if u else .03), lerp(.42*k**5+.15*max(0, -t)**3, sh, u**1.3), t*L/2-.09*L*(1-u)*k**4
    T_ = [-1+2*i/n for i in range(n+1)]; w = m+1
    with p.at(T(x, y, z) @ RY(yaw)):
        R = [[at(t, j/m) for j in range(w)] for t in T_]
        for sg in (1, -1): p.add([(sg*a, b, c) for r in R for a, b, c in r], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if sg > 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(m)], 'grey')
        s = R[0]; p.add([q for q in s]+[(-a, b, c) for a, b, c in s], [(j+1, j, w+j, w+j+1) for j in range(m)], 'grey')
        p.add([(sg*r[-1][0], r[-1][1]-.03, r[-1][2]) for r in R for sg in (1, -1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'wood')
        for sg in (1, -1): p.tube([(sg*r[-1][0], r[-1][1], r[-1][2]) for r in R], .06, 6, 'wood'); p.tube([(sg*(at(t, .8)[0]+.004), *at(t, .8)[1:]) for t in T_], .02, 4, 'grey'); [p.port(sg*(at(t, .74)[0]-.01), at(t, .74)[1], at(t, .74)[2], sg*pi/2, .11) for t in (-.5, -.2, .1, .38)]
        p.tube([(-R[0][-1][0], R[0][-1][1], R[0][-1][2]), (R[0][-1][0], R[0][-1][1], R[0][-1][2])], .06, 6, 'wood'); p.tube([(0, *at(1, u)[1:]) for u in (0, .25, .5, .75, 1)], .055, 6, 'wood')
        c = [(at(t, 1)[0]*.76, at(t, 1)[2]) for t in (-.14, 0, .2, .4, .52)]; p.prism(mirror(c), H*.9, H+.5, 'grey', top=False); p.prism(mirror([(a+.04, b) for a, b in c]), H+.5, H+.56, 'canvas')
        o = [(at(-.06, 1)[0]*.68, -.06*L/2), (at(.14, 1)[0]*.68, .14*L/2)]; p.prism(mirror(o), H+.53, H+1.25, 'grey', top=False); p.prism(mirror([(a+.05, b+(.06 if i else -.06)) for i, (a, b) in enumerate(o)]), H+1.25, H+1.31, 'grey')
        for e in (-.55, 0, .55): p.cube(.42, .36, .02, e*o[1][0]*1.15, H+.95, o[1][1]+.012, 'glass')
        for sg in (1, -1): [p.cube(.02, .36, .4, sg*(o[0][0]+.012-.0), H+.95, lerp(o[0][1], o[1][1], e), 'glass') for e in (.28, .72)]; p.tube([(sg*at(t, 1)[0]*.8, at(t, 1)[1]+.19, at(t, 1)[2]) for t in (-.2, -.45, -.7, -.86)], .02, 5, 'rail')
        k = 7; C = []
        for t in (-.92, -.7, -.45, -.18): a, b, q = at(t, 1); C += [((a*.86)*math.sin(s_), b+.02+.42*math.cos(s_), q) for s_ in [lerp(-pi/2, pi/2, j/k) for j in range(k+1)]]
        p.add(C, [(i*(k+1)+j, (i+1)*(k+1)+j, (i+1)*(k+1)+j+1, i*(k+1)+j+1) for i in range(3) for j in range(k)]+[tuple(range(k+1)), tuple(range(3*(k+1), 4*(k+1)))[::-1]], 'canvas')
        p.cyl(.05, 1.6, 0, H+2.0, .02*L, 'y', 8, .006, 'grey'); p.beam((0, .25, -L/2-.08), (0, H*.9, -L/2-.1), .06, .4, 'wood')


def cradle(p, x, y, z, L, h=.55):
    """The chocks a boat stands on, athwart her at two places, and her gripes."""
    for e in (-.27, .27): p.side([(z+e*L-.12, y), (z+e*L+.12, y), (z+e*L+.09, y+h), (z+e*L-.09, y+h)], 2.2, x, mat='grey'); [p.side([(z+e*L-.1, y+h*.6), (z+e*L+.1, y+h*.6), (z+e*L+.07, y+h+.55), (z+e*L-.07, y+h+.55)], .12, x+q*1.0, mat='wood') for q in (-1, 1)]


def cat_track(p, y, z, half, gap=.95, sill=None):
    """The catapult built across her: twin plated girders from side to side, their rails, ties, brackets and the wires' sheaves."""
    for e in (-1, 1):
        Z = z+e*gap; p.beam((-half, y+.42, Z), (half, y+.42, Z), .16, .1, 'grey'); p.beam((-half, y+.02, Z), (half, y+.02, Z), .3, .06, 'grey'); p.beam((-half+.3, y+.22, Z), (half-.3, y+.22, Z), .05, .4, 'grey'); p.beam((-half, y+.52, Z), (half, y+.52, Z), .09, .09, 'dark')
        n = round(half*2/1.15)
        for i in range(n+1): X = lerp(-half+.2, half-.2, i/n); p.side([(Z-.13, y+.04), (Z+.13, y+.04), (Z+.05, y+.38), (Z-.05, y+.38)], .035, X, mat='grey')
    n = round(half*2/1.75)
    for i in range(n+1): X = lerp(-half+.25, half-.25, i/n); p.beam((X, y+.14, z-gap), (X, y+.14, z+gap), .1, .16, 'grey')
    for i in range(n): X0, X1 = lerp(-half+.25, half-.25, i/n), lerp(-half+.25, half-.25, (i+1)/n); p.beam((X0, y+.1, z-gap if i % 2 else z+gap), (X1, y+.1, z+gap if i % 2 else z-gap), .06, .05, 'grey')
    for q in (-1, 1):
        p.lathe([(.42, -.06), (.42, .06), (.35, .04), (.35, -.04), (.42, -.06)], q*(half-.5), y+.26, z, 'y', 22, 'dark'); p.box(.34, .5, 2*gap+.5, q*(half+.02), y+.24, z, .05, 'grey')
        for e in (-.35, .35): p.box(.5, .3, .3, q*(half-1.6), y+.2, z+e, .03, 'dark')
    for e in (-.22, .22): p.rod((-half+.5, y+.3, z+e), (half-.5, y+.3, z+e), .018, 5, 'dark')


def cat_car(p, x, y, z, yaw):
    """The launching car: its wheels on the rails, the frame the floats sit in."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for q in (-1, 1):
            p.beam((q*.95, .2, -1.3), (q*.95, .2, 1.3), .16, .22, 'grey'); [p.cyl(.17, .12, q*.95, .12, e, 'x', 16, .01, 'dark') for e in (-1.0, 0, 1.0)]
            p.beam((q*.95, .3, -.9), (q*.85, 1.15, -.55), .1, .12, 'grey'); p.beam((q*.95, .3, .9), (q*.85, 1.15, .55), .1, .12, 'grey'); p.beam((q*.85, 1.15, -.9), (q*.85, 1.15, .95), .16, .12, 'grey')
        for e in (-.9, .9): p.beam((-.95, .24, e), (.95, .24, e), .12, .16, 'grey')
        p.beam((-.85, 1.12, -.55), (.85, 1.12, -.55), .1, .1, 'grey'); p.beam((-.85, 1.12, .55), (.85, 1.12, .55), .1, .1, 'grey')


# ---- on her walls --------------------------------------------------------------------------------------------------------------
def grille(p, x, y, z, yaw, w=.9, h=.7, lid=True):
    """A louvred air intake with its bolted frame, and its armoured lid hung open under it."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.cube(w, h, .03, 0, 0, .005, 'black'); n = max(4, round(h/.11))
        for i in range(n): p.cube(w, .02, .07, 0, lerp(-h/2, h/2, (i+.5)/n), .03, 'dark', RX(.6))
        for q in (-1, 1): p.cube(.07, h+.14, .08, q*(w/2+.035), 0, .02, 'grey'); p.cube(w+.14, .07, .08, 0, q*(h/2+.035), .02, 'grey'); [p.cube(.05, .08, .05, q*(w/2+.09), e*h*.32, .05, 'dark') for e in (-1, 1)]
        if lid: p.plate(rrect(-w/2-.03, -h*.95-.16-h/2, w/2+.03, -.14-h/2, .06, 3), .05, m=T(0, 0, .05), c=.012, mat='grey'); p.beam((-w*.4, -h-.1, .09), (w*.4, -h-.1, .09), .03, .03, 'grey'); p.beam((0, -h*.95-.1-h/2, .09), (0, -.2-h/2, .09), .03, .03, 'grey')


def scuttle_lid(p, x, y, z, yaw, r=.16):
    """A scuttle with its brow and the deadlight hung down below it."""
    p.port(x, y, z, yaw, r)
    with p.at(T(x, y, z) @ RY(yaw)): p.tube([((r+.09)*math.sin(a), (r+.09)*math.cos(a), .05) for a in [lerp(-1.15, 1.15, i/6) for i in range(7)]], .016, 4, 'grey'); p.lathe([(r+.03, 0), (r+.03, .045), (r-.02, .05), (r-.045, .03), (.05, .03), (.04, .06), (0, .06)], 0, -2.3*r-.06, 0, 'z', 14, 'grey'); [p.cube(.045, .07, .05, (r+.06)*math.cos(a), (r+.06)*math.sin(a), .03, 'dark', RZ(a-pi/2)) for a in (.5, 2.64, -1.57)]; [p.cube(.05, .12, .04, e, -1.15*r-.03, .03, 'grey') for e in (-.06, .06)]


def trunk(p, R, y0, y1, a, w=.95, d=.55):
    """An air trunk standing against a barbette of radius R, its foot splayed, its grille and lid at its head."""
    with p.at(RY(a) @ T(0, 0, R)):
        lv = [(y0, 1.5, .95), (y0+.18, 1.5, .95), (y0+.75, 1.22, .72), (y0+1.35, 1.0, .5), (y0+1.9, .92, .42), (y1, .92, .42)]; p.loft([[(-w/2*k, v, -.3), (w/2*k, v, -.3), (w/2*k, v, d*e), (-w/2*k, v, d*e)] for v, k, e in lv], 'grey'); p.beam((-w*.78, y0+.04, d*.96), (w*.78, y0+.04, d*.96), .06, .08, 'grey')
        grille(p, 0, y1-.42, d*.42, 0, w*.74, .5); p.tube([(-.18, y0+2.0, d*.42), (-.18, y0+2.0, d*.42+.14), (.18, y0+2.0, d*.42+.14), (.18, y0+2.0, d*.42)], .014, 4, 'rail')


def cable_drum(p, x, y, z, yaw=0.0, r=.95, w=1.3):
    """A hawser's great drum on its trestles, under canvas."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(0, -w/2), (r*.93, -w/2), (r, -w/2+.07), (r*.985, 0), (r, w/2-.07), (r*.93, w/2), (0, w/2)], 0, r+.12, 0, 'x', 26, 'canvas')
        for q in (-1, 1): [p.beam((q*(w/2+.08), 0, e*.62), (q*(w/2+.08), r+.2, 0), .08, .06, 'grey') for e in (-1, 1)]; p.cyl(.09, .12, q*(w/2+.08), r+.12, 0, 'x', 12, .01, 'dark')


def paravane_(p, x, y, z, yaw=0.0, L=3.2):
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(0, -L/2), (.09, -L/2+.12), (.17, -L*.2), (.21, L*.12), (.17, L*.36), (.08, L*.47), (0, L/2)], ax='z', seg=16, mat='grey'); p.box(1.5, .05, .42, 0, .02, .35, .015, 'grey'); p.box(.04, .55, .3, 0, 0, -L*.43, .012, 'grey'); p.box(.5, .04, .24, 0, 0, -L*.43, .012, 'grey')
        for e in (-.7, .7): p.beam((0, -.5, e), (0, -.12, e), .1, .08, 'grey')


# ---- small gear: what a bridge and its walls are crowded with ----------------------------------------------------------------------
def lamp_(p, x, y, z, yaw):
    """A bulkhead lamp in its wire guard."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.1, 0), (.1, .04), (.075, .06)], ax='z', seg=10, mat='grey'); p.lathe([(.065, .05), (.06, .13), (.03, .17), (0, .175)], ax='z', seg=8, mat='glass'); [p.tube([(.08*math.cos(a), .08*math.sin(a), .05), (.075*math.cos(a), .075*math.sin(a), .14), (0, 0, .195)], .008, 3, 'dark') for a in (.78, 2.36, 3.93, 5.5)]


def jbox(p, x, y, z, yaw, w=.24, h=.32, up=.6, n=2):
    """A cable box: its lid, its bolts, its glands and the cables that run up from it."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.box(w, h, .13, 0, 0, .07, .015, 'grey'); p.box(w*.76, h*.78, .03, 0, 0, .145, .008, 'dark'); [p.cube(.022, .022, .02, a*w*.43, b*h*.43, .14, 'dark') for a in (-1, 1) for b in (-1, 1)]
        for i in range(n): a = (i-(n-1)/2)*w*.42; p.cyl(.026, .06, a, h/2+.03, .06, 'y', 6, .004, 'dark'); p.tube([(a, h/2+.04, .06), (a, h/2+up, .05)], .014, 4, 'grey')


def valve(p, x, y, z, yaw, r=.13, up=.5, down=.8):
    """A fire main's riser with its valve and wheel."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.tube([(0, -down, .1), (0, up, .1)], .04, 7, 'grey'); p.lathe([(.075, -.1), (.075, -.08), (.05, -.06), (.05, .06), (.075, .08), (.075, .1)], 0, 0, .1, 'y', 10, 'grey'); p.rod((0, 0, .1), (0, 0, .27), .018, 5, 'dark'); p.handwheel(r, 0, 0, .27, ax='z', mat='dark', knob=False); [p.cube(.16, .04, .1, 0, v, .05, 'grey') for v in (-down*.8, up*.8)]


def extinguisher(p, x, y, z, yaw):
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(0, 0), (.075, 0), (.08, .03), (.08, .4), (.03, .5), (.02, .55), (0, .55)], 0, 0, .12, 'y', 9, 'dark'); p.cube(.2, .03, .06, 0, .12, .04, 'grey'); p.cube(.2, .03, .06, 0, .36, .04, 'grey'); p.tube([(.02, .5, .13), (.09, .42, .19), (.08, .15, .2)], .01, 4, 'black')


def hosecoil(p, x, y, z, yaw):
    """A hose coiled on its bracket."""
    with p.at(T(x, y, z) @ RY(yaw)): p.cube(.1, .14, .12, 0, .2, .06, 'dark'); [p.lathe([(.23+.035*math.cos(2*pi*k/6)-.012*j, .06+.055*j+.035*math.sin(2*pi*k/6)) for k in range(7)], ax='z', seg=16, mat='canvas') for j in range(3)]; p.tube([(.02, -.22, .1), (.1, -.42, .1), (.1, -.62, .08)], .03, 5, 'canvas'); p.cyl(.03, .16, .1, -.7, .08, 'y', 7, .005, 'brass')


def phone(p, x, y, z, yaw):
    """A telephone in its watertight case, the lid's catch, its cable."""
    with p.at(T(x, y, z) @ RY(yaw)): p.box(.3, .42, .2, 0, 0, .11, .03, 'grey'); p.box(.24, .34, .03, 0, 0, .225, .012, 'grey'); p.cube(.05, .05, .03, .1, 0, .25, 'dark'); p.tube([(0, .2, .1), (0, .7, .06)], .014, 4, 'grey'); p.cube(.34, .03, .24, 0, .225, .11, 'grey')


def voicepipes(p, x, y, z, yaw=0.0, n=3, h=1.15):
    """A cluster of voice pipes out of the deck, their mouths turned to the watch."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for i in range(n):
            a = (i-(n-1)/2)*.17; t = h+.07*(i % 2); p.tube([(a, 0, 0), (a, t-.12, 0), (a, t-.02, .04), (a, t, .12)], .03, 7, 'grey'); p.lathe([(.032, 0), (.04, .02), (.075, .09), (.082, .1), (.05, .07), (0, .06)], a, t, .11, 'z', 9, 'brass')
        p.cube(.17*n+.05, .04, .05, 0, h*.55, 0, 'grey')


def stand_box(p, x, y, z, yaw=0.0, kind=0):
    """A bridge instrument on its pillar: an engine telegraph (0), a dial's stand (1), a rudder indicator's box (2)."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.19, 0), (.19, .04), (.09, .1), (.075, .86), (.11, .92)], ax='y', seg=12, mat='grey')
        if kind == 0: p.lathe([(0, -.1), (.2, -.1), (.21, -.08), (.21, .08), (.2, .1), (0, .1)], 0, 1.08, 0, 'x', 18, 'brass'); [p.lathe([(.17, 0), (0, .004)], q*.101, 1.08, 0, 'x' if q > 0 else '-x', 14, 'white') for q in (-1, 1)]; [p.rod((q*.13, 1.08, 0), (q*.13, 1.4, .1), .016, 5, 'dark') for q in (-1, 1)]
        elif kind == 1: p.box(.38, .3, .16, 0, 1.08, 0, .03, 'grey', RX(-.5)); p.push(T(0, 1.08, 0) @ RX(-.5)); p.lathe([(.12, .07), (.12, .085), (.1, .1), (0, .1)], ax='z', seg=16, mat='glass'); p.pop()
        else: p.box(.46, .34, .24, 0, 1.1, 0, .04, 'grey'); p.cube(.34, .16, .02, 0, 1.12, .125, 'glass'); p.box(.5, .04, .32, 0, 1.28, .03, .01, 'grey')


def duckboard(p, x, y, z, w, l, yaw=0.0):
    """A wooden grating laid on a steel deck."""
    with p.at(T(x, y, z) @ RY(yaw)):
        n = max(3, round(w/.13)); [p.cube(.07, .035, l, lerp(-w/2+.035, w/2-.035, i/(n-1)), .055, 0, 'wood') for i in range(n)]; [p.cube(w, .035, .07, 0, .02, e, 'wood') for e in (-l*.42, 0, l*.42)]


def speaker(p, x, y, z, yaw=0.0):
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(.05, 0), (.06, .12), (.1, .2), (.17, .34), (.185, .36), (.15, .32), (0, .16)], ax='z', seg=14, mat='grey'); p.rod((0, 0, .1), (0, -.22, 0), .018, 5, 'dark')


def windscreen(p, pts, y, d=.17, h=.26, every=.95):
    """The deflector round a bridge's shield: a strake of plate stood off its lip on small knees, throwing the wind up over the watch."""
    lo, hi = outset(pts, d*.55), outset(pts, d); n = len(pts); V = [(x, y-h*.55, z) for x, z in lo]+[(x, y+h*.45, z) for x, z in hi]; F_ = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; p.add(V, F_, 'grey'); p.add([(x-(x-a)*.04, v, z) for (x, v, z), (a, b) in zip(V, list(pts)*2)], [q[::-1] for q in F_], 'grey')
    p.tube([(x, y+h*.45, z) for x, z in hi], .022, 5, 'grey'); p.tube([(x, y-h*.55, z) for x, z in lo], .018, 4, 'grey'); c = every*.5
    for i in range(n-1):
        (ax, az), (bx, bz) = pts[i], pts[i+1]; l = math.dist(pts[i], pts[i+1]); t = c
        while t < l: k = t/l; a, b = (lerp(ax, bx, k), lerp(az, bz, k)), (lerp(hi[i][0], hi[i+1][0], k), lerp(hi[i][1], hi[i+1][1], k)); p.beam((a[0], y-.1, a[1]), (b[0], y+.02, b[1]), .03, .16, 'grey'); t += every
        c = t-l


def joists(p, o, y, inner, zs, d=.3, struts=(), sides=(1, -1), foot=1.5):
    """What carries a platform out from a tower: beams under it, tapered and pierced, and the tubes that prop them.
    inner(z): how far out the tower's side is; o: the platform's port outline, aft to forward."""
    def edge(z): return max([lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(o, o[1:]) if min(a[1], b[1]) <= z <= max(a[1], b[1]) and abs(a[1]-b[1]) > 1e-6] or [0])
    for z in zs:
        a, b = inner(z)-.08, edge(z)-.05
        if b-a < .35: continue
        for s in sides:
            hs = [[(s*(x+.0)+r*math.cos(t), -d*.5*k+r*math.sin(t)) for t in [2*pi*j/10 for j in range(10)]] for x, k, r in [(lerp(a, b, f), lerp(1, .55, f), d*lerp(.2, .13, f)) for f in ((.25, .5, .75) if b-a > 1.5 else (.5,))]]
            q = [(s*a, 0), (s*b, 0), (s*b, -d*.38), (s*a, -d)]; p.plate(q if s < 0 else q[::-1], .035, holes=hs, m=T(0, y, z), c=0, mat='grey'); p.beam((s*a, y-d, z), (s*b, y-d*.38, z), .13, .025, 'grey')
    for z in struts:
        a, b = inner(z), edge(z)
        for s in sides: p.tube([(s*(a-.04), y-foot, z), (s*lerp(a, b, .74), y-d*.6, z)], .06, 8, 'grey'); p.box(.12, .3, .26, s*(a+.02), y-foot, z, .02, 'grey'); p.box(.24, .06, .22, s*lerp(a, b, .74), y-d*.55, z, .015, 'grey')


def smooth(pts, n=4):
    """A soft line through a platform's corners: its ends stay, the rest is rounded."""
    q = [pts[0]]+list(pts)+[(-pts[-2][0], pts[-2][1]) if abs(pts[-1][0]) < 1e-6 else pts[-1]]; out = []
    for i in range(1, len(q)-2):
        a, b, c, d = q[i-1:i+3]
        for k in range(n): t = k/n; out.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in (0, 1)))
    return out+[pts[-1]]


def wall_gear(p, a, b, y0, y1, busy, rng, sg=(1, -1), rich=1.0):
    """Everything between a wall's doors and scuttles: conduits along its head, their boxes and drops, lamps, seams with their
    rivets, a fire main's valve, hoses, telephones. a, b: the wall's port ends; busy: [(share of the way, half width taken)]."""
    l = math.dist(a, b); X, Z, W = wallspot(a, b, 0); n = (math.sin(W), math.cos(W)); at = lambda t, o=0.0: (lerp(a[0], b[0], t)+n[0]*o, lerp(a[1], b[1], t)+n[1]*o); H = y1-y0
    if l < .9 or H < 1.7: return
    def put(f, t, v, *k, **kw):
        for s in sg: x, z = at(t); f(p, s*x, v, z, s*W, *k, **kw)
    for j, r in ((0, .024), (1, .018), (2, .018)):
        for s in sg: u, v = at(.02, .045), at(.98, .045); p.tube([(s*u[0], y1-.16-.075*j, u[1]), (s*v[0], y1-.16-.075*j, v[1])], r, 4, 'grey')
    m = max(1, round(l/1.1))
    for i in range(m):
        for s in sg: x, z = at((i+.5)/m, .03); p.cube(.05, .27, .075, s*x, y1-.235, z, 'dark', RY(s*W))
    taken = sorted((t*l, w) for t, w in busy); gaps, c = [], .12
    for t, w in taken+[(l-.12, 0)]:
        if t-w-c > .3: gaps.append((c, t-w))
        c = max(c, t+w)
    for u, v in gaps:
        # a seam where there is room for one, then what hangs beside it
        if v-u > .62:
            e = lerp(u, v, rng.choice((.22, .78)) if v-u > 1.3 else .5)
            for s in sg:
                x, z = at(e/l, .006); p.cube(.13, H-.5, .014, s*x, (y0+y1-.45)/2, z, 'grey', RY(s*W))
                for q in (-.042, .042):
                    for k in range(int((H-.7)/.3)): X_, Z_ = at((e+q)/l, .016); p.push(T(s*X_, y0+.25+.3*k, Z_) @ RY(s*W)); p.lathe([(.013, 0), (0, .012)], ax='z', seg=5, mat='grey'); p.pop()
            for uu, vv in ((u, e-.1), (e+.1, v)):
                w = vv-uu
                if w < .34 or rng.random() > rich: continue
                f = (uu+vv)/2/l; k = rng.randrange(7) if w > .55 else rng.choice((0, 0, 3, 5))
                if k in (0, 6): h = rng.uniform(1.25, 1.55); put(jbox, f, y0+h, rng.uniform(.2, .3), rng.uniform(.26, .4), y1-y0-h-.4, rng.choice((1, 2, 3)))
                elif k == 1: put(valve, f, y0+.95, .13, H-1.35, .85)
                elif k == 2: put(hosecoil, f, y0+1.35)
                elif k == 3: put(extinguisher, f, y0+.75)
                elif k == 4: put(phone, f, y0+1.45)
                elif k == 5: put(jbox, f, y0+1.05, .18, .24, H-1.5, 1); put(jbox, f, y0+1.5, .2, .18, H-1.9, 1) if H > 2.2 else None
        elif v-u > .32 and rng.random() < rich: put(jbox, (u+v)/2/l, y0+rng.uniform(1.2, 1.6), .17, .24, .5, 1)


def tower_gear(p, x, z, r, y0, y1, bearings, rng, both=False):
    """Conduits up a round tower at these bearings, with their clamps and boxes."""
    for t in bearings:
        for s in ((1, -1) if both else (1,)):
            with p.at(T(s*x, 0, z) @ RY(s*t)):
                for j in range(rng.choice((2, 3))): p.tube([((j-1)*.075, y0+.05, r+.04), ((j-1)*.075, y1-.1, r+.04)], .02, 4, 'grey')
                k = max(1, round((y1-y0)/1.0)); [p.cube(.27, .05, .07, -.0, lerp(y0, y1, (i+.5)/k), r+.025, 'dark') for i in range(k)]; jbox(p, .02, y0+1.35, r+.03, 0, .24, .3, .1, 1)


def plated(p, pts, y0, y1, every=1.45, closed=False, rivets=True):
    """The butt straps down the outside of a shield, their rivets, and the bead along its middle."""
    q = outset(pts, .02, closed); e = q+[q[0]] if closed else q; c = every*.5; p.tube([(x, y0+(y1-y0)*.5, z) for x, z in q], .012, 4, 'grey', closed=closed)
    for (ax, az), (bx, bz) in zip(e, e[1:]):
        l = math.dist((ax, az), (bx, bz))
        if l < 1e-6: continue
        W = math.atan2(bz-az, -(bx-ax)); t = c
        while t < l:
            x, z = lerp(ax, bx, t/l), lerp(az, bz, t/l)
            with p.at(T(x, 0, z) @ RY(W)):
                p.cube(.1, y1-y0-.1, .016, 0, (y0+y1)/2, 0, 'grey')
                if rivets: [p.lathe([(.012, .008), (0, .02)], a, lerp(y0+.12, y1-.12, k/3), 0, 'z', 4, 'grey') for a in (-.032, .032) for k in range(4)]
            t += every
        c = t-l


def cowl(p, x, y, z, yaw=0.0, r=.3, h=1.7):
    """A cowl ventilator, its mouth turned to `yaw`, its wheel and handles."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(r*.95, 0), (r*.95, .05), (r*.68, .1), (r*.66, h*.55), (r*.74, h*.57), (r*.74, h*.62), (r*.66, h*.64)], ax='y', seg=18, mat='grey'); R = []
        for t, k in ((0, .66), (.2, .68), (.45, .8), (.7, .98), (.88, 1.12), (1, 1.16)):
            a = t*pi/2; cy, cz = h*.64+r*1.1*math.sin(a), r*1.15*(1-math.cos(a)); R.append([(r*k*math.cos(u), cy+r*k*math.sin(u)*math.sin(a)*1.0, cz-r*k*math.sin(u)*math.cos(a)) for u in [2*pi*i/18 for i in range(18)]])
        p.loft(R, 'grey', caps=False); p.tube(R[-1], .025, 5, 'grey', closed=True); p.add([tuple(lerp(b, c, .5) for b, c in zip(q, R[-2][i])) for i, q in enumerate(R[-1])], [tuple(range(18))], 'black')
        [p.tube([(q*r*.72, h*.35, -.06), (q*r*1.1, h*.35, -.06), (q*r*1.1, h*.35, .1), (q*r*.72, h*.35, .1)], .014, 4, 'rail') for q in (-1, 1)]
