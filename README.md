# Student Management System

A command-line based Student Management System built in Python. This project focuses on core programming fundamentals — including loops, string handling, functions, and dictionaries — applied to a practical, real-world use case.

---

## Overview

The application allows users to manage student records through a simple text-based menu. All data is stored using Python dictionaries, making the project a practical exercise in data structures, control flow, and modular function design.

---

## Features

| Feature              | Description                                      |
|----------------------|---------------------------------------------------|
| Add Student          | Create a new student record                       |
| View Students        | Display all stored student records                 |
| Search Student       | Look up a student by ID or name                    |
| Update Student       | Modify an existing student's details                |
| Delete Student       | Remove a student record from the system            |
| Input Validation     | Basic checks to handle invalid or missing input    |

---

## Technical Concepts Used

- **Dictionaries** — primary data structure for storing student records
- **Loops** — used for menu navigation and iterating over records
- **String Handling** — formatting, parsing, and validating user input
- **Functions** — modular design, with each operation handled independently

---

## Project Structure

```
Student-Management-System/
│
├── main.py            # Entry point of the application
├── README.md           # Project documentation
└── requirements.txt    # (if applicable) project dependencies
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/routh917-a11y/Student-Management-System-.git
```

Navigate into the project directory:

```bash
cd Student-Management-System-
```

Run the application:

```bash
python main.py
```

---

## Usage

Upon running the program, the following menu is displayed:

```
===== Student Management System =====
1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
=======================================
Enter your choice:
```

Example interaction:

```
Enter your choice: 1
Enter Student Name: John Doe
Enter Student ID: 101
Enter Student Grade: A

Student added successfully.
```

---

## Limitations

- Data is stored in memory only; records are not retained after the program exits.
- No graphical interface or database integration at this stage.

---

## Planned Improvements

- Persistent storage using file handling (CSV or JSON)
- Database integration (SQLite)
- Graphical user interface (Tkinter)
- Data export functionality

---

## Contributing

Contributions and suggestions are welcome. Please open an issue or submit a pull request through the repository.

---

## License

This project is licensed under the MIT License. See the LICENSE file for details.

---

## Author

**routh917-a11y**
GitHub: https://github.com/routh917-a11y
