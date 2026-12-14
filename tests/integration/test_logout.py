# tests/integration/test_logout.py
"""
Integration tests for POST /auth/logout.

These use the real Redis blacklist and the real token checks, so
they confirm that a logged-out token is rejected by other routes.
"""

from app.auth.jwt import create_token
from app.schemas.token import TokenType


def test_logout_returns_204(client, auth_headers):
    """Logging out with a valid token succeeds with no response body."""

    response = client.post("/auth/logout", headers=auth_headers)

    assert response.status_code == 204
    assert response.content == b""


def test_revoked_token_is_rejected_by_protected_routes(client, auth_headers):
    """After logout, the same token can no longer access protected routes."""

    # The token works before logout
    assert client.get("/calculations", headers=auth_headers).status_code == 200

    client.post("/auth/logout", headers=auth_headers)

    response = client.get("/calculations", headers=auth_headers)

    assert response.status_code == 401
    assert response.json()["detail"] == "Token has been revoked"


def test_logout_twice_with_same_token_fails(client, auth_headers):
    """A revoked token can't be used to log out again."""

    assert client.post("/auth/logout", headers=auth_headers).status_code == 204

    response = client.post("/auth/logout", headers=auth_headers)

    assert response.status_code == 401


def test_logout_without_token_fails(client):
    """Logout requires authentication."""

    response = client.post("/auth/logout")

    assert response.status_code == 401


def test_logout_with_invalid_token_fails(client):
    """A malformed token is rejected."""

    response = client.post(
        "/auth/logout",
        headers={"Authorization": "Bearer not-a-real-token"}
    )

    assert response.status_code == 401


def test_logout_only_revokes_that_token(client, test_user, auth_headers):
    """Logging out one session does not log out the user's other tokens."""

    other_token = create_token(user_id=test_user.id, token_type=TokenType.ACCESS)
    other_headers = {"Authorization": f"Bearer {other_token}"}

    client.post("/auth/logout", headers=auth_headers)

    assert client.get("/calculations", headers=auth_headers).status_code == 401
    assert client.get("/calculations", headers=other_headers).status_code == 200