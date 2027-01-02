"""The Soviet fleet's guns, drawn rivet by rivet off photographs (build/ships/mounts/), turned into the ship kit's kinds the way
ijn_mounts.py does it. A ship takes one with KINDS.update(vmf_mounts.KINDS) and its name in her SEATS. (soviet.py keeps the earlier,
plainer ones that the Soviet ships carry today.)

  t305g   305 mm triple turret, Gangut class                             on no ship yet
  t180m   180 mm triple turret, Kirov class                              on no ship yet
  t152k   152 mm triple turret, Chapayev and Sverdlov classes            on no ship yet
  d130s   130 mm single gun, B-13                                        on no ship yet
  d100s   100 mm single gun, B-34                                        on no ship yet
  d85s    85 mm single gun, 90-K                                         on no ship yet
  aa37n   37 mm twin anti-aircraft gun, V-11                             on no ship yet
  aa37o   37 mm single anti-aircraft gun, 70-K                           on no ship yet
  aa45s   45 mm single gun, 21-K                                         on no ship yet
  tt533s  533 mm torpedo tubes, Soviet triple                            on no ship yet
  t406u   406 mm triple turret, MK-1: Sovetsky Soyuz                          on no ship yet
  d152u   152 mm twin turret, MK-4: Sovetsky Soyuz, Kronshtadt class          on no ship yet
  d100m   100 mm twin turret, MK-14: Sovetsky Soyuz, Kronshtadt class         on no ship yet
  q37m    37 mm four-barrel turret, 46-K: Sovetsky Soyuz, Kronshtadt class    on no ship yet
  t305k   305 mm triple turret, MK-15: Kronshtadt class                       on no ship yet
  t305z   305 mm triple turret, SM-31: Stalingrad                             on no ship yet
  d130b   130 mm twin turret, BL-109A: Stalingrad                             on no ship yet
  q45z    45 mm quadruple mounting, SM-20-ZIF: Stalingrad, Ushakov            on no ship yet
  d100c   100 mm twin mounting, SM-5-1: Chapayev                              on no ship yet
  d130k   130 mm twin turret, AK-130: Kirov, Nakhimov                         on no ship yet
  d100a   100 mm single turret, AK-100: Kirov                                 on no ship yet
  q30k    30 mm six-barrelled mounting, AK-630: Kirov, Nakhimov               on no ship yet
  q30c    30 mm twin six-barrelled mounting, Kortik (Kashtan): Nakhimov       on no ship yet
  mg12d   12.7 mm machine gun, DShK: Sevastopol                               on no ship yet
  t406w   406 mm/50 triple turret: Ushakov                                    on no ship yet
  d130w   130 mm/58 four-gun turret, BL-110: Ushakov                          on no ship yet
  q25w    25 mm four-gun mounting, BL-120: Stalingrad, Ushakov                on no ship yet

No clear photograph of the torpedo tubes' mounting could be opened: theirs is the other navies' mount with a closed cab on it.
Pictures of the outside only: gun, shutter and house are plain solids, nothing is behind them."""
from ijn_mounts import take

KINDS = {'t305g': (take('sov305'), 3),
         't180m': (take('sov180'), 3),
         't152k': (take('sov152'), 3),
         'd130s': (take('sov130'), 1),
         'd100s': (take('sov100'), 1),
         'd85s': (take('sov85'), 1),
         'aa37n': (take('sov37'), 2),
         'aa37o': (take('sov70k'), 1),
         'aa45s': (take('sov45'), 1),
         'tt533s': (take('tubes533s'), 3),
         't406u': (take('sov406'), 3),
         'd152u': (take('sov152t'), 2),
         'd100m': (take('sov100t'), 2),
         'q37m': (take('sov46k'), 4),
         't305k': (take('sov305k'), 3),
         't305z': (take('sov305s'), 3),
         'd130b': (take('sov130b'), 2),
         'q45z': (take('sov45q'), 4),
         'd100c': (take('sov100s'), 2),
         'd130k': (take('sov130ak'), 2),
         'd100a': (take('sov100ak'), 1),
         'q30k': (take('sov30ak'), 1),
         'q30c': (take('sov30ka'), 2),
         'mg12d': (take('sov127d'), 1),
         't406w': (take('sov406u'), 3),
         'd130w': (take('sov130q'), 4),
         'q25w': (take('sov25q'), 4)}
