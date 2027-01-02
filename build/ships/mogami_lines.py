"""The Mogami's lines: her sister Suzuya's (suzuya_lines.py), her deck's sheer read afresh off the owner's pictures of her (2 Jan 2027): level
from her first turret to her last, rising to her stem only from abreast her windlass, a little higher aft than the Suzuya's."""
import os as _o
_t = open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'suzuya_lines.py')).read(); _i = _t.index('DECK = ['); _j = _t.index('\n', _i)
_t = _t[:_i]+"DECK = [(0, 13.72), (2.5, 13.5), (5.3, 13.24), (10.3, 12.62), (15.3, 12.02), (20.3, 11.5), (25, 11.14), (30, 10.92), (38, 10.82), (80, 10.8), (150, 10.82), (162, 10.88), (174, 11.0), (190, 11.02), (200.7, 10.84)]"+_t[_j:]
exec(compile(_t, 'mogami_lines', 'exec'))
