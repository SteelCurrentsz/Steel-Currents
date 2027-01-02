"""Hannover's lines: a ship of the H class that was never begun. Her length, her beam and the run of her deck are
off the owner's pictures of her (Remodeled), carried up to the 277.8 m the class
was ordered at, 37 m across, floating here at 10.5 m. Her body below the water is the Grosser Kurfuerst's
(kurfurst_lines.py) at the same share of her length, her width and her draught. Metres: M turns them into the
feet hullform.py is in; frames are metres aft of her stem."""
from kitship import table
from hullform import Form, fair
import scharnhorst_lines as sc
import kurfurst_lines as kl

M = kl.M; BOW = 138.9; F = lambda z: BOW-z; DR = 10.5
A, B, C = BOW/kl.BOW, 37/39, DR/kl.DR                                                 # along her, across her, below her waterline
up = lambda h: h*C if h < kl.DR else DR+h-kl.DR
KEEL = [(f*A, v*C) for f, v in kl.KEEL if kl.F(0)-f > -109]+[(F(z), y+DR) for z, y in ((-114, -3.6), (-119, -2.65), (-124, -1.7), (-128.4, -1.0), (-132, -.4), (-134, .1))]      # (aft she rises clean to her waterline, as the pictures have her)
DECK = [(F(z), y+DR) for z, y in [(138.9, 8.15), (130, 7.6), (120, 7.05), (109, 6.62), (95, 6.3), (82, 6.05), (68, 5.82), (55, 5.66), (40, 5.45), (20, 5.28), (0, 5.2), (-40, 5.22), (-65, 5.3), (-105, 5.42), (-138.9, 5.5)]]      # read off the owner's pictures (Remodeled)
k, d = table(KEEL), table(DECK)


def section(z):
    q = [(h*kl.M**-1, b*kl.M**-1) for h, b in kl.section(z/A)]; f0, f1 = q[0][0], k(F(z))/C; q = [(h if h >= kl.DR else kl.DR-(kl.DR-h)*(kl.DR-f1)/(kl.DR-f0), b) for h, b in q] if f0 < kl.DR-.05 and f1 < kl.DR-.05 else q; top = d(F(z)); t0 = q[-1][0]
    return [((up(h) if h < kl.DR+1 else DR+(h-kl.DR)*(top-DR)/(t0-kl.DR))*M, b*B*M) for h, b in q]


S = fair({F(z*A): section(z*A) for z in kl.AT}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[((y+DR)*M, F(z)) for y, z in [(-10.5, 129.3), (-9.9, 130.1), (-8.8, 130.75), (-7.85, 130.95), (-4.6, 131.2), (-2, 131.75), (0, 132.5), (1.6, 133.6), (3.9, 135.2), (6.1, 137.05), (8.15, 138.9)]],
         stern=[((y+DR)*M, F(z)) for y, z in [(-1.1, -128.4), (-.5, -131.4), (.1, -133.9), (1.2, -136.0), (3.0, -137.5), (4.4, -138.4), (5.5, -138.9)]],
         plan=[(0, 0), (.03, .16), (.1, .27), (.25, .4), (.5, .53), (.9, .655), (1.5, .765), (2.4, .86), (3.7, .94), (4.8, .98), (5.95, 1.0)],
         space=1.0, f0=BOW, base=-DR, k0=(.02, 9.55*M), bar=.5)
STATIONS = [f*A for f in kl.STATIONS]; STERN = [v*A for v in kl.STERN]
if __name__ == '__main__':
    v = 0
    for i in range(400):
        z = -136+268*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*268/400
    print('volume', round(v), 'beam', 2*L.half(0, 0), 'deck', L.sheer(0), L.sheer(100), L.sheer(137), L.edge(44))
