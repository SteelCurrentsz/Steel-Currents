"""Steel Currents: Naval Battles. What the Maritime Commission's cargo ships are put together from: hatches under their tarpaulins, steam winches,
masthouses, masts with their tables and topmasts, derrick booms in their gear, big cowls, life-raft skids, boats under luffing davits, bulwarks on their
stays with freeing ports cut through them. Drawn off photographs of the Jeremiah O'Brien and the American Victory as they lie today. Metres."""
import usn as us, usn_fine as uf
from usn_std import *
from fine import put, bend, hook, block, open_boat, chocks
from pt import surf, window
M = mirror


def sweep(p, pts, R, n=20, mat='grey', flat=1.0):
    """A pipe that swells along its way: rings of radius R[i] at pts[i], square to the way."""
    P_ = [Vector(q) for q in pts]; rows = []; side_ = None
    for i, q in enumerate(P_):
        t = (P_[min(i+1, len(P_)-1)]-P_[max(i-1, 0)]).normalized(); a = side_ or (Vector((1, 0, 0)) if abs(t.x) < .9 else Vector((0, 0, 1))); a = (a-t*a.dot(t)).normalized(); side_ = a; b = t.cross(a)
        rows.append([tuple(q+a*(R[i]*math.cos(2*pi*k/n))+b*(R[i]*math.sin(2*pi*k/n)*flat)) for k in range(n)])
    p.loft(rows, mat, caps=False); return rows


def cowl(p, x, y, z, r, h, yaw=0.0, mesh=True):
    """A ventilator: its trunk stood in its coaming, bent over into a wide bell; the mouth's rolled lip, the wire guard over it on its cross, the handles it is trained by."""
    with p.at(T(x, y, z) @ RY(yaw)):
        R = r*1.62; c = h-R*.98; pts = [(0, 0, 0), (0, c*.5, 0), (0, c*.8, 0)]; rr = [r, r, r]; k = 9
        for i in range(k+1): t = i/k; a = t*pi/2*.96; e = r*1.05; pts.append((0, c*.86+e*1.35*math.sin(a), e*1.15*(1-math.cos(a)))); rr.append(lerp(r*1.0, R*.96, t**1.25))
        pts.append((0, pts[-1][1]+.01, pts[-1][2]+r*.5)); rr.append(R)
        rows = sweep(p, pts, rr, 22); m = rows[-1]; o = Vector((0, sum(v[1] for v in m)/len(m), sum(v[2] for v in m)/len(m))); p.tube(m, .035+r*.02, 6, 'grey', closed=True)
        p.loft([m, [tuple(o+(Vector(v)-o)*.93+Vector((0, 0, -.02))) for v in m], [tuple(o+(Vector(v)-o)*.7+Vector((0, 0, -r*.55))) for v in m], [tuple(o+(Vector(v)-o)*.05+Vector((0, 0, -r*.8))) for v in m]], 'dark', caps=False)
        if mesh:
            for a in (0, pi/2): p.beam(tuple(o+Vector((math.cos(a)*R, math.sin(a)*R, .0))), tuple(o-Vector((math.cos(a)*R, math.sin(a)*R, .0))), .05, .03, 'grey')
            for q in (.34, .67): p.tube([tuple(o+(Vector(v)-o)*q) for v in m[::2]], .012, 3, 'rail', closed=True)
        p.lathe([(r+.12, 0), (r+.12, .05), (r+.05, .08), (r+.05, .32), (r, .34)], ax='y', seg=22, mat='grey'); p.lathe([(r+.02, c*.8), (r+.05, c*.8+.02), (r+.05, c*.8+.1), (r+.02, c*.8+.12)], ax='y', seg=22, mat='grey')
        [p.tube([(sg*r*.98, c*.46, -.12), (sg*(r+.12), c*.46, -.12), (sg*(r+.12), c*.46, .12), (sg*r*.98, c*.46, .12)], .016, 5, 'rail') for sg in (1, -1)]


def hatch_(p, y, z0, z1, hw, h=.92, seed=1, boards=False):
    """A cargo hatch: the coaming on its bulb flange and brackets, the beams' sockets, wooden battens wedged in their cleats all round, the tarpaulin drawn over the hatch boards and sagging a little between
    them, flat steel locking bars across it. `y(x, z)`: the deck."""
    b = min(y(hw, z0), y(hw, z1), y(0, z0)); top = max(y(0, z0), y(0, z1))+h; Y = lambda z: lerp(y(0, z0), y(0, z1), (z-z0)/(z1-z0))+h
    o = [(-hw, z0), (-hw, z1), (hw, z1), (hw, z0)]; c = .28; cr = []
    for (sx, zz, a0) in ((1, z0+c, -pi/2), (1, z1-c, 0), (-1, z1-c, pi/2), (-1, z0+c, pi)):
        for i in range(5): a = a0+pi/2*i/4; cr.append((sx*(hw-c)+c*math.cos(a), zz+c*math.sin(a)))
    k = len(cr); R = lambda d, f: [(x+(d if x > 0 else -d), f(x, z), z+(d if z > (z0+z1)/2 else -d)) for x, z in cr]
    p.loft([R(0, lambda x, z: y(x, z)-.05), R(0, lambda x, z: Y(z)-.02), R(-.06, lambda x, z: Y(z))], 'grey', caps=False)
    for d, v0, v1 in ((.2, -.38, -.3), (.07, -.1, -.02)): p.loft([R(0, lambda x, z: Y(z)+v0), R(d, lambda x, z: Y(z)+v0), R(d, lambda x, z: Y(z)+v1), R(0, lambda x, z: Y(z)+v1)], 'grey', caps=False)
    n = round((z1-z0)/1.35)
    for i in range(n+1):
        z = lerp(z0+.45, z1-.45, i/n)
        for sg in (1, -1): p.front([(sg*hw, y(hw, z)-.02), (sg*(hw+.34), y(hw, z)-.02), (sg*(hw+.18), Y(z)-.4), (sg*hw, Y(z)-.4)][::sg], .035, z, mat='grey')
    m = round(2*hw/1.35)
    for i in range(m+1):
        x = lerp(-hw+.45, hw-.45, i/m)
        for zz, sg in ((z0, -1), (z1, 1)): p.side([(zz, y(x, zz)-.02), (zz+sg*.34, y(x, zz)-.02), (zz+sg*.18, Y(zz)-.4), (zz, Y(zz)-.4)][::-sg], .035, x, mat='grey')
    # the tarpaulin: over the boards, down the coaming, tucked behind the battens
    nx, nz = 14, max(12, round((z1-z0)/.55)); rnd = random.Random(seed); wob = [[rnd.uniform(-.012, .012) for _ in range(nx+1)] for _ in range(nz+1)]
    G = []
    for i in range(nz+1):
        z = lerp(z0+.03, z1-.03, i/nz); r = []
        for j in range(nx+1):
            x = lerp(-hw+.03, hw-.03, j/nx); e = min(1, min(hw-abs(x), z-z0, z1-z)/.35); seam = .018*abs(math.sin(pi*(z-z0)/1.5)); r.append((x, Y(z)+.05+e*(.07+.05*(1-(x/hw)**2)+seam+wob[i][j]), z))
        G.append(r)
    surf(p, G, 'canvas', (0, 1, 0))
    e = [G[0][j] for j in range(nx+1)]+[G[i][nx] for i in range(1, nz+1)]+[G[nz][j] for j in range(nx-1, -1, -1)]+[G[i][0] for i in range(nz-1, 0, -1)]; mid = Vector((0, 0, (z0+z1)/2)); F = []
    for q, (x, v, z) in enumerate(e):
        ox = .095 if abs(x) > hw-.04 else 0; oz = .095 if min(z-z0, z1-z) < .04 else 0; pk = .02*math.sin(q*1.7); F.append([(x, v, z), (x+math.copysign(ox, x), v-.07, z+math.copysign(oz, z-mid.z)), (x+math.copysign(ox+(pk if ox else 0), x), Y(z)-.27, z+math.copysign(oz+(pk if oz else 0), z-mid.z))])
    ln = len(F); V = [v for r in F for v in r]; p.add(V, [(((i+1) % ln)*3+j, i*3+j, i*3+j+1, ((i+1) % ln)*3+j+1) for i in range(ln) for j in (0, 1)], 'canvas'); p.add(V, [(i*3+j, ((i+1) % ln)*3+j, ((i+1) % ln)*3+j+1, i*3+j+1) for i in range(ln) for j in (0, 1)], 'canvas')
    for sg in (1, -1):                                                               # battens and their cleats and wedges
        p.beam((sg*(hw+.135), Y(z0)-.21, z0+.3), (sg*(hw+.135), Y(z1)-.21, z1-.3), .025, .07, 'grey'); q = round((z1-z0)/.62)
        for i in range(q): z = lerp(z0+.42, z1-.42, i/(q-1)); p.box(.11, .13, .07, sg*(hw+.19), Y(z)-.21, z, .01, 'grey'); p.beam((sg*(hw+.165), Y(z)-.21, z-.13), (sg*(hw+.165), Y(z)-.21, z+.1), .035, .06, 'wood')
        zz = z1 if sg > 0 else z0; p.beam((-hw+.3, Y(zz)-.21, zz+sg*.135), (hw-.3, Y(zz)-.21, zz+sg*.135), .07, .025, 'grey')
        for i in range(8): x = lerp(-hw+.42, hw-.42, i/7); p.box(.07, .13, .11, x, Y(zz)-.21, zz+sg*.19, .01, 'grey'); p.beam((x-.13, Y(zz)-.21, zz+sg*.165), (x+.1, Y(zz)-.21, zz+sg*.165), .06, .035, 'wood')
    q = max(3, round((z1-z0)/1.75))
    for i in range(q):
        z = lerp(z0+.8, z1-.8, i/(q-1)); a = [(x, Y(z)+.055+(.07+.05*(1-(x/hw)**2))+.018, z) for x in [lerp(-hw+.12, hw-.12, j/10) for j in range(11)]]; a = [(-hw-.13, Y(z)-.36, z), (-hw-.13, Y(z)+.03, z)]+a+[(hw+.13, Y(z)+.03, z), (hw+.13, Y(z)-.36, z)]
        for u, w in zip(a, a[1:]): p.beam(u, w, .09, .022, 'grey')
        p.box(.16, .05, .16, .0, Y(z)+.21, z, .01, 'grey'); [p.box(.1, .2, .2, sg*(hw+.2), Y(z)-.46, z, .015, 'grey') for sg in (1, -1)]
    if boards:
        for i in range(5): p.beam((-1.6, Y(z1)+.24, z1-1.2-.24*i), (1.6, Y(z1)+.25, z1-1.25-.24*i), .2, .07, 'wood')


