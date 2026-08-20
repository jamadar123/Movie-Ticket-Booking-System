"""
main.py
-------
Entry point of the Movie Ticket Booking System.

This file is responsible only for:
    - Showing the menu
    - Taking user input
    - Calling the correct BookingSystem method
    - Printing the result

All the real logic lives in booking_system.py, so this file stays
short and easy to follow.
"""

from booking_system import BookingSystem


def print_header():
    print("=" * 40)
    print("      MOVIE TICKET BOOKING SYSTEM")
    print("=" * 40)


def print_menu():
    print("\n1. Add Movie")
    print("2. View Movies")
    print("3. Search Movie")
    print("4. Add Show")
    print("5. View Shows")
    print("6. View Available Seats")
    print("7. Book Ticket")
    print("8. View Bookings")
    print("9. Search Booking")
    print("10. Cancel Booking")
    print("11. Exit")


def get_choice():
    """Safely read the user's menu choice as an integer."""
    try:
        return int(input("\nEnter your choice: "))
    except ValueError:
        print("Please enter a valid number.")
        return None


def handle_add_movie(system):
    print("\n--- Add Movie ---")
    movie_id = input("Movie ID: ")
    name = input("Movie Name: ")
    genre = input("Genre: ")
    language = input("Language: ")

    success, message = system.add_movie(movie_id, name, genre, language)
    print(message)


def handle_view_movies(system):
    print("\n--- All Movies ---")
    movies = system.view_movies()
    if not movies:
        print("No movies found.")
        return
    print(f"{'ID':<6}{'Name':<20}{'Genre':<12}{'Language':<10}")
    for movie in movies:
        print(f"{movie.movie_id:<6}{movie.name:<20}{movie.genre:<12}{movie.language:<10}")


def handle_search_movie(system):
    print("\n--- Search Movie ---")
    keyword = input("Enter movie name (or part of it): ")
    results = system.search_movie_by_name(keyword)
    if not results:
        print("No matching movies found.")
        return
    for movie in results:
        print(movie)


def handle_add_show(system):
    print("\n--- Add Show ---")
    movie_id = input("Movie ID: ")
    show_time = input("Show Time (e.g. 7PM): ")

    success, message = system.add_show(movie_id, show_time)
    print(message)


def handle_view_shows(system):
    print("\n--- All Shows ---")
    shows = system.view_shows()
    if not shows:
        print("No shows found.")
        return
    for show in shows:
        print(show)


def handle_view_seats(system):
    print("\n--- View Available Seats ---")
    movie_id = input("Movie ID: ")
    show_time = input("Show Time: ")

    success, result = system.get_available_seats(movie_id, show_time)
    if not success:
        print(result)
        return

    seats = result
    print(f"\nMovie: {movie_id.upper()}")
    print(f"Show: {show_time.upper()}")
    if seats:
        print("Available Seats:")
        print(" ".join(seats))
    else:
        print("No seats available. Show is fully booked.")


def handle_book_ticket(system):
    print("\n--- Book Ticket ---")
    movie_id = input("Movie ID: ")
    show_time = input("Show Time: ")
    seat = input("Seat: ")
    customer_name = input("Customer Name: ")

    success, message, booking = system.book_ticket(movie_id, show_time, seat, customer_name)

    if success:
        print("\n" + message)
        print(f"Booking ID: {booking.booking_id}")
        print(f"Movie: {booking.movie_id}")
        print(f"Show: {booking.show_time}")
        print(f"Seat: {booking.seat}")
        print(f"Customer: {booking.customer_name}")
    else:
        print("\nBooking Rejected")
        print(message)


def handle_view_bookings(system):
    print("\n--- All Bookings ---")
    bookings = system.view_bookings()
    if not bookings:
        print("No bookings found.")
        return
    print(f"{'Booking ID':<12}{'Movie':<8}{'Show':<8}{'Seat':<6}{'Customer'}")
    for booking in bookings:
        print(
            f"{booking.booking_id:<12}{booking.movie_id:<8}"
            f"{booking.show_time:<8}{booking.seat:<6}{booking.customer_name}"
        )


def handle_search_booking(system):
    print("\n--- Search Booking by Customer Name ---")
    keyword = input("Enter customer name (or part of it): ")
    results = system.search_booking_by_customer(keyword)
    if not results:
        print("No matching bookings found.")
        return
    for booking in results:
        print(booking)


def handle_cancel_booking(system):
    print("\n--- Cancel Booking ---")
    booking_id = input("Enter Booking ID: ")
    success, message = system.cancel_booking(booking_id)
    print(message)


def main():
    system = BookingSystem()
    print_header()

    # Menu options mapped to their handler functions
    actions = {
        1: handle_add_movie,
        2: handle_view_movies,
        3: handle_search_movie,
        4: handle_add_show,
        5: handle_view_shows,
        6: handle_view_seats,
        7: handle_book_ticket,
        8: handle_view_bookings,
        9: handle_search_booking,
        10: handle_cancel_booking,
    }

    while True:
        print_menu()
        choice = get_choice()

        if choice is None:
            continue

        if choice == 11:
            print("\nThank you for using the Movie Ticket Booking System. Goodbye!")
            break

        handler = actions.get(choice)
        if handler is None:
            print("Invalid choice. Please select a number between 1 and 11.")
            continue

        try:
            handler(system)
        except Exception as error:
            # Safety net so that no unexpected error can crash the program
            print(f"An unexpected error occurred: {error}")


if __name__ == "__main__":
    main()
