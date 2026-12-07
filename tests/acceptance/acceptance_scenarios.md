Feature: Movie Ticket Booking
    Scenario: Successful booking
    Given a movie has 20 seats
    And a customer is 25 years old
    When 2 tickets are booked
    Then booking succeeds
    And remaining seats are 18

    Scenario: last tickets booked
    Given a movie has 2 seats
    And a customer is 25 years old
    When 2 tickets are booked
    Then booking succeeds
    And remaining seats are 0
    
    Scenario: customer is exactly 13
    Given a movie has 20 seats
    And a customer is 13 years old
    When 2 tickets are booked
    Then booking succeeds
    And remaining seats are 18


    Scenario: Underage customer
    Given a movie has 20 seats
    And a customer is 10 years old
    When 2 tickets are booked
    Then booking fails
    And remaining seats are 20

    Scenario: Invalid ticket quantity
    Given a movie has 20 seats
    And a customer is 25 years old
    When -2 tickets are booked
    Then booking fails
    And remaining seats are 20

    Scenario: Insufficient seats
    Given a movie has 20 seats
    And a customer is 25 years old
    When 30 tickets are booked
    Then booking fails
    And remaining seats are 20

    Scenario: Sold out movie
    Given a movie has 0 seats
    And a customer is 25 years old
    When 2 tickets are booked
    Then booking fails
    And remaining seats are 0
