"""Verify the finite arithmetic for Erdős 723 R2.H1, not Lean elaboration."""
from math import isqrt

WITNESSES = {
    2: (2, 1), 3: (3, 1), 4: (2, 2), 5: (5, 1),
    7: (7, 1), 8: (2, 3), 9: (3, 2), 11: (11, 1),
}
EXCEPTIONS = {6: (2, 3), 10: (2, 5)}


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def verify(witnesses, exceptions):
    if set(witnesses) & set(exceptions):
        raise ValueError("A case was counted as both a power and an exception")
    if set(witnesses) | set(exceptions) != set(range(2, 12)):
        raise ValueError("The proof must cover exactly 2 through 11")
    if set(exceptions) != {6, 10}:
        raise ValueError("The statement permits only 6 and 10 as exceptions")
    for n, (p, k) in witnesses.items():
        if not (is_prime(p) and k >= 1 and p ** k == n):
            raise ValueError(f"Invalid prime-power witness for {n}")
    for n, (p, q) in exceptions.items():
        if not (p != q and is_prime(p) and is_prime(q) and p * q == n):
            raise ValueError(f"Invalid exception factorization for {n}")


def require_rejection(witnesses, exceptions):
    try:
        verify(witnesses, exceptions)
    except ValueError:
        return
    raise RuntimeError("A negative control was unexpectedly accepted")


if __name__ == "__main__":
    verify(WITNESSES, EXCEPTIONS)
    require_rejection({n: w for n, w in WITNESSES.items() if n != 8}, EXCEPTIONS)
    require_rejection(WITNESSES | {8: (4, 1)}, EXCEPTIONS)
    require_rejection(WITNESSES, EXCEPTIONS | {10: (2, 4)})
    for n in sorted(WITNESSES | EXCEPTIONS):
        if n in WITNESSES:
            p, k = WITNESSES[n]
            print(f"{n:2} = {p}^{k}  prime-power witness")
        else:
            p, q = EXCEPTIONS[n]
            print(f"{n:2} = {p} × {q}  exception")
    print("PASS: 10 cases; 3 negative controls rejected.")
