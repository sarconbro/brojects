"""Exceptions – try/except, finally, raising exceptions (Term 3, week 1)."""





# %% Harvard-Video: get_int (Endergebnis)

def main():
    x = get_int('What\'s x?')
    print(f'x is {x}')


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass


main()


# %% Try/except – IndexError abfangen

try:
    items = ['a', 'b']
    third = items[2]
    print('This won\'t print')
except IndexError:
    print('got an error but we caught it!')


# %% Try/except – Printing exception information

try:
    items = ['a', 'b']
    third = items[2]
    print('This won\'t print')
except IndexError:
    pass


# %% Try/except – Catching all exception types

try:
    items = ['a', 'b']
    third = items[2]
except Exception:
    print('got an error but we caught it!')


# %% Try/except – Handling multiple types

try:
    user_input = int(input('Enter your age:'))
    new_var = user_input + 'string'
except ValueError:
    print('ValueError! Maybe you typed a string instead of a number?')


# %% Try/except – Handling multiple types mit Exception as e
    user_input = int(input('Enter your age:'))
    new_var = user_input + 'string'
except ValueError:
    print('ValueError! Maybe you typed a string instead of a number?')
except Exception as e:
    print(f'got an error but we caught it: {e}')


# %% Try/except 1 – KeyError
# Aufgabe:
# Below, we have provided code that does not run. Please fix the try/except
# clause so the code runs without errors, but don’t use the general exception
# object here! If the program reached line 10, it means you saved it from
# crashing!

dict_students = {485: "Geroge Stan",
                 159: "Jan Inno",
                 867: "Harry Alli",
                 787: "Anne Son"
                 }
try:
    print(dict_students["Harry"])
except KeyError:
    print("Error getting student's name")
    program_survived = True  # If True, it means we didn't crash!


# %% Try/except 2 – Exception ausgeben
# Aufgabe:
# Run the code below and add a try/except clause to catch the Exception that is
# being thrown. In the except statement, take the exception variable and print
# it to the screen to show information.

dict_students = {
    485: "Geroge Stan",
    159: "Jan Inno",
    867: "Harry Alli",
    787: "Anne Son",
}
try:
    dict_students.append(852)
except AttributeError as e:
    print(f"Got an AttributeError, you cant do that bitch: {e}")

program_survived = True


# %% Try/except 3 – KeyError und ValueError
# Aufgabe:
# In the code below, we ask the user to type an ID number of a student. Use
# exception handling to take care of 2 cases:
# a) The user enters a non existing key
# b) The user enters a string instead of a number.

dict_students = {
    485: "Geroge Stan",
    159: "Jan Inno",
    867: "Harry Alli",
    787: "Anne Son",
}
try:
    student_id = int(input("Please enter a student ID:"))
    print(dict_students[student_id])
except KeyError:
    print("Girl there is no student ID like that")
except ValueError:
    print("You might wanna try that with a number, not a string, duh")

program_survived = True


# %% Finally 1 – crashes_half_of_the_time
# Aufgabe:
# The following function crashed about half of the times it is executed.
# Update the main function so that is calls the function, but doesn’t crash.
# After that, print “Finished” in all cases (using finally).
#
# Note: change only the logic in the main function.

import random


def crashes_half_of_the_time():
    # Could be zero or one, so will be True half of the times
    if random.randrange(2):
        "cat" + 2


def main():
    try:
        crashes_half_of_the_time()
    except Exception:
        pass
    finally:
        print('Finished')


if __name__ == "__main__":
    main()


# %% Finally 2 – Cleaning up
# Aufgabe:
# The following code throws exceptions everywhere. Even the code in the except
# does. Add a print statement that will always get executed with the output
# “Cleaning up…”.

try:
    crazy_thing_to_do = 20 / 0
except ZeroDivisionError:
    print("Error dividing by zero!")
    # oops_i_did_it_again = 5 / 0
except Exception:
    pass
finally:
    print('Cleaning up…')


# %% Exception don'ts (Beispiel aus dem Kurs)

def connect_to_db():
    """ Connect to the database.
    Return the DB object, or None in case of an error. """

    try:
        # Connect to databse
        db = get_database_object()
        return db
    except Exception as e:
        print(f"Error connecting to database: {e}")
    return None  # reach here in case of exception


def notify_students(db):
    """ Notify the students about their grades.
    Assume DB is a connect database object. """

    # Means that the database is connected!
    students = db.get_users_from_course()
    students_full_details = get_full_details(students)
    students_full_grades = get_final_grades(students)

    # Contact each student via email to notify them
    students_with_email = communications.get_emails(students)
    for student in students_with_email:
        communications.notify(student)


def main():
    """ Connects to the DB and notifies the students their grades. """
    db = connect_to_db()
    if db is not None:
        notify_students()
    else:
        print("Not connected, nothing to do here!")


# %% Listener loop with exceptions 1 – swimmers
# Aufgabe:
# Below, we have provided code that uses the listener pattern, but it could
# crash given the wrong name. Without using a if name in swimmers condition
# (which we normally would here), try to make this program crash-proof.

