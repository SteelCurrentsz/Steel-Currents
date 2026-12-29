// The battle, hosted on a thread of its own.
//
// A battle on this device is a Room run in the page (see localnet.js), and
// for as long as it was run in the page it was run on the same thread as the
// drawing: thirty steps of the whole simulation a second, every snapshot
// built and every event sorted, each one landing in the middle of somebody's
// frame. In a fleet action that was a tenth of the thread, and when an
// atomic bomb or a broadside of magazines went up, the tick that worked it
// out was a dropped frame of its own. Here it runs beside the drawing rather
// than in front of it.
//
// What crosses between the two is exactly what would cross a socket: the
// captain's orders one way, the room's messages the other. The recording for
// the replay is made here, where the room is, and handed across in batches.
import { LocalNet } from './localnet.js';

// The page's heartbeat. A battle hosted in the page could only run while the
// page did: a frame that stalled for a second -- the fleet being built behind
// the loading screen, the tab put away -- held the battle with it. A battle
// on its own thread would sail straight on through, and a captain would come
// back from the loading screen to find himself already under fire. So the
// room is stepped only while the page is drawing.
let beat = Date.now();
// And not at all while the graphics card has dropped the picture: whatever the
// page sends meanwhile, nobody can see to fight.
let held = false;
const STALL = 300;

const host = new LocalNet({ worker: false });
host.deliver = (msg) => {
  if (msg.t === 'pong') return;
  try {
    self.postMessage({ k: 'msg', msg });
  } catch {
    // Whatever cannot be copied across as it stands goes as it would down a
    // socket.
    self.postMessage({ k: 'msg', msg: JSON.parse(JSON.stringify(msg)) });
  }
};
// A handle for the console, like window.__battle on the page.
self.__host = host;

// The recording, sealed here and handed across a piece at a time: the page is
// the one that plays it, and nothing of it is kept twice.
const record = host.record.bind(host);
host.record = (room, joined, title) => {
  record(room, joined, title);
  const rec = host.recording;
  const { id } = rec;
  self.postMessage({ k: 'rec', id, start: { title: rec.title, joined: rec.joined } });
  rec.onSealed = (chunk) => self.postMessage({ k: 'rec', id, chunk }, [chunk.data]);
};

/** What of it is not sealed yet, for a playback about to begin. */
async function sendRest(id) {
  const rec = host.recording;
  if (!rec || rec.id !== id) return;
  await rec.work;
  self.postMessage({ k: 'rec', id, rest: rec.frames, marks: rec.marks, size: rec.size, end: rec.end, full: rec.full });
}

// Each room's clock, held while the page is not drawing.
const startBattle = host.startBattle.bind(host);
host.startBattle = (msg, opts) => {
  startBattle(msg, opts);
  const room = host.room;
  if (!room) return;
  const tick = room.tick.bind(room);
  room.tick = () => {
    if (held || Date.now() - beat > STALL) { room.lastTick = Date.now(); return; }
    tick();
  };
};

self.onmessage = (e) => {
  const d = e.data;
  if (!d) return;
  if (d.k === 'beat') { beat = Date.now(); return; }
  if (d.k === 'hold') { held = !!d.on; return; }
  if (d.k === 'rest') { sendRest(d.id); return; }
  if (d.k === 'send') {
    beat = Date.now();
    host.send(d.msg);
  }
};

host.connect = () => {};
self.postMessage({ k: 'ready' });
