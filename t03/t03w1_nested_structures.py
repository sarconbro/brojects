"""Nested structures – lists of lists, unpacking (Term 3, week 1)."""


#%% Nested lists – Zugriff auf innere Listen

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
    ['India', 'New Delhi', 'INR'],
]

# Printing the first item
print(countries[0])

# Printing the first item of the first item
print(countries[0][0])

# This is doing the same thing, in two steps
first_country_info = countries[0]
print(first_country_info[0])


#%% Nested lists – zwei Schritte oder direkt

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
    ['India', 'New Delhi', 'INR'],
]

only_usa = countries[1]
print(only_usa[0])

# Same thing
print(countries[1][0])


#%% Changing values in nested lists

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
    ['India', 'New Delhi', 'INR'],
]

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

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
    ['India', 'New Delhi', 'INR'],
]

capital_canada = countries[2][1]
print(capital_canada)


#%% Check your understanding 2 – usa
# Aufgabe:
# Using indexing, assign the whole list about the United States to the
# variable name usa.

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
    ['India', 'New Delhi', 'INR'],
]

usa = countries[1]
print(usa)


#%% Check your understanding 3 – Espana
# Aufgabe:
# Change the first country's name from "Spain" to "Espana", without modifying
# the initial list definition.

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
    ['India', 'New Delhi', 'INR'],
]

countries[0][0] = 'Espana'
print(countries)


#%% Check your understanding 4 – France
# Aufgabe:
# Replace the last country to "France", with capital "Paris" and currency
# "EUR". Don't change the initial list definition.

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
    ['India', 'New Delhi', 'INR'],
]

countries[3] = ['France', 'Paris', 'EUR']
print(countries)


#%% Check your understanding 5 – zweite Währung
# Aufgabe:
# The country Canada now has two currencies. Using indexing, assign the value
# of the second currency to the variable name currency.
# Hint: That's a list inside a list inside a list!

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', ['CAD', 'USD']],
    ['India', 'New Delhi', 'INR'],
]

currency = countries[2][2][1]
print(currency)


#%% Iterating through a list of lists – ganze innere Listen

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
]

# country represents a sublist (an inner list)
for country in countries:
    print(country)


#%% Iterating – erstes Element jeder inneren Liste

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
]

for country in countries:
    print(country[0])


#%% Iterating – inneres Element benennen
# print(name) is much clearer than print(country[0]).

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
]

for country in countries:
    name = country[0]
    print(name)


#%% Iterating – Unpacking im Schleifenkörper
# Tuple unpacking works for both tuples and lists.

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
]

for country in countries:
    name, capital_city, currency = country  # Tuple unpacking
    print(f'{name} ({capital_city})')


#%% Iterating – Unpacking direkt im Schleifenkopf

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
]

for name, capital_city, currency in countries:  # Unpacking in the for loop
    print(f'{name} ({capital_city})')


#%% Check your understanding 1 – Nachnamen
# Aufgabe:
# Below, we have provided a list of lists that contain information about
# actors. Write code to print all of the last names (each one on its own
# line).

actors = [
    ['Leonardo', 'DiCaprio', '11/11/1974'],
    ['Scarlett', 'Johansson', '11/22/1984'],
    ['Denzel', 'Washington', '12/28/1954'],
]

for name, surname, birthdate in actors:
    print(surname)


#%% Check your understanding 2 – full_names
# Aufgabe:
# Write code to create a new list that contains every person's full name, and
# save that list as full_names.

actors = [
    ['Leonardo', 'DiCaprio', '11/11/1974'],
    ['Scarlett', 'Johansson', '11/22/1984'],
    ['Denzel', 'Washington', '12/28/1954'],
]

full_names = []
for name, surname, birthdate in actors:
    full_names.append(name + ' ' + surname)
print(full_names)


#%% Check your understanding 3 – Land (Hauptstadt)
# Aufgabe:
# Write code to print country name and capital city in this format:
# "Spain (Madrid)", for all of the countries. Use tuple unpacking
# (for name, capital_city, currency) to create beautiful code!

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
]

for name, capital_city, currency in countries:
    print(f'{name} ({capital_city})')


