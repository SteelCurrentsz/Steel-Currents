"""21-inch triple torpedo tubes as the light cruisers of the Omaha class and the older destroyers carried them: three of tubes21.py's barrels on the same stand, trained by hand from the seat on top.
Off a photograph on the upper deck of an Omaha class cruiser in the 1920s. The outside only."""
import tubes21 as T
LN = [(i-1)*T.D for i in range(3)]
SPEC = dict(T.SPEC, name='21-inch triple torpedo tubes', barrel_count=3, view=.92, hero=(-6.8, 10.2, 3.9), ortho=11.0)
def few(lanes, spec):
    """The mount of tubes21.py with other barrels than its five."""
    keep = T.LANES, T.S
    try: T.LANES, T.S = lanes, spec; return T.mount(False)
    finally: T.LANES, T.S = keep
def build(): return few(LN, SPEC)
