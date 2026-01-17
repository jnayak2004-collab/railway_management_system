# Simple Railway Management System
# Beginner Friendly Version

# List of trains (each train is a dictionary)
trains = [
    {"train_no": 101, "name": "Rajdhani Express", "source": "Delhi", "destination": "Mumbai", "seats": 5},
    {"train_no": 102, "name": "Shatabdi Express", "source": "Bhubaneswar", "destination": "Kolkata", "seats": 5},
    {"train_no": 103, "name": "Duronto Express", "source": "Chennai", "destination": "Bangalore", "seats": 5}
]

# List to store booked tickets
booked_tickets = []


# Function to display all trains
def show_trains():
    print("\nAvailable Trains:")
    for train in trains:
        print(f"Train No: {train['train_no']} | {train['name']} | "
              f"{train['source']} → {train['destination']} | Seats: {train['seats']}")


# Function to book a ticket
def book_ticket():
    train_no = int(input("\nEnter Train Number to Book Ticket: "))

    for train in trains:
        if train["train_no"] == train_no:
            if train["seats"] > 0:
                passenger_name = input("Enter Passenger Name: ")
                train["seats"] -= 1

                booked_tickets.append({
                    "name": passenger_name,
                    "train": train["name"]
                })

                print("✅ Ticket Booked Successfully!")
            else:
                print("❌ No seats available!")
            return

    print("❌ Invalid Train Number!")


# Function to view booked tickets
def view_tickets():
    if not booked_tickets:
        print("\nNo tickets booked yet.")
    else:
        print("\nBooked Tickets:")
        for ticket in booked_tickets:
            print(f"Passenger: {ticket['name']} | Train: {ticket['train']}")


# Main program loop
while True:
    print("\n===== Railway Management System =====")
    print("1. Show Trains")
    print("2. Book Ticket")
    print("3. View Booked Tickets")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        show_trains()
    elif choice == "2":
        book_ticket()
    elif choice == "3":
        view_tickets()
    elif choice == "4":
        print("Thank you for using Railway Management System 🚆")
        break
    else:
        print("❌ Invalid choice! Please try again.")
