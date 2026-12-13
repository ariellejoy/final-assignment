# app/schemas/calculation.py


"""
Module: calculation.py

This module defines Pydantic schemas for calculation requests
and responses.

Supported calculation types:
- addition
- subtraction
- multiplication
- division
- power
- root
- modulus
- integer_division
- percentage
- absolute_difference

The schemas validate incoming and outgoing API data.
Arithmetic calculations are handled by app.operations.
"""

from enum import Enum
from math import isfinite
from typing import List, Optional
from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    Field,
    ConfigDict,
    model_validator,
    field_validator
)


class CalculationType(str, Enum):
    """Valid calculation types."""

    ADDITION = "addition"
    SUBTRACTION = "subtraction"
    MULTIPLICATION = "multiplication"
    DIVISION = "division"
    POWER = "power"
    ROOT = "root"
    MODULUS = "modulus"
    INTEGER_DIVISION = "integer_division"
    PERCENTAGE = "percentage"
    ABSOLUTE_DIFFERENCE = "absolute_difference"


class CalculationBase(BaseModel):
    """Base schema for calculations."""

    type: CalculationType = Field(
        ...,
        description="Type of calculation",
        examples=["addition"]
    )

    inputs: List[float] = Field(
        ...,
        description="List of two or more numeric inputs",
        examples=[[10.5, 3, 2]],
        min_length=2
    )

    @field_validator("type", mode="before")
    @classmethod
    def validate_type(cls, v):
        """Validate and normalize the calculation type."""

        allowed = {e.value for e in CalculationType}

        if not isinstance(v, str) or v.lower() not in allowed:
            raise ValueError(
                f"Type must be one of: {', '.join(sorted(allowed))}"
            )

        return v.lower()

    @field_validator("inputs", mode="before")
    @classmethod
    def check_inputs_is_list(cls, v):
        """Ensure inputs are provided as a list."""

        if not isinstance(v, list):
            raise ValueError("Input should be a valid list.")

        return v

    @field_validator("inputs", mode="before")
    @classmethod
    def reject_boolean_inputs(cls, values):
        """Reject Boolean values in numeric inputs."""

        if isinstance(values, list):
            if any(isinstance(value, bool) for value in values):
                raise ValueError("Boolean values are not allowed.")

        return values

    @field_validator("inputs")
    @classmethod
    def validate_numeric_inputs(cls, values):
        """Ensure all inputs are finite numbers."""

        for value in values:
            if not isfinite(value):
                raise ValueError(
                    "All inputs must be finite numbers."
                )

        return values

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "examples": [
                {
                    "type": "addition",
                    "inputs": [10.5, 3, 2]
                },
                {
                    "type": "division",
                    "inputs": [100, 2, 5]
                },
                {
                    "type": "power",
                    "inputs": [2, 3, 2]
                },
                {
                    "type": "root",
                    "inputs": [256, 2, 2]
                },
                {
                    "type": "modulus",
                    "inputs": [20, 6, 3]
                },
                {
                    "type": "integer_division",
                    "inputs": [100, 5, 2]
                },
                {
                    "type": "percentage",
                    "inputs": [50, 200, 2]
                },
                {
                    "type": "absolute_difference",
                    "inputs": [20, 5, 3]
                }
            ]
        }
    )


class CalculationCreate(CalculationBase):
    """Schema for creating a new calculation."""

    user_id: UUID = Field(
        ...,
        description="UUID of the user who owns this calculation",
        examples=[
            "123e4567-e89b-12d3-a456-426614174000"
        ]
    )

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "type": "addition",
                "inputs": [10.5, 3, 2],
                "user_id": "123e4567-e89b-12d3-a456-426614174000"
            }
        }
    )


class CalculationUpdate(BaseModel):
    """Schema for updating an existing calculation."""

    inputs: Optional[List[float]] = Field(
        None,
        description="Updated list of two or more numeric inputs",
        examples=[[42, 7]],
        min_length=2
    )

    @field_validator("inputs", mode="before")
    @classmethod
    def check_inputs_is_list(cls, v):
        """Ensure updated inputs are provided as a list."""

        if v is not None and not isinstance(v, list):
            raise ValueError("Input should be a valid list.")

        return v

    @field_validator("inputs", mode="before")
    @classmethod
    def reject_boolean_inputs(cls, values):
        """Reject Boolean values in numeric inputs."""

        if values is not None and isinstance(values, list):
            if any(isinstance(value, bool) for value in values):
                raise ValueError("Boolean values are not allowed.")

        return values

    @field_validator("inputs")
    @classmethod
    def validate_numeric_inputs(cls, values):
        """Ensure updated inputs are finite numbers."""

        if values is not None:
            for value in values:
                if not isfinite(value):
                    raise ValueError(
                        "All inputs must be finite numbers."
                    )

        return values

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "inputs": [42, 7]
            }
        }
    )


class CalculationRead(CalculationBase):
    """Schema for reading a calculation from the database."""

    id: UUID = Field(
        ...,
        description="Unique UUID of the calculation",
        examples=[
            "123e4567-e89b-12d3-a456-426614174999"
        ]
    )

    user_id: UUID = Field(
        ...,
        description="UUID of the user who owns this calculation",
        examples=[
            "123e4567-e89b-12d3-a456-426614174000"
        ]
    )

    created_at: datetime = Field(
        ...,
        description="Time when the calculation was created"
    )

    updated_at: datetime = Field(
        ...,
        description="Time when the calculation was last updated"
    )

    result: float = Field(
        ...,
        description="Result of the calculation",
        examples=[15.5]
    )

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174999",
                "user_id": "123e4567-e89b-12d3-a456-426614174000",
                "type": "addition",
                "inputs": [10.5, 3, 2],
                "result": 15.5,
                "created_at": "2025-01-01T00:00:00",
                "updated_at": "2025-01-01T00:00:00"
            }
        }
    )
