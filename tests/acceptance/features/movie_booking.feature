Feature: Movie ticket booking
  As a customer
  I want to book tickets for a movie
  So that I can attend the screening, provided the business rules are respected

  # Business rules
  #   R1  Customers must be at least 13 years old to book tickets
  #   R2  Ticket quantity must be greater than zero
  #   R3  Customers cannot book more tickets than available seats
  #   R4  Successful bookings reduce the available seat count
  #   R5  Sold-out movies cannot accept additional bookings

  # ---------------------------------------------------------------- Successes

  # Covers: R4
  Scenario: Successful booking reduces the available seats
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats remain available

  # Covers: R1 boundary
  Scenario: Customer who is exactly 13 years old can book
    Given a movie has 10 available seats
    And a customer is 13 years old
    When the customer books 1 ticket
    Then the booking is successful
    And 9 seats remain available

  # Covers: R3 boundary, R4
  Scenario: Customer can book every remaining seat
    Given a movie has 4 available seats
    And a customer is 30 years old
    When the customer books 4 tickets
    Then the booking is successful
    And 0 seats remain available

  # Covers: R4
  Scenario: Consecutive bookings keep reducing the available seats
    Given a movie has 10 available seats
    And a customer is 40 years old
    When the customer books 3 tickets
    And the customer books 2 tickets
    Then the booking is successful
    And 5 seats remain available

  # ----------------------------------------------------------------- Failures

  # Covers: R1
  Scenario: Underage customer cannot book
    Given a movie has 20 available seats
    And a customer is 12 years old
    When the customer books 1 ticket
    Then the booking is rejected because the customer is too young
    And 20 seats remain available

  # Covers: R2
  Scenario: Booking zero tickets is rejected
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 0 tickets
    Then the booking is rejected because the ticket quantity is invalid
    And 20 seats remain available

  # Covers: R2
  Scenario: Booking a negative number of tickets is rejected
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books -3 tickets
    Then the booking is rejected because the ticket quantity is invalid
    And 20 seats remain available

  # Covers: R3
  Scenario: Booking more tickets than available seats is rejected
    Given a movie has 5 available seats
    And a customer is 25 years old
    When the customer books 6 tickets
    Then the booking is rejected because there are not enough seats
    And 5 seats remain available

  # Covers: R5
  Scenario: Sold-out movie cannot accept additional bookings
    Given a movie is sold out
    And a customer is 25 years old
    When the customer books 1 ticket
    Then the booking is rejected because the movie is sold out
    And 0 seats remain available