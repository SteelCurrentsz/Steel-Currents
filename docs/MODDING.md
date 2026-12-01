# Modding: ship design and the design market

The Modding screen (title menu) lets a captain design ships out of the parts
every ship in the game is built from, sail them in battle, and share them on a
public market. In the app it is opened by an ad pass (4 videos, 5 hours);
in a browser it is free.

## The rules (shared/modding.js)

A design is a **blueprint**: a hull, its main battery (gun type and how many
guns in each of the hull's own turret positions), a secondary battery, up to
three kinds of light AA gun, torpedo banks, armour (belt, deck, bow and stern,
superstructure), machinery power and a bridge. Every part is one a ship in the
game really carries.

A ship is a **weight budget**. The hull was designed to float at a certain
displacement, and every part weighs what it really weighs:

- **Hull, fuel and crew**: fixed for the hull, worked out so that every hull
  *as built* weighs exactly its real displacement and makes its real speed.
- **Armour**: by area and thickness over the hull's citadel and ends.
- **Guns**: turret weight grows with the cube of the calibre; magazines too.
- **Machinery**: shaft horsepower over the power a tonne of plant delivers.
- **Bridge**: heavier the bigger it is; it sees further and lays the guns better.

Speed follows from power and weight (the Admiralty coefficient), so armour or
guns cost speed and more speed costs tonnage. A design is **refused** if:

- it is more than **10% over** the hull's design displacement;
- it is **top-heavy**: more weight carried high than the hull can stand;
- its turrets need **barbettes wider than the hull's beam** allows;
- it makes **under 10 knots**, or has no main gun.

Being overloaded (up to 10%) or tender (much topweight) is allowed, but slows
her, sinks her belt lower or spoils her gunnery. The designer shows all of this
live, with bars against the best ships in the game.

Designs with Modern parts need the Modern pass, as the Modern era does.

## Saving

Up to **5 own designs** and **5 saved from the market**, kept on the device.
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
phone or on the server, by the same rules. Custom ships are drawn by the
procedural ship builder, not a sculpted model. Multiplayer lobbies do not take
designs yet.
