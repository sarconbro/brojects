SMALLEST_PRIME = 2  # smallest prime number, Goldbach range start
SMALLEST_GOLDBACH_NUMBER = 4  # smallest even number valid for Goldbach


def get_number_to_check_for_prime_sum():
    """Ask for integer, return None if input is q."""
    while True:
        answer = input('Enter a number (q to quit): ')
        if answer.lower() == 'q':
            return None
        try:
            number = int(answer)
        except ValueError:
            print('Goldbach\'s Conjecture only accepts integer numbers')
        else:
            return number


def is_even(number):
    """Return True if number is even."""
    return number % 2 == 0


def get_range(number):
    """Return start and end of the range from 2 to number - 1."""
    start = SMALLEST_PRIME
    end = number - 1
    return start, end


def is_divisible_by(number, by):
    """Return True if number is divisible by 'by' without remainder."""
    return number % by == 0


def is_prime(number):
    """Return True if the number is a prime."""
    # checks if every num is prime (only divisible by 1 & itself,
    # so checking all nums in range from 2 to number - 1)
    start, end = get_range(number)
    for possible_divisor in range(start, end):
        # checks if number is divisible by nums in range
        # if any returns True (==0, no remainder) then number is not prime
        if is_divisible_by(number, possible_divisor):
            return False
    return True  # if none return False, this must be True


def find_prime_pairs(number, start, end):
    """Return prime pairs (prime1, prime2) that add up to number."""
    prime_pairs = []
    for i in range(start, end):
        if is_prime(i):
            if is_prime(number - i):
                prime1 = i
                prime2 = number - i
                prime_pairs.append((prime1, prime2))
    return prime_pairs


def main():
    """Ask for numbers and print their prime sum pairs until q."""
    while True:
        number = get_number_to_check_for_prime_sum()
        if number is None:
            print('Bye!')
            break
        if number >= SMALLEST_GOLDBACH_NUMBER and is_even(number):
            start, _ = get_range(number)
            # no double prime pairs so range end is only first half
            end_of_first_half = number // 2 + 1
            prime_pairs = find_prime_pairs(number, start, end_of_first_half)
            for prime1, prime2 in prime_pairs:
                print(f'The number {number} equals to the sum '
                      f'of {prime1} and {prime2}')
        else:
            print('Goldbach\'s Conjecture only accepts even numbers '
                  'greater than 2')


if __name__ == '__main__':
    main()
