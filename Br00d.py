secret = 187
for z in range (3):
    guess = int(input("Выбери число от 1 до 187: "))
    if guess == secret:
        print('Молодец')
        break
    else:
        print('Ещё')