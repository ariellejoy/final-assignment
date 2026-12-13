
import pytest
import uuid
from uuid import uuid4
from pydantic import ValidationError
from unittest.mock import patch

from app.models.calculation import Calculation, Addition, Subtraction, Multiplication, Division

from app.schemas.calculation import CalculationBase, CalculationUpdate, CalculationType

# A test user ID for creating calculation objects
TEST_USER_ID = uuid.uuid4()

def test_create_addition():
    calculation = Calculation.create(
        calculation_type="addition",
        user_id=TEST_USER_ID,
        inputs=[10, 5]
    )

    assert calculation.get_result() == 15

def test_create_subtraction():
    calculation = Calculation.create(
        calculation_type="subtraction",
        user_id=TEST_USER_ID,
        inputs=[10, 5]
    )

    assert calculation.get_result() == 5

def test_create_multiplication():
    calculation = Calculation.create(
        calculation_type="multiplication",
        user_id=TEST_USER_ID,
        inputs=[10, 5]
    )

    assert calculation.get_result() == 50

def test_create_division():
    calculation = Calculation.create(
        calculation_type="division",
        user_id=TEST_USER_ID,
        inputs=[10, 2]
    )

    assert calculation.get_result() == 5

def test_unsupported_calculation_type(self):
    with pytest.raises(ValueError, match="Unsupported calculation type"):
        Calculation.create(
            calculation_type="exponentiation",
            user_id=TEST_USER_ID,
            inputs=[2, 3]
        )

def test_inputs_must_be_a_list(self):
    calculation = Calculation.create(
        calculation_type="addition",
        user_id=TEST_USER_ID,
        inputs="10,5"
    )

    with pytest.raises(ValueError, match="Inputs must be a list"):
        calculation.get_result()

def test_inputs_must_contain_at_least_two_numbers():
    calculation = Calculation.create(
        calculation_type="addition",
        user_id=TEST_USER_ID,
        inputs=[10]
    )

    with pytest.raises(ValueError, match="At least two numbers are required."):
        calculation.get_result()

def test_division_by_zero(self):
    calculation = Calculation.create(
        calculation_type="division",
        user_id=TEST_USER_ID,
        inputs=[10, 0]
    )

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculation.get_result()

def test_multiple_number_addition():
    calculation = Calculation.create(
        calculation_type="addition",
        user_id=TEST_USER_ID,
        inputs=[10, 5, 3, 2]
    )

    assert calculation.get_result() == 20

def test_multiple_number_subtraction():
    calculation = Calculation.create(
        calculation_type="subtraction",
        user_id=TEST_USER_ID,
        inputs=[20, 5, 3]
    )

    assert calculation.get_result() == 12

def test_multiple_number_division():
    calculation = Calculation.create(
        calculation_type="division",
        user_id=TEST_USER_ID,
        inputs=[100, 2, 5]
    )

    assert calculation.get_result() == 10

@pytest.mark.parametrize(
    "calculation_type, inputs, expected",
    [
        ("addition", [10, 5], 15),
        ("subtraction", [10, 5], 5),
        ("multiplication", [10, 5], 50),
        ("division", [10, 2], 5),
        ("addition", [10, 5, 3], 18),
        ("subtraction", [20, 5, 3], 12),
        ("multiplication", [2, 3, 4], 24),
        ("division", [100, 2, 5], 10),
    ]
)
def test_calculation_results(calculation_type, inputs, expected):
    """Test that each calculation type produces the correct result."""

    calculation = Calculation.create(
        calculation_type=calculation_type,
        user_id=TEST_USER_ID,
        inputs=inputs
    )

    assert calculation.get_result() == expected

def test_calculation_type_is_case_insensitive():
    """Test that calculation types accept uppercase letters."""

    calculation = Calculation.create(
        calculation_type="ADDITION",
        user_id=TEST_USER_ID,
        inputs=[10, 5]
    )

    assert calculation.get_result() == 15

