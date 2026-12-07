"""Nested functions – triangle and multiplication table (Term 2, week 4,
optional).
"""


def print_line(length):
    for j in range(1, length):
        print(j, end=" ")
    print()


def print_triangle(n):
    # Print first half of triangle
    for i in range(2, n + 2):
        print_line(i)

    # Print second half of triangle
    for i in range(n, 1, -1):
        print_line(i)


def print_multiplication_table(n):
    # Start with an empty corner for the top-left
    print("  ", end=" ")

    # Add headers for the top row
    for i in range(1, n + 1):
        print(i, end="  ")
    # Go to next line
    print()

    for i in range(1, n + 1):
        # Add header for left column
        print(i, end=" ")

        # Print products
        for j in range(1, n + 1):
            product = i * j

            # single digits need to be padded with an extra empty space
            if product < 10:
                print(" ", end="")

            # Print product
            print(product, end=" ")
        # Move to next line
        print("\n")


# Loop to ask for, and respond to, user input
def main():
    while True:
        size = int(input("Enter a number: "))
        if size == -1:
            print("Bye!")
            break
        command = input("triangle or mp: ")
        if command == "triangle":
            print_triangle(size)
        elif command == "mp":
            print_multiplication_table(size)


if __name__ == "__main__":
    main()