#%% Nested iteration – Schleife in der Schleife

countries = [
    ['Spain', 'Madrid', 'EUR'],
    ['United States', 'Washington', 'USD'],
    ['Canada', 'Ottawa', 'CAD'],
]

for country in countries:
    print('sublist:')
    for item in country:
        print('\titem: ' + item)


#%% Nested iteration 1 – alle Produkte
# Aufgabe:
# Use nested iteration to print all of the items in products one by one
# (each item should be on its own line).

products = [
    ['apples', 'bananas', 'oranges', 'blueberries', 'lemons'],
    ['carrots', 'peas', 'cucumbers', 'green beans'],
    ['root beer', 'smoothies', 'cranberry juice'],
]

for product in products:
    for item in product:
        print(item)


#%% Nested iteration 2 – sum_items
# Aufgabe:
# Use nested iteration to sum all of the numbers from all of the lists, and
# put the result in a variable called sum_items.

numbers = [
    [1, 3, 13],
    [34, 13, 100, 15],
    [-1],
]

sum_items = 0
for listi in numbers:
    for item in listi:
        sum_items += item
print(sum_items)


#%% Nested iteration 3 – b_strings
# Aufgabe:
# Use nested iteration to save every string containing "b" into a new list
# named b_strings.

products = [
    ['apples', 'bananas', 'oranges', 'blueberries', 'lemons'],
    ['carrots', 'peas', 'cucumbers', 'green beans'],
    ['root beer', 'smoothies', 'cranberry juice'],
]

b_strings = []
for listi in products:
    for stringi in listi:
        if 'b' in stringi:
            b_strings.append(stringi)
print(b_strings)


#%% Structuring nested data – gemischte Ebenen
# Mixed levels need a type check before iterating.

nested_struct = [
    1,
    2,
    ['a', 'b', 'c'],
    ['d', 'e'],
    ['f', 'g', 'h'],
]
for sublist in nested_struct:
    print('level1: ')
    if type(sublist) is list:
        for item in sublist:
            print(f'\tlevel2: {item}')
    else:
        print(sublist)


#%% A list of dictionaries

countries = [
    {'name': 'Spain', 'capital_city': 'Madrid', 'currency': 'EUR'},
    {'name': 'United States', 'capital_city': 'Washington', 'currency': 'USD'},
]

print(countries[1]['capital_city'])


#%% List of dicts 1 – leo
# Aufgabe:
# In a variable called leo, create a single dictionary in the "Named keys"
# pattern to represent the information about Leonardo DiCaprio.

leo = {
    'first_name': 'Leonardo',
    'last_name': 'DiCaprio',
    'birth_date': '11/11/1974',
}
print(leo)


#%% List of dicts 2 – Toronto
# Aufgabe:
# Below, we have provided the same list-of-dicts called countries. Use
# indexing to change the capital city of Canada to "Toronto".

countries = [
    {'name': 'Spain', 'capital_city': 'Madrid', 'currency': 'EUR'},
    {'name': 'United States', 'capital_city': 'Washington', 'currency': 'USD'},
    {'name': 'Canada', 'capital_city': 'Ottawa', 'currency': 'CAD'},
]

countries[2]['capital_city'] = 'Toronto'
print(countries)


#%% List of dicts 3 – actors ändern
# Aufgabe:
# Below, we have provided a list-of-dicts called actors. Use indexing to
# change the first name of Scarlett to "Scarlett Ingrid", and DiCaprio's
# birth date to "11/01/1997".

actors = [
    {
        'first_name': 'Leonardo',
        'last_name': 'DiCaprio',
        'birth_date': '11/11/1974',
    },
    {
        'first_name': 'Scarlett',
        'last_name': 'Johansson',
        'birth_date': '11/22/1984',
    },
]

actors[1]['first_name'] = 'Scarlett Ingrid'
actors[0]['birth_date'] = '11/01/1997'
print(actors)


#%% Creating a nested dictionary (dict of dicts)

