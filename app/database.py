# app/database.py

"""
Module: database.py

Manages SQLAlchemy database connectivity, sessions,
and the declarative base used throughout the application.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import (
    sessionmaker,
    declarative_base
)

from app.core.config import get_settings
settings = get_settings()

# ------------------------------------------------------------------------------
# Database Configuration
# ------------------------------------------------------------------------------

SQLALCHEMY_DATABASE_URL = settings.DATABASE_URL

# ------------------------------------------------------------------------------
# Database Engine
# ------------------------------------------------------------------------------

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    pool_pre_ping=True
)

# ------------------------------------------------------------------------------
# Session Factory
# ------------------------------------------------------------------------------

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# ------------------------------------------------------------------------------
# Declarative Base
# ------------------------------------------------------------------------------

Base = declarative_base()

# ------------------------------------------------------------------------------
# Database Dependency
# ------------------------------------------------------------------------------

def get_db():
    """
    Provide a database session for each request.

    The session is automatically closed after the request finishes.
    Transaction commits and rollbacks are managed by the calling
    application logic.
    """

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

# ------------------------------------------------------------------------------
# Database Engine Factory
# ------------------------------------------------------------------------------

def get_engine(database_url: str = SQLALCHEMY_DATABASE_URL):
    """
    Create a new SQLAlchemy engine.

    Useful for testing and alternative database connections.
    """

    return create_engine(
        database_url,
        pool_pre_ping=True
    )

# ------------------------------------------------------------------------------
# Session Factory
# ------------------------------------------------------------------------------

def get_sessionmaker(engine):
    """
    Create a sessionmaker bound to a specified engine.
    """

    return sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine
    )