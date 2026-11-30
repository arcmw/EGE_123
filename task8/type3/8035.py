from string import printable as alph
from itertools import product

ans = 0
for val in product(alph[:9], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('0') == 1:
        for i in alph[1:8:2]:
            val = val.replace(i, '*')
        if '*0' not in val and '0*' not in val:
            ans += 1
print(ans)