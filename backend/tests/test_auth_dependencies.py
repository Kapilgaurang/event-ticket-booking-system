
from datetime import datetime, timedelta, timezone

import pytest
from fastapi import HTTPException
from jose import jwt

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.app.database import Base
from backend.app.models import User, Event, Booking
from backend.app.services.auth_dependencies import (
    get_current_user,
    get_admin_user,
)
from backend.app.services.security import (
    SECRET_KEY,
    ALGORITHM,
    hash_password,
    create_access_token,
)


@pytest.fixture
def db_session():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    Base.metadata.create_all(bind=test_engine)

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine,
    )

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=test_engine)
        test_engine.dispose()


@pytest.fixture
def test_user(db_session):
    user = User(
        name="Gaurang",
        email="gaurang@example.com",
        hashed_password=hash_password("StrongPass123"),
        is_admin=False,
    )

    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    return user


def test_get_current_user_with_valid_token(db_session, test_user):
    token = create_access_token(
        data={"sub": str(test_user.id)}
    )

    current_user = get_current_user(
        token=token,
        db=db_session,
    )

    assert current_user.id == test_user.id
    assert current_user.email == test_user.email


def test_get_current_user_rejects_invalid_token(db_session):
    with pytest.raises(HTTPException) as error:
        get_current_user(
            token="invalid.token.value",
            db=db_session,
        )

    assert error.value.status_code == 401


def test_get_current_user_rejects_expired_token(
    db_session,
    test_user,
):
    expired_time = datetime.now(timezone.utc) - timedelta(minutes=10)

    token = jwt.encode(
        {
            "sub": str(test_user.id),
            "exp": expired_time,
        },
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

    with pytest.raises(HTTPException) as error:
        get_current_user(
            token=token,
            db=db_session,
        )

    assert error.value.status_code == 401


def test_get_current_user_rejects_token_without_user_id(db_session):
    token = create_access_token(
        data={"role": "user"}
    )

    with pytest.raises(HTTPException) as error:
        get_current_user(
            token=token,
            db=db_session,
        )

    assert error.value.status_code == 401


def test_get_current_user_rejects_unknown_user(db_session):
    token = create_access_token(
        data={"sub": "99999"}
    )

    with pytest.raises(HTTPException) as error:
        get_current_user(
            token=token,
            db=db_session,
        )

    assert error.value.status_code == 401

def test_admin_user_is_allowed():
    admin = User(
        id=1,
        name="Admin",
        email="admin@example.com",
        hashed_password="hashed_password",
        is_admin=True,
    )

    result = get_admin_user(current_user=admin)

    assert result == admin


def test_normal_user_is_rejected_from_admin_access():
    normal_user = User(
        id=2,
        name="Gaurang",
        email="gaurang@example.com",
        hashed_password="hashed_password",
        is_admin=False,
    )

    with pytest.raises(HTTPException) as error:
        get_admin_user(current_user=normal_user)

    assert error.value.status_code == 403
    assert error.value.detail == "Admin privileges required"
