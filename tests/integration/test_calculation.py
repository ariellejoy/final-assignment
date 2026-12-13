import pytest
import uuid

from app.models.calculation import (
    Calculation,
    Addition,
    Subtraction,
    Multiplication,
    Division,
    Power,
    Root,
    Modulus,
    IntegerDivision,
    Percentage,
    AbsoluteDifference,
)

# Helper function to create a dummy user_id for testing.
def dummy_user_id():
    return uuid.uuid4()

def test_addition_get_result():
    """
    Test that Addition.get_result returns the correct sum.
    """
    inputs = [10, 5, 3.5]
    addition = Addition(user_id=dummy_user_id(), inputs=inputs)
    result = addition.get_result()
    assert result == sum(inputs), f"Expected {sum(inputs)}, got {result}"

def test_subtraction_get_result():
    """
    Test that Subtraction.get_result returns the correct difference.
    """
    inputs = [20, 5, 3]
    subtraction = Subtraction(user_id=dummy_user_id(), inputs=inputs)
    # Expected: 20 - 5 - 3 = 12
    result = subtraction.get_result()
    assert result == 12, f"Expected 12, got {result}"

def test_multiplication_get_result():
    """
    Test that Multiplication.get_result returns the correct product.
    """
    inputs = [2, 3, 4]
    multiplication = Multiplication(user_id=dummy_user_id(), inputs=inputs)
    result = multiplication.get_result()
    assert result == 24, f"Expected 24, got {result}"

def test_division_get_result():
    """
    Test that Division.get_result returns the correct quotient.
    """
    inputs = [100, 2, 5]
    division = Division(user_id=dummy_user_id(), inputs=inputs)
    # Expected: 100 / 2 / 5 = 10
    result = division.get_result()
    assert result == 10, f"Expected 10, got {result}"

def test_division_by_zero():
    """
    Test that Division.get_result raises ValueError when dividing by zero.
    """
    inputs = [50, 0, 5]
    division = Division(user_id=dummy_user_id(), inputs=inputs)
    with pytest.raises(ValueError, match="Cannot divide by zero."):
        division.get_result()

def test_calculation_factory_addition():
    """
    Test the Calculation.create factory method for addition.
    """
    inputs = [1, 2, 3]
    calc = Calculation.create(
        calculation_type='addition',
        user_id=dummy_user_id(),
        inputs=inputs,
    )
    # Check that the returned instance is an Addition.
    assert isinstance(calc, Addition), "Factory did not return an Addition instance."
    assert calc.get_result() == sum(inputs), "Incorrect addition result."

def test_calculation_factory_subtraction():
    """
    Test the Calculation.create factory method for subtraction.
    """
    inputs = [10, 4]
    calc = Calculation.create(
        calculation_type='subtraction',
        user_id=dummy_user_id(),
        inputs=inputs,
    )
    # Expected: 10 - 4 = 6
    assert isinstance(calc, Subtraction), "Factory did not return a Subtraction instance."
    assert calc.get_result() == 6, "Incorrect subtraction result."

def test_calculation_factory_multiplication():
    """
    Test the Calculation.create factory method for multiplication.
    """
    inputs = [3, 4, 2]
    calc = Calculation.create(
        calculation_type='multiplication',
        user_id=dummy_user_id(),
        inputs=inputs,
    )
    # Expected: 3 * 4 * 2 = 24
    assert isinstance(calc, Multiplication), "Factory did not return a Multiplication instance."
    assert calc.get_result() == 24, "Incorrect multiplication result."

def test_calculation_factory_division():
    """
    Test the Calculation.create factory method for division.
    """
    inputs = [100, 2, 5]
    calc = Calculation.create(
        calculation_type='division',
        user_id=dummy_user_id(),
        inputs=inputs,
    )
    # Expected: 100 / 2 / 5 = 10
    assert isinstance(calc, Division), "Factory did not return a Division instance."
    assert calc.get_result() == 10, "Incorrect division result."

def test_calculation_factory_invalid_type():
    """
    Test that Calculation.create raises a ValueError for an unsupported calculation type.
    """
    with pytest.raises(ValueError, match="Unsupported calculation type"):
        Calculation.create(
            calculation_type='bad',  # unsupported type
            user_id=dummy_user_id(),
            inputs=[10, 3],
        )

def test_invalid_inputs_for_addition():
    """
    Test that providing non-list inputs to Addition.get_result raises a ValueError.
    """
    addition = Addition(user_id=dummy_user_id(), inputs="not-a-list")
    with pytest.raises(ValueError, match="Inputs must be a list of numbers."):
        addition.get_result()

def test_invalid_inputs_for_subtraction():
    """
    Test that providing fewer than two numbers to Subtraction.get_result raises a ValueError.
    """
    subtraction = Subtraction(user_id=dummy_user_id(), inputs=[10])
    with pytest.raises(ValueError, match="At least two numbers are required."):
        subtraction.get_result()

def test_invalid_inputs_for_division():
    """
    Test that providing fewer than two numbers to Division.get_result raises a ValueError.
    """
    division = Division(user_id=dummy_user_id(), inputs=[10])
    with pytest.raises(ValueError, match="At least two numbers are required."):
        division.get_result()

def test_power_get_result():
    """Test that Power.get_result returns the correct result."""

    power = Power(
        user_id=dummy_user_id(),
        inputs=[2, 3]
    )

    assert power.get_result() == 8

def test_root_get_result():
    """Test that Root.get_result returns the correct root."""

    root = Root(
        user_id=dummy_user_id(),
        inputs=[256, 2]
    )

    assert root.get_result() == 16

def test_modulus_get_result():
    """Test that Modulus.get_result returns the correct remainder."""

    modulus = Modulus(
        user_id=dummy_user_id(),
        inputs=[20, 6]
    )

    assert modulus.get_result() == 2

