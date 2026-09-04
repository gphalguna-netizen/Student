from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column

from db import Base


# class Student(Base):
    # __tablename__ = "students_persn_info"

    # id: Mapped[int] = mapped_column(
    #     Integer,
    #     primary_key=True
    # )

    # name: Mapped[str] = mapped_column(
    #     String(100)
    # )

    # age: Mapped[int] = mapped_column(
    #     Integer
    # )

    # course: Mapped[str] = mapped_column(
    #     String(100)
    # )

    # email: Mapped[str] = mapped_column(
    #     String(150)
    # )

class family(Base):
    __tablename__="family_info"
    family_id:Mapped[int]=mapped_column(Integer, primary_key=True, nullable=False)
    relation:Mapped[str]=mapped_column(String(50),nullable=False)
    contact_no:Mapped[str]=mapped_column(String(15),nullable=False)
    income:Mapped[int]=mapped_column(Integer,nullable=False)
    location:Mapped[str]=mapped_column(String(100),nullable=False)

