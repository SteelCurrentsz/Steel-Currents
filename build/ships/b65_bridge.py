"""Steel Currents: Naval Battles. The tower of the B-65, the super cruiser the Navy's designers sketched in 1941 and never laid
down. No drawing of her bridge is to be had, so it is the game's own, after pictures of detailed models of such a ship: the
Aki's closed tower (aki_bridge.py) cut to a cruiser's work. A prow of a platform for a triple 25 mm stands out over her No.2
turret, her high-angle directors hang on cones at either hand of her foot, a hood stands on every step of her shaft, a
ten-metre rangefinder rides on her head and a tripod mast grows out of her back. Metres, in the Aki's own frame: x to port, z
ahead of the tower's middle, y as the Aki has it; `tower` stands it where the B-65 wants it."""
import os, types
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'aki_bridge.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r("S0 = [(2.4, -6.4), (4.2, -5.7), (4.85, -3.4), (4.85, 1.6), (4.0, 4.4), (1.5, 6.9), (0, 7.15)]", "S0 = [(2.4, -6.4), (4.0, -5.8), (4.6, -3.6), (4.6, 1.0), (4.3, 3.6), (2.5, 5.8), (0, 6.3)]"); _r("S1 = [(2.3, -6.0), (4.0, -5.2), (4.6, -3.2), (4.6, 1.6), (3.8, 4.3), (1.4, 6.7), (0, 6.95)]", "S1 = [(2.3, -6.0), (3.8, -5.3), (4.3, -3.4), (4.3, 1.0), (4.0, 3.4), (2.4, 5.4), (0, 5.9)]")
_r("C1_ = [(2.6, -5.0), (4.7, -4.2), (5.3, -2.0), (5.3, 1.9), (4.4, 5.0), (1.8, 7.75), (0, 8.0)]", "C1_ = [(2.6, -5.0), (4.4, -4.3), (4.9, -2.2), (4.9, 1.4), (4.6, 3.6), (2.9, 5.9), (0, 6.15)]"); _r("def soft(o): return [o[0]]+rnd(o, 2)[1:-1]+[o[-1]]", "def soft(o): return [o[0]]+rnd(o, 1)[1:-1]+[o[-1]]")
_r("RAIL1 = False", "RAIL1 = True"); _r("T1 = (6.7, 19.2, 3.6)", "T1 = (5.7, 19.4, -.6)"); _r("SL = (5.6, -6.6)", "SL = (5.0, -6.9)"); _r("WO = [(0, -9.9), (3.4, -9.9), (5.9, -9.2), (7.4, -7.4), (7.6, -5.0), (7.0, -3.2), (5.6, -2.2), (4.6, -1.9)]", "WO = [(0, -9.4), (3.2, -9.4), (5.3, -8.9), (6.5, -7.6), (6.7, -5.4), (6.2, -3.8), (5.0, -3.0), (4.2, -2.8)]")
_r("s*6.6, y, -4.3, s*1.6)", "s*5.8, y, -4.6, s*1.6)"); _r("RO = [(0, -7.0), (3.2, -6.8), (5.0, -5.4), (5.7, -2.6), (5.7, 2.0), (4.8, 5.3), (2.2, 8.0), (0, 8.35)]", "RO = [(0, -7.0), (3.2, -6.8), (4.9, -5.4), (5.5, -2.6), (5.5, 1.6), (5.1, 4.2), (3.2, 6.5), (0, 6.8)]")
_r("8.0)]; ports_(B, S, 20.1" if False else "ports_(B, S, 20.1", "ports_(B, S, 20.1"); _r("x, z = 3.75, 5.6; c", "x, z = 4.05, 4.3; c"); _r("z = 6.35; B.lathe([(1.25, y)", "z = 5.1; B.lathe([(1.25, y)"); _r("s*2.6, y, 6.5, s*.4, 2, 1.0", "s*2.3, y, 5.9, s*.4, 2, 1.0"); _r("ha_director(B, 0, y+1.16, z, 0)", "B.lathe([(1.0, y+1.18), (.96, y+2.0), (.8, y+2.2), (0, y+2.3)], 0, 0, z, 'y', 40, 'grey'); arm_rf(B, 0, y+1.72, z, 3.6, .17)")
_r("7.2), (CB-.1, 7.0)", "6.35), (CB-.1, 5.95)"); _r("s*1.0, CB, 7.0, 0, 3, 1.0", "s*1.0, CB, 5.4, 0, 3, 1.0"); _r("s*(4.45-.42*max(0, z-2)), CB, z", "s*(4.1-.42*max(0, z-2)), CB, z-.6"); _r("tb.compass_stand_(B, 0, CB, 5.4)", "tb.compass_stand_(B, 0, CB, 4.2)"); _r("(s*4.5, z), .1)", "(s*4.2, z), .1)"); _r("T(s*4.62, y, z-1.6)", "T(s*4.4, y, z-1.6)")
# one hood behind and over another up either flank, instead of the pair
_i = _s.index("        # two hoods side by side on one pod"); _j = _s.index("        # the horns' deck"); _s = _s[:_i]+"""        for x, v, z, a in ((4.35, 26.2, .5, 1.45), (4.15, 27.5, -1.9, 1.7), (3.6, 28.9, -4.0, 2.2)):      # a hood on each step
            c = [(s*x+1.06*math.sin(t), z+1.06*math.cos(t)) for t in [2*pi*i/36 for i in range(36)]]; pod(B, c, v, 1.7, (s*3.2, z*.7), .25); B.prism(c, v-.03, v+.02, 'grey'); hood(B, s*x, v+.02, z, s*a, .98, 1.95); B.beam((s*2.8, v+.6, z*.8), (s*x, v+.6, z), .5, 1.1, 'grey')
"""+_s[_j:]
_r("q = [(3.1, -.9), (5.0, -.5), (6.0, .5), (6.0, 1.9), (5.0, 2.7), (2.7, 2.9)]", "q = [(3.1, -.9), (4.8, -.5), (5.6, .4), (5.6, 1.9), (4.7, 2.7), (2.7, 2.9)]"); _r("horn22(B, s*5.1, HN+.15, 1.9, s*.55); horn22(B, s*5.2, HN+.15, .3, s*2.1)", "horn22(B, s*4.8, HN+.15, 1.9, s*.55); horn22(B, s*4.9, HN+.15, .3, s*2.1)")
_r("arm_rf(A, 0, yr, .1, 15.2, .5)", "arm_rf(A, 0, yr, .1, 11.4, .42)"); _r("(s*5.6, yr+(.42 if v > 0 else -.44), .1+(.24 if z > 0 else -.24))", "(s*4.4, yr+(.36 if v > 0 else -.38), .1+(.2 if z > 0 else -.2))"); _r("((3.9, .46, -.85), (5.6, -.44, -.14))", "((3.9, .4, -.5), (4.4, -.38, -.1))"); _r("(3.9, -.52, -.85)", "(3.6, -.5, -.7)"); _r("for x in (4.0, 6.4)]; A.box(3.6, .1, .3, s*5.2, yr+1.02, .1, .02, 'grey'); radar21(A, s*5.2, yr+1.08, .2, 3.9, 1.35)", "for x in ()]; pass")
_r("ha_director" if False else "tower_ladders" if False else "    for f in (foot, wing_deck, compass, sights, shaft, fighting, top_): f(out)", "    for f in (foot, wing_deck, compass, prow, sights, shaft, fighting, top_, mast): f(out)")
_a = types.ModuleType('aki_bridge_for_b65'); _a.__file__ = _p; exec(compile(_s, _p, 'exec'), _a.__dict__)
globals().update({k: v for k, v in _a.__dict__.items() if not k.startswith('__')})
GP_ = (0, 20.2, 8.3)                                                                     # the triple 25 mm on her prow


