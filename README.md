# Event Ticket Booking System
A full-stack Event Ticket Booking System developed as part of the Incubyte Software Craftsperson Apprenticeship assessment.
The project focuses on backend API development, booking business rules, authentication, database persistence, frontend integration, and Test-Driven Development (TDD).
## Tech Stack
### Backend
- Python
- FastAPI
- SQLAlchemy
- SQLite
- JWT authentication
- Pytest
### Frontend
- React
- Vite
- JavaScript
- Tailwind CSS
## Features
### Implemented Backend Features
- User registration and login
- JWT-based authentication
- Role-based admin authorization
- Create, view, update, and delete events
- Add seats to existing events
- Book tickets for events
- View personal bookings
- Cancel bookings
- Restore available seats after cancellation
- Validate booking rules, including ticket availability and event dates
- Persistent storage using SQLite
### Implemented Frontend Features
- User registration and login
- Display available events
- Book event tickets
- View personal bookings
- Cancel bookings
- Update the event and booking information displayed after user actions
### Current Limitations
- The frontend admin event-management dashboard is not implemented yet. Admin event-management operations are available through the backend API.
- Frontend search and filtering are not yet fully implemented.
- The application is a development project and has not been deployed to production.
## Project Structure
```text
event-ticket-booking-system/
│
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── event_rules.py
│   │   ├── database.py
│   │   └── main.py
│   │
│   └── tests/
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── api.js
│   │   └── index.css
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```
## Prerequisites
Install the following before running the project:
- Python 3.12 or later
- Node.js and npm
- Git
## Installation and Setup
### 1. Clone the repository
```bash
git clone https://github.com/Kapilgaurang/event-ticket-booking-system.git
cd event-ticket-booking-system
```
### 2. Set up the backend
Create and activate a virtual environment:
```powershell
python -m venv backend/venv
.\backend\venv\Scripts\Activate.ps1
```
Install the backend dependencies:
```powershell
pip install -r backend/requirements.txt
```
### 3. Start the backend server
From the project root:
```powershell
python -m uvicorn backend.app.main:app --reload
```
Backend URL:
http://127.0.0.1:8000
Interactive API documentation:
http://127.0.0.1:8000/docs
Health check:
http://127.0.0.1:8000/health
### 4. Set up the frontend
Open a second terminal and navigate to the frontend folder:
```powershell
cd frontend
npm install
npm run dev
```
Frontend URL:
http://localhost:5173
## API Endpoints
### Authentication
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register` | Register a user |
| POST | `/api/auth/login` | Log in a user |
### Events
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/events/` | Get all events |
| GET | `/api/events/{event_id}` | Get an event |
| POST | `/api/events/` | Create an event (admin) |
| PUT | `/api/events/{event_id}` | Update an event (admin) |
| DELETE | `/api/events/{event_id}` | Delete an event (admin) |
| POST | `/api/events/{event_id}/add-seats` | Add seats (admin) |
### Bookings
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/events/{event_id}/book` | Book event tickets |
| GET | `/api/bookings/me` | Get the current user's bookings |
| POST | `/api/bookings/{booking_id}/cancel` | Cancel a booking |
## Running Tests
From the project root, with the backend virtual environment activated:
```powershell
python -m pytest backend/tests -v
```
Latest recorded test result:
**64 tests passed.**
The tests cover booking validation, authentication, event operations, and booking-related functionality.
## Test-Driven Development
The project follows the Red-Green-Refactor approach:
1. Red: Write tests that describe the expected behaviour.
2. Green: Implement the minimum code required to pass the tests.
3. Refactor: Improve code structure while keeping tests passing.
Tests are maintained separately under `backend/tests`.
## Database
The project uses SQLite with SQLAlchemy for database operations.
The database is configured locally and is created when the application initializes. The database file is excluded from Git.
## AI Usage
AI tools, including ChatGPT, were used during development for assistance with:
- Understanding requirements and breaking the project into tasks.
- Discussing application structure and implementation approaches.
- Debugging errors and understanding test failures.
- Reviewing API behaviour and validation logic.
- Improving documentation and explaining technical concepts.
AI-generated suggestions were reviewed, adapted, and tested during development. The developer ran the application, executed the test suite, and verified the main booking and cancellation flow.
AI assistance is also acknowledged through commit co-authorship where applicable.
The raw, unedited AI conversation history required by the assessment should be maintained separately in the `prompts/` directory.
## Security Notes
- Do not commit passwords, access tokens, or secret keys.
- Replace development JWT secrets with securely configured environment variables before deployment.
- Use separate credentials for local testing and production.
## Future Improvements
- Complete the frontend admin dashboard.
- Implement frontend event search and filtering.
- Improve automated test coverage and add frontend tests.
- Add stronger protection for concurrent ticket bookings.
- Configure production-ready secrets and deployment settings.
- Add screenshots and further documentation.
## Repository
GitHub: https://github.com/Kapilgaurang/event-ticket-booking-system
---
Developed as part of the Incubyte Software Craftsperson Apprenticeship assessment.
