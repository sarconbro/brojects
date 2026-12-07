"""Functions in depth – keyword and optional parameters (Term 2, week 1)."""


# %% 1 – Keyword Parameters

def final_price(price, vat):
    final = price + price * (vat / 100)
    return final


print(final_price(price=100, vat=17))
print(final_price(vat=17, price=100))  # The order doesn't matter!

# final_price(price=100, 17)
# SyntaxError – wenn man ein keyword argument genutzt hat, muss man auch
# für die folgenden Argumente keyword arguments nutzen.


# %% 2 – Mixing optional and Keyword Parameters <3

def final_price(price, vat=17):
    final = price + price * (vat / 100)
    print(final)


final_price(100, vat=25)
final_price(price=100)
final_price(100, 17)
final_price(price=100, vat=25)
final_price(100)
final_price(100, 25)
final_price(100, vat=25)


# %% Check your understanding – func-5-5
# Aufgabe:
# What value will be printed for z?
#
# A. 2
# B. 3
# C. 5
# D. 7 X
# E. Runtime error since not enough values are passed in the call to f

def f(x, y=3, z=7):
    print("x, y, z are:", x, y, z)


f(2, 5)


# %% Check your understanding – func-6-6
# Aufgabe:
# What value will be printed for y?
#
# A. 2
# B. 3 X
# C. 5
# D. 10
# E. Runtime error since no value is provided for y, which comes before z

def f(x, y=3, z=7):
    print("x, y, z are:", x, y, z)


f(2, z=10)


# %% Check your understanding – func-6-7
# Aufgabe:
# What value will be printed for x?
#
# A. 2
# B. 3
# C. 5
# D. 7
# E. Runtime error since two different values are provided for x X

def f(x, y=3, z=7):
    print("x, y, z are:", x, y, z)


# f(2, x=5)  # TypeError


# %% Check your understanding – func-6-8
# Aufgabe:
# What value will be printed for z?
#
# A. 2
# B. 7
# C. 0
# D. Error!

def f(x, y=3, z=7):
    print("x, y, z are:", x, y, z)


# f()  # TypeError
