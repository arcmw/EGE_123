from itertools import product

alph = sorted('планер')
for pos, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if pos % 2 != 0 and val.count('п') == 0 and val.count('р') == 0 and val.count('а') == 2 and val.count('н') == 1:
       print(pos)