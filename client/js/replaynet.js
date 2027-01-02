// A battle played back off its recording.
//
// The battle view cannot tell a live room from this: it is handed the same
// messages, in the same order, through the same `on` and `send` that
// `LocalNet` gives it (see localnet.js). The difference is that the clock is
// ours. Played back, the battle can be run slow, stopped dead, run on ahead
// and wound back to any moment of it -- which is what a replay is for when the
// point of the battle was to be filmed.
//
// A recording is the text of every message the room sent, sealed a couple of
// megabytes at a time (see recording.js). Two or three of those pieces are
// open at once, round where the playback has got to, and each message is read
// the moment it is needed and not before.

import { DT } from '../../shared/sim.js';

/** How often the playback looks for messages that are due, a second. */
const PUMP_HZ = 60;

/** The speeds a replay may be run at. Nought is stopped. */
export const REPLAY_SPEEDS = [0, 0.25, 0.5, 1, 2, 4];

export class ReplayNet extends EventTarget {
  constructor(rec) {
    super();
    this.rec = rec;
    this.connected = true;
    this.ping = 0;
    // Where each snapshot is in the recording and what moment of the battle
    // it is a picture of. Everything else in the recording happens at the
    // moment of the snapshot before it.
    this.marks = rec.marks;
    // The sealed pieces open now, by number; null for one being opened.
    this.pieces = new Map();
    // A moment has been gone to, and its picture is still to be put up.
    this.due = false;
    this.start = this.marks.length ? this.marks[0].t : 0;
    this.end = this.marks.length ? this.marks[this.marks.length - 1].t : 0;
    this.cursor = 0;
    this.t = this.start;
    this.rate = 1;
    this.timer = null;
    this.wallAt = 0;
  }

  get length() { return Math.max(0, this.end - this.start); }

  /** Where the playback has got to, in seconds from the first shot of it. */
  get at() { return this.t - this.start; }

  on(type, fn) {
    const h = (e) => fn(e.detail);
    this.addEventListener(type, h);
    return () => this.removeEventListener(type, h);
  }

  emit(type, detail) { this.dispatchEvent(new CustomEvent(type, { detail })); }

  deliver(msg) {
    this.emit(msg.t, msg);
    this.emit('*', msg);
  }

  /** Begin playing from the start. */
  play() {
    this.stop();
    this.wallAt = performance.now();
    this.timer = setInterval(() => this.pump(), 1000 / PUMP_HZ);
    this.pump();
  }

  stop() {
    if (this.timer) clearInterval(this.timer);
    this.timer = null;
  }

  /** Message `i`, or undefined while the piece it is in is being opened. */
  frame(i) {
    const { rec } = this;
    const k = rec.chunkOf(i);
    if (k < 0) return rec.frames[i - rec.sealed];
    // This piece and the one after it, so that running on never waits.
    this.open(k);
    this.open(k + 1);
    for (const q of this.pieces.keys()) if (q < k - 1 || q > k + 1) this.pieces.delete(q);
    return this.pieces.get(k)?.[i - rec.chunks[k].at];
  }

  open(k) {
    if (k >= this.rec.chunks.length || this.pieces.has(k)) return;
    this.pieces.set(k, null);
    const put = (list) => { if (this.pieces.get(k) === null) this.pieces.set(k, list); };
    this.rec.read(k).then(put, (e) => {
      // Lost: played as if nothing was said in it, rather than waited on for ever.
      console.warn('Steel Currents: a piece of the recording would not open', e);
      put(new Array(this.rec.chunks[k].n).fill('{}'));
    });
  }

  /** The picture at the moment gone to, as soon as it can be read. */
  putUp() {
    const text = this.frame(this.cursor);
    if (text === undefined) return false;
    this.due = false;
    this.cursor++;
    this.send1(text);
    return true;
  }

  /** Everything that has come due since the last look, in the order it happened. */
  pump() {
    const now = performance.now();
    const wall = Math.min(0.25, Math.max(0, (now - this.wallAt) / 1000));
    this.wallAt = now;
    if (this.due && !this.putUp()) return;
    const count = this.rec.count;
    // The clock stands while the next of it is being opened.
    if (this.cursor < count && this.frame(this.cursor) === undefined) return;
    this.t = Math.min(this.end, this.t + wall * this.rate);
    while (this.cursor < count) {
      const text = this.frame(this.cursor);
      if (text === undefined) return;
      if (text.startsWith('{"t":"snap"')) {
        const m = /"tick":(\d+)/.exec(text.slice(0, 40));
        if (m && Number(m[1]) * DT > this.t + 1e-6) break;
      }
      this.cursor++;
      this.send1(text);
    }
    // At the end it stops, rather than running a clock past the last picture
    // there is.
    if (this.t >= this.end && this.rate > 0 && this.cursor >= count) this.setRate(0);
  }

  send1(text) {
    let msg;
    try { msg = JSON.parse(text); } catch { return; }
    // What the speed was when it was recorded is nothing to the playback: the
    // speed it is played at is the viewer's.
    if (msg.t === 'warp') return;
    this.deliver(msg);
  }

  setRate(s) {
    const r = REPLAY_SPEEDS.includes(s) ? s : 1;
    this.rate = r;
    this.deliver({ t: 'warp', s: r });
  }

  /**
   * Go to a moment of the battle. The picture is put back to the snapshot at
   * or before it and runs on from there; whatever happened in between is not
   * replayed, so nothing that was skipped goes off on the way past.
   */
  seek(at) {
    const want = Math.min(this.end, Math.max(this.start, this.start + at));
    let k = 0;
    for (let j = 0; j < this.marks.length; j++) {
      if (this.marks[j].t <= want) k = j; else break;
    }
    const mark = this.marks[k];
    if (!mark) return;
    this.cursor = mark.i;
    this.t = mark.t;
    this.wallAt = performance.now();
    this.due = true;
    this.putUp();
  }

  // -- what the battle view asks of a room -------------------------------------

  send(msg) {
    if (!msg) return;
    if (msg.t === 'warp') this.setRate(Number(msg.s));
    else if (msg.t === 'leave') { this.stop(); this.deliver({ t: 'left' }); }
    // Everything else is an order, and nobody in a recording takes orders.
  }
}
