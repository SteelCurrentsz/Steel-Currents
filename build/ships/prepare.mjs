// Steel Currents: Naval Battles. Cuts for the game a ship made for it in Blender
// (build/ships/). Each mounting's seat, bearing and trunnions come out of the
// .glb itself, where run.py put them; build/kriss-hull.mjs does the rest.
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { prepare } from '../kriss-hull.mjs';
import { SATSUMA_PAINTS, BOOT } from '../kriss-paints.mjs';

/** The mouths of the finer 12 cm launcher's twenty-eight tubes, off its trunnion: shelves of six, six, six, five and five. */
const RACK = [6, 6, 6, 5, 5].flatMap((n, r) => [...Array(n)].map((_, k) => [+(0.155 * (2.5 - k)).toFixed(4), +(0.205 * (2 - r) + 0.02).toFixed(3)]));
// The five mouths of the 21-inch quintuple tubes (tubes21.py).
const CANS141 = [[0.35, 3.785, 1.859], [-0.35, 3.785, 1.859], [0.35, 3.212, 2.261], [-0.35, 3.212, 2.261]];      // the Harpoon's four covers (usn_mounts.py)
/** The middles of a Mark 41's lids: `nx` by `ny` modules of eight (usn_mounts.py), `y` the lids' tops. */
const cells41 = (nx, ny, y) => Array.from({ length: nx * ny * 8 }, (_, k) => { const c = k % 4, i = Math.floor(k / 4) % nx, r = Math.floor(k / (4 * nx)); return [(i - (nx - 1) / 2) * 3.43 + (c - 1.5) * 0.8, y, (Math.floor(r / 2) - (ny - 1) / 2) * 2.06 + (r % 2 ? 0.49 : -0.49)].map((v) => +v.toFixed(3)); });
const LANES21 = [-1.4, -0.7, 0, 0.7, 1.4].map((x) => [x, 1.06, 4.35]);

