"""Sets and hash tables (Term 2, week 4)."""


# %% 1.1 – What is a Set?
# Aufgabe:
# Create a variable called my_set and assign it to a set with 5 numbers.

my_set = {1, 2, 3, 4, 5}


# %% 2.1 – Set Basics
# Aufgabe:
# Given the set my_set, follow the instructions in the comments.

my_set = {1, 3, 5, 6}
# add a number that is already in the set
my_set.add(1)
print(my_set)
# add a number that is NOT already in the set
my_set.add(2)
print(my_set)
# remove an element from the set using pop
my_set.pop()
print(my_set)
# clear the set
my_set.clear()
print(my_set)


# %% 3 – Common Use Cases: Duplikate entfernen
# Aufgabe:
# Remove the duplicates from the array original_list and store in the
# variable unique_list. Make sure unique_list is a list.

original_list = [3, 2, 1, 1, 2, 3, 4, 5]
original_set = set(original_list)
unique_list = list(original_set)

print(unique_list)


# %% 3 – Common Use Cases: Membership Testing

venomous_snakes = {"viper", "cobra", "mamba"}
test_snake = "python"

if test_snake in venomous_snakes:
    print(f"Do not touch {test_snake} it is venomous!")
else:
    print(f"It's safe to play with {test_snake} :-)")


# %% 3.1 – is_friendly
# Aufgabe:
# Complete the function is_friendly that returns True if the insect is in
# the friendly_insects set and False if it is not.

friendly_insects = {"ladybug", "butterfly", "bee"}


def is_friendly(insect):
    return insect in friendly_insects


# %% 3.3 – has_duplicates
# Aufgabe:
# Given a list of animals, use a set to check if there are duplicates in the
# list. Assign the result to the variable has_duplicates.

animals = ["ladybug", "butterfly", "bee", "grasshopper", "ladybug"]
has_duplicates = len(animals) != len(set(animals))
print(has_duplicates)


# %% 5.1 – Set Operations: union
# Aufgabe:
# Find the union of the four sets and assign it to the variable union_set.

set_1 = {1, 8, 5, 7}
set_2 = {1, 8, 2, 3, 4, 8}
set_3 = {1, 8, 5, 6, 8}
set_4 = {0, 1, 2, 3, 4, 5}

union_set = set_1.union(set_2, set_3, set_4)
print(union_set)


# %% 6.1 – Chapter Assessment: unique_visitors
# Aufgabe:
# You want to count the number of unique visitors to your website. Given the
# following list of website visit ids, create a collection with only unique
# visitor ids and assign it to the variable "unique_visitors".

website_visitors = [524, 335, 306, 28, 42, 181, 463, 45, 45, 524, 28, 42]

unique_visitors = set(website_visitors)

print(unique_visitors)


# %% 6.4 – Chapter Assessment: Dating-Website
# Aufgabe:
# You have created a dating website and want to match people based on their
# interests. Given an individual ("main_person") and two options
# ("option_1" and "option_2"), use set operations to determine which person
# has the most shared interests.

main_person = {"football", "wine", "reading", "travel", "swimming", "golf",
               "fashion", "long term dating"}
option_1 = {"movies", "math", "netflix", "short term dating", "fashion",
            "wine", "golf"}
option_2 = {"travel", "long term dating", "golf", "fashion"}

shared_interests_with_option_1 = main_person.intersection(option_1)
print(shared_interests_with_option_1)

shared_interests_with_option_2 = main_person.intersection(option_2)
print(shared_interests_with_option_2)

if len(shared_interests_with_option_1) > len(shared_interests_with_option_2):
    print("Option 1 is the best match")
elif len(shared_interests_with_option_1) < len(
        shared_interests_with_option_2):
    print("Option 2 is the best match")
else:
    print("Both options are equally good")


# %% 6.5 – Chapter Assessment: unique_nominations
# Aufgabe:
# When nominating a candidate for an election, a voter can write in any
# name. Only one nomination is needed for a candidate to appear on the
# ballot.
#
# Given the following lists of write-in nominations from different polls,
# create a set with no repeat nominations and assign it to the variable
# "unique_nominations".

poll_a = ["Maxwell Sterling", "Maxwell Sterling", "Harriet Vane",
          "Leonora Quint", "Harriet Vane", "Maxwell Sterling"]
poll_b = ["Harriet Vane", "Vincent Thorne", "Harriet Vane", "Selina Morrow",
          "Harriet Vane", "Harriet Vane"]
poll_c = ["Selina Morrow", "Jasper Creed", "Selina Morrow", "Jasper Creed",
          "Selina Morrow", "Maxwell Sterling"]

unique_nominations = set(poll_a).union(poll_b, poll_c)

print(unique_nominations)


# %% 7 – Hash Tables (Beispiel aus dem Kurs)
# When you add an element to a set, the set uses the element's hash function
# to create a key and store the element at that key. This works fine for
# immutable types as Python knows how to hash them by default.
# To make a class hashable, it must have both a __hash__() and __eq__()
# functions. This function can be added to custom classes allowing them to
# be used in a set.
# Here is an example of a custom class that is hashable:

class Person:
    def __init__(self, person_id, name):
        self.id = person_id
        self.name = name

    def __hash__(self):
        # Hash based on a unique attribute
        return hash(self.id)

    def __eq__(self, other):
        # Equality check to ensure no duplicates based on `id`
        return self.id == other.id if isinstance(other, Person) else False

    def __repr__(self):
        # This is just for a nicer printout of the Person objects
        return "Person(id={}, name={})".format(self.id, self.name)


p1 = Person(1, "Alice")
p2 = Person(2, "Bob")

people = {p1, p2}

print(people)  # Output: {Person(id=1, name=Alice), Person(id=2, name=Bob)}

# With this class, we can now add instances of Person to a set!
# Now you know how to make a custom class hashable and ready to be used
# inside of a set!
