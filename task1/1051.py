from itertools import permutations

gr = 'ba bh ae hf eg ec gc fg cd fd ah'.split()
ma = '567 348 278 27 168 15 134 235'.split()

print(*range(1,10))
for line in permutations('abcdefgh'):
    if all(str(line.index(i)+1) in ma[line.index(j)] for i, j in gr):
        print(*line)
