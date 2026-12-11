from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# ============================================================
# tests for layout.html
# ============================================================
def test_homepage_status_code():
    """Check that the homepage loads successfully."""
    response = client.get("/")
    assert response.status_code == 200


def test_page_title():
    """Check that the correct page title is displayed."""
    response = client.get("/")
    assert "<title>Home</title>" in response.text

def test_main_heading():
    """Check that the application heading is displayed."""
    response = client.get("/")

    assert response.status_code == 200
    assert "Welcome to the Calculations App" in response.text


def test_footer():
    """Check that the footer displays copyright information."""
    response = client.get("/")

    assert "&copy; 2026 Calculations App. All rights reserved." in response.text


def test_css_file_included():
    """Check that the CSS stylesheet is linked."""
    response = client.get("/")

    assert "/static/css/style.css" in response.text


def test_javascript_file_included():
    """Check that the JavaScript functionality is included."""
    response = client.get("/")

    assert response.status_code == 200

    assert "DOMContentLoaded" in response.text
    assert "showToast" in response.text
    assert "layoutLogoutBtn" in response.text



def test_html_structure():
    """Check that the main HTML layout elements exist."""
    response = client.get("/")

    assert response.status_code == 200

    # Check that the main HTML document elements exist
    assert "<html" in response.text
    assert "<head" in response.text
    assert "<body" in response.text

    # Check that the main layout sections exist
    assert "<header" in response.text
    assert "<main" in response.text
    assert "<footer" in response.text

# ============================================================
# tests for dashboard.html
# ============================================================
def test_dashboard_page_loads():
    """Check that the dashboard page loads successfully."""
    response = client.get("/dashboard")

    assert response.status_code == 200


def test_dashboard_page_title():
    """Check that the dashboard displays the correct page title."""
    response = client.get("/dashboard")

    assert "<title>Dashboard</title>" in response.text


def test_dashboard_heading():
    """Check that the dashboard heading is displayed."""
    response = client.get("/dashboard")

    assert "Dashboard" in response.text


def test_dashboard_welcome_message_element():
    """Check that the username welcome message element exists."""
    response = client.get("/dashboard")

    assert 'id="layoutUserWelcome"' in response.text


def test_logout_button():
    """Check that the logout button is displayed."""
    response = client.get("/dashboard")

    assert 'id="layoutLogoutBtn"' in response.text
    assert "Logout" in response.text


def test_error_alert():
    """Check that the error alert elements exist."""
    response = client.get("/dashboard")

    assert 'id="errorAlert"' in response.text
    assert 'id="errorMessage"' in response.text


def test_success_alert():
    """Check that the success alert elements exist."""
    response = client.get("/dashboard")

    assert 'id="successAlert"' in response.text
    assert 'id="successMessage"' in response.text


def test_calculation_form():
    """Check that the new calculation form is displayed."""
    response = client.get("/dashboard")

    assert 'id="calculationForm"' in response.text
    assert "New Calculation" in response.text
    assert 'id="calcType"' in response.text
    assert 'id="calcInputs"' in response.text


def test_calculation_type_options():
    """Check that all four calculation types are available."""
    response = client.get("/dashboard")

    assert 'value="addition"' in response.text
    assert 'value="subtraction"' in response.text
    assert 'value="multiplication"' in response.text
    assert 'value="division"' in response.text


def test_calculation_input_placeholder():
    """Check that the calculation input provides an example."""
    response = client.get("/dashboard")

    assert 'placeholder="e.g. 5, 10, 15"' in response.text


def test_calculate_button():
    """Check that the calculate button is displayed."""
    response = client.get("/dashboard")

    assert 'type="submit"' in response.text
    assert "Calculate" in response.text


def test_calculation_history_section():
    """Check that the calculation history section is displayed."""
    response = client.get("/dashboard")

    assert "Calculation History" in response.text
    assert 'id="calculationsTable"' in response.text


