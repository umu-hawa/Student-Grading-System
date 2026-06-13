"""
Input validation helper functions.

These functions keep asking the user for input until the input is valid.
"""

from color_output import print_error


def get_non_empty_string(prompt):
    """Keep asking the user until they enter a non-empty string."""
    while True:
        user_input = input(prompt).strip()

        if user_input:
            return user_input

        print_error("Input cannot be empty. Please try again.")


def get_valid_score(prompt):
    """
    Keep asking the user for a score until they enter a number from 0 to 100.

    The function accepts whole numbers and decimal numbers.
    """
    while True:
        try:
            score = float(input(prompt))

            if 0 <= score <= 100:
                return score

            print_error("Score must be between 0 and 100.")
        except ValueError:
            print_error("Please enter a valid number.")


def get_valid_integer(prompt):
    """Keep asking the user until they enter a valid integer."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print_error("Please enter a valid whole number.")


def get_menu_choice():
    """Get and validate the user's main menu choice."""
    while True:
        choice = get_valid_integer("Enter your choice (1-9): ")

        if 1 <= choice <= 9:
            return choice

        print_error("Please choose a number from 1 to 9.")
