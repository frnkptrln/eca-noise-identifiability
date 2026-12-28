#!/bin/sh
set -eu
cd "$(dirname "$0")"
build=$(mktemp -d)
trap 'rmdir "$build" 2>/dev/null || true' EXIT
export LEAN_PATH="$build"
python3 islands.py
for module in StripCertificate Doublet IslandCertificate Islands
do
    lean -o "$build/$module.olean" "$module.lean"
done
lean --stdin <<'LEAN'
import Islands
#print axioms Rule30.Islands.synchronized
#print axioms Rule30.Islands.seed_aperiodic_of_islands
LEAN
rm "$build"/*.olean
