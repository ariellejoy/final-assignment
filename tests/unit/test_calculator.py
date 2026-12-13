# tests/unit/test_calculator.py

import pytest  # Import the pytest framework for writing and running tests
from typing import Union  # Import Union for type hinting multiple possible types
from app.operations import (
    add,
    subtract,
    multiply,
    divide,
    power,
    root,
    modulus,
    integer_division,
    percentage,
    absolute_difference
)

# Define a type alias for numbers that can be either int or float
Number = Union[int, float]


# ---------------------------------------------
# Unit Tests for the 'add' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),           # Test adding two positive integers
        (-2, -3, -5),        # Test adding two negative integers
        (2.5, 3.5, 6.0),     # Test adding two positive floats
        (-2.5, 3.5, 1.0),    # Test adding a negative float and a positive float
        (0, 0, 0),            # Test adding zeros
    ],
    ids=[
        "add_two_positive_integers",
        "add_two_negative_integers",
        "add_two_positive_floats",
        "add_negative_and_positive_float",
        "add_zeros",
    ]
)
def test_add(a: Number, b: Number, expected: Number) -> None:
    """
    Test the 'add' function with various combinations of integers and floats.

    This parameterized test verifies that the 'add' function correctly adds two numbers,
    whether they are positive, negative, integers, or floats. By using parameterization,
    we can efficiently test multiple scenarios without redundant code.

    Parameters:
    - a (Number): The first number to add.
    - b (Number): The second number to add.
    - expected (Number): The expected result of the addition.

    Steps:
    1. Call the 'add' function with arguments 'a' and 'b'.
    2. Assert that the result is equal to 'expected'.

    Example:
    >>> test_add(2, 3, 5)
    >>> test_add(-2, -3, -5)
    """
    # Call the 'add' function with the provided arguments
    result = add(a, b)
    
    # Assert that the result of add(a, b) matches the expected value
    assert result == expected, f"Expected add({a}, {b}) to be {expected}, but got {result}"


# ---------------------------------------------
# Unit Tests for the 'subtract' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 2),           # Test subtracting a smaller positive integer from a larger one
        (-5, -3, -2),        # Test subtracting a negative integer from another negative integer
        (5.5, 2.5, 3.0),     # Test subtracting two positive floats
        (-5.5, -2.5, -3.0),  # Test subtracting two negative floats
        (0, 0, 0),            # Test subtracting zeros
    ],
    ids=[
        "subtract_two_positive_integers",
        "subtract_two_negative_integers",
        "subtract_two_positive_floats",
        "subtract_two_negative_floats",
        "subtract_zeros",
    ]
)
def test_subtract(a: Number, b: Number, expected: Number) -> None:
    """
    Test the 'subtract' function with various combinations of integers and floats.

    This parameterized test verifies that the 'subtract' function correctly subtracts the
    second number from the first, handling both positive and negative values, as well as
    integers and floats. Parameterization allows for comprehensive testing of multiple cases.

    Parameters:
    - a (Number): The number from which to subtract.
    - b (Number): The number to subtract.
    - expected (Number): The expected result of the subtraction.

    Steps:
    1. Call the 'subtract' function with arguments 'a' and 'b'.
    2. Assert that the result is equal to 'expected'.

    Example:
    >>> test_subtract(5, 3, 2)
    >>> test_subtract(-5, -3, -2)
    """
    # Call the 'subtract' function with the provided arguments
    result = subtract(a, b)
    
    # Assert that the result of subtract(a, b) matches the expected value
    assert result == expected, f"Expected subtract({a}, {b}) to be {expected}, but got {result}"


# ---------------------------------------------
# Unit Tests for the 'multiply' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 6),           # Test multiplying two positive integers
        (-2, 3, -6),         # Test multiplying a negative integer with a positive integer
        (2.5, 4.0, 10.0),    # Test multiplying two positive floats
        (-2.5, 4.0, -10.0),  # Test multiplying a negative float with a positive float
        (0, 5, 0),            # Test multiplying zero with a positive integer
    ],
    ids=[
        "multiply_two_positive_integers",
        "multiply_negative_and_positive_integer",
        "multiply_two_positive_floats",
        "multiply_negative_float_and_positive_float",
        "multiply_zero_and_positive_integer",
    ]
)
def test_multiply(a: Number, b: Number, expected: Number) -> None:
    """
    Test the 'multiply' function with various combinations of integers and floats.

    This parameterized test verifies that the 'multiply' function correctly multiplies two numbers,
    handling both positive and negative values, as well as integers and floats. Parameterization
    enables efficient testing of multiple scenarios in a concise manner.

    Parameters:
    - a (Number): The first number to multiply.
    - b (Number): The second number to multiply.
    - expected (Number): The expected result of the multiplication.

    Steps:
    1. Call the 'multiply' function with arguments 'a' and 'b'.
    2. Assert that the result is equal to 'expected'.

    Example:
    >>> test_multiply(2, 3, 6)
    >>> test_multiply(-2, 3, -6)
    """
    # Call the 'multiply' function with the provided arguments
    result = multiply(a, b)
    
    # Assert that the result of multiply(a, b) matches the expected value
    assert result == expected, f"Expected multiply({a}, {b}) to be {expected}, but got {result}"


