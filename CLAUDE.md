# Steel Currents: notes for Claude

WW2 naval game. Web build at steelcurrents.com (Render) plus Capacitor iOS and
Android apps. Docs for each part are in `docs/` (ADS.md, ANDROID.md, MODDING.md,
PRIVACY_POLICY.md); read the relevant one before changing that part.

## Branches and deploys

- Work on `claude/quirky-sagan-3od3en`.
- Render deploys from `claude/steel-currents-warship-game-ddpcli` (set in the
  Render dashboard, not in the repo).
- **Render's download of that branch timed out** (25 Dec 2026: 1.9 GB packed, "Operation too slow", "Unable to
  clone"). `.github/workflows/render-branch.yml` (`build/render-branch.sh`) keeps `render-live`, only what the
  server needs, in step with it on every push. Once the owner has set it in the dashboard (Settings >
  Build & Deploy > Branch) Render deploys from `render-live`. Never push to `render-live` by hand; go on pushing
  to the branch above. A new top folder the server reads goes in `KEEP` in the script.
  Render builds with the `Dockerfile`, so it and `.dockerignore` must be in `KEEP` too.
  Both services' slim branches (`render-live`, `christmas-live`) still timed out at 760 MB (28 Dec 2026), so they leave the
  ships' data off and are 3 MB: `*.data.js` goes on `<branch>-data`, listed with its git names in `server/data-files.txt`
  (made by the script), and `server/fetch-data.js` brings each file in, checked and asked for again, as the image is built.
  The Christmas service is plain Node (no Dockerfile): there `postinstall` in package.json runs `fetch-data.js` and `tags.js`
  (28 Dec 2026: without it, `Cannot find module hitboxes.data.js`). It does nothing where there is no list.
- **Push every change to the Render branch, every time** (the owner's standing
  instruction). The owner's other accounts push there too, so first bring
  their work in, then push to both branches:
  `git fetch origin claude/steel-currents-warship-game-ddpcli && git merge --no-edit FETCH_HEAD`
  then `git push origin HEAD:claude/quirky-sagan-3od3en HEAD:claude/steel-currents-warship-game-ddpcli`.
  Never force-push it; resolve merge conflicts keeping both sides' work.
- Do not open pull requests unless asked.
- The repo is public. Never commit secrets. The Android keystore is committed
  encrypted (`android/upload.jks.enc`); its password lives only in the GitHub
  secret `ANDROID_KEYSTORE_PASSWORD`. GitHub Actions secrets can't be set from
  here (the proxy blocks it), so don't try to get round that.

## Ship data CDN (GitHub Pages)

- Render (Free instance type, checked 18 Dec 2026: it spins down when idle; an earlier note here said Pro, which was wrong) used to send every hull itself; that was
  nearly all its bandwidth. `.github/workflows/cdn.yml` now builds the split
  game on every push to the Render branch and publishes it to GitHub Pages
  (`https://steelcurrentsz.github.io/Steel-Currents/`) with
  `cdn-manifest.json` (`build/cdn-manifest.mjs`).
- `server/index.js` (`cdnRedirect`) sends `/js/render/*.data.js` to Pages only
  when the manifest's source hash matches the file on Render, so a hull Pages
  hasn't caught up with is served by Render as before. `DATA_CDN=off` (Render
  env var) turns it off; `DATA_CDN=<url>` points it elsewhere.
- The offline worker (`client/sw.js`) keeps the CDN files under Render's own
  names and answers requests to the CDN from its store, so offline play works.
  A file the line is slow with is answered from its store after 4 s
  (`PATIENCE`), except for a page whose own document came fresh off the line
  (`fresh`, by client id): it waits for its modules, so the first load after
  a deploy never mixes the new page with the last version's modules.
- A packed module asks for its `.data.wasm` by its bytes' tag
  (`?h=`, `binTag` in `build/pack-data.mjs`) with their size, and
  `unpackFile` (client/js/unpack.js) refuses any other bytes; the worker keeps
  each under its tag (`x-steel-currents-h`, `TAGS` from the manifest's `h`)
  and never hands one back to a module asking for another. Asked by name
  alone, a device paired a new module with the last build's bytes (20 Dec
  2026: the Hannover's turrets 2.6 m over her old barbettes, the Aki's
  removed aerial and the Aki's and Oregon's old open bottoms back again).
- Memory (21 Dec 2026): Render Free has 512 MB. The server once zipped and
  held every data file from boot (~500 MB zipped), was killed and the deploy
  timed out ("no open ports detected"). Now it warms only the page, its
  modules and the aircraft, and `served` is an LRU kept under `SERVED_MB`
  (96). Idle ~160 MB.
- Starting up (26 Dec 2026): a deploy timed out, as the server read all 2.2 GB of hull data before opening its port and
  again for the first `/sw.js`. It reads only the first 64 KB of a `.data.js` now (`sourceOf`: a data file that
  imports must do it there, a test) and takes every file's tag from `server/tags.json`, made by `server/tags.js`
  in the `Dockerfile`. **Never read every hull at the start or on a request.** Copied at a tenth of a processor and
  512 MB (cgroups): up in 12 s, 64 s before.
- Pages must be switched on once by the owner: Settings > Pages > Source:
  GitHub Actions (the API for it is blocked from here). Until then the
  manifest is missing and Render serves everything itself.

## Loading screen (26 Dec 2026, owner's asking)

- The game is not entered until every ship is on the device: `client/js/loadgate.js` (`loadEverything`, called at the
  end of main.js before the title is built) counts bytes for the figures (`#boot-mem`) and the bar. Files are put away,
  never opened: all ships in memory at once crash a phone.
- With the worker: it answers `load` with `{have, total, done}` and `fill` takes `lanes`. `OFFLINE.sizes`/`tags` line up
  with `files` (`inventory()` in server/index.js, standalone.mjs); a file whose content tag has not changed is not
  fetched again after a deploy. With none (a private window, a browser that refuses it): `/load.json`, fetched into the
  browser's cache, the version kept in `steel-currents:loaded`.
- Nobody is shut out: offline, no new byte for 45 s, a full device, or no CDN manifest (`wait: false`, every hull would
  come from Render) lets him in as before.
- There is no sign-in screen ("Take command" taken out 26 Dec 2026, owner's asking): main.js gives a new device a
  guest account and opens the title; accounts already there are read back.
- `server/tags.js` also zips every `.data.js` to a `.gz` beside it as the image is built; the server streams that.
- Look (owner's asking): no logo, a small bar of brush strokes, a shell flying at the head of the fill, Stardos Stencil
  lettering, over an original oil painting made from the game's ships (`build/loading-art/`).
- The Christmas site is the branch `christmas-event` (its own Render service), open to 29 Dec 2026 00:00 Manila. Since
  26 Dec it is the live game plus the event's own pieces (`server/event.js`, `client/event/`, `storesafe.js`): to bring it
  up to date merge the live branch into it, and `git diff <live> christmas-event` should show nothing but those. Its ship
  data must be the live game's byte for byte, or Render sends it instead of Pages. It has the offline worker too, and
  `/sw.js` becomes one that clears the store once the event is over.
- The old models (War Thunder, World of Warships) are out of the game but kept: `docs/OLD-MODELS.md`.

## The look of the screens (27 Dec 2026, owner's asking: "like the already in game UI just more refined, ultra realistic")

- The chart room's own layout and colours, made of real things. Two other looks (a joined rail of keys, navy War on the Sea
  panels) were rejected: don't bring them back, and never join the keys along the foot together.
- `build/ui/`: `icons.mjs` draws the shapes, `materials.py` lights them as heights and metals and writes them into style.css
  between its MATERIALS marks (paper, brass frames, keys, icons, gauges, bars). Change them there, never by hand.
- "THE REAL THING", the last part of style.css, lays them on the screens. The frames are border images: a later `border:`
  takes one off, so set `border-color` or give `border-image` after it.
- The keys along the foot are icons alone (`.ki`), each apart. A name is `.key-name`: shown under a mouse, in the MORE tray and on
  the tutorial's arrow. A new key needs a casting in `icons.mjs`.
- **No filler text** (owner's asking: "it makes the game feel ai and random"): nothing says all is well ("sound", "no fires",
  "unoccupied"), repeats its heading or explains how to tap. A line appears only when it tells him something.
- The key that turns the captains off is **AI**, not Bots.
- A panel's compass heading runs the other way from `heading` (`CHART_X`): use `wrapAngle(-h)`.

## Artifact (public web page)

- The claude.ai artifact "Steel Currents" (slug `c087b66a-2ba3-4e48-ad48-12209e464bf2`,
  public) is the split build. Republish it with `npm run build:artifact`, then
  upload `build/split/` with publish_files.
- The host holds at most 512 files and 256 MiB per version, 256 paths and
  64 MiB per call. `build:artifact` bundles each data module into its chunk
  (only the `.wasm` strings stay beside the page) and packs every hull tight;
  the 4 Dec 2026 build was 398 files, 250 MiB, so there is little room left.
- Uploads are patches: remove stale files first (in their own call), then
  send changed files in batches with `index.html` and `sw.js` last.

## Ads and currency (client/js/premium.js)

- AdMob `ADMOB.testing` stays `true` until the user says to go live. Never
  suggest tapping live ads on their own device.
- Passes (`GATES`): Premium Equipment departments 2 ads / 5 h; Modern 4 ads / 3 h;
  Modding 4 ads / 5 h; Aircraft (the Me 262s, A-10, AC-130) 4 ads / 5 h. Permanent unlocks (`UPGRADES`): 5 ads each for +5 own
  and +5 saved design slots. Interstitial after every second battle.
- Steel Scraps (`SCRAPS`): 100 per ad, 10 ads then a 12 h rest; 50 for every
  second battle, no limit. Nothing costs scraps yet (`spendScraps` is ready).
- In a browser there are no ads and passes are free; scraps still come from
  battles.
- All of this is stored in the device's localStorage, so it is lost on
  uninstall or cleared data. Moving it to Capacitor Preferences or server
  accounts has been offered, not done.

## Light, shadows, steel and presets (28 Dec 2026, owner's asking: "the game's main complaint is its graphics")

- `render/skylight.js` (`SkyLight`): the scene's own sky baked into `scene.environment` (0.7 MB; when the scene is made and once more
  when its cloud is in, never a frame), and `HOURS`, the light of each hour: change light there. In battle, title, shipyard and gun park.
  Films (smoke, blasts, splashes, the atomic cloud) were weighed for the old lamps: `filmLight` hands them those, or they burn flat white.
- `render/sunshadow.js` (`SunShadow`, `SHADOW_GRADES`): one map laid tight round the ship looked at, carried with her between draws. Its
  pass has its own culling and coarse copies (`castFrustum` in pixelcull.js). None on Low and Potato, in fog or under a black sky. It replaced Ultra's own rig.
- `render/shipskin.js` patches `ShaderLib.phong` for ships' steel and teak: streaks, rust, bleached teak, the wet band at the waterline, the sky
  in the steel. Keep the `#include` names shellholes.js and sever.js look for.
- Presets: Potato and Low no shadows and no finishing chain; Medium 1024 shadows; High 2048 shadows and the chain without sun shafts (`plain` in
  UltraFX); Ultra all of it. `fxWanted` (settings.js) says which chain. A device High's chain is too much for loses it and nothing
  is said (`plainHigh`, forgotten when a quality is chosen again).
- `pictureShare` and `filmScale`: skins and film are opened smaller where the screen could not show the rest.
- The governor (`govern` in main.js) gives up pixels under 48 fps and stops trying where that buys nothing (a phone held to 30).
- The hull darkens and mirrors in the water beside her (`gShade`, `gSide` in ocean.js), and the far sea goes into haze by its grazing angle.
- The red edge of the battlefield is drawn only within 2.6 km of it (`showBorder`): it lay along every horizon.
- The gun park stands on the battle's own ground and plants (`landMaterial`, `Flora` with `ground`).

## Ultra Graphics (Options checkbox, `ultraGraphics` setting)

- Picks the `ultra` preset in `QUALITY` (`client/js/settings.js`); Potato mode
  wins over it. Battle only: the title screen and the yards are unchanged.
