// A Map from whole numbers to small whole numbers, kept in two flat arrays.
//
// The places of a ship's plating are numbered by what are, packed into one,
// numbers past what an engine keeps as an integer: in an ordinary Map each is
// an object of its own, and half a million of them to a ship was most of forty
// megabytes by the time a fleet had been hit. Only what is asked of it is
// here: get, set and size.
export class NumMap {
  constructor(cap = 1024) {
    this.size = 0;
    this.lay(cap);
  }

  lay(cap) {
    this.mask = cap - 1;
    this.keys = new Float64Array(cap).fill(-1);   // no key is below nought
    this.vals = new Int32Array(cap);
  }

  /** Where `k` is, or where it would go. */
  slot(k) {
    // Its low half and its high half stirred together.
    let h = Math.imul(k | 0, 0x9e3779b1) ^ Math.imul((k / 4294967296) | 0, 0x85ebca6b);
    h = (h ^ (h >>> 15)) & this.mask;
    const { keys, mask } = this;
    while (keys[h] !== -1 && keys[h] !== k) h = (h + 1) & mask;
    return h;
  }

  get(k) {
    const h = this.slot(k);
    return this.keys[h] === k ? this.vals[h] : undefined;
  }

  set(k, v) {
    let h = this.slot(k);
    if (this.keys[h] !== k) {
      if ((this.size + 1) * 3 > (this.mask + 1) * 2) {
        const { keys, vals } = this;
        this.lay((this.mask + 1) * 2);
        for (let i = 0; i < keys.length; i++) if (keys[i] !== -1) { const s = this.slot(keys[i]); this.keys[s] = keys[i]; this.vals[s] = vals[i]; }
        h = this.slot(k);
      }
      this.keys[h] = k;
      this.size++;
    }
    this.vals[h] = v;
    return this;
  }
}
