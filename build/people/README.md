# The people, made in Blender

The soldier (US infantry, 1944), the townsman and townswoman, the airman (heavy bomber crew), the hands and
sleeves of the first-person view, and the M1 Garand. Made for the game off published sizes, photographs and patterns of
the clothes; no other maker's model was opened for them. The body underneath is MakeHuman's base mesh and its
targets, which are in the public domain (CC0), named on the Credits screen.

    pip install bpy==5.* scipy pillow
    MH=<mpfb2 data folder> OUT=<dir> python3 <soldier|airman|civil man|civil woman|garand>.py    a look
    MH=... OUT=<dir> python3 figure.py <soldier|man|woman|airman|arms> <triangles> <picture size>
    MESHOPT=<meshoptimizer 1.x index.js> node build/prepare-people.mjs <dir> [who ...]

| file | what it does |
| --- | --- |
| `body.py` | the body: build, face, pose, skeleton and weights |
| `cloth.py`, `tailor.py`, `dress.py` | cut a garment off the body's outline, let it out, drop it on him (the folds are what the cloth did) |
| `skin.py` | face, lips, brows, hair, hands |
| `paint.py` | the materials: serge, twill, webbing, leather, fleece, steel, wood, with wear and dirt |
| `soldier.py`, `civil.py`, `airman.py`, `garand.py` | what each wears and carries |
| `figure.py` | the game's shape: fewer faces, what is never seen taken away, one picture baked, fifteen bones |
| `mend.py` | fills what a baking ray missed and carries every piece's edges out (Blender's own margin ran over its neighbours) |
| `look.py` | quick pictures |

What to know:

- A piece wound inside out bakes well and vanishes in the game: `figure.py` turns those over (`TURNED` in its log).
- What is stiff (a pouch, a buckle, the canteen) follows one place on him, never bent.
- Zones (coat, legs, skin) are written on the points, so sides and townspeople are dyed in the game, not here.
- Sizes: he is 1.79 m in his boots; the Garand is 1.103 m long.
