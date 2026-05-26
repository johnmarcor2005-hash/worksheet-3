# ============================================
# Worksheet 3 - Session 5 & 6
# Save as: worksheet3.py
# ============================================

# --------------------------------------------
# Session 5
# Student Course Enrollment
# --------------------------------------------

course_enrollments = {
    1001: ["CS101", "MATH101"],
    1002: ["CS101", "MATH102"],
    1003: ["CS202", "PHY101"]
}

print("Student Course Enrollments\n")

for student_id, courses in course_enrollments.items():

    print(f"Student ID: {student_id}")

    print("Courses:")

    for course in courses:
        print("-", course)

    print()


# --------------------------------------------
# Class Schedule
# --------------------------------------------

departments = {
    "Computer Science": [
        ("CS101", "Introduction to Computer Science"),
        ("CS202", "Data Structures")
    ],

    "Mathematics": [
        ("MATH101", "Calculus I"),
        ("MATH102", "Calculus II")
    ]
}

print("\nDepartment Courses\n")

for department, course_list in departments.items():

    print(f"Department: {department}")

    for course in course_list:

        print(f"{course[0]} - {course[1]}")

    print()


# --------------------------------------------
# Lecturer Assignments
# --------------------------------------------

lecturer_assignments = {
    "Dr. Emily Brown": ["CS101", "MATH102"],
    "Prof. David Lee": ["PHY101"],
    "Dr. Lucas Sanchez": ["PSY101"]
}

print("\nLecturer Assignments\n")

for lecturer, courses in lecturer_assignments.items():

    print(f"Lecturer: {lecturer}")

    print("Courses:")

    for course in courses:
        print("-", course)

    print()


# --------------------------------------------
# Session 6
# User Input Loop
# --------------------------------------------

students = []

while True:

    student_name = input(
        "Enter student name "
        "(type quit to stop): "
    )

    if student_name.lower() == "quit":
        break

    students.append(student_name)

    print(f"{student_name} added to class.\n")


print("\nClass List")

for student in students:
    print("-", student)


# --------------------------------------------
# Locate Rooms by Capacity
# --------------------------------------------

rooms = {
    "101": (15, "Ground Floor", "Building A"),
    "103": (20, "Ground Floor", "Building A"),
    "105": (25, "Ground Floor", "Building A"),
    "107": (30, "Ground Floor", "Building A"),
    "206": (40, "1st Floor", "Building A")
}

required_capacity = int(
    input("\nEnter minimum seats required: ")
)

print("\nAvailable Rooms\n")

for room, details in rooms.items():

    capacity, floor, location = details

    if capacity >= required_capacity:

        print(f"Room {room}")

        print(f"Capacity: {capacity}")

        print(f"Floor: {floor}")

        print(f"Location: {location}\n")


# --------------------------------------------
# Exit Program Loop
# --------------------------------------------

student_list = []

active = True

while active:

    name = input(
        "Enter student name "
        "(quit, exit or 0 to stop): "
    )

    if name.lower() in ["quit", "exit", "0"]:

        active = False

        print("\nExit parameter used:", name)

    else:

        student_list.append(name)

        print(f"{name} added.")


print("\nFinal Student List")

for student in student_list:
    print("-", student)

print("Total students:",
      len(student_list))


# --------------------------------------------
# Maximum Capacity Loop
# --------------------------------------------

max_capacity = 3

students = []

while True:

    if len(students) >= max_capacity:
        break

    name = input("Enter student name: ")

    students.append(name)

    print(f"{name} added.")


print("\nMaximum capacity reached.")

print("Students:")

for student in students:
    print("-", student)

print("Max capacity:", max_capacity)


# --------------------------------------------
# Infinite Loop
# --------------------------------------------

line_count = 0

try:

    while True:

        text = input("Enter text: ")

        print(text)

        line_count += 1

except KeyboardInterrupt:

    print("\nProgram stopped.")

    print("Total lines entered:",
          line_count)
