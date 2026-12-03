from itertools import permutations

ans = 0
for val in set(permutations('хочу сотку')):
    val = ''.join(val)
    if val[0] != 'у' and ' у' not in val and val[0] != ' ' and val[-1] != ' ':
        ans += 1
print(ans - 1)