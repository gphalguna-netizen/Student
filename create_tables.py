from database import engine, Base
from model import Student


Base.metadata.create_all(engine)

print("Tables created successfully!")
