"""Sanity test of the checker itself: replace rule 35 by other rules; the structural checks must fail."""
import v35_struct, v35_direct
orig = v35_direct.rule_map
for bad in (43, 49, 34, 33):
    v35_struct.rule_map = lambda rule, n, b=bad: orig(b, n)
    try:
        r = v35_struct.check(8)
        print(f"rule {bad} substituted, n=8: {len(r['fails'])} failed checks; first: {r['fails'][:2]}")
    except Exception as e:
        print(f"rule {bad} substituted, n=8: checker aborted ({type(e).__name__}), i.e. detected")
