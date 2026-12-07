from itertools import product

ans = 0
alph = sorted('цветок')
for pos, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if pos % 2 != 0 and val.count('в') == 0 and val.count('к') == 0  and val.count('е') == 0 and val.count('т') == 2 and val.count('ц') == 1:
        ans += 1
print(ans)
