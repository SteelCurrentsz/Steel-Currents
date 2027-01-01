"""The Leviathan's lines. She is an invented ship: a British super heavy cruiser such as the Admiralty talked of in 1940 (Churchill's
9.2-inch cruiser) and never drew to a finish, 210 m over all, 28.4 m across, floating at 7.3 m. So her lines are *made up* for her on
her navy's practice of the forties: sections of the Lion's (lion_lines.py, off that class's own sheer drawing) set to a longer and
finer cruiser's keel, sheer and deck, with a flared bow carried high and the flat transom of the Vanguard. In feet: frames aft of the
tip of her stem, heights over her keel."""
from kitship import table
from hullform import Form
import lion_lines as ln

FT = .3048; DR = 23.95; F0 = 344.5
KEEL = [(0, 0), (17, 0), (604, 0), (609, 1.4), (616, 3.6), (626, 6.6), (636, 9.4), (646, 12.2), (656, 14.8), (668, 17.0), (680, 18.2), (689, 18.8)]
DECK = [(0, 56.2), (50, 53.0), (110, 50.0), (180, 47.6), (260, 46.1), (344, 45.6), (460, 45.6), (560, 45.8), (640, 46.2), (689, 46.6)]
EDGE = [(12, 3.6), (28, 7.4), (46, 11.4), (66, 15.6), (90, 20.4), (116, 25.4), (144, 30.2), (174, 34.8), (206, 38.8), (240, 42.0), (276, 44.4), (312, 45.9), (344, 46.4), (390, 46.4), (430, 45.7), (476, 43.8), (520, 40.8), (560, 36.9), (600, 31.9), (636, 26.4), (664, 21.4), (689, 16.6)]
END = dict(stem=[(0, 17.0), (18, 10.6), (30, 7.2), (56.2, 0)], stern=[(18.8, 686.0), (30, 687.2), (46.6, 689.0)])
k_, d_, e_ = table(KEEL), table(DECK), table(EDGE); K0 = ln.L0; kk, kd = table(ln.KEEL), table(ln.DECK); lerp = lambda a, b, t: a+(b-a)*t
twin = table([(0, 0), (17, 12.6), (100, 111), (196, 221), (344, 393), (474, 548), (550, 638), (604, 703), (630, 728), (656, 752), (685, 782)])          # the place along the Lion that answers to each frame


def sec(q):
    p = twin(q); foot = K0.foot(p); r = []; at = lambda u: K0.b(p, max(0, min(1, K0.share(p, lerp(kk(p), kd(p), u), foot)))); rd = e_(q)/max(at(1), .1); rb = 46.6/52.0
    for i in range(45): u = (i/44)**1.25; r.append((lerp(k_(q), d_(q), u), max(0, at(u)*lerp(rb, rd, u**1.35))))
    return r


AT = [21, 29, 39, 51, 65, 81, 99, 119, 141, 165, 191, 219, 249, 281, 314, 348, 382, 416, 449, 480, 508, 534, 557, 578, 596, 610, 623, 636, 649, 662, 674, 685]
PLAN = [(0, .985), (.1, 1.0), (10, 1.0)]
S = {q: sec(q) for q in AT}
L = Form(S, keel=KEEL, deck=DECK, plan=PLAN, space=FT, f0=F0, base=-DR*FT, k0=(0, 18.8), bar=.45, **END)
STATIONS = [0, .8, 2, 3.8, 6, 9, 13, 18, 24, 31, 39, 48, 58, 69, 81, 93, 106, 119, 132, 146, 160, 174, *range(188, 560, 14), 566, 576, 586, 595, 603, 610, 617, 624, 631, 638, 645, 652, 659, 666, 673, 679, 685]
STERN = [0]
if __name__ == '__main__':
    v = wp = 0; dr = DR*FT; T_ = 105.0
    for i in range(500):
        z = -T_+2*T_*(i+.5)/500; a = 0
        for j in range(80): y = -dr+dr*(j+.5)/80; a += (L.half(z, y) if y > L.y(L.foot(L.f(z))) else 0)*dr/80*2
        v += a*2*T_/500; wp += 2*L.half(z, 0)*2*T_/500
    print('tonnes', round(v*1.026), 'waterplane', round(wp), 'beam', max(2*L.half(-8, -dr+h/10) for h in range(160)))
    for z in (104, 101, 95, 85, 65, 45, 25, 0, -30, -55, -75, -85, -92, -99, -104): print(z, 'deck', round(L.edge(z), 2), round(L.sheer(z), 2), [round(float(L.half(z, y)), 2) for y in (6, 3, 0, -3, -5, -6.2, -7)])
