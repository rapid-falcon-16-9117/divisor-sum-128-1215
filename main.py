"""Sum of divisors sigma(X) for up to 128 integers below 2^62.

Small factors are stripped by trial division, primality is decided by
the deterministic Miller-Rabin bases valid below 2^64, and stubborn
composites are split with Pollard's rho (Brent cycle search, batched
gcd, fresh polynomial constant whenever a run closes without a factor).
"""
import os
import sys
from math import gcd, isqrt

# Primes below 1000, sieved once at start-up.
_sieve = bytearray(b"\x01") * 1000
_sieve[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i:: _i] = b"\x00" * len(_sieve[_i * _i:: _i])
SMALL = [i for i in range(1000) if _sieve[i]]

# Testing these seven bases decides primality for every n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Deterministic Miller-Rabin for n < 2^64 (n odd, no small factor)."""
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def split(n):
    """Return a nontrivial factor of composite n via Pollard-Brent."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:  # restart with the next constant if a run finds nothing
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:  # batch overshot: replay it one step at a time
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def sigma(x):
    """Exact sum of all positive divisors of x."""
    counts = {}
    rest = x
    for p in SMALL:
        if p * p > rest:
            break
        while rest % p == 0:
            counts[p] = counts.get(p, 0) + 1
            rest //= p
        if rest == 1:
            break
    stack = [rest] if rest > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        root = isqrt(m)  # exact square check beats rho on p^2, p^4, (pq)^2
        if root * root == m:
            stack.append(root)
            stack.append(root)
        elif is_prime(m):
            counts[m] = counts.get(m, 0) + 1
        else:
            d = split(m)
            stack.append(d)
            stack.append(m // d)
    total = 1
    for p, e in counts.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    names = os.listdir("/input") if os.path.isdir("/input") else []
    if names:
        with open("/input/" + names[0], "rb") as fh:
            data = fh.read()
    else:  # local testing fallback
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    seen = {}  # the same X may repeat; factor each value only once
    answers = []
    for x in nums[1:1 + nums[0]]:
        if x not in seen:
            seen[x] = str(sigma(x))
        answers.append(seen[x])
    out = ("\n".join(answers) + "\n").encode()
    if names:
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + names[0][:-3] + ".out", "wb") as fh:
            fh.write(out)
    else:
        sys.stdout.buffer.write(out)


if __name__ == "__main__":
    main()
