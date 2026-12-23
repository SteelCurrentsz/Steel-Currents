# The aircraft kit

Fourteen carrier types drawn off thirteen scripts, modelled in Blender for the
game the way the Suisei was (`build/suisei/`): Wildcat (F4F-4), Avenger, B5N2,
Tenzan, A5M, B4Y, Seafire III, Firefly F.I, D.373, LN.401, PL.7, Re.2001 (and the
2001G), and the B-25B off the Hornet's deck.

- `kinds/<kind>.py`: one aeroplane. Her lines, her pieces and her paint.
- `geom.py`, `parts.py`: lofts, wings, flaps, canopies, legs, stores.
- `skin.py`: draws her 2048 skin: panel lines, rivets, markings, wear.
- `make.py`: builds her fine and coarse, bakes the shading, writes her pieces.
- `../airkit-pack.mjs`: packs those into `client/js/render/<kind>Kit.data.js`.
- `client/js/render/kitPlane.js`: draws her on a deck, in the air, and far off.

    pip install bpy pillow
    python build/airkit/make.py <kind> <dir> [--draft]
    node build/airkit-pack.mjs <kind> <dir>

About a minute each; at most four at once. `build/planeshot.html` photographs
one (static server on :8765).

## Rules

- Nose +z, up +y, +x her port side. `meta.stand` gives her wheels' feet: make.py
  works her sit on the ground out of them.
- `meta.fold` is the hinge of her outer wing: `at`, `axis`, `up` (radians, port).
  A test holds every folded machine inside her ships' lifts and under their
  flight decks. Airscrews are stopped with no blade upright for the same reason.
- `p.flap(... open=)` named `brake*` is an air brake.
- What she can carry is grouped by load (`torpedo`, `bombs`, `rockets`).

## What is measured and what is worked out

- LN.401: off the LN-40 three-view (L'Aérophile, August 1943).
- PL.7: off L'Aéronautique (March 1928) and a photograph of June 1928.
- The rest: published dimensions, photographs, and for the Re.2001 and D.373
  mostly dimensions and general knowledge.
- The B-25B is nine-tenths full size, as the Hornet's deck layout is.
- **Air brakes.** Only the Firefly's Youngman flaps and the LN.401's flaps
  slowed the real machine in this way. On the others they are her landing flaps,
  or on the biplanes, the PL.7, the A5M and the D.373 panels of our own, so that
  every one of them has working brakes (the owner's asking).
- The Firefly's cannon barrels are 15 cm short of true, to clear the deck folded.
