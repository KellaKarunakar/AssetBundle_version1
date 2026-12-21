def is_prime(number):
    if number < 2:
        return False

    for divisor in range(2, int(number**0.5) + 1):
        if number % divisor == 0:
            return False

    return True


if __name__ == "__main__":
    try:
        number = int(input("Enter an integer: "))
        print(f"{number} is a prime number." if is_prime(number) else f"{number} is not a prime number.")
    except ValueError:
        print("Please enter a valid integer.")
