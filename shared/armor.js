// A ship's armour, as the layers it really is.
//
// The datasheet gives one figure for each zone of her -- belt, deck, bow,
// upperworks -- and that figure is the whole of the protection there. A ship
// is not protected by one plate, though: a shell into a battleship's side
// meets her main belt and then, a few metres inboard of it, the torpedo
// bulkhead before it is anywhere near her machinery; one coming down meets
// the weather deck, then the main armoured deck, then the splinter deck under
// it. So each zone's figure is shared out over the plates that make it up, in
// the proportions the ships of the period carried, and a shell is walked
// through them one at a time: each one costs it what that plate is worth at
// the angle it is met, and it stops in the first it cannot beat.
//
// Shared out rather than added to, so the protection a ship has is what her
// datasheet says it is -- the layers decide where a shell stops and what it
// has reached when it bursts, not how much armour she carries.
//
// The same layers, laid out in her section, are what the penetration camera
// draws (client/js/render/pencam.js).

/** What each plate is called, by the one-letter code the wire carries. */
export const LAYER_NAMES = {
  b: 'Main belt', k: 'Torpedo bulkhead', w: 'Weather deck', d: 'Armoured deck',
  s: 'Splinter deck', f: 'Bow plating', a: 'Stern plating', u: 'Superstructure', p: 'Side plating',
};

/** A ship with this much on her belt has an armoured box -- a citadel. */
export const CITADEL_MIN = 25;

/**
 * Her armour laid out in her own section: where each plate is and how thick.
 * Heights are off her waterline and widths off her centreline, in metres;
 * thicknesses in millimetres.
 */
export function armourScheme(cls, freeboard) {
  const A = cls.armor;
  const B2 = cls.hull.beam / 2;
  const draft = cls.hull.draft;
  const fb = freeboard;
  const boxed = A.citadel >= CITADEL_MIN;
  // The belt runs from well below her waterline to a few metres above it; an
  // unarmoured ship's side is all one plate from her bilge to her deck.
  const beltTop = boxed ? Math.min(fb - 1.2, Math.max(2.4, 10 - fb * 0.2)) : fb;
  const beltLow = -draft * 0.62;
  // The armoured deck sits on the top of the belt; the weather deck is the
  // top of her hull; the splinter deck is a deck below the armoured one.
  const mainDeck = boxed ? beltTop : fb;
  return {
    boxed, B2, draft, fb, beltTop, beltLow, mainDeck,
    splinterDeck: mainDeck - 2.4,
    // The torpedo bulkhead: well inboard, from her double bottom to the
    // armoured deck. A sixth of her beam is the depth of her side protection.
    bulkheadX: B2 - cls.hull.beam * 0.16,
    bottom: -draft + 1.2,
    // Each zone's figure, shared out over its plates.
    belt: boxed ? A.belt * 0.9 : A.belt,
    bulkhead: boxed ? A.belt * 0.1 : 0,
    upper: boxed ? Math.max(8, A.belt * 0.12) : A.belt,
    weather: boxed ? A.deck * 0.15 : A.deck,
    deck: boxed ? A.deck * 0.75 : 0,
    splinter: boxed ? A.deck * 0.1 : 0,
    bow: A.bow,
    works: A.superstructure,
  };
}

/**
 * The plates a shell meets, outside in, for the zone it struck.
 *
 * `part` is the simulation's zone (see hitSection): belt, deck, bow, stern,
 * superstructure. Each layer carries the way it faces -- 'side' or 'deck' or
 * 'end' -- because a side plate and a deck plate met by the same shell are
 * met at different angles.
 */
export function layersFor(scheme, part) {
  const S = scheme;
  if (part === 'deck') {
    const out = [{ k: 'w', t: S.weather, face: 'deck' }];
    if (S.deck > 0) out.push({ k: 'd', t: S.deck, face: 'deck' });
    if (S.splinter > 0) out.push({ k: 's', t: S.splinter, face: 'deck' });
    return out;
  }
  if (part === 'bow') return [{ k: 'f', t: S.bow, face: 'end' }];
  if (part === 'stern') return [{ k: 'a', t: S.bow, face: 'end' }];
  if (part === 'superstructure') return [{ k: 'u', t: S.works, face: 'side' }];
  const out = [{ k: S.boxed ? 'b' : 'p', t: S.belt, face: 'side' }];
  if (S.bulkhead > 0) out.push({ k: 'k', t: S.bulkhead, face: 'side' });
  return out;
}

