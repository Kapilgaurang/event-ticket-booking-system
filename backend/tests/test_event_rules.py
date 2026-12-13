
from datetime import datetime, timedelta

import pytest

from app.event_rules import validate_booking


def test_valid_booking_is_accepted():
    event_date = datetime.now() + timedelta(days=5)

    result = validate_booking(
        tickets=2,
        available_seats=10,
        event_date=event_date
    )

    assert result is True


def test_zero_tickets_are_rejected():
    event_date = datetime.now() + timedelta(days=5)

    with pytest.raises(ValueError):
        validate_booking(0, 10, event_date)


def test_negative_tickets_are_rejected():
    event_date = datetime.now() + timedelta(days=5)

    with pytest.raises(ValueError):
        validate_booking(-2, 10, event_date)


def test_booking_more_than_available_seats_is_rejected():
    event_date = datetime.now() + timedelta(days=5)

    with pytest.raises(ValueError):
        validate_booking(11, 10, event_date)


def test_past_event_booking_is_rejected():
    event_date = datetime.now() - timedelta(days=2)

    with pytest.raises(ValueError):
        validate_booking(2, 10, event_date)
