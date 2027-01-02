"""A finished weapon taken a size up or down, for the turrets that were drawn on another's pattern and never built."""
from mountkit import *
import mountkit as U
def scaled(W, k, spec, soot=None):
    for p in W['parts']: p.o = p.o*k; p.v = [v*k for v in p.v]; p.riv = [(a*k, n, r*max(1, k**.5)) for a, n, r in p.riv]
    W['trunnion'] = W['trunnion']*k; W['muzzles'] = [m*k for m in W['muzzles']]; W['soot'] = tuple(s*k for s in W['soot']); W['spec'] = spec; return W
def respec(S, k, **n):
    S = dict(S); [S.__setitem__(a, tuple(v*k for v in S[a])) for a in ('trunnion', 'centre', 'side') if a in S]; [S.__setitem__(a, S[a]*k) for a in ('muzzle', 'recoil', 'view', 'ortho', 'mz', 'spacing', 'bore_length_m') if a in S]; S.update(n); return S
def lent(T, f, **n):
    """Build from another weapon's script with some of its figures changed for the while, and put them back."""
    o = {k: getattr(T, k) for k in n}; [setattr(T, k, v) for k, v in n.items()]
    try: return f()
    finally: [setattr(T, k, v) for k, v in o.items()]
