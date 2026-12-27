#!/usr/bin/env bash
# Gets the open fonts and track maps, builds the renderer, draws one helper picture.
set -e
cd "$(dirname "$0")"
gcc -O3 -march=native -ffast-math -shared -fPIC eng/toon.c -o eng/libtoon.so -lm
[ -d f1-circuits ] || git clone -q https://github.com/bacinger/f1-circuits
git -C f1-circuits checkout -q fda4a2f74728fa033c81ba8d3b628966a4a095d2
python3 scripts/get_fonts.py
[ -f data/replay.png ] || python3 scripts/make_replay.py
echo "Ready. Try: python3 scripts/preview.py"