/** How each kind of mounting is cut: what the game's sheet calls its piece, its barrels, how many faces it may keep. */
const GUNS = {
  s38e: { as: 'sec', guns: 1, tris: 6500, barrelTris: 2600 }, s38o: { as: 'sec', guns: 1, tris: 6500, barrelTris: 1700 },
  dp25: { as: 'dp', guns: 1, tris: 6000, barrelTris: 1700 },
  m38f: { as: 'dp', guns: 2, tris: 12000, barrelTris: 2400 },
  m25o: { as: 'dp', guns: 1, tris: 3000, barrelTris: 1300 },
  s54m: { as: 'dp', guns: 1, tris: 7000, barrelTris: 1300 },
  oerm: { as: 'main', guns: 1, tris: 3600, barrelTris: 1500 }, m50r: { as: 'aa2', guns: 2, tris: 5200, barrelTris: 2600 },
  m76s: { as: 'main', guns: 1, tris: 4000, barrelTris: 1500 }, hhog: { as: 'hedgehog', whole: true, tris: 9000, error: 0.003, rest: 0 },
  m102s: { as: 'main', guns: 1, tris: 5000, barrelTris: 1600 },
  s76v: { as: 'sec', guns: 1, tris: 4000, barrelTris: 1500 },
  m127o: { as: 'main', guns: 1, tris: 7000, barrelTris: 2200 },
  t610q: { as: 'main', guns: 4, tris: 24000, barrelTris: 6400 }, t610qf: { as: 'main', guns: 4, tris: 30000, barrelTris: 6400 }, t457t: { as: 'main', guns: 2, tris: 24000, barrelTris: 5000 }, s54f: { as: 'sec', guns: 2, tris: 12000, barrelTris: 2400 },
  cwp: { as: 'ciws', guns: 1, tris: 14000, barrelTris: 9000 }, abl: { as: 'abl', whole: true, tris: 9000, error: 0.003 }, t406c3m: { as: 'main', guns: 3, tris: 16000, barrelTris: 6000 },
  nssm: { as: 'sparrow', guns: 1, tris: 7000, barrelTris: 6000 }, ramm: { as: 'ram', guns: 1, tris: 6000, barrelTris: 7000 }, sad: { as: 'sadral', guns: 1, tris: 5000, barrelTris: 9000 },
  mk45: { as: 'main', guns: 1, tris: 9000, barrelTris: 2400 }, mk38: { as: 'sec', guns: 1, tris: 4000, barrelTris: 2200 }, tt3: { as: 'tubes', tubes: 3, tris: 7000 },
  g203: { as: 'main', guns: 1, tris: 12000, barrelTris: 2600 }, o76: { as: 'sec', guns: 1, tris: 6000, barrelTris: 2200 },
  dp38o: { as: 'dp', guns: 1, tris: 6500, barrelTris: 1700 },
  dp30: { as: 'main', guns: 1, tris: 6500, barrelTris: 2600 },
  tt5: { as: 'tubes', tubes: 5, tris: 20000 }, tt5s: { as: 'tubes', tubes: 5, tris: 20000 },
  tt4g: { as: 'tubes', tubes: 4, tris: 17000 }, tt4s: { as: 'tubes', tubes: 4, tris: 17000 },
  aa2: { as: 'bofors', guns: 2, tris: 3600, barrelTris: 1800 },
  t203r: { as: 'main', guns: 3, tris: 7200, barrelTris: 2300 }, s25: { as: 'sec', guns: 1, tris: 3000, barrelTris: 1300 }, s25w: { as: 'sec', guns: 1, tris: 6000, barrelTris: 1700 },
  t203b3: { as: 'main', guns: 3, tris: 9000, barrelTris: 2600 }, t152c3: { as: 'main', guns: 3, tris: 9000, barrelTris: 2300 }, s38t: { as: 'sec', guns: 2, tris: 6500, barrelTris: 1700 }, m38t: { as: 'main', guns: 2, tris: 6500, barrelTris: 1700 }, m38r: { as: 'main', guns: 2, tris: 7600, barrelTris: 1700 },
  t406c3: { as: 'main', guns: 3, tris: 16000, barrelTris: 6000 }, t406c3q: { as: 'main', guns: 3, tris: 18000, barrelTris: 6000 }, t406c3f: { as: 'main', guns: 3, tris: 18000, barrelTris: 6000 },
  t305m8: { as: 'main', guns: 3, tris: 24000, barrelTris: 6000 }, t406m6: { as: 'main', guns: 3, tris: 24000, barrelTris: 6000 }, t406m6q: { as: 'main', guns: 3, tris: 32000, barrelTris: 6000 },
  // The old battleships' (usn_std.py).
  t406v4: { as: 'main', guns: 4, tris: 14000, barrelTris: 6400 }, s54d: { as: 'sec', guns: 2, tris: 7000, barrelTris: 2600 }, dp76d: { as: 'dp', guns: 2, tris: 5600, barrelTris: 2000 },
  t356t1: { as: 'main', guns: 2, tris: 12000, barrelTris: 3200 }, t356t2: { as: 'main', guns: 2, tris: 27000, barrelTris: 3200 }, t356t3: { as: 'main', guns: 2, tris: 17000, barrelTris: 3200 }, s76s: { as: 'aa3', guns: 1, tris: 2600, barrelTris: 1000 },
  t356c6: { as: 'main', guns: 3, tris: 13000, barrelTris: 4800 }, s51o: { as: 'sec', guns: 1, tris: 2600, barrelTris: 1100 },
  t356c4: { as: 'main', guns: 3, tris: 13000, barrelTris: 4800 }, t356c4k: { as: 'main', guns: 3, tris: 20000, barrelTris: 4800 },
  t356c5: { as: 'main', guns: 3, tris: 13000, barrelTris: 4800 }, t356c5p: { as: 'main', guns: 3, tris: 22000, barrelTris: 4800 },
  t406c5: { as: 'main', guns: 2, tris: 10000, barrelTris: 3200 }, t406c5p: { as: 'main', guns: 2, tris: 20000, barrelTris: 3200 }, s51f: { as: 'sec', guns: 1, tris: 2600, barrelTris: 1100 }, s25a: { as: 'aa5', guns: 1, tris: 3000, barrelTris: 1300 },
  oer2: { as: 'oer2', guns: 2, tris: 3400, barrelTris: 2600 }, t203rf: { as: 'main', guns: 3, tris: 14000, barrelTris: 4800 }, dp76f: { as: 'tri', guns: 2, tris: 4200, barrelTris: 4200 },
  s38f: { as: 'sec', guns: 2, tris: 12000, barrelTris: 2400 }, bof4: { as: 'quad', guns: 4, tris: 9000, barrelTris: 4000 }, bof2: { as: 'twin', guns: 2, tris: 5200, barrelTris: 2000 }, oer1: { as: 'oer', guns: 1, tris: 2800, barrelTris: 1800 },
  t406c45: { as: 'main', guns: 3, tris: 16000, barrelTris: 6000 }, t406c45q: { as: 'main', guns: 3, tris: 18000, barrelTris: 6000 },
  t305c3: { as: 'main', guns: 3, tris: 13000, barrelTris: 4200 }, t406c2: { as: 'main', guns: 2, tris: 14000, barrelTris: 5000 }, dp76t: { as: 'dp', guns: 2, tris: 2600, barrelTris: 700 },
  s54t: { as: 'sec', guns: 2, tris: 6500, barrelTris: 1700 },
  t356c3: { as: 'main', guns: 3, tris: 14000, barrelTris: 4200 }, t356c2: { as: 'main', guns: 2, tris: 14000, barrelTris: 3000 },
  t203p2: { as: 'main', guns: 2, tris: 6500, barrelTris: 2000 }, t203p3: { as: 'main', guns: 3, tris: 7200, barrelTris: 2300 },
  aa11: { as: 'quad', guns: 4, tris: 2700, barrelTris: 2000 }, aa4: { as: 'quad', guns: 4, tris: 2700, barrelTris: 2000 },
  aa1: { as: 'oer', guns: 1, tris: 1500, barrelTris: 1400 },
  t120i: { as: 'main', guns: 2, tris: 12000, barrelTris: 3000 }, tt3i: { as: 'tubes', tubes: 3, tris: 16000, mouths: [[-0.71, 0.62, 3.75], [0, 0.62, 3.75], [0.71, 0.62, 3.75]] }, aa20d: { as: 'aa20', guns: 2, tris: 2600, barrelTris: 1400 }, mg13i: { as: 'mg', guns: 2, tris: 2200, barrelTris: 1400 },
  // The French navy's (marine.py).
  t203f: { as: 'main', guns: 2, tris: 9000, barrelTris: 2300 }, t203fr: { as: 'main', guns: 2, tris: 9600, barrelTris: 2300 },
  t203fl: { as: 'main', guns: 2, tris: 12000, barrelTris: 3000 }, aa37c: { as: 'aa37c', guns: 2, tris: 6000, barrelTris: 2200 },
  s100f: { as: 'sec', guns: 2, tris: 7000, barrelTris: 2600 }, tt3f: { as: 'tubes', tubes: 3, tris: 16000 },
  aa37f: { as: 'aa37', guns: 2, tris: 4500, barrelTris: 2500 }, aa13q: { as: 'aa20q', guns: 4, tris: 6000, barrelTris: 4400 },
  d155f: { as: 'main', guns: 1, tris: 7000, barrelTris: 1500 }, h75f: { as: 'dp', guns: 1, tris: 5500, barrelTris: 1900 },
  aa37s: { as: 'aa37', guns: 1, tris: 3000, barrelTris: 1700 }, aa13t: { as: 'aa13', guns: 2, tris: 3200, barrelTris: 2400 },
  // The Imperial Navy's (ijn.py).
  t41: { as: 'main', guns: 2, tris: 17000, barrelTris: 3200 },
  t41a: { as: 'main', guns: 2, tris: 19000, barrelTris: 3200 },
  t36k: { as: 'main', guns: 2, tris: 17000, barrelTris: 3200 }, t36kr: { as: 'main', guns: 2, tris: 19000, barrelTris: 3200 },
  t41r: { as: 'main', guns: 2, tris: 19000, barrelTris: 3200 }, m40v: { as: 'aa', guns: 2, tris: 7000, barrelTris: 3000 },
  c14: { as: 'sec', guns: 1, tris: 4000, barrelTris: 1100 },
  h127t: { as: 'ha', guns: 2, tris: 6500, barrelTris: 2400 },
  aa25t: { as: 'aa', guns: 3, tris: 5200, barrelTris: 3000 },
  aa25d: { as: 'aa25d', guns: 2, tris: 4200, barrelTris: 2200 },
  aa25s: { as: 'aa25s', guns: 1, tris: 2000, barrelTris: 1300 },
  rk12: { as: 'rk', guns: 28, tris: 6000, barrelTris: 3000 },
  // Drawn rivet by rivet off photographs (ijn_mounts.py): the gun houses are on no ship yet.
  g127h: { as: 'ha', fine: true, guns: 2, tris: 24000, barrelTris: 2400 }, g25h: { as: 'aa', fine: true, guns: 3, tris: 16000, barrelTris: 3600 }, rk28: { as: 'rk', fine: true, guns: 28, tris: 9000, barrelTris: 10000, mouths: RACK },
  // The United States Navy's, drawn the same way (usn_mounts.py): on no ship yet.
  oer20: { as: 'oer', fine: true, guns: 1, tris: 7000, barrelTris: 10000 }, bof40t: { as: 'twin', fine: true, guns: 2, tris: 22000, barrelTris: 17000 }, bof40q: { as: 'quad', fine: true, guns: 4, tris: 29000, barrelTris: 30000 },
  dp538: { as: 'sec', fine: true, guns: 2, tris: 20000, barrelTris: 5000 },
  tt21h: { as: 'tubes', fine: true, tubes: 5, tris: 50000, mouths: LANES21 }, tt21o: { as: 'tubes', fine: true, tubes: 5, tris: 47000, mouths: LANES21 },
  tt61q: { as: 'tubes', fine: true, tubes: 4, tris: 46000, mouths: [-1.185, -0.395, 0.395, 1.185].map((x) => [x, 1.02, 4.62]) }, tt61t: { as: 'tubes', fine: true, tubes: 3, tris: 38000, mouths: [-0.79, 0, 0.79].map((x) => [x, 1.02, 4.62]) },
  tt21q: { as: 'tubes', fine: true, tubes: 4, tris: 38000, mouths: [-1.05, -0.35, 0.35, 1.05].map((x) => [x, 1.06, 4.35]) }, tt21t: { as: 'tubes', fine: true, tubes: 3, tris: 30000, mouths: LANES21.slice(1, 4) },
  hpn4: { as: 'hpn', fine: true, whole: true, tris: 33000, error: 0.001, mouths: CANS141 },
  phx: { as: 'ciws', fine: true, guns: 1, tris: 16000, barrelTris: 15000 }, phxb: { as: 'ciws', fine: true, guns: 1, tris: 16000, barrelTris: 18000 },
  t16m7: { as: 'main', fine: true, guns: 3, tris: 30000, barrelTris: 17000 },
  t16m6: { as: 'main', fine: true, guns: 3, tris: 32000, barrelTris: 16000 },
  t16m5: { as: 'main', fine: true, guns: 2, tris: 26000, barrelTris: 11000 },
  t14m4: { as: 'main', fine: true, guns: 3, tris: 28000, barrelTris: 14000 },
  t14nm: { as: 'main', fine: true, guns: 3, tris: 24000, barrelTris: 14000 },
  t14pa: { as: 'main', fine: true, guns: 3, tris: 24000, barrelTris: 14000 },
  t14tx: { as: 'main', fine: true, guns: 2, tris: 24000, barrelTris: 10000 },
  t12m8: { as: 'main', fine: true, guns: 3, tris: 27000, barrelTris: 12000 },
  t8ba: { as: 'main', fine: true, guns: 3, tris: 27000, barrelTris: 12000 },
  t8dm: { as: 'main', fine: true, guns: 3, tris: 30000, barrelTris: 12000 },
  t6cl: { as: 'main', fine: true, guns: 3, tris: 26000, barrelTris: 12000 },
  t6br: { as: 'main', fine: true, guns: 3, tris: 26000, barrelTris: 12000 },
  t8po: { as: 'main', fine: true, guns: 3, tris: 24000, barrelTris: 13000 },
  t8pt: { as: 'main', fine: true, guns: 2, tris: 24000, barrelTris: 9000 },
  s538e: { as: 'sec', fine: true, guns: 1, tris: 15000, barrelTris: 3000 },
  s538o: { as: 'sec', fine: true, guns: 1, tris: 17000, barrelTris: 3000 },
  s525: { as: 'sec', fine: true, guns: 1, tris: 17000, barrelTris: 2600 },
  s551: { as: 'sec', fine: true, guns: 1, tris: 11500, barrelTris: 4600 },
  q11: { as: 'aa', fine: true, guns: 4, tris: 15000, barrelTris: 1500 },
  h76t: { as: 'ha', fine: true, guns: 2, tris: 25000, barrelTris: 4200 },
  t46j: { as: 'main', fine: true, guns: 3, tris: 46000, barrelTris: 7800 },
  t41j: { as: 'main', fine: true, guns: 2, tris: 36000, barrelTris: 5800 },
  t36j: { as: 'main', fine: true, guns: 2, tris: 36000, barrelTris: 5800 },
  t203c: { as: 'main', fine: true, guns: 2, tris: 32000, barrelTris: 4800 },
  t203t: { as: 'main', fine: true, guns: 2, tris: 32000, barrelTris: 4800 },
  t155j: { as: 'main', fine: true, guns: 3, tris: 38000, barrelTris: 7200 },
  s127c: { as: 'main', fine: true, guns: 2, tris: 22000, barrelTris: 4700 },
  t38g: { as: 'main', fine: true, guns: 2, tris: 34000, barrelTris: 6500 },
  t28g: { as: 'main', fine: true, guns: 3, tris: 34000, barrelTris: 6000 },
  t20g: { as: 'main', fine: true, guns: 2, tris: 32000, barrelTris: 5500 },
  t15g3: { as: 'main', fine: true, guns: 3, tris: 32000, barrelTris: 5000 },
  t15g: { as: 'sec', fine: true, guns: 2, tris: 26000, barrelTris: 5000 },
  h105g: { as: 'ha', fine: true, guns: 2, tris: 34000, barrelTris: 5000 },
  m37t: { as: 'twin', fine: true, guns: 2, tris: 26000, barrelTris: 2000 },
  m20q: { as: 'quad', fine: true, guns: 4, tris: 20000, barrelTris: 4000 },
  s127g: { as: 'sec', fine: true, guns: 1, tris: 20000, barrelTris: 2500 },
  tt53q: { as: 'tubes', fine: true, tubes: 4, tris: 40000, mouths: [-0.99, -0.33, 0.33, 0.99].map((x, i) => [x, 1.14, i % 3 ? 5.06 : 5.36]) }, tt53t: { as: 'tubes', fine: true, tubes: 3, tris: 32000, mouths: [-0.66, 0, 0.66].map((x) => [x, 1.14, x ? 5.36 : 5.06]) },
  t15n: { as: 'main', fine: true, guns: 2, tris: 40000, barrelTris: 5500 },
  t14q3: { as: 'main', fine: true, guns: 4, tris: 42000, barrelTris: 11000 },
  t14t2: { as: 'main', fine: true, guns: 2, tris: 30000, barrelTris: 5600 },
  t16n1: { as: 'main', fine: true, guns: 3, tris: 42000, barrelTris: 8500 },
  t8c: { as: 'main', fine: true, guns: 2, tris: 24000, barrelTris: 3800 },
  t6r3: { as: 'main', fine: true, guns: 3, tris: 25000, barrelTris: 5800 },
  d525: { as: 'sec', fine: true, guns: 2, tris: 26000, barrelTris: 4400 },
  t47t: { as: 'main', fine: true, guns: 2, tris: 26000, barrelTris: 3800 },
  t4t: { as: 'dp', fine: true, guns: 2, tris: 24000, barrelTris: 3000 },
  pom8v: { as: 'pompom', fine: true, guns: 8, tris: 30000, barrelTris: 6400 },
  tt21bq: { as: 'tubes', fine: true, tubes: 4, tris: 40000, mouths: [-1.11, -0.37, 0.37, 1.11].map((x) => [x, 1.10, 4.55]) }, tt21b5: { as: 'tubes', fine: true, tubes: 5, tris: 46000, mouths: [-1.48, -0.74, 0, 0.74, 1.48].map((x) => [x, 1.10, 4.55]) },
  f380q: { as: 'main', fine: true, guns: 4, tris: 42000, barrelTris: 10000 },
  f330q: { as: 'main', fine: true, guns: 4, tris: 40000, barrelTris: 10000 },
  f203m: { as: 'main', fine: true, guns: 2, tris: 26000, barrelTris: 5200 },
  f152t: { as: 'main', fine: true, guns: 3, tris: 30000, barrelTris: 7600 },
  f138s: { as: 'main', fine: true, guns: 1, tris: 20000, barrelTris: 2500 },
  f100t: { as: 'dp', fine: true, guns: 2, tris: 22000, barrelTris: 2600 },
  f37t: { as: 'twin', fine: true, guns: 2, tris: 16000, barrelTris: 1600 },
  tt55t: { as: 'tubes', fine: true, tubes: 3, tris: 42000, mouths: [-0.74, 0, 0.74].map((x) => [x, 1.12, 4.42]) },
  t381v: { as: 'main', fine: true, guns: 3, tris: 42000, barrelTris: 8500 },
  t320v: { as: 'main', fine: true, guns: 3, tris: 40000, barrelTris: 8000 },
  t320u: { as: 'main', fine: true, guns: 2, tris: 36000, barrelTris: 5600 },
  t203v: { as: 'main', fine: true, guns: 2, tris: 30000, barrelTris: 4800 },
  t152v: { as: 'main', fine: true, guns: 3, tris: 36000, barrelTris: 7000 },
  d120i: { as: 'main', fine: true, guns: 2, tris: 23000, barrelTris: 2800 },
  d100i: { as: 'dp', fine: true, guns: 2, tris: 23000, barrelTris: 2600 },
  h90s: { as: 'dp', fine: true, guns: 1, tris: 18000, barrelTris: 1300 },
  aa37b: { as: 'twin', fine: true, guns: 2, tris: 19000, barrelTris: 5000 },
  aa20b: { as: 'aa2', fine: true, guns: 2, tris: 12000, barrelTris: 3200 },
  tt533i: { as: 'tubes', fine: true, tubes: 3, tris: 40000, mouths: [-0.70, 0, 0.70].map((x) => [x, 1.06, 4.10]) },
  t305g: { as: 'main', fine: true, guns: 3, tris: 42000, barrelTris: 7500 },
  t180m: { as: 'main', fine: true, guns: 3, tris: 38000, barrelTris: 7000 },
  t152k: { as: 'main', fine: true, guns: 3, tris: 36000, barrelTris: 7000 },
  d130s: { as: 'main', fine: true, guns: 1, tris: 19000, barrelTris: 2000 },
  d100s: { as: 'dp', fine: true, guns: 1, tris: 18000, barrelTris: 1500 },
  d85s: { as: 'dp', fine: true, guns: 1, tris: 17000, barrelTris: 1400 },
  aa37n: { as: 'twin', fine: true, guns: 2, tris: 17000, barrelTris: 1800 },
  aa37o: { as: 'aa2', fine: true, guns: 1, tris: 12000, barrelTris: 3000 },
  aa45s: { as: 'aa2', fine: true, guns: 1, tris: 8000, barrelTris: 1200 },
  tt533s: { as: 'tubes', fine: true, tubes: 3, tris: 40000, mouths: [-0.72, 0, 0.72].map((x) => [x, 1.08, 4.20]) },
  t406u: { as: 'main', fine: true, guns: 3, tris: 42000, barrelTris: 8000 },
  d152u: { as: 'sec', fine: true, guns: 2, tris: 34000, barrelTris: 5000 },
  d100m: { as: 'dp', fine: true, guns: 2, tris: 28000, barrelTris: 3600 },
  q37m: { as: 'aa2', fine: true, guns: 4, tris: 22000, barrelTris: 4400 },
  t305k: { as: 'main', fine: true, guns: 3, tris: 40000, barrelTris: 8000 },
  d130b: { as: 'dp', fine: true, guns: 2, tris: 28000, barrelTris: 4600 },
  q45z: { as: 'aa', fine: true, guns: 4, tris: 32000, barrelTris: 2200 },
  d100c: { as: 'dp', fine: true, guns: 2, tris: 17200, barrelTris: 1428 },
  d130k: { as: 'main', fine: true, guns: 2, tris: 25600, barrelTris: 5136 },
  d100a: { as: 'main', fine: true, guns: 1, tris: 16000, barrelTris: 2000 },
  q30k: { as: 'ak630', fine: true, guns: 1, tris: 10800, barrelTris: 1752 },
  q30c: { as: 'kashtan', fine: true, guns: 2, tris: 27000, barrelTris: 3056 },
  mg12d: { as: 'aa2', fine: true, guns: 1, tris: 11100, barrelTris: 6300 },
  t406w: { as: 'main', fine: true, guns: 3, tris: 29000, barrelTris: 6474 },
  d130w: { as: 'sec', fine: true, guns: 4, tris: 23000, barrelTris: 5272 },
  q25w: { as: 'aa', fine: true, guns: 4, tris: 26400, barrelTris: 11100 },
  dp105p: { as: 'dp', guns: 2, tris: 6500, barrelTris: 2500 }, aa37p: { as: 'aa37', guns: 2, tris: 4500, barrelTris: 2500 }, aa37mp: { as: 'aa37m', guns: 2, tris: 7000, barrelTris: 2600 }, aa20p: { as: 'aa1', guns: 1, tris: 2600, barrelTris: 1800 }, aa20qp: { as: 'aa20q', guns: 4, tris: 5600, barrelTris: 4400 },
  t28p: { as: 'main', fine: true, guns: 3, tris: 28500, barrelTris: 4626 },
  s15g: { as: 'sec', fine: true, guns: 1, tris: 8300, barrelTris: 1100 },
  t15z: { as: 'main', fine: true, guns: 2, tris: 11500, barrelTris: 2200 },
  t42t: { as: 'main', fine: true, guns: 3, tris: 38000, barrelTris: 7300 },
  t50g: { as: 'main', fine: true, guns: 2, tris: 33800, barrelTris: 4900 },
  t30t: { as: 'main', fine: true, guns: 3, tris: 39000, barrelTris: 4900 },
  t30q: { as: 'main', fine: true, guns: 4, tris: 44000, barrelTris: 6600 },
  d128t: { as: 'dp', fine: true, guns: 2, tris: 19000, barrelTris: 2950 },
  a37x: { as: 'aa', fine: true, guns: 1, tris: 14600, barrelTris: 1500 },
  a37y: { as: 'aa', fine: true, guns: 2, tris: 18600, barrelTris: 2950 },
  g88u: { as: 'sec', fine: true, guns: 1, tris: 8300, barrelTris: 960 },
  a20x: { as: 'aa', fine: true, guns: 1, tris: 9000, barrelTris: 750 },
  a20y: { as: 'aa', fine: true, guns: 1, tris: 9000, barrelTris: 750 },
  a20z: { as: 'aa', fine: true, guns: 2, tris: 9000, barrelTris: 900 },
  a40g: { as: 'aa', fine: true, guns: 1, tris: 11700, barrelTris: 760 },
  a55g: { as: 'aa', fine: true, guns: 2, tris: 15200, barrelTris: 5100 },
  a30g: { as: 'aa', fine: true, guns: 4, tris: 18900, barrelTris: 7100 },
  t305z: { as: 'main', fine: true, guns: 3, tris: 30000, barrelTris: 5000 },
  t135b: { as: 'main', fine: true, guns: 2, tris: 39000, barrelTris: 5600 },
  t12ag: { as: 'main', fine: true, guns: 2, tris: 39000, barrelTris: 5600 },
  t6x2: { as: 'main', fine: true, guns: 2, tris: 23000, barrelTris: 3300 },
  t6n2: { as: 'sec', fine: true, guns: 2, tris: 20000, barrelTris: 3100 },
  t45bd: { as: 'sec', fine: true, guns: 2, tris: 15000, barrelTris: 3300 },
  t4tri: { as: 'sec', fine: true, guns: 3, tris: 30000, barrelTris: 4200 },
  g47h: { as: 'main', fine: true, guns: 1, tris: 18000, barrelTris: 1200 },
  h47a: { as: 'dp', fine: true, guns: 1, tris: 18000, barrelTris: 1400 },
  h3ca: { as: 'dp', fine: true, guns: 1, tris: 12000, barrelTris: 1000 },
  h4s5: { as: 'dp', fine: true, guns: 1, tris: 14000, barrelTris: 1300 },
  vick4: { as: 'aa2', fine: true, guns: 4, tris: 20500, barrelTris: 3300 },
  t16l3: { as: 'main', fine: true, guns: 3, tris: 16000, barrelTris: 1950 },
  t18n3: { as: 'main', fine: true, guns: 3, tris: 18500, barrelTris: 1850 },
  t8q4: { as: 'main', fine: true, guns: 4, tris: 19000, barrelTris: 1950 },
  t6v2: { as: 'sec', fine: true, guns: 2, tris: 23500, barrelTris: 2400 },
  pom4x: { as: 'aa', fine: true, guns: 4, tris: 32000, barrelTris: 950 },
  oer2v: { as: 'aa2', fine: true, guns: 2, tris: 13500, barrelTris: 50 },
  bof1m: { as: 'aa', fine: true, guns: 1, tris: 13500, barrelTris: 2850 },
  bof6m: { as: 'aa', fine: true, guns: 6, tris: 40000, barrelTris: 2850 },
  staag2: { as: 'aa', fine: true, guns: 2, tris: 20000, barrelTris: 2850 },
  c6m12: { as: 'sec', fine: true, guns: 1, tris: 15000, barrelTris: 1950 },
  c6m7: { as: 'sec', fine: true, guns: 1, tris: 15300, barrelTris: 2200 },
  c6ag: { as: 'sec', fine: true, guns: 1, tris: 15200, barrelTris: 2050 },
  q3un: { as: 'main', fine: true, guns: 1, tris: 9000, barrelTris: 1450 },
  q3ag: { as: 'dp', fine: true, guns: 1, tris: 9500, barrelTris: 1450 },
  t3lv: { as: 'dp', fine: true, guns: 1, tris: 14000, barrelTris: 1600 },
  t51j: { as: 'main', fine: true, guns: 2, tris: 55500, barrelTris: 2400 },
  t31j: { as: 'main', fine: true, guns: 3, tris: 66500, barrelTris: 2400 },
  t203j: { as: 'main', fine: true, guns: 3, tris: 59500, barrelTris: 1400 },
  t150j: { as: 'main', fine: true, guns: 3, tris: 59500, barrelTris: 1400 },
  t152j: { as: 'main', fine: true, guns: 2, tris: 45200, barrelTris: 1400 },
  c14j: { as: 'sec', fine: true, guns: 1, tris: 15000, barrelTris: 2100 },
  s14j: { as: 'main', fine: true, guns: 1, tris: 15600, barrelTris: 2100 },
  c15j: { as: 'sec', fine: true, guns: 1, tris: 14900, barrelTris: 1900 },
  c20j: { as: 'sec', fine: true, guns: 1, tris: 14900, barrelTris: 1900 },
  d100j: { as: 'dp', fine: true, guns: 2, tris: 28500, barrelTris: 1400 },
  d127j: { as: 'dp', fine: true, guns: 2, tris: 20700, barrelTris: 1700 },
  d76j: { as: 'dp', fine: true, guns: 2, tris: 20700, barrelTris: 1700 },
  h12j: { as: 'dp', fine: true, guns: 1, tris: 13000, barrelTris: 2000 },
  h12t: { as: 'dp', fine: true, guns: 2, tris: 17800, barrelTris: 2000 },
  s127j: { as: 'main', fine: true, guns: 1, tris: 14400, barrelTris: 1700 },
  t14j: { as: 'main', fine: true, guns: 2, tris: 38200, barrelTris: 1400 },
  h8j: { as: 'dp', fine: true, guns: 1, tris: 10200, barrelTris: 1450 },
  aa25o: { as: 'aa', fine: true, guns: 3, tris: 27500, barrelTris: 3050 },
  aa25p: { as: 'aa', fine: true, guns: 2, tris: 22300, barrelTris: 3050 },
  aa25q: { as: 'aa', fine: true, guns: 1, tris: 7000, barrelTris: 3050 },
  mg13j: { as: 'aa2', fine: true, guns: 2, tris: 13800, barrelTris: 3400 },
  aa40v: { as: 'aa', fine: true, guns: 2, tris: 24500, barrelTris: 1200 },
  aa40w: { as: 'aa', fine: true, guns: 2, tris: 18800, barrelTris: 900 },
  t8wi: { as: 'main', fine: true, guns: 3, tris: 47300, barrelTris: 6100 },
  t16l2: { as: 'main', fine: true, guns: 2, tris: 39400, barrelTris: 5500 },
  t16q: { as: 'main', fine: true, guns: 4, tris: 58300, barrelTris: 10900 },
  t18d: { as: 'main', fine: true, guns: 2, tris: 39400, barrelTris: 5500 },
  t24q: { as: 'main', fine: true, guns: 4, tris: 59500, barrelTris: 10900 },
  s54n: { as: 'sec', fine: true, guns: 2, tris: 27000, barrelTris: 1600 },
  g45: { as: 'main', fine: true, guns: 1, tris: 12800, barrelTris: 1700 },
  g71: { as: 'main', fine: true, guns: 1, tris: 17500, barrelTris: 1800 },
  g75: { as: 'sec', fine: true, guns: 1, tris: 15600, barrelTris: 2600 },
  h3s: { as: 'dp', fine: true, guns: 1, tris: 18000, barrelTris: 1500 },
  s4: { as: 'sec', fine: true, guns: 1, tris: 14200, barrelTris: 2200 },
  s525w: { as: 'sec', fine: true, guns: 1, tris: 19500, barrelTris: 1450 },
  a25m: { as: 'aa', fine: true, guns: 1, tris: 12200, barrelTris: 900 },
  a20d: { as: 'aa', fine: true, guns: 2, tris: 12600, barrelTris: 1500 },
  a50p: { as: 'aa', fine: true, guns: 2, tris: 15300, barrelTris: 2200 },
  a30l: { as: 'aa', fine: true, guns: 1, tris: 6200, barrelTris: 900 },
  f13d: { as: 'aa', fine: true, guns: 2, tris: 25500, barrelTris: 3600 },
  f13s: { as: 'aa', fine: true, guns: 1, tris: 17000, barrelTris: 3600 },
  f13q: { as: 'aa', fine: true, guns: 4, tris: 44000, barrelTris: 3600 },
  f203s: { as: 'main', fine: true, guns: 2, tris: 24900, barrelTris: 3000 },
  f340t: { as: 'main', fine: true, guns: 3, tris: 41500, barrelTris: 2900 },
  f130q: { as: 'sec', fine: true, guns: 4, tris: 28900, barrelTris: 1650 },
  f130t: { as: 'sec', fine: true, guns: 2, tris: 18100, barrelTris: 1650 },
  f57t: { as: 'aa', fine: true, guns: 2, tris: 20600, barrelTris: 2100 },
  f138t: { as: 'sec', fine: true, guns: 3, tris: 49400, barrelTris: 1450 },
  f24q: { as: 'main', fine: true, guns: 4, tris: 75000, barrelTris: 1450 },
  f155c: { as: 'sec', fine: true, guns: 1, tris: 15500, barrelTris: 2050 },
  f75s: { as: 'aa', fine: true, guns: 1, tris: 22100, barrelTris: 1300 },
  f37s: { as: 'aa', fine: true, guns: 1, tris: 11500, barrelTris: 1150 },
  i457t: { as: 'main', fine: true, guns: 2, tris: 21700, barrelTris: 2100 },
  i254t: { as: 'main', fine: true, guns: 3, tris: 25700, barrelTris: 1850 },
  i135t: { as: 'sec', fine: true, guns: 3, tris: 24900, barrelTris: 1500 },
  i135d: { as: 'sec', fine: true, guns: 2, tris: 19000, barrelTris: 1500 },
  i135s: { as: 'sec', fine: true, guns: 1, tris: 13600, barrelTris: 1500 },
  i90t: { as: 'dp', fine: true, guns: 2, tris: 17600, barrelTris: 800 },
  i65s: { as: 'dp', fine: true, guns: 1, tris: 12900, barrelTris: 850 },
  i75s: { as: 'dp', fine: true, guns: 1, tris: 15600, barrelTris: 850 },
  i37s: { as: 'aa', fine: true, guns: 1, tris: 13500, barrelTris: 1100 },
  i20s: { as: 'aa2', fine: true, guns: 6, tris: 22600, barrelTris: 1400 },
  i13t: { as: 'aa2', fine: true, guns: 2, tris: 12000, barrelTris: 720 },
  n150t: { as: 'main', fine: true, guns: 2, tris: 23500, barrelTris: 1700 },
  n150s: { as: 'main', fine: true, guns: 1, tris: 18500, barrelTris: 1700 },
  n40t: { as: 'aa', fine: true, guns: 2, tris: 22000, barrelTris: 2900 },
  n13t: { as: 'aa2', fine: true, guns: 2, tris: 9500, barrelTris: 2200 },
  a152t: { as: 'main', fine: true, guns: 2, tris: 40000, barrelTris: 1250 },
  d127k: { as: 'dp', fine: true, guns: 2, tris: 33500, barrelTris: 2000 },
  d127l: { as: 'dp', fine: true, guns: 2, tris: 32500, barrelTris: 2000 },
  vls8: { as: 'vls', fine: true, whole: true, tris: 12000, error: 0.001, mouths: cells41(1, 1, 0.52) }, vls32: { as: 'vls', fine: true, whole: true, tris: 40000, error: 0.001, mouths: cells41(2, 2, 0.72) },
  t36: { as: 'main', guns: 2, tris: 17000, barrelTris: 3200 },
  t36a: { as: 'main', guns: 2, tris: 19000, barrelTris: 3200 },
  c15: { as: 'sec', guns: 1, tris: 4000, barrelTris: 1100 },
  t31: { as: 'main', guns: 3, tris: 20000, barrelTris: 4400 },
  t46: { as: 'main', guns: 3, tris: 24000, barrelTris: 4800 },
  t155: { as: 'sec', guns: 3, tris: 11000, barrelTris: 3000 },
  t152: { as: 'main', guns: 2, tris: 11000, barrelTris: 3000 },
  h76: { as: 'ha', guns: 2, tris: 7000, barrelTris: 1400 },
  t155m: { as: 'main', guns: 3, tris: 12000, barrelTris: 3000 },
  t155p: { as: 'main', guns: 3, tris: 10500, barrelTris: 3000 },
  h127s: { as: 'ha', guns: 2, tris: 6500, barrelTris: 1800 },
  aa25ts: { as: 'aa', guns: 3, tris: 5200, barrelTris: 2400 },
  t127c: { as: 'main', guns: 2, tris: 7000, barrelTris: 1600 },
  tt4j: { as: 'tubes', tubes: 4, tris: 18000 },
  g140s: { as: 'main', guns: 1, tris: 6000, barrelTris: 1600 },
  tt3o: { as: 'tubes', tubes: 3, tris: 15000 },
  g140y: { as: 'main1', guns: 1, tris: 6000, barrelTris: 1600 }, t140y: { as: 'main', guns: 2, tris: 9000, barrelTris: 2400 },
  tt2j: { as: 'tubes', tubes: 2, tris: 13000 },
  tt3j: { as: 'tubes', tubes: 3, tris: 15000 },
  t127a: { as: 'main', guns: 2, tris: 7500, barrelTris: 1600 },
  tt5j: { as: 'tubes', tubes: 5, tris: 20000 },
  s76j: { as: 'ha', guns: 1, tris: 5000, barrelTris: 1800 },
  t100h: { as: 'ha', guns: 2, tris: 8000, barrelTris: 1600 },
  t100: { as: 'main', guns: 2, tris: 8000, barrelTris: 1600 },
  s127: { as: 'main1', guns: 1, tris: 8000, barrelTris: 1600 },
  // The Kriegsmarine's destroyers' guns (zerstoerer.py).
  q3u: { as: 'main', guns: 1, tris: 7000, barrelTris: 2200 }, s88u: { as: 'main', guns: 1, tris: 7000, barrelTris: 2200 }, m37u: { as: 'aa37', guns: 1, tris: 7000, barrelTris: 2200 },
  g127k: { as: 'main', guns: 1, tris: 9000, barrelTris: 1800 }, t128z: { as: 'main', guns: 2, tris: 15000, barrelTris: 3000 },
  h127m: { as: 'main', guns: 2, tris: 7000, barrelTris: 2400 },
  // The finer mounts of the second pass (ijn_fine.py); a ship asks for more faces for her other kinds with `budgets`.
  h127s1: { as: 'main1', guns: 2, tris: 13000, barrelTris: 3600 },
  h127sf: { as: 'main', guns: 2, tris: 13000, barrelTris: 3600 },
  aa25tf: { as: 'aa', guns: 3, tris: 7600, barrelTris: 3600 },
  t203e: { as: 'main', guns: 2, tris: 12000, barrelTris: 2600 },
  t203em: { as: 'main', guns: 2, tris: 15000, barrelTris: 2600 }, t203en: { as: 'main', guns: 2, tris: 15000, barrelTris: 2600 },
  t100s: { as: 'ha', guns: 2, tris: 8000, barrelTris: 1600 },
  m40t5: { as: 'm40', guns: 2, tris: 4200, barrelTris: 1800 },
  t203er: { as: 'main', guns: 2, tris: 13500, barrelTris: 2600 },
  s120: { as: 'sec', guns: 1, tris: 6500, barrelTris: 1500 },
  aa13d: { as: 'aa13d', guns: 2, tris: 3000, barrelTris: 2000 },
  c20: { as: 'main', guns: 1, tris: 7000, barrelTris: 1500 }, c20h: { as: 'main', guns: 1, tris: 7000, barrelTris: 1500 },
  h120t: { as: 'dp', guns: 2, tris: 7000, barrelTris: 2200 },
  // The Richelieu's (richelieu_guns.py), and her countrywomen's.
  sm406: { as: 'main', fine: true, guns: 3, tris: 26000, barrelTris: 14000 }, sm406r: { as: 'main', fine: true, guns: 3, tris: 32000, barrelTris: 14000 }, bl130: { as: 'sec', fine: true, guns: 4, tris: 12000, barrelTris: 6000 }, bl130d: { as: 'sec', fine: true, guns: 4, tris: 13000, barrelTris: 6000 },
  sm305: { as: 'main', fine: true, guns: 3, tris: 16000, barrelTris: 12000 }, sm305r: { as: 'main', fine: true, guns: 3, tris: 17000, barrelTris: 12000 }, bl109: { as: 'sec', fine: true, guns: 2, tris: 11000, barrelTris: 4000 },
  sm45: { as: 'forty', fine: true, guns: 4, tris: 7000, barrelTris: 8000 }, bl25: { as: 'light', fine: true, guns: 4, tris: 3500, barrelTris: 5000 },
  q240: { as: 'main', fine: true, guns: 4, tris: 30000, barrelTris: 9000 }, t130c: { as: 'sec', fine: true, guns: 2, tris: 12000, barrelTris: 2800 }, t100c: { as: 'dp', fine: true, guns: 2, tris: 7000, barrelTris: 1900 },
  t340: { as: 'main', fine: true, guns: 3, tris: 30000, barrelTris: 6500 }, t138: { as: 'sec', fine: true, guns: 3, tris: 12000, barrelTris: 3600 },
  t100l: { as: 'dp', fine: true, guns: 2, tris: 7000, barrelTris: 1900 }, t57: { as: 'aa37', fine: true, guns: 2, tris: 7000, barrelTris: 1900 }, s20l: { as: 'oer', fine: true, guns: 1, tris: 3000, barrelTris: 1900 },
  q330: { as: 'main', fine: true, guns: 4, tris: 30000, barrelTris: 9000 }, q130: { as: 'sec', fine: true, guns: 4, tris: 20000, barrelTris: 5600 }, t130d: { as: 'sec', fine: true, guns: 2, tris: 14000, barrelTris: 2800 },
  q380: { as: 'main', fine: true, guns: 4, tris: 30000, barrelTris: 9000 }, q380b: { as: 'main', fine: true, guns: 4, tris: 34000, barrelTris: 9000 },
  t152f: { as: 'sec', fine: true, guns: 3, tris: 16000, barrelTris: 4200 }, t152ft: { as: 'sec', fine: true, guns: 3, tris: 18000, barrelTris: 4200 }, s100b: { as: 'dp', fine: true, guns: 2, tris: 12000, barrelTris: 3600 },
  // The Italian navy's (regia.py).
  t381f: { as: 'main', guns: 3, tris: 22000, barrelTris: 5200 },
  t381t: { as: 'main', guns: 3, tris: 24000, barrelTris: 5200 },
  t152i: { as: 'sec', guns: 3, tris: 9000, barrelTris: 2800 },
  t203i: { as: 'main', guns: 2, tris: 8200, barrelTris: 2100 }, t203r: { as: 'main', guns: 2, tris: 5000, barrelTris: 2400 }, s100i: { as: 'sec', guns: 2, tris: 5400, barrelTris: 2300 }, aa13i: { as: 'aa13', guns: 2, tris: 800, barrelTris: 1100 },
  t320t: { as: 'main', guns: 3, tris: 11800, barrelTris: 3500 }, t320w: { as: 'main', guns: 2, tris: 15000, barrelTris: 2400 }, t320x: { as: 'main', guns: 2, tris: 13500, barrelTris: 2400 }, t135i: { as: 'sec', guns: 3, tris: 7600, barrelTris: 2400 },
  t152m: { as: 'main', guns: 3, tris: 9000, barrelTris: 2800 }, s75r: { as: 'sec', guns: 1, tris: 3400, barrelTris: 700 }, s75p: { as: 'dp2', guns: 1, tris: 3000, barrelTris: 800 }, tt4i: { as: 'tubes', tubes: 4, tris: 20000 },
  s135i: { as: 'main', guns: 1, tris: 3000, barrelTris: 700 }, s65i: { as: 'dp', guns: 1, tris: 2900, barrelTris: 850 }, aa20x: { as: 'aa6', guns: 6, tris: 2400, barrelTris: 1900 },
  h90: { as: 'dp', guns: 1, tris: 5600, barrelTris: 900 },
  aa37i: { as: 'aa2', guns: 2, tris: 5000, barrelTris: 2000 },
  aa37is: { as: 'aa1', guns: 1, tris: 2800, barrelTris: 1300 },
  aa20i: { as: 'aa20', guns: 2, tris: 2700, barrelTris: 1100 },
  t457: { as: 'main', guns: 2, tris: 16700, barrelTris: 4800 },
  t135d: { as: 'sec', guns: 2, tris: 5400, barrelTris: 1800 },
  h90d: { as: 'dp', guns: 2, tris: 5600, barrelTris: 1400 },
  t152c2: { as: 'main', guns: 2, tris: 8000, barrelTris: 1800 },
  aa1t: { as: 'oer2', guns: 2, tris: 2400, barrelTris: 2000 },
  t152s: { as: 'main', guns: 3, tris: 9000, barrelTris: 2300 },
  t180k: { as: 'main', guns: 3, tris: 12000, barrelTris: 3000 }, s100b: { as: 'sec', guns: 1, tris: 8000, barrelTris: 2400 },
  s100s: { as: 'sec', guns: 2, tris: 7000, barrelTris: 1700 },
  aa37v: { as: 'aa2', guns: 2, tris: 2600, barrelTris: 900 },
  // The Napoli's (napoli_guns.py).
  t254n: { as: 'main', guns: 3, tris: 15000, barrelTris: 5200 }, t152n: { as: 'sec', guns: 3, tris: 9000, barrelTris: 2800 }, aa37h: { as: 'aa2', guns: 2, tris: 3600, barrelTris: 1000 },
  // The Sovetsky Soyuz's (soyuz_guns.py).
  t406s: { as: 'main', guns: 3, tris: 21000, barrelTris: 7200 }, s152z: { as: 'sec', guns: 2, tris: 8000, barrelTris: 2000 }, d100z: { as: 'dp', guns: 2, tris: 7600, barrelTris: 2000 }, q37r: { as: 'aa2', guns: 4, tris: 4200, barrelTris: 2300 },
  t305s: { as: 'main', guns: 3, tris: 16700, barrelTris: 4800 },
  s152k: { as: 'sec', guns: 2, tris: 7000, barrelTris: 1800 },
  d100k: { as: 'dp', guns: 2, tris: 5600, barrelTris: 1800 },
  q37k: { as: 'aa2', guns: 4, tris: 3400, barrelTris: 1800 },
  // The Surcouf's: her 203 mm in their shut turret, her 13.2 mm Hotchkiss on their stands.
  t203cs: { as: 'main', fine: true, guns: 2, tris: 14000, barrelTris: 5000, mouths: [[-1.05, 0, 7.55], [1.05, 0, 7.55]] },
  mg13c: { as: 'aa13', fine: true, guns: 1, tris: 2000, barrelTris: 3200 },
  mg12s: { as: 'mg', guns: 1, tris: 600, barrelTris: 600 },
  t381r: { as: 'main', guns: 2, tris: 15000, barrelTris: 3600 },
  t381s: { as: 'main', guns: 2, tris: 17000, barrelTris: 3600 },
  c152r: { as: 'sec', guns: 1, tris: 4200, barrelTris: 1100 },
  h102r: { as: 'dp', guns: 2, tris: 5200, barrelTris: 1800 },
  pp8r: { as: 'pom', guns: 8, tris: 7600, barrelTris: 4200 },
  // Her last battlecruiser's (rnguns.py), hers over again as she was rebuilt.
  t343r: { as: 'main', guns: 2, tris: 16000, barrelTris: 4000 }, t343p: { as: 'main', guns: 2, tris: 18000, barrelTris: 4000 },
  c152n: { as: 'sec', guns: 1, tris: 3400, barrelTris: 1100 }, h102n: { as: 'dp', guns: 2, tris: 10500, barrelTris: 4200 }, pp8n: { as: 'pom', guns: 8, stagger: 0.3, tris: 7600, barrelTris: 5600 },
  aa1n: { as: 'oer', guns: 1, tris: 1500, barrelTris: 1800 }, aa2n: { as: 'oer2', guns: 2, tris: 2600, barrelTris: 2600 },
  mg12r: { as: 'mg', guns: 4, tris: 1900, barrelTris: 1100 },
  // The Russian navy's, on her carrier (kuzguns.py): each trained whole.
  ak130s: { as: 'main', fine: true, guns: 2, tris: 9000, barrelTris: 4000 }, ak630s: { as: 'ak630', guns: 1, tris: 2600, barrelTris: 700 }, rbu1000: { as: 'rbu', guns: 1, tris: 2600, barrelTris: 3600 },
  ak130l: { as: 'main', fine: true, guns: 2, tris: 9000, barrelTris: 4000 }, ak130r: { as: 'main', fine: true, guns: 2, tris: 9000, barrelTris: 4000 }, twin57: { as: 'dp', fine: true, guns: 2, tris: 7000, barrelTris: 3000 }, ak630g: { as: 'ak630', guns: 1, tris: 2600, barrelTris: 700 }, rbu6s: { as: 'rbu', guns: 1, tris: 1600, barrelTris: 4600 },
  ak130: { as: 'main', fine: true, guns: 2, tris: 9000, barrelTris: 4000 }, rbu6k: { as: 'rbu', guns: 1, tris: 2600, barrelTris: 3600 },
  ak100: { as: 'main', fine: true, guns: 1, tris: 7000, barrelTris: 2500 }, ak630k: { as: 'ak630', guns: 1, tris: 2600, barrelTris: 700 }, kashtk: { as: 'kashtan', guns: 2, tris: 2800, barrelTris: 2100 }, rbu12k: { as: 'rbu', guns: 10, tris: 1600, barrelTris: 4600 },
  // The German navy's (kriegsmarine.py).
  t305: { as: 'main', guns: 4, tris: 30000, barrelTris: 9000 }, aa37m: { as: 'aa37', guns: 2, tris: 7000, barrelTris: 2600 }, aa37t: { as: 'aa37', guns: 2, tris: 8000, barrelTris: 2600 },
  t38c34f: { as: 'main', guns: 2, tris: 24000, barrelTris: 5200 },
  t305t: { as: 'main', guns: 3, tris: 17000, barrelTris: 6500 }, t305tf: { as: 'main', guns: 3, tris: 24000, barrelTris: 6500 },
  t28c34f: { as: 'main', guns: 3, tris: 24000, barrelTris: 6500 }, aa30q: { as: 'aa30', guns: 4, tris: 5600, barrelTris: 4400 }, tt5g: { as: 'tubes', tubes: 5, tris: 20000, mouths: [-1.32, -0.66, 0, 0.66, 1.32].map((x) => [x, 1.355, 5.4]) },
  t20h: { as: 'main', guns: 2, tris: 16000, barrelTris: 6000 }, t20ha: { as: 'main', guns: 2, tris: 14000, barrelTris: 6000 },
  t20c34: { as: 'main', guns: 2, tris: 14000, barrelTris: 4000 }, t20c34a: { as: 'main', guns: 2, tris: 14000, barrelTris: 4000 },
  t38c34: { as: 'main', guns: 2, tris: 16000, barrelTris: 5000 }, t38c34a: { as: 'main', guns: 2, tris: 16000, barrelTris: 5000 }, t38c34q: { as: 'main', guns: 2, tris: 16000, barrelTris: 5000 },
  s15c28: { as: 'sec', guns: 2, tris: 7000, barrelTris: 2500 }, dp105: { as: 'dp', guns: 2, tris: 6500, barrelTris: 2500 },
  t508: { as: 'main', guns: 2, tris: 16000, barrelTris: 5000 }, t508a: { as: 'main', guns: 2, tris: 16000, barrelTris: 5000 },
  t42c34: { as: 'main', guns: 3, tris: 18000, barrelTris: 6500 }, t42c34a: { as: 'main', guns: 3, tris: 18000, barrelTris: 6500 },
  dp128: { as: 'dp', guns: 2, tris: 6500, barrelTris: 2500 }, aa55: { as: 'aa55', guns: 2, tris: 5000, barrelTris: 2500 },
  // The Royal Navy's (royalnavy.py).
  bl15: { as: 'main', guns: 2, tris: 16000, barrelTris: 5000 }, bl15u: { as: 'main', guns: 2, tris: 18000, barrelTris: 5000 },
  qf4: { as: 'sec', guns: 2, tris: 6500, barrelTris: 2500 }, pom8: { as: 'pompom', guns: 8, tris: 7000, barrelTris: 6000 },
  up20: { as: 'up', guns: 1, tris: 4000, barrelTris: 7000 },
  bl14q: { as: 'main', guns: 4, tris: 20000, barrelTris: 8000 }, bl14: { as: 'main', guns: 2, tris: 15000, barrelTris: 5000 },
  qf525: { as: 'sec', guns: 2, tris: 7000, barrelTris: 2500 },
  tri4: { as: 'sec', guns: 3, tris: 6500, barrelTris: 2800 }, ha4: { as: 'dp', guns: 1, tris: 4500, barrelTris: 2200 }, vick05: { as: 'mg', guns: 4, tris: 3000, barrelTris: 2600 },
  qf45: { as: 'dp', guns: 2, tris: 7000, barrelTris: 2500 },
  bl15mt: { as: 'main', guns: 2, tris: 18000, barrelTris: 5000 }, bl15m: { as: 'main', guns: 2, tris: 16000, barrelTris: 5000 }, bl15mu: { as: 'main', guns: 2, tris: 18000, barrelTris: 5000 }, bl15mw: { as: 'main', guns: 2, tris: 18000, barrelTris: 5000 },
  bl8t: { as: 'main', guns: 2, tris: 15000, barrelTris: 5000 }, bl6l: { as: 'main', guns: 2, tris: 13000, barrelTris: 4500 },
  qf47t: { as: 'main', guns: 2, tris: 14000, barrelTris: 5000 }, pom4: { as: 'pom', guns: 4, tris: 6000, barrelTris: 6000 },
  qf47: { as: 'main', guns: 1, tris: 9000, barrelTris: 2500 }, qr4: { as: 'tubes', tubes: 4, tris: 20000 },
  bl12e: { as: 'main', guns: 2, tris: 14000, barrelTris: 4000 }, bl6d: { as: 'sec', guns: 1, tris: 4000, barrelTris: 1200 }, bl6p: { as: 'dp2', guns: 1, tris: 5000, barrelTris: 1600 }, qf3c: { as: 'aa3', guns: 1, tris: 2600, barrelTris: 700 },
  bl135: { as: 'main', guns: 2, tris: 16000, barrelTris: 5000 }, bl135r: { as: 'main', guns: 2, tris: 20000, barrelTris: 5000 }, bl6c: { as: 'sec', guns: 1, tris: 4500, barrelTris: 1600 }, ha3: { as: 'aa', guns: 1, tris: 4500, barrelTris: 1600 },
  bl6t: { as: 'main', guns: 3, stagger: 0.8, tris: 9000, barrelTris: 3500 }, bl6x: { as: 'main', guns: 3, stagger: 0.8, tris: 10000, barrelTris: 3500 },
  tt3b: { as: 'tubes', tubes: 3, tris: 13000 },
  bl16l: { as: 'main', guns: 3, tris: 18000, barrelTris: 6500 }, bl16x: { as: 'main', guns: 3, tris: 20000, barrelTris: 6500 },
  bl18: { as: 'main', guns: 3, tris: 18000, barrelTris: 6500 }, bl18x: { as: 'main', guns: 3, tris: 18000, barrelTris: 6500 },
  bl8q: { as: 'main', guns: 4, tris: 17000, barrelTris: 5200 }, qf6dp: { as: 'sec', guns: 2, tris: 7000, barrelTris: 2500 },
  qf3e: { as: 'dp', guns: 1, tris: 4500, barrelTris: 1300 }, tt4b: { as: 'tubes', tubes: 4, tris: 17000 },
  bl15v: { as: 'main', guns: 2, tris: 18000, barrelTris: 5000 }, bof6: { as: 'aa2', guns: 6, tris: 9000, barrelTris: 11000 },
  staag: { as: 'aa3', guns: 2, tris: 7000, barrelTris: 5000 }, bof1: { as: 'aa1', guns: 1, tris: 4500, barrelTris: 2500 },
  bl16: { as: 'main', guns: 3, tris: 18000, barrelTris: 6500 }, bl16t: { as: 'main', guns: 3, tris: 18000, barrelTris: 6500 },
  bl6: { as: 'sec', guns: 2, tris: 7000, barrelTris: 2500 }, bl6r: { as: 'sec', guns: 2, tris: 7000, barrelTris: 2500 }, ha47: { as: 'ha', guns: 1, tris: 6000, barrelTris: 3000 },
  // The Panzerschiffe's (panzer.py, scheer.py).
  tt4n: { as: 'tubes', tubes: 4, tris: 17000, mouths: [-0.99, -0.33, 0.33, 0.99].map((x) => [x * 0.84, 1.355 * 0.84, 5.4 * 0.84]) },
  t28v: { as: 'main', guns: 3, tris: 20000, barrelTris: 9000 }, t28q: { as: 'main', guns: 3, tris: 20000, barrelTris: 9000 }, s15p: { as: 'sec', guns: 1, tris: 7000, barrelTris: 2200 }, tt4p: { as: 'tubes', tubes: 4, tris: 18000, mouths: [-0.99, -0.33, 0.33, 0.99].map((x) => [x, 1.12, 6.5]) },
  t28c28: { as: 'main', guns: 3, tris: 17000, barrelTris: 6500 }, tt4h: { as: 'tubes', tubes: 4, tris: 17000, mouths: [-0.99, -0.33, 0.33, 0.99].map((x) => [x, 1.355, 5.4]) }, aa40: { as: 'bofors', guns: 1, tris: 4500, barrelTris: 2500 },
  t28c34: { as: 'main', guns: 3, tris: 17000, barrelTris: 6500 }, t28c34a: { as: 'main', guns: 3, tris: 17000, barrelTris: 6500 }, s15m: { as: 'sec', guns: 1, tris: 7000, barrelTris: 1800 },
  m37s: { as: 'main', guns: 1, tris: 7000, barrelTris: 2200 }, aa20z: { as: 'aa2', guns: 2, tris: 4500, barrelTris: 3000 },
  tt3g: { as: 'tubes', tubes: 3, tris: 15000 },
  s15c28r: { as: 'sec', guns: 2, tris: 7600, barrelTris: 2500 }, dp105b: { as: 'dp', guns: 2, tris: 6500, barrelTris: 2500 },
  c15gz: { as: 'main', guns: 2, tris: 9000, barrelTris: 2400 },
  aa37d: { as: 'aa37', guns: 2, tris: 4500, barrelTris: 2500 }, aa20: { as: 'aa1', guns: 1, tris: 2600, barrelTris: 1800 }, aa20q: { as: 'aa20q', guns: 4, tris: 5600, barrelTris: 4400 },
};
export const PAINTS = { ...SATSUMA_PAINTS, deck: 0x4b4d52, glass: 0x1d262d, canvas: 0x8a8678, gun: 0x2c2f33, black: 0x121417, brass: 0x9a7a3c, wood: 0x7d6a52, white: 0xb9bcbd, red: 0x7c2f28, yellow: 0xa8842f, blue: 0x2c3d5e, lino: 0x5f4b41, strip: 0x6f4a3e, lit: 0x8b9192, green: 0x2f6b45 };

