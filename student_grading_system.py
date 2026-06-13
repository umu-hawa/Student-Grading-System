"""
Student Grading System
----------------------

Code in Place 2026 Final Project
Created by: Umu Hawa Barrie

This is the main file for the project. It shows the menu and calls functions
from the other files. Splitting the project into files makes the code easier to
read because each file has one clear job.
"""

from bonus_features import handle_bonus_features
from color_output import print_success
from display import display_main_menu
from file_operations import load_results_from_file, save_results_to_file
from input_helpers import get_menu_choice
from student_actions import (
    add_student,
    delete_student,
    display_class_statistics,
    search_student,
    update_student_marks,
    view_all_students,
)


def run_program():
    """
    Run the menu-driven application.

    The students list stores all student dictionaries while the program runs.
    """
    students = []

    while True:
        display_main_menu()
        choice = get_menu_choice()

        if choice == 1:
            add_student(students)
        elif choice == 2:
            view_all_students(students)
        elif choice == 3:
            search_student(students)
        elif choice == 4:
            update_student_marks(students)
        elif choice == 5:
            delete_student(students)
        elif choice == 6:
            save_results_to_file(students)
        elif choice == 7:
            students = load_results_from_file()
        elif choice == 8:
            display_class_statistics(students)
            handle_bonus_features(students)
        elif choice == 9:
            print_success("Thank you for using the Student Grading System. Goodbye!")
            break

        input("\nPress Enter to continue...")


# This condition makes sure the program starts only when this file is run
# directly. It will not automatically start if the file is imported elsewhere.
if __name__ == "__main__":
    run_program()
