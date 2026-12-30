"""Bug Attack: Challenge 3 - Age Classifier (term 3, week 6, debugging)."""

# Goal: print the age group for an age.
# Bug: age > 12 was checked before age > 19 and age > 64, so every adult and
# senior was a "Teenager".
# Fix: reversed the order, highest age first. Child is now limited to 0-12, so
# negative numbers are an invalid age.

def age_group_classifier(age):
    if age > 64:
        print("Senior")
    elif age > 19:
        print("Adult")
    elif age > 12:
        print("Teenager")
    elif 0 <= age <= 12:
        print("Child")
    else:
        print("Invalid age")


# Test cases
age_group_classifier(67)  # should print Senior
