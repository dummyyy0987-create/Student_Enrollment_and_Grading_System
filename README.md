# Student Enrollment and Grading System

## Overview

The **Student Enrollment and Grading System** is a web-based application to manage student enrollments and grades. It allows administrators to add students, assign them to courses, track their grades, and generate transcripts.

## Features

- Add, update, or delete student records
- Add, update, or delete courses
- Enroll students in courses
- Assign grades to students for their courses
- Generate academic transcripts

## Installation

### Prerequisites

- Python 3.x
- Flask
- Flask-SQLAlchemy

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/student-enrollment-grading-system.git

2. Install dependencies:
    ```
    pip install -r requirements.txt

3. Run the application:
    ```
    python app.py


4. Open your browser and go to http://localhost:5000.

## API Endpoints

- POST /add_student/ - Add a new student

- GET /get_students/ - Get all students

- POST /add_course/ - Add a new course

- POST /enroll_student/ - Enroll a student in a course

- POST /assign_grade/ - Assign a grade to a student for a course

- GET /generate_transcript/{student_id} - Generate a transcript for a student

## License

This project is licensed under the MIT License - see the LICENSE
 file for details.