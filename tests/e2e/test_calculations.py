import pytest
from uuid import uuid4
from playwright.sync_api import Page, expect
import re

# ============================================================
# TEST HELPERS
# ============================================================

@pytest.fixture
def calculation_payload():
    return {
        "type": "addition",
        "inputs": [10, 5]
    }


@pytest.fixture
def authenticated_page(
    page: Page, base_url, e2e_test_user
):
    """
    Authenticate a browser using the existing test user.

    Uses the login API to obtain a token, then stores it
    in localStorage as expected by layout.html.
    """

    response = page.request.post(
        f"{base_url}/users/login",
        data={
            "username": e2e_test_user.username,
            "password": "TestPass123!"
        }
    )

    assert response.status == 200

    token = response.json()["access_token"]

    page.goto(base_url)

    page.evaluate(
        """(token) => {
            localStorage.setItem('access_token', token);
        }""",
        token
    )

    return page


@pytest.fixture
def browser_calculation(
    authenticated_page,
    base_url,
    calculation_payload
):
    """
    Create a calculation for use in browser tests.

    The API creates the test data; the browser tests
    then interact with the actual application page.
    """

    response = authenticated_page.request.post(
        f"{base_url}/calculations",
        data=calculation_payload,
        headers={
            "Authorization": (
                "Bearer " +
                authenticated_page.evaluate(
                    "() => localStorage.getItem('access_token')"
                )
            )
        }
    )

    assert response.status == 201

    return response.json()


def calculation_headers(page):
    """Return the browser's current authentication headers."""

    token = page.evaluate(
        "() => localStorage.getItem('access_token')"
    )

    return {"Authorization": f"Bearer {token}"}


# ============================================================
# POSITIVE SCENARIOS
# ============================================================

def test_create_calculation(
    authenticated_page, base_url, calculation_payload
):
    """TC01: Successfully create a calculation."""

    page = authenticated_page
    page.goto(f"{base_url}/dashboard")

    # Select calculation type using the actual HTML element ID
    page.locator("#calcType").select_option("addition")

    # Enter calculation inputs
    page.locator("#calcInputs").fill("10, 5")

    # Submit the calculation form
    page.locator("#calculationForm button[type='submit']").click()

    # Verify success message
    page.locator("#successAlert").wait_for(state="visible")
    assert "Calculation complete" in page.locator("#successMessage").inner_text()

    # Verify calculation appears in history
    page.locator("#calculationsTable").get_by_text("addition").wait_for()

    assert page.locator("#calculationsTable").get_by_text("15", exact=True).count() > 0

def test_retrieve_calculation(
    authenticated_page, base_url, browser_calculation
):
    """TC02: Successfully retrieve and display a calculation."""

    page = authenticated_page
    calc_id = browser_calculation["id"]

    # Retrieve calculation using the existing API endpoint
    response = page.request.get(
        f"{base_url}/calculations/{calc_id}",
        headers={
            "Authorization": f"Bearer {page.evaluate('localStorage.getItem(\"access_token\")')}"
        }
    )

    # Verify successful response
    assert response.status == 200

    # Verify returned calculation data
    calculation = response.json()

    assert calculation["id"] == calc_id
    assert calculation["type"] == browser_calculation["type"]
    assert calculation["inputs"] == browser_calculation["inputs"]
    assert calculation["result"] == browser_calculation["result"]

def test_update_calculation(
    authenticated_page, base_url, browser_calculation
):
    """TC03: Successfully update a calculation."""

    page = authenticated_page
    calc_id = browser_calculation["id"]

    # Get authentication token.
    token = page.evaluate(
        "() => localStorage.getItem('access_token')"
    )

    headers = {
        "Authorization": f"Bearer {token}"
    }

    # Update the calculation inputs.
    updated_payload = {
        "inputs": [20, 10]
    }

    response = page.request.put(
        f"{base_url}/calculations/{calc_id}",
        headers=headers,
        data=updated_payload
    )

    # Verify successful update.
    assert response.status == 200

    updated_calculation = response.json()

    # Verify updated calculation details.
    assert updated_calculation["id"] == calc_id
    assert updated_calculation["type"] == browser_calculation["type"]
    assert updated_calculation["inputs"] == [20, 10]
    assert updated_calculation["result"] == 30.0


