"""The Luftwaffe's paint on its bombers: two dark greens in splinters over pale blue, crosses, a unit's letters."""
import skin as sk
from geom import *
from skin import hx
LINES = ((1, .55, -1.6), (1, -.75, 2.6), (-.6, 1, 2.6), (.35, 1, -.95), (1, .9, 6.4), (1, -1.1, -6.3), (-.8, 1, -5.0), (1, -.3, -8.0), (1, .4, 8.4), (.2, 1, -4.6), (-.3, 1, 5.1))
class GermanPaint(sk.Paint):
    UP, UP2, LOW = hx(0x3b4239), hx(0x4c5646), hx(0x8ba1a8); BLADE = hx(0x2b3329); TIP = None; SPIN = hx(0x3b4239); wear = .7
    SW = dict(frame=hx(0x3b4239), gunmetal=hx(0x2a2c2e), pane=hx(0x33444c), bay=hx(0x7d8573), hub=hx(0x4b5046)); GREENS = ('wingU', 'stabU', 'fus', 'fin', 'dorsal')
    def base(s, k):
        super().base(k)
        if k.chart in s.GREENS:
            q = k.c.copy(); sk.splinter(k, s.UP2, LINES)
            if k.chart == 'fus': top = np.clip(.5-(s.line_y(k.z)-k.y)/.03, 0, 1)[:, None]; k.c = q*(1-top)+k.c*top
    def letters(s, k, z, y, h, col, text, m):
        """One letter on her side about z, right way round on both."""
        k.mix(col, sk.stamp(m, k.t+z*(1 if not k.right else -1), k.y, h, 0, y))
    def nacs(s, k, y, seams, lines, ex):
        c = k.c.copy(); k.c[:] = s.LOW; q = k.c.copy(); k.c = c; sk.splinter(k, s.UP2, LINES); a = np.clip(.5-(y-k.y)/.03, 0, 1)[:, None]; k.c = q*(1-a)+k.c*a
        [k.seam(k.z-z, k.v) for z in seams]; [k.line(k.v-v, k.z > seams[-1]) for v in lines]; s.soot(k, ex[0], ex[1], .09, 3.0, .03, .05, amount=1.2)
