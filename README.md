# Student Grading System

**Code in Place 2026 Final Project**  
**Created by: Umu Hawa Barrie**

## Project Description

The Student Grading System is a Python console application that helps manage
student exam records. It allows a user to add students, enter subject scores,
calculate total and average scores, assign letter grades, and determine whether
each student passed or failed.

This project was created as a Code in Place 2026 final project. It is designed
to be beginner-friendly and easy to understand, using functions, lists,
dictionaries, loops, conditionals, file handling, and input validation.

## What the Program Can Do

- Add a new student record.
- View all student records in a table.
- Search for a student by ID or name.
- Update student marks.
- Delete a student record.
- Save records to a JSON file.
- Load records from a JSON file.
- Display class statistics.
- Sort students by average score.
- Display the top-performing student.
- Export results to a CSV file.
- Generate a simple text report.
- Use colored console output when Colorama is installed.

## Student Information Stored

Each student record includes:

- Student ID
- Student name
- Mathematics score
- English score
- Science score
- Total score
- Average score
- Grade
- Pass or fail status

## Grading System

The program calculates the final grade using the student's average score:

| Average Score | Grade |
| --- | --- |
| 80-100 | A |
| 70-79 | B |
| 60-69 | C |
| 50-59 | D |
| Below 50 | F |

A student passes when their average score is **50 or above**.

## How to Run the Project

Make sure Python is installed on your computer. Then run:

```bash
python3 student_grading_system.py
```

On some computers, this command may be:

```bash
python student_grading_system.py
```

## Project File Structure

The project is split into several small Python files so the code is easier to
read and understand:

- `student_grading_system.py`: the main file that runs the menu.
- `constants.py`: stores file names and other constant values.
- `color_output.py`: handles colored terminal messages.
- `calculations.py`: calculates total, average, grade, and pass/fail status.
- `input_helpers.py`: validates user input.
- `student_helpers.py`: finds students and creates new student IDs.
- `display.py`: shows menus, tables, and student details.
- `file_operations.py`: saves and loads records using JSON.
- `student_actions.py`: adds, views, searches, updates, deletes students, and shows statistics.
- `bonus_features.py`: contains sorting, top student, CSV export, and text report features.

## Optional Color Support

The program works without installing anything extra. If you want colored
terminal messages, install Colorama:

```bash
pip install colorama
```

## Main Menu

```text
1. Add Student
2. View All Students
3. Search Student
4. Update Student Marks
5. Delete Student
6. Save Results to File
7. Load Results from File
8. Display Class Statistics
9. Exit
```

After displaying class statistics, the program also shows bonus features:

```text
1. Sort Students by Average Score
2. Display Top-Performing Student
3. Export Results to CSV
4. Generate Simple Text Report
5. Return to Main Menu
```

## Files Created by the Program

- `students.json`: saves student records.
- `students.csv`: exports student records in CSV format.
- `class_report.txt`: saves a simple class performance report.

## Sample Program Run

```text
=============================================
        STUDENT GRADING SYSTEM
=============================================
1. Add Student
2. View All Students
3. Search Student
4. Update Student Marks
5. Delete Student
6. Save Results to File
7. Load Results from File
8. Display Class Statistics
9. Exit
=============================================
Enter your choice (1-9): 1

Add Student
Enter student name: Aminata Kamara
Enter Mathematics score: 90
Enter English score: 82
Enter Science score: 88
Student added successfully with ID 1.

Press Enter to continue...

Enter your choice (1-9): 2

All Student Records
ID   Name                Math    English   Science   Total   Average   Grade   Status
---------------------------------------------------------------------------------------
1    Aminata Kamara      90.00   82.00     88.00     260.00  86.67     A       Pass
```

## Python Concepts Used

- Variables
- Functions
- Lists
- Dictionaries
- Loops
- Conditional statements
- Exception handling
- File reading and writing
- JSON files
- CSV files
- Input validation

## Future Improvements

- Add more subjects.
- Allow custom subject names.
- Add teacher login.
- Store records in a database.
- Add attendance tracking.
- Build a web version of the project.
- Add automated tests.

## Author

This project was created by **Umu Hawa Barrie** as a **Code in Place 2026 Final
Project**.
