"""Steel Currents: Naval Battles. The United States Navy's mountings drawn for the game off its photographs and pamphlets, made and
turned into the ship kit's frame as the Imperial Navy's are (ijn_mounts.py): a ship's file says `KINDS.update(usn_mounts.KINDS)`
and names one in her SEATS.

  oer20   20 mm Oerlikon, single, on the Mark 4 pedestal with its shield     on no ship yet
  bof40t  40 mm Bofors twin, Mark 1 mount, platform and rail round it        on no ship yet
  bof40q  40 mm Bofors quadruple, Mark 2 mount, the same                      on no ship yet
  dp538   5-inch/38 twin in its enclosed gun house, Marks 28 and 32           on no ship yet
  tt21h   21-inch quintuple torpedo tubes, Mark 15, under the blast hood      on no ship yet
  tt21o   the same without it, Mark 14: the trainer's station in the open     on no ship yet
  tt21q   21-inch quadruple torpedo tubes, Mark 12, off the same barrels      on no ship yet
  tt21t   21-inch triple, as the Omaha's class had them                       on no ship yet
  hpn4    Harpoon, four canisters on their slanted frame, Mark 141            on no ship yet; neither trains nor lifts
  vls8    Mark 41 vertical launcher, one module of eight on its skirt        on no ship yet; what stands on deck, lids shut
  vls32   the same, four modules in one coaming on their low house           on no ship yet
  phx     Phalanx, Mark 15, as in the eighties                                on no ship yet
  phxb    the later one, Block 1B: its camera, its braced long barrels        on no ship yet
  t16m7   16-inch/50 triple turret of the Iowa class, Mark 7 guns             on no ship yet
  t16m6   16-inch/45 triple of the North Carolinas and South Dakotas, Mark 6  on no ship yet
  t16m5   16-inch/45 twin turret of the Maryland's class                      on no ship yet
  t14m4   14-inch/50 triple turret of the Tennessee's class                   on no ship yet
  t14nm   14-inch/50 triple turret of the New Mexico's class                  on no ship yet
  t14pa   14-inch/45 triple turret, Pennsylvania's class and the Nevada       on no ship yet
  t14tx   14-inch/45 twin turret, New York's class and the Nevada             on no ship yet
  t12m8   12-inch/50 triple turret of the Alaska's class                      on no ship yet
  t8ba    8-inch/55 triple turret of the Baltimore's class                    on no ship yet
  t8dm    8-inch/55 Mark 16 triple turret of the Des Moines's class           on no ship yet
  t6cl    6-inch/47 triple turret of the Cleveland's class                    on no ship yet
  t6br    6-inch/47 triple turret of the Brooklyn's class                     on no ship yet
  t8po    8-inch/55 triple gun house, Portland's class and Pensacola's        on no ship yet
  t8pt    8-inch/55 twin gun house of the Pensacola's class                   on no ship yet
  s538e   5-inch/38 single, enclosed, Mark 30, as destroyers carried it       on no ship yet
  s538o   5-inch/38 single, open, Mark 24, as the Essex class carried it      on no ship yet
  s525    5-inch/25 single anti-aircraft, Mark 19, of the old battleships and heavy cruisers  on no ship yet
  s551    5-inch/51 single, Mark 13, the old battleships' side gun            on no ship yet
  q11     1.1-inch/75 quadruple, Mark 2, of the early war                     on no ship yet
  h76t    3-inch/50 twin, Mark 33, of the ships after the war                 on no ship yet
  t8wi    8-inch triple of the Wichita                                        on no ship yet
  t16l2   16-inch/50 twin, Louisiana (never built)                            on no ship yet
  t16q    16-inch/50 quadruple, Maine (never built)                           on no ship yet
  t18d    18-inch/48 twin, Oregon (never built)                               on no ship yet
  t24q    24-inch/50 quadruple, Tillman (never built)                         on no ship yet
  s54m    5-inch/54 single Mark 39 of the Midways                             on no ship yet
  s54n    5-inch/54 twin Mark 41 of the Montanas (never finished)             on no ship yet
  g45     5-inch/54 Mark 45                                                   on no ship yet
  g71     8-inch/55 Mark 71                                                   on no ship yet
  g75     76 mm/62 Mark 75                                                    on no ship yet
  h3s     3-inch/50 single Mark 22 (destroyer escorts, auxiliaries)           on no ship yet
  s4      4-inch/50 Mark 9 (Liberty ships)                                    on no ship yet
  s525w   5-inch/25 wet mount Mark 40 (submarines)                            on no ship yet
  a25m    25 mm Mark 38 (Ticonderoga, Burke)                                  on no ship yet
  a20d    twin 20 mm Oerlikon Mark 24                                         on no ship yet
  a50p    twin .50-calibre Browning (PT boats)                                on no ship yet
  a30l    .30-calibre Browning M1919A4 (landing craft)                        on no ship yet

Pictures of the outside only: gun, drum and pedestal are plain solids."""
from ijn_mounts import take

KINDS = {'oer20': (take('oerlikon20'), 1), 'bof40t': (take('bofors2'), 2), 'bof40q': (take('bofors4'), 4), 'dp538': (take('gun538'), 2),
         'tt21h': (take('tubes21', one=True), 5), 'tt21o': (take('tubes21o', one=True), 5), 'tt21q': (take('tubes21q', one=True), 4), 'tt21t': (take('tubes21t', one=True), 3), 'hpn4': (take('harpoon', one=True), 0),
         'vls8': (take('vls8', one=True), 0), 'vls32': (take('vls32', one=True), 0),
         'phx': (take('phalanx'), 1), 'phxb': (take('phalanx1b'), 1),
         't16m7': (take('turret16mk7'), 3),
         't16m6': (take('turret16mk6'), 3),
         't16m5': (take('turret16mk5'), 2),
         't14m4': (take('turret14mk4'), 3),
         't14nm': (take('turret14nm'), 3),
         't14pa': (take('turret14pa'), 3),
         't14tx': (take('turret14tx'), 2),
         't12m8': (take('turret12mk8'), 3),
         't8ba': (take('turret8b'), 3),
         't8dm': (take('turret8rf'), 3),
         't6cl': (take('turret6cl'), 3),
         't6br': (take('turret6br'), 3),
         't8po': (take('house8'), 3),
         't8pt': (take('house8t'), 2),
         's538e': (take('gun538s'), 1),
         's538o': (take('gun538o'), 1),
         's525': (take('gun525'), 1),
         's551': (take('gun551'), 1),
         'q11': (take('quad11'), 4),
         'h76t': (take('twin350'), 2),
         't8wi': (take('us8w'), 3),
         't16l2': (take('us16d'), 2),
         't16q': (take('us16q'), 4),
         't18d': (take('us18d'), 2),
         't24q': (take('us24q'), 4),
         's54m': (take('us54'), 1),
         's54n': (take('us54d'), 2),
         'g45': (take('us45'), 1),
         'g71': (take('us71'), 1),
         'g75': (take('us76'), 1),
         'h3s': (take('us3'), 1),
         's4': (take('us4'), 1),
         's525w': (take('us5w'), 1),
         'a25m': (take('us25'), 1),
         'a20d': (take('us20t'), 2),
         'a50p': (take('us50t'), 2),
         'a30l': (take('us30b'), 1)}
