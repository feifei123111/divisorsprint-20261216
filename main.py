import os
from math import gcd, isqrt

# Divisor-sum sprint (N<=128, X<2^62): trial division by primes < 1000,
# deterministic 7-base Miller-Rabin (< 2^64), Pollard-Brent rho, caches.
_lim = 1000
_sieve = bytearray(b"\x01") * (_lim + 1)
_sieve[0:2] = b"\x00\x00"
for _i in range(2, isqrt(_lim) + 1):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * len(_sieve[_i * _i :: _i])
SMALL = [i for i in range(_lim + 1) if _sieve[i]]
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if p * p > n:
            return True
        if n % p == 0:
            return n == p
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                m = r - k
                if m > 128:
                    m = 128
                for _ in range(m):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


_cache = {}


def factor(n, out):
    if n == 1:
        return
    hit = _cache.get(n)
    if hit is not None:
        for p, e in hit.items():
            out[p] = out.get(p, 0) + e
        return
    sub = {}
    root = isqrt(n)
    if root * root == n and root > 1:
        factor(root, sub)
        for p in sub:
            sub[p] *= 2
    elif is_prime(n):
        sub[n] = 1
    else:
        d = rho(n)
        factor(d, sub)
        factor(n // d, sub)
    _cache[n] = sub
    for p, e in sub.items():
        out[p] = out.get(p, 0) + e


def sigma(x):
    fac = {}
    n = x
    for p in SMALL:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            fac[p] = fac.get(p, 0) + e
        if n == 1:
            break
    if n > 1:
        factor(n, fac)
    total = 1
    for p, e in fac.items():
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name)) as f:
        nums = [int(t) for t in f.read().split()]
    count, values = nums[0], nums[1:1 + nums[0]]
    answers = []
    seen = {}
    for v in values[:count]:
        if v not in seen:
            seen[v] = sigma(v)
        answers.append(str(seen[v]))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out"), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
