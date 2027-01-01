"""The Mark 41 vertical launcher as it is seen: what stands on deck over its cells. One module, two rows of four lids hinged at their
outer edges with the long plain uptake lid between, and (vls32.py) four modules in one coaming as the Arleigh Burkes have forward. Off a
Navy photograph of USS San Jacinto's, one of a Norwegian frigate's single module and two of Arleigh Burkes'. Deck furniture only, for the
game: the lids are shut plain slabs and there is nothing under them."""
from mountkit import *
import mountkit as U
from bofors import cub, X, Y, Z
MX, MY, PX, HW = 3.43, 2.06, .80, .376; Y0, Y1 = .155, .825                                                                          # a module; from lid to lid along a row, half a lid's width; a lid's free edge and its hinged one
def spec(nx, ny, zt, view, name, ortho): return dict(name=name, category='Missile launcher', caliber_mm=635, bore_length_m=0, barrel_count=8*nx*ny, spacing=PX, trunnion=(0, 0, zt), muzzle=0, recoil=0, elev=(0, 0), traverse=(0, 0), view=view, centre=(0, -.1, .15), ortho=ortho, side=(0, 0, .5), hero=(-3.5, 4.6, 2.9), hero2=(3.6, 4.7, 1.7), rear=(-4.0, -4.3, 2.2), show=0, check_elev=False, clear_r=0, gap=.004, mz=.5)
SPEC = spec(1, 1, .42, 1.22, 'Mark 41 vertical launcher, one module of eight', 5.4)
def bolt(p, at, n, r=.012, mat='paint'): U.LOD or p.rivet(V(at)+V(n).normalized()*.002, n, r*1.1)
def hexb(p, at, n, r=.020, h=.018, washer=True):
    if U.LOD: return
    n = V(n).normalized(); p.lathe([(r, -.001), (r, h), (0, h)], V(at)+n*(.005 if washer else 0), n, 6); washer and p.lathe([(r*1.7, -.001), (r*1.7, .006), (0, .006)], at, n, 10)
def loop(x0, x1, y0, y1, r, k):
    """A rectangle with its corners turned on a radius."""
    return [(cx+r*math.cos(a), cy+r*math.sin(a)) for cx, cy, a0 in ((x1-r, y1-r, 0), (x0+r, y1-r, pi/2), (x0+r, y0+r, pi), (x1-r, y0+r, 3*pi/2)) for a in [a0+pi/2*i/k for i in range(k+1)]]
def slab(p, x0, x1, y0, y1, rings, r, mat='paint', k=3):
    """Rings of (inset, height) round a rounded rectangle, shut above and below."""
    k = k if not U.LOD else 1; L = [[V((x, y, z)) for x, y in loop(x0+i, x1-i, y0+i, y1-i, max(.004, r-i), k)] for i, z in rings]; n = len(L[0]); F = [(a*n+j, a*n+(j+1) % n, a*n+n+(j+1) % n, a*n+n+j) for a in range(len(L)-1) for j in range(n)]
    p.add([v for l in L for v in l], F+([tuple((len(L)-1)*n+j for j in range(n)), tuple(range(n))[::-1]]), mat)
