from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


TOO_YOUNG = "the customer is too young"
INVALID_QUANTITY = "the ticket quantity is invalid"
NOT_ENOUGH_SEATS = "there are not enough seats"
SOLD_OUT = "the movie is sold out"

_MESSAGE_TO_REASON = {
    "Customer does not meet age requirement": TOO_YOUNG,
    "Invalid ticket quantity": INVALID_QUANTITY,
    "Not enough seats available": NOT_ENOUGH_SEATS,
    "Movie sold out": SOLD_OUT,
}


class BookingDriver:
    DEFAULT_TITLE = "The Batman"

    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    # ------------------------------------------------------------------ Given
    def given_movie_with_available_seats(self, seats, title=DEFAULT_TITLE):
        self.movie = Movie(title, seats)

    def given_customer_aged(self, age, name="Customer"):
        self.customer = Customer(name, age)

    def given_movie_is_sold_out(self, capacity=5, title=DEFAULT_TITLE):
        """Sell out a movie the way it happens in real life: other people buy
        every seat, rather than poking the seat counter directly."""
        self.given_movie_with_available_seats(capacity, title)
        earlier_buyer = Customer("Earlier buyer", 30)
        outcome = self.system.book_ticket(earlier_buyer, self.movie, capacity)
        if not outcome["success"]:  # pragma: no cover - guards the test setup itself
            raise RuntimeError(f"Could not sell out the movie: {outcome}")

    # ------------------------------------------------------------------- When
    def when_customer_books(self, tickets):
        self.result = self.system.book_ticket(self.customer, self.movie, tickets)
        return self.result

    # ------------------------------------------------------------ Observations
    def booking_succeeded(self):
        return bool(self.result["success"])

    def rejection_reason(self):
        """Business reason for the last rejection, or None if it succeeded."""
        if self.booking_succeeded():
            return None
        return _MESSAGE_TO_REASON.get(self.result["message"], self.result["message"])

    def available_seats(self):
        return self.movie.available_seats

    def tickets_booked(self):
        return self.result.get("tickets", 0) if self.booking_succeeded() else 0

    # ------------------------------------------- Backwards-compatible starter API
    def create_movie(self, title, seats):
        self.given_movie_with_available_seats(seats, title)

    def create_customer(self, name, age):
        self.given_customer_aged(age, name)

    def book_tickets(self, count):
        return self.when_customer_books(count)