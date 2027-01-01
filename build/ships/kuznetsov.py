"""Steel Currents: Naval Battles. The Admiral Kuznetsov, Project 1143.5: the ramp over her bow, her angled deck, her two
lifts either side of her island, the island with its four flat arrays, the white drum over it and the broad funnel abaft.

Drawn for the game off photographs of her: two of the US Navy's and two of the Royal Navy's under way, one from astern,
and one of her in the floating dock near Murmansk that shows every bracket of her island. The first five were solved
together for where each camera stood (kuznetsov_lines.py), and what stands where is read off them. Her hangar's size, her
lifts', her landing deck's and her runs' are published. What none of it shows is the game's. Metres: x to port, z ahead of
her middle, y over her waterline."""
from kuzguns import *
import kuzguns as kg
import roma as ro, doria as do, bmesh, bpy, random, types
from algerie import lit as lit_
from kriegsmarine import cable_drum, windscreen, voicepipes, wall_gear
from usn import hatch, hosereel, ready_box, pelorus, signal12
from usn_cruiser import pole, yard_on, raft_flat, launch as launch_
from regia import fungo
from kuznetsov_lines import L, STATIONS, STERN, F0, T0, FD, yd, HT, PO, SO, PE, SE
from hullform import FT, number
from marine import windows
from decks import Deck

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
add_ = P.add
def add2(s, V, F, mat=None, m=None):
    """A sheet given with both its faces is drawn as a plate three centimetres thick: laid on one another they show black."""
    seen = {}; V = [tuple(map(float, v)) for v in V]; G = []
    for f in F:
        k = frozenset(f)
        if k in seen and len(f) > 2 and seen[k] == 1:
            seen[k] = 2; a, b, c = (Vector(V[i]) for i in f[:3]); n = Vector((0, 0, 0))
            for i in range(len(f)): p_, q = Vector(V[f[i]]), Vector(V[f[(i+1) % len(f)]]); n += Vector(((p_.y-q.y)*(p_.z+q.z), (p_.z-q.z)*(p_.x+q.x), (p_.x-q.x)*(p_.y+q.y)))
            n = n.normalized()*.03 if n.length > 1e-9 else n; o = len(V); V += [tuple(Vector(V[i])+n) for i in f]; G.append(tuple(range(o, o+len(f))))
        elif k not in seen: seen[k] = 1; G.append(f)
        else: G.append(f)
    return add_(s, V, G, mat, m)
P.add = add2
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
storey, lit = map(bind, (do.storey, lit_)); K_ = Deck(L, None); fr = L.f; hf = lambda v: (v+T0)/FT
HY, HTOP = 6.1, 13.3                                                                    # her hangar's deck and its deckhead
LFT = [(-26.1, 18.5), (-26.1, -79.5)]; LW, LD = 8.0, 10.1                              # her lifts: their middles, half as broad, half as long
XI = -28.1                                                                              # the middle line of her island
G0, G1 = 22.0, 24.9                                                                     # the gallery round it, the roof of her bridge
AK = [(38.7, 13.0, -4.0, pi/2), (38.7, 13.0, -9.0, pi/2), (-37.2, 13.0, -5.0, -pi/2), (-37.2, 13.0, -10.0, -pi/2), (-22.6, 8.7, -144.6, pi), (22.6, 8.7, -144.6, pi)]
KF, KA = [(25.0, 12.2, 74.6), (25.0, 12.2, 68.8)], [(30.4, 11.8, -124.3), (29.8, 11.8, -130.6)]
RB = (25.6, 11.8, -137.8)
KINDS = kg.KINDS
SEATS = [('ak630k', f'AK630_{i+1}', x, y, z, a) for i, (x, y, z, a) in enumerate(AK)]
for sg, s in ((-1, 'S'), (1, 'P')):
    SEATS += [('kashtk', f'Kashtan_{s}{i+1}', sg*x, y, z, sg*pi/2) for i, (x, y, z) in enumerate(KA+KF)]
SEATS += [('rbu12k', f'RBU_{s}', sg*RB[0], RB[1], RB[2], sg*pi/2) for sg, s in ((-1, 'S'), (1, 'P'))]
GRANIT = [(x, z) for z in (88.5, 94.9, 101.3) for x in (-7.5, -2.5, 2.5, 7.5)]
KINZ = [(sg*(24.0+2.4*i), 12.2, z) for sg in (1, -1) for i in (0, 1) for z in (56.4, 59.4, 62.4)]+[(sg*(28.2+2.4*i), 11.8, z) for sg in (1, -1) for i in (0, 1) for z in (-114.2, -117.2, -120.2)]
SHEET = None
FIT = dict(seed=63, dense=1.2, bridges=('Island', 'Bridge', 'Island_Upper'))
CAMS = {'D': ((566.2, 165.8, -4.0), (0, 19.1, 5.3), 41.165), 'U': ((301.7, 88.3, 214.8), (0, 28.3, 16.3), 51.67), 'G': ((1424.9, 161.3, -1149.9), (0, -2.8, -11.6), 13.91), 'Y': ((-4099.1, 173.0, -6373.5), (0, -16.2, -207.1), 4.90), 'B': ((205.6, 104.1, -791.0), (0, 16.3, -57.6), 30.53)}
VIEWS = {**CAMS, 'port': ((420, 60, -10), (0, 14, 0), 43), 'top': ((0, 440, 0), (0, 0, .01), 42), 'bow': ((112, 34, 262), (0, 12, 60), 36), 'quarter': ((-140, 60, -260), (0, 12, -40), 36), 'island': ((22, 34, 28), (-27, 28, -28), 44), 'islandaft': ((10, 40, -98), (-27, 28, -36), 44), 'islandstbd': ((-88, 34, -58), (-28, 26, -32), 44),
         'bridge': ((6, 30, 30), (-26, 26, -6), 34), 'fore': ((84, 24, 86), (22, 11, 60), 34), 'stern': ((48, 26, -206), (0, 7, -146), 34), 'side': ((92, 6, -20), (24, 10, -40), 50), 'under': ((60, -22, -196), (0, -5, -110), 36), 'lift': ((-84, 26, 46), (-24, 10, 6), 40), 'dome': ((-6, 52, 6), (-27, 44, -30), 34), 'aftgun': ((62, 28, -150), (28, 11, -124), 30), 'deck': ((0, 60, 190), (0, 16, 60), 44)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=40, camber=0, across=8); H.crease = 38; out.append(H)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS)


# ---- holes cut in her side, and what is seen through them -------------------------------------------------------------------------------------------------------------
def cut(p, inside, planes):
    """Her plating opened: her faces near the hole cut along `planes`, those with their middle `inside` taken out."""
    bm = bmesh.new(); vs = [bm.verts.new(v) for v in p.V]
    for f, m in zip(p.F, p.M):
        try: bm.faces.new([vs[i] for i in f]).material_index = m
        except ValueError: pass
    bm.normal_update()
    for lo, hi, ps in planes:
        for co, no in ps:
            near = [f for f in bm.faces if all(min(v.co[k] for v in f.verts) < hi[k] and max(v.co[k] for v in f.verts) > lo[k] for k in range(3))]
            geo = list({e for f in near for e in f.edges} | {v for f in near for v in f.verts} | set(near)); bmesh.ops.bisect_plane(bm, geom=geo, plane_co=co, plane_no=no, dist=1e-4)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if inside(f.calc_center_median())], context='FACES'); bm.verts.index_update()
    p.V = [tuple(v.co) for v in bm.verts]; p.F = [tuple(v.index for v in f.verts) for f in bm.faces]; p.M = [f.material_index for f in bm.faces]; bm.free()
