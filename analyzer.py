def average_study_hours(students):
    """Return the average study hours of all students."""
    if not students:
        return 0
    total = sum(s.study_hours for s in students)
    return total / len(students)

def average_exam_score(students):
    """Return the average exam score of all students."""
    if not students:
        return 0
    total = sum(s.exam_score for s in students)
    return total / len(students)

def pass_fail_count(students, threshold=40):
    """
    Count how many students passed (exam_score >= threshold) and failed.
    Returns (pass_count, fail_count).
    """
    passed = sum(1 for s in students if s.exam_score >= threshold)
    failed = len(students) - passed
    return passed, failed

def summary(students):
    """Print a summary of class performance."""
    print("\n" + "="*40)
    print("CLASS PERFORMANCE SUMMARY")
    print("="*40)
    if not students:
        print("No students in database.")
        return
    print(f"Total students: {len(students)}")
    print(f"Average study hours: {average_study_hours(students):.2f}")
    print(f"Average exam score: {average_exam_score(students):.2f}")
    passed, failed = pass_fail_count(students)
    print(f"Passed (score >= 40): {passed}")
    print(f"Failed: {failed}")
    if passed + failed > 0:
        pass_percent = (passed / (passed + failed)) * 100
        print(f"Pass percentage: {pass_percent:.1f}%")
    print("="*40)