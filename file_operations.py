"""
File saving and loading functions.
"""

import json
import os

from calculations import recalculate_student_results
from color_output import print_error, print_success
from constants import JSON_FILE_NAME


def save_results_to_file(students):
    """Save all student records to a JSON file."""
    try:
        with open(JSON_FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)

        print_success(f"Records saved successfully to {JSON_FILE_NAME}.")
    except OSError as error:
        print_error(f"Could not save records: {error}")


def load_results_from_file():
    """Load student records from a JSON file and return them as a list."""
    if not os.path.exists(JSON_FILE_NAME):
        print_error(f"{JSON_FILE_NAME} does not exist. No records were loaded.")
        return []

    try:
        with open(JSON_FILE_NAME, "r", encoding="utf-8") as file:
            students = json.load(file)

        # Recalculate results after loading to keep saved data consistent.
        for student in students:
            recalculate_student_results(student)

        print_success(f"Loaded {len(students)} record(s) successfully.")
        return students
    except json.JSONDecodeError:
        print_error("The JSON file is damaged or has invalid formatting.")
        return []
    except OSError as error:
        print_error(f"Could not load records: {error}")
        return []
    except KeyError:
        print_error("The JSON file is missing required student fields.")
        return []
