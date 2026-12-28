with open(r'C:\Users\User\PycharmProjects\EGE_123\files\task26\2603.txt') as file:
    N, S = map(int, file.readline().split())
    candidates = []
    for i in file:
        ID, b1, b2, b3, bs = map(int, i.split())
        candidates.append([b1 + b2 + b3, bs, ID])

candidates = sorted(candidates, key=lambda x: (-x[0], -x[1], x[2]))
id_passed = 0
half = candidates[:S][-1][0]
for candidate in candidates[:S][::-1]:
    if candidate[0] > half:
        id_passed = candidate[2]
        break

print(id_passed)

cnt_half = 0
for candidate in candidates:
    if candidate[0] == half:
        cnt_half += 1

print(cnt_half)