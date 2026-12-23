# How this profile is made

The pictures on my profile are rendered, then cut into strips so each one can be its own link.

- `stage.html` is the 3D stage: my avatar, the bronze letters and the lights, in three.js.
- `wall.html` hangs project screenshots as lit screens, and builds the large exhibits.
- `signs.html` builds the row of signposts.
- `table.html` is the skills table.
- `shoot.mjs` opens a page in headless Chrome and saves a still or a run of frames.
- `build_assets.sh` renders everything and encodes the animations as WebP.
- `make_readme.py` writes `README.md` from `data/rows2.json`.

To run it you also need `three`, `puppeteer-core`, the Michroma and Geist fonts, and my avatar model. Those are left out of this repository.