def test_unsupported_calculation_type():
    """Test that unsupported calculation types raise ValueError."""

    with pytest.raises(ValueError, match="Unsupported calculation type"):
        Calculation.create(
            calculation_type="exponentiation",
            user_id=TEST_USER_ID,
            inputs=[2, 3]
        )

@pytest.mark.parametrize(
    "inputs",
    [
        "10,5",
        10,
        None
    ]
)
def test_inputs_must_be_a_list(inputs):
    """Test that inputs must be provided as a list."""

    calculation = Calculation.create(
        calculation_type="addition",
        user_id=TEST_USER_ID,
        inputs=inputs
    )

    with pytest.raises(ValueError, match="Inputs must be a list"):
        calculation.get_result()


@pytest.mark.parametrize(
    "inputs",
    [
        [],
        [10]
    ]
)
def test_at_least_two_inputs_are_required(inputs):
    """Test that calculations require at least two inputs."""

    calculation = Calculation.create(
        calculation_type="addition",
        user_id=TEST_USER_ID,
        inputs=inputs
    )

    with pytest.raises(ValueError, match="At least two numbers"):
        calculation.get_result()

def test_division_by_zero():
    """Test that division by zero raises ValueError."""

    calculation = Calculation.create(
        calculation_type="division",
        user_id=TEST_USER_ID,
        inputs=[10, 0]
    )

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculation.get_result()

def test_division_by_zero_in_multiple_inputs():
    """Test that zero is detected in any denominator."""

    calculation = Calculation.create(
        calculation_type="division",
        user_id=TEST_USER_ID,
        inputs=[100, 2, 0]
    )

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculation.get_result()

def test_negative_numbers():
    """Test that calculations support negative numbers."""

    calculation = Calculation.create(
        calculation_type="addition",
        user_id=TEST_USER_ID,
        inputs=[-10, 5]
    )

    assert calculation.get_result() == -5

def test_decimal_numbers():
    """Test that calculations support decimal values."""

    calculation = Calculation.create(
        calculation_type="addition",
        user_id=TEST_USER_ID,
        inputs=[10.5, 3.5]
    )

    assert calculation.get_result() == 14.0

def test_addition():
    calculation = Addition(inputs=[10, 5, 2])

    assert calculation.get_result() == 17

def test_subtraction():
    calculation = Subtraction(inputs=[10, 5, 2])

    assert calculation.get_result() == 3

def test_multiplication():
    calculation = Multiplication(inputs=[2, 3, 4])

    assert calculation.get_result() == 24

def test_division():
    calculation = Division(inputs=[100, 5, 2])

    assert calculation.get_result() == 10

def test_division_by_zero():
    calculation = Division(inputs=[10, 0])

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculation.get_result()

def test_calculation_requires_at_least_two_inputs():
    with pytest.raises(ValidationError):
        CalculationBase(
            type="addition",
            inputs=[10]
        )

def test_calculation_rejects_invalid_operation():
    with pytest.raises(ValidationError):
        CalculationBase(
            type="exponentiation",
            inputs=[2, 3]
        )

def test_calculation_rejects_non_list_inputs():
    with pytest.raises(ValidationError):
        CalculationBase(
            type="addition",
            inputs=10
        )

def test_calculation_rejects_division_by_zero():
    calculation = Calculation.create(
        calculation_type="division",
        user_id=TEST_USER_ID,
        inputs=[10, 0]
    )

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculation.get_result()

def test_calculation_accepts_valid_inputs():
    calculation = CalculationBase(
        type="addition",
        inputs=[10, 5]
    )

    assert calculation.type == CalculationType.ADDITION
    assert calculation.inputs == [10, 5]

def test_calculation_type_is_case_insensitive():
    calculation = CalculationBase(
        type="ADDITION",
        inputs=[10, 5]
    )

    assert calculation.type == CalculationType.ADDITION

def test_calculation_update_accepts_valid_inputs():
    update = CalculationUpdate(
        inputs=[20, 5]
    )

    assert update.inputs == [20, 5]

def test_calculation_update_rejects_insufficient_inputs():
    with pytest.raises(ValidationError):
        CalculationUpdate(
            inputs=[10]
        )

