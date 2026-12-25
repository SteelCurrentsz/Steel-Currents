"""HMS Rodney's lines. Her outline in profile is her yard's own (Cammell Laird, Profile as fitted, an eighth of an inch to the
foot, 1928): her raked stem, her nearly level upper deck, her counter, her keel's cut-up and her rudder. Her deck's plan is
read off a plan of her as she was in 1942. No body plan of hers was to be had, so what lies between is *worked out*: sections of
the King George V's family (kgv_lines.py, off that ship's own body plan) set to the Rodney's keel, deck and breadth at each
place along her. 710 ft over all, 106 ft across, floating at 31 ft. In feet: frames aft of the tip of her stem, heights over
her keel. Her belt was inside her, so her side is plain."""
from kitship import table
from hullform import Form
import kgv_lines as kg

FT = .3048; DR = 31.0; FP = 7.1; LP = 660.0
KEEL = [(0, 0), (FP, 0), (612, 0), (618, .5), (625, 2.2), (641.7, 7.8), (657, 12.1), (661.5, 14.5), (664, 19.5), (667, 22.3), (682, 23.0), (698.6, 26.6), (704, 27.9), (707, 28.8)]
DECK = [(0, 58.4), (30, 57.95), (60, 57.5), (150, 56.7), (240, 56.3), (330, 56.15), (450, 56.2), (560, 56.4), (640, 56.7), (710.2, 57.2)]
EDGE = [(12.5, 6.05), (22.8, 8.35), (33, 11.6), (43.2, 14.8), (53.5, 17.0), (63.6, 18.9), (73.9, 21.1), (84.1, 23.4), (94.3, 25.65), (104.6, 27.75), (114.8, 29.9), (125, 32.0), (135.2, 33.9), (145.4, 35.75), (155.7, 37.5), (165.9, 39.0), (176, 40.4), (186.4, 41.85), (196.6, 43.15), (206.8, 44.35), (217, 45.4), (227, 46.35), (237.5, 47.25), (247.7, 48.1), (257.9, 48.85), (268, 49.5), (278.3, 50.05), (298.8, 51.0), (319.2, 51.75), (339.6, 52.3), (360, 52.7), (380, 52.95), (400, 53), (450, 53), (480, 52.95), (500, 52.6), (520, 51.9), (540, 50.8), (559.3, 49.1), (579, 46.6), (598.7, 43.0), (618.5, 38.5), (638.2, 33.1), (657.9, 26.5), (667.8, 22.8), (677.7, 18.7), (687.5, 14.3), (697.4, 9.6), (704, 5.4), (707, 3.2)]
END = dict(stem=[(0, 15.9), (2, 14.9), (10, 12.45), (27, 7.95), (58.4, 0)], stern=[(27.2, 701), (28.7, 707), (30, 709), (32.5, 710.2), (40, 708.7), (57.2, 705.4)])
k_, d_, e_ = table(KEEL), table(DECK), table(EDGE); K0 = kg.L0; kk, kd = table(kg.KEEL), table(kg.DECK)
TWIN = table([(0, 0), (FP, 5.2), (120, 131), (240, 264), (360, 394), (460, 502), (540, 588), (590, 640), (625, 676), (650, 700), (672, 719), (688, 731.5), (699.5, 739.6), (720, 744)])      # the place along the King George V that answers to each frame
twin = TWIN
def sec(q):
    p = twin(q); foot = K0.foot(p); d, r = d_(q), []; bd = K0.b(p, K0.share(p, kd(p), foot)); rd = e_(q)/max(bd, .1); rb = 53/51.56
    for i in range(45):
        u = (i/44)**1.25; h = lerp_(k_(q), d, u); b = K0.b(p, K0.share(p, lerp_(kk(p), kd(p), u), foot)); r.append((h, max(0, b*lerp_(rb, rd, u**1.15 if q < 330 else u**1.0))))
    return r
lerp_ = lambda a, b, t: a+(b-a)*t
AT = [17.5, 24, 33, 44, 58, 74, 92, 112, 134, 158, 184, 212, 242, 274, 308, 342, 376, 410, 444, 478, 508, 536, 562, 584, 604, 620, 634, 646, 656, 664, 672, 680, 688, 694, 699.5]
PLAN = [(0, 0), (.15, .22), (.5, .36), (1.2, .52), (2.4, .7), (4, .88), (6, 1.0), (12, 1.0)]
S = {q: sec(q) for q in AT}
L = Form(S, keel=KEEL, deck=DECK, plan=PLAN, space=FT, f0=355.1, base=-DR*FT, k0=(0, 28.6), bar=.45, **END)
STATIONS = [0, .8, 2, 3.8, 6, 9, 13, 18, 24, 31, 39, 48, 58, 69, 81, 93, 106, 119, 133, 147, 161, 176, 191, *range(206, 540, 14), 542, 552, 562, 572, 582, 592, 602, 611, 620, 629, 638, 646, 654, 661, 667, 673, 679, 685, 690, 694, 697, 699.5]
STERN = [4.4, 3.4, 2.5, 1.7, 1.15, .75, .45, .25, .1, 0]
if __name__ == '__main__':
    v = wp = 0; dr = DR*FT
    for i in range(500):
        z = -108.2+216.4*(i+.5)/500; a = 0
        for j in range(80): y = -dr+dr*(j+.5)/80; a += (L.half(z, y) if y > L.y(L.foot(L.f(z))) else 0)*dr/80*2
        v += a*216.4/500; wp += 2*L.half(z, 0)*216.4/500
    print('volume', round(v), 'tonnes', round(v*1.026), 'waterplane', round(wp), 'beam', max(2*L.half(-8, -dr+h/10) for h in range(150)))
    for z in (107, 104, 98, 85, 60, 30, 0, -40, -70, -90, -100, -105, -107): print(z, 'deck', round(L.edge(z), 2), [round(float(L.half(z, y)), 2) for y in (6, 3, 0, -3, -6, -8, -9.2)])
