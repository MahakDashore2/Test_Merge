# practice_code.py
# Simple Python program with multiple functions

def greet_user(name):
    print("Hello,", name)
    print("Welcome to the Python practice program!")


def add_numbers(a, b):
    result = a + b
    return result


def subtract_numbers(a, b):
    result = a - b
    return result


def multiply_numbers(a, b):
    result = a * b
    return result


def divide_numbers(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False


def find_max(numbers):
    max_value = numbers[0]
    for num in numbers:
        if num > max_value:
            max_value = num
    return max_value


def find_min(numbers):
    min_value = numbers[0]
    for num in numbers:
        if num < min_value:
            min_value = num
    return min_value


def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)


def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count


def reverse_string(text):
    return text[::-1]


def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def print_numbers(limit):
    for i in range(1, limit + 1):
        print(i)


def main():
    greet_user("Student")

    print("Add:", add_numbers(5, 3))
    print("Subtract:", subtract_numbers(10, 4))
    print("Multiply:", multiply_numbers(6, 2))
    print("Divide:", divide_numbers(8, 2))

    numbers = [5, 8, 2, 10, 3]
    print("Max:", find_max(numbers))
    print("Min:", find_min(numbers))
    print("Average:", calculate_average(numbers))

    print("Is 4 even?", is_even(4))

    text = "Hello World"
    print("Vowel count:", count_vowels(text))
    print("Reverse:", reverse_string(text))

    print("Factorial of 5:", factorial(5))

    print("Numbers up to 5:")
    print_numbers(5)


if __name__ == "__main__":
    main()