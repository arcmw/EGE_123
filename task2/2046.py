from itertools import product, permutations


def f(x, y, z, w):
    return ((not z) and y and x and (not w)) or ((not z) and y and (not x) and (not w)) or (z and y and x and (not w))


for x1, x2, x3, x4, x5, x6, x7 in product([0, 1], repeat=7):
    table = [(x1,1,x2,x3),(x4,0,1,x5),(0,x6,0,x7)]
    if len(set(table)) == len(table):
        for p in permutations('xyzw'):
            if [f(**dict(zip(p,t))) for t in table] == [1,1,1]:
                print(*p, sep=' ')
