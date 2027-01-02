// A battle's recording, as small as it can be kept while the battle is fought.
//
// Every message the room sends, to anybody, goes into it as text (see
// LocalNet.record). A dozen ships in action is some twenty megabytes of that a
// minute, and kept as it came it was a hundred and sixty by the eighth: on a
// tablet, whose browser closes a page that holds too much, that was the end of
// the battle and not only of the recording. The messages are nearly all the
// same from one to the next, so every couple of megabytes of them is sealed --
// gzipped, to a tenth or so -- and handed to the browser as a Blob, off the
// page's own heap. The playback opens a piece at a time (see replaynet.js).

import { DT } from '../../shared/sim.js';

/** How much text is gathered before it is sealed, in characters. */
export const SEAL_AT = 2e6;
/**
 * How much a recording may come to, in bytes as kept: the best part of twenty
 * minutes of a big action, and hours of a small one. Past it the recording
 * stops, and says so.
 */
export const KEEP_CAP = 40e6;

const canZip = () => typeof CompressionStream !== 'undefined' && typeof DecompressionStream !== 'undefined'
  && typeof Blob !== 'undefined' && typeof Response !== 'undefined';
const TICK = /^\{"t":"snap","tick":(\d+)/;

let ids = 0;

export class Recording {
  constructor({ title, joined, id = ++ids } = {}) {
    this.id = id;
    this.title = title;
    this.joined = joined;
    // What is sealed, in order: { at, n, blob, zip }, `at` the number of its
    // first message; and what has come since, as text.
    this.chunks = [];
    this.frames = [];
    this.sealed = 0;       // messages in the chunks
    this.open = 0;         // characters in `frames`
    // Where each snapshot is, and what moment of the battle it is a picture of.
    this.marks = [];
    this.size = 0;         // characters, ever
    this.kept = 0;         // bytes, sealed
    this.full = false;
    this.end = 0;
    this.work = Promise.resolve();
    /** Told of each chunk as it is sealed: { n, data, zip }. It is not kept here then. */
    this.onSealed = null;
  }

  /** How many messages there are. */
  get count() { return this.sealed + this.sealing + this.frames.length; }

  /** Messages being sealed now: still counted, and in neither list. */
  get sealing() { return this.busy || 0; }

  push(text) {
    if (this.full) return;
    const m = TICK.exec(text.slice(0, 40));
    if (m) { this.end = Number(m[1]); this.marks.push({ i: this.count, t: this.end * DT }); }
    this.frames.push(text);
    this.size += text.length;
    this.open += text.length;
    if (this.open >= SEAL_AT) this.seal();
  }

  seal() {
    if (!this.frames.length) return;
    const n = this.frames.length;
    const text = this.frames.join('\n');
    this.frames = [];
    this.open = 0;
    this.busy = this.sealing + n;
    this.work = this.work.then(async () => {
      const raw = new Blob([text]);
      let data = null;
      if (canZip()) {
        try { data = await new Response(raw.stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer(); } catch { /* as it is */ }
      }
      const zip = !!data;
      if (!data) data = await raw.arrayBuffer();
      this.busy -= n;
      this.adopt({ n, data, zip }, !this.onSealed);
      this.onSealed?.({ n, data, zip });
      if (this.kept > KEEP_CAP) this.full = true;
    });
  }

  /** A sealed chunk put on the end; `keep` false counts it and lets its bytes go. */
  adopt({ n, data, zip }, keep = true) {
    this.chunks.push({ at: this.sealed, n, zip, blob: keep ? new Blob([data]) : null });
    this.sealed += n;
    this.kept += data.byteLength;
  }

  /** Which chunk message `i` is in, or -1 if it is not sealed. */
  chunkOf(i) {
    if (i >= this.sealed) return -1;
    let lo = 0, hi = this.chunks.length - 1;
    while (lo < hi) {
      const mid = (lo + hi + 1) >> 1;
      if (this.chunks[mid].at <= i) lo = mid; else hi = mid - 1;
    }
    return lo;
  }

  /** The messages of chunk `k`, opened. */
  async read(k) {
    const c = this.chunks[k];
    const s = c.blob.stream();
    const text = await new Response(c.zip ? s.pipeThrough(new DecompressionStream('gzip')) : s).text();
    return text.split('\n');
  }
}
