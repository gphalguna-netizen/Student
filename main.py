class Student:
    def __init__(self, student_id, name, age, course, email,mobile):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.email = email
        self.mobile=mobile

    def display(self):
        print("\n--- Student Information ---")
        print(f"ID     : {self.student_id}")
        print(f"Name   : {self.name}")
        print(f"Age    : {self.age}")
        print(f"Course : {self.course}")
        print(f"Email  : {self.email}")
        print(f"mobile : {self.mobile}")


students = []

while True:
    print("\n===== Student Information App =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        age = input("Enter Student Age: ")
        course = input("Enter Course: ")
        email = input("Enter Email: ")
        mobile=input("Enter mobile")

        student = Student(
            student_id,
            name,
            age,
            course,
            email
        )

        students.append(student)

        print("\nStudent added successfully!")
        print("\nStudent thanks !")
    elif choice == "2":
        if not students:
            print("\nNo students found.")
        else:
            for student in students:
                student.display()

    elif choice == "3":
        print("\nThank you!")
        break

    else:
        print("\nInvalid choice. Please try again.")
print("thanks for your support")
