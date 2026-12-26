"""The Admiral Kuznetsov's lines (Project 1143.5): 305 m over all, 270 on the water, 35.4 broad there, 10.5 of draught.
What nobody publishes was worked out for the game from five photographs of her, two of the US Navy's, two of the Royal
Navy's and one from astern, solved together for where each camera stood: her flight deck 15.3 m over the water, the lip of
her ramp 20.9, the run of its edge on both sides, her raked stem and her stern. Her sections between are the game's.

Metres: a frame is a metre, frame 0 is 2 m ahead of the lip of her ramp; heights are over her keel."""
import inspect, textwrap
import hullform
from hullform import Form, FT
from kitship import table

T0, F0 = 10.5, 152.5
FD = 15.3                                                                                 # her flight deck over the water
def yd(z): return FD+.0022*max(0, z-100)**2                                               # and where it turns up to its lip: thirteen degrees at 150.5
M = lambda rows: [(a, b/FT) for a, b in rows]
Zt = lambda rows: table([(F0-z, b) for z, b in rows])
HT = lambda z: yd(z)-1.0
KEEL = [(26.4, .5), (29, .15), (33, 0), (247, 0), (256, .5), (264, 1.7), (272, 3.4), (281, 5.7), (289, 7.9), (295, 9.4), (297.2, 9.9)]
DECK = [(F0-z, HT(z)+T0) for z in [152.5-1.5*i for i in range(37)]]+[(200, 24.8), (305, 24.8)]
WL = Zt([(118.5, 2.2), (110, 4.2), (100, 6.7), (88, 9.7), (75, 12.4), (60, 14.9), (45, 16.5), (25, 17.5), (0, 17.7), (-60, 17.7), (-90, 17.4), (-115, 16.8), (-135, 16.1), (-150.5, 15.4)])
MID = Zt([(118.5, 8.3), (110, 10.7), (100, 13.1), (88, 15.2), (75, 16.6), (60, 17.4), (40, 17.8), (0, 17.9), (-100, 17.9), (-130, 17.4), (-150.5, 17.0)])
TOP = Zt([(118.5, 15.7), (110, 16.8), (100, 17.6), (85, 17.9), (60, 18.0), (0, 18.0), (-100, 18.0), (-150.5, 18.0)])
SOFT = Zt([(118.5, .0), (105, .02), (90, .08), (75, .2), (60, .38), (45, .56), (30, .72), (15, .82), (-20, .84), (-45, .74), (-65, .56), (-85, .36), (-105, .2), (-125, .12), (-150.5, .1)])
VEE = Zt([(118.5, .85), (90, .8), (60, .66), (20, .5), (-30, .5), (-70, .62), (-105, .72), (-130, .66), (-150.5, .5)])
FR = [34, 38, 44, 50, 57, 65, 74, 84, 95, 107, 120, 135, 150, 168, 186, 204, 219, 231, 233, 235, 237, 239, 241, 243, 245, 247, 249, 251, 253, 255, 257, 259, 261, 263, 265, 267, 269, 271, 273, 275, 277, 279, 281, 283, 285, 287, 289, 291, 293, 295]


def section(f):
    k, d = table(KEEL)(f), table(DECK)(f); w, m, e, md, t = WL(f), SOFT(f), VEE(f), MID(f), TOP(f); out = []; h1 = T0+8
    for u in (0, .012, .035, .07, .13, .2, .28, .37, .47, .57, .68, .8, .9, 1.0): out.append((k+(T0-k)*u, max(.14, w*((1-m)*u**e+m*(1-(1-u)**11)**.33))))
    for v in (.12, .28, .45, .62, .8, 1.0): out.append((T0+(h1-T0)*v, w+(md-w)*v**1.12))
    for v in (.25, .5, .75, 1.0): out.append((h1+(d-h1)*v, md+(t-md)*(1-(1-v)**1.25 if f > 60 else v**(1+.25*(60-f)/26))))
    return [(h/FT, b/FT) for h, b in out]


