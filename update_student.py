from database import SessionLocal
from model import Student


db = SessionLocal()


student = db.get(Student, 3)


if student:
    student.age = "26"

    db.commit()

    print("Student updated successfully!")
else:
    print("Student not found.")


db.close()
