from itertools import permutations

ans = 0
for val in set(permutations('пробник')):
    val = ''.join(val)
    if val[0] in 'прбнк' and val[-1] in 'прбнк':
        for i in 'ои':
            val = val.replace(i, '*')
        if '**' not in val:
            ans += 1

print(ans)