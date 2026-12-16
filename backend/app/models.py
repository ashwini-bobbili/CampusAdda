
from sqlalchemy import Column, Integer, String
from app.database import Base


class ItemRecord(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)
    type = Column(String(20), nullable=False)
    location = Column(String(150), nullable=False)