def prism(p, x0, x1, pts, mat='paint'): p.plate([V((x1, y, z)) for y, z in pts], X, x1-x0, mat)
def lid(h, g, cx, my, s, zt, full):
    """One cell's lid on its seal, its gritted tread, the hinge with its spring housing. s: which row, hinged away from the uptake."""
    hi = not U.LOD; yy = lambda y: my+s*y; a, b = sorted((yy(Y0), yy(Y1))); x0, x1 = cx-HW, cx+HW; zl = zt+.094
    hi and slab(g, x0+.022, x1-.022, a+.022, b-.022, [(0, zt-.002), (0, zt+.020)], .05, 'dark', k=2)
    slab(g, x0, x1, a, b, [(.014, zt+.014), (0, zt+.022), (0, zl-.020), (.006, zl-.006), (.020, zl)] if hi else [(0, zt), (0, zl-.01), (.012, zl)], .062)
    T = [(x0+.055, yy(Y0+.055+.05)), (x0+.105, yy(Y0+.055)), (x1-.105, yy(Y0+.055)), (x1-.055, yy(Y0+.105)), (x1-.055, yy(Y1-.22)), (x1-.125, yy(Y1-.135)), (x0+.125, yy(Y1-.135)), (x0+.055, yy(Y1-.22))][::s]; g.plate([V((x, y, zl+.005)) for x, y in T], Z, .009, 'tread')
    # the hinge: a lug either side on the lid, arms back to the shaft, the housing of the spring that throws it open
    ya, za = Y1+.098, zt+.082; L = cx
    for e in (-1, 1):
        c = L+e*.245; w = .050 if full else .043; A = [(yy(y), zt+z) for y, z in ((Y1-.105, .080), (Y1-.105, .122), (Y1-.030, .132), (ya-.01, .142), (ya+.040, .122), (ya+.052, .082), (ya+.034, .040), (ya-.030, .034), (Y1+.008, .056), (Y1+.008, .080))]; prism(g, c-w, c+w, A)
        if hi: cub(g, (c-w-.016, yy(Y1-.118), zl-.002), (c+w+.016, yy(Y1-.040), zl+.018), c=.005); [bolt(g, (c+d, yy(Y1-.080), zl+.018), Z, .009) for d in (-.045, .045)]
        if e > 0 or not full: prism(h, c-e*.072-.016, c-e*.072+.016, [(yy(y), zt+z) for y, z in ((ya-.062, -.002), (ya+.075, -.002), (ya+.045, .105), (ya-.040, .105))])
        o = V((c+e*(w), yy(ya), za)); h.lathe([(0, 0), (.043, 0), (.043, .012), (.036, .018), (0, .018)], o, (e, 0, 0), U.sg(14)); hi and h.box((.044, .044, .020), frame(o+X*e*.017, X*e, (0, .5, 1)), 'gun', c=.004)
    if full: C = [(ya-.072, -.002), (ya+.092, -.002), (ya+.092, .030), (ya+.066, .100), (ya+.032, .134), (ya-.020, .142), (ya-.056, .124), (ya-.072, .090)]; prism(h, L-.190, L+.150, [(yy(y), zt+z) for y, z in C]); hi and [h.bar([V((L+d-.011, yy(y), zt+z)) for y, z in C[1:]], lambda i, C=C: V((0, s*(C[i+1][0]-ya+.005), C[i+1][1]-.07)), .022, .007) for d in (-.17, .13)]
    else: h.lathe([(0, -.150), (.040, -.150), (.040, -.10), (.047, -.097), (.047, .060), (.052, .063), (.052, .085), (.040, .088), (.040, .150), (0, .150)] if hi else [(0, -.15), (.046, -.15), (.046, .15), (0, .15)], (L, yy(ya), za), X, U.sg(14))
    # the dog that holds its free corner down
    if hi: d = x1+.012; cub(h, (d-.028, yy(Y0-.050), zt-.002), (d+.028, yy(Y0-.012), zt+.030), c=.004); prism(h, d-.014, d+.014, [(yy(y), zt+z) for y, z in ((Y0-.060, .020), (Y0-.010, .030), (Y0+.020, .104), (Y0+.006, .104), (Y0-.030, .052), (Y0-.060, .040))]); h.lathe([(0, -.024), (.010, -.024), (.010, .024), (0, .024)], (d, yy(Y0-.032), zt+.040), X, 6, 'gun')
def module(h, g, mx, my, zt, flip=1):
    """Eight cells: the lids either side of the uptake's, a post with an eye at each row's ends, the bolts at the corners."""
    hi = not U.LOD
    for s in (-1, 1):
        for i in range(4): lid(h, g, mx+(i-1.5)*PX, my, s, zt, s == flip)
        for e in (-1, 1):
            c = mx+e*(MX/2-.055); y = my+s*(Y0+.16); h.plate([V((c+.020, y+a, zt+b)) for a, b in ((-.034, -.002), (.034, -.002), (.034, .100), (.026, .108), (-.026, .108), (-.034, .100))], X, .040, holes=[[V((c+.020, y+.013*math.cos(t), zt+.076+.013*math.sin(t))) for t in [2*pi*k/8 for k in range(8)]]] if hi else ())
            [hexb(h, (c-e*.030+a, my+s*(MY/2-.085)+b, zt), Z, .016, .020) for a in (-.040, .040) for b in (-.040, .040)]
    slab(h, mx-2*PX+.03, mx+2*PX-.03, my-.088, my+.088, [(0, zt-.002), (0, zt+.010), (.005, zt+.015)] if hi else [(0, zt), (0, zt+.014)], .05)
    hi and [bolt(h, (mx+x, my+y, zt+.015), Z, .010) for x in [-1.48+.37*k for k in range(9)] for y in (-.070, .070)]
def placard(h, o, n, up, w=.46, t=.20):
    """The red warning beside it: three lines of white."""
    F = frame(V(o), n, up); h.box((w, t, .003), F, 'red')
    if not U.LOD: [h.box((l, .018, .0015), F @ Matrix.Translation(V((0, y, .0032))), 'white') for y, l in ((.058, .24), (.020, .34), (-.020, .30), (-.058, .36))]
