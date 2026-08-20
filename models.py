"""
models.py
----------
This file defines the core data models (classes) used in the
Movie Ticket Booking System:

    - Movie
    - Show
    - Booking

Each class knows how to convert itself to a dictionary (to_dict)
and how to build itself back from a dictionary (from_dict).
This makes it very easy to save/load data using JSON files.
"""


class Movie:
    """Represents a single movie."""

    def __init__(self, movie_id, name, genre, language):
        self.movie_id = movie_id
        self.name = name
        self.genre = genre
        self.language = language

    def to_dict(self):
        """Convert the Movie object into a dictionary (for JSON storage)."""
        return {
            "movie_id": self.movie_id,
            "name": self.name,
            "genre": self.genre,
            "language": self.language,
        }

    @staticmethod
    def from_dict(data):
        """Create a Movie object from a dictionary (loaded from JSON)."""
        return Movie(
            data["movie_id"],
            data["name"],
            data["genre"],
            data["language"],
        )

    def __str__(self):
        return f"{self.movie_id} | {self.name} | {self.genre} | {self.language}"


class Show:
    """Represents a show (a movie playing at a specific time)."""

    # Default seat layout used for every new show: A1 to A10
    DEFAULT_SEATS = [f"A{i}" for i in range(1, 11)]

    def __init__(self, movie_id, show_time, seats=None, booked_seats=None):
        self.movie_id = movie_id
        self.show_time = show_time
        # All seats that exist for this show
        self.seats = seats if seats is not None else list(Show.DEFAULT_SEATS)
        # Seats that are currently booked
        self.booked_seats = booked_seats if booked_seats is not None else []

    def available_seats(self):
        """Return a list of seats that are not yet booked."""
        return [seat for seat in self.seats if seat not in self.booked_seats]

    def is_seat_valid(self, seat):
        """Check if a seat number exists for this show."""
        return seat in self.seats

    def is_seat_booked(self, seat):
        """Check if a seat is already booked."""
        return seat in self.booked_seats

    def book_seat(self, seat):
        """Mark a seat as booked."""
        self.booked_seats.append(seat)

    def free_seat(self, seat):
        """Mark a seat as available again (used during cancellation)."""
        if seat in self.booked_seats:
            self.booked_seats.remove(seat)

    def to_dict(self):
        return {
            "movie_id": self.movie_id,
            "show_time": self.show_time,
            "seats": self.seats,
            "booked_seats": self.booked_seats,
        }

    @staticmethod
    def from_dict(data):
        return Show(
            data["movie_id"],
            data["show_time"],
            data.get("seats", list(Show.DEFAULT_SEATS)),
            data.get("booked_seats", []),
        )

    def __str__(self):
        return f"{self.movie_id} | {self.show_time}"


class Booking:
    """Represents a single ticket booking."""

    def __init__(self, booking_id, movie_id, show_time, seat, customer_name):
        self.booking_id = booking_id
        self.movie_id = movie_id
        self.show_time = show_time
        self.seat = seat
        self.customer_name = customer_name

    def to_dict(self):
        return {
            "booking_id": self.booking_id,
            "movie_id": self.movie_id,
            "show_time": self.show_time,
            "seat": self.seat,
            "customer_name": self.customer_name,
        }

    @staticmethod
    def from_dict(data):
        return Booking(
            data["booking_id"],
            data["movie_id"],
            data["show_time"],
            data["seat"],
            data["customer_name"],
        )

    def __str__(self):
        return (
            f"{self.booking_id:<10} | {self.movie_id:<5} | "
            f"{self.show_time:<5} | {self.seat:<4} | {self.customer_name}"
        )
