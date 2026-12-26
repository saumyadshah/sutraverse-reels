#!/usr/bin/env bash
# motion-video-director (mattypark/motion-graphics-skill @ 5db5896) is used by OTLO at Saumya's request (26 Dec 2026).
# The upstream repo has no licence file, so it is NOT copied into this public repo: this script fetches it at the pinned
# commit into skill/ (git-ignored) for local reading. Knowledge reference only; OTLO keeps its own render pipeline.
set -e
cd "$(dirname "$0")"
rm -rf skill .src && git clone -q https://github.com/mattypark/motion-graphics-skill .src
git -C .src checkout -q 5db5896
cp -r .src/skills/motion-video-director skill && rm -rf .src
echo "fetched to $(pwd)/skill"
