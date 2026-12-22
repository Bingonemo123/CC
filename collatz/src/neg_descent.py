#!/usr/bin/env python3
"""Mirror map with descent labels.

A window file of the mirror map keys every member by 1000000*cycle + r, where r is the number
of odd steps before the trajectory reaches its cycle.  This script forgets the cycle: a start
is a hit at budget R when it has reached *some* cycle within R odd steps.  The output is a
window file in the format of the 3n+1 map, to be read by analyze_win.py / flux_law.py.

usage: neg_descent.py in.txt out.txt
"""
import sys
def conv(part):
    d = {}
    for tok in part.split():
        k, c = tok.split(":"); k = int(k) % 1000000
        d[k] = d.get(k, 0) + int(c)
    return " ".join(f"{k}:{d[k]}" for k in sorted(d))
with open(sys.argv[1]) as f, open(sys.argv[2], "w") as g:
    for line in f:
        if line.startswith("#"):
            g.write(line); continue
        parts = line.rstrip("\n").split("|")
        if len(parts) != 3: continue
        g.write(" | ".join(conv(p) for p in parts) + "\n")
