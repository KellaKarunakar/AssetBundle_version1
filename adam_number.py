import sys


def reverse_number(number):
    sign = -1 if number < 0 else 1
    reversed_digits = int(str(abs(number))[::-1])
    return sign * reversed_digits


def is_adam_number(number):
    if number < 0:
        return False

    return reverse_number(number * number) == reverse_number(number) ** 2


def get_task_number():
    try:
        return int(dbutils.jobs.taskValues.get(taskKey="run_prime_number", key="number"))
    except NameError:
        if len(sys.argv) > 1:
            return int(sys.argv[1])
        return int(input("Enter a non-negative integer: "))


def set_task_value(key, value):
    try:
        dbutils.jobs.taskValues.set(key=key, value=value)
    except NameError:
        pass


if __name__ == "__main__":
    try:
        number = get_task_number()
        print(f"{number} is an Adam number." if is_adam_number(number) else f"{number} is not an Adam number.")
        set_task_value("number", str(number))
    except (TypeError, ValueError):
        print("Please enter a valid integer.")
        raise
