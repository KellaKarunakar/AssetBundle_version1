import sys


def is_prime(number):
    if number < 2:
        return False

    for divisor in range(2, int(number**0.5) + 1):
        if number % divisor == 0:
            return False

    return True


def set_task_value(key, value):
    try:
        dbutils.jobs.taskValues.set(key=key, value=value)
    except NameError:
        pass


def get_cli_number():
    if len(sys.argv) > 1:
        return int(sys.argv[1])
    return int(input("Enter an integer: "))


if __name__ == "__main__":
    try:
        number = get_cli_number()
        print(f"{number} is a prime number." if is_prime(number) else f"{number} is not a prime number.")
        set_task_value("number", str(number))
    except (TypeError, ValueError):
        print("Please enter a valid integer.")
        raise
