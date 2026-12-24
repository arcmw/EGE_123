from itertools import combinations as combo


def f(x):
    p = 15 <= x <= 33
    q = 35 <= x <= 48
    a = a1 <= x <= a2
    return (a and (not q)) <= (p or q)


ans = []
linea = [15, 33, 35, 48]
linex = [15.1, 33.1, 35.1]

for a1, a2 in combo(linea, 2):
    if all(f(x) for x in linex):
        ans.append(a2 - a1)
print(max(ans))
