// Where every ship's bridge really is, read off her own model by build/bridges/.
// f floor, r deckhead, p outline (x, z, ...) port side first, o open bridge,
// d doors [edge, metres along it], w the wings a man can walk on: x, z, across, along, runs (0.15 m cells).
// Made by build/bridges/bake.py: measure again if a ship's model changes.
export const BRIDGES = {
  yukikaze: {"f":9.38,"p":[2.9,29.3,3.0,29.75,2.6,30.95,0.9,32.7,-0.9,32.7,-2.6,30.95,-3.0,29.75,-2.9,29.3],"r":11.47},
};
/** Ships off one model stand their bridges in one place. */
export const SAME_BRIDGE = {'spee': 'scheer', 'maya': 'takao', 'type7c41': 'type7c'};