export async function cutShip({ name, id, src, loa, draught, credit, deckFallback, asMade = false, carrier = null, mats = {}, budgets = {}, as = {}, ...more }) {
  const buf = readFileSync(fileURLToPath(new URL(`../../${src}`, import.meta.url)));
  const j = JSON.parse(buf.toString('utf8', 20, 20 + buf.readUInt32LE(12)));
  const mat = j.materials.map((m) => m.name), by = {};
  j.nodes.forEach((n, i) => {
    if (!n.extras || !n.extras.seat) return;
    const k = n.extras.kind, g = as[k] ? { ...GUNS[k], as: as[k] } : GUNS[k], up = j.nodes.findIndex((q) => q.name === `${n.name}_Guns`);
    (by[g.as] ||= { g, list: [] }).list.push({ kind: n.extras.kind, set: up < 0 ? [i] : [i, up], up, seat: n.extras.seat, trunnion: n.extras.trunnion });
  });
  const kinds = {};
  for (const [as, { g, list }] of Object.entries(by)) {
    const { as: _, ...gun } = { ...g, ...budgets[as] }, at = { pivots: list.map(({ seat: [x, y, z] }) => [x, z, y]), rests: list.map((m) => m.seat[3]) };
    // One drawing for all of them, or, where the kind takes in more than one sort (a twin turret and a triple), one of each sort.
    const first = list.map((m) => list.findIndex((q) => q.kind === m.kind));
    const one = first.every((i) => !i) ? { shared: true } : { guns: list.map((m) => GUNS[m.kind].guns), drawAs: Object.fromEntries(first.map((j, i) => [i, j]).filter(([i, j]) => i !== j)) };
    kinds[as] = {
      auto: { sets: list.map((m) => m.set), ordered: true, regions: [{}], size: [0, 40], minFaces: 20, gap: 3 },
      gun: { ...gun, ...at, ...(gun.tubes || gun.whole ? {} : { ...one, lifts: { nodes: list.map((m) => m.up), trunnion: list.map((m) => m.trunnion), pitch: 0 } }) },
    };
  }
  const PAINT = { dark: 'dark', deck: 'deck', wood: 'wood', canvas: 'canvas', glass: 'glass', gun: 'gun', black: 'black', brass: 'brass', white: 'white', red: 'red', yellow: 'yellow', blue: 'blue', lino: 'lino', lit: 'lit', strip: 'strip', green: 'green', ...mats };      // `mats`: a material of hers in a paint of its own
  await prepare({
    name, script: `build/prepare-${id}-hull.mjs`, src, out: `client/js/render/${id}Hull.data.js`, credit, brand: true,
    loa, draught, bow: '+z', reshape: (m) => { trueSize(m, j, loa, draught, asMade); faceOut(m); },
    paints: PAINTS, deckPaints: ['wood'], paintLines: [0, BOOT], deckFallback,
    // By the model's own materials, in the Satsuma's colours; steel decks. Her bottom and her boot top by height.
    paint: (f) => {
      const m = mat[f.mat];
      if ((m === 'hull' || (f.cy < BOOT && !f.kind)) && f.cy < BOOT) return f.cy < -5e-4 ? 'bottom' : 'boot';
      return PAINT[m] || 'grey';
    },
    // Made for the game, face by face: nothing of her is thinned or taken off.
    decimate: false, mountTris: 20000, amax: 2.0, wound: true, cutAll: true, weldHalves: true, stationSeal: true, edgeSeal: { y: [-14, 3.5] }, rigging: { y: 99 },
    // `carrier.deck`: the piece of her her flight deck's plates are, taken up for carrier.js to lay its planking.
    ...(carrier ? { carrier: { ...carrier, only: new Set([j.nodes.findIndex((n) => n.name === carrier.deck)]) } } : {}),
    kinds, ...more,
  });
}