def test_integer_division_get_result():
    """Test that IntegerDivision.get_result returns the correct quotient."""

    integer_division = IntegerDivision(
        user_id=dummy_user_id(),
        inputs=[20, 6]
    )

    assert integer_division.get_result() == 3

def test_percentage_get_result():
    """Test that Percentage.get_result returns the correct percentage."""

    percentage = Percentage(
        user_id=dummy_user_id(),
        inputs=[50, 200]
    )

    assert percentage.get_result() == 25

def test_absolute_difference_get_result():
    """Test that AbsoluteDifference returns the correct difference."""

    absolute_difference = AbsoluteDifference(
        user_id=dummy_user_id(),
        inputs=[20, 5]
    )

    assert absolute_difference.get_result() == 15

@pytest.mark.parametrize(
    "calculation_type, expected_class, inputs, expected_result",
    [
        ("power", Power, [2, 3], 8),
        ("root", Root, [256, 2], 16),
        ("modulus", Modulus, [20, 6], 2),
        ("integer_division", IntegerDivision, [20, 6], 3),
        ("percentage", Percentage, [50, 200], 25),
        ("absolute_difference", AbsoluteDifference, [20, 5], 15),
    ]
)
def test_calculation_factory_new_operations(
    calculation_type,
    expected_class,
    inputs,
    expected_result
):
    """Test factory creation for all newly supported operations."""

    calc = Calculation.create(
        calculation_type=calculation_type,
        user_id=dummy_user_id(),
        inputs=inputs
    )

    assert isinstance(calc, expected_class)
    assert calc.get_result() == expected_result

def test_power_with_zero_exponent():
    """Test that a nonzero number raised to zero equals one."""

    power = Power(
        user_id=dummy_user_id(),
        inputs=[5, 0]
    )

    assert power.get_result() == 1

def test_power_with_negative_exponent():
    """Test power calculations with negative exponents."""

    power = Power(
        user_id=dummy_user_id(),
        inputs=[2, -2]
    )

    assert power.get_result() == 0.25

def test_root_with_negative_input():
    """Test that an even root of a negative number is rejected."""

    root = Root(
        user_id=dummy_user_id(),
        inputs=[-16, 2]
    )

    with pytest.raises(ValueError):
        root.get_result()

def test_root_with_zero_degree():
    """Test that a root calculation with zero degree is rejected."""

    root = Root(
        user_id=dummy_user_id(),
        inputs=[16, 0]
    )

    with pytest.raises(ValueError):
        root.get_result()

def test_modulus_with_negative_input():
    """Test modulus calculations involving negative numbers."""

    modulus = Modulus(
        user_id=dummy_user_id(),
        inputs=[-20, 6]
    )

    assert modulus.get_result() == 4

def test_integer_division_with_negative_input():
    """Test integer division involving negative numbers."""

    integer_division = IntegerDivision(
        user_id=dummy_user_id(),
        inputs=[-20, 6]
    )

    assert integer_division.get_result() == -4

def test_absolute_difference_with_reversed_inputs():
    """Test absolute difference regardless of input order."""

    absolute_difference = AbsoluteDifference(
        user_id=dummy_user_id(),
        inputs=[5, 20]
    )

    assert absolute_difference.get_result() == 15

def test_modulus_by_zero():
    """Test that modulus by zero raises ValueError."""

    modulus = Modulus(
        user_id=dummy_user_id(),
        inputs=[20, 0]
    )

    with pytest.raises(ValueError):
        modulus.get_result()

def test_integer_division_by_zero():
    """Test that integer division by zero raises ValueError."""

    integer_division = IntegerDivision(
        user_id=dummy_user_id(),
        inputs=[20, 0]
    )

    with pytest.raises(ValueError):
        integer_division.get_result()

def test_percentage_with_zero_denominator():
    """Test that percentage calculations with a zero denominator fail."""

    percentage = Percentage(
        user_id=dummy_user_id(),
        inputs=[50, 0]
    )

    with pytest.raises(ValueError):
        percentage.get_result()

@pytest.mark.parametrize(
    "calculation_class",
    [
        Power,
        Root,
        Modulus,
        IntegerDivision,
        Percentage,
        AbsoluteDifference,
    ]
)
def test_new_operations_reject_non_list_inputs(calculation_class):
    """Test that new operations reject non-list inputs."""

    calculation = calculation_class(
        user_id=dummy_user_id(),
        inputs="invalid"
    )

    with pytest.raises(
        ValueError,
        match="Inputs must be a list of numbers."
    ):
        calculation.get_result()

@pytest.mark.parametrize(
    "calculation_class",
    [
        Power,
        Root,
        Modulus,
        IntegerDivision,
        Percentage,
        AbsoluteDifference,
    ]
)
def test_new_operations_reject_insufficient_inputs(calculation_class):
    """Test that new operations require at least two inputs."""

    calculation = calculation_class(
        user_id=dummy_user_id(),
        inputs=[10]
    )

    with pytest.raises(
        ValueError,
        match="At least two numbers are required."
    ):
        calculation.get_result()

@pytest.mark.parametrize(
    "calculation_type, expected_class",
    [
        ("POWER", Power),
        (" Root ", Root),
        ("MODULUS", Modulus),
        (" Integer_Division ", IntegerDivision),
        ("Percentage", Percentage),
        (" ABSOLUTE_DIFFERENCE ", AbsoluteDifference),
    ]
)
def test_calculation_factory_normalizes_new_operation_types(
    calculation_type,
    expected_class
):
    """Test that the factory normalizes calculation type names."""

    calc = Calculation.create(
        calculation_type=calculation_type,
        user_id=dummy_user_id(),
        inputs=[10, 2]
    )

    assert isinstance(calc, expected_class)