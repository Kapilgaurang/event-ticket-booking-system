
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models.user import User
from backend.app.schemas.booking import BookingCreate, BookingResponse
from backend.app.services.auth_dependencies import get_current_user
from backend.app.services.booking_service import (
    book_tickets,
    get_user_bookings,
    cancel_booking,
)


router = APIRouter(
    prefix="/api",
    tags=["Bookings"],
)


# Book tickets for an event (Authenticated users)
@router.post(
    "/events/{event_id}/book",
    response_model=BookingResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_booking(
    event_id: int,
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return book_tickets(
            db,
            current_user.id,
            event_id,
            booking_data.tickets,
        )

    except ValueError as error:
        message = str(error)

        if message == "Event not found":
            status_code = status.HTTP_404_NOT_FOUND
        else:
            status_code = status.HTTP_400_BAD_REQUEST

        raise HTTPException(
            status_code=status_code,
            detail=message,
        )


# Get bookings belonging to the logged-in user
@router.get(
    "/bookings/me",
    response_model=list[BookingResponse],
)
def list_my_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_user_bookings(
        db,
        current_user.id,
    )


# Cancel a booking (Only its owner)
@router.post(
    "/bookings/{booking_id}/cancel",
    response_model=BookingResponse,
)
def cancel_my_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return cancel_booking(
            db,
            booking_id,
            current_user.id,
        )

    except ValueError as error:
        message = str(error)

        if message == "Associated event not found":
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        else:
            status_code = status.HTTP_400_BAD_REQUEST

        if message == "Booking not found":
            status_code = status.HTTP_404_NOT_FOUND

        raise HTTPException(
            status_code=status_code,
            detail=message,
        )
