
import sys
from pathlib import Path

# Add the main project folder to Python's import path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from sqlalchemy import inspect, text
from app.database import engine

inspector = inspect(engine)

columns = [
    column["name"]
    for column in inspector.get_columns("tickets")
]

if "assigned_team" not in columns:
    with engine.begin() as connection:
        connection.execute(
            text(
                "ALTER TABLE tickets ADD COLUMN "
                "assigned_team VARCHAR(100) "
                "DEFAULT 'General Support Team'"
            )
        )
    print("assigned_team column added successfully!")
else:
    print("assigned_team column already exists.")

print("Database update completed!")
