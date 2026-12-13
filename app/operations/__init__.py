# app/operations.py

"""
Module: operations.py

This module contains basic arithmetic functions that perform addition, subtraction,
multiplication, and division of two numbers. These functions are foundational for
building more complex applications, such as calculators or financial tools.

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
These functions can be imported and used in other modules or integrated into APIs
to perform arithmetic operations based on user input.
"""

from typing import Union  # Import Union for type hinting multiple possible types

# Define a type alias for numbers that can be either int or float
Number = Union[int, float]

def add(a: Number, b: Number) -> Number:
    # Perform addition of a and b
    result = a + b
    return result

def subtract(a: Number, b: Number) -> Number:
    # Perform subtraction of b from a
    result = a - b
    return result

def multiply(a: Number, b: Number) -> Number:
    # Perform multiplication of a and b
    result = a * b
    return result

def divide(a: Number, b: Number) -> float:
    # Check if the divisor is zero to prevent division by zero
    if b == 0:
        # Raise a ValueError with a descriptive message
        raise ValueError("Cannot divide by zero!")
    # Perform division of a by b and return the result as a float
    result = a / b
    return result

def power(a: Number, b: Number) -> float: 
    # Raise a to the power of b
    result = a ** b
    return result 

def root (a: Number, b: Number) -> float: 
    # Calculate the b-th root of a
    if a < 0:
        raise ValueError("Cannot calculate root of a negative number!")
    if b == 0: 
        raise ValueError("Zero root is undefined!")
    result = a ** (1 / b)
    return result 

def modulus(a: Number, b: Number) -> float: 
    # Return the remainder of a divided by b
    if b == 0: 
        raise ValueError("Cannot divide by zero!")
    result = a % b
    return result

def integer_division(a: Number, b: Number) -> float: 
    # Perform floor division of a divided by b
    if b == 0: 
        raise ValueError("Cannot divide by zero!")
    result = a // b 
    return result 

def percentage(a: Number, b: Number) -> float: 
    # Calculate what percentage a is of b
    if b == 0: 
        raise ValueError("Whole value cannot be zero!")
    result = (a / b) * 100
    return result 

def absolute_difference(a: Number, b: Number) -> float: 
    # Return the absolute difference between two numbers 
    result = abs(a - b)
    return result

