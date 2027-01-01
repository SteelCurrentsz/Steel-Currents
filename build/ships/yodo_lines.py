"""The Yodo's lines. She was never built and no plan of her survives to be had here: the game makes her a big light
cruiser, 221 m over all, and her hull is what the last cruisers her navy did build would have grown into. Her
sections are the game's own for the Tone (tone_lines.py), drawn out: her ends as they are, nineteen metres let into
the middle of her, a ninth more beam and half a metre more under water.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 6.8 m under her waterline.
`at(d)`: the same hull measured from d metres ahead of her middle, for parts of her drawn about a place of their own."""
import os, types

LONG, WIDE, DEEP = 19.4, 1.11, .57
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tone_lines.py')
fz = lambda f: f+LONG*max(0, min(1, (f-68)/62))                                          # where a frame of the Tone's stands in her
hz = lambda h: h+DEEP*max(0, min(1, h/3))


def _read():
    s = open(_p).read()
    def r(a, b, n=1):
        nonlocal s; assert s.count(a) == n, (s.count(a), a); s = s.replace(a, b)
    r('T0, F0 = 6.23, 100.8', 'T0, F0 = 6.8, 110.5'); s = s[:s.index("\n\nif __name__")]
    r('KEEL = [', 'KEEL = K([' ); r('(198.2, 5.75), (199.4, 5.95)]', '(198.2, 5.75), (199.4, 5.95)])'); r('DECK = [', 'DECK = K(['); r('(188, 10.6), (201.7, 10.62)]', '(188, 10.6), (201.7, 10.62)])')
    for k in ('WL', 'TOP'): r(f'{k} = table([', f'{k} = B([')
    for k in ('SOFT', 'VEE', 'HOLLOW'): r(f'{k} = table([', f'{k} = Z([')
    r('FR = [', 'FR = Q(['); r('188.5, 193, 196]', '188.5, 193, 196])'); r('STATIONS = [', 'STATIONS = Q(['); r('191.2, 193.4, 195, 196]', '191.2, 193.4, 195, 196])')
    r('S_ = lambda rows: [(h/FT, f) for h, f in rows]', 'S_ = lambda rows: [(hz(h)/FT, fz(f)) for h, f in rows]'); r('k0=(2.6/FT, 5.95/FT)', 'k0=(hz(2.6)/FT, hz(5.95)/FT)')
    return s


def _make(d=0.0):
    from kitship import table
    n = dict(__name__='yodo_hull', fz=fz, hz=hz, K=lambda q: [(fz(f), hz(h)) for f, h in q], B=lambda q: table([(fz(f), b*WIDE) for f, b in q]), Z=lambda q: table([(fz(f), v) for f, v in q]), Q=lambda q: [fz(f) for f in q])
    exec(compile(_read(), _p, 'exec'), n)
    if d: L = n['L']; f = n['F0']; L.f0 -= d; L.sheer = table([(L.f0-a, L.y(h)) for a, h in reversed(n['M'](n['DECK']))]); n['F0'] = f-d; L.cache = {}
    return n


_n = _make(); L, STATIONS, STERN, F0, T0 = (_n[k] for k in ('L', 'STATIONS', 'STERN', 'F0', 'T0'))


def at(d):
    m = types.ModuleType(f'yodo_lines_{d}'); n = _make(d); [setattr(m, k, n[k]) for k in ('L', 'STATIONS', 'STERN', 'F0', 'T0')]; return m
