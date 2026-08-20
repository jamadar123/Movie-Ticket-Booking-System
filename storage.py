"""
storage.py
----------
Handles all reading from and writing to the JSON data files.

Responsibilities:
    - Create the data files automatically if they do not exist.
    - Load data from JSON into Python lists/dictionaries.
    - Save data back to JSON files.

Keeping all file-handling code in one place makes the rest of the
program (booking_system.py) simpler and easier to explain in a viva.
"""

import json
import os

DATA_DIR = "data"
MOVIES_FILE = os.path.join(DATA_DIR, "movies.json")
SHOWS_FILE = os.path.join(DATA_DIR, "shows.json")
BOOKINGS_FILE = os.path.join(DATA_DIR, "bookings.json")


def ensure_data_files():
    """Make sure the data folder and JSON files exist.

    If any file is missing, it is created with an empty list "[]"
    so the rest of the program never crashes while reading it.
    """
    os.makedirs(DATA_DIR, exist_ok=True)

    for file_path in (MOVIES_FILE, SHOWS_FILE, BOOKINGS_FILE):
        if not os.path.exists(file_path):
            with open(file_path, "w") as f:
                json.dump([], f)


def load_json(file_path):
    """Load a JSON file and return its contents as a Python list.

    If the file is missing or corrupted, an empty list is returned
    instead of crashing the program.
    """
    try:
        with open(file_path, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_json(file_path, data):
    """Save a Python list/dictionary to a JSON file."""
    try:
        with open(file_path, "w") as f:
            json.dump(data, f, indent=4)
    except OSError as error:
        print(f"Error saving data to {file_path}: {error}")


def load_movies():
    return load_json(MOVIES_FILE)


def save_movies(movies_data):
    save_json(MOVIES_FILE, movies_data)


def load_shows():
    return load_json(SHOWS_FILE)


def save_shows(shows_data):
    save_json(SHOWS_FILE, shows_data)


def load_bookings():
    return load_json(BOOKINGS_FILE)


def save_bookings(bookings_data):
    save_json(BOOKINGS_FILE, bookings_data)
