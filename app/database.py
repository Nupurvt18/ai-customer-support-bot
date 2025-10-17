from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base

# The path to our SQLite database file. It will be created in the project root.
DATABASE_URL = "sqlite:///./sessions.db"

# The 'engine' is the core interface to the database.
# connect_args is needed only for SQLite to allow it to be used by multiple threads.
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# A SessionLocal class is a factory for creating new database sessions (connections).
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def create_db_and_tables():
    # This function creates all the tables defined in models.py in the database.
    # It's safe to call this multiple times; it won't recreate existing tables.
    Base.metadata.create_all(bind=engine)