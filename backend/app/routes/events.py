
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models.user import User
from backend.app.schemas.event import (
    EventCreate,
    EventUpdate,
    EventResponse,
    AddSeatsRequest,
)
from backend.app.services.auth_dependencies import get_admin_user
from backend.app.services.event_service import (
    create_event,
    get_all_events,
    get_event_by_id,
    update_event,
    delete_event,
    add_seats,
)


router = APIRouter(
    prefix="/api/events",
    tags=["Events"],
)


# Create a new event (Admin only)
@router.post(
    "/",
    response_model=EventResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_new_event(
    event_data: EventCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user),
):
    try:
        return create_event(db, event_data)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        )


# Get all events (Public)
@router.get(
    "/",
    response_model=list[EventResponse],
)
def list_events(
    db: Session = Depends(get_db),
):
    return get_all_events(db)


# Get one event by ID (Public)
@router.get(
    "/{event_id}",
    response_model=EventResponse,
)
def get_event(
    event_id: int,
    db: Session = Depends(get_db),
):
    try:
        return get_event_by_id(db, event_id)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )


# Update an event (Admin only)
@router.put(
    "/{event_id}",
    response_model=EventResponse,
)
def update_existing_event(
    event_id: int,
    event_data: EventUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user),
):
    try:
        return update_event(db, event_id, event_data)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )


# Delete an event (Admin only)
@router.delete(
    "/{event_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remove_event(
    event_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user),
):
    try:
        delete_event(db, event_id)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )


# Add seats to an event (Admin only)
@router.post(
    "/{event_id}/add-seats",
    response_model=EventResponse,
)
def add_event_seats(
    event_id: int,
    seat_data: AddSeatsRequest,
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user),
):
    try:
        return add_seats(
            db,
            event_id,
            seat_data.seats,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST
            if str(error) != "Event not found"
            else status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )
