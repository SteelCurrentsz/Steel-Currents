# Coastal batteries in Blender (waiting for the owner's go)

New models for the eight batteries the game still draws by code. **Nothing here
is loaded by the game or shipped**; the owner looks at the previews first.

| file | battery | triangles |
| --- | --- | --- |
| `karl` | Karl-Gerät 040 "Adam" | 124,590 |
| `drum` | Fort Drum's Batteries Marshall and Wilson, twin 14-inch | 38,153 |
| `todt` | Batterie Todt, 38 cm SK C/34 in its C/39 housing | 82,440 |
| `townsley` | Battery Townsley, 16-inch on a barbette carriage | 56,996 |
| `oscarsborg` | Oscarsborg, 28 cm Krupp | 84,795 |
| `longues` | Longues-sur-Mer, 15 cm TbtsK C/36 | 44,402 |
| `katyusha` | BM-13-16 on a ZiS-6 | 136,472 with all sixteen rockets, which share one mesh |
| `merville` | Merville, 10 cm leFH 14/19(t) | 43,270 |

- `models/*.glb`: the finished models. One material each, two 2048 pictures (colour; shade, roughness and metal).
- `previews/`: Cycles renders of the baked models.
- `source/`: the Blender scripts. `kit.py` is the toolkit (parts, bevels, lathes,
  bolts), `finish.py` the paint, bake and export, `mend.py` puts right faces too
  small for the bake, one file per battery. With `pip install bpy==5.*`:
  `python3 run.py <name> clay 01` for a quick grey look, `python3 run.py <name> final`
  to bake, export and photograph (writes to `../out`). `matcheck.py <name>` before a
  bake finds a missing paint, `coplanar.py <name>` two faces in one plane (they flicker; `kit.settle` lifts them apart).
- `measure/`: how the sizes were read off photographs. A camera is solved from
  known sizes, then points are read back off the picture. They want the photographs,
  which are not kept here, and are a record rather than something to run.

## Frame

As the game's: metres, +Z the way the gun points, +Y up, +X to port, ground at
y = 0, training pivot at the origin. Parts are nodes of their own with their pivots
in place: a base, what trains, what elevates (about X), what recoils (along Z).
The Katyusha has `kat_truck`, `kat_turn` (traverse), `kat_rack` (elevation),
`kat_screw` / `kat_rod` (kept in line by `pose()` in `katyusha.py`) and sixteen
rocket nodes sharing one mesh, so fired ones can be hidden.
Guns and mountings only: the casemates and pits are the game's own for now.

## What is measured and what is worked out

- Karl, Fort Drum, Todt, Oscarsborg, Longues, Townsley: published leading sizes,
  shape and fittings off photographs. Not seen in any photograph found, so worked
  out: Todt's rear, underside and port side, Townsley's port side, some fittings low
  in the Longues pit.
- Townsley: her guns were the Navy's 16-inch/50 Mark II on the M4 carriage. The
  carriage's fittings follow a photograph of the closely related M1919's.
- Oscarsborg: sources call the gun L/40 or L/35; L/40 is built. Her training rack is
  drawn as a full circle, where the real one is an arc.
- Fort Drum: the 14-inch M1909 was 40 calibres long; the game's data says 50.
- Katyusha: truck off two museum ZiS-6s, launcher off two parade trucks and two
  wartime photographs. The laying gear to port and the screw are worked out.
- Merville: off a preserved vz. 14/19 (Banská Bystrica) and an M.14 (Fort Sill).
  The breech, sight and laying wheel are worked out. The lower shield hangs down as in
  action (the Banská Bystrica gun has hers swung forward). The game's data calls her L/19 on
  a split trail; the 14/19 was L/24 on a box trail.
