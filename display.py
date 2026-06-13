"""
Display functions for menus, tables, and student details.
"""

from color_output import Fore, Style, print_heading, print_warning


def display_main_menu():
    """Display the main menu options."""
    print_heading("=" * 45)
    print(Fore.MAGENTA + "        STUDENT GRADING SYSTEM")
    print(Fore.CYAN + "=" * 45 + Style.RESET_ALL)
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Save Results to File")
    print("7. Load Results from File")
    print("8. Display Class Statistics")
    print("9. Exit")
    print(Fore.CYAN + "=" * 45 + Style.RESET_ALL)


def display_bonus_menu():
    """Display the optional bonus feature menu."""
    print_heading("Bonus Features")
    print("1. Sort Students by Average Score")
    print("2. Display Top-Performing Student")
    print("3. Export Results to CSV")
    print("4. Generate Simple Text Report")
    print("5. Return to Main Menu")


def display_table_header():
    """Display a formatted table header for student records."""
    print(
        f"{'ID':<5}"
        f"{'Name':<20}"
        f"{'Math':<8}"
        f"{'English':<10}"
        f"{'Science':<10}"
        f"{'Total':<8}"
        f"{'Average':<10}"
        f"{'Grade':<8}"
        f"{'Status':<8}"
    )
    print("-" * 87)


def display_student_row(student):
    """Display one student in table row format."""
    print(
        f"{student['id']:<5}"
        f"{student['name']:<20}"
        f"{student['mathematics']:<8.2f}"
        f"{student['english']:<10.2f}"
        f"{student['science']:<10.2f}"
        f"{student['total']:<8.2f}"
        f"{student['average']:<10.2f}"
        f"{student['grade']:<8}"
        f"{student['status']:<8}"
    )


def display_students_table(students):
    """Display all students in a clean table."""
    if not students:
        print_warning("No student records found.")
        return

    display_table_header()

    for student in students:
        display_student_row(student)


def display_student_details(student):
    """Display complete information for one student."""
    print_heading("Student Details")
    print(f"Student ID:      {student['id']}")
    print(f"Name:            {student['name']}")
    print(f"Mathematics:     {student['mathematics']:.2f}")
    print(f"English:         {student['english']:.2f}")
    print(f"Science:         {student['science']:.2f}")
    print(f"Total Score:     {student['total']:.2f}")
    print(f"Average Score:   {student['average']:.2f}")
    print(f"Grade:           {student['grade']}")
    print(f"Status:          {student['status']}")
