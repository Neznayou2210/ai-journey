for num in range(1, 31):
    if num % 15 == 0:          # самое строгое условие — первым!
        print("FizzBuzz")
    elif num % 3 == 0:
        print("Fizz")
    elif num % 5 == 0:
        print("Buzz")
    else:
        print(num)

        