from itertools import permutations

ans = 0
for val in set(permutations('запись')):
    val = ''.join(val)
    if val[0] != 'ь' and 'аь' not in val and 'иь' not in val:
        ans += 1
print(ans)