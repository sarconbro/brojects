"""Big problems, small problems – live session 03.12.2026 (Term 2).

Instructor: Janu Lingeswaran
Breaking a password check into small functions.
https://app.masterschool.com/campus/notion/fcc3a2aa492b481db350ee4597f341a9
"""


# %% Janu Lingeswaran – Skizze: main() zuerst, Hilfsfunktionen danach

def main():
    password = get_password()

    has_length = has_valid_length(password)
    has_symbol = has_min_one_symbol(password)
    has_digits = has_enough_digits(password)

    if has_length and has_symbol and has_digits:
        print("Strong password!")
    else:
        print("It is not a strong password.")


# %% Alexander Pohlmann – vollständige Lösung

SYMBOLS = "!@#$%"


def get_user_password():
    return input("Enter your password: ")


def is_long_enough(password):
    return len(password) >= 8


def has_symbol(password):
    for char in password:
        if char in SYMBOLS:
            return True
    return False


def has_two_digits(password):
    count = 0
    for char in password:
        if char.isdigit():
            count += 1
    return count >= 2


def check_password(password):
    return (is_long_enough(password) and has_symbol(password)
            and has_two_digits(password))


def post_password_check(is_valid):
    if is_valid:
        print("Strong password!")
    else:
        print("Not a strong password.")


def main():
    user_password = get_user_password()
    is_valid = check_password(user_password)
    post_password_check(is_valid)


if __name__ == '__main__':
    main()
