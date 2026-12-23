#!/usr/bin/env python3
"""check_edges_summary.py -- verification session.  Summary of out/check_edges_3_39.txt (output of check_edges.c)."""
import os
here = os.path.dirname(os.path.abspath(__file__))
rows = [dict(t.split('=') for t in l.split()) for l in open(os.path.join(here, 'out', 'check_edges_3_39.txt'))]
ns = [int(r['n']) for r in rows]
print("ring sizes:", ns[0], "to", ns[-1], "(%d files of classes and %d files of edges)" % (len(rows), len(rows)))
print("class lines checked:", sum(int(r['classes']) for r in rows), "with a deviation:", sum(int(r['class_lines_with_a_deviation']) for r in rows))
print("edge lines checked:", sum(int(r['edges']) for r in rows), "with a deviation:", sum(int(r['edge_lines_with_a_deviation']) for r in rows))
print("every class has a path of checked edges to the class of {0}, at every n:", all(r['classes'] == r['classes_with_a_path_to_zero'] for r in rows))
print("largest distance by n:", {int(r['n']): int(r['largest_distance']) for r in rows})
