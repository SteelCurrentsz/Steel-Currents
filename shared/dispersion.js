// How closely each weapon shoots.
//
// Two different things put a round somewhere other than where it was wanted,
// and they do not look alike:
//
//   dispersion   what the gun and its ammunition do. Rounds fired one after
//                another, laid the same, do not land in one hole: each goes
//                its own way. A gun's figure, whoever is firing it.
//   laying       what the man, the director and the sight do. Everything fired
//                in that moment goes the same way off: the salvo falls short
//                all together, the stream passes ahead of her all together.
//
// Every weapon used to have one figure for both, near enough the same for all
// of them, and a Phalanx's rounds went over the sky as widely as an Oerlikon's.
//
// The figures. `p` is for a gun laid on a range: its rounds' standard deviation
// in range, in per cent of the range. `m` is for one fired straight at a thing:
// the standard deviation of its cone, each way, in thousandths of a radian.
// `aim` is how far the laying of a light gun wanders, in the same thousandths;
// `lay` how much of a big gun's laying error it has against a wartime gun's; `v`
// the speed its round leaves at, metres a second.
//
// Marked (r) where a trial of the gun gives the figure, turned into a standard
// deviation: a pattern of nine rounds is about three of them across, and a
// circle that holds eight rounds in ten 1.8 of them out from its middle. Most of
// the rest are estimates, off what is said of the gun (a common cradle, a
// mounting that shook, a brace on the barrels) and off guns like it: nobody
// published a trial that could be found.