def deckhouse(nx, ny, zt, skirt, S):
    """The modules in their bolted coaming, on the low house or the sloping skirt that carries it off the deck."""
    hi = not U.LOD; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', S['trunnion']); a, b = nx*MX/2, ny*MY/2; z1 = zt-.185
    for i in range(nx):
        for j in range(ny): module(h, g, (i-(nx-1)/2)*MX, (j-(ny-1)/2)*MY, zt)
    slab(h, -a, a, -b, b, [(0, z1-.02), (0, zt-.010), (.006, zt)], .010)
    for i in range(1, nx): x = (i-nx/2)*MX; h.bar([V((x, -b+.02, zt-.006)), V((x, b-.02, zt-.006))], Z, .030, .012)
    for j in range(1, ny): y = (j-ny/2)*MY; h.bar([V((-a+.02, y, zt-.006)), V((a-.02, y, zt-.006))], Z, .022, .011)
    # the coaming: plates bolted end to end round it, a round post at each corner
    for n, l, d in ((X, b, a), (-X, b, a), (Y, a, b), (-Y, a, b)):
        t = Z.cross(n); m = max(2, round(2*l/1.03)); w = (2*l-.10)/m
        for k in range(m):
            c = n*(d+.006)+t*(-l+.05+w*(k+.5)); F = frame(V((c.x, c.y, (z1+zt)/2+.004)), n, Z); h.box((w-.006, zt-z1+.016, .022), F, c=.004); [hexb(h, F @ V((u*(w/2-.13), 0, .022)), n, .017, .016) for u in (-1, 1)]; [bolt(h, F @ V((u*w*.17, -.06, .022)), n, .009) for u in (-1, 1)]
    for e in (-1, 1):
        for f in (-1, 1): base.lathe([(0, z1-.01), (.052, z1-.01), (.052, zt-.012), (.044, zt-.004), (0, zt-.004)], (e*(a+.004), f*(b+.004), 0), Z, U.sg(16))
    if skirt:                                                  # a plain sloping skirt, as on the frigate
        k = .36; slab(base, -a-k, a+k, -b-k, b+k, [(-.0, 0), (.0, .030), (k-.05, z1-.02), (k-.03, z1)], .03); base.lathe([(0, 0), (0, 0)], (0, 0, 0), Z, 3) if False else None
        q = V((0, z1-.05, k-.05)).normalized(); mid = (z1+.03)/2-.01; [placard(base, V((x, f*(b+k-(k-.05)*.5), mid))+V((0, f*q.y, q.z))*.004, (0, f*q.y, q.z), (0, -f*q.z, q.y), .44, .17) for x, f in ((.55, 1), (-.55, -1))]
        q = V((z1-.05, 0, k-.05)).normalized(); [placard(base, V((f*(a+k-(k-.05)*.5), .25*f, mid))+V((f*q.x, 0, q.z))*.004, (f*q.x, 0, q.z), (-f*q.z, 0, q.x), .44, .17) for f in (-1, 1)]
    else:                                                      # a low house with a gritted walkway round the top of it
        k = .62; slab(base, -a-k, a+k, -b-k, b+k, [(0, 0), (0, z1-.012), (.008, z1)], .035)
        for n, l, d in ((X, b+k, a), (-X, b+k, a), (Y, a, b), (-Y, a, b)): t = Z.cross(n); base.plate([n*(d+u)+t*v+Z*(z1+.005) for u, v in ((.11, -l+.07), (k-.07, -l+.07), (k-.07, l-.07), (.11, l-.07))], Z, .008, 'tread')
        placard(base, (-a*.45, b+k*.55, z1+.006), Z, (0, -1, 0), .50, .22); placard(base, (a*.45, -b-k*.55, z1+.006), Z, Y, .50, .22); placard(base, (a+k*.55, b*.35, z1+.006), Z, (-1, 0, 0), .50, .22); placard(base, (-a-k*.55, -b*.35, z1+.006), Z, X, .50, .22)
        for e in (-1, 1) if hi else ():
            base.bar([V((e*(a+k-.001), y, .02)) for y in (-b-k+.06, b+k-.06)], X*e, .035, .012); base.bar([V((x, e*(b+k-.001), .02)) for x in (-a-k+.06, a+k-.06)], Y*e, .035, .012)
            for y in [(-1+2*(i+.5)/4)*(b+k) for i in range(4)]: base.bar([V((e*(a+k-.001), y, .03)), V((e*(a+k-.001), y, z1-.03))], X*e, .030, .010)
            for x in [(-1+2*(i+.5)/6)*(a+k) for i in range(6)]: base.bar([V((x, e*(b+k-.001), .03)), V((x, e*(b+k-.001), z1-.03))], Y*e, .030, .010)
    h.dome = g.dome = base.dome = 4; C = [V(((i-(nx-1)/2)*MX+(c-1.5)*PX, (j-(ny-1)/2)*MY+s*(Y0+Y1)/2, zt+.1)) for j in range(ny) for s in (1, -1) for i in range(nx) for c in range(4)]
    return dict(apart=1, parts=[base, h, g], spec=S, trunnion=V(S['trunnion']), muzzles=C, tips=[(f'Muzzle_Tip_{i+1:02d}', m, 'Elev_Group') for i, m in enumerate(C)], soot=(40, 50))
def build(): return deckhouse(1, 1, .42, True, SPEC)
