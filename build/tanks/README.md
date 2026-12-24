# The tanks, made in Blender

The game's four tanks, modelled for it off drawings and photographs, painted and
baked by script. `assets/models/tanks/<id>.glb` is each finished model and
`<id>.json` what the game must know of it; `build/prepare-batteries.mjs` packs the
two into `client/js/render/<id>Tank.data.js`, and `render/tankModel.js` stands her
up and works her tracks.

| id | tank | triangles | links a side |
| --- | --- | --- | --- |
| `sherman` | M4A2, late 1943: small hatches, M34A1 mount, VVSS bogies, steel chevron track | 146,900 | 79 |
| `tiger` | Tiger I Ausf. E, 1943: drum cupola, Feifel air cleaners, interleaved wheels | 147,000 | 96 |
| `chiha` | Type 97 Chi-Ha Shinhoto, 47 mm Type 1, 1942 | 113,000 | 96 |
| `t34` | T-34-85, 1944: flattened turret, spoked wheels | 121,000 | 72, plain and horned by turns |

## Running it

    pip install bpy numpy pillow scipy
    cd build/tanks/source; export OUT=/tmp/tk
    python3 run.py sherman clay 012     # a quick grey look; faces the wrong way out are magenta
    python3 run.py sherman bake 4096    # paint and bake: about 8 minutes on 4 cores
    python3 run.py sherman shots 01     # photograph what was baked
    cp $OUT/sherman.{glb,json} ../../../assets/models/tanks/
    MESHOPT=<meshoptimizer 1.x index.js> node build/prepare-batteries.mjs sherman

`tankkit.py` has the plates, castings, tracks, tools and fittings (on `kit.py` of
`build/batteries/source/`); `tankfinish.py` the paint and the bake; `marks.py` the
stars, crosses, names and numbers, all drawn here. `build/gunpark.html?id=tiger` (static
server on :8765) shows one as the gun park does.

## Frame

Metres, +Z her front, +Y up, +X her left, the ground at y = 0. Pieces: `_hull`,
`_turret` (at her ring), `_cradle` in it (lifts about the trunnions), `_gun` in that
(runs back); then one each of what is there many times over: wheels, sprocket,
idler, rollers, links. The surface picture's red is how high each spot stands (half is
the plate itself), green how rough it is, blue how bare its metal.

## What is measured and what is worked out

- Measured, off published figures: lengths, widths, heights, ground clearance, plate
  thicknesses and angles, bore and barrel lengths, wheel sizes, track widths, pitches
  and link counts.
- Read off scale drawings and photographs: where wheels, hatches, cupolas, lamps,
  grilles, exhausts and stowage stand; the turrets' plans.
- Worked out: the curves of the cast turrets between the sections that could be read,
  the backs of what no picture shows, bolt counts on the smaller covers, and the wear,
  mud and camouflage patterns. The names and numbers are typical ones, not one known tank's.
- The idler (the T-34's too) is moved a few centimetres so a whole number of links just fills the track.