def test_delete_calculation(
    authenticated_page, base_url, browser_calculation
):
    """TC04: Successfully delete a calculation."""

    page = authenticated_page
    calc_id = browser_calculation["id"]

    # Retrieve the authentication token from localStorage.
    token = page.evaluate("""() => {
        return localStorage.getItem("access_token");
    }""")

    assert token is not None, "Authentication token was not found"

    # Include the bearer token in the API request.
    headers = {
        "Authorization": f"Bearer {token}"
    }

    # Delete the calculation.
    response = page.request.delete(
        f"{base_url}/calculations/{calc_id}",
        headers=headers
    )

    assert response.status == 204

    # Verify that the calculation was deleted.
    get_response = page.request.get(
        f"{base_url}/calculations/{calc_id}",
        headers=headers
    )

    assert get_response.status == 404

# ============================================================
# NEGATIVE SCENARIOS - AUTHENTICATION
# ============================================================

def test_create_calculation_unauthorized(
    page, base_url
):
    """TC05: Prevent unauthenticated calculation creation."""

    page.goto(f"{base_url}/dashboard")

    # No access token exists.
    page.evaluate("() => localStorage.clear()")

    page.reload()

    # The application should redirect to login.
    page.wait_for_url("**/login")


def test_retrieve_calculation_unauthorized(
    page, base_url, browser_calculation
):
    """TC06: Prevent unauthenticated calculation retrieval."""

    calc_id = browser_calculation["id"]

    page.goto(f"{base_url}/dashboard")

    page.evaluate("() => localStorage.clear()")

    # Test the protected API request.
    response = page.request.get(
        f"{base_url}/calculations/{calc_id}"
    )

    assert response.status == 401


def test_update_calculation_unauthorized(
    page, base_url, browser_calculation
):
    """TC07: Prevent unauthenticated calculation updates."""

    calc_id = browser_calculation["id"]

    response = page.request.put(
        f"{base_url}/calculations/{calc_id}",
        data={"inputs": [20, 10]}
    )

    assert response.status == 401


def test_delete_calculation_unauthorized(
    page, base_url, browser_calculation
):
    """TC08: Prevent unauthenticated calculation deletion."""

    calc_id = browser_calculation["id"]

    response = page.request.delete(
        f"{base_url}/calculations/{calc_id}"
    )

    assert response.status == 401


# ============================================================
# NEGATIVE SCENARIOS - INVALID INPUTS
# ============================================================

def test_create_calculation_invalid_operation(
    authenticated_page, base_url
):
    """TC09: Reject an unsupported calculation operation."""

    response = authenticated_page.request.post(
        f"{base_url}/calculations",
        data={
            "type": "invalid_operation",
            "inputs": [10, 5]
        },
        headers=calculation_headers(authenticated_page)
    )

    assert response.status in [400, 422]


def test_create_calculation_missing_inputs(
    authenticated_page, base_url
):
    """TC10: Reject missing calculation inputs."""

    response = authenticated_page.request.post(
        f"{base_url}/calculations",
        data={"type": "addition"},
        headers=calculation_headers(authenticated_page)
    )

    assert response.status == 422


def test_create_calculation_invalid_input_type(
    authenticated_page, base_url
):
    """TC11: Reject non-numeric calculation inputs."""

    response = authenticated_page.request.post(
        f"{base_url}/calculations",
        data={
            "type": "addition",
            "inputs": ["hello", "world"]
        },
        headers=calculation_headers(authenticated_page)
    )

    assert response.status == 422


def test_create_calculation_division_by_zero(
    authenticated_page, base_url
):
    """TC12: Reject division by zero."""

    response = authenticated_page.request.post(
        f"{base_url}/calculations",
        data={
            "type": "division",
            "inputs": [10, 0]
        },
        headers=calculation_headers(authenticated_page)
    )

    assert response.status in [400, 422]


# ============================================================
# NEGATIVE SCENARIOS - ERROR RESPONSES
# ============================================================

def test_retrieve_invalid_calculation_id(
    authenticated_page, base_url
):
    """TC13: Reject an invalid calculation ID."""

    response = authenticated_page.request.get(
        f"{base_url}/calculations/invalid-id",
        headers=calculation_headers(authenticated_page)
    )

    assert response.status == 400


def test_retrieve_nonexistent_calculation(
    authenticated_page, base_url
):
    """TC14: Return 404 for a nonexistent calculation."""

    response = authenticated_page.request.get(
        f"{base_url}/calculations/{uuid4()}",
        headers=calculation_headers(authenticated_page)
    )

    assert response.status == 404


