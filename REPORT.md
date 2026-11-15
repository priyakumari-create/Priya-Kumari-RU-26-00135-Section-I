# Project Report — Courier Tracking System

**University:** Rungta International Skills University  
**School:** School of Computer Science and Engineering  
**Programme:** Bachelor of Technology — Computer Science and Engineering  
**PS No.:** 66  
**Project Title:** Courier Tracking System  
**Language:** Python 3  
**Concepts:** Dictionaries, Lists, Functions, Search  

## 1. Problem statement

Build a program for a courier office to book parcels and track them. Each parcel gets an ID (`CT1001`, ...) and its status moves only forward: Booked, Picked Up, In Transit, Out for Delivery, Delivered. Keep the history of each parcel in a list.

## 2. Approach

- Store all parcels in one dictionary keyed by tracking ID.
- Each parcel value is another dictionary: sender, receiver, destination, current status, and a history list.
- Generate tracking IDs with a counter so IDs stay unique.
- Move status using a fixed ordered list of statuses. Never skip or go backwards.
- Reject updates when the parcel is already Delivered.
- Search parcels by matching the receiver name.

`CT1002` is seeded as Delivered so Test Case 3(b) can run from a fresh program start, as specified in the assignment note.

## 3. Features implemented

1. Console menu: Book, Update status, Track, Search by receiver, Exit
2. Automatic unique tracking IDs
3. Forward-only status updates
4. Status history as a list
5. Track by ID (including not-found message)
6. Search by receiver name

## 4. Testing

The program was checked against all four given test cases in order. Output strings match the expected wording in the assignment sheet.

## 5. Files

- `courier_tracking.py` — complete solution (single file)
- `README.md` — how to run the program
- `REPORT.md` — this documentation
