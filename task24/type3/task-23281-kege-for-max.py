with open(r'C:\Users\User\PycharmProjects\EGE_123\files\task24\24_23281.txt') as file:
    data = file.readline()

ans = cnt_Y = l = 0
for r in range(len(data)):
    if data[r] == 'Y':
        cnt_Y += 1
    while cnt_Y == 81:
        if data[l] == 'Y':
            cnt_Y -= 1
        l += 1
    if cnt_Y == 80 and data[l:r + 1].count('2025') >= 90:
        ans = max(ans, r - l + 1)
print(ans)