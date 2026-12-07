"""Tuples – packing, unpacking, swapping, return values (Term 2, week 4)."""


# %% 2.2 – Tuple Packing
# Aufgabe:
# Create a tuple called practice that has four elements: 'y', 'h', 'z', and
# 'x'.

practice = 'y', 'h', 'z', 'x'


# %% 2.3 – Tuple Packing: neighbours
# Aufgabe:
# Change the following function neighbours so that it returns a tuple
# instead of a list. Don't use parentheses!

def neighbours(num):
    return num - 1, num + 1


result = neighbours(10)
print(result)
print(type(result))


# %% 3.1 – Tuple Unpacking
# Aufgabe:
# Try to make the print function work without changing it.

product_name, product_price = ("Coke bottle", 2.2)  # Tuple for name, price
print(f"Hey! In order to buy the product {product_name} you would need to "
      f"pay {product_price}$ which is {product_price*100} cents")


# %% 4.1 – Swapping values
# Aufgabe:
# Swap the variables so the values fit the names of the variables. Use only
# tuple swapping and not hardcoding!

first = "2"
second = "3"
third = "1"

first, second, third = third, first, second

print(first, second, third)


# %% 5.1 – Tuples as Return Values
# Aufgabe:
# Define a function called information that takes as input, the variables
# name, birth_year, fav_color, and hometown. It should return a tuple of
# these variables in this order.

def information(name, birth_year, fav_color, hometown):
    return name, birth_year, fav_color, hometown


# %% 7.1 – Chapter Assessment
# Aufgabe:
# With only one line of code, assign the variables city, country, and year
# to the values of the tuple olymp.

olymp = ('Rio', 'Brazil', 2016)

city, country, year = olymp


# %% 7.2 – Chapter Assessment
# Aufgabe:
# Fill in the left side of line 7 so that the following code runs without
# error.

def circle_info(r):
    """Return (circumference, area) of a circle of radius r."""
    c = 2 * 3.14159 * r
    a = 3.14159 * r * r
    return c, a


circ, area = circle_info(10)
print("area is " + str(area))
print("circumference is " + str(circ))


# %% 7.3 – Chapter Assessment: date_split
# Aufgabe:
# Define a function called date_split that receives one parameter: a date
# string in the format "DD-MM-YYYY" (f.e. "24-05-1986"). The function should
# then return a tuple with 3 elements - day, month, year, all as strings.

def date_split(date):
    day, month, year = date.split('-')
    return day, month, year


print(date_split('24-05-1986'))


# %% 7.4 – Chapter Assessment: date_split als ints
# Aufgabe:
# Update the function date_split from previous exercise, so it returns all
# values as ints.

def date_split(date):
    day, month, year = map(int, date.split('-'))
    return day, month, year


print(date_split('24-05-1986'))


# %% 7.4 – Alternative mit List Comprehension

def date_split(date):
    day, month, year = [int(element) for element in date.split('-')]
    return day, month, year


print(date_split('24-05-1986'))
