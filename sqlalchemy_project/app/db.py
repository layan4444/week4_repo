from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:layan00000@localhost:5432/training_db"

engine = create_engine(DATABASE_URL, echo=True)
