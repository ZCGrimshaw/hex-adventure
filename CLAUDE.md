# Hex Adventure

Single-file game: everything lives in `index.html`. Hosted on GitHub Pages at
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
