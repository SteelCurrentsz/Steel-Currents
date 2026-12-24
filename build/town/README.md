# The town, made in Blender

Every surface, prop and vehicle of the town is made for the game here, off photographs of
Channel and Mediterranean ports in 1940-45. Nothing is taken from anybody else's model or picture.
Needs `pip install bpy pillow numpy` and the repo's `sharp`.

    python3 build/town/tiles.py <dir> [name ...]     # 38 surfaces: fronts, roofs, streets, rubble
    node build/town/pack.mjs <dir>                   # -> client/js/render/town.data.js, townLayers.js
    python3 build/town/props.py <out.json> [name ...]  # props and vehicles, each with a far copy
    node build/town/pack-props.mjs <out.json>        # -> client/js/render/townProps.data.js

- `kit.py` is the bench: a tile of real geometry (bricks, reveals, sashes, sills) looked at square
  on, baked to its colour, its slope and depth, and a mask (how far it takes the building's own
  paint, glass, how rough).
- A front's tile is one bay by one storey, 3.2 m. `OPENING` in townLayers.js says where its window
  is, so a gutted building's openings are really cut through.
- **Measured**: brick, sash, shopfront, sett and tile sizes; vehicles' lengths and wheelbases.
  **Worked out**: colours of paint, and everything's wear.
- Drawn by `client/js/render/townskin.js` (one material) and `works.js` (what stands where).
