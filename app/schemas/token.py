
# app/schemas/token.py

"""
Module: token.py

Defines authentication token schemas and token types.
"""

from enum import Enum
from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    AliasChoices
)


# ------------------------------------------------------------------------------
# Token Types
# ------------------------------------------------------------------------------

class TokenType(str, Enum):
    """Valid JWT token types."""

    ACCESS = "access"
    REFRESH = "refresh"


# ------------------------------------------------------------------------------
# Basic Token Response
# ------------------------------------------------------------------------------

class Token(BaseModel):
    """Schema for authentication token responses."""

    access_token: str = Field(
        ...,
        description="JWT access token"
    )

    refresh_token: str = Field(
        ...,
        description="JWT refresh token"
    )

    token_type: str = Field(
        default="bearer",
        description="Token type"
    )

    expires_at: datetime = Field(
        ...,
        description="Access token expiration timestamp"
    )

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "access_token": "access_token_example",
                "refresh_token": "refresh_token_example",
                "token_type": "bearer",
                "expires_at": "2025-01-01T00:00:00Z"
            }
        }
    )


# ------------------------------------------------------------------------------
# JWT Payload Data
# ------------------------------------------------------------------------------

class TokenData(BaseModel):
    """Schema representing decoded JWT payload information."""

    user_id: UUID = Field(
        ...,
        validation_alias=AliasChoices("sub", "user_id"),
        description="User ID from the JWT subject"
    )

    exp: datetime = Field(
        ...,
        description="Token expiration timestamp"
    )

    jti: str = Field(
        ...,
        description="Unique token identifier"
    )

    token_type: TokenType = Field(
        ...,
        validation_alias=AliasChoices("type", "token_type"),
        description="Type of token"
    )

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )


# ------------------------------------------------------------------------------
# Complete Token Response
# ------------------------------------------------------------------------------

class TokenResponse(BaseModel):
    """Schema for token responses including user information."""

    access_token: str = Field(
        ...,
        description="JWT access token"
    )

    refresh_token: str = Field(
        ...,
        description="JWT refresh token"
    )

    token_type: str = Field(
        default="bearer",
        description="Token type"
    )

    expires_at: datetime = Field(
        ...,
        description="Access token expiration timestamp"
    )

    user_id: UUID = Field(
        ...,
        description="User's UUID"
    )

    username: str = Field(
        ...,
        description="User's username"
    )

    email: str = Field(
        ...,
        description="User's email address"
    )

    first_name: str = Field(
        ...,
        description="User's first name"
    )

    last_name: str = Field(
        ...,
        description="User's last name"
    )

    is_active: bool = Field(
        ...,
        description="User's active status"
    )

    is_verified: bool = Field(
        ...,
        description="User's verification status"
    )

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "access_token": "access_token_example",
                "refresh_token": "refresh_token_example",
                "token_type": "bearer",
                "expires_at": "2025-01-01T00:00:00Z",
                "user_id": "123e4567-e89b-12d3-a456-426614174000",
                "username": "johndoe",
                "email": "john.doe@example.com",
                "first_name": "John",
                "last_name": "Doe",
                "is_active": True,
                "is_verified": False
            }
        }
    )