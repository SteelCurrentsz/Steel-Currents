# The escort carriers Casablanca and Bogue, made in Blender

Steel Currents: Naval Battles. Both models are the game's own, face by face; nothing in
them comes out of anybody else's model.

    pip install bpy                                            # Blender 5.3 as a module
    python build/cve/run.py bogue assets/models/USS-Bogue-blender.glb [--look <dir>]
    python build/cve/run.py casablanca assets/models/USS-Casablanca-blender.glb [--look <dir>]
    node build/brand.mjs assets/models/USS-Bogue-blender.glb assets/models/USS-Casablanca-blender.glb
    node build/prepare-bogue-hull.mjs && node build/prepare-casablanca-hull.mjs
    node build/prepare-hitboxes.mjs bogue && node build/prepare-hitboxes.mjs casablanca

`--look` draws previews (`VIEW=bow,stern` picks some). The prepare scripts write
`client/js/render/{bogue,casablanca}Hull.data.js`; both share `prepare.mjs`.

| file | what is in it |
| --- | --- |
| `ship.py` | tools: `P`, a part with walls, rails, doors, boats, davits, rafts and so on; `table`, a fair curve |
| `parts.py` | a hull off its waterlines (`Lines`, `hull`), flight deck, galleries, gun tubs, sponsons, masts, radars |
| `guns.py` | the 5"/38, 5"/51, twin Bofors and Oerlikon, each in two pieces: what trains, and what elevates |
| `bogue.py`, `casablanca.py` | the ships |
| `run.py` | builds one, writes the .glb, draws it |
| `prepare.mjs` | how both are cut for the game |

Metres in the game's frame: +z to her bow, +y up from her waterline, +x to port. Every
mounting is two nodes, `<name>` and `<name>_Guns`; its seat, its bearing and its trunnions
are on the node (`extras`), and `prepare.mjs` reads them there.

If a gun moves, copy the seats the build prints into `shared/ships.js`, survey its arcs
again (`build/survey-arcs.mjs`) and cut her hitboxes again.

## Measured, and worked out

Published figures (the Navy's, and DANFS): length, beam, width over all, draught,
displacement, speed, shafts, lifts, catapult, guns, aircraft.

Measured off photographs: the Bogue's profile (a broadside of October 1942: sheer, flight
deck's ends, the break of her forecastle, hangar's ends, island, mast, sponsons, gun tubs,
openings along her side, cranes) and the Casablanca's bow (Puget Sound: sheer, hawse,
fairlead, overhang, tubs, island).

Worked out, because no plan could be fetched: both ships' lines under water (off their type,
length, beam, draught and the shape of the ends in photographs), the Casablanca's side abaft
her island and exactly where her lighter guns stand, the layout inside her galleries, and
fittings on both fantails and forecastles, which are of the right kinds in likely places.

## The mark

`build/brand.mjs` writes the game's name into each file, not onto the ship: the .glb's
copyright, its scenes, nodes, meshes and materials, and the hull data's header, a `BRAND`
export and the bytes after her last face. The game puts it on the built ship as
`userData.brand`. Nothing of it can be seen on her. `node build/brand.mjs --check <file>`
says whether a file carries it.
