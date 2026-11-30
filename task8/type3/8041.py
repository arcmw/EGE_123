from string import printable as alph
from itertools import product

ans = 0
for val in product(alph[:7], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('6') == 1:
        for i in alph[:7]:
            if i + i in val:
                break
        else:
            ans += 1

print(ans)

################################################

from string import printable as alph
from itertools import product

ans = 0
for val in product(alph[:7], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('6') == 1:
        if not any(i + i in val for i in alph[:7]):
            ans += 1

print(ans)

################################################

from string import printable as alph
from itertools import product

ans = 0
for val in product(alph[:7], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('6') == 1:
        for i in range(len(val) - 1):
            if val[i] == val[i + 1]:
                break
        else:
            ans += 1

print(ans)


################################################


from string import printable as alph
from itertools import product

ans = 0
for val in product(alph[:7], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('6') == 1:
        if not any(val[i] == val[i + 1] for i in range(len(val) - 1)):
            ans += 1

print(ans)