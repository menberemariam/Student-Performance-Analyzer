class Student:
    """Represents a student with name, study hours, and exam score."""
    def __init__(self, name, study_hours, exam_score):
        self.name = name
        self.study_hours = float(study_hours)
        self.exam_score = float(exam_score)

    def __str__(self):
        return f"{self.name}: Study Hours = {self.study_hours}, Exam Score = {self.exam_score}"

    def to_line(self):
        """Return a string representation suitable for file storage."""
        return f"{self.name},{self.study_hours},{self.exam_score}\n"

    @staticmethod
    def from_line(line):
        """Create a Student object from a line in the file."""
        name, hours, score = line.strip().split(',')
        return Student(name, float(hours), float(score))