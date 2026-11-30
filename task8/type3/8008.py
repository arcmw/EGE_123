from string import printable as alph
from itertools import product

ans = 0
for val in product(alph[:7], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('4') <= 1 and val[0] in alph[:7:2] and val[-1] not in '012':
            ans += 1
print(ans)