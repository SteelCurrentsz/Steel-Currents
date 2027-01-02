"""6-inch/50 twin dual-purpose turret, Mark V, of the Leviathan, a ship that was never built: the 5.25-inch twin's house (rn525.py), its nearest living relation, a seventh bigger. The outside only."""
import rn525 as T
from scaled import *
K = 1.143; SPEC = respec(T.SPEC, K, name='6-inch/50 twin dual-purpose turret (Leviathan, never built)', caliber_mm=152)
def build(): return scaled(T.build(), K, SPEC)
