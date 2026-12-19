
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from sqlalchemy import inspect, text
from app.database import engine

inspector = inspect(engine)

columns = [
    column["name"]
    for column in inspector.get_columns("tickets")
]

if "suggested_reply" not in columns:
    with engine.begin() as connection:
        connection.execute(
            text(
                "ALTER TABLE tickets ADD COLUMN "
                "suggested_reply TEXT DEFAULT ''"
            )
        )
    print("Suggested reply column added successfully!")
else:
    print("Suggested reply column already exists.")

print("Database update completed!")
