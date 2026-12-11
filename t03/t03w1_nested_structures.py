"""Nested structures – lists of lists, unpacking (Term 3, week 1)."""


#%% Nested lists – Zugriff auf innere Listen

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', 'CAD'],
             ['India', 'New Delhi', 'INR']]

# Printing the first item
print(countries[0])

# Printing the first item of the first item
print(countries[0][0])

# This is doing the same thing, in two steps
first_country_info = countries[0]
print(first_country_info[0])


#%% Nested lists – zwei Schritte oder direkt

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', 'CAD'],
             ['India', 'New Delhi', 'INR']]

only_usa = countries[1]
print(only_usa[0])

# Same thing
print(countries[1][0])


#%% Changing values in nested lists

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', 'CAD'],
             ['India', 'New Delhi', 'INR']]

print('Before:')
print(countries)

countries[1] = ['Netherlands', 'Amsterdam', 'EUR']
print('After 1:')
print(countries)

countries[1][0] = 'Holland'
print('After 2:')
print(countries)


#%% Check your understanding 1 – capital_canada
# Aufgabe:
# Below, we have provided a list of lists. Use indexing to assign the element
# 'Ottawa' to the variable name capital_canada.

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', 'CAD'],
             ['India', 'New Delhi', 'INR']]

capital_canada = countries[2][1]
print(capital_canada)


#%% Check your understanding 2 – usa
# Aufgabe:
# Using indexing, assign the whole list about the United States to the
# variable name usa.

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', 'CAD'],
             ['India', 'New Delhi', 'INR']]

usa = countries[1]
print(usa)


#%% Check your understanding 3 – Espana
# Aufgabe:
# Change the first country's name from "Spain" to "Espana", without modifying
# the initial list definition.

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', 'CAD'],
             ['India', 'New Delhi', 'INR']]

countries[0][0] = 'Espana'
print(countries)


#%% Check your understanding 4 – France
# Aufgabe:
# Replace the last country to "France", with capital "Paris" and currency
# "EUR". Don't change the initial list definition.

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', 'CAD'],
             ['India', 'New Delhi', 'INR']]

countries[3] = ['France', 'Paris', 'EUR']
print(countries)


#%% Check your understanding 5 – zweite Währung
# Aufgabe:
# The country Canada now has two currencies. Using indexing, assign the value
# of the second currency to the variable name currency.
# Hint: That's a list inside a list inside a list!

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', ['CAD', 'USD']],
             ['India', 'New Delhi', 'INR']]

currency = countries[2][2][1]
print(currency)


#%% Iterating through a list of lists – ganze innere Listen

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', 'CAD']]

# country represents a sublist (an inner list)
for country in countries:
    print(country)


#%% Iterating – erstes Element jeder inneren Liste

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', 'CAD']]

for country in countries:
    print(country[0])


#%% Iterating – inneres Element benennen
# print(name) is much clearer than print(country[0]).

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', 'CAD']]

for country in countries:
    name = country[0]
    print(name)


#%% Iterating – Unpacking im Schleifenkörper
# Tuple unpacking works for both tuples and lists.

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', 'CAD']]

for country in countries:
    name, capital_city, currency = country  # Tuple unpacking
    print(f'{name} ({capital_city})')


#%% Iterating – Unpacking direkt im Schleifenkopf

countries = [['Spain', 'Madrid', 'EUR'],
             ['United States', 'Washington', 'USD'],
             ['Canada', 'Ottawa', 'CAD']]

for name, capital_city, currency in countries:  # Unpacking in the for loop
    print(f'{name} ({capital_city})')


#%% Check your understanding 1 – Nachnamen
# Aufgabe:
# Below, we have provided a list of lists that contain information about
# actors. Write code to print all of the last names (each one on its own
# line).

actors = [['Leonardo', 'DiCaprio', '11/11/1974'],
          ['Scarlett', 'Johansson', '11/22/1984'],
          ['Denzel', 'Washington', '12/28/1954']]

for name, surname, birthdate in actors:
    print(surname)


#%% Check your understanding 2 – full_names
# Aufgabe:
# Write code to create a new list that contains every person's full name, and
# save that list as full_names.

actors = [['Leonardo', 'DiCaprio', '11/11/1974'],
          ['Scarlett', 'Johansson', '11/22/1984'],
          ['Denzel', 'Washington', '12/28/1954']]

full_names = []
for name, surname, birthdate in actors:
    full_names.append(name + ' ' + surname)
print(full_names)


#%% Check your understanding 3 – Land (Hauptstadt)
# Aufgabe:
# Write code to print country name and capital city in this format:
# "Spain (Madrid)", for all of the countries. Use tuple unpacking
# (for name, capital_city, currency) to create beautiful code!

