"""
Main student management feature functions.
"""

from calculations import recalculate_student_results
from color_output import print_error, print_heading, print_success, print_warning
from display import display_student_details, display_students_table
from input_helpers import get_non_empty_string, get_valid_integer, get_valid_score
from student_helpers import (
    find_student_by_id,
    find_students_by_name,
    get_next_student_id,
)


def add_student(students):
    """Add a new student record to the students list."""
    print_heading("Add Student")

    student = {
        "id": get_next_student_id(students),
        "name": get_non_empty_string("Enter student name: "),
        "mathematics": get_valid_score("Enter Mathematics score: "),
        "english": get_valid_score("Enter English score: "),
        "science": get_valid_score("Enter Science score: "),
    }

    recalculate_student_results(student)
    students.append(student)

    print_success(f"Student added successfully with ID {student['id']}.")


def view_all_students(students):
    """Display every student currently stored in memory."""
    print_heading("All Student Records")
    display_students_table(students)


def search_student(students):
    """Search for students by ID or by name."""
    print_heading("Search Student")

    if not students:
        print_warning("No student records available to search.")
        return

    print("1. Search by Student ID")
    print("2. Search by Student Name")

    search_choice = get_valid_integer("Choose search option (1-2): ")

    if search_choice == 1:
        student_id = get_valid_integer("Enter student ID: ")
        student = find_student_by_id(students, student_id)

        if student:
            display_student_details(student)
        else:
            print_error("Student not found.")
    elif search_choice == 2:
        search_name = get_non_empty_string("Enter student name or part of name: ")
        matching_students = find_students_by_name(students, search_name)

        if matching_students:
            display_students_table(matching_students)
        else:
            print_error("No matching student names found.")
    else:
        print_error("Invalid search option.")


def update_student_marks(students):
    """Update the three subject scores for a selected student."""
    print_heading("Update Student Marks")

    if not students:
        print_warning("No student records available to update.")
        return

    student_id = get_valid_integer("Enter student ID to update: ")
    student = find_student_by_id(students, student_id)

    if not student:
        print_error("Student not found.")
        return

    display_student_details(student)
    print("\nEnter the new scores below.")

    student["mathematics"] = get_valid_score("New Mathematics score: ")
    student["english"] = get_valid_score("New English score: ")
    student["science"] = get_valid_score("New Science score: ")

    recalculate_student_results(student)
    print_success("Student marks updated successfully.")


def delete_student(students):
    """Delete a student record after user confirmation."""
    print_heading("Delete Student")

    if not students:
        print_warning("No student records available to delete.")
        return

    student_id = get_valid_integer("Enter student ID to delete: ")
    student = find_student_by_id(students, student_id)

    if not student:
        print_error("Student not found.")
        return

    display_student_details(student)
    confirmation = input("Are you sure you want to delete this student? (yes/no): ")
    confirmation = confirmation.strip().lower()

    if confirmation == "yes":
        students.remove(student)
        print_success("Student deleted successfully.")
    else:
        print_warning("Deletion cancelled.")


def display_class_statistics(students):
    """Calculate and display useful statistics for the whole class."""
    print_heading("Class Statistics")

    if not students:
        print_warning("No student records available for statistics.")
        return

    total_students = len(students)
    averages = [student["average"] for student in students]
    highest_average = max(averages)
    lowest_average = min(averages)
    overall_class_average = round(sum(averages) / total_students, 2)
    passed_students = sum(1 for student in students if student["status"] == "Pass")
    failed_students = total_students - passed_students

    # Count how many students received each grade.
    grade_distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for student in students:
        grade_distribution[student["grade"]] += 1

    print(f"Total number of students: {total_students}")
    print(f"Highest average score:    {highest_average:.2f}")
    print(f"Lowest average score:     {lowest_average:.2f}")
    print(f"Overall class average:    {overall_class_average:.2f}")
    print(f"Students passed:          {passed_students}")
    print(f"Students failed:          {failed_students}")

    print("\nGrade Distribution")
    for grade, count in grade_distribution.items():
        print(f"Grade {grade}: {count}")
