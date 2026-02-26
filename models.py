from sqlalchemy import Column, DateTime, Integer, String
from database import Base
from datetime import datetime


class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True)
    phno = Column(String, nullable=True)
    email = Column(String, nullable=True)
    linkId = Column(Integer, nullable=True)
    linkPrec = Column(String, nullable=False)
    createdAt = Column(DateTime, default=datetime.utcnow)
    updatedAt = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deletedAt = Column(DateTime, nullable=True)
