# Student Management System

A menu-driven Python application that stores and retrieves student records permanently using text file handling.

## Features

- **Add Student:** Save Student ID, Name, Age, Course, and Marks
- **View All Students:** Display all records stored in `students.txt`
- **Search Student:** Look up a student by their Student ID
- **Persistent Storage:** Automatically stores records in `students.txt`

## Concepts Used

- `while` loop and `match-case` statements
- File handling (`open()` in append and read modes with UTF-8 encoding)
- Exception handling (`FileNotFoundError`)
- String manipulation (`strip()`, `split()`)

## Project Files

- `student_management_system.py` — Main Python source code
- `README.md` — Project documentation
- `students.txt` — Generated automatically when a student record is added

## How to Run

```bash
python student_management_system.py
```
