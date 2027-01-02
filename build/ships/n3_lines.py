"""The N3's lines: the 18-inch battleship the Admiralty drew beside the G3 in 1921 and never ordered. The plan of her deck, her sheer
and her raked stem are read off a drawing of the design (Tzoli's, of 1921 and as she might have been modernised in 1938). No body
plan of hers was to be had, so what lies between is *worked out*: sections of the Lion's (lion_lines.py) set to the N3's keel,
deck and breadth at each place along her, her after body the G3's (g3_lines.py), whose sister design she was, fuller than either for a
ship of twenty-three knots. 820 ft over all, 106 ft across, floating at 33 ft, 48,500 tons normal, 51,300 tonnes at 33 ft. In feet: frames aft of the tip of her
stem, heights over her keel."""
from kitship import table
from hullform import Form
import lion_lines as ln

FT = .3048; DR = 33.0; F0 = 410.0
KEEL = [(0, 0), (12.8, 0), (738, 0), (742, 3.0), (747, 6.6), (754, 9.6), (762, 11.2), (769, 12.4), (776, 14.6), (783, 18.0), (790, 20.6), (798, 21.6), (818, 22.6), (822, 22.8)]
DECK = [(0, 57.6), (34.3, 56.9), (64, 56.3), (123.2, 55.4), (182.4, 54.7), (241.6, 54.2), (330.5, 53.9), (420, 53.9), (560, 54.2), (680, 54.9), (760, 55.5), (820, 55.9)]
EDGE = [(10.7, 3.3), (34.3, 8.8), (64, 15.2), (93.6, 21.1), (123.2, 26.6), (161.7, 33.0), (212, 38.7), (241.6, 41.8), (271.2, 44.8), (300.8, 47.2), (330.5, 49.4), (368.9, 51.2), (419.3, 52.3), (448.9, 52.8), (510.8, 52.8), (565.9, 52), (621, 50), (676.1, 46.1), (717.4, 41.7), (747.7, 36.7), (786.3, 26.6), (805, 19.4), (819, 13.8), (822, 12.8)]
END = dict(stem=[(0, 12.8), (57.6, 0)], stern=[(22.7, 818.2), (25, 818.8), (34, 819.2), (55.9, 820)])
k_, d_, e_ = table(KEEL), table(DECK), table(EDGE); K0 = ln.L0; kk, kd = table(ln.KEEL), table(ln.DECK); lerp = lambda a, b, t: a+(b-a)*t
twin = table([(0, 0), (12.4, 11.4), (100, 111), (205, 228), (410, 393), (580, 548), (670, 630), (738, 703), (762, 728), (783, 752), (811, 780)])          # the place along the Lion that answers to each frame


def sec(q):
    p = twin(q); foot = K0.foot(p); r = []; at = lambda u: K0.b(p, max(0, min(1, K0.share(p, lerp(kk(p), kd(p), u), foot)))); rd = e_(q)/max(at(1), .1); rb = 52.35/52.0
    for i in range(45): u = (i/44)**1.25; w = max(0, min(1, (q-740)/70)); r.append((lerp(k_(q), d_(q), u), max(0, at(u)*lerp(rb, rd, u**1.2)*lerp(1, lerp(.7, 1, min(1, (u/.85)**1.3)), w))))
    return r


AT = [17.5, 26, 37, 50, 66, 84, 104, 126, 150, 176, 204, 234, 266, 300, 336, 374, 414, 454, 494, 530, 564, 596, 626, 652, 676, 698, 718, 734, 748, 762, 776, 788, 800, 811]
PLAN = [(0, .97), (.1, .98), (.5, .992), (1.4, 1.0), (3, 1.0), (14, 1.0)]          # a flat transom all but upright, hard at its corners, as the owner's pictures have her (2 Jan 2027)
S = {q: sec(q) for q in AT}
L = Form(S, keel=KEEL, deck=DECK, plan=PLAN, space=FT, f0=F0, base=-DR*FT, k0=(0, 22.7), bar=.45, **END)
STATIONS = [0, .8, 2, 3.8, 6, 9, 13, 18, 24, 31, 39, 48, 58, 69, 81, 93, 106, 120, 134, 149, 164, 180, *range(196, 640, 15), 650, 662, 674, 686, 698, 709, 719, 729, 738, 745, 752, 759, 766, 773, 780, 787, 794, 801, 807]
STERN = [5.4, 4.2, 3.1, 2.2, 1.5, .95, .55, .3, .12, 0]
if __name__ == '__main__':
    v = wp = 0; dr = DR*FT; T_ = 124.9
    for i in range(500):
        z = -T_+2*T_*(i+.5)/500; a = 0
        for j in range(80): y = -dr+dr*(j+.5)/80; a += (L.half(z, y) if y > L.y(L.foot(L.f(z))) else 0)*dr/80*2
        v += a*2*T_/500; wp += 2*L.half(z, 0)*2*T_/500
    print('tonnes', round(v*1.026), 'waterplane', round(wp), 'beam', max(2*L.half(-8, -dr+h/10) for h in range(160)))
    for z in (123, 120, 118, 104, 80, 60, 30, 0, -40, -70, -95, -104, -112, -118, -122): print(z, 'deck', round(L.edge(z), 2), round(L.sheer(z), 2), [round(float(L.half(z, y)), 2) for y in (6, 3, 0, -3, -6, -8, -9.6)])
