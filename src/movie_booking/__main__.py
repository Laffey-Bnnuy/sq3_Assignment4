"""Allows ``python -m movie_booking``."""
from movie_booking.cli import main

if __name__ == "__main__":
    raise SystemExit(main())