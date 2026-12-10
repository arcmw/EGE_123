print('x y z w')
for x in range(2):
    for y in range(2):
        for z in range(2):
            for w in range(2):
                F = (x or y) and not(y == z) and not w
                # когда F по таблице истинно
                if F:
                    print(x,y,z,w)

                    # когда F по таблице ложно
                    if not F:
                        print(x, y, z, w)

                        # когда F по таблице то истинно, то ложно
                        print(x, y, z, w)