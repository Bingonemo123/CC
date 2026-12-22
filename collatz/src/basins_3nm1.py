"""Basins of the map n/2, (3n-1)/2 in runs of consecutive integers (notes/pair-chain.md, Corollary 7).

For random n with t+1 binary digits: the shares of the basins of the cycles through 1, 5, 17;
the proportion of n for which n and n+1 lie in different basins; and the proportion for which
n, ..., n+7 all miss the basin of 1. Run time about 20 minutes.
"""
# basins of the map n/2, (3n-1)/2: boundaries between consecutive integers in different basins, by height
import random, math, sys
cyc = {1: 1}
for c, root in (((5, 7, 10), 5), ((17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34), 17)):
    for x in c: cyc[x] = root
def basin(n):
    while n not in cyc:
        n = n >> 1 if n % 2 == 0 else (3 * n - 1) >> 1
    return cyc[n]
rnd = random.Random(31)
print("t   samples  share(1,5,17)          P(n,n+1 differ)  sqrt(t)*P   runs of 8 all outside basin 1")
for t, ns in ((32, 20000), (128, 8000), (512, 3000), (2048, 1000)):
    cnt = {1: 0, 5: 0, 17: 0}; diff = 0; run8 = 0
    for _ in range(ns):
        n = rnd.randrange(1 << t, 1 << (t + 1))
        bs = [basin(n + i) for i in range(8)]
        cnt[bs[0]] += 1
        diff += bs[0] != bs[1]
        run8 += all(b != 1 for b in bs)
    p = diff / ns
    print("%4d %6d  %.3f %.3f %.3f   %.4f +- %.4f   %.2f       %.3f" % (t, ns, cnt[1]/ns, cnt[5]/ns, cnt[17]/ns, p, math.sqrt(p*(1-p)/ns), math.sqrt(t)*p, run8/ns))
