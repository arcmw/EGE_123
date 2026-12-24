from itertools import combinations as combo, combinations


def f(x):
    b = 18 <= x <= 52
    c = 16 <= x <= 41
    a = a1 <= x <= a2
    return ((b <= a) and ((not c) or a))


linea = [16, 18, 41, 52]
linex = [16.1, 18.1, 41.1]
ans = []
for a1,a2 in combo(linea, 2):
    if all(f(x) for x in linex):
        ans.append(a2-a1)
print(min(ans))
