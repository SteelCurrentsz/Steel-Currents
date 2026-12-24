# Shells, bombs and missiles

Every shell, bomb and missile the game draws, modelled and painted in Blender for the
game. Anti-aircraft rounds, rockets, torpedoes, rocket pods and launchers are not here.

    pip install bpy numpy pillow
    cd build/ordnance && python3 make.py <workdir> [shell ww2 us fr ru]

writes `client/js/render/ordnance{Shell,Ww2,Us,Fr,Ru}.data.js`, about 20 s a group.

- `kit.py`: the shapes (lathed, lofted, fins, lugs, hoops), each made in three cuts.
- `skin.py`: the paint, laid in real metres on each part: bands, stencils, seams,
  rivets, wear where a thing is handled, scorch at a nozzle.
- `shells.py`, `bombs.py`, `missiles.py`: the rounds. Metres, measured from the nose.
- `make.py`: lays every part on its group's sheet, bakes the shading, packs.

A group has one colour picture and one of surface (red height, green roughness, blue
metal). `client/js/render/ordnanceKit.js` draws them; `build/ordshot.html` photographs them
(`?group=ww2`, `?ids=t,h&same=1&cut=1`).

A swinging wing's `hinge` is metres from the nose; `wing0` is the one toward -x.

## Measured, and worked out

Off published figures:

- American bombs, OP 1664: AN-M64 56.8 in overall, body 45 by 14.2, fins 18.9; AN-M65
  67.1, 53.1 by 18.8, fins 25.4 (drawn 5% narrower, to hang clear).
- German, TM 9-1985-2: SC 50 43.3 in, 30 by 8; SC 250 64.5, 47 by 14.5, fins 20;
  SC 500 80 in long, 18 through.
- British MC 500 lb 70.6 in by 12.9; Japanese No. 25 bomb 68 in by 11.5.
- Shells: 16-inch Mark 8 and the American Navy's marking chart (yellow for high
  explosive, black for piercing); 46 cm Type 91 195 cm; 38 cm Psgr. L/4,4 167 cm.
- Missiles: each at the length and diameter the simulation gives it.

Worked out, off photographs or its neighbours: the Italian, French and Soviet bombs'
shapes; the paint of every navy's shells but the American; the smaller fittings and the
wording of most stencils; what lies inside an intake or a nozzle.
