"""masterlib – small helper module used in masterlib_demo.py."""


def sum_of_digits(num):
    sum = 0
    for digit in str(num):
        sum += int(digit)
    return sum


def sum_of_nums(num1, num2, num3, num4):
    return num1 + num2 + num3 + num4


def main():
    print("Welcome to masterlib library! Enjoy your usage!")


if __name__ == "__main__":
    main()