def test_update_nonexistent_calculation(
    authenticated_page, base_url
):
    """TC15: Return 404 when updating a nonexistent calculation."""

    response = authenticated_page.request.put(
        f"{base_url}/calculations/{uuid4()}",
        data={"inputs": [20, 10]},
        headers=calculation_headers(authenticated_page)
    )

    assert response.status == 404


def test_delete_nonexistent_calculation(
    authenticated_page, base_url
):
    """TC16: Return 404 when deleting a nonexistent calculation."""

    response = authenticated_page.request.delete(
        f"{base_url}/calculations/{uuid4()}",
        headers=calculation_headers(authenticated_page)
    )

    assert response.status == 404


# ============================================================
# NEGATIVE SCENARIOS - USER AUTHORIZATION
# ============================================================

def test_user_cannot_access_another_users_calculation(
    authenticated_page,
    base_url,
    second_test_user,
    browser_calculation
):
    """TC17: Prevent users viewing another user's calculation."""

    # Generate a token for the second user.
    from app.auth.jwt import create_token
    from app.schemas.token import TokenType

    second_token = create_token(
        user_id=second_test_user.id,
        token_type=TokenType.ACCESS
    )

    response = authenticated_page.request.get(
        f"{base_url}/calculations/{browser_calculation['id']}",
        headers={
            "Authorization": f"Bearer {second_token}"
        }
    )

    assert response.status == 404


def test_user_cannot_update_another_users_calculation(
    authenticated_page,
    base_url,
    second_test_user,
    browser_calculation
):
    """TC18: Prevent users updating another user's calculation."""

    from app.auth.jwt import create_token
    from app.schemas.token import TokenType

    second_token = create_token(
        user_id=second_test_user.id,
        token_type=TokenType.ACCESS
    )

    response = authenticated_page.request.put(
        f"{base_url}/calculations/{browser_calculation['id']}",
        data={"inputs": [100, 200]},
        headers={
            "Authorization": f"Bearer {second_token}"
        }
    )

    assert response.status == 404


def test_user_cannot_delete_another_users_calculation(
    authenticated_page,
    base_url,
    second_test_user,
    browser_calculation
):
    """TC19: Prevent users deleting another user's calculation."""

    from app.auth.jwt import create_token
    from app.schemas.token import TokenType

    second_token = create_token(
        user_id=second_test_user.id,
        token_type=TokenType.ACCESS
    )

    response = authenticated_page.request.delete(
        f"{base_url}/calculations/{browser_calculation['id']}",
        headers={
            "Authorization": f"Bearer {second_token}"
        }
    )

    assert response.status == 404

# ============================================================
# POSITIVE SCENARIOS - ADDITIONAL CALCULATOR OPERATIONS
# ============================================================

@pytest.mark.parametrize(
    "operation, inputs, expected",
    [
        ("subtraction", [10, 5], 5),
        ("multiplication", [10, 5], 50),
        ("power", [2, 3], 8),
        ("root", [25, 2], 5),
        ("modulus", [20, 6], 2),
        ("absolute_difference", [5, 10], 5),
        ("percentage", [50, 200], 25),
    ],
    ids=[
        "subtraction",
        "multiplication",
        "power",
        "root",
        "modulus",
        "absolute_difference",
        "percentage",
    ]
)

def test_additional_calculation_operations(
    authenticated_page,
    base_url,
    operation,
    inputs,
    expected
):
    """Verify that additional calculator operations work correctly."""

    response = authenticated_page.request.post(
        f"{base_url}/calculations",
        data={
            "type": operation,
            "inputs": inputs
        },
        headers=calculation_headers(authenticated_page)
    )

    assert response.status == 201

    calculation = response.json()

    assert calculation["type"] == operation
    assert calculation["inputs"] == inputs
    assert calculation["result"] == pytest.approx(expected)

# ============================================================
# NEGATIVE SCENARIOS - ADDITIONAL OPERATIONS
# ============================================================

def test_create_calculation_power_overflow(
    authenticated_page,
    base_url
):
    """Reject power calculations that produce an overflow."""

    response = authenticated_page.request.post(
        f"{base_url}/calculations",
        data={
            "type": "power",
            "inputs": [10, 10000]
        },
        headers=calculation_headers(authenticated_page)
    )

    assert response.status in [400, 422]

def test_create_calculation_invalid_root(
    authenticated_page,
    base_url
):
    """Reject an invalid root calculation."""

    response = authenticated_page.request.post(
        f"{base_url}/calculations",
        data={
            "type": "root",
            "inputs": [-25, 2]
        },
        headers=calculation_headers(authenticated_page)
    )

    assert response.status in [400, 422]