- `render/ultrafx.js`: the HDR finishing chain (sun shafts, half-size bloom, a grade
  with faint grain that does the tone mapping too; no colour fringe: owner's asking) built on three.js passes bundled into `vendor/postfx.module.js`
  (`node build/vendor-postfx.mjs build/vendor-postfx-entry.js vendor/postfx.module.js`).
  `boostAdditive` lets additive fire and flash shaders go past white.
- `render/ultrasky.js`: only the lightning bolts are left in it, and every mode has them. The sky is
  `cloudsky.js` in every mode (below). `ULTRA` define and `uUltraSun` in `ocean.js` give
  the sun's glitter; `HDR` define in `muzzleblast.js`; `flashGain` and a bigger
  flash-light pool in `effects.js`. Everything is wired in `BattleScene`
  (`render/scene.js`, search `ultra`).
- Ultra also gives sunlit foam and a brighter glitter
  (`#ifdef ULTRA` in ocean.js).
- Off on a GPU that has already dropped the page (`GPU.level > 0`).
- Ultra Graphics Lite (`ultraLite` setting, checkbox under Ultra's): the
  `ultraLite` preset (`ultra: 'lite'`) runs every Ultra effect, cheaper:
  1.25 pixel ratio and never under 0.85 (0.7 until 28 Dec 2026: ships were all steps on an iPad; 1 cost a third more a frame), 2x MSAA, 2048 shadow map redrawn every
  other frame, 14-step sun shafts, half-size bloom, 128 sky cube updated each
  second, 8 flash lights (`lite` in `UltraFX`, `lite` in
  `BattleScene`). Made for an A16 iPad that can't carry Ultra. Ultra wins if
  both are set (the boxes untick each other); allowed up to `GPU.level 1`.
- Both go on the moment the box is ticked: `TitleScene.setUltra` (menu.js)
  puts the chain, shadows, sea shading and HDR fires on the title's
  battle behind Options (its own sky, no ultraSky). Then `ultraCheck` in
  main.js times frames (real interval, not `dt`): frames begun in the first 1.5 s
  don't count, then up to 6 s timed, cut short so the verdict is in by 9.5 s
  (`ULTRA_BY`, never under 2 s of frames); under
  24 fps, a build error or a context loss while checking calls `ultraFailed`:
  settings off, boxes unticked, `title.setUltra(null)`,
  `BattleScene.dropUltra()` (keeps ultraSky and bolts), and the small text
  "Device Unable To Handle Graphics" (`#ultra-note` under the boxes,
  `#gfx-note` over the battle). Battles are checked from their first frame
  too. `UltraFX.unboostAdditive` undoes its shader changes.

## Sky, weather and light, every mode (27 Dec 2026, owner's asking: cinematic in all of them, and smooth)

- **No sun or moon is ever drawn, in any mode, only its rays and glow** (owner's asking).
- `render/cloudsky.js` (`dressSky` over `skyDome`): real cloud marched once into a picture of the whole sky, some of it a
  frame, by the hour and the weather, with sunbeams through it; then it is one look a pixel (`cloudAt`, asin and atan the
  short way). The title, battle, shipyard and gun park wear it; the bomber yard has the plain dome. The sky is drawn **after**
  everything solid (`renderOrder` 50), so none is worked out behind the sea. The sea mirrors the same picture; the sky cube is gone.
- **Many kinds of cloud, never only puffs evenly spaced** (28 Dec 2026, owner's asking): `SKIES` in cloudsky.js, one drawn for each battle out of
  `SKIES_OF[weather]` (heaps, mares' tails, a mackerel sky, low rolls, bars and veil; greyer ones when cloudy). `field()` says where low cloud stands, read
  off a map pushed about by miles so the noise's tile never shows. **Great towers were tried and taken out (owner: "looks weird"): don't bring them back.**
  Warps on the thin sheets must stay gentle for their length, or they read as marbled paper. `FRAY` frays edges a pixel at a time (not on Low or Potato). The
  bake costs 1.5 to 3 times the old one, once, in 256 tiles. `build/skyshot.html?sky=day:sunny:mackerel,...&q=potato` shows them by name.
- **Ships and land are mirrored in the sea** under the finishing chain (High, both Ultras): `render/mirror.js` (`SeaMirror`), drawn small before the frame from
  under the water, every 2nd frame on High and 4th on Lite (it is looked up by the way it was seen from, so it does not slip). High took 19% longer with it
  in a software renderer. It waits until the shadow map has been drawn once, or every ship's shader reads a map that is not there.
- `Ocean.lightBy(lights, camera)`: fires, bursts and guns light the sea and lay a road on it in every mode (four at once).
  `render/halos.js`: the glow round them where there is no bloom.
- `weather.js`: rain is streaks with a breadth, snow soft flakes, both in three boxes one in another; rings on the sea (`uRain`),
  lightning on it (`uFlash`).
- `build/skyshot.html`, `build/titleshot.html?scene=&q=` (`__title(seconds)`) and `build/seashot.html` (`__shot` takes `fires`, `bang`, `bolt`) photograph them.

## Sea (all modes)

- The wave train is `WAVES` in `shared/sea.js`, mirrored by `WAVE_GLSL` in
  `render/ocean.js` (a test checks they agree): 24 waves, eight bands of three
  (23 Dec 2026, owner's asking: eight waves were "symmetrical hills"). Crests
  lean the way they run (`LEAN`), are drawn up sharp (`SHARP`, `waveDraw`) and
  stand higher than the troughs are deep (`PEAK`); a test measures all three.
  Raise `SHARP` past ~0.2 and the sea climbs small ships' sides or folds.
  How ships ride is judged over four headings: one heading is luck. Extra short
  Gerstner waves were tried and failed "the sea never leaves the hull", so
  everything shorter than the swell is the client's own and no ship rides it
  (22 Dec 2026, owner's asking: film quality, a wartime look, no stripes from a
  height). `uBreak` (nothing under 11 m/s of wind) breaks the big crests white.
- `render/seafft.js` (`SeaFFT`): the wind sea, a JONSWAP spectrum summed by an
  FFT on the graphics card each frame, in three square patches (two in potato
  mode) of sizes no whole number apart (a test; 6:1 repeats). Per patch: `lift`
  (moves the mesh) and `slope` (slope, mean squared slope, foam), mipmapped:
  what a pixel can't show goes into the glitter's breadth, so the far sea is
  even and doesn't shimmer. `Ocean.prepare(renderer)` must be called every
  frame before anything draws the sea. No half-float targets: flat maps, the
  swell alone.
- **Ask nothing of a lost graphics card, and count nothing as drawn on it** (28 Dec 2026, the owner's iPad: "What happened to all the waves?"). Safari
  takes the graphics away for a moment while a battle loads; every extension reads as missing then and every draw is dropped. `SeaFFT` took that for a card that
  cannot do it (no waves but the swell, all battle) and the clouds went on with a sky half painted. `away(renderer)` (seafft.js) is asked first by whatever is
  made once and kept (sea, clouds, sky light, shore map, atomic and undersea noise); anything new made that way must ask it too. The sea also looks at its own maps once and builds them again if blank.
- **Stripes from a height** came from the swells: their crest colour and
  slope light, and the mesh too coarse for them. Never colour the water by the
  swell's height; its slope light goes with `aloft`, and `gerstner(p, gap)`
  drops a wave the mesh can't carry.
- The mesh is a fan (`fanGeometry`, `fanOf`, `Ocean.aim`) laid over only what
  the camera sees, out to `ocean.reach` (just inside the sky dome; set it
  wherever a dome is hung), and is haze by then. `uZenith` darkens the sky it
  reflects overhead (the waves' contrast); `skyDome`'s `haze` is the sea's fog
  colour, and `sunGlow` the low sun at dawn and dusk.
- Foam everywhere is one baked tile (`seaNoise`: noise, foam net, bubbles,
  soft noise) flooded to a level by `froth(density, net, blur)`. Whitecaps are
  the big patch's folding times the middle one's: either alone is round blots.
- Texture looks are the sea's dearest thing: nearly every pixel takes one look
  a patch (the two tilings meet along a thin border; a dither there showed as
  a checker), the gusts are worked out per vertex (`vSlow`), and `SEA_CRISP`
  (anisotropic) and the 256 grid are Ultra's alone. Time a change against the
  old sea turn about in one run: single timings here are +-15%.
- `build/seashot.html` (static server on :8765) photographs it with ships
  steaming: `?time=&wx=&sea=&q=&ships=&speed=&turn=`, then `__shot({...})`,
  `__time(n)`.

- **The wake is an arrow** (23 Dec 2026, owner's asking): two arms off her stem
  (`ARM_K`, 13 deg, inside Kelvin's 19.5), a second small V off her quarter and
  the trail astern. Nothing white ahead of her stem, along her side between the
  arms, or round her when she lies still: the old strip (`hug`), the cushion
  ahead of her and the pale ring where the sea is held off her deck are gone
  (`dash` in ocean.js: gales only). Don't bring them back. `Wake.fit` tells it
  her real waterline's ends and breadth (from breakers.js). A ship with no way
  on throws no bow spray in an ordinary sea (`watchBow`).
- **The wake is joined to her** (27 Dec 2026, owner's asking: "stick to the hull", "branch out from where the propellers are"):
  the arms spring from where her stem meets the sea at that moment (`Breakers.meet`, off her plating's own ends, `END_LEVELS`), and lie
  to her real waterline (`uSide`); the trail and the quarter V break out **against her side abreast of her outer screws** (`uScrew`, off
  her screw nodes) and fill all she leaves as she narrows aft. No bare sea between steel and white: a test.
- The ship looked at has a fine map of the wake to herself (`WakeField.fine`, `watch`): two sizes, the half one when the screen
  could not show more or frames come slowly (`fineness`). It is the dearest part of the sea; time it before adding to it.
  Low and Potato draw one of her two patches a frame (`thrift`); Potato's sea mirrors no cloud, Low's only far off (`SEA_LIGHT`).
  Timed in a software renderer against the game before this pass: Potato +6%, Low +14%, Medium +17%, Ultra Lite +15%, High +34%.
- Wakes (`render/wakefield.js`) always die by age, piece by piece: a ship
  stopped, going astern, sinking or lifted lays no new track and what she laid
  goes on ageing (`Wake.stop`); the white and the mound round her hull fade
  by `lag` (age past what her speed explains); 128 track points so even the
  fastest boat's trail dies by age, not length. The sea hides the wake map
  inside a hull's waterline (not her deck edge: a flared bow or counter left
  a dark band between her and her wake) and close round a ship whose deck is
  under the sea (`hullWake` in ocean.js). The hull plan's second row
  (`wetRows`: waterline half-breadth, the median of readings, and her
  underside per station; `wz0/wz1`, `wetBeam`) keeps her wake off any part of her the sea has fallen
  away from (bow or stern lifted on a wave), and stops `inHull` cutting the
  sea away under a lifted end (that was the void under her bow/stern). Spray (`breakers.js`) is thrown only off her bow (forward
  ~third) while she drives forward into a sea, or when her bow slams; a sea
  striking her side or quarter throws none, nor does green water on deck.
- The wake map's near patch (2 m a texel) goes out to the ship nearest the
  middle of the view when she is past it (`WakeField.focus`: scope, gun
  sight), else she fell in the 16 m far patch and her bow wave was a blot.
  Never while a ship close by, or her wake, is in the picture (23 Dec 2026: a
  ship on the horizon took it, and the one watched lost her wake on that bearing).
  While frames come under 25 ms the near patch is drawn every other
  frame and the far every fourth.

## Land (23 Dec 2026, owner's asking: real islands and ground, wartime look)

- `render/land.js`. `landMaterial(look)` shades every piece of ground (islands,
  a real coast, craters, trenches, a gun's earthwork) pixel by pixel off where it
  stands: sand and tide line, turf, wood floor, rock, turned earth, farm fields on
  a real northern coast, snow, rain. **No vertex colours**: what lies over the
  ground (burnt, dug) is the attribute `aOver` (linear rgb, how much), and every
  geometry given this material needs it. The land's shape is untouched (it is the
  simulation's). `LAND_LITE` on the light presets.
- `coverAt` (JS) and `LAND_GLSL` do the same sums off the same baked noise, so
  trees stand on what is drawn as wood. Change both or neither.
- `Flora`: near plants are models, the rest pictures of them (16 kinds, four
  sides by four heights) in three rings, planted a square at a time within a
  few ms a frame. `keepClear` (guns), `uproot`/`fell` (shell holes, tanks),
  `replant` (an atomic burst: bare trunks). It is looks only: nothing in the
  simulation knows of a tree. Tropic plants south of 30 degrees
  (`world.lat`), or by theatre where a battle has no place on the chart (`tropicOf`).
- `ShoreMap` renders the ground's height off the terrain meshes for the sea
  (`uShoreNear`, `uShoreFar` in ocean.js): shallows, reef, breakers coming in
  along the depth, wash. Call `setMeshes` after rebuilding any ground.
- Shell holes are bowls of their own in `cratersJob` (scene.js). The atomic
  crater's mesh was wound backwards and had never been drawn; both are right now.
- Pictures and models: `build/land/` (`flora.py` in Blender's `bpy`, `ground.py`,
  then `node build/land/pack.mjs <dir>` writes `render/land.data.js`, 3.3 MB).
  `ONLY=oak,pine` bakes those kinds again. Turf, wood floor, rock and earth are
  Poly Haven's photographs (CC0), fetched and toned by `photos.py` (run it before
  `ground.py`); the rippled sand is `ground.py`'s own.
- `build/landshot.html?map=&time=&wx=&q=&at=lon,lat` (static server on :8765),
  then `__land({ dist, h, az, ground })` photographs it and `__time(n)` times it.

## Smoke in the air (28 Dec 2026, owner's asking: "proper, realistic ... smoke collision and physics")

- `render/smokeair.js` (`SmokeAir`, `scene.smokeAir`): the one air all smoke goes off in, in every mode. Fires' smoke, gun smoke, blasts and
  smoke screens each ask `feel(p, r, dt, age)` where it is: round and over ships, hills and houses, slack in their lee, never under
  the sea. **Looks only**: the simulation's `laySmoke` knows nothing of it, so a drawn screen must stay where the sim's bank is (a test).
- A ship's field (`topsOf`, `fieldOf`: how far every point is from her steel) comes off the model she is drawn with, a class at a time, 1.2 ms a frame;
  masts and wires stop nothing. The wind stopped at a wall gets away along it (`press` in `meet`): without that, smoke hung on it for good.
- `kick` is a blast (heavy guns too): it shoves what hung there, not smoke under a quarter of a second old, which is its own. `through` is a shell of
  120 mm or more or an aeroplane: a tunnel and a twist behind it. New things that go off or fly call one or the other.
- `render/softsmoke.js`: what the smoke shaders share (`SMOKE_U`). Soft: with the finishing chain on, the frame's depth is copied just before the first
  smoke (`SceneDepth`, `renderOrder` 2.5), so no card is cut in a line by steel or sea. Tunnels (`VOIDS`) take the smoke right away and close
  from their sides: a bank is so thick that one which only faded was never seen.
- `smokescreen.js` is the fires' film now, stepped here; most puffs live short (`SHARE`), as old ones lie ten deep. It is the dear part: a bank
  filling the picture made a frame a quarter longer on High and a third on Low, in a software renderer; fires cost no more than before.
- `build/seashot.html`, then `__smoke({ t, wind, fires, screen, wall, shells, bang, eye, look, air: false })`.

### Funnel smoke and steam (28 Dec 2026, owner's asking: "realistic steam/smoke from the funnels like in real life")

- `render/funnelsmoke.js` (`FunnelSmoke`, `scene.funnelSmoke`, the title's too): a thin grey haze at a cruise, dark and rolling while she works up speed
  (`forced`) or a burner is badly trimmed (`dirty`), white steam off the valves when way is taken off her (`valves`), white in snow (`cold`). `FUEL` and `BURNS`
  say what each ship burns: coal, diesels and gas turbines differ. Grey, never brown (`FUNNEL` in flames.js); a `tone` past 1 is steam. Looks only.
- Where from: `hull.funnels`; a carrier's are `CARRIERS` in funnelsmoke.js, as her datasheet gives none (Japanese ones turned down at the water; nuclear ones none).
  **A new carrier, or one whose funnel moved, needs her row** (a test). How big each mouth is: `node build/funnel-tops.mjs`, after `prepare-hitboxes.mjs`.
- Six ships in a real battle on Low: 0.2 ms of script a frame and 3 to 4% more to draw, in a software renderer.
- `build/seashot.html`, then `__funnel({ t, was, wind, quiet, ...a camera })`: `was` is her speed before `speed`.

## Under the sea (23 Dec 2026, owner's asking: cloudy, sun rays, never a black void, "how real life works")

- `render/underwater.js` (`Underwater`, one in `BattleScene` as `water`, one in
  the shipyard). The murk is added to three.js's own fog chunks when the module
  loads (`SEA_VEIL`: loss by the metre with red going first, plus the water's
  own light in closed form), so everything fogged takes it; `begin()`/`end()`
  round a render switch it on and off by shared uniforms (`SEA_UNIFORMS`, plain
  objects on purpose: three.js would copy its own kinds).
- Water is thinned with the distance to what is looked at (`murk`), else a
  battleship seen whole could not be seen; the yard thinner still (`show`, `least`).
- Shafts are 24 sheets across the view (12 on light presets), depth-tested, so
  hulls stand before them; ships overhead put them out; no sun, no shafts. The
  same net (`seaNet`) plays on whatever faces up.
- From below the surface is Snell's window (`uUnder` in ocean.js): sky inside
  it, the water's reflection outside. `uUnder` also starts the fan at 1.5 m, or
  there is a hole overhead.
- `build/undershot.html?ship=&yaw=&pitch=&range=` shoots the yard's;
  `build/seashot.html` with `__shot({ eye: [x,-14,z], at })` the battle's.

## Explosions (22 Dec 2026, owner's asking: war film, never cartoonish)

- Every blast (ship hits, bombs, magazines, aircraft, flak, kamikazes, the
  title's battles) is played from film: `build/explosion-sim.c` simulates
  burning gas, soot and thrown fragments in 3D, `build/prepare-explosions.mjs`
  runs it for three kinds (a gun's smoke and a fire are two more, packed apart) and packs `render/explosionFilm.data.js` (64 frames
  each, 8 x 8 on a sheet: `a` cover/fire/lit from above, `b` lit from right,
  left, front, `m` how it moves by the next frame; `FILM` has each frame's
  width and middle). Full bake N=192: about 15 min on 4 cores;
  `RAW=<dir>` only packs what is there. Never go back to shader noise balls.
- Kinds: `ground` (HE on something solid: black tongues round a short fire,
  then a standing cloud), `fuel` (petrol, cordite: rolling fire to black
  soot), `air` (HE in the open: a black knot).
- `render/explosion.js` (`ExplosionSystem`): a pool of `CARDS` in one instanced
  draw. `card()` plays one film; `blast()`, `smoke()`, `flash()`, `ring()` are
  made of cards. A film starts with a kick (`c.kick`: first gas is fast
  whatever the size) and then runs as the root of its size (`rate`), so big
  ones burn slowly. Smoke goes by optical depth (`tau`), edges first; plain
  fading of alpha read as flat cut-outs. `light()` takes the scene's own sun
  and hemisphere. `tone` 0 soot, 1 dust, 2 spray. The film is shared by every
  scene, loaded once, handed to the card a sheet a frame; `filmScale(q)`
  shrinks the sheets for lighter presets (about 84 MB of texture at full).
- `effects.js`: `explosion` (with `vel`, or 45 m up, an aeroplane's petrol),
  `impact`, `magazine` (pillar of `fuel` cards stood on end, base surge, ring,
  secondaries), `burstRemains`, `wreckage` (heavy pieces out of `debris.js`),
  `burstLight`.
- `build/blastshot.html?what=ship|hit|magazine|air|flak|impact|armed|deck&t=`
  (static server on :8765; `ship=`, `scale`, `dist`, `el`, `az`, `night`) lays
  the moments of one side by side.

## Debris, guns' magazines, towns and windows (27 Dec 2026, owner's asking: "realistic", "not just disappearing")

- **Planes' fires are the film too** (`PlaneFires` in airfx.js, `build/planefireshot.html`): the old shader skin is gone.
- **What is thrown floats or sinks** by what it is made of: `render/afloat.js` (`afloat`, `swim`). Planking, boards, crates,
  drums and rafts (the last five shapes in debris.js) ride the sea, fill and go down in a minute or two; steel goes at once. A
  foundering ship lets `flotsam` go. Capped (`most`); the one longest afloat fills first.
- **A gun never just disappears.** Its deck shot away, it drops into the hole canted and burnt out and stays (`dropMount`, `settle`).
  Only its own magazine takes it off (`toss` with `how: 'mag'`): the gunhouse goes up whole and burning on `effects.gunMagazine`, and
  the empty barbette burns (`openBarbette`). In a ship's magazine the three biggest guns over it go up whole (rupture.js).
- **Towns** (`collapse.js`, `works.js`): every kind of damage throws pieces, by `bw` (how hard), `by` (how high) and `bs`
  (a shove, not a burst) on the `ruin` event; a building hurt but standing sheds bays and roof (`shed`), a sea wall its blocks (`breach`),
  bullets chip (`chip`). `at.soft` is a bullet: it never flattens a heap. An atomic shock's buildings wait their turn (`stepWaiting`, 4 ms a frame).
- **Windows** (`render/shatter.js`): looks only. A bomb of 200 mm or more, a shell of 280 mm or more and an atomic front break the glass
  out to `glassReach`; a map of what is broken (256 square, kept a world) is read by townskin.js, splinters are `shards.js` with `heft` -1.
- **An atomic front** (`render/nukeblast.js`, `scene.nukeBlast`): a low wall of dust or spray at the foot of the shock (its cards' width
  grows with the ring: fixed, they came apart as cotton balls), a gust on `effects.wind` out and then back in, trees laid flat (`Flora.gale`), street
  things and floating debris driven on. Its lamp has no halo (`userData.bare`): it stood before the cloud like a sun.
- Any pool that adds to `updateRanges` must send all of itself when frames went undrawn (shards.js): else what was thrown meanwhile is never seen.
- Shots: `build/blastshot.html?what=turret|drop|apart|flotsam`, `build/landshot.html?town=1` then `__ruin({ how, nk, cal, bomb, glass, before })`
  and `__run(s)`, `build/nukeshot.html` then `__blow({ t, land, dist })`.

## Gunfire, and rockets' and missiles' flames (27 Dec 2026, owner's asking)

- **A gun's smoke is film**: kind 4 (`gun`) in `build/explosion-sim.c`, a gun's charge let go at the muzzle, packed by itself
  (`ONLY=gun node build/prepare-explosions.mjs`, over an hour at N=192) into `render/gunFilm.data.js`, loaded with the blasts'. Pale, soft
  heads, out of its fire in a third of a second. Never go back to noise balls, nor to the `fuel` or `ground` film for it: that read as coral.
- `render/muzzleblast.js`: `fire()` lays cards of it down the bore in the scene's own `ExplosionSystem` (`blasts.bursts`; the gun
  park has its own pool), a barrel beside one that has just fired adding only a few. Its own mesh is the flame alone: the glare
  and the jet. `kick`/`kickT` on a card are how its film is hurried through the fireball; `pale` is smoke that whitens as it thins.
  Light guns' smoke is thin on purpose. No ring on the water, only a torn mist.
- `render/rocketfire.js` draws every rocket's flame **and every guided missile's** (no more cones in missiles.js): a white needle beaded
  with shock diamonds in a torn orange sheath. Keep the glow small, or it hides both.
- `build/gunshot.html?cal=&n=&turrets=&t=&night=1&dusk=1` (static server on :8765) photographs a salvo, `film=1` a card of each film;
  `rocketshot.html` takes `follow=1`.

## Rounds in the air, and how closely each gun shoots (29 Dec 2026, owner's asking: no twitching, out of the barrel, real dispersion)

- **The picture flies every shell itself** along the battle's own curve: `flightOf` (protocol.js) tells a round's velocity, pull, fuse and
  the gale's push as it leaves and once in 12 snapshots after; `client/js/shellflight.js` (`ShellFlight`, no three.js in it) flies it on. Never draw
  a round from one snapshot to the next again: that was the twitch. A recording with no `v` in it is drawn the old way.
- **A round starts at the drawn muzzle.** `muzzle` and `gsFire` carry `sh` (the rounds gone) and `tk` (`goneTick`: the tick they left in), are held
  back to that moment (`GUNS_LATE` in game.js), and `shellFlight.fired(ids, points, st)` pairs each round with a barrel; it is on the battle's line 1.1 s
  later. **A new gun that fires shells must send both.** Aeroplanes' rockets: `offRails`.
- `noseAlong` (ordnance.js) turns a round with no roll. Not `setFromUnitVectors`: it has no answer for -z and flicks.
- **Dispersion is `shared/dispersion.js`**, a line for each gun by name (a test asks that every ship's gun has one): `p` in range, `m` the cone, `aim` how
  its laying wanders, `lay` a modern gun's share of laying error. `gunError` splits it into each round's own and the salvo's together (`layingOf`).
  Lines marked (r) are trials; **the rest are estimates**. Anti-aircraft damage and the odds of a Phalanx's kill are as they were.
- `Flak.salvo` is all tracer: `mouth(i, out)` is asked as each round goes, so a late one leaves the barrel where it then is. Light guns are laid
  ahead of the target by their own rounds' speed (`lightLay`, scene.js) and only those round on it fire (`lightOn`); `engage` puts a battery on
  what the battle says it is shooting at, `trackLight` a Phalanx on its missile. A jet's guns fire off every machine as drawn (`heavyDrawn`).

## Splashes (24 Dec 2026, owner's asking: real life, WW2)

- Every splash (shells, bombs, near misses, depth charges, torpedoes, bullets, wreckage, wrecks)
  is film of water simulated in 3D: `build/splash-sim.c` (it includes `explosion-sim.c` for its
  air) throws millions of drops, jets and spray, `build/prepare-splashes.mjs` packs four films
  into `render/splashFilm.data.js` (two shells, a bomb, a depth charge; each from the side and
  from overhead). `RAW=<dir>` only packs what is there; the full bake is about 25 min on 4 cores.
  Checked against photographs: Enterprise at Santa Cruz, Bunker Hill 1944, Fanshaw Bay 1944.
- `render/splash.js` (`Splashes`): a splash is one card stood on its foot and one laid on the
  sea (its skirt; seen from overhead it takes over). Its height is `splashSize`; it runs as the
  root of its size, so a great one stands and falls slowly. Never go back to meshes of
  columns and crowns, or to soft puffs (a ship's own spray: see Water off the hull); loose
  drops are thrown only when a hull is near to catch them.
- What it leaves on the sea (`RING_FRAG` in wakefield.js) is a small torn patch of foam as broad as its
  foot, gone in about a dozen seconds. No pale discs and no white rings.
- `build/splashshot.html?time=&wx=&sea=&ships=` (static server on :8765), then
  `__splash({ hits: [{ x, z, cal, kind, at }], t, eye, look })` photographs them.

## Water off the hull (28 Dec 2026, owner's asking: "super realistic water splashes from the hull ... like real life")

- What a ship's bow throws is film too: kinds 4 to 7 in `build/splash-sim.c` (a sheet jetted up a slanting plate, two takes, each
  from abeam and from ahead), `ONLY=bow node build/prepare-splashes.mjs` -> `render/bowFilm.data.js` (0.8 MB). `render/bowspray.js`
  (`BowSpray`) plays it, a pool of 340 cards in one draw; the take is chosen by where the eye is, and it runs as the root of its height.
- `render/breakers.js` says where and how high, off the real sea against her plating: `cut` (her stem at speed: jet from how fast sea and
  side close; needs 4 m/s), `slam` (her bow coming down), `burst` (a crest at her deck edge). `beside` keeps every sheet outside her side.
  The rules stand: nothing from a ship lying still in an ordinary sea, nothing off her side or quarter. Never go back to noise sheets or puffs.
- How fast she goes is `view.speedNow` (`trueWay` in breakers.js), never her movement over the frame's clock: that is held to 0.05 s after a long frame and
  runs slow in a battle sped up, so she read as thrown about and no spray flew in a real battle.
- Motor boats (PT, S-100) have a plan marked `low`: they throw spray, no higher than suits them, but the sea is not held off them.
- `bowwave.js` and `seaSpray` (game.js), the old puffs, are gone.
- High +5% a frame with two ships throwing all they can, in a software renderer; nothing to be told on Low and Potato.
- `build/seashot.html`, then `__spray({ t, h, eye, at })`: steams `t` seconds, or till a sheet `h` metres high is up.

## Cockpit weapons (aircraft flown by hand)

- The release selector (`client/js/stores.js`, `fly-stores` in index.html)
  lists every store the plane's yard load out gave her (bombs, rockets,
  torpedo, each missile kind on her rails, off the wire's `bm`/`rp`/`tq`/`rk`).
  T steps it, 1-9 picks, Y single/ripple, G or the DROP key releases what is
  selected; a selected missile holds the seeker to that kind (`f.only`,
  `seekRack` in lockon.js). The `drop` message carries `w` (store) and `n`
  (count, 0 = all); `dropOrdnance(state, ship, id, { w, n })` spends her only
  when nothing is left. Heavies keep their own bomb-bay flow.
- The cockpit keys are themed as a wartime panel (brass bezels, olive-drab
  knobs, red guarded release): the block at the end of `style.css`.

- **Safari makes no `click` while another finger is on the glass** (28 Dec 2026, owner's report: held a finger on the other side,
  pressed fire, nothing). `client/js/tap.js`: `tapsWhileHeld` gives every button on the battle screen its tap then; what is
  held down (triggers) goes through `onHold`, which goes by the finger's touch, not its pointer capture, which Safari takes away.

## Me 262s (premium aircraft)

- `me262` (A-1a, 4 x 30 mm) and `me262u4` (A-1a/U4, one 50 mm) in
  `shared/bombers.js`, era `premium`, with a `cannon` entry instead of bombs.
  The store's Aircraft department (`renderPremiumAircraft` in main.js) and the
  bomber yard's Premium list both sit behind `askGate('aircraft')`.
- They are heavy squadrons (a Kette of three, spawned like bombers) flown by
  `stepJet` in sim.js: inbound at bombAlt, a shallow gun dive on the target
  (`JET_*`), bullets from each machine (`jetFire`), pull-out, run away, come
  round, for as long as they fly (bullets are unlimited, so `loads` is never
  spent). Flown by hand, DROP fires the guns (`dropb`, `fireUntil`). The
  snapshot sends their pitch (`pt`).
- Bomber yard: "Flight of 3" / "Single" under Commission (`bomber-count`,
  hidden for a type with `flight: 1`). The briefing keeps `allyBomberN` /
  `enemyBomberN` beside the bomber lists (1 or 3 each); the request carries
  them, `oneOf` in server/setup.js hands `count: 1` to `addBomber`. Missing
  means a flight of three. Multiplayer passes `allyBomberN` too (server/mp.js).
- Passes run out: after a pass's hours it needs all its ads again
  (`watchAdForGate` resets the count when it opens).
- Flown by hand, the jet's trigger sends `gunj` (`holdJetGuns`) and she
  draws her own tracers (`MUZZLES.me262*` in render/planes.js): the burst off
  the wire is never drawn for the aeroplane being flown.
  In the cockpit she is a fighter (`f.jet` in takeHeavy): fighter agility and
  climb, the gun ring and lead, guns on the triggers; no release key, no
  WALK ABOARD.
- iPad: Safari needs `-webkit-user-select`/`-webkit-touch-callout` (set on
  html/body and `.cockpit`); a long press otherwise started a selection that
  kept the touches. The flying surface also refuses touchstart/touchmove's
  default and clears any selection (`unselect` in hud.js). Don't cancel
  touchstart on the fire buttons: in Chromium it stopped them firing.
- Every aeroplane's bullets are unlimited, but come in belts: `BELT_PER_GUN`
  (250) a gun, the jets' `jetBelt` (100 a 30 mm, 22 for the 50 mm); shot out,
  the guns are dead for `RELOAD_S` (5 s) and the trigger shows ↻ and the
  seconds (game.js, `setAmmo(n, reload)` in hud.js). Bombs, rockets,
  torpedoes and missiles still run out.
- BOMBS AWAY (the shell camera, `bombSource` in game.js): a heavy with bombs,
  or a hand-flown plane that has had bombs (`f.hadBombs`) rides her own bombs
  down (`bm` on a shell is the plane's id); jets and planes with no bombs
  don't get the key. AI carrier bombers' bombs are events, not shells, so a
  watched (not flown) dive bomber has nothing to ride.
- Models: both made for the game (`build/airkit/kinds/me262.py`; see The heavies made in
  Blender). `jetBomber` in planekit.js draws them (no airscrews, bay, turrets or cutaway).

## A-10 and AC-130 (premium aircraft)

- Both behind `askGate('aircraft')` with the Me 262s (era `premium`,
  `shared/bombers.js`), armoured: `armoured` multiplies what `hurtBomber`
  takes. Both fight aircraft too (`dualPurpose`); an order onto an
  aeroplane off the plot (`airOrder`) puts them after it.
- `a10` (flight of 3): a `cannon` (GAU-8, `dp: 1`, `barrels: 7`) flown by
  `stepJet`, plus `stores` per machine (`bm.stores`: bombs, Mavericks,
  Hydra rockets; Mk 82/84 in `STORE_BOMBS`): two Mavericks a run in
  (`fireMavs`, `MAV_*`), a rocket ripple and a pair of bombs off a CCIP
  sight down the dive (`hogRockets`, `hogBombs`), gun on air crossing her
  nose (`jetSnap`). Snapshot `st: [mav, bombs, rkt]`. Flown by hand she is a
  jet with the release selector (`f.hog`, `hogWire`, `hogMissile` in
  game.js): `dropb` carries `w`/`n` to `dropStick` -> `hogRelease`.
  Her stores are drawn by `render/a10Stores.js` on the model's pylons
  (`meta.pylons`), lifted as trims (`kind: 'store'` in heavies.js) and shown
  per machine off `st` (`heavyTrim`). GAU-8 belt 1,174 rounds (`jetBelt`).
- `ac130` (flies alone, `flight: 1`): `stepGunship` flies a left-hand pylon
  turn (`gunship.orbit/alt/speed`) with the target off her port wing;
  `gunshipGuns` serves two 105s (shells, fused to burst on aircraft) and a
  30 mm (bullets), each gun's muzzle (`z`, `out`, `y` in her model frame).
  Events `gsFire` (105s: `b`, `up`) and `airGuns` with `gs`; drawn from her
  drawn pose (`gunshipMuzzle` in game.js). Flown by hand her crew keep
  fighting the guns; no release key, no walk aboard.
- Models: both made for the game (`a10.py`, `ac130.py`; see The heavies made in Blender). The
  A-10's pylons are `meta.pylons`, the gunship's muzzles her guns' places in shared/bombers.js (a test).

- AC-130 gun sight (`openGunSight` in game.js, B / DROP / the GUN SIGHT key):
  the camera at the drawn muzzle of the station's gun, held level (no roll)
  and ground-stabilised on the point under the cross (`gunSightCamera`,
  `gunSightPoint`: land, sea or a ship by id, followed as she moves); clamped
  to `GUNSHIP_ARC` (sim.js) off her port beam. Her own model and muzzle
  flashes are not drawn while it is up. Stations are guns grouped by bore
  (`gunshipStations`: 105s, 30 mm; 1-2 / T, Z or wheel zooms through
  `GS_ZOOM`). `gsg` (room.js) -> `layGunship`: her crew leave manned guns
  alone for 1.5 s (`bm.gsMan`), a 105 is laid for its drop onto the point
  (`gsShellAt`, led for a ship's way), the 30 mm streams `hold` seconds.
  Reload state on the wire as `gc`. Flown by the player, she flies a pylon
  turn round the sight's point by herself (`steerAim`); the drag goes to the
  sight, and the cockpit's other controls are hidden (`.cockpit.gs-on`).

## Where a battle may be fought (25 Dec 2026, owner's asking: any or all of the four pins on land)

- `DeployMap.checkPins` (client/js/deploy.js) raises the battlefield the box makes and asks `hasSeaRoom` (shared/world.js):
  one place, `SHIP_ROOM` (375 m) off every shore, where any ship in the game floats. No other rule on the pins. A box without it goes red and
  is not handed to the briefing (the last good one stands).
- `mainWater(world)` is the one body of water both fleets form up on (`spawnPoint`, `LayoutMap.float`, by `nearestSea` when the line is
  miles inland), never one either side of an isthmus or on top of each other. **A longer or deeper hull may need a bigger `SHIP_ROOM`** (a test).
- The Caspian is the one inland water in the world's data; no other lake is in it, so those are refused.

## Docking (23 Dec 2026, owner's asking: she sails to the dock and stops, never glides and clicks in)

- `stepDock` (sim.js) steams her in on her own screws and rudder along a track
  (`shared/docking.js`: turn, straight, turn, checked for water under her), stops
  her 14 m or more off the quay (`standOff`), then her lines go over and she is
  hove in at about 1 m/s (`HEAVE_IN`). Never move a docking ship sideways or
  faster than she steams: a test holds both. Casting off is the same backwards.
- `dockState` on the wire (`dk`): 1 standing in, 4 hove in, 2 fast, 3 breasted off,
  5 standing out; `dp` is her pace, twist (one screw ahead, one astern) and wheel for
  the captain's own screen. Planning is spread over ticks. Only a ship that finds no
  water, or gets nowhere (`d.idle`), is handed to the tugs (`TUG_SPEED`).
- Lines: `render/moorings.js`. `build/dockshot.html?ship=&a=&r=` shoots a docking.

## Tanks made in Blender (24 Dec 2026, owner's asking)

- The Sherman, Tiger I, Chi-Ha Shinhoto and T-34-85 are models made for the game off
  drawings and photographs: `build/tanks/` (README there: how to run it, what is
  measured, what is worked out). The Sketchfab models they replaced, their data and
  their makers' credits are gone. Glbs and what the game must know of each
  (`<id>.json`: ring, trunnions, muzzle, wheels' seats, the track's line) are in
  `assets/models/tanks/`; `prepare-batteries.mjs <id>` packs them into
  `render/<id>Tank.data.js`, fetched and let go of as the coast guns are.
- `render/tankModel.js` hangs her: hull, turret, cradle (lifts), gun (runs back), and one
  wheel, sprocket, idler and link of each kind drawn everywhere it stands in one call.
  `roll(left, right)` works the tracks; `workTank` (game.js) feeds it from how far she has
  gone, lays her gun and runs it back. A test holds that the ground run lies still.
- **Move a ring and `turret.pz` in tankarmor.js moves** (a test). `RELIEF` in the packed
  data is how far the surface picture's red stands off her plate (cast skin, chips).
- Crew: the Chi-Ha has four men (no loader seat; `crewRoles` counts a missing seat as nobody).

## Coast batteries made in Blender (22 Dec 2026, owner's asking)

- Merville, Longues, Katyusha, Oscarsborg, Fort Drum, Todt, Townsley and Karl are
  models made for the game off photographs (`build/batteries/`: scripts, previews,
  README on what is measured and what is worked out; `assets/models/batteries/*.glb`).
  Never go back to guns built out of boxes. The flak88 and gustav are of the same kit since 27 Dec 2026.
- `MESHOPT=<meshoptimizer 1.x index.js> node build/prepare-batteries.mjs [ids]`
  packs them into `render/<id>Battery.data.js`: rigid pieces with two coarser cuts
  each (0.6 pixel rule, `choose` in batteryModel.js), one colour picture and one of
  roughness and metal. The repo's own meshoptimizer (0.22) can't thin across UV seams.
- `render/batteryModel.js` fetches one when it is wanted (`loadBatteries`,
  `batteryReady`), `releaseBatteries` lets the card go of it. `buildBattery` gives
  `pending: true` until it is in; the battle and the gun park then build it again.
- `MODELLED` in battery.js: what trains, lifts and runs back, stroke, `foot` (what
  stands on the ground). `guns[].mouth` is the bore's frame where what recoils does
  not lie along it (Oscarsborg goes up a slide). In battle a gun's flash comes out of
  its model's muzzles and it recoils (`shore`, `view.fired` in game.js).
- An emplacement's floor (`batteryApron` in scene.js) has no polygon offset, only its
  bank: drawn forward it covered base plates a few centimetres high.
- The claude.ai artifact has not been republished with these (about 9 MB more).
- `build/gunpark.html?id=&yaw=&pitch=&range=&back=1&elev=` (static server on :8765)
  shows one as the gun park does.

## 8.8 cm Flak 37 and Schwerer Gustav (27 Dec 2026, owner's asking)

- Both are of the battery kit now (`build/batteries/source/{flak88,gustav}.py`, packed by `prepare-batteries.mjs`): no more
  models of other people's among the guns ashore. `buildFlak88` and `buildGustav` in battery.js add the pit and the rails.

## People and their rifle (27 Dec 2026, owner's asking: "model the remaining stuff ... remove its credits")

- Soldier, Garand, airman and the hands of the first-person view are made for the game: `build/people/`
  (README there), packed by `build/prepare-people.mjs` into `render/people<Who>.data.js`. The body under them is MakeHuman's
  base mesh (CC0, named on the Credits screen); their clothes are dropped on it by Blender's cloth solver.
- `render/people.js`: a man is one skin on fifteen bones. `Crowd` draws every man of a kind in one call a cut (four cuts, bones in
  a float texture), so **never give a soldier a scene graph or a mesh of his own**. `infantry.js` poses them (`pose`; the hands go where
  `GRIP` says on the rifle). `airman.js` is a `SkinnedMesh` each: his joints `J` are the model's (a test).
- **Blood and what is inside a man** (27 Dec 2026, owner's asking: "realistic blood and guts") is `render/gore.js`, for soldiers
  and bomber crews alike. What lies on the ground is a picture of how **deep** the blood is (`atlas`), flooded to a level: pools creep out, are nearly
  black where deep, and dry brown. Lumps are wet shapes (`SHAPES`); gut is chains that hang and drag (`Ropes`), one bent tube in the
  shader. Never go back to balls, capsules or plain discs. Everything is instanced and capped.
- **The dead are never posed or tipped over** (owner's asking: "isn't stiff"): `render/ragdoll.js` (`Doll`, no scene in it) lets go of a man as
  he stood, soldier or airman. `cut(part)` parts him at any of fourteen joints, and each piece goes on bending. He sleeps when still and costs nothing.
  An airman in a seat hangs in his straps (`pins`) and sways as she banks. A living man hit is jolted (`jolt`) and limps.
- **Wounds are where he was struck**: `struck` finds the bone and the skin in front of the round and behind it, `mark` keeps up to four a man
  (`WOUNDS`, on him as he was modelled), and `SOAK`/`DENT` draw the hole and the soaking cloth: rows of the bone texture in the `Crowd`, `uWound` on an airman.
- **Blood on walls** is `Thrown`: a cone the surface's own shader works out for itself, running down what is upright. `paint(material)` once
  for whatever it may land on: a bomber's inside (`aboardThrown`, airman.js) and the town (`townThrown`, townskin.js). No decals to fit.
- `build/goreshot.html` lays it all in a row; `peopleshot.html?row=dead,apart&close=0` (`fell=n` times it), `who=airman&hit=4&at=x,y,z`,
  `heavyshot.html?kind=lancaster&hurt=0,2,4`.
- `fps.js`: hands and rifle in the first person are the same Garand and `peopleArms`, her op rod, clip and trigger finger moving.
- `build/peopleshot.html?row=stand,aim,walk,run,kneel,reload,dead,apart&dist=&az=&el=&ty=` (`who=airman|arms`, `n=` times many)
  photographs them. Look at one close and from all sides after any bake.
- **There are no townspeople**: the towns, harbours and airfields are empty of them (taken out 27 Dec 2026, owner's asking). Don't bring them back.
- Monster One is still the owner's model with its credit: the owner asked that she not be remade yet.
- `figure.py` bakes with no margin of Blender's own (it runs over the pieces baked before: cloth on a cheek); `mend.py` carries the
  edges out and fills what a ray missed. The airmen are drawn at `FIT` (airman.js) so every one is inside his bomber's skin.
- The Garand is aimed through her own sights: `SIGHT` and the `ads` pose in fps.js go with her model (a test).

## Carrier aircraft: dive attacks, let-downs, going in (shared/sim.js)

- A dive bomber's attack (`diveStage`) is flown on her lift by `liftFly`: she
  banks to point her lift where she wants to go and pulls, and heading, path
  and bank all come out of that (no separate heading and climb-rate asks).
  She runs in with the ship off to one side (`peelPoint`, `p.peel`, applied
  where `p.tx` follows the mark), holds her height the last `DIVE_SETUP`
  metres, brakes out, peels off when the ship is `DIVE_ROLL_AT` below her
  horizon (rolls past 90, pulls through on her back, unwinds the same way:
  `dvUnwind`), dives ~67 deg down a line laid a little past the ship, and
  pulls out and zooms off on the same flight model. Float planes
  (`glides`, i.e. `isSeaplane`) glide-bomb instead: `GLIDE_*`, no brakes, no
  roll onto their back, 34 deg.
- Ordinary height changes (`ordinary` in the autopilot) let down at most
  ~15 deg (`LETDOWN_*`), and ease off their sink as the sea comes up; one
  arriving at `SEA_FLOOR` sinking faster than `SINK_FATAL` goes in. Nothing
  (`buffet`, `stepAirSpacing`) lifts a plane that is already below 14 m.
- Only Second World War Japanese machines go into ships (`mayGoIn`,
  `KAMIKAZE_TYPES`, or an untyped flight off a WW2 `jpn` ship). Anybody
  else's doomed or one-way machine turns for the ship that launched her
  (`goHome`) and ditches there when her fuel is gone.

## Fighter handling and set pieces (`shared/pilot.js`)

- The player's aeroplane and the simulation's dogfighters fly one `Pilot` on her book figures (`AGILITY` 1), so
  neither out-turns the other in the same machine. Cruise flights still turn on `sustainBank` (aero.js), unchanged.
- **Heavy, as War Thunder and real life have it** (28 Dec 2026, owner's asking: play testers found the flying
  unrealistic; it took the place of "turning without limit", 12 g at any speed, 13 Dec). Don't bring back a g floor or a
  roll faster than her book.
  - A wing gives speed over stall squared (`wingPull`), her spar `gLimit`; near the wing's end she buffets (`p.buffet`, the
    cockpit's eye shakes) and pays for it in drag (`burble`). A WW2 fighter goes about in 6.5 to 9 s and comes out slow.
  - `stiff` (aero.js, a share of top speed) is where her ailerons go solid: the Zero and the 109 early, the Corsair and
    the P-51 late, jets never. `TORQUE` pulls her to one side when slow with the throttle open.
  - `p.grey`: past `tolerance` g for seconds his sight closes in (`#fly-grey`) and he can hold no more than that.
  - `instruct` (mouse aim) banks only as far as holds her level (`most`), and begins to roll out by how fast she can roll
    (`out`: the Avenger swung 14 deg past). A turn held level for ever never spins her; a heavy is kept further off the
    edge (`big`). By hand she departs only hauled well over her nose, near the stall.
  - AI: `df.out` (dogfight.js) works out the height a pull-out takes and hauls out straight ahead. Without it one
    in three lost went into the sea.
- Set pieces (`MANEUVERS`): the old seven plus `hammerhead` (stall turn) and,
  past the stall, `cobra`, `bell` (Kvochur) and `kulbit`. `Pilot.ps` is her
  nose's angle off her path beyond her wing's (added in `attitudeAlpha`, so
  `body()`/`attitude` and the drawn plane follow it); `psWant`, `psG`,
  `idle`, `pivot` are what a set piece asks; `tailSlide()` turns her path end
  for end at the top of a bell. Only `postStall(a)` machines (aero.js: the
  F/A-18, F-35C, Rafale, Su-33, MiG-29K) come back; anything else past
  `PS_WEAK_MAX` (or falling off a bell, or a heavy machine at a stall turn's
  top) `departNow()`s: `DEPART_S` of spin with the stick taken off the pilot.
- The AI (dogfight.js) flies them as set pieces (scripted, the easier way)
  and throws cobra/kulbit/bell when a modern jet is about to
  be shot, a cobra instead of a barrel roll on an overshoot, and sometimes a
  stall turn for an Immelmann; its bore follows `body().n` while `ps` is up.
- Player: no keys for set pieces (owner's asking, 13 Dec 2026); every one is
  flown by hand. `pilot.manual` (set in game.js for the player's own) lets
  `instruct` haul the stick past the buffet when the marker is dragged well
  over her nose (`haul`); slow, where the wing runs out before the spar,
  that is `over` in `substep`: a `postStall` jet's nose goes up off her path
  (a cobra; held on past half a turn, a kulbit) and comes back when let go,
  anything else departs after 1.1 s (`overT`). Stood on her tail under
  12 m/s (no set piece flying) a jet `tailSlide`s (`slide`: path held at
  0 g, nose falls through forward: the bell) and anything else departs.
  `stepFlight` lets the view ride her path only during a spin (`aimAtNose`).
  `ps` goes on the `fly` message and the flight's wire entry (protocol.js),
  and other screens add it to the drawn pitch; a jump over 2 (a tail slide,
  a kulbit's wrap) is not blended.

## Escorts (P-51D) and the bombing B-52 (21 Dec 2026)

- The aircraft icon's dialog is "Commission Land-Based Aircraft", lists WWII,
  Escorts, Modern, Premium (`BOMBER_ERAS`, `data-bera` in index.html).
- `p51` (era `escort`, `escort: true`, shared/bombers.js): made for the game
  (`p51.py`; `MUZZLES.p51` in planes.js).
  Flown as a heavy-squadron jet (`stepJet`, six .50s as `cannon`, `dp`):
  `escortFoe` finds the nearest own heavy squadron (her charge) and the enemy
  aircraft nearest it within `ESCORT_SWEEP`; with none she keeps station on
  its flank (`escortPlace`), with no heavies she sweeps `ESCORT_FREE`.
- Up to `ESCORT_MAX` (24) a side, apart from `BOMBER_MAX` heavies. The yard's
  count is "Flight of 3" / "8 Aircraft"; `commissionEscort` (briefing.js)
  tops up a part flight and always lays them in flights of three (a last one
  of 1 or 2). Server: `airKept`/`flightOf` in server/setup.js.
- B-52H (`stratofortress`): no more cruise missiles. A cell of three with
  27 x 750 lb M117 each (`payload`, `bayAt`), laid as a stick like every
  heavy's. Her bay's doors are parts of her model; planekit `b52Bomber`
  hangs the 27 bombs (three rows, three abreast,
  three tiers, bottom tier first to go), `liftTrims`, `rackKind: 'stick'`.
  The ALCM code in sim.js stays, unused (`B.alcm`).
- `build/heavyshot.html` takes `out=1` (outside, not walked aboard) with
  `eyes=[[x,y,z,yaw,pitch]]` (yaw: the camera looks along (sin yaw, cos yaw)).

## AA rockets, ASW projectiles, underwater bursts (19 Dec 2026)

- `aaRockets` on a ship's class (shared/ships.js): Hyuga's six 12 cm
  28-tube launchers (kind `thermite`, 20 s reload, burst near aircraft:
  `burst {r, hit, fire}`), the Hood's five 20-barrel 7-inch UPs (kind `up`,
  20 s: a parachute mine on a wire that snags an aeroplane and blows).
  sim.js: `stepAaRockets`, `aaRocketSolution`, `fireAaRocket`,
  `aaRocketBurst`, `stepAirMines`; events `arFire`, `thermite` (`s` speed),
  `upOpen`, `upSnag`. Wire: ships `at`/`ae`/`ar`, shells `rk`
  ('aa12'|'up'|'rbu'|1) and `hh`, charges `k`, snapshot `am` (mines).
- Launchers are the models' own: kriss-hull's `elevate` gun option splits a
  launcher into house (trains) and tubes (elevate on a trunnion). The Hood's
  five UPs are one drawing (`up20` in royalnavy.py), the four on her shelter
  deck copies (`copy: true`) on the model's seats; B's stands first.
- The Hyuga's six are the finer launcher (`rk28` in `build/ships/ijn_mounts.py`, 30 Dec 2026, the owner's asking): shelves of
  6, 6, 6, 5 and 5 tubes, trunnion 1.17 m up. The Shinano keeps the old `rk12`.
- Client: `render/thermite.js` (pellet trails, path solved in the vertex
  shader), `render/airmines.js` (canopy, canister, drogue, wire),
  `render/uwblast.js` (see Blasts under the sea). `fx.underwaterBlast(x, y, z, kg)` is called for
  `torpHit`, `torpKill` and `dcBurst` (depth charges, Hedgehog, RBU).
- `ROCKET_KINDS` in rockets.js (m13, rbu, aa12, up, hh), drawn at their real
  length; depthcharge.js draws Mk 6 drums, Hedgehog and RBU bombs (nose
  down, 'YXZ' order).

## Blasts under the sea (24 Dec 2026, owner's asking: film and real reference, "amazing")

- `render/uwblast.js` (`UnderwaterBlasts`): `blastShape(B, t)` (plain JS, metres) is the whole
  story over time, off `bubbleOf`/`bubbleAt` (Rmax and period from charge and depth); a test holds
  that no part of it jumps. Deep: a flash, a pale silver gas bubble that swells, is driven in, swells a
  second time creased and trailing foam, and is torn to foam at its second collapse (off the photographs
  in arXiv 2306.14720: frosted, brightest on top, never dark glass), a cloud that rolls into a ring as it climbs, then boils out under
  the surface. Shallow (`vents`): foam comes off it as it swells, then hangs under the surface.
- The gas is a real mirror and lens in the water's own light (`seaRound`: `seaGlow`, the round
  window overhead, the sun): past 48.6 deg its skin throws all the light back. `gas` is opaque;
  `going` is the same one fading under its foam. Never punch holes in it: that read as confetti.
- The foam is ray-marched into a picture of a fixed size (`GRADES`), smaller when frames run slow
  (`pace`), and laid in sheets by its depth so hulls stand in it. At most `CLOUDS` at once.
- `prepare(renderer, camera, water)` runs inside the water's `begin()`/`end()`; out of the water
  nothing is drawn. Compiled the first time the eye goes under.
- `build/seashot.html`, then `__uw({ kg, at: [x,y,z], t, eye, look })` photographs one.

## Rockets and Hedgehog as fired (24 Dec 2026, owner's asking: real mechanics, small trails, the new fires' look)

- `shared/rockets.js`: `MOTORS` (burn, and speed off the launcher as a share of
  burnt-out). A rocket flies the arc its fire control laid, and its motor only says
  how fast it goes along it (`arcTime`; `sh.motor` in `stepShells`), so aim is
  untouched. Whatever leads a target or sets a fuse uses `flightTime`/`motorLag`.
  M-13 and RP-3 are published figures; the UP's and the 12 cm's are worked out.
- UP: ten tubes, `pause` 1 s, ten more (`rippleAt`); mines sink 5.5 m/s. Hedgehog
  (`pairs`): twelve pairs 0.1 s apart, the first thrown highest, so all land together;
  no motor, so no jet and no trail. Reloads are the game's, not real.
- `render/rocketfire.js` (`RocketFire`): every rocket's jet and smoke, lit by the
  fires' own law (`FIRE_LIGHT`). One unbroken cord no wider at first than the rocket.
  Sizes are `jet`/`smoke` in `ROCKET_KINDS`, in real metres: don't make them wide
  again. `effects.rocketBlast` (backblast) and `spigot` are cards of the film.
- Wire, rockets and Hedgehog bombs: `ra` age, `b`/`up` the way each points. Without
  `b`/`up` one with no later snapshot lay across its own smoke.
- `build/rocketshot.html?kind=up|aa12|m13|rp3|rbu|hh&n=&t=&dist=&ahead=&az=&up=&night=1`.

## Aircraft trails and fire (`render/airfx.js`)

- Contrails, wingtip vapour and fuel leaks are drawn as soft cloud puffs
  (instanced billboards, `puffTexture` atlas, `PUFF_VERT/FRAG`) strung along
  each trail's points at fixed distances (`gap`), so they hold still frame to
  frame; as a trail spreads they grow, wander apart (`drift`), break into
  thick and thin stretches (`patch`) and every other one is dropped (stride,
  also by distance from the camera). A flat ribbon read as a ruled line and
  was dropped. `KIND` sets each one's life, widths, density. Fuel comes out
  of the hole (`leakFx`, `lp` on the wire), dense from the hole.
- `Trail.push` lays a new point when she is `step` from the point before or
  `step/60` s after the newest was laid (`b`); the newest rides with her in
  between. Measuring from the moving point once left a trail of two points:
  one straight line from where it started.
- A burning machine's flame is drawn on her (`PlaneFires`: gouts of the fire's film and
  `LICKS` small torn ones over the hole, pouring back along her flight path; crossed blades read as a fan, and
  long cards as a stretched streak, 28 Dec 2026: no card much over 2:1. How far it has burnt is added up frame by
  frame, `fire.ran`, never clock times pace; its key must be the same every frame, or it jumps about) at the place the fire caught:
  `a.fireAt` (shared/airframe.js `whereHit`, the tank or engine hole), sent as
  `fl` (5 numbers a machine: station, 1 engine / 0 tank, x, y, z hundredths).
  Smoke (`smokeRun`) starts at the flame's tip. Flights in `smokeFlight`,
  heavies in `heavyAir`, burning wrecks in `stepWrecks`.
- `contrails.update` and `planeFires.end` run after the heavies and wrecks
  are placed, so nothing is laid a frame behind its aeroplane.

## Checking an aeroplane for holes

- `if (!gl_FrontFacing) diffuseColor.rgb = vec3(1,0,0)` for a moment in sculptKit's
  `texturedMaterial`, then `build/planeshot.html`.

## D4Y Suisei made in Blender (23 Dec 2026, owner's asking)

- She is a model made for the game, built like the Val: `build/suisei/`
  (`shape.py` her lines, `build.py` her pieces, `paint.py` her 2048 skin,
  `model.py` bake and export, `look.py` a grey look with wrong-way faces in
  magenta; README there says what is measured and what is worked out).
  `python build/suisei/model.py <dir> [--glb assets/models/D4Y-Suisei-blender.glb]`
  (needs `pip install bpy pillow`, 40 s), then `node build/suisei-pack.mjs <dir>`
  writes `suiseiModel.data.js`. The old sculpt and its script are gone.
- `x1:` pieces packed with `fine` (flag 2) keep their picture coordinates to
  1/16384, for a skin that fills one atlas.
- Her legs swing about `dir`, not a plain axis; `wellL`/`wellR` are her wheel
  wells, drawn while the legs are out (`well: true` parts). Her brakes are parts
  hung on her inner panels (`brakeL/R`), welded in on a deck (`deckInL/R`).
- The caps where her pieces part are dark: primer showed as specks along the
  joints. Her supercharger intake (port only) is left out of the shading bake,
  as both sides share one picture.

## The aircraft kit made in Blender (23 Dec 2026, owner's asking)

- Wildcat (now the F4F-4, six guns), Avenger, B5N, Tenzan, A5M, B4Y, Seafire,
  Firefly, D.373, LN.401, PL.7, Re.2001/2001G and the Hornet's B-25 are models
  made for the game: `build/airkit/` (README there: how to run it, what is
  measured, what is worked out), packed by `build/airkit-pack.mjs` into
  `render/<kind>Kit.data.js`, drawn by `render/kitPlane.js`. The Meshy models and
  sculpts they replaced are gone; so are their
  source glbs and build entries (23 Dec 2026).
- **Every one has air brakes** (`brake*` parts on her wing, `brake` in
  shared/aero.js), the owner's asking; on most they are flaps or invented.
- Folded, each fits her ships' lifts and stands under their flight decks (a
  test). To change a fold: `meta.fold` in her script, then bake again.
- A leg's `braces` are parts of their own (`gearSL/R`, `gearUL/R`, `stay: true`),
  each folding about its head in the wing: fixed to the leg, they came up
  through the top of the wing as it folded. A test runs every type's gear up.
- **Eight more** (27 Dec 2026, owner's asking: "model the remaining aircraft that aren't modeled by you"):
  Zero (A6M2), Hellcat, Corsair, Dauntless, Devastator, Val, Bf 109T and Ju 87 (one airframe; `SAME` in kitPlane.js
  makes the C with her bombs and the D with her torpedo). Off published sizes, three-views and photographs; the models they
  replaced are gone with their credits (`docs/OLD-MODELS.md`). `p.trapeze` is a dive bomber's yoke: it swings her
  bomb clear of the airscrew (`open` on a store). The Zero's and the Val's tips fold in kitPlane.js (`TIPS`).
- **The nine catapult seaplanes** (23 Dec 2026, owner's asking: Ar 196, OS2U,
  MB.411, Loire 130, Walrus, KOR-1, Ro.43, C.XI-W, E13A) are of the kit too; their
  sculpts and Meshy models are gone. Only the Jake has a bomb bay (as in life:
  two inside, two under her wings); the rest drop off racks. No air brakes.
  `kitModel(kind, { still: true })` is one on a catapult: one mesh and her
  airscrew. `p.meet` in a kit script runs every strut and wire on until it is in
  what it meets.
- A kit aeroplane's material is `ownPaint`: `lighten` (ships.js) leaves it alone, or
  a dark ship's scouts came out white.
- **A scout must stand clear of her ship and of the other scout.** The Jake is her
  full 11.3 m now, so `a` and `rest` were moved in seaplaneFits.js (and
  `deep` and each ship's `run` measured again). The Warspite has one Walrus
  (`one`): her boat cranes lie where a second would be. The two Satsumas (donotredo)
  keep their fits, so their port Jake grazes her ship (it did before, a little less).
- **The eleven modern types** (23 Dec 2026, owner's asking: F/A-18E, F-35C, E-2D, Rafale M,
  Su-33, MiG-29K, Su-25, MH-60R, NH90, Ka-27, Ka-52K) are of the kit too, off `jets.py`
  (shells, intakes, nozzles, canted fins, rotors, hatches cut in the skin). The Sketchfab
  models they replaced, `navalAirModel.js` and their data are gone, and so are those makers'
  credits (23 Dec 2026, owner's asking: no credit for a work that has been replaced). Real sizes; brakes only where the real one has them.
  - A `prop` part has an `axis` and a `rate`: rotors, tail rotors, the E-2D's dome.
    `userData.turn(a)` winds them all. Only a part named `prop*` smears into a disc.
  - Helicopters have no wing pieces (`kitSegs`). The NH90 and Ka-52 put their legs up.
  - Far off (under 4.5 pixels a metre, `FAR_PX` in planes.js), whole and shut up, she is drawn
    coarse (`kitAfar`): `Flights.begin(camera, height)` must be told who is looking.
  - Super carriers fold them below and spread them on the way to the catapult (`poseActor`);
    what hangs under a panel folds with it (`panelAt`, `dressStores`).
  - **Move a pylon and its row in `shared/airstores.js` moves**: the heights there are the
    pylons' undersides. `build/storeshot.html` shows every load.
- `kitLoadFor(kind, role, load)` says which load is drawn; a store hung on a
  wing folds with it.

## The heavies made in Blender (27 Dec 2026, owner's asking)

- Lancaster, B-17G, B-29, He 111, Ju 88, B-52H, P-51D, both Me 262s, A-10 and AC-130 are of the aircraft
  kit: `build/airkit/kinds/`, with `heavy.py` (shells, windows, turrets) and `cabin.py` (insides). Off
  published sizes, three-views and photographs; the models they replaced, their scripts and credits are gone
  (`docs/OLD-MODELS.md`).
- The six that can be walked have an inside of their own, packed apart:
  `make.py <kind> <dir> --inside`, `airkit-pack.mjs <kind>Inside <dir>`. Crew, seats and floors are in
  its meta. `things`, `half` and `ceil` there are what a man walks round, between and under: a test walks each from end to end
  (27 Dec 2026: a turret man or a pilot's seat had shut the Lancaster's, the B-17's and the B-29's gangways). **After moving a man or a turret** run the checks "every airman aboard every bomber..." and
  "every bomber has an inside...": he must be inside her skin with his turret trained both ways.
- `render/kitHeavy.js` is where they all come from: outsides fetched before a battle (`loadHeavies`), an inside
  when it is wanted, one far off drawn coarse (`heavyAfar`). Planekit's lofts stand in until she is in.
- `OWN` in a script is the strip each side has a picture of its own for (letters read right both ways). Its
  shading is copied from the port side, so what is on one side only (the AC-130's guns) must be wiped off the other's.
- `OVER_HER` (game.js) is how high the lookout's view stands over each, clear of wings and airscrews.

## Heavy bombers: bays, sticks, insides (Dec 2026)

- Bay doors open on every machine of a formation and the bombs fall out of
  them: `dropBomb` (sim.js) lets each body of the stick go from the next
  living machine in turn, from her bay (`bayAt: [up, forward]` per kind in
  shared/bombers.js, model frame), a tick ahead so it leaves the bay, aimed
  back off her station onto the leader's aim point (hits as before). The AI
  opens its doors ~3 s before the run (`doorsUntil`); a hand-flown release
  with the doors shut waits 1 s for them (`dropStick`).
- Each machine carries `a.carry` (her share of the sortie's bodies) and
  counts `a.dropped` (reset on rearming); the wire's `bk` is what is left per
  station in hundredths. `modelBomber` (planekit.js) sets `liftTrims` and
  `rackKind: 'stick'`, so Heavies lifts doors and crutches per machine; a
  station shows `sticks - ceil(sticks * (1 - left))` bombs. `heavyTrim`
  (game.js) covers every kind with `bayAt`; `cabinBay` animates the walked
  machine. Bombs of the heavy the player flies are drawn shifted onto his
  drawn plane (`flownShift`), fading over the first 150 m of fall.
- A dead leader: `bombersNow` entries are the first living station
  (`leadStation(mask)`, `fx/fy/fz` keep the formation's point), so the watch
  camera, gun tracer and shell-camera wait follow a living machine.
  `takeHeavy` starts the pilot there and `leadFromLiving` (sim.js, called in
  `flyBomber`) hands that machine slot 0, moving the formation onto her.
- Insides are models of their own (`Inside` in each kind's script), fetched when a man goes aboard
  or her cutaway is asked for (`loadInside`). `walkStep` (bomberInterior.js) walks him;
  `build/heavyshot.html?kind=` (static server on :8765) photographs one.

## Aircraft damage, pieces, armour and crashes (Dec 2026)

- Every aeroplane (flights and heavies) has pieces she can lose
  (`SECTIONS`, `CUT_BITS` in shared/airframe.js, shared with the client's
  `CUT`): inner and outer wing panels each side, each tailplane, the tail
  (fin) and her aft fuselage. A round lands on a part (`partAt`, aimed by
  `aimOn` from where it struck) and on that part's section (`sectionAt`);
  each section has its own hp. Losing one (`loseSection`) takes what hangs
  off it too; an inner wing, the tail or the aft fuselage brings her down
  (`SECTION_FATAL`), tailplanes and outer panels cost turn, speed and aim
  (`airframeState`).
- Fire can start anywhere a round lands (`igniteAt`, up to 4 spots, each
  `{k, x, y, z, s, sec}`); each spot grows, eats its own section, may blow
  out, and a deep one in her tanks or body can blow her up ('blown'). Every
  spot goes out on the wire (`fl`) and is drawn where it is.
- Killing her crew box kills her pilots: she glides off in a slow wandering
  descent ('pilot'). Crash kinds (`shared/crash.js`): pilot, wing (spin),
  tail/broke (steep dive), fire, limp, shot, blown (bursts in the air).
  `startFall`/`stepFall` are shared, so the server's faller and the client's
  wreck fly the same way down. Events planeDown/bomberDown carry `ct` (cut),
  `ck` (kind), `cw`, `hw`, `fp` (fire spots), `burst`. Heavy wrecks fall for
  up to 240 s; a burst throws her pieces (`heavyPieces`).
- Armour: each heavy's `plates: { part: [mm, share covered] }`, `seal`
  (self-sealing tanks) and `armourNote` in shared/bombers.js. A round's
  penetration is `roundPen(cal)` (12 mm when nothing says); stopped by a
  plate it only chips (`armourStops`), `airHit` carries `ar: 1` (sparks).
  `armoured` still multiplies what `hurtBomber` takes.
- Wire: `cu` per station cut masks for flights and heavies, `dm[9]` the
  player's own machine's mask (`dm` is 10 long). `throwOff` (game.js) throws
  a piece off when a station's mask grows.
- Client: heavies are drawn as one InstancedMesh per piece (heavies.js,
  `heavySegOf` then `refineSegs`); `segment` (planes.js) first halves long
  triangles (`splitLong`, wings drawn in root-to-tip strips came off as a
  comb), assigns pieces by connected mesh (`pieceAssign`: a small separate
  bit goes whole, then with whatever mesh it touches, `anchorBits`), so
  nothing is left floating where a piece came off.

## Rounds into aircraft: hitboxes and lag (21 Dec 2026)

- Rounds leave down the pilot's sight line (no 1.2 m drop under it).
  One Hellcat dead astern at 250 m, every round on: B-17 ~5 s on her
  fuselage, ~9 s on a wing (was ~5 / ~6 s).
- `shared/airhit.js`: every machine (flights and heavies) is her own shape,
  fuselage, wing (span and mean chord off AERO/HEAVY_AERO/BOMBERS), tailplane
  and fin, padded 0.3 m (0.45 heavies), laid on her heading, pitch (+`ps`)
  and bank (+bank drops her +x wing, as planes.js/heavies.js draw her).
  `stepBullets` walks each round's tick through every machine as she moves
  (`roundIntoMachine`), takes the first one struck, and passes the entry point
  (`levelAt`, heading-only, what `aimOn`/`intoBay` read) as `at`. Before,
  each was a 7 m / 15 m ball: a B-29's or B-52's outer wing was air.
- Lag: the client draws others `interpDelay` behind the battle, so a player's
  rounds went behind what he aimed at. `fly`/`flyb` carry `vt` (the client's
  `renderST`); `noteLag` keeps `q.lag` (battle clock less `vt`, up to
  `MAX_LAG` 0.9 s) and `flownFrom` gives his bullets `lag` and fires them from
  where she is now (her last word carried on along her way: nothing moves a
  flown aeroplane between messages). Targets are tested rewound by `lag`.

## Exact hit shapes for ships (22 Dec 2026, owner's asking)

- Anything that strikes a ship must be seen to touch her: shells, bullets,
  bombs, rockets, missiles, torpedoes and contact depth bombs all ask
  `strikeShip` / `strikeAny` (sim.js; `fishMeets` for torpedoes), which run
  the tick's line through her hit shape (`shared/hitbox.js`). The old test was
  a box 2 m wider than her and as high as her masts all along her length.
- **After any change to a ship's model, or for a new ship, run
  `node build/prepare-hitboxes.mjs <id>`** (no id: all 160, about a minute).
  It builds her as the renderer does and cuts her into columns 0.15-0.4 m
  square of solid heights, inside filled, into
  `client/js/render/hitboxes.data.js` (27 MB, ~8 MB packed). Turrets,
  secondaries, tubes and light guns are cut apart (body, barrels) and turn
  with the mounting. Tests check every ship has one and six agree with their
  models. Measured over 16 ships: no ray through steel is missed, and every
  strike is within ~0.5 m of drawn steel.
- `hullLie` is the pose she is drawn in (syncEntities: 1 m down, heave, roll,
  list, trim, squat). In calm seas her motion is kept in `ship.riding`, apart
  from `ship.seaway` (storms only), which flooding reads.
- The data is handed over by `setHitboxes`: server/index.js, localnet.js
  (`haveShapes`, through render/hitboxes.js so the split build carries it; fetched before the first battle, messages held till then)
  and test/run.js. Without it, or with no shape for a class, her plain outline
  (`hullShape`) is used; Monster One keeps her box. Modded ships' shapes are
  put together from their donors' (`compose`, mirrors composite.js).
- Hit events carry `lx, ly, lz`, the point in her model's frame; game.js
  `strikeEvent` / `pointOn` put the burst there on the ship as drawn, and the
  drawn shell is flown to it.
- Nothing hurts a ship by missing her: shells' and bombs' near misses no
  longer spring plating (`seaNearMiss`, `mortarMiss` are gone). Still by
  distance, on purpose: depth charges, nuclear weapons, waves rocking her.
- Aeroplanes flown or falling into her (`planeStrikes`) go by the same shape:
  nose along their way, wings across it.
- A dive bomber's hit or miss is still a roll at release, but its damage
  waits for the bomb to land (`stepBombsDown`).
- Missiles sent from the ground at ships burst on contact (it was a 14 m
  fuse). Hit rates fell by a third to a half or more in ship duels.

## Heavies press on, fall long, and can blow up (18 Dec 2026)

- Tougher: `HEAVY_TOUGH` 3.2 (fires eat slower, sections heavier) and
  `HEAVY_SOAK` 0.52 of every hit reaches her airframe (`hurtBomber`); raised
  from 2.8 / 0.65 on 21 Dec 2026 (owner's asking).
- A heavy no longer falls out of the formation when `crippled`: shot about,
  she stays with it and flies on for the target (`heavyDamage`); only her
  engines all stopped (`parts.engine.hp <= 0`) bring her down, as `limp`.
  The last machine no longer turns for home.
- Her fall (`heavyFall` in crash.js, `startFall(..., heavy = true)`): every
  kind is a long slant that steepens (a glide: `gl`, `tr`, `sk`, `sr`, and
  `cap`, the steepest sink, sent as the 5th `cw` number), except a wing's
  flat spin (`sd` of +-2; client: `ck === 'wing'` and `|sd| > 1.5`) and a
  broken back's slow tumble. Pilot, limp (a ditching glide), fire, shot,
  wing (spiral round the failing wing, or flat spin), tail/broke (the nose
  goes down over seconds). game.js draws any `w.gl` as a glide.
- Bomb bay: a round in low in her fuselage within `BAY_REACH` of `bayAt`'s
  forward (`intoBay`; flak with no way in, 8%), while she has bombs aboard
  (`bombsAboard`: `loads`, `carry - dropped`), adds to `a.bayHits` by what
  arrived; from 2 the dice are thrown, at `BAY_SURE` (5) she goes: `how`
  'blown' (burst, event `bayBlown`), and `heavyBlast` shakes her neighbours.

## Memory (iPad crashes, 18 Dec 2026)

- iPad Safari closes a page that holds too much. A battle with heavies held
  ~1.27 GB of script heap in Chrome; now ~0.83 GB:
  - `heldToPlating` (interior.js) kept every ship's raw plating triangles
    (~30 MB a ship) in her lines for good, and `INSIDES` kept them past
    her; `release()` (called at the end of `buildInterior`) lets them go,
    and `houseRay` falls back to the grid (`houseSpan`).
  - The title's battle is let go when a battle starts (`dropTitle` in
    `joinBattle`, main.js) and built again on the next screen that is not
    the battle (`raiseTitle` in `show`).
- Second pass (22 Dec 2026, the owner's "can't play 10 minutes"): what grew
  while a battle ran and what stayed after it.
  - The recording for replays (`client/js/recording.js`) is gzipped in the
    simulation's worker in 2 MB pieces and capped at 40 MB packed; it was held
    as plain strings, ~22 MB a minute with twelve ships. `ReplayNet` opens a
    piece at a time.
  - `heldWhileBuilding` (sculpt.js): decoded hulls are let go 8 s after they
    were last asked for. New hull modules must use it, not a cache of their own.
  - lod.js: coarse copies carry byte normals, and a mesh whose geometry is
    replaced (she was hit) gets new copies; before she was drawn in full for
    good. `Plating.grow` drops the old buffer's corner numbers.
  - A ship is not cut finer without end (`FINE_FREE`, `COARSEST` in
    plating.js): past 150,000 triangles added, new damage is cut coarser, up to
    twice the side. The Nagato had gone from 400k to 953k in one battle, about
    1 MB a hit (`Plating.coarse`, which crumple.js works by). `stamps` is
    one array for all ships, and `Walls` starts small and doubles. `worn=1` in
    `build/damageshot.html` shows her damage at its coarsest.
  - `BattleScene.letGo` empties a finished scene: the page's buttons
    (`onclick`s in hud.js) hold the last `Battle`, and through it kept every
    ship's plating until the next battle. An `img.onload` clears itself, as a
    cached texture's handler kept the first ship it was drawn on.
- To measure: Playwright with `--enable-precise-memory-info`, a load out put
  in `steel-currents:loadouts` (localStorage), Custom Battle, Load Outs, Load,
  `#lay-go`; `HeapProfiler.takeHeapSnapshot` and group `JSArrayBufferData`
  by retainer.
- The watch banner ("Watching ... / View / Back to my bridge") folds to a
  tab (`#watch-tuck`, `.watch-banner.tucked`, kept in
  `steel-currents:watch-tucked`).

## Memory on the graphics card (28 Dec 2026, owner's asking: no crash on an iPad, nothing given up to the eye)

- `?perf=1` or Options > "Performance figures": frame times, calls, triangles and what the card really holds (`telemetry.js`;
  `__perf.now()`, `.log` a line a second, `.lose()` and `.restore()` take the picture away and give it back).
- `render/cardwatch.js` (`watchCard(gl)`, called for every renderer) counts every byte sent to the card, and packs normals on their way there
  into 4 bytes for 12. The game's own arrays are untouched. A normal handed over any other way than `setAttribute('normal', ...)` is not packed.
- `render/lod.js` `rest()`: a buffer drawn only as its coarse copies for 15 s, or not drawn at all for 30, comes off the card (the game keeps it)
  and goes up again at 6 MB a frame, a copy standing in. It is most of the saving: seven ships' hulls 369 MB to 85.
- The films of fire, smoke and water go to the card packed (ASTC 5x5) where it can take them (iPads, most phones), at their full size: `render/sheets.js`
  (`openSheet`), `render/*FilmAstc.data.js`. **After baking a film again run `python build/prepare-film-astc.py <film>`** (a test asks); its head says what it
  needs. A card that cannot take them, or a build without the files, opens the JPEGs as before. Sheets are shared by every scene (`userData.shared`): never dispose them.
- While the picture is lost the battle waits: `net.hold` (an order to the battle's thread, as the page's own messages kept it going) and `audio.hush`.
- The governor goes by the 90th percentile of 2 s of frames, down 8% a step, up 6% after 6 s. `fpsCap` (Options > Frame rate) is 0, 60 or 30.
- `TitleScene.dispose` lets go of its ships before taking them out of the scene: before, each battle left 50 MB on the card.
- Measured in a software renderer, so bytes are true and frame rates are not: only a real iPad can say those.

## Torpedoes, bombs that always burst, and hulls that snap (23 Dec 2026, owner's asking)

- **Torpedoes**: every one (tubes, aircraft, homing, Kaiten) must run
  `TORP_ARM_TIME` (1 s, `tp.run`, in the water) before it goes off. One that
  strikes sooner does nothing and sinks (event `torpDud`). One that meets the
  plating within `TORP_GLANCE` (20 deg of running along it, after the German
  contact pistol) glances off and runs on (`strikeAngle`, `glanceOff`, event
  `torpGlance`). The old 5 s rule was for ships' tubes only; it is gone.
- **Bombs are never duds**: no timer, no arming depth on depth charges, and one
  that a deck, a gunhouse or a wreck stops bursts there and is seen to. A dive
  bomber's bomb is already drawn bursting, so its `bombPen` carries `dr: 1`.
- **No length of hull stands past `BREAK_TRIM` (35 deg) in one piece**:
  `snapIfSteep` (sim.js, `break` event with `why: 'trim'`) for the ship, and
  `Rupture.snapPart` (rupture.js) for each piece of one already blown apart. The
  end in the air falls back, the other goes down, neither past 35 deg.
- `render/rupture.js`: each mounting goes with the one piece it stands on
  (`mountsOn`); copied to every piece, guns hung in the sea by themselves.
  `ShipView.breakHer` makes a `Rupture` too (`halves` and `stepHalves` are gone).
  Over her weather deck (`uCutDeck`) a tear goes straight up, else her tower was
  left hanging off the wrong piece.
- **Fires go up and aft**: `flames.at(..., way)` takes the ship's way, `airOver`
  never leans one toward her bow, `LEAN` is the most it leans. `view.onHer(v)`
  puts a fire on the piece it is on, and answers false once that is under water.
- `build/wreckshot.html?ship=&case=mag|snap|founder|both&at=&trim=&fires=1&water=`
  (static server on :8765), then `__to(t, { az, el, dist })`.

## Smooth frames, no crashes (23 Dec 2026, owner's asking: no detail given up)

- Nothing a hit, a fire or a sinking asks for may be done in one frame if it
  can take more than a few ms. The long jobs are generators, worked a slice a
  frame, and leave exactly what doing it at once leaves (tests hold both):
  `Plating.putting`/`layOut`, `Crumple.work`, `findSeats` (fireseats.js),
  `ShipFall`, `pumpReplays` (nearest ship first). `BattleScene.pace()` says
  what a frame can spare (`spare`).
- `render/plategrid.js` (`PlateGrid`): a part's plates filed in a grid so
  `along`, `firstPlate` and the deck lookups ask only the plates near a line.
  Filed a stretch at a time, refiled only where she was hit (`changed`), 4
  million triangles kept over all ships (`MOST`), the oldest let go.
- Coarse copies (lod.js) are made on a thread of their own (`lodwork.js`,
  turned to text and started from a Blob: it must use nothing from outside its
  own functions). Their arrays are dropped once on the card (`onCard`), a copy
  not drawn for 12 s is let go and made again when wanted, and `forgetLods()`
  is called when the card loses everything.
- `render/sent.js` (`sendUsed(attr, n)`): use it, not `needsUpdate = true`, for
  any pool of instances: only the first n go up to the card.
- Never call `updateMatrixWorld()` on a ship's group in a frame: it goes
  through all she is made of. `updateWorldMatrix(true, false)` is one node.
- What goes wrong costs itself only: a server order (`handle`), one bot captain
  (`Room.fault`), one tick (a room closes after 30 bad ones in a row), one
  event on the page (`onEvents` -> `drawEvents`), one frame. The server drops a
  socket with 24 MB waiting and outlives uncaught errors. A room is never more
  than half a second behind (`accum`): a slow device runs slow, not worse and
  worse.
- One thing that can't be drawn is left out (`Battle.fault`): each ship, battery,
  shell, aeroplane, wreck and heavy in `syncEntities` has its own `try`. A type
  with two loads whose parts did not all say so (B5N, Tenzan, B4Y, PL.7) had
  stopped every frame while one climbed out off a deck.
- A ship lost sight of is kept, hidden (`BattleScene.park`, `bringOut`), not
  built again when she is sighted; what hit her meanwhile is put on her then.
  One gone right under with no bottom to rest on is let go of (`lostUnder`,
  `letGoOf`), her oil still coming up (`seep`). **Whatever outlives a ship must
  not know her**: her warmed shaders (`cutWarm`, by owner, `dropWarm`), the
  plating grids (`forgetGrids`) and the class's insides (a carrier's know the
  first one's deck; `ShipView.empty`) each kept every sunk ship whole. 17 of 24
  sunk: heap 1,649 -> 1,300 MB, buffers on the card 478 -> 306 MB. To find what
  holds one: a `WeakRef` to her view, then her retainers in a heap snapshot.
- A barrage (four ships hit a second, magazines and all): 12 -> 31 frames a
  second, frames over 60 ms 228 -> 2. While all 24 stay afloat and are torn up,
  the heap still creeps (~1.3 GB to ~2.0 in half an hour): it is torn plate.
- Measured, 24 ships and heavies, same machine turn about: frames over 60 ms in
  20 s 36 -> 2, 99th percentile 89 -> 47 ms, buffers sent 2.7 -> 1.4 MB a
  frame; heap after 150 s of battle 2,039 -> 1,651 MB (unbuilt page, which
  holds ~300 MB of source more than the published one).

## Hull damage: crumpled steel and gravity (22 Dec 2026, owner's asking)

- A hit **crumples** her and takes nothing away (owner's asking, with photos of
  a battleship's stove-in side and two destroyers' crushed bows): a torpedo
  drives the section in and the hole is where the plate parted and folded back.
  Two hard rules of the owner's: **no new parts are added to the hull and none
  is left floating**. A test measures both on every kind of hit ("a hit
  crumples her own plating"): area within a few percent, no triangle deleted,
  no scrap joined to her before and not after.
- `render/sheetmetal.js` (no three.js): a sheet of steel as a cloth of springs
  that stretches, gives for good, rucks up and rips (`strike`; `tear` never
  closes a loop, so nothing can be cut right out of it).
- `render/platefit.js`: `lay` puts such a sheet on her plate where she was
  struck and works the blow out on it; `press` cuts her own triangles finer
  there, carries each corner by what the sheet did, splits them along the
  sheet's rips and ties back any scrap that would hang loose (`fasten`;
  a frame inside her that only touches her side is held together too). The
  result goes to her buffers by `Plating.put`; her insides (`Plating.inner`)
  give way too.
- `render/crumple.js` (`Crumple`, `view.crumple`): `blow` (shell, bomb,
  torpedo) and `crush` (bow or stern driven back in a collision: opened on both
  sides, then one continuous concertina field, `turn` for its normals). Both
  answer 0 when there was nothing to bend; `holeAt` then only marks her (`miss`).
- In a battle a blow is worked out over the next frames (`Crumple.later`, `job`,
  `work`, driven by `pumpReplays`, one blow at a time on a ship): a torpedo's is
  about a second's work. `laying`, `pressing`, `striking` are generators, and
  nothing of hers is touched till `Plating.put`. Tests and tools run it at once.
  ShipFall waits while one is in hand.
- Memory: `Adding.weld` makes corners that are alike one, and `Plating.seats`
  puts new corners where an earlier hit's, no longer used, were. Without the two
  a wrecked Fletcher held 200 MB of hull (54 with them). `Bent.touches` turns
  away what a blow can't move, nine in ten of what is near.
- A hole in `view.holes` no longer cuts her in the shader (`open`/`show`,
  weight 0 in shellholes.js): it is the list of where she is open, for
  darkness inside, fires and replays. The deleting ways (`Plating.punch`,
  `tear`) are left only for Monster One's bites, which carry the piece off, and
  for a GPU with no marks.
- `render/shipfall.js` (`ShipFall`, `view.fall`): what stands on nothing falls.
  Her upperworks (plating above `deckY - 0.8`) are laid out in 0.6 m cells
  (`CELL`) from her plating as built (`before()` snapshots it at the first
  hit); support floods up from the deck through full cells, reaching at most
  `REACH` cells sideways from a column that stands (models are box soup, so
  corner-sharing can't be used). Cells in a shader hole are empty; wire-thin
  triangles (`WIRE`) hold nothing up but go with what they are tied to.
  Cells held when she was whole that no longer are fall as rigid bodies of
  her own triangles (`Body`: mass and inertia off the plate, contacts against
  `surfaceUnder`, one-way so nothing climbs out of her structure, bounce,
  friction, sleep, a dent and kink on landing, over the side and down). Cards
  and merged fittings ride the cell under them (`riding`), cut edges left
  hanging off nothing go (`orphans`, `Walls.hideWhere`); `extend` files
  triangles `Plating.put` added into the cells laid out before.
  Secondary and AA mountings whose deck went fall too (`dropObject`). The look
  runs a little each frame (`BUDGET` 2.5 ms, `due()`), `SETTLE` s after hits.
- `build/damageshot.html?ship=&case=tower|slab|shells|bomb|torp|bow|side|all&t=`
  (static server on :8765; `az`, `el`, `dist`, `tx`, `tz`, `ty`, `sea`, `cuty`,
  `band`, `bz`, `sz` and `which=123` for `side`, `probe=1` for timings)
  shoots a hit ship after `t` seconds.

## Atomic bursts (23 Dec 2026, owner's asking: film-real, land and sea, no lag)

- `render/nukevolume.js` (`NukeVolumes`): the cloud is one ray-marched volume,
  never puffs, billboards or mist cards. `shapeOf(t, land)` (plain JS, metres of
  a B-29's bomb, scaled by `k`) is the whole story over time: on land a fireball
  that rolls up into a mushroom with its condensation cap, stem and dust skirt;
  at sea Crossroads Baker (condensation dome, hollow white column, cauliflower
  head, base surge rolling out over the ships). A test holds that no part of it
  ever jumps. `MUSHROOM_LIFE` is how long it stands.
- Kept cheap, and keep it so: marched off to one side at the preset's own fixed
  size (`GRADES`, `gradeFor(particles)`; screen size costs nothing), only in
  the burst's rectangle, half the pixels a frame, the rest carried over from the
  last (`resolve`). One layer laid in from afar, two or three when the eye is
  near or in it (ships stand in the mist by `gl_FragDepth`). `pace()` cuts the
  size, to 0.55 at least, when frames run slow, which looks softer. The noise is
  baked on the card, and again after a lost context.
- `render/nuke.js` (`Nukes`) keeps the shock front, the lent lights and the
  jolt. `prepare(renderer, camera, { wind, off })` must run each frame before
  the scene is drawn. `fireOn` lays the fire's light on the sea (`uNukeAt`,
  `uNukeTint` in ocean.js).
- `build/nukeshot.html?time=&wx=&sea=&q=&ships=&map=islands` (static server on
  :8765), then `__nuke({ t, land, k, dist, h })` photographs one and
  `__cost(n)` times it. In a headless browser `pace()` is at its floor soon.

## Fires and flying wreckage (22 Dec 2026, owner's asking: realistic, never cartoonish)

- Fires are film too: kind 3 in `build/explosion-sim.c` is a pool of oil
  burning (N=160 wanted: at 64 the flames come out blocky; about an hour on 3
  cores), folded into a 5 s loop. `ONLY=fire RAW=<dir> node
  build/prepare-explosions.mjs` packs `<dir>/F3` into
  `render/fireFilm.data.js`, loaded with the explosions' film (`loadFilm`).
- `render/flames.js` (`Flames`): up to three cards of the film a fire, each at
  its own place in the loop, run as the root of its size and leant by the
  wind; smoke puffs off its head (the `fuel` film's soot), laid by how far the
  last has climbed so no gap shows, lit by the sun and from beneath by the
  fire, more by night (`dark`); embers; two of the effects' lights shared by
  all that burns (`holdLight`). `at(key, x, y, z, heat, span)` every frame.
- `fireseats.js`: fires stand on her decks, and first come out of the holes
  torn in her over the burning compartment (`holeSeats`).
- `render/debris.js` (`Debris`, one pool, `effects.pieces`): seven shapes of torn
  plate, beam, pipe and rail, each flown as steel: drag square to its face over
  its thickness, so thin plate is stopped and flutters and a beam goes on.
  Mostly small, mostly cold; a few trail smoke. Splash by size, or skid and
  lie on a deck or the ground, then cleared. `burst(x, y, z, power, up, burn)`.
- `render/shards.js` (`Shards`): the splinters, small bent sheets lit by the
  sun, all in the vertex shader. No flat sprites for either.
- `build/blastshot.html?what=fire&fires=x,y,z,span,heat;...&wx=&night=1&ship=`
  photographs fires; the other `what`s show the wreckage.

## Missile launches (22 Dec 2026, owner's asking)

- `shared/launch.js` (`LAUNCH`) says how each kind leaves a ship, **as the real one does** (27 Dec 2026, owner's decision; it
  replaced his all-cold one of the 22nd). Hot, motor lit in the tube: everything American, the Aster 15, the Moskit, the Vulkan, and
  the Granit (`wet`: her tube is flooded first, so steam). Cold, thrown out by gas and lit in the air: the S-300F, the Kinzhal, and the
  Mistral (its first motor burns out in the tube: 40 m/s, lit 15 m off). Uragan and Osa light on their arm. A test holds the list.
- Hot: `Missiles.launch` starts a `vent`, burning while the missile climbs its tube: a sheet of flame and white smoke up the uptake
  between a Mk 41's rows of cells, or out of the back of a canister; then it smothers the deck (`wash`). No smoke is laid in the tube.
- Cold is timed off real film (Admiral Golovko, 24 Sep 2024; Stoikiy, 20 Sep 2023, archive.org): out at ~50 m/s, dark brown gas, lit
  ~0.9 s later, already leaning over. Heavy rounds are thrown slower.
- **A launcher is seen to do its work** (27 Dec 2026, owner's asking: "I don't see anything rotating"): the order holds the round (`hold`)
  till the lid is open or the launcher is round on the bearing and tilted up (`trainTime`; `S.laid`), and it leaves by its own cell
  (`TRAINED`, `cellOf` in launch.js: Mk 29, Mk 49, Sadral; `c` on `mslOrder`). A new launcher needs its row; a test measures it off the
  model. Smoke leaves a tube no broader than the tube, or it hides the lid.
- `SmokeTrails`' `lean` draws a puff at its near side, so a deck does not cut it off in a straight line (missiles' smoke only).
- sim.js `launchLine`/`stepAway` fly it; `mslOrder` opens the lid, `mslLaunch`
  is it moving. Wire: `a` waiting for its lid, `u` still in its tube, `ag` age,
  `ar` off an aeroplane.
- `render/hatches.js` (`Hatches`): cuts the model's own lids out of the drawn
  hull while they are open and puts her faces back when shut (no hull data is
  changed). The Slava's rising Osa launcher is built in code: her model has
  only its deck cover.
- `render/missiles.js`: flames, wings unfolding, boosters dropping, smoke
  (`NO_FIRE`; `BROWN` for the launching gas, see trails.js).
- `build/launchshot.html?ship=&kind=&t=` and `build/hatchshot.html` (static
  server on :8765) lay a launch's moments side by side.

## Shells, bombs and missiles made in Blender (24 Dec 2026, owner's asking)

- `build/ordnance/` (README there: how to run it, what is measured, what is worked out)
  makes 75 rounds in five groups, `render/ordnance{Shell,Ww2,Us,Fr,Ru}.data.js`, drawn by
  `render/ordnanceKit.js`. Anti-aircraft shells are as they were (owner's asking); rockets,
  torpedoes and pods are not of it either.
- A round's geometry holds its three cuts one after another (`userData.cuts`); the draw range is
  set as it is drawn (`cutBySight`), so whatever draws one must call that, or weld one cut alone
  (`weld` in planes.js does). `meshOf(geo, mat)` and `paintFor(geo, mat)` do the right thing for a round or
  for anything else.
- A group's pictures are opened when its paint is first asked for, into textures that stay (copies of
  the paint get them too), half size on the light presets.
- Which bomb a type drops is `BOMBS` in `render/bombModel.js`; `fitBomb` lays it where her model's
  stood, so **bombs must be in before an aeroplane is unpacked** (`loadOrdnance(['ww2'])` in her loader).
- Shells are drawn by navy and by piercing or high explosive (`shellRound` in ordnance.js), a batch each,
  their stripe in the ammunition's colour. A new missile needs a model under its wire letter (a test).
- `build/ordshot.html?group=ww2` or `?ids=t,h&same=1&cut=1` (static server on :8765) photographs them.

## Missiles hung on aeroplanes (22 Dec 2026, owner's asking)

- `shared/airstores.js` (`AIR_STORES`): where every missile, bomb, rocket pod
  and torpedo of each modern type's loads hangs, in her model's frame. Both
  ends read it: `render/airStores.js` draws them (`HungStores`, one instanced
  batch a kind of store; `dressStores` for one on a deck or a pad) and
  sim.js lets each go from its own station (`atStation`, `offStation`).
  **A new load or type needs its row**: a test asks for one station a round.
- Wire, to both sides: `ld` her load, `rg` what has gone by kind
  (`rackFired`), `sk` a Ka-27's own missile, `bo` weapons bay open.
- F-35C: her bays' doors are parts on `trim.bay`; a missile inside waits
  `BAY_OPEN` (0.7 s, `p.bayMsl`, `stepBay`) for them. The Ka-27's two torpedoes
  lie in her belly bay; her missiles ride on arms (`ARMS` in airStores.js).
- `build/storeshot.html?type=&loads=&bay=1&fired={"aim9":1}` (static server on
  :8765) lays every load side by side.

## Event log: Sea, Air and Land (24 Dec 2026, owner's asking)

- Three books by **what was hurt**: Sea is ships, Air aircraft, Land coast batteries and
  tanks (not soldiers, barracks or the town). Missiles shot down are in none.
- `shared/battlelog.js` keeps it in the simulation. **Anything new that hurts something calls
  `blame(state, it, what, whose, cal)` first**; `hurtFlight`, `hurtBomber`, `hurtBattery`,
  `gunBurst`, `damageShip` and `logHit` write the blow (`noteBlow`), and what ends one writes
  `noteLoss`. Like blows are added up and sent as events `blow` and `lost` by `stepBattleLog`,
  last thing in `step`. A test holds that they add up to the damage done and to every loss.
- `client/js/eventlog.js` puts them in words. A new weapon needs its word in `WEAPON` (or
  `HIT_KINDS` for ships). A barrage at one aeroplane is one line for 25 s; a full book
  drops small news before losses.
- `build/logshot.html` (static server on :8765), then `__log(events, ships)`, shows it.

## Every hit is seen (21 Dec 2026, owner's asking)

- `ShipView.hitMark` (scene.js) follows the round's path (`lv`) back 40 m;
  if the first thing it meets is a mounting (`mountHit`: turrets,
  secondaries, AA, tubes) nothing is cut in the deck under the gunhouse.
  The mounting itself is not dented or marked (owner's asking, 22 Dec 2026:
  a black blot on Turret I was rejected; its disabled look off the wire is
  what shows). Without a path, a point inside a mounting's box (`mountBox`)
  counts.
- A high-explosive round that beat the plate (`he`) always holes her (light
  ones 0.75 m at least; it was only a dent under 200 mm). A bomb stopped by
  the first plate (`bombPen` with `lv` 0) dishes and scrapes it (`dishAt`).
  `holeAt`, `dishAt` and `Plating.mark` look up to 20 m for her plating.
- Hits go where they can be seen (22 Dec 2026): the battle's point was then on a
  box round her (it is on her steel now, see Exact hit shapes), so holes used to land in the air, inside her, under a
  carrier's flight deck or under the sea (about half of all hits on a big
  ship showed nothing). `plateOnPath` follows a shell's path to the first
  plate it meets (`Plating.along`, `firstPlate`: rails and wires don't
  count; `shows`: not an inside wall), else `sidePlate`; `plateFromAbove`
  puts bombs on the topmost deck; `torpMark` opens her side at her waterline,
  not 2 m under it; a hit on a mounting that hurt her marks the deck beside
  it (`besideMount`), never the mounting; `clearOfHoles` keeps a hole from
  landing inside an old one; `dentPlate` dents what did not get through.
  `torpHit`, `bombPen` and `blast` carry `lx`/`lz` (her own frame): a bomb's
  hole is drawn seconds later and she has steamed on (`struckAt`). Live hits
  go through `BattleScene.logDamage` onto her replay queue, a hit a frame, so a
  salvo does not stop the picture.
  `build/hitseen.html?ship=&n=&seed=&kind=` (static server on :8765) lays
  hits as the battle does and counts those whose picture did not change.
- Her damage is kept by the scene per ship (`damageLogs`, `remember`, 220
  marks): `hit`, `hole`, `punch` (torpedoes), `dish`, `stove`, in her own
  frame. A ship view built again (sighted again after her view was dropped,
  a parked or stand-in model brought out) gets it all put back a few ms a
  frame (`pumpReplays`). A hit on a ship with no view is kept for her
  (`logDamage`; `localOn` in game.js turns a world point into her frame off
  the latest snapshot).

## Screws and rudders (22 Dec 2026, owner's asking)

- Every ship's propellers turn and her rudders go over. `fitSternGear`
  (`render/sternGear.js`), called at the end of `buildShip`, takes the model's
  own screws off her hull (whole pieces found by where they stand; `cut` ones
  drawn in one with a shaft or hull), hangs bronze ones on nodes with
  `userData.screw`, and lifts her own rudder onto a node with
  `userData.rudder` (its stock, leaning as the rudder leans). Hull data is
  never written, so the donotredo three keep theirs as checked.
- Where each stands is `render/sternGearFits.js` (`FITS`, format in its
  head). **A new ship, or a stern that moved, needs her row**: a test asks
  every ship for screws and rudders, clear of each other hard over. Shafts and
  brackets the model leaves out are `shafts` and `arms` (Nimitz, Charles de
  Gaulle, Yubari, Tenryu, Kitakami, landing craft).
- The shapes are other ships' own, cut by `build/prepare-stern-gear.mjs` into
  `render/sternGearShapes.js`: `broad` and `slim` (modern) blades set round a
  boss in any number, and `rudder` and `spade` for ships whose model has none.
- `ShipView.steer` puts them over off the wire's `rud` (own ship: her own
  wheel); + is to port, `RUDDER_MAX` 35 deg. The shipyard works both slowly
  (`workGear` in shipyard.js; look from under her quarter).
- Checks: `node build/stern-audit.mjs [k/n] [ship]` (old blades left, no
  shaft, rudder into a screw) and `node build/sternshots.mjs <dir>
  '{"per":3,"rud":25}' <ships>` (sheets, screws gold, rudders red). After a
  change run `prepare-hitboxes.mjs` for the ship.
- The Landing Craft Mechanized's model stops at a flat sheet at the waterline;
  `render/lcmBottom.js` is the hull under it: 1.45 m deep, flat, raked up in
  one slope to the foot of her ramp, swept up aft over twin screws and
  rudders with a skeg between.

## Bombs on ships (`bombHit` in shared/sim.js)

- Every bomb that lands on a ship (dive bombers, heavies, hand-dropped,
  rockets) goes through `bombHit`. Her deck plates come from `armourScheme`
  (`bombDecks`; an unarmoured ship gets an 8 mm lower deck under her one).
- First it is asked what it came down on (only when a landing point `at` is
  given; without one it is open deck): a gun (`mountUnder`), her upperworks
  (`worksOver`, the blocks of `hullShape`: bridge/funnel block, tower,
  island, sail) or her deck. Upperworks put a plate `u`
  (`armor.superstructure`) over the decks; a burst inside them wrecks 'works'
  (radar, tops) and fires there, and its blast carries on down.
- A gun is protected only by its plate (`mountRoof`; light AA is 0). Through
  it, or with none, `bombOnMount` blows it up: `BOMB_BLOWN` (2, orange on the
  damage board), out of action a while, never finished or dropped by that
  bomb; its crew mend it (`GUN_MEND`). Light guns keep this in
  `ship.aaHurt` (mended in stepTurrets, read by `lightGunState`, sent as a
  third `/` part of `gs`). Stopped by the plate it is hurt at most 1 (yellow).
  An enclosed gunhouse (`BOMB_SHIELD`, 6 mm+) keeps the burst; an open gun's
  burst goes on into the deck it stands on.
- The bomb itself only meets the first plate: `bombPen * BOMB_STRIKE` (1.6,
  ±15%), so it mostly gets through. It bursts there; `bombBlast` (5 x cube
  root of `bombDamage`) is then driven down through the decks below, losing
  each plate and a quarter (`BOMB_SPREAD`) at each. Hole radius `bombHoleR`;
  the hole goes through `holeDeck` and `undercut` (mounts over it fall).
- Every level is wrecked (`bombAround` for nearby mounts, `wreckContents`,
  fires); through every deck into a magazine compartment it can `detonate`
  it; with `BOMB_BOTTOM` (35 mm) of burst left it blows her bottom out, and
  with `BOMB_SPRING` (10 mm) or more it may spring her bottom plating (a
  smaller hole, likelier the more is left). Both are `openHull` holes below
  her waterline, so she floods; event `bombFlood` (`how` 2 blown, 1 sprung)
  gives the captain an alert.
- Event `bombPen` (`lv` levels reached of `of`, `m` plates met, `rad`, `t`
  delay to the drawn bomb's landing): game.js cuts the hole and alerts.

## AI Control (in-battle key)

- The `AI` key beside SPEED/SLOW (`#ai-ctl`, `toggleAi` in game.js) cycles
  ON -> SHIPS OFF (amber) -> ALL OFF (red) and sends `aiCtl` with `mode`.
  `Room.aiMode` (server/room.js):
  - `ships`: every ship is treated as conned (her captain keeps her guns, not
    her helm, telegraph, aircraft or dodging) and keeps her plotted course
    when you look away; staffs, Opus, batteries, aircraft and infantry go on.
  - `all`: also no staff or Opus; `state.aiAll` makes idle shore guns and
    tanks (`stepBatteries`, `stepTank`), soldiers (`stepInfantry`) and heavies
    without an order (circle, `idle` in `stepBombers`) do nothing; a ship
    nobody conns gets `ship.aiIdle`: no captain, every mount silent
    (`mountOff`, `flakOff`), no Aegis/CIWS/RBU/depth charges. Taking her off
    the plot (`heldBy`) brings her captain back for her guns. Carrier
    aircraft already airborne finish what they were doing.
- Allowed only by `mayAiOff()`: not multiplayer (`this.mp`), not campaign
  (`this.campaign`, for the future campaign rooms), one player. Hidden in
  multiplayer, director and replay battles.

## Attack orders off the plot (`orderAttack` in shared/sim.js)

- The plot's Attack key picks units of either side (ships, flights, heavies,
  batteries; one side at a time) and the next thing of the other side tapped
  is their target, so the enemy's can be set on ours too (`pickForAttack`,
  `attackUnit` in game.js). Multiplayer: own side only (`this.mp`; the room
  passes `team` null otherwise).
- Anything goes for anything: a ship put on an aeroplane gets `airOrd`
  (`orderedAir`): her DP/heavy AA picks it first (`dpAirTarget`) and her
  close-range flak bites it harder (`airFocus`, `AIR_ORDER_FOCUS`); a flak
  battery likewise (`bat.airOrd`, `batteryAirTarget`; a coast gun or tank
  can't take one); a heavy that isn't `dualPurpose` chases it (`bm.vec.chase`)
  with her gunners on it (`heavyGunners`), dropping nothing. A heavy with
  neither (no `dp` gun, missiles or gunship, no gunner `posts`) refuses an
  aeroplane, so the player gets "None of those can attack that".
- Jets with a `dp` cannon (A-10, both Me 262s) hunt an aeroplane they are put
  on (`jetHunt`) and snap-shoot ones crossing their nose (`jetSnap`). On the
  hunt a jet opens up to `JET_DASH` (1.15) of her cruise, never past her top
  speed, so she can catch one going her own way (`jetDash`), and eases back
  after.

## Every ship's own bridge, searchlights and periscopes (23 Dec 2026, owner's asking)

- **The bridge a man is stood on is that ship's own**, where hers is on her model:
  `render/bridgeSpots.js` (deck height, outline, deckhead, doors, wings), measured
  off her drawn plating by `build/bridges/` (README there). **A new ship, or a
  bridge that moved, needs measuring again**, then `view.py` (nothing may stand
  across her windows). Sisters off one model share a room; nobody else does (a test).
- `render/bridgeroom.js` builds the room in that outline and fits it by navy, date
  and kind (`fitHouse`, `fitModern`, `fitSub`, `fitCockpit`); the fittings are made in
  Blender (`bridgeKit.data.js`, drawn by `bridgeKit.js`, one paint for all). Her own plating is
  cut away round the room (`cutBridge` in game.js, looked over **every frame**: a hit gives
  her new paints, and they stood across the windows).
- **What a shell shows when it opens her bridge** (24 Dec 2026, owner's asking: an upright
  wheel, "like an actual ship bridge") is `fitBridge` in interior.js: the same fittings by
  navy, in the measured room of bridgeSpots.js, each stood on her own deck and clear of her
  plating. They are light copies out of the kit (`bridgeInsides.data.js`, 210 KB): run
  `node build/prepare-bridge-insides.mjs` after the kit changes. Thirteen or so models have
  their own wheel or a tower in the room and get only what there is space for.
- **Searchlights stand where `shared/lampSeats.js` says**, on her own plating, never
  guessed at: made by `seats.py`/`seatbake.py`, by hand in `seatfix.txt`. Server and
  client read the one table (`seatsOf`). Eight lights made in Blender by navy and size
  (`lampKit.data.js`), drawn by `ShipLamps` in searchlights.js: one merged mesh till one is
  lit or trained, coarse past 260 m. A test holds each on her steel.
- **Periscopes**: `render/scopemasts.js` (`SCOPES`: where each boat's are; masts that rise
  outside) and `client/js/periscope.js` (up to one in the conning tower: 1.5x / 6x, bearing
  ring, too deep below periscope depth). An eye down among the crests: the sea's fan starts
  12 m behind it (`low` in `Ocean.aim`), or there is a gap in the sea before the glass.

- **Aboard any ship, on foot or at her gun, `conned()` is that ship** (25 Dec 2026): her plate and keys, her dive
  key too. A key pressed while a thumb may be on the stick goes through `onTap` (`client/js/tap.js`), not `click`:
  Safari makes no click of a second finger. The scope's keys show from the moment it is asked for (`.rising`).

## Sonar (22 Dec 2026, owner's asking)

- `SONARS` in `shared/ships.js` fits a set to each class that carried one
  (`SHIP_CLASSES[id].sonar`, read with `sonarSet(cls)`, null for none):
  `active` (pings: true ranges, the slowest boat too) or `passive` (listens:
  good bearings, rough ranges, a creeping boat hard to hear), `range`, `torp`
  (reach on torpedoes), `speed` (deaf above it, own noise), `min` (blind close
  in), `hold` (seconds to hold a boat before she goes on the plot), `tail`
  (towed: hears astern). Ships with depth charges take range, speed and min
  from `depthCharges`, so rack and scope agree. A new ship with a set needs a
  line there. Ranges are tuned for play; fits are researched, a few inferred
  (the Soldati, Chapayev, Surcouf, Taiho, Shinano, the later Soviet and Chinese
  ships and hulls never built).
- `stepSonar` (sim.js, end of `stepDetection`): `ship.pings` is her own scope;
  a boat held long enough goes on her side's plot as `heardOnly(boat, team)`.
  Guns, aircraft, staff and Monster One skip a `heardOnly` boat; depth charges,
  Hedgehog, RBU and ASROC take her, and need a working set. Weather shortens
  it (`sonarWeatherOf`). It is hurt by torpedo hits and depth charges
  (`hurtSonar`) and mended like the radar.
- Arcade: every submerged boat is on both plots and every torpedo in sight,
  unless Arcade spotting is on in Options (`arcadeSpot`).
- Client: the Sonar row under Radar in the arsenal (`paintSonar`, `drawSonar`
  in hud.js), wire `sn`/`sp` on the captain's own ship. A boat that is down has
  her ring on the surface over her and a diamond the same size at any range
  (`ShipView.showDeep`).

## Multiplayer forces (server/mp.js)

- The fleet modes (Arcade/Custom Fleet) take a captain's whole briefing, so
  bombers and premium hulls come through its own yards and their passes.
- Fleet VS Fleet: the ship picker lists every hull (`buildMpShipPicker` in
  main.js; `shipPass`: premium `ships`, special `special`, the missile age
  `modern`) and up to `FVF_BOMBERS` (3) squadrons (`buildMpBomberPicker`,
  `bomberPass`: the B-52 `modern`, premium aircraft `aircraft`), each a
  flight of three or one. A locked one asks `askGate` before it is taken.
  `mpBombers` -> `cleanFvfBombers`; the lobby sends them as `bm`; `startFvf`
  puts them over the captain's own end (`addBomberOnTeam`). Passes are
  checked on the device, as everywhere (the server can't see localStorage).

## Yard order

- Every yard list (`SHIP_ORDER` and its era lists, `PREMIUM_ORDER`) is sorted
  by `yardOrder` in `shared/ships.js`: countries A to Z by `COUNTRY_NAMES`
  (Argentina, China, France, Germany, Great Britain, Italy, Japan, Soviet
  Union, United States), and each country's ships by
  `datasheet.displacement`, lightest first. A new ship just goes in the list
  and lands in her place; a new nation needs a name in `COUNTRY_NAMES`.
  One test checks the rule; ships' own tests no longer pin their neighbours.

## Town: buildings and how they come down

- The town is drawn box-built by `render/works.js` (period facades, roofs,
  props). The Meshy town models (`townModel.js`, `townModels.data.js`,
  `build/prepare-town.mjs`, `assets/models/meshy-town/`) were removed in
  Dec 2026 for being laggy; don't bring them back.
- Damage (`shared/works.js`): stages whole -> hit -> gutted -> falling ->
  rubble, then a heap shelled on (`at` given, i.e. a burst) is pounded flat:
  `r.p` builds to 1 over `RUBBLE_HP` x hp, then `c: 1, fl: 1` (cleared,
  flattened; drawn as a low scatter by `flattenedInto`, open ground for
  tanks and men). A building reaching falling/rubble hurts those round it
  (`fallOnNeighbours`, worst toward the burst side, chain cut at 3 links).
- Client physics (`render/collapse.js`, `WorksView.breakUp`): the part that
  comes down is broken into facade panels (bay x storey, facade texture
  scaled per instance by `iuv`), floor slabs and roof slabs, each a rigid
  box (mass, inertia, corner contact impulses with bounce and friction,
  lands on ground, heaps and neighbours' roofs via `floorAt`). Pancake
  (upper block drops, storeys crush in turn, walls burst out) or, for a
  whole slender building hit on one side, topple about the broken side's
  foot. `PIECES_MAX` 1600 in all, `PER_BUILDING` 240 (bays/storeys grouped
  to fit). Past 3 km, or a gasholder, the old whole-mesh squash is used.
- Each `bldghit` knocks the struck bay out (`knockOut`) and leaves a hole
  where it struck (`WorksView.scars`, chunk redrawn at most every 0.5 s).

### Drawn afresh (24 Dec 2026, owner's asking: triple A, wartime, not laggy)

- Surfaces and props are made in Blender: `build/town/` (README there). `render/townskin.js` is the
  one material (38 surfaces in two texture arrays, `loadTown`, fetched before a battle beside
  `loadLand`; until it is in, plain stand-ins). `works.js` lays every building's fronts, reveals,
  roofs, gutted shells, broken walls and rubble in it. Never go back to painted boxes.
- `Grades` in works.js deals near, middling and far drawings by distance: a close street is about 600,000
  triangles in 150 calls (it was 474,000 in 190); from the air fewer than before. Keep it so.
- `build/landshot.html?town=1` shows it (`&q=potato`, `&time=night&wx=snow`).

## Damage to guns ashore (24 Dec 2026, owner's asking: actual physical damage)

- `shared/gunparts.js`: every gun ashore but a tank has parts (`GUN_PARTS`: barrels, breech, shield, mounting,
  laying gear, crew, ammunition; a Katyusha's rack, rockets, cab). A shell, bomb, rocket or bullet meets her own
  steel (`strikeGun`, off `shared/gunshapes.js`), and its burst hurts what is near it (`burstOnGun`).
  **After any change to a gun's model run `node build/prepare-gunshapes.mjs`.**
- What is broken tells (`gunCan`): slower loading and training, wider shooting, a barrel gone, a jammed mounting,
  elevation stuck. Her crew mend what can be mended; a wrecked barrel or breech stays so. Every barrel or the
  breech gone, or `batteryHp` spent, and she is silenced. Ready ammunition can go up (`gunCookOff`).
- Wire: `gd` on a battery (a figure 0-3 a part, nothing while whole); events `gunHit`, `gunAmmo`, `gunMended`;
  `br` on a muzzle event says which barrels fired. `gunReport` is what her captain reads.
- `render/gunwreck.js` (`GunWreck`, `view.wreck`): her own plate is cut finer, dished in and burst open in leaves,
  barrels are shot off and lie where they fall, fittings are torn away, paint burnt, the bags and boards of her pit
  thrown about, her tube droops. Nothing is added or taken away (a test). Worked in slices (`step`); the struck
  piece gets its own copy, the rest stay shared. The scene keeps each gun's blows (`gunLogs`) for a view built again.
- `build/gunhit.html?id=&hits=[{"az":60,"el":12,"at":[0,1.6,0.6],"cal":152}]&dead=1` photographs one.

## The bridge on a phone (24 Dec 2026, owner's asking: everything fits, the sea keeps the screen)

- A phone is `(max-width: 760px), (max-height: 500px)`: `PHONE` in `client/js/phonehud.js` and the
  "bridge on a phone" part at the end of `style.css` must agree. Desktop and tablets are untouched.
- Along the foot only what fights the ship; the rest is moved (the elements themselves, put back if
  the screen changes) into the tray MORE raises (`TRAY`). A new key goes in one or the other. The
  tutorial points at MORE for a control in the shut tray (`whereIs`).
- Ship plate and one line of the log top left, plot top right, panels at the left so the ship is seen
  beside them. Back To Port is in the tray till the battle is decided (`portOut`).
- Check any new control at 844x390 and 667x331: nothing off the screen, nothing over anything else.

## The tutorial (24 Dec 2026, owner's asking: every button in one tutorial, each used before the next, 50 Steel Scraps)

- `client/js/tutorial.js`: one battle in nine parts, some ninety steps. A step names one button, says what it is for
  (`why`) and what to do (`text`; `{ touch, keys }` where a finger and a keyboard differ), 20 plain words at most each, for a
  thirteen-year-old; it goes on only when `done` sees he did it. `needs`/`redo` take him back when he has got out of
  where a step is done; `only` passes over a button this device or ship has not got. Skip shows after a minute stuck.
  **A new button in battle gets a step** (a test holds the main ones). A part he has reached is kept (`tutorial-all`).
- The battle is a drill (`drill` on the request, `state.drill`): every ship but his own and the one he has the con of is quiet,
  nobody can be lost (`drillMend`, `drillHurt` in sim.js) and it does not end. His other ships are an Essex (dive bombers
  only: they have guns, brakes and a bomb), a Gato and a Burke, so one battle has every key.
- Not taught, as they want a unit this battle has not got: soldiers, coast guns, heavies, gunships, jets' missiles and flares.
- A captain's crews choose their own target and lay on it; ATTACK is how he chooses for them. The crosshair doesn't.
- `fleet.time` must be one of `TIMES`.
- After changing a control it points at, play that part with real taps at 844x390 and 667x331
  (`localStorage['steel-currents:tutorial-all'] = '{"part":3}'` starts at the fourth).

## Modding

- Rules in `shared/modding.js` (weight budget, speed, stability, part locks),
  3D dock in `client/js/dock.js`, parts built from donor ship models in
  `client/js/render/composite.js`, market in `server/market.js`.
- The market is a JSON file under `DATA_DIR`; Render's disk is ephemeral, so it
  is wiped on every deploy unless a persistent disk is mounted
  (`DATA_DIR=/var/data`).

## Real sizes, and every aeroplane on her lift (24 Dec 2026, owner's asking)

- **Every carrier type goes up and down her own ship's lift clear of its edges and under the flight deck**: two
  tests work every carrier's lifts for every role, both ways. carrier.js picks each type's lift and way round (`WORKS`,
  off `ENDS`: how long each is before and abaft her place, and her folded half breadth). A new type needs her `ENDS`
  row; a type whose wings move needs it measured again. After a change to a lift, a fold or a wing in aero.js copy the deck's
  `endPoses` into the class's `planes.runOut` and `runHeight` (tests).
- The Zero's and the Val's tips fold (`render/tipFold.js`: 0.5 m a side on the Zero, as she was built); the
  Corsair and the Devastator fold narrower. Lifts of the Lexington, Ranger, Wasp, Soryu and Ryujo are the real ones' or as
  near as holds the type.
- Super carriers: `long` in a ship's config (`kuznetsov.js`) is for a type too long to go through the hangar doors
  sideways: nose first, stood at `yaw` on the lift, and only on `lifts`. A helicopter's rotors are walked round to
  rest before she goes below.
- The B-25 was drawn at 0.9; she is 20.6 m now (`scale` in `build/airkit/kinds/mitchell.py`, taken by
  `airkit-pack.mjs`), sixteen of them ranged afresh on the Hornet, each taxiing out clear of the rest.
- The game's Zero is an A6M2 (12.0 m).
- The LCM is 6.4 m across (she was 9.5): the well still takes two Shermans.
- **Beams**: the Lexington was drawn 43 m wide at the waterline, the Akagi 36, the Hornet 29; the Lorraine 22.6 for 26.9.
  `build/true-beam.mjs <ship>` puts that right **in her hull data** (so the fleet scan's mending is kept) and marks the file:
  run it again, once, on a hull cut afresh; but not on the Lorraine, whose script does the same to her model
  (`build/broaden.mjs`). `turns` in a carrier's `citadel` lets her belt follow a side that turns out.
- **Yamato, Shikishima, Satsuma** (24 Dec 2026, owner's asking, though donotredo: size only). Bulges 38.9 m across (drawn 40.4;
  `build/yamato-beam.mjs`, nothing over 3.5 m up moves), screws 5.0 m across (4.3 before), the outer shafts carried out and down to clear
  them (`build/shaft-out.mjs`). Both are run on her Hull and Skin data and mark it: run them again, shafts first, on a hull cut afresh.
  The two grown ships were never built, so their hulls are the design's size; what is a real gun on them is its own size: `trueSize`
  (krissShip.js) for the 25 mm and the Shikishima's 15.5 cm, `slimBarrels` (satsuma.js) for the 100 mm. Arcs in surveyedArcs.js. A test holds all of it.
- Checked and left: tanks, coast guns, heavies and men are within a few percent; some hulls are 1-3% short. The
  Ticonderoga is a design never built, at her modeller's size.

## Tests

- `npm test` takes well over an hour; run it in the background with output
  streamed to a file (`node --max-old-space-size=6144 test/run.js > log 2>&1`),
  not through a pipe. Quick checks of one module are better while working.
- Memory: one test process reaches ~6 GB, so on a 16 GB machine run at most
  two at once (`SLICE=k/n`, `ONLY='name||name'`).
- 22 Dec 2026, eighteen long-failing checks put right. What was the game's:
  - Soot (`sooted` in pieces.js) darkens a ship's own paint, kept from the
    first mark. Written as so much of white it was lighter than any remade
    hull, so fires and bursts never blackened them.
  - `hull.funnels` still held the old models' places on nineteen ships, so
    their smoke rose out of thin air. **A ship given a new model needs her
    funnels measured again**; the test builds every ship and looks.
  - A turret asked for a bearing in its blind arc keeps to the stop it is on
    the side of (`stopFor` in sim.js); it swung right round on a hair of helm.
  - `build/pack-data.mjs` packs strings with a mark before their base64
    (`x1:`, `data:image/jpeg;base64,`): the aeroplanes' data went out unpacked.
  - Fighters too broad to stand two abreast in a hangar stand in line down it.
- Still failing after that (33, full suite 22 Dec 2026; every one failed the same
  before it, none looked into):
  - a bomb can be followed down the way a salvo can
  - a flight shot down is reported once, not twice
  - a full deckload goes up one aeroplane at a time, each going straight for
    the enemy
  - a hole under a mounting: it goes down through the deck, and a hole
    elsewhere leaves it be
  - a mounting only fires on a bearing it can train to
  - a pilot with nothing left to drop and no way home goes into the ship
  - a scout whose work is done comes down beside her ship, is craned aboard,
    and goes out again rearmed
  - a ship brings less to bear ahead than she does on the beam
  - a ship drawn as a stand-in is built again as herself once her hull is in,
    unless she is marked
  - a ship fights herself while her captain cons her
  - a squadron's holes go out on the wire and come back
  - an aeroplane answers her controls the way her size and weight say
  - an aeroplane points where she is going, and a little above it
  - an aeroplane rolls right over, flies on her back and goes over the top
  - cutting a ship's plating up leaves her still painted
  - every ship is built out of pieces that can be found again
  - every ship with tubes is seen firing them: each fish fits its own tube and
    goes into the sea
  - her own white water meets her waterline, and none is made where the sea
    has fallen away from her
  - the Hornet's runway is flat from end to end, with her B-25s ranged on it
    aft
  - the Iowa's, the Montana's, the Maine's and the Midway's bottoms are one
    skin joined to their sides: no plate's edge left open across them, no step
    in their keels
  - the Japanese ships are built the same on both sides
  - the Scharnhorst has her armour and her insides fitted inside her plating
  - the Scharnhorst's gunhouses and tubes clear her superstructure wherever
    they train
  - the arsenal says what the gun will go through, and shows where it is
  - the cockpit says what happened, not what was hoped
  - the damage board is drawn on her own lines, not on a box
  - the fish her model throws out of her tubes go into the sea where the
    simulation's go in
  - there is no stick drawn on the glass: a drag aims her, left for left and
    up for up
  - what is hung on a ship after her weld is welded too, and nothing on screen
    changes
- 23 Dec 2026, full suite again: the same ones fail, and one more since the new
  sea (6c628b52): "shells fired at a stationary target land on it" (11 hits,
  the check wants more). "a strike gets through and drops what it is carrying"
  fails now and then by chance (its dice are not fixed).
- 23 Dec 2026, full suite after the smooth frames work and the new islands
  (1,131 pass, 37 fail): four not listed above, the same on the Render branch
  without that work. "fires burn her down, the sea comes in, and repair fights
  both" and "the Borgia's 152 mm land on a stationary target" fail every time;
  "an eighty-eight hurts only what its rounds burst near..." and "the Hood's UP
  lays mines..." by which checks ran before them.
- 23 Dec 2026, full suite after the torpedo, snapping and fires work (1,136 pass,
  37 fail): the same ones. "an American float plane with no crane left..." and
  "the Hyuga's rocket launchers train..." failed once and passed run again in the
  same order: their dice are not fixed. "a magazine blows her apart" passes now.
  Two processes at once, not three: three were killed for memory.
- 23 Dec 2026, full suite after the modern aircraft were modelled (1,135 pass, 36 fail): nothing
  fails that is not listed above.
- 24 Dec 2026, full suite after the bridges, searchlights and periscopes (1,146 pass, 35 fail):
  nothing fails that is not listed above.
- 24 Dec 2026, two put right and taken off the list. The Matsu's bridge structure
  was hollow (the walk in `upperworks` steps by both her decks): `house` on her
  krissShip gives the deckhouse under her bridge by hand (`houseInside` in interior.js). "from outside
  her you never see her insides" had no hole to find on the Shōkaku: its line ran along
  a plate edge at exactly her waterline, so a sight in now has to be there half a
  millimetre over or under as well.
- 24 Dec 2026, full suite after the catapults (1,150 pass, 36 fail): nothing fails that is not listed above.
- 24 Dec 2026, full suite after the town and the guns' damage: two fail that are not listed above, both the
  same without that work: "a ship's funnels are on her datasheet..." (the Bismarck's) and "a hit crumples her own
  plating..." (0.024 m2 left hanging by a second torpedo on the Fletcher).
- `npm run build` finds `*.data.js` only in `client/js/render`: shared data takes another name (`shared/gunshapes.js`).
- 24 Dec 2026, suite after the shells, bombs and missiles: two fail that are not listed above, both the same without
  that work: "a ship's funnels are on her datasheet..." (the Bismarck's) and "a hit crumples her own plating..." (the new
  Fletcher, 0.024 m2 left in the air). "a dive bomber whose target goes in under her..." fails or passes by which checks ran before it.
- 24 Dec 2026, full suite after the fleet scan (1,160 pass, 38 fail; 24 slices): four fail that are not listed above. Three
  are the same without that work: "a ship's funnels are on her datasheet..." (the Bismarck's and the Tirpitz's), "a hit
  crumples her own plating..." and "an American float plane with no crane left..." (the new Fletcher shoots her down, 8
  times in 10). "every ship has an inside, and it is inside her" was the scan's own (the Shinano) and is mended.
  Since then "the arsenal lists every weapon aboard..." fails on the Pensacola, whose `datasheet.tertiary` is no list
  (it wants `[...]`); her page in the shipyard throws on it (`armsSheet`).
- 24 Dec 2026, full suite after the real sizes and lifts: nothing fails that is not listed above.
- 25 Dec 2026, full suite after the Yamato, Shikishima and Satsuma were put to size: one fails that is not listed above, "a
  helicopter drops her homing torpedoes by hand..." (passes run by itself).
- 25 Dec 2026, full suite after the pins on land: five fail that are not listed above, all the same without that work:
  "a gun shoots between its own stops...", "a heavy's turrets fire at the fighters...", "a fighter cannot reach a formation...",
  "every aeroplane goes up and down her own ship's lift..." (the Enterprise's Dauntless, 1.85 m over the edge of her lift), and
  "a squadron always comes back..." (by which checks ran before it).
- 27 Dec 2026, after the debris, magazines, towns and windows: the checks these touch were run in pieces, not the full suite;
  nothing fails that is not listed above. "every blow in a battle..." had failed by its dice: a second shell in the tick a gun ashore was
  silenced was written down in full (`bat.left` in `silenceGun`). A test process needs the whole 6144 MB: at 5000 it dies as it loads.
- 27 Dec 2026, after the last aircraft were modelled and the live branch merged: some 500 checks run (all to do with aircraft,
  carriers, battles, yards and files), not the ships' own. Two fail that are not listed above, both the same without that work: "the
  arsenal lists every weapon aboard..." (the Fubuki's 13 mm) and "the bridge a shell opens is her own..." (the Takao's wheel).
- 28 Dec 2026, after the heavier flying: the 590 or so checks that touch aircraft, battles, the page or the files changed were
  run, not the ships' own. One fails that is not listed above, not looked into: "the Lancaster, Fortress, Heinkel and Junkers are whole
  and flying" (the Lancaster's insides; no model was touched). Slices of 24 two at a time ran out of memory: a dozen checks a process does not.
- 28 Dec 2026, after the light, shadows and presets: the 98 checks that touch the page, the scene, the yards and the
  files changed were run, not the full suite. Three fail, all listed above. One test process at a time on a 15 GB machine: two were killed.
- 29 Dec 2026, after the rounds in the air and their dispersion: some 200 checks that touch guns, shells, tracer or game.js were run, not
  the full suite. Two fail that are not listed above, both the same without that work: "no piece of a gun stands in mid-air" and "you cannot
  see straight through a gunhouse". A check that hangs on whether one battle's dice hit goes over several seeds (`shoot`'s `seed`).
- The container is restarted when a session goes idle, and a background suite is
  lost with it: run it in small slices that each leave a mark when done, and
  stay with it.
- A check that is `async` must be `await check(...)`, or it is called ok before
  it is done and takes the whole run down when it fails.

## Open items for the user

- Render persistent disk for the market (`DATA_DIR=/var/data`).
- Turn on GitHub Pages for the ship data CDN (see above).
- Set `ADMOB.testing` to `false` for release.
- Apple Developer account (iOS cloud build, TestFlight); Play Console setup and
  closed test; store icons and screenshots.
- Multiplayer lobbies don't accept custom designs; the market has no moderation.

## Finished ships (donotredo)

The Yamato (`yamato`), the Shikishima (`satsuma`) and the Satsuma (`satsuma2`)
are finished and checked: no holes, no misshapes, nothing extra. The owner is
redoing every ship model before release; **leave these three alone**. Their
files are marked `donotredo` (grep for it): their classes in `shared/ships.js`,
`client/js/render/{yamato,satsuma,satsuma2}.js`, and in `build/`
`yamato-config.mjs`, `prepare-yamato-hull.mjs`, `prepare-satsuma-hull.mjs`,
`prepare-satsuma2-hull.mjs`, `satsuma-reshape.mjs` and
`prepare-shikishima-gun.mjs`. The data they write
(`client/js/render/{yamato,satsuma,satsuma2}{Hull,Skin}.data.js` and the 51 cm
gun's data) counts as theirs too.

## Remake pass (Dec 2026): every Sketchfab ship in the Satsuma's look

The owner asked for every ship off a Sketchfab model to be remade off that
model, in the Satsuma's textures, free of War Thunder / World of Warships
traces, and marked `DONOTREDO` (header in her build script and render file,
a line over her class in `shared/ships.js`) once checked. Done so far:
Fletcher, Tone, Atlanta, Aoba, Furutaka,
Ōyodo, Fargo, New Orleans, Pensacola, Wichita, Trento, Algérie,
Chapayev, Cleveland, Hipper, Dido, Kitakami, Yubari, Tenryu, Fubuki,
Samidare, Shimakaze, Yugumo, Z1, Tribal, Soldati, Evarts, Condé, Agano, Aki, B-65,
H-class, Andrea Doria, Tosa, Napoli, Amagi, Nagato, Musashi, Roma, Dunkerque,
Richelieu, Lorraine, Surcouf, Revenge,
Victory, U-class, Akagi, Hōshō, Ryūjō, Sōryū, Taihō, Shinano, Aquila,
Béarn, Implacable,
Shōkaku, Mogami, Suzuya, Yodo, Borgia, Morosini, Agincourt, Ajax, County, Charles de Gaulle
(Session A's list is all done). Two sessions share the rest; fetch and merge
before picking, and take only your own side's:

- Session A: every Japanese, Italian, French and British ship (Akagi, Amagi,
  Hōshō, Musashi, Nagato, Ryūjō, Shinano, Sōryū, Taihō, Tosa, Aquila, Napoli,
  Roma, Béarn, Dunkerque, Lorraine, Richelieu, Surcouf,
  Implacable, Lion, Revenge, Vanguard, Victory,
  Warspite, U-class).
- Session B: every American, German, Soviet and Argentine ship (Balao,
  Enterprise, Essex, Gato, Lexington, Maine, Maryland, Midway, New
  Mexico, Pennsylvania, Puerto Rico, Ranger, Tennessee, Texas, Wasp, Beowulf,
  Frithjof, Hildebrand, S-boat, Type VIIC, Type VIIC/41,
  Z57, Arkhangelsk, Kirov, Nakhimov, Sevastopol, Stalingrad, Ushakov, San
  Martín).
  Session B's done (each marked DONOTREDO): all of its list.
- Session B also takes the rest of its nations' Sketchfab ships (claimed
  9 Dec 2026): Oregon, Alaska, Brooklyn, Indianapolis, North
  Carolina, Tillman, Ticonderoga, Hornet, Burke, Higgins, Liberty, Salem,
  Scheer, Hagen, Slava, Sovremenny, Kuznetsov, Guangzhou, Ford, Nimitz.
  The rest of Session A's nations' (Mogami, Suzuya, Yodo,
  Shokaku, Borgia, Morosini, Agincourt, Ajax, County, CdG) are
  Session A's. The textured ones (`textured-hull.mjs`, World of Warships
  exports wearing the game's own pictures) are ported to kriss-hull, whose
  `auto: { names }` kinds find their mountings by the model's node names
  and whose `drop` takes a pattern. A turret's seat is the middle of its
  gunhouse's foot, skirt and all: give `pivots` (the old ring centres in
  ships.js) or the seats move ~1.5 m. A box's `also: [box]` gives a
  mounting the runs of other pieces in more boxes (rafts on a turret's roof).
  A light gun her datasheet has that the model doesn't draw takes `copy:
  true` (krissShip stands a copy of the model's own on her deck).
  Done (DONOTREDO): Oregon, Alaska, Indianapolis,
  Liberty (steel decks; her Oerlikons
  are the KGV's, borrowed, as a test asks for them), Brooklyn (her 5"/25s are
  the Indianapolis's, planted where the model drew twin 5"/38s; her catapults
  are seaplaneFits.js's, `astern: true` for a pair stowed pointing aft), Des Moines
  (the Salem's model; her script and data are now `prepare-desmoines-hull.mjs`
  and `desmoinesHull.data.js`; auto kinds skip faces `removeFaces` took),
  Ticonderoga (her Phalanx is the owner's, `build: 'phalanx'` on a battery:
  `render/phalanx.js`, one of krissShip's BUILDERS; the model's, a 150k-face
  rip, is dropped; a gun `test` in her script lets the Mk 71's sleeve elevate
  with its barrel), Tillman (her four hull sections' stepped bottoms are
  lofted again as one skin under water, `build/loft-bottom.mjs` run as her
  `reshape`; her Kingfishers' catapults are seaplaneFits.js's), Admiral Scheer and Graf Spee (one model, two krissShips in
  `render/scheer.js`; her stepped bottom lofted by `loft-bottom.mjs`; roof
  3.7 cm twins ride their turret, `ride` in krissShip's lightGun; her
  catapult is seaplaneFits.js's), Hagen (a World of Warships export: her
  stern emblem and see-through grilles dropped by name; her two kinds of
  2 cm quad are `quad` and `quadA`, the shielded pair drawn with their
  barrels in pairs, so their elevation is given, `pitch` in kriss-hull), Slava
  (her AK-630s are the owner's, krissShip's `pieces: { ciws: AK630 }` standing
  in for the model's; her helipad fitted as the Burke's), Sovremenny (the model
  draws no torpedo tubes, so hers fire through her side, `port` on her
  class's tubes; `build/prepare-ak630.mjs` reads her old data from git for
  its paint), Guangzhou (her AK-130s' barrels are drawn twice, a tube and thin
  lengths along it, and both elevate; her RBU-1200s' pivots are measured, as
  the old seats swung them out over her side; her 76 mm's barrel runs back
  into its gunhouse, so its `test` takes every narrow length on the bore), Hornet
  (kriss-hull with `carrier`, but hornet.js stays her own module for the
  Doolittle deckload; it reads the kriss data, `LOOK` sets the Satsuma look;
  her quad abaft the island and a platform stood on the model's flight deck,
  so `floaters.keep` holds them; Bofors barrels stand raised, `BOFORS` test), Nimitz and
  Ford (their own scripts, recoloured by `build/satsuma-recolour.mjs`:
  `satsumaPalette` maps greys to the Satsuma's, `as` sets an index by hand;
  `satsumaWaterline` cuts at the waterline and boot top and paints them).
  The Ford's flight deck is drawn from a picture of the model's own deck
  texture from overhead (`FORD_DECK_MARKS`, 0.1 m a pixel; her lifts' tops
  too): a face at a time her markings came out ragged. `deckGeo`/`deckMat` in
  supercarrier.js; `userData.keepUv` keeps its UVs through `mergeStatic`.
  The Kuznetsov is the game's own (`build/ships/kuznetsov.py`, 25 Dec 2026), cut like any ship made for
  it (`cutShip` with `carrier`) and still put together by supercarrier.js: `kuznetsov_deck.py` paints her
  flight deck, triangulates it up her ramp and makes her lifts (`kuznetsovDeck.data.js`; run it again after
  a change to her outline, lifts or missile hatches), and `kuznetsov.js` gives her deck's own level, since
  the cut's `DECK.y` is her ramp's lip. `cats[].to` leans a take-off run, `landLean` her landing strip.
  supercarrier.js: a dark underside to each lift's top (all four carriers); `DECK_MARKS.nrm`, normals in her
  own frame, drawn by `deckMat`. `deckMat` once swapped its picture in with `tex.image = img`, which three.js
  refuses once the 1x1 stand-in is on the card (its size is fixed), so a deck drawn before its picture
  loaded stayed plain grey: it disposes the texture and gives it a new `Source`.
  The Missouri (1991, Sketchfab, unclaimed) is Session B's too (11 Dec 2026),
  done: her own pipeline with `satsumaPalette` (greys by the model's own
  lightness, as her LIFT is 1.85; teak by `isWoodShade`) and
  `satsumaWaterline`; her look is set by `missouriLook` in missouri.js.
  The Charles de Gaulle (Session A's, done Dec 2026) is a super carrier
  like the Kuznetsov: `satsumaPalette` (every grey of hers one Satsuma grey,
  `AS`; shades of one paint merged to one index before decimating, else her
  sides came out in facets), her baked boot topping and grime low on her side
  grey before decimating, `satsumaWaterline`, and `deck-picture.mjs` for her
  flight deck and lifts' tops. Her lifts' yellow-and-black stripes are kept
  only in a band round their inboard edges (`LIFT_BAND`). Her flight deck runs
  down 15 cm to her starboard edge: the picture is laid on each point at its
  own height (`DECK_MARKS.dy`, mm, read by `deckGeo` in supercarrier.js).
  The model's alpha-cut material (rails, nets, gratings) is drawn cut out
  (`CARDS` in supercarrier.js, as krissShip's). Her hangar-floor cut once took
  her side plating at that height too and left a slot the length of her
  hangar; it takes flat faces inside `HANGAR_HW` only. `insideSpan: 2` keeps
  her insides inside her narrowest side over two metres up and down (her
  frames stood out through her plating at the waterline, where she is narrow
  under a hard flare).
  The Nimitz and the Ford are drawn for the game (`build/ships/supercv.py`); their
  Mk 29 and Mk 49 launchers are `usn_modern.py`'s and elevate on their trunnions, laid
  up to `LAY` when `trainLauncher` fires them, down again after.
  A test
  ("every ship marked remade in the Dec 2026 pass") checks every marked
  render file wears the look and is marked in her script and class.
- Not in the pass: Iowa, Ise, Kongō, Montana, Owari, Yumihari, Hyūga.
- New models (12 Dec 2026, the owner's uploads for ships that had only the
  old hand sculpts): the Tirpitz and the Bismarck, until their own models (below). Turrets turn
  on the barbettes the ring survey found (`pivots` in each script).
  Scharnhorst: her own model now (below). A light mount rides a turret of the
  secondary battery by `turret: 'sec N'` (krissShip's `secMounts`). Hood: her own model
  now (below). Rodney: her own model now (below).
  Fusō (`prepare-fuso-hull.mjs`, KojfDiscord's, as in 1944): No.6's box
  starts at 1.3 m, as her gunhouse and barbette are one run reaching down
  to 1.75 m (above that it stayed in her hull). Matsu (the game's own,
  `build/ships/matsu.py`): her No.1 is a single 12.7 cm, No.2 a twin, so her class's turret carries `piece: 'main1'`
  (krissShip reads `t.piece` before her main kind). Yukikaze (the game's own,
  `build/ships/yukikaze.py`): `prepare-yukikaze2-hull.mjs`,
  `yukikaze2Hull.data.js`; the old `yukikazeHull.*` and its source stay, as
  the Satsuma (donotredo) borrows her twin 12.7 cm from them. Model-drawn
  tube banks are fitted by `buildShip`, so tube tests build through it and
  read the bank's own `userData.muzzles`; a mount may carry its own `launch`.
  A quick look for a turret's leftovers before a survey: train each turret
  ±20/45 deg at level and cast its barrels' rays (anything hit within a few
  metres of the trunnions is a piece her box missed).
  Catapult `planes` are measured off the integrated shot (`launch` with
  `side`, then `deck.endMatrix`): runOut/runBearing/runHeading/runHeight.
  The Bismarck's two cars stand 5.75 m out (`a`) so their Arados don't
  overlap.
  King George V: her own model now (below).
  Graf Zeppelin: the game's own model now (`build/ships/grafzeppelin.py`),
  asMade, floated so that her keel fittings are her lowest point (draught
  10.15 in her prepare script), or her flight deck's plates miss their profile.
- Guns turn on their rings (12 Dec 2026, the owner's G3 shot): kriss-hull
  seats a mounting at the middle of its foot, and a gunhouse that overhangs
  aft has that well abaft its barbette, so trained it swung off its ring
  (0.3-2.4 m). `build/turn-audit.html?ship=<id>` (the ring survey) fits a
  circle to the upright faces of her hull just under each mounting's foot
  and gives its middle, radius and how far round it was found
  (`window.__out`). Where the ring is found most of the way round and well
  off the seat, the ship's script has `pivots: { kind: [[x, z] | null] }`
  (kriss-hull, KINDS order; on the ship it wins over a kind's own `pivots`
  entry by entry). Mountings of one kind agreeing on where their ring lies
  in their own frame gave the rest of the kind, unless one's own clear
  reading said otherwise (the Morosini's A and B were right as they were).
  Rebuilt for it, only `GUNS` and `MOUNTS` were spliced into each ship's
  data (her hull is as checked); seats were copied into ships.js (Graf Spee
  takes the Scheer's). Missouri and Soyuz have their own
  `PIVOTS`; Iowa's 5-inch too.
  Second pass (the owner's Kirov shot: No.1 trained bared its ring): the
  survey's W-pass reads each ring at the gunhouse's own breadth W (upright
  hull faces, judged face by face, from foot -1.5 to +0.6 m, `wlo`/`whi`;
  every centre within min(2.5, 0.9 W) tried at 5 cm, radius 0.45-1.15 W;
  `wOff`, `wR`, `wCov`), and skips krissShip's armour cylinders
  (`userData.inside`), which stood at every main seat and read as a ring
  centred on it. `build/_dump.html?ship=&box=` dumps hull and mounting
  faces in boxes for plan views. A flag was taken only where a plan view
  (and a circle fitted to the gunhouse's own round wall) showed the ring
  off the seat. Lockers and cable reels cut in with a turret (the Kirov's
  No.1 and No.3) dragged its foot's middle off its barbette: `not` boxes
  leave them to her hull. Moved: Arkhangelsk, Atlanta, Chapayev, Cleveland,
  County, Doria, Dunkerque, Fargo, Fletcher, Furutaka, Hyuga, Kirov,
  Kurfürst, Lorraine, Nevada, Ōyodo, Roma (152s), S-boat, Shimakaze, Soyuz,
  Stalingrad, Ticonderoga (No.1 back to 59.11), Trento, Ushakov, Wichita.
  Several first-pass "false rings" (Roma, Doria, Kirov) were real. Donotredo, at the
  owner's asking: the Yamato's main turrets stood 2.05 m abaft their
  barbettes (7.5 m round), now `ahead: 2.05` in yamato-config (grown for
  the Shikishima, `KZ` for the Satsuma); her 15.5 cm take `ahead` 0.77.
  Only their `main` mountings were spliced into the three ships' hull and
  skin data.
  Third pass (Dec 2026, the owner's Roma: "every ship needs that correct
  pivoting"): every mounting of every ship turns on the middle of its own
  round base (gunhouse drum or barbette, `fcx`/`fcz` in the survey), else
  the hull ring. The survey reads the ship as drawn, and a mounting is drawn
  turned by its class's stow less the rest its data was cut at, so a reading
  off a mounting whose class `rest`/`angle` differs from its data `rest` is
  in a turned frame: set the class stow to the data rest for the survey,
  then put it back. A pivot moved forward or aft can flip the rest kriss-hull
  works out (toward the mounting's furthest point), so a ship's script can
  pin it: `rests: { kind: [rad | null] }`, as `pivots`. After a move, the
  class's `gun.reach` follows the build log's muzzle reach (a test).

## Fix pass (13 Dec 2026, the owner's list of holes, wires and removals)

- `plates` (kriss-hull): flat two-sided plates closing a gap the model
  leaves open (Ise, Owari, Shōkaku, Sōryū, Implacable), in her own
  metres. On a carrier put them more than `carrier.tol` under her flight
  deck (else they come up with the model's deck) and, outside her island
  box, more than 0.35 m under (else carved off her runway); a plate standing
  alone wants a `floaters.keep` box.
- Hull sections whose bottoms don't meet (light through the seams):
  `loftBottom` (build/loft-bottom.mjs) as `reshape`, `hull` a regex or an
  array of node numbers (Yubari, Tenryu, Kitakami).
- A full rebuild of an older ship often moves her guns (the script has
  drifted since she was checked): compare `GUNS`/`MOUNTS` with git and put
  the checked ones back where nothing about her guns was asked for.
- krissShip's armour deck and barbette feet now sit under the deck the
  surface reports (`topAt`), so the bluish armour sheet no longer stands
  above a lower deck (the Napoli's and Warspite's "deck plates").
- The Lion's 5.25-inch: the model draws no barrels, so the Dido's
  twin 5.25-inch is borrowed (`borrowGuns(..., { retrain: false })` keeps
  the model's rests). The KGV has no Bofors (owner's asking).
- Taller hulls (Lorraine +2.0 m, owner's asking):
  `raised(cfg, { by, deck })` (build/raise-freeboard.mjs) stretches her side
  between the waterline and `deck` and lifts everything above it whole; her
  draught stays. It maps every `y` in her config, so boxes still fit. Her
  class's `my`, her render file's `armour.deck`, her catapult
  (seaplaneFits.js) and her scout's `runHeight` went up with her.
- Carriers' insides (13 Dec 2026, the "every ship has an inside" test had
  stopped at the Shinano, hiding the Graf Zeppelin, Shōkaku and Hornet behind
  her): carrier.js lays her belt and armour deck inside the narrower side
  (`platingAt`, her lines' inner plating); `hangar.gallery: false` leaves the
  gallery bulkheads to the model, `trunk: false` on a lift its trunk (the
  Shōkaku's No.1 and No.3; her gallery bulkheads go just inside the well
  beside them). Shinano's deckhead 12.5, Hornet's gallery bulkheads to
  FD - 0.3 (both lay on seams), Graf Zeppelin's deckhead 15.0.
- The Yamato's and Satsuma's skins laid a lid ~0.7 m over each superstructure
  25 mm tub; `build/skin-drop-lids.mjs` takes those faces off (skin data only).
- `posts: [{ x, z, y: [a, b], r }]` (kriss-hull): an upright round post the
  model leaves out. The Repulse's foremast main leg, which her platforms hung
  off in the air. Her 0.3 m "rods" there are her shrouds, drawn as wires.
- A funnel's soot plate (`funnelMouths.js`) is measured by
  `node build/funnel-mouths.mjs <ship>`. The Hipper's was left from her old
  model and stood out past her funnel as a black disc; re-measured, she has none.
- Second fix list (18 Dec 2026):
  - Soyuz: recoloured by `satsumaPalette`/`satsumaWaterline` in her script and
    worn in the Satsuma look (`soyuzLook` in soyuzHull.js). Her interior takes
    `roofAt: soyuzSurfaceY`, since a flat of her upperworks lay as a dark plate
    from her tower to the 152 mm barbette beside it.
  - Gato: the old guns are `remove`d (`hullToo`).
  - krissShip's armour `topAt` reads her breadth at three heights. Read only
    at `deck`, the New Orleans's armour stood through her quarterdeck as a
    tilted grey plate.
  - Pensacola and Frithjof: `noWires: {}`, with lead-ins taken by
    `removeFaces`. The Frithjof's rigging is `upright: true` with `not` boxes
    round her mast poles.
  - Muzzle reaches brought to the models ("a shell leaves the muzzle"):
    Lion 16-inch 17.2, her borrowed 5.25-inch
    6.42; the Yamato's 46 cm 19.62 and the Musashi's 19.1 (their turrets
    moved onto their barbettes), the Soyuz's 16-inch 19.3; the Fusō's after four 15.2 cm take the
    battery's 4.92.
  - Still failing before this pass, not looked into: the old sculpt's
    Scharnhorst armour test, and "cutting a ship's plating up" (`Image is
    not defined` under node).
- Third fix list (18 Dec 2026, the owner's iPad shots). The rule for removals:
  wires, boats or anything else the owner asks off come off whole, with their
  davits, insulators, lead-ins and whatever they leave hanging.
  - Stalingrad is in the WW2 list now. The Wichita's transom is cut clean (`cutAll`,
    `weldHalves`).
  - Enterprise: skeleton fins off her bow; `island.snug` (carrier.js) lays
    her runway close round her island, where it glitched and went off-colour.
  - kriss-hull `seams: { y: [a, b] }` closes hairline seams between hull
    sections in that height band; `PROBE_PTS` lists points of a probe box.
    `pinUnder: true` locks every point below the waterline through
    decimation (the Revenge's bottom came out lumpy and lopsided by ~0.7 m
    without it).
  - `render/bottomHold.js`: insides held inside her bottom plating, so they
    don't poke out through a fine bow or a flat bottom (Hornet, Soyuz via
    `heldShellAt`; krissShip's `holdBottom: true`, on the San Martín).
  - The Implacable now carries the Renown's 4.5-inch Mk III BD
    twins (`sec`, reach 4.64), not the Dido's 5.25-inch as first done.
  - CdG: her six deck tractors are off.
  - Ford: `build/deck-clean.mjs` (`cleanDeck`) takes what lay over her
    flight deck picture, so her runway lines show; her greys map as the
    Nimitz's (`fordAs`).
  - Balao and Gato: their tube doors and bores sit inside their bows and sterns
    (`my`, `bores`, `lie`, `muzzle` on her tube mounts in ships.js).
  - Revenge rework: `loftBottom` with `hull: [3, 4, 13], aft: -76, fore: 88,
    fineBow: 14` (new options: `fore` stops the skin short of her stem and
    overlaps her own plating a metre; `fineBow` eases it back to her own
    lines toward the stem). Her casemate guns' boxes are narrow (`slack:
    0.1`), so their cells and embrasure cheeks stay hull. Seats copied in.
- Revenge's finer model (20 Dec 2026, owner's upload): cut from
  `assets/models/hms_revenge_1915-balanced-compressed.glb` (same Sketchfab
  model and node numbers as the old maximum-compressed one, now gone; ~970k
  hull faces). Thinned to `hullError: 0.0011` (~430k faces plus what is held,
  16 MB): at 150k / 0.004 the superstructure walls by her casemates folded into
  slopes and a dark band, and at 0.0015 her bridge bulwark ends crumpled.
  Compare any thinned ship against a `decimate: false` build of her (shots
  side by side): the old Revenge had the same faults. New kriss-hull options:
  `pinFine: m` holds every point on an edge under m (her railings' tubes
  were folded into grey triangles between stanchions); `pinBoxes` holds
  points in boxes (her quarter's loose bollard plates, the foot of her
  forward superstructure's sides, which stood clear of her deck as a slit,
  her capstans, her funnel cap), and a box with `whole: true` keeps its faces
  out of the main thinning (pruning takes loose bits even pinned: her anchor
  cables' links), thinned alone without pruning to `thin` of them, never
  past 2 cm. loft-bottom.mjs gained `corners` (her side read at each corner
  of her own section at `aft` too; a skeg corner was cut off) with
  `aftBlend: 12`; `seams` takes `gap` (0.15 for her: 0.3 folded her boot
  band strip shut aft of -76). Main turrets turn on their barbettes (`pivots`,
  `faces` per mounting; the old pivots stood 3.4-4 m forward, so a trained
  turret stood off its ring); `gun.reach` 13.8. Six fittings inside her
  forecastle that the finer model joins up are `removeFaces`. Checks: rays
  from inside her (1 m grid, 211k under water, 33k up from her lower deck)
  let out only what the undecimated model does (her forecastle openings at
  z 58-68 and one at z -28) and one hairline no jittered ray repeats.
- USS California (19 Dec 2026, the owner's asking): the `tennessee` class is
  renamed California (BB-44; id kept for saved load outs) and rebuilt off
  HappySunpore's model (`prepare-tennessee-hull.mjs`). The SketchUp export
  hangs ~1,900 meshes twice at one place (a whole second starboard
  upperworks); the script finds them (`doubled`) and `drop`s them by node
  index (kriss-hull's `drop` now takes numbers). Every gun is the model's own,
  each cut by its component's nodes: four 14-inch triples (pivots 6.52 m
  ahead of each gunhouse's after end, all reach 16.22), eight 5"/38 twins, ten
  quad Bofors (`aa4`, the old cut had taken their tubs for 5-inch) and
  forty-three Oerlikons (`oer`, the two on No.3's roof ride it). Forecastle
  teak by `deckRuns` (8.06 / 5.38 m). Her upperworks stand 0.165 m to
  starboard in the model, so port and starboard seats differ a little.
  Redone 20 Dec 2026 (owner's asking, "EXACTLY the same"): `decimate:
  false` (thinned, her upperworks lost doors, scuttles, ladders, lockers and
  raft nets; 19 MB), planked by the model's own teak materials, nothing
  `removeFaces`d. New kriss-hull options: `unfight` (a flat face lying in
  another of a different paint, a plate on planking, stood 2 cm off it,
  whole plates together), `plates` with `poly` (her stem's and transom's
  faces the model leaves out), `slots` (the flat slot where her waterline
  band and her bottom plating meet on different outlines, plated) and
  `fillTris` (a panel's missing half put back; an opening ringed by thin
  bars, a lattice drawn as one sheet, is left open). `holdBottom: true` in
  tennessee.js. `build/glb-flatten.mjs` is the ship reader again (the SBD
  remodel had overwritten it, breaking every ship build); the planes'
  reader is `build/plane-flatten.mjs`.
- krissShip's armour strip stays at 30 stations: at 60, one landed on the
  Fuso's quarter where her lines are fuller than her plating.
- Second part (18 Dec 2026): `removeFaces` takes `facing: 'x'|'y'|'z'`
  (normal within ~25 deg of that axis). A removeFaces box takes only faces
  wholly inside it in the model as loaded: a big face the deck carve cuts up
  later is taken by `node` (the Ryūjō's grey plate over her forward lift).
  Carriers: `carrier.outline(z, side)` is asked per side; `insideInset:
  [[z0, z1, m]]` on carrier() holds her insides m metres further in (where
  hung anchors make her plating read wide).
  Implacable: the model's 4.5-inch are ~1,000-face blocks,
  so she carries the Renown's 4.5-inch twins (borrowed, repainted; the
  Dido's 5.25-inch were tried first).
  Repulse: `noWires` as the Renown (her tripod legs and mainmast topmast
  kept).
  `build/shot.html` takes `bg=rrggbb`: a loud background shows gaps.
  Renown: her node 26 (taken off with the War Thunder skeleton) is her
  waterline plating, her counter's too; without it her port quarter was
  pinched in a metre and open underneath (black in the yard). Kept now; her
  stock flag (node 20) is off. Check a ship's waterline with side rays
  (inward at y just above and below 0): a step of a metre is a gap.

Tillman and Oregon bottoms (19 Dec 2026, owner's asking, the Aki's fix;
still DONOTREDO otherwise): both models (by 全斗焕) are four hull sections
(HP_Stern, two midbody, HP_Bow) and a tunnel stern: twin skegs at x +-5 down
to the keel, tunnels up to 4 m deep between them and a keel bar, fading out
forward to z ~-74 where the stern section meets the midbody (a step there).
Under water from z -92 to the stem each is one skin from `loftBottom`
(`aft: -92, aftBlend: 18, fair: 9, fineBow: 12`). `aftBlend` (new, off by
default): the sections are cut at `aft`, and at `aft` the skin is her own
section as drawn, tunnels, skegs and both sides, read across her bottom at
fixed distances out (`across`, so tunnel walls run straight); how far that
stands off the lofted skin is carried forward and dies away (a cosine) over
`aftBlend` metres. (Re-reading her own section at each station copied the
section join's step into the skin; starting among the tunnels, as the
Tillman's first loft at -99.5 did, filled them and left a slot open to her
insides.) `weldHalves` and `stationSeal` on both; NOT `pinUnder`: pinned, the
underwater faces took the hull budget and their masts' lattices and poles
came out dashed. Only HULL_B64, SURFACE and LINES changed (guns, mounts and
screws byte for byte as checked; upperworks shots match).

Nagato polish (21 Dec 2026, owner's asking; still DONOTREDO otherwise):
built unthinned (`decimate: false`, ~16 MB) with `cutAll` and `weldHalves`,
so her boot topping runs clean (bootcheck 0 off faces; a grey wedge and a
slit at z ~32 starboard before). The model leaves an undercut under her upper
casemates (z 6-32, |x| 8.6-10.9): a ledge whose underside slopes down and
out, read as a dark slot along her side. `skirtUndercut` in her script hangs
a two-sided upright plate from every edge of those faces down to the deck
(y 6.02). Each plate takes the node, group and paint of the nearest face that
is no gun's and no card's (`avoid`): taking a casemate's node pulled the
plates into the sec boxes and dropped five 14 cm seats to the deck, and a
card's node drew one as a black sheet. Her waterline strip aft (z -100 to
-92) stands 6 cm inside the plating under it, a flat slot at y 0.33 open
into her: `slots: [{ y: 0.33, gap: 0.3 }]`. `closeOpenings` (her script)
closes every small flat loop of open edges on her hull nodes (157: open
spar and pipe ends on her mainmast, her shafts' open ends; her bridge
windows and the yard's lightening holes are not loops of hers and stay).
Seats, guns and arcs are as checked (GUNS and MOUNTS byte for byte after
elevate-whole and `--tails`). A ray sweep from inside her (scratch script,
~200k rays) lets nothing out but rays from points on her open quarterdeck
and the three by her transom the old build let out too. `build/yard.html` takes `bg=rrggbb`,
`nosea=1` and `pick=px,py;...` (`window.__picks`: point, normal, mesh).

Iowa, Montana, Maine, Midway bottoms (22 Dec 2026, owner's asking; Maine
and Midway still DONOTREDO otherwise): their models' hull sections (the
Midway's bottom and side) don't meet under water. `build/seal-bottom.mjs`
(`sealBottom`, as or in a `reshape`; use it rather than `loftBottom` on a new
ship) lays one faired skin between `aft` and `fore`, read round from the
waterline's middle and laced corner to corner to her own plating at her
waterline and both ends; bilge keels', skegs' and shafts' open feet are let
into it. With it go `pinUnder`, `weldHalves`, `stationSeal` and kriss-hull's
new `edgeSeal: { y, tol, snap }` (or a list), which gives open plate edges each
other's corners on the packed centimetres, so no hairline is left.
`build/holes.html?ship=` looks for sky from cameras inside her
(`window.__holes`; `all=1` lists the cracks in `window.__cracks`): 0 on all
four, 100 to 3,000 pixels before. Only HULL_B64, SURFACE and LINES were taken
from the rebuilds (guns and mounts are as checked).

No code-built gun geometry: a tube laid behind every barrel (`gunRoots.js`,
Dec 2026) was taken out at the owner's asking; every gun is the model's own.

Weapons are her model's own, never code-built: a battery with no `piece`
is drawn by code, so a gun the model doesn't carry is taken off her class
(and her datasheet), not drawn. The Surcouf's turret is the model's gunhouse
cut free (`pivot`, `face`, and `faceTest` in kriss-hull's gun spec takes
barrels drawn as one piece with their gunhouse, face by face); only her
derrick and Besson are code.
The Agincourt is the game's own model now (`build/ships/agincourt.py`).

Check the whole length of her boot topping, her run aft above all:
`bootcheck` (a scan of her hull data for faces on her side in the band
that are not boot paint) found wedges three close shots had missed.

The recipe, per ship:

- Build script: `paints: SATSUMA_PAINTS`, `paint: inSatsuma(<her own paint>)`,
  `deckPaints: ['wood']` (build/kriss-paints.mjs). `inSatsuma` keeps her own
  scheme's choice of deck faces but planks only those on her weather deck
  (`onWeatherDeck`, off `f.deckY`, which kriss-hull measures: the top surface
  in the strip along her side, median of 7 m) and greys roofs.
- Render file: `paints: SATSUMA_GEAR` (satsumaLook.js), `look: 'satsuma',
  weathered: true, lift: false`.
- Game traces: the War Thunder models fly the game's stock flag, a flat
  388-face cloth (one per model so far); take it off with `removeFaces`
  (`PROBE='{"y":[3,80]}' PROBE_ANY=1 PROBE_MIN=100` and look for `388t`,
  thin one way). Aerials drawn as flat bands and their spreaders go too
  (`floaters: {}` takes what is left hanging).
- `hullTris: 150000`: at 50-60k small fittings came out crumpled. Packed,
  that is ~0.7 MB more a ship; the artifact (near its 256 MiB cap) will not
  hold every ship at this, the CDN and Render do.
- `mountTris: 8000` too: mountings thinned to 1-2k faces were crumpled.
- Waterline (kriss-hull `isShell`): a piece plated on outside her hull at the
  waterline (an armour belt) counts as her side, so it is cut along the paint
  lines; it used to take one paint per face, a red/grey sawtooth. Half-breadth
  is read per side (`hbSide`) and along every edge, not only at points.
- Centring: the build prints `OFF CENTRE ... shiftX n` when her hull's middle
  at the waterline is off x = 0 (the New Orleans was 1.11 m out, her cut boxes
  and seats with her); `CENTRE=1` lists it station by station. After a
  `shiftX`, copy the new seats from the build log into `ships.js`.
- Deck teak: `DECK_Y` reads her deck in the outer third of her deck-edge
  breadth (`DB`), above 1.5 m (`deckMin`), not above her sheer, and a run of
  stations standing over the deck both sides (hangar, bridge roof) takes the
  lower level. `DECKPROF=1` prints it. `wl2.sh`-style close shots of the
  waterline both sides, bow/mid/stern, are the check.
- Floating pieces: `floaters: {}` takes off whatever hangs clear of her
  (more than `near`, 0.5 m, from anything joined to her hull), then runs again
  after `remove`/`removeFaces` (`adrift(NOT_HERS)`), so what a removal left
  hanging (an aerial's insulators) goes too. `FLOATERS=1` lists both passes
  ("floating", "left adrift") and stops. Read the list: anything big there
  may be hers, drawn a hand off what carries it (the Repulse's director, 1322
  faces, stood clear of her spotting top's roof and went); `keep` boxes hold
  it.
- Her insides: War Thunder hulls carry the damage model's skeleton, a node of
  bulkheads, low decks and a keel plate. At her ends its bulkheads stand out
  through her plating (streaks down her side, across her boot topping: the
  Repulse's were 0.9 m proud at her bow). `innards: {}` (on every remade
  ship) takes off a node that is mostly such plates with ten or more
  bulkheads; `INNARDS=1` lists the candidates ("skeleton" is taken,
  "innards?" kept) and stops; `keep: [node]` spares one.
- Masts' rigging: `wireTubes: {}` on every remade ship. A model's stays
  and aerials are often flat ribbons, or wires painted on see-through
  `cards`, and either breaks into dashes hanging in the sky from most
  bearings (the Nagato's). `tubeWires` in kriss-hull draws every wire run
  again as a round tube along its own line and sag (`r` 2 cm at least,
  `max` 6 cm; a run that is no line, a spreader or frame, is kept), and a
  long narrow card that climbs or runs long and high (`high`, 18 m) comes
  off the card as a straight wire. Railings stay cards. `rigging.faces`
  (24) caps a wire run's faces; `CARDDUMP=1` lists card pieces. A wire run
  is found by its thinness off the line between its ends (sag allowed, a
  thirtieth of its length), not by its box, so slanting stays count.
  Models that draw stays as bars or crossed strips a hand across (the
  Repulse's) want `rigging: { across: 0.35, skin: 0.7 }`, `upright: true`
  for stays standing near upright, `faces: 64` for long aerials;
  `RIGDUMP=1` lists every candidate run's `across` and `skin/len`, and
  `TUBEDUMP=1` every tube's radius.
- Rigging drawn as flat strips: `remove` boxes with
  `nodes`, `minSize` (long runs) and `minRise` (runs that climb: stays,
  shrouds, lead-ins) take them, leaving the level yards; `wires: true` takes
  what the rigging pass had already claimed as wires in the box.
- A game-drawn catapult (`seaplaneFits.js`) cuts the model's own out with
  `cut` boxes: keep their floor over her deck, or the finer hull's deck goes
  too and the pedestal drops through her (the Cleveland's, 6.3 -> 6.8).
- Deck teak, again: a short run read well under her deck both sides (a well
  or hatch, the Algérie's quarterdeck) is filled at her deck's height. A
  ship whose own scheme paints decks only on hull pieces (`mnPaint`) gets
  `paint: inSatsuma((f) => (f.up && f.cy > 2 && !f.kind ? 'wood' : mnPaint(f)))`
  so `onWeatherDeck` decides. A shelter deck over most of her breadth
  amidships is a roof and stays grey, as on the Satsuma.
- `weldHalves: true` (kriss-hull): big faces are cut small by where their
  edges lie, not by their points' numbers. Without it, two plates meeting on
  points of their own (a texture seam) were cut on one side only, leaving a
  hairline crack along her side that rays got in by (the Ajax's quarter and
  bow). Opt-in, so finished ships build as they were; use it on new ones
  when her shell test finds holes.
- `bagsUp: true` (kriss-hull, on a gun spec or the whole cfg): the blast
  bags before a gun's face, and whole sleeves through it round a bore, go
  up with the barrels in her drawn mountings (before, only in a textured
  skin). Barrels that begin out at the bags' ends otherwise lifted clear of
  them when raised (the County's 8-inch by a metre). `bagR` sets how far
  off the bore a bag reaches (1.3 m). A scan of each mounting's barrels
  (their nearest point well ahead of the trunnion) found it on 26 remade
  ships; Session A's and Session B's (Brooklyn, Burke, Des Moines, Hagen,
  Lexington, Louisiana, Maryland, New Mexico, Scheer, Slava, Tillman) are
  all fixed, each checked raised 30 deg.
  A second pass (11 Dec 2026, the Tillman's 16-inch roots left in her
  gunhouse) lifts whole sleeves too: any run of faces lying within
  `max(0.12, 2.2 x barrel radius at its root)` of a bore and reaching out
  past the face (`BAGS=1` counts, `BAGDUMP=1` details). With `lathe` only
  the true barrels are turned round; bags and sleeves go up as drawn
  (lathed together they swelled into cones). Now on every ship a scan of
  raised mountings flagged (49), each checked raised 30 deg; not on the
  donotredo three, done since (below). Rebuilt for it, only the `GUNS` export was taken: a full
  rebuild changed some hulls (the Kongō's side grew dark wedges), so
  hulls and seats stay as they were checked.
  Bags' rims (12 Dec 2026, the Yamato's 15.5 cm): a cone of canvas off a
  sloped face has its lower rim behind the face line, and raised it tore,
  a fan of faces left hanging. With `bagsUp` a run joined to a bag goes
  up whole when it lies within `bagR` of a bore and no more than `bagBack`
  (0.8 m) behind the face; and a face welded into the gunhouse mesh goes
  up alone when it lies round one bore, reaches 0.3 m past the face and
  runs along the bore (`bagAlong`, |n.z| under 0.6). The Yamato's 15.5 cm
  take `bagBack: 1.3`, the Satsuma2's (drawn bigger) 1.5. The Yamato,
  Shikishima and Satsuma2 were rebuilt for it, guns only: their hulls and
  skins' hull groups are the old ones (`main`/`sec` skin groups spliced
  in). Then (12 Dec 2026) every other ship a scan found rim faces on (35:
  Ajax, Akizuki, Aoba, Arkhangelsk, Borgia, Brooklyn, Burke, County,
  Dunkerque, Essex, Guangzhou, Hagen, Indianapolis, Iowa, Montana,
  Kongō, Lexington, Maryland, Musashi, Nagato, Oregon,
  Richelieu, Roma, Scheer, Sovremenny, Surcouf,
  Ticonderoga, Tillman, Warspite; Essex and Indianapolis given `bagsUp`)
  was rebuilt the same way, guns only, and each kind looked at raised 30
  deg beside the old. `bagRims: false` on a gun spec turns the rule off
  where it took a plate that stays (the G3's 4.7-inch shield top, the
  Scheer's Bofors shield); the Soldati keeps her old guns (it lifted a
  plate under her barrels). More cut options: `per: { i: {...} }` overrides a gun spec for mounting i; `faceFirst` takes the given face before barrels are picked; `faceFromRoot: d` sets the face d metres behind the barrels' root (seat frames that differ); `slopedFace.centroid` judges a face by its middle. A superfiring turret's box reaching over the one below takes that one's sleeves or roof hoods (the Algérie's No.3 took No.4's sleeves, which stayed level as No.4's barrels rose; No.2 took No.1's hood tips into its guns): give the box a `not`. `bagReach` now also limits the per-face bag rule.
  More gun-spec options (12 Dec 2026, barrels and sleeves that parted):
  `faces: [z]` pins a face read off a sleeve's end (the Roma's No.1 read
  11.4 m); `inside` sets the trunnion behind the face (negative: before
  it); `slopedFace: { dz, k, r, gap }` for a sloped gunhouse face whose
  bloomers are welded into it (the Iowa's and Montana's 16-inch); `bagReach`
  stops bag rules taking deck fittings far out under the muzzles (the
  Ise's and Owari's); `lathe.floor` keeps a lathed barrel no thinner than
  its muzzle (the Iowa's 5"/38s came out spiked); `bagsUp: false` on a
  kind whose drum or shield was taken for a sleeve (the Agincourt's 6-inch
  and 3-inch, the Scheer's Bofors); `cradle: [box]` (trunnion frame) puts
  a receiver and ammunition box in the elevating part, its yoke and base
  left training (the Burke's Mk 38). The Nagato's after turrets' barrel
  strips were her hull's node 101 (now in `MAIN`); the Revenge's A and B
  boxes leave deck plates to her hull (`not`, pivots pinned); the Lion's
  B box takes her muzzles' node 70. `drawAs: { i: j }` draws mounting i as mounting j's cut
  where i's barrels are welded into its gunhouse (the Nevada's No.2 as No.3).
  `sinks: [m, ...]` on a gun spec sets mounting i that many metres lower than the model stands it (the Hipper's Vierlinge, on platforms drawn only as the frame round their floor, stood 0.33 m over her deck).
  A barrel `test` wants a least width too: thin handrails along a turret's
  sides are as long as barrels (the Pensacola's).
- Torpedo tube banks: kriss-hull puts each tube's mouth at the fore end of
  the longest run along its lane; `mouth: 'fore'` on a tubes gun spec takes
  the bank's fore end instead (the old Takao's tubes were drawn in lengths and
  the run ended mid-tube). A bank whose mouths differ from her battery's
  `reach` carries its own (the old Takao's after banks, inside her hull, 3.0).
- `heightmap(..., { minWidth: 0.25 })` in kriss-hull: kept whole, aerials
  had light guns seated on them in the sky.
- Standards (and any ship with bulges): her deck was read off the top of her
  bulges (2.5-3.5 m), so the teak came out grey: `deckRuns: [{ z: [from, to],
  y }]` (kriss-hull) gives her deck by hand over a run of stations. Same for a
  run read off a catapult's rails (the San Martín's quarterdeck). Look at
  `DECKPROF=1` for every ship: a step that isn't her forecastle's break is a
  ledge.
- `mirrorBox: [box]` (kriss-hull) copies a box of her hull across her
  centreline; `armour.lining` (krissShip.js) lines an open bulge inside in
  her plating's colour (the Tennessee's model has holes in her port bulge).
- A model whose bottom halves don't meet on her centreline (the Tennessee's)
  had her keel read from her upperworks and her insides drawn 25 m up; the
  keel in `measureLines` (sculpt-parts.mjs) now falls back to her plating.
- Armour decks (`armour.deck` in her render file) were set for the old
  models and stuck up through the new weather decks; check each against her
  deck (lowered on Nevada, Maine, Kirov, San Martín, Puerto Rico, Nakhimov).
- Guns borrowed off another ship (`borrowGuns`/`plantGuns`) bring the donor's
  colours; pass `{ paint: [light, dark] }` (as her palette stores them:
  `[[0x25,0x27,0x2c],[0x13,0x14,0x17]]` for SATSUMA_GEAR) to repaint them.
- Japanese carriers (Session A's) wear `ijnPaint` for the boot topping and
  `inSatsuma(ijnPaint, { deck: () => false })`; their flight deck is planked
  in the Satsuma's teak (`paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }`).
  Their lowered radio masts, boats in side recesses and the struts under a
  flight deck's overhang read as floaters (the model's deck is taken off for
  carrier.js's): `floaters: { keep }`. Guns the model draws as sticks (the
  Akagi's and Sōryū's) are another ship's, repainted (`borrowGuns(..., { paint })`).
  The second floaters pass (after the model's flight deck is taken up)
  counts a run whose foot is within `near` of her deck, inside its outline,
  as standing on carrier.js's deck (`onFlightDeck` in kriss-hull). What
  stands higher on structure the runway carve takes (the Implacable's tubs
  forward of her island) still needs `keep`. Other navies' carriers: own
  paint in `inSatsuma(..., { deck: () => false })`; planked flight decks
  (Béarn, Aquila) take `flightDeck: 0x736c66`, armoured British ones keep
  `0x55595c`.
- A post-war ship (the Nakhimov) keeps steel decks:
  `inSatsuma(paint, { deck: () => false })`. So do the carriers: their
  flight deck is carrier.js's own (deck blue on the Satsuma's planks), and
  `carrier()` takes `look`, `weathered` and `lift` as krissShip does.
- Two weather decks at one station (the Arkhangelsk's forecastle deck and,
  outboard of it at her casemates, her upper deck): pass
  `inSatsuma(paint, { deck: (f) => onWeatherDeck(f) || <near either height> })`.
- `floaters: {}` also takes real pieces the model stands a hair clear of
  what carries them (the Stalingrad's No.3 turret, the Nakhimov's director,
  boats and cranes). Read the build's "floating" lines; anything big or
  matched port and starboard goes in `floaters: { keep: [box] }`.
- Don't `drop` a War Thunder flag by node name: Sketchfab names repeat
  ("Object_3" three times) and it takes other pieces with it. Use
  `removeFaces: [{ node: n, ...box }]` off the probe's `388t` line.
- Submarines keep their own paint (Measure 9 black, U-boat greys) on the
  Satsuma's maps (`look: 'satsuma', weathered: true`); the black boats
  have `lift: false`, else the game's dark-ship lightening turned them a
  pale grey-green.
- Check: `build/shot.html` takes `train=deg&elev=deg` (every mounting trained
  and raised) and lists mountings in `window.__mounts` with how far each
  carries its weight off its pivot. Run her yard check and
  `surveyedArcsHold` (`ONLY='<Name>' npm test`). Look at the trained shot
  closely: a mounting's box can take a piece of her (a brace under a
  platform, the Shimakaze's No.2 tubes) that then swings out over her side;
  `not` boxes leave it to her hull. The Tone's flak arc failure
  was two starboard 25 mm stowed outside their arcs (fixed in ships.js).

## De Ruyter (22 Dec 2026, owner's asking)

- HNLMS De Ruyter (`deruyter`, nation `ned`, the Netherlands' first ship) is
  cut from the model made for the game,
  `assets/models/HNLMS_De_Ruyter_1935-high-quality-compressed.glb`, by
  `build/prepare-deruyter-hull.mjs`, in the Satsuma's paints and look. Her
  script sets the model's size and trim itself (`trueSize`: the leaning ensign
  staff made her read long) and takes off her flags, the model's own screws and (owner's asking) her bower
  anchors with their recesses (`weighAnchors`).
- Her two gigs abreast Y turret, their davits and chocks are off (24 Dec 2026, owner's asking):
  Y trains 142 deg either side of astern, where he had 94.
- `lifts: { nodes, trunnion: [y, z], pitch }` on a kriss-hull gun spec: those
  nodes are what elevates, for a model that keeps its barrels as pieces of
  their own. A third number in a `pivots` entry is the height the mounting
  stands at. Her four mounted 0.5 in are split the usual way.
- Her screws are 1.3 m in radius: her plating is 1.4 m from the shaft (the
  model's 2 m ones cut into her; owner's asking). A test holds them clear.
- Her Fokker C.XI-W (`cxiw`) is one of the Blender seaplanes (see The aircraft
  kit); the one drawn off this file is gone.
- No radar, sonar, tubes or secondary battery, as she was.

## Escort carriers Casablanca and Bogue, and the mark (23 Dec 2026, owner's asking)

- `casablanca` (CVE-55) and `bogue` (CVE-9) are models made for the game in Blender:
  `build/cve/` (README there: how to build them, what is measured, what is worked
  out), cut by `build/prepare-{casablanca,bogue}-hull.mjs`, drawn by carrier.js.
  Unthinned (~400,000 triangles drawn, fewer than the Ranger). Nothing stands on the
  flight deck in the model: whatever is over it inside its outline is carved off
  (the island stands outboard of its edge).
- Each mounting's seat and trunnions are on its node in the .glb. After moving a gun:
  copy seats into ships.js, survey arcs, hitboxes.
- `hangar.open: true` (carrier.js) cuts the hangar's deckhead away under the lifts, so
  they are seen going right down. Other carriers keep their lid.
- 24 Dec 2026, the owner's "interior sticking out" at the Casablanca's front: both ships' shells came out of
  Blender wound inside out (`faceOut` in `build/cve/prepare.mjs` turns them), and hairlines ran along every
  Blender ship's waterline and station cuts (`edgeSeal` in both `prepare.mjs`, only up to 3.5 m: over the
  whole of her it takes minutes). `hangar.under` keeps bulkheads below a deck lower than the hangar's
  floor, and lift trunks stop under the flight deck (`TRUNK_HEAD`, `hangar.trunkHead`): level with it they flickered through.
- The Nevada's stern crane is stowed out over her quarter (`stern_crane` in nevada.py): laid forward its jib
  went through her scout's tail. After giving a ship made in Blender a crane or a catapult run `catapult-audit.mjs`.
- `prepare-hitboxes.mjs` writes one file: give it every ship in one run, never two runs at once.
- `build/brand.mjs` marks a model as the game's own **in its files only** (the
  owner: never to be seen on her): .glb metadata, hull data header, `BRAND` export and
  tail bytes, `userData.brand`. `brand: true` in a kriss-hull config does it for the
  data; run it by hand on a new .glb. On these two and the De Ruyter; a test asks.
- `build/file-mesh.mjs` files a mesh in blocks for raycasts (same answers):
  `survey-arcs.mjs` takes ~6 s a gun with it, where it took minutes.

## Catapults (21 Dec 2026, owner's asking)

- Every catapult the game draws (`fitSeaplanes`, render/seaplaneFit.js) is
  the game's own Kure Type 2 No.5 (`build/ships/catapult.py`: girder, turntable
  and car), filed by `node build/prepare-catapult.mjs` into
  `render/catapultModel.data.js`, fitted by `render/catapultModel.js`
  (girder stretched to the fit's `back`/`front`, squashed by `deep` to clear
  the deck; turntable on the pivot, a pedestal down to the deck under it).
  Fits with `draw: false` keep the model's own girder (they were good) and
  only take its car. The Satsuma and Satsuma2 (donotredo) keep the
  old box girder (`legacy: true`). Until 26 Dec 2026 it was the old Kongō model's.
- `deep` is baked into each fit (reading it at load cost seconds): after
  moving a fit, read it again with `girderDepth` (exported) and write it in.
- The plane is seated by contact: `restOnCar` drops her onto the car's top
  (a height grid); a twin-float plane's floats get the car's arms spread
  under them (`floatSpread`).

## Fleet scan (Dec 2026, owner's asking: every ship checked before release)

- Every ship but the donotredo three was scanned from outside and inside, and
  mended **in her hull data** (`<name>Hull.data.js`), not in her build script:
  holes plated, insides held in, stray and floating bits seated or dropped,
  every mounting turned to look down its barrels and pivot on its ring, every
  light gun's barrels made to lift. **Rebuilding a hull from its script loses
  this**: run the tools below on her again, and compare with git first.
- **Sixty-six ships are being given new models by another session** (24 Dec 2026,
  owner's word) and are not to be scanned or mended here. What the scan had mended
  on them was put back to the live game's (their classes, hulls, arcs and hit
  shapes); it is in the history before `1f6171ce`. A note below about one of them
  tells of that work: look at the ship before trusting it.
- Tools, in order: `heal-hull` (cracks), `patch-hull` (what a scan saw
  through), `restick`, `strays`, `barrels-left`, `round-wires`/`slim-wires`,
  `afloat`, `seat-fittings`; for guns `regun`/`reaim` (their jobs are kept in
  `build/regun-jobs.json`, `build/reaim-jobs.json`), `mend-gun`, `reseat`,
  `lift-cut`, `close-gap`, `settle-feet`, `muzzle-ends`, `thin-barrels`,
  `knit-seams` (a plate torn between gun and hull goes whole to one),
  then `class-sync` (ships.js follows the model's seats and
  barrel counts), `muzzle-reach`, `tube-class`, `hide-insides`
  (`render/insideGaps.js`) and `prepare-hitboxes`. Each says how at its head.
- Checks: `node build/deepscan.mjs <dir> [k/n] [ship]` (`in` her insides seen
  from outside, `sky` daylight seen from inside, `cull` plates facing the
  wrong way, `deep` steel seen well inside her); `gunlook.mjs` (a gun: blue
  trains, green lifts, grey is hull, red muzzles), `looks.mjs` (lit shots),
  `ring-audit`, `bore-audit`, `seams-audit`, `stuck-audit`, `muzzle-audit`.
- `build/ring-seats.json` holds the seats moved, read by kriss-hull.
- `refine-parts` puts back what thinning folded (the Hood's conning tower, 150
  or so runs a ship on the worst): build the ship with `FINE=1` (kriss-hull
  then thins no big mesh) in another worktree, and only the pieces standing a
  hand or more off that build are swapped in.
- `restore-lost` puts back whole small parts thinning ate (a mast's lattice, a
  funnel's pipes), off the same `FINE=1` build; rigging stays off. A piece
  welded to her main deck is one run with it and past `refine-parts`: swap it
  by its box (the Missouri's after deckhouse was). The Missouri, Soyuz,
  Nimitz, Ford and CdG have their own thinning, done the same way.
- Deck paint: `deck-sheets` (what is teak and what is steel, by sheet;
  `FIX=down`), `deck-paint`/`paint-deck`, `deck-edge`, `recolour` (one paint to
  another in a box), `one-paint` (a dome in two paints made one), `wall-greys`
  (a flat wall in several greys), `face-normals` (shading that does not go with
  a plate). Holes: `deck-holes`, `plate-hole` (its corners given), `cut-well`
  (what stands in a carrier's lift well). `refine-parts` carries new paint.
- **Insides are left off only where they are a fault** (24 Dec 2026, owner's asking:
  "don't let it strip too much ... I still want detail"). `clipToPlating` takes what
  stands out through her plating, and slabs plainly seen through an opening
  (`VIEW` in hide-insides). It had taken ten times that: a carrier's flight deck is
  laid after her insides (`open` in `behindPlating`), and half a metre round every
  sight was blanked. `prune-gaps.mjs` gives back what no eye could reach. A bridge
  fitted in its measured room (`ownRoom`) is never clipped, and an open one is seen
  with its gear; only a modern ship's with no roof is (the Guangzhou's).
  Its grid (`laid`) smooths over a slope, never over a step (`STEP`), and a line
  with one plate on it still has a bottom: read as none, carriers lost all that
  lay under their lifts (the Hornet 2,300 m2). After a change there, count what is
  cut on every ship; an id the game does not know (`midway` for `midwaycv`)
  builds a made-up hull and says nothing.
- `render/insideGaps.js` is filled: the cells where an opening of the model's
  own (a gallery, a casemate, a lattice, free-flooding holes) lets her insides
  be seen, and nothing of her insides is drawn there. After moving an inside
  or an opening run `deepscan` and `hide-insides` on her again. Small fittings
  (wheel, binnacle, chart table) go whole, the bridge set as one
  (`clipToPlating` in interior.js).
- carrier.js `hangarHalf` reads her side past the model's own girders and lift
  trunks (`own`): the Ranger's and Wasp's after wells had a bulkhead down the
  middle.
- An armour deck (`armour.deck`) above her weather deck lies on her planking as
  a grey sheet (the Wichita's, 5.8 for 5.3).
- California (23 Dec 2026): `unfight` (kriss-hull) lifted a plate 2 cm for
  every face it lay on, so the bare backs of her planked decks (the model's
  default material, one sheet over 145 faces) went up to 2.9 m: a grey sheet
  hung over her starboard forecastle, through No.1, and her port deck was grey
  over its teak. One lift a plate now; the backs lying on planking are out of
  her data, every other plate is back at 2 cm. Her bulges' missing top plates
  are in her data and the `lining` that hid them is gone from tennessee.js.
- Scharnhorst (23 Dec 2026, owner's asking): rigged, which replaces the 13 Dec
  "no rigging" on her. Her own model (25 Dec) carries its rigging. `build/rig-ship.mjs`
  strings a ship's stays as 2.5 cm round wires, each end on steel.
- `restore-lost` leaves out dense specks (`DENSE`: insulators, chain links).
- `add-post` stands a post the model leaves out: the King George V's and the
  Lion's lower mainmasts (their topmasts hung in the air), the Nagato's.
  `drop-bits` also moves a run (three more numbers); `mend-gun` takes `runs`.
- Torpedo banks: a tube's mouth is its spoon end, away from the breech gear.
  Fourteen ships' banks fired from their breeches until they were turned.
  A turned bank lies stowed (`rest`) as the model has it, often outside its arc.
- Barrel counts follow the model. Guns borrowed where the model draws none:
  Mogami and Yodo (B-65), Frithjof and Hagen (Hildebrand's quad), Beowulf
  (Hipper's 3.7 cm twin). Things taken for guns (searchlights, directors,
  rafts, the Kitakami's telescopes) were given back to the hull.
- Railings, nets and gratings a model paints on see-through strips were built
  as solid steel bands on some forty ships. `AUTOCARDS=1 FINE=1 CARDOUT=<json>`
  on a prepare script builds the ship with them as `CARDS`, and
  `build/cut-cards.mjs` puts them into a hull already mended by hand: the solid
  strips off, plain lines strung as 2 cm wires (`lines`), the rest cut out by
  the picture's own alpha (white, none of the game's paint), and the rail's
  posts back. `render/cards.js` draws them, for krissShip and carrier.js alike.
- `teak-bits` paints planking off lids, slats, capstans and narrow strakes;
  `wall-feet` carries a wall that stops short of the deck down to it (the
  Hannover); `rig-ship` strings a list of lines as wires (the Scharnhorst).
- `paintline` reads the outermost paint along her side at set heights and lists
  stretches in the wrong paint (`FIX=1 LINES=0,0.6` cuts the plates along the
  lines and repaints): fifteen ships' ragged boot toppings were mended by it.
- `deck-lip` runs a deck's inner edges on to the walls that stand on it: the
  Hannover's decks stopped a hand short of her deckhouses all round.
- The Implacable's hangar floor is at 7.65: at 8.0 her stowed aircraft's
  airscrews stood up through her runway.
- Guns, second pass: `off-centre` (barrels to one side of the pivot),
  `left-housing` (a dome or foot left in the hull), `roof-audit` (fittings that
  must turn with their turret), `barbette-round`/`round-drum` (a crushed ring
  made a plain round drum), `sound-barrels`/`bore-round`/`bore-gaps`/`true-bore`
  (barrels crushed in the model), `tub-audit`, `raise-bulwark` (a crushed tub's
  bulwark put up again along its outline) and `chord-plates` (plates folded
  across a tub; `LOOSE=1` by the number of the gun, look after). After a seat
  moves: copy her data first, then `SINCE=<dir> node build/reseat.mjs`.
- Crushed barrels, tubs and gun blocks on the Enterprise, Iowa, Montana,
  Tillman and Oregon are in their `maximum`/`balanced-compressed`
  uploads, not our thinning; a `high-quality-compressed` export would give them
  back. Borrowed meanwhile: the Tillman's and Oregon's Bofors are the Alaska's
  quads, the Iowa's and Montana's 5"/38 tubes the Tillman's, the Aoba's tubes the
  Furutaka's, some of the Scharnhorst's the Bismarck's and Scheer's.
- The Enterprise's Oerlikons are one sound cut of her own, thirty-one of them
  (one more than before: the model draws it). The Roma's twelve 90 mm carry their
  domes and stand on round platforms.
- The Missouri's steel decks and turret roofs are one grey a sheet; what lay on
  Turret I's roof (the model's number) is off, and his two hatch caps are in the
  gunhouse, so all three turrets carry them.
- After closing cracks near a stern run `stern-audit` and compare with git: the
  welds had joined the County's and Implacable's rudders to the hull (parted
  again in their data) and brought the Pensacola's and Scharnhorst's old blades
  back beside the new screws.
- The game's grey aeroplanes and flags the models carried are off (the
  Nevada's, Missouri's drones, Lion, Warspite, California); the Nagato keeps her
  own grey seaplane.
- Carriers: `ends` and `lap` in carrier.js close a flight deck's round-downs on
  to her plating; lifts lowered by design read as openings in `deepscan`.
- Tubs crushed or missing in the uploads are put up again round their own outline
  (`raise-bulwark`: Akagi, Taihō, Sōryū, Nagato, Enterprise among them) and light
  guns that hung in the air have a floor (Hornet, Implacable, Sōryū). After moving a
  gun: `GAP=0.35 node build/seat-audit.mjs`. `mirror-gun.mjs <ship> <kind> <from>
  <to>` makes one mounting its twin's mirror (the Warspite's No.7 6-inch had
  slipped a metre into her casemate wall).
- **Every ship's arcs are surveyed now** (24 Dec 2026): before, about 3,500 of 4,800
  guns trained through her steel or fired into her, or had an arc nobody had
  measured. `survey-arcs.mjs` takes seconds a ship (`ray-tree.mjs`), so run it
  again whenever a gun or what stands round it moves. `INNER` for casemates and
  close shields, `FREE` for one stowed against steel, `AACEIL=70` for light guns
  in tubs. The Montana's, Scheer's, Graf Spee's, Owari's and Yumihari's are in
  `shared/surveyedArcs.js`, as their mountings are worked out off another ship's.
  A gun's sector is also raised where its sight (`eyeOffsets`, game.js), not its
  barrel, would look into her own steel.
- **Patches strung between corners** (`heal-hull`, `patch-hull`) had left slanted
  slivers across open spaces: boat cradles, cranes, galleries, deck breaks. After
  patching a ship, compare every face that is on neither the git version's nor the
  `FINE=1` build's surface, by eye; close a floor with one flat plate
  (`plate-hole`).
- `deck-spikes`: a carrier's runway outline (`DECK.port`, `stbd`) read a gun's
  barrel or a post as deck, and the runway stood out over the gun as a dark
  triangle on fifteen carriers. Run it on a new or rebuilt carrier.
- `free-gun` cuts a gun the model draws as scenery out of the hull as a mounting.
  The Kitakami's two twin 25 mm, beside her fore funnel, are that (the Aoba's cut,
  in her own tubs); what she had for guns before were telescopes.
- The San Martín's "twin Oerlikons" were gun directors; she has Bofors only.
- The Implacable, Lexington and Sōryū stand 0.3-0.9 m off their
  centreline, hull, deck and guns together. Left so.
- A turret starts a battle at its `rest` (it started at the middle of its arc).
- krissShip's cards are cloned per ship: shared, one ship's hits cut the other's.
- Left as they were: about 330 guns the models draw that are not in the
  ships' batteries (scenery), and main or secondary turrets whose model has
  another number of barrels than the class: Sevastopol, Condé, Napoli,
  Lorraine, Ushakov.

### Every ship's catapult works, and nothing is in its way (24 Dec 2026, owner's asking)

- 79 ships fly scouts off a catapult: every ship whose model draws one. None on the model, so none
  given: the County, Kirov, Leviathan, Dido, Atlanta, Yubari, Tenryu, Kitakami, Ticonderoga, Chapayev, Conde,
  Trento, Hood, Rodney, Revenge, Vanguard, Agincourt, Andrea Doria, Arkhangelsk,
  Ushakov, Nakhimov, Stalingrad, Amagi, Tosa, Maine, Missouri and Oregon (and destroyers and smaller).
- A fit goes in `seaplaneFits.js` (all keys are told at the head of `seaplaneFit.js`), her aircraft and
  `run` in `FITTED_SCOUTS` (shared/ships.js) unless her class has `planes` of its own. It stands on **the
  model's own turntable**: read its middle off a plan view, not off her centreline.
- `draw: false` (the model's girder carries the car): `at` is the middle and the top of **its rails**, and
  `gauge` how far apart they are; the car is drawn that broad. `high` makes the car lower or taller (a deck
  over the scout's fin, a trough's edges). Eleven of them had stood beside or over their rails, the
  Hildebrand's by 1.8 m; a test looks under every shoe.
- The car stands under each scout's weight (`WEIGHT`), and only what is above its shoes spreads out to a
  twin-float scout's floats.
- `on: n` stands a catapult on main turret n's roof (the Texas): it trains with the turret.
- What was in the way is cut from the drawn ship by `render/seaplaneCuts.js`, **written by**
  `node build/catapult-clear.mjs [ids]` off `CLEAR` in `build/catapult-clear-config.mjs` (`take`, `keep`).
  Her hull data is not touched, so it goes for the donotredo ships too. It flies each scout off, takes what
  she meets, and what that leaves hanging. A boom goes with its lifts and falls.
- `node build/catapult-audit.mjs [ids]` flies every scout off over her ship's plating and lists what it
  comes within 3 cm of; four tests do the same. `RUN=1` prints where the shot leaves her, for `run`.
- `build/catshot.html?ship=&nofit=1&grid=1` (static server on :8765), then `__top`, `__side`, `__eye`.
- The girder's own swing is held clear too, underside and all (owner's asking: railings go if they
  are in its way): the audit lets it touch only what is under its turntable. Low deck strips are cleared
  by a shallower girder (`deep`), railings are cut; `part` in `CLEAR` takes just the lengths of a long
  wire that lie in a box, so none is left hanging.
- **After moving a fit**: clear, audit, `run`, `deep`, then hitboxes.

## Models

Most ship and aircraft models are the owner's Creative Commons (attribution)
models, credited on the Credits screen. Add a credit there for any new one. Every
aeroplane is the game's own (`build/airkit/`, `build/suisei/`); the
procedural lofts in `client/js/render/planekit.js` stand in until a heavy has
loaded. People and coast guns are the game's own too; Monster One is not, and is credited.
The G4M Betty (made with Meshy) is out of the game for now, in `ToBeAdded/`.
Where a model's
hull sections butt without meeting, `render/seams.js` closes the slit with a
bulkhead at the station.
The Iowa, the Montana, the Louisiana, the Puerto Rico, the Nevada, the Wichita, the
North Carolina, the Enterprise, the Wasp, the Ranger, the Balao, the Algérie, the Béarn, the Nagato, the Fuso, the Musashi, the Yukikaze, the Akizuki, the Matsu, the Furutaka, the Aoba, the Tone, the Suzuya, the Mogami, the Yodo, the Takao, the Maya, the Mutsu, the Kongo, the Amagi, the Yumihari, the Tosa, the Ise, the Hyuga, the Owari, the Aki, the B-65, the Agano, the Yūgumo, the Shimakaze, the Fubuki, the Samidare, the Kitakami, the Tenryū, the Yūbari, the Hōshō, the Sōryū, the Shōkaku, the Taihō, the Massachusetts, the Alaska, the Cleveland, the Brooklyn, the Des Moines, the Indianapolis, the Maryland, the California, the Pennsylvania, the New Mexico, the Texas, the Maine, the Gato, the Hornet, the Essex, the Lexington, the Midway, the Evarts, the Higgins, the LCM, the PT boat, the Liberty Ship, the Victory Ship, the Tillman, the Oregon, the Missouri, the Ticonderoga, the Arleigh Burke, the Nimitz, the Gerald R. Ford, the Admiral Graf Spee, the Admiral Scheer, the Admiral Hipper, the Beowulf, the Frithjof, the Graf Zeppelin, the Hagen, the Hildebrand, the Z1, the Z-57, the Type VIIC, the Type VIIC/41, the Agincourt, the Revenge, the Implacable, the County, the Ajax, the Dido, the Tribal, the H-class, the U-class III, the Ōyodo, the Akagi, the Ryujo, the Shinano, the Roma, the Trento, the Napoli, the Andrea Doria, the Cesare Borgia, the Aquila, the Morosini, the San Martín, the Chapayev, the Sevastopol, the Arkhangelsk, the Kuznetsov, the Soldati, the Kirov, the Surcouf and the Sovetsky Soyuz are the game's own models (`build/ships/`).
The Montana is off the Navy's 1941 general arrangement of her class: her side leans in to
the foot of her belt over a blister, both folds held sharp end to end by `knots` in
`hullform.py`'s `Form`; her main-deck quads stand where that sheet pencils them; her
Oerlikons, which it leaves out, as the Iowas had theirs.
The Louisiana (`louisiana.py`) is her sister BB-71 as the end of the 1940s might have finished
her: it loads its own copy of `montana.py` and puts what is hers over it (twin turrets and
their barbettes, shielded 3-inch twins for the quads, the closed bridge, Mk 56 directors, the
later radars, a tripod mainmast), so a change to the Montana's hull or decks is hers as well.
The Puerto Rico (`puertorico.py`) is the General Board's preliminary design CA2-D of January 1940,
the twelve 12-inch cruiser drawn before the Alaskas: 263.8 m by 31.9, bigger than the Alaska whose
hull she had before; she no longer takes any gun of the Alaska's.
The Nevada (`nevada.py`) is her rebuilding of 1942 as she stood in 1944, off the Navy's booklet of
general plans: her hull lofted to her main deck, her forecastle's side and deck set on it as a
piece of their own (`foreside`, with the two steps where her casemates were), so what stands on
her forecastle asks `UD` for its deck and what stands abaft the break asks `MD`.
The Wichita (`wichita.py`) has the Brooklyns' hull, lofted off the Phoenix's booklet of plans; no plan
of her own upperworks is to be had, so they stand by her photographs of 1940 to 1944 (its docstring
says which), and she carries both her sorts of 5-inch in `sec` (`s38e` shut in, `s38o` open).
The North Carolina (`northcarolina.py`) is off the Navy's 1937 profile of her class and the yard's
photographs of September 1944; no body plan of her is to be had, so her sections are the Montana's
taken in to her own keel, belt and deck. Her fifteenth quad stands on No.3's roof and goes round with it.
The Enterprise (`enterprise.py`) is drawn where she stands in the game, her middle that of her flight
deck: `asMade` keeps her there. `carrier.js` lays her planking over the outline of her `Flight_Deck`
piece alone (`carrier.deck`), and a lift with `well: true` runs in a well through her deck though it
stands off her centreline (her middle one). Her island's places are feet from its own middle line (`I`).
The Wasp (`wasp.py`) is drawn the same way; her two sides differ (`L.on(sg)`, `W(sg, f)`), so nothing
of hers may be mirrored blindly. `ends.lap` carries the planking on under a deck's rolled-down ends.
The Ranger (`ranger.py`) has three lifts in wells, the two amidships hard against her hangar's side (`hangar.inset`); her
funnels stand up through steps in her flight deck's edge, and all of her outboard of her walls hangs off `W(sg, f)`.
The Balao (`balao.py`) is a submarine: `balao_lines.py` writes her side out as a function of height and place, her casing over her
round hull. Her sides are in the Satsuma's greys and her deck near black (`mats` in `prepare.mjs` gives a material a paint of its
own); `edgeSeal` stops at y 1.2, short of her planking, or cutting her takes minutes. Her periscopes rise out of her two shears.
The Algérie (`algerie.py`, `algerie_up.py`, `algerie_lines.py`; 2 Jan 2027) is laid out over the owner's five pictures: closed bridge in two
tiers (`F1`, `F2`) before an oval tower, one funnel under a slanted hood, her red forecastle deck painted into the hull itself (`steel_deck`). Her catapult's
girder is her own (`catapult()`, `own` in her fit). What stands in `algerie.py` from `core()` on is her old upperworks: eleven other ships borrow from it.
`FACE_BACKS` in a ship's script turns glass and black linings that show their backs (`faceout.backs`); `FACE_SKIP` names parts `faceout.each` leaves alone.
The Béarn (`bearn.py`) is measured off the photograph of her at Le Havre in July 1928 and her side in 1935, by her published
sizes; her flight deck is level amidships and slopes 4.5 degrees down to each end (`FDY(z)`, and `carrier.profile` in
`prepare-bearn-hull.mjs`: keep the two the same). Her side is carried up over her upper deck by `W(z)`, and her island stands out
to starboard on the chamber `cham(f, y)`. She carries eight 155 mm, as she did; the model she had before had six.
The Nagato (`nagato.py`, her guns and gear in `ijn.py`) is measured off the US Navy's plate of her class: her shell stops at the
ledge over her bulge (`Broken`), her two rows of casemates stand inboard of it along `W1` and `W2`, one bay to a gun, and the decks
over them (`D1E`, `D2E`) reach out over each gun's drum. Every platform of her tower is a `flat()`. What is told of the old model
of her elsewhere in this file is history.
The Fuso (`fuso.py`) is built the same way, with one row of casemates.
The Musashi (`musashi.py`) has openings cut in her sides aft for her boats (`recess_cut`), boxed in behind.
The Admiral Nakhimov (1 Jan 2027) is drawn over the owner's four pictures, her plating bare like the Ushakov's. Her hatches
(`nakhimov` in hatches.js) cut her own lids: **move a lid in `nakhimov_up.py` (`GRAN`, `S300`) and its tube in her class moves**. `NAKH_LID` is a
Granit lid's outline. Her lowest point is her sonar's bulb (`draught: 10.5` in her prepare script), not her keel (9.1).
The Slava (1 Jan 2027) goes the same way: **move a tube, drum or Osa well in `slava_up.py` and its row in her class and in hatches.js moves**.
The Sovremenny (1 Jan 2027) too: her Moskit mouths, Uragan arms (`RZ`, `ARMS` in hatches.js) and waist tubes (`FISH`) are in `sovremenny_up.py`; `draught: 8.25` is her sonar's bulb. All four of her AK-630s bear dead ahead (the after pair
stand out at her side), so "a ship brings less to bear ahead...", which failed on the Burke before, now stops at her first.
The Admiral Ushakov (1 Jan 2027; a **battleship**, nine 406 mm) is drawn over the owner's three pictures, and the Stalingrad (a **battlecruiser**, nine 305 mm) over
another: for some hours that day the first went under the second's name. The Stalingrad takes her light guns, underwater gear and helpers from `ushakov*.py`, so a change there is hers as well. **Her plating is bare, at the owner's word** ("remove the extra
crevices and added texture"): no `FIT`, no seams, pipes or stiffeners the pictures do not show, and `weathered: false`. Ships after her go the same way.
`WEAR=.15` with `MOOD=2` shows a model that clean in Blender.
The Richelieu, the Dunkerque, the Lorraine and the Condé (1 Jan 2027; the Condé has twelve 240 mm) are drawn over the owner's pictures (the Lorraine 252 x 35 m with nine 340 mm, and a catapult for the picture's helicopter deck, his word). A bridge must be hollow: a loft with its caps on filled
the room, and nothing of `fitBridge` could stand in it. `own` in a catapult's fit takes the model's own girder off her hull and
trains it. `sheet.py` run without the surveys (as `cut` does) drops her arcs from `shared/ships.js`: run the survey after every cut.
The Yamato's class still takes what it doesn't name from hers in `shared/ships.js`: change the Musashi's there and check the Yamato's and the two Satsumas' come out the same.
The Tiger (`tiger.py`, the Royal Navy's guns in `rnguns.py`) is a ship that might have been: HMS Tiger kept in 1932 and rebuilt
as the Warspite was, one long funnel, twelve 6-inch in casemates (26 Dec 2026, a new ship at the owner's asking). Her bridge is laid
out on measurements of the game's old Warspite (KojfDiscord's, since replaced by her own) (no credit for it, owner's asking, 27 Dec 2026); the owner found a round, smooth first one "cartoonish",
so she is built of flat plates with hard edges (`facet`, `slat`, `faced`) and her side of lapped strakes. Her hard bulge ledge is
`knots` on `Broken` in `hullform.py`. Her 6-inch are laid out as TZoli's drawing of her has them (the owner's): `BAYS` in `tiger_lines.py` is
where her side is cut a deck high for each (`bays_cut`), the gun lying along her; `swell` is how far her deck stands out over them, `U6` the sixth of a side. Her
cross-deck catapult (`CZ`) is built into her, with one Walrus. Her forecastle deck ends in a long blunt point before X turret, off the same
drawing: `AFT` is its outline, `WALL` the bulkhead under it, `U(x, z)` the deck a thing stands on there and `Q` her upper deck beside it. Her `scuttle` lies flat on her side; the other
ships' copy of it turns the wrong way fore and aft. Her after superstructure is `after()`: one tall wedge with a round end (`AH`, decks `Y1` to `Y3`), laid out off that drawing and
fitted as the Warspite's. Every `push` in a ship's script wants its `pop` (use `put`): one left on threw her roof gear into the sky. Survey her 6-inch with `INNER=1.9`; `sectrain` in her SHEET holds their stops. The Tiger in `ToBeAdded/` is another model and stays there.
The Bismarck is the game's own model too (`build/ships/bismarck.py`, her guns and fittings in
`kriegsmarine.py`): her eight 10.5 cm are all one sort of mounting (`dp105`; the owner's word)
and her middle 15 cm turrets have rangefinder arms the others lack (`s15c28r`), one battery with
them in `SHEET`. Her Arados' wings clear her hangars and cranes by a hand (`seaplaneFits.js`): run
`build/catapult-audit.mjs bismarck` if any of the three moves.
Since 2 Jan 2027 she is laid out over the owner's five pictures: `bismarck41.py` puts her together, `bismarck_up.py` has her upperworks, and her lines were
corrected to the pictures in `bismarck_lines.py` (the Tirpitz has them too). Plating bare, no `FIT`. Write her sheet with `sheet.py bismarck:bismarck41`. The captain
stands in her admiral's bridge (`AB`, floor 21.97): move it and its rows in `spots.txt` and `cfg.txt` move. Her cranes' gallows are drawn lower than in the
pictures and their lines lie along the jib, or the catapult's car and a scout's floats strike them (run `catapult-audit.mjs bismarck`).
The Tirpitz (`tirpitz43.py`, `tirpitz_up.py`; 2 Jan 2027) is laid out over the owner's five pictures: her sister's lines, fuller amidships (`SISTER` in `bismarck_lines.py`,
set by `tirpitz43.py` before anything is imported), her own upperworks, 38 cm paint and 15 cm houses (`house38t`, `house15t`). A change to `bismarck_up.py`'s hull parts or helpers
is hers as well: run both. `sheet.py tirpitz:tirpitz43`; torpedo mounts by hand. A fourfold 2 cm rides on Bruno's roof. Never lay two faces of one plate in the same place: they come out black (`leaf`).
The Scharnhorst (`build/ships/scharnhorst.py`, lines in `scharnhorst_lines.py`, `render/scharnhorst.js` on
`scharnhorstHull.data.js`) borrows bismarck.py's helpers for walls, screens and platforms and sets `bk.on` to
her own deck. Her catapult's girder is the game's (it trains); her model carries the turntable.
The S-100 (`build/ships/sboat.py`, `render/sboat.js`): her hull is lofted in the script; her 3.7 cm (`m37s`) and
2 cm twin (`aa20z`) are in `kriegsmarine.py`; her diesels are still built in `sboat.js`.
The Großer Kurfürst (`build/ships/kurfurst.py`, lines in `kurfurst_lines.py`, `render/kurfurst.js`): an H-41 on
the 1939 design's upperworks, with bismarck.py's helpers. Her triple 42 cm, twin 12.8 cm and twin 5.5 cm are in
`kriegsmarine.py`. Her deck edge abreast the second 12.8 cm and the boats' places are set by what those guns sweep.
The Hannover (`build/ships/hannover.py`, lines in `hannover_lines.py`, `render/hannover.js`) is the navy's third
draft for the H class: one funnel, her mainmast on a trunk aft. Her sides, forecastle and funnel are drawn by
kurfurst.py's functions, set to her hull by `hers()`: a change to those is a change to both (run both). Her
50.8 cm (`t508`) is the 38 cm turret carried up a seventh.
The Hood (`build/ships/hood.py`, lines in `hood_lines.py`, `render/hood.js`) is the first of the Royal Navy's. The
navy's guns are in `royalnavy.py`: the 15-inch Mk II twin (`bl15`, and `bl15u` with the UP's platform on its
roof), the twin 4-inch Mk XIX, the eight-barrelled pom-pom and the UP. Her hull has a break (`hullform.Broken`),
so the deck helpers' own `MD` is set to hers.
The King George V (`build/ships/kgv.py`, lines in `kgv_lines.py`, `render/kgv.js`) is as in 1943, off the yard's plans.
Her upperworks are `kgv_up.py`, traced off the owner's photographs (2 Jan 2027); the old ones in `kgv.py` stay for the ships that import them.
Her 14-inch quadruple and twin (`bl14q`, `bl14`) are one function, her 5.25-inch twin is `qf525`; her directors are
`dct` and `hacs4` in her own file. The ledge over her belt is a fold in her sections (`hullform.Form(knots=)`).
The Rodney (`build/ships/rodney.py`, lines in `rodney_lines.py`, `render/rodney.js`) is as in 1942, off the yard's profile
and a wartime plate of all her sides. Her 16-inch triples are `bl16` (A and X) and `bl16t` (B, with a pom-pom's seat on its
roof), her 6-inch twin `bl6`, her open 4.7-inch `ha47`. Her bow tubes stay on her sheet, under the water: no model of them.
Her upperworks are `rodney_up.py`, laid out over the owner's five pictures of the Nelson (2 Jan 2027; she stays the Rodney, no name on her): late in the war,
forty-one Oerlikons, X turret's roof carrying five. `grown`, `lamp18` and `aerial` stay in `rodney.py` for the ships that import them.
The Fiji (`build/ships/fiji.py`, lines in `fiji_lines.py`, `render/fiji.js`) is as in the spring of 1941, off the yard's
plans of every deck. Her triple 6-inch are `bl6t` and `bl6x` (X, with the control cabinet on its roof), her triple tubes
`tt3b`. Her tubes stand on her upper deck under the overhang of her forecastle deck: `on()` in her file is the higher
deck, `UP()` the lower.
Every shell, bomb and missile is the game's own (see Shells, bombs and missiles made in
Blender); the owner's aerial bomb (`assets/models/AerialBomb-balanced-compressed.glb`) is no longer drawn.

The Illustrious (`build/ships/illustrious.py`, lines in `illustrious_lines.py`, `render/illustrious.js`) is as she was built,
1940, off the Admiralty's drawings of November 1936, and put together by carrier.js. `S(sg, u, h)` in her file is the point of
her side at a height over her hangar deck, `OPEN` what is cut out of it, `E(sg, a)` the edge of her flight deck, `a` always
feet abaft her fore perpendicular and heights feet over her keel. Her 4.5-inch (`qf45`) is cut as `dp`, carrier.js's kind for a
carrier's turrets.

The Iron Duke (`build/ships/ironduke.py`, lines in `ironduke_lines.py`, `render/ironduke.js`) is as at the end of the Great War,
off her yard's plans as fitted. `a` in her files is feet abaft her fore perpendicular, `h` feet over her keel. Her hull goes up
to her upper deck and is cut off at her main deck abaft `STEP` (`trim()`), where a narrower quarterdeck stands on it; her
forecastle's side with the five ports a side is `forward()`, `fc()` her forecastle deck, `qd()` her upper deck. Her 13.5-inch
twin is `bl135`, her 6-inch `bl6c`, her 3-inch `ha3`. She is not on her model's own middle: `asMade` in her cut keeps her frame.

The Renown (`build/ships/renown.py`, lines in `renown_lines.py`, `render/renown.js`) is as in 1942, off ONI 201's scaled side
view and plan and her rig drawing of October 1939. `S` is her shelter deck, `BD` her boat deck, `SG` her signal deck, `CP`
her compass platform; `RL.FIN` is her after deadwood, a blade under a body that rises early. Her turret is the Mark I the
navy's other 15-inch ships carry, `bl15m`, and `bl15mu` with the thirty-foot rangefinder (the Hood alone has `bl15`). Her
4.5-inch are `qf45`, the Illustrious's: `as: { qf45: 'sec' }` in her cut makes them her secondary guns.
Her upperworks are `renown_up.py` since 2 Jan 2027, laid out over the owner's five pictures: late in the war, aircraft and catapult landed, boats and cranes
where they were. Her turrets are `bl15m` (A), `bl15mu` (B, a pom-pom on its roof) and `bl15mw` (Y); B stands 0.6 m forward of where the pictures put it, to clear
her tower. What is below her deck in `renown.py` (`sides`, `forecastle`, `barbettes`, `underwater`) is the Repulse's as well.
`FACE_EACH` in a ship's script has `faceout.each` turn every open plate that is seen only from behind, and `outside(f)` in `rodney_up.py` does it for a mounting:
a plate wound wrong is a hole in the game. Look with `FACE=1` (magenta) after any change.

The Repulse (`repulse.py`, `repulse_up.py`, `repulse_lines.py`; 2 Jan 2027) is laid out over the owner's five pictures. Under her water she is still her
sister's body (`renown_lines.py`): change that and rebuild both. Her rail stops short either side of the catapult for the Walruses' wings, and her shaft
ends are where `sternGearFits.js` has her screws: further out they cut the rudder. `tri4`, `ha4` and `vick05` in `royalnavy.py` came with her. Her 4-inch
triples are `role: 'dp'`: `sheet.py` writes `'aa'`, so put it back after every run.

The Admiral Hipper (`hipper.py`, `hipper_up.py`; 2 Jan 2027) is laid out over the owner's five pictures. Her admiral's bridge (`AB`) is hollow, her shaft cut
back behind it, as that is where the captain stands: move it and its rows in `spots.txt` and `cfg.txt` move. Her catapult's stand is `CAT`. A loft shuts an open run
with a chord across it: use `sheet_` for a bulwark's two leaves, and `near_` in PARTS to have a part's plates settled close to. Seven other German ships import from `hipper.py`: run them after a change.

The Admiral Graf Spee and the Admiral Scheer (`panzer.py`, `panzer_up.py`, `spee.py`, `scheer.py`; 2 Jan 2027) are one hull and one set of upperworks, laid out over the owner's
pictures; the Scheer has her own turrets, roof tubs and sixteen fourfold 2 cm. The captain stands on the open bridge round the front of the forecastle house (`BB`, `BF`). `sheet.py` does not write
torpedo mounts: theirs are by hand in `shared/ships.js`. The game's catapult girder (stowed at 0.95) swings just over their after boats (`launch_`): run `catapult-audit.mjs` after moving either.

The Graf Zeppelin (`grafzeppelin.py`, `grafzeppelin_up.py`; 2 Jan 2027) is laid out over the owner's five pictures: flight deck 13.4 m up, one long low island, its conning house (floor 16.0) the
captain's bridge, three lifts at z 57, -20.4 and -88. Keep the lifts, `touchdown` and `runHeight` with her deck. Left off on purpose: the pictures' deck markings (the game lays its own planking) and the two
folding davits over her catapult tracks, which stood in the take-off's way. Sixteen 3.7 cm, thirty-six 2 cm.

The Leviathan (`build/ships/leviathan.py`, `render/leviathan.js`) is invented, on her navy's practice of the forties. Since 2 Jan 2027 her hull and all that stands on it are traced
off the owner's pictures (below). Her 8-inch turret is `turret6t` with `quad` set, scaled by `K8`; her 6-inch the 5.25-inch scaled by `K6`.

The N3 (`build/ships/n3.py`, `render/n3.js`) is a might-have-been off a drawing of her modernised: `n3_lines.py` has her outline and deck off it,
her sections the Lion's and the G3's. Her tower is the King George V's, her funnel and tripods the Rodney's, moved in one piece (`Q_`, `KT`).
Her 18-inch (`bl18`) is the Rodney's 16-inch turret scaled by `K18`; X's (`bl18x`) carries the turntable of the game's catapult on its roof
(`on: 2` in `seaplaneFits.js`), so nothing else may stand there.

The G3 (`build/ships/g3.py`, `render/g3.js`) is a might-have-been of 1944 off the Admiralty's armour sheet of 1921: `g3_lines.py` has her
outline and deck off it, her sections the Lion's fitted between (change `lion_lines.py` and rebuild both). Her guns are the Rodney's. Her
conning tower, tower, directors, funnels, mast and after director are drawn at the Rodney's own places and levels and moved in one piece
(`Q_(name, dz, dy)`: `DT`, `DY`), the tower shortened aft so X turret trains clear, so a z or y inside those parts is not the ship's own.

The Lion (`build/ships/lion.py`, `render/lion.js`) is as laid down in 1939, off the Admiralty's sheer drawing of 1938: `lion_lines.py` is that
body plan, its fore sections the King George V's corrected (change `kgv_lines.py` and rebuild both). What the design kept of the King
George V is drawn at that ship's places and moved in one piece (`Q_(name, dz)`: `FWD`, `AFT`, `QD`), so a z inside those parts is not
the ship's own. Her triple is `bl16l` in `royalnavy.py`; X, with the emergency director on it, is `bl16x`.

The Vanguard (`build/ships/vanguard.py`, `render/vanguard.js`) is as completed in 1946, off three views of her with her body plan. She brought
`bof6` (the sextuple Bofors), `staag` (the self-aiming twin) and `bof1` (the power-worked single) to `royalnavy.py`; her B turret is `bl15v`, the
15-inch house with the stand for the twin. Everything over her deck is `vanguard_up.py`, traced off the
owner's six pictures (2 Jan 2027): `D1` to `D3`, `GA`, `BR`, `OB`, `RM` are her decks going up, `SIX` the seats of her sextuples.

The Warspite (`build/ships/warspite.py`, `render/warspite.js`) is as in 1943, off ONI 201 and a 1:350 kit's plans of her. No body plan
of her turned up, so `warspite_lines.py` opens out the Iron Duke's sections to her size and lays her bulge over them: change
`ironduke_lines.py` and rebuild both. `S` is her shelter deck, `BD1` the deck round her hangar, `PF` her fore pom-poms' platforms, `BK` her
boat deck, `HP`, `AB` and `CP` her bridge's platforms, `AD` the roof of her after house. Every gun of hers is another ship's kind.

The Soldati (`soldati.py`, `soldati_lines.py`, her guns and fittings in `regia_dd.py`) is laid out over two pictures the owner supplied
(1 Jan 2027, "copy EXACTLY", her bridge above all). Her mainmast's forward stay is set clear of her after tubes' circle: move it and
they can't train. Her tubes' `mouths` are at the spoons' ends, as the fish is longer than the barrels.

The Kirov (`kirov.py`, `kirov_lines.py`, `kirov_guns.py`) and the Surcouf (`surcouf.py`) are laid out the same way, over the owner's
pictures (1 Jan 2027). The Kirov has no catapult and no scouts: the pictures show none. The Surcouf's `BRIDGE_FACE_Z`, periscopes
(`SCOPES`) and bridge (`fix.txt`) go with her model; look at her turret's nose from ahead and low after any change (the owner
found a hole there).

The Sovetsky Soyuz (`soyuz.py`, `soyuz_lines.py`, `soyuz_guns.py`) is laid out the same way, over the owner's three pictures (1 Jan
2027); she is built by krissShip like the others now. Her bridge is `soyuz_bridge.py` and her funnels, after tower, mast, cranes and boats
`soyuz_after.py`: every corner in them was measured off three pictures at once (owner: "no rounding, cubing or simplifying"), so don't move one by eye. A `push` left on in a part's script sends all drawn after it into the air: her
first looks had pieces of her after house floating so.

The Napoli (`napoli.py`, `napoli_lines.py`, `napoli_guns.py`) is laid out the same way, over the owner's pictures (1 Jan 2027). Her
side turrets are triple 152 mm, she has two banks of four tubes on her quarterdeck, and her twenties are sixfold, as the pictures
have them. Her catapults lie along her long house's wall: nothing may stand between it and her rail from z -12 to 6.

The Littorio (`roma.py`, `roma_lines.py`, `roma_up.py`, `roma_fc.py`; 2 Jan 2027) was the Roma in the game till the owner renamed her: **her id stays `roma`**,
as saved load outs know her by it. She is laid out over the owner's three pictures. Her red and white bands are her forecastle's own deck (`bare` in roma.py
leaves the plain deck out under them): laid over it they flickered. A dozen other ships' scripts take `sight`, `scuttle`, `strake`, `one_anchor`, `solid`, `round_` and
`catapult_seat_low` from `roma.py`. Her catapult's turntable is right aft (`CZ`) and its long end rides the curved rail: move it and her fit, `run` and arcs follow.
The Guangzhou and the Charles de Gaulle (2 Jan 2027) are laid out the same way. The Charles de Gaulle has no tractors or cars on her deck (owner's word).
The Akagi, Sōryū, Shōkaku, Taihō and Shinano (2 Jan 2027) are laid out the same way: `<ship>_form.py` is the hull (`stepform.StepHull` over the old body under water), `<ship>_up.py`
all that stands on it, `<ship>42.py` the old script, which others still import: **leave it**. Their lifts are a little larger than in the pictures, so that the aircraft fit. The Taihō's crane stands
at her deck's edge, not on the deck as her picture has it: aeroplanes run there. A boat drawn into a piece with others can come out inside out: give each a piece of its own (`afloat` in taiho_up.py). The Shinano's after lift lies where her aircraft catch their wires, as the pictures have it, so her forward one works them (`strike: 0`);
her starboard side under the deck is worked out from her port side.
A Sadral's six cells are `mistral` in `shared/launch.js`: a test measures them off her model.

There are no naval mines: they were taken out and the S-100 is a torpedo boat.

## ToBeAdded (ships out of the game for now)

`ToBeAdded/` holds HMS Tiger and the I-53 (and the G4M Betty bomber, 13 Dec 2026), taken out of the game (Dec 2026)
at the owner's asking but kept whole: their class entries
(`shipClasses.js`), render, hull data, build scripts, source models and
tests. Nothing loads it and it is not shipped. Its README says how to put a
ship back. The Kaiten code stays in the game, unused; the Tiger I tank is
untouched.

## Guns that aim (20 Dec 2026, the owner's asking)

- kriss-hull cut many light and secondary kinds `whole` (no barrel split),
  so their barrels never rose, and stood them by their furthest point, so
  many were drawn turned off their frame (the Takao's 25 mm triples, the
  B-65's secondaries and the Nagato's casemates fired backwards).
  `build/elevate-whole.mjs <ship> [kind...]` (`DRY=1`) reads each whole
  piece in a ship's data, finds its barrels (thin parallel runs reaching
  its front, welded ones by cross-section), turns the piece to look along
  them, splits off what elevates at a trunnion (enclosed: behind the face;
  open: on the pedestal) and puts muzzles on the barrels' ends. Barrels
  welded into a shield or box (casemates, octuple pom-poms) are found by
  slicing the piece across its bore (`elevateWelded`). Each mounting is
  split from its own piece only: cuts of one kind stand at different
  heights over their feet (the Frithjof's turrets' trunnions 1.04-2.18 m),
  so a piece is never drawn on another's seat. A reading that disagrees with
  the kind's reference (most readings alike: barrels, drawn pitch, reach,
  span) is read again guided by it, else the piece stays as it was. A
  piece's `yaw` is the bearing its model drew it on, so it idles that way
  (`idleStow` in mounts.js, used by krissShip, carrier.js and hornet.js;
  a sector gun starts at that stow, not at its drawn bearing, which can lie
  outside its arc);
  turrets idle on their class stow. Main kinds are turned only on a clear
  reading (under 6 deg, or past 150: the Tenryu's 14 cm were drawn
  backwards and fired astern). `SHIPS` holds per-ship `skip`, `trunnion`,
  `ref`, `turn: { i: deg }` (a whole piece drawn backwards is turned before
  it is read; i is the `each` index, -1 the kind's own piece) and `bad: [i]`
  (that piece's own reading is ignored, the guided one used). A piece's own
  reading stands when it agrees with another of its kind or has two or more
  barrels; a lone one-barrel reading must pass the guided read, and
  readings agree only if they lift about as many faces (the Nagato's
  casemates read from the breech lifted three times as many). A turned
  piece keeps its turn as `yaw` (it idles as the model drew it) and its
  muzzle goes on the furthest slim, level-running point ahead of it
  (`turnWhole`); `turn: { i: 360 }` only re-seats that muzzle. Before
  turning one, check the way it points in `build/aimshot.html` (bow to
  the left in the side view), not in the gun sheet. The Tenryu's No.2
  barrel was left in her hull by her cut box (her guns are drawn trained
  either way); lane boxes along each barrel (`also` in her script) took it,
  and only her new hull and No.2's piece and seat were spliced into her
  data (her hull rebuilds byte for byte otherwise). A whole
  piece drawn standing up (every muzzle low on it, e.g. stowed Oerlikons)
  has its muzzle put at its top. The data files stay the same size.
  `--tails <ship...>` then cuts off what of a gunhouse's cradle lies
  further behind its trunnion than it stands over the floor (breeches that
  swung out under the Nagato's and Lion's gunhouses raised, stray rods
  behind the Nevada's and Musashi's); run it after any re-cut.
  Not run on the donotredo three.
- Checks: `build/gunsheet.html?ship=&e=50` (each kind level, raised, from
  above; red muzzles, green trunnion; `WHOLE` = no split),
  `build/aimshot.html?ship=&b=&e=` (every mounting laid on a bearing) and
  `node build/aim-audit.mjs` (muzzles off barrel ends, barrels off bearing).
- A light gun's layer stands 0.2 m over its trunnions (`eyeOffsets` in
  game.js; a secondary's 1.0): at 0.5 the Graf Zeppelin's stern Vierling,
  split, looked into her flight deck's overhang.
- `build/glb-flatten.mjs` is the ship one again (kriss-hull's);
  plane-remodel.mjs uses `build/plane-flatten.mjs`.

## Bulkheads, the damage book and the damage board (22 Dec 2026, owner's asking)

- `shared/bulkheads.js` (`compartmentsOf(cls)`): every ship's own watertight
  spaces, bow to stern, and the bulkheads between them (Fletcher 12, Iowa 19,
  Ford 22; under 50 m, 4), spaced for her length, clear of her barbettes, with
  a collision bulkhead and an after peak, each space named for what is in it.
  Her five SECTIONS still end on bulkheads (`LENGTHS` must match them; a test).
  `roomsOf` gives her magazines, machinery and steering as boxes. A new ship
  needs nothing: it is worked out off her class. One list for the sea
  (`stepFlooding`: `ship.cells` a space, `ship.bhd` how hurt each bulkhead is,
  open past `BULKHEAD_OPENS`), the board, the penetration camera and the
  bulkheads drawn inside her model (interior.js; `insideOf` says whose).
  Drawn ones are held to her real plating (`spanAt`) and begin above open
  water between skegs (`undersideAt`); a skinned ship (Yamato, Satsumas) hands
  over her plain hull to be measured (`plating` in krissShip.js).
- `shared/hitlog.js`: her damage book. **Everything that strikes a ship must
  call `logHit(state, ship, kind, at, {...})` right after its damage**, `at` in
  her model's frame (waterline y 1; port is +x). A new weapon needs a kind in
  `HIT_KINDS` and in `MARK_KIND` (damageboard.js). What fires, the sea and
  her own explosions do is tallied by `COUNTED`. `ship.hurtBy` adds up to
  all she has lost (a test).
- Wire: event `dmg` (`h`, a row in `ROW` order), sent again when a strafing
  run adds to it; snapshot `cw` (each space's water, hundredths), `bh`
  (bulkheads), and in full ones `lg` (entries ever made) and `hu` (cost by
  source, tenths of a percent). `client/js/hitbook.js` keeps the books and
  asks for a whole one (`dlog`, own side only) when its own is short.
- **No panel ever builds a ship** (29 Dec 2026, the owner's iPad crashed as the board was opened: a whole second ship built from her packed
  data, +447 MB of heap for a moment, 114 MB kept, 4.7 million triangles a frame). The damage board and the arsenal's draw `render/boardhull.js`
  (`hologram`): a light copy read off the ship already in the battle, corners welded in cubes of `cubeOf`, one buffer, two draws. The captain's own is made behind the
  loading screen (`readyBoard` in game.js), another ship's 3 ms a frame. The Targeting panel's is `lightModel` (targetview.js), copied off her as she is built (`wantModel`,
  `offerModel`); brought in close it borrows her own plates (`comeClose`), and with the panel down it is off the card (`rest`). Iowa, before and after:
  opening 496 ms -> 1, heap peak +447 MB -> +58, on the card 50 MB -> 3, 1,604 draws -> 36; Targeting +160 MB -> +52, 51 MB -> 19. Both draw 30 a second, every frame while turned.
- The board (`render/damageboard.js`): she is glass (depth first, then one
  layer of plating; a wire frame was a solid slug), so bulkheads and water
  show inside her. Every hit is a ring on the nearest plate to where it struck
  (white kept out, orange stopped by armour, red got in, blue ring round one
  under water), instanced, laid ten a frame. Under it (`boardReport`,
  hud.js): spaces flooding, bulkheads going, damage by source, every hit;
  tapping a hit on her or in the list picks it out on both.
- `build/boardshot.html?ship=&by=&secs=&bombs=&torp=1&spin=&tilt=&zoom=&pick=`
  (static server) fights a battle in the page and draws the panel.

## Ships remade in Blender (24 Dec 2026, owner's asking)

- **`(Remodeled)`** in the first line of a ship's `render/<id>.js` and `build/ships/<id>.py`, and after her name in `PROGRESS.md`: her final model is
  done, over the owner's pictures. Leave her alone. Mark each one you finish so, in files only: never in her name, her class or anything the game shows.
- The 66 ships off War Thunder / World of Warships models are to be drawn
  afresh for the game, DONOTREDO or not (Yamato, Shikishima and Satsuma left
  alone): `build/ships/PROGRESS.md` lists them, says which are done and who
  borrows off the old models. **The owner approved the first (Fletcher, 24 Dec 2026)
  and wants every other as fully detailed**: small batches, each ship pushed as it is finished.
  Off drawings and photographs of the time only: never open, measure, trace or
  convert the old meshes or pictures.
- `build/ships/README.md` says how (`run.py` in Blender -> `build/brand.mjs` ->
  `build/prepare-<ship>-hull.mjs` -> `krissShip`), and what of the Fletcher is
  measured and what worked out. The Navy's guns and gear are in `usn.py`.
- When a ship is done: the old `.glb` and its line in `docs/CREDITS.html` go,
  her name comes off the credits list in `test/run.js` and goes on the
  brand-mark check, her arcs, `lie`/`muzzle`, stern gear, bridge spots, lamp
  seats, funnels, draught and hitboxes are measured off the new model.
- Her throwers' and racks' places decide the anti-submarine fight (a pattern
  laid too short is never slipped, or never hits): try moves with the check
  "her own anti-submarine officer attacks".
- New Orleans is second (24 Dec 2026): `common.py` holds what every ship is put
  together with, `usn_cruiser.py` the American cruisers' guns, directors, radars and
  crane, `sheet.py` writes a ship's seats and surveyed arcs onto her datasheet.
- **Bridges and upperworks in "ultra detail"** (24 Dec 2026, owner's asking, after the best models on
  Sketchfab, looked at only): `fitout.py` hangs pipes, cables, hoses, lamps, lockers, seams, deck beams
  and bridge instruments wherever a wall is bare and can be seen; a ship asks for it with `FIT`.
  Every remade ship has it, and every later one must. README there.
- **Second pass, "every single bit"** (26 Dec 2026, owner's asking; the builds were "too simplified, round
  and boxy"): a written specification by sub-assemblies first (`build/ships/SHINANO-SPEC.md` is the pattern),
  then the ship drawn to it with `fine.py` and `ijn_fine.py`, her counts checked (`count_shinano.py`). The Shinano
  is first; no other ship until the owner has seen her. Mounts stay plain solid shapes inside. Shields are plates bent one way with square corners (`fine.Bent` and its straps, steps and ports), never domes.
  Keep a hull near 900,000 faces: `stud`/`strap`/`web` for boxes on walls, `budgets` in her prepare script.
- `render/lod.js` makes copies of anything over 800 faces now (light guns were drawn in full at any range).
- The Iowa (24 Dec 2026) is the first battleship: `usn_battleship.py` holds the 16-inch turret, main
  battery director, towers and funnel caps her sisters share. A mounting on a turret's roof has
  `turret: 'No.3'` on the datasheet (`SHEET['on']`). `hullform.fair` smooths a plan's sections.
- **Twenty-four Japanese ships** (26 Dec 2026, owner's list in `build/ships/PROGRESS.md`): "I want their superstructure
  and bridge especially detailed ... you simplify complicated realistic bridge shapes into boxes and circles". Every
  bridge is its own file, its plates bent as the real ones were (`Skin` in `takao_bridge.py`), off photographs of the
  ship and of detailed models of her. The old model files are looked at and never traced or cut into the new ones, so
  each old model's credit goes with it. `sheet.py` first, then arcs, then shut the chinks a gun could fire through
  between two walls of her own.
  A pagoda is made with the kit in `mutsu_bridge.py` (`deckp` a platform's plate, `under` the holed knees below it,
  `bulwark`, `hooded`, `shut_sight`, `legs`).
- **Tosa, Yumihari, Owari, Aki and B-65 drawn again the same way** (1 Jan 2027, owner's asking). The Tosa has no side plates where the
  owner ringed them. The Owari's tower is the Ise's own, taken whole out of `IJN-Ise-blender.glb` (`BORROW` in owari.py, `borrow` in
  run.py), as the Ise's model is newer than `ise_bridge.py`: **after a change to the Ise, build the Owari again**. Her funnel is the
  Yumihari's (`yumihari_funnel.py`). The Aki's and B-65's upperworks are `aki_up.py` and `b65_up.py`; the B-65's stern is off the owner's own picture of it (flush deck, two rudders): don't give her the Musashi's back. A battery's `reach` is the
  model's own (the cut's log prints it): the Aki's was 3 m short of her muzzles.
- **Musashi, Kongō and Fusō drawn again over the owner's pictures** (31 Dec 2026, owner's asking: "trace exact", heights
  and scale first, weapons last). A picture's camera is worked out from points of known place, then anything seen in two
  pictures can be measured. `musashi42.py` and `fuso42.py` (with `fuso_lines.py`) are the old scripts: **leave them**, the
  Aki, B-65, Amagi, Ise, Kongō and Tosa are read out of them.
  The Aki wears the new Musashi's funnel (`musashi_bridge.funnel`). To see what blocks a layer's sight on every
  bearing without running the suite, lay each gun round as `layerLooksOut` in test/run.js does; where a staff stands in it the
  mounting's mask is raised to 0.105 there by hand, **after** `sheet.py` has written the arcs.

## Finer mountings, drawn off photographs (30 Dec 2026, owner's asking)

- `build/ships/ijn_mounts.py` turns the weapons drawn in `build/ships/mounts/` into the ship kit's kinds: `g127h` (12.7 cm twin in
  its closed gun house), `g25h` (25 mm triple in its), `rk28` (12 cm rockets). **The owner wants the first two on no ship until told;
  `rk28` is on the Hyuga alone.** A ship takes one with `KINDS.update(ijn_mounts.KINDS)` and its name in her SEATS; how each is
  cut is in `GUNS` (`prepare.mjs`). Outsides only; what is behind a plate is a plain solid.
- More of them (1 Jan 2027, all on no ship until the owner names one): turrets `t46j` Yamato, `t41j` Nagato, `t36j` Ise, Fuso and Kongo, `t203c` Aoba,
  `t203t` Takao, `t155j` Mogami's 15.5 cm; `s127c` the Kageros' 12.7 cm twin; tubes `tt61q` and `tt61t` (61 cm, four and three). Many-sided
  houses share `mounts/jturret.py`, the cruisers' curved ones `hoodturret.py`. No close photograph of the 61 cm tubes was found: theirs
  come off this game's own earlier mount (`tubes61` in `ijn.py`), so change them freely if one turns up.
- `build/ships/usn_mounts.py` holds the American ones made the same way: `oer20` (20 mm Oerlikon, Mark 4 pedestal and shield), `bof40t`
  (40 mm Bofors twin, Mark 1), `bof40q` (quadruple, Mark 2; both out of `mounts/bofors.py`), `dp538`
  (5-inch/38 twin, Marks 28 and 32), `tt21h` and `tt21o` (21-inch quintuple tubes, Mark 15 with its blast hood
  and the open Mark 14; `take(…, one=True)`, since nothing of them lifts), `hpn4`
  (Harpoon, four canisters on the Mark 141 frame, fixed: pointed by its seat's yaw), `vls8` and `vls32`
  (Mark 41, one module on a skirt and four in one coaming; lids shut, one lid's place each in `mouths`), `phx` and `phxb` (Phalanx as in
  the eighties, and the later one with its camera and braced barrels). **On no ship until the owner names one.**
  `t16m7` is the Iowa class's 16-inch/50 triple turret (`mounts/turret16mk7.py`), `t16m6` the 16-inch/45 triple of the South Dakotas and
  North Carolinas (`turret16mk6.py`). Big turrets share `mounts/bigturret.py`: the house is one
  shut body of flat plates with chamfered edges and its gun ports cut through, the canvas a still dome over each port (`BlastBag`, which trains
  with the house) and a neck that lifts with the gun and passes through the dome, so no lift shows a gap. Look at one with
  `SC=3.1 CY=1.5 CZ=2` or the camera stands inside it.
- The rest of the American weapons (1 Jan 2027, all on no ship): turrets `t16m5` Maryland, `t14m4` Tennessee, `t14nm` New Mexico, `t14pa`
  Pennsylvania, `t14tx` Texas, `t12m8` Alaska, `t8ba` Baltimore, `t8dm` Des Moines, `t6cl` Cleveland, `t6br` Brooklyn; gun houses `t8po`
  Portland, `t8pt` Pensacola's twin; singles `s538e` (5-inch/38 closed), `s538o` (open), `s525` (5-inch/25), `s551` (5-inch/51); `q11` (1.1-inch
  quad), `h76t` (3-inch/50 twin); tubes `tt21q` and `tt21t` (four and three of `tubes21.py`'s barrels). Flat-walled houses share
  `mounts/flatturret.py`, the old battleships' curved ones `oldturret.py`, the cruisers' gear `cruiserkit.py`, open guns `smallguns.py`.
  The 6-inch turrets stop at 50 degrees of lift (the ships' went to 60): past that the barrel cuts the roof's edge.
- The German ones, `build/ships/kms_mounts.py` (1 Jan 2027, all on no ship): turrets `t38g` Bismarck, `t28g` Scharnhorst, `t20g` Hipper, `t15g3` the light
  cruisers' triple, `t15g` the battleships' 15 cm twin, all five on `mounts/gerturret.py` (few flat plates, slots running into the roof, a curved shutter
  behind each gun); `h105g` (10.5 cm twin), `m37t` (3.7 cm twin), `m20q` (2 cm Flakvierling behind its three plates), `s127g` (the destroyers' 12.7 cm);
  tubes `tt53q` and `tt53t` (`mounts/tubes53.py`, the inner barrels set back 30 cm, so their `mouths` differ).
  2 Jan 2027 (on no ship yet): `t28p` and `s15g` the Graf Spee's 28 cm triple and 15 cm single, `t15z` the Graf Zeppelin's 15 cm twin casemate, `d128t` the 12.8 cm twin off the Type 41's plans;
  the turrets never built, `t30t`, `t30q` (30.5 cm), `t42t` (42 cm), `t50g` (50.8 cm), are the Scharnhorst's and the Bismarck's houses made wider and carried up by `mounts/gerbig.py`; `g88u` (U-boats' 8.8 cm),
  `a55g` (5.5 cm twin), `a40g` (Flak 28, its Bofors in `mounts/bof1.py` for other navies' singles), `a37x`/`a37y` (3.7 cm M42, `mounts/ger37k.py`), `a30g` (3 cm quad on `flak20.build(heavy)`), `a20x`/`a20y`/`a20z` (2 cm, `mounts/ger20k.py`).
- The British ones, `build/ships/rn_mounts.py` (1 Jan 2027, all on no ship): turrets `t15n` Queen Elizabeth, `t14q3` and `t14t2` King George V's quad and twin,
  `t16n1` Nelson, `t8c` County, `t6r3` the Towns' and Colonies' triple, `d525` the 5.25-inch twin; open-backed `t47t` (Tribal's 4.7-inch twin), `t4t` (4-inch
  Mark XIX), `pom8v` (eight barrels; `pom8` is an older, plainer one, `Barrel_Recoil_01` to `08`); tubes `tt21bq` and `tt21b5` (`mounts/rntubes.py`). Shared: `rnturret.py`, `rn14.py` (flat
  plates), `rncruiser.py` (curved houses). A turret whose slots are open wants `cheeks()` (`gerturret.py`) behind the gaps beside its shutter, or the
  eye looks through to the house's far side, whose faces show their backs and are not drawn. Four or five tubes in one piece: fewer bolts (`NB`).
- The French ones, `build/ships/mn_mounts.py` (1 Jan 2027, all on no ship): turrets `f380q` Richelieu, `f330q` Dunkerque, `f203m` Suffren, `f152t` La Galissonniere;
  guns `f138s`, `f100t`, `f37t`; `tt55t` the 550 mm triple tubes. The turrets share `mounts/frturret.py` (on `gerturret.py`'s Shell), the open-backed guns `mounts/frguns.py`
  (`OpenShield`: a shield of flat plates off a few numbers). `tubes55.py` draws tubes53.py's barrel through its own copy of that module, so the German sizes stay as they are.
  `marine.py` keeps the earlier, plainer guns that the French ships carry today.
- The Italian ones, `build/ships/rm_mounts.py` (1 Jan 2027, all on no ship): turrets `t381v` Littorio, `t320v` and `t320u` the rebuilt Cavours and Dorias, `t203v` Zara, `t152v` Garibaldi;
  guns `d120i`, `d100i`, `h90s`, `aa37b`, `aa20b`; `tt533i` the 533 mm triple tubes. The turrets share `mounts/itturret.py` (`Raked`: a house whose face, knee and roof are laid off a few stations).
  `regia.py` keeps the earlier, plainer guns that the Italian ships carry today.
- The Soviet ones, `build/ships/vmf_mounts.py` (1 Jan 2027, all on no ship): turrets `t305g` Gangut, `t180m` Kirov, `t152k` Chapayev; guns `d130s` (B-13), `d100s` (B-34),
  `d85s` (90-K), `aa37n` (V-11 twin), `aa37o` (70-K), `aa45s` (21-K); `tt533s` the 533 mm triple tubes with their closed cab (drawn without a photograph of the mount). The 180 and 152 mm share
  `mounts/sovturret.py`, the 130 mm's rolled shield is `mounts/rollshield.py`. `soviet.py` keeps the earlier, plainer guns that the Soviet ships carry today.
  2 Jan 2027, traced off published drawings because these ships were never finished (on no ship yet): the Sovetsky Soyuz's `t406u` (MK-1), `d152u` (MK-4), `d100m` (MK-14) and `q37m` (46-K); the
  Kronshtadt class's `t305k` (MK-15); the Stalingrad's `t305z` (SM-31) and `d130b` (BL-109A), these two off the museum's model as well. `sovturret.Kneed` is a house whose face stands upright to a
  knee and lies back above it, its slots running over the knee and along the roof.
  The rest of the Soviet ships' guns (2 Jan 2027, on no ship yet): `q45z` (SM-20-ZIF) and `q25w` (BL-120, laid out off the owner's two pictures of it, 2 Jan), `d100c` (SM-5-1, Chapayev), `t406w` and `d130w` (the Ushakov's, off the
  game ship's own shape: no photo or drawing of them exists), and of today's navy `d130k` (AK-130), `d100a` (AK-100), `q30k` (AK-630), `q30c` (Kashtan, guns only, its missile tubes left off), `mg12d` (DShK).
- The big Japanese turrets were redrawn finer on 1 Jan 2027 at Samantha's word: `mounts/jdetail.py` (bolted thick plates, pierced port hoods, pleated canvas, rangefinder heads, backs) for the 46, 41 and 36 cm,
  `mounts/jcruiser.py` on top of it for the curved-face 20.3 and 15.5 cm. `hoodturret.py` still gives those their face curve and slots.
- Traced turrets (1 Jan 2027, Samantha: "TRACE OUT EXACT PHOTOS"): `mounts/traced.py` holds the houses laid off a photograph. The camera is solved from marks on the picture together with the
  corners of the house (least squares, scaled by the guns' spacing), then the model is drawn through that camera over the photo and corrected. `turret36.py` (her photo of a Fuso turret), `turret41.py`
  (Nagato). `plates41.py` keeps the flat-plate helpers the Soviet 305 mm and the British turrets borrow. `mountkit.settle` lays every rivet on the skin under it and drops one that has none.
  The same was done for every other big gun on 1 Jan 2027: `trshield.py` holds the Japanese cruisers' shields (Takao 1932, Furutaka 1939 and Aoba 1945, Oyodo), `usturret.py` the American fast battleships' and the Alaska's
  houses (`House3`: three plan corners below and above, a roof that may fall toward the face, `pillow` and `neck` for the canvas), `usold.py` the Maryland, Tennessee and New Mexico and, as `Seen` and `soft`, the cruisers'
  houses and canvases; the Pennsylvania and Texas stay in `oldturret.py` with a curved `Hull`. Each script's head names its photograph. Every turret needs something in `Elev_Group` or its export fails and the old file is used again. The Takao's house (`turret203e.py`) rests on two photographs at once, the Takao from ahead (1932) and the Chokai from the
  side (1938): off the front one alone its length was a guess and came out 1.5 m short. The Aoba's (`turret203.py`) had the same fault, about 1 m, and is fixed off the 1945 photograph with a side one. The German houses are in `gerturret.py`: Bismarck, Gneisenau, Prinz Eugen, the Königsberg's 15 cm triple and the 15 cm twin, each off one to three photographs. Get a side photograph before calling a
  turret traced.
- Traced British turrets (1 Jan 2027): `mounts/mk1.py` is the crowned-roof house of the 15-inch (`rn15`) and the Nelson 16-inch (`rn16`); `rn14.kgv()` makes both 14-inch
  turrets; `rncruiser` the County 8-inch (`rn8`); `rn6t` the Town/Colony 6-inch. Each was fitted to two to four photographs at once. On no ship until Samantha names one.
- Traced French turrets (1 Jan 2027): `frturret.quad()` is the plated house of the 330 mm (`fr33`) and 380 mm (`fr38`) quadruples, the 203 mm twin (`fr8`) and the 152 mm triple (`fr6`): each slot is a dark well closed by stepped plates fixed on the roof.
  Each script's head names its photographs. On no ship until Samantha names one.
- Traced Italian turrets (1 Jan 2027): 381 mm (`it381`), 320 mm triple and twin (`it320`, `it320t`: `Vaulted` is the round house under a flat
  roof), 203 mm (`it203`: `bow()` bends the face, `slice_z()` cuts it first) and 152 mm (`it152`: `tent()` is the canvas over a slot's rear).
- Traced Soviet turrets (1 Jan 2027): 152 mm (`sov152`, `hung()` is the white canvas pinned over each gun's slot), 180 mm (`sov180`, `House(Broad, Raked)`: round house, one broad
  opening with a curtain), 305 mm (`sov305`, `finer()` bends its sweep of sections, `bag()` is the slack canvas by the face and `drawn()` the part that lifts with the gun). Each was fitted
  to three photographs at once, one of them from the side or above. `Shell.mid` in `gerturret` is how many sections lie along the front roof plane, for slots that cross a bent roof edge.
- British guns of 2 Jan 2027, kits and who uses them: `rnold.py` (`old()`, crowned houses of 1911 to 1914: `rn135`, `rn12`), `cutturret.py` (`Cut`, a rolled house cut by a slanted face with open slots: `rn6x2`, `rn6n2`, `rn45bd`, `rn3e`),
  `rnopen.py` and `rnha.py` (open mountings with riveted cheeks: `rn4t`, `rn47s`, `rn47a`, `rn3h`, `rn4h`, `rn12p`, `rn3ag`), `rncas.py` (`casemate()`, the 6-inch behind its rolled shield), `rnbof.py` (the 1945 Bofors and its clips: `rnbof7`, `rnbof6`, `rnstaag`),
  `rno2` and `rnpom4` beside the older single Oerlikon and eight-barrelled pom-pom. `scaled.py` takes a finished weapon a size up or down for turrets that were never built (`rn18` off `rn16`, `rn8q` off `rn14`, `rn6v` off `rn525`). The G3 takes the Nelson's `rn16`.
  These kinds are on no ship until Samantha names one.
- Japanese guns of 2 Jan 2027, on no ship either: `jpgun14.py` (the 14 cm pivot gun and its drum, `gun14()`), `jphouse.py` (shutters, wells, grabs and `Bent` section houses: `jp100`), `jpha.py` (`ha()`, the open
- American guns of 2 Jan 2027, on no ship either: `turret8b.py` (Wichita's 8-inch house), `us16q.py` (the Iowa pattern drawn out: two, three or four guns, `us16d`, `us18d`, `us24q` ride on it), `us54.py` (plated 5-inch/54 house, single and twin), `usshell.py` (smooth moulded houses: Mark 45, Mark 71, Mark 75), `usopen.py` (pedestals, stations, slides of the open mounts: `us3`, `us4`, `us5w`, `us25`, `us20t`, `us50t`, `us30b`). Outside only, as all of them.
- French guns of 2 Jan 2027, on no ship either: `fr13d.py` (`gun13()`, the 13.2 mm Hotchkiss, for `fr13s` and `fr13q` too), `fr20s` (Surcouf's 203 mm, `casing()` an arched shell with ports in it), `fr34t` (the Lorraine's 340 mm on
- Italian guns of 2 Jan 2027, on no ship either: `it135t.py` (the Duilios' 135 mm triple off a photograph; `turret()` and `walls()` there also make `it135d`, the maker's drawing of the twin, and `it135s`, the Aquila's single), `it65` (the Aquila's 65 mm off a photograph, and with `HOUSE` the Borgia's roofed 75 mm, `it75`), `it37s`, `it13`, `it90t` (the 90 mm mount opened out for two), `it20s` (a six-barrelled 20 mm drawn for the game, no photograph reached), and two never built, `it457` on `it381` and `it254` on `it320`.
- Dutch and Argentine guns of 2 Jan 2027, `build/ships/xn_mounts.py`, on no ship: `n15t.py` (De Ruyter's 150 mm twin off five photographs; `Square` a `Shell` with square-ended slots, `pit()` the dark behind one; `n15s` the single), `n40` (her 40 mm Bofors twin off the 1938 photograph), `n13` (her .50 twin, drawn for the game, no near photograph found), `arg152` (the San Martin's twin, the Brooklyn's triple made a gun narrower; her triple is `t6br`).
  `oldturret`'s `Hull`, whose `cr` now bends the roof), `fr130` (`turret()`, the Dunkerque's 130 mm in one or two slots: `fr130d`), `fr57` (Jean Bart's 57 mm gun house), `fr138t` (the Mogador's house a gun wider), `fr24q` (the 330 mm a size down), `fr155` (on `rncas`), `fr75`, `fr37s`.
  high-angle mountings: `jp89`, `jp76t`, `jp12s`, `jp12t`, `jp127s`, `jp8s`), `jp89a.py` (the same twin on its open mounting, model A1, the `d127k`: the layers' cab to port, the motor house to starboard, the bent fender, off five photographs; `shell()` bends a plate along a line, `on()` stands a fitting on it; `jp89b` is it with the breech cover, `d127l`), `jp25.py` (the 25 mm Type 96 without its shield: `jp25t`, `jp25d`, its carriage off one photograph from behind and one from ahead, `jp25s`, and the `jp13t`), `jp40v` (Mutsu's Vickers) and `jp40b` (the Type 5, two of `bof1`'s guns).
  Casemates `jp14c`, `jp15c`, `jp20c` use `rncas.casemate()`. `jp51` and `jp31` (off `turret46`), `jp203t` and `jp150t` (off `turret155`) were never built, `scaled.py` takes them a size up or down. `jp152t` and `jp14t` are plated houses on `trshield`. The Amagi's, Yumihari's, Tosa's and Owari's 41 cm is the Nagato's `t41j`, which was made for the Tosa.
- `fine: true` in `GUNS` packs a mounting in millimetres (0x20000000 in its head, `packPieceCompact` and `decodePiece`): in the usual
  centimetres rivets, window frames and 12 mm plates run into one another and show black. A piece holds 65535 points at
  most once its hard edges are parted; the hooded tubes come to 61400. `mouths` gives muzzles that all but touch.
- A finished ship is given new mountings with nothing else of her touched: `python build/ships/refit.py hyuga rk28 <her .glb>`, then
  `brand.mjs`, then `node build/refit-data.mjs hyuga rocket` (GUNS and MOUNTS of that kind spliced into her data module), then
  `prepare-hitboxes.mjs hyuga`. Used because the scripts on this branch are older than the Hyuga's model of 29 Dec: do not
  rebuild her from `hyuga.py` here.

## The eleven ships drawn off the owner's sheets (Remodeled, 2 Jan 2027)
G3, N3, Revenge, Iron Duke, Agincourt, Hannover, Hagen, Hildebrand, Beowulf, Frithjof and Leviathan were drawn afresh in Blender from five large pictures each of the owner's (port bow, bridge, midships, stern, profile). "(Remodeled)" stands in
their files only, never in the game. The pictures are not in the repository and must not be: it is public.
- How: one camera per picture was solved for, points seen in two pictures were set by crossing their rays, and the model was laid beside each picture and corrected. Measured places stand in `<ship>_up.py`
  (what is above her weather deck), `<ship>_lines.py` (her hull) and `<ship>.py` (her deck, sides, guns).
- Shared: `traced.py` (walls with windows cut through), `raider_up.py` (what the Hagen and the Hildebrand carry alike), `hagen.py`'s and `hagen_up.py`'s functions. The Hildebrand's `build()` lends those
  her own hull and puts the Hagen's back after: change a shared one, then check both.
- The Hagen's and the Hildebrand's scouts sit far out on their catapults, their fins just clear of the boat deck's edge, and the Beowulf's track trains (`own` in `seaplaneFits.js`): run
  `build/catapult-audit.mjs` after any change near them. The Leviathan's tubes stand in hollows too (`POCKET` in `leviathan.py`), their mounts set by hand.
- The Hagen's and the Hildebrand's tubes stand in hollows cut in their sides (`hagen.pierce`, `pockets`, `POCKET`). Their mounts in `shared/ships.js` are set by hand; `sheet.py` does not move them.
- A hull that narrows and swells again below water is a fault in its `section()`: widths must grow all the way up to her water line abaft.
