"""cover.py -- are the cycles that random sampling finds among the cycles that big18.c lists?

big18.c finds the cycles of rule 18 by walking all states without 111; sample64.c finds cycles by Brent's algorithm
from random states, with other code and 64-bit words.  Both name a rotation class of cycles by its key, the least
state of all cycles of the class.  This program reads the keys of a class file of big18.c (last column) and the key
files that sample64.c writes, and prints how many sampled classes are missing from the list (0 if the list is
complete on the sample) and how many listed classes the samples hit.

Usage: python3 cover.py N CLASSFILE KEYFILE [KEYFILE ...]
"""
import sys


def main():
    n = int(sys.argv[1])
    listed = {int(l.split()[10]) for l in open(sys.argv[2])}
    hit = set()
    line = f'n={n} classes_listed_by_big18={len(listed)}'
    for i, path in enumerate(sys.argv[3:]):
        keys = {int(l) for l in open(path)}
        hit |= keys
        line += f' sample_{"AB"[i]}_classes={len(keys)} sample_{"AB"[i]}_classes_not_listed={len(keys - listed)}'
    line += f' listed_classes_hit_by_a_sample={len(hit & listed)}'
    print(line)


if __name__ == '__main__':
    main()
