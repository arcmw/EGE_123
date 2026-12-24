from itertools import combinations as combo


def f(x):
    p = 5 <= x <= 30
    q = 14 <= x <= 23
    a = a1 <= x <= a2
    return (p == q) <= (not a)


linea = [5, 14, 23, 30]
linex = [5.1, 14.1, 23.1]

ans = []
for a1,a2 in combo(linea, 2):
    if all(f(x) for x in linex):
        ans.append(a2-a1)
print(max(ans))
