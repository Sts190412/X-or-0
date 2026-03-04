# Доска для игры
board = [['','',''],
             ['','',''],
             ['','',''],
    ]

# Победные комбинации
win_combinations = [
    # Горизонтали
    [(0,0), (0,1), (0,2)],
    [(1,0), (1,1), (1,2)],
    [(2,0), (2,1), (2,2)],
    # Вертикали
    [(0,0), (1,0), (2,0)],
    [(0,1), (1,1), (2,1)],
    [(0,2), (1,2), (2,2)],
    # Диагонали
    [(0,0), (1,1), (2,2)],
    [(0,2), (1,1), (2,0)]
]

# Функция для генерации поля
def field():
    rais = 0
    for i in board:
        print(" | ".join(i))
        rais+= 1
        if rais == len(board):
            break
        print("---------")

def X_or_0():
    field()
    gamer = 1
    # Сама игра: ходы, условия и проверка победы
    while gamer < 10:
        if gamer % 2 != 0:
            print('Ходит X')
        else:
            print('Ходит 0')
        step = input('Выберите поле в формате 0 0 или напишите End если передумали играть: ')
        if step == 'End':
            print('Игра окончена')
            break
        parts = step.split()
        # Условие для того, что пользователь вводит два числа
        if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            horizontal, vertical = int(parts[0]), int(parts[1])
            # Проверка какой игрок сейчас ходит и корректное ли поле он выбрал
            if gamer % 2 != 0 and 0 <= vertical <= 2 and 0 <= horizontal <= 2 and board[vertical][horizontal] == '':
                board[horizontal][vertical] = 'X'
                # Проверка окончена ли игра
                if is_this_end():
                    break
                gamer += 1
                field()
            # Та же самая проверка, но уже для 0
            elif gamer % 2 == 0 and 0 <= vertical <= 2 and 0 <= horizontal <= 2 and board[vertical][horizontal] == '':
                board[vertical][horizontal] = '0'
                if is_this_end():
                    break
                gamer += 1
                field()
            else:
                print('Клетка уже занята, либо ввыели неверные координаты')
        else:
            print('Вы не ввели числа в верном формате')


# Функция на проверку окончена ли игра
def is_this_end():
    # Проходимся по всем строчкам победных комбинаций и смотрим есть ли там одинаковые символы X и 0
    for combo in win_combinations:
        # Первый кортеж в попедной комбинации
        a = board[combo[0][0]][combo[0][1]]
        # Второй кортеж в попедной комбинации
        b = board[combo[1][0]][combo[1][1]]
        # Третий кортеж в попедной комбинации
        c = board[combo[2][0]][combo[2][1]]
        # Проверка на то, что во всех кортежах на доске один и тот же символ.
        if a == b == c and a != "":
            field()
            print(f'Победа {a}')
            return True
    # Проверка на то, что на доске не осталось пустых полей
    for row in board:
        if "" in row:
            return False
    field()
    print('Ничья!')
    return True

# Запускаем игру)
X_or_0()