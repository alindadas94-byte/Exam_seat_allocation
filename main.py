"""
Examination Seating Arrangement System
Rule-based student allocation using basic Python only.
Run: python main.py
"""

# -------------------- DATA --------------------

sections = ["A", "B", "C", "D"]
subjects = ["Mathematics", "Physics", "Chemistry", "Biology"]
preferred = {0: "R101", 8: "R103", 16: "R102"}

students = [
    {"roll": f"CS{100+i}", "name": name, "section": sections[i % 4],
     "subject": subjects[(i * 3) % 4], "preferred_room": preferred.get(i),
     "special": i in (2, 13)}
    for i, name in enumerate([
        "Aarav", "Ananya", "Rohan", "Priya", "Rahul", "Sneha",
        "Arjun", "Isha", "Karan", "Riya", "Amit", "Diya",
        "Soham", "Mira", "Aditya", "Neha", "Vikram", "Pooja",
        "Kabir", "Tanya", "Suman", "Nisha", "Dev", "Ayesha"
    ])
]

rooms = [
    {"room": "R101", "capacity": 7, "invigilator": "Mr. Rahul",
     "priority_seats": [1, 7]},
    {"room": "R102", "capacity": 7, "invigilator": "Ms. Priya",
     "priority_seats": [1, 7]},
    {"room": "R103", "capacity": 7, "invigilator": "Mr. Amit",
     "priority_seats": [1, 7]},
    {"room": "R104", "capacity": 7, "invigilator": "Ms. Sneha",
     "priority_seats": [1, 7]},
]

# Each room stores seat_number -> student dictionary.
seating = {room["room"]: {} for room in rooms}


# -------------------- STUDENT FUNCTIONS --------------------

def add_student():
    roll = input("Enter roll number: ").strip()
    if find_student(roll):
        print("This roll number already exists.")
        return
    name = input("Enter student name: ").strip()
    section = input("Enter section (A/B/C/D): ").strip().upper()
    subject = input("Enter subject: ").strip().title()
    preferred_room = input("Preferred room (R101/R102/R103/R104 or blank): ").strip().upper()
    special = input("Special requirement? (y/n): ").strip().lower() == "y"

    if section not in sections:
        print("Invalid section.")
        return
    if subject.lower() not in [s.lower() for s in subjects]:
        print("Invalid subject.")
        return
    if preferred_room and preferred_room not in [r["room"] for r in rooms]:
        print("Invalid room.")
        return

    students.append({
        "roll": roll, "name": name, "section": section,
        "subject": next(s for s in subjects if s.lower() == subject.lower()),
        "preferred_room": preferred_room or None, "special": special
    })
    print("Student added successfully.")


def remove_student():
    roll = input("Enter roll number to remove: ").strip()
    student = find_student(roll)
    if not student:
        print("Student not found.")
        return
    students.remove(student)
    for room in seating:
        seating[room] = {
            seat: s for seat, s in seating[room].items()
            if s["roll"] != roll
        }
    print("Student removed successfully. Allocate seats again if needed.")


def find_student(roll):
    for student in students:
        if student["roll"].lower() == roll.lower():
            return student
    return None


def display_students():
    print("\n--- STUDENT LIST ---")
    if not students:
        print("No students available.")
        return
    for s in students:
        print(f'{s["roll"]} | {s["name"]} | Section {s["section"]} | '
              f'{s["subject"]} | Preferred: {s["preferred_room"] or "None"} | '
              f'Special: {"Yes" if s["special"] else "No"}')


def validate_students():
    rolls = [s["roll"] for s in students]
    if len(rolls) != len(set(rolls)):
        print("Error: Duplicate roll numbers found.")
        return False
    for s in students:
        if s["section"] not in sections or s["subject"] not in subjects:
            print("Error: Invalid student section or subject:", s["roll"])
            return False
    print("Student data validation successful.")
    return True


# -------------------- CAPACITY FUNCTIONS --------------------

def calculate_room_capacity():
    return sum(room["capacity"] for room in rooms)


def check_capacity():
    total_capacity = calculate_room_capacity()
    print(f"Total students: {len(students)}")
    print(f"Total room capacity: {total_capacity}")
    if len(students) <= total_capacity:
        print("Capacity is sufficient.")
        return True
    print("Not enough seats. Add more rooms or increase capacity.")
    return False


# -------------------- ALLOCATION FUNCTIONS --------------------

def group_students():
    # Special-requirement students first, then preferred-room students.
    return sorted(
        students,
        key=lambda s: (
            not s["special"],
            s["preferred_room"] is None,
            s["section"],
            s["subject"],
            s["roll"]
        )
    )


def is_valid_seat(room_name, seat_number, student):
    """Check room capacity, occupied seat, and adjacent-seat rules."""
    room = next(r for r in rooms if r["room"] == room_name)
    if seat_number < 1 or seat_number > room["capacity"]:
        return False
    if seat_number in seating[room_name]:
        return False

    # Seats are considered adjacent when their numbers differ by 1
    # inside the same room.
    for neighbour in (seat_number - 1, seat_number + 1):
        other = seating[room_name].get(neighbour)
        if other:
            if other["section"] == student["section"]:
                return False
            if other["subject"] == student["subject"]:
                return False
    return True


