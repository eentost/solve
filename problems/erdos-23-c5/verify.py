from itertools import product

for n in range(1, 5):
    def deleted(red):
        return sum(a * b + (n - a) * (n - b)
                   for a, b in zip(red, red[1:] + red[:1]))
    optimum = min(deleted(red) for red in product(range(n + 1), repeat=5))
    assert optimum == n * n, (n, optimum)
    assert deleted((n, 0, n, 0, n)) == optimum
    print(f"n={n}: checked {(n+1)**5} grouped colorings; minimum={optimum}")
print("PASS: lower bound and matching construction agree in all four checks.")
