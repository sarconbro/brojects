"""Bug Attack: Challenge 6 - Number Checker (term 3, week 6, debugging)."""

# Goal: tell whether a number is positive, negative or zero.
# Bug: the function checked the global variable num (always 0) instead of its
# own parameter, so the result was always "Zero".
# Fix: the conditions now use the parameter number.

num = 0


def number_checker(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"


print(number_checker(5))  # Expected output: Positive
