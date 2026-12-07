from drivers.booking_driver import BookingDriver

def test_successful_booking():
    #given
    d = BookingDriver()
    d.create_movie("shark",20)
    d.create_customer("jim",25)

    #when
    d.book_tickets(2)

    #then
    assert d.was_booking_successful()
    assert d.seats_remaining() == 18


def test_last_tickets_booked():
    #given
    d = BookingDriver()
    d.create_movie("shark",2)
    d.create_customer("jim",25)

    #when
    d.book_tickets(2)

    #then
    assert d.was_booking_successful()
    assert d.seats_remaining() == 0



def test_customer_thirteen_exactly():
    #given
    d = BookingDriver()
    d.create_movie("shark",20)
    d.create_customer("jim",13)

    #when
    d.book_tickets(2)

    #then
    assert d.was_booking_successful()
    assert d.seats_remaining() == 18

def test_underage_customer():
    #given
    d = BookingDriver()
    d.create_movie("shark",20)
    d.create_customer("jim",10)

    #when
    d.book_tickets(2)

    #then
    assert not d.was_booking_successful()
    assert d.seats_remaining() == 20


def test_invalid_ticket_quantity():
    #given
    d = BookingDriver()
    d.create_movie("shark",20)
    d.create_customer("jim",25)

    #when
    d.book_tickets(-2)

    #then
    assert not d.was_booking_successful()
    assert d.seats_remaining() == 20


def test_insufficient_seats():
    #given
    d = BookingDriver()
    d.create_movie("shark",20)
    d.create_customer("jim",25)

    #when
    d.book_tickets(30)

    #then
    assert not d.was_booking_successful()
    assert d.seats_remaining() == 20
    

def test_sold_out_movie():
    #given
    d = BookingDriver()
    d.create_movie("shark",0)
    d.create_customer("jim",25)

    #when
    d.book_tickets(2)

    #then
    assert not d.was_booking_successful()
    assert d.seats_remaining() == 0