def test_calculation_history_columns():
    """Check that all five calculation history columns exist."""
    response = client.get("/dashboard")

    assert "<th" in response.text
    assert "Type" in response.text
    assert "Inputs" in response.text
    assert "Result" in response.text
    assert "Date" in response.text
    assert "Actions" in response.text

def test_dashboard_javascript_functions():
    """Check that the dashboard contains its main JavaScript functionality."""
    response = client.get("/dashboard")

    assert "DOMContentLoaded" in response.text
    assert "loadCalculations" in response.text
    assert "showError" in response.text
    assert "showSuccess" in response.text


def test_dashboard_authentication_check():
    """Check that the dashboard checks for an authentication token."""
    response = client.get("/dashboard")

    assert "access_token" in response.text
    assert "localStorage.getItem" in response.text
    assert "location.href = '/login'" in response.text

def test_dashboard_calculation_submission():
    """Check that the dashboard contains calculation submission functionality."""
    response = client.get("/dashboard")

    assert response.status_code == 200
    assert "calculationForm" in response.text
    assert "preventDefault()" in response.text

    # Check that calculation data is prepared and serialized.
    assert "const newCalc" in response.text
    assert "JSON.stringify(newCalc)" in response.text

    # Check that the calculation is submitted using POST.
    assert "method: 'POST'" in response.text
    assert "'Content-Type': 'application/json'" in response.text
    assert "fetch('/calculations'" in response.text

def test_dashboard_calculation_deletion():
    """Check that the dashboard contains calculation deletion functionality."""
    response = client.get("/dashboard")

    assert "delete-calc" in response.text
    assert "DELETE" in response.text
    assert "Are you sure you want to delete this calculation?" in response.text


def test_dashboard_logout_functionality():
    """Check that the dashboard contains logout functionality."""
    response = client.get("/dashboard")

    assert "logoutBtn" in response.text
    assert "Are you sure you want to logout?" in response.text
    assert "localStorage.clear()" in response.text


def test_dashboard_auto_refresh():
    """Check that calculation history refreshes periodically."""
    response = client.get("/dashboard")

    assert "setInterval(loadCalculations, 30000)" in response.text

def test_dashboard_calculation_success_message():
    """Check that successful calculation creation displays a success message."""
    response = client.get("/dashboard")

    assert response.status_code == 200
    assert "showSuccess" in response.text
    assert "Calculation complete:" in response.text
    assert "successAlert" in response.text
    assert "successMessage" in response.text

def test_dashboard_calculation_error_message():
    """Check that calculation errors display an appropriate message."""
    response = client.get("/dashboard")

    assert "Error creating calculation" in response.text
    assert "Error loading calculations" in response.text


def test_dashboard_delete_success_message():
    """Check that successful calculation deletion displays a message."""
    response = client.get("/dashboard")

    assert "Calculation deleted successfully" in response.text

# ============================================================
# tests for index.html
# ============================================================
def test_homepage_loads():
    """Check that the homepage loads successfully."""
    response = client.get("/")

    assert response.status_code == 200


def test_homepage_title():
    """Check that the homepage displays the correct browser title."""
    response = client.get("/")

    assert "<title>Home</title>" in response.text

def test_homepage_heading():
    """Check that the homepage displays its welcome heading."""
    response = client.get("/")

    assert response.status_code == 200

    # Check for the actual homepage heading.
    assert "Welcome" in response.text

    # Check that the homepage contains the app name.
    assert "Calculations App" in response.text


def test_homepage_welcome_message():
    """Check that the homepage displays its welcome content."""
    response = client.get("/")

    assert response.status_code == 200
    assert "Welcome" in response.text
    assert "Calculations App" in response.text

    # Check that the homepage provides navigation options.
    assert "/login" in response.text
    assert "/register" in response.text

