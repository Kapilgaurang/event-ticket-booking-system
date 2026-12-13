
from datetime import datetime, timedelta, timezone

import pytest
from pydantic import ValidationError

from backend.app.schemas.event import (
    EventCreate,
    EventUpdate,
    AddSeatsRequest,
)


def valid_event_data():
    return {
        "event_code": "TECH2027",
        "title": "Technology Conference",
        "description": "A conference about technology.",
        "location": "New Delhi",
        "event_date": datetime.now(timezone.utc) + timedelta(days=30),
        "total_seats": 100,
    }


def test_event_creation_with_valid_data():
    event = EventCreate(**valid_event_data())

    assert event.event_code == "TECH2027"
    assert event.title == "Technology Conference"
    assert event.total_seats == 100


def test_event_creation_rejects_empty_event_code():
    data = valid_event_data()
    data["event_code"] = ""

    with pytest.raises(ValidationError):
        EventCreate(**data)


def test_event_creation_rejects_empty_title():
    data = valid_event_data()
    data["title"] = ""

    with pytest.raises(ValidationError):
        EventCreate(**data)


def test_event_creation_rejects_zero_seats():
    data = valid_event_data()
    data["total_seats"] = 0

    with pytest.raises(ValidationError):
        EventCreate(**data)


def test_event_creation_rejects_negative_seats():
    data = valid_event_data()
    data["total_seats"] = -10

    with pytest.raises(ValidationError):
        EventCreate(**data)


def test_event_update_with_valid_data():
    event = EventUpdate(
        title="Updated Technology Conference",
        location="Mumbai",
    )

    assert event.title == "Updated Technology Conference"
    assert event.location == "Mumbai"


def test_event_update_allows_optional_fields():
    event = EventUpdate()

    assert event.title is None
    assert event.location is None


def test_add_seats_with_valid_number():
    request = AddSeatsRequest(seats=50)

    assert request.seats == 50


def test_add_seats_rejects_zero():
    with pytest.raises(ValidationError):
        AddSeatsRequest(seats=0)


def test_add_seats_rejects_negative_number():
    with pytest.raises(ValidationError):
        AddSeatsRequest(seats=-5)
