"""53.3 cm triple torpedo tubes of the German light cruisers: three of tubes53.py's barrels on the same bed, a tube narrower. The outside only."""
import tubes53 as T
SPEC = T.spec(3, '53.3 cm triple torpedo tubes (German light cruisers)', view=.94)
def build(): return T.mount(3, SPEC)
