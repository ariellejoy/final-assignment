import pytest
from pydantic import ValidationError
from uuid import uuid4
from datetime import datetime
from app.schemas.calculation import (
    CalculationCreate,
    CalculationUpdate,
    CalculationRead
)

def test_calculation_create_valid():
    """Test creating a valid CalculationCreate schema."""
    data = {
        "type": "addition",
        "inputs": [10.5, 3.0],
        "user_id": uuid4()
    }
    calc = CalculationCreate(**data)
    assert calc.type == "addition"
    assert calc.inputs == [10.5, 3.0]
    assert calc.user_id is not None

def test_calculation_create_missing_type():
    """Test CalculationCreate fails if 'type' is missing."""
    data = {
        "inputs": [10.5, 3.0],
        "user_id": uuid4()
    }
    with pytest.raises(ValidationError) as exc_info:
        CalculationCreate(**data)
    # Look for a substring that indicates a missing required field.
    assert "required" in str(exc_info.value).lower()

def test_calculation_create_missing_inputs():
    """Test CalculationCreate fails if 'inputs' is missing."""
    data = {
        "type": "multiplication",
        "user_id": uuid4()
    }
    with pytest.raises(ValidationError) as exc_info:
        CalculationCreate(**data)
    assert "required" in str(exc_info.value).lower()

def test_calculation_create_invalid_inputs():
    """Test CalculationCreate fails if 'inputs' is not a list of floats."""
    data = {
        "type": "division",
        "inputs": "not-a-list",
        "user_id": uuid4()
    }
    with pytest.raises(ValidationError) as exc_info:
        CalculationCreate(**data)
    error_message = str(exc_info.value)
    # Ensure that our custom error message is present (case-insensitive)
    assert "input should be a valid list" in error_message.lower(), error_message

def test_calculation_create_unsupported_type():
    """Test CalculationCreate fails if an unsupported calculation type is provided."""
    data = {
        "type": "square_root",  # Unsupported type
        "inputs": [25],
        "user_id": uuid4()
    }
    with pytest.raises(ValidationError) as exc_info:
        CalculationCreate(**data)
    error_message = str(exc_info.value).lower()
    # Check that the error message indicates the value is not permitted.
    assert "one of" in error_message or "not a valid" in error_message

def test_calculation_update_valid():
    """Test a valid partial update with CalculationUpdate."""
    data = {
        "inputs": [42.0, 7.0]
    }
    calc_update = CalculationUpdate(**data)
    assert calc_update.inputs == [42.0, 7.0]

def test_calculation_update_no_fields():
    """Test that an empty update is allowed (i.e., no fields)."""
    calc_update = CalculationUpdate()
    assert calc_update.inputs is None

def test_calculation_response_valid():
    """Test creating a valid CalculationRead schema."""
    data = {
        "id": uuid4(),
        "user_id": uuid4(),
        "type": "subtraction",
        "inputs": [20, 5],
        "result": 15.5,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    }
    calc_response = CalculationRead(**data)
    assert calc_response.id is not None
    assert calc_response.user_id is not None
    assert calc_response.type == "subtraction"
    assert calc_response.inputs == [20, 5]
    assert calc_response.result == 15.5

@pytest.mark.parametrize(
    "calculation_type, inputs",
    [
        ("power", [2, 3]),
        ("root", [256, 2]),
        ("modulus", [20, 6]),
        ("integer_division", [20, 6]),
        ("percentage", [50, 200]),
        ("absolute_difference", [20, 5]),
    ]
)
def test_calculation_create_new_operation_types(
    calculation_type, inputs
):
    """TC01: Validate all newly supported calculation types."""

    data = {
        "type": calculation_type,
        "inputs": inputs,
        "user_id": uuid4()
    }

    calc = CalculationCreate(**data)

    assert calc.type == calculation_type
    assert calc.inputs == inputs
    assert calc.user_id is not None

@pytest.mark.parametrize(
    "calculation_type, expected",
    [
        ("POWER", "power"),
        ("Root", "root"),
        ("MODULUS", "modulus"),
        ("Integer_Division", "integer_division"),
        ("Percentage", "percentage"),
        ("ABSOLUTE_DIFFERENCE", "absolute_difference"),
    ]
)
def test_calculation_create_normalizes_operation_type(
    calculation_type, expected
):
    """TC02: Ensure calculation types are normalized to lowercase."""

    data = {
        "type": calculation_type,
        "inputs": [10, 2],
        "user_id": uuid4()
    }

    calc = CalculationCreate(**data)

    assert calc.type == expected

@pytest.mark.parametrize(
    "calculation_type",
    [
        "power",
        "root",
        "modulus",
        "integer_division",
        "percentage",
        "absolute_difference",
    ]
)
def test_calculation_create_rejects_insufficient_inputs(
    calculation_type
):
    """TC03: Reject calculations containing fewer than two inputs."""

    data = {
        "type": calculation_type,
        "inputs": [10],
        "user_id": uuid4()
    }

    with pytest.raises(ValidationError):
        CalculationCreate(**data)

def test_calculation_create_rejects_empty_inputs():
    """TC04: Reject calculations containing an empty input list."""

    data = {
        "type": "power",
        "inputs": [],
        "user_id": uuid4()
    }

    with pytest.raises(ValidationError):
        CalculationCreate(**data)

@pytest.mark.parametrize(
    "inputs",
    [
        [True, 2],
        [False, 5],
        [10, True],
        [True, False],
    ]
)
def test_calculation_create_rejects_boolean_inputs(inputs):
    """TC05: Reject Boolean values in calculation inputs."""

    data = {
        "type": "power",
        "inputs": inputs,
        "user_id": uuid4()
    }

    with pytest.raises(ValidationError):
        CalculationCreate(**data)

@pytest.mark.parametrize(
    "invalid_input",
    [
        float("nan"),
        float("inf"),
        float("-inf"),
    ]
)
def test_calculation_create_rejects_non_finite_inputs(
    invalid_input
):
    """TC06: Reject NaN and infinite numeric inputs."""

    data = {
        "type": "power",
        "inputs": [invalid_input, 2],
        "user_id": uuid4()
    }

    with pytest.raises(ValidationError):
        CalculationCreate(**data)

@pytest.mark.parametrize(
    "inputs",
    [
        [],
        [10],
        ["hello", "world"],
        [True, 5],
        [float("nan"), 2],
        [float("inf"), 2],
    ]
)
def test_calculation_update_rejects_invalid_inputs(inputs):
    """TC07: Reject invalid inputs during calculation updates."""

    with pytest.raises(ValidationError):
        CalculationUpdate(inputs=inputs)

@pytest.mark.parametrize(
    "calculation_type",
    [
        "power",
        "root",
        "modulus",
        "integer_division",
        "percentage",
        "absolute_difference",
    ]
)
def test_calculation_read_new_operation_types(calculation_type):
    """TC08: Validate response schemas for all new operations."""

    data = {
        "id": uuid4(),
        "user_id": uuid4(),
        "type": calculation_type,
        "inputs": [10, 2],
        "result": 5.0,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    }

    calc_response = CalculationRead(**data)

    assert calc_response.type == calculation_type
    assert calc_response.inputs == [10, 2]
    assert calc_response.result == 5.0