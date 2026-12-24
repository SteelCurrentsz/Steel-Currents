# Warships made for the game in Blender

Steel Currents: Naval Battles. The models here are the game's own, face by face;
nothing in them comes off another model. They take the place of the ships that were
cut from somebody else's (`PROGRESS.md` lists them and says how far that has come).

| file | what it holds |
| --- | --- |
| `kitship.py` | the toolkit: `build/cve/ship.py`'s with rounder doors and scuttles and a finer whaleboat |
| `hullform.py` | a flush-decked hull faired through sections off a ship's plans; hull numbers |
| `usn.py` | the United States Navy's guns, tubes, depth charge gear, directors, radars and deck fittings |
| `fletcher_lines.py`, `fletcher.py` | USS Fletcher: her lines, and everything that stands on them |
| `run.py` | builds a ship and writes her `.glb`; draws her, or one mounting alone |
| `prepare.mjs` | cuts a ship for the game (called by `build/prepare-<ship>-hull.mjs`) |

    pip install bpy
    python build/ships/run.py fletcher assets/models/USS-Fletcher-blender.glb [--look dir]
    python build/ships/run.py --gun usn:dp30 dir       # one mounting, from three sides
    node build/brand.mjs assets/models/USS-Fletcher-blender.glb
    node --max-old-space-size=8000 build/prepare-fletcher-hull.mjs

After that, as for any ship whose model changed (CLAUDE.md): `build/survey-arcs.mjs`,
`sternGearFits.js`, `build/bridges/`, `lampSeats.js`, `hull.funnels`,
`build/prepare-hitboxes.mjs`, her tests.

**Rules.** Drawings and photographs of the time only; for a ship never built, her design
papers. The old meshes and pictures are never opened, measured or traced. Steel decks on
American destroyers and carriers, wood where a ship had it. Paints by material name
(`run.py`, `prepare.mjs`), in the Satsuma's colours. Faces look outward: `run.py` turns
closed skins out by themselves, single plates are wound by hand (`facing` in `usn.py`).
Searchlights and screws are not drawn: the game puts on its own, which train and turn.

## USS Fletcher

As completed in 1942: round bridge, high director, five single 5"/38, ten 21-inch tubes,
a twin Bofors aft, six Oerlikons, six K-guns, two stern tracks.

*Measured* off the Navy's Booklet of General Plans for USS Sigsbee (DD-502), a round-bridged
sister, in frames of 21 inches and feet over the base line: the hull (nine cross sections,
stem, stern, sheer), every deck and deckhouse, both stacks and their rake, the mast, the
seats of the guns, tubes, boats, cranes, rafts, K-guns and tracks, the shafts, struts and
rudder. *Worked out* from photographs and ordnance outlines: the early light battery's
places (the plans show her sister's later one), the shapes of doors, vents, reels and
lockers, the bridge wings' instruments, the rigging. Her number is painted on, 445.

*Moved*: the K-guns stand a metre and a half to two further aft than the plan has them,
because the game's anti-submarine fight is balanced on how long a pattern they lay; and
the after torpedo crane is stowed low, clear of mount 53's muzzle.

258,000 faces with her mountings; 300,000 as the game builds her, her insides included
(the model she replaces: 239,000).
