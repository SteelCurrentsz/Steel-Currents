# The old ship models, kept

The ships that stood on War Thunder and World of Warships models (and the
Japanese ships drawn again after them) were replaced by the game's own models
from 24 Dec 2026. The old ones are out of the game but not lost: commit
`b546755fa460c3862015cd3bdb7316420f6fc313` (24 Dec 2026, the last before the
first replacement) holds every one of them whole: source model, hull data,
render file, build script, guns, arcs and credits. It is part of the history of
both the live branch and `christmas-event`, and neither is ever force-pushed.

See the whole game as it was, old ships and all:

    git fetch origin claude/steel-currents-warship-game-ddpcli
    git worktree add ../steel-currents-old b546755fa
    cd ../steel-currents-old && npm ci && npm start

Bring one file back, for instance a source model:

    git show b546755fa:"assets/models/ijn_nagato_war_thunder_spearhead-maximum-compressed.glb" > nagato-old.glb

A ship put back in the game needs all of hers together: `client/js/render/<ship>.js`
and `<ship>Hull.data.js`, her class in `shared/ships.js`, her arcs, fits and hit
shape, and her credit (`client/index.html` or `docs/CREDITS.html` of that commit).
The credit is a condition of the licence.

Source models in that commit that are no longer in the game:

- `5.5InchHMSHoodGun.glb`
- `Aki-balanced-compressed.glb`
- `Bismarck-balanced-compressed.glb`
- `Fuso-balanced-compressed.glb`
- `GrosserKurfurst.glb`
- `HMSHoodHull-compressed.glb`
- `HmsHood-balanced-compressed.glb`
- `HoodBridgeNSuperstructure.compressed.glb`
- `HoodMainGun.glb`
- `HyugaBattleCarrier.glb`
- `ImageToStl.com_japanese-battlecruiser-amagi-maximum-compressed.glb`
- `KGVFrontSuperstructure(Dontuseboiler)-balanced-compressed.glb`
- `KGVHullModel-balanced-compressed.glb`
- `KGVMainGuns.glb`
- `KGVMidNAftSuperstructure(UseBoiler)-balanced-compressed.glb`
- `KGVSecondary.glb`
- `KiiOwariSuperstructure-balanced-compressed.glb`
- `KingGeorgeV.glb`
- `Matsu-balanced-compressed.glb`
- `Nelson-balanced-compressed.glb`
- `RNMorosini-maximum-compressed.glb`
- `ScharnhorstMaxCompress-glb`
- `TakaonMaya-maximum-compressed.glb`
- `UssBaltimore-balanced-compressed.glb`
- `Yukikaze-balanced-compressed.glb`
- `algerie_war_thunder_sky_odyssey-maximum-compressed.glb`
- `andrea_doria_world_of_warships-maximum-compressed.glb`
- `aquila_world_of_warships-balanced-compressed.glb`
- `arkhangelsk_war_thunder-maximum-compressed.glb`
- `balao_world_of_warships-maximum-compressed.glb`
- `bearn_world_of_warships-balanced-compressed.glb`
- `british_super_heavy_cruiser_leviathan-maximum-compressed.glb`
- `chapayev_war_thunder-maximum-compressed.glb`
- `cv-6_uss_enterprise_war_thunder-maximum-compressed.glb`
- `cv-7_uss_wasp_war_thunder-balanced-compressed.glb`
- `cv_admiral_kuznetsov_war_thunder-balanced-compressed.glb`
- `cv_admiral_kuznetsov_war_thunder-maximum-compressed.glb`
- `cv_hms_illustrious_war_thunder-maximum-compressed.glb`
- `cv_ijn_akagi_war_thunder-maximum-compressed.glb`
- `cvl_ijn_ryujo_war_thunder-balanced-compressed.glb`
- `g3_class_battlecruiser-balanced-compressed.glb`
- `hannover_world_of_warships-maximum-compressed.glb`
- `hms_fiji_war_thunder_line_of_contact-maximum-compressed.glb`
- `hms_iron_duke_war_thunder-balanced-compressed.glb`
- `hms_lion_war_thunder_sky_odyssey-maximum-compressed.glb`
- `hms_renown_war_thunder-maximum-compressed.glb`
- `hms_repulse_war_thunder-maximum-compressed.glb`
- `hms_warspite_war_thunder-maximum-compressed.glb`
- `hood-15.glb`
- `hood-55.glb`
- `hood-hull.glb`
- `hood-pompom.glb`
- `hood-super.glb`
- `ijn_akizuki_war_thunder-maximum-compressed.glb`
- `ijn_aoba_war_thunder-maximum-compressed.glb`
- `ijn_furutaka_war_thunder-maximum-compressed.glb`
- `ijn_kongo-balanced-compressed.glb`
- `ijn_musashi_war_thunder_spearhead-maximum-compressed.glb`
- `ijn_nagato_war_thunder_spearhead-maximum-compressed.glb`
- `ijn_oyodo_war_thunder_line_of_contact-maximum-compressed.glb`
- `ijn_shinano_world_of_warships-maximum-compressed.glb`
- `ijn_super_heavy_cruiser_kumotori-maximum-compressed.glb`
- `ijn_tone_war_thunder-maximum-compressed.glb`
- `ijn_tosa_free_model_1920_japanese_battleship-maximum-compressed.glb`
- `ijn_yubari-maximum-compressed.glb`
- `italian_light_cruiser_cesare_borgiaplan_b_t10-maximum-compressed.glb`
- `japanese_battleship_hyuga-maximum-compressed.glb`
- `japanese_battleship_mutsu-maximum-compressed.glb`
- `japanese_cruiser_kitakami-maximum-compressed.glb`
- `japanese_cruiser_tatsuta-maximum-compressed.glb`
- `japanese_destroyer_fubuki-maximum-compressed.glb`
- `japanese_destroyer_shimakaze-maximum-compressed.glb`
- `japanese_destroyer_yugumo-maximum-compressed.glb`
- `japanese_light_cruiser_5-agano-maximum-compressed.glb`
- `japanese_light_cruiser_7-suzuka-maximum-compressed.glb`
- `japanese_light_cruiser_9-ooi-maximum-compressed.glb`
- `japanese_light_cruiser_x-kuzuryu-maximum-compressed.glb`
- `kongo-127.glb`
- `kongo-152.glb`
- `kongo-25.glb`
- `kongo-356.glb`
- `kongo-bridge.glb`
- `kongo-hull.glb`
- `n3_class_battleship_refit-balanced-compressed.glb`
- `puerto_rico_b_world_of_warships-maximum-compressed.glb`
- `rn_roma_war_thunder_leviathans-maximum-compressed.glb`
- `rn_trento_war_thunder-maximum-compressed.glb`
- `s-100_war_thunder-maximum-compressed.glb`
- `samidare_destroyer-maximum-compressed.glb`
- `san_martin_world_of_warships-maximum-compressed.glb`
- `sevastopol_war_thunder_leviathans-maximum-compressed.glb`
- `us_battleship_louisiana-maximum-compressed.glb`
- `uss_atlanta_war_thunder-maximum-compressed.glb`
- `uss_fargo_war_thunder-maximum-compressed.glb`
- `uss_fletcher_war_thunder-maximum-compressed.glb`
- `uss_missouri_world_of_warships-maximum-compressed.glb`
- `uss_nevada_war_thunder-balanced-compressed.glb`
- `uss_new_orleans_war_thunder-maximum-compressed.glb`
- `uss_north_carolina_war_thunder_heavy_cavalry-maximum-compressed.glb`
- `uss_pensacola_war_thunder-maximum-compressed.glb`
- `uss_ranger_wows-maximum-compressed.glb`
- `uss_wichita_wows-maximum-compressed.glb`
- `vanguard_world_of_warships-maximum-compressed.glb`

