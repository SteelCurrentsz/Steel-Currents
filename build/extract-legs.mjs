// One-off: the landing legs of the old plane sculpts, kept for the new models
// that came with their gear up (build/plane-remodel.mjs reads build/plane-legs.json).
import { writeFileSync } from 'node:fs';
const out = {};
for (const [k, file, names] of [
  ['zero', 'zeroModel.data.js', ['gearL', 'gearR', 'gearT']],
  ['hellcat', 'hellcatModel.data.js', ['gearL', 'gearR', 'gearT']],
  ['dauntless', 'dauntlessModel.data.js', ['gearL', 'gearR', 'trapeze', 'store', 'bombL', 'bombR', 'rackL', 'rackR', 'lugs', 'gun']],
  ['ju87', 'ju87Model.data.js', ['bayPort', 'bayStbd', 'bayShut', 'store', 'bombL', 'bombR', 'rackL', 'rackR', 'fish', 'crutch', 'gun']],
  ['devastator', 'devastatorModel.data.js', ['gearL', 'gearR', 'gun', 'store', 'crutch']],
  ['bf109', 'bf109Model.data.js', ['gearL', 'gearR']],
  ['corsair', 'corsairModel.data.js', ['gear']],
]) {
  const m = await import(`../client/js/render/${file}`);
  const P = Object.entries(m).find(([n]) => n.endsWith('PIECES'))[1];
  const M = Object.entries(m).find(([n]) => n.endsWith('META'))[1];
  out[k] = { meta: M, pieces: Object.fromEntries(names.map((n) => [n, P[n]])) };
}
writeFileSync(new URL('./plane-legs.json', import.meta.url), JSON.stringify(out));
