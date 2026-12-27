# The aircraft kit

Fourteen carrier types drawn off thirteen scripts, modelled in Blender for the
game the way the Suisei was (`build/suisei/`): Wildcat (F4F-4), Avenger, B5N2,
Tenzan, A5M, B4Y, Seafire III, Firefly F.I, D.373, LN.401, PL.7, Re.2001 (and the
2001G), and the B-25B off the Hornet's deck. And the nine catapult seaplanes:
Ar 196A-3, OS2U-3, MB.411, Loire 130, Walrus, KOR-1, Ro.43, C.XI-W and E13A1.

- `kinds/<kind>.py`: one aeroplane. Her lines, her pieces and her paint.
- `geom.py`, `parts.py`: lofts, wings, flaps, canopies, legs, stores.
- `jets.py`: shells, intakes, nozzles, rotors, jet legs and hatches (the modern types).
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
- The B-25B's script is written at nine-tenths and packed at full size (`scale` in her meta).
- **Air brakes.** Only the Firefly's Youngman flaps and the LN.401's flaps
  slowed the real machine in this way. On the others they are her landing flaps,
  or on the biplanes, the PL.7, the A5M and the D.373 panels of our own, so that
  every one of them has working brakes (the owner's asking).
- The Firefly's cannon barrels are 15 cm short of true, to clear the deck folded.

## The eight of 27 Dec 2026

Zero, Hellcat, Corsair, Dauntless, Devastator, Val, Bf 109T, Ju 87: lines measured off three-view
drawings held to the published dimensions, detail off photographs. The Zero's, Hellcat's, Corsair's,
Devastator's and Bf 109's air brakes are their flaps (the Corsair's real ones were her undercarriage).

## The seaplanes

- `p.pontoon`, `p.tipfloat` and `Paint.hull` are their floats and hulls. `p.meet = True`
  makes every strut and wire run on into what it meets; make.py prints "loose end"
  where one can't.
- Off three-view drawings: Loire 130, E13A, Walrus, Ro.43. Scaled off a square side
  photograph: C.XI-W. Off photographs and published dimensions: Ar 196, OS2U, KOR-1.
  The MB.411 is the least certain: a photograph of a model and a small profile.
- Only the E13A had a bomb bay. Racks known: Ar 196, OS2U, KOR-1, Walrus, Loire 130.
  Worked out, as the game has them drop bombs: Ro.43, C.XI-W, MB.411.

## The heavies

Lancaster B.I, B-17G, B-29 (Silverplate), He 111H, Ju 88A, B-52H, P-51D, Me 262A-1a and U4, A-10C and
AC-130J, on `heavy.py`. Off published dimensions, three-views and photographs (the B-52's nose off
photographs of the H).

- `Inside` in a kind's script is what a man walks through, on `cabin.py`: `make.py <kind> <dir> --inside`,
  then `airkit-pack.mjs <kind>Inside <dir>`. `inside-test.mjs` says whether a point is inside her skin.
- `p.window` cuts a window in the finished skin with its frame; `lod` is the coarse one drawn far off.
- A strip each side has to itself (`OWN`) takes its shading from the port side.
- Worked out: what no photograph shows, the run of pipes and wires, boxes' faces, and the AC-130's inside.

## The modern aircraft

F/A-18E, F-35C, E-2D, Rafale M, Su-33, MiG-29K, Su-25, MH-60R, NH90 NFH, Ka-27 and
Ka-52K, on `jets.Jet`. Off published dimensions, three-views and photographs.

- `p.hatch` cuts a bay in the finished skin and makes its doors of the piece cut out, so
  shut they are flush. A `gear` door stands open with the legs, a `door` with the bay.
- `p.rotor` gives a rotor its axis and pace. `lod_<rotor>` and `lodGear` are baked apart, so
  one far off turns and has her legs up.
- Air brakes: the Hornet's spoilers, the brakes on the Su-33's and MiG-29K's backs, the
  Su-25's split pods. The F-35C, Rafale and E-2D have none.
- Worked out: what is inside the wells, bays and nozzles, and the pylons' exact places.
