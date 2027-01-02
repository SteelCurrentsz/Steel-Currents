// At the periscope.
//
// A man in a boat's conning tower can put his eye to either of her periscopes:
// the attack one, thin and with little sight of the sky, and the search one,
// which looks right up overhead. It is run up out of its well, trained by the
// drag and has two powers. What it shows is what is there: the eye is put at the
// glass on the top of its mast, so on the surface it looks out from high over
// her, at periscope depth from a metre above the sea, and deeper than that there
// is nothing to be seen out of it but water.

import * as THREE from '../../vendor/three.module.js';
import { clamp, wrapAngle } from '../../shared/math.js';
import { audio } from './audio.js';
import { onTap } from './tap.js';

/** Low power and high: how much of a circle each takes in, up and down the glass, in degrees. */
const POWER = [{ x: '1.5x', fov: 33 }, { x: '6x', fov: 8.5 }];
const LOOK = { attack: [-0.17, 0.35], search: [-0.17, 1.25] };
const NAMES = { attack: 'Attack periscope', search: 'Search periscope' };
/** Seconds from the well to the top. */
const RUN = 1.6;

const EYE = new THREE.Vector3();

export class PeriscopeView {
  constructor(game, view) {
    this.game = game;
    this.view = view;
    this.scopes = view.bridge.scopes;
    this.up = Object.fromEntries(this.scopes.map((s) => [s.kind, 0]));
    this.want = {};
    this.at = null;       // the one his eye is at
    this.power = 0;
    this.yaw = 0;         // off her bow
    this.pitch = 0;
    this.el = document.getElementById('scope-sight');
    this.asks = document.getElementById('scope-asks');
    this.off = new AbortController();
    const on = (id, fn) => onTap(document.getElementById(id), fn, this.off);
    if (this.asks) {
      this.asks.textContent = '';
      for (const s of this.scopes) {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'human-deploy scope-ask';
        b.textContent = NAMES[s.kind];
        onTap(b, () => this.look(s.kind), this.off);
        this.asks.appendChild(b);
      }
      this.asks.hidden = false;
    }
    // The tape of bearings, laid the first time: four pixels a degree, right round.
    const card = document.getElementById('scope-card');
    if (card && !card.childElementCount) {
      for (let d = -220; d <= 220; d += 5) {
        const i = document.createElement('i');
        i.style.left = `${d * 4}px`;
        if (d % 10 === 0) { i.className = 'big'; i.textContent = String((d + 360) % 360).padStart(3, '0'); }
        card.appendChild(i);
      }
    }
    on('scope-power', () => this.zoom());
    on('scope-other', () => this.look(this.scopes[(this.scopes.indexOf(this.at) + 1) % this.scopes.length].kind));
    on('scope-leave', () => this.leave());
  }

  /** His eye is at the glass, and it is up. */
  get looking() { return !!this.at && this.up[this.at.kind] > 0.97; }

  /** Up periscope, and his eye to it. */
  look(kind) {
    const s = this.scopes.find((q) => q.kind === kind);
    if (!s || this.at === s) return;
    const was = this.at;
    if (was) this.ask(was.kind, false);
    this.at = s;
    this.ask(kind, true);
    if (!was) { this.yaw = this.game.man.yaw; this.pitch = 0; }
    this.pitch = clamp(this.pitch, ...LOOK[kind]);
    // Stood at it, for the while it takes to come up.
    const m = this.game.man, r = 0.52;
    m.x = s.x - Math.sin(this.yaw) * r;
    m.z = s.z - Math.cos(this.yaw) * r;
    m.yaw = this.yaw;
    m.pitch = 0;
    if (this.asks) this.asks.hidden = true;
    this.game.hud.alert('Up periscope');
    audio.click();
    this.paint(true);
  }

  ask(kind, on) {
    this.want[kind] = on;
    if (this.view.masts) this.view.masts.want[kind] = on ? true : undefined;
  }

  leave(quiet = false) {
    if (!this.at) return;
    this.ask(this.at.kind, false);
    const m = this.game.man;
    if (m) {
      m.yaw = this.yaw;
      const b = this.view.bridge.stand;
      m.x = b.x; m.z = b.z;
    }
    this.at = null;
    this.clear(false);
    document.body.classList.remove('at-scope');
    if (this.asks) this.asks.hidden = false;
    if (this.el) this.el.hidden = true;
    this.view.bridge.group.visible = true;
    if (!quiet) { this.game.hud.alert('Down periscope'); audio.click(); }
  }

  zoom() {
    this.power = 1 - this.power;
    audio.click();
    this.paint(true);
  }

  key(code) {
    if (code === 'KeyE') { if (this.at) this.leave(); else this.look(this.scopes[0].kind); return true; }
    if (!this.at) return false;
    if (code === 'Escape') { this.leave(); return true; }
    if (code === 'KeyZ' || code === 'Space') { this.zoom(); return true; }
    return code === 'KeyR' ? (this.look(this.scopes[(this.scopes.indexOf(this.at) + 1) % this.scopes.length].kind), true) : false;
  }

