"""
Courier Tracking System
Rungta International Skills University
School of Computer Science and Engineering
PS No. 66 | B.Tech CSE
"""

STATUSES = [
    "Booked",
    "Picked Up",
    "In Transit",
    "Out for Delivery",
    "Delivered",
]

PARCELS = {}


def generate_tracking_id():
    """Generate the next unused tracking ID."""
    number = 1001

    while f"CT{number}" in PARCELS:
        number += 1

    return f"CT{number}"


def seed_delivered_parcel():
    """
    Add the delivered parcel required by test case 3(b).
    setdefault prevents overwriting an existing parcel.
    """
    PARCELS.setdefault(
        "CT1002",
        {
            "sender": "Office",
            "receiver": "Warehouse",
            "destination": "Raipur",
            "status": "Delivered",
            "history": STATUSES.copy(),
        },
    )


def book_parcel():
    """Book a parcel after validating its details."""
    sender = input("Sender: ").strip()
    receiver = input("Receiver: ").strip()
    destination = input("Destination: ").strip()

    if not sender or not receiver or not destination:
        print("Sender, receiver and destination cannot be empty.")
        return

    tracking_id = generate_tracking_id()

    PARCELS[tracking_id] = {
        "sender": sender,
        "receiver": receiver,
        "destination": destination,
        "status": "Booked",
        "history": ["Booked"],
    }

    print(
        f"Parcel booked. Tracking ID: {tracking_id} | "
        "Status: Booked"
    )


def update_status():
    """Move a parcel to its next delivery status."""
    tracking_id = input("Tracking ID: ").strip().upper()

    if not tracking_id:
        print("Tracking ID cannot be empty.")
        return

    parcel = PARCELS.get(tracking_id)

    if parcel is None:
        print(f"Tracking ID {tracking_id} not found.")
        return

    current = parcel.get("status")

    if current not in STATUSES:
        print("Error: Parcel has an invalid status.")
        return

    current_index = STATUSES.index(current)

    if current_index == len(STATUSES) - 1:
        print(
            f"Parcel {tracking_id} is already delivered. "
            "No further updates allowed."
        )
        return

    next_status = STATUSES[current_index + 1]
    parcel["status"] = next_status
    parcel.setdefault("history", []).append(next_status)

    print(f"Status updated: {current} -> {next_status}")


def track_parcel():
    """Display parcel details and delivery history."""
    tracking_id = input("Tracking ID: ").strip().upper()

    if not tracking_id:
        print("Tracking ID cannot be empty.")
        return

    parcel = PARCELS.get(tracking_id)

    if parcel is None:
        print(f"Tracking ID {tracking_id} not found.")
        return

    print(
        f"Tracking ID: {tracking_id} | "
        f"Receiver: {parcel['receiver']} | "
        f"Destination: {parcel['destination']}"
    )
    print(f"History: {' -> '.join(parcel['history'])}")
    print(f"Current status: {parcel['status']}")


def search_by_receiver():
    """Find parcels by receiver name, ignoring letter case."""
    name = input("Receiver: ").strip()

    if not name:
        print("Receiver name cannot be empty.")
        return

    matches = [
        (tracking_id, parcel)
        for tracking_id, parcel in PARCELS.items()
        if parcel["receiver"].strip().casefold() == name.casefold()
    ]

    if not matches:
        print("No parcels found for this receiver.")
        return

    for tracking_id, parcel in matches:
        print(
            f"Tracking ID: {tracking_id} | "
            f"Sender: {parcel['sender']} | "
            f"Destination: {parcel['destination']} | "
            f"Status: {parcel['status']}"
        )


def show_menu():
    """Display available menu options."""
    print("\n===== Courier Tracking System =====")
    print("1. Book parcel")
    print("2. Update status")
    print("3. Track parcel")
    print("4. Search by receiver")
    print("5. Exit")


def main():
    """Run the courier tracking system."""
    seed_delivered_parcel()

    while True:
        show_menu()
        choice = input("Enter choice: ").strip()

        if choice == "1":
            book_parcel()
        elif choice == "2":
            update_status()
        elif choice == "3":
            track_parcel()
        elif choice == "4":
            search_by_receiver()
        elif choice == "5":
            print("Thank you for using Courier Tracking System.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nThank you for using Courier Tracking System.")
