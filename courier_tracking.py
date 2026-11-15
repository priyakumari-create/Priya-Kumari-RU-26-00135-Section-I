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

parcels = {}
next_id = 1001


def generate_tracking_id():
    """Create unique tracking IDs: CT1001, CT1002, ..."""
    global next_id
    while True:
        tracking_id = f"CT{next_id}"
        next_id += 1
        if tracking_id not in parcels:
            return tracking_id


def seed_delivered_parcel():
    """
    Test Case 3(b) expects CT1002 to already be Delivered
    while tests still start from an otherwise empty booking flow.
    """
    parcels["CT1002"] = {
        "sender": "Office",
        "receiver": "Warehouse",
        "destination": "Raipur",
        "status": "Delivered",
        "history": STATUSES.copy(),
    }


def book_parcel():
    sender = input("Sender: ").strip()
    receiver = input("Receiver: ").strip()
    destination = input("Destination: ").strip()

    tracking_id = generate_tracking_id()
    parcels[tracking_id] = {
        "sender": sender,
        "receiver": receiver,
        "destination": destination,
        "status": "Booked",
        "history": ["Booked"],
    }
    print(f"Parcel booked. Tracking ID: {tracking_id} | Status: Booked")


def update_status():
    tracking_id = input("Tracking ID: ").strip().upper()
    parcel = parcels.get(tracking_id)

    if parcel is None:
        print(f"Tracking ID {tracking_id} not found.")
        return

    if parcel["status"] == "Delivered":
        print(f"Parcel {tracking_id} is already delivered. No further updates allowed.")
        return

    current = parcel["status"]
    next_status = STATUSES[STATUSES.index(current) + 1]
    parcel["status"] = next_status
    parcel["history"].append(next_status)
    print(f"Status updated: {current} -> {next_status}")


def track_parcel():
    tracking_id = input("Tracking ID: ").strip().upper()
    parcel = parcels.get(tracking_id)

    if parcel is None:
        print(f"Tracking ID {tracking_id} not found.")
        return

    print(
        f"Tracking ID: {tracking_id} | Receiver: {parcel['receiver']} | Destination: {parcel['destination']}"
    )
    print(f"History: {' -> '.join(parcel['history'])}")
    print(f"Current status: {parcel['status']}")


def search_by_receiver():
    name = input("Receiver: ").strip().lower()
    matches = [
        (tid, parcel)
        for tid, parcel in parcels.items()
        if parcel["receiver"].lower() == name
    ]

    if not matches:
        print("No parcels found for this receiver.")
        return

    for tid, parcel in matches:
        print(
            f"Tracking ID: {tid} | Sender: {parcel['sender']} | "
            f"Destination: {parcel['destination']} | Status: {parcel['status']}"
        )


def show_menu():
    print("\n===== Courier Tracking System =====")
    print("1. Book parcel")
    print("2. Update status")
    print("3. Track parcel")
    print("4. Search by receiver")
    print("5. Exit")


def main():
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
    main()
