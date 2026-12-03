from math import log2, ceil
ans = []
for L in range(1,10000):
    N = 27+10
    i = ceil(log2(N))
    I = (L * i/8)
    if I * 3548 > 12 * 1024:
        ans.append(L)
print(min(ans))