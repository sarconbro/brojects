# SETS
# 1 What is a Set?
# 1.1. Create a variable called my_set and assign it to a set with 5 numbers

my_set = { 1, 2, 3, 4, 5 }

# 2 Set Basics
# 2.1. Given the set my_set, follow the instructions in the comments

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

# 3. Common Use Cases

# Remove the duplicates from the array original_list and store in the variable unique_list. Make sure unique_list is a list.

original_list = [3, 2, 1, 1, 2, 3, 4, 5]
original_set = set(original_list)
unique_list = list(original_set)

print(unique_list)

# Membership Testing

venomous_snakes = {"viper", "cobra", "mamba"}
test_snake = "python"

if test_snake in venomous_snakes:
   print(f"Do not touch {test_snake} it is venomous!")
else:
   print(f"It's safe to play with {test_snake} :-)")

# 3.1. Complete the function is_friendly that returns True if the insect is in the friendly_insects set and False if it is not.

friendly_insects = {"ladybug", "butterfly", "bee"}

def is_friendly(insect):
    return insect in friendly_insects

# 3.3. Given a list of animals, use a set to check if there are duplicates in the list. Assign the result to the variable has_duplicates.

animals = ["ladybug", "butterfly", "bee", "grasshopper", "ladybug"]
has_duplicates = len(animals) != len(set(animals))
print(has_duplicates)



