
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from app.database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String(100), nullable=False)
    customer_email = Column(String(150), nullable=False)
    message = Column(Text, nullable=False)

    language = Column(String(30), default="Unknown")
    category = Column(String(50), default="Unclassified")
    priority = Column(String(20), default="Unassigned")
    assigned_team = Column(
        String(100),
        default="General Support Team"
        
    )
    suggested_reply = Column(Text, default="")
    status = Column(String(20), default="Open")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
