"""
Module: main.py

This module creates the FastAPI application for the calculator app.

Application functionality:
- User registration
- User authentication
- Calculation creation
- Calculation retrieval
- Calculation updates
- Calculation deletion
- Database persistence

Arithmetic operations are handled by app.operations through
the Calculation model.
"""

# ------------------------------------------------------------------------------
# Imports
# ------------------------------------------------------------------------------

from contextlib import asynccontextmanager
from datetime import datetime, timezone
from uuid import UUID
from typing import List
from pathlib import Path

from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    status,
    Request
)

from fastapi.responses import HTMLResponse
from fastapi.security import OAuth2PasswordRequestForm

from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from sqlalchemy import text
from sqlalchemy.orm import Session

import uvicorn

# Application imports
from app.auth.dependencies import get_current_active_user

from app.models.calculation import Calculation
from app.models.user import User

from app.schemas.calculation import (
    CalculationBase,
    CalculationRead,
    CalculationUpdate
)

from app.schemas.token import TokenResponse, TokenType
from app.schemas.user import UserCreate, UserResponse, UserLogin

from app.database import Base, get_db, engine

from app.auth.redis import close_redis, add_to_blacklist
from app.auth.jwt import oauth2_scheme, decode_token


# ------------------------------------------------------------------------------
# Database Startup and Shutdown
# ------------------------------------------------------------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):

    print("Creating tables...")

    Base.metadata.create_all(bind=engine)

    print("Tables created successfully!")

    yield

    await close_redis()

# ------------------------------------------------------------------------------
# FastAPI Application
# ------------------------------------------------------------------------------

app = FastAPI(
    title="Calculations API",
    description="API for managing users and mathematical calculations.",
    version="1.0.0",
    lifespan=lifespan
)


# ------------------------------------------------------------------------------
# Static Files and Templates
# ------------------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

templates = Jinja2Templates(
    directory=BASE_DIR / "templates"
)


# ------------------------------------------------------------------------------
# Web Page Routes
# ------------------------------------------------------------------------------

@app.get("/", response_class=HTMLResponse, tags=["web"])
def read_index(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.get("/login", response_class=HTMLResponse, tags=["web"])
def login_page(request: Request):
    return templates.TemplateResponse(
        "login.html",
        {"request": request}
    )


@app.get("/register", response_class=HTMLResponse, tags=["web"])
def register_page(request: Request):
    return templates.TemplateResponse(
        "register.html",
        {"request": request}
    )


@app.get("/dashboard", response_class=HTMLResponse, tags=["web"])
def dashboard_page(request: Request):
    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request}
    )


@app.get(
    "/dashboard/view/{calc_id}",
    response_class=HTMLResponse,
    tags=["web"]
)
def view_calculation_page(request: Request, calc_id: str):
    return templates.TemplateResponse(
        "view_calculation.html",
        {
            "request": request,
            "calc_id": calc_id
        }
    )


@app.get(
    "/dashboard/edit/{calc_id}",
    response_class=HTMLResponse,
    tags=["web"]
)
def edit_calculation_page(request: Request, calc_id: str):
    return templates.TemplateResponse(
        "edit_calculation.html",
        {
            "request": request,
            "calc_id": calc_id
        }
    )


# ------------------------------------------------------------------------------
# Health Endpoint
# ------------------------------------------------------------------------------

@app.get("/health", tags=["health"])
def read_health(db: Session = Depends(get_db)):
    """
    Check application and database availability.
    """

    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "ok",
            "database": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection unavailable."
        )


# ------------------------------------------------------------------------------
# User Registration Endpoint
# ------------------------------------------------------------------------------

@app.post(
    "/users/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["auth"]
)
def register(
    user_create: UserCreate,
    db: Session = Depends(get_db)
):
    """
    Register a new user.
    """

    user_data = user_create.model_dump(
        exclude={"confirm_password"}
    )

    try:
        user = User.register(db, user_data)

        db.commit()
        db.refresh(user)

        return user

    except ValueError as e:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


# ------------------------------------------------------------------------------
# User Login Endpoints
# ------------------------------------------------------------------------------

@app.post(
    "/users/login",
    response_model=TokenResponse,
    tags=["auth"]
)
def login_json(
    user_login: UserLogin,
    db: Session = Depends(get_db)
):
    """
    Authenticate a user using JSON credentials.
    """

    auth_result = User.authenticate(
        db,
        user_login.username,
        user_login.password
    )

    if auth_result is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    user = auth_result["user"]

    db.commit()

    expires_at = auth_result.get("expires_at")

    if expires_at is None:
        expires_at = datetime.now(timezone.utc)

    elif expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)

    return TokenResponse(
        access_token=auth_result["access_token"],
        refresh_token=auth_result["refresh_token"],
        token_type="bearer",
        expires_at=expires_at,
        user_id=user.id,
        username=user.username,
        email=user.email,
        first_name=user.first_name,
        last_name=user.last_name,
        is_active=user.is_active,
        is_verified=user.is_verified
    )


