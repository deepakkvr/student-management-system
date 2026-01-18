# Student Management System

A desktop GUI application built with Python and Tkinter for managing student records. This project demonstrates **Object-Oriented Programming (OOP)**, **File I/O (JSON)**, and **CRUD operations** without using an external database.

## Features

*   **GUI Dashboard**: Clean interface using `tkinter` and `ttk.Treeview` for displaying data.
*   **CRUD Operations**:
    *   **Create**: Add new student records.
    *   **Read**: View all students in a searchable, sortable table.
    *   **Update**: Edit existing student details.
    *   **Delete**: Remove student records permanently.
*   **Search**: Real-time filtering by Name or Student ID.
*   **Data Persistence**: Automatically saves and loads data using a JSON file (`students.json`), ensuring records are not lost when closing the app.

## Tech Stack

*   **Language**: Python 3.x
*   **GUI Library**: Tkinter (Standard Python Library)
*   **Data Storage**: JSON (Text-based persistent storage)

## Installation & Usage

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/deepakkvr/student-management-system.git
    cd student-management-system
    ```

2.  **Run the Application**
    Make sure you have Python installed. Then run:
    ```bash
    python student_manager.py
    ```

## How It Works

1.  **Launch the App**: The main window opens with a form on the left and the student list on the right.
2.  **Add Student**: Enter ID, Name, and Department, then click **Add**.
3.  **Update**: Click on a row in the table to auto-fill the form. Change details and click **Update**.
4.  **Delete**: Select a row and click **Delete** (includes confirmation prompt).
5.  **Search**: Type in the top search bar to filter results instantly.

## Project Structure

```
├── student_manager.py   # Main application source code
├── students.json        # Data file (auto-generated)
└── README.md            # Project documentation
```

## Future Improvements

*   Data export to CSV/Excel.
*   Login system for administrators.
*   Migration to SQLite database for handling larger datasets.
