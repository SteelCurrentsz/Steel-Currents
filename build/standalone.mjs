// Builds the standalone single-file game: one HTML document with the client,
// the simulation and the bot captains inlined, hosting its own battle in-tab.
//
//   node build/standalone.mjs   ->  build/steel-currents.html
//
// Nothing is fetched at runtime, so the page runs from a file:// path, a static
// host, or anywhere else that will not let it open a socket.
//
//   node build/standalone.mjs --split   ->  build/split/index.html, and her hulls
//   node build/standalone.mjs --split --www   ->  the same, copied to www/ for the apps
//
// The same page with the hull data left out of it: the game is an ES module
// that imports each `*Hull.data.js` from beside the page, and they are copied
// there as they stand. Her hulls are most of her weight, and a host that caps
// the size of one file -- an artifact page is held to sixteen megabytes --
// takes the page and its hulls as separate files where it would refuse the
// whole of her in one. It has to be served: a browser will not import a
// module from a file:// path.

import { execFileSync } from 'node:child_process';
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { packData, packDataFile, binTag } from './pack-data.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SPLIT = process.argv.includes('--split');
const out = (...p) => path.join(ROOT, 'build', ...p);
const HULLS = path.join(ROOT, 'client/js/render');
// A data file bigger than this, unpacked, is packed tighter (see below).
const SHUFFLE_OVER = Number(process.env.SHUFFLE_OVER || 4e6);
// A data file whose packed strings come to less than this keeps them in its
// own module, base64, rather than in a file beside it: the host holds a
// version to so many files, and a few kilobytes is not worth one of them.
// The small aeroplanes go inline too: with the seaplanes in, a file each
// took the build past the five hundred and eleven its host will hold -- and
// with the Samidare and the five ships off their models, the small boats and
// the rest of the aircraft as well.
const INLINE_UNDER = Number(process.env.INLINE_UNDER || 460e3);
// And these whatever their size: the four Second World War heavies came as
// one file so as to cost the build one file, not two.
const INLINE_ALWAYS = new Set(['heavyModel.data.js']);

