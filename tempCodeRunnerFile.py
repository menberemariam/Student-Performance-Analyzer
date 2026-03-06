from student import Student
import data_handler
import analyzer
import predictor

def main():
    while True:
        print("\n" + "="*40)
        print("STUDENT SCORE ANALYZER & PERFORMANCE PREDICTOR")
        print("="*40)
        print("1. Add a new student")
        print("2. View all students")
        print("3. Show class analysis")
        print("4. Predict for a specific student (by name)")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            show_analysis()
        elif choice == '4':
            predict_student()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

def add_student():
    print("\n--- Add New Student ---")
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    try:
        hours = float(input("Enter study hours: "))
        score = float(input("Enter exam score: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    student = Student(name, hours, score)
    data_handler.save_student(student)
    print(f"\nStudent '{name}' added successfully.")

    # Predict pass/fail for this student
    result = predictor.predict(student)
    print(f"Prediction for {name}: {result}")

    # Show updated class summary
    students = data_handler.load_students()
    analyzer.summary(students)

def view_students():
    students = data_handler.load_students()
    if not students:
        print("\nNo student records found.")
        return
    print("\n--- All Students ---")
    for s in students:
        print(s)

def show_analysis():
    students = data_handler.load_students()
    analyzer.summary(students)

def predict_student():
    students = data_handler.load_students()
    if not students:
        print("\nNo students in database.")
        return
    name = input("Enter the student's name: ").strip()
    found = None
    for s in students:
        if s.name.lower() == name.lower():
            found = s
            break
    if found:
        result = predictor.predict(found)
        print(f"\nPrediction for {found.name}: {result}")
    else:
        print(f"Student '{name}' not found.")

if __name__ == "__main__":
    main()