def winch(p, x, y, z, yaw=0.0):
    """A seven-by-twelve steam winch: its bedplate on girders, two side frames, the drum between them wound with wire, the big gear wheel in its rim, a gypsy on each end of the shaft, a cylinder down
    each flank with its crosshead and crank disc, steam and exhaust pipes, the brake's pedal and the levers the winchman stands to."""
    with p.at(T(x, y, z) @ RY(yaw)):
        [p.beam((-1.0, .07, e), (1.0, .07, e), .14, .14, 'grey') for e in (-.42, .5)]; p.box(1.75, .05, 1.25, 0, .16, .04, .01, 'grey')
        for q in (1, -1):
            p.side([(-.5, .18), (.62, .18), (.62, .34), (.24, .56), (.16, .98), (-.16, .98), (-.3, .56), (-.5, .34)], .09, q*.62, mat='grey', c=.015); p.cyl(.15, .2, q*.66, .86, 0, 'x', 14, .02, 'grey')
            p.push(T(q*.82, .86, 0) @ RY(q*pi/2)); p.lathe([(0, 0), (.12, 0), (.27, .03), (.27, .06), (.17, .15), (.145, .28), (.16, .4), (.26, .5), (.26, .54), (.1, .56), (0, .56)], ax='z', seg=22, mat='grey'); p.pop()
            p.tube([(q*.78, .4, .98), (q*.78, .44, .42)], .16, 16, 'grey'); p.tube([(q*.78, .395, 1.03), (q*.78, .403, .96)], .19, 16, 'grey'); p.tube([(q*.78, .435, .46), (q*.78, .44, .38)], .19, 16, 'grey')
            p.box(.13, .16, .46, q*.95, .5, .7, .02, 'grey'); p.tube([(q*.78, .44, .4), (q*.78, .5, .06)], .03, 7, 'brass'); p.beam((q*.78, .33, .38), (q*.78, .33, -.3), .1, .05, 'grey'); p.beam((q*.78, .5, .1), (q*.78, .58, -.36), .06, .09, 'dark'); p.cyl(.2, .06, q*.74, .56, -.4, 'x', 18, .01, 'grey')
        p.lathe([(.16, -.5), (.36, -.5), (.36, -.47), (.22, -.45), (.22, .3), (.36, .32), (.36, .35), (.16, .35)], 0, .86, 0, 'x', 28, 'grey')
        [p.ring(.235, .022, -.4+.047*i, .86, 0, 'x', 20, 4, 'dark') for i in range(15)]
        p.lathe([(.46, .39), (.54, .39), (.54, .52), (.46, .52), (.46, .39)], 0, .86, 0, 'x', 40, 'grey'); p.lathe([(0, .4), (.13, .4), (.13, .52), (0, .52)], 0, .86, 0, 'x', 14, 'grey')
        for i in range(6): a = i*pi/3; p.beam((.455, .86+.1*math.sin(a), .1*math.cos(a)), (.455, .86+.48*math.sin(a), .48*math.cos(a)), .09, .05, 'grey')
        for i in range(36): a = 2*pi*i/36; p.push(T(.455, .86, 0) @ RX(a)); p.cube(.12, .035, .03, 0, .552, 0, 'grey'); p.pop()
        p.cyl(.17, 1.3, 0, .56, -.4, 'x', 14, .01, 'dark')
        steam_ = [(-.98, .62, .7), (-.98, 1.02, .7), (.98, 1.02, .7), (.98, .62, .7)]; p.tube(bend(steam_, .14, 4), .055, 8, 'grey'); p.lathe([(.09, 0), (.09, .22), (.05, .26), (.05, .34)], 0, 1.05, .7, 'y', 12, 'grey'); p.tube(bend([(.0, 1.02, .7), (.0, 1.02, 1.12), (0, .06, 1.12)], .12, 4), .05, 8, 'grey')
        for e in (-.12, .12): p.tube([(e, .2, .98), (e, .9, 1.06), (e*1.1, 1.22, 1.1)], .017, 5, 'dark'); p.lathe([(0, 0), (.03, .02), (.035, .05), (0, .09)], e*1.1, 1.2, 1.1, 'y', 8, 'brass')
        [p.bolt(a, .185, b, .022) for a in (-.8, -.3, .3, .8) for b in (-.5, .58)]


