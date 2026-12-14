print('x y z w')
for x in range(2):
    for y in range(2):
        for z in range(2):
            for w in range(2):
                F = (w == z) or (not (y <= w)) or (not x)
                if not F:
                    print(x, y, z, w)

#############################################################################

from itertools import product, permutations


def f(x, y, z, w):
    return (x == z) or not (y <= w) or not x


for x1, x2, x3, x4, x5 in product([0, 1], repeat=5):
    table = [(x1, 0, 1, 0),
             (x2, 0, 1, x3),
             (0, x4, x5, 0)]
    if len(set(table)) == len(table):
        for p in permutations('xzyw'):
            if [f(**dict(zip(p, t))) for t in table] == [0, 0, 0]:
                print(*p, sep=' ')
