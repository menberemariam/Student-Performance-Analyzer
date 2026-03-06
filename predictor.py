def predict(student):
    """
    Predict Pass/Fail based on study hours and exam score.
    Rule: Pass if (study_hours * 5 + exam_score) >= 70, otherwise Fail.
    """
    performance_score = student.study_hours * 5 + student.exam_score
    return "Pass" if performance_score >= 70 else "Fail"