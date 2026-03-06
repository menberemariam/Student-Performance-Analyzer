import os
from student import Student

DATA_FILE = "data/students.txt"

def ensure_data_dir():
    """Create the data directory if it doesn't exist."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

def save_student(student):
    """Append a student record to the file."""
    ensure_data_dir()
    with open(DATA_FILE, 'a') as f:
        f.write(student.to_line())

def load_students():
    """Read all students from the file and return a list of Student objects."""
    students = []
    if not os.path.exists(DATA_FILE):
        return students
    with open(DATA_FILE, 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                students.append(Student.from_line(line))
    return students