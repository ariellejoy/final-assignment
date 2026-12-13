# app/operations/__init__.py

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
import math

# Define a type alias for numbers
Number = Union[int, float]

# ------------------------------------------------------------------------------
# Helper Functions
# ------------------------------------------------------------------------------
def _validate_inputs(*numbers: Number) -> None:
    """Validate that at least two finite numeric inputs are provided."""

    if len(numbers) < 2:
        raise ValueError("At least two numbers are required.")

    for number in numbers:
        if isinstance(number, bool) or not isinstance(number, (int, float)):
            raise ValueError("All inputs must be numbers.")

        if isinstance(number, float) and not math.isfinite(number):
            raise ValueError("All inputs must be finite numbers.")

def _validate_result(result: Number) -> Number:
    """Ensure a calculation produces a supported finite result."""

    if isinstance(result, complex):
        raise ValueError("Complex results are not supported.")

    if isinstance(result, float) and not math.isfinite(result):
        raise ValueError("Calculation produced a non-finite result.")

    return result

# ------------------------------------------------------------------------------
# Operations
# ------------------------------------------------------------------------------
def add(a: Number, b: Number, *numbers: Number) -> Number:
    """Add two or more numbers."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    return _validate_result(sum(values))

def subtract(a: Number, b: Number, *numbers: Number) -> Number:
    """Subtract multiple numbers sequentially from the first number."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        result -= value

    return _validate_result(result)


def multiply(a: Number, b: Number, *numbers: Number) -> Number:
    """Multiply two or more numbers."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = 1

    for value in values:
        result *= value

    return _validate_result(result)


def divide(a: Number, b: Number, *numbers: Number) -> float:
    """Divide multiple numbers sequentially."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        if value == 0:
            raise ValueError("Cannot divide by zero.")

        result /= value

        if not math.isfinite(result):
            raise ValueError(
                "Division produced a non-finite result."
            )

    return result


def power(a: Number, b: Number, *numbers: Number) -> Number:
    """Raise numbers to successive powers from left to right."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    try:
        for value in values[1:]:
            result = result ** value

            if isinstance(result, complex):
                raise ValueError(
                    "Complex results are not supported."
                )

            if isinstance(result, float) and not math.isfinite(result):
                raise ValueError(
                    "Power calculation produced a non-finite result."
                )

    except OverflowError as exc:
        raise ValueError(
            "Power calculation resulted in an overflow."
        ) from exc

    return result

def root(a: Number, b: Number, *numbers: Number) -> float:
    """
    Calculate successive roots from left to right.

    Supports negative numbers when the root degree is an
    odd integer.

    Example:
        root(256, 2, 2) = sqrt(sqrt(256)) = 4
        root(-8, 3) = -2
    """

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for degree in values[1:]:

        if degree == 0:
            raise ValueError("Zero root degree is undefined.")

        if result == 0 and degree < 0:
            raise ValueError(
                "Cannot calculate a negative root of zero."
            )

        if result < 0:
            is_integer = (
                isinstance(degree, int)
                or degree.is_integer()
            )

            if not is_integer or int(degree) % 2 == 0:
                raise ValueError(
                    "Cannot calculate an even or fractional root "
                    "of a negative number using real numbers."
                )

        try:
            if result < 0:
                result = -((-result) ** (1 / degree))
            else:
                result = result ** (1 / degree)

        except OverflowError as exc:
            raise ValueError(
                "Root calculation resulted in an overflow."
            ) from exc

        _validate_result(result)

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

    return _validate_result(result)


def integer_division(a: Number, b: Number, *numbers: Number) -> Number:
    """Perform successive floor division operations."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        if value == 0:
            raise ValueError("Cannot divide by zero!")

        result //= value

    return _validate_result(result)


def percentage(a: Number, b: Number, *numbers: Number) -> float:
    """Divide all inputs sequentially, then multiply by 100."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        if value == 0:
            raise ValueError("Whole value cannot be zero!")

        result /= value

    return _validate_result(result * 100)

def absolute_difference(a: Number, b: Number, *numbers: Number) -> Number:
    """Subtract all inputs sequentially, then return the absolute difference."""

    values = (a, b) + numbers
    _validate_inputs(*values)

    result = a

    for value in values[1:]:
        result -= value

    return abs(result)

