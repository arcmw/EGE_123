from itertools import product
from string import printable as p

ans = 0
for val in product(p[:7], repeat=7):
    if val[0] not in '0' and val.count('0') + val.count('2') + val.count('6') + val.count('4') == 2:
        ans += 1


print(ans)