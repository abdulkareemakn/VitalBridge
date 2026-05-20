# Blood Bank Foundation System

This is a FastAPI-based backend application for managing the HF Blood Donation Foundation operations in Lahore, Pakistan. The foundation aims to bridge the gap between blood donors and recipients by maintaining a structured and efficient system for managing blood donation activities, including donor registration, recipient management, blood requests, donation records, and blood donation camps.

## Project Description

The VitalBridge blood bank system is designed to improve the operational performance of the foundation by enabling staff to quickly find eligible donors for urgent blood requests based on blood type, location, and donation history. 

The foundation organizes blood donation camps across Lahore where eligible donors are screened and successful donations are recorded. These camps serve as a key source of donor engagement and help strengthen the foundation's donor network over time. Blood collected through camps is used by the foundation to support blood needs and partner institutions.

## Business Rules

The database follows these core business rules:

**Area**
- An area can have many donors, many recipients, and many blood camps or none.

**Donor**
- A donor must belong to one and only one area of Lahore.
- A donor can make many donations or none, but each donation belongs to one and only one donor.
- A donor is considered eligible to donate only if at least 56 days have passed since their last donation.

**Recipient & Blood Request**
- A recipient must belong to one and only one area of Lahore.
- A recipient must be registered in the system before a blood request can be created for them.
- A blood request must be linked to one and only one recipient.
- A blood request can be fulfilled by many donations or none until the required units are met.
- A blood request has a status of Pending, Fulfilled, or Cancelled.

**Donation**
- A donation must be linked to one and only one donor.
- A donation is either request-based or camp-based, distinguished by the `donation_source` attribute.
- A request-based donation must be linked to one and only one blood request.
- A camp-based donation must be linked to one and only one blood camp.
- A donation cannot be linked to both a blood request and a blood camp at the same time.

**Blood Camp & Staff/Volunteer**
- A blood camp must belong to one and only one area of Lahore.
- A blood camp record is only created after the camp has been completed.
- A blood camp can have many donations or none.

## Tech Stack & Architecture

- **Framework:** FastAPI
- **Language:** Python >= 3.14
- **Package Manager:** `uv`
- **Database:** PostgreSQL (accessed via `psycopg2`)
- **API Documentation:** Scalar UI & Swagger UI
- **Architecture:** The project uses a simple layer approach with raw SQL queries. **No ORM** (like SQLAlchemy) is used. It relies heavily on `psycopg2` `as_dict=True` cursors to seamlessly map SQL results to Pydantic schemas.

## Project Structure

```
app/
├── db/             # Database connection setup
├── routes/         # API endpoints (areas, donors, recipients, requests, donations)
├── schemas/        # Pydantic models for validation and serialization
└── main.py         # FastAPI application entry point
schema.sql          # Full database schema and creation script
DATABASE_FINAL_PROJECT.txt # Detailed project spec
```

## Setup & Running

1. **Install dependencies:**
   The project uses `uv` for dependency management. Ensure you have `uv` installed, then the dependencies will be automatically resolved when running the app.

2. **Database Setup:**
   Ensure you have a PostgreSQL instance running and configured. You may need to set environment variables or update the connection string in `app/db/database.py` depending on your environment. 
   
   *Note: The FastAPI `lifespan` automatically executes `schema.sql` on startup. Ensure your SQL commands in `schema.sql` use `IF OBJECT_ID (...) IS NULL` to remain idempotent.*

3. **Start the server:**
   Use the `uv` tool to run the development server:
   ```bash
   uv run fastapi dev app/main.py
   ```

4. **API Documentation:**
   Once the server is running, the interactive API documentation is available at:
   - **Scalar UI:** [http://127.0.0.1:8000/scalar](http://127.0.0.1:8000/scalar)
   - **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Core Entities & Workflows

1. **Areas:** The system tracks areas within Lahore.
2. **Registration:** Users can be registered as either Donors or Recipients. Both entities require a linked Area.
3. **Requests:** Recipients can open Blood Requests for specific blood types with Urgency levels (`Normal`, `Urgent`, `Critical`).
4. **Donations:** Donations can either be linked to a specific `Blood Request` or general collection from a `Blood Camp`.
5. **Cooldown Check:** The system inherently verifies that a Donor has not donated within the past 56 days before accepting a new donation.

## Development Guidelines

- All database queries must be written in raw SQL using `psycopg2`.
- When adding new tables or columns, update `schema.sql` directly. Do not use external migration tools.
- Validation is handled strictly via Pydantic models in `app/schemas/`.
- Maintain RESTful URL structure and standard HTTP methods in API endpoints.
