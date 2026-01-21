from db import migrate
from repository import RoomRepository, ReservationRepository
from service import BookingService

def menu():
    print("""
1. Add Room
2. List Rooms
3. Book Room
4. View Reservations
5. Exit
""")

def main():
    migrate()

    while True:
        menu()
        choice = input("Select: ")

        if choice == "1":
            number = input("Room Number: ")
            capacity = int(input("Capacity: "))
            price = float(input("Price: "))
            RoomRepository.add_room(number, capacity, price)
            print("Room added.")

        elif choice == "2":
            for r in RoomRepository.list_rooms():
                print(dict(r))

        elif choice == "3":
            room_id = int(input("Room ID: "))
            guest = input("Guest Name: ")
            check_in = input("Check-in (YYYY-MM-DD): ")
            check_out = input("Check-out (YYYY-MM-DD): ")

            try:
                BookingService.book_room(
                    room_id, guest, check_in, check_out
                )
                print("Reservation confirmed.")
            except Exception as e:
                print("Error:", e)

        elif choice == "4":
            for r in ReservationRepository.list_reservations():
                print(dict(r))

        elif choice == "5":
            break

if __name__ == "__main__":
    main()