def slot(sg, z0, z1, y0, y1): return ((min(sg*8, sg*30), y0-3, z0-9), (max(sg*8, sg*30), y1+3, z1+9), [((0, y0, 0), (0, 1, 0)), ((0, y1, 0), (0, 1, 0)), ((0, 0, z0), (0, 0, 1)), ((0, 0, z1), (0, 0, 1))])
BAYS = [(1, -58.0, 3.0, 7.6, 11.4), (1, -92.0, -64.0, 7.6, 11.4), (-1, -112.0, -92.0, 7.4, 12.6)]                                        # the open galleries in her sides, her boats in them
DOORS_ = [(-1, z-8.2, z+8.2, HY, 12.9) for _, z in LFT]
SL = (4.7, 6.5)                                                                         # the slot across her stern her mooring deck looks out of
def openings(out):
    H = out[0]; boxes = BAYS+DOORS_; ps = [slot(*b) for b in boxes]
    ps.append(((-18, SL[0]-2, -160), (18, SL[1]+2, -140), [((0, SL[0], 0), (0, 1, 0)), ((0, SL[1], 0), (0, 1, 0)), ((13.4, 0, 0), (1, 0, 0)), ((-13.4, 0, 0), (1, 0, 0))]))
    cut(H, lambda c: any(sg*c.x > 10 and z0 < c.z < z1 and y0 < c.y < y1 for sg, z0, z1, y0, y1 in boxes) or (c.z < -143.5 and abs(c.x) < 13.4 and SL[0] < c.y < SL[1]), ps)
    A = P('Side_Galleries'); out.append(A); rng = random.Random(3)
    for sg, z0, z1, y0, y1 in BAYS:
        d = 4.2; x0 = 13.4; n = max(2, round((z1-z0)/6)); zz = [lerp(z0, z1, i/n) for i in range(n+1)]; X = lambda z, y: L.half(z, y)-.03; fl = lambda a: a if sg > 0 else a[::-1]
        for a, b in zip(zz, zz[1:]):
            A.add([(sg*x0, y0, a), (sg*X(a, y0), y0, a), (sg*X(b, y0), y0, b), (sg*x0, y0, b)], [fl((3, 2, 1, 0))], 'deck'); A.add([(sg*x0, y1, a), (sg*X(a, y1), y1, a), (sg*X(b, y1), y1, b), (sg*x0, y1, b)], [fl((0, 1, 2, 3))], 'grey'); A.add([(sg*x0, y0, a), (sg*x0, y0, b), (sg*x0, y1, b), (sg*x0, y1, a)], [fl((0, 3, 2, 1))], 'grey')
        for z, f in ((z0, 1), (z1, -1)): A.add([(sg*x0, y0, z), (sg*X(z, y0), y0, z), (sg*X(z, y1), y1, z), (sg*x0, y1, z)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
        lines_on(A, [(sg*(X(z, y0)-.12), z) for z in (zz if sg < 0 else zz[::-1])], y0, h=1.05, every=2.0)
        for z in zz[1:-1]: A.beam((sg*(X(z, y0)-.3), y0, z), (sg*(X(z, y1)-.3), y1, z), .24, .24, 'grey'); A.beam((sg*x0, y1-.14, z), (sg*(X(z, y1)-.1), y1-.14, z), .16, .28, 'grey')
        side_ = 'x+' if sg > 0 else 'x-'
        for i, (a, b) in enumerate(zip(zz, zz[1:])):
            m = (a+b)/2; (A.door(sg*x0, y0+.12, m, side_, .8, 1.8) if i % 2 else A.locker(sg*(x0+.4), y0, m, 1.6, 1.1, .6, pi/2, 'grey')); A.box(.2, .5, .7, sg*(x0+.1), y0+2.3, m+1.4, .03, 'grey'); A.tube([(sg*(x0+.16), y1-.4, a+.1), (sg*(x0+.16), y1-.4, b-.1)], .09, 6, 'grey'); A.tube([(sg*(x0+.14), y1-.75, a+.1), (sg*(x0+.14), y1-.75, b-.1)], .05, 5, 'dark')
        for z in ((-14, -34) if z1 > 0 else (-78,) if sg > 0 else (-104,)):                                            # her boats on their davits
            x = sg*(L.half(z, y0)-1.5); A.whaleboat(x, y0+.75, z, 8.4, 2.4, 1.1, cover=True)
            for e in (-2.6, 2.6): A.box(1.6, .7, .24, x, y0+.36, z+e, .03, 'grey'); A.tube([(x-sg*1.5, y0, z+e), (x-sg*1.5, y0+2.5, z+e), (x-sg*1.1, y0+3.0, z+e), (x+sg*.3, y0+3.05, z+e)], .1, 8, 'grey')
    # her mooring deck behind the slot in her transom
    zs = lambda y: L.z(L.stern((y+T0)/FT)); y0, y1 = SL; w = 13.4; d = 5.0; f0, f1 = zs(y0)+.06, zs(y1)+.06; zi = -141.0
    A.add([(-w, y0, f0), (w, y0, f0), (w, y0, zi), (-w, y0, zi)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'deck'); A.add([(-w, y1, f1), (w, y1, f1), (w, y1, zi), (-w, y1, zi)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); A.add([(-w, y0, zi), (w, y0, zi), (w, y1, zi), (-w, y1, zi)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    for q in (-1, 1): A.add([(q*w, y0, f0), (q*w, y0, zi), (q*w, y1, zi), (q*w, y1, f1)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    lines_on(A, [(x, f0+.25) for x in [lerp(-w+.1, w-.1, i/12) for i in range(13)]], y0, h=1.05, every=2.2)
    for x in (-10.6, -7.2, -3.6, 3.6, 7.2, 10.6): A.beam((x, y0, f0+.35), (x, y1, f1+.35), .3, .3, 'grey')
    for x in (-9, -5.4, 5.4, 9): A.lathe([(.5, 0), (.5, .1), (.3, .2), (.28, .8), (.46, .92), (.46, 1.1), (0, 1.14)], x, y0, zi+2.2, 'y', 20, 'grey')
    # the doors her lifts serve: their frames, the rails they slide on
    for sg, z0, z1, ya, yb in DOORS_:
        x = L.half((z0+z1)/2, 9)+.02; q = [(sg*x, ya, z0), (sg*x, yb, z0), (sg*x, yb, z1), (sg*x, ya, z1)]; A.tube(q, .16, 6, 'grey'); A.beam((sg*(x+.14), yb+.34, z0-3), (sg*(x+.14), yb+.34, z1+3), .26, .4, 'grey')


# ---- under water ----------------------------------------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K)
    # the bulb of her sonar
    N = 26; R = []
    for i in range(N+1):
        u = (1-math.cos(pi*lerp(.028, .97, i/N)))/2; z = lerp(135.2, 111.0, u); r = math.sqrt(max(0, 1-((u-.32)/.32)**2)) if u < .32 else (1-((u-.32)/.68)**2)**.8; a, b = 2.35*r, 2.1*r; cy = -8.35; R.append([(a*math.sin(q), max(-T0+.02, cy+b*math.cos(q)), z) for q in [2*pi*k/36 for k in range(36)]])
    K.loft([q for q in R if max(abs(v[0]) for v in q) > .02], 'hull')
    q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(9.6, -82.0, -6.2, 11.4, -110.3, -6.2, ((-96.0, 8.6, 12.4), (-108.6, 8.4, 13.2)), 9.0), q(4.2, -92.0, -6.8, 4.5, -124.3, -6.35, ((-107.0, 3.0, 5.6), (-122.6, 2.6, 5.8)), 10.0)])
    for s in (1, -1):                                                                                          # her pair of rudders, hung whole under her
        rows = []
        for y, za, zb, th in ((-9.35, -128.0, -132.2, .36), (-9.2, -127.5, -133.0, .5), (-7.6, -127.2, -133.6, .62), (-5.4, -126.9, -134.2, .74), (-3.3, -126.6, -134.8, .84)):
            c = za-zb; prof = [(t, 1.4845*math.sqrt(t)-.63*t-1.758*t*t+1.4215*t**3-.5075*t**4) for t in (0, .03, .09, .18, .3, .45, .62, .8, 1)]; up = [(s*6.6+th*1.6*h, y, za-c*t) for t, h in prof]; rows.append(up+[(2*s*6.6-x, yy, zz) for x, yy, zz in up[-2:0:-1]])
        K.loft(rows, 'hull'); K.lathe([(.62, -3.5), (.58, -1.2)], s*6.6, 0, -129.4, 'y', 22, 'hull')
    P_ = lambda z: -7.4+.6*abs((z+6)/46)**2
    for s in (1, -1):
        V = []; zz = [lerp(-52, 38, i/40) for i in range(41)]
        for i, z in enumerate(zz): h = .95*min(1, min(i, 40-i)/4); x, y = L.half(z, P_(z)), P_(z); V += [(s*(x-.12), y+.08, z), (s*(x+h*.72), y-h*.68, z), (s*(x-.12), y-.12, z)]
        F = []; [F.extend([(3*i, 3*i+3, 3*i+4, 3*i+1), (3*i+1, 3*i+4, 3*i+5, 3*i+2)]) for i in range(40)]; K.add(V, F+[f[::-1] for f in F], 'hull')


# ---- her flight deck ----------------------------------------------------------------------------------------------------------------------------------------------------------------------
NOTCH = lambda z: any(abs(z-c) < LD for _, c in LFT)
def SX(z): return LFT[0][0]+LW if NOTCH(z) else -SO(z)                                    # her starboard edge, cut in where a lift comes up
def zlist():
    zs = {round(150.5-1.5*i, 3) for i in range(int(301/1.5)+1)} | {z for z, _ in PE+SE} | {c+e for _, c in LFT for e in (-LD-.0005, -LD+.0005, LD-.0005, LD+.0005)}; zs = sorted(z for z in zs if -150.5 <= z <= 150.5); r = [zs[0]]
    for z in zs[1:]:
        if z-r[-1] > 5e-4: r.append(z)
    return r
def flight_deck(out):
    A = P('Flight_Deck'); A.solid = True; out.append(A); zz = zlist(); V = []; F = []
    for z in zz: V += [(PO(z), yd(z), z), (SX(z), yd(z), z)]
    for i in range(len(zz)-1): F.append((2*i+1, 2*i, 2*i+2, 2*i+3)[::-1])
    A.add(V, F, 'deck')
    E = P('Deck_Edge'); out.append(E); E.crease = 30
    RP = [(0, 0), (.35, -.05), (.66, -.2), (.88, -.48), (.98, -.85), (.98, -1.3), (.86, -1.75), (.62, -2.1), (.28, -2.35), (-.2, -2.42)]; PP = [(0, 0), (.1, -.02), (.12, -.08), (.12, -1.05), (0, -1.1), (-.2, -1.1)]
    def run(pts, prof, mat='grey', soffit=None, caps=True):
        """An edge swept along points (x, z) of her deck's outline, her port side aft to forward."""
        n = len(pts); rows = []; W = []
        for i, (x, z) in enumerate(pts):
            a, b = pts[max(0, i-1)], pts[min(n-1, i+1)]; d1 = Vector((x-a[0], z-a[1])) if i else None; d2 = Vector((b[0]-x, b[1]-z)) if i < n-1 else None
            d1 = (d1 or d2).normalized(); d2 = (d2 or d1).normalized(); m = Vector((d1.y+d2.y, -d1.x-d2.x)).normalized(); k = 1/max(.55, m.dot(Vector((d1.y, -d1.x)))); rows.append([(x+m.x*o*k, yd(min(150.5, max(-150.5, z)))+h, z+m.y*o*k) for o, h in prof])
        m_ = len(prof); V = [q for r in rows for q in r]; F = [(i*m_+j, i*m_+j+1, (i+1)*m_+j+1, (i+1)*m_+j) for i in range(n-1) for j in range(m_-1)]; E.add(V, F, mat)
        if caps:
            for r, f in ((rows[0], 1), (rows[-1], -1)): E.add(r, [tuple(range(m_))[::f], tuple(range(m_))[::-f]], mat)
        return [r[-1] for r in rows]
    port = lambda a, b, st=2.0: [(PO(z), z) for z in sorted({a, b} | {z for z, _ in PE if a < z < b} | {round(a+st*i, 2) for i in range(1, int((b-a)/st)+1) if a+st*i < b-.3})]
    star = lambda a, b, st=2.0: [(-SO(z), z) for z in sorted({a, b} | {z for z, _ in SE if a < z < b} | {round(a+st*i, 2) for i in range(1, int((b-a)/st)+1) if a+st*i < b-.3}, reverse=True)]
    feet = {}
    feet['ramp'] = run(port(80.0, 150.5)+star(80.0, 150.5), RP); feet['p1'] = run(port(56.2, 80.0), PP); feet['ang'] = run(port(2.6, 56.2), RP); feet['p2'] = run(port(-150.5, 2.6), PP)
    feet['stern'] = run([(-19.6, -150.5), (-10, -150.5), (0, -150.5), (10, -150.5), (19.6, -150.5)], [(0, 0), (.35, -.06), (.6, -.24), (.72, -.55), (.72, -4.4), (.6, -4.7), (0, -4.8)])
    for a, b in ((LFT[0][1]+LD, 80.0), (LFT[1][1]+LD, LFT[0][1]-LD), (-150.5, LFT[1][1]-LD)): feet[f's{a:.0f}'] = run(star(a, b), PP)
    xl = LFT[0][0]+LW
    for _, c in LFT: run([(xl, c+LD), (xl, c-LD)], PP, caps=False); [E.add([(xl, FD, c+q*LD), (-SO(c+q*LD), FD, c+q*LD), (-SO(c+q*LD), FD-1.1, c+q*LD), (xl, FD-1.1, c+q*LD)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey') for q in (-1, 1)]; [E.tube([(xl-.3, FD-1.2, c+q*(LD-.35)), (xl-.3, HY-.4, c+q*(LD-.35))], .16, 8, 'grey') for q in (-1, 1)]; [E.beam((xl-.1, HY-.2, c+q*(LD-.35)), (xl-.1, FD-1, c+q*(LD-.35)), .5, .3, 'grey') for q in (-1, 1)]
    # what her deck stands out on: its underside, the girders under it
    for k, ft in feet.items():
        if k == 'stern': continue
        hx = lambda q: math.copysign(max(0.05, L.half(min(q[2], 150.6), q[1]+.02)-.05), q[0]); V = []; [V.extend([q, (hx(q), q[1], q[2])]) for q in ft]; n = len(ft); F = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)]
        E.add(V, F+[f[::-1] for f in F], 'grey')
        for q in ft[::2]:
            a = hx(q); w = abs(q[0])-abs(a)
            if w < .9 or q[2] > 149: continue
            d = min(3.4, .5+w*.42); s = 1 if q[0] > 0 else -1; E.add([(q[0]-s*.1, q[1]+.02, q[2]), (a, q[1]+.02, q[2]), (math.copysign(L.half(q[2], q[1]-d), s), q[1]-d, q[2]), (a, q[1]-d, q[2]), (q[0]-s*.1, q[1]-.3, q[2])], [(0, 1, 2, 4), (4, 2, 1, 0)], 'grey'); E.beam((q[0]-s*.1, q[1]-.3, q[2]), (s*L.half(q[2], q[1]-d), q[1]-d, q[2]), .34, .05, 'grey')
        if k in ('ang', 'p2'):
            for u in (.3, .62): pts = [(lerp(hx(q), q[0], u), q[1]-.22, q[2]) for q in ft if abs(q[0])-abs(hx(q)) > 6]; E.tube(pts, .17, 4, 'grey') if len(pts) > 2 else None
    # the box under her stern's round-down
    y0, y1 = FD-4.75, FD-.1; z0, z1 = -150.5, -140.0; o = [(PO(z1)-.2, z1), (PO(-147)-.15, -147), (19.4, z0)]; E.prism(mirror(o[::-1]), y0, y1, 'grey', top=False)


# ---- what stands out from her sides: her four gun sponsons, the long one under her island, the galleries ---------------------------------------------------------------------------------------------------------
def hull_x(z, y): return L.half(min(z, 150), y)
def sponson(A, sg, st, plat, top='deck', parapet=.9):
    """A sponson plated over its stations [(z, [(x, y) from her side at its foot out and up to its platform's edge])], its platform at `plat`."""
    m = max(len(q) for _, q in st); rows = []
    for z, q in st: q = [(max(q[0][0], hull_x(z, q[0][1])-.15), q[0][1])]+q[1:]; rows.append([(sg*x, y, z) for x, y in q])
    n = len(rows); V = [v for r in rows for v in r]; f_ = lambda q: q if sg > 0 else q[::-1]; A.add(V, [f_((i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1)) for i in range(n-1) for j in range(m-1)], 'grey')
    for r, s in ((rows[0], 1), (rows[-1], -1)): w = [(sg*(hull_x(r[0][2], plat)-.2), plat, r[0][2])]; A.add(r+w, [f_(tuple(range(m+1)))[::s], f_(tuple(range(m+1)))[::-s]], 'grey')
    e = [(abs(r[-1][0]), r[-1][2]) for r in rows]; i_ = [(hull_x(z, plat)-.2, z) for _, z in e]; V = [v for (a, z), (b, _) in zip(e, i_) for v in ((sg*b, plat, z), (sg*a, plat, z))]; A.add(V, [f_((2*i, 2*i+1, 2*i+3, 2*i+2))[::-1] for i in range(n-1)], top)
    if parapet: q = [(sg*x, z) for x, z in ([(i_[0][0]+.6, e[0][1])]+e+[(i_[-1][0]+.6, e[-1][1])])]; q = q if sg > 0 else q[::-1]; A.wall(q, plat-.02, plat+parapet, .06); A.tube([(x, plat+parapet, z) for x, z in q], .05, 5, 'grey'); [A.beam((x*(1-.0045), plat, z), (x*(1-.0045), plat+parapet-.05, z), .06, .16, 'grey') for x, z in q[1:-1]]
    for k in range(1, m-1): A.tube([(r[k][0]+sg*.01, r[k][1], r[k][2]) for r in rows], .035, 5, 'grey')
    return e


def hatch8(A, x, y, z, s):
    """The square lid of one of her air-defence drums: its coaming, the lid in two leaves, the small round hatch in it."""
    A.box(2.1, .16, 2.5, x, y+.06, z, .04, 'grey'); A.box(1.86, .1, 2.24, x, y+.17, z, .04, 'grey'); A.cube(.03, .02, 2.2, x-s*.12, y+.225, z, 'dark'); A.lathe([(.36, 0), (.36, .06), (.3, .09), (0, .1)], x+s*.42, y+.21, z+.36, 'y', 22, 'grey'); [A.cyl(.05, .3, x+s*.95, y+.2, z+e, 'z', 8, .01, 'dark') for e in (-.7, .7)]; [A.lathe([(.045, 0), (.045, .05), (0, .06)], x+a*.85, y+.2, z+b*1.05, 'y', 8, 'dark') for a in (-1, 1) for b in (-1, 1)]


def fore_sponsons(out):
    A = P('Fore_Sponsons'); out.append(A); y = 12.2
    prof = lambda x, lo=6.8: [(0, lo), (x*.80, lo+.25), (x*.945, lo+2.0), (x, lo+3.6), (x, y)]
    st = [(84.6, [(0, 9.4), (17.4, 9.7), (17.9, 10.4), (18.3, 11.3), (18.6, y)]), (82.4, prof(22.6, 7.6)), (79.0, prof(26.4, 7.0)), (75, prof(27.6)), (68, prof(27.9)), (60, prof(28.0)), (54.4, prof(28.0)), (50.6, prof(27.0)), (47.6, [(0, 8.8), (18.6, 9.2), (19.0, 10.2), (19.4, 11.2), (19.8, y)])]
    sponson(A, 1, st, y)
    st2 = [(z-(0 if z > 60 else 8), q) for z, q in st[:-2]]+[(36.0, prof(28.4)), (32.8, prof(27.6)), (31.0, [(0, 8.8), (18.6, 9.2), (19.0, 10.2), (19.4, 11.2), (19.8, y)])]; sponson(A, -1, st2, y)
    for s in (1, -1):
        for x, _, z in KINZ[:6]: hatch8(A, s*x, y, z, s)
        for z in (52.0, 65.4, 80.6): ready_box(A, s*22.0, y, z, 1.2, .9, .6, s*pi/2)
        for z in (54.0, 66.0): fungo(A, s*21.4, y, z, .34, .8)
        hosereel(A, s*21.2, y, 71.6, s*pi/2, .42, .65); A.stairs((s*19.4, y, 78.6), (s*19.4, FD-.1, 75.0), .8); [A.port(s*(27.6 if z > 70 else 28.0), 10.95, z, 'x+' if s > 0 else 'x-', .16) for z in (74, 71, 66, 63, 58)]
        for z in (76, 64): A.beam((s*27.9, 9.4, z), (s*(hull_x(z, 6)-.05), 5.9, z), .12, .5, 'grey')
        lens(A, s*24.4, y, 79.6, s)


def lens(A, x, y, z, s): A.lathe([(.5, 0), (.5, .1), (.28, .2), (.24, 1.1), (.4, 1.2), (.4, 1.35), (0, 1.36)], x, y, z, 'y', 20, 'grey'); A.lathe([(.62, -.2), (.7, .1), (.66, .5), (.4, .82), (0, .92)], x, y+1.7, z, 'y', 26, 'white')


def aft_sponsons(out):
    A = P('Aft_Sponsons'); out.append(A); y = 11.8; pr = lambda x, lo: [(0, lo), (x-1.6, lo+.2), (x-.35, lo+.9), (x, lo+1.9), (x, y)]
    st = [(-141.4, pr(28.4, 6.3)), (-138, pr(29.0, 6.35)), (-132, pr(31.6, 6.45)), (-124, pr(32.4, 6.6)), (-116, pr(32.6, 6.9)), (-110.6, pr(32.6, 7.2)), (-105, pr(31.8, 8.2)), (-99.0, [(0, 9.7), (26, 9.9), (29.2, 10.5), (30.4, 11.1), (30.6, y)])]
    for s in (1, -1):
        sponson(A, s, st, y)
        for x, _, z in KINZ[12:18]: hatch8(A, s*x, y, z, s)
        # the lower platform right aft, her sternmost gun on it
        z0, z1 = -148.6, -141.4; lo = 8.6; o = [(24.0, z0), (25.2, z0+.8), (25.4, z1)]; ex = [(s*x, z) for x, z in o]; q = [(s*17.0, z0)]+ex+[(s*17.0, z1)]; A.prism(q if s > 0 else q[::-1], 6.4, lo, 'grey', top=False); A.prism(q if s > 0 else q[::-1], lo-.002, lo, 'deck', bottom=False); r = ([(s*19.6, z0)]+ex); r = r if s > 0 else r[::-1]; A.wall(r, lo, lo+.8, .05); A.tube([(a, lo+.8, b) for a, b in r], .045, 5, 'grey')
        A.stairs((s*24.4, lo, z1-3.0), (s*24.4, y, z1+.6), .8)
        for z in (-112.6, -127.4, -134.0): ready_box(A, s*27.0, y, z, 1.2, .9, .6, s*pi/2)
        hosereel(A, s*28.0, y, -109.4, s*pi/2, .42, .65); fungo(A, s*29.4, y, -110.4, .34, .8); fungo(A, s*31.4, y, -110.2, .34, .8); A.stairs((s*30.6, y, -108.4), (s*30.6, FD-.1, -104.8), .8)
        [A.port(s*32.43, 9.6, z, 'x+' if s > 0 else 'x-', .16) for z in (-113, -116, -119, -122)]; [A.beam((s*31.6, 7.6, z), (s*(hull_x(z, 4.4)-.05), 4.3, z), .12, .55, 'grey') for z in (-112, -120, -128)]


def raft_case(A, x, y, z, s, n):
    """Canisters of her life rafts on their sloping racks, side by side over her deck's edge."""
    for i in range(n):
        c = z+1.32*i; A.push(T(x, y, c) @ RZ(-s*.5)); A.lathe([(0, -.72), (.4, -.7), (.44, -.62), (.44, -.04), (.47, -.02), (.47, .02), (.44, .04), (.44, .62), (.4, .7), (0, .72)], 0, 0, 0, 'x', 20, 'white'); [A.ring(.45, .02, q*.36, 0, 0, 'x', 20, 4, 'dark') for q in (-1, 1)]; A.cube(1.3, .07, .1, 0, -.5, -.3, 'grey'); A.cube(1.3, .07, .1, 0, -.5, .3, 'grey'); A.pop()
    [A.beam((x-s*.5, y-1.2, z-.55+1.32*i), (x-s*.3, y-.3, z-.55+1.32*i), .07, .1, 'grey') for i in range(n+1)]; [A.beam((x+s*.5, y-1.2, z-.55+1.32*i), (x+s*.5, y-.75, z-.55+1.32*i), .07, .1, 'grey') for i in range(n+1)]


def galleries(out):
    """The walk hung under the edge of her flight deck, her rafts along it, her nets."""
    A = P('Edge_Galleries'); out.append(A); y = 12.9
    def walk(s, z0, z1, w=1.5, rail=True):
        X = PO if s > 0 else SO; n = max(1, round((z1-z0)/3)); zz = [lerp(z0, z1, i/n) for i in range(n+1)]; V = [v for z in zz for v in ((s*(X(z)-.9), y, z), (s*(X(z)+w), y, z), (s*(X(z)+w), y-.14, z), (s*(X(z)-.9), y-.14, z))]
        F = [q for i in range(n) for q in ((4*i, 4*i+1, 4*i+5, 4*i+4), (4*i+1, 4*i+2, 4*i+6, 4*i+5), (4*i+2, 4*i+3, 4*i+7, 4*i+6))]; F = F if s < 0 else [q[::-1] for q in F]; A.add(V, F[0::3], 'deck'); A.add(V, F[1::3]+F[2::3]+[(0, 1, 2, 3), (3, 2, 1, 0), tuple(4*n+i for i in range(4)), tuple(4*n+3-i for i in range(4))], 'grey')
        for z in zz: A.beam((s*(X(z)+w-.1), y-.2, z), (s*(X(z)-1.6), y-.2, z), .1, .22, 'grey'); A.rod((s*(X(z)+w-.15), y-.25, z), (s*(X(z)-1.4), y-1.5, z), .06, 6, 'grey')
        if rail: q = [(s*(X(z)+w-.08), z) for z in zz]; lines_on(A, q if s > 0 else q[::-1], y, h=1.0, every=1.5)
    walk(1, -108.4, 1.8); walk(-1, -65.0, -11.8); walk(-1, -98.0, -90.4, 1.2)
    for z, n in ((-101.0, 9), (-85.4, 4), (-76.4, 4), (-67.6, 3), (-54.0, 16), (-24.6, 3)): raft_case(A, PO(z)+.95, 14.7, z, 1, n)
    for z, n in ((-62.4, 9), (-45.6, 9), (-28.4, 9)): raft_case(A, -SO(z)-.95, 14.7, z, -1, n)
    for s, X, zz in ((1, PO, (-104.5, -89.0, -79.0, -69.4, -56.6, -30.6, -18.4, -13.6)), (-1, SO, (-64, -48.8, -31.6, -14.2))):
        for i, z in enumerate(zz): (hosereel(A, s*(X(z)+.7), y, z, s*pi/2, .42, .65), A.box(.5, 1.3, .9, s*(X(z)+.35), y+.65, z+1.3, .04, 'grey')) if i % 2 else (A.box(.6, 1.6, 1.4, s*(X(z)+.4), y+.8, z, .04, 'grey'), A.box(.3, .5, .4, s*(X(z)+.55), y+1.85, z-.3, .03, 'grey'))
    # the two round platforms abaft her angled deck's end, and those beside her island, a gun on each
    for x, v, z, a in AK[:4]:
        s = 1 if x > 0 else -1; e = PO(z) if s > 0 else SO(z); o = [(s*(e-1.2), z-2.2), (abs(x)*s, z-2.2)]+[(x+s*1.75*math.cos(t), z+2.2*math.sin(t)) for t in [lerp(-pi/2, pi/2, k/10) for k in range(1, 10)]]+[(abs(x)*s, z+2.2), (s*(e-1.2), z+2.2)]
        o = o if s > 0 else o[::-1]; A.prism(o, 10.9, v, 'grey', top=False); A.prism(o, v-.002, v, 'deck', bottom=False); r = o[1:-1]; A.wall(r, v, v+.55, .05); A.tube([(p_, v+.55, q) for p_, q in r], .045, 5, 'grey'); A.lathe([(1.02, 0), (1.02, .06), (0, .06)], x, v-.02, z, 'y', 36, 'grey')
        for q in (-1.4, 1.4): A.rod((x+s*.6, 10.95, z+q), (s*(hull_x(z, 7)-.05), 7.0, z+q), .16, 8, 'grey')
    # her nets, on their stanchions round the ramp and along what is left of her edge
    for s, X, a, b in ((1, PO, 84, 148), (-1, SO, 84, 148), (1, PO, 6, 42), (1, PO, 58, 82), (-1, SO, 34, 82), (-1, SO, -64, 6), (1, PO, -139, -113), (-1, SO, -139, -104)):
        n = round((b-a)/2.1); q = [(s*(X(z)+(1.02 if (a >= 84 or (s > 0 and b == 42)) else .16)), yd(z)-(.55 if (a >= 84 or b == 42) else .2), z) for z in [lerp(a, b, i/n) for i in range(n+1)]]; o = [(x+s*1.15, v+.3, z) for x, v, z in q]
        [A.rod(i, j, .035, 5, 'rail') for i, j in zip(q, o)]; [A.tube([tuple(lerp(i[k], j[k], t) for k in range(3)) for i, j in zip(q, o)], .02 if t < 1 else .03, 4, 'rail') for t in (.05, .28, .52, .76, 1.0)]
    # her whip aerials, hinged on her edge; the mast that stands ahead of her island
    for s, z in ((-1, 125), (-1, 116), (-1, 105), (-1, 94), (-1, 76), (1, 122), (1, 108), (1, 92)): X = PO if s > 0 else SO; x = s*(X(z)+.9); v = yd(z)-.4; A.box(.5, .4, .5, x, v, z, .04, 'grey'); A.lathe([(.12, 0), (.12, .5), (.06, .6), (.05, 5), (.02, 9.4), (0, 9.4)], x+s*.2, v+.1, z, 'y', 8, 'rail')
    x, z = -23.5, 31.4; A.lathe([(.5, 0), (.5, .1), (.3, .25), (.24, 5), (.16, 11.2), (0, 11.2)], x, FD, z, 'y', 18, 'white'); [A.tube([(x-q*1.1, FD+v, z), (x+q*1.1, FD+v, z)], .05, 6, 'grey') for q in (1,) for v in (8.4, 9.8)]; [A.tube([(x, FD+v, z-.9), (x, FD+v, z+.9)], .05, 6, 'grey') for v in (9.1,)]; [A.lathe([(.05, 0), (.04, .5), (0, .5)], x+q*1.1, FD+8.4, z, 'y', 6, 'dark') for q in (-1, 1)]; [A.rod((x, FD+7.6, z), (x+2.6*math.sin(t), FD, z+2.6*math.cos(t)), .02, 4, 'rail') for t in (.5, 2.6, 4.7)]


def island_sponson(out):
    """The long casing under her island's outer side, its row of windows, the crane post, the uptakes' trunks."""
    A = P('Island_Sponson'); out.append(A); z0, z1 = -64.6, 6.6; x0, x1 = 17.9, 33.0; y0, y1 = 8.8, FD-1.1; o = [(-x1, z0), (-x0+.2, z0), (-x0+.2, z1), (-x1, z1)]
    V = [(-x0+.2, y0-.9, z0), (-x1+2.4, y0-.4, z0), (-x1, y0+1.2, z0), (-x1, y1, z0), (-x0+.2, y1, z0)]; V += [(a, b, z1) for a, b, _ in V]; A.add(V, [(i, i+1, i+6, i+5) for i in range(4)]+[(0, 1, 2, 3, 4)[::-1], (5, 6, 7, 8, 9)], 'grey')
    n = 24
    for i in range(n+1): z = lerp(z0+.2, z1-.2, i/n); A.beam((-x1-.01, y0+1.3, z), (-x1-.01, y1, z), .1, .05, 'grey') if i % 2 == 0 else None
    for i in range(22): z = lerp(-56, -14, i/21); A.box(.06, .5, .9, -x1-.01, 11.0, z, .02, 'grey'); A.cube(.04, .34, .7, -x1-.045, 11.0, z, 'glass')
    for z in (-60.4, -8.4, -1.0, 3.6): A.door(-x1-.01, y0+1.35, z, 'x-', .8, 1.8)
    for z in (-34.0, -30.4): A.box(.12, 1.1, 2.4, -x1-.03, 9.6+.6, z-14, .03, 'grey'); [A.cube(.1, .05, 2.2, -x1-.1, 9.75+.18*k, z-14, 'dark') for k in range(6)]
    for y in (y0+1.25, 12.3): A.tube([(-x1-.03, y, z0+.1), (-x1-.03, y, z1-.1)], .06, 5, 'grey')
    for i in range(16): z = lerp(z0+2, z1-2, i/15); A.beam((-x1+2.2, y0-.42, z), (-hull_x(z, 5.6)+.05, 5.5, z), .12, .55, 'grey')
    A.box(1.5, 3.6, 2.6, -x1-.7, 13.6, -22.4, .1, 'grey'); A.door(-x1-1.46, 12.2, -22.4, 'x-', .7, 1.6)


# ---- painted on her: her number and her name; her anchors ----------------------------------------------------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); number(F, L, '063', 97.0, 5.6, 4.4)
    def onx(s, z, y, o=.03): return (s*(hull_x(z, y)+o), y, z)
    for s in (1, -1):
        # her anchor in its recess, the hawse over it, the eyes of her sonar's and her mooring gear's openings
        zc, yc = 134.0, 10.4; x = hull_x(zc, yc); n = Vector((1, -.62, .36)).normalized(); F.push(T(s*(x+.02), yc, zc) @ RY(s*(pi/2-.52)) @ RX(.5)); F.lathe([(1.35, -.15), (1.35, .1), (1.1, .16), (1.0, .02), (0, .02)], 0, 0, 0, 'z', 34, 'dark'); F.box(.34, 2.2, .34, 0, -.3, .4, .08, 'dark'); F.side([(.2, -1.7), (.75, -1.3), (.75, -.9), (.3, -1.2)], 1.9, 0, mat='dark'); [F.side([(.3, -1.5), (.95, -.3), (.6, -.2), (.2, -1.1)], .3, q*.8, mat='dark') for q in (-1, 1)]; F.pop()
        for z, y in ((139.4, 13.4), (136.0, 12.8), (128.4, 12.2), (122.6, 12.0), (115.0, 11.6)): x = hull_x(z, y); a = math.atan2(hull_x(z-.6, y)-hull_x(z+.6, y), 1.2); F.push(T(s*(x+.0), y, z) @ RY(s*(pi/2-a)) @ RX(.45)); F.lathe([(.62, -.05), (.62, .08), (.5, .1), (.46, .02), (0, .02)], 0, 0, 0, 'z', 26, 'dark'); F.pop()
        for z0, z1, y in ((-144.6, 118, 4.3), (-143.6, 126, 2.0), (-128, 112, 5.7)): N = 110; F.tube([onx(s, z, y, .005) for z in [lerp(z0, z1, i/N) for i in range(N+1)]], .035, 5, 'grey')
        for i in range(38): z = -140+6.6*i; F.tube([onx(s, z, v, .003) for v in [lerp(.8, 4.25, k/4) for k in range(5)]], .02, 5, 'grey'); F.tube([onx(s, z+3.3, v, .003) for v in [lerp(4.35, 5.65, k/4) for k in range(5)]], .02, 5, 'grey')
        for z in (60, 34, 8, -20, -48, -76, -104): F.box(.1, .5, .5, *onx(s, z, 3.2, .0), .02, 'dark')


def stern_gear(out):
    A = P('Stern_Fittings'); out.append(A); z = -151.25
    for x in (-7.6, 7.6): A.beam((x, 9.8, z-.05), (x, 5.0, -149.2), .5, .4, 'grey')
    A.box(3.2, 1.9, 1.0, -4.6, 12.6, z-.35, .12, 'grey'); A.lathe([(.5, 0), (.5, .1), (.38, .14), (0, .1)], -4.6, 12.6, z-.86, '-z', 22, 'glass'); [A.box(1.9, 1.2, .5, x, 12.8, z-.2, .06, 'grey') for x in (-10.6, 9.8)]
    for y in (11.2, 14.2): A.tube([(-19.2, y, z+.0), (19.2, y, z+.0)], .05, 5, 'grey')
    # the well her towed sonar runs out of, its door in her transom
    zt = lambda y: L.z(L.stern((y+T0)/FT))-.03; A.add([(-2.2, 1.0, zt(1.0)), (2.2, 1.0, zt(1.0)), (2.2, 4.2, zt(4.2)), (-2.2, 4.2, zt(4.2))], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); A.tube([(-2.2, 1.0, zt(1)), (2.2, 1.0, zt(1)), (2.2, 4.2, zt(4.2)), (-2.2, 4.2, zt(4.2))], .07, 6, 'grey', closed=True)
    A.lathe([(.09, 0), (.05, 5.6), (0, 5.7)], 19.0, FD, -149.8, 'y', 8, 'grey')
    A.lathe([(.08, 0), (.05, 5.4), (0, 5.5)], .5, yd(149.6), 149.4, 'y', 8, 'white'); A.beam((-6.2, yd(150)-.5, 150.6), (-6.2, yd(150)-.1, 157.2), .1, .16, 'grey'); [A.rod((-6.2+q*.8, yd(150)-.6, 150.8), (-6.2, yd(150)-.12, 156), .03, 5, 'grey') for q in (-1, 1)]
    for x, zc in GRANIT: A.prism([(x-1.05, zc-1.75), (x-1.05, zc+1.75), (x+1.05, zc+1.75), (x+1.05, zc-1.75)], FD-.01, FD+.035, 'deck', bottom=False); A.tube([(x+a*1.05, FD+.03, zc+b*1.75) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .03, 4, 'dark', closed=True); [A.cube(.24, .03, .12, x+a*.8, FD+.045, zc-1.2+1.2*b, 'dark') for a in (-1, 1) for b in range(3)]


# ---- her island -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
IH = [(3.0, -67.6), (4.5, -66.2), (4.5, -4.2), (3.4, -2.4), (1.6, -2.0)]                  # its lower storey, port side aft to forward, about its own middle line
GAL = [(4.2, -72.6), (6.6, -72.2), (8.0, -70.4), (8.0, -58.6), (6.2, -56.8), (6.2, -50.0), (6.2, -37.0), (6.6, -35.2), (6.6, -23.0), (7.6, -20.0), (8.4, -15.0), (8.4, -4.0), (7.4, .6), (4.6, 3.6), (1.8, 4.6)]
BR = [(4.7, -9.6), (7.0, -9.2), (7.9, -7.4), (7.9, -3.4), (6.8, .2), (4.3, 2.9), (1.7, 3.9)]     # her bridge
AC = [(3.4, -72.0), (6.2, -71.6), (7.5, -70.0), (7.5, -60.2), (6.4, -59.0), (4.7, -58.8)]     # where her flying is watched from, aft
UP = lambda y: [(4.0, lerp(-65.2, -61.6, (y-G1)/11)), (lerp(4.75, 4.45, (y-G1)/11), lerp(-64.6, -61.2, (y-G1)/11)), (lerp(4.75, 4.45, (y-G1)/11), -36.0), (lerp(4.75, 4.45, (y-G1)/11), lerp(-10.6, -13.2, (y-G1)/11)), (3.6, lerp(-10.0, -12.6, (y-G1)/11))]
R0, R1 = 36.4, 35.1                                                                      # its roof, and abaft her funnel


def face(A, a, b, y0, y1, d=0.0, lean=0.0): """A frame on a wall from a to b (port side, aft to forward)."""; x, z, w = wallspot(a, b, .5); return T(x, (y0+y1)/2, z) @ RY(w) @ RX(-lean)
def louvres(A, x, y, z, w, h, s, n=None):
    n = n or max(3, round(h/.22)); A.push(T(x, y, z) @ RY(s*pi/2)); A.box(w+.2, h+.2, .08, 0, 0, .0, .02, 'grey'); A.cube(w, h, .03, 0, 0, .05, 'black'); [A.cube(w, .05, .1, 0, -h/2+h*(k+.5)/n, .1, 'dark', RX(.6)) for k in range(n)]; [A.cube(.07, h, .12, -w/2+w*k/max(1, round(w/1.6)), 0, .1, 'grey') for k in range(max(1, round(w/1.6))+1)]; A.pop()
def dome(A, x, y, z, r, h, mat='white', foot=.5): A.lathe([(r*.86, 0), (r*.86, foot), (r, foot+.06), (r, foot+.12), (r, foot+h)]+[(r*math.cos(t), foot+h+r*math.sin(t)) for t in [pi/2*k/9 for k in range(1, 9)]]+[(0, foot+h+r)], x, y, z, 'y', 34, mat); A.ring(r+.015, .03, x, y+foot+.3, z, 'y', 34, 4, 'grey')
def esm(A, x, y, z, r=.42, h=1.5): A.lathe([(r*.7, 0), (r*.7, .15), (r, .2), (r, h), (r*.9, h+.16), (r*.5, h+.34), (0, h+.4)], x, y, z, 'y', 22, 'white'); A.ring(r+.01, .025, x, y+.35, z, 'y', 22, 4, 'grey')
def dish_flat(A, x, y, z, r, s): A.push(T(x, y, z) @ RY(s*pi/2)); A.lathe([(r, -.1), (r, .12), (r*.94, .18), (0, .2)], 0, 0, 0, 'z', 34, 'white'); A.ring(r, .04, 0, 0, .1, 'z', 34, 5, 'grey'); A.pop()


def podkat(A, x, y, z, a):
    """The director of her air-defence missiles: a drum foot, a square body, the round flat array on its face, the slatted dish over it."""
    with A.at(T(x, y, z) @ RY(a)):
        A.lathe([(1.0, 0), (1.0, .14), (.7, .3), (.62, 1.1), (.85, 1.25), (.85, 1.4), (0, 1.4)], ax='y', seg=30, mat='grey'); A.box(1.5, 1.7, 1.1, 0, 2.2, -.1, .1, 'grey'); A.lathe([(.86, 0), (.86, .14), (.8, .2), (0, .22)], 0, 2.2, .45, 'z', 34, 'slate'); A.ring(.86, .05, 0, 2.2, .55, 'z', 34, 5, 'grey')
        for q in (-1, 1): A.box(.55, 1.9, .9, q*1.05, 2.15, -.15, .07, 'grey'); A.box(.4, .5, .5, q*1.05, 2.4, .5, .05, 'dark')
        A.lathe([(.32, 0), (.32, .1), (.2, .3), (.16, .7), (0, .7)], 0, 3.05, -.1, 'y', 18, 'grey')
        rows = [[(1.25*math.sin(u), 3.95+v*(.62-.18*abs(math.sin(u))), .25-1.0*math.cos(u)*.55) for u in [lerp(-1.25, 1.25, i/14) for i in range(15)]] for v in (-.6, -.36, -.12, .12, .36, .6)]
        for r in rows: A.tube(r, .035, 5, 'grey')
        for i in range(0, 15, 2): A.tube([r[i] for r in rows], .028, 4, 'grey')
        A.beam((0, 3.7, -.3), (0, 4.1, .55), .06, .06, 'grey'); A.lathe([(.1, 0), (.1, .16), (0, .2)], 0, 4.1, .5, 'z', 10, 'dark')
        dome(A, .95, 3.05, -.5, .3, .15, 'white', .1)


def array_(A, M, w, h):
    """One of her four flat arrays: a frame standing proud of the wall, the plain face tiled, the clamps round it, the lagged pipe under."""
    with A.at(M):
        A.box(w+.5, h+.5, .34, 0, 0, .1, .1, 'grey'); A.box(w, h, .2, 0, 0, .3, .06, 'smooth'); [A.cube(.018, h-.1, .012, -w/2+w*k/8, 0, .402, 'grey') for k in range(1, 8)]; [A.cube(w-.1, .018, .012, 0, -h/2+h*k/9, .402, 'grey') for k in range(1, 9)]
        for k in range(9): v = -h/2+h*(k+.5)/9; [A.box(.16, .24, .22, q*(w/2+.13), v, .32, .02, 'dark') for q in (-1, 1)]
        for k in range(7): u = -w/2+w*(k+.5)/7; [A.box(.24, .16, .22, u, q*(h/2+.13), .32, .02, 'dark') for q in (-1, 1)]
        A.tube([(-w/2-.3, -h/2-.55, .2), (w/2+.3, -h/2-.55, .2)], .1, 8, 'grey'); [A.tube([(q*(w/2+.42), -h/2-.55, .2), (q*(w/2+.42), h/2+.3, .2)], .06, 6, 'grey') for q in (-1, 1)]


def rail_round(A, o, y, every=1.5, h=1.0): lines_on(A, o, y, h=h, every=every)


def island_low(out):
    A = P('Island'); out.append(A); rng = random.Random(1143)
    with A.at(T(XI, 0, 0)):
        o = mirror(IH); A.prism(o, FD-.02, G0-.08, 'grey', top=False, bottom=False); A.tube([(x*1.004, FD+.08, z) for x, z in o], .06, 5, 'grey', closed=True)
        for y in (17.5, 19.8, 21.4): A.tube([(x*1.002, y, z) for x, z in o], .03, 5, 'grey', closed=True)
        for s in (1, -1):
            sd = 'x+' if s > 0 else 'x-'
            for i in range(21): z = -64.6+2.95*i; A.beam((s*4.515, FD+.1, z), (s*4.515, G0-.1, z), .12, .035, 'grey') if i % 2 else None
            for z in (-62.0, -49.6, -33.6, -20.0, -8.6): A.door(s*4.5, FD+.14, z, sd, .86, 1.9)
            for y, zz in ((19.0, (-64.6, -63.8, -61.0, -60.2, -56.0, -52.6, -51.8, -45.0, -39.0, -31.4, -28.6, -27.8, -23.4, -16.2, -15.4, -12.2, -7.0, -6.2)), (20.7, (-64.6, -63.8, -57.4, -55.6, -47.2, -41.0, -36.4, -30.6, -25.0, -24.2, -17.8, -10.6, -6.6)), (16.9, (-59.2, -58.4, -46.4, -45.6, -40.2, -30.0, -26.4, -14.0, -13.2, -5.6))):
                for z in zz: A.box(.05, .74, .5, s*4.52, y, z, .01, 'grey'); A.cube(.03, .6, .36, s*4.55, y, z, 'glass'); A.cube(.12, .04, .5, s*4.56, y+.42, z, 'grey')
            for z in (-54.4, -37.4, -22.0, -10.4): A.rungs(s*4.5, FD+.3, G0-.2, z, sd, .42, .33, .13)
            for z in (-58.0, -43.0, -26.0, -17.0): louvres(A, s*4.52, 17.0, z, 1.5, .9, s, 5)
            [A.tube([(s*4.62, FD+.2, z), (s*4.62, G0-.3, z)], r, 7, 'grey') for z, r in ((-65.4, .09), (-50.9, .12), (-50.5, .07), (-35.2, .12), (-34.8, .07), (-19.0, .1), (-11.6, .09))]
            [A.box(.24, .6, .8, s*4.62, 16.6, z, .03, 'grey') for z in (-60.6, -47.8, -31.8, -18.4, -9.8)]; [A.box(.2, .36, .3, s*4.6, 18.0, z+.5, .02, 'red') for z in (-49.0, -20.8)]
            # the curved knees her gallery stands on
            for z in [lerp(-65.4, -4.6, i/17) for i in range(18)]:
                w = next(lerp(a[0], b[0], (z-a[1])/((b[1]-a[1]) or 1)) for a, b in zip(GAL, GAL[1:]) if a[1] <= z <= b[1])-4.5; h = .7+.42*w; q = [(4.5, G0-.1-h)]+[(4.5+w*(1-math.cos(t)), G0-.2-h*(1-math.sin(t))) for t in [pi/2*k/7 for k in range(1, 8)]]+[(4.5+w, G0-.1), (4.5, G0-.1)]
                n = len(q); V = [(s*x, y, z+e) for e in (-.05, .05) for x, y in q]; A.add(V, [tuple(range(n)), tuple(range(n, 2*n))[::-1]]+[tuple(range(n))[::-1], tuple(range(n, 2*n))]+[(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[(i, (i+1) % n, n+(i+1) % n, n+i)[::-1] for i in range(n)], 'grey'); A.tube([(s*(x+.01), y, z) for x, y in q[1:-2]], .07, 5, 'grey')
        for z0, z1, xs in ((-67.6, -72.0, (-3.0, -1, 1, 3.0)), (-2.0, 4.0, (-1.4, 1.4)), (-3.0, 1.6, (-3.2, 3.2))):
            for x in xs: d = 1 if z1 > z0 else -1; A.side([(z0, G0-.1), (z1, G0-.1), (z1, G0-.35), (z0+d*1.6, G0-1.0), (z0, G0-2.4)][::-d], .1, x, mat='grey')
        A.door(0, FD+.14, -2.0, 'z+', .86, 1.9); [A.box(.5, .74, .05, q*.9, 19.0, -1.98, .01, 'grey') for q in (-1, 1)]; [A.cube(.36, .6, .03, q*.9, 19.0, -1.95, 'glass') for q in (-1, 1)]; [A.box(.5, .74, .05, x, y, -67.62, .01, 'grey') for x in (-2, -1, 1, 2) for y in (19.0, 17.0)]; [A.cube(.36, .6, .03, x, y, -67.66, 'glass') for x in (-2, -1, 1, 2) for y in (19.0, 17.0)]
        g = mirror(GAL); deck_plate(A, g, G0, .1); [lines_on(A, side_(q, s), G0, h=1.05, every=1.5) for s in (1, -1) for q in ([(x-.1, z) for x, z in GAL[4:11]], )]
        for s in (1, -1):
            for z, w in ((-54.4, 1.2), (-46.6, 1.4), (-31.8, 1.2), (-27.4, 1.0)): A.box(.8, 1.3, w, s*5.4, G0+.68, z, .05, 'grey')
            for z in (-52.4, -35.8, -21.4): signal_(A, s*5.7, G0, z, s)
            hosereel(A, s*5.3, G0, -44.6, s*pi/2, .42, .65); hosereel(A, s*5.3, G0, -24.6, s*pi/2, .42, .65)


def signal_(A, x, y, z, s): signal12(A, x, y, z, s*pi/2)
def side_(q, s): q = [(s*x, z) for x, z in q]; return q if s > 0 else q[::-1]


def bridge_(out):
    B = P('Bridge'); out.append(B); B.crease = 30
    with B.at(T(XI, 0, 0)):
        for o, y0, y1, yw in ((BR, G0, G1, 23.75), (AC, G0, 24.6, 23.5)):
            m = mirror(o); B.prism(m, y0-.02, y1-.12, 'grey', top=False, bottom=False); deck_plate(B, [(x*1.03, z+(.12 if z > 0 else -.12 if z < -40 else 0)) for x, z in m], y1, .16)
            for y in (y0+.1, yw-.55, yw+.55): B.tube([(x*1.003, y, z) for x, z in m], .035, 5, 'grey', closed=True)
            for a, b in zip(m, m[1:]+m[:1]):
                l = math.dist(a, b); w = math.atan2(-(b[1]-a[1])*-1, -(b[0]-a[0])); n = max(1, round(l/1.05)); x_, z_ = (a[0]+b[0])/2, (a[1]+b[1])/2
                if abs(z_+9.5) < .6 or abs(z_+58.9) < .5: continue                              # the walls that meet her upper block
                for i in range(n):
                    t = (i+.5)/n; B.push(T(lerp(a[0], b[0], t), yw, lerp(a[1], b[1], t)) @ RY(math.atan2(b[1]-a[1], -(b[0]-a[0])))); W = min(.78, l/n-.2); B.box(W+.16, .82, .06, 0, 0, .01, .02, 'grey'); B.cube(W, .66, .03, 0, 0, .05, 'glass'); B.cube(W+.2, .05, .16, 0, .46, .07, 'grey'); B.pop()
            for i in range(2, len(o)-1): a, b = o[i], o[i+1]; [B.port(0, 0, 0, 'z+', .1) for _ in ()]
        for s in (1, -1):
            lines_on(B, side_([(x*.985, z) for x, z in BR[2:]], s), G1, h=1.05, every=1.3); lines_on(B, side_([(x*.985, z) for x, z in AC], s), 24.6, h=1.05, every=1.3)
            podkat(B, s*5.3, G1, -5.0, s*.5); podkat(B, s*5.0, 24.6, -68.0, s*(pi-.5)); esm(B, s*6.6, G1, -8.2, .4, 1.3); esm(B, s*5.8, 24.6, -61.6, .44, 1.7); esm(B, s*6.6, 24.6, -62.9, .34, 1.3)
            for x, z in ((3.6, .8), (6.0, -1.6)): pelorus(B, s*x, G1, z)
            B.lathe([(.07, 0), (.04, 4.6), (0, 4.7)], s*2.2, G1, 2.8, 'y', 7, 'rail'); B.lathe([(.07, 0), (.04, 5.6), (0, 5.7)], s*6.8, 24.6, -70.2, 'y', 7, 'rail'); B.lathe([(.07, 0), (.04, 3.6), (0, 3.7)], s*7.2, G1, -6.8, 'y', 7, 'rail'); B.ring(.55, .025, s*1.1, G1+1.2, 1.8, 'x', 22, 4, 'brass'); B.box(.24, .5, .24, s*1.1, G1+.3, 1.8, .03, 'grey')
        dome(B, 0, G1, 1.2, .72, .3, 'white', .35); B.lathe([(.1, 0), (.06, 5.4), (0, 5.4)], 0, G1, 3.1, 'y', 8, 'white'); B.box(2.2, .5, .9, 0, G1+.3, -1.4, .05, 'grey'); B.box(2.4, .5, 1.0, 0, 24.95, -70.4, .05, 'grey'); B.tube([(-2.6, G1+.9, .2), (2.6, G1+.9, .2)], .05, 6, 'grey')


def upper(out):
    A = P('Island_Upper'); out.append(A); A.crease = 32; lv = [G0, G1, 28.0, 31.0, 34.0]
    with A.at(T(XI, 0, 0)):
        R = [[(x, y, z) for x, z in mirror(UP(max(y, G1)))] for y in lv+[R1]]; A.loft(R, 'grey', caps=False)
        for y in (G1+.1, 28.0, 31.0, 34.0): A.tube([(x*1.003, y, z) for x, z in mirror(UP(y))], .035, 5, 'grey', closed=True)
        # the roof: high over her command decks, a step lower abaft her funnel
        h = [(q[0], q[1]) for q in UP(R0)]; fore = [(4.45, -49.4), (4.45, -13.2), (3.6, -12.6)]; A.prism(mirror(fore), R1-.05, R0-.1, 'grey', top=False, bottom=False); deck_plate(A, mirror(fore), R0, .12); aft = [(4.0, -61.6), (4.45, -61.2), (4.45, -49.38)]; deck_plate(A, mirror(aft), R1, .12)
        for s in (1, -1): lines_on(A, side_([(4.3, -47.6), (4.3, -13.4), (3.5, -12.8)], s), R0, every=1.4); lines_on(A, side_([(3.9, -61.4), (4.3, -61.0), (4.3, -49.8)], s), R1, every=1.4); sd = 'x+' if s > 0 else 'x-'
        # her four arrays: ahead and astern, one to port forward, one to starboard aft
        a, b = UP(30.2)[-1], UP(30.2)[-1]; lean = math.atan2(2.6, 11); array_(A, T(0, 30.4, -11.3) @ RX(-lean), 5.6, 6.2); array_(A, T(0, 30.4, -63.5) @ RY(pi) @ RX(-lean*1.3), 5.6, 6.2)
        array_(A, T(4.66, 30.3, -19.3) @ RY(pi/2) @ RX(-.03), 5.0, 6.2); array_(A, T(-4.66, 30.3, -55.4) @ RY(-pi/2) @ RX(-.03), 5.0, 6.2)
        for s in (1, -1):
            sd = 'x+' if s > 0 else 'x-'; X = lambda y: lerp(4.75, 4.45, (y-G1)/11)
            # the great louvred intakes of her boiler rooms under their canted awning, the slits over them
            for z in (-47.4, -43.8, -40.2): louvres(A, s*X(24.4), 24.3, z, 3.3, 4.2, s, 15)
            A.add([(s*4.7, 27.9, -49.4), (s*4.7, 27.9, -38.4), (s*6.1, 26.9, -38.4), (s*6.1, 26.9, -49.4)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); A.tube([(s*4.7, 27.9, -49.4), (s*6.1, 26.9, -49.4), (s*6.1, 26.9, -38.4), (s*4.7, 27.9, -38.4)], .06, 6, 'grey'); [A.rod((s*6.0, 26.9, z), (s*4.62, 25.9, z), .05, 5, 'grey') for z in (-49.2, -43.9, -38.6)]
            for y in (28.6, 34.1): [louvres(A, s*X(y), y, z, 2.6, .7, s, 4) for z in (-46.9, -43.9, -40.9)]
            # what hangs on her walls: trunks, ladders, doors, cable runs
            for z, y0, y1, r in ((-37.4, G0, 35.6, .16), (-36.9, G0, 35.6, .09), (-51.2, G0, 34.8, .14), (-52.0, 26, 34.8, .08), (-34.4, G0, 30.0, .1), (-14.6, 25.4, 35.8, .08)): A.tube([(s*(X(y)+.12), y, z) for y in (y0, (y0+y1)/2, y1)], r, 8, 'grey')
            for z in (-50.4, -35.6): A.rungs(s*4.75, G0+.3, 34.8, z, sd, .42, .33, .14) if s > 0 or z < -40 else None
            for z in (-53.4, -36.2, -22.9 if s > 0 else -20.0): A.door(s*4.75, G0+.14, z, sd, .8, 1.8)
            for z, y in ((-50.0, 31.2), (-37.9, 32.4), (-35.2, 27.2)) if s > 0 else ((-37.9, 32.4), (-21.0, 31.0), (-15.6, 28.4), (-15.6, 33.0)): A.box(.35, .9, 1.1, s*(X(y)+.14), y, z, .04, 'grey')
            # the tower of stages amid her side: her listening gear in its drums, the flat white dishes, a gallery round each
            for y, za, zb, w in ((26.2, -33.4, -24.0, 2.4), (30.6, -33.0, -24.6, 2.2), (34.2, -32.2, -25.4, 1.6)):
                q = [(4.4, za), (4.6+w, za+.7), (4.6+w, zb-.7), (4.4, zb)]; e = side_(q, s); A.prism(e, y-.12, y-.002, 'grey', top=False); A.prism(e, y-.002, y, 'deck', bottom=False); lines_on(A, e, y, h=1.0, every=1.2); [A.beam((s*(4.6+w-.2), y-.1, z), (s*4.6, y-1.5, z), .08, .24, 'grey') for z in (za+1.0, (za+zb)/2, zb-1.0)]
            for y, zz in ((26.2, (-32.4, -31.2, -26.4, -25.4)), (30.6, (-32.0, -30.8, -26.6, -25.6))): [esm(A, s*6.2, y, z, .5, 1.6) for z in zz]
            for y, z, r in ((28.9, -30.2, .62), (28.9, -27.6, .62), (33.0, -30.0, .7), (33.0, -27.4, .7), (35.7, -28.8, .72)): A.box(.5, 1.0, 1.0, s*4.9, y, z, .08, 'grey'); dish_flat(A, s*5.25, y, z, r, s)
            A.box(1.3, 1.0, 2.4, s*5.3, 27.0, -28.8, .08, 'grey'); A.box(1.0, .9, 2.0, s*5.2, 31.2, -28.8, .08, 'grey')
            # the domes of her satellite sets on their corner brackets
            x, z = s*6.0, (-59.0 if s > 0 else -13.6); y = 31.2; A.lathe([(.3, -1.4), (1.15, -.1), (1.2, 0), (0, 0)], x, y, z, 'y', 28, 'grey'); A.beam((s*4.5, y-.6, z), (x, y-.3, z), .5, .5, 'grey'); dome(A, x, y, z, 1.12, .9, 'white', .3); q = ring_of(x, z, 1.7, 0, 2*pi, 20)[:20]; A.prism(q, y-1.5, y-1.42, 'grey'); lines_on(A, q+q[:1], y-1.42, h=.9, every=1.0)
        # on the roof forward: a dish aerial, lockers, the direction finders
        A.box(4.6, 1.1, 2.4, 0, R0+.55, -15.4, .1, 'grey'); A.box(3.4, .9, 1.6, 0, R0+1.5, -15.4, .1, 'grey'); lattice_dish(A, 0, R0+1.95, -15.4, 0); [A.box(1.2, 1.1, 1.8, s*2.8, R0+.55, -24.0, .06, 'grey') for s in (1, -1)]; [A.box(1.5, 1.4, 2.2, s*2.4, R0+.7, -35.6, .08, 'grey') for s in (1, -1)]; [esm(A, s*3.6, R0, z, .36, 1.3) for s in (1, -1) for z in (-17.6, -25.8, -37.0)]
        lattice_dish(A, 0, R1+1.6, -52.6, pi); A.box(2.6, 1.6, 2.2, 0, R1+.8, -52.6, .1, 'grey'); [A.box(1.1, 1.2, 1.6, s*3.0, R1+.6, -56.4, .06, 'grey') for s in (1, -1)]; [A.lathe([(.08, 0), (.045, 8.6), (0, 8.7)], s*3.9, R1, z, 'y', 7, 'rail') for s in (1, -1) for z in (-54.4, -60.6)]; hatch(A, 0, R1, -58.4, 1.0, 1.3); [fungo(A, s*1.8, R1, -59.8, .3, .8) for s in (1, -1)]


def sight(A, x, y, z, a, k=1.0):
    """An optical sight on its post: a round foot, the column, a twin-eyed box in its yoke."""
    A.push(T(x, y, z) @ RY(a)); A.lathe([(.42*k, 0), (.42*k, .06), (.2*k, .14), (.17*k, .95*k), (.3*k, 1.05*k), (.3*k, 1.12*k), (0, 1.12*k)], ax='y', seg=20, mat='grey'); [A.box(.07, .5*k, .34*k, q*.4*k, 1.4*k, 0, .02, 'grey') for q in (-1, 1)]
    A.box(.7*k, .46*k, .7*k, 0, 1.46*k, .04, .06, 'grey'); [A.lathe([(.15*k, 0), (.15*k, .16), (.12*k, .16), (.12*k, .1), (0, .1)], q*.18*k, 1.48*k, .36*k, 'z', 18, 'dark') for q in (-1, 1)]; A.box(.2*k, .12*k, .3*k, 0, 1.76*k, -.05, .02, 'grey'); A.pop()


def flood(A, x, y, z, s):
    """A floodlight under an eave, turned down on her deck."""
    A.push(T(x, y, z) @ RY(s*pi/2) @ RX(.7)); A.box(.34, .24, .16, 0, 0, .1, .03, 'grey'); A.cube(.27, .17, .02, 0, 0, .185, 'white'); A.cube(.05, .3, .05, 0, .12, 0, 'rail'); A.pop()


def ledge(A, pts, y, s, brk=(), h=1.0, drop=1.1, ends=True):
    """A gallery on brackets along her wall: its outline (x, z) out from her middle line, aft to forward; `brk` where the brackets are."""
    e = side_(pts, s); A.prism(e, y-.14, y-.002, 'grey', top=False); A.prism(e, y-.002, y, 'deck', bottom=False); A.tube([(x, y-.05, z) for x, z in e], .035, 5, 'grey'); lines_on(A, side_([(x-.06, z) for x, z in pts], s), y, h=h, every=1.2)
    w = max(x for x, _ in pts)
    for z in brk: A.beam((s*(w-.25), y-.12, z), (s*4.62, y-drop, z), .08, .2, 'grey'); A.beam((s*4.6, y-.2, z), (s*(w-.2), y-.2, z), .08, .14, 'grey')


def island_walks(out):
    """What her crew walk on and work at up the sides of her island: galleries, stairs, sights, lamps, aerials, the pipes along her walls."""
    A = P('Island_Walks'); out.append(A); X = lambda y: lerp(4.75, 4.45, (y-G1)/11)
    with A.at(T(XI, 0, 0)):
        for s in (1, -1):
            sd = 'x+' if s > 0 else 'x-'
            # from the roof of her bridge aft along her wall, on posts off the gallery under it
            y = G1-.03; ledge(A, [(4.6, -22.8), (6.7, -22.4), (7.5, -20.6), (7.75, -12.0), (7.75, -7.5)], y, s)
            for x, z in ((6.6, -21.9), (7.45, -17.6), (7.55, -13.4)): pillar(A, s*x, G0, y-.12, z, .08)
            for z in (-21.0, -17.6, -14.2, -11.0): A.beam((s*4.6, y-.24, z), (s*(7.4 if z > -20.7 else 6.9), y-.24, z), .1, .2, 'grey')
            # under it: a look-out's booth, its windows all round; the lockers of her signalmen
            A.box(1.9, 2.3, 2.6, s*6.05, G0+1.17, -14.9, .06, 'grey'); [A.box(.05, .7, .66, s*7.01, G0+1.62, z, .02, 'grey') for z in (-15.75, -14.9, -14.05)]; [A.cube(.03, .56, .52, s*7.045, G0+1.62, z, 'glass') for z in (-15.75, -14.9, -14.05)]
            for q in (-1, 1): [A.box(.6, .7, .05, s*x, G0+1.62, -14.9+q*1.31, .02, 'grey') for x in (5.6, 6.4)]; [A.cube(.46, .56, .03, s*x, G0+1.62, -14.9+q*1.345, 'glass') for x in (5.6, 6.4)]
            A.box(.5, .9, 1.5, s*5.1, G0+.48, -18.4, .04, 'grey'); A.box(.5, .7, 1.1, s*5.1, G0+.38, -10.9, .04, 'grey'); sight(A, s*7.0, G0, -18.9, s*pi/2, .9)
            # on it
            sight(A, s*6.7, y, -19.6, s*1.3, 1.1); sight(A, s*7.0, y, -10.6, s*1.0, 1.1); dome(A, s*6.5, y, -14.6, .62, .34, 'white', .5); A.box(.55, .8, 1.6, s*5.15, y+.42, -17.4, .04, 'grey'); hosereel(A, s*5.05, y, -21.4, s*pi/2, .36, .55); esm(A, s*7.1, y, -16.9, .3, 1.1)
            A.stairs((s*6.0, G0+.02, -27.5), (s*6.0, y, -22.9), .66); A.stairs((s*5.15, y, -15.6), (s*5.15, 26.7, -12.7), .6)
            # a narrow gallery across the foot of her forward array
            f = [(4.62, -13.0), (5.7, -13.0), (5.7, -10.7), (4.3, -9.35), (.02, -9.35)]; y = 26.7; e = side_(f, s); A.prism(e+[(0, -11.0)] if s > 0 else [(0, -11.0)]+e, y-.12, y-.002, 'grey', top=False); A.prism(e+[(0, -11.0)] if s > 0 else [(0, -11.0)]+e, y-.002, y, 'deck', bottom=False)
            lines_on(A, side_([(5.64, -11.9), (5.64, -10.73), (4.27, -9.41), (.02, -9.41)], s), y, h=1.0, every=1.2); [A.beam((s*x, y-.1, -9.5), (s*x, y-1.2, -10.35), .08, .2, 'grey') for x in (1.2, 3.4)]
            # one under the array on her side; one amid the wall that has none, its doors and lamps
            za, zb = (-22.4, -16.0) if s > 0 else (-58.5, -52.3); ledge(A, [(4.6, za), (5.6, za+.3), (5.6, zb-.3), (4.6, zb)], 26.75, s, (za+.8, (za+zb)/2, zb-.8), .95, .9)
            za, zb = (-57.0, -50.9) if s > 0 else (-22.9, -15.7); y = 28.5; ledge(A, [(4.55, za), (6.5, za+.6), (6.5, zb-.6), (4.55, zb)], y, s, (za+1.0, (za+zb)/2, zb-1.0), 1.0, 1.5)
            zm = (za+zb)/2; A.door(s*X(29.4), y+.14, zm-1.6, sd, .8, 1.8); signal_(A, s*6.05, y, zb-1.5, s); [esm(A, s*6.05, y, z, .36, 1.3) for z in (za+.95, za+1.8)]; A.box(.5, 1.0, 1.5, s*4.95, y+.52, zm+1.1, .04, 'grey'); sight(A, s*5.95, y, zm+.2, s*pi/2, .9)
            A.rungs(s*X(26.6), G1 if s < 0 else 24.7, y+1.0, zb-.5, sd, .42, .33, .14); A.rungs(s*X(33), y+.1, R0-1.4 if s < 0 else R1-.1, zm+1.9 if s > 0 else zm+2.6, sd, .42, .33, .14)
            # abaft: from the roof of her flying control forward, with the great white drums on its after end
            y = 24.57; ledge(A, [(4.6, -61.0), (7.35, -60.6), (7.0, -56.0), (6.2, -52.6), (4.6, -52.2)], y, s); [pillar(A, s*x, G0, y-.12, z, .08) for x, z in ((6.6, -57.0), (6.0, -53.4))]; [A.beam((s*4.6, y-.24, z), (s*w, y-.24, z), .1, .2, 'grey') for z, w in ((-59.6, 7.0), (-56.4, 6.8), (-53.4, 6.0))]
            A.lathe([(.7, 0), (.7, .28), (.82, .34), (.82, 1.7), (.74, 1.95), (.5, 2.1), (0, 2.16)], s*2.7, 24.6, -71.0, 'y', 30, 'white'); A.ring(.83, .025, s*2.7, 25.6, -71.0, 'y', 30, 5, 'grey'); sight(A, s*6.3, y, -58.2, s*1.8, 1.05); esm(A, s*5.4, y, -54.4, .34, 1.2)
            A.stairs((s*5.5, G0+.02, -48.4), (s*5.5, y, -52.3), .66)
            # small windows high in her walls, with their eyebrows
            for y, zz in ((25.9, (-60.0, -56.4, -34.8, -12.4)), (31.7, (-59.6, -58.8, -54.2, -53.4) if s > 0 else (-22.4, -21.6, -16.0, -15.2)), (33.6, (-56.4, -34.8, -23.2, -22.6)), (29.9, (-36.0, -23.4))):
                for z in zz: A.box(.06, .6, .46, s*(X(y)+.02), y, z, .015, 'grey'); A.cube(.03, .46, .33, s*(X(y)+.055), y, z, 'glass'); A.cube(.13, .035, .48, s*(X(y)+.07), y+.34, z, 'grey')
            # her washing-down pipe, its sprays; cable trays; floodlights under the edge of her roof
            for y, z0, z1 in (((29.7, -61.0, -34.2), (34.9, -60.4, -13.6)) if s > 0 else ((29.7, -51.0, -34.2), (34.9, -60.4, -13.6))):
                A.tube([(s*(X(y)+.17), y, z0), (s*(X(y)+.17), y, z1)], .045, 6, 'grey'); n = int((z1-z0)/2.6); [A.lathe([(.05, 0), (.05, .1), (.09, .13), (0, .14)], s*(X(y)+.17), y+.03, z0+(z1-z0)*(i+.5)/n, 'y', 8, 'dark') for i in range(n)]; [A.box(.16, .08, .06, s*(X(y)+.08), y, z0+(z1-z0)*(i+.1)/n, .01, 'grey') for i in range(n+1)]
            [flood(A, s*(X(35.6)+.16), 35.55, z, s) for z in (-46.6, -36.2, -22.6, -14.4)]; [flood(A, s*(X(34.4)+.16), 34.5, z, s) for z in (-59.4, -52.4)]; [flood(A, s*4.72, 21.2, z, s) for z in (-58.4, -40.6, -21.0)]
            for z, y0, y1 in ((-24.0, 31.4, 35.6), (-23.6, G0, 26.0), (-33.9, 31.4, 35.6)): A.box(.1, y1-y0, .3, s*(X((y0+y1)/2)+.1), (y0+y1)/2, z, .02, 'grey'); [A.cube(.12, .05, .36, s*(X((y0+y1)/2)+.11), lerp(y0, y1, k/5), z, 'grey') for k in range(1, 5)]
            # a second, smaller air intake forward of the great ones, under an awning of its own
            louvres(A, s*X(24.1), 23.9, -36.0, 1.6, 3.0, s, 11); A.add([(s*4.7, 26.1, -37.0), (s*4.7, 26.1, -35.0), (s*5.7, 25.5, -35.0), (s*5.7, 25.5, -37.0)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); [A.rod((s*5.65, 25.5, z), (s*4.65, 24.8, z), .04, 5, 'grey') for z in (-36.9, -35.1)]
            # yards sprung out from the corners of her roof, whips along its edge, signal halyards down to the flag lockers
            arm(A, (s*4.2, 35.7, -13.2), s*.75, 4.4, .7); arm(A, (s*3.9, 34.5, -61.2), s*2.5, 3.8, .6)
            for x, y, z, h in ((4.2, R0, -21.6, 5.2), (4.2, R0, -33.0, 7.4), (4.2, R1, -50.6, 6.4), (3.6, R1, -57.6, 5.0)): whip9(A, s*x, y+.14, z, h)
            for x, z, h in ((7.8, -7.0, 4.4), (6.75, -30.0, 5.6), (6.35, -40.0, 5.6), (7.9, -63.0, 5.0)): A.beam((s*(x-.35), G0+.9, z), (s*(x+.1), G0+.9, z), .1, .1, 'grey'); A.lathe([(.07, 0), (.05, .5), (.03, h*.6), (.012, h), (0, h)], s*(x+.1), G0+.8, z, 'y', 7, 'rail')
            for i in range(4): A.rod((s*(5.3+.16*i), 42.9-.2*i, -50.6), (s*(5.3+.16*i), G0+1.0, -50.6), .012, 4, 'dark')
            flagbag(A, s*5.6, G0, -50.6, 1.5)
            # steam and exhaust pipes, vents on her roofs
            [fungo(A, s*x, y+.1, z, r, h) for x, y, z, r, h in ((3.4, R0, -20.0, .3, .8), (1.6, R0, -20.6, .24, .7), (3.5, R0, -31.6, .34, .9), (2.6, R1, -61.0, .24, .6), (3.1, R1, -51.0, .3, .8))]
            for i in range(3): A.tube([(s*(1.5+.5*i), R0, -12.9-.2*i), (s*(1.5+.5*i), R0+1.2+.3*i, -12.9-.2*i), (s*(1.5+.5*i), R0+1.4+.3*i, -12.6-.2*i)], .07, 7, 'grey')


def lattice_dish(A, x, y, z, a):
    with A.at(T(x, y, z) @ RY(a)):
        A.lathe([(.6, 0), (.6, .12), (.34, .3), (.3, 1.1), (0, 1.1)], ax='y', seg=24, mat='grey'); R = [[(2.3*math.sin(u), 1.9+v, .5-1.7*math.cos(u)*.5+.25*v*v) for u in [lerp(-1.2, 1.2, i/16) for i in range(17)]] for v in (-.8, -.48, -.16, .16, .48, .8)]
        for r in R: A.tube(r, .035, 5, 'grey')
        for i in range(17): A.tube([r[i] for r in R], .022, 4, 'grey')
        A.beam((0, 1.0, -.2), (0, 1.3, 1.5), .1, .1, 'grey'); A.box(.3, .3, .4, 0, 1.45, 1.6, .04, 'dark'); [A.rod((q*1.4, 1.5, -.05), (0, .9, -.1), .05, 5, 'grey') for q in (-1, 1)]


def drum(out):
    A = P('Island_Mast'); out.append(A); z = -28.3
    with A.at(T(XI, 0, 0)):
        A.lathe([(2.7, R0), (2.7, R0+.12), (2.15, R0+.3), (2.05, 40.4), (2.05, 40.5)], 0, 0, z, 'y', 48, 'grey'); [A.ring(2.09, .035, 0, y, z, 'y', 48, 5, 'grey') for y in (37.8, 39.2)]
        A.lathe([(2.05, 40.5), (3.7, 41.55), (4.2, 41.75), (4.3, 41.85), (4.3, 41.95)], 0, 0, z, 'y', 64, 'grey'); [A.beam((2.0*math.sin(t), 40.2, z+2.0*math.cos(t)), (4.0*math.sin(t), 41.6, z+4.0*math.cos(t)), .1, .4, 'grey') for t in [2*pi*k/12 for k in range(12)]]
        A.lathe([(4.24, 41.95), (4.24, 45.0), (4.27, 45.02), (4.27, 45.12), (4.24, 45.14), (4.24, 48.1), (4.3, 48.14), (4.3, 48.24)], 0, 0, z, 'y', 72, 'white'); [A.cube(.03, 6.1, .02, 4.245*math.sin(t), 45.02, z+4.245*math.cos(t), 'grey', RY(t)) for t in [2*pi*k/16 for k in range(16)]]
        q = [(4.28*math.sin(t), z+4.28*math.cos(t)) for t in [2*pi*k/48 for k in range(48)]]; A.prism(q, 48.22, 48.26, 'deck', bottom=False); lines_on(A, [(x*.97, z+(b-z)*.97) for x, b in q[::3]]+[(q[0][0]*.97, z+(q[0][1]-z)*.97)], 48.26, h=.95, every=1.4)
        # her air search set: two flat lattices back to back on a pillar
        A.lathe([(.95, 48.26), (.95, 48.4), (.6, 48.7), (.5, 50.4), (.75, 50.6), (.75, 50.8), (0, 50.8)], 0, 0, z, 'y', 28, 'dark')
        with A.at(T(0, 52.4, z) @ RY(.7)):
            A.box(1.0, 1.6, .7, 0, -.7, 0, .08, 'dark')
            for q, lean in ((1, .42), (-1, .3)):
                with A.at(RY(0 if q > 0 else pi) @ T(0, .1, .72) @ RX(-lean)):
                    A.box(3.7, 2.6, .16, 0, 0, 0, .03, 'dark'); [A.cube(3.6, .035, .05, 0, -1.2+2.4*k/15, .1, 'grey') for k in range(16)]; [A.cube(.05, 2.5, .04, -1.75+3.5*k/11, 0, .09, 'dark') for k in range(12)]; [A.beam((u, v, -.05), (u*.4, v*.3-.2, -.7), .08, .08, 'dark') for u in (-1.5, 1.5) for v in (-1, 1)]
            A.beam((-1.5, 1.5, 0), (1.5, 1.5, 0), .1, .08, 'dark'); [A.lathe([(.06, 0), (.06, .5), (0, .55)], x, 1.5, 0, 'y', 8, 'dark') for x in (-1.5, 0, 1.5)]
        for t in (.78, 2.36, 3.93, 5.5): arm(A, (4.0*math.sin(t), 48.3, z+4.0*math.cos(t)), t, 3.4, 1.9)
        # the two domes at the drum's foot, the yards from its pedestal, her signal halyards
        for zc in (-21.6, -34.4): dome(A, 1.5, R0, zc, 1.42, 2.1, 'white', .7)
        for s in (1, -1):
            A.beam((s*1.9, 40.0, z), (s*5.2, 40.0, z), .7, .22, 'grey'); [esm(A, s*x, 39.2 if x > 4.5 else 40.1, z+e, .4, 1.6) for x, e in ((4.9, 0),)]; [esm(A, s*3.6, 40.1, z+e, .34, 1.2) for e in (-.0,)]
            arm(A, (s*1.8, 37.4, -24.6), s*1.15, 7.6, 1.5)


def arm(A, a, t, l, rise):
    """A lattice yard sprung out at bearing t, its aerials along it."""
    d = Vector((math.sin(t), 0, math.cos(t))); a = Vector(a); e = a+d*l+Vector((0, rise, 0)); lo = a-Vector((0, 1.0, 0)); A.tube([a, e], .07, 6, 'grey'); A.tube([lo, e], .07, 6, 'grey'); n = max(3, round(l/1.1))
    for i in range(n): u, w = i/n, (i+.5)/n; A.rod(lo.lerp(e, u), a.lerp(e, w), .035, 5, 'grey'); A.rod(a.lerp(e, w), lo.lerp(e, (i+1)/n), .035, 5, 'grey')
    for u in (.55, .8, 1.0): p_ = a.lerp(e, u); A.lathe([(.05, 0), (.05, .5), (.2, .6), (.28, .95), (0, .95)] if u != .8 else [(.12, 0), (.12, 1.0), (0, 1.05)], *p_, 'y', 9, 'dark')


def funnel(out):
    A = P('Funnel'); out.append(A); N = 64; zc = -43.7
    with A.at(T(XI, 0, 0)):
        def ring(y, k=0.0, d=0.0): return [(q*(3.75+k), y, zc+d+w*(5.45+k)) for q, w in [(math.copysign(abs(math.sin(t))**.72, math.sin(t)), math.copysign(abs(math.cos(t))**.72, math.cos(t))) for t in [2*pi*i/N for i in range(N)]]]
        top = lambda q: 41.35-.045*(zc+5.45-q); r0 = ring(R1-.1, .12); r1 = ring(R1+2.4, .1); r2 = [(x, top(z)-.5, z) for x, _, z in ring(0)]; A.loft([r0, r1, [(lerp(a[0], b[0], .5), lerp(a[1], b[1], .5), lerp(a[2], b[2], .5)) for a, b in zip(r1, r2)], r2], 'grey', caps=False)
        r3 = [(x*1.025, top(z)-.44, zc+(z-zc)*1.02) for x, _, z in r2]; r4 = [(x*1.025, top(z), zc+(z-zc)*1.02) for x, _, z in r2]; r5 = [(x*.93, y, zc+(z-zc)*.95) for x, y, z in r4]; r6 = [(x*.93, y-1.6, z/1*1) for (x, y, z) in [(a/.93, b, c) for a, b, c in r5]]; A.loft([r2, r3, r4, r5, r6], 'black', caps=False); A.prism([(x, z) for x, _, z in r6], 39.0, 39.05, 'black', bottom=False)
        for y in (R1+1.0, R1+2.4, R1+3.8): A.tube([(x*1.004, y, zc+(z-zc)*1.004) for x, _, z in ring(y, .1 if y < R1+2.5 else .05)], .035, 5, 'grey', closed=True)
        for x in (-1.8, 0, 1.8): A.tube([(x, top(zc-5)-.3, zc-4.9), (x, top(zc+5)-.3, zc+4.9)], .05, 5, 'black')
        for z in (-47.4, -43.7, -40.0): A.tube([(-3.4, top(z)-.3, z), (3.4, top(z)-.3, z)], .05, 5, 'black')
        for s in (1, -1): A.rungs(s*3.82, R1+.3, 40.6, -45.4, 'x+' if s > 0 else 'x-', .42, .33, .14); louvres(A, s*3.86, R1+1.7, -42.0, 2.6, 1.0, s, 5); [A.tube([(s*(3.86+.0), R1, z), (s*3.86, 40.4, z)], .11, 8, 'grey') for z in (-47.6, -39.6)]
        for x in (-1.6, -.8, .8, 1.6): A.tube([(x, R1, zc-5.75), (x, 41.6, zc-5.75)], .16, 9, 'grey'); A.lathe([(.24, 0), (.24, .16), (0, .16)], x, 41.6, zc-5.75, 'y', 12, 'dark')
        # the lattice mast on its after end
        zm = -50.6
        for q, w in ((-.7, 0), (.7, 0), (0, -1.2)): A.tube([(q, R1, zm+w), (q*.3, 45.4, zm+w*.3)], .09, 7, 'grey')
        for k in range(7): y = R1+1.4*k; f_ = lambda y: lerp(1, .3, (y-R1)/10.3); c = [(-.7*f_(y), y, zm), (.7*f_(y), y, zm), (0, y, zm-1.2*f_(y))]; d_ = [(-.7*f_(y+1.4), y+1.4, zm), (.7*f_(y+1.4), y+1.4, zm), (0, y+1.4, zm-1.2*f_(y+1.4))]; [A.rod(c[i], c[(i+1) % 3], .04, 5, 'grey') for i in range(3)]; [A.rod(c[i], d_[(i+1) % 3], .03, 5, 'grey') for i in range(3)]
        for s in (1, -1): arm(A, (s*.4, 41.6, zm), s*pi/2, 6.2, 1.4); arm(A, (s*.3, 38.6, zm-.4), s*2.0, 3.6, .6)
        A.lathe([(.14, 45.3), (.08, 48.6), (0, 48.7)], 0, 0, zm-.2, 'y', 8, 'grey'); A.beam((-1.2, 46.2, zm-.2), (1.2, 46.2, zm-.2), .1, .1, 'grey')


PARTS = [openings, underwater, flight_deck, fore_sponsons, aft_sponsons, galleries, island_sponson, on_side, stern_gear, island_low, bridge_, upper, island_walks, drum, funnel]
