import os
import time
import sys

# 1. Choose your Data Structure (Dictionary)
# We use a dictionary so the Device Name is the key, and the value is another dictionary with the room and status.
smart_devices = {
    "Smart Light A1": {"room": "Math Lab", "status": "Online"},
    "Projector B2": {"room": "Science Room", "status": "Maintenance"}
}


def clear_screen():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def display_menu():
    """Displays the main menu."""
    print("\n--- Bright Minds Smart Device Manager ---")
    print("1. Add New Device")
    print("2. Update Device Status")
    print("3. View All Devices")
    print("4. Search for a Device")
    print("5. Exit")
    print("-----------------------------------------")


def add_device():
    clear_screen()
    name = input("Enter new device name (e.g., Smart Light A1): ").strip()
    room = input("Enter the room location: ").strip()

    # Process: Add to dictionary
    smart_devices[name] = {"room": room, "status": "Online"}
    print(f"Success! {name} has been added in {room}.")
    time.sleep(2)


def view_devices():
    clear_screen()
    print("\nCurrent Smart Devices:")
    # Loop through the dictionary and print details
    for device, details in smart_devices.items():
        print(f"Device: {device} | Room: {details['room']} | Status: {details['status']}")
    time.sleep(3)


def main():
    while True:
        clear_screen()
        display_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            add_device()
        elif choice == '3':
            view_devices()
        elif choice == '5':
            print("Exiting system. Goodbye!")
            sys.exit()
        else:
            print("Please select a valid option.")
            time.sleep(2)


# This line runs the program
if __name__ == "__main__":
    main()