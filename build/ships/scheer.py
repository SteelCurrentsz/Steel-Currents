# Admiral Scheer (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. KMS Admiral Scheer as the owner's pictures have her: her sister (panzer.py, panzer_up.py) with the flat plated
turrets, two open tubs on the roof of each with a 3.7 cm twin in either, and sixteen fourfold 2 cm in two rows a side along her upper deck, four a
side abreast her bridge and four abreast her after house."""
import panzer as pz
from panzer import *

pz.up.CREST = False                                                                   # the Counts Spee's arms are her sister's
ROOF = {f'Flak37_{t[0]}{s}': (t, sg) for t in ('Anton', 'Bruno') for sg, s in ((1, 'P'), (-1, 'S'))}
S2 = pz.S2 = FUN2+TOP2+AFT2
S2Q = [(7.3, z, .9) for z in (40.3, 36.4, 32.4, 28.4)]+[(7.5, z, 2.2) for z in (-21.1, -24.7, -28.4, -32.2)]
SEATS = pz.SEATS = pz.seats('t28q')
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S2Q): SEATS.append(('aa20qp', f'Vierling_{s}{i+1}', sg*x, on(x, z)+.05, z, sg*a))
for nm, (t, sg) in ROOF.items(): z, y = TT[t == 'Bruno']; f = 1 if z > 0 else -1; SEATS.append(('aa37mp', nm, sg*2.3, y-.3+4.14, z-f*3.9, 0 if f > 0 else pi))
SHEET = {**pz.SHEET, 'main': ['t28q'], 'on': {n: t for n, (t, _) in ROOF.items()}, 'aa': pz.SHEET['aa'][:2]+[
    ('aa37mp', '3.7 cm Flak M42', 37, .45, 3400, 'aa37m', (-.1, 1.571), ['Four 3.7 cm twins in tubs on the roofs of her two turrets, which carry them round.']),
    ('aa20qp', '2 cm Flakvierling 38', 20, .1, 2000, 'aa20q', (-.17, 1.571), ['Sixteen fourfold 2 cm along her upper deck, eight abreast her bridge and eight abreast her after house.']),
    ('aa20p', '2 cm C/38', 20, .12, 1900, 'aa1', (-.192, 1.571), ['Eight single 2 cm: four on her funnel\'s platform, two on her foretop, two at the break of her deck.'])]}
