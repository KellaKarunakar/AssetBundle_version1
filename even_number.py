import sys


def is_even(number):
    return number % 2 == 0


def get_task_number():
    try:
        return int(dbutils.jobs.taskValues.get(taskKey="run_adam_number", key="number"))
    except NameError:
        if len(sys.argv) > 1:
            return int(sys.argv[1])
        return int(input("Enter an integer: "))


if __name__ == "__main__":
    try:
        number = get_task_number()
        print(f"{number} is an even number." if is_even(number) else f"{number} is not an even number.")
    except (TypeError, ValueError):
        print("Please enter a valid integer.")
        raise
