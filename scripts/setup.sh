#!/bin/bash
# bash setup.sh <work folder>: copies the kit in and fetches the free tools (about 350 MB the first time).
set -e
S="$(cd "$(dirname "$0")/.." && pwd)"; mkdir -p "$1"; cd "$1"
cp "$S"/scripts/*.{py,mjs,sh} . ; cp -r "$S"/assets/{fonts,lib.js,player.js,stage.html} .
[ -f scenes.js ] || cp "$S/assets/scenes.starter.js" scenes.js
[ -f project.json ] || cp "$S/assets/project.starter.json" project.json
pip install --break-system-packages -q kokoro-onnx==0.7.0 soundfile==0.14.0 scipy==1.18.1 pocketsphinx==5.1.1 2>&1 | grep -v WARNING || true
[ -d node_modules/playwright ] || { [ -f package.json ] || npm init -y >/dev/null; npm i --no-audit --no-fund playwright@1.66.1 >/dev/null; }
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s voices.bin ] || curl -fsSL -o voices.bin $B/voices-v1.0.bin
[ -s kokoro.onnx ] || curl -fsSL -o kokoro.onnx $B/kokoro-v1.0.onnx
# Stop if a download isn't the exact file this skill was tested with
sha256sum -c - <<'SUMS' || { echo "A voice file doesn't match. Delete voices.bin and kokoro.onnx, then run setup again."; exit 1; }
bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d  voices.bin
7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5  kokoro.onnx
SUMS
echo "Ready in $PWD"
