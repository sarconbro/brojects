"""Password checker – live session 03.12.2026 (Term 2).

Instructor: Janu Lingeswaran
https://app.masterschool.com/campus/notion/fcc3a2aa492b481db350ee4597f341a9
"""

MIN_LENGTH = 8
SYMBOLS = '!@#$%'
MIN_DIGITS = 2


def valid_length(password_to_check):
    """Return True if password is long enough."""
    return len(password_to_check) >= MIN_LENGTH


def valid_symbol(password_to_check):
    """Return True if password has a symbol."""
    has_symbol = False
    for char in password_to_check:
        if char in SYMBOLS:
            has_symbol = True
    return has_symbol


def valid_digits(password_to_check):
    """Return True if password has enough digits."""
    has_enough_digits = False
    digits_in_password_to_check = 0
    for char in password_to_check:
        if char.isdigit():
            digits_in_password_to_check += 1
            if digits_in_password_to_check >= MIN_DIGITS:
                has_enough_digits = True
                break
    return has_enough_digits


def password_strength_checker(password_to_check):
    """Return True if password is strong enough."""
    is_strong = (valid_length(password_to_check)
                 and valid_symbol(password_to_check)
                 and valid_digits(password_to_check))
    return is_strong


def print_password_strength_checker(is_strong):
    """Print whether password is strong enough or not."""
    if is_strong:
        print('Nice password bro')
    else:
        print('Nuh-uh')


def main():
    """Get and check if password strong enough."""
    password_to_check = input('Please choose password: ')
    is_strong = password_strength_checker(password_to_check)
    print_password_strength_checker(is_strong)


if __name__ == "__main__":
    main()