countries = {
    'ES': {
        'name': 'Spain',
        'capital_city': 'Madrid',
        'currency': 'EUR',
    },
    'US': {
        'name': 'United States',
        'capital_city': 'Washington',
        'currency': 'USD',
    },
    'CA': {
        'name': 'Canada',
        'capital_city': 'Ottawa',
        'currency': 'CAD',
    },
}


#%% Quiz – erlaubte Zuweisungen
# Which of the following is a legal assignment statement, after the following
# code executes?
#
# d = {'key1': {'a': 5, 'c': 90, 5: 50}, 'key2': {'b': 3, 'c': 'yes'}}
# A. d[5] = {1: 2, 3: 4}
# B. d[{1: 2, 3: 4}] = 5
# C. d['key1']['d'] = d['key2']
# D. d[key2] = 3
#
# Richtig: A und C
# A: 5 is a valid key; {1: 2, 3: 4} is a dictionary and a valid value.
# C: d['key2'] is a dict object; it can be bound to the key 'd' in d['key1'].


#%% Dict of dicts 1 – us_currency
# Aufgabe:
# Extract the value of the currency of United States from the nested
# dictionary to a variable named us_currency. Do not hard code this.

countries = {
    'ES': {
        'name': 'Spain',
        'capital_city': 'Madrid',
        'currency': 'EUR',
    },
    'US': {
        'name': 'United States',
        'capital_city': 'Washington',
        'currency': 'USD',
    },
    'CA': {
        'name': 'Canada',
        'capital_city': 'Ottawa',
        'currency': 'CAD',
    },
}

us_currency = countries['US']['currency']
print(us_currency)


#%% Dict of dicts 2 – India hinzufügen
# Aufgabe:
# Let's add India to countries without changing the initial dictionary
# definition. The country code is "IN".

countries = {
    'ES': {
        'name': 'Spain',
        'capital_city': 'Madrid',
        'currency': 'EUR',
    },
    'US': {
        'name': 'United States',
        'capital_city': 'Washington',
        'currency': 'USD',
    },
    'CA': {
        'name': 'Canada',
        'capital_city': 'Ottawa',
        'currency': 'CAD',
    },
}

countries['IN'] = {'name': 'India',
                   'capital_city': 'New Delhi',
                   'currency': 'INR'}
print(countries)


#%% Dict of dicts 3 – Hauptstädte mit Schlüssel-Schleife
# Aufgabe:
# Let's try to iterate through our dict-of-dicts! We've provided a for loop
# header. Try to continue the code so that you print out all of the capital
# cities.

countries = {
    'ES': {
        'name': 'Spain',
        'capital_city': 'Madrid',
        'currency': 'EUR',
    },
    'US': {
        'name': 'United States',
        'capital_city': 'Washington',
        'currency': 'USD',
    },
    'CA': {
        'name': 'Canada',
        'capital_city': 'Ottawa',
        'currency': 'CAD',
    },
}

for country_code in countries:
    print(countries[country_code]['capital_city'])


#%% Dict of dicts 4 – Hauptstädte mit items()
# Aufgabe:
# And now let's do the same with tuple unpacking and the items() function.

countries = {
    'ES': {
        'name': 'Spain',
        'capital_city': 'Madrid',
        'currency': 'EUR',
    },
    'US': {
        'name': 'United States',
        'capital_city': 'Washington',
        'currency': 'USD',
    },
    'CA': {
        'name': 'Canada',
        'capital_city': 'Ottawa',
        'currency': 'CAD',
    },
}

for code, country_dict in countries.items():
    name, capital_city, currency = countries[code]
    print(country_dict['capital_city'])


#%% Quiz – Strukturen erkennen
# What is the best name to describe the following structure?
#
# person = {'name': 'John', 'age': 30, 'gender': 'male'}
#     -> Dictionary
# unknown = [['one', 'two'], ['seven', 'eight'], ['nine', 'four']]
#     -> List of Lists
# people = (('John', 30), ('Jane', 25), ('Jim', 40))
#     -> Tuple of Tuples
# products = [{'name': 'apple', 'price': 1}, {'name': 'banana', 'price': 2}]
#     -> List of Dictionaries
# menu = {'appetizers': ['wings', 'salad'], 'entrees': ['steak', 'pasta']}
#     -> Dictionary with Lists for values
# users = {'john30@gmail.com': {'name': 'John', 'age': 30},
#          'janedoe3222@hotmail.com': {'name': 'Jane', 'age': 25}}
#     -> Dictionary of Dictionaries