def test_calculation_update_allows_empty_update():
    update = CalculationUpdate()

    assert update.inputs is None

def test_factory_creates_addition():
    user_id = uuid4()

    calculation = Calculation.create(
        calculation_type="addition",
        user_id=user_id,
        inputs=[10, 5]
    )

    assert isinstance(calculation, Addition)
    assert calculation.user_id == user_id
    assert calculation.get_result() == 15

def test_factory_creates_subtraction():
    calculation = Calculation.create(
        calculation_type="subtraction",
        user_id=uuid4(),
        inputs=[10, 5]
    )

    assert isinstance(calculation, Subtraction)
    assert calculation.get_result() == 5

def test_factory_creates_multiplication():
    calculation = Calculation.create(
        calculation_type="multiplication",
        user_id=uuid4(),
        inputs=[10, 5]
    )

    assert isinstance(calculation, Multiplication)
    assert calculation.get_result() == 50

def test_factory_creates_division():
    calculation = Calculation.create(
        calculation_type="division",
        user_id=uuid4(),
        inputs=[10, 2]
    )

    assert isinstance(calculation, Division)
    assert calculation.get_result() == 5

def test_factory_rejects_unsupported_operation():
    with pytest.raises(ValueError, match="Unsupported calculation type"):
        Calculation.create(
            calculation_type="exponentiation",
            user_id=uuid4(),
            inputs=[2, 3]
        )

# ------------------------------------------------------------------------------
# Power Tests
# ------------------------------------------------------------------------------

def test_create_power():
    calculation = Calculation.create(
        calculation_type="power",
        user_id=TEST_USER_ID,
        inputs=[2, 3]
    )

    assert calculation.get_result() == 8


def test_multiple_number_power():
    calculation = Calculation.create(
        calculation_type="power",
        user_id=TEST_USER_ID,
        inputs=[2, 3, 2]
    )

    assert calculation.get_result() == 64


def test_power_with_negative_exponent():
    calculation = Calculation.create(
        calculation_type="power",
        user_id=TEST_USER_ID,
        inputs=[2, -2]
    )

    assert calculation.get_result() == 0.25


def test_power_rejects_complex_result():
    calculation = Calculation.create(
        calculation_type="power",
        user_id=TEST_USER_ID,
        inputs=[-2, 0.5]
    )

    with pytest.raises(ValueError, match="Complex results are not supported"):
        calculation.get_result()

def test_power_overflow():
    from app.operations import power

    with pytest.raises(
        ValueError,
        match="Power calculation resulted in an overflow."
    ):
        power(10.0, 10000.0)

# ------------------------------------------------------------------------------
# Root Tests
# ------------------------------------------------------------------------------

def test_create_root():
    calculation = Calculation.create(
        calculation_type="root",
        user_id=TEST_USER_ID,
        inputs=[256, 2]
    )

    assert calculation.get_result() == 16


def test_multiple_number_root():
    calculation = Calculation.create(
        calculation_type="root",
        user_id=TEST_USER_ID,
        inputs=[256, 2, 2]
    )

    assert calculation.get_result() == 4


def test_root_of_negative_number():
    calculation = Calculation.create(
        calculation_type="root",
        user_id=TEST_USER_ID,
        inputs=[-8, 3]
    )

    assert calculation.get_result() == pytest.approx(-2)


def test_root_with_zero_degree():
    calculation = Calculation.create(
        calculation_type="root",
        user_id=TEST_USER_ID,
        inputs=[16, 0]
    )

    with pytest.raises(ValueError, match="Zero root degree is undefined"):
        calculation.get_result()


def test_even_root_of_negative_number():
    calculation = Calculation.create(
        calculation_type="root",
        user_id=TEST_USER_ID,
        inputs=[-16, 2]
    )

    with pytest.raises(ValueError, match="even or fractional root"):
        calculation.get_result()


def test_fractional_root_of_negative_number():
    calculation = Calculation.create(
        calculation_type="root",
        user_id=TEST_USER_ID,
        inputs=[-16, 2.5]
    )

    with pytest.raises(ValueError, match="even or fractional root"):
        calculation.get_result()


