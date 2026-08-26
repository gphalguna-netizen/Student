from database import SessionLocal
from model import Student


db = SessionLocal()


student = db.get(Student, 4)


if student:
    db.delete(student)
    db.commit()

    print("Student deleted successfully!")
else:
    print("Student not found.")


db.close()
