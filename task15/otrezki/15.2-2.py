from itertools import combinations


def f(x):
    p = 10 <= x <= 45
    q = 35 <= x <= 78
    a = a1 <= x <= a2
    return ((not p) <= q) and not a


linea = sorted([10, 45, 35, 78])
linex = [x + .1 for x in linea]

ans= []
for a1,a2 in combinations(linea, 2):
    if all(not f(x) for x in linex):
        ans.append(a2-a1)
print(min(ans))