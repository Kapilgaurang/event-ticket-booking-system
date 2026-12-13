
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# Data required when an administrator creates an event
class EventCreate(BaseModel):
    event_code: str = Field(min_length=2, max_length=50)
    title: str = Field(min_length=2, max_length=200)
    description: str | None = Field(default=None, max_length=1000)
    location: str = Field(min_length=2, max_length=255)
    event_date: datetime
    total_seats: int = Field(gt=0)


# Data allowed when an administrator updates an event
class EventUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=200)
    description: str | None = Field(default=None, max_length=1000)
    location: str | None = Field(default=None, min_length=2, max_length=255)
    event_date: datetime | None = None


# Data returned when an event is requested
class EventResponse(BaseModel):
    id: int
    event_code: str
    title: str
    description: str | None
    location: str
    event_date: datetime
    total_seats: int
    available_seats: int

    model_config = ConfigDict(from_attributes=True)


# Data required when an administrator adds more seats
class AddSeatsRequest(BaseModel):
    seats: int = Field(gt=0)