// Split, the ships fetched on demand (see loadShips in ships.js) are chunks of
// their own beside the page, so the page does not wait on their hulls: the
// data files they import are external, and a chunk imports its own only when
// it is itself fetched. The entry is `main.js` in the chunk directory.
const CHUNKS = out('chunks');
fs.rmSync(CHUNKS, { recursive: true, force: true });
// --bundle-data (with --split): each data file's module, packed, goes into the
// chunk that imports it rather than beside it as a file of its own; only its
// packed strings (`.wasm`) are left beside the page. A file fewer for every
// data file: what keeps the build under the five hundred and twelve files its
// artifact host will hold for one version.
const BUNDLE_DATA = SPLIT && process.argv.includes('--bundle-data');
const packedBins = new Map();
let packedRaw = 0, packedSent = 0;
function packOne(f, src) {
  const bin = f.replace(/\.js$/, '.wasm');
  // The biggest hulls packed tighter (pack-data.mjs, shuffled): what keeps
  // the whole build inside what its host will hold for one version.
  let { module, bytes } = packDataFile(src, bin, { shuffle: src.length > SHUFFLE_OVER });
  if (bytes && (bytes.length < INLINE_UNDER || INLINE_ALWAYS.has(f))) { module = packData(src); bytes = null; }
  packedRaw += src.length; packedSent += module.length + (bytes ? bytes.length : 0);
  return { module, bin, bytes, h: bytes ? binTag(bytes) : null };
}
// STORE_SAFE=1: the Google Play test build (client/js/storesafe.js).
const STORE_SAFE = process.env.STORE_SAFE === '1';
const MP_SERVER = JSON.stringify(process.env.MP_SERVER || 'wss://steel-currents-naval-battles.onrender.com/ws');
if (BUNDLE_DATA) {
  const esbuild = await import('esbuild');
  const unpackPath = JSON.stringify(path.join(ROOT, 'client/js/unpack.js'));
  await esbuild.build({
    entryPoints: ['client/js/main.js', 'client/js/simworker.js'],
    absWorkingDir: ROOT,
    define: { __SIM_WORKER__: '"./simworker.js"', __MP_SERVER__: MP_SERVER, __STORE_SAFE__: String(STORE_SAFE) },
    bundle: true, minify: process.env.MINIFY !== '0',
    format: 'esm', splitting: true, outdir: CHUNKS, chunkNames: 'chunk-[hash]',
    logLevel: 'warning',
    plugins: [{
      name: 'packed-data',
      setup(b) {
        b.onLoad({ filter: /\.data\.js$/ }, (args) => {
          const { module, bin, bytes } = packOne(path.basename(args.path), fs.readFileSync(args.path, 'utf8'));
          if (bytes) packedBins.set(bin, bytes);
          // The packed module's strings are fetched from beside the chunk it
          // lands in (`new URL(..., import.meta.url)`), which is beside the page.
          return { contents: module.replace("from './unpack.js'", `from ${unpackPath}`), loader: 'js', resolveDir: path.dirname(args.path) };
        });
      },
    }],
  });
} else execFileSync('npx', [
  // Split, the battle's own thread (simworker.js) is an entry of its own,
  // sharing its chunks with the page; a single file cannot start one, and
  // hosts the battle in the page instead.
  'esbuild', 'client/js/main.js', ...(SPLIT ? ['client/js/simworker.js'] : []),
  `--define:__SIM_WORKER__=${SPLIT ? '"./simworker.js"' : '""'}`,
  // A standalone page is not served by the battle service, so its
  // Multiplayer button is sent to the public one (see multiplayer.js).
  `--define:__MP_SERVER__=${MP_SERVER}`,
  `--define:__STORE_SAFE__=${STORE_SAFE}`,
  // MINIFY=0 leaves the names in, for a profile that can be read.
  '--bundle', ...(process.env.MINIFY === '0' ? [] : ['--minify']),
  ...(SPLIT
    ? ['--format=esm', '--external:*.data.js', '--splitting', `--outdir=${CHUNKS}`,
      '--chunk-names=chunk-[hash]']
    : ['--format=iife', `--outfile=${out('bundle.js')}`]),
  '--log-level=warning',
], { cwd: ROOT, stdio: 'inherit' });

let html = fs.readFileSync(path.join(ROOT, 'client/index.html'), 'utf8');
if (STORE_SAFE) {
  // What is left out is hidden by `.store-safe` in style.css; the credit for a
  // model that is not in the package goes with it.
  const was = html;
  html = html.replace('<html lang="en">', '<html lang="en" class="store-safe">')
    .replace(/\s*<p class="credit">Monster One is drawn from[\s\S]*?<\/p>/, '');
  if (!html.includes('class="store-safe"') || html === was) throw new Error('STORE_SAFE: the page was not marked');
}
const css = fs.readFileSync(path.join(ROOT, 'client/css/style.css'), 'utf8');
const js = fs.readFileSync(SPLIT ? path.join(CHUNKS, 'main.js') : out('bundle.js'), 'utf8');
const chunks = SPLIT ? fs.readdirSync(CHUNKS).filter((f) => f.startsWith('chunk-')) : [];
const simWorker = SPLIT ? fs.readFileSync(path.join(CHUNKS, 'simworker.js'), 'utf8') : '';

// Drop the two tags that point at files this page will not be able to fetch.
html = html.replace(/\s*<link rel="stylesheet" href="css\/style\.css" \/>/, '');
html = html.replace(/\s*<script type="module" src="js\/main\.js"><\/script>/, '');

// The loading screen lives in the page itself now, styled by the game's own
// stylesheet and taken down by the game when the harbour has actually been
// built. What is left here is the part a standalone build alone needs: a check
// that this browser can draw at all, and somewhere for a failure to be said
// before there is any game to say it.
//
// It used to carry its own screen, and that screen hid itself three hundred
// and fifty milliseconds after `load` -- on a timer, with no idea whether the
// game was up. On anything slower than a desktop the curtain came down while
// the harbour was still being built, and the player was left looking at a
// black canvas wondering what had broken. A loading screen that lies about
// being finished is worse than none.
const boot = '<style>html, body { background: #05080f; }</style>';