/**
 * Walk a shell through the layers.
 *
 * `pen` is what it can still go through, in millimetres of plate met square;
 * `cosOf(face)` how square it meets a plate facing that way; `fuseArm` the
 * thickness of plate it has to have been through for its fuse to start.
 * Returns where it stopped (the layer index, or -1 if it beat them all), what
 * it had left, whether its fuse is running, and what the first plate was
 * worth against it -- which is what decides a shatter.
 */
export function walkLayers(layers, pen, cosOf, fuseArm = 0) {
  let rem = pen;
  let through = 0;
  let first = 0;
  let total = 0;
  const met = [];
  for (let i = 0; i < layers.length; i++) {
    const L = layers[i];
    const eff = L.t / Math.max(0.18, cosOf(L.face));
    if (i === 0) first = eff;
    met.push(Math.round(eff));
    if (rem < eff) return { stop: i, rem, armed: through >= fuseArm, first, total: total + eff, met };
    rem -= eff;
    total += eff;
    through += L.t;
  }
  return { stop: -1, rem, armed: through >= fuseArm, first, total, met };
}

/**
 * How thick the roof of a mounting is, in millimetres: what a bomb coming
 * down on it has to get through. `kind` is 'main', 'sec' or 'aa'.
 *
 * A capital ship's turret is the best-protected thing aboard her after her
 * magazines -- an Iowa's gunhouse roof is seven and a quarter inches, a
 * Yamato's ten and a half -- while a destroyer's five-inch mount and every
 * light gun on every ship is a splinter shield at most. That difference is
 * the whole of why a dive bomber can wreck a cruiser's turret and only
 * shake a battleship's.
 */