def test_negative_root_of_zero():
    calculation = Calculation.create(
        calculation_type="root",
        user_id=TEST_USER_ID,
        inputs=[0, -2]
    )

    with pytest.raises(ValueError, match="negative root of zero"):
        calculation.get_result()


# ------------------------------------------------------------------------------
# Modulus Tests
# ------------------------------------------------------------------------------

def test_create_modulus():
    calculation = Calculation.create(
        calculation_type="modulus",
        user_id=TEST_USER_ID,
        inputs=[10, 3]
    )

    assert calculation.get_result() == 1


def test_multiple_number_modulus():
    calculation = Calculation.create(
        calculation_type="modulus",
        user_id=TEST_USER_ID,
        inputs=[20, 6, 3]
    )

    assert calculation.get_result() == 2


def test_modulus_by_zero():
    calculation = Calculation.create(
        calculation_type="modulus",
        user_id=TEST_USER_ID,
        inputs=[10, 0]
    )

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculation.get_result()


def test_modulus_by_zero_in_multiple_inputs():
    calculation = Calculation.create(
        calculation_type="modulus",
        user_id=TEST_USER_ID,
        inputs=[100, 5, 0]
    )

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculation.get_result()


def test_modulus_with_negative_numbers():
    calculation = Calculation.create(
        calculation_type="modulus",
        user_id=TEST_USER_ID,
        inputs=[-10, 3]
    )

    assert calculation.get_result() == 2


# ------------------------------------------------------------------------------
# Integer Division Tests
# ------------------------------------------------------------------------------

def test_create_integer_division():
    calculation = Calculation.create(
        calculation_type="integer_division",
        user_id=TEST_USER_ID,
        inputs=[10, 3]
    )

    assert calculation.get_result() == 3


def test_multiple_number_integer_division():
    calculation = Calculation.create(
        calculation_type="integer_division",
        user_id=TEST_USER_ID,
        inputs=[100, 5, 2]
    )

    assert calculation.get_result() == 10


def test_integer_division_by_zero():
    calculation = Calculation.create(
        calculation_type="integer_division",
        user_id=TEST_USER_ID,
        inputs=[10, 0]
    )

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculation.get_result()


def test_integer_division_by_zero_in_multiple_inputs():
    calculation = Calculation.create(
        calculation_type="integer_division",
        user_id=TEST_USER_ID,
        inputs=[100, 5, 0]
    )

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculation.get_result()


def test_integer_division_with_negative_numbers():
    calculation = Calculation.create(
        calculation_type="integer_division",
        user_id=TEST_USER_ID,
        inputs=[-10, 3]
    )

    assert calculation.get_result() == -4


# ------------------------------------------------------------------------------
# Percentage Tests
# ------------------------------------------------------------------------------

def test_create_percentage():
    calculation = Calculation.create(
        calculation_type="percentage",
        user_id=TEST_USER_ID,
        inputs=[50, 200]
    )

    assert calculation.get_result() == 25


def test_multiple_number_percentage():
    calculation = Calculation.create(
        calculation_type="percentage",
        user_id=TEST_USER_ID,
        inputs=[50, 200, 2]
    )

    assert calculation.get_result() == 12.5


def test_percentage_by_zero():
    calculation = Calculation.create(
        calculation_type="percentage",
        user_id=TEST_USER_ID,
        inputs=[50, 0]
    )

    with pytest.raises(ValueError, match="Whole value cannot be zero"):
        calculation.get_result()


def test_percentage_by_zero_in_multiple_inputs():
    calculation = Calculation.create(
        calculation_type="percentage",
        user_id=TEST_USER_ID,
        inputs=[100, 2, 0]
    )

    with pytest.raises(ValueError, match="Whole value cannot be zero"):
        calculation.get_result()


def test_percentage_with_decimal_numbers():
    calculation = Calculation.create(
        calculation_type="percentage",
        user_id=TEST_USER_ID,
        inputs=[10.5, 20]
    )

    assert calculation.get_result() == 52.5


# ------------------------------------------------------------------------------
# Absolute Difference Tests
# ------------------------------------------------------------------------------

