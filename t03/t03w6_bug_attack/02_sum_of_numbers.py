"""Bug Attack: Challenge 2 - Sum of numbers (term 3, week 6, debugging)."""

# Goal: add up all numbers in a list.
# Bug: the for loop was indented too far, and the return was inside the loop,
# so it would have stopped after the first number.
# Fix: moved the loop to the level of sum = 0 and the return behind the loop.

def sum_of_nums(numbers):
    sum = 0
    for num in numbers:
        sum = sum + num
    return sum


numbers = [1, 42, 7]
print(sum_of_nums(numbers))
