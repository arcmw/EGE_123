from itertools import permutations

gr = 'ch cb be eh ah ae ad gd gf df bf '.split()
mat = '567 38 248 367 168 145 14 235'.split()

print(*range(1,10))
for line in permutations('abcdefgh'):
    if all(str(line.index(i)+1) in mat[line.index(j)] for i, j in gr):
        print(*line)
