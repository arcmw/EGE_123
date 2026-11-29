from itertools import product

ans  = []
a = sorted('СОЛНЦЕ')

for pos, val in enumerate(product(a, repeat=6), start=1):
    val = ''.join(val)
    if pos % 2 != 0 and val[0] not in 'ЦН' and val.count('Ц') == 1 and val.count('Н') == 1:
        ans.append(pos)
print(max(ans))