from database import SessionLocal
from model import Student


db = SessionLocal()


student = Student(
    name="kiran",
    age=22,
    course="Java",
    email="kkkumar@gmail.com"
)


db.add(student)
db.commit()


print("Student added successfully!")

db.close()
