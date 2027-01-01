
class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self):
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.marks)


class StudentManagement:
    def __init__(self):
        self.students = []

    def add_student(self):
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))

        student = Student(roll, name, marks)
        self.students.append(student)
        print("Student Added Successfully!")

    def view_students(self):
        if not self.students:
            print("No student records found!")
        else:
            for student in self.students:
                student.display()
                print("----------------")

    def search_student(self):
        roll = input("Enter Roll Number to Search: ")

        for student in self.students:
            if student.roll_no == roll:
                student.display()
                return

        print("Student Not Found!")

    def delete_student(self):
        roll = input("Enter Roll Number to Delete: ")

        for student in self.students:
            if student.roll_no == roll:
                self.students.remove(student)
                print("Student Deleted Successfully!")
                return

        print("Student Not Found!")


# Main Program
obj = StudentManagement()

while True:
    print("\n--- STUDENT MANAGEMENT SYSTEM ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        obj.add_student()

    elif choice == "2":
        obj.view_students()

    elif choice == "3":
        obj.search_student()

    elif choice == "4":
        obj.delete_student()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