/** The model stays the size and at the depth it was made: the pipeline would size her by her tracks over her stern.
 *  `loa` is over her hull alone, `draught` to the lowest of all that is hers. `asMade`: she was drawn
 *  in the game's own frame, her middle where she wants it (a carrier, whose flight deck overhangs her hull). */
function trueSize(model, j, loa, draught, asMade) {
  const { P } = model, hull = j.nodes.findIndex((n) => n.name === 'Hull');
  let z0 = Infinity, z1 = -Infinity, low = Infinity, x0 = Infinity, x1 = -Infinity;
  for (let t = 0; t < model.T.length; t++) {
    const v = model.T[t] * 3; low = Math.min(low, P[v + 1]);
    if (model.L[Math.floor(t / 3)] !== hull) continue;
    z0 = Math.min(z0, P[v + 2]); z1 = Math.max(z1, P[v + 2]); x0 = Math.min(x0, P[v]); x1 = Math.max(x1, P[v]);
  }
  // As she was drawn: her hull's own place in the .glb, where the pipeline had moved all of her to her middle.
  const own = asMade && j.meshes[j.nodes[hull].mesh].primitives.map((p) => j.accessors[p.attributes.POSITION]);
  const at = (k) => own && [Math.min(...own.map((q) => q.min[k])), Math.max(...own.map((q) => q.max[k]))];
  const [a, b] = at(2) || [-loa / 2, loa / 2], [l, r] = at(0) || [0, 0];
  const s = (b - a) / (z1 - z0), mid = (z0 + z1) / 2 - (a + b) / 2 / s, ctr = (x0 + x1) / 2 - (l + r) / 2 / s;
  for (let i = 0; i < P.length; i += 3) { P[i] = (P[i] - ctr) * s; P[i + 1] = (P[i + 1] - low) * s - draught; P[i + 2] = (P[i + 2] - mid) * s; }
  console.log(`true size: x${s.toFixed(5)} (${z0.toFixed(2)} to ${z1.toFixed(2)})`);
}

