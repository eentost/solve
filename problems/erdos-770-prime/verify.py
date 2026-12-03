from math import gcd, isqrt

def prime(n):
    return n >= 2 and all(n % q for q in range(2, isqrt(n) + 1))

def first_collectively_coprime(n):
    d = 2 ** n - 1
    for m in range(3, n + 2):
        d = gcd(d, m ** n - 1)
        if d == 1:
            return m
    raise AssertionError(n)

counts = [0, 0]
for n in range(3, 121):
    h = first_collectively_coprime(n)
    is_p = prime(n + 1)
    assert (h == n + 1) == is_p, (n, h, is_p)
    counts[is_p] += 1
    if n in (6, 7):
        print(f"n={n}: h(n)={h}; n+1 prime={is_p}")
assert sum(counts) == 118 and all(counts)
print(f"PASS: n=3..120; {sum(counts)} cases ({counts[1]} prime, {counts[0]} composite).")
