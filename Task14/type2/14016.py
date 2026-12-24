from string import printable as p

for x in p[:15]:
    num = int(f'97968{x}13', 15) + int(f'7{x}213', 15)
    if num % 14 == 0:
        print(num/14)