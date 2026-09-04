from db import engine, Base
# from model import Student
from mdl_stud import family


Base.metadata.create_all(engine)

print("Tables created successfully!")
