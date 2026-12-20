from string import printable as p
from itertools import product

ans = 0
for val in product(p[:12],repeat=5):
    val =''.join(val)
    if val[0] != '0' and val.count('7') == 1:
        for i in p[9:12]:
            val =  val.replace(i, '*')
        if val.count('*') <= 3:
            ans += 1
print(ans)
