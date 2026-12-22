# Hex Adventure

Game code, interface and icons live in `index.html`; the pictures live in `art/*.bin` (see Art packs). Hosted on GitHub Pages at
https://zcgrimshaw.github.io/hex-adventure/ (zerocrunch.ca/hex-adventure is a redirect page on the main site).
Online Hall of Greats uses the `harvestworks` Supabase project: table `hx_runs`, RPCs `hx_start`, `hx_finish`, `hx_board`.

## Releasing an update
1. Bump `const BUILD = N` in `index.html`.
2. Set `"build": N` in `version.json`, with a one-line player-facing `notes`.
3. Run `./check.sh` (syntax, BUILD vs version.json, usage counter). It is also the pre-commit hook: `printf '#!/bin/sh\nexec ./check.sh\n' > .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit`. Never push if it fails.
4. Commit and push to `main`. Open games notice within ~2.5 minutes and offer "Save & update".

## Never break saves
Runs autosave to IndexedDB (`hexworld3` / `kv` / `run`) until the run ends (3rd skull). Any new field on `P`, `S` or `stats`
must get a default in `migrate()` so older saves keep loading. Do not rename or remove saved fields.

## Usage counter
The Zero Crunch anonymous usage counter `<script>` (calls `zc_ping`, app id `hex-adventure`) must stay as the last script at the bottom of `index.html`, just before `</body>`. Keep it when editing or rebuilding the file.

## Art packs
- `art/<group>-<hash>.bin` are WebP pictures joined end to end. The first `<script>` in `index.html` (`window.__MX`) lists them:
  `s` picture -> [blob, w, h, ax, ay, px, ph, pw], `p` blob -> [pack, offset, length], `f` pack file names, `z` sizes, `core` (loaded before play), `late` (loaded quietly after).
- Packs are kept on the player's device (Cache API `hex-art`), so changed art must get a new hashed file name. Keep the previous release's
  packs for one release: players with the game still open may be fetching them.
- If a fight pack has not arrived, the small map picture stands in; `mPack` retries.
- To test, serve the folder over http (`python3 -m http.server`); opening the file directly cannot load the packs.
- `tools/miniature/` keeps the Blender (bpy) scripts that made the art, for reference; paths inside point at the original workspace.
