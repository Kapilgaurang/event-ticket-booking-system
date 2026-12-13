
from jose import jwt

from backend.app.services.security import (
    hash_password,
    verify_password,
    create_access_token,
    SECRET_KEY,
    ALGORITHM,
)


def test_password_is_hashed():
    password = "StrongPass123"

    hashed_password = hash_password(password)

    assert hashed_password != password
    assert hashed_password.startswith("$2b$")


def test_correct_password_is_verified():
    password = "StrongPass123"
    hashed_password = hash_password(password)

    assert verify_password(password, hashed_password) is True


def test_incorrect_password_is_rejected():
    hashed_password = hash_password("StrongPass123")

    assert verify_password("WrongPass123", hashed_password) is False


def test_access_token_is_created():
    token = create_access_token({"sub": "1"})

    assert isinstance(token, str)
    assert len(token) > 0


def test_access_token_contains_user_information():
    token = create_access_token({"sub": "1"})

    decoded_token = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    assert decoded_token["sub"] == "1"
    assert "exp" in decoded_token
