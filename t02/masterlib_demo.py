"""Scratchpad: using masterlib, datetime, statistics, plus drafts
(Term 2).

Drafts at the end are unfinished and do not run as is.
"""


#import math





# %% masterlib und random

import random
import masterlib


def main():
    print("Welcome to my random number generator!")
    print(random.randint(0, 9))


if __name__ == '__main__':
    main()

print(masterlib.sum_of_digits(11111111111111111111111))

print(masterlib.sum_of_nums(1,2,3,4))


# %% datetime

import datetime as dt

print(dt.date.today())
print(dt.datetime.now())


lee_birthdate = dt.datetime(2001, 7, 4)
d_since_birth = dt.datetime.now() - lee_birthdate
print(d_since_birth.days)

#calc = math.factorial(8)
#print(calc)


# %% Median

from statistics import median

grades = [50, 20, 35, 40, 100, 5, 85, 75, 12, 10, 5, 3, 100]

median(grades)
print(median(grades))


def find_median(grades):
    sorted_grades = sorted(grades)
    if len(sorted_grades) % 2 == 1:
        return sorted_grades[len(sorted_grades) // 2]
    else:
        return sorted_grades[len(sorted_grades) // 2 - 1]


print(find_median(grades))


# %% Lee: Wochentag und Stunden

import datetime as dt

lee_birthdate = dt.datetime(2001, 7, 4)
print(lee_birthdate.strftime('%A'))

lee_birthdate = dt.datetime(2001, 7, 4, 14, 30)
timedelta = dt.datetime.now() - lee_birthdate
print(f'{timedelta.seconds / 60} hours since Lee was born.')


# %% add und append

def add(a,b):
    total = a+b
    return total


my_var = 11
print(add(my_var,3))

my_list = [1,2,3,4,5,6,7,8,9,10]
print(my_list)
print(my_list.append(99))
print(my_list)


# %% Entwurf: Employee check (unfertig)
# Fertige Version: live_sessions/261118_nenad_employee_check.py

# def check_if_fired(name, salary, performance, thresh=0.5)


def get_employee_name():
    name = input("What's your name?")
    return name


def greet_employee(name):
    print(f'Hey {name}, welcome this stay-hired or get-fired simulator!')


def  get_employee_salary():
    salary = int(input('What is your salary?'))
    return employee_salary


def hr_analysis():
    employee_name = get_employee_name()
    greet_employee(employee_name)
    employee_salary = get_employee_salary(employee_name)
    print(f'{employee_name} has a salary of {employee_salary} €')
    return employee_name, employee_salary


def hr_decision(employee_name, employee_salary, treshold_score):
    if performance < tresh:
        print(f"Hey {employee_name}, your ass is fired. Bye.")
    else:
        print(f"Close call, {employee_name}, your salary of {employee_salary} is low enough to make up for your subpar performance, so we'll fire you another day.")


def main():
    employee_name, salary = hr_analysis()
    performance_score = float(input("Whats the performance score?"))
    treshold_score = 0,5
    hr_decision(employee_name, employee_salary, performance_score, treshold_score)


main()


# %% Entwurf: Greeting adjective game (unfertig)

def main():
    name = input("wie heißt duuu?").lower()
    tag = input("was ist heute für ein tag?").lower()
    adjektiv = input(f"guten morgen,{name}. wie du weißt, fängt {tag()} fängt mit {tag[0]} an: sag mir dein lieblingsadjektiv, das mit {tag[0]} anfängt:").lower()
    if adjektiv[0] != tag[0]:
            input(f"ne ne ne, so nicht - das versuchst du nochmal! mit {tag[0]} soll dir anfagen:")
    else:
            print(f"ich wünsche dir, liebe {name}, einen wunderschönen {adjektiv} {tag}! Byeeee")


main()


# %% Fragment: Dashboard (Funktionen fehlen)

def dashboard(user):
    print('== DASHBOARD ==')
    print(f"Welcome, {user['username']}!")
    print(f"Balance: ${user['balance']:.2f}")


def main():
    init_database()
    seed_demo_data()
    print('CodeStra Demo Application')
    print('Demo account: demo / demo123')
    user = login_screen()
    if not user:
        print('Login failed.')
        return
    dashboard(user)


if __name__ == '__main__':
    main()
