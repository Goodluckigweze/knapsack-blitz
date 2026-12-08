import sys
from bisect import bisect_right
import os


def cap_dp(items, W, V):
    B = V.bit_length()
    LW = B + 1
    L = W + 1
    ones = ((1 << (L * LW)) - 1) // ((1 << LW) - 1)
    H = ones << B
    FULL = (1 << (L * LW)) - 1
    rep = (1 << LW) - 1
    dp = 0
    for w, v in items:
        sh = w * LW
        s = (dp + v * ones) << sh
        ge = ((dp | H) - s) & H
        sel = ((ge >> B) * rep) & FULL
        dp = ((dp & sel) | (s & ~sel)) & FULL
    return (dp >> (W * LW)) & ((1 << B) - 1)


def val_dp(items, W, V):
    B = (W + 1).bit_length()
    LW = B + 1
    L = V + 1
    ones = ((1 << (L * LW)) - 1) // ((1 << LW) - 1)
    H = ones << B
    FULL = (1 << (L * LW)) - 1
    VMASK = ones * ((1 << B) - 1)
    INF = W + 1
    rep = (1 << LW) - 1
    dp = (INF * ones) & ~((1 << B) - 1)
    for w, v in items:
        sh = v * LW
        s = (dp + w * ones) << sh
        ov = s & H
        s = (s & VMASK) | ((ov >> B) * INF)
        s |= (ones ^ ((ones << sh) & FULL)) * INF
        s &= FULL
        ge = ((dp | H) - s) & H
        sel = ((ge >> B) * rep) & FULL
        dp = ((dp & ~sel) | (s & sel)) & FULL
    c = (dp | H) - INF * ones
    m = (~c) & H
    return (m.bit_length() - 1 - B) // LW


def mitm(items, W):
    h = len(items) // 2
    A, Bm = items[:h], items[h:]

    def enum(xs):
        r = [(0, 0)]
        for w, v in xs:
            r += [(a + w, b + v) for a, b in r if a + w <= W]
            # Pareto prune: sort by weight (highest value first on ties)
            # and keep only pairs whose value beats every lighter pair.
            r.sort(key=lambda p: (p[0], -p[1]))
            pruned = []
            best = -1
            for a, b in r:
                if b > best:
                    best = b
                    pruned.append((a, b))
            r = pruned
        return r

    rb = enum(Bm)
    rb.sort()
    bw = []
    bv = []
    best = -1
    for w, v in rb:
        if v > best:
            best = v
            bw.append(w)
            bv.append(v)
    ans = 0
    for w, v in enum(A):
        i = bisect_right(bw, W - w) - 1
        if i >= 0 and v + bv[i] > ans:
            ans = v + bv[i]
    return ans


def solve_case(items, W):
    items = [(w, v) for w, v in items if w <= W and v > 0]
    if not items:
        return 0
    tw = sum(w for w, _ in items)
    tv = sum(v for _, v in items)
    if tw <= W:
        return tv
    n = len(items)
    cW = n * W
    cV = n * tv
    if n <= 30 and min(cW, cV) > 300000:
        return mitm(items, W)
    if cW <= cV:
        return cap_dp(items, W, tv)
    return val_dp(items, W, tv)


def main():
    argv = sys.argv
    if len(argv) > 2:
        src, dst = argv[1], argv[2]
    elif len(argv) > 1:
        src, dst = argv[1], '/output'
    else:
        src, dst = '/input', '/output'
    if os.path.isdir(src):
        names = [f for f in os.listdir(src) if f.endswith('.in')]
        src = os.path.join(src, names[0])
        base = names[0][:-3]
    else:
        base = os.path.basename(src)[:-3]
    if os.path.isdir(dst):
        dst = os.path.join(dst, base + '.out')
    with open(src, 'rb') as f:
        nums = list(map(int, f.read().split()))
    t = nums[0]
    i = 1
    out = []
    for _ in range(t):
        n = nums[i]
        W = nums[i + 1]
        i += 2
        items = []
        for _ in range(n):
            items.append((nums[i], nums[i + 1]))
            i += 2
        out.append(str(solve_case(items, W)))
    with open(dst, 'w') as f:
        f.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
