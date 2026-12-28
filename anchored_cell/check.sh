#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 anchored_classify.py --list
python3 anchored_invariants.py
python3 panel.py
python3 adaptive.py
build=$(mktemp -d)
trap 'rm -f "$build"/*.olean; rmdir "$build"' EXIT
export LEAN_PATH="$build"
for module in Mirror AnchoredCensus AnchoredInvariants AnchoredAllTime AnchoredBudget
do
    lean -o "$build/$module.olean" "$module.lean"
done
lean --stdin <<'LEAN'
import AnchoredAllTime
import AnchoredBudget
#print axioms ECA.Anchored.same_all_time_iff_four_extra_fingerprint
LEAN
