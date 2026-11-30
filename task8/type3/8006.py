from string import printable as alph
from itertools import product

ans = 0
for val in product(alph[:8], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('6') == 1:
        for i in alph[1:8:2]:
            val = val.replace(i, '*')
        if '*6' not in val and '6*' not in val:
            ans += 1
print(ans)