# Gradebook CLI

A small Python CLI app to manage students, courses, enrollments, and grades using JSON persistence.

## Setup

1. Create and activate a virtual environment.
   - Windows PowerShell:
     - `python -m venv .venv`
     - `.venv\Scripts\Activate.ps1`
2. Install test dependency:
   - `pip install pytest`

## Run the App

Use:

- `python main.py add-student --name "Ali"`
- `python main.py add-course --code CS101 --title "Intro to CS"`
- `python main.py enroll --student-id 1 --course CS101`
- `python main.py add-grade --student-id 1 --course CS101 --grade 95`
- `python main.py list students`
- `python main.py list courses`
- `python main.py list enrollments`
- `python main.py avg --student-id 1 --course CS101`
- `python main.py gpa --student-id 1`

## Run Tests

- `pytest -q`

## Sample Data

Seed starter data:

- `python scripts/seed.py`

This creates 3 students, 2 courses, and sample enrollments/grades if the data file is empty.

## Logging

The app writes INFO/ERROR logs to `logs/app.log`.

## Design Decisions and Limitations

- Data storage uses a single JSON file (`gradebook/data/data.json`) for simplicity.
- IDs are generated in-memory from existing student IDs in the file.
- GPA is computed as the simple mean of per-course averages.
- This project does not include authentication, database storage, or weighted grading.

