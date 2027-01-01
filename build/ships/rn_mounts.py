"""The Royal Navy's guns, drawn rivet by rivet off photographs and plans (build/ships/mounts/), turned into the ship kit's kinds the way
ijn_mounts.py does it. A ship takes one with KINDS.update(rn_mounts.KINDS) and its name in her SEATS.

  t15n    15-inch/42 twin turret, Mark I/N: Queen Elizabeth, Renown            on no ship yet
  t14q3   14-inch/45 quadruple turret, Mark III: King George V                on no ship yet
  t14t2   14-inch/45 twin turret, Mark II: her B turret                       on no ship yet
  t16n1   16-inch/45 triple turret, Mark I: Nelson and Rodney                 on no ship yet
  t8c     8-inch/50 twin turret, Mark I: the County class                     on no ship yet
  t6r3    6-inch/50 triple turret, Mark XXIII: Towns and Colonies             on no ship yet
  d525    5.25-inch/50 twin turret, Mark I: King George V, Dido               on no ship yet
  t47t    4.7-inch/45 twin, CP Mark XIX: Tribal, J, K, N classes              on no ship yet
  t4t     4-inch/45 twin, Mark XIX: cruisers, battleships, escorts            on no ship yet
  pom8v   2-pounder pom-pom, eight barrels, Mark VI                           on no ship yet
  tt21bq  21-inch quadruple torpedo tubes, QR: I, L and war class destroyers  on no ship yet
  tt21b5  21-inch quintuple torpedo tubes, PR: J, K and N class destroyers    on no ship yet

Pictures of the outside only: gun, shutter and house are plain solids, nothing is behind them."""
from ijn_mounts import take

KINDS = {'t15n': (take('rn15'), 2),
         't14q3': (take('rn14'), 4),
         't14t2': (take('rn14t'), 2),
         't16n1': (take('rn16'), 3),
         't8c': (take('rn8'), 2),
         't6r3': (take('rn6t'), 3),
         'd525': (take('rn525'), 2),
         't47t': (take('rn47'), 2),
         't4t': (take('rn4'), 2),
         'pom8v': (take('rnpom8'), 8),
         'tt21bq': (take('rntubes', one=True), 4), 'tt21b5': (take('rntubes5', one=True), 5)}
