# Ships remade in Blender: how far it has got

The owner asked (24 Dec 2026) for the 66 ships that stand on War Thunder or World of
Warships models to be drawn afresh for the game, off historical drawings and photographs
(design papers for the fictional and unbuilt). Nothing is traced, measured or taken from
the old meshes or pictures. One ship first, shown to the owner; the rest only once they
say go on, in small batches, each pushed as it is finished. The README says how.

**Leave alone:** Yamato, Shikishima (`satsuma`), Satsuma (`satsuma2`).

## Done

- [x] Fletcher (24 Dec 2026, approved by the owner)
- [x] New Orleans (24 Dec 2026)
- [x] Pensacola (24 Dec 2026)
- [x] Baltimore (24 Dec 2026)
- [x] Atlanta (24 Dec 2026)
- [x] Fargo (24 Dec 2026)
- [x] Iowa (24 Dec 2026)
- [x] Montana (24 Dec 2026)
- [x] Louisiana (24 Dec 2026)
- [x] Puerto Rico (24 Dec 2026)
- [x] Nevada (24 Dec 2026)
- [x] Wichita (24 Dec 2026)
- [x] North Carolina (24 Dec 2026)
- [x] Enterprise (25 Dec 2026)
- [x] Wasp (25 Dec 2026)
- [x] Ranger (25 Dec 2026)
- [x] Balao (25 Dec 2026)
- [x] Algérie (25 Dec 2026)
- [x] Béarn (25 Dec 2026)
- [x] Nagato (25 Dec 2026)
- [x] Fuso (25 Dec 2026)
- [x] Musashi (25 Dec 2026)
- [x] Yukikaze (25 Dec 2026)
- [x] Akizuki (25 Dec 2026)
- [x] Matsu (25 Dec 2026)
- [x] Furutaka (25 Dec 2026)
- [x] Aoba (25 Dec 2026)
- [x] Tone (25 Dec 2026)
- [x] Suzuya (25 Dec 2026)
- [x] Mogami (25 Dec 2026)
- [x] Yodo (25 Dec 2026)
- [x] Ōyodo (25 Dec 2026)
- [x] Akagi (25 Dec 2026)
- [x] Ryujo (25 Dec 2026)
- [x] Shinano (25 Dec 2026; drawn again in full detail 26 Dec)
- [x] Roma (25 Dec 2026)
- [x] Trento (25 Dec 2026)
- [x] Andrea Doria (25 Dec 2026)
- [x] Cesare Borgia (25 Dec 2026)
- [x] Aquila (25 Dec 2026)
- [x] Morosini (25 Dec 2026)
- [x] San Martín (25 Dec 2026)
- [x] Chapayev (25 Dec 2026)
- [x] Sevastopol (25 Dec 2026)
- [x] Arkhangelsk (25 Dec 2026)
- [x] Kuznetsov (25 Dec 2026)
- [x] Bismarck (25 Dec 2026, her look approved by the owner)

On 24 Dec 2026 the owner asked for far more detail on every bridge and superstructure, the ten
already done included. `fitout.py` is what does it (see the README); the ten were built again
with it the same day, and the Nevada is the first drawn with it from the start.

## To do: War Thunder (13 left of 43)

- [ ] Fiji
- [ ] Hood
- [ ] Illustrious
- [ ] Iron Duke
- [ ] King George V
- [ ] Lion
- [ ] Renown
- [ ] Repulse
- [ ] Rodney
- [ ] S-100
- [ ] Scharnhorst
- [ ] Tirpitz
- [ ] Warspite

## To do: World of Warships (8 left of 23)

- [ ] G3
- [ ] Großer Kurfürst
- [ ] Hannover
- [ ] Leviathan
- [ ] N3
- [ ] Vanguard

## Second pass: every bit of them (26 Dec 2026, owner's asking)

"Too simplified, round and boxy": a specification by sub-assemblies is written first, then the
ship is drawn to it, bridge and mounts part by part (`fine.py`). One ship first, shown to the owner;
**no other ship before the owner has seen her and said go on.**

- [x] Shinano: `SHINANO-SPEC.md`

## Who borrows from the old models

An old model may only go once nothing else is drawn off it.

- Off the list: HMS Implacable (the Renown's 4.5-inch), the Liberty ship (King George V's
  Oerlikons). The Sōryū has the game's own 12.7 cm and 25 mm twins now, the Tone's and the Suzuya's.
- On it: Illustrious (Renown's),
  King George V (the Lion's). The Tirpitz stays on the old model of the Bismarck, by herself
  (`render/tirpitz.js`), until her own is made.
- Off the list: the spade rudder hung on the Nimitz, Nakhimov, Sovremenny and Charles de Gaulle
  (`sternGearFits.js`) is the new Kuznetsov's, drawn for the game.
- King George V and Lion themselves borrow the Dido's guns; the Dido is not on the list.
