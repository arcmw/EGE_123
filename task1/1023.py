from itertools import permutations

gr = 'af ae eh ed fd fc db cg hb bg hg'.split()
mat = '367 568 18 58 247 127 156 234'.split()

print(*range(1,10))
for line in permutations('abcdefgh'):
    if all(str(line.index(i)+1) in mat[line.index(j)] for i, j in gr):
        print(*line)