from itertools import product
from string import printable as pr

ans = 0

for val in product(pr[:7],repeat=5):
    val = ''.join(val)
    if val[0] not in '0' and val.count('0') == 1 and val.count('1') <= 2:
        ans += 1
print(ans)
