from pytest_bdd import given, parsers, scenarios, then, when

scenarios("features/movie_booking.feature")


# ------------------------------------------------------------------- Given
@given(parsers.parse("a movie has {seats:d} available seats"))
def _(driver, seats):
    driver.given_movie_with_available_seats(seats)


@given("a movie is sold out")
def _(driver):
    driver.given_movie_is_sold_out()


@given(parsers.parse("a customer is {age:d} years old"))
def _(driver, age):
    driver.given_customer_aged(age)


# -------------------------------------------------------------------- When
@when(parsers.re(r"the customer books (?P<tickets>-?\d+) tickets?"), converters={"tickets": int})
def _(driver, tickets):
    driver.when_customer_books(tickets)


# -------------------------------------------------------------------- Then
@then("the booking is successful")
def _(driver):
    assert driver.booking_succeeded(), f"expected success, got: {driver.rejection_reason()}"


@then(parsers.parse("the booking is rejected because {reason}"))
def _(driver, reason):
    assert not driver.booking_succeeded(), "expected the booking to be rejected"
    assert driver.rejection_reason() == reason


@then(parsers.parse("{seats:d} seats remain available"))
def _(driver, seats):
    assert driver.available_seats() == seats