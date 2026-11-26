Examination Seating Arrangement System

Project Title: Examination Seating Arrangement System Using Rule-Based Student Allocation

📌 Project Overview

The Examination Seating Arrangement System is a Python-based project designed to automatically allocate students to examination rooms and seats based on predefined rules and constraints.

The system helps universities manage examination seating arrangements efficiently while ensuring proper student distribution, room capacity management, and special seating requirements.

🎯 Objectives

- Automatically allocate students to examination seats.
- Prevent students from the same section sitting in adjacent seats.
- Prevent students appearing for the same subject from sitting in adjacent seats.
- Manage room capacity efficiently.
- Allocate priority seats to students with special requirements.
- Support preferred room allocation.
- Provide student seat lookup using roll numbers.

⚙️ Technologies Used

- Programming Language: Python
- Concepts: Functions, Lists, Dictionaries, Conditional Statements, Loops and Sorting.
- Database: Not Required
- External Libraries: Not Required

✨ Key Features

1. Student Management – Add, remove and display student information.
2. Room Management – Maintain room numbers, capacities and invigilator details.
3. Automatic Seat Allocation – Assign students to available seats using predefined rules.
4. Section Separation – Avoid adjacent seating for students from the same section.
5. Subject Separation – Avoid adjacent seating for students with the same examination subject.
6. Special Requirement Allocation – Assign priority seats to eligible students.
7. Preferred Room Allocation – Consider students' preferred examination rooms.
8. Capacity Checking – Ensure room capacity is not exceeded.
9. Student Seat Search – Find examination room and seat details using a roll number.
10. Room-wise Summary – Display room allocation and invigilator information.

📋 Seating Rules and Constraints

- Each eligible student must receive exactly one seat.
- No seat can be assigned to more than one student.
- Room capacity must never be exceeded.
- Students from the same section should not sit in adjacent seats.
- Students appearing for the same subject should not sit in adjacent seats.
- Students with special requirements must receive priority seats.
- Preferred room allocation should be considered whenever a valid seat is available.
- The same input must produce the same seating arrangement.

📊 Minimum Test Dataset

The project should support at least:

- 24 Students
- 4 Different Sections
- 4 Examination Subjects
- 4 Examination Rooms
- 2 Students with Preferred Rooms
- 2 Students with Special Requirements

🧩 Main Python Functions

The project uses separate functions for different operations:

- "add_student()"
- "remove_student()"
- "display_students()"
- "validate_students()"
- "calculate_room_capacity()"
- "check_capacity()"
- "group_students()"
- "arrange_students()"
- "assign_seats()"
- "display_seating_plan()"
- "search_student()"
- "find_student_seat()"
- "generate_room_summary()"

🚀 How to Run the Project

Step 1: Install Python on your computer.

Step 2: Download or clone this repository.

Step 3: Open the project folder in Visual Studio Code.

Step 4: Open the terminal.

Step 5: Run the Python program:

python main.py

Replace "main.py" with your actual Python filename if it is different.

🔍 Expected Output

The system is designed to display:

- Student information
- Room-wise seating arrangements
- Seat numbers assigned to students
- Invigilator details
- Room-wise seating summary
- Student seat details after searching by roll number

🎓 Project Purpose

This project is developed as an academic Python programming project to demonstrate the practical application of basic Python programming concepts and rule-based allocation techniques.

👨‍💻 Author

Developed by: Alinda Das

Project: Examination Seating Arrangement System

Language: Python
