
from datetime import datetime


def validate_booking(
    tickets: int,
    available_seats: int,
    event_date: datetime
) -> bool:
    """
    Validate whether a ticket booking request is allowed.

    Raises:
        ValueError: If the booking violates any business rule.

    Returns:
        True: If the booking is valid.
    """

    # Rule 1: Ticket count must be a whole number.
    # Boolean values are also rejected.
    if isinstance(tickets, bool) or not isinstance(tickets, int):
        raise ValueError("Ticket count must be a whole number.")

    # Rule 2: At least one ticket must be booked.
    if tickets < 1:
        raise ValueError("You must book at least one ticket.")

    # Rule 3: Booking cannot exceed available seats.
    if tickets > available_seats:
        raise ValueError("Not enough seats available.")

    # Rule 4: Past events cannot be booked.
    current_time = datetime.now(tz=event_date.tzinfo)

    if event_date <= current_time:
        raise ValueError("Cannot book tickets for past events.")

    return True
