import pytest
import uuid 
from uuid import uuid4
from pydantic import ValidationError
from app.schemas.calculation import CalculationBase

# ============================================================
# Calculation CRUD Tests
# ============================================================

@pytest.fixture
def calculation_payload():
    """Provide valid calculation data."""
    return {
        "type": "addition",
        "inputs": [10, 5]
    }

@pytest.fixture
def created_calculation(client, auth_headers, calculation_payload):
    """Create a calculation to use in other tests."""
    response = client.post(
        "/calculations",
        json=calculation_payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    return response.json()

# ============================================================
# POSITIVE SCENARIOS
# ============================================================

def test_create_calculation(
    client, auth_headers, calculation_payload
):
    """TC01: Successfully create a calculation."""

    response = client.post(
        "/calculations",
        json=calculation_payload,
        headers=auth_headers
    )

    assert response.status_code == 201

    data = response.json()

    assert data["type"] == "addition"
    assert data["inputs"] == [10, 5]
    assert data["result"] == 15
    assert "id" in data
    assert "created_at" in data


def test_retrieve_calculation(
    client, auth_headers, created_calculation
):
    """TC02: Retrieve an existing calculation."""

    calc_id = created_calculation["id"]

    response = client.get(
        f"/calculations/{calc_id}",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == calc_id
    assert data["type"] == "addition"
    assert data["inputs"] == [10, 5]
    assert data["result"] == 15

def test_list_calculations(
    client, auth_headers, created_calculation
):
    """TC03: Retrieve all calculations belonging to a user."""

    response = client.get(
        "/calculations",
        headers=auth_headers
    )

    assert response.status_code == 200

    calculations = response.json()

    assert isinstance(calculations, list)

    calc_ids = [calc["id"] for calc in calculations]

    assert created_calculation["id"] in calc_ids

def test_update_calculation(
    client, auth_headers, created_calculation
):
    """TC04: Successfully update calculation inputs."""

    calc_id = created_calculation["id"]

    updated_inputs = [20, 10]

    response = client.put(
        f"/calculations/{calc_id}",
        json={"inputs": updated_inputs},
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == calc_id
    assert data["inputs"] == updated_inputs
    assert data["result"] == 30
    assert data["updated_at"] is not None

def test_delete_calculation(
    client, auth_headers, created_calculation
):
    """TC05: Successfully delete a calculation."""

    calc_id = created_calculation["id"]

    response = client.delete(
        f"/calculations/{calc_id}",
        headers=auth_headers
    )

    assert response.status_code == 204

    # Confirm that the calculation no longer exists.
    get_response = client.get(
        f"/calculations/{calc_id}",
        headers=auth_headers
    )

    assert get_response.status_code == 404

# ============================================================
# NEGATIVE SCENARIOS - AUTHENTICATION
# ============================================================

def test_create_calculation_unauthorized(
    client, calculation_payload
):
    """TC06: Prevent creation without authentication."""

    response = client.post(
        "/calculations",
        json=calculation_payload
    )

    assert response.status_code == 401


def test_list_calculations_unauthorized(client):
    """TC07: Prevent listing calculations without authentication."""

    response = client.get("/calculations")

    assert response.status_code == 401


def test_retrieve_calculation_unauthorized(
    client, created_calculation
):
    """TC08: Prevent retrieving calculations without authentication."""

    response = client.get(
        f"/calculations/{created_calculation['id']}"
    )

    assert response.status_code == 401

def test_delete_calculation_unauthorized(
    client, created_calculation
):
    """TC09: Prevent deletion without authentication."""

    response = client.delete(
        f"/calculations/{created_calculation['id']}"
    )

    assert response.status_code == 401

# ============================================================
# NEGATIVE SCENARIOS - INVALID INPUTS
# ============================================================

def test_create_calculation_invalid_operation(client, auth_headers):
    """TC10: Reject an unsupported calculation operation."""

    payload = {
        "type": "invalid_operation",
        "inputs": [10, 5]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422

def test_create_calculation_missing_inputs(
    client, auth_headers
):
    """TC11: Reject a request with missing required inputs."""

    payload = {
        "type": "addition"
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422

def test_create_calculation_invalid_input_type(
    client, auth_headers
):
    """TC12: Reject invalid input values."""

    payload = {
        "type": "addition",
        "inputs": ["hello", "world"]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422



def test_create_calculation_division_by_zero(client, auth_headers):
    """TC13: Reject division by zero."""

    payload = {
        "type": "division",
        "inputs": [10, 0]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422

def test_retrieve_invalid_calculation_id(
    client, auth_headers
):
    """TC14: Reject an incorrectly formatted calculation ID."""

    response = client.get(
        "/calculations/invalid-id",
        headers=auth_headers
    )

    assert response.status_code == 400


def test_retrieve_nonexistent_calculation(
    client, auth_headers
):
    """TC15: Return 404 for a calculation that does not exist."""

    response = client.get(
        f"/calculations/{uuid4()}",
        headers=auth_headers
    )

    assert response.status_code == 404

# ============================================================
# NEGATIVE SCENARIOS - USER AUTHORIZATION
# ============================================================

def test_user_cannot_access_another_users_calculation(
    client, auth_headers, second_auth_headers,
    created_calculation
):
    """TC16: Prevent users accessing another user's calculation."""

    calc_id = created_calculation["id"]

    response = client.get(
        f"/calculations/{calc_id}",
        headers=second_auth_headers
    )

    assert response.status_code == 404


def test_user_cannot_update_another_users_calculation(
    client, auth_headers, second_auth_headers,
    created_calculation
):
    """TC17: Prevent users updating another user's calculation."""

    calc_id = created_calculation["id"]

    response = client.put(
        f"/calculations/{calc_id}",
        json={"inputs": [100, 200]},
        headers=second_auth_headers
    )

    assert response.status_code == 404

def test_user_cannot_delete_another_users_calculation(
    client, auth_headers, second_auth_headers,
    created_calculation
):
    """TC18: Prevent users deleting another user's calculation."""

    calc_id = created_calculation["id"]

    response = client.delete(
        f"/calculations/{calc_id}",
        headers=second_auth_headers
    )

    assert response.status_code == 404


def test_user_only_sees_their_own_calculations(
    client, auth_headers, second_auth_headers,
    created_calculation
):
    """TC19: Ensure calculation lists are user-specific."""

    response = client.get(
        "/calculations",
        headers=second_auth_headers
    )

    assert response.status_code == 200

    calculations = response.json()

    calc_ids = [calc["id"] for calc in calculations]

    assert created_calculation["id"] not in calc_ids

# ============================================================
# NEGATIVE SCENARIOS - ERROR RESPONSES
# ============================================================

def test_update_nonexistent_calculation(
    client, auth_headers
):
    """TC20: Updating a nonexistent calculation returns 404."""

    response = client.put(
        f"/calculations/{uuid4()}",
        json={"inputs": [10, 20]},
        headers=auth_headers
    )

    assert response.status_code == 404


def test_delete_nonexistent_calculation(
    client, auth_headers
):
    """TC21: Deleting a nonexistent calculation returns 404."""

    response = client.delete(
        f"/calculations/{uuid4()}",
        headers=auth_headers
    )

    assert response.status_code == 404

def test_invalid_calculation_update(
    client, auth_headers, created_calculation
):
    """TC22: Reject invalid updated input values."""

    calc_id = created_calculation["id"]

    response = client.put(
        f"/calculations/{calc_id}",
        json={"inputs": ["invalid", "values"]},
        headers=auth_headers
    )

    assert response.status_code in [400, 422]


# ============================================================
# POSITIVE SCENARIOS - NEW ARITHMETIC OPERATIONS
# ============================================================

@pytest.mark.parametrize(
    "calculation_type, inputs, expected_result",
    [
        ("power", [2, 3, 2], 64),
        ("root", [256, 2, 2], 4),
        ("modulus", [20, 6, 3], 2),
        ("integer_division", [100, 5, 2], 10),
        ("percentage", [50, 200, 2], 12.5),
        ("absolute_difference", [20, 5, 3], 12),
    ]
)
def test_create_calculation_new_operations(
    client,
    auth_headers,
    calculation_type,
    inputs,
    expected_result
):
    """TC23-TC28: Successfully create calculations
    using each newly implemented arithmetic operation.
    """

    payload = {
        "type": calculation_type,
        "inputs": inputs
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201

    data = response.json()

    assert data["type"] == calculation_type
    assert data["inputs"] == inputs
    assert data["result"] == pytest.approx(expected_result)
    assert "id" in data
    assert "created_at" in data


# ============================================================
# NEGATIVE SCENARIOS - NEW ARITHMETIC OPERATIONS
# ============================================================

@pytest.mark.parametrize(
    "calculation_type, inputs",
    [
        ("power", [-2, 0.5]),
        ("root", [-16, 2]),
        ("root", [16, 0]),
        ("modulus", [20, 0]),
        ("integer_division", [100, 0]),
        ("percentage", [50, 0]),
    ]
)
def test_create_calculation_invalid_new_operations(
    client,
    auth_headers,
    calculation_type,
    inputs
):
    """TC29-TC34: Reject mathematically invalid operations."""

    payload = {
        "type": calculation_type,
        "inputs": inputs
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422


# ============================================================
# POSITIVE SCENARIOS - UPDATE NEW OPERATIONS
# ============================================================

@pytest.mark.parametrize(
    "calculation_type, initial_inputs, updated_inputs, expected_result",
    [
        ("power", [2, 3], [3, 2], 9),
        ("root", [256, 2], [81, 2], 9),
        ("modulus", [20, 6], [25, 7], 4),
        ("integer_division", [100, 5], [50, 4], 12),
        ("percentage", [50, 200], [25, 100], 25),
        ("absolute_difference", [20, 5], [10, 25], 15),
    ]
)
def test_update_calculation_new_operations(
    client,
    auth_headers,
    calculation_type,
    initial_inputs,
    updated_inputs,
    expected_result
):
    """TC35-TC40: Verify updated inputs produce
    correctly recalculated results.
    """

    payload = {
        "type": calculation_type,
        "inputs": initial_inputs
    }

    create_response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert create_response.status_code == 201

    calc_id = create_response.json()["id"]

    update_response = client.put(
        f"/calculations/{calc_id}",
        json={"inputs": updated_inputs},
        headers=auth_headers
    )

    assert update_response.status_code == 200

    data = update_response.json()

    assert data["type"] == calculation_type
    assert data["inputs"] == updated_inputs
    assert data["result"] == pytest.approx(expected_result)


# ============================================================
# EDGE CASES - POWER
# ============================================================

def test_power_negative_exponent(client, auth_headers):
    """TC41: Support negative exponents."""

    payload = {
        "type": "power",
        "inputs": [2, -3]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == pytest.approx(0.125)


def test_power_complex_result(client, auth_headers):
    """TC42: Reject power calculations producing complex results."""

    payload = {
        "type": "power",
        "inputs": [-2, 0.5]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422


def test_power_non_finite_result(client, auth_headers):
    """TC43: Reject power calculations producing infinity."""

    payload = {
        "type": "power",
        "inputs": [10.0, 1000]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422


# ============================================================
# EDGE CASES - ROOT
# ============================================================

def test_root_negative_number_odd_degree(client, auth_headers):
    """TC44: Support odd roots of negative numbers."""

    payload = {
        "type": "root",
        "inputs": [-8, 3]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == pytest.approx(-2)


def test_root_negative_number_even_degree(client, auth_headers):
    """TC45: Reject even roots of negative numbers."""

    payload = {
        "type": "root",
        "inputs": [-16, 2]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422


def test_root_negative_number_fractional_degree(
    client, auth_headers
):
    """TC46: Reject fractional roots of negative numbers."""

    payload = {
        "type": "root",
        "inputs": [-16, 2.5]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422


def test_root_zero_degree(client, auth_headers):
    """TC47: Reject a zero root degree."""

    payload = {
        "type": "root",
        "inputs": [16, 0]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422


def test_root_zero_with_negative_degree(client, auth_headers):
    """TC48: Reject negative roots of zero."""

    payload = {
        "type": "root",
        "inputs": [0, -2]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422


# ============================================================
# EDGE CASES - MODULUS
# ============================================================

def test_modulus_negative_dividend(client, auth_headers):
    """TC49: Support modulus with a negative dividend."""

    payload = {
        "type": "modulus",
        "inputs": [-20, 6]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == 4


def test_modulus_negative_divisor(client, auth_headers):
    """TC50: Support modulus with a negative divisor."""

    payload = {
        "type": "modulus",
        "inputs": [20, -6]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == -4


def test_modulus_multiple_inputs(client, auth_headers):
    """TC51: Support sequential modulus operations."""

    payload = {
        "type": "modulus",
        "inputs": [100, 30, 7]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == 3


# ============================================================
# EDGE CASES - INTEGER DIVISION
# ============================================================

def test_integer_division_negative_dividend(
    client, auth_headers
):
    """TC52: Support integer division with a negative dividend."""

    payload = {
        "type": "integer_division",
        "inputs": [-20, 6]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == -4


def test_integer_division_negative_divisor(
    client, auth_headers
):
    """TC53: Support integer division with a negative divisor."""

    payload = {
        "type": "integer_division",
        "inputs": [20, -6]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == -4


def test_integer_division_multiple_inputs(
    client, auth_headers
):
    """TC54: Support sequential integer division."""

    payload = {
        "type": "integer_division",
        "inputs": [100, 5, 3]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == 6


# ============================================================
# EDGE CASES - PERCENTAGE
# ============================================================

def test_percentage_greater_than_100(client, auth_headers):
    """TC55: Support percentage results greater than 100."""

    payload = {
        "type": "percentage",
        "inputs": [200, 100]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == pytest.approx(200)


def test_percentage_multiple_inputs(client, auth_headers):
    """TC56: Support sequential percentage calculations."""

    payload = {
        "type": "percentage",
        "inputs": [50, 200, 2]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == pytest.approx(12.5)


def test_percentage_zero_numerator(client, auth_headers):
    """TC57: Support percentage calculations with zero numerator."""

    payload = {
        "type": "percentage",
        "inputs": [0, 200]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == 0


# ============================================================
# EDGE CASES - ABSOLUTE DIFFERENCE
# ============================================================

def test_absolute_difference_negative_result(
    client, auth_headers
):
    """TC58: Return a positive result when subtraction is negative."""

    payload = {
        "type": "absolute_difference",
        "inputs": [5, 20]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == 15


def test_absolute_difference_multiple_inputs(
    client, auth_headers
):
    """TC59: Support sequential subtraction with multiple inputs."""

    payload = {
        "type": "absolute_difference",
        "inputs": [20, 5, 3]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == 12


def test_absolute_difference_negative_inputs(
    client, auth_headers
):
    """TC60: Support absolute difference with negative inputs."""

    payload = {
        "type": "absolute_difference",
        "inputs": [-10, -20]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["result"] == 10


# ============================================================
# EDGE CASES - GENERAL INPUT VALIDATION
# ============================================================

@pytest.mark.parametrize(
    "calculation_type",
    [
        "addition",
        "subtraction",
        "multiplication",
        "division",
        "power",
        "root",
        "modulus",
        "integer_division",
        "percentage",
        "absolute_difference",
    ]
)
def test_calculation_rejects_single_input(
    client, auth_headers, calculation_type
):
    """TC61: Reject calculations containing fewer than two inputs."""

    payload = {
        "type": calculation_type,
        "inputs": [10]
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422


@pytest.mark.parametrize(
    "inputs",
    [
        [True, 10],
        [False, 5],
        [10, True],
        [10, False],
    ]
)
def test_calculation_rejects_boolean_inputs(
    client, auth_headers, inputs
):
    """TC62: Reject Boolean values as numeric inputs."""

    payload = {
        "type": "power",
        "inputs": inputs
    }

    response = client.post(
        "/calculations",
        json=payload,
        headers=auth_headers
    )

    assert response.status_code == 422


@pytest.mark.parametrize(
    "invalid_input",
    [
        float("nan"),
        float("inf"),
        float("-inf"),
    ]
)
def test_calculation_schema_rejects_non_finite_inputs(
    invalid_input
):
    """TC63: Reject non-finite numeric inputs at schema level."""

    with pytest.raises(ValidationError):
        CalculationBase(
            type="power",
            inputs=[invalid_input, 2]
        )

# ============================================================
# NEGATIVE SCENARIOS - AUTHENTICATION
# ============================================================

def test_update_calculation_unauthorized(
    client, created_calculation
):
    """TC64: Prevent updating calculations without authentication."""

    response = client.put(
        f"/calculations/{created_calculation['id']}",
        json={"inputs": [100, 200]}
    )

    assert response.status_code == 401
