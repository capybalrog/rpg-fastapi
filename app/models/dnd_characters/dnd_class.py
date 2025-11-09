from app.models.base_models.base import Base
from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship


class DNDClass(Base):
    """Таблица классов персонажей."""

    __tablename__ = "dnd_classes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False)
    hit_die = Column(String(10), nullable=False)
    primary_ability = Column(String(20), nullable=True)
    description = Column(Text, nullable=False)

    # Связь с персонажами (через CharacterClass)
    character_classes = relationship("DNDCharacterClass", back_populates="dnd_class")
