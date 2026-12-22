"""Lemma 1 of notes/pair-chain.md for the maps T_k(n) = n/2, (3n+k)/2 (notes/findings.md, 4.3).

For T_k the rules of Lemma 1 hold with the terms of the new g that do not contain g
multiplied by k: (3g + k - 3^J k)/2, (3g + k)/2, (g - k 3^(J-1))/2, (k - 3g)/2.
This program follows random pairs (n, n + h) and compares each transition with the rule.
"""
import random

def T(n, k):
    return n // 2 if n % 2 == 0 else (3 * n + k) // 2

def main():
    rng = random.Random(5)
    bad = tested = 0
    for k in (1, 5, 7, 11, 13, -1):
        for _ in range(3000):
            n = rng.randrange(1, 10**12) | 1 if k != -1 else rng.randrange(1, 10**12)
            h = rng.randrange(1, 10**6)
            if k != -1 and (n % k == 0 or (n + h) % k == 0):
                continue
            u, v, ou, ov = n, n + h, 0, 0
            for _ in range(60):
                J = ov - ou
                if J < 0:
                    u, v, ou, ov = v, u, ov, ou
                    J = -J
                g = v - 3**J * u
                if J == 0 and g == 0:
                    break
                if g % 2 == 0 and u % 2 == 0:
                    pred = (J, g // 2)
                elif g % 2 == 0:
                    pred = (J, (3 * g + k - 3**J * k) // 2)
                elif u % 2 == 0:
                    pred = (J + 1, (3 * g + k) // 2)
                elif J >= 1:
                    pred = (J - 1, (g - k * 3**(J - 1)) // 2)
                else:
                    pred = ('swap', (k - 3 * g) // 2)
                u2, v2 = T(u, k), T(v, k)
                ou2, ov2 = ou + u % 2, ov + v % 2
                if pred[0] == 'swap':
                    u2, v2, ou2, ov2 = v2, u2, ov2, ou2
                    exp = (1, pred[1])
                else:
                    exp = pred
                got = (ov2 - ou2, v2 - 3**(ov2 - ou2) * u2) if ov2 >= ou2 else None
                tested += 1
                bad += got != exp
                u, v, ou, ov = u2, v2, ou2, ov2
    print('transitions tested', tested, 'mismatches', bad)
    assert bad == 0

if __name__ == '__main__':
    main()
