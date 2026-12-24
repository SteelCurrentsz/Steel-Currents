// node build/tube-class.mjs [WRITE=1] : a ship's torpedo banks in shared/ships.js set by what her model draws (MOUNTS and GUNS in her hull data): seat, mouths
// (`lanes`, `muzzle`, `lie`, `height`), her battery's reach, and the bearing a bank lies stowed on (`rest`: its seat's own plus the piece's `yaw`).
// `rest` is only touched for a piece turned end for end (or REST=ship#id,...) (its arc stays as surveyed; it lies stowed outside it as other banks do). Finished hulls (donotredo) are left alone.
import fs from 'node:fs'; import { SHIP_CLASSES as C } from '../shared/ships.js';
const R = new URL('../', import.meta.url).pathname, AL = { scharnhorst: 'scharnhorst2', bismarck: 'bismarck2', tirpitz: 'bismarck2', baltimore: 'baltimore2', yukikaze: 'yukikaze2', spee: 'scheer', maya: 'takao', salem: 'desmoines' };
const f = `${R}shared/ships.js`; let src = fs.readFileSync(f, 'utf8'), n = 0; const r3 = (x) => +x.toFixed(3), wrap = (a) => Math.atan2(Math.sin(a), Math.cos(a));
for (const id in C) { const T = C[id].torpedoes; if (!T?.mounts || T.inHull || /^(yamato|satsuma2?)$/.test(id)) continue; const p = `${R}client/js/render/${AL[id] || id}Hull.data.js`; if (!fs.existsSync(p)) continue;
  const s = fs.readFileSync(p, 'utf8'), q = (k) => { const m = new RegExp(`export const ${k} = (.*?);\\n`, 's').exec(s); return m && JSON.parse(m[1]); }, G = q('GUNS'), M = q('MOUNTS'), k = M && Object.keys(M).find((x) => /tube/.test(x)); if (!k) continue;
  const a = src.indexOf(`\n  ${id}: {`), b = src.indexOf('\n  },', a); if (a < 0) { console.log(id, 'not found in the ship list'); continue; } let t = src.slice(a, b); const t0 = t, said = [];
  let far = 0; for (const m of T.mounts) { if (m.port) continue; let at = null; M[k].forEach((w, i) => { const d = Math.hypot(w.x - m.x, w.z - m.z); if (!at || d < at.d) at = { d, w, i }; }); if (at.d > 2.6) { said.push(`#${m.id}: no bank within 2.6 m`); continue; }
    const g = G[k].each?.[at.i] || G[k], mz = g.muzzles, L = { ...(T.launch || {}), ...(m.launch || {}) }, z = Math.max(...mz.map((v) => v[2])) + (g.trunnion?.[2] || 0), my = at.w.y + (g.trunnion?.[1] || 0) + mz.reduce((v, w) => v + w[1], 0) / mz.length; far = Math.max(far, z);
    const turned = Math.abs(g.yaw || 0) > 1.5, old = m.rest ?? m.angle, rest = (turned || process.env.REST?.split(',').includes(`${id}#${m.id}`)) && m.rest !== undefined ? wrap((at.w.rest || 0) + (g.yaw || 0)) : old, len = L.fish?.len || 7;
    const lanes = mz.map((v) => r3(v[0])), same = Math.abs(z - (L.muzzle || 0)) < 0.15 && Math.abs((L.height ?? m.my) - my) < 0.15 && L.lanes?.length === lanes.length && L.lanes.every((x) => lanes.some((y) => Math.abs(x - y) < 0.12)) && at.d < 0.05 && Math.abs(wrap(rest - old)) < 0.05;
    if (same) continue;
    if (Math.abs(wrap(rest - m.angle)) > m.arc + 0.05) said.push(`#${m.id}: stowed on ${rest.toFixed(2)}, outside ${m.angle}+-${m.arc}`);
    said.push(`#${m.id}: ${at.d.toFixed(2)} m, rest ${(+old).toFixed(2)} -> ${rest.toFixed(2)}, muzzle ${L.muzzle} -> ${r3(z)}, height ${L.height} -> ${r3(my)}`);
    // the mount's own line(s)
    const i0 = t.search(new RegExp(`\\{ id: ${m.id}, x: ${String(m.x).replace('.', '\\.')}, z: ${String(m.z).replace('.', '\\.')}[^0-9]`)); if (i0 < 0) { said.push(`#${m.id}: its line not found`); continue; }
    let d = 0, i1 = i0; do { if (t[i1] === '{') d++; if (t[i1] === '}') d--; i1++; } while (d); let e = t.slice(i0, i1);
    e = e.replace(/x: [-\d.]+/, `x: ${at.w.x}`).replace(/ z: [-\d.]+/, ` z: ${at.w.z}`).replace(/, my: [-\d.]+/, '').replace(/, rest: [^,}]+/, '').replace(/(, arc: [-\d.]+)/, m.rest === undefined ? '$1' : `$1, rest: ${r3(rest)}`).replace(/, launch: \{.*\}(?= \}$|\}$)/s, '').replace(/,\s*launch: \{[\s\S]*\}(?=\s*\}$)/, '').replace(/\s*\}$/, '');
    e += `, my: ${r3(my)},\n          launch: ${JSON.stringify({ ...L, lanes, lie: r3(z - len / 2), muzzle: r3(z), height: r3(my) }).replace(/"(\w+)":/g, ' $1: ').replace(/,\s+/g, ', ').replace(/"/g, "'").replace(/\}/g, ' }').replace(/: +/g, ': ')} }`;
    t = t.slice(0, i0) + e + t.slice(i1); }
  if (t !== t0 && far) { const o = t.indexOf('torpedoes: {'); t = t.slice(0, o) + t.slice(o).replace(/(\n      reach: )[\d.]+/, `$1${r3(far)}`); }
  if (said.length) console.log(id, said.join('\n   ')); if (t !== t0) { src = src.slice(0, a) + t + src.slice(b); n++; } }
if (process.env.WRITE) fs.writeFileSync(f, src); console.log(n, 'ships', process.env.WRITE ? 'written' : 'to change');
