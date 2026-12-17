"""Tests for isbn_validator check-digit calculation and validation messages."""

import io
import unittest
from contextlib import redirect_stdout

from isbn_validator import (
    calculate_check_digit_10,
    calculate_check_digit_13,
    validate_isbn,
)


def run_validate(isbn, length):
    output = io.StringIO()
    with redirect_stdout(output):
        validate_isbn(isbn, length)
    return output.getvalue().strip()


class TestCheckDigits(unittest.TestCase):
    def test_isbn10_check_digit(self):
        self.assertEqual(calculate_check_digit_10("030640615"), "2")

    def test_isbn10_check_digit_x(self):
        self.assertEqual(calculate_check_digit_10("080442957"), "X")

    def test_isbn13_check_digit(self):
        self.assertEqual(calculate_check_digit_13("978030640615"), "7")


class TestValidateIsbn(unittest.TestCase):
    def test_valid_isbn10(self):
        self.assertEqual(run_validate("0306406152", 10), "Valid ISBN Code.")

    def test_valid_isbn10_with_x(self):
        self.assertEqual(run_validate("080442957X", 10), "Valid ISBN Code.")

    def test_valid_isbn13(self):
        self.assertEqual(run_validate("9780306406157", 13), "Valid ISBN Code.")

    def test_wrong_check_digit_is_invalid(self):
        self.assertEqual(run_validate("0306406153", 10), "Invalid ISBN Code.")

    def test_wrong_length_is_reported(self):
        self.assertEqual(
            run_validate("030640615", 10),
            "ISBN-10 code should be 10 digits long.",
        )

    def test_invalid_character_is_reported(self):
        self.assertEqual(
            run_validate("03064A6152", 10),
            "Invalid character was found.",
        )


if __name__ == "__main__":
    unittest.main()