/** Plating that shows its back to whoever looks at her side is turned to face him. A wall drawn from the wrong end looks
 *  right in Blender and lit from either side, but the sun's shadow is offset along the way it faces: into her, so that it
 *  shades itself and is drawn black. Judged a smooth patch at a time, by what is seen of it from either side. */
function faceOut({ P, T }) {
  const C = 0.12, n = T.length / 3, up = new Int32Array(P.length / 3).map((_, i) => i);
  const root = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  for (let t = 0; t < n; t++) for (const k of [1, 2]) up[root(T[t * 3 + k])] = root(T[t * 3]);
  let z0 = Infinity, z1 = -Infinity, y1 = -Infinity; const y0 = -1;
  for (let i = 0; i < P.length; i += 3) { z0 = Math.min(z0, P[i + 2]); z1 = Math.max(z1, P[i + 2]); y1 = Math.max(y1, P[i + 1]); }
  const W = Math.ceil((z1 - z0) / C) + 1, H = Math.ceil((y1 - y0) / C) + 1, right = new Map(), wrong = new Map();
  for (const s of [1, -1]) {
    const deep = new Float32Array(W * H).fill(-1e9), who = new Int32Array(W * H).fill(-1);
    for (let t = 0; t < n; t++) {
      const [a, b, c] = [T[t * 3] * 3, T[t * 3 + 1] * 3, T[t * 3 + 2] * 3];
      const za = (P[a + 2] - z0) / C, zb = (P[b + 2] - z0) / C, zc = (P[c + 2] - z0) / C, ya = (P[a + 1] - y0) / C, yb = (P[b + 1] - y0) / C, yc = (P[c + 1] - y0) / C;
      const area = (zb - za) * (yc - ya) - (zc - za) * (yb - ya);
      if (Math.abs(area) < 1e-6) continue;
      for (let i = Math.max(0, Math.ceil(Math.min(za, zb, zc))); i <= Math.min(W - 1, Math.max(za, zb, zc)); i++) for (let j = Math.max(0, Math.ceil(Math.min(ya, yb, yc))); j <= Math.min(H - 1, Math.max(ya, yb, yc)); j++) {
        const u = ((i - za) * (yc - ya) - (zc - za) * (j - ya)) / area, w = ((zb - za) * (j - ya) - (i - za) * (yb - ya)) / area;
        if (u < 0 || w < 0 || u + w > 1) continue;
        const x = s * (P[a] * (1 - u - w) + P[b] * u + P[c] * w), k = j * W + i;
        if (x > deep[k]) { deep[k] = x; who[k] = t; }
      }
    }
    for (const t of who) {
      if (t < 0) continue;
      const [a, b, c] = [T[t * 3] * 3, T[t * 3 + 1] * 3, T[t * 3 + 2] * 3];
      // Only from the side it stands on: over her deck, a tub's far wall shows its inside.
      if (s * (P[a] + P[b] + P[c]) < 0.6) continue;
      const u = [0, 1, 2].map((k) => P[b + k] - P[a + k]), v = [0, 1, 2].map((k) => P[c + k] - P[a + k]);
      const x = u[1] * v[2] - u[2] * v[1], l = Math.hypot(x, u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]);
      if (Math.abs(x) < 0.2 * l) continue;
      const m = s * x > 0 ? right : wrong, r = root(T[t * 3]);
      m.set(r, (m.get(r) || 0) + 1);
    }
  }
  let turned = 0;
  for (let t = 0; t < n; t++) {
    const r = root(T[t * 3]), bad = wrong.get(r) || 0;
    if (bad < 2 || bad < 4 * (right.get(r) || 0)) continue;
    const b = T[t * 3 + 1]; T[t * 3 + 1] = T[t * 3 + 2]; T[t * 3 + 2] = b; turned++;
  }
  console.log(`faceOut: ${turned} of ${n} faces turned to look out`);
}
