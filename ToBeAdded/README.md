# ToBeAdded

Ships taken out of the game for now, kept whole so they can be put back.
Nothing in this folder is loaded by the game, the server or the tests, and it
is outside `client/`, so none of it is shipped to players.

Taken out 12 Dec 2026: **HMS Tiger** (`tiger`, Great War battlecruiser) and
**IJN I-53** (`i53`, Kaiten-carrying submarine).

The Kaiten themselves stay in the game's code (the simulation, HUD, controls
and `client/js/render/kaiten.js` with its model `assets/models/KaitenTorpedo-*`),
unused until a ship carries them again. The Tiger I *tank* (`tiger` in
`shared/batteries.js`, `tiger.data.js`, `tiger_i-*.glb`) is a different thing
and was not touched.

## What is here

| Here | Came from |
| --- | --- |
| `shipClasses.js` (`TO_BE_ADDED.tiger`, `TO_BE_ADDED.i53`) | their entries in `SHIP_CLASSES`, `shared/ships.js` |
| `render/tiger.js`, `render/tigerHull.js`, `render/tigerHull.data.js` | `client/js/render/` |
| `render/i53.js`, `render/i53Hull.data.js` | `client/js/render/` |
| `build/prepare-tiger-hull.mjs`, `build/tiger-source.mjs`, `build/prepare-i53-hull.mjs` | `build/` |
| `models/*.glb` (Tiger hull, superstructure, 13.5-inch twin, QF 3-inch, `tiger-*.glb`; `I-53Submarine-*.glb`) | `assets/models/` |
| `tests.js` | their checks in `test/run.js` |

## Putting a ship back

1. `git mv` her render, build and model files back to where the table says.
2. Paste her entry from `shipClasses.js` into `SHIP_CLASSES` in
   `shared/ships.js` (the Tiger after the Agincourt, the I-53 after the Balao).
3. Put her id back in `SHIP_ORDER` (`shared/ships.js`; `yardOrder` sorts it).
   The Tiger also goes back in `WWI_SHIPS`, and the Great War yard check in
   `test/run.js` lists her again.
4. Her loader line in `SCULPTED`, `client/js/render/ships.js` (near the Agincourt's and the Gato's):
   - `tiger: () => import('./tiger.js').then((m) => { KRISS.tiger = m.buildTiger; }),`
   - `i53: () => import('./i53.js').then((m) => { KRISS.i53 = m.buildI53; }),`
5. Armour (`shared/armor.js`):
   - Tiger: `tiger: 82` in the belt table (beside `agincourt: 76`) and
     `tiger: 25` in the turret-face table (beside `agincourt: 25`).
   - I-53: `i53: 0` in the turret-roof table and the secondary table (both
     beside `nagato`): she has no gun to roof and no secondary.
6. I-53 only: `i53: 'viic'` back in the silhouette map
   (`client/js/silhouette.js`, the `HULLS[{ ... }]` line).
7. Her credit on the Credits screen (`client/index.html`):
   - `<p class="credit">HMS Tiger is drawn from the owner's own models of her, made with Meshy: her hull and superstructure, her 13.5-inch twin turret and her QF 3-inch gun.</p>`
     (after HMS Revenge 1915)
   - `<p class="credit">The I-53 submarine and the Kaiten manned torpedoes on her deck are drawn from the Steel Currents team's own models.</p>`
8. Her checks from `tests.js` back into `test/run.js`, with the imports listed
   at the top of `tests.js`. The I-53's credit line goes back into the Nagato
   check and the torpedo-catalogue check (see `tests.js`).

## The G4M1 Betty (taken out 13 Dec 2026)

The heavies' old model files named here (`heavyModel.data.js`, `heavyModels.js`) went on 27 Dec 2026:
they are in commit `112611a58bf3a9cf246ba6950f36c7462cea1d1e`. A bomber is now a kind of
the aircraft kit (`build/airkit/`, `render/kitHeavy.js`).

| Here | Came from |
| --- | --- |
| `bombers.js` (`TO_BE_ADDED_BOMBERS.betty`, `BETTY_AERO`) | her entry in `BOMBERS` (`shared/bombers.js`) and in the flight table of `shared/aero.js` |
| `render/bettyModel.data.js` (`BETTY`) | `HEAVIES.betty` in `client/js/render/heavyModel.data.js` |
| `build/heavy-source-betty.mjs` | her entry in `KINDS`, `build/heavy-source.mjs` |
| `models/Meshy_AI_Mitsubishi_G4M_Betty_*.glb` | `assets/models/` |

To put her back: her entries back where the table says; `'betty'` back in
`BOMBER_ORDER` (after `'junkers'`), `MODEL_HEAVIES` (`render/heavyModels.js`)
and `HEAVY_KINDS` (`render/planekit.js`), and in the heavies' kind lists in
`test/run.js`; then `node build/heavy-source.mjs betty` (or add `betty:
BETTY` to `HEAVIES` by hand). Her procedural stand-in (`HEAVY.betty` in
planekit.js), her crew fits (`crewFits.js`) and her interior case
(`bomberInterior.js`) stayed in the code, unused.
