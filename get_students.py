from sqlalchemy import select

from database import SessionLocal
from model import Student


db = SessionLocal()


statement = select(Student)

students = db.scalars(statement).all()


for student in students:
    print(
        student.id,
        student.name,
        student.age,
        student.course,
        student.email
    )


db.close()
