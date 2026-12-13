
# app/operations.py

"""
Module: operations.py

This module contains arithmetic functions that perform addition,
subtraction, multiplication, division, power, root, modulus,
integer division, percentage, and absolute difference.

All functions support two or more numeric inputs.

Supported functions:
- addition
- subtraction
- multiplication
- division
- power
- root
- modulus
- integer division
- percentage
- absolute difference

Usage:
These functions can be imported and used in other modules or
integrated into APIs to perform arithmetic operations.
"""

from typing import Union

# Define a type alias for numbers
Number = Union[int, float]


def _validate_inputs(*numbers: Number) -> None:
    """Validate that at least two numeric inputs are provided."""

    if len(numbers) < 2:
        raise ValueError("At least two numbers are required.")

    for number in numbers:
        if isinstance(number, bool) or not isinstance(number, (int, float)):
            raise ValueError("All inputs must be numbers.")


def add(a: Number, b: Number, *numbers: Number) -> Number:
    """Add two or more numbers."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = sum(values)
    return result


def subtract(a: Number, b: Number, *numbers: Number) -> Number:
    """Subtract multiple numbers sequentially from the first number."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        result -= value

    return result


def multiply(a: Number, b: Number, *numbers: Number) -> Number:
    """Multiply two or more numbers."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = 1

    for value in values:
        result *= value

    return result


def divide(a: Number, b: Number, *numbers: Number) -> float:
    """Divide multiple numbers sequentially."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        if value == 0:
            raise ValueError("Cannot divide by zero!")

        result /= value

    return result


def power(a: Number, b: Number, *numbers: Number) -> Number:
    """Raise numbers to successive powers from left to right."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        result = result ** value

        if isinstance(result, complex):
            raise ValueError("Complex results are not supported.")

    return result


def root(a: Number, b: Number, *numbers: Number) -> float:
    """Calculate successive roots from left to right."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        if result < 0:
            raise ValueError(
                "Cannot calculate root of a negative number!"
            )

        if value == 0:
            raise ValueError("Zero root is undefined!")

        result = result ** (1 / value)

    return result


def modulus(a: Number, b: Number, *numbers: Number) -> Number:
    """Calculate successive modulus operations."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        if value == 0:
            raise ValueError("Cannot divide by zero!")

        result %= value

    return result


def integer_division(a: Number, b: Number, *numbers: Number) -> Number:
    """Perform successive floor division operations."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        if value == 0:
            raise ValueError("Cannot divide by zero!")

        result //= value

    return result


def percentage(a: Number, b: Number, *numbers: Number) -> float:
    """Divide all inputs sequentially, then multiply by 100."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        if value == 0:
            raise ValueError("Whole value cannot be zero!")

        result /= value

    return result * 100

def absolute_difference(a: Number, b: Number, *numbers: Number) -> Number:
    """Subtract all inputs sequentially, then return the absolute difference."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        result -= value

    return abs(result)

