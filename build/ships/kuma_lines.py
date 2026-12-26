"""Lines of the Navy's 5,500-ton light cruisers of 1920, as the Kitakami floated after 1941: 162.15 m over all, 14.2 m of beam, 4.8 m
of draught. Drawn for the game round the class's published figures and photographs of her sisters on the slip and in dry dock: a
spoon bow, a forecastle that ends abreast the first of three funnels, a flat run of side, a rounded cruiser stern over a cut-up
deadwood. `lines(...)` draws the same form to another ship's size. Metres: a frame is a metre, frame 0 at the head of her stem;
heights are over her keel."""
from hullform import Broken, FT
from kitship import table

LOA, BEAM, T0 = 162.15, 14.2, 4.8
KEEL = [(6.9, 1.2), (7.8, .62), (9.2, .25), (11.5, .04), (14, 0), (126, 0), (134, .35), (141, 1.12), (147, 2.05), (152, 2.9), (156.5, 3.72), (158.6, 4.1)]
DECK = [(0, 12.7), (6, 12.34), (14, 11.95), (24, 11.66), (36, 11.5), (61.6, 11.3), (162.15, 11.2)]
MAIN = [(0, 9.0), (60, 8.76), (130, 8.7), (162.15, 8.95)]
WL = [(3.6, 0), (6, .5), (10, 1.3), (16, 2.45), (23, 3.7), (31, 4.95), (40, 6.0), (50, 6.7), (60, 7.02), (72, 7.1), (92, 7.1), (104, 6.95), (114, 6.5), (123, 5.85), (132, 4.95), (140, 3.95), (147, 2.9), (153, 1.8), (157, .95), (160, .25)]
SIDE = [(60, 7.02), (72, 7.1), (92, 7.1), (104, 7.05), (114, 6.85), (123, 6.5), (132, 5.95), (140, 5.25), (147, 4.45), (153, 3.5), (158, 2.35), (161, 1.2), (162.15, .55)]
FORE = [(0, .16), (1, .82), (3, 1.52), (6, 2.32), (11, 3.36), (18, 4.45), (26, 5.45), (35, 6.2), (45, 6.72), (55, 6.98), (62, 7.05), (162.15, 7.1)]
SOFT = table([(0, 0), (12, 0), (24, .08), (36, .3), (48, .62), (60, .85), (72, .92), (92, .92), (104, .78), (116, .46), (130, .2), (144, .1), (162, .1)])
VEE = table([(0, .72), (12, .66), (28, .6), (55, .58), (110, .58), (130, .52), (146, .42), (162, .4)])
HOLLOW = table([(0, 1.7), (10, 1.6), (22, 1.4), (38, 1.15), (62, 1.0), (162, 1.0)])
FR = [8.5, 12, 16, 21, 27, 34, 42, 50, 56, 61.6, 68, 76, 84, 92, 101, 110, 119, 127, 135, 142, 148, 153, 157.5]
STEM = [(1.2, 6.9), (2.4, 5.45), (3.6, 4.4), (4.8, 3.6), (6.5, 2.62), (8.2, 1.76), (10, 1.0), (11.6, .36), (12.7, 0)]
STERN_ = [(4.1, 158.6), (4.8, 159.95), (5.7, 160.95), (6.9, 161.72), (8.2, 162.08), (8.95, 162.15), (11.2, 162.15)]
STATIONS_ = [0, .25, .6, 1.1, 1.8, 2.7, 3.8, 5.2, 7, 9.2, 12, 15, 18.5, 22, 26, 30, 34, 38, 42, 46, 50, 54, 57.5, 60, 61.6, 63.5, 67, 71, 76, 81, 86, 91, 96, 101, 106, 111, 116, 120.5, 125, 129, 133, 137, 140.5, 144, 147, 150, 152.5, 154.5]
STERN = [6.8, 5.8, 4.9, 4.1, 3.4, 2.75, 2.15, 1.65, 1.2, .85, .55, .32, .16, .06, .01, 0]


