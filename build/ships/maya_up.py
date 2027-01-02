"""(Remodeled) Steel Currents: Naval Battles. The Maya's upperworks. Her owner's pictures are of her sister the Takao, and what the two shared (tower, foremast, funnels and the houses under them, boats, the deck for
her aeroplanes) is read out of takao_up.py, which was traced off them. What is hers alone is here: the stepped decks for light guns where her third turret stood, the high-angle twin out on either side of them, triples
where her sister had twins, and her mainmast, which stayed close abaft her funnels, a leg either side of her after director, its crane reaching aft over her boats. z from her middle, y from her waterline."""
import os, types
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'takao_up.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r('(3.95, 9.15, -12.85)', '(5.15, 9.8, -12.85)')                                                                                   # the cups by her after director, further out and higher
_r('(1.92, SD-.03), (1.8, 12.1), (2.0, 12.16)], 52); drum(A, 0, z, [(1.7, 12.05), (2.38, 12.18), (2.38, 12.26), (0, 12.28)], 12); A.lathe([(2.34, 12.285)', '(1.66, SD-.03), (1.56, 12.1), (1.74, 12.16)], 52); drum(A, 0, z, [(1.5, 12.05), (1.96, 12.18), (1.96, 12.26), (0, 12.28)], 12); A.lathe([(1.92, 12.285)')
_r("A.door(0, SD+.06, z-1.9, 'z-', .7, 1.6)", "A.door(0, SD+.06, z+1.64, 'z+', .7, 1.6)"); _r('eye(A, s*1.84*math.sin(a), y, z+1.84*math.cos(a), s*a, .15)', 'eye(A, s*1.6*math.sin(a), y, z+1.6*math.cos(a), s*a, .15)'); _r('(s*1.6, y-.05, z), (s*x, y-.05, z), 1.3', '(s*1.4, y-.05, z), (s*x, y-.05, z), 1.0')
# her boats, clear of the post; the small one is left out
_r('covered(A, s*2.35, a+.5, -22.4, 10.2, 2.5, False)', 'covered(A, s*2.35, a+.5, -23.1, 8.8, 2.4, False)')
_i = _s.index('    open_boat(A, 1.0, MD(1, -17)'); _s = _s[:_i]+_s[_s.index('def covered(', _i):]
# her mainmast: turned about, so that its crane lies aft
_r("M = P('Mainmast'); M.crease = 30; out.append(M); y0, F, H = 6.3, -40.1, 22.0", "M = P('Mainmast'); M.crease = 30; out.append(M); M.push(T(0, 0, -55.6) @ RY(pi)); y0, F, H = 6.42, -40.1, 22.0"); _r('lerp(2.3, .4, (y-y0)/(H-y0))', 'lerp(3.65, .4, (y-y0)/(H-y0))')
_r("M.tube([(0, y0-.05, F), (0, H, fz(H))]", "M.tube([(0, MD(0, -15.5)-.05, F), (0, H, fz(H))]")
_i = _s.index('        for a, b in ((6.5, 8.3), (8.3, 10.4)): M.beam((0, a, F)'); _j = _s.index('    # its stages, one over another'); _s = _s[:_i]+"        for a, b in ((14.9, 16.3), (16.3, 18.4)): M.rod((0, a, fz(a)), tuple(lg(s, b)), .05, 6, 'grey'); M.rod((0, b, fz(b)), tuple(lg(s, a)), .05, 6, 'grey'); M.rod((0, b, fz(b)), tuple(lg(s, b)), .08, 8, 'grey')\n        M.lathe([(.45, 0), (.45, .06), (.3, .16)], s*3.65, y0, -42.85, 'y', 20, 'grey')\n"+_s[_j:]
_r('((13.1, -40.6, -43.9, 1.05), (16.5, -40.7, -42.5, .75))', '((16.5, -40.7, -42.5, .75),)'); _r('    scope(M, 0, 13.1, -43.3, pi); ', '    ')
_r("e.y-2.35, e.z+.1, 1.0)\n", "e.y-2.35, e.z+.1, 1.0)\n    M.pop()\n")
_k = _s.index('def rigging(out)'); _t = _s[_k:]
for _a, _b in (('(s*1.1, 31.25, -39.5)', '(s*1.1, 31.25, -16.1)'), ('(s*.3, 27.9, -41.6)', '(s*.3, 27.9, -14.0)'), ('(s*3.6, 27.0, -44.45)', '(s*3.6, 27.0, -11.15)'), ('(s*.9, 13.9, -43.6)', '(s*.6, 17.4, -13.3)'), ('(0, 33.2, -41.7)', '(0, 33.2, -13.95)'), ('(0, 29.5, -44.1)', '(0, 29.5, -11.5)')): _t = _t.replace(_a, _b)
_s = _s[:_k]+_t
exec(compile(_s, _p, 'exec'), globals())
from vanguard_up import fin

HX, HZ = 6.3, 39.6                                                                          # the high-angle twin where her third turret stood, its pan over her deck
T1, T2, TH = 6.95, 9.15, .92                                                                # the two stepped decks, their screens
Y3 = lambda: MD(HX, HZ)+1.0
TR = [(0, T1, 41.3), (1.85, T2, 36.55)]
def gun_decks(out):
    A = P('Fore_Gun_Decks'); A.crease = 30; out.append(A); lo = lambda x, z: MD(x, z)-.06
    for q, y, y0 in (([(1.5, 43.4), (2.9, 42.5), (3.35, 41.2), (3.35, 33.6)], T1, None), ([(2.1, 38.6), (3.3, 37.9), (3.75, 36.9), (3.95, 34.4), (3.95, 32.7)], T2, T1)):
        b = both_(q); i = both_([(x-.5 if y0 else x, z-.45 if y0 and k < 3 else z) for k, (x, z) in enumerate(q)]); A.wall(i, lo if y0 is None else y0-.02, y-.08, .05); slab(A, b, y, .12); r = b; A.wall(r, y-.1, y+TH, .045); A.tube([(x, y+TH, z) for x, z in r], .045, 6, 'grey')
        for s in S_:
            for k in range(1, len(q)-1): x, z = q[k]; fin(A, [(s*(x-.03), y, z), (s*(x-.03), y+TH-.06, z), (s*(x-.42), y, z-.12)])
    for s in S_:
        for z in (40.0, 37.4, 35.4): eye(A, s*3.38, 5.8, z, s*pi/2, .14)
        A.door(s*3.38, MD(3.4, 38.7)+.08, 38.7, 'x+' if s > 0 else 'x-', .68, 1.5); A.rungs(s*1.0, T1+.1, T2+.6, 38.2, 'z+', .4, .33, .12)
        x, z, y = s*HX, HZ, Y3(); drum(A, x, z, [(1.95, MD(HX, HZ)-.25), (1.95, y-.35), (2.5, y-.12), (2.55, y-.05), (2.55, y), (0, y)], 48); o = ngon(x, z, 2.68, 8); slab(A, o, y+.01, .12); scr_(A, o, y-.1, y+.95, True)
        for a in (.6, 1.6, 2.6): A.box(.9, .5, .42, x+s*2.12*math.sin(a)*-1, y+.28, z+2.12*math.cos(a), .03, 'grey', RY(-s*a))
        for zz in (43.6, 35.6): A.box(.8, .55, .55, s*7.0, MD(7, zz)+.27, zz, .03, 'grey')
    for x, y, z in ((0, T1, 41.3), (1.85, T2, 36.55), (-1.85, T2, 36.55)): A.lathe([(1.15, 0), (1.15, .03), (1.05, .035)], x, y, z, 'y', 30, 'grey')