const BIG = [
  // The missile age: stabilised, radar and computer laid, every round weighed.
  [/Mk 45\b/, { p: 0.35, lay: 0.45, m: 0.6 }],
  [/Mk 71\b/, { p: 0.28, lay: 0.45, m: 0.5 }],
  [/AK-130/, { p: 0.4, lay: 0.5, m: 0.7 }],
  [/AK-100/, { p: 0.38, lay: 0.5, m: 0.7 }],
  [/^76 mm\/62 DP/, { p: 0.35, lay: 0.45, m: 0.6 }],
  [/SM-5-1|100 mm\/59/, { p: 0.55, lay: 0.75, m: 0.9 }],
  [/BL-109A/, { p: 0.6, lay: 0.8 }],
  [/Mk 16 RF/, { p: 0.4, lay: 0.85 }],
  // American. 16"/50, 1987: 220 yards across at 34,000 (r). 14"/50: 300 to 400 at
  // 20,000 as rebuilt, 700 before (r). 5"/38: 470 at 12,000 (r).
  [/^16"\/50/, { p: 0.28 }],
  [/^16"\/45 Mk 6/, { p: 0.38 }],
  [/^16"\/45/, { p: 0.5 }],
  [/^14"\/50 Mk 4/, { p: 0.75 }],
  [/^14"\/50/, { p: 0.55 }],
  [/^14"\/45/, { p: 0.52 }],
  [/^12"\/50 Mk 8/, { p: 0.38 }],
  [/^(18"\/48|24"\/50)/, { p: 0.4 }],
  // Its three barrels in one sleeve, a yard and a half apart: it scattered badly.
  [/^8"\/55 Mk 9/, { p: 0.8 }],
  [/^8"\/55/, { p: 0.48 }],
  [/^6"\/47/, { p: 0.6 }],
  [/^5"\/38/, { p: 1.0, m: 1.3 }],
  [/^5"\/25/, { p: 1.1, m: 1.5 }],
  [/^5"\/54 Mk 16/, { p: 0.8, m: 1.1 }],
  [/^5"\/51/, { p: 0.8 }],
  // Japanese. 46 cm: 400 to 500 metres at its longest range (r).
  [/^46 cm/, { p: 0.36 }],
  [/^51 cm/, { p: 0.38 }],
  [/^(41 cm|31 cm)/, { p: 0.42 }],
  [/^35\.6 cm/, { p: 0.48 }],
  [/^20(\.3 cm| cm|3 mm)\/50.*Year|^20\.3 cm\/50 Type 3/, { p: 0.6 }],
  [/^15\.?5 (cm|mm)\/60|^155 mm\/60/, { p: 0.5 }],
  // French. 38 cm: 525 metres at 26,500, 300 once the middle guns fired a beat late (r).
  [/^380 mm\/45 Mle 1935/, { p: 0.6 }],
  [/^330 mm/, { p: 0.65 }],
  [/^340 mm/, { p: 0.6 }],
  // Italian: charges that were not alike, and cruisers' barrels side by side in one cradle.
  [/^381 mm\/50/, { p: 0.75 }],
  [/^320 mm/, { p: 0.75 }],
  [/^(152 mm\/5[35]|203 mm\/50) Ansaldo/, { p: 0.85 }],
  [/^120 mm\/50 OTO/, { p: 0.95 }],
  [/^457 mm/, { p: 0.6 }],
  // German and British.
  [/^(38|42|50\.8) cm/, { p: 0.38 }],
  [/^(28|30\.5) cm/, { p: 0.38 }],
  [/^20\.3 cm SK/, { p: 0.45 }],
  [/^15 cm SK/, { p: 0.6 }],
  [/^10\.5 cm SK/, { p: 0.8, m: 1.1 }],
  [/^12\.7 cm SK/, { p: 0.7, m: 1.1 }],
  [/^8\.8 cm/, { p: 0.75, m: 1.0 }],
  [/^15 cm\/50 Bofors/, { p: 0.6 }],
  [/^12\.8 cm/, { p: 0.7, m: 1.0 }],
  [/^15"\/42/, { p: 0.42 }],
  [/^14"\/45 Mk VII/, { p: 0.45 }],
  [/^16"\/45 Mk I\b/, { p: 0.52 }],
  [/^18"\/45/, { p: 0.45 }],
  [/^13\.5"\/45/, { p: 0.55 }],
  [/^12"\/45/, { p: 0.65 }],
  [/^8"\/50 (BL )?Mk VIII/, { p: 0.55 }],
  [/^6"\/50 Mk V DP/, { p: 0.6, m: 0.9 }],
  [/^6"\/(45|50) BL/, { p: 0.85 }],
  [/^5\.25"/, { p: 0.7, m: 1.0 }],
  [/4\.5"/, { p: 0.75, m: 1.1 }],
  [/^4\.7"/, { p: 0.8, m: 1.2 }],
  [/^6"\/50 Mk XXII/, { p: 0.7 }],
  [/^3-inch 12 cwt/, { p: 1.2, m: 1.9 }],
  [/^4"\/45 QF Mk V|^4" QF Mk XVI/, { p: 0.85, m: 1.2 }],
  [/^4"\//, { p: 1.0, m: 1.5 }],
  [/3" 20 cwt/, { p: 1.2, m: 1.9 }],
  // American three-inch, the old gun and the quick one.
  [/^3"\/50 Mk 33/, { p: 0.7, lay: 0.75, m: 0.9 }],
  [/^3"\//, { p: 1.0, m: 1.5 }],
  // Japanese secondaries and high-angle guns: the Type 98 long and flat, the Type 89 short.
  [/^15\.2 cm\/50/, { p: 0.7 }],
  [/^14 cm\/50/, { p: 0.75 }],
  [/^12\.7 cm\/50 Type 3/, { p: 0.75, m: 1.3 }],
  [/^150 mm\/55/, { p: 0.65 }],
  [/Type 98/, { p: 0.7, m: 1.0 }],
  [/Type 89/, { p: 0.95, m: 1.4 }],
  [/^12 cm\/45|^8 cm\/40/, { p: 1.1, m: 1.7 }],
  // French, by calibre.
  [/^240 mm\/55/, { p: 0.6 }],
  [/^203 mm\/50 (Model|Mle) 1924/, { p: 0.6 }],
  [/^15[25] mm\/5[05] M/, { p: 0.65 }],
  [/^138\.6 mm/, { p: 0.8 }],
  [/^130 mm\/45/, { p: 0.8, m: 1.3 }],
  [/^100 mm\/45/, { p: 0.85, m: 1.3 }],
  [/^75 mm\/50 Mod/, { p: 1.1, m: 1.6 }],
  // Italian: the 135 was the close-shooting one.
  [/^135 mm\/45/, { p: 0.6, m: 0.9 }],
  [/^90 mm\/50/, { p: 0.7, m: 1.0 }],
  [/^75 mm\/50 Ansaldo/, { p: 0.8, m: 1.1 }],
  [/^65 mm\/64/, { p: 0.8, m: 1.1 }],
  [/^100 mm\/47/, { p: 1.0, m: 1.5 }],
  [/^254 mm/, { p: 0.6 }],
  [/^152 mm\/47/, { p: 0.75 }],
  // Soviet. The 180 mm's three barrels lay in one cradle, close together.
  [/^406 mm/, { p: 0.45 }],
  [/^305 mm/, { p: 0.45 }],
  [/^180 mm\/57/, { p: 0.8 }],
  [/^152 mm.*B-38/, { p: 0.55 }],
  [/B-54|B-34/, { p: 0.75, m: 1.1 }],
  [/^130 mm\/58/, { p: 0.75, m: 1.1 }],
  // Rockets go their own way as soon as they are off the rail; left as they were.
  [/M-13|rocket/i, { p: 0 }],
];

const LIGHT = [
  // Six barrels clamped in a brace, and the mounting watches its own rounds go by
  // and puts them on. The M61 without the brace put eight in ten inside eight
  // thousandths (r); the Phalanx's own figure is not published.
  [/Phalanx/, { p: 0.25, lay: 0.12, m: 0.65, aim: 0.35, v: 1030 }],
  [/Kashtan/, { p: 0.35, lay: 0.18, m: 1.0, aim: 0.5, v: 860 }],
  [/AK-630/, { p: 0.4, lay: 0.2, m: 1.15, aim: 0.6, v: 880 }],
  [/25 mm Mk 38/, { p: 0.5, lay: 0.5, m: 0.8, aim: 1.6, v: 1100 }],
  [/SM-20-ZIF/, { p: 0.7, lay: 0.8, m: 1.1, aim: 2.5, v: 900 }],
  [/^57 mm twin/, { p: 0.7, lay: 0.8, m: 1.2, aim: 2.2, v: 880 }],
  [/BL-120/, { m: 1.8, aim: 3.5, v: 900 }],
  // Power worked, on a director or a radar of their own.
  [/STAAG/, { m: 1.1, aim: 1.8, v: 880 }],
  [/Bofors Mk VI\b/, { m: 1.2, aim: 2.4, v: 880 }],
  [/Bofors (Mk III|Mk VII)|^4 cm Flak 28/, { m: 1.1, aim: 4.5, v: 880 }],
  [/Bofors/, { m: 1.2, aim: 3.2, v: 880 }],
  [/Type 5\b/, { m: 1.4, aim: 6, v: 900 }],
  // Slow heavy rounds out of eight barrels that ran back in turn.
  [/2-pdr/, { m: 2.8, aim: 5, v: 710 }],
  [/40 mm Type 91/, { m: 3.2, aim: 8.5, v: 600 }],
  [/^1\.1"/, { m: 2.0, aim: 5, v: 820 }],
  // It shook itself off its target, and its sights could not follow a fast one.
  [/25 mm Type 96 single/, { m: 3.0, aim: 10, v: 890 }],
  [/25 mm Type 96/, { m: 3.4, aim: 8.5, v: 890 }],
  [/Oerlikon/, { m: 2.2, aim: 7, v: 835 }],
  [/Vierling|vierling/, { m: 1.8, aim: 5.5, v: 835 }],
  [/^2 cm/, { m: 1.7, aim: 6.5, v: 835 }],
  [/^3 cm/, { m: 2.1, aim: 5.5, v: 900 }],
  [/SK C\/30/, { m: 0.8, aim: 4, v: 1000 }],
  [/^3\.7 cm/, { m: 1.3, aim: 4.5, v: 845 }],
  [/^5\.5 cm/, { m: 0.9, aim: 2.8, v: 1020 }],
  [/^20 mm\/65/, { m: 1.9, aim: 7, v: 840 }],
  [/^37 mm\/54/, { m: 1.7, aim: 5.5, v: 800 }],
  [/^37 ?mm(\/50)? M(le|od)/, { m: 1.2, aim: 5, v: 810 }],
  [/^37 mm/, { m: 1.4, aim: 5, v: 880 }],
  [/DShK/, { m: 2.6, aim: 9, v: 850 }],
  [/Browning|\.50 cal/, { m: 2.2, aim: 8, v: 880 }],
  [/Vickers/, { m: 3.0, aim: 8.5, v: 770 }],
  [/13\.2 ?mm/, { m: 3.0, aim: 8.5, v: 795 }],
];

/** What an aeroplane's guns do, by the gun. `m` and `v` as above. */
const AIR = {
  // Three in four inside four thousandths (r).
  m2: { m: 1.2, v: 870 },
  hispano: { m: 1.1, v: 850 },
  type99: { m: 1.6, v: 600 },
  type97: { m: 1.6, v: 745 },
  mgff: { m: 0.8, v: 600 },
  breda: { m: 1.6, v: 765 },
  rifle: { m: 1.7, v: 820 },
  mk108: { m: 0.8, v: 540 },
  mk214: { m: 0.5, v: 920 },
  // Eight in ten inside eight thousandths across (r).
  m61: { m: 2.2, v: 1050 },
  // Eight in ten inside five thousandths of the middle (r).
  gau8: { m: 2.8, v: 1010 },
  gau22: { m: 1.2, v: 1040 },
  giat30: { m: 0.9, v: 1025 },
  gsh301: { m: 1.0, v: 860 },
  gsh302: { m: 1.4, v: 870 },
  a42: { m: 0.9, v: 960 },
  mk44: { m: 0.6, v: 1080 },
  // Fired by hand off a ring or out of a door.
  flexible: { m: 3.0, v: 760 },
  flexible50: { m: 2.4, v: 870 },
  door: { m: 2.2, v: 850 },
};

/** Which gun each aeroplane fires forward. */
const FORWARD = {
  seafire: 'hispano', firefly: 'hispano', corsair: 'hispano', ln401: 'hispano',
  zero: 'type99', a5m: 'type97', val: 'type97', tenzan: 'type97', suisei: 'type97', kate: 'type97', jake: 'type97', kor1: 'type97',
  re2001: 'breda', re2001g: 'breda', ro43: 'rifle', d373: 'rifle', devastator: 'rifle', kingfisher: 'rifle',
  bf109: 'mgff', arado: 'mgff', ju87c: 'rifle', ju87d: 'rifle',
  hellcat: 'm2', wildcat: 'm2', dauntless: 'm2', avenger: 'm2', mitchell: 'm2', p51: 'm2',
  me262: 'mk108', me262u4: 'mk214',
  f18: 'm61', f35: 'gau22', rafale: 'giat30', su33: 'gsh301', mig29k: 'gsh301', su25: 'gsh302', ka52: 'a42',
  a10: 'gau8', ac130: 'mk44', nh90: 'door', sh60: 'door', ka27: 'door',
};

/** An aeroplane's forward guns: `{ m, v }`. */
export const airGun = (kind) => AIR[FORWARD[kind]] || AIR.m2;
/** Those worked by hand: `door`, or a gunner's ring by its bore. */
export const handGun = (cal, door = false) => (door ? AIR.door : cal >= 12 ? AIR.flexible50 : AIR.flexible);

/** What a tank's gun does, thousandths of a radian each way, by its bore: long guns shot closest. */
export const tankGun = (cal) => ({ 88: 0.35, 85: 0.5, 75: 0.5, 47: 0.55 }[Math.round(cal)] ?? 0.6);

/** Whether a gun has a line of its own above (a test asks it of every ship's). */
export const named = (gun) => ((gun.caliber || 20) < 60 ? LIGHT : BIG).some(([re]) => re.test(gun.name || ''));

const CACHE = new Map();

/** The whole of a gun's figures; `gun` is a battery off a datasheet (its name and calibre). */
export function dispersionOf(gun) {
  const cal = gun?.caliber || 20;
  const name = gun?.name || '';
  const key = `${name}|${cal}`;
  let D = CACHE.get(key);
  if (D) return D;
  const light = cal < 60;
  const hit = (light ? LIGHT : BIG).find(([re]) => re.test(name));
  const own = hit ? hit[1] : {};
  D = {
    p: own.p ?? (light ? 1.2 : cal >= 200 ? 0.55 : cal >= 120 ? 0.75 : 0.9),
    lay: own.lay ?? 1,
    m: own.m ?? (light ? 2.2 : 1.3),
    aim: own.aim ?? (light ? 7 : 4),
    v: own.v ?? 830,
  };
  CACHE.set(key, D);
  return D;
}

/**
 * A big gun's error at range `d`, in metres one standard deviation in range:
 * `each` for every round by itself and `all` for what the salvo is out by together.
 *
 * `sigma` is how well the ship shoots (her datasheet's, and what a refit does to
 * it) and settles the whole; the gun's own share of it comes out of the table, and
 * what is left over is the laying.
 */
export function gunError(gun, d) {
  const D = dispersionOf(gun);
  const whole = (d * 0.0125) / (gun.sigma || 1.5);
  // No gun is worse by itself than gun and laying were together.
  const each = Math.min(whole * 0.95, (d * D.p) / 100);
  if (!D.p) return { each: whole, all: 0 };
  return { each: D.lay < 1 ? (d * D.p) / 100 : each, all: Math.sqrt(Math.max(0, whole * whole - each * each)) * D.lay };
}

/** One draw off a bell curve each way, from any source of noughts to ones. */
export function scatter(rng, out = [0, 0]) {
  const u = Math.sqrt(-2 * Math.log(Math.max(1e-6, rng()))), a = rng() * Math.PI * 2;
  out[0] = Math.max(-2.6, Math.min(2.6, u * Math.cos(a)));
  out[1] = Math.max(-2.6, Math.min(2.6, u * Math.sin(a)));
  return out;
}