def house_(p, y, z, w, l, h, doors_=('z+',), seed=1, r=.35, lip=.1):
    """A masthouse: round-cornered, its plates' butts, its flat roof with a lip and a cleat or two; a door, a vent, reels and pipes on its sides."""
    n = 5; o = []
    for sx, sz, a0 in ((1, -1, -pi/2), (1, 1, 0), (-1, 1, pi/2), (-1, -1, pi)):
        o += [(sx*(w-r)+r*math.cos(a0+pi/2*i/n), z+sz*(l-r)+r*math.sin(a0+pi/2*i/n)) for i in range(n+1)]
    p.prism(o, y-.12, y+h, 'grey', top=False, bottom=False); p.prism([(x*(1+lip/w), z+(q-z)*(1+lip/l)) for x, q in o], y+h-.07, y+h, 'grey', top=False); p.prism([(x*(1+lip/w), z+(q-z)*(1+lip/l)) for x, q in o], y+h-.002, y+h, 'deck', bottom=False)
    p.tube([(x*1.004, y+.03, z+(q-z)*1.004) for x, q in o], .05, 5, 'grey', closed=True)
    for d in doors_: us_ = {'z+': (0.0, z+l), 'z-': (0.0, z-l)}[d[:2]]; X = float(d[2:] or 0); p.door(X, y+.22, us_[1], d[:2], .7, 1.5)
    rnd = random.Random(seed)
    for sg in (1, -1):
        p.box(.05, .34, .34, sg*(w+.03), y+h*.62, z, .01, 'grey'); [p.cube(.03, .02, .3, sg*(w+.065), y+h*.62-.1+.066*i, z, 'dark') for i in range(4)]; p.tube([(sg*(w+.05), y, z-l*.55), (sg*(w+.05), y+h-.1, z-l*.55)], .03, 6, 'grey')
    return y+h


