import pytest
import uuid 
from uuid import uuid4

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