from itertools import product
from string import printable as p

ans = 0
for val in product(p[:2], repeat=16):
    val = ''.join(val)
    if  val[0] not in '0' and val.count('1') % 3 == 0:
        ans += 1
print(ans)