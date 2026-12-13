
from sqlalchemy.orm import Session

from backend.app.models.event import Event
from backend.app.schemas.event import EventCreate, EventUpdate


def create_event(db: Session, event_data: EventCreate) -> Event:
    """Create a new event after checking its event code."""

    existing_event = (
        db.query(Event)
        .filter(Event.event_code == event_data.event_code)
        .first()
    )

    if existing_event:
        raise ValueError("Event code already exists")

    new_event = Event(
        event_code=event_data.event_code,
        title=event_data.title,
        description=event_data.description,
        location=event_data.location,
        event_date=event_data.event_date,
        total_seats=event_data.total_seats,
        available_seats=event_data.total_seats,
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


def get_all_events(db: Session) -> list[Event]:
    """Return all events."""

    return db.query(Event).order_by(Event.event_date.asc()).all()


def get_event_by_id(db: Session, event_id: int) -> Event:
    """Find an event using its ID."""

    event = db.query(Event).filter(Event.id == event_id).first()

    if event is None:
        raise ValueError("Event not found")

    return event


def update_event(
    db: Session,
    event_id: int,
    event_data: EventUpdate,
) -> Event:
    """Update the details of an existing event."""

    event = get_event_by_id(db, event_id)

    updated_fields = event_data.model_dump(exclude_unset=True)

    for field, value in updated_fields.items():
        setattr(event, field, value)

    db.commit()
    db.refresh(event)

    return event


def delete_event(db: Session, event_id: int) -> None:
    """Delete an existing event."""

    event = get_event_by_id(db, event_id)

    db.delete(event)
    db.commit()


def add_seats(
    db: Session,
    event_id: int,
    seats: int,
) -> Event:
    """Add more seats to an existing event."""

    if seats <= 0:
        raise ValueError("Number of seats must be greater than zero")

    event = get_event_by_id(db, event_id)

    event.total_seats += seats
    event.available_seats += seats

    db.commit()
    db.refresh(event)

    return event
