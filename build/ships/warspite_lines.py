"""HMS Warspite's lines, as she floated after her rebuilding of 1937. No body plan of her is in the sources. She was laid
down two years after the Iron Duke by the same hands and on the same plan below the water, twin rudders, four screws and
all, so her body here is that ship's as her yard drew it (ironduke_lines.py) drawn out to her own length, breadth and depth;
over it lie the bulges she was given, whose plan comes off the Office of Naval Intelligence's sheet of her (ONI 201) and
whose sloping tops show in every photograph. In feet: frames aft of the tip of her ram, heights over her keel.
639 ft 9 in over all, 104 ft across her bulges, floating at 29 ft 10 in."""
from kitship import lerp, table
from hullform import Form, fair
import ironduke_lines as I

FT = .3048; DR = 9.1/FT; BOW = 97.5; KL, KH = 1.036, 1.012
F = lambda z: (BOW-z)/FT                                   # the frame of a place z metres before her middle
G = lambda a: (a+I.FP)*KL                                  # the frame that answers to one of the Iron Duke's
Zf = lambda f: BOW-f*FT
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = [(f*KL, h*KH) for f, h in I.KEEL]; SKEG = [(G(a), h*KH) for a, h in I.SKEG]
UD, MD, FCD = 14.75/FT, 37.0, 16.08/FT
DECK = fr([(97.5, 48.6), (80, 47.0), (60, 45.6), (40, 45.0), (0, 44.75), (-45, 44.8), (-70, 45.2), (-97.5, 45.9)])        # her upper deck at her side; abaft X turret it is her quarterdeck
SIDE = fr([(97.4, .5), (94, 2.0), (90, 3.6), (85, 5.3), (80, 6.8), (74, 8.2), (68, 9.35), (62, 9.95), (56, 10.65), (50, 11.4), (44, 12.1), (38, 12.75), (30, 13.35), (20, 13.7), (0, 13.85), (-20, 13.8), (-35, 13.4), (-50, 12.6), (-60, 11.55), (-68, 10.25), (-76, 8.35), (-84, 6.1), (-90, 4.0), (-95, 1.7), (-97.4, .4)])      # half-breadths of that deck, metres
BULGE = fr([(78, 5.0), (70, 8.0), (60, 10.9), (50, 12.75), (40, 14.1), (30, 14.95), (20, 15.5), (8, 15.8), (-8, 15.85), (-20, 15.8), (-32, 15.45), (-42, 14.7), (-52, 13.4), (-60, 11.8), (-68, 9.6), (-76, 6.0)])
TOP0, TOP1 = 9.72/FT, 11.55/FT                              # the bulge's sloping top: its outer edge, where it meets her side
STEM = [(h*KH, f*KL) for h, f in I.STEM]; TRAN = [(h*KH, f*KL) for h, f in I.TRAN]
deck, side_, bulge = table(DECK), table(SIDE), table(BULGE)
HS = [.5, 1, 2, 3, 5, 7.5, 10, 13, 16, 19, 22, 25, 28, TOP0, 33.6, 35.6, TOP1, 40, 42.5]


def section(fi, p):
    """One of the Iron Duke's sections made hers: opened out to her own deck line, her bulge laid over it."""
    f = fi*KL; t = table([(h*KH, b) for h, b in p]); d = deck(f); s = side_(f)/FT; k = s/p[-1][1] if p[-1][1] else 1; h0 = p[0][0]*KH
    own = lambda h: t(h)*(lerp(1.0, k, max(0, min(1, (h-6)/30))) if f > 60 else lerp(1.0, k, max(0, min(1, (h-14)/28))))
    def body(h):
        b = own(h); B = bulge(f)/FT if F(78) < f < F(-76) else 0
        if B > own(24)*.8 and h > .6:
            m = table([(.6, 0), (2, .36), (4, .62), (7, .8), (11, .92), (17, 1.0), (TOP0, 1.0)]); b = max(b, B*m(h)*(1 if h >= 11 else 1)) if h <= TOP0 else max(b, lerp(B, own(TOP1), (h-TOP0)/(TOP1-TOP0))) if h < TOP1 else b
        return b
    q = [(h0, t(h0))]+[(h, body(h)) for h in HS if h > h0+.25 and h < d-1.0]+[(d, s)]
    return f, q


A = dict(section(f, p) for f, p in ((I.f(a), p) for a, p in I.A.items()))
S = fair(A, KEEL, DECK, along=.8, up=.3)
L = Form(S, keel=KEEL, deck=DECK, plan=I.PLAN, space=FT, f0=BOW/FT, base=-DR*FT, k0=(.6, 16.2), bar=.45, stem=STEM, stern=TRAN)
STATIONS = [f*KL for f in I.STATIONS]; STERN = I.STERN
if __name__ == '__main__':
    v = wp = 0; dr = DR*FT
    for i in range(500):
        z = -97.5+195*(i+.5)/500; a = 0
        for j in range(80): y = -dr+dr*(j+.5)/80; a += (L.half(z, y) if y > L.y(L.foot(L.f(z))) else 0)*dr/80*2
        v += a*195/500; wp += 2*L.half(z, 0)*195/500
    print('volume', round(v), 'long tons', round(v*1.026/1.016), 'waterplane', round(wp), 'beam', max(2*L.half(-8, -9+h/10) for h in range(120)))
    for z in (90, 70, 50, 30, 0, -40, -60, -75, -90): print(z, [round(L.half(z, y), 2) for y in (-8, -6, -4, -2, 0, .6, 1.5, 2.5, 3.5, 4.4)])
