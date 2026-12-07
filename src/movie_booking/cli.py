from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


def main():
    movie = Movie("Shark", 20)
    customer = Customer("Jim", 25)
    result = BookingSystem().book_ticket(customer, movie, 2)
    print(f"result: {result['message']}")
    print(f"Seats remaining: {movie.available_seats}")


if __name__ == "__main__":
    main()