# The loading screen's painting (`client/img/loading.jpg`)

An original picture: the game's own Fletcher, Yamato and Kongo, with the sky,
sea, smoke and splashes painted round them and the whole laid over in brush
strokes and canvas.

In a folder with `client`, `shared` and `vendor` linked in and these files
copied to it (Python with numpy, scipy and opencv):

    python3 -m http.server 8791 &
    node shoot.cjs "$(tr -d '\n' < jobs.json)"   # the ships, cut out
    python3 paint.py && python3 strokes.py       # paint.png, 2400 x 1350

then save `paint.png` as the jpg at 1920 x 1080. `guns.txt` is where the
Fletcher's gun flashes go (x, y, size, seed; a minus seed fires aft) and
`fun.txt` the tops of her funnels.

`shell.html` and `strokes-ui.py` make the bar: photograph the shell (276 x 84, clear background) as `shell-src.png`,
run `strokes-ui.py` beside it, and put `track`, `fill` and `shell` into style.css as WebP.
