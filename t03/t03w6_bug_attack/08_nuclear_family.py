"""Bug Attack: Challenge 8 (Bonus) - Nuclear Family (term 3, week 6, debugging)."""

# Goal: classify a family as small, medium-sized or big.
# Bug: len([family_members]) put the list into another list, so the length was
# always 1 and every family was small.
# Fix: removed the square brackets: len(family_members).

def family_size_classifier(family_members):
    num_members = len(family_members)
    if num_members <= 3:
        return "Your family is small."
    elif 4 <= num_members <= 6:
        return "Your family is medium-sized."
    else:
        return "Your family is big!"


# Example usage:
my_family = ["Alice", "Bob", "Charlie", "David"]
result = family_size_classifier(my_family)
print(result)  # should be medium-sized
