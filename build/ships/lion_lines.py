"""HMS Lion's lines, read off the Admiralty's own sheer drawing of her class ("Lion" Class, Sheer Drawing, an eighth of an inch
to the foot, December 1938; National Maritime Museum, Greenwich): 740 ft between perpendiculars, 785 ft over all, 105 ft
across, ordinates thirty-seven feet apart. Laid over the King George V's body plan at her breadth her fore body lies on it to a
foot, fuller below and a little finer at her deck: those sections are the King George V's (kgv_lines.py), brought up to size and
corrected where the two part. Her after body is her own, wider at her deck, drawn out to a transom twenty-five feet across.
Everything is in feet: frames are feet aft of the tip of her stem, heights are over the underside of her keel. She floats at
30 ft, her deep load; her belt stands out of her side in a ledge along her main deck, as the King George V's did."""
from kitship import table
from hullform import Form, fair
import kgv_lines as K_

FT = .3048; TIP = 785*FT/2; F = lambda z: (TIP-z)/FT; DR = 30.0; st = lambda n: 5.2+37*(n-1) if n < 22 else 785.0
DK = {1: 57.0, 1.5: 56.3, 2: 55.5, 3: 54.6, 4: 53.7, 5: 52.95, 6: 52.4, 7: 52.25, 8: 52.2, 9: 52.2, 10: 52.2, 11: 52.2, 12: 52.2, 13: 52.2, 14: 52.2, 15: 52.2, 16: 52.25, 17: 52.3, 18: 52.4, 19: 52.6, 20: 52.85, 20.5: 53.0, 21: 53.15, 21.5: 53.4, 22: 53.8}
# how her sections part from the King George V's: (how much below, at ten feet up; at her deck), feet
OFF = {2: (.2, -.1), 3: (.7, -.6), 4: (.9, -.8), 5: (1.4, -.3), 6: (1.6, -.4), 7: (.6, -.5), 8: (.2, -.8), 9: (0, -.7), 10: (0, -.4), 11: (0, -.4), 12: (0, 0), 13: (0, -.3), 14: (0, -1.4), 15: (0, -1.4), 16: (0, -1.0), 17: (0, -.8)}
S_ = {}
for n, q in K_.S_.items():
    if n > 17 or n < 1.5: continue
    a, d = OFF.get(n, (0, 0)); g = DK[n]/q[-1][0]; r = []
    for h, b in q: H = h*g; up = max(0, (H-28)/(DK[n]-28)); r.append((H, b*1.019+a*max(0, 1-abs(H-10)/14)*min(1, H/4)+d*up**1.3))
    S_[n] = r
S_.update({18: [(0, 1.7), (.7, 2.5), (1.2, 3.5), (1.94, 4.9), (2.9, 7.0), (3.85, 9.3), (5.1, 13.2), (6.95, 19.0), (9.3, 24.1), (11.3, 27.3), (14, 30.3), (17.6, 33.3), (21.3, 35.4), (25, 37.0), (28.2, 38.0), (37.4, 40.0), (46.6, 41.9), (52.4, 43.4)],
           19: [(0, 1.45), (1.8, 1.75), (2.5, 2.03), (3.6, 2.45), (4.7, 3.3), (6.9, 6.0), (9.2, 11.2), (11.3, 16.0), (13.4, 19.8), (15.7, 23.0), (18, 25.5), (19.9, 27.0), (22.7, 29.0), (25, 30.4), (28.2, 32.0), (32.8, 33.4), (38.3, 34.8), (42.9, 36.2), (47.3, 37.7), (52.6, 39.6)],
           20: [(2.75, 1.2), (4.6, 1.45), (7, 1.8), (9, 2.45), (10.9, 3.3), (13, 6.0), (15.1, 9.9), (17.4, 14.2), (19.9, 18.4), (22.9, 21.3), (25.9, 23.3), (29.1, 25.0), (34.2, 27.0), (40.2, 29.1), (46.1, 31.3), (52.85, 34.0)],
           20.5: [(9.8, 1.15), (11.4, 1.6), (13.2, 2.5), (15.2, 4.6), (16.7, 7.0), (18.7, 10.6), (20.8, 14.3), (23.1, 17.3), (25.4, 19.3), (28.6, 21.4), (31.9, 23.0), (35, 24.1), (40.2, 25.8), (46.1, 27.7), (53, 29.8)],
           21: [(17.4, 1.0), (17.9, 3.1), (18.7, 5.8), (20.2, 9.3), (22.2, 11.9), (24, 13.7), (26.1, 15.3), (30, 17.3), (34.6, 19.1), (40.2, 21.2), (46.1, 23.1), (53.15, 24.8)],
           21.5: [(19.4, .8), (19.9, 3.2), (20.5, 5.2), (21.2, 7.2), (22.2, 9.3), (23.6, 11.1), (26.3, 12.8), (31, 14.0), (34.6, 14.9), (40, 16.3), (46, 17.7), (53.4, 19.1)],
           22: [(21.0, .8), (21.4, 2.0), (22.9, 4.2), (25, 6.4), (27, 7.8), (30.5, 9.0), (36, 10.2), (42, 11.1), (47.5, 11.8), (53.8, 12.5)]})
