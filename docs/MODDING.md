# Modding: ship design and the design market

The Modding screen (title menu) lets a captain design ships out of the parts
every ship in the game is built from, sail them in battle, and share them on a
public market. In the app it is opened by an ad pass (4 videos, 5 hours);
in a browser it is free.

## The dock

The Design tab opens on a 3D dock: the design standing in an empty void ruled
with a glowing grid, to be turned with a finger or the mouse and zoomed with a
pinch or the wheel (client/js/dock.js). She is redrawn a moment after every
change.

## Parts (shared/modding.js, client/js/render/composite.js)

A design is assembled from parts of the game's own ships, each drawn from that
ship's detailed model:

| Part | From | Drawn as |
| --- | --- | --- |
| Hull | any warship's | her plating, decks, insides and barbettes |
| Superstructure | any warship's | her bridge, fire control, funnels, masts and deckhouses, scaled to fit (never enlarged) and set down on the new deck |
| Machinery | any warship's | her boilers and turbines: her power and their weight |
| Main battery | any warship's turrets | the turrets as that ship carried them (a gun that came only in triples comes only in triples), on the hull's own barbettes |
| Secondary, AA, torpedoes | any warship's | the model's own mountings, on the hull's positions first, then along her decks |
| Armour | sliders, or copied from any ship's scheme | |

A ship's model is cut into hull and superstructure along her own deck line:
everything standing above her deck and inboard of her sides, away from her
barbettes, is superstructure.

## The rules

A ship is a **weight budget**. The hull was designed to float at a certain
displacement, and every part weighs what it really weighs:

- **Hull, fuel and crew**: fixed for the hull, worked out so that every hull
  *as built* weighs exactly its real displacement and makes its real speed.
- **Armour**: by area and thickness over the hull's citadel and ends.
- **Turrets**: weight grows with the cube of the calibre; magazines too.
- **Machinery**: the donor plant's horsepower over what a tonne of it delivers.
- **Superstructure**: its own ship's, lighter by the cube of its scaling.

Speed follows from power and weight (the Admiralty coefficient). A design is
**refused** if:

- it is more than **10% over** the hull's design displacement;
- it is **top-heavy**: more weight carried high than the hull can stand;
- its turrets need **barbettes wider than the hull's beam** allows;
- a turret would stand **inside the superstructure**;
- it makes **under 10 knots**, or has no main gun.

## Locked parts

Parts off a **Premium Equipment** ship (Tillman, Oregon, Hannover, Ushakov,
Aki) need the **Premium Ships** pass; parts off a **missile-age** ship need the
**Modern** pass. In the app the designer asks for the pass when such a part is
chosen, and a design containing one can only be saved, published, got from
the market or sailed while that pass is open. Viewing one at sea is free.

## Saving

Up to **5 own designs** and **5 saved from the market**, kept on the device.
Any design, own or on the market, can be looked at **at sea** in the 3D yard
first; from the market the yard's button reads **Get this design**.
Each list grows to 10 after **5 rewarded ads**, permanently. A full list takes
a new design only in place of an old one. Saved designs appear in the yard's
era picker under **My designs**, for either fleet.

## The market (server/market.js)

    GET  /api/market?sort=new|top    list (newest, or most saved)
    POST /api/market                 publish { blueprint, author }
    POST /api/market/:id/save        one more captain saved it

The server checks every design with the same rules and refuses illegal ones,
limits each address to 5 publishes per 10 minutes, and counts a save once per
address. The app reaches it at steelcurrents.com.

**Storage:** one JSON file in `DATA_DIR` (default `server/data`). Render's own
disk is wiped at every deploy, so **without a persistent disk the market starts
empty after each deploy.** To keep it: in the Render dashboard, add a Disk to
the service (a paid add-on) mounted at e.g. `/var/data`, and set the
environment variable `DATA_DIR=/var/data`.

## Battles

A battle request carries the blueprints of any designs in its fleets
(`designs`), and `server/setup.js` builds them where the battle runs, on the
phone or on the server, by the same rules. Designs are drawn from their donors'
models, which are fetched first; until they arrive, or if that fails, she is
drawn by the simple procedural builder. Multiplayer lobbies do not take
designs yet.
