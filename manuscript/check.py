"""Exact projective-line counts for the prime fields of orders 3, 5 and 7."""
from itertools import product
from collections import Counter
from fractions import Fraction

def rank(rows):
    pivots = {}
    for row in rows:
        r = list(map(Fraction, row))
        for j, x in enumerate(r):
            if not x:
                continue
            if j not in pivots:
                pivots[j] = [a/x for a in r]
                break
            r[:] = [a-x*b for a,b in zip(r, pivots[j])]
    return len(pivots)

def mul(a, b):
    return tuple(a[x] for x in b)

def inv(a):
    return tuple(a.index(x) for x in range(len(a)))

def verify(q):
    n = q + 1
    points = range(n)  # q represents infinity
    translate = tuple((x+1) % q for x in range(q)) + (q,)
    inversion = (q,) + tuple(-pow(x, -1, q) % q for x in range(1, q)) + (0,)
    group = {tuple(points)}
    stack = list(group)
    while stack:
        g = stack.pop()
        for generator in (translate, inversion):
            t = mul(generator, g)
            if t not in group:
                stack.append(t)
                group.add(t)
    assert len(group) == q*(q*q-1)//2
    pairs = set()
    for g in group:
        x = mul(mul(g, translate), inv(g))
        y = inv(x)
        pairs.update(((x, y), (x, mul(x, x)), (mul(y, y), y)))
    for steps in (pairs, {(inv(a), inv(b)) for a, b in pairs}):
        for family in zip(*[(a, b, mul(inv(a), b)) for a, b in steps]):
            for u in points:
                assert Counter(s[u] for s in family) == {v:len(pairs)//n for v in points}
    for u, v, r, w in product(points, repeat=4):
        total = sum((n*(g[u]==v)-1)*(n*(g[r]==w)-1) for g in group)
        assert (n-1)*total == len(group)*(n*(u==r)-1)*(n*(v==w)-1)
    print(f"q={q}  |G|={len(group)}  |C|={len(pairs)}  count per image={len(pairs)//n}  Gram entries={n**4}")
    B = [[0]*(n*n) for _ in range(n*n)]
    for a,b in pairs:
        for u,v in product(points, repeat=2):
            B[n*a[u]+b[v]][n*u+v] += 1
    joint, singles = counts(B)
    assert joint == singles == {3: 9, 5: 19, 7: 15}[q]
    bound = q*q*(singles - 2*q + 2)
    print(f"B joint nullity={joint}  size-one zero blocks={singles}  lower bound for both on A={bound}")
    if q == 3:
        vertices = list(product(sorted(group), repeat=2))
        index = {g:i for i,g in enumerate(vertices)}
        A = [[0]*len(vertices) for _ in vertices]
        for row,(g,h) in zip(A, vertices):
            for a,b in pairs:
                row[index[mul(a,g), mul(b,h)]] += 1
        aj, az = counts(A)
        assert aj == az == 81 and aj >= bound
        print(f"A joint nullity={aj}  size-one zero blocks={az}")

def counts(M):
    square = [[sum(x*y for x,y in zip(r,c)) for c in zip(*M)] for r in M]
    joint = len(M) - rank(M + list(zip(*M)))
    r, r2 = rank(M), rank(square)
    print(f"order={len(M)}  rank={r}  rank of square={r2}")
    singles = len(M) - 2*r + r2
    return joint, singles

if __name__ == "__main__":
    for q in (3,5,7):
        verify(q)
