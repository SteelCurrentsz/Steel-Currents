"""Steel Currents: Naval Battles. A hull written down in metres: half-breadths at heights over her
waterline, at places from the middle of her length, faired into the game's own `Form`
(hullform.py), which counts in frames and feet. Each ship's lines are in her own `*_lines.py`."""
from kitship import table, lerp
from hullform import Form, Broken, FT, fair


def lines(S, keel, deck, stem, stern, plan, base, space=1.2192, z0=None, bar=.2, foot=None, folds=(), ease=0.0, hold=(), brk=None, main=None, camber=.02):
    """S {z: [(y, half-breadth), ..]} from her bottom up to her deck's edge; keel, deck [(z, y)]: her bottom without what fin stands under it, her deck's edge; stem, stern [(y, z)]; plan: how her stern rounds in,
    [(metres in from her end, share of her last section's breadth)]; folds [(share, height along her)]: lines her side is folded on; `ease`: how far the batten may move a reading.
    `brk`: where her forecastle deck breaks, `main` [(z, y)]: the deck abaft it; her sections still go up to the upper one.
    Returns her Form and `f`, which gives the frame a place has."""
    z0 = z0 if z0 is not None else max(z for _, z in stem)+1.0; f = lambda z: (z0-z)/space; h = lambda y: (y-base)/FT
    kl, dk = table([(f(z), y) for z, y in keel]), table([(f(z), y) for z, y in deck]); sec = {}
    for z, q in S.items():
        a, b = kl(f(z)), dk(f(z)); q = sorted((min(max(y, a+.001*i), b), w) for i, (y, w) in enumerate(sorted(q))); r = [q[0]]
        for y, w in q[1:]:
            if y > r[-1][0]+.004: r.append((y, w))
        if r[-1][0] < b-.004: r.append((b, r[-1][1]+(b-r[-1][0])*.1))
        sec[f(z)] = [(h(y), w/FT) for y, w in r]
    K, D = [(f(z), h(y)) for z, y in keel], [(f(z), h(y)) for z, y in deck]
    if ease: sec = fair(sec, K, D, along=ease, up=ease*2, hold=tuple(f(z) for z in hold))
    foot = foot or (min(y for y, _ in stem), min(y for y, _ in stern))
    kind = Form if brk is None else Broken; more = {} if brk is None else dict(main=[(f(z), h(y)) for z, y in main], brk=f(brk), camber=camber)
    L = kind(sec, keel=K, deck=D, stem=[(h(y), f(z)) for y, z in stem], stern=[(h(y), f(z)) for y, z in stern], plan=[(a/space, b) for a, b in plan], space=space, f0=f(0), base=base, k0=(h(foot[0]), h(foot[1])), bar=bar,
             knots=[(t, [(f(z), h(y)) for z, y in q]) for t, q in folds], **more)
    if brk is not None: L.sheer = L.sheer_at
    return L, f


def stations(f, ends, mids, last):
    """Frames for her shell: `ends` places by her stem, then `mids` aft to `last`."""
    return [f(z) for z in list(ends)+[z for z in mids if z > last]+[last]]


STERN = [4.6, 4.0, 3.4, 2.8, 2.3, 1.85, 1.45, 1.1, .8, .52, .3, .15, .05, 0]
