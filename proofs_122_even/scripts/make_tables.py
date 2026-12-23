"""make_tables.py -- the table of the basin tests from the outputs out/basinz122_N.txt of scripts/basinz122.c.

Columns: n; n mod 8; rotation classes of the basin of the zero state that were visited; states in these classes; whether
the search stopped at the first hit (then the two counts are those of the part visited); the verdict.
A run that reached its time limit left an empty file and gets the verdict "not decided (time limit)".

Usage: python3 scripts/make_tables.py > out/basin_table.md
"""
import glob, os, re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERDICT = {'1': 'no cycle other than {0} has an edge into {0}', '0': 'an edge into {0} exists', 'undecided': 'not decided'}


def rows():
    out = []
    files = glob.glob(os.path.join(HERE, 'out', 'basinz122_*.txt'))
    for p in sorted(files, key=lambda q: int(re.search(r'_(\d+)\.txt$', q).group(1))):
        n = int(re.search(r'_(\d+)\.txt$', p).group(1))
        o = dict(l.split('=', 1) for l in open(p).read().splitlines() if '=' in l)
        if 'no_edge_into_zero' not in o:
            out.append('| %d | %d | - | - | - | not decided (time limit) |' % (n, n % 8))
            continue
        out.append('| %d | %d | %s | %s | %s | %s |' % (n, n % 8, o['rotation_classes_in_basin_of_zero'], o['states_in_basin_of_zero'],
                                                       'yes' if o['stopped_at_first_hit'] == '1' else 'no', VERDICT[o['no_edge_into_zero']]))
    return out


if __name__ == '__main__':
    print('| n | n mod 8 | rotation classes visited | states in them | stopped at the first hit | verdict |')
    print('|---|---|---|---|---|---|')
    for r in rows():
        print(r)
