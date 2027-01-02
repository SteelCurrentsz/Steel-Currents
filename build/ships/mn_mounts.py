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
  f13d    13.2 mm Hotchkiss twin, Modele 1929 (Bearn and others)              on no ship yet
  f13s    13.2 mm Hotchkiss single, Modele 1929 (Surcouf)                     on no ship yet
  f13q    13.2 mm Hotchkiss, four barrels, Modele 1929 (Dunkerque, Algerie)   on no ship yet
  f203s   203 mm/50 twin turret, Modele 1929 (Surcouf)                        on no ship yet
  f340t   340 mm/45 triple turret of the Lorraine, off the yard's cross section of her twin turret and photographs, a gun wider as the game has her  on no ship yet
  f130q   130 mm/45 quadruple turret, Modele 1932, of the Dunkerque class, off a photograph of two of the Strasbourg's  on no ship yet
  f130t   130 mm/45 twin turret, Modele 1932, of the Dunkerque class, one half of the big one  on no ship yet
  f57t    57 mm/60 twin gun house, Modele 1951, off three photographs of the Jean Bart's and a frigate's  on no ship yet
  f138t   138.6 mm/50 triple turret of the Lorraine, off the maker's side elevation of the Mogador's twin turret, a gun wider  on no ship yet
  f24q    240 mm/55 quadruple turret of the Conde, never built, the Dunkerque's 330 mm turret a size down  on no ship yet
  f155c   155 mm/50 Modele 1920 in the casemates of the Bearn, off two photographs of the ship  on no ship yet
  f75s    75 mm/50 Modele 1924 single, of the Bearn and the Lorraine, off two photographs taken aboard the Lorraine in 1933  on no ship yet
  f37s    37 mm/50 Modele 1925 single, of the Bearn and many more, off a photograph of two on the Foch in 1937  on no ship yet

Pictures of the outside only: gun, shutter and house are plain solids, nothing is behind them."""
from ijn_mounts import take

KINDS = {'f380q': (take('fr38'), 4),
         'f330q': (take('fr33'), 4),
         'f203m': (take('fr8'), 2),
         'f152t': (take('fr6'), 3),
         'f138s': (take('fr138'), 1),
         'f100t': (take('fr100'), 2),
         'f37t': (take('fr37'), 2),
         'tt55t': (take('tubes55'), 3),
         'f13d': (take('fr13d'), 2),
         'f13s': (take('fr13s'), 1),
         'f13q': (take('fr13q'), 4),
         'f203s': (take('fr20s'), 2),
         'f340t': (take('fr34t'), 3),
         'f130q': (take('fr130'), 4),
         'f130t': (take('fr130d'), 2),
         'f57t': (take('fr57'), 2),
         'f138t': (take('fr138t'), 3),
         'f24q': (take('fr24q'), 4),
         'f155c': (take('fr155'), 1),
         'f75s': (take('fr75'), 1),
         'f37s': (take('fr37s'), 1)}