def cargo_mast(p, z, y0, yt, r0, r1, tw=2.05, head=1.9, top=6.4, tops=((0, -.62),), rungs='z-', light=4.1):
    """A cargo mast stood through its masthouse: a plated pole stepped down in its strakes, the table across it with a deep web under either arm and the shackles of the topping lifts, the lamp bracket under that, a topmast
    carried up one side in its collars, rungs up its back. `tops` (x, dz) of each topmast."""
    c = lambda v: lerp(r0, r1, (v-y0)/(yt-y0)); p.lathe([(r0, y0), (r0, lerp(y0, yt, .33)), (r0-.02, lerp(y0, yt, .33)+.02), (c(lerp(y0, yt, .33))-.02, lerp(y0, yt, .33)+.03), (r1+.02, lerp(y0, yt, .7)), (r1, lerp(y0, yt, .7)+.03), (r1, yt+head-.1), (r1+.06, yt+head-.08), (r1+.06, yt+head+.05), (0, yt+head+.09)], 0, 0, z, 'y', 32, 'grey')
    p.lathe([(r0+.3, 0), (r0+.3, .06), (r0+.08, .1), (r0+.08, .34), (r0, .36)], 0, y0, z, 'y', 32, 'grey'); p.bolts(16, r0+.2, 0, y0+.07, z, r=.028)
    for i in range(1, 5): v = lerp(y0, yt, i/5); p.tube([((c(v)+.012)*math.cos(a), v, z+(c(v)+.012)*math.sin(a)) for a in [2*pi*j/28 for j in range(28)]], .02, 4, 'grey', closed=True)
    d = .52; p.box(2*tw, .05, 2*d, 0, yt, z, .01, 'grey')
    for e in (-d+.05, d-.05):
        for sg in (1, -1): p.front([(sg*.1, yt), (sg*tw, yt), (sg*tw, yt-.16), (sg*(r1+.1), yt-1.55), (sg*.1, yt-1.55)][::-sg], .04, z+e, mat='grey')
    for sg in (1, -1):
        p.add([(sg*tw, yt-.16, z-d+.04), (sg*tw, yt-.16, z+d-.04), (sg*(r1+.1), yt-1.55, z+d-.04), (sg*(r1+.1), yt-1.55, z-d+.04)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); p.beam((sg*tw, yt-.01, z-d), (sg*tw, yt-.01, z+d), .05, .16, 'grey')
        for e in (-.36, .36): p.ring(.07, .022, sg*(tw-.16), yt-.26, z+e, 'x', 10, 5, 'dark'); p.beam((sg*(tw-.16), yt-.02, z+e), (sg*(tw-.16), yt-.2, z+e), .06, .08, 'grey')
        if light: p.front([(sg*.2, yt-light), (sg*1.05, yt-light), (sg*1.05, yt-light-.06), (sg*(r1+.12), yt-light-.4), (sg*.2, yt-light-.4)][::-sg], .16, z, mat='grey'); p.lathe([(.07, 0), (.1, -.05), (.21, -.26), (.21, -.34), (.17, -.34)], sg*.95, yt-light-.05, z, 'y', 16, 'grey'); p.lathe([(.18, -.32), (.12, -.4), (0, -.43)], sg*.95, yt-light-.05, z, 'y', 14, 'glass')
    for k, (x, e) in enumerate(tops):
        q = z+e; f = lerp(y0, yt, .62); p.lathe([(.12, f), (.15, f+.1), (.15, yt+1.2), (.12, yt+top*.6), (.075, yt+top-.3), (.075, yt+top-.05), (.13, yt+top-.03), (.13, yt+top+.04), (0, yt+top+.08)], x, 0, q, 'y', 16, 'grey')
        for v in (f+.2, yt-1.9, yt+.12): p.lathe([(.23, -.08), (.23, .08), (.15, .08)], x, v, q, 'y', 16, 'grey'); p.beam((x, v, q), (0, v, z), .16, .14, 'grey')
        p.beam((x-.5, yt+top*.78, q), (x+.5, yt+top*.78, q), .05, .05, 'grey'); [p.lathe([(.05, 0), (.07, .04), (.07, .17), (0, .22)], x+s*.45, yt+top*.78, q, 'y', 10, 'glass') for s in (1, -1)]
    p.rungs(0, y0+.5, yt-1.6, z+(-(r0+r1)/2 if rungs == 'z-' else (r0+r1)/2), rungs, .4, .34, .12)
    lines_on(p, [(tw-.05, z-d+.05), (tw-.05, z+d-.05)], yt+.02, h=.95, wires=2); lines_on(p, [(-tw+.05, z-d+.05), (-tw+.05, z+d-.05)], yt+.02, h=.95, wires=2)
    return lambda sg, e=0: (sg*(tw-.16), yt-.3, z+e)


def derrick(p, heel, head, lift, r=.19, down=None, guys=(), lead=None):
    """A derrick boom: its heel in the gooseneck, the steel tube thickest at its middle in its butted lengths, the head's band and eyes, the topping lift up to its mast table, the cargo runner in its blocks with the
    hook made fast below at `down`, a guy tackle to each deck eye in `guys`, the runner's lead along the boom to the heel block."""
    a, b = Vector(heel), Vector(head); u = (b-a).normalized(); Lb = (b-a).length; at = lambda t: a+u*(t*Lb); pts = [0, .02, .3, .32, .68, .7, .985, 1]; R = [r*.72, r*.8, r*.98, r, r, r*.94, r*.68, r*.68]; sweep(p, [tuple(at(t)) for t in pts], R, 14)
    for t in (.012, .31, .69, .965): p.tube([tuple(at(t-.006)), tuple(at(t+.006))], r*1.12 if .1 < t < .9 else r*.95, 14, 'grey')
    p.tube([tuple(at(.995)), tuple(at(1.004))], r*.86, 12, 'grey')
    p.lathe([(.17, -.36), (.17, -.28), (.1, -.24), (.1, .14), (.16, .16), (.16, .24), (0, .24)], a.x, a.y, a.z, 'y', 14, 'grey'); f = Vector((u.x, 0, u.z)).normalized(); [p.beam(tuple(a+Vector((f.z, 0, -f.x))*s*.13), tuple(a+Vector((f.z, 0, -f.x))*s*.13+u*.5), .05, .16, 'grey') for s in (1, -1)]
    e = at(.985); l = Vector(lift); m = e.lerp(l, .055); p.tube([tuple(e+Vector((0, r*.7, 0))), tuple(m)], .035, 5, 'dark'); wire(p, tuple(m), tuple(l), .12, .02, 8, 'rail', 5)
    h = e+Vector((0, -.55, 0)); p.tube([tuple(e), tuple(h)], .025, 5, 'dark'); block(p, h.x, h.y, h.z, .2, 'x', 1)
    if down:
        d = Vector(down); g = d+Vector((0, .62, 0)); [wire(p, (h.x+s*.1, h.y-.18, h.z), (g.x+s*.05, g.y+.25, g.z), .0, .014, 2, 'rail', 4) for s in (1, -1)]; hook(p, g.x, g.y, g.z, .8); p.tube([(d.x, d.y+.02, d.z), (d.x, d.y+.16, d.z)], .03, 5, 'dark')
    k = at(.04)+Vector((0, -.34, 0)); p.tube([tuple(at(.04)), tuple(k)], .022, 5, 'dark'); block(p, k.x, k.y, k.z, .15, 'x', 1); wire(p, (h.x, h.y-.05, h.z), tuple(k), .55, .013, 10, 'rail', 4)
    if lead: wire(p, tuple(k), lead, 0, .013, 2, 'rail', 4)
    for q in guys:
        q = Vector(q); s = at(.96); c = s.lerp(q, .55); wire(p, tuple(s), tuple(c), .05, .016, 5, 'rail', 4); block(p, c.x, c.y, c.z, .13, 'x', 1); v = (q-c).normalized(); [wire(p, tuple(c+Vector((0, j*.05, 0))), tuple(q+Vector((0, .12+j*.03, 0))), .0, .012, 2, 'canvas', 4) for j in (1, -1)]; block(p, q.x, q.y+.14, q.z, .11, 'x', 1); p.tube([(q.x, q.y-.02, q.z), (q.x, q.y+.08, q.z)], .03, 5, 'dark')


def shrouds(p, at_, feet, y):
    """Standing rigging from a mast head to eyes on her deck, a turnbuckle in the foot of each."""
    for a, (x, z) in zip(at_, feet):
        f = Vector((x, y(x, z), z)); a = Vector(a); u = (a-f).normalized(); p.box(.2, .1, .24, x, f.y+.03, z, .015, 'grey'); p.tube([tuple(f), tuple(f+u*.4)], .022, 5, 'dark'); p.tube([tuple(f+u*.4), tuple(f+u*.95)], .045, 7, 'grey'); p.tube([tuple(f+u*.95), tuple(f+u*1.2)], .022, 5, 'dark'); wire(p, tuple(f+u*1.2), tuple(a), .03, .019, 6, 'rail', 5)


def skid(p, sg, x, y, z, l=3.6, w=2.5, tilt=1.02, foot=1.35):
    """A big slatted life float in its launching skids: two inclined ways on their legs and braces outboard over her side, the float on them held by its trip hook. x where its foot stands, y the deck."""
    with p.at(T(x, y, z) @ RY(0 if sg > 0 else pi)):
        d = Vector((math.cos(tilt), -math.sin(tilt), 0)); n = Vector((math.sin(tilt), math.cos(tilt), 0)); b = Vector((1.25, foot, 0)); t = b-d*(l+.35)
        for e in (-w/2+.35, w/2-.35):
            o = Vector((0, 0, e)); p.beam(tuple(b+o+d*.2), tuple(t+o), .1, .16, 'grey'); p.beam((1.3, 0, e), tuple(b+o+d*.05), .11, .11, 'grey'); p.beam((t.x-.75, 0, e), tuple(t+o-d*.05), .11, .11, 'grey'); p.beam((1.25, .1, e), tuple(t+o+d*.9), .07, .07, 'grey'); p.beam((t.x-.6, .9, e), (1.27, .95, e), .07, .07, 'grey')
            p.beam(tuple(b+o), tuple(b+o+n*.42), .1, .1, 'grey'); p.box(.3, .05, .3, 1.3, .02, e, .01, 'grey'); p.box(.3, .05, .3, t.x-.75, .02, e, .01, 'grey')
        p.beam((t.x-.7, 1.6, -w/2+.35), (t.x-.7, 1.6, w/2-.35), .07, .07, 'grey'); p.beam((t.x-.7, .3, -w/2+.35), (1.27, 1.1, w/2-.35), .05, .05, 'grey')
        c = b-d*(l/2)+n*.36; X = d; p.push(Matrix(((d.x, n.x, 0, c.x), (d.y, n.y, 0, c.y), (0, 0, 1, c.z), (0, 0, 0, 1)))); h = .46
        for q in (-1, 1):                                                           # the float: two decks of slats over its drums, in their frame
            [p.beam((-l/2, q*h/2, e), (l/2, q*h/2, e), .05, .07, 'grey') for e in (-w/2, 0, w/2)]
            for i in range(15): s = lerp(-w/2+.1, w/2-.1, i/14); p.beam((-l/2+.02, q*(h/2+.03), s), (l/2-.02, q*(h/2+.03), s), .035, .1, 'grey')
            [p.beam((q*l/2, v, -w/2), (q*l/2, v, w/2), .07, .06, 'grey') for v in (-h/2, h/2)]; [p.beam((q*l/2, -h/2, e), (q*l/2, h/2, e), .06, .06, 'grey') for e in (-w/2, 0, w/2)]
            [p.beam((e, -h/2, q*w/2), (e, h/2, q*w/2), .06, .05, 'grey') for e in (-l/4, l/4)]
        for i in range(4): p.cyl(.2, w*.44, lerp(-l/2+.4, l/2-.4, i/3), 0, -w/4, 'z', 14, .02, 'dark'); p.cyl(.2, w*.44, lerp(-l/2+.4, l/2-.4, i/3), 0, w/4, 'z', 14, .02, 'dark')
        for q in (-1, 1): p.tube([(lerp(-l/2, l/2, i/12), (-.05 if i % 2 else .16), q*(w/2+.05)) for i in range(13)], .014, 4, 'rail')
        p.box(.7, .07, .6, -l*.2, h/2+.08, 0, .02, 'grey'); p.pop()


def lifeboat(p, sg, x, y, z, L=7.6, B=2.35, H=1.02, cover=True):
    """A lifeboat on its chocks under a pair of straight luffing davits: the box arms pivoted at the deck and canted inboard, their screws, the falls down to her hooks and led to their cleats, gripes over her, a scrambling net."""
    ug = .5; chocks(p, x, y, z, L, B, H, 0, ug); open_boat(p, x, y+ug, z, L, B, H, 0, cover=cover, oars=not cover, inside=not cover)
    for e in (L*.5+.12, -L*.5-.12):
        a, b, c = Vector((x+sg*1.25, y+.35, z+e)), Vector((x+sg*1.15, y+2.5, z+e)), Vector((x+sg*.42, y+4.35, z+e))
        p.box(.62, .34, .5, x+sg*1.2, y+.17, z+e, .03, 'grey'); [p.beam(tuple(a+Vector((0, 0, s*.13))), tuple(b+Vector((0, 0, s*.13))), .24, .05, 'grey') or p.beam(tuple(b+Vector((0, 0, s*.13))), tuple(c+Vector((0, 0, s*.13))), .2, .05, 'grey') for s in (1, -1)]
        for t in (.1, .35, .6, .85): p.cyl(.05, .28, *a.lerp(b, t), 'z', 8, .0, 'grey'); p.cyl(.045, .28, *b.lerp(c, t), 'z', 8, .0, 'grey')
        p.cyl(.13, .34, *a, 'z', 14, .02, 'grey'); s0 = (x-sg*(B/2+.25), y+1.1, z+e); p.tube([s0, tuple(b)], .05, 8, 'dark'); p.box(.16, 1.15, .2, s0[0], y+.55, z+e, .02, 'grey'); p.handwheel(.18, s0[0]-sg*.14, y+1.1, z+e, 'x', 'dark')
        i = z+(L*.42 if e > 0 else -L*.42); q = (x, y+ug+H+.75, i); p.box(.14, .2, .14, c.x, c.y-.02, c.z, .02, 'dark'); block(p, c.x, c.y-.3, c.z, .15, 'x', 1); block(p, *q, .14, 'x', 1); [wire(p, (c.x+d, c.y-.45, c.z), (q[0]+d, q[1]+.14, q[2]), 0, .013, 2, 'canvas', 4) for d in (-.06, 0, .06)]; p.tube([q, (x, y+ug+H+.15, i)], .02, 5, 'dark')
        wire(p, (c.x, c.y-.35, c.z), (x+sg*1.2, y+.55, z+e*1.02), 0, .013, 2, 'canvas', 4)
    a, b = Vector((x+sg*.42, y+4.3, z+L*.5+.12)), Vector((x+sg*.42, y+4.3, z-L*.5-.12)); wire(p, tuple(a), tuple(b), .1, .014, 6, 'rail', 4); [wire(p, tuple(a.lerp(b, t)), (x+sg*.3, y+ug+H+.45, lerp(a.z, b.z, t)), 0, .011, 2, 'canvas', 4) for t in (.35, .65)]


def bulwark(p, edge, y, z0, z1, h=1.07, slots=(), rounds=(), out=0.0, stays=1.45, sides=(1, -1), cap=True):
    """Her bulwark: the plate carried up her side, holes cut through it for the freeing ports `slots` (z, length, foot, height), the oval mooring pipes `rounds` (z, length) in their rolled frames, the rail on its top, a bracket stay
    with its lightening hole at every other frame. `edge(z)` her half-breadth, y(x, z) her deck, h a height or h(z)."""
    H_ = h if callable(h) else (lambda z: h); holes = [(z-l/2, z+l/2, a, a+b) for z, l, a, b in slots]+[(z-l/2, z+l/2, .32, .72) for z, l in rounds]; E = lambda z: edge(z)+out
    zz = {z0, z1} | {q for a, b, *_ in holes for q in (a, b)}; n = max(2, round(abs(z1-z0)/1.6)); zz |= {lerp(z0, z1, i/n) for i in range(n+1)}; zz = sorted(zz); zz = [q for i, q in enumerate(zz) if not i or q-zz[i-1] > .015]
    for sg in sides:
        for a, b in zip(zz, zz[1:]):
            m = (a+b)/2; hs = sorted((q[2], q[3]) for q in holes if q[0]-.01 < m < q[1]+.01); vs = [-.03]+[v for q in hs for v in q]+[None]
            for i in range(0, len(vs), 2):
                pt = lambda z, v, d: (sg*(E(z)-d), y(E(z), z)+(H_(z) if v is None else v), z)
                for d, k in ((0, 1), (.03, -1)): surf(p, [[pt(a, vs[i], d), pt(b, vs[i], d)], [pt(a, vs[i+1], d), pt(b, vs[i+1], d)]], 'grey', (sg*k, 0, 0))
        for a, b, v0, v1 in holes:
            o = [(a, v0), (b, v0), (b, v1), (a, v1)]; Q = lambda z, v, d: (sg*(E(z)-d), y(E(z), z)+v, z); p.add([Q(z, v, 0) for z, v in o]+[Q(z, v, .03) for z, v in o], [f for i in range(4) for f in ((i, (i+1) % 4, 4+(i+1) % 4, 4+i), (4+i, 4+(i+1) % 4, (i+1) % 4, i))], 'grey')
            if b-a > .5 and v1-v0 > .35 or (a+b)/2 in [r[0] for r in rounds]:
                c = .2; k = [(a+c, v0), (b-c, v0), (b-.06, v0+.06), (b, v0+c), (b, v1-c), (b-.06, v1-.06), (b-c, v1), (a+c, v1), (a+.06, v1-.06), (a, v1-c), (a, v0+c), (a+.06, v0+.06)]; p.tube([Q(z, v, -.02) for z, v in k], .055, 7, 'grey', closed=True); p.tube([Q(z, v, .06) for z, v in k], .05, 7, 'grey', closed=True)
            else: p.tube([Q(z, v, -.005) for z, v in o], .016, 4, 'grey', closed=True); p.tube([Q(a, (v0+v1)/2, .015), Q(b, (v0+v1)/2, .015)], .018, 5, 'grey')
        if cap: q = [lerp(z0, z1, i/n) for i in range(n+1)]; [p.beam((sg*(E(a)-.04), y(E(a), a)+H_(a), a), (sg*(E(b)-.04), y(E(b), b)+H_(b), b), .2, .05, 'grey') for a, b in zip(q, q[1:])]
        m = round(abs(z1-z0)/stays) if stays else 0
        for i in range(m):
            z = lerp(z0, z1, (i+.5)/m)
            if any(a-.12 < z < b+.12 for a, b, *_ in holes): t = [q for q in holes if q[0]-.12 < z < q[1]+.12][0]; z = t[0]-.16 if z-t[0] < t[1]-z else t[1]+.16
            e = E(z); f = y(e, z); hh = H_(z); p.front([(sg*(e-.03), f+hh-.03), (sg*(e-.12), f+hh-.03), (sg*(e-.62), f-.02), (sg*(e-.03), f-.02)][::sg], .025, z, mat='grey'); p.beam((sg*(e-.12), f+hh-.03, z), (sg*(e-.62), f, z), .09, .03, 'grey')


def pipe_run(p, pts, r=.05, every=2.2, y=None):
    """Deck piping on its saddles."""
    p.tube(bend(pts, .16, 4), r, 7, 'grey')
    for a, b in zip(pts, pts[1:]):
        a, b = Vector(a), Vector(b); n = max(1, int((b-a).length/every))
        for i in range(n): q = a.lerp(b, (i+.5)/n); p.box(.16, .16, .1, q.x, q.y-.08, q.z, .01, 'grey') if abs(b.y-a.y) < .3 else None


def moor(p, x, y, z, yaw=0.0, s=1.0):
    """A pair of mooring bollards on their bed, a hawser made up on them in figures of eight."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.box(.62*s, .08, 1.65*s, 0, .04, 0, .03, 'grey')
        for q in (-1, 1): p.lathe([(.2*s, .06), (.19*s, .5*s), (.25*s, .54*s), (.25*s, .62*s), (0, .64*s)], 0, 0, q*.5*s, 'y', 20, 'grey')
        for k in range(4): p.tube([(.25*s*math.sin(2*t), .13+k*.075+.02*math.sin(t), .74*s*math.cos(t)) for t in [2*pi*i/28 for i in range(28)]], .036, 5, 'canvas', closed=True)


def windlass(p, x, y, z):
    """A steam anchor windlass: the bed, three frames, two chain wheels with their whelps and brake bands, gypsies out at the ends of the shaft, the big gears and the cylinders behind."""
    with p.at(T(x, y, z)):
        p.box(3.3, .12, 2.1, 0, .06, 0, .02, 'grey'); [p.side([(-.7, .1), (.6, .1), (.3, .9), (.12, 1.24), (-.12, 1.24), (-.34, .9)], .14, e, mat='grey', c=.02) for e in (-1.35, -.4, .4, 1.35)]; p.cyl(.1, 4.3, 0, 1.0, 0, 'x', 14, .01, 'dark')
        for q in (1, -1):
            p.lathe([(.22, -.32), (.56, -.32), (.56, -.24), (.33, -.14), (.33, .14), (.56, .24), (.56, .32), (.22, .32)], q*.88, 1.0, 0, 'x', 30, 'grey')
            for i in range(5): a = 2*pi*i/5; p.beam((q*.88-.16, 1.0+.38*math.sin(a), .38*math.cos(a)), (q*.88+.16, 1.0+.38*math.sin(a), .38*math.cos(a)), .1, .12, 'grey')
            p.tube([(q*1.22, 1.0+.6*math.sin(a), .6*math.cos(a)) for a in [2*pi*i/30 for i in range(30)]], .05, 5, 'dark', closed=True); p.push(T(q*1.5, 1.0, 0) @ RY(q*pi/2)); p.lathe([(0, 0), (.14, 0), (.34, .03), (.34, .07), (.22, .18), (.19, .36), (.21, .5), (.32, .6), (.32, .65), (.1, .67), (0, .67)], ax='z', seg=24, mat='grey'); p.pop()
            p.tube([(q*.62, .55, -.4), (q*.62, .58, -1.25)], .2, 16, 'grey'); p.tube([(q*.62, .58, -1.2), (q*.62, .582, -1.3)], .24, 16, 'grey'); p.beam((q*.62, .56, -.42), (q*.62, .9, .05), .07, .1, 'dark'); p.tube([(q*1.02, .7, .55), (q*1.02, 1.3, .8)], .03, 6, 'dark'); p.handwheel(.24, q*1.02, 1.32, .8, 'y', 'dark')
        p.lathe([(.2, -.2), (.74, -.2), (.74, .2), (.2, .2)], 0, 1.0, 0, 'x', 40, 'grey'); [put(p, T(0, 1.0, 0) @ RX(2*pi*i/34), P.cube, .36, .06, .05, 0, .76, 0, 'grey') for i in range(34)]


def gun_tub(p, x, y, z, r, h=1.1, gap=None, th=.14, bands=3, floor=True, every=.95):
    """A gun's tub of thick splinter plating: its floor, the wall in courses with their butts, its rolled coping, ready boxes round the inside. `gap` (bearing from +z round to port, width) of its way in."""
    a, d = gap or (0, 0); n = 40; A = [a+d/2+(2*pi-d)*i/n for i in range(n+1)]; at = lambda t, k, v: (x+k*math.sin(t), v, z+k*math.cos(t))
    if floor: c = [(x+(r+th)*math.cos(t), z+(r+th)*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]]; p.prism(c, y-.1, y, 'grey', top=False); p.prism(c, y-.004, y, 'deck', bottom=False)
    p.loft([[at(t, r, y), at(t, r, y+h), at(t, r+th, y+h), at(t, r+th, y-.1), at(t, r, y-.1)] for t in A], 'grey', caps=bool(d))
    for i in range(bands+1): v = lerp(y-.08, y+h, i/bands); p.tube([at(t, r+th+.004, v) for t in A], .022 if 0 < i < bands else .035, 4, 'grey')
    m = max(4, int((2*pi-d)*r/every))
    for i in range(m+1):
        t = a+d/2+(2*pi-d)*i/m; p.beam(at(t, r+th+.006, y-.08), at(t, r+th+.006, y+h), .02, .07, 'grey')
    for i in range(m-1): t = a+d/2+(2*pi-d)*(i+1)/m; p.push(T(*at(t, r-.16, y)) @ RY(t)); p.box(.42, .52, .24, 0, .3, 0, .02, 'grey') if i % 2 else p.cyl(.16, .34, 0, .34, 0, 'x', 14, .02, 'dark'); p.pop()


def girder_mast(p, z, y0, yt, r0, r1, tw=3.5, tops=(), nest=False, rungs='z-', light=4.6):
    """A Victory's mast: a stout plated pole in courses, its table a box girder across it, deepest at the mast and drawn up to its tips, railed all round, the lamps' staging hung beneath, the blocks' lugs at its ends. `nest`: the lookout's
    hutch on top of it. `tops` (x, dz, height over the table) of the topmasts carried in collars against it."""
    c = lambda v: lerp(r0, r1, (v-y0)/(yt-y0)); q = [(c(y0), y0)]
    for i in range(1, 6): v = lerp(y0, yt, i/6); q += [(c(v)+.012, v-.02), (c(v)+.012, v+.02), (c(v)-.006, v+.03)]
    p.lathe(q+[(r1, yt), (r1, yt+(.05 if nest else 1.2)), (0, yt+(.06 if nest else 1.26))], 0, 0, z, 'y', 32, 'grey'); p.lathe([(r0+.34, 0), (r0+.34, .06), (r0+.08, .1), (r0+.08, .4), (r0, .42)], 0, y0, z, 'y', 32, 'grey'); p.bolts(18, r0+.22, 0, y0+.07, z, r=.028)
    d = .62; f = lambda sg: [(sg*.0, yt), (sg*tw, yt), (sg*tw, yt-.42), (sg*1.35, yt-1.02), (sg*.0, yt-1.02)]
    p.box(2*tw+.1, .05, 2*d+.1, 0, yt+.02, z, .01, 'grey')
    for sg in (1, -1):
        for e in (-d, d): p.front(f(sg)[::-sg], .04, z+e, mat='grey'); [p.beam((sg*x, yt-.03, z+e*1.03), (sg*x, yt-(.42 if x > 3 else 1.0 if x < 1.4 else .72), z+e*1.03), .05, .03, 'grey') for x in (1.0, 2.2, tw-.05)]
        V = [(sg*tw, yt, z-d), (sg*tw, yt-.42, z-d), (sg*1.35, yt-1.02, z-d), (0, yt-1.02, z-d)]; W = [(a, b, z+d) for a, b, _ in V]; [surf(p, [[V[i], V[i+1]], [W[i], W[i+1]]], 'grey', (sg, 0, 0) if not i else (0, -1, 0)) for i in range(3)]
        for a in (yt-.62, ): p.tube([(sg*1.6, a-.62, z-d-.22), (sg*(tw+.12), a-.62, z-d-.22), (sg*(tw+.12), a-.62, z+d+.22), (sg*1.6, a-.62, z+d+.22)], .03, 5, 'grey'); [p.rod((sg*x, a-.62, z+e*1.35), (sg*(x-.1), yt-.4, z+e), .02, 4, 'grey') for x in (1.7, 2.6, tw) for e in (-d, d)]
        for e in (-d*.8, d*.8): p.box(.16, .3, .1, sg*(tw+.04), yt-.3, z+e, .015, 'grey'); p.ring(.075, .024, sg*(tw+.1), yt-.5, z+e, 'z', 10, 5, 'dark')
        for x in (tw-.25, tw-1.3): p.lathe([(.05, .1), (.07, 0), (.19, -.2), (.19, -.27), (.15, -.27)], sg*x, yt-1.26, z+d+.22, 'y', 14, 'grey'); p.lathe([(.16, -.26), (.1, -.33), (0, -.36)], sg*x, yt-1.26, z+d+.22, 'y', 12, 'glass')
        p.front([(sg*.2, yt-light), (sg*.95, yt-light), (sg*.95, yt-light-.06), (sg*(r1+.12), yt-light-.4), (sg*.2, yt-light-.4)][::-sg], .16, z, mat='grey'); p.lathe([(.05, .1), (.07, 0), (.19, -.2), (.19, -.27), (.15, -.27)], sg*.85, yt-light-.06, z, 'y', 14, 'grey'); p.lathe([(.16, -.26), (.1, -.33), (0, -.36)], sg*.85, yt-light-.06, z, 'y', 12, 'glass')
    lines_on(p, [(-tw, z-d), (-tw, z+d), (tw, z+d), (tw, z-d), (-tw, z-d)], yt+.04, h=1.0, wires=2, every=1.0)
    if nest:
        p.box(1.1, 1.55, 1.0, 0, yt+.82, z, .03, 'grey'); [p.beam((sx*.5, yt+1.58, z+sz*.45), (sx*.5, yt+2.05, z+sz*.45), .05, .05, 'grey') for sx in (1, -1) for sz in (1, -1)]; p.loft([[(sx*k, v, z+sz*k*.94) for sx, sz in ((1, -1), (1, 1), (-1, 1), (-1, -1))] for k, v in ((.55, yt+2.03), (.82, yt+2.05), (.82, yt+2.09), (.3, yt+2.36))], 'grey'); p.box(.5, .5, .04, 0, yt+.9, z+.52, .01, 'grey'); p.port(-.0, yt+.9, z-.51, 'z-', .13)
    for x, e, h in tops:
        q = z+e; f0 = lerp(y0, yt, .55); p.lathe([(.13, f0), (.16, f0+.1), (.16, yt+1.2), (.13, yt+h*.6), (.08, yt+h-.3), (.08, yt+h-.05), (.14, yt+h-.03), (.14, yt+h+.04), (0, yt+h+.08)], x, 0, q, 'y', 16, 'grey')
        for v in (f0+.25, lerp(f0, yt, .5), yt+.1): p.lathe([(.25, -.09), (.25, .09), (.16, .09)], x, v, q, 'y', 16, 'grey'); p.beam((x, v, q), (0, v, z), .16, .14, 'grey')
        p.beam((x-.5, yt+h*.78, q), (x+.5, yt+h*.78, q), .05, .05, 'grey'); [p.lathe([(.05, 0), (.07, .04), (.07, .17), (0, .22)], x+s*.45, yt+h*.78, q, 'y', 10, 'glass') for s in (1, -1)]
    p.rungs(0, y0+.5, yt-1.1, z+(-(r0+r1)/2 if rungs == 'z-' else (r0+r1)/2), rungs, .4, .34, .12)
    return lambda sg, e=0: (sg*(tw+.08), yt-.52, z+math.copysign(d*.8, e) if e else z)


def kingpost(p, x, y0, z, y1, r=.52, fd=1):
    """A kingpost that is a ventilator as well: a stout tube with a mushroom head, the topping lift's crutch under it, rungs, the boom's gooseneck foot, a light pole up its side."""
    p.lathe([(r+.3, y0), (r+.3, y0+.06), (r+.08, y0+.1), (r+.08, y0+.42), (r, y0+.46), (r, lerp(y0, y1, .4)), (r-.03, lerp(y0, y1, .4)+.03), (r-.03, y1-.95), (r+.02, y1-.93), (r+.02, y1-.78), (r-.05, y1-.76), (r-.05, y1-.5), (r+.12, y1-.52), (r+.16, y1-.4), (r+.14, y1-.12), (r-.1, y1), (0, y1+.05)], x, 0, z, 'y', 28, 'grey')
    [p.box(.05, .26, .16, x+(r-.02)*math.cos(a), y1-.63, z+(r-.02)*math.sin(a), 0, 'dark') for a in [2*pi*i/10 for i in range(10)]]; v = y1-1.5; p.box(.34, .36, .3, x, v, z+fd*(r+.1), .02, 'grey'); p.ring(.075, .024, x, v-.1, z+fd*(r+.3), 'x', 10, 5, 'dark'); p.box(1.5, .1, .3, x, v-.5, z, .02, 'grey')
    p.rungs(x, y0+.6, y1-1.0, z-fd*(r-.01), 'z-' if fd > 0 else 'z+', .4, .34, .12); sg = 1 if x > 0 else -1; q = x+sg*(r+.22); p.tube([(q, v-.5, z), (q, y1+3.6, z)], .075, 10, 'grey'); [p.beam((x, w, z), (q, w, z), .08, .08, 'grey') for w in (v-.45, y1-.65)]; p.lathe([(.1, 0), (.1, .06), (0, .08)], q, y1+3.6, z, 'y', 10, 'grey')
    return (x, v-.1, z+fd*(r+.3))


def gravity(p, sg, x, y, z, up, L=7.4, B=2.35, H=1.0, cover=True):
    """A boat under a pair of gravity davits: the trackways curved up and inboard from the deck's edge on their webs, a cradle's hooked arm rolled up each with its falls and blocks, the boat hung between them against her pads, its winch below.
    `x` her middle, `y` the deck the tracks stand on, `up` how far over it her keel hangs."""
    yb = y+up; open_boat(p, x, yb, z, L, B, H, 0, cover=cover, oars=not cover, inside=not cover)
    tr = [(.95, 0.0), (.98, .9), (.8, 1.8), (.35, 2.6), (-.25, 3.15), (-.95, 3.45)]; tr = [(a, b*(up+1.35)/3.45) for a, b in tr]; arm = [(-1.0, up+.35), (-1.35, up+1.1), (-1.32, up+2.0), (-.85, up+2.75), (-.2, up+2.95), (.1, up+2.7)]
    for e in (L*.36, -L*.36):
        for s in (1, -1):
            for q, w0, w1 in ((tr, .34, .3), (arm, .34, .2)):
                P_ = bend([(a, b, 0) for a, b in q], .8, 4); m = len(P_); V = []
                for i, (a, b, _) in enumerate(P_):
                    u = Vector((P_[min(i+1, m-1)][0]-P_[max(i-1, 0)][0], P_[min(i+1, m-1)][1]-P_[max(i-1, 0)][1], 0)).normalized(); n = Vector((-u.y, u.x, 0)); w = lerp(w0, w1, i/(m-1))/2; V.append([(x+sg*(a+n.x*k*w), y+b+n.y*k*w, z+e+s*.12+j*.025) for k, j in ((1, 1), (1, -1), (-1, -1), (-1, 1))])
                p.loft(V, 'grey')
        P_ = bend([(a, b, 0) for a, b in tr], .8, 4); [p.cyl(.05, .24, x+sg*a, y+b, z+e, 'z', 8, 0, 'grey') for a, b, _ in P_[2::3]]; P2 = bend([(a, b, 0) for a, b in arm], .8, 4); [p.cyl(.06, .24, x+sg*a, y+b, z+e, 'z', 8, 0, 'grey') for a, b, _ in P2[1::4]]
        p.box(.7, .3, .55, x+sg*.95, y+.15, z+e, .03, 'grey'); p.front([(x+sg*.8, y+1.7*(up+1.35)/3.45), (x+sg*.25, y+2.6*(up+1.35)/3.45), (x-sg*.75, y+.02), (x-sg*.45, y+.02)][::sg], .06, z+e, mat='grey'); p.box(.5, .1, .4, x-sg*.6, y+.05, z+e, .02, 'grey')
        h = (x+sg*.05, y+up+2.45, z+e); block(p, *h, .15, 'x', 1); k = (x, yb+H+.55, z+e*1.02); block(p, *k, .14, 'x', 1); [wire(p, (h[0]+j, h[1]-.12, h[2]), (k[0]+j, k[1]+.14, k[2]), 0, .013, 2, 'canvas', 4) for j in (-.06, 0, .06)]; p.tube([k, (x, yb+H*.5, z+e*1.02)], .022, 5, 'dark'); p.box(.12, .3, .4, x-sg*(B/2+.04), yb+H*.75, z+e*.9, .03, 'canvas')
        wire(p, (x-sg*1.2, y+up+2.0, z+e), (x-sg*.9, y+.9, z+e*.3), 0, .013, 2, 'rail', 4)
    p.box(.6, .8, .9, x-sg*.9, y+.42, z, .04, 'grey'); p.lathe([(.32, -.2), (.32, -.16), (.18, -.14), (.18, .14), (.32, .16), (.32, .2)], x-sg*.9, y+1.0, z, 'z', 18, 'dark'); p.cyl(.2, .5, x-sg*.9, y+.95, z+.62, 'z', 16, .02, 'grey')


def round_end(p, half, y, h, sgn):
    """The bulwark carried round her stem or her stern. `half` [(x, z)] from her port side to her middle; y(x, z) her deck, h(z) the plate's height."""
    pts = half+[(-x, z) for x, z in half[::-1] if x > .01]; m = len(pts)
    for d, k in ((0, 1), (.03, -1)):
        q = [(x*(1-d/max(.4, abs(x))), z-sgn*d*(1 if abs(x) < 1.5 else .3)) for x, z in pts]; G = [[(a, y(*o)-.03, b) for (a, b), o in zip(q, pts)], [(a, y(*o)+h(o[1]), b) for (a, b), o in zip(q, pts)]]
        for i in range(m-1): a, b = pts[i], pts[i+1]; o = ((a[0]+b[0])*.5, 0, sgn*2.0*(1 if abs(a[0]) < 3 else .1)); surf(p, [[G[0][i], G[0][i+1]], [G[1][i], G[1][i+1]]], 'grey', tuple(k*c for c in o))
    q = [(x*.985, y(x, z)+h(z), z-sgn*.03) for x, z in pts]; [p.beam(a, b, .2, .05, 'grey') for a, b in zip(q, q[1:]) if math.dist(a, b) > .01]
    for x, z in pts[1:-1:2]: n = Vector((x*.35, 0, sgn*1.0)).normalized(); put(p, T(x-n.x*.03, y(x, z), z-n.z*.03) @ RY(math.atan2(n.x, n.z)), P.side, [(0, h(z)-.03), (-.1, h(z)-.03), (-.5, -.02), (0, -.02)], .025, 0, mat='grey')


def screen_round(p, ring, c, R, y0, y, y1, th=.12, every=3):
    """A round of splinter plate about a gun at c = (0, z), standing on a deck at y: its two faces, its coping, its laps and stiffeners. ring: bearings' points at radius R."""
    k = 1-th/R; I = lambda x, z: (x*k, c+(z-c)*k)
    for a, b in zip(ring, ring[1:]):
        n = (a[0]+b[0], 0, a[1]+b[1]-2*c); u, v = I(*a), I(*b); surf(p, [[(a[0], y0, a[1]), (b[0], y0, b[1])], [(a[0], y1, a[1]), (b[0], y1, b[1])]], 'grey', n); surf(p, [[(u[0], y, u[1]), (v[0], y, v[1])], [(u[0], y1, u[1]), (v[0], y1, v[1])]], 'grey', tuple(-q for q in n)); surf(p, [[(a[0], y1, a[1]), (b[0], y1, b[1])], [(u[0], y1, u[1]), (v[0], y1, v[1])]], 'grey', (0, 1, 0))
    for q in (ring[0], ring[-1]): u = I(*q); p.beam((lerp(q[0], u[0], .5), y, lerp(q[1], u[1], .5)), (lerp(q[0], u[0], .5), y1, lerp(q[1], u[1], .5)), .16, .06, 'grey')
    for v in (y0+.03, lerp(y0, y1, .52), y1): p.tube([(x*1.004, v, c+(z-c)*1.004) for x, z in ring], .03, 5, 'grey')
    for x, z in ring[::every]: p.beam((x*1.005, y0, c+(z-c)*1.005), (x*1.005, y1, c+(z-c)*1.005), .06, .05, 'grey')


def lockers(p, c, r, y, bearings):
    """Ready boxes round the inside of a gun's screen."""
    for t in bearings: put(p, T(r*math.sin(t), y, c+r*math.cos(t)) @ RY(t), lambda q: (q.box(.72, .7, .34, 0, .38, 0, .03, 'grey'), q.box(.76, .05, .38, 0, .75, 0, .01, 'grey'), [q.cube(.06, .12, .04, e*.22, .64, -.19, 'dark') for e in (1, -1)]))


def planked(p, a, b, y, h=1.12, n=4):
    """A bulwark of splinter plate in four strakes from a to b, on its posts."""
    s = h/n; along = abs(a[1]-b[1]) > abs(a[0]-b[0])
    for v in range(n): p.beam((a[0], y+s*(v+.5), a[1]), (b[0], y+s*(v+.5), b[1]), .1, s-.02, 'grey')
    m = max(1, round(math.dist(a, b)/1.05)); [p.beam((lerp(a[0], b[0], i/m), y, lerp(a[1], b[1], i/m)), (lerp(a[0], b[0], i/m), y+h, lerp(a[1], b[1], i/m)), .05 if along else .125, .125 if along else .05, 'grey') for i in range(1, m)]; p.beam((a[0], y+h+.01, a[1]), (b[0], y+h+.01, b[1]), .19, .05, 'grey')