def test_create_calculation_modulus_by_zero(
    authenticated_page,
    base_url
):
    """Reject modulus calculations with a zero divisor."""

    response = authenticated_page.request.post(
        f"{base_url}/calculations",
        data={
            "type": "modulus",
            "inputs": [20, 0]
        },
        headers=calculation_headers(authenticated_page)
    )

    assert response.status in [400, 422]

def test_create_calculation_invalid_percentage(
    authenticated_page,
    base_url
):
    """Reject percentage calculations with invalid inputs."""

    response = authenticated_page.request.post(
        f"{base_url}/calculations",
        data={
            "type": "percentage",
            "inputs": [50]
        },
        headers=calculation_headers(authenticated_page)
    )

    assert response.status in [400, 422]

def test_create_power_calculation_through_ui(
    authenticated_page,
    base_url
):
    """Verify that a user can perform a power calculation through the UI."""

    page = authenticated_page
    page.goto(f"{base_url}/dashboard")

    page.locator("#calcType").select_option("power")

    page.locator("#calcInputs").fill("2, 3")

    page.locator(
        "#calculationForm button[type='submit']"
    ).click()

    page.locator("#successAlert").wait_for(state="visible")

    assert (
        "Calculation complete"
        in page.locator("#successMessage").inner_text()
    )

    assert (
        page.locator("#calculationsTable")
        .get_by_text("8", exact=True)
        .count() > 0
    )

### ============================================================
### BROWSER-DRIVEN UI TESTS - ADDITIONAL CALCULATION TYPES
### ============================================================

def submit_dashboard_calculation(page, base_url, operation, inputs_text):
    """Fill in and submit the New Calculation form on the dashboard."""
    page.goto(f"{base_url}/dashboard")
    page.locator("#calcType").select_option(operation)
    page.locator("#calcInputs").fill(inputs_text)
    page.locator("#calculationForm button[type='submit']").click()

def saved_calculations(page, base_url):
    """Return the logged-in user's saved calculations from the API."""
    response = page.request.get(
        f"{base_url}/calculations",
        headers=calculation_headers(page),
    )
    assert response.status == 200
    return response.json()

### ------------------------------------------------------------
### POSITIVE SCENARIOS (UI)
### ------------------------------------------------------------

@pytest.mark.parametrize(
    "operation, inputs_text, expected_result, table_label",
    [
        ("modulus", "20, 6", "2", "Modulus"),
        ("integer_division", "17, 5", "3", "Integer Division"),
        ("percentage", "50, 200", "25", "Percentage"),
        ("absolute_difference", "5, 12", "7", "Absolute Difference"),
        ("root", "27, 3", "3", "Root"),
    ],
    ids=["modulus", "integer_division", "percentage",
        "absolute_difference", "root"],
)

def test_ui_create_new_operation_types(
    authenticated_page, base_url,
    operation, inputs_text, expected_result, table_label,
):
    page = authenticated_page
    submit_dashboard_calculation(page, base_url, operation, inputs_text)

    # Success banner shows the computed result
    expect(page.locator("#successMessage")).to_contain_text(
        f"Calculation complete: {expected_result}"
    )

    # The new calculation appears in the history table with its label
    expect(
        page.locator("#calculationsTable").get_by_text(table_label, exact=True)
    ).to_be_visible()

    # The form is cleared after a successful submission
    expect(page.locator("#calcInputs")).to_have_value("")

    # And it was actually saved to the database
    saved = saved_calculations(page, base_url)
    assert len(saved) == 1
    assert saved[0]["type"] == operation

def test_ui_edit_modulus_calculation(authenticated_page, base_url):
    page = authenticated_page

    # Create a modulus calculation to edit (20 % 6 = 2)
    created = page.request.post(
        f"{base_url}/calculations",
        data={"type": "modulus", "inputs": [20, 6]},
        headers=calculation_headers(page),
    ).json()
    page.goto(f"{base_url}/dashboard/edit/{created['id']}")

    # Wait for the form to load with the existing values
    expect(page.locator("#calcInputs")).to_have_value("20, 6")
    page.locator("#calcInputs").fill("20, 7")
    page.locator("#editCalculationForm button[type='submit']").click()

    # The page redirects to the view page after saving
    page.wait_for_url(
        f"**/dashboard/view/{created['id']}",
        wait_until="domcontentloaded"
    )

    # The stored result is now 20 % 7 = 6
    updated = page.request.get(
        f"{base_url}/calculations/{created['id']}",
        headers=calculation_headers(page),
    ).json()

    assert updated["inputs"] == [20, 7]
    assert updated["result"] == pytest.approx(6)

