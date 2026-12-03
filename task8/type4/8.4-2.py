from itertools import permutations
ans = 0
for val in set(permutations('левиоса')):
    val = ''.join(val)
    if val[0] not in 'еиоа' and val[3] not in 'лвс':
        ans += 1


print(ans)