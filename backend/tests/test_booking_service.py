
import pytest

from datetime import datetime, timedelta, timezone

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.app.database import Base
from backend.app.models import User, Event, Booking
from backend.app.services.booking_service import (
    book_tickets,
    get_user_bookings,
    cancel_booking,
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
        hashed_password="hashed_password",
        is_admin=False,
    )

    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    return user


@pytest.fixture
def test_event(db_session):
    event = Event(
        event_code="TECH2027",
        title="Technology Conference",
        description="Technology event",
        location="New Delhi",
        event_date=datetime.now(timezone.utc) + timedelta(days=30),
        total_seats=100,
        available_seats=100,
    )

    db_session.add(event)
    db_session.commit()
    db_session.refresh(event)

    return event


def test_book_tickets_successfully(
    db_session,
    test_user,
    test_event,
):
    booking = book_tickets(
        db_session,
        test_user.id,
        test_event.id,
        2,
    )

    assert booking.id is not None
    assert booking.tickets == 2
    assert booking.status == "confirmed"
    assert test_event.available_seats == 98


def test_booking_rejects_zero_tickets(
    db_session,
    test_user,
    test_event,
):
    with pytest.raises(ValueError, match="greater than zero"):
        book_tickets(
            db_session,
            test_user.id,
            test_event.id,
            0,
        )


def test_booking_rejects_negative_tickets(
    db_session,
    test_user,
    test_event,
):
    with pytest.raises(ValueError, match="greater than zero"):
        book_tickets(
            db_session,
            test_user.id,
            test_event.id,
            -2,
        )


def test_booking_rejects_more_tickets_than_available(
    db_session,
    test_user,
    test_event,
):
    with pytest.raises(ValueError, match="Not enough seats available"):
        book_tickets(
            db_session,
            test_user.id,
            test_event.id,
            101,
        )


def test_booking_rejects_past_event(
    db_session,
    test_user,
):
    past_event = Event(
        event_code="PAST2026",
        title="Past Conference",
        description="Past event",
        location="Delhi",
        event_date=datetime.now(timezone.utc) - timedelta(days=10),
        total_seats=100,
        available_seats=100,
    )

    db_session.add(past_event)
    db_session.commit()
    db_session.refresh(past_event)

    with pytest.raises(ValueError, match="past events"):
        book_tickets(
            db_session,
            test_user.id,
            past_event.id,
            2,
        )


def test_booking_rejects_unknown_event(
    db_session,
    test_user,
):
    with pytest.raises(ValueError, match="Event not found"):
        book_tickets(
            db_session,
            test_user.id,
            99999,
            2,
        )


def test_get_user_bookings(
    db_session,
    test_user,
    test_event,
):
    book_tickets(
        db_session,
        test_user.id,
        test_event.id,
        2,
    )

    bookings = get_user_bookings(
        db_session,
        test_user.id,
    )

    assert len(bookings) == 1
    assert bookings[0].tickets == 2


def test_cancel_booking_successfully(
    db_session,
    test_user,
    test_event,
):
    booking = book_tickets(
        db_session,
        test_user.id,
        test_event.id,
        3,
    )

    cancelled_booking = cancel_booking(
        db_session,
        booking.id,
        test_user.id,
    )

    assert cancelled_booking.status == "cancelled"
    assert test_event.available_seats == 100


def test_cancel_booking_rejects_already_cancelled(
    db_session,
    test_user,
    test_event,
):
    booking = book_tickets(
        db_session,
        test_user.id,
        test_event.id,
        2,
    )

    cancel_booking(
        db_session,
        booking.id,
        test_user.id,
    )

    with pytest.raises(ValueError, match="already cancelled"):
        cancel_booking(
            db_session,
            booking.id,
            test_user.id,
        )


def test_user_cannot_cancel_another_users_booking(
    db_session,
    test_user,
    test_event,
):
    booking = book_tickets(
        db_session,
        test_user.id,
        test_event.id,
        2,
    )

    with pytest.raises(ValueError, match="Booking not found"):
        cancel_booking(
            db_session,
            booking.id,
            99999,
        )


def test_cancel_booking_rejects_unknown_booking(
    db_session,
    test_user,
):
    with pytest.raises(ValueError, match="Booking not found"):
        cancel_booking(
            db_session,
            99999,
            test_user.id,
        )
