score = 0


def room1():
    global score
    print("\n--- Комната 1 ---")
    print("Ты в первой комнате. Здесь стоит старый сундук.")
    print("Загадка: Что можно увидеть с закрытыми глазами?")

    answer = input("Твой ответ: ").lower().strip()

    if answer == "сон" or answer == "мечту":
        print("Правильно!")
        score+=1
    else:
        print("Неправильно! Правильный ответ: сон")

    choose_room()


def room2():
    global score
    print("\n--- Комната 2 ---")
    print("Ты во второй комнате. Здесь висит странная картина.")
    print("Загадка: Что не имеет длины, глубины, ширины, но может быть измерено?")

    answer = input("Твой ответ: ").lower().strip()

    if answer == "время" or answer == "температура":
        print("Верно!")
        score+=1
    else:
        print("Не угадал! Правильный ответ: время")

    choose_room()


def room3():
    global score
    print("\n--- Комната 3 ---")
    print("Ты в третьей комнате. Здесь только зеркало на стене.")
    print("Загадка: У чего нет рта, но говорит?")

    answer = input("Твой ответ: ").lower().strip()

    if answer == "книга" or answer == "радио":
        print("Правильно!")
        score += 1
    else:
        print("Нет! Правильный ответ: книга")

    choose_room()


def boss_room():
    global score
    print("\n КОМНАТА БОССА ")
    print("Ты входишь в темный зал. Перед тобой огромный дракон!")
    print("Дракон: 'Смертный! Ответь на мою загадку или сгоришь!'")
    print("\nЗАГАДКА БОССА:")
    print("Что можно сломать, даже не прикасаясь?")

    answer = input("Твой ответ: ").lower().strip()

    if answer == "сердце" or answer == "обещание" or answer == "слово":
        print("\n Дракон: 'Ты мудр! Проходи!' ")
        print("Ты победил босса и получил 5 очков!")
        score += 5
        choose_room()
    else:
        print("\n Дракон выдыхает огонь! Ты проиграл! ")
        print("Игра окончена!")

def choose_room():
    print("\nКуда идем?")
    print("1 - Комната 1")
    print("2 - Комната 2")
    print("3 - Комната 3")
    print("0 - Выйти из игры")

    choice = input("Выбери номер: ")

    if choice == "1":
        room1()
    elif choice == "2":
        room2()
    elif choice == "3":
        room3()
    elif choice == "0":
        print("\nИгра окончена!")
        return
    else:
        print("Неправильный выбор, попробуй снова")
        choose_room()



print("=== Текстовый квест ===")
print("Проходи по комнатам и отгадывай загадки!")
choose_room()
