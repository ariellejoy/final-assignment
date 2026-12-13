from enum import Enum
from pydantic import BaseModel, Field, ConfigDict, model_validator, field_validator
from typing import List, Optional
from uuid import UUID
from datetime import datetime

class CalculationType(str, Enum):
    """Valid calculation types"""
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
    """Base scheme for calculations"""
    type: CalculationType = Field(
        ...,
        description="Type of calculation (addition, subtraction, multiplication, division, power, root, modulus, integer_division, percentage, absolute_difference)",
        example="addition"
    )
    inputs: List[float] = Field(
        ...,
        description="List of numeric inputs for the calculation",
        example=[10.5, 3, 2],
        min_items=2
    )

    @field_validator("type", mode="before")
    @classmethodf
    def validate_type(cls, v):
        allowed = {e.value for e in CalculationType}
        # Ensure v is a string and check (in lowercase) if it's allowed.
        if not isinstance(v, str) or v.lower() not in allowed:
            raise ValueError(f"Type must be one of: {', '.join(sorted(allowed))}")
        return v.lower()

    @field_validator("inputs", mode="before")
    @classmethod
    def check_inputs_is_list(cls, v):
        if not isinstance(v, list):
            raise ValueError("Input should be a valid list")
        return v

    @model_validator(mode='after')
    def validate_inputs(self) -> "CalculationBase":
        """Validate inputs based on calculation type"""
        if len(self.inputs) < 2:
            raise ValueError("At least two numbers are required for calculation")
        if self.type == CalculationType.DIVISION:
            # Prevent division by zero (skip the first value as numerator)
            if any(x == 0 for x in self.inputs[1:]):
                raise ValueError("Cannot divide by zero")
        elif self.type == CalculationType.ROOT:
            # Prevent zero roots and negative intermediate values
            result = self.inputs[0]
            for value in self.inputs[1:]:
                if result < 0:
                    raise ValueError("Cannot calculate root of a negative number.")
                if value == 0:
                    raise ValueError("Zero root is undefined".)
                result = result ** (1 / value)
        elif self.type == CalculationType.MODULUS:
            # Prevent division by zero 
            if any(x == 0 for x in self.inputs[1:]):
                raise ValueError("Cannot divide by zero")
        elif self.type == CalculationType.INTEGER_DIVISION: 
            # Prevent division by zero
            if any(x == 0 for x in self.inputs[1:]):
                raise ValueError("Cannot divide by zero")
        elif self.type == CalculationType.PERCENTAGE:
            # Prevent division by zero 
            if self.inputs[1] == 0: 
                raise ValueError("Whole value cannot be zero.")
            # Prevent subsequent values also used as divisors
            if any(x == 0 for x in self.inputs[2:]):
                raise ValueError("Whole value cannot be zero.")
        return self

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "examples": [
                {"type": "addition", "inputs": [10.5, 3, 2]},
                {"type": "division", "inputs": [100, 2]}, 
                {"type": "root", "inputs": [256, 2, 2]},
                {"type": "percentage", "inputs": [50, 200, 45, 12]},
                {"type": "absolute_difference", "inputs": [20, 5, 3]}
            ]
        }
    )

class CalculationCreate(CalculationBase):
    """Schema for creating a new Calculation"""
    user_id: UUID = Field(
        ...,
        description="UUID of the user who owns this calculation",
        example="123e4567-e89b-12d3-a456-426614174000"
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "type": "addition",
                "inputs": [10.5, 3, 2],
                "user_id": "123e4567-e89b-12d3-a456-426614174000"
            }
        }
    )

class CalculationUpdate(BaseModel):
    """Schema for updating an existing Calculation"""
    inputs: Optional[List[float]] = Field(
        None,
        description="Updated list of numeric inputs for the calculation",
        example=[42, 7],
        min_items=2
    )

    @model_validator(mode='after')
    def validate_inputs(self) -> "CalculationUpdate":
        """Validate the inputs if they are being updated"""
        if self.inputs is not None and len(self.inputs) < 2:
            raise ValueError("At least two numbers are required for calculation")
        return self

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={"example": {"inputs": [42, 7]}}
    )

class CalculationRead(CalculationBase):
    """Schema for reading a Calculation from the database"""
    id: UUID = Field(
        ...,
        description="Unique UUID of the calculation",
        example="123e4567-e89b-12d3-a456-426614174999"
    )
    user_id: UUID = Field(
        ...,
        description="UUID of the user who owns this calculation",
        example="123e4567-e89b-12d3-a456-426614174000"
    )
    created_at: datetime = Field(..., description="Time when the calculation was created")
    updated_at: datetime = Field(..., description="Time when the calculation was last updated")
    result: float = Field(
        ...,
        description="Result of the calculation",
        example=15.5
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