def prow(out):
    """The platform that stands out ahead under her compass bridge for the triple 25 mm, on a stem and webs of plate; her high-angle directors on the cones at either hand."""
    B = P('Gun_Prow'); B.crease = 32; out.append(B); y = GP_[1]; q = [(3.3, 4.9), (3.6, 6.2), (3.1, 8.6), (1.9, 10.2), (0, 10.6)]; o = [q[0]]+rnd(q, 2)[1:]; f = whole(o); B.prism(f, y-.12, y-.002, 'grey', top=False); B.prism(f, y-.002, y, 'deck', bottom=False); tread(B, f, y, .62); B.tube([(x, y-.06, z) for x, z in f], .06, 6, 'grey'); bulwark(B, o, y, 1.05, closed=False); mats(B, [(x*1.02, z) for x, z in f][3:-3], y, 1.0, .13)
    for x in (-2.0, -.7, .7, 2.0): B.side([(5.2, y-.12), (9.6 if abs(x) < 1 else 8.4, y-.12), (9.4 if abs(x) < 1 else 8.2, y-.35), (7.0, y-1.3), (5.6, y-3.2)], .06, x, [[(6.2+.26*math.cos(a), y-.9+.26*math.sin(a)) for a in [2*pi*i/14 for i in range(14)]], [(7.4+.18*math.cos(a), y-.62+.18*math.sin(a)) for a in [2*pi*i/14 for i in range(14)]]], mat='grey')
    B.lathe([(1.1, 0), (1.1, .05), (1.0, .06), (0, .06)], 0, y-.02, GP_[2], 'y', 32, 'grey')
    for s in (1, -1):
        [B.locker(s*2.3, y, z, .85, .7, .45, s*pi/2, 'grey') for z in (6.0, 7.0)]; B.push(T(s*1.8, y+.06, 5.65)); B.door(0, 0, 0, 'z+', .62, 1.5); B.pop()
        x, v, z = T1; B.lathe([(1.3, v), (1.3, v+.1), (1.15, v+.16), (1.15, v+.5), (0, v+.5)], s*x, 0, z, 'y', 40, 'grey'); ha_director(B, s*x, v+.46, z, s*1.4)


