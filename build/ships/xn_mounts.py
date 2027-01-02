"""The guns of the navies with a ship or two in the game, the Dutch De Ruyter's and the Argentine San Martin's, drawn rivet by rivet
(build/ships/mounts/) and turned into the ship kit's kinds the way ijn_mounts.py does it. A ship takes one with
KINDS.update(xn_mounts.KINDS) and its name in her SEATS.

  n150t   150 mm/50 twin turret, Bofors number 9, De Ruyter, off five photographs  on no ship yet
  n150s   150 mm/50 single, Bofors number 10, De Ruyter                       on no ship yet
  n40t    40 mm Bofors twin, Mark III, De Ruyter                              on no ship yet
  n13t    12.7 mm Browning twin, De Ruyter                                    on no ship yet
  a152t   152 mm/47 twin turret, San Martin, never built                      on no ship yet

Pictures of the outside only: gun, shutter and house are plain solids, nothing is behind them."""
from ijn_mounts import take

KINDS = {'n150t': (take('n15t'), 2),
         'n150s': (take('n15s'), 1),
         'n40t': (take('n40'), 2),
         'n13t': (take('n13'), 2),
         'a152t': (take('arg152'), 2)}
