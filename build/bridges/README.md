# Bridges, searchlights and periscopes

Every ship's own bridge, where it is on her model, and her searchlights on her own
plating. The shapes are made in Blender for the game; nobody else's work is in them.

**What is measured**, off each ship's drawn plating: the bridge deck's height, its
outline, its front, its deckhead, the doors and the wings outside, and every place a
searchlight can stand. `spots.txt`, `cfg.txt` and `fix.txt` say which level of which
tower it is (read off drawings and photographs of the class); `seatfix.txt` gives a
light by hand and `seatban.txt` boxes where none may stand.

**What is worked out**: the fittings. They go by navy, date and kind of ship (wheel,
telegraphs with the orders in her own language, compass, big binoculars, consoles and
screens on a modern one), stood where they fit in that room.

Measuring, in a work folder of its own (`W`), after a ship's model changes or for a new one:

    node --max-old-space-size=5000 build/bridges/dump.mjs W/tris 0/1 <ship ...>
    cd W; python .../room.py k/4; python .../plan2.py s; python .../wings.py k/4; python .../plan3.py; python .../bake.py
    node build/bridges/facts.mjs W;  python .../view.py          # nothing across her windows
    python build/bridges/seats.py W 0/1 <ship ...>;  python build/bridges/seatbake.py W

Three of `seats.py` at once is what 16 GB takes. `bake.py` holds the few rooms set by hand (`AHEAD`, `SHIFT`).

The fittings: `shapes.py` (the tools), `fittings.py` (bridge), `lights.py` (searchlights),
then `python build/bridges/make.py [--draft]` (`pip install bpy`) writes
`client/js/render/bridgeKit.data.js` and `lampKit.data.js`.

To look, with a static server on :8765: `room.html`, then `__room(id, { hull: true })`,
`__piece(name)` or `__lamps(id, { k, R, az, el, red, lit })`; `sheet.html` for many.