def lines(loa=LOA, beam=BEAM, draught=T0, brk=61.6, up=1.0, deck=None, main=None, f0=None, rows=None):
    """The form at another length, breadth and draught; `up`, how the freeboard is scaled; `deck` and `main`, sheer lines of its own; `f0`, the frame amidships; `rows`, another
    ship's half breadths at her waterline and her decks and her rise of keel, at her own frames in her own metres; her stem as (height, frame), how round
    (`soft`) and how hollow (`vee`) she is under water, where a bulb fills out her forefoot."""
    kz, kx, ky = loa/LOA, beam/BEAM, draught/T0; h = lambda v: v*ky if v < T0 else draught+(v-T0)*up; at = lambda f: f/kz
    rows = rows or {}; KL_ = rows.get('keel') or [(a*kz, h(b)) for a, b in KEEL]; own = lambda k, g: table(rows[k]) if k in rows else (lambda f: g(at(f))*kx); keel = table(KL_); dk = deck or [(a*kz, h(b)) for a, b in DECK]; mn = main or [(a*kz, h(b)) for a, b in MAIN]; D, M = table(dk), table(mn); wl, sd, fo = own('wl', table(WL)), own('side', table(SIDE)), own('fore', table(FORE)); soft, vee = (table(rows[k]) if k in rows else g for k, g in (('soft', None), ('vee', None))); M_ = lambda rows: [(a, b/FT) for a, b in rows]
    def section(f):
        q = at(f); k, d, md = keel(f), D(f), M(f); w = wl(f); m, e, r = soft(f) if soft else SOFT(q), vee(f) if vee else VEE(q), HOLLOW(q); out = []
        for u in (0, .025, .06, .11, .18, .27, .38, .5, .63, .77, .89, 1.0): b = (1-m)*u**e+m*(1-(1-u)**4.6)**.5; out.append((k+(draught-k)*u, max(.1, w*b)))
        if f <= brk: t = fo(f); out += [(draught+(d-draught)*v, w+(t-w)*(v**r*.55+v*.45)) for v in (.12, .28, .46, .64, .82, 1.0)]
        else: t = sd(f); out += [(draught+(md-draught)*v, w+(t-w)*(1-(1-v)**1.5)) for v in (.2, .4, .6, .8, 1.0)]+[(d, t)]
        return [(a/FT, b/FT) for a, b in out]
    fr = sorted({min(f*kz, 157.5*kz) for f in FR if abs(f*kz-brk) > 1.5} | {brk}); top = dk[0][1]
    st = [(a/FT, b) for a, b in rows['stem']] if 'stem' in rows else [(h(a)/FT, b*kz) for a, b in STEM[:-1]]+[(top/FT, 0)]; sn = [(h(a)/FT, b*kz) for a, b in STERN_[:-1]]+[(D(loa)/FT, loa)]
    L = Broken({f: section(f) for f in fr}, keel=[(a, b/FT) for a, b in KL_], deck=M_(dk), main=M_(mn), brk=brk, camber=.02, stem=st, stern=sn, plan=[(0, 0), (.03, .1), (.1, .2), (.25, .34), (.5, .5), (.9, .68), (1.4, .86), (2.1, 1.06), (3.0, 1.27), (4.2, 1.5)], space=1.0, f0=loa/2 if f0 is None else f0, base=-draught, k0=(KL_[0][1]/FT if 'stem' in rows else h(1.2)/FT, h(4.1)/FT), bar=.14)
    s = sorted({f*kz for f in STATIONS_ if abs(f*kz-brk) > .9} | {brk}); return L, s, STERN


if __name__ == '__main__':
    import numpy as np
    for a in ((LOA, BEAM, T0),): 
        L, _, _ = lines(*a); A = []; zs = np.arange(-a[0]/2+1, a[0]/2-3, .5)
        for z in zs: ys = np.linspace(-a[2], 0, 40); k = L.k(min(max(L.f(z), 6.9), 158.6))*FT-a[2]; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
        v = sum(A)*.5; print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/a[1]/a[2]), 'Cp %.3f' % (v/max(A)/a[0]))
