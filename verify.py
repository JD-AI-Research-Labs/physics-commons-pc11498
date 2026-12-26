"""Exact finite checks for PC-11498. Run with ordinary Python 3."""
from fractions import Fraction as F
from itertools import product


def counts(n, total):
    if n == 1:
        yield (total,)
    else:
        for i in range(total + 1):
            for tail in counts(n - 1, total - i):
                yield (i,) + tail


def step(state, site, symbol, allowed):
    """-1 means a sleeper, -2,-3,... encode deficits of size 1,2,..."""
    assert state[site] > 0
    z = list(state)
    if symbol == "S":
        if allowed[site] and state[site] == 1:
            z[site] = -1
    else:
        z[site] -= 1
        dest = (site + (1 if symbol == "R" else -1)) % len(z)
        t = state[dest]
        if t == -1:
            z[dest] = 2
        elif t == -2:
            z[dest] = 0
        else:
            z[dest] += 1
    return tuple(z)


def barrier(start, allowed, stacks):
    """Try every comparison schedule. Fail if an overrun is possible."""
    encoded = tuple(m if m >= 0 else m - 1 for m in start)
    todo = [(encoded, (0,) * len(start))]
    seen = set()
    while todo:
        state, used = todo.pop()
        if (state, used) in seen:
            continue
        seen.add((state, used))
        for site, m in enumerate(state):
            if m > 0:
                assert used[site] < len(stacks[site])
                symbol = stacks[site][used[site]]
                nxt = step(state, site, symbol, allowed)
                new = list(used)
                new[site] += 1
                todo.append((nxt, tuple(new)))
    return len(seen)


def layer(start, stacks, s):
    f0 = stacks[0].count("R") - stacks[1].count("L")
    r = stacks[0].count("R")
    x = y = 0
    negative = False
    for i, stack in enumerate(stacks[1:], 1):
        # Complete the current block by a left jump. Give negative blocks
        # two right jumps each to exercise the signed recentering.
        blocks = stack.split("L")
        ell = r - f0 - sum(start[1:i])
        negative |= ell < 0
        w = x + y
        assert ell + w == len(blocks) - 1
        width = lambda j: 2 if j < 0 else blocks[j].count("R")
        r = 2 * ell if ell < 0 else sum(width(j) for j in range(ell))
        k = blocks[-1].count("R")
        x = sum(width(j) for j in range(ell, ell + w)) + k
        assert x == stack.count("R") - r and x >= 0
        if s[i]:
            assert blocks[-1].split("R")[k].count("S") > 0
        y += s[i]
    assert y == sum(s[1:])
    return negative


def killed(start, stacks, s):
    """Pin 0 and force a detour through the other surviving site per unit."""
    b = (0, start[1] + stacks[0].count("R"), start[2] + stacks[0].count("L"))
    a = (0, max(1, b[1]), max(1, b[2]))
    paths = ["", "", ""]
    for i, sym in ((1, "R"), (2, "L")):
        for _ in range(a[i] - b[i]):
            paths[i] += "S" + sym
            paths[3 - i] += "SS" + sym
    combined = ("", paths[1] + stacks[1], paths[2] + stacks[2])
    todo = [(a, (0, 0, 0))]
    seen = set()
    while todo:
        z, used = todo.pop()
        if (z, used) in seen:
            continue
        seen.add((z, used))
        if max(z) <= 0:
            assert sum(map(abs, z)) >= sum(s[1:])
        for i in [1, 2]:
            if z[i] > 0:
                assert used[i] < len(combined[i])
                jump = combined[i][used[i]]
                result = step(z, i, jump, (0, 1, 1))
                inc = list(used)
                inc[i] += 1
                todo.append(((0,) + result[1:], tuple(inc)))
    return len(seen)


def certificates():
    n = 3
    total = checks = signed = negative = pinned = 0
    for initial in counts(n, 3):
        todo = [(initial, ("",) * n)]
        seen = set()
        while todo:
            state, stacks = todo.pop()
            if (state, stacks) in seen:
                continue
            seen.add((state, stacks))
            total += 1
            s = tuple(int(w.endswith("S")) for w in stacks)
            rem = tuple(abs(state[i]) - s[i] for i in range(n))
            assert all(0 <= y <= max(0, z) for y, z in zip(rem, state))
            start = tuple(a - b for a, b in zip(initial, rem))
            assert sum(start) == sum(s)
            signed += min(start) < 0
            negative += layer(start, stacks, s)
            checks += barrier(start, s, stacks)
            pinned += killed(start, stacks, s)
            if sum(map(len, stacks)) < 4:
                for i, m in enumerate(state):
                    if m <= 0:
                        continue
                    for symbol in "LRS":
                        prefix = list(stacks)
                        prefix[i] += symbol
                        todo.append((step(state, i, symbol, (1,) * n), tuple(prefix)))
    assert negative and signed
    print(f"{total} prefixes, {signed} signed starts with deficits, "
          f"{negative} negative shifts, {checks} barrier states")
    print(f"{pinned} states in the pinned legal-order check")


def inverse(a):
    rows = [list(r) + [F(i == j) for j in range(len(a))]
            for i, r in enumerate(a)]
    for i in range(len(a)):
        rows[i] = [v / rows[i][i] for v in rows[i]]
        for j in range(len(a)):
            if j != i:
                rows[j] = [v - rows[j][i] * w for v, w in zip(rows[j], rows[i])]
    return [r[len(a):] for r in rows]


def energy(d, side, alpha):
    sites = list(product(range(side), repeat=d))
    size = len(sites)
    prob = F(1, 2 * d)
    neighbours = []
    for site in sites:
        line = []
        for coord in range(d):
            for sign in (-1, 1):
                dest = list(site)
                dest[coord] = (dest[coord] + sign) % side
                line.append(sites.index(tuple(dest)))
        neighbours.append(line)
    g = inverse([[(1 + alpha) * (i == j) - prob * neighbours[i].count(j)
                  for j in range(size)] for i in range(size)])
    zeta = F(7, 5)

    def form(v, w):
        return sum(v[i] * g[i][j] * w[j] for i in range(size) for j in range(size))

    inputs = [(0, 1, -1, 3), (2, 0, 4, -1, -1), (0,), (-1,), (1, 2, 3)]
    for base in inputs:
        z = [base[i % len(base)] for i in range(size)]
        xi = [abs(m) - zeta for m in z]
        active = [max(0, m) for m in z]
        change = F(0)
        for i, m in enumerate(active):
            if m:
                for j in neighbours[i]:
                    new = xi.copy()
                    new[i] -= 1
                    new[j] += 1
                    change += prob * m * (form(new, new) - form(xi, xi)) / 2
        expected = (-sum(m * m for m in active)
                    + (zeta + 1 - alpha * g[0][0]) * sum(active)
                    + alpha * form(xi, active))
        assert change == expected
    return len(inputs)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    certificates()
    number = sum(energy(d, n, alpha)
                 for d, n in [(1, 4), (1, 5), (2, 3)]
                 for alpha in [F(1, 2), F(1, 7)])
    print(f"{number} exact generator checks passed")
