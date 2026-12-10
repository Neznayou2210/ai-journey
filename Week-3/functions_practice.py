def greet (name):
    print (f"Привет, {name}")
greet ("Torex")


def calculate_area(leinght, width):
    return leinght * width
result = calculate_area(3, 7)
print(result)


def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False
print(is_even(32))  # True
print(is_even(7))   # False


def get_max(a, b):
    return max(a, b)
final = get_max(22, 12)
print (final)