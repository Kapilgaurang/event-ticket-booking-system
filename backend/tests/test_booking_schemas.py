
import pytest
from pydantic import ValidationError

from backend.app.schemas.booking import BookingCreate


def test_booking_accepts_valid_ticket_count():
    booking = BookingCreate(tickets=2)

    assert booking.tickets == 2


def test_booking_rejects_zero_tickets():
    with pytest.raises(ValidationError):
        BookingCreate(tickets=0)


def test_booking_rejects_negative_tickets():
    with pytest.raises(ValidationError):
        BookingCreate(tickets=-5)


def test_booking_accepts_one_ticket():
    booking = BookingCreate(tickets=1)

    assert booking.tickets == 1


def test_booking_rejects_decimal_ticket_count():
    with pytest.raises(ValidationError):
        BookingCreate(tickets=2.5)
