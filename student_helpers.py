"""
Student search and ID helper functions.
"""


def get_next_student_id(students):
    """
    Return the next available student ID.

    If there are no students, the first ID will be 1. Otherwise, use one more
    than the highest existing ID.
    """
    if not students:
        return 1

    highest_id = max(student["id"] for student in students)
    return highest_id + 1


def find_student_by_id(students, student_id):
    """Return the student dictionary with the matching ID, or None."""
    for student in students:
        if student["id"] == student_id:
            return student

    return None


def find_students_by_name(students, search_name):
    """
    Return a list of students whose names contain the search text.

    The search is case-insensitive, so "ali" can find "Alice".
    """
    matching_students = []
    search_name = search_name.lower()

    for student in students:
        if search_name in student["name"].lower():
            matching_students.append(student)

    return matching_students
