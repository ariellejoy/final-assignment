
import pytest
import uuid
from uuid import uuid4
from pydantic import ValidationError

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