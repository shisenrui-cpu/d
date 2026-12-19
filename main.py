from math import gcd, isqrt
from os import environ, listdir
B = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def prime(n):
    for p in B:
        if n % p < 1:
            return n == p
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r
    for a in B:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return 0
    return 1


def rho(n):
    if n % 2 < 1:
        return 2
    for c in range(1, 999):
        y = 2
        g = r = q = 1
        while g < 2:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g < 2:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g < 2:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g < n:
            return g


def fac(n, out):
    if n < 2:
        return
    if prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        i = len(out)
        fac(r, out)
        out += out[i:]
        return
    d = rho(n)
    fac(d, out)
    fac(n // d, out)


def sigma(x):
    f = []
    fac(x, f)
    f.sort()
    s = 1
    i = 0
    while i < len(f):
        p = f[i]
        t = w = 1
        while i < len(f) and f[i] == p:
            w *= p
            t += w
            i += 1
        s *= t
    return s


try:
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    name = listdir(in_dir)[0]
    data = open(in_dir + "/" + name, "rb").read()
    out = environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/" + name[:-2] + "out"
except Exception:
    data = open(0, "rb").read()
    out = 0
nums = list(map(int, data.split()))
cache = {}
lines = []
for x in nums[1:nums[0] + 1]:
    if x not in cache:
        cache[x] = sigma(x)
    lines.append(str(cache[x]))
open(out or 1, "w").write("\n".join(lines) + "\n")
