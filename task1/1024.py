from itertools import permutations

gr = 'hb hf ah fe ed dg cg bc ag fb'.split()
mat = '478 38 256 15 34 37 168 127'.split()

print(*range(1,10))
for line in permutations('abcdefgh'):
    if all(str(line.index(i)+1) in mat[line.index(j)] for i, j in gr):
        print(*line)
