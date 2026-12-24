// node build/mirror-gun.mjs <ship> <kind> <from> <to> : mounting <to> of a kind becomes mounting <from> as in a mirror, standing opposite it across her
// centreline: its cut, muzzles, bearing and seat. For the one of a pair whose own cut is spoilt. DRY=1 only says what it would do.
import fs from 'node:fs'; import { decode, encode } from './elevate-whole.mjs';
const [ship, kind, a, b] = process.argv.slice(2), file = new URL(`../client/js/render/${ship}Hull.data.js`, import.meta.url), src = fs.readFileSync(file, 'utf8');
const get = (n) => { const m = new RegExp(`^export const ${n} = (.*);$`, 'm').exec(src); return [m[1], JSON.parse(m[1])]; };
const [gt, G] = get('GUNS'), [mt, M] = get('MOUNTS'), g = G[kind], from = g.each?.[+a] || g, to = { ...g, ...from };
delete to.each;
const flip = (s) => { const q = decode(s); for (let i = 0; i < q.P.length; i += 3) { q.P[i] = -q.P[i]; q.N[i] = -q.N[i]; } for (let i = 0; i < q.T.length; i += 3) { const h = q.T[i + 1]; q.T[i + 1] = q.T[i + 2]; q.T[i + 2] = h; } return encode(q); };
for (const k of Object.keys(to)) if (typeof to[k] === 'string' && to[k].length > 100) to[k] = flip(to[k]);
to.muzzles = to.muzzles.map(([x, y, z]) => [-x, y, z]).reverse(); if (to.trunnion) to.trunnion = [-to.trunnion[0], to.trunnion[1], to.trunnion[2]]; if (to.yaw) to.yaw = -to.yaw;
(g.each ||= [])[+b] = to; const s = M[kind][+a]; console.log('was', JSON.stringify(M[kind][+b])); M[kind][+b] = { ...s, x: -s.x, rest: -s.rest }; console.log('now', JSON.stringify(M[kind][+b]));
if (!process.env.DRY) fs.writeFileSync(file, src.replace(`export const GUNS = ${gt};`, () => `export const GUNS = ${JSON.stringify(G)};`).replace(`export const MOUNTS = ${mt};`, () => `export const MOUNTS = ${JSON.stringify(M)};`));
