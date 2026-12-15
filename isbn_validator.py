def calculate_check_digit_10(main_digits):
    total = 0
    for index, digit in enumerate(main_digits):
        weight = 10 - index
        total += int(digit) * weight
    remainder = total % 11
    check_digit = 11 - remainder
    if check_digit == 10:
        return 'X'
    if check_digit == 11:
        return '0'
    return str(check_digit)


def calculate_check_digit_13(main_digits):
    total = 0
    for index, digit in enumerate(main_digits):
        weight = 1 if index % 2 == 0 else 3
        total += int(digit) * weight
    remainder = total % 10
    check_digit = (10 - remainder) % 10
    return str(check_digit)


def validate_isbn(isbn, length):
    if len(isbn) != length:
        print(f'ISBN-{length} code should be {length} digits long.')
        return

    main_digits = isbn[:length - 1]
    given_check_digit = isbn[length - 1]

    if not main_digits.isdigit():
        print('Invalid character was found.')
        return

    if length == 10:
        if not (given_check_digit.isdigit() or given_check_digit == 'X'):
            print('Invalid character was found.')
            return
        expected_check_digit = calculate_check_digit_10(main_digits)
    else:
        if not given_check_digit.isdigit():
            print('Invalid character was found.')
            return
        expected_check_digit = calculate_check_digit_13(main_digits)

    if given_check_digit == expected_check_digit:
        print('Valid ISBN Code.')
    else:
        print('Invalid ISBN Code.')


def main():
    user_input = input('Enter ISBN and length: ')
    try:
        isbn, length_str = user_input.split(',')
    except ValueError:
        print('Enter comma-separated values.')
        return

    try:
        length = int(length_str)
    except ValueError:
        print('Length must be a number.')
        return

    if length not in (10, 13):
        print('Length should be 10 or 13.')
        return

    validate_isbn(isbn, length)


# main()