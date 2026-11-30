from itertools import product

ans7 = 0
ans6 = 0
ans5 = 0
al = sorted('берск')
for pos, val in enumerate(product(al, repeat=7),start=1):
    val = ''.join(val)
    if val:
        ans7 += 1
for pos, val in enumerate(product(al, repeat=6),start=1):
    val = ''.join(val)
    if val:
        ans6 += 1
for pos, val in enumerate(product(al, repeat=5),start=1):
    val = ''.join(val)
    if val:
        ans5 += 1
print(ans5 + ans6 + ans7)
