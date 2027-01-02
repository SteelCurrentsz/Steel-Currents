"""8-inch four-gun turret of the Leviathan, a ship that was never built: the King George V's four-gun turret (rn14.py) taken down to eight-inch guns. The outside only."""
import rn14 as T
from scaled import *
K = .60; SPEC = respec(T.SPEC, K, name='8-inch/50 four-gun turret (Leviathan, never built)', caliber_mm=203, elev=(-3, 40))
def build(): return scaled(T.build(), K, SPEC)
