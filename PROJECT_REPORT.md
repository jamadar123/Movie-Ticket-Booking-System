# Project Report: Movie Ticket Booking System

## 1. Introduction
The Movie Ticket Booking System is a console-based application developed in
Python for academic purposes. It simulates a simplified
version of a real-world movie booking platform, allowing an operator to
manage movies, shows, and ticket bookings, while ensuring that no two
customers can book the same seat for the same show.

## 2. Problem Understanding
Manual ticket booking processes are prone to human error, such as allotting
the same seat to two different customers. A software-based system is
required to automatically track seat availability and prevent such
conflicts, while keeping the overall solution simple enough to be built and
explained by a student without needing a database or GUI framework.

## 3. Objectives
- Build a functional console application using core Python concepts.
- Implement seat-aware ticket booking with duplicate booking prevention.
- Persist all data using JSON files so it survives program restarts.
- Apply Object-Oriented Programming principles for clean code organization.
- Handle invalid user input gracefully without crashing the program.

## 4. Requirement Analysis
**Functional Requirements:**
- Add, view, and search movies.
- Add and view shows linked to a movie.
- View available seats for a show.
- Book a ticket, rejecting the booking if the seat is already taken.
- View, search, and cancel bookings.

**Non-Functional Requirements:**
- Simple, beginner-friendly code.
- No external libraries, GUI, or database.
- Data must persist between program runs using JSON files.
- The program must not crash on invalid input.

## 5. Proposed Approach
The system is divided into four modules, each with a single responsibility:
- `models.py` defines the data structures (Movie, Show, Booking) as classes.
- `storage.py` handles reading and writing JSON files.
- `booking_system.py` implements all business logic and validation rules.
- `main.py` provides the console menu and user interaction layer.

This separation follows the principle of separation of concerns, making the
code easier to test, debug, and explain.

## 6. Implementation
The application loads all existing data into memory when it starts, using
the `BookingSystem` class. Every user action from the menu calls a method on
this class, which validates the input, performs the requested operation, and
immediately saves any changed data back to the appropriate JSON file. This
ensures the JSON files always reflect the current state of the system.

## 7. Data Structures Used
- **Lists:** used to store collections of movies, shows, and bookings in
  memory, and to store the seat layout and booked seats for each show.
- **Dictionaries:** used when reading from and writing to JSON files, since
  JSON objects map naturally to Python dictionaries.
- **Objects (custom classes):** `Movie`, `Show`, and `Booking` group related
  data together and provide `to_dict()` / `from_dict()` methods for
  converting to and from JSON-friendly dictionaries.

## 8. OOP Concepts Used
- **Encapsulation:** Each class (`Movie`, `Show`, `Booking`, `BookingSystem`)
  bundles related data and behavior together. For example, `Show` manages
  its own seat list and booked-seat list internally.
- **Abstraction:** The `BookingSystem` class exposes simple methods like
  `book_ticket()` and `cancel_booking()`, hiding the internal validation and
  file-saving details from `main.py`.
- **Static/Class-level methods:** `from_dict()` is implemented as a static
  method on each model class to reconstruct objects from JSON data.

## 9. File Handling
The `storage.py` module manages all JSON file operations:
- It automatically creates the `data/` folder and empty JSON files
  (`movies.json`, `shows.json`, `bookings.json`) if they do not already
  exist, so the program never fails on first run.
- `load_json()` reads a JSON file and safely returns an empty list if the
  file is missing or contains invalid JSON.
- `save_json()` writes the current in-memory data back to disk in a
  human-readable, indented format.

## 10. Input Validation
The system validates, among other things:
- Empty movie names, genres, languages, or customer names.
- Duplicate movie IDs when adding a new movie.
- Non-existent movie IDs or show times when adding a show or booking a
  ticket.
- Invalid seat numbers that don't belong to a show's seat layout.
- Already-booked seats (duplicate booking prevention).
- Invalid or non-existent Booking IDs during cancellation.
- Non-numeric menu choices.

## 11. Exception Handling
`try-except` blocks are used in two key places:
- In `main.py`, when reading the user's menu choice, to catch `ValueError`
  if the user types something that is not a number.
- In `main.py`'s main loop, a broad `try-except` wraps each menu action so
  that any unexpected error is caught and displayed, instead of crashing the
  entire application.
- In `storage.py`, JSON reading and writing are wrapped in `try-except` to
  handle missing or corrupted files without stopping the program.

## 12. Testing
The system was tested using a documented set of test cases (see
`TEST_CASES.md`), covering successful bookings, duplicate seat bookings,
invalid movie IDs, invalid seats, booking cancellation, duplicate movie IDs,
invalid shows, empty customer names, invalid booking IDs, and data
persistence after restarting the application. All test cases produced the
expected results.

## 13. Challenges and Solutions
- **Challenge:** Preventing duplicate seat bookings while still allowing the
  same seat to be booked for a different show time.
  **Solution:** Each `Show` object tracks its own independent list of
  booked seats, so seat availability is checked per show, not globally.
- **Challenge:** Ensuring the program never crashes on bad input (e.g.
  entering text where a number is expected).
  **Solution:** Added targeted `try-except` blocks around input parsing and
  a general safety-net `try-except` around each menu action.
- **Challenge:** Keeping JSON data in sync with in-memory data at all times.
  **Solution:** Every operation that changes data (add movie, add show, book
  ticket, cancel booking) immediately triggers a save to the corresponding
  JSON file.

## 14. Limitations
- Seat layout is fixed to 10 seats per show (A1 to A10).
- No authentication, user accounts, or payment processing.
- Designed for a single user operating the console at a time; it is not a
  multi-user or networked system.

## 15. Future Scope
- Configurable seat layouts and multiple screens/halls.
- A graphical or web-based interface.
- Ticket pricing, discounts, and payment simulation.
- Migration to a relational database for larger-scale data.
- Email/SMS booking confirmations.

## 16. Conclusion
The Movie Ticket Booking System successfully demonstrates the use of core
Python programming concepts — functions, classes, lists, dictionaries,
loops, conditionals, exception handling, and JSON-based file persistence —
to build a small but complete, real-world-inspired application. The system
meets all specified requirements, most importantly reliable seat-aware
booking with duplicate booking prevention, and is simple enough to explain
confidently during a project evaluation or viva.
