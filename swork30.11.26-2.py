from itertools import product

ans = 0
alph =  sorted('моль')
for pos,val in enumerate(product(alph,repeat=5), start=1):
    val = ''.join(val)
    if 'оь' not in val and 'ьь' not in val and 'ь' not in val[0]:
        ans += 1
    elif 'ь' not in val:
        ans += 1
print(ans)
