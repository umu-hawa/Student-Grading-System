"""
Optional bonus feature functions.
"""

import csv

from color_output import print_error, print_heading, print_success, print_warning
from constants import CSV_FILE_NAME, REPORT_FILE_NAME
from display import (
    display_bonus_menu,
    display_student_details,
    display_students_table,
)
from input_helpers import get_valid_integer


def sort_students_by_average(students):
    """Display students sorted from highest average score to lowest."""
    print_heading("Students Sorted by Average Score")

    if not students:
        print_warning("No student records available to sort.")
        return

    sorted_students = sorted(
        students,
        key=lambda student: student["average"],
        reverse=True,
    )
    display_students_table(sorted_students)


def display_top_performing_student(students):
    """Display the student with the highest average score."""
    print_heading("Top-Performing Student")

    if not students:
        print_warning("No student records available.")
        return

    top_student = max(students, key=lambda student: student["average"])
    display_student_details(top_student)


def export_results_to_csv(students):
    """Export all student records to a CSV file."""
    print_heading("Export Results to CSV")

    if not students:
        print_warning("No records to export.")
        return

    fieldnames = [
        "id",
        "name",
        "mathematics",
        "english",
        "science",
        "total",
        "average",
        "grade",
        "status",
    ]

    try:
        with open(CSV_FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(students)

        print_success(f"Records exported successfully to {CSV_FILE_NAME}.")
    except OSError as error:
        print_error(f"Could not export CSV file: {error}")


def generate_text_report(students):
    """Generate a simple text report and save it to a file."""
    print_heading("Generate Simple Text Report")

    if not students:
        print_warning("No records available for a report.")
        return

    total_students = len(students)
    overall_average = round(
        sum(student["average"] for student in students) / total_students,
        2,
    )
    passed_students = sum(1 for student in students if student["status"] == "Pass")
    failed_students = total_students - passed_students
    top_student = max(students, key=lambda student: student["average"])

    try:
        with open(REPORT_FILE_NAME, "w", encoding="utf-8") as file:
            file.write("Student Grading System Report\n")
            file.write("=============================\n\n")
            file.write(f"Total students: {total_students}\n")
            file.write(f"Overall class average: {overall_average:.2f}\n")
            file.write(f"Students passed: {passed_students}\n")
            file.write(f"Students failed: {failed_students}\n\n")
            file.write("Top-performing student:\n")
            file.write(f"ID: {top_student['id']}\n")
            file.write(f"Name: {top_student['name']}\n")
            file.write(f"Average: {top_student['average']:.2f}\n")
            file.write(f"Grade: {top_student['grade']}\n\n")
            file.write("All student records:\n")

            for student in students:
                file.write(
                    f"{student['id']} - {student['name']} - "
                    f"Average: {student['average']:.2f}, "
                    f"Grade: {student['grade']}, "
                    f"Status: {student['status']}\n"
                )

        print_success(f"Text report generated successfully: {REPORT_FILE_NAME}.")
    except OSError as error:
        print_error(f"Could not generate report: {error}")


def handle_bonus_features(students):
    """Let the user choose and run one of the optional bonus features."""
    while True:
        display_bonus_menu()
        choice = get_valid_integer("Enter your bonus choice (1-5): ")

        if choice == 1:
            sort_students_by_average(students)
        elif choice == 2:
            display_top_performing_student(students)
        elif choice == 3:
            export_results_to_csv(students)
        elif choice == 4:
            generate_text_report(students)
        elif choice == 5:
            break
        else:
            print_error("Please choose a number from 1 to 5.")
            continue

        input("\nPress Enter to return to the bonus menu...")