#%% Chapter assessment 1 – snake
# Aufgabe:
# The variable nested contains a nested list. Assign 'snake' to the variable
# output using indexing.

nested = [
    ['dog', 'cat', 'horse'],
    ['frog', 'turtle', 'snake', 'gecko'],
    ['hamster', 'gerbil', 'rat', 'ferret'],
]

output = nested[1][2]
print(output)


#%% Chapter assessment 2 – london_gold
# Aufgabe:
# The variable nested_d contains a nested dictionary with the gold medal
# counts for the top four countries in the past three Olympics. Assign the
# value of Great Britain's gold medal count from the London Olympics to the
# variable london_gold. Use indexing. Do not hardcode.

nested_d = {
    'Beijing': {'China': 51, 'USA': 36, 'Russia': 22, 'Great Britain': 19},
    'London': {'USA': 46, 'China': 38, 'Great Britain': 29, 'Russia': 22},
    'Rio': {'USA': 35, 'Great Britain': 22, 'China': 20, 'Germany': 13},
}

london_gold = nested_d['London']['Great Britain']
print(london_gold)


#%% Chapter assessment 3 – in / not in
# Aufgabe:
# Below, a list of lists is provided. Use in and not in tests to create
# variables with Boolean values. See comments for further instructions.

lst = [
    ['apple', 'orange', 'banana'],
    [5, 6, 7, 8, 9.9, 10],
    ['green', 'yellow', 'purple', 'red'],
]

# Test to see if 'yellow' is in the third list of lst. Save to variable yellow
yellow = 'yellow' in lst[2]

# Test to see if 4 is in the second list of lst. Save to variable four
four = 4 in lst[1]

# Test to see if 'orange' is in the first element of lst. Save to variable
# orange
orange = 'orange' in lst[0]

print(yellow, four, orange)


#%% Chapter assessment 4 – sports
# Aufgabe:
# Below, we have provided a nested dictionary. Index into the dictionary to
# create variables that we have listed in the ActiveCode window.

sports = {
    'swimming': ['butterfly', 'breaststroke', 'backstroke', 'freestyle'],
    'diving': ['springboard', 'platform', 'synchronized'],
    'track': ['sprint', 'distance', 'jumps', 'throws'],
    'gymnastics': ['vault', 'floor', 'uneven bars', 'balance beam'],
}

# Assign the string 'backstroke' to the name v1
v1 = sports['swimming'][2]

# Assign the string 'platform' to the name v2
v2 = sports['diving'][1]

# Assign the list ['vault', 'floor', 'uneven bars', 'balance beam'] to the
# name v3
v3 = sports['gymnastics']

# Assign the string 'beam' (from the string 'balance beam') to the name v4
# (use slicing here)
v4 = sports['gymnastics'][3][-4:]


#%% Chapter assessment 5 – t und other
# Aufgabe:
# Given below is a list of lists of athletes. Create a list, t, that saves
# only the athlete's name if it contains the letter "t". If it does not
# contain the letter "t", save the athlete name into list other.

athletes = [
    ['Phelps', 'Lochte', 'Schooling', 'Ledecky', 'Franklin'],
    ['Felix', 'Bolt', 'Gardner', 'Eaton'],
    ['Biles', 'Douglas', 'Hamm', 'Raisman', 'Mikulak', 'Dalton'],
]

t = []
other = []
for group in athletes:
    for athlete in group:
        if 't' in athlete.lower():
            t.append(athlete)
        else:
            other.append(athlete)

print('this is t:\n', t)
print('this is other:\n', other)


#%% Chapter assessment 6 – dollar_countries
# Aufgabe:
# Below, we've provided a dictionary of dictionaries. Use loop(s) to find out
# all of the countries with USD as currency. Add all those countries names to
# a new list called dollar_countries.

