from app.models.base_models.base import Base
from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship


class Species(Base):
    """Таблица рас персонажей."""

    __tablename__ = "dnd_species"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False)
    description = Column(Text, nullable=False)
    traits = Column(JSONB, nullable=True)

    characters = relationship("DNDCharacter", back_populates="dnd_species")

    def __repr__(self):
        return {self.name}
