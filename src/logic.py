import random

def generate_number(min_value: int, max_value: int):
    return random.randint(min_value, max_value)


def check_guess(user_guess: int, actual_number: int, counter: int):
    counter += 1

    if user_guess > actual_number:
        return {
            "message": f"{user_guess} is greater than the value",
            "counter": counter,
            "status": "high"
        }

    elif user_guess < actual_number:
        return  {
            "message": f"{user_guess} is less than the value",
            "counter": counter,
            "status": "low"
        }

    else:
        return {
            "message": f"{user_guess} is correct 🎉",
            "counter": counter,
            "status": "correct"
        }
