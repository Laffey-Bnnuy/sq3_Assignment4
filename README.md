# Movie Ticket Booking System

CSCN73010 - Assignment 4: software packaging and automated acceptance testing.

A small booking library (`Movie`, `Customer`, `BookingSystem`) that is packaged as a
distributable Python package and verified with automated Given/When/Then acceptance tests.

## Business rules

| #  | Rule |
|----|------|
| R1 | Customers must be at least 13 years old to book tickets |
| R2 | Ticket quantity must be greater than zero |
| R3 | Customers cannot book more tickets than available seats |
| R4 | Successful bookings reduce the available seat count |
| R5 | Sold-out movies cannot accept additional bookings |

## Quick start

    python -m venv .venv
    .venv\Scripts\activate
    pip install -e ".[test]"
    pytest -v