swimmers = {
    "Manuel": 4,
    "Lochte": 12,
    "Adrian": 7,
    "Ledecky": 5,
    "Dirado": 4,
    "Phelps": 23,
}


def get_swimmer_name():
    while True:
        try:
            name = input("Please enter a swimmer name: ")
            swimmers[name]
            return name
        except KeyError as e:
            print(f"No swimmer named '{name}' found. Error: {e}")


name = get_swimmer_name()
print(f"{name} has {swimmers[name]} medals!")


# %% Raising exceptions – average (Beispiel)

def average(nums):
    if not type(nums) is list:
        raise TypeError("Given parameter is not a list!")
    if len(nums) == 0:
        raise ValueError("Can't calcaulate average of an empty list!")
    return sum(nums) / len(nums)


try:
    print(average("cat"))
except ValueError as e:
    print(e)
except TypeError as e:
    print(e)


# %% Raising exceptions 1 – is_substring
# Aufgabe:
# The following function returns True if small is a substring of big. Make it
# throw an Exception when one of the strings is empty. The exception text
# should be Error! empty string found.

def is_substring(small, big):
    if len(small) == 0 or len(big) == 0:
        raise ValueError('Error! empty string found')
    return small in big


try:
    print(is_substring("", "hey"))
    print(is_substring("h", "hey"))
except Exception as e:
    print(e)


# %% Raising exceptions 2 – make_capital
# Aufgabe:
# The following function converts a given text to Capital case. Change the
# function so that it raises an error when given a parameter that is not of
# type str. The error text should be Error, wrong type sent!.

def make_capital(text):
    if type(text) is not str:
        raise TypeError('Error, wrong type sent!')
    return text[0].upper() + text[1:].lower()


try:
    print(make_capital("george"))
    print(make_capital("geORGE"))
    print(make_capital(12))
except Exception as e:
    print(e)


# %% Chapter assessment 1 – pass
# Aufgabe:
# This program is causing an exception to be raised, however there is a problem
# with the try-except syntax. Place a pass keyword so that program doesn’t
# throw an error.

nums = [1, 3, 5]
try:
    nums.get()
except:
    pass

program_survived = True


# %% Chapter assessment 2 – average
# Aufgabe:
# The function average may raise an unhandled exception. Change the main
# function, so that you are protected from unexpected termination. If the
# function has raised an error, print “Error!” to the screen.

def average(numbers):
    return sum(numbers) / len(numbers)


def main():
    try:
        print(average([60, 100, 86, 100]))
        print(average([]))
    except Exception:
        print("Error!")


if __name__ == "__main__":
    main()


# %% Chapter assessment 3 – is_prime
# Aufgabe:
# The following function checks if a number is prime. For example, if we pass
# the number 8 we will get False as a return value. But it also returns False
# for float numbers like 4.5, which doesn’t make sense! Fix the function so
# that it raises a TypeError object when the parameter is non-int. Catch the
# exception in the main function and print "Error!"

import math


def is_prime(number):
    if not isinstance(number, int):
        raise TypeError("Error!")
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            return False
    return True


def main():
    try:
        print(is_prime(8))
        print(is_prime(4.5))
    except TypeError as e:
        print(e)


if __name__ == "__main__":
    main()


# %% Chapter assessment 4 – which_day
# Aufgabe:
# The function which_day gets 3 parameters - day, month, and year - and returns
# the day of the week of the given date. However, it may raise an exception
# when given invalid input.
# Try to protect your code from terminating. If the user entered invalid input,
# print “Error!”.
#
# Note: an invalid input, in this case, could be a number like 40 for a month,
# or something that is not a number.

import datetime


def which_day(day, month, year):
    date_obj = datetime.date(year, month, day)
    return date_obj.strftime("%A")


try:
    day = int(input("Enter day: "))
    month = int(input("Enter month: "))
    year = int(input("Enter year: "))
    print(which_day(day, month, year))
except Exception:
    print("Error!")

program_survived = True


# %% Chapter assessment 5 – which_day mit while (noch nicht umgesetzt)
# Aufgabe:
# Change the program for last exercise so that it will keep asking for user
# input until the user has entered values that do not cause an exception to be
# raised by the function which_day. Hint: Use a while loop here.

import datetime


def which_day(day, month, year):
    date_obj = datetime.date(year, month, day)
    return date_obj.strftime("%A")


try:
    day = int(input("Enter day: "))
    month = int(input("Enter month: "))
    year = int(input("Enter year: "))
    print(which_day(day, month, year))
except Exception:
    print("Error!")

program_survived = True


# %% Chapter assessment 6 – safe_which_day
# Aufgabe:
# Let’s try another approach for using the function which_day. Create a wrapper
# function called safe_which_day that calls which_day and handles any exception
# thrown by it. If exception was raised, the safe function will just return an
# empty string.

import datetime


def which_day(day, month, year):
    date_obj = datetime.date(year, month, day)
    return date_obj.strftime('%A')


def safe_which_day(day, month, year):
    try:
        return which_day(day, month, year)
    except Exception:
        return ''


print(safe_which_day(31, 31, 2000))

program_survived = True
