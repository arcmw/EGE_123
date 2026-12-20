from math import ceil,log2

for N in range(1,100000):
    L = 257
    i = ceil(log2(N))
    I = ceil(L * i/8)
    if I * 295740 <= 33 * 2**20:
        print(N)