def test_ui_delete_new_operation_from_dashboard(authenticated_page, base_url):
    page = authenticated_page
    page.request.post(
        f"{base_url}/calculations",
        data={"type": "power", "inputs": [2, 5]},
        headers=calculation_headers(page),
    )
    page.goto(f"{base_url}/dashboard")
    expect(
        page.locator("#calculationsTable").get_by_text("Power", exact=True)
    ).to_be_visible()

    # The app asks "Are you sure?" with confirm(); accept it
    page.once("dialog", lambda dialog: dialog.accept())
    page.locator(".delete-calc").first.click()
    expect(
        page.locator("#calculationsTable").get_by_text("Power", exact=True)
    ).to_have_count(0)
    assert saved_calculations(page, base_url) == []

### ------------------------------------------------------------
### NEGATIVE SCENARIOS (UI)
### ------------------------------------------------------------

def test_ui_modulus_by_zero_shows_error(authenticated_page, base_url):
    page = authenticated_page
    submit_dashboard_calculation(page, base_url, "modulus", "10, 0")
    expect(page.locator("#errorMessage")).to_contain_text(
        "Zero cannot be used as a divisor"  
    )

    # Nothing was sent to the server, so nothing was saved
    assert saved_calculations(page, base_url) == []

def test_ui_even_root_of_negative_shows_error(authenticated_page, base_url):
    page = authenticated_page
    submit_dashboard_calculation(page, base_url, "root", "-16, 2")
    expect(page.locator("#errorMessage")).to_contain_text(
        "Negative numbers require an odd integer root degree"
    )
    assert saved_calculations(page, base_url) == []

@pytest.mark.parametrize(
    "inputs_text, expected_error",
    [
        ("5", "Please enter at least two numbers"),
        ("abc, 5", "All inputs must be valid finite numbers"),
    ],
    ids=["single_input", "non_numeric_input"],
)

def test_ui_invalid_inputs_show_error(
    authenticated_page, base_url, inputs_text, expected_error
):
    page = authenticated_page
    submit_dashboard_calculation(page, base_url, "power", inputs_text)
    expect(page.locator("#errorMessage")).to_contain_text(expected_error)
    expect(page.locator("#calcInputs")).to_have_class(re.compile("border-red-500"))
    assert saved_calculations(page, base_url) == []

def test_ui_power_overflow_shows_server_error(authenticated_page, base_url):
    page = authenticated_page
    submit_dashboard_calculation(page, base_url, "power", "10, 400")
    expect(page.locator("#errorMessage")).not_to_be_empty()
    expect(page.locator("#successMessage")).to_be_empty()
    assert saved_calculations(page, base_url) == []

def test_ui_edit_to_zero_divisor_shows_error(authenticated_page, base_url):
    page = authenticated_page
    created = page.request.post(
        f"{base_url}/calculations",
        data={"type": "modulus", "inputs": [20, 6]},
        headers=calculation_headers(page),
    ).json()
    page.goto(f"{base_url}/dashboard/edit/{created['id']}")
    expect(page.locator("#calcInputs")).to_have_value("20, 6")
    page.locator("#calcInputs").fill("20, 0")
    page.locator("#editCalculationForm button[type='submit']").click()
    expect(page.locator("#errorMessage")).to_contain_text(
        "Dividing by zero is not allowed"
    )

    # The saved calculation is unchanged
    unchanged = page.request.get(
        f"{base_url}/calculations/{created['id']}",
        headers=calculation_headers(page),
    ).json()
    assert unchanged["inputs"] == [20, 6]

### ------------------------------------------------------------
### LOGOUT (UI)
### ------------------------------------------------------------

def test_ui_logout_revokes_token(authenticated_page, base_url):
    page = authenticated_page
    page.goto(f"{base_url}/dashboard")
    old_headers = calculation_headers(page)

    # Accept the "Are you sure you want to logout?" dialog
    page.once("dialog", lambda dialog: dialog.accept())
    page.locator("#layoutLogoutBtn").click()
    page.wait_for_url(
        "**/login",
        wait_until="domcontentloaded"
    )

    # The token is gone from the browser...
    assert page.evaluate("() => localStorage.getItem('access_token')") is None

    # ...and the server no longer accepts it
    response = page.request.get(f"{base_url}/calculations", headers=old_headers)
    assert response.status == 401