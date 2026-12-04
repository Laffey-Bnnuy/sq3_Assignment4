from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


def test_successful_booking():
    res = BookingSystem().book_ticket(Customer('John', 25), Movie('The Batman', 20), 2)
    assert res['success']


def test_underage_customer():
    res = BookingSystem().book_ticket(Customer('Tim', 10), Movie('The Batman', 20), 1)
    assert not res['success']


def test_successful_booking_reduces_seats():
    movie = Movie('The Batman', 20)
    BookingSystem().book_ticket(Customer('John', 25), movie, 2)
    assert movie.available_seats == 18


def test_age_boundary_is_13():
    system = BookingSystem()
    assert not system.book_ticket(Customer('A', 12), Movie('M', 5), 1)['success']
    assert system.book_ticket(Customer('B', 13), Movie('M', 5), 1)['success']


def test_zero_and_negative_quantity_rejected():
    system, movie = BookingSystem(), Movie('M', 5)
    assert not system.book_ticket(Customer('A', 30), movie, 0)['success']
    assert not system.book_ticket(Customer('A', 30), movie, -1)['success']
    assert movie.available_seats == 5


def test_more_tickets_than_seats_rejected():
    movie = Movie('M', 3)
    res = BookingSystem().book_ticket(Customer('A', 30), movie, 4)
    assert not res['success'] and movie.available_seats == 3


def test_sold_out_movie_rejects_booking():
    res = BookingSystem().book_ticket(Customer('A', 30), Movie('M', 0), 1)
    assert not res['success'] and res['message'] == 'Movie sold out'