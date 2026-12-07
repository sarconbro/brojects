"""Functions in depth – built-in functions and boolean functions
(Term 2, week 2).

Boolean functions: classwork with Erik Hölzel, 17.11.2026.
"""





# %% 0 – combine

def combine(my_list):
    return ''.join(my_list)


print(combine(['a', 'b', 'c', 'd', 'e']))


# %% 1 – get_max
# Aufgabe:
# A function called get_max that returns the maximum value in a list of
# numbers.

def get_max(my_list):
    return max(my_list)


print(get_max([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))


# %% 2 – only_unique
# Aufgabe:
# A function called only_unique that gets a list and returns it without
# duplicates.

def only_unique(my_list):
    return list(set(my_list))


print(only_unique([1, 2, 2, 3, 3, 4, 4, 5, 5]))


# %% 3 – starts_with
# Aufgabe:
# A function called starts_with that checks if a string starts with another
# string.

def starts_with(string, prefix):
    # prüft, ob der string mit dem prefix beginnt; gibt True oder False
    # zurück
    return string.startswith(prefix)


print(starts_with('Hello World', 'Hello'))


# %% 4 – factorial
# Aufgabe:
# A function called factorial to calculate the factorial of a number.

def factorial(n):
    # Mathematische Regel: 0! = 1, deshalb die if-Abfrage. Die Fakultät gibt
    # die Möglichkeiten der Anordnung in einer Reihe an, denk an Bücher:
    # zwei Bücher kann man im Regal auf 2! = 2 Arten aufstellen. Bei 0
    # Büchern gibt es nur eine Möglichkeit: ein leeres Regal.
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


print(factorial(5))


# %% 4 – Alternative mit math
# Lazar hat math importiert, das ist keine built-in function – ein bisschen
# geschummelt :D

import math


def factorial(n):
    return math.factorial(n)


print(factorial(5))


# %% 5 – all_equal
# Aufgabe:
# A function called all_equal that checks if all items of a list are
# identical.

def all_equal(my_list):
    # Wenn das Set Länge 1 hat, sind alle Elemente gleich, da ein Set keine
    # doppelten Elemente zulässt. Gibt True oder False zurück.
    return len(set(my_list)) == 1


print(all_equal([1, 1, 1, 1]))
print(all_equal([1, 2, 3, 4]))
print(all_equal(['5, 5, 5, 5']))


# %% 6 – is_all_above_100

def is_all_above_100(numbers):
    for number in numbers:
        if number <= 100:
            return False
    return True


# %% Boolean Functions 1 – contains_dot
# Aufgabe:
# Does the string contain at least one dot (".")?

def contains_dot(string):
    return '.' in string


# %% Boolean Functions 2 – contains_only_dollars
# Aufgabe:
# Does the string contain only dollars ("$")?

def contains_only_dollars(string):
    if '$' not in string:
        return False
    return True


# %% Boolean Functions 3 – is_every_number_between_10_and_20
# Aufgabe:
# Is every number on a list lower than 20 but higher than 10?

def is_every_number_between_10_and_20(numbers):
    for number in numbers:
        if number <= 10 or number >= 20:
            return False
    return True