# ---------------------------------------------
# Unit Tests for the 'divide' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (6, 3, 2.0),           # Test dividing two positive integers
        (-6, 3, -2.0),         # Test dividing a negative integer by a positive integer
        (6.0, 3.0, 2.0),       # Test dividing two positive floats
        (-6.0, 3.0, -2.0),     # Test dividing a negative float by a positive float
        (0, 5, 0.0),            # Test dividing zero by a positive integer
    ],
    ids=[
        "divide_two_positive_integers",
        "divide_negative_integer_by_positive_integer",
        "divide_two_positive_floats",
        "divide_negative_float_by_positive_float",
        "divide_zero_by_positive_integer",
    ]
)
def test_divide(a: Number, b: Number, expected: float) -> None:
    """
    Test the 'divide' function with various combinations of integers and floats.

    This parameterized test verifies that the 'divide' function correctly divides the first
    number by the second, handling both positive and negative values, as well as integers
    and floats. Parameterization allows for efficient and comprehensive testing across multiple cases.

    Parameters:
    - a (Number): The dividend.
    - b (Number): The divisor.
    - expected (float): The expected result of the division.

    Steps:
    1. Call the 'divide' function with arguments 'a' and 'b'.
    2. Assert that the result is equal to 'expected'.

    Example:
    >>> test_divide(6, 3, 2.0)
    >>> test_divide(-6, 3, -2.0)
    """
    # Call the 'divide' function with the provided arguments
    result = divide(a, b)
    
    # Assert that the result of divide(a, b) matches the expected value
    assert result == expected, f"Expected divide({a}, {b}) to be {expected}, but got {result}"


# ---------------------------------------------
# Negative Test Case: Division by Zero
# ---------------------------------------------

def test_divide_by_zero() -> None:
    """
    Test the 'divide' function with division by zero.

    This negative test case verifies that attempting to divide by zero raises a ValueError
    with the appropriate error message. It ensures that the application correctly handles
    invalid operations and provides meaningful feedback to the user.

    Steps:
    1. Attempt to call the 'divide' function with arguments 6 and 0, which should raise a ValueError.
    2. Use pytest's 'raises' context manager to catch the expected exception.
    3. Assert that the error message contains "Cannot divide by zero!".

    Example:
    >>> test_divide_by_zero()
    """
    # Use pytest's context manager to check for a ValueError when dividing by zero
    with pytest.raises(ValueError) as excinfo:
        # Attempt to divide 6 by 0, which should raise a ValueError
        divide(6, 0)
    
    # Assert that the exception message contains the expected error message
    assert "Cannot divide by zero." in str(excinfo.value), \
        f"Expected error message 'Cannot divide by zero!', but got '{excinfo.value}'"


# ---------------------------------------------
# Unit Tests for the 'power' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 8),
        (5, 2, 25),
        (-2, 3, -8),
        (-2, 2, 4),
        (2.5, 2, 6.25),
        (10, 0, 1),
    ],
    ids=[
        "power_positive_integer",
        "power_square",
        "power_negative_odd_exponent",
        "power_negative_even_exponent",
        "power_decimal_base",
        "power_zero_exponent",
    ]
)
def test_power(a, b, expected, *numbers) -> None:
    """Test the power function with different numeric inputs."""

    result = power(a, b, *numbers)

    assert result == pytest.approx(expected)


def test_power_rejects_complex_results() -> None:
    """Test that power rejects complex results."""

    with pytest.raises(ValueError, match="Complex results are not supported"):
        power(-2, 0.5)


def test_power_overflow() -> None:
    """Test that power handles floating-point overflow."""

    with pytest.raises(ValueError, match="overflow"):
        power(10.0, 10000.0)


# ---------------------------------------------
# Unit Tests for the 'root' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (256, 2, 16),
        (27, 3, 3),
        (81, 4, 3),
        (625, 4, 5),
        (100, 2, 10),
        (32, 5, 2),
    ],
    ids=[
        "square_root_256",
        "cube_root_27",
        "fourth_root_81",
        "fourth_root_625",
        "square_root_100",
        "fifth_root_32",
    ]
)
def test_root(a: Number, b: Number, expected: Number) -> None:
    """Test the root function with different numeric inputs."""

    result = root(a, b)

    assert result == pytest.approx(expected)


