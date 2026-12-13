
import pytest
from pydantic import ValidationError

from backend.app.schemas.auth import UserRegister, UserLogin


def test_user_registration_accepts_valid_details():
    user = UserRegister(
        name="Gaurang",
        email="gaurang@example.com",
        password="StrongPass123"
    )

    assert user.name == "Gaurang"
    assert user.email == "gaurang@example.com"


def test_user_registration_rejects_invalid_email():
    with pytest.raises(ValidationError):
        UserRegister(
            name="Gaurang",
            email="invalid-email",
            password="StrongPass123"
        )


def test_user_registration_rejects_short_password():
    with pytest.raises(ValidationError):
        UserRegister(
            name="Gaurang",
            email="gaurang@example.com",
            password="123"
        )


def test_user_registration_rejects_short_name():
    with pytest.raises(ValidationError):
        UserRegister(
            name="G",
            email="gaurang@example.com",
            password="StrongPass123"
        )


def test_user_login_accepts_valid_details():
    user = UserLogin(
        email="gaurang@example.com",
        password="StrongPass123"
    )

    assert user.email == "gaurang@example.com"
