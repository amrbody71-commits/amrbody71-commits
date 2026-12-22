# How this profile is made

The pictures on my profile are rendered, then cut into strips so each one can be its own link.

- `stage.html` is the 3D stage: my avatar, the bronze letters and the lights, in three.js.
- `wall.html` hangs three project screenshots as lit screens.
- `signs.html` builds the row of signposts.
- `shoot.mjs` opens a page in headless Chrome and saves a still or a run of frames.
- `build_assets.sh` renders everything and encodes the animations as WebP.
- `make_readme.py` writes `README.md` from `data/rows.json`.

To run it you also need `three`, `puppeteer-core`, the Michroma and Geist fonts, and my avatar model. Those are left out of this repository.
