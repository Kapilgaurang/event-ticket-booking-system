
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.app.database import Base
from backend.app.models import User, Event, Booking
from backend.app.schemas.event import EventCreate, EventUpdate
from backend.app.services.event_service import (
    create_event,
    get_all_events,
    get_event_by_id,
    update_event,
    delete_event,
    add_seats,
)

from datetime import datetime, timedelta, timezone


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


def valid_event_data():
    return EventCreate(
        event_code="TECH2027",
        title="Technology Conference",
        description="A technology event",
        location="New Delhi",
        event_date=datetime.now(timezone.utc) + timedelta(days=30),
        total_seats=100,
    )


def test_create_event_successfully(db_session):
    event = create_event(db_session, valid_event_data())

    assert event.id is not None
    assert event.event_code == "TECH2027"
    assert event.total_seats == 100
    assert event.available_seats == 100


def test_create_event_rejects_duplicate_code(db_session):
    event_data = valid_event_data()

    create_event(db_session, event_data)

    with pytest.raises(ValueError, match="Event code already exists"):
        create_event(db_session, event_data)


def test_get_all_events(db_session):
    first_event = valid_event_data()

    second_event = EventCreate(
        event_code="MUSIC2027",
        title="Music Festival",
        description="Live music",
        location="Mumbai",
        event_date=datetime.now(timezone.utc) + timedelta(days=60),
        total_seats=200,
    )

    create_event(db_session, first_event)
    create_event(db_session, second_event)

    events = get_all_events(db_session)

    assert len(events) == 2
    assert events[0].event_code == "TECH2027"
    assert events[1].event_code == "MUSIC2027"


def test_get_event_by_id(db_session):
    event = create_event(db_session, valid_event_data())

    result = get_event_by_id(db_session, event.id)

    assert result.id == event.id
    assert result.title == "Technology Conference"


def test_get_event_by_id_rejects_unknown_id(db_session):
    with pytest.raises(ValueError, match="Event not found"):
        get_event_by_id(db_session, 99999)


def test_update_event_successfully(db_session):
    event = create_event(db_session, valid_event_data())

    updated_event = update_event(
        db_session,
        event.id,
        EventUpdate(title="Updated Conference"),
    )

    assert updated_event.title == "Updated Conference"
    assert updated_event.location == "New Delhi"


def test_delete_event_successfully(db_session):
    event = create_event(db_session, valid_event_data())

    delete_event(db_session, event.id)

    assert db_session.query(Event).count() == 0


def test_delete_event_rejects_unknown_id(db_session):
    with pytest.raises(ValueError, match="Event not found"):
        delete_event(db_session, 99999)


def test_add_seats_successfully(db_session):
    event = create_event(db_session, valid_event_data())

    updated_event = add_seats(
        db_session,
        event.id,
        50,
    )

    assert updated_event.total_seats == 150
    assert updated_event.available_seats == 150


def test_add_seats_rejects_zero(db_session):
    event = create_event(db_session, valid_event_data())

    with pytest.raises(
        ValueError,
        match="Number of seats must be greater than zero",
    ):
        add_seats(db_session, event.id, 0)


def test_add_seats_rejects_negative_number(db_session):
    event = create_event(db_session, valid_event_data())

    with pytest.raises(
        ValueError,
        match="Number of seats must be greater than zero",
    ):
        add_seats(db_session, event.id, -10)
