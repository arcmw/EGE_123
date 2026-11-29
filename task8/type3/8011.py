from itertools import product
from string import printable as pr

ans = 0

for val in product(pr[:7],repeat=6):
    val = ''.join(val)
    if val[0] not in '0' and val.count('6') == 1:
        for i in pr[:7:2]:
            val = val.replace(i, '*')
        for i in pr[1:7:2]:
            val = val.replace(i, '!')
        if '**' not in val and '!!' not in val:
            ans += 1
print(ans)
