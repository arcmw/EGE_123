with open(r'C:\Users\User\PycharmProjects\EGE_123\files\task26\2607.txt') as file:
    N = int(file.readline())
    forms = [int(i) for i in file]

forms = sorted(forms, reverse=True)
cake = [forms[0]]
for form in forms:
    if cake[-1] - form >= 4:
        cake.append(form)

print(len(cake), cake[-1])

#########################################################################################

with open(r'C:\Users\User\PycharmProjects\EGE_123\files\task26\2607.txt') as file:
    N = int(file.readline())
    forms = [int(i) for i in file]

forms = sorted(forms, reverse=True)

last, cnt = forms[0], 1
for form in forms:
    if last - form >= 4:
        last = form
        cnt += 1

print(len(cake), cake[-1])