F1 = 34.0
class Flared(Form):
    """Her bow: from her first section forward every level runs to the stem by its own law, straight at her
    waterline, blunter the higher it is, to the square lip of her ramp."""
    def b(s, f, t):
        (a, _), _e = s.ends(t)
        if f >= F1: return Form.b(s, f, t)
        if f <= a: return s.bar*(.6+.4*t)
        u = (f-a)/(F1-a); q = max(0, (t-.42)/.58); p = 1.08-.88*q**1.25; w = Form.b(s, F1, t); return max(s.bar, s.bar+(w-s.bar)*u**p)


src = textwrap.dedent(inspect.getsource(Form.shell)); a = 'return q+(a-a1)*fade(q)+(e-e1)*w*w*(3-2*w)'; assert a in src
env = {**hullform.__dict__, 'F1': F1}; exec(src.replace(a, 'return q+(a-a1)*max(0, 1-(q-a1)/(F1-a1))+(e-e1)*w*w*(3-2*w)'), env); Flared.shell = env['shell']
S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Flared({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK),
           stem=S_([(.5, 26.4), (3, 25.6), (6, 24.7), (10.5, 23.4), (14.4, 17.6), (19.1, 12.2), (23.8, 6.0), (27, 3.2), (30.3, 1.9)]),
           stern=S_([(9.9, 297.2), (11, 297.5), (14, 298.7), (18, 300.3), (22, 301.8), (24.8, 302.8)]),
           plan=[(0, 0), (.06, .5), (.18, .74), (.4, .87), (.8, .955), (1.4, .99), (2.2, 1.0), (8, 1.0)],
           space=1.0, f0=F0, base=-T0, k0=(.5/FT, 9.9/FT), bar=.3)
STATIONS = [1.9, 2.15, 2.6, 3.3, 4.3, 5.6, 7.2, 9.2, 11.6, 14.4, 17.6, 21, 25, 29, 34, 39, 44.5, 50.5, 57, 64, 71, 79, 87, 95, 104, 113, 122.5, 132, 142, 152, 162, 172, 182, 192, 202, 212, 221, 229.5, 237.5, 245, 252, 258.5, 264.5, 270.5, 276, 281, 285.5, 289.5, 292.5, 295]
STERN = [5.6, 4.0, 2.6, 1.7, 1.1, .7, .4, .2, .08, .02, 0]

# the edge of her flight deck, port and starboard: [z, how far out], from her lip aft
PE = [(150.5, 9.0), (150.1, 9.9), (149.2, 10.5), (146, 11.4), (141.5, 12.8), (131.5, 14.9), (121.5, 16.7), (111, 18.2), (100, 19.0), (85, 19.6), (66, 19.8), (56.2, 19.8), (44.2, 39.6), (43.0, 40.0), (2.6, 38.2), (2.2, 36.6), (-34, 36.3), (-95, 35.0), (-107, 33.4), (-111.5, 27.8), (-140, 24.4), (-147, 21.4), (-150.5, 19.6)]
SE = [(150.5, 9.0), (150.1, 9.9), (149.2, 10.5), (146, 11.4), (141.5, 12.8), (131.5, 14.9), (121.5, 16.7), (111, 18.2), (100, 19.0), (83, 19.4), (64, 21.4), (55, 23.6), (42, 28.6), (32, 32.2), (29.0, 34.1), (-73, 34.3), (-94, 33.6), (-101, 32.4), (-116.5, 28.4), (-140, 22.0), (-147, 20.6), (-150.5, 19.6)]
po, so = table([(-z, b) for z, b in PE]), table([(-z, b) for z, b in SE])
PO = lambda z: po(-z); SO = lambda z: so(-z)


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-144, 128, 1.0)
    for z in zs:
        k = L.k(min(max(L.f(z), 26.4), 297.2))*FT-T0; ys = np.linspace(-T0, 0, 40); A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/35.4/T0), 'Cb %.3f' % (v/270/35.4/T0))
    for z in (150, 146, 141, 131, 122, 112, 100, 80, 50, 0, -100, -130, -146): print(z, [round(L.half(z, y), 2) for y in (-8, -4, 0, 4, 8, 11, 14, HT(z))], round(HT(z), 2))
