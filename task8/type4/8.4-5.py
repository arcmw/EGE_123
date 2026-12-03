from itertools import permutations
ans = 0
for val in set(permutations('1234567890', r=6)):
    val = ''.join(val)
    if val[0] != '0' and int(val) % 4 == 0:
        for i in '02468':
            val = val.replace(i, '*')
        if '**' not in val:
            ans += 1

print(ans)

