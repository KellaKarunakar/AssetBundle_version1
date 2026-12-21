def reverse_number(number):
    sign = -1 if number < 0 else 1
    reversed_digits = int(str(abs(number))[::-1])
    return sign * reversed_digits


def is_adam_number(number):
    if number < 0:
        return False

    return reverse_number(number * number) == reverse_number(number) ** 2


if __name__ == "__main__":
    try:
        number = int(input("Enter a non-negative integer: "))
        print(f"{number} is an Adam number." if is_adam_number(number) else f"{number} is not an Adam number.")
    except ValueError:
        print("Please enter a valid integer.")