def test_homepage_extends_layout():
    """Check that the homepage inherits the main layout elements."""
    response = client.get("/")

    # Homepage should load successfully
    assert response.status_code == 200

    # Check that the shared layout elements exist
    assert "<html" in response.text
    assert "<header" in response.text
    assert "<footer" in response.text
    assert "<main" in response.text

    # Check that homepage-specific content is displayed
    assert "Welcome to the Calculations App" in response.text

def test_homepage_navigation_links():
    """Check that the homepage displays navigation links."""
    response = client.get("/")

    assert 'href="http://testserver/"' in response.text
    assert 'href="http://testserver/login"' in response.text
    assert 'href="http://testserver/register"' in response.text

def test_homepage_application_heading():
    """Check that the main application heading is displayed."""
    response = client.get("/")

    # Check that the homepage loads successfully
    assert response.status_code == 200

    # Check that the main application heading is displayed
    assert "Welcome to the Calculations App" in response.text

    # Check that an H1 heading exists
    assert "<h1" in response.text
    assert "</h1>" in response.text

def test_homepage_footer():
    """Check that the homepage displays copyright information."""
    response = client.get("/")

    assert "&copy; 2026 Calculations App. All rights reserved." in response.text


def test_homepage_stylesheet():
    """Check that the homepage includes the CSS stylesheet."""
    response = client.get("/")

    assert "/static/css/style.css" in response.text

def test_homepage_javascript():
    """Check that the homepage includes JavaScript functionality."""
    response = client.get("/")

    assert response.status_code == 200

    # Check that JavaScript is included
    assert "<script>" in response.text

    # Check that the notification functionality exists
    assert "removeToast" in response.text

def test_homepage_html_structure():
    """Check that the homepage contains the basic HTML document structure."""
    response = client.get("/")

    # Check successful response
    assert response.status_code == 200

    # Check basic HTML document structure
    assert "<!DOCTYPE html>" in response.text
    assert '<html lang="en">' in response.text
    assert "<head" in response.text
    assert "</head>" in response.text
    assert "<body" in response.text
    assert "</body>" in response.text
    assert "</html>" in response.text

def test_homepage_content_inside_main():
    """Check that the welcome content is included in the main section."""
    response = client.get("/")

    assert response.status_code == 200

    # Check that the main element exists
    assert "<main" in response.text
    assert "</main>" in response.text

    # Check that homepage content is displayed
    assert "Welcome to the Calculations App" in response.text

# ============================================================
# tests for login.html
# ============================================================
def test_login_page_status_code():
    """Check that the login page loads successfully."""
    response = client.get("/login")

    assert response.status_code == 200


def test_login_page_title():
    """Check that the login page has the correct title."""
    response = client.get("/login")

    assert "<title>Login</title>" in response.text

def test_login_page_heading():
    """Check that the welcome heading is displayed."""
    response = client.get("/login")

    # Check that the login page loads successfully
    assert response.status_code == 200

    # Check that the welcome heading is displayed
    assert "Welcome Back" in response.text

    # Check that the heading uses an H2 element
    assert "<h2" in response.text
    assert "</h2>" in response.text

def test_login_form_exists():
    """Check that the login form is displayed."""
    response = client.get("/login")

    assert 'id="loginForm"' in response.text


def test_username_field():
    """Check that the username input field exists."""
    response = client.get("/login")

    assert 'id="username"' in response.text
    assert 'name="username"' in response.text
    assert 'type="text"' in response.text


def test_password_field():
    """Check that the password input field exists."""
    response = client.get("/login")

    assert 'id="password"' in response.text
    assert 'name="password"' in response.text
    assert 'type="password"' in response.text


def test_remember_me_checkbox():
    """Check that the Remember me checkbox exists."""
    response = client.get("/login")

    assert 'id="remember"' in response.text
    assert 'type="checkbox"' in response.text
    assert "Remember me" in response.text


def test_sign_in_button():
    """Check that the Sign in button is displayed."""
    response = client.get("/login")

    assert 'type="submit"' in response.text
    assert "Sign in" in response.text


