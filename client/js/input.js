// Keyboard, mouse and pointer-lock handling for the bridge.

import { getSettings } from './settings.js';

export class Input {
  constructor(canvas) {
    this.canvas = canvas;
    this.keys = new Set();
    this.mouseDX = 0;
    this.mouseDY = 0;
    // A drag that walks the camera over the sea rather than turning it: shift
    // and drag with a mouse, two fingers together on a touchscreen.
    this.panDX = 0;
    this.panDY = 0;
    // Set by the bridge while the camera is watching something other than your
    // own ship: the pointer stays free and a drag walks the orbit.
    this.orbiting = false;
    this.firing = false;
    this.scoped = false;
    this.locked = false;
    this.enabled = false;
    this.handlers = {};
    // On a touchscreen the on-screen controls drive everything, so the mouse
    // look path and pointer lock stay out of the way.
    this.touch = false;
    // Continuous controls that have no keyboard equivalent. Null means "no one
    // is holding this", and the keyboard path keeps its say.
    this.axis = { rudder: null };

    this._onKeyDown = (e) => {
      if (!this.enabled) return;
      if (e.repeat) { e.preventDefault(); return; }
      const k = e.code;
      this.keys.add(k);
      this.emit('key', k);
      if (['Tab', 'Space', 'KeyW', 'KeyS', 'KeyA', 'KeyD'].includes(k)) e.preventDefault();
    };
    this._onKeyUp = (e) => { this.keys.delete(e.code); this.emit('keyup', e.code); };
    this._onMove = (e) => {
      if (!this.enabled || this.touch) return;
      const s = getSettings().sensitivity;
      // Shift, or the middle button, walks the camera instead of turning it.
      if (e.shiftKey || (e.buttons & 4)) {
        if (this.locked || e.buttons) this.addPan(e.movementX, e.movementY);
        return;
      }
      if (this.locked) {
        this.mouseDX += e.movementX * 0.0016 * s;
        this.mouseDY += e.movementY * 0.0016 * s;
      } else if (e.buttons & 1 || e.buttons & 2) {
        this.mouseDX += e.movementX * 0.0016 * s;
        this.mouseDY += e.movementY * 0.0016 * s;
      }
    };
    this._onDown = (e) => {
      if (!this.enabled || this.touch) return;
      // A click on a HUD control belongs to that control, not to the sea: it
      // must not open fire and it must not grab the pointer back. Once the
      // pointer is locked every event targets the canvas anyway, so this only
      // ever lets go of clicks the player can actually see the cursor for.
      if (!this.locked && e.target !== this.canvas) return;
      if (e.button === 2) { this.scoped = true; this.emit('scope', true); }
      // With the pointer captured a click is a trigger -- a soldier's rifle --
      // as well as whatever else the bridge makes of it.
      if (this.locked && e.button === 0) this.emit('press', 0);
      // While the camera is off watching something -- riding an aeroplane, most
      // of all -- the pointer is not taken. A locked pointer has no cursor, and
      // a captain watching his squadron go still wants to press the conn keys
      // and work the plot. Dragging turns the view instead, which needs no lock.
      if (!this.locked && e.button === 0 && (!this.orbiting || this.captureLook)) this.requestLock();
    };
    this._onUp = (e) => {
      if (this.touch) return;
      if (e.button === 2) { this.scoped = false; this.emit('scope', false); }
    };
    this._onWheel = (e) => { if (this.enabled) this.emit('wheel', Math.sign(e.deltaY)); };
    this._onContext = (e) => { if (this.enabled) e.preventDefault(); };
    this._onLockChange = () => { this.locked = document.pointerLockElement === this.canvas; };

    // A key let go while the window was not listening -- an alert, a tab
    // switch, the system taking the keyboard -- would otherwise be held for
    // ever: a turn that never stops, a trigger that never lets go.
    this._onBlur = () => { this.keys.clear(); this.firing = false; };
    window.addEventListener('blur', this._onBlur);
    document.addEventListener('visibilitychange', () => { if (document.hidden) this._onBlur(); });
    window.addEventListener('keydown', this._onKeyDown);
    window.addEventListener('keyup', this._onKeyUp);
    window.addEventListener('mousemove', this._onMove);
    window.addEventListener('mousedown', this._onDown);
    window.addEventListener('mouseup', this._onUp);
    window.addEventListener('wheel', this._onWheel, { passive: true });
    window.addEventListener('contextmenu', this._onContext);
    document.addEventListener('pointerlockchange', this._onLockChange);
  }

  requestLock() {
    if (this.touch) return;
    if (this.canvas.requestPointerLock) {
      const p = this.canvas.requestPointerLock();
      if (p && p.catch) p.catch(() => { /* user gesture required; retry on next click */ });
    }
  }

  releaseLock() {
    if (document.pointerLockElement) document.exitPointerLock();
  }

  /** Listen for `type`; hands back the means to stop listening. */
  on(type, fn) {
    (this.handlers[type] ||= []).push(fn);
    return () => {
      const list = this.handlers[type];
      const i = list ? list.indexOf(fn) : -1;
      if (i >= 0) list.splice(i, 1);
    };
  }
  emit(type, arg) { (this.handlers[type] || []).forEach((f) => f(arg)); }

  down(code) { return this.keys.has(code); }

  /** Feed a look gesture in screen pixels, as the mouse path does. */
  addLook(dx, dy) {
    const s = getSettings().sensitivity;
    this.mouseDX += dx * 0.0016 * s;
    this.mouseDY += dy * 0.0016 * s;
  }

  /** Feed a pan gesture in screen pixels. */
  addPan(dx, dy) {
    this.panDX += dx;
    this.panDY += dy;
  }

  /** Consume accumulated mouse movement for this frame. */
  takeMouse() {
    const d = { x: this.mouseDX, y: this.mouseDY };
    this.mouseDX = 0; this.mouseDY = 0;
    return d;
  }

  /** And the pan, in screen pixels, for this frame. */
  takePan() {
    const d = { x: this.panDX, y: this.panDY };
    this.panDX = 0; this.panDY = 0;
    return d;
  }

  reset() {
    this.keys.clear();
    this.mouseDX = this.mouseDY = 0;
    this.panDX = this.panDY = 0;
    this.firing = false;
    this.scoped = false;
    this.axis.rudder = null;
  }
}