def assign_seats():
    global seating
    seating = {room["room"]: {} for room in rooms}

    if not validate_students() or not check_capacity():
        return False

    ordered_students = group_students()

    for student in ordered_students:
        room_order = rooms[:]
        if student["preferred_room"]:
            room_order.sort(
                key=lambda r: (r["room"] != student["preferred_room"], r["room"])
            )

        allocated = False
        for room in room_order:
            room_name = room["room"]

            # Special students must use priority seats.
            if student["special"]:
                seat_order = room["priority_seats"][:]
            else:
                seat_order = [
                    n for n in range(1, room["capacity"] + 1)
                    if n not in room["priority_seats"]
                ]
                # If ordinary seats are not possible, priority seats may be used.
                seat_order += room["priority_seats"]

            for seat in seat_order:
                if is_valid_seat(room_name, seat, student):
                    seating[room_name][seat] = student
                    allocated = True
                    break
            if allocated:
                break

        if not allocated:
            print("Could not allocate a valid seat to:", student["roll"])
            print("Try changing the student data or room capacities.")
            return False

    print("All students have been allocated successfully.")
    return validate_arrangement()


def arrange_students():
    return assign_seats()


# -------------------- VALIDATION AND DISPLAY --------------------

def validate_arrangement():
    assigned = []
    for room in rooms:
        room_name = room["room"]
        assigned.extend(seating[room_name].values())

        if len(seating[room_name]) > room["capacity"]:
            print("Validation failed: room capacity exceeded.")
            return False

        for seat, student in seating[room_name].items():
            if student["special"] and seat not in room["priority_seats"]:
                print("Validation failed: special student has no priority seat.")
                return False

            for neighbour in (seat - 1, seat + 1):
                other = seating[room_name].get(neighbour)
                if other:
                    if other["section"] == student["section"]:
                        print("Validation failed: adjacent students share a section.")
                        return False
                    if other["subject"] == student["subject"]:
                        print("Validation failed: adjacent students share a subject.")
                        return False

    assigned_rolls = [s["roll"] for s in assigned]
    if len(assigned_rolls) != len(set(assigned_rolls)):
        print("Validation failed: a student has more than one seat.")
        return False
    if set(assigned_rolls) != {s["roll"] for s in students}:
        print("Validation failed: one or more students are not allocated.")
        return False

    print("Final arrangement validation successful.")
    return True


def display_seating_plan():
    if sum(len(x) for x in seating.values()) == 0:
        print("No seating plan yet. Choose Allocate Seats first.")
        return

    print("\n========== ROOM-WISE SEATING PLAN ==========")
    for room in rooms:
        room_name = room["room"]
        print(f'\nRoom: {room_name}')
        print(f'Invigilator: {room["invigilator"]}')
        print(f'Capacity: {room["capacity"]}')
        print("Seat | Roll No. | Name | Section | Subject | Special")
        print("-" * 75)
        for seat in range(1, room["capacity"] + 1):
            s = seating[room_name].get(seat)
            if s:
                print(f'{seat:>4} | {s["roll"]:<8} | {s["name"]:<10} | '
                      f'{s["section"]:<7} | {s["subject"]:<12} | '
                      f'{"Yes" if s["special"] else "No"}')
            else:
                print(f'{seat:>4} | EMPTY')


def generate_room_summary():
    print("\n========== ROOM SUMMARY ==========")
    for room in rooms:
        room_name = room["room"]
        count = len(seating[room_name])
        print(f'Room {room_name}: {count}/{room["capacity"]} seats occupied')
        print(f'Invigilator: {room["invigilator"]}')


# -------------------- SEARCH FUNCTIONS --------------------

def find_student_seat(roll):
    for room in rooms:
        room_name = room["room"]
        for seat, student in seating[room_name].items():
            if student["roll"].lower() == roll.lower():
                return room, seat, student
    return None


def search_student():
    roll = input("Enter student roll number: ").strip()
    result = find_student_seat(roll)
    if not result:
        print("Student seat not found. Allocate seats first.")
        return
    room, seat, student = result
    print("\n--- STUDENT SEAT DETAILS ---")
    print("Roll Number:", student["roll"])
    print("Student Name:", student["name"])
    print("Section:", student["section"])
    print("Subject:", student["subject"])
    print("Examination Room:", room["room"])
    print("Seat Number:", seat)


# -------------------- MAIN MENU --------------------

def main():
    print("Welcome to Examination Seating Arrangement System")
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Display Students")
        print("4. Check Total Capacity")
        print("5. Allocate Seats")
        print("6. Display Seating Plan")
        print("7. Generate Room Summary")
        print("8. Search Student by Roll Number")
        print("9. Exit")

        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            remove_student()
        elif choice == "3":
            display_students()
        elif choice == "4":
            check_capacity()
        elif choice == "5":
            assign_seats()
        elif choice == "6":
            display_seating_plan()
        elif choice == "7":
            generate_room_summary()
        elif choice == "8":
            search_student()
        elif choice == "9":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice. Please enter 1 to 9.")


if __name__ == "__main__":
    main()
