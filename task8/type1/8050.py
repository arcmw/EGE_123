from itertools import product

ans  = []
a = sorted('апрель')

for pos, val in enumerate(product(a, repeat=6), start=1):
    val = ''.join(val)
    if pos % 2 != 0 and val[0] not in 'ал' and val.count('п') >= 2:
        ans.append(pos)
print(min(ans))