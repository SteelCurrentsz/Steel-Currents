"""The G3's lines: the battlecruiser the Admiralty ordered in October 1921 and gave up at Washington. Her outline in profile
(her raked stem, the sheer of her forecastle deck, her keel's cut-up, her rudder, her transom) and the plan of her deck are
read off the Admiralty's own sheet of her, "1921-22 Capital Ships, Armour and Protection", a sixteenth of an inch to the foot
(National Maritime Museum, Greenwich). That sheet has no body plan, so what lies between is *worked out*: sections of the
Lion's (lion_lines.py, off that class's own sheer drawing: the same navy's next fast capital ship with a transom) set to the
G3's keel, deck and breadth at each place along her. 856 ft over all, 106 ft across, floating at 32 ft 6 in, 48,400 tons.
In feet: frames aft of the tip of her stem, heights over her keel. Her belt was inside her, so her side is plain."""
from kitship import table
from hullform import Form
import lion_lines as ln

FT = .3048; DR = 32.5; F0 = 428.0
KEEL = [(0, 0), (12.4, 0), (775.8, 0), (780, 3.0), (785, 6.6), (792, 9.6), (800, 11.2), (807, 12.4), (814, 14.6), (821, 18.0), (828, 20.6), (836, 21.8), (848, 22.5), (856, 22.9)]
DECK = [(0, 58.3), (60, 57.0), (140, 55.4), (229, 54.2), (320, 53.5), (428, 53.2), (560, 53.4), (680, 53.9), (780, 54.8), (856, 55.8)]
EDGE = [(12, 2.9), (21.2, 5.5), (40.9, 10.2), (50.7, 12.8), (62.2, 16.0), (72, 18.6), (95, 23.6), (119.6, 28.2), (141, 31.8), (162, 35.0), (195, 39.3), (231, 43.0), (264, 45.9), (297, 48.4), (329.6, 50.2), (369, 51.8), (400, 52.5), (439, 52.8), (485, 52.4), (533, 51.0), (592, 48.4), (651, 44.3), (694, 40.2), (746, 34.0), (805.6, 24.9), (830, 19.2), (849.6, 14.9), (856, 13.5)]
END = dict(stem=[(0, 12.4), (58.3, 0)], stern=[(22.6, 848.2), (25, 848.8), (34, 849.1), (55.8, 849.7)])
k_, d_, e_ = table(KEEL), table(DECK), table(EDGE); K0 = ln.L0; kk, kd = table(ln.KEEL), table(ln.DECK); lerp = lambda a, b, t: a+(b-a)*t
twin = table([(0, 0), (12.4, 11.4), (120, 111), (240, 221), (428, 393), (600, 548), (700, 638), (775.8, 703), (800, 728), (821, 752), (848, 780)])          # the place along the Lion that answers to each frame


def sec(q):
    p = twin(q); foot = K0.foot(p); r = []; at = lambda u: K0.b(p, max(0, min(1, K0.share(p, lerp(kk(p), kd(p), u), foot)))); rd = e_(q)/max(at(1), .1); rb = 52.35/52.0
    for i in range(45): u = (i/44)**1.25; w = max(0, min(1, (q-770)/70)); r.append((lerp(k_(q), d_(q), u), max(0, at(u)*lerp(rb, rd, u**1.2)*lerp(1, lerp(.7, 1, min(1, (u/.85)**1.3)), w))))
    return r


AT = [17.5, 26, 37, 50, 66, 84, 104, 126, 150, 176, 204, 234, 266, 300, 336, 374, 414, 454, 494, 534, 572, 608, 642, 672, 698, 722, 744, 764, 780, 794, 808, 822, 836, 848]
PLAN = [(0, .97), (.1, .98), (.5, .992), (1.4, 1.0), (3, 1.0), (14, 1.0)]          # a broad flat transom with a hard corner down either side, standing all but upright seven feet short of the sheet's, as the owner's pictures have her (2 Jan 2027)
S = {q: sec(q) for q in AT}
L = Form(S, keel=KEEL, deck=DECK, plan=PLAN, space=FT, f0=F0, base=-DR*FT, k0=(0, 22.6), bar=.45, **END)
STATIONS = [0, .8, 2, 3.8, 6, 9, 13, 18, 24, 31, 39, 48, 58, 69, 81, 93, 106, 120, 134, 149, 164, 180, *range(196, 680, 15), 690, 702, 714, 726, 738, 749, 759, 768, 776, 783, 790, 797, 804, 811, 818, 825, 832, 838]
STERN = [5.4, 4.2, 3.1, 2.2, 1.5, .95, .5, .2, .03, 0]
if __name__ == '__main__':
    v = wp = 0; dr = DR*FT; T_ = 130.4
    for i in range(500):
        z = -T_+2*T_*(i+.5)/500; a = 0
        for j in range(80): y = -dr+dr*(j+.5)/80; a += (L.half(z, y) if y > L.y(L.foot(L.f(z))) else 0)*dr/80*2
        v += a*2*T_/500; wp += 2*L.half(z, 0)*2*T_/500
    print('tonnes', round(v*1.026), 'waterplane', round(wp), 'beam', max(2*L.half(-8, -dr+h/10) for h in range(160)))
    for z in (129, 126, 118, 104, 80, 60, 30, 0, -40, -70, -95, -110, -118, -124, -128): print(z, 'deck', round(L.edge(z), 2), round(L.sheer(z), 2), [round(float(L.half(z, y)), 2) for y in (6, 3, 0, -3, -6, -8, -9.6)])
