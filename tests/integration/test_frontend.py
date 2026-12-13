import pytest

# ============================================================
# HOMEPAGE TESTS
# ============================================================

def test_homepage_loads(page, base_url):
    """UI01: Homepage loads successfully."""

    response = page.goto(base_url)

    assert response.status == 200
    assert page.title() == "Home"

    assert page.get_by_role(
        "heading",
        name="Welcome to the Calculations App"
    ).is_visible()


def test_homepage_displays_features(page, base_url):
    """UI02: Homepage displays all three application features."""

    page.goto(base_url)

    assert page.get_by_role(
        "heading", name="Simple Calculations"
    ).is_visible()

    assert page.get_by_role(
        "heading", name="Save History"
    ).is_visible()

    assert page.get_by_role(
        "heading", name="Edit & Update"
    ).is_visible()


def test_homepage_displays_how_it_works(page, base_url):
    """UI03: Homepage displays the three application steps."""

    page.goto(base_url)

    assert page.get_by_role(
        "heading", name="How to Use the Calculator"
    ).is_visible()

    assert page.get_by_role(
        "heading", name="Create Account"
    ).is_visible()

    assert page.get_by_role(
        "heading", name="Enter Values"
    ).is_visible()

    assert page.get_by_role(
        "heading", name="View Results"
    ).is_visible()


# ============================================================
# NAVIGATION TESTS
# ============================================================

def test_homepage_login_link(page, base_url):
    """UI04: Login button navigates to the login page."""

    page.goto(base_url)

    page.get_by_role(
        "link", name="Login", exact=True
    ).click()

    page.wait_for_url("**/login")

    assert page.url.endswith("/login")


def test_homepage_register_link(page, base_url):
    """UI05: Register button navigates to registration."""

    page.goto(base_url)

    page.get_by_role(
        "link", name="Register", exact=True
    ).click()

    page.wait_for_url("**/register")

    assert page.url.endswith("/register")


def test_brand_link_returns_to_homepage(page, base_url):
    """UI06: Clicking the application logo returns home."""

    page.goto(base_url)

    page.locator("#brandLink").click()

    assert page.url == base_url + "/"


# ============================================================
# AUTHENTICATION DISPLAY TESTS
# ============================================================

def test_logout_button_hidden_when_logged_out(page, base_url):
    """UI07: Logout button is hidden when no token exists."""

    page.goto(base_url)

    logout_button = page.locator("#layoutLogoutBtn")

    assert not logout_button.is_visible()


def test_welcome_message_displayed_when_logged_in(
    page, base_url
):
    """UI08: Username is displayed when logged in."""

    page.add_init_script("""
        localStorage.setItem('access_token', 'test-token');
        localStorage.setItem('username', 'TestUser');
    """)

    page.goto(base_url)

    welcome = page.locator("#layoutUserWelcome")

    assert welcome.is_visible()
    assert welcome.inner_text() == "Welcome, TestUser!"


def test_logout_button_visible_when_logged_in(
    page, base_url
):
    """UI09: Logout button is visible when authenticated."""

    page.add_init_script("""
        localStorage.setItem('access_token', 'test-token');
    """)

    page.goto(base_url)

    assert page.locator(
        "#layoutLogoutBtn"
    ).is_visible()



def test_logout_redirects_to_login(page, base_url):
    """UI10: Logging out redirects the user to the login page."""

    page.add_init_script("""
        localStorage.setItem('access_token', 'test-token');
        localStorage.setItem('username', 'TestUser');
    """)

    page.goto(base_url)

    page.once("dialog", lambda dialog: dialog.accept())

    page.locator("#layoutLogoutBtn").click()

    page.wait_for_url("**/login", timeout=5000)

    assert page.url.endswith("/login")

# ============================================================
# FOOTER TESTS
# ============================================================

def test_footer_is_displayed(page, base_url):
    """UI11: Shared footer appears on the homepage."""

    page.goto(base_url)

    footer = page.locator("footer")

    assert footer.is_visible()

    assert footer.get_by_text(
        "All rights reserved."
    ).is_visible()


# ============================================================
# RESPONSIVE DESIGN TESTS
# ============================================================

def test_homepage_mobile_layout(page, base_url):
    """UI12: Homepage displays correctly on mobile screens."""

    page.set_viewport_size({
        "width": 375,
        "height": 812
    })

    page.goto(base_url)

    assert page.get_by_role(
        "heading",
        name="Welcome to the Calculations App"
    ).is_visible()

    assert page.locator("body").is_visible()

    # Check that the page does not overflow horizontally.
    dimensions = page.evaluate("""
        () => ({
            viewport: document.documentElement.clientWidth,
            page: document.documentElement.scrollWidth
        })
    """)

    assert dimensions["page"] <= dimensions["viewport"]
