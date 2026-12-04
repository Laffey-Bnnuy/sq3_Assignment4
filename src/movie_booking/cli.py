import argparse

from movie_booking import __version__
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def _report(label, customer, movie, tickets, result):
    status = "OK  " if result["success"] else "FAIL"
    print(
        f"[{status}] {label}: {customer.name} (age {customer.age}) "
        f"-> {tickets} ticket(s) for '{movie.title}': {result['message']} "
        f"| seats left: {movie.available_seats}"
    )


def run_demo():
    """Walk through every business rule once."""
    system = BookingSystem()
    print(f"Movie Ticket Booking System v{__version__} - demo\n")

    movie = Movie("The Batman", 5)
    steps = [
        ("Successful booking", Customer("Alice", 25), 2),
        ("Underage customer", Customer("Tim", 10), 1),
        ("Invalid quantity", Customer("Bob", 30), 0),
        ("Too many tickets", Customer("Carol", 40), 4),
        ("Last seats", Customer("Dave", 13), 3),
        ("Sold out", Customer("Erin", 22), 1),
    ]
    for label, customer, tickets in steps:
        _report(label, customer, movie, tickets, system.book_ticket(customer, movie, tickets))
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog="movie-booking",
        description="Book movie tickets. Run with no arguments for a demo.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--title", default="The Batman", help="movie title")
    parser.add_argument("--seats", type=int, help="seats available for the movie")
    parser.add_argument("--name", default="Guest", help="customer name")
    parser.add_argument("--age", type=int, help="customer age")
    parser.add_argument("--tickets", type=int, help="number of tickets to book")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    single = (args.seats, args.age, args.tickets)
    if all(v is None for v in single):
        return run_demo()
    if any(v is None for v in single):
        build_parser().error("--seats, --age and --tickets must be given together")

    movie = Movie(args.title, args.seats)
    customer = Customer(args.name, args.age)
    result = BookingSystem().book_ticket(customer, movie, args.tickets)
    _report("Booking", customer, movie, args.tickets, result)
    return 0 if result["success"] else 1


if __name__ == "__main__":
    raise SystemExit(main())