const shell = `
<script>
(function () {
  function fail(msg) {
    var el = document.getElementById('boot');
    if (!el) return;
    el.classList.remove('gone', 'done');
    el.classList.add('stuck');
    var say = document.getElementById('boot-say');
    if (say) say.textContent = msg;
    var fill = document.getElementById('boot-fill');
    if (fill) fill.style.width = '100%';
  }
  try {
    var c = document.createElement('canvas');
    var probe = c.getContext('webgl2') || c.getContext('webgl');
    if (!probe) {
      return fail('This browser has no WebGL \\u2014 hardware acceleration may be off');
    }
    // Given straight back: a phone allows a page only so many contexts, and
    // this one was being kept alive beside the game's own.
    var lose = probe.getExtension('WEBGL_lose_context');
    if (lose) lose.loseContext();
    c.width = c.height = 1;
  } catch (e) {
    return fail('WebGL could not start, so the battle cannot be drawn');
  }
  // Only while she is starting.
  //
  // This handler never came off, so anything that threw anywhere -- twenty
  // minutes into an action, in a click handler, in one frame out of a hundred
  // thousand -- pulled the boot screen back over a running battle and told the
  // captain the game had failed to start. It had not: it had started, and it
  // was still running underneath. The curtain was worse than the fault.
  //
  // So it speaks only until the game is up. After that the game reports its
  // own trouble, in a line along the bottom, and carries on: the frame loop
  // asks for the next frame come what may. And the screen itself is taken down
  // by the game when the harbour has been built, never on a timer.
  window.addEventListener('error', function (e) {
    // The game is waiting on the graphics and has said so (see main.js).
    if (window.__waitingForGraphics) return;
    if (window.__title) {
      if (window.console && console.error) console.error('Steel Currents:', e.message || e);
      return;
    }
    fail('Failed to start: ' + (e.message || 'unknown error'));
  });
})();
</script>
`;

// Replacer *functions*, not strings: minified Three.js contains `$&` (a `$`
// identifier followed by `&&`), which String.replace would expand as the
// matched text and splice `</body>` into the middle of the bundle.
html = html.replace('</head>', () => `<style>\n${css}\n</style>\n</head>`);
html = html.replace('<body>', () => `<body>\n${boot}`);
html = html.replace('</body>', () => `${shell}<script${SPLIT ? ' type="module"' : ''}>\n${js}\n</script>\n</body>`);

