#!/bin/sh
# queue2.sh -- verification session: the jobs after neck_graph 3..37, one after the other.
cd "$(dirname "$0")"
while [ ! -f out/neck_graph_3_37.done ]; do sleep 5; done
s=$(date +%s); timeout 1790 ./neck_graph_fast 38 > out/neck_graph_38.txt 2> out/neck_graph_38.err; echo "n=38 (fast comparison) exit=$? seconds=$(( $(date +%s) - s ))" >> out/neck_graph_38_39.log
s=$(date +%s); sh rerun_subset.sh > out/rerun_subset.txt 2> out/rerun_subset.err; echo "rerun_subset exit=$? seconds=$(( $(date +%s) - s ))" >> out/rerun_subset.log
s=$(date +%s); timeout 1790 ./neck_graph_fast 39 > out/neck_graph_39.txt 2> out/neck_graph_39.err; echo "n=39 (fast comparison) exit=$? seconds=$(( $(date +%s) - s ))" >> out/neck_graph_38_39.log
echo done > out/queue2.done
