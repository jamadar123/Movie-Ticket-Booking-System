"""
booking_system.py
------------------
Contains the BookingSystem class, which holds all the business logic
of the application:

    - Movie management (add / view / search / sort)
    - Show management (add / view)
    - Seat viewing
    - Ticket booking (with duplicate booking prevention)
    - Booking cancellation
    - Viewing and searching bookings

The class loads data from JSON files when it starts, and saves data
back to JSON files whenever something changes.
"""

import storage
from models import Movie, Show, Booking


class BookingSystem:
    def __init__(self):
        # Make sure data files exist before trying to read them
        storage.ensure_data_files()

        # Load existing data from JSON files into memory
        self.movies = [Movie.from_dict(m) for m in storage.load_movies()]
        self.shows = [Show.from_dict(s) for s in storage.load_shows()]
        self.bookings = [Booking.from_dict(b) for b in storage.load_bookings()]

        # Used to generate the next booking ID (B001, B002, ...)
        self.next_booking_number = self._calculate_next_booking_number()

    # ------------------------------------------------------------------
    # Internal helper methods
    # ------------------------------------------------------------------

    def _calculate_next_booking_number(self):
        """Look at existing bookings and work out the next booking number."""
        max_number = 0
        for booking in self.bookings:
            try:
                number = int(booking.booking_id.replace("B", ""))
                max_number = max(max_number, number)
            except ValueError:
                continue
        return max_number + 1

    def _generate_booking_id(self):
        """Generate the next booking ID, e.g. B001, B002, ..."""
        booking_id = f"B{self.next_booking_number:03d}"
        self.next_booking_number += 1
        return booking_id

    def find_movie(self, movie_id):
        """Return the Movie object with the given ID, or None."""
        for movie in self.movies:
            if movie.movie_id.upper() == movie_id.upper():
                return movie
        return None

    def find_show(self, movie_id, show_time):
        """Return the Show object matching movie_id and show_time, or None."""
        for show in self.shows:
            if (
                show.movie_id.upper() == movie_id.upper()
                and show.show_time.upper() == show_time.upper()
            ):
                return show
        return None

    def find_booking(self, booking_id):
        """Return the Booking object with the given ID, or None."""
        for booking in self.bookings:
            if booking.booking_id.upper() == booking_id.upper():
                return booking
        return None

    def _save_movies(self):
        storage.save_movies([m.to_dict() for m in self.movies])

    def _save_shows(self):
        storage.save_shows([s.to_dict() for s in self.shows])

    def _save_bookings(self):
        storage.save_bookings([b.to_dict() for b in self.bookings])

    # ------------------------------------------------------------------
    # 1. Movie Management
    # ------------------------------------------------------------------

    def add_movie(self, movie_id, name, genre, language):
        """Add a new movie. Returns (success, message)."""
        movie_id = movie_id.strip().upper()
        name = name.strip()
        genre = genre.strip()
        language = language.strip()

        if not movie_id:
            return False, "Movie ID cannot be empty."
        if not name:
            return False, "Movie name cannot be empty."
        if not genre:
            return False, "Genre cannot be empty."
        if not language:
            return False, "Language cannot be empty."

        if self.find_movie(movie_id):
            return False, f"Movie ID {movie_id} already exists."

        movie = Movie(movie_id, name, genre, language)
        self.movies.append(movie)
        self._save_movies()
        return True, f"Movie '{name}' added successfully with ID {movie_id}."

    def view_movies(self):
        """Return the list of all movies."""
        return self.movies

    def search_movie_by_name(self, keyword):
        """Search movies whose name contains the given keyword (case-insensitive)."""
        keyword = keyword.strip().lower()
        return [m for m in self.movies if keyword in m.name.lower()]

    def sort_movies_by_name(self):
        """Return movies sorted alphabetically by name."""
        return sorted(self.movies, key=lambda m: m.name.lower())

    # ------------------------------------------------------------------
    # 2. Show Management
    # ------------------------------------------------------------------

    def add_show(self, movie_id, show_time):
        """Add a new show for an existing movie. Returns (success, message)."""
        movie_id = movie_id.strip().upper()
        show_time = show_time.strip().upper()

        if not movie_id or not show_time:
            return False, "Movie ID and show time cannot be empty."

        if not self.find_movie(movie_id):
            return False, f"Movie ID {movie_id} not found. Add the movie first."

        if self.find_show(movie_id, show_time):
            return False, f"Show already exists for {movie_id} at {show_time}."

        show = Show(movie_id, show_time)
        self.shows.append(show)
        self._save_shows()
        return True, f"Show added: {movie_id} at {show_time}."

    def view_shows(self):
        """Return the list of all shows."""
        return self.shows

    # ------------------------------------------------------------------
    # 3. View Available Seats
    # ------------------------------------------------------------------

    def get_available_seats(self, movie_id, show_time):
        """Return (success, message_or_seats)."""
        show = self.find_show(movie_id, show_time)
        if not show:
            return False, "Show not found."
        return True, show.available_seats()

    # ------------------------------------------------------------------
    # 4 & 5. Book Ticket + Duplicate Booking Prevention
    # ------------------------------------------------------------------

    def book_ticket(self, movie_id, show_time, seat, customer_name):
        """
        Attempt to book a ticket.
        Returns (success, message, booking_object_or_None).
        """
        movie_id = movie_id.strip().upper()
        show_time = show_time.strip().upper()
        seat = seat.strip().upper()
        customer_name = customer_name.strip()

        if not customer_name:
            return False, "Customer name cannot be empty.", None

        movie = self.find_movie(movie_id)
        if not movie:
            return False, "Movie not found.", None

        show = self.find_show(movie_id, show_time)
        if not show:
            return False, "Show not found.", None

        if not show.is_seat_valid(seat):
            return False, "Invalid seat.", None

        if show.is_seat_booked(seat):
            return False, f"Seat {seat} is already booked.", None

        # All checks passed -> create the booking
        booking_id = self._generate_booking_id()
        booking = Booking(booking_id, movie_id, show_time, seat, customer_name)

        show.book_seat(seat)
        self.bookings.append(booking)

        # Persist changes to both shows.json (seat now booked)
        # and bookings.json (new booking record)
        self._save_shows()
        self._save_bookings()

        return True, "Booking Confirmed!", booking

    # ------------------------------------------------------------------
    # 6. View Bookings
    # ------------------------------------------------------------------

    def view_bookings(self):
        """Return the list of all bookings."""
        return self.bookings

    # ------------------------------------------------------------------
    # 7. Cancel Booking
    # ------------------------------------------------------------------

    def cancel_booking(self, booking_id):
        """Cancel a booking by its ID. Returns (success, message)."""
        booking_id = booking_id.strip().upper()

        if not booking_id:
            return False, "Booking ID cannot be empty."

        booking = self.find_booking(booking_id)
        if not booking:
            return False, "Booking ID not found."

        show = self.find_show(booking.movie_id, booking.show_time)
        if show:
            show.free_seat(booking.seat)
            self._save_shows()

        self.bookings.remove(booking)
        self._save_bookings()

        return True, f"Booking cancelled successfully. Seat {booking.seat} is now available."

    # ------------------------------------------------------------------
    # 8. Search and Sort (bookings)
    # ------------------------------------------------------------------

    def search_booking_by_customer(self, keyword):
        """Search bookings by customer name (case-insensitive, partial match)."""
        keyword = keyword.strip().lower()
        return [b for b in self.bookings if keyword in b.customer_name.lower()]