const ART = path.join(ROOT, 'client/img/loading.jpg');
if (!SPLIT) {
  // One file carries the loading screen's painting in itself.
  html = html.replace('src="img/loading.jpg"', () => `src="data:image/jpeg;base64,${fs.readFileSync(ART).toString('base64')}"`);
  fs.writeFileSync(out('steel-currents.html'), html);
  console.log(`build/steel-currents.html — ${Math.round(html.length / 1024)} KB`);
} else {
  // Every hull the module imports, and no other: a data file it does not
  // name would be dead weight, and one it names that is missing a blank sea.
  const every = [js, simWorker, ...chunks.map((f) => fs.readFileSync(path.join(CHUNKS, f), 'utf8'))].join('\n');
  const named = [...new Set([...every.matchAll(/["']\.\/([A-Za-z0-9]+\.data\.js)["']/g)].map((m) => m[1]))].sort();
  fs.rmSync(out('split'), { recursive: true, force: true });
  fs.mkdirSync(out('split'));
  fs.writeFileSync(out('split', 'index.html'), html);
  fs.mkdirSync(out('split', 'img'));
  fs.copyFileSync(ART, out('split', 'img/loading.jpg'));
  console.log(`build/split/index.html — ${Math.round(html.length / 1024)} KB`);
  fs.writeFileSync(out('split', 'simworker.js'), simWorker);
  console.log(`build/split/simworker.js — ${Math.round(simWorker.length / 1024)} KB`);
  for (const f of chunks) {
    fs.copyFileSync(path.join(CHUNKS, f), out('split', f));
    console.log(`build/split/${f} — ${Math.round(fs.statSync(out('split', f)).size / 1024)} KB`);
  }
  // Each data file packed (build/pack-data.mjs): its long strings gzipped as
  // one, and opened again beside the page by unpack.js, which goes with them.
  fs.copyFileSync(path.join(ROOT, 'client/js/unpack.js'), out('split', 'unpack.js'));
  // The packed strings go in a file of their own beside each module, not
  // base64 in it: a third smaller, and the page fits its host. Named `.wasm`
  // only because that is the one kind of binary file the artifact host will
  // serve; it is gzip, and unpack.js fetches it as plain bytes.
  const bins = new Map();
  for (const f of named) {
    const src = fs.readFileSync(path.join(HULLS, f), 'utf8');
    const { module, bin, bytes } = packOne(f, src);
    fs.writeFileSync(out('split', f), module);
    if (bytes) { fs.writeFileSync(out('split', bin), bytes); bins.set(f, `${bin}?h=${binTag(bytes)}`); }
    console.log(`build/split/${f} — ${Math.round((module.length + (bytes ? bytes.length : 0)) / 1024)} KB${bytes ? ` (${Math.round(src.length / 1024)} KB unpacked)` : ''}`);
  }
  for (const [bin, bytes] of packedBins) {
    fs.writeFileSync(out('split', bin), bytes);
    bins.set(bin, `${bin}?h=${binTag(bytes)}`);
    console.log(`build/split/${bin} — ${Math.round(bytes.length / 1024)} KB`);
  }
  console.log(`data files: ${(packedSent / 1e6).toFixed(1)} MB sent for ${(packedRaw / 1e6).toFixed(1)} MB of data`);
  // The offline keeper beside the page (client/sw.js), with the list it keeps
  // written in, as the server writes it into its own: the page, its chunks and
  // the aircraft to take over with, then the hulls behind them.
  // A page put up anywhere as these files plays with no signal once opened.
  const files = ['./', './img/loading.jpg', './unpack.js', './simworker.js', ...chunks.map((f) => `./${f}`),
    ...named.flatMap((f) => (bins.has(f) ? [`./${f}`, `./${bins.get(f)}`] : [`./${f}`])),
    ...[...packedBins.keys()].map((b) => `./${bins.get(b)}`)];
  const shell = files.filter((f) => !/\.data\.(js|wasm)(\?|$)/.test(f) || /Model\.data\.(js|wasm)(\?|$)/.test(f));
  // Over what every file holds, the data files' too: a hull rebuilt under
  // the same name is a new version, or the worker would hand out the old one.
  const version = crypto.createHash('sha1')
    .update(html).update(every).update(named.join())
    .update([...named, ...new Set(bins.values())].map((f) => fs.readFileSync(out('split', f.split('?')[0]))).reduce((h, b) => h.update(b), crypto.createHash('sha1')).digest())
    .digest('hex').slice(0, 12);
  const worker = fs.readFileSync(path.join(ROOT, 'client/sw.js'), 'utf8');
  // What each weighs and the tag of what is in it (client/sw.js).
  const held = files.map((f) => fs.readFileSync(out('split', f === './' ? 'index.html' : f.split('?')[0])));
  const sizes = held.map((b) => b.length);
  const tags = held.map((b) => crypto.createHash('sha1').update(b).digest('hex').slice(0, 16));
  fs.writeFileSync(out('split', 'sw.js'),
    `const OFFLINE = ${JSON.stringify({ version, shell, files, sizes, tags })};\n${worker}`);
  console.log(`build/split/sw.js — ${files.length} files kept, ${shell.length} before it takes over`);

  // And the same files as the phone apps' web assets (capacitor.config.json's
  // `webDir`). Everything the game plays with is in them, so the app installed
  // from them plays with the phone in flight mode.
  if (process.argv.includes('--www')) {
    const www = path.join(ROOT, 'www');
    fs.rmSync(www, { recursive: true, force: true });
    fs.cpSync(out('split'), www, { recursive: true });
    console.log('www/ — the phone apps\' web assets');
  }
}
