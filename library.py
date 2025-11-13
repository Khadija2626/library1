

# 🏨 Hotel Room Booking System

rooms = [101, 102, 103, 104, 105]   # Available room numbers
booked_rooms = []                   # Booked rooms list

while True:
    print("\n====== HOTEL ROOM BOOKING SYSTEM ======")
    print("1. Show Available Rooms")
    print("2. Book a Room")
    print("3. Cancel Booking")
    print("4. Show All Bookings")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("\n--- Available Rooms ---")
        if len(rooms) == 0:
            print("❌ No rooms available.")
        else:
            for r in rooms:
                print("Room:", r)

    elif choice == 2:
        print("\n--- Book a Room ---")
        if len(rooms) == 0:
            print("❌ All rooms are booked.")
        else:
            name = input("Enter guest name: ")
            print("Available rooms:", rooms)
            room_no = int(input("Enter room number to book: "))

            if room_no in rooms:
                rooms.remove(room_no)
                booked_rooms.append([name, room_no])
                print(f"✅ Room {room_no} booked successfully for {name}!")
            else:
                print("❌ Room not available or already booked.")

    elif choice == 3:
        print("\n--- Cancel Booking ---")
        name = input("Enter guest name to cancel booking: ")
        found = False
        for b in booked_rooms:
            if b[0].lower() == name.lower():
                booked_rooms.remove(b)
                rooms.append(b[1])
                print(f"✅ Booking cancelled for {name}. Room {b[1]} is now available.")
                found = True
                break
        if not found:
            print("❌ No booking found for that name.")

    elif choice == 4:
        print("\n--- All Bookings ---")
        if len(booked_rooms) == 0:
            print("No bookings yet.")
        else:
            for b in booked_rooms:
                print(f"Guest: {b[0]} | Room: {b[1]}")

    elif choice == 5:
        print("👋 Exiting program... Goodbye!")
        break

    else:
        print("❌ Invalid choice. Please try again.")
