
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from backend.app.models.booking import Booking
from backend.app.models.event import Event


def book_tickets(
    db: Session,
    user_id: int,
    event_id: int,
    tickets: int,
) -> Booking:
    """Book tickets for an event."""

    if tickets <= 0:
        raise ValueError("Number of tickets must be greater than zero")

    event = (
        db.query(Event)
        .filter(Event.id == event_id)
        .with_for_update()
        .first()
    )

    if event is None:
        raise ValueError("Event not found")

    now = datetime.now(timezone.utc)
    event_date = event.event_date

    if event_date.tzinfo is None:
        event_date = event_date.replace(tzinfo=timezone.utc)

    if event_date <= now:
        raise ValueError("Cannot book tickets for past events")

    if tickets > event.available_seats:
        raise ValueError("Not enough seats available")

    booking = Booking(
        user_id=user_id,
        event_id=event_id,
        tickets=tickets,
        status="confirmed",
    )

    event.available_seats -= tickets

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return booking


def get_user_bookings(
    db: Session,
    user_id: int,
) -> list[Booking]:
    """Return all bookings belonging to a user."""

    return (
        db.query(Booking)
        .filter(Booking.user_id == user_id)
        .order_by(Booking.booking_date.desc())
        .all()
    )


def cancel_booking(
    db: Session,
    booking_id: int,
    user_id: int,
) -> Booking:
    """Cancel a user's booking and restore the available seats."""

    booking = (
        db.query(Booking)
        .filter(
            Booking.id == booking_id,
            Booking.user_id == user_id,
        )
        .with_for_update()
        .first()
    )

    if booking is None:
        raise ValueError("Booking not found")

    if booking.status == "cancelled":
        raise ValueError("Booking is already cancelled")

    if booking.status != "confirmed":
        raise ValueError("Booking cannot be cancelled")

    event = (
        db.query(Event)
        .filter(Event.id == booking.event_id)
        .with_for_update()
        .first()
    )

    if event is None:
        raise ValueError("Associated event not found")

    booking.status = "cancelled"
    event.available_seats += booking.tickets

    db.commit()
    db.refresh(booking)

    return booking
