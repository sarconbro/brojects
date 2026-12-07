"""Mutability – lists and strings (Term 2, week 3).

Exercises: change a list, change a string, combine both.
"""


# %% Challenge 1 – Lists
# Aufgabe:
# Create a list named original_list with at least 5 elements (e.g., numbers,
# strings, or a mix of both).
# 1. Print the original list.
# 2. Modify the first element of the list and print the list again.
# 3. Append a new element to the end of the list and print the list.
# 4. Use slicing to change a subset of the list (e.g., replace elements from
#    index 2 to 4 with new values) and print the updated list.

original_list = [1, 2, 3, 4, 5]
print('1. print original list: ', original_list)
original_list[0] = 20
print('2. modify first element: ', original_list)
original_list.append(30)
print('3. append: ', original_list)
original_list[2:4] = [40, 50]
print('4. slice changed list: ', original_list)


# %% Challenge 2 – Strings
# Aufgabe:
# Create a string named original_string with at least 6 characters.
# 1. Print the original string.
# 2. Modify the third character of the string and print the string again.
# 3. Concatenate a new string to the original string and print the updated
#    string.
# 4. Use string slicing to change a subset of the string (e.g., replace
#    characters from index 1 to 4 with new characters) and print the updated
#    string.

original_string = 'Hello World!'
print('1. print original string: ', original_string)
original_string = original_string[:3] + 'L' + original_string[4:]
print('2. modify third character: ', original_string)
original_string += ' I like Python!'
print('3. concatenate new string: ', original_string)
original_string = original_string[:6] + 'abcd' + original_string[11:]
print('4. slice changed string: ', original_string)


# %% Challenge 3 – Bonus: Combine Both
# Aufgabe:
# Combine the concepts of lists and strings:
# a. Create a list of strings where each element is a word.
# b. Choose one of the words and modify it by changing some characters.
# c. Print the updated list of strings.

my_strings = ['Merry', 'Frodo', 'Sam', 'Pippin']               # a
my_strings[0] = my_strings[0].replace('e', 'a')                 # b
my_strings[1] += ' Baggins'                                     # b
print(my_strings)                                               # c
