
from backend.app.database import Base, engine
from backend.app.models import User, Event, Booking


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()
