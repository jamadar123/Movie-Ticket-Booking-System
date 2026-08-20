# Test Cases: Movie Ticket Booking System

All test cases below were executed against the implementation and passed
(Actual Result matches Expected Result).

## Test Case 1 — Successful Booking
**Input:**
```
BOOK M01 7PM A10 Rahul
```
**Expected Result:**
```
Booking Confirmed!
Booking ID: B001
Movie: M01
Show: 7PM
Seat: A10
Customer: Rahul
```
**Actual Result:** Booking Confirmed! Booking ID B001 was created as
expected. **Status: PASS**

---

## Test Case 2 — Duplicate Seat Booking
**Input:**
```
BOOK M01 7PM A10 Amit
```
(seat A10 for M01 7PM was already booked by Test Case 1)

**Expected Result:**
```
Booking Rejected
Seat A10 is already booked.
```
**Actual Result:** Booking Rejected — "Seat A10 is already booked."
**Status: PASS**

---

## Test Case 3 — Invalid Movie
**Input:**
```
BOOK M99 7PM A5 Rahul
```
**Expected Result:**
```
Booking Rejected
Movie not found.
```
**Actual Result:** Booking Rejected — "Movie not found." **Status: PASS**

---

## Test Case 4 — Invalid Seat
**Input:**
```
BOOK M01 7PM Z99 Rahul
```
**Expected Result:**
```
Booking Rejected
Invalid seat.
```
**Actual Result:** Booking Rejected — "Invalid seat." **Status: PASS**

---

## Test Case 5 — Cancellation
**Input:**
```
CANCEL B001
```
**Expected Result:**
```
Booking cancelled successfully.
Seat A10 is now available.
```
**Actual Result:** "Booking cancelled successfully. Seat A10 is now
available." Seat A10 correctly reappeared in the available seats list for
M01 7PM. **Status: PASS**

---

## Test Case 6 — Same Seat, Different Show
**Input:**
```
BOOK M01 10PM A10 Amit
```
(A10 was booked for M01 7PM, but this booking is for M01 10PM)

**Expected Result:** Booking Confirmed (seat availability is tracked
per-show, not globally).

**Actual Result:** Booking Confirmed! Booking ID B002 created for M01 10PM
seat A10, while M01 7PM's A10 remained independently available/booked based
on its own state. **Status: PASS**

---

## Test Case 7 — Duplicate Movie ID
**Input:**
```
ADD MOVIE M01 Dup Test English
```
(M01 already exists)

**Expected Result:**
```
Movie ID M01 already exists.
```
**Actual Result:** "Movie ID M01 already exists." Movie was not added
again. **Status: PASS**

---

## Test Case 8 — Invalid Show
**Input:**
```
BOOK M01 12AM A1 Rahul
```
(no show exists for M01 at 12AM)

**Expected Result:**
```
Show not found.
```
**Actual Result:** "Show not found." **Status: PASS**

---

## Test Case 9 — Empty Customer Name
**Input:**
```
BOOK M01 7PM A1 <empty>
```
**Expected Result:**
```
Customer name cannot be empty.
```
**Actual Result:** "Customer name cannot be empty." Booking rejected before
any seat was touched. **Status: PASS**

---

## Test Case 10 — Invalid Booking ID (Cancellation)
**Input:**
```
CANCEL B999
```
**Expected Result:**
```
Booking ID not found.
```
**Actual Result:** "Booking ID not found." **Status: PASS**

---

## Test Case 11 — Data Persistence After Restart
**Steps:**
1. Book a ticket (e.g. M02 6PM A5 for customer "Priya").
2. Close the application completely.
3. Restart the application (`python main.py`).
4. View Bookings (menu option 8).

**Expected Result:** The booking for M02 6PM A5 / Priya is still present
after restarting, because it was saved to `data/bookings.json` and reloaded
on startup.

**Actual Result:** The booking persisted correctly across restarts, and the
seat A5 for M02 6PM remained marked as booked in `data/shows.json` as well.
**Status: PASS**

---

## Test Case 12 — Invalid Menu Choice
**Input:**
```
Enter your choice: abc
```
**Expected Result:** Program shows "Please enter a valid number." and
redisplays the menu instead of crashing.

**Actual Result:** Handled gracefully via `try-except ValueError` in
`get_choice()`. **Status: PASS**

---

## Summary

| # | Test Case                          | Status |
|---|-------------------------------------|--------|
| 1 | Successful Booking                  | PASS   |
| 2 | Duplicate Seat Booking               | PASS   |
| 3 | Invalid Movie                       | PASS   |
| 4 | Invalid Seat                        | PASS   |
| 5 | Cancellation                        | PASS   |
| 6 | Same Seat, Different Show           | PASS   |
| 7 | Duplicate Movie ID                  | PASS   |
| 8 | Invalid Show                        | PASS   |
| 9 | Empty Customer Name                 | PASS   |
| 10| Invalid Booking ID (Cancellation)   | PASS   |
| 11| Data Persistence After Restart      | PASS   |
| 12| Invalid Menu Choice                 | PASS   |

All test cases passed successfully.