def test_create_absolute_difference():
    calculation = Calculation.create(
        calculation_type="absolute_difference",
        user_id=TEST_USER_ID,
        inputs=[10, 5]
    )

    assert calculation.get_result() == 5


def test_multiple_number_absolute_difference():
    calculation = Calculation.create(
        calculation_type="absolute_difference",
        user_id=TEST_USER_ID,
        inputs=[20, 5, 3]
    )

    assert calculation.get_result() == 12


def test_absolute_difference_with_negative_result():
    calculation = Calculation.create(
        calculation_type="absolute_difference",
        user_id=TEST_USER_ID,
        inputs=[5, 10]
    )

    assert calculation.get_result() == 5


def test_absolute_difference_with_negative_numbers():
    calculation = Calculation.create(
        calculation_type="absolute_difference",
        user_id=TEST_USER_ID,
        inputs=[-10, -5]
    )

    assert calculation.get_result() == 5


def test_absolute_difference_with_decimal_numbers():
    calculation = Calculation.create(
        calculation_type="absolute_difference",
        user_id=TEST_USER_ID,
        inputs=[10.5, 3.2]
    )

    assert calculation.get_result() == pytest.approx(7.3)


# ------------------------------------------------------------------------------
# Parameterized Tests for Remaining Operations
# ------------------------------------------------------------------------------

@pytest.mark.parametrize(
    "calculation_type, inputs, expected",
    [
        ("power", [2, 3], 8),
        ("power", [2, 3, 2], 64),
        ("root", [256, 2], 16),
        ("root", [256, 2, 2], 4),
        ("modulus", [20, 6], 2),
        ("integer_division", [100, 5, 2], 10),
        ("percentage", [50, 200], 25),
        ("absolute_difference", [20, 5, 3], 12),
    ]
)
def test_remaining_calculation_results(
    calculation_type,
    inputs,
    expected
):
    """Test that remaining calculation types produce correct results."""

    calculation = Calculation.create(
        calculation_type=calculation_type,
        user_id=TEST_USER_ID,
        inputs=inputs
    )

    assert calculation.get_result() == expected

# ------------------------------------------------------------------------------
# Factory Tests for Remaining Operations
# ------------------------------------------------------------------------------

def test_factory_creates_power():
    from app.models.calculation import Power

    calculation = Calculation.create(
        calculation_type="power",
        user_id=TEST_USER_ID,
        inputs=[2, 3]
    )

    assert isinstance(calculation, Power)
    assert calculation.get_result() == 8


def test_factory_creates_root():
    from app.models.calculation import Root

    calculation = Calculation.create(
        calculation_type="root",
        user_id=TEST_USER_ID,
        inputs=[256, 2]
    )

    assert isinstance(calculation, Root)
    assert calculation.get_result() == 16


def test_factory_creates_modulus():
    from app.models.calculation import Modulus

    calculation = Calculation.create(
        calculation_type="modulus",
        user_id=TEST_USER_ID,
        inputs=[10, 3]
    )

    assert isinstance(calculation, Modulus)
    assert calculation.get_result() == 1

def test_factory_creates_integer_division():
    from app.models.calculation import IntegerDivision

    calculation = Calculation.create(
        calculation_type="integer_division",
        user_id=TEST_USER_ID,
        inputs=[10, 3]
    )

    assert isinstance(calculation, IntegerDivision)
    assert calculation.get_result() == 3


def test_factory_creates_percentage():
    from app.models.calculation import Percentage

    calculation = Calculation.create(
        calculation_type="percentage",
        user_id=TEST_USER_ID,
        inputs=[50, 200]
    )

    assert isinstance(calculation, Percentage)
    assert calculation.get_result() == 25


def test_factory_creates_absolute_difference():
    from app.models.calculation import AbsoluteDifference

    calculation = Calculation.create(
        calculation_type="absolute_difference",
        user_id=TEST_USER_ID,
        inputs=[10, 5]
    )

    assert isinstance(calculation, AbsoluteDifference)
    assert calculation.get_result() == 5