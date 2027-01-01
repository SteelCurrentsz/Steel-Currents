"""The Marine Nationale's guns, drawn rivet by rivet off photographs (build/ships/mounts/), turned into the ship kit's kinds the way
ijn_mounts.py does it. A ship takes one with KINDS.update(mn_mounts.KINDS) and its name in her SEATS. (marine.py keeps the earlier,
plainer ones that the French ships carry today.)

  f380q   380 mm/45 quadruple turret, Modele 1935: Richelieu, Jean Bart       on no ship yet
  f330q   330 mm/50 quadruple turret, Modele 1931: Dunkerque, Strasbourg      on no ship yet
  f203m   203 mm/50 twin turret, Modele 1924: Duquesne and Suffren classes    on no ship yet
  f152t   152 mm/55 triple turret, Modele 1930: La Galissonniere class        on no ship yet
  f138s   138.6 mm/50 single, Modele 1929: Le Fantasque class                 on no ship yet
  f100t   100 mm/45 twin, Modele 1930: Algerie, Lorraine, Richelieu           on no ship yet
  f37t    37 mm/50 twin, Modele 1933: every large French ship                 on no ship yet
  tt55t   550 mm triple torpedo tubes: Le Fantasque class and others          on no ship yet

Pictures of the outside only: gun, shutter and house are plain solids, nothing is behind them."""
from ijn_mounts import take

KINDS = {'f380q': (take('fr38'), 4),
         'f330q': (take('fr33'), 4),
         'f203m': (take('fr8'), 2),
         'f152t': (take('fr6'), 3),
         'f138s': (take('fr138'), 1),
         'f100t': (take('fr100'), 2),
         'f37t': (take('fr37'), 2),
         'tt55t': (take('tubes55'), 3)}