STEM = [(0, 11.0), (4, 9.9), (10, 8.6), (20, 6.7), (30, 5.0), (45, 2.3), (57.3, 0)]
# her fore perpendicular lies ahead of her stem below her waterline: an ordinate just abaft her forefoot stands for it
stem_, b_, a_ = table(STEM), table(S_[1.5]), table([(h*57/56.3, b*1.019) for h, b in K_.S_[1]]); Q = 11.4
def fore(h): s = stem_(h); u = .1+(b_(h)-.1)*(Q-s)/(st(1.5)-s); v = a_(h)+(b_(min(h, 56.3))-a_(h))*(Q-5.2)/18.5; t = max(0, min(1, (h-28)/10)); return u+(v-u)*t
Z = {n: st(n) for n in S_}; Z[1] = Q; S_[1] = [(h, fore(h)) for h in (0, 1.5, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56.75)]; DK[1] = 56.75
KEEL = [(0, 0), (703, 0), (706, 1.0), (709, 2.6), (716, 5.8), (723, 9.0), (729, 11.8), (735, 13.9), (740, 15.8), (745.2, 17.4), (754, 18.6), (763.7, 19.4), (785, 21.0)]
DECK = [(0, 57.3)]+[(Z[n], DK[n]) for n in sorted(S_)]
MAIN = [(0, 45.7)]+[(st(n), h) for n, h in ((1, 45.5), (2, 45.0), (3, 44.6), (4, 44.3), (5, 44.1), (6, 43.97), (7, 43.92), (8, 43.9), (10, 43.9), (12, 43.9), (14, 43.9), (16, 43.9), (18, 43.95), (19, 44.0), (20, 44.1), (21, 44.25), (22, 44.4))]
smooth = fair({Z[n]: q for n, q in S_.items()}, KEEL, DECK, along=10, up=.05, n=44, hold=(785.0,))
END = dict(stem=STEM, stern=[(21.0, 785.2), (54, 785.2)])
kw = dict(keel=KEEL, deck=DECK, plan=[(0, .995), (.05, 1.0), (10, 1.0)], space=FT, f0=TIP/FT, base=-DR*FT, k0=(0, 21.0), bar=.42, **END)
L0 = Form(smooth, **kw)
BELT = (F(58.0), F(-74.4)); m_ = table(MAIN); d_ = table(DECK); k_ = table(KEEL); LIP = .3          # the ledge over her belt, from where to where along her
def sec(q, inset):
    h1, h2, h3, k = m_(q), m_(q)+LIP, d_(q), k_(q); r = []
    for i in range(37): h = k+(h1-k)*(i/36)**1.35; r.append((h, L0.b(q, L0.share(q, h, L0.foot(q)))))
    for i in range(15): h = h2+(h3-h2)*i/14; u = i/14; r.append((h, L0.b(q, L0.share(q, h, L0.foot(q)))-(1.3*(1-u**1.4) if inset else 0)))
    return r
S = {}
for n in S_: S[Z[n]] = sec(Z[n], BELT[0] < Z[n] < BELT[1])
for a, b in ((BELT[0]-1.2, BELT[0]), (BELT[1]+1.2, BELT[1])):
    S[a] = sec(a, False); S[b] = sec(b, True)
    for k in (2, 4.5, 8, 13, 19): c = b+(b-a)*k; S[c] = sec(c, True); c = a-(b-a)*k; S[c] = sec(c, False)      # held flat either side of the step, so it does not ring along her
L = Form(S, knots=[(.8, MAIN), (.815, [(a, h+LIP) for a, h in MAIN])], **kw); e0, e1 = BELT
STATIONS = [0, .8, 2, 3.8, 6, 9, 13, 18, 24, 31, 39, 48, 58, 69, 81, 93, 106, 119, 133, 147, 160, 172, 183, 193, e0-1.2, e0, 206, 213, 222, *range(234, 620, 14), 628, e1-1.6, e1, e1+1.2, 646, 656, 667, 678, 688, 697, 705, 711, 717, 723, 729, 735, 741, 747, 753, 759, 766, 773, 780, 785]
STERN = [0]
if __name__ == '__main__':
    v = wp = 0; dr = DR*FT; T_ = TIP
    for i in range(500):
        z = -T_+2*T_*(i+.5)/500; a = 0
        for j in range(80): y = -dr+dr*(j+.5)/80; a += (L.half(z, y) if y > L.y(L.foot(L.f(z))) else 0)*dr/80*2
        v += a*2*T_/500; wp += 2*L.half(z, 0)*2*T_/500
    print('tonnes', round(v*1.026), 'waterplane', round(wp), 'beam', max(2*L.half(-8, -dr+h/10) for h in range(150)), 'deck', [(z, round(L.edge(z), 2)) for z in (118, 112, 100, 75, 50, 30, 0, -40, -60, -90, -110, -119)])
