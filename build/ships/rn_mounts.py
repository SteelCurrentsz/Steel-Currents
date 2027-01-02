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
  t135b   13.5-inch/45 twin turret: Iron Duke, Tiger                          on no ship yet
  t12ag   12-inch/45 twin turret: Agincourt                                   on no ship yet
  t6x2    6-inch/50 twin turret, Mark XXI: Ajax                               on no ship yet
  t6n2    6-inch/50 twin turret, Mark XVIII: Nelson class, G3                 on no ship yet
  t45bd   4.5-inch/45 twin between-deck mounting: Illustrious, Implacable, Renown  on no ship yet
  t4tri   4-inch/45 triple mounting: Repulse                                  on no ship yet
  g47h    4.7-inch/45 single, CP Mark XVIII: H class                          on no ship yet
  h47a    4.7-inch/40 anti-aircraft, HA Mark XII: Nelson class, G3            on no ship yet
  h3ca    3-inch/45 20 cwt, HA Mark IV: Iron Duke                             on no ship yet
  h4s5    4-inch/45 Mark V, HA Mark III: Repulse                              on no ship yet
  vick4   0.5-inch Vickers, four barrels, Mark III                            on no ship yet
  t16l3   16-inch/45 Mark II, three guns: Lion, never built                   on no ship yet
  t18n3   18-inch/45 Mark II, three guns: N3, never built                     on no ship yet
  t8q4    8-inch/50, four guns: Leviathan, never built                        on no ship yet
  t6v2    6-inch/50 twin, dual-purpose: Leviathan, never built                on no ship yet
  pom4x   2-pounder pom-pom, four-barrel, Mark VII                            on no ship yet
  oer2v   Twin 20 mm Oerlikon, power mounting Mark V                          on no ship yet
  bof1m   40 mm Bofors single, Mark VII                                       on no ship yet
  bof6m   40 mm Bofors, six-barrelled, Mark VI                                on no ship yet
  staag2  40 mm Bofors twin, STAAG Mark II                                    on no ship yet
  c6m12   6-inch/45 Mark XII in its casemate: Warspite and Revenge            on no ship yet
  c6m7    6-inch/45 Mark VII in its casemate: Tiger and Iron Duke             on no ship yet
  c6ag    6-inch/50 Mark XIII in its casemate: Agincourt                      on no ship yet
  q3un    3-inch/40 12 cwt on its pedestal: U class submarines                on no ship yet
  q3ag    3-inch/45 on its pedestal, shielded: Agincourt                      on no ship yet
  t3lv    3-inch/62 single gunhouse: Leviathan, never built                   on no ship yet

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
         'tt21bq': (take('rntubes', one=True), 4), 'tt21b5': (take('rntubes5', one=True), 5),
         't135b': (take('rn135'), 2),
         't12ag': (take('rn12'), 2),
         't6x2': (take('rn6x2'), 2),
         't6n2': (take('rn6n2'), 2),
         't45bd': (take('rn45bd'), 2),
         't4tri': (take('rn4t'), 3),
         'g47h': (take('rn47s'), 1),
         'h47a': (take('rn47a'), 1),
         'h3ca': (take('rn3h'), 1),
         'h4s5': (take('rn4h'), 1),
         'vick4': (take('rn05'), 4),
         't16l3': (take('rn16l'), 3),
         't18n3': (take('rn18'), 3),
         't8q4': (take('rn8q'), 4),
         't6v2': (take('rn6v'), 2),
         'pom4x': (take('rnpom4'), 4),
         'oer2v': (take('rno2'), 2),
         'bof1m': (take('rnbof7'), 1),
         'bof6m': (take('rnbof6'), 6),
         'staag2': (take('rnstaag'), 2),
         'c6m12': (take('rn6c12'), 1),
         'c6m7': (take('rn6c7'), 1),
         'c6ag': (take('rn6c13'), 1),
         'q3un': (take('rn12p'), 1),
         'q3ag': (take('rn3ag'), 1),
         't3lv': (take('rn3e'), 1)}
