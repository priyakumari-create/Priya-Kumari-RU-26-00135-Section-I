# Courier Tracking System (PS No. 66)

Python 3 console app for booking parcels and tracking status history.

## How to run

```bash
py -3 courier_tracking.py
```

On some systems you can also use `python courier_tracking.py`.

## Menu

1. Book parcel
2. Update status
3. Track parcel
4. Search by receiver
5. Exit

## Status flow

Status only moves forward:

`Booked -> Picked Up -> In Transit -> Out for Delivery -> Delivered`

Each parcel is stored in a dictionary. Status history is kept in a list. Tracking IDs are generated automatically (`CT1001`, `CT1003`, ...). `CT1002` is preloaded as **Delivered** so Test Case 3(b) works from a fresh start.

## Test cases (run in this order)

| Case | Action | Expected output |
| --- | --- | --- |
| 1 | Book: Sender Neha, Receiver Karan, Destination Nagpur | `Parcel booked. Tracking ID: CT1001 \| Status: Booked` |
| 2 | Update status: CT1001 | `Status updated: Booked -> Picked Up` |
| 3a | Track parcel: CT9999 | `Tracking ID CT9999 not found.` |
| 3b | Update status: CT1002 | `Parcel CT1002 is already delivered. No further updates allowed.` |
| 4a | Update status: CT1001 | `Status updated: Picked Up -> In Transit` |
| 4b | Track parcel: CT1001 | Tracking details, history `Booked -> Picked Up -> In Transit`, current status `In Transit` |
