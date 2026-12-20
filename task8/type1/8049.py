from itertools import product

alp = sorted('символ')
for pos, val in enumerate(product(alp, repeat=5), start=1):
    val = ''.join(val)
    if pos % 2 != 0 and val[0] not in 'ос' and val.count('в') == 1 and val.count('с') <= 1:
        print(pos)

