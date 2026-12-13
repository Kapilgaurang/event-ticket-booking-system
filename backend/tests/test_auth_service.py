
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.app.database import Base
from backend.app.models import User, Event, Booking
from backend.app.schemas.auth import UserRegister
from backend.app.services.auth_service import register_user, login_user


# Create a separate in-memory database for testing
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


def test_register_user_successfully(db_session):
    user_data = UserRegister(
        name="Gaurang",
        email="gaurang@example.com",
        password="StrongPass123",
    )

    user = register_user(db_session, user_data)

    assert user.id is not None
    assert user.name == "Gaurang"
    assert user.email == "gaurang@example.com"
    assert user.hashed_password != "StrongPass123"
    assert user.is_admin is False


def test_register_user_rejects_duplicate_email(db_session):
    user_data = UserRegister(
        name="Gaurang",
        email="gaurang@example.com",
        password="StrongPass123",
    )

    register_user(db_session, user_data)

    with pytest.raises(ValueError, match="Email is already registered"):
        register_user(db_session, user_data)


def test_login_user_successfully(db_session):
    user_data = UserRegister(
        name="Gaurang",
        email="gaurang@example.com",
        password="StrongPass123",
    )

    register_user(db_session, user_data)

    token = login_user(
        db_session,
        "gaurang@example.com",
        "StrongPass123",
    )

    assert isinstance(token, str)
    assert len(token) > 0


def test_login_user_rejects_wrong_password(db_session):
    user_data = UserRegister(
        name="Gaurang",
        email="gaurang@example.com",
        password="StrongPass123",
    )

    register_user(db_session, user_data)

    with pytest.raises(ValueError, match="Invalid email or password"):
        login_user(
            db_session,
            "gaurang@example.com",
            "WrongPassword123",
        )


def test_login_user_rejects_unknown_email(db_session):
    with pytest.raises(ValueError, match="Invalid email or password"):
        login_user(
            db_session,
            "unknown@example.com",
            "StrongPass123",
        )