countries = {
    'ES': {
        'name': 'Spain',
        'capital_city': 'Madrid',
        'currency': 'EUR',
    },
    'US': {
        'name': 'United States',
        'capital_city': 'Washington',
        'currency': 'USD',
    },
    'CA': {
        'name': 'Canada',
        'capital_city': 'Ottawa',
        'currency': 'CAD',
    },
    'SV': {
        'name': 'El Salvador',
        'capital_city': 'San Salvador',
        'currency': 'USD',
    },
    'CN': {
        'name': 'China',
        'capital_city': 'Beijing',
        'currency': 'CNY',
    },
    'MA': {
        'name': 'Morocco',
        'capital_city': 'Rabat',
        'currency': 'MAD',
    },
}

dollar_countries = []
for country, details in countries.items():
    if 'USD' in details['currency']:
        dollar_countries.append(details['name'])
print(dollar_countries)


#%% Chapter assessment 7 – US_count
# Aufgabe:
# Given the dictionary, nested_d, save the medal count for the USA from all
# three Olympics in the dictionary to the list US_count.
# Note: USA did not participate in all of the olympics, in this question.

nested_d = {
    'Beijing': {'China': 51, 'USA': 36, 'Russia': 22, 'Great Britain': 19},
    'London': {'China': 38, 'Great Britain': 29, 'Russia': 22},
    'Rio': {'USA': 35, 'Great Britain': 22, 'China': 20, 'Germany': 13},
}

US_count = []
for country, details in nested_d.items():
    if 'USA' in details:
        US_count.append(details['USA'])
print(US_count)


#%% Chapter assessment 8 – Platzierungen
# Aufgabe:
# Provided here is a list of the women's 100m swimming final from the 2020
# Tokyo Olympics, ordered by standings (first item is the gold medal). Use a
# nested loop to print the standings like this:
# 1. Emma McKeon (Australia)
# 2. Siobhan Haughey (Hong Kong)
# and so on...

women_100m_final = [
    {'athlete': 'Emma McKeon', 'country': 'Australia', 'time': 51.96},
    {'athlete': 'Siobhan Haughey', 'country': 'Hong Kong', 'time': 52.27},
    {'athlete': 'Cate Campbell', 'country': 'Australia', 'time': 52.52},
    {'athlete': 'Abbey Weitzeil', 'country': 'United States', 'time': 52.59},
    {'athlete': 'Marie Wattel', 'country': 'France', 'time': 52.72},
    {'athlete': 'Penny Oleksiak', 'country': 'Canada', 'time': 52.89},
    {'athlete': 'Sarah Sjöström', 'country': 'Sweden', 'time': 53.08},
    {'athlete': 'Simone Manuel', 'country': 'United States', 'time': 53.23},
]

rank = 0
for athlete_details in women_100m_final:
    athlete, country, time = athlete_details.values()
    rank += 1
    print(f'{rank}. {athlete} ({country})')


#%% Chapter assessment 9 – avg
# Aufgabe:
# With the same data, calculate the average time and put the result into a
# variable called avg.

women_100m_final = [
    {'athlete': 'Emma McKeon', 'country': 'Australia', 'time': 51.96},
    {'athlete': 'Siobhan Haughey', 'country': 'Hong Kong', 'time': 52.27},
    {'athlete': 'Cate Campbell', 'country': 'Australia', 'time': 52.52},
    {'athlete': 'Abbey Weitzeil', 'country': 'United States', 'time': 52.59},
    {'athlete': 'Marie Wattel', 'country': 'France', 'time': 52.72},
    {'athlete': 'Penny Oleksiak', 'country': 'Canada', 'time': 52.89},
    {'athlete': 'Sarah Sjöström', 'country': 'Sweden', 'time': 53.08},
    {'athlete': 'Simone Manuel', 'country': 'United States', 'time': 53.23},
]

total_time = 0

for athlete_details in women_100m_final:
    total_time += athlete_details['time']

avg = total_time / len(women_100m_final)
print(avg)


#%% Spickzettel 1 – Liste in Liste: ein Element holen

fruit_baskets = [
    ['apple', 'pear', 'plum'],
    ['kiwi', 'lime', 'mango'],
]

