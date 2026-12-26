"""The Agano's lines: 174.5 m over all, 15.2 m of beam, 5.63 m of draught. She and the Ōyodo came off one drawing office's
boards within two years of each other, flush-decked with the one long sweep of sheer and the same small bulb, so her form is the
Ōyodo's (oyodo_lines.py) drawn in by one measure along her, another across her, a third under her waterline; her freeboard is
the same.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 5.63 m under her waterline.
KZ, KX: what a place on the Ōyodo is multiplied by to stand on her; `under(y)`: where a height of the Ōyodo's under water comes."""
import os

KZ, KX = 174.5/192.1, 15.2/16.6
_q = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'oyodo_lines.py'); _s = open(_q).read()
for a, b in (("LONG, WIDE, DEEP = -9.5, .856, -.28", f"LONG, WIDE, DEEP = -9.5, {.856*KX:.5f}, -.60"), ("'T0, F0 = 5.95, 96.05'", "'T0, F0 = 5.63, 87.25'"), ("'oyodo_hull'" if "'oyodo_hull'" in _s else '"oyodo_hull"', '"agano_hull"'), ("oyodo_lines_", "agano_lines_"),
             ("for a, b in ((", f"for a, b in (('fz = lambda f: f+LONG*max(0, min(1, (f-68)/62))', 'fz = lambda f: {KZ:.6f}*(f+LONG*max(0, min(1, (f-68)/62)))'), (")):
    assert _s.count(a) == 1, (_s.count(a), a); _s = _s.replace(a, b)
exec(compile(_s, _q, 'exec'))
under = lambda y: y if y > -2.95 else (y+5.95)*.8/.9067-5.63