def test_error_alert_exists():
    """Check that the error alert container exists."""
    response = client.get("/login")

    assert 'id="errorAlert"' in response.text
    assert 'id="errorMessage"' in response.text
    assert 'role="alert"' in response.text


def test_success_alert_exists():
    """Check that the success alert container exists."""
    response = client.get("/login")

    assert 'id="successAlert"' in response.text
    assert 'id="successMessage"' in response.text
    assert 'role="alert"' in response.text


def test_register_link():
    """Check that the registration link is displayed."""
    response = client.get("/login")

    assert 'href="/register"' in response.text
    assert "Register now" in response.text


def test_forgot_password_link():
    """Check that the forgot password link is displayed."""
    response = client.get("/login")

    assert 'href="#"' in response.text
    assert "Forgot password?" in response.text

def test_login_page_navigation():
    """Check that the main navigation links are displayed."""
    response = client.get("/login")

    assert response.status_code == 200
    assert 'href="http://testserver/"' in response.text

def test_login_javascript_functions():
    """Check that the login JavaScript functionality is included."""
    response = client.get("/login")

    assert "showError" in response.text
    assert "showSuccess" in response.text
    assert "storeTokens" in response.text


def test_login_api_endpoint():
    """Check that the login API endpoint is referenced."""
    response = client.get("/login")

    assert "fetch('/users/login'" in response.text


def test_dashboard_redirect():
    """Check that successful login redirects to the dashboard."""
    response = client.get("/login")

    assert "window.location.href = '/dashboard'" in response.text


def test_remember_login_functionality():
    """Check that remember me functionality is included."""
    response = client.get("/login")

    assert "remember_login" in response.text
    assert "remembered_username" in response.text


def test_login_form_validation():
    """Check that basic form validation is included."""
    response = client.get("/login")

    assert "Please fill in all fields" in response.text


def test_login_error_handling():
    """Check that login error handling is included."""
    response = client.get("/login")

    assert "Login failed" in response.text
    assert "Invalid username or password" in response.text

# ============================================================
# tests for register.html
# ============================================================
def test_register_page_status_code():
    """Check that the registration page loads successfully."""
    response = client.get("/register")

    assert response.status_code == 200


def test_register_page_title():
    """Check that the registration page has the correct title."""
    response = client.get("/register")

    assert "<title>Register</title>" in response.text


def test_register_page_heading():
    """Check that the registration heading is displayed."""
    response = client.get("/register")

    assert "Create Account" in response.text


def test_registration_form_exists():
    """Check that the registration form is displayed."""
    response = client.get("/register")

    assert 'id="registrationForm"' in response.text


def test_username_field():
    """Check that the username input field exists."""
    response = client.get("/register")

    assert 'id="username"' in response.text
    assert 'name="username"' in response.text
    assert 'type="text"' in response.text


def test_email_field():
    """Check that the email input field exists."""
    response = client.get("/register")

    assert 'id="email"' in response.text
    assert 'name="email"' in response.text
    assert 'type="email"' in response.text


def test_first_name_field():
    """Check that the first name input field exists."""
    response = client.get("/register")

    assert 'id="first_name"' in response.text
    assert 'name="first_name"' in response.text
    assert 'type="text"' in response.text


def test_last_name_field():
    """Check that the last name input field exists."""
    response = client.get("/register")

    assert 'id="last_name"' in response.text
    assert 'name="last_name"' in response.text
    assert 'type="text"' in response.text


def test_password_field():
    """Check that the password input field exists."""
    response = client.get("/register")

    assert 'id="password"' in response.text
    assert 'name="password"' in response.text
    assert 'type="password"' in response.text


def test_confirm_password_field():
    """Check that the confirm password input field exists."""
    response = client.get("/register")

    assert 'id="confirm_password"' in response.text
    assert 'name="confirm_password"' in response.text
    assert 'type="password"' in response.text


