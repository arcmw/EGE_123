from math import log2, ceil


L = 105
N = 10 + 1500
i = ceil(log2(N))
I = ceil(L * i/8)
print(ceil(I * 16384/1024))