mango = fruit_baskets[1][2]
print(mango)  # mango


#%% Spickzettel 2 – Dict in Dict: einen Wert holen

fruit_prices = {
    'monday': {'apple': 1.20, 'pear': 0.90},
    'tuesday': {'apple': 1.00, 'pear': 1.10},
}

tuesday_apple_price = fruit_prices['tuesday']['apple']
print(tuesday_apple_price)  # 1.0


#%% Spickzettel 3 – in: steckt etwas in einer inneren Liste?

fruit_baskets = [
    ['apple', 'pear', 'plum'],
    ['kiwi', 'lime', 'mango'],
]

pear_in_first_basket = 'pear' in fruit_baskets[0]
lemon_in_second_basket = 'lemon' in fruit_baskets[1]
print(pear_in_first_basket)  # True
print(lemon_in_second_basket)  # False


#%% Spickzettel 4 – Dict mit Listen: Element, ganze Liste, Slicing

fruits_by_color = {
    'red': ['apple', 'cherry', 'strawberry'],
    'yellow': ['banana', 'lemon'],
}

cherry = fruits_by_color['red'][1]
yellow_fruits = fruits_by_color['yellow']
berry = fruits_by_color['red'][2][-5:]
print(cherry)  # cherry
print(yellow_fruits)  # ['banana', 'lemon']
print(berry)  # berry


#%% Spickzettel 5 – Schleife in Schleife: in zwei Listen sortieren

fruit_baskets = [
    ['apple', 'pear', 'plum'],
    ['kiwi', 'lime', 'mango'],
]

fruits_with_p = []
fruits_without_p = []
for basket in fruit_baskets:
    for fruit in basket:
        if 'p' in fruit:
            fruits_with_p.append(fruit)
        else:
            fruits_without_p.append(fruit)
print(fruits_with_p)  # ['apple', 'pear', 'plum']
print(fruits_without_p)  # ['kiwi', 'lime', 'mango']


#%% Spickzettel 6 – Dict von Dicts: passende Namen sammeln

fruit_info = {
    'AP': {'name': 'apple', 'color': 'red'},
    'BA': {'name': 'banana', 'color': 'yellow'},
    'CH': {'name': 'cherry', 'color': 'red'},
}

red_fruit_names = []
for code, details in fruit_info.items():
    if details['color'] == 'red':
        red_fruit_names.append(details['name'])
print(red_fruit_names)  # ['apple', 'cherry']


#%% Spickzettel 7 – Dict von Dicts: Wert sammeln, wenn Schlüssel da ist

fruit_prices = {
    'monday': {'apple': 1.20, 'pear': 0.90},
    'tuesday': {'apple': 1.00, 'pear': 1.10},
    'wednesday': {'pear': 0.80},
}

apple_prices = []
for day, prices in fruit_prices.items():
    if 'apple' in prices:
        apple_prices.append(prices['apple'])
print(apple_prices)  # [1.2, 1.0]


#%% Spickzettel 8 – Liste von Dicts: mit Platzierung ausgeben

fruit_sales = [
    {'fruit': 'apple', 'farm': 'Green Farm', 'sold': 50},
    {'fruit': 'pear', 'farm': 'Sunny Hill', 'sold': 40},
    {'fruit': 'plum', 'farm': 'Green Farm', 'sold': 30},
]

rank = 0
for sale in fruit_sales:
    rank += 1
    fruit = sale['fruit']
    farm = sale['farm']
    print(f'{rank}. {fruit} ({farm})')
# 1. apple (Green Farm)
# 2. pear (Sunny Hill)
# 3. plum (Green Farm)


#%% Spickzettel 9 – Liste von Dicts: Durchschnitt

fruit_sales = [
    {'fruit': 'apple', 'farm': 'Green Farm', 'sold': 50},
    {'fruit': 'pear', 'farm': 'Sunny Hill', 'sold': 40},
    {'fruit': 'plum', 'farm': 'Green Farm', 'sold': 30},
]

total_sold = 0
for sale in fruit_sales:
    total_sold += sale['sold']
avg_sold = total_sold / len(fruit_sales)
print(avg_sold)  # 40.0
