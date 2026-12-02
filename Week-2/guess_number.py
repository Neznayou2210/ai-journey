

# Импорт рандомайзера

import random

# Загадывание числа

secret = random.randint(1, 100)
attempts = 0

print ("Я загадал число от 1 до 100. Угадай")

while True:
    attempts += 1
    answer = int( input ("Введите число: "))
    
    if answer > secret:
        print("Меньше")
    elif answer < secret:
        print ("Больше")
    else:
        print (f"Поздравляю, ты угадал с {attempts} попыток!")
        break