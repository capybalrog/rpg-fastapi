from app.models.base_models.base import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship


class User(Base):
    """Таблица юзеров."""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)

    characters = relationship("Character", back_populates="player")

    def __repr__(self):
        return {self.username}
