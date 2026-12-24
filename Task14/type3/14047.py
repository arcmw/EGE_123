ans = []
for x in range(1, 2401):
    num = 7 * 9 ** 210 + 6 * 9 ** 110 - x
    res = ''
    while num:
        res += str(num % 9)
        num //= 9

    if res.count('0') == 100:
        ans.append(x)
print(max(ans))