  /** One frame. True while he is at it, and is not walking about. */
  step(dt) {
    for (const s of this.scopes) {
      const go = this.want[s.kind] ? 1 : 0;
      this.up[s.kind] += clamp(go - this.up[s.kind], -dt / RUN, dt / RUN);
    }
    if (!this.at) return false;
    const g = this.game, m = g.man;
    if (!g.scene.shipViews.get(m.ship ?? g.shipId) || g.shipGone(m.ship ?? g.shipId)) { this.leave(true); return false; }
    const look = g.input.takeMouse(), k = g.input, slow = POWER[this.power].fov / 60;
    const key = (...c) => (c.some((x) => k.down(x)) ? 1 : 0);
    const st = g.hud.stick || { x: 0, y: 0 };
    // Walked round with, on the keys or the stick; the drag for the fine of it.
    const turn = clamp(key('KeyD', 'ArrowRight') - key('KeyA', 'ArrowLeft') + st.x, -1, 1);
    const tip = clamp(key('KeyW', 'ArrowUp') - key('KeyS', 'ArrowDown') + st.y, -1, 1);
    const drag = g.hud.stickMouse ? { x: 0, y: 0 } : look;
    this.yaw = wrapAngle(this.yaw - drag.x * slow - turn * dt * 0.9 * Math.sqrt(slow));
    this.pitch = clamp(this.pitch - drag.y * slow + tip * dt * 0.5 * slow, ...LOOK[this.at.kind]);
    // Round the tube with it.
    m.yaw = this.yaw;
    m.x = this.at.x - Math.sin(this.yaw) * 0.52;
    m.z = this.at.z - Math.cos(this.yaw) * 0.52;
    this.paint();
    return true;
  }

  /** The eye at the glass. False while it is on its way up. */
  camera(cam) {
    const on = this.looking, room = this.view.bridge.group;
    if (this.at) room.visible = !on;
    // Its keys are there from the moment he asks for it, on its way up and
    // while one is changed for the other; the glass, once it is up.
    if (this.el) { this.el.hidden = !this.at; this.el.classList.toggle('rising', !on); }
    document.body.classList.toggle('at-scope', !!this.at);
    this.clear(on && (this.view.depth || 0) > 3);
    if (!on) return false;
    const s = this.at, g = this.view.group;
    g.updateWorldMatrix(true, false);
    EYE.set(s.x, s.top - 0.12, s.z);
    g.localToWorld(EYE);
    const depth = this.view.depth || 0, deep = this.view.cls.dive?.periscope || 10;
    const sea = this.game.scene.ocean.heightAt(EYE.x, EYE.z);
    // At periscope depth her planesman holds the glass just over the seas.
    if (depth < deep + 0.8) EYE.y = Math.max(EYE.y, sea + 0.55);
    this.deep = EYE.y < sea - 0.1;
    cam.fov = POWER[this.power].fov / 0.86;
    // Her other masts and the shears stand a yard off: up here they would be all there was to see.
    cam.near = this.hid ? 0.4 : 3.2;
    cam.updateProjectionMatrix();
    cam.up.set(0, 1, 0);
    cam.position.copy(EYE);
    const yaw = this.yaw + g.rotation.y, c = Math.cos(this.pitch);
    cam.lookAt(EYE.x + Math.sin(yaw) * c, EYE.y + Math.sin(this.pitch), EYE.z + Math.cos(yaw) * c);
    return true;
  }

  /** Under the sea there is nothing of her above the glass: she is not drawn, or her own masts would fill it. */
  clear(on) {
    if (on) this.view.group.visible = false;
    else if (this.hid) this.view.group.visible = true;
    this.hid = on;
  }

  /** The bearing under the wire, the power, and which of them it is. */
  paint(force = false) {
    const say = (id, t) => { const e = document.getElementById(id); if (e && e.textContent !== t) e.textContent = t; };
    const deg = (a) => String(Math.round((((-a) * 180 / Math.PI) % 360 + 360) % 360) % 360).padStart(3, '0');
    // Her +x is port: a bearing runs the other way about from a yaw.
    say('scope-bearing', deg(this.yaw));
    say('scope-true', this.deep ? 'Too deep: come up to periscope depth' : `True ${deg(this.yaw + this.view.group.rotation.y)}`);
    const card = document.getElementById('scope-card');
    if (card) card.style.transform = `translateX(${(((this.yaw * 180 / Math.PI) % 360 + 540) % 360 - 180) * 4}px)`;
    if (!force || !this.at) return;
    say('scope-name', NAMES[this.at.kind]);
    say('scope-power', POWER[this.power].x);
    const other = document.getElementById('scope-other');
    if (other) { other.hidden = this.scopes.length < 2; other.textContent = this.at.kind === 'attack' ? 'Search' : 'Attack'; }
  }

  dispose() {
    this.leave(true);
    this.off.abort();
    if (this.asks) { this.asks.hidden = true; this.asks.textContent = ''; }
  }
}
