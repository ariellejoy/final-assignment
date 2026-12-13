
# app/models/calculation.py

"""
Module: calculation.py

This module defines SQLAlchemy models for storing calculations.

Calculation results are computed using the arithmetic functions
defined in app.operations.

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
"""

from datetime import datetime
import uuid
from typing import List

from sqlalchemy import Column, String, DateTime, ForeignKey, JSON, Float
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship, declared_attr

from app.database import Base

from app.operations import (
    add,
    subtract,
    multiply,
    divide,
    power,
    root,
    modulus,
    integer_division,
    percentage,
    absolute_difference
)


# Map calculation types to their corresponding arithmetic functions

CALCULATION_OPERATIONS = {
    "addition": add,
    "subtraction": subtract,
    "multiplication": multiply,
    "division": divide,
    "power": power,
    "root": root,
    "modulus": modulus,
    "integer_division": integer_division,
    "percentage": percentage,
    "absolute_difference": absolute_difference,
}


class AbstractCalculation:
    """Abstract base class for calculations"""

    @declared_attr
    def __tablename__(cls):
        return "calculations"

    @declared_attr
    def id(cls):
        return Column(
            UUID(as_uuid=True),
            primary_key=True,
            default=uuid.uuid4,
            nullable=False
        )

    @declared_attr
    def user_id(cls):
        return Column(
            UUID(as_uuid=True),
            ForeignKey("users.id", ondelete="CASCADE"),
            nullable=False,
            index=True
        )

    @declared_attr
    def type(cls):
        return Column(
            String(50),
            nullable=False,
            index=True
        )

    @declared_attr
    def inputs(cls):
        return Column(
            JSON,
            nullable=False
        )

    @declared_attr
    def result(cls):
        return Column(
            Float,
            nullable=True
        )

    @declared_attr
    def created_at(cls):
        return Column(
            DateTime,
            default=datetime.utcnow,
            nullable=False
        )

    @declared_attr
    def updated_at(cls):
        return Column(
            DateTime,
            default=datetime.utcnow,
            onupdate=datetime.utcnow,
            nullable=False
        )

    @declared_attr
    def user(cls):
        return relationship(
            "User",
            back_populates="calculations"
        )

    @classmethod
    def create(
        cls,
        calculation_type: str,
        user_id: uuid.UUID,
        inputs: List[float]
    ) -> "Calculation":
        """Factory method to create calculations."""

        calculation_classes = {
            "addition": Addition,
            "subtraction": Subtraction,
            "multiplication": Multiplication,
            "division": Division,
            "power": Power,
            "root": Root,
            "modulus": Modulus,
            "integer_division": IntegerDivision,
            "percentage": Percentage,
            "absolute_difference": AbsoluteDifference,
        }

        if not isinstance(calculation_type, str):
            raise ValueError("Calculation type must be a string.")

        calculation_class = calculation_classes.get(
            calculation_type.lower()
        )

        if calculation_class is None:
            raise ValueError(
                f"Unsupported calculation type: {calculation_type}"
            )

        return calculation_class(
            user_id=user_id,
            inputs=inputs
        )

    def get_result(self) -> float:
        """Compute the result using the operations module."""

        if not isinstance(self.inputs, list):
            raise ValueError("Inputs must be a list of numbers.")

        operation = CALCULATION_OPERATIONS.get(self.type)

        if operation is None:
            raise ValueError(
                f"Unsupported calculation type: {self.type}"
            )

        if len(self.inputs) < 2:
            raise ValueError(
                "At least two numbers are required."
            )

        result = operation(*self.inputs)

        return result

    def __repr__(self):
        return (
            f"<Calculation(type={self.type}, "
            f"inputs={self.inputs}, result={self.result})>"
        )


class Calculation(Base, AbstractCalculation):
    """Base calculation model."""

    __mapper_args__ = {
        "polymorphic_on": "type",
        "polymorphic_identity": "calculation",
    }


class Addition(Calculation):
    """Addition calculation."""

    __mapper_args__ = {
        "polymorphic_identity": "addition"
    }


class Subtraction(Calculation):
    """Subtraction calculation."""

    __mapper_args__ = {
        "polymorphic_identity": "subtraction"
    }


class Multiplication(Calculation):
    """Multiplication calculation."""

    __mapper_args__ = {
        "polymorphic_identity": "multiplication"
    }


class Division(Calculation):
    """Division calculation."""

    __mapper_args__ = {
        "polymorphic_identity": "division"
    }


class Power(Calculation):
    """Power calculation."""

    __mapper_args__ = {
        "polymorphic_identity": "power"
    }


class Root(Calculation):
    """Root calculation."""

    __mapper_args__ = {
        "polymorphic_identity": "root"
    }


class Modulus(Calculation):
    """Modulus calculation."""

    __mapper_args__ = {
        "polymorphic_identity": "modulus"
    }


class IntegerDivision(Calculation):
    """Integer division calculation."""

    __mapper_args__ = {
        "polymorphic_identity": "integer_division"
    }


class Percentage(Calculation):
    """Percentage calculation."""

    __mapper_args__ = {
        "polymorphic_identity": "percentage"
    }


class AbsoluteDifference(Calculation):
    """Absolute difference calculation."""

    __mapper_args__ = {
        "polymorphic_identity": "absolute_difference"
    }
