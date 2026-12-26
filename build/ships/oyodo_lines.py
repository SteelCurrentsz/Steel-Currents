"""The Ōyodo's lines. No body plan of her is to be had here, so her sections are filled out for the game: the
Tone's (tone_lines.py), nine metres and a half taken out of the middle of her, brought in to her published beam of
16.6 m and draught of 5.95 m, 192.1 m over all; the wave of her deck and the height of her bow off the photograph
of her at Kure in June 1943, square off her side.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 5.95 m under her waterline.
`at(d)`: the same hull measured from d metres ahead of her middle (see yodo_lines.py, whose way of it this is)."""
import os

_q = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yodo_lines.py'); _t = open(_q).read()
for a, b in (("LONG, WIDE, DEEP = 19.4, 1.11, .57", "LONG, WIDE, DEEP = -9.5, .856, -.28"), ("'T0, F0 = 6.8, 110.5'", "'T0, F0 = 5.95, 96.05'"), ("yodo_hull", "oyodo_hull"), ("yodo_lines_", "oyodo_lines_"),
             ("r('DECK = [', 'DECK = K(['", "r('DECK = [', 'DECK = D([')"[:-1]), ("Z=lambda q:", "D=lambda q: [(fz(f), hz(h)+.7*max(0, 1-f/48)**1.5) for f, h in q], Z=lambda q:"), ("(13.4, .2), (14.3, 0)", "(13.4, .2), (14.3, 0)") if False else ("k0=(hz(2.6)", "k0=(hz(2.6)")):
    assert _t.count(a) == 1, a; _t = _t.replace(a, b)
exec(compile(_t, _q, 'exec'))
