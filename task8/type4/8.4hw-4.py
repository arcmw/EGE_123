from itertools import product

ans = []
a = sorted('бмнрю')
for pos, val in enumerate(product(a, repeat=6), start=1):
    val = ''.join(val)
    if 'м' not in val[0] and val.count('р') >= 2 and 'ю' not in val and pos % 2 == 1:
        ans.append(pos)
print(max(ans))