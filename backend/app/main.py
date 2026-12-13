
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.routes.auth import router as auth_router
from backend.app.routes.events import router as events_router
from backend.app.routes.bookings import router as bookings_router


# Create FastAPI application
app = FastAPI(
    title="Event Ticket Booking System",
    description="API for managing events and ticket bookings",
    version="1.0.0",
)


# Configure CORS to allow communication with React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register application routes
app.include_router(auth_router)
app.include_router(events_router)
app.include_router(bookings_router)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to the Event Ticket Booking System API"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
