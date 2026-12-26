// Every ship brought onto the device before the game is entered, behind the
// loading screen, with the bytes that are in and the bytes there are counted
// as they come down (main.js draws them over the bar).
//
// Two ways, whichever this page has:
//
//  * the offline worker (client/sw.js) keeps every file in its own store, and
//    is asked a few times a second how much it has. After a deploy only what
//    changed is fetched, so a captain coming back is through at once;
//  * with no worker (the Christmas event, a private window) the server's list,
//    /load.json, is fetched file by file into the browser's own cache, and the
//    version noted, so it is done once.
//
// The ships are put away, not opened: opened all together they are more memory
// than a phone has (see preloadShips in render/ships.js). And nobody is shut out: with no
// signal, a full device or a line that has stopped, the game is entered with
// what there is, and a ship not in yet is fetched when she is wanted.

const POLL = 300;
// No new byte for this long and the line is taken to have stopped.
const STALL = 45000;
const LANES = 4;
const LOADED = 'steel-currents:loaded';

const sleep = (ms) => new Promise((r) => { setTimeout(r, ms); });
const within = (p, ms) => Promise.race([p, sleep(ms).then(() => null)]);

/** "312.4 MB / 468.0 MB" */
export function mbText(have, total) {
  const mb = (n) => `${(n / 1e6).toFixed(1)} MB`;
  return `${mb(Math.min(have, total))} / ${mb(total)}`;
}

/** What the worker has put away: `{ have, total, done, full, wait }`, or null. */
function askWorker(worker) {
  return within(new Promise((resolve) => {
    const ch = new MessageChannel();
    ch.port1.onmessage = (e) => resolve(e.data);
    worker.postMessage({ t: 'load' }, [ch.port2]);
  }), 5000);
}

async function byWorker(reg, onBytes) {
  // The newest worker: a page opened after a deploy has the last one still
  // running, and the new one is only found by asking.
  await within(reg.update().catch(() => {}), 8000);
  let best = -1;
  let version = null;
  let moved = Date.now();
  for (;;) {
    const worker = reg.installing || reg.waiting || reg.active;
    const st = worker && await askWorker(worker);
    if (st) {
      if (st.wait === false) return 'open';
      if (st.version !== version) { version = st.version; best = -1; }
      // Never back: a worker the browser stopped part way counts again from
      // the files it had finished.
      if (st.have > best) { best = st.have; moved = Date.now(); onBytes(best, st.total); }
      if (st.done) { onBytes(st.total, st.total); return 'done'; }
      if (st.full) return 'full';
      // Asked again every time: a stopped worker goes on only when asked.
      worker.postMessage({ t: 'fill', lanes: LANES });
    }
    if (navigator.onLine === false) return 'offline';
    if (Date.now() - moved > STALL) return 'stalled';
    await sleep(POLL);
  }
}

async function byList(onBytes) {
  let list = null;
  try {
    const res = await fetch('./load.json', { cache: 'no-store', signal: AbortSignal.timeout(20000) });
    if (res.ok) list = await res.json();
  } catch { /* no server behind this page: nothing to wait for */ }
  if (!list?.files || list.wait === false) return 'open';
  const total = list.files.reduce((n, [, size]) => n + size, 0);
  try {
    if (localStorage.getItem(LOADED) === list.version) { onBytes(total, total); return 'done'; }
  } catch { /* private mode */ }
  let have = 0;
  let moved = Date.now();
  let stop = null;
  let missed = 0;
  const ctl = new AbortController();
  const add = (n) => { have += n; if (n > 0) moved = Date.now(); onBytes(Math.max(0, have), total); };
  const bring = async ([url, size]) => {
    let got = 0;
    // What is counted for a file never passes what the list says it is, and
    // comes to exactly that once it is in.
    const count = (n) => { const to = Math.min(size, n); if (to !== got) { add(to - got); got = to; } };
    for (let go = 0; go < 3 && !stop; go++) {
      try {
        const res = await fetch(url, { signal: ctl.signal });
        if (!res.ok) throw new Error(String(res.status));
        if (res.body) {
          const reader = res.body.getReader();
          let n = 0;
          for (;;) {
            const { done, value } = await reader.read();
            if (done) break;
            n += value.length;
            if (n > got) count(n);
          }
        } else await res.arrayBuffer();
        count(size);
        return;
      } catch { if (!stop) await sleep(1000 * (go + 1)); }
    }
    missed++;
  };
  onBytes(0, total);
  const queue = [...list.files];
  const lane = async () => { while (queue.length && !stop) await bring(queue.shift()); };
  const watch = setInterval(() => {
    if (navigator.onLine === false) stop = 'offline';
    else if (Date.now() - moved > STALL) stop = 'stalled';
    if (stop) ctl.abort();
  }, 1000);
  await Promise.all(Array.from({ length: LANES }, lane));
  clearInterval(watch);
  if (stop) return stop;
  if (missed) return 'missed';
  try { localStorage.setItem(LOADED, list.version); } catch { /* asked again next time */ }
  return 'done';
}

/**
 * Bring every ship in. `kept` is the promise of the offline worker's
 * registration (null where there is none); `onBytes(have, total)` is told as
 * the bytes land. Resolves, never rejects, when the game may be entered:
 * 'done', or why it was let in without all of them.
 */
export async function loadEverything({ kept = null, onBytes = () => {} } = {}) {
  // The apps and the one-file game carry every ship already.
  if (globalThis.Capacitor || !/^https?:$/.test(location.protocol)) return 'aboard';
  try {
    const reg = kept && await within(kept, 60000);
    return reg ? await byWorker(reg, onBytes) : await byList(onBytes);
  } catch (e) {
    console.warn('Steel Currents: the ships could not all be brought in first', e);
    return 'error';
  }
}
