# Warships made for the game in Blender

Steel Currents: Naval Battles. The models here are the game's own, face by face;
nothing in them comes off another model. They take the place of the ships that were
cut from somebody else's (`PROGRESS.md` lists them and says how far that has come).

| file | what it holds |
| --- | --- |
| `kitship.py` | the toolkit: `build/cve/ship.py`'s with rounder doors and scuttles and a finer whaleboat |
| `common.py` | what every ship is put together with: deckhouses, decks, shields and tubs, ports along a wall, her mountings stood on their seats |
| `hullform.py` | a hull faired through sections off a ship's plans, flush-decked (`Form`) or with a break (`Broken`); hull numbers |
| `usn.py` | the United States Navy's guns, tubes, depth charge gear, directors, radars and deck fittings |
| `usn_cruiser.py` | what its cruisers carry beyond that: turrets, open five-inch, quadruple Bofors, directors, radars, cranes |
| `fletcher_lines.py`, `fletcher.py` | USS Fletcher: her lines, and everything that stands on them |
| `neworleans_lines.py`, `neworleans.py` | USS New Orleans, the same |
| `pensacola_lines.py`, `pensacola.py` | USS Pensacola, the same |
| `baltimore_lines.py`, `baltimore.py` | USS Baltimore, the same |
| `atlanta_lines.py`, `atlanta.py` | USS Atlanta, the same |
| `fargo_lines.py`, `fargo.py` | USS Fargo, the same: her upperworks off photographs, no plans of them being to be had |
| `iowa_lines.py`, `iowa.py` | USS Iowa, off the booklet of plans of her sister Missouri |
| `montana_lines.py`, `montana.py` | USS Montana, off the Navy's general arrangement of her class, 1941 |
| `nevada_lines.py`, `nevada.py`, `usn_old.py` | USS Nevada as rebuilt, off the Navy's booklet of plans of her, 1942 to 1946; the older battleships' 14-inch turrets and round control tops |
| `wichita_lines.py`, `wichita.py` | USS Wichita as she was in 1944 and 1945: her hull off the booklet of plans of USS Phoenix, her sister in it, her upperworks off her own photographs |
| `enterprise_lines.py`, `enterprise.py` | USS Enterprise in the spring of 1944: off her own moulded offsets of 1934 and her blister's of 1943, the Navy's booklet of general plans of her class (1940), and her photographs and gun plan of 1943 to 1945. The first carrier here: her flight deck's plates are a piece of their own (`Flight_Deck`), taken up by the cutter (`carrier.deck` in `prepare-enterprise-hull.mjs`), and she is cut where she was drawn (`asMade`), since her flight deck overhangs her hull |
| `wasp_lines.py`, `wasp.py` | USS Wasp in August 1942: off the Navy's booklet of her general plans as corrected on 23 September 1942 and her photographs of that year. Broader to port than to starboard to balance her island: two sets of sections on one keel (`lopsided` in `hullform.py`; `L` is her port side, `L.on(-1)` her starboard one) |
| `ranger_lines.py`, `ranger.py` | USS Ranger in the winter of 1943-44: off the Navy's booklet of her general plans as corrected on 24 July 1944 and her photographs of 1942 to 1944. Her side goes up to her forecastle deck forward of frame 50; abaft it her flight deck stands over an open hangar; the cut-outs her six folding funnels rise through are steps in her flight deck's edge (`NOTCH`) |
| `balao_lines.py`, `balao.py` | USS Balao as she came home early in 1945: off the Navy's booklets of general plans of her sisters Sand Lance (1943) and Clamagore, and her own photographs of October 1944 and early 1945. A submarine: her lines are written out as functions (`side(h, X)`), her round hull under a free-flooding casing with its limber holes cut through it, and her deck is laid slat by slat |
| `algerie_lines.py`, `algerie.py`, `algerie_up.py`, `marine.py` | The Algérie, laid out over the owner's five pictures of her (2 Jan 2027), in metres. `marine.py` holds the French Navy's guns, tubes, directors and derrick |
| `bearn_lines.py`, `bearn.py` | Béarn in the winter of 1939-40: off the photograph taken of her starboard side at Le Havre in July 1928, her whole side in 1935, a view of her deck and port side from the air, and her published sizes. In metres; no body plan of her is to be had, so her sections are filled out to her displacement. Her island stands on the chamber that cooled her smoke. Her guns are in `marine.py` |
| `nagato_lines.py`, `nagato.py`, `ijn.py` | The Nagato as she fought in 1944: off the US Navy's recognition plate of her class (ONI 41-42, October 1942) and her published sizes, her photographs of 1941 to 1946 looked at for shapes. In metres; no body plan of her is to be had, so her sections are filled out to her displacement. `ijn.py` holds the Imperial Navy's guns, directors, radar aerials, crane and the platforms of a pagoda, for every Japanese ship |
| `fuso44_lines.py`, `fuso_bridge.py`, `fuso_upper.py`, `fuso.py` | The Fusō as she was in 1944: her pagoda, level by level, is `fuso_bridge.py`; her funnel, searchlight towers, after tower, mast and boats `fuso_upper.py`; both drawn over two pictures of her given by the owner, whose cameras were worked out so that a height could be read off them (the models in them were never opened). Her published sizes give her hull. `fuso42.py` and `fuso_lines.py` are her as she was drawn first, kept because the Amagi, Ise, Kongō and Tosa read their navy's common gear out of them |
| `musashi_lines.py`, `musashi_bridge.py`, `musashi_guns.py`, `musashi_top.py` (all that stands on her), `musashi_aft.py` (her quarters, aircraft deck and under water), `musashi.py` | The Musashi, her tower, funnel and upperworks drawn over the owner's pictures of her in the same way, with the class's published sizes. `musashi42.py` is her as she was drawn first, kept because the Aki and the B-65 are read out of it |
| `yukikaze_lines.py`, `yukikaze.py` | The Yukikaze as she came through 1945, off the US Army's photographs of her at her berth in 1947 and the navy's of her sister Shiranui in dry dock in 1942. Her data file is `yukikaze2Hull.data.js`: `yukikazeHull.*` is an older sculpt whose twin the Satsuma carries. |
| `akizuki_lines.py`, `akizuki.py` | The Akizuki as she was fitted out by the autumn of 1944, off the US Navy's 1943 plate of her class and photographs of her sisters Harutsuki and Hanazuki in 1945 and 1947. |
| `matsu_lines.py`, `matsu.py` | The Matsu as she was in the summer of 1944, off photographs of her sisters Take, Maki and Momo under way that autumn and of Sugi in dock. |
| `furutaka_lines.py`, `furutaka.py` | The Furutaka as she was from her rebuilding of 1939 until Cape Esperance, off the photograph of her trials that June, the US Navy's 1943 plate of her class and her sister Kako seen from the air. |
| `aoba_lines.py`, `aoba.py` | The Aoba as she came back to sea in 1944, off the US Navy's photographs of her at Kure in October 1945; what she shares with the Furutaka is read out of `furutaka.py` with her own numbers put in. |
| `tone_lines.py`, `tone.py` | The Tone as she was in 1944 and 1945, off the photographs of her at anchor in 1942, oiling in 1944 and sunk at Kure in 1945; her deck gear's makers are read out of `furutaka.py`. |
| `suzuya_lines.py`, `suzuya.py` | The Suzuya as a light cruiser with four triple 15.5 cm turrets, off the photographs of her on her trials in 1935 and at anchor in 1939; what she shares with the Tone is read out of `tone.py` with her own numbers put in. |
| `mogami_lines.py`, `mogami.py` | The Mogami as the heavy cruiser of 1939, off the photographs of her on trial in 1935 and aboard her in 1943; the rest is read out of `suzuya.py`, with its lines, with her own numbers put in. |
| `takao_lines.py`, `takao_bridge.py`, `takao.py` | The Takao in 1944, off drawings of her of that year, photographs of her and the Atago and pictures of detailed models; her bridge, deck by deck, is a file of its own; what her hull shares with the Suzuya is read out of `suzuya.py`. |
| `maya_up.py`, `maya.py` | (Remodeled) The Maya in 1944, an anti-aircraft cruiser: what she shares with the Takao read out of `takao.py` and `takao_up.py`, traced off the owner's pictures of her sister; her gun decks, platforms and mainmast her own |
| `mutsu_lines.py`, `mutsu_bridge.py`, `mutsu.py` | The Mutsu in 1933, with two funnels, the fore one swept back, off photographs of the Nagatos between 1924 and 1934 and pictures of detailed models; her pagoda, platform by platform, is a file of its own; what she shares with the rebuilt Nagato is read out of `nagato.py`. |
| `kongo_lines.py`, `kongo_bridge.py`, `kongo.py` | The Kongō of December 1941: two funnels with her mainmast between them, off photographs of 1936 to 1944 and pictures of detailed models; her tower bridge, storey by storey, is a file of its own; what battleships of her navy had alike is read out of `fuso42.py`. Her tower and upperworks were drawn again over two pictures given by the owner |
| `amagi_lines.py`, `amagi_bridge.py`, `amagi.py` | The Amagi as she might have been finished and rebuilt: her design's figures, her sister the Akagi's hull, a pagoda of her own built on the face of a thick mast; the after tower and mainmast read out of `mutsu.py` and `nagato.py`. |
| `yumihari_lines.py`, `yumihari_bridge.py`, `yumihari_funnel.py`, `yumihari.py` | The Yumihari, a battlecruiser of the game's own: `amagi.py` read with her places put in; her tower, after tower and trunked funnel drawn over two pictures of her given by the owner, through cameras worked out from points of known place. |
| `tosa_lines.py`, `tosa_bridge.py`, `tosa.py` | The Tosa as she would have been finished: `fuso42.py` read with her places put in for the gear all battleships of her navy had; her bridge, fore mast, funnel and mainmast drawn over the owner's picture of her, less the side plates the owner ringed. |
| `ise_lines.py`, `ise_bridge.py`, `ise.py` | The Ise as she was from 1937 to 1942: `fuso42.py` read with her places put in, her pagoda deck by deck of her own, her casemates, funnel and after control. |
| `hyuga_bridge.py`, `hyuga.py` | The Hyuga as rebuilt in 1943: `ise.py` read with her quarter changed for a hangar and a flight deck, their galleries, rocket launchers and catapult columns, and her pagoda with its radar. |
| `owari.py` | The Owari, a battleship of the game's own: `ise.py` read with six twin 41 cm; her tower is the Ise's own, taken whole out of the Ise's .glb (`BORROW` in run.py), her funnel the Yumihari's. |
| `aki_up.py`, `aki_bridge.py`, `aki.py` | The Aki, a hybrid battleship of the game's own: `musashi42.py` read without her after turret; all that stands on her between her turrets is `aki_up.py`, drawn over the owner's two pictures of her; the Hyuga's hangar and flight deck stand on her quarter. `aki_bridge.py` is her first tower, kept for the small makers other ships take out of it. |
| `b65_lines.py`, `b65_up.py`, `b65.py` | The B-65, the super cruiser of 1941 that was never laid down: the Musashi's form and weather deck brought to her published size, nine 31 cm of her own; her long house, tower, funnel, masts, boats and after tower are `b65_up.py`, drawn over the owner's two pictures of her. |
| `richelieu_lines.py`, `richelieu_up.py`, `richelieu_guns.py`, `richelieu.py` | The Richelieu, drawn over the owner's pictures of her: her form with its two steps (`Stepped` in `hullform.py`), her tower, her mack and her after houses, her own 380, 152 and 100 mm. |
| `dunkerque_lines.py`, `dunkerque_up.py`, `dunkerque_guns.py`, `dunkerque.py` | The Dunkerque of 1939 in the same way: her square tower with three directors one over another, the bridge wrapped round her conning tower, her hooded funnel, hangar, crane and catapult, her own 330 and 130 mm. |
| `lorraine_lines.py`, `lorraine_up.py`, `lorraine_guns.py`, `lorraine.py` | The Lorraine as the owner's three pictures show her, a great rebuilt ship of 252 by 35 m: her round tower with its stepped galleries, the mack abaft it, domed directors and triple 138.6 mm, her own 340 and 100 mm. Where the pictures have a helicopter deck she has a catapult and a Loire 130, the owner's word. |
| `conde_lines.py`, `conde_up.py`, `conde_guns.py`, `conde.py` | The Condé over the owner's three pictures, a camera solved for each: her long flush hull of 228 by 22 m, the closed bridge and conning tower, the slab-sided tower, two flat funnels thrown apart off one trunk, her own 240 mm quadruples, 130 and 100 mm twins. Her torpedo tubes are shown and not fired. |
| `nakhimov_lines.py`, `nakhimov_up.py`, `nakhimov_guns.py`, `nakhimov.py` | The Admiral Nakhimov over the owner's four pictures, a camera solved for each: 252 m, three decks stepped at the forecastle break and abaft the 100 mm, the twenty Granit lids and twelve S-300F hatches where the class fires from, the one tower with its two great reflectors, missile directors fore and aft, helicopter deck. What the pictures do not show (her starboard side, her screws' run) is worked out. Her plating is bare (no `FIT`), at the owner's word. |
| `guangzhou_lines.py`, `guangzhou_up.py`, `guangzhou_guns.py`, `guangzhou.py` | The Guangzhou over the owner's three pictures, a camera solved for each: bridge, towers, funnels, launchers, hangar and landing deck where the pictures have them. What they do not show is worked out. |
| `cdg_lines.py`, `cdg_up.py`, `cdg_deck.py`, `cdg.py` | The Charles de Gaulle over the owner's four pictures, a camera solved for each: her island, sponsons, lifts and galleries; `cdg_deck.py` paints her flight deck and its markings into `cdgDeck.data.js` (run it again after a change to her outline or lifts). No tractors on her deck, at the owner's word. Her Sadrals hold six Mistrals: their cells are `mistral` in `shared/launch.js` |
| `slava_lines.py`, `slava_up.py`, `slava_guns.py`, `slava.py` | The Slava over the owner's three pictures, a camera solved for each: her sixteen Vulkan tubes, eight S-300F drums, the great tower and its two reflectors, twin funnels, the Osa wells in her quarters, helicopter deck and hangar. Her run under water is worked out. Her plating is bare (no `FIT`), at the owner's word. |
| `sovremenny_lines.py`, `sovremenny_up.py`, `sovremenny_guns.py`, `sovremenny.py` | The Sovremenny over the owner's three pictures, a camera solved for each: her long forecastle and its step, the two AK-130s in their ring walls, the Moskits, the bridge and its gallery, the tower, the one broad funnel, telescopic hangar and landing deck. The raised nets and the dark piece at her stern are left off, at the owner's word. Her run under water is worked out. Plating bare (no `FIT`). |
| `ushakov_lines.py`, `ushakov_up.py`, `ushakov_guns.py`, `ushakov.py` | The Admiral Ushakov over the owner's three pictures, a camera solved for each: 273.6 m with a fold along her belt, the round bridge tower, slab and ball directors, two funnels under raked caps, quadruple 130, 45 and 25 mm. No plan of her is to be had; what the pictures do not show is worked out. Her plating is bare on purpose (no `FIT`), at the owner's word. |
| `stalingrad_lines.py`, `stalingrad_up.py`, `stalingrad_guns.py`, `stalingrad.py` | The Stalingrad, the battlecruiser, over the owner's one picture of her (port bow): a camera solved off where her guns stand, then deck edge, waterline, houses, tower, funnels, ducts and masts read through it. Her ends, her starboard side and what is under water are not in the picture: they are worked out, of a kind with the Ushakov's, whose 45s, 25s and helpers she uses. |
| `agano_lines.py`, `agano_bridge.py`, `agano.py` | The Agano as her class was in 1944: the Ōyodo's hull brought to her size and her weather decks read out of `oyodo.py`; her bridge tier by tier, her two high-angle twins, her aircraft deck over the fore tubes with its pierced side walls, her masts and her catapult of her own. |
| `dd_fine.py`, `yugumo.py` | The Yūgumo: the hull and the weather decks of `yukikaze.py`, with what the big destroyers of 1942 to 1944 share drawn in `dd_fine.py`: the closed bridge that spreads as it rises, the tripod foremast, the bow-tie platforms, the cutters' cradles. |
| `shimakaze.py` | The Shimakaze: `yukikaze.py` read at her own scale, her bridge with the comb of vanes under its windows, her forecastle deck carried aft over openings in her side, her long after house. |
| `special.py`, `fubuki_lines.py`, `fubuki.py` | The Fubuki on lines of her own. `special.py` has the Special Type's fittings: the A type gunhouse, the triple bank, funnels with two caps under wire domes, the cranked ventilators, the gallows. |
| `samidare_lines.py`, `samidare.py` | The Samidare: `yukikaze.py` read at her own scale with her break further aft, her bridge, her two after houses and the platform where her single 12.7 cm stood. |
| `old_cruiser.py`, `kuma_lines.py`, `kitakami.py` | The Kitakami: the lines of the 5,500-ton cruisers, drawn so that they stretch to their smaller sisters; what the old light cruisers share (the 14 cm single, the tall funnels, the slatted fan trunks, the mast platforms, the davits); her sponsons, her row of houses, her boat deck. |
| `tenryu.py` | The Tenryū: `kuma_lines.py` at her size, her round bridge, the open bank of three 53 cm tubes and the rolled mats lashed along a rail (`tubes3o` and `mats` in `old_cruiser.py`), her boat-deck house, her after house on its pillars. |
| `yubari.py` | The Yūbari: her swept funnel in one lofted trunk, the bridge heaped on its tripod, the twin 14 cm gunhouse, the twin bank of 61 cm tubes, the stage between her banks. Her underwater gear, break and quarterdeck are the Tenryū's, taken over by `_take`. |
| `hosho.py` | The Hōshō: her flight deck on its posts and lattices, the bridge under its fore end with a wing either side, three funnels let down along her starboard side, her boats between hangar and deck's edge. Her deck's plate, girders, edges and nets are the Ryūjō's makers (`_r`). |
| `soryu.py`, `soryu_lines.py` | The Sōryū: the makers a carrier with an island and down-turned funnels wants (hangar walls and what hangs on them, sponsons, tubs, the funnels, the walk along her deck's edge), written on her own numbers so that the Shōkaku and the Taihō can take them over with `_lift`; her island in three rounded stages, glazed compass bridge, open bridge and director. |
| `shokaku.py`, `shokaku_lines.py` | The Shōkaku as she was from the summer of 1942: her flight deck on its sponsons and walks, her island (two houses, the compass bridge in its bulwark, the air look-out, the radar's room), the searchlight's tower and the director's tub outboard of it, her lattice mast. What is made as the Sōryū's is taken over from `soryu.py` with `_lift`. |
| `taiho.py`, `taiho_island.py`, `taiho_lines.py` | The Taihō as commissioned in March 1944. Her side is one shell up to her flight deck, so `UPY` is only the height at which what hangs on it begins; `swell` is where it stands out to carry her island. `taiho_island.py` holds the island's makers: two storeys, look-outs' platform, compass bridge, deckhouse, air look-out, tripod mast, funnel, `curtain`. |
| `massachusetts.py`, `massachusetts_lines.py` | The Massachusetts in 1945. Written in metres from the middle of her length. `H1`, `H2`, `B3` are the walls of her three decks of houses, `D1` to `D5` the decks over them; her hull is sections in metres with two folds (`knots`) along the shelf over her armour. |
| `usn_fine.py`, `usn_walls.py` | The American guns, directors and pits drawn piece by piece; `Wall`, which walks a deckhouse's wall and hangs doors, scuttles, lockers, hoses, floats, ducts and pipes on it both sides, keeping count of what is where; `hood`, a funnel's hood with its open throat. |
| `alaska.py`, `alaska_lines.py` | The Alaska in 1945. Written in metres from the middle of her length. `H1`, `H2`, `H3` are the walls of her three decks of houses forward, `D5` the deck over her after ones; `tower_` is her tower, its shut-in gallery and the open one. |
| `usn_decks.py` | What the American ships carry on their sides, their forecastles and their quarterdecks: `Ship(L, f)` lays ground tackle, lifelines, hatches, floats and screens on any hull; `round_funnel`, `pole_mast`, `crosstree`, `horn_mast`. |
| `cleveland.py` | The Cleveland in 1942. Written in metres from the middle of her length, on the Fargo's lines. `HF`, `H2` are the walls of her houses forward, `P3` her closed bridge, `L4`, `N4` the edge of her open one, `Q5` the lookouts' place between her directors. |
| `brooklyn.py` | The Brooklyn in 1945. Written in metres from the middle of her length, on the Wichita's lines. |
| `usn_late.py` | The American navy's after-war fittings: the rapid-fire 8-inch triple `turret8rf`, the twin 3-inch/50 `three50f`, the Mk 54, 56 and 63 directors, `cone_tower`, `dish`. |
| `desmoines_lines.py`, `desmoines.py` | The Des Moines in 1948: her lines and her model, in metres from the middle of her length. |
| `indianapolis_lines.py`, `indianapolis.py` | The Indianapolis in July 1945: her lines with the break in her forecastle, and her model, in metres from the middle of her length. |
| `usn_std.py` | The old battleships' guns and fittings: the 16-inch/45 and 14-inch twins and triples (`turret16c`, `turret14c`, `turret14n`, `turret14p`, `turret14t`), `five51`, `three50s`, `basket` masts, `tripod`, `control_top`, `drum_dir`, `post_crane`. |
| `maryland_lines.py`, `maryland.py` | The Maryland in 1943-44: her lines and her model, in metres from the middle of her length. |
| `tennessee_lines.py`, `tennessee.py` | The California in 1944: her blistered lines and her model. |
| `pennsylvania_lines.py`, `pennsylvania.py` | The Pennsylvania in 1942: her lines and her model. |
| `newmexico_lines.py`, `newmexico.py` | The New Mexico in 1942: her lines and her model. |
| `texas_lines.py`, `texas.py` | The Texas in 1945: her lines and her model. |
| `usn_dome.py` | The Maine's guns: the quadruple 16-inch/50 `turret16v`, the round-shouldered twin 5-inch/54 `five54d`, the domed twin 3-inch/50 `three50d`; `plated_tower`. |
| `maine.py` | The Maine: her model, on the Montana's lines. |
| `gato.py` | The Gato in 1942: a copy of the Balao with her own fairwater, gun and shears. |
| `hornet_lines.py`, `hornet.py` | The Hornet in October 1942: the Yorktowns' lines without the Enterprise's blister, and what was her own: her bridges, her tripod and its top. |
| `usn_cv.py` | What the American fleet carriers have alike: `Carrier` (the flight deck on its girders, its ends rolled down, the galleries with their light guns, the hangar's walls and curtains, sponsons, the deck-edge lift's rails, lattice masts), `director_pit`, `glass_rail`. |
| `essex_lines.py`, `essex.py` | The Essex in 1944-45: her lines and her model. |
| `lexington_lines.py`, `lexington.py` | The Lexington in May 1942: a battlecruiser's lines and her model. |
| `midwaycv_lines.py`, `midwaycv.py` | The Midway in 1945: her lines and her model. |
| `evarts_lines.py`, `evarts.py` | The Evarts in 1944: her lines and her model. |
| `higgins.py` | The Higgins boat, an LCVP: ply hull, steel ramp, two Brownings. |
| `lcm.py` | The Landing Craft Mechanized, an LCM(8) of seventy-four feet. |
| `pt.py` | The PT boat, an Elco eighty-footer. |
| `merchant.py` | What the two merchantmen have alike: hatches, winches, booms, masts, boats. |
| `liberty_lines.py`, `liberty.py` | The Liberty ship in 1944: her lines and her model. |
| `victory_lines.py`, `victory.py` | The Victory ship in 1945: her lines and her model. |
| `panzer.py`, `panzer_up.py`, `spee.py`, `scheer.py` | What the two panzerschiffe share, their upperworks, and each. |
| `hipper.py`, `hipper_up.py` | The Admiral Hipper late in the war; all that stands on her deck is in the second. |
| `beowulf.py`, `frithjof.py`, `hagen.py`, `hildebrand.py` | Four ships the Kriegsmarine drew or talked of and never built. |
| `grafzeppelin_lines.py`, `grafzeppelin.py` | The Graf Zeppelin: her lines and her model. |
| `zerstoerer.py` | What the German destroyers have in common: the 12.7 cm behind its shield, funnels, davits, charge rails, mine rails, screw guards, a director, `Ship` (scuttles, strakes, anchor gear). |
| `z1_lines.py`, `z1.py`; `z57_lines.py`, `z57.py` | The Z1 and the Z-57: their lines and their models. |
| `type7.py`, `type7c.py`, `type7c41.py` | The Type VII boats: one skin from `half(z, y)`, planes, casing, tower; then what is each boat's own. |
| `superbb_lines.py`, `superbb.py` | What the Tillman and the Oregon share: their lines, the Iowas' tower and funnels on them, their 24-inch and 18-inch turrets. |
| `tillman.py` | The Tillman: what is hers alone. |
| `oregon.py` | The Oregon: what is hers alone, her lattice mast and raked tripod. |
| `usn_modern.py` | The Navy's fittings and guns since the 1960s: Phalanx, Mk 29, Mk 49, Mk 45, Mk 38, Mk 32, Harpoon canisters, Mk 41 cells, dishes, domes, the SPS-48, 49 and 67, SPY-1, SPG-62, SLQ-32; `Face`, a wall that leans. |
| `missouri.py`, `missouri_up.py` | The Missouri in 1991 (Remodeled): the Iowa's hull; her bridge, funnels, masts and missile decks traced off the owner's pictures. |
| `ticonderoga_lines.py`, `ticonderoga.py` | The Ticonderoga: her lines, her model, the Mk 71 and the 76 mm. |
| `burke_lines.py`, `burke.py` | The Arleigh Burke: her broken-decked lines and her model. |
| `supercv.py` | What the Nimitz and the Gerald R. Ford have alike: `Big` (the flight deck's plate and edge, the lifts' wells, the flared plating under it, the walk, rafts and nets at its edge, sponsons, the bays and doors in her sides, her fantail, shafts and rudders), `block_`, `gallery_`, `numbers`. |
| `superdeck.py` | `Deck`: how a big American carrier's flight deck is painted, and the writer of its data. |
| `nimitz_lines.py`, `nimitz.py`, `nimitz_deck.py` | The Nimitz: her lines, her model, her deck's paint. |
| `ford_lines.py`, `ford.py`, `ford_deck.py` | The Gerald R. Ford: the Nimitz's lines drawn out over a greater bulb, her model, her deck's paint. |
| `agincourt_lines.py`, `agincourt.py`; `revenge_lines.py`, `revenge.py`; `implacable_lines.py`, `implacable.py` | HMS Agincourt, Revenge and Implacable: their lines and their models. |
| `county_lines.py`, `county.py`; `ajax_lines.py`, `ajax.py`; `dido_lines.py`, `dido.py` | HMS County (the Sussex), Ajax and Dido. |
| `tribal_lines.py`, `tribal.py`; `hclass_lines.py`, `hclass.py`; `uclass3.py` | HMS Tribal and H-class, the U-class III submarine. |
| `rndd.py`, `rncr.py` | British destroyers' guns, pom-poms, tubes and directors; the cruisers' 8-inch and 6-inch twins. |
| `catapult.py` | The Kure Type 2 No.5 catapult that every ship's working catapult is drawn as: girder, turntable and car, filed by `build/prepare-catapult.mjs`. |
| `yodo_lines.py`, `yodo.py` | The Yodo, never built: the Tone's hull drawn out to 221 m and her upperworks, with the Suzuya's turrets at either end; what she shares is read out of `tone.py` and `suzuya.py`. |
| `oyodo_lines.py`, `oyodo.py` | The Ōyodo in 1943, off the photograph of her at Kure square off her side: her hull the Tone's lines brought to her size, her hangar and one great catapult; her masts and the head of her tower are the Tone's, read out of `tone.py`. |
| `akagi_lines.py`, `akagi.py` | The Akagi from Pearl Harbor to Midway, off photographs of her from the air, from abeam, from ahead and from her own decks: a battlecruiser's hull carried up to one long flight deck that falls away aft, her island in its padding to port, her great funnel turned down over the water. |
| `ryujo_hull.py`, `ryujo_up.py`, `ryujo.py` | The Ryujo as she was first built, six 12.7 cm twins and all, every piece of her drawn over the owner's five pictures of her. `ryujo.py` and `ryujo_lines.py` keep the first model's pieces, which the Hosho, Shinano, Shokaku, Soryu and Taiho are put together with. |
| `shinano_lines.py`, `shinano.py`, `shinano_island.py` | The Shinano as she commissioned, off her trials photograph and Shizuo Fukui's side view; drawn a second time on 26 Dec 2026, part by part, to `SHINANO-SPEC.md` (written first). Her island, funnel and mast are in their own file; `count_shinano.py` counts what is on her against the specification |
| `fine.py`, `ijn_fine.py` | the finer making the second pass works with: framed windows, splinter skirts, hooded inlets, flanged pipes, lattice masts, cupolas, tubs with their ribs and lockers, lapstrake boats with all in them, davits, blocks and hooks, aerials with their eggs; the Imperial Navy's 12.7 cm twins (open-backed and under a smoke hood), 25 mm mounts and rocket racks drawn piece by piece on their outsides |
| `mounts/`, `ijn_mounts.py`, `refit.py` | the Imperial Navy's mountings drawn rivet by rivet off photographs and arrangement drawings: the 12.7 cm twin and the 25 mm triple in their closed gun houses (on no ship yet) and the 12 cm rocket launcher (the Hyuga's); the 46, 41, 36, 20.3 and 15.5 cm turrets, the Kageros' 12.7 cm twin and the 61 cm torpedo tubes (on no ship yet); `refit.py` puts one into a finished ship's `.glb` and leaves the rest of her as it was |
| `kms_mounts.py` | the Kriegsmarine's, the same way: the 38, 28, 20.3 and 15 cm turrets, the 10.5 cm and 3.7 cm twins, the 2 cm Flakvierling, the destroyers' 12.7 cm gun and the 53.3 cm torpedo tubes (all on no ship yet) |
| `rn_mounts.py` | the Royal Navy's, the same way: the 15, 14, 16, 8, 6 and 5.25-inch turrets, the 4.7 and 4-inch twins, the eight-barrelled pom-pom and the 21-inch torpedo tubes (all on no ship yet) |
| `mn_mounts.py` | the Marine Nationale's, the same way: the 380, 330, 203 and 152 mm turrets, the 138.6, 100 and 37 mm guns and the 550 mm torpedo tubes (all on no ship yet) |
| `rm_mounts.py` | the Regia Marina's, the same way: the 381, 320, 203 and 152 mm turrets, the 120, 100, 90, 37 and 20 mm guns and the 533 mm torpedo tubes (all on no ship yet) |
| `xn_mounts.py` | the navies with a ship or two in the game, the same way: De Ruyter's 150 mm twin and single, her 40 mm Bofors and 12.7 mm twins, the San Martin's 152 mm twin |
| `vmf_mounts.py` | the Soviet fleet's, the same way: the 305, 180 and 152 mm turrets, the 130, 100, 85, 45 and 37 mm guns and the 533 mm torpedo tubes (all on no ship yet) |
| `usn_mounts.py` | the United States Navy's, made the same way: the 20 mm Oerlikon on its Mark 4 pedestal and the twin and quadruple 40 mm Bofors with their platforms, the twin 5-inch/38 gun house, the 21-inch quintuple torpedo tubes hooded and open, the four-canister Harpoon launcher, the Mark 41's lids by eight and by thirty-two, the Phalanx early and late, the battleship, large cruiser and cruiser turrets from the Iowa's 16-inch to the Brooklyn's 6-inch, the 5-inch singles (/38 closed and open, /25, /51), the quadruple 1.1-inch, the twin 3-inch/50, the triple and quadruple torpedo tubes (on no ship yet) |
| `roma_lines.py`, `roma_up.py`, `roma_fc.py`, `regia.py`, `roma.py` | RN Littorio (`roma` in the files: she was the Roma in the game till 2 Jan 2027), over the owner's three pictures, a camera solved for each: the round bridge tower storey by storey, the directors, funnels, after tower, boats, the forecastle with its bands, anchors and cables, the quarterdeck with its catapult and crane, her screws and rudders. Her side leans in to a deck edge a metre or two narrower than her waterline. Nothing is hung on her walls that the pictures do not show (`skip` in `FIT`). The name and the eagle on her stern in the pictures are left off. `regia.py` is the Italian navy's guns, and other Italian ships take `scuttle`, `strake`, `sight`, `one_anchor`, `solid`, `round_` and `catapult_seat_low` from `roma.py`: keep those |
| `trento_lines.py`, `trento.py`, `trento_up.py` | RN Trento, (Remodeled) off the owner's photographs of her (January 2027); her 100 mm, 37 mm and 20 mm are in `regia.py` |
| `doria_lines.py`, `doria.py` | RN Andrea Doria: the US Navy's recognition plate of her class of 1943 (ONI 202), photographs of her at Malta in September 1943 and of the Caio Duilio |
| `borgia43_lines.py`, `borgia43.py`, `borgia_up.py`, `borgia_guns.py` | RN Cesare Borgia, never built: laid out over five pictures of her that the owner supplied (see below). `borgia.py` and `borgia_lines.py` are her first script, which the Morosini still takes parts from |
| `aquila_lines.py`, `aquila.py` | the carrier Aquila, off the photographs of her from 1943 to 1951 |
| `morosini_lines.py`, `morosini.py` | the battleship Francesco Morosini, finished and rebuilt as she never was, on the Caracciolos' published sizes |
| `sanmartin_lines.py`, `sanmartin.py` | ARA San Martín, never built: the Fargo's hull grown to 200 m, upperworks laid out for the game with two funnels |
| `chapayev_lines.py`, `chapayev.py`, `soviet.py` | the Chapayev: her lines between her published figures and photographs of her sisters; the Soviet cruisers' 152 mm triple, 100 mm twin, 37 mm twin and directors |
| `soldati_lines.py`, `soldati.py`, `regia_dd.py` | the Soldati: laid out over the owner's pictures of her; the Italian destroyers' 120 mm twin, triple tubes, 20 mm and 13.2 mm twins |
| `kirov_lines.py`, `kirov.py`, `kirov_guns.py` | the Kirov as rebuilt by 1953: laid out over the owner's two pictures of her; the Soviet 180 mm triple and single 100 mm, her director |
| `repulse.py` | the Repulse, over the owner's five pictures of her; her upperworks are `repulse_up.py`, her bow and sheer `repulse_lines.py` |
| `surcouf.py` | the Surcouf, hull and all: laid out over the owner's two pictures of her; her 203 mm turret and her 13.2 mm guns |
| `napoli_lines.py`, `napoli.py`, `napoli_guns.py` | the Napoli, a cruiser that never was: laid out over the owner's pictures of her; her 254 mm and 152 mm triples and the closed 37 mm twin |
| `soyuz_lines.py`, `soyuz.py`, `soyuz_bridge.py`, `soyuz_after.py`, `soyuz_guns.py` | the Sovetsky Soyuz as she might have been finished: laid out over the owner's three pictures of her; her 406 mm triple, her 152 mm and 100 mm twins, the 37 mm quad in its round house, her directors |
| `sevastopol_lines.py`, `sevastopol.py`, `soviet_big.py` | the Sevastopol of Project 69, never launched: off a small published copy of the design's drawing; the 305 mm triple, the 152 mm and 100 mm twins, the 37 mm quadruple |
| `arkhangelsk_lines.py`, `arkhangelsk.py`, `rsov.py` | the Arkhangelsk (HMS Royal Sovereign as lent in 1944), off the plan of her in Warships To-day (1936) and a wartime photograph from the air; her guns |
| `kuznetsov_lines.py`, `kuznetsov.py`, `kuzguns.py`, `kuznetsov_deck.py` | the Admiral Kuznetsov: no plans of her are public, so her lines, deck edge and ramp were solved from five photographs of her at once (where each camera stood, then every point seen in two of them); `kuznetsov_deck.py` paints her flight deck and makes her lifts |
| `tiger_lines.py`, `tiger.py`, `rnguns.py` | HMS Tiger as she might have been rebuilt: her length, breadth and draught are the ship's of 1914; her bridge is laid out on measurements of the game's old Warspite (KojfDiscord's model; the owner's asking), in flat plates and hard edges; the Royal Navy's guns |
| `northcarolina_lines.py`, `northcarolina.py` | USS North Carolina as she was in September 1944: off the Navy's outboard profile of her class, a plan of her in 1942 and the yard's photographs; her sections are worked out from the Montana's, between her own keel, belt and deck |
| `louisiana.py` | USS Louisiana (BB-71), the last of the Montanas: her class's drawing with her own turrets, bridge, directors, masts and light guns |
| `puertorico_lines.py`, `puertorico.py` | USS Puerto Rico, off the General Board's preliminary design CA2-D of January 1940, finished as the Alaskas were in 1944 |
| `usn_battleship.py` | the American fast battleships' shared fittings: the triple 16-inch turret, the main battery's director, their towers, tapered casings and funnel caps |
| `fitout.py` | what a yard hangs on her once her plates are up: cable runs, pipes, vent trunks, storm rails, hose racks, lamps, lockers, the seams of her plating, the beams under every platform, and the instruments and teak gratings of an open bridge. `run.py` calls it for a ship with a `FIT` |
| `stands.py` | after a refit: takes the ground under those instruments out of where a man can walk on her bridge wings (`bridgeSpots.js`) |
| `decks.py` | the deck fittings big ships share, laid on any hull: `Deck(lines, camber)` puts chocks, bitts, lifelines, barbettes, Bofors towers, boats at their davits and shafts on her |
| `sheet.py` | writes a ship's mountings onto her datasheet off the seats she is modelled with, and the arcs measured there |
| `run.py` | builds a ship and writes her `.glb`; draws her, or one mounting alone |
| `prepare.mjs` | cuts a ship for the game (called by `build/prepare-<ship>-hull.mjs`) |

    pip install bpy
    python build/ships/run.py fletcher assets/models/USS-Fletcher-blender.glb [--look dir]
    python build/ships/run.py --gun usn:dp30 dir       # one mounting, from three sides
    node build/brand.mjs assets/models/USS-Fletcher-blender.glb
    node --max-old-space-size=8000 build/prepare-fletcher-hull.mjs

After that `python3 build/ships/sheet.py fletcher` (a ship with a `SHEET`), then as for any
ship whose model changed (CLAUDE.md): `build/survey-arcs.mjs` (its `--json` lines go back to
`sheet.py`),
`sternGearFits.js`, `build/bridges/`, `lampSeats.js`, `hull.funnels`,
`build/prepare-hitboxes.mjs`, her tests.

**Her bridge and upperworks (24 Dec 2026, owner's asking: "ultra detail", as the best models show).**
Every ship carries `FIT = dict(seed=her number, dense=1.2 to 1.6, bridges=(the pieces her watch
stands on))`. `fitout.fit` looks over each wall, screen and deck she was built with (`P.prism`,
`P.wall` and upright `P.lathe`s note themselves), finds by rays where it is bare and where someone
outside can see it, and fits it out; doors, scuttles, ladders and a gun's swing are left clear, and
an instrument leaves 0.9 m to walk by. What it hangs there is off the Navy's close photographs
(USS Alabama's forward superstructure, December 1942, 80-G-K-495, shows nearly all of it). A wall
drawn with `loft` is not seen by it: fit that by hand. It adds a sixth to a third to her triangles
(Fletcher 263,000 to 310,000 in her model, Iowa 740,000 to 1.0 million); the game's coarser copies
drop them again a few hundred metres off. Then `stands.py`, hitboxes, her tests. By hand besides:
window frames, flag bags with their coloured hoists, lookouts' chairs, lamps, halyards, radars.

**Rules.** Drawings and photographs of the time only; for a ship never built, her design
papers. The old meshes and pictures are never opened, measured or traced. Steel decks on
American destroyers and carriers, wood where a ship had it. Paints by material name
(`run.py`, `prepare.mjs`), in the Satsuma's colours. Faces look outward: `run.py` turns
closed skins out by themselves, single plates are wound by hand (`facing` in `usn.py`).
Searchlights and screws are not drawn: the game puts on its own, which train and turn.

## USS Fletcher

As completed in 1942: round bridge, high director, five single 5"/38, ten 21-inch tubes,
a twin Bofors aft, six Oerlikons, six K-guns, two stern tracks.

*Measured* off the Navy's Booklet of General Plans for USS Sigsbee (DD-502), a round-bridged
sister, in frames of 21 inches and feet over the base line: the hull (nine cross sections,
stem, stern, sheer), every deck and deckhouse, both stacks and their rake, the mast, the
seats of the guns, tubes, boats, cranes, rafts, K-guns and tracks, the shafts, struts and
rudder. *Worked out* from photographs and ordnance outlines: the early light battery's
places (the plans show her sister's later one), the shapes of doors, vents, reels and
lockers, the bridge wings' instruments, the rigging. Her number is painted on, 445.

*Moved*: the K-guns stand a metre and a half to two further aft than the plan has them,
because the game's anti-submarine fight is balanced on how long a pattern they lay; and
the after torpedo crane is stowed low, clear of mount 53's muzzle.

258,000 faces with her mountings; 300,000 as the game builds her, her insides included
(the model she replaces: 239,000).

## USS New Orleans

As Mare Island left her in March 1945: the cut-down bridge, two raked funnels, three triple
8-inch, eight 5-inch/25, six quadruple Bofors, twenty-six Oerlikons, one catapult (starboard)
and one crane (port).

*Measured* off the Navy's Booklet of General Plans for her sister San Francisco (CA-38,
October 1944), in frames of four feet and feet over the base line: the hull (twenty cross
sections, stem, stern, both decks' sheer), every deck, platform and house, the funnels and
masts, the seats of the guns, directors, boats, crane, silos and searchlights, shafts, struts
and rudder. *Off the yard's photographs of her own* (8 March 1945): the round-fronted turrets,
the catapult and the crane she had lost, the wind deflector of her open bridge, the rafts and
nets. *Worked out*: her after radar dish, her deck fittings' exact places, her rigging. Her
number is painted on, 32.

428,000 faces with her mountings.

## USS Pensacola

As she fought in the autumn of 1942, from Midway to Tassafaronga: a twin 8-inch under a
triple at each end, tall tripods, eight 5-inch/25, four quadruple 1.1-inch, eight
Oerlikons, a catapult on its silo either side, the crane on its tripod.

*Measured* off the Navy's Booklet of General Plans for her own self (August 1941), in frames
of four feet and feet over the base line: the hull (its bulb, its full counter, the deadwood
between her shafts) off the outlines of her hold, platforms and decks and her two profiles;
every deck, platform and house, the tripods and funnels, the seats of the guns, directors,
boats, silos, crane and searchlights, shafts, struts and rudder. *Off photographs of 28
September and December 1942*: the cowl on her fore funnel, the drums of her foretop and
director, the Mk 3 and Mk 4 radars, the CXAM, the shields' height, the big rafts under her
sponsons. *Worked out*: the Oerlikons, put where the plan has her half-inch guns; the bilges
between the outlines; her deck fittings' exact places; her rigging. Her number is painted on, 24.

428,000 faces with her mountings.

## USS Baltimore

As she left Mare Island in October 1944: three triple 8-inch, twelve 5-inch/38 in six twins,
twelve quadruple Bofors, twenty-four Oerlikons, the SK's bedspring over her foretop, two
catapults on her quarterdeck and the pair of cranes at her square stern.

*Measured* off the Navy's Booklets of General Plans for her own self (CA-68, 1943: her
bridges, hold and inner bottom) and for her sister Saint Paul (CA-73, the same yard: the
profiles, decks and cross sections, without what was changed after the war), in frames of
four feet and feet over the base line: the hull (nine cross sections, the outlines of her
decks and platforms, both ends), every deck, bridge and house, the funnels, masts and
directors, the seats of the guns, the hangar's hatch, crane, shafts, struts and rudder.
*Off photographs of her own* (April, June and September 1943, October 1944): the light guns'
towers and tubs, the drums and screens of her bridge, the Mk 34 and Mk 37 directors with
their radars, the quad on her forecastle, the cranes' holed plates, the turrets' faces.
*Worked out*: the Oerlikons' exact places, where the tubs in the photographs leave room for
them; her after radar dish; her deck fittings; her rigging. Her number is painted on, 68.

519,000 faces with her mountings; the model she replaces was as heavy.

## USS Atlanta

As she lay in the South Pacific in October 1942, three weeks before she was lost: sixteen
5-inch/38 in eight twin mounts, two quadruple banks of 21-inch tubes, four quadruple
1.1-inch and eight Oerlikons, a Mk 4 radar on each of her directors.

*Measured* off the Navy's Booklet of General Plans for her class (Reno, CL-96, 1946: the
outboard profile, the superstructure deck, the levels over it and the bridges), in frames of
four feet and feet over the base line: her sheer, both her ends, her keel, skeg, shafts and
rudder, every deck, house, funnel, mast, director and the seats of her centreline guns.
*Off photographs* of her own (her launch, September 1941; trials, November 1941; May and
October 1942) and of her sisters Juneau, San Juan and San Diego: her waist mounts, her tubes,
the round windows of her pilothouse on one curve with the house under it, the 1.1-inch tubs,
the boat crane stowed against her fore funnel, floats, the caps of her funnels, her yards.
*Worked out*: her cross sections. The booklet has none, so the body is drawn through her
beam, the breadth her houses and passages need and the shape in the launching photograph,
and comes to 8,700 tons at 20 feet; the Oerlikons' places; her deck fittings; her rigging.
Her number is painted on, 51.

381,000 faces with her mountings.

## KMS Bismarck

As she sailed in May 1941, when she sank the Hood: eight 38 cm in four twins, twelve 15 cm
in six, sixteen 10.5 cm in eight, sixteen 3.7 cm in eight, twelve single 2 cm and the two
fourfold ones she took aboard that spring; her Baltic stripes painted out.

*Measured* off the plate of her class in the American navy's recognition book of August 1942
(ONI 204) and her builders' figures: her length, beam and draft, her decks' heights, her
turrets' and directors' places. *Off photographs* of her fitting out at Blohm & Voss and at
Gotenhafen: her tower and its three platforms, the conning tower and open
bridge, the funnel, its cap and lamp platform, the cranes, boats, hangars and catapult, the
fittings of her walls. *Her guns* off ordnance figures, photographs of the class's turrets, a
15 cm turret of the Gneisenau's that still stands in Denmark; only her middle 15 cm turrets have
a rangefinder. Her eight 10.5 cm are all on the LC/31 mounting, at the owner's asking: her after
four were in fact on the later LC/37 (`flak105b` in kriegsmarine.py, off its instruction drawing). *Worked out*: her body
between her known outlines, the lengths of some houses, her deck fittings, her rigging. At
the owner's asking the shapes of her guns, tower and bridges were also drawn after the pictures of a
KMS Bismarck shown on Sketchfab (kms-bismarck-battleship-b6e5641126a248f39e37a0bf60663fe0); its file
was not downloaded, opened or used.

946,000 faces with her mountings. Her kit is `kriegsmarine.py`, for every German ship.

### Her upperworks (2 January 2027)

`bismarck41.py` puts her together and `bismarck_up.py` draws her upperworks, traced off five pictures the owner supplied: where each picture's
camera stood was worked out first, then every height and outline was read through it. `python build/ships/run.py bismarck41
assets/models/KMS-Bismarck-blender.glb`, then `sheet.py bismarck:bismarck41`.

Her deck's outline abaft her mainmast, and her sister's, was drawn again the same day off a picture from over her
that the owner supplied: one even curve in to a narrow, rounded stern (`EDGE` and `plan` in `bismarck_lines.py`).

## KMS Tirpitz

Traced off the owner's five pictures of her the same way (2 January 2027): `tirpitz43.py` puts her together, `tirpitz_up.py` draws her upperworks. Her
hull, its fittings and its ends are her sister's, fuller amidships by her pictures. *Measured* off the pictures: her bridge, tower, foretop and radars,
funnel and its two lamp niches, houses, masts, directors, boats, cranes, and every gun's place. *Worked out*: the crane's gallows, drawn lower than it is so that
the catapult's car passes, and the recess in her side behind the first 15 cm, which the pictures hide.

720,000 faces with her mountings.

## RN Cesare Borgia

Traced off the owner's five pictures of her (2 January 2027), each picture's camera worked out from points on her first. `borgia43_lines.py` is her
hull, `borgia43.py` puts her together and lays the red and white bands into her deck, `borgia_up.py` draws her upperworks and `borgia_guns.py` the guns and
tubes that are hers alone. *Measured* off the pictures: her hull and decks, her round tower with its windows, galleries and director, both funnels with their
hoods and galleries, the two masts, the columns and lamps between, her after house and tower, her boats, every gun's place, and the slant and width of
every band. *Worked out*: what the pictures hide behind her upperworks, the wheelhouse's inside, her bottom forward of her shafts. Her catapult's girder is
the game's own, on her turntable and curved rail, as it has to train.

450,000 faces with her mountings.

Her hull's sections, stem, stern and deck edge, and where her deck fittings stand, were then set off three further pictures the owner supplied: straight above, straight from the side and on her bow.

## KMS Scharnhorst

**2 Jan 2027:** her upperworks are `scharnhorst_up.py`'s now, traced off the owner's four pictures. Keep what stands on deck within 8 m of her 15 cm twins under 7.3 m:
two lockers at 8.9 m had left the forward ones no arc at all.

As she was in the autumn of 1943, with her Atlantic bow and tripod mainmast: nine 28 cm in three triples,
twelve 15 cm in four twins and four shielded singles, fourteen 10.5 cm, sixteen 3.7 cm, seven fourfold
2 cm and ten single, and a triple bank of 53.3 cm tubes either side.

*Measured* off Alexpl's three-view drawing of her in 1943 (Wikimedia Commons, CC BY 2.5): her deck's
outline and sheer, the places of her guns, houses, directors, masts, cranes and boats, the heights of
her decks; checked against the American navy's recognition profile (NH 42204, with its scale). *Off
photographs*: her turrets (NH 101571, NH 97538), the wind-bracketed bridge wings, the tower, the cap
(NH 97504, NH 101558, NH 71392). *Off the published sizes of the guns*: the lengths of her 28 cm, 15 cm
and 10.5 cm. *Worked out*: her body below water (34,700 cubic metres at 9.1 m), the places of her screws
across her, the fittings of her walls, and the pair of fourfold 2 cm on her quarterdeck. Her 15 cm single
and the triple bank of tubes are new in kriegsmarine.py, with her 28 cm triple.

906,000 faces with her mountings.

## S-100

As the boats of her type were in 1944: the armoured Kalotte over her bridge, a 3.7 cm Flak M42 aft, a
2 cm twin amidships, a 2 cm single in the well of her forecastle, two 53.3 cm tubes and two spare torpedoes.

*Measured* off a side view and a deck plan of the S-100 type (warhistory.org), set to her builders'
figures. *Off photographs and paintings*: the scoop her torpedoes leave through, the Kalotte's plates
and slits, her three screws and three rudders. *Worked out*: her sections (115 cubic metres), the inside
of her bridge, what stands on her casings. Her hull is lofted in the script itself, not by hullform.py.
She is sealed along her bottom alone (`edgeSeal` in her prepare script): the whole of her was too fine for it.

91,000 faces with her mountings.

## KMS Großer Kurfürst

**2 Jan 2027:** her upperworks are `kurfurst_up.py`'s now, traced off the owner's four pictures (cameras solved off her guns, masts and directors; plain plate, flat-faced bridge).
The older drawings in `kurfurst.py` stay because `hannover.py` borrows some of them. In the pictures no catapult is to be seen; hers stays at z -109, as she flies scouts.

The H-41, never laid down: twelve 42 cm in four triples, eight 15 cm in four twins, twenty 12.8 cm in ten
twins, eight 5.5 cm twins, six 3.7 cm twins, four fourfold 2 cm and eight single.

*Measured* off the general arrangement of the H class as settled in 1939 (side and plan) and the navy's own
1:500 sheet, stretched to the H-41's 282 metres: her decks and houses, funnels, tower, directors, lamps, boats,
cranes and hangars, and where her guns stand. *Worked out*: her triple turrets (the design has twins; three
guns to a turret is the game's own ship), the 12.8 cm in the places of the design's 10.5 cm and foremost
15 cm, the light guns, her sections (71,400 cubic metres at 11.1 m), the fittings of her walls. Her catapult
stands ten metres further aft than drawn, clear of her longer guns' muzzles.

1,076,000 faces with her mountings.

## KMS Hannover

The H class as the navy's third draft had it, "Entwurf III, 4-Turm-Schlachtschiff Typ H": eight 50.8 cm in four
twins, thirty-two 12.8 cm in sixteen twins, twelve 3.7 cm twins.

*Measured* off that draft (side and plan), carried up to 277.8 metres: her single funnel with its uptakes aft,
her tower in tiers, the trunk aft that carries her lamps and mainmast, her directors, hangars and cranes, and
where her guns stand. *Worked out*: her 50.8 cm turrets, the 12.8 cm in the places of the draft's 15 cm and
10.5 cm (and one more a side abreast Bruno), her catapult, which the draft doesn't show, her sections (63,100
cubic metres at 10.5 m), the fittings of her walls.

990,000 faces with her mountings.

## HMS Hood

(2 Jan 2027: everything over her decks is now `hood_up.py`, traced off the owner's pictures of her; where a height below differs, that file is right.)

As she sailed in May 1941: eight 15-inch in four twins, seven twin 4-inch, three eight-barrelled pom-poms, five
UP mountings, two submerged 21-inch tubes. `royalnavy.py` holds the navy's guns, hers the first.

*Measured* off the yard's sheer drawing (her lines, the break of her forecastle, her sections) and her general
arrangement as corrected to 1931 (conning tower, bridge, funnels, after control, mainmast, boats), with her fit of
1941 off a side view and plan of that year: the 4-inch twins on her shelter deck, the UPs, the after pom-pom's
platform, the lowered topmast, the lamps. *Worked out*: her walls' fittings, the insides of her bridge.

Her sections come to 42,300 cubic metres at 9.0 m, 1.6 per cent over her sheet's weight.

## HMS King George V

As she was in 1943, her two hangars and her Walruses still aboard: ten 14-inch in two fours and a pair, eight 5.25-inch
twins, eight eight-barrelled pom-poms, twenty-three Oerlikons.

*Measured* off the yard's body plan of 1938 (her sections, the ledge over her belt) and her profile as fitted, 1941 (every
height, her turrets in profile, her directors, masts, funnels, cranes), with the widths of her houses, her boats and what
stands on her decks off a coloured side and deck plan. *From photographs*: her turrets' faces and roofs, the 5.25-inch, her
bridge's front. *Worked out*: her walls' fittings, the insides of her bridge.

Her sections come to 41,400 cubic metres at 9.9 m, within half a per cent of her sheet's weight.

Her upperworks are `kgv_up.py` (2 Jan 2027, owner's asking), traced off five of the owner's photographs through solved cameras: her
bridge's flat front and hard corners, the fluted shelf round her compass platform, the two screened galleries, the armoured and
high-angle directors on their pierced pedestal, the boat-shaped platforms, funnels, after house, boats, masts and the round gun stands
on her decks. Her plating is left plain, as in them. The old functions in `kgv.py` stay: other British ships import them.

## HMS Rodney

**Drawn afresh, 2 January 2027**: her upperworks are `rodney_up.py`, laid out over five pictures of the Nelson the owner supplied (looked at and measured
as pictures; no model opened). Late in the war: forty-one Oerlikons, six pom-poms. What follows tells of her first model; her hull is still that one's.

As she was in 1942: nine 16-inch in three triples, all before her tower, twelve 6-inch in six twins, six open 4.7-inch,
six eight-barrelled pom-poms, forty-three Oerlikons, two submerged 24.5-inch tubes in her bow.

*Measured* off the yard's profile as fitted, 1928 (every height, her turrets, tower, funnel, masts, boats, screws and
rudder), and off a coloured plate of 1942 with both her sides, her plan and her ends (her deck line, the widths of her
houses, her directors, screens and light guns). *From photographs*: her turrets' faces and roofs, the front of her tower.
*Worked out*: her sections (the King George V's of the same yard and years, brought to her outline), her walls' fittings.

Her sections come to 37,900 tonnes at 9.45 m, within half a per cent of what she weighed.

833,670 faces with her mountings.

## HMS Fiji

As she was in the spring of 1941: twelve 6-inch in four triples, eight 4-inch in four twins, two eight-barrelled pom-poms,
two fourfold half-inch (drawn, not on her sheet), six 21-inch tubes in two triples, her Walruses.

*Measured* off her yard's plans of her as fitted (John Brown, September 1940): the profile, the forecastle deck, the
superstructure decks, the hangars' roof, the chart house flat, both bridges and the lamps' platform; where her machine guns
went in July 1940 is marked on them in red. *From photographs*: her turrets, the face of her bridge. *Worked out*: her
sections, the fittings of her walls.

Her sections come to 9,240 tonnes at 5.42 m, between her standard weight (8,530 tons) and her deep load.

Two things stand otherwise than on the plans, for the Walrus the game keeps on her catapult: her cranes' jibs are luffed up
(the plans lay them forward across it), and her whalers hang 3.4 m further aft.

## HMS Illustrious

(Remodeled) in January 2027 off the owner's photographs of her: her island, bridge, funnel, mast, her deck's edge and her
boats' bay (`illustrious_up.py`). Sixteen 4.5-inch in eight twin between-deck mountings, six eight-barrelled pom-poms, seven
twin 20 mm, two lifts. What follows on her plans is still true of her hull.

*Measured* off the Admiralty's drawings of her and the Victorious of November 1936: the profile, the flight deck, the three
bridges, the upper and lower galleries, the after end of her upper gallery deck, and twelve sections, which her hull's lines are
drawn through. *From photographs*: her gunhouses, her directors, her crane. *Worked out*: the fittings of her walls.

Her sections come to 28,400 tons at 28 ft, within one per cent of her design weight (28,619).

Her flight deck's plates are a piece of their own (`Flight_Deck`), as the Enterprise's are; the strip of steel beside her
island is `Island_Deck` and stays.

## HMS Iron Duke

As she was at the end of the Great War, 1918: ten 13.5-inch in five twins, twelve 6-inch singles (ten in ports under her
forecastle deck, two on it), two 3-inch high-angle guns, four submerged 21-inch tubes.

*Measured* off her own yard's plans of her as fitted (Portsmouth, a quarter of an inch to the foot), drawn in 1914 and
corrected in red to 1921: the profile, the forecastle, shelter and upper decks, every platform of her bridges, and the twelve
sections her hull's lines are drawn through. What was added in green in the 1920s is left out, her torpedo nets too. *From
photographs*: her foretop, the faces of her turrets. *Worked out*: the fittings of her walls.

Her sections come to 25,009 tons at 28 ft 6 in; her design weight was 25,000.

Her two foremost 6-inch a side stand 0.5 and 1.2 m further inboard than on the plans, so that their houses turn clear of
the ports. Her searchlights are the game's own, on the platforms the plans give them.

## HMS Renown

**Drawn afresh, 2 January 2027**: her upperworks are `renown_up.py`, laid out over five pictures the owner supplied, the same way. Late in the war: four
pom-poms, twenty-four twin Oerlikons and thirteen singles, no aircraft. What follows tells of her first model; her hull is still that one's.

As she was in 1942: six 15-inch in three twins, twenty 4.5-inch in ten between-deck twins, three eight-barrelled pom-poms,
twenty Oerlikons, eight fixed 21-inch tubes behind doors in her side.

*Measured* off the Office of Naval Intelligence's side view and plan of her (ONI 201, to scale) and the official drawing of
her rig, October 1939 (National Maritime Museum, Greenwich); her bow, the cut-up of her keel and her stern off her sister's
profile as fitted, 1916. *From photographs and a plan and side view in colour*: her tower's galleries, how her boats are
stowed, her deck's fittings. *Worked out*: her sections, for no body plan of her is among the sources (they come to about
32,700 tons at 8.2 m; she was 30,750 standard and 36,080 deep), and the fittings of her walls.

Her turret (`bl15m`, `bl15mu`) is the Mark I as altered to elevate to thirty degrees: round cheeks, a roof that climbs to the
rear, a hood raised over each gun. The Hood's (`bl15`) is another mark and hers alone. Her datasheet gives her no aeroplanes,
so her catapult lies bare. Her searchlights are the game's own, on their platforms.

## HMS Repulse

(2 Jan 2027: drawn again over the owner's five pictures of her: `repulse.py` seats her guns, `repulse_up.py` is everything over her
decks and what is under her water, `repulse_lines.py` her bow, sheer and stern. Plain plate, no `FIT`. What is told below of her drawings and
her half-sister's gear is of the model before it.)

As she was in December 1941: six 15-inch in three twins, three triple 4-inch, six single high-angle 4-inch, three
eight-barrelled pom-poms, four quadruple half-inch guns, eight Oerlikons, eight fixed 21-inch tubes behind doors in her side.

*Measured* off her own profile as fitted (Portsmouth, July 1936; National Maritime Museum, Greenwich) and a plan and side views
of her in colour as she was in 1941. *Looked at*: exploded views of a kit of her, for the shapes of her decks and houses, and
photographs of her guns. *Shared* with her sister: the lines of her hull, her forecastle's gear, her barbettes, her screws and
rudder. *Worked out*: the fittings of her walls, and the depth of her houses where no drawing gives it.

Her triple 4-inch (`tri4`), her high-angle 4-inch (`ha4`) and her half-inch Vickers (`vick05`) are new, and the navy's other
ships can carry them. Her searchlights are the game's own, on her after funnel's platform and her mainmast's.

## HMS Warspite

(2 Jan 2027: everything over her decks, and her battery, is now `warspite_up.py`, traced off the owner's four pictures of her; where a
height below differs, that file is right. Her side steps out at each 6-inch, which stands in the step in a full-height drum (`casemate`), its
barrel laid forward along her side. Plain plate, no `FIT`.)

As she was in 1943, six years after she was rebuilt: eight 15-inch in four twins, eight 6-inch in the ports of her battery,
four twin 4-inch, four eight-barrelled pom-poms, twenty-five Oerlikons.

*Measured* off the Office of Naval Intelligence's side view and plan of her (ONI 201, to scale) and the side view, the plan of her
midships and the plan of her bridge in the sheets of a 1:350 kit of her (Academy, 2011). *Looked at*: that kit's building
stages, for how her houses stand on each other. *Worked out*: her sections, for which no drawing was found: they are the Iron
Duke's, off that ship's own yard plans, opened out to her length, breadth and depth with her bulges laid over them (she weighs 34,000
tons at this draught); and the fittings of her walls. Her cranes stand with their jibs raised, clear of her aeroplane.

Her guns are kinds the navy's other ships here carry (`royalnavy.py`). Her two 44-inch searchlights are the game's own, on her funnel.

## HMS Vanguard

As she was completed in 1946: eight 15-inch in four twins, sixteen 5.25-inch in eight, ten sextuple Bofors, a self-aiming twin on
the roof of B turret, eleven power-worked singles.

*Her upperworks* (`vanguard_up.py`, 2 Jan 2027) are traced off the owner's six pictures of her: a camera was solved for each of them
together off where her guns, funnels, masts and ends stand, and every wall, window, platform and height was read through two or more of
them, her bridge first. Plain flat plate, nothing on it the pictures do not show. *Her hull* is measured off a sheet of her in three
views with her body plan (Dr Dan Saranga's, as in 1946).

In `royalnavy.py` for her: the sextuple Bofors Mark VI, the STAAG twin, the single Mark VII, the 15-inch house with the twin's
stand on it. Her two 44-inch searchlights are the game's own, inside the screens abaft her bridge.

## HMS Lion

As she was laid down in 1939 and never finished: nine 16-inch in three triples, sixteen 5.25-inch in eight twins, six
eight-barrelled pom-poms, two hangars and a catapult.

*Measured* off the Admiralty's sheer drawing of her class (December 1938; National Maritime Museum, Greenwich): her body plan, her
deck's breadth, where her turrets, her 5.25-inch, her funnels and her houses stand. She comes to 41,900 tons at thirty feet. *Off a
side view and a plan* of the 1939 design (Dr Dan Saranga's): her bridge, her masts, her pom-poms, her cranes, her boats. *Carried
over* from the King George V, whose bridge, hangars and directors the design kept: their detail. *Worked out*: the house of her
16-inch, from its outline on those two drawings and the King George V's own; the fittings of her walls.

Her four 44-inch searchlights are the game's own, on her funnels.

Her upperworks were drawn again on 2 Jan 2027 off the owner's five pictures of her (`lion_up.py`): a camera solved for each, places read through two or more.
Tower, bridge, directors, funnels, stands, catapult tracks, after house, boats, cranes and masts are that file's; her hull is still `lion_lines.py`'s.
Plain plate all through: no fit-out. *Left out*: her white flag and her camouflage.

## HMS G3

The battlecruiser ordered in October 1921 and cancelled at Washington, as she would have looked in 1944: nine 16-inch in three
triples, sixteen 6-inch in eight twins, six 4.7-inch, nine eight-barrelled pom-poms, forty-nine Oerlikons.

*Measured* off the Admiralty's sheet "1921-22 Capital Ships, Armour and Protection" (National Maritime Museum, Greenwich): her profile,
her deck's plan, her barbettes, conning tower, 6-inch turrets, uptakes, funnels, mainmast and after superstructure. *Off a side view of
the design* (Darth Panda's): how high her funnels and masts reach, her boats, her directors. *Carried over*: her sections from the
Lion's (that sheet has no body plan), her guns, conning tower and tower from the Rodney, which was drawn from her the year after.
*Worked out*: her wartime pom-poms, Oerlikons and radar, on the pattern of the Rodney's refits; the fittings of her walls. She comes to
49,900 tons at 32 ft 6 in; the design was 49,200.

Her four 44-inch searchlights are the game's own: two on her after funnel's platform, two on her mainmast.

## HMS N3

The 18-inch battleship the Admiralty drew beside the G3 in 1921 and never ordered, as she might have stood after a modernisation:
nine 18-inch in three triples, sixteen 5.25-inch in eight twins, eight eight-barrelled pom-poms, thirty-eight Oerlikons, one Walrus.

*Off a side view and a deck plan* of the design modernised (Tzoli's, 1938): her outline, her turrets, tower, funnel, tripods, 5.25-inch,
pom-poms, cranes and houses. *Carried over*: her sections from the Lion and the G3, her tower and directors from the King George V, her
funnel, tripods and conning tower from the Rodney. *Worked out*: her 18-inch turret, which is the Rodney's 16-inch brought up to size,
for no drawing of it was to be had; her catapult, on the roof of X turret as the Nelson carried hers; the fittings of her walls. She
comes to 51,300 tonnes at 33 ft; the design was 48,500 tons normal.

Her four 44-inch searchlights are the game's own: two on her funnel's platform, two on her fore tripod.

## HMS Leviathan

A super heavy cruiser that never was, 210 m over all: sixteen 8-inch in four quadruple turrets, twelve 6-inch in six twins, eight 3-inch
singles, eight 21-inch tubes in two banks.

*Invented*, on her navy's practice. A sketch of the big cruisers talked of in 1940 (Tzoli's) was looked at for her layout. *Carried over*:
her sections from the Lion's, set to a cruiser's keel, sheer and deck; her tower, directors, masts, funnels and cranes from the Vanguard, a
deck lower; her 8-inch turrets from the Fiji's triple 6-inch, widened for a fourth gun; her 6-inch from the 5.25-inch twin. *Made up*: her
3-inch gunhouse, her decks, the bays of her tubes, her after superstructure. She comes to 25,000 tons at 7.3 m.

Her two 44-inch searchlights are the game's own, either side of her tower.

## IJN Takao and IJN Maya

Two sisters that did not look it by 1944. The Takao was rebuilt in 1938 and 1939 with a cut down bridge and her mainmast right aft; the
Maya kept the bridge she was built with, stepped back tier over tier, her lattice foremast and her mainmast close abaft her after uptake,
and in 1944 landed her third turret for two more 12.7 cm twins and terraces of 25 mm.

*Off drawings, photographs and pictures of models*: where every deck of the two bridges stands, their plating's flats and slopes, the
platforms, directors, trunks and lamps on them. The Maya's tiers are measured off the 1938 photograph of her from ahead, by the scuttles
in her face that the two ships share. *Carried over*: the hull's strakes, ground tackle and tubes from the Suzuya. *Worked out*: her walls'
fittings where no picture shows them, and where most of the single 25 mm stood.

A bridge's walls are bent plates and not boxes: `Skin` in `takao_bridge.py` takes a wall as rows of points at their heights, draws it, runs
its butts, laps and rivets, and gives the place and slope on it that anything hung there needs (`frame`).

Their four 110 cm searchlights each and their catapults' girders are the game's own.

## IJN Mutsu

The Mutsu before her rebuilding of 1934 to 1936: the shorter stern, no bulges, two funnels with the fore one bent back clear of the
bridge, casemates along her side and a seaplane catapult abaft her mainmast.

*Off photographs and pictures of models*: the bent funnel and the cages over both, the tiers of the pagoda round its seven legs, the
towers for her searchlights and directors, the curved stem. *Carried over*: her frames, turrets and side guns from the Nagato, whose
hull is hers before it was lengthened. *Worked out*: the fittings inside the pagoda's tiers and the lay of the boats.

Every tier is its own shape: a platform's plate with rounded corners, the holed knees that carry it, its bulwark, and the sights and
glasses on it. The parts that make them (`mutsu_bridge.py`) serve the other pagodas.

Her searchlights and her catapult's girder are the game's own.

## IJN Kongō

The Kongō as she put to sea in December 1941, after her second rebuilding.

*Off photographs and pictures of models*: the storeys of the tower bridge and the way each steps out over the one under it, the plated
aprons on the fore funnel, the tripod mainmast between the funnels, the after tower with its two directors on dished bowls, the arcade
under the after 12.7 cm guns, the raised deck for her aeroplanes. *Carried over*: anchor gear, casemate fittings and quarterdeck gear
from the Fusō. *Worked out*: her sections under water, filled out between her published figures, and the lay of her boats.

Her searchlights are the game's own.

## IJN Amagi and IJN Yumihari

The Amagi was never finished and the Yumihari never existed, so neither can be measured. *Off published figures*: the Amagi's length,
beam, draught, guns and armour. *Off photographs*: the run of the hull, from the Akagi. *Off pictures of models others have made of the
Amagi*: the two funnels, the shut fighting bridge with its two rows of windows, the shape of the pagoda. *The game's own*: the make-up of
every platform, the after tower's place and the light guns. The Yumihari's tower, funnel and after tower are off the owner's two
pictures of her.

Their searchlights and the Yumihari's catapult girder are the game's own shared pieces.

## IJN Tosa

She was launched and never finished. *Off published figures*: her length, beam, draught, guns, armour. *Off photographs*: her hull under
tow in 1922 and 1925; the Nagato and the Mutsu as new, for the seven-legged mast. *Off pictures of models of the Kaga class*: her one
funnel, her two closed bridges, where her casemates stand. *Off the owner's picture of her*: her bridge, mast, funnel and
mainmast. *Worked out*: her boats, the make-up of her decks between the guns, the
quarterdeck's gear.

## IJN Ise, Hyuga and Owari

The Ise and the Hyuga are off the published accounts of the two, photographs of them of 1937 to 1945 and
pictures of detailed models of the class. One pagoda, `ise_bridge.py`, stands on all three: its shaft and its
seven decks are each their own outline with their own windows, brackets, shut sights and glasses, and the
Hyuga's and the Owari's carry their aerials. The Hyuga's flight deck stands 11.95 m up over her hangar,
its galleries under its edge, her six rocket launchers aft. The Owari was never laid down: her figures are
the game's, her tower is the Ise's and her trunked stack the Yumihari's.

## IJN Aki

Never laid down: her figures are the game's, on the Musashi's hull. Her upperworks (`aki_up.py`) are drawn over
the owner's two pictures of her, every height and place read through a camera worked out for each; her hangar and flight deck are put together
the way the Hyuga's are.

## IJN B-65

Never laid down. Her length, breadth, draught and guns are the design's published figures; the rest is worked out from the
Yamato's class, drawn by the same office in the same years. Her upperworks (`b65_up.py`) are drawn over the owner's two pictures of her:
her catapult stands on a drum between her boats, her crane lies along the deck to port. Her after end is off a third picture of the owner's:
one flush deck to a raked stern (the Musashi's stepped quarterdeck is gone), planked to z -95 and steel abaft it, eight-sided
tubs, two hooded vents, a balanced rudder behind a small one on the end of her fin, inner screws abaft the outer ones, and
three openings a side with what is stowed in them (`afterdeck`, `ledge`, `recesses`, `underwater` in `b65.py`).

## FS Richelieu, FS Dunkerque

Each off three pictures of the owner's, a camera solved for each, and every height and place read through two of them at least; her
length, breadth and draught are the published ones. The Richelieu has no catapult, as the pictures show none. The Dunkerque's girder is
built here and trains in the game: `own` in her fit (`seaplaneFits.js`) is the box it is lifted out of, and nothing else may stand in it.

## IJN Agano

Measured off pictures of a detailed model of her and the photographs of her at Sasebo in October 1942. Her fore tubes
fire out through the openings in the walls of her aircraft deck, so they bear a good deal less than the after bank, which
stands in the open; the arcs in `shared/ships.js` are surveyed. Her 7.6 cm Type 98 twin is the 10 cm's house made small.

## IJN Yūgumo

Measured off pictures of a detailed model of her and photographs of her sisters. She fires the Yukikaze's 12.7 cm twins and
tubes; the platform ahead of her after funnel stands far enough aft for the tail of the fore bank to swing past it.

## IJN Shimakaze

Her quintuple bank (`tubes5` in `dd_fine.py`) is the quadruple's shield drawn out over a fifth tube. The plating of the
openings at her break is laid twice, a finger apart, so that each face is lit from its own side.

## IJN Fubuki

Her fore bank stands on the house round her fore funnel's foot, high enough to fire over her motor boats. The two 13 mm on
the stage ahead of her after funnel are twins that fire: her datasheet had listed guns that nothing drew.

## IJN Samidare

Her three 25 mm mountings are twins (`aa25d`), as her datasheet has them; a depth charge thrower stands either side of
her quarterdeck on the model where the game fires them from.

## IJN Kitakami

Each of her ten banks turns clear of its neighbours, the houses and the stays: a stay's foot or a ladder inside 4.6 m of a
bank's middle stops it firing. Her datasheet had listed only the two 14 cm on the beam; the two on her centreline are guns too.

## IJN Tenryū

She has the two twin 25 mm she was given in February 1942, which the model she replaced lacked.

## IJN Yūbari

She is armed as in the spring of 1944: No.1 is a gun of her main battery with a shape of its own (`main1`), her after single
has made way for a triple 25 mm.

## IJN Hōshō

She is as at the end of 1944, her flight deck carried out to 180.8 m. `kuma_lines.py` takes another ship's half breadths and
rise of keel at her own frames (`rows`), which is how her hull is drawn.

## IJN Sōryū

Her after starboard 12.7 cm twin has the shield against her funnels' smoke, a second shape in her main battery: `h127s1` in
her model, `main1` in the game (`SHEET['pieces']`, `SHEET['reach']` and a row in `prepare.mjs`). A deck gun's reach is measured
by shape, so a shielded one wants its own. Her island is 3.4 m across, so her bridge spot carries an x offset (`c -13.25`).

## IJN Shōkaku

`kuma_lines.lines` takes a stem of its own and how round (`soft`) and how hollow (`vee`) she is under water, by frame, where a
bulb fills out her forefoot and her run is cut up over her screws. She is armed as the real ship: eight 12.7 cm twins (the model she
replaced had 10 cm and 40 mm Bofors) and eighteen triple 25 mm, two of them in tubs on her flight deck inside the island's box.

## IJN Taihō

She is armed as the real ship: six 10 cm twins and seventeen triple 25 mm (the model she replaced had twelve and twenty-two). Her
flight deck lies at its real 12.9 m over the water, two metres over the old model's.

## USS Massachusetts

Every wall of hers is a `Wall`: `door`, `put` and `ladder` first, then `fill` and `ports`, `plates` last, since each leaves alone what the
ones before it took. Her two big skegs are `skeg`, a piece by themselves, so her sections stop at her flat run between them.

## USS Alaska

Her tower's walls are sections with rounded corners, narrower the higher they go, so whatever hangs on it asks `f` for the wall's place at its height.

## USS Cleveland

Her funnels and her masts lean: each is drawn upright inside `shear(k, y0)`, which moves whatever is in it aft by `k` to the metre over `y0`.

## USS Brooklyn

Her open 5-inch/25s are `usn_cruiser.py`'s; the ones on her superstructure deck stand inside the screen along its edge, which their masks are surveyed over.

## USS Des Moines

Her Mk 54 directors stand on `cone_tower`s, not on her masts; both masts are bare poles. The four deck 5-inch overhang her side on plate brackets drawn in `sides`.

## USS Indianapolis

`metre_lines.lines` takes `brk` and `main` for a hull with a broken forecastle; the forward-most section has to stand abaft her stem at every height, or her bow crumples. The plating of her hangar is `plated`, carried up from her main deck over her own lines.

## USS Maryland

Her casemate guns are `s51f`, whose shutter turns with the gun; their seat stands 1.12 m under the trunnions. The basket mast is `basket` in usn_std.py: two sets of straight tubes wound against each other.

## USS California

The game draws her catapult's girder itself (seaplaneFits.js); the model has only its turntable.

## USS Pennsylvania

Her tripods' three-storeyed tops are `control_top`. The scuttles along her bridge are cut by `Wall.ports`.

## USS New Mexico

Her turrets are `turret14n`: a lozenge whose rear comes to a point.

## USS Texas

Twelve of her Oerlikons stand on her turrets' roofs and are part of the turrets: they train with them and are not mountings of the game's. Her catapult rides on No.3 (`on: 2` in seaplaneFits.js), so that roof has no rail on its starboard side.

## USS Maine

`plated_tower` takes its levels as (height, half breadth, z aft, z forward, corner radius). Import usn_decks last when its `lattice` is wanted: fine.py has another of the same name.

## USS Gato

She loads `balao.py` afresh under another name and draws again only what was hers.

## USS Hornet

She loads `enterprise.py` afresh over her own lines and draws again only what was hers. Her B-25s are not in the model: client/js/render/hornet.js ranges them and flies them off over what carrier.js builds. Nothing of her bridge may stand further inboard than 7.4 m from her centreline: the B-25s' fins pass under it.

## USS Essex

Her island is drawn about its own middle line (`IL` moves the frame there), so `Wall` and `M` work on it as on any ship's houses. The lift at her deck's edge is the game's own (`lifts` in client/js/render/essex.js); the model has the notch it runs in and the rails up her side.

## USS Lexington

Her sixteen-uptake funnel, her bridge and the stations at either end of it are all her own; her guns are `usn_fine.py`'s.

## USS Midway

Her 5-inch/54s stand below her deck's edge on open galleries; `usn_cv.py` draws her deck.

## USS Evarts

Her guns follow that photograph, not the old model, which had two 3-inch aft and no 1.1-inch.

## USS Higgins

Metres off her builders' drawings: 36 ft 3 in by 10 ft 10 in.

## USS LCM

She takes two Shermans nose to tail in a well 42 ft by 15 ft.

## USS PT boat

`surf` in it lays a patch of plating through points; other boats use it.

## USS Liberty Ship

Her two forward Oerlikons stand in the tubs by her foremast, as on the *Jeremiah O'Brien*.

## USS Victory Ship

Her guns are the type's: a 5-inch/38 over her poop, a 3-inch/50 in her bows, eight Oerlikons.

## USS Tillman

Never built; her numbers are off the Bureau's design studies of 1916 and 1917.

## USS Oregon

Never built; the Tillman's lines a little finer and shallower.

## USS Missouri

She floats at her own eleven metres.

## USS Ticonderoga

Her forward 76 mm tubs stand on her superstructure deck, not sunk in it: a gun whose trunnion lies level with a deck's edge cannot be trained.

## USS Arleigh Burke

Her upper deck breaks to a lower one aft: `Ship(L, f_, None)`, or every deck is taken at the lower.

## USS Nimitz

`python3 build/ships/nimitz_deck.py` writes `nimitzDeck.data.js`; run it again when a lift or the deck's edge moves. Her flared sides face the water and were drawn black: `seaLit` in her cut (kriss-hull.mjs) gives them the light off the sea.

## USS Gerald R. Ford

Her island's walls lean and carry her radars' flat faces (`array_`, `walls_`).

## The German ships of December 2026

*Worked out*: the shapes of the Hagen, the Hildebrand, the Beowulf, the Frithjof and the Z-57 above their published figures, since none was
finished; the Graf Zeppelin's fittings that were never fitted. *Off published plans and figures*: lengths, breadths, draughts, guns and where
they stood. The older models of them in the game, and pictures of others, were looked at for arrangement; nothing of theirs is in these files.

## The British ships of December 2026

*Worked out*: every one's sections, from her length, breadth, draught and what she weighed; what is on the walls of her houses; the backs of
mountings that no picture shows. *Off published plans, figures and photographs*: where her guns, funnels, masts and houses stand, and the year
she is drawn as. The older models of them in the game, and pictures of others, were looked at for arrangement; nothing of theirs is in these files.

## RN Soldati (January 2027)

Laid out over two pictures of a model of her that the owner supplied: the cameras behind them were worked out from points of
known place (her stem, her masts' heads, her yards' ends), then her bridge, funnel, masts and guns were put where both pictures
agree they are, and her edges laid back over the pictures to check. Every face is drawn new in the script, in her own plain
greys; no mesh of anybody's was opened. Her size is the published one (106.7 m, 10.15 m, 3.6 m). Below her water, and whatever
neither picture shows, is worked out.

## Kirov

Laid out over two pictures the owner supplied. Each picture's camera was worked out from points of known place (her
length and beam as published, what is alike to port and starboard), then everything seen in both was measured. Her
bridge, her round top on its four legs and her funnels' slanted mouths are within a few centimetres of the pictures.
Her tower's rooms behind the plate, her sides below the water and what the pictures hide are worked out. They show no
catapult, so she flies no scouts now. Her waist wall is set back and her rails left open abreast her tubes, so that
they train.

## Surcouf

Laid out the same way; the two pictures gave her published 7.25 m of draught by themselves. Her open bridge (`NOSE` its
plan, `HEAD` how high its plating stands along her), the rangefinder across its front, the gun deck and the turret are
read off them; what stands inside her bridge, and the door and ladder under it, are worked out. Her turret parts from
the drum behind it on a circle about its own pivot (`rj`), so it trains without meeting it. Her nose must be closed
under the guns (`tidy` over each ring's foot in `turret203c`): left open it was a black hole from ahead. Her derrick and
Besson are `surcouf.js`'s.

## Napoli

No such ship was built or ordered. Her arrangement was read off the owner's pictures of her, by solving
where each was taken from, and laid over them again as she was drawn (a few hundredths of her tower's
height out at most); every face is new, in plain greys, with no marks or name of anybody's on her.
Worked out, as the pictures don't show it: her lines under water (`napoli_lines.py`, 20,800 t), the
inside of her bridge, what is abaft her after funnel on the far side. Her catapults' girders are the
game's own, on turntables at the after end of her long house, where the pictures have theirs.
`B1`, `B2`, `UP`, `WG`, `G0` to `G2` and `DK` in `napoli.py` are her bridge's and her tower's floors.

## Sovetsky Soyuz

As she might have been finished, off three pictures of a model of her that the owner gave (1 Jan 2027). Nothing of anybody's model was opened: each
picture's camera was worked out from points of known place, and a corner seen in two or three of them was then measured. Every plate is drawn new.

- `soyuz_bridge.py` is her fore house, wheelhouse, conning tower, tower and bridge; `soyuz_after.py` her trunk and funnels (`Stack`), the after tower
  that hangs over its walk, the four legs of her mainmast (`MAST`), her cranes and boats; `soyuz.py` the rest. Heights and outlines stand at the head of each.
- Measured, to about a hand: her bridge works, funnels, after tower, mast, deck edges, wires. Worked out: whatever no picture shows, such as her starboard
  side (the port one's mirror), the far ends of the boats, all that is under water.
- Her boat deck is at `BD` before the directors' second drum and a storey higher (`AD`) abaft it.
- Her signal lamps are the game's own, in `build/bridges/seatfix.txt`.
- **After any change to a ship run `python3 build/ships/loose.py <her .glb>`** (25 s): it lists every piece that nothing holds, and how far off it stands.
  Her lookout's brackets hung over the sea and the Napoli's mast ladder beside her mast until it was asked.

## Plating that faces the wrong way

A wall drawn from the wrong end looks right in Blender, and is lit from either side in the game, but the sun's shadow is
offset along the way a face looks: into her, so the wall shades itself and is drawn black (the Iron Duke's battery, the
Agincourt's side, December 2026). `faceOut` in `prepare.mjs` turns every such patch, judged by what is seen of it from
abeam, when a ship is cut; a ship cut before it gets it the next time she is cut.
