// node build/bootcheck.mjs <ship>... : faces on her side in her boot topping
// band (0.05-0.55 m) that are not painted boot, with where they are;
// DUMP=n lists the first n. A clean waterline shows 0 or a few hundredths m2.
import { decodeSlices } from '../client/js/render/sculpt.js';
globalThis.atob ??= (s) => Buffer.from(s, 'base64').toString('binary');
for (const ship of process.argv.slice(2)) {
  const D = await import(`../client/js/render/${ship}Hull.data.js`);
  const gs = decodeSlices(D.HULL_B64 ?? Object.entries(D).find(([k]) => k.endsWith('HULL_B64'))[1]);
  const faces = [];
  for (const g of gs) {
    const P = g.attributes.position.array, C = g.attributes.color.array, N = g.attributes.normal.array, I = g.index.array;
    for (let t = 0; t < I.length; t += 3) {
      const [a, b, c] = [I[t], I[t + 1], I[t + 2]];
      const cy = (P[a*3+1] + P[b*3+1] + P[c*3+1]) / 3;
      if (cy < 0.05 || cy > 0.55) continue;
      const lo = Math.min(P[a*3+1], P[b*3+1], P[c*3+1]), hi = Math.max(P[a*3+1], P[b*3+1], P[c*3+1]);
      if (lo < -0.02 || hi > 0.62) continue;
      const ny = (N[a*3+1] + N[b*3+1] + N[c*3+1]) / 3;
      if (Math.abs(ny) > 0.6) continue;
      const cx = (P[a*3] + P[b*3] + P[c*3]) / 3, cz = (P[a*3+2] + P[b*3+2] + P[c*3+2]) / 3;
      const col = `${C[a*3]},${C[a*3+1]},${C[a*3+2]}`;
      const ux=P[b*3]-P[a*3],uy=P[b*3+1]-P[a*3+1],uz=P[b*3+2]-P[a*3+2],vx=P[c*3]-P[a*3],vy=P[c*3+1]-P[a*3+1],vz=P[c*3+2]-P[a*3+2];
      const area = Math.hypot(uy*vz-uz*vy, uz*vx-ux*vz, ux*vy-uy*vx) / 2;
      faces.push({ cx, cz, cy, col, area });
    }
  }
  const by = new Map(); for (const f of faces) by.set(f.col, (by.get(f.col) || 0) + f.area);
  const boot = [...by].sort((a, b) => b[1] - a[1])[0][0];
  // outermost boot face per metre station, each side
  const out = new Map();
  for (const f of faces) if (f.col === boot) { const k = `${Math.round(f.cz)}${f.cx < 0 ? '-' : '+'}`; out.set(k, Math.max(out.get(k) || 0, Math.abs(f.cx))); }
  const bad = faces.filter((f) => f.col !== boot && f.area > 0.002 && Math.abs(f.cx) > (out.get(`${Math.round(f.cz)}${f.cx < 0 ? '-' : '+'}`) || 1e9) - 0.12);
  const area = bad.reduce((s, f) => s + f.area, 0);
  const zs = [...new Set(bad.map((f) => `${f.cx < 0 ? 'P' : 'S'}${Math.round(f.cz)}`))].slice(0, 14);
  if (process.env.DUMP) for (const f of bad.slice(0, +process.env.DUMP)) console.log(`  ${f.col} x ${f.cx.toFixed(2)} y ${f.cy.toFixed(2)} z ${f.cz.toFixed(2)} area ${f.area.toFixed(3)} outer ${out.get(`${Math.round(f.cz)}${f.cx < 0 ? "-" : "+"}`).toFixed(2)}`);
  console.log(`${ship}: boot ${boot} | ${bad.length} off faces, ${area.toFixed(2)} m2 ${zs.join(' ')}`);
}
