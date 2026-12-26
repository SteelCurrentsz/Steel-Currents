"""Hannover's lines: a ship of the H class that was never begun. Her length, her beam and the run of her deck are
the third draft's for the class, "Entwurf III, 4-Turm-Schlachtschiff Typ H", carried up to the 277.8 m the class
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
KEEL = [(f*A, v*C) for f, v in kl.KEEL]
DECK = [(f*A, up(v)+.55*max(0, (F(f*A)-40)/99)**1.4) for f, v in kl.DECK]
k, d = table(KEEL), table(DECK)


def section(z):
    q = [(h*kl.M**-1, b*kl.M**-1) for h, b in kl.section(z/A)]; top = d(F(z)); t0 = q[-1][0]
    return [((up(h) if h < kl.DR+1 else DR+(h-kl.DR)*(top-DR)/(t0-kl.DR))*M, b*B*M) for h, b in q]


S = fair({F(z*A): section(z*A) for z in kl.AT}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 129.4), (.4, 130.0), (1.5, 130.3), (3.8, 130.6), (6.6, 131.0), (8.7, 131.5), (10.5, 132.1), (12.4, 133.2), (14.4, 134.7), (16.4, 136.4), (18.5, 137.9), (d(0), 138.9)]],
         stern=[(h*M, F(z)) for h, z in [(9.55, -134.2), (10.5, -136.0), (11.6, -137.2), (13.0, -138.05), (14.6, -138.6), (15.8, -138.85), (d(277.8), -138.9)]],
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
