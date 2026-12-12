with open(r'C:\Users\User\PycharmProjects\EGE_123\files\task24\24_391.txt') as file:
    data = file.readline()

data = data.split('ABC')
ans = 10**10
for i in range(len(data) - 108 - 1):
    line = 'ABC' +'ABC'.join(data[i:i + 109]) + 'ABC'
    ans = min(ans, len(line))
print(ans)