## Aeroplanes

The Zero, Hellcat, Corsair, Dauntless, Devastator, Val, Bf 109T and Ju 87 were drawn
from other people's models until 27 Dec 2026. Commit
`053478defd537e5e9dd8f5e9805341ab16acf949` is the last that has them: their glbs in
`assets/models/`, `client/js/render/<kind>Model.js` with its data, `build/plane-remodel.mjs`
and the `*-source.mjs` that cut them, and their credits.

The Lancaster, B-17, B-29, He 111, Ju 88, B-52, P-51, both Me 262s and the A-10 (and the
AC-130 as cut from the owner's model) were replaced the same day. Commit
`112611a58bf3a9cf246ba6950f36c7462cea1d1e` is the last that has them: their glbs, `client/js/render/heavyModels.js`,
`b29Model.js`, `b52Model.js` and their data, `crewFits.js`, `build/heavy-source.mjs`,
`b29-source.mjs`, `b52-source.mjs`, `fit-crew.mjs`, and their credits.

## People and two guns ashore

The soldier, his rifle, the airman, the 8.8 cm Flak 37 and Schwerer Gustav
were other people's models until 27 Dec 2026. Commit `75fb42a1` is the last
that has them: their glbs in `assets/models/`, `client/js/render/flak88.js`, `gustav.js`,
`airmanParts.js` and `infantry.data.js`, `build/prepare-vehicles.mjs`, `prepare-infantry.mjs`
and `prepare-airman.mjs`, and their credits.

## Six more ships, January 2027

The Soldati, Kirov, Surcouf, Sovetsky Soyuz, Stalingrad and Napoli stood on models from Sketchfab until
January 2027. Commit `fd368856` is the last that has all six: their glbs, hull data, build scripts and credits.
The Admiral Ushakov's (SB-129's) went the same day; commit `a73781bf` is the last that has it.
The Guangzhou's and the Charles de Gaulle's went on 2 January 2027; commit `dbaa1130` is the last that has both.
