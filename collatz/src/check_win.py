#!/usr/bin/env python3
"""Cross-check bin/win against a plain Python big-integer computation.
The window positions are regenerated here from the same PRNG, so the check is end to end."""
import subprocess, sys, os, tempfile
M64 = (1 << 64) - 1
def rotl(x, k): return ((x << k) | (x >> (64 - k))) & M64
class Rng:
    def __init__(self, seed):
        self.s = []
        for _ in range(4):
            seed = (seed + 0x9e3779b97f4a7c15) & M64
            z = seed
            z = ((z ^ (z >> 30)) * 0xbf58476d1ce4e5b9) & M64
            z = ((z ^ (z >> 27)) * 0x94d049bb133111eb) & M64
            self.s.append(z ^ (z >> 31))
    def next(self):
        s = self.s
        result = (rotl((s[1] * 5) & M64, 7) * 9) & M64
        t = (s[1] << 17) & M64
        s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45)
        return result
CYC = [{1, 2}, {5, 14, 7, 20, 10}, {17, 50, 25, 74, 37, 110, 55, 164, 82, 41, 122, 61, 182, 91, 272, 136, 68, 34}]
ALLC = set().union(*CYC)
def key(world, n):
    c = 0
    if world > 0:
        while n != 1:
            if n & 1: n = 3 * n + 1; c += 1
            else: n >>= 1
        return c
    while n not in ALLC:
        if n & 1: n = 3 * n - 1; c += 1
        else: n >>= 1
    cyc = [i for i in range(3) if n in CYC[i]][0]
    return c + 1000000 * cyc
def key_root(n, root):
    # world +1 with a root: odd steps to 1, plus 1000000 if the orbit passes through root
    c = 0; through = 0
    while n != 1:
        if n == root: through = 1
        if n & 1: n = 3 * n + 1; c += 1
        else: n >>= 1
    return c + 1000000 * (through or root == 1)
def expect(world, K, L, seed, root=None):
    g = Rng((seed * 0x9e3779b97f4a7c15 + 0) & M64)   # thread 0
    nl = (K + 63) // 64
    limbs = [g.next() for _ in range(nl)]
    tb = K - 64 * (nl - 1)
    if tb < 64: limbs[-1] &= (1 << tb) - 1
    limbs[-1] |= 1 << (tb - 1)
    x = sum(l << (64 * i) for i, l in enumerate(limbs))
    out = []
    for mult in (1, 2, 3):
        if root is None: ks = sorted(key(world, mult * x + d if world > 0 else mult * x - d) for d in range(mult * L))
        else: ks = sorted(key_root(mult * x + d, root) for d in range(mult * L))
        d = {}
        for k in ks: d[k] = d.get(k, 0) + 1
        out.append(" ".join(f"{k}:{v}" for k, v in sorted(d.items())))
    return " | ".join(out)
ok = True
here = os.path.dirname(os.path.abspath(__file__))
for world in (1, -1):
    for K in (40, 64, 100, 120, 121, 128, 129, 200, 257, 700, 2000):
        for L in (1, 7, 32):
            for seed in (1, 2):
                with tempfile.NamedTemporaryFile(suffix=".txt") as tf:
                    env = dict(os.environ, OMP_NUM_THREADS="1")
                    subprocess.run([os.path.join(here, "..", "bin", "win"), str(world), str(K), str(L), "1", str(seed), tf.name],
                                   check=True, env=env, stderr=subprocess.DEVNULL)
                    got = open(tf.name).read().splitlines()[1].strip()
                exp = expect(world, K, L, seed)
                if " ".join(got.split()) != " ".join(exp.split()):
                    ok = False
                    print("MISMATCH", world, K, L, seed); print(" got", got[:300]); print(" exp", exp[:300])
for root in (7, 5, 27):
    for K in (40, 100, 121, 257, 700, 2000):
        for L in (7, 32):
            for seed in (1, 2):
                with tempfile.NamedTemporaryFile(suffix=".txt") as tf:
                    env = dict(os.environ, OMP_NUM_THREADS="1")
                    subprocess.run([os.path.join(here, "..", "bin", "win"), "1", str(K), str(L), "1", str(seed), tf.name, str(root)],
                                   check=True, env=env, stderr=subprocess.DEVNULL)
                    got = open(tf.name).read().splitlines()[1].strip()
                exp = expect(1, K, L, seed, root)
                if " ".join(got.split()) != " ".join(exp.split()):
                    ok = False
                    print("MISMATCH root", root, K, L, seed); print(" got", got[:300]); print(" exp", exp[:300])
print("win cross-check:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