@app.post("/auth/token", tags=["auth"])
def login_form(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    Authenticate a user using form data for Swagger UI.
    """

    auth_result = User.authenticate(
        db,
        form_data.username,
        form_data.password
    )

    if auth_result is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return {
        "access_token": auth_result["access_token"],
        "token_type": "bearer"
    }

@app.post("/auth/logout", status_code=status.HTTP_204_NO_CONTENT, tags=["auth"])
async def logout(
    token: str = Depends(oauth2_scheme), 
    current_user: User = Depends(get_current_active_user)
):
    """
    Revoke the user's access token by adding its jti to the Redis blacklist until it would have expired.
    decode_token() rejects these tokens
    """
    payload = await decode_token(token, TokenType.ACCESS)
    await add_to_blacklist(payload["jti"], payload["exp"])

# ------------------------------------------------------------------------------
# Calculation Endpoints
# ------------------------------------------------------------------------------

# ------------------------------------------------------------------------------
# Create Calculation
# ------------------------------------------------------------------------------

@app.post(
    "/calculations",
    response_model=CalculationRead,
    status_code=status.HTTP_201_CREATED,
    tags=["calculations"]
)
def create_calculation(
    calculation_data: CalculationBase,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Create, calculate, and persist a calculation.

    CalculationBase validates the request.
    Calculation.create selects the appropriate model.
    get_result delegates arithmetic to operations.py.
    """

    try:
        new_calculation = Calculation.create(
            calculation_type=calculation_data.type.value,
            user_id=current_user.id,
            inputs=calculation_data.inputs
        )

        # Calculate using the appropriate operations.py function.
        new_calculation.result = new_calculation.get_result()

        # Save the calculation.
        db.add(new_calculation)
        db.commit()
        db.refresh(new_calculation)

        return new_calculation

    except (ValueError, OverflowError) as e:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )


# ------------------------------------------------------------------------------
# Browse / List Calculations
# ------------------------------------------------------------------------------

@app.get(
    "/calculations",
    response_model=List[CalculationRead],
    tags=["calculations"]
)
def list_calculations(
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Retrieve all calculations belonging to the authenticated user.
    """

    calculations = (
        db.query(Calculation)
        .filter(Calculation.user_id == current_user.id)
        .all()
    )

    return calculations


# ------------------------------------------------------------------------------
# Read / Retrieve Calculation
# ------------------------------------------------------------------------------

@app.get(
    "/calculations/{calc_id}",
    response_model=CalculationRead,
    tags=["calculations"]
)
def get_calculation(
    calc_id: str,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Retrieve a specific calculation belonging to the authenticated user.
    """

    try:
        calc_uuid = UUID(calc_id)

    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid calculation id format."
        )

    calculation = db.query(Calculation).filter(
        Calculation.id == calc_uuid,
        Calculation.user_id == current_user.id
    ).first()

    if not calculation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Calculation not found."
        )

    return calculation


# ------------------------------------------------------------------------------
# Update Calculation
# ------------------------------------------------------------------------------

@app.put(
    "/calculations/{calc_id}",
    response_model=CalculationRead,
    tags=["calculations"]
)
def update_calculation(
    calc_id: str,
    calculation_update: CalculationUpdate,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Update calculation inputs and recalculate the result.

    The existing calculation type is retained.
    """

    try:
        calc_uuid = UUID(calc_id)

    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid calculation id format."
        )

    calculation = db.query(Calculation).filter(
        Calculation.id == calc_uuid,
        Calculation.user_id == current_user.id
    ).first()

    if not calculation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Calculation not found."
        )

    if calculation_update.inputs is not None:

        try:
            calculation.inputs = calculation_update.inputs

            # Recalculate using the existing calculation type.
            calculation.result = calculation.get_result()

        except (ValueError, OverflowError) as e:
            db.rollback()

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e)
            )

    calculation.updated_at = datetime.utcnow()

    try:
        db.commit()
        db.refresh(calculation)

    except Exception:
        db.rollback()
        raise

    return calculation


# ------------------------------------------------------------------------------
# Delete Calculation
# ------------------------------------------------------------------------------

@app.delete(
    "/calculations/{calc_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["calculations"]
)
def delete_calculation(
    calc_id: str,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Delete a calculation belonging to the authenticated user.
    """

    try:
        calc_uuid = UUID(calc_id)

    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid calculation id format."
        )

    calculation = db.query(Calculation).filter(
        Calculation.id == calc_uuid,
        Calculation.user_id == current_user.id
    ).first()

    if not calculation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Calculation not found."
        )

    db.delete(calculation)
    db.commit()

    return None

# ------------------------------------------------------------------------------
# Main Block
# ------------------------------------------------------------------------------

if __name__ == "__main__":

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        log_level="info"
    )