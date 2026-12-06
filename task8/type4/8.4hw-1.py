from itertools import permutations

ans = 0
for val in set(permutations("кидала", r=5)):
    val = ''.join(val)
    if 'аа' not in val:
        ans += 1
print(ans)
