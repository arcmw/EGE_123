from string import printable as p


def convert(num, sys):
    res = ''
    while num:
        res += p[num % sys]
        num //= sys
    return res[::-1] if res else '0'


ans = []
for N in range(1, 1000):
    R = convert(N, 3)
    if N % 3 == 0:
        R = '1' + R + '02'
    else:
        R = R + convert(N % 3 * 4, 3)
    R = int(R,3)
    if R < 199:
        ans.append(N)
print(max(ans))