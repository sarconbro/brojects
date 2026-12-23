"""Reading files – check your understanding (Term 3, week 2).

Topics: file types, CSV, open(), read(), with, reading lines,
analyzing data inside each line, handling file errors.
Data file: grades.csv (im selben Ordner ablegen).
"""


#%% First fifty characters
# Aufgabe:
# Using the file grades.csv, assign the first 50 characters of the file
# to the variable first_fifty.

fileobj = open("grades.csv", "r")
first_fifty = fileobj.read(50)
fileobj.close()


#%% Number of characters
# Aufgabe:
# Using the file grades.csv, find the number of characters in the file and
# assign that value to the variable num_char.

fileobj = open("grades.csv", "r")
num_char = len(fileobj.read())
fileobj.close()


#%% Second line
# Aufgabe:
# Using the file grades.csv, assign the second line of the file
# (Jamal,98,A+) to the variable second_line.
#
# Hint: read online on how to extract the lines from a string.


#%% Fix: length and full data
# Aufgabe:
# The following code was supposed to save the length and full data of
# grades.csv, but it doesn't work. Fix it so that the full data is in the
# variable data.

fileobj = open("grades.csv", "r")
length = len(fileobj.read())
data = fileobj.read()
fileobj.close()


#%% Count "A+"
# Aufgabe:
# Get the full data of grades.csv to a Python string, and assign the number
# of occurences of the substring "A+" to the variable number_a_plus.
# Hint: you can use one of the built-in methods of string.

