"""Steel Currents: Naval Battles. Counts what is on the Shinano's model against SHINANO-SPEC.md.

  python3 build/ships/count_shinano.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run  # noqa: F401  (Blender's modules first)
from collections import Counter
import shinano42 as S, shinano_island as I, fine, decks, usn_cruiser

N = Counter()


def tally(name, label=None):
    """Every module's own name for a maker, made to count its calls."""
    was = getattr(fine, name, None) or getattr(usn_cruiser, name)
    def made(*a, **k): N[label or name] += 1; return was(*a, **k)
    for m in (S, I, fine, usn_cruiser):
        if hasattr(m, name): setattr(m, name, made)


for q in ('gun_tub', 'cupola', 'open_boat', 'motor_boat', 'davit', 'float_rack', 'raft_flat', 'radar21', 'radar13', 'big_glasses', 'horns', 'lattice', 'wire', 'stay', 'hook', 'wire_reel'): tally(q)
S.stand = lambda *a, **k: {}
out, _ = S.build(); G = Counter(s[0] for s in S.SEATS)
boats = N['open_boat']+N['motor_boat']
want = [
    ('12.7 cm twins, open-backed', G['h127m'], 6), ('12.7 cm twins, smoke hoods', G['h127sf'], 2), ('25 mm triples', G['aa25t']+G['aa25tf'], 35), ('of them with smoke hoods', G['aa25tf'], 8),
    ('25 mm singles', G['aa25s'], 40), ('to port', sum(s[0] == 'aa25s' and s[2] > 0 for s in S.SEATS), 26), ('rocket mountings', G['rk12'], 12),
    ('tubs round her deck for triples', 2*len(S.A3[1]), 24), ('cupolas', N['cupola'], 5), ('boats', boats, 14), ('boat davits', N['davit'], 4), ('life floats', N['raft_flat'], 24),
    ('Type 21 aerials', N['radar21'], 2), ('Type 13 aerial', N['radar13'], 1), ('deck binoculars', N['big_glasses'], 22), ('folding aerial masts', len(S.MASTS[1])+len(S.MASTS[-1]), 8), ('hooks: crane and two hoists', N['hook'], 3)]
bad = 0
for what, n, w in want: ok = n == w; bad += not ok; print(f"{'ok ' if ok else 'NOT'} {what}: {n}"+('' if ok else f', the specification says {w}'))
sys.exit(bad)
