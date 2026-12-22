#!/bin/sh
# Release check: refuses to commit if index.html's game script doesn't parse, BUILD and version.json disagree, or the usage counter is missing.
cd "$(git rev-parse --show-toplevel)" || exit 1
python3 - <<'P' || exit 1
import re, json, subprocess, sys, tempfile
s = open('index.html').read()
js = max(re.findall(r'<script>(.*?)</script>', s, re.S), key=len)
f = tempfile.NamedTemporaryFile('w', suffix='.js', delete=False); f.write(js); f.close()
r = subprocess.run(['node', '--check', f.name], capture_output=True, text=True)
if r.returncode: print('BLOCKED: game script has a syntax error\n' + r.stderr[-800:]); sys.exit(1)
b = int(re.search(r'const BUILD = (\d+);', s).group(1)); v = json.load(open('version.json'))['build']
if b != v: print(f'BLOCKED: BUILD {b} but version.json says {v}'); sys.exit(1)
tail = s[s.rfind('<script'):]
if 'zc_ping' not in tail or 'hex-adventure' not in tail: print('BLOCKED: usage counter script must be the last script'); sys.exit(1)
if not s.rstrip().endswith('</html>'): print('BLOCKED: stray text after </html>'); sys.exit(1)
import os
f = json.loads(re.search(r'"f":(\[[^\]]*\])', s).group(1)); z = json.loads(re.search(r'"z":(\[[^\]]*\])', s).group(1))
bad = [n for n, k in zip(f, z) if not os.path.exists('art/' + n) or os.path.getsize('art/' + n) != k]
if bad or len(f) != len(z): print('BLOCKED: art packs missing or wrong size: ' + ', '.join(bad)); sys.exit(1)
print(f'check ok: build {b}, {len(f)} art packs')
P
