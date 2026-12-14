from itertools import product, permutations


def f(x, y, z, w):
    return (not x) and y and z and (not w) or ((not x) and y and (not z) and (not w)) or (x and y and z and (not w))


for x1, x2, x3, x4, x5, x6, x7 in product([0, 1], repeat=7):
    tab = [(1, x1, x2, x3), (0, x4, 1, x5), (x6, 0, 0, x7)]
    if len(set(tab)) == len(tab):
        for p in permutations('xyzw'):
            if [f(**dict(zip(p,t))) for t in tab] == [1,1,1]:
                print(*p, sep=' ')
