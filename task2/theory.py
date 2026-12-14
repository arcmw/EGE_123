 # Порядок выполнения операций в алгебре логики
# 1. Отрицание / Инверсия (¬A, (not A))
# 2. Логическое умножение / Конъюнкция (A∧B, A∙B, A and B)
# 3. Логическое сложение / Дизъюнкция (A∨B, A+B, A or B)
# 4. Следование / Импликация (A→B, A <= B)
# 5. Тождество / Эквивалентность (A≡B, A == B)

# Исключающее или / XOR (A ⊕ B, A ^ B)

# Порядок выполнения операций в Python
# 1. ()
# 2. **
# 3. *, /, //, %
# 4. +, -
# 5. in, not in
# 6. ==, !=, >, >=, <, <=
# 7. ^
# 8. not
# 9. and
# 10. or

#метод ручного анализа

print('x y z w')
for x in range(2):
    for y in range(2):
        for z in range(2):
            for w in range(2):
                F = (x or y) and not(y == z) and not w
                # когда F по таблице истинно
                if F:
                    print(x,y,z,w)

                    # когда F по таблице ложно
                    if not F:
                        print(x, y, z, w)

                        # когда F по таблице то истинно, то ложно
                        print(x, y, z, w)


#########################################################################
#args - arguments

def f(name, age):
    return f'{name} is {age} years old'

data = ['golda',67]

print(f(*data))

# kwargs - keyword arguments

data_key = {'age': 52, 'name': 'kega'}
print(f(**data_key))