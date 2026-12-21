import sys


def is_palindrome(number):
    return number >= 0 and str(number) == str(number)[::-1]


def get_number():
    if len(sys.argv) > 1:
        return int(sys.argv[1])
    return int(input("Enter an integer: "))


if __name__ == "__main__":
    try:
        number = get_number()
        print(
            f"{number} is a palindrome number."
            if is_palindrome(number)
            else f"{number} is not a palindrome number."
        )
    except (TypeError, ValueError):
        print("Please enter a valid integer.")
        raise
