"""
Grade calculation functions.

These functions are separate from the menu code so the math is easy to find,
read, and test.
"""


def calculate_total(math_score, english_score, science_score):
    """Return the total score for the three subjects."""
    return math_score + english_score + science_score


def calculate_average(total_score):
    """Return the average score rounded to 2 decimal places."""
    return round(total_score / 3, 2)


def calculate_grade(average_score):
    """Return the letter grade based on the average score."""
    if average_score >= 80:
        return "A"
    elif average_score >= 70:
        return "B"
    elif average_score >= 60:
        return "C"
    elif average_score >= 50:
        return "D"
    else:
        return "F"


def calculate_status(average_score):
    """Return Pass if the average is at least 50, otherwise return Fail."""
    if average_score >= 50:
        return "Pass"
    return "Fail"


def recalculate_student_results(student):
    """
    Recalculate total, average, grade, and status for one student dictionary.

    This function is useful after adding a student or updating marks.
    """
    total_score = calculate_total(
        student["mathematics"],
        student["english"],
        student["science"],
    )
    average_score = calculate_average(total_score)

    student["total"] = total_score
    student["average"] = average_score
    student["grade"] = calculate_grade(average_score)
    student["status"] = calculate_status(average_score)
