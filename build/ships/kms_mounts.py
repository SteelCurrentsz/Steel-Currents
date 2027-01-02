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
  t28p    28 cm/52 triple turret: Graf Spee, Scheer                           on no ship yet
  s15g    15 cm/55 single, MPL C/28: Graf Spee, Scheer                        on no ship yet
  t15z    15 cm/55 twin casemate: Graf Zeppelin                               on no ship yet
  t42t    42 cm triple turret: Kurfurst                                       on no ship yet
  t50g    50.8 cm twin turret: Hannover                                       on no ship yet
  t30t    30.5 cm/56 triple turret: Hagen                                     on no ship yet
  t30q    30.5 cm/56 four-gun turret: Beowulf                                 on no ship yet
  d128t   12.8 cm/45 twin turret, SK C/41: Hannover                           on no ship yet
  a37x    3.7 cm Flak M42 single                                              on no ship yet
  a37y    3.7 cm Flak M42 twin                                                on no ship yet
  g88u    8.8 cm/45 deck gun, SK C/35: U-boats                                on no ship yet
  a20x    2 cm/65 C/30 single                                                 on no ship yet
  a20y    2 cm/65 C/38 single                                                 on no ship yet
  a20z    2 cm/65 C/38 twin, Flakzwilling                                     on no ship yet
  a40g    4 cm Flak 28 single (Bofors)                                        on no ship yet
  a55g    5.5 cm twin, Geraet 58: Kurfurst and others                         on no ship yet
  a30g    3 cm Flakvierling 103/38                                            on no ship yet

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
         'tt53q': (take('tubes53', one=True), 4), 'tt53t': (take('tubes53t', one=True), 3),
         't28p': (take('ger28p'), 3),
         's15g': (take('ger15s'), 1),
         't15z': (take('ger15z'), 2),
         't42t': (take('ger42t'), 3),
         't50g': (take('ger50'), 2),
         't30t': (take('ger30t'), 3),
         't30q': (take('ger30q'), 4),
         'd128t': (take('ger128'), 2),
         'a37x': (take('ger37s'), 1),
         'a37y': (take('ger37m'), 2),
         'g88u': (take('ger88'), 1),
         'a20x': (take('ger20s'), 1),
         'a20y': (take('ger20c'), 1),
         'a20z': (take('ger20t'), 2),
         'a40g': (take('ger40'), 1),
         'a55g': (take('ger55'), 2),
         'a30g': (take('ger30m'), 4)}
