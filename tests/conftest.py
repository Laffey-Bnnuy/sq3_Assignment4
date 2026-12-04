import pytest

from drivers.booking_driver import BookingDriver


@pytest.fixture
def driver():
    """A fresh Application Driver (and therefore a fresh system) per scenario."""
    return BookingDriver()