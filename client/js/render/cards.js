// What a ship's model draws as cut-out cards (`CARDS` in her hull data, from
// `cards` in build/kriss-hull.mjs or build/cut-cards.mjs): railings, nets and
// gratings, cut out of their strips by their own picture, and glass, which is
// seen through. Read by krissShip.js and carrier.js.
import * as THREE from '../../../vendor/three.module.js';

/** A function that adds her cards to a group; P is her paints (steel, glass). */
export function cutCards(list, P) {
  let cardGeo = null;
  const cardMats = [];
  return function cards(g) {
    if (!list || !list.length) return [];
    if (!cardGeo) {
      cardGeo = list.map((c) => {
        const bin = Uint8Array.from(atob(c.b64), (ch) => ch.charCodeAt(0)).buffer;
        const pos = new Float32Array(bin, 0, c.verts * 3);
        const uv = new Float32Array(bin, c.verts * 12, c.verts * 2);
        const idx = new Uint32Array(bin, c.verts * 20, c.tris * 3);
        const geo = new THREE.BufferGeometry();
        geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
        geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
        geo.setIndex(new THREE.BufferAttribute(idx, 1));
        geo.computeVertexNormals();
        return geo;
      });
      list.forEach((c) => {
        const glass = c.opacity < 0.5;
        const mat = new THREE.MeshLambertMaterial({
          color: glass ? P.glass : P.steel, side: THREE.DoubleSide,
          transparent: glass, opacity: glass ? 0.55 : 1, depthWrite: !glass,
          alphaTest: glass ? 0 : 0.45,
        });
        if (c.tex && !glass && typeof document !== 'undefined' && typeof Image !== 'undefined') {
          const img = new Image();
          const tex = new THREE.Texture(img);
          tex.flipY = false;
          tex.colorSpace = THREE.SRGBColorSpace;
          tex.anisotropy = 4;
          img.onload = () => { img.onload = null; tex.needsUpdate = true; mat.needsUpdate = true; };
          img.src = c.tex;
          mat.map = tex;
        }
        cardMats.push(mat);
      });
    }
    return cardGeo.map((geo, i) => {
      // Each ship her own copy: a hole torn in one ship's rail is not her sister's.
      const m = new THREE.Mesh(geo.clone(), cardMats[i]);
      m.name = 'cards';
      g.add(m);
      return m;
    });
  };
}
