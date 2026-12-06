from itertools import permutations

ans = 0
for val in set(permutations('парижанка')):
    val = ''.join(val)
    if val.count('аи') + val.count('ии') + val.count('аа') + val.count('иа') == 1:
        ans += 1

print(ans)
