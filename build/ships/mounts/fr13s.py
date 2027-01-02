"""13.2 mm Hotchkiss single, as the submarine Surcouf carried it: one gun of the twin Modele 1929 (fr13d.py: the maker's drawing and two photographs) on the same pedestal, to starboard of the round body. The outside only."""
import fr13d as D
SPEC = dict(D.SPEC, name='13.2 mm Hotchkiss single, Modele 1929', barrel_count=1, spacing=0)
def build(): return D.build((.085,), SPEC)
