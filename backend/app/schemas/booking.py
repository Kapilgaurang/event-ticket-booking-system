
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# Information required to book tickets
class BookingCreate(BaseModel):
    tickets: int = Field(gt=0)


# Information returned after a booking
class BookingResponse(BaseModel):
    id: int
    user_id: int
    event_id: int
    tickets: int
    status: str
    booking_date: datetime

    model_config = ConfigDict(from_attributes=True)
