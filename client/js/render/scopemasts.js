// A boat's periscopes, outside her: the masts that come up out of her tower.
//
// Each boat's are where her own model has them, or, where it left one out,
// where it stood in life (see build/bridges/). They are up at periscope depth
// or while somebody is at the eyepiece, and down in their wells otherwise.

import * as THREE from '../../../vendor/three.module.js';
import { bridgeKitReady, loadBridgeKit, palette, partMesh } from './bridgeKit.js';

/**
 * A boat's periscopes: where each tube is in her, how high its glass is when
 * it is up, over her own waterline, and whether her model draws its mast
 * already (then nothing is drawn outside for it).
 */
export const SCOPES = {
  gato: [{ kind: 'attack', x: 0, z: 10.55, top: 12.15, own: true }, { kind: 'search', x: 0, z: 11.35, top: 12.2, own: true }],
  balao: [{ kind: 'attack', x: 0, z: 9.05, top: 14.2, rest: 9.66 }, { kind: 'search', x: 0, z: 10.35, top: 14.0, rest: 9.62 }],
  type7c: [{ kind: 'attack', x: 0, z: 1.9, top: 10.2, rest: 5.2 }, { kind: 'search', x: 0, z: 3.05, top: 9.9, own: true, mast: 3.8 }],
  uclass3: [{ kind: 'attack', x: 0, z: -1.4, top: 9.9, own: true }, { kind: 'search', x: 0, z: -3.0, top: 9.6, rest: 5.0 }],
  surcouf: [{ kind: 'attack', x: 0, z: -2.62, top: 12.6, own: true }, { kind: 'search', x: 0, z: -1.25, top: 12.2, rest: 8.6 }],
};
SCOPES.type7c41 = SCOPES.type7c;

/** The masts her model does not draw, run up and down. */
export class ScopeMasts {
  constructor(view) {
    this.view = view;
    this.list = (SCOPES[view.cls.id] || []).map((s) => ({ s, up: 0, mesh: null }));
    /** Asked up by name: whoever is at the eyepiece. */
    this.want = {};
    if (this.list.every((m) => m.s.own)) return;
    if (bridgeKitReady()) this.fit();
    else if (typeof window !== 'undefined') loadBridgeKit().then(() => { if (!view.disposed) this.fit(); }, () => {});
  }

  fit() {
    for (const m of this.list) {
      if (m.s.own) continue;
      m.mesh = partMesh(`mast_${m.s.kind}`, 'body', palette({ paint: 0x5c6468 }), false);
      m.mesh.position.set(m.s.x, m.s.rest, m.s.z);
      m.mesh.castShadow = true;
      this.view.group.add(m.mesh);
    }
  }

  update(depth, dt) {
    const at = this.view.cls.dive?.periscope || 10;
    const auto = depth > at * 0.45 && depth < at + 1.5;
    for (const m of this.list) {
      const go = this.want[m.s.kind] ?? (auto && m.s.kind === 'attack') ? 1 : 0;
      m.up += Math.max(-dt / 2.2, Math.min(dt / 2.2, go - m.up));
      if (m.mesh) m.mesh.position.y = m.s.rest + (m.s.top - m.s.rest) * m.up;
    }
  }
}