const TURRET_ROOF = {
  // The Standards' fourteen- and sixteen-inch gunhouses, the Ise's and her
  // sister the Hyuga's, and the Implacable's 4.5-inch.
  texas: 102, newmexico: 127, maryland: 127, pennsylvania: 127, ise: 152, hyuga: 152, owari: 152, implacable: 6, hosho: 6, soryu: 6, akagi: 25, taiho: 25, tone: 25, aoba: 25, agano: 25, renown: 229, repulse: 229,
  // The Warspite's fifteen-inch gunhouses as rebuilt, and the Illustrious's 4.5-inch.
  warspite: 229, illustrious: 6,
  fletcher: 3, evarts: 3, hclass: 3, tribal: 3, z1: 3, z57: 6, soldati: 3, matsu: 3, yukikaze: 3, fubuki: 3, shimakaze: 3, yugumo: 3, samidare: 3, victory: 0, essex: 3, lexington: 3, dunkerque: 150, guangzhou: 10, sovremenny: 10, slava: 10, burke: 13, cleveland: 76, brooklyn: 51, county: 25, indianapolis: 64, desmoines: 102, hipper: 70, spee: 105, scheer: 105, type7c: 0, type7c41: 0, uclass3: 0, surcouf: 25, sboat: 0,
  tillman: 280, morosini: 200, richelieu: 170, scharnhorst: 150, hagen: 130, bismarck: 130, tirpitz: 130, soyuz: 230, hood: 127, kgv: 152, rodney: 184,
  northcarolina: 178, massachusetts: 184, iowa: 184, montana: 184, louisiana: 184, oregon: 250, missouri: 184, kongo: 152, amagi: 152, fuso: 152, mutsu: 152, agincourt: 76, musashi: 270, yamato: 270, satsuma: 300, satsuma2: 300,
  takao: 25, maya: 25, suzuya: 25, yodo: 40, mogami: 25, baltimore: 76, alaska: 127, ticonderoga: 51, leviathan: 102, ajax: 25, deruyter: 30, borgia: 50, shinano: 6, shokaku: 6, hornet: 3, enterprise: 3, grafzeppelin: 20,
  // The ships of November 2026: the Revenge's and the Tennessee's fifteen-
  // and fourteen-inch gunhouses, the Littorios' and the Montanas', the treaty
  // cruisers' thin gunhouses, the Atlanta's and the light cruisers' splinter
  // proof mounts, and the Project 1144's AK-100.
  revenge: 127, roma: 200, doria: 100, tennessee: 127, g3: 432, n3: 457, pt: 0, aquila: 20, bearn: 20, midwaycv: 25, ryujo: 6, wasp: 3, ironduke: 76, nevada: 127, maine: 184, wichita: 51, pensacola: 38, neworleans: 64, fargo: 76, atlanta: 3,
  furutaka: 25, kitakami: 3, tenryu: 3, yubari: 3, oyodo: 25, kirov: 50, algerie: 70, trento: 40, nakhimov: 13,
  // And those of the end of the month: the battleships' heavy gunhouses, the
  // super cruisers' and the cruisers' lighter ones.
  hannover: 220, ushakov: 230, vanguard: 152, lorraine: 160, sevastopol: 125, b65: 100, napoli: 60, conde: 50, chapayev: 65, sanmartin: 76,
  // And those of its last week: the H-41's and the hybrid's battleship
  // gunhouses, the large cruisers', the Puerto Rico's (the Alaska's own), the
  // Dido's light ones and the Ranger's open 5"/25s.
  kurfurst: 240, aki: 270, hildebrand: 150, beowulf: 130, puertorico: 127, dido: 25, ranger: 3, casablanca: 0, bogue: 0,
  // The Frithjof's, the Scharnhorst's own triple; the Stalingrad's and the
  // Tosa's.
  frithjof: 150, stalingrad: 125, tosa: 230,
  // The Akizuki's enclosed 10 cm gunhouses, splinter-proof; the Gato has none.
  akizuki: 3, gato: 0,
  // The Nagato's 41 cm gunhouses as rebuilt, their roofs thickened to 250 mm.
  nagato: 250,
  // The Arkhangelsk's, the Royal Sovereign's fifteen-inch gunhouses as built.
  arkhangelsk: 127,
  // The Tiger's 13.5-inch, their roofs brought up to five inches with her decks.
  tiger: 127,
  // The Fiji's triple 6-inch gunhouses, an inch of plate; and her twin 4-inch.
  fiji: 25,
  // The Lion's triple 16-inch, the King George Vs' gunhouse roofs.
  lion: 152,
  // A Liberty ship's 4-inch: an open gun behind a splinter shield.
  liberty: 6,
  // A Higgins boat's Brownings: a thin shield on the pintle, and the sky.
  higgins: 3,
};
const SEC_ROOF = {
  akagi: 6, tone: 6, aoba: 6, agano: 6, renown: 25, repulse: 6, warspite: 25,
  texas: 25, newmexico: 25, maryland: 25, pennsylvania: 25, ise: 25, owari: 25,
  guangzhou: 6, sovremenny: 6, slava: 6, burke: 6, dunkerque: 20, iowa: 25, montana: 25, louisiana: 50, oregon: 50, missouri: 25, northcarolina: 25, massachusetts: 25, cleveland: 25, brooklyn: 3, county: 6, indianapolis: 3, desmoines: 25, baltimore: 25, alaska: 25, ticonderoga: 13, leviathan: 25, ajax: 6, bismarck: 35, tirpitz: 35, soyuz: 50,
  borgia: 10,
  revenge: 76, roma: 70, doria: 25, tennessee: 25, g3: 25, n3: 50, pt: 0, aquila: 6, bearn: 6, ironduke: 25, nevada: 25, maine: 25, wichita: 3, pensacola: 3, neworleans: 3, fargo: 25, furutaka: 6, oyodo: 6, yubari: 3, kirov: 6, algerie: 10, trento: 6,
  hannover: 40, ushakov: 50, vanguard: 25, lorraine: 160, sevastopol: 50, b65: 6, napoli: 25, conde: 20, chapayev: 25,
  kurfurst: 40, hildebrand: 40, beowulf: 40, aki: 25, puertorico: 25,
  frithjof: 50, stalingrad: 25, tosa: 25,
  // The Gato's 5"/25: an open gun on her casing.
  gato: 0, arkhangelsk: 76, fiji: 6, lion: 25,
  // The Nagato's 14 cm casemate shields.
  nagato: 25,
  // The Mogamis' 127 mm behind splinter shields, their 100 mm and the Yodo's
  // 127 mm in light enclosed gunhouses.
  suzuya: 3, mogami: 6, yodo: 6,
  scharnhorst: 35, hagen: 30, tillman: 50, morosini: 40, richelieu: 70, musashi: 25, yamato: 25, satsuma: 25, satsuma2: 25, hood: 25, kgv: 25, rodney: 25, kongo: 25, amagi: 25, fuso: 25, mutsu: 25, agincourt: 25,
};
export function mountRoof(cls, kind) {
  if (kind === 'main') return TURRET_ROOF[cls.id] ?? Math.round((cls.armor?.deck || 20) * 1.2);
  if (kind === 'sec') return SEC_ROOF[cls.id] ?? 10;
  return 0;
}
