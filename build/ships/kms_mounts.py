"""Steel Currents: Naval Battles. The Kriegsmarine's mountings drawn for the game off photographs, made and turned into the ship
kit's frame as the Imperial Navy's are (ijn_mounts.py): a ship's file says `KINDS.update(kms_mounts.KINDS)` and names one in
her SEATS.

  t38g    38 cm/52 twin turret of the Bismarck and the Tirpitz                on no ship yet
  t28g    28 cm/54.5 triple turret of the Scharnhorst and the Gneisenau       on no ship yet
  t20g    20.3 cm/60 twin turret of the Admiral Hipper's class                on no ship yet
  t15g3   15 cm/60 triple turret of the light cruisers                        on no ship yet
  t15g    15 cm/55 twin turret, the Bismarck's and the Scharnhorst's sides    on no ship yet
  h105g   10.5 cm/65 twin anti-aircraft guns, Dop LC/31                       on no ship yet
  m37t    3.7 cm/83 twin anti-aircraft guns, Dopp L C/30                      on no ship yet
  m20q    2 cm Flakvierling C/38, four barrels                                on no ship yet
  s127g   12.7 cm/45 single, SK C/34, of the destroyers                       on no ship yet
  tt53q   53.3 cm quadruple torpedo tubes, of the destroyers                  on no ship yet
  tt53t   53.3 cm triple torpedo tubes, of the light cruisers                 on no ship yet

Pictures of the outside only: gun, shutter and house are plain solids, nothing is behind them."""
from ijn_mounts import take

KINDS = {'t38g': (take('ger38'), 2),
         't28g': (take('ger28'), 3),
         't20g': (take('ger20'), 2),
         't15g3': (take('ger15t'), 3),
         't15g': (take('ger15'), 2),
         'h105g': (take('flak105'), 2),
         'm37t': (take('flak37'), 2),
         'm20q': (take('flak20'), 4),
         's127g': (take('ger127'), 1),
         'tt53q': (take('tubes53', one=True), 4), 'tt53t': (take('tubes53t', one=True), 3)}
