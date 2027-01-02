"""The Soviet fleet's guns, drawn rivet by rivet off photographs (build/ships/mounts/), turned into the ship kit's kinds the way
ijn_mounts.py does it. A ship takes one with KINDS.update(vmf_mounts.KINDS) and its name in her SEATS. (soviet.py keeps the earlier,
plainer ones that the Soviet ships carry today.)

  t305g   305 mm triple turret, Gangut class                             on no ship yet
  t180k   180 mm triple turret, Kirov class                              on no ship yet
  t152k   152 mm triple turret, Chapayev and Sverdlov classes            on no ship yet
  d130s   130 mm single gun, B-13                                        on no ship yet
  d100s   100 mm single gun, B-34                                        on no ship yet
  d85s    85 mm single gun, 90-K                                         on no ship yet
  aa37n   37 mm twin anti-aircraft gun, V-11                             on no ship yet
  aa37o   37 mm single anti-aircraft gun, 70-K                           on no ship yet
  aa45s   45 mm single gun, 21-K                                         on no ship yet
  tt533s  533 mm torpedo tubes, Soviet triple                            on no ship yet

No clear photograph of the torpedo tubes' mounting could be opened: theirs is the other navies' mount with a closed cab on it.
Pictures of the outside only: gun, shutter and house are plain solids, nothing is behind them."""
from ijn_mounts import take

KINDS = {'t305g': (take('sov305'), 3),
         't180k': (take('sov180'), 3),
         't152k': (take('sov152'), 3),
         'd130s': (take('sov130'), 1),
         'd100s': (take('sov100'), 1),
         'd85s': (take('sov85'), 1),
         'aa37n': (take('sov37'), 2),
         'aa37o': (take('sov70k'), 1),
         'aa45s': (take('sov45'), 1),
         'tt533s': (take('tubes533s'), 3)}