def test_root_zero_degree() -> None:
    """Test that a zero root degree raises ValueError."""

    with pytest.raises(ValueError, match="Zero root degree is undefined"):
        root(16, 0)


def test_root_even_root_of_negative_number() -> None:
    """Test that even roots of negative numbers are rejected."""

    with pytest.raises(ValueError, match="even or fractional root"):
        root(-16, 2)


def test_root_fractional_root_of_negative_number() -> None:
    """Test that fractional roots of negative numbers are rejected."""

    with pytest.raises(ValueError, match="even or fractional root"):
        root(-16, 2.5)


def test_root_negative_degree_of_zero() -> None:
    """Test that negative roots of zero are rejected."""

    with pytest.raises(ValueError, match="negative root of zero"):
        root(0, -2)


# ---------------------------------------------
# Unit Tests for the 'modulus' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 3, 1),
        (20, 6, 2),
        (15, 5, 0),
        (-10, 3, 2),
        (10, -3, -2),
        (10.5, 3, 1.5),
    ],
    ids=[
        "modulus_positive_integers",
        "modulus_multiple",
        "modulus_exact_division",
        "modulus_negative_dividend",
        "modulus_negative_divisor",
        "modulus_decimal_numbers",
    ]
)
def test_modulus(a, b, expected, *numbers) -> None:
    """Test modulus calculations with different numeric inputs."""

    result = modulus(a, b, *numbers)

    assert result == pytest.approx(expected)


def test_modulus_by_zero() -> None:
    """Test that modulus by zero raises ValueError."""

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        modulus(10, 0)


def test_modulus_by_zero_in_multiple_inputs() -> None:
    """Test that zero is detected in subsequent modulus operations."""

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        modulus(100, 5, 0)


# ---------------------------------------------
# Unit Tests for the 'integer_division' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 3, 3),
        (20, 5, 4),
        (-10, 3, -4),
        (10, -3, -4),
        (100, 5, 20),
        (10.5, 2, 5.0),
    ],
    ids=[
        "integer_division_positive",
        "integer_division_exact",
        "integer_division_negative_dividend",
        "integer_division_negative_divisor",
        "integer_division_large_numbers",
        "integer_division_decimals",
    ]
)
def test_integer_division(a, b, expected, *numbers) -> None:
    """Test integer division with different numeric inputs."""

    result = integer_division(a, b, *numbers)

    assert result == expected


def test_integer_division_by_zero() -> None:
    """Test that integer division by zero raises ValueError."""

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        integer_division(10, 0)


def test_integer_division_by_zero_in_multiple_inputs() -> None:
    """Test that zero is detected in subsequent divisions."""

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        integer_division(100, 5, 0)


# ---------------------------------------------
# Unit Tests for the 'percentage' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (50, 200, 25),
        (25, 100, 25),
        (10, 20, 50),
        (75, 150, 50),
        (10.5, 20, 52.5),
        (-50, 200, -25),
    ],
    ids=[
        "percentage_25",
        "percentage_25_of_100",
        "percentage_50",
        "percentage_50_of_150",
        "percentage_decimal_numbers",
        "percentage_negative_number",
    ]
)
def test_percentage(a, b, expected, *numbers) -> None:
    """Test percentage calculations with different numeric inputs."""

    result = percentage(a, b, *numbers)

    assert result == pytest.approx(expected)


def test_percentage_by_zero() -> None:
    """Test that percentage with a zero divisor raises ValueError."""

    with pytest.raises(ValueError, match="Whole value cannot be zero"):
        percentage(50, 0)


def test_percentage_by_zero_in_multiple_inputs() -> None:
    """Test that zero is detected in subsequent percentage divisions."""

    with pytest.raises(ValueError, match="Whole value cannot be zero"):
        percentage(100, 2, 0)


# ---------------------------------------------
# Unit Tests for the 'absolute_difference' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 5, 5),
        (5, 10, 5),
        (-10, -5, 5),
        (-10, 5, 15),
        (10.5, 3.2, 7.3),
        (0, 0, 0),
    ],
    ids=[
        "absolute_difference_positive",
        "absolute_difference_reverse_order",
        "absolute_difference_negative_numbers",
        "absolute_difference_mixed_signs",
        "absolute_difference_decimals",
        "absolute_difference_zeros",
    ]
)
def test_absolute_difference(a, b, expected, *numbers) -> None:
    """Test absolute difference with different numeric inputs."""

    result = absolute_difference(a, b, *numbers)

    assert result == pytest.approx(expected)