def mast(out):
    """Her foremast: a pole on her sight deck behind the shaft and two legs that straddle the wing deck, a lamp platform, a loop and a mattress at its head, the yard."""
    A = P('Foremast'); A.crease = 34; out.append(A); y0 = L1; f, h = Vector((0, WD, -8.2)), Vector((0, 43.6, -8.8)); us.pole(A, tuple(f), tuple(h), table([(WD, .3), (36, .24), (43.6, .1)]), 16); on = lambda y: f.lerp(h, (y-f.y)/(h.y-f.y))
    for s in (1, -1):
        a, b = Vector((s*3.3, WD, -8.9)), on(37.6); A.tube([tuple(a), tuple(b)], .17, 14, 'grey'); [A.rod(tuple(a.lerp(b, t)), tuple(on(lerp(WD, 37.6, t))), .05, 7, 'grey') for t in (.3, .52, .72)]; [A.rod(tuple(a.lerp(b, t)), tuple(on(lerp(WD, 37.6, u))), .035, 6, 'grey') for t, u in ((.3, .52), (.52, .72))]
        for t in run_(.03, .95, .022): c = a.lerp(b, t); A.tube([(c.x+s*.15, c.y, c.z-.16), (c.x+s*.15, c.y, c.z+.16)], .013, 4, 'rail') if False else None
    for y in run_(WD+.4, 37.0, .36): c = on(y); A.tube([(-.2, y, c.z-.24), (-.2, y, c.z-.42), (.2, y, c.z-.42), (.2, y, c.z-.24)], .014, 4, 'rail')
    c = on(34.2); q = [(.3, c.z-1.9), (1.3, c.z-1.7), (1.5, c.z-.5), (1.1, c.z+.7), (.3, c.z+.9)]; deckp(A, q, 34.2, .09, .5); lines_on(A, [(x*.95, z) for x, z in mirror(q)]+[(q[0][0]*.95, q[0][1])], 34.2, every=.8); [A.rod((s*1.1, 34.12, c.z-1.2), (s*.2, 32.4, c.z-.1), .05, 7, 'grey') for s in (1, -1)]; lamp60(A, 0, 34.2, c.z-1.2, pi)
    c = on(38.2); radar21(A, 0, 38.0, c.z+.75, 3.2, 1.7); [A.beam((0, v, c.z), (0, v, c.z+.7), .1, .1, 'grey') for v in (38.1, 39.4)]; us.yard_on(A, 36.4, on(36.4).z-.2, 4.6, .08, (.3, .5, .7, .92)); us.yard_on(A, 41.0, on(41.0).z, 2.0, .05, (.5, .9))
    c = on(42.2)
    for a in (0, pi/2): A.push(T(0, 42.2, c.z) @ RY(a)); A.tube([(.45*math.sin(t), .45*math.cos(t), 0) for t in [2*pi*i/22 for i in range(22)]], .028, 6, 'grey', closed=True); A.pop()


_a.prow, _a.mast = prow, mast
Z0, DY = 24.0, -5.7
def shifted(B, dy, dz):
    def back(q):
        if isinstance(q, (tuple, list)): return (q[0], q[1]+dy, q[2]+dz) if len(q) == 3 and all(isinstance(v, (int, float)) for v in q) else type(q)(back(v) for v in q)
        return q
    for p in B: p.V = [(x, y+dy, z+dz) for x, y, z in p.V]; p.rec = [(r[0], *map(back, r[1:])) for r in p.rec]
    return B
def tower_(out): _a.LAMPS.clear(); B = []; _a.tower(B); out += shifted(B, DY, Z0)


VIEWS = {'all': ((-34, 26, 70), (0, 21, 24), 42), 'front': ((0, 24, 88), (0, 22, 24), 28), 'side': ((62, 22, 22), (0, 22, 22), 30), 'aft': ((30, 28, -10), (0, 21, 20), 44), 'close': ((18, 20, 48), (0, 20, 26), 46), 'top': ((14, 41, 44), (0, 30, 24), 44)}


def build():
    out = []; tower_(out); return out, {}
