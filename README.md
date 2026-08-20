# Movie Ticket Booking System

## 1. Project Title
Movie Ticket Booking System (Python Console Application)

## 2. Problem Statement
Booking movie tickets manually or through unmanaged spreadsheets can lead to
double bookings, lost records, and confusion between shows. This project
solves that problem by providing a simple console application that manages
movies, shows, seats, and bookings, while specifically preventing the same
seat from being booked twice for the same show.

## 3. Objective
- To build a simple, functional, console-based ticket booking system.
- To demonstrate core Python concepts: OOP, file handling, data structures,
  exception handling, searching, and sorting.
- To provide seat-aware booking with duplicate booking prevention.
- To persist data using JSON files so information is not lost when the
  program is closed.

## 4. Features
- Add, view, and search movies.
- Add and view shows for a movie.
- View available seats for a specific show.
- Book a ticket with duplicate booking prevention.
- View all bookings.
- Search bookings by customer name.
- Cancel a booking using its Booking ID.
- Sort movies alphabetically by name.
- Automatic JSON data persistence (movies, shows, bookings).
- Input validation and exception handling throughout.

## 5. Technologies Used
- **Language:** Python 3
- **Standard Library Modules:** `json`, `os`
- **Storage:** JSON files (no database used)
- **Interface:** Command-line / console

## 6. Requirements
- Python 3.7 or higher installed on your system.
- No external/third-party packages are required (see `requirements.txt`).

## 7. Installation
1. Download or clone the project folder `Movie-Ticket-Booking-System`.
2. Make sure Python 3 is installed:
   ```
   python --version
   ```
3. (Optional) Create a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate      (Windows)
   source venv/bin/activate   (macOS/Linux)
   ```
4. No packages need to be installed, since only the standard library is used.

## 8. How to Run
From inside the `Movie-Ticket-Booking-System` folder, run:
```
python main.py
```
The main menu will appear. Enter the number corresponding to the action you
want to perform, and follow the on-screen prompts.

## 9. Project Structure
```
Movie-Ticket-Booking-System/
│
├── main.py                # Menu, user input, calls booking_system functions
├── booking_system.py      # Core business logic (BookingSystem class)
├── models.py               # Movie, Show, Booking classes
├── storage.py               # JSON load/save functions
│
├── data/
│   ├── movies.json         # Stored movie records
│   ├── shows.json          # Stored show records (with seat status)
│   └── bookings.json       # Stored booking records
│
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
└── TEST_CASES.md
```

## 10. How the System Works
1. When the program starts, `BookingSystem` loads existing movies, shows,
   and bookings from the JSON files in the `data/` folder (creating the
   files automatically if they don't exist yet).
2. The user interacts through a numbered menu in `main.py`.
3. Each menu option calls a corresponding method in `booking_system.py`,
   which contains all validation and business rules.
4. Whenever data changes (a movie is added, a seat is booked or a booking
   is cancelled), the updated data is immediately written back to the
   relevant JSON file through `storage.py`, so nothing is lost if the
   program is closed.
5. **Duplicate booking prevention:** Each `Show` object keeps a list of
   `booked_seats`. Before confirming a booking, the system checks whether
   the requested seat is already in that list. If it is, the booking is
   rejected. The same seat can still be booked for a *different* show,
   since each show tracks its own seats independently.

## 11. Testing
See `TEST_CASES.md` for the full list of test cases and their expected and
actual results, including successful booking, duplicate seat booking,
invalid movie/seat handling, cancellation, and data persistence after
restarting the application.

## 12. Limitations
- Seat layout is fixed at 10 seats (A1–A10) per show.
- No login, authentication, or payment system (by design, as per project
  scope).
- Single-user, single-machine console application (no networking).
- No GUI; interaction is entirely through the terminal.

## 13. Future Improvements
- Add support for configurable seat layouts (rows and columns).
- Add a simple GUI (e.g. using Tkinter) or a web interface.
- Add ticket pricing and payment simulation.
- Add user accounts and booking history per user.
- Migrate storage from JSON files to a proper database (e.g. SQLite) for
  larger datasets.
