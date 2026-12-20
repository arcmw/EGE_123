from itertools import product
ans = []
alph = sorted('гранит')
for pos, val in enumerate(product(alph, repeat=6),start=1):
    val = ''.join(val)
    if pos % 2 != 0 and val[0] not in 'аиг' and val.count('а') == 1:
        ans.append(pos)
print(min(ans))

