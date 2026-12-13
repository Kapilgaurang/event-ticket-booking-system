
from sqlalchemy.orm import Session

from backend.app.models.user import User
from backend.app.schemas.auth import UserRegister
from backend.app.services.security import (
    hash_password,
    verify_password,
    create_access_token,
)


def register_user(db: Session, user_data: UserRegister) -> User:
    """Register a new user."""

    existing_user = (
        db.query(User)
        .filter(User.email == user_data.email)
        .first()
    )

    if existing_user:
        raise ValueError("Email is already registered")

    new_user = User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=hash_password(user_data.password),
        is_admin=False,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login_user(db: Session, email: str, password: str) -> str:
    """Authenticate a user and return a JWT access token."""

    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if not user or not verify_password(
        password,
        user.hashed_password
    ):
        raise ValueError("Invalid email or password")

    access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    return access_token