def test_all_registration_fields_are_required():
    """Check that all registration input fields are required."""
    response = client.get("/register")

    assert 'id="username" name="username" required' in response.text
    assert 'id="email" name="email" required' in response.text
    assert 'id="first_name" name="first_name" required' in response.text
    assert 'id="last_name" name="last_name" required' in response.text
    assert 'id="password" name="password" required' in response.text
    assert 'id="confirm_password" name="confirm_password" required' in response.text


def test_register_button():
    """Check that the Register button is displayed."""
    response = client.get("/register")

    assert 'type="submit"' in response.text
    assert "Register" in response.text


def test_error_alert_exists():
    """Check that the error alert container exists."""
    response = client.get("/register")

    assert 'id="errorAlert"' in response.text
    assert 'id="errorMessage"' in response.text
    assert 'role="alert"' in response.text


def test_success_alert_exists():
    """Check that the success alert container exists."""
    response = client.get("/register")

    assert 'id="successAlert"' in response.text
    assert 'id="successMessage"' in response.text
    assert 'role="alert"' in response.text

def test_login_link():
    """Check that the login link is displayed on the registration page."""
    response = client.get("/register")

    assert response.status_code == 200
    assert 'href="/login"' in response.text

def test_registration_navigation_links():
    """Check that the main navigation links are displayed."""
    response = client.get("/register")

    assert response.status_code == 200

    # The layout uses an absolute URL for the home link.
    assert 'href="http://testserver/"' in response.text

    # The registration template uses a relative URL for login.
    assert 'href="/login"' in response.text

    # Match the actual text displayed in register.html.
    assert "Log in instead" in response.text

def test_registration_javascript_functions():
    """Check that the registration JavaScript functions are included."""
    response = client.get("/register")

    assert "showError" in response.text
    assert "showSuccess" in response.text
    assert "isValidEmail" in response.text
    assert "isValidPassword" in response.text


def test_registration_api_endpoint():
    """Check that the registration API endpoint is referenced."""
    response = client.get("/register")

    assert "fetch('/users/register'" in response.text


def test_username_validation():
    """Check that username validation is included."""
    response = client.get("/register")

    assert "Username must be at least 3 characters long" in response.text


def test_email_validation():
    """Check that email validation is included."""
    response = client.get("/register")

    assert "Please enter a valid email address" in response.text


def test_password_validation():
    """Check that password strength validation is included."""
    response = client.get("/register")

    assert "Password must be at least 8 characters long and contain uppercase, lowercase, and numbers" in response.text


def test_password_confirmation_validation():
    """Check that password confirmation validation is included."""
    response = client.get("/register")

    assert "Passwords do not match" in response.text

def test_realtime_password_match_validation():
    """Check that real-time password matching is included."""
    response = client.get("/register")

    assert response.status_code == 200

    # Check that the password matching function exists.
    assert "validatePasswordMatch" in response.text

    # Check that both password fields are referenced.
    assert "passwordInput" in response.text
    assert "confirmPasswordInput" in response.text

    # Check that mismatched passwords display an error.
    assert "passwordMatchError" in response.text
    assert "Passwords don't match" in response.text

    # Check that the error is displayed dynamically.
    assert "classList.remove('hidden')" in response.text
    assert "classList.add('hidden')" in response.text

    # Check that password validation runs as the user types.
    assert "confirmPasswordInput.addEventListener('input'" in response.text
    assert "passwordInput.addEventListener('change'" in response.text

    # Check that validation styling is applied.
    assert "setInputValidation" in response.text

def test_registration_success_message():
    """Check that the registration success message is included."""
    response = client.get("/register")

    assert "Registration successful! Redirecting to login..." in response.text


def test_registration_redirect():
    """Check that successful registration redirects users to login."""
    response = client.get("/register")

    assert "window.location.href = '/login'" in response.text


def test_registration_error_handling():
    """Check that registration error handling is included."""
    response = client.get("/register")

    assert "Registration failed" in response.text
    assert "An error occurred during registration" in response.text
