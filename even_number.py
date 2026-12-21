def is_even(number):
    return number % 2 == 0


if __name__ == "__main__":
    try:
        number = int(input("Enter an integer: "))
        print(f"{number} is an even number." if is_even(number) else f"{number} is not an even number.")
    except ValueError:
        print("Please enter a valid integer.")
