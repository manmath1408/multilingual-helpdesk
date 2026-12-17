
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Create the data folder if it doesn't exist
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Set the database file location
DB_PATH = DATA_DIR / "helpdesk.db"

DATABASE_URL = f"sqlite:///{DB_PATH.as_posix()}"

# Connect to SQLite
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Create database sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for database tables
Base = declarative_base()

