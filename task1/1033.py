from itertools import permutations

gr = 'bd bc de be ch eh dg hf gf af ag'.split()
mat = '234 157 147 138 268 58 23 456'.split()

print(*range(1,10))
for line in permutations('abcdefgh'):
    if all(str(line.index(i)+1) in mat[line.index(j)] for i, j in gr):
        print(*line)
