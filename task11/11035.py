from math import log2, ceil

ans = []
for L in range(1, 1000):
    N = 963 + 10 + 52
    i = ceil(log2(N))
    I = ceil(L * i / 8)
    if 2000 * I <= 693 * 1024:
        ans.append(L)
print(max(ans))