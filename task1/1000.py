from itertools import permutations

graph = 'аб бе ед дг гж жв вб жб же жд'.split()
matrix = '47 46 6 12567 467 2345 145'.split()

print(*range(1,10))
for line in permutations('абвгдеж'):
    for i, j in graph:
        if all(str(line.index(i)+1) in matrix[line.index(j)] for i, j in graph):
            print(*line)
            break