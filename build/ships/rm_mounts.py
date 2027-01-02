"""The Regia Marina's guns, drawn rivet by rivet off photographs (build/ships/mounts/), turned into the ship kit's kinds the way
ijn_mounts.py does it. A ship takes one with KINDS.update(rm_mounts.KINDS) and its name in her SEATS. (regia.py keeps the earlier,
plainer ones that the Italian ships carry today.)

  t381v   381 mm/50 triple turret, Ansaldo 1934: Littorio class               on no ship yet
  t320v   320 mm/44 triple turret: rebuilt Cavour and Doria classes           on no ship yet
  t320u   320 mm/44 twin turret: rebuilt Cavour and Doria classes             on no ship yet
  t203v   203 mm/53 twin turret, Ansaldo 1927: Zara class, Bolzano            on no ship yet
  t152v   152 mm/55 triple turret: Littorio and Garibaldi classes             on no ship yet
  d120i   120 mm/50 twin, Ansaldo 1936: Soldati class                         on no ship yet
  d100i   100 mm/47 twin, Minizini: the cruisers                              on no ship yet
  h90s    90 mm/50 single, Ansaldo 1938: Littorio and Doria classes           on no ship yet
  aa37b   37 mm/54 twin, Breda 1932: battleships, cruisers, destroyers        on no ship yet
  aa20b   20 mm/65 twin, Breda 1935: every Italian ship                       on no ship yet
  tt533i  533 mm triple torpedo tubes: destroyers and light cruisers          on no ship yet
  i457t   457 mm/45 twin turret, Francesco Morosini, never built              on no ship yet
  i254t   254 mm/53 triple turret, Napoli, never built                        on no ship yet
  i135t   135 mm/45 triple turret, Duilio class                               on no ship yet
  i135d   135 mm/45 twin turret, Morosini, Capitani Romani class              on no ship yet
  i135s   135 mm/45 single, Aquila                                            on no ship yet
  i90t    90 mm/50 twin, Francesco Morosini, never built                      on no ship yet
  i65s    65 mm/64 Ansaldo-Terni, Aquila                                      on no ship yet
  i75s    75 mm/50 single, Cesare Borgia, never built                         on no ship yet
  i37s    37 mm/54 Breda 1939, single                                         on no ship yet
  i20s    20 mm/65 six-barrelled mount, Aquila, Napoli                        on no ship yet
  i13t    13.2 mm/76 Breda twin                                               on no ship yet

Pictures of the outside only: gun, shutter and house are plain solids, nothing is behind them."""
from ijn_mounts import take

KINDS = {'t381v': (take('it381'), 3),
         't320v': (take('it320'), 3),
         't320u': (take('it320t'), 2),
         't203v': (take('it203'), 2),
         't152v': (take('it152'), 3),
         'd120i': (take('it120'), 2),
         'd100i': (take('it100'), 2),
         'h90s': (take('it90'), 1),
         'aa37b': (take('it37'), 2),
         'aa20b': (take('it20'), 2),
         'tt533i': (take('tubes533i'), 3),
         'i457t': (take('it457'), 2),
         'i254t': (take('it254'), 3),
         'i135t': (take('it135t'), 3),
         'i135d': (take('it135d'), 2),
         'i135s': (take('it135s'), 1),
         'i90t': (take('it90t'), 2),
         'i65s': (take('it65'), 1),
         'i75s': (take('it75'), 1),
         'i37s': (take('it37s'), 1),
         'i20s': (take('it20s'), 6),
         'i13t': (take('it13